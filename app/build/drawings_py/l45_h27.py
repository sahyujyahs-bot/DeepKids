"""Code-drawn diagrams for Science units: keys and kingdoms L4, energy in living things L4, story of life L4, how toys work L4.
python3 app/build/drawings_py/l45_h27.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK, caterpillar, butterfly

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WOOD, WHITE, DARK, RUST, PALE, DGREEN, PURP, TAN = '#d9a35f', '#fffdf2', '#4a4a55', '#b5532a', '#efe6d0', '#3f7d35', '#8a4fb5', '#e8c88a'
U = ''
def put(key, body): out[f'{U}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dash(x1, y1, x2, y2, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1, rot=0): return g(body, x, y, s, rot)
def carrow(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - math.cos(a) * 22, y2 - math.sin(a) * 22
    return thin(x1, y1, hx, hy, col, w) + poly([(x2, y2), (hx - math.sin(a) * 14, hy + math.cos(a) * 14), (hx + math.sin(a) * 14, hy - math.cos(a) * 14)], col)
def burst(x, y, r1=34, r2=16, n=8, f=YEL):
    pts = []
    for k in range(n * 2):
        r = r1 if k % 2 == 0 else r2; a = math.pi * k / n
        pts.append((round(x + r * math.cos(a), 1), round(y + r * math.sin(a), 1)))
    return poly(pts, f)
def zoom(cx, cy, r, inner, f='#fffdf2'): return f'<circle class="o" cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>' + inner
def rod(x, y, rot=0, L=30, w=11, f=GREEN): return f'<rect class="o" x="{x-L/2}" y="{y-w/2}" width="{L}" height="{w}" rx="{w/2}" fill="{f}" transform="rotate({rot} {x} {y})" style="stroke-width:3"/>'
def ball(x, y, r, f): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" style="stroke-width:3"/>'
def sun(x, y, r=34, rays=10):
    b = ''.join(thin(x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a), x + (r + 26) * math.cos(a), y + (r + 26) * math.sin(a), '#e0a312', 5) for a in [2 * math.pi * k / rays for k in range(rays)])
    return b + ball(x, y, r, YEL)
def ground(y=470, f='#8a6a42'): return f'<rect class="o" x="-10" y="{y}" width="820" height="140" fill="{f}"/>'
def tree(x, y, s=1, f=GREEN, trunk=BROWN):
    return sc(rect(-12, 0, 24, 110, trunk, 4) + ball(0, -40, 70, f) + ball(-50, -5, 48, f) + ball(50, -5, 48, f), x, y, s)
def cell(x, y, rx=90, ry=70, f='#c9ecb8', stroke=None):
    return el(x, y, rx, ry, f)
def mito(x, y, s=1, rot=0):
    b = el(0, 0, 38, 22, '#f28c28') + '<path d="M-26,0 Q-18,-14 -10,0 T6,0 T22,0" fill="none" stroke="#1f2440" stroke-width="2.5"/>'
    return sc(b, x, y, s, rot)
def chloro(x, y, s=1, rot=0): return sc(el(0, 0, 26, 15, '#2e9a3a') + thin(-14, 0, 14, 0, '#9be08a', 3), x, y, s, rot)
def dna(x, y, L=300, vert=False):
    b = ''
    n = 12
    for k in range(n + 1):
        t = k / n; xx = -L / 2 + L * t; a = t * 4 * math.pi
        y1, y2 = 24 * math.sin(a), -24 * math.sin(a)
        b += thin(xx, y1, xx, y2, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648'][k % 4], 5)
    p1 = ' '.join(f'{-L/2 + L*k/60:.1f},{24*math.sin(k/60*4*math.pi):.1f}' for k in range(61))
    p2 = ' '.join(f'{-L/2 + L*k/60:.1f},{-24*math.sin(k/60*4*math.pi):.1f}' for k in range(61))
    b += f'<polyline class="o n" points="{p1}"/><polyline class="o n" points="{p2}"/>'
    return sc(b, x, y, 1, 90 if vert else 0)
def mango_leaf(x, y, rot=0, s=1): return sc(el(0, 0, 40, 14, '#4f9a3a') + thin(-34, 0, 34, 0, '#2c6a28', 2), x, y, s, rot)
def mango(x, y, s=1, rot=0): return sc(el(0, 0, 30, 24, '#f6c744') + el(10, -6, 14, 8, '#f28c28') + thin(-4, -22, -4, -34, '#5a3a1a', 4), x, y, s, rot)
def bowl(cx, y, w=100, h=48, f='#d98a4a', content=None):
    return (content or '') + f'<path class="o" d="M{cx-w/2},{y} Q{cx-w/2+8},{y+h} {cx},{y+h} Q{cx+w/2-8},{y+h} {cx+w/2},{y} Z" fill="{f}"/>'
def crow(x, y, s=1, flip=1):
    b = el(0, 0, 55, 30, '#2b2b36') + el(48, -22, 20, 17, '#2b2b36') + poly([(64, -26), (88, -20), (64, -14)], '#e9b44c') + dot(52, -26, 3, '#fff')
    b += poly([(-48, -4), (-100, 14), (-92, 28), (-44, 18)], '#2b2b36') + thin(-6, 28, -6, 52, '#e9b44c', 5) + thin(10, 28, 14, 52, '#e9b44c', 5)
    b += path('M-20,-4 Q10,-30 30,0 Q5,18 -20,-4 Z', '#3d3d4d')
    return sc(b, x, y, s) if flip == 1 else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def phone(x, y, w=170, h=300, f='#3a3f5a'):
    return rect(x - w / 2, y - h / 2, w, h, f, 22) + rect(x - w / 2 + 12, y - h / 2 + 30, w - 24, h - 60, '#f3f8ff', 6)
def micro_view(cx, cy, r, inner): return f'<clipPath id="c{cx}{cy}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="#e8f3df"/><g clip-path="url(#c{cx}{cy})">{inner}</g><circle class="o n" cx="{cx}" cy="{cy}" r="{r}" style="stroke-width:7"/>'
def glass(cx, top, w=150, h=200, water=SKY, level=.7):
    xl = lambda y: cx - w / 2 + 10 * (y - top) / h
    xr = lambda y: cx + w / 2 - 10 * (y - top) / h
    b = ''
    if water:
        ly = top + h * (1 - level)
        b += f'<polygon fill="{water}" points="{xl(ly):.1f},{ly:.1f} {xr(ly):.1f},{ly:.1f} {xr(top+h):.1f},{top+h} {xl(top+h):.1f},{top+h}"/>'
    return b + f'<polyline class="o n" points="{cx-w/2},{top} {cx-w/2+10},{top+h} {cx+w/2-10},{top+h} {cx+w/2},{top}"/>'
def seed(x, y, f='#8a5a2b', s=1, rot=0): return el(x, y, 15 * s, 10 * s, f, rot)
def box(x, y, w, h, s, *a):
    f = a[-1] if a and a[-1] != 's' else '#fffdf2'
    return rect(x - w / 2, y - h / 2, w, h, f, 10) + T(x, y + 7, s, 's')
def tail():
    return ''

# ================= keys and kingdoms =================
U = 'sci.classification.keys-and-kingdoms.L4'
SEEDC = ['#8a5a2b', '#d9b45a', '#3d3d3d', '#c0392b', '#7a9a3a', '#e8d8b0', '#6b3a6b', '#a9794a']
b = circ(400, 300, 215, '#f1dcb8')
pts = [(400 + 105 * math.cos(2 * math.pi * k / 8 - math.pi / 2), 300 + 105 * math.sin(2 * math.pi * k / 8 - math.pi / 2)) for k in range(8)]
for i in range(8):
    for j in range(i + 1, 8):
        b += thin(pts[i][0], pts[i][1], pts[j][0], pts[j][1], '#b59a70', 1.5)
for k, (x, y) in enumerate(pts):
    a = 2 * math.pi * k / 8 - math.pi / 2
    tx, ty = 400 + 168 * math.cos(a), 300 + 168 * math.sin(a)
    b += seed(x, y, SEEDC[k], 1.7, k * 40) + rect(tx - 28, ty - 12, 56, 24, '#fffdf2', 4, 'style="stroke-width:2.5;stroke-dasharray:5 4"')
put('roots.0', title('Eight seeds: how are they related?') + b + T(400, 580, 'Each tag is still empty', 's'))

# term.1 compound leaf
b = path('M120,470 C260,400 360,330 600,200', 'none', 9, '#4f7a2e') + ''
for k in range(7):
    t = (k + .5) / 7; x = 120 + 480 * t; y = 470 - 270 * t - 40 * math.sin(t * math.pi) * .0
    cx, cy = 120 + 480 * t, 470 - 270 * t * 1.0
    b += el(cx - 18, cy - 50, 22, 50, '#5fae4a', 25) + el(cx + 18, cy + 50, 22, 50, '#5fae4a', 25) if False else ''
for k in range(6):
    t = (k + .8) / 6.3; cx = 120 + 480 * t; cy = 470 - 270 * t
    b += el(cx - 25, cy - 42, 20, 45, '#5fae4a', -40 + 80 * 0) + ''
b = path('M110,500 L560,230', 'none', 9, '#4f7a2e')
for k in range(5):
    t = (k + .7) / 5.4; cx = 110 + 450 * t; cy = 500 - 270 * t
    b += el(cx - 22, cy - 38, 19, 42, '#5fae4a', 30) + el(cx + 28, cy + 30, 19, 42, '#5fae4a', 30)
    b += ball(cx - 22, cy - 38, 15, '#fff') + T(cx - 22, cy - 32, str(2 * k + 1), 's') + ball(cx + 28, cy + 30, 15, '#fff') + T(cx + 28, cy + 36, str(2 * k + 2), 's')
b += el(580, 215, 22, 44, '#5fae4a', 60) + ball(580, 215, 15, '#fff') + T(580, 221, '11', 's')
put('term.1', title('Count the leaflets on one stalk') + b + T(400, 575, 'This leaf has 11 leaflets', 't'))

# term.2 key for four seeds
def tree2(top=120, dx=170, labels=('Q1', 'Q2', 'Q3')):
    b = ''
    for sx in (-1, 1):
        b += thin(400, top + 25, 400 + sx * dx, top + 105) + thin(400 + sx * dx, top + 105 + 22, 400 + sx * dx - sx * 0 - 70, top + 220) + thin(400 + sx * dx, top + 127, 400 + sx * dx + 70, top + 220)
    return b
b = tree2()
b += box(400, 145, 300, 46, 'Bigger than a peppercorn?', 's')
b += box(230, 265, 230, 44, 'Has a pointed end?', 's') + box(570, 265, 230, 44, 'Has a ridge?', 's')
b += T(285, 205, 'no', 's') + T(515, 205, 'yes', 's')
for i, (x, c) in enumerate(((160, '#d9b45a'), (300, '#3d3d3d'), (500, '#8a5a2b'), (640, '#c0392b'))):
    b += seed(x, 400, c, 2.2, 20 * i) + T(x, 470, 'seed ' + 'ABCD'[i], 's')
b = b.replace(tree2(), '')
b = thin(400, 168, 230, 243) + thin(400, 168, 570, 243) + thin(230, 287, 160, 365) + thin(230, 287, 300, 365) + thin(570, 287, 500, 365) + thin(570, 287, 640, 365) + b
put('term.2', title('A key for four seeds') + b + T(400, 560, 'Each question has two ways to go', 's'))

# term.3 yes/no forks
b = ''
for i, (q, a1, a2) in enumerate((('Yes or no?', 'yes', 'no'), ('Bigger or smaller?', 'bigger', 'smaller'), ('Teeth or smooth?', 'teeth', 'smooth'))):
    x = 135 + i * 265
    b += box(x, 170, 220, 56, q, 's') + thin(x - 40, 198, x - 60, 300) + thin(x + 40, 198, x + 60, 300)
    b += box(x - 60, 330, 100, 44, a1, 's', '#cfeab8') + box(x + 60, 330, 100, 44, a2, 's', '#f8d3c4')
put('term.3', title('Every question has two ways') + b + T(400, 500, 'Pick one way, then ask the next question', 's'))

# term.4 balanced key 8 seeds
b = ''
def nd(x, y, r=11, f='#fffdf2'): return ball(x, y, r, f)
b += thin(400, 130, 250, 220) + thin(400, 130, 550, 220)
for x in (250, 550):
    b += thin(x, 220, x - 75, 310) + thin(x, 220, x + 75, 310)
for x in (175, 325, 475, 625):
    b += thin(x, 310, x - 37, 400) + thin(x, 310, x + 37, 400)
b += nd(400, 130) + ''.join(nd(x, 220) for x in (250, 550)) + ''.join(nd(x, 310) for x in (175, 325, 475, 625))
for i, x in enumerate((138, 212, 288, 362, 438, 512, 588, 662)):
    b += seed(x, 415, SEEDC[i], 1.3, 20 * i)
b += T(400, 100, 'all 8 seeds', 's') + T(150, 175, '4', 't') + T(650, 175, '4', 't') + T(110, 265, '2 and 2', 's') + T(690, 265, '2 and 2', 's')
b += T(400, 500, 'Three answers name every seed', 't') + T(400, 545, '3 questions: 8 → 4 → 2 → 1', 's')
put('term.4', title('A balanced key splits in half') + b)

# term.6 pressed leaf
b = rect(230, 110, 340, 420, '#fffdf2', 4, 'transform="rotate(-2 400 320)"')
b += sc(path('M0,100 L0,-120', 'none', 6, '#4f7a2e') + ''.join(el(s * 38, -60 + k * 38, 18, 34, '#5fae4a', s * 40) for k in range(4) for s in (-1, 1)) + el(0, -140, 18, 36, '#5fae4a'), 400, 330, 1)
b += rect(375, 400, 50, 16, '#e8d8a0', 2, 'opacity=".85"') + rect(375, 300, 50, 16, '#e8d8a0', 2, 'opacity=".85"') + rect(260, 130, 90, 30, '#fff', 3) + T(305, 153, 'Mango', 's')
put('term.6', title('A pressed leaf is a specimen') + b + T(400, 575, 'Pressed, dried and kept on paper', 's'))

# term.7 herbarium drawer
b = rect(40, 250, 380, 250, '#b98a52', 12) + rect(65, 275, 330, 170, '#8a6232', 8)
for k in range(6):
    b += rect(78 + k * 52, 235, 44, 190, '#fffdf2', 3)
b += rect(190, 460, 80, 12, '#5a3d1e', 6)
b += rect(470, 90, 290, 400, '#fffdf2', 4) + rect(490, 110, 90, 30, '#fff6c8', 3) + T(535, 132, '1890s', 's')
b += sc(path('M0,130 L0,-110', 'none', 6, '#7a5a2a') + ''.join(el(s * 36, -40 + k * 40, 17, 32, '#a88a4a', s * 40) for k in range(3) for s in (-1, 1)) + el(0, -125, 16, 32, '#a88a4a'), 615, 300, 1)
b += thin(420, 330, 470, 330, INK, 3)
put('term.7', title('A herbarium keeps old pressed plants') + b + T(615, 540, 'pressed over 100 years ago', 's'))

# term.8 mango tree and crow
b = rect(40, 100, 345, 400, '#dff0cf', 16) + rect(415, 100, 345, 400, '#dce8f5', 16)
b += tree(212, 190, 1.0, '#4f9a3a') + ''.join(mango(x, y, .8) for x, y in ((170, 215), (250, 235), (205, 170))) + T(212, 545, 'Plant kingdom', 't') + T(212, 475, 'mango tree', 's')
b += crow(580, 330, 1.5) + T(587, 545, 'Animal kingdom', 't') + T(587, 475, 'house crow', 's')
put('term.8', b)

# term.9 three domains
b = circ(150, 205, 95, '#f8d3c4') + T(150, 212, 'Bacteria', 't') + circ(150, 425, 95, '#fbe6a8') + T(150, 432, 'Archaea', 't')
b += circ(520, 315, 215, '#d4eabf') + T(520, 140, 'Eukarya', 't')
for (x, y, c, t) in ((440, 255, '#8ccf6a', 'Plants'), (610, 255, '#f4a6b8', 'Animals'), (440, 405, '#e8c88a', 'Fungi'), (610, 405, '#bfe3f5', 'Protists')):
    b += circ(x, y, 62, c) + T(x, y + 7, t, 's')
put('term.9', title('Three domains of life') + b + T(520, 575, 'Kingdoms sit inside the Eukarya domain', 's'))

# term.10 peepal leaf making food
lf = path('M0,-120 C-30,-100 -100,-80 -95,-10 C-90,50 -30,70 0,40 C20,70 70,60 85,0 C100,-70 30,-90 0,-120 Z', '#6fbf4a')
lf2 = path('M0,40 C-10,90 20,150 40,200', 'none', 8, '#6fbf4a')
b = sun(120, 130, 40) + sc(lf + thin(0, 40, 0, -100, '#3f7d35', 3) + lf2, 450, 300, 1.3)
for k in range(3): b += carrow(170 + k * 12, 190 + k * 40, 330 + k * 10, 250 + k * 30, '#e0a312', 6)
b += carrow(560, 280, 700, 230, '#e8593b', 7) + box(690, 190, 160, 50, 'food (sugar)', '#fff6c8')
b += T(135, 280, 'sunlight', 's')
put('term.10', title('A peepal leaf makes food') + b + T(400, 565, 'She makes her food from sunlight', 's'))

# term.11 cow, crow, meal
def cow(x, y, s=1):
    b = rect(-70, -40, 140, 70, '#fffdf2', 30) + path('M-40,-38 C-20,-50 0,-30 -15,-10 C-30,-5 -50,-20 -40,-38Z', '#4a3a3a') + path('M25,-38 C45,-45 60,-25 40,-5 C25,-10 15,-25 25,-38Z', '#4a3a3a')
    b += ''.join(rect(px, 25, 16, 55, '#fffdf2', 4) for px in (-60, -35, 20, 45)) + rect(-72, -30, 18, 14, '#fffdf2', 6)
    b += rect(66, -62, 56, 50, '#fffdf2', 14) + rect(98, -32, 30, 22, '#f4a6b8', 8) + poly([(72, -62), (80, -88), (90, -62)], '#e9b44c') + poly([(112, -62), (122, -88), (122, -58)], '#e9b44c') + dot(86, -45, 4)
    b += path('M-70,-20 C-95,0 -90,40 -84,60', 'none', 5)
    return sc(b, x, y, s)
b = rect(0, 460, 800, 140, '#8fcf6a', 0) + cow(160, 330, 1.2) + crow(430, 395, 1.1) + rect(0, 0, 0, 0, '#000', 0)
b += ball(640, 400, 75, '#fffdf2') + ball(640, 400, 55, '#efe6d0') + ball(623, 392, 22, '#e8b04a') + ball(660, 388, 19, '#f2d27a') + ball(645, 418, 17, '#7ab648')
b += T(160, 560, 'cow: grass', 's') + T(440, 560, 'crow: scraps', 's') + T(640, 570, 'you: meals', 's') + title('Animals eat other living things')
put('term.11', b)

# term.12 bread mould
b = path('M120,210 C120,130 260,110 300,150 C340,110 480,130 480,210 C500,260 470,300 440,300 L160,300 C130,300 100,260 120,210Z', '#e8c88a')
b += path('M150,215 C150,160 270,145 300,175 C335,145 450,160 450,215 L440,285 L160,285Z', '#f6e3b8', 3)
for (x, y, r) in ((230, 220, 26), (290, 250, 20), (360, 215, 24), (330, 262, 16), (260, 190, 14)):
    b += ball(x, y, r, '#5a7a5a') + ball(x + 4, y - 3, r * .5, '#9ab89a')
b += zoom(600, 330, 140, ''.join(path(f'M{600 + dx},{330 + dy} q{20 * sx},{-30} {50 * sx},{-10} t{30 * sx},{40}', 'none', 4, '#7a9a7a') for dx, dy, sx in ((-90, 40, 1), (-70, -20, 1), (80, 50, -1), (50, -40, -1), (-20, 70, 1), (10, 10, 1))), '#e8f3df')
b += thin(480, 260, 520, 280, INK, 3)
b += T(600, 505, 'threads in the bread', 's') + T(300, 360, 'bread mould', 's')
put('term.12', title('Bread mould is a fungus') + b)

# term.13 curd spoon
b = rect(120, 420, 300, 24, '#c9ced8', 10) + el(480, 432, 105, 52, '#c9ced8') + el(480, 424, 88, 34, '#fffdf2') + path('M410,422 C430,395 530,395 550,422 Z', '#fffdf2')
rods = ''.join(rod(380 + 60 * math.cos(a) * r, 190 + 60 * math.sin(a) * r, (k * 47) % 180, 24, 9, '#7ab648') for k, (a, r) in enumerate((i * 2.4, .25 + (i * .37) % .7) for i in range(24)))
b += zoom(380, 190, 120, rods, '#fffdf2') + thin(470, 400, 430, 300, INK, 3)
b += T(620, 180, 'millions of', 's') + T(620, 210, 'tiny microbes', 's') + T(300, 520, 'a spoon of curd', 's')
put('term.13', title('One spoon of curd') + b)

# term.14 milk to curd
b = glass(150, 200, 130, 180, '#fffdf2', .75) + rod(130, 300, 20, 24, 9, '#7ab648') + rod(170, 340, -30, 24, 9, '#7ab648') + rod(145, 270, 80, 24, 9, '#7ab648')
b += ''.join(path(f'M{x},185 q-12,-20 0,-38 q12,-18 0,-36', 'none', 3, '#9aa') for x in (125, 155, 185))
b += T(150, 430, 'warm milk', 's') + T(150, 462, '+ bacteria', 's')
b += carrow(260, 300, 530, 300, INK, 7) + path('M370,170 a40,40 0 1,0 40,60 a32,32 0 1,1 -40,-60Z', '#f6e27a') + T(395, 340, 'overnight', 's')
b += bowl(650, 270, 200, 130, '#d98a4a', el(650, 272, 100, 28, '#fffdf2')) + ''.join(rod(600 + 25 * k, 310 + (k % 2) * 25, 30 * k, 22, 8, '#7ab648') for k in range(4))
b += T(650, 462, 'curd', 's')
put('term.14', title('Bacteria turn milk into curd') + b)

def parakeet(x, y, s=1, flip=1):
    b = path('M-30,10 L-120,100 L-100,110 L-20,40Z', '#4aa03a') + el(0, 0, 38, 62, '#6fcf4a', -20) + el(30, -62, 28, 26, '#6fcf4a') + poly([(50, -70), (78, -58), (52, -48)], '#e8593b') + ball(40, -68, 5, '#fff') + dot(41, -68, 2.5)
    b += path('M12,-45 Q35,-35 54,-48', 'none', 5, '#e8587a') + el(-10, 5, 16, 36, '#4aa03a', -20) + thin(-10, 55, -10, 78, '#8a6a4a', 5) + thin(12, 55, 14, 78, '#8a6a4a', 5)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def beetle(x, y, s=1, f='#3d5a3a', rot=0):
    b = ''.join(thin(sx * 26, -10 + k * 18, sx * 52, -22 + k * 24, INK, 4) for sx in (-1, 1) for k in range(3))
    b += el(0, 8, 28, 40, f) + thin(0, -28, 0, 46, INK, 2.5) + el(0, -40, 15, 13, '#2b2b36') + thin(-6, -50, -14, -66, INK, 3) + thin(6, -50, 14, -66, INK, 3)
    return sc(b, x, y, s, rot)
def frog(x, y, s=1, f='#6fbf4a'):
    b = el(0, 0, 55, 36, f) + ball(-22, -30, 14, f) + ball(22, -30, 14, f) + dot(-22, -32, 5) + dot(22, -32, 5) + path('M-55,10 Q-95,45 -60,52 L-20,36', f) + path('M55,10 Q95,45 60,52 L20,36', f)
    return sc(b, x, y, s)

# term.15 pond water drop
drop = path('M130,140 C80,230 80,290 130,310 C180,290 180,230 130,140 Z', '#bfe3f5')
mic = (el(400, 250, 40, 16, '#c9a0e0', 20) + el(500, 330, 36, 14, '#c9a0e0', -30) + ball(330, 340, 22, '#7ab648') + ball(470, 200, 18, '#7ab648') + el(380, 400, 50, 18, '#e8c88a', 60)
       + ''.join(rod(300 + k * 55, 210 + (k * 70) % 90, 25 * k, 22, 8, '#e8593b') for k in range(5)) + ball(520, 410, 14, '#7ab648'))
b = drop + T(130, 350, 'a drop of pond water', 's') + carrow(205, 250, 270, 250, INK, 6) + micro_view(500, 300, 200, mic) + T(500, 545, 'many moving microbes', 's')
put('term.15', title('A drop of pond water, magnified') + b)

# term.16 mango tree tag
b = ground(480) + tree(300, 250, 1.2, '#4f9a3a') + ''.join(mango(x, y, 1) for x, y in ((265, 255), (335, 285), (300, 215), (240, 300)))
b += rect(480, 225, 260, 90, '#fffdf2', 10) + T(610, 262, 'Mangifera', 't') + T(610, 298, 'indica', 't') + thin(480, 270, 400, 290, INK, 3)
put('term.16', title('The mango tree has a scientific name') + b)

# term.17 genus
b = circ(400, 330, 215, '#e8f3d4') + T(400, 165, 'genus Mangifera', 't')
b += circ(310, 300, 85, '#fff6c8') + mango(310, 255, 1.2) + T(310, 330, 'Mangifera', 's') + T(310, 358, 'indica', 's') + T(310, 385, '(mango)', 's')
for (x, y) in ((500, 250), (500, 400), (400, 450)):
    b += circ(x, y, 52, '#f3e6c0') + T(x, y + 7, 'other', 's') if False else circ(x, y, 52, '#f3e6c0') + T(x, y - 2, 'another', 's') + T(x, y + 24, 'species', 's')
put('term.17', title('A genus holds several species') + b + T(400, 575, 'Mangifera: the genus of mango trees', 's'))

# term.18 crow species
b = ground(480) + crow(320, 330, 2.2) + rect(500, 150, 260, 90, '#fffdf2', 10) + T(630, 188, 'Corvus', 't') + T(630, 224, 'splendens', 't')
put('term.18', title('One species: the house crow') + b + T(400, 575, 'genus Corvus + species splendens', 's'))

# term.19 mango names
b = mango(400, 300, 3.2) + mango_leaf(470, 215, -40, 1.6) + mango_leaf(330, 215, 220, 1.6)
for (x, y, n, l) in ((140, 130, 'maa', 'Tamil'), (660, 130, 'maavu', 'Kannada'), (400, 500, 'aam', 'Hindi')):
    b += box(x, y, 190, 70, n, '#fff6c8') + T(x, y + 66, l, 's')
b += thin(240, 180, 325, 260) + thin(560, 180, 475, 260) + thin(400, 470, 400, 395)
put('term.19', title('One mango tree, many names') + b)

# term.21 seedling
b = rect(0, 330, 800, 270, '#8a6a42', 0) + rect(0, 316, 800, 18, '#6b4a2a', 0)
b += path('M400,470 C400,420 400,390 400,330', 'none', 12, '#e8d8b0') + path('M400,330 C395,250 405,200 400,150', 'none', 12, '#4f9a3a')
b += el(350, 150, 55, 24, '#6fbf4a', -25) + el(450, 135, 55, 24, '#6fbf4a', 25)
b += ''.join(thin(400, y, 400 + s * 60, y + 30, '#e8d8b0', 5) for y in (400, 440) for s in (-1, 1)) + thin(400, 470, 400, 540, '#e8d8b0', 8)
b += el(400, 330, 40, 28, '#a9794a', 0) if False else ''
b += T(630, 200, 'shoot grows up', 't') + T(630, 470, 'root grows down', 't') + carrow(540, 220, 425, 250, INK, 5) + carrow(520, 450, 470, 470, INK, 5)
put('term.21', title('A young seedling') + b)

# term.24 computer key
b = rect(100, 90, 600, 380, '#3a3f5a', 20) + rect(120, 110, 560, 330, '#f3f8ff', 8) + rect(320, 470, 160, 30, '#3a3f5a', 6) + rect(250, 500, 300, 20, '#3a3f5a', 8)
b += rect(145, 125, 510, 46, '#fff', 8) + T(400, 156, 'leaf with teeth', 's')
def shape(x, y, kind):
    if kind == 'toothed': return el(x, y, 36, 22, '#5fae4a') + ''.join(poly([(x - 30 + k * 12, y - 18 + abs(k - 2.5) * 0), (x - 24 + k * 12, y - 28), (x - 18 + k * 12, y - 18)], '#5fae4a') for k in range(5))
    return el(x, y, 36, 22, '#8fcf6a')
for i in range(6):
    x = 200 + (i % 3) * 140; y = 235 + (i // 3) * 110; ok = i in (0, 2, 4)
    b += shape(x, y, 'toothed' if ok else 'smooth') + (T(x, y + 55, 'fits', 's') if ok else thin(x - 36, y - 26, x + 36, y + 26, RED, 7) + thin(x - 36, y + 26, x + 36, y - 26, RED, 7))
put('term.24', title('A computer key crosses out what does not fit') + b)

# term.25 bird app
b = phone(400, 310, 220, 440) + rect(310, 190, 180, 150, '#bfe3f5', 6) + parakeet(405, 285, .75) + rect(312, 352, 176, 46, '#fffdf2', 8) + T(400, 382, 'Parakeet?', 's') + rect(332, 410, 136, 26, '#cfeab8', 8) + T(400, 430, 'maybe', 's')
put('term.25', title('A bird app suggests a name') + b[:0] + b)
out[f'{U}__term.25'] = out[f'{U}__term.25'].replace('>maybe<', '>match<')

# term.26 sugar crystal to molecule
cry = poly([(120, 330), (200, 270), (290, 300), (320, 390), (240, 450), (150, 420)], '#fffdf2') + thin(120, 330, 240, 340, INK, 2) + thin(240, 340, 320, 390, INK, 2) + thin(240, 340, 240, 450, INK, 2) + thin(200, 270, 240, 340, INK, 2)
mol = lambda x, y: (thin(x - 30, y, x, y - 28) + thin(x, y - 28, x + 34, y - 4) + thin(x + 34, y - 4, x + 22, y + 34) + thin(x + 22, y + 34, x - 22, y + 30) + thin(x - 22, y + 30, x - 30, y)
                    + ball(x - 30, y, 15, '#8f8f98') + ball(x, y - 28, 15, '#e8593b') + ball(x + 34, y - 4, 15, '#8f8f98') + ball(x + 22, y + 34, 15, '#8f8f98') + ball(x - 22, y + 30, 15, '#e8593b') + ball(x, y + 2, 15, '#f4a6b8'))
b = cry + T(220, 500, 'a sugar crystal', 's') + carrow(330, 330, 440, 260, INK, 6) + zoom(600, 230, 150, sc(mol(0, 0), 600, 235, 1.9), '#fffdf2') + T(600, 430, 'zoom in: one tiny molecule', 's')
put('term.26', title('A crystal is made of tiny molecules') + b)

# term.27 feather cell DNA
fea = path('M80,420 C150,300 230,200 360,140 C340,230 260,360 80,420Z', '#2b2b36') + thin(80, 420, 345, 150, '#8f8f98', 5) + thin(95, 440, 60, 480, INK, 5)
b = fea + T(190, 520, 'a crow feather', 's') + carrow(330, 330, 420, 330, INK, 6)
b += circ(560, 330, 150, '#c9ecb8') + circ(560, 330, 50, '#f4a6b8') + dna(560, 330, 90) + T(560, 520, 'a cell holds the crow\'s DNA', 's')
put('term.27', title('A feather carries DNA') + b)

# term.28 curd cells
b = path('M180,130 C120,230 120,320 180,350 C240,320 240,230 180,130 Z', '#fffdf2') + ''.join(rod(180 + dx, 270 + dy, a, 22, 9, '#7ab648') for dx, dy, a in ((-20, 10, 20), (14, -10, 70), (0, 40, 120), (-8, -30, 10)))
b += T(180, 395, 'a drop of curd', 's') + carrow(260, 260, 330, 260, INK, 6)
b += zoom(560, 270, 190, ''.join(el(560 + dx, 270 + dy, 56, 26, '#7ab648', a) + ball(560 + dx + (a and 0), 270 + dy, 8, '#2e6a28') for dx, dy, a in ((-60, -70, 20), (70, -30, -30), (-40, 40, 70), (60, 90, 10))), '#fffdf2')
b += rect(445, 238, 72, 30, '#fff6c8', 6) + T(481, 260, '1 cell', 's') + rect(589, 297, 72, 30, '#fff6c8', 6) + T(625, 319, '1 cell', 's')
put('term.28', title('Curd bacteria: each one is a cell') + b + T(560, 505, 'one cell is a whole living being', 's'))

# term.29 gene
b = tree(130, 160, .8, '#4f9a3a') + ''.join(mango(x, y, .7) for x, y in ((100, 200), (160, 215))) + carrow(220, 300, 290, 300, INK, 6)
b += circ(440, 300, 120, '#c9ecb8') + dna(440, 300, 160) + rect(402, 262, 36, 78, 'none', 6, f'style="stroke:{RED};stroke-width:5"') if False else ''
b = tree(130, 160, .8, '#4f9a3a') + ''.join(mango(x, y, .7) for x, y in ((100, 200), (160, 215))) + carrow(210, 300, 270, 300, INK, 6)
b += circ(400, 300, 120, '#c9ecb8') + dna(400, 300, 170) + rect(362, 262, 46, 76, 'none', 6, 'style="stroke:#e8593b;stroke-width:5"')
b += carrow(430, 345, 560, 430, RED, 5) + T(405, 120, 'a gene', 't') + carrow(405, 135, 385, 255, RED, 5)
b += path('M540,400 C530,450 580,490 620,460 C660,440 650,400 610,395 C580,380 560,385 540,400Z', '#f28c28') + T(560, 535, 'one part of the cell\'s machinery', 's')
put('term.29', title('A gene: one instruction') + b)

# term.30 fish barcode
fish = path('M70,330 C90,240 250,220 400,260 C440,280 440,330 400,350 C260,390 110,390 70,330Z', '#f4a68a') + ''.join(path(f'M{110 + k * 50},{300 + k * 3} Q{140 + k * 50},{280 + k * 3} {170 + k * 50},{305 + k * 3}', 'none', 3, '#fbd5c4') for k in range(6))
bars = ''.join(rect(480 + k * 22, 220, 14 if k % 3 else 10, 160, c, 2) for k, c in enumerate(['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#4aa3df', '#e8593b', '#7ab648', '#f6c744', '#4aa3df', '#e8593b', '#f6c744', '#7ab648']))
b = fish + T(250, 440, 'fish fillet', 's') + carrow(250, 395, 400, 450, INK, 5) + bars.replace('x="480"', 'x="480"') + T(610, 440, 'DNA barcode: a short', 's') + T(610, 470, 'strip of coloured letters', 's')
put('term.30', title('A fish read by its barcode') + b + T(400, 560, 'Match it to a list to name the fish', 's'))

# term.31 petri dish
b = circ(260, 310, 170, '#fff') + circ(260, 310, 145, '#f8e3a8') + ''.join(ball(x, y, r, c) for x, y, r, c in ((210, 260, 16, '#fffdf2'), (300, 280, 12, '#fffdf2'), (240, 360, 20, '#f6c744'), (320, 350, 10, '#f6c744'), (200, 330, 9, '#e8593b'), (280, 230, 9, '#e8593b')))
b += carrow(400, 310, 470, 310, INK, 6) + micro_view(620, 310, 140, ''.join(rod(560 + (k % 3) * 50, 260 + (k // 3) * 45, 25 * k, 40, 14, '#8a4fb5' if k % 2 else '#e8593b') for k in range(9)))
b += T(260, 520, 'bacteria grown from a sample', 's') + T(620, 490, 'which bacteria are they?', 's')
put('term.31', title('A laboratory names the bacteria') + b)

# term.32 stain
def view(cx, cy, col):
    return micro_view(cx, cy, 150, ''.join(rod(cx - 80 + (k % 3) * 80, cy - 70 + (k // 3) * 60, 20 * k, 48, 20, col) for k in range(9)))
b = view(210, 290, PURP) + view(590, 290, '#f4688a') + T(210, 490, 'turns purple', 't') + T(590, 490, 'stays pink', 't')
put('term.32', title('Stain them and look closely') + b + T(400, 570, 'The colour helps to tell the two kinds apart', 's'))

# term.33 repair flowchart
b = box(400, 130, 340, 64, 'Does the screen light up?', '#fffdf2') + thin(330, 162, 200, 250) + thin(470, 162, 580, 250) + T(240, 215, 'no', 's') + T(540, 215, 'yes', 's')
b += box(200, 280, 280, 60, 'Check the charger', '#f8d3c4') + box(580, 280, 250, 64, 'Does it charge?', '#fffdf2')
b += thin(520, 312, 470, 400) + thin(640, 312, 690, 400) + T(470, 360, 'yes', 's') + T(700, 360, 'no', 's')
b += box(690, 430, 190, 60, 'New battery', '#f8d3c4') + box(470, 430, 190, 60, 'Look at apps', '#cfeab8')
put('term.33', title('A repair guide is a key') + b)

# term.34 beetle compare
b = rect(300, 90, 460, 420, '#b98a52', 12) + rect(320, 110, 420, 380, '#fff6e0', 6)
cols = ['#3d5a3a', '#7a3a2a', '#2b2b36', '#3a5a8a', '#8a6a2a', '#5a3a6a']
for i in range(6):
    b += beetle(375 + (i % 3) * 140, 200 + (i // 3) * 170, .8, cols[i], (i * 23) % 40 - 20)
b += beetle(130, 300, 1.6, '#6b4a2a') + T(130, 160, '?', 't') + T(130, 470, 'unknown beetle', 's') + carrow(200, 300, 290, 300, INK, 6)
put('term.34', title('Compare it with the drawers') + b)

# term.35 crows common ancestors
b = path('M400,470 L400,360', 'none', 10, '#7a5230') + ''.join(path(f'M400,360 Q{400 + dx * .4},{300} {400 + dx},{190}', 'none', 8, '#7a5230') for dx in (-300, -150, 0, 150, 300))
for dx in (-300, -150, 0, 150, 300): b += crow(400 + dx, 165, .5)
b += circ(400, 470, 16, '#e9b44c') + T(400, 520, 'ancestor who lived long ago', 's') + T(400, 105, 'all the crows alive today', 's')
put('term.35', title('Crows share ancestors') + b)

# term.37 lumper splitter
b = rect(30, 90, 360, 400, '#dff0cf', 16) + rect(410, 90, 360, 400, '#dce8f5', 16)
b += frog(130, 250, .85) + frog(290, 250, .85, '#8ac070') + f'<ellipse class="o n" cx="210" cy="255" rx="170" ry="70" style="stroke:#e8593b;stroke-width:5"/>' + T(210, 400, 'lumper: 1 species', 't')
b += frog(500, 250, .85) + frog(670, 250, .85, '#8ac070') + f'<ellipse class="o n" cx="500" cy="255" rx="75" ry="62" style="stroke:#4aa3df;stroke-width:5"/>' + f'<ellipse class="o n" cx="670" cy="255" rx="75" ry="62" style="stroke:#4aa3df;stroke-width:5"/>' + T(590, 400, 'splitter: 2 species', 't')
put('term.37', title('Two similar frogs') + b + T(400, 545, 'Both counts are honest: where to draw the line is debated', 's'))

# expl.0 parakeet and notebook
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(60, 280, 400, 20, '#5a5a66', 4)
for k in range(9): b += rect(80 + k * 42, 140, 12, 160, '#5a5a66', 3)
b += rect(60, 120, 400, 20, '#5a5a66', 4) + parakeet(250, 215, .85, -1)
b += rect(500, 160, 250, 340, '#fffdf2', 6) + sc(parakeet(0, 0, .45), 625, 290) + T(625, 410, 'rose-ringed', 's') + T(625, 440, 'parakeet', 's') + ''.join(thin(520, 190 + k * 0, 520, 190, INK, 1) for k in range(1))
put('expl.0', title('Draw it, then write what you see') + b)

# expl.5 wrong turn in key
b = box(400, 120, 300, 56, 'Bigger than a pea?', '#fffdf2') + T(440, 205, 'it is bigger, but she said no', 's', 'start') if False else box(400, 120, 300, 56, 'Bigger than a pea?', '#fffdf2')
b += path('M330,148 L180,250', 'none', 8, RED) + thin(470, 148, 620, 250, INK, 3) + T(215, 195, 'no', 's') + T(600, 195, 'yes', 's')
b += box(180, 280, 230, 56, 'Has a ridge?', '#fffdf2') + box(620, 280, 230, 56, 'Has a ridge?', '#fffdf2')
b += path('M130,308 L80,400', 'none', 8, RED) + thin(230, 308, 270, 400) + thin(580, 308, 540, 400) + thin(660, 308, 700, 400)
b += box(80, 430, 130, 56, 'seed X', '#f8d3c4') + box(270, 430, 130, 56, 'seed Y', '#fffdf2') + box(540, 430, 130, 56, 'seed C', '#fffdf2') + box(700, 430, 130, 56, 'seed D', '#fffdf2')
b += f'<path d="M80,395 C-10,300 40,160 240,120" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8" marker-end="url(#a)"/>'
b += T(165, 368, 'wrong turn', 's') + T(400, 560, 'Wrong turn at the start? Go back up and try the other side', 's')
put('expl.5', title('One wrong answer leads to the wrong seed') + b)

# expl.6 eight bowls
names = ['rice', 'ragi', 'wheat', 'jowar', 'chana', 'moong', 'toor', 'urad']
b = ''
for lv, xs in ((120, [400]), (210, [250, 550]), (300, [175, 325, 475, 625])):
    for x in xs: b += ball(x, lv, 12, '#fffdf2')
b += thin(400, 120, 250, 210) + thin(400, 120, 550, 210)
for x in (250, 550): b += thin(x, 210, x - 75, 300) + thin(x, 210, x + 75, 300)
bx = [75 + 93 * k for k in range(8)]
for k, x in enumerate(bx):
    cx = 175 + 150 * (k // 2); b += thin(cx, 300, x, 395)
    b += bowl(x, 395, 84, 46, '#d98a4a') + T(x, 480, names[k], 's')
b += el(bx[4], 386, 24, 15, '#e8c88a', 20) + el(bx[4] + 8, 384, 10, 6, '#c9a468', 20) + path(f'M{bx[4]-28},{385} L{bx[4]+28},{385}', 'none', 0)
b += T(bx[4], 535, 'peanut!', 't') + thin(bx[4] - 18, 395, bx[4] + 18, 395, RED, 5) if False else ''
b += carrow(bx[4], 520, bx[4], 490, RED, 5) + T(bx[4], 555, 'a peanut, not chana', 's')
put('expl.6', title('A key that ends in the wrong bowl') + b)

# expl.7 koels
def koel(x, y, male=True, s=1):
    f = '#2b2b4a' if male else '#8a6a4a'
    b = el(0, 0, 55, 28, f) + ball(50, -22, 18, f) + poly([(64, -26), (92, -18), (64, -12)], '#c9d4a0') + ball(54, -26, 5, '#e8200a' if male else '#e8a020') + dot(54, -26, 2)
    b += poly([(-45, -8), (-150, 20), (-142, 36), (-40, 14)], f) + thin(-6, 26, -6, 48, '#8f8f98', 5) + thin(12, 26, 14, 48, '#8f8f98', 5)
    if not male:
        b += ''.join(ball(px, py, 4, '#fffdf2') for px, py in ((-20, -10), (0, -14), (20, -8), (-5, 6), (15, 8), (-30, 4), (45, -22), (-80, 10), (-110, 18)))
    return sc(b, x, y, s)
b = rect(0, 190, 800, 22, '#7a5230', 6) + koel(220, 160, True, 1.2) + koel(560, 160, False, 1.2) + T(220, 260, 'male koel', 's') + T(560, 260, 'female koel', 's')
b += caterpillar(190, 440, .9) + carrow(330, 440, 440, 440, INK, 6) + butterfly(590, 440, 1.1) + T(190, 520, 'caterpillar', 's') + T(590, 520, 'butterfly', 's')
put('expl.7', title('One kind of being, two looks') + b)

# expl.9 four panels
def pan(x, y, f='#fffdf2'): return rect(x, y, 370, 240, f, 14)
b = pan(20, 80, '#dff0cf') + sc(rect(-8, 0, 16, 70, BROWN, 3) + ball(0, -30, 46, '#5fae4a') + ball(-34, -4, 30, '#5fae4a') + ball(34, -4, 30, '#5fae4a'), 205, 160, 1) + T(205, 305, 'neem tree', 's')
kf = sc(el(0, 0, 50, 28, '#3a8ad0') + el(10, 12, 38, 14, '#f28c28') + ball(48, -18, 18, '#3a8ad0') + poly([(62, -20), (115, -14), (62, -8)], '#2b2b36') + dot(52, -22, 4) + poly([(-45, 0), (-85, 14), (-40, 16)], '#2b6aa0'), 595, 190, 1)
b += pan(410, 80, '#dce8f5') + kf + T(595, 305, 'kingfisher', 's')
b += pan(20, 340, '#f3e6c0') + rect(60, 520, 290, 30, '#7a5230', 10) + path('M110,520 C110,470 300,470 300,520Z', '#e8593b') + rect(180, 520, 40, 0, '#fff', 0) + ''.join(ball(x, y, 6, '#fffdf2') for x, y in ((150, 495), (200, 485), (250, 500))) + rect(190, 520, 20, 0, '#fff', 0) + T(205, 450, 'mushroom on a log', 's')
b += pan(410, 340, '#f8d3c4') + circ(595, 450, 85, '#e8f3df') + ''.join(rod(560 + (k % 3) * 35, 420 + (k // 3) * 35, 25 * k, 30, 11, '#8a4fb5') for k in range(6)) + T(595, 570, 'bacteria', 's')
put('expl.9', title('Four kinds of living beings') + b)

# expl.10 mango names tags
b = ground(480) + tree(400, 215, 1.2, '#4f9a3a') + ''.join(mango(x, y, .9) for x, y in ((350, 245), (450, 250), (400, 200)))
for (x, n, l) in ((150, 'maa', 'Tamil'), (300, 'maavu', 'Kannada'), (500, 'aam', 'Hindi'), (650, 'mango', 'English')):
    b += thin(x, 395, 400 + (x - 400) * .35, 300, '#7a5230', 3) + rect(x - 55, 395, 110, 66, '#fffdf2', 8) + T(x, 424, n, 's') + T(x, 450, l, 's')
b += rect(250, 515, 300, 56, '#fff6c8', 10) + T(400, 551, 'Mangifera indica', 't')
put('expl.10', title('Many names, one scientific name') + b)

# expl.14 phone and key
lf5 = ''.join(el(130 + 30 * k, 440 - 22 * k, 26, 12, '#5fae4a', -30) for k in range(5)) + path('M100,455 L260,350', 'none', 5, '#4f7a2e')
b = lf5 + T(190, 520, 'an unknown leaf', 's')
b += phone(360, 250, 190, 330) + rect(285, 150, 150, 70, '#bfe3f5', 6) + sc(path('M0,20 L0,-20', 'none', 3, '#4f7a2e') + ''.join(el(s * 14, k * 11 - 12, 7, 12, '#5fae4a', s * 40) for k in range(3) for s in (-1, 1)), 360, 187, 1)
for k, n in enumerate(('neem?', 'chinaberry?', 'curry leaf?')): b += box(360, 245 + k * 44, 150, 36, n, '#cfeab8' if k == 0 else '#fffdf2')
b += rect(530, 130, 240, 320, '#fffdf2', 6) + T(650, 170, 'paper key', 's') + box(650, 240, 200, 54, 'Edge toothed?', '#fff6c8') + f'<ellipse class="o n" cx="650" cy="240" rx="112" ry="38" style="stroke:#e8593b;stroke-width:5"/>' + T(650, 370, '?', 't') + T(650, 420, 'your answer decides', 's')
put('expl.14', title('A phone guesses, a key asks you') + b)

# expl.15 feather barcode shelf
b = path('M60,260 C110,190 170,150 240,120 C230,190 170,250 60,260Z', '#2b2b36') + thin(60, 260, 230, 130, '#8f8f98', 4)
cl = ['#e8593b', '#4aa3df', '#f6c744', '#7ab648']
def strip(x, y, pat, w=12): return ''.join(rect(x + k * (w + 4), y, w, 44, cl[c], 2) for k, c in enumerate(pat))
b += strip(30, 300, [0, 1, 2, 3, 1, 0, 2]) + T(110, 375, 'strip from the feather', 's') + carrow(220, 322, 340, 322, INK, 6)
pats = [[1, 1, 2, 0, 3, 0, 2], [0, 1, 2, 3, 1, 0, 2], [3, 0, 2, 1, 1, 3, 0], [2, 2, 0, 1, 3, 1, 0], [0, 3, 1, 1, 2, 0, 3]]
for i, p in enumerate(pats):
    y = 120 + i * 85
    b += rect(350, y - 12, 410, 70, '#e8d8b0' if i != 1 else '#cfeab8', 6) + strip(385, y, p) + T(610, y + 30, 'crow' if i == 1 else 'other', 's')
b += T(740, 218, '', 's') + T(555, 90, 'strips on the shelf', 's') + T(570, 570, 'the matching strip names the bird', 's')
put('expl.15', title('Find the strip that matches') + b)

# expl.16 two views and question
b = view(200, 270, PURP) + view(600, 270, '#f4688a') + box(400, 505, 330, 60, 'Purple or pink?', '#fff6c8') + carrow(300, 470, 210, 440, INK, 5) + carrow(500, 470, 590, 440, INK, 5)
put('expl.16', title('A yes-or-no question') + b)

# ================= energy in living things =================
U = 'sci.energy.energy-in-living-things.L4'
def thermo(x, y, h=200, lvl=.5):
    return rect(x - 9, y - h, 18, h, '#fff', 8) + rect(x - 5, y - h * lvl, 10, h * lvl, '#e8593b', 3) + circ(x, y + 10, 18, '#e8593b')
def sleaf(x, y, s=1, rot=0, f='#5fae4a'): return sc(path('M-110,0 C-70,-80 70,-80 110,0 C70,80 -70,80 -110,0Z', f) + thin(-120, 0, 100, 0, '#3f7d35', 4) + ''.join(thin(-70 + k * 40, 0, -40 + k * 40, -38 if k % 2 else 38, '#3f7d35', 3) for k in range(4)), x, y, s, rot)
def sugarcube(x, y, s=1): return sc(rect(-14, -14, 28, 28, '#fffdf2', 3) + thin(-14, -4, 14, -4, '#ddd', 1.5), x, y, s)
def beads(x, y, n, dx=34, cols=('#f4a6b8',), r=13, dy=0):
    return ''.join(ball(x + k * dx, y + dy * (k % 2), r, cols[k % len(cols)]) for k in range(n))
def chain(x, y, n, dx=34, cols=('#f4a6b8',), r=13): return thin(x, y, x + (n - 1) * dx, y, INK, 3) + beads(x, y, n, dx, cols, r)

# term.1 energy label
b = rect(60, 130, 250, 330, '#fff2c8', 12) + rect(60, 130, 250, 60, '#e8593b', 12) + T(185, 170, 'Crunchy snack', 's') + T(185, 250, 'Energy', 's') + T(185, 285, '100 kcal', 't')
b += f'<ellipse class="o n" cx="185" cy="270" rx="100" ry="46" style="stroke:#e8593b;stroke-width:5"/>' + ''.join(thin(90, 330 + k * 28, 280, 330 + k * 28, '#cdb87a', 3) for k in range(4))
b += glass(560, 190, 150, 210, SKY, .8) + thermo(690, 360, 190, .35) + T(560, 450, '1 litre of water', 's') + T(690, 450, '', 's') + T(185, 500, 'food packet', 's')
b += T(430, 300, '=?', 't') if False else ''
put('term.1', title('Energy: food packet and warm water') + b)

# term.4 leaf in/out
b = sun(110, 120, 36) + sleaf(400, 310, 1.5, -8)
b += carrow(150, 170, 270, 250, '#e0a312', 6) + carrow(160, 440, 290, 360, '#8f8f98', 5) + T(110, 480, 'carbon dioxide', 's') + carrow(250, 540, 330, 400, BLUE, 5) + T(220, 570, 'water', 's')
b += carrow(520, 270, 680, 190, '#f4a6b8', 6) + T(690, 170, 'sugar', 's') + carrow(540, 360, 690, 400, '#7ab648', 5) + T(700, 440, 'oxygen', 's')
put('term.4', title('A leaf makes sugar from light') + b)

# term.5 sugarcane and mango
cane = rect(130, 90, 36, 400, '#7a9a3a', 6) + rect(124, 200, 48, 10, '#5a7a2a', 3) + rect(124, 350, 48, 10, '#5a7a2a', 3)
cut = rect(210, 200, 70, 290, '#7a9a3a', 6) + rect(224, 200, 42, 290, '#f1ecc0', 4) + ''.join(thin(232 + 12 * k, 215, 232 + 12 * k, 480, '#e0d8a0', 2) for k in range(3)) + ''.join(ball(245, 230 + 50 * k, 4, '#fff') for k in range(4))
b = cane + cut + T(210, 540, 'sugarcane', 's') + mango(580, 290, 4) + mango_leaf(640, 180, -30, 2) + T(580, 450, 'ripe mango', 's')
put('term.5', title('Sugar stored in plants') + b)

# term.6 chains of sugar
rice = el(160, 200, 70, 28, '#fffdf2', -20)
potato = el(160, 410, 90, 55, '#c9a468', 10) + ''.join(dot(x, y, 4, '#8a6a3a') for x, y in ((130, 400), (180, 430), (210, 390), (120, 440)))
b = rice + T(160, 275, 'grain of rice', 's') + potato + T(160, 500, 'potato', 's')
for y in (200, 410):
    b += carrow(280, y, 350, y, INK, 5) + zoom(560, y, 110, chain(480, y - 40, 5, 40, ('#f4a6b8',), 14) + chain(480, y, 5, 40, ('#f4a6b8',), 14) + chain(480, y + 40, 5, 40, ('#f4a6b8',), 14), '#fffdf2')
b += T(560, 580, 'chains of small sugar units', 's')
put('term.6', title('Starch: long chains of sugar') + b)

# term.7 roots water
b = ground(300) + rect(386, 160, 28, 150, '#7a9a3a', 6) + ball(400, 130, 50, '#5fae4a') + ball(350, 160, 36, '#5fae4a') + ball(450, 160, 36, '#5fae4a')
for k in range(5): b += path(f'M400,310 Q{400 + (k - 2) * 60},{400} {400 + (k - 2) * 100},{460}', 'none', 5, '#e8d8b0')
b += ''.join(ball(400 + 4 * ((k * 7) % 5 - 2), 195 + 22 * k, 6, BLUE) for k in range(5)) + carrow(440, 290, 440, 190, BLUE, 5)
b += ''.join(ball(x, y, 6, BLUE) for x, y in ((300, 400), (520, 380), (330, 440), (480, 450), (260, 370))) + T(640, 400, 'water rises', 's') + T(640, 430, 'from the roots', 's') + carrow(590, 410, 520, 380, INK, 4)
put('term.7', title('Roots lift water up the stem') + b)

# term.8 leaf colours rays
eye = el(660, 440, 50, 30, '#fff') + ball(660, 440, 18, '#4a8a3a') + dot(660, 440, 8)
b = sleaf(300, 330, 1.2, 0) + eye + ''.join(thin(40, 100 + k * 25, 240, 280 + k * 15, c, 6) for k, c in enumerate(('#e8593b', '#e8593b', '#4aa3df', '#4aa3df')))
b += thin(300, 270, 620, 420, '#4aa3df', 0) if False else thin(380, 290, 620, 420, '#7ab648', 7) + T(150, 80, 'red and blue light go in', 's') + T(560, 360, 'green bounces to the eye', 's')
put('term.8', title('Why leaves look green') + b)

# term.10 cell respiration
b = el(400, 320, 230, 170, '#c9ecb8') + mito(400, 320, 2.4) + T(400, 440, 'cell', 's')
b += carrow(60, 250, 240, 290, '#f4a6b8', 6) + T(90, 225, 'sugar', 's') + carrow(60, 400, 250, 350, '#bfe3f5', 6) + T(90, 440, 'oxygen', 's')
b += carrow(560, 280, 740, 220, '#8f8f98', 6) + T(690, 190, 'carbon dioxide', 's') + carrow(570, 340, 740, 340, BLUE, 6) + T(695, 375, 'water', 's') + burst(670, 460, 36, 17, 8, YEL) + T(670, 530, 'energy', 's') + carrow(560, 370, 640, 450, '#e0a312', 5)
put('term.10', title('A cell burns sugar with oxygen') + b)

# term.12 enzyme cuts starch
b = chain(80, 300, 6, 38, ('#f4a6b8',), 15) + beads(540, 300, 4, 62, ('#f4a6b8',), 15) + beads(540, 260, 0)
b += path('M380,300 L300,215 L330,300 L300,385 Z', '#7a6ab8') + path('M380,300 L460,215 L430,300 L460,385 Z', '#7a6ab8') + ball(380, 300, 14, '#fffdf2')
b += T(380, 180, 'enzyme', 's') + T(380, 440, 'cuts starch into small sugars', 's')
put('term.12', title('A scissor-shaped protein') + b)

# term.13 dal protein chain
b = bowl(190, 300, 220, 130, '#d98a4a', el(190, 302, 110, 30, '#e8b04a')) + T(190, 480, 'a bowl of dal', 's')
c = ''.join(ball(430 + 50 * math.cos(k * .5) + k * 6, 160 + k * 17, 17, ('#4aa3df', '#f6c744', '#e8593b', '#7ab648')[k % 4]) for k in range(16))
pts = ' '.join(f'{430 + 50 * math.cos(k * .5) + k * 6},{160 + k * 17}' for k in range(16))
b += carrow(310, 300, 390, 300, INK, 5) + f'<polyline class="o n" points="{pts}"/>' + c + T(670, 300, 'protein', 't') + T(670, 335, 'a long twisted chain', 's')
put('term.13', title('Dal is rich in protein') + b)

# term.14 ATP coin
coin = lambda x, y: circ(x, y, 44, '#f6c744') + T(x, y + 7, 'ATP', 's')
b = rect(40, 110, 130, 110, '#fffdf2', 8) + T(105, 175, 'sugar', 't') + coin(300, 350) + carrow(170, 190, 260, 310, INK, 5) + T(300, 430, 'energy coin', 's')
mus = path('M520,200 C580,120 700,130 740,200 C700,290 580,280 520,200Z', '#e8593b') + T(630, 215, 'muscle', 's')
ff = el(600, 440, 40, 18, '#2b2b36') + el(570, 440, 28, 18, '#f6e27a') + el(610, 420, 30, 12, '#cfd8e8', -20) + el(615, 462, 30, 10, '#cfd8e8', 15)
b += carrow(350, 330, 510, 230, INK, 5) + carrow(350, 370, 520, 430, INK, 5) + mus + ff + T(640, 525, 'firefly light', 's')
put('term.14', title('ATP carries energy to where it is used') + b)

# term.15 water vs sugar molecule
wm = lambda x, y: thin(x, y, x - 38, y + 30) + thin(x, y, x + 38, y + 30) + ball(x, y, 24, '#e8593b') + ball(x - 38, y + 30, 14, '#fffdf2') + ball(x + 38, y + 30, 14, '#fffdf2')
b = wm(160, 250) + T(160, 340, 'water', 't') + T(160, 372, '3 small balls', 's')
ring = lambda cx, cy: '<polygon class="o n" points="' + ' '.join(f'{cx + 55 * math.cos(math.radians(60 * k)):.0f},{cy + 55 * math.sin(math.radians(60 * k)):.0f}' for k in range(6)) + '"/>'
sug = ring(520, 260) + ''.join(ball(520 + 55 * math.cos(math.radians(60 * k)), 260 + 55 * math.sin(math.radians(60 * k)), 17, '#e8593b' if k == 0 else '#8f8f98') for k in range(6)) + thin(575, 260, 640, 230) + ball(645, 228, 14, '#fffdf2') + thin(465, 260, 400, 290) + ball(395, 292, 14, '#fffdf2') + thin(547, 308, 580, 365) + ball(583, 372, 14, '#fffdf2') + thin(493, 212, 470, 150) + ball(468, 145, 14, '#fffdf2')
b += sug + T(520, 440, 'sugar', 't') + T(520, 472, 'a larger molecule', 's')
put('term.15', title('Small molecule and larger molecule') + b)

# term.16 banana zoom
ban = path('M100,420 C80,300 150,200 280,160 C300,180 260,210 230,250 C190,310 190,380 140,440 Z', '#f6e27a') + thin(110, 440, 145, 450, '#5a3a1a', 7)
b = ban + T(200, 520, 'banana', 's') + carrow(260, 250, 350, 250, INK, 5)
b += zoom(560, 280, 190, thin(470, 320, 520, 260) + thin(520, 260, 600, 300) + thin(600, 300, 650, 240) + thin(520, 260, 540, 190) + ball(470, 320, 24, '#8f8f98') + ball(520, 260, 24, '#8f8f98') + ball(600, 300, 24, '#e8593b') + ball(650, 240, 24, '#8f8f98') + ball(540, 190, 24, '#fffdf2'), '#fffdf2')
b += T(560, 520, 'a few balls joined by sticks', 's')
put('term.16', title('Zoom in far enough') + b)

# term.17 mito cell
b = el(400, 300, 300, 215, '#c9ecb8') + ball(400, 300, 50, '#f4a6b8')
for (x, y, r) in ((230, 230, 25), (560, 220, -20), (250, 390, -30), (570, 390, 20), (400, 460, 0)):
    b += mito(x, y, 2.0, r)
b += T(400, 308, 'nucleus', 's') + T(400, 575, 'mitochondria in a cell', 's') + carrow(670, 120, 590, 200, INK, 4) + T(690, 100, 'folded insides', 's')
put('term.17', title('Mitochondria: the cell\'s power houses') + b)

# term.18 DNA in cell
b = circ(400, 310, 230, '#c9ecb8') + circ(400, 310, 110, '#f4a6b8') + dna(400, 310, 160) + T(400, 575, 'DNA inside a cell', 's')
put('term.18', title('DNA: a twisted ladder') + b)

# term.19 curd rods
b = glass(150, 190, 160, 220, '#fffdf2', .8) + T(150, 450, 'a spoon of curd', 's')
put('term.19', title('Rod-shaped bacteria in curd') + zoom(530, 300, 200, ''.join(rod(530 + 110 * math.cos(k * 2.4) * ((k * .37) % .75 + .15), 300 + 110 * math.sin(k * 2.4) * ((k * .37) % .75 + .15), 31 * k % 180, 56, 20, '#7ab648') for k in range(14)), '#fffdf2') + carrow(250, 300, 310, 300, INK, 5) + b[:0] + T(530, 540, 'tiny rod-shaped bacteria', 's') + rect(80, 250, 130, 90, '#fffdf2', 12) + ball(145, 295, 28, '#fffdf2') if False else title('Rod-shaped bacteria in curd') + bowl(150, 280, 190, 110, '#d98a4a', el(150, 282, 95, 24, '#fffdf2')) + T(150, 440, 'a bowl of curd', 's') + carrow(260, 300, 320, 300, INK, 5) + zoom(560, 300, 200, ''.join(rod(560 + 110 * math.cos(k * 2.4) * ((k * .37) % .75 + .15), 300 + 110 * math.sin(k * 2.4) * ((k * .37) % .75 + .15), 31 * k % 180, 56, 20, '#7ab648') for k in range(14)), '#fffdf2') + T(560, 540, 'rod-shaped bacteria', 's'))

# term.20 leaf cell chloroplasts
b = rect(120, 100, 560, 400, '#c9ecb8', 30) + rect(150, 130, 500, 340, '#e8f6df', 20) + ''.join(chloro(x, y, 1.4, r) for x, y, r in ((250, 200, 20), (400, 180, -10), (540, 220, 30), (230, 340, -25), (380, 360, 10), (520, 380, -20), (600, 300, 40)))
b += T(400, 280, 'vacuole', 's') + carrow(600, 560, 540, 400, INK, 4) + T(640, 575, 'chloroplasts', 's')
put('term.20', title('A leaf cell with chloroplasts') + b)

# term.21 idli batter night and morning
def vessel(x, y, level, bub=False):
    b = rect(x - 90, y, 180, 200, '#c9ced8', 14) + rect(x - 80, y + 200 - level, 160, level, '#fffdf2', 6)
    if bub: b += ''.join(ball(x + dx, y + 200 - level + dy, 8, '#fff') for dx, dy in ((-40, 20), (10, 10), (45, 30), (-10, 50), (30, 70), (-50, 80)))
    return b
b = vessel(180, 240, 90) + T(180, 190, 'night', 't') + vessel(430, 240, 190, True) + T(430, 190, 'morning', 't') + carrow(290, 330, 330, 330, INK, 5)
b += zoom(670, 440, 110, ''.join(ball(670 + dx, 440 + dy, r, '#fff') for dx, dy, r in ((-40, -30, 14), (30, -50, 10), (50, 20, 16), (-20, 40, 12), (0, -5, 9))) + rod(640, 470, 30, 28, 10, '#7ab648') + rod(700, 430, -40, 28, 10, '#7ab648') + ball(630, 410, 14, '#e8c88a'), '#fffdf2')
b += T(670, 320, 'bubbles', 's') + T(300, 500, 'the batter rises overnight', 's')
put('term.21', title('Idli batter ferments') + b)

# term.22 yeast
yeast = lambda x, y, r: ball(x, y, r, '#e8d8a8') + ball(x + r * .75, y - r * .55, r * .45, '#e8d8a8')
b = zoom(400, 310, 220, ''.join(yeast(400 + dx, 310 + dy, r) for dx, dy, r in ((-100, -70, 36), (40, -100, 30), (110, 0, 38), (-60, 50, 32), (30, 90, 28), (-140, 10, 26))) + ''.join(ball(400 + dx, 310 + dy, 9, '#fff') for dx, dy in ((-30, -20), (80, -50), (-100, 100), (150, 90), (20, 20), (-150, -80))), '#fffdf2')
b += T(400, 575, 'yeast: tiny round living cells', 's')
put('term.22', title('Yeast cells and their bubbles') + b)

# term.23 milk to curd
b = bowl(190, 300, 220, 130, '#d98a4a', el(190, 302, 110, 28, '#fffdf2')) + T(190, 470, 'milk', 't') + carrow(310, 330, 480, 330, INK, 6) + T(395, 300, 'warm night', 's')
b += bowl(610, 300, 220, 130, '#d98a4a', path('M500,298 C530,262 690,262 720,298 C700,320 520,320 500,298Z', '#f6efd8')) + T(610, 470, 'curd', 't') + T(610, 520, 'a little sour', 's')
put('term.23', title('Milk turns to curd') + b)

# term.26 oil vs sugar
b = rect(120, 480, 560, 10, INK, 3) + rect(180, 480 - 360, 150, 360, '#f6c744', 6) + rect(470, 480 - 160, 150, 160, '#fffdf2', 6)
b += T(255, 560, 'a spoon of oil', 's') + T(545, 560, 'a spoon of sugar', 's') + T(255, 90, 'about 9 kcal per gram', 's') + T(545, 290, 'about 4 kcal per gram', 's')
put('term.26', title('Same weight, more energy in oil') + b)

# term.27 grass chital tiger
def chital(x, y, s=1):
    b = el(0, 0, 60, 34, '#c9803a') + ''.join(rect(px, 25, 10, 55, '#c9803a', 3) for px in (-45, -25, 20, 40)) + path('M45,-10 L60,-65 L88,-70 L84,-45 L62,-8Z', '#c9803a') + el(86, -62, 20, 14, '#c9803a') + thin(80, -75, 70, -115, '#5a3a1a', 4) + thin(70, -115, 52, -125, '#5a3a1a', 3) + thin(74, -95, 94, -112, '#5a3a1a', 3) + dot(90, -66, 3)
    b += ''.join(ball(px, py, 4, '#fffdf2') for px, py in ((-30, -10), (-10, 5), (10, -12), (30, 0), (-20, 14), (20, 14)))
    return sc(b, x, y, s)
def tiger(x, y, s=1):
    b = el(0, 0, 80, 36, '#f28c28') + ''.join(rect(px, 25, 16, 50, '#f28c28', 4) for px in (-62, -35, 28, 52)) + path('M-75,-10 C-130,-40 -130,20 -110,40', 'none', 12, '#f28c28') + ball(88, -22, 30, '#f28c28') + poly([(70, -48), (78, -66), (92, -50)], '#f28c28') + dot(96, -28, 4) + dot(104, -16, 4, '#2b2b36')
    b += ''.join(thin(px, -34, px + 4, 10, INK, 6) for px in (-50, -25, 0, 25, 50)) + ''.join(thin(80 + k * 8, -50, 84 + k * 8, -42, INK, 3) for k in range(3))
    return sc(b, x, y, s)
gr = ''.join(thin(x, 400, x + d, 340, '#4f9a3a', 5) for x in range(70, 170, 14) for d in (-10, 8))
b = rect(0, 440, 800, 160, '#8fcf6a', 0) + gr + chital(400, 400, .95) + tiger(690, 390, .9) + carrow(190, 360, 290, 360, INK, 6) + carrow(500, 360, 580, 360, INK, 6)
b += T(110, 500, 'grass', 't') + T(400, 520, 'chital', 't') + T(680, 520, 'tiger', 't') + T(400, 575, 'arrows show energy moving on', 's')
put('term.27', title('Energy passes along a food chain') + b)

# term.28 paddy to grasshopper
paddy = ''.join(path(f'M{150 + k * 22},470 C{150 + k * 22},380 {130 + k * 24},320 {110 + k * 30},260', 'none', 6, '#7ab648') for k in range(5)) + ''.join(el(120 + k * 30, 260 + (k % 2) * 8, 6, 22, '#e8c84a', 20) for k in range(5))
hop = sc(el(0, 0, 55, 18, '#7bbf4e') + ball(58, -10, 14, '#7bbf4e') + thin(-30, 10, -60, 50, INK, 4) + thin(-60, 50, -90, 20, INK, 4) + thin(10, 14, 20, 40, INK, 4) + thin(60, -22, 80, -45, INK, 3) + dot(64, -12, 3), 600, 380, 1.4)
b = ground(480) + sun(250, 110, 36) + paddy + hop + carrow(290, 330, 500, 360, INK, 6) + T(150, 530, 'paddy plant', 's') + T(600, 440, 'grasshopper', 's') + T(420, 300, 'energy', 's') + carrow(250, 170, 220, 240, '#e0a312', 5)
put('term.28', title('From paddy to grasshopper') + b)

# term.30 food web around frog
def snake(x, y, s=1): return sc(path('M-70,0 C-40,-40 -20,40 10,0 C40,-40 60,30 80,0', 'none', 18, '#6a8a3a') + ball(86, -4, 13, '#6a8a3a') + dot(90, -8, 3), x, y, s)
def fly(x, y, s=1): return sc(el(0, 0, 18, 8, '#2b2b36') + el(-5, -12, 14, 7, '#cfd8e8', -30) + el(8, -12, 14, 7, '#cfd8e8', 20), x, y, s)
b = frog(400, 310, 1.3) + T(400, 395, 'frog', 't')
for x, y, w in ((170, 150, 'beetle'), (400, 130, 'fly'), (640, 150, 'grasshopper')):
    b += (beetle(x, y, .7) if w == 'beetle' else fly(x, y, 1.8) if w == 'fly' else sc(el(0, 0, 38, 12, '#7bbf4e') + ball(40, -6, 9, '#7bbf4e') + thin(-20, 6, -42, 34, INK, 3), x, y, 1.2)) + T(x, y + 55, w, 's') + carrow(x, y + 70, 400 + (x - 400) * .4, 265, INK, 5)
for x, y, w in ((160, 500, 'snake'), (400, 520, 'heron'), (650, 500, 'kingfisher')):
    b += T(x, y + 50, w, 's') + carrow(400 + (x - 400) * .4, 400, x, y - 40, INK, 5)
b += snake(160, 480, .8) + sc(el(0, 0, 36, 18, '#e8e8f0') + ball(34, -16, 11, '#e8e8f0') + poly([(44, -18), (80, -12), (44, -10)], '#e9b44c') + thin(-6, 14, -6, 50, '#8a6a4a', 4) + thin(10, 14, 14, 50, '#8a6a4a', 4), 400, 480, 1) + sc(el(0, 0, 32, 18, '#3a8ad0') + el(6, 8, 22, 9, '#f28c28') + ball(32, -10, 12, '#3a8ad0') + poly([(42, -12), (72, -8), (42, -4)], '#2b2b36'), 650, 480, 1)
put('term.30', title('A food web around the frog') + b)

# term.32 log with fungi
b = ground(440, '#7a5a38') + rect(120, 330, 560, 110, '#8a6a42', 40) + ellipse_ if False else ''
b = rect(0, 450, 800, 150, '#7a5a38', 0) + rect(120, 330, 560, 120, '#8a6a42', 40) + ''.join(thin(150 + k * 90, 345 + (k % 2) * 10, 190 + k * 90, 430, '#6a4a2a', 3) for k in range(6))
for x in (240, 420, 560): b += path(f'M{x - 50},335 C{x - 40},290 {x + 40},290 {x + 50},335Z', '#e8d8b0') + thin(x - 50, 335, x + 50, 335, INK, 3)
for x in (200, 340, 500, 640): b += ''.join(carrow(x, 470, x + 6, 520, '#e0a312', 0) if False else '' for _ in (0,))
b += ''.join(carrow(x, 470, x, 530, '#f28c28', 5) for x in (200, 340, 500, 640)) + T(400, 575, 'nutrients go back to the soil', 's') + T(400, 255, 'bracket fungi', 's') + carrow(400, 262, 420, 305, INK, 4)
put('term.32', title('A fallen log is slowly eaten') + b)

# term.33 mushroom threads in wood
b = rect(180, 250, 440, 300, '#b98a52', 12) + ''.join(thin(200, 300 + k * 40, 600, 310 + k * 40, '#a07840', 2) for k in range(6))
for k in range(7): b += path(f'M{400},{300} C{300 + k * 30},{350 + k * 10} {250 + k * 50},{420 + (k % 3) * 20} {220 + k * 60},{500 + (k % 2) * 20}', 'none', 3, '#fffdf2') if False else ''
th = ''.join(path(f'M400,260 Q{400 + dx * .4},{330} {400 + dx},{400 + (dy)}', 'none', 3.5, '#fffdf2') for dx, dy in ((-170, 100), (-110, 130), (-50, 150), (0, 160), (60, 150), (120, 130), (180, 100)))
b += th + path('M330,260 C330,170 470,170 470,260Z', '#e8593b') + ''.join(ball(x, y, 6, '#fffdf2') for x, y in ((380, 210), (420, 225), (400, 195))) + rect(385, 260, 30, 20, '#f3e6c8', 3)
b += T(400, 150, 'mushroom', 's') + T(400, 585, 'thin threads spread inside the wood', 's')
put('term.33', title('The mushroom is only the visible part') + b)

# term.34 compost heap
b = ground(460, '#6a4a2a') + path('M120,460 C170,260 630,260 680,460Z', '#8a5a2a') + ''.join(el(x, y, 20, 8, c, a) for x, y, c, a in ((300, 380, '#4f9a3a', 20), (400, 330, '#d98a4a', -10), (480, 400, '#4f9a3a', 40), (350, 430, '#d9b45a', 0), (560, 430, '#4f9a3a', -20), (230, 430, '#d98a4a', 15)))
b += thermo(650, 350, 190, .85) + ''.join(path(f'M{x},300 q-14,-24 0,-44 q14,-22 0,-44', 'none', 4, '#e8593b') for x in (330, 400, 470)) + T(400, 560, 'a compost heap warms itself', 's')
put('term.34', title('Compost makes heat') + b)

# term.35 hydrothermal vent
b = rect(0, 0, 800, 600, '#1d2b4a', 0) + rect(0, 470, 800, 130, '#3a3340', 0)
b += path('M330,470 L360,300 L440,300 L470,470Z', '#5a4a52') + ''.join(path(f'M{400 + dx},300 q{18 * s},-40 0,-80 q{-18 * s},-40 0,-90', 'none', 18, '#9a8a8a') for dx, s in ((0, 1), (-18, -1), (18, 1)))
b += ''.join(ball(x, y, 5, c) for x, y, c in ((300, 420, '#f6e27a'), (500, 430, '#f6e27a'), (260, 450, '#f6e27a'), (540, 455, '#f6e27a'), (330, 450, '#f6e27a'), (470, 450, '#f6e27a'))) + ''.join(rod(x, y, a, 14, 6, '#f6e27a') for x, y, a in ((250, 480, 20), (300, 500, 70), (500, 490, 120), (560, 500, 10)))
b += '<text class="s" x="400" y="560" text-anchor="middle" style="fill:#fff6e0;stroke:#1d2b4a">no sunlight here</text>' + '<text class="s" x="610" y="250" text-anchor="middle" style="fill:#fff6e0;stroke:#1d2b4a">hot water</text>' + '<text class="s" x="170" y="410" text-anchor="middle" style="fill:#fff6e0;stroke:#1d2b4a">bacteria take</text><text class="s" x="170" y="440" text-anchor="middle" style="fill:#fff6e0;stroke:#1d2b4a">energy from it</text>'
b += thin(190, 450, 255, 480, '#fff6e0', 3)
put('term.35', '<text class="t" x="400" y="52" text-anchor="middle" style="fill:#fff6e0;stroke:#1d2b4a">Life without sunlight</text>' + b)

# term.36 plant leaning to window
b = rect(0, 460, 800, 140, '#b98a52', 0) + rect(560, 60, 200, 400, '#bfe3f5', 6) + thin(660, 60, 660, 460, INK, 4) + thin(560, 260, 760, 260, INK, 4)
b += rect(190, 380, 150, 90, '#c9803a', 10) + path('M265,380 C265,300 300,240 380,190', 'none', 12, '#4f9a3a') + el(400, 175, 55, 24, '#6fbf4a', -35) + el(300, 255, 40, 18, '#6fbf4a', 30)
b += ''.join(carrow(470, 120 + 40 * k, 540, 150 + 40 * k, '#e0a312', 5) for k in range(3)) + sun(690, 20, 0.001) if False else ''
b += ''.join(carrow(520, 130 + 50 * k, 450, 170 + 40 * k, '#e0a312', 5) for k in range(3)) + T(330, 530, 'a plant on a windowsill', 's') + T(660, 40, '', 's')
put('term.36', title('A plant leans towards the light') + b)

# term.37 virus entering cell
b = el(520, 310, 230, 190, '#c9ecb8') + ball(560, 330, 60, '#f4a6b8')
spk = lambda x, y, r: ''.join(thin(x + r * math.cos(a), y + r * math.sin(a), x + (r + 14) * math.cos(a), y + (r + 14) * math.sin(a), INK, 3) + ball(x + (r + 16) * math.cos(a), y + (r + 16) * math.sin(a), 4, RED) for a in [k * math.pi / 6 for k in range(12)]) + ball(x, y, r, '#c9a0e0')
b += spk(180, 310, 30) + carrow(240, 310, 340, 310, INK, 6) + T(180, 400, 'virus', 's') + T(520, 530, 'a large cell', 's')
put('term.37', title('A tiny spiky ball meets a cell') + b)

# term.38 pond green
b = rect(0, 200, 800, 400, '#8ac0d8', 0) + rect(0, 200, 800, 40, '#6fbf4a', 0) + ''.join(el(100 + 80 * k, 220, 40, 10, '#4f9a3a') for k in range(9))
b += T(250, 480, 'green film on the pond', 's') + carrow(250, 450, 250, 245, INK, 4) + zoom(560, 400, 150, ''.join(ball(560 + dx, 400 + dy, 18, '#4f9a3a') + ball(560 + dx, 400 + dy, 7, '#7bd05a') for dx, dy in ((-60, -40), (30, -60), (70, 20), (-30, 50), (10, 0), (-80, 40), (50, 80))), '#e8f6df') + carrow(300, 400, 400, 400, INK, 5)
b += T(560, 575, 'tiny green algae', 's')
put('term.38', title('A pond turned green') + b)

def hopper2(x, y, s=1): return sc(el(0, 0, 40, 13, '#7bbf4e') + ball(42, -6, 10, '#7bbf4e') + thin(-22, 6, -48, 36, INK, 3) + thin(-48, 36, -70, 10, INK, 3) + thin(8, 10, 18, 32, INK, 3) + thin(46, -14, 60, -34, INK, 2.5) + dot(46, -8, 2.5), x, y, s)
def eagle(x, y, s=1):
    return sc(el(0, 0, 55, 24, '#6a4a2a') + ball(50, -18, 17, '#fffdf2') + poly([(62, -20), (84, -10), (64, -6)], '#e9b44c') + path('M-20,-10 C-60,-80 -120,-70 -150,-50 C-110,-40 -80,-20 -40,10Z', '#6a4a2a') + path('M-45,10 L-95,38 L-80,50 L-35,24Z', '#6a4a2a') + dot(55, -22, 3), x, y, s)

# term.39 paddy field
b = rect(0, 340, 800, 260, '#8ac0d8', 0) + rect(0, 330, 800, 20, '#8a6a42', 0) + rect(0, 500, 800, 100, '#7a5a38', 0)
for x in (90, 200, 320, 560, 690):
    b += ''.join(path(f'M{x + k * 14},480 C{x + k * 14},420 {x + k * 14 + 6},380 {x + k * 14 + 12},330', 'none', 5, '#7ab648') for k in range(3)) + ''.join(el(x + 6 + k * 14, 320, 5, 16, '#e8c84a', 15) for k in range(3))
b += hopper2(440, 270, 1.1) + path('M400,300 C440,260 480,300 520,270', 'none', 5, '#7ab648') if False else hopper2(440, 270, 1.1) + thin(400, 300, 480, 270, '#7ab648', 6)
b += frog(250, 410, 1.0) + snake(560, 450, .9)
b += T(440, 215, 'grasshopper', 's') + T(250, 475, 'frog', 's') + T(560, 520, 'snake', 's') + T(400, 575, 'paddy field: water, plants, and those who live there', 's')
put('term.39', title('Who lives in the paddy field') + b)

# term.40 marmot
b = rect(0, 160, 800, 440, '#7a5a38', 0) + rect(0, 120, 800, 70, '#fff', 0) + ''.join(el(40 + 90 * k, 150, 60, 36, '#f3f8ff') for k in range(9))
b += path('M120,190 C130,330 200,460 330,470 L560,470 C700,470 700,330 680,300', '#4a3420') + ''.join(path(f'M0,{y} h800', 'none', 0) for y in ())
b += ball(450, 400, 70, '#a9794a') + el(450, 430, 60, 30, '#c9a468') + ball(395, 380, 28, '#a9794a') + ball(383, 352, 9, '#8a5a3a') + dot(385, 380, 3)
b += T(400, 575, 'a marmot, curled up in her burrow', 's') + T(400, 100, 'snow above', 's')
put('term.40', title('Sleeping through the cold') + b)

# term.41 drop of water zoom
d = path('M130,150 C70,260 70,340 130,370 C190,340 190,260 130,150 Z', '#bfe3f5')
mo = lambda x, y: thin(x, y, x - 22, y + 18) + thin(x, y, x + 22, y + 18) + ball(x, y, 15, '#e8593b') + ball(x - 22, y + 18, 9, '#fffdf2') + ball(x + 22, y + 18, 9, '#fffdf2')
b = d + T(130, 430, 'a drop of water', 's') + carrow(220, 260, 300, 260, INK, 5) + zoom(560, 280, 220, ''.join(mo(560 + dx, 280 + dy) for dx, dy in ((-90, -90), (40, -110), (110, -10), (-120, 30), (-10, 10), (80, 90), (-60, 110))), '#fffdf2') + T(560, 560, 'tiny water molecules', 's')
put('term.41', title('Zoom into a drop') + b)

# expl.2 banana and water
b = path('M60,440 C30,320 110,220 230,180 C250,200 210,230 180,270 C150,330 150,400 100,460 Z', '#f6e27a') + T(130, 520, 'a banana', 's') + T(130, 550, '100 kcal', 't')
b += rect(330, 230, 220, 240, '#c9ced8', 14) + rect(342, 330, 196, 128, SKY, 8) + T(440, 520, '1 litre of water', 's') + thermo(640, 450, 230, .3) + T(640, 520, '', 's')
b += carrow(210, 340, 320, 340, INK, 6) + T(265, 310, '=', 't') if False else carrow(210, 340, 320, 340, INK, 6)
b += T(560, 130, 'the same energy would', 's') + T(560, 160, 'warm the water by about 100 °C', 's')
put('expl.2', title('Measuring the energy in food') + b)

# expl.3 leaf cut open
b = rect(150, 200, 500, 200, '#6fbf4a', 14) + rect(150, 200, 500, 30, '#9be08a', 10) + rect(150, 370, 500, 30, '#9be08a', 10)
b += ''.join(chloro(190 + 60 * k, 300 + (k % 2) * 25 - 10, 1.0, 10 * k) for k in range(8)) + rect(380, 366, 40, 36, '#fffdf2', 8) + T(400, 330, '', 's')
b += ''.join(carrow(260 + 90 * k, 100, 280 + 90 * k, 185, '#e0a312', 6) for k in range(3)) + T(400, 85, 'sunlight', 's')
b += carrow(330, 520, 395, 405, '#8f8f98', 6) + T(250, 555, 'carbon dioxide', 's') + path('M60,330 L150,330', 'none', 22, '#4aa3df') + T(95, 285, 'water', 's') + carrow(60, 360, 150, 320, BLUE, 6)
b += carrow(520, 405, 640, 530, '#7ab648', 6) + T(710, 560, 'oxygen', 's') + carrow(640, 250, 740, 190, '#f4a6b8', 6) + T(720, 165, 'sugar', 's')
put('expl.3', title('Inside a leaf') + b)

# expl.4 willow and balance
def scale(x, y, w, h):
    return rect(x - w / 2, y, w, h, '#c9ced8', 12) + rect(x - w / 2 - 15, y - 14, w + 30, 18, '#8f8f98', 6) + ball(x, y + h / 2, h * .28, '#fffdf2') + thin(x, y + h / 2, x + h * .14, y + h / 2 - h * .14, RED, 4)
b = scale(190, 410, 170, 100) + rect(140, 360, 100, 40, '#c9803a', 8) + path('M190,360 L190,280', 'none', 5, '#7a5230') + el(170, 270, 24, 10, '#6fbf4a', -30) + el(212, 262, 24, 10, '#6fbf4a', 30) + T(190, 230, 'small willow', 's') + T(190, 550, 'at the start', 's')
b += scale(570, 430, 300, 130) + rect(500, 370, 140, 50, '#c9803a', 8) + path('M570,370 L570,230', 'none', 14, '#7a5230') + ball(570, 190, 62, '#4f9a3a') + ball(522, 215, 40, '#4f9a3a') + ball(618, 215, 40, '#4f9a3a') + T(570, 120, 'the grown tree', 's') + T(570, 585, 'years later', 's')
b += T(400, 575, '', 's')
put('expl.4', title('Tree up a lot, soil down very little') + b)

# expl.5 light rays and bar
b = sun(110, 110, 34) + sleaf(380, 300, 1.3, 0) + carrow(160, 140, 280, 240, '#fffdf2', 12) + carrow(160, 140, 280, 240, '#e0a312', 5)
b += thin(250, 230, 300, 270, '#e8593b', 6) + thin(260, 215, 310, 255, '#4aa3df', 6) + T(110, 190, 'white sunlight', 's')
b += eye if False else (el(690, 430, 46, 28, '#fff') + ball(690, 430, 17, '#4a8a3a') + dot(690, 430, 7)) + thin(480, 330, 650, 420, '#7ab648', 7) + T(620, 370, 'green bounces away', 's')
b += rect(120, 500, 560, 36, '#fffdf2', 6) + rect(120, 500, 11, 36, '#7ab648', 3) + T(400, 575, 'only 1 or 2 parts in every 100 end up as sugar', 's') + T(180, 490, 'light', 's', 'start') if False else ''
b += rect(120, 490, 560, 36, '#fffdf2', 6) + rect(120, 490, 11, 36, '#7ab648', 3) + T(400, 565, 'only 1 or 2 parts in every 100 are stored as sugar', 's')
put('expl.5', title('Most light is not used for sugar') + b)

# expl.6 day and night plant
def pot(x, y, big=1):
    return rect(x - 55, y + 70, 110, 60, '#c9803a', 8) + path(f'M{x},{y + 70} L{x},{y - 20}', 'none', 7, '#4f9a3a') + el(x - 36, y - 4, 36, 15, '#6fbf4a', -25) + el(x + 36, y - 30, 36, 15, '#6fbf4a', 25) + el(x - 20, y - 50, 32, 14, '#6fbf4a', -20)
b = rect(0, 70, 400, 530, '#bfe3f5', 0) + rect(400, 70, 400, 530, '#1d2b4a', 0) + sun(100, 140, 30) + ball(690, 140, 28, '#fff6c8')
b += pot(200, 300) + pot(600, 300)
b += carrow(260, 270, 350, 200, '#7ab648', 12) + carrow(350, 330, 270, 300, '#7ab648', 4) + T(310, 175, 'oxygen out', 's')
b += carrow(660, 340, 740, 270, '#9aa', 5) + carrow(740, 370, 660, 360, '#7ab648', 4) + T(710, 255, 'CO₂ out', 's') if False else ''
LT = lambda x, y, t: f'<text class="s" x="{x}" y="{y}" text-anchor="middle" style="fill:#fff6e0;stroke:#1d2b4a">{t}</text>'
b += carrow(660, 300, 740, 230, '#cfd8e8', 5) + LT(620, 205, 'carbon dioxide out') + carrow(750, 380, 670, 350, '#7ab648', 5) + LT(690, 470, 'small oxygen in') + T(320, 462, 'small oxygen in', 's') + carrow(345, 425, 275, 350, '#7ab648', 4)
b += LT(600, 520, 'night') + T(200, 520, 'day', 's') if False else ''
b += T(200, 530, 'by day', 't') + LT(600, 530, 'by night')
b += carrow(150, 350, 150, 400, '#7ab648', 4) if False else ''
b += carrow(130, 360, 150, 340, '#7ab648', 4) + T(100, 400, 'small oxygen in', 's') if False else ''
put('expl.6', title('The same plant, day and night') + b)

# expl.8 burning vs staircase
b = rect(0, 70, 400, 530, '#fff0d0', 0) + rect(400, 70, 400, 530, '#e8f6df', 0) + thin(400, 70, 400, 600, INK, 4)
b += sugarcube(140, 440, 3) + path('M140,380 C90,300 150,260 140,160 C210,250 200,320 140,380Z', ORG) + path('M140,370 C115,320 150,290 140,240 C175,290 170,330 140,370Z', YEL) + T(200, 515, 'a spoon of sugar burns', 's') + T(200, 545, 'all the energy at once', 's')
st = ''.join(rect(430 + k * 60, 400 - k * 50, 62, 50 + k * 50, '#c9ecb8', 3) for k in range(5))
b += st + ''.join(burst(460 + k * 60, 370 - k * 50, 14, 7, 6, YEL) for k in range(5)) + T(600, 515, 'in a cell: many small steps,', 's') + T(600, 545, 'a little energy at each one', 's')
put('expl.8', title('One big burst or many small steps') + b)

# expl.9 sugar to coins
b = rect(70, 200, 150, 150, '#fffdf2', 10) + T(145, 285, 'sugar', 't') + rect(300, 250, 200, 70, '#c9a468', 8) + T(400, 295, 'cell counter', 's') + carrow(225, 275, 295, 285, INK, 5)
for k, (x, y) in enumerate(((560, 170), (640, 230), (560, 260), (650, 330), (580, 350), (690, 150))):
    b += circ(x, y, 26, '#f6c744') + T(x, y + 6, 'ATP', 's') if False else circ(x, y, 24, '#f6c744') + T(x, y + 6, 'ATP', 's')
b += carrow(505, 285, 535, 270, INK, 5) + T(400, 440, 'one big note, changed into many small coins', 's') + T(400, 480, 'that go to muscle, roots and fireflies', 's')
put('expl.9', title('Sugar changed into energy coins') + b)

# expl.10 mito and bacterium
b = el(280, 300, 240, 190, '#c9ecb8') + ball(240, 270, 44, '#f4a6b8') + mito(330, 360, 1.6, 20) + mito(190, 380, -10 if False else 1.6, -20) + mito(350, 230, 1.6, -30)
b += T(280, 530, 'a large cell', 's') + sc(el(0, 0, 40, 22, '#7ab648') + thin(-20, 0, 20, 0, '#2e6a28', 2), 640, 400, 1.6) + T(640, 480, 'a free bacterium', 's') + dash(430, 360, 580, 390) + T(640, 300, 'same bean shape', 's') + T(640, 330, 'and size', 's')
put('expl.10', title('Mitochondria look like bacteria') + b)

# expl.11 idli batter
b = vessel(150, 160, 90) + T(150, 130, 'at night', 't') + vessel(430, 160, 190, True) + T(430, 130, 'next morning', 't') + carrow(245, 270, 335, 270, INK, 5)
b += zoom(640, 440, 105, ''.join(ball(640 + dx, 440 + dy, r, '#fff') for dx, dy, r in ((-45, -30, 14), (30, -50, 10), (50, 20, 16), (-20, 45, 12))) + rod(610, 450, 30, 30, 11, '#7ab648') + rod(680, 410, -40, 30, 11, '#7ab648') + ball(630, 400, 15, '#e8d8a8') + ball(670, 470, 15, '#e8d8a8'), '#fffdf2')
b += T(540, 580, 'bacteria and yeast make bubbles', 's') + thin(520, 330, 570, 380, INK, 3) + T(250, 470, 'the batter rises to the brim', 's')
put('expl.11', title('Idli batter, overnight') + b)

# expl.14 paddy chain
b = ''.join(path(f'M{70 + k * 14},470 C{70 + k * 14},420 {76 + k * 14},390 {80 + k * 14},340', 'none', 5, '#7ab648') for k in range(3)) + ''.join(el(78 + k * 14, 340, 4, 14, '#e8c84a', 15) for k in range(3))
b += hopper2(240, 420, 1.0) + frog(400, 410, .85) + snake(540, 440, .6) + eagle(700, 300, .9)
for (x1, y1, x2, y2) in ((125, 400, 190, 410), (290, 420, 345, 415), (455, 410, 480, 425), (610, 400, 640, 345)): b += carrow(x1, y1, x2, y2, INK, 6)
b += '<g opacity=".3">' + carrow(280, 395, 500, 435, INK, 4) + carrow(450, 380, 620, 310, INK, 4) + carrow(130, 330, 600, 290, INK, 3) + '</g>'
b += T(100, 520, 'paddy', 's') + T(240, 520, 'grasshopper', 's') + T(400, 520, 'frog', 's') + T(540, 520, 'snake', 's') + T(700, 400, 'eagle', 's') + T(400, 120, 'energy moves along the arrows', 's') + T(400, 570, 'faint lines: other links make it a web, not only a chain', 's')
put('expl.14', title('A paddy food chain') + ground(500) + b)

# expl.15 pyramid
b = rect(100, 360, 600, 150, '#8fcf6a', 6) + T(400, 450, 'grass: 10,000', 't') + rect(210, 220, 380, 140, '#c9803a', 6) + T(400, 300, 'chital: 1,000', 't') + poly([(310, 220), (400, 100), (490, 220)], '#f28c28') + thin(400, 100, 400, 220, INK, 0) + T(400, 190, 'tiger: 100', 's')
put('expl.15', title('Each step up holds less energy') + b + T(400, 565, 'about a tenth is passed on to the next step', 's'))

# expl.16 forest floor
b = ground(380, '#7a5a38') + rect(60, 300, 330, 80, '#8a6a42', 30) + ''.join(path(f'M{x - 40},305 C{x - 30},265 {x + 30},265 {x + 40},305Z', '#e8d8b0') for x in (130, 250, 340))
b += tree(660, 270, 1.0, '#4f9a3a') + ''.join(thin(630 + k * 20, 380, 600 + k * 40, 500, '#c9a468', 4) for k in range(3))
b += sc(path('M-30,0 q15,-14 30,0 t30,0 t30,0', 'none', 12, '#c9803a'), 200, 450) + T(200, 490, 'earthworm', 's') + sc(el(0, 0, 22, 10, '#e8d8b0') + ball(24, 0, 8, '#e8d8b0') + thin(-10, 8, -14, 20, INK, 3) + thin(4, 8, 4, 20, INK, 3), 340, 450, 1.3) + T(340, 490, 'termite', 's')
b += T(220, 270, 'log and fungi', 's') + path('M250,500 C330,555 520,555 600,500', 'none', 6, '#4f9a3a', 'marker-end="url(#a)"') + T(420, 592, 'materials go round again', 's')
b += carrow(700, 190, 745, 110, '#e8593b', 5) + T(690, 90, 'heat leaves', 's')
put('expl.16', title('The forest floor recycles') + b)

# expl.20 seedlings
b = rect(0, 70, 400, 530, '#bfe3f5', 0) + rect(400, 70, 400, 530, '#3a3a4a', 0)
b += rect(60, 470, 280, 120, '#b98a52', 0) + rect(480, 470, 240, 120, '#6a4a2a', 0) + rect(140, 420, 120, 60, '#c9803a', 8) + rect(540, 420, 120, 60, '#c9803a', 8)
b += path('M200,420 C200,330 250,290 300,250', 'none', 12, '#4f9a3a') + el(330, 235, 46, 20, '#6fbf4a', -30) + el(260, 285, 34, 15, '#6fbf4a', 20)
b += path('M600,420 C600,300 610,200 600,140', 'none', 8, '#e8e0a0') + el(588, 130, 14, 8, '#e8d84a', -50) + el(614, 128, 14, 8, '#e8d84a', 50)
b += T(200, 130, 'window sill', 't') + T(600, 108, 'cupboard', 't') + ''.join(carrow(360 + 0, 120 + k * 40, 330, 180 + k * 30, '#e0a312', 5) for k in range(2)) + T(200, 560, 'bends to the light', 's')
LT = lambda x, y, t: f'<text class="s" x="{x}" y="{y}" text-anchor="middle" style="fill:#fff6e0;stroke:#3a3a4a">{t}</text>'
b += LT(600, 560, 'long, pale, tiny yellow leaves')
put('expl.20', title('Light changes how a seedling grows') + b)

# expl.21 candle and mouse
def mouse(x, y, s=1):
    return sc(el(0, 0, 55, 32, '#bfb3a8') + ball(55, 0, 22, '#bfb3a8') + ball(46, -22, 12, '#f4a6b8') + dot(64, -4, 3.5) + ball(78, 4, 4, '#f4a6b8') + path('M-52,6 C-110,10 -120,-30 -150,-20', 'none', 5, '#f4a6b8') + thin(-20, 28, -20, 44, '#f4a6b8', 5) + thin(25, 28, 25, 44, '#f4a6b8', 5), x, y, s)
cand = rect(135, 330, 50, 140, '#fffdf2', 6) + thin(160, 330, 160, 310, INK, 3) + path('M160,310 C135,280 160,260 160,230 C185,260 185,290 160,310Z', ORG) + path('M160,305 C148,285 162,275 160,258 C174,277 172,293 160,305Z', YEL)
b = cand + mouse(600, 400, 1.3) + T(160, 520, 'candle', 't') + T(600, 520, 'mouse', 't')
b += carrow(30, 370, 120, 370, '#f6c744', 5) + T(80, 345, 'fuel', 's') + carrow(30, 430, 120, 430, '#bfe3f5', 5) + T(80, 460, 'oxygen', 's') + carrow(210, 270, 290, 220, RED, 5) + T(260, 200, 'heat', 's')
b += carrow(430, 370, 510, 385, '#f6c744', 5) + T(450, 345, 'food', 's') + carrow(430, 440, 510, 430, '#bfe3f5', 5) + T(460, 470, 'oxygen', 's') + carrow(640, 340, 720, 280, RED, 5) + T(710, 260, 'heat', 's') + T(400, 300, '?', 't')
b += T(400, 575, 'Is a mouse like a candle? What is the same, what differs?', 's')
put('expl.21', title('A candle and a mouse') + b)

# expl.17 deep-sea vent
LT = lambda x, y, t: f'<text class="s" x="{x}" y="{y}" text-anchor="middle" style="fill:#fff6e0;stroke:#1d2b4a">{t}</text>'
b = rect(0, 0, 800, 600, '#1d2b4a', 0) + rect(0, 470, 800, 130, '#3a3340', 0)
b += path('M330,470 L360,300 L440,300 L470,470Z', '#5a4a52') + ''.join(path(f'M{400 + dx},300 q{18 * sg},-40 0,-80 q{-18 * sg},-40 0,-90', 'none', 18, '#9a8a8a') for dx, sg in ((0, 1), (-18, -1), (18, 1)))
for x in (200, 240, 560, 600):
    b += path(f'M{x},480 C{x - 10},400 {x + 10},360 {x},320', 'none', 12, '#fffdf2') + el(x, 312, 8, 20, '#e8200a')
b += ''.join(el(x, 495, 28, 18, '#e8e8e0') for x in (130, 680)) + ''.join(sc(el(0, 0, 26, 16, '#e8593b') + thin(-26, -6, -40, -18, '#e8593b', 5) + thin(26, -6, 40, -18, '#e8593b', 5), x, 520, 1) for x in (300, 500))
b += sc(el(0, 0, 70, 34, '#f6c744') + rect(-20, -52, 40, 24, '#f6c744', 6) + ball(10, 0, 14, '#bfe3f5'), 120, 140) + poly([(190, 150), (330, 220), (330, 80)], '#fff6c8') if False else ''
sub = el(130, 130, 70, 34, '#f6c744') + rect(110, 85, 40, 26, '#f6c744', 6) + ball(150, 130, 14, '#bfe3f5') + '<polygon points="200,130 330,200 330,70" fill="#fff6c8" opacity=".35"/>'
b += sub + LT(130, 195, 'submarine') + LT(210, 440, 'tube worms') + LT(400, 590, 'no sunlight: the energy comes from the hot water') + LT(680, 440, 'clams') + LT(500, 570, 'crabs') if False else sub + LT(130, 195, 'submarine') + LT(190, 290, 'tube worms') + LT(400, 590, 'no sunlight here') + LT(690, 450, 'clams') + LT(580, 290, 'tube worms') if False else sub + LT(130, 195, 'submarine lamps') + LT(200, 290, 'tube worms') + LT(400, 590, 'no sunlight: energy comes from the hot water') + LT(680, 450, 'clams') + LT(400, 255, '') 
put('expl.17', '<text class="t" x="400" y="52" text-anchor="middle" style="fill:#fff6e0;stroke:#1d2b4a">A vent community</text>' + b)

# ================= story of life =================
U = 'sci.evolution.story-of-life.L4'
def trilobite(x, y, s=1, f='#8a7a68', rot=0):
    b = path('M-90,0 C-90,-30 -60,-40 -40,-40 L60,-40 C90,-40 100,-15 100,0 C100,15 90,40 60,40 L-40,40 C-60,40 -90,30 -90,0Z', f)
    b += path('M-90,0 C-90,-30 -60,-40 -40,-40 C-30,-20 -30,20 -40,40 C-60,40 -90,30 -90,0Z', f)
    b += ''.join(thin(-30 + k * 18, -38, -30 + k * 18, 38, INK, 2.5) for k in range(7)) + thin(-30, -13, 90, -13, INK, 2.5) + thin(-30, 13, 90, 13, INK, 2.5) + ball(-62, -18, 5, '#fffdf2') + ball(-62, 18, 5, '#fffdf2')
    return sc(b, x, y, s, rot)
def bee(x, y, s=1, pollen=False):
    b = el(-8, -24, 26, 14, '#cfe8f5', -30) + el(14, -26, 26, 14, '#cfe8f5', 20) + el(0, 0, 40, 24, '#f6c744') + thin(-12, -22, -12, 22, '#2b2b36', 7) + thin(8, -23, 8, 23, '#2b2b36', 7) + ball(42, -2, 15, '#2b2b36') + dot(48, -6, 3, '#fff') + thin(50, -14, 62, -30, INK, 3)
    b += thin(-10, 22, -22, 44, INK, 3) + thin(8, 22, 8, 46, INK, 3) + thin(24, 20, 36, 42, INK, 3)
    if pollen: b += ball(-22, 48, 9, '#f6e23a') + ball(8, 50, 9, '#f6e23a') + ball(36, 46, 8, '#f6e23a')
    return sc(b, x, y, s)
def flower5(x, y, s=1, pc='#f4a6b8'):
    return sc(''.join(sc(el(0, -34, 20, 32, pc), 0, 0, 1, 72 * k) for k in range(5)) + ball(0, 0, 18, '#f6c744'), x, y, s)
def sparrow(x, y, s=1, col='#8a6a4a', op=1):
    return f'<g opacity="{op}">' + sc(el(0, 0, 40, 24, col) + ball(36, -18, 16, col) + poly([(48, -20), (62, -16), (48, -12)], '#e9b44c') + dot(40, -22, 3) + poly([(-36, 0), (-75, 12), (-70, 22), (-30, 10)], col) + thin(-4, 22, -4, 40, '#8a6a4a', 4) + thin(10, 22, 12, 40, '#8a6a4a', 4), x, y, s) + '</g>'
def lizard(x, y, leg, s=1):
    b = path('M-90,10 C-60,0 -20,-10 30,-10 C60,-10 75,-5 90,-14 L88,6 C70,12 55,12 30,12 C-20,16 -60,20 -90,10Z', '#8aa05a') + ball(95, -4, 14, '#8aa05a') + dot(100, -8, 3)
    for lx in (-50, -30, 45, 65): b += thin(lx, 8, lx - leg * .3, 8 + leg, '#8aa05a', 7 if leg > 15 else 6)
    return sc(b, x, y, s)

# term.0 cell as a room
b = circ(400, 300, 210, '#f4e8c0') + f'<circle cx="400" cy="300" r="210" fill="none" stroke="#e8593b" stroke-width="18"/>' + circ(400, 300, 202, 'none') + ball(330, 260, 20, '#c9ecb8') + ball(470, 340, 16, '#bfe3f5') + el(420, 240, 40, 14, '#f4a6b8', 25)
b += T(400, 575, 'a cell: a tiny round room with a skin', 's') + carrow(640, 120, 590, 160, INK, 4) + T(660, 100, 'skin', 's')
put('term.0', title('A cell') + b)

# term.1 fading birds
b = ''.join(sparrow(120 + 110 * k, 300, .9, '#8a6a4a', 1 - k * .14) for k in range(6)) + carrow(100, 420, 700, 420, INK, 5) + T(400, 480, 'going back in time, fainter and fainter', 's') + T(120, 220, 'now', 's')
put('term.1', title('Birds before birds before birds') + b)

# term.2 curd bowls
b = ''
for k in range(5):
    x = 100 + 160 * k; sz = 1.0 - k * .17
    b += bowl(x, 300, 120 * sz, 64 * sz, '#d98a4a', el(x, 302, 60 * sz, 15 * sz, '#fffdf2'))
    if k < 4: b += carrow(x + 68 * sz, 330, x + 160 - 66 * (sz - .17), 330, INK, 4)
b += T(400, 470, 'a spoon of the old curd starts the next bowl', 's')
put('term.2', title('Each batch of curd comes from the one before') + b)

# terms 3-5 digits
put('term.3', title('A one followed by seven zeros') + T(400, 330, '1 0 0 0 0 0 0 0', 't').replace('class="t"', 'class="t" style="font-size:72px"') + T(400, 470, 'one crore (ten million)', 't'))
put('term.4', title('A one followed by five zeros') + T(400, 330, '1 0 0 0 0 0', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(400, 470, 'one lakh (a hundred thousand)', 't'))
put('term.5', title('A very long row of zeros') + ''.join(T(60 + 36 * k, 220 + 90 * r, '0', 't').replace('class="t"', 'class="t" style="font-size:48px"') for r in range(3) for k in range(21)) + T(400, 540, 'and it goes on across the page', 's'))

# term.6 trilobite in stone
b = path('M70,170 C60,100 200,70 400,80 C600,70 740,110 730,230 C740,380 650,500 450,500 C250,510 80,470 70,330Z', '#b0a89a') + trilobite(400, 290, 2.0, '#8a7a68', -10) + ''.join(ball(x, y, 4, '#8f8778') for x, y in ((140, 160), (600, 150), (200, 440), (640, 420)))
put('term.6', title('A fossil in stone') + b + T(400, 560, 'a trilobite pressed into rock', 's'))

# term.7 bird seed virus
b = sparrow(180, 320, 1.8) + el(400, 330, 55, 34, '#8a5a2b', 20) + sc(''.join(thin(0, 0, 34 * math.cos(a), 34 * math.sin(a), INK, 3) + ball(38 * math.cos(a), 38 * math.sin(a), 5, RED) for a in [k * math.pi / 5 for k in range(10)]) + ball(0, 0, 26, '#c9a0e0'), 640, 330, 1.3)
b += T(180, 450, 'bird', 's') + T(400, 450, 'seed', 's') + T(640, 450, 'virus', 's') + T(640, 190, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"') + T(640, 230, 'alive or not?', 's')
put('term.7', title('Is everything here alive?') + b)

# term.8 capsid beside cell
ico = poly([(120, 300), (180, 230), (270, 240), (310, 320), (260, 390), (170, 385)], '#c9a0e0') + thin(180, 230, 220, 310, INK, 2.5) + thin(270, 240, 220, 310, INK, 2.5) + thin(120, 300, 220, 310, INK, 2.5) + thin(310, 320, 220, 310, INK, 2.5) + thin(260, 390, 220, 310, INK, 2.5) + thin(170, 385, 220, 310, INK, 2.5)
b = ico + T(215, 450, 'virus capsule', 's') + el(560, 310, 190, 150, '#c9ecb8') + ball(570, 310, 50, '#f4a6b8') + T(560, 510, 'a much bigger cell', 's')
put('term.8', title('A capsule next to a cell') + b)

# term.9 beads four colours
b = thin(90, 300, 710, 300, INK, 4) + ''.join(ball(110 + 52 * k, 300, 22, ['#e8593b', '#4aa3df', '#f6c744', '#7ab648'][k % 4]) for k in range(12)) + ''.join(T(110 + 52 * k, 308, 'ACGU'[k % 4], 's') for k in range(12))
put('term.9', title('A chain of four kinds of beads') + b + T(400, 440, 'the order of the colours is a message', 's'))

# term.10 DNA ladder
put('term.10', title('A twisted ladder') + sc(dna(0, 0, 330), 400, 300, 1.6) + T(400, 460, 'coloured steps hold the message', 's'))

# term.11 folded protein
pts = [(300, 400), (260, 340), (310, 290), (380, 320), (430, 260), (500, 300), (470, 370), (540, 410), (600, 360), (590, 290), (520, 230), (440, 170), (370, 190), (330, 240)]
b = f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}"/>' + ''.join(ball(x, y, 22, ['#4aa3df', '#f6c744', '#e8593b', '#7ab648'][k % 4]) for k, (x, y) in enumerate(pts))
put('term.11', title('A chain folded into a small machine') + b + T(400, 540, 'the folded shape does the work', 's'))

# term.12 ribosome reading thread
b = path('M60,330 C200,260 300,380 400,320 C500,260 600,390 740,320', 'none', 6, '#e8593b')
b += ''.join(ball(95 + 62 * k, 322 + (-1) ** k * 12, 9, ['#4aa3df', '#f6c744', '#7ab648', '#e8593b'][k % 4]) for k in range(11))
b += el(400, 300, 70, 40, '#8a7ac9') + el(400, 245, 50, 36, '#6a5ab8') + T(400, 460, 'a small two-part machine', 's') + T(400, 495, 'reads the thread, step by step', 's')
put('term.12', title('A machine reads a thread') + b)

# term.13 water molecule
b = thin(400, 280, 310, 380, INK, 8) + thin(400, 280, 490, 380, INK, 8) + ball(400, 280, 70, '#e8593b') + ball(310, 390, 42, '#fffdf2') + ball(490, 390, 42, '#fffdf2')
put('term.13', title('Water: three balls joined') + b + T(400, 510, 'one big ball and two small', 's'))

# term.14 cell with skin
b = circ(400, 300, 200, '#e8f3d4') + '<circle cx="400" cy="300" r="200" fill="none" stroke="#e8593b" stroke-width="22"/>' + ball(340, 260, 24, '#f4a6b8') + ball(440, 350, 18, '#bfe3f5') + T(400, 575, 'the skin keeps the inside in', 's') + carrow(660, 110, 590, 170, INK, 4) + T(680, 95, 'skin', 's')
put('term.14', title('A cell has a skin') + b)

# term.15 rods in milk drop
b = path('M400,80 C300,250 260,330 300,420 C340,490 460,490 500,420 C540,330 500,250 400,80Z', '#fffdf2') + ''.join(rod(x, y, a, 40, 14, '#7ab648') for x, y, a in ((370, 380, 20), (430, 340, 70), (400, 430, 160), (360, 300, 110)))
put('term.15', title('Bacteria in a drop of milk') + b + T(400, 560, 'a few rod-shaped cells', 's'))

# term.16 hot spring cell
b = rect(0, 300, 800, 300, '#8a6a42', 0) + path('M80,300 C100,400 300,460 400,460 C500,460 700,400 720,300Z', '#8ad0d8') + ''.join(path(f'M{x},290 q-20,-40 0,-80 q20,-40 0,-80', 'none', 6, '#cfd8e8') for x in (250, 400, 550))
b += circ(400, 395, 56, '#c9ecb8') + ball(400, 395, 18, '#f4a6b8') + T(400, 540, 'a single cell in a steaming hot spring', 's')
put('term.16', title('Life in very hot water') + b)

# term.17 stromatolite cut
b = rect(0, 450, 800, 150, '#b0a89a', 0) + path('M180,450 C170,260 300,200 400,200 C500,200 630,260 620,450Z', '#c9a468') + ''.join(path(f'M{190 + k * 12},450 C{185 + k * 14},{290 + k * 26} 300,{240 + k * 22} 400,{240 + k * 22} C500,{240 + k * 22} {620 - k * 14},{290 + k * 26} {610 - k * 12},450', 'none', 3) for k in range(1, 6))
b += T(400, 560, 'a stone mound cut in half: layer on layer', 's')
put('term.17', title('A stromatolite') + b)

# term.18 pond film
b = rect(0, 220, 800, 380, '#8ac0d8', 0) + rect(0, 220, 800, 40, '#6fbf4a', 0) + ''.join(ball(40 + 50 * k, 238, 14, '#4f9a3a') for k in range(16)) + T(400, 330, 'a green film on the pond', 's')
put('term.18', title('Tiny green cells together') + b + zoom(400, 450, 90, ''.join(ball(400 + dx, 450 + dy, 15, '#4f9a3a') for dx, dy in ((-40, -20), (10, -40), (40, 10), (-10, 30), (-50, 30))), '#e8f6df') + thin(400, 260, 400, 360, INK, 3))

# term.20 banded rock
b = path('M120,200 C120,120 300,100 460,110 C640,120 700,200 690,330 C680,470 540,510 380,500 C220,490 130,430 120,200Z', '#b0a89a')
bands = ['#a83a2a', '#7a7a82', '#a83a2a', '#6a6a72', '#c0503a', '#7a7a82', '#a83a2a']
for k, c in enumerate(bands):
    b += f'<path d="M{110 + k * 4},{150 + k * 55} C300,{120 + k * 55 + 20} 500,{170 + k * 55 - 20} {700 - k * 4},{150 + k * 55}" fill="none" stroke="{c}" stroke-width="24" stroke-linecap="butt" clip-path="url(#rk)"/>'
b = '<clipPath id="rk"><path d="M120,200 C120,120 300,100 460,110 C640,120 700,200 690,330 C680,470 540,510 380,500 C220,490 130,430 120,200Z"/></clipPath>' + b + '<path class="o n" d="M120,200 C120,120 300,100 460,110 C640,120 700,200 690,330 C680,470 540,510 380,500 C220,490 130,430 120,200Z"/>'
put('term.20', title('A rock with red and grey stripes') + b + T(400, 565, 'banded iron rock', 's'))

# term.21 ozone layer
b = rect(0, 380, 800, 220, '#4aa3df', 0) + path('M0,390 C200,380 600,380 800,390 L800,600 L0,600Z', '#4a8a3a') + path('M0,300 C200,260 600,260 800,300 L800,330 C600,290 200,290 0,330Z', '#7ab0f0')
b += sun(110, 90, 36) + ''.join(carrow(190 + 60 * k, 100 + 15 * k, 260 + 90 * k, 250 + 4 * k, '#e0a312', 6) for k in range(3)) + T(560, 150, 'the Sun\'s harmful rays stop here', 's') + T(400, 330, 'a thin blue layer', 's') + T(400, 520, 'Earth', 't')
put('term.21', title('A thin blue layer above the Earth') + b)

# term.22 cell sugar energy leaving
b = circ(400, 300, 170, '#c9ecb8') + mito(400, 300, 1.6) + cube if False else circ(400, 300, 170, '#c9ecb8') + mito(400, 300, 1.8) + rect(60, 250, 70, 70, '#fffdf2', 6) + T(95, 295, 'sugar', 's') + carrow(135, 285, 235, 295, INK, 5)
b += ''.join(burst(660, 160 + 120 * k, 30, 14, 8, YEL) + carrow(560, 250 + 20 * k, 625, 165 + 120 * k, '#e0a312', 4) for k in range(2)) + T(660, 480, 'energy leaves', 's')
put('term.22', title('A cell frees the energy in sugar') + b)

# term.23 cell with mitochondria
b = circ(400, 300, 230, '#c9ecb8') + ''.join(mito(400 + 120 * math.cos(a), 300 + 110 * math.sin(a), 1.8, math.degrees(a) + 90) for a in [k * 2 * math.pi / 4 + .6 for k in range(4)]) + ball(400, 300, 36, '#f4a6b8')
put('term.23', title('Small rods with folded walls') + b + T(400, 575, 'inside the cell', 's'))

# term.24 leaf cell
b = rect(150, 100, 500, 380, '#c9ecb8', 40) + rect(180, 130, 440, 320, '#e8f6df', 30) + ''.join(chloro(x, y, 1.8, r) for x, y, r in ((270, 220, 20), (400, 200, -10), (520, 230, 30), (290, 360, -25), (430, 380, 10), (540, 350, -20)))
put('term.24', title('A leaf cell with green bodies') + b + T(400, 535, 'little green bodies make food from light', 's'))

# term.25 root and fungus
b = ground(260, '#7a5a38') + path('M400,260 C400,320 360,380 330,470', 'none', 22, '#c9a468') + path('M400,260 C410,330 450,390 500,470', 'none', 22, '#c9a468') + path('M400,260 C400,340 400,400 400,500', 'none', 22, '#c9a468')
b += ''.join(path(f'M{400 + dx * .6},{300 + k * 40} q{dx * .3},{-20} {dx},{k * 14 - 10}', 'none', 3, '#fffdf2') for k, dx in ((0, -90), (1, 80), (2, -110), (3, 100), (4, -70), (1, -120), (2, 120)))
b += rect(385, 120, 30, 150, '#7a5230', 4) + T(400, 560, 'white fungus threads wrap the root', 's')
put('term.25', title('Roots and fungus threads') + b)

# term.26 body of cells
cols = ['#f4a6b8', '#bfe3f5', '#f6c744', '#c9ecb8', '#c9a0e0', '#f28c28']
b = ''.join(ball(400 + 150 * math.cos(a) * r, 300 + 110 * math.sin(a) * r, 30, cols[(k * 7) % 6]) for k, (a, r) in enumerate(((i * 0.9, .25 + (i % 4) * .22) for i in range(26))))
put('term.26', title('A body made of many kinds of cells') + b + T(400, 540, 'different cells, different jobs', 's'))

# term.28 rock layer fossils
b = rect(0, 130, 800, 460, '#b0a89a', 0)
for k in range(5): b += thin(0, 130 + k * 90, 800, 130 + k * 90, '#8a8478', 3)
b += trilobite(150, 200, .6) + trilobite(560, 380, .7, '#8a7a68', 20)
snail = lambda x, y: sc(path('M0,0 C-30,-20 -10,-50 20,-35 C40,-20 20,10 0,0Z', '#d9c8a8') + el(12, -26, 8, 8, '#bfa888'), x, y, 1.4)
b += snail(330, 240) + snail(640, 215) + snail(230, 520)
b += sc(''.join(path(f'M0,0 L{26 * math.cos(a)},{26 * math.sin(a)}', 'none', 4, '#d9c8a8') for a in [k * math.pi / 3 for k in range(6)]) + ball(0, 0, 8, '#d9c8a8'), 420, 480) + sc(path('M-50,0 C-20,-30 20,-30 50,0 C20,30 -20,30 -50,0Z', '#d9c8a8') + thin(-50, 0, 50, 0, INK, 2), 650, 520) + sc(path('M-40,0 L40,0 C30,-30 -30,-30 -40,0Z', '#d9c8a8') + thin(-20, 0, -20, -22, INK, 2) + thin(0, 0, 0, -26, INK, 2) + thin(20, 0, 20, -22, INK, 2), 140, 380)
put('term.28', title('Many kinds of small animals in one layer') + b)

# term.29 mushroom threads in soil
b = ground(330, '#7a5a38') + rect(385, 220, 30, 120, '#f3e6c8', 4) + path('M320,225 C320,140 480,140 480,225Z', '#e8593b') + ''.join(ball(x, y, 6, '#fffdf2') for x, y in ((380, 180), (430, 170), (410, 205)))
b += ''.join(path(f'M400,340 Q{400 + dx * .5},{390} {400 + dx},{430 + dy}', 'none', 3.5, '#fffdf2') for dx, dy in ((-280, 60), (-200, 100), (-120, 120), (-50, 140), (60, 140), (140, 110), (220, 90), (300, 50)))
put('term.29', title('A mushroom and the threads below') + b + T(400, 575, 'most of the fungus is the white threads in the soil', 's'))

# term.30 rock salt and soil
b = poly([(90, 380), (150, 290), (270, 270), (340, 340), (320, 440), (180, 460)], '#fffdf2') + thin(150, 290, 190, 370, INK, 2.5) + thin(270, 270, 190, 370, INK, 2.5) + thin(340, 340, 190, 370, INK, 2.5) + thin(90, 380, 190, 370, INK, 2.5) + thin(180, 460, 190, 370, INK, 2.5)
b += path('M440,450 C430,380 480,340 560,330 C640,340 700,390 690,450Z', '#7a5a38') + ''.join(ball(x, y, 5, c) for x, y, c in ((500, 410, '#5a3a1a'), (580, 390, '#9a7a4a'), (630, 430, '#5a3a1a'), (550, 430, '#9a7a4a'), (470, 435, '#9a7a4a')))
put('term.30', title('Rock salt and a handful of soil') + b + T(210, 520, 'rock salt', 's') + T(565, 520, 'soil', 's'))

# term.31 fern spores
b = path('M400,540 L400,120', 'none', 8, '#4f7a2e')
for k in range(7):
    y = 190 + k * 52; w = 150 - k * 8 if k else 100
    for sg in (-1, 1):
        b += el(400 + sg * w * .6, y + 18, w * .6, 15, '#6fbf4a', -sg * 15) + ''.join(ball(400 + sg * (w * .25 + j * w * .22), y + 22 - sg * 0, 5, '#8a5a2b') for j in range(3))
b += ''.join(ball(x, y, 3, '#8a5a2b') for x, y in ((250, 120), (300, 90), (520, 100), (570, 140), (200, 170), (610, 190), (460, 70), (340, 60))) + T(400, 575, 'dots on the underside; tiny specks drift away', 's')
put('term.31', title('A fern leaf and its specks') + b)

# term.32 seed cut open
b = path('M250,300 C250,170 550,170 550,300 C550,430 250,430 250,300Z', '#c9a468') + path('M270,300 C270,200 530,200 530,300 C530,400 270,400 270,300Z', '#fff2c8')
b += path('M330,340 C330,300 350,270 370,260', 'none', 8, '#7ab648') + el(360, 250, 20, 10, '#6fbf4a', 30) + el(345, 262, 16, 8, '#6fbf4a', 60) + path('M330,340 C320,360 310,370 300,380', 'none', 6, '#e8d8b0')
b += T(570, 200, 'tiny plant', 's') + carrow(560, 215, 400, 255, INK, 4) + T(580, 400, 'pack of food', 's') + carrow(565, 380, 480, 330, INK, 4) + T(400, 540, 'a seed cut open', 's')
put('term.32', title('Inside a seed') + b)

# term.33 bee with pollen
b = bee(400, 280, 3.2, True) + T(400, 560, 'yellow dust (pollen) on her legs', 's')
put('term.33', title('A bee carries pollen') + b)

# term.34 flower and bee
b = rect(392, 340, 16, 230, '#4f9a3a', 4) + el(340, 440, 60, 22, '#6fbf4a', 30) + flower5(400, 290, 2.6, '#f4a6b8') + bee(640, 170, 1.4) + carrow(580, 190, 520, 240, INK, 5)
put('term.34', title('A bee comes to the flower') + b)

# term.35 trilobite pencil faded
b = f'<clipPath id="tl"><rect x="0" y="0" width="420" height="600"/></clipPath><g opacity=".9" clip-path="url(#tl)">' + trilobite(400, 300, 2.3, 'none') + '</g>'
b += '<g opacity=".25">' + trilobite(400, 300, 2.3, 'none') + '</g>'
b += poly([(120, 500), (350, 440), (365, 465), (135, 525)], '#f6c744') + poly([(350, 440), (395, 428), (410, 452), (365, 465)], '#f4a6b8') + poly([(120, 500), (135, 525), (95, 520)], '#e8c88a')
b = '<g style="stroke:#6a6a72">' + b + '</g>'
put('term.35', title('A trilobite, half faded') + b + T(400, 575, 'drawn in pencil, fading away', 's'))

# term.36 trilobite fossil three parts
b = path('M60,170 C60,100 300,70 400,80 C560,80 740,120 740,250 C750,430 600,520 400,520 C220,520 60,470 60,330Z', '#b0a89a') + trilobite(400, 300, 2.5, '#8a7a68')
b += thin(205, 260, 205, 210, INK, 3) + T(210, 190, 'head', 's') + T(400, 190, 'middle', 's') + T(600, 190, 'tail', 's') + thin(400, 215, 400, 250, INK, 3) + thin(600, 210, 600, 250, INK, 3)
put('term.36', title('A trilobite fossil') + b + T(400, 565, 'three parts: head, middle and tail', 's'))

# term.37 fruits on a plate
amla = lambda x, y: ball(x, y, 34, '#b6d86a') + ''.join(thin(x, y - 30, x, y + 30, '#8fb84a', 2) if False else thin(x - 34 + 0, y, x + 34, y, '#8fb84a', 0) for _ in (0,))
b = el(400, 410, 300, 80, '#fffdf2') + el(400, 400, 230, 54, '#f1eadb')
b += ball(280, 380, 52, '#b6d86a') + ''.join(thin(280 - 52 + 0, 400, 280 + 0, 400 - 0, '#8fb84a', 0) for _ in (0,)) + el(400, 360, 70, 56, '#c9e08a') + ball(400, 310, 8, '#7a9a3a') + el(540, 380, 60, 40, '#f6e23a', 20) + poly([(596, 376), (610, 384), (594, 390)], '#f6e23a')
b += T(280, 500, 'amla', 's') + T(400, 500, 'guava', 's') + T(540, 500, 'lemon', 's') if False else T(280, 545, 'amla', 's') + T(400, 545, 'guava', 's') + T(540, 545, 'lemon', 's')
put('term.37', title('Amla, guava and lemon') + b)

# term.39 lizard to snake
b = lizard(220, 190, 34, 1.2) + lizard(220, 310, 10, 1.2) + path('M110,440 C200,400 300,490 400,440 C480,400 560,470 640,430', 'none', 20, '#8aa05a') + ball(650, 428, 16, '#8aa05a') + dot(656, 424, 3.5)
b += T(620, 200, 'four legs', 's') + T(620, 320, 'tiny legs', 's') + T(400, 520, 'no legs', 's') + T(400, 570, 'one kind of body, changing step by step', 's')
put('term.39', title('From lizard shapes to a snake shape') + b)

# term.40 big and small wings
b = ground(480, '#8fcf6a') + sc(el(0, 0, 55, 30, '#8a6a4a') + ball(50, -22, 18, '#8a6a4a') + poly([(62, -24), (80, -18), (62, -14)], '#e9b44c') + dot(54, -26, 3) + el(-25, -35, 70, 26, '#6a4a2a', -55) + thin(-4, 28, -4, 55, '#8a6a4a', 5) + thin(12, 28, 14, 55, '#8a6a4a', 5), 190, 400, 1.2)
b += sc(el(0, 0, 60, 34, '#6a5a4a') + ball(56, -24, 18, '#6a5a4a') + poly([(68, -26), (86, -20), (68, -16)], '#e9b44c') + dot(60, -28, 3) + path('M-10,0 C-30,10 -10,26 10,10Z', '#5a4a3a') + thin(-4, 32, -4, 60, '#8a6a4a', 5) + thin(12, 32, 14, 60, '#8a6a4a', 5), 560, 400, 1.2)
b += ''.join(el(x, 470, 18, 13, '#f6e27a') + ball(x + 14, 460, 7, '#f6e27a') for x in (440, 500, 640, 690)) + T(190, 540, 'large wings', 's') + T(580, 540, 'small wings, more chicks', 's')
put('term.40', title('Two birds, two ways of living') + b)

# term.41 flasks
b = ''
cols = ['#bfe3f5', '#cfeab8', '#f8d3c4', '#e8d8f5', '#fff2c8']
for k in range(5):
    x = 110 + 145 * k
    b += path(f'M{x - 20},230 L{x - 20},300 L{x - 62},410 Q{x - 66},440 {x - 30},440 L{x + 30},440 Q{x + 66},440 {x + 62},410 L{x + 20},300 L{x + 20},230Z', '#f3f8ff') + path(f'M{x - 40},360 L{x + 40},360 L{x + 62},410 Q{x + 66},440 {x + 30},440 L{x - 30},440 Q{x - 66},440 {x - 62},410Z', cols[k]) + rect(x - 24, 218, 48, 16, '#c9ced8', 4)
    b += ''.join(ball(x - 20 + 20 * j, 400 + 14 * (j % 2), 6, ['#e8593b', '#4aa3df', '#f6c744'][(j + k) % 3]) for j in range(3))
b += burst(110 + 145 * 3, 180, 30, 14, 8, YEL) + T(110 + 145 * 3, 190, '', 's') + T(110 + 145 * 3, 500, 'the best', 't') + T(400, 560, 'each flask: a slightly different protein', 's')
put('term.41', title('Trying many small changes') + b)

# expl.0 sparrow line
b = ''.join(sparrow(70 + 72 * k, 330, .3 + k * .08, '#8a6a4a', 0.15 + k * .08) for k in range(7)) + sparrow(690, 330, 1.2) + T(690, 430, 'today', 's') + T(260, 430, 'parents, grandparents, and their parents...', 's')
b += thin(60, 480, 740, 480, INK, 3) + T(400, 530, 'one unbroken line, no first sparrow', 's')
put('expl.0', title('A line of sparrows, back and back') + b)

# expl.4 protocell
def bub2(x, y, r): return circ(x, y, r, '#fff6e0') + f'<circle cx="{x}" cy="{y}" r="{r - 12}" fill="#e8f6df" stroke="{INK}" stroke-width="3"/>'
def rnas(x, y): return path(f'M{x - 30},{y} q10,-20 20,0 t20,0 t20,0', 'none', 4, '#e8593b')
b = bub2(230, 300, 130) + rnas(230, 280) + rnas(230, 330) + rnas(215, 305) + T(230, 480, 'a bubble with a double skin', 's') + T(230, 515, 'and RNA inside', 's')
b += carrow(380, 300, 450, 300, INK, 5) + el(580, 300, 90, 60, '#fff6e0') + el(670, 300, 90, 60, '#fff6e0') + el(580, 300, 78, 48, '#e8f6df') + el(670, 300, 78, 48, '#e8f6df') + rnas(580, 300) + rnas(670, 300) + T(620, 400, 'pinching into two', 's')
put('expl.4', title('A bubble that can divide') + b)

# expl.5 stromatolite sea
b = rect(0, 330, 800, 270, '#8ac0d8', 0) + rect(0, 520, 800, 80, '#c9b88a', 0) + ''.join(path(f'M{x - 70},520 C{x - 70},430 {x + 70},430 {x + 70},520Z', '#c9a468') + ''.join(path(f'M{x - 60 + k * 8},520 C{x - 55 + k * 8},{465 + k * 8} {x + 55 - k * 8},{465 + k * 8} {x + 60 - k * 8},520', 'none', 2.5) for k in range(3)) for x in (110, 260, 400))
b += zoom(600, 220, 130, ''.join(thin(480, y, 720, y, '#4f9a3a', 5) for y in (170, 200, 230, 260)) + ''.join(ball(520 + 50 * k, y + 14, 5, '#e8d8b0') for k in range(5) for y in (170, 230)) + ''.join(ball(540 + 40 * k, 200 + 14, 5, '#c9a468') for k in range(4)), '#fffdf2') + dash(450, 460, 540, 300, 3)
b += T(300, 565, 'rounded layered mounds in a shallow sea', 's') + T(600, 380, 'threads of bacteria', 's') + T(600, 410, 'trap sand grains', 's')
put('expl.5', title('Mounds built by bacteria') + b)

# expl.6 banded rock + tawa
b = '<clipPath id="bk"><rect x="60" y="150" width="330" height="260" rx="8"/></clipPath>' + ''.join(f'<rect x="60" y="{150 + k * 37}" width="330" height="37" fill="{["#a83a2a", "#7a7a82"][k % 2]}" clip-path="url(#bk)"/>' for k in range(7)) + '<rect class="o n" x="60" y="150" width="330" height="260" rx="8"/>'
b += T(225, 450, 'cut block of banded rock', 's') + el(620, 420, 120, 36, '#9a9aa8') + el(620, 412, 100, 26, '#7a7a88') + rect(730, 410, 60, 14, '#7a5a38', 5) + T(620, 480, 'a steel tawa', 's')
b += ''.join(ball(480 + 40 * k, 260 - (k % 2) * 30, 22, '#4f9a3a') for k in range(3)) + T(560, 220, 'tiny green cells in the sea', 's') if False else ''
b += ball(470, 180, 18, '#4f9a3a') + ball(510, 200, 14, '#4f9a3a') + T(580, 150, 'tiny green cells', 's') + T(580, 180, 'in the sea', 's') + ''.join(ball(480 + 36 * k, 300 - 14 * k, 10, '#fff') for k in range(3)) + T(620, 310, 'oxygen bubbles', 's') + carrow(430, 330, 400, 360, RED, 5) + T(480, 360, 'rust', 's')
put('expl.6', title('Red stripes tell a story') + b)

# expl.7 oxygen: split
b = rect(0, 70, 400, 530, '#3a3340', 0) + rect(400, 70, 400, 530, '#e8f6df', 0)
LT = lambda x, y, t: f'<text class="s" x="{x}" y="{y}" text-anchor="middle" style="fill:#fff6e0;stroke:#3a3340">{t}</text>'
b += ''.join(ball(60 + 70 * k, 150 + (k % 3) * 30, 18, '#fff') for k in range(5)) + ''.join(circ(x, y, 26, '#c9c0d8') for x, y in ((90, 440), (200, 480), (300, 450))) + ''.join(carrow(x, y, x + 20, y + 40, INK, 3) for x, y in ()) 
b += ''.join(carrow(x, 330, x, 400, '#bfe3f5', 4) for x in (120, 250, 340)) + LT(200, 540, 'cells shrink away from oxygen')
b += circ(600, 330, 80, '#f4c6a0') + mito(600, 330, 1.4) + ''.join(carrow(480 + 0, 240 + 40 * k, 540, 280 + 20 * k, '#bfe3f5', 4) for k in range(3)) + ''.join(burst(x, y, 16, 8, 8, YEL) for x, y in ((700, 250), (710, 400), (500, 440), (690, 320))) + T(600, 540, 'a cell uses oxygen and gets energy', 's')
put('expl.7', title('Oxygen: poison for some, fuel for others') + b)

# expl.11 shore to forest
b = rect(0, 330, 800, 270, '#8a6a42', 0) + rect(0, 300, 300, 40, '#8ac0d8', 0) + path('M0,340 L260,340 L260,310 L0,310Z', '#8ac0d8')
b = rect(0, 380, 800, 220, '#8a6a42', 0) + rect(0, 380, 160, 30, '#8ac0d8', 0) + T(80, 360, 'water', 's')
b += ''.join(el(200 + 20 * k, 372, 18, 7, '#6fbf4a') for k in range(2))
for x in (300, 340): b += path(f'M{x},380 L{x},350 M{x},362 L{x - 12},346 M{x},362 L{x + 12},346', 'none', 5, '#4f9a3a')
b += ''.join(path(f'M{x},380 L{x},300 M{x},330 L{x - 22},300 M{x},330 L{x + 22},300 M{x},310 L{x},280', 'none', 6, '#4f9a3a') for x in (450, 490))
b += rect(640, 220, 24, 160, '#7a5230', 4) + ball(652, 190, 60, '#4f9a3a') + ball(612, 220, 40, '#4f9a3a') + ball(692, 220, 40, '#4f9a3a')
b += ''.join(path(f'M{x},{y} Q{(x + 650) / 2},{y + 40} 650,{y + 10 if False else 400 + 10}', 'none', 3, '#fffdf2') for x, y in ((210, 395), (320, 395), (470, 395)))
b += T(250, 330, 'flat plants', 's') + T(470, 250, 'forked stems', 's') + T(652, 120, 'tree', 's') + T(450, 520, 'white fungal threads join their bases underground', 's')
put('expl.11', title('Plants take the land, with fungi') + b)

# expl.19 bacterium path
b = ''.join(ball(660 + 30 * math.cos(a) * r, 300 + 80 * math.sin(a) * r, 5, '#f6c744') for a, r in ((k * 1.1, .2 + (k % 5) * .18) for k in range(30))) + path('M600,300 q60,-60 120,0 q-20,80 -80,70 q-70,-10 -40,-70Z', 'none', 0)
b = path('M600,200 C660,170 740,200 720,260 C740,340 660,400 600,370 C540,340 560,230 600,200Z', '#fff2c8') + ''.join(ball(630 + 22 * ((k * 5) % 7), 220 + 22 * ((k * 3) % 8), 4, '#f6c744') for k in range(18)) + T(660, 440, 'sugar cloud', 's')
pts = [(90, 460), (140, 410), (200, 440), (180, 360), (260, 380), (250, 320), (330, 350), (330, 290), (420, 300), (440, 260), (520, 290), (570, 280)]
b += f'<polyline class="o n" points="{" ".join(f"{x},{y}" for x, y in pts)}" style="stroke:#7ab648;stroke-width:5"/>' + ''.join(ball(x, y, 6, '#e8593b') for x, y in ((140, 410), (180, 360), (250, 320), (330, 290), (440, 260))) + rod(590, 276, -20, 40, 15, '#7ab648')
b += T(150, 500, 'start', 's') + T(300, 230, 'red dots: stop, tumble, turn', 's') + T(400, 570, 'more steps toward the sugar than away', 's')
put('expl.19', title('A bacterium finds the sugar') + b)

# expl.21 loop of three steps
b = box(400, 140, 280, 56, 'copy with small changes', '#fff6c8') + box(620, 320, 160, 56, 'test', '#fffdf2') + box(180, 320, 180, 56, 'keep the best', '#cfeab8')
b += carrow(520, 175, 600, 285, INK, 5) + carrow(535, 330, 285, 330, INK, 5) + carrow(160, 285, 270, 175, INK, 5)
box_ = rect(630, 430, 90, 130, '#4aa3df', 8) + T(675, 475, 'wash', 's') + T(675, 505, 'powder', 's')
bottle = rect(70, 430, 60, 100, '#8ad0d8', 8) + rect(80, 410, 40, 24, '#e8593b', 4) + rect(76, 460, 48, 36, '#fffdf2', 3)
put('expl.21', title('Copy, test, keep the best') + b + box_ + bottle + T(100, 565, 'medicine', 's') + T(675, 585, 'washing powder', 's') + T(400, 440, 'round and round, many times', 's'))

# ================= how toys work =================
U = 'sci.forces.how-toys-work.L4'
def top(x, y, s=1, rot=0, cols=('#4aa3df', '#f6c744')):
    b = poly([(-50, -20), (50, -20), (0, 70)], cols[0]) + rect(-50, -36, 100, 22, cols[1], 6) + rect(-6, -78, 12, 44, '#a9794a', 3) + thin(-48, 6, 48, 6, cols[1], 6) if False else poly([(-52, -10), (52, -10), (0, 76)], cols[0]) + rect(-54, -30, 108, 26, cols[1], 8) + rect(-6, -74, 12, 46, '#a9794a', 3) + poly([(-14, 66), (14, 66), (0, 90)], '#8f8f98')
    return sc(b, x, y, s, rot)
def car(x, y, s=1, f='#e8593b', cut=False):
    b = path('M-90,0 L-90,-30 C-60,-34 -50,-62 -10,-62 L40,-62 C60,-62 70,-34 90,-30 L90,0Z', f) + rect(-40, -56, 36, 24, '#bfe3f5', 4) + rect(4, -56, 36, 24, '#bfe3f5', 4)
    b += ball(-52, 4, 22, '#2b2b36') + ball(52, 4, 22, '#2b2b36') + ball(-52, 4, 9, '#c9ced8') + ball(52, 4, 9, '#c9ced8')
    return sc(b, x, y, s)
def spring(x, y, w, n=7, h=26, col='#8f8f98'):
    pts = []
    for k in range(n * 2 + 1): pts.append((x + w * k / (n * 2), y + (h if k % 2 else -h)))
    return f'<polyline class="o n" points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" style="stroke:{col};stroke-width:5"/>'
def gline(y=470, f='#8a6a42'): return rect(-10, y, 820, 600 - y + 10, f, 0)

# term.0 falling ball
b = gline(470, '#c9a468') + ''.join(ball(400, y, 34, c) for y, c in ((120, '#e8593b'),)) + dash(400, 160, 400, 395, 3) + carrow(500, 180, 500, 400, INK, 7) + ball(400, 436, 34, '#e8593b') + T(560, 300, 'it falls', 't') + T(400, 570, 'Every time you let go, it falls', 's')
put('term.0', title('Let go of a ball') + b)

# term.1 fair race
b = path('M60,200 L740,440 L740,470 L60,230Z', '#d9a35f') + thin(190, 180, 190, 300, RED, 5) + T(190, 160, 'same start line', 's')
def bottle(x, y, fill, rot=0): return sc(rect(-20, -50, 40, 100, '#f3f8ff', 10) + rect(-20, -10, 40, 60, fill, 8) + rect(-8, -66, 16, 18, '#e8593b', 3), x, y, 1, rot)
b += bottle(235, 235, '#bfe3f5', 22) + bottle(325, 267, '#c9a468', 22) + T(215, 345, 'water', 's') + T(335, 390, 'sand', 's') + T(560, 500, 'same board, same line:', 's') + T(560, 530, 'only what is inside differs', 's')
put('term.1', title('A fair race') + b)

# term.2 coin
coin2 = lambda x, y, l: ball(x, y, 44, '#e9b44c') + T(x, y + 8, l, 's')
b = sc(rect(-10, -48, 20, 96, '#e9b44c', 4), 130, 340) + T(130, 440, 'on its edge', 's') + T(130, 250, 'once', 's')
b += coin2(340, 340, 'H') + coin2(470, 340, 'T') + coin2(600, 340, 'H') + T(470, 440, 'toss three more times', 's') + T(470, 250, 'then?', 's')
put('term.2', title('Was it a fluke?') + b + T(400, 540, 'one odd result: check it again', 's'))

# term.3 ball hits skittle
b = gline(450, '#d9a35f') + ball(160, 400, 44, '#e8593b') + ''.join(thin(40, 380 + 20 * k, 100, 380 + 20 * k, INK, 3) for k in range(3)) + carrow(210, 400, 380, 400, INK, 6)
pin = lambda x, y, r: sc(path('M-14,40 L-20,-10 C-20,-40 -8,-40 -8,-52 C-8,-64 8,-64 8,-52 C8,-40 20,-40 20,-10 L14,40Z', '#fffdf2') + rect(-16, -6, 32, 10, '#e8593b', 2), x, y, 1.2, r)
b += pin(470, 400, 0) + pin(660, 390, 40) + carrow(540, 360, 600, 350, '#e0a312', 5) + T(250, 350, 'energy', 's') + T(660, 300, 'moves on', 's')
put('term.3', title('A rolling ball gives energy to a skittle') + b + T(400, 540, 'the ball slows, the skittle moves', 's'))

# term.4 spring in car
b = car(300, 360, 1.7) + rect(180, 330, 240, 60, '#f3f8ff', 6) + spring(200, 360, 200, 8, 22) if False else ''
b = car(300, 330, 1.7, '#e8593b') + rect(210, 300, 180, 50, '#f3f8ff', 6) + spring(215, 325, 170, 7, 18)
b += T(300, 480, 'the coiled spring holds the energy of your pull', 's') + carrow(560, 340, 650, 340, INK, 6) + T(620, 300, 'let go', 's')
put('term.4', title('A pull-back car') + b)

# term.6 spring winds as car dragged back
b = gline(450, '#d9a35f') + car(520, 390, 1.1) + carrow(400, 390, 200, 390, INK, 8) + T(300, 340, 'pull back', 's')
b += rect(440, 330, 160, 36, '#f3f8ff', 4) + spring(445, 348, 150, 9, 12) + T(520, 520, 'the spring inside is wound tighter', 's')
put('term.6', title('Winding up the spring') + b)

# term.7 top and fan
b = top(210, 280, 2.0) + thin(210, 120, 210, 440, INK, 3) + thin(210, 120, 210, 440, INK, 0) + gline(470, '#c9a468') + T(210, 520, 'a top spins on its tip', 's')
fan = ''.join(sc(el(0, -70, 26, 70, '#8f8f98'), 0, 0, 1, a) for a in (0, 120, 240)) + ball(0, 0, 22, '#4a4a55')
b += rect(590, 80, 20, 100, '#8f8f98', 4) + sc(fan, 600, 250, 1.0) + T(600, 400, 'a ceiling fan spins', 's') + T(600, 430, 'on its middle', 's')
b += f'<path d="M530,330 a70,70 0 0,1 40,-70" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>'
put('term.7', title('Spinning on a tip, spinning on a middle') + b)

# term.8 top axis, Earth axis
b = top(190, 300, 1.6) + rect(177, 170, 26, 350, '#e8c88a', 3) + poly([(177, 520), (203, 520), (190, 548)], '#3a3a3a') + T(190, 120, 'pencil = axis', 's')
b += circ(590, 300, 130, '#4aa3df') + path('M530,240 C560,210 620,220 640,260 C660,300 610,340 560,330 C520,320 500,270 530,240Z', '#7ab648') + thin(590, 130, 590, 470, RED, 6) + T(590, 115, 'North Pole', 's') + T(590, 505, 'South Pole', 's') + T(590, 540, 'the Earth\'s axis', 's')
put('term.8', title('A line through the middle: the axis') + b)

# term.9 gyroscope
b = circ(400, 300, 190, 'none').replace('fill="none"', 'fill="none"') + '<circle class="o n" cx="400" cy="300" r="190" style="stroke:#8f8f98;stroke-width:10"/>' + '<ellipse class="o n" cx="400" cy="300" rx="130" ry="150" style="stroke:#c9ced8;stroke-width:10"/>' + el(400, 300, 100, 26, '#e8593b') + el(400, 300, 100, 26, '#e8593b', 90) + ball(400, 300, 26, '#f6c744') + thin(400, 150, 400, 450, INK, 5)
b += T(400, 560, 'the spinning wheel keeps pointing the same way', 's')
put('term.9', title('A gyroscope helps ships find their way') + b)

# term.12 water to tumbler
b = gline(470, '#c9a468') + path('M130,300 C100,230 200,200 240,260 L260,420 C220,440 150,440 120,410Z', '#fffdf2') + path('M240,260 C290,250 300,230 290,210', 'none', 8, '#fffdf2') + path('M255,310 Q300,360 300,440', 'none', 8, '#bfe3f5')
b += glass(520, 280, 120, 190, SKY, .5) + glass(700, 380, 90, 90, '#bfe3f5', .6) if False else ''
b += glass(500, 280, 130, 190, SKY, .55) + glass(130, 600, 1, 1, None, 1) if False else ''
b += glass(520, 280, 130, 190, SKY, .6) + path('M262,330 Q330,360 480,380', 'none', 8, '#bfe3f5') + T(190, 520, 'jug', 's') + T(520, 520, 'tumbler: the water takes its shape', 's')
put('term.12', title('Water takes the shape of the vessel') + b)

# term.13 spoon in bowl
spoon = lambda x, y, r=0: sc(el(0, 0, 38, 24, '#c9ced8') + rect(30, -7, 130, 14, '#c9ced8', 6), x, y, 1, r)
b = bowl(400, 300, 300, 150, '#d98a4a', el(400, 302, 150, 30, '#fffdf2')) + spoon(300, 270, -10) + T(400, 500, 'the steel spoon stays a spoon', 's') + T(400, 540, 'it keeps its own shape', 's')
put('term.13', title('A solid keeps its shape') + b)

# term.14 earth layers
b = circ(400, 310, 220, '#7a5a38') + circ(400, 310, 190, '#e8593b') + circ(400, 310, 130, '#f6a23a') + circ(400, 310, 60, '#f6e27a')
b += T(400, 120, 'thin crust', 's') + T(400, 205, 'mantle', 's') + T(400, 270, 'outer core: liquid metal', 's') + T(400, 318, 'inner core', 's') + T(400, 345, 'solid metal', 's')
put('term.14', title('Inside the Earth') + b)

# term.15 wobbling top
b = gline(480, '#c9a468') + top(400, 300, 1.8, 18) + ''.join(f'<ellipse cx="{400 + 20 * k}" cy="{140 - k * 8}" rx="{60 - k * 12}" ry="{14 - k * 3}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>' for k in range(1)) + carrow(560, 200, 600, 250, INK, 5) + T(640, 190, 'wobbles', 't') + T(400, 560, 'just before it falls', 's')
put('term.15', title('A top wobbles, then falls') + b)

# term.16 pinwheel
b = rect(392, 300, 16, 250, '#a9794a', 4)
for k, c in enumerate(('#e8593b', '#4aa3df', '#f6c744', '#7ab648')):
    b += sc(poly([(0, 0), (130, -20), (130, 100)], c) if False else poly([(0, 0), (0, -130), (110, -110)], c), 400, 250, 1, 90 * k)
b += ball(400, 250, 14, '#fffdf2') + T(560, 190, 'blade', 't') + carrow(540, 210, 450, 200, INK, 4) + T(400, 580, 'each wing of the pinwheel is a blade', 's')
put('term.16', title('A pinwheel') + b)

# term.17 wind turbines
b = rect(0, 480, 800, 120, '#8fcf6a', 0) + path('M0,480 C100,400 250,400 330,480Z', '#7ab648') + path('M400,480 C500,420 650,420 800,480Z', '#7ab648')
def turbine(x, y, s):
    return sc(poly([(-6, 0), (6, 0), (3, -190), (-3, -190)], '#fffdf2') + ''.join(sc(path('M0,0 L-8,-8 L-6,-100 L6,-100 L8,-8Z', '#fffdf2'), 0, -190, 1, a) for a in (0, 120, 240)) + ball(0, -190, 9, '#c9ced8'), x, y, s)
b += turbine(150, 455, 1.2) + turbine(400, 480, 1.4) + turbine(650, 455, 1.0) + T(400, 560, 'wind turbines at Muppandal, Tamil Nadu', 's')
put('term.17', title('Wind turns the blades') + b)

# term.18 ship propeller
b = rect(0, 320, 800, 280, '#8ac0d8', 0) + path('M150,320 L160,260 L560,260 L640,320 L600,380 L190,380 Z', '#e8593b') + rect(300, 200, 160, 60, '#fffdf2', 4) + rect(480, 220, 20, 40, '#8f8f98', 3)
b += sc(''.join(sc(el(0, -22, 8, 22, '#e9b44c'), 0, 0, 1, a) for a in (0, 120, 240)), 150, 390, 1.0) + carrow(110, 430, 20, 430, BLUE, 6) + carrow(330, 440, 600, 440, INK, 7) + T(100, 480, 'water pushed back', 's') + T(450, 480, 'ship moves forward', 's')
put('term.18', title('A propeller pushes water back') + b)

# term.19/20 ruler balance
def rulerbal(fx, mark=True):
    b = rect(100, 300, 600, 36, '#e9d58a', 4) + ''.join(thin(120 + 20 * k, 300, 120 + 20 * k, 316 if k % 5 else 326, INK, 2) for k in range(29))
    b += poly([(fx - 30, 440), (fx + 30, 440), (fx + 18, 336), (fx - 18, 336)], '#f4c6a0') + rect(fx - 30, 440, 60, 14, '#f4c6a0', 4)
    return b
put('term.19', title('Balanced at the middle') + rulerbal(400) + T(400, 500, 'finger at the middle of the ruler', 's') + T(400, 250, 'middle', 's') + carrow(400, 260, 400, 292, INK, 4))
put('term.20', title('A ruler balances across one finger') + rulerbal(400) + T(400, 500, 'it stays level', 's') + thin(100, 280, 700, 280, '#e8593b', 3))

# term.22 pencil falls
pen = lambda x, y, rot: sc(rect(-10, -100, 20, 170, '#f6c744', 2) + poly([(-10, 70), (10, 70), (0, 100)], '#e8c88a') + poly([(-3, 90), (3, 90), (0, 100)], '#2b2b36') + rect(-10, -116, 20, 18, '#f4a6b8', 2), x, y, 1, rot)
b = gline(480, '#c9a468') + pen(180, 350, 0) + pen(400, 350, 22) + pen(630, 450, 85)
b += T(180, 540, 'on its point', 's') + T(400, 540, 'a small tilt...', 's') + T(630, 540, 'falls over', 's')
put('term.22', title('A pencil on its point') + b)

# term.23 spoons sinking floating
b = glass(400, 150, 330, 330, SKY, .75) + sc(el(0, 0, 36, 22, '#c9ced8') + rect(30, -6, 80, 12, '#c9ced8', 5), 360, 450, 1, -10) + sc(el(0, 0, 36, 22, '#d9a35f') + rect(30, -6, 80, 12, '#d9a35f', 5), 440, 290, 1, 0)
b += T(280, 520, 'steel: sinks', 's') + T(560, 255, 'dry wood: floats', 's')
put('term.23', title('Denser than water, or not') + b)

# term.24 water bottle vs air bottle on a see-saw
b = poly([(370, 420), (430, 420), (400, 300)], '#8f8f98') + path('M130,350 L670,250', 'none', 14, '#c9ced8')
b += sc(rect(-24, -60, 48, 120, '#f3f8ff', 12) + rect(-24, -60, 48, 120, SKY, 12) + rect(-10, -76, 20, 18, '#e8593b', 3), 210, 280) + sc(rect(-24, -60, 48, 120, '#f3f8ff', 12) + rect(-10, -76, 20, 18, '#e8593b', 3), 600, 190)
b += T(210, 400, 'full of water', 's') + T(600, 310, 'full of air', 's') + T(400, 520, 'water side is heavier: more matter in the same space', 's')
put('term.24', title('The same bottle, two contents') + b)

# term.25 pump and tyre
b = circ(560, 320, 130, '#2b2b36') + circ(560, 320, 85, '#fff6e0') + ''.join(ball(520 + 35 * (k % 3), 290 + 30 * (k // 3), 7, '#bfe3f5') for k in range(6))
b += rect(130, 330, 50, 190, '#4aa3df', 8) + rect(145, 200, 20, 140, '#8f8f98', 4) + rect(110, 180, 100, 24, '#4a4a55', 8) + path('M180,500 C300,500 380,430 440,350', 'none', 8, '#2b2b36')
b += carrow(240, 220, 240, 300, INK, 5) + T(240, 180, 'push down', 's') + T(560, 500, 'lots of air squeezed into the tyre', 's')
put('term.25', title('A bicycle pump') + b)

# term.26 rohu swim bladder
fish2 = path('M120,300 C220,200 440,200 560,300 C440,400 220,400 120,300Z', '#bfd2dc') + poly([(560, 300), (680, 220), (680, 380)], '#bfd2dc') + ball(200, 285, 9, '#fff') + dot(200, 285, 4) + el(350, 285, 120, 30, '#fffdf2')
b = rect(0, 100, 800, 500, '#8ac0d8', 0) + fish2 + T(350, 291, 'gas bag', 's') + T(400, 520, 'a rohu hangs still in the pond', 's') + T(400, 555, 'by changing the gas in her swim bladder', 's')
put('term.26', title('A fish that neither sinks nor rises') + b)

# term.27 submarine
b = rect(0, 150, 800, 450, '#8ac0d8', 0) + el(400, 340, 260, 80, '#8f8f98') + rect(360, 230, 90, 50, '#8f8f98', 10) + rect(400, 200, 8, 40, INK, 2)
b += ''.join(rect(180 + 90 * k, 345, 70, 40, SKY, 10) for k in range(5)) + T(400, 455, 'tanks full of sea water: dive', 's') + T(400, 490, 'tanks blown out with air: rise', 's')
b += ball(160, 320, 12, '#bfe3f5') + ball(640, 320, 12, '#bfe3f5')
put('term.27', title('A submarine dives and rises') + b)

# term.28 pond skater
b = rect(0, 330, 800, 270, '#8ac0d8', 0) + thin(0, 330, 800, 330, INK, 4)
sk = ''.join(thin(0, 0, dx, 30, INK, 3) for dx in (-90, -50, 50, 90)) + el(0, -4, 40, 12, '#4a3a2a') + ball(44, -6, 8, '#4a3a2a') + thin(46, -12, 60, -26, INK, 2)
b += sc(sk, 400, 264, 2.2) + ''.join(path(f'M{x - 18},330 Q{x},352 {x + 18},330', 'none', 3) for x in (202, 290, 510, 598)) + T(400, 460, 'she stands on the water: the surface dents but holds', 's')
put('term.28', title('A pond skater') + b)

# term.32 perpetual motion
b = circ(400, 290, 150, 'none') + '<circle class="o n" cx="400" cy="290" r="150" style="stroke-width:12"/>' + ''.join(thin(400, 290, 400 + 150 * math.cos(a), 290 + 150 * math.sin(a), INK, 6) for a in [k * math.pi / 4 for k in range(8)]) + ball(400, 290, 24, '#e9b44c')
b += path('M560,160 a190,190 0 0,1 40,150', 'none', 6, INK, 'marker-end="url(#a)"') + T(640, 330, 'turns for', 't') + T(640, 365, 'a whole year?', 't') + T(400, 550, 'Where is the hidden source of energy?', 's')
put('term.32', title('A wheel that never stops?') + b)

# term.35 crystals in rock
b = path('M60,300 C60,150 220,100 400,100 C600,100 740,170 740,320 C740,470 600,520 400,520 C200,520 60,460 60,300Z', '#8f8a82')
for (x, y, c, r) in ((250, 260, '#fffdf2', 10), (400, 330, '#e8d8f5', -15), (540, 240, '#fffdf2', 30), (300, 410, '#e8d8f5', 5), (560, 390, '#fffdf2', -20)):
    b += sc(poly([(-30, 20), (-20, -40), (0, -60), (20, -40), (30, 20)], c) + thin(0, -60, 0, 20, INK, 2), x, y, 1.2, r)
put('term.35', title('Crystals inside a rock') + b + T(400, 570, 'salt and quartz crystals', 's'))

# expl.2 four toys
def toycard(x, lab, inner): return rect(x - 85, 150, 170, 260, '#fffdf2', 12) + inner + T(x, 450, lab, 's')
btn = ball(0, 0, 38, '#4aa3df') + ball(-12, -10, 5, '#fff') + ball(12, -10, 5, '#fff') + ball(-12, 10, 5, '#fff') + ball(12, 10, 5, '#fff') + path('M-70,60 Q0,-80 70,60', 'none', 3, '#d9b45a')
fr = path('M-40,40 L-40,-40 L40,-40 L40,40Z', '#7ab648') + poly([(-40, 40), (-70, 70), (-30, 70)], '#7ab648') + ball(-18, -50, 10, '#fff') + ball(18, -50, 10, '#fff')
yoyo = ball(0, 50, 40, '#e8593b') + thin(0, -80, 0, 14, INK, 3) + ball(0, 50, 12, '#fff6c8')
b = toycard(100, 'button spinner', sc(btn, 100, 230, 1)) + toycard(300, 'pull-back car', sc(car(0, 0, .6), 300, 240) + rect(250, 210, 100, 20, '#f3f8ff', 4) + spring(254, 220, 92, 6, 7)) + toycard(500, 'yo-yo', sc(yoyo, 500, 200)) + toycard(700, 'paper frog', sc(fr, 700, 240))
b += ''.join(f'<text class="s" x="{x}" y="{y}" text-anchor="middle" style="font-size:17px">in slowly</text><text class="s" x="{x}" y="{y + 22}" text-anchor="middle" style="font-size:17px">out quickly</text>' for x, y in ((100, 360), (300, 360), (500, 360), (700, 360)))
put('expl.2', title('Four toys store energy, then give it back') + b)

# expl.3 yoyo vs ball
b = gline(520, '#c9a468') + ball(200, 480, 36, '#e8593b') + T(200, 560, 'ball: already down', 's') + thin(520, 80, 520, 240, INK, 3) + ball(520, 290, 44, '#4aa3df') + ball(520, 290, 14, '#fff6c8') + carrow(600, 320, 600, 440, INK, 5) + dash(520, 340, 520, 520, 2)
b += path('M470,290 a50,50 0 1,1 20,40', 'none', 4, INK, 'marker-end="url(#a)"') + T(520, 560, 'yo-yo: a third of the way, spinning', 's') + thin(80, 120, 700, 120, '#e8593b', 3) + T(110, 105, 'same drop height', 's', 'start')
put('expl.3', title('Ball and yo-yo dropped together') + b)

# expl.7 egg three poses
egg = lambda x, y, rot: sc(el(0, 0, 40, 56, '#fffdf2'), x, y, 1, rot)
b = gline(450, '#c9a468') + sc(el(0, 0, 56, 40, '#fffdf2'), 140, 410) + ''.join(thin(70 + k * 12, 370 - k * 10, 90 + k * 12, 355 - k * 10, INK, 0) for k in range(0)) + egg(400, 360, 35) + egg(660, 380, 0)
b += carrow(90, 330, 190, 330, INK, 4) + path('M400,260 a70,70 0 0,1 60,30', 'none', 4, INK, 'marker-end="url(#a)"') + path('M660,300 a60,60 0 1,1 -20,-4', 'none', 4, INK, 'marker-end="url(#a)"')
b += T(140, 510, 'lying and spinning', 's') + T(400, 510, 'tilting up', 's') + T(660, 510, 'spinning upright', 's')
put('expl.7', title('One boiled egg, three ways to spin') + b)

# expl.9 pinwheel and fan equals
pw = ''.join(sc(poly([(0, 0), (0, -70), (60, -60)], c), 0, 0, 1, 90 * k) for k, c in enumerate(('#e8593b', '#4aa3df', '#f6c744', '#7ab648'))) + ball(0, 0, 8, '#fff')
fan2 = ''.join(sc(el(0, -50, 18, 50, '#8f8f98'), 0, 0, 1, a) for a in (0, 120, 240)) + ball(0, 0, 16, '#4a4a55')
b = sc(pw, 150, 270, 1.4) + ''.join(carrow(20, 150 + 40 * k, 60, 180 + 30 * k, '#9aa', 4) for k in range(2)) + T(150, 410, 'wind turns the pinwheel', 's')
b += rect(590, 120, 20, 70, '#8f8f98', 4) + sc(fan2, 600, 250, 1.2) + ''.join(carrow(560 + 40 * k, 330, 560 + 40 * k, 420, '#9aa', 4) for k in range(3)) + T(600, 480, 'the fan pushes air down', 's')
b += T(400, 280, '=', 't').replace('class="t"', 'class="t" style="font-size:70px"') + carrow(330, 360, 330, 360, INK, 0) if False else T(400, 290, '=', 't').replace('class="t"', 'class="t" style="font-size:70px"') + T(400, 360, 'same turning,', 's') + T(400, 390, 'opposite order', 's')
put('expl.9', title('Pinwheel and fan: two sides of one idea') + b)

# expl.10 ruler dough
rl = lambda: rect(100, 300, 600, 30, '#e9d58a', 4) + ''.join(thin(120 + 20 * k, 300, 120 + 20 * k, 314 if k % 5 else 322, INK, 2) for k in range(29))
b = '<g transform="translate(0 -100)">' + rl() + poly([(370, 440), (430, 440), (418, 330), (382, 330)], '#f4c6a0') + '</g>' + T(400, 375, 'balanced at the middle', 's')
b += '<g transform="translate(0 90)">' + rl() + ball(660, 275, 26, '#e8d8b0') + poly([(520, 440), (580, 440), (568, 330), (532, 330)], '#f4c6a0') + '</g>' + T(400, 580, 'dough on one end: the finger moves toward the dough', 's')
put('expl.10', title('Where does a ruler balance?') + b)

# expl.14 needle on water
b = rect(0, 280, 800, 320, '#8ac0d8', 0) + path('M0,280 L320,280 Q400,310 480,280 L800,280', 'none', 4) + rect(330, 266, 140, 8, '#8f8f98', 3)
sk2 = ''.join(thin(0, 0, dx, 26, INK, 3) for dx in (-60, -30, 30, 60)) + el(0, -6, 30, 10, '#4a3a2a')
b += sc(sk2, 640, 250, 1.3) + ''.join(path(f'M{640 + x * 1.3 - 14},276 Q{640 + x * 1.3},292 {640 + x * 1.3 + 14},276', 'none', 3) for x in (-60, -30, 30, 60))
b += T(400, 220, 'steel needle', 's') + T(640, 210, 'pond skater', 's') + T(400, 400, 'the surface dents but does not break', 's')
put('expl.14', title('Resting on the water\'s surface') + b)

# story.2 two tops
b = gline(470, '#c9a468') + top(200, 330, 1.7, 0, ('#4aa3df', '#f6c744')) + top(600, 340, 1.7, 14, ('#4aa3df', '#f6c744')) + dash(540, 560, 450, 560, 3)
b += T(200, 560, 'spins upright and still', 's') + T(600, 560, 'wobbles, drifts toward the wall', 's') + rect(750, 150, 40, 330, '#8f8f98', 4)
put('story.2', title('Two identical tops') + b)

# expl.13 fish, submarine, raisin at depths
b = rect(120, 90, 560, 450, '#bfe3f5', 10) + rect(120, 90, 560, 450, 'none', 10)
fish3 = path('M0,0 C30,-30 90,-30 120,0 C90,30 30,30 0,0Z', '#f4a68a') + poly([(120, 0), (150, -22), (150, 22)], '#f4a68a') + el(60, 0, 28, 10, '#fffdf2') + dot(18, -4, 3)
sub3 = el(0, 0, 70, 24, '#8f8f98') + rect(-14, -40, 30, 20, '#8f8f98', 5) + ''.join(rect(-50 + 36 * k, 4, 26, 12, SKY, 4) for k in range(3))
rais = ball(0, 0, 18, '#6a3a5a') + ''.join(ball(-8 + 8 * k, -8 + 10 * (k % 2), 5, '#fff') for k in range(3))
b += sc(fish3, 180, 190, 1) + sc(sub3, 400, 320, 1.2) + sc(rais, 560, 450, 1.4)
b += T(180, 250, 'fish: gas bag', 's') + T(400, 385, 'submarine: tanks', 's') + T(580, 508, 'raisin: bubbles', 's') + T(400, 580, 'three ways to hang still at different depths', 's')
put('expl.13', title('Same tank, three ways to float') + b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

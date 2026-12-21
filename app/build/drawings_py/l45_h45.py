"""Code-drawn diagrams for Science L4 units: food (balanced diet, nutrients, where food comes from), forces (fields,
air-water-resistance, balanced forces, everyday forces, toys), evolution (story of life, fossils, inheritance).
python3 app/build/drawings_py/l45_h45.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, extra=''): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def bowl(cx, cy, w, fill='#fff', stuff=None):
    b = path(f'M{cx-w},{cy} Q{cx-w},{cy+w*.85} {cx},{cy+w*.85} Q{cx+w},{cy+w*.85} {cx+w},{cy}Z', fill)
    return b + el(cx, cy, w, w * .22, stuff or '#f3e6c4')
def heap(cx, cy, w, f, n=6, r=9):
    b = ''
    for k in range(n):
        b += circ(cx + (k - (n - 1) / 2) * w / n * 1.4 + (k % 2) * 6, cy - (k % 3) * r * .9, r, f)
    return b
def plate(cx, cy, r, f='#d8dde6'): return circ(cx, cy, r, f) + circ(cx, cy, r * .72, '#eef1f6')
def flame(x, y, s=1): return g(f'<path class="o" d="M0,0 C-22,-12 -16,-40 -2,-62 C0,-44 22,-34 18,-12 C14,0 6,2 0,0Z" fill="{ORG}"/><path d="M0,-4 C-9,-10 -5,-26 0,-34 C6,-24 10,-12 0,-4Z" fill="{YEL}"/>', x, y, s)
def tumbler(x, y, w=150, h=170, water=True):
    b = f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-18},{y+h} L{x+18},{y+h}Z" fill="#eaf6fc"/>'
    if water: b += f'<path d="M{x+4},{y+34} L{x+w-4},{y+34} L{x+w-20},{y+h-3} L{x+20},{y+h-3}Z" fill="#7cc4ee" opacity=".8"/>'
    return b
def thermo(x, y, h=150, level=.5):
    return rect(x - 9, y, 18, h, '#fff', 9) + rect(x - 5, y + h * (1 - level), 10, h * level, RED, 5) + circ(x, y + h + 8, 15, RED)
def grain_rice(cx, cy, s=1, rot=0, f='#fff8e0'): return el(cx, cy, 22 * s, 8 * s, f, rot)
def nut(cx, cy, s=1): return el(cx, cy, 20 * s, 14 * s, '#d9a066') + el(cx - 6 * s, cy, 4 * s, 3 * s, '#b97c3e')
def sack(x, y, w=110, h=140, f='#d8b878'): return path(f'M{x},{y+20} Q{x+w/2},{y-12} {x+w},{y+20} L{x+w+8},{y+h} Q{x+w/2},{y+h+14} {x-8},{y+h}Z', f)
def sugar_cube(x, y, s=1): return rect(x, y, 26 * s, 26 * s, '#fff', 3) + thin(x + 5 * s, y + 8 * s, x + 18 * s, y + 8 * s, '#cfd6e0', 2)
def tongue(cx, cy, s=1, f='#e8808f'):
    return g(f'<path class="o" d="M-90,-120 Q-100,40 -50,110 Q0,150 50,110 Q100,40 90,-120 Q0,-150 -90,-120Z" fill="{f}"/><path d="M0,-110 L0,90" stroke="#c4566a" stroke-width="4" stroke-linecap="round"/>', cx, cy, s)
def lemon(cx, cy, s=1): return g(el(0, 0, 38, 28, '#ffe14d') + el(-40, 0, 7, 5, '#ffe14d') + el(40, 0, 7, 5, '#ffe14d'), cx, cy, s)
def glass(x, y, w, h, f):
    return f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-12},{y+h} L{x+12},{y+h}Z" fill="#f2fafd"/><path d="M{x+3},{y+30} L{x+w-3},{y+30} L{x+w-13},{y+h-3} L{x+13},{y+h-3}Z" fill="{f}"/>'
def arr_c(x1, y1, x2, y2, col=INK, w=5):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w * .7}" stroke-linecap="round" marker-end="url(#a)"/>'
def mango(cx, cy, s=1): return g(el(0, 0, 34, 28, '#f6a21e', -20) + f'<path class="o" d="M6,-24 Q22,-40 34,-28 Q22,-18 6,-24Z" fill="{GREEN}"/>', cx, cy, s)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def leafy(): return ''.join(path(f'M0,30 Q{dx*2},-10 {dx},-40 Q{dx*-.3},0 0,30Z', GREEN) for dx in (-30, 0, 30))

D1, D2 = 'sci.food.balanced-diet.L4', 'sci.food.nutrients.L4'
D3 = 'sci.food.where-food-comes-from.L4'

# ---------- food: balanced diet ----------
cols7 = (RED, ORG, GREEN, YEL, '#fff', '#a0522d', '#8e5bb5')
put(D1, 'term.1', title('One week, many colours') + ''.join(rect(30 + k * 105, 120, 98, 380, '#fff', 10) + rect(30 + k * 105, 120, 98, 56, SKY, 10) + T(79 + k * 105, 158, d, 't') + circ(79 + k * 105, 280, 36, c) + path(f'M{60+k*105},{330} h38 v26 h-38z', cols7[(k + 3) % 7]) + el(79 + k * 105, 430, 30, 14, cols7[(k + 5) % 7]) for k, (d, c) in enumerate(zip('MTWTFSS', cols7))))
put(D1, 'term.3', title('Foods of the year') + circ(400, 330, 215, '#fff') + thin(400, 115, 400, 545) + thin(185, 330, 615, 330)
    + mango(300, 240, 1.4) + T(300, 310, 'mango') + g(rect(-14, -50, 28, 100, '#8bc34a', 6) + thin(-14, -16, 14, -16) + thin(-14, 18, 14, 18), 500, 235, 1) + T(500, 310, 'sugarcane')
    + circ(300, 400, 36, '#b9763b') + ''.join(dot(300 + dx, 400 + dy, 3, '#f5e6c8') for dx, dy in ((-14, -10), (4, -18), (16, 6), (-8, 14), (10, 22), (-22, 10))) + T(300, 480, 'til laddu')
    + el(500, 405, 42, 34, '#f28c28') + thin(500, 372, 500, 438, '#c96a10', 3) + thin(475, 378, 482, 432, '#c96a10', 3) + thin(525, 378, 518, 432, '#c96a10', 3) + T(500, 480, 'pumpkin') + circ(400, 330, 40, YEL) + T(400, 338, 'year'))
put(D1, 'term.4', title('Inside a tongue bump') + g(tongue(0, 0, .5), 130, 210, 1) + f'<circle cx="130" cy="130" r="22" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>' + dashed([(152, 124), (360, 90)]) + dashed([(145, 150), (360, 570)])
    + rect(340, 80, 420, 500, '#f6c4cc', 10) + path('M360,520 L360,330 Q360,210 570,210 Q740,210 740,330 L740,520Z', '#e8808f') + path('M470,330 Q470,170 570,160 Q670,170 670,330 Q570,360 470,330Z', '#fbe3e7')
    + ''.join(el(520 + 25 * k, 280 + 10 * (k % 2), 12, 30, c, 0) for k, c in enumerate(('#f4a6b8', '#fcd7de', '#f4a6b8', '#fcd7de', '#f4a6b8'))) + path('M550,180 Q570,150 590,180', 'none', 5)
    + T(570, 130, 'taste bud cut open', 's') + T(570, 400, 'cells that sense taste', 's') + T(200, 330, 'tongue', 's') + T(560, 560, 'inside a bump', 's'))
put(D1, 'term.5', title('A fifth taste: umami') + bowl(400, 330, 150, '#e9c8a0', '#f2c230') + el(330, 330, 70, 14, '#f7d56a') + g(circ(0, 0, 44, RED) + path('M-14,-40 L0,-30 L14,-40 L6,-50Z', GREEN), 190, 400, 1) + T(190, 470, 'tomato')
    + g(path('M-40,0 Q-40,-50 0,-52 Q40,-50 40,0Z', '#e9d9c3') + rect(-9, 0, 18, 44, '#f4ead8', 4), 620, 400, 1) + T(620, 470, 'mushroom') + rect(330, 150, 140, 46, '#fff', 8) + T(400, 184, 'umami', 't') + thin(400, 196, 400, 250, INK, 3) + T(400, 545, 'dal'))
rs = [('sweet', '#b9763b'), ('sour', '#7a4a2a'), ('salty', '#fff'), ('pungent', RED), ('bitter', GREEN), ('astringent', '#c9d98a')]
put(D1, 'term.6', title('Six tastes, six rasas') + ''.join(bowl(*(lambda p: (round(p[0]), round(p[1]) - 25))(pol(400, 320, 175, k * 60 + 30)), 62, '#e7ecf3', c) + T(round(pol(400, 320, 175, k * 60 + 30)[0]), round(pol(400, 320, 175, k * 60 + 30)[1]) + 58, n) for k, (n, c) in enumerate(rs)))
put(D1, 'term.9', title('Three millets') + '<g transform="translate(0 70) scale(.85 .85) translate(35 0)">' + ''.join(
    path(f'M{x-55},170 L{x+55},170 L{x+68},400 Q{x},430 {x-68},400Z', '#f2f7fa') + path(f'M{x-62},290 L{x+62},290 L{x+68},400 Q{x},430 {x-68},400Z', c) + rect(x - 62, 140, 124, 36, '#b0763a', 6) + T(x, 480, n, 't') + ear(x) for x, c, n, ear in (
        (150, '#a0522d', 'ragi', lambda x: ''.join(path(f'M{x-6+d*14},90 Q{x+d*30},40 {x+d*26},20', 'none', 9) for d in (-1, 0, 1)) + thin(x, 130, x, 95, INK, 5)),
        (400, '#f0d9a0', 'jowar', lambda x: thin(x, 135, x, 90, INK, 5) + ''.join(circ(x + dx, 65 + dy, 11, '#f5e3b3') for dx, dy in ((-10, 10), (10, 10), (0, -4), (-12, -14), (12, -14), (0, -24)))),
        (650, '#9aa4a0', 'bajra', lambda x: thin(x, 135, x, 100, INK, 5) + el(x, 60, 15, 44, '#8f9a8a'))))
    + '</g>' + T(400, 570, 'grain in the jar, ear on the plant', 's'))
put(D1, 'term.12', title('Packets or fresh?') + ''.join(rect(40 + k * 100, 150 + (k % 2) * 40, 90, 150, c, 4) + path(f'M{40+k*100},{150+(k%2)*40} l12,-14 l12,14 l12,-14 l12,14 l12,-14 l12,14 l10,-14 l8,14', c) + circ(85 + k * 100, 230 + (k % 2) * 40, 22, '#fff') for k, c in enumerate((RED, YEL, BLUE, ORG)))
    + T(240, 420, 'packets', 't') + path('M470,330 L740,330 L710,520 L500,520Z', '#d9a066') + ''.join(circ(x, y, r, c) for x, y, r, c in ((520, 300, 34, RED), (580, 285, 30, ORG), (640, 300, 34, GREEN), (700, 305, 28, '#8e5bb5'), (560, 320, 28, YEL), (660, 326, 26, RED))) + T(600, 570, 'fresh vegetables', 't'))
put(D1, 'expl.0', title('The whole week is the plate') + f'<ellipse class="o n" cx="400" cy="325" rx="360" ry="230" style="stroke-dasharray:14 10;stroke-width:6"/>'
    + ''.join(plate(x, y, 70) + circ(x - 18, y - 6, 17, cols7[k]) + el(x + 18, y + 6, 16, 10, cols7[(k + 2) % 7]) + T(x, y + 98, d) for k, (x, y, d) in enumerate(((160, 220, 'Mon'), (330, 210, 'Tue'), (500, 210, 'Wed'), (650, 230, 'Thu'), (230, 400, 'Fri'), (400, 400, 'Sat'), (570, 400, 'Sun')))))
tz = [(-45, -70), (45, -70), (0, -20), (-48, 30), (48, 30), (0, 80), (-25, 55)]
put(D1, 'expl.3', title('Every part tastes all five') + tongue(250, 330, 1.2) + ''.join(circ(250 + x * 1.5 + dx, 330 + y * 1.5 + dy, 8, c) for x, y in tz for dx, dy, c in ((-10, -6, RED), (10, -6, YEL), (-8, 10, GREEN), (10, 10, BLUE), (0, 0, '#fff')))
    + g(tongue(0, 0, .8, '#f0c3cb') + T(0, -80, 'sweet', 's') + T(0, 120, 'bitter', 's') + T(-60, 30, 'sour', 's') + T(60, 30, 'salt', 's'), 620, 320, 1) + thin(500, 190, 740, 450, RED, 10) + thin(740, 190, 500, 450, RED, 10) + T(620, 520, 'old map: wrong', 's')
    + ''.join(circ(x, 568, 9, c) + T(x + 14, 575, n, 's', 'start') for x, c, n in ((60, RED, 'sweet'), (170, YEL, 'salty'), (280, GREEN, 'sour'), (385, BLUE, 'bitter'), (500, '#fff', 'umami'))))
put(D1, 'expl.4', title('Five sensors on one tongue') + tongue(400, 330, .8)
    + ''.join(arr_c(*a, INK, 4) for a in ((330, 290, 170, 190), (470, 290, 630, 190), (330, 360, 170, 380), (470, 360, 630, 380), (400, 420, 400, 490)))
    + sugar_cube(140, 150, 1.6) + T(160, 250, 'sweet') + g(path('M-22,-18 L0,-30 L22,-18 L22,14 L0,26 L-22,14Z', '#f4f8ff'), 660, 160, 1.2) + T(660, 250, 'salty')
    + lemon(150, 400, 1.2) + T(150, 470, 'sour') + g(el(0, 0, 18, 44, '#6aa84f') + thin(-6, -30, -6, 30, '#3b7a2c', 3) + thin(6, -30, 6, 30, '#3b7a2c', 3), 650, 400, 1) + path('M690,350 l22,-40 l22,40Z', YEL) + T(712, 346, '!', 's') + T(650, 470, 'bitter') + bowl(400, 520, 60, '#e9c8a0', '#f2c230') + T(400, 578, 'umami'))
put(D1, 'expl.5', title('Two sweet drinks') + glass(90, 220, 200, 260, '#ffe2b0') + mango(190, 170, 1.4) + T(190, 530, 'mango lassi') + glass(510, 220, 200, 260, '#7b4a2a')
    + ''.join(circ(555 + 25 * k, 205 - (k % 2) * 14, 9, '#fff') for k in range(5)) + ''.join(sugar_cube(500 + 28 * (k % 4) + (k // 4) * 10, 505 - (k // 4) * 24, 1) for k in range(8)) + T(610, 585, 'fizzy drink')
    + arr_c(320, 340, 480, 340, RED, 4) + T(400, 300, 'both sweet', 's'))
def fest(k, x, y):
    if k == 0: return rect(-40, -20, 80, 50, '#b9763b', 10) + el(0, -20, 40, 10, '#f7ecc8') + ''.join(circ(dx, -40 - dy, 8, '#fff') for dx, dy in ((-14, 0), (6, 14), (20, 4)))
    if k == 1: return ''.join(circ(dx, dy, 18, '#b9763b') for dx, dy in ((-22, 12), (22, 12), (0, -18))) + ''.join(dot(dx, dy, 3, '#f5e6c8') for dx, dy in ((-22, 8), (22, 14), (0, -20)))
    if k == 2: return bowl(0, -4, 40, '#e9c8a0', '#c9d98a') + dot(-10, -8, 5, RED) + dot(12, -6, 5, YEL)
    if k == 3: return path('M-50,10 Q0,-30 50,10 Q0,40 -50,10Z', '#7ab648') + ''.join(circ(dx, dy, 8, c) for dx, dy, c in ((-24, 6, '#fff'), (-4, 4, YEL), (16, 10, RED), (30, 4, ORG), (0, 18, '#b9763b')))
    return poly([(-30, 0), (0, -26), (30, 0), (0, 26)], '#ffd84a') + poly([(10, 12), (40, -14), (70, 12), (40, 38)], '#f4a6b8')
labs = ('Pongal', 'til-gul', 'Ugadi pachadi', 'Onam sadya', 'Diwali sweets')
put(D1, 'expl.6', title('Festival foods round the year') + circ(400, 330, 215, '#fff') + circ(400, 330, 40, YEL) + ''.join(thin(400, 330, *pol(400, 330, 215, k * 72 + 36), INK, 4) for k in range(5))
    + ''.join(g(fest(k, 0, 0), round(pol(400, 330, 150, k * 72)[0]), round(pol(400, 330, 150, k * 72)[1]), 1.1) + T(round(pol(400, 330, 150, k * 72)[0]), round(pol(400, 330, 150, k * 72)[1]) + (60 if k in (0, 1, 4) else 55), labs[k]) for k in range(5)))
put(D1, 'expl.8', title('Four kitchen tricks') + ''.join(rect(20 + k * 195, 110, 185, 400, '#fff', 12) for k in range(4))
    + bowl(112, 270, 60, '#e7ecf3', '#bfe3f5') + ''.join(circ(112 + dx, 266 + dy, 8, '#9bc45a') for dx, dy in ((-30, 0), (-10, 6), (10, 0), (30, 6), (0, -6))) + T(112, 420, 'soak')
    + path('M230,300 Q300,360 370,300 L370,360 Q300,400 230,360Z', '#e6dcc4') + ''.join(path(f'M{250+dx},330 q6,-22 0,-34', 'none', 5) + circ(250 + dx, 292, 5, '#9bc45a') for dx in (0, 30, 60, 90)) + T(307, 440, 'sprout')
    + bowl(502, 270, 64, '#e7ecf3', '#f7f1dc') + el(502, 240, 56, 22, '#f7f1dc') + ''.join(circ(480 + 14 * k, 236 + 4 * (k % 2), 9, '#fff') for k in range(4)) + T(502, 440, 'batter rises')
    + g(''.join(path(f'M{-40+dx},0 q10,-40 30,-50 q10,30 -30,50z', GREEN) for dx in (0, 40, 80)), 665, 390, .8) + lemon(700, 250, .8) + arr_c(700, 290, 700, 325, '#e6b800', 4) + T(700, 440, 'lemon'))

# ---------- food: nutrients ----------
def calorimeter(arrows=False):
    b = path('M395,470 L405,470 L405,520 L395,520Z', GREY) + rect(340, 520, 120, 30, '#b9763b', 6) + nut(400, 456, 1.2) + flame(402, 440, .9)
    b += tumbler(300, 170, 200, 220) + thermo(470, 120, 190, .6) + thin(300, 400, 500, 400, INK, 5)
    if arrows:
        b += ''.join(arr_c(*a, BLUE, 4) for a in ((400, 410, 400, 330),)) + ''.join(arr_c(*a, RED, 4) for a in ((330, 440, 250, 400), (350, 400, 270, 320), (470, 440, 560, 400), (450, 400, 560, 330), (320, 480, 230, 500), (480, 480, 580, 500)))
    return b
put(D2, 'term.13', title('A simple calorimeter') + calorimeter() + T(150, 300, 'water', 's') + thin(180, 295, 310, 285, INK, 2) + T(150, 480, 'burning nut', 's') + thin(190, 475, 375, 460, INK, 2) + T(640, 200, 'thermometer', 's') + thin(560, 195, 490, 230, INK, 2))
put(D2, 'expl.0', title('Most of the heat escapes') + calorimeter(True) + T(150, 290, 'a little heat', 's') + T(150, 318, 'into the water', 's') + T(160, 560, 'most heat', 's') + T(160, 588, 'into the air', 's'))
put(D2, 'intro', title('Which food holds more energy?') + rect(60, 400, 680, 30, '#c9ced8', 6) + ''.join(nut(150 + 30 * (k % 4) + (k // 4) * 15, 385 - (k // 4) * 22, 1) for k in range(6)) + T(200, 470, 'groundnuts', 't')
    + path('M500,400 Q570,320 640,400Z', '#fff8e0') + ''.join(grain_rice(545 + 20 * (k % 3), 385 - (k // 3) * 14, .5, k * 25) for k in range(6)) + T(580, 470, 'raw rice', 't') + flame(205, 355, 1.1) + rect(195, 190, 20, 100, '#e8c67a', 4) + circ(205, 290, 12, RED) + T(300, 230, 'lit match', 's'))
put(D2, 'term.0', title('1 kilocalorie warms 1 litre by 1 degree') + path('M180,220 L180,160 Q180,130 215,130 L285,130 Q320,130 320,160 L320,220 Q380,260 380,320 L380,520 Q380,560 340,560 L160,560 Q120,560 120,520 L120,320 Q120,260 180,220Z', '#eaf6fc') + path('M122,330 L378,330 L378,520 Q378,558 340,558 L160,558 Q122,558 122,520Z', '#7cc4ee') + T(250, 460, '1 litre', 't') + T(250, 420, 'water', 's')
    + thermo(540, 130, 250, .55) + thermo(660, 130, 250, .62) + T(540, 440, '20', 's') + T(660, 440, '21', 's') + T(600, 480, 'degrees', 's') + flame(420, 520, .9) + arr_c(420, 455, 420, 390, ORG, 4) + T(430, 570, '1 kilocalorie', 's', 'start'))
put(D2, 'term.1', title('Same length, two rulers') + rect(100, 150, 600, 40, BROWN, 4, 'fill-opacity=".6"') + T(400, 140, 'a pencil: 10 centimetres', 's')
    + rect(100, 220, 610, 80, '#ffe7a0', 4) + ''.join(thin(100 + k * 60, 220, 100 + k * 60, 250 if k % 5 else 260) + (T(100 + k * 60, 290, str(k), 's') if k % 2 == 0 else '') for k in range(11)) + T(730, 270, 'cm', 't')
    + rect(100, 360, 610, 80, '#bfe3f5', 4) + ''.join(thin(100 + k * 152.4, 360, 100 + k * 152.4, 395) + T(100 + k * 152.4, 430, str(k), 's') for k in range(5)) + T(740, 410, 'inch', 't')
    + dashed([(100, 190), (100, 360)], RED, 3) + dashed([(700, 190), (700, 360)], RED, 3) + T(400, 520, '10 cm is a little less than 4 inches', 's') + T(400, 560, 'The length did not change. Only the ruler did.', 's'))
def balance(lx, rx, ly=360, ry=360):
    return path('M395,500 L405,500 L440,560 L360,560Z', GREY) + thin(400, 190, 400, 505, INK, 8) + thin(180, 220, 620, 220, INK, 8) + circ(400, 220, 12, RED)
put(D2, 'term.5', title('Equal energy, different heaps') + balance(0, 0) + thin(180, 220, 180, 330) + thin(620, 220, 620, 330) + path('M100,340 Q180,400 260,340Z', '#d8dde6') + path('M510,340 Q620,420 730,340Z', '#d8dde6')
    + ''.join(nut(150 + 28 * (k % 3) + (k // 3) * 14, 328 - (k // 3) * 20, 1) for k in range(5)) + ''.join(el(540 + 24 * (k % 7) + (k // 7) * 10, 330 - (k // 7) * 16, 16, 9, '#c7e6a0', (k * 17) % 40) for k in range(20))
    + T(180, 450, 'a few groundnuts', 's') + T(620, 450, 'a lot of cucumber', 's') + T(400, 120, 'the same energy', 't'))
put(D2, 'term.6', title('What is 30 grams?') + rect(40, 180, 170, 240, RED, 6) + circ(125, 300, 44, '#fff') + T(125, 308, 'CHIPS', 's') + path('M430,430 Q480,390 530,430Z', '#f6c744') + ''.join(el(446 + 20 * k, 420, 16, 9, '#f6c744', k * 20) for k in range(4)) + T(480, 470, '30 g', 't') + T(480, 505, 'one serving', 's')
    + bowl(640, 330, 100, '#e7ecf3', '#f6c744') + ''.join(el(580 + 30 * k, 320 + (k % 2) * 10, 24, 12, '#f6c744', k * 25) for k in range(5)) + T(640, 470, 'what we eat', 's') + T(125, 460, 'one packet', 's'))
put(D2, 'term.7', title('Read the first three words') + rect(110, 90, 420, 470, '#f2f7fa', 10) + T(320, 150, 'INGREDIENTS', 's') + ''.join(rect(140, 190 + 44 * k, 360 - (k % 3) * 40, 16, '#c9ced8', 8) for k in range(8)) + ''.join(rect(140 + 105 * k, 190, 90, 16, '#8f8f98', 8) for k in range(3))
    + '<circle class="o" cx="550" cy="230" r="90" fill="#fff" fill-opacity=".35"/>' + thin(612, 294, 700, 380, INK, 14) + T(650, 470, 'first three', 's') + T(650, 498, 'words matter', 's'))
put(D2, 'term.8', title('How much sugar in juice?') + glass(60, 200, 150, 270, ORG) + T(135, 520, 'one glass', 's') 
    + ''.join(thin(285 + k * 90, 370, 285 + k * 90, 480, INK, 6) + el(285 + k * 90, 345, 26, 38, '#d8dde6') + path(f'M{262+k*90},335 Q{285+k*90},320 {308+k*90},335 L{300+k*90},355 L{270+k*90},355Z', '#fff') for k in range(5)) + T(520, 530, 'sugar spoons', 's'))
put(D2, 'term.9', title('Salt is not the same as sodium') + rect(40, 160, 140, 280, '#fff', 14) + rect(40, 140, 140, 36, STEEL, 10) + ''.join(dot(75 + 30 * (k % 3), 156, 4) for k in range(3)) + T(110, 330, 'SALT', 't') + T(110, 480, 'salt shaker', 's')
    + rect(300, 440, 200, 24, '#8f8f98', 6) + rect(330, 250, 140, 190, '#fff') + T(400, 345, 'salt', 't') + T(400, 385, '1 g', 't') + T(400, 520, 'weighed', 's') + rect(540, 440, 200, 24, '#8f8f98', 6) + rect(560, 350, 160, 90, '#fff') + T(640, 392, 'sodium', 's') + T(640, 422, 'about 0.4 g', 's') + T(640, 520, 'inside the salt', 's'))
put(D2, 'term.11', title('Fibre feeds the gut bacteria') + circ(400, 330, 230, '#f4b6c6') + circ(400, 330, 180, '#fbe3e7') + ''.join(wl(sine(250, 250 + 55 * k, 300, 10, 50, k), '#c9a24a', 7) for k in range(3))
    + ''.join(el(x, y, 28, 14, '#9bd36b', a) + dot(x - 8, y, 3, '#3b7a2c') for x, y, a in ((300, 340, 20), (420, 300, -30), (500, 400, 10), (340, 450, 40), (470, 250, 0))) + T(400, 190, 'inside the gut', 's') + T(550, 520, 'gut bacteria', 's') + thin(520, 495, 490, 410, INK, 2) + T(190, 540, 'fibre', 's') + thin(220, 520, 270, 460, INK, 2))
put(D2, 'term.12', title('A cell runs on food') + el(400, 330, 200, 150, '#f6e3a6') + el(400, 330, 60, 44, '#c9a24a') + ''.join(dot(400 + dx, 330 + dy, 6, '#8e5bb5') for dx, dy in ((-130, 20), (130, -40), (80, 90), (-90, -80)))
    + arr_c(90, 250, 200, 300, GREEN, 4) + T(90, 235, 'food', 's') + arr_c(90, 400, 200, 360, BLUE, 4) + T(90, 440, 'oxygen', 's') + arr_c(600, 290, 720, 220, RED, 4) + T(720, 205, 'heat', 's') + arr_c(600, 340, 720, 340, GREY, 4) + T(720, 330, 'CO2', 's') + arr_c(580, 420, 700, 480, ORG, 4) + T(700, 510, 'movement', 's'))
put(D2, 'term.14', title('100 grams of each') + ''.join(rect(50 + k * 380, 370, 280, 28, '#8f8f98', 6) + rect(50 + k * 380, 190, 100, 180, c, 6) + T(100 + k * 380, 290, n, 's') + T(200 + k * 380, 440, '100 g', 't') for k, (c, n) in enumerate(((RED, 'chips'), (BLUE, 'nuts'))))
    + ''.join(el(230 + 16 * k, 350 - 14 * (k // 5), 20, 10, '#f6c744', k * 30) for k in range(12)) + ''.join(nut(620 + 20 * k, 355 - 14 * (k // 3), .8) for k in range(8)) + T(400, 560, 'the same weight, a very different heap', 's'))
put(D2, 'expl.1', title('Three jobs of food') + circ(300, 270, 150, '#f6c74455') + circ(500, 270, 150, '#4aa3df55') + circ(400, 420, 150, '#7ab64855') + T(230, 200, 'energy', 't') + T(570, 200, 'building', 't') + T(400, 530, 'protection', 't')
    + g(''.join(grain_rice(dx, dy, .8, 20) for dx, dy in ((0, 0), (14, 10), (-12, 12))), 200, 270, 1) + T(200, 310, 'rice', 's') + g(glass(-22, -30, 44, 60, '#fff'), 600, 290, 1) + T(600, 340, 'milk', 's')
    + nut(380, 340, 1.4) + nut(420, 345, 1.4) + T(400, 385, 'groundnuts', 's') + T(400, 100, 'where circles meet, food does more than one job', 's'))
put(D2, 'expl.2', title('Same weight, very different energy') + thin(60, 520, 740, 520, INK, 5) + rect(150, 520 - 350 * .45 - 10, 180, 350 * .45 + 10, YEL, 4) + rect(470, 520 - 900 * .45 + 160, 180, 900 * .45 - 160, ORG, 4)
    + T(240, 330, '350', 't') + T(240, 360, 'kilocalories', 's') + T(560, 330, '900', 't') + T(560, 360, 'kilocalories', 's') + T(240, 560, '100 g rice', 's') + T(560, 560, '100 g ghee', 's')
    + path('M30,520 Q80,440 130,520Z', '#fff8e0') + path('M670,520 Q720,440 770,520Z', '#f6c744') + T(80, 420, 'heaps of', 's') + T(80, 445, '100 g', 's') + T(720, 420, 'heaps of', 's') + T(720, 445, '100 g', 's'))
put(D2, 'expl.3', title('Proteins are chains of beads') + ''.join(circ(100 + 40 * k, 300 + 20 * math.sin(k * .9), 18, RED if k % 2 == 0 else BLUE) for k in range(15))
    + bowl(200, 440, 90, '#e7ecf3', '#fff8e0') + ''.join(circ(150 + 30 * k, 425, 12, RED) for k in range(4)) + T(200, 540, 'rice gives red', 's') + bowl(600, 440, 90, '#e7ecf3', '#e8c35a') + ''.join(circ(550 + 30 * k, 425, 12, BLUE) for k in range(4)) + T(600, 540, 'dal gives blue', 's') + T(400, 200, 'a protein', 't'))
put(D2, 'expl.4', title('Vitamins and minerals everywhere') + ''.join(f'<path d="M{400-r},430 A{r},{r} 0 0 1 {400+r},430" fill="none" stroke="{c}" stroke-width="26" opacity=".75"/>' for r, c in ((300, RED), (270, ORG), (240, YEL), (210, GREEN), (180, BLUE)))
    + g(circ(0, 0, 36, ORG) + path('M-6,-34 l8,-12 l8,12Z', GREEN), 130, 480, 1) + T(130, 550, 'orange', 's') + T(130, 575, 'vitamin C', 's') + g(path('M-14,-40 L14,-40 L0,44Z', ORG), 265, 470, 1) + T(265, 550, 'carrot', 's') + T(265, 575, 'vitamin A', 's')
    + g(leafy(), 400, 470, 1) + T(400, 550, 'spinach', 's') + T(400, 575, 'iron', 's') + g(el(0, 0, 36, 30, '#a0522d') + ''.join(thin(-20 + 20 * k, 6, -20 + 20 * k, -14, '#c87a4a', 4) for k in range(3)), 535, 480, 1) + T(535, 550, 'ragi', 's') + T(535, 575, 'calcium', 's')
    + g(path('M-36,10 Q0,-30 36,-20 Q10,30 -36,10Z', '#ffe14d'), 670, 480, 1) + T(670, 550, 'banana', 's') + T(670, 575, 'potassium', 's') + T(400, 120, 'a rainbow of small things the body needs', 's'))

# ---------- food: where food comes from ----------
put(D3, 'term.3', title('A rice grain is a bag of starch') + g(el(0, 0, 300, 150, '#fff8e0', -15) + ''.join(circ(-190 + (k % 8) * 54 + (k // 8) % 2 * 27, -60 + (k // 8) * 42 + (k % 8) * -8, 19, '#f3e6c4').replace('class="o"', 'class="o" style="stroke-width:3"') for k in range(32)), 400, 320, 1)
    + T(400, 560, 'tiny granules of starch packed inside', 's'))
put(D3, 'term.7', title('A paddy grain and its husk') + g(path('M-250,0 Q-150,-110 20,-100 L20,100 Q-150,110 -250,0Z', '#e6b94a') + ''.join(path(f'M{-230+45*k},0 Q{-150+20*k},{-60+10*k} {-60+10*k},{-95+k*5}', 'none', 3) for k in range(4))
    + path('M20,-100 Q150,-95 250,0 Q150,95 20,100Z', '#f3e0b0') + path('M30,-80 Q130,-70 215,0 Q130,70 30,80Z', '#e8cf99', 3), 400, 310, 1) + T(220, 210, 'husk', 't') + T(640, 210, 'rice grain', 't'))
put(D3, 'term.42', title('Dry seed or living seed?') + rect(40, 120, 330, 400, '#fff', 14) + rect(430, 120, 330, 400, '#fff', 14) + rect(40, 400, 330, 120, '#a9794a', 14) + rect(430, 400, 330, 120, '#a9794a', 14)
    + g(el(0, 0, 54, 34, '#c28a52') + path('M-14,-6 Q0,-16 14,-6', 'none', 3), 205, 330, 1) + T(205, 380, 'dry seed', 's') + g(el(0, 0, 40, 26, '#c28a52', 20), 595, 410, 1) + path('M595,410 Q570,470 590,500', 'none', 6) + path('M595,402 Q600,330 640,290', 'none', 7) + path('M640,290 Q690,230 740,270 Q700,320 640,290Z', GREEN) + path('M640,290 Q610,220 570,230 Q580,290 640,290Z', GREEN) + T(595, 560, 'sprouting seed', 's') + T(400, 330, '?', 't'))
def frog(x, y, s=1): return g(el(0, 0, 36, 24, '#4c9a3a') + circ(-20, -22, 11, '#4c9a3a') + circ(20, -22, 11, '#4c9a3a') + dot(-20, -24, 4) + dot(20, -24, 4) + path('M30,10 Q60,30 70,14', 'none', 5), x, y, s)
def bird(x, y, s=1): return g(el(0, 0, 40, 24, '#fff', -10) + circ(38, -34, 14, '#fff') + path('M48,-36 L84,-30 L50,-28Z', ORG) + thin(-8, 20, -8, 70, INK, 5) + thin(8, 20, 8, 70, INK, 5) + path('M-38,-4 L-70,-26 L-44,12Z', '#fff') + path('M30,-24 Q32,-4 14,2', 'none', 6), x, y, s)
def fly(x, y, s=1): return g(thin(-40, 0, 40, 0, '#2b7a8c', 8) + el(-10, -18, 22, 8, '#cfe9f5', -15) + el(10, -18, 22, 8, '#cfe9f5', 15) + circ(-42, 0, 8, '#2b7a8c'), x, y, s)
put(D3, 'term.26', title('A living paddy field') + rect(0, 380, 800, 220, '#7cc4ee', 0) + path('M0,380 L800,380', 'none', 4) + ''.join(f'<path d="M{40+x},400 Q{50+x},300 {30+x+(k%3)*10},210" fill="none" stroke="#4c9a3a" stroke-width="7" stroke-linecap="round"/>' for k, x in enumerate(range(0, 780, 40))) + bird(150, 160, .9) + frog(330, 360, 1) + fly(560, 200, 1) + fly(660, 270, .8)
    + ''.join(el(x, y, 26, 12, '#f28c28') + path(f'M{x+22},{y} l18,-10 v20Z', '#f28c28') for x, y in ((230, 500), (560, 540))) + T(150, 80, 'bird', 's') + T(330, 320, 'frog', 's') + T(600, 150, 'dragonfly', 's') + T(230, 560, 'fish', 's') + T(700, 450, 'water', 's'))

# ---------- forces ----------
F1, F2, F3, F4, F5 = 'sci.forces.fields.L4', 'sci.forces.air-water-resistance.L4', 'sci.forces.balanced-forces.L4', 'sci.forces.everyday-forces.L4', 'sci.forces.how-toys-work.L4'
def magnet(x, y, w=200, h=60):
    return rect(x, y, w / 2, h, RED, 4) + rect(x + w / 2, y, w / 2, h, BLUE, 4) + T(x + w / 4, y + h / 2 + 8, 'N', 't') + T(x + 3 * w / 4, y + h / 2 + 8, 'S', 't')
def nail(x, y, rot=0): return g(rect(-5, -40, 10, 80, GREY, 2) + rect(-14, -46, 28, 10, GREY, 3), x, y, 1, rot)
def eye(x, y, s=1): return g(path('M-50,0 Q0,-45 50,0 Q0,45 -50,0Z', '#fff') + circ(0, 0, 18, '#6b4a3a') + dot(0, 0, 8), x, y, s)
def emwave(x0, L, y0, a=90, wlen=300):
    pts = range(0, L + 1, wlen // 4)
    b = thin(x0, y0, x0 + L + 30, y0, INK, 3)
    b += wl([(x0 + i, y0 - a * math.sin(2 * math.pi * i / wlen)) for i in range(0, L + 1, 5)], RED, 4)
    b += wl([(x0 + i + .5 * a * math.sin(2 * math.pi * i / wlen), y0 + .35 * a * math.sin(2 * math.pi * i / wlen)) for i in range(0, L + 1, 5)], BLUE, 4)
    b += ''.join(arr_c(x0 + i, y0, x0 + i, y0 - a * math.sin(2 * math.pi * i / wlen), RED, 3) for i in pts if i % wlen)
    return b
put(F1, 'term.3', title('The pin jumps to the magnet') + magnet(480, 270) + nail(330, 300, 90) + dashed([(380, 300), (470, 300)], RED, 4) + T(425, 345, 'small gap', 's') + T(330, 380, 'pin', 's') + T(580, 360, 'magnet', 's'))
put(F1, 'term.26', title('Light: two fields, one wave') + emwave(60, 640, 320) + T(300, 150, 'electric', 't').replace('class="t"', 'class="t" style="fill:#e8593b"') + T(560, 500, 'magnetic', 't') + T(400, 570, 'the wave travels this way', 's') + arr_c(60, 540, 240, 540, INK, 3))
put(F1, 'term.31', title('Sun and Earth, not touching') + sun(130, 300, 70) + circ(660, 300, 55, BLUE) + path('M630,280 q20,-20 40,0 q-10,25 -30,20Z', GREEN) + dashed([(215, 300), (600, 300)], INK, 4) + T(400, 280, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"') + T(400, 420, 'what reaches across the gap?', 's'))
put(F1, 'term.33', title('A flat sheet') + '<polygon class="o" points="120,200 680,200 760,480 40,480" fill="#cfe9f5"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.35:.0f}" fill="none" stroke="#4aa3df" stroke-width="3"/>' for x, y, w in ((300, 330, 30), (300, 330, 60), (300, 330, 90), (540, 400, 25), (540, 400, 50))) + T(400, 540, 'small ripples spread across it', 's'))
put(F1, 'term.34', title('An electron around the atom') + circ(400, 320, 170, '#bfe3f544') + circ(400, 320, 110, '#bfe3f566') + circ(400, 320, 40, '#e8593b') + T(400, 332, '+', 't') + f'<ellipse cx="400" cy="320" rx="230" ry="110" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + circ(630, 320, 20, YEL) + T(630, 330, '-', 't') + T(400, 520, 'a tiny dot circling a larger cloud', 's'))
def filings(cx, cy, n=70):
    b = ''
    for k in range(4):
        ra, rb = 130 + k * 55, 40 + k * 65
        for j in range(n):
            t1, t2 = 2 * math.pi * j / n, 2 * math.pi * (j + .45) / n
            b += thin(round(cx + ra * math.cos(t1)), round(cy + rb * math.sin(t1)), round(cx + ra * math.cos(t2)), round(cy + rb * math.sin(t2)), '#4a4f66', 3)
    return b
put(F1, 'expl.8', title('Iron filings show the field') + rect(40, 90, 720, 480, '#fff', 8) + filings(400, 330) + magnet(300, 305, 200, 50) + T(400, 592, 'iron filings on a white card', 's'))
put(F1, 'expl.13', title('Light carries both fields to the eye') + circ(110, 320, 40, YEL) + thin(110, 360, 110, 400, INK, 6) + emwave(160, 460, 320, 70, 230) + eye(700, 320, 1.1) + T(110, 450, 'lamp', 's') + T(700, 390, 'eye', 's') + T(400, 530, 'electric and magnetic, at right angles', 's'))
put(F1, 'expl.14', title('Light takes time to arrive') + circ(110, 300, 60, '#9a8a5a') + T(110, 400, 'dimming Sun', 's') + circ(680, 300, 55, BLUE) + path('M650,285 q20,-20 40,0 q-10,25 -30,20Z', GREEN) + T(680, 390, 'Earth', 's') + ''.join(f'<path d="M{x},{300-h} Q{x+30},300 {x},{300+h}" fill="none" stroke="#f2a516" stroke-width="5"/>' for x, h in ((300, 70), (370, 90), (440, 110))) + T(370, 190, '8 minutes 20 seconds', 's') + T(370, 220, 'the light is still on its way', 's') + arr_c(250, 300, 520, 300, INK, 3))
put(F1, 'expl.15', title('Which is real: field or page?') + thin(400, 220, 400, 520, INK, 8) + thin(150, 230, 650, 230, INK, 8) + circ(400, 220, 12, RED) + thin(220, 230, 220, 320) + thin(580, 230, 580, 320)
    + path('M130,320 Q220,380 310,320Z', '#d8dde6') + path('M490,320 Q580,380 670,320Z', '#d8dde6') + circ(220, 290, 70, '#fff3b855') + circ(220, 290, 45, '#fff3b877') + magnet(175, 260, 90, 30) + rect(540, 240, 80, 80, '#fff', 4) + T(580, 275, 'E = ?', 's') + T(580, 300, 'x + y', 's') + path('M360,540 L440,540 L460,580 L340,580Z', GREY) + T(220, 420, 'field around a magnet', 's') + T(580, 420, 'a page of equations', 's'))
put(F1, 'expl.17', title('A sheet of water with ripples') + rect(40, 90, 720, 450, '#9dd3f0', 20) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.45:.0f}" fill="none" stroke="#fff" stroke-width="4"/>' + circ(x, y, 5, INK) for x, y, r in ((200, 250, 50), (200, 250, 85), (520, 190, 40), (520, 190, 70), (600, 400, 45), (600, 400, 80), (260, 440, 30))) + T(200, 330, 'electron', 's') + T(520, 130, 'electron', 's') + T(600, 480, 'electron', 's') + T(400, 575, 'every ripple is an electron', 's'))
def bag(x, y, full):
    w, h = (130, 170) if full else (110, 150)
    b = path(f'M{x},{y+20} Q{x+w/2},{y-30} {x+w},{y+20} L{x+w+(14 if full else 0)},{y+h} Q{x+w/2},{y+h+(18 if full else 0)} {x-(14 if full else 0)},{y+h}Z', '#4aa3df')
    return b + rect(x + 20, y + h * .55, w - 40, h * .3, '#2f7fb8', 8) + path(f'M{x+25},{y+10} Q{x+w/2},{y-50} {x+w-25},{y+10}', 'none', 7)
def scale(x, y, reading):
    return rect(x, y + 190, 240, 36, GREY, 8) + rect(x + 70, y + 226, 100, 24, '#6b6b78', 6) + T(x + 120, y + 214, reading, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
put(F2, 'term.4', title('Which bag weighs more?') + bag(130, 150, True) + scale(75, 130, '6 kg') + bag(520, 170, False) + scale(455, 130, '1 kg') + T(195, 460, 'full bag', 't') + T(580, 460, 'empty bag', 't') + T(400, 540, 'the scale shows the weight', 's'))
put(F2, 'expl.9', title('Water pushes from every side') + rect(30, 110, 420, 440, '#9dd3f0', 10) + rect(150, 290, 180, 90, '#c9a36a', 6)
    + ''.join(arr_c(x, 200, x, 285, RED, 3) for x in (180, 240, 300)) + ''.join(arr_c(x, 520, x, 385, RED, 4) for x in (180, 240, 300)) + arr_c(80, 335, 145, 335, RED, 3) + arr_c(400, 335, 335, 335, RED, 3) + T(240, 160, 'short push down', 's') + T(240, 580, 'long push up', 's')
    + path('M540,150 L540,130 L600,130 L600,150 L630,200 L630,540 L510,540 L510,200Z', '#eaf6fc') + path('M512,230 L628,230 L628,538 L512,538Z', '#9dd3f0') + ''.join(f'<path d="M510,{y} Q{510-d//2},{y-5} {510-d},{y+200-y//3}" fill="none" stroke="#4aa3df" stroke-width="5" stroke-linecap="round"/>' + dot(510, y, 5) for y, d in ((300, 60), (400, 100), (500, 130))) + T(570, 590, 'lowest jet goes farthest', 's'))
def egg(x, y, rot=0, s=1): return g(el(0, 0, 50, 38, '#fff8e0'), x, y, s, rot)
put(F5, 'expl.7', title('One boiled egg, three ways to spin') + ground(430, '#d9c9a0') + egg(140, 400, 0) + f'<path d="M90,380 Q140,350 190,380" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + T(140, 500, 'lying and spinning', 's')
    + egg(400, 392, -55) + f'<path d="M340,330 Q400,285 460,330" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + T(400, 500, 'tilting up', 's') + egg(660, 378, -90) + f'<path d="M610,300 Q660,255 710,300" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + T(660, 500, 'spinning upright', 's'))
def doll(x, y, rot=0, s=1):
    return g(circ(0, 0, 60, '#e8593b') + path('M-45,-30 Q0,-150 45,-30Z', '#f6c744') + circ(0, -122, 28, '#f2c6a0') + path('M-26,-140 L-14,-166 L0,-146 L14,-166 L26,-140Z', YEL), x, y, s, rot)
put(F5, 'expl.11', title('A round-bottom doll rights itself') + ground(470, '#d9c9a0') + doll(220, 410, 25, .9) + dot(222, 446, 9, RED) + T(130, 330, 'low centre', 's') + T(130, 358, 'of weight', 's') + f'<path d="M330,440 Q370,490 300,500" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + g(path('M-12,-130 L12,-130 L12,120 L0,150 L-12,120Z', '#e8c67a'), 600, 420, 1, 28) + T(600, 560, 'a pencil on its point falls', 's') + T(220, 560, 'the doll rocks back', 's'))
def ruler(x, y, n=8): return rect(x, y, n * 30 + 10, 40, '#ffe7a0', 4) + ''.join(thin(x + 5 + k * 30, y, x + 5 + k * 30, y + (22 if k % 2 == 0 else 14), INK, 2) for k in range(n + 1))
def band(x1, x2, y): return wl([(x1 + (x2 - x1) * k / 14, y + (14 if k % 2 else -14)) for k in range(15)], '#c0392b', 6)
put(F3, 'expl.8', title('Equal pulls stretch bands equally') + thin(60, 250, 740, 250, '#a9794a', 12) + band(160, 300, 250) + band(500, 640, 250) + rect(386, 215, 28, 70, RED, 4) + T(400, 190, 'flag', 's') + T(230, 200, 'rubber band', 's') + T(570, 200, 'rubber band', 's')
    + ruler(110, 380) + ruler(470, 380) + dashed([(160, 290), (160, 380)], RED, 3) + dashed([(300, 290), (300, 380)], RED, 3) + dashed([(500, 290), (500, 380)], RED, 3) + dashed([(640, 290), (640, 380)], RED, 3) + T(230, 470, 'same length', 's') + T(570, 470, 'same length', 's') + T(400, 540, 'neither side wins', 's'))
def chappal(x, y, s=1): return g(path('M-110,0 Q-110,-24 -80,-24 L90,-24 Q120,-24 120,0 Q120,22 90,22 L-80,22 Q-110,22 -110,0Z', '#6b4a3a') + path('M-30,-24 Q0,-90 50,-24', 'none', 10), x, y, s)
put(F4, 'term.15', title('A chappal grips the road') + ground(380, '#bdb08a') + wl([(40 + i, 380 + 8 * math.sin(i / 13) + 5 * math.sin(i / 5)) for i in range(0, 721, 8)], INK, 5) + chappal(350, 340, 1.1) + arr_c(280, 410, 450, 410, RED, 4) + T(380, 480, 'rough road: friction along the ground', 's') + T(380, 530, 'the rubbing pushes the chappal forward', 's'))
put(F4, 'expl.12', title('A charged comb lifts paper scraps') + rect(260, 120, 280, 40, '#2a2f45', 6) + ''.join(rect(262 + 24 * k, 160, 12, 40, '#2a2f45', 2) for k in range(11)) + ground(500, '#d9c9a0') + ''.join(g(rect(-12, -6, 24, 12, '#fff', 2), x, y, 1, r) for x, y, r in ((290, 260, 15), (360, 230, -10), (440, 270, 25), (500, 240, 5), (330, 480, 0), (420, 485, 0), (560, 488, 0), (220, 490, 0)))
    + ''.join(arr_c(x, y + 30, x, y + 5, RED, 2.5) for x, y in ((290, 330), (360, 300), (440, 340), (500, 310))) + T(400, 580, 'scraps jump up to the teeth', 's') + T(160, 150, 'plastic comb', 's') + thin(210, 150, 255, 140, INK, 2))
put(F5, 'expl.14', title('Standing on the water skin') + rect(0, 330, 800, 270, '#9dd3f0', 0) + path('M0,330 L260,330 Q300,330 330,350 Q345,360 360,350 Q390,330 420,330 L520,330 Q560,330 580,345 Q600,355 620,345 Q640,330 670,330 L800,330', 'none', 4)
    + el(330, 322, 55, 8, STEEL) + T(330, 280, 'needle', 's') + g(el(0, 0, 30, 14, '#5a4a3a') + ''.join(thin(sx * 10, 6, sx * 60, 30 + k * 4, '#5a4a3a', 4) for sx in (-1, 1) for k in range(2)) + thin(-10, -6, -60, -34, '#5a4a3a', 4) + thin(10, -6, 60, -34, '#5a4a3a', 4), 600, 318, 1) + T(600, 240, 'pond skater', 's')
    + T(400, 500, 'the surface dents but does not break', 's'))
put(F5, 'expl.15', title('A small model ship in a long tank') + rect(30, 280, 740, 220, '#9dd3f0', 8) + rect(30, 250, 740, 30, GREY, 4) + rect(330, 205, 120, 52, STEEL, 6) + circ(350, 270, 10, INK) + circ(430, 270, 10, INK) + thin(390, 257, 390, 330, INK, 3) + path('M300,330 L480,330 L455,375 L325,375Z', '#c0392b') + rect(360, 300, 60, 30, '#fff', 3)
    + '<path d="M120,380 L560,380 L520,480 L180,480Z" fill="#7b8794" opacity=".25" stroke="#1f2440" stroke-dasharray="8 7" stroke-width="3"/>' + T(390, 190, 'towing carriage', 's') + T(390, 540, 'a full-sized ship drawn faintly behind', 's') + arr_c(520, 230, 640, 230, INK, 3))

# ---------- evolution ----------
E1, E2, E3, E4 = 'sci.evolution.story-of-life.L4', 'sci.evolution.fossils-and-extinction.L4', 'sci.evolution.inheritance.L4', 'sci.evolution.human-origins.L4'
def cellp(x, y, r, f='#9bd36b'): return circ(x, y, r, f) + circ(x - r * .15, y - r * .1, r * .35, '#4c9a3a')
cards = [('cell', lambda: cellp(0, 0, 34)), ('green mat', lambda: rect(-50, -14, 100, 28, '#4c9a3a', 8)), ('jellyfish', lambda: path('M-40,10 Q-40,-40 0,-40 Q40,-40 40,10Z', '#f4a6b8') + ''.join(path(f'M{dx},10 q-6,20 0,40', 'none', 4) for dx in (-24, 0, 24))),
         ('fern', lambda: thin(0, 40, 0, -40, '#3b7a2c', 5) + ''.join(leafy_s(dy) for dy in (-30, -10, 10, 28))), ('flower', lambda: ''.join(el(0, -22, 12, 20, PINK, a) for a in range(0, 360, 60)) + circ(0, 0, 13, YEL)), ('us', lambda: dot(0, 0, 8, RED))]
def leafy_s(dy): return thin(0, dy, -26, dy - 14, '#3b7a2c', 5) + thin(0, dy, 26, dy - 14, '#3b7a2c', 5)
put(E1, 'summary', title('Life on a rope across the floor') + '<path d="M30,330 Q200,300 400,330 Q600,360 770,320" fill="none" stroke="#a9794a" stroke-width="9" stroke-linecap="round"/>'
    + ''.join(rect(20 + k * 127, 110, 112, 130, '#fff', 8) + g(cards[k][1](), 76 + k * 127, 165, 1) + T(76 + k * 127, 222, cards[k][0], 's') + thin(76 + k * 127, 240, 76 + k * 127, 320 + 8 * math.sin(k), INK, 3) for k in range(6))
    + T(70, 400, 'oldest', 's') + T(730, 400, 'newest', 's') + T(400, 540, 'each step is further along the rope', 's'))
put(E4, 'expl.10', title('Big brains need more food') + thin(400, 190, 400, 500, INK, 8) + thin(150, 230, 650, 230, INK, 8) + circ(400, 230, 12, RED) + thin(220, 230, 220, 330) + thin(580, 230, 580, 330) + path('M110,330 Q220,400 330,330Z', '#d8dde6') + path('M470,330 Q580,400 690,330Z', '#d8dde6')
    + g(el(0, 0, 60, 44, '#f4b6c6') + path('M-40,-10 Q-10,-30 20,-8 M-30,16 Q0,-2 34,18', 'none', 3), 220, 280, 1) + T(220, 430, 'a big brain', 's') + g(flame(0, 20, .6) + path('M-30,22 L30,22 L18,40 L-18,40Z', '#6b6b78'), 500, 290, 1) + g(path('M0,-26 L12,0 L0,30 L-12,0Z', '#e8d8b0'), 580, 290, 1) + el(655, 300, 26, 16, '#c0392b') + T(580, 430, 'fire, roots, meat', 's') + T(400, 540, 'what did it take to feed it?', 's') + T(220, 188, '?', 't') + T(580, 188, '?', 't'))
put(E1, 'term.18', title('A green film on a pond') + rect(0, 300, 800, 300, '#7cc4ee', 0) + path('M0,300 L800,300', 'none', 4) + '<path d="M80,306 Q400,330 720,306 L720,322 Q400,346 80,322Z" fill="#4c9a3a" stroke="#1f2440" stroke-width="4"/>' + circ(400, 175, 85, '#e7f3df') + ''.join(cellp(400 + dx * .85, 175 + dy * .85, 17) for dx, dy in ((-40, -30), (10, -40), (45, -10), (-20, 20), (30, 40), (-55, 25))) + dashed([(335, 230), (260, 310)]) + dashed([(465, 230), (540, 310)]) + T(400, 440, 'a film of tiny green cells', 's') + T(400, 285, 'zoom in', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

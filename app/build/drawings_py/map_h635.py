"""Code-drawn set-up pictures and 'spot it' pictures (batch h635): single objects, simple tools, set-ups and plans in the flat house look.
Everything is a schematic drawing; numbers on tables are left blank on purpose (nothing invented).
python3 app/build/drawings_py/map_h635.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

out = {}
W, CREAM, PAPER, WOOD, WOOD2 = '#ffffff', '#fff6e0', '#fffdf5', '#c98f55', '#e2b27a'
GREY, LGREY, STEEL, WATER, SKY = '#9aa0b4', '#d9dce6', '#c9ced9', '#7fb7e6', '#cfe8f7'
RED, ORG, YEL, GREEN, BLUE, PURPLE, BROWN = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3', '#a0693a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def S(sw, dash=None): return f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '')
def R(x, y, w, h, f, rx=0, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {S(sw)}/>'
def C(x, y, r, f, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {S(sw)}/>'
def E(x, y, rx, ry, f, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {S(sw)} transform="rotate({rot} {x} {y})"/>'
def P(ps, f, sw=4): return f'<polygon points="{pts(ps)}" fill="{f}" {S(sw)}/>'
def PA(d, f='none', sw=4, dash=None): return f'<path d="{d}" fill="{f}" {S(sw, dash)}/>'
def L(x1, y1, x2, y2, col=INK, w=4, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def AR(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); h = 16
    return (L(x1, y1, x2 - math.cos(a) * 8, y2 - math.sin(a) * 8, col, w) +
            f'<polygon points="{x2:.1f},{y2:.1f} {x2 - h * math.cos(a - .45):.1f},{y2 - h * math.sin(a - .45):.1f} {x2 - h * math.cos(a + .45):.1f},{y2 - h * math.sin(a + .45):.1f}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
def T(x, y, s, c='s', a='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}">{s}</text>'
def TT(s): return T(400, 44, s, 't')
def CAP(s): return T(400, 580, s, 's')
def table(x, y, w, h, rows, cols, f=PAPER, hh=None):
    s = R(x, y, w, h, f, 4, 4); rh, cw = h / rows, w / cols
    for i in range(1, rows): s += L(x, y + i * rh, x + w, y + i * rh, INK, 2.5)
    for j in range(1, cols): s += L(x + j * cw, y, x + j * cw, y + h, INK, 2.5)
    return s
def ruler(x, y, w, h=34, n=10, vertical=False):
    s = ''
    if not vertical:
        s += R(x, y, w, h, '#f6e38a', 3, 3.5)
        for i in range(n + 1):
            tl = h * (.55 if i % 5 == 0 else .35); s += L(x + 8 + i * (w - 16) / n, y, x + 8 + i * (w - 16) / n, y + tl, INK, 2.5)
    else:
        s += R(x, y, h, w, '#f6e38a', 3, 3.5)
        for i in range(n + 1):
            tl = h * (.55 if i % 5 == 0 else .35); s += L(x, y + 8 + i * (w - 16) / n, x + tl, y + 8 + i * (w - 16) / n, INK, 2.5)
    return s
def table_top(y=470): return R(0, y, 800, 600 - y, '#e9c9a0', 0, 4) + L(0, y, 800, y, INK, 4)
def bg_table(): return table_top(470)
_id = [0]
def clipped(path_d, inner):
    _id[0] += 1; i = f'k{_id[0]}'
    return f'<defs><clipPath id="{i}"><path d="{path_d}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'
def bottle(x, y, w=70, h=170, liquid=None, level=.6, foam=None):
    nk = w * .3
    d = (f'M{x - nk / 2},{y} L{x + nk / 2},{y} L{x + nk / 2},{y + 30} C{x + w / 2},{y + 45} {x + w / 2},{y + 55} {x + w / 2},{y + 70} L{x + w / 2},{y + h - 8} '
         f'Q{x + w / 2},{y + h} {x + w / 2 - 8},{y + h} L{x - w / 2 + 8},{y + h} Q{x - w / 2},{y + h} {x - w / 2},{y + h - 8} L{x - w / 2},{y + 70} C{x - w / 2},{y + 55} {x - w / 2},{y + 45} {x - nk / 2},{y + 30}Z')
    s = f'<path d="{d}" fill="#e8f4fb"/>'
    if liquid:
        top = y + h - (h - 30) * level
        inner = f'<rect x="{x - w}" y="{top}" width="{2 * w}" height="{h}" fill="{liquid}"/>'
        if foam: inner += f'<rect x="{x - w}" y="{top - foam}" width="{2 * w}" height="{foam}" fill="#fffdf5"/>' + L(x - w, top - foam, x + w, top - foam, INK, 2.5)
        s += clipped(d, inner)
    return s + f'<path d="{d}" fill="none" {S(4)}/>' + R(x - nk / 2 - 3, y - 12, nk + 6, 14, '#e8593b', 3, 3.5)
def bowl(x, y, w=140, h=60, f='#f2f2f2'):
    return f'<path d="M{x - w / 2},{y} L{x + w / 2},{y} C{x + w / 2},{y + h * 1.3} {x - w / 2},{y + h * 1.3} {x - w / 2},{y}Z" fill="{f}" {S(4)}/>'
def katori(x, y, w=70, h=34, f='#d6dbe6'):
    return f'<path d="M{x - w / 2},{y} L{x + w / 2},{y} C{x + w / 2 - 4},{y + h} {x - w / 2 + 4},{y + h} {x - w / 2},{y}Z" fill="{f}" {S(4)}/>' + E(x, y, w / 2, 7, '#eceff6', 3.5)
def bar_dots(x, y, n, f, r=6, sp=14, cols=6):
    return ''.join(C(x + (i % cols) * sp, y - (i // cols) * sp, r, f, 2) for i in range(n))
def book(x, y, w=160, h=22, f=BLUE):
    return R(x, y, w, h, f, 3, 4) + L(x + 10, y + h / 2, x + w - 4, y + h / 2, W, 2.5)
def mirror(x, y, w=110, h=70, rot=0):
    return f'<g transform="rotate({rot} {x} {y})">' + R(x - w / 2, y - h / 2, w, h, '#dff1fb', 3, 5) + L(x - w / 2 + 14, y + h / 2 - 10, x - w / 2 + 40, y - h / 2 + 10, W, 4) + '</g>'

# ============ food: foam test, ten cups, TV advert, nutrition table ============
U = 'sci.food.is-my-food-pure.L5'
body = bg_table()
for cx, foam, nm in ((230, 26, 'thin foam'), (570, 96, 'thick foam')):
    body += bottle(cx, 130, 110, 330, '#f6dc8a', .62, foam)
    top = 130 + 330 - (300) * .62 - foam
    body += ruler(cx + 90, top - 6, 150, 28, 5, True) if False else ''
    # ruler stands beside the bottle with its zero at the bottom of the foam
    ytop = 130 + 330 - 300 * .62
    body += R(cx + 62, ytop - 130, 30, 130, '#f6e38a', 3, 3.5) + ''.join(L(cx + 62, ytop - 130 + 8 + i * 11.4, cx + 62 + (17 if i % 5 == 0 else 10), ytop - 130 + 8 + i * 11.4, INK, 2.5) for i in range(10))
    body += L(cx + 55, ytop - foam, cx + 100, ytop - foam, RED, 3.5, '6 5') + L(cx + 55, ytop, cx + 100, ytop, RED, 3.5, '6 5')
    body += T(cx, 510 + 50, nm) if False else T(cx, 540, nm)
put(U, 'setup.a2.2', body + TT('Measure the foam layer'))

U = 'sci.food.is-my-food-pure.L5'
body = bg_table() + f'<rect x="20" y="330" width="760" height="22" fill="#d9a870" stroke="{INK}" stroke-width="4"/>'.replace('330', '400') 
codes = ['A4', 'K9', 'C2', 'M7', 'F1', 'T5', 'B8', 'R3', 'H6', 'P0']
pc = ['#f7f3e8', '#efe3c4', '#e8d9a8', '#f0f0f0', '#e9c9a0', '#fff8e0', '#ddd3bc', '#f4ead0', '#e6e0d0', '#f1dfb2']
body = R(20, 440, 760, 40, WOOD2, 6, 4) + L(30, 480, 30, 580, INK, 5) + L(770, 480, 770, 580, INK, 5)
for i in range(10):
    x = 70 + i * 73
    body += P([(x - 28, 376), (x + 28, 376), (x + 20, 440), (x - 20, 440)], W, 4) + E(x, 376, 28, 8, '#f2f2f2', 3.5) + E(x, 378, 20, 5, pc[i], 2.5)
    body += R(x - 20, 398, 40, 22, CREAM, 3, 2.5) + T(x, 415, codes[i], 's')
put(U, 'setup.p2.0', body + TT('Ten cups, each with a code') + CAP('a pinch of powder in each cup'))

U = 'sci.food.junk-food.L5'
pitch = ''.join(R(150 + i * 0, 0, 0, 0, 'none', 0, 0) for i in range(0))
body = R(60, 380, 300, 18, WOOD2, 4, 4) + L(110, 398, 110, 520, INK, 5) + L(310, 398, 310, 520, INK, 5)
body += R(40, 130, 340, 250, '#2b2f45', 14, 5) + R(62, 150, 296, 190, '#4f9a45', 6, 3)
body += E(210, 245, 130, 78, '#6bbd57', 3) + R(185, 225, 50, 40, '#d8c67a', 0, 2.5)
for xx in (190, 210, 230): body += L(xx, 215, xx, 235, INK, 2.5) if False else ''
for xx in (194, 210, 226): body += L(xx, 222, xx, 232, W, 3) + L(xx, 258, xx, 268, W, 3)
body += C(280, 215, 6, RED, 2.5) + R(62, 306, 296, 34, RED, 0, 3) + R(80, 310, 12, 26, '#7a2b1c', 3, 2.5) + R(78, 304, 16, 7, '#e8e8e8', 2, 2) + T(220, 330, 'cola', 's')
body += C(210, 364, 5, '#6fe08a', 1.5)
body += PA('M420,180 L720,180 L720,500 L420,500Z', PAPER, 4) + T(570, 222, 'Adverts seen', 's')
body += L(430, 240, 710, 240, INK, 3) + L(570, 240, 570, 490, INK, 2.5)
for i, (nm, n) in enumerate((('food', 2), ('toys', 1), ('cola', 3))):
    yy = 290 + i * 75; body += T(500, yy + 8, nm, 's')
    for k in range(n): body += L(590 + k * 18, yy - 14, 590 + k * 18, yy + 16, INK, 4)
put(U, 'spot.1', body + TT('A cricket match, adverts and a tally') + CAP('count the adverts as they come'))

U = 'sci.food.nutrients.L3'
body = R(100, 60, 600, 470, '#f7d6a0', 14, 5) + R(130, 120, 540, 380, W, 8, 4)
body += T(400, 100, 'Nutrition information', 't')
body += T(400, 158, 'per 100 g', 's') + L(150, 178, 650, 178, INK, 5)
for i, nm in enumerate(('Protein', 'Carbohydrate', 'Fat')):
    y = 250 + i * 90
    body += T(160, y, nm, 't', 'start') + T(630, y, '__ g', 't', 'end') + L(150, y + 24, 650, y + 24, INK, 2.5)
put(U, 'spot.5', body)

# ============ forces ============
U = 'sci.forces.direction-and-size.L4'
A, B, Cc = (180, 440), (500, 440), (500, 230)
body = table_top(500) + AR(*A, *B, BLUE, 8) + AR(*B, *Cc, ORG, 8) + L(180, 440, 500, 230, GREEN, 5, '10 8')
ang = math.degrees(math.atan2(Cc[1] - A[1], Cc[0] - A[0]))
body += f'<g transform="translate(180 440) rotate({ang:.1f})">' + R(-6, -50, 400, 40, '#f6e38a', 3, 3.5) + ''.join(L(8 + i * 38, -50, 8 + i * 38, -50 + (22 if i % 5 == 0 else 14), INK, 2.5) for i in range(11)) + '</g>'
body += PA('M476,440 L476,416 L500,416', 'none', 3) + C(180, 440, 8, INK, 2)
body += T(340, 480, 'first arrow', 's') + T(560, 335, 'second', 's', 'start') + T(560, 360, 'arrow', 's', 'start') + T(410, 385, 'closing line', 's')
put(U, 'setup.a4.1', body + TT('Measure the closing line'))

U = 'sci.forces.flight.L4'
body = R(0, 480, 800, 120, '#8a8d99', 0, 4) + ''.join(L(40 + i * 120, 550, 100 + i * 120, 550, W, 6) for i in range(7))
body += PA('M180,445 L180,405 Q188,352 236,347 L592,347 L592,445Z', YEL, 4)
body += P([(232, 347), (254, 266), (302, 266), (302, 347)], SKY, 4)
body += R(330, 302, 230, 45, '#b5412a', 4, 3.5) + L(330, 302, 330, 347, INK, 3)
body += L(302, 262, 302, 347, INK, 6) + L(588, 258, 588, 347, INK, 6)
body += P([(236, 266), (610, 250), (622, 286), (300, 292)], '#2b2f45', 4)
body += PA('M190,420 L240,420', 'none', 4) + C(194, 380, 11, '#fff3b0', 3.5)
body += C(210, 452, 32, '#2b2f45') + C(210, 452, 13, STEEL) + C(520, 452, 36, '#2b2f45') + C(520, 452, 14, STEEL)
body += PA('M480,420 Q520,380 565,420', 'none', 4)
sheet = 'M606,272 C650,236 690,300 722,266 C752,240 764,300 742,340 C722,372 760,396 744,430 L714,430 C730,398 696,378 714,344 C728,312 710,296 690,316 C666,340 640,300 624,306Z'
body += PA(sheet, 'rgba(127,183,230,.6)', 3.5)
body += T(668, 218, 'loose sheet', 's') + T(668, 244, 'flaps', 's') if False else T(650, 215, 'loose plastic sheet', 's')
body += T(180, 515, 'facing this way', 's') if False else ''
put(U, 'spot.2', body + TT('An auto-rickshaw at the roadside') + CAP('the loose plastic sheet flaps at the back'))

U = 'sci.forces.four-forces.L4'
def tide(y0, level, name, mark):
    cp = f'tp{y0}'
    surf = f'M40,{y0 + 300} L440,{y0 + 165} L760,{y0 + 165} L760,{y0 + 220} L40,{y0 + 220}Z'
    wall = R(630, y0 + 20, 130, 145, '#bfae96', 0, 4)
    for r_ in range(1, 4): wall += L(630, y0 + 20 + r_ * 36, 760, y0 + 20 + r_ * 36, INK, 2)
    for r_, off in ((0, 40), (1, 75), (2, 40), (3, 75)): wall += L(630 + off, y0 + 20 + r_ * 36, 630 + off, y0 + 56 + r_ * 36, INK, 2) if r_ < 4 else ''
    inner = R(40, y0, 720, 220, SKY, 0, 0) + wall + R(40, y0 + level, 590, 220 - level, WATER, 0, 0) + PA(f'M40,{y0 + level} L630,{y0 + level}', 'none', 4) + PA(surf, '#ecd9a0', 4)
    if mark: inner += L(630, y0 + mark, 760, y0 + mark, '#5b4a3a', 4, '8 6')
    return f'<defs><clipPath id="{cp}"><rect x="40" y="{y0}" width="720" height="220"/></clipPath></defs><g clip-path="url(#{cp})">{inner}</g>' + f'<rect x="40" y="{y0}" width="720" height="220" fill="none" {S(4)}/>' + T(60, y0 + 34, name, 't', 'start')
body = tide(70, 95, 'High tide', None) + tide(320, 175, 'Low tide', 95)
put(U, 'spot.3', body + CAP('the same beach and wall, a few hours apart'))

U = 'sci.forces.friction.L5'
body = R(0, 480, 800, 120, '#9a9488', 0, 4) + L(0, 480, 800, 480, INK, 4)
def tyre(cx, cy, tread):
    s = C(cx, cy, 130, '#2b2f45', 5) + C(cx, cy, 82, '#3a3f58', 3)
    if tread:
        for k in range(26):
            a = k * 2 * math.pi / 26
            s += L(cx + math.cos(a) * 94, cy + math.sin(a) * 94, cx + math.cos(a) * 124, cy + math.sin(a) * 124, '#8d92aa', 8)
        s += C(cx, cy, 108, 'none', 3).replace(f'stroke="{INK}"', 'stroke="#8d92aa"')
    return s + C(cx, cy, 58, STEEL, 4) + C(cx, cy, 16, GREY, 3) + ''.join(C(cx + math.cos(a) * 36, cy + math.sin(a) * 36, 6, '#6e748c', 2) for a in [k * 2 * math.pi / 5 for k in range(5)])
body += tyre(220, 340, False) + tyre(580, 340, True) + T(220, 530, 'smooth tyre') + T(580, 530, 'deep tread')
put(U, 'spot.5', body + TT('Two tyres at a tyre shop'))

U = 'sci.forces.measuring-forces.L4'
body = R(0, 0, 800, 470, SKY, 0, 0) + R(0, 470, 800, 130, '#8a8d99', 0, 4) + L(0, 470, 800, 470, INK, 4)
xs = [90, 290, 490, 690]
for x in xs: body += R(x - 7, 150, 14, 330, WOOD, 2, 4) + R(x - 38, 168, 76, 12, WOOD, 2, 4)
for a, b_ in zip(xs, xs[1:]):
    for y in (160, 200, 240):
        body += PA(f'M{a},{y} Q{(a + b_) / 2},{y + 70} {b_},{y}', 'none', 3.5)
body += ''.join(C(x, y, 7, '#e6efe6', 3) for x in xs for y in (160, 200, 240))
for x in xs: body += L(x, 170, x, 250, INK, 3) if False else ''
put(U, 'spot.1', body + TT('Wires sag between the poles'))

U = 'sci.forces.normal-force.L4'
body = R(0, 470, 800, 130, '#e9c9a0', 0, 4) + L(0, 470, 800, 470, INK, 4)
for x0, cols in ((60, (BLUE, RED, GREEN)), (570, (ORG, PURPLE, YEL))):
    for i, c in enumerate(cols): body += R(x0, 470 - 50 * (i + 1), 170, 50, c, 3, 4) + L(x0 + 14, 470 - 50 * i - 25, x0 + 156, 470 - 50 * i - 25, W, 2.5)
zig = [(230 + i * 28, 318 + (0 if i % 2 == 0 else 26)) for i in range(14)]
body += f'<polyline points="{pts(zig)}" fill="none" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>' + f'<polyline points="{pts(zig)}" fill="none" stroke="#fffdf5" stroke-width="6" stroke-linejoin="round"/>'
for cx in (286, 398, 510):
    body += bottle(cx, 150, 56, 160, '#9fd3ec', .7)
body += T(400, 530, 'paper pleated like a fan, across the gap', 's')
put(U, 'setup.ch1.1', body + TT('A paper bridge with three bottles'))

# ============ light ============
U = 'sci.light.invisible-light.L4'
body = R(0, 0, 800, 600, '#ecefe0', 0, 0)
# plan view: remote left, mirror at 45 degrees, phone below
body += R(70, 215, 240, 50, '#3a3f58', 12, 4) + C(120, 240, 11, RED, 3) + R(190, 230, 40, 20, '#6e748c', 4, 3) + R(300, 224, 24, 32, '#5a5f78', 5, 3.5) + C(324, 240, 7, '#c8a8ff', 2.5)
body += ''.join(L(335 + i * 0, 240 + d, 470, 240 + d * .3, '#b08adf', 3, '6 6') for i, d in enumerate((-14, 0, 14)))
body += f'<g transform="rotate(45 520 240)">' + R(480, 232, 80, 14, '#dff1fb', 3, 3.5) + L(486, 238, 534, 238, W, 3) + '</g>'
body += L(335, 240, 520, 240, '#b08adf', 4, '8 7') + L(520, 240, 520, 440, '#b08adf', 4, '8 7')
body += R(480, 440, 80, 140, '#2b2f45', 14, 4) + C(520, 468, 13, '#5a5f78', 4) + C(520, 468, 5, '#c8a8ff', 2)
body += T(190, 175, 'remote', 's') + T(190, 300, 'its tip faces the mirror', 's') + T(655, 240, 'mirror at an angle', 's') + T(655, 520, 'phone camera', 's', 'middle') + T(260, 420, 'seen from above', 's')
put(U, 'setup.ch1.1', body + TT('See the tip in the mirror'))

U = 'sci.light.invisible-light.L4'
body = R(0, 0, 800, 600, '#ecefe0', 0, 0)
body += R(340, 250, 90, 230, '#4aa3df', 5, 4) + L(354, 250, 354, 480, W, 3) + T(385, 380, 'book', 's')
body += R(82, 190, 36, 22, '#8d92aa', 4, 4) + C(100, 165, 28, YEL, 4) + ''.join(L(100 + math.cos(a) * 36, 165 + math.sin(a) * 36, 100 + math.cos(a) * 48, 165 + math.sin(a) * 48, '#f2a516', 4) for a in [k * math.pi / 5 + math.pi * .1 for k in range(2, 9)] if True)
for x, y in ((630, 165), (630, 440)):
    body += f'<g transform="rotate(45 {x} {y})">' + R(x - 45, y - 8, 90, 16, '#dff1fb', 3, 3.5) + L(x - 36, y - 2, x + 22, y - 2, W, 3) + '</g>'
body += L(130, 165, 630, 165, ORG, 4, '9 8') + L(630, 165, 630, 440, ORG, 4, '9 8') + L(630, 440, 700, 440, ORG, 4, '9 8')
body += AR(690, 440, 724, 440, ORG, 4)
body += T(100, 250, 'lamp', 's') + T(555, 215, 'mirror 1', 's') + T(540, 505, 'mirror 2', 's') + T(700, 515, 'look from here', 's')
put(U, 'setup.ch1.2', body + TT('A paper-and-mirror periscope'))

U = 'sci.light.light-carries-messages.L4'
def torch(x, y, flip=1):
    return f'<g transform="translate({x} {y}) scale({flip} 1)">' + R(-70, -22, 100, 44, '#d94f3a', 8, 4) + P([(30, -34), (66, -50), (66, 50), (30, 34)], '#8d92aa', 4) + R(-50, -9, 36, 18, '#2b2f45', 5, 3) + '</g>'
def beam(x, y, d):
    return P([(x + d * 4, y - 30), (x + d * 280, y - 70), (x + d * 280, y + 70), (x + d * 4, y + 30)], 'rgba(246,199,68,.55)', 3)
body = beam(200, 190, 1) + torch(130, 190, 1) + T(130, 270, 'sender', 's') + T(540, 92, 'a word, then a check flash', 's')
body += beam(600, 420, -1) + torch(670, 420, -1) + T(670, 500, 'receiver', 's') + T(420, 322, 'one flash back', 's')
put(U, 'setup.ch1.2', body + TT('A check at the end, one flash back'))

U = 'sci.light.light-in-space.L4'
body = R(0, 330, 800, 270, '#e9c9a0', 0, 4) + L(0, 330, 800, 330, INK, 4)
body += R(40, 250, 115, 90, '#dff1fb', 6, 4) + L(56, 322, 90, 266, W, 4) + T(98, 380, 'mirror', 's')
body += E(240, 300, 22, 30, STEEL, 4, -18) + PA('M240,325 L262,372', 'none', 8).replace(f'stroke="{INK}"', 'stroke="#c9ced9"') + PA('M240,325 L262,372', 'none', 3) + T(250, 420, 'steel spoon', 's')
body += P([(320, 345), (400, 345), (432, 298), (352, 298)], W, 4) + T(380, 380, 'white paper', 's')
body += P([(480, 345), (560, 345), (590, 298), (510, 298)], '#2b2f45', 4) + PA('M500,330 L545,320', 'none', 2).replace(INK, '#8d92aa') + T(530, 420, 'black cloth', 's')
body += R(620, 322, 60, 12, '#8d92aa', 3, 4) + L(650, 322, 650, 230, INK, 5) + PA('M650,230 L700,215', 'none', 5) + P([(690, 200), (725, 210), (715, 240), (680, 232)], YEL, 4) + T(632, 372, 'lamp', 's')
body += R(730, 280, 40, 58, '#2b2f45', 8, 4) + C(750, 296, 6, '#6e748c', 3) + T(740, 400, 'phone', 's', 'middle') if False else R(715, 270, 70, 55, '#2b2f45', 8, 4) + C(750, 285, 7, '#6e748c', 3)
body += T(750, 355, 'phone', 's')
put(U, 'setup.a1.0', body + TT('Things for the table'))

U = 'sci.light.shadows.L4'
def ledge(x0, shadow, sunx, suny, name):
    s_ = R(x0, 110, 340, 420, '#e8d9c0', 4, 4) + R(x0 + 70, 280, 200, 220, '#aad3ee', 4, 4) + L(x0 + 170, 280, x0 + 170, 500, INK, 4) + L(x0 + 70, 390, x0 + 270, 390, INK, 4)
    s_ = f'<defs><clipPath id="sl{x0}"><rect x="{x0}" y="110" width="340" height="420"/></clipPath></defs><g clip-path="url(#sl{x0})">' + s_ + shadow + '</g>'
    s_ += R(x0 + 40, 222, 260, 32, '#c9c4bb', 4, 4) + R(x0 + 40, 254, 260, 10, '#9a948a', 0, 3) if False else R(x0 + 40, 222, 260, 32, '#c9c4bb', 4, 4)
    return s_ + C(sunx, suny, 24, YEL, 3.5) + T(x0 + 170, 565, name, 's')
sh1 = P([(80, 254), (300, 254), (300, 272), (80, 272)], 'rgba(43,47,69,.6)', 0)
sh2 = P([(460, 254), (680, 254), (730, 345), (510, 345)], 'rgba(43,47,69,.6)', 0)
body = ledge(40, sh1, 210, 70, 'noon: sun high') + ledge(420, sh2, 520, 100, 'evening: sun low')
put(U, 'spot.5', body)

U = 'sci.magnets.magnets-and-materials.L4'
body = R(0, 0, 800, 600, '#ecefe0', 0, 0)
body += R(120, 180, 160, 300, '#8a5a30', 4, 4) + R(150, 180, 130, 300, '#a0693a', 0, 0) + L(150, 180, 150, 480, INK, 4)
body += R(280, 280, 56, 80, '#3a3f58', 8, 4) + R(336, 295, 14, 50, '#e8593b', 3, 3.5) + R(350, 295, 14, 50, STEEL, 3, 3.5)
body += R(396, 180, 200, 300, '#d9b073', 4, 4) + R(394, 285, 10, 70, '#c9ced9', 2, 3.5)
body += T(215, 150, 'frame of the cupboard', 's') + T(500, 150, 'door edge', 's') + T(330, 440, 'small catch', 's') + T(500, 520, 'steel plate on the door edge', 's')
body += AR(330, 410, 316, 366, INK, 3) + AR(430, 495, 402, 360, INK, 3)
put(U, 'spot.1', body + TT('A cupboard door held shut'))

U = 'sci.making-things.biomimicry.L5'
body = R(0, 482, 800, 118, '#e9c9a0', 0, 4) + L(0, 482, 800, 482, INK, 4)
body += PA('M130,420 L130,380 Q135,350 180,345 L250,300 Q290,285 360,300 L420,345 Q470,350 470,390 L470,420Z', RED, 4) if False else ''
body += PA('M140,430 L140,385 Q145,355 190,350 L250,305 Q290,292 360,305 L420,350 Q465,355 470,395 L470,430Z', RED, 4)
body += P([(262, 318), (300, 305), (335, 312), (352, 348), (262, 348)], SKY, 3.5)
body += C(215, 440, 42, '#2b2f45') + C(215, 440, 18, STEEL) + C(395, 440, 42, '#2b2f45') + C(395, 440, 18, STEEL)
body += R(520, 360, 36, 110, '#f6e38a', 3, 3.5) if False else ''
# ruler held upright against the front wheel
body += R(540, 292, 40, 178, '#f6e38a', 3, 3.5) if False else ''
body += R(520, 380, 150, 0, 'none', 0, 0) if False else ''
body += R(20, 380, 0, 0, 'none', 0, 0) if False else ''
body += R(80, 396, 34, 74, 'none', 0, 0) if False else ''
body += ruler(60, 360, 110, 34, 10, True).replace('', '') if False else ''
body += R(545, 362, 36, 120, '#f6e38a', 3, 3.5) + ''.join(L(545, 468 - i * 11, 545 + (22 if i % 5 == 0 else 13), 468 - i * 11, INK, 2.5) for i in range(10))
body += L(215, 398, 545, 398, RED, 3.5, '8 6') + L(215, 482, 545, 482, RED, 3.5, '8 6') if False else ''
body += L(395, 398, 545, 398, RED, 3.5, '8 6') + L(395, 482, 545, 482, RED, 3.5, '8 6')
body += T(480, 360, '', 's') + T(640, 410, 'height of', 's', 'start') + T(640, 436, 'the wheel', 's', 'start')
put(U, 'setup.a2.0', body + TT('Measure the wheel across'))

if True:
    pass

# ============ set-ups: making things, materials ============
U = 'sci.making-things.design-and-build.L5'
body = R(0, 470, 800, 130, '#e9c9a0', 0, 4) + L(0, 470, 800, 470, INK, 4)
for x0, cols in ((90, (BLUE, RED, GREEN)), (540, (ORG, PURPLE, YEL))):
    for i, c in enumerate(cols): body += R(x0, 470 - 50 * (i + 1), 170, 50, c, 3, 4) + L(x0 + 14, 470 - 50 * i - 25, x0 + 156, 470 - 50 * i - 25, W, 2.5)
body += R(262, 290, 276, 56, '#fffdf5', 28, 4) + E(262, 318, 14, 28, '#e3d9c0', 4) + L(290, 300, 510, 300, '#d9d2bd', 3)
body += katori(400, 235, 90, 50) + T(400, 400, 'rolled paper tube', 's') + T(400, 205, 'katori', 's') + T(400, 530, 'the tube rests on both stacks', 's')
put(U, 'setup.a2.1', body + TT('A tube bridge with a katori'))

U = 'sci.making-things.paper.L4'
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0)
for i, nm in enumerate(('paper 1', 'paper 2', 'paper 3', 'paper 4')):
    x = 60 + i * 180
    body += R(x, 150, 140, 280, '#fffdf5' if i != 1 else '#f4ead0', 4, 4) + T(x + 70, 475, nm, 's')
    body += C(x + 70, 360, 8, '#2b2f45', 2) + f'<path d="M{x + 70},{300} C{x + 58},{322} {x + 56},{340} {x + 70},{346} C{x + 84},{340} {x + 82},{322} {x + 70},{300}Z" fill="{BLUE}" {S(3)}/>'
body += T(400, 100, 'one drop of water, one felt-pen dot, touching', 's')
put(U, 'setup.a2.0', body + TT('Four papers, the same test'))

U = 'sci.materials.separating-mixtures.L4'
body = R(0, 0, 800, 600, '#cfd6dc', 0, 0)
body += R(160, 90, 560, 450, '#eaf6fb', 10, 5) + R(180, 110, 520, 410, '#f5fbfd', 4, 3) + L(180, 330, 700, 330, INK, 6)
body += L(180, 160, 700, 160, INK, 3) if False else ''
body += P([(160, 90), (60, 130), (60, 520), (160, 540)], '#fafafa', 5) + R(76, 290, 18, 80, STEEL, 6, 3.5)
body += P([(250, 318), (460, 318), (480, 296), (270, 296)], '#c9ced9', 4) + R(250, 318, 210, 12, '#8d92aa', 0, 4)
body += f'<path d="M530,300 L610,300 L600,262 L540,262Z" fill="none"/>'
body += PA('M525,230 L615,230 L600,326 L540,326Z', '#e8f4fb', 4) if False else ''
body += P([(525, 210), (620, 210), (606, 322), (539, 322)], '#d6dbe6', 4) + P([(530, 258), (615, 258), (608, 318), (537, 318)], '#a9d4f0', 0) + E(572, 210, 47, 8, '#eceff6', 3.5)
for x, y, r in ((560, 285, 11), (588, 292, 11), (574, 268, 10)): body += R(x - r, y - r, 2 * r, 2 * r, 'rgba(255,255,255,.85)', 3, 2.5)
body += T(360, 270, 'steel plate', 's') + T(560, 175, 'steel tumbler of ice water', 's') + T(380, 380, 'shelf in the fridge', 's', 'middle')
put(U, 'setup.a5.0', body + TT('Plate and ice water, side by side'))

U = 'sci.microorganisms.microbes-everywhere.L5'
body = R(0, 0, 800, 600, '#ecefe0', 0, 0)
for k, dx in enumerate((0, 22)): body += R(70 + dx, 190 - dx, 200, 270, W if k else '#f8f3e2', 3, 4)
body += L(170, 130, 170, 440, RED, 3, '10 8') + T(170, 520, 'two sheets, folded in half', 's') + AR(300, 320, 420, 320, INK, 6)
body += R(470, 190, 120, 270, W, 3, 4) + R(590, 190, 120, 270, '#f8f3e2', 3, 4) + L(590, 190, 590, 460, INK, 5)
body += R(580, 230, 20, 6, STEEL, 2, 3) + R(580, 410, 20, 6, STEEL, 2, 3) + T(640, 520, 'stapled along the fold', 's')
put(U, 'setup.p1.0', body + TT('Make a small book'))

U = 'sci.mind.sense-of-self.L4'
body = R(0, 0, 800, 600, '#ecefe0', 0, 0) + L(400, 90, 400, 540, INK, 10)
n = 0
for r_, cnt in enumerate((1, 2, 3, 4, 5)):
    for k in range(cnt): body += C(200 + (k - (cnt - 1) / 2) * 52, 130 + r_ * 70, 20, YEL, 4)
for r_, cnt in enumerate((3, 3, 3)):
    for k in range(cnt):
        x, y = 600 + (k - 1) * 60, 200 + r_ * 80
        body += L(x - 18, y - 18, x + 18, y + 18, RED, 9) + L(x + 18, y - 18, x - 18, y + 18, RED, 9)
body += T(200, 520, 'circles', 's') + T(600, 520, 'crosses', 's')
put(U, 'setup.g1.1', body + TT('Two groups, one line between'))

U = 'sci.nothing-and-forever.infinity.L5'
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0)
for i, n_ in enumerate((1, 2, 3, 4, 5, 6)):
    cx, cy = 140 + (i % 3) * 260, 190 + (i // 3) * 250
    for a_ in range(n_):
        for b_ in range(n_): body += C(cx - (n_ - 1) * 7 + a_ * 14, cy - 10 - b_ * 14, 5.5, '#f6f0dc', 2)
    body += bowl(cx, cy + 10, 120, 44, '#e8593b') + T(cx, cy + 95, str(n_ * n_), 't')
put(U, 'setup.p1.1', body + TT('Six bowls of grains'))

# ============ health, places ============
U = 'sci.health.diseases-and-medicines.L5'
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0) + R(190, 70, 420, 470, PAPER, 6, 4) + T(240, 160, 'Rx', 't', 'start').replace('class="t"', 'class="t" style="font-size:64px"')
body += L(210, 190, 590, 190, INK, 3)
for i, y in enumerate((260, 340, 420)):
    d = f'M225,{y}'
    for k in range(10): d += f' q{9 + i},{-24 + (k % 2) * 40} {18 + (k % 3) * 4},{(-1) ** k * 4}'
    body += PA(d, 'none', 4)
put(U, 'spot.1', body)

U = 'sci.health.feelings-and-wellbeing.L5'
body = R(0, 470, 800, 130, '#b9b4a6', 0, 4) + L(0, 470, 800, 470, INK, 4) + R(60, 90, 680, 380, '#f0ece0', 6, 4) + R(60, 90, 680, 50, '#4aa3df', 0, 4)
body += R(370, 100, 30, 30, W, 4, 3) + R(380, 103, 10, 24, RED, 0, 0) + R(373, 110, 24, 10, RED, 0, 0)
body += R(250, 230, 300, 240, '#aad3ee', 4, 4) + L(400, 230, 400, 470, INK, 4) + R(240, 215, 320, 16, '#9a948a', 3, 4)
for i in range(3): body += R(240 - 0, 470 - 20 * (i + 1) if False else 470, 0, 0, 'none', 0, 0)
# steps on the left, ramp on the right
for i in range(3): body += R(60, 430 - 0 + 0, 0, 0, 'none', 0, 0)
body += R(130, 450, 110, 20, '#cfc9ba', 0, 4) + R(150, 430, 90, 20, '#cfc9ba', 0, 4) + R(170, 410, 70, 20, '#cfc9ba', 0, 4)
body += P([(560, 410), (560, 470), (740, 470)], '#cfc9ba', 4) + L(560, 360, 560, 410, INK, 5) + L(560, 360, 640, 390, INK, 5) if False else ''
body += P([(560, 410), (560, 470), (740, 470)], '#cfc9ba', 4)
body += L(560, 365, 560, 410, INK, 5) + L(560, 365, 730, 430, INK, 5) + L(730, 430, 730, 470, INK, 5) + L(645, 398, 645, 440, INK, 4)
body += T(185, 520, 'steps', 's') + T(640, 520, 'ramp with a handrail', 's')
put(U, 'spot.0', body + TT('A hospital entrance'))

U = 'sci.habitats.where-life-lives.L5'
body = R(0, 0, 800, 600, '#3a3f58', 0, 0) + R(60, 80, 680, 440, SKY, 24, 6)
hills = f'<defs><clipPath id="hw"><rect x="62" y="82" width="676" height="436" rx="22"/></clipPath></defs><g clip-path="url(#hw)">'
hills += PA('M60,380 L120,380 L120,330 L220,330 L220,290 L300,290 L300,250 L380,250 L380,290 L470,290 L470,330 L560,330 L560,300 L640,300 L640,350 L740,350 L740,520 L60,520Z', '#6a5a52', 4)
hills += ''.join(L(x1, y1, x2, y1, '#8a7a70', 4) for x1, x2, y1 in ((120, 220, 345), (220, 300, 305), (300, 380, 265), (380, 470, 305), (470, 560, 345), (560, 640, 315)))
hills += PA('M60,430 Q200,400 360,430 T740,430 L740,520 L60,520Z', '#8aa64a', 4)
body += hills + '</g>' + R(60, 80, 680, 440, 'none', 24, 8) + L(400, 80, 400, 520, INK, 8)
put(U, 'spot.5', body + TT('Flat-topped hills like a staircase') + CAP('seen from a train window'))

# ============ measuring, tables ============
U = 'sci.how-we-know.measuring-things.L4'
def packet(x, y, w, h, n, f):
    s_ = R(x, y, w, h, f, 6, 4) + R(x + 8, y + h * .3, w - 16, h * .5, '#fffdf5', 4, 3)
    cols = 4
    for i in range(n): s_ += C(x + 20 + (i % cols) * ((w - 40) / 3), y + h * .38 + (i // cols) * 20, 7, '#d9a23a', 2)
    return s_
pk = {'big': (150, 190, 3, BLUE), 'mid': (120, 150, 8, ORG), 'small': (95, 115, 5, GREEN)}
body = T(110, 110, 'biggest to smallest', 's', 'start')
x = 110
for k in ('big', 'mid', 'small'):
    w, h, n, f = pk[k]; body += packet(x, 330 - h, w, h, n, f); x += w + 70
body += L(60, 345, 740, 345, INK, 3) + T(110, 395, 'most to least inside', 's', 'start')
x = 110
for k in ('mid', 'small', 'big'):
    w, h, n, f = pk[k]; body += packet(x, 565 - h, w, h, n, f); x += w + 70
put(U, 'setup.a6.2', body)

U = 'sci.how-we-know.safe-practical-work.L4'
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0) + C(150, 140, 50, '#d9a23a', 4) + C(150, 140, 36, 'none', 3) + C(330, 140, 82, '#c9a8d9', 4) if False else R(0, 0, 800, 600, '#e9c9a0', 0, 0)
body += C(180, 130, 38, '#d9a23a', 4) + C(180, 130, 27, 'none', 2.5) + C(380, 130, 62, '#d9a23a', 4) + C(380, 130, 46, 'none', 2.5) + T(180, 215, 'small coin', 's') + T(380, 215, 'large coin', 's')
body += R(540, 70, 220, 130, PAPER, 8, 4) + T(650, 140, 'results table', 's') if False else ''
body += table(120, 270, 560, 260, 4, 3) + R(120, 270, 560, 65, '#f6e38a', 0, 4) if False else ''
body += R(120, 270, 560, 260, PAPER, 6, 4) + R(120, 270, 560, 65, '#f6e38a', 0, 4)
for i in range(1, 4): body += L(120, 270 + i * 65, 680, 270 + i * 65, INK, 2.5)
body += L(270, 270, 270, 530, INK, 2.5) + L(475, 270, 475, 530, INK, 2.5)
body += T(195, 313, 'Run', 's') + T(372, 313, 'small coin', 's') + T(578, 313, 'large coin', 's')
for i in range(3): body += T(195, 378 + i * 65, str(i + 1), 's')
put(U, 'setup.a3.2', body)

U = 'sci.how-we-know.safe-practical-work.L4'
def lined(x, y, w, h, rim, nm):
    s_ = R(x, y, w, h, rim, 8, 4) + R(x + 14, y + 14, w - 28, h - 28, '#c9ced9', 4, 3)
    s_ += P([(x + 6, y + h * .35), (x + 14, y + 10), (x + w - 14, y + 10), (x + w - 6, y + h * .35), (x + w - 10, y + h - 12), (x + 10, y + h - 12)], 'rgba(127,183,230,.55)', 3)
    return s_ + T(x + w / 2, y + h + 50, nm, 's')
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0) + lined(60, 240, 330, 130, '#d9d2bd', 'baking dish') + lined(450, 250, 290, 110, '#d9a56a', 'box lid')
body += R(60, 240, 0, 0, 'none', 0, 0)
put(U, 'setup.ch1.2', body + TT('Two more designs, lined with a plastic bag'))

U = 'sci.how-we-know.science-and-right-wrong.L4'
body = ''
for i, y in enumerate((130, 240, 350)):
    body += R(60, y - 38, 200, 76, '#fff3b0', 10, 4) + T(160, y + 8, f'fact {i + 1}', 's') + AR(262, y, 420, 240, INK, 4)
body += R(420, 195, 160, 90, '#aad3ee', 12, 4) + T(500, 248, 'choice', 't') + AR(582, 240, 640, 240, INK, 4) if False else R(425, 195, 150, 90, '#aad3ee', 12, 4) + T(500, 248, 'choice', 't') + AR(577, 240, 640, 240, INK, 4)
body += R(640, 160, 130, 160, PAPER, 8, 4) + R(640, 160, 130, 36, RED, 8, 4) + T(705, 262, 'look', 's') + T(705, 288, 'again', 's')
body += L(660, 205, 750, 205, INK, 2) if False else ''
body += T(400, 470, 'a second date is set to look at the choice again', 's')
put(U, 'setup.ch1.2', body + TT('From facts to a choice, and a second look'))

U = 'sci.life-chemistry.enzymes.L4'
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0) + R(90, 80, 620, 440, PAPER, 8, 4) + T(400, 140, 'How does it taste?', 't')
body += R(120, 190, 560, 70, '#f6e38a', 0, 4) + R(120, 190, 560, 250, 'none', 4, 4) + L(120, 330, 680, 330, INK, 2.5) if False else R(120, 190, 560, 250, 'none', 4, 4) + R(120, 190, 560, 70, '#f6e38a', 0, 4)
body += L(120, 260, 680, 260, INK, 2.5) + L(120, 350, 680, 350, INK, 2.5) + L(270, 190, 270, 440, INK, 2.5) + L(405, 190, 405, 440, INK, 2.5) + L(545, 190, 545, 440, INK, 2.5)
body += T(195, 232, 'taste', 's') + T(337, 232, 'at start', 's') + T(475, 232, 'after 1 min', 's') + T(613, 232, 'after 2 min', 's') + T(195, 312, 'first test', 's')
put(U, 'setup.a1.2', body)

# ============ sky and sound ============
U = 'sci.sky.the-sun.L4'
body = '<defs><radialGradient id="cg"><stop offset="25%" stop-color="#fffbe8" stop-opacity=".95"/><stop offset="60%" stop-color="#d9dcf2" stop-opacity=".45"/><stop offset="100%" stop-color="#1b2150" stop-opacity="0"/></radialGradient></defs>' + R(0, 0, 800, 600, '#141a40', 0, 0).replace(f'stroke="{INK}"', 'stroke="none"')
body += C(400, 300, 270, 'url(#cg)', 0).replace(f'stroke="{INK}"', 'stroke="none"')
for k in range(12):
    a = k * math.pi / 6 + .2; ln_ = 190 + 30 * ((k * 5) % 3); w_ = .08
    body += f'<polygon points="{400 + math.cos(a) * 120:.0f},{300 + math.sin(a) * 120:.0f} {400 + math.cos(a - w_) * ln_:.0f},{300 + math.sin(a - w_) * ln_:.0f} {400 + math.cos(a + w_) * ln_:.0f},{300 + math.sin(a + w_) * ln_:.0f}" fill="#f4f1ff" fill-opacity=".35"/>'
body += C(400, 300, 126, 'none', 0).replace('stroke-width="0"', 'stroke-width="10"').replace(f'stroke="{INK}"', 'stroke="#ff7aa8"') + C(400, 300, 118, '#05060f', 0).replace(f'stroke="{INK}"', 'stroke="none"')
for a in (-.9, 2.3): body += f'<path d="M{400 + math.cos(a) * 128:.0f},{300 + math.sin(a) * 128:.0f} q{math.cos(a) * 24 - 8:.0f},{math.sin(a) * 24 - 14:.0f} {10},{6}" fill="none" stroke="#ff7aa8" stroke-width="8" stroke-linecap="round"/>'
body += '<text x="400" y="585" text-anchor="middle" style="font:600 21px sans-serif;fill:#e8eaff">total eclipse: black Moon, pink rim, pearly glow</text>'
put(U, 'spot.0', body)

U = 'sci.sound.adding-waves.L5'
body = R(60, 70, 680, 460, W, 6, 4) + ''.join(L(60 + i * 34, 70, 60 + i * 34, 530, '#bfe3f5', 2) for i in range(1, 20)) + ''.join(L(60, 70 + i * 34.5, 740, 70 + i * 34.5, '#bfe3f5', 2) for i in range(1, 13))
body += L(60, 300, 740, 300, INK, 3) + R(60, 70, 680, 460, 'none', 6, 4)
d = 'M60,300'
for i in range(0, 681, 4): d += f' L{60 + i},{300 - 110 * math.sin(i / 680 * 3 * 2 * math.pi):.1f}'
body += PA(d, 'none', 6).replace(f'stroke="{INK}"', f'stroke="{RED}"')
put(U, 'setup.a2.0', body + TT('A wave drawn in red on graph paper'))

U = 'sci.sound.sources-of-sound.L3'
def coin(x, y, r=34): return C(x, y, r, '#d9a23a', 4) + C(x, y, r - 9, 'none', 2.5)
body = R(0, 400, 800, 200, '#e9c9a0', 0, 4) + L(0, 400, 800, 400, INK, 4)
body += coin(90, 366) + AR(135, 366, 200, 366, INK, 5)
for x in (235, 305, 375): body += coin(x, 366)
body += coin(660, 366) + ''.join(L(545, 348 + i * 18, 605, 348 + i * 18, INK, 3.5) for i in range(3))
body += T(90, 450, 'tap', 's') + T(305, 450, 'middle coins stay still', 's') + T(660, 450, 'last coin shoots off', 's')
put(U, 'setup.a2.1', body + TT('A line of coins'))

U = 'sci.states.evaporation-and-condensation.L4'
body = R(0, 0, 800, 600, '#b9b4a6', 0, 0) + R(40, 50, 500, 500, '#fff6e0', 6, 6)
body += R(80, 120, 420, 340, '#8d92aa', 10, 5) + R(100, 140, 300, 300, '#cfd6dc', 4, 4) + ''.join(L(100, 160 + i * 22, 400, 160 + i * 22, '#9aa0b4', 3) for i in range(13))
body += C(250, 290, 60, '#fffdf5', 4) + ''.join(f'<ellipse cx="250" cy="290" rx="22" ry="50" fill="#8d92aa" {S(3)} transform="rotate({a_} 250 290)"/>' for a_ in (0, 120, 240)) + C(250, 290, 10, INK, 2)
body += R(80, 440, 420, 20, WATER, 6, 4) + L(100, 128, 400, 128, '#5ba3de', 6)
for x in range(120, 390, 40): body += f'<path d="M{x},138 C{x - 8},158 {x + 8},170 {x},184" fill="none" stroke="#5ba3de" stroke-width="5" stroke-linecap="round" stroke-dasharray="12 10"/>'
body += T(560, 140, 'water drips over', 's', 'start') + T(560, 220, 'the wet pad', 's', 'start') + T(560, 295, 'fan inside', 's', 'start') + T(560, 452, 'water tray', 's', 'start')
put(U, 'spot.8', body)

U = 'sci.states.floating-and-sinking.L4'
body = R(0, 0, 800, 600, SKY, 0, 0) + R(0, 330, 800, 270, '#8a8d99', 0, 4)
body += R(0, 250, 800, 80, '#b9b4a6', 0, 4) + L(0, 250, 800, 250, INK, 4)
body += R(50, 320, 700, 230, '#7fb7e6', 0, 0) + L(50, 320, 750, 320, INK, 4)
for x in range(100, 700, 90): body += L(x, 440, x + 30, 440, W, 3)
body += P([(180, 292), (330, 292), (318, 336), (192, 336)], BLUE, 4) + R(176, 286, 158, 10, '#3a8bc4', 3, 3.5)
body += R(470, 298, 140, 22, STEEL, 6, 4) + R(458, 308, 14, 8, STEEL, 3, 3.5) + R(608, 308, 14, 8, STEEL, 3, 3.5) + PA('M480,320 L600,320 L592,340 L488,340Z', STEEL, 4)
body += T(255, 255, 'plastic bucket', 's').replace('y="255"', 'y="215"') + T(540, 215, 'steel pot', 's')
put(U, 'spot.7', body + TT('Floating at the edge of a street') + CAP('both float in the shallow water'))

U = 'sci.states.liquids-up-close.L5'
body = R(0, 470, 800, 130, '#e9c9a0', 0, 4) + L(0, 470, 800, 470, INK, 4)
for i, nm in enumerate('ABC'):
    x = 160 + i * 240
    d = f'M{x - 70},230 L{x + 70},230 L{x + 70},460 Q{x + 70},470 {x + 60},470 L{x - 60},470 Q{x - 70},470 {x - 70},460Z'
    body += f'<path d="{d}" fill="#eaf6fb"/>' + clipped(d, R(x - 80, 310, 160, 170, '#aad3ee', 0, 0) + ''.join(C(x - 30 + (k * 23) % 60, 345 + (k * 37) % 90, 5, '#7fd9a0', 2) for k in range(5))) + f'<path d="{d}" fill="none" {S(4)}/>' + R(x - 76, 218, 152, 14, '#cfd6dc', 4, 3.5)
    body += R(x - 28, 372, 56, 40, CREAM, 3, 2.5) + T(x, 402, nm, 't')
put(U, 'setup.p1.0', body + TT('Three jars: water and a little dish-washing liquid') if False else body + TT('Three jars of water with a little soap liquid'))

import random
def grains(cx, cy, w, h, n, kinds, seed=1):
    rn = random.Random(seed); g = ''
    for _ in range(n):
        x, y = cx + (rn.random() - .5) * w, cy + (rn.random() - .5) * h
        k = rn.choice(kinds)
        g += E(x, y, k[0], k[1], k[2], 1.8, rn.random() * 180)
    return g
RICE, DAL, CHANA = (7, 3, '#fffdf5'), (5, 4.5, '#f3c637'), (7, 6.5, '#b9854a')
def pile(cx, cy, k, seed):
    return PA(f'M{cx - 70},{cy} Q{cx},{cy - 90} {cx + 70},{cy}Z', k[2], 4) + grains(cx, cy - 22, 90, 36, 22, [k], seed)

U = 'sci.order-chaos.entropy.L4'
body = R(0, 430, 800, 170, '#e9c9a0', 0, 4) + L(0, 430, 800, 430, INK, 4)
body += pile(110, 420, RICE, 1) + pile(110, 420, RICE, 1) if False else ''
for cx, k, nm, sd in ((90, RICE, 'rice', 1), (250, DAL, 'toor dal', 2), (410, CHANA, 'chana', 3)):
    body += PA(f'M{cx - 75},420 Q{cx},290 {cx + 75},420Z', '#ffffff' if k is RICE else '#f6e8a8' if k is DAL else '#d9b27a', 4) + grains(cx, 392, 90, 40, 32, [k], sd) + T(cx, 470, nm, 's')
body += AR(500, 380, 560, 380, INK, 5)
body += bowl(670, 310, 190, 90, '#e8593b') + grains(670, 322, 150, 20, 60, [RICE, DAL, CHANA], 7)
body += PA('M585,250 q-12,20 0,40', 'none', 4) + PA('M770,250 q12,20 0,40', 'none', 4) + T(670, 490, 'poured in and shaken', 's')
put(U, 'setup.ch1.0', body + TT('Three piles into one bowl'))

U = 'sci.planet-earth.rocks.L4'
body = R(0, 450, 800, 150, '#e9c9a0', 0, 4) + L(0, 450, 800, 450, INK, 4)
body += bowl(200, 300, 280, 110, '#f2f2f2') + PA('M65,300 L335,300', 'none', 4)
rn = random.Random(4)
body += grains(200, 330, 230, 40, 26, [(9, 7, '#8d92aa'), (8, 6, '#b08a6a'), (6, 5, '#d9d2bd'), (11, 8, '#6e748c')], 3) + grains(200, 345, 200, 20, 50, [(3, 2.5, '#e3d3a0'), (3, 2.5, '#6a5040')], 8)
body += T(200, 480, 'pebbles, sand and mud', 's')
# colander
body += f'<path d="M430,330 L610,330 C610,420 560,450 520,450 C480,450 430,420 430,330Z" fill="#d6dbe6" {S(4)}/>' + ''.join(C(450 + c_ * 26 + (r_ % 2) * 13, 350 + r_ * 24, 4, INK, 0) for r_ in range(4) for c_ in range(6 - (r_ > 1) * 1 - 0) if 450 + c_ * 26 + (r_ % 2) * 13 < 600 - r_ * 8) + E(520, 330, 90, 10, '#eceff6', 4)
body += R(600, 322, 40, 10, STEEL, 4, 3.5) + R(410, 322, 30, 10, STEEL, 4, 3.5) + T(520, 480, 'colander', 's')
# tea strainer
body += f'<path d="M650,350 L720,350 C720,395 690,410 685,410 C680,410 650,395 650,350Z" fill="#eceff6" {S(4)}/>' + ''.join(L(660 + i * 12, 358, 662 + i * 11, 398, '#9aa0b4', 2) for i in range(5)) + E(685, 350, 35, 6, '#d6dbe6', 3.5) + R(716, 344, 50, 8, STEEL, 4, 3.5) + T(700, 480, 'tea strainer', 's')
put(U, 'setup.ch1.0', body + TT('A bowl to sort, two sieves to try'))

U = 'sci.plants.plant-senses.L4'
body = ''
for i in range(5):
    x0 = 30 + i * 150
    bend = i * 24
    body += R(x0, 170, 130, 250, PAPER, 6, 3.5) + R(x0 + 14, 360, 102, 44, BROWN, 6, 3.5)
    body += PA(f'M{x0 + 22},{356} L{x0 + 70},{356} Q{x0 + 100 + bend * .2},{356} {x0 + 100 + bend * .1},{356 - bend * 1.2}', 'none', 8).replace(f'stroke="{INK}"', f'stroke="{GREEN}"') + C(x0 + 100 + bend * .1, 356 - bend * 1.2, 7, '#3f8a3a', 2.5)
    body += T(x0 + 65, 455, f'trace {i + 1}', 's')
put(U, 'setup.p1.2', body + TT('The stem tip, five traces side by side') + CAP('the plant lies on its side; the tip curves up'))

U = 'sci.plants.plant-senses.L5'
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0) + R(90, 330, 120, 70, '#8a5a30', 0, 4) if False else R(0, 0, 800, 600, '#e9c9a0', 0, 0)
body += E(230, 330, 150, 150, '#e6c98f', 4, 0).replace('rx="150" ry="150"', 'rx="150" ry="130"') + ''.join(E(180 + (k * 53) % 110, 290 + (k * 37) % 90, 8, 5, '#c9a063', 0, k * 30) for k in range(12))
for x, y in ((230, 320), (280, 350), (190, 360)): body += f'<path d="M{x},{y - 20} C{x - 9},{y} {x + 9},{y + 6} {x},{y + 14} C{x - 10},{y + 4} {x + 10},{y - 8} {x},{y - 20}Z" fill="{BLUE}" {S(3)}/>' if False else f'<path d="M{x},{y - 16} C{x - 10},{y} {x + 10},{y} {x},{y + 8} C{x - 10},{y + 2} {x + 10},{y - 6} {x},{y - 16}Z" fill="{BLUE}" {S(3)}/>'
body += AR(400, 330, 500, 330, INK, 6)
body += R(520, 220, 240, 230, 'rgba(210,235,250,.7)', 14, 4) + R(520, 220, 240, 36, '#8d92aa', 8, 4) + L(560, 238, 720, 238, W, 4)
body += E(640, 350, 90, 80, '#e6c98f', 4, 0) + T(230, 500, 'chapati with drops of water', 's') + T(640, 500, 'into a clear zip bag', 's')
put(U, 'setup.a2.0', body + TT('Slide the chapati into the bag'))

U = 'sci.plants.plant-senses.L5'
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0) + R(60, 40, 680, 330, SKY, 10, 5) + L(400, 40, 400, 370, INK, 6) + L(60, 205, 740, 205, INK, 6) + R(40, 360, 720, 30, WOOD2, 6, 4)
def seedl(x, y):
    sd = ''
    for dx in (-14, 0, 14):
        sd += PA(f'M{x + dx},{y} L{x + dx},{y - 38}', 'none', 5).replace(f'stroke="{INK}"', f'stroke="{GREEN}"')
        sd += E(x + dx - 7, y - 44, 9, 5, '#8fd07a', 3, -30) + E(x + dx + 7, y - 44, 9, 5, '#8fd07a', 3, 30)
    return sd
for cx, nm in ((250, 'M'), (550, 'Q')):
    body += seedl(cx, 355) if False else ''
    body += P([(cx - 50, 300), (cx + 50, 300), (cx + 40, 360), (cx - 40, 360)], W, 4) + E(cx, 300, 50, 9, '#8a5a30', 4) + seedl(cx, 298)
    body += R(cx - 17, 322, 34, 30, CREAM, 3, 2.5) + T(cx, 346, nm, 't')
body += T(400, 440, 'two cups of young moong seedlings by the window', 's') + T(250, 410, 'cup M', 's') + T(550, 410, 'cup Q', 's')
put(U, 'setup.p1.0', body)

U = 'sci.seeds-and-life-cycles.pollination.L4'
body = R(0, 430, 800, 170, '#e9c9a0', 0, 4) + L(0, 430, 800, 430, INK, 4) + P([(150, 500), (650, 500), (700, 440), (200, 440)], W, 4)
body += f'<g transform="rotate(-12 400 250)">' + R(300, 160, 200, 140, '#c98f55', 8, 4) + L(300, 200, 500, 200, INK, 3) + R(380, 160, 40, 26, '#e2b27a', 0, 3) + '</g>'
for k, (x, y) in enumerate(((310, 470), (365, 480), (420, 462), (480, 482), (530, 468), (450, 478), (390, 465), (340, 487))): body += C(x, y, 5, '#f6c744', 2)
body += PA('M230,200 q-30,30 0,60', 'none', 5) + PA('M180,190 q-30,40 0,80', 'none', 4) + PA('M570,200 q30,30 0,60', 'none', 5) + PA('M620,190 q30,40 0,80', 'none', 4)
body += T(400, 560, 'shake the box over white paper, three times', 's') + T(400, 380, 'a few yellow dots fall', 's')
put(U, 'setup.ch1.2', body + TT('Shake, shake, shake'))

# ============ seeds, sky ============
U = 'sci.seeds-and-life-cycles.seed-dispersal.L3'
body = R(0, 500, 800, 100, '#8a6a40', 0, 4) + L(0, 500, 800, 500, INK, 4)
body += P([(170, 120), (230, 100), (250, 135), (190, 165)], '#fffdf5', 4) if False else ''
# strip with one end folded, falling gently (tilted, short arrows)
body += f'<g transform="rotate(-18 230 270)">' + R(205, 150, 50, 200, '#fffdf5', 2, 4) + P([(205, 150), (255, 150), (255, 190), (205, 170)], '#e6dcc0', 3.5) + '</g>'
body += PA('M150,200 q-18,12 0,26 q18,12 0,26', 'none', 4) + PA('M310,210 q18,12 0,26', 'none', 4) + AR(230, 390, 230, 440, INK, 4)
body += T(230, 540, 'folded strip', 's')
body += f'<path d="M570,260 L600,245 L632,262 L640,298 L612,325 L575,312 L555,285Z" fill="#fffdf5" {S(4)}/>' + PA('M575,265 L605,290 L600,312 M600,250 L612,300', 'none', 2.5) + AR(595, 345, 595, 465, INK, 5)
body += T(600, 540, 'scrunched ball', 's')
put(U, 'setup.a1.1', body + TT('Drop both from the same height'))

U = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
body = R(0, 470, 800, 130, '#e9c9a0', 0, 4) + L(0, 470, 800, 470, INK, 4)
clip = 'M-14,0 L-14,-60 A14,14 0 0 1 14,-60 L14,40 A22,22 0 0 1 -30,40 L-30,-40 A8,8 0 0 1 -14,-40 L-14,28'
body += f'<g transform="translate(200 360)"><path d="{clip}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><path d="{clip}" fill="none" stroke="{STEEL}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>' + T(200, 530, 'bare paperclip', 's')
body += f'<g transform="translate(580 395)"><path d="{clip}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><path d="{clip}" fill="none" stroke="{STEEL}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
body += R(-5, -135, 10, 80, '#fffdf5', 1, 3.5) + P([(-5, -135), (-110, -150), (-105, -118), (-5, -105)], '#fffdf5', 4) + P([(5, -135), (110, -120), (105, -88), (5, -105)], '#fffdf5', 4) + '</g>'
body += T(580, 530, 'model seed with paper wings', 's')
put(U, 'setup.ch1.0', body + TT('Two things to drop'))

U = 'sci.sky.life-beyond-earth.L4'
body = R(0, 0, 800, 600, '#e9c9a0', 0, 0) + R(110, 40, 580, 520, '#f2eee0', 6, 4)
body += T(400, 100, 'THE DAILY NEWS', 't') + L(130, 120, 670, 120, INK, 4)
body += R(140, 140, 520, 52, '#d7d2c4', 0, 3) + T(400, 177, 'Telescope looks at far-off worlds', 't').replace('class="t"', 'class="t" style="font-size:24px"')
hexes = []
for q in range(-2, 3):
    for r_ in range(-2, 3):
        if abs(q + r_) <= 2 and 1 <= max(abs(q), abs(r_), abs(q + r_)) <= 2: hexes.append((q, r_))
cx0, cy0, hr = 400, 365, 32
for q, r_ in hexes:
    x = cx0 + hr * 1.5 * q * 0 + hr * math.sqrt(3) * (q + r_ / 2); y = cy0 + hr * 1.5 * r_
    body += P([(x + hr * .95 * math.cos(math.pi / 6 + k * math.pi / 3), y + hr * .95 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)], '#e0b43a', 3.5)
body += T(400, 535, 'its big mirror is made of gold-coated pieces', 's')
for y in (210, 230): body += L(140, y, 220, y, '#b9b4a6', 4) + L(580, y, 660, y, '#b9b4a6', 4)
put(U, 'spot.5', body)

U = 'sci.sky.moons-asteroids-comets.L3'
body = R(0, 450, 800, 150, '#b9b4a6', 0, 4) + L(0, 450, 800, 450, INK, 4)
body += R(140, 90, 520, 380, 'rgba(210,235,250,.5)', 8, 5) + R(130, 450, 540, 24, '#8d92aa', 4, 4) + L(190, 112, 250, 100, W, 5) + L(210, 135, 230, 130, W, 4)
body += R(340, 350, 120, 100, '#8a5a30', 4, 4) + R(330, 340, 140, 14, '#a0693a', 3, 4)
body += PA('M335,340 C320,290 345,240 400,235 C455,230 480,290 466,340Z', '#3a3330', 4) + ''.join(E(x, y, 9, 6, '#262120', 0, 0) for x, y in ((380, 290), (420, 275), (440, 315), (365, 320)))
body += R(520, 400, 110, 40, CREAM, 3, 3) + L(530, 415, 620, 415, INK, 3) + L(530, 428, 600, 428, INK, 3)
body += T(400, 520, 'a dark, heavy stone with a smooth crust', 's')
put(U, 'spot.3', body + TT('A stone from space, in a museum case'))

U = 'sci.sky.sun-moon-stars.L2'
body = R(0, 0, 800, 600, '#2e3354', 0, 0) + P([(0, 0), (160, 130), (160, 470), (0, 600)], '#3a4066', 4) + P([(800, 0), (640, 130), (640, 470), (800, 600)], '#3a4066', 4)
body += R(160, 130, 480, 340, '#454c78', 0, 4) + P([(0, 600), (160, 470), (640, 470), (800, 600)], '#262a46', 4)
body += R(40, 230, 90, 60, CREAM, 4, 3.5) + T(85, 270, 'EAST', 's') + R(670, 230, 90, 60, CREAM, 4, 3.5) + T(715, 270, 'WEST', 's')
body += R(300, 180, 200, 140, '#1c2040', 6, 4) + L(400, 180, 400, 320, INK, 4) + L(300, 250, 500, 250, INK, 4)
body += '<text x="400" y="565" text-anchor="middle" style="font:600 21px sans-serif;fill:#e8eaff">a dim room, EAST on one wall, WEST on the opposite wall</text>'
put(U, 'setup.g1.0', body)

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

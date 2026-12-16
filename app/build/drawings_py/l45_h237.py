"""Code-drawn diagrams for Science L5 units (food, forces, gravity, genetics, fair tests, colour, life chemistry, habitats, health).
python3 app/build/drawings_py/l45_h237.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PURP = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b6bc9'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def TW(x, y, s, size=17, f='#fff'): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 {size}px sans-serif;fill:{f}">{s}</text>'
def title(s): return T(400, 52, s, 't')
def head(col): return (f'<defs><marker id="m{col[1:]}" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" refX="13" refY="10" orient="auto">'
                       f'<path d="M0,1 L18,10 L0,19z" fill="{col}"/></marker></defs>')
def car(x1, y1, x2, y2, col=INK, w=5, dash=False):
    d = ' stroke-dasharray="8 7"' if dash else ''
    return head(col) + f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#m{col[1:]})"{d}/>'
def carc(d, col, w=6): return head(col) + f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#m{col[1:]})"/>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def cross(x, y, r=16): return thin(x - r, y - r, x + r, y + r, RED, 6) + thin(x - r, y + r, x + r, y - r, RED, 6)
def star(cx, cy, r, f=YEL): return poly([(cx + (r if i % 2 == 0 else r * .45) * math.sin(math.radians(36 * i)), cy - (r if i % 2 == 0 else r * .45) * math.cos(math.radians(36 * i))) for i in range(10)], f)
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def axes(x0, y0, x1, y1): return car(x0, y0, x1, y0, INK, 4) + car(x0, y0, x0, y1, INK, 4)

# ---------- junk food
def wl(pts, col=INK, w=6): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def earth(cx, cy, r): return circ(cx, cy, r, '#4aa3df') + f'<path d="M{cx - r * .6},{cy - r * .5} q{r * .25},-{r * .2} {r * .5},0 q-{r * .1},{r * .3} -{r * .5},0z" fill="{GREEN}" stroke="{INK}" stroke-width="3"/>'
def traj(sx, sy, ex, ey, cx, cy, col): return f'<path d="M{sx},{sy} Q{cx},{cy} {ex},{ey}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
def orbit_ellipse(cx, cy, rx, ry, col, rot=0, dash=False): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="6" transform="rotate({rot} {cx} {cy})"' + (' stroke-dasharray="14 8"' if dash else '') + '/>'
def swatch_row(items, y=560):
    n = len(items)
    return ''.join(thin(70 + k * 700 // n, y, 110 + k * 700 // n, y, c, 8) + T(120 + k * 700 // n, y + 7, lab, 's', 'start') for k, (c, lab) in enumerate(items))
def book(x, y, rot=0, w=110, h=34): return f'<g transform="translate({x} {y}) rotate({rot})"><rect class="o" x="{-w/2}" y="{-h}" width="{w}" height="{h}" fill="#4aa3df"/><rect x="{-w/2+8}" y="{-h+8}" width="{w-16}" height="6" fill="#fff6e0"/></g>'
def pumpkin(x, y, w, h): return el(x, y, w, h, ORG) + ''.join(path(f'M{x + k * w * .38},{y - h * .95} Q{x + k * w * .7},{y} {x + k * w * .38},{y + h * .95}', 'none', 2.5) for k in (-1, 0, 1)) + rect(x - 6, y - h - 12, 12, 16, GREEN, 3)
def vec(cx, cy, dx, dy, ln, col, d=False): return car(round(cx), round(cy), round(cx + dx * ln), round(cy + dy * ln), col, 6, d)
def on_ellipse(cx, cy, rx, ry, rot, t):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    x, y = rx * math.cos(math.radians(t)), ry * math.sin(math.radians(t))
    return cx + x * c - y * sn, cy + x * sn + y * c
U = 'sci.food.junk-food.L5'
def box_front(x, f):
    return rect(x, 110, 260, 340, f) + T(x + 130, 160, 'CRUNCHY', 't') + T(x + 130, 195, 'OATS', 't') + circ(x + 130, 270, 45, '#e9c27a') + circ(x + 130, 270, 24, '#cf9a4a')
def octa(cx, cy, r=52):
    return poly([(cx + r * math.cos(math.radians(22.5 + 45 * i)), cy + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)], '#1f2440')
put(U, 'expl.13', title('The same cereal box, shown twice')
    + box_front(60, '#f4d9a0') + ''.join(star(x, 400, 22) for x in (130, 190, 250)) + T(190, 495, 'Front: stars', 't') + T(190, 530, 'it looks healthy', 's')
    + box_front(480, '#f4d9a0') + octa(545, 380) + TW(545, 375, 'HIGH IN', 13) + TW(545, 394, 'SUGAR', 13) + octa(675, 380) + TW(675, 375, 'HIGH IN', 13) + TW(675, 394, 'SALT', 13)
    + T(610, 495, 'Front: warning signs', 't') + T(610, 530, 'it tells the truth', 's'))
def hump(x0, w, h, base):
    return path(f'M{x0 - w},{base} C{x0 - w / 2},{base} {x0 - w / 2},{base - h} {x0},{base - h} C{x0 + w / 2},{base - h} {x0 + w / 2},{base} {x0 + w},{base}', '#f6b0a0')
def sweet(x, y): return f'<g transform="translate({x} {y})"><polygon class="o" points="-34,-12 -18,0 -34,12" fill="{PINK}"/><polygon class="o" points="34,-12 18,0 34,12" fill="{PINK}"/>' + circ(0, 0, 16, RED) + '</g>'
def tooth(x, y): return path(f'M{x - 25},{y - 30} Q{x},{y - 45} {x + 25},{y - 30} Q{x + 35},{y + 10} {x + 14},{y + 40} Q{x + 8},{y + 5} {x},{y + 8} Q{x - 8},{y + 5} {x - 14},{y + 40} Q{x - 35},{y + 10} {x - 25},{y - 30}Z', '#ffffff')
put(U, 'expl.14', title('Sweets through one afternoon')
    + T(400, 98, 'Three sweets, spread out', 't') + tooth(70, 190) + thin(130, 215, 760, 215, INK, 3) + ''.join(sweet(x, 160) + hump(x, 70, 70, 215) for x in (240, 430, 620))
    + T(400, 252, 'three acid humps, the tooth rests in between', 's')
    + T(400, 330, 'Three sweets, all together', 't') + tooth(70, 420) + thin(130, 445, 760, 445, INK, 3) + ''.join(sweet(x, 392) for x in (360, 430, 500)) + hump(430, 110, 100, 445)
    + T(400, 495, 'one big hump, and the acid stays longer', 's') + T(400, 560, 'Time of the afternoon  >', 's'))

# ---------- forces: balanced
U = 'sci.forces.balanced-forces.L5'
def scooter(x, y):
    return (rect(x - 70, y + 40, 140, 16, '#4aa3df', 6) + circ(x - 60, y + 78, 20, '#444') + circ(x + 60, y + 78, 20, '#444')
            + line([(x + 50, y + 42), (x + 60, y - 70)], 8) + line([(x + 38, y - 70), (x + 82, y - 70)], 6))
put(U, 'expl.1', title('Many pushes, one answer')
    + ''.join(car(100, y, 180, y, GREEN, 6) for y in (125, 160, 195)) + T(100, 100, 'pushes forward', 's', 'start') + scooter(300, 130) + car(450, 175, 410, 175, RED, 6) + T(460, 165, 'drag', 's', 'start')
    + thin(40, 290, 760, 290, GREY, 2)
    + scooter(300, 400) + car(250, 380, 450, 380, YEL, 9) + T(520, 360, '200 N, the resultant', 's') + T(400, 570, 'All the arrows add up to one arrow', 's'))
put(U, 'expl.2', title('Two pairs of forces')
    + rect(300, 250, 200, 120, '#c58b4d') + T(400, 322, 'trunk', 't') + car(400, 245, 400, 140, BLUE, 7) + car(400, 375, 400, 480, BLUE, 7) + car(305, 310, 190, 310, RED, 7) + car(495, 310, 610, 310, RED, 7)
    + T(400, 125, 'ground pushes up 400 N', 's') + T(400, 510, 'weight pulls down 400 N', 's') + T(170, 285, 'friction 150 N', 's') + T(630, 285, 'push 150 N', 's')
    + T(150, 570, 'up and down: 400 - 400 = 0', 's', 'start') + T(470, 570, 'sideways: 150 - 150 = 0', 's', 'start'))
links = ''.join(el(190, 160 + i * 70, 24, 36, '#c9ced8') for i in range(5))
put(U, 'expl.8', title('Pulling and pushing add up')
    + T(200, 92, 'Hanging chain', 't') + rect(150, 110, 80, 14, GREY, 4) + links + ''.join(car(250, 180 + i * 70, 250, 180 + i * 70 - (5 - i) * 11, RED, 6) for i in range(5)) + T(200, 530, 'pull grows towards the top', 's')
    + T(600, 92, 'Stack of books', 't') + ''.join(rect(520, 130 + i * 70, 160, 62, c) for i, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#9b6bc9')))
    + ''.join(car(710, 130 + i * 70 + 10, 710, 130 + i * 70 + 10 + (i + 1) * 10, BLUE, 6) for i in range(5)) + ground(480) + T(600, 530, 'push grows towards the bottom', 's'))
pts = [(150 + i * 25, 255 - 150 * (math.cosh((i * 25 - 250) / 170) - 1) / (math.cosh(250 / 170) - 1)) for i in range(21)]
flip = [(x, 560 - (y - 105)) for x, y in pts]
put(U, 'expl.9', title('The hanging chain and the arch')
    + rect(120, 85, 20, 70, GREY, 3) + rect(660, 85, 20, 70, GREY, 3) + line(pts, 7) + ''.join(circ(x, y, 8, '#c9ced8') for x, y in pts[::2])
    + car(*map(round, pts[3]), *map(round, pts[1]), RED, 6) + car(*map(round, pts[17]), *map(round, pts[19]), RED, 6) + T(400, 190, 'chain: every link pulls', 's')
    + thin(40, 300, 760, 300, GREY, 2) + T(400, 332, 'turn the same curve upside down', 't')
    + ''.join(poly([(x0, y0), (x1, y1), (x1, y1 + 38), (x0, y0 + 38)], '#d9b98a') for (x0, y0), (x1, y1) in zip(flip[:-1], flip[1:]))
    + car(*map(round, flip[3]), *map(round, flip[1]), BLUE, 6) + car(*map(round, flip[17]), *map(round, flip[19]), BLUE, 6) + T(400, 585, 'arch: every stone pushes', 's'))

# ---------- forces: direction and size
U = 'sci.forces.direction-and-size.L5'
def door(x, y, ang, col='#c58b4d'):
    ex, ey = x + 170 * math.cos(math.radians(ang)), y - 170 * math.sin(math.radians(ang))
    return thin(x, y, ex, ey, INK, 16) + thin(x, y, ex, ey, col, 9) + circ(x, y, 9, GREY), ex, ey
panel = ''
for i, (ang, lab) in enumerate(((0, 'pushed open'), (35, 'pushed shut'), (0, 'along the door'))):
    x0 = 50 + i * 255
    d, ex, ey = door(x0 + 20, 340, ang)
    panel += rect(x0 - 12, 300, 28, 80, '#9a8f7a', 3) + d + T(x0 + 120, 540, lab, 't')
    if i == 0: panel += car(ex - 40, 440, ex - 40, 350, GREEN, 8) + T(ex - 40, 470, 'push', 's')
    if i == 1: panel += car(ex - 40, ey - 80, ex - 40, ey + 5, RED, 8)
    if i == 2: panel += car(ex + 20, 300, ex - 70, 300, BLUE, 8) + T(ex - 25, 275, 'push', 's')
put(U, 'expl.1', title('One push size, three directions') + T(400, 100, 'seen from above, same strength each time', 's') + panel)
put(U, 'expl.4', title('Same speed, four directions')
    + f'<circle cx="400" cy="320" r="170" fill="#d4d6dc" class="o"/><circle cx="400" cy="320" r="95" fill="{GREEN}" class="o"/>'
    + ''.join(car(*[round(v) for v in (400 + 170 * math.sin(math.radians(a)) - 45 * math.cos(math.radians(a)), 320 - 170 * math.cos(math.radians(a)) - 45 * math.sin(math.radians(a)), 400 + 170 * math.sin(math.radians(a)) + 45 * math.cos(math.radians(a)), 320 - 170 * math.cos(math.radians(a)) + 45 * math.sin(math.radians(a)))], RED, 8) for a in (0, 90, 180, 270))
    + T(400, 330, 'island', 't') + T(400, 560, 'Equal arrows: equal speed.', 't') + T(400, 592, 'Different directions: different velocity.', 's'))
grid = ''.join(thin(60 + k * 25, 130, 60 + k * 25, 430, '#c9d6e8', 1.5) for k in range(0, 15)) + ''.join(thin(60, 130 + k * 25, 410, 130 + k * 25, '#c9d6e8', 1.5) for k in range(0, 13))
put(U, 'expl.12', title('Add the east parts, add the north parts') + grid
    + car(60, 400, 210, 350, GREEN, 6) + car(210, 350, 410, 400, BLUE, 6) + car(410, 400, 310, 300, ORG, 6) + car(60, 400, 310, 300, RED, 9) + circ(60, 400, 8, YEL)
    + T(120, 395, 'A', 's') + T(300, 395, 'B', 's') + T(380, 330, 'C', 's')
    + rect(450, 150, 310, 250, '#fff', 10) + T(500, 195, 'arrow', 's') + T(610, 195, 'east', 's') + T(710, 195, 'north', 's')
    + ''.join(T(500, 235 + k * 36, n, 's') + T(610, 235 + k * 36, e, 's') + T(710, 235 + k * 36, v, 's') for k, (n, e, v) in enumerate((('A', '30', '10'), ('B', '40', '-10'), ('C', '-20', '20'))))
    + thin(465, 340, 745, 340, INK, 3) + T(500, 372, 'total', 's') + T(610, 372, '50', 't') + T(710, 372, '20', 't') + T(400, 540, 'The red arrow is the total: 50 east and 20 north', 't'))
put(U, 'expl.16', title('Aim upstream, travel straight across')
    + rect(-10, 150, 820, 400, '#8fc9ee', 0) + rect(-10, 110, 820, 60, '#7ab648', 0) + rect(-10, 530, 820, 90, '#7ab648', 0)
    + ''.join(car(60 + k * 160, 240 + (k % 2) * 40, 120 + k * 160, 240 + (k % 2) * 40, '#6fb2dd', 4) for k in range(5))
    + el(400, 500, 16, 34, '#fff', 0) + car(400, 500, 300, 389, RED, 7) + car(300, 389, 400, 389, BLUE, 7, True) + car(400, 500, 400, 389, YEL, 9)
    + T(215, 360, 'boat nose points 42 degrees upstream', 's') + T(560, 380, 'river carries her east', 's') + T(560, 440, 'she goes straight across', 's'))
def junction(cx, a_in1, a_in2, a_out, labs):
    b = ''
    for ang, lab, inn in ((a_in1, labs[0], True), (a_in2, labs[1], True), (a_out, labs[2], False)):
        ex, ey = cx + 70 * math.cos(math.radians(ang)), 300 - 70 * math.sin(math.radians(ang))
        sx, sy = cx + 40 * math.cos(math.radians(ang)), 300 - 40 * math.sin(math.radians(ang))
        b += line([(cx, 300), (ex, ey)], 8)
        b += car(*(round(v) for v in ((ex, ey, sx, sy) if inn else (sx, sy, ex, ey))), RED if inn else BLUE, 6)
        b += T(cx + 105 * math.cos(math.radians(ang)), 300 - 105 * math.sin(math.radians(ang)) + 8, lab, 't')
    return b + circ(cx, 300, 11, YEL)
put(U, 'expl.18', title('What goes in comes out') + junction(150, 135, 195, 0, ('3 A', '2 A', '5 A')) + junction(395, 105, 250, 15, ('3 A', '2 A', '5 A')) + junction(650, 150, 215, -35, ('3 A', '2 A', '5 A'))
    + T(400, 500, 'Two wires bring in 3 + 2 amperes.', 't') + T(400, 540, 'One wire takes away 5 amperes, whatever the angles.', 's'))

# ---------- forces: four forces, normal force, friction
U = 'sci.forces.four-forces.L5'
def curveline(y0, y1, col): return wl([(110 + i, y0 + (y1 - y0) * i / 560) for i in range(0, 561, 10)], col)
put(U, 'expl.14', title('Do the three forces meet?') + axes(100, 500, 740, 100)
    + curveline(150, 280, BLUE) + curveline(300, 300, GREEN) + curveline(440, 322, RED)
    + '<circle cx="690" cy="300" r="40" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="8 7"/>' + T(690, 312, '?', 't')
    + T(150, 135, 'electromagnetic', 's', 'start') + T(150, 285, 'weak', 's', 'start') + T(150, 480, 'strong', 's', 'start')
    + T(420, 560, 'energy, higher and higher  >', 's') + T(110, 85, 'one divided by strength', 's', 'start'))
U = 'sci.forces.normal-force.L5'
put(U, 'expl.4', title('A box at rest on a table') + ground(420, '#c9b17a') + rect(300, 300, 200, 120, '#c58b4d') + T(400, 370, 'box', 't')
    + car(400, 295, 400, 150, BLUE, 9) + T(400, 130, 'normal force of the table, 10 N', 's') + car(400, 425, 400, 540, RED, 9) + T(400, 575, 'pull of the Earth, 10 N', 's')
    + T(130, 380, 'Equal and opposite:', 's') + T(130, 410, 'the box does not move', 's'))
put(U, 'expl.6', title('A coin sliding on a table') + ground(380) + el(300, 360, 55, 18, '#e9c27a') + car(300, 340, 300, 190, BLUE, 8) + T(300, 170, 'table pushes up', 's')
    + car(300, 395, 300, 520, RED, 8) + T(300, 555, 'Earth pulls down', 's') + car(240, 400, 130, 400, ORG, 8) + T(150, 440, 'friction', 's')
    + car(360, 330, 540, 330, GREY, 8, True) + cross(450, 330, 20) + T(620, 300, 'no forward force', 's') + T(620, 325, 'is needed', 's'))
put(U, 'expl.7', title('Two pumpkins on a shelf') + rect(40, 475, 360, 22, '#a9794a', 4) + pumpkin(220, 435, 90, 40) + pumpkin(220, 360, 80, 36) + T(220, 560, 'each weighs 20 N', 's')
    + circ(600, 320, 36, ORG) + T(600, 328, 'lower', 's') + car(600, 281, 600, 190, BLUE, 8) + T(600, 170, 'shelf pushes up 40 N', 's')
    + car(575, 350, 575, 410, RED, 8) + T(515, 440, 'upper pumpkin', 's') + T(515, 465, 'presses 20 N', 's') + car(625, 350, 625, 410, RED, 8) + T(700, 440, 'own weight', 's') + T(700, 465, '20 N', 's')
    + T(600, 540, '40 up, 20 + 20 down: balanced', 's'))
put(U, 'expl.9', title('Split a slanting pull in two') + ground(430) + rect(300, 340, 160, 90, '#c58b4d') + T(380, 395, 'trunk', 't')
    + car(460, 360, 640, 260, RED, 8) + dashed([(640, 360), (640, 260)], GREEN, 4) + car(460, 360, 640, 360, BLUE, 6, True) + car(460, 360, 460, 270, GREEN, 6, True)
    + T(560, 245, 'the pull', 's') + T(560, 395, 'forward part', 's') + T(652, 310, 'upward part', 's', 'start') + T(400, 520, 'The upward part lifts a little: the table pushes less.', 's'))
SL = math.atan2(240, 720)
pcx, pcy = 400 + 30 * math.sin(SL), 400 - 30 * math.cos(SL)
put(U, 'expl.11', title('A packet on a slope') + '<polygon class="o" points="40,520 760,520 760,280" fill="#c9b17a"/>'
    + f'<g transform="translate(400 400) rotate({-math.degrees(SL):.1f})"><rect class="o" x="-60" y="-60" width="120" height="60" fill="#c58b4d"/></g>'
    + vec(pcx, pcy, 0, 1, 130, RED) + vec(pcx, pcy, -math.cos(SL), math.sin(SL), 130 * math.sin(SL), RED, True) + vec(pcx, pcy, math.sin(SL), math.cos(SL), 130 * math.cos(SL), RED, True)
    + vec(pcx, pcy, -math.sin(SL), -math.cos(SL), 130 * math.cos(SL), BLUE) + vec(pcx, pcy, math.cos(SL), -math.sin(SL), 130 * math.sin(SL), ORG)
    + T(440, 540, 'gravity', 's') + T(370, 235, 'normal force', 's') + T(620, 340, 'friction', 's') + T(560, 580, 'dotted: gravity in two parts', 's'))

U = 'sci.forces.friction.L5'
put(U, 'expl.1', title('Friction always works against sliding')
    + rect(20, 400, 240, 24, '#a9794a', 3) + book(140, 400) + car(100, 330, 200, 330, GREEN, 7) + T(140, 300, 'sliding along', 's') + car(80, 380, 25, 380, RED, 7) + T(140, 470, 'friction: backwards', 's')
    + '<g transform="translate(400 500) rotate(-25)"><rect class="o" x="-140" y="0" width="280" height="22" fill="#a9794a"/></g>' + book(400, 500, -25) + car(380, 395, 440, 368, RED, 7) + T(400, 280, 'resting on a slope', 's') + T(400, 310, 'friction: up the slope', 's')
    + rect(590, 160, 28, 330, '#9a8f7a', 3) + rect(618, 230, 34, 110, '#4aa3df', 3) + car(770, 285, 660, 285, GREEN, 7) + car(635, 325, 635, 245, RED, 7) + T(690, 130, 'pressed on a wall', 's') + T(690, 520, 'friction: upwards', 's') + T(715, 250, 'push', 's'))

# ---------- gravity
U = 'sci.gravity.orbits.L5'
def landing(th, R=430, cx=400, cy=720): return (cx + R * math.sin(math.radians(th)), cy - R * math.cos(math.radians(th)))
paths = ''.join(traj(400, 215, round(landing(th)[0]), round(landing(th)[1]), cxx, 215, col) for th, col, cxx in ((12, RED, 470), (28, ORG, 560), (55, GREEN, 700)))
put(U, 'expl.1', title("Newton's mountain") + earth(400, 720, 430) + '<polygon class="o" points="355,295 400,210 445,295" fill="#8a7a64"/>'
    + paths + '<circle cx="400" cy="720" r="505" fill="none" stroke="#9b6bc9" stroke-width="6" stroke-dasharray="14 8"/>'
    + T(500, 290, 'lands near', 's', 'start') + T(615, 335, 'lands farther', 's', 'start') + T(745, 440, 'lands far', 's', 'end')
    + T(110, 205, 'fast enough:', 's', 'start') + T(110, 232, 'all the way round', 's', 'start') + T(400, 570, 'Earth', 't'))
put(U, 'expl.2', title('One launch point, four paths') + earth(400, 330, 95) + rect(388, 224, 24, 14, '#8a7a64', 3)
    + traj(400, 222, 461, 257, 445, 222, RED) + orbit_ellipse(400, 330, 108, 108, GREEN) + orbit_ellipse(400, 382, 151, 160, BLUE)
    + traj(400, 222, 700, 90, 640, 222, PURP)
    + swatch_row(((RED, 'lands'), (GREEN, 'circle'), (BLUE, 'oval'), (PURP, 'leaves')), 575))
put(U, 'expl.5', title('The Moon keeps falling, and keeps missing') + earth(200, 330, 90)
    + '<circle cx="200" cy="330" r="330" fill="none" stroke="#9b6bc9" stroke-width="4" stroke-dasharray="10 8"/>'
    + circ(530, 330, 28, '#e5e2d0') + dashed([(530, 330), (530, 170)], INK, 4) + car(530, 330, 530, 190, GREY, 5, True) + circ(530, 170, 18, '#f0eedf') + car(530, 170, 500, 200, RED, 7)
    + T(650, 150, 'straight on, if nothing pulled', 's', 'end') + T(520, 235, 'gravity pulls her in', 's', 'end') + T(600, 345, 'Moon', 's', 'start'))
put(U, 'expl.6', title('Three kinds of orbit') + earth(400, 290, 95)
    + orbit_ellipse(400, 290, 40, 130, BLUE) + orbit_ellipse(400, 290, 210, 100, GREEN, -30) + orbit_ellipse(400, 290, 330, 80, RED, 0, True)
    + ''.join(circ(*on_ellipse(400, 290, 210, 100, -30, t), 8, YEL) for t in (0, 60, 120, 180, 240, 300)) + circ(70, 290, 12, YEL) + circ(400, 160, 8, YEL)
    + swatch_row(((BLUE, 'low, over poles'), (GREEN, 'navigation ring'), (RED, 'high, equator'))))

U = 'sci.gravity.weight-and-mass.L5'
def pendulum(x, f, lab):
    b = ''
    for deg, sol in ((-25, True), (0, False), (25, False)):
        bx, by = x + 300 * math.sin(math.radians(deg)), 122 + 300 * math.cos(math.radians(deg))
        b += (thin(x, 122, bx, by, INK, 4) + rect(bx - 40, by - 5, 80, 56, f) if sol else dashed([(x, 122), (bx, by)], GREY, 3))
    return b + path(f'M{x - 127},{122 + 272} Q{x},{122 + 330} {x + 127},{122 + 272}', 'none', 3, GREY, 'stroke-dasharray="8 7"') + T(x - 127, 505, lab, 's')
put(U, 'expl.11', title('Same length, same swing') + rect(100, 100, 600, 22, '#9a8f7a', 4)
    + pendulum(260, '#f6c744', 'box of gold') + pendulum(560, '#e9c27a', 'box of wheat')
    + T(400, 560, 'Heavier or lighter, the swing takes the same time.', 's'))

# ---------- how we know: fair tests
U = 'sci.how-we-know.fair-tests.L5'
def bubble(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 26) + f'<polygon class="o" points="{x + 60},{y + h - 3} {x + 40},{y + h + 36} {x + 100},{y + h - 3}" fill="{f}"/>' + f'<rect x="{x + 42}" y="{y + h - 6}" width="56" height="8" fill="{f}"/>'
def ring(cx, cy, rx, ry): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{RED}" stroke-width="5"/>'
put(U, 'expl.0', title('Ask a question that can be tested')
    + bubble(150, 100, 500, 100) + T(400, 162, 'Which paper is best?', 't') + thin(220, 150, 580, 150, RED, 7)
    + bubble(90, 300, 620, 170) + T(400, 365, 'Which paper lets water climb', 't') + T(400, 415, 'highest in 10 minutes?', 't')
    + ring(341, 357, 42, 24) + ring(305, 407, 56, 24))
def ico_clock(x, y): return circ(x, y, 44, '#fff') + thin(x, y, x, y - 28, INK, 5) + thin(x, y, x + 20, y + 8, INK, 5)
def ico_ruler(x, y): return rect(x - 60, y - 22, 120, 44, YEL, 4) + ''.join(thin(x - 50 + k * 20, y - 22, x - 50 + k * 20, y - (4 if k % 2 else 12), INK, 3) for k in range(6))
def ico_strip(x, y): return rect(x - 12, y - 44, 24, 88, '#fff', 2)
def ico_tumbler(x, y): return poly([(x - 28, y - 44), (x + 28, y - 44), (x + 20, y + 44), (x - 20, y + 44)], '#d7ecf7')
def ico_scissors(x, y): return thin(x - 28, y - 30, x + 28, y + 30, INK, 6) + thin(x + 28, y - 30, x - 28, y + 30, INK, 6) + circ(x - 26, y + 34, 12, RED) + circ(x + 26, y + 34, 12, RED)
put(U, 'expl.1', title('Every test has three jobs')
    + rect(30, 120, 230, 380, '#ffe9a8') + T(145, 170, 'I change', 't') + ico_clock(145, 300)
    + rect(285, 120, 230, 380, '#cfe9ff') + T(400, 170, 'I measure', 't') + ico_ruler(400, 300)
    + rect(540, 120, 230, 380, '#d6f0c8') + T(655, 170, 'I keep the same', 't') + ico_strip(590, 280) + ico_tumbler(655, 280) + ico_scissors(725, 280) + T(655, 400, 'strip, tumbler,', 's') + T(655, 428, 'scissors', 's')
    + T(145, 540, 'only one thing', 's') + T(400, 540, 'with a ruler or clock', 's') + T(655, 540, 'everything else', 's'))
def pt(x, y, col=RED): return thin(x - 9, y - 9, x + 9, y + 9, col, 5) + thin(x - 9, y + 9, x + 9, y - 9, col, 5)
sat = lambda i: 440 - 270 * (1 - math.exp(-i / 1.7))
put(U, 'expl.3', title('How many tests are enough?') + axes(60, 440, 360, 120) + axes(440, 440, 740, 120)
    + thin(110, 400, 320, 220, GREY, 4) + pt(110, 400) + pt(320, 220) + T(220, 285, '?', 't')
    + wl([(490 + i * 6.5, sat(i * 6.5 / 40)) for i in range(0, 41)], GREY, 4) + ''.join(pt(490 + k * 45, sat(k * 0.9 + 0.3)) for k in range(6))
    + T(210, 490, 'two tests', 't') + T(210, 525, 'is it really a straight line?', 's') + T(590, 490, 'six tests', 't') + T(590, 525, 'it flattens out', 's')
    + T(60, 108, 'height', 's', 'start') + T(440, 108, 'height', 's', 'start') + T(350, 470, 'time', 's', 'end') + T(730, 470, 'time', 's', 'end'))
cx_ = [(120 + k * 100, 440 - 300 * (1 - math.exp(-(k + 0.6) / 1.5))) for k in range(6)]
put(U, 'expl.7', title('Water climbing up the paper') + axes(100, 460, 740, 110)
    + wl([(120 + i * 5, 440 - 310 * (1 - math.exp(-(i * 5 / 100 + 0.6) / 1.5))) for i in range(0, 121)], GREY, 4) + ''.join(pt(x, y) for x, y in cx_)
    + T(420, 520, 'time (minutes)', 't') + T(110, 95, 'height (centimetres)', 's', 'start') + T(600, 300, 'steep at first,', 's') + T(600, 330, 'then it flattens', 's'))
put(U, 'expl.8', title('One result stands apart') + thin(100, 400, 700, 400, INK, 5)
    + ''.join(thin(100 + k * 150, 385, 100 + k * 150, 415, INK, 4) + T(100 + k * 150, 450, str(v), 's') for k, v in enumerate(('5', '5.5', '6', '6.5', '7')))
    + ''.join(circ(100 + (v - 5) * 300, 400 - 14 - h * 22, 10, BLUE) for v, h in ((5.9, 0), (6.0, 0), (6.0, 1), (6.0, 2), (6.1, 0), (6.1, 1), (6.2, 0)))
    + circ(130, 386, 10, RED) + T(130, 330, '?', 't') + T(130, 295, 'odd one out', 's') + T(520, 250, 'seven results agree', 's') + T(400, 520, 'Do not hide it. Repeat the test and look for the reason.', 's'))
def bars2(x, base, vals, f0, f1, lab):
    return axes(x, base, x + 260, base - 250) + rect(x + 40, base - vals[0], 70, vals[0], f0, 2) + rect(x + 150, base - vals[1], 70, vals[1], f1, 2) + T(x + 75, base + 30, '50', 's') + T(x + 185, base + 30, '52', 's') + T(x + 130, base + 75, lab, 's')
put(U, 'expl.10', title('The same two numbers, two pictures') + bars2(80, 420, (200, 208), BLUE, RED, "scale starts at 0") + bars2(460, 420, (50, 150), BLUE, RED, "scale starts at 49")
    + T(220, 130, 'almost equal', 't') + T(600, 130, 'looks three times as big', 't'))

# ---------- genetics
U = 'sci.genetics.dna-and-rna.L5'
blank = {int(i * 473 / 149 + (i % 3)) % 473 for i in range(149)}
def ring_ticks():
    b = ''
    for k in range(473):
        a = 360 * k / 473
        x0, y0 = pol(400, 300, 135, a); x1, y1 = pol(400, 300, 185, a)
        b += f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{"#f28c28" if k in blank else "#4aa3df"}" stroke-width="2.4"/>'
    return b
put(U, 'expl.20', title('A tiny genome, drawn gene by gene') + ring_ticks() + f'<circle cx="400" cy="300" r="190" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="400" cy="300" r="130" fill="none" stroke="{INK}" stroke-width="4"/>'
    + T(400, 295, '473 genes', 't') + T(400, 328, 'in a ring', 's')
    + rect(130, 520, 26, 26, '#4aa3df', 3) + T(166, 541, 'job known', 's', 'start') + rect(400, 520, 26, 26, ORG, 3) + T(436, 541, 'job still unknown (about a third)', 's', 'start'))

# ---------- colour
U = 'sci.light.colour.L5'
def eye(x, y): return el(x, y, 46, 26, '#fff') + circ(x, y, 17, '#6b4a3a') + dot(x, y, 8)
def blob(cx, cy, r, f, mode): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" style="mix-blend-mode:{mode}"/>'
put(U, 'expl.0', title('Light adds, paint takes away')
    + rect(30, 90, 350, 330, '#14162b', 12) + blob(170, 220, 75, '#ff0000', 'screen') + blob(250, 220, 75, '#00ff00', 'screen') + blob(210, 290, 75, '#0000ff', 'screen')
    + rect(420, 90, 350, 330, '#fff', 12) + blob(560, 220, 75, '#f2c200', 'multiply') + blob(640, 220, 75, '#d8323a', 'multiply') + blob(600, 290, 75, '#2a5db0', 'multiply')
    + eye(205, 510) + car(205, 430, 205, 478, INK, 5) + eye(595, 510) + car(595, 430, 595, 478, INK, 5)
    + T(205, 575, 'three lights add up', 's') + T(595, 575, 'three paints take light away', 's'))
def gband(y, cuts, words):
    b = rect(80, y, 640, 56, 'url(#gb)', 6)
    for c in cuts: b += dashed([(80 + 640 * c, y - 40), (80 + 640 * c, y + 70)], INK, 4)
    edges = [0] + list(cuts) + [1]
    return b + ''.join(T(80 + 640 * (edges[i] + edges[i + 1]) / 2, y - 12, w, 's') for i, w in enumerate(words))
put(U, 'expl.18', title('One band of colour, cut in different places')
    + '<defs><linearGradient id="gb" x1="0" x2="1"><stop offset="0" stop-color="#3cb043"/><stop offset=".5" stop-color="#1fb5b0"/><stop offset="1" stop-color="#2a4fd6"/></linearGradient></defs>'
    + T(80, 135, 'Hindi', 't', 'start') + gband(185, (.55,), ('hara', 'neela'))
    + T(80, 285, 'Vietnamese', 't', 'start') + gband(335, (), ('xanh: one word for both',))
    + T(80, 435, 'Russian', 't', 'start') + gband(485, (.42, .72), ('zeleny', 'goluboy', 'siniy')))

# ---------- life chemistry
U = 'sci.life-chemistry.molecules-of-life.L5'
def cell(x, y, r=60): return circ(x, y, r, '#e8593b') + circ(x, y, r * .45, '#c4301c')
def sugar_ring(x, y, r, f, n=6, lab=''):
    return poly([pol(x, y, r, 360 * k / n + (30 if n == 6 else 0)) for k in range(n)], f) + (T(x, y + 7, lab, 's') if lab else '')
chains = ''
for x, shape, lab in ((140, 'tri', 'group A'), (400, 'sq', 'group B'), (660, 'none', 'group O')):
    chains += cell(x, 380) + T(x, 480, lab, 't')
    for k in range(5): chains += circ(x + 5 + k * 6, 300 - k * 36, 11, '#f4a6b8')
    tx, ty = x + 29, 108
    if shape == 'tri': chains += poly([(tx, ty - 34), (tx - 30, ty + 20), (tx + 30, ty + 20)], YEL) + T(tx, ty + 12, 'A', 's')
    if shape == 'sq': chains += rect(tx - 28, ty - 28, 56, 56, BLUE, 3) + T(tx, ty + 7, 'B', 's')
put(U, 'expl.17', title('Tiny tags on red blood cells') + chains + T(660, 125, 'tip missing', 's') + T(400, 560, 'Group O has the same chain, but without the extra tip.', 's'))
PAL = ['#e8593b', '#f28c28', '#f6c744', '#c8d84a', '#7ab648', '#3fa86a', '#2eb5a0', '#4aa3df', '#2a5db0', '#6b4acb', '#9b6bc9', '#d56bb5', '#f4a6b8', '#a9794a', '#8f8f98', '#1f2440', '#ffffff', '#b5483a', '#5ac8c8', '#d9b98a']
def beadrow(x, y, cols, r=15): return thin(x, y, x + len(cols) * (2 * r + 2) - 2, y, INK, 3) + ''.join(circ(x + r + k * (2 * r + 2), y, r, c) for k, c in enumerate(cols))
def mix(seed, n): rnd = random.Random(seed); return [PAL[rnd.randrange(20)] for _ in range(n)]
put(U, 'expl.8', title('Twenty bead colours, endless orders')
    + T(60, 120, 'the twenty amino acids', 's', 'start') + beadrow(60, 160, PAL) + T(60, 260, 'silk', 't', 'start') + beadrow(60, 300, mix(1, 14)) + T(60, 380, 'muscle', 't', 'start') + beadrow(60, 420, mix(2, 14))
    + T(60, 500, 'an enzyme', 't', 'start') + beadrow(60, 540, mix(3, 14)))
put(U, 'expl.2', title('One sugar, or two joined')
    + sugar_ring(130, 200, 62, '#cfe9ff', 6, 'glucose') + T(130, 300, 'one sugar', 't')
    + sugar_ring(110, 400, 50, '#cfe9ff', 6, 'glu') + sugar_ring(205, 400, 40, '#fbd9a0', 5, 'fru') + T(160, 480, 'sucrose', 't') + T(160, 510, 'glucose + fructose', 's') + T(160, 540, 'table sugar, sugarcane', 's')
    + sugar_ring(430, 400, 50, '#cfe9ff', 6, 'glu') + sugar_ring(530, 400, 50, '#d7f0c8', 6, 'gal') + T(480, 480, 'lactose', 't') + T(480, 510, 'glucose + galactose', 's') + T(480, 540, 'milk sugar', 's')
    + rect(670, 120, 34, 400, '#7ab648', 6) + ''.join(thin(670, 190 + k * 80, 704, 190 + k * 80, INK, 4) for k in range(4)) + T(687, 560, 'sugarcane', 's')
    + poly([(595, 200), (645, 200), (635, 310), (605, 310)], '#fff') + T(620, 335, 'milk', 's'))
BODY = (('water', BLUE, 60), ('protein', RED, 16), ('lipid', YEL, 15), ('minerals', GREY, 6), ('nucleic acid', PURP, 2), ('carbohydrate', GREEN, 1))
def body_bar():
    x, b = 80, ''
    for _, c, w in BODY: b += rect(x, 150, w * 6.4, 90, c, 0); x += w * 6.4
    return b + rect(80, 150, 640, 90, 'none', 6)
put(U, 'expl.0', title('What a human body is made of') + body_bar() + T(272, 205, 'water', 't')
    + ''.join(rect(120 + (k // 3) * 300, 300 + (k % 3) * 60, 30, 30, c, 4) + T(165 + (k // 3) * 300, 325 + (k % 3) * 60, n, 't', 'start') for k, (n, c, _) in enumerate(BODY))
    + T(400, 540, 'a long bar for water, short ones for the rest (roughly, by weight)', 's'))
U = 'sci.life-chemistry.enzymes.L5'
hill = lambda x0, x1, top, base, col: path(f'M{x0},{base} C{x0 + (x1 - x0) * .3},{base} {x0 + (x1 - x0) * .3},{top} {(x0 + x1) / 2},{top} C{x0 + (x1 - x0) * .7},{top} {x0 + (x1 - x0) * .7},{base} {x1},{base}', 'none', 7, col)
def blobenz(x, y): return path(f'M{x - 40},{y} Q{x - 40},{y - 34} {x},{y - 34} Q{x + 40},{y - 34} {x + 40},{y} Q{x + 40},{y + 24} {x + 10},{y + 24} L{x + 4},{y + 6} L{x - 4},{y + 24} Q{x - 40},{y + 24} {x - 40},{y}Z', PURP)
put(U, 'expl.5', title('An enzyme makes the hill lower')
    + thin(60, 440, 740, 440, INK, 4) + f'<path d="M80,440 C200,440 260,160 400,160 C540,160 600,440 720,440" fill="none" stroke="#8f8f98" stroke-width="5" stroke-dasharray="10 8"/>'
    + T(400, 135, 'high hill: very slow', 's') + hill(80, 720, 300, 440, '#7ab648') + blobenz(400, 330) + T(400, 258, 'enzyme', 's')
    + ''.join(circ(110 + k * 35, 420, 9, BLUE) for k in range(3)) + ''.join(circ(580 + k * 35, 420, 9, ORG) for k in range(3))
    + car(300, 500, 520, 500, GREEN, 7) + car(520, 530, 300, 530, GREEN, 7) + T(400, 580, 'it helps the journey both ways', 's'))
put(U, 'expl.20', title('Sometimes a tiny particle goes through')
    + path('M60,470 C220,470 280,180 400,180 C520,180 580,470 740,470 Z', '#c9b17a') + dashed([(70, 400), (730, 400)], INK, 4)
    + circ(400, 400, 16, ORG) + car(150, 400, 250, 400, GREEN, 6) + T(400, 150, 'a hill too tall to climb', 's') + T(400, 540, 'at the very smallest sizes, a particle can show up on the other side', 's') + T(560, 380, 'through the hill', 's'))

# ---------- habitats
U = 'sci.habitats.lands-and-lives.L5'

put(U, 'expl.4', title('Rain on one side of the Western Ghats')
    + rect(-10, 100, 820, 500, '#d8f0ff', 0) + rect(-10, 440, 200, 170, '#4aa3df', 0)
    + path('M180,440 L230,400 L330,300 L430,200 L470,185 L520,300 L600,380 L820,400 L820,610 L180,610Z', '#8aa860') + path('M520,300 L600,380 L820,400 L820,610 L520,610Z', '#d9b57a', 0)
    + el(420, 160, 70, 34, '#fff') + el(490, 150, 55, 30, '#fff') + ''.join(thin(300 + k * 26, 210 + (k % 2) * 20, 270 + k * 26, 270 + (k % 2) * 20, BLUE, 4) for k in range(5))
    + carc('M60,400 C140,380 200,330 330,250', '#4aa3df', 7) + carc('M560,230 C600,280 600,330 590,360', GREY, 7) + carc('M660,250 C690,290 690,330 680,360', GREY, 7)
    + T(110, 360, 'wet wind', 's') + T(110, 385, 'from the sea', 's') + T(130, 160, 'heavy rain on this side', 's', 'start') + T(630, 215, 'dry air sinks', 's') + T(680, 520, 'dry plateau', 't') + T(110, 540, 'Arabian Sea', 's'))
U = 'sci.habitats.where-life-lives.L5'
def plate(x0, x1, y0, h=34, f='#a9a3b5'): return rect(x0, y0, x1 - x0, h, f, 6)
put(U, 'expl.3', title('Continents ride on slow plates')
    + rect(40, 190, 720, 300, '#f28c28', 0) + rect(40, 190, 720, 300, 'none', 10) + plate(40, 250, 150) + plate(262, 520, 150) + plate(532, 760, 150)
    + path('M60,150 Q150,70 240,150Z', '#7ab648')
    + carc('M200,260 C300,200 420,200 480,260', RED, 6) + carc('M480,380 C400,440 280,440 220,380', RED, 6) + carc('M560,260 C640,200 720,220 730,300', RED, 6)
    + T(400, 560, 'plates slowly move: the continent goes too', 's') + T(150, 80, 'a continent', 's') + T(400, 135, 'thin cracked shell', 's') + T(400, 340, 'thick hot rock, flowing very slowly', 't'))
def basket(x, y, lab):
    return poly([(x - 100, y), (x + 100, y), (x + 80, y + 110), (x - 80, y + 110)], '#c58b4d') + ''.join(thin(x - 90 + k * 3, y + 25 + k * 28, x + 90 - k * 3, y + 25 + k * 28, '#8a5a2a', 3) for k in range(3)) + T(x, y + 160, lab, 't')
neem = thin(150, 380, 150, 270, '#7a5a2a', 5) + ''.join(el(150 + s_ * 26, 280 + k * 24, 22, 9, GREEN, 25 * s_) for k in range(4) for s_ in (-1, 1)) + el(150, 262, 9, 20, GREEN)
chilli = ''.join(f'<path class="o" d="M{x},{y} q{18 * d},{50} {5 * d},{90} q-{20 * d},-30 -{28 * d},-85z" fill="{RED}"/>' + el(x, y - 3, 7, 5, GREEN) for x, y, d in ((390, 285, 1), (415, 290, -1), (440, 285, 1)))
lantana = ''.join(circ(650 + dx, 300 + dy, 13, c) for dx, dy, c in ((0, 0, ORG), (26, 12, PINK), (-26, 12, YEL), (0, 40, PINK), (30, 50, ORG), (-30, 50, YEL), (0, -30, YEL))) + ''.join(el(650 + s_ * 50, 345, 26, 12, GREEN, 20 * s_) for s_ in (-1, 1))
put(U, 'expl.10', title('Native, introduced, invasive') + neem + chilli + lantana + basket(150, 370, 'native') + basket(420, 370, 'introduced') + basket(650, 370, 'invasive')
    + T(150, 570, 'neem twig', 's') + T(150, 595, 'belongs here', 's') + T(420, 570, 'chilli', 's') + T(420, 595, 'came from far away', 's') + T(650, 570, 'lantana', 's') + T(650, 595, 'crowds others out', 's'))

# ---------- health
U = 'sci.health.diseases-and-medicines.L5'
def tap(x, y): return rect(x - 40, y - 40, 80, 24, GREY, 4) + rect(x + 20, y - 18, 20, 36, GREY, 4) + drop(x + 30, y + 50)
def drop(x, y): return f'<path class="o" d="M{x},{y - 18} C{x + 12},{y - 2} {x + 14},{y + 4} {x + 14},{y + 8} A14,14 0 0 1 {x - 14},{y + 8} C{x - 14},{y + 4} {x - 12},{y - 2} {x},{y - 18}Z" fill="{BLUE}"/>'
def mosquito(x, y): return el(x, y, 34, 11, '#6b4a3a') + el(x - 6, y - 22, 28, 9, '#d7ecf7', -30) + el(x + 8, y - 22, 28, 9, '#d7ecf7', 30) + line([(x + 34, y), (x + 70, y + 12)], 4) + ''.join(thin(x - 14 + k * 12, y + 8, x - 20 + k * 14, y + 34, INK, 3) for k in range(3))
def cough(x, y): return circ(x - 20, y, 14, '#e9eef2') + circ(x + 12, y - 12, 18, '#e9eef2') + circ(x + 48, y + 6, 11, '#e9eef2') + circ(x - 44, y + 18, 8, '#e9eef2')
cols = ((60, 'water and food', tap(140, 250), ('cholera', 'typhoid', 'hepatitis A')), (300, 'mosquito', mosquito(380, 265), ('malaria', 'dengue', 'chikungunya')), (540, 'air', cough(630, 265), ('tuberculosis', 'flu', 'measles')))
put(U, 'expl.2', title('How germs travel') + ''.join(rect(x, 100, 200, 440, '#fff', 12) + T(x + 100, 150, h, 's') + ic + ''.join(T(x + 100, 385 + k * 52, d, 's') for k, d in enumerate(ds)) for x, h, ic, ds in cols))

# ---------- more forces, colour, habitats
U = 'sci.forces.simple-machines.L5'
def coin(x, y): return el(x, y, 22, 8, YEL)
put(U, 'expl.18', title('A balanced ruler, two ways to think')
    + rect(100, 330, 600, 16, '#e9c27a', 3) + poly([(400, 346), (370, 410), (430, 410)], GREY)
    + ''.join(coin(300, 322 - k * 12) for k in range(3)) + ''.join(coin(550, 322 - k * 12) for k in range(2))
    + thin(300, 380, 400, 380, INK, 3) + thin(400, 380, 550, 380, INK, 3) + T(350, 405, '2', 's') + T(475, 405, '3', 's') + T(300, 450, '3 coins', 's') + T(550, 450, '2 coins', 's')
    + rect(40, 90, 330, 140, '#fff', 40) + T(205, 140, 'Mirror pair?', 't') + coin(150, 190) + coin(260, 190) + thin(205, 170, 205, 215, GREY, 3)
    + rect(430, 90, 330, 140, '#fff', 40) + T(595, 140, 'force x distance', 't') + T(595, 190, '3 x 2 = 2 x 3', 't')
    + T(400, 550, 'Not a mirror image, but force x distance is the same on both sides.', 's'))
U = 'sci.gravity.weight-and-mass.L5'
def spring(x, y0, y1): 
    n, h = 6, (y1 - y0) / 6
    return line([(x, y0)] + [(x + (8 if k % 2 else -8), y0 + h * (k + .5)) for k in range(n)] + [(x, y1)], 3)
cols_x = [100 + k * 70 for k in range(9)]
def lattice():
    b = ''
    for cx in cols_x:
        sq = 1 if 320 <= cx <= 480 else 0
        ys = [270 + k * (66 - 7 * sq) for k in range(5)]
        for k in range(4): b += spring(cx, ys[k] + 15, ys[k + 1] - 15)
        for y in ys: b += circ(cx, y, 15, '#9b6bc9')
    return b
put(U, 'expl.5', title('Under the tumbler, atoms are squeezed') + rect(60, 195, 680, 36, '#a9794a', 3) + poly([(320, 80), (480, 80), (465, 195), (335, 195)], '#d7ecf7') + T(400, 150, 'tumbler', 's')
    + lattice() + T(400, 590, 'springs squeeze a little, and push back up', 's'))
U = 'sci.light.colour.L5'
def seesaw(x, y, l, r, tilt):
    return f'<g transform="translate({x} {y}) rotate({tilt})"><rect class="o" x="-110" y="-10" width="220" height="14" fill="#e9c27a"/>' + '</g>' + poly([(x, y + 4), (x - 24, y + 50), (x + 24, y + 50)], GREY) + T(x - 130, y - 20, l, 's') + T(x + 130, y - 20, r, 's')
def cone(x, y, f, lab): return poly([(x, y - 50), (x - 30, y + 36), (x + 30, y + 36)], f) + T(x + 60, y + 6, lab, 's', 'start')
put(U, 'expl.2', title('Three cones, then two see-saws')
    + cone(100, 160, '#e8593b', 'long') + cone(100, 300, '#7ab648', 'middle') + cone(100, 440, '#4aa3df', 'short')
    + seesaw(560, 190, 'red', 'green', -6) + seesaw(560, 400, 'blue', 'yellow', 6)
    + car(190, 165, 400, 192, INK, 4) + car(190, 295, 400, 196, INK, 4) + car(190, 440, 400, 412, INK, 4) + car(190, 170, 400, 392, INK, 3, True) + car(190, 300, 400, 405, INK, 3, True)
    + T(400, 560, 'The brain compares the cones: red against green, blue against yellow.', 's'))
def bell(mu, sg, h=240, base=430): return [(x, base - h * math.exp(-((x - mu) / sg) ** 2 / 2)) for x in range(80, 721, 8)]
put(U, 'expl.16', title('A fourth kind of cone, between two others?') + axes(70, 430, 740, 150)
    + wl(bell(420, 42), BLUE, 6) + wl(bell(510, 46), GREEN, 6) + wl(bell(610, 48), RED, 6) + dashed(bell(562, 40, 210), GREY, 6)
    + '<defs><linearGradient id="sp" x1="0" x2="1"><stop offset="0" stop-color="#6b4acb"/><stop offset=".25" stop-color="#2a5db0"/><stop offset=".45" stop-color="#3cb043"/><stop offset=".65" stop-color="#f6c744"/><stop offset="1" stop-color="#e8593b"/></linearGradient></defs>'
    + rect(80, 460, 640, 30, 'url(#sp)', 4) + T(400, 530, 'colour of light, short to long wavelength', 's') + T(420, 175, 'short', 's') + T(510, 175, 'middle', 's') + T(610, 175, 'long', 's') + T(562, 215, '?', 't') + T(690, 130, 'dotted: a fourth kind?', 's', 'end'))
U = 'sci.habitats.lands-and-lives.L5'
def fan(x, y): return rect(x - 8, y, 16, 90, GREY, 3) + ''.join(f'<g transform="translate({x} {y}) rotate({a})"><ellipse class="o" cx="0" cy="-40" rx="14" ry="36" fill="#bfe3f5"/></g>' for a in (0, 120, 240)) + circ(x, y, 12, GREY)
put(U, 'expl.14', title('Tall and thin falls, short and wide stands')
    + ground(480) + rect(90, 160, 70, 320, '#fff', 4) + ''.join(thin(90, 160 + k * 53, 160, 160 + k * 53, GREY, 2) for k in range(1, 6)) + T(125, 530, 'still air:', 's') + T(125, 555, 'it stands', 's')
    + f'<g transform="translate(470 480) rotate(-72)"><rect class="o" x="0" y="-70" width="320" height="70" fill="#fff"/></g>' + rect(560, 380, 150, 100, '#fff', 4) + ''.join(thin(560, 380 + k * 25, 710, 380 + k * 25, GREY, 2) for k in range(1, 4))
    + fan(330, 300) + ''.join(car(370, 250 + k * 40, 440, 250 + k * 40, BLUE, 5) for k in range(3)) + T(520, 530, 'fan: the tall one falls,', 's') + T(520, 555, 'the wide one stands', 's'))
def house(x, y): return rect(x - 22, y, 44, 34, '#f2d9a8', 2) + poly([(x - 28, y), (x, y - 22), (x + 28, y)], RED)
def waves(x0, x1, y): return ''.join(car(x, y, x, y + 55, BLUE, 5) for x in range(x0, x1, 60))
put(U, 'expl.16', title('Villages seen from above')
    + rect(-10, 80, 820, 130, '#8fc9ee', 0) + rect(-10, 210, 820, 110, '#f2d9a8', 0) + rect(-10, 320, 820, 280, '#cfe3a0', 0) + thin(400, 80, 400, 600, INK, 3)
    + waves(60, 380, 110) + waves(440, 780, 110) + ''.join(circ(40 + k * 62, 250 + (k % 2) * 30, 28, '#3f9a4a') for k in range(6)) + car(560, 215, 560, 330, BLUE, 7)
    + ''.join(house(70 + k * 90, 430) for k in range(4)) + ''.join(house(450 + k * 90, 430) for k in range(4)) + T(200, 395, 'mangrove belt', 't') + T(600, 395, 'bare beach', 't')
    + T(200, 520, 'waves lose their force', 's') + T(200, 548, 'in the trees', 's') + T(600, 520, 'waves reach the houses', 's'))
U = 'sci.habitats.where-life-lives.L5'
floor = 'M0,560 L0,330 L60,200 L120,330 L190,350 L260,260 L330,170 L400,260 L450,300 L500,500 L560,540 L610,500 L650,300 L720,150 L790,300 L800,560Z'
put(U, 'expl.7', title('Sea floor between islands') + rect(0, 190, 800, 410, '#8fc9ee', 0) + rect(0, 80, 800, 110, '#d8f0ff', 0) + dashed([(0, 190), (800, 190)], BLUE, 4) + dashed([(0, 280), (800, 280)], INK, 4)
    + path(floor, '#a9794a') + path('M0,330 L60,200 L120,330Z', '#7ab648', 0) + path('M260,260 L330,170 L400,260Z', '#7ab648', 0) + path('M650,300 L720,150 L790,300Z', '#7ab648', 0)
    + T(60, 170, 'island 1', 's') + T(330, 140, 'island 2', 's') + T(720, 120, 'island 3', 's') + T(190, 390, 'shallow shelf', 's') + T(555, 420, 'deep trench', 's')
    + T(540, 180, 'sea now', 's') + T(540, 270, 'sea in the ice age', 's') + T(400, 585, 'Over the shallow shelf, land animals could walk when the sea was low.', 's'))
U = 'sci.forces.flight.L5'
def bird(x, y, k):
    return (poly([(x - 10 * k, y), (x - 70 * k, y - 80 * k), (x + 30 * k, y - 80 * k), (x + 50 * k, y)], '#8fd37a') + el(x, y + 4 * k, 55 * k, 24 * k, '#4aa3df') + circ(x + 58 * k, y - 8 * k, 16 * k, '#4aa3df')
            + poly([(x + 72 * k, y - 10 * k), (x + 94 * k, y - 4 * k), (x + 72 * k, y)], YEL) + poly([(x - 55 * k, y + 4 * k), (x - 100 * k, y - 6 * k), (x - 100 * k, y + 22 * k)], '#2a5db0') + dot(x + 62 * k, y - 11 * k, 3 * k))
put(U, 'expl.15', title('Twice as long: 4 times the wing, 8 times the weight')
    + bird(150, 380, 1) + bird(500, 380, 1.8) + thin(50, 440, 250, 440, INK, 4) + T(150, 470, 'length 1', 's') + thin(320, 510, 680, 510, INK, 4) + T(500, 545, 'length 2', 's')
    + T(150, 250, 'wing area 1', 's') + T(150, 500, 'weight 1', 's') + T(500, 150, 'wing area 4', 't') + T(500, 590, 'weight 8', 't'))
U = 'sci.forces.four-forces.L5'
def lump(cx, cy, r, jag, seed):
    rnd = random.Random(seed)
    return poly([pol(cx, cy, r * (1 + jag * (rnd.random() - .5) * 2), 360 * k / 14) for k in range(14)], '#a49a8c')
put(U, 'expl.5', title('Big bodies pull themselves round')
    + lump(130, 300, 60, .35, 4) + lump(330, 300, 90, .18, 7) + circ(630, 300, 130, '#a49a8c') + dashed([(485, 130), (485, 480)], RED, 4)
    + T(130, 440, 'small rock', 's') + T(130, 468, 'lumpy', 's') + T(330, 440, 'bigger rock', 's') + T(330, 468, 'still lumpy', 's') + T(630, 480, 'a world', 's') + T(630, 508, 'round', 's')
    + T(485, 105, 'a few hundred kilometres', 's') + T(400, 570, 'Past this size, gravity pulls everything towards the centre.', 's'))
U = 'sci.forces.normal-force.L5'
def tallbook(px, py, th, col='#4aa3df'): return f'<g transform="translate({px} {py}) rotate({th})"><rect class="o" x="-80" y="-200" width="80" height="200" fill="{col}"/><rect x="-66" y="-180" width="52" height="8" fill="#fff6e0"/></g>'
def cog(px, py, th): a = math.radians(th); return px + (-40) * math.cos(a) - (-100) * math.sin(a), py + (-40) * math.sin(a) + (-100) * math.cos(a)
st3 = ''
for i, (th, lab) in enumerate(((0, 'upright'), (12, 'leaning'), (30, 'tipping'))):
    px = 250 + i * 250 if i else 190
    px = (190, 420, 660)[i]
    gx, gy = cog(px, 440, th)
    st3 += tallbook(px, 440, th) + circ(gx, gy, 7, RED) + dashed([(gx, gy), (gx, 440)], RED, 3) + T(px - 40, 160, lab, 't')
    st3 += car(round(px - 40), 520, round(px - 40), 448, GREEN, 6) if i == 0 else car(px, 520, px, 448, GREEN, 6)
put(U, 'expl.14', title('When does a tall book tip?') + ground(440) + st3 + T(400, 555, 'green arrow: the ground pushes up (normal force)', 's') + T(400, 585, 'It tips once the red line from its centre falls outside the base.', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

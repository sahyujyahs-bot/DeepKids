"""Code-drawn pictures for Science L4 units (energy, environment, evolution, food, electricity).
python3 app/build/drawings_py/l45_h515.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WHITE, DGREEN, TAN = '#ffffff', '#3b7a2c', '#e6d3a3'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def cloud(x, y, s=1): return sc(el(0, 0, 60, 28, WHITE) + el(-30, -14, 30, 24, WHITE) + el(18, -20, 34, 26, WHITE), x, y, s)
def tree(x, y, s=1, f=GREEN): return sc(rect(-10, 0, 20, 70, BROWN, 3) + circ(0, -20, 50, f) + circ(-30, 10, 34, f) + circ(30, 10, 34, f), x, y, s)
def paper(x, y, w, h, rot=0, f='#fffdf5'): return f'<g transform="rotate({rot} {x+w/2} {y+h/2})">{rect(x, y, w, h, f, 3)}</g>'
def pencil(x, y, rot=0, s=1):
    return sc(f'<g transform="rotate({rot})">' + rect(-60, -8, 100, 16, YEL, 2) + poly([(40, -8), (62, 0), (40, 8)], '#f0d3a0') + poly([(55, -3), (62, 0), (55, 3)], INK) + rect(-70, -8, 12, 16, PINK, 3) + '</g>', x, y, s)
def cow(x, y, s=1, f='#f2f2f2', sp='#3a3a3a'):
    b = rect(-45, -25, 90, 50, f, 20) + el(-20, -5, 14, 10, sp) + el(15, 8, 12, 9, sp)
    for dx in (-32, -14, 14, 32): b += rect(dx - 5, 22, 10, 30, f, 3)
    b += el(58, -22, 24, 18, f) + el(70, -14, 11, 9, PINK) + poly([(50, -38), (46, -52), (58, -40)], f) + dot(60, -26, 3) + line([(-45, -10), (-62, 15)], 4)
    return sc(b, x, y, s)
def goat(x, y, s=1, f='#d9c3a0'):
    b = rect(-34, -20, 68, 36, f, 16)
    for dx in (-24, -8, 14, 28): b += rect(dx - 4, 14, 8, 28, f, 3)
    b += el(44, -26, 16, 14, f) + poly([(40, -38), (36, -56), (48, -40)], '#8b6a4a') + dot(48, -28, 3) + el(52, -18, 5, 6, '#8b6a4a')
    return sc(b, x, y, s)
def flask_bottle(x, y, s=1, f=BLUE):
    return sc(rect(-18, -50, 36, 20, WHITE, 4) + path('M-18,-30 L-34,-10 L-34,50 Q-34,60 -24,60 L24,60 Q34,60 34,50 L34,-10 L18,-30Z', '#eaf6fb') + rect(-30, 0, 60, 54, f, 6), x, y, s)
E1, E2, E3 = 'sci.energy.energy-around-us.L4', 'sci.energy.engines-and-fridges.L4', 'sci.energy.heat.L4'
E4, E5, E6 = 'sci.energy.sources-and-saving.L4', 'sci.energy.transfers.L4', 'sci.energy.stored-energy.L4'
V1, V2, V3, V4 = 'sci.environment.caring.L4', 'sci.environment.conservation.L4', 'sci.environment.pollution.L4', 'sci.evolution.fossils-and-extinction.L4'
H1, H2, H3, H4 = 'sci.evolution.family-tree-of-life.L4', 'sci.evolution.human-origins.L4', 'sci.evolution.inheritance.L4', 'sci.evolution.natural-selection.L4'
F1, F2, F3, F4 = 'sci.food.balanced-diet.L4', 'sci.food.nutrients.L4', 'sci.food.where-food-comes-from.L4', 'sci.evolution.story-of-life.L4'

def iron(): 
    return (path('M0,70 L190,70 Q175,22 120,12 L30,12 Q0,22 0,70Z', '#e8593b') + path('M40,12 Q60,-40 125,-22 L118,12', '#c9ced8')
        + rect(-8, 70, 206, 20, '#c9ced8', 4) + line([(40, 50), (120, 50)], 3))
def plug(x, y):
    return rect(x, y - 22, 44, 44, '#2a2f45', 8) + rect(x + 44, y - 14, 20, 7, '#c9ced8', 2) + rect(x + 44, y + 7, 20, 7, '#c9ced8', 2)
def clock(x, y, r, frac):
    a = frac * 360; x1, y1 = pol(x, y, r, a)
    return circ(x, y, r, WHITE) + f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if a>180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + thin(x, y, x1, y1, INK, 4) + thin(x, y, x, y - r * .6, INK, 4)

# ---- energy-around-us
put(E1, 'term.7', title('1 UNIT')
    + sc(iron(), 60, 250, 1.0) + path('M60,300 Q10,300 30,350 Q50,380 20,420', 'none', 4) + sc(plug(0, 0), 4, 430, 1).replace('<g', '<g', 1)
    + clock(450, 300, 70, 1.0) + T(450, 410, '1 hour', 's')
    + rect(560, 180, 200, 270, WHITE, 6) + T(660, 225, 'BILL', 't') + thin(580, 245, 740, 245, GREY, 3) + thin(580, 275, 700, 275, GREY, 3) + thin(580, 305, 720, 305, GREY, 3)
    + f'<ellipse cx="660" cy="375" rx="68" ry="30" fill="none" stroke="{RED}" stroke-width="6"/>' + T(660, 385, 'UNIT', 't')
    + arrow(525, 300, 560, 340) + thin(260, 330, 370, 300, INK, 4) + arrow(360, 300, 372, 300))
put(E1, 'term.8', rect(0, 0, 800, 600, '#efe3c8', 0) + rect(0, 470, 800, 130, '#d8c9a0', 0)
    + thin(400, 0, 400, 130, INK, 8) + rect(250, 130, 300, 280, WHITE, 14) + rect(290, 170, 220, 80, '#2a2f45', 8) + T(400, 225, '0 4 2 7', 't').replace('class="t"', 'class="t" style="fill:#7ae27a;stroke:none"')
    + circ(400, 330, 22, RED)
    + ''.join(f'<circle cx="400" cy="330" r="{r}" fill="none" stroke="{RED}" stroke-width="4" opacity="{o}"/>' for r, o in ((38, .6), (54, .4), (70, .25)))
    + rect(310, 400, 180, 14, '#c9ced8', 3) + T(400, 520, 'ENERGY METER', 't'))
put(E2, 'term.41', title('Inside a ceiling fan')
    + thin(400, 70, 400, 140, INK, 8) + rect(360, 130, 80, 20, '#c9ced8', 4)
    + rect(180, 150, 440, 200, STEEL, 40) + rect(210, 175, 380, 150, '#f6efe0', 24)
    + rect(222, 205, 80, 90, RED, 6) + T(262, 258, 'N', 't') + rect(498, 205, 80, 90, BLUE, 6) + T(538, 258, 'S', 't')
    + rect(340, 195, 120, 110, '#d9822b', 10)
    + ''.join(thin(346, 205 + k * 18, 454, 205 + k * 18, '#7a3f10', 6) for k in range(6))
    + path('M200,350 L90,440 L150,480 L260,350Z', '#5ea8d6') + path('M600,350 L710,440 L650,480 L540,350Z', '#5ea8d6')
    + thin(400, 195, 400, 140, INK, 3)
    + thin(400, 305, 330, 400, INK, 3) + T(300, 430, 'COIL', 't') + thin(262, 205, 250, 130, INK, 3) + T(250, 118, 'MAGNET', 't') + thin(538, 205, 560, 130, INK, 3) + T(570, 118, 'MAGNET', 't')
    + T(400, 560, 'copper wire coil between two magnets', 's'))

# ---- flat-lay objects
def notebook(x, y, w=170, h=220, rot=0, col='#4aa3df'):
    b = rect(0, 0, w, h, col, 6) + rect(14, 14, w - 28, h - 28, '#fffdf5', 3)
    for k in range(7): b += thin(26, 44 + k * 22, w - 26, 44 + k * 22, '#9bbbd6', 2)
    b += ''.join(circ(0, 24 + k * 36, 6, '#fff') for k in range(5))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def clip(x, y, s=1, rot=0, col='#a9aeb8'):
    d = 'M-60,-20 L50,-20 Q70,-20 70,0 Q70,20 50,20 L-40,20 Q-52,20 -52,8 L-52,-8 Q-52,-14 -44,-14 L30,-14'
    return sc(f'<g transform="rotate({rot})">' + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>', x, y, s)
def band(x, y, s=1, col='#e8593b'):
    return sc(f'<ellipse cx="0" cy="0" rx="70" ry="38" fill="none" stroke="{INK}" stroke-width="22"/><ellipse cx="0" cy="0" rx="70" ry="38" fill="none" stroke="{col}" stroke-width="14"/>', x, y, s)
def cup(x, y, s=1, col='#fffdf5', rot=0):
    return sc(f'<g transform="rotate({rot})">' + poly([(-40, -45), (40, -45), (30, 45), (-30, 45)], col) + el(0, -45, 40, 9, '#e9dfc4') + '</g>', x, y, s)
def thread_ball(x, y, s=1, col='#f4f1ea'):
    return sc(circ(0, 0, 36, col) + ''.join(f'<path d="M-30,{k*14-12} Q0,{k*14+4} 30,{k*14-12}" fill="none" stroke="#bfb9a8" stroke-width="3"/>' for k in range(4)), x, y, s)
def label(x, y, s): return T(x, y, s, 's')
def magnifier(x, y, s=1, rot=0):
    return sc(f'<g transform="rotate({rot})">' + rect(-8, 40, 16, 70, '#8b5a2b', 6) + f'<circle class="o" cx="0" cy="0" r="46" fill="#dff2fb" opacity=".9"/>' + circ(0, 0, 46, 'none').replace('fill="none"', 'fill="none"') + '</g>', x, y, s)
def tape(x, y, s=1): return sc(circ(0, 0, 40, '#e9e3cf') + circ(0, 0, 22, CREAM) + poly([(40, 6), (80, 14), (80, 40), (36, 30)], '#f1ecd8'), x, y, s)
def eraser(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-30, -14, 60, 28, PINK, 6) + rect(-30, -14, 22, 28, '#4aa3df', 6) + '</g>'
def ruler(x, y, w=260, rot=0):
    b = rect(0, 0, w, 40, '#f6c744', 4)
    for k in range(0, int(w) - 10, 14): b += thin(10 + k, 0, 10 + k, 14 if k % 28 else 22, INK, 2)
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'
def colpencils(x, y, rot=0, cols=(RED, BLUE, GREEN, YEL, ORG)):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + ''.join(pencil(0, k * 22, 0, 1).replace('fill="#f6c744"', f'fill="{c}"', 1) for k, c in enumerate(cols)) + '</g>'
def scissors(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + poly([(0, 0), (90, -14), (92, -6), (6, 10)], '#c9ced8') + poly([(0, 0), (90, 14), (92, 6), (6, -10)], '#c9ced8') + f'<ellipse class="o" cx="-26" cy="-14" rx="22" ry="14" fill="none" style="stroke:{RED};stroke-width:7"/><ellipse class="o" cx="-26" cy="14" rx="22" ry="14" fill="none" style="stroke:{RED};stroke-width:7"/>' + '</g>'
def bookpic(x, y, w=200, h=150, rot=0, col='#7ab648'):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, w, h, col, 6) + rect(w / 2 - 3, 0, 6, h, '#5d8f35', 0) + rect(14, 14, w / 2 - 24, h - 28, '#fffdf5', 3) + rect(w / 2 + 10, 14, w / 2 - 24, h - 28, '#fffdf5', 3) + '</g>'
def sheet(x, y, w=190, h=250, rot=0, lines=0, f='#fffdf5'):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, w, h, f, 3) + ''.join(thin(18, 40 + k * 24, w - 18, 40 + k * 24, '#9bbbd6', 2) for k in range(lines)) + '</g>'
def beans(x, y, n=10, seed=3):
    b = ''
    for k in range(n): b += el(x + (k % 5) * 26, y + (k // 5) * 24, 9, 6, '#a9794a', (k * 37 + seed) % 180)
    return b
def glue(x, y): return rect(x, y, 44, 80, '#4aa3df', 8) + rect(x + 10, y - 22, 24, 24, '#f2f2f2', 4) + rect(x + 6, y + 24, 32, 28, WHITE, 3)
def phone(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, 80, 150, '#2a2f45', 14) + rect(8, 14, 64, 118, '#8fd0ee', 4) + '</g>'

def flat(uid, key, ttl, items, cols=3):
    """items: (label, drawing function (cx, cy) -> svg). Neat grid, label under each thing."""
    rows = -(-len(items) // cols); cw = 760 / cols; ch = 480 / rows; b = title(ttl)
    for k, (lab, fn) in enumerate(items):
        cx = 20 + (k % cols) * cw + cw / 2; cy = 95 + (k // cols) * ch + ch / 2 - 20
        b += fn(cx, cy) + T(cx, cy + ch / 2 - 4, lab, 's')
    put(uid, key, b)
def at(fn, dx=0, dy=0, *a, **k): return lambda cx, cy: fn(cx + dx, cy + dy, *a, **k)
def two(f1, f2): return lambda cx, cy: f1(cx, cy) + f2(cx, cy)

flat(E3, 'flow.a2', 'Heat from Movement', [
    ('notebook', at(notebook, -70, -85, 140, 175, 0)), ('pencil', at(pencil, 0, 0, -15, 1.7)),
    ('large metal paper clip', at(clip, 0, 0, 1.9, -10)), ('thick rubber band', at(band, 0, 0, 1.5)), ])
flat(E5, 'flow.a4', 'The String Phone', [
    ('two paper cups', two(at(cup, -50, 0, 1.6), at(cup, 60, 10, 1.6, '#fffdf5', 60))), ('cotton thread, 4 m', at(thread_ball, 0, 0, 1.9)),
    ('pointed pencil', at(pencil, 0, 0, -10, 1.7)), ('paper clips', two(at(clip, 0, -20, 1.2, 0), at(clip, 0, 30, 1.2, 10))), ])

def wl_steam(k): return f'<path d="M{k},-60 Q{k+10},-75 {k},-90 Q{k-10},-105 {k},-120" fill="none" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/>'
# ---- energy: sources & saving, transfers
def wheel():
    b = ''
    for k in range(6):
        a = k * 60
        b += f'<g transform="rotate({a})">' + thin(0, 0, 0, -70, INK, 5) + el(0, -88, 12, 20, '#c9ced8') + '</g>'
    return b + circ(0, 0, 40, '#8fd0ee') + rect(-40, -18, 80, 36, '#bfe3f5', 4).replace('<rect', '<rect opacity="0"') + circ(0, 0, 10, INK)
def turbine(x, y, s=1, rot=0):
    b = poly([(-6, 0), (6, 0), (3, -130), (-3, -130)], WHITE)
    b += f'<g transform="translate(0 -130) rotate({rot})">' + ''.join(f'<g transform="rotate({a})">' + poly([(-5, 0), (5, 0), (2, -70), (-2, -70)], WHITE) + '</g>' for a in (0, 120, 240)) + circ(0, 0, 7, '#c9ced8') + '</g>'
    return sc(b, x, y, s)
put(E4, 'summary', title('Moving water lifts the clips')
    + path('M250,70 L250,125 L300,125', 'none', 8) + f'<path d="M305,130 Q306,200 300,262" stroke="{BLUE}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    + sc(wheel(), 300, 360, 1.1) + thin(300, 360, 560, 360, INK, 6) + circ(560, 360, 20, '#c9ced8')
    + thin(578, 362, 578, 470, INK, 3) + ''.join(clip(578, 478 + k * 30, .38, 90) for k in range(3))
    + ''.join(drop(250 + k * 36, 515 + (k % 2) * 20, .5) for k in range(4))
    + sc(sun(0, 0, 24), 90, 110, 1.2) + turbine(710, 200, .9, 20)
    + sc(path('M-50,-20 L50,-20 L60,30 L-60,30Z', '#c9ced8') + rect(-60, 30, 120, 12, '#9aa0ac', 2) + f'<path d="M-52,-14 L52,-14 L54,0 L-54,0Z" fill="{BLUE}" stroke="{INK}" stroke-width="3"/>', 100, 470, 1.1)
    + sc(el(0, 0, 44, 28, '#2a2a2a') + el(22, -14, 18, 12, '#555') + el(-24, 4, 12, 8, '#444'), 700, 500, 1.1)
    + T(90, 175, 'Sun', 's') + T(710, 235, 'wind', 's') + T(100, 540, 'dam', 's') + T(700, 555, 'coal', 's')
    + T(300, 585, 'bottle wheel and spoons', 's'))
put(E4, 'term.45', title('MASS')
    + rect(160, 470, 480, 70, '#8fd0ee', 20) + rect(200, 100, 400, 370, '#e9e3cf', 18) + circ(400, 180, 72, WHITE)
    + ''.join(thin(*pol(400, 180, 56, a), *pol(400, 180, 66, a), INK, 3) for a in range(-120, 125, 30)) + T(400, 135, '1', 't')
    + thin(400, 180, *pol(400, 180, 50, 0), RED, 7) + circ(400, 180, 8, RED)
    + rect(230, 380, 340, 24, '#c9ced8', 6) + rect(310, 270, 180, 110, '#f6efe0', 8) + rect(310, 270, 180, 26, '#e8593b', 4) + T(400, 350, '1 kg', 't'))
put(E5, 'term.3', title('Six forms of energy')
    + sc(circ(0, 0, 40, BLUE) + ''.join(thin(-80 - k * 18, -14 + k * 14, -56 - k * 18, -14 + k * 14, GREY, 4) for k in range(3)), 150, 170, 1) + T(130, 260, 'MOVEMENT', 's')
    + sc(cup(0, 0, 1.0, '#e8593b') + ''.join(wl_steam(k) for k in (-20, 0, 20)), 400, 190, 1) + T(400, 260, 'HEAT', 's')
    + sc(circ(0, -20, 38, '#ffd84a') + rect(-14, 14, 28, 22, STEEL, 4) + ''.join(thin(*pol(0, -20, 50, a), *pol(0, -20, 70, a), '#f2a516', 5) for a in range(-100, 101, 40)), 650, 190, 1) + T(650, 260, 'LIGHT', 's')
    + sc(path('M-34,30 Q-34,-30 0,-34 Q34,-30 34,30Z', '#f2c14e') + circ(0, 36, 9, INK) + ''.join(f'<path d="M{44+k*14},-10 Q{54+k*14},0 {44+k*14},10" fill="none" stroke="{INK}" stroke-width="4"/>' for k in range(2)), 150, 430, 1) + T(150, 520, 'SOUND', 's')
    + sc(plug(-40, 0) + path('M-40,0 Q-120,0 -110,40', 'none', 5), 420, 430, 1) + T(400, 520, 'ELECTRICAL', 's')
    + sc(thin(-40, 0, -20, 0, INK, 0) + path('M-50,-30 Q0,10 50,-30', 'none', 8, '#e8593b') + rect(-58, -48, 14, 70, '#8b5a2b', 3) + rect(44, -48, 14, 70, '#8b5a2b', 3), 650, 450, 1) + T(650, 520, 'STORED', 's'))

# ---- environment
def tag(x, y, f): return circ(x, y, 6, f)
def litter(x, y, k=0):
    return [rect(x - 16, y - 10, 32, 20, '#e8593b', 3), cup(x, y, .35, '#fffdf5', 30 * k), poly([(x - 14, y), (x, y - 12), (x + 14, y), (x, y + 12)], '#8fd0ee')][k % 3]
put(V1, 'term.1', title('COMMONS') + path('M-10,300 Q200,200 400,290 Q600,210 810,290 L810,610 L-10,610Z', '#8fc46a') + path('M-10,330 Q250,260 500,320 Q650,290 810,330 L810,610 L-10,610Z', '#a8d27c')
    + tree(120, 215, .9) + tree(690, 225, .8) + ''.join(f'<g>{sc(f"<circle cx=0 cy=0 r=0/>", 0, 0)}</g>' for _ in range(0))
    + cow(200, 450, 1.1) + cow(430, 500, 1.1, '#e0b080', '#6b3f1f') + cow(610, 440, 1.0, '#f2f2f2', '#6b3f1f') + goat(330, 420, 1.0) + goat(520, 390, .9, '#b9a58a') + goat(120, 520, 1.0, '#f2f2f2')
    + tag(256, 430, RED) + tag(486, 478, BLUE) + tag(666, 420, GREEN) + tag(380, 397, RED) + tag(572, 367, BLUE) + tag(172, 497, GREEN)
    + T(400, 590, 'string tags: one colour for each family', 's'))
put(V1, 'term.3', title('GOMALA') + rect(-10, 0, 820, 300, '#ffe2a8', 0) + sc(sun(0, 0, 40), 640, 250, 1) + path('M-10,300 L810,300 L810,610 L-10,610Z', '#b9d78a')
    + path('M-10,520 Q300,360 560,330 Q700,320 810,310 L810,420 Q600,430 400,520 Q250,600 -10,610Z', '#d8b878')
    + tree(710, 190, 1.1) + ''.join(f'<ellipse cx="{x-70}" cy="{y+50}" rx="70" ry="9" fill="#00000026"/>' for x, y in ((470, 380), (360, 420), (250, 470)))
    + goat(560, 360, .7, '#d9c3a0') + cow(470, 380, .9, '#e0b080', '#6b3f1f') + goat(390, 410, 1.0, '#b9a58a') + cow(300, 440, 1.1) + goat(200, 490, 1.1, '#f2f2f2') + cow(110, 520, 1.2, '#f2f2f2', '#6b3f1f')
    + T(300, 100, 'morning, off to the grazing land', 's'))
put(V1, 'term.37', title('SOURCE') + rect(-10, 450, 820, 160, '#d8c9a0', 0) + rect(230, 180, 330, 250, '#e8b04a', 6) + rect(230, 120, 330, 60, '#e8593b', 4) + ''.join(poly([(230 + k * 55, 180), (285 + k * 55, 180), (257 + k * 55, 210)], WHITE) for k in range(0, 6, 2))
    + rect(250, 330, 290, 110, '#a9794a', 4) + rect(280, 270, 80, 60, '#c9ced8', 6) + path('M360,290 Q395,280 380,310', 'none', 6) + el(420, 300, 24, 30, '#8f8f98') + ''.join(wl_steam(420 + k) for k in (0,)).replace('M0,', 'M')
    + ''.join(litter(120 + k * 70, 500 + (k % 3) * 25, k) for k in range(8)) + ''.join(litter(640 + k * 40, 520 + (k % 2) * 30, k + 1) for k in range(3))
    + arrow(400, 445, 400, 480) + T(400, 590, 'no bin anywhere', 's') + T(650, 150, '', 's'))
put(V1, 'term.43', title('TAKE BACK') + rect(30, 120, 330, 330, '#d9b07a', 6) + thin(30, 270, 360, 270, INK, 6)
    + ''.join(flask_bottle(80 + k * 62, 215 + 0, .7, [BLUE, GREEN, YEL, RED, ORG][k]) for k in range(5)) + ''.join(flask_bottle(80 + k * 62, 365, .7, [YEL, RED, BLUE, ORG, GREEN][k]) for k in range(5))
    + rect(420, 280, 130, 130, '#c9a066', 6) + ''.join(rect(430 + k * 38, 262, 34, 22, '#e8593b' if k % 2 else '#4aa3df', 3) for k in range(3)) + T(485, 440, 'packaging', 's')
    + arrow(560, 350, 610, 350) + rect(620, 300, 130, 70, '#6bb5e0', 8) + circ(650, 385, 20, '#2a2f45') + circ(720, 385, 20, '#2a2f45') + thin(750, 300, 790, 270, INK, 6) + T(690, 440, 'cart', 's')
    + T(195, 485, 'refillable bottles', 's'))
put(V2, 'term.9', rect(0, 0, 800, 600, '#3a3a58', 0)
    + rect(130, 60, 540, 390, '#e9dfc4', 14) + rect(155, 85, 490, 340, '#c9e2f0', 8)
    + path('M330,400 L310,425 M370,400 L380,425', 'none', 7, '#e0a030')
    + el(380, 320, 130, 95, '#8f8f98') + path('M255,300 Q215,250 265,225 Q290,260 300,290Z', '#6b6b73') + path('M455,360 Q505,430 460,400', '#a9aeb8')
    + circ(480, 215, 52, '#8f8f98') + path('M520,200 Q585,190 590,235 Q585,262 560,258 Q575,240 545,232 Q525,230 522,215Z', '#e0b040')
    + circ(497, 205, 11, WHITE) + dot(500, 206, 5) + path('M470,265 Q430,330 380,330 Q420,300 455,255Z', '#a9aeb8')
    + path('M255,330 Q215,320 205,350 Q235,340 250,350', 'none', 5, '#b8c0cc') + path('M250,320 Q200,300 195,330', 'none', 5, '#b8c0cc')
    + rect(250, 475, 300, 80, '#fffdf5', 6) + T(400, 526, 'GONE FOR EVER', 't'))
put(V3, 'term.5', title('RUNOFF') + rect(-10, 0, 820, 250, '#c9d3dc', 0) + ''.join(thin(40 + k * 60, 80 + (k % 3) * 25, 24 + k * 60, 125 + (k % 3) * 25, BLUE, 4) for k in range(14))
    + cloud(180, 80, 1.4).replace('#ffffff', '#b8c2cc') + cloud(580, 90, 1.5).replace('#ffffff', '#b8c2cc')
    + path('M-10,250 L810,250 L810,400 L-10,400Z', '#6b6b73') + thin(-10, 325, 810, 325, YEL, 4)
    + path('M-10,400 L810,400 L810,610 L-10,610Z', '#d8c9a0') + rect(-10, 410, 640, 58, '#9a6b3a', 20)
    + el(140, 440, 34, 16, '#6aaa4a', 20) + el(300, 448, 30, 15, '#6aaa4a', -15) + rect(430, 430, 42, 26, '#8fd0ee', 4) + el(560, 440, 52, 14, '#4aa3df') + el(550, 440, 34, 8, '#e8593b') + el(575, 442, 18, 5, '#f6c744')
    + rect(630, 400, 150, 90, '#2a2f45', 8) + ''.join(thin(655 + k * 30, 412, 655 + k * 30, 478, '#8f8f98', 6) for k in range(4))
    + arrow(90, 540, 600, 540) + T(350, 580, 'rain carries it all to the drain', 's'))
put(V3, 'term.9', rect(-10, 330, 820, 290, '#6b4a2e', 0) + thin(400, 90, 400, 600, INK, 4)
    + path('M60,400 Q120,330 230,340 Q330,355 360,410 Q260,450 150,440 Q80,430 60,400Z', '#5a3d25')
    + path('M60,400 Q100,350 180,342 Q230,370 200,410 Q130,430 60,400Z', '#e8d03c') + path('M95,380 Q130,365 160,360', 'none', 4, '#8b6a2e')
    + ''.join(dot(240 + k * 22, 395 + (k % 2) * 14, 5, '#3a2616') for k in range(5)) + path('M200,410 Q250,380 330,420', 'none', 5, '#8b6a2e')
    + path('M470,420 Q500,340 600,330 Q700,340 730,420 Q620,460 470,420Z', '#e8f4fa', None, None, 'opacity=".9"') + path('M530,380 Q600,360 680,385', 'none', 3, '#8fb0c8') + path('M520,405 Q600,385 700,410', 'none', 3, '#8fb0c8')
    + T(200, 500, 'BANANA PEEL', 't') + T(600, 500, 'PLASTIC', 't') + T(200, 200, 'rotting into the soil', 's') + T(600, 200, 'whole, unchanged', 's'))

# ---- fossils & deep time
def sauropod(x, y, s=1, f='#7ab648'):
    b = el(0, 0, 110, 55, f) + path('M80,-20 Q140,-60 130,-150 L150,-155 Q165,-150 150,-140 Q160,-60 110,10Z', f) + el(158, -152, 22, 13, f) + dot(166, -156, 4)
    b += path('M-100,-10 Q-170,10 -190,50 Q-130,20 -90,30Z', f) + ''.join(rect(dx - 14, 30, 28, 62, f, 8) for dx in (-70, -30, 40, 80)) + ''.join(el(dx, -10, 12, 8, '#5a9a3a') for dx in (-40, 0, 40))
    return sc(b, x, y, s)
def fern_tree(x, y, s=1):
    b = rect(-9, -150, 18, 170, '#8b5a2b', 4)
    for a in range(-70, 80, 28): b += f'<g transform="translate(0 -150) rotate({a})">' + path('M0,0 Q10,-60 0,-110 Q-10,-60 0,0Z', '#3b9a3c') + thin(0, 0, 0, -105, INK, 2) + '</g>'
    return sc(b, x, y, s)
def plesiosaur(x, y, s=1):
    f = '#5aa6a0'
    b = el(0, 0, 100, 42, f) + path('M80,-10 Q150,-40 140,-110 L160,-112 Q165,-60 110,10Z', f) + el(152, -115, 24, 12, f, -10) + dot(160, -118, 4)
    b += path('M-90,0 L-150,20 L-90,18Z', f) + poly([(30, 30), (90, 80), (110, 60), (60, 24)], '#3f8a86') + poly([(-60, 30), (-110, 70), (-85, 82), (-40, 36)], '#3f8a86') + poly([(40, -30), (80, -70), (60, -76), (20, -36)], '#3f8a86') + poly([(-50, -30), (-90, -66), (-70, -74), (-30, -36)], '#3f8a86')
    return sc(b, x, y, s)
def pterosaur(x, y, s=1):
    b = poly([(-10, -5), (-150, -90), (-120, -20), (-60, 20), (-10, 25)], '#d9822b') + poly([(-10, -5), (110, -110), (80, -40), (40, 15), (10, 25)], '#d9822b')
    b += thin(-10, -5, -150, -90, INK, 5) + thin(-10, -5, 110, -110, INK, 5)
    b += el(0, 18, 36, 18, '#b86a1f') + path('M30,10 Q80,-5 120,20 L128,30 L90,28 Q60,34 30,28Z', '#b86a1f') + path('M90,2 L102,-26 L110,8Z', '#e8593b') + dot(86, 14, 3, WHITE)
    b += thin(-30, 30, -60, 70, INK, 5)
    return sc(b, x, y, s)
def mammoth(x, y, s=1):
    f = '#8b5a3a'
    b = el(0, 0, 100, 70, f) + circ(-90, -20, 52, f) + path('M-110,0 Q-150,60 -120,100 Q-130,40 -90,10Z', f) + path('M-130,10 Q-170,30 -150,0Z', '#f6efe0')
    b += ''.join(rect(dx - 16, 40, 32, 70, '#6b3f1f', 8) for dx in (-60, -15, 50, 85)) + path('M-120,-20 Q-170,10 -150,50', 'none', 8, '#f6efe0') + dot(-100, -30, 5) + path('M60,-60 Q100,-50 100,-20 L90,0Z', '#6b3f1f')
    return sc(b, x, y, s)
def pigeon(x, y, s=1, f='#8f8f98'):
    b = el(0, 0, 38, 28, f) + circ(34, -24, 16, f) + poly([(48, -26), (62, -22), (48, -18)], '#e0a030') + dot(38, -28, 3, INK) + poly([(-30, 0), (-70, 14), (-62, -6)], '#6b6b73') + el(-6, 2, 20, 12, '#a9aeb8', 20) + thin(0, 26, 0, 44, '#e8593b', 4) + thin(12, 26, 12, 44, '#e8593b', 4)
    b += path('M20,-14 Q34,-4 22,-2', 'none', 5, '#5ea8a0')
    return sc(b, x, y, s)
def feathered(x, y, s=1):
    f = '#c0482b'
    b = el(0, 0, 60, 38, f) + path('M50,-20 Q90,-60 100,-90 L125,-85 Q110,-30 70,-5Z', f) + el(112, -95, 24, 14, f, -15) + poly([(124, -96), (146, -90), (124, -84)], '#e0a030') + dot(116, -100, 4, INK)
    b += path('M-55,0 Q-110,-5 -160,20 Q-110,30 -50,22Z', f) + ''.join(thin(-60 - k * 24, 8 + k % 2 * 4, -75 - k * 24, 24, '#f6efe0', 4) for k in range(5)) + rect(-20, 30, 12, 50, '#8b3a20', 4) + rect(15, 30, 12, 50, '#8b3a20', 4)
    return sc(b, x, y, s)
def strip(y, h=60, parts=()):
    b = ''; x = 40
    for w, c, lab in parts:
        b += rect(x, y, w, h, c, 0) + (T(x + w / 2, y + h / 2 + 8, lab, 's') if lab else ''); x += w
    return b
put(V4, 'term.23', title('ERAS') + strip(250, 70, [(310, '#d9b36a', 'Palaeozoic'), (200, '#7ab648', 'Mesozoic'), (230, '#6bb5e0', 'Cenozoic')]).replace('<rect class="o"', '<rect class="o"', 0)
    + sc(el(0, 0, 40, 22, '#a9794a') + ''.join(thin(-30 + k * 12, -14, -30 + k * 12, 14, INK, 3) for k in range(6)), 190, 180, 1.0)
    + sc(sauropod(0, 0, .35), 520, 190, 1) + sc(mammoth(0, 0, .5), 680, 170, 1)
    + T(190, 360, 'oldest', 's') + T(680, 360, 'newest', 's') + thin(40, 330, 760, 330, INK, 4) + arrow(300, 400, 500, 400) + T(400, 440, 'time', 's'))
put(V4, 'term.25', title('MESOZOIC') + rect(-10, 380, 820, 230, '#8b6a3a', 0) + path('M-10,360 Q400,330 810,360 L810,420 L-10,420Z', '#6b9a4a') + fern_tree(650, 380, 1.4) + fern_tree(110, 380, 1.0)
    + sauropod(380, 300, 1.0) + strip(510, 50, [(170, '#d9b36a', ''), (230, '#7ab648', ''), (320, '#6bb5e0', '')]).replace('class="o"', 'class="o" opacity=".9"') + thin(400, 480, 400, 510, INK, 5) + arrow(400, 478, 400, 508))
put(V4, 'term.26', title('CENOZOIC') + strip(300, 70, [(250, '#d9b36a', ''), (170, '#7ab648', ''), (300, '#6bb5e0', '')]) + ''.join(thin(40 + k * 36, 300, 40 + k * 36, 318 if k % 2 else 330, INK, 2) for k in range(21))
    + mammoth(500, 190, .7) + pigeon(680, 240, 1.2) + thin(760, 280, 760, 380, RED, 5) + T(700, 420, 'present', 's') + T(260, 420, 'time passes ->', 's'))
put(V4, 'term.30', title('PLESIOSAUR') + rect(0, 120, 800, 480, '#6bb5e0', 0) + rect(0, 120, 800, 480, '#4aa3df', 0).replace('class="o"', 'opacity=".4"') + plesiosaur(400, 330, 1.35)
    + ''.join(f'<g transform="translate({x} {y})">{el(0, 0, 18, 8, "#f6c744")}{poly([(-18, 0), (-30, -8), (-30, 8)], "#f6c744")}</g>' for x, y in ((200, 520), (260, 545), (330, 510), (480, 530), (560, 505))))
put(V4, 'term.31', title('PTEROSAUR') + rect(0, 0, 800, 600, '#bfe3f5', 0) + path('M-10,520 L810,520 L810,610 L-10,610Z', '#4aa3df') + path('M-10,380 Q200,350 260,420 Q300,520 380,520 L-10,520Z', '#a9794a') + pterosaur(480, 230, 1.5))
put(V4, 'term.37', title('ANCESTOR') + thin(120, 360, 680, 360, INK, 6) + ''.join(circ(120 + k * 112, 360, 9, RED) for k in range(6)) + feathered(150, 250, .8) + pigeon(670, 270, 1.4) + arrow(200, 460, 600, 460) + T(400, 510, 'time ->', 's') + T(150, 420, 'long ago', 's') + T(670, 420, 'today', 's'))
put(V4, 'term.40', title('EXTINCT') + rect(-10, 430, 820, 180, '#a9c98a', 0) + path('M-10,330 L810,310', 'none', 14, '#6b4a2e') + path('M60,500 Q200,380 320,340 L760,300', 'none', 16, '#6b4a2e') + path('M470,330 L520,250', 'none', 10, '#6b4a2e')
    + path('M300,330 Q310,270 420,262 Q540,268 545,320 Q440,350 300,330Z', '#c9a066') + path('M330,326 Q420,298 520,322 Q440,342 330,326Z', '#8f7040')
    + sc('<g opacity=".4">' + el(0, 0, 90, 66, '#8f8f98') + circ(78, -50, 38, '#8f8f98') + path('M108,-60 Q170,-65 168,-20 Q150,-36 112,-32Z', '#e0b040') + thin(-20, 60, -26, 90, INK, 5) + thin(20, 60, 26, 90, INK, 5) + '</g>', 600, 190, 1.0)
    + rect(560, 330, 150, 50, '#fffdf5', 6) + T(635, 364, 'EXTINCT', 's'))

# ---- dogs, peafowl, plants (inheritance and natural selection)
def paddy_plant(x, y, s=1, head=True, col='#7ab648'):
    b = ''
    for a in (-18, 0, 18): b += path(f'M0,0 Q{a*2},-60 {a*3},-110', 'none', 5, col)
    if head: b += path('M-8,-110 Q-30,-130 -50,-110', 'none', 5, '#d4aa3a') + ''.join(el(-14 - k * 8, -118 + k * 3, 5, 9, '#e8c24a', 30) for k in range(4))
    return sc(b, x, y, s)
put(H3, 'term.24', title('MUTATION') + rect(-10, 500, 820, 110, '#8fc46a', 0) + rect(370, 300, 60, 220, '#8b5a2b', 6)
    + ''.join(path(d, 'none', 20, '#8b5a2b') for d in ('M400,330 Q300,260 230,200', 'M400,330 Q480,250 560,190', 'M400,360 Q330,350 200,330', 'M400,360 Q490,350 620,320', 'M400,310 Q400,230 400,150'))
    + ''.join(circ(*pt, 34, '#4a9a3a') for pt in ((230, 190), (560, 180), (400, 140), (210, 320), (620, 310)))
    + ''.join(circ(x + dx, y + dy, 17, ORG) for x, y in ((230, 190), (560, 180), (400, 140), (620, 310)) for dx, dy in ((-14, 8), (14, -4), (4, 24)))
    + ''.join(circ(210 + dx, 320 + dy, 17, '#ffc04a') for dx, dy in ((-14, 8), (14, -4), (4, 24)))
    + arrow(210, 430, 210, 375) + T(210, 460, 'seedless', 's'))

# ---- inheritance: plants and diagrams
def banana_bunch(x, y, s=1, kind='nendran'):
    b = path('M0,-30 Q-10,-70 -20,-100', 'none', 12, '#6b9a3a')
    for r in range(3):
        for k in range(5 - r):
            xx = (k - (4 - r) / 2) * (30 if kind == 'nendran' else 26); yy = r * 38
            if kind == 'nendran':
                b += path(f'M{xx-10},{yy-20} L{xx+10},{yy-20} L{xx+16},{yy+46} L{xx},{yy+56} L{xx-16},{yy+46}Z', '#e8d03c') + thin(xx, yy - 18, xx, yy + 48, '#a8962a', 2) + thin(xx - 9, yy - 14, xx - 12, yy + 44, '#a8962a', 2) + thin(xx + 9, yy - 14, xx + 12, yy + 44, '#a8962a', 2)
            else:
                b += el(xx, yy + 14, 14, 26, '#f6dc4a') + el(xx, yy - 14, 7, 6, '#a8962a')
    return sc(b, x, y, s)
put(H3, 'term.28', title('Two kinds of banana') + path('M400,520 L400,300', 'none', 22, '#8b5a2b') + ''.join(f'<g transform="translate(400 300) rotate({a})">' + path('M0,0 Q60,-60 140,-30 Q60,-30 0,0Z', '#5fae4a') + '</g>' for a in (-30, 20, 160, 210))
    + rect(-10, 520, 820, 90, '#8fc46a', 0) + banana_bunch(220, 260, 1.45, 'nendran') + banana_bunch(580, 270, 1.45, 'poovan')
    + T(220, 580, 'NENDRAN', 't') + T(580, 580, 'POOVAN', 't') + T(220, 130, 'long, thick, ridged', 's') + T(580, 130, 'short, plump', 's'))
put(H3, 'term.29', title('FUNGUS') + rect(-10, 330, 820, 290, '#8b5a2b', 0) + rect(-10, 330, 820, 14, '#6aaa4a', 0)
    + ''.join(f'<path d="M{400 - 20 + dx},{330} Q{360 + dx * 2},{250} {360 + dx * 3},{180}" fill="none" stroke="{INK}" stroke-width="3"/>' for dx in (0,)).replace('stroke="#1f2440"', 'stroke="none"')
    + rect(375, 190, 50, 140, '#8fbf5a', 6)
    + ''.join(f'<g transform="translate(400 200) scale({d} 1)">' + path('M0,0 Q70,-50 130,10 Q150,60 140,100 Q110,30 60,0 Q30,-6 0,0Z', '#b8b24a') + '</g>' for d in (1, -1))
    + ''.join(f'<g transform="translate(400 200) scale({d} 1)">' + path('M0,0 Q40,-30 80,20 Q95,60 85,90 Q60,30 30,10Z', '#9ab83a') + '</g>' for d in (1, -1))
    + ''.join(f'<path d="M{400+dx},330 Q{400+dx*2},{400+k*8} {400+dx*3},{470+k*12}" fill="none" stroke="#d9c9a0" stroke-width="7" stroke-linecap="round"/>' for k, dx in enumerate((-30, -12, 12, 30)))
    + ''.join(f'<path d="M{400+dx*2},{390} Q{400+dx*3},{440} {400+dx*4},{470}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for dx in (-30, 30))
    + ''.join(f'<path d="M{x},{y} Q{x+20},{y+22} {x+44},{y+14} T{x+90},{y+30}" fill="none" stroke="#fffdf5" stroke-width="5" stroke-linecap="round"/>' for x, y in ((480, 400), (240, 400), (500, 480), (210, 470), (330, 520), (450, 540)))
    + rect(300, 18, 0, 0, 'none', 0) + T(400, 590, 'white fungus threads in the soil', 's'))
put(H3, 'term.30', title('VIRUS') + rect(-10, 470, 820, 140, '#a98a5a', 0)
    + ''.join(f'<g transform="translate({x} 470) rotate({a})">' + path('M0,0 Q10,-70 40,-120 Q28,-60 8,0Z', '#c8c94a') + '</g>' for x, a in ((60, -10), (110, 8), (170, -6), (220, 10), (270, -4)))
    + thin(235, 400, 372, 300, INK, 3)
    + circ(520, 280, 150, '#fffdf5') + rect(390, 270, 260, 100, '#9ab83a', 40) + rect(400, 280, 240, 80, '#7ab648', 34) + el(520, 330, 40, 28, '#5a8a3a') + el(440, 322, 18, 10, '#3b7a2c') + el(600, 335, 18, 10, '#3b7a2c')
    + sc(poly([(0, -40), (36, -20), (36, 20), (0, 40), (-36, 20), (-36, -20)], RED) + ''.join(thin(*pol(0, 0, 38, a), *pol(0, 0, 52, a), INK, 4) + circ(*pol(0, 0, 55, a), 5, INK) for a in range(0, 360, 60)), 520, 215, 1.2)
    + T(520, 465, 'a virus on a leaf cell', 's') + T(300, 575, 'yellowing, stunted rice', 's'))
put(H3, 'expl.7', title('Passing on blood groups')
    + T(180, 100, 'parent 1', 's') + T(620, 100, 'parent 2', 's')
    + rect(110, 120, 70, 100, '#e8593b', 8) + T(145, 180, 'A', 't') + rect(190, 120, 70, 100, '#c9ced8', 8) + T(225, 180, 'O', 't')
    + rect(550, 120, 70, 100, '#e8593b', 8) + T(585, 180, 'A', 't') + rect(630, 120, 70, 100, '#c9ced8', 8) + T(665, 180, 'O', 't')
    + ''.join(thin(x, 235, tx, 330, INK, 3) for x, tx in ((150, 120), (150, 330), (225, 280), (225, 520), (585, 280), (585, 520), (665, 330), (665, 600)) if False)
    + T(400, 300, 'four possible children', 's')
    + ''.join(rect(40 + k * 190, 340, 160, 150, '#fff', 10) + rect(56 + k * 190, 362, 56, 80, c1, 6) + rect(122 + k * 190, 362, 56, 80, c2, 6) + T(84 + k * 190, 412, l1, 't') + T(150 + k * 190, 412, l2, 't') for k, (l1, c1, l2, c2) in enumerate((('A', '#e8593b', 'A', '#e8593b'), ('A', '#e8593b', 'O', '#c9ced8'), ('A', '#e8593b', 'O', '#c9ced8'), ('O', '#c9ced8', 'O', '#c9ced8'))))
    + T(400, 540, 'each child gets one card from each parent', 's'))

# ---- food
def sack(x, y, s=1, f='#e8dcc0', lab=''):
    return sc(path('M-50,60 Q-60,-20 -40,-50 L-20,-62 Q0,-52 20,-62 L40,-50 Q60,-20 50,60Z', f) + thin(-30, -50, 30, -50, INK, 3) + (T(0, 20, lab, 's') if lab else ''), x, y, s)
put(F3, 'term.13', rect(-10, 0, 820, 230, '#bfe3f5', 0) + sc(sun(0, 0, 36), 700, 80, 1) + path('M-10,230 Q200,170 400,225 Q600,180 810,225 L810,260 L-10,260Z', '#6b9a4a') + rect(-10, 240, 820, 380, '#e0c050', 0)
    + ''.join(f'<g transform="translate({40 + k * 100 + (r % 2) * 50} {330 + r * 62}) scale({.9 + r * .12})">' + path('M0,0 Q-6,-60 10,-110 Q30,-150 60,-120', 'none', 5, '#9ab83a') + path('M0,0 Q14,-50 22,-100', 'none', 5, '#9ab83a') + path('M10,-110 Q40,-150 60,-120 Q56,-100 42,-92', 'none', 9, '#c8962a').replace('class="o"', 'class="o"') + ''.join(f'<ellipse cx="{24 + k2 * 9}" cy="{-122 + k2 * 4}" rx="5" ry="10" fill="#f0c84a" transform="rotate(40 {24 + k2 * 9} {-122 + k2 * 4})"/>' for k2 in range(5)) + '</g>' for r in range(4) for k in range(8))
    + sc(''.join(thin(-60 + k * 15, 0, -58 + k * 15 + 8, -50, '#d4aa3a', 8) for k in range(9)) + thin(-60, 0, 60, 0, '#8b6a2e', 7) + path('M-70,-52 Q0,-80 70,-52', 'none', 10, '#e8c24a').replace('class="o"', 'class="o"'), 300, 520, 1.5)
    + path('M470,500 Q540,420 640,480 L630,500 Q550,450 480,520Z', '#c9ced8') + rect(630, 480, 80, 18, '#8b5a2b', 8))
put(F3, 'term.22', title('mandi') + rect(-10, 450, 820, 160, '#d8b878', 0)
    + ''.join(sack(70 + k * 75, 420 - j * 50, .85, '#e8dcc0') for j in range(3) for k in range(4) if k + j < 4)
    + thin(430, 450, 430, 250, INK, 8) + thin(330, 250, 530, 250, INK, 7) + thin(340, 250, 340, 350, INK, 3) + thin(520, 250, 520, 350, INK, 3) + el(340, 352, 44, 9, '#c9ced8') + el(520, 352, 44, 9, '#c9ced8') + sack(520, 316, .5) + circ(325, 335, 14, '#6b6b73') + circ(355, 335, 14, '#6b6b73') + rect(380, 440, 100, 12, '#6b6b73', 4)
    + rect(570, 400, 110, 60, '#c58a50', 4) + rect(580, 380, 90, 22, WHITE, 3) + thin(590, 390, 660, 390, GREY, 2)
    + rect(60, 500, 140, 28, '#a9794a', 6).replace('<rect', '<rect opacity="0"')
    + sc(rect(0, 0, 150, 30, '#a9794a', 6) + circ(40, 52, 34, '#6b4a2e') + circ(40, 52, 12, '#c9ced8') + thin(150, 14, 210, 40, INK, 7) + sack(40, -30, .4) + sack(100, -30, .4), 580, 490, 1))
put(F3, 'term.23', title('ration shop') + rect(60, 120, 680, 340, '#e8b04a', 8) + rect(60, 100, 680, 50, '#4aa3df', 4) + rect(120, 190, 330, 190, '#a9794a', 4)
    + ''.join(sack(160 + k * 75, 250 + (0 if j else 60), .65, '#e8dcc0') for j in range(2) for k in range(4))
    + rect(500, 330, 200, 60, '#8b5a2b', 4) + rect(540, 280, 80, 50, '#c9ced8', 6) + rect(640, 290, 40, 40, '#fffdf5', 3) + T(660, 320, 'CARD', 's').replace('class="s"', 'class="s" style="font-size:12px"')
    + rect(-10, 470, 820, 140, '#d8c9a0', 0)
    + ''.join(f'<g transform="translate({140 + k * 120} 540)">' + (path('M-30,-40 Q-34,10 -22,30 L22,30 Q34,10 30,-40Z', '#c58a50') if k % 2 == 0 else path('M-30,-40 L30,-40 L26,30 L-26,30Z', '#c9ced8') + el(0, -40, 30, 7, '#e0e4ea')) + '</g>' for k in range(5))
    + T(400, 590, 'bags and vessels wait outside', 's'))
put(F3, 'term.24', title('wholesaler godown') + rect(-10, 450, 820, 160, '#c9b17a', 0) + rect(40, 110, 440, 340, '#d8c9a0', 6) + rect(40, 90, 440, 40, '#8f8f98', 4)
    + ''.join(sack(100 + k * 85, 400 - j * 62, .85) for j in range(4) for k in range(5)) + rect(500, 330, 120, 100, '#fffdf5', 4) + T(560, 400, 'TALLY', 's') + thin(520, 360, 600, 360, GREY, 2)
    + rect(560, 460, 200, 90, '#6bb5e0', 6) + sack(620, 440, .45) + sack(680, 440, .45) + sack(740, 440, .45) + circ(600, 560, 24, '#2a2f45') + circ(720, 560, 24, '#2a2f45') + rect(740, 480, 40, 30, '#c58a50', 4).replace('<rect', '<rect opacity="0"')
    + sc(rect(0, 0, 110, 40, '#c58a50', 4) + circ(25, 52, 18, '#2a2f45') + thin(110, 8, 150, -34, INK, 6) + sack(30, -14, .35) + sack(70, -14, .35), 250, 475, 1)
    + arrow(380, 510, 470, 510) + T(430, 560, 'to shops', 's').replace('430', '430'))
put(F2, 'term.10', title('added on purpose')
    + rect(70, 170, 210, 290, '#f6efe0', 8) + rect(70, 170, 210, 56, '#e8593b', 8) + T(175, 210, 'ATTA', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + circ(175, 330, 44, WHITE) + T(175, 346, '+F', 't')
    + '<g transform="translate(520 150) rotate(-50)">' + path('M-50,0 Q-50,50 0,50 Q50,50 50,0Z', '#c9ced8') + rect(40, -10, 70, 14, '#8b5a2b', 6) + '</g>'
    + rect(500, 200, 36, 220, '#fffdf5', 0).replace('class="o"', 'opacity=".95"') + path('M490,200 L546,200', 'none', 0)
    + ''.join(drop(508 + (k % 2) * 24, 235 + k * 38, .45, c) for k, c in enumerate((RED, YEL, BLUE, GREEN, RED)))
    + path('M390,420 L650,420 Q640,540 520,545 Q400,540 390,420Z', '#8fd0ee') + el(520, 420, 130, 20, '#fffdf5') + T(520, 590, 'tiny drops, mixed in on purpose', 's'))
put(F2, 'expl.7', title('Reading the back of a packet') + rect(220, 80, 360, 470, '#f2d88a', 10) + rect(240, 100, 320, 40, '#e8593b', 6) + T(400, 128, 'BISCUITS', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + rect(260, 160, 280, 130, WHITE, 4) + ''.join(thin(270, 185 + k * 20, 530, 185 + k * 20, GREY, 2) for k in range(5)) + thin(380, 165, 380, 285, GREY, 2) + T(320, 178, 'per 100 g', 's').replace('class="s"', 'class="s" style="font-size:13px;stroke:none"')
    + rect(260, 305, 280, 28, '#fffdf5', 3) + T(400, 326, 'serving 25 g', 's').replace('class="s"', 'class="s" style="font-size:14px;stroke:none"')
    + rect(260, 345, 280, 90, WHITE, 4) + T(400, 364, 'ingredients', 's').replace('class="s"', 'class="s" style="font-size:13px;stroke:none"') + ''.join(thin(272, 378 + k * 16, 528 - (k % 3) * 40, 378 + k * 16, GREY, 3) for k in range(3))
    + rect(260, 455, 36, 36, WHITE, 4) + circ(278, 473, 11, GREEN) + rect(420, 455, 120, 36, WHITE, 4) + T(480, 480, 'BEST BEFORE', 's').replace('class="s"', 'class="s" style="font-size:12px;stroke:none"')
    + ''.join(circ(x, y, 17, RED) + T(x, y + 7, str(n), 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + ln for n, x, y, ln in ((1, 120, 220, thin(137, 220, 258, 215, RED, 3)), (2, 120, 318, thin(137, 318, 258, 318, RED, 3)), (3, 120, 400, thin(137, 400, 258, 395, RED, 3)), (4, 120, 473, thin(137, 473, 258, 473, RED, 3)), (5, 680, 473, thin(663, 473, 542, 473, RED, 3))))
    + T(400, 585, '', 's'))
put(F2, 'story.4', rect(0, 0, 800, 600, '#e9dcc0', 0) + rect(0, 380, 800, 40, '#a9794a', 0) + rect(0, 420, 800, 180, '#8b5a2b', 0)
    + ''.join(rect(x, 200, 80, 180, c, 4) for x, c in ((20, '#d9c9a0'), (110, '#cbb88a'), (590, '#d9c9a0'), (680, '#cbb88a'))).replace('class="o"', 'class="o" opacity=".5"')
    + rect(250, 110, 180, 270, '#4a9a4a', 6) + rect(250, 110, 180, 60, '#2e7a3a', 6) + T(340, 150, 'BISCUITS', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + path('M340,300 C300,260 290,220 320,215 C335,213 340,225 340,230 C340,225 345,213 360,215 C390,220 380,260 340,300Z', RED)
    + g(rect(0, 0, 180, 110, '#fffdf5', 4) + T(90, 46, 'Read the', 's') + T(90, 78, 'back first', 's'), 460, 275, 1, -3)
    + T(400, 575, '', 's'))

# ---- flat-lays
def tiny_sheets(n=6): return lambda cx, cy: ''.join(rect(cx - 70 + (k % 3) * 50 - 12 * (k // 3), cy - 40 + (k // 3) * 50, 44, 40, '#fffdf5', 2) for k in range(n))
def pot(cx, cy, col):
    return rect(cx - 34, cy - 20, 68, 56, '#e9e3cf', 8) + el(cx, cy - 20, 34, 10, col) + rect(cx - 34, cy + 6, 68, 18, col, 0).replace('rx="8"', 'rx="0"')
def sponge(cx, cy): return rect(cx - 40, cy - 24, 80, 48, '#f2c14e', 12) + ''.join(circ(cx - 24 + k * 16, cy - 8 + (k % 2) * 16, 4, '#c9951a') for k in range(5))
def news(cx, cy): return rect(cx - 70, cy - 55, 140, 110, '#e9e6dc', 3) + rect(cx - 56, cy - 42, 112, 16, '#c9c6bc', 2) + ''.join(thin(cx - 56, cy - 14 + k * 14, cx + 56, cy - 14 + k * 14, '#a9a69c', 3) for k in range(5))
def timer(cx, cy): return circ(cx, cy, 52, '#fff') + thin(cx, cy, cx, cy - 36, INK, 4) + thin(cx, cy, cx + 26, cy + 10, RED, 4) + rect(cx - 10, cy - 66, 20, 14, '#c9ced8', 3)
def cloth(cx, cy): return rect(cx - 90, cy - 60, 180, 120, '#4aa3df', 6) + ''.join(circ(cx - 66 + (k % 4) * 44, cy - 36 + (k // 4) * 36, 11 if k % 2 else 8, YEL if k % 2 else WHITE) for k in range(12))
def colpaper(cx, cy): return rect(cx - 60, cy - 30, 80, 60, GREEN, 3) + rect(cx - 20, cy - 44, 80, 60, ORG, 3) + rect(cx - 40, cy - 10, 80, 60, '#a98ae0', 3)
def genes_sheets(cx, cy):
    return (rect(cx - 215, cy - 110, 200, 170, '#e8f4fa', 4) + T(cx - 115, cy - 60, 'In the genes', 's') + rect(cx + 15, cy - 110, 200, 170, '#fdecc8', 4) + T(cx + 115, cy - 60, 'Gained in life', 's')
        + beans(cx - 80, cy + 85, 10)) + ''
def stripes_pic(cx, cy):
    b = rect(cx - 70, cy - 50, 140, 100, '#fffdf5', 3) + el(cx, cy, 52, 30, '#f0a43a')
    return b + ''.join(thin(cx - 36 + k * 18, cy - 24, cx - 34 + k * 18, cy + 24, INK, 5) for k in range(5))
flat(H1, 'flow.e1', 'The Cousin Tree Test', [
    ('2 sheets of paper', at(sheet, -60, -70, 120, 150, -6)), ('pencil and eraser', two(at(pencil, 0, -20, -10, 1.5), at(eraser, 0, 40))), ('coloured pencils', at(colpencils, -60, -60, -8)),
    ('ruler', at(ruler, -120, -20, 240, -8)), ('animal picture book', at(bookpic, -90, -60, 180, 130, 0)), ('or photos on a phone', at(phone, -40, -75, -5))])
flat(H1, 'flow.a1', 'Same bones, different jobs', [
    ('2 sheets of paper', two(at(sheet, -100, -75, 110, 150, -6), at(sheet, 0, -65, 110, 150, 5))), ('pencil', at(pencil, 0, 0, -12, 1.8)), ('a little glue or tape', two(at(glue, -90, -35), at(tape, 50, 0, 1)))])
flat(H1, 'flow.a4', 'Look-alikes or relatives?', [
    ('6 small pieces of paper', tiny_sheets(6)), ('pencil', at(pencil, 0, 0, -12, 1.8)), ('animal picture book', at(bookpic, -90, -60, 180, 130, 0)), ('or photos on a phone', at(phone, -40, -75, -5))])
flat(H1, 'flow.p1', 'My window tree', [
    ('notebook', at(notebook, -70, -85, 140, 175, 0)), ('pencil', at(pencil, 0, 0, -12, 1.8)), ('coloured pencils', at(colpencils, -60, -60, -8)),
    ('picture books', two(at(bookpic, -110, -50, 140, 110, -6, '#7ab648'), at(bookpic, -10, -40, 140, 110, 5, '#e8593b')))])
flat(H2, 'flow.a4', 'A hand stencil', [
    ('plain paper', at(sheet, -75, -85, 150, 170, -4)), ('red or brown paint', two(at(pot, -45, 0, '#c0482b'), at(pot, 45, 0, '#8b4a2b'))), ('sponge or cloth pad', at(sponge, 0, 0)),
    ('ruler', at(ruler, -120, -20, 240, -6)), ('newspaper', at(news, 0, 0))])
flat(H3, 'flow.a1', 'Ten fingers, ten different prints', [
    ('soft pencil', at(pencil, 0, 0, -12, 1.8)), ('white paper', at(sheet, -75, -85, 150, 170, 4)), ('clear sticky tape', at(tape, 0, 0, 1.4)), ('magnifying glass', at(magnifier, 0, -35, 1.2, -30))])
flat(H4, 'flow.a2', 'Passed on or not?', [
    ('two sheets, ten beans', genes_sheets)], 1)
flat(H4, 'flow.ch1', 'Hide a paper moth', [
    ('printed cloth', at(cloth, 0, 0)), ('coloured paper', at(colpaper, 0, 0)), ('scissors', lambda cx, cy: sc(scissors(0, 0, -20), cx - 40, cy, 1.7)), ('timer with seconds hand', at(timer, 0, 0)), ('paper', at(sheet, -60, -75, 120, 150, 3))])
flat(V2, 'flow.a4', 'Fingerprints and Stripes', [
    ('soft pencil', at(pencil, 0, 0, -12, 1.8)), ('clear sticky tape', at(tape, 0, 0, 1.4)), ('magnifying glass', at(magnifier, 0, -35, 1.2, -30)), ('a drawing of stripes', at(stripes_pic, 0, 0))])

# ---- scenes
def wire(d, col=INK, w=4, extra=''): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def night(): return rect(-10, -10, 820, 620, '#1d2347', 0) + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%260}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(40))
def glow(x, y, r, col='#ffe27a'): return f'<circle cx="{x}" cy="{y}" r="{r*2.2}" fill="{col}" opacity=".25"/><circle cx="{x}" cy="{y}" r="{r*1.5}" fill="{col}" opacity=".35"/>' + circ(x, y, r, col)
def bulb(x, y, on=True, r=14): return (glow(x, y, r) if on else circ(x, y, r, '#8f8f98')) + rect(x - 6, y - r - 10, 12, 12, '#c9ced8', 2)
put('sci.electricity.simple-circuits.L4', 'roots.0', night() + rect(-10, 470, 820, 140, '#2a2f3f', 0)
    + rect(60, 200, 18, 280, '#6b4a2e', 3) + rect(722, 200, 18, 280, '#6b4a2e', 3)
    + wire('M69,215 Q400,300 731,215', '#8f8f98') + wire('M69,420 L731,420', '#8f8f98')
    + ''.join(wire(f'M{x},{y} L{x},{y2 - 24}', '#8f8f98', 3) + bulb(x, y2, True) + wire(f'M{x},{y2 + 14} L{x},420', '#8f8f98', 3) for x, y, y2 in ((160, 252, 290), (260, 270, 320), (360, 281, 330), (460, 281, 330), (560, 270, 320), (650, 252, 290)))
    + rect(30, 330, 78, 56, '#f2c14e', 8) + T(69, 368, '+  -', 's')
    + wire('M69,215 L69,330 M69,386 L69,420', '#8f8f98')
    + wire('M110,455 Q400,520 690,455', '#ffe27a', 6, 'stroke-dasharray="4 12" marker-end="url(#a)"') + T(400, 565, 'a loop of light from the cell, through every bulb and back', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
put('sci.electricity.switches.L4', 'term.46', rect(0, 0, 800, 600, '#fff6e0', 0) + path('M180,300 Q300,300 360,300', 'none', 10) + circ(400, 300, 22, RED) + path('M420,288 Q520,230 640,160', 'none', 10) + path('M420,312 Q520,380 640,450', 'none', 10) + arrow(600, 185, 650, 150).replace('class="o"', 'class="o" opacity="0"') + T(400, 540, 'one point, two ways on', 's'))

def hall_house():
    b = rect(-10, 470, 820, 140, '#c9b17a', 0) + rect(40, 160, 720, 310, '#e9d8b4', 6)
    b += rect(40, 140, 250, 30, '#a9534a', 4) + rect(510, 140, 250, 30, '#a9534a', 4) + rect(290, 160, 220, 310, '#bfe3f5', 0)
    b += rect(40, 170, 40, 300, '#d9c08a', 0) + rect(720, 170, 40, 300, '#d9c08a', 0) + rect(280, 160, 18, 310, '#d9c08a', 0) + rect(502, 160, 18, 310, '#d9c08a', 0)
    for x in (120, 200, 600, 670): b += rect(x - 20, 190, 40, 70, '#8b5a2b', 4) + ''.join(thin(x - 14, 200 + k * 16, x + 14, 200 + k * 16, '#5a3a1a', 3) for k in range(3))
    b += rect(300, 440, 200, 30, '#9aa0ac', 0) + sun(400, 230, 22)
    return b
put('sci.energy.heat-moves.L4', 'story.0', title('An old house in Karaikudi, cut open') + hall_house() + T(160, 330, 'hall', 's') + T(640, 330, 'hall', 's') + T(400, 330, 'courtyard', 's') + T(160, 160, '', 's') + T(400, 580, 'high carved ventilators let hot air out', 's'))
put('sci.energy.heat-moves.L4', 'story.4', title('Air moving through the house') + hall_house()
    + wire('M470,455 L170,455', BLUE, 5, 'marker-end="url(#a)"') + wire('M530,455 L690,455', BLUE, 5, 'marker-end="url(#a)"')
    + wire('M120,185 Q135,150 118,115 Q103,95 122,75', '#8f8f98', 6) + wire('M600,185 Q585,150 602,115 Q617,95 598,75', '#8f8f98', 6) + T(400, 580, 'cool air low from the courtyard, smoke up and out', 's'))
put('sci.energy.energy-in-living-things.L4', 'story.0', night() + path('M-10,300 Q250,230 500,330 Q650,380 810,330 L810,610 L-10,610Z', '#1d3a2e') + path('M-10,380 Q250,320 450,400 Q650,440 810,420 L810,610 L-10,610Z', '#244a38')
    + ''.join(sc(el(0, 0, 40, 22, '#2e6a46') + el(-14, -8, 24, 14, '#3a7a54'), 40 + (k * 83) % 760, 320 + (k * 47) % 250, .8 + (k % 3) * .15) for k in range(18))
    + ''.join(glow(30 + (k * 97) % 760, 280 + (k * 61) % 290, 3.5 + (k % 3), '#a8ff7a') for k in range(60))
    + rect(520, 380, 180, 100, '#e8dcc0', 4) + poly([(500, 380), (610, 320), (720, 380)], '#a9534a') + rect(595, 420, 30, 60, '#ffe27a', 3) + rect(540, 405, 30, 30, '#ffe27a', 3) + rect(650, 405, 30, 30, '#ffe27a', 3)
    + ''.join(rect(545 + k * 30, 490 + k * 10, 60, 10, '#ffe27a', 2) for k in range(3)))
put(E4, 'story.3', rect(-10, 0, 820, 600, '#bfe3f5', 0) + path('M-10,260 L150,150 L300,230 L420,130 L560,230 L810,170 L810,300 L-10,300Z', '#7a9ac0') + path('M-10,300 L810,300 L810,610 L-10,610Z', '#d8c070')
    + ''.join(turbine(400 + c * (60 + r * 46), 290 + r * 66, .3 + r * .2, 10 + r * 17 + c * 23) for r in range(5) for c in (-3, -2, -1, 1, 2, 3) if abs(400 + c * (60 + r * 46) - 400) < 440)
    + path('M395,295 L330,610 L470,610 L405,295Z', '#c9a870').replace('class="o"', 'class="o" style="stroke-width:0"')
    + ''.join(f'<path d="M{x},{y} q30,-14 60,0" stroke="#d9c9a0" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ((90, 520), (160, 470), (560, 510), (640, 540), (700, 470), (90, 580))) + T(400, 40, 'a wind farm in the gap between the hills', 's'))
put(E3, 'story.0', rect(-10, 0, 820, 600, '#cfe0e8', 0) + path('M-10,230 Q200,140 420,220 Q620,150 810,230 L810,610 L-10,610Z', '#5f9a4a') + path('M-10,330 Q220,250 420,330 Q640,260 810,340 L810,610 L-10,610Z', '#6aaa50')
    + ''.join(wire(f'M{-10 + k * 0},{330 + k * 38} Q{200},{290 + k * 38} {420},{330 + k * 38} T{810},{340 + k * 38}', '#3b7a2c', 12, 'opacity=".6"') for k in range(6))
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="170" ry="16" fill="#fff" opacity=".55"/>' for x, y in ((200, 250), (560, 290), (330, 400), (650, 470)))
    + rect(130, 360, 120, 90, '#e8dcc0', 4) + poly([(115, 360), (190, 315), (265, 360)], '#a9534a') + rect(180, 400, 28, 50, '#8b5a2b', 3)
    + path('M430,380 L430,480 L640,480 L640,380 L535,340Z', '#f2fbff', None, None, 'opacity=".55"') + path('M430,380 L535,340 L640,380', 'none', 5) + rect(430, 480, 210, 12, '#8b5a2b', 2) + thin(430, 380, 430, 480, INK, 5) + thin(640, 380, 640, 480, INK, 5)
    + ''.join(thin(450 + k * 35, 480, 450 + k * 35, 380, '#9cc', 2) for k in range(6)) + T(400, 580, 'tea hills in morning mist, a small plastic-roofed shed', 's'))
put(E3, 'story.4', rect(-10, 0, 820, 600, '#cfe4f2', 0) + path('M-10,200 Q200,120 400,190 Q620,130 810,200 L810,610 L-10,610Z', '#a9c4d6') + rect(-10, 300, 820, 310, '#f4f8fb', 0)
    + ''.join(f'<path d="M{x},{y} l8,-10 M{x},{y} l-8,-10" stroke="#c9d8e4" stroke-width="3"/>' for x in range(20, 800, 36) for y in (330, 560))
    + rect(40, 360, 300, 190, '#6b5a4a', 6) + ''.join(f'<g transform="translate({80 + k * 48} 520)">' + path('M0,0 Q-14,-30 -30,-40 M0,0 Q10,-40 24,-60 M0,0 Q0,-30 4,-48', 'none', 5, '#2a2a2a') + '</g>' for k in range(6))
    + path('M410,540 L410,410 L520,350 L680,350 L780,410 L780,540Z', '#f2fbff', None, None, 'opacity=".55"') + path('M410,410 L520,350 L680,350 L780,410', 'none', 5) + thin(410, 410, 410, 540, INK, 5) + thin(780, 410, 780, 540, INK, 5) + rect(410, 540, 370, 12, '#8b5a2b', 2)
    + ''.join(f'<g transform="translate({450 + k * 60} 535)">' + path('M0,0 L0,-50', 'none', 5, '#3b7a2c') + circ(-14, -42, 14, '#4aa83a') + circ(14, -50, 14, '#4aa83a') + circ(0, -30, 7, RED) + '</g>' for k in range(6))
    + T(190, 590, 'open plot: beans black and wilted', 's') + T(595, 590, 'under clear plastic: tomatoes green', 's') + T(400, 45, 'frost on the grass at dawn', 's'))
def mosquito(x, y, s=1):
    b = ''.join(thin(-10 + k * 8, 14, -40 + k * 50, 70 + (k % 2) * 10, INK, 4) for k in range(3)) + ''.join(thin(-10 + k * 8, 14, -30 + k * 40 - 60, 70 + (k % 2) * 10, INK, 4) for k in range(3))
    b += el(-50, -20, 52, 12, '#e6eef5', -30) + el(-20, -40, 46, 10, '#e6eef5', -50)
    b += el(0, 0, 60, 18, '#5a4a3a') + circ(70, -4, 16, '#5a4a3a') + thin(84, 0, 130, 24, INK, 4) + ''.join(thin(-60 + k * 20, -12, -60 + k * 20, 12, '#c9c4b8', 3) for k in range(5)) + dot(74, -10, 3, WHITE)
    return sc(b, x, y, s)
put(V1.replace('caring', 'caring') if False else H3, 'term.27', title('MALARIA') + path('M-10,330 L130,230 L260,300 L420,190 L580,300 L690,240 L810,320 L810,610 L-10,610Z', '#8fb0c8') + path('M-10,420 Q200,300 420,400 Q640,320 810,410 L810,610 L-10,610Z', '#6aaa50')
    + ''.join(wire(f'M{-10},{430 + k * 40} Q{220},{360 + k * 40} {420},{430 + k * 40} T{810},{420 + k * 40}', '#3b7a2c', 9, 'opacity=".7"') for k in range(4))
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="120" ry="14" fill="#fff" opacity=".6"/>' for x, y in ((260, 310), (560, 350)))
    + mosquito(330, 250, 1.7) + sc(rect(-18, 0, 36, 130, WHITE, 18) + circ(0, 132, 28, RED) + rect(-8, 50, 16, 80, RED, 4) + ''.join(thin(20, 10 + k * 20, 38, 10 + k * 20, INK, 3) for k in range(5)), 680, 100, 1.2) + T(430, 520, 'MOSQUITO and fever', 't') + T(200, 590, '', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

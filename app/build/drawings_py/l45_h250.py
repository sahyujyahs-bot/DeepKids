"""Code-drawn core-idea diagrams for many Science L4 units (migration, animals, body, chemistry, electricity, forces, ecology...).
python3 app/build/drawings_py/l45_h250.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, INK

out = {}
RED, BLUE, GREEN, DGREEN, YEL, PINK, SKY, BROWN, GREY, ORANGE, PURPLE = ('#e8593b', '#4aa3df', '#7ab648', '#3f8a35', '#f6c744', '#f4a6b8', '#bfe3f5',
    '#a9794a', '#c9ced8', '#f28c28', '#9b6fc9')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None, col=None):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def TL(x, y, lines, c='s', dy=26): return ''.join(T(x, y + i * dy, s, c) for i, s in enumerate(lines))
def title(s): return T(400, 50, s, 't')
def ground(y, f='#c9a06a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def lf(x, y, rx, ry, rot=0, f=GREEN): return el(x, y, rx, ry, f, rot) + f'<line class="o" x1="{x - rx * .85}" y1="{y}" x2="{x + rx * .85}" y2="{y}" transform="rotate({rot} {x} {y})" style="stroke-width:2.5"/>'
def dashed(x1, y1, x2, y2, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="3" stroke-dasharray="9 8" stroke-linecap="round"/>'
def panel(x, y, w, h, f='#fffdf5'): return rect(x, y, w, h, f, 14)
def ring(x, y, r, f='none', w=4, col=INK): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{col}" stroke-width="{w}"/>'
def zoom(x, y, r, body): return f'<clipPath id="z{x}_{y}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><circle cx="{x}" cy="{y}" r="{r}" fill="#fffdf5"/><g clip-path="url(#z{x}_{y})"><g transform="translate({x} {y})">{body}</g></g>' + ring(x, y, r)
def bird(x, y, s=1, f='#7a6a58', fat=1, bill=33, leg=40):
    b = el(0, 0, 42 * fat, 24 * fat, f, -8) + circ(40, -22, 15, f) + poly([(53, -24), (53 + bill, -18), (53, -14)], YEL) + dot(44, -26, 3)
    b += poly([(-38, -4), (-85, 10), (-80, 22), (-34, 12)], '#5b4d3f') + thin(-6, 22 * fat, -10, 22 * fat + leg, INK, 4) + thin(8, 22 * fat, 10, 22 * fat + leg, INK, 4)
    return g(b + el(-4, -6, 32 * fat, 13 * fat, '#9a8a76', 12), x, y, s)
def fish(x, y, s=1, f='#6aa0c8', flip=1):
    b = el(0, 0, 55, 26, f) + poly([(-48, 0), (-88, -26), (-88, 26)], f) + poly([(-10, -24), (20, -44), (22, -22)], f) + dot(32, -6, 4)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def quad(x, y, s=1, f='#c98a4a', flip=1, tail=True):
    b = el(0, 0, 62, 32, f) + el(68, -18, 24, 20, f) + poly([(58, -34), (62, -52), (74, -36)], f) + dot(78, -22, 3)
    for lx in (-42, -20, 28, 50): b += f'<rect class="o" x="{lx-8}" y="18" width="16" height="48" rx="6" fill="{f}"/>'
    if tail: b += path('M-60,-6 Q-100,-10 -96,28', 'none', 8, f)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def human(x, y, s=1, f='#d9a273', cl='#4aa3df'):
    b = circ(0, -92, 18, f) + el(0, -35, 24, 48, cl) + thin(-12, 8, -14, 70, INK, 9) + thin(12, 8, 14, 70, INK, 9) + thin(-22, -60, -34, -6, f, 9) + thin(22, -60, 34, -6, f, 9)
    return g(b, x, y, s)
def tooth(x, y, s=1, f='#fffdf5', kind='flat'):
    d = {'flat': 'M-14,-20 L14,-20 L14,10 L8,30 L0,12 L-8,30 L-14,10Z', 'point': 'M-12,-20 L12,-20 L2,34 L-2,34Z'}[kind]
    return g(path(d, f), x, y, s)
def seg(x, y, items, dx, size=14): return ''.join(circ(x + i * dx, y, size, c) for i, c in enumerate(items))
def runner(x, y, col, lean=0, s=1, flip=1):
    return (f'<g transform="translate({x} {y}) scale({flip * s} {s}) rotate({lean})">' + circ(10, -92, 17, '#d9a273') + path('M-14,-70 L16,-70 L10,-10 L-12,-10Z', col) + thin(-6, -10, -34, 55, INK, 9)
            + thin(8, -10, 38, 45, INK, 9) + thin(-8, -60, -38, -30, '#d9a273', 8) + thin(12, -60, 40, -36, '#d9a273', 8) + '</g>')
def label_box(x, y, w, s, f='#fff'): return rect(x - w / 2, y - 22, w, 34, f, 8) + T(x, y + 2, s, 's')

U = {}
def unit(k, uid): U[k] = uid
unit('mig', 'sci.animal-behaviour.migration.L4'); unit('ver', 'sci.animals.vertebrate-groups.L4'); unit('gut', 'sci.body.gut-and-bladder-health.L4')
unit('hrt', 'sci.body.heart-blood-breath.L4'); unit('imm', 'sci.body.immune-system.L4'); unit('skl', 'sci.body.skeleton.L4')

# ---------- migration, bodies, birds ----------
M = U['mig']
def organs(gut, mus):
    return el(-35, 0, mus, mus * .75, RED) + el(40, 0, gut, gut * .6, '#f4a6b8')
put(M, 'expl.2', title('Lean godwit and fat godwit') + bird(200, 150, 1.3, '#b9a58a', 1, 70, 70) + bird(600, 140, 1.3, '#c9b494', 1.45, 70, 70)
    + zoom(200, 440, 95, organs(50, 20)) + zoom(600, 440, 95, organs(20, 52)) + arrow(330, 440, 470, 440)
    + T(200, 295, 'lean', 's') + T(600, 295, 'fat, ready to fly', 's') + T(400, 410, 'fattening', 's') + T(400, 575, 'red: wing muscle    pink: gut', 's'))

def brain(x, y, s=1): return g(el(0, 0, 34, 26, PINK) + path('M-20,-4 Q-8,-16 4,-4 Q14,6 24,-6', 'none', 3) + path('M-18,8 Q-4,0 10,10', 'none', 3), x, y, s)
V = U['ver']
def sense_panel(x, y, name, icon):
    return panel(x, y, 220, 240) + T(x + 110, y + 34, name, 's') + g(icon, x + 45, y + 100) + arrow(x + 80, y + 100, x + 112, y + 100) + circ(x + 130, y + 100, 15, YEL) + arrow(x + 138, y + 120, x + 150, y + 150) + brain(x + 152, y + 185, 1.1) + ''
put(V, 'expl.0', title('Signal, receptor, brain') + sense_panel(30, 80, 'light', sun(0, 0, 18)) + sense_panel(290, 80, 'sound', ''.join(f'<path d="M{k*10},{-18-k*6} Q{k*10+14},0 {k*10},{18+k*6}" fill="none" stroke="{INK}" stroke-width="4"/>' for k in range(1, 4)))
    + sense_panel(550, 80, 'smell', ''.join(circ(k * 8 - 10, -16 * (k % 2) + 8, 7, GREEN) for k in range(4)))
    + sense_panel(150, 340, 'heat', ''.join(path(f'M{x},20 Q{x-10},0 {x},-10 Q{x+10},-30 {x},-40', 'none', 4, RED) for x in (-14, 6, 26)))
    + sense_panel(430, 340, 'water movement', ''.join(f'<path d="M-26,{y} q13,-12 26,0 t26,0" fill="none" stroke="{BLUE}" stroke-width="4"/>' for y in (-14, 4, 22)))
   )
G = U['gut']
def pelvis(x, bladder_ry, rect_rx):
    b = path(f'M{x-100},0 Q{x-150},120 {x-90},300 L{x+110},300 Q{x+150},120 {x+90},0Z', '#f9d9bd')
    b += el(x + 40, 150, rect_rx, 110, '#a9794a') + el(x - 40, 190, 50, bladder_ry, '#f6e27a')
    return b + thin(x - 120, 0, x - 120, 0, INK, 1)
put(G, 'expl.11', title('Bladder and rectum, side view') + panel(40, 80, 340, 420) + panel(420, 80, 340, 420)
    + g(pelvis(0, 55, 26), 210, 130) + g(pelvis(0, 18, 62), 590, 130) + T(210, 470, 'both normal size', 's') + T(590, 470, 'swollen rectum, flat bladder', 's')
    + T(400, 540, 'yellow: bladder    brown: rectum', 's'))
H = U['hrt']
def alv(x, y, s=1): return g(circ(0, 0, 22, '#fde7ee') + ring(0, 0, 22, 'none', 6, RED), x, y, s)
put(H, 'expl.2', title('Lung like an upside-down tree') + T(200, 108, 'air in', 's') + thin(200, 125, 200, 230, INK, 16) + thin(200, 230, 110, 330, INK, 11) + thin(200, 230, 290, 330, INK, 11)
    + ''.join(thin(x, y, x + dx, y + dy, INK, 7) for x, y, dx, dy in ((110, 330, -50, 60), (110, 330, 10, 90), (290, 330, 50, 60), (290, 330, -10, 90), (150, 280, 20, 60), (250, 280, -20, 60)))
    + ''.join(circ(x, y, 15, '#fde7ee') for x, y in ((60, 400), (120, 430), (115, 405), (340, 400), (280, 430), (285, 405), (170, 345), (230, 345)))
    + dashed(150, 400, 440, 330) + zoom(590, 300, 150, ''.join(alv(x, y, 1.2) for x, y in ((-40, -40), (30, -50), (-60, 20), (10, 10), (70, 0), (-20, 70), (50, 70))))
    + T(590, 495, 'air bags wrapped in blood tubes', 's') + T(590, 525, 'oxygen goes in, carbon dioxide out', 's') + T(590, 555, 'through a very thin wall', 's'))
I = U['imm']
put(I, 'expl.0', title('Two kinds of defence') + panel(30, 80, 350, 480) + panel(420, 80, 350, 480) + T(205, 125, 'quick sprinter', 't') + T(595, 125, 'slow runner with notebook', 't')
    + runner(200, 330, RED, 12, 1.4) + ''.join(thin(70, y, 110, y, INK, 4) for y in (230, 270, 310)) + T(205, 440, 'minutes to hours', 's')
    + runner(520, 330, BLUE, 0, 1.4) + rect(555, 270, 36, 46, '#fff', 4) + thin(562, 282, 584, 282) + thin(562, 294, 584, 294) + T(595, 440, 'days', 's')
    + rect(640, 200, 110, 150, '#e0c9a0', 4) + ''.join(rect(648 + (k % 3) * 34, 210 + (k // 3) * 70, 28, 56, c, 3) for k in range(6) for c in [(GREEN, YEL, PINK, SKY, ORANGE, PURPLE)[k]]) + T(695, 190, 'memory shelf', 's') + T(600, 500, 'remembers for next time', 's'))
S = U['skl']
def arm(x, bent):
    b = circ(x, 140, 26, '#d9a273') + thin(x, 140, x, 330, '#d9a273', 46)
    b += thin(x, 330, x + 130, 230, '#d9a273', 40) if bent else thin(x, 330, x, 500, '#d9a273', 40)
    big, small = (el(x + 22, 215, 20, 55, RED), el(x - 24, 235, 12, 100, PINK)) if bent else (el(x - 24, 235, 20, 55, RED), el(x + 22, 235, 12, 100, PINK))
    return b + big + small
put(S, 'expl.4', title('A muscle can only pull') + arm(190, True) + arm(580, False) + arrow(212, 190, 212, 120) + arrow(556, 300, 556, 360)
    + TL(190, 560, ('bent: front muscle', 'short, pulling up'), 's') + TL(580, 560, ('straight: back muscle', 'short, pulling down'), 's'))
F = U['skl']
put(F, 'expl.9', title('Tortoise skeleton from below') + el(400, 320, 250, 190, '#c9a06a') + el(400, 320, 215, 158, '#efe2c4')
    + ''.join(el(400, y, 11, 13, '#fff') for y in range(190, 460, 30)) + ''.join(thin(400 + sx * 12, y, 400 + sx * (150 + 20 * math.cos(y / 70)), y + dy, INK, 6) for sx in (-1, 1) for y, dy in ((200, -30), (240, -10), (280, 0), (320, 5), (360, 10), (400, 15), (440, 35)))
    + el(400, 120, 46, 36, '#7a9a58') + ''.join(el(x, y, 36, 24, '#7a9a58') for x, y in ((190, 210), (610, 210), (200, 440), (600, 440))) + el(400, 520, 14, 28, '#7a9a58')
    + T(130, 90, 'ribs spread out', 's') + T(130, 118, 'and form the shell', 's') + T(670, 90, 'backbone', 's'))
FR = 'sci.changes.fire.L4'
def mol(items, x, y, d=0):
    return ''.join(circ(x + dx, y + dy, r, c) for dx, dy, r, c in items)
CO2 = ((0, 0, 24, '#8a8f99'), (-42, 0, 20, RED), (42, 0, 20, RED)); H2O = ((0, 0, 20, RED), (-26, 28, 12, '#fff'), (26, 28, 12, '#fff')); O2 = ((-18, 0, 20, RED), (18, 0, 20, RED))
put(FR, 'expl.0', title('Atoms rearrange when wax burns') + panel(30, 90, 300, 400) + panel(470, 90, 300, 400)
    + mol(((0, 0, 24, '#8a8f99'), (40, 0, 24, '#8a8f99'), (80, 0, 24, '#8a8f99'), (0, -28, 12, '#fff'), (40, -28, 12, '#fff'), (80, -28, 12, '#fff'), (0, 28, 12, '#fff'), (40, 28, 12, '#fff'), (80, 28, 12, '#fff')), 110, 180)
    + mol(O2, 130, 300) + mol(O2, 130, 380) + mol(O2, 210, 340) + T(180, 460, 'wax + oxygen', 's')
    + g(path('M0,-70 C30,-30 40,0 0,30 C-40,0 -30,-30 0,-70Z', ORANGE) + path('M0,-30 C14,-10 16,6 0,20 C-16,6 -14,-10 0,-30Z', YEL), 400, 300, 1.6)
    + mol(CO2, 560, 180) + mol(CO2, 660, 250) + mol(H2O, 540, 320) + mol(H2O, 640, 370) + mol(H2O, 700, 320) + T(620, 460, 'carbon dioxide + water', 's'))
put(FR, 'expl.6', title('Metals colour a flame') + ''.join(g(path('M0,-80 C40,-30 52,10 0,45 C-52,10 -40,-30 0,-80Z', c) + path('M0,-30 C16,-6 16,14 0,28 C-16,14 -16,-6 0,-30Z', '#fff6e0'), x, 200, 1.5) + thin(x - 25, 290, x + 25, 290, INK, 10) + T(x, 335, nm, 's') for x, c, nm in ((130, YEL, 'sodium'), (310, '#4fc88a', 'copper'), (490, RED, 'strontium'), (670, '#b79be0', 'potassium')))
    + rect(80, 420, 640, 60, '#2a2440', 6) + ''.join(thin(x, 425, x, 475, c, 6) for x, c in ((260, '#f6e03a'), (330, '#f6e03a'), (400, '#4fc88a'), (470, '#4fc88a'), (560, RED), (640, '#b79be0'))) + T(400, 520, 'each metal makes its own bright lines', 's'))
put(FR, 'expl.8', title('The Sun and a candle') + circ(300, 300, 220, '#f9b233') + circ(300, 300, 130, '#f26b21')
    + zoom(300, 300, 95, ''.join(circ(x, y, 14, '#fff') for x, y in ((-50, -40), (-30, -10), (-55, 30), (-30, 50))) + arrow(-20, 0, 20, 0) + circ(55, -12, 22, PINK) + circ(55, 16, 22, PINK) + circ(40, 0, 0, '#fff')) + g(rect(-12, 0, 24, 60, '#fff6e0') + path('M0,-40 C16,-14 18,-4 0,8 C-18,-4 -16,-14 0,-40Z', ORANGE), 670, 400, 1.3) + T(670, 520, 'candle', 's')
    + T(300, 585, 'hydrogen atoms join into helium in the core', 's'))
put('sci.chemistry.kinds-of-reactions.L4', 'expl.7', title('Sorting reactions') + rect(50, 100, 700, 380, '#e8d9b8', 16) + thin(400, 100, 400, 480, INK, 5) + thin(50, 290, 750, 290, INK, 5)
    + ''.join(T(x, y, nm, 't') for x, y, nm in ((225, 150, 'joining'), (575, 150, 'splitting'), (225, 345, 'swapping'), (575, 345, 'burning'))) + g(rect(-70, -34, 140, 68, '#fff', 8) + T(0, 8, 'a card', 's'), 400, 290, 1, -10) + T(400, 540, 'one card can sit on a line between two groups', 's'))

# ---------- chemistry ----------
BD, NF, PL, EL, ECH = ('sci.chemistry.bonds.L4', 'sci.chemistry.names-and-formulas.L4', 'sci.chemistry.polymers.L4', 'sci.chemistry.elements.L4',
    'sci.chemistry.electrochemistry.L4')
CC, HH, OO = '#8a8f99', '#fff', RED
put(BD, 'expl.1', title('One small ion, six large neighbours') + ''.join(thin(400, 300, x, y, INK, 6) for x, y in ((190, 300), (610, 300), (400, 130), (400, 470), (500, 220), (300, 380)))
    + ''.join(circ(x, y, 46, '#7fb8e8') for x, y in ((190, 300), (610, 300), (400, 130), (400, 470), (500, 220), (300, 380))) + circ(400, 300, 26, ORANGE)
    + T(400, 560, 'orange: small ion    blue: large ions', 's'))
CUBE = ''.join([poly([(0, 0), (70, -30), (140, 0), (70, 30)], '#fffdf5'), poly([(0, 0), (70, 30), (70, 110), (0, 80)], '#ece2c8'), poly([(70, 30), (140, 0), (140, 80), (70, 110)], '#d9cfb0')])
put(NF, 'expl.4', title('A salt grain and its corner') + g(CUBE, 150, 250, 1.6) + zoom(560, 310, 190, ''.join(circ(-110 + i * 55, -110 + j * 55, 22 if (i + j) % 2 else 17, '#7fb8e8' if (i + j) % 2 else ORANGE) for i in range(5) for j in range(5)))
    + dashed(260, 250, 400, 230) + T(560, 540, 'two kinds of balls, alternating in rows', 's') + T(130, 450, 'one grain of salt', 's'))
def cbond(x, y, angs): return circ(x, y, 18, CC) + ''.join(thin(x, y, x + 34 * math.cos(math.radians(a)), y + 34 * math.sin(math.radians(a)), INK, 3) + circ(x + 40 * math.cos(math.radians(a)), y + 40 * math.sin(math.radians(a)), 9, HH) for a in angs)
put(NF, 'expl.8', title('Same atoms, different shapes') + panel(30, 90, 350, 400) + panel(420, 90, 350, 400)
    + thin(95, 330, 150, 290) + thin(150, 290, 205, 330) + thin(205, 330, 260, 290)
    + ''.join(cbond(x, y, a) for x, y, a in ((95, 330, (100, 160, 220)), (150, 290, (250, 290)), (205, 330, (70, 110)), (260, 290, (280, 340, 40))))
    + T(205, 440, 'butane, C4H10', 's') + thin(595, 300, 595, 230) + thin(595, 300, 530, 340) + thin(595, 300, 660, 340)
    + ''.join(cbond(x, y, a) for x, y, a in ((595, 300, (90,)), (595, 230, (210, 270, 330)), (530, 340, (100, 160, 220)), (660, 340, (80, 20, 320))))
    + T(595, 440, 'isobutane, C4H10', 's') + T(205, 120, 'a chain', 's') + T(595, 120, 'a branch', 's'))
def hexa(x, y, r=26, f='#cfe8ff'): return poly([(round(x + r * math.cos(math.radians(60 * k + 30))), round(y + r * math.sin(math.radians(60 * k + 30)))) for k in range(6)], f)
put(PL, 'expl.1', title('Same sugar, joined two ways') + panel(30, 90, 350, 400) + panel(420, 90, 350, 400)
    + ''.join(hexa(205 + (105 - a * 6) * math.cos(a * .55 + 3), 280 + (105 - a * 6) * math.sin(a * .55 + 3), 20) for a in range(0, 14)) + T(205, 440, 'starch: a coiled chain', 's')
    + ''.join(hexa(450 + k * 46, y, 20, '#e8d9a8') for y in (200, 280, 360) for k in range(6)) + ''.join(thin(460 + k * 92, y + 22, 460 + k * 92, y + 58, INK, 3) for y in (200, 280) for k in range(3))
    + T(595, 440, 'cellulose: straight chains', 's') + T(595, 465, 'side by side', 's'))
put(EL, 'expl.0', title('A sugar crystal and its molecule') + g(CUBE, 120, 250, 1.4) + zoom(550, 310, 170, ''.join(thin(a, b, c, d, INK, 5) for a, b, c, d in ((-70, 0, -10, -30), (-10, -30, 50, 10), (50, 10, 30, 70), (-70, 0, -90, 60))) + ''.join(circ(x, y, r, c) for x, y, r, c in ((-70, 0, 26, '#2f3340'), (-10, -30, 26, '#2f3340'), (50, 10, 26, '#2f3340'), (30, 70, 22, OO), (-90, 60, 22, OO), (-10, -90, 14, HH), (100, -20, 14, HH), (-120, -10, 14, HH))))
    + dashed(240, 250, 390, 280) + T(550, 520, 'carbon, hydrogen and oxygen', 's') + T(550, 548, 'joined in a group', 's') + T(180, 430, 'sugar crystal', 's'))
put(EL, 'expl.3', title('Metals can be shaped') + ''.join(panel(30 + k * 190, 90, 175, 380) + T(117 + k * 190, 520, w, 't') for k, w in enumerate(('wire', 'sheet', 'ring', 'shine')))
    + path('M55,290 Q80,200 117,290 T180,290', 'none', 10, '#c9803a') + poly([(260, 190), (360, 190), (375, 340), (245, 340)], '#d9dde4')
    + g(path('M0,-60 Q-50,-40 -60,40 Q0,60 60,40 Q50,-40 0,-60Z', '#d9a63a') + circ(0, 52, 10, '#d9a63a'), 497, 250) + rect(630, 160, 115, 190, '#cdd3dc', 10) + thin(650, 190, 725, 190, '#fff', 8))
put(ECH, 'expl.0', title('A sea of free electrons') + ''.join(circ(120 + i * 90, 160 + j * 80, 30, '#c9ced8') for i in range(7) for j in range(3)) + ''.join(dot(165 + i * 90, 200 + j * 80 + ((i + j) % 2) * 14, 7, BLUE) + dot(150 + i * 90, 240 + j * 80, 7, BLUE) for i in range(6) for j in range(2))
    + rect(-10, 420, 820, 200, '#bfe3f5', 0) + circ(400, 330, 30, '#c9ced8') + arrow(420, 355, 480, 420) + T(400, 520, 'an atom at the edge drifts away into the liquid', 's') + T(400, 560, 'blue dots: electrons moving freely', 's'))
put(ECH, 'expl.10', title('Sunshine to useful things') + g(poly([(-90, 40), (90, 40), (70, -40), (-70, -40)], '#3a5aa8') + ''.join(thin(x, -40, x - 10, 40, '#9ab4e8', 2) for x in (-40, 0, 40)), 130, 200, 1.3)
    + ''.join(arrow(220, 220, 340, y) for y in (130, 220, 310)) + g(rect(-50, -30, 100, 60, '#7ab648') + rect(50, -14, 14, 28, INK, 3) + T(0, 8, 'battery', 's'), 420, 130)
    + g(poly([(-60, 40), (0, -40), (60, 40)], '#fff') + T(0, 30, 'salt', 's'), 420, 250) + g(rect(-40, -50, 80, 100, '#bfe3f5', 20) + T(0, 8, 'H2', 't'), 420, 360)
    + T(400, 560, 'midday sunlight is used three ways', 's'))
put(ECH, 'expl.8', title('An electric eel') + rect(-10, 70, 820, 560, '#c9b48a', 0) + path('M90,190 C200,100 300,260 420,190 S620,120 710,200', 'none', 48, '#5d6a4a')
    + dot(100, 180, 6, '#fff6e0') + panel(190, 330, 420, 130, '#fffdf5') + ''.join(rect(210 + k * 26, 350, 18, 90, '#f4d98a', 3) for k in range(15)) + T(400, 500, 'rows of flat cells stacked like coins', 's')
    + T(400, 560, 'each cell makes a little push; together they add up', 's'))
put(ECH, 'expl.3', title('Lemon cells and a torch cell') + ''.join(g(circ(0, 0, 40, '#f6e03a') + circ(0, 0, 26, '#fff6c0') + ''.join(thin(0, 0, 26 * math.cos(math.radians(a)), 26 * math.sin(math.radians(a)), '#f6e03a', 3) for a in range(0, 360, 60)), 90 + k * 100, 200) for k in range(4))
    + circ(540, 200, 26, RED) + T(540, 140, 'LED, faint', 's')
    + g(rect(-22, -50, 44, 100, '#7ab648') + rect(-10, -62, 20, 12, '#999', 3), 470, 400) + circ(640, 400, 38, YEL) + ''.join(thin(640 + dx * 48, 400 + dy * 48, 640 + dx * 66, 400 + dy * 66, '#f2a516', 5) for dx, dy in ((1, 0), (-1, 0), (0, -1), (0, 1), (.7, .7), (-.7, -.7), (.7, -.7), (-.7, .7)))
    + T(640, 490, 'torch bulb, bright', 's') + T(240, 290, 'four lemons', 's') + T(480, 490, 'one AA cell', 's'))

# ---------- electricity and forces ----------
CI, ST, SC, EV, FL, FR2, NO, FI, FO, SP, SM, FF, HT = ('sci.electricity.circuits.L4', 'sci.electricity.static-and-charge.L4', 'sci.electricity.simple-circuits.L4',
    'sci.forces.everyday-forces.L4', 'sci.forces.flight.L4', 'sci.forces.friction.L4', 'sci.forces.normal-force.L4', 'sci.forces.fields.L4',
    'sci.forces.how-toys-work.L4', 'sci.forces.stretching-springs.L4', 'sci.forces.simple-machines.L4', 'sci.forces.four-forces.L4', 'sci.forces.balanced-forces.L4')
def carrow(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 16 * math.cos(a), y2 - 16 * math.sin(a)
    return (thin(x1, y1, hx, hy, col, w) + f'<polygon points="{x2},{y2} {hx - 11 * math.sin(a):.0f},{hy + 11 * math.cos(a):.0f} {hx + 11 * math.sin(a):.0f},{hy - 11 * math.cos(a):.0f}" fill="{col}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
def bulb(x, y, s=1): return g(circ(0, 0, 34, YEL) + rect(-16, 30, 32, 26, GREY, 4) + path('M-12,10 L-6,-6 L0,10 L6,-6 L12,10', 'none', 3) + ''.join(thin(46 * math.cos(a), 46 * math.sin(a), 62 * math.cos(a), 62 * math.sin(a), '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)]), x, y, s)
put(CI, 'expl.20', title('What does a charge do?') + circ(400, 180, 85, '#fffdf5') + T(400, 175, 'electron', 's') + T(400, 215, '−', 't') + T(530, 200, '?', 't')
    + ''.join(circ(x, 360, 24, '#bfe3f5') + T(x, 369, '−', 't') for x in (70, 190, 330)) + circ(450, 360, 24, '#fbd0c6') + T(450, 369, '+', 't')
    + carrow(95, 420, 55, 420, RED, 5) + carrow(165, 420, 205, 420, RED, 5) + carrow(355, 420, 385, 420, BLUE, 5) + carrow(425, 420, 395, 420, BLUE, 5)
    + T(130, 480, 'push apart', 's') + T(390, 480, 'pull together', 's') + bulb(650, 360, 1.1) + T(650, 480, 'glows', 's'))
put(ST, 'expl.10', title('Lightning: a feeler down, a flash up') + g(path('M120,160 Q100,90 180,100 Q200,40 290,70 Q350,20 420,80 Q520,50 540,120 Q620,120 600,180 Q620,230 520,220 Q480,250 400,225 Q330,250 260,225 Q150,240 120,160Z', '#8d97a8'), 0, 30)
    + path('M330,240 L310,300 L345,330 L300,400 L330,440 L320,500', 'none', 4, '#cfd6e8') + path('M345,330 L400,365 L390,430', 'none', 3, '#cfd6e8')
    + path('M362,240 L342,300 L377,330 L332,400 L362,440 L352,500', 'none', 10, '#ffe46a') + ground(500, '#8ac060') + carrow(560, 440, 560, 300, ORANGE) + T(650, 360, 'flash rises', 's') + T(650, 390, 'up the same path', 's') + T(140, 380, 'faint feeler', 's') + T(140, 408, 'comes down first', 's'))
def wire(x, y, w=500): return rect(x, y - 22, w, 44, '#c9803a', 22)
put(SC, 'expl.9', title('Two ways to picture a wire') + wire(150, 170) + ''.join(circ(190 + k * 70, 170, 9, BLUE) for k in range(7)) + carrow(210, 240, 560, 240, BLUE, 5) + T(400, 290, 'dots drift along inside the wire', 's')
    + wire(150, 440) + ''.join(carrow(200 + k * 90, 340 if k % 2 == 0 else 540, 210 + k * 90, 400 if k % 2 == 0 else 480, ORANGE, 5) for k in range(5)) + T(400, 590, 'energy flows in from the space around', 's'))
put(EV, 'expl.4', title('A tug of war nobody wins') + ground(420, '#c9b48a') + thin(400, 420, 400, 330, INK, 5) + poly([(400, 330), (400, 356), (440, 343)], RED) + thin(130, 315, 670, 315, '#a9794a', 8)
    + ''.join(runner(x, 365, RED, -22, 1.2) for x in (150, 240, 330)) + ''.join(runner(x, 365, BLUE, -22, 1.2, -1) for x in (470, 560, 650))
    + T(400, 530, 'equal pulls: the flag stays over the line', 's'))
put(EV, 'expl.7', title('Walking forward') + ground(400, '#c9b48a') + path('M300,330 L420,330 Q470,330 480,375 L480,400 L290,400 L290,360Z', '#4a4a6a') + thin(330, 330, 330, 120, '#d9a273', 30)
    + carrow(420, 450, 260, 450, RED, 8) + T(340, 500, 'foot pushes the ground backward', 's') + carrow(360, 260, 520, 260, GREEN, 8) + T(600, 210, 'friction pushes the', 's') + T(600, 238, 'foot forward', 's'))
def cart(x, y):
    return path(f'M{x},{y} L{x+160},{y} L{x+140},{y+60} L{x+20},{y+60}Z', '#c98a4a') + thin(x + 160, y + 20, x + 250, y + 50, INK, 7) + circ(x + 80, y + 70, 34, '#7a4a2a') + circ(x + 80, y + 70, 8, GREY)
put(HT, 'expl.10', title('Pushes inside a bullock cart') + panel(30, 80, 740, 220) + panel(30, 320, 740, 240) + cart(240, 130) + carrow(490, 180, 590, 180, GREEN, 8) + carrow(330, 255, 280, 255, RED, 5)
    + T(130, 120, 'cart alone', 's') + quad(300, 440, 1.2, '#8a6a4a') + carrow(250, 540, 340, 540, GREEN, 8) + carrow(460, 420, 400, 420, RED, 5) + T(130, 360, 'bullock alone', 's')
    + T(660, 130, 'green: forward push', 's') + T(660, 160, 'red: backward push', 's'))
put(NO, 'expl.11', title('Two pairs of forces') + circ(375, 900, 440, '#7cc4ee') + rect(220, 280, 310, 24, '#a9794a', 4) + rect(300, 170, 150, 36, RED, 4)
    + carrow(340, 276, 340, 210, BLUE, 7) + carrow(410, 212, 410, 276, BLUE, 7) + carrow(430, 110, 430, 166, ORANGE, 7) + carrow(440, 560, 440, 468, ORANGE, 7)
    + T(318, 250, 'table pushes book up', 's', 'end') + T(430, 250, 'book pushes table down', 's', 'start') + T(460, 140, 'Earth pulls book down', 's', 'start') + T(485, 520, 'book pulls Earth up', 's', 'start')
    + T(400, 585, 'blue pair: book and table    orange pair: book and Earth', 's'))
def swimmer(): return circ(60, -10, 16, '#d9a273') + el(0, 4, 50, 14, '#4aa3df') + thin(-45, 6, -85, 20, INK, 7)
def squid(): return path('M60,0 Q0,-50 -40,0 Q0,50 60,0Z', '#e8836b') + ''.join(thin(-40, dy, -85, dy * 1.6, '#e8836b', 6) for dy in (-10, 0, 10)) + dot(25, -8, 5)
def rocket(): return path('M0,-70 Q30,-30 24,40 L-24,40 Q-30,-30 0,-70Z', '#f0f0f5') + poly([(-24, 20), (-48, 56), (-24, 40)], RED) + poly([(24, 20), (48, 56), (24, 40)], RED) + circ(0, -18, 11, SKY)
put(NO, 'expl.13', title('Push back, get pushed forward') + ''.join(panel(30 + k * 190, 90, 175, 400) + T(117 + k * 190, 130, nm, 's') for k, nm in enumerate(('swimmer', 'crow', 'squid', 'rocket')))
    + g(swimmer(), 117, 290, .8) + carrow(80, 350, 40, 350, BLUE, 6) + carrow(130, 230, 170, 230, RED, 6)
    + bird(310, 290, .85, '#3a3a48', 1, 25, 30) + carrow(260, 380, 235, 380, BLUE, 6) + carrow(320, 230, 355, 230, RED, 6)
    + g(squid(), 500, 290, .85) + carrow(440, 380, 415, 380, BLUE, 6) + carrow(530, 230, 565, 230, RED, 6)
    + g(rocket(), 687, 270, 1.2) + carrow(687, 360, 687, 420, BLUE, 6) + carrow(740, 300, 740, 240, RED, 6)
    + T(400, 540, 'blue: what each one pushes back    red: the push on it', 's'))
def turtle(x, y, s=1): return g(el(0, 0, 52, 36, '#4f8a4a') + circ(60, -4, 15, '#7a9a58') + el(-14, -40, 30, 11, '#7a9a58', -30) + el(-14, 40, 30, 11, '#7a9a58', 30) + el(30, -34, 22, 8, '#7a9a58', -20) + el(30, 36, 22, 8, '#7a9a58', 20) + dot(66, -8, 3), x, y, s)
def fieldlines(x0, x1, ys): return ''.join(f'<path d="M{x0},{y} Q{(x0+x1)/2},{y+(60 if i % 2 else -60)} {x1},{y}" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' for i, y in enumerate(ys))
put(FI, 'expl.10', title('A hatchling and the Earth field') + rect(-10, 80, 820, 540, '#4aa3df', 0) + fieldlines(30, 770, (180, 250, 320, 390, 460, 530)) + turtle(400, 320, 2.2) + T(400, 580, 'faint field lines pass through the water and the turtle', 's'))
def shark(x, y, s=1): return g(el(0, 0, 100, 32, '#7f95a8') + poly([(-90, 0), (-150, -40), (-130, 0), (-150, 40)], '#7f95a8') + poly([(-10, -30), (30, -78), (50, -28)], '#7f95a8') + el(10, 18, 80, 10, '#e6edf2') + dot(62, -8, 4), x, y, s)
put(FI, 'expl.18', title('A shark senses a hidden fish') + rect(-10, 80, 820, 270, '#7cc4ee', 0) + rect(-10, 350, 820, 270, '#e8d49a', 0) + shark(300, 200, 1.4)
    + el(520, 400, 70, 15, '#a98a5a') + ''.join(f'<path d="M{520-r},400 Q520,{400-r*.9} {520+r},400" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="3 8" stroke-linecap="round"/>' for r in (100, 150, 200)) + T(520, 480, 'flatfish under the sand', 's') + T(400, 570, 'faint rings of electric field around its body', 's'))
put(FF, 'expl.15', title('Passing a ball makes a push') + rect(-10, 410, 820, 210, '#d9eef7', 0) + runner(160, 400, RED, 0, 1.3) + runner(640, 400, BLUE, 0, 1.3, -1) + circ(400, 270, 22, ORANGE)
    + carrow(250, 250, 360, 266, GREEN, 5) + carrow(110, 450, 50, 450, INK, 5) + carrow(690, 450, 750, 450, INK, 5) + ''.join(circ(110 + k * 190, 530, 26, c) + T(110 + k * 190, 585, nm, 's') for k, (nm, c) in enumerate((('photon', YEL), ('gluon', GREEN), ('W', BLUE), ('Z', PURPLE)))))
def gear(cx, cy, r, n, f='#c98a3a'):
    pts = [(round(cx + (r + (8 if k % 2 == 0 else 0)) * math.cos(math.pi * k / n)), round(cy + (r + (8 if k % 2 == 0 else 0)) * math.sin(math.pi * k / n))) for k in range(2 * n)]
    return poly(pts, f) + circ(cx, cy, r * .25, '#f1d9a8')
put(SM, 'expl.11', title('The Antikythera mechanism') + rect(190, 90, 420, 440, '#a8743a', 18) + rect(214, 114, 372, 392, '#c98a3a', 10) + circ(400, 220, 90, '#e8cf8a') + ring(400, 220, 70, 'none', 3) + ring(400, 220, 45, 'none', 3) + thin(400, 220, 440, 190, INK, 5)
    + gear(300, 400, 46, 16) + gear(420, 410, 62, 22) + gear(525, 380, 34, 12) + gear(340, 330, 26, 10) + T(400, 575, 'bronze gears and a dial, over 2,000 years old', 's'))

# ---------- ecology and environment ----------
CY, IN, BI, PO, FC, EG, CA, PU, SO = ('sci.ecology.cycles-and-decomposers.L4', 'sci.ecology.interdependence.L4', 'sci.ecology.biodiversity.L4', 'sci.ecology.populations.L4',
    'sci.ecology.food-chains.L4', 'sci.energy.engines-and-fridges.L4', 'sci.environment.caring.L4', 'sci.environment.pollution.L4', 'sci.energy.sources-and-saving.L4')
def tree(x, y, h=150, f=DGREEN): return thin(x, y, x, y - h, '#7a4a2a', 18) + circ(x, y - h - 20, h * .42, f) + circ(x - h * .3, y - h * .8, h * .28, f) + circ(x + h * .3, y - h * .8, h * .28, f)
def cloud(x, y, s=1): return g(el(0, 0, 60, 26, '#fff') + el(-34, 10, 34, 20, '#fff') + el(36, 10, 38, 20, '#fff'), x, y, s)
def raindrops(x0, x1, y0, y1, n=7): return ''.join(thin(x0 + (x1 - x0) * k / n, y0 + (k % 3) * 14, x0 + (x1 - x0) * k / n - 8, y0 + 24 + (k % 3) * 14, BLUE, 4) for k in range(n))
def cow(x, y, s=1, dead=False):
    if dead: return g(el(0, 0, 66, 30, '#efe6d0') + ''.join(path(f'M{rx},-24 Q{rx+14},0 {rx},24', 'none', 3) for rx in (-36, -18, 0, 18, 36)) + el(74, 4, 22, 16, '#efe6d0') + thin(-70, 10, -96, 40, INK, 5), x, y, s)
    return g(el(0, 0, 60, 32, '#efe6d0') + el(70, -10, 24, 20, '#efe6d0') + el(-20, -6, 16, 14, '#6b4a3a') + dot(78, -16, 3) + ''.join(thin(lx, 24, lx, 70, INK, 7) for lx in (-40, -16, 22, 46)), x, y, s)
def dog(x, y, s=1, flip=1): return quad(x, y, s * .5, '#b08a5a', flip)
def vulture(x, y, s=1): return g(el(0, 0, 36, 22, '#4a3a30') + circ(40, -16, 11, '#d9a0a0') + poly([(48, -18), (66, -10), (48, -8)], YEL) + thin(-8, 20, -10, 50, INK, 4) + thin(8, 20, 10, 50, INK, 4), x, y, s)
def layer_scene(x, thick, col, label, sub, w=240):
    return panel(x, 90, w, 400) + tree(x + 60, 270, 110) + tree(x + 170, 270, 130) + rect(x + 10, 270, w - 20, 16 + thick, col, 4) + rect(x + 10, 286 + thick, w - 20, 190 - thick, '#a9794a', 4) + T(x + w / 2, 520, label, 's') + T(x + w / 2, 548, sub, 's')
put(CY, 'expl.6', title('How much leaf litter piles up?') + layer_scene(30, 4, '#8a6a30', 'warm and wet forest', 'thin layer: eaten fast', 240) + layer_scene(280, 50, '#8a6a30', 'cold forest', 'thick layer', 240) + layer_scene(530, 110, '#3a2a1a', 'waterlogged bog', 'dark peat', 240))
put(CY, 'expl.7', title('Inside a termite mound') + rect(-10, 440, 820, 180, '#a9794a', 0) + path('M180,440 Q220,160 400,110 Q580,160 620,440Z', '#c9905a') + path('M300,440 Q300,320 400,300 Q500,320 500,440Z', '#7a8a7a') + ''.join(el(330 + (k % 4) * 45, 360 + (k // 4) * 35, 18, 11, '#e8e0d0') for k in range(8))
    + ''.join(el(x, y, 14, 7, '#e8c26a') for x, y in ((380, 410), (440, 410), (420, 335), (360, 340))) + ''.join(rect(x, y, 14, 8, '#7a4a2a', 2) for x, y in ((220, 400), (250, 380), (560, 390), (590, 410)))
    + T(20, 330, 'chewed plant bits', 's', 'start') + T(590, 250, 'grey fungus garden', 's', 'start') + T(400, 560, 'workers tend the fungus that digests the plants', 's'))
def soil(): return rect(-10, 330, 820, 290, '#a9794a', 0) + rect(-10, 300, 820, 30, '#6b4a2a', 0)
def roots(x, n=4): return ''.join(path(f'M{x},330 Q{x-30+k*20},{400+k*15} {x-50+k*35},{470+k*10}', 'none', 5, '#e8d9b8') for k in range(n))
put(IN, 'expl.2', title('A forest floor soaks up rain') + soil() + raindrops(40, 760, 90, 180, 14) + tree(150, 300, 150) + tree(610, 300, 160) + roots(150) + roots(610) + ''.join(path(f'M{x},330 L{x+10},{y}', 'none', 14, '#7a5230') for x, y in ((300, 460), (440, 480)))
    + carrow(480, 400, 700, 540, BLUE, 5) + path('M690,545 Q740,560 780,545', 'none', 10, BLUE) + T(120, 580, 'water sinks slowly, feeding a spring', 's', 'start') + T(400, 318, 'litter', 's'))
put(IN, 'expl.1', title('Soil animals and rain') + soil() + raindrops(40, 360, 90, 180, 6) + path('M470,330 Q500,170 540,150 Q580,170 610,330Z', '#c9905a') + ''.join(path(f'M{x},300 L{x},{y}', 'none', 12, '#7a5230') for x, y in ((120, 470), (240, 500), (330, 440))) + tree(180, 300, 140)
    + roots(180, 3) + path('M520,330 Q540,380 600,400', 'none', 12, '#7a5230') + path('M520,360 q40,10 60,0 q10,-14 -10,-20', 'none', 10, GREEN) + carrow(240, 340, 240, 440, BLUE, 5) + T(540, 140, 'termite mound', 's') + T(400, 575, 'tunnels carry rain deep down', 's'))
put(IN, 'expl.5', title('Forests help make rain') + rect(-10, 450, 820, 170, '#7ab648', 0) + ''.join(tree(x, 450, 90, DGREEN) for x in (80, 170, 260, 350)) + ''.join(carrow(x, 330, x, 250, BLUE, 5) for x in (120, 220, 320)) + cloud(220, 190, 1.5) + cloud(480, 170, 1.2) + path('M520,450 L620,330 L720,450Z', '#9a8a6a')
    + path('M600,450 L700,360 L790,450Z', '#8a7a5a') + raindrops(540, 700, 230, 300, 5) + T(220, 520, 'water vapour rises from leaves', 's') + T(620, 520, 'rain falls on hills downwind', 's'))
put(BI, 'expl.15', title('A camera trap names each tiger') + rect(-10, 440, 820, 180, '#7ab648', 0) + g(thin(0, 0, 0, 330, '#7a4a2a', 36), 120, 440) + g(rect(-24, -20, 48, 40, '#2f3340', 6) + circ(14, 0, 9, '#9ab4e8'), 130, 250) + quad(400, 400, 1.7, ORANGE)
    + ''.join(thin(360 + k * 30, 335, 360 + k * 30 - 10, 380, INK, 7) for k in range(5)) + panel(580, 90, 90, 120) + panel(690, 90, 90, 120) + ''.join(thin(600 + k * 16, 110, 612 + k * 16, 190, INK, 5) for k in range(4)) + ''.join(thin(712 + k * 16, 110, 704 + k * 16, 190, INK, 5) for k in range(4))
    + T(625, 240, 'photo 1', 's') + T(735, 240, 'photo 2', 's') + T(680, 275, 'different stripes,', 's') + T(680, 303, 'different tigers', 's'))
put(BI, 'expl.21', title('A tiger and deer pass under a road') + rect(-10, 500, 820, 120, '#7ab648', 0) + rect(-10, 170, 820, 42, '#6a6a76', 0) + ''.join(rect(x, 212, 36, 288, '#b8b8c0', 4) for x in (120, 360, 600)) + ''.join(tree(x, 500, 110, DGREEN) for x in (60, 250, 480, 740))
    + quad(250, 460, 1, ORANGE) + ''.join(quad(x, 470, .8, '#a9794a') for x in (440, 520, 600)) + ''.join(rect(x, 150, 60, 20, c, 6) for x, c in ((200, RED), (500, BLUE))) + T(400, 580, 'the road is raised so animals walk below', 's'))
put(BI, 'expl.16', title('A sacred grove among farms') + rect(-10, 250, 820, 370, '#c9d88a', 0) + ''.join(rect(-10, 290 + k * 70, 820, 36, c, 0) for k, c in enumerate(('#e8d27a', '#9ac35a', '#e8d27a', '#9ac35a')))
    + path('M270,330 Q250,170 400,150 Q560,170 540,330 Q420,370 270,330Z', DGREEN) + ''.join(tree(x, 340, 80, '#2f6a2a') for x in (320, 400, 480)) + g(rect(-24, -16, 48, 32, '#a8a8b0', 4) + poly([(-30, -16), (0, -40), (30, -16)], '#8a8a92'), 400, 350) + g(bird(0, 0, .6, '#3a3a48', 1, 55, 20), 650, 120)
    + T(400, 580, 'a small patch of old forest saved around a shrine', 's'))

put(CY, 'expl.8', title('Where the vultures used to circle') + rect(-10, 430, 820, 190, '#c9b48a', 0) + cow(330, 500, 1.3, True) + ''.join(dog(x, 520, 1.3, f) for x, f in ((520, -1), (600, -1), (180, 1), (110, 1))) + T(400, 150, 'empty sky', 's') + T(400, 580, 'dogs gather at the dead cow', 's'))
put(PO, 'expl.20', title('Fewer vultures, more dogs') + rect(-10, 450, 820, 170, '#c9b48a', 0) + thin(220, 450, 220, 200, '#7a4a2a', 22) + thin(220, 260, 140, 200, '#7a4a2a', 12) + thin(220, 240, 300, 190, '#7a4a2a', 12) + vulture(215, 180, 1.2)
    + cow(520, 500, 1.2, True) + ''.join(dog(x, 530, 1.2, f) for x, f in ((420, 1), (640, -1), (700, -1))) + T(220, 330, 'one vulture', 's') + T(560, 400, 'dogs around a dead cow', 's'))
put(BI, 'expl.7', title('With vultures and without') + panel(30, 90, 350, 440) + panel(420, 90, 350, 440) + rect(40, 400, 330, 120, '#c9b48a', 8) + rect(430, 400, 330, 120, '#c9b48a', 8) + cow(205, 440, .8, True) + ''.join(vulture(x, y, .8) for x, y in ((90, 380), (150, 350), (260, 350), (320, 380)))
    + cow(595, 440, .8, True) + ''.join(dog(x, 490, .9, f) for x, f in ((470, 1), (700, -1))) + T(205, 140, 'clean bones quickly', 's') + T(595, 140, 'rotting carcass, dogs', 's'))
def houses(x, y, n, rows): return ''.join(rect(x + (k % n) * 30, y + (k // n) * 30, 22, 22, '#e8c26a', 3) for k in range(n * rows))
put(CA, 'expl.1', title('100 homes share one tank') + circ(160, 300, 80, '#7cc4ee') + T(160, 306, 'tank', 's') + houses(300, 160, 10, 10) + rect(300, 160, 22, 22, '#e8c26a', 3)
    + circ(450, 130, 24, ORANGE) + T(450, 138, '+', 't') + T(600, 138, 'one home takes extra', 's') + T(400, 540, 'a tiny minus from each of 100 homes', 's') + ''.join(T(311 + k * 30, 175, '−', 's') for k in range(0)))
put(CA, 'expl.6', title('A thirsty sapling') + rect(-10, 300, 820, 320, '#a9794a', 0) + rect(250, 300, 300, 140, '#8a5a30', 6) + thin(400, 300, 400, 130, '#6fae48', 10) + ''.join(lf(400 + s2 * 45, y, 40, 16, -s2 * 25) for s2, y in ((-1, 170), (1, 210), (-1, 250))) + ''.join(carrow(400 + s2 * 70, 150, 400 + s2 * 110, 80, BLUE, 5) for s2 in (-1, 1))
    + ''.join(path(f'M400,440 Q{400+s2*30},{470} {400+s2*60},{450}', 'none', 5, '#e8d9b8') for s2 in (-1, 1)) + ''.join(carrow(400 + s2 * 150, 480, 400 + s2 * 80, 450, BLUE, 4) for s2 in (-1, 1)) + raindrops(60, 740, 220, 260, 12)
    + T(400, 570, 'leaves lose a lot of water, short roots take in little', 's'))
put(PU, 'expl.1', title('River from above: pipe or many streams?') + rect(-10, 430, 820, 200, '#c9b48a', 0) + path('M-10,260 Q200,220 400,290 T820,300 L820,430 L-10,430Z', '#7cc4ee')
    + ''.join(thin(x, 500, x + 10, 400, '#8a6a3a', 7) for x in (300, 400, 500, 600, 700)) + rect(40, 130, 140, 80, '#8a8a98', 6) + rect(100, 85, 26, 45, '#8a8a98', 2) + thin(110, 210, 110, 270, '#6a5a3a', 12)
    + T(200, 170, 'factory', 's', 'start') + T(130, 330, 'one pipe', 's') + T(500, 560, 'many thin brown streams from fields and roads', 's'))
put(PU, 'expl.9', title('Cleaning up an oil spill') + rect(-10, 280, 820, 340, '#4aa3df', 0) + g(poly([(-110, 0), (110, 0), (80, 50), (-80, 50)], '#5a5a68') + rect(-60, -40, 80, 40, '#e8e8f0', 4), 200, 290) + ''.join(el(150 + k * 48, 365 + (k % 2) * 10, 50, 12, '#1f1f28') for k in range(5))
    + '<ellipse cx="270" cy="372" rx="190" ry="48" fill="none" stroke="#f28c28" stroke-width="12" stroke-dasharray="26 8"/>' + g(poly([(-60, 0), (60, 0), (46, 34), (-46, 34)], '#e8e8f0') + rect(-10, -30, 30, 30, '#8a8a98', 3), 600, 340) + dashed(550, 360, 440, 372)
    + T(270, 470, 'orange boom keeps the oil in one place', 's') + T(600, 410, 'small boat skims it off', 's') + T(400, 570, 'the leaking ship is the source', 's'))
put(EG, 'expl.18', title('Where does the scooter\'s power come from?') + rect(-10, 500, 820, 120, '#8ac060', 0) + rect(40, 330, 100, 170, '#e8d9b8', 6) + rect(70, 380, 40, 40, '#fff', 6) + g(circ(-40, 20, 24, '#2f3340') + circ(70, 20, 24, '#2f3340') + path('M-40,20 L0,-40 L40,-40 L70,20', 'none', 8, '#4aa3df'), 220, 470)
    + dashed(110, 400, 330, 250) + ''.join(g(thin(0, 0, 0, -90, INK, 6) + thin(-30, -70, 30, -70, INK, 5) + thin(-20, -45, 20, -45, INK, 5), x, 500) for x in (320, 480)) + dashed(330, 260, 480, 260) + dashed(480, 260, 640, 330)
    + ''.join(g(path('M-24,0 Q-14,-50 -30,-90 L30,-90 Q14,-50 24,0Z', '#cfd3da'), x, 500) for x in (640, 720)) + rect(560, 440, 60, 60, '#8a8a98', 4) + T(400, 570, 'plug, pylons, then a power station', 's'))
put(SO, 'expl.7', title('Steam, water or wind spins the turbine') + rect(180, 230, 260, 24, '#9a9aa8', 6) + g(''.join(poly([(0, 0), (60 * math.cos(math.radians(a)) - 14, 60 * math.sin(math.radians(a))), (60 * math.cos(math.radians(a)) + 14, 60 * math.sin(math.radians(a)))], '#c9ced8') for a in range(0, 360, 60)) + circ(0, 0, 14, '#8a8a98'), 220, 242, 1.2)
    + rect(430, 190, 150, 100, '#4aa3df', 12) + ''.join(thin(450 + k * 22, 205, 450 + k * 22, 275, ORANGE, 5) for k in range(6)) + rect(440, 175, 20, 14, '#fff', 2) + circ(505, 240, 26, RED) + circ(560, 240, 14, '#2f3340')
    + thin(580, 240, 640, 240, INK, 4) + thin(640, 240, 640, 420, INK, 4) + g(thin(0, 0, 0, -140, INK, 6) + thin(-40, -110, 40, -110, INK, 5) + thin(-30, -70, 30, -70, INK, 5), 640, 520) + ''.join(carrow(60, 150 + k * 90, 150, 200 + k * 40, c, 6) + T(40, 144 + k * 90, nm, 's', 'start') for k, (nm, c) in enumerate((('steam', GREY), ('water', BLUE), ('wind', GREEN))))
    + T(500, 330, 'magnet spins inside coils', 's') + T(500, 358, 'and makes electricity', 's') + T(220, 330, 'turbine', 's'))

# ---------- Earth, space, genes, farm ----------
DN, FE, TR, DA, SL, FT, GE, NU, WF, EL2 = ('sci.day-night-seasons.day-and-night.L4', 'sci.community.festivals.L4', 'sci.community.transport-and-communication.L4',
    'sci.genetics.dna-and-rna.L4', 'sci.evolution.story-of-life.L4', 'sci.evolution.family-tree-of-life.L4', 'sci.frontiers.gene-editing.L4', 'sci.food.nutrients.L4',
    'sci.food.where-food-comes-from.L4', 'sci.energy.energy-in-living-things.L4')
def earth(x, y, r=28, tilt=0): return g(circ(0, 0, r, BLUE) + path(f'M{-r*.6},{-r*.3} Q0,{-r*.8} {r*.5},{-r*.2} Q{r*.2},{r*.2} {-r*.2},{r*.4}Z', GREEN, 3), x, y, 1, tilt)
put(DN, 'expl.5', title('One spin is not quite one day') + ring(400, 330, 190, 'none', 4, '#9aa3b8') + circ(400, 330, 40, '#ffd84a') + earth(400, 520) + earth(500, 500)
    + carrow(400, 485, 400, 400, GREEN, 5) + carrow(500, 465, 500, 380, GREEN, 5) + carrow(500, 465, 450, 372, ORANGE, 5) + dashed(400, 520, 400, 100) + '<path d="M500,425 A60,60 0 0 0 476,430" fill="none" stroke="#1f2440" stroke-width="3"/>'
    + T(200, 100, 'toward a faraway star', 's', 'start') + T(335, 336, 'Sun', 's', 'end') + T(400, 590, 'after one spin the Earth has moved on, so it turns a little more to face the Sun', 's'))
def calendar(x, y): return rect(x, y, 200, 170, '#fff', 8) + rect(x, y, 200, 36, RED, 8) + ''.join(rect(x + 14 + (k % 5) * 36, y + 52 + (k // 5) * 36, 28, 26, '#f4efe0', 3) for k in range(15)) + ring(x + 14 + 14 + 3 * 36, y + 52 + 13 + 36, 20, 'none', 4, RED) + ring(x + 14 + 14, y + 52 + 13 + 72, 20, 'none', 4, RED)
put(FE, 'expl.8', title('A slow wobble of the Earth') + g(poly([(-30, 0), (30, 0), (4, 120), (-4, 120)], ORANGE) + rect(-8, -50, 16, 52, '#7a4a2a', 3), 130, 330, 1, 18) + '<ellipse cx="120" cy="270" rx="60" ry="14" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 7"/>'
    + earth(400, 300, 60) + '<ellipse cx="400" cy="205" rx="30" ry="9" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 7"/>' + thin(400, 300, 400, 235, INK, 4) + calendar(560, 220)
    + T(130, 470, 'a leaning top', 's') + T(130, 498, 'traces a slow circle', 's') + T(400, 470, 'the Earth does the same', 's') + T(400, 498, 'very slowly', 's') + T(660, 440, '22 December and', 's') + T(660, 468, '14 January', 's'))
put(FE, 'expl.17', title('Sun, Earth and Jupiter') + circ(400, 300, 30, '#ffd84a') + ring(400, 300, 90, 'none', 3, '#9aa3b8') + circ(490, 300, 12, BLUE) + ring(400, 300, 230, 'none', 3, '#9aa3b8') + ''.join(thin(400 + 130 * math.cos(math.radians(30 * k)), 300 + 130 * math.sin(math.radians(30 * k)), 400 + 230 * math.cos(math.radians(30 * k)), 300 + 230 * math.sin(math.radians(30 * k)), '#9aa3b8', 2) for k in range(12)) + circ(630, 300, 20, ORANGE)
    + T(490, 336, 'Earth', 's') + T(630, 345, 'Jupiter', 's') + T(400, 560, 'Jupiter\'s wide orbit is divided into twelve parts', 's'))
put(TR, 'expl.15', title('A satellite reaches villages') + circ(400, 90, 24, '#c9ced8') + rect(340, 70, 40, 40, '#4a6ab8', 2) + rect(420, 70, 40, 40, '#4a6ab8', 2) + poly([(380, 110), (420, 110), (700, 480), (100, 480)], '#fff6c0') + rect(-10, 480, 820, 140, '#8ac060', 0)
    + ''.join(g(path('M-22,0 Q0,-40 22,0Z', '#e8e8f0') + thin(0, 0, 0, 30, INK, 5) + rect(-30, 28, 60, 8, '#8a6a3a', 2), x, 505) for x in (160, 300, 440, 580, 700)) + T(400, 595, 'one satellite, many villages', 's'))
# ---------- genes ----------
put(DA, 'expl.6', title('Winding DNA up small') + thin(60, 150, 330, 150, INK, 4) + ''.join(circ(x, 150, 18, '#cfe8ff') for x in (120, 190, 260)) + path('M60,150 Q90,120 120,150 Q150,180 190,150 Q230,120 260,150 Q290,180 330,150', 'none', 5, RED) + T(190, 220, 'thread round spools', 's')
    + carrow(350, 150, 430, 150, INK, 5) + g(path('M-20,-90 L20,50 L-20,50Z', '#c27ae8') + path('M20,-90 L-20,50 L20,50Z', '#c27ae8') + circ(0, 0, 10, '#fff6e0'), 520, 150) + T(520, 260, 'chromosome', 's')
    + panel(40, 290, 720, 290) + T(400, 325, 'DNA in one cell (bars not to scale)', 's') + ''.join(rect(160 + k * 220, 530 - h, 80, h, c, 6) + T(200 + k * 220, 560, nm, 's') for k, (h, c, nm) in enumerate(((20, '#c27ae8', 'human'), (100, '#7ab648', 'onion'), (190, '#f6c744', 'mountain plant')))))
put(DA, 'expl.14', title('Same DNA, different switches lit') + panel(30, 90, 350, 450) + panel(420, 90, 350, 450)
    + g(circ(0, 0, 60, '#f4e0c0') + ''.join(thin(60 * math.cos(math.radians(a)), 60 * math.sin(math.radians(a)), 120 * math.cos(math.radians(a)), 120 * math.sin(math.radians(a)), '#7a6a8a', 6) for a in range(0, 360, 60)) + circ(0, 0, 22, '#c9a0e8'), 205, 260)
    + g(el(0, 0, 130, 60, '#e8c9a8') + circ(0, 0, 24, '#c9a0e8'), 595, 260) + T(205, 150, 'nerve cell', 's') + T(595, 150, 'skin cell', 's')
    + ''.join(circ(85 + k * 40, 430, 14, YEL if on else GREY) for k, on in enumerate((1, 0, 1, 1, 0, 0, 1))) + ''.join(circ(475 + k * 40, 430, 14, YEL if on else GREY) for k, on in enumerate((0, 1, 0, 0, 1, 1, 0)))
    + T(205, 500, 'a different set of switches on', 's') + T(595, 500, 'a different set of switches on', 's'))
put(DA, 'expl.7', title('Where is a gene?') + rect(60, 250, 680, 36, '#cfe8ff', 18) + ''.join(thin(80 + k * 16, 250, 80 + k * 16, 286, INK, 2) for k in range(40)) + ''.join(rect(x, 238, w, 60, c, 8) for x, w, c in ((110, 120, '#f6c744'), (200, 140, '#7ab648'), (480, 150, '#e8836b')))
    + dashed(170, 238, 170, 190) + dashed(270, 298, 270, 340) + dashed(555, 238, 555, 190) + T(170, 170, 'gene A', 's') + T(270, 370, 'gene B overlaps A', 's') + T(555, 170, 'gene C', 's') + path('M560,300 Q500,350 330,300', 'none', 4) + T(480, 400, 'switches far away control it', 's') + T(400, 500, 'where does a gene begin and end?', 't'))
put(SL, 'expl.3', title('A single folded strand of RNA') + path('M200,430 C130,300 240,200 330,250 C420,300 330,380 280,330 C240,290 300,230 400,230 C520,230 560,330 480,380 C430,410 380,380 420,340', 'none', 14, '#e8836b')
    + ''.join(circ(200 + k * 24, 460 + (k % 2) * 8, 11, c) for k, c in enumerate((RED, BLUE, GREEN, YEL, RED, GREEN, BLUE, YEL))) + T(300, 540, 'one end: a row of four-coloured letters', 's')
    + path('M600,300 L690,260', 'none', 8, GREY) + thin(480, 380, 640, 285, INK, 3) + path('M590,260 L640,330', 'none', 8, '#e8836b') + T(580, 440, 'other end cuts a strand', 's'))
put(SL, 'expl.6', title('Tiny sea cells made the red stripes') + rect(-10, 90, 820, 140, '#4aa3df', 0) + ''.join(circ(80 + k * 90, 150, 12, '#4fc86a') for k in range(8)) + ''.join(circ(100 + k * 100, 195, 6, '#fff') for k in range(7)) + rect(180, 300, 440, 200, '#9a9aa8', 8)
    + ''.join(rect(180, 310 + k * 36, 440, 14 + (k % 2) * 6, '#c0453a' if k % 2 == 0 else '#4a4a58') for k in range(5)) + T(500, 285, 'banded iron rock', 's') + carrow(250, 235, 250, 290, GREEN, 6) + T(280, 262, 'oxygen made iron rust', 's', 'start') + T(400, 570, 'oxygen bubbles rusted iron in the sea into red stripes', 's'))
put(FT, 'expl.15', title('A tree with threads between branches') + path('M400,540 L400,330', 'none', 22, '#7a4a2a') + ''.join(path(f'M400,{330 - k * 10} Q{400 + s * 60},{300 - k * 10} {400 + s * 150},{220 - k * 20}', 'none', 12 - k, '#7a4a2a') for k in (0, 1) for s in (-1, 1))
    + ''.join(thin(400 + s * x1, y1, 400 + s * x2, y2, '#e8836b', 3) for s in (-1, 1) for x1, y1, x2, y2 in ((70, 290, 100, 270), (100, 260, 70, 300))) + path('M250,230 Q290,160 330,120', 'none', 8, '#7a4a2a') + path('M550,230 Q510,160 470,120', 'none', 8, '#7a4a2a')
    + path('M330,120 Q400,200 470,120', 'none', 10, GREEN) + thin(230, 200, 250, 215, ORANGE, 4) + thin(570, 200, 550, 215, ORANGE, 4) + T(400, 580, 'branches can swap threads or even fuse', 's'))

# ---------- body, food, forces, genes ----------
def sugar(x, y): return circ(x, y, 14, '#fff') + T(x, y + 6, 'S', 's')
put(NU, 'expl.5', title('A flame and a cell burn sugar') + panel(30, 90, 350, 400) + panel(420, 90, 350, 400) + g(path('M0,-70 C30,-30 40,0 0,30 C-40,0 -30,-30 0,-70Z', ORANGE) + path('M0,-30 C14,-10 16,6 0,20 C-16,6 -14,-10 0,-30Z', YEL), 205, 270, 1.6)
    + g(el(0, 0, 90, 70, '#f4e0c0') + circ(-20, 0, 24, '#c9a0e8') + ''.join(el(40, y, 18, 8, RED) for y in (-20, 10, 30)), 595, 270)
    + ''.join(T(x, 150, 'sugar + oxygen in', 's') for x in (205, 595)) + ''.join(T(x, 440, 'carbon dioxide, water, heat out', 's') for x in (205, 595)) + T(205, 520, 'one fast step', 's') + T(595, 520, 'many small steps', 's'))
put(WF, 'expl.6', title('From wheat to atta') + path('M120,500 L120,200', 'none', 8, '#c9a63a') + ''.join(el(120 + s2 * 14, 150 + k * 22, 9, 16, '#e8c04a', s2 * 20) for k in range(5) for s2 in (-1, 1))
    + g(el(0, 40, 130, 60, '#a8a8b0') + el(0, -20, 130, 60, '#c8c8d0') + rect(-20, -90, 40, 40, '#8a8a98', 4), 520, 300) + ''.join(dot(500 + k * 14, 150 + (k % 2) * 12, 6, '#d9a63a') for k in range(4)) + carrow(500, 200, 500, 250, INK, 5)
    + g(path('M-60,0 Q0,40 60,0 L40,36 L-40,36Z', '#f4efe0'), 700, 400) + carrow(590, 340, 660, 380, INK, 5) + T(120, 540, 'wheat stalk', 's') + T(520, 470, 'stone chakki', 's') + T(700, 450, 'atta', 's'))
put(WF, 'expl.7', title('Grain travels from godown to town') + rect(40, 250, 300, 220, '#d8c9a8', 8) + poly([(40, 250), (190, 170), (340, 250)], '#a9794a') + ''.join(rect(60 + k * 56, 400, 48, 56, '#e8d9b8', 6) for k in range(5)) + ''.join(rect(90 + k * 56, 344, 48, 56, '#e8d9b8', 6) for k in range(4))
    + rect(420, 350, 200, 70, '#4aa3df', 8) + rect(620, 366, 80, 54, '#4aa3df', 8) + circ(460, 430, 22, '#2f3340') + circ(560, 430, 22, '#2f3340') + circ(660, 430, 22, '#2f3340') + ''.join(rect(440 + k * 50, 320, 40, 30, '#e8d9b8', 4) for k in range(3))
    + thin(40, 500, 760, 500, INK, 6) + ''.join(thin(x, 495, x, 510, INK, 3) for x in range(60, 760, 40)) + T(190, 150, 'godown', 's') + T(520, 300, 'lorry', 's') + T(400, 560, 'sacks are carried by lorry and train', 's'))
put(EL2, 'expl.19', title('Eating grain directly or through chickens') + panel(30, 90, 350, 440) + panel(420, 90, 350, 440) + rect(60, 150, 290, 90, '#e8d27a', 8) + ''.join(circ(80 + k * 30, 380, 14, '#fff') for k in range(10)) + carrow(205, 250, 205, 340, INK, 5) + T(205, 200, 'grain field', 's')
    + rect(450, 150, 290, 90, '#e8d27a', 8) + bird(520, 300, .7, '#c98a4a', 1, 30, 40) + bird(640, 300, .7, '#c98a4a', 1, 30, 40) + circ(595, 450, 18, '#fff') + carrow(595, 245, 595, 290, INK, 5) + carrow(595, 360, 595, 415, INK, 5) + T(205, 500, 'ten plates', 's') + T(595, 500, 'one plate', 's'))

# ---------- limbs, animals, forces ----------
LIMB_COL = ('#e8836b', '#f6c744', '#4aa3df')
def bone(x1, y1, x2, y2, c, w=18): return thin(x1, y1, x2, y2, INK, w + 6) + thin(x1, y1, x2, y2, c, w) + circ(x1, y1, w / 2 + 3, c) + circ(x2, y2, w / 2 + 3, c)
def limbs_scene():
    h, r, f = LIMB_COL
    arm = bone(0, 0, 0, 90, h) + bone(0, 90, -10, 170, r, 12) + bone(10, 90, 14, 170, r, 12) + ''.join(bone(0 + k * 8, 175, k * 12, 215, f, 6) for k in (-2, -1, 0, 1, 2))
    bat = bone(0, 0, 10, 60, h) + bone(10, 60, 30, 130, r, 10) + ''.join(bone(30, 130, 30 + 12 * k, 215, f, 6) for k in (-3, -1, 1, 3))
    whale = bone(0, 0, 0, 40, h, 22) + bone(0, 40, -8, 90, r, 16) + bone(8, 40, 14, 90, r, 16) + ''.join(bone(0 + k * 8, 95, k * 10, 175, f, 8) for k in (-1, 0, 1))
    crow = bone(0, 0, 10, 60, h) + bone(10, 60, 40, 120, r, 10) + bone(40, 120, 60, 200, f, 8)
    return arm, bat, whale, crow
def limb_panel(title_txt):
    arm, bat, whale, crow = limbs_scene()
    return title(title_txt) + ''.join(panel(30 + k * 190, 90, 175, 400) + g(b, 117 + k * 190, 160) + T(117 + k * 190, 530, nm, 's') for k, (b, nm) in enumerate(((arm, 'human arm'), (bat, 'bat wing'), (whale, 'whale flipper'), (crow, 'crow wing')))) + T(400, 580, 'same bones, same colours: upper arm, forearm, hand', 's')
put('sci.classification.sorting-living-things.L4', 'expl.6', limb_panel('Four limbs, one plan'))
put('sci.body.skeleton.L4', 'expl.10', limb_panel('Matching bones, different jobs'))
def torpedo(x, y, col, kind):
    b = el(0, 0, 120, 44, col) + poly([(-100, 0), (-160, -10 if kind == 'penguin' else -40), (-160, 40 if kind != 'penguin' else 10)], col) + dot(80, -10, 5) + poly([(120, -4), (150, 6), (120, 12)], YEL if kind == 'penguin' else col)
    b += poly([(-10, -40), (20, -90), (40, -38)], col) if kind != 'penguin' else el(10, 30, 40, 12, col, 40)
    return g(b, x, y)
put('sci.classification.sorting-living-things.L4', 'expl.5', title('Same shape, different groups') + torpedo(240, 150, '#7f95a8', 'shark') + torpedo(240, 300, '#6a8aa8', 'dolphin') + torpedo(240, 450, '#2f3340', 'penguin')
    + T(560, 160, 'shark: a fish', 's') + T(560, 310, 'dolphin: a mammal', 's') + T(560, 460, 'penguin: a bird', 's') + T(400, 570, 'a pointed outline helps all three swim fast', 's'))
put(FI, 'expl.4', title('Lodestone: a natural magnet') + poly([(260, 300), (330, 230), (460, 220), (540, 290), (520, 380), (400, 410), (290, 380)], '#4a4a56') + ''.join(g(thin(0, 0, 0, 60, '#9a9aa8', 6) + circ(0, 0, 8, '#9a9aa8'), x, y, 1, r) for x, y, r in ((300, 240, -35), (360, 205, -10), (430, 200, 10), (500, 240, 40), (545, 300, 70), (300, 400, 150), (470, 400, 200), (250, 330, -80)))
    + T(400, 520, 'iron nails cling to a natural magnet', 's'))
put(FL, 'expl.0', title('Air pushes back on a cyclist') + ground(470, '#c9b48a') + ring(260, 410, 60, 'none', 7) + ring(520, 410, 60, 'none', 7) + thin(260, 410, 340, 330, INK, 7) + thin(340, 330, 450, 330, INK, 7) + thin(450, 330, 520, 410, INK, 7) + thin(340, 330, 400, 410, INK, 7) + thin(400, 410, 260, 410, INK, 7)
    + circ(450, 150, 24, '#d9a273') + path('M340,300 L440,175 L475,195 L400,330Z', BLUE) + thin(440, 200, 495, 300, '#d9a273', 12) + thin(370, 320, 400, 410, '#4a4a6a', 14)
    + ''.join(carrow(700, y, 600, y, BLUE, 6) for y in (160, 240, 320)) + carrow(120, 440, 220, 440, RED, 7) + T(170, 520, 'pedals push', 's') + T(170, 548, 'forward', 's') + T(690, 120, 'air pushes back', 's') + T(400, 560, 'the faster she goes, the harder the air pushes', 's'))

# ---------- last batch ----------
def mouse(x, y, s=1): return g(el(0, 0, 30, 16, '#b8a898') + circ(30, -4, 11, '#b8a898') + circ(26, -16, 7, PINK) + dot(35, -6, 2) + path('M-30,2 Q-70,10 -64,-20', 'none', 3), x, y, s)
def elephant(x, y, s=1): return g(el(0, 0, 90, 56, '#8f98a6') + circ(88, -20, 32, '#8f98a6') + path('M110,-4 Q130,40 112,70', 'none', 14, '#8f98a6') + el(70, -20, 24, 30, '#a0a8b6') + dot(98, -28, 4) + ''.join(thin(lx, 40, lx, 110, '#8f98a6', 22) for lx in (-56, -22, 30, 62)), x, y, s)
put(FL, 'expl.8', title('Falling: mouse and elephant') + ground(500, '#c9b48a') + panel(30, 90, 350, 400) + panel(420, 90, 350, 400) + mouse(205, 420, 1.4) + carrow(205, 330, 205, 380, RED, 6) + carrow(160, 320, 160, 270, BLUE, 5) + T(205, 140, 'mouse', 't') + T(205, 470, 'lands gently', 's')
    + elephant(595, 300, 1) + carrow(595, 180, 595, 250, RED, 10) + carrow(540, 170, 540, 140, BLUE, 5) + T(595, 130, 'elephant', 't') + T(595, 470, 'lands hard', 's') + T(400, 560, 'red: weight    blue: air pushing against', 's'))
def toe(): return ''.join(el(k * 26, -30 - abs(k) * 4, 11, 22, '#7a9a58', k * 12) for k in range(-2, 3)) + el(0, 20, 50, 40, '#7a9a58')
put(FR2, 'expl.8', title('Sticking by tiny hairs and ridges') + g(toe(), 150, 270, 1.1) + zoom(430, 300, 140, ''.join(thin(-90 + k * 18, 90, -90 + k * 18, -30, '#7a9a58', 5) + ''.join(thin(-90 + k * 18, -30, -90 + k * 18 + s2 * 6, -52, '#7a9a58', 2) for s2 in (-1, 0, 1)) for k in range(11)))
    + dashed(190, 250, 300, 280) + zoom(660, 300, 100, ''.join(f'<ellipse cx="0" cy="10" rx="{r}" ry="{r*.8}" fill="none" stroke="#c9906a" stroke-width="5"/>' for r in (20, 40, 60, 80))) + T(430, 490, 'gecko toe: tiny hairs', 's') + T(660, 440, 'fingertip ridges', 's') + T(150, 400, 'gecko foot', 's'))
put(FO, 'expl.6', title('A lid thrown two ways') + panel(30, 90, 350, 400) + panel(420, 90, 350, 400) + ''.join(g(el(0, 0, 40, 14, '#4aa3df'), 70 + k * 60, 230 + (k % 2) * 60, 1, [30, -40, 70, -20, 50][k]) for k in range(5)) + T(205, 440, 'tumbling: wobbles and falls', 's')
    + ''.join(g(el(0, 0, 40, 14, '#4aa3df'), 470 + k * 70, 260, 1, 0) for k in range(4)) + thin(450, 260, 750, 260, INK, 3) + ''.join(path(f'M{470+k*70-30},238 a30,10 0 0 1 60,0', 'none', 3, RED) for k in range(4)) + T(595, 440, 'flat and spinning: flies straight', 's'))
put(SP, 'expl.14', title('One string, many patterns') + ''.join(f'<path d="M60,{y} ' + ' '.join(f'Q{60 + 420 * (2 * j + 1) / (2 * n)},{y + (-60 if j % 2 == 0 else 60)} {60 + 420 * (j + 1) / n},{y}' for j in range(n)) + f'" fill="none" stroke="{RED}" stroke-width="5"/>' for y, n in ((150, 1), (300, 2), (450, 3)))
    + ''.join(rect(48, y - 24, 14, 48, '#7a4a2a', 3) + rect(478, y - 24, 14, 48, '#7a4a2a', 3) for y in (150, 300, 450)) + zoom(660, 300, 100, ring(0, 0, 36, 'none', 8, PURPLE) + ring(0, 0, 50, 'none', 3, '#d9c0f0')) + T(660, 430, 'a tiny vibrating loop', 's') + T(270, 200, 'one hump', 's') + T(270, 350, 'two humps', 's') + T(270, 500, 'three humps', 's'))
def machine_panel(x, body, nm):
    return panel(x, 90, 240, 420) + g(body, x + 120, 260) + T(x + 120, 130, nm, 's') + carrow(x + 50, 440, x + 170, 440, BLUE, 7) + carrow(x + 50, 400, x + 170, 400, GREEN, 7)
put(SM, 'expl.10', title('Work in equals work out') + machine_panel(30, path('M-100,40 L100,-40', 'none', 12, '#a9794a') + poly([(-20, 40), (20, 40), (0, 0)], '#8a6a3a') + rect(-110, -20, 30, 40, '#7a7a88', 4), 'lever')
    + machine_panel(280, circ(0, -40, 40, '#c9ced8') + thin(40, -40, 40, 60, INK, 5) + thin(-40, -40, -40, 40, INK, 5) + rect(-62, 40, 44, 44, '#7a7a88', 4), 'pulley') + machine_panel(530, poly([(-100, 60), (100, 60), (100, -60)], '#c9a870') + g(rect(-20, -20, 40, 40, '#7a7a88', 4), 40, -4, 1, -30), 'ramp')
    + T(400, 560, 'green: work out    blue: work in    the same size', 's'))
put(GE, 'expl.14', title('Two ways to change a plant') + panel(30, 90, 350, 440) + panel(420, 90, 350, 440) + ''.join(thin(205, 480, 205, 240, DGREEN, 10) + lf(205 + s2 * 50, y, 45, 18, -s2 * 25) for s2, y in ((-1, 300), (1, 360))) + ''.join(thin(595, 480, 595, 240, DGREEN, 10) + lf(595 + s2 * 50, y, 45, 18, -s2 * 25) for s2, y in ((-1, 300), (1, 360)))
    + rect(110, 140, 190, 24, '#cfe8ff', 12) + rect(150, 140, 50, 24, ORANGE, 8) + rect(500, 140, 190, 24, '#cfe8ff', 12) + rect(585, 140, 14, 24, RED, 4) + T(205, 200, 'a piece of foreign DNA added', 's') + T(595, 200, 'one letter of its own changed', 's'))
put(FC, 'expl.8', title('A mangrove leaf feeds many') + path('M330,110 Q400,70 470,110 Q400,160 330,110Z', GREEN) + carrow(400, 160, 400, 230, INK, 5) + rect(-10, 230, 820, 390, '#8a6a4a', 0) + ''.join(carrow(400, 250, x, 360, INK, 4) for x in (110, 255, 400, 545, 690))
    + g(el(0, 0, 36, 26, RED) + ''.join(thin(s2 * 30, 8, s2 * 52, 24, RED, 5) for s2 in (-1, 1)), 110, 410) + path('M230,420 q20,-40 40,0 t40,0', 'none', 8, '#e8836b') + path('M370,410 q30,-40 60,-10 q-10,30 -40,30', 'none', 10, '#e8b0a0') + fish(545, 410, .6, '#6aa0c8') + g(bird(0, 0, .6, '#6a7a8a', 1, 50, 70), 690, 380)
    + T(110, 480, 'crab', 's') + T(270, 480, 'worm', 's') + T(400, 480, 'prawn', 's') + T(545, 480, 'fish', 's') + T(690, 480, 'heron', 's'))
put(PO, 'expl.7', title('A fence lets plants grow back') + path('M-10,400 Q200,200 400,260 T820,220 L820,620 L-10,620Z', '#c9a06a') + ''.join(g(el(0, 0, 14, 7, '#4a3a2a'), x, y) for x, y in ((80, 420), (170, 340), (280, 450), (620, 360), (700, 330), (730, 460), (520, 500))) + rect(330, 330, 200, 150, '#7ab648', 6)
    + ''.join(circ(350 + k * 40, 400 + (k % 2) * 30, 18 + (k % 3) * 4, DGREEN) for k in range(5)) + ''.join(thin(x, 330, x, 480, '#7a4a2a', 4) for x in range(330, 540, 25)) + T(430, 300, 'fenced square', 's') + T(400, 570, 'outside: bare and eroded    inside: shrubs and young trees', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

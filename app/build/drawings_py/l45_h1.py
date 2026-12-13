"""Code-drawn pictures for migration L4, stored-energy L5, invisible-light L4, plant-life-cycle L4.
python3 app/build/drawings_py/l45_h1.py <out dir>  writes <unit id>__<slot key>.svg; render with render_svg.js,
add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

M, E, L, PL = 'sci.animal-behaviour.migration.L4', 'sci.energy.stored-energy.L5', 'sci.light.invisible-light.L4', 'sci.seeds-and-life-cycles.plant-life-cycle.L4'
SKY, CREAM, WATER, GRASS, SAND = '#bfe3f5', '#fff6e0', '#7cc4e6', '#7ab648', '#e6cf97'
RED, BLUE, GREEN, YEL, GREY, DK, ORG = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#9aa0ab', '#2a2f45', '#f28c28'
o = {}

def put(u, k, body, bgc=CREAM): o[f'{u}__{k}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=0): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def lab(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def ground(y, f='#c9b17a'): return f'<rect y="{y}" width="800" height="{600 - y}" fill="{f}"/><line class="o" x1="0" y1="{y}" x2="800" y2="{y}"/>'
def sun(x, y, r=40):
    rays = ''.join(f'<line class="o" x1="{x + (r + 8) * math.cos(a)}" y1="{y + (r + 8) * math.sin(a)}" x2="{x + (r + 26) * math.cos(a)}" y2="{y + (r + 26) * math.sin(a)}"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, YEL)
def moon(x, y, r=34): return circ(x, y, r, '#f4efd0') + circ(x + 14, y - 8, r * .8, '#1f2a55').replace('class="o"', 'class="o" style="stroke:none"')
def cloud(x, y, s=1, f='#fffdf5'): return g(el(0, 0, 80, 34, f) + circ(-34, -14, 34, f) + circ(22, -26, 40, f) + circ(58, -6, 30, f), x, y, s)
def mark(x, y, c=RED): return f'<path class="o" d="M{x},{y} l-12,-26 a14,14 0 1 1 24,0 z" fill="{c}"/>'
def tree(x, y, s=1, leaf='#4f9a3e', bare=False):
    b = poly([(-12, 0), (-8, -110), (8, -110), (12, 0)], '#7a5230')
    if bare:
        b += ''.join(line([(0, -90 + k * 5), (dx, -150 - k * 8), (dx * 1.5, -175 - k * 6)], 5) for k, dx in enumerate((-60, -25, 25, 60)))
    else:
        b += circ(0, -150, 62, leaf) + circ(-50, -115, 42, leaf) + circ(52, -115, 42, leaf)
    return g(b, x, y, s)
def bird(col='#8a6a4a', wing='#6b4a3a', beak='#e8743b', bl=30, up=False, legs=False, belly=None, bs=1):
    b = ''
    if legs: b += line([(-4, 20), (-6, 52)], 4) + line([(8, 20), (10, 52)], 4)
    b += poly([(-44, -4), (-86, 6), (-80, -16)], wing) + el(0, 0, 48, 24 * bs, col)
    if belly: b += el(4, 10, 36, 11, belly)
    b += circ(48, -12, 15, col) + poly([(58, -18), (58 + bl, -10), (58, -6)], beak) + dot(52, -15, 3)
    b += (el(-8, -22, 14, 34, wing, -35) if up else el(-6, -4, 34, 13, wing, -12))
    return b
def flip(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{body}</g>'
def waterbg(y=380, f=WATER):
    return f'<rect y="{y}" width="800" height="{600 - y}" fill="{f}"/><line class="o" x1="0" y1="{y}" x2="800" y2="{y}"/>' + ''.join(f'<path d="M{40 + k * 150},{y + 60 + (k % 3) * 40} q25,-14 50,0 t50,0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>' for k in range(5))
ASIA = [(60, 170), (170, 90), (330, 70), (520, 80), (660, 120), (730, 200), (690, 260), (600, 300), (560, 360), (500, 440), (440, 500), (400, 440), (350, 370), (260, 330), (160, 300), (90, 250)]
def asia(f='#e3d9b0'): return poly(ASIA, f)
def clock(x, y, r, hand, f='#fff'):
    return circ(x, y, r, f) + ''.join(dot(x + r * .82 * math.sin(k * math.pi / 6), y - r * .82 * math.cos(k * math.pi / 6), 3) for k in range(12)) + \
        line([(x, y), (x + r * .6 * math.sin(math.radians(hand)), y - r * .6 * math.cos(math.radians(hand)))], 5) + dot(x, y, 5)
def clk(x, y, r=40, f='#fff'): return clock(x, y, r, 0, f)
def pie(x, y, r, a0, a1, f):
    p0 = (x + r * math.sin(math.radians(a0)), y - r * math.cos(math.radians(a0))); p1 = (x + r * math.sin(math.radians(a1)), y - r * math.cos(math.radians(a1)))
    return f'<path class="o" d="M{x},{y} L{p0[0]},{p0[1]} A{r},{r} 0 {1 if a1 - a0 > 180 else 0} 1 {p1[0]},{p1[1]} Z" fill="{f}"/>'
def insect(x, y, s=1, c='#6b4a2a'): return g(el(0, 0, 14, 7, c) + line([(-14, 0), (-22, -6)], 2) + el(-3, -9, 8, 4, '#dfe9f2', 20), x, y, s)
def termite(x, y, s=1): return g(el(0, 0, 16, 8, '#b9835a') + circ(18, 0, 7, '#8a5a35') + el(-4, -10, 22, 5, '#dfe9f2', 15) + el(-4, 10, 22, 5, '#dfe9f2', -15), x, y, s)
def falcon(): return bird('#8b8f99', '#4a4f5c', '#f2b01e', 12, belly='#e8743b')

# ======================= MIGRATION =======================
put(M, 'intro', waterbg(330) + asia('#e3d9b0').replace('<polygon', '<polygon opacity="0"') + f'<g opacity=".95">{rect(140, 20, 520, 190, "#f5ecc8", 12)}<polygon class="o" points="210,150 290,60 400,50 520,70 610,110 570,150 480,185 330,180" fill="#cde4b4"/></g>'
    + '<path class="o n" d="M300,170 C340,140 360,110 400,90 M400,90 C430,80 470,80 520,90" style="stroke-dasharray:10 8;stroke-width:5" marker-end="url(#a)"/>' + mark(520, 90) + lab(520, 60, 'Siberia', 's')
    + ''.join(flip(bird('#f2f2f2', '#9aa0ab', '#e8743b', 14), 160 + k * 120, 440 + (k % 2) * 40, .6) for k in range(6)) + lab(400, 580, 'Winter lake in India', 't'), '#d9ecf7')
put(M, 'term.2', ground(500, '#8a8f66') + tree(400, 520, 2.3, bare=True) + ''.join(g(bird('#e9a2b8', '#1f2440', '#e8743b', 14, belly='#f4c2d0'), x, y, .5) for x, y in ((260, 190), (350, 130), (470, 110), (560, 190), (400, 220), (500, 280))) + lab(400, 570, 'Rosy starlings in winter', 't'), '#dbe6ee')
put(M, 'term.4', '<rect width="800" height="600" fill="#f2a05a"/>' + circ(400, 380, 60, '#f6d27a') + f'<rect y="400" width="800" height="200" fill="#d98a5a"/><line class="o" x1="0" y1="400" x2="800" y2="400"/>'
    + line([(0, 150), (800, 190)], 5) + line([(0, 230), (800, 250)], 5) + ''.join(g(falcon(), 50 + k * 70, (150 + 40 * k / 11 - 24) if k % 2 == 0 else (150 + 40 * k / 11 - 24), .32) for k in range(11))
    + ''.join(g(falcon(), 80 + k * 70, 232 + 20 * k / 11 - 22, .32) for k in range(10)) + lab(400, 520, 'Amur falcons at the reservoir', 't'), '#f2a05a')
put(M, 'term.6', f'<rect width="800" height="600" fill="#f6c27a"/>' + sun(400, 330, 70) + waterbg(340, '#7cc4e6') + ''.join(flip(bird('#9a8a7a', '#6b5a4a', '#e8743b', 55, legs=True), 140 + k * 130, 400 + (k % 2) * 40, .5) for k in range(5)) + lab(400, 100, 'Sunrise at the lake', 't').replace('class="t"', 'class="t"'), '#f6c27a')
put(M, 'term.8', '<rect width="800" height="600" fill="#bfe3f5"/>' + g(bird('#8a6a4a', '#6b4a3a', '#e8743b', 40, up=True), 380, 280, 2.4) + g(f'<path class="o" d="M0,18 q10,-26 20,0 q10,-14 0,-34 q-10,12 -20,6 q-10,16 0,28z" fill="#f28c28"/>', 380, 290, 1.5)
    + g(el(0, 0, 70, 12, YEL), 380, 330, 1.4) + lab(380, 450, 'flame = fuel burning', 's') + lab(380, 500, 'yellow stripe = fat store', 's') + lab(400, 70, 'Fat is the fuel for flying', 't'), SKY)
put(M, 'term.13', f'<rect width="800" height="600" fill="{SKY}"/>' + g(bird('#2a3a6a', '#1f2a55', '#2a2f45', 14, belly='#f5ecd0').replace('-86,6', '-130,10'), 380, 300, 2.2) + rect(375, 270, 36, 20, '#2a2f45', 3) + circ(386, 270, 5, YEL) + lab(430, 215, 'light sensor', 's') + line([(430, 225), (392, 266)], 3) + lab(380, 520, 'Swallow with a tiny tag', 't'))
def balance(cx, cy, tilt, left, right, w=240):
    """beam tilts by tilt degrees (positive = right side down); left/right are bodies drawn on the pans (at pan origin)."""
    a = math.radians(tilt); dx, dy = w * math.cos(a), w * math.sin(a)
    b = poly([(cx - 30, cy + 170), (cx + 30, cy + 170), (cx + 8, cy), (cx - 8, cy)], '#8a6a4a')
    b += f'<line class="o" x1="{cx - dx}" y1="{cy - dy}" x2="{cx + dx}" y2="{cy + dy}" style="stroke-width:8"/>' + circ(cx, cy, 12, YEL)
    for sgn, body in ((-1, left), (1, right)):
        px, py = cx + sgn * dx, cy + sgn * dy
        b += line([(px, py), (px - 60, py + 90)], 3) + line([(px, py), (px + 60, py + 90)], 3) + el(px, py + 94, 70, 12, '#c9ced8') + g(body, px, py + 84)
    return b
put(M, 'expl.0', balance(400, 190, 14, ''.join(insect(-20 + k * 14, -8 - (k % 2) * 8, 1.0) for k in range(2)), ''.join(insect(-40 + (k % 5) * 20, -8 - (k // 5) * 14, 1.0) for k in range(15)), 250)
    + lab(150, 560, 'short stay, little food', 's') + lab(640, 560, 'long journey, big pile of insects', 's'))
put(M, 'roots.0', f'<rect width="800" height="600" fill="{SKY}"/>' + waterbg(470) + sun(690, 90, 44)
    + '<path class="o n" d="M650,120 C560,190 520,170 470,200 C420,230 380,230 330,300 C300,340 260,380 230,440" style="stroke:#f6c744;stroke-width:6;stroke-dasharray:4 12"/>'
    + g(bird('#c9764a', '#6b4a3a', '#e8743b', 70, up=True, belly='#e8b48a'), 330, 260, 1.4) + insect(500, 190, 2) + g('<path class="o" d="M-50,0 q20,-40 50,-40 q30,0 50,40 z" fill="#9ad06a"/>', 230, 465, 1.2)
    + lab(230, 530, 'marsh', 's') + lab(500, 235, 'insect', 's') + lab(690, 175, 'Sun', 's') + lab(330, 360, 'godwit', 's'))
put(M, 'term.3', f'<rect width="800" height="600" fill="{SKY}"/>' + sun(700, 90, 40) + tree(400, 560, 2.6, '#3f8f3a') + ''.join(circ(300 + k * 55, 250 + (k % 3) * 55, 12, '#f2a81d') for k in range(5))
    + g(bird('#6b6e7a', '#4a4f5c', '#2a2f45', 14, belly='#d9d9dd'), 440, 150, .8) + '<path class="o n" d="M520,120 q20,-14 40,0 M530,95 q30,-26 60,0" style="stroke-width:4"/>' + lab(400, 580, 'Cuckoo calling from a mango tree', 't'))
put(M, 'term.5', '<rect width="800" height="600" fill="#cde7f5"/>' + asia() + poly([(390, 330), (500, 330), (450, 470), (430, 520)], '#e3d9b0') + lab(330, 150, 'Siberia', 't')
    + '<path class="o n" d="M330,190 C300,260 380,330 440,420" style="stroke:#f6c744;stroke-width:26;opacity:.9;stroke-linecap:round"/><path class="o n" d="M400,190 C400,260 450,320 470,420" style="stroke:#f6c744;stroke-width:26;opacity:.9;stroke-linecap:round"/>'
    + arrow(440, 400, 450, 440) + arrow(470, 400, 470, 450) + lab(440, 570, 'India', 't') + lab(560, 230, 'a wide band of birds', 's'))
put(M, 'term.9', pie(210, 300, 110, 0, 360, '#f6d27a') + pie(590, 300, 110, 0, 180, '#f6d27a') + pie(590, 300, 110, 180, 360, '#9aa7c4')
    + lab(210, 300, 'full day', 's') + lab(590, 270, 'light', 's') + lab(590, 345, 'dark', 's') + lab(210, 460, 'long day', 't') + lab(590, 460, 'short day', 't') + lab(400, 80, 'Day length changes with the season', 't') + lab(400, 560, 'Birds sense it and know it is time to go', 's'))
put(M, 'term.12', f'<rect width="800" height="600" fill="{SKY}"/>' + g(bird('#8a6a4a', '#6b4a3a', '#e8743b', 50), 300, 400, 1.8) + rect(260, 345, 56, 26, '#4a4f9a', 4)
    + '<path class="o n" d="M290,340 L440,230 L560,140" style="stroke-dasharray:8 8"/>' + g(rect(-34, -14, 68, 28, '#c9ced8', 4) + rect(-70, -8, 34, 16, '#4a4f9a', 2) + rect(36, -8, 34, 16, '#4a4f9a', 2), 600, 100, 1.1) + lab(600, 160, 'satellite', 's') + lab(260, 520, 'solar tag', 's') + line([(280, 505), (285, 375)], 3))
put(M, 'term.7', ground(440, '#e6cf97') + g(bird('#c9764a', '#6b4a3a', '#e8743b', 70, legs=True, belly='#e8b48a'), 250, 330, 1.4)
    + rect(520, 390, 160, 50, '#c9ced8', 8) + rect(570, 360, 60, 30, GREY) + poly([(570, 360), (630, 360), (615, 300), (585, 300)], '#5a5f6b') + lab(600, 345, 'heavy', 's') + lab(600, 470, 'weight', 's') + lab(250, 530, 'Godwit', 't') + lab(400, 80, 'A godwit on a scale: so heavy before the flight', 's'))

# ======================= PLANT LIFE CYCLE =======================
def mango(f='#7ab648', s=1, cut=False, flesh='#f6c744', x=0, y=0):
    b = '<path class="o" d="M-46,-6 C-50,-50 20,-62 50,-30 C70,0 40,52 -8,52 C-40,50 -44,24 -46,-6 Z" fill="%s"/>' % f
    if cut: b = '<path class="o" d="M-46,-6 C-50,-50 20,-62 50,-30 C70,0 40,52 -8,52 C-40,50 -44,24 -46,-6 Z" fill="%s"/><path d="M-36,-4 C-38,-38 16,-48 40,-26 C56,-2 32,42 -6,42 C-30,40 -34,20 -36,-4 Z" fill="%s" stroke="#1f2440" stroke-width="2"/>' % (f, flesh) + el(2, 0, 16, 26, '#f3e3b0', 30)
    return g(b + (line([(8, -54), (14, -72)], 4) if not cut else ''), x, y, s)
def leafshape(x, y, s=1, rot=0, f='#5fae4a'): return g('<path class="o" d="M-70,0 C-40,-50 40,-50 80,0 C40,50 -40,50 -70,0Z" fill="%s"/><line class="o" x1="-70" y1="0" x2="80" y2="0" style="stroke-width:3"/>' % f, x, y, s, rot)
def carrot(x, y, s=1, rot=0, top=True):
    b = poly([(-22, -50), (22, -50), (0, 90)], ORG) + ''.join(line([(-14, -20 + k * 28), (14, -14 + k * 28)], 2) for k in range(2))
    if top: b += ''.join(g(leafshape(0, -30, .4, a, GREEN), 0, -52, 1, 0) for a in (-60, -90, -120))
    return g(b, x, y, s, rot)
def potato(x, y, s=1): return g(el(0, 0, 50, 34, '#c9a06a', -15) + dot(-14, -6, 3) + dot(14, 8, 3) + dot(0, -14, 3), x, y, s)
def ginger(x, y, s=1): return g(el(-20, 6, 42, 16, '#d9b47a', -10) + el(26, -8, 32, 14, '#d9b47a', 25) + el(40, 24, 24, 12, '#d9b47a', -35), x, y, s)
def onion(x, y, s=1): return g(el(0, 6, 36, 34, '#e0b080') + poly([(-8, -22), (8, -22), (3, -50), (-3, -50)], '#cfe39a') + line([(-14, -20), (-22, 38)], 2) + line([(14, -20), (22, 38)], 2), x, y, s)
def calendar(x, y, w, h, n=5):
    b = rect(x, y, w, h, '#fff', 8) + rect(x, y, w, 36, RED, 8)
    for i in range(n): b += lab(x + 30 + (i % 3) * 60, y + 74 + (i // 3) * 40, str(i + 1), 's')
    return b
def log(x, y, rx, ry):
    b = el(x, y, rx, ry, '#c9a06a')
    for k in range(7): b += f'<ellipse cx="{x}" cy="{y}" rx="{rx * (1 - k * .13)}" ry="{ry * (1 - k * .13)}" fill="none" stroke="#7a5230" stroke-width="{2 + (k % 3)}"/>'
    return b
def fern(x, y, s=1, curled=False):
    b = '<path class="o n" d="M0,0 C-10,-80 20,-150 70,-200" style="stroke-width:5;stroke:#3a7a2a"/>'
    for t in range(1, 9):
        px, py = 70 * (t / 9) ** 1.3 * .4, -t * 24
        L = 60 - t * 5
        b += el(px - L / 2 - 8, py, L / 2, 7, '#5fae4a', -10 + t * 2) + el(px + L / 2 + 8, py, L / 2, 7, '#5fae4a', 10 - t * 2)
    return g(b, x, y, s)
def seesaw(x, y, w, tilt, left, right):
    a = math.radians(tilt); dx, dy = w * math.cos(a), w * math.sin(a)
    b = poly([(x - 40, y + 140), (x + 40, y + 140), (x, y + 10)], '#8a6a4a') + f'<line class="o" x1="{x - dx}" y1="{y - dy}" x2="{x + dx}" y2="{y + dy}" style="stroke-width:12"/>'
    return b + g(left, x - dx, y - dy - 20) + g(right, x + dx, y + dy - 20)
def banana(x, y, s=1, f=YEL): return g('<path class="o" d="M-50,20 C-30,-40 30,-50 60,-30 C20,-10 -10,10 -50,20Z" fill="%s"/>' % f, x, y, s)

put(PL, 'intro', f'<rect width="800" height="600" fill="#f3e3c3"/>' + rect(60, 400, 680, 30, '#8a6a4a', 4) + banana(240, 380, 2.2) + mango('#cfa84a', 1.6, x=540, y=360).replace('fill="#cfa84a"', 'fill="#d9b84a"')
    + ''.join(f'<path class="o n" d="M{300 + k * 12},{300 - k * 22} q30,-30 0,-60 q-30,-30 0,-60" style="stroke-dasharray:6 8;stroke-width:3;opacity:.8"/>' for k in range(0)) + ''.join(f'<path d="M{330 + k * 40},330 q-20,-40 0,-80 q20,-40 0,-80" fill="none" stroke="#7a9a5a" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' for k in range(4)) + lab(400, 510, 'The ripe banana gives off a gas you cannot see', 't').replace('t', 't', 1) + lab(400, 550, 'It reaches the mango and helps it ripen', 's'))
put(PL, 'term.0', mango('#5fae4a', 1.8, x=210, y=300) + mango('#e8b030', 1.8, cut=True, x=590, y=300, flesh='#f6c744') + lab(210, 480, 'raw: green, hard', 't') + lab(590, 480, 'ripe: yellow, soft', 't') + arrow(330, 300, 470, 300))
put(PL, 'term.3', g(f'<line class="o" x1="-200" y1="0" x2="200" y2="0"/>', 400, 300).replace('<g', '<g opacity="0"')
    + f'<line class="o" x1="400" y1="40" x2="400" y2="520" style="stroke-dasharray:8 8"/>' + ground(430, '#a07048').replace('y="430"', 'y="430"')
    + carrot(210, 400, 1.0, 180, True).replace('rotate(180)', 'rotate(0)') + lab(210, 80, 'Year one', 't') + lab(590, 80, 'Year two', 't')
    + '<path class="o n" d="M590,430 L590,170" style="stroke-width:8;stroke:#5fae4a"/>' + ''.join(circ(590 + dx, 160 + dy, 16, '#fff') for dx, dy in ((0, 0), (-32, 14), (32, 14), (-16, -24), (16, -24))) + circ(590, 160, 9, YEL) + carrot(590, 460, .7, 0, False) + lab(210, 560, 'leaves and a fat root', 's') + lab(590, 560, 'flower stalk', 's'), '#d9ecf7')
put(PL, 'term.4', tree(250, 480, 1.7, '#3f8f3a') + ''.join(circ(190 + k * 55, 255 + (k % 2) * 40, 14, '#f2a81d') for k in range(4)) + ''.join(circ(210 + k * 60, 220, 8, '#f5a6c0') for k in range(3)) + calendar(520, 120, 200, 280) + lab(620, 310, '.  .  .', 't') + lab(620, 440, 'many years', 't') + lab(250, 560, 'one mango tree', 's'), SKY)
put(PL, 'term.8', fern(180, 540, 1.1) + lab(180, 575, 'curled', 's') + g('<path class="o n" d="M0,0 C-10,-80 10,-150 60,-180 C90,-200 100,-170 80,-160 C70,-155 70,-170 78,-172" style="stroke-width:12;stroke:#5fae4a"/>', 180, 540, 1.1).replace('translate(180 540)', 'translate(180 540)') + arrow(300, 380, 400, 380) + fern(560, 540, 1.6) + lab(560, 575, 'opened', 's'), '#e2f0d8')
put(PL, 'term.9', f'<rect y="360" width="800" height="240" fill="#6b4a2a"/><line class="o" x1="0" y1="360" x2="800" y2="360"/>' + g('<path class="o" d="M0,0 C-70,-40 -80,-110 -30,-110 C-10,-110 0,-95 0,-85 C0,-95 10,-110 30,-110 C80,-110 70,-40 0,0Z" fill="#7ac84a"/>', 280, 360, 1.6) + circ(600, 380, 70, '#d9d9dd') + lab(600, 390, 'coin', 's') + lab(280, 470, 'prothallus', 't') + lab(600, 480, '', 's') + lab(400, 560, 'a tiny heart-shaped plant, smaller than a coin', 's'), '#e2f0d8')
put(PL, 'term.10', carrot(130, 330, .9, 0, False) + lab(130, 470, 'root', 't') + potato(300, 400, 1.2) + lab(300, 470, 'stem', 't') + ginger(470, 400, 1.2) + lab(470, 470, 'stem', 't') + onion(650, 400, 1.3) + lab(650, 470, 'leaf bases', 't') + lab(400, 70, 'Stores are made from different parts', 't'))
put(PL, 'term.11', ground(430, '#8a6a4a') + g(ginger(0, 0, 1.6) + line([(-30, -20), (-34, -110)], 8, 'stroke="#5fae4a"') + g(leafshape(0, 0, .5, -60, GREEN), -34, -110) + ''.join(line([(-50 + k * 30, 20), (-50 + k * 30 - 8, 60)], 3) for k in range(4)), 400, 360, 1.3) + lab(400, 540, 'Ginger piece: a young shoot above, thin roots below', 's'), '#dfeaf4')
put(PL, 'term.12', ground(470, '#8a6a4a') + g(poly([(-26, 0), (26, 0), (18, -240), (-18, -240)], '#b5c47a') + ''.join(leafshape(0, 0, .9, a, GREEN) for a in ()), 300, 470) + ''.join(g(leafshape(0, 0, 1.1, a, '#5fae4a'), 300 + dx, 230 + dy) for dx, dy, a in ((-80, -20, -20), (80, -20, 20), (0, -70, -80))) + g(poly([(-12, 0), (12, 0), (8, -90), (-8, -90)], '#b5c47a') + g(leafshape(0, 0, .5, -80, GREEN), 0, -90), 410, 470) + lab(300, 540, 'banana plant', 's') + lab(520, 410, 'new shoot', 's') + line([(490, 400), (430, 400)], 3), '#dfeaf4')
put(PL, 'term.16', ground(500, '#b79a6a') + tree(200, 480, 1.4, bare=True) + tree(600, 480, 1.4, '#3f8f3a') + lab(200, 560, 'dry season: bare', 's') + lab(600, 560, 'rains: big leaves', 's') + sun(700, 80, 30) + cloud(170, 80, .7, '#e6ecf5') + ''.join(f'<line class="o" x1="{540 + k * 40}" y1="{140 + (k % 2) * 30}" x2="{530 + k * 40}" y2="{170 + (k % 2) * 30}" style="stroke:#4aa3df;stroke-width:4"/>' for k in range(5)), SKY)
put(PL, 'term.17', '<line class="o" x1="100" y1="400" x2="700" y2="400" style="stroke-width:6" marker-end="url(#a)"/>' + g(line([(0, 0), (0, -50)], 4) + g(leafshape(0, 0, .3, -50, GREEN), 0, -50) + g(leafshape(0, 0, .3, 50, GREEN), 0, -35), 130, 390, 1.0) + tree(640, 390, .7, '#3f8f3a') + lab(130, 440, 'moong', 's') + lab(640, 440, 'banyan', 's') + lab(400, 460, 'life span', 't') + lab(400, 80, 'Short life to a very long one', 't'))
put(PL, 'term.2', leafshape(400, 260, 3, -15, '#5fae4a') + '<path d="M500,160 C590,190 650,250 680,290 C610,300 530,270 480,210Z" fill="#f2d03a" stroke="#1f2440" stroke-width="4"/>'
    + line([(210, 330), (140, 400), (100, 460)], 10, 'stroke="#7a5230"') + arrow(330, 290, 215, 360) + lab(400, 520, 'sugars and minerals move from the leaf into the stem', 's') + lab(620, 350, 'yellow tip', 's') + lab(260, 170, 'green near the stalk', 's'))
put(PL, 'term.5', seesaw(400, 300, 260, -12, sun(0, -20, 44), moon(0, -20, 44)) + lab(180, 235, 'long day', 't') + lab(620, 130, 'long night', 't') + lab(400, 560, 'Plants measure the length of the night', 's'))
put(PL, 'term.6', '<rect width="800" height="300" fill="#dfeaf4"/><rect y="300" width="800" height="300" fill="#a07048"/><path class="o" d="M0,300 q60,-30 120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0" fill="#fff"/>' + cloud(150, 80, .8, '#fff')
    + g('<path class="o" d="M0,-40 C30,-10 30,30 0,36 C-30,30 -30,-10 0,-40Z" fill="#e8c898"/><line class="o" x1="0" y1="36" x2="0" y2="50"/>', 160, 460) + lab(160, 550, 'bulb in cold soil', 's')
    + arrow(280, 440, 440, 440) + g('<path class="o" d="M0,-40 C30,-10 30,30 0,36 C-30,30 -30,-10 0,-40Z" fill="#e8c898"/>', 600, 460) + '<line class="o" x1="600" y1="420" x2="600" y2="250" style="stroke:#5fae4a;stroke-width:7"/>' + ''.join(el(600 + dx, 230 + dy, 18, 28, '#e8593b', a) for dx, dy, a in ((0, 0, 0), (-22, 8, -40), (22, 8, 40))) + lab(600, 550, 'same bulb in spring', 's') + sun(700, 80, 30), '#dfeaf4')
put(PL, 'term.7', g('<path class="o" d="M-10,0 C-40,-120 60,-250 200,-290 L220,-250 C120,-210 70,-110 10,0Z" fill="#5fae4a"/>' + ''.join(circ(30 + k * 28, -150 - k * 20, 8, '#8a5a35') for k in range(3)) + ''.join(circ(60 + k * 26, -100 - k * 18, 8, '#8a5a35') for k in range(3)), 200, 540, 1.2)
    + circ(600, 300, 100, '#fff') + circ(600, 300, 40, '#8a5a35') + circ(588, 290, 10, '#c9a06a') + lab(600, 440, 'one spore, magnified', 's') + lab(250, 570, 'brown dots under the leaf', 's') + '<path class="o n" d="M360,270 L500,300" style="stroke-dasharray:6 6"/>')
put(PL, 'term.14', rect(300, 340, 200, 210, '#cfe9f7', 18) + rect(305, 410, 190, 135, '#7cc4e6', 12) + ''.join(line([(400, 480), (380 + k * 20, 520)], 3) for k in range(3)) + line([(400, 480), (400, 130)], 8, 'stroke="#5fae4a"') + g(leafshape(0, 0, .6, -30, GREEN), 340, 160) + g(leafshape(0, 0, .6, 40, GREEN), 440, 130)
    + lab(400, 585, 'A cutting in a glass of water grows new roots', 's'))
put(PL, 'term.15', log(400, 270, 220, 170) + rect(400, 255, 220, 30, '#f6c744', 3) + ''.join(f'<line x1="{400 + k * 22}" y1="255" x2="{400 + k * 22}" y2="{270 + (10 if k % 5 == 0 else 3)}" stroke="#1f2440" stroke-width="2"/>' for k in range(1, 10)) + lab(400, 500, 'Count the rings: one ring for each year', 's') + lab(400, 60, 'A cut log and a ruler', 't'))
def plant(x, y, h=150, leaf='#5fae4a', flowers=0, pods=0, yellow=False, bud=False):
    f = '#d9c43a' if yellow else leaf
    b = line([(0, 0), (0, -h)], 8, 'stroke="#4a8a3a"')
    for k in range(3):
        b += g(leafshape(0, 0, .45, -30 if k % 2 else 210, f), 0, -h * (.3 + .22 * k)) 
    b += g(leafshape(0, 0, .45, -80, f), 0, -h)
    for k in range(pods): b += el(14 + (k % 2) * -28, -h * (.2 + .15 * k), 7, 16, '#8a9a4a', 20 if k % 2 else -20)
    if flowers: b += ''.join(circ(dx, -h - 24 + dy, 9, '#f5a6c0') for dx, dy in ((0, 0), (-14, 8), (14, 8)))
    if bud: b += circ(0, -h - 14, 8, '#c9e07a')
    return g(b, x, y)
def thermo(x, y, hgt, lvl, f=RED): return rect(x - 8, y - hgt, 16, hgt, '#fff', 8) + rect(x - 5, y - lvl, 10, lvl, f, 4) + circ(x, y + 6, 14, f)
def shelf(y): return rect(60, y, 680, 24, '#8a6a4a', 4)
def mangotree(x, y, s=1): return tree(x, y, s, '#3f8f3a') + ''.join(circ(x - 40 * s + k * 40 * s, y - 130 * s - (k % 2) * 40 * s, 10 * s, '#f2a81d') for k in range(3))

put(PL, 'expl.0', mango('#5fae4a', 1.4, cut=True, flesh='#cfe39a', x=210, y=250) + mango('#e8b030', 1.4, cut=True, flesh='#f6c744', x=590, y=250) + lab(210, 400, 'Raw mango', 't') + lab(590, 400, 'Ripe mango', 't') + lab(210, 450, 'hard · sour · green', 's') + lab(590, 450, 'soft · sweet · yellow', 's'))
put(PL, 'expl.1', rect(210, 80, 380, 440, '#e3c796', 24) + '<path class="o" d="M210,80 L250,40 L550,40 L590,80Z" fill="#cfae78"/>' + banana(300, 380, 1.5) + mango('#5fae4a', .9, x=480, y=400) + circ(400, 250, 34, '#e0482d') + circ(400, 220, 8, '#4f9a3e')
    + ''.join(f'<path d="M{310 + k * 15},320 q-10,-40 14,-70 q22,-30 40,-60" fill="none" stroke="#7a9a5a" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' for k in range(3)) + lab(300, 450, 'ripe banana', 's') + lab(480, 450, 'raw mango', 's') + lab(400, 300, 'raw tomato', 's').replace('300', '310') + lab(400, 570, 'A closed paper bag keeps the gas close to the fruit', 's'))
put(PL, 'expl.2', ground(470, '#8a6a4a') + rect(220, 330, 360, 140, '#c9a06a', 6) + g(rect(-190, -16, 380, 16, '#b08a52', 3), 400, 150).replace('translate(400 150)', 'translate(400 200)') + ''.join(banana(300 + k * 30, 360, .7) for k in range(2)) + mango('#e8b030', .55, x=460, y=380) + arrow(400, 190, 400, 120) + lab(400, 100, 'lift the lid: fresh air goes in', 's') + lab(400, 540, 'In a box, the fruits ripen faster together', 's'), '#f3e3c3')
def cater(x, y, s=1):
    return ''.join(circ(x + k * 16 * s, y, 11 * s, '#9ad06a') for k in range(6)) + circ(x + 100 * s, y - 2, 12 * s, '#e8743b') + dot(x + 104 * s, y - 5, 2.5)
def gas(x, y, n=3, dx=18, c='#7a9a5a'): return ''.join(f'<path d="M{x + k * dx},{y} q-10,-30 14,-60 q22,-30 40,-60" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' for k in range(n))
put(PL, 'expl.3', ground(480, '#8a6a4a') + plant(210, 480, 150) + cater(150, 380, 1) + gas(215, 300, 3) + plant(580, 480, 150, leaf='#2f7a3a') + '<path class="o n" d="M330,230 C420,200 470,210 520,250" style="stroke-dasharray:8 8" marker-end="url(#a)"/>'
    + lab(210, 550, 'chewed: gives off a warning gas', 's') + lab(580, 550, 'neighbour catches it, leaves darken', 's'), SKY)
put(PL, 'expl.4', o[f'{PL}__term.2'].split('</style>')[1].replace('<rect width="800" height="600" fill="#fff6e0"/>', '', 1).rsplit('</svg>', 1)[0].replace('<rect width="800" height="600" fill="#fff6e0"/>', ''))
def bar(x, w, y, f, label=''):
    return rect(x, y, w, 36, f, 8) + (lab(x + w / 2, y + 26, label, 's') if label else '')
put(PL, 'expl.7', ground(480, '#c9b17a') + g(''.join(g(leafshape(0, 0, 1.0, a, '#8fbf9a'), 0, 0) for a in (-70, -40, -110, -140, 0, 180)) + line([(0, -20), (0, -250)], 10, 'stroke="#7a5230"') + ''.join(circ(dx, -250 - dy, 14, YEL) for dx, dy in ((-30, 10), (30, 10), (0, 40))), 160, 480, .9)
    + mangotree(560, 480, 1.0) + '<line class="o" x1="60" y1="590" x2="740" y2="590" style="stroke-width:3"/>' + lab(160, 560, 'agave: flowers once', 's') + lab(560, 560, 'mango: flowers year after year', 's').replace('560,', '560,'), SKY)
def sprout(x, y, h=60): return line([(x, y), (x, y - h)], 6, 'stroke="#5fae4a"') + g(leafshape(0, 0, .3, -30, GREEN), x - 8, y - h) + g(leafshape(0, 0, .3, 30, GREEN), x + 8, y - h + 6)
put(PL, 'expl.8', ground(470, '#d9c9a3') + carrot(140, 380, .8, 0, False) + sprout(140, 300, 50) + potato(330, 440, 1.0) + sprout(330, 410, 60) + ginger(520, 440, 1.0) + sprout(500, 420, 60) + onion(680, 430, 1.0) + sprout(680, 400, 50)
    + arrow(200, 380, 190, 340).replace('<line', '<line style="opacity:0"') + lab(140, 520, 'carrot', 's') + lab(330, 520, 'potato', 's') + lab(520, 520, 'ginger', 's') + lab(680, 520, 'onion', 's') + lab(400, 90, 'The food store feeds the new shoot', 't') + lab(400, 565, 'sugar and starch flow from store to shoot', 's'), '#e8f2f8')
put(PL, 'expl.9', ground(470, '#8a6a4a') + plant(150, 470, 130, bud=False) + plant(400, 470, 130, flowers=1) + plant(650, 470, 130, flowers=0, bud=True)
    + sun(150, 80, 34) + lab(150, 160, 'long day', 's') + sun(400, 80, 0) + moon(400, 80, 34) + lab(400, 160, 'short day', 's') + moon(650, 70, 28) + circ(700, 100, 12, YEL).replace('class="o"', 'class="o"') + lab(650, 160, 'short day + lamp at night', 's')
    + lab(150, 530, 'no flower buds', 's') + lab(400, 530, 'flowers', 's') + lab(650, 530, 'no flowers', 's'), SKY)
put(PL, 'expl.10', '<rect width="800" height="270" fill="#dfeaf4"/><rect y="270" width="800" height="330" fill="#a07048"/><path class="o" d="M0,270 q60,-30 120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0" fill="#fff"/>'
    + g('<path class="o" d="M0,-40 C30,-10 30,30 0,36 C-30,30 -30,-10 0,-40Z" fill="#e8c898"/>', 180, 420) + thermo(80, 480, 150, 20, '#4aa3df') + lab(180, 520, 'cold winter soil', 's') + arrow(300, 410, 440, 410)
    + g('<path class="o" d="M0,-40 C30,-10 30,30 0,36 C-30,30 -30,-10 0,-40Z" fill="#e8c898"/>', 580, 450) + line([(580, 410), (580, 280)], 7, 'stroke="#5fae4a"') + thermo(700, 480, 150, 110, RED) + lab(580, 540, 'warm spring: sprouting', 's') + sun(700, 70, 28) + lab(400, 560, 'The bulb needs a cold spell before it sprouts', 's').replace('560', '585'), '#dfeaf4')
put(PL, 'expl.12', ground(500, '#8a6a4a') + poly([(150, 500), (190, 500), (184, 330), (156, 330)], '#7a5230') + g(poly([(0, 0), (-6, -120), (6, -120)], '#7a5230'), 190, 340, 1, 50) + '<rect class="o" x="160" y="330" width="26" height="26" fill="#f2f2ee"/>' + g(leafshape(0, 0, .5, -40, GREEN), 170, 320) + g(leafshape(0, 0, .5, -140, GREEN), 170, 320)
    + lab(180, 560, 'graft: a twig tied on', 's') + arrow(330, 400, 400, 400).replace('<line', '<line style="opacity:0"') + mango('#8a6a3a', .9, x=470, y=560).replace('<g', '<g opacity="0"') + tree(590, 500, 1.1, '#3f8f3a') + ''.join(circ(540 + k * 50, 360 + (k % 2) * 30, 9, c) for k, c in enumerate(('#f2a81d', '#7ab648', '#d9a02a'))) + lab(590, 560, 'grown from a stone: fruits differ', 's') + lab(400, 70, 'Same kind of tree, two ways', 't'), SKY)
put(PL, 'expl.14', log(400, 270, 230, 175) + f'<line class="o" x1="400" y1="270" x2="400" y2="270"/>' + lab(620, 80, 'bark', 's') + line([(590, 95), (610, 140)], 3) + lab(150, 70, 'wide ring: good rain year', 's', 'start').replace('x="150"', 'x="60"') + line([(260, 90), (320, 200)], 3) + lab(720, 520, 'narrow ring: drought year', 's', 'end') + line([(560, 490), (470, 360)], 3).replace('560,490', '560,490') + lab(400, 580, 'Each ring is one year of growth', 's'))
put(PL, 'expl.5', ground(480, '#8a6a4a') + plant(230, 480, 160, yellow=True, pods=5) + plant(570, 480, 160, flowers=1) + lab(230, 530, 'full of pods:', 's') + lab(230, 556, 'leaves turn yellow', 's') + lab(570, 530, 'pods removed:', 's') + lab(570, 556, 'still green, new flowers', 's') + lab(400, 70, 'Soybean plants', 't'), SKY)
put(PL, 'expl.6', lab(400, 60, 'How long a plant lives', 't') + bar(150, 230, 130, '#7ab648', 'seed to seed') + lab(135, 158, 'annual', 's', 'end') + bar(150, 330, 270, '#f28c28', 'year 1 · year 2') + lab(135, 298, 'carrot', 's', 'end') + bar(150, 560, 410, '#4f9a3e', 'many years') + lab(135, 438, 'mango tree', 's', 'end')
    + '<line class="o" x1="150" y1="510" x2="710" y2="510"/>' + lab(150, 545, 'now', 's') + lab(710, 545, 'later', 's', 'end'))

# ======================= INVISIBLE LIGHT =======================
SPEC = ['#e8433b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#4a5ad8', '#8a4ac8']
def sine(x0, y0, length, amp, wl, col=INK, w=5, ph=0):
    pts = [(x0 + t, y0 - amp * math.sin(2 * math.pi * (t / wl) + ph)) for t in range(0, int(length) + 1, 4)]
    return f'<polyline class="o n" points="{" ".join(f"{x:.0f},{y:.1f}" for x, y in pts)}" style="stroke:{col};stroke-width:{w}"/>'
def rainbow(x, y, w, h):
    n = len(SPEC); return ''.join(f'<rect x="{x + i * w / n}" y="{y}" width="{w / n + 1}" height="{h}" fill="{c}"/>' for i, c in enumerate(SPEC)) + f'<rect class="o n" x="{x}" y="{y}" width="{w}" height="{h}" style="stroke-width:3"/>'
def prism(x, y, s=1): return g(poly([(0, -80), (-70, 50), (70, 50)], '#cfe9f7'), x, y, s)
def atom(x, y, s=1, orbit=True):
    b = (f'<ellipse cx="0" cy="0" rx="70" ry="24" fill="none" stroke="#1f2440" stroke-width="3" transform="rotate(30)"/><ellipse cx="0" cy="0" rx="70" ry="24" fill="none" stroke="#1f2440" stroke-width="3" transform="rotate(-30)"/>' if orbit else '') + circ(0, 0, 14, '#2a2f45') + dot(60, -36, 8, '#4aa3df') + dot(-60, 36, 8, '#4aa3df') + dot(60, 36, 8, '#4aa3df')
    return g(b, x, y, s)
def earth(x, y, r): return circ(x, y, r, '#4aa3df') + f'<path class="o" d="M{x - r * .5},{y - r * .5} q{r * .3},-{r * .2} {r * .5},0 q{r * .2},{r * .4} -{r * .2},{r * .5} q-{r * .3},-{r * .1} -{r * .3},-{r * .5}z" fill="#7ab648"/><path class="o" d="M{x + r * .1},{y + r * .2} q{r * .4},-{r * .1} {r * .5},{r * .3} q-{r * .2},{r * .4} -{r * .5},{r * .2}z" fill="#7ab648"/>'
def tower(x, y, s=1): return g('<path class="o n" d="M-30,0 L0,-170 L30,0 M-18,-60 H18 M-10,-110 H10 M-24,-30 L18,-60 M24,-30 L-18,-60" style="stroke-width:5"/>' + circ(0, -175, 8, RED), x, y, s)
def dish(x, y, s=1, rot=-30): return g(poly([(-8, 0), (8, 0), (4, 60), (-4, 60)], GREY) + g('<path class="o" d="M-60,-10 Q0,50 60,-10 Z" fill="#e6ecf5"/><line class="o" x1="0" y1="20" x2="0" y2="-40"/>', 0, 0, 1, rot), x, y, s)
def remote(x, y, s=1, rot=0): return g(rect(-20, -60, 40, 120, '#2a2f45', 10) + ''.join(circ(-8 + (k % 2) * 16, -30 + (k // 2) * 24, 6, c) for k, c in enumerate((RED, GREEN, YEL, BLUE, GREY, GREY))) + circ(0, -62, 5, '#e8593b'), x, y, s, rot)
def hand_xray(x, y, s=1, ring=False):
    b = rect(-60, 30, 120, 90, '#dfe9f2', 14)
    for k in range(5):
        a = (k - 2) * 16; L = 120 if k in (1, 2, 3) else 90
        b += g(rect(-12, -L, 24, L + 10, '#dfe9f2', 12), (k - 2) * 24, 40, 1, a) 
    for k in range(5):
        a = (k - 2) * 16
        for j in range(3): b += g(rect(-5, -(20 + j * 34), 10, 26, '#fff', 5), (k - 2) * 24, 40, 1, a)
    return g(b, x, y, s)
SP7 = ['Radio', 'Microwave', 'Infrared', 'Visible', 'Ultraviolet', 'X-ray', 'Gamma']
def strip(x, y, w, h, grad=True):
    b = ''
    for i in range(7):
        b += rect(x + i * w / 7, y, w / 7, h, ['#dfe3ea', '#e8d9c0', '#f2c9b0', '#fff', '#d9c9ee', '#c9d9ee', '#cfcfe0'][i], 0)
    b += rainbow(x + w * 3 / 7 + 8, y + 8, w / 7 - 16, h - 16)
    return b
def labels7(x, y, w, ys=()):
    return ''.join(g(text(0, 0, SP7[i], 's', 'start'), x + (i + .5) * w / 7, y, 1, -50) for i in range(7))

put(L, 'intro', rect(40, 250, 720, 90, '#dfe3ea', 6) + rainbow(330, 255, 140, 80)
    + tower(95, 250, .5).replace('<g', '<g') + remote(220, 160, .6, 25).replace('translate(220 160)', 'translate(200 195)') + g(sun(0, 0, 18), 600, 170, 1) + hand_xray(700, 195, .38)
    + lab(400, 400, 'visible light: the thin rainbow in the middle', 's') + lab(400, 450, 'much more light is there, that our eyes cannot see', 's') + lab(400, 90, 'The light we cannot see', 't'))
put(L, 'term.0', waterbg(300, '#cfe9f7').replace('<line', '<line opacity="0"') + ''.join(f'<ellipse cx="400" cy="340" rx="{40 + k * 55}" ry="{12 + k * 17}" fill="none" stroke="#1f2440" stroke-width="4"/>' for k in range(5)) + circ(400, 340, 22, '#8a6a4a') + lab(400, 565, 'A pebble sends ripples outwards', 't'), '#dff0f8')
put(L, 'term.1', sine(80, 300, 640, 70, 160, BLUE, 6) + arrow(230, 200, 390, 200) + ''.join(dot(x, 230, 6, RED) for x in (80 + 40, 80 + 200)) + lab(310, 175, 'one crest to the next', 's') + lab(400, 520, 'Distance between crests: one wavelength', 't'))
put(L, 'term.2', sine(60, 320, 680, 80, 170, BLUE, 6, math.pi / 2) + ''.join(circ(60 + 0 * 1 + k * 170, 240, 12, RED) for k in range(4)) + lab(400, 100, 'A wave side on', 't') + lab(400, 500, 'dots mark the crests (tops of the wave)', 's'))
put(L, 'term.3', rect(60, 120, 680, 70, '#fff', 4) + ''.join(f'<line x1="{60 + k * 34}" y1="120" x2="{60 + k * 34}" y2="{150 if k % 5 else 165}" stroke="#1f2440" stroke-width="3"/>' for k in range(21)) + lab(100, 230, '1 mm', 't')
    + '<path class="o n" d="M60,190 L120,280 M94,190 L520,280" style="stroke-dasharray:6 6;stroke-width:2"/>' + rect(120, 280, 400, 60, '#fff', 4) + ''.join(f'<line x1="{120 + k * 40}" y1="280" x2="{120 + k * 40}" y2="{305 if k % 5 else 320}" stroke="#1f2440" stroke-width="3"/>' for k in range(11)) + lab(320, 380, 'zoom in: 1 micrometre', 't')
    + '<path class="o n" d="M300,340 L330,420 M340,340 L460,420" style="stroke-dasharray:6 6;stroke-width:2"/>' + rect(330, 420, 130, 40, '#fff', 4) + lab(395, 505, 'zoom again: 1 nanometre', 't') + dot(360, 440, 5, RED) + dot(395, 440, 5, RED) + dot(430, 440, 5, RED))
put(L, 'term.4', sine(60, 300, 680, 70, 200, INK, 5) + ''.join(f'<line class="o" x1="{60 + k * 100}" y1="{300 - 55}" x2="{60 + k * 100}" y2="{300 + 55}" style="stroke:{"#e8433b" if k % 2 == 0 else "#4a5ad8"};stroke-width:5"/>' for k in range(1, 7, 2)) + lab(400, 150, 'electric force (red) and magnetic force (blue)', 's') + lab(400, 450, 'they swing at right angles and travel together', 's') + arrow(300, 520, 520, 520) + lab(620, 530, 'moving on', 's'))
put(L, 'term.5', strip(60, 220, 680, 100) + labels7(60, 205, 680).replace('rotate(-50)', 'rotate(-50)') + lab(400, 500, 'Visible light is a thin slice of a long strip', 't'), '#fff6e0')
put(L, 'term.6', rainbow(80, 220, 640, 140) + lab(100, 400, 'red', 't', 'start') + lab(700, 400, 'violet', 't', 'end') + lab(400, 160, 'The colours of visible light', 't'))
put(L, 'term.7', sine(60, 250, 480, 50, 120, BLUE, 5) + rect(560, 160, 40, 200, '#8a6a4a', 4) + dot(580, 250, 12, RED) + lab(580, 140, 'surface', 's') + lab(400, 450, 'light arrives as tiny packets: photons', 't') + lab(400, 500, 'one packet hits at one spot', 's'))
put(L, 'term.8', circ(230, 300, 90, '#d9c9ee') + circ(230, 300, 50, '#8a4ac8') + lab(230, 450, 'violet: a big glow', 's') + circ(570, 300, 55, '#f5c0b8') + circ(570, 300, 36, '#e8433b') + lab(570, 450, 'red: a small glow', 's') + lab(400, 80, 'Violet photons carry more energy', 't'))
put(L, 'term.9', remote(200, 360, 1.5, 70) + ''.join(f'<line x1="{290 + k * 40}" y1="{300 - k * 14}" x2="{310 + k * 40}" y2="{294 - k * 14}" stroke="#e8433b" stroke-width="5" stroke-dasharray="4 8" stroke-linecap="round"/>' for k in range(0)) + ''.join(f'<path d="M{300},{330 - 18 * k} L{700},{330 - 70 * k + 140}" stroke="#e8433b" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round" fill="none"/>' for k in range(-1, 2)) + lab(520, 120, 'invisible infrared light', 's') + lab(400, 560, 'A remote sends infrared pulses', 't'))
put(L, 'term.10', rect(380, 180, 280, 220, '#1f2440', 10) + ''.join(arrow(180, 220 + k * 50, 370, 240 + k * 40) for k in range(3)) + ''.join(f'<path class="o n" d="M{420 + k * 70},170 q10,-20 0,-40 q-10,-20 0,-40" style="stroke:#e8433b;stroke-width:4"/>' for k in range(3)) + lab(520, 450, 'black cloth', 't') + lab(520, 490, 'soaks up light, warms up', 's') + lab(240, 170, 'light in', 's'))
put(L, 'term.16', rect(100, 280, 600, 30, '#fff', 8) + ''.join(f'<line x1="{100 + k * 54.5}" y1="280" x2="{100 + k * 54.5}" y2="{300}" stroke="#1f2440" stroke-width="3"/>' + (lab(100 + k * 54.5, 345, str(k + 1), 's') if True else '') for k in range(11)) + ''.join(rect(100 + k * 54.5, 280, 54.5, 30, ['#7ab648'] * 2 + ['#f6c744'] * 3 + ['#f28c28'] * 3 + [RED] * 2 + ['#8a4ac8'] * 1 + [''][0:0] and 'red', 0) for k in range(0))
    + g(poly([(0, 0), (-14, -34), (14, -34)], '#2a2f45'), 100 + 9 * 54.5, 280) + lab(400, 150, 'UV index: 1 to 11', 't') + lab(590, 235, 'high: cover up', 's') + lab(400, 450, 'a high number means strong ultraviolet', 's'))
put(L, 'term.18', circ(400, 230, 50, RED) + circ(280, 360, 40, '#4aa3df') + circ(520, 360, 40, '#4aa3df') + line([(400, 230), (280, 360)], 8) + line([(400, 230), (520, 360)], 8) + lab(400, 242, 'O', 't') + lab(280, 372, 'O', 't') + lab(520, 372, 'O', 't') + lab(400, 480, 'Ozone: three oxygen atoms joined', 't') + lab(400, 530, 'a gas, drawn as balls and sticks', 's'))
put(L, 'term.19', f'<rect width="800" height="600" fill="#0e1636"/>' + circ(400, 780, 440, '#4aa3df') + circ(400, 780, 400, '#7ab648').replace('class="o"', 'class="o" style="stroke:none"') + circ(400, 780, 400, 'none').replace('fill="none"', 'fill="none" style="stroke:#4aa3df"') + '<circle cx="400" cy="780" r="500" fill="none" stroke="#9ad0ff" stroke-width="28" opacity=".6"/>'
    + ''.join(f'<path class="o n" d="M{200 + k * 100},40 L{230 + k * 100},230" style="stroke:#c9a0ff;stroke-width:5" marker-end="url(#a)"/>' for k in range(5)) + lab(400, 560, 'ozone layer', 't').replace('class="t"', 'class="t"'), '#0e1636')
put(L, 'term.20', rect(240, 120, 320, 360, '#1f2440', 12) + hand_xray(400, 300, 1.0).replace('#dfe9f2', '#6b7599').replace('#fff', '#f2f4ff') + lab(400, 540, 'Bones stop X-rays, so they look pale', 's'))
put(L, 'term.22', circ(400, 300, 20, '#2a2f45') + circ(400, 300, 100, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 6"') + dot(500, 300, 10, '#4aa3df') + '<path class="o n" d="M100,150 L390,290" style="stroke:#8a4ac8;stroke-width:5;stroke-dasharray:3 4" marker-end="url(#a)"/>' + '<path class="o n" d="M520,300 L700,420" style="stroke:#4aa3df;stroke-width:4" marker-end="url(#a)"/>' + lab(180, 130, 'photon', 's') + lab(690, 460, 'electron knocked out', 's') + lab(400, 450, 'atom', 's') + lab(400, 540, 'An X-ray photon can knock an electron out of an atom', 's'))
put(L, 'term.24', ''.join(rect(100 + (k % 4) * 60, 360 + (k // 4) * 50, 44, 40, '#fff', 4) for k in range(12)) + circ(560, 240, 130, '#fff').replace('class="o"', 'class="o" style="stroke-dasharray:6 6"') + ''.join(dot(500 + i * 60, 180 + j * 60, 10, '#2a2f45') for i in range(3) for j in range(3)) + ''.join(f'<line x1="{500 + i * 60}" y1="180" x2="{500 + i * 60}" y2="300" stroke="#1f2440" stroke-width="2"/><line x1="500" y1="{180 + i * 60}" x2="620" y2="{180 + i * 60}" stroke="#1f2440" stroke-width="2"/>' for i in range(3)) + lab(210, 500, 'grains of salt', 's') + lab(560, 400, 'zoom: atoms in a neat grid', 's'))
put(L, 'term.27', circ(400, 300, 22, '#2a2f45') + ''.join(dot(400 + 100 * math.cos(a), 300 + 100 * math.sin(a), 9, '#4aa3df') for a in [k * 2 * math.pi / 8 for k in range(8)]) + circ(400, 300, 100, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 6"') + lab(400, 450, 'a small dark centre', 's') + lab(400, 490, 'and a ring of electrons', 's') + lab(400, 90, 'An atom', 't'))
put(L, 'term.29', tower(400, 480, 1.4) + ''.join(f'<path class="o n" d="M{400 + s * (80 + k * 70)},{200 + 0} q{s * 14},{(k + 1) * 60 + 20} 0,{(k + 1) * 120}" style="stroke:#4aa3df;stroke-width:4;opacity:.8"/>' for k in range(3) for s in (-1, 1)).replace('0,200', '0,200') + lab(400, 560, 'Radio waves: long, they spread far', 't'), SKY)
put(L, 'term.30', ground(480, '#b9c98a') + ''.join(dish(80 + k * 130, 480 - (k % 2) * 40, .9 - (k % 2) * .1, -25) for k in range(6)) + lab(400, 560, 'Many big dishes looking at the same sky', 't'), '#c9d9f2')
put(L, 'term.32', earth(400, 300, 120) + '<circle cx="400" cy="300" r="150" fill="none" stroke="#9ad0ff" stroke-width="22" opacity=".7"/>' + lab(400, 500, 'The atmosphere: a thin blue shell', 't') + lab(400, 540, 'thin compared with the Earth', 's'), '#0e1636')
put(L, 'term.38', rect(380, 60, 30, 200, '#8a6a4a', 2) + rect(380, 340, 30, 200, '#8a6a4a', 2) + ''.join(f'<line class="o" x1="{80 + k * 40}" y1="{300 - 0}" x2="{380}" y2="{300}" style="opacity:0"/>' for k in range(0)) + ''.join(rect(600, 60 + k * 40 + (0 if k % 3 else 0), 20, 30, '#fff', 0) for k in range(0))
    + rect(600, 60, 20, 480, '#e6ecf5', 0) + ''.join(dot(610, 300 + d, 5, RED) for d in (-20, -10, 0, 10, 20, -60, 60, -150, 150, 0, 0, 20, -20, -10, 10) ) + ''.join(dot(610, y, 4, RED) for y in (120, 140, 460, 480, 100, 500)) + ''.join(arrow(150, 300, 370, 300) for _ in range(1)) + lab(170, 270, 'light', 's') + lab(510, 160, 'bands of many dots', 's') + lab(510, 420, 'few dots', 's').replace('420', '350') + lab(400, 580, 'Dots pile up into bands, like waves', 's'))
put(L, 'term.39', circ(150, 280, 60, '#fff') + circ(150, 280, 28, '#4a8a5a') + circ(150, 280, 12, '#2a2f45') + lab(150, 400, 'eye', 't') + g(rect(-60, -40, 120, 80, '#2a2f45', 10) + circ(0, 0, 24, '#9ad0ff') + circ(0, 0, 12, '#1f2440'), 400, 280) + lab(400, 400, 'camera', 't') + dish(640, 330, 1.2, -20) + lab(640, 400, 'radio dish', 't') + lab(400, 90, 'Three ways to catch light', 't'))
put(L, 'term.41', rainbow(60, 220, 680, 110) + lab(70, 380, 'red', 's', 'start') + lab(70, 410, '700 nm', 's', 'start') + lab(730, 380, 'violet', 's', 'end') + lab(730, 410, '400 nm', 's', 'end') + lab(400, 160, 'Wavelength of visible light', 't') + lab(400, 500, 'nm = nanometre, a billionth of a metre', 's'))
put(L, 'term.42', '<line class="o" x1="400" y1="130" x2="400" y2="470" style="stroke-dasharray:6 6;stroke-width:2"/>' + rect(110, 440, 580, 22, '#9ad0ff', 3) + arrow(150, 150, 400, 440) + '<path class="o n" d="M400,440 L650,150" style="stroke:#1f2440" marker-end="url(#a)"/>' + g(rect(-24, -40, 48, 70, '#2a2f45', 8) + poly([(24, -30), (60, -50), (60, 40), (24, 20)], '#f6c744'), 120, 120, .9, 40) + lab(250, 330, 'in', 's') + lab(560, 330, 'out: same angle', 's') + lab(400, 550, 'A torch beam bounces off a mirror', 't'))
put(L, 'term.43', rect(300, 230, 80, 140, RED, 6) + rect(420, 230, 80, 140, '#4aa3df', 6).replace('x="420"', 'x="300"').replace('y="230"', 'y="230"') if False else rect(140, 260, 90, 90, '#c9ced8', 6) + lab(185, 315, 'magnet', 's') + g('<path class="o n" d="M0,0 C0,-30 30,-30 30,0 L30,50 C30,80 -10,80 -10,50 L-10,10" style="stroke-width:5;stroke:#9aa0ab"/>', 480, 280) + '<path class="o n" d="M260,305 L330,305" style="stroke-dasharray:8 6;stroke-width:4" marker-end="url(#a)"/>' + lab(480, 400, 'paper clip', 's') + lab(400, 100, 'A magnet pulls without touching', 't'))
def screen_dots(x, y, w, h, rows=7):
    return rect(x, y, w, h, '#e6ecf5', 0)
put(L, 'expl.0', sine(80, 190, 640, 60, 220, BLUE, 6, math.pi / 2) + ''.join(dot(80 + k * 220, 130, 7, RED) for k in range(3)) + '<line class="o" x1="80" y1="100" x2="300" y2="100" style="stroke-width:3" marker-start="url(#a)" marker-end="url(#a)"/>' + lab(190, 82, 'wavelength', 's')
    + sine(100, 400, 200, 40, 50, '#8a4ac8', 5, math.pi / 2) + lab(200, 470, 'violet: short, tight', 's') + sine(440, 400, 280, 40, 140, RED, 5, math.pi / 2) + lab(580, 470, 'red: longer, looser', 's') + lab(400, 560, 'Wavelength: from one crest to the next', 't'))
put(L, 'expl.1', ''.join(rect(60 + i * 97, 220, 97, 130, c, 0) for i, c in enumerate(['#dfe3ea', '#e8d9c0', '#f2c9b0', '#fff', '#d9c9ee', '#c9d9ee', '#cfcfe0'])) + '<rect class="o n" x="60" y="220" width="679" height="130"/>'
    + ''.join(sine(60 + i * 97 + 4, 285, 90, 30 - i * 3, [90, 70, 50, 36, 26, 18, 12][i], '#1f2440', 3) for i in range(7)) + rainbow(60 + 3 * 97 + 18, 236, 61, 98).replace('<rect class="o n"', '<rect class="o n" opacity="0"')
    + labels7(60, 205, 679) + lab(400, 450, 'long and loose  to  short and tight', 's') + lab(400, 510, 'The rainbow we see is a thin sliver', 't') + arrow(120, 400, 680, 400))
put(L, 'expl.3', prism(250, 190, 1.2) + '<path d="M150,215 L215,205" stroke="#fff" stroke-width="8"/>' + ''.join(f'<line x1="{290}" y1="{205 + i * 6}" x2="{560}" y2="{300 + i * 20}" stroke="{c}" stroke-width="8" opacity=".9"/>' for i, c in enumerate(SPEC)) + rect(80, 400, 640, 20, '#c9a06a', 3)
    + ''.join(thermo(150 + i * 70 + (0 if i < 7 else 0), 400, 70, 22 + i, c) if False else '' for i, c in enumerate(SPEC)) + ''.join(thermo(430 + i * 38, 400, 80, 30 + i * 2, c) for i, c in enumerate(SPEC)) + thermo(430 - 40, 400, 80, 62, '#e8433b') + lab(380, 470, 'beyond red', 's') + line([(390, 440), (390, 420)], 3).replace('class="o n"', 'class="o n" opacity="0"')
    + lab(400, 560, 'The warmest reading is just past the red end', 't') + lab(600, 240, 'rainbow on the table', 's'))
put(L, 'expl.5', prism(250, 190, 1.2) + ''.join(f'<line x1="290" y1="{205 + i * 6}" x2="{520 + i * 24}" y2="{330 + i * 4}" stroke="{c}" stroke-width="8" opacity=".9"/>' for i, c in enumerate(SPEC)) + rect(480, 360, 260, 36, '#dcdcc8', 3) + rect(660, 360, 80, 36, '#6b5a8a', 3) + rect(740, 360, 40, 36, '#4a3a6a', 3).replace('x="740"', 'x="720"') + lab(620, 440, 'light-sensitive paper', 's') + lab(740, 340, 'dark', 's').replace('740', '700') + lab(400, 520, 'The paper darkens most just past the violet end', 't') + lab(400, 560, 'ultraviolet is there but unseen', 's'))
put(L, 'expl.13', rect(180, 140, 440, 280, '#dfe3ea', 16) + rect(210, 170, 300, 220, '#2a2f45', 8) + sine(225, 280, 270, 40, 90, '#f6c744', 4) + sine(225, 300, 270, 30, 70, '#f6c744', 3) + rect(530, 170, 70, 220, '#c9ced8', 6) + ''.join(circ(565 + (k % 2) * 0, 190 + k * 20, 3, '#2a2f45') if False else dot(540 + (k % 3) * 20, 185 + (k // 3) * 14, 3, '#2a2f45') for k in range(45)) + ''.join(f'<line x1="{600 + k * 24}" y1="{250 + (k % 2) * 40}" x2="{650 + k * 24}" y2="{250 + (k % 2) * 40}" stroke="#f6c744" stroke-width="3" stroke-dasharray="3 8" opacity="0"/>' for k in range(0))
    + ''.join(f'<line x1="610" y1="{200 + k * 40}" x2="710" y2="{200 + k * 40}" stroke="#f6c744" stroke-width="5" stroke-dasharray="3 8" stroke-linecap="round"/>' for k in range(4)) + lab(660, 180, 'light passes', 's') + lab(330, 120, 'long waves bounce inside', 's') + lab(550, 440, 'mesh stops long waves', 's') + lab(400, 520, 'Microwave oven door', 't'))
put(L, 'expl.15', ground(430, '#b9c98a') + '<path class="o" d="M0,430 L120,360 L260,430Z" fill="#9aa87a"/><path class="o" d="M540,430 L680,340 L800,420 L800,430Z" fill="#9aa87a"/>' + ''.join(dish(120 + k * 130, 520 - (k % 2) * 60, 1.0, -35) for k in range(5)) + lab(400, 585, 'Dishes tilted towards one patch of dusk sky', 's'), '#e9a77a')
put(L, 'expl.19', rect(60, 90, 300, 220, '#fff', 8) + ''.join(f'<line x1="{60 + k * 25}" y1="90" x2="{60 + k * 25}" y2="310" stroke="#d0d0d0" stroke-width="1"/>' for k in range(1, 12)) + ''.join(f'<line x1="60" y1="{90 + k * 22}" x2="360" y2="{90 + k * 22}" stroke="#d0d0d0" stroke-width="1"/>' for k in range(1, 10)) + sine(60, 200, 300, 50, 60, '#e0a800', 5)
    + rect(380, 90, 400, 220, '#fff', 8) + ''.join(f'<line x1="{380 + k * 33}" y1="90" x2="{380 + k * 33}" y2="310" stroke="#d0d0d0" stroke-width="1"/>' for k in range(1, 12)) + sine(380, 200, 400, 50, 400, '#e0a800', 5) + lab(210, 350, 'short and tight: yellow light', 's') + lab(580, 350, 'same kind of wave, stretched: radio', 's')
    + g(poly([(0, 0), (60, -40), (60, 40)], GREY) + rect(-40, -20, 40, 40, GREY, 4), 400, 480, 1.3) + lab(400, 560, 'a horn antenna catches the long waves', 's'))
put(L, 'expl.20', rect(60, 180, 40, 100, '#8a6a4a', 2) + rect(60, 330, 40, 100, '#8a6a4a', 2) + rect(60, 290, 40, 30, '#8a6a4a', 2).replace('<rect', '<rect opacity="0"') + rect(560, 100, 30, 400, '#e6ecf5', 0) + ''.join(arrow(0, 0, 0, 0).replace('<line', '<line opacity="0"') for _ in range(0))
    + ''.join(f'<line x1="20" y1="{y}" x2="58" y2="{y}" stroke="#f6c744" stroke-width="4"/>' for y in (240, 255, 380, 395)).replace('x1="20"', 'x1="10"') + ''.join(dot(575, y, 4, RED) for y in (300, 310, 300, 295, 305, 305, 298, 302, 215, 395, 220, 390, 150, 450, 300, 300, 304, 296)) + ''.join(dot(575, y, 4, RED) for y in (250, 248, 360, 352, 190, 410))
    + lab(80, 150, 'wall with two slits', 's') + lab(575, 70, 'screen', 's') + lab(430, 330, 'many dots here', 's', 'end').replace('x="430"', 'x="540"').replace('y="330"', 'y="240"').replace('many dots here', '') + lab(400, 545, 'One dot at a time, they build up bands', 't'))

# ======================= STORED ENERGY =======================
def stone(x, y, s=1): return g('<path class="o" d="M-30,10 C-34,-20 -10,-34 18,-28 C40,-20 38,10 22,18 C0,24 -24,22 -30,10Z" fill="#9aa0ab"/>', x, y, s)
def bandit(x, y, s=1, stretch=False):
    w = 90 if stretch else 50
    return g(f'<path class="o n" d="M-{w},0 Q0,{40 if not stretch else 4} {w},0" style="stroke:#e8593b;stroke-width:9"/>' + rect(-w - 16, -30, 14, 60, '#8a6a4a', 3) + rect(w + 2, -30, 14, 60, '#8a6a4a', 3), x, y, s)
def coconut(x, y, s=1): return g(circ(0, 0, 26, '#8a5a35') + dot(-8, -6, 4, '#3a2a1a') + dot(8, -6, 4, '#3a2a1a') + dot(0, 6, 4, '#3a2a1a'), x, y, s)
def palm(x, y, s=1): return g('<path class="o" d="M-12,0 Q-20,-120 0,-240 L16,-240 Q0,-120 12,0Z" fill="#9a7a4a"/>' + ''.join(g('<path class="o" d="M0,0 Q60,-40 110,10 Q60,-10 0,0Z" fill="#4f9a3e"/>', 8, -240, 1, a) for a in (-20, -90, -160, 30, 100)), x, y, s)
def bag(x, y, s=1, label=''): return g('<path class="o" d="M-50,50 L-60,-30 Q0,-60 60,-30 L50,50Z" fill="#f2e6c4"/>' + text(0, 14, label, 's'), x, y, s)
def marble(x, y, r=14): return circ(x, y, r, RED)
def bowl(x, y, w=240): return f'<path class="o" d="M{x - w / 2},{y - 80} Q{x - w / 2 + 20},{y + 30} {x},{y + 30} Q{x + w / 2 - 20},{y + 30} {x + w / 2},{y - 80}Z" fill="#c9a06a"/>'
def book(x, y, w=120, h=26, c=BLUE): return rect(x, y, w, h, c, 4)
def arrow_d(x1, y1, x2, y2): return arrow(x1, y1, x2, y2)
EN = lambda k, body, bg=CREAM: put(E, k, body, bg)
EN('term.0', ground(480, '#c9b17a') + stone(400, 190, 2) + arrow(400, 260, 400, 430) + stone(400, 440, 1.4).replace('translate(400 440)', 'translate(400 450)') + lab(220, 190, 'stone held up: stored energy', 's', 'middle') + lab(220, 400, 'falls: energy of movement', 's') + lab(400, 565, 'A lifted stone gives out energy as it falls', 't').replace('565', '570'), SKY)
EN('term.1', bandit(400, 300, 1.5, False) + lab(400, 420, 'resting rubber band', 's') + bandit(400, 120, 1.5, True) + lab(400, 200, 'stretched: holds stored energy', 's').replace('y="200"', 'y="190"') + lab(400, 560, 'Let go and the stored energy comes out', 't').replace('560', '540'))
EN('term.2', ground(500, '#c9b17a') + palm(260, 500, 1.2) + coconut(280, 250, .8) + '<line class="o" x1="470" y1="500" x2="470" y2="240" style="stroke-width:3" marker-start="url(#a)" marker-end="url(#a)"/>' + lab(560, 380, 'height', 't') + lab(400, 570, 'High coconut: potential energy from height', 's'), SKY)
EN('term.3', ground(500, '#c9b17a') + palm(200, 500, 1.1) + coconut(480, 250, .9) + arrow(480, 290, 480, 440) + lab(620, 350, 'Earth pulls down', 's') + coconut(480, 470, .9).replace('translate(480 470)', 'translate(480 475)') + lab(400, 575, 'The Earth pulls a falling coconut with a force', 's'), SKY)
EN('term.5', ground(520, '#c9b17a') + bag(330, 440, 1, '1 kg') + arrow(330, 360, 330, 220) + '<line class="o" x1="520" y1="500" x2="520" y2="220" style="stroke-width:3" marker-start="url(#a)" marker-end="url(#a)"/>' + lab(600, 360, '1 metre', 't') + lab(330, 180, 'rice stored 10 joules', 's').replace('330,', '330,') + lab(400, 575, 'Lifting 1 kg by 1 metre stores about 10 joules', 's'), SKY)
EN('term.9', rect(300, 100, 200, 340, '#4a7ab8', 30) + rect(380, 440, 40, 90, '#c9ced8', 6) + '<path class="o n" d="M360,260 q40,-20 80,0 t0,40 t-80,0 t80,40" style="stroke-width:6"/>' + lab(400, 570, "The pen's spring pushes the tip back out", 's').replace('570', '575') + lab(400, 70, 'spring inside', 's').replace('y="70"', 'y="60"'))
EN('term.12', ground(500, '#8fbf6a') + rect(180, 100, 440, 20, '#8a6a4a', 4) + rect(190, 100, 20, 400, '#8a6a4a', 4) + rect(590, 100, 20, 400, '#8a6a4a', 4) + line([(340, 120), (300, 360)], 4) + line([(460, 120), (500, 360)], 4).replace('500,360', '500,360') + rect(290, 360, 220, 18, '#e8593b', 4) + lab(400, 560, 'A swing is a pendulum', 't') + '<path class="o n" d="M240,300 q-30,-60 0,-110" style="stroke-width:4;stroke-dasharray:8 8" marker-end="url(#a)"/>', SKY)
EN('term.15', bowl(400, 330, 340) + marble(400, 330, 22) + lab(400, 470, 'Marble at the bottom of the bowl: the valley', 's') + lab(400, 90, 'Stable', 't'))
EN('term.16', bowl(400, 330, 340) + marble(500, 262, 22) + '<path class="o n" d="M470,200 q-60,-40 -120,10" style="stroke-dasharray:8 8" marker-end="url(#a)"/>' + lab(400, 470, 'Pushed up the side, it rolls back down', 's') + lab(400, 90, 'Stable', 't'))
EN('term.17', ground(500, '#c9b17a') + g(poly([(-14, 0), (14, 0), (14, -240), (0, -280), (-14, -240)], YEL) + poly([(-14, -240), (14, -240), (0, -280)], '#e8b48a'), 400, 500, 1, 14) + '<path class="o n" d="M470,230 q60,60 40,170" style="stroke-dasharray:8 8" marker-end="url(#a)"/>' + lab(400, 570, 'A pencil on its point is unstable: it falls', 's'), '#e6efd9')
EN('term.18', ground(400, '#c9a06a') + marble(400, 372, 22) + lab(400, 480, 'A marble on a flat table stays where you put it', 's') + lab(400, 100, 'Neutral', 't'), '#dfeaf4')
EN('term.22', ''.join(circ(150 + i * 100, 200 + j * 100, 22, '#8f98a8') for i in range(6) for j in range(3)) + ''.join(line([(150 + i * 100 + 22, 200 + j * 100), (150 + (i + 1) * 100 - 22, 200 + j * 100)], 4) for i in range(5) for j in range(3)) + ''.join(line([(150 + i * 100, 222 + j * 100), (150 + i * 100, 278 + j * 100)], 4) for i in range(6) for j in range(2)) + lab(400, 100, 'Steel: atoms held in neat rows', 't') + lab(400, 540, 'The joins act like tiny springs', 's'))
EN('term.24', f'<rect width="800" height="600" fill="#0e1636"/>' + circ(400, 560, 150, '#4aa3df') + g(poly([(0, -90), (-18, 0), (18, 0)], '#e6ecf5') + poly([(-18, 0), (-34, 30), (-18, 20)], RED) + poly([(18, 0), (34, 30), (18, 20)], RED) + poly([(-10, 0), (0, 40), (10, 0)], '#f6a02a'), 400, 330, 1.3) + ''.join(dot(60 + k * 97 % 700, 40 + k * 53 % 220, 2, '#fff') for k in range(15)) + lab(580, 250, 'about 11.2 km every second', 's') + lab(400, 590, 'Fast enough to leave the Earth', 's'), '#0e1636')
EN('term.28', rect(100, 120, 600, 30, '#c9ced8', 4) + ''.join(f'<path class="o n" d="M{x},150 l0,20 l-14,16 l28,22 l-28,22 l28,22 l-14,16 l0,20" style="stroke-width:5"/>' for x in (200,)) + rect(160, 400, 80, 50, '#8f98a8', 6) + lab(200, 480, '10 N', 't') + lab(600, 300, '20 N', 't') + rect(560, 400, 80, 50, '#8f98a8', 6).replace('y="400"', 'y="470"') + lab(400, 560, 'Stretch it twice as far, it pulls twice as hard', 's') + lab(400, 80, 'Hooke: force grows with stretch', 't'))
EN('term.36', rect(280, 360, 240, 20, '#e8593b', 6) + ''.join(el(300 + k * 22, 342, 10, 6, '#fff') for k in range(1)) + ''.join(f'<polygon class="o" points="{340 + k * 40},{260 - k % 2 * 14} {356 + k * 40},{266 - k % 2 * 14} {350 + k * 40},{284 - k % 2 * 14} {336 + k * 40},{278 - k % 2 * 14}" fill="#fff"/>' for k in range(3)) + ''.join(lab(300 + k * 40, 405, '-', 't') for k in range(4)).replace('405', '358').replace('class="t"', 'class="t" fill="#1f2440"') + lab(400, 470, 'A rubbed plastic comb picks up bits of paper', 's') + lab(400, 100, 'Comb with charge', 't'))
EN('term.42', '<rect width="800" height="600" fill="#bfe3f5"/><path class="o" d="M60,300 L300,120 L300,380 L60,380Z" fill="#8f98a8"/><rect class="o" x="300" y="120" width="30" height="260" fill="#c9ced8"/><path d="M330,260 q100,40 200,90 L330,380Z" fill="#7cc4e6" opacity=".9"/>'.replace('<path d="M330', '<path d="M330') + '<path class="o" d="M0,430 H800 V600 H0Z" fill="#7cc4e6"/>' + circ(600, 440, 50, '#2a2f45') + ''.join(g(el(0, -34, 10, 28, '#9aa0ab'), 600, 440, 1, k * 90) for k in range(4)) + lab(180, 260, 'dam', 't') + lab(600, 540, 'turbine', 's') + lab(400, 580, 'Falling water spins the turbine', 's'), '#bfe3f5')

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, v in o.items(): open(os.path.join(out, k + '.svg'), 'w').write(v)
    print(len(o), 'svgs written to', out)

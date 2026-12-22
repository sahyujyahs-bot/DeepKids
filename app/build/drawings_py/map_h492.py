"""Code-drawn single objects, set-ups and diagrams (batch h492): 'Spot it around you' and set-up step pictures.
python3 app/build/drawings_py/map_h492.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

RED, ORG, YEL, PURPLE, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#8a4fb3', '#4aa3df', '#5fae4a'
W, GREY, BROWN, WOOD, STEEL = '#ffffff', '#b9b4a6', '#a0693a', '#c9915a', '#c9d3dc'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 44, s, 't')
def st(sw=4): return f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
def R(x, y, w, h, f, rx=0, sw=4, ex=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" {st(sw)} {ex}/>'
def C(x, y, r, f, sw=4, ex=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {st(sw)} {ex}/>'
def E(x, y, rx, ry, f, rot=0, sw=4, ex=''): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" transform="rotate({rot} {x:.1f} {y:.1f})" {st(sw)} {ex}/>'
def P(ps, f, sw=4, ex=''): return '<polygon points="%s" fill="%s" %s %s/>' % (' '.join(f'{x:.1f},{y:.1f}' for x, y in ps), f, st(sw), ex)
def L(ps, col=INK, w=4, dash=None): return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"%s/>' % (' '.join(f'{x:.1f},{y:.1f}' for x, y in ps), col, w, f' stroke-dasharray="{dash}"' if dash else '')
def D(d, f='none', sw=4, col=INK, ex=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {ex}/>'
def arrow(x0, y0, x1, y1, col=INK, w=4):
    a = math.atan2(y1 - y0, x1 - x0); l = 13 + w
    h = [(x1, y1), (x1 - l * math.cos(a - .45), y1 - l * math.sin(a - .45)), (x1 - l * math.cos(a + .45), y1 - l * math.sin(a + .45))]
    return L([(x0, y0), (x1 - l * .6 * math.cos(a), y1 - l * .6 * math.sin(a))], col, w) + P(h, col, 2)
def ground(y, col='#9ad07a'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{col}"/><line x1="0" y1="{y}" x2="800" y2="{y}" {st(4)}/>'
def sky(h, col='#bfe3f5'): return f'<rect width="800" height="{h}" fill="{col}"/>'

# ---- compass in a wooden box
b = R(130, 120, 540, 400, WOOD, 14) + R(160, 150, 480, 340, '#a77d44', 8)
b += D('M130,120 L670,120', sw=4) + R(190, 90, 420, 30, '#b88650', 8)
b += C(400, 320, 150, '#d9a441') + C(400, 320, 122, '#fff6e0') + C(400, 320, 122, 'none', 3)
for k in range(36):
    a = math.radians(k * 10); r0 = 110 if k % 9 else 100
    b += f'<line x1="{400 + 122 * math.sin(a):.1f}" y1="{320 - 122 * math.cos(a):.1f}" x2="{400 + r0 * math.sin(a):.1f}" y2="{320 - r0 * math.cos(a):.1f}" {st(2.5)}/>'
b += P([(400, 215), (418, 320), (400, 330), (382, 320)], RED, 3.5) + P([(400, 425), (418, 320), (400, 310), (382, 320)], W, 3.5) + C(400, 320, 7, '#d9a441', 3)
for s, x, y in (('N', 400, 208), ('E', 520, 330), ('S', 400, 452), ('W', 280, 330)): b += T(x, y - (4 if s == 'N' else 0) if s != 'N' else 200, s, 't') if False else ''
b += T(400, 195, 'N') + T(488, 327, 'E') + T(400, 465, 'S') + T(312, 327, 'W')
b += T(400, 560, 'The needle swings and settles pointing north', 's')
put('sci.magnets.magnets-and-materials.L3', 'spot.4', title('A brass compass in its box') + b)

# ---- stepwell: cross-section
b = f'<rect x="0" y="120" width="800" height="480" fill="#c9a36a"/>' + sky(120)
steps = [(60 + i * 62, 120 + i * 40) for i in range(8)]
stair = [(60, 120)] + [p for i, (x, y) in enumerate(steps) for p in ((x, y + 40), (x + 62, y + 40))][:-0 or None]
stair = [(60, 120)]
for i in range(8): stair += [(60 + i * 62, 120 + (i + 1) * 40), (60 + (i + 1) * 62, 120 + (i + 1) * 40)]
stair += [(556, 120 + 8 * 40)]
hole = [(60, 120)] + stair[1:] + [(556, 440), (556, 120)]
b += P(hole, '#fff6e0', 4)
b += P([(268, 360), (556, 360), (556, 440), (268, 440)], BLUE, 0, 'fill-opacity=".8"') if False else ''
b += f'<rect x="372" y="360" width="184" height="80" fill="{BLUE}" fill-opacity=".85"/>' + L([(372, 360), (556, 360)], INK, 3)
b += P(hole, 'none', 4)
b += T(150, 220, 'Steps going down', 's', 'start') if False else ''
b += T(630, 180, 'Steps') + arrow(600, 190, 520, 270, INK, 3) + T(650, 480, 'Water') + arrow(640, 462, 560, 420, INK, 3)
b += T(400, 560, 'A side view cut through the ground (a drawing, not a real place)', 's')
put('sci.water.water-sources-and-uses.L3', 'spot.4', title('Stone steps down to the water') + b)

# ---- bubbly batter in a steel vessel
b = ground(440, '#e9dfc4') + R(240, 220, 320, 220, STEEL, 10) + R(240, 220, 320, 28, '#aeb9c3', 6)
b += E(400, 222, 160, 36, '#eef2f5') + E(400, 218, 138, 26, '#fbf1d4', 3)
b += D('M262,218 C262,150 330,120 400,118 C470,120 538,150 538,218 C500,240 300,240 262,218Z', '#fbf1d4')
random.seed(4)
for _ in range(22):
    x, y, r = random.uniform(290, 510), random.uniform(150, 220), random.uniform(4, 11)
    b += C(x, y, r, '#fffbea', 2.5)
b += R(215, 300, 30, 16, STEEL, 6) + R(555, 300, 30, 16, STEEL, 6) + L([(262, 270), (262, 410)], W, 6)
b += T(400, 500, 'Risen batter, full of bubbles', 's')
put('sci.what-is-life.cells.L3', 'spot.2', title('Batter that has risen overnight') + b)

# ---- rock salt in a bin
b = ground(470, '#e9dfc4') + P([(130, 250), (670, 250), (620, 470), (180, 470)], '#9aa4ad') + P([(130, 250), (670, 250), (660, 280), (140, 280)], '#c7ced4')
random.seed(7)
pinks = ['#eaa9a0', '#f2c3b8', '#d98f88', '#f7d6cc']
for i in range(26):
    cx, cy = random.uniform(170, 630), random.uniform(190, 250); n = 6; r = random.uniform(24, 40)
    ps = [(cx + r * math.cos(k * 6.283 / n + random.uniform(-.3, .3)) * random.uniform(.7, 1.1), cy + r * math.sin(k * 6.283 / n) * .7) for k in range(n)]
    b += P(ps, random.choice(pinks), 3)
b += R(130, 250, 540, 6, 'none', 0, 0) + P([(130, 280), (670, 280), (640, 400), (160, 400)], '#9aa4ad', 0)
b += L([(130, 250), (180, 470)], INK, 4) + L([(670, 250), (620, 470)], INK, 4) + L([(180, 470), (620, 470)], INK, 4)
b += T(400, 540, 'Pink chunks of rock salt', 's')
put('sci.what-is-life.edge-of-life.L3', 'spot.4', title('Rock salt in a shop bin') + b)

# ---- graph, points rising along a line
b = R(110, 90, 600, 440, W, 6, 3)
for k in range(1, 10): b += f'<line x1="{110 + k * 60}" y1="90" x2="{110 + k * 60}" y2="530" stroke="#d9d4c3" stroke-width="2"/>' if k < 10 else ''
for k in range(1, 8): b += f'<line x1="110" y1="{90 + k * 55}" x2="710" y2="{90 + k * 55}" stroke="#d9d4c3" stroke-width="2"/>'
b += arrow(150, 500, 150, 100, INK, 5) + arrow(150, 500, 690, 500, INK, 5)
b += L([(170, 470), (670, 150)], RED, 5, '10 7')
for x, y in [(190, 440), (260, 430), (330, 360), (400, 330), (470, 290), (540, 230), (610, 205)]: b += C(x, y, 9, BLUE, 3.5)
put('sci.electricity.storing-charge.L5', 'setup.p1.2', b)

# ---- thick wall and thin wall
def bricks(x, y, w, h, col):
    s = R(x, y, w, h, col, 0, 4)
    rows = int(h // 30)
    for r in range(1, rows): s += f'<line x1="{x}" y1="{y + r * 30}" x2="{x + w}" y2="{y + r * 30}" {st(2.5)}/>'
    for r in range(rows):
        off = 0 if r % 2 == 0 else 24
        xx = x + off + 48
        while xx < x + w - 2:
            s += f'<line x1="{xx}" y1="{y + r * 30}" x2="{xx}" y2="{y + r * 30 + 30}" {st(2.5)}/>'; xx += 48
    return s
b = ground(470, '#e9dfc4') + bricks(80, 150, 300, 320, '#c9785a') + bricks(500, 150, 90, 320, '#d98c6a')
b += arrow(80, 125, 380, 125, INK, 3) + arrow(380, 125, 80, 125, INK, 3) + arrow(500, 125, 590, 125, INK, 3) + arrow(590, 125, 500, 125, INK, 3)
b += T(230, 108, 'Thick old wall') + T(545, 108, 'Thin new wall') + T(400, 540, 'Seen from above, as a slice through each wall', 's')
b = b.replace(ground(470, '#e9dfc4'), '')
put('sci.energy.heat.L5', 'spot.4', title('Two walls, side by side') + b)

# ---- moong seeds under water
b = ground(470, '#e9dfc4') + D('M150,250 L650,250 C650,420 560,470 400,470 C240,470 150,420 150,250Z', STEEL)
b += D('M165,300 L635,300 C630,410 550,455 400,455 C250,455 170,410 165,300Z', BLUE, 0, INK, 'fill-opacity=".6"') + E(400, 250, 250, 26, '#eef2f5')
b += D('M165,300 C300,314 500,286 635,300', 'none', 3, W)
random.seed(2)
for i in range(46):
    x, y = random.uniform(230, 570), random.uniform(380, 440)
    if ((x - 400) / 250) ** 2 + ((y - 300) / 160) ** 2 < 1: b += E(x, y, 14, 9, '#7bb35a', random.uniform(-60, 60), 3)
b += T(400, 540, 'Moong seeds in a steel bowl, covered with water', 's') + E(400, 250, 250, 26, 'none', 0, 4)
put('sci.forces.everyday-forces.L4', 'setup.p2.0', b)

# ---- five sheets with slips
b = ''
for i in range(5):
    x = 40 + i * 148
    b += R(x, 170, 128, 250, W, 4, 4)
    for j in range(3): b += R(x + 20 + (j % 2) * 40, 195 + j * 70, 52, 32, '#f6d98a', 3, 3) + L([(x + 28 + (j % 2) * 40, 211 + j * 70), (x + 62 + (j % 2) * 40, 211 + j * 70)], INK, 2.5)
b += T(400, 490, 'Five sheets, slips on each', 's')
put('sci.frontiers.gene-editing.L4', 'setup.a1.1', b)

# ---- page with four boxes joined by arrows
b = R(90, 100, 620, 400, W, 6, 4)
pos = [(130, 140), (130, 340), (440, 340), (440, 140)]
pos = [(120, 180), (320, 180), (520, 180), (320, 360)]
pos = [(110, 150), (440, 150), (440, 340), (110, 340)]
for i, (x, y) in enumerate(pos): b += R(x, y, 200, 110, '#f6efd6', 10, 4) + T(x + 100, y + 68, str(i + 1), 't')
b += arrow(312, 205, 436, 205) + arrow(540, 264, 540, 336) + arrow(436, 395, 316, 395) + arrow(210, 336, 210, 266)
put('sci.frontiers.medicine-of-tomorrow.L4', 'setup.p1.1', b)

# ---- light switch with a faint glowing dot
b = R(0, 0, 800, 600, '#e8d9b8', 0, 0) + R(250, 90, 300, 420, '#f6f1e3', 24, 5) + R(325, 190, 150, 220, '#ece6d2', 14, 4) + R(340, 205, 120, 100, '#fffdf4', 10, 3)
b += f'<rect x="345" y="310" width="110" height="85" rx="8" fill="#f0eadb" {st(3)}/>'
b += C(400, 450, 22, '#bff5a8', 0, 'fill-opacity=".4"') + C(400, 450, 11, '#7ee36c', 3.5)
for k in range(8): a = k * math.pi / 4; b += f'<line x1="{400 + 20 * math.cos(a):.1f}" y1="{450 + 20 * math.sin(a):.1f}" x2="{400 + 30 * math.cos(a):.1f}" y2="{450 + 30 * math.sin(a):.1f}" stroke="#7ee36c" stroke-width="3" stroke-linecap="round"/>'
b += C(290, 130, 8, '#c9c3ad', 3) + C(510, 470, 8, '#c9c3ad', 3) + T(400, 560, 'A tiny glowing dot on the switch', 's')
put('sci.light.living-light.L3', 'spot.6', title('A switch that glows in the dark') + b)

# ---- zoomed phone photo made of rough dots (pixels)
b = R(210, 70, 380, 480, '#2b2f4a', 36, 5) + R(228, 120, 344, 370, '#101426', 6, 3) + C(400, 95, 7, '#3d4268', 2)
cols = 11; rows = 11; sz = 344 / cols
pal = {'s': '#8fd0f2', 'h': '#5fae4a', 'u': '#ffd84a', 'd': '#3f8a3a', 'w': '#cfe9f7'}
random.seed(3)
for r in range(rows):
    for c in range(cols):
        k = 's' if r < 6 else 'h' if r < 8 else 'd'
        if (c - 8) ** 2 + (r - 2) ** 2 <= 3: k = 'u'
        if r in (2, 3) and c in (2, 3): k = 'w'
        if r == 5 and c in (1, 2, 3): k = 'h'
        if r == 6 and c in (0, 1, 2, 3, 4): k = 'h'
        b += f'<rect x="{228 + c * sz:.1f}" y="{122 + r * (366 / rows):.1f}" width="{sz:.1f}" height="{366 / rows:.1f}" fill="{pal[k]}" stroke="#101426" stroke-width="1.5"/>'
b += C(400, 522, 14, '#3d4268', 3) + T(400, 590, 'Zoom in: the picture breaks into blocks of colour', 's')
put('sci.light.what-is-light.L5', 'spot.4', title('A photo, zoomed in a lot') + b)

# ---- blue gate with a magnet
b = R(0, 0, 800, 600, '#e8d9b8', 0, 0) + R(90, 80, 40, 470, '#c9c3ad', 0) + R(670, 80, 40, 470, '#c9c3ad', 0)
for x0 in (130, 400):
    b += R(x0, 130, 270, 380, 'none', 0, 6)
    b += R(x0, 130, 270, 380, '#3f7fd0', 0, 0, 'fill-opacity="0"')
    for k in range(1, 7): b += R(x0 + k * 38 - 7, 130, 14, 380, '#3f7fd0', 0, 3)
    b += R(x0, 130, 270, 22, '#3f7fd0', 0, 4) + R(x0, 488, 270, 22, '#3f7fd0', 0, 4) + R(x0, 300, 270, 18, '#3f7fd0', 0, 4)
# horseshoe magnet on the bars
b += D('M318,330 L318,390 C318,470 410,470 410,390 L410,330', 'none', 36, INK) + D('M318,330 L318,390 C318,470 410,470 410,390 L410,330', 'none', 26, RED)
b += R(301, 300, 34, 44, '#d4d9de', 3, 3) + R(393, 300, 34, 44, '#d4d9de', 3, 3)
b += T(400, 570, 'A magnet sticks to the painted iron gate', 's')
put('sci.materials.magnetic-materials.L3', 'spot.1', title('A blue gate and a magnet') + b)

# ---- tea leaves in a tray
b = R(80, 120, 640, 400, '#9a7a50', 14) + R(105, 145, 590, 350, '#d9c9a0', 8)
def leaf(x, y, s, rot, col): return E(x, y, 12 * s, 5 * s, col, rot, max(2, 2.5 * s / 1.2)) + f'<line x1="{x - 11 * s:.1f}" y1="{y:.1f}" x2="{x + 11 * s:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="1.5" transform="rotate({rot} {x:.1f} {y:.1f})"/>'
random.seed(9)
for (x0, x1, s, col) in ((120, 295, 1.9, '#6e8f3a'), (310, 490, 1.0, '#7f6a38'), (505, 685, .6, '#5a4228')):
    for _ in range(int(14 / s ** 1.2 + 6)): b += leaf(random.uniform(x0 + 25, x1 - 25), random.uniform(190, 440), s, random.uniform(-80, 80), col)
b += L([(300, 150), (300, 490)], '#a58a5a', 3, '8 7') + L([(497, 150), (497, 490)], '#a58a5a', 3, '8 7')
b += T(207, 120 + 0, '', 's') + T(207, 548, 'Large') + T(400, 548, 'Medium') + T(593, 548, 'Small')
put('sci.materials.sorting-materials.L3', 'spot.7', title('Tea leaves, sorted by size') + b)

# ---- giant wheel at night
b = f'<rect width="800" height="600" fill="#1f2a5c"/>' + ground(520, '#2e3a6c')
random.seed(11)
for _ in range(40): b += C(random.uniform(10, 790), random.uniform(10, 280), random.choice([1.5, 2, 2.5]), '#fff6c8', 0)
cx, cy, R0 = 400, 285, 200
b += L([(cx - 120, 520), (cx, cy), (cx + 120, 520)], '#8c93a6', 14) + L([(cx - 120, 520), (cx, cy), (cx + 120, 520)], '#c9d3dc', 6)
b += C(cx, cy, R0, 'none', 10, 'stroke="#ffd84a"') if False else f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="none" stroke="#ffd84a" stroke-width="8"/><circle cx="{cx}" cy="{cy}" r="{R0 * .55}" fill="none" stroke="#ff6fa8" stroke-width="6"/>'
for k in range(12):
    a = k * math.pi / 6
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + R0 * math.cos(a):.1f}" y2="{cy + R0 * math.sin(a):.1f}" stroke="#ff6fa8" stroke-width="5"/>'
cols = ['#e8593b', '#4aa3df', '#f6c744', '#5fae4a', '#8a4fb3', '#f28c28']
for k in range(12):
    a = k * math.pi / 6; x, y = cx + R0 * math.cos(a), cy + R0 * math.sin(a)
    b += C(cx + (R0 + 12) * math.cos(a), cy + (R0 + 12) * math.sin(a), 5, '#fff6c8', 0)
    b += R(x - 17, y - 4, 34, 34, cols[k % 6], 6, 3.5)
b += C(cx, cy, 20, '#ffd84a', 4) + T(400, 575, 'A giant wheel, lit up at the fair', 's')
b = b.replace(T(400, 575, 'A giant wheel, lit up at the fair', 's'), f'<text x="400" y="578" text-anchor="middle" style="font:600 21px sans-serif;fill:#fff6c8">A giant wheel, lit up at the fair</text>')
put('sci.motion.spinning.L3', 'spot.3', b)

# ---- jhumka earrings swinging
def jhumka(x, y):
    g = C(x, y, 11, '#e6b73a', 3.5) + P([(x - 6, y + 9), (x + 6, y + 9), (x + 7, y + 34), (x - 7, y + 34)], '#e6b73a', 3.5)
    g += D(f'M{x - 16},{y + 34} L{x + 16},{y + 34} C{x + 20},{y + 70} {x + 52},{y + 90} {x + 56},{y + 130} L{x - 56},{y + 130} C{x - 52},{y + 90} {x - 20},{y + 70} {x - 16},{y + 34}Z', '#f0c850', 4)
    g += E(x, y + 130, 56, 11, '#e6b73a', 0, 4)
    for k in range(-2, 3): g += C(x + k * 22, y + 148, 7, '#fff6e0', 2.5) + L([(x + k * 22, y + 136), (x + k * 22, y + 141)], INK, 2)
    g += C(x, y + 80, 7, RED, 2.5) + C(x - 22, y + 108, 6, RED, 2.5) + C(x + 22, y + 108, 6, RED, 2.5)
    return g
b = ''
for px in (210, 590):
    for rot, op in ((-17, .28), (17, .28), (0, 1)):
        b += f'<g opacity="{op}" transform="translate({px} 110) rotate({rot}) scale(1.6) translate({-px} -90)">' + jhumka(px, 90) + '</g>'
    b += C(px, 110, 7, '#8c93a6', 3)
b += T(400, 575, 'A pair of gold jhumkas, swinging to and fro', 's')
put('sci.motion.swings-and-pendulums.L3', 'spot.3', title('Earrings that swing') + b)

# ---- worm castings (curly heaps) on wet grass
def castings(seed, n, wet=True):
    random.seed(seed); s = ground(110, '#8dc86e')
    s = f'<rect width="800" height="600" fill="#8dc86e"/>'
    for _ in range(160):
        x, y = random.uniform(0, 800), random.uniform(0, 600); a = random.uniform(-.5, .5)
        s += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + a * 14:.0f}" y2="{y - 20:.0f}" stroke="#5fae4a" stroke-width="3" stroke-linecap="round"/>'
    for _ in range(40):
        x, y = random.uniform(30, 770), random.uniform(80, 560)
        s += E(x, y, 10, 4, '#a9d8f0', random.uniform(-30, 30), 2, 'fill-opacity=".7"')
    spots = [(180, 250), (420, 200), (610, 330), (300, 440), (520, 480), (110, 460)][:n]
    for x, y in spots:
        s += f'<g transform="translate({x} {y}) scale(1.7) translate({-x} {-y})">'
        s += E(x, y + 24, 56, 14, '#4a3626', 0, 0, 'opacity=".25"')
        s += E(x, y + 14, 46, 13, '#6b4a32') + E(x + 2, y + 2, 34, 11, '#7a553a') + E(x - 2, y - 9, 22, 8, '#6b4a32')
        s += D(f'M{x - 26},{y + 6} C{x - 10},{y + 14} {x + 14},{y + 14} {x + 28},{y + 4}', 'none', 3, '#3d2b1c') + D(f'M{x - 16},{y - 6} C{x - 4},{y} {x + 8},{y} {x + 18},{y - 6}', 'none', 3, '#3d2b1c') + '</g>'
    return s
put('sci.waste.compost-and-disposal.L3', 'spot.4', title('Curly piles of mud on wet grass') + castings(5, 5))
put('sci.planet-earth.soil-and-crops.L3', 'spot.4', title('Small heaps of soil on a wet lawn') + castings(8, 6))

# ---- score sheet with plus and minus marks
b = R(120, 80, 560, 440, W, 8, 4)
for k in range(1, 6): b += f'<line x1="120" y1="{80 + k * 73}" x2="680" y2="{80 + k * 73}" {st(2.5)}/>'
b += L([(400, 80), (400, 520)], INK, 3)
marks = [('+', '+'), ('+', '-'), ('-', '+'), ('+', '+'), ('-', '-'), ('+', '-')]
def pm(x, y, plus):
    s = L([(x - 16, y), (x + 16, y)], '#2f8f46' if plus else RED, 7)
    return s + (L([(x, y - 16), (x, y + 16)], '#2f8f46', 7) if plus else '')
for i, (a_, b_) in enumerate(marks):
    y = 80 + i * 73 + 37
    b += pm(260, y, a_ == '+') + pm(540, y, b_ == '+')
put('sci.sky.exploring-space.L5', 'setup.g1.3', b)

# ---- rain drops on a green leaf
def veined(cx, cy, rx, ry, rot, col='#4aa04a'):
    s = f'<g transform="rotate({rot} {cx} {cy})">' + E(cx, cy, rx, ry, col)
    s += L([(cx - rx, cy), (cx + rx * .9, cy)], '#2f7a35', 4)
    for k in range(-3, 4):
        if k: s += L([(cx + k * rx / 4.2, cy), (cx + k * rx / 4.2 + rx * .18, cy - ry * .75 * (1 - abs(k) / 5))], '#2f7a35', 2.5) + L([(cx + k * rx / 4.2, cy), (cx + k * rx / 4.2 + rx * .18, cy + ry * .75 * (1 - abs(k) / 5))], '#2f7a35', 2.5)
    return s + '</g>'
def drop(x, y, r): return C(x, y, r, '#cdeefc', 3) + f'<circle cx="{x - r * .35:.1f}" cy="{y - r * .35:.1f}" r="{r * .28:.1f}" fill="{W}"/>'
b = veined(400, 330, 330, 190, -8)
for x, y, r in [(250, 280, 26), (330, 360, 18), (430, 270, 30), (520, 350, 22), (610, 300, 16), (470, 400, 12), (190, 350, 14), (360, 290, 9), (560, 260, 10)]: b += drop(x, y, r)
b += T(400, 570, 'Round drops of rain, held on the leaf', 's')
put('sci.the-very-small.molecules.L4', 'spot.0', title('Rain drops on a big leaf') + b)

# ---- lotus leaf with beads
b = ''
b += E(400, 360, 330, 190, '#6fb860') + D('M400,360 L720,300 L720,330Z', '#f2f2e6', 0) if False else ''
b += E(400, 340, 330, 200, '#4aa04a') + P([(400, 340), (733, 295), (729, 380)], '#fff6e0', 0) if False else E(400, 340, 330, 200, '#4aa04a')
for k in range(14):
    a = k * math.pi * 2 / 14; b += L([(400, 340), (400 + 320 * math.cos(a), 340 + 192 * math.sin(a))], '#2f7a35', 3)
b += C(400, 340, 18, '#7ac56e', 3)
random.seed(6)
for x, y, r in [(280, 250, 19), (420, 230, 12), (520, 300, 25), (330, 380, 15), (470, 420, 10), (610, 360, 13), (210, 340, 10), (410, 340, 8), (570, 220, 9), (350, 300, 7)]: b += drop(x, y, r)
b += T(400, 570, 'Water gathers into round beads on a lotus leaf', 's')
put('sci.making-things.biomimicry.L3', 'spot.2', title('Beads of water on a lotus leaf') + b)

# ---- wave and bump
b = R(60, 90, 680, 190, W, 8, 3) + R(60, 330, 680, 190, W, 8, 3)
b += D('M90,250 L330,250 C350,250 355,170 400,165 C445,170 450,250 470,250 L710,250', 'none', 6, RED) if False else ''
b += L([(90, 250), (710, 250)], '#b9b4a6', 3, '8 7')
b += D('M90,250 L300,250 C330,250 340,160 400,160 C460,160 470,250 500,250 L710,250', 'none', 6, RED)
b += E(400, 240, 36, 10, '#f6c744', 0, 3) if False else ''
b += T(400, 130, 'A bump: one lump moves along') if False else ''
b += T(140, 130, 'Bump', 't', 'start') + T(140, 370, 'Wave', 't', 'start')
pts = [(90 + i * 8, 440 - 55 * math.sin(i * 8 / 620 * 6.283 * 4)) for i in range(0, 78)]
b += L(pts, BLUE, 6) + L([(90, 440), (710, 440)], '#b9b4a6', 3, '8 7')
put('sci.the-very-small.waves-of-matter.L5', 'setup.a2.3', b)

# ---- tub full to the highest step
b = ground(500, '#e9dfc4') + R(190, 150, 420, 350, '#cfd6dc', 24, 5) + R(210, 170, 380, 330, BLUE, 12, 0, 'fill-opacity="0"')
b = b.replace(R(210, 170, 380, 330, BLUE, 12, 0, 'fill-opacity="0"'), '')
b += R(206, 200, 388, 292, '#8fd0f2', 8, 3) + D('M206,214 C260,196 330,232 400,214 C470,196 540,232 594,214', 'none', 4, W)
for i, y in enumerate((200, 280, 360, 440)): b += L([(150, y), (190, y)], INK, 5) + L([(190, y), (230, y)], INK, 3)
b += T(120, 210, '4', 't') + T(120, 290, '3', 't') + T(120, 370, '2', 't') + T(120, 450, '1', 't')
b += T(400, 560, 'Filled right up to the highest step', 's')
put('sci.water.saving-water.L5', 'setup.a3.1', b)

# ---- tilted card roof on books over a tray
b = ground(470, '#e9dfc4') + R(110, 440, 580, 36, '#c9d3dc', 8)
def books(x, n):
    s = ''
    for i in range(n): s += R(x, 400 - i * 40 + 0, 120, 40, ['#e8593b', '#4aa3df', '#5fae4a', '#f6c744'][i % 4], 4, 4) + L([(x + 12, 420 - i * 40), (x + 108, 420 - i * 40)], W, 3)
    return s
b += books(110, 2) + books(570, 1)
b += P([(120, 340), (690, 405), (690, 420), (120, 355)], '#f6efd6', 4) if False else P([(130, 306), (690, 368), (690, 384), (130, 322)], '#f6efd6', 4)
b += L([(210, 316), (210, 332)], INK, 2) if False else ''
for x, y in [(600, 360), (640, 380)]: pass
b += C(150, 205, 0, 'none', 0)
for x in (260, 360, 460): b += D(f'M{x},{120} C{x - 14},{150} {x - 14},{166} {x},{166} C{x + 14},{166} {x + 14},{150} {x},{120}Z', '#8fd0f2', 3)
b += arrow(260, 175, 260, 235, BLUE, 3) if False else ''
b += T(400, 540, 'A tilted card roof on two piles of books, over a tray') if False else T(400, 525, 'A tilted card roof on piles of books, over a tray', 's')
put('sci.water.saving-water.L5', 'setup.ch1.0', b)

# ---- rooftops with black water tanks
b = sky(330, '#bfe3f5') + R(0, 330, 800, 270, '#cfc7b4', 0, 0)
def tank(x, y, s=1):
    return (R(x - 30 * s, y - 62 * s, 60 * s, 62 * s, '#2d2f3a', 10 * s, 4) + L([(x - 30 * s, y - 40 * s), (x + 30 * s, y - 40 * s)], '#555a6b', 3) + L([(x - 30 * s, y - 20 * s), (x + 30 * s, y - 20 * s)], '#555a6b', 3)
            + R(x - 20 * s, y - 72 * s, 40 * s, 14 * s, '#2d2f3a', 5, 4) + R(x - 36 * s, y, 72 * s, 8 * s, '#8c93a6', 3, 3))
blds = [(20, 250, 150, '#e8a07a'), (180, 200, 170, '#f0c27b'), (360, 270, 140, '#d98c7a'), (510, 220, 150, '#e9b58f'), (670, 260, 130, '#c9a0c9')]
for x, y, w, col in blds:
    b += R(x, y, w, 600 - y, col, 0, 4)
    for wx in range(x + 20, x + w - 30, 50):
        for wy in range(y + 50, 560, 70): b += R(wx, wy, 26, 36, '#8fd0f2', 3, 3)
    b += R(x - 4, y - 12, w + 8, 14, '#9a9484', 0, 4)
b += tank(100, 238) + tank(265, 188, 1.15) + tank(430, 258, .95) + tank(590, 208, 1.1) + tank(735, 248, .9) 
b += T(400, 590, 'Black plastic tanks on the roofs', 's') if False else ''
put('sci.water.water-sources-and-uses.L3', 'spot.0', title('Rooftops with water tanks') + b)

# ---- steel tumbler and rusty nail
b = ground(430, '#e9dfc4') + P([(250, 190), (400, 190), (385, 430), (265, 430)], STEEL) + E(325, 190, 75, 16, '#eef2f5') + E(325, 190, 75, 16, 'none', 4)
b += L([(285, 225), (293, 395)], W, 8) + L([(250, 310), (400, 310)], '#aeb9c3', 3) if False else L([(285, 225), (293, 395)], W, 8)
b += R(262, 424, 126, 8, '#aeb9c3', 4, 3)
b += R(500, 300, 20, 110, '#b0562a', 6) if False else ''
b += R(460, 404, 190, 14, '#a0522d', 4, 4) + E(460, 411, 20, 14, '#8a4520', 0, 4) + P([(650, 404), (690, 411), (650, 418)], '#a0522d', 4)
for x in (500, 540, 580, 620): b += C(x, 408, 4, '#c9743a', 0) + C(x + 14, 415, 3.5, '#6b3418', 0)
b += T(325, 490, 'Steel tumbler') + T(560, 490, 'Iron nail, rusty') if False else T(325, 480, 'Steel tumbler') + T(570, 480, 'Rusty iron nail')
put('sci.chemistry.kinds-of-reactions.L5', 'spot.3', title('Steel stays shiny, iron rusts') + b)

# ---- eight folded slips in a steel bowl
b = ground(480, '#e9dfc4') + D('M130,260 L670,260 C670,420 560,470 400,470 C240,470 130,420 130,260Z', STEEL)
random.seed(15)
for i, (x, y, r) in enumerate([(270, 260, -15), (350, 245, 20), (430, 255, -8), (510, 245, 12), (310, 300, 8), (400, 305, -20), (490, 300, 18), (400, 275, 0)]):
    b += R(x - 28, y - 18, 56, 36, '#f6efd6' if i % 2 else '#f9e29a', 3, 3.5, f'transform="rotate({r} {x} {y})"') + L([(x - 14, y), (x + 14, y)], '#9a8a60', 2.5)
b += D('M130,260 C140,310 190,330 270,330 L270,300', 'none', 0) if False else ''
b += D('M130,300 L670,300 C660,420 560,470 400,470 C240,470 140,420 130,300Z', STEEL, 0) if False else ''
b += D('M142,330 C150,420 250,470 400,470 C550,470 650,420 658,330 L658,330 C560,330 500,270 400,262 C300,270 240,330 142,330Z', STEEL, 4) if False else ''
b += T(400, 530, 'Eight folded paper slips in a steel bowl', 's')
put('sci.evolution.closest-cousins.L5', 'setup.a6.0', b)

# ---- tea stall with a wavy metal roof (no people)
b = sky(300) + ground(480, '#d9c9a0') + R(150, 250, 500, 230, '#e8c58a', 0)
b += R(130, 200, 20, 280, '#8a6a3a', 0) + R(650, 200, 20, 280, '#8a6a3a', 0)
wave = 'M110,170 ' + ' '.join(f'Q{110 + 25 + i * 50},{150 if i % 2 == 0 else 190} {110 + 50 + i * 50},170' for i in range(12))
b += D(wave + ' L710,235 L110,235Z', '#9aa4ad', 4)
for i in range(1, 12): b += L([(110 + i * 50, 172), (110 + i * 50, 235)], '#6b7480', 2.5)
b += R(190, 360, 420, 120, '#b9793f', 4) + R(180, 345, 440, 22, '#d89a5a', 4)
b += R(220, 270, 100, 75, '#f6efd6', 3) + R(340, 270, 100, 75, '#f6efd6', 3)
b += D('M470,345 L470,305 C470,290 520,290 520,305 L520,345Z', '#c9d3dc') + R(520, 318, 24, 8, '#c9d3dc', 3) + R(486, 280, 20, 10, '#9aa4ad', 3)
b += R(560, 300, 14, 45, '#c9d3dc', 4) + R(600, 305, 14, 40, '#c9d3dc', 4)
b += T(400, 540, 'A tea stall under a wavy metal roof', 's')
put('sci.materials.magnetic-materials.L3', 'spot.2', title('A roof of wavy metal sheet') + b)

# ---- a tall dark iron pillar in a courtyard
b = sky(380, '#bfe3f5') + R(0, 380, 800, 220, '#d9c9a0', 0, 0) + L([(0, 380), (800, 380)], INK, 4)
b += P([(250, 540), (550, 540), (520, 490), (280, 490)], '#a9a08a', 4) + R(310, 450, 180, 42, '#b9b09a', 4)
b += P([(366, 450), (434, 450), (428, 190), (372, 190)], '#3a3d4a', 4) + L([(384, 440), (386, 200)], '#5a5e70', 6)
b += R(352, 170, 96, 24, '#2c2e3a', 5) + R(340, 148, 120, 26, '#3a3d4a', 5) + R(366, 120, 68, 30, '#2c2e3a', 5) + C(400, 112, 14, '#3a3d4a', 4)
b += T(400, 580, 'A tall iron pillar standing in a courtyard', 's')
put('sci.materials.magnetic-materials.L3', 'spot.3', title('The dark iron pillar') + b)

# ---- tiffin boxes on a bicycle
b = ground(470, '#e9dfc4')
def wheel(x, y): return C(x, y, 92, 'none', 7) + C(x, y, 8, STEEL, 3) + ''.join(f'<line x1="{x}" y1="{y}" x2="{x + 90 * math.cos(k * .5236):.0f}" y2="{y + 90 * math.sin(k * .5236):.0f}" stroke="{INK}" stroke-width="1.8"/>' for k in range(12))
b += wheel(200, 380) + wheel(600, 380)
b += L([(200, 380), (330, 290), (500, 290), (600, 380)], '#c0392b', 9) + L([(330, 290), (400, 380), (200, 380)], '#c0392b', 9) + L([(500, 290), (400, 380)], '#c0392b', 9)
b += L([(330, 290), (320, 255)], INK, 6) + L([(290, 255), (350, 255)], INK, 8) + L([(500, 290), (500, 262)], INK, 6) + R(470, 244, 60, 14, '#3a3d4a', 6, 4)
b += L([(600, 380), (580, 300)], INK, 5) + R(520, 284, 130, 12, '#8c93a6', 3, 3)
b += C(400, 380, 14, '#8c93a6', 4) + L([(380, 395), (420, 365)], INK, 7)
for i in range(3):
    b += R(528 + i * 38, 176, 34, 108, STEEL, 8, 4) + L([(536 + i * 38, 190), (536 + i * 38, 270)], W, 5)
    b += R(536 + i * 38, 168, 18, 10, '#aeb9c3', 3, 3)
b += T(400, 540, 'Steel tiffin boxes in a row on a bicycle carrier', 's')
put('sci.materials.using-materials.L3', 'spot.7', title('Tiffin boxes on a bicycle') + b)

# ---- stacked jute sacks
b = ground(500, '#d9c9a0')
def sack(x, y, w=150, h=90, col='#c9954a'):
    s_ = R(x, y, w, h, col, 22, 4) + R(x + 10, y - 12, w - 20, 22, '#b9833a', 8, 3)
    s_ += L([(x + w / 2 - 14, y - 4), (x + w / 2 + 14, y - 4)], '#7a5226', 3)
    for k in range(1, 5): s_ += L([(x + 18, y + 12 + k * 14), (x + w - 18, y + 12 + k * 14)], '#a77a35', 2)
    return s_
for r in range(4):
    n = 4 - r
    x0 = 400 - n * 85
    for i in range(n): b += sack(x0 + i * 170 + 10, 410 - r * 90, 150, 86, '#c9954a' if (i + r) % 2 else '#d6a45a')
b += T(400, 560, 'Golden-brown jute sacks of grain, stacked up', 's')
put('sci.materials.what-is-it-made-of.L3', 'spot.6', title('Jute sacks of grain') + b)

# ---- mosquito net tied up above a bed
b = R(0, 0, 800, 600, '#eadfc4', 0, 0) + ground(500, '#cdb88c')
b += R(130, 400, 540, 40, '#b9793f', 5) + R(130, 440, 30, 70, '#8a5a2a', 3) + R(640, 440, 30, 70, '#8a5a2a', 3) + R(150, 362, 500, 44, '#f6efd6', 14, 4)
b += R(170, 345, 120, 36, W, 12, 4)
b += L([(400, 40), (400, 120)], INK, 4) + C(400, 40, 7, '#8c93a6', 3)
b += P([(400, 120), (120, 440), (680, 440)], '#e6f3fb', 0, 'fill-opacity=".55"') + L([(400, 120), (120, 440)], INK, 3, '10 7') + L([(400, 120), (680, 440)], INK, 3, '10 7')
b += D('M400,120 C372,160 360,175 352,180 C320,230 430,230 448,180 C440,175 428,160 400,120Z', '#f4fafd', 4)
b += L([(352, 180), (448, 180)], '#c9a36a', 8)
b += T(400, 560, 'The net is gathered and tied up above the bed', 's')
put('sci.microorganisms.parasites.L3', 'spot.1', title('A mosquito net, tied up') + b)

# ---- rusty balcony grill
b = R(0, 0, 800, 600, '#e3d3a0', 0, 0) + R(60, 90, 680, 12, '#3a3d4a', 0, 4) + R(60, 508, 680, 14, '#3a3d4a', 0, 4) + R(60, 300, 680, 10, '#3a3d4a', 0, 4)
for i in range(11): b += R(80 + i * 62, 102, 14, 406, '#3a3d4a', 0, 3)
random.seed(21)
for _ in range(34):
    x, y = random.choice([80 + i * 62 + 7 for i in range(11)]), random.uniform(110, 500)
    b += E(x, y, random.uniform(10, 17), random.uniform(10, 38), '#b0562a', 0, 0, 'fill-opacity=".85"') + E(x + 2, y + 3, 6, 12, '#d98a3a', 0, 0)
for _ in range(10): b += E(random.uniform(80, 720), random.choice([96, 304, 514]), random.uniform(16, 34), 8, '#b0562a', 0, 0)
b += T(400, 570, 'Brown rust patches on the iron bars', 's')
put('sci.chemistry.bonds.L3', 'spot.1', title('A balcony grill with rust') + b)

# ---- lemon with a mould patch
b = ground(450, '#e9dfc4') + E(400, 300, 190, 140, '#f6d340', -8) + P([(204, 292), (180, 285), (200, 310)], '#f6d340', 4) + P([(596, 308), (620, 315), (600, 290)], '#f6d340', 4)
b += E(400, 300, 190, 140, 'none', -8)
random.seed(8)
for _ in range(60): b += C(random.uniform(240, 560), random.uniform(220, 380), 2, '#d9b320', 0)
b += E(440, 280, 70, 50, '#9fd4bb', 0, 0, 'fill-opacity=".9"')
for _ in range(60):
    a = random.uniform(0, 6.283); r = random.uniform(0, 1) ** .5
    b += C(440 + 78 * r * math.cos(a), 280 + 58 * r * math.sin(a), random.uniform(5, 11), random.choice(['#8fc9b0', '#6fb7c9', '#b6e0cc', '#7fc29a']), 0, 'fill-opacity=".85"')
b += T(400, 520, 'A lemon with a green-blue powdery patch', 's')
put('sci.ecology.cycles-and-decomposers.L3', 'spot.2', title('Mould on a lemon') + b)

# ---- peels heap beside a vegetable cart
b = ground(440, '#d9c9a0')
b += R(150, 250, 330, 28, '#b9793f', 4) + R(160, 278, 310, 36, '#a0693a', 3) + L([(180, 314), (150, 440)], INK, 6) + L([(450, 314), (480, 440)], INK, 6)
b += C(210, 400, 44, 'none', 8) + C(210, 400, 8, STEEL, 3) + C(430, 400, 44, 'none', 8) + C(430, 400, 8, STEEL, 3)
b += L([(480, 270), (590, 270)], '#8a6a3a', 8) + L([(480, 300), (500, 270)], '#8a6a3a', 6)
for i, (x, col) in enumerate([(200, RED), (260, '#e8593b'), (320, '#5fae4a'), (380, '#f28c28'), (430, '#8a4fb3')]):
    b += C(x, 226 + (i % 2) * 4, 24, col, 4)
random.seed(13)
for _ in range(40):
    x, y = random.uniform(580, 740), random.uniform(380, 436); rot = random.uniform(0, 180)
    b += E(x, y - random.uniform(0, 60) * (1 - abs(x - 660) / 90), random.uniform(14, 24), 6, random.choice(['#e8a07a', '#9bbb4a', '#f0c27b', '#c9743a', '#7aaa5a']), rot, 2.5)
b += T(660, 480, 'Heap of peels', 's') + T(320, 480, 'Vegetable cart', 's')
put('sci.food.caring-for-food.L1', 'spot.3', title('Peels beside the cart') + b)

# ---- woven cot with a dip
b = ground(470, '#d9c9a0')
b += R(100, 300, 600, 22, '#8a5a2a', 6) + R(130, 322, 24, 148, '#8a5a2a', 5) + R(646, 322, 24, 148, '#8a5a2a', 5)
b += D('M130,304 C250,300 300,382 400,388 C500,382 550,300 670,304', 'none', 10, '#e8c58a') + D('M130,304 C250,300 300,382 400,388 C500,382 550,300 670,304', 'none', 4, '#c9954a')
b += arrow(400, 150, 400, 365, RED, 4) + T(400, 125, 'The dip where someone sat') + T(400, 540, 'Side view of a woven cot', 's')
put('sci.forces.stretching-springs.L3', 'spot.2', title('A cot that sags') + b)

# ---- stone lotus carved in a ceiling
b = R(0, 0, 800, 600, '#b9ae98', 0, 0)
for x in range(0, 800, 160): b += L([(x, 0), (x, 600)], '#8f866f', 3)
for y in range(0, 600, 120): b += L([(0, y), (800, y)], '#8f866f', 3)
b += '<g transform="translate(400 335) scale(.88) translate(-400 -300)">' + C(400, 300, 250, '#cfc5ad', 5)
def petals(n, r0, r1, wd, col, off=0):
    s_ = ''
    for k in range(n):
        a = off + k * 2 * math.pi / n; ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
        tip = (400 + r1 * ux, 300 + r1 * uy); base = (400 + r0 * ux, 300 + r0 * uy)
        s_ += D(f'M{base[0]:.1f},{base[1]:.1f} Q{base[0] + (r1 - r0) * .6 * ux + wd * px:.1f},{base[1] + (r1 - r0) * .6 * uy + wd * py:.1f} {tip[0]:.1f},{tip[1]:.1f} Q{base[0] + (r1 - r0) * .6 * ux - wd * px:.1f},{base[1] + (r1 - r0) * .6 * uy - wd * py:.1f} {base[0]:.1f},{base[1]:.1f}Z', col, 4)
    return s_
b += petals(16, 150, 235, 52, '#bfb399') + petals(12, 95, 190, 48, '#d6ccb4', .26) + petals(8, 40, 125, 38, '#cfc5ad', 0) + C(400, 300, 38, '#bfb399', 4) + C(400, 300, 14, '#a99d83', 3)
for k in range(8): b += C(400 + 56 * math.cos(k * .785), 300 + 56 * math.sin(k * .785), 5, '#a99d83', 2.5)
b += '</g>'
put('sci.india.national-identity.L3', 'spot.3', b + title('A stone lotus on a ceiling'))

# ---- soap bubble
b = R(0, 0, 800, 600, '#dfeaf3', 0, 0) + C(400, 300, 200, '#ffffff', 0, 'fill-opacity=".25"')
bub = [(0, -.5, 120, '#ff9ec8'), (.45, .1, 110, '#8fe0b0'), (-.5, .3, 90, '#ff9ec8'), (.1, .6, 80, '#a9d8f0'), (.35, -.55, 70, '#c9a8f0')]
b += '<defs><clipPath id="bb"><circle cx="400" cy="300" r="198"/></clipPath></defs><g clip-path="url(#bb)">'
for (ux, uy, r, col) in bub: b += C(400 + ux * 160, 300 + uy * 160, r, col, 0, 'fill-opacity=".45"')
b += D('M215,350 C260,260 330,300 390,330 C450,355 500,280 580,270', 'none', 22, '#ff8fc0', 'opacity=".35"') + D('M230,400 C300,340 360,420 430,400 C490,385 530,340 590,360', 'none', 20, '#7fd9a8', 'opacity=".4"') + '</g>'
b += C(400, 300, 200, 'none', 4) + D('M270,170 C300,140 340,125 380,122', 'none', 10, W, 'opacity=".9"') + C(500, 440, 12, W, 0, 'fill-opacity=".7"')
b += T(400, 570, 'A soap bubble with swirls of pink and green', 's')
put('sci.light.colour.L3', 'spot.3', title('The colours in a soap bubble') + b)

# ---- glow stars on a ceiling
b = R(0, 0, 800, 600, '#171c3e', 0, 0)
def star(x, y, r, col):
    ps = [(x + (r if k % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + k * math.pi / 5), y + (r if k % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)]
    return P(ps, col, 0, 'opacity=".9"')
for x, y, r in [(150, 150, 34), (320, 110, 22), (520, 160, 40), (680, 120, 26), (230, 300, 26), (430, 290, 34), (610, 330, 24), (130, 450, 30), (350, 450, 22), (540, 470, 36), (700, 470, 22), (60, 310, 16), (760, 260, 16)]:
    b += C(x, y, r * 1.8, '#b8f0a0', 0, 'fill-opacity=".10"') + C(x, y, r * 1.35, '#b8f0a0', 0, 'fill-opacity=".14"') + star(x, y, r, '#c6f5a8')
b += '<text x="400" y="578" text-anchor="middle" style="font:600 21px sans-serif;fill:#c6f5a8">Glow stars on a ceiling, in a dark room</text>'
put('sci.light.living-light.L5', 'spot.3', b)

# ---- four strips lined up
b = ''
for i, (ln, col) in enumerate(zip((150, 270, 400, 560), ['#e8593b', '#f6c744', '#5fae4a', '#4aa3df'])):
    b += R(110, 120 + i * 90, ln, 50, col, 6, 4)
b += L([(110, 100), (110, 490)], INK, 3, '8 7') + T(284, 152, 'shortest', 's', 'start') + T(684, 422, 'longest', 's', 'start')
put('sci.genetics.reading-genomes.L4', 'setup.a1.1', b)

# ---- kitchen scale with a paper plane
b = ground(470, '#e9dfc4') + R(150, 330, 500, 140, '#d9dee3', 26, 5) + R(200, 360, 190, 70, '#2b3a3a', 10, 4)
b += '<text x="295" y="415" text-anchor="middle" style="font:700 44px monospace;fill:#9fe6b0">g</text>' + C(500, 400, 20, '#e8593b', 3) + C(570, 400, 14, STEEL, 3)
b += R(210, 290, 380, 40, '#aeb9c3', 10, 4)
b += P([(300, 288), (500, 240), (460, 288)], '#ffffff', 4) + P([(300, 288), (460, 288), (410, 262)], '#e6edf3', 3) + P([(460, 288), (500, 240), (520, 288)], '#cfd9e2', 4)
b += T(400, 530, 'A paper plane resting on a kitchen scale', 's')
put('sci.forces.flight.L5', 'setup.a3.1', b)

# ---- three card tilts
b = ground(470, '#e9dfc4')
for i, (ang, lab) in enumerate(((0, 'Flat'), (15, 'A little tilt'), (35, 'A big tilt'))):
    cx = 150 + i * 250
    b += f'<g transform="rotate({-ang} {cx - 90} 430)">' + R(cx - 90, 416, 180, 14, '#fff6e0', 3, 4) + '</g>'
    b += R(cx - 100, 405, 18, 36, '#8a6a3a', 3, 3) + R(cx - 100, 440, 200, 14, '#c9d3dc', 4, 3)
    b += arrow(cx - 120, 330, cx + 90, 330, BLUE, 3)
    b += T(cx, 505, lab)
b += T(400, 570, 'Blue arrows show the moving air', 's')
put('sci.forces.flight.L5', 'setup.a1.2', title('Three card tilts') + b)

# ---- a sheet of paper falling in a swinging path
b = ground(520, '#e9dfc4')
b += D('M300,90 C130,150 130,200 300,240 C480,280 520,300 430,340 C330,380 260,390 330,420', 'none', 4, BLUE, 'stroke-dasharray="12 10"')
def sheet(x, y, rot, op=1): return f'<g opacity="{op}" transform="rotate({rot} {x} {y})">' + P([(x - 46, y - 8), (x + 46, y - 8), (x + 38, y + 10), (x - 54, y + 10)], W, 4) + '</g>'
b += sheet(300, 90, 8, .4) + sheet(300, 240, -10, .55) + sheet(430, 340, 12) + sheet(330, 440, -4)
b += T(580, 150, 'Swings side to side', 's') + T(560, 480, 'A sheet of paper falling', 's')
put('sci.forces.flight.L5', 'spot.3', title('A falling sheet of paper') + b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

"""Code-drawn set-up pictures and 'Spot it around you' pictures (batch h537): single objects, tables, charts and simple plans.
Charts and tables marked 'example' show made-up numbers only to show the shape; blank tables are left blank.
python3 app/build/drawings_py/map_h537.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

GREEN, DK, RED, ORG, YEL, BLUE, WATER = '#5fae4a', '#3f8a3a', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#bfe3f5'
TAN, BROWN, GREY, CREAM, W, STEEL = '#e3d3a0', '#a0693a', '#b9b4a6', '#fff6e0', '#ffffff', '#c9d2dc'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def R(x, y, w, h, f, rx=0, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def C(x, y, r, f, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}"/>'
def E(x, y, rx, ry, f, rot=0, sw=4): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def Pg(ps, f, sw=4): return '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps) + f'" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def Pa(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def Ln(x1, y1, x2, y2, w=4, col=INK, dash=None, arrow=False):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + (' marker-end="url(#a)"' if arrow else '') + '/>')
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 44, s, 't')
def table(x, y, cw, rh, heads, rows, first=None, tick=None):
    """a blank table: heads across the top, `rows` empty rows, optional first-column labels"""
    s = ''; tw = sum(cw)
    s += R(x, y, tw, rh, '#f6e3b0', 0)
    cx = x
    for w, h in zip(cw, heads):
        s += T(cx + w / 2, y + rh / 2 + 7, h, 's'); cx += w
    for r in range(rows):
        s += R(x, y + rh * (r + 1), tw, rh, W, 0)
    cx = x
    for w in cw[:-1]:
        cx += w; s += Ln(cx, y, cx, y + rh * (rows + 1), 3)
    if first:
        for r, t in enumerate(first): s += T(x + cw[0] / 2, y + rh * (r + 1) + rh / 2 + 7, t, 's')
    return s
def bowl(x, y, w, h, f=STEEL):
    return Pa(f'M{x - w / 2},{y} L{x + w / 2},{y} C{x + w / 2},{y + h} {x + w / 4},{y + h} {x},{y + h} C{x - w / 4},{y + h} {x - w / 2},{y + h} {x - w / 2},{y}Z', f)
def jar(x, y, w, h, fill, lid=ORG):
    return R(x - w / 2 + 6, y - h - 18, w - 12, 22, lid, 5) + R(x - w / 2, y - h, w, h, fill, 22)
def tick(x, y, s=1): return f'<path d="M{x - 12 * s},{y} L{x - 3 * s},{y + 10 * s} L{x + 14 * s},{y - 12 * s}" fill="none" stroke="{DK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'

# ================= tables, charts, plans =================
# pollination: the eight-row table
put('sci.seeds-and-life-cycles.pollination.L4', 'setup.a1.2',
    table(60, 80, [70, 280, 230, 120], 52, ['Clue', 'My guess', 'My reason', 'Not sure'], 8, [str(i) for i in range(1, 9)])
    + title('Eight clues, eight guesses'))

# adding waves: slide one phone back 17 cm
def phone(x, y, f='#8c93a6'):
    return R(x - 22, y - 38, 44, 76, f, 8) + R(x - 16, y - 30, 32, 52, '#dff1fb', 3, 3) + C(x, y + 30, 3.5, INK, 2)
body = R(60, 90, 680, 400, '#e8c99a', 12) + T(400, 125, 'Table, seen from above', 's')
body += phone(280, 340) + phone(520, 200) + phone(520, 340, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="7 6" opacity=".7"')
body += Ln(520, 296, 520, 246, 3, INK, None, True) + T(545, 280, 'slide back 17 cm', 's', 'start')
body += Ln(310, 340, 490, 340, 3, INK, '6 6') + T(400, 326, '40 cm', 's')
body += C(400, 470, 22, '#f2b88c') + T(400, 530, 'listener, about one metre away', 's')
put('sci.sound.adding-waves.L5', 'setup.ch1.2', body + title('Move a phone, move the quiet spot'))

# doppler: blue to red strip
body = '<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#2f6fd6"/><stop offset=".33" stop-color="#3fae5a"/><stop offset=".66" stop-color="#f6c744"/><stop offset="1" stop-color="#e8393b"/></linearGradient></defs>'
body += R(80, 240, 640, 64, 'url(#g)', 0)
for i, v in enumerate((0, 5, 10, 15, 20)):
    x = 80 + 640 * v / 20; body += Ln(x, 304, x, 326, 4) + T(x, 354, str(v), 's')
body += T(400, 388, 'centimetres from the left end', 's') + T(110, 215, 'blue', 's') + T(690, 215, 'red', 's') + Ln(80, 200, 80, 232, 3) + T(400, 215, '20 cm long, 2 cm tall', 's')
put('sci.sound.doppler-and-shock.L5', 'setup.a2.0', body + title('Draw the strip: blue to red'))

# noise: week chart with 40-hour line (example)
body = Ln(110, 90, 110, 500, 5) + Ln(110, 500, 740, 500, 5)
sc = 380 / 40; run = 0
for i, (d, h) in enumerate(zip('MTWTFSS', (4, 6, 5, 5, 7, 8, 6))):
    run += h; x = 140 + i * 86
    body += R(x, 500 - run * sc, 62, run * sc, '#9fd4f0', 4) + T(x + 31, 530, d, 's')
body += Ln(110, 500 - 40 * sc, 740, 500 - 40 * sc, 5, RED, '12 8') + T(430, 500 - 40 * sc - 12, 'allowance: 40 hours in a week', 's')
body += T(70, 300, 'hours', 's').replace('<text', '<text transform="rotate(-90 70 300)"') + T(425, 568, 'Example: the total so far, day by day (made-up numbers)', 's')
put('sci.sound.noise-and-ears.L5', 'setup.p1.2', body + title('Add up the week, compare with 40'))

# dimensions: ball half under water, ring at the surface
body = R(90, 270, 300, 230, WATER, 0, 0) + Pa('M90,270 L90,500 L390,500 L390,270', 'none', 6)
body += C(240, 270, 80, ORG) + '<path d="M160,270 A80,80 0 0 0 320,270Z" fill="#9fd4f0" fill-opacity=".55" stroke="none"/>'
body += Pa('M160,270 A80,80 0 0 0 320,270', 'none', 4) + Pa('M160,270 A80,80 0 0 1 320,270', 'none', 4)
body += Ln(90, 270, 160, 270, 5, BLUE) + Ln(320, 270, 390, 270, 5, BLUE) + Ln(160, 270, 320, 270, 4, INK, '6 5')
body += T(240, 140, 'The ring where the ball meets the water', 's') + T(240, 168, 'is as wide as the ball', 's') + T(240, 540, 'Side view: ball half under the water', 's')
body += C(590, 320, 95, WATER) + C(590, 320, 62, ORG) + Ln(528, 320, 652, 320, 4, INK, '6 5') + T(590, 470, 'Top view: the widest ring', 's')
put('sci.space-time.dimensions.L4', 'setup.a3.1', body + title('Half in: the widest ring'))

# particles: tray of rice
import random
rn = random.Random(3)
body = R(100, 90, 600, 440, '#d8dde3', 24) + R(125, 115, 550, 390, '#eef1f4', 14, 3)
rows = 0
for r in range(15):
    y = 140 + r * 25.5
    for c in range(20):
        x = 150 + c * 27.5 + (13.7 if r % 2 else 0)
        if x > 655: continue
        body += E(x, y, 11.5, 6.8, '#f6efdc', rn.choice((0, 0, 0, 8, -8)), 2.6)
body += T(400, 570, 'One layer of rice, grains touching', 's')
put('sci.states.particles.L5', 'setup.a1.0', body + title('The rice tray'))

# balls and ripples: blank table
put('sci.the-very-small.balls-and-ripples.L3', 'setup.ch1.3',
    table(60, 120, [300, 120, 120, 120], 62, ['Harbour design', 'Try 1', 'Try 2', 'Try 3'], 3) + T(210, 120 + 62 + 38, 'no harbour', 's') + T(210, 120 + 124 + 38, 'wall with a gap', 's') + T(210, 120 + 186 + 38, 'something surprising', 's')
    + T(400, 420, 'Write how many bobs the boat made each time', 's') + title('Compare the counts'))

# inside the atom: calculator and sum
body = R(110, 110, 250, 380, '#8c93a6', 24) + R(135, 140, 200, 70, '#dff1c8', 8) + f'<text class="t" x="320" y="193" text-anchor="end" style="font-size:40px">0.0833</text>'
keys = ['7', '8', '9', '÷', '4', '5', '6', '×', '1', '2', '3', '−', '0', '.', '=', '+']
for i, k in enumerate(keys):
    x, y = 150 + (i % 4) * 52, 250 + (i // 4) * 58
    body += R(x - 20, y - 20, 42, 44, ORG if k in '÷×−+=' else '#eceff3', 8, 3) + T(x + 1, y + 9, k, 's')
body += R(430, 150, 270, 270, W, 4) + Ln(430, 190, 700, 190, 2, GREY) + Ln(430, 230, 700, 230, 2, GREY) + Ln(430, 270, 700, 270, 2, GREY)
body += T(565, 180, 'Room: 5 m', 's') + T(565, 222, '= 5,000 mm', 's') + T(565, 264, '5,000 ÷ 60,000', 's') + T(565, 330, '≈ 0.08 mm', 't') + T(565, 460, 'the width of the model nucleus', 's')
put('sci.the-very-small.inside-the-atom.L4', 'setup.a1.1', body + title('Do the sum'))

# particle zoo: six quark boxes
body = ''; qs = [('up', '+2/3', '#e8593b'), ('down', '−1/3', '#4aa3df'), ('charm', '+2/3', '#e8593b'), ('strange', '−1/3', '#4aa3df'), ('top', '+2/3', '#e8593b'), ('bottom', '−1/3', '#4aa3df')]
for i, (n, ch, col) in enumerate(qs):
    y = 70 + i * 78
    body += R(220, y, 360, 66, '#fde7c4', 8) + T(330, y + 43, n, 't') + R(440, y + 8, 120, 50, W, 8, 3) + T(500, y + 43, ch, 't')
for i in range(6): body += T(130, 70 + i * 78 + 41, 'family %d' % (i // 2 + 1), 's')
put('sci.the-very-small.particle-zoo.L5', 'setup.p1.1', body + T(400, 580, 'charge written inside each box', 's') + title('The six quarks'))

# saving water: bottle, bucket, table
body = R(70, 200, 150, 230, '#9fb7c9', 14) + Pa('M70,200 L220,200', 'none', 6) + Ln(70, 300, 220, 300, 3, GREY) + T(145, 470, 'reuse bucket', 's') + R(95, 175, 100, 20, STEEL, 6)
body += R(270, 280, 70, 190, '#dff1fb', 14) + R(285, 245, 40, 40, '#dff1fb', 6) + R(282, 225, 46, 24, BLUE, 6)
for i in range(1, 6): body += Ln(270, 470 - i * 34, 292, 470 - i * 34, 3)
body += T(305, 505, '1 litre bottle', 's')
body += table(400, 110, [90, 120, 140], 48, ['Day', 'Litres', 'Where'], 7, [str(i) for i in range(1, 8)])
put('sci.water.saving-water.L5', 'setup.p1.2', body + title('Measure, then write the litres'))

# other minds: tally (example)
body = table(100, 100, [90, 360, 150], 62, ['No.', 'Message', 'Understood'], 5, [str(i) for i in range(1, 6)])
for r in (0, 1, 3): body += tick(100 + 450 + 75, 100 + 62 * (r + 1) + 35)
body += T(400, 530, 'Example: a tick for each message the helper understood', 's')
put('sci.what-is-real.other-minds.L4', 'setup.ch1.2', body + title('Five messages, five rows'))

# air: 100 squares
body = ''
for i in range(100):
    c = BLUE if i < 78 else RED if i < 99 else GREEN
    body += R(90 + (i % 10) * 40, 90 + (i // 10) * 40, 40, 40, c, 0, 2.5)
body += R(90, 90, 400, 400, 'none', 0, 5)
for y, c, t in ((170, BLUE, '78: nitrogen'), (250, RED, '21: oxygen'), (330, GREEN, '1: other gases')): body += R(540, y - 22, 40, 40, c, 0) + T(600, y + 8, t, 's', 'start')
put('sci.air.air-around-us.L5', 'setup.a1.1', body + T(290, 540, '100 squares = all the air', 's') + title('Air in 100 squares'))

# foraging: two sets of five cards
def shape(k, x, y, col):
    if k == 0: return C(x, y, 22, col)
    if k == 1: return R(x - 20, y - 20, 40, 40, col, 4)
    if k == 2: return Pg([(x, y - 26), (x + 24, y + 18), (x - 24, y + 18)], col)
    if k == 3: return Pg([(x, y - 26), (x + 22, y), (x, y + 26), (x - 22, y)], col)
    return Pg([(x + (26 if i % 2 == 0 else 11) * math.sin(i * math.pi / 5), y - (26 if i % 2 == 0 else 11) * math.cos(i * math.pi / 5)) for i in range(10)], col)
cols = [RED, BLUE, YEL, GREEN, '#8a4fb3']
body = T(400, 105, 'Set 1: all the same', 's') + T(400, 335, 'Set 2: all different', 's')
for i in range(5):
    x = 100 + i * 150
    body += R(x - 50, 125, 100, 140, W, 12) + shape(0, x, 195, RED) + R(x - 50, 355, 100, 140, W, 12) + shape(i, x, 425, cols[i])
put('sci.animal-behaviour.foraging-and-survival.L5', 'setup.c1.1', body + title('Two sets of five cards'))

# bones: table of designs
put('sci.body.bones-and-joints.L5', 'setup.ch2.2',
    table(60, 110, [250, 110, 110, 110, 120], 58, ['Design', 'Try 1', 'Try 2', 'Try 3', 'Middle'], 4)
    + ''.join(T(185, 110 + 58 * (i + 1) + 36, n, 's') for i, n in enumerate(('round tube', 'square tube', 'triangular tube', 'zigzag fold')))
    + T(400, 450, 'Write how many notebooks each beam carried', 's') + title('Test, then write the numbers'))

# growing old: rings, from the 12-year record
gaps = [10, 10, 10, 10, 2, 5, 5, 5, 10, 10, 2, 10]; sc = 2.0; r = sum(gaps) * sc
body = ''; cum = sum(gaps)
for i in range(len(gaps) - 1, -1, -1):
    body += C(400, 310, cum * sc, '#f0d9a8' if i % 2 == 0 else '#e3c488', 3); cum -= gaps[i]
body += C(400, 310, 4, INK, 2) + T(640, 310, 'thin ring: poor year', 's', 'start').replace('x="640"', 'x="600"')
body += T(400, 557, 'About 1 cm a ring in a good year, 2 mm in a poor year (drawn at half size)', 's') + title('A 12-year record in rings')
put('sci.body.growing-old.L5', 'setup.a2.1', body.replace(T(640, 310, 'thin ring: poor year', 's', 'start').replace('x="640"', 'x="600"'), ''))

# chemical reactions: fire plan
body = R(100, 90, 600, 410, W, 6, 7)
for x1, y1, x2, y2 in ((100, 280, 300, 280), (300, 90, 300, 280), (300, 280, 300, 500), (500, 90, 500, 280), (400, 280, 700, 280)): body += Ln(x1, y1, x2, y2, 7)
for x, y, w, h in ((190, 90, 56, 10), (630, 90, 56, 10)): pass
body += R(195, 84, 70, 12, YEL, 0, 3) + T(230, 74, 'Door 1', 's')
body += R(94, 410, 12, 60, YEL, 0, 3) + T(62, 395, 'Door 2', 's')
body += T(200, 190, 'room', 's') + T(400, 190, 'kitchen', 's') + T(600, 190, 'bedroom', 's') + T(190, 340, 'hall', 's') + T(500, 400, 'bedroom', 's')
body += Ln(240, 330, 240, 118, 4, RED, None, True) + Ln(180, 440, 120, 440, 4, RED, None, True) + Ln(240, 330, 240, 440, 4, RED) + Ln(240, 440, 180, 440, 4, RED)
body += T(400, 545, 'An example plan: arrows show two ways out', 's') + title('Plan your two ways out')
put('sci.changes.chemical-reactions.L5', 'setup.a3.0', body)

# ================= more plans and set-ups =================
# reaction energy: salty bath and plain bath
def bath(x, salt):
    s = bowl(x, 330, 280, 150, STEEL) + ''.join(Pg([(x - 110 + i * 40, 335), (x - 90 + i * 40, 318), (x - 72 + i * 40, 340)], '#e8f6fd', 3) for i in range(5))
    s += R(x - 45, 220, 90, 120, '#dff1fb', 10, 4)
    if salt:
        s += R(x - 41, 262, 82, 74, '#e9f4f8', 8, 0) + ''.join(Pg([(x + dx, 270 + dy), (x + dx + 9, 280 + dy), (x + dx - 3, 288 + dy)], W, 2.5) for dx, dy in ((-24, 0), (4, 6), (-10, 28), (18, 26), (-26, 38)))
    else:
        s += R(x - 41, 262, 82, 74, '#c8e8f8', 8, 0)
    return s + Ln(x - 41, 262, x + 41, 262, 3, BLUE)
body = bath(210, True) + bath(590, False) + T(210, 520, 'salt in the ice: slush', 's') + T(590, 520, 'plain ice: still liquid', 's')
body += T(210, 548, 'ice bath with salt', 's') + T(590, 548, 'ice bath without salt', 's') + T(400, 584, 'Sugar water in a small cup, after 15 minutes', 's')
put('sci.chemistry.reaction-energy.L4', 'setup.a3.2', body + title('Which cup has started to freeze?'))

# caring: dal in dots (braille "dal")
body = R(80, 120, 640, 330, '#e6cfa1', 14) + T(400, 100, 'Dal grains on the dots of the card', 's')
cells = {'d': (1, 4, 5), 'a': (1,), 'l': (1, 2, 3)}
for ci, (ch, dots) in enumerate(cells.items()):
    cx = 190 + ci * 210
    for d in range(1, 7):
        x = cx + (0 if d <= 3 else 60); y = 190 + ((d - 1) % 3) * 70
        body += C(x, y, 22, '#5f9a3a' if d in dots else '#e6cfa1', 4 if d in dots else 3) if d in dots else f'<circle cx="{x}" cy="{y}" r="20" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="5 5"/>'
        if d in dots: body += E(x - 6, y - 7, 6, 3.5, '#9bd07a', -30, 0)
    body += T(cx + 30, 485, ch, 't')
body += T(400, 540, 'Dots 1, 2, 3 down the left and 4, 5, 6 down the right; letters d, a, l', 's')
put('sci.community.caring-for-others.L2', 'setup.a2.1', body + title('A word you can read by touch'))

# day and night: window in the afternoon
body = R(150, 90, 500, 410, '#8fd0f2', 6, 8) + Ln(400, 90, 400, 500, 8) + Ln(150, 295, 650, 295, 8)
body += C(560, 150, 36, YEL) + ''.join(Ln(560 + 52 * math.cos(a * .785), 150 + 52 * math.sin(a * .785), 560 + 70 * math.cos(a * .785), 150 + 70 * math.sin(a * .785), 4, ORG) for a in range(8))
body += E(250, 150, 50, 18, W, 0, 3) + E(290, 160, 40, 16, W, 0, 3) + R(150, 420, 500, 80, '#c9b27a', 0, 5)
body += R(264, 330, 16, 90, BROWN, 3) + E(272, 322, 44, 34, GREEN, 0, 4) + ''
body += E(300, 440, 52, 7, '#8f7f58', 0, 0) + R(120, 80, 560, 14, '#e8d3a3', 4) + R(120, 500, 560, 14, '#e8d3a3', 4)
body += T(400, 555, 'Afternoon: high Sun, blue sky, short shadows', 's')
put('sci.day-night-seasons.day-and-night.L4', 'setup.a6.1', body + title('The same window, in the afternoon'))

# levels of life: a potted plant with an ant on the pot's edge
def ant(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + ''.join(Ln(dx, 0, dx - 8, 14, 2.5) + Ln(dx, 0, dx + 8, 14, 2.5) for dx in (-9, 0, 9))
            + E(-16, -4, 9, 7, INK, 0, 0) + E(0, -4, 6, 5, INK, 0, 0) + C(9, -6, 5, INK, 0) + Ln(12, -10, 22, -22, 2) + Ln(10, -10, 16, -24, 2) + '</g>')
def leafs(cx, cy, ang, ln, col=GREEN, wd=18):
    a = math.radians(ang); tx_, ty_ = cx + ln * math.cos(a), cy - ln * math.sin(a); nx, ny = -math.sin(a) * wd, -math.cos(a) * wd
    mx, my = (cx + tx_) / 2, (cy + ty_) / 2
    return Pa(f'M{cx},{cy} Q{mx + nx:.1f},{my + ny:.1f} {tx_:.1f},{ty_:.1f} Q{mx - nx:.1f},{my - ny:.1f} {cx},{cy}Z', col, 3.5)
body = R(100, 90, 600, 420, '#cde8f6', 0, 6) + R(70, 470, 660, 34, '#c9b27a', 0, 5) + Ln(100, 300, 700, 300, 4, GREY)
body += Pa('M340,470 L360,350 L440,350 L460,470Z', '#d98a5a', 5) + R(345, 335, 110, 26, '#d98a5a', 6)
body += Ln(400, 335, 400, 220, 6, DK)
for ang, ln in ((60, 90), (120, 90), (30, 70), (150, 70), (90, 60)): body += leafs(400, 300 if ang not in (90,) else 230, ang, ln)
body += ant(372, 330, 1.6)
body += T(400, 545, 'An ant on the edge of the pot', 's')
put('sci.ecology.levels-of-life.L4', 'setup.a3.0', body + title('One potted plant, one ant'))

# populations: two plates, ten beans each
def bean(x, y, rot, col='#a0412d'): return E(x, y, 11, 7, col, rot, 2.5)
beanpos = [(-50, -30), (0, -45), (50, -30), (-65, 10), (-20, -5), (25, 0), (65, 15), (-40, 45), (10, 50), (50, 52)]
body = ''
for cx, name in ((230, 'rabbits'), (570, 'bilbies')):
    body += C(cx, 290, 135, W, 5) + C(cx, 290, 100, '#f2ece0', 3) + ''.join(bean(cx + dx * 1.15, 290 + dy * 1.15, (i * 47) % 180) for i, (dx, dy) in enumerate(beanpos)) + T(cx, 470, name, 't')
body += T(400, 540, 'Ten beans on each plate to start', 's')
put('sci.ecology.populations.L4', 'setup.a2.0', body + title('Two populations, two plates'))

# renewable: six bars, shorter after the third (example)
body = Ln(110, 90, 110, 500, 5) + Ln(110, 500, 740, 500, 5)
for i, h in enumerate((9, 9, 9, 7, 5, 3)):
    x = 140 + i * 100
    body += R(x, 500 - h * 40, 70, h * 40, '#f6c744', 4) + T(x + 35, 530, str(i + 1), 's')
body += T(425, 565, 'evening', 's') + T(60, 300, 'watt-hours wasted', 's').replace('<text', '<text transform="rotate(-90 60 300)"') + T(430, 120, 'Example: made-up bars', 's')
put('sci.energy.renewable-and-not.L3', 'setup.p1.3', body + title('A week of less: the bars fall'))

# ================= Spot it around you =================
def sun_patch(): return Pg([(560, 60), (700, 60), (600, 330), (460, 330)], '#fff0b0', 0).replace('stroke-width="0"', 'stroke-width="0" fill-opacity=".7"')
def star(x, y, r, f=YEL, sw=3):
    return Pg([(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)], f, sw)

# chilli plant
body = R(0, 500, 800, 100, '#b98a5a', 0, 0) + Ln(0, 500, 800, 500, 4)
body += Pa('M400,510 C400,420 395,360 400,300', 'none', 8, DK) + Pa('M398,400 C350,370 320,330 300,270', 'none', 6, DK) + Pa('M402,380 C450,350 490,320 510,260', 'none', 6, DK) + Pa('M400,300 C400,260 405,230 410,190', 'none', 6, DK)
for x, y, a, l in ((300, 270, 150, 70), (330, 330, 20, 60), (275, 295, 100, 55), (510, 260, 40, 70), (470, 330, 160, 60), (535, 285, 80, 55), (410, 190, 100, 60), (395, 240, 175, 55), (420, 250, 15, 55), (400, 330, 10, 55)):
    body += leafs(x, y, a, l, '#6cbc50', 16)
def flower(x, y, s=1):
    return ''.join(E(x + 17 * s * math.sin(k * 1.2566), y - 17 * s * math.cos(k * 1.2566), 11 * s, 17 * s, W, k * 72, 3) for k in range(5)) + C(x, y, 7 * s, YEL, 3)
def chilli(x, y, l=80, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + Pa(f'M-6,0 C-12,{l * .5} -4,{l * .9} 4,{l} C12,{l * .8} 12,{l * .3} 6,0Z', '#58b43e', 4) + R(-8, -8, 16, 10, DK, 3, 3) + '</g>'
for x, y in ((300, 215), (480, 215), (325, 290)): body += flower(x, y)
for x, y, r in ((340, 265, 8), (300, 300, -10), (515, 275, 6), (470, 300, -6), (415, 215, 8), (395, 360, 4), (535, 330, -4)): body += chilli(x, y, 74, r)
put('sci.seeds-and-life-cycles.plant-life-cycle.L3', 'spot.0', body + title('Flowers and chillies on one plant'))

# lime pickle jar on a shelf
body = R(0, 0, 800, 600, '#f3e2bd', 0, 0) + Pg([(480, 60), (720, 60), (640, 400), (330, 400)], '#fff3b8', 0).replace('stroke-width="0"', 'stroke-width="0" fill-opacity=".55"')
body += R(60, 400, 680, 26, '#a86f3a', 4) + R(60, 426, 680, 14, '#8a5a30', 0)
body += jar(400, 400, 190, 250, '#e8b84a', '#c9503a').replace('rx="22"', 'rx="30"')
for i, (x, y, rot) in enumerate(((350, 300, 20), (440, 290, -25), (380, 360, 70), (435, 355, 10), (345, 245, -20), (445, 235, 40), (400, 195, 0))):
    body += f'<path d="M{x - 24},{y} A24,24 0 0 0 {x + 24},{y}Z" fill="#c8d85a" stroke="{INK}" stroke-width="3" transform="rotate({rot} {x} {y})"/>'
body += R(318, 160, 164, 26, '#f4d06a', 0, 0) + Ln(305, 188, 495, 188, 3, ORG)
body += T(400, 500, 'A jar of lime pickle in the sunlight', 's')
put('sci.sky.life-beyond-earth.L3', 'spot.0', body + title('Pickle in the sun'))

# boats on wet sand at low tide
body = R(0, 100, 800, 90, '#8fd0f2', 0, 0) + R(0, 190, 800, 410, '#d7bf8c', 0, 0) + Pa('M0,190 C150,170 300,215 450,190 C600,168 700,205 800,185', 'none', 5, BLUE)
body += Pa('M0,240 C100,225 160,250 300,238', 'none', 3, '#b99e67') + Pa('M420,300 C500,285 650,310 800,296', 'none', 3, '#b99e67') + Pa('M0,430 C120,420 250,440 380,426', 'none', 3, '#b99e67')
def boat(x, y, s, col):
    return (f'<g transform="translate({x} {y}) scale({s})">' + E(0, 62, 130, 10, '#a98f5a', 0, 0) + Pa('M-130,0 L130,0 C150,-10 160,-30 165,-50 C100,-6 -90,-6 -150,-50 C-145,-30 -140,-10 -130,0Z', col, 5)
            + Pa('M-130,0 C-110,40 110,40 130,0Z', '#8a6a3a', 5) + Pa('M-135,-12 L135,-12', 'none', 4, W) + '</g>')
body += boat(200, 260, .8, RED) + boat(560, 330, 1.0, YEL) + boat(300, 470, 1.2, BLUE)
put('sci.sky.moon-phases.L4', 'spot.3', body + T(400, 572, 'Boats resting on wet sand at low tide', 's') + title('The sea has gone out'))

# newspaper with tide table (example numbers)
body = Pg([(110, 90), (690, 90), (690, 530), (110, 530)], '#efe9d8', 5) + R(110, 90, 580, 64, '#e4dcc4', 0, 5) + T(400, 134, 'THE DAILY NEWS', 't')
for y in (180, 205, 230): body += Ln(135, y, 290, y, 5, '#a9a38f')
for y in range(280, 510, 24): body += Ln(135, y, 290, y, 5, '#a9a38f')
body += R(320, 176, 345, 290, W, 4) + T(492, 208, 'TIDE TIMES', 's') + table(335, 224, [90, 110, 120], 44, ['', 'Time', 'Height'], 4, ['High', 'Low', 'High', 'Low'])
for i, (t, h) in enumerate((('5:40 am', '1.8 m'), ('11:55 am', '0.4 m'), ('6:10 pm', '1.7 m'), ('12:20 am', '0.5 m'))):
    body += T(480, 224 + 44 * (i + 1) + 29, t, 's') + T(595, 224 + 44 * (i + 1) + 29, h, 's')
body += T(400, 570, 'Example numbers, to show the shape of a tide table', 's')
put('sci.sky.moon-phases.L4', 'spot.5', body)

# half Moon in a daytime sky above a playground
body = R(0, 0, 800, 600, '#8fd0f2', 0, 0) + E(160, 120, 80, 24, W, 0, 0) + E(220, 134, 70, 20, W, 0, 0) + E(640, 200, 90, 24, W, 0, 0)
body += f'<path d="M520,80 A70,70 0 0 0 520,220Z" fill="#f4f1e6" stroke="{INK}" stroke-width="4"/>' + f'<path d="M520,80 A70,70 0 0 1 520,220" fill="none" stroke="#9fc4dc" stroke-width="3" stroke-dasharray="6 6"/>'
body += R(0, 450, 800, 150, '#c9b27a', 0, 0) + Ln(0, 450, 800, 450, 4) + R(60, 290, 260, 160, '#e8a07a', 4) + Pg([(50, 290), (190, 240), (330, 290)], '#c9503a', 4)
for x in (100, 170, 240): body += R(x, 330, 40, 50, '#dff1fb', 3) 
body += R(165, 395, 50, 55, BROWN, 3)
body += Ln(480, 450, 480, 340, 6) + Ln(610, 450, 610, 340, 6) + Ln(470, 340, 620, 340, 6) + Ln(520, 340, 520, 420, 3) + Ln(570, 340, 570, 420, 3) + R(505, 420, 30, 8, BROWN, 2) + R(555, 420, 30, 8, BROWN, 2)
body += Pg([(660, 450), (700, 360), (730, 360), (730, 450)], '#f2c27a', 4) + Ln(700, 360, 660, 450, 4) + Ln(730, 360, 730, 450, 4)
put('sci.sky.sun-moon-stars.L3', 'spot.6', body + T(400, 535, 'A pale half Moon in the daytime sky', 's') + title('The Moon by day'))

# scooter seat with dew
body = R(0, 0, 800, 600, '#ffe9b8', 0, 0) + C(90, 70, 40, '#ffd95a', 0) + ''.join(Ln(90 + 55 * math.cos(a * .785), 70 + 55 * math.sin(a * .785), 90 + 75 * math.cos(a * .785), 70 + 75 * math.sin(a * .785), 4, ORG) for a in range(8))
body += Pa('M90,400 C80,300 200,250 400,250 C600,250 700,290 730,350 C745,400 700,450 600,450 L180,450 C120,450 95,430 90,400Z', '#2c2f45', 6)
body += Pa('M130,380 C150,310 250,285 400,285 C560,285 650,310 690,350', 'none', 4, '#4a4e70') + R(180, 450, 420, 40, '#8c93a6', 6)
import random
rn = random.Random(11)
for _ in range(95):
    x, y = rn.uniform(150, 690), rn.uniform(300, 420)
    if y > 300 + (x < 220) * 40 + (x > 600) * 40 or True:
        r = rn.uniform(4, 9); body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#cfeaf8" stroke="{INK}" stroke-width="1.8"/><circle cx="{x - r / 3:.0f}" cy="{y - r / 3:.0f}" r="{r / 3:.1f}" fill="{W}"/>'
put('sci.states.evaporation-and-condensation.L5', 'spot.4', body + T(400, 545, 'Drops of dew on a scooter seat in early light', 's') + title('Dew on the seat'))

def bus(x, y, s=1, col='#e8593b'):
    b = f'<g transform="translate({x} {y}) scale({s})">' + R(-150, -90, 300, 100, col, 14) + R(-150, -10, 300, 22, '#b5402c', 6)
    for i in range(5): b += R(-135 + i * 54, -76, 42, 36, '#dff1fb', 4, 3)
    b += R(112, -76, 28, 52, '#dff1fb', 4, 3) + C(-90, 14, 22, '#2c2f45') + C(-90, 14, 9, GREY, 3) + C(80, 14, 22, '#2c2f45') + C(80, 14, 9, GREY, 3)
    return b + '</g>'

# bus on a flyover; toothed expansion strip across the road
body = bus(400, 164, 1.0) + R(0, 200, 800, 26, '#9a9aa3', 0, 5) + R(0, 226, 800, 34, '#85858f', 0, 4) + R(110, 260, 44, 60, '#a7a7b0', 0, 4) + R(646, 260, 44, 60, '#a7a7b0', 0, 4)
body += Ln(440, 200, 440, 226, 5, RED) + Ln(440, 226, 440, 330, 3, INK, '5 5')
body += R(200, 330, 400, 190, '#5c5c68', 10, 5) + R(200, 395, 400, 60, '#9aa3ad', 0, 4)
for i in range(10):
    x = 200 + i * 40
    body += Pg([(x, 395), (x + 20, 395), (x + 20, 435), (x, 435)], '#c4ccd4', 3) + Pg([(x + 20, 455), (x + 40, 455), (x + 40, 415), (x + 20, 415)], '#c4ccd4', 3)
body += T(400, 318, 'Close up of the road, seen from above', 's') + T(400, 560, 'Toothed metal strip: the teeth leave a small gap', 's')
put('sci.states.expanding-when-hot.L4', 'spot.2', body + title('A flyover joint'))

# sambar bowl with oil on top (3/4 view)
body = E(400, 330, 250, 70, STEEL) + Pa('M150,330 C160,470 280,520 400,520 C520,520 640,470 650,330Z', STEEL) + E(400, 330, 250, 70, STEEL) + E(400, 336, 228, 56, '#c9632a', 0, 3)
body += E(400, 336, 228, 56, 'none', 0, 0)
for x, y, r in ((300, 330, 22), (360, 350, 14), (470, 318, 26), (520, 345, 16), (420, 340, 18), (330, 315, 11), (560, 330, 12), (250, 340, 12)): body += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="#f6c744" stroke="#b8860b" stroke-width="2.5" fill-opacity=".9"/>'
body += E(440, 325, 36, 10, '#7aa83a', 15, 3) + E(380, 322, 12, 5, '#c9503a', 0, 3) + E(500, 350, 14, 6, '#e8a04a', 0, 3)
body += T(400, 570, 'Golden oil floats on top of the sambar', 's')
put('sci.states.floating-and-sinking.L4', 'spot.2', body + title('Oil on the sambar'))

# tyre gauge on a scooter valve
body = R(0, 500, 800, 100, '#9a9aa3', 0, 0) + Ln(0, 500, 800, 500, 4) + Pa('M-30,520 A220,220 0 0 1 410,520Z', '#2c2f45', 5) + Pa('M30,520 A160,160 0 0 1 350,520Z', '#d7dce3', 4) + Pa('M130,520 A60,60 0 0 1 250,520Z', GREY, 4)
body += R(176, 340, 28, 48, '#8c93a6', 4) + R(172, 330, 36, 14, '#6a728a', 4) + Ln(190, 330, 270, 250, 16, INK) + Ln(190, 330, 270, 250, 8, '#8c93a6')
body += R(255, 195, 90, 70, '#8c93a6', 12) + C(520, 220, 120, '#eceff3', 6) + C(520, 220, 98, W, 3) + Ln(345, 230, 400, 230, 14, INK) + Ln(345, 230, 400, 230, 7, '#8c93a6')
for k in range(11):
    a = math.radians(140 + k * 26); body += Ln(520 + 98 * math.cos(a), 220 + 98 * math.sin(a), 520 + 80 * math.cos(a), 220 + 80 * math.sin(a), 3.5)
body += Ln(520, 220, 520 + 72 * math.cos(math.radians(250)), 220 + 72 * math.sin(math.radians(250)), 6, RED) + C(520, 220, 10, INK, 2) + T(520, 290, 'pressure', 's')
body += T(190, 580, 'tyre of a scooter', 's') + T(120, 360, 'valve', 's')
put('sci.states.gas-laws.L5', 'spot.2', body + title('Checking the air in a tyre'))

# road roller on fresh tar
body = R(0, 380, 800, 220, '#2f2f38', 0, 0) + Ln(0, 380, 800, 380, 4) + Pa('M0,470 C150,455 250,485 400,470', 'none', 3, '#4a4a55') + Pa('M420,540 C560,525 700,550 800,535', 'none', 3, '#4a4a55')
body += R(0, 300, 800, 80, '#cde8f6', 0, 0) + Ln(0, 380, 800, 380, 4)
body += R(430, 200, 260, 130, '#f6c744', 12) + R(500, 120, 150, 80, '#cde8f6', 6) + Pg([(480, 125), (670, 125), (650, 110), (500, 110)], '#e8a22a', 4) + Ln(500, 200, 500, 125, 5) + Ln(650, 200, 650, 125, 5)
body += R(300, 300, 160, 24, '#8c93a6', 6) + C(215, 300, 85, '#f6c744') + C(215, 300, 34, '#8c93a6', 4) + C(585, 320, 62, '#2c2f45') + C(585, 320, 24, GREY)
body += R(380, 215, 80, 100, '#e8a22a', 8) + R(690, 210, 20, 60, '#8c93a6', 4)
body += T(400, 570, 'A road roller pressing fresh black tar', 's')
put('sci.states.liquids-up-close.L3', 'spot.5', body + title('Rolling the road'))

# honey ribbon and water from spoons
def spoon(x, y, col):
    return f'<g transform="translate({x} {y}) rotate(-35)">' + Ln(0, 0, 0, -150, 12, INK) + Ln(0, 0, 0, -150, 6, '#c9c9d1') + E(0, 8, 30, 14, col, 0, 4) + '</g>'
body = ''
for cx, kind in ((200, 'honey'), (600, 'water')):
    body += bowl(cx, 420, 220, 100, W) + E(cx, 420, 110, 22, '#efe6d0', 0, 4)
    body += spoon(cx - 30, 150, '#d98a1c' if kind == 'honey' else '#bfe3f5')
body += Pa('M190,175 C195,230 180,250 205,270 C225,285 175,300 205,320 C235,335 180,350 205,372 C215,385 200,395 200,405', 'none', 14, INK) + Pa('M190,175 C195,230 180,250 205,270 C225,285 175,300 205,320 C235,335 180,350 205,372 C215,385 200,395 200,405', 'none', 8, '#e0951c')
body += E(200, 412, 46, 14, '#e0951c', 0, 4)
for dx in (-4, 0, 4): body += Ln(572 + dx, 180, 590 + dx * 2, 405, 2.5, BLUE)
body += E(590, 412, 36, 10, '#bfe3f5', 0, 3) + T(200, 545, 'Honey folds into a ribbon', 's') + T(600, 545, 'Water runs in a thin stream', 's')
put('sci.states.liquids-up-close.L5', 'spot.3', f'<g transform="translate(0 40)">{body}</g>' + title('Two ways to pour'))

# cupboard shelf: white balls in a dish and folded wool
body = R(60, 90, 680, 420, '#c9a36a', 8, 5) + R(80, 110, 640, 380, '#e8d3a3', 4, 3) + R(60, 340, 680, 22, '#a86f3a', 0, 5)
for i, c in enumerate((RED, BLUE, '#8a4fb3', GREEN)):
    body += R(110, 340 - 28 * (i + 1), 190, 28, c, 8, 4) + Ln(124, 340 - 28 * i - 14, 286, 340 - 28 * i - 14, 2.5, W, '8 6')
body += Pa('M380,340 L380,325 C380,300 560,300 560,325 L560,340Z', STEEL, 4) + E(470, 318, 90, 14, '#8c93a6', 0, 3)
for x, y in ((420, 307), (460, 303), (500, 307), (440, 292), (480, 291), (460, 278)): body += C(x, y, 16, W, 3.5)
body += E(640, 328, 40, 10, '#e8d3a3', 0, 0)
body += T(400, 552, 'Small white balls in a dish beside folded woollens', 's')
put('sci.states.particles.L5', 'spot.5', body + title('On the cupboard shelf'))

# bus with sound waves bunched in front
body = ''
bx = 470
for k in range(1, 6):
    body += f'<circle cx="{bx - 28 * k}" cy="362" r="{55 * k * .8:.0f}" fill="none" stroke="{BLUE}" stroke-width="{5 - k * .4:.1f}" opacity="{1 - k * .12:.2f}"/>'
body = body + R(0, 395, 800, 40, '#85858f', 0, 4) + bus(bx, 392, .6) + Ln(580, 355, 690, 355, 3, INK, None, True) + T(640, 330, 'bus moving', 's')
body += T(710, 190, 'waves bunched', 's', 'end') + T(710, 218, 'in front', 's', 'end') + T(110, 190, 'waves spread', 's', 'start') + T(110, 218, 'out behind', 's', 'start')
put('sci.story-of-universe.dark-matter-and-energy.L5', 'spot.2', body.replace(T(710, 190, 'waves bunched', 's', 'end'), T(740, 120, 'waves bunched in front', 's', 'end')).replace(T(710, 218, 'in front', 's', 'end'), '').replace(T(110, 190, 'waves spread', 's', 'start'), T(60, 120, 'spread out behind', 's', 'start')).replace(T(110, 218, 'out behind', 's', 'start'), '') + title('Sound from a moving bus'))

# bell with rings of sound across a street
body = R(0, 430, 800, 170, '#9a9aa3', 0, 0) + Ln(0, 430, 800, 430, 4) + Ln(0, 520, 800, 520, 3, W, '30 20')
body += R(70, 160, 16, 270, BROWN, 4) + R(40, 160, 120, 14, BROWN, 4) + Ln(100, 174, 100, 200, 5)
body += Pa('M65,285 C65,245 78,215 100,215 C122,215 135,245 135,285 L152,305 L48,305Z', YEL, 5) + C(100, 318, 11, INK, 3) + R(94, 200, 12, 18, INK, 2, 2)
for k, (r, o) in enumerate(((60, 1), (130, .85), (200, .65), (270, .45), (340, .3))):
    body += f'<path d="M{100 + r * .72:.0f},{262 - r * .7:.0f} A{r},{r} 0 0 1 {100 + r * .72:.0f},{262 + r * .7:.0f}" fill="none" stroke="{BLUE}" stroke-width="{7 - k}" stroke-linecap="round" opacity="{o}"/>'
for x, y, w, h, c in ((520, 290, 110, 140, '#e8a07a'), (640, 330, 120, 100, '#f0c27b'), (400, 350, 90, 80, '#d98c7a')):
    body += R(x, y, w, h, c, 3) + R(x + 18, y + 22, 26, 30, '#dff1fb', 3) + R(x + w - 44, y + 22, 26, 30, '#dff1fb', 3)
body += T(400, 570, 'The rings of sound fade as they travel down the street', 's')
put('sci.the-very-small.balls-and-ripples.L3', 'spot.1', body + title('A bell, heard along the street'))

# green and blue bins on a railway platform
body = R(0, 0, 800, 600, '#cde8f6', 0, 0) + R(0, 360, 800, 130, '#b5b5be', 0, 0) + R(0, 360, 800, 14, '#cfcfd6', 0, 4) + R(0, 440, 800, 14, YEL, 0, 3) + Ln(0, 360, 800, 360, 4)
body += R(0, 490, 800, 110, '#6c6c76', 0, 0) + Ln(0, 520, 800, 520, 8, '#8c93a6') + Ln(0, 570, 800, 570, 8, '#8c93a6')
for x in (150, 650): body += R(x, 95, 20, 265, '#8c93a6', 3)
body += R(120, 80, 560, 22, '#a7a7b0', 4)
def bin_(x, col, lid, sym):
    return (Pa(f'M{x - 70},230 L{x + 70},230 L{x + 55},420 L{x - 55},420Z', col, 5) + R(x - 80, 205, 160, 30, lid, 8) + R(x - 20, 188, 40, 20, lid, 5) + sym)
leaf = Pa('M300,310 C300,270 340,250 365,262 C375,300 345,330 300,310Z', '#e8f6e0', 4) + Ln(300, 312, 355, 268, 3)
bottle = R(595, 285, 36, 70, '#dff1fb', 10, 4) + R(603, 268, 20, 20, '#dff1fb', 4, 4) + R(606, 258, 14, 12, W, 3, 3)
body += bin_(250, '#4aa54a', '#2f7d32', Pa('M232,330 C232,290 272,270 297,282 C307,320 277,350 232,330Z', '#e8f6e0', 4) + Ln(232, 332, 287, 288, 3)) + bin_(450, '#3b78c9', '#2a5aa0', R(432, 285, 36, 70, '#dff1fb', 10, 4) + R(440, 268, 20, 20, '#dff1fb', 4, 4) + R(443, 258, 14, 12, W, 3, 3))
body += T(400, 580, 'A green bin and a blue bin on a railway platform', 's')
put('sci.waste.reduce-reuse-recycle.L3', 'spot.0', body + title('Two bins on the platform'))

# rain running off a sloping roof into a gutter and downpipe
body = R(0, 500, 800, 100, '#9a8a5a', 0, 0) + Ln(0, 500, 800, 500, 4) + Pg([(130, 150), (480, 262), (480, 500), (130, 500)], '#e8c9a0', 5) + R(200, 340, 70, 90, '#dff1fb', 4)
body += Pg([(90, 110), (510, 245), (510, 272), (90, 138)], '#c9503a', 5) + R(480, 262, 70, 22, '#8c93a6', 5) + R(520, 284, 22, 216, '#8c93a6', 4)
for x, y in ((110, 40), (200, 60), (290, 30), (380, 70), (160, 90), (450, 50), (340, 120), (250, 95)): body += Ln(x, y, x - 6, y + 22, 4, BLUE)
for t in (.18, .45, .72): body += Ln(90 + t * 420, 110 + t * 135 - 16, 90 + t * 420 + 36, 110 + t * 135 - 4, 3, BLUE, None, True)
body += Pa('M531,400 L531,490', 'none', 5, BLUE) + E(600, 492, 60, 10, WATER, 0, 3) + T(400, 562, 'Rain runs down the roof into the gutter and the downpipe', 's')
put('sci.water.saving-water.L5', 'spot.1', body + title('Where the rain goes'))

# temple tank: stone steps and a channel feeding it (cut-away side view)
body = R(0, 0, 800, 600, '#cde8f6', 0, 0) + R(0, 230, 800, 370, '#c9a36a', 0, 0) + Ln(0, 230, 800, 230, 5)
body += R(140, 230, 520, 170, '#eaf5fb', 0, 0)
body += Pg([(140, 230), (180, 230), (180, 264), (220, 264), (220, 298), (260, 298), (260, 332), (300, 332), (300, 366), (340, 366), (340, 400), (460, 400), (460, 366), (500, 366), (500, 332), (540, 332), (540, 298), (580, 298), (580, 264), (620, 264), (620, 230), (660, 230), (660, 440), (140, 440)], '#d7d2c4', 5)
body += Pg([(300, 332), (500, 332), (500, 366), (460, 366), (460, 400), (340, 400), (340, 366), (300, 366)], '#7fc4ea', 0) + Ln(300, 332, 500, 332, 4, BLUE)
body += R(0, 218, 140, 12, '#7fc4ea', 0, 0) + Ln(30, 200, 110, 200, 3, BLUE, None, True) + T(70, 180, 'channel', 's') + T(400, 280, 'stone steps', 's') + T(400, 490, 'Side view of a temple tank, cut open', 's')
put('sci.water.saving-water.L5', 'spot.2', body + title('A temple tank and its channel'))

# wind vane on a roof, wind from the left
body = R(0, 0, 800, 600, '#cde8f6', 0, 0) + E(150, 110, 90, 30, W, 0, 3) + E(230, 130, 70, 26, W, 0, 3) + E(560, 90, 100, 30, W, 0, 3) + E(640, 112, 70, 24, W, 0, 3)
body += R(0, 480, 800, 120, '#e8a07a', 0, 5) + Ln(0, 480, 800, 480, 6) + Ln(400, 480, 400, 220, 8)
body += Ln(300, 340, 500, 340, 6) + T(300, 330, 'W', 's') + T(500, 330, 'E', 's') + Ln(400, 300, 400, 380, 6) + T(400, 295, 'N', 's') + T(400, 412, 'S', 's')
body += Pg([(280, 220), (350, 190), (350, 250)], RED, 4) + Ln(350, 220, 520, 220, 8) + Pg([(520, 195), (570, 195), (540, 220), (570, 245), (520, 245)], RED, 4) + C(400, 220, 10, YEL, 3)
for y in (150, 220, 290): body += Ln(60, y, 200, y, 3, '#5c7da0', None, True)
body += T(130, 330, 'wind', 's') + T(400, 570, 'A wind vane points into the wind', 's')
put('sci.weather.climate-change.L4', 'spot.4', body + title('Which way is the wind?'))

# clothes blowing on a line
body = R(0, 0, 800, 600, '#cde8f6', 0, 0) + R(0, 500, 800, 100, '#b98a5a', 0, 0) + Ln(0, 500, 800, 500, 4)
body += Ln(70, 500, 70, 130, 8) + Ln(730, 500, 730, 130, 8) + Pa('M70,150 Q400,200 730,150', 'none', 4, INK)
def cloth(x, y, w, h, col, lean):
    return Pg([(x, y), (x + w, y), (x + w + lean, y + h), (x + lean * .6, y + h + 8)], col, 4) + Ln(x + 5, y - 8, x + 5, y + 6, 5, ORG) + Ln(x + w - 5, y - 8, x + w - 5, y + 6, 5, ORG)
body += cloth(150, 165, 90, 190, '#8fb4e8', 60) + cloth(300, 175, 120, 120, '#f6a0a0', 80) + cloth(490, 172, 70, 150, '#f6e08a', 70) + cloth(610, 164, 70, 100, '#9ad07a', 60)
for y in (150, 240, 330, 420): body += Ln(10, y, 70, y, 3, '#5c7da0', None, True) if y != 150 else ''
body += T(400, 560, 'Clothes on a line, all blown the same way', 's')
put('sci.weather.wind-and-air.L5', 'spot.5', body + title('A windy day'))

# marigold: drooping and standing
def marigold(x, y, s=1, rot=0):
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    for ring, (n, r, col) in enumerate(((16, 46, '#f28c28'), (14, 36, '#f6a82a'), (12, 26, '#f6c744'), (8, 15, '#f9d86a'))):
        g += ''.join(E(r * .55 * math.sin(k * 2 * math.pi / n + ring), -r * .55 * math.cos(k * 2 * math.pi / n + ring), r * .32, r * .5, col, k * 360 / n + math.degrees(ring), 2.5) for k in range(n))
    return g + C(0, 0, 8, '#c9780c', 2) + '</g>'
def vase(x, y):
    return Pa(f'M{x - 40},{y} L{x + 40},{y} L{x + 30},{y + 100} C{x + 30},{y + 125} {x - 30},{y + 125} {x - 30},{y + 100}Z', '#9fd4f0', 5) + Ln(x - 34, y + 50, x + 34, y + 50, 3, BLUE)
body = R(0, 500, 800, 100, '#c9a36a', 0, 0) + Ln(0, 500, 800, 500, 4) + vase(210, 380) + vase(590, 380)
body += Pa('M210,470 C210,420 214,395 216,380 C220,340 280,320 300,350', 'none', 9, DK) + Pa('M210,470 C210,420 210,400 212,380', 'none', 9, DK)
body += Pa('M210,470 C200,380 260,340 300,350', 'none', 9, DK) + leafs(212, 420, 190, 60) + leafs(214, 405, 20, 55)
body += marigold(300, 385, .85, 160)
body += Ln(590, 470, 590, 240, 9, DK) + leafs(590, 420, 200, 60) + leafs(590, 380, -20 + 40, 60, GREEN) + marigold(590, 210, 1, 0)
body += T(210, 580, 'wilted: the water has left', 's') + T(590, 580, 'standing: full of water', 's')
put('sci.what-is-life.inside-a-cell.L4', 'spot.5', body + title('The same marigold, wilted and fresh'))

# steel spoon in a tumbler of water: looks bent at the surface
body = R(0, 420, 800, 180, '#c9a36a', 0, 0) + Ln(0, 420, 800, 420, 4)
body += Pg([(250, 130), (550, 130), (520, 420), (280, 420)], '#eef7fb', 0).replace('fill="#eef7fb"', 'fill="#eef7fb" fill-opacity=".5"') + Pg([(263, 250), (537, 250), (520, 420), (280, 420)], '#bfe3f5', 0).replace('fill="#bfe3f5"', 'fill="#9fd4f0" fill-opacity=".75"')
body += Ln(263, 250, 537, 250, 4, BLUE) + Pa('M250,130 L280,420 L520,420 L550,130', 'none', 6)
body += Ln(430, 85, 400, 250, 14, INK) + Ln(430, 85, 400, 250, 7, '#d7dce3')
body += Ln(386, 258, 360, 330, 14, INK) + Ln(386, 258, 360, 330, 7, '#d7dce3') + E(352, 368, 38, 26, '#d7dce3', 20, 4)
body += T(660, 200, 'the spoon looks', 's') + T(660, 228, 'bent at the water', 's') + T(400, 560, 'A steel spoon in a plastic tumbler of water', 's')
put('sci.what-is-real.perception-and-reality.L4', 'spot.2', body + title('A spoon that looks bent'))

# neem twigs tied in a bundle
body = R(0, 380, 800, 220, '#e6cfa1', 0, 0) + Ln(0, 380, 800, 380, 4) + R(80, 400, 640, 120, '#c9503a', 6)
for i, a in enumerate((-18, -9, 0, 8, 17)):
    tw = math.radians(a - 90); x0, y0 = 400, 450; x1, y1 = x0 + 330 * math.cos(tw), y0 + 330 * math.sin(tw)
    body += Ln(x0 - (i - 2) * 9, y0, x1, y1, 10, INK) + Ln(x0 - (i - 2) * 9, y0, x1, y1, 5, '#8a6a3a')
    for f in (.55, .7, .85, 1.0):
        px, py = x0 - (i - 2) * 9 + (x1 - x0 + (i - 2) * 9) * f, y0 + (y1 - y0) * f
        body += leafs(px, py, 90 - a - 55, 36, '#4a9a40', 9) + leafs(px, py, 90 - a + 55, 36, '#4a9a40', 9)
body += Ln(372, 405, 430, 405, 12, INK) + Ln(372, 405, 430, 405, 7, '#d7b06a') + Ln(372, 418, 430, 418, 12, INK) + Ln(372, 418, 430, 418, 7, '#d7b06a')
body += T(400, 570, 'A bundle of neem twigs tied with string', 's')
put('sci.body.body-parts.L3', 'spot.0', body + title('Neem twigs on a stall'))

# clinic table: pulse oximeter, stethoscope, blood-pressure cuff
body = R(0, 300, 800, 300, '#c9b27a', 0, 0) + Ln(0, 300, 800, 300, 4) + R(0, 0, 800, 300, '#eaf5fb', 0, 0)
body += R(70, 290, 160, 70, '#9a9aa3', 18) + R(95, 255, 110, 45, '#8c93a6', 10) + R(120, 270, 60, 20, '#dff1c8', 4, 3) + R(110, 340, 80, 0, 'none', 0, 0)
body += Pa('M360,200 C340,330 400,380 440,330 C470,290 440,230 420,200', 'none', 9, INK) + Pa('M440,330 C480,350 520,350 540,320', 'none', 7, INK) + C(560, 310, 34, '#c9d2dc', 6) + C(560, 310, 18, '#8c93a6', 4)
body += Ln(360, 200, 360, 150, 9) + Ln(420, 200, 420, 150, 9) + E(360, 142, 12, 8, '#8c93a6', 0, 4) + E(420, 142, 12, 8, '#8c93a6', 0, 4)
body += R(610, 250, 150, 90, '#4a6aa0', 14) + Ln(640, 258, 640, 332, 3, '#9fb7dc') + Ln(730, 258, 730, 332, 3, '#9fb7dc') + R(660, 270, 50, 30, '#9fb7dc', 4, 3)
body += Pa('M610,300 C560,300 560,160 520,160', 'none', 8, INK) + C(510, 160, 30, '#e8593b', 5) + C(510, 160, 14, W, 3)
body += T(150, 420, 'pulse oximeter', 's') + T(450, 420, 'stethoscope', 's') + T(690, 420, 'cuff and dial', 's')
body += T(400, 570, 'The tools on a clinic table', 's')
put('sci.body.heart-blood-breath.L4', 'spot.3', body + title('On the clinic table'))

# small clay pots of mishti doi on a counter
body = R(0, 420, 800, 180, '#e8d3a3', 0, 0) + Ln(0, 420, 800, 420, 5) + R(0, 440, 800, 14, '#c9b27a', 0, 0)
for i in range(5):
    x = 110 + i * 145
    body += Pa(f'M{x - 55},300 L{x + 55},300 L{x + 40},410 C{x + 40},425 {x - 40},425 {x - 40},410Z', '#a0522d', 5) + E(x, 300, 55, 14, '#f4eddc', 0, 5) + E(x, 302, 44, 9, W, 0, 2)
    body += Ln(x - 50, 340, x + 50, 340, 3, '#7a3d1f')
body += T(400, 520, 'Small clay pots of mishti doi', 's') + T(400, 556, 'on a sweet-shop counter', 's')
put('sci.changes.kitchen-science.L2', 'spot.3', body + title('Set curd in clay'))

# base of a plastic bottle: recycling triangle with 1
body = C(400, 310, 220, '#dff1fb', 6) + C(400, 310, 180, 'none', 3) + C(400, 310, 130, '#c9e3f2', 4)
for k in range(5):
    a = k * 1.2566 - math.pi / 2; body += E(400 + 175 * math.cos(a), 310 + 175 * math.sin(a), 22, 38, '#c9e3f2', math.degrees(a) + 90, 4)
tri = [(400, 205), (498, 375), (302, 375)]
for i in range(3):
    (x1, y1), (x2, y2) = tri[i], tri[(i + 1) % 3]
    dx, dy = x2 - x1, y2 - y1; n = math.hypot(dx, dy); ux, uy = dx / n, dy / n; px, py = -uy, ux
    ax, ay, bx_, by_ = x1 + dx * .1, y1 + dy * .1, x1 + dx * .66, y1 + dy * .66; hx, hy = x1 + dx * .9, y1 + dy * .9
    body += Ln(ax, ay, bx_, by_, 9, INK) + Pg([(bx_ + px * 17, by_ + py * 17), (bx_ - px * 17, by_ - py * 17), (hx, hy)], INK, 3)
body += f'<text class="t" x="400" y="335" text-anchor="middle" style="font-size:48px">1</text>' + T(400, 408, 'PET', 's')
body += T(400, 570, 'Under the bottle: a triangle of arrows with the number 1', 's')
put('sci.chemistry.polymers.L3', 'spot.2', body.replace('stroke-width="8"', 'stroke-width="6"') + title('Look at the bottom of a bottle'))

# mango pickle jar with a clear layer of oil on top
body = R(0, 470, 800, 130, '#c9b27a', 0, 0) + Ln(0, 470, 800, 470, 4)
body += Pa('M285,470 C245,440 240,330 270,270 C285,240 300,225 300,205 L500,205 C500,225 515,240 530,270 C560,330 555,440 515,470Z', '#fbf3df', 6)
body += R(268, 262, 264, 40, '#f6d86a', 0, 0) + Ln(268, 302, 532, 302, 3, ORG)
body += Pa('M268,302 L532,302 C555,360 555,440 515,470 L285,470 C245,440 245,360 268,302Z', '#d9531e', 0)
body += R(255, 190, 290, 22, '#8c93a6', 6) + Pa('M285,470 C245,440 240,330 270,270 C285,240 300,225 300,205 L500,205 C500,225 515,240 530,270 C560,330 555,440 515,470Z', 'none', 6)
for x, y, r in ((340, 350, 30), (430, 345, 26), (380, 410, 28), (470, 410, 24), (320, 425, 20), (400, 340, 16)): body += E(x, y, r, r * .6, '#f2a23a', 25, 3.5)
body += Ln(550, 255, 640, 230, 3, INK) + T(640, 222, 'clear oil', 's', 'start') + Ln(555, 365, 600, 365, 3, INK) + T(605, 372, 'mango, masala', 's', 'start')
put('sci.chemistry.reaction-speed.L5', 'spot.2', body.replace("'start'", "'start'") + T(400, 560, 'A jar of mango pickle, cut open: the oil sits on top', 's') + title('Pickle under oil'))

# newspaper with a small sun-and-moon box (example times)
body = R(0, 0, 800, 600, '#c9b27a', 0, 0) + Pg([(100, 80), (700, 80), (700, 530), (100, 530)], '#efe9d8', 5) + Ln(400, 80, 400, 530, 3, '#c9b27a', '10 8') + R(100, 80, 600, 62, '#e4dcc4', 0, 5) + T(400, 122, 'THE DAILY NEWS', 't')
for y in range(170, 520, 24):
    body += Ln(125, y, 275, y, 5, '#a9a38f')
    if y < 220 or y > 440: body += Ln(425, y, 650, y, 5, '#a9a38f')
body += R(425, 225, 250, 200, W, 4) + T(550, 258, 'SKY TODAY', 's')
body += C(470, 305, 18, YEL, 3) + T(505, 312, 'Sunrise 6:05', 's', 'start') + C(470, 350, 18, ORG, 3) + T(505, 357, 'Sunset 6:20', 's', 'start')
body += f'<path d="M470,376 A18,18 0 1 0 470,412 A13,13 0 1 1 470,376Z" fill="#f4f1e6" stroke="{INK}" stroke-width="3"/>' + T(505, 402, 'Moonrise 7:30', 's', 'start')
body += T(400, 570, 'A newspaper box with a sun and a moon (example times)', 's')
put('sci.day-night-seasons.day-and-night.L3', 'spot.0', body)

# fruit cart: mangoes, jamun and oranges in three heaps
body = R(0, 470, 800, 130, '#b98a5a', 0, 0) + Ln(0, 470, 800, 470, 4) + R(90, 330, 620, 40, '#8a6a3a', 6) + R(120, 370, 14, 90, '#8a6a3a', 3) + R(666, 370, 14, 90, '#8a6a3a', 3)
body += C(170, 468, 44, '#6a4a2a') + C(170, 468, 16, GREY) + C(630, 468, 44, '#6a4a2a') + C(630, 468, 16, GREY)
def heap(cx, items, col, rx, ry, r, seed):
    rr = random.Random(seed); s = ''
    for _ in range(items):
        x = cx + rr.uniform(-1, 1) * rx; y = 330 - rr.uniform(0, 1) * ry * (1 - abs(x - cx) / rx)
        s += E(x, y - 8, r, r * .8, col, rr.uniform(-30, 30), 3)
    return s
body += heap(225, 24, '#f4b82a', 90, 90, 22, 1) + heap(400, 70, '#4a2a5a', 85, 75, 9, 2) + heap(575, 24, '#f28c28', 90, 90, 22, 3)
body += T(225, 410, 'mangoes', 's') + T(400, 410, 'jamun', 's') + T(575, 410, 'oranges', 's') + T(400, 570, 'A fruit cart with three heaps', 's')
put('sci.day-night-seasons.seasons.L5', 'spot.5', body.replace(T(225, 410, 'mangoes', 's'), T(225, 358, 'mangoes', 's')).replace(T(400, 410, 'jamun', 's'), T(400, 358, 'jamun', 's')).replace(T(575, 410, 'oranges', 's'), T(575, 358, 'oranges', 's')) + title('Fruit of the season'))

# paddy field with a wooden T-shaped pole
body = R(0, 0, 800, 330, '#cde8f6', 0, 0) + E(150, 90, 90, 26, W, 0, 3) + E(230, 108, 70, 22, W, 0, 3) + E(620, 80, 100, 28, W, 0, 3)
body += R(0, 320, 800, 280, '#8fc86a', 0, 0) + Ln(0, 320, 800, 320, 4)
rr = random.Random(4)
for row in range(9):
    y = 345 + row * 30; sc = .6 + row * .12
    for c in range(24 if row else 20):
        x = 15 + c * (34 + row * 2) + (row % 2) * 12
        if x > 800: continue
        body += Ln(x, y, x - 6 * sc, y - 22 * sc, 3, DK) + Ln(x, y, x + 3 * sc, y - 26 * sc, 3, DK) + Ln(x, y, x + 8 * sc, y - 20 * sc, 3, DK)
body += Ln(400, 480, 400, 190, 16, INK) + Ln(400, 480, 400, 190, 9, '#a8793a') + Ln(300, 210, 500, 210, 16, INK) + Ln(300, 210, 500, 210, 9, '#a8793a')
body += T(400, 570, 'A wooden T-shaped pole standing in a paddy field', 's')
put('sci.ecology.food-chains.L5', 'spot.3', body + title('A pole in the paddy'))

# banana plant with a ring of dry coconut husk at its base
body = R(0, 0, 800, 600, '#cde8f6', 0, 0) + R(0, 440, 800, 160, '#a97c4a', 0, 0) + Ln(0, 440, 800, 440, 4)
body += Pa('M360,450 L370,250 L430,250 L440,450Z', '#9ad07a', 5)
for y in (300, 350, 400): body += Ln(364, y, 436, y, 3, DK)
for a, l in ((200, 200), (160, 180), (345, 200), (20, 180), (100, 130), (75, 120)): body += leafs(400, 255, a, l, '#5fae4a', 30)
for k in range(10):
    ang = k * 36; x = 400 + 150 * math.cos(math.radians(ang)); y = 452 + 28 * math.sin(math.radians(ang))
    body += E(x, y, 36, 18, '#8a6a3a', ang * .4, 4) + Ln(x - 20, y - 4, x + 20, y + 4, 2.5, '#5a4020') + Ln(x - 18, y + 5, x + 16, y - 4, 2, '#5a4020')
body += T(400, 570, 'A banana plant with a ring of coconut husk at her base', 's')
put('sci.ecology.interdependence.L4', 'spot.2', body + title('Husks round the banana'))

# termite mud tube on a tree trunk
body = R(0, 0, 800, 600, '#cde8f6', 0, 0) + R(0, 500, 800, 100, '#a97c4a', 0, 0) + Ln(0, 500, 800, 500, 4)
body += Pg([(300, 500), (330, 120), (470, 120), (500, 500)], '#7a5a3a', 5) + Pg([(470, 190), (700, 120), (700, 160), (468, 240)], '#7a5a3a', 5)
for x in (350, 400, 450): body += Pa(f'M{x},480 C{x - 6},400 {x + 6},300 {x},140', 'none', 3, '#523a22')
body += Pa('M385,500 C385,470 400,450 405,420 C410,390 395,370 405,340 C415,310 440,300 450,270 C458,240 470,230 480,215 L520,200', 'none', 22, INK) + Pa('M385,500 C385,470 400,450 405,420 C410,390 395,370 405,340 C415,310 440,300 450,270 C458,240 470,230 480,215 L520,200', 'none', 14, '#d7a56a')
rr = random.Random(2)
body += T(180, 330, 'a thin mud tube', 's') + Ln(250, 345, 385, 400, 3) + T(400, 570, 'A thin brown mud tube up a tree trunk to a branch', 's')
put('sci.ecology.interdependence.L4', 'spot.3', body + title('A road of mud'))

# bowl of risen batter with small bubbles
body = R(0, 470, 800, 130, '#e8d3a3', 0, 0) + Ln(0, 470, 800, 470, 4) + Pa('M130,300 C140,430 260,490 400,490 C540,490 660,430 670,300Z', STEEL, 5) + E(400, 300, 270, 60, STEEL, 0, 5)
body += E(400, 296, 238, 44, '#f4ecd2', 0, 4) + Pa('M180,296 C200,230 300,200 400,200 C500,200 600,230 620,296 C560,330 240,330 180,296Z', '#f6efd8', 4)
rr = random.Random(8)
for _ in range(40):
    x, y = rr.uniform(230, 570), rr.uniform(235, 300); r = rr.uniform(3, 8)
    body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fffaf0" stroke="{INK}" stroke-width="2"/>'
body += T(400, 560, 'Idli batter risen overnight, full of small bubbles', 's')
put('sci.ecology.levels-of-life.L4', 'spot.5', body + title('The batter has risen'))

# fridge with a star label
body = R(0, 530, 800, 70, '#e8d3a3', 0, 0) + Ln(0, 530, 800, 530, 4) + R(250, 60, 300, 470, '#dfe6ee', 20) + Ln(250, 220, 550, 220, 5) + R(270, 100, 12, 80, '#8c93a6', 5) + R(270, 250, 12, 100, '#8c93a6', 5)
body += R(310, 280, 210, 120, W, 8, 4) + T(415, 310, 'Energy rating', 's')
for i in range(5): body += star(340 + i * 38, 360, 17)
body += R(270, 520, 40, 12, GREY, 2, 3) + R(490, 520, 40, 12, GREY, 2, 3) + T(400, 575, 'A star label on a fridge door: five stars', 's')
put('sci.energy.engines-and-fridges.L5', 'spot.4', body + title('The star label'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

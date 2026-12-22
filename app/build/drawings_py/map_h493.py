"""Code-drawn everyday things, tables and plans (batch h493): 'Spot it around you' and set-up step pictures.
python3 app/build/drawings_py/map_h493.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py. Tables with numbers are examples to show the layout, not measured results."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
PAPER, WOOD, WOOD2, STEEL, STEEL2, GREEN, LEAF, RED, ORG, YEL, BLUE, PURPLE, SKY = (
    '#fffdf3', '#c9955a', '#e1b87c', '#c3ccd6', '#e4eaf0', '#5fae4a', '#7cc35b', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#8a4fb3', '#bfe3f5')
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def P(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def rect(x, y, w, h, f, rx=0, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'
def ln(x1, y1, x2, y2, w=3, col=INK, extra=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def table_top(): return rect(-10, 380, 820, 240, WOOD2) + ln(-10, 380, 810, 380, 4)
def paper_sheet(x, y, w, h, extra=''): return rect(x, y, w, h, PAPER, 4, extra)
def pencil(x, y, ang=0, L=150):
    return (f'<g transform="translate({x} {y}) rotate({ang})">' + rect(0, -9, L, 18, YEL, 3) + poly([(0, -9), (-28, 0), (0, 9)], '#f2d9b0') + poly([(-28, 0), (-17, -4), (-17, 4)], INK)
            + rect(L, -9, 16, 18, '#f0a0a0', 3) + '</g>')
def arrow(x1, y1, x2, y2, col=INK, w=4, h=14):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    return (ln(x1, y1, bx, by, w, col) + f'<polygon points="{x2},{y2} {bx - h*.6*math.sin(a):.1f},{by + h*.6*math.cos(a):.1f} {bx + h*.6*math.sin(a):.1f},{by - h*.6*math.cos(a):.1f}" fill="{col}"/>')
def hrows(x, y, w, n, rh, col=INK): return ''.join(ln(x, y + i * rh, x + w, y + i * rh, 2.5, col) for i in range(n + 1))

# ---------- plain table pictures ----------
def plan_tbl(x, y, cols, rows, widths, rh, head=True, fill='#fffdf3'):
    """grid; cols = header strings, rows = list of lists of strings"""
    W = sum(widths); s = rect(x, y, W, rh * (len(rows) + 1), fill, 4)
    cx = x
    for i, wd in enumerate(widths):
        if i: s += ln(cx, y, cx, y + rh * (len(rows) + 1), 3)
        s += T(cx + wd / 2, y + rh * .7, cols[i], 's'); cx += wd
    for r in range(len(rows) + 1):
        if r: s += ln(x, y + r * rh, x + W, y + r * rh, 3)
    for r, row in enumerate(rows):
        cx = x
        for i, wd in enumerate(widths):
            if row[i]: s += T(cx + wd / 2, y + (r + 1) * rh + rh * .7, row[i], 's')
            cx += wd
    return s

# 1 soil a4.0: field of green rows on a page
s = paper_sheet(120, 40, 560, 520) + rect(190, 130, 420, 340, '#b98a58', 6)
for i in range(7):
    y = 160 + i * 44
    s += ln(205, y, 595, y, 14, '#8a6038')
    for x in range(215, 590, 26): s += ln(x, y + 5, x - 7, y - 17, 5, GREEN) + ln(x, y + 5, x, y - 22, 5, GREEN) + ln(x, y + 5, x + 7, y - 17, 5, GREEN)
s += T(400, 100, 'One crop, in rows', 't') + T(400, 520, 'A field in the middle of the page', 's')
put('sci.planet-earth.soil-and-crops.L5', 'setup.a4.0', s)

# 2 migration p1.0: plan of a flat with five numbered spots
s = rect(60, 60, 680, 480, PAPER, 6)
rooms = [(60, 60, 300, 220, 'Bedroom'), (360, 60, 220, 220, 'Kitchen'), (580, 60, 160, 220, 'Bath'), (60, 280, 360, 260, 'Hall'), (420, 280, 320, 260, 'Bedroom 2')]
for x, y, w, h, n in rooms:
    s += rect(x, y, w, h, '#fff6e0', 0, 'stroke-width="6"') + T(x + w / 2, y + h - 18, n, 's')
s += rect(120, 54, 90, 14, SKY, 0, 'stroke-width="3"') + T(165, 100, 'window', 's')
s += rect(590, 540, 150, 52, '#dcebc4', 0, 'stroke-width="3"') + T(700, 575, 'balcony', 's')
spots = [(165, 150), (470, 150), (230, 380), (520, 400), (625, 566)]
for i, (x, y) in enumerate(spots):
    s += circ(x, y, 24, GREEN if False else '#ffd77a') + T(x, y + 9, str(i + 1), 't')
put('sci.animal-behaviour.migration.L5', 'setup.p1.0', s + T(400, 30, 'A rough plan of a home, five spots', 't'))

# 3 transport a2.2: torch beam blocked by a book
s = rect(-10, 400, 820, 200, WOOD2) + ln(-10, 400, 810, 400, 4)
s += f'<polygon points="170,300 520,215 520,385" fill="{YEL}" fill-opacity=".55"/>'
s += f'<polygon points="520,215 780,160 780,440 520,385" fill="#c9b99a" fill-opacity=".35"/>'
s += rect(100, 275, 110, 50, STEEL, 10) + rect(180, 268, 30, 64, '#8c93a6', 6) + circ(104, 300, 6, ORG)
s += rect(520, 190, 36, 230, '#4aa3df', 4) + rect(556, 190, 10, 230, '#fff', 2) 
s += ''.join(ln(520, y, 556, y, 2, INK) for y in (230, 270, 310, 350)) 
s += T(538, 160, 'book', 's') + T(150, 360, 'torch', 's') + T(690, 300, 'no light', 's') + T(690, 330, 'gets through', 's')
put('sci.community.transport-and-communication.L4', 'setup.a2.2', s)

# 4 storing-charge a2.2: table, items against Yes and No
items = ['pencil, wood end', 'plastic pen', 'steel spoon', 'dry cloth', 'glove', 'foil', 'cucumber slice']
s = plan_tbl(120, 60, ['Thing', 'Yes', 'No'], [[i, '', ''] for i in items], [320, 130, 130], 58)
s += T(400, 570, 'Does the screen feel it? Write Yes or No', 's')
put('sci.electricity.storing-charge.L5', 'setup.a2.2', s)

# 5 closest-cousins a2.1: hundred square with one red box
s = paper_sheet(100, 20, 600, 560)
b = 48; x0, y0 = 160, 60
for r in range(10):
    for c in range(10):
        s += f'<rect x="{x0 + c * b}" y="{y0 + r * b}" width="{b}" height="{b}" fill="{RED if (r, c) == (3, 6) else "none"}" stroke="{INK}" stroke-width="{2.2 if (r, c) != (3, 6) else 3}"/>'
s += rect(x0, y0, 10 * b, 10 * b, 'none', 0, 'stroke-width="5"') + T(400, 570, '1 red box in 100', 's')
put('sci.evolution.closest-cousins.L5', 'setup.a2.1', s)

# 6 direction-and-size a4.1: two piles of cards
def pile(cx, top_word, label, col):
    s = ''
    for i, (dx, dy, r) in enumerate([(-6, 14, -5), (5, 8, 4), (-3, 2, -2), (0, -4, 1)]):
        s += f'<g transform="translate({cx + dx} {330 + dy}) rotate({r})">' + rect(-90, -55, 180, 110, col, 8) + '</g>'
    s += T(cx, 430, top_word, 't') + T(cx, 560, label, 't')
    return s
s = rect(-10, 380, 820, 240, WOOD2) + ln(-10, 380, 810, 380, 4) + pile(220, 'force', 'Arrow', '#ffe9b0') + pile(580, 'mass', 'Plain number', '#cfe9f7')
s += arrow(160, 480, 280, 480, RED, 6, 20) + T(580, 480, '5 kg', 't')
put('sci.forces.direction-and-size.L5', 'setup.a4.1', s)

# 7 everyday-forces a7.0: table with scatter of tiny paper bits
s = table_top() + rect(40, 330, 720, 200, '#e9c58f', 0, 'stroke-width="0"') + ln(40, 330, 760, 330, 3)
s = rect(-10, 250, 820, 400, WOOD2) + ln(-10, 250, 810, 250, 4)
rn = random.Random(3)
for _ in range(20):
    x, y, a = rn.randint(170, 630), rn.randint(330, 540), rn.randint(0, 180)
    w, h = rn.randint(14, 24), rn.randint(10, 18)
    s += f'<g transform="translate({x} {y}) rotate({a})"><polygon class="o" points="{-w/2},{-h/2} {w/2},{-h/2+2} {w/2-3},{h/2} {-w/2+3},{h/2-2}" fill="{PAPER}" style="stroke-width:3"/></g>'
s += T(400, 190, 'about 20 tiny bits of paper', 't')
put('sci.forces.everyday-forces.L4', 'setup.a7.0', s)

# 8 genomes a3.0: column of numbers doubling
s = paper_sheet(220, 20, 360, 560)
nums = [1, 2, 4, 8, 16, 32, 64, 128]
for i, n in enumerate(nums):
    y = 80 + i * 60
    s += T(400, y, str(n), 't')
    if i < len(nums) - 1: s += arrow(400, y + 10, 400, y + 36, RED, 4, 12) + T(430, y + 30, '× 2', 's', 'start')
s += T(400, 560, '...', 't')
put('sci.genetics.reading-genomes.L4', 'setup.a3.0', s)

# 9 how-diseases-spread a1.2: five chains (example) 
rows = [['Chain 1', '1', '1', '0', '', '', '', '2'], ['Chain 2', '2', '3', '2', '1', '0', '', '8'], ['Chain 3', '0', '', '', '', '', '', '0'],
        ['Chain 4', '1', '2', '2', '3', '2', '2', '12'], ['Chain 5', '2', '2', '1', '1', '0', '', '6']]
s = plan_tbl(40, 90, ['Chain', 'R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'Total'], rows, [150, 80, 80, 80, 80, 80, 80, 110], 70)
s += T(400, 55, 'New cases in each round', 't') + T(400, 560, 'an example: your coins will give different numbers', 's')
put('sci.health.how-diseases-spread.L5', 'setup.a1.2', s)

# 10 soil a2.1: four sheets labelled
s = ''
for i, (n, col) in enumerate([('Food crop', '#fff3c4'), ('Cash crop', '#d9f0d0'), ('Plantation crop', '#d8e8f7'), ('Horticulture crop', '#f7d9e8')]):
    x, y = 60 + (i % 2) * 360, 50 + (i // 2) * 270
    s += f'<g transform="rotate({(-2, 2, 1.5, -1.5)[i]} {x+140} {y+110})">' + rect(x, y, 280, 220, col, 4) + T(x + 140, y + 125, n, 't') + '</g>'
put('sci.planet-earth.soil-and-crops.L5', 'setup.a2.1', s)

# 11 soil p1.0: two bottle fields with same soil (cut bottles lying, open window)
def bottle(cx, y):
    s = P(f'M{cx-150},{y+20} L{cx-150},{y+110} Q{cx-150},{y+130} {cx-130},{y+130} L{cx+110},{y+130} L{cx+150},{y+110} L{cx+150},{y+20} Q{cx+150},{y} {cx+130},{y} L{cx-130},{y} Q{cx-150},{y} {cx-150},{y+20}Z', '#e6f4fb', 'fill-opacity=".8"')
    s += P(f'M{cx-135},{y+25} L{cx+105},{y+25} L{cx+105},{y+118} L{cx-135},{y+118}Z', '#6b4a32') 
    s += P(f'M{cx+110},{y+130} L{cx+150},{y+110} L{cx+190},{y+105} L{cx+190},{y+60} L{cx+150},{y+55}', '#e6f4fb', 'fill-opacity=".8"')
    return s
s = rect(-10, 440, 820, 200, WOOD2) + ln(-10, 440, 810, 440, 4) + bottle(170, 230) + bottle(570, 230)
s += T(170, 400, 'Soil A', 's') + T(570, 400, 'Soil B', 's') + T(400, 60, 'Two cut bottles, the same soil', 't') + T(400, 100, 'filled to the same level', 's')
put('sci.planet-earth.soil-and-crops.L5', 'setup.p1.0', s)

# 12 adding-waves a4.2: two bar pictures (a sketch of the idea) 
def bars(x, y, hs, label, col):
    s = ln(x, y, x, y - 250, 4) + ln(x, y, x + 300, y, 4)
    for i, h in enumerate(hs): s += rect(x + 14 + i * 32, y - h, 24, h, col, 2)
    return s + T(x + 150, y + 40, label, 't')
s = (bars(60, 440, [60, 120, 230, 200, 130, 70, 40, 30, 20], 'aa', ORG) + bars(440, 440, [200, 130, 30, 20, 10, 10, 20, 70, 90], 'ee', BLUE)
     + T(400, 50, 'The recipe of a voice: how strong each pure tone is', 't') + T(210, 530, 'pure tones, low to high', 's') + T(590, 530, 'pure tones, low to high', 's')
     + T(400, 580, 'a sketch of the idea: your bars will differ', 's'))
put('sci.sound.adding-waves.L5', 'setup.a4.2', s)

# 13 doppler a2.1: strip blue to red with three thin dark lines at 5, 10, 15 of 20 cm
def strip(x, y, w, h, lines):
    cols = ['#3a6fd8', '#4aa3df', '#5fae4a', '#f6c744', '#f28c28', '#e8593b']
    s = '<defs><linearGradient id="rb"><stop offset="0" stop-color="#3a6fd8"/><stop offset=".25" stop-color="#4aa3df"/><stop offset=".5" stop-color="#5fae4a"/><stop offset=".72" stop-color="#f6c744"/><stop offset=".86" stop-color="#f28c28"/><stop offset="1" stop-color="#e8593b"/></linearGradient></defs>'
    s += rect(x, y, w, h, 'url(#rb)', 0)
    for cm in lines: s += ln(x + w * cm / 20, y, x + w * cm / 20, y + h, 4, INK)
    return s
s = paper_sheet(40, 60, 720, 460) + strip(90, 130, 620, 70, [5, 10, 15]) + strip(90, 330, 620, 70, [5.25, 10.5, 15.75])
s += T(400, 110, 'a galaxy that is not moving', 's') + T(400, 310, 'a second strip, lines moved a little', 's')
for cm, lab in ((5, '5'), (10, '10'), (15, '15')): s += T(90 + 620 * cm / 20, 230, lab, 's')
s += T(400, 470, 'centimetres from the left end', 's')
put('sci.sound.doppler-and-shock.L5', 'setup.a2.1', s)

# 14 sound-moves a4.2: sum on paper
s = paper_sheet(110, 60, 580, 480)
s += T(400, 130, 'pitch = 343 ÷ (2 × depth)', 't') + T(400, 210, '343 ÷ (2 × 0.25)', 't') + T(400, 280, '= 343 ÷ 0.5', 't') + T(400, 350, '= 686', 't') + T(400, 420, 'about 690 hertz', 't')
s += T(400, 490, 'depth of one step = 25 cm = 0.25 m', 's')
put('sci.sound.sound-moves.L5', 'setup.a4.2', s)

# 15 plasma a2.2: three columns with tally marks (example)
def tally(x, y, n):
    s = ''
    for g in range(n // 5):
        gx = x + g * 78
        for k in range(4): s += ln(gx + k * 14, y, gx + k * 14, y + 40, 4)
        s += ln(gx - 6, y + 34, gx + 52, y + 6, 4)
    for k in range(n % 5): s += ln(x + (n // 5) * 78 + k * 14, y, x + (n // 5) * 78 + k * 14, y + 40, 4)
    return s
s = paper_sheet(40, 60, 720, 300) + ln(280, 60, 280, 360, 4) + ln(520, 60, 520, 360, 4) + ln(40, 130, 760, 130, 4)
s += T(160, 105, 'Glowing gas', 't') + T(400, 105, 'Hot wire', 't') + T(640, 105, 'LED', 't')
s += tally(70, 170, 7) + tally(310, 170, 2) + tally(550, 170, 4)
s += T(400, 410, 'an example: one tally mark for each lamp', 's')
put('sci.states.plasma.L4', 'setup.a2.2', s)

# 16 reaction-energy p1.0: four clear cups with paper labels
def cup(cx, y, label, w=120, h=140, liquid=None):
    s = P(f'M{cx-w/2},{y} L{cx-w/2+14},{y+h} L{cx+w/2-14},{y+h} L{cx+w/2},{y}Z', '#e6f4fb', 'fill-opacity=".75"')
    if liquid: s += P(f'M{cx-w/2+3},{y+h*.55} L{cx-w/2+14},{y+h} L{cx+w/2-14},{y+h} L{cx+w/2-3},{y+h*.55}Z', liquid, 'fill-opacity=".5" style="stroke-width:0"')
    return s + f'<g transform="translate({cx} {y+h/2+8}) rotate(-2)">' + rect(-56, -22, 112, 44, PAPER, 3, 'style="stroke-width:3"') + '</g>' + T(cx, y + h / 2 + 15, label, 's')
s = rect(-10, 380, 820, 240, WOOD2) + ln(-10, 380, 810, 380, 4)
for i, (n, lq) in enumerate([('dry', None), ('water', BLUE), ('salt water', '#9fd3e8'), ('vinegar', '#e9d9a0')]): s += cup(110 + i * 193, 250, n, 130, 140)
put('sci.chemistry.reaction-energy.L5', 'setup.p1.0', s)

# 17 heat g1.2: score sheet with eight rows and a pencil
s = paper_sheet(60, 30, 560, 540) + hrows(90, 120, 500, 8, 52) + ln(180, 70, 180, 536, 3) + ln(340, 70, 340, 536, 3) + ln(450, 70, 450, 536, 3)
s += T(135, 105, 'Round', 's') + T(260, 105, 'Stars', 's') + T(395, 105, 'Bonus', 's') + T(520, 105, 'Total', 's') + ln(90, 120, 590, 120, 4)
for i in range(8): s += T(135, 120 + i * 52 + 36, str(i + 1), 's')
s += pencil(640, 560, -70, 230)
put('sci.energy.heat.L5', 'setup.g1.2', s)

# 18 junk-food a2.0: murukku on a plate beside a crisp packet
s = rect(-10, 330, 820, 290, WOOD2) + ln(-10, 330, 810, 330, 4)
s += el(250, 465, 215, 88, '#f2f2ee') + el(250, 458, 175, 68, '#e6e6e0')
# murukku: a flat spiral of fried dough
spi = ' '.join(f'{250 + (8 + 3.8 * t) * 1.9 * math.cos(t * 1.9):.1f},{452 + (8 + 3.8 * t) * .8 * math.sin(t * 1.9):.1f}' for t in [i * .1 for i in range(0, 125)])
s += f'<polyline points="{spi}" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{spi}" fill="none" stroke="#e3a24a" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
s += T(250, 580, 'murukku', 't')
# packet: sealed ends
s += P('M520,170 L690,170 L700,190 L690,210 L700,230 L690,250 L700,270 L690,290 L700,310 L690,330 L690,440 L520,440 L510,420 L520,400 L510,380 L520,360 L510,340 L520,320 L510,300 L520,280 L510,260 L520,240 L510,220 L520,200Z', '#f0b84a', 'transform="translate(0 20)"')
s += rect(540, 250, 130, 90, '#fff6e0', 10, 'style="stroke-width:3"') + T(605, 308, 'crisps', 't') + T(605, 560, 'packet snack', 't')
put('sci.food.junk-food.L5', 'setup.a2.0', s)

# 19 enzymes ch1.2: a page with a table of times for each plan
s = plan_tbl(100, 100, ['Plan', 'Check 1', 'Check 2'], [['more saliva', '', ''], ['lukewarm bath', '', ''], ['more stirring', '', '']], [260, 170, 170], 80)
s += T(400, 70, 'Time to thin, in minutes', 't') + T(400, 480, 'check every 5 minutes, twice for each plan', 's') + pencil(120, 560, 0, 160)
put('sci.life-chemistry.enzymes.L4', 'setup.ch1.2', s)

# 20 zero-sum a1.0: ten strips of paper in two rows
s = rect(-10, 120, 820, 520, WOOD2) + ln(-10, 120, 810, 120, 4)
rn = random.Random(9)
for i in range(10):
    r, c = divmod(i, 5)
    x, y = 50 + c * 150 + rn.randint(-6, 6), 230 + r * 170 + rn.randint(-8, 8)
    s += f'<g transform="translate({x} {y}) rotate({rn.randint(-4, 4)})">' + rect(0, 0, 135, 70, PAPER, 3) + ''.join(ln(14, 22 + k * 15, 120 - (k == 2) * 40, 22 + k * 15, 2.5, '#9aa3b8') for k in range(3)) + '</g>'
s += T(400, 80, 'Ten strips, one situation on each', 't')
put('sci.order-chaos.zero-sum.L4', 'setup.a1.0', s)

# 21 colours p2.2: strips on a sunny window sill, left halves covered
s = rect(0, 0, 800, 420, '#cfe9f7', 0, 'style="stroke-width:0"') + rect(60, 40, 680, 340, SKY, 0, 'style="stroke-width:6"') + ln(400, 40, 400, 380, 6)
s += f'<circle cx="690" cy="95" r="34" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + ''.join(ln(690 + 46 * math.cos(a), 95 + 46 * math.sin(a), 690 + 62 * math.cos(a), 95 + 62 * math.sin(a), 4, ORG) for a in [k * math.pi / 4 for k in range(8)])
s += rect(30, 380, 740, 40, '#f4efe0', 4) + rect(-10, 420, 820, 200, '#e9dcc0', 0) + ln(-10, 420, 810, 420, 4)
cols = ['#f2c200', '#b0245a', '#7a4fb3', '#5fae4a', '#d8392f']
for i, c in enumerate(cols):
    x = 78 + i * 134
    s += rect(x, 245, 100, 135, PAPER, 3) + rect(x + 8, 275, 84, 28, c, 2, 'style="stroke-width:2"') + rect(x, 245, 50, 135, '#4b4f5c', 3)
s += T(400, 500, 'left half of each strip covered with dark card', 's') + T(400, 545, 'five plant colours, side by side in the sun', 's')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'setup.p2.2', s)

# ================= Spot it around you =================
def tap(x, y, crust_base=False, crust_spout=False, drop=0):
    """a kitchen/bathroom tap on a steel-grey sink edge, side view; (x, y) = centre of the base on the sink surface"""
    s = rect(x - 200, y, 400, 120, '#e4eaf0', 0) + ln(x - 200, y, x + 200, y, 5)
    if crust_base:
        s += P(f'M{x-95},{y} C{x-92},{y-18} {x-70},{y-28} {x-50},{y-20} C{x-38},{y-34} {x-14},{y-26} {x-6},{y-18} L{x+8},{y-22} C{x+24},{y-34} {x+48},{y-24} {x+58},{y-18} C{x+74},{y-26} {x+90},{y-12} {x+98},{y}Z', '#ffffff', 'style="stroke-width:3"')
    s += rect(x - 36, y - 70, 72, 70, '#aab4c0', 8) + rect(x - 26, y - 150, 52, 90, '#c3ccd6', 8) + rect(x - 52, y - 175, 104, 30, '#aab4c0', 10)
    s += P(f'M{x+26},{y-120} L{x+100},{y-120} Q{x+150},{y-120} {x+150},{y-80} L{x+150},{y-66} L{x+122},{y-66} L{x+122},{y-80} Q{x+122},{y-94} {x+100},{y-94} L{x+26},{y-94}Z', '#c3ccd6')
    s += rect(x + 119, y - 76, 34, 12, '#8c93a6', 3)
    if crust_spout: s += P(f'M{x+114},{y-66} C{x+112},{y-58} {x+120},{y-50} {x+126},{y-56} C{x+130},{y-46} {x+140},{y-50} {x+142},{y-58} C{x+150},{y-56} {x+156},{y-62} {x+154},{y-68}Z', '#ffffff', 'style="stroke-width:3"')
    if drop:
        r = 10 + drop * 4
        s += P(f'M{x+136},{y-66} C{x+136-r},{y-66+r*1.4} {x+136-r},{y-66+r*2.6} {x+136},{y-66+r*2.6} C{x+136+r},{y-66+r*2.6} {x+136+r},{y-66+r*1.4} {x+136},{y-66}Z', '#7fc4ee')
    return s
def tapscene(**kw): return wall_and_sink() + '<g transform="translate(340 340) scale(1.5) translate(-330 -400)">' + tap(330, 400, **kw) + '</g>'
def wall_and_sink(): return rect(-10, -10, 820, 620, '#e9eef2', 0, 'style="stroke-width:0"')
put('sci.states.dissolving.L5', 'spot.1', tapscene(crust_base=True) + T(400, 580, 'a white crust round the base of the tap', 's'))
put('sci.states.liquids-up-close.L5', 'spot.0', tapscene(drop=2) + T(400, 580, 'a drop swelling, about to fall', 's'))
put('sci.chemistry.kinds-of-reactions.L5', 'spot.4', tapscene(crust_spout=True) + T(400, 580, 'a white crust round the spout', 's'))

# peepal leaves on a path
def peepal(x, y, rot, col, sc=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">' + P('M0,28 C-44,36 -58,-8 -34,-38 C-18,-56 -4,-64 2,-100 C8,-64 22,-56 38,-38 C62,-8 44,36 0,28Z', col)
            + ln(0, 28, 2, -98, 3) + ''.join(ln(1 + k * .01, 20 - k * 14, sx * 30, 8 - k * 20 - 14, 2) for k in range(4) for sx in (-1, 1)) + ln(0, 28, -4, 62, 5, '#7a5a30') + '</g>')
s = rect(-10, -10, 820, 620, '#cfc9b8', 0, 'style="stroke-width:0"') + ''.join(ln(20 + k * 61, 0, 20 + k * 61 + (k % 3 - 1) * 10, 600, 2, '#b9b4a6') for k in range(14))
rn = random.Random(4)
for k, (x, y, r, c) in enumerate([(160, 220, -30, '#f2c94c'), (320, 150, 40, '#8cc84b'), (500, 250, 10, '#f2c94c'), (640, 150, -50, '#e3b63c'), (250, 400, 70, '#8cc84b'), (430, 440, -20, '#f2c94c'), (610, 420, 120, '#8cc84b'), (90, 470, 20, '#f6d870')]): s += peepal(x, y, r, c, .9)
put('sci.plants.photosynthesis.L3', 'spot.3', s)

# grass tips with drops at sunrise
s = '<defs><linearGradient id="sr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ab8e8"/><stop offset=".6" stop-color="#f7c9a0"/><stop offset="1" stop-color="#ffe9a8"/></linearGradient></defs>' + rect(-10, -10, 820, 470, 'url(#sr)', 0, 'style="stroke-width:0"')
s += P('M250,460 A150,150 0 0 1 550,460Z', '#ffd24d', 'style="stroke-width:4"') + ''.join(ln(400 + 175 * math.cos(a), 460 - 175 * math.sin(a), 400 + 215 * math.cos(a), 460 - 215 * math.sin(a), 5, '#f7a83a') for a in [math.radians(d) for d in (20, 50, 80, 100, 130, 160)])
s += rect(-10, 440, 820, 180, '#5a9e3c', 0)
for i, x in enumerate(range(60, 760, 70)):
    hgt = 280 + (i % 3) * 40; lean = (i % 4 - 1.5) * 18
    s += P(f'M{x-12},470 C{x-6},{470-hgt*.5} {x+lean-4},{470-hgt*.8} {x+lean*2},{470-hgt} C{x+lean+6},{470-hgt*.7} {x+10},{470-hgt*.4} {x+12},470Z', '#6fbf4a')
    tx, ty = x + lean * 2, 470 - hgt
    s += P(f'M{tx},{ty+4} C{tx-14},{ty+30} {tx-14},{ty+46} {tx},{ty+46} C{tx+14},{ty+46} {tx+14},{ty+30} {tx},{ty+4}Z', '#cfeefc') + f'<circle cx="{tx-4}" cy="{ty+30}" r="3.5" fill="#fff"/>'
put('sci.plants.water-transport.L3', 'spot.3', s + T(400, 570, 'drops at the tips of the grass', 's'))

# dough swelling in a bowl
s = rect(-10, 430, 820, 200, WOOD2) + ln(-10, 430, 810, 430, 4)
s += P('M170,300 C170,250 240,215 400,215 C560,215 630,250 630,300 C640,350 600,400 400,410 C200,400 160,350 170,300Z', '#f6ead0')
s += P('M130,350 L670,350 L630,420 Q400,470 170,420Z', '#e8a770')  # placeholder bowl, redrawn below
s = rect(-10, 430, 820, 200, WOOD2) + ln(-10, 430, 810, 430, 4)
s += P('M120,300 L680,300 C680,400 600,440 400,440 C200,440 120,400 120,300Z', '#d9825a')
s += P('M140,300 C140,200 260,150 400,150 C540,150 660,200 660,300Z', '#fbf0d6')
s += P('M120,300 L680,300 C680,310 676,318 670,325 L130,325 C124,318 120,310 120,300Z', '#c26a45')
s += ln(150, 300, 650, 300, 3, '#8a5a3a', 'stroke-dasharray="10 8"') + T(690, 300, 'rim', 's', 'start')
s += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#efdfb9" stroke="#c9b27a" stroke-width="2"/>' for x, y, r in ((330, 200, 7), (440, 180, 9), (500, 230, 6), (380, 250, 5), (280, 255, 6)))
s += T(400, 520, 'dough swelling up above the rim of its bowl', 's')
put('sci.what-is-life.edge-of-life.L3', 'spot.5', s)

# curly heaps of soil on a damp lawn (worm casts)
s = rect(-10, -10, 820, 620, '#6fb04a', 0, 'style="stroke-width:0"')
rn = random.Random(11)
for _ in range(260):
    x, y = rn.randint(0, 800), rn.randint(0, 600); h = rn.randint(14, 30); a = rn.uniform(-.4, .4)
    s += ln(x, y, x + h * a * 2, y - h, 3, rn.choice(['#4f9a3a', '#5fae4a', '#86c25f']))
def heap(x, y, sc=1):
    return (f'<g transform="translate({x} {y}) scale({sc})">' + P('M-48,10 C-52,-6 -30,-10 -24,-24 C-18,-40 6,-42 12,-30 C28,-30 44,-14 46,10 C30,20 -30,20 -48,10Z', '#6b4a32')
            + P('M-22,-4 C-10,-12 6,-12 14,-2 M-30,6 C-16,-2 10,0 28,4', 'none', 'style="stroke:#3e2a1c;stroke-width:3"') + '</g>')
for x, y, sc in ((170, 210, 1.2), (450, 150, 1), (640, 290, 1.3), (280, 420, .9), (520, 480, 1.1), (110, 520, .8), (700, 90, .8)): s += heap(x, y, sc)
put('sci.ecology.cycles-and-decomposers.L3', 'spot.1', s + T(400, 580, 'little heaps of soil on damp grass', 's'))

# brinjal with a spiky green cap
s = rect(-10, 440, 820, 200, WOOD2) + ln(-10, 440, 810, 440, 4)
s += P('M300,140 C240,190 215,330 250,400 C285,455 380,445 440,390 C520,320 540,210 490,150 C450,110 350,100 300,140Z', '#5a2a6e')
s += P('M285,175 C270,230 275,300 295,350', 'none', 'style="stroke:#8a58a0;stroke-width:12;opacity:.7"')
cap = 'M300,140 C330,100 460,95 490,150 L470,175 L455,150 L430,185 L405,150 L380,190 L355,150 L330,185 L312,160Z'
s += P(cap, '#5fae4a') + P('M385,100 C380,70 400,50 420,40 C432,60 420,90 410,100Z', '#4a8a3a')
s += P('M320,150 L305,190 M360,150 L350,196 M400,150 L398,198 M445,150 L452,190', 'none', 'style="stroke:#3f8a3a;stroke-width:4"')
put('sci.classification.sorting-living-things.L3', 'spot.1', s + T(400, 530, 'a brinjal: the green cap at the top has little spikes', 's'))

# cupboard door held shut by a tiny catch
s = rect(-10, -10, 820, 620, '#e7d2a8', 0, 'style="stroke-width:0"') + rect(120, 40, 560, 520, '#d9b27a', 6)
s += rect(150, 70, 240, 460, '#e1bc84', 4) + rect(410, 70, 240, 460, '#e1bc84', 4) + rect(360, 240, 14, 120, '#8c93a6', 5) + rect(426, 240, 14, 120, '#8c93a6', 5)
s += rect(380, 70, 40, 22, '#e8e8e8', 4) + circ(400, 81, 5, '#d83a30')
s += f'<circle cx="590" cy="420" r="155" fill="#fff6e0" stroke="{INK}" stroke-width="5"/>' + ln(420, 90, 520, 290, 3, INK, 'stroke-dasharray="6 6"')
s += rect(500, 385, 80, 70, '#e8e8e8', 5) + rect(514, 400, 52, 40, '#4a6fd8', 3) + rect(592, 385, 20, 70, '#8c93a6', 4)
s += T(580, 360, 'magnet in a small box', 's') + T(580, 500, 'steel plate on the door', 's')
put('sci.materials.magnetic-materials.L3', 'spot.6', s)

# handbag flap with a round magnetic clasp
s = rect(-10, -10, 820, 620, '#efe1c2', 0, 'style="stroke-width:0"')
s += P('M120,200 L680,200 L700,520 Q700,545 675,545 L125,545 Q100,545 100,520Z', '#b5543a')
s += P('M100,200 L700,200 L670,330 Q400,400 130,330Z', '#c9654a') + ''.join(ln(x, 215, x + 6, 325, 2.5, '#8a3a28', 'stroke-dasharray="8 7"') for x in (140, 660)) 
s += P('M140,200 C140,80 260,70 400,70 C540,70 660,80 660,200', 'none', 'style="stroke:#7a3a28;stroke-width:16"')
s += circ(400, 340, 38, '#d9b64a') + circ(400, 340, 24, '#f2d57a') + ln(386, 332, 400, 322, 4, '#fff6d8')
put('sci.magnets.poles.L3', 'spot.1', s + T(400, 580, 'a round clasp that snaps shut by itself', 's'))

# marble floor with fine grey veins
s = rect(0, 0, 800, 600, '#f4f2ee', 0, 'style="stroke-width:0"')
for gx in range(0, 800, 267):
    for gy in range(0, 600, 300):
        pass
tiles = [(20, 20, 370, 270), (410, 20, 370, 270), (20, 310, 370, 270), (410, 310, 370, 270)]
rn = random.Random(5)
for i, (x, y, w, h) in enumerate(tiles):
    s += rect(x, y, w, h, '#f6f4f0', 4)
    s += f'<clipPath id="mt{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#mt{i})" fill="none" stroke-linecap="round">'
    for k in range(3):
        px, py = x + rn.randint(0, w), y + rn.randint(0, h)
        d = f'M{x-10},{py}'
        for j in range(1, 6): d += f' Q{x + w * j / 5 - 40},{py + rn.randint(-25, 25)} {x + w * j / 5 + 10},{py + rn.randint(-18, 18)}'
        s += f'<path d="{d}" stroke="#9a9fa8" stroke-width="{rn.choice([1.5, 2])}" opacity=".6"/>'
    s += '</g>'
put('sci.planet-earth.rocks.L4', 'spot.2', s + rect(150, 262, 500, 44, '#ffffff', 10, 'style="fill-opacity:.85;stroke-width:0"') + T(400, 292, 'white marble with fine grey veins', 's'))

# dry cracked clay in a flowerpot (looking down)
s = rect(-10, -10, 820, 620, '#efe1c2', 0, 'style="stroke-width:0"') + circ(400, 300, 270, '#c9663a') + circ(400, 300, 232, '#9a4a28') + circ(400, 300, 218, '#d8b98a')
s += '<clipPath id="pc"><circle cx="400" cy="300" r="218"/></clipPath><g clip-path="url(#pc)" fill="none" stroke="#6a4a2a" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">'
for d in ('M200,200 L300,260 L350,200 L430,240 L520,170', 'M300,260 L270,350 L340,400', 'M430,240 L450,320 L540,350 L600,300', 'M340,400 L430,440 L420,520', 'M450,320 L430,440', 'M270,350 L190,370', 'M540,350 L560,430', 'M350,200 L340,100', 'M520,170 L560,100', 'M600,300 L650,260'):
    s += f'<path d="{d}"/>'
s += '</g>'
put('sci.planet-earth.structure-of-earth.L5', 'spot.5', s + T(400, 585, 'dry clay in a pot, split into cracks', 's'))

# rack of seed packets
s = rect(-10, -10, 820, 620, '#efe1c2', 0, 'style="stroke-width:0"') + rect(60, 40, 680, 520, WOOD, 6) + rect(75, 55, 650, 490, '#e1b87c', 4)
cols = ['#e8593b', '#f6c744', '#5fae4a', '#4aa3df', '#f28c28', '#8a4fb3', '#e8593b', '#5fae4a']
for r in range(2):
    for c in range(4):
        x, y = 100 + c * 155, 75 + r * 235; col = cols[r * 4 + c]
        s += rect(x, y, 130, 190, col, 4) + P(f'M{x},{y+14} L{x+130},{y+14}', 'none', 'style="stroke-dasharray:6 5;stroke-width:3"')
        s += rect(x + 15, y + 40, 100, 100, '#fff6e0', 4, 'style="stroke-width:3"')
        s += f'<ellipse cx="{x+65}" cy="{y+90}" rx="17" ry="11" fill="#c9955a" stroke="{INK}" stroke-width="3"/>' + f'<ellipse cx="{x+50}" cy="{y+108}" rx="12" ry="8" fill="#c9955a" stroke="{INK}" stroke-width="3"/>'
    s += rect(75, 75 + r * 235 + 190, 650, 12, WOOD, 2)
put('sci.seeds-and-life-cycles.seeds-and-germination.L3', 'spot.5', s)

# weathered stone step with a green patch
s = rect(-10, -10, 820, 620, '#cfc9b8', 0, 'style="stroke-width:0"') + P('M60,250 L740,250 L740,380 L60,380Z', '#b9b4a6') + P('M20,380 L780,380 L780,560 L20,560Z', '#a8a396')
s += P('M60,250 L100,170 L700,170 L740,250Z', '#cfcabb') + ln(60, 250, 740, 250, 5)
s += P('M300,330 C290,300 340,270 400,280 C470,265 520,300 510,335 C520,360 470,372 420,366 C370,378 310,365 300,330Z', '#6fae4a')
s += ''.join(ln(x, y, x + dx, y + dy, 3, '#8a8578') for x, y, dx, dy in ((150, 300, 60, 8), (560, 330, 80, -14), (200, 440, 90, 6), (620, 470, 70, -10), (400, 470, 50, 12)))
put('sci.sky.other-worlds.L5', 'spot.1', s + T(400, 595, 'a green patch growing on an old stone step', 's'))

# a bright red star low above rooftops
s = '<defs><linearGradient id="nt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f2a5c"/><stop offset=".7" stop-color="#4a4a8a"/><stop offset="1" stop-color="#d98a6a"/></linearGradient></defs>' + rect(-10, -10, 820, 620, 'url(#nt)', 0, 'style="stroke-width:0"')
rn = random.Random(8)
s += ''.join(f'<circle cx="{rn.randint(10, 790)}" cy="{rn.randint(10, 330)}" r="{rn.choice([1.5, 2, 2.5])}" fill="#fff6e0"/>' for _ in range(40))
def star(x, y, r, col):
    pts_ = ' '.join(f'{x + (r if k % 2 == 0 else r * .28) * math.cos(math.pi / 2 + k * math.pi / 4):.1f},{y - (r if k % 2 == 0 else r * .28) * math.sin(math.pi / 2 + k * math.pi / 4):.1f}' for k in range(8))
    return f'<circle cx="{x}" cy="{y}" r="{r*1.7}" fill="{col}" opacity=".25"/><polygon points="{pts_}" fill="{col}"/>'
s += star(430, 330, 34, '#ff5a4a')
roofs = [(0, 450, 150, 90), (150, 470, 120, 70), (270, 430, 170, 110), (440, 460, 130, 80), (570, 420, 120, 120), (690, 455, 120, 85)]
for x, y, w, h in roofs: s += rect(x, y, w, 200, '#15182e', 0, 'style="stroke:#0c0e1c;stroke-width:3"') + ''.join(rect(x + 14 + k * 36, y + 24, 16, 20, '#f6c744', 0, 'style="stroke-width:0"') for k in range(max(1, (w - 20) // 36)) if (k + x) % 3 != 0)
s += rect(-10, 560, 820, 60, '#15182e', 0, 'style="stroke-width:0"') + rect(100, 400, 40, 70, '#15182e', 0, 'style="stroke:#0c0e1c;stroke-width:3"')
put('sci.story-of-universe.galaxies.L3', 'spot.2', s + T(400, 590, 'a bright red star low over the rooftops', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#15182e"'))

# two keys with different teeth
def key(x, y, teeth, col):
    s = f'<g transform="translate({x} {y})">' + P('M0,-60 a60,60 0 1 1 0,120 a60,60 0 1 1 0,-120Z', col) + circ(0, 0, 18, '#fff6e0').replace('class="o"', 'class="o"')
    s += rect(60, -14, 330, 28, col, 4)
    px = 380
    d = 'M340,14'
    s += P('M350,14 L350,' + str(14 + 0) + 'Z', col)
    # teeth: bars hanging below the shaft
    for i, hh in enumerate(teeth): s += rect(110 + i * 38, 14, 28, hh, col, 3)
    return s + '</g>'
s = rect(-10, -10, 820, 620, '#efe1c2', 0, 'style="stroke-width:0"') + key(90, 190, [20, 45, 28, 60, 35, 50], '#d9b64a') + key(90, 410, [55, 25, 58, 20, 48, 30], '#aab4c0')
put('sci.genetics.reading-genomes.L4', 'spot.3', s + T(480, 120, 'same shape, different teeth', 't') + T(480, 560, 'a different cut opens a different lock', 's'))

# water beads rolling off a large green leaf
s = rect(-10, -10, 820, 620, '#efe1c2', 0, 'style="stroke-width:0"')
s += P('M120,330 C140,160 360,90 560,120 C690,140 730,230 660,330 C600,430 420,500 280,470 C180,450 110,400 120,330Z', '#4fa04a') + P('M140,340 C260,300 420,250 660,200', 'none', 'style="stroke:#2f7a35;stroke-width:6"')
s += ''.join(ln(x, y, x + dx, y + dy, 3, '#2f7a35') for x, y, dx, dy in ((300, 300, 60, 120), (300, 300, 20, -110), (430, 260, 70, 90), (430, 260, 40, -110), (550, 225, 50, 70), (550, 225, 10, -80)))
s += P('M120,330 L60,380', 'none', 'style="stroke:#7a5a30;stroke-width:10"')
def bead(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#cfeefc" stroke="{INK}" stroke-width="3"/><circle cx="{x-r*.35}" cy="{y-r*.35}" r="{r*.28}" fill="#fff"/>'
s += ''.join(bead(x, y, r) for x, y, r in ((250, 360, 16), (350, 400, 22), (470, 330, 14), (520, 400, 18), (610, 280, 20), (420, 170, 12), (330, 230, 14)))
put('sci.plants.inside-plants.L4', 'spot.4', s + T(400, 590, 'water in round beads that roll off a leaf', 's'))

# a vegetable cart with tomatoes and brinjals
def tomato(x, y, r=26): return circ(x, y, r, '#e8402f') + P(f'M{x-10},{y-r+3} L{x},{y-r-4} L{x+10},{y-r+3} L{x+4},{y-r+8} L{x},{y-r+4} L{x-4},{y-r+8}Z', '#4a9a3a', 'style="stroke-width:2.5"')
def brin(x, y): return P(f'M{x-14},{y-22} C{x-28},{y} {x-14},{y+34} {x+6},{y+30} C{x+26},{y+24} {x+22},{y-8} {x+14},{y-22}Z', '#5a2a6e') + P(f'M{x-16},{y-22} L{x+16},{y-22} L{x+8},{y-14} L{x},{y-20} L{x-8},{y-14}Z', '#4a9a3a', 'style="stroke-width:2.5"')
s = rect(-10, 500, 820, 120, '#cfc9b8', 0, 'style="stroke-width:0"') + ln(-10, 500, 810, 500, 4)
s += rect(100, 330, 600, 40, '#c97a4a', 4) + P('M100,330 L130,250 L670,250 L700,330Z', '#e1b87c') + ''.join(ln(x, 250, x - 4 + (x - 400) * .05, 330, 3) for x in range(190, 650, 80))
s += rect(120, 370, 560, 22, '#b9703f', 4) + circ(220, 470, 52, '#8c93a6') + circ(220, 470, 14, '#e4eaf0') + circ(580, 470, 52, '#8c93a6') + circ(580, 470, 14, '#e4eaf0')
s += P('M700,330 L790,330', 'none', 'style="stroke:#7a5a30;stroke-width:12"') + ln(120, 392, 120, 440, 8) + ln(680, 392, 680, 440, 8)
s += ''.join(tomato(x, y) for x, y in ((160, 265), (210, 255), (262, 262), (186, 225), (236, 222), (210, 190))) 
s += ''.join(brin(x, y) for x, y in ((440, 268), (490, 262), (540, 268), (590, 262), (465, 236), (515, 230), (565, 236), (490, 202)))
s += T(210, 130, 'tomatoes', 't') + T(515, 130, 'brinjals', 't') + T(400, 580, 'two vegetables, two shapes, on one cart', 's')
put('sci.seeds-and-life-cycles.plant-life-cycle.L3', 'spot.1', s)

# a shuttlecock flying nose-first over a net
s = rect(-10, -10, 820, 620, '#cfe9f7', 0, 'style="stroke-width:0"') + rect(-10, 470, 820, 150, '#6fb04a', 0) 
s += rect(150, 300, 10, 180, '#8c93a6', 3) + rect(640, 300, 10, 180, '#8c93a6', 3) + rect(150, 300, 500, 90, '#fffdf3', 0, 'style="fill-opacity:.4;stroke-width:4"')
s += ''.join(ln(x, 300, x, 390, 1.5, '#555d70') for x in range(170, 640, 18)) + ''.join(ln(155, y, 645, y, 1.5, '#555d70') for y in range(318, 390, 18))
s += rect(150, 292, 500, 12, '#fffdf3', 4)
# shuttlecock, nose (cork) leading toward lower right, rotated
sh = (P('M-10,0 C-10,-30 -30,-70 -48,-96 L48,-96 C30,-70 10,-30 10,0Z', '#fffdf3') + ''.join(ln(-9 + k * 6, -2, -46 + k * 15.3, -94, 2, '#aab4c0') for k in range(7))
      + P('M-48,-96 Q0,-110 48,-96', 'none', 'style="stroke-width:5"') + P('M-12,0 C-12,-16 12,-16 12,0 C12,16 -12,16 -12,0Z', '#e8a77a'))
s += '<g transform="translate(440 190) rotate(-80) scale(1.5)">' + sh + '</g>'
s += ln(60, 110, 210, 140, 4, '#fff', 'stroke-dasharray="10 10"')
put('sci.forces.flight.L3', 'spot.7', s + T(400, 570, 'the heavy cork end flies first', 's'))

# a round dent in sand with a ball beside it
s = rect(-10, -10, 820, 620, '#cfe9f7', 0, 'style="stroke-width:0"') + rect(-10, 260, 820, 360, '#ecd9a0', 0) + ln(-10, 260, 810, 260, 4)
rn = random.Random(2)
s += ''.join(f'<circle cx="{rn.randint(10, 790)}" cy="{rn.randint(280, 590)}" r="2" fill="#cfb774"/>' for _ in range(90))
s += f'<ellipse cx="300" cy="430" rx="190" ry="90" fill="#cfb774" stroke="{INK}" stroke-width="4"/><ellipse cx="300" cy="446" rx="150" ry="62" fill="#b79b58"/><ellipse cx="300" cy="460" rx="95" ry="36" fill="#a58a4c"/>'
s += circ(590, 400, 62, '#e8593b') + f'<path d="M560,360 q30,-20 60,0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".7"/>' + f'<ellipse cx="590" cy="470" rx="62" ry="10" fill="#7a6a40" opacity=".4"/>'
put('sci.sky.moons-asteroids-comets.L5', 'spot.6', s + T(300, 560, 'a round dent', 's') + T(590, 560, 'a ball', 's'))

# a steel bridge frame with triangles shaded
s = rect(-10, -10, 820, 620, '#cfe9f7', 0, 'style="stroke-width:0"') + rect(-10, 470, 820, 150, '#8cc3e0', 0) + ln(-10, 470, 810, 470, 4)
xs = [100 + i * 100 for i in range(7)]
for i in range(6):
    x0, x1 = xs[i], xs[i + 1]
    up = i % 2 == 0
    tri = [(x0, 380), (x1, 380), ((x0 + x1) / 2, 240)] if up else [(x0, 240), (x1, 240), ((x0 + x1) / 2, 380)]
    s += poly(tri, '#ffd77a') if False else f'<polygon points="{" ".join(f"{a},{b}" for a, b in tri)}" fill="#ffd77a" fill-opacity=".8" stroke="none"/>'
s += rect(100, 380, 600, 14, '#6a7488', 3) + rect(100, 226, 600, 14, '#6a7488', 3)
for i in range(6):
    x0, x1 = xs[i], xs[i + 1]
    if i % 2 == 0: s += ln(x0, 380, (x0 + x1) / 2, 240, 9, '#6a7488') + ln(x1, 380, (x0 + x1) / 2, 240, 9, '#6a7488')
    else: s += ln(x0, 240, (x0 + x1) / 2, 380, 9, '#6a7488') + ln(x1, 240, (x0 + x1) / 2, 380, 9, '#6a7488')
s += ''.join(circ(x, 387, 8, '#aab4c0') + circ(x, 233, 8, '#aab4c0') for x in xs)
s += rect(60, 394, 80, 76, '#aab4c0', 4) + rect(660, 394, 80, 76, '#aab4c0', 4)
put('sci.forces.direction-and-size.L5', 'spot.3', s + T(400, 190, 'a steel frame made of triangles', 't') + T(400, 570, 'a triangle keeps its shape when pushed', 's'))

# a bowl of risen batter with bubbles on top
s = rect(-10, 470, 820, 150, WOOD2) + ln(-10, 470, 810, 470, 4)
s += P('M110,300 L690,300 C690,420 600,480 400,480 C200,480 110,420 110,300Z', '#e8e0d0') + P('M110,300 C110,250 250,230 400,230 C550,230 690,250 690,300 C690,330 550,350 400,350 C250,350 110,330 110,300Z', '#f3ead2')
s += P('M110,300 C110,250 250,230 400,230 C550,230 690,250 690,300', 'none')
rn = random.Random(6)
for _ in range(34):
    x, y, r = rn.randint(160, 640), rn.randint(262, 330), rn.choice([6, 9, 12, 15, 8])
    if ((x - 400) / 280) ** 2 + ((y - 292) / 52) ** 2 < 1: s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fbf6e6" stroke="#b8a77a" stroke-width="3"/>' + f'<circle cx="{x-r*.3}" cy="{y-r*.3}" r="{r*.25}" fill="#fff"/>'
put('sci.life-chemistry.molecules-of-life.L5', 'spot.4', s + T(400, 560, 'batter after rising: bubbles all over the top', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

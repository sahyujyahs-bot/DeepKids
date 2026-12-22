"""Code-drawn set-up and spot pictures (batch h623): single objects, tables, simple set-ups.
python3 app/build/drawings_py/map_h623.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK, el, circ, poly, line, dot, ant

W, CREAM, BROWN, WOOD, TAN = '#ffffff', '#fff6e0', '#a0693a', '#d9a86c', '#e3d3a0'
GREEN, RED, YEL, ORG, BLUE, GREY = '#5fae4a', '#e8593b', '#f6c744', '#f28c28', '#4aa3df', '#c9ccd6'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def R(x, y, w, h, f, rx=0, sw=None):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"' + (f' style="stroke-width:{sw}"' if sw else '') + '/>'
def L(x1, y1, x2, y2, w=4, col=INK, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def P(d, f='none', w=4, col=INK, extra=''):
    return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def AR(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); n = 14
    h = [(x2, y2), (x2 - n * math.cos(a - .45), y2 - n * math.sin(a - .45)), (x2 - n * math.cos(a + .45), y2 - n * math.sin(a + .45))]
    return L(x1, y1, x2 - 8 * math.cos(a), y2 - 8 * math.sin(a), w, col) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return T(400, 44, s, 't')
def table(x, y, cw, rh, cols, rows, head=None, fill=W):
    s = ''
    for r in range(rows + 1):
        for c in range(cols):
            s += R(x + c * cw, y + r * rh, cw, rh, '#f3e2b8' if r == 0 else fill, 0, 3)
    return s
def sheet(x, y, w, h): return R(x + 8, y + 8, w, h, '#d8c9a0', 4, 3) + R(x, y, w, h, W, 4)

# ---------- habitats L4 setup.a2.1: three circles, island + barrier
b = sheet(60, 80, 680, 470)
for i, cx in enumerate((190, 400, 610)):
    b += circ(cx, 250, 80, '#e9f4d8') + T(cx, 255, 'Island', 's')
    b += T(cx, 400, 'Barrier:', 's') + L(cx - 70, 440, cx + 70, 440, 3) + L(cx - 70, 485, cx + 70, 485, 3)
    b += T(cx, 370, f'Page {i+1}' if False else '', 's')
put('sci.habitats.where-life-lives.L4', 'setup.a2.1', b + title('One island, one barrier each'))

# ---------- disease L4 setup.p1.1: tally table 8 rows x 3 cols
b = sheet(80, 70, 640, 500)
x0, y0, cw, rh = 130, 110, 180, 48
for r in range(9):
    for c in range(3):
        b += f'<rect x="{x0+c*cw}" y="{y0+r*rh}" width="{cw}" height="{rh}" fill="{"#f3e2b8" if r==0 else "none"}" stroke="{INK}" stroke-width="3"/>'
for c, n in enumerate(('Evening', 'Morning', 'Meal')): b += T(x0 + c * cw + cw / 2, y0 + 33, n, 's')
put('sci.health.how-diseases-spread.L4', 'setup.p1.1', b + T(400, 596, 'Eight rows and three columns, ready for tally marks', 's'))

# ---------- sleep L5 a3.0: 24h clock
cx, cy, r = 400, 320, 200
b = circ(cx, cy, r, W)
for h in range(24):
    a = math.radians(h * 15 - 90); big = h % 6 == 0
    b += L(cx + (r - (26 if big else 14)) * math.cos(a), cy + (r - (26 if big else 14)) * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a), 5 if big else 3)
for h, n in ((0, 'Midnight'), (6, '6'), (12, 'Noon'), (18, '18')):
    a = math.radians(h * 15 - 90); b += T(cx + (r - 58) * math.cos(a), cy + (r - 58) * math.sin(a) + 8, n, 's')
b += circ(cx, cy, 8, INK)
put('sci.health.sleep.L5', 'setup.a3.0', sheet(120, 90, 560, 500).replace('fill="#ffffff"', 'fill="#ffffff"') + b + title('A page clock of 24 hours') + T(400, 330 + 0, '', 's'))

# ---------- asking-questions L4 spot.6: newspaper weather page
b = R(70, 70, 660, 500, '#efe8d6', 4) + T(400, 118, 'WEATHER', 't')
b += L(100, 135, 700, 135, 4)
b += R(100, 160, 300, 170, '#cfe8f6', 6) + T(250, 195, 'Forecast', 't') + el(200, 265, 36, 22, W) + el(235, 250, 30, 22, W) + el(270, 268, 30, 18, W)
b += R(420, 160, 280, 170, '#f6e7b0', 6) + T(560, 195, 'What happened', 't') + L(450, 250, 670, 250, 3) + L(450, 285, 670, 285, 3)
for yy in (365, 395, 425, 455, 485, 515, 545):
    b += L(100, yy, 400 if yy < 530 else 300, yy, 6, '#b9b4a6') + L(430, yy, 700, yy, 6, '#b9b4a6')
put('sci.how-we-know.asking-questions.L4', 'spot.6', b)

# ---------- fair-tests L5 spot.5: same graph short and tall
vals = [0.5, 1.6, 2.2, 3.4, 3.9, 5.0]
def graph(x, y, w, h):
    s = R(x, y, w, h, W, 0, 3) + L(x + 18, y + h - 18, x + w - 10, y + h - 18, 4) + L(x + 18, y + 10, x + 18, y + h - 18, 4)
    ps = [(x + 18 + (w - 40) * i / 5, y + h - 18 - (h - 40) * v / 5.4) for i, v in enumerate(vals)]
    s += f'<polyline points="{" ".join(f"{a:.0f},{b_:.0f}" for a, b_ in ps)}" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round"/>'
    for a, b_ in ps: s += circ(a, b_, 6, YEL)
    return s
b = graph(60, 330, 320, 130) + graph(450, 110, 260, 400) + T(220, 500, 'Short and wide', 's') + T(580, 552, 'Tall and narrow', 's')
put('sci.how-we-know.fair-tests.L5', 'spot.5', b + title('The same numbers, drawn twice') + T(400, 585, 'Same six points in both', 's'))

# ---------- measuring L4 a2.2: tape across table width
b = R(60, 250, 680, 36, WOOD, 4) + R(90, 286, 24, 230, '#b4824a', 3) + R(686, 286, 24, 230, '#b4824a', 3)
b += R(80, 190, 640, 52, '#f6d94a', 3)
for i in range(0, 161):
    x = 80 + i * 4
    if x > 718: break
    ln = 30 if i % 10 == 0 else 18 if i % 5 == 0 else 10
    b += L(x, 190, x, 190 + ln, 2)
for i in range(0, 17, 2):
    x = 80 + i * 40
    if x < 700: b += T(x + 2, 232, str(i * 10 // 10 * 1), 's') if False else ''
b += L(680, 160, 680, 290, 4, RED, '8 6') + T(640, 140, 'read the number here', 's')
b += T(400, 560, 'Tape stretched across the table, edge to edge', 's')
put('sci.how-we-know.measuring-things.L4', 'setup.a2.2', b + title('Measure the table\'s width'))

# ---------- questioning-evidence L4 spot.7: mangoes on top, spotted underneath
def mango(x, y, s=1, f='#f6b73c', spot=False, rot=0):
    g = el(0, 0, 44, 32, f, -25)
    g += f'<path d="M-20,-22 Q-4,-34 8,-24" fill="none" stroke="#fff6e0" stroke-width="5" stroke-linecap="round" opacity=".7"/>' if not spot else ''
    if spot:
        for dx, dy in ((-14, -4), (8, 10), (14, -12), (-4, 14)): g += circ(dx, dy, 5, '#5b3a22')
    g += el(18, -22, 8, 4, GREEN, -40)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{g}</g>'
b = P('M120,360 L680,360 L640,540 L160,540Z', '#c9954f', 5)
for k in range(5): b += L(200 + k * 90, 365, 190 + k * 80, 535, 3, '#a57535')
b += mango(190, 340) + mango(270, 320, 1, '#f2a22e') + mango(350, 335) + mango(430, 315, 1, '#f6b73c') + mango(510, 335, 1, '#f2a22e') + mango(590, 322)
b += mango(250, 405, .8, '#d9a23a', True) + mango(400, 420, .8, '#d9a23a', True) + mango(540, 405, .8, '#d9a23a', True)
b += P('M120,360 L680,360', 'none', 6)
b += R(150, 120, 500, 40, 'none', 0, 0).replace('<rect', '<rect style="display:none"')
b += T(400, 90, 'Shining mangoes on top', 't') + T(400, 590, 'Cut-away: spotted ones lie hidden below', 's')
put('sci.how-we-know.questioning-evidence.L4', 'spot.7', b)

# ---------- invisible-light ch1.0: phone propped, tall book between phone and remote
b = R(40, 470, 720, 40, WOOD, 4)
b += R(110, 400, 120, 70, '#7a9fd0', 3) + R(110, 372, 120, 28, '#d0715e', 3) + R(110, 346, 120, 26, '#7bbf4e', 3)
b += P('M165,346 L215,196 L260,206 L215,346Z', '#2b3555', 5)
b += P('M178,336 L212,222 L246,229 L214,338Z', '#7fd3ff', 3)
b += circ(220, 214, 4, W)
b += R(430, 300, 70, 170, '#b9774e', 4) + R(445, 320, 40, 12, '#e8e0c0', 2) + R(445, 345, 40, 12, '#e8e0c0', 2)
b += T(465, 288, 'Tall book', 's')
b += R(610, 430, 130, 40, '#444a5f', 6) + circ(630, 450, 6, RED) + circ(668, 450, 6, '#e8e0c0') + circ(696, 450, 6, '#e8e0c0')
b += AR(280, 440, 600, 440, '#8a4fb3', 4) if False else ''
b += T(175, 335, '', 's') + T(175, 540, 'Phone', 's') + T(675, 540, 'Remote', 's')
put('sci.light.invisible-light.L4', 'setup.ch1.0', b + title('Phone, tall book, remote'))

# ---------- light-in-space spot.5: torch on ceiling spot in dark room
b = R(0, 0, 800, 600, '#1d2548', 0, 0) + P('M60,60 L740,60 L740,420 L60,420Z', '#2a3363', 4, '#0d1230') + P('M0,0 L60,60 M800,0 L740,60 M0,600 L60,420 M800,600 L740,420', 'none', 4, '#0d1230')
b += P('M60,420 L740,420 L800,600 L0,600Z', '#18204a', 4, '#0d1230')
b += f'<ellipse cx="400" cy="75" rx="150" ry="24" fill="#f6e7a0" opacity=".25"/><ellipse cx="400" cy="75" rx="70" ry="12" fill="#fff3b0" opacity=".7"/><ellipse cx="400" cy="75" rx="26" ry="5" fill="#ffffff"/>'
b += P('M300,500 L400,80 L500,500Z', '#fff3b0', 0, '#fff3b0', 'opacity=".25"')
b += R(340, 480, 120, 36, '#6b6f80', 8, 4) + R(455, 486, 40, 24, '#f6c744', 4, 4) + R(300, 490, 44, 16, '#555a70', 4, 3)
b += T(400, 580, 'A torch points up: a bright spot on the ceiling', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1d2548"')
put('sci.light.light-in-space.L4', 'spot.5', b)

# ---------- light-in-space a1.1: dark room, phone glowing
b = R(0, 0, 800, 600, '#12183a', 0, 0) + R(0, 430, 800, 170, '#1a2150', 0, 0)
b += f'<ellipse cx="400" cy="420" rx="320" ry="170" fill="#9fd0ff" opacity=".12"/><ellipse cx="400" cy="420" rx="180" ry="90" fill="#9fd0ff" opacity=".18"/>'
b += R(340, 360, 120, 190, '#0d1230', 14, 4).replace('stroke-width:4', '') 
b += R(350, 372, 100, 166, '#bfe6ff', 8, 3)
b += R(80, 380, 100, 130, '#222a55', 6, 3) + R(620, 330, 110, 180, '#222a55', 6, 3) + circ(590, 490, 36, '#222a55')
b += L(80, 470, 180, 470, 2, '#2d3770') + L(80, 440, 180, 440, 2, '#2d3770')
put('sci.light.light-in-space.L4', 'setup.a1.1', b + T(400, 90, 'Only the phone screen glows', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#12183a"'))

# ---------- reflection p1.2: kaleidoscope view, six-sided flower of beads
cols = ['#e8593b', '#f6c744', '#4aa3df', '#8a4fb3', '#5fae4a', '#f28c28', '#e86fa0']
b = circ(400, 320, 230, '#2b3555')
rn = random.Random(4)
seg = []
for _ in range(12):
    r = rn.uniform(30, 200); a = rn.uniform(0, 60); seg.append((r, a, rn.choice(cols), rn.uniform(10, 22)))
for k in range(6):
    for r, a, c, s_ in seg:
        ang = math.radians(k * 60 + (a if k % 2 == 0 else 60 - a))
        b += circ(400 + r * math.cos(ang), 320 + r * math.sin(ang), s_, c)
for k in range(6):
    a = math.radians(k * 60); b += L(400, 320, 400 + 230 * math.cos(a), 320 + 230 * math.sin(a), 3, '#fff6e0')
b += circ(400, 320, 230, 'none')
put('sci.light.reflection.L3', 'setup.p1.2', b + title('Looking into the kaleidoscope') + T(400, 580, 'Six mirrored wedges make one flower', 's'))

# ---------- transparent-opaque L3 spot.8: kite glowing, sticks dark
b = R(0, 0, 800, 600, '#9fd4f0', 0, 0) + el(150, 480, 120, 40, '#dff1fa') + el(640, 150, 90, 28, '#dff1fa') + el(590, 130, 60, 26, '#dff1fa')
b += P('M400,100 L560,300 L400,520 L240,300Z', '#ff9a2e', 5)
b += L(400, 100, 400, 520, 7) + L(240, 300, 560, 300, 7)
b += P('M400,520 Q360,580 330,600', 'none', 3)
b += poly([(400, 520), (370, 540), (385, 560)], '#e8593b').replace('class="o"', 'class="o" style="stroke-width:3"') if False else ''
b += f'<polygon points="400,100 560,300 400,520 240,300" fill="#ffc470" opacity=".35"/>' + L(400, 100, 400, 520, 7) + L(240, 300, 560, 300, 7)
put('sci.light.transparent-opaque.L3', 'spot.8', b + title('A kite against the sky: sticks stay dark'))

# ---------- transparent-opaque L4 spot.3: wet and dry patch
b = R(0, 90, 800, 510, '#c9c3b4', 0, 0)
for x in range(0, 800, 160): b += L(x, 90, x, 600, 3, '#a8a290')
for y in range(90, 600, 130): b += L(0, y, 800, y, 3, '#a8a290')
b += P('M60,300 C50,230 180,200 260,230 C350,250 380,330 330,390 C280,450 120,440 70,380Z', '#7f7a72', 4)
b += P('M60,300 C50,230 180,200 260,230 C350,250 380,330 330,390 C280,450 120,440 70,380Z', 'none', 4)
b += T(200, 330, 'Wet', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#4a463e"') + T(560, 330, 'Dry', 't')
b += P('M60,300 C50,230 180,200 260,230 C350,250 380,330 330,390 C280,450 120,440 70,380Z', 'none', 0)
put('sci.light.transparent-opaque.L4', 'spot.3', b + title('Pavement after a little rain') + T(400, 575, 'The wet patch looks darker than the dry one', 's'))

# ---------- magnets spot.5: flour mill chute with magnet bar
b = R(0, 0, 800, 600, CREAM, 0, 0)
b += P('M250,90 L550,90 L470,260 L330,260Z', '#9aa3b8', 5) + P('M330,260 L470,260 L470,500 L330,500Z', '#b6bdcf', 5)
b += R(300, 270, 200, 40, '#e8593b', 4) + R(300, 270, 100, 40, '#4a6fd0', 4)
b += T(350, 298, 'N', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#4a6fd0"') + T(450, 298, 'S', 's')
rn = random.Random(2)
for _ in range(16): b += circ(rn.uniform(312, 488), rn.uniform(316, 332), rn.uniform(2.5, 4), '#3b3b3b')
b += f'<g opacity=".9">' + ''.join(el(rn.uniform(350, 450), rn.uniform(110, 230), 6, 4, '#fff', rn.uniform(0, 90)) for _ in range(40)) + '</g>'
b += AR(400, 140, 400, 250, INK, 4) if False else ''
b += T(560, 300, 'Magnet bar', 's', 'start') + L(555, 296, 505, 292, 3) + T(500, 440, '', 's')
b += T(160, 400, 'Iron bits', 's') + L(215, 395, 320, 330, 3)
b += T(400, 560, 'Flour pours down the chute and over the magnet', 's')
put('sci.magnets.poles.L5', 'spot.5', b + title('A magnet across a mill chute'))

# ---------- biomimicry ch1.0: card stool rocking, folded paper under a leg
b = R(40, 440, 720, 40, WOOD, 4)
b += P('M250,300 L560,300 L580,330 L270,330Z', '#e6d3a8', 4)
for x1, x2 in ((290, 282), (540, 548)): b += R(x1 - 10, 330, 20, 110, '#e6d3a8', 2, 4)
b += R(335, 330, 18, 110, '#e6d3a8', 2, 4) + R(480, 330, 18, 110, '#e6d3a8', 2, 4)
b += R(255, 410, 40, 30, '#e8593b', 2, 4)
b += T(275, 520, 'Folded paper', 's') + L(275, 495, 275, 445, 3)
b += P('M600,310 Q640,290 660,260', 'none', 4) + AR(640, 275, 665, 255) if False else ''
b += T(400, 250, 'Rocks on the table', 's') + AR(380, 268, 300, 285) + AR(420, 268, 500, 285)
put('sci.making-things.biomimicry.L5', 'setup.ch1.0', b + title('A four-legged stool that rocks'))

# ---------- houses L3 spot.5: shelf bracket with triangle
b = R(0, 0, 800, 600, '#cfe3e8', 0, 0)
for x in range(0, 800, 100):
    for y in range(0, 600, 100): b += R(x, y, 100, 100, '#dcecef', 0, 3)
b += R(250, 160, 400, 28, WOOD, 3)
b += P('M270,188 L270,440 L520,188', '#8c93a6', 0)
b += P('M270,188 L270,440 L520,188Z', '#9aa3b8', 6)
b += P('M300,188 L300,395 L478,188Z', '#cfe3e8', 4)
b += circ(285, 250, 7, '#5b6070') + circ(285, 380, 7, '#5b6070')
b += P('M270,188 L270,440 L520,188Z', 'none', 5, RED, 'stroke-dasharray="14 9" transform="translate(0 0)"')
b += T(560, 330, 'A triangle', 't', 'start') + T(560, 365, 'holds the shelf', 's', 'start')
b += T(400, 580, 'Metal bracket on a tiled wall', 's')
put('sci.making-things.houses-and-shelter.L3', 'spot.5', b)

# ---------- properties spot.2: torn cardboard corrugated
b = R(0, 0, 800, 600, CREAM, 0, 0)
b += P('M120,200 L680,200 L680,230 L120,230Z', '#c98d4e', 4) + P('M120,370 L680,370 L680,400 L120,400Z', '#c98d4e', 4)
wave = 'M120,230 '
for i in range(14): wave += f'Q{120+i*40+20},{140 if False else 235} {120+(i+1)*40},230 '
w = 'M120,232 ' + ' '.join(f'L{120+i*5},{300-68*math.cos(i*5*math.pi/40)}' for i in range(1,113))
b += f'<path d="{w}" fill="none" stroke="#b07a3e" stroke-width="14" stroke-linecap="round"/><path d="{w}" fill="none" stroke="{INK}" stroke-width="3"/>'
b += P('M120,200 L120,400', 'none', 0)
b += T(400, 170, 'Flat layer', 's') + T(400, 450, 'Flat layer', 's') + T(400, 520, 'Wavy layer in between', 's')
put('sci.materials.properties.L4', 'spot.2', b + title('Torn edge of a cardboard box'))

# ---------- separating-mixtures p2.1: tally chart 3 col 7 rows
b = sheet(80, 70, 640, 500)
x0, y0, cw, rh = 130, 110, 180, 54
for r in range(8):
    for c in range(3): b += f'<rect x="{x0+c*cw}" y="{y0+r*rh}" width="{cw}" height="{rh}" fill="{"#f3e2b8" if r==0 else "none"}" stroke="{INK}" stroke-width="3"/>'
rn = random.Random(9)
for r in range(1, 8):
    for c in range(3):
        n = rn.randint(1, 7); x = x0 + c * cw + 20
        for k in range(n):
            if k % 5 == 4: b += L(x - 40, y0 + r * rh + 40, x - 4, y0 + r * rh + 14, 3.5); continue
            b += L(x, y0 + r * rh + 12, x, y0 + r * rh + 42, 3.5); x += 12
            if k % 5 == 3: x += 6
put('sci.materials.separating-mixtures.L4', 'setup.p2.1', b + T(400, 596, 'Seven rows and three columns of tally marks', 's'))

# ---------- sorting-materials spot.4: coins smallest to largest
b = R(30, 330, 740, 40, WOOD, 4) + R(60, 370, 24, 190, '#b4824a', 3) + R(716, 370, 24, 190, '#b4824a', 3)
cc = ['#d8d8d8', '#e0b24a', '#cfcfcf', '#e8c060', '#bdbdbd']
rr = [26, 34, 42, 52, 64]; x = 80
for r_, c in zip(rr, cc):
    x += r_ + 12; b += circ(x, 330 - r_, r_, c) + circ(x, 330 - r_, r_ - 8, 'none'); x += r_ + 12
b += AR(100, 440, 700, 440, INK, 4) + T(120, 480, 'smallest', 's', 'start') + T(700, 480, 'largest', 's', 'end')
put('sci.materials.sorting-materials.L4', 'spot.4', b + title('Coins in a line, small to large'))

# ---------- testing-materials spot.7: four cups A B C D on tray, slips
b = P('M80,330 L720,330 L690,500 L110,500Z', '#b9bfcf', 5)
for i, (n, c) in enumerate(zip('ABCD', ('#f6c744', '#e8593b', '#5fae4a', '#4aa3df'))):
    x = 190 + i * 140
    b += P(f'M{x-45},230 L{x+45},230 L{x+34},350 L{x-34},350Z', W, 4) + P(f'M{x-42},255 L{x+42},255 L{x+34},350 L{x-34},350Z', c, 3)
    b += T(x, 430, n, 't')
for i in range(4): b += R(130 + i * 140, 520, 80, 40, '#fffdf0', 2, 3) + L(142 + i * 140, 536, 198 + i * 140, 536, 2) + L(142 + i * 140, 548, 180 + i * 140, 548, 2)
put('sci.materials.testing-materials.L4', 'spot.7', b + title('Four cups on a tray') + T(400, 590, 'A slip for each cup', 's'))

# ---------- ramp beside steps at a metro entrance
b = R(0, 0, 800, 600, '#d6e4ee', 0, 0) + R(0, 470, 800, 130, '#c9c3b4', 0, 0)
b += P('M80,470 L80,330 L330,330 L330,470Z', '#e8d9b8', 5)
for i in range(5): b += R(430 + 0, 470 - 28 * (i + 1) + 0, 270 - i * 54, 28, '#d9d3c2', 0, 4).replace('x="430"', f'x="{430}"')
b += P('M80,470 L330,330', 'none', 0)
b += P('M80,470 L400,470 L400,330 Z', 'none', 0)
b += P('M60,470 L380,330 L380,470Z', '#e3dcc6', 5) if False else ''
# ramp: left, triangle rising to the right; steps: right, rising to the left
b = R(0, 0, 800, 600, '#d6e4ee', 0, 0) + R(0, 470, 800, 130, '#c9c3b4', 0, 0)
b += P('M70,470 L380,330 L380,470Z', '#e3dcc6', 5)
b += P('M70,448 L380,308 M380,308 L380,330', 'none', 5, '#4a6fd0') + P('M70,448 L70,470', 'none', 5, '#4a6fd0')
for xx in (150, 230, 310): b += L(xx, 448 - (xx - 70) * 140 / 310, xx, 470 - (xx - 70) * 140 / 310 + 20, 4, '#4a6fd0')
for i in range(4): b += R(420 + i * 0, 470 - 35 * (i + 1), 0, 0, 'none')
for i in range(4):
    b += R(420 + i * 62, 470 - 35 * (i + 1), 740 - 420 - i * 62 + 0 if False else 320 - i * 62, 35, '#d9d3c2', 0, 4)
b += T(225, 520, 'Ramp, with a rail', 's') + T(580, 520, 'Steps', 's')
put('sci.me-and-others.me-and-others.L3', 'spot.2', b + title('Two ways in to the metro'))

# ---------- germs g2.1: situation card turned over: STOP or SPREAD
b = R(150, 100, 500, 400, '#fffdf0', 20) + R(170, 120, 460, 360, 'none', 14, 3)
b += T(400, 190, 'Answer', 't') + L(250, 205, 550, 205, 3)
b += R(220, 250, 160, 80, '#5fae4a', 14) + T(300, 302, 'STOP', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#3f8a3a"')
b += R(420, 250, 160, 80, RED, 14) + T(500, 302, 'SPREAD', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#c04126"')
b += T(400, 385, 'Then say the link', 's') + L(250, 430, 550, 430, 3)
put('sci.microorganisms.germs.L3', 'setup.g2.1', b + title('Turn the card over') + T(400, 560, 'Does it stop germs or spread them? What is the link?', 's'))

# ---------- helpful-microbes spot.3: three ceramic jars with cloth covers
def jar(x, y, c='#d9a86c'):
    s = P(f'M{x-55},{y-80} L{x+55},{y-80} C{x+95},{y-40} {x+95},{y+70} {x+55},{y+110} L{x-55},{y+110} C{x-95},{y+70} {x-95},{y-40} {x-55},{y-80}Z', c, 5)
    s += P(f'M{x-84},{y+20} C{x-60},{y+36} {x+60},{y+36} {x+84},{y+20}', 'none', 5, W)
    s += P(f'M{x-70},{y-82} L{x+70},{y-82} L{x+86},{y-50} L{x-86},{y-50}Z', '#f2d6e0', 4)
    s += P(f'M{x-70},{y-82} Q{x},{y-100} {x+70},{y-82}', '#f2d6e0', 4) + L(x - 76, y - 62, x + 76, y - 62, 3, '#e8a2bc')
    s += P(f'M{x-86},{y-50} Q{x},{y-35} {x+86},{y-50}', 'none', 5, '#c88a9f')
    return s
b = R(0, 0, 800, 600, '#bfe3f5', 0, 0) + circ(690, 120, 50, '#ffd84a') + R(20, 490, 760, 40, '#cfc8b8', 4)
b += jar(180, 390) + jar(400, 390, '#c98a5a') + jar(620, 390)
b += L(60, 120, 320, 120, 0, W) + P('M0,490 L800,490', 'none', 0)
put('sci.microorganisms.helpful-microbes.L5', 'spot.3', b + title('Jars with cloth covers on a sunny ledge'))

# ---------- microbes-everywhere spot.4: glass vase with old flowers and cloudy water
b = R(0, 0, 800, 600, CREAM, 0, 0) + R(100, 520, 600, 30, WOOD, 4)
b += P('M320,260 C250,300 240,420 290,500 L510,500 C560,420 550,300 480,260Z', '#dff1fa', 5)
b += P('M300,330 C290,400 295,450 310,490 L490,490 C505,450 510,400 500,330Z', '#cfd8a8', 0)
b += P('M300,330 C290,400 295,450 310,490 L490,490 C505,450 510,400 500,330Z', '#c9cf9a', 0)
b += R(302, 475, 196, 25, '#4a4a36', 8, 3)
b += P('M320,260 C250,300 240,420 290,500 L510,500 C560,420 550,300 480,260Z', 'none', 5)
for x, y, r in ((340, 410, 5), (420, 370, 4), (460, 440, 6), (380, 450, 4), (350, 360, 3)): b += circ(x, y, r, '#e9efc8')
stems = [(380, 260, 300, 120, '#a8b870'), (400, 262, 400, 90, '#a8b870'), (420, 260, 500, 130, '#a8b870')]
for x1, y1, x2, y2, c in stems: b += P(f'M{x1},{y1+80} L{x2},{y2+60}', 'none', 6, '#8a9a58')
for x, y in ((300, 160), (400, 130), (500, 170)):
    for k in range(5):
        a = math.radians(k * 72); b += el(x + 18 * math.cos(a), y + 18 * math.sin(a), 15, 9, '#b79c76', k * 72)
    b += circ(x, y, 9, '#7a5a3a')
b += P('M370,380 L360,330', 'none', 5, '#8a9a58')
put('sci.microorganisms.microbes-everywhere.L2', 'spot.4', b + title('Old flowers, cloudy water') + T(400, 580, 'A dark film lies at the bottom', 's'))

# ---------- brain-habits spot.0: bare path through grass between two buildings (from above)
b = R(0, 0, 800, 600, '#8fc466', 0, 0)
rn = random.Random(8)
for _ in range(120):
    x, y = rn.uniform(0, 780), rn.uniform(0, 600); b += L(x, y, x + 4, y - 9, 2, '#6aa045')
b += R(40, 80, 250, 150, '#d98c7a', 6) + R(520, 380, 240, 170, '#e8b58f', 6)
d = 'M200,232 C230,300 330,300 400,330 C470,360 500,380 540,420'
b += P(d, 'none', 46, '#d9b98a') + P(d, 'none', 30, '#e8cfa6')
b += T(165, 165, 'Building', 's') + T(640, 470, 'Building', 's') + T(330, 262, 'Bare, worn path', 's', 'start')
put('sci.mind.brain-habits.L4', 'spot.0', b + title('A path made by many feet') + T(400, 585, 'Seen from above (a made-up picture)', 's'))

# ---------- sense-of-self spot.3: hibiscus on sill
b = R(0, 0, 800, 600, '#bfe3f5', 0, 0) + R(0, 470, 800, 130, WOOD, 0, 0) + R(0, 462, 800, 14, '#b4824a', 3)
b += P('M400,470 L400,320', 'none', 10, '#3f8a3a')
for k in range(5):
    a = math.radians(k * 72 - 90); b += el(400 + 80 * math.cos(a), 250 + 80 * math.sin(a), 70, 50, '#e8283b', k * 72 - 90)
b += circ(400, 250, 18, '#b41e2f')
b += P('M400,250 L450,175', 'none', 9, '#e8283b') + P('M400,250 L450,175', 'none', 3, INK)
for dx, dy in ((0, 0), (10, 8), (-10, 8), (14, -4), (-8, -2)): b += circ(452 + dx, 172 + dy, 5, YEL)
b += el(310, 400, 70, 28, '#5fae4a', -25) + el(500, 410, 70, 28, '#5fae4a', 25)
b += T(560, 175, 'yellow pollen', 's', 'start') + T(560, 215, 'long middle part', 's', 'start') + L(555, 180, 470, 176, 3) + L(555, 220, 425, 215, 3)
put('sci.mind.sense-of-self.L2', 'spot.3', b + title('A red hibiscus on a window sill'))

# ---------- thinking-and-memory p1.0: two cards List A, List B, eight lines each
b = ''
for x, n in ((60, 'List A'), (430, 'List B')):
    b += R(x, 100, 310, 440, W, 14) + T(x + 155, 150, n, 't') + L(x + 30, 168, x + 280, 168, 3)
    for i in range(8): b += L(x + 40, 215 + i * 42, x + 270, 215 + i * 42, 3, '#b9b4a6') + T(x + 28, 207 + i * 42, str(i + 1), 's', 'middle') if False else L(x + 60, 215 + i * 42, x + 270, 215 + i * 42, 3, '#b9b4a6') + T(x + 38, 210 + i * 42, str(i + 1), 's')
put('sci.mind.thinking-and-memory.L5', 'setup.p1.0', b + title('Two cards, eight words each'))

# ---------- thinking-without-brains spot.4: closed clear box with bread and white fuzzy threads
b = R(0, 0, 800, 600, CREAM, 0, 0) + R(60, 480, 680, 30, WOOD, 4)
b += R(120, 200, 560, 280, '#dff1fa', 18) + R(120, 170, 560, 50, '#c5dfee', 10)
b += P('M240,430 L240,300 C240,250 330,240 400,250 C470,240 560,250 560,300 L560,430Z', '#e8c27a', 5)
b += P('M240,430 L560,430', 'none', 5)
rn = random.Random(3)
for _ in range(40):
    x = rn.uniform(270, 530); y = rn.uniform(258, 290)
    b += P(f'M{x},{y} Q{x+rn.uniform(-8,8)},{y-18} {x+rn.uniform(-14,14)},{y-30}', 'none', 3, W)
for _ in range(20):
    x = rn.uniform(265, 535); y = rn.uniform(268, 300); b += f'<circle cx="{x}" cy="{y}" r="7" fill="#f6f6ee" opacity=".9"/>'
b += R(120, 200, 560, 280, 'none', 18)
b += T(400, 560, 'Clear closed box: bread with white fuzzy threads on the crust', 's')
put('sci.mind.thinking-without-brains.L5', 'spot.4', b + title('Fuzzy threads on bread'))

# ---------- momentum p1.1: two cars on tiled floor, then on wooden floor
def car(x, y, c):
    return (R(x - 50, y - 24, 100, 28, c, 8) + R(x - 28, y - 46, 56, 26, c, 8) + R(x - 20, y - 40, 18, 14, '#bfe6ff', 3) + R(x + 2, y - 40, 18, 14, '#bfe6ff', 3)
            + circ(x - 30, y + 6, 11, '#3b3b3b') + circ(x + 30, y + 6, 11, '#3b3b3b'))
b = R(0, 70, 800, 230, '#cfe3e8', 0, 0)
for x in range(0, 800, 80): b += L(x, 70, x, 300, 3, '#9db6bd')
for y in range(70, 300, 57): b += L(0, y, 800, y, 3, '#9db6bd')
b += R(0, 300, 800, 300, '#c98d4e', 0, 0)
for y in range(300, 600, 38): b += L(0, y, 800, y, 3, '#a5703a')
b += R(0, 296, 800, 8, INK, 0, 0).replace('class="o"', '')
b += car(210, 190, RED) + car(540, 190, BLUE) + car(210, 470, RED) + car(540, 470, BLUE)
b += T(400, 120, 'Tiled kitchen floor', 't') + T(400, 345, 'Wooden floor, another room', 't')
put('sci.motion.momentum.L5', 'setup.p1.1', b + title('Same two cars, two floors'))

# ---------- chance ch1.0: paper circle cut into three equal slices with paper clip at centre
b = ''
cx, cy, r = 400, 320, 190
for k, c in enumerate(('#f6c744', '#e8593b', '#4aa3df')):
    a0, a1 = math.radians(k * 120 - 90), math.radians(k * 120 + 30)
    b += P(f'M{cx},{cy} L{cx+r*math.cos(a0):.1f},{cy+r*math.sin(a0):.1f} A{r},{r} 0 0 1 {cx+r*math.cos(a1):.1f},{cy+r*math.sin(a1):.1f}Z', c, 5)
for k, n in enumerate('123'):
    a = math.radians(k * 120 - 30); b += T(cx + 105 * math.cos(a), cy + 105 * math.sin(a) + 10, n, 't')
b += P(f'M{cx-10},{cy-60} L{cx-10},{cy+10} A12,12 0 0 0 {cx+14},{cy+10} L{cx+14},{cy-70} A18,18 0 0 0 {cx-22},{cy-70} L{cx-22},{cy+30}', 'none', 5, '#8c93a6')
b += circ(cx, cy, 6, INK)
put('sci.order-chaos.chance.L4', 'setup.ch1.0', b + title('A paper circle with three equal slices') + T(400, 575, 'A paper clip rests at the centre', 's'))

# ---------- landforms L4 spot.4: smooth pebbles and sharp stones
def pebble(x, y, rx, ry, c, rot=0): return el(x, y, rx, ry, c, rot) + P(f'M{x-rx*.5},{y-ry*.3} Q{x},{y-ry*.7} {x+rx*.3},{y-ry*.5}', 'none', 3, '#ffffff', 'opacity=".6"')
b = R(0, 0, 800, 600, '#d9cfb0', 0, 0) + L(400, 90, 400, 560, 4, '#a8a290', '10 10')
for x, y, rx, ry, c, r in ((120, 200, 60, 42, '#9aa3b8', 10), (250, 300, 70, 46, '#c9b79a', -15), (150, 400, 50, 34, '#8a9a8a', 5), (290, 450, 44, 30, '#b8a59a', 0), (230, 160, 40, 28, '#a9b0c0', 0), (90, 320, 38, 26, '#bfae92', 0)):
    b += pebble(x, y, rx, ry, c, r)
for pts_, c in (([(480, 230), (560, 150), (620, 210), (590, 290), (510, 300)], '#8c8f99'), ([(650, 330), (730, 300), (750, 400), (690, 440), (630, 420)], '#a3a09a'),
                ([(470, 400), (540, 350), (590, 420), (550, 480), (480, 470)], '#9a8f8a'), ([(660, 130), (720, 110), (735, 180), (680, 200)], '#7f8691')):
    b += poly(pts_, c)
b += T(200, 130, 'Smooth, rounded', 't') + T(600, 90, 'Sharp-edged', 't')
put('sci.planet-earth.landforms.L4', 'spot.4', b + title('Pebbles and stones, side by side'))

# ---------- landforms L5 p1.0: notebook page headed by landform name with drawing
b = R(80, 60, 640, 500, W, 6)
for y in range(150, 540, 36): b += L(100, y, 700, y, 2, '#cfe0f0')
b += L(140, 60, 140, 560, 3, '#e8a0a0')
b += T(420, 112, 'Landform: Mountain', 't') + L(200, 128, 640, 128, 3)
b += poly([(220, 460), (360, 230), (440, 340), (520, 270), (650, 460)], '#b9b4a6') + poly([(325, 290), (360, 230), (395, 290), (362, 275)], W)
b += T(400, 500, 'Its shape: tall and pointed', 's')
put('sci.planet-earth.landforms.L5', 'setup.p1.0', b)

# ---------- soil-and-crops L3 spot.2: laterite wall and a coconut tree
b = R(0, 0, 800, 600, '#bfe3f5', 0, 0) + R(0, 540, 800, 60, '#8a6a4a', 0, 0)
b += P('M520,540 C520,420 540,300 560,170', 'none', 24, '#9a7a4a') + P('M520,540 C520,420 540,300 560,170', 'none', 16, '#b4956a')
for a in (-170, -140, -105, -75, -40, -10):
    r = math.radians(a); x2, y2 = 560 + 150 * math.cos(r), 170 + 150 * math.sin(r) + 40
    b += P(f'M560,170 Q{560+75*math.cos(r):.0f},{170+75*math.sin(r)-30:.0f} {x2:.0f},{y2:.0f}', 'none', 10, '#3f8a3a')
b += circ(552, 190, 12, '#6b4a2a') + circ(575, 195, 12, '#6b4a2a')
b += R(0, 330, 460, 210, '#c4623a', 0, 0)
rn = random.Random(6)
for j, y in enumerate(range(330, 540, 52)):
    off = 0 if j % 2 == 0 else 55
    for x in range(-110 + off, 460, 110):
        b += R(max(x, 0), y, min(110, 460 - max(x, 0), x + 110), 52, rn.choice(['#c4623a', '#b5532e', '#d07048']), 3, 3) if x + 110 > 0 else ''
for _ in range(80): b += circ(rn.uniform(10, 450), rn.uniform(335, 535), 2.5, '#8f3f20').replace('class="o"', '')
b += T(230, 300, 'Laterite blocks', 't') + T(680, 580, 'Coconut tree', 's')
put('sci.planet-earth.soil-and-crops.L3', 'spot.2', b)

# ---------- soil-and-crops L4 spot.1: brass lamp with wick in oil and flame
b = R(0, 0, 800, 600, '#2a2f55', 0, 0) + f'<ellipse cx="400" cy="250" rx="190" ry="170" fill="#ffd84a" opacity=".15"/><ellipse cx="400" cy="255" rx="95" ry="95" fill="#ffd84a" opacity=".2"/>'
b += P('M240,360 Q250,420 320,430 L480,430 Q550,420 560,360Z', '#e0a93c', 5)
b += P('M300,430 L300,470 L500,470 L500,430', '#c98d2a', 5) + R(280, 470, 240, 24, '#e0a93c', 6)
b += P('M200,350 L600,350 L560,375 Q400,395 240,375Z', '#f0c05a', 5)
b += el(400, 352, 150, 12, '#f2d27a') + P('M400,352 L330,325', 'none', 8, '#fff6e0') + P('M330,325 L322,322', 'none', 8, '#d9d3c2')
b += P('M330,325 C310,290 322,260 330,235 C345,260 355,290 330,325Z', '#ffb02e', 4) + P('M330,320 C320,300 326,280 330,262 C338,280 342,300 330,320Z', '#ffe27a', 0)
b += L(400, 352, 330, 325, 6, '#fff6e0') + L(332, 325, 330, 312, 6, '#d9d3c2')
b += T(460, 300, 'Cotton wick', 's', 'start') + L(455, 296, 360, 330, 3, '#fff6e0') + T(630, 395, 'Oil', 's', 'start') + L(625, 390, 560, 355, 3, '#fff6e0') + T(380, 215, '', 's')
b += T(400, 570, 'Steady flame at the tip of the wick', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2a2f55"')
b = b.replace('class="s" x="460"', 'class="s" style="fill:#fff6e0;stroke:#2a2f55" x="460"').replace('class="s" x="630"', 'class="s" style="fill:#fff6e0;stroke:#2a2f55" x="630"')
put('sci.planet-earth.soil-and-crops.L4', 'spot.1', b + title('A brass oil lamp').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2a2f55"'))

# ---------- structure-of-earth ch1.2: pipe with zigzag crossing the gap, joined
def pipe(path, w=34): return P(path, 'none', w + 8, INK) + P(path, 'none', w, '#9aa3b8') + P(path, 'none', 8, '#d9deea')
b = R(0, 0, 800, 600, CREAM, 0, 0) + R(60, 480, 680, 40, WOOD, 4)
b += R(60, 330, 250, 150, '#8fc466', 6) + R(490, 330, 250, 150, '#e8b58f', 6) + T(185, 530, 'Slab 1', 's') + T(615, 530, 'Slab 2', 's')
b += pipe('M120,330 L310,330 L350,250 L400,410 L450,250 L490,330 L680,330')
b += P('M310,330 L310,480 M490,330 L490,480', 'none', 3, INK, 'stroke-dasharray="8 8"') + T(400, 150, 'Zigzag across the gap, still joined', 't')
put('sci.planet-earth.structure-of-earth.L5', 'setup.ch1.2', b + title('A pipe built to cross a sliding gap'))

# ---------- volcanoes p1.2: two paper strips: straight line and wobble
b = ''
b += R(70, 140, 660, 140, W, 4) + L(100, 210, 700, 210, 7)
b += R(70, 340, 660, 140, W, 4) + P('M100,410 ' + ' '.join(f'L{100+i*10},{410+ (24 if (i//2)%2 else -24) if i%2==0 else 410}' for i in range(1, 61)), 'none', 7)
b += T(400, 130, 'Strip 1: a straight line', 's') + T(400, 330, 'Strip 2: a wobble', 's') + T(400, 540, 'Two strips of paper, side by side', 's')
put('sci.planet-earth.volcanoes-and-earthquakes.L5', 'setup.p1.2', b + title('Two paper strips'))

# ---------- colours-of-fruit p1.0: green banana, pale tomato, green guava on plate
b = R(0, 380, 800, 330, '#c9954f', 0, 0) + R(0, 370, 800, 14, '#a57535', 3)
b += el(400, 480, 300, 80, '#f4f1e6') + el(400, 475, 230, 55, W)
b += P('M240,455 Q330,520 470,430 Q480,410 468,404 Q340,500 246,425Z', '#8fc466', 5) + P('M468,404 L476,396', 'none', 6, '#5b6a3a')
b += circ(530, 440, 40, '#e6e8a0') + P('M520,402 L530,412 L542,402 M530,412 L530,402', 'none', 4, '#5fae4a')
b += el(630, 445, 36, 40, '#8fc466') + circ(630, 408, 4, '#5b6a3a')
b += T(330, 570, 'Green banana', 's') + T(520, 520, 'Pale tomato', 's') + T(670, 570, 'Green guava', 's')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'setup.p1.0', '<g transform="translate(0 -110) ">' + b + '</g>' + title('Three unripe fruits on a plate'))

# ---------- photosynthesis L4 spot.5: closed bottle garden with ferns and moss, drops on glass
b = R(0, 0, 800, 600, CREAM, 0, 0) + R(100, 530, 600, 30, WOOD, 4)
b += P('M340,90 L460,90 L460,150 C560,190 600,290 600,400 C600,500 560,530 520,530 L280,530 C240,530 200,500 200,400 C200,290 240,190 340,150Z', '#dff1fa', 5)
b += P('M240,490 C300,470 500,470 560,490 L540,520 L260,520Z', '#8a6a4a', 0) + P('M232,480 C320,455 480,455 568,480 L560,518 L240,518Z', '#7a5a3a', 4)
b += P('M240,480 C300,470 340,478 400,470 C460,462 520,476 565,478', 'none', 14, '#5fae4a')
def fern(x, y, a, n=7):
    s = P(f'M{x},{y} L{x+110*math.cos(a):.0f},{y+110*math.sin(a):.0f}', 'none', 4, '#3f8a3a')
    for i in range(1, n + 1):
        t = i / (n + 1); px, py = x + 110 * t * math.cos(a), y + 110 * t * math.sin(a)
        for sg in (-1, 1): s += P(f'M{px:.0f},{py:.0f} L{px+30*(1-t)*math.cos(a+sg*1.2):.0f},{py+30*(1-t)*math.sin(a+sg*1.2):.0f}', 'none', 4, '#5fae4a')
    return s
b += fern(330, 475, -1.9) + fern(400, 470, -1.57, 8) + fern(470, 475, -1.2)
b += P('M340,90 L460,90 L460,150 C560,190 600,290 600,400 C600,500 560,530 520,530 L280,530 C240,530 200,500 200,400 C200,290 240,190 340,150Z', 'none', 5)
b += R(330, 62, 140, 36, '#8c93a6', 6)
for x, y in ((250, 330), (280, 260), (540, 300), (560, 380), (230, 410), (520, 220), (330, 190), (460, 200), (300, 380), (590, 440)): b += f'<ellipse cx="{x}" cy="{y}" rx="6" ry="9" fill="#ffffff" stroke="{INK}" stroke-width="2.5" opacity=".95"/>'
put('sci.plants.photosynthesis.L4', 'spot.5', b + title('A closed bottle garden') + T(400, 590, 'Ferns, moss and water drops on the glass', 's'))

# ---------- photosynthesis L5 spot.4: pot with red ball cactus on a green three-sided stem
b = R(0, 0, 800, 600, '#bfe3f5', 0, 0) + R(0, 520, 800, 80, WOOD, 0, 0)
b += P('M300,440 L500,440 L475,545 L325,545Z', '#c4623a', 5) + R(290, 420, 220, 30, '#d07048', 6)
b += R(335, 200, 130, 230, '#5fae4a', 22)
b += L(400, 205, 400, 428, 5, '#3f8a3a') + L(360, 215, 360, 425, 3, '#3f8a3a') + L(440, 215, 440, 425, 3, '#3f8a3a')
for y in range(230, 420, 36):
    for x in (360, 400, 440): b += L(x - 5, y, x + 5, y, 3, '#fff6e0')
b += circ(400, 170, 52, '#e8283b') + circ(400, 170, 52, 'none')
for a in range(0, 360, 40): b += L(400 + 12 * math.cos(math.radians(a)), 170 + 12 * math.sin(math.radians(a)), 400 + 40 * math.cos(math.radians(a)), 170 + 40 * math.sin(math.radians(a)), 2, '#fff6e0')
b += T(580, 175, 'Red ball', 's', 'start') + L(575, 170, 455, 170, 3) + T(520, 330, 'Green stem with', 's', 'start') + T(520, 358, 'three sides', 's', 'start') + L(515, 325, 470, 305, 3)
put('sci.plants.photosynthesis.L5', 'spot.4', b + title('A red ball cactus on a green stem'))

# ---------- plant-senses spot.2: touch-me-not leaflets folding in sequence
b = R(0, 0, 800, 600, CREAM, 0, 0) + P('M120,330 Q400,300 680,330', 'none', 8, '#8a6a3a')
for i in range(10):
    x = 150 + i * 56; y = 330 - 6 * math.sin(i / 9 * math.pi) * 0 - (28 * math.sin((x - 120) / 560 * math.pi) * 0)
    folded = i >= 5
    if folded:
        b += P(f'M{x},{y} L{x-3},{y+55}', 'none', 5, '#3f8a3a') + P(f'M{x},{y} L{x+3},{y+55}', 'none', 5, '#5fae4a')
    else:
        b += el(x - 14, y - 22, 30, 11, '#5fae4a', -28) + el(x + 14, y - 22, 30, 11, '#5fae4a', 28) + L(x, y, x, y - 8, 4, '#3f8a3a')
b += circ(680, 328, 14, '#c43a6a') if False else ''
b += AR(620, 450, 220, 450, INK, 4) + T(410, 495, 'Leaflets fold one after another', 's') + T(210, 160, 'Still open', 's') + T(560, 160, 'Folded', 's')
b += L(200, 175, 230, 270, 3) + L(560, 175, 540, 320, 3) + T(660, 400, 'touched tip', 's').replace('x="660"','x="640"')
put('sci.plants.plant-senses.L4', 'spot.2', b + title('Touch-me-not: a ripple of folding'))

# ---------- water-transport L4 spot.6: grass blade with drops along its tip
b = R(0, 0, 800, 600, '#f6e3b0', 0, 0) + f'<ellipse cx="640" cy="90" rx="110" ry="80" fill="#ffd84a" opacity=".35"/>'
b += P('M330,600 C340,420 360,300 470,180 C540,110 610,90 680,80 C620,130 570,190 520,270 C470,350 430,450 420,600Z', '#5fae4a', 5)
b += P('M375,600 C385,430 410,320 500,210 C560,140 620,100 660,88', 'none', 3, '#3f8a3a')
for t in (.25, .4, .55, .7, .85):
    x = 470 + (680 - 470) * (t - .1) * 1.1; 
pos = [(468, 182), (500, 150), (536, 124), (574, 106), (612, 94), (648, 84)]
for i, (x, y) in enumerate(pos): b += f'<ellipse cx="{x}" cy="{y+14}" rx="8" ry="11" fill="#dff1fa" stroke="{INK}" stroke-width="3"/><circle cx="{x-2}" cy="{y+10}" r="2.5" fill="#fff"/>'
b += T(190, 230, 'Drops along the tip', 's') + L(290, 235, 340, 232, 3) + L(340, 232, 355, 235, 0)
b += T(400, 585, 'A grass blade in early morning light', 's')
put('sci.plants.water-transport.L4', 'spot.6', b + title('Bright drops on a grass blade'))

# ---------- plant-life-cycle L4 c1.2: four mangoes in a row on dinner day
b = R(0, 380, 800, 220, WOOD, 0, 0) + R(0, 372, 800, 14, '#b4824a', 3)
cols = ['#6fb04a', '#d9c040', '#f2a22e', '#f6b73c']
for i, (c, n) in enumerate(zip(cols, ('firm', 'getting soft', 'soft and yellow', 'soft and yellow'))):
    x = 140 + i * 175
    b += mango(x, 300, 1.5, c)
b += T(140, 440, 'Firm', 's') + T(315, 440, 'Firm', 's') + T(490, 440, 'Soft', 's') + T(665, 440, 'Soft', 's')
b = b.replace("T(315, 440, 'Firm, a little yellow', 's')", "T(315, 440, 'Firm', 's')")
b += T(400, 520, 'Press gently with a thumb to feel', 's')
put('sci.seeds-and-life-cycles.plant-life-cycle.L4', 'setup.c1.2', b + title('Four mangoes in a row'))

# ---------- plant-life-cycle L5 spot.6: steel thali
b = R(0, 0, 800, 600, '#c9954f', 0, 0) + circ(400, 310, 240, '#d6dae6') + circ(400, 310, 205, '#e8ebf2') + circ(400, 310, 195, 'none')
b += el(350, 330, 110, 70, W) + el(350, 322, 100, 60, '#fffdf0')
for _ in range(1): pass
rn = random.Random(11)
for _ in range(60): b += el(rn.uniform(285, 415), rn.uniform(285, 355), 7, 3, '#f4f1e6', rn.uniform(0, 180)).replace('class="o"', 'class="o" style="stroke-width:1.5"')
b += circ(240, 240, 60, '#f0c040') + circ(240, 240, 48, '#e0a830')
b += circ(505, 400, 55, '#d6dae6') + circ(505, 400, 44, '#f4f4f0') + el(505, 400, 30, 20, W)
b += circ(250, 410, 55, '#d6dae6') + circ(250, 410, 42, '#5fae4a')
for k in range(6): b += circ(250 + 20 * math.cos(k), 410 + 20 * math.sin(k * 1.7), 7, '#3f8a3a').replace('class="o"', 'class="o" style="stroke-width:2"')
b += T(240, 190, 'Dal', 's') if False else ''
b += T(95, 235, 'Dal', 's') + T(700, 205, 'Chutney', 's') if False else ''
b += T(250, 485, 'Vegetable', 's') + T(240, 162, 'Dal', 's') + T(350, 430, 'Rice', 's') + T(540, 470, 'Coconut chutney', 's')
b = b.replace("T(250, 485, 'Vegetable', 's')", "T(190, 505, 'Vegetable', 's')")
put('sci.seeds-and-life-cycles.plant-life-cycle.L5', 'spot.6', b)

# ---------- seeds L4 spot.7: tamarind seeds as playing pieces on a floor game
b = R(0, 0, 800, 600, '#b4a89a', 0, 0)
for x in range(0, 800, 80): b += L(x, 0, x, 600, 2, '#9a8e80')
for y in range(0, 600, 80): b += L(0, y, 800, y, 2, '#9a8e80')
b += R(150, 90, 500, 400, '#f1e4c0', 6, 5)
for i in range(1, 5): b += L(150 + i * 100, 90, 150 + i * 100, 490, 3) + L(150, 90 + i * 80, 650, 90 + i * 80, 3)
b += R(150, 90, 500, 400, 'none', 6)
rn = random.Random(7)
for (gx, gy) in ((0, 0), (2, 1), (4, 3), (1, 3), (3, 4), (3, 2)):
    x, y = 200 + gx * 100, 130 + gy * 80
    b += el(x, y, 20, 14, '#3b1f14', rn.uniform(-30, 30)) + el(x - 5, y - 4, 8, 3, '#8a5a40', -20).replace('class="o"', 'class="o" style="stroke-width:0"')
b += T(400, 540, 'Squares drawn on the floor; dark tamarind seeds as pieces', 's')
put('sci.seeds-and-life-cycles.seeds-and-germination.L4', 'spot.7', b + title('A floor game with tamarind seeds'))

# ---------- more-senses a2.2: comb above paper bits lifting
b = R(0, 380, 800, 220, WOOD, 0, 0) + R(0, 372, 800, 14, '#b4824a', 3)
b += R(100, 440, 600, 30, W, 3)
b += R(240, 150, 320, 70, '#4aa3df', 10)
for i in range(16): b += R(252 + i * 19, 220, 8, 50, '#4aa3df', 2, 3)
for x, y, r in ((300, 340, 20), (360, 380, 0), (420, 330, -15), (480, 345, 10), (540, 380, 0), (250, 380, 0), (350, 320, 25)):
    b += R(x, y, 20, 12, '#fffdf0', 1, 3).replace('<rect', f'<rect transform="rotate({r} {x+10} {y+6})"')
b += AR(430, 300, 430, 275, INK, 4) + AR(310, 300, 310, 275, INK, 4)
b += T(650, 195, 'Comb', 's') + T(560, 310, 'Paper bits', 's') + T(400, 100, 'Held a few centimetres above the paper', 's')
put('sci.senses.more-senses.L5', 'setup.a2.2', b + title('Comb over bits of paper'))

# ---------- perception L3 spot.2: window frame, another train sliding past
b = R(0, 0, 800, 600, '#5a4a3a', 0, 0) + R(90, 90, 620, 400, '#9fd4f0', 14, 6)
b += R(100, 330, 600, 150, '#7f8691', 0, 0) + R(100, 330, 600, 10, '#c9c3b4', 0, 0) + R(100, 250, 600, 80, '#8c93a6', 0, 0)
b += R(130, 150, 540, 190, '#c9391f', 10) + L(130, 255, 670, 255, 4)
for i in range(5): b += R(150 + i * 106, 170, 80, 60, '#bfe6ff', 6)
for i in range(5): b += L(150 + i * 106, 255, 150 + i * 106, 300, 0)
b += R(100, 340, 600, 30, '#b9b4a6', 0, 0) + R(100, 336, 600, 6, INK, 0, 0).replace('class="o"', '')
b += R(90, 90, 620, 400, 'none', 14, 8) + L(400, 90, 400, 490, 8)
b += AR(250, 400, 540, 400, INK, 5) + T(400, 450, 'The other train slides past', 's')
b = b.replace("R(100, 330, 600, 150, '#7f8691', 0, 0)", "R(100, 370, 600, 120, '#7f8691', 0, 0)")
put('sci.senses.perception.L3', 'spot.2', b + title('Through a train window'))

# ---------- perception p1.1: coloured cloth in daylight beside a window, then under a room light
b = R(0, 0, 800, 600, CREAM, 0, 0)
b += R(40, 80, 330, 380, '#9fd4f0', 8) + L(205, 80, 205, 460, 6) + L(40, 270, 370, 270, 6) + R(30, 460, 350, 24, '#b4824a', 4)
b += P('M120,460 C130,400 200,380 270,400 C300,420 320,440 330,460Z', '#4a6fd0', 5)
b += T(205, 130, 'Daylight', 't')
b += R(430, 80, 330, 380, '#fff6e0', 8) + R(430, 460, 350, 24, '#b4824a', 4)
b += P('M440,100 L540,100 L520,150 L460,150Z', '#cfd2dc', 4) if False else ''
b += L(595, 80, 595, 140, 5) + P('M565,140 L625,140 L645,175 L545,175Z', '#cfd2dc', 5) + f'<ellipse cx="595" cy="180" rx="26" ry="10" fill="#ffd84a" stroke="{INK}" stroke-width="3"/>'
b += P('M510,460 C520,410 590,390 660,410 C690,430 710,445 720,460Z', '#3a57a0', 5)
b += T(595, 330, 'Room light', 't') if False else T(595, 300, 'Room light', 't')
b += T(205, 530, 'Same cloth beside a window', 's') + T(595, 530, 'Same cloth under a lamp', 's')
put('sci.senses.perception.L5', 'setup.p1.1', b + title('One cloth, two lights'))

# ---------- birth-of-solar-system a2.2: graph on squared paper, curve that drops fast then slowly
b = R(60, 70, 680, 480, W, 4)
for x in range(80, 740, 30): b += L(x, 80, x, 540, 1.5, '#cfe0f0')
for y in range(80, 550, 30): b += L(70, y, 730, y, 1.5, '#cfe0f0')
b += L(110, 500, 710, 500, 5) + L(110, 100, 110, 500, 5)
d = 'M110,120 ' + ' '.join(f'L{110+i*6},{120+380*(1-math.exp(-i/16*1))*0.0 + 380*(1-math.exp(-i/22))*0.97:.0f}'.replace(f',{120+380*(1-math.exp(-i/22))*0.97:.0f}', f',{0}') for i in range(0)) 
pts_ = [(110 + i * 6, 130 + 360 * (1 - math.exp(-i / 18))) for i in range(0, 101)]
b += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts_)}" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/>'
b += T(260, 230, 'Falls quickly at first', 's', 'start') + T(430, 440, 'then more slowly', 's', 'start')
put('sci.sky.birth-of-solar-system.L4', 'setup.a2.2', b + title('A curve that drops fast, then slows'))

# ---------- exploring-space p1.3: string on floor from sheet corner to a paper disc 3.8 m away
b = R(0, 90, 800, 510, '#d9b98a', 0, 0)
for y in range(110, 600, 60): b += L(0, y, 800, y, 2, '#c4a070')
b += R(60, 300, 120, 90, W, 3) + circ(700, 345, 24, '#f6c744') + circ(700, 345, 10, '#ffffff')
b += P('M180,390 L700,345', 'none', 5, '#8a4fb3', 'stroke-dasharray="0"') if False else L(180, 300, 676, 345, 5, '#8a4fb3')
b = b.replace("L(180, 300", "L(180, 300")
b += L(180, 420, 700, 420, 3) + L(180, 410, 180, 430, 3) + L(700, 410, 700, 430, 3) + T(440, 455, '3.8 metres', 't')
b += T(120, 270, 'Sheet', 's') + T(700, 300, 'Paper disc', 's')
put('sci.sky.exploring-space.L5', 'setup.p1.3', b + title('A string stretched across the floor'))

# ---------- moon-phases L3 spot.7: clay lamps on a doorstep beside a kolam, full Moon above
b = R(0, 0, 800, 420, '#1d2548', 0, 0) + R(0, 420, 800, 180, '#b9b4a6', 0, 0) + R(0, 410, 800, 18, '#d9d3c2', 4)
b += circ(640, 120, 62, '#fff3b0') + circ(620, 105, 10, '#e9e0a0').replace('class="o"', 'class="o" style="stroke-width:1.5"') + circ(660, 140, 14, '#e9e0a0').replace('class="o"', 'class="o" style="stroke-width:1.5"')
rn = random.Random(5)
for _ in range(40): b += f'<circle cx="{rn.uniform(10,790):.0f}" cy="{rn.uniform(10,390):.0f}" r="2" fill="#fff6e0"/>'
for r_ in range(2):
    for i in range(6):
        x = 70 + i * 60 + (30 if r_ else 0); y = 445 + r_ * 36
        b += P(f'M{x-20},{y} Q{x},{y+22} {x+20},{y}Z', '#c4623a', 4) + P(f'M{x},{y-2} C{x-7},{y-14} {x-3},{y-22} {x},{y-30} C{x+4},{y-22} {x+7},{y-14} {x},{y-2}Z', '#ffb02e', 2.5)
# kolam: dot grid with looping lines
kx, ky = 560, 510
for i in range(-2, 3):
    for j in range(-2, 3):
        if abs(i) + abs(j) <= 2: b += circ(kx + i * 36, ky + j * 22, 4, W)
b += P(f'M{kx-72},{ky} Q{kx},{ky-60} {kx+72},{ky} Q{kx},{ky+60} {kx-72},{ky}Z', 'none', 3.5, W)
b += P(f'M{kx},{ky-44} Q{kx+60},{ky} {kx},{ky+44} Q{kx-60},{ky} {kx},{ky-44}Z', 'none', 3.5, W)
b += T(160, 570, 'Clay lamps', 's') + T(560, 580, 'Kolam', 's')
put('sci.sky.moon-phases.L3', 'spot.7', b + title('Lamps and a kolam under a full Moon').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1d2548"'))

"""Code-drawn spot-it and set-up pictures (batch h524): single objects, tools, set-ups and plans.
python3 app/build/drawings_py/map_h524.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, ant, INK

CREAM, W = '#fff6e0', '#ffffff'
STEEL, STEEL2 = '#c9d1d9', '#9aa5b1'
RED, ORG, YEL, GRN, BLU, PUR = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
WOOD, SKY, PINK = '#c9a36a', '#bfe3f5', '#f2a7b8'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rc(x, y, w, h, f, rx=0, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" class="o" style="stroke-width:{sw}"/>'
def path(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" class="o" style="stroke-width:{sw}" {extra}/>'
def arw(x1, y1, x2, y2, w=3):
    a = math.atan2(y2 - y1, x2 - x1); L = 13
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return (f'<line x1="{x1}" y1="{y1}" x2="{round(x2 - 8 * math.cos(a), 1)}" y2="{round(y2 - 8 * math.sin(a), 1)}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in h)}" fill="{INK}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 44, s, 't')
def ln(x1, y1, x2, y2, w=4, col=INK, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def ruler_h(x, y, w, n, step, col='#f6e08a', label=True):
    s = rc(x, y, w, 56, col, 4)
    for i in range(n + 1):
        h = 26 if i % 5 == 0 else 14
        s += ln(x + 10 + i * step, y, x + 10 + i * step, y + h, 2.5)
        if label and i % 5 == 0: s += T(x + 10 + i * step, y + 48, str(i), 's') if i else ''
    return s
def ruler_v(x, y, h, n, step, col='#f6e08a'):
    s = rc(x, y, 56, h, col, 4)
    for i in range(n + 1):
        w = 26 if i % 5 == 0 else 14
        yy = y + h - 10 - i * step
        s += ln(x + 56, yy, x + 56 - w, yy, 2.5)
        if i % 5 == 0 and i: s += text(x + 14, yy + 7, str(i), 's', 'middle')
    return s
def kite(x, y, s, col, rot=0, tail=True):
    b = poly([(0, -s * 1.1), (s * .7, 0), (0, s * 1.3), (-s * .7, 0)], col) + ln(0, -s * 1.1, 0, s * 1.3, 2) + ln(-s * .7, 0, s * .7, 0, 2)
    if tail: b += path(f'M0,{s * 1.3} q{s * .4},{s * .5} 0,{s} q{-s * .4},{s * .5} 0,{s}', 'none', 3)
    return g(b, x, y, 1, rot)
def tumbler(x, y, w=110, h=150, fill=SKY, level=.75):
    top = w / 2
    b = path(f'M{x - top},{y} L{x + top},{y} L{x + top * .78},{y + h} Q{x},{y + h + 14} {x - top * .78},{y + h}Z', STEEL)
    return b
def drop(x, y, s=1):
    return f'<path d="M{x},{y - 12 * s} C{x + 9 * s},{y} {x + 9 * s},{y + 8 * s} {x},{y + 8 * s} C{x - 9 * s},{y + 8 * s} {x - 9 * s},{y} {x},{y - 12 * s}Z" fill="{SKY}" stroke="{INK}" stroke-width="2.5"/>'
def star(x, y, r, f, n=5, rot=-90):
    ps = []
    for i in range(2 * n):
        rr = r if i % 2 == 0 else r * .45
        a = math.radians(rot + i * 180 / n); ps.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    return poly([(round(a, 1), round(b, 1)) for a, b in ps], f)
def table(x, y, cols, rows, cw, rh, head, blank=True):
    s = ''
    for j, hd in enumerate(head): s += rc(x + j * cw, y, cw, rh, '#f6e08a', 0, 3) + T(x + j * cw + cw / 2, y + rh * .68, hd, 's')
    for i, r in enumerate(rows):
        for j in range(cols): s += rc(x + j * cw, y + (i + 1) * rh, cw, rh, W, 0, 3) + (T(x + j * cw + cw / 2, y + (i + 1) * rh + rh * .68, r[j], 's') if r and r[j] else '')
    return s

# ---------------- energy transfers: marks on a ruler ----------------
put('sci.energy.transfers.L5', 'setup.ch1.2',
    ruler_v(330, 90, 440, 30, 13.2) + rc(120, 110, 80, 36, '#e8593b', 6, 3) * 0 +
    ''.join(ln(250, 90 + 440 - 10 - v * 13.2, 330, 90 + 440 - 10 - v * 13.2, 7, RED) for v in (6, 7)) +
    ''.join(ln(250, 90 + 440 - 10 - v * 13.2, 330, 90 + 440 - 10 - v * 13.2, 7, BLU) for v in (17, 18)) +
    T(200, 90 + 440 - 10 - 6.5 * 13.2 + 8, 'Marks 1', 's', 'middle') + T(200, 90 + 440 - 10 - 17.5 * 13.2 + 8, 'Marks 2', 's', 'middle') +
    T(560, 300, 'Marks 2 are higher', 's') + title('Two sets of marks'))

# ---------------- food: kadai with greens ----------------
b = rc(160, 440, 480, 90, '#d9d4c7', 10) + rc(190, 400, 420, 40, '#b9b4a6', 6)
for cx in (260, 540): b += circ(cx, 420, 18, '#6a6a72')
for x in range(300, 520, 40): b += path(f'M{x},400 q8,-22 0,-44 q-8,-22 0,-44', 'none', 3, 'stroke="#f2a516"')
b += path('M170,300 Q400,200 630,300 Q630,420 400,420 Q170,420 170,300Z', '#2b2f3a') * 0
b += path('M200,270 L600,270 Q590,390 400,395 Q210,390 200,270Z', '#3a3d48')
b += el(400, 270, 200, 30, '#2f323c')
for i in range(14):
    x = 260 + (i * 53) % 280; y = 262 + (i * 17) % 20
    b += el(x, y, 34, 12, ['#4f9a3f', '#6cbc4b', '#3f8a3a'][i % 3], (i * 37) % 80 - 40)
b += path('M200,262 Q140,255 105,262 L105,282 Q140,284 200,282', '#3a3d48') + circ(560, 254, 0, 'none')
b += path('M600,270 L650,255', 'none', 6)
b += path('M215,225 q15,-25 0,-50 M400,215 q15,-25 0,-50 M580,225 q15,-25 0,-50', 'none', 3, 'stroke="#9aa5b1"')
put('sci.food.balanced-diet.L5', 'spot.4', b + title('A black iron kadai with greens') + T(400, 580, 'on the stove', 's'))

# ---------------- kites over rooftops ----------------
def roofs(y0):
    s = ''
    xs = [0, 150, 260, 420, 540, 680]
    cols = ['#e8a07a', '#d98c7a', '#f0c27b', '#e9b58f', '#c9806a']
    for i in range(len(xs) - 1):
        x, w = xs[i], xs[i + 1] - xs[i]
        yy = y0 + (i % 3) * 25
        s += poly([(x, 600), (x, yy + 30), (x + w / 2, yy), (x + w, yy + 30), (x + w, 600)], cols[i % 5])
        s += rc(x + w / 2 - 14, yy + 50, 28, 40, '#6b4a3a', 2, 3)
    return s + poly([(680, 600), (680, y0 + 30), (740, y0 + 5), (800, y0 + 30), (800, 600)], '#e9b58f')
kc = ['#e8593b', '#f6c744', '#4aa3df', '#5fae4a', '#8a4fb3', '#f28c28', '#f2a7b8']
rn = random.Random(3)
b = rc(0, 0, 800, 600, SKY, 0, 0) + roofs(430)
for i in range(22):
    x, y = 40 + (i * 97) % 740, 90 + (i * 61) % 250
    b += line([(x, y + 25), (x + rn.randint(-40, 40), 430)], 2, 'stroke="#555b70"') + kite(x, y, 22, kc[i % 7], rn.randint(-20, 20))
put('sci.forces.flight.L3', 'spot.1', b + title('Kites over the rooftops'))
b = rc(0, 0, 800, 600, SKY, 0, 0) + roofs(470)
for x, y, c, hx in ((200, 130, RED, 240), (400, 210, YEL, 360), (580, 110, BLU, 620), (120, 280, GRN, 150), (700, 270, PUR, 690)):
    b += path(f'M{x},{y + 28} Q{(x + hx) / 2 + 20},{(y + 470) / 2 + 40} {hx},470', 'none', 2.5) + kite(x, y, 26, c) + arw(x, y + 30, x + (hx - x) * .2, y + 100)
put('sci.forces.push-and-pull.L3', 'spot.4', b + title('Strings pull the kites down') + T(400, 76, 'arrows show the pull of each string', 's') + T(400, 40, '', 's'))

# ---------------- four forces: hair beside ruler ----------------
b = ruler_h(80, 400, 640, 20, 30, label=True) * 1
b += path('M60,300 Q250,250 420,300 T760,285', 'none', 4, 'stroke="#3a2a20" style="stroke-width:5"') * 0
b += f'<path d="M70,330 Q230,290 400,330 T730,320" fill="none" stroke="#3a2a20" stroke-width="5" stroke-linecap="round"/>'
b += ln(400, 336, 400, 392, 3, INK, '5 4') + T(400, 280, 'a hair', 's') + arw(400, 292, 400, 322)
b += path('M370,360 L430,360', 'none', 3) + T(400, 460, 'Gap: how thin is the hair?', 's') * 0
b += rc(380, 420, 40, 24, '#e8593b', 3, 2) * 0
b += ln(370, 360, 370, 400, 3, RED) + ln(430, 360, 430, 400, 3, RED) + T(400, 520, 'Mark the gap against the ruler', 's')
put('sci.forces.four-forces.L4', 'setup.a4.2', b + title('A hair beside a ruler'))

# ---------------- springs: retractable pen cut-away ----------------
b = path('M120,260 L520,260 L600,290 L600,330 L520,360 L120,360Z', '#4aa3df')
b += rc(130, 275, 380, 70, '#eaf4fb', 8, 3)
b += path('M200,310 q10,-30 20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0', 'none', 5, 'stroke="#555b70"') * 0
for i in range(9):
    x = 190 + i * 24
    b += path(f'M{x},335 Q{x + 12},270 {x + 24},335', 'none', 4, 'stroke="#555b70"')
b += rc(130, 305, 60, 10, STEEL, 2, 3) + path('M520,360 L590,335 L650,345 L600,395 Z', STEEL) + poly([(600, 395), (650, 345), (665, 405)], '#444') * 0
b += path('M600,330 L640,336 L690,378 L664,402Z', STEEL) + poly([(664, 402), (690, 378), (700, 420)], '#3a3a44')
b += rc(90, 295, 40, 50, '#e8593b', 8)
b += arw(130, 190, 200, 290) + T(130, 175, 'coiled spring', 's') + arw(560, 450, 600, 380) * 0 + T(520, 450, 'nib', 's') + arw(560, 430, 650, 390) + T(95, 380, 'click button', 's', 'start') * 0
b += arw(95, 440, 105, 345) + T(95, 470, 'button', 's')
put('sci.forces.stretching-springs.L4', 'spot.5', b + title('Inside a click pen'))

# ---------------- springs L5: band, cup, leaf on plate ----------------
b = rc(40, 380, 720, 40, WOOD, 6) + el(210, 360, 130, 28, W) + el(210, 350, 110, 20, '#f2efe6')
b += path('M170,360 Q200,300 250,330 Q290,350 240,360 Q210,370 170,360Z', GRN) + ln(180, 345, 250, 340, 2.5)
b += el(520, 330, 70, 18, '#6b4a3a', 0) * 0
b += path('M470,270 L570,270 L555,380 L485,380Z', '#e9e1d0') + el(520, 270, 50, 10, '#f6f0e0')
b += path('M570,295 q40,0 40,30 q0,30 -40,30', 'none', 6)
b += path('M360,160 q-60,40 0,80 q60,40 130,10 q60,-40 0,-80 q-60,-30 -130,-10Z', 'none', 6, 'stroke="#e8593b"') * 0
b += f'<ellipse cx="400" cy="170" rx="90" ry="28" fill="none" stroke="#c9503a" stroke-width="9"/>'
b += T(210, 460, 'leaf on a plate', 's') + T(520, 460, 'cup', 's') + T(400, 120, 'one rubber band', 's') + arw(400, 128, 400, 148)
put('sci.forces.stretching-springs.L5', 'setup.ch1.0', b + title('A band, a cup and a leaf'))

# ---------------- gene editing: cabbage cut in half ----------------
b = ''
b += circ(250, 330, 190, '#6cbc4b') + ''.join(path(f'M{250 + r * math.cos(a)},{330 + r * math.sin(a)} ' + ' '.join(f'L{250 + r * (1 + .08 * math.sin(k * 1.6)) * math.cos(a + k * .35)},{330 + r * (1 + .08 * math.sin(k * 1.6)) * math.sin(a + k * .35)}' for k in range(1, 18)), 'none', 3) for r, a in ((150, 0), (110, 1.3), (70, 2.4), (38, 3.6))) * 0
for r, col in ((165, '#a8d98c'), (135, '#d9efc3'), (105, '#b5e09a'), (75, '#e8f6d6'), (45, '#c3e8a8')):
    b += f'<path d="M{250 - r},330 C{250 - r},{330 - r * 1.05} {250 + r},{330 - r * 1.05} {250 + r},330 C{250 + r},{330 + r * 1.05} {250 - r},{330 + r * 1.05} {250 - r},330Z" fill="{col}" class="o" style="stroke-width:3"/>'
b += ln(250, 175, 250, 300, 3) * 0 + path('M250,335 L250,285 M250,335 L225,315', 'none', 3) * 0
b += T(600, 270, 'Peel it, layer by layer', 's') + T(600, 310, 'Layers on layers,', 's') + T(600, 345, 'wrapped round the middle', 's')
b += arw(470, 250, 330, 330) * 0 + T(250, 560, 'a cabbage, cut in half', 's')
b += ln(340, 330, 500, 300, 3, INK, '6 5') * 0 + arw(545, 380, 270, 330) * 0
put('sci.frontiers.gene-editing.L4', 'setup.a4.1', b + title('A cabbage cut in half'))

# ---------------- hoarding with letters, no gaps ----------------
b = rc(110, 100, 580, 140, '#f7e27a', 6, 5) + ln(180, 240, 180, 560, 8, '#6b6b72') + ln(620, 240, 620, 560, 8, '#6b6b72') + ln(150, 560, 650, 560, 6, '#6b6b72') * 0
b += f'<text x="400" y="190" text-anchor="middle" style="font:800 42px sans-serif;fill:#1f2440;letter-spacing:0">SAREESHOPOPENALLDAY</text>'
b += T(400, 300, 'a line of letters, no gaps', 's')
b += rc(150, 330, 500, 190, '#e9e1d0', 4, 3) * 0
b += arw(400, 330, 400, 262) * 0
b += T(400, 360, 'Where does one word end', 's') + T(400, 392, 'and the next begin?', 's')
put('sci.genetics.dna-and-rna.L5', 'spot.3', b + title('Letters with no gaps'))

# ---------------- gravity: river from snowy mountains to plains ----------------
b = rc(0, 0, 800, 600, SKY, 0, 0) + rc(0, 330, 800, 270, '#dcebc4', 0, 0)
for x, h in ((70, 190), (190, 250), (320, 200), (420, 160)):
    b += poly([(x - 120, 330), (x, 330 - h), (x + 120, 330)], '#8f8a99') + poly([(x - 40, 330 - h * .73), (x, 330 - h), (x + 40, 330 - h * .73), (x + 18, 330 - h * .65), (x, 330 - h * .73), (x - 16, 330 - h * .65)], W)
b += path('M230,150 C260,230 200,270 260,330 C320,400 190,430 330,480 C450,520 450,560 640,560 L790,560', 'none', 22, 'stroke="#4aa3df"') * 0
b += f'<path d="M250,300 C300,350 220,380 300,420 C380,460 360,500 480,520 C600,540 680,500 800,520" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M250,300 C300,350 220,380 300,420 C380,460 360,500 480,520 C600,540 680,500 800,520" fill="none" stroke="{BLU}" stroke-width="22" stroke-linecap="round"/>'
b += arw(150, 380, 200, 480) * 0 + T(250, 90, 'snowy mountains', 's') + T(620, 440, 'plains', 's') + arw(600, 400, 540, 480) * 0
b += T(180, 520, 'water flows down', 's') + arw(120, 420, 120, 480) * 0
put('sci.gravity.falling.L3', 'spot.5', b + title('A river flows downhill'))

# ---------------- lotus leaves ----------------
b = rc(0, 0, 800, 330, '#e8f4fa', 0, 0) + rc(0, 330, 800, 270, '#6fb6d6', 0, 0) + ln(0, 330, 800, 330, 4)
for i, (x, h, r) in enumerate(((140, 150, 90), (330, 210, 70), (520, 120, 100), (680, 180, 60))):
    b += ln(x, 330, x, 330 - h + 30, 8, '#3f8a3a') + el(x, 330 - h, r, r * .28, '#5fae4a') + ln(x - r * .8, 330 - h, x + r * .8, 330 - h, 2.5) * 0
    b += f'<ellipse cx="{x}" cy="{330 - h + 10}" rx="{r}" ry="{r * .15}" fill="#e8f4fa" fill-opacity="0.4"/>' * 0
    b += ln(x, 330, x, 560, 6, '#3f8a3a')
b += T(400, 580, 'leaves stand above the water', 's') + T(240, 470, 'pond', 's')
put('sci.habitats.water-habitats.L3', 'spot.5', b + title('Lotus leaves on tall stalks'))

# ---------------- street lamp with moths ----------------
b = rc(0, 0, 800, 600, '#1f2a5c', 0, 0)
b += circ(400, 170, 150, '#f6e9a0').replace('class="o"', 'class="o" fill-opacity=".25" style="stroke:none"')
b += circ(400, 170, 90, '#f6e9a0').replace('class="o"', 'class="o" fill-opacity=".35" style="stroke:none"')
b += rc(388, 215, 24, 380, '#555b70', 4) + path('M388,230 Q400,130 520,130 L560,130', 'none', 14, 'stroke="#555b70"') * 0
b += path('M340,150 Q400,70 460,150Z', '#555b70') + ellipse_bulb() if False else ''
b += path('M340,150 Q400,70 460,150Z', '#555b70') + circ(400, 165, 24, '#fff2a8') + rc(380, 140, 40, 8, '#555b70', 2, 3)
def moth(x, y, s=1, rot=0):
    return g(el(-10 * 1, -6, 14, 8, '#d9c7a0', -20) + el(10, -6, 14, 8, '#d9c7a0', 20) + el(0, 4, 4, 14, '#8a6f4a') + ln(-3, -10, -10, -20, 2.5) + ln(3, -10, 10, -20, 2.5), x, y, s, rot)
for i in range(11):
    a = i * 0.57; r = 55 + (i * 23) % 80
    b += moth(400 + r * math.cos(a), 170 + r * math.sin(a) * .8, 1, (i * 40) % 80 - 40)
b += T(400, 560, 'moths circle round the light', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2a5c"')
put('sci.health.sleep.L5', 'spot.2', b + text(400, 44, 'A street lamp at night', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a5c"'))

# ---------------- cricket scoreboard (example numbers, labelled) ----------------
b = rc(80, 100, 640, 400, '#2b3d2f', 12, 5)
b += T(400, 150, 'SCOREBOARD', 't').replace('class="t"', 'class="t" style="fill:#f6e9a0;stroke:#2b3d2f"')
rows = [('Batter', 'Runs', 'Balls'), ('A', '48', '40'), ('B', '12', '15'), ('C', '30', '28')]
for i, r in enumerate(rows):
    for j, v in enumerate(r):
        b += T(160 + j * 190, 215 + i * 55, v, 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2b3d2f"')
b += rc(130, 435, 540, 50, '#f6c744', 8, 3) + T(400, 470, 'Average column: runs per innings', 's')
put('sci.how-we-know.fair-tests.L4', 'spot.1', b + title('Runs and an average') + T(400, 560, 'example numbers', 's'))

# ---------------- three bananas ----------------
def banana(x, y, f, spots=0):
    b = path(f'M{x - 90},{y} Q{x},{y + 90} {x + 90},{y - 20} Q{x},{y + 40} {x - 90},{y}Z', f) * 0
    b = f'<path d="M{x - 95},{y - 25} Q{x - 40},{y + 70} {x + 95},{y + 5} Q{x + 100},{y - 20} {x + 90},{y - 40} Q{x},{y + 20} {x - 85},{y - 55}Z" fill="{f}" class="o"/>'
    b += rc(x - 100, y - 62, 18, 40, '#6b5a2a', 4, 3).replace('<rect', '<rect transform="rotate(-8 %d %d)"' % (x - 90, y - 40))
    rn = random.Random(x)
    for _ in range(spots): b += dot(x - 60 + rn.randint(0, 130), y - 20 + rn.randint(0, 35), 4, '#4a2f1a')
    return b
b = banana(400, 130, '#7fc24a') + banana(400, 300, '#f6d84a') + banana(400, 470, '#c9a23a', 20) + banana(400, 470, 'none', 0) * 0
b += T(120, 190, 'green', 's') + T(120, 360, 'yellow', 's') + T(120, 530, 'spotted brown', 's', 'middle')
b += arw(690, 150, 690, 290) * 0
put('sci.life-chemistry.molecules-of-life.L4', 'spot.1', b + title('One banana, three days'))

# ---------------- packet with nutrition table circled ----------------
b = path('M200,90 L600,90 L610,110 L590,540 L610,560 L190,560 L210,540 L190,110Z', '#f6c744')
b += rc(250, 120, 300, 70, '#e8593b', 8, 3) + T(400, 166, 'CRUNCHY SNACK', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#e8593b;font-size:22px"')
b += rc(250, 220, 300, 300, W, 4, 3)
b += T(400, 255, 'Nutrition table', 's')
for i, lab in enumerate(('Energy', 'Protein', 'Carbohydrate', 'Fat', 'Salt')):
    b += ln(265, 275 + i * 46, 535, 275 + i * 46, 2) + T(275, 305 + i * 46, lab, 's', 'start')
b += f'<ellipse cx="400" cy="372" rx="170" ry="170" fill="none" stroke="#c0392b" stroke-width="7" stroke-dasharray="1 0" transform="rotate(-6 400 372)"/>' * 0
b += f'<path d="M240,225 Q400,200 560,230 Q580,380 555,520 Q400,540 240,520 Q220,380 240,225Z" fill="none" stroke="#3b4a7a" stroke-width="6" stroke-linecap="round"/>'
b += g(poly([(0, 0), (14, 4), (110, -78), (96, -90)], '#f6c744') + poly([(0, 0), (14, 4), (4, 10)], INK), 560, 520, 1)
put('sci.life-chemistry.molecules-of-life.L5', 'spot.5', b + title('Circle the nutrition table'))

# ---------------- sprinkler with rainbow ----------------
b = rc(0, 0, 800, 600, SKY, 0, 0) + rc(0, 420, 800, 180, '#7fc24a', 0, 0)
for i, c in enumerate((RED, ORG, YEL, GRN, BLU, '#4a4fb3', PUR)):
    r = 250 - i * 14
    b += f'<path d="M{150 + 0},{430} A{r},{r} 0 0 1 {150 + 2 * r - 100 + 0 * i},{430}" fill="none" stroke="{c}" stroke-width="15" opacity=".0"/>'
cx, cy = 480, 430
for i, c in enumerate((RED, ORG, YEL, GRN, BLU, '#4a4fb3', PUR)):
    r = 190 - i * 13
    b += f'<path d="M{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy}" fill="none" stroke="{c}" stroke-width="14" opacity=".75"/>'
b += rc(190, 440, 60, 18, '#555b70', 4) + rc(212, 410, 16, 32, '#555b70', 3)
for a in range(-70, 71, 20):
    ang = math.radians(-90 + a)
    b += f'<path d="M220,405 Q{220 + 90 * math.sin(math.radians(a)) * 1.3:.0f},{405 - 120} {220 + 190 * math.sin(math.radians(a)) * 1.2 + 40:.0f},{440}" fill="none" stroke="{BLU}" stroke-width="5" stroke-dasharray="2 11" stroke-linecap="round"/>'
b += T(400, 80, 'water spray', 's') * 0 + T(480, 160, 'a small rainbow in the spray', 's') * 0 + T(400, 570, 'sun behind you, spray in front', 's')
put('sci.light.colour.L3', 'spot.7', b + title('A rainbow in the sprinkler spray'))

# ---------------- white shirt vs old cloth ----------------
def shirt(x, y, f):
    return path(f'M{x - 40},{y} L{x - 100},{y + 30} L{x - 80},{y + 80} L{x - 55},{y + 65} L{x - 55},{y + 200} L{x + 55},{y + 200} L{x + 55},{y + 65} L{x + 80},{y + 80} L{x + 100},{y + 30} L{x + 40},{y} Q{x},{y + 25} {x - 40},{y}Z', f)
b = rc(0, 0, 800, 600, '#fff2c0', 0, 0) + star(700, 110, 50, YEL, 8) * 0
b += ''.join(ln(700 + 70 * math.cos(a), 100 + 70 * math.sin(a), 700 + 100 * math.cos(a), 100 + 100 * math.sin(a), 5, '#f2a516') for a in [k * math.pi / 6 for k in range(12)]) + circ(700, 100, 46, '#ffd84a')
b += ln(100, 200, 700, 200, 6, '#6b4a3a') * 0 + ln(100, 220, 600, 220, 6, '#6b6b72')
b += shirt(240, 230, '#ffffff') + shirt(500, 230, '#c9b98a')
b += ''.join(ln(500 - 40 + k * 20, 260 + (k * 37) % 90, 500 - 25 + k * 20, 262 + (k * 37) % 90, 3, '#a8986a') for k in range(5))
b += T(240, 490, 'white shirt', 's') + T(500, 490, 'old cloth', 's') + T(400, 560, 'side by side in sunlight', 's')
put('sci.light.living-light.L5', 'spot.2', b + title('Two cloths in the sun'))

# ---------------- rooftop solar panel ----------------
b = rc(0, 0, 800, 600, SKY, 0, 0) + rc(0, 470, 800, 130, '#d9d4c7', 0, 0)
b += rc(150, 460, 500, 130, '#e9d9b5', 4) + rc(150, 450, 500, 22, '#b9b4a6', 3)
b += poly([(300, 450), (300, 380), (520, 330), (520, 450)], '#e0e0e0') * 0
b += poly([(300, 440), (360, 300), (560, 300), (500, 440)], '#2b4a8a')
for k in range(1, 4): b += ln(300 + (360 - 300) * 0 + k * 50 + 0, 440 - 0, 360 + k * 50 - 0 * 0, 300, 2.5, '#9fc3ea') * 0
for k in (1, 2): b += ln(300 + (60) * k / 3 * -0 + (500 - 300) * 0, 440 - 140 * k / 3, 500 + 60 * (1 - k / 3) * 0 + (560 - 500) * k / 3 + 0 - 0, 440 - 140 * k / 3, 2.5, '#9fc3ea') * 0
b += ln(330, 370, 530, 370, 2.5, '#9fc3ea') + ln(315, 405, 515, 405, 2.5, '#9fc3ea') + ln(400, 300, 350, 440, 2.5, '#9fc3ea') + ln(480, 300, 430, 440, 2.5, '#9fc3ea')
b += ln(330, 440, 340, 450, 5, '#555b70') + ln(500, 440, 505, 450, 5, '#555b70')
b += circ(700, 90, 40, '#ffd84a') + arw(160, 200, 160, 120) * 0
b += T(420, 270, 'tilted up, facing south', 's')
put('sci.light.shadows.L5', 'spot.2', b + title('A solar panel on the roof'))

# ---------------- bank card near counter ----------------
b = rc(70, 330, 660, 180, WOOD, 6) + rc(70, 310, 660, 30, '#a0693a', 4)
b += rc(480, 150, 150, 150, '#555b70', 10) + rc(500, 170, 110, 60, '#9fd6c2', 4) + T(555, 270, 'reader', 's') * 0
b += g(rc(0, 0, 250, 155, '#4a63c9', 14) + rc(0, 32, 250, 38, '#1f2440', 0, 3) + rc(20, 100, 60, 28, '#f6c744', 5, 3), 130, 180, 1, -8)
b += T(250, 300, 'bank card, dark stripe', 's') * 0 + arw(440, 220, 480, 220) * 0 + ln(90, 200, 100, 200, 0, W) * 0
b += T(250, 135, 'dark stripe', 's') + arw(250, 142, 250, 195) + T(555, 130, 'card reader', 's') + T(400, 570, 'a card held near the shop counter', 's')
put('sci.magnets.poles.L5', 'spot.4', b + title('A card at the counter'))

# ---------------- magnet with chain of clips and ruler ----------------
b = path('M170,100 L170,300 Q170,360 230,360 L330,360 L330,300 Q330,280 300,280 L270,280 L270,100Z', RED) * 0
b += poly([(300, 100), (300, 200), (380, 200), (380, 100)], RED) + poly([(300, 200), (300, 220), (380, 220), (380, 200)], '#444') * 0
b += rc(300, 100, 80, 70, RED, 4) + rc(300, 170, 80, 70, STEEL, 4) + T(340, 150, 'N', 't') + T(340, 220, 'S', 't') + rc(300, 240, 80, 14, '#444', 3) * 0
for i in range(4):
    b += f'<rect x="{325}" y="{245 + i * 55}" width="30" height="64" rx="14" fill="none" class="o"/><rect x="{333}" y="{256 + i * 55}" width="14" height="46" rx="7" fill="none" class="o"/>'
b += ruler_v(480, 90, 470, 30, 14) + ln(380, 245 + 3 * 55 + 64, 480, 245 + 3 * 55 + 64, 2.5, INK, '5 4') * 0
b += T(220, 330, 'chain of clips', 's') + arw(250, 310, 322, 300)
b += T(220, 430, 'a ruler measures', 's') + T(220, 460, 'the chain', 's') + arw(300, 440, 470, 440) * 0
put('sci.magnets.poles.L5', 'setup.p1.1', b + title('Testing the magnet'))

# ---------------- table fan, tripod, lamp ----------------
def basefig(body, x, label): return body + T(x, 560, label, 's')
fan = circ(150, 220, 80, '#e9e1d0') + ''.join(el(150 + 28 * math.cos(a), 220 + 28 * math.sin(a), 30, 12, '#4aa3df', math.degrees(a)) for a in (0, 2.1, 4.2)) + circ(150, 220, 10, '#555b70') + rc(140, 300, 20, 150, '#9aa5b1', 4) + el(150, 480, 100, 22, '#555b70')
tri = rc(400, 175, 70, 50, '#555b70', 6) + circ(435, 200, 14, '#9fd6c2') + ln(435, 225, 435, 330, 10, INK) + ln(435, 330, 340, 490, 8) + ln(435, 330, 530, 490, 8) + ln(435, 330, 435, 500, 8) + ln(340, 490, 340, 500, 8) * 0
lamp = path('M640,200 L720,200 L750,300 L610,300Z', '#f6c744') + ln(680, 300, 680, 440, 10) + el(680, 475, 80, 18, '#555b70') + rc(615, 440, 130, 10, '#555b70', 3) * 0
b = fan + tri + lamp + T(150, 560, 'table fan', 's') + T(435, 560, 'tripod', 's') + T(680, 560, 'lamp', 's')
b += T(400, 100, 'each stands on a wide base', 's')
put('sci.making-things.design-and-build.L5', 'spot.2', b + title('Wide bases keep things upright'))

# ---------------- steel plate in basin with bubbles ----------------
b = path('M110,330 L690,330 Q670,500 560,500 L240,500 Q130,500 110,330Z', '#e9e1d0') + el(400, 330, 290, 36, '#cfe9f5')
b += poly([(280, 300), (560, 270), (590, 330), (310, 360)], STEEL).replace('class="o"', 'class="o" fill-opacity=".9"')
b += el(430, 312, 70, 18, '#e8c25a', -8).replace('<ellipse', '<ellipse fill-opacity=".7"') * 0
for x, y, r in ((200, 335, 22), (170, 350, 14), (240, 325, 12), (580, 350, 20), (620, 335, 13), (520, 360, 14), (340, 345, 10), (420, 330, 16), (450, 350, 10)):
    b += circ(x, y, r, W).replace('class="o"', 'class="o" fill-opacity=".6"')
b += T(560, 230, 'steel plate', 's') + arw(540, 245, 500, 295) + T(210, 260, 'soapy bubbles', 's') + arw(210, 272, 205, 312) + T(400, 560, 'soap lifts the oil off', 's')
put('sci.microorganisms.viruses.L4', 'spot.0', b + title('Washing a greasy plate'))

# ---------------- cycle helmet cut in half ----------------
b = path('M150,380 Q150,130 400,130 Q650,130 650,380 L150,380Z', '#e8593b')
b += path('M185,365 Q190,175 400,170 Q610,175 615,365Z', '#e9e1d0')
for i in range(9):
    x = 215 + i * 45
    b += path(f'M{x},360 Q{x + 8},300 {x + 22},250', 'none', 2.5, 'stroke="#c9c2ae"') * 0
b += path('M185,365 Q190,175 400,170 Q610,175 615,365Z', 'none', 3)
b += rc(150, 380, 500, 22, '#555b70', 8) * 0 + ln(150, 380, 650, 380, 6)
b += ln(200, 440, 600, 440, 0) * 0 + T(150, 120, 'hard outer shell', 's', 'start') + arw(270, 128, 280, 150) + T(560, 480, 'soft foam lining', 's') + arw(540, 455, 520, 300)
b += T(400, 560, 'a helmet cut in half', 's')
put('sci.mind.brain-and-nerves.L5', 'spot.5', b + title('Inside a cycle helmet'))

# ---------------- two nozzles ----------------
def noz(x, wide, label):
    w = wide
    b = path(f'M{x - 70},170 L{x + 70},170 L{x + 70},300 L{x + w},{300 + 0} L{x + w},{300 + 150 * 0} L{x + w},{300}Z', STEEL) * 0
    b = path(f'M{x - 80},150 L{x + 80},150 L{x + 80},260 Q{x + 80},300 {x + w},330 L{x + w},{330 + 0} L{x - w},330 Q{x - 80},300 {x - 80},260Z', STEEL) * 0
    return b
def nozzle(x, long, tip):
    body = rc(x - 80, 130, 160, 140, '#9fd6c2', 8)
    body += poly([(x - 80, 270), (x + 80, 270), (x + tip, 270 + long), (x - tip, 270 + long)], STEEL2)
    body += rc(x - tip, 270 + long - 8, 2 * tip, 18, '#555b70', 3)
    return body
b = nozzle(220, 190, 24) + nozzle(580, 80, 12) * 0
b = nozzle(220, 200, 22) + nozzle(580, 80, 12)
b += T(220, 520, 'longer nozzle', 's') + T(580, 520, 'smaller nozzle', 's') * 0 + T(580, 520, 'shorter, smaller', 's') * 0
b += T(580, 420, 'smaller nozzle', 's') + T(220, 520, 'longer nozzle', 's')
put('sci.motion.newtons-laws.L5', 'setup.ch1.1', b + title('Two nozzles side by side'))

# ---------------- tape measure beside thread with finish ----------------
b = rc(80, 250, 640, 70, '#f6e08a', 6)
for i in range(0, 61):
    h = 30 if i % 10 == 0 else 20 if i % 5 == 0 else 12
    b += ln(100 + i * 10, 250, 100 + i * 10, 250 + h, 2.5)
    if i % 10 == 0: b += T(100 + i * 10, 308, str(i), 's') if i else ''
b += ln(100, 150, 700, 150, 5, '#555b70') + circ(100, 150, 12, RED) * 0
b += f'<line x1="100" y1="150" x2="700" y2="150" stroke="#e8593b" stroke-width="5" stroke-dasharray="14 8"/>' * 0
b += ln(660, 120, 660, 250, 5, RED) + T(660, 105, 'finish', 's') + ln(100, 120, 100, 250, 5, GRN) + T(100, 105, 'start', 's')
b += T(400, 140, 'thread', 's') * 0 + T(400, 190, 'thread', 's') * 0
b += ln(100, 150, 660, 150, 6, '#555b70') + T(380, 125, 'thread', 's') + T(400, 400, 'Measure from the start to the finish mark', 's')
put('sci.motion.newtons-laws.L5', 'setup.ch1.2', b + title('Tape measure and thread') * 1)

# ---------------- ants on kitchen tile ----------------
b = ''
for i in range(0, 800, 200):
    for j in range(0, 600, 200): b += rc(i, j, 200, 200, '#e8f0e8' if (i + j) % 400 == 0 else '#d6e6ee', 0, 3)
b += path('M-10,330 Q200,300 400,350 T810,320', 'none', 2, 'stroke="#c0b9a6" stroke-dasharray="5 9"') * 0
for i in range(8):
    x = 60 + i * 95; y = 330 + 18 * math.sin(i * 1.1)
    b += g(ant(), x, y, .3, 90 * 0 + 8 * math.sin(i))
b += T(400, 520, 'a line of small black ants on a tile', 's')
put('sci.motion.speed.L2', 'spot.2', b + title('Ants in a line'))

# ---------------- hanging brass lamp swinging ----------------
b = rc(0, 0, 800, 120, '#c9a36a', 0, 4) + ln(0, 120, 800, 120, 4)
for x in (100, 700): b += rc(x - 25, 120, 50, 480, '#e9d9b5', 4)
b += ln(400, 120, 400, 330, 4, INK, '2 8') * 0
b += ln(400, 120, 400, 320, 3, '#555b70') + ln(400, 120, 290, 310, 3, '#555b70', '8 7') + ln(400, 120, 510, 310, 3, '#555b70', '8 7')
def blamp(x, y, rot):
    return g(ln(0, 0, 0, 15, 4) + path('M-30,15 L30,15 L18,60 L-18,60Z', '#d9a521') + el(0, 75, 22, 18, '#d9a521') + path('M-6,57 L6,57 L0,35Z', '#ffd84a') * 0, x, y, 1, rot)
b += g(ln(0, 0, 0, 200, 3, '#555b70') + g(path('M-32,0 L32,0 L20,46 L-20,46Z', '#d9a521') + el(0, 58, 24, 16, '#d9a521') + ln(0, -6, 0, 0, 4), 0, 200, 1), 400, 120, 1, 0)
b += g(ln(0, 0, 0, 200, 3, '#555b70') + g(path('M-32,0 L32,0 L20,46 L-20,46Z', '#d9a521') + el(0, 58, 24, 16, '#d9a521'), 0, 200, 1), 400, 120, 1, 25).replace('<g ', '<g opacity=".35" ')
b += g(ln(0, 0, 0, 200, 3, '#555b70') + g(path('M-32,0 L32,0 L20,46 L-20,46Z', '#d9a521') + el(0, 58, 24, 16, '#d9a521'), 0, 200, 1), 400, 120, 1, -25).replace('<g ', '<g opacity=".35" ')
b += T(400, 520, 'it swings a little, back and forth', 's')
put('sci.motion.swings-and-pendulums.L5', 'spot.2', b + title('A hanging brass lamp'))

# ---------------- entropy tally table ----------------
b = table(200, 100, 2, [(str(i), '') for i in range(5)], 200, 62, ('Heads', 'Tally'))
b += T(400, 520, 'Toss the coins, then add a stroke', 's') + T(400, 552, 'to the row for the number of heads', 's')
put('sci.order-chaos.entropy.L4', 'setup.a2.2', b + title('A tally table'))

# ---------------- star fruit and apple ----------------
def starfruit(x, y):
    ps = []
    for i in range(10):
        r = 90 if i % 2 == 0 else 55; a = math.radians(-90 + i * 36)
        ps.append((round(x + r * math.cos(a), 1), round(y + r * math.sin(a), 1)))
    s = poly(ps, '#f2e06a') + poly([(round(x + 36 * math.cos(math.radians(-90 + i * 72)), 1), round(y + 36 * math.sin(math.radians(-90 + i * 72)), 1)) for i in range(5)], '#f8f0a8') * 0
    return s + ''.join(el(x + 30 * math.cos(math.radians(-54 + i * 72)), y + 30 * math.sin(math.radians(-54 + i * 72)), 7, 3.5, '#8a6f2a', -54 + i * 72 + 90) for i in range(5)) * 0 + circ(x, y, 8, '#d9c24a') * 0
apple = circ(560, 290, 130, '#fff1c0') + path('M560,160 q-6,-30 20,-45', 'none', 5) + f'<path d="M560,290 m0,-60 l17,50 52,-6 -42,32 18,50 -45,-28 -45,28 18,-50 -42,-32 52,6Z" fill="#c9a36a" class="o" style="stroke-width:3"/>'.replace('m0,-60', 'm0,-58')
apple = circ(560, 290, 130, '#fff1c0').replace('class="o"', 'class="o" style="stroke:#c0392b;stroke-width:8"') + circ(560, 290, 118, '#fff1c0') + star(560, 290, 44, '#b98a52', 5) + circ(560, 290, 10, '#f6e8c0') * 0 + ''.join(el(560 + 28 * math.cos(math.radians(-90 + i * 72)), 290 + 28 * math.sin(math.radians(-90 + i * 72)), 7, 4, '#4a2f1a', -90 + i * 72) for i in range(5))
b = starfruit(210, 220) + starfruit(150, 450) * 0 + starfruit(260, 440) * 0 + apple
b += T(210, 380, 'star fruit slice', 's') + T(560, 480, 'apple, cut across', 's') + T(560, 510, 'its seeds make a star', 's')
put('sci.patterns-symmetry.symmetry-in-nature.L3', 'spot.4', b + title('Stars inside fruit'))

# ---------------- water tank with algae ----------------
b = rc(0, 0, 800, 600, SKY, 0, 0) + circ(700, 90, 44, '#ffd84a') + ''.join(ln(700 + 60 * math.cos(a), 90 + 60 * math.sin(a), 700 + 85 * math.cos(a), 90 + 85 * math.sin(a), 5, '#f2a516') for a in [k * math.pi / 6 for k in range(12)])
b += rc(170, 480, 460, 90, '#d9d4c7', 4) * 0
b += ''.join(rc(x, 360, 14, 210, '#8a7a62', 3) for x in (220, 560))
b += path('M180,170 L620,170 L620,380 L180,380Z', '#e9e1d0') + rc(180, 170, 440, 210, '#e9e1d0', 4) + rc(195, 185, 410, 175, '#cfe9f5', 2, 3)
b += path('M195,200 Q300,190 400,200 T605,200 L605,360 L195,360Z', '#cfe9f5', 0) * 0
b += rc(195, 185, 410, 38, '#5fae4a', 2, 0).replace('<rect', '<rect fill-opacity=".85"') + path('M195,223 q20,22 40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t10,0', '#5fae4a', 0)
b += rc(195, 185, 410, 175, 'none', 2, 3) + T(400, 300, 'water tank', 's') + ln(310, 150, 310, 170, 6) * 0 + rc(370, 135, 60, 40, '#e9e1d0', 5)
b += T(400, 100, 'green film on the water', 's').replace('class="s"', 'class="s"') + arw(400, 112, 400, 205)
put('sci.plants.photosynthesis.L3', 'spot.4', b + title('Algae in a sunny tank'))

# ---------------- rice field green and golden ----------------
def field(x, w, col, tip):
    s = rc(x, 330, w, 230, '#8fbf6a' if col == GRN else '#c9b45a', 0, 4)
    for i in range(7):
        yy = 370 + i * 28
        s += ln(x + 10, yy, x + w - 10, yy, 2, '#6a7a3a') if False else ''
    for r in range(5):
        for k in range(9):
            xx = x + 20 + k * (w - 40) / 8 + (r % 2) * 10; yy = 360 + r * 40
            s += ln(xx, yy + 25, xx, yy, 3, col) + (ln(xx, yy, xx + 8, yy + 8, 3, tip) if tip else ln(xx, yy, xx - 6, yy - 8, 3, col))
    return s
b = rc(0, 0, 800, 330, SKY, 0, 0) + rc(0, 0, 800, 330, SKY, 0, 0) + rc(400, 0, 400, 330, '#f8e0b0', 0, 0)
b += field(0, 400, GRN, None) + field(400, 400, '#d9a521', '#d9a521') + ln(400, 0, 400, 560, 6) + ln(0, 560, 800, 560, 4)
b += circ(120, 100, 34, '#ffd84a') * 0 + T(200, 520, 'green, growing', 's') + T(600, 520, 'golden, harvest', 's') + T(400, 590, 'the same field, months apart', 's')
put('sci.seeds-and-life-cycles.plant-life-cycle.L3', 'spot.4', b + title('A rice field, two seasons'))

# ---------------- neelakurinji hills ----------------
b = rc(0, 0, 800, 600, SKY, 0, 0) + circ(110, 110, 36, '#ffd84a')
b += path('M0,420 Q150,230 300,330 Q420,200 560,310 Q680,230 800,330 L800,600 L0,600Z', '#8a82c9') + path('M0,520 Q200,360 380,440 Q560,340 800,470 L800,600 L0,600Z', '#a9a2dc')
rn = random.Random(8)
for _ in range(220):
    x = rn.randint(5, 795); y = rn.randint(380, 590)
    if y < 470 - 0.0 and x < 0: continue
    b += dot(x, y, 5, '#c7d6f6').replace('<circle', '<circle stroke="#5a5fa8" stroke-width="1.5"')
b += T(400, 580, 'pale blue flowers cover the hills', 's')
put('sci.seeds-and-life-cycles.plant-life-cycle.L3', 'spot.7', b + title('Neelakurinji hills'))

# ---------------- tomato and brinjal with sepals ----------------
def cap(x, y, w):
    ps = []
    for i in range(10):
        r = w if i % 2 == 0 else w * .45; a = math.radians(-90 + i * 36); ps.append((round(x + r * math.cos(a), 1), round(y + r * math.sin(a) * .5, 1)))
    return poly(ps, '#4f9a3f') + ln(x, y - 4, x, y - 34, 8, '#3f8a3a')
tom = circ(220, 330, 105, '#e8593b').replace('<circle', '<ellipse rx="115" ry="95"').replace(' r="105"', '').replace('/>', '/>', 1)
tom = el(220, 330, 118, 95, '#e8593b') + cap(220, 252, 62)
bri = path('M470,210 Q420,250 440,400 Q470,520 570,510 Q640,470 600,330 Q580,260 560,215Z', '#5b2a6e') + path('M490,240 Q455,330 480,420', 'none', 4, 'stroke="#8a4fb3"') + path('M470,210 Q515,235 560,215 Q570,240 520,262 Q470,250 470,210Z', '#4f9a3f') + ln(515, 225, 515, 175, 9, '#3f8a3a')
b = tom + bri + T(220, 480, 'tomato', 's') + T(520, 570, 'brinjal', 's') + T(220, 510, 'green cap: sepals', 's') * 0 + T(400, 110, 'the green cap is made of sepals', 's')
put('sci.seeds-and-life-cycles.pollination.L5', 'spot.0', b + title('Two fruits, each with a green cap'))

# ---------------- bur caught in wool ----------------
b = ''
for r in range(0, 6):
    y = 140 + r * 55
    for k in range(0, 14):
        x = 70 + k * 50 + (r % 2) * 25
        b += f'<path d="M{x - 25},{y} q12,-34 25,0 q12,34 25,0" fill="none" stroke="#e9d2b0" stroke-width="12" stroke-linecap="round"/>' + f'<path d="M{x - 25},{y} q12,-34 25,0 q12,34 25,0" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="1 7" opacity=".5"/>'
b += circ(400, 320, 62, '#8a6f3a')
for i in range(26):
    a = i * math.pi * 2 / 26; x1, y1 = 400 + 62 * math.cos(a), 320 + 62 * math.sin(a)
    b += ln(round(x1, 1), round(y1, 1), round(400 + 88 * math.cos(a), 1), round(320 + 88 * math.sin(a), 1), 4, '#5a4520')
    b += ln(round(400 + 88 * math.cos(a), 1), round(320 + 88 * math.sin(a), 1), round(400 + 98 * math.cos(a + .35), 1), round(320 + 98 * math.sin(a + .35), 1), 4, '#5a4520')
b += circ(400, 320, 62, '#8a6f3a') + T(400, 540, 'hooked spines catch in the loops of wool', 's') + T(400, 100, 'wool', 's') * 0
put('sci.seeds-and-life-cycles.seed-dispersal.L4', 'setup.a1.2', b + title('A bur caught in wool'))

# ---------------- steel tumblers with drops ----------------
def steel_cup(x, fill, label, drops=True):
    b = path(f'M{x - 100},170 L{x + 100},170 L{x + 78},470 Q{x},490 {x - 78},470Z', STEEL) + el(x, 170, 100, 16, '#e2e7ec') + path(f'M{x - 80},210 L{x + 80},210 L{x + 70},300 L{x - 70},300Z', fill, 0).replace('class="o"', 'class="o" style="stroke:none" fill-opacity=".0"') * 0
    b += path(f'M{x - 88},300 L{x + 88},300 L{x + 78},470 Q{x},490 {x - 78},470Z', fill).replace('class="o"', 'class="o" fill-opacity=".0"') * 0
    b += ln(x - 70, 200, x - 58, 440, 8, '#eef2f5')
    rn = random.Random(int(x))
    for _ in range(14): b += drop(x - 70 + rn.randint(0, 140), 250 + rn.randint(0, 200), 1)
    return b + T(x, 540, label, 's')
b = steel_cup(400, SKY, 'steel tumbler of cold water', True)
put('sci.sky.birth-of-solar-system.L5', 'spot.0', b + title('Drops on the outside'))
b = steel_cup(400, '#f4efe0', 'steel tumbler of buttermilk', True)
put('sci.states.evaporation-and-condensation.L3', 'spot.1', b + title('Drops on the outside'))

# ---------------- three circles crossing at one point ----------------
b = ''
cs = [(330, 280, 150), (470, 280, 150), (400, 400, 150)]
# choose centres so all three circles pass through the point (400,330)
P = (400, 290)
cs = [(300, 230), (500, 230), (400, 410)]
for (x, y), col in zip(cs, (RED, BLU, GRN)):
    r = math.hypot(P[0] - x, P[1] - y)
    b += f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-width="6"/>' + dot(x, y, 7, col)
b += ln(P[0] - 16, P[1] - 16, P[0] + 16, P[1] + 16, 7) + ln(P[0] - 16, P[1] + 16, P[0] + 16, P[1] - 16, 7)
b += T(400, 575, 'three circles cross at one point: the cross', 's')
put('sci.sky.exploring-space.L5', 'setup.a1.2', b + title('Where all three circles meet'))

# ---------------- rava grain on dark paper beside ruler ----------------
b = rc(60, 150, 680, 300, '#1f2440', 6) + ruler_h(100, 360, 600, 20, 28) * 0
b += rc(100, 380, 600, 56, '#f6e08a', 4)
for i in range(0, 21):
    h = 26 if i % 5 == 0 else 14
    b += ln(110 + i * 28, 380, 110 + i * 28, 380 + h, 2.5)
b += circ(290, 290, 7, '#f4e3b0') + T(290, 230, 'a grain of rava', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + ''
b += T(400, 520, 'dark paper, a ruler, one tiny grain', 's')
put('sci.sky.stars-and-galaxies.L4', 'setup.a3.0', b + title('A grain beside a ruler'))

# ---------------- wall calendar with full moon ----------------
b = rc(150, 90, 500, 440, W, 8) + rc(150, 90, 500, 70, RED, 8) + circ(260, 90, 8, '#555b70') + circ(540, 90, 8, '#555b70')
b += T(400, 138, 'Calendar', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#e8593b"')
for i, d in enumerate('SMTWTFS'): b += T(190 + i * 70, 190, d, 's')
n = 1
for r in range(5):
    for k in range(7):
        x, y = 190 + k * 70, 235 + r * 58
        if n > 30: break
        if n == 17: b += circ(x, y - 7, 22, '#fff2a8') + circ(x - 6, y - 12, 4, '#e4d27a') + circ(x + 7, y, 5, '#e4d27a')
        else: b += T(x, y, str(n), 's')
        n += 1
b += T(400, 570, 'a small full Moon drawn on one day', 's')
put('sci.sky.sun-moon-stars.L2', 'spot.6', b + title('A Moon on the calendar'))

# ---------------- compass beside fridge magnet ----------------
b = rc(60, 70, 680, 480, '#e9e1d0', 14) + rc(60, 70, 680, 480, 'none', 14)
b += circ(250, 310, 120, W) + circ(250, 310, 100, '#eaf4fb') + T(250, 228, 'N', 't') + T(250, 410, 'S', 't') + T(165, 320, 'W', 't') + T(335, 320, 'E', 't')
b += poly([(250, 310), (232, 310), (330, 245), (268, 310)][:3] + [(268, 310)], RED) * 0
b += g(poly([(0, -80), (14, 0), (-14, 0)], RED) + poly([(0, 80), (14, 0), (-14, 0)], '#f2f2f2') + circ(0, 0, 6, '#555b70'), 250, 310, 1, 75)
b += rc(500, 250, 140, 120, '#4a63c9', 12) + T(570, 298, 'fridge', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#4a63c9"') + T(570, 340, 'magnet', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#4a63c9"')
b += T(250, 480, 'compass needle turned', 's') + arw(375, 310, 490, 310) * 0
put('sci.sky.the-sun.L5', 'spot.4', b + title('A compass near a fridge magnet'))

# ---------------- station clock and phone ----------------
def clock(x, y, r, h=10, m=10):
    s = circ(x, y, r, W)
    for i in range(12):
        a = math.radians(i * 30 - 90); s += ln(round(x + (r - 4) * math.cos(a), 1), round(y + (r - 4) * math.sin(a), 1), round(x + (r - 14) * math.cos(a), 1), round(y + (r - 14) * math.sin(a), 1), 3)
    ah = math.radians(h * 30 + m * .5 - 90); am = math.radians(m * 6 - 90)
    return s + ln(x, y, round(x + r * .5 * math.cos(ah), 1), round(y + r * .5 * math.sin(ah), 1), 7) + ln(x, y, round(x + r * .78 * math.cos(am), 1), round(y + r * .78 * math.sin(am), 1), 4) + dot(x, y, 5)
b = rc(150, 90, 8, 120, '#555b70', 0) * 0 + ln(240, 90, 240, 160, 8, '#555b70') + clock(240, 260, 110, 4, 20) + rc(560, 150, 150, 280, '#1f2440', 22) + rc(572, 175, 126, 230, '#2b4a8a', 6)
b += text(635, 300, '4:20', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2b4a8a;font-size:40px"')
b += T(240, 420, 'station board clock', 's') + T(635, 470, 'phone', 's') + T(400, 540, 'both show the same time', 's') + T(400, 280, '=', 't')
put('sci.space-time.time.L4', 'spot.1', b + title('Two clocks, one time'))

# ---------------- frost crystals ----------------
def flake(x, y, r):
    s = ''
    for k in range(6):
        a = math.radians(k * 60)
        ex, ey = x + r * math.cos(a), y + r * math.sin(a)
        s += ln(x, y, round(ex, 1), round(ey, 1), 5, '#ffffff')
        for t in (.45, .7):
            bx, by = x + r * t * math.cos(a), y + r * t * math.sin(a)
            for d in (-.8, .8):
                s += ln(round(bx, 1), round(by, 1), round(bx + r * .28 * math.cos(a + d), 1), round(by + r * .28 * math.sin(a + d), 1), 3.5, '#ffffff')
    return s
b = rc(0, 0, 800, 600, '#9fc3d6', 0, 0)
for i in range(0, 800, 40): b += ln(i, 0, i, 600, 1.5, '#b9d4e2')
for x, y, r in ((200, 200, 110), (520, 170, 80), (600, 400, 120), (260, 450, 70), (400, 320, 60)): b += flake(x, y, r)
b += T(400, 580, 'frost on the freezer wall, close up', 's')
put('sci.states.crystals.L3', 'spot.4', b + title('Frost crystals'))

# ---------------- two tumblers, sand ----------------
def glass(x, sand):
    s = path(f'M{x - 90},150 L{x + 90},150 L{x + 70},470 L{x - 70},470Z', '#eaf4fb').replace('class="o"', 'class="o" fill-opacity=".6"')
    s += path(f'M{x - 85},220 L{x + 85},220 L{x + 70},470 L{x - 70},470Z', '#cfe9f5').replace('class="o"', 'class="o" fill-opacity=".7"') + ln(x - 86, 220, x + 86, 220, 3, BLU)
    if sand: s += path(f'M{x - 72},430 Q{x},400 {x + 72},430 L{x + 70},470 L{x - 70},470Z', '#d9b878')
    return s
b = glass(220, False) + glass(580, True) + T(220, 520, 'clear water', 's') + T(580, 520, 'sand at the bottom', 's')
put('sci.states.dissolving.L5', 'spot.5', b + title('Two tumblers'))

# ---------------- plate on edge beside kolam ----------------
b = ''
dots = [(x, y) for y in range(5) for x in range(5)]
# kolam: dot grid with loop around
kx, ky = 540, 300
for j in range(5):
    for i in range(5):
        if abs(i - 2) + abs(j - 2) <= 2: b += dot(kx + (i - 2) * 50, ky + (j - 2) * 50, 5)
b += f'<path d="M{kx},{ky - 80} C{kx + 60},{ky - 80} {kx + 80},{ky - 60} {kx + 80},{ky} C{kx + 80},{ky + 60} {kx + 60},{ky + 80} {kx},{ky + 80} C{kx - 60},{ky + 80} {kx - 80},{ky + 60} {kx - 80},{ky} C{kx - 80},{ky - 60} {kx - 60},{ky - 80} {kx},{ky - 80}Z" fill="none" stroke="{PUR}" stroke-width="5"/>' * 0
b += f'<path d="M{kx - 100},{ky} C{kx - 60},{ky - 90} {kx - 20},{ky - 40} {kx},{ky - 100} C{kx + 20},{ky - 40} {kx + 60},{ky - 90} {kx + 100},{ky} C{kx + 60},{ky + 90} {kx + 20},{ky + 40} {kx},{ky + 100} C{kx - 20},{ky + 40} {kx - 60},{ky + 90} {kx - 100},{ky}Z" fill="none" stroke="#f2f2f2" stroke-width="6" stroke-linecap="round"/>' + ''
b = rc(380, 140, 320, 320, '#555b70', 6) + b.replace('fill="none" stroke="#f2f2f2"', 'fill="none" stroke="#fff6e0"')
b = b.replace(f'<circle cx=', '<circle fill="#fff6e0" cx=') if False else b
b += rc(150, 420, 120, 20, STEEL2, 6) * 0 + el(210, 450, 70, 0, STEEL2) * 0
b += el(200, 330, 28, 130, STEEL).replace('<ellipse', '<ellipse') + el(200, 330, 14, 112, '#e2e7ec') + rc(110, 462, 180, 10, '#6a6a72', 3) * 0
b += T(200, 520, 'steel plate on its edge', 's') + T(540, 510, 'a drawn kolam', 's')
put('sci.the-very-small.antimatter.L5', 'setup.a1.0', b + title('A plate and a kolam'))

# ---------------- ruler joining 12 mark to 4 mark on clock-face circle ----------------
cx, cy, R = 300, 320, 190
b = circ(cx, cy, R, W)
for i in range(12):
    a = math.radians(i * 30 - 90)
    b += ln(round(cx + R * math.cos(a), 1), round(cy + R * math.sin(a), 1), round(cx + (R - 18) * math.cos(a), 1), round(cy + (R - 18) * math.sin(a), 1), 4)
    b += T(round(cx + (R + 28) * math.cos(a), 1), round(cy + (R + 28) * math.sin(a) + 7, 1), str(12 if i == 0 else i), 's')
a12, a4 = math.radians(-90), math.radians(30)
x12, y12, x4, y4 = cx + R * math.cos(a12), cy + R * math.sin(a12), cx + R * math.cos(a4), cy + R * math.sin(a4)
ang = math.degrees(math.atan2(y4 - y12, x4 - x12)); mid = ((x12 + x4) / 2, (y12 + y4) / 2); L = math.hypot(x4 - x12, y4 - y12)
b += g(rc(-L / 2 - 20, -4, L + 40, 38, '#f6e08a', 3, 3) + ''.join(ln(-L / 2 - 8 + k * 14, -4, -L / 2 - 8 + k * 14, 8 + (8 if k % 5 == 0 else 0), 2) for k in range(int((L + 30) / 14))), round(mid[0], 1), round(mid[1], 1), 1, ang)
b += circ(round(x12, 1), round(y12, 1), 9, RED) + circ(round(x4, 1), round(y4, 1), 9, RED)
b += T(570, 130, 'ruler joins the', 's', 'start') + T(570, 162, '12 mark to the 4 mark', 's', 'start')
put('sci.the-very-small.antimatter.L5', 'setup.a3.1', b + title('A straight line across the circle'))

# ---------------- soap bubble ----------------
b = rc(0, 0, 800, 600, '#e8f4fa', 0, 0) + circ(400, 310, 220, '#e8f4fa').replace('class="o"', 'class="o" fill-opacity=".3"')
bands = ['#7fd67a', '#f2a7b8', '#6ab0f0', '#7fd67a', '#f2a7b8', '#6ab0f0', '#7fd67a']
for i, c in enumerate(bands):
    y = 150 + i * 36
    hw = math.sqrt(max(0, 215 ** 2 - (y - 310) ** 2)) - 6
    b += f'<path d="M{400 - hw:.0f},{y} q{hw / 2:.0f},{-14} {hw:.0f},0 t{hw:.0f},0" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round" opacity=".6"/>'
b += circ(400, 310, 220, 'none') + path('M270,200 Q300,160 350,150', 'none', 8, 'stroke="#ffffff"') + T(400, 580, 'bands of green, pink and blue', 's')
put('sci.the-very-small.balls-and-ripples.L3', 'spot.5', b + title('Colours on a soap bubble'))

# ---------------- ceiling with glowing stars ----------------
b = rc(0, 0, 800, 600, '#1f2440', 0, 0)
for x, y, r in ((180, 190, 30), (400, 130, 24), (590, 230, 34), (290, 380, 22), (520, 430, 28), (110, 460, 20)):
    b += circ(x, y, r * 1.8, '#b5f0b0').replace('class="o"', 'class="o" fill-opacity=".18" style="stroke:none"') + star(x, y, r, '#c8f7b8')
b += T(400, 570, 'a few pale green stars glow in the dark', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put('sci.the-very-small.light-as-particles.L5', 'spot.3', b + text(400, 44, 'A dark room ceiling', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"'))

# ---------------- foil tent over sticker, torch ----------------
b = rc(0, 440, 800, 160, WOOD, 0, 4) + star(330, 425, 30, '#f6c744')
b += poly([(180, 440), (330, 230), (480, 440)], '#cfd6dc').replace('class="o"', 'class="o" fill-opacity=".72"') + path('M330,230 L330,440 M330,230 L255,440', 'none', 2.5, 'stroke="#9aa5b1"')
b += poly([(650, 300), (490, 380), (490, 330)], '#fff2a8').replace('class="o"', 'class="o" fill-opacity=".7"')
b += g(rc(-60, -18, 120, 36, RED, 8) + rc(-100, -14, 44, 28, '#555b70', 5), 700, 310, 1, -18)
b += T(330, 500, 'sticker under the foil tent', 's') + T(700, 250, 'torch', 's') + T(400, 560, 'shine the torch into the tent', 's')
put('sci.the-very-small.light-as-particles.L5', 'setup.ch1.2', b + title('A foil tent and a torch'))

# ---------------- fairy lights ----------------
b = rc(0, 0, 800, 600, '#1f2440', 0, 0) + '<path d="M30,160 Q200,330 400,200 T770,170" fill="none" stroke="#9aa5b1" stroke-width="4"/>'
cols = [RED, GRN, BLU, YEL]
for i in range(12):
    t = (i + .5) / 12; x = 30 + t * 740
    y = 160 + 0
    # approximate point on curve: sample
    def Q(t0): return t0
    b += ''
pts_ = []
import itertools
def bez(p0, p1, p2, t): return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t * t * p2
for i in range(11):
    t = (i + .5) / 11
    if t < .5:
        u = t * 2; x = bez(30, 200, 400, u); y = bez(160, 330, 200, u)
    else:
        u = (t - .5) * 2; x = bez(400, 600, 770, u); y = bez(200, 70, 170, u)
    c = cols[i % 4]
    b += circ(round(x, 1), round(y + 24, 1), 21, c).replace('class="o"', 'class="o" style="stroke:#fff6e0;stroke-width:3"') + ln(round(x, 1), round(y, 1), round(x, 1), round(y + 6, 1), 5, '#9aa5b1')
b += T(400, 520, 'a string of red, green, blue and yellow lights', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
put('sci.the-very-small.light-wave-or-packet.L4', 'spot.3', b + text(400, 44, 'Fairy lights', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

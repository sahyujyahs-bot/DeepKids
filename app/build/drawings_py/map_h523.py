"""Code-drawn set-up and spot-it pictures (batch h523): single objects, simple tools, tables and plans.
Tables show only headings and the layout; no results are invented (examples are marked).
python3 app/build/drawings_py/map_h523.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

CREAM, W = '#fff6e0', '#ffffff'
GREEN, DG, RED, ORG, YEL, BLUE, LB = '#5fae4a', '#3f8a3a', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#bfe3f5'
BROWN, TAN, GREY, STEEL, WOOD = '#a0693a', '#e3d3a0', '#b9b4a6', '#c9d1d9', '#c98f55'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def sw(w): return f' stroke-width="{w}"'
def R(x, y, w, h, f, rx=0, s=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, s=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{s}" {extra}/>'
def E(x, y, rx, ry, f, s=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{s}" transform="rotate({rot} {x} {y})" {extra}/>'
def P(ps, f, s=4, extra=''): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" stroke="{INK}" stroke-width="{s}" stroke-linejoin="round" {extra}/>'
def L(x1, y1, x2, y2, s=4, col=INK, extra=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{s}" stroke-linecap="round" {extra}/>'
def PA(d, f='none', s=4, extra=''): return f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def T(x, y, s, c='s', a='middle', extra=''): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" {extra}>{s}</text>'
def title(s): return T(400, 44, s, 't')
def arrow(x1, y1, x2, y2, col=INK, s=4):
    a = math.atan2(y2 - y1, x2 - x1); l = 13
    h = [(x2, y2), (x2 - l * math.cos(a - .5), y2 - l * math.sin(a - .5)), (x2 - l * math.cos(a + .5), y2 - l * math.sin(a + .5))]
    return L(x1, y1, x2 - l * .6 * math.cos(a), y2 - l * .6 * math.sin(a), s, col) + P(h, col, 2)
def table(x, y, colw, rowh, heads, nrows, hf='#f0c27b', font='s', rows=None, rf=W):
    """grid table: heads over columns of widths colw; rows (list of lists) optional text"""
    wtot = sum(colw); b = ''
    b += R(x, y, wtot, rowh * (nrows + 1), rf, 8, 4)
    b += P([(x, y + rowh), (x, y + 8), (x + 8, y), (x + wtot - 8, y), (x + wtot, y + 8), (x + wtot, y + rowh)], hf, 4)
    cx = x
    for i, w in enumerate(colw):
        b += T(cx + w / 2, y + rowh / 2 + 7, heads[i], font)
        if i: b += L(cx, y, cx, y + rowh * (nrows + 1), 3)
        cx += w
    for r in range(1, nrows + 1):
        if r > 1 or True: b += L(x, y + rowh * r, x + wtot, y + rowh * r, 3)
    if rows:
        for ri, row in enumerate(rows):
            cx = x
            for ci, w in enumerate(colw):
                if row[ci]: b += T(cx + w / 2, y + rowh * (ri + 1) + rowh / 2 + 7, row[ci], font)
                cx += w
    return b
def tick(x, y, s=1, col=DG): return f'<polyline points="{x-14*s},{y} {x-4*s},{y+12*s} {x+16*s},{y-14*s}" fill="none" stroke="{col}" stroke-width="{7*s}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, s=1, col=RED): return L(x - 13 * s, y - 13 * s, x + 13 * s, y + 13 * s, 7 * s, col) + L(x + 13 * s, y - 13 * s, x - 13 * s, y + 13 * s, 7 * s, col)
def ground(y, col='#e8d9b0'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{col}"/><line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{INK}" stroke-width="4"/>'
def tap(x, y, s=1, col=STEEL):
    return (f'<g transform="translate({x} {y}) scale({s})">' + R(-60, -14, 90, 28, col, 8) + R(14, 14, 28, 40, col, 6) + R(-64, -48, 34, 36, col, 6)
            + R(-92, -64, 90, 14, col, 7) + '</g>')

# 1. five cups, five slips, pretend tap
u = 'sci.me-and-others.human-nature.L4'
b = ground(300, '#f1e2b0') + L(90, 120, 710, 120, 6, INK, 'stroke-dasharray="4 16"') + T(400, 100, 'pretend tap: a line on the floor', 's')
for i in range(5):
    x = 130 + i * 135
    b += P([(x - 38, 330), (x + 38, 330), (x + 30, 430), (x - 30, 430)], '#f2a89a', 4) + E(x, 330, 38, 10, '#fbd6cc', 4)
    b += R(x - 36, 470, 72, 44, W, 3, 4, f'transform="rotate({(-4, 3, -2, 4, -3)[i]} {x} 492)"') + T(x, 500, f'H{i + 1}', 's')
b += T(400, 560, 'H1 to H5: one slip for each household', 's')
put(u, 'setup.ch1.0', b + title('Five cups, five slips'))

# 2. ORS packet and tumbler
u = 'sci.microorganisms.germs.L4'
b = ground(430, '#f1e2b0')
b += P([(130, 430), (130, 190), (150, 175), (170, 190), (190, 175), (210, 190), (230, 175), (250, 190), (270, 175), (290, 190), (290, 430)], '#fff', 4)
b += R(130, 215, 160, 60, '#4aa3df', 0, 4) + T(210, 258, 'ORS', 't', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:4px;font-size:34px"')
b += T(210, 310, 'oral', 's') + T(210, 338, 'rehydration', 's') + T(210, 366, 'salts', 's')
b += P([(400, 430), (400, 200), (530, 200), (530, 430)], STEEL, 4) + R(396, 190, 138, 16, '#e6ebf0', 6) + P([(400, 430), (400, 262), (530, 262), (530, 430)], '#a9dcf1', 0, 'opacity=".75"')
b += L(402, 262, 528, 262, 4) + R(400, 200, 130, 230, 'none', 4) + L(425, 215, 425, 410, 6, '#fff', 'opacity=".7"')
b += T(465, 480, 'steel tumbler of clean water', 's')
put(u, 'spot.5', b + title('A packet of ORS and a tumbler'))

# 3. brain table
u = 'sci.mind.brain-and-nerves.L5'
rows = [['Stand on one foot', '', '', ''], ['Nose touch, eyes shut', '', '', ''], ['Tongue twister', '', '', ''], ['Book on head, walk', '', '', ''], ['Breathing at rest', '', '', ''], ['Sneeze or cough', '', '', '']]
b = table(40, 80, [270, 150, 150, 150], 60, ['Task', 'Cerebrum', 'Cerebellum', 'Brain stem'], 6, rows=rows, font='s')
b += T(400, 570, 'Tick the part that does the main work', 's')
put(u, 'setup.a3.2', b + title('Six tasks, three parts'))

# 4. chunking table (an example of how to mark it)
u = 'sci.mind.thinking-and-memory.L5'
put(u, 'setup.a1.2', table(60, 120, [400, 280], 90, ['The digits', 'Tick or cross'], 2, rows=[['849302715684', ''], ['521 473 986 012', '']], font='t') + T(400, 445, 'Write a tick or a cross for each, after the test.', 's') + T(400, 485, 'Top: one long string. Bottom: chunks.', 's') + title('One string, then chunks'))

# 5. long pendulum clock
u = 'sci.motion.swings-and-pendulums.L5'
b = ground(550, '#e8d9b0')
b += R(250, 80, 300, 470, WOOD, 10) + R(280, 125, 240, 150, CREAM, 120 * 0 + 8) + C(400, 200, 62, W, 4)
for k in range(12):
    a = k * math.pi / 6; b += L(400 + 50 * math.sin(a), 200 - 50 * math.cos(a), 400 + 58 * math.sin(a), 200 - 58 * math.cos(a), 3)
b += L(400, 200, 400, 158, 5) + L(400, 200, 430, 215, 5) + C(400, 200, 5, INK, 2)
b += R(285, 300, 230, 235, '#f3e3c3', 8) + L(400, 310, 400, 440, 5, '#8a6a3a') + C(400, 470, 32, '#e6b53a', 4) + C(400, 310, 7, INK, 2)
b += T(400, 582, 'a pendulum clock, in its tall case', 's')
put(u, 'spot.1', b + title('The pendulum inside the clock case'))

# 6. latitude table
u = 'sci.planet-earth.landforms.L5'
b = table(30, 120, [220, 160, 170, 190], 80, ['Place', 'Latitude', 'Longitude', 'N or S, E or W'], 3, rows=[['Kanyakumari', '', '', ''], ['My town', '', '', ''], ['Srinagar', '', '', '']], font='s')
put(u, 'setup.a1.1', b + T(400, 500, 'Read each place off the map and write it here', 's') + title('Where is each place?'))

# 7. leaf edge with drops
u = 'sci.plants.inside-plants.L4'
b = f'<rect width="800" height="600" fill="#fdf0c8"/>'
leaf = 'M0,330 C120,230 300,200 500,225 C640,242 720,280 780,330'
b += P([(0, 600), (0, 330)] + [(x, 330 - 100 * math.sin(math.pi * x / 800) ** .5 + (0 if (i % 2) else 0)) for i, x in enumerate(range(0, 801, 20))] + [(800, 600)], '#6fbf4a', 5)
b = f'<rect width="800" height="600" fill="#fdf0c8"/>'
edge = [(x, 400 - 120 * math.sin(math.pi * x / 800) + (10 if (x // 40) % 2 else 0)) for x in range(0, 801, 40)]
b += P([(0, 620)] + edge + [(800, 620)], '#6fbf4a', 5)
for k in range(1, 7):
    ex, ey = edge[k * 3 + 1]; b += PA(f'M400,620 Q{(400 + ex) / 2},{(620 + ey) / 2 + 60} {ex},{ey + 22:.0f}', 'none', 2.5, 'opacity=".45"')
for x, y in edge[1:-1]:
    b += C(x, y - 8, 11, '#e5f6fb', 3) + C(x - 3, y - 12, 3, W, 0)
b += T(400, 120, 'a leaf, early in the morning', 's') + T(400, 560, 'a row of small drops along the edge', 't', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:6px;paint-order:stroke"')
put(u, 'spot.3', b + title('Drops on the leaf edge'))

# 8. colocasia leaf with drops
u = 'sci.plants.plants-near-me.L1'
b = '<rect width="800" height="600" fill="#e8f1d2"/>'
leafp = 'M400,75 C370,115 130,120 110,320 C100,420 230,520 350,500 C380,495 395,440 400,430 C405,440 420,495 450,500 C570,520 700,420 690,320 C670,120 430,115 400,75Z'
b += PA(leafp, '#4f9d45', 5) + PA(leafp, 'none', 0)
for a in range(-150, 151, 30):
    r = math.radians(a - 90 + 90); 
for i, a in enumerate((-110, -75, -40, 0, 40, 75, 110)):
    r = math.radians(a); b += L(400, 300, 400 + 250 * math.sin(r), 300 - 150 * math.cos(r) * (1 if abs(a) < 100 else .3) + (60 if abs(a) > 100 else 0), 4, '#d7efb5', 'opacity=".9"')
b += L(400, 300, 400, 430, 4, '#d7efb5') + C(400, 300, 10, '#d7efb5', 3)
import random
rn = random.Random(4)
for x, y, r in [(250, 260, 24), (310, 380, 16), (500, 240, 20), (560, 340, 28), (440, 400, 14), (210, 340, 13), (330, 200, 14), (610, 260, 12), (480, 170, 16), (400, 360, 12), (270, 450, 12), (540, 450, 14)]:
    b += C(x, y, r, '#eef3f6', 3) + C(x - r * .3, y - r * .35, r * .25, W, 0)
b += T(400, 560, 'water gathers in silver round drops', 's')
put(u, 'spot.2', b + title('A leaf the rain slides off'))

# 9. crowded cup with ruler
u = 'sci.seeds-and-life-cycles.seed-dispersal.L3'
b = ground(500, '#f1e2b0')
b += P([(150, 330), (410, 330), (385, 495), (175, 495)], '#e07a5f', 5) + E(280, 330, 130, 16, '#5b3a22', 4)
import random
rn = random.Random(11)
for i in range(11):
    x = 175 + i * 23 + rn.randint(-4, 4); h = rn.choice([60, 75, 90, 110, 70, 85, 95, 65, 80, 100, 72])
    if i == 5: h = 150
    b += L(x, 328, x + rn.randint(-3, 3), 328 - h, 5, '#8fcf6a') + L(x, 328, x, 328 - h, 2.5, DG, 'opacity="0"')
    b += E(x - 11, 328 - h, 13, 7, GREEN, 3, -20) + E(x + 11, 328 - h, 13, 7, GREEN, 3, 20)
b += P([(150, 330), (410, 330), (385, 495), (175, 495)], 'none', 5)
rx = 500
b += R(rx, 150, 56, 345, '#f6d37a', 6)
for k in range(0, 16):
    y = 495 - k * 22; b += L(rx, y, rx + (30 if k % 5 == 0 else 16), y, 3)
for k in range(0, 16, 5): b += T(rx + 78, 495 - k * 22 + 7, str(k), 's', 'middle')
b += T(rx + 28, 135, 'cm', 's') + arrow(430, 180, 478, 180)
b += T(280, 545, 'crowded cup: measure the tallest seedling', 's')
put(u, 'setup.p1.1', b + title('Measure the tallest'))

# 10. paper bits and comb
u = 'sci.senses.more-senses.L5'
b = R(0, 120, 800, 480, '#d9b98a', 0, 4) + T(400, 160, 'a clean, dry table', 's')
b += R(70, 300, 400, 54, '#7ec4ec', 10, 5)
for i in range(18): b += R(80 + i * 21.5, 354, 12, 50, '#7ec4ec', 3, 4)
b += T(270, 450, 'plastic comb', 's')
rn = random.Random(2)
pos = [(530, 300), (580, 330), (630, 290), (680, 340), (560, 380), (620, 400), (680, 420), (540, 450), (600, 480), (660, 500)]
for i, (x, y) in enumerate(pos): b += R(x, y, 24, 24, W, 2, 3, f'transform="rotate({rn.randint(-25, 25)} {x + 12} {y + 12})"')
b += T(610, 560, 'ten small bits of paper', 's') + title('Comb and paper bits')
put(u, 'setup.a2.0', b)

# 11. wall calendar with Moon shapes
u = 'sci.sky.moon-phases.L4'
def moon(x, y, r, ph):
    """ph 0..1: 0 new, .25 first quarter, .5 full, .75 last quarter; lit on the right while waxing"""
    frac = (1 - math.cos(2 * math.pi * ph)) / 2
    b = C(x, y, r, '#2c3566', 2.5)
    if frac < .03: return b
    if frac > .97: return C(x, y, r, '#fff3b0', 2.5)
    wax = ph < .5; e = abs(1 - 2 * frac) * r; cres = frac < .5
    s1 = 1 if wax else 0
    s2 = (0 if wax else 1) if cres else (1 if wax else 0)
    d = f'M{x},{y - r} A{r},{r} 0 0 {s1} {x},{y + r} A{e:.1f},{r} 0 0 {s2} {x},{y - r}Z'
    return b + f'<path d="{d}" fill="#fff3b0" stroke="none"/>' + C(x, y, r, 'none', 2.5)
b = R(100, 70, 600, 475, W, 12, 5) + R(100, 70, 600, 64, '#e8593b', 12, 5) + R(100, 110, 600, 24, '#e8593b', 0, 0) + L(100, 134, 700, 134, 5)
b += C(250, 70, 9, INK, 2) + C(550, 70, 9, INK, 2)
for i, d in enumerate('SMTWTFS'): b += T(100 + 43 + i * 85.7, 175, d, 's')
phases = {1: 0, 4: .12, 8: .25, 11: .4, 15: .5, 19: .62, 23: .75, 27: .9, 30: 0}
for n in range(1, 31):
    i = (n - 1 + 2); cx = 100 + 43 + (i % 7) * 85.7; cy = 235 + (i // 7) * 68
    b += T(cx - 22, cy - 6, str(n), 's', 'middle', 'style="font-size:17px"')
    if n in phases: b += moon(cx + 14, cy + 4, 17, phases[n])
b += L(100, 192, 700, 192, 3)
for i in range(1, 7): b += L(100 + i * 85.7, 192, 100 + i * 85.7, 545, 2, GREY)
for i in range(1, 5): b += L(100, 192 + i * 68, 700, 192 + i * 68, 2, GREY)
put(u, 'spot.7', b + T(400, 580, 'Moon shapes shown here are an example', 's') + T(400, 118, 'A calendar with the Moon beside the days', 's', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:5px;paint-order:stroke"') + title('The Moon on the calendar'))

# 12. shop front with tube light and neon sign
u = 'sci.sky.the-sun.L5'
b = '<rect width="800" height="600" fill="#2b2f55"/>' + R(60, 150, 680, 400, '#e8c9a0', 8) + R(60, 150, 680, 70, '#5b3a22', 0, 5)
b += R(110, 250, 300, 300, '#3b3f6a', 6) + R(450, 250, 240, 300, '#f2d9b0', 6)
b += R(130, 270, 260, 200, '#4a4f80', 4)
b += R(100, 175, 300, 22, '#fffbe0', 11, 5) + R(104, 179, 292, 14, '#fff', 7, 0, 'opacity=".8"')
for i in range(5): b += L(130 + i * 60, 140, 110 + i * 70, 105, 4, '#fff7c0', 'opacity=".5"') if False else ''
b += f'<ellipse cx="250" cy="260" rx="190" ry="80" fill="#fff7c0" opacity=".30"/>'
b += R(500, 270, 140, 90, '#1f2440', 14, 5) + '<path d="M530,315 C530,290 560,290 570,315 C580,340 610,340 610,315" fill="none" stroke="#ff5fa2" stroke-width="9" stroke-linecap="round"/><path d="M530,315 C530,290 560,290 570,315 C580,340 610,340 610,315" fill="none" stroke="#ffd1e6" stroke-width="3" stroke-linecap="round"/>'
b += T(570, 400, 'a neon sign', 's', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:5px;paint-order:stroke"') + T(250, 520, 'tube light over the counter', 's', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:5px;paint-order:stroke"')
b += R(150, 300, 220, 22, '#c98f55', 4, 4) + R(150, 322, 220, 110, '#9b6a3a', 0, 4)
put(u, 'spot.0', b + T(400, 128, 'a shop at night', 's', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:5px;paint-order:stroke"') + T(400, 44, 'Light made in a glass tube', 't', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:6px;paint-order:stroke"'))

# 13. pickle jar under tap
u = 'sci.states.expanding-when-hot.L4'
b = ground(520, '#e0d3b0')
b += R(280, 110, 340, 26, STEEL, 10) + R(300, 136, 70, 50, STEEL, 6) + R(280, 80, 50, 40, STEEL, 6)
b += P([(318, 190), (342, 190), (352, 330), (308, 330)], '#9fd8f2', 3, 'opacity=".85"')
b += E(330, 335, 130, 20, '#9fd8f2', 0, 0, 'opacity=".6"')
b += R(220, 330, 220, 40, STEEL, 8) + L(240, 345, 420, 345, 2, '#fff', 'opacity="0"')
for x in range(232, 430, 14): b += L(x, 334, x, 366, 2.5, '#9aa4ad')
b += P([(230, 370), (430, 370), (440, 400), (440, 500), (420, 520), (240, 520), (220, 500), (220, 400)], '#cfe9ef', 5, 'opacity=".9"')
b += R(222, 410, 216, 98, '#e8a04a', 10, 3, 'opacity=".9"') + E(300, 460, 28, 16, '#9bbf55', 3) + E(360, 475, 26, 15, '#9bbf55', 3) + E(335, 440, 24, 14, '#9bbf55', 3)
for k in range(3): b += PA(f'M{500 + k * 36},330 q-18,-28 0,-56 q18,-28 0,-56', 'none', 4, 'opacity=".55"')
b += T(530, 440, 'warm water', 's', 'middle') + T(330, 570, 'a jar with a steel lid under a warm tap', 's')
put(u, 'spot.3', b + title('Stuck lid, warm tap'))

# 14. sambar bowl, from above
u = 'sci.states.floating-and-sinking.L5'
b = '<rect width="800" height="600" fill="#e8d9b0"/>' + C(400, 310, 235, '#fff', 6) + C(400, 310, 205, '#e9e3d6', 3) + C(400, 310, 190, '#c9742a', 5)
rn = random.Random(7)
for k in range(9):
    a = rn.random() * 6.28; r = 60 + rn.random() * 90
    b += E(400 + r * math.cos(a), 310 + r * math.sin(a), 22, 12, '#9a5520', 0, rn.randint(0, 170), 'opacity=".55"')
for x, y, r in [(300, 240, 22), (360, 215, 12), (470, 250, 26), (520, 320, 14), (420, 370, 32), (330, 360, 10), (455, 315, 9), (270, 320, 16), (390, 290, 18), (500, 400, 11), (350, 420, 14), (440, 200, 9)]:
    b += C(x, y, r, '#ffd35a', 3) + C(x - r * .3, y - r * .3, r * .3, '#fff3b0', 0)
b += T(400, 585, 'sambar from above: round golden drops of oil on top', 's')
put(u, 'spot.2', b + title('Oil floats on the sambar'))

# 15. two jelly cups in a fridge
u = 'sci.states.particles.L5'
b = R(150, 70, 500, 470, '#e6f0f5', 16, 6) + R(180, 100, 440, 410, '#fafdff', 8, 4)
b += L(180, 330, 620, 330, 8) + L(180, 460, 620, 460, 6)
for x in (290, 510):
    b += P([(x - 52, 235), (x + 52, 235), (x + 40, 325), (x - 40, 325)], '#ffc27a', 4, 'fill-opacity=".9"') + E(x, 235, 52, 9, '#ffd9a8', 4) + P([(x - 52, 235), (x + 52, 235), (x + 40, 325), (x - 40, 325)], 'none', 4)
    b += L(x - 30, 255, x - 25, 305, 5, '#fff', 'opacity=".6"')
b += R(190, 110, 420, 30, '#cfe3ee', 6, 3) + L(150, 240, 150, 240, 1)
b += T(290, 372, 'cup 1', 's') + T(510, 372, 'cup 2', 's') + T(400, 578, 'set orange jelly, in the fridge', 's')
put(u, 'setup.p1.0', b + title('Two cups of jelly, set'))

# 16. card with two slits over a tray, two thin heaps
u = 'sci.the-very-small.balls-and-ripples.L3'
b = ground(520, '#e8d9b0')
b += R(110, 400, 140, 120, '#e07a5f', 5) + R(550, 400, 140, 120, '#e07a5f', 5)
b += R(130, 190, 540, 26, '#d8c89a', 4) + R(300, 190, 24, 26, '#2c3566', 0, 0) + R(476, 190, 24, 26, '#2c3566', 0, 0)
b = b.replace(R(300, 190, 24, 26, '#2c3566', 0, 0) + R(476, 190, 24, 26, '#2c3566', 0, 0), '')
b += R(130, 190, 150, 26, '#d8c89a', 4) + R(330, 190, 140, 26, '#d8c89a', 4) + R(520, 190, 150, 26, '#d8c89a', 4)
b += R(260, 190, 90, 26, 'none', 0, 0)
b = b.replace(R(130, 190, 540, 26, '#d8c89a', 4), '')
b += R(130, 190, 170, 26, '#d8c89a', 4) + R(300, 190, 24, 26, '#fff6e0', 0, 0) + R(324, 190, 152, 26, '#d8c89a', 4) + R(476, 190, 24, 26, '#fff6e0', 0, 0) + R(500, 190, 170, 26, '#d8c89a', 4)
b += R(250, 500, 300, 20, '#a9b4bf', 6, 5) + P([(240, 500), (560, 500), (580, 480), (220, 480)], '#c9d1d9', 4)
b = b.replace(P([(240, 500), (560, 500), (580, 480), (220, 480)], '#c9d1d9', 4), '')
b += R(200, 460, 400, 40, '#c9d1d9', 8, 5)
for cx, c in ((312, 0), (488, 0)):
    for k in range(34):
        pass
rn = random.Random(5)
for cx in (312, 488):
    for k in range(60):
        x = cx + rn.gauss(0, 11); y = 456 - rn.random() * 26 * math.exp(-((x - cx) / 14) ** 2)
        b += C(f'{x:.0f}', f'{y:.0f}', 4.5, '#fff6e0', 1.8)
for cx in (312, 488): b += L(cx, 222, cx, 440, 3, INK, 'stroke-dasharray="3 9" opacity=".6"')
for x in range(150, 660, 36):
    if not 290 < x < 510 or abs(x - 312) > 20 and abs(x - 488) > 20: b += C(x, 150 + (x % 3) * 8, 5, '#fff6e0', 1.8)
b += R(60, 220, 60, 280, '#a05a2c', 4) if False else ''
b += R(95, 216, 90, 90, '#c98f55', 5) + R(615, 216, 90, 90, '#c98f55', 5) + R(95, 306, 90, 94, '#d9a56a', 5) + R(615, 306, 90, 94, '#d9a56a', 5)
b += R(130, 190, 170, 26, '#d8c89a', 4) + R(300, 190, 24, 26, '#fff6e0', 0, 0) + R(324, 190, 152, 26, '#d8c89a', 4) + R(476, 190, 24, 26, '#fff6e0', 0, 0) + R(500, 190, 170, 26, '#d8c89a', 4)
b += T(400, 118, 'rice sprinkled over the whole card', 's') + T(312, 565, 'heap', 's') + T(488, 565, 'heap', 's') + T(400, 262, 'two slits', 's') + L(312, 240, 312, 224, 3) + L(488, 240, 488, 224, 3)
put(u, 'setup.a2.3', b + title('Two slits, two heaps'))

# 17. cup with ice above mark
u = 'sci.the-very-small.molecules.L4'
b = ground(520, '#e8d9b0')
b += P([(240, 190), (560, 190), (520, 515), (280, 515)], '#e8f6fb', 5, 'fill-opacity=".7"')
b += P([(256, 330), (544, 330), (520, 515), (280, 515)], '#cdeefa', 0, 'opacity=".95"')
b += PA('M262,300 C300,215 500,215 538,300 L540,330 L260,330Z', '#f4fcff', 5)
b += L(300, 250, 330, 232, 5, '#fff') + P([(240, 190), (560, 190), (520, 515), (280, 515)], 'none', 5)
b += L(244, 330, 556, 330, 5, RED, 'stroke-dasharray="14 8"') + T(630, 336, 'mark', 's', 'start') + T(630, 276, 'ice above', 's', 'start') + T(630, 304, 'the mark', 's', 'start')
b += T(400, 570, 'the same cup, after freezing', 's')
put(u, 'setup.a3.1', b + title('Ice stands above the mark'))

# 18. paper bead from strip
u = 'sci.waste.reduce-reuse-recycle.L4'
b = '<rect width="800" height="600" fill="#e8d9b0"/>'
b += P([(80, 170), (80, 240), (720, 215)], '#f4c0c0', 4) + P([(80, 170), (80, 240), (720, 215)], 'none', 4)
for x in (180, 290, 400, 510, 620): b += L(x, 186 + (x - 80) * .0, x, 232 - (x - 80) * .0, 0)
b += P([(80, 170), (80, 240), (720, 215)], '#f4c0c0', 4)
for i, c in enumerate(('#6fa8dc', '#ffd966', '#93c47d', '#e06666')): b += R(95 + i * 75, 190 - i * 1.5, 40, 36 - i * 4, c, 0, 0, 'opacity=".75"')
b += P([(80, 170), (80, 240), (720, 215)], 'none', 4)
b += T(400, 150, 'a long thin triangle cut from a magazine page', 's') + T(150, 265, 'wide end', 's') + T(690, 258, 'tip', 's')
b += R(150, 340, 330, 22, '#f6d37a', 6, 4) + P([(480, 340), (480, 362), (530, 351)], '#e8c07a', 4) + P([(525, 346), (525, 356), (530, 351)], INK, 2)
b += R(180, 326, 70, 50, '#f4c0c0', 8, 4) + L(195, 326, 195, 376, 4, '#6fa8dc') + L(215, 326, 215, 376, 4, '#ffd966') + L(235, 326, 235, 376, 4, '#e06666')
b += T(330, 400, 'roll it round a pencil, from the wide end', 's')
b += E(610, 345, 34, 28, '#f4c0c0', 5) + E(610, 345, 12, 10, '#e8d9b0', 4) + arrow(520, 420, 585, 380)
b += L(560, 480, 660, 480, 5, '#c8a96a') + E(580, 480, 22, 18, '#f4c0c0', 4) + E(580, 480, 8, 7, '#e8d9b0', 3) + E(640, 480, 22, 18, '#ffd966', 4) + E(640, 480, 8, 7, '#e8d9b0', 3)
b = b.replace(E(580, 480, 22, 18, '#f4c0c0', 4) + E(580, 480, 8, 7, '#e8d9b0', 3) + E(640, 480, 22, 18, '#ffd966', 4) + E(640, 480, 8, 7, '#e8d9b0', 3) , '')
b = b.replace(L(560, 480, 660, 480, 5, '#c8a96a'), '')
b += T(610, 410, 'bead', 's')
b += T(400, 560, 'glue the tip, then slide the bead off the pencil', 's')
put(u, 'setup.a3.1', b + title('A paper bead'))

# 19. chart: water level against days (empty axes, example lines marked)
u = 'sci.water.rainwater-harvesting.L3'
b = R(60, 90, 680, 470, W, 12, 4)
x0, y0, x1, y1 = 150, 480, 690, 150
for k in range(5): b += L(x0 + k * (x1 - x0) / 4, y1, x0 + k * (x1 - x0) / 4, y0, 2, GREY)
for k in range(5): b += L(x0, y0 - k * (y0 - y1) / 4, x1, y0 - k * (y0 - y1) / 4, 2, GREY)
b += arrow(x0, y0, x1 + 20, y0, INK, 5) + arrow(x0, y0, x0, y1 - 20, INK, 5)
for k in range(5): b += T(x0 + k * (x1 - x0) / 4, y0 + 34, str(k), 's')
b += T(420, 552, 'day', 's') + T(95, 300, 'water', 's', 'middle', 'transform="rotate(-90 95 300)"') + T(115, 330, '', 's')
b += T(x0 - 14, y1 + 6, 'full', 's', 'end')
b += T(420, 126, 'Mark the level each day, one line for each container', 's')
for i, (c, lab) in enumerate(((BLUE, 'open'), (ORG, 'covered'))):
    b += L(500, 160 + i * 34, 540, 160 + i * 34, 7, c) if False else ''
put(u, 'setup.ch3.2', b + title('Water level over four days'))

# 20. jug with marked level, page of multiplication
u = 'sci.water.saving-water.L5'
b = ground(520, '#e0d3b0')
b += P([(110, 250), (270, 250), (255, 500), (125, 500)], '#e8f6fb', 5, 'fill-opacity=".7"') + P([(116, 380), (264, 380), (255, 500), (125, 500)], '#9fd8f2', 0, 'opacity=".9"')
b += PA('M270,270 C330,270 330,400 258,400', 'none', 14) + PA('M270,270 C325,270 325,400 258,400', 'none', 6, 'stroke="#e8f6fb"').replace('stroke="#e8f6fb"', '')
b += L(116, 380, 264, 380, 5, RED) + P([(110, 250), (270, 250), (255, 500), (125, 500)], 'none', 5)
for k in range(1, 6): b += L(120, 500 - k * 25, 150 if k % 2 else 170, 500 - k * 25, 3)
b += T(190, 560, 'jug with the level marked', 's') + L(264, 380, 300, 380, 3) if False else ''
b += T(190, 560, 'jug, level marked', 's')
b += R(380, 100, 340, 420, W, 8, 5)
b += T(550, 150, 'In 20 seconds', 's') + T(550, 190, '__ litres', 't') + L(430, 225, 670, 225, 3)
b += T(550, 275, 'In 1 minute', 's') + T(550, 315, '20 seconds  × 3', 't') + T(550, 365, '__ × 3 = __ litres', 't')
b += T(550, 440, '1 minute = 60 seconds', 's') + T(550, 475, '60 ÷ 20 = 3', 's')
put(u, 'setup.a1.2', b + title('Catch it, then multiply'))

# 21. dough ball on plate
u = 'sci.animals.animal-life-cycles.L5'
b = '<rect width="800" height="600" fill="#e8d9b0"/>' + E(400, 340, 280, 190, W, 6) + E(400, 340, 230, 150, '#f3efe4', 3)
b += E(400, 360, 130, 100, '#e8c07a', 5) + PA('M300,320 C320,270 400,250 440,262', 'none', 5, 'stroke="#f5dca4"').replace(' stroke="#f5dca4"', '') if False else E(400, 360, 130, 100, '#e8c07a', 5)
b += f'<path d="M310,330 C330,285 380,270 430,278" fill="none" stroke="#f5dca4" stroke-width="9" stroke-linecap="round"/>'
b += T(400, 560, 'the same dough, now a smooth ball on the plate', 's')
put(u, 'setup.a2.1', b + title('Back to a ball'))

# 22. hall plan with lamp and bench
u = 'sci.body.growing-old.L5'
b = R(60, 170, 680, 260, '#f6efe0', 6, 7)
b += R(52, 250, 16, 100, '#fff6e0', 0, 0) + L(60, 250, 60, 250, 1) + T(95, 305, 'door', 's', 'start')
b += R(250, 380, 300, 50, '#c98f55', 6, 5) + T(400, 413, 'bench', 's')
b += f'<circle cx="640" cy="300" r="62" fill="#fff3b0" opacity=".6"/>' + C(640, 300, 24, '#f6c744', 5) + C(640, 300, 9, '#fff3b0', 3) + T(640, 360, 'lamp', 's')
b += T(400, 260, 'a clear path down the middle', 's') + T(400, 150, 'the hall, drawn from above', 's')
b += arrow(150, 300, 560, 300, INK, 3) if False else ''
put(u, 'setup.a3.2', b + title('One change: a lamp and a bench'))

# 23. clay in water: mud and diya
u = 'sci.changes.reversible-and-irreversible.L5'
b = ground(500, '#e0d3b0')
for cx, lab in ((210, 'Sun-dried clay lump'), (590, 'fired clay diya')):
    b += P([(cx - 140, 270), (cx + 140, 270), (cx + 110, 480), (cx - 110, 480)], '#cfe9ef', 5, 'fill-opacity=".55"')
b += P([(79, 330), (341, 330), (320, 480), (100, 480)], '#a98963', 0, 'opacity=".75"')
b += PA('M115,480 C130,420 170,400 210,395 C260,400 290,430 305,480Z', '#8a6a44', 4)
for k in range(8): b += C(150 + k * 30, 462 + (k % 2) * 6, 6, '#7a5a38', 0, 'opacity=".5"')
b += P([(459, 330), (721, 330), (700, 480), (480, 480)], '#9fd8f2', 0, 'opacity=".5"')
b += PA('M520,480 C520,440 560,425 590,425 C630,425 660,440 665,480Z', '#d98a4a', 5) + PA('M545,440 C570,425 610,425 640,440', 'none', 4, 'opacity=".5"') + E(655, 452, 12, 8, '#d98a4a', 4)
for cx in (210, 590): b += P([(cx - 140, 270), (cx + 140, 270), (cx + 110, 480), (cx - 110, 480)], 'none', 5)
b += T(210, 540, 'Sun-dried lump: gone soft', 's') + T(590, 540, 'fired diya: no change', 's')
put(u, 'setup.p1.2', b + title('Mud, or still a pot?'))

# 24. mela ground plan
u = 'sci.community.festivals.L4'
b = R(90, 100, 620, 380, '#f1e6c8', 8, 6)
for x, y, lab in ((90, 190, 'gate'), (90, 330, 'gate')): b += R(x - 40, y - 26, 80, 52, '#c98f55', 6, 4) + T(x, y + 7, lab, 's', 'middle', 'style="font-size:17px"')
b += R(670, 240, 80, 52, '#c98f55', 6, 4) + T(710, 273, 'exit', 's', 'middle', 'style="font-size:17px"')
b += R(280, 140, 240, 90, '#d9e6b0', 6, 4) + T(400, 192, 'stalls', 's') + R(280, 290, 240, 90, '#d9e6b0', 6, 4) + T(400, 342, 'stage', 's')
b += arrow(140, 190, 270, 190, BLUE, 6) + arrow(140, 330, 270, 330, BLUE, 6)
b += arrow(530, 190, 650, 250, RED, 6) + arrow(530, 330, 650, 280, RED, 6)
b += arrow(400, 285, 400, 285, INK, 1) if False else ''
b += PA('M150,100 L150,100', 'none', 1)
b += L(90, 520, 190, 520, 6) + L(90, 510, 90, 530, 4) + L(190, 510, 190, 530, 4) + T(140, 560, '1 cm = 10 m', 's') + T(400, 85, 'an example plan', 's')
b += arrow(300, 520, 360, 520, BLUE, 5) + T(445, 527, 'in', 's', 'start') + arrow(500, 520, 560, 520, RED, 5) + T(585, 527, 'out', 's', 'start')
put(u, 'setup.ch1.1', b + title('Mela ground: gates and lanes'))

# 25. who eats it table
u = 'sci.ecology.cycles-and-decomposers.L4'
rows = [['banana peel', 'worms, ants, fungi', 'soil'], ['rice grains', 'ants, crows', 'soil'], ['plastic spoon', 'nobody', 'plastic spoon'], ['foil wrapper', 'nobody', 'foil wrapper']]
b = table(40, 100, [220, 300, 200], 70, ['Leftover', 'Who eats it', 'What is left'], 4, rows=rows)
b += E(150, 342, 118, 22, 'none', 4, 0, 'stroke="#e8593b"') if False else ''
for k in (3, 4): b += f'<rect x="46" y="{100 + 70 * k + 6}" width="708" height="58" rx="26" fill="none" stroke="{RED}" stroke-width="5"/>'
b += T(400, 495, 'An example table. Circle the rows where nobody can eat it.', 's') + T(400, 530, 'Your leftovers will be different.', 's')
put(u, 'setup.a3.2', b + title('Who eats it?'))

# 26. R detective table
u = 'sci.waste.reduce-reuse-recycle.L4'
b = table(30, 130, [200, 180, 180, 180], 80, ['Thing', 'Still whole?', 'Same job?', 'The R'], 3, rows=[['', '', '', ''], ['', '', '', ''], ['', '', '', '']])
b += T(400, 470, 'Ask the two questions for each thing, then name the R.', 's') + T(400, 505, 'Reuse, Repurpose or Recycle', 's')
put(u, 'setup.a1.1', b + title('The R detective table'))

# 27. question card pile
u = 'sci.ecology.levels-of-life.L5'
b = R(40, 330, 720, 230, '#d9b98a', 10, 5)
for i, (dx, dy, rot) in enumerate(((0, 14, -4), (6, 8, 3), (-4, 3, -2), (0, 0, 1))):
    b += R(310 + dx, 200 + dy, 180, 120, W if i == 3 else '#f6f1e6', 10, 5, f'transform="rotate({rot} 400 260)"')
b += T(400, 285, '?', 't', 'middle', 'style="font-size:90px"') + T(400, 400, 'a pile of 16 question cards', 's') + T(400, 440, 'question side up', 's')
b += R(100, 450, 90, 60, '#f6d37a', 8, 4) + T(145, 488, 'Player 1', 's', 'middle', 'style="font-size:16px"') + R(610, 450, 90, 60, '#f6d37a', 8, 4) + T(655, 488, 'Player 2', 's', 'middle', 'style="font-size:16px"')
put(u, 'setup.g2.0', b + title('The card pile'))

# 28. volts / amperes working beside a bulb
u = 'sci.electricity.current-and-resistance.L5'
b = R(60, 100, 420, 420, W, 10, 5)
b += T(270, 160, 'Resistance = volts ÷ amperes', 's') + T(270, 230, 'bulb: 2.5 V, 0.3 A', 't') + T(270, 300, 'R = 2.5 ÷ 0.3', 't') + T(270, 370, 'R ≈ 8.3 ohms', 't') + L(130, 320, 410, 320, 3) if False else ''
b += T(270, 160, 'resistance = volts ÷ amperes', 's') + T(270, 235, 'bulb: 2.5 V, 0.3 A', 't') + T(270, 310, 'R = 2.5 ÷ 0.3', 't') + T(270, 385, 'R ≈ 8.3 Ω', 't') + T(270, 450, '(Ω is the sign for ohm)', 's')
b += P([(610, 255), (650, 255), (656, 320), (604, 320)], '#fff3b0', 5) + C(630, 205, 62, '#fff3b0', 5) + R(606, 318, 48, 40, STEEL, 5, 5) + R(612, 358, 36, 14, STEEL, 4, 4)
b += PA('M612,318 L622,235 L638,235 L648,318', 'none', 3) + PA('M622,235 Q630,215 638,235', 'none', 3)
b += T(630, 430, 'torch bulb', 's')
put(u, 'setup.a2.1', b + title('Working out resistance'))

# 29. string lights from balcony at night
u = 'sci.electricity.simple-circuits.L3'
b = '<rect width="800" height="600" fill="#1f2a5c"/>'
for x, y in ((90, 90), (180, 170), (700, 80), (610, 150), (330, 60), (480, 110), (60, 210), (740, 220)): b += C(x, y, 3, '#fff6e0', 0)
b += R(0, 440, 800, 24, '#5b3a22', 0, 5) + R(0, 560, 800, 40, '#5b3a22', 0, 5)
for x in range(20, 800, 60): b += R(x, 464, 14, 96, '#7a5230', 3, 4)
b += R(0, 440, 800, 20, '#7a5230', 0, 4)
b += PA('M0,190 C130,300 250,300 400,190 C550,300 680,300 800,190', 'none', 4, 'stroke="#aaa"').replace(' stroke="#aaa"', '')
import math as _m
cols = ['#ff6b6b', '#ffd35a', '#7ee081', '#6ec6ff', '#ff9ad5']
for k in range(21):
    t = k / 20; 
    # bezier piecewise
    if t < .5: tt = t * 2; x0, y0, x1, y1, x2, y2, x3, y3 = 0, 190, 130, 300, 250, 300, 400, 190
    else: tt = (t - .5) * 2; x0, y0, x1, y1, x2, y2, x3, y3 = 400, 190, 550, 300, 680, 300, 800, 190
    px = (1 - tt) ** 3 * x0 + 3 * (1 - tt) ** 2 * tt * x1 + 3 * (1 - tt) * tt ** 2 * x2 + tt ** 3 * x3
    py = (1 - tt) ** 3 * y0 + 3 * (1 - tt) ** 2 * tt * y1 + 3 * (1 - tt) * tt ** 2 * y2 + tt ** 3 * y3
    c = cols[k % 5]
    b += f'<circle cx="{px:.0f}" cy="{py + 20:.0f}" r="26" fill="{c}" opacity=".25"/>' + L(f'{px:.0f}', f'{py:.0f}', f'{px:.0f}', f'{py + 8:.0f}', 3) + E(f'{px:.0f}', f'{py + 20:.0f}', 9, 13, c, 3)
b += T(400, 540, 'a string of small lights on a balcony', 's', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:5px;paint-order:stroke"') if False else ''
b += T(400, 590, 'small lights strung along a balcony, at night', 's', 'middle', 'style="fill:#fff;stroke:none"')
put(u, 'spot.4', b + T(400, 44, 'Lights on a string', 't', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:6px;paint-order:stroke"'))

# 30. clay pot with drops
u = 'sci.energy.engines-and-fridges.L4'
b = ground(500, '#e0d3b0')
b += R(250, 440, 300, 22, '#7a5230', 5, 5) + R(270, 462, 22, 90, '#7a5230', 3, 5) + R(508, 462, 22, 90, '#7a5230', 3, 5)
b += PA('M330,140 C300,150 290,170 300,185 C230,230 210,330 245,390 C275,440 525,440 555,390 C590,330 570,230 500,185 C510,170 500,150 470,140Z', '#c8683a', 5)
b += E(400, 142, 72, 14, '#8a4222', 5) + R(335, 104, 130, 36, '#d98a5a', 10, 5) if False else ''
b += E(400, 143, 70, 12, '#8a4222', 5)
drops = [(290, 260), (340, 300), (260, 330), (420, 290), (470, 350), (530, 280), (370, 380), (300, 390), (500, 400), (445, 235), (330, 225)]
for x, y in drops: b += PA(f'M{x},{y - 14} C{x - 9},{y} {x - 9},{y + 9} {x},{y + 9} C{x + 9},{y + 9} {x + 9},{y} {x},{y - 14}Z', '#cfeaf7', 2.5)
b += T(400, 580, 'a clay pot of water on a stand; its outside is damp', 's')
put(u, 'spot.4', b + title('Drops on the clay pot'))

# 31. digital thermometer on a tray
u = 'sci.energy.heat.L3'
b = '<rect width="800" height="600" fill="#e6f0f5"/><g transform="translate(-80 -120) scale(1.2)">' + R(110, 330, 580, 190, '#c9d1d9', 18, 6) + R(140, 350, 520, 150, '#e6ebf0', 12, 4)
b += R(150, 395, 480, 50, W, 25, 5) + P([(630, 405), (700, 420), (630, 435)], '#d6dde3', 5) if False else ''
b += R(160, 398, 440, 46, W, 23, 5) + P([(596, 398), (680, 421), (596, 444)], '#d6dde3', 5) + R(205, 407, 130, 28, '#b9e1c4', 6, 4)
b += T(270, 429, '36.8 °C', 's', 'middle', 'style="font-size:19px"') + C(400, 421, 13, '#e8593b', 4) + L(480, 421, 560, 421, 3, '#b8c0c8')
b += T(400, 560, 'a digital thermometer on a clean tray', 's') + T(400, 290, 'the screen shows an example reading', 's') + '</g>'
put(u, 'spot.4', b + title('Thermometer in a clinic'))

# 32. rain gauge
u = 'sci.weather.clouds-and-rain.L3'
b = ground(480, '#c8e0a8') + R(0, 0, 800, 0, 'none', 0, 0)
b += R(370, 330, 60, 150, '#a05a2c', 5) + R(310, 150, 180, 20, STEEL, 6, 5)
b += P([(320, 170), (480, 170), (480, 330), (320, 330)], '#e8f6fb', 5, 'fill-opacity=".75"') + P([(322, 250), (478, 250), (478, 328), (322, 328)], '#9fd8f2', 0, 'opacity=".85"')
for k in range(0, 9): b += L(322, 328 - k * 19.5, 322 + (36 if k % 5 == 0 else 20), 328 - k * 19.5, 3)
b += L(478, 250, 322, 250, 3, '#2c7fb8') + T(530, 258, 'water level', 's', 'start') + T(530, 175, 'straight sides', 's', 'start') + T(530, 405, 'post', 's', 'start')
b += R(320, 170, 160, 160, 'none', 5) + T(300, 168, 'mm', 's', 'end')
b += T(400, 540, 'a rain gauge on a post, out in the open', 's')
put(u, 'spot.5', b + title('The straight-sided rain gauge'))

# 33. microscope with slides
u = 'sci.what-is-life.cells.L3'
b = ground(520, '#e0d3b0')
b += '<path d="M400,490 C510,450 500,250 345,200" fill="none" stroke="#1f2440" stroke-width="58" stroke-linecap="round"/><path d="M400,490 C510,450 500,250 345,200" fill="none" stroke="#6b7fa8" stroke-width="48" stroke-linecap="round"/>'
b += R(160, 480, 300, 40, '#4a5a7a', 10, 5)
b += R(285, 120, 66, 170, '#4a5a7a', 10, 5) + R(300, 70, 36, 55, '#c9d1d9', 6, 5) + R(302, 290, 32, 40, '#c9d1d9', 5, 5)
b += R(200, 370, 190, 18, '#4a5a7a', 6, 5) + R(240, 360, 90, 10, '#d7ecf7', 3, 3) + L(318, 335, 318, 360, 3, INK, 'stroke-dasharray="3 6"')
b += C(300, 440, 22, '#fff3b0', 4) + L(300, 462, 300, 480, 10, '#4a5a7a')
b += T(550, 130, 'eyepiece', 's', 'start') + L(540, 126, 340, 98, 3) if False else ''
b += T(545, 105, 'eyepiece', 's', 'start') + L(535, 100, 342, 95, 3) + T(545, 330, 'lens', 's', 'start') + L(535, 325, 340, 312, 3) + T(545, 400, 'stage', 's', 'start') + L(535, 395, 392, 380, 3)
b += R(560, 450, 200, 14, '#d7ecf7', 3, 4) + R(575, 478, 200, 14, '#d7ecf7', 3, 4) + T(660, 435, 'glass slides', 's')
b += T(300, 565, 'a microscope, from the side', 's')
put(u, 'spot.4', b + title('A microscope and slides'))

# 34. hot-water tap with warning sticker
u = 'sci.animal-behaviour.foraging-and-survival.L5'
b = '<rect width="800" height="600" fill="#dfe8ec"/>' + R(0, 440, 800, 160, '#c9d1d9', 0, 5)
b += R(170, 150, 260, 60, STEEL, 24, 6) + R(260, 210, 70, 150, STEEL, 8, 6) + R(130, 130, 90, 100, STEEL, 12, 6) + R(165, 95, 20, 40, '#9aa4ad', 4, 5) if False else ''
b += R(280, 140, 340, 56, STEEL, 24, 6) + R(280, 196, 80, 170, STEEL, 10, 6) + R(300, 366, 40, 34, '#9aa4ad', 6, 5) + R(250, 120, 140, 30, STEEL, 12, 6)
b += R(480, 196, 60, 40, STEEL, 8, 6) + R(470, 236, 80, 14, '#9aa4ad', 6, 5)
b += C(320, 130, 0, 'none', 0)
b += C(320, 105, 24, RED, 5) + L(300, 105, 340, 105, 5, W)
b += P([(550, 250), (600, 250), (610, 440), (540, 440)], '#cfeaf7', 0, 'opacity=".7"') if False else ''
b += P([(295, 320), (345, 320), (345, 355), (295, 355)], '#f6c744', 4) if False else ''
# sticker
b += R(310, 280, 80, 80, '#f6c744', 8, 5) + P([(350, 292), (378, 345), (322, 345)], '#f6c744', 0) + P([(350, 292), (378, 345), (322, 345)], 'none', 4)
b += L(350, 308, 350, 330, 5) + C(350, 338, 3, INK, 2)
for x in (395, 425, 455): b += PA(f'M{x},330 q-14,-22 0,-44 q14,-22 0,-44', 'none', 4, 'opacity=".5"') if False else ''
b += f'<g stroke="{INK}" stroke-width="3" fill="none" opacity=".9">' + ''.join(f'<path d="M{x},230 q-14,-22 0,-44 q14,-22 0,-44" transform="translate(0 30)" />' for x in (610, 650)) + '</g>' if False else ''
b += T(400, 460, '', 's') + T(400, 520, 'a hot-water tap with a yellow and black warning sticker', 's') + T(400, 560, 'Read it before you touch', 's')
b += L(350, 280, 350, 280, 1)
b += R(310, 280, 80, 80, 'none', 0, 5, 'stroke-dasharray="14 6" stroke="#1f2440"') if False else ''
put(u, 'spot.4', b + title('The warning sticker on a hot tap'))

# 35. two silver anklets
u = 'sci.changes.chemical-reactions.L4'
b = '<rect width="800" height="600" fill="#6b3a5a"/>'
def anklet(cx, cy, bright):
    s = ''; col = '#e6ebf0' if bright else '#2f2f38'; hi = '#ffffff' if bright else '#55555f'
    s += E(cx, cy, 150, 70, 'none', 18, 0, f'stroke="{INK}"').replace('stroke="#1f2440" stroke-width="18"', 'stroke-width="18"') if False else ''
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="150" ry="75" fill="none" stroke="{INK}" stroke-width="22"/><ellipse cx="{cx}" cy="{cy}" rx="150" ry="75" fill="none" stroke="{col}" stroke-width="12"/>'
    if bright: s += f'<path d="M{cx - 110},{cy - 50} Q{cx},{cy - 90} {cx + 110},{cy - 50}" fill="none" stroke="#fff" stroke-width="4" opacity=".9"/>'
    for k in range(9):
        a = math.pi * (.15 + k * .088); x = cx + 150 * math.cos(a); y = cy + 75 * math.sin(a)
        s += L(f'{x:.0f}', f'{y:.0f}', f'{x:.0f}', f'{y + 14:.0f}', 3) + C(f'{x:.0f}', f'{y + 26:.0f}', 12, col, 4) + C(f'{x - 3:.0f}', f'{y + 22:.0f}', 3, hi, 0)
    return s
b += anklet(400, 150, True) + anklet(400, 390, False)
b += T(400, 285, 'bright', 's', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:5px;paint-order:stroke"') + T(400, 545, 'dull black', 's', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:5px;paint-order:stroke"')
put(u, 'spot.4', b + T(400, 44, 'Two silver anklets', 't', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:6px;paint-order:stroke"'))

# 36. fireworks
u = 'sci.changes.fire.L4'
b = '<rect width="800" height="600" fill="#141a3d"/>'
def burst(cx, cy, r, col, n=18):
    s = ''
    for k in range(n):
        a = 2 * math.pi * k / n
        s += L(f'{cx + r * .35 * math.cos(a):.0f}', f'{cy + r * .35 * math.sin(a):.0f}', f'{cx + r * math.cos(a):.0f}', f'{cy + r * math.sin(a):.0f}', 5, col)
        s += C(f'{cx + r * 1.12 * math.cos(a):.0f}', f'{cy + r * 1.12 * math.sin(a):.0f}', 5, col, 0)
    return s + C(cx, cy, 8, '#fff6e0', 0)
b += burst(200, 220, 120, '#ff5a4a') + burst(600, 190, 105, '#5fe08a', 16) + burst(420, 380, 130, '#ffc83a', 20)
rn = random.Random(3)
for _ in range(40): b += C(rn.randint(10, 790), rn.randint(10, 590), 2, '#fff6e0', 0)
b += R(0, 540, 800, 60, '#0b0f2a', 0, 0)
b += T(400, 580, 'fireworks: red, green and gold', 's', 'middle', 'style="fill:#fff;stroke:none"')
put(u, 'spot.6', b + T(400, 44, 'Bursts in the night sky', 't', 'middle', 'style="fill:#fff;stroke:#1f2440;stroke-width:6px;paint-order:stroke"'))

# 37. twelve slips and three string circles
u = 'sci.changes.chemical-reactions.L5'
b = ground(0, '#e0d3b0')
b = '<rect width="800" height="600" fill="#e0c9a0"/>'
for cx, cy, c in ((300, 270, '#e8593b'), (500, 270, '#4aa3df'), (400, 410, '#5fae4a')):
    b += f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-dasharray="1 16"/><circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="40 16" opacity=".9"/>'
rn = random.Random(8)
spots = [(120, 110), (190, 520), (70, 330), (710, 120), (730, 330), (660, 520), (300, 150), (500, 150), (400, 250), (330, 330), (470, 330), (400, 480)]
for i, (x, y) in enumerate(spots): b += R(x - 28, y - 18, 56, 36, W, 3, 4, f'transform="rotate({rn.randint(-20, 20)} {x} {y})"') + L(x - 16, y - 4, x + 16, y - 4, 3, '#b9b4a6') + L(x - 16, y + 8, x + 8, y + 8, 3, '#b9b4a6')
b += T(400, 580, 'twelve slips on the floor, three string circles', 's')
put(u, 'setup.a2.0', b + title('Slips and string circles'))

# 38. tap with chalky crust
u = 'sci.chemistry.bonds.L4'
b = '<rect width="800" height="600" fill="#dfe8ec"/>' + R(0, 520, 800, 80, '#c9d1d9', 0, 5)
b += R(180, 150, 380, 70, STEEL, 28, 6) + R(180, 220, 90, 200, STEEL, 10, 6) + R(220, 100, 130, 50, STEEL, 14, 6)
b += R(170, 420, 110, 44, '#f4f1e8', 14, 5)
rn = random.Random(6)
for _ in range(26): b += C(f'{rn.randint(176, 274)}', f'{rn.randint(424, 460)}', rn.randint(3, 7), '#fffdf5', 2)
b += PA('M178,430 q10,22 22,10 q10,20 24,6 q10,22 24,2 q8,18 22,0', 'none', 3, 'opacity=".6"')
b += E(225, 470, 30, 6, '#bde3f5', 0) + L(225, 464, 225, 520, 6, '#bde3f5') if False else ''
b += T(240, 500, 'a white, chalky crust at the mouth', 's', 'start', 'transform="translate(60 0)"') + L(300, 495, 262, 462, 3) if False else ''
b += T(330, 380, 'white chalky crust', 's', 'start') + L(325, 376, 282, 440, 3) + T(330, 410, 'around the mouth', 's', 'start')
b += T(400, 575, 'a steel tap, from the side', 's')
put(u, 'spot.5', b + title('Crust around a tap'))

# 39. toothpaste tube with fluoride on label
u = 'sci.chemistry.elements.L5'
b = ground(520, '#e0d3b0')
b += P([(150, 500), (650, 450), (650, 360), (150, 370)], '#fafdff', 6)
b += R(630, 390, 70, 80, '#4aa3df', 8, 5) if False else ''
b += P([(150, 370), (650, 360), (650, 450), (150, 500)], '#fafdff', 6) if False else ''
b += R(650, 385, 70, 50, '#4aa3df', 8, 5) + P([(130, 372), (150, 370), (150, 500), (130, 498)], '#c9d1d9', 4)
b += P([(150, 370), (650, 360), (650, 450), (150, 500)], 'none', 0)
b += P([(150, 400), (650, 385), (650, 425), (150, 470)], '#4aa3df', 4, 'opacity=".9"')
b += T(400, 442, 'Fluoride', 't', 'middle', 'style="font-size:40px;fill:#fff;stroke:#1f2440;stroke-width:7px;paint-order:stroke" transform="rotate(-3 400 430)"')
b += P([(130, 372), (150, 370), (150, 500), (130, 498)], '#c9d1d9', 4)
b += T(400, 575, 'a tube of toothpaste: the label names fluoride', 's')
put(u, 'spot.3', b + title('Fluoride on the label'))

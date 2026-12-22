"""Code-drawn set-up pictures and 'Spot it around you' pictures (batch h637): simple objects, tools and plans.
python3 app/build/drawings_py/map_h637.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, BROWN, DB, WH = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#a9794a', '#2f6fa8', '#fffdf5'
CREAM, WOOD, TERRA, PUR = '#fff6e0', '#d9a066', '#c9663a', '#8a4fb3'
def put(u, k, body): out[f'{u}__{k}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None, extra=''): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def T(x, y, s, c='t', a='middle'): return text(x, y, s, c, a)
def bg(f=CREAM): return f'<rect width="800" height="600" fill="{f}"/>'
def lines(x, y, w, n, gap=22, col=GREY, wd=4):
    return ''.join(thin(x, y + k * gap, x + w * (1 if k < n - 1 else .6), y + k * gap, col, wd) for k in range(n))
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 22
    hd = [(x2, y2), (x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)), (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))]
    return thin(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in hd)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def ell(cx, cy, rx, ry, f): return el(cx, cy, rx, ry, f)
def sun(x, y, r=40):
    return ''.join(thin(x + math.cos(a * .5236) * (r + 10), y + math.sin(a * .5236) * (r + 10), x + math.cos(a * .5236) * (r + 28), y + math.sin(a * .5236) * (r + 28), INK, 5) for a in range(12)) + circ(x, y, r, YEL)
def drop(x, y, s=1, f=BLUE): return g('<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="%s"/>' % f, x, y, s)
def house(x, y, s=1, f='#e8a07a'): return g(rect(-40, -10, 80, 60, f, 2) + poly([(-50, -10), (0, -50), (50, -10)], '#b5543a') + rect(-10, 15, 20, 35, '#8b5a2b', 2), x, y, s)
def mango(x, y, s=1, f='#f2b632', rot=-20): return g(ell(0, 0, 34, 26, f) + f'<path d="M-8,-20 Q4,-30 16,-20" fill="none" stroke="#3f8a3a" stroke-width="5" stroke-linecap="round"/>' + el(-10, -6, 10, 6, '#f7d46a').replace('class="o"', 'class="o" style="stroke:none"'), x, y, s, rot)
def mat(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 6)
def palm(x, y, s=1, lean=0):
    b = path(f'M{x},{y} q{18*s + lean},{-90*s} {6*s + lean * 2},{-170*s}', 'none', 12)
    tx, ty = x + 6 * s + lean * 2, y - 170 * s
    for a in (-160, -120, -75, -30, 10):
        r = math.radians(a); ex, ey = tx + math.cos(r) * 85 * s, ty + math.sin(r) * 55 * s
        b += f'<path class="o" d="M{tx},{ty} Q{(tx+ex)/2},{ty-50*s} {ex},{ey+25*s} Q{(tx+ex)/2},{ty-15*s} {tx},{ty}Z" fill="{GREEN}"/>'
    return b + circ(tx, ty + 5, 9 * s, '#6b4a2e')

# ---------- albinism a4.0: three cards
U = 'sci.genetics.albinism.L4'
b = bg()
for i, (x, rot) in enumerate(((150, -4), (400, 2), (650, -2))):
    b += g(rect(-100, -110, 200, 220, WH, 10) + lines(-70, -60, 140, 4, 34, GREY, 5) + thin(-70, 70, 20, 70, GREY, 5), x, 270, 1, rot)
b += T(400, 470, 'Front of each card: one false belief') + T(400, 510, 'The back is left blank for now', 's')
put(U, 'setup.a4.0', b)

# ---------- dna-and-rna spot.5: pharmacy counter, insulin pen, a cell
U = 'sci.genetics.dna-and-rna.L4'
b = bg('#e8f1f7') + rect(-10, 430, 820, 180, WOOD, 0) + thin(0, 430, 800, 430, INK, 5)
pen = (rect(-150, -26, 210, 52, WH, 14) + rect(-150, -26, 70, 52, '#4aa3df', 14) + rect(60, -18, 60, 36, GREY, 4) + rect(120, -8, 50, 16, '#d6dbe3', 3) + thin(170, 0, 200, 0, INK, 4) + rect(-190, -16, 44, 32, ORG, 6) + thin(-20, -26, -20, 26, INK, 3) + thin(10, -26, 10, 26, INK, 3))
b += g(pen, 240, 400, 1, -8) + T(240, 495, 'Insulin pen', 's')
b += circ(580, 250, 135, '#fde3cf')
b += f'<path class="o" d="M520,170 C560,130 640,140 660,200 C690,250 650,330 590,350 C530,370 480,320 490,260 C495,220 500,190 520,170Z" fill="#fbd6c2"/>'
b += circ(570, 245, 36, '#c9a3dc') + circ(570, 245, 10, PUR)
for x, y in ((645, 175), (665, 215), (640, 305)): b += circ(x, y, 9, ORG)
b += T(580, 400, 'A cell making insulin', 's') + T(650, 140, 'insulin', 's') + T(570, 300, 'gene', 's')
b += T(400, 50, 'At the pharmacy counter')
put(U, 'spot.5', b)

# ---------- orbits spot.5: beach at low tide and high tide
U = 'sci.gravity.orbits.L5'
def boat(x, y, s=1, rot=0): return g(path('M-60,0 L60,0 L42,26 L-42,26Z', '#c0763a') + thin(0, 0, 0, -78, INK, 5) + poly([(4, -76), (4, -10), (46, -10)], WH), x, y, s, rot)
def beach(x0, level, label, low):
    w = 360
    b = f'<clipPath id="bc{x0}"><rect x="{x0}" y="90" width="{w}" height="420"/></clipPath><g clip-path="url(#bc{x0})">'
    b += rect(x0, 90, w, 420, '#d4eefa', 0) + sun(x0 + 290, 150, 28)
    b += rect(x0 - 10, level, w + 20, 400, BLUE, 0) + thin(x0, level, x0 + w, level, '#fff', 5)
    b += path(f'M{x0},330 L{x0 + 150},352 L{x0 + 260},440 L{x0 + w},470 L{x0 + w},520 L{x0},520Z', '#ecd9a0')
    if low:
        for bx, by, r in ((x0 + 90, 350, 6), (x0 + 200, 405, -8)): b += boat(bx, by - 18, .6, r)
    else:
        for bx in (x0 + 200, x0 + 290): b += boat(bx, level - 14, .6, 0)
    b += '</g>' + rect(x0, 90, w, 420, 'none', 0) + T(x0 + w / 2, 550, label)
    return b
b = beach(30, 455, 'Low tide', True) + beach(410, 360, 'High tide', False)
put(U, 'spot.5', b)

# ---------- habitats spot.3: a tank in the monsoon and in summer
U = 'sci.habitats.habitats.L4'
def tank(x0, full):
    w = 360
    b = rect(x0, 110, w, 380, '#d4eefa' if full else '#fbeed2', 0)
    basin = [(x0 + 50, 300), (x0 + 105, 430), (x0 + w - 105, 430), (x0 + w - 50, 300)]
    if full:
        b += poly(basin, BLUE) + thin(x0 + 50, 300, x0 + w - 50, 300, WH, 5)
        for k in range(6): b += thin(x0 + 60 + k * 55, 130 + (k % 3) * 22, x0 + 48 + k * 55, 172 + (k % 3) * 22, BLUE, 4)
        b += ''.join(thin(x0 + 110 + k * 45, 345 + (k % 2) * 25, x0 + 140 + k * 45, 345 + (k % 2) * 25, WH, 4) for k in range(4))
    else:
        b += sun(x0 + 290, 170, 28) + poly(basin, '#cfa56d')
        for ps in (((x0 + 130, 428), (x0 + 160, 395), (x0 + 150, 355), (x0 + 190, 320)), ((x0 + 235, 428), (x0 + 215, 390), (x0 + 250, 352), (x0 + 240, 310)), ((x0 + 160, 395), (x0 + 215, 390)), ((x0 + 250, 352), (x0 + 300, 362), (x0 + 310, 315)), ((x0 + 150, 355), (x0 + 105, 345)), ((x0 + 190, 320), (x0 + 215, 345))):
            b += line(ps, 3)
        b += ell(x0 + 180, 420, 38, 8, BLUE)
    soil = f'M{x0},300 L{x0 + 50},300 L{x0 + 105},430 L{x0 + w - 105},430 L{x0 + w - 50},300 L{x0 + w},300 L{x0 + w},490 L{x0},490Z'
    return b + path(soil, '#a9794a', 5)
b = tank(30, True) + tank(410, False) + T(210, 540, 'Monsoon') + T(590, 540, 'Summer')
put(U, 'spot.3', b)

# ---------- habitats a3.2: windowsill at 5 in the evening
b = bg() + rect(60, 90, 680, 390, '#d9e8f2', 4) + rect(60, 400, 680, 80, WOOD, 4) + thin(400, 90, 400, 400, INK, 5)
b += '<defs><filter id="bl"><feGaussianBlur stdDeviation="6"/></filter></defs>'
b += f'<ellipse cx="470" cy="436" rx="120" ry="11" fill="#6b5a4a" opacity=".45" filter="url(#bl)"/><ellipse cx="540" cy="440" rx="40" ry="9" fill="#6b5a4a" opacity=".35" filter="url(#bl)"/>'
b += g(path('M-38,-50 L38,-50 L28,22 L-28,22Z', TERRA) + rect(-44, -62, 88, 18, '#d97a4a', 4) + path('M0,-62 C-30,-110 -50,-100 -46,-150 C-20,-130 -5,-110 0,-62Z', GREEN) + path('M0,-62 C30,-120 60,-110 56,-160 C25,-135 5,-110 0,-62Z', GREEN), 360, 410, 1)
b += sun(700, 160, 22)
b += thin(670, 190, 440, 380, '#f2a516', 5, '10 10') + T(540, 580, 'Same sill at 5 in the evening', 's') + T(255, 140, '5 pm', 't')
put('sci.habitats.habitats.L4', 'setup.a3.2', b)

# ---------- water-habitats g1.2: card turned over, on the deep sea mat
U = 'sci.habitats.water-habitats.L5'
b = bg() + rect(90, 300, 620, 250, '#14306b', 10) + T(400, 530, 'Deep sea', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#14306b"')
b += g(rect(-110, -75, 220, 150, WH, 10) + T(0, -25, 'HOME', 's') + lines(-84, 5, 168, 3, 24, GREY, 5), 400, 395, 1, -4)
b += g(rect(-90, -62, 180, 124, '#cfe3f2', 10) + lines(-66, -28, 132, 4, 24, '#6b8aa6', 5), 150, 190, 1, -3) + g(rect(-90, -62, 180, 124, '#cfe3f2', 10), 175, 175, 1, 2)
b += path('M310,190 C370,120 470,130 520,190', 'none', 5, 'marker-end="url(#a)"') + T(560, 160, 'turn it over', 's', 'start')
put(U, 'setup.g1.2', b)

# ---------- where-life-lives a1.0: six foods on a plate
U = 'sci.habitats.where-life-lives.L4'
b = bg() + circ(400, 310, 270, '#fff') + circ(400, 310, 215, '#eef3f6')
def chilli(): return path('M-50,-20 C-10,-50 40,-30 50,10 C55,30 35,40 30,28 C25,0 0,-8 -40,0Z', RED) + rect(-62, -28, 20, 14, GREEN, 4)
def tomato(): return circ(0, 0, 40, '#e0342c') + poly([(0, -36), (8, -52), (16, -34), (34, -38), (22, -26), (30, -12), (10, -20), (-10, -20), (-30, -12), (-22, -26), (-34, -38), (-16, -34), (-8, -52)], GREEN).replace('class="o"', 'class="o" style="stroke-width:3"')
def potato(): return f'<path class="o" d="M-48,0 C-50,-30 -10,-40 25,-34 C58,-26 56,18 20,32 C-15,44 -46,30 -48,0Z" fill="#c9a36a"/>' + ''.join(dot(x, y, 3.5) for x, y in ((-20, -8), (14, 8), (30, -12), (-4, 18)))
def cashew(x, y, r): return g(f'<path class="o" d="M-24,-10 C-24,-30 14,-34 24,-14 C28,-4 22,4 14,2 C8,0 8,-8 0,-8 C-4,2 -2,24 -20,22 C-30,20 -26,4 -24,-10Z" fill="#efd9a8"/>', x, y, 1, r)
def cashews(): return cashew(-22, 8, -20) + cashew(26, -8, 160) + cashew(18, 26, 40)
def pepper(): return ''.join(circ(x, y, 9, '#3b3030') for x, y in ((-30, -10), (-8, -22), (14, -12), (34, 4), (-18, 12), (6, 10), (-4, 30), (22, 28), (-36, 22)))
def mng(): return mango(0, 0, 1.5)
items = [(chilli, 'chilli'), (tomato, 'tomato'), (potato, 'potato'), (cashews, 'cashews'), (pepper, 'peppercorns'), (mng, 'mango')]
for i, (fn, nm) in enumerate(items):
    x, y = 250 + (i % 3) * 150, 245 + (i // 3) * 140
    b += g(fn(), x, y) + T(x, y + 75, nm, 's')
put(U, 'setup.a1.0', b)

# ---------- diseases spot.4: measuring cup upside down on a bottle
U = 'sci.health.diseases-and-medicines.L5'
b = bg() + rect(-10, 500, 820, 120, WOOD, 0) + thin(0, 500, 800, 500, INK, 5)
b += rect(300, 270, 200, 230, '#a8642a', 24) + rect(340, 215, 120, 60, '#a8642a', 6) + rect(325, 340, 150, 110, WH, 4) + lines(345, 370, 110, 3, 26, GREY, 5)
b += path('M335,215 L465,215 L455,60 L345,60Z', '#d4eefa') + rect(330, 205, 140, 20, '#eaf6fb', 4)
for k, y in enumerate((100, 140, 180)): b += thin(345 + k * 2, y, 395, y, INK, 4) + thin(405, y, 455 - k * 2, y, INK, 4)
b += T(400, 45, 'cup upside down', 's') + T(400, 560, 'the bottle top is under the cup', 's')
put(U, 'spot.4', b)

# ---------- safe-at-home c1.0: pretend blade, sleeve, slot box
U = 'sci.health.safe-at-home.L2'
b = bg()
blade = g(rect(-20, -150, 40, 190, '#e6d6b0', 3) + rect(-26, 20, 52, 28, YEL, 2) + rect(-28, 40, 56, 190, '#f2d36b', 4) + ''.join(thin(-28, 70 + k * 30, -10, 70 + k * 30, INK, 3) for k in range(5)), 200, 270, 1)
b += blade + T(200, 540, 'Pretend blade', 's')
sleeve = rect(340, 150, 120, 270, '#c9a36a', 6) + rect(355, 150, 90, 70, '#8a6a46', 3) + path('M340,150 L460,150 L460,420 L340,420Z', 'none') + thin(400, 150, 400, 420, INK, 3, '8 8')
b += sleeve + g(rect(-20, -90, 40, 150, '#e6d6b0', 3), 400, 180, 1) + T(400, 540, 'Folded sleeve', 's')
box = rect(540, 300, 200, 190, '#c9a36a', 6) + rect(600, 300, 80, 14, '#3b2a1a', 2) + poly([(540, 300), (565, 270), (765, 270), (740, 300)], '#dcc08a')
b += box + g(rect(-18, -110, 36, 100, '#e6d6b0', 3) + rect(-24, -20, 48, 24, YEL, 2), 640, 190, 1) + T(640, 540, 'Box with a slot', 's')
put(U, 'setup.c1.0', b)

# ---------- asking-questions L3 spot.4: a chart on a clipboard
U = 'sci.how-we-know.asking-questions.L3'
b = bg('#e8f1f7') + rect(80, 120, 640, 40, '#b8c4d0', 6) + rect(110, 100, 20, 150, '#b8c4d0', 4) + rect(670, 100, 20, 150, '#b8c4d0', 4)
b += rect(230, 70, 340, 470, '#c9a36a', 14) + rect(260, 110, 280, 410, WH, 4) + rect(350, 55, 100, 40, GREY, 10) + circ(400, 75, 8, '#d6dbe3')
b += T(400, 150, 'Temperature', 's')
rows = [('6 am', '37.2'), ('10 am', '38.0'), ('2 pm', '37.6'), ('6 pm', '37.0')]
b += thin(280, 170, 520, 170, INK, 4) + thin(400, 170, 400, 500, INK, 3)
for k, (t, v) in enumerate(rows):
    y = 215 + k * 70
    b += T(340, y, t, 's') + T(460, y, v + ' °C', 's') + thin(280, y + 28, 520, y + 28, GREY, 3)
b += T(400, 575, 'an example chart: a time and a reading in each row', 's')
put(U, 'spot.4', b)

# ---------- asking-questions L4 spot.0: a cold bottle sweating
U = 'sci.how-we-know.asking-questions.L4'
b = bg() + rect(-10, 450, 820, 160, '#c9a36a', 0) + thin(0, 450, 800, 450, INK, 5)
b += ell(400, 520, 150, 34, '#b98a5a').replace('class="o"', 'class="o" style="stroke:none"') + ell(400, 520, 150, 34, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="3 0"')
b += ell(400, 512, 80, 18, '#7a5a3a').replace('class="o"', 'class="o" style="stroke:none"')
bot = path('M-62,0 C-62,-50 -26,-70 -24,-120 L-24,-230 L24,-230 L24,-120 C26,-70 62,-50 62,0 L62,50 Q62,66 46,66 L-46,66 Q-62,66 -62,50Z', '#7fcf9a') + rect(-27, -252, 54, 26, '#d9a441', 4) + rect(-62, -30, 124, 64, WH, 0)
b += g(bot, 400, 440, 1.2)
import random as _r
rn = _r.Random(3)
for _ in range(16): b += f'<ellipse cx="{rn.randint(345, 455)}" cy="{rn.randint(310, 480)}" rx="5" ry="7" fill="#e6f6ff" stroke="{INK}" stroke-width="2"/>'
b += T(400, 592, 'drops on the bottle, a wet ring below', 's') + T(180, 300, 'cold bottle', 't')
put(U, 'spot.0', b)

# ---------- stories-of-discovery spot.1: a drop on a leaf
U = 'sci.how-we-know.stories-of-discovery.L4'
b = bg() + path('M60,300 C200,100 560,80 740,300 C560,520 200,500 60,300Z', '#6fb84a')
def veins(sc, cx, cy, col):
    v = thin(cx - 340 * sc, cy, cx + 330 * sc, cy, col, 6 * sc)
    for k in range(-3, 4):
        if k: v += thin(cx + k * 85 * sc, cy, cx + k * 85 * sc + 70 * sc, cy - 150 * sc, col, 4 * sc) + thin(cx + k * 85 * sc, cy, cx + k * 85 * sc + 70 * sc, cy + 150 * sc, col, 4 * sc)
    return v
b += veins(1, 400, 300, '#2f6f2f')
b += '<clipPath id="dr"><circle cx="430" cy="300" r="95"/></clipPath>'
b += circ(430, 300, 95, '#a8dc7a') + f'<g clip-path="url(#dr)">{veins(1.9, 430, 300, "#2f6f2f")}</g>'
b += f'<circle cx="430" cy="300" r="95" fill="none" stroke="{INK}" stroke-width="5"/>' + ell(395, 262, 20, 12, '#fff').replace('class="o"', 'class="o" style="stroke:none;opacity:.8"')
b += T(430, 440, 'inside the drop the veins look bigger', 's') + T(400, 50, 'A drop of water on a leaf')
put(U, 'spot.1', b)

# ---------- india government-and-rights spot.1: a project board beside a half-built road
U = 'sci.india.government-and-rights.L3'
b = bg('#d4eefa') + rect(-10, 380, 820, 230, '#9bc86a', 0) + path('M-10,520 L500,470 L500,522 L-10,600Z', '#4a4a55') + thin(-10, 560, 500, 496, '#fff', 4, '24 16')
b += path('M500,470 L810,440 L810,500 L500,522Z', '#c9b48a')
b += rect(190, 160, 12, 260, '#6b6b75', 2) + rect(498, 160, 12, 260, '#6b6b75', 2) + rect(150, 80, 400, 230, '#2f6fa8', 8)
for k, nm in enumerate(('Work', 'Cost', 'Start', 'Finish')):
    y = 140 + k * 42
    b += T(180, y, nm, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#2f6fa8"').replace('text-anchor="middle"', 'text-anchor="start"') + thin(290, y - 7, 520, y - 7, '#fff', 4, '3 9')
b += rect(165, 95, 370, 8, '#fff', 3)
b += T(660, 400, 'road work', 's') + g(poly([(0, -20), (22, 14), (-22, 14)], ORG), 640, 360, 1)
put(U, 'spot.1', b)

# ---------- invisible-light p1.1: half of each square covered by card, on a sunny sill
U = 'sci.light.invisible-light.L4'
b = bg('#d9e8f2') + rect(40, 60, 720, 320, '#bfe3f5', 4) + sun(120, 140, 36) + rect(20, 380, 760, 110, WOOD, 6) + rect(0, 490, 800, 110, '#f2e3c4', 0)
for k in range(5): b += thin(180 + k * 70, 110 + k * 5, 290 + k * 90, 360, '#ffe78a', 5, '16 14')
for k, (x, c) in enumerate(((190, '#e8453b'), (400, '#3f7fd4'), (610, '#4aa84a'))):
    b += rect(x - 70, 285, 140, 140, c, 2) + rect(x - 70, 285, 140, 70, '#c9a36a', 2) + rect(x - 18, 270, 14, 50, GREY, 6) + rect(x - 22, 305, 22, 3, GREY, 1)
b += T(400, 550, 'a card covers the top half of each square', 's')
put(U, 'setup.p1.1', b)

# ---------- light-in-space a2.2: planet string with flags
U = 'sci.light.light-in-space.L4'
b = bg() + thin(120, 400, 740, 400, '#c9a36a', 7)
b += g(rect(-34, -22, 68, 44, GREY, 8) + rect(-6, -22, 12, 44, YEL, 0) + poly([(34, -22), (60, -36), (60, 36), (34, 22)], '#fff7b8'), 86, 400, 1) + T(86, 460, 'torch', 's')
for x, lab, tx in ((171, '1', '1'), (256, '1/4', '¼'), (511, '1/25', '1/25')):
    b += thin(x, 400, x, 235, INK, 4) + rect(x, 235, 84, 70, WH, 4) + T(x + 42, 282, lab, 't') + circ(x, 400, 8, RED)
b += T(400, 550, 'Each flag shows how much sunlight reaches it', 's')
put(U, 'setup.a2.2', b)

# ---------- compass-and-earth p1.1: a bowl of water with a floating needle
U = 'sci.magnets.compass-and-earth.L4'
b = bg() + rect(0, 330, 800, 270, WOOD, 0) + sun(690, 110, 34) + T(690, 190, 'morning', 's')
b += ell(400, 400, 230, 70, '#e8ecf2') + ell(400, 400, 190, 52, '#9ad3ee') + ell(400, 400, 190, 52, 'none').replace('fill="none"', 'fill="none"')
b += ell(400, 400, 120, 30, 'none').replace('class="o"', 'class="o" style="stroke:#fff;stroke-width:3;fill:none"')
b += g(poly([(-90, -4), (90, -4), (90, 4), (-90, 4)], GREY) + poly([(-90, -4), (0, -4), (0, 4), (-90, 4)], RED), 400, 392, 1, -12)
b += rect(120, 500, 190, 16, '#f2ede0', 2) + T(215, 560, 'tape marks the spot', 's') + T(400, 290, 'bowl of water, needle floating', 's')
put(U, 'setup.p1.1', b)

# ---------- electricity-from-magnets spot.5: a pole with a grey box near the top
U = 'sci.magnets.electricity-from-magnets.L4'
b = bg('#d4eefa') + rect(-10, 500, 820, 110, '#9bc86a', 0) + thin(0, 500, 800, 500, INK, 5)
b += rect(390, 90, 24, 420, '#8f8f98', 3) + rect(300, 110, 204, 14, '#6b6b75', 3) + rect(330, 150, 14, 30, '#d6dbe3', 3) + rect(460, 150, 14, 30, '#d6dbe3', 3)
b += rect(352, 190, 100, 110, '#b0b6c2', 8) + rect(360, 180, 84, 14, '#6b6b75', 3) + ''.join(thin(362, 215 + k * 20, 442, 215 + k * 20, INK, 3) for k in range(4))
for ex, ex2 in ((90, 'l'), (710, 'r')):
    b += house(ex, 440, .9)
    sx = 100 if ex2 == 'l' else 700
    xs = 337 if ex2 == 'l' else 467
    b += f'<path d="M{xs},180 Q{(xs + sx) / 2},330 {sx},400" fill="none" stroke="{INK}" stroke-width="4"/>'
b += f'<path d="M337,128 Q150,170 100,160" fill="none" stroke="{INK}" stroke-width="3"/>' + f'<path d="M467,128 Q650,170 720,150" fill="none" stroke="{INK}" stroke-width="3"/>'
b += T(570, 280, 'grey box', 's') + thin(520, 275, 460, 255, INK, 3) + T(400, 570, 'wires run from the pole to the houses', 's')
put(U, 'spot.5', b)

# ---------- poles spot.1: magnet catch on a cupboard (top view)
U = 'sci.magnets.poles.L5'
b = bg() + rect(120, 160, 190, 260, WOOD, 4) + rect(490, 160, 190, 260, '#e6c28a', 4)
b += rect(310, 250, 40, 80, RED, 3) + rect(310, 250, 20, 80, BLUE, 3) + rect(450, 250, 40, 80, GREY, 3)
b += rect(350, 275, 100, 30, 'none', 0).replace('class="o"', 'class="o" style="stroke:none"') + thin(350, 290, 450, 290, INK, 3, '6 8')
b += T(215, 470, 'cupboard frame', 's') + T(585, 470, 'door', 's') + T(410, 205, 'small flat magnet', 's') + thin(400, 215, 340, 262, INK, 3) + T(400, 375, 'steel plate', 's') + thin(420, 360, 460, 330, INK, 3) + T(400, 90, 'Seen from above, door nearly shut')
put(U, 'spot.1', b)

# ---------- poles a1.0: a magnet on paper, a clip hanging below
b = bg() + rect(80, 280, 640, 14, '#f2ede0', 2) + g(rect(-70, -26, 140, 52, BLUE, 6) + rect(-70, -26, 70, 52, RED, 6), 400, 254, 1)
b += '<path d="M386,296 L386,342 Q386,364 400,364 Q414,364 414,342 L414,306 Q414,294 404,294 Q394,294 394,306 L394,340" fill="none" stroke="#8f8f98" stroke-width="6" stroke-linecap="round"/>'
b += T(400, 400, 'The clip hangs under the paper', 's') + T(400, 100, 'Magnet on top of the paper', 't')
put('sci.magnets.poles.L5', 'setup.a1.0', b)

# ---------- properties spot.5: a coconut palm bending in the wind
U = 'sci.materials.properties.L4'
b = bg('#d4eefa') + rect(-10, 500, 820, 110, '#9bc86a', 0) + thin(0, 500, 800, 500, INK, 5)
b += f'<path class="o" d="M330,500 C350,400 380,300 450,200 L486,222 C425,310 402,400 400,500Z" fill="#9a6a3a"/>'
tx, ty = 468, 210
for ex, ey, cy in ((600, 190, 120), (570, 270, 150), (350, 150, 120), (330, 240, 190), (640, 250, 170), (540, 110, 70)):
    b += f'<path class="o" d="M{tx},{ty} Q{(tx + ex) / 2},{cy} {ex},{ey} Q{(tx + ex) / 2},{cy + 40} {tx},{ty}Z" fill="{GREEN}"/>'
b += circ(tx, ty + 6, 12, '#6b4a2e')
for y in (110, 170, 230, 290): b += f'<path d="M60,{y} q40,-18 80,0 t80,0" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>'
b += T(150, 345, 'wind', 's') + T(400, 565, 'thick at the bottom, thinner higher up', 's')
put(U, 'spot.5', b)

# ---------- sorting spot.2: three baskets of mangoes of different sizes at a stall
U = 'sci.materials.sorting-materials.L4'
b = bg('#f5e6c8') + rect(0, 430, 800, 170, '#b98a5a', 0) + thin(0, 430, 800, 430, INK, 5)
cols = ['#f2b632', '#e6a93a', '#9ccb4a', '#f2b632']
for x, sz, rows, nm in ((160, .6, (5, 4, 2), 'small'), (400, 1.0, (3, 2, 1), 'medium'), (640, 1.5, (2, 1), 'large')):
    bd = ''; k = 0
    for r, n in enumerate(rows):
        for c in range(n):
            bd += mango(x + (c - (n - 1) / 2) * 58 * sz, 425 - 22 * sz - r * 36 * sz, sz, cols[k % 4], -20 + k * 17); k += 1
    b += bd + path(f'M{x - 100},425 L{x + 100},425 L{x + 80},525 L{x - 80},525Z', '#d9a066') + ''.join(thin(x - 90 + k * 26, 435, x - 75 + k * 24, 520, '#a9794a', 3) for k in range(8)) + T(x, 565, nm, 's')
put(U, 'spot.2', b)

# ---------- sorting spot.3: the bottom of a plastic container with a recycling triangle
U = 'sci.materials.sorting-materials.L4'
b = bg('#e8f1f7') + rect(130, 90, 540, 410, '#d6dbe3', 40) + rect(165, 125, 470, 340, '#eaeef3', 28)
b += T(400, 560, 'underneath a plastic container', 's')
tri = [(400, 190), (530, 400), (270, 400)]
b += ''.join(f'<line x1="{tri[i][0]}" y1="{tri[i][1]}" x2="{tri[(i + 1) % 3][0]}" y2="{tri[(i + 1) % 3][1]}" stroke="{INK}" stroke-width="14" stroke-linecap="round" opacity=".0"/>' for i in range(3))
for i in range(3):
    (x1, y1), (x2, y2) = tri[i], tri[(i + 1) % 3]
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    sx, sy, ex, ey = x1 + ux * 35, y1 + uy * 35, x2 - ux * 55, y2 - uy * 55
    nx, ny = -uy, ux
    b += thin(sx, sy, ex, ey, INK, 14) + f'<polygon points="{ex + ux * 40:.0f},{ey + uy * 40:.0f} {ex + nx * 26:.0f},{ey + ny * 26:.0f} {ex - nx * 26:.0f},{ey - ny * 26:.0f}" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
b += T(400, 345, '5', 't').replace('class="t"', 'class="t" style="font-size:80px;stroke-width:0"')
put(U, 'spot.3', b)

# ---------- germs spot.6: a clay pot with a lid on a stand, a steel ladle beside it
U = 'sci.microorganisms.germs.L5'
b = bg('#f5e6c8') + rect(-10, 470, 820, 140, '#b98a5a', 0) + thin(0, 470, 800, 470, INK, 5)
b += rect(180, 410, 260, 20, '#6b6b75', 4) + rect(200, 430, 16, 60, '#6b6b75', 3) + rect(404, 430, 16, 60, '#6b6b75', 3)
b += path('M240,410 C170,380 170,250 250,200 L370,200 C450,250 450,380 380,410Z', '#c9663a') + path('M255,200 L365,200 C362,180 255,180 255,200Z', '#d97a4a')
b += path('M270,185 C270,150 350,150 350,185Z', '#b5543a') + circ(310, 142, 11, '#b5543a') + thin(205, 290, 415, 290, '#a9441e', 4) + thin(200, 330, 420, 330, '#a9441e', 4)
b += rect(640, 90, 120, 14, '#6b6b75', 4) + thin(700, 104, 700, 290, GREY, 12) + thin(700, 104, 700, 290, INK, 4)
b += circ(700, 340, 50, '#d6dbe3') + path('M650,340 A50,50 0 0 0 750,340Z', '#c0c6d0') + thin(640, 80, 760, 80, '#6b6b75', 8)
b += T(310, 540, 'clay pot with its lid', 's') + T(700, 450, 'steel ladle', 's')
put(U, 'spot.6', b)

# ---------- microbes-everywhere spot.2: wet shoes and sandals outside a door, rain beyond the verandah
U = 'sci.microorganisms.microbes-everywhere.L5'
b = bg('#c9d6e0') + rect(0, 380, 800, 220, '#b98a5a', 0) + rect(0, 0, 330, 380, '#e8d3a8', 0) + rect(60, 60, 200, 320, '#8b5a2b', 6) + circ(235, 230, 8, YEL)
b += rect(330, 0, 470, 380, '#9db3c2', 0) + rect(320, 0, 20, 400, '#8a6a46', 3) + rect(0, 380, 330, 12, '#6b4a2e', 0)
rn = random.Random(7)
for _ in range(42):
    x, y = rn.randint(350, 790), rn.randint(10, 360); b += thin(x, y, x - 8, y + 26, BLUE, 3)
def shoe(x, y, c): return g(path('M-50,0 L-50,-30 C-30,-34 -10,-50 8,-44 C20,-30 34,-14 52,-10 C60,-8 62,0 62,4 L62,12 L-52,12Z', c) + thin(-50, 6, 62, 6, WH, 4) + thin(-2, -30, 10, -20, WH, 3), x, y)
def sandal(x, y): return g(path('M-60,-4 C-60,-14 40,-14 60,-4 C66,2 60,10 50,10 L-50,10 C-60,10 -64,4 -60,-4Z', '#c9a36a') + path('M-10,-8 Q10,-34 28,-8', 'none', 8), x, y)
b += shoe(70, 520, '#4a7fd4') + shoe(200, 540, '#d4453b') + sandal(350, 520) + sandal(470, 545)
for x, y in ((70, 535), (200, 555), (350, 535), (470, 560)): b += ell(x, y, 40, 8, '#8fb4cf').replace('class="o"', 'class="o" style="stroke:none;opacity:.6"')
b += T(260, 590, 'wet shoes and sandals by the door', 's') + T(560, 250, 'rain', 't')
put(U, 'spot.2', b)

# ---------- microbes-everywhere spot.6: a chemist's counter, a strip of tablets and a prescription slip
U = 'sci.microorganisms.microbes-everywhere.L5'
b = bg('#e8f1f7') + rect(0, 120, 800, 20, '#c9ced8', 0) + rect(-10, 380, 820, 230, '#d6dbe3', 0) + thin(0, 380, 800, 380, INK, 5)
b += rect(0, 140, 800, 160, '#fff', 0) + ''.join(rect(40 + k * 110, 160, 90, 120, c, 6) for k, c in enumerate(('#bfe3f5', '#f4d6e0', '#d9efc8', '#f8e6a8', '#e0d4f0', '#bfe3f5', '#f4d6e0')))
b += g(rect(-120, -50, 240, 100, '#d6dbe3', 8) + ''.join(circ(-88 + k * 44, y, 17, '#fff') + circ(-88 + k * 44, y, 8, '#e8b46a') for k in range(5) for y in (-20, 20)), 250, 470, 1, -5)
b += g(rect(-80, -105, 160, 210, WH, 3) + T(-45, -62, 'Rx', 't') + lines(-60, -25, 120, 5, 28, GREY, 4), 560, 440, 1, 6)
b += T(250, 560, 'strip of tablets', 's') + T(560, 580, 'prescription slip', 's') + T(400, 75, 'The chemist\'s counter', 't')
put(U, 'spot.6', b)

# ---------- parasites a2.1: the table with the coat change
U = 'sci.microorganisms.parasites.L5'
b = bg() + rect(60, 70, 680, 400, WH, 8)
cols = ['Day', 'Coat A', 'Coat B', 'Total']
xs = [150, 300, 450, 620]
for x, c in zip(xs, cols): b += T(x, 118, c, 's')
b += thin(60, 135, 740, 135, INK, 4)
rows = [('4', '8', '', '8'), ('5', '16', '1', '17'), ('6', '0', '2', '2'), ('7', '0', '4', '4')]
for r, row in enumerate(rows):
    y = 185 + r * 70
    for x, v in zip(xs, row): b += T(x, y, v, 't')
    b += thin(60, y + 30, 740, y + 30, GREY, 3)
b += rect(245, 292, 110, 52, 'none', 8).replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:6"') + rect(395, 222, 110, 52, 'none', 8).replace('class="o"', 'class="o" style="stroke:#4aa3df;stroke-width:6"')
b += thin(210, 70, 210, 470, GREY, 3) + thin(375, 70, 375, 470, GREY, 3) + thin(525, 70, 525, 470, GREY, 3)
b += T(400, 520, 'Coat A is gone on day 6. Coat B starts at 1 on day 5.', 's')
put(U, 'setup.a2.1', b)

# ---------- describing-motion a1.1: a tape from the door to the coin, an arrow towards the window
U = 'sci.motion.describing-motion.L4'
b = bg('#eef3f6') + rect(100, 90, 600, 400, '#f2ede0', 4)
b += rect(100, 300, 12, 110, '#f2ede0', 0).replace('class="o"', 'class="o" style="stroke:none"') + '<path d="M100,410 A110,110 0 0 1 210,410" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 8"/>' + thin(100, 300, 100, 410, '#8b5a2b', 10)
b += rect(692, 200, 16, 190, '#bfe3f5', 2) + thin(700, 200, 700, 390, WH, 3)
b += T(100, 70, 'Door', 's') + T(700, 70, 'Window', 's')
b += rect(100, 348, 340, 14, YEL, 2) + ''.join(thin(100 + k * 34, 348, 100 + k * 34, 348 + (14 if k % 5 == 0 else 8), INK, 2.5) for k in range(11))
b += circ(450, 355, 16, '#d9a441') + circ(450, 355, 8, '#c08a2a')
b += arr(485, 355, 650, 355) + T(560, 330, 'towards the window', 's') + T(270, 400, 'tape', 's') + T(450, 395, 'coin', 's')
b += T(400, 545, 'The room seen from above', 's')
put(U, 'setup.a1.1', b)

# ---------- describing-motion ch1.2: a sponge stopper, the car slows gently
b = bg() + rect(-10, 470, 820, 140, WOOD, 0) + thin(0, 470, 800, 470, INK, 5)
b += rect(560, 380, 130, 90, '#f2d36b', 14) + ''.join(circ(x, y, 6, '#d9b84a') for x, y in ((590, 410), (630, 440), (660, 405), (600, 445)))
car = rect(-80, -30, 160, 50, '#4aa3df', 10) + rect(-50, -60, 90, 34, '#7fc4ee', 8) + circ(-48, 24, 22, '#3b3b45') + circ(48, 24, 22, '#3b3b45') + circ(-48, 24, 8, GREY) + circ(48, 24, 8, GREY)
cap = path('M-36,-100 L36,-100 L30,-62 L-30,-62Z', '#e8ecf2') + path('M-33,-84 L33,-84 L30,-64 L-30,-64Z', BLUE)
b += g(car + cap, 480, 424, 1)
b += thin(270, 360, 360, 360, INK, 5) + thin(270, 380, 340, 380, INK, 5) + T(320, 340, 'slowing gently', 's')
b += T(480, 300, 'the water stays in the cap', 's') + T(625, 520, 'sponge', 's')
put(U, 'setup.ch1.2', b)

# ---------- momentum a3.1: a slope ending on a folded towel, a marble stopped on it
U = 'sci.motion.momentum.L4'
b = bg() + rect(-10, 470, 820, 140, WOOD, 0) + thin(0, 470, 800, 470, INK, 5)
b += rect(70, 420, 100, 50, '#c0463a', 4) + rect(70, 390, 100, 30, '#4a7fd4', 4) + rect(70, 365, 100, 25, '#4aa84a', 4)
b += poly([(90, 352), (450, 458), (450, 470), (90, 366)], '#e6c28a')
b += rect(450, 436, 270, 34, '#e8593b', 6) + rect(450, 434, 270, 18, '#f4a6b8', 6) + thin(470, 470, 700, 470, INK, 0)
b += circ(560, 418, 16, '#4aa3df') + circ(555, 412, 5, '#bfe3f5').replace('class="o"', 'class="o" style="stroke:none"')
b += T(250, 330, 'slope', 's') + T(600, 390, 'marble', 's') + T(640, 515, 'folded towel', 's')
b += arr(452, 495, 560, 495) + T(505, 535, 'a short way', 's')
put(U, 'setup.a3.1', b)

# ---------- zero spot.0: the 0 key glowing, an envelope with a pin code
U = 'sci.nothing-and-forever.zero.L3'
b = bg('#e8f1f7')
b += rect(60, 90, 290, 410, '#3b3b45', 28)
for r, row in enumerate((('1', '2', '3'), ('4', '5', '6'), ('7', '8', '9'), ('*', '0', '#'))):
    for c, k in enumerate(row):
        x, y = 105 + c * 85, 125 + r * 90
        if k == '0': b += rect(x - 6, y - 6, 80, 80, '#fff1a8', 18).replace('class="o"', 'class="o" style="stroke:#f2a516;stroke-width:6"') + T(x + 34, y + 48, '0', 't').replace('class="t"', 'class="t" style="font-size:44px;stroke-width:0"')
        else: b += rect(x, y, 68, 68, '#d6dbe3', 16) + T(x + 34, y + 45, k, 't')
b += g(rect(-170, -105, 340, 210, '#fffdf5', 6) + path('M-170,-105 L0,20 L170,-105', 'none', 4) + lines(-140, 45, 150, 2, 26, GREY, 5) + rect(20, 40, 140, 50, '#fffdf5', 4) + T(90, 76, '600 028', 's'), 560, 330, 1, 3)
b += T(560, 480, 'PIN code', 's') + T(205, 545, 'phone keypad', 's')
put(U, 'spot.0', b)

# ---------- cause-effect spot.4: two steel bowls of rice and urad dal soaking at night
U = 'sci.order-chaos.cause-and-effect.L2'
b = bg('#1f2a5c') + circ(660, 110, 44, '#fff7b8') + circ(680, 100, 38, '#1f2a5c').replace('class="o"', 'class="o" style="stroke:none"') + dot(120, 100, 4, '#fff') + dot(220, 150, 3, '#fff') + dot(340, 90, 4, '#fff') + dot(470, 160, 3, '#fff')
b += rect(-10, 360, 820, 250, '#c9a36a', 0) + thin(0, 360, 800, 360, INK, 5)
def sbowl(x, grains, nm, gcol):
    b = path(f'M{x - 160},380 L{x + 160},380 L{x + 120},510 Q{x},530 {x - 120},510Z', '#d6dbe3') + ell(x, 380, 160, 34, '#eaeef3') + ell(x, 384, 140, 26, '#a9dcf2')
    rn = random.Random(x)
    for _ in range(grains):
        a = rn.random() * 6.28; r = rn.random() ** .5
        b += f'<ellipse cx="{x + math.cos(a) * 112 * r:.0f}" cy="{386 + math.sin(a) * 13 * r:.0f}" rx="9" ry="4" fill="{gcol}" stroke="{INK}" stroke-width="1.5" transform="rotate({rn.randint(-30, 30)} {x} 386)"/>'
    return b + T(x, 575, nm, 't')
b += sbowl(200, 60, 'Rice', '#fffdf5') + sbowl(590, 60, 'Urad dal', '#efe3b8') + T(400, 300, 'Soaking overnight', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a5c"')
put(U, 'spot.4', b)

# ---------- order-and-chaos a2.2: two cups after one minute
U = 'sci.order-chaos.order-and-chaos.L4'
b = bg('#fff')
def cup(x):
    return path(f'M{x - 100},160 L{x + 100},160 L{x + 80},470 L{x - 80},470Z', '#e6f4fb') + thin(x - 94, 195, x + 94, 195, BLUE, 4)
b += cup(210) + cup(590)
# streaky: curved colour streaks through the water
col = '#3a2a4a'
for k, (dy, w) in enumerate(((0, 14), (30, 10), (60, 16), (95, 9), (130, 14), (165, 10))):
    y = 240 + dy
    b += f'<path d="M{150 + k * 4},{y} C{190},{y - 30} {220},{y + 30} {270 - k * 3},{y - 10}" fill="none" stroke="{col}" stroke-opacity=".5" stroke-width="{w}" stroke-linecap="round"/>'
b += circ(590, 450, 22, '#2a1f33') + f'<path d="M590,240 L590,428" stroke="{col}" stroke-width="10" stroke-linecap="round" opacity=".85"/>'
b = b.replace(f'<path d="M590,240 L590,428" stroke="{col}" stroke-width="10" stroke-linecap="round" opacity=".85"/>', '')
b += thin(110, 160, 310, 160, INK, 5) + thin(490, 160, 690, 160, INK, 5)
b += T(210, 530, 'Stirred', 't') + T(590, 530, 'Not stirred', 't') + T(400, 90, 'After one minute', 't')
put(U, 'setup.a2.2', b)

# ---------- zero-sum g1.2: a score sheet
U = 'sci.order-chaos.zero-sum.L4'
b = bg() + rect(60, 100, 680, 390, WH, 8)
for x, c in ((300, 'Sweet-lover'), (460, 'Tangy-lover'), (640, 'Both added')): b += T(x, 150, c, 's')
b += thin(60, 175, 740, 175, INK, 4) + thin(60, 335, 740, 335, GREY, 4) + thin(220, 100, 220, 490, GREY, 3) + thin(380, 100, 380, 490, GREY, 3) + thin(540, 100, 540, 490, GREY, 3)
b += T(140, 265, 'Before', 's') + T(140, 425, 'After', 's')
b += rect(570, 215, 140, 70, 'none', 8).replace('class="o"', 'class="o" style="stroke:#4aa3df;stroke-width:5"') + rect(570, 375, 140, 70, 'none', 8).replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:5"')
b += T(400, 545, 'Add both scores in each row, then compare the rows', 's')
put(U, 'setup.g1.2', b)

# ---------- rocks a2.0: three heaps of salt, sugar and mishri on a dark plate, with a lens
U = 'sci.planet-earth.rocks.L4'
b = bg() + circ(400, 330, 270, '#3b3b45') + circ(400, 330, 235, '#4a4a55')
def heap(x, y, w, h, col, dots, seed):
    rn = random.Random(seed)
    bd = path(f'M{x - w},{y} Q{x - w * .5},{y - h * .2} {x},{y - h} Q{x + w * .5},{y - h * .2} {x + w},{y}Z', col)
    for _ in range(dots):
        px = x + rn.uniform(-w * .7, w * .7); py = y - rn.uniform(4, h * .8) * (1 - abs(px - x) / w) - 6
        bd += dot(px, py, 3, INK if col != '#2b2b33' else '#fff')
    return bd
b += heap(230, 360, 90, 90, '#fffdf5', 24, 1) + heap(400, 410, 90, 90, '#fff8e6', 40, 2) + heap(570, 360, 90, 100, '#e8c27a', 14, 3)
b += T(230, 400, 'salt', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#3b3b45"') + T(400, 455, 'sugar', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#3b3b45"') + T(570, 400, 'mishri', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#3b3b45"')
b += circ(560, 180, 54, '#d4eefa').replace('class="o"', 'class="o" style="stroke-width:8"') + thin(600, 220, 665, 290, '#6b4a2e', 16) + thin(600, 220, 665, 290, INK, 4)
put(U, 'setup.a2.0', b)

# ---------- rocks a2.1: a cube of salt, a tiny sugar grain, a big mishri crystal, close up
b = bg()
def cube(x, y, s, f1, f2, f3): return poly([(x, y), (x + s, y - s * .45), (x + s * 1.9, y), (x + s, y + s * .45)], f1) + poly([(x, y), (x + s, y + s * .45), (x + s, y + s * 1.5), (x, y + s * 1.05)], f2) + poly([(x + s, y + s * .45), (x + s * 1.9, y), (x + s * 1.9, y + s * 1.05), (x + s, y + s * 1.5)], f3)
b += cube(80, 230, 110, '#ffffff', '#dfe6ec', '#c5ced8') + T(185, 450, 'a cube of salt', 's')
b += g(poly([(0, 0), (30, -14), (60, 0), (46, 24), (14, 26)], '#fff8e6') + thin(0, 0, 14, 26, INK, 2), 330, 330, 1) + T(360, 450, 'a tiny sugar grain', 's')
b += poly([(520, 230), (580, 170), (680, 190), (730, 260), (700, 350), (610, 380), (540, 330)], '#f0dcae') + ''.join(thin(625, 275, x, y, INK, 3) for x, y in ((520, 230), (580, 170), (680, 190), (730, 260), (700, 350), (610, 380), (540, 330)))
b += T(630, 450, 'a large mishri crystal', 's') + T(400, 70, 'Close up: drawn much bigger than real') + T(400, 520, 'Salt crystals are cubes', 's')
put(U, 'setup.a2.1', b)

# ---------- rocks a3.0: a clear bottle half full of cloudy water with soil, sand and gravel
b = bg() + path('M-80,440 L-80,-40 Q-80,-80 -50,-110 L-30,-150 L-30,-200 L30,-200 L30,-150 L50,-110 Q80,-80 80,-40 L80,440 Q80,470 50,470 L-50,470 Q-80,470 -80,440Z', '#e6f4fb').join(['<g transform="translate(400 210) scale(.75)">', '</g>'])
rn = random.Random(4)
water = '<g transform="translate(400 210) scale(.75)"><clipPath id="bw"><path d="M-80,160 L80,160 L80,440 Q80,470 50,470 L-50,470 Q-80,470 -80,440Z"/></clipPath><g clip-path="url(#bw)"><rect x="-90" y="160" width="180" height="320" fill="#d9c7a0"/>'
for _ in range(60): water += f'<circle cx="{rn.randint(-70, 70)}" cy="{rn.randint(175, 455)}" r="{rn.choice([2, 2, 3, 3, 4])}" fill="#8a6a46"/>'
for _ in range(30): water += f'<circle cx="{rn.randint(-70, 70)}" cy="{rn.randint(300, 455)}" r="{rn.choice([5, 6, 7])}" fill="#8f8f98" stroke="{INK}" stroke-width="1.5"/>'
water += '</g><path d="M-80,160 L80,160" stroke="#fff" stroke-width="4"/></g>'
b += water + '<g transform="translate(400 210) scale(.75)"><path d="M-80,440 L-80,-40 Q-80,-80 -50,-110 L-30,-150 L-30,-200 L30,-200 L30,-150 L50,-110 Q80,-80 80,-40 L80,440 Q80,470 50,470 L-50,470 Q-80,470 -80,440Z" fill="none" stroke="#1f2440" stroke-width="4"/></g>'
b += T(620, 330, 'soil, sand and gravel', 's') + T(620, 365, 'swirling in the water', 's') + T(160, 100, 'Bottle half full')
put(U, 'setup.a3.0', b)

# ---------- structure-of-earth ch1.1: a board slid 3 cm, the straw bends or tears
U = 'sci.planet-earth.structure-of-earth.L5'
b = bg('#e8d8b8') + rect(60, 150, 680, 150, '#c9a36a', 6) + rect(60, 300, 680, 150, '#c9a36a', 6)
b = b.replace(rect(60, 300, 680, 150, '#c9a36a', 6), rect(100, 318, 680, 150, '#c9a36a', 6))
b += thin(430, 300, 430, 318, '#e8d8b8', 0)
b += path('M360,260 L420,300 C440,306 430,318 420,320 L360,380', 'none', 14, 'style="stroke:#7fc4ee"') if False else ''
b += f'<path d="M370,230 L370,300 L410,320 L410,392" fill="none" stroke="#f2d36b" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>' + f'<path d="M370,230 L370,300 L410,320 L410,392" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity=".5"/>'
b += rect(335, 205, 50, 26, '#e8ecf2', 3).replace('class="o"', 'class="o" style="fill-opacity:.7"') + rect(385, 380, 50, 26, '#e8ecf2', 3).replace('class="o"', 'class="o" style="fill-opacity:.7"')
b += arr(620, 240, 620, 190, INK, 6).replace('<line', '<line') if False else ''
b += arr(610, 360, 610, 420, INK, 6) + arr(190, 400, 190, 360, INK, 6) if False else ''
b += arr(480, 480, 610, 480, INK, 6)
b += T(220, 520, 'one board slid 3 cm along the gap', 's').replace('x="220"', 'x="400"') + T(520, 130, 'the straw bends or tears at the gap', 's').replace('x="520"', 'x="400"')
b += T(560, 340, 'gap', 's', 'start') if False else ''
put(U, 'setup.ch1.1', b)

# ---------- colours-of-fruit-and-flowers spot.1: lemon juice on purple cabbage in a salad
U = 'sci.plants.colours-of-fruit-and-flowers.L4'
b = bg() + rect(-10, 470, 820, 140, WOOD, 0) + thin(0, 470, 800, 470, INK, 5)
b += path('M110,300 L690,300 C680,430 560,500 400,500 C240,500 120,430 110,300Z', '#f2ede0') + ell(400, 300, 290, 46, '#fffdf5')
rn = random.Random(9)
for _ in range(46):
    x, y = rn.randint(160, 640), rn.randint(285, 318)
    pink = x > 380 and y < 308 and abs(x - 520) < 120
    c = '#f06aa0' if pink else rn.choice(['#7a3a8f', '#8a4fb3', '#6a2f80'])
    b += f'<path d="M{x - 24},{y} Q{x},{y - 18} {x + 24},{y}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>'
for x, y in ((250, 292), (320, 305), (200, 310)): b += ell(x, y, 22, 10, '#e8593b')
b += g(circ(0, 0, 60, '#f6e27a') + circ(0, 0, 48, '#fff3a8') + ''.join(thin(0, 0, math.cos(k * 1.047) * 46, math.sin(k * 1.047) * 46, '#f6e27a', 3) for k in range(6)), 560, 130, 1, 20)
for x, y in ((520, 225), (545, 245), (530, 270)): b += drop(x, y, .6, '#f6e27a')
b += T(400, 545, 'purple cabbage', 's') + T(400, 585, 'turns pink where the lemon juice lands', 's')
put(U, 'spot.1', b)

# ---------- plant-parts a3.1: the same tendril, straight, slightly bent, and curled into a hook
U = 'sci.plants.plant-parts.L3'
b = bg()
for x, d, lab in ((150, 'M0,0 L0,-250', 'straight'), (400, 'M0,0 L0,-150 C0,-200 25,-235 60,-235', 'slightly bent'), (650, 'M0,0 L0,-120 C0,-190 70,-210 80,-160 C86,-125 40,-120 38,-155 C37,-175 62,-178 62,-160', 'curled into a hook')):
    b += g(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#7ab648" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>', x, 430, 1) + T(x, 520, lab, 's')
b += T(400, 60, 'The same tendril, drawn three times')
put(U, 'setup.a3.1', b)

# ---------- water-transport a1.2: a white flower the next day, petals blue on one side and red on the other
U = 'sci.plants.water-transport.L3'
b = bg()
def cupw(x, col): return path(f'M{x - 70},330 L{x + 70},330 L{x + 58},520 L{x - 58},520Z', '#eaf4fa') + path(f'M{x - 66},380 L{x + 66},380 L{x + 58},520 L{x - 58},520Z', col)
b += cupw(310, '#7fb8ee') + cupw(490, '#f08a8a')
b += f'<path d="M310,500 C320,420 395,380 400,250" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M310,500 C320,420 395,380 400,250" fill="none" stroke="#7ab648" stroke-width="9" stroke-linecap="round"/>'
b += f'<path d="M490,500 C480,420 405,380 400,250" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M490,500 C480,420 405,380 400,250" fill="none" stroke="#7ab648" stroke-width="9" stroke-linecap="round"/>'
for k in range(5):
    a = math.radians(90 + k * 36 + 18); cx, cy = 400 + math.cos(a) * 52, 190 + math.sin(a) * 52
    b += g(ell(0, 0, 46, 24, '#8fc4f2'), cx, cy, 1, math.degrees(a))
for k in range(5):
    a = math.radians(-90 + k * 36 + 18); cx, cy = 400 + math.cos(a) * 52, 190 + math.sin(a) * 52
    b += g(ell(0, 0, 46, 24, '#f59a9a'), cx, cy, 1, math.degrees(a))
b += circ(400, 190, 24, YEL) + thin(400, 110, 400, 150, INK, 3, '6 8')
b += T(160, 220, 'blue side', 's') + T(640, 220, 'red side', 's') + T(400, 570, 'One stem split between two cups', 's')
put(U, 'setup.a1.2', b)

# ---------- water-transport L4 spot.3: a dry field with a white crust of salt on cracked soil, wilted rows
U = 'sci.plants.water-transport.L4'
b = bg('#fbeed2') + sun(660, 110, 40) + rect(-10, 280, 820, 330, '#c9a36a', 0) + thin(0, 280, 800, 280, INK, 5)
rn = random.Random(11)
for _ in range(14): b += ell(rn.randint(50, 750), rn.randint(320, 570), rn.randint(40, 90), rn.randint(6, 12), '#fffdf5').replace('class="o"', 'class="o" style="stroke:none;opacity:.95"')

def wilt(s):
    st = '<path d="M0,0 C0,-40 8,-60 34,-62 C52,-62 62,-44 60,-20" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
    return st % INK.replace('#1f2440', '#1f2440') if False else (f'<path d="M0,0 C0,-40 8,-60 34,-62 C52,-62 62,-44 60,-20" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M0,0 C0,-40 8,-60 34,-62 C52,-62 62,-44 60,-20" fill="none" stroke="#9aa84a" stroke-width="7" stroke-linecap="round"/>'
            + g(ell(0, 0, 22, 9, '#aab85a'), 52, -30, 1, 80) + g(ell(0, 0, 22, 9, '#aab85a'), 14, -48, 1, 110))
for row, y in enumerate((350, 430, 520)):
    for x in range(100 + row * 40, 760, 170): b += g(wilt(1), x, y, .8 + row * .25)
b += T(400, 580, 'dry soil, white salt crust, wilted plants', 's')
put(U, 'spot.3', b)

# ---------- what-plants-need spot.3: a balcony plant drooping in afternoon sun and upright at sunset
U = 'sci.plants.what-plants-need.L3'
def balcony(x0, droop, sky, sunx, suny, label):
    w = 360
    b = f'<clipPath id="bp{x0}"><rect x="{x0}" y="90" width="{w}" height="400"/></clipPath><g clip-path="url(#bp{x0})">' + rect(x0, 90, w, 400, sky, 0)
    b += sun(sunx, suny, 30) + rect(x0, 380, w, 120, '#d6dbe3', 0) + rect(x0, 300, w, 14, '#8f8f98', 0)
    b += ''.join(rect(x0 + 20 + k * 50, 314, 10, 66, '#8f8f98', 0) for k in range(7)) + thin(x0, 380, x0 + w, 380, INK, 5)
    px = x0 + 180
    b += path(f'M{px - 50},400 L{px + 50},400 L{px + 38},470 L{px - 38},470Z', TERRA) + rect(px - 56, 388, 112, 18, '#d97a4a', 4)
    if droop:
        b += f'<path d="M{px},392 C{px - 6},350 {px + 30},330 {px + 60},350 C{px + 80},370 {px + 70},400 {px + 66},430" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M{px},392 C{px - 6},350 {px + 30},330 {px + 60},350 C{px + 80},370 {px + 70},400 {px + 66},430" fill="none" stroke="#7ab648" stroke-width="7" stroke-linecap="round"/>'
        for lx, ly, r in ((px + 62, 420, 70), (px + 12, 342, -70), (px + 70, 372, 80), (px - 6, 372, -100)): b += g(ell(0, 0, 32, 14, '#8fb23a'), lx, ly, 1, r)
    else:
        b += f'<path d="M{px},392 L{px},250" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M{px},392 L{px},250" fill="none" stroke="#7ab648" stroke-width="7" stroke-linecap="round"/>'
        for lx, ly, r in ((px - 34, 340, -20), (px + 34, 340, 20), (px - 34, 290, -25), (px + 34, 290, 25), (px, 245, -90)): b += g(ell(0, 0, 34, 15, '#7ab648'), lx, ly, 1, r)
    return b + '</g>' + rect(x0, 90, w, 400, 'none', 0) + T(x0 + w / 2, 535, label)
b = bg() + balcony(30, True, '#d4eefa', 320, 150, 'Afternoon') + balcony(410, False, '#f6b07a', 705, 262, 'Sunset')
put(U, 'spot.3', b)

# ---------- plant-life-cycle spot.1: green mangoes in straw in a wicker basket at a roadside stall
U = 'sci.seeds-and-life-cycles.plant-life-cycle.L4'
b = bg('#f5e6c8') + rect(-10, 450, 820, 160, '#b98a5a', 0) + thin(0, 450, 800, 450, INK, 5)
rn = random.Random(5)
b += path('M150,330 L650,330 L610,500 L190,500Z', '#c9a36a')
for k in range(11): b += thin(160 + k * 48, 340, 195 + k * 42, 495, '#a9794a', 4)
for y in (370, 420, 460): b += thin(165 + (y - 330) * .25, y, 640 - (y - 330) * .25, y, '#a9794a', 4)
for x, y, r in ((260, 300, 10), (330, 280, -20), (410, 296, 15), (480, 280, -10), (550, 300, 20), (300, 330, 0), (390, 335, 0), (470, 332, 0)):
    b += mango(x, y - 4, 1.35, '#8fc24a' if x % 3 else '#a9d25a', r)
for k in range(14):
    x = rn.randint(170, 640); y = rn.randint(318, 345)
    b += thin(x, y, x + rn.randint(-30, 30), y - rn.randint(18, 34), '#e8c860', 4)
b += path('M150,330 L650,330 L640,365 L160,365Z', '#c9a36a') + ''.join(thin(190 + k * 50, 335, 190 + k * 50, 362, '#a9794a', 4) for k in range(10))
b += T(400, 560, 'green mangoes in straw', 's')
put(U, 'spot.1', b)

# ---------- pollination a2.2: a banana cut across, three faint parts and tiny dark specks in the centre
U = 'sci.seeds-and-life-cycles.pollination.L5'
b = bg('#fff')
peel = 'M400,100 L520,150 C570,210 560,350 480,420 L400,445 L320,420 C240,350 230,210 280,150Z'
b += f'<path class="o" d="M400,95 C470,95 540,140 548,235 C556,335 480,440 400,440 C320,440 244,335 252,235 C260,140 330,95 400,95Z" fill="#e8d36a"/>'
b += f'<path class="o" d="M400,125 C455,125 515,160 520,238 C527,325 465,412 400,412 C335,412 273,325 280,238 C285,160 345,125 400,125Z" fill="#fff8e0"/>'
for a in (90, 210, 330):
    r = math.radians(a - 90); b += f'<path d="M400,270 L{400 + math.cos(r) * 125:.0f},{270 + math.sin(r) * 125:.0f}" stroke="#e8dcb0" stroke-width="6" stroke-linecap="round"/>'
b += circ(400, 270, 30, '#f6efd0').replace('class="o"', 'class="o" style="stroke-width:2;opacity:.7"')
rn = random.Random(8)
for _ in range(14): b += dot(400 + rn.uniform(-24, 24), 270 + rn.uniform(-24, 24), 3, '#3b2a1a')
b += thin(560, 230, 440, 262, INK, 3) + T(640, 220, 'tiny dark specks', 's') + T(400, 520, 'A banana cut across', 't') + T(400, 565, 'three faint parts around the middle', 's')
put(U, 'setup.a2.2', b)

# ---------- seed-dispersal a3.0: a bowl of water, and the seeds and fruit parts, each on its own
U = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
b = bg() + rect(-10, 400, 820, 210, WOOD, 0) + thin(0, 400, 800, 400, INK, 5)
b += path('M70,260 L340,260 C340,380 300,440 205,440 C110,440 70,380 70,260Z', '#e8ecf2') + ell(205, 262, 135, 28, '#bfe3f5') + ell(205, 262, 135, 28, 'none')
items = [(410, 'rajma', lambda: path('M-24,0 C-24,-18 22,-18 26,-2 C28,14 -20,18 -24,0Z', '#a9441e') + thin(-12, -2, 10, 2, '#fff6e0', 3)),
         (520, 'chana', lambda: f'<path class="o" d="M-18,6 C-22,-10 -8,-18 6,-14 L16,-20 C20,-10 20,2 14,10 C4,18 -14,16 -18,6Z" fill="#d4a24a"/>'),
         (630, 'sesame', lambda: ''.join(g(ell(0, 0, 8, 4, '#fff6e0'), x, y, 1, r) for x, y, r in ((-12, -4, 20), (6, -8, -30), (12, 6, 10), (-8, 8, 40), (0, 0, 0)))),
         (740, 'mustard', lambda: ''.join(circ(x, y, 5, '#3b2a1a') for x, y in ((-12, -4), (4, -10), (12, 4), (-6, 8), (0, 0)))),
         (480, 'coir', lambda: path('M-50,-12 C-30,-30 20,-30 50,-10 C60,6 40,22 0,22 C-40,22 -60,10 -50,-12Z', '#8a6a46') + ''.join(thin(-40 + k * 16, -14, -30 + k * 16, 14, '#6b4a2e', 3) for k in range(6))),
         (630, 'coconut shell', lambda: path('M-40,6 A40,40 0 0 1 40,6Z', '#5b3a22'))]
for k, (x, nm, fn) in enumerate(items):
    px = (410, 520, 630, 740, 500, 680)[k]; py = 460 if k < 4 else 545
    b += g(fn(), px, py, 1.3 if k < 4 else 1) + T(px, py + (38 if k < 4 else 40), nm, 's')
b += T(205, 490, 'large bowl of water', 's')
put(U, 'setup.a3.0', b)

# ---------- birth-of-solar-system p1.2: asteroid belt band and the frost line on the strip
U = 'sci.sky.birth-of-solar-system.L5'
b = bg() + rect(40, 230, 720, 130, '#f2ede0', 6)
x0 = 90; sc = 150   # 1 cm for each AU, drawn 150 px per cm for the first few
b += circ(x0, 295, 34, YEL) + T(x0, 400, 'Sun', 's')
for cm in range(0, 5):
    x = x0 + cm * sc
    b += thin(x, 340, x, 360, INK, 3)
    if cm: b += T(x, 392, f'{cm} cm', 's')
b += rect(x0 + 2.2 * sc, 232, 1.0 * sc, 126, '#c9a36a', 0).replace('class="o"', 'class="o" style="fill-opacity:.55;stroke:none"')
rn = random.Random(3)
for _ in range(60): b += dot(x0 + 2.2 * sc + rn.uniform(4, sc - 4), rn.uniform(242, 348), 3, '#6b4a2e')
b += T(330, 205, 'asteroid belt', 's') + thin(400, 212, 450, 245, INK, 3)
b += thin(x0 + 3 * sc, 190, x0 + 3 * sc, 360, BLUE, 6, '14 8') + T(x0 + 3 * sc + 6, 165, 'frost line', 's') 
b = b.replace(T(x0 + 3 * sc + 6, 165, 'frost line', 's'), T(x0 + 3 * sc, 160, 'frost line, 3 cm', 's'))
b += T(400, 500, 'Strip scale: 1 centimetre for each AU', 's')
put(U, 'setup.p1.2', b)

# ---------- history-of-astronomy spot.2: a bright steady planet near the horizon after sunset, twinkling stars
U = 'sci.sky.history-of-astronomy.L4'
b = '<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f2a5c"/><stop offset=".6" stop-color="#6b5a9a"/><stop offset="1" stop-color="#f2a05a"/></linearGradient></defs><rect width="800" height="600" fill="url(#sk)"/>'
b += path('M-10,520 L90,470 L180,500 L290,450 L380,490 L500,470 L600,500 L700,455 L810,490 L810,610 L-10,610Z', '#2b2b45')
def star(x, y, r=12): return f'<g stroke="#fff6e0" stroke-width="3" stroke-linecap="round">' + ''.join(f'<line x1="{x}" y1="{y}" x2="{x + math.cos(a * .785) * r:.0f}" y2="{y + math.sin(a * .785) * r:.0f}"/>' for a in range(8)) + f'</g><circle cx="{x}" cy="{y}" r="3" fill="#fff6e0"/>'
for x, y in ((120, 110), (260, 70), (420, 130), (560, 80), (690, 160), (180, 220), (360, 250), (620, 260), (480, 40), (60, 300)): b += star(x, y, 11)
b += circ(280, 420, 16, '#fff3c0').replace('class="o"', 'class="o" style="stroke:#fff6e0;stroke-width:3"') + circ(280, 420, 28, 'none').replace('class="o"', 'class="o" style="stroke:#fff6e0;stroke-width:2;opacity:.5"')
b += T(280, 372, 'bright planet: steady, not twinkling', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2a5c"') + T(560, 200, 'stars twinkle', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2a5c"')
put(U, 'spot.2', b)

# ---------- solar-system spot.2: a long thin trail of light crossing the evening sky above coconut trees
U = 'sci.sky.solar-system.L5'
b = '<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14204a"/><stop offset="1" stop-color="#6b5a9a"/></linearGradient></defs><rect width="800" height="600" fill="url(#sk)"/>'
b += '<path d="M40,150 Q400,10 770,230" fill="none" stroke="#fff6e0" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
for x, y in ((150, 280), (300, 330), (500, 250), (650, 340), (80, 400)): b += dot(x, y, 3, '#fff6e0')
b += rect(-10, 560, 820, 50, '#1b2a2a', 0)
for x, s, ln in ((90, 1, 0), (260, 1.15, -10), (500, 1.05, 12), (700, 1.2, -8)):
    b += palm(x, 565, s * .78, ln).replace(GREEN, '#1f3a2a').replace('#6b4a2e', '#10201a').replace('class="o"', 'class="o"').replace(INK, '#0d1a1a')
b += T(400, 580, 'a long thin trail of light', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#14204a"')
put(U, 'spot.2', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

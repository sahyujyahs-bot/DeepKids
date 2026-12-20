"""Code-drawn diagrams for chemistry / changes L4 units (batch h513): atoms, models, flat-lays.
python3 app/build/drawings_py/l45_h513.py <out dir>   writes '<unit id>__<slot key>.svg' files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

RED, BLUE, GREY, ORANGE, GREEN, YEL = '#d94a3a', '#3b82d6', '#9aa0b8', '#f28c28', '#5fae4a', '#f4c542'
OUT = {}
def U(unit, key, svg): OUT[f'{unit}__{key}.svg'] = svg
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(pts, w=2.5): return line(pts, w)
def lab(tx, ty, s, px=None, py=None, c='s', anchor='middle'):
    b = text(tx, ty, s, c, anchor)
    if px is not None:
        b = thin([(tx, ty + 8 if py > ty else ty - 24), (px, py)]) + dot(px, py, 4) + b
    return b
def sup(base, s): return f'{base}<tspan dy="-9" font-size="16">{s}</tspan>'
def plus(x, y, s=1, f='#fff'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-6,0H6M0,-6V6" stroke="{f}" stroke-width="3" stroke-linecap="round"/></g>'
def minus(x, y, s=1): return f'<path d="M{x-4*s},{y}H{x+4*s}" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
def bigplus(x, y, col=RED, s=1, neg=False):
    d = 'M-14,0H14' if neg else 'M-14,0H14M0,-14V14'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" stroke="{col}" stroke-width="8" stroke-linecap="round"/></g>'

def electrons(cx, cy, r, n, col, dr=8, off=-90, neg=False):
    b = ''
    for k in range(n):
        a = math.radians(off + k * 360 / n)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += circ(round(x, 1), round(y, 1), dr, col) + (minus(round(x, 1), round(y, 1), dr / 8) if neg else '')
    return b
def pos(cx, cy, r, k, n, off=-90):
    a = math.radians(off + k * 360 / n); return cx + r * math.cos(a), cy + r * math.sin(a)
def atom(cx, cy, counts, gap=46, r0=52, nuc_r=14, cols=None, ringc=GREY, dr=8, ringw=3, neg=False, off=None, nplus=True, nucf=RED):
    b = ''
    for i in range(len(counts)):
        b += f'<circle cx="{cx}" cy="{cy}" r="{r0+i*gap}" fill="none" stroke="{ringc}" stroke-width="{ringw}"/>'
    for i, n in enumerate(counts):
        c = (cols or [BLUE] * len(counts))[i]
        b += electrons(cx, cy, r0 + i * gap, n, c, dr, (-90 + i * 17) if off is None else off, neg)
    b += circ(cx, cy, nuc_r, nucf) + (plus(cx, cy, .8) if nplus else '')
    return b
def ball(cx, cy, r, f, s=''):
    return circ(cx, cy, r, f) + (f'<text x="{cx}" y="{cy+8}" text-anchor="middle" style="font:700 {int(r*.9)}px sans-serif;fill:{"#fff" if f in (RED,"#3a3f5c") else INK}">{s}</text>' if s else '')
def water(cx, cy, s=1, labels=True):
    ox, oy = cx, cy - 18 * s
    hs = [(cx - 72 * s, cy + 40 * s), (cx + 72 * s, cy + 40 * s)]
    b = ''.join(thin([(ox, oy), h], 7) for h in hs)
    b += ball(ox, oy, 48 * s, RED, 'O') + ''.join(ball(h[0], h[1], 28 * s, '#fffdf5', 'H') for h in hs)
    return b
def rays(cx, cy, r1, r2, n, f, off=0):
    b = ''
    for k in range(n):
        a = math.radians(off + k * 360 / n); b += f'<path d="M{cx+r1*math.cos(a-.12):.1f},{cy+r1*math.sin(a-.12):.1f} L{cx+r2*math.cos(a):.1f},{cy+r2*math.sin(a):.1f} L{cx+r1*math.cos(a+.12):.1f},{cy+r1*math.sin(a+.12):.1f}Z" class="o" style="stroke-width:3" fill="{f}"/>'
    return b
def table(y=430): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="#e6c79a"/><line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{INK}" stroke-width="4"/>'
def tumbler(x, y, w=90, h=110, fill='#dfe3ea', liq=None, lh=0):
    b = path(f'M{x-w/2},{y-h} L{x-w/2+10},{y} L{x+w/2-10},{y} L{x+w/2},{y-h}Z', fill)
    if liq: b += f'<path d="M{x-w/2+3},{y-lh} L{x-w/2+10},{y-2} L{x+w/2-10},{y-2} L{x+w/2-3},{y-lh}Z" fill="{liq}" opacity=".85"/>'
    return b + el(x, y - h, w / 2, 8, '#f6f8fb')
def candle(x, y, h=120, flame=True, fc=YEL):
    b = rect(x - 18, y - h, 36, h, '#fffdf5', 4) + line([(x, y - h), (x, y - h - 12)], 3)
    if flame: b += f'<path class="o" d="M{x},{y-h-70} Q{x+26},{y-h-30} {x},{y-h-8} Q{x-26},{y-h-30} {x},{y-h-70}Z" fill="{fc}"/>'
    return b
def diya(x, y, s=1, flame=True):
    b = g(path('M-60,-10 Q-40,40 0,40 Q40,40 60,-10 Q30,-24 0,-18 Q-30,-24 -60,-10Z', '#c4703c') + path('M52,-12 L82,-22 L66,-4Z', '#c4703c') + line([(0, -18), (0, -30)], 4), x, y, s)
    if flame: b += g(f'<path class="o" d="M0,-80 Q24,-52 0,-28 Q-24,-52 0,-80Z" fill="{YEL}"/><path d="M0,-58 Q8,-46 0,-34 Q-8,-46 0,-58Z" fill="{ORANGE}"/>', x, y, s)
    return b
def bowl(x, y, w=200, h=70, f='#dfe3ea'):
    return path(f'M{x-w/2},{y-h*.4} Q{x-w/2+10},{y+h} {x},{y+h} Q{x+w/2-10},{y+h} {x+w/2},{y-h*.4}Z', f) + el(x, y - h * .4, w / 2, 14, '#f6f8fb')

# ---------------- atoms (shared builders) ----------------
def atom_pic(counts, labels, cols=None, neg=False, r0=60, gap=50, cy=300, nuc_r=16):
    return atom(400, cy, counts, gap, r0, nuc_r, cols, neg=neg, dr=10)

U_CR = 'sci.changes.chemical-reactions.L4'
# term.1
nail = rect(130, 330, 190, 18, '#8d93a6', 4) + el(122, 339, 14, 26, '#8d93a6') + poly([(320, 330), (360, 339), (320, 348)], '#8d93a6')
spoon = path('M470,350 L600,350 Q600,395 535,395 Q470,395 470,350Z', '#c9ced8') + rect(590, 342, 150, 14, '#c9ced8', 6) + path('M485,350 Q535,300 585,350Z', '#fffdf5')
U(U_CR, 'term.1', wrap(table(400) + nail + spoon
    + lab(170, 250, 'grey', 190, 328) + lab(290, 190, 'hard', 270, 328)
    + lab(450, 250, 'white', 520, 318) + lab(620, 190, 'fizzes in vinegar', 560, 335)))
# term.14
U(U_CR, 'term.14', wrap(atom(400, 300, [3, 4], 70, 70, 16, [GREY, BLUE], dr=11, off=-60, ringc=GREY) + lab(180, 120, 'centre', 385, 290) + lab(640, 130, 'electrons', 470, 255)))
def shells(counts, cols=None, r0=48, gap=48, **k): return atom(400, 300, counts, gap, r0, 14, cols, dr=9, **k)
U(U_CR, 'term.15', wrap(shells([2, 8, 1]) + lab(130, 150, 'first shell', 372, 252) + lab(670, 130, 'second shell', 445, 228)))
U(U_CR, 'term.16', wrap(atom(400, 300, [2, 6], 80, 80, 16, [GREY, RED], dr=12) + lab(640, 90, 'outer electrons', 472, 245)))
# term.17 sodium ion
sx, sy = 300, 320
b = atom(sx, sy, [2, 8], 52, 56, 14, [GREY, GREY], dr=9, off=-90)
ox, oy = pos(sx, sy, 56 + 52 + 44, 0, 1, -30)
b += circ(round(ox), round(oy), 9, BLUE) + arrow(round(ox) + 14, round(oy) - 8, 650, 120) + bigplus(560, 330, RED, 1.6)
b += lab(300, 520, 'sodium', None) + lab(560, 400, 'ion', 560, 360)
U(U_CR, 'term.17', wrap(b))
# term.18 shared pair
b = atom(300, 320, [2, 4], 60, 70, 14, [GREY, BLUE], dr=9, off=-100) if False else ''
b = f'<circle cx="320" cy="310" r="115" fill="#eaf1ff" stroke="{INK}" stroke-width="4"/><circle cx="480" cy="310" r="115" fill="#ffecea" stroke="{INK}" stroke-width="4" opacity=".9"/>'
b += circ(320, 310, 14, RED) + circ(480, 310, 14, RED) + plus(320, 310, .8) + plus(480, 310, .8)
b += electrons(320, 310, 100, 3, BLUE, 9, 120) + electrons(480, 310, 100, 3, BLUE, 9, 60)
b += circ(400, 290, 10, '#f4c542') + circ(400, 330, 10, '#f4c542') + f'<ellipse cx="400" cy="310" rx="26" ry="44" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="7 5"/>'
b += lab(400, 135, 'shared pair', 400, 262) + lab(400, 520, 'one bond', 400, 375)
U(U_CR, 'term.18', wrap(b))
# term.19
b = atom(400, 300, [4, 6], 70, 90, 46, [BLUE, BLUE], dr=11, neg=True, nucf='none', nplus=False)
for (x, y) in ((385, 285), (418, 290), (400, 318), (372, 318), (430, 322)): b += circ(x, y, 13, RED) + plus(x, y, .6)
b += lab(150, 140, 'proton, plus', 385, 288) + lab(650, 140, 'electron, minus', 480, 232) + lab(400, 560, 'centre', 400, 345)
b = b.replace('class="o" cx="400" cy="300" r="46"', 'class="o" cx="400" cy="300" r="46"')
U(U_CR, 'term.19', wrap(b))

# flat-lay helpers
def bottle(x, y, f, cap, label=''):
    return rect(x - 30, y - 150, 60, 150, f, 14) + rect(x - 14, y - 180, 28, 30, cap, 4) + rect(x - 22, y - 100, 44, 50, '#fffdf5', 4)
def packet(x, y, f):
    return rect(x - 55, y - 120, 110, 120, f, 6) + rect(x - 55, y - 120, 110, 18, '#fffdf5', 4) + el(x, y - 55, 28, 22, '#fffdf5')
def flat(body): return wrap(f'<rect x="20" y="20" width="760" height="560" rx="24" fill="#f0dcb8" stroke="{INK}" stroke-width="4"/>' + body)
def plate(x, y, rx, ry): return el(x, y, rx, ry, '#c9ced8') + el(x, y, rx - 18, ry - 12, '#e4e8ef')
def cloth(x, y): return path(f'M{x-80},{y-50} L{x+80},{y-50} L{x+90},{y+50} L{x-70},{y+50}Z', '#8ec5e8') + ''.join(f'<path d="M{x-70+i*35},{y-44} L{x-62+i*35},{y+46}" stroke="#fff" stroke-width="3" opacity=".7"/>' for i in range(5))
U(U_CR, 'flow.a2', flat(tumbler(150, 250) + tumbler(150, 420) + tumbler(150, 420 - 0) * 0
    + bottle(330, 270, '#f6e9c0', '#d94a3a') + text(330, 310, '', 's') + packet(470, 270, '#6fa8dc')
    + plate(600, 220, 120, 60) + cloth(600, 440)
    + text(150, 150, 'Steel tumblers', 's') + text(330, 330, 'Vinegar', 's') + text(330, 358, '200 ml', 's') + text(470, 330, 'Baking soda', 's') + text(470, 358, '2 level tsp', 's') + text(600, 140, 'Tray or plate', 's') + text(600, 530, 'Cloth', 's')).replace('#dfe3ea', '#c9ced8'))

# ---------------- fire ----------------
U_F = 'sci.changes.fire.L4'
b = el(400, 300, 190, 190, '#4a4f66') + el(400, 300, 120, 120, '#2a2d40') + el(400, 300, 70, 70, '#6a708c')
for k in range(16):
    a = math.radians(k * 22.5); x, y = 400 + 148 * math.cos(a), 300 + 148 * math.sin(a)
    b += f'<path d="M{x:.1f},{y:.1f}" />' + g(f'<path class="o" style="stroke-width:3" d="M0,-22 Q14,0 8,16 L-8,16 Q-14,0 0,-22Z" fill="#4aa0ff"/><path d="M0,-8 Q6,4 3,12 L-3,12 Q-6,4 0,-8Z" fill="#cfe8ff"/>', round(x, 1), round(y, 1), 1, k * 22.5 + 90)
U(U_F, 'term.0', wrap(b + text(400, 560, 'combustion', 't')))
# term.5
b = diya(400, 480, 1.3) + path('M180,250 L620,250 L610,285 L190,285Z', '#c9ced8') + rect(300, 285, 200, 12, '#24263a', 3) + rect(280, 200, 240, 12, '#c9ced8', 4) * 0
b = path('M180,250 L620,250 L630,290 L170,290Z', '#c9ced8') + el(400, 296, 100, 14, '#24263a') + diya(400, 520, 1.3) + lab(650, 400, 'soot', 505, 306) + lab(400, 160, 'steel plate held above', 400, 245) * 0
U(U_F, 'term.5', wrap(b + text(400, 80, 'Soot on the plate', 't')))
# term.6 burner and pan
b = rect(250, 330, 300, 22, '#8d93a6', 6) + rect(330, 352, 140, 50, '#6a708c', 4)
for k in range(9): b += g(f'<path class="o" style="stroke-width:3" d="M0,-34 Q14,-8 8,12 L-8,12 Q-14,-8 0,-34Z" fill="#4aa0ff"/>', 300 + k * 25, 326, 1)
b += path('M200,250 L600,250 L570,300 L230,300Z', '#c9ced8') + rect(200, 236, 400, 16, '#aab0c0', 6) + rect(590, 245, 100, 12, '#6a708c', 6)
b += arrow(150, 450, 250, 392) + arrow(650, 450, 550, 392) + text(150, 490, 'air', 's') + text(650, 490, 'air', 's')
b += text(400, 195, 'clean pan', 's') + text(400, 570, 'plenty of oxygen', 't')
U(U_F, 'term.6', wrap(b))
# term.7 candle spoon soot (dark panel)
b = f'<rect x="130" y="60" width="540" height="400" rx="20" fill="#24263a" stroke="{INK}" stroke-width="4"/>'
b += rect(300, 380, 200, 20, '#8d93a6', 6) + candle(400, 380, 100, False) + f'<path class="o" d="M400,200 Q440,250 400,284 Q360,250 400,200Z" fill="{YEL}"/>'
b += path('M520,235 Q540,215 575,225 Q580,255 545,265Z', '#c9ced8') + rect(560, 215, 120, 12, '#c9ced8', 6) * 0 + el(490, 250, 70, 14, '#c9ced8', -12)
b += rect(500, 225, 210, 12, '#c9ced8', 5) * 0
b = f'<rect x="130" y="60" width="540" height="400" rx="20" fill="#24263a" stroke="{INK}" stroke-width="4"/>' + rect(310, 400, 180, 22, '#8d93a6', 6) + candle(400, 400, 100, False)
b += f'<path class="o" d="M400,210 Q450,270 400,300 Q350,270 400,210Z" fill="{YEL}"/><path d="M400,250 Q420,275 400,295 Q380,275 400,250Z" fill="#fffbe0"/>'
b += g(path('M-52,0 Q-52,-30 0,-30 Q52,-30 52,0 Q52,22 0,22 Q-52,22 -52,0Z', '#c9ced8') + el(0, 4, 36, 14, '#24263a') + rect(40, -8, 180, 14, '#c9ced8', 6), 400, 262, 1, 0) * 0
b += rect(440, 245, 200, 14, '#c9ced8', 6) + el(420, 258, 60, 28, '#c9ced8') + el(420, 270, 36, 12, '#24263a')
b += lab(150, 520, 'yellow flame', 385, 270) * 0
b += lab(220, 520, 'yellow flame', 395, 300) + lab(600, 520, 'soot', 425, 280)
U(U_F, 'term.7', wrap(b))
# term.8 closed room
b = rect(100, 110, 600, 400, '#fbe6c0', 4) + rect(130, 150, 130, 130, '#a9d3ee', 4) + line([(195, 150), (195, 280)], 3) + line([(130, 215), (260, 215)], 3)
b += rect(560, 220, 110, 290, '#a9794a', 4) + dot(580, 380, 6)
b += poly([(615, 255), (655, 255 + 0), (635, 225)], YEL) * 0 + poly([(615, 290), (655, 290), (635, 250)], YEL) + text(635, 285, '!', 's')
# angithi
b += path('M300,500 L520,500 L500,420 L320,420Z', '#6a708c') + el(410, 420, 90, 16, '#2a2d40')
for x in (370, 410, 445): b += el(x, 418, 22, 12, RED) + dot(x, 416, 6, '#ffb347')
for i in range(26):
    a = i * .6; x, y = 410 + 60 * math.cos(a) * (1 + i / 12), 360 - i * 9 + 14 * math.sin(a * 2)
    b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="{INK}"/>'
b += text(400, 80, 'Shut room, glowing coals', 's') + lab(250, 570, 'carbon monoxide', 410, 300) * 0 + text(400, 560, 'carbon monoxide: no colour, no smell', 's')
U(U_F, 'term.8', wrap(b))
# term.9 log and shavings
b = table(420) + rect(80, 330, 260, 100, '#9b6a3c', 40) + el(100, 380, 36, 50, '#d9a864') + el(100, 380, 18, 26, '#b9823f') + ''.join(f'<path d="M{120+i*45},{340+(i%2)*8} L{150+i*45},{340+(i%2)*8}" stroke="#6b4423" stroke-width="3"/>' for i in range(5))
sh = ''
import random
rnd = random.Random(5)
for i in range(60):
    x, y = 430 + rnd.random() * 300, 405 - rnd.random() * 18 - rnd.random() * 20 * (1 - abs((x if False else 0)))
    sh += el(round(x), round(y), 22, 6, '#e9c07a', rnd.randint(-40, 40))
b += sh + lab(210, 270, 'one log', 210, 330) + lab(590, 270, 'same wood, shavings', 590, 380) + text(210, 520, '', 's')
U(U_F, 'term.9', wrap(b))
# term.10 chulha
b = f'<rect x="0" y="470" width="800" height="130" fill="#b9854e"/>' + path('M110,470 L110,280 Q110,130 400,130 Q690,130 690,280 L690,470Z', '#c97a50') + path('M240,470 L240,330 Q240,250 400,250 Q560,250 560,330 L560,470Z', '#3a2a24')
b += ''.join(rect(120 + i * 70, 400 + (i % 2) * 0, 62, 28, '#a0522d', 3) for i in range(8)) * 0
b += ''.join(f'<line x1="{300+i*18}" y1="450" x2="{340+i*20}" y2="{385-i%3*10}" stroke="#a9794a" stroke-width="7" stroke-linecap="round"/>' for i in range(8))
b += ''.join(f'<path class="o" style="stroke-width:3" d="M{330+i*28},455 Q{340+i*28},395 {360+i*28},370 Q{365+i*28},410 {370+i*28},455Z" fill="#7fa84f"/>' for i in range(4))
b += rect(300, 330, 230, 52, '#9b6a3c', 24) + el(300, 356, 12, 26, '#d9a864')
b += lab(120, 90, 'kindling', 345, 420) + lab(620, 90, 'log', 450, 335) + text(400, 570, 'Clay chulha, ready to light', 's')
U(U_F, 'term.10', wrap(b))

# ---------------- kitchen ----------------
U_K = 'sci.changes.kitchen-science.L4'
b = el(400, 440, 250, 50, '#e4e8ef') + el(400, 425, 200, 38, '#f6f8fb')
b += el(400, 350, 130, 80, '#fffdf0', 0) + path('M270,350 Q400,350 530,350 Q500,420 400,420 Q300,420 270,350Z', '#f1e4b0')
for (x, y, rx, ry) in ((310, 395, 36, 14), (370, 408, 30, 10), (450, 400, 38, 12), (500, 375, 22, 9)): b += el(x, y, rx, ry, '#c58a4a')
b += path('M270,350 Q400,300 530,350 Z', '#fffdf0') * 0
b += el(400, 345, 130, 22, '#fffdf0')
for (x, y) in ((300, 120), (370, 170), (450, 130), (510, 190), (345, 230), (420, 250), (480, 285)): b += circ(x, y, 9, '#9fd3f0') + arrow(x, y + 14, x, y + 44) * 0
b += arrow(300, 140, 310, 300) + arrow(450, 150, 450, 300)
b += lab(600, 140, 'oxygen', 520, 190) + lab(640, 300, 'brown', 450, 398)
U(U_K, 'term.2', wrap(b))
# term.4 ladle, pot
b = path('M120,330 L120,470 Q120,520 170,520 L360,520 Q410,520 410,470 L410,330Z', '#aab0c0') + el(265, 330, 145, 20, '#6a8fb8') + ''.join(circ(190 + i * 45, 345 + (i % 2) * 10, 8, '#e8f4ff') for i in range(5))
for i in range(3): b += f'<path d="M{200+i*60},300 Q{190+i*60},270 {205+i*60},245 Q{220+i*60},220 {205+i*60},195" fill="none" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>'
b += path('M470,420 Q470,520 570,520 Q670,520 670,420Z', '#dfe3ea') + el(570, 420, 100, 16, '#9fd3f0')
for (x, y) in ((530, 440), (575, 455), (620, 438)): b += rect(x - 14, y - 14, 28, 28, '#e8f4ff', 5)
b += line([(260, 140), (280, 260)], 8) + el(284, 285, 44, 22, '#c9ced8') + ''.join(el(268 + i * 16, 278, 10, 14, '#f28c28', 20) for i in range(3))
b += text(265, 570, 'boiling', 's') + text(570, 570, 'ice water', 's') + lab(620, 330, 'brief dip', 400, 300)
U(U_K, 'term.4', wrap(b))
# term.10 batter
b = bowl(260, 340, 340, 130, '#f6e9c0') + el(260, 322, 150, 20, '#f2d16a')
for (x, y, r) in ((200, 322, 10), (240, 320, 14), (300, 322, 9), (330, 320, 12), (270, 300, 8), (225, 283, 7), (305, 270, 9)): b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6c8" stroke="{INK}" stroke-width="3"/>'
b += arrow(240, 270, 240, 220) + arrow(305, 250, 305, 200)
b += plate(600, 440, 150, 60) + ''.join(rect(520 + i * 62, 380 - j * 0, 56, 56, '#f2d16a', 6) for i, j in zip(range(3), range(3))) + ''.join(circ(535 + i * 62 + (k % 2) * 20, 395 + (k // 2) * 18, 5, '#e0b83a') for i in range(3) for k in range(3))
b += lab(130, 120, 'carbon dioxide', 240, 270) * 0 + text(270, 160, 'carbon dioxide', 's') + text(600, 530, 'dhokla', 's')
U(U_K, 'term.10', wrap(b))
# term.13 tears
b = f'<path class="o" d="M150,330 Q400,180 650,330 Q400,470 150,330Z" fill="#fffdf5"/>' + circ(400, 330, 70, '#8b5a2b') + circ(400, 330, 32, INK) + dot(380, 310, 9, '#fff')
b += path('M500,150 Q560,100 620,150 Q600,200 540,205 Q490,190 500,150Z', '#e8a0a8') + text(560, 160, '', 's')
b += f'<path d="M545,208 Q560,260 590,350" fill="none" stroke="#7ec8e8" stroke-width="9" stroke-linecap="round" opacity=".8"/>'
for (x, y) in ((560, 255), (590, 330), (620, 398), (640, 470)): b += f'<path class="o" style="stroke-width:3" d="M{x},{y-18} Q{x+14},{y} {x},{y+12} Q{x-14},{y} {x},{y-18}Z" fill="#7ec8e8"/>'
b += circ(190, 480, 70, '#f4e1ef') + f'<path d="M190,410 Q150,480 190,550 M190,410 Q230,480 190,550 M190,410 L190,550" fill="none" stroke="#b78bb0" stroke-width="3"/>'
b += lab(420, 90, 'tear gland', 535, 150, anchor='middle') + lab(650, 560, 'tears', 600, 440) + text(190, 580, 'onion', 's')
U(U_K, 'term.13', wrap(b))
# flow.p1 flat-lay
b = plate(200, 200, 140, 90) + el(160, 200, 52, 52, '#fffdf0') + el(160, 200, 20, 10, '#7a4a22') + rect(230, 175, 60, 50, '#e8c46a', 8)
b += plate(560, 200, 140, 90) + ''.join(el(520 + i * 40, 200, 18, 40, '#7a3a8a', 15) for i in range(2)) + ''.join(circ(600 + i * 8, 190 + i * 14, 20, '#f2d16a') for i in range(2))
b += f'<circle cx="170" cy="440" r="62" fill="#fffdf5" stroke="{INK}" stroke-width="4"/><path d="M170,440 V395 M170,440 L200,455" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
b += text(200, 320, 'apple, potato', 's') + text(560, 320, 'brinjal, banana', 's') + text(170, 540, 'clock', 's') + text(480, 540, 'plate and cut pieces', 's') * 0
b += plate(490, 440, 110, 60) + el(470, 440, 36, 36, '#c7e5a0') + rect(500, 420, 60, 40, '#f2a33a', 8) + text(490, 545, 'bell pepper, carrot', 's')
U(U_K, 'flow.p1', flat(b))

# ---------------- reversible ----------------
U_R = 'sci.changes.reversible-and-irreversible.L4'
b = line([(60, 150), (740, 150)], 5) + rect(60, 140, 8, 440, '#8d93a6', 2) * 0 + line([(60, 150), (60, 400)], 8) + line([(740, 150), (740, 400)], 8)
b += path('M150,152 L310,152 L310,420 Q230,440 150,420Z', '#7ec8e8') + path('M470,152 L630,152 L630,330 Q550,345 470,330Z', '#f2a0a0')
for x in (190, 230, 270): b += f'<path d="M{x},175 Q{x-12},215 {x},250" fill="none" stroke="#3b82d6" stroke-width="3" opacity=".6"/>'
for x in (190, 240, 290): b += f'<circle cx="{x}" cy="440" r="0"/>' + f'<path class="o" style="stroke-width:3" d="M{x},{455} q10,14 0,22 q-10,-8 0,-22Z" fill="#7ec8e8"/>'
for x in (510, 550, 590): b += f'<path d="M{x},300 Q{x-12},240 {x},200" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="6 8"/>'
b += circ(690, 60, 36, YEL) + ''.join(f'<line x1="{690+48*math.cos(k*.785):.0f}" y1="{60+48*math.sin(k*.785):.0f}" x2="{690+62*math.cos(k*.785):.0f}" y2="{60+62*math.sin(k*.785):.0f}" stroke="{ORANGE}" stroke-width="5" stroke-linecap="round"/>' for k in range(8))
b += text(230, 500, 'wet', 't') + text(550, 400, 'dry', 't')
U(U_R, 'term.6', wrap(b))
# term.11 protein
chain = 'M150,130 Q250,60 330,130 T500,130 T650,130'
b = f'<path d="{chain}" fill="none" stroke="#7ec8e8" stroke-width="14" stroke-linecap="round"/>' + f'<path d="{chain}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="1 24" stroke-linecap="round"/>'
b += text(400, 60, 'long chain', 's')
b += g(f'<path d="M-60,0 C-60,-50 -10,-60 0,-30 C20,-60 60,-40 50,0 C60,40 10,60 0,30 C-20,60 -60,40 -60,0Z" fill="#7ec8e8" class="o"/><path d="M-40,-10 Q0,-30 30,-6 M-30,18 Q0,40 36,16 M-20,0 Q0,10 20,-2" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>', 400, 300, 1.2) * 0
b += g(f'<path d="M-60,0 C-60,-50 -10,-60 0,-30 C20,-60 60,-40 50,0 C60,40 10,60 0,30 C-20,60 -60,40 -60,0Z" fill="#7ec8e8" class="o"/><path d="M-40,-10 Q0,-30 30,-6 M-30,18 Q0,40 36,16 M-20,0 Q0,10 20,-2" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>', 150, 330, 1) + text(150, 440, 'folded', 's')
b += arrow(240, 200, 180, 280) * 0
b += el(340, 340, 55, 70, '#fffdf5') + circ(340, 360, 30, YEL) + text(340, 450, 'egg', 's')
b += rect(480, 300, 80, 80, '#fffdf0', 8) + text(520, 450, 'paneer', 's')
b += path('M610,390 Q690,270 740,390Z', '#e8a53a') + text(675, 450, 'dal', 's')
b += text(400, 545, 'All of these are rich in protein', 's')
U(U_R, 'term.11', wrap(b))

# ---------------- acids ----------------
U_A = 'sci.chemistry.acids-and-bases.L4'
def stomach_cut(cx, cy, s=1, labels=True):
    outer = 'M-170,-50 Q-170,-150 0,-150 Q150,-150 170,-60 Q190,40 100,110 Q10,170 -90,120 Q-170,70 -170,-50Z'
    mid = 'M-135,-45 Q-135,-120 0,-118 Q125,-118 138,-55 Q150,30 82,85 Q10,130 -70,90 Q-135,50 -135,-45Z'
    inner = 'M-105,-42 Q-105,-92 0,-90 Q100,-90 108,-48 Q118,15 62,60 Q10,98 -48,66 Q-105,34 -105,-42Z'
    return g(path(outer, '#f0a0a8') + path(mid, '#bfe3f2') + path(inner, '#f4e04a'), cx, cy, s)
b = stomach_cut(400, 300, 1.35) + lab(150, 130, 'wall', 262, 215) + lab(130, 520, 'mucus', 275, 330) + lab(650, 130, 'acid', 420, 290)
b += text(400, 575, 'Cut open: inside the stomach', 's')
U(U_A, 'term.6', wrap(b))
# term.8 slice wall
b = rect(120, 90, 560, 110, '#f0a0a8', 10) + rect(120, 200, 560, 70, '#bfe3f2', 0) + rect(120, 270, 560, 230, '#f4e04a', 10)
for i in range(7): b += f'<path d="M{150+i*80},210 Q{175+i*80},190 {200+i*80},210" fill="none" stroke="#6aa8c8" stroke-width="3"/>'
for (x, y) in ((220, 400), (330, 340), (450, 430), (560, 360), (620, 440)): b += circ(x, y, 10, '#fffbe0') + text(x, y + 6, '', 's')
b += circ(400, 235, 10, '#3b82d6') + text(400, 242, '', 's')
b += lab(60, 170, '', None) + lab(700, 150, 'wall', 640, 150, anchor='start') * 0 + text(400, 150, 'wall', 't') + text(400, 245, 'mucus', 's') * 0 + lab(190, 570, 'mucus', 230, 238) * 0 + text(400, 410, 'acid', 't')
b += lab(640, 560, 'base marker', 410, 238) * 0 + text(400, 250 + 0, '', 's')
b += f'<text class="s" x="560" y="246">mucus</text>' + f'<text class="s" x="440" y="246" style="fill:#2e5da0">base</text>'
U(U_A, 'term.8', wrap(b))
# term.7 protein cut
chain = 'M60,260 Q110,170 170,260 T290,260 T410,260'
b = f'<path d="{chain}" fill="none" stroke="#d94a8a" stroke-width="16" stroke-linecap="round"/>' + f'<path d="{chain}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="1 26" stroke-linecap="round"/>'
b += g(f'<circle cx="-16" cy="-22" r="14" fill="none" class="o"/><circle cx="16" cy="-22" r="14" fill="none" class="o"/><path class="o" d="M-6,-10 L40,50 M6,-10 L-40,50" style="stroke-width:6"/>', 480, 245, 1.2)
b += ''.join(f'<path d="M0,0 q22,-18 42,0" fill="none" stroke="#d94a8a" stroke-width="16" stroke-linecap="round" transform="translate({560+i*60} {300+(i%2)*60}) rotate({i*25})"/>' for i in range(3))
b += text(470, 190, 'pepsin', 't') + text(400, 100, 'one long protein chain', 's') + text(650, 470, 'small pieces', 's')
b += bowl(130, 480, 190, 60, '#f2d9a0') + ''.join(circ(100 + i * 30, 460 + (i % 2) * 6, 10, '#d9a864') for i in range(3)) + text(130, 565, 'dal', 's')
U(U_A, 'term.7', wrap(b))
# term.13 bacterium
b = rect(100, 100, 600, 110, '#f0a0a8', 10) + rect(100, 210, 600, 250, '#bfe3f2', 0) + rect(100, 460, 600, 80, '#f4e04a', 0)
sp = 'M230,330 Q270,270 310,330 T390,330 T470,330 T550,330'
b += f'<path d="{sp}" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="{sp}" fill="none" stroke="#7fb06a" stroke-width="20" stroke-linecap="round"/>'
b += ''.join(line([(210, 330 + d), (180, 330 + d * 2)], 3) for d in (-8, 0, 8))
b += text(400, 170, 'wall', 't') + text(400, 510, 'acid side', 's') + lab(650, 250, 'mucus', 640, 300) * 0
b += lab(150, 580, 'mucus', None) * 0 + text(180, 430, 'mucus', 's') + lab(650, 580, 'Helicobacter pylori', 500, 345) * 0
b += lab(620, 410, 'Helicobacter pylori', 460, 335)
U(U_A, 'term.13', wrap(b))
# term.14 ulcer
b = path('M60,120 L330,120 Q360,120 360,150 Q380,250 440,250 Q500,250 520,150 Q520,120 550,120 L740,120 L740,340 L60,340Z', '#f0a0a8')
b += path('M60,100 L330,100 Q345,100 345,150 Q345,150 345,120 L330,120 L60,120Z', '#bfe3f2') + rect(60, 90, 300, 30, '#bfe3f2', 0) + rect(520, 90, 220, 30, '#bfe3f2', 0)
b += path('M360,120 Q380,260 440,260 Q500,260 520,120Z', '#c0394b') + f'<rect x="60" y="340" width="680" height="170" fill="#f4e04a" stroke="{INK}" stroke-width="4"/>'
b += rect(60, 340, 680, 10, '#f4e04a', 0) * 0
b += text(200, 85, 'mucus', 's') + text(640, 85, 'mucus', 's') + lab(440, 580, 'ulcer', 440, 275) + lab(640, 580, 'mucus gone', 440, 135) * 0 + text(440, 70, 'mucus gone here', 's') + text(300, 440, 'acid', 't')
U(U_A, 'term.14', wrap(b))
# atoms
U(U_A, 'term.15', wrap(atom(400, 300, [2, 4], 80, 90, 16, [BLUE, BLUE], dr=11) + lab(150, 120, 'nucleus', 385, 288) + lab(660, 140, 'electrons', 489, 300) + lab(660, 500, 'shells', 475, 410) * 0 + text(400, 570, 'shells: the rings', 's')))
U(U_A, 'term.16', wrap(atom(400, 300, [2, 4], 80, 90, 16, [BLUE, BLUE], dr=12, neg=True) + lab(150, 120, 'nucleus', 385, 288) + lab(640, 130, 'electron, minus', 481, 292)))
def numbered(counts, nums_x=640):
    b = shells(counts, [BLUE] * len(counts), 56, 52)
    for i, n in enumerate(counts): b += text(400 + 56 + i * 52 + 0, 290 - 0, '', 's')
    return b
b = shells([2, 8, 1], None, 56, 52)
for i, n in enumerate([2, 8, 1]): b += f'<text class="t" x="{400+(56+i*52)*math.cos(math.radians(-45))+0:.0f}" y="{300+(56+i*52)*math.sin(math.radians(-45))-8:.0f}" text-anchor="middle" style="fill:#d94a3a">{n}</text>'
U(U_A, 'term.17', wrap(b.replace(f'r="56" fill="none"', 'r="56" fill="none"') + text(400, 560, 'sodium', 't')))
# term.18 chlorine -> chloride
b = atom(215, 290, [2, 8, 7], 40, 40, 11, None, dr=7, ringw=2.5) + atom(585, 290, [2, 8, 8], 40, 40, 11, None, dr=7, ringw=2.5, neg=False)
b += circ(round(585 + 40 * 3 * math.cos(math.radians(-90 + 0))), 290 - 0, 0, BLUE) * 0
b += arrow(330, 140, 450, 140) * 0 + bigplus(0, 0) * 0 + f'<text class="t" x="700" y="130" style="fill:#d94a3a">&#8722;</text>'
b += arrow(420, 290, 360, 290) * 0
b += curve('M300,100 Q400,50 500,100') + text(400, 60, 'one dot added', 's')
b += text(215, 470, 'chlorine', 't') + text(215, 505, '17 dots', 's') + text(585, 470, 'chloride', 't') + text(585, 505, '18 dots', 's')
U(U_A, 'term.18', wrap(b))
# term.19 water shared pairs
ox, oy = 400, 270
b = circ(ox, oy, 96, '#ffd9d2') + circ(250, 400, 58, '#fffdf5') + circ(550, 400, 58, '#fffdf5') + circ(ox, oy, 28, RED) + text(ox, oy + 8, 'O', 's')
b = circ(250, 400, 58, '#fffdf5') + circ(550, 400, 58, '#fffdf5') + circ(ox, oy, 100, '#ffd9d2') + ball(ox, oy, 38, RED, 'O') + ball(250, 400, 40, '#fffdf5', 'H') + ball(550, 400, 40, '#fffdf5', 'H')
for (x, y, tx, ty) in ((318, 338, 305, 360), (340, 368, 0, 0)): pass
for p in ((322, 345), (340, 362)): b += circ(p[0], p[1], 9, BLUE)
for p in ((478, 345), (460, 362)): b += circ(p[0], p[1], 9, BLUE)
b += lab(400, 100, 'oxygen', 400, 195) * 0 + text(ox, 120, 'oxygen', 's') + text(120, 400 + 0, 'hydrogen', 's') * 0 + text(250, 500, 'hydrogen', 's') + text(550, 500, 'hydrogen', 's') + lab(400, 560, 'shared', 330, 352) + thin([(430, 545), (470, 352)])
U(U_A, 'term.19', wrap(b))
# expl.2 indicator
def dyeshape(cx, cy, h):
    return path(f'M{cx-60},{cy-20} Q{cx},{cy-60} {cx+60},{cy-20} Q{cx+60},{cy+40} {cx},{cy+40} Q{cx-60},{cy+40} {cx-60},{cy-20}Z', '#9a7fd0') + (circ(cx + 40, cy - 52, 15, '#fffdf5') + text(cx + 40, cy - 47, '+', 's') if h else '')
b = dyeshape(190, 190, True) + text(190, 280, 'HIn', 't') + dyeshape(610, 190, False) + text(610, 280, 'In-', 't')
b += arrow(290, 175, 510, 175) + arrow(510, 215, 290, 215) + text(400, 160, 'loses H+', 's') + text(400, 255, 'gains H+', 's')
b += tumbler(190, 530, 130, 160, '#dfe3ea', '#e87a3a', 120) + tumbler(610, 530, 130, 160, '#dfe3ea', '#5a6ad0', 120) + text(190, 575, '', 's')
U(U_A, 'expl.2', wrap(b))
# ======================= FIXES to the first set =======================
def ringpt(cx, cy, r, deg): return round(cx + r * math.cos(math.radians(deg))), round(cy + r * math.sin(math.radians(deg)))
# term.15 / 16 pointers on the rings
U(U_CR, 'term.15', wrap(shells([2, 8, 1]) + lab(130, 130, 'first shell', *ringpt(400, 300, 48, 200)) + lab(670, 130, 'second shell', *ringpt(400, 300, 96, -45))))
# flow.a2 re-laid out
U(U_CR, 'flow.a2', flat(tumbler(130, 300, 100, 120, '#dfe3ea') + tumbler(250, 300, 100, 120, '#dfe3ea') + text(190, 340, 'Steel tumblers', 's') * 0
    + bottle(390, 330, '#f6e9c0', '#d94a3a') + packet(540, 330, '#6fa8dc') + plate(300, 480, 120, 50) + cloth(620, 500) * 0
    + text(190, 120, 'same-size tumblers', 's') * 0
    + text(190, 385, 'Tumblers', 's') + text(390, 385, 'Vinegar', 's') + text(390, 413, '200 ml', 's') + text(540, 385, 'Baking soda', 's') + text(540, 413, '2 level tsp', 's')
    + text(300, 545, 'Tray', 's') + cloth(600, 490) + text(600, 560, 'Cloth', 's')).replace('#dfe3ea', '#c9ced8'))
# term.5 plate close over diya
b = path('M200,200 L600,200 L612,240 L188,240Z', '#c9ced8') + el(400, 246, 100, 14, '#24263a') + diya(400, 470, 1.4) + lab(660, 330, 'soot', 505, 252) + text(400, 100, 'Soot on the plate', 't') + text(400, 560, 'diya', 's')
U(U_F, 'term.5', wrap(b))
# term.7 candle, spoon in flame
b = f'<rect x="130" y="40" width="540" height="430" rx="20" fill="#24263a" stroke="{INK}" stroke-width="4"/>' + rect(310, 430, 180, 22, '#8d93a6', 6) + candle(400, 430, 120, False)
b += f'<path class="o" d="M400,120 Q490,230 400,305 Q310,230 400,120Z" fill="{YEL}"/><path d="M400,210 Q440,255 400,300 Q360,255 400,210Z" fill="#fff6c0"/>'
b += rect(430, 215, 220, 14, '#c9ced8', 6) + el(420, 225, 58, 36, '#c9ced8') + el(420, 244, 40, 14, '#24263a')
b += lab(210, 520, 'yellow flame', 375, 200) + lab(590, 520, 'soot', 430, 247)
U(U_F, 'term.7', wrap(b))
# term.9 heap of shavings
rnd = random.Random(7); sh = ''
for i in range(90):
    x = 440 + rnd.random() * 280; hh = 90 * max(0, 1 - ((x - 580) / 145) ** 2); y = 418 - rnd.random() * hh
    sh += el(round(x), round(y), 24, 6, '#e9c07a', rnd.randint(-50, 50))
b = table(420) + rect(70, 330, 270, 100, '#9b6a3c', 40) + el(90, 380, 36, 50, '#d9a864') + el(90, 380, 18, 26, '#b9823f') + sh + lab(200, 250, 'one log', 200, 328) + lab(580, 250, 'same wood, shavings', 580, 330)
U(U_F, 'term.9', wrap(b))
# kitchen term.2 apple half
b = el(400, 470, 230, 40, '#e4e8ef') + path('M200,330 Q200,200 400,230 Q600,200 600,330 Q600,450 500,465 Q430,445 400,470 Q370,445 300,465 Q200,450 200,330Z', '#d94a3a')
b += path('M222,335 Q222,225 400,252 Q578,225 578,335 Q578,430 495,445 Q430,425 400,448 Q370,425 305,445 Q222,430 222,335Z', '#fffbe6')
b += path('M350,300 Q400,270 450,300 Q450,375 400,395 Q350,375 350,300Z', '#efe0a8') + dot(385, 330, 6, '#6b4423') + dot(415, 330, 6, '#6b4423') + line([(400, 232), (410, 180), (440, 160)], 6)
for (x, y, rx, ry) in ((270, 360, 40, 26), (520, 380, 46, 30), (300, 295, 30, 22), (500, 300, 26, 18)): b += el(x, y, rx, ry, '#c58a4a', 10)
for (x, y) in ((150, 140), (260, 90), (540, 110), (650, 160), (180, 240), (640, 250)): b += circ(x, y, 10, '#9fd3f0')
for (x, y, ex, ey) in ((150, 140, 230, 300), (260, 90, 300, 280), (540, 110, 520, 290), (650, 160, 580, 330)): b += f'<line x1="{x}" y1="{y+14}" x2="{ex}" y2="{ey}" stroke="{INK}" stroke-width="3" stroke-dasharray="3 9" marker-end="url(#a)"/>'
b += lab(110, 560, 'oxygen', 160, 160) * 0 + text(150, 100, 'oxygen', 's') * 0 + lab(130, 60, 'oxygen', 150, 128, anchor='middle') + lab(690, 440, 'brown', 545, 385)
U(U_K, 'term.2', wrap(b))
# towels: vapour rises from the wet one
b = line([(60, 230), (740, 230)], 5) + line([(60, 230), (60, 520)], 8) + line([(740, 230), (740, 520)], 8)
b += path('M150,232 L310,232 L310,470 Q230,490 150,470Z', '#7ec8e8') + path('M470,232 L630,232 L630,410 Q550,425 470,410Z', '#f2a0a0')
for x in (190, 230, 270): b += f'<path d="M{x},215 Q{x-14},170 {x},130 Q{x+14},90 {x},55" fill="none" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/>'
for x in (190, 240, 290): b += f'<path class="o" style="stroke-width:3" d="M{x},500 q10,14 0,22 q-10,-8 0,-22Z" fill="#7ec8e8"/>'
b += circ(690, 80, 36, YEL) + ''.join(f'<line x1="{690+48*math.cos(k*.785):.0f}" y1="{80+48*math.sin(k*.785):.0f}" x2="{690+62*math.cos(k*.785):.0f}" y2="{80+62*math.sin(k*.785):.0f}" stroke="{ORANGE}" stroke-width="5" stroke-linecap="round"/>' for k in range(8))
b += text(230, 570, 'wet', 't') + text(550, 470, 'dry', 't')
U(U_R, 'term.6', wrap(b))
# flow.p1 kitchen, simpler wording
b = plate(210, 200, 150, 95) + el(160, 195, 52, 52, '#fffdf0') + el(160, 195, 52, 52, '#d94a3a') * 0 + el(160, 195, 44, 44, '#fffbe6') + path('M240,160 q40,-10 50,30 q-10,40 -50,30 q-20,-30 0,-60Z', '#e8c46a')
b += plate(590, 200, 150, 95) + ''.join(el(540 + i * 38, 205, 16, 44, '#7a3a8a', 12) for i in range(2)) + ''.join(el(640 + i * 6, 175 + i * 28, 22, 14, '#f2d16a', 20) for i in range(2))
b += f'<circle cx="170" cy="440" r="64" fill="#fffdf5" stroke="{INK}" stroke-width="4"/><path d="M170,440 V395 M170,440 L202,456" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
b += plate(500, 440, 150, 80) + el(450, 440, 36, 36, '#c7e5a0') + rect(500, 415, 70, 44, '#f2a33a', 8) + el(585, 438, 22, 22, '#e87a8a')
b += text(210, 330, 'cut pieces', 's') + text(590, 330, 'cut pieces', 's') + text(170, 540, 'clock', 's') + text(500, 545, 'a plate for each day', 's')
U(U_K, 'flow.p1', flat(b))
# expl.2 dye
def dyeshape(cx, cy, h):
    return path(f'M{cx-70},{cy-20} Q{cx},{cy-64} {cx+70},{cy-20} Q{cx+70},{cy+44} {cx},{cy+44} Q{cx-70},{cy+44} {cx-70},{cy-20}Z', '#9a7fd0') + (circ(cx + 62, cy - 58, 24, '#fffdf5') + text(cx + 62, cy - 51, 'H+', 's') if h else '')
b = dyeshape(190, 190, True) + text(190, 290, 'HIn', 't') + dyeshape(610, 190, False) + text(610, 290, 'In-', 't')
b += arrow(300, 170, 500, 170) + arrow(500, 215, 300, 215) + text(400, 150, 'loses H+', 's') + text(400, 255, 'gains H+', 's')
b += tumbler(190, 540, 130, 160, '#dfe3ea', '#e87a3a', 120) + tumbler(610, 540, 130, 160, '#dfe3ea', '#5a6ad0', 120)
U(U_A, 'expl.2', wrap(b))
# term.13 bacterium label moved
b = rect(100, 100, 600, 110, '#f0a0a8', 10) + rect(100, 210, 600, 250, '#bfe3f2', 0) + rect(100, 460, 600, 80, '#f4e04a', 0)
sp = 'M230,330 Q270,270 310,330 T390,330 T470,330 T550,330'
b += f'<path d="{sp}" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="{sp}" fill="none" stroke="#7fb06a" stroke-width="20" stroke-linecap="round"/>'
b += ''.join(line([(210, 330 + d), (180, 330 + d * 2)], 3) for d in (-8, 0, 8))
b += text(400, 170, 'wall', 't') + text(400, 510, 'acid side', 's') + text(190, 250, 'mucus', 's') + lab(530, 420, 'Helicobacter pylori', 440, 335)
U(U_A, 'term.13', wrap(b))
U(U_A, 'term.15', wrap(atom(400, 300, [2, 4], 80, 90, 16, [BLUE, BLUE], dr=11) + lab(150, 120, 'nucleus', 385, 288) + lab(660, 140, 'electrons', *ringpt(400, 300, 170, -30)) + lab(670, 500, 'shells', *ringpt(400, 300, 90, 45))))
U(U_A, 'term.16', wrap(atom(400, 300, [2, 4], 80, 90, 16, [BLUE, BLUE], dr=12, neg=True) + lab(150, 120, 'nucleus', 385, 288) + lab(640, 130, 'electron, minus', *ringpt(400, 300, 170, -90 + 90))))
# term.18 chlorine / chloride
b = atom(200, 300, [2, 8, 7], 46, 50, 12, None, dr=8, ringw=2.5) + atom(600, 300, [2, 8, 8], 46, 50, 12, None, dr=8, ringw=2.5)
ex, ey = ringpt(600, 300, 142, 200)
b += circ(ex, ey, 9, RED) + arrow(430, 130, ex - 5, ey - 14) + text(430, 105, 'one dot added', 's') + bigplus(0, 0) * 0 + bigplus(740, 130, RED, 1.3, neg=True)
b += text(200, 500, 'chlorine', 't') + text(200, 535, '17 dots', 's') + text(600, 500, 'chloride', 't') + text(600, 535, '18 dots', 's')
U(U_A, 'term.18', wrap(b))
# term.19 water, shared pairs
ox, oy = 400, 230
b = circ(300, 360, 72, '#fffdf5') + circ(500, 360, 72, '#fffdf5') + circ(ox, oy, 100, '#ffd9d2') + ball(ox, oy, 40, RED, 'O') + text(300, 372, 'H', 't') * 0
b += f'<text x="300" y="372" text-anchor="middle" style="font:700 40px sans-serif;fill:{INK}">H</text><text x="500" y="372" text-anchor="middle" style="font:700 40px sans-serif;fill:{INK}">H</text>'
for sg in (-1, 1):
    cxp, cyp = ox + sg * 61, 297
    for q in (-9, 9): b += circ(round(cxp + q * .74 * sg * -1), round(cyp + q * .67), 8, BLUE)
b += text(ox, 95, 'oxygen', 's') + text(160, 380, 'hydrogen', 's') * 0 + text(300, 470, 'hydrogen', 's') + text(500, 470, 'hydrogen', 's') + lab(400, 560, 'shared', 340, 305) + thin([(430, 545), (462, 306)])
U(U_A, 'term.19', wrap(b))
# ======================= new pictures =======================
def A(counts, cols=None, r0=70, gap=55, cx=400, cy=300, dr=11, nuc=16, **k): return atom(cx, cy, counts, gap, r0, nuc, cols, dr=dr, **k)
def rp(r0, gap, i, deg, cx=400, cy=300): return ringpt(cx, cy, r0 + i * gap, deg)
O2 = [2, 6]
# ---- bonds ----
U_B = 'sci.chemistry.bonds.L4'
U(U_B, 'term.16', wrap(A(O2, r0=80, gap=75, dr=12) + lab(150, 90, 'oxygen', 385, 290) * 0 + text(400, 60, 'oxygen', 't') + lab(150, 540, '2 in first shell', *rp(80, 75, 0, 150)) + lab(650, 540, '6 in second', *rp(80, 75, 1, 60))))
b = A([2, 4], [GREY, ORANGE], r0=80, gap=80, dr=13, off=None)
tx = [rp(80, 80, 1, a) for a in (-20, 20)]
b += rect(640, 290, 90, 20, INK, 6) * 0 + line([(660, 300), (740, 300)], 10) + circ(660, 300, 14, '#8d93a6') * 0
b += ''.join(arrow(p[0] + 14, p[1], 640, 300 + (p[1] - 300) * .3) for p in tx)
b += lab(170, 110, 'valence electrons', *rp(80, 80, 1, -90 + 20 * 0)) * 0 + lab(200, 100, 'valence electrons', *rp(80, 80, 1, -50)) + lab(200, 540, 'inner, grey', *rp(80, 80, 0, 160)) + text(700, 340, 'bond', 's')
U(U_B, 'term.17', wrap(b))
# expl.6
def wire(x1, x2): return line([(x1, 140), (x1, 330)], 6) + line([(x2, 140), (x2, 330)], 6)
b = rect(60, 100, 330, 430, '#fff6e0', 16) * 0
b = plate(200, 440, 150, 55) + path('M110,440 Q150,330 200,320 Q250,330 290,440Z', '#f4f4f0') + wire(160, 240) + text(200, 540, 'dry', 't') + text(200, 90, 'salt, no flow', 's')
b += path('M440,330 L440,500 Q440,540 480,540 L700,540 Q740,540 740,500 L740,330Z', '#cfe8f5') + path('M530,440 Q570,350 600,340 Q640,350 660,440Z', '#f4f4f0') * 0 + wire(520, 660)
b += ''.join(circ(480 + i * 42, 420 + (i % 2) * 40, 11, RED) + plus(480 + i * 42, 420 + (i % 2) * 40, .6) for i in range(5) if False)
for i, (x, y) in enumerate(((540, 400), (600, 450), (650, 410), (580, 380))):
    b += circ(x, y, 12, RED) + plus(x, y, .6) if i % 2 == 0 else circ(x, y, 12, BLUE) + minus(x, y, 1.1)
b += arrow(540, 480, 545, 390) * 0 + arrow(620, 370, 700, 370) * 0 + arrow(535, 470, 520, 350) + arrow(645, 350, 660, 470) * 0
b += arrow(600, 500, 530, 500) + arrow(600, 500, 670, 500)
b += text(590, 100, 'wet: salt in water', 's') + text(590, 580, 'dots drift both ways', 's') * 0 + text(590, 585, 'plus and minus drift apart', 's')
U(U_B, 'expl.6', wrap(b))
# ---- carbon chemistry ----
U_C = 'sci.chemistry.carbon-chemistry.L4'
U(U_C, 'term.15', wrap(A([2, 4], r0=80, gap=80, dr=12) + text(400, 60, 'carbon', 't') + lab(160, 540, '2 inner', *rp(80, 80, 0, 150)) + lab(650, 540, '4 outer', *rp(80, 80, 1, 40))))
b = A([2, 4], [GREY, GREY], r0=80, gap=80, dr=10, ringc='#d6d9e6', nucf=RED, nuc=44) * 0
b = ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#d6d9e6" stroke-width="3"/>' for r in (130, 210)) + electrons(400, 300, 130, 2, '#d6d9e6', 10) + electrons(400, 300, 210, 4, '#d6d9e6', 10)
b += circ(400, 300, 62, '#f4c9c4')
for k in range(6): x, y = pos(400, 300, 32, k, 6); b += circ(round(x), round(y), 14, RED) + plus(round(x), round(y), .65)
b += lab(150, 110, '6 protons', *pos(400, 300, 32, 4, 6)) + lab(650, 110, 'carbon centre', 440, 262)
U(U_C, 'term.16', wrap(b))
b = circ(400, 300, 110, '#f4eee6')
pts = [(400 + 52 * math.cos(a), 300 + 52 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]] + [(400 + 0, 300), (400 + 86 * math.cos(a), 300 + 86 * math.sin(a))]
cl = [(360, 270), (410, 255), (445, 295), (420, 345), (370, 340), (345, 305), (400, 300), (330, 355), (460, 250), (440, 355), (350, 250), (470, 320)]
for i, (x, y) in enumerate(cl):
    b += circ(x, y, 22, RED if i % 2 == 0 else '#b8bdcf') + (plus(x, y, .9) if i % 2 == 0 else '')
b += lab(150, 110, '6 protons', 360, 270) + lab(650, 110, '6 neutrons', 410, 255 + 0) * 0 + lab(650, 530, '6 neutrons', 445, 295) if False else ''
cl = [(365, 268, 1), (418, 255, 0), (448, 300, 1), (420, 345, 0), (365, 345, 1), (340, 300, 0), (395, 300, 1), (345, 250, 0), (470, 258, 1), (462, 345, 0), (380, 220, 1), (330, 345, 0)]
b = circ(400, 290, 130, '#f4eee6') + ''.join(circ(x, y, 24, RED if t else '#b8bdcf') + (plus(x, y, .9) if t else '') for x, y, t in cl)
b += lab(150, 110, '6 protons', 365, 268) + lab(650, 110, '6 neutrons', 418, 255) + text(400, 560, 'grey: no charge', 's')
U(U_C, 'term.17', wrap(b))
U(U_C, 'term.18', wrap(A(O2, r0=80, gap=75, dr=12) + text(400, 60, 'oxygen', 't') + lab(150, 540, '2', *rp(80, 75, 0, 150)) + lab(650, 540, '6', *rp(80, 75, 1, 60))))
b = A([2, 4], [GREY, ORANGE], r0=80, gap=80, dr=13)
for a in (-45, 45, 135, 225):
    p = rp(80, 80, 1, a); q = (round(400 + 220 * math.cos(math.radians(a))), round(300 + 220 * math.sin(math.radians(a)))); b += arrow(round(p[0] + 15 * math.cos(math.radians(a))), round(p[1] + 15 * math.sin(math.radians(a))), q[0] + (30 if q[0] > 400 else -30), q[1] + (30 if q[1] > 300 else -30)) if False else ''
for k in range(4):
    a = -45 + 90 * k; p = rp(80, 80, 1, a, ); q = (round(400 + 270 * math.cos(math.radians(a))), round(300 + 270 * math.sin(math.radians(a))))
    q = (q[0], max(40, min(560, q[1]))); b += arrow(round(p[0] + 16 * math.cos(math.radians(a))), round(p[1] + 16 * math.sin(math.radians(a))), round(400 + 215 * math.cos(math.radians(a))), round(300 + 215 * math.sin(math.radians(a))))
b += text(400, 60, 'carbon', 't') + lab(160, 540, 'grey: inner', *rp(80, 80, 0, 160)) + text(650, 560, '4 outer', 's') * 0 + lab(650, 560, '4 outer', *rp(80, 80, 1, 45))
U(U_C, 'term.19', wrap(b))
# ---- industry ----
U_I = 'sci.chemistry.chemistry-in-industry.L4'
U(U_I, 'term.16', wrap(atom(400, 300, [2, 3, 1], 80, 70, 8, [BLUE] * 3, dr=8, ringw=2) + text(400, 570, 'ATOM', 't')))
b = ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#f0b4aa" stroke-width="3" opacity="{o}"/>' for r, o in ((150, .3), (115, .5), (82, .8))) + circ(400, 300, 52, RED) + plus(400, 300, 3)
b += text(400, 560, 'PROTON', 't') + bigplus(560, 548, RED, .7) * 0
U(U_I, 'term.17', wrap(b))
b = atom(400, 300, [4, 3], 90, 100, 16, [BLUE, BLUE], dr=12, neg=True)
p = rp(100, 90, 1, -30)
b += f'<path d="M{rp(100,90,1,-110)[0]},{rp(100,90,1,-110)[1]} A190,190 0 0 1 {p[0]},{p[1]}" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + text(400, 560, 'ELECTRON', 't') + lab(640, 100, 'minus', *rp(100, 90, 0, -50)) * 0
U(U_I, 'term.18', wrap(b))
U(U_I, 'term.19', wrap(A(O2, r0=90, gap=90, dr=12) + lab(160, 80, 'SHELL 1', *rp(90, 90, 0, 200)) + lab(640, 80, 'SHELL 2', *rp(90, 90, 1, -50))))
b = atom(400, 300, [2, 4], 90, 90, 16, [GREY, ORANGE], dr=13, ringw=3)
b = b.replace('stroke-width="3"/>', 'stroke-width="3"/>', 1) + f'<circle cx="400" cy="300" r="180" fill="none" stroke="{ORANGE}" stroke-width="7"/>'
b += lab(640, 110, 'OUTER ELECTRONS', *rp(90, 90, 1, -40)) 
U(U_I, 'term.20', wrap(b))
b = f'<circle cx="330" cy="300" r="125" fill="#eaf1ff" stroke="{INK}" stroke-width="4"/><circle cx="470" cy="300" r="125" fill="#fff0ea" stroke="{INK}" stroke-width="4" opacity=".92"/>' + circ(330, 300, 16, RED) + circ(470, 300, 16, RED) + plus(330, 300, .9) + plus(470, 300, .9)
for y in (240, 300, 360): b += f'<ellipse cx="400" cy="{y}" rx="30" ry="17" fill="none" stroke="{RED}" stroke-width="3"/>' + circ(388, y, 8, BLUE) + circ(412, y, 8, BLUE)
b += text(400, 80, 'BOND', 't') + text(400, 560, '3 shared pairs', 's')
U(U_I, 'term.21', wrap(b))
U(U_I, 'term.22', wrap(water(400, 280, 1.7) + text(400, 560, 'water, bent like an arm', 's') * 0))
# term.23 calcium ion
b = atom(210, 310, [2, 8, 8, 2], 30, 28, 8, [BLUE, BLUE, BLUE, RED], dr=6, ringw=2)
for a in (-20, 25): 
    x, y = rp(28, 30, 3, a, 210, 310); b += arrow(x + 10, y, x + 85, y - 40 + (a + 20) * 1.8)
b += atom(590, 310, [2, 8, 8], 30, 28, 8, [BLUE] * 3, dr=6, ringw=2) + f'<text class="t" x="725" y="205" style="font-size:44px;fill:#d94a3a">2+</text>'
b += text(210, 500, 'ATOM', 't') + text(590, 500, 'ION', 't')
U(U_I, 'term.23', wrap(b))
# term.24 propane burning
def mol(cx, cy, atoms, bonds=(), r=None):
    b = ''.join(thin([atoms[i][:2], atoms[j][:2]], 5) for i, j in bonds)
    return b + ''.join(circ(x, y, rr, f) for x, y, rr, f in atoms)
C, H, Ox = '#3a3f5c', '#fffdf5', RED
pr = [(100, 150, 15, C), (160, 150, 15, C), (220, 150, 15, C), (100, 112, 9, H), (100, 188, 9, H), (160, 112, 9, H), (160, 188, 9, H), (220, 112, 9, H), (220, 188, 9, H), (62, 150, 9, H), (258, 150, 9, H)]
b = mol(0, 0, pr, [(0, 1), (1, 2)] + [(0, i) for i in (3, 4, 9)] + [(1, 5), (1, 6)] + [(2, 7), (2, 8), (2, 10)])
for i in range(5):
    x, y = 60 + (i % 3) * 90, 260 + (i // 3) * 70; b += mol(0, 0, [(x, y, 14, Ox), (x + 26, y, 14, Ox)], [(0, 1)])
b += arrow(340, 220, 440, 220)
for i in range(3):
    x = 510 + i * 90; b += mol(0, 0, [(x, 150, 14, Ox), (x + 28, 150, 16, C), (x + 56, 150, 14, Ox)], [(0, 1), (1, 2)])
for i in range(4):
    x = 500 + i * 70; b += mol(0, 0, [(x, 300, 14, Ox), (x - 20, 322, 9, H), (x + 20, 322, 9, H)], [(0, 1), (0, 2)])
b += text(400, 60, 'REACTION', 't') + text(160, 470, 'propane + oxygen', 's') + text(620, 470, 'carbon dioxide + water', 's') + text(160, 510, 'grey: carbon, red: oxygen, white: hydrogen', 's') * 0 + text(400, 560, 'grey: carbon   red: oxygen   white: hydrogen', 's')
U(U_I, 'term.24', wrap(b))
# flow.e2
b = tumbler(120, 250, 90, 110, '#e8f4fb') + tumbler(240, 250, 90, 110, '#e8f4fb') + path('M420,250 L420,160 Q420,140 450,140 L560,140 Q590,140 590,160 L590,250 Q590,270 560,270 L450,270 Q420,270 420,250Z', '#e8f4fb') + path('M590,170 Q640,170 640,210 Q640,250 590,240', 'none', f'style="stroke-width:6"')
b += rect(690, 130, 34, 130, '#e8f4fb', 12) + rect(698, 100, 18, 30, '#d94a3a', 4) + rect(690, 190, 34, 40, '#d94a3a', 4) * 0 + path('M690,200 L724,200 L724,250 Q724,260 714,260 L700,260 Q690,260 690,250Z', '#d94a3a')
b += line([(140, 410), (230, 340)], 12) + rect(0, 0, 0, 0, '#fff') + path('M330,430 L330,360 Q330,350 360,350 Q390,350 390,360 L390,430Z', '#c9ced8') * 0 + el(360, 430, 36, 20, '#c9ced8') + rect(380, 400, 100, 10, '#c9ced8', 5) * 0
b += text(120, 310, 'tumblers', 's') * 0 + text(180, 310, 'clear tumblers', 's') + text(505, 310, 'jug, over 1 litre', 's') + text(707, 310, 'colour', 's') * 0 + text(707, 300, 'food colour', 's') + text(180, 470, 'straw', 's') + text(360, 470, 'spoon', 's') + text(590, 400, 'water: 100 ml each', 's')
b += rect(0, 0, 0, 0, '#fff')
U(U_I, 'flow.e2', flat(b))
# flow.p1
b = rect(130, 100, 260, 340, '#fffdf5', 10) + ''.join(line([(150, 160 + i * 38), (370, 160 + i * 38)], 2.5) for i in range(8)) + line([(170, 100), (170, 440)], 3, 'stroke="#e87a7a"') + text(260, 560, 'notebook page', 's') * 0
b += rect(430, 440, 240, 18, '#f2c14e', 8) * 0 + poly([(430, 520), (440, 500), (680, 500), (680, 540), (440, 540)], '#f2c14e') + poly([(430, 520), (440, 500), (440, 540)], '#f2d6a0') + rect(640, 500, 40, 40, '#e87a8a', 4) * 0
b += f'<circle cx="560" cy="230" r="80" fill="#fffdf5" stroke="{INK}" stroke-width="4"/><path d="M560,230 V170 M560,230 L605,250" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
b += text(260, 495, 'notebook page', 's') + text(560, 350, 'clock or timer', 's') + text(560, 575, 'pencil', 's')
U(U_I, 'flow.p1', flat(b))
# ---- earth and space ----
U_E = 'sci.chemistry.chemistry-of-earth-and-space.L4'
b = rect(60, 430, 680, 36, '#aab0c0', 6) + line([(400, 430), (400, 466)], 4) * 0
b += f'<ellipse cx="400" cy="400" rx="230" ry="130" fill="#cfeaf8" stroke="#6bb6e0" stroke-width="4" stroke-dasharray="10 6" opacity=".9"/>'
b += g(rect(-40, -110, 80, 220, '#f28c28', 14) + poly([(-26, 110), (26, 110), (14, 150), (-14, 150)], '#8d93a6'), 560, 280, 1, 55)
b += circ(430, 425, 22, '#fffbe0') + circ(430, 425, 10, '#fff') + f'<path class="o" d="M395,430 Q420,455 460,430 Q440,415 395,430Z" fill="#ff9a3c"/>'
for (x, y, ex, ey) in ((330, 340, 250, 270), (400, 330, 400, 250), (300, 420, 190, 400), (520, 360, 640, 400)): b += arrow(x, y, ex, ey) * 0
for (x, y, ex, ey) in ((250, 340, 160, 280), (520, 340, 640, 330), (200, 410, 110, 380)): b += arrow(x, y, ex, ey)
b += lab(680, 120, 'argon', 600, 300) * 0 + text(160, 240, 'air kept away', 's') + text(400, 560, 'ARGON', 't') + text(640, 300, 'torch', 's') * 0
U(U_E, 'term.3', wrap(b))
b = ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="{GREY}" stroke-width="3"/>' for r in (80, 150)) + electrons(400, 300, 80, 2, BLUE, 11) + electrons(400, 300, 150, 1, BLUE, 11, -30) + circ(400, 300, 30, '#d8d0c8')
for k in range(3): x, y = pos(400, 300, 13, k, 3); b += circ(round(x), round(y), 12, RED) + plus(round(x), round(y), .5)
b = b.replace('#d8d0c8', RED)
b = b.replace(f'<circle class="o" cx="400" cy="300" r="30" fill="{RED}"/>', f'<circle class="o" cx="400" cy="300" r="34" fill="#f4c9c4"/>')
b += lab(160, 130, 'plus signs', 385, 285) * 0 + text(400, 560, 'ATOM', 't') + text(400, 100, '3 plus signs, 3 dots', 's')
U(U_E, 'term.16', wrap(b))
b = atom(220, 300, [2, 8, 1], 40, 44, 10, [GREY, GREY, GREY], dr=7, ringw=2.5) + atom(620, 300, [2, 8], 40, 44, 10, [GREY, GREY], dr=7, ringw=2.5) * 0
ex, ey = rp(44, 40, 2, 0, 220, 300)
b = atom(220, 300, [2, 8], 40, 44, 10, [GREY, GREY], dr=7, ringw=2.5) + circ(ex, ey, 14, BLUE) + minus(ex, ey, 1.4) + f'<circle cx="220" cy="300" r="124" fill="none" stroke="{GREY}" stroke-width="2.5"/>' + atom(620, 300, [2, 8], 40, 44, 10, [GREY, GREY], dr=7, ringw=2.5)
b += arrow(ex + 20, ey - 12, 520, 200) + text(400, 560, 'ELECTRON', 't') + text(220, 480, 'one atom', 's') + text(620, 480, 'a second atom', 's')
U(U_E, 'term.17', wrap(b))
b = atom(400, 300, [2, 8, 8], 66, 70, 16, [BLUE] * 3, dr=11) + lab(150, 90, '2', *rp(70, 66, 0, 200)) + lab(120, 300 + 220, '8', *rp(70, 66, 1, 130)) + lab(650, 540, '8', *rp(70, 66, 2, 50)) + text(400, 60, 'argon', 't')
U(U_E, 'term.18', wrap(b))
b = circ(330, 300, 140, '#ffd9d2') + circ(480, 300, 110, '#fffdf5') + circ(330, 300, 30, RED) + circ(480, 300, 24, '#8d93a6') * 0 + circ(480, 300, 24, '#d6d9e6')
b = circ(480, 300, 100, '#fffdf5') + circ(330, 300, 130, '#ffd9d2') + circ(330, 300, 26, RED) + circ(480, 300, 22, '#8d93a6') + circ(398, 280, 9, BLUE) + circ(398, 320, 9, BLUE) + f'<ellipse cx="398" cy="300" rx="22" ry="40" fill="none" stroke="{RED}" stroke-width="4"/>'
b += text(400, 80, 'BOND', 't') + lab(400, 540, 'pair between the atoms', 398, 345) * 0 + text(400, 555, 'two atoms share a pair', 's')
U(U_E, 'term.19', wrap(b))
U(U_E, 'term.20', wrap(water(400, 280, 1.7)))
def ion_pair(l, r):
    x1, x2 = 230, 570
    b = atom(x1, 290, [2, 8], 38, 44, 10, [GREY] * 2, dr=7, ringw=2.5) + atom(x2, 290, [2, 8, 8], 38, 44, 10, [GREY] * 3, dr=7, ringw=2.5)
    b += bigplus(x1 + 105, 160, RED, 1.2) + bigplus(x2 + 140, 130, BLUE, 1.2, neg=True)
    ex, ey = rp(44, 38, 2, 180, x2, 290)
    b += circ(ex, ey, 9, RED) + arrow(x1 + 70, 150, ex - 12, ey - 20) * 0 + curve(f'M{x1+110},{250} Q400,120 {ex-14},{ey-14}')
    return b + text(x1, 500, l, 't') + text(x2, 500, r, 't')
U(U_E, 'term.21', wrap(ion_pair('Na+', 'Cl-')))
# ---- elements ----
U_L = 'sci.chemistry.elements.L4'
b = atom(210, 300, [1], 0, 60, 14, [BLUE], dr=11, neg=True) + atom(590, 300, [2, 4], 50, 50, 14, None, dr=9, ringw=2.5)
p = rp(60, 0, 0, -60, 210, 300)
b += f'<path d="M150,260 A60,60 0 0 1 270,260" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + text(210, 430, 'hydrogen', 't') + text(590, 430, 'carbon', 't') + lab(210, 90, 'ELECTRON', *rp(60, 0, 0, -30, 210, 300))
U(U_L, 'term.14', wrap(b))
U(U_L, 'term.15', wrap(A(O2, r0=90, gap=90, dr=12) + lab(160, 80, 'SHELL 1', *rp(90, 90, 0, 200)) + lab(640, 80, 'SHELL 2', *rp(90, 90, 1, -50))))
U(U_L, 'term.16', wrap(atom(400, 300, [2, 6], 90, 90, 16, [GREY, RED], dr=13) + lab(640, 80, 'OUTER ELECTRONS', *rp(90, 90, 1, -50))))
U(U_L, 'term.17', wrap(ion_pair('Na+', 'Cl-')))
U(U_L, 'term.18', wrap(water(400, 280, 1.7)))
# ---- names ----
U_N = 'sci.chemistry.names-and-formulas.L4'
b = circ(400, 300, 70, '#f4c9c4') + circ(400, 300, 45, RED) + plus(400, 300, 2.3) + text(400, 60, 'hydrogen: 1 proton', 's') + lab(640, 150, 'PROTON', 440, 270)
U(U_N, 'term.18', wrap(b))
b = atom(400, 300, [2, 8, 1], 60, 60, 18, [BLUE] * 3, dr=10, neg=False) + plus(400, 300, .9) * 0 + lab(640, 80, 'ELECTRON', *rp(60, 60, 2, -45)) + text(160, 560, '', 's')
b += plus(386, 292, .5) + plus(414, 292, .5) + plus(400, 312, .5)
U(U_N, 'term.19', wrap(b))
U(U_N, 'term.20', wrap(A(O2, r0=90, gap=90, dr=12) + lab(160, 520, '2', *rp(90, 90, 0, 150)) + lab(640, 520, '6', *rp(90, 90, 1, 50))))
b = atom(400, 300, [2, 4], 80, 90, 16, [BLUE, RED], dr=13)
b = atom(400, 300, [2, 8, 7], 70, 60, 14, [BLUE, BLUE, RED], dr=10) + arrow(640, 100, *rp(60, 70, 2, -30)) + text(640, 85, 'OUTER ELECTRONS', 's')
U(U_N, 'term.21', wrap(b))
U(U_N, 'term.22', wrap(ion_pair('Na+', 'Cl-')))
U(U_N, 'term.23', wrap(U_E and OUT['sci.chemistry.chemistry-of-earth-and-space.L4__term.19.svg'].replace('BOND', 'SHARED PAIR').split('</svg>')[0][OUT['sci.chemistry.chemistry-of-earth-and-space.L4__term.19.svg'].index('<rect width="800"') + 0:].replace('<rect width="800" height="600" fill="#fff6e0"/>', '').replace('two atoms share a pair', '')))
b = rect(110, 120, 300, 380, '#fffdf5', 10) + ''.join(line([(130, 180 + i * 38), (390, 180 + i * 38)], 2.5) for i in range(8)) + poly([(450, 150), (500, 100), (700, 460), (650, 490)], '#f2c14e') + poly([(650, 490), (700, 460), (710, 520)], '#f2d6a0')
b += ''.join(g(rect(-8, -60, 16, 120, c, 4) + poly([(-8, -60), (8, -60), (0, -78)], c), 520 + i * 90, 380, 1, 18) for i, c in enumerate((RED, BLUE, GREEN))) * 0
b += f'<circle cx="590" cy="250" r="60" fill="#fffdf5" stroke="{INK}" stroke-width="4"/><path d="M590,250 V205 M590,250 L625,265" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
b = rect(60, 100, 280, 380, '#fffdf5', 10) + ''.join(line([(80, 160 + i * 38), (320, 160 + i * 38)], 2.5) for i in range(8))
b += f'<circle cx="530" cy="200" r="70" fill="#fffdf5" stroke="{INK}" stroke-width="4"/><path d="M530,200 V150 M530,200 L568,218" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
for i, c in enumerate((RED, BLUE, GREEN, ORANGE)): b += g(rect(-9, -50, 18, 100, c, 4) + poly([(-9, -50), (9, -50), (0, -70)], '#f2d6a0'), 420 + i * 60, 420, 1, 70)
b += rect(60, 500, 280, 14, '#f2c14e', 6) * 0 + text(200, 530, 'paper and pencil', 's') + text(530, 300, 'clock with seconds', 's') + text(540, 560, 'crayons', 's')
U(U_N, 'flow.c1', flat(b))
# ---- electrochemistry ----
U_X = 'sci.chemistry.electrochemistry.L4'
b = f'<rect x="0" y="470" width="800" height="130" fill="#b9b3a5"/>' + path('M230,470 L230,330 Q230,260 400,260 Q570,260 570,330 L570,470Z', '#c9783c') + el(400, 262, 120, 22, '#e0954f')
b += path('M330,470 L330,330 Q330,280 400,280 L470,280 Q570,280 570,330 L570,470Z', '#6fc2a0', 'opacity=".9"') + ''.join(circ(380 + i * 40, 350 + (i % 2) * 40, 9, '#4aa085') for i in range(4)) + path('M230,300 Q330,285 330,470 L230,470Z', '#c9783c') * 0
b += rect(620, 430, 130, 34, '#a0522d', 4) + ''.join(el(640 + i * 28, 447, 6, 12, '#d98a3a') for i in range(4)) + circ(634, 447, 7, '#8d93a6')
b += lab(150, 120, 'GREEN CRUST', 520, 340) + lab(660, 330, 'RUST', 690, 428)
U(U_X, 'term.9', wrap(b))
def bucket(x, y, f, w=130, h=150): return path(f'M{x-w/2},{y-h} L{x-w/2+14},{y} L{x+w/2-14},{y} L{x+w/2},{y-h}Z', f) + el(x, y - h, w / 2, 12, '#e4e8ef') + f'<path d="M{x-w/2},{y-h} Q{x},{y-h-110} {x+w/2},{y-h}" fill="none" stroke="{INK}" stroke-width="5"/>'
b = f'<rect x="0" y="440" width="800" height="160" fill="#b9b3a5"/>' + bucket(230, 450, '#a5adbb') + bucket(570, 450, '#c45a2b')
for (x, y, r) in ((530, 380, 16), (600, 340, 20), (560, 420, 14), (620, 410, 12), (545, 335, 10)): b += circ(x, y, r, '#e8873a') * 0 + f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.7}" fill="#e8873a"/>'
b += el(570, 440, 22, 9, '#4a2a16') + text(230, 520, 'zinc-coated', 's') + text(570, 520, 'plain iron', 's') + text(230, 565, 'clean, whole', 's') + text(570, 565, 'rusting, hole starting', 's')
U(U_X, 'term.11', wrap(b))
b = f'<rect x="0" y="460" width="800" height="140" fill="#9aa0a8"/>' + rect(90, 270, 560, 160, '#f2c14e', 30) + ''.join(rect(130 + i * 100, 300, 66, 56, '#a9d3ee', 8) for i in range(5))
b += rect(620, 300, 40, 90, '#f2c14e', 10) * 0 + circ(220, 440, 38, INK) + circ(220, 440, 18, '#c9ced8') + circ(520, 440, 38, INK) + circ(520, 440, 18, '#c9ced8')
b += rect(190, 220, 300, 46, '#e4e8ef', 20) + text(340, 252, 'H2', 's') + arrow(340, 270, 340, 300) * 0
b += f'<path d="M360,266 L360,296" stroke="{BLUE}" stroke-width="8" marker-end="url(#a)"/>' * 0
b += rect(660, 400, 70, 14, '#6a708c', 6) + ''.join(f'<path class="o" style="stroke-width:3" d="M{690+i*14},{470+i*20} q8,12 0,18 q-8,-6 0,-18Z" fill="#7ec8e8"/>' for i in range(3))
b += text(340, 90, 'hydrogen tank on the roof', 's') + arrow(340, 190, 340, 215) + text(700, 380, 'exhaust: water', 's') + text(400, 570, 'no smoke', 's')
U(U_X, 'term.12', wrap(b))
b = atom(400, 300, [2, 8, 1], 66, 60, 16, [BLUE] * 3, dr=11, ringw=3) + lab(150, 100, '2', *rp(60, 66, 0, 200)) + lab(150, 520, '8', *rp(60, 66, 1, 150)) + lab(650, 520, '1', *rp(60, 66, 2, 50)) + text(400, 570, 'sodium', 't')
U(U_X, 'term.13', wrap(b))
b = atom(400, 300, [2, 8, 1], 66, 60, 16, [GREY, GREY, RED], dr=11, ringw=3) 
ex, ey = rp(60, 66, 2, -60)
b += f'<circle cx="{ex}" cy="{ey}" r="19" fill="none" stroke="{RED}" stroke-width="4"/>' + lab(640, 90, 'OUTER ELECTRON', ex + 18, ey - 6) + text(400, 570, 'sodium', 't')
U(U_X, 'term.14', wrap(b))
U(U_X, 'term.15', wrap(water(400, 280, 1.7)))
# expl.7 four pictures
def card(x, body, label): return f'<rect x="{x}" y="120" width="170" height="340" rx="14" fill="#fffdf5" stroke="{INK}" stroke-width="4"/>' + body + text(x + 85, 500, label, 's')
b = card(25, rect(55, 160, 110, 220, '#d94a3a', 6) + ''.join(line([(70 + i * 24, 160), (70 + i * 24, 380)], 3) for i in range(4)) + rect(40, 380, 140, 10, '#8d93a6', 3), 'painted gate')
b += card(215, bucket(300, 390, '#a5adbb', 110, 130).replace('x=', 'x='), 'zinc coat')
b += card(405, f'<rect x="405" y="300" width="170" height="160" fill="#b08a5a" opacity=".6"/>' + rect(425, 330, 80, 22, '#8d93a6', 6) + rect(540, 370, 24, 40, '#6a708c', 3) + line([(505, 341), (552, 341), (552, 370)], 4) + text(490, 280, 'buried', 's') * 0, 'pipe, metal block')
b += card(595, f'<path class="o" d="M630,200 L645,380 Q690,400 735,380 L750,200Z" fill="#dfe3ea"/><ellipse class="o" cx="690" cy="200" rx="60" ry="12" fill="#f6f8fb"/>', 'steel tumbler')
b += text(400, 60, 'four ways metal is protected', 's')
U(U_X, 'expl.7', wrap(b))
# ---- kinds of reactions ----
U_K2 = 'sci.chemistry.kinds-of-reactions.L4'
def cup(x, y, liq): return tumbler(x, y, 100, 120, '#dfe3ea', liq, 80)
b = cup(150, 260, '#fffdf5') + cup(350, 260, '#f2e44a') + text(150, 320, 'milk', 's') + text(350, 320, 'lemon juice', 's') + text(250, 70, 'BEFORE', 't')
b += arrow(200, 290, 330, 400) * 0 + arrow(150, 300 + 20, 300, 420) * 0
b += bowl(560, 440, 280, 130, '#f6efe0') + el(560, 408, 140, 16, '#e9e2cf') + ''.join(circ(500 + i * 35, 410 + (i % 2) * 6, 13, '#fffdf5') for i in range(4)) + text(560, 570, 'AFTER', 't')
b += arrow(260, 250, 400, 330) * 0 + curve('M200,150 Q330,100 440,250') * 0
b += arrow(200, 190, 450, 330) * 0
U(U_K2, 'term.0', wrap(b + curve('M250,340 Q300,430 420,430') * 0))
b = tumbler(170, 380, 120, 170, '#dfe3ea', '#fffdf5', 130) + path('M360,360 Q360,300 440,300 Q520,300 520,360Z', '#f2e44a') + el(440, 360, 80, 12, '#fff3a0') + plate(440, 385, 110, 26)
b = tumbler(150, 400, 120, 170, '#dfe3ea', '#fffdf5', 130) + plate(380, 420, 90, 24) + path('M310,400 Q310,320 380,320 Q450,320 450,400Z', '#f2e44a') + path('M330,395 Q340,340 380,335 Q420,340 430,395Z', '#fff3a0') + arrow(480, 330, 620, 330) + f'<rect x="640" y="250" width="110" height="160" rx="14" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>'
b += text(150, 460, 'milk', 's') + text(380, 460, 'lemon', 's') + text(400, 90, 'REACTANTS', 't') + text(695, 440, 'to come', 's')
U(U_K2, 'term.1', wrap(b))
b = arrow(80, 300, 250, 300) + plate(520, 470, 180, 40) + path('M410,310 L630,310 L600,470 L440,470Z', '#fffdf5') + el(520, 310, 110, 18, '#f1ece0') + el(520, 470, 80, 10, '#f1ece0') * 0
b += f'<path d="M430,350 L610,350" stroke="{GREY}" stroke-width="2" opacity=".6"/>' + text(520, 560, 'PRODUCT', 't') + text(520, 270, 'a hard white block', 's') + text(165, 270, 'reactions', 's') * 0
U(U_K2, 'term.2', wrap(b))
def pairc(x, y, a, c1, c2): return circ(x, y, 28, c1) + circ(x + 56, y, 28, c2) + f'<text x="{x}" y="{y+8}" text-anchor="middle" class="s">{a[0]}</text><text x="{x+56}" y="{y+8}" text-anchor="middle" class="s">{a[1]}</text>' + line([(x + 28, y), (x + 28, y)], 2)
b = pairc(80, 200, 'AB', '#f2a0a0', '#9fd3f0') + pairc(80, 400, 'CD', '#f4e04a', '#a8d89a') + arrow(260, 300, 440, 300) + pairc(520, 200, 'AD', '#f2a0a0', '#a8d89a') + pairc(520, 400, 'CB', '#f4e04a', '#9fd3f0') + text(350, 270, 'SWAP', 't')
U(U_K2, 'term.6', wrap(b))
b = candle(400, 480, 130, False) + f'<path class="o" d="M400,200 Q470,300 400,350 Q330,300 400,200Z" fill="{YEL}"/><path d="M400,270 Q430,310 400,345 Q370,310 400,270Z" fill="#7ec8f0"/>'
b += rect(310, 480, 180, 18, '#8d93a6', 6)
b += arrow(180, 400, 340, 335) + arrow(620, 400, 460, 335) + ''.join(f'<path d="M{360+i*40},170 Q{350+i*40},130 {360+i*40},95" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" marker-end="url(#a)"/>' for i in range(2))
b += text(150, 440, 'AIR IN', 't') + text(650, 440, 'AIR IN', 't') * 0 + text(650, 440, 'AIR IN', 't') + text(400, 70, 'GAS OUT', 't')
U(U_K2, 'term.7', wrap(b))
b = table(430) + candle(110, 430, 100) .replace(f'fill="{YEL}"', f'fill="{YEL}"') + ''.join(rect(220 + i * 36, 400 + (i % 2) * 4, 140, 20, '#9b6a3c', 8) * 0 for i in range(1)) + ''.join(f'<line x1="{235+i*20}" y1="{420}" x2="{325+i*20}" y2="{390-i*8}" stroke="#9b6a3c" stroke-width="12" stroke-linecap="round"/>' for i in range(3))
b += rect(420, 290, 110, 140, '#d94a3a', 20) + rect(450, 265, 50, 26, '#8d93a6', 4) + el(475, 355, 24, 24, '#fffdf5') + text(475, 365, 'LPG', 's') * 0
b += path('M600,420 Q610,330 690,310 Q700,380 640,430Z', '#c9a24a') + line([(610, 420), (680, 330)], 3)
b += text(110, 480, 'candle', 's') + text(280, 480, 'firewood', 's') + text(475, 480, 'gas', 's') + text(475, 510, 'cylinder', 's') + text(645, 480, 'dry leaf', 's') + text(400, 100, 'FUELS', 't')
U(U_K2, 'term.8', wrap(b))
b = tumbler(400, 470, 220, 360, '#dfe3ea', '#e8f4fb', 300)
rnd = random.Random(3)
for i in range(30):
    x = 345 + rnd.random() * 110; y = 200 + rnd.random() * 120
    b += circ(round(x), round(y), 5, '#fffdf5')
for i in range(25):
    x = 305 + rnd.random() * 190; b += f'<circle cx="{x:.0f}" cy="{440-rnd.random()*18:.0f}" r="6" fill="#fffdf5" stroke="{INK}" stroke-width="2"/>'
b += arrow(560, 230, 520, 330) * 0 + text(400, 80, 'PRECIPITATE', 't') + text(650, 360, 'specks settle', 's') * 0 + lab(660, 330, 'specks settle', 495, 430)
U(U_K2, 'term.9', wrap(b))
b = bowl(400, 450, 330, 100, '#c9ced8') + el(400, 418, 165, 14, '#e4e8d0')
b += path('M230,200 Q230,330 400,330 Q570,330 570,200Z', '#fffdf5') + el(400, 200, 170, 22, '#f1ece0')
b += ''.join(circ(330 + i * 44, 270 + (i % 2) * 18, 20, '#fffdf5') for i in range(4)) + ''.join(f'<path class="o" style="stroke-width:3" d="M{360+i*60},{350+0} q10,16 0,26 q-10,-10 0,-26Z" fill="#e8e4a0"/>' for i in range(3))
b += text(400, 130, 'cloth strainer', 's') + lab(650, 230, 'CURDS', 500, 275) + text(400, 570, 'thin liquid drips below', 's')
U(U_K2, 'term.10', wrap(b))
b = bowl(300, 340, 340, 160, '#c9ced8') + el(300, 308, 170, 18, '#d8e07a') + path('M520,230 Q520,300 600,300 Q680,300 680,230Z', '#fffdf5') + el(600, 230, 80, 12, '#f1ece0') + ''.join(circ(570 + i * 30, 262, 12, '#fffdf5') for i in range(3))
b += lab(470, 110, 'WHEY', 300, 310) + text(600, 360, 'strainer of curds', 's') + text(300, 560, 'thin, pale yellow-green liquid', 's')
U(U_K2, 'term.11', wrap(b))
# casein
b = tumbler(140, 480, 130, 240, '#dfe3ea', '#fffdf5', 200)
b += circ(520, 290, 200, '#e8f0f8') + circ(520, 290, 200, 'none') * 0
rnd = random.Random(11)
pts = []
while len(pts) < 14:
    x, y = 520 + rnd.uniform(-150, 150), 290 + rnd.uniform(-150, 150)
    if (x - 520) ** 2 + (y - 290) ** 2 < 150 ** 2 and all((x - a) ** 2 + (y - c) ** 2 > 55 ** 2 for a, c in pts): pts.append((x, y))
b = circ(520, 290, 200, '#f4f8fc') + ''.join(circ(round(x), round(y), 24, '#fffdf5') + dot(round(x) - 6, round(y) - 5, 3, '#d8d0b8') for x, y in pts)
b = tumbler(110, 500, 120, 200, '#dfe3ea', '#fffdf5', 160) + thin([(135, 380), (350, 130)]) + thin([(135, 440), (350, 450)]) * 1 + b + lab(110, 90, 'CASEIN', *pts[0]) + text(110, 540, 'milk', 's')
U(U_K2, 'term.12', wrap(b))
U(U_K2, 'term.16', wrap(atom(400, 300, [2, 3], 75, 85, 10, [BLUE] * 2, dr=11) * 0 + atom(400, 300, [1, 2, 3], 70, 65, 8, [BLUE] * 3, dr=10, ringw=2) * 0
    + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="{GREY}" stroke-width="3"/>' for r in (80, 140, 200)) + electrons(400, 300, 80, 2, BLUE, 11) + electrons(400, 300, 140, 3, BLUE, 11, -20) + electrons(400, 300, 200, 3, BLUE, 11, 10)
    + circ(400, 300, 14, RED) + plus(400, 300, .8) + text(400, 570, 'ATOM', 't')))
b = atom(260, 300, [2, 8], 60, 70, 14, [GREY] * 2, dr=9) + atom(580, 300, [2, 4], 60, 55, 14, [GREY] * 2, dr=9) * 0
ex, ey = rp(70, 60, 1, 0, 260, 300)
b = atom(240, 300, [2, 4], 65, 65, 14, [GREY, BLUE], dr=9) + circ(*rp(65, 65, 1, 0, 240, 300), 15, BLUE) + minus(*rp(65, 65, 1, 0, 240, 300), 1.6)
b += circle_p if False else ''
b += f'<circle cx="560" cy="300" r="90" fill="#fff0ea" stroke="{INK}" stroke-width="4"/>' + circ(560, 300, 14, RED) + plus(560, 300, .8) + electrons(560, 300, 90, 3, BLUE, 9, 150)
b += text(400, 560, 'ELECTRON', 't')
U(U_K2, 'term.17', wrap(b))
U(U_K2, 'term.18', wrap(A(O2, r0=80, gap=75, dr=12) + text(400, 60, 'oxygen', 't') + lab(150, 540, '2', *rp(80, 75, 0, 150)) + lab(650, 540, '6', *rp(80, 75, 1, 60))))
U(U_K2, 'term.19', wrap(atom(400, 300, [2, 6], 80, 90, 16, [GREY, RED], dr=13) + lab(640, 80, 'OUTER ELECTRONS', *rp(90, 80, 1, -50) )))
def sup2(x, y, base, s, size=40): return f'<text class="t" x="{x}" y="{y}" text-anchor="middle" style="font-size:{size}px">{base}<tspan dy="-16" style="font-size:{size*.6}px">{s}</tspan></text>'
b = atom(210, 290, [2, 8, 8, 2], 28, 26, 8, [BLUE, BLUE, BLUE, RED], dr=6, ringw=2)
for a in (-25, 20):
    x, y = rp(26, 28, 3, a, 210, 290); b += arrow(x + 8, y, x + 70, y - 45 + (a + 25) * 1.5)
b += atom(590, 290, [2, 8, 8], 28, 26, 8, [BLUE] * 3, dr=6, ringw=2) + sup2(590, 480, 'Ca', '2+') + text(210, 480, 'Ca', 't') + arrow(300, 200, 470, 200)
U(U_K2, 'term.20', wrap(b))
U(U_K2, 'term.21', wrap(water(400, 280, 1.7)))
# flow.a2 will it burn
b = plate(220, 440, 170, 60) + candle(220, 440, 140, True) * 0
b = plate(180, 420, 130, 40) + candle(180, 415, 100, True) + line([(340, 330), (460, 450)], 8) + line([(360, 330), (480, 450)], 8) + circ(350, 330, 12, '#8d93a6') * 0
b += path('M330,300 L450,430 L480,410 L350,285Z', '#8d93a6') * 0
b += rect(520, 140, 200, 50, '#f4f4f0', 3) + ''.join(line([(530 + i * 40, 150), (560 + i * 40, 150)], 2) for i in range(4)) + ''.join(line([(530, 165 + i * 8), (710, 165 + i * 8)], 2) for i in range(2)) * 0
b += path('M560,330 Q540,290 600,280 Q660,290 650,340 Q620,370 560,330Z', '#a8a090') + bowl(560, 480, 190, 60, '#9fd3f0') * 0 + path('M470,470 Q470,540 560,540 Q650,540 650,470Z', '#dfe3ea') + el(560, 470, 90, 12, '#9fd3f0')
b += text(180, 500, 'candle on steel plate', 's') + text(420, 340, 'tongs', 's') * 0 + text(420, 310, 'steel tongs', 's') + text(620, 120, 'newspaper strip', 's') + text(610, 400, 'stone or clay piece', 's') + text(560, 575, 'bowl of water', 's')
U(U_K2, 'flow.a2', flat(b))
# ======================= second pass fixes =======================
for k in ('sci.changes.kitchen-science.L4__flow.p1', 'sci.chemistry.chemistry-in-industry.L4__flow.e2', 'sci.chemistry.chemistry-of-earth-and-space.L4__term.3',
          'sci.chemistry.electrochemistry.L4__term.9', 'sci.chemistry.kinds-of-reactions.L4__term.0', 'sci.chemistry.kinds-of-reactions.L4__term.1',
          'sci.chemistry.kinds-of-reactions.L4__term.10', 'sci.chemistry.kinds-of-reactions.L4__term.11', 'sci.chemistry.kinds-of-reactions.L4__term.12',
          'sci.chemistry.kinds-of-reactions.L4__term.17'): OUT.pop(k + '.svg', None)
U(U_CR, 'flow.a2', flat(tumbler(130, 300, 100, 120, '#c9ced8') + tumbler(250, 300, 100, 120, '#c9ced8') + bottle(390, 330, '#f6e9c0', '#d94a3a') + packet(540, 330, '#6fa8dc') + plate(300, 470, 120, 50)
    + text(190, 385, 'Tumblers', 's') + text(390, 385, 'Vinegar', 's') + text(390, 413, '200 ml', 's') + text(540, 385, 'Baking soda', 's') + text(540, 413, '2 level tsp', 's')
    + text(300, 555, 'Tray', 's') + cloth(620, 490) + text(620, 565, 'Cloth', 's')))
U(U_F, 'term.5', wrap(path('M200,200 L600,200 L612,240 L188,240Z', '#c9ced8') + el(400, 246, 100, 14, '#24263a') + diya(400, 390, 1.4) + lab(660, 330, 'soot', 505, 252) + text(400, 100, 'Soot on the plate', 't') + text(400, 480, 'diya', 's')))
# bonds
b = A([2, 4], [GREY, ORANGE], r0=80, gap=80, dr=13)
d1, d2 = rp(80, 80, 1, -73), rp(80, 80, 1, 17)
b += line([(660, 300), (740, 300)], 10) + arrow(d2[0] + 16, d2[1], 645, 300) + arrow(d1[0] + 14, d1[1] + 6, 645, 292)
b += lab(200, 100, 'valence electrons', *d1) + lab(200, 540, 'inner, grey', *rp(80, 80, 0, 90)) + text(700, 340, 'bond', 's')
U(U_B, 'term.17', wrap(b))
def wire(x1, x2): return line([(x1, 140), (x1, 330)], 6) + line([(x2, 140), (x2, 330)], 6)
b = plate(200, 440, 150, 55) + path('M110,440 Q150,330 200,320 Q250,330 290,440Z', '#f4f4f0') + wire(160, 240) + text(200, 540, 'dry', 't') + text(200, 90, 'salt, no flow', 's')
b += path('M440,330 L440,500 Q440,540 480,540 L700,540 Q740,540 740,500 L740,330Z', '#cfe8f5') + wire(520, 660)
b += circ(560, 400, 13, RED) + plus(560, 400, .7) + circ(620, 400, 13, RED) + plus(620, 400, .7) + arrow(640, 440, 570, 440)
b += circ(560, 490, 13, BLUE) + minus(560, 490, 1.2) + circ(620, 490, 13, BLUE) + minus(620, 490, 1.2) + arrow(540, 520, 610, 520) * 0
b += text(590, 100, 'wet: salt in water', 's') + text(590, 585, 'plus and minus drift apart', 's')
b = b.replace(arrow(640, 440, 570, 440), arrow(540, 440, 470, 440)) + arrow(640, 490, 700, 490)
U(U_B, 'expl.6', wrap(b))
# carbon
hexp = [(400, 290)] + [(400 + 50 * math.cos(math.radians(60 * k)), 290 + 50 * math.sin(math.radians(60 * k))) for k in range(6)] + [(400 + 100 * math.cos(math.radians(60 * k + 30)) * .87 * 1.15, 290 + 100 * math.sin(math.radians(60 * k + 30)) * .87 * 1.15) for k in range(5)]
tp = (0, 2, 4, 6, 8, 10)
b = circ(400, 290, 170, '#f4eee6') + ''.join(circ(round(x), round(y), 28, RED if i in tp else '#b8bdcf') + (plus(round(x), round(y), 1) if i in tp else '') for i, (x, y) in enumerate(hexp))
b += lab(140, 100, '6 protons', *[(round(x), round(y)) for x, y in hexp][2]) + lab(660, 100, '6 neutrons', *[(round(x), round(y)) for x, y in hexp][1]) + text(400, 560, 'grey: no charge', 's')
U(U_C, 'term.17', wrap(b))
b = A([2, 4], [GREY, ORANGE], r0=80, gap=80, dr=13)
for k in range(4):
    a = -73 + 90 * k; p = rp(80, 80, 1, a); q = rp(80, 80, 1, a)
    b += arrow(round(p[0] + 16 * math.cos(math.radians(a))), round(p[1] + 16 * math.sin(math.radians(a))), round(400 + 215 * math.cos(math.radians(a))), round(300 + 215 * math.sin(math.radians(a))))
b += text(400, 60, 'carbon', 't') + lab(160, 540, 'grey: inner', *rp(80, 80, 0, 90)) + lab(650, 560, '4 outer', *rp(80, 80, 1, 107))
U(U_C, 'term.19', wrap(b))
# industry
b = rect(130, 100, 260, 340, '#fffdf5', 10) + ''.join(line([(150, 160 + i * 38), (370, 160 + i * 38)], 2.5) for i in range(8)) + line([(170, 100), (170, 440)], 3, 'stroke="#e87a7a"')
b += poly([(430, 450), (440, 430), (680, 430), (680, 470), (440, 470)], '#f2c14e') + poly([(430, 450), (440, 430), (440, 470)], '#f2d6a0')
b += f'<circle cx="560" cy="230" r="80" fill="#fffdf5" stroke="{INK}" stroke-width="4"/><path d="M560,230 V170 M560,230 L605,250" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
b += text(260, 495, 'notebook page', 's') + text(560, 350, 'clock or timer', 's') + text(560, 520, 'pencil', 's')
U(U_I, 'flow.p1', flat(b))
b = atom(210, 310, [2, 8, 8, 2], 30, 28, 8, [BLUE, BLUE, BLUE, RED], dr=6, ringw=2)
for a in (-20, 25):
    x, y = rp(28, 30, 3, a, 210, 310); b += arrow(x + 10, y, x + 85, y - 40 + (a + 20) * 1.8)
b += atom(590, 310, [2, 8, 8], 30, 28, 8, [BLUE] * 3, dr=6, ringw=2) + f'<text class="t" x="690" y="215" style="font-size:44px;fill:#d94a3a">2+</text>'
U(U_I, 'term.23', wrap(b + text(210, 500, 'ATOM', 't') + text(590, 500, 'ION', 't')))
b = mol(0, 0, pr, [(0, 1), (1, 2)] + [(0, i) for i in (3, 4, 9)] + [(1, 5), (1, 6)] + [(2, 7), (2, 8), (2, 10)])
for i in range(5):
    x, y = 60 + (i % 3) * 90, 260 + (i // 3) * 70; b += mol(0, 0, [(x, y, 14, Ox), (x + 26, y, 14, Ox)], [(0, 1)])
b += arrow(340, 220, 440, 220)
for i in range(3):
    x = 490 + i * 100; b += mol(0, 0, [(x, 150, 14, Ox), (x + 26, 150, 16, C), (x + 52, 150, 14, Ox)], [(0, 1), (1, 2)])
for i in range(4):
    x = 490 + i * 75; b += mol(0, 0, [(x, 300, 14, Ox), (x - 20, 322, 9, H), (x + 20, 322, 9, H)], [(0, 1), (0, 2)])
U(U_I, 'term.24', wrap(b + text(400, 60, 'REACTION', 't') + text(160, 470, 'propane + oxygen', 's') + text(620, 470, 'carbon dioxide + water', 's') + text(400, 560, 'grey: carbon   red: oxygen   white: hydrogen', 's')))
# acids shared
b = circ(300, 360, 72, '#fffdf5') + circ(500, 360, 72, '#fffdf5') + circ(400, 230, 100, '#ffd9d2') + ball(400, 230, 40, RED, 'O')
b += f'<text x="300" y="372" text-anchor="middle" style="font:700 40px sans-serif;fill:{INK}">H</text><text x="500" y="372" text-anchor="middle" style="font:700 40px sans-serif;fill:{INK}">H</text>'
for sg in (-1, 1):
    for q in (-9, 9): b += circ(round(400 + sg * 61 - q * .74 * sg), round(297 + q * .67), 8, BLUE)
b += text(400, 95, 'oxygen', 's') + text(300, 470, 'hydrogen', 's') + text(500, 470, 'hydrogen', 's') + lab(650, 150, 'shared pairs', 470, 292)
U(U_A, 'term.19', wrap(b))
# electro
b = card(25, rect(55, 160, 110, 220, '#d94a3a', 6) + ''.join(line([(70 + i * 24, 160), (70 + i * 24, 380)], 3) for i in range(4)) + rect(40, 380, 140, 10, '#8d93a6', 3), 'painted gate')
b += card(215, bucket(300, 390, '#a5adbb', 110, 130), 'zinc coat')
b += card(405, f'<rect x="407" y="290" width="166" height="168" fill="#b08a5a" opacity=".6"/>' + rect(425, 320, 100, 30, '#8d93a6', 6) + rect(525, 390, 34, 46, '#6a708c', 3) + line([(500, 350), (500, 410), (525, 410)], 4) + text(475, 312, 'pipe', 's') + text(542, 380, 'block', 's'), 'buried pipe')
b += card(595, f'<path class="o" d="M630,200 L645,380 Q690,400 735,380 L750,200Z" fill="#dfe3ea"/><ellipse class="o" cx="690" cy="200" rx="60" ry="12" fill="#f6f8fb"/>', 'steel tumbler') + text(400, 60, 'four ways metal is protected', 's')
U(U_X, 'expl.7', wrap(b))
b = OUT[U_X + '__term.12.svg'].replace('<text class="s" x="700" y="380" text-anchor="middle">exhaust: water</text>', '<text class="s" x="690" y="585" text-anchor="middle">exhaust: water</text>')
OUT[U_X + '__term.12.svg'] = b
# elements
b = atom(210, 300, [1], 0, 60, 14, [BLUE], dr=11, neg=True) + atom(590, 300, [2, 4], 50, 50, 14, None, dr=9, ringw=2.5)
a1, a2 = ringpt(210, 300, 82, -75), ringpt(210, 300, 82, -10)
b += f'<path d="M{a1[0]},{a1[1]} A82,82 0 0 1 {a2[0]},{a2[1]}" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + text(210, 430, 'hydrogen', 't') + text(590, 430, 'carbon', 't') + lab(110, 90, 'ELECTRON', 210, 240)
U(U_L, 'term.14', wrap(b))
# kinds
b = atom(210, 290, [2, 8, 8, 2], 28, 26, 8, [BLUE, BLUE, BLUE, RED], dr=6, ringw=2)
for a in (-25, 20):
    x, y = rp(26, 28, 3, a, 210, 290); b += arrow(x + 8, y, x + 70, y - 45 + (a + 25) * 1.5)
b += atom(590, 290, [2, 8, 8], 28, 26, 8, [BLUE] * 3, dr=6, ringw=2) + sup2(590, 480, 'Ca', '2+') + text(210, 480, 'Ca', 't')
U(U_K2, 'term.20', wrap(b))
OUT[U_N + '__flow.c1.svg'] = OUT[U_N + '__flow.c1.svg'].replace('paper and pencil', 'sheets of paper')
hexp = [(400, 290)] + [(400 + 52 * math.cos(math.radians(60 * k)), 290 + 52 * math.sin(math.radians(60 * k))) for k in range(6)] + [(400 + 100 * math.cos(math.radians(30 + 72 * k)), 290 + 100 * math.sin(math.radians(30 + 72 * k))) for k in range(5)]
tp = (0, 2, 4, 6, 8, 10)
hp = [(round(x), round(y)) for x, y in hexp]
b = circ(400, 290, 160, '#f4eee6') + ''.join(circ(x, y, 24, RED if i in tp else '#b8bdcf') + (plus(x, y, 1) if i in tp else '') for i, (x, y) in enumerate(hp))
b += lab(140, 100, '6 protons', *hp[8]) + lab(660, 100, '6 neutrons', *hp[1]) + text(400, 560, 'grey: no charge', 's')
U(U_C, 'term.17', wrap(b))
b = A([2, 4], [GREY, ORANGE], r0=80, gap=80, dr=13)
for k in range(4):
    a = -73 + 90 * k; p = rp(80, 80, 1, a)
    b += arrow(round(p[0] + 16 * math.cos(math.radians(a))), round(p[1] + 16 * math.sin(math.radians(a))), round(400 + 250 * math.cos(math.radians(a))), round(300 + 250 * math.sin(math.radians(a))))
b += text(400, 40, 'carbon', 't') + lab(160, 540, 'grey: inner', *rp(80, 80, 0, 90)) + lab(650, 560, '4 outer', *rp(80, 80, 1, 107))
U(U_C, 'term.19', wrap(b))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in OUT.items(): open(os.path.join(sys.argv[1], k), 'w').write(v)
    print(len(OUT), 'drawn')

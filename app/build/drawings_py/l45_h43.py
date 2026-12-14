"""Code-drawn diagrams for Science L4 units: day and night, circuits, conductors, food chains, interdependence and more.
python3 app/build/drawings_py/l45_h43.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, caterpillar, leaf, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, STEEL, BROWN, rect, path, thin, T, title,
                    ground, pol, wl, sun, drop, stars, tube, arc)

out = {}
NAVY = '#1f2a55'
DN, EC, SC, CC, FC, TC, CY, ID, ES = ('sci.day-night-seasons.day-and-night.L4', 'sci.electricity.circuits.L4',
    'sci.electricity.simple-circuits.L4', 'sci.electricity.conductors-and-insulators.L4', 'sci.ecology.food-chains.L4',
    'sci.community.transport-and-communication.L4', 'sci.ecology.cycles-and-decomposers.L4',
    'sci.ecology.interdependence.L4', 'sci.electricity.electrical-safety.L4')
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)

# ---------- globes ----------
def globe(cx, cy, r, cid):
    land = (f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#{cid})" fill="{GREEN}" stroke="{INK}" stroke-width="3">'
            f'<ellipse cx="{cx-.35*r}" cy="{cy-.3*r}" rx="{.35*r}" ry="{.25*r}"/><ellipse cx="{cx+.35*r}" cy="{cy+.35*r}" rx="{.3*r}" ry="{.3*r}"/></g>')
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLUE}"/>' + land + f'<circle class="o n" cx="{cx}" cy="{cy}" r="{r}"/>'
def lat_ring(cx, cy, r, deg):
    a = math.radians(deg); rx, y = r * math.cos(a), cy - r * math.sin(a)
    return f'<path class="o n" d="M{cx-rx:.0f},{y:.0f} A{rx:.0f},{rx*.22:.0f} 0 0 0 {cx+rx:.0f},{y:.0f}" style="stroke-width:3.5"/>'

put(DN, 'term.0', title('The Earth spins') + globe(400, 290, 135, 'g0')
    + thin(400, 130, 400, 450, INK, 5) + path('M400,118 A160,160 0 0 1 400,462', 'none') + rect(380, 462, 40, 50, STEEL, 4) + rect(310, 505, 180, 24, STEEL, 6)
    + '<path class="o n" d="M240,300 A160,45 0 0 0 560,300" marker-end="url(#a)"/>' + T(400, 575, 'spin', 't'))
put(DN, 'term.2', title('An orange on a skewer') + thin(400, 70, 400, 540, '#8a6a3a', 8)
    + circ(400, 300, 170, ORG) + ''.join(dot(400 + 120 * math.cos(a), 300 + 105 * math.sin(a * 1.3 + 1), 4, '#c46a10') for a in range(0, 7))
    + thin(400, 70, 400, 150, '#8a6a3a', 8) + thin(400, 450, 400, 540, '#8a6a3a', 8) + T(520, 100, 'skewer', 't', 'start') + arrow(515, 95, 412, 100)
    + T(600, 330, 'turn it', 's', 'start') + '<path class="o n" d="M610,350 q40,30 0,60" marker-end="url(#a)"/>')
put(DN, 'term.4', title('Day-night line')
    + '<clipPath id="c4"><circle cx="430" cy="310" r="170"/></clipPath>'
    + '<g clip-path="url(#c4)"><rect x="250" y="130" width="180" height="360" fill="#7cc4ea"/><rect x="430" y="130" width="180" height="360" fill="#233063"/></g>'
    + '<circle class="o n" cx="430" cy="310" r="170"/>' + thin(430, 120, 430, 500, '#f2a516', 7)
    + sun(70, 310, 38) + ''.join(arrow(150, y, 240, y + (310 - y) * .15) for y in (230, 310, 390))
    + T(340, 310, 'day', 't') + '<text class="t" x="520" y="310" text-anchor="middle" style="fill:#fff6e0;stroke:#233063">night</text>'
    + T(430, 570, 'the line between light and shadow', 's'))
def latglobe(deg_list, labels, ttl, cid):
    b = title(ttl) + globe(330, 320, 190, cid) + thin(330, 90, 330, 550, INK, 4)
    for d in deg_list: b += lat_ring(330, 320, 190, d)
    for d, lab in zip(deg_list, labels):
        a = math.radians(d); x, y = 330 + 190 * math.cos(a), 320 - 190 * math.sin(a)
        b += thin(x, y, 560, y, INK, 2) + T(570, y + 7, lab, 's', 'start')
    return b
put(DN, 'term.5', latglobe((0, 30, 60), ('0° equator', '30°', '60°'), 'Circles of latitude', 'g5'))
put(DN, 'expl.3', latglobe((0, 30, 60), ('about 1670 km/h', 'about 1450 km/h', 'about 835 km/h'), 'Faster at the equator', 'g3').replace('x="570"', 'x="545"'))
def lon(deg): return f'<ellipse class="o n" cx="400" cy="300" rx="{190 * math.sin(math.radians(deg)):.0f}" ry="190" style="stroke-width:3.5"/>'
put(DN, 'term.6', title('Lines of longitude') + globe(400, 300, 190, 'g6') + thin(400, 100, 400, 500, INK, 4) + lon(30) + lon(60)
    + ''.join(T(400 + 190 * math.sin(math.radians(d)) * s, 520 + (0 if d == 0 else 0), f'{d}°', 's') for d, s in ((0, 1), (30, 1), (60, 1), (30, -1), (60, -1)) if (d, s) != (0, -1)))
put(DN, 'term.1', title('Two movements at once')
    + '<ellipse class="o n" cx="400" cy="320" rx="280" ry="200" style="stroke-dasharray:10 8"/>' + sun(400, 320, 55)
    + ''.join(globe(x, y, 42, c) + f'<path class="o n" d="M{x-62},{y-6} A62,22 0 0 0 {x+62},{y-6}" marker-end="url(#a)"/>' for x, y, c in ((130, 320, 'e1'), (670, 320, 'e2')))
    + T(215, 345, 'spin: 1 day', 's', 'start') + T(585, 345, 'spin: 1 day', 's', 'end')
    + '<path class="o n" d="M520,500 Q400,560 280,500" marker-end="url(#a)"/>' + T(400, 585, 'trip round the Sun: 1 year', 's'))
put(DN, 'term.8', title('Midday') + f'<rect width="800" height="600" fill="#bfe3f5"/>' + sun(400, 140, 45) + ground(430) + rect(396, 300, 14, 135, BROWN, 3)
    + f'<ellipse cx="428" cy="440" rx="26" ry="6" fill="#6b5a3a" opacity=".8"/>' + T(400, 520, 'a very short shadow', 't') + T(440, 345, 'stick', 's', 'start'))
put(DN, 'term.12', f'<rect width="800" height="600" fill="{NAVY}"/>' + stars(60)
    + f'<path d="M0,600 L0,480 Q400,430 800,480 L800,600Z" fill="#12183a"/>' + rect(120, 330, 30, 200, '#3a2a1a', 4) + circ(135, 290, 85, '#1f4a2a') + circ(90, 330, 55, '#1f4a2a') + circ(180, 335, 55, '#1f4a2a')
    + g(el(0, 0, 22, 14, '#2a2a30') + '<path class="o" d="M-12,-4 Q-50,-50 -110,-20 Q-80,-10 -90,10 Q-60,0 -45,14 Q-30,5 -22,12Z" fill="#3a3a44"/><path class="o" d="M12,-4 Q50,-50 110,-20 Q80,-10 90,10 Q60,0 45,14 Q30,5 22,12Z" fill="#3a3a44"/>' + circ(0, -14, 11, '#2a2a30') + poly([(-8, -22), (-4, -38), (0, -22)], '#2a2a30') + poly([(0, -22), (4, -38), (8, -22)], '#2a2a30'), 500, 220, 1.5)
    + '<text class="t" x="400" y="560" text-anchor="middle" style="fill:#fff6e0;stroke:#12183a">a bat flies by night</text>')
put(DN, 'term.13', f'<rect width="800" height="600" fill="#14183a"/>'
    + '<defs><radialGradient id="gl" cx="50%" cy="100%" r="80%"><stop offset="0" stop-color="#ff9a3c"/><stop offset=".6" stop-color="#c0542a" stop-opacity=".7"/><stop offset="1" stop-color="#14183a" stop-opacity="0"/></radialGradient></defs>'
    + '<rect x="0" y="120" width="800" height="480" fill="url(#gl)"/>' + ''.join(dot(x, y, 2.5, '#fff6e0') for x, y in ((90, 60), (300, 40), (520, 70), (700, 50), (410, 100)))
    + ''.join(f'<rect class="o" x="{x}" y="{600-h}" width="{w}" height="{h}" fill="#241a2e"/>' + ''.join(dot(x + 14 + i * 22, 600 - h + 22 + j * 30, 5, '#ffd84a') for i in range(w // 22) for j in range(h // 30 - 1)) for x, w, h in ((40, 110, 230), (170, 88, 300), (280, 132, 200), (430, 66, 340), (520, 110, 250), (650, 110, 280)))
    + '<text class="t" x="400" y="40" text-anchor="middle" style="fill:#fff6e0;stroke:#14183a">city glow, few stars</text>')
def planet(x, y, r, f, ttl, sub):
    return circ(x, y, r, f) + T(x, y - r - 18, ttl, 's') + T(x, 400, 'one spin:', 's') + T(x, 430, sub, 's')
put(DN, 'expl.6', title('How long one spin takes') + planet(110, 250, 46, BLUE, 'Earth', '24 hours')
    + planet(300, 250, 34, '#d9663f', 'Mars', '24 h 37 min') + planet(500, 250, 82, '#e2b27a', 'Jupiter', 'about 10 hours')
    + planet(710, 250, 44, '#f1d37a', 'Venus', '243 days') + T(710, 460, 'backwards', 's') + T(400, 560, 'not to scale', 's'))

# ---------- circuit parts ----------
def bulb(x, y, lit=True, s=1):
    b = ''
    if lit: b += ''.join(thin(x + math.cos(a) * 42 * s, y + math.sin(a) * 42 * s, x + math.cos(a) * 58 * s, y + math.sin(a) * 58 * s, '#f2a516', 5) for a in [k * math.pi / 4 + .39 for k in range(8)])
    b += circ(x, y, 30 * s, '#fff3a8' if lit else '#e6edf1') + line([(x - 12 * s, y + 24 * s), (x - 8 * s, y - 4 * s), (x + 8 * s, y - 4 * s), (x + 12 * s, y + 24 * s)], 3)
    return b + rect(x - 14 * s, y + 26 * s, 28 * s, 22 * s, STEEL, 3)
def cell(x, y, h=90):
    return rect(x - 22, y - h / 2, 44, h, '#4aa3df', 6) + rect(x - 9, y - h / 2 - 10, 18, 12, STEEL, 2) + T(x, y - h / 2 + 30, '+', 't') + T(x, y + h / 2 - 10, '−', 't')
def loop(n, lit=True):
    L, R, Tp, B = 170, 630, 170, 450
    b = line([(L, 290 - 45), (L, Tp), (R, Tp), (R, B), (L, B), (L, 290 + 45)], 6)
    b += cell(L, 290)
    xs = [(L + R) / 2] if n == 1 else [L + (R - L) * (i + 1) / (n + 1) for i in range(n)]
    for x in xs: b += bulb(x, Tp, lit, .8)
    for (x1, y1, x2, y2) in ((250, Tp + 60, 560, Tp + 60), (R - 60, 230, R - 60, 410), (560, B - 60, 250, B - 60)): b += arrow(x1, y1, x2, y2)
    return b + arrow(L + 60, 350, L + 60, 230)
put(SC, 'term.2', title('One loop, one path') + loop(3) + T(400, 520, 'the same current goes through every bulb', 's'))
put(SC, 'expl.0', title('Bulbs in a row') + loop(2) + T(400, 520, 'one thick arrow all the way round', 's'))
put(CC, 'term.4', title('Current goes all the way round') + loop(1))

def parallel(c1='#7ab648', c2='#7ab648'):
    L, R, Tp, B = 150, 650, 150, 450
    b = line([(L, 290 - 45), (L, Tp), (R, Tp)], 6) + line([(L, B), (R, B)], 6) + line([(L, 290 + 45), (L, B)], 6)
    b += line([(250, Tp), (250, 275)], 6, f'stroke="{c1}"') + line([(250, 325), (250, B)], 6, f'stroke="{c1}"') + bulb(250, 300, True, .75)
    b += line([(500, Tp), (500, 275)], 6, f'stroke="{c2}"') + line([(500, 325), (500, B)], 6, f'stroke="{c2}"') + bulb(500, 300, True, .75)
    b += line([(500, Tp), (R, Tp), (R, B), (500, B)], 6)
    return b + cell(L, 290) + arrow(190, Tp + 40, 235, Tp + 40) + arrow(580, Tp + 40, 620, Tp + 40) + arrow(215, 200, 215, 245) + arrow(535, 200, 535, 245)
put(SC, 'term.3', title('Two paths') + parallel() + T(400, 520, 'the current splits, then joins again', 's'))
put(SC, 'expl.1', title('Each branch on its own') + parallel() + T(400, 520, 'both bulbs glow brightly', 's'))
put(SC, 'term.4', title('Two branches') + parallel('#e8593b', '#4aa3df') + T(400, 520, 'one branch through each bulb', 's'))

def sym_cell(x, y): return thin(x - 8, y - 28, x - 8, y + 28, INK, 5) + thin(x + 10, y - 16, x + 10, y + 16, INK, 5)
def sym_bulb(x, y): return circ(x, y, 26, CREAM) + thin(x - 18, y - 18, x + 18, y + 18, INK, 4) + thin(x + 18, y - 18, x - 18, y + 18, INK, 4)
def sym_switch(x, y): return dot(x - 30, y, 5) + dot(x + 30, y, 5) + thin(x - 30, y, x + 22, y - 30, INK, 5)
def masked(x, y, w, h): return f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="{CREAM}"/>'
put(SC, 'term.7', title('A circuit diagram') + line([(150, 130), (650, 130), (650, 450), (150, 450), (150, 130)], 5)
    + masked(270, 130, 90, 50) + sym_switch(270, 130) + masked(430, 130, 70, 50) + sym_bulb(430, 130) + masked(550, 130, 70, 50) + sym_bulb(550, 130)
    + masked(400, 450, 50, 80) + sym_cell(400, 450) + thin(375, 450, 392, 450, INK, 5) + thin(408, 450, 425, 450, INK, 5)
    + T(270, 95, 'switch', 's') + T(490, 95, 'bulbs', 's') + T(400, 520, 'cell', 's'))
put(SC, 'term.8', title('Circuit symbols') + ''.join(f(x, 250) + T(x, 360, n, 't') for x, n, f in ((120, 'cell', sym_cell), (320, 'bulb', sym_bulb), (520, 'switch', sym_switch)))
    + thin(650, 250, 740, 250, INK, 5) + T(695, 360, 'wire', 't'))

# ---------- electricity ----------
def tester(thing, lit, ttl):
    L, R, Tp, B = 150, 650, 170, 450
    b = line([(L, 245), (L, Tp), (300, Tp)], 6) + line([(500, Tp), (R, Tp), (R, B), (L, B), (L, 335)], 6) + cell(L, 290) + bulb(560, B, lit, .85)
    return title(ttl) + b + thing + dot(300, Tp, 8) + dot(500, Tp, 8)
spoon = el(318, 170, 36, 20, STEEL) + rect(340, 164, 170, 12, STEEL, 6)
ruler = rect(290, 156, 220, 30, '#f6c744', 4) + ''.join(thin(300 + 20 * k, 156, 300 + 20 * k, 156 + (16 if k % 2 == 0 else 9), INK, 2) for k in range(11))
put(CC, 'term.0', tester(spoon, True, 'A steel spoon joins the wires') + T(400, 120, 'steel spoon', 's') + T(400, 545, 'the bulb glows', 's'))
put(CC, 'term.1', tester(ruler, False, 'A plastic ruler joins the wires') + T(400, 120, 'plastic ruler', 's') + T(400, 545, 'the bulb stays dark', 's'))

def atoms(ttl):
    b = title(ttl) + circ(400, 310, 215, '#f4e6c8') + ''.join(circ(x, y, 24, '#b8bcc8') + T(x, y + 8, '+', 's') for y in (210, 310, 410) for x in (270, 370, 470, 570) if (x - 400) ** 2 + (y - 310) ** 2 < 190 ** 2)
    for x, y in ((320, 260), (420, 260), (520, 260), (320, 360), (420, 360), (520, 360), (320, 310), (420, 310), (520, 310)):
        b += dot(x, y, 8, '#2f7fc0')
    return b + T(95, 300, 'atoms', 's') + T(95, 328, 'stay put', 's') + T(708, 300, 'free', 's') + T(708, 328, 'electrons', 's')
put(SC, 'term.12', atoms('Inside a copper wire') + arrow(330, 550, 470, 550) + T(400, 590, 'they drift slowly', 's'))
put(CC, 'term.2', atoms('Inside a metal wire') + T(400, 590, 'free dots can move between atoms', 's'))

def volts(items, ttl):
    b = title(ttl)
    for x, kind, lab, cap, n in items:
        if kind == 'socket': b += rect(x - 70, 140, 140, 120, '#f1ece0', 18) + circ(x, 170, 9, INK) + circ(x - 28, 215, 7, INK) + circ(x + 28, 215, 7, INK)
        else: b += ''.join(cell(x + dx, 200) for dx in ((0,) if kind == 'cell' else (-30, 30)))
        b += T(x, 290, cap, 's') + T(x, 330, lab, 't') + arrow(x, 560, x, 560 - n) + T(x, 585, 'push', 's')
    return b
put(SC, 'term.1', volts(((130, 'cell', '1.5 volts', 'one cell', 50), (400, 'cells', '3 volts', 'two cells', 100), (670, 'socket', '230 volts', 'wall socket', 190)), 'Bigger push, bigger voltage'))
put(CC, 'term.8', volts(((230, 'cell', '1.5 V', 'AA cell', 40), (570, 'socket', '230 V', 'wall socket', 190)), 'A small push and a very big push'))

def led(lit):
    b = title('A red LED') + ''.join(thin(400 + math.cos(a) * 95, 330 + math.sin(a) * 95, 400 + math.cos(a) * 125, 330 + math.sin(a) * 125, '#f2a516', 6) for a in [math.radians(d) for d in range(200, 345, 28)]) * lit
    b += thin(360, 440, 360, 570, INK, 8) + thin(440, 440, 440, 510, INK, 8)
    b += path('M330,330 A70,70 0 0 1 470,330 L470,420 L330,420Z', '#e8493b') + path('M310,410 L490,410 L490,435 L310,435 Q298,435 298,422 Q298,410 310,410Z', '#d9d4cc')
    return b + T(360, 595, 'long leg: +', 's', 'end') + T(440, 595, 'short leg: −', 's', 'start') + T(565, 395, 'flat edge', 's', 'start') + arrow(560, 405, 492, 422)
put(SC, 'term.11', led(False))
put(CC, 'term.7', led(True).replace('A red LED', 'An LED glowing'))

put(SC, 'term.9', title('A wire straight across the cell') + g(line([(400, 245), (400, 190), (540, 190), (540, 410), (400, 410), (400, 355)], 10, 'stroke="#d9863f"')
    + cell(400, 300) + ''.join(wl([(x + 8 * math.sin(k / 1.5 + x), 160 - k * 7) for k in range(0, 12)], RED, 5) for x in (440, 490, 540)), 80, 0)
    + poly([(200, 250), (280, 390), (120, 390)], '#ffd84a') + T(200, 370, '!', 't') + T(200, 430, 'danger', 's') + T(620, 470, 'hot wire', 's'))

def conventional():
    L, R, Tp, B = 170, 630, 230, 470
    return (title('Two ways of describing the flow') + line([(L, 335), (L, B), (R, B), (R, Tp), (L, Tp), (L, 245)], 6) + cell(L, 290) + bulb(400, B, True, .8)
            + '<line class="o" x1="250" y1="170" x2="560" y2="170" style="stroke-width:7" marker-end="url(#a)"/>' + T(400, 130, 'conventional current', 't')
            + '<line class="o" x1="560" y1="290" x2="250" y2="290" style="stroke-width:2.5" marker-end="url(#a)"/>' + T(400, 330, 'electrons, the other way', 's'))
put(SC, 'term.13', conventional())

def pipe_flow(y, w, n, lab):
    return (tube(f'M60,{y} L560,{y}', w, '#cfe8f5') + ''.join(arrow(100 + 60 * k, y, 140 + 60 * k, y) for k in range(0, 8, 2 if w > 50 else 4))
            + ''.join(drop(600 + 40 * (k % 2), y - 20 + 20 * k, .7) for k in range(n)) + T(400, y + w / 2 + 40, lab, 's'))
put(CC, 'term.5', title('Wide pipe, narrow pipe') + pipe_flow(170, 100, 4, 'wide pipe: more water') + pipe_flow(430, 30, 1, 'narrow pipe: less water'))

def salt():
    b = title('Salt water carries a current') + line([(250, 130), (250, 260), (250, 370)], 8) + line([(550, 130), (550, 260), (550, 370)], 8) + line([(250, 130), (550, 130)], 6)
    b += masked(400, 130, 90, 50) + sym_cell(400, 130) + thin(250, 130, 365, 130, INK, 6) + thin(435, 130, 550, 130, INK, 6)
    b += path('M170,250 L630,250 L600,540 L200,540Z', '#bfe3f5') + rect(238, 250, 24, 130, STEEL, 2) + rect(538, 250, 24, 130, STEEL, 2) + T(205, 190, '+', 't') + T(595, 190, '−', 't')
    for i, (x, y) in enumerate(((310, 430), (400, 330), (480, 440), (360, 500), (430, 390), (330, 340), (490, 520))):
        b += circ(x, y, 17, RED if i % 2 else '#4a7bd0') + T(x, y + 7, '+' if i % 2 else '−', 's')
    return b + arrow(330, 290, 290, 290) + arrow(470, 290, 510, 290) + T(400, 580, 'plus and minus balls drift in opposite ways', 's')
put(CC, 'term.3', salt())

COPPER = '#d9863f'
def wire_dots(y, w, n, lab):
    return tube(f'M80,{y} L720,{y}', w, COPPER) + ''.join(circ(110 + 600 / (n - 1) * k, y, 9, '#7fc4ee') for k in range(n)) + arrow(300, y + 70, 500, y + 70) + T(400, y + 115, lab, 's')
put(SC, 'term.0', title('How much flows') + wire_dots(180, 70, 5, 'a few dots: a small current') + wire_dots(420, 70, 15, 'many dots: a large current'))
put(SC, 'expl.2', title('Same flow through thick and thin')
    + tube('M60,300 L300,300', 70, COPPER) + tube('M500,300 L740,300', 70, COPPER) + circ(400, 300, 120, '#fff3a8') + tube('M300,300 L500,300', 12, '#ffb347')
    + ''.join(circ(80 + 640 / 11 * k, 300, 9, '#7fc4ee') for k in range(12)) + arrow(250, 440, 550, 440)
    + T(180, 380, 'thick wire', 's') + T(400, 160, 'thin filament', 's') + T(400, 490, 'the same row of dots goes through both', 's'))

def switch_plate(x, down):
    return rect(x - 40, 150, 80, 240, '#e9e4d8', 14) + rect(x - 14, 340 if down else 175, 28, 38 if False else 40, '#e8593b' if down else '#7ab648', 6) + T(x, 440, 'off' if down else 'on', 's')
put(EC, 'term.22', title('A row of switches') + ''.join(switch_plate(100 + 150 * k, k == 3) for k in range(5)) + T(400, 520, 'one switch is flipped down', 's'))

def torch():
    b = poly([(250, 235), (250, 365), (130, 420), (130, 180)], '#d9d4cc') + bulb(200, 300, True, .6) + rect(250, 250, 400, 100, GREY, 12)
    b += rect(270, 268, 170, 64, '#4aa3df', 8) + rect(450, 268, 170, 64, '#4aa3df', 8) + rect(440, 285, 12, 30, STEEL, 2) + rect(620, 285, 12, 30, STEEL, 2)
    b += line([(632, 300), (642, 285), (650, 315), (660, 285), (670, 315), (680, 300)], 4) + rect(682, 260, 40, 80, '#d9d4cc', 10) + rect(380, 232, 60, 22, '#e8593b', 5)
    return title('Inside a torch') + b + T(130, 130, 'bulb', 's') + arrow(150, 140, 190, 270) + T(390, 190, 'switch', 's') + arrow(400, 200, 405, 228) + T(445, 420, 'two cells', 's') + arrow(445, 400, 445, 340) + T(660, 190, 'spring', 's') + arrow(655, 200, 655, 280)
put(EC, 'term.1', torch())

def field(k, sign):
    h = 110 * k * sign
    return f'<path class="o n" d="M538,300 C{538 + 70 * k},{300 - h} {262 - 70 * k},{300 - h} 262,300" style="stroke-width:3" marker-end="url(#a)"/>'
put(EC, 'term.38', title('A magnet and its lines') + field(1, 1) + field(2, 1) + field(1, -1) + field(2, -1)
    + rect(270, 260, 130, 80, '#4a7bd0', 4) + rect(400, 260, 130, 80, RED, 4) + T(335, 312, 'S', 't') + T(465, 312, 'N', 't') + T(400, 560, 'the lines curve from N round to S', 's'))
def plug():
    return (title('The thick top pin is earth') + rect(100, 130, 260, 260, '#e9e4d8', 40) + rect(205, 150, 50, 110, '#4caf50', 6) + rect(150, 300, 22, 70, STEEL, 4) + rect(290, 300, 22, 70, STEEL, 4)
            + T(230, 120, 'earth pin', 's') + tube('M255,200 C420,200 520,300 520,380 L520,430', 10, '#4caf50')
            + ground(430, '#a9794a') + rect(505, 430, 30, 110, STEEL, 3) + T(560, 500, 'into the ground', 's', 'start'))
put(CC, 'term.11', plug())

# ---------- food chains, cycles, nature ----------
def cellroom(ttl):
    b = title(ttl) + circ(400, 310, 125, '#cfe8c0') + circ(400, 310, 30, '#a8c890') + ''.join(circ(400 + dx, 310 + dy, 7, '#7ab648') for dx, dy in ((-70, -50), (60, -70), (80, 60), (-60, 70)))
    b += T(150, 210, 'sugar', 's') + arrow(60, 230, 270, 270) + T(150, 380, 'oxygen', 's') + arrow(60, 360, 270, 330)
    b += T(655, 190, 'carbon dioxide', 's') + arrow(520, 260, 740, 215) + T(650, 280, 'water', 's') + arrow(525, 310, 740, 295)
    return b + wl([(560 + k * 10, 380 + 10 * math.sin(k)) for k in range(18)], RED, 5) + wl([(560 + k * 10, 420 + 10 * math.sin(k)) for k in range(18)], RED, 5) + T(650, 475, 'heat', 's')
put(FC, 'term.8', cellroom('Inside one cell'))
put(FC, 'expl.3', cellroom('A cell as a round room'))

put(FC, 'term.11', title('Energy at each level') + ''.join(rect(330 - w / 2, y, w, 100, c, 6) + T(330, y + 62, n, 't') + T(580, y + 62, lab, 's', 'start')
    for w, y, c, n, lab in ((480, 440, '#7ab648', '1000', 'plants'), (340, 330, YEL, '100', 'plant-eaters'), (200, 220, ORG, '10', 'small hunters'), (80, 110, RED, '1', 'top hunter'))))
put(FC, 'term.10', title('Numbers at each level') + ''.join(rect(400 - w / 2, y, w, 90, c, 6) + T(400 + w / 2 + 20, y + 55, lab, 's', 'start')
    for w, y, c, lab in ((40, 440, '#7ab648', 'one tree'), (520, 330, YEL, 'insects'), (160, 220, ORG, 'birds'), (40, 110, RED, 'a hawk'))))

def bird(x, y, s, head, body, beak):
    b = poly([(-40, 0), (-80, 14), (-72, -12)], '#6b4a3a') + thin(-5, 20, -5, 48, '#e8b923', 4) + thin(15, 20, 15, 48, '#e8b923', 4)
    b += el(0, 0, 45, 28, body) + circ(40, -22, 18, head) + poly([(55, -26), (80, -20), (55, -14)], beak) + dot(44, -26, 4)
    return g(b, x, y, s)
def heat(x, y): return wl([(x + 8 * math.sin(k * .9), y - k * 8) for k in range(0, 11)], RED, 5)
put(FC, 'term.15', title('Energy goes one way') + sun(80, 270, 40) + leaf(270, 270, 55, 28, -20) + caterpillar(480, 280, .7) + bird(690, 275, 1.0, '#3a3a40', '#8b5a2b', '#f2c744')
    + heat(270, 220) + heat(470, 235) + heat(690, 215) + T(480, 130, 'a little heat leaves at every step', 's')
    + ''.join(T(x, 360, n, 's') for x, n in ((80, 'Sun'), (270, 'leaf'), (480, 'caterpillar'), (690, 'bird'))) + arrow(40, 420, 760, 420) + T(400, 475, 'energy', 't'))

put(TC, 'term.6', title('An old light bulb') + bulb(400, 270, True, 3.2) + T(400, 520, 'uses 100 watts', 't'))

def neuron():
    b = ''.join(thin(150, 300, 150 + 70 * math.cos(a), 300 + 70 * math.sin(a), INK, 5) for a in [math.radians(d) for d in (150, 200, 240, 120)])
    b += tube('M200,300 L650,300', 10, '#f1d8a8') + ''.join(el(250 + 80 * k, 300, 28, 20, '#fff3a8') for k in range(5))
    b += circ(160, 300, 52, PINK) + circ(160, 300, 20, '#c45a7a') + ''.join(thin(650, 300, 700, 300 + d, INK, 5) for d in (-40, 0, 40))
    b += wl([(300 + k * 6, 300 - 55 * math.exp(-((k - 15) / 5) ** 2)) for k in range(0, 31)], RED, 5)
    return title('A signal along a nerve') + b + T(150, 410, 'nerve cell', 's') + T(400, 200, 'signal', 's') + arrow(250, 440, 580, 440) + T(400, 500, 'up to about 100 metres each second', 's')
put(TC, 'term.40', neuron())

def lasts(x, thing, bar, l1, l2):
    return thing + rect(x - 80, 380, bar, 26, '#7ab648', 6) + T(x, 450, l1, 's') + T(x, 478, l2, 's')
pillar = rect(60, 130, 60, 200, '#a8a8a0', 4) + rect(48, 120, 84, 18, '#bdbdb4', 4) + ''.join(thin(70, 170 + 22 * k, 110 - (k % 2) * 14, 170 + 22 * k, INK, 3) for k in range(6))
palm = ''.join(rect(40, 190 + 22 * k, 100, 18, '#d8c27a', 8) for k in range(4)) + thin(55, 180, 55, 290, '#8b5a2b', 4) + thin(125, 180, 125, 290, '#8b5a2b', 4) + dot(55, 200, 4) + dot(125, 200, 4)
book = rect(50, 150, 80, 170, '#c0392b', 6) + rect(54, 158, 6, 154, '#8a2a20', 0) + rect(66, 170, 52, 40, '#fff6e0', 4)
disk = circ(90, 240, 70, '#2f3550') + circ(90, 240, 14, CREAM) + path('M50,200 A56,56 0 0 1 90,184', 'none', 4, '#b9c3e8')
put(TC, 'expl.18', title('How long does each last?') + lasts(100, g(pillar, 10, 0), 160, 'thousands', 'of years') + lasts(300, g(palm, 210, 0), 110, 'hundreds', 'of years')
    + lasts(500, g(book, 410, 0), 70, 'about a', 'hundred years') + lasts(700, g(disk, 610, 0), 26, 'a few', 'decades')
    + T(100, 360, 'stone pillar', 's') + T(300, 360, 'palm leaves', 's') + T(500, 360, 'paper book', 's') + T(700, 360, 'computer disk', 's'))

def ring_nodes(cx, cy, r, names, centre):
    b = ''
    for k, n in enumerate(names):
        a = k * 360 / len(names)
        x, y = pol(cx, cy, r, a)
        b += arc(cx, cy, r, a + 24, a + 360 / len(names) - 24) + rect(x - 75, y - 28, 150, 56, '#e8f3d8', 14) + T(x, y + 8, n, 's')
    return b + T(cx, cy + 80, centre, 't')
put(CY, 'term.10', title('Atoms go round and round') + ring_nodes(400, 320, 190, ('air', 'plant', 'animal', 'decomposer', 'soil'), '') + arrow(300, 252, 500, 252)
    + T(400, 330, 'round and round', 't'))
put(CY, 'expl.3', title('Atoms go round, energy passes through')
    + ''.join(arc(220, 320, 120, a + 15, a + 75) for a in (0, 90, 180, 270)) + T(220, 330, 'atoms', 't') + T(220, 470, 'go round and round', 's')
    + sun(430, 200, 38) + arrow(430, 260, 650, 400) + T(430, 330, 'energy', 't') + ''.join(wl([(620 + 10 * k + x, 400 + 10 * math.sin(k + x)) for k in range(0, 14)], RED, 5) for x in (0, 40)) + T(640, 470, 'heat', 's') + T(560, 520, 'goes through once', 's'))

def rain(x0, x1, y0=100):
    return ''.join(thin(x, y0 + (x % 3) * 12, x - 18, y0 + 40 + (x % 3) * 12, BLUE, 4) for x in range(x0, x1, 45))
put(ID, 'term.3', title('Rain on a bare slope') + rain(100, 720) + path('M0,330 L800,520 L800,600 L0,600Z', '#a9794a') + ''.join(arrow(150 + 140 * k, 340 + 35 * k, 230 + 140 * k, 358 + 35 * k) for k in range(4))
    + T(400, 580, 'the water runs over the surface', 's'))
put(ID, 'term.4', title('Water sinks in through tunnels') + rain(150, 700, 70) + ground(200, '#a9794a')
    + tube('M200,200 C190,300 230,380 200,520', 18, '#6b4a2a') + tube('M400,200 C420,320 380,400 420,520', 18, '#6b4a2a') + tube('M600,200 C590,300 620,380 580,520', 18, '#6b4a2a')
    + ''.join(arrow(x, 260, x - 4, 330) for x in (200, 400, 600)) + T(200, 570, 'root tunnel', 's') + T(400, 570, 'worm tunnel', 's') + T(600, 570, 'root tunnel', 's')
    + ''.join(thin(x, 200, x - 5, 160, '#3f8f3a', 5) for x in range(80, 760, 40)))
def cloud(x, y): return ''.join(circ(x + dx, y + dy, r, '#fdfdfd') for dx, dy, r in ((-60, 10, 40), (0, -10, 55), (65, 10, 42), (10, 25, 40)))
put(ID, 'term.8', title('Leaves send water vapour up') + cloud(400, 130) + rect(375, 340, 50, 200, '#8b5a2b', 6) + ground(540) + circ(400, 330, 100, '#3f8f3a') + circ(320, 380, 70, '#3f8f3a') + circ(480, 380, 70, '#3f8f3a')
    + ''.join(arrow(x, 270 + abs(x - 400) // 4, x + (x - 400) // 5, 215) for x in (330, 380, 430, 480)) + T(640, 250, 'water vapour', 's') + arrow(600, 240, 480, 230))
put(ID, 'expl.3', title('Two garden beds in the sun') + sun(400, 125, 40)
    + path('M60,330 L380,330 L380,540 L60,540Z', '#d9bf8a') + ''.join(thin(80 + 55 * k, 330, 110 + 55 * k, 400 + 25 * (k % 3), '#8a6a3a', 3) for k in range(5)) + T(220, 580, 'bare soil: dry and cracked', 's')
    + path('M420,330 L740,330 L740,540 L420,540Z', '#6b4a2a') + ''.join(thin(430 + 22 * k, 318 + 6 * (k % 2), 460 + 22 * k, 350, '#e8c26a', 5) for k in range(14)) + ''.join(drop(450 + 90 * k, 430 + 35 * (k % 2), .6) for k in range(4))
    + T(580, 580, 'straw cover: dark and damp', 's'))

def pole(x): return rect(x - 14, 150, 28, 400, '#8b5a2b', 4)
put(ES, 'term.11', title('A transformer on a pole') + ground(540) + pole(260) + pole(540) + rect(200, 200, 400, 20, BROWN, 4) + rect(320, 250, 160, 160, GREY, 14) + rect(340, 230, 120, 22, STEEL, 6)
    + ''.join(thin(x, 120, x, 230, INK, 5) for x in (360, 400, 440)) + ''.join(thin(x, 410, x, 500, INK, 5) for x in (360, 400, 440))
    + T(400, 105, 'high voltage in', 's') + T(400, 530, '230 V out to the lane', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w', encoding='utf-8').write(v)

"""Code-drawn diagrams for Science units: air around us L4, animal communication L4, animal learning L4, animal bodies L4,
animal life cycles L4, animal minds L4, birds L4, body plans L4, migration L4.
python3 app/build/drawings_py/l45_h40.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK, hopper, caterpillar

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PUR = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b59b6'
AIR, COM, LRN, BOD, LIF, MND, BRD, PLN, MIG = ('sci.air.air-around-us.L4', 'sci.animal-behaviour.animal-communication.L4', 'sci.animal-behaviour.animal-learning.L4',
    'sci.animals.animal-bodies.L4', 'sci.animals.animal-life-cycles.L4', 'sci.animals.animal-minds.L4', 'sci.animals.birds.L4', 'sci.animals.body-plans.L4',
    'sci.animal-behaviour.migration.L4')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{CREAM}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 8}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def rnd(seed):
    s = seed
    while True:
        s = (s * 1103515245 + 12345) % 2147483648
        yield s / 2147483648
def tick(x, y): return f'<path d="M{x-14},{y} L{x-4},{y+12} L{x+16},{y-14}" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y): return f'<path d="M{x-12},{y-12} L{x+12},{y+12} M{x+12},{y-12} L{x-12},{y+12}" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
def ground(y, f='#d9c590'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>'

# ---------------- AIR AROUND US ----------------
body = title('Counting squares') + rect(100, 110, 600, 350, '#fff', 4)
body += ''.join(thin(100 + i * 50, 110, 100 + i * 50, 460, '#c9d3e3', 2) for i in range(1, 12)) + ''.join(thin(100, 110 + j * 50, 700, 110 + j * 50, '#c9d3e3', 2) for j in range(1, 7))
body += rect(200, 160, 400, 250, SKY, 4) + ''.join(thin(200 + i * 50, 160, 200 + i * 50, 410, '#fff', 2) for i in range(1, 8)) + ''.join(thin(200, 160 + j * 50, 600, 160 + j * 50, '#fff', 2) for j in range(1, 5))
body += ''.join(T(225 + i * 50, 148, str(i + 1)) for i in range(8)) + ''.join(T(172, 192 + j * 50, str(j + 1)) for j in range(5))
put(AIR, 'term.3', body + T(400, 505, 'length: 8 squares', 's') + T(400, 545, 'width: 5 squares', 's'))

put(AIR, 'term.5', title('Air pumped out') + rect(235, 160, 330, 40, STEEL, 8) + rect(250, 195, 300, 280, '#eaf6fb', 24) + rect(220, 470, 360, 24, GREY, 6)
    + ''.join(dot(x, y, 7, BLUE) for x, y in ((330, 330), (430, 400), (480, 280), (360, 430)))
    + tube('M400,160 L400,100 L640,100 L640,330', 14, STEEL) + rect(590, 330, 100, 140, ORG, 10) + rect(615, 270, 50, 60, GREY, 6)
    + rect(600, 238, 80, 18, GREY, 8) + T(640, 520, 'pump', 's') + T(400, 540, 'almost no air inside', 's'))

def straw_scene(label):
    b = title(label) + '<polygon class="o" points="260,150 540,150 510,500 290,500" fill="#eaf6fb"/>'
    b += '<polygon points="269,250 531,250 510,500 290,500" fill="#f6a23c"/><polygon class="o n" points="260,150 540,150 510,500 290,500"/>'
    b += '<rect class="o" x="388" y="115" width="30" height="365" rx="4" fill="#fff" fill-opacity=".6"/><rect x="391" y="190" width="24" height="288" fill="#f6a23c"/>'
    return b + ''.join(arrow(x, 150, x, 232) for x in (300, 350, 470, 510)) + T(60, 140, 'air pushes down', 's', 'start') + T(405, 100, 'little air pushes here', 's')
put(AIR, 'term.6', straw_scene('Why juice climbs a straw'))
put(AIR, 'expl.4', straw_scene('Air pushes juice up the straw'))

dial = circ(400, 300, 190, '#fff') + circ(400, 300, 160, '#f3e6c4')
for a in range(-120, 121, 15):
    r1 = 160 - (14 if a % 30 == 0 else 7)
    dial += thin(400 + 160 * math.sin(math.radians(a)), 300 - 160 * math.cos(math.radians(a)), 400 + r1 * math.sin(math.radians(a)), 300 - r1 * math.cos(math.radians(a)), INK, 3)
put(AIR, 'term.7', rect(120, 40, 560, 540, '#d8b98a', 20) + dial + T(290, 345, 'rain', 't') + T(510, 345, 'fair', 't') + T(400, 410, 'air pressure', 's')
    + f'<polygon class="o" points="392,300 400,150 408,300" fill="{RED}"/>' + circ(400, 300, 16, GREY))

body = (title('Higher up, less air') + '<rect class="o" x="-10" y="520" width="270" height="100" fill="#4aa3df"/>' + path('M240,520 Q360,500 470,320 Q540,170 600,170 Q670,175 800,520Z', '#7ab648')
        + path('M200,520 L250,492 L360,492 L420,520Z', '#ecd9a0') + thin(600, 170, 600, 80, INK, 5) + poly([(600, 80), (660, 100), (600, 120)], RED) + dashed(60, 170, 590, 170, GREY, 3) + dashed(60, 520, 240, 520, GREY, 3)
        + arrow(60, 340, 60, 176) + arrow(60, 350, 60, 514) + T(150, 150, '2,200 metres', 's') + T(130, 500, '0 m', 's') + T(130, 565, 'sea level', 's') + T(300, 475, 'beach', 's'))
put(AIR, 'term.8', body)

def packet(x, y, puffed):
    shape = (path(f'M{x-60},{y} Q{x-80},{y-60} {x-30},{y-70} Q{x},{y-90} {x+30},{y-70} Q{x+80},{y-60} {x+60},{y} Q{x+80},{y+60} {x+30},{y+65} Q{x},{y+80} {x-30},{y+65} Q{x-80},{y+60} {x-60},{y}Z', ORG)
             if puffed else rect(x - 55, y - 25, 110, 50, ORG, 4))
    return shape + T(x, y + 8, 'chips', 's')
put(AIR, 'term.11', title('A packet that puffs up') + path('M-10,620 L-10,500 Q300,490 430,340 Q520,250 600,250 Q700,260 810,540 L810,620Z', '#7ab648')
    + packet(130, 475, False) + packet(600, 160, True) + T(130, 570, 'down low: flat', 's') + T(600, 330, 'up high: puffed', 's'))

def balls(x, y, w, h, n, seed, vec):
    b = rect(x, y, w, h, '#fff', 6); r = rnd(seed)
    for i in range(n):
        bx, by = x + 40 + next(r) * (w - 80), y + 40 + next(r) * (h - 80)
        if vec:
            a = next(r) * 6.28
            b += arrow(f'{bx + 13 * math.cos(a):.0f}', f'{by + 13 * math.sin(a):.0f}', f'{bx + 40 * math.cos(a):.0f}', f'{by + 40 * math.sin(a):.0f}')
        b += circ(f'{bx:.0f}', f'{by:.0f}', 10, (RED, BLUE, GREEN, YEL, PUR, ORG)[i % 6])
    return b
put(AIR, 'term.12', title('Air is a crowd of tiny moving bits') + balls(130, 100, 540, 440, 14, 7, True))
def push(x, y, w, h, ln):
    return ''.join(arrow(x + w + 2, y + h * k, x + w + 2 + ln, y + h * k) for k in (.3, .7)) + ''.join(arrow(x + w * k, y - 2, x + w * k, y - 2 - ln) for k in (.3, .7))
put(AIR, 'expl.7', title('More bits, more push') + balls(60, 190, 260, 250, 5, 3, False) + push(60, 190, 260, 250, 25) + T(190, 500, 'a few bits', 's') + T(190, 535, 'small push', 's')
    + balls(450, 190, 260, 250, 22, 5, False) + push(450, 190, 260, 250, 55) + T(580, 500, 'many bits', 's') + T(580, 535, 'big push', 's'))

def siphon(ttl):
    return (title(ttl) + ground(540) + rect(100, 220, 220, 160, '#fff', 6) + rect(104, 260, 212, 116, BLUE, 4) + ''.join(thin(x, 380, x, 540, INK, 8) for x in (115, 305)) + rect(350, 470, 110, 70, '#d8b98a', 8)
            + tube('M210,340 L210,150 L405,150 L405,490', 18, SKY) + rect(354, 520, 102, 20, BLUE, 4) + arrow(445, 250, 445, 330) + arrow(445, 340, 445, 420) + T(590, 300, 'water runs down', 's') + T(590, 332, 'the long side', 's'))
put(AIR, 'term.13', siphon('A siphon'))
put(AIR, 'expl.8', siphon('A siphon moves water over the rim'))

put(AIR, 'expl.0', title('Air pushes from every side') + rect(280, 280, 240, 40, YEL, 6) + T(400, 307, 'card', 's')
    + arrow(400, 110, 400, 270) + arrow(400, 490, 400, 330) + arrow(90, 300, 270, 300) + arrow(710, 300, 530, 300) + T(400, 560, 'all the same length', 's'))

put(AIR, 'expl.3', title('The card stays on') + rect(300, 110, 200, 270, '#eaf6fb', 8) + rect(304, 150, 192, 226, BLUE, 4) + rect(280, 380, 240, 14, YEL, 3)
    + arrow(400, 560, 400, 405) + T(250, 480, 'air pushes up', 's', 'end') + arrow(400, 240, 400, 285) + T(640, 270, 'weight of water', 's') + T(640, 300, '(small)', 's'))

r = rnd(11)
body = '<rect x="0" y="90" width="800" height="510" fill="#e7f4fb"/>'
for y in range(110, 580, 26):
    body += ''.join(dot(f'{20 + next(r) * 760:.0f}', y + int(next(r) * 14), 5, BLUE) for _ in range(max(1, int(26 * ((y - 80) / 500) ** 2.4))))
body += path('M60,560 L400,130 L740,560Z', '#8b8b94') + poly([(400, 130), (360, 190), (400, 175), (440, 190)], '#fff')
for y, s in ((560, 'sea level'), (345, 'halfway up'), (120, 'the top')): body += dashed(20, y, 780, y, INK, 2) + T(120, y - 8, s, 's')
put(AIR, 'expl.5', title('Air thins out up a mountain') + body + T(400, 590, 'fewer bits of air the higher you go', 's'))

def column(x, top, lvl, col): return rect(x, top, 40, 510 - top, '#fff', 4) + f'<rect x="{x + 3}" y="{lvl}" width="34" height="{510 - lvl}" fill="{col}"/>'
put(AIR, 'expl.6', title('Two liquids, one push of air') + column(210, 70, 110, BLUE) + rect(130, 490, 200, 70, '#e6eef3', 8) + f'<rect x="134" y="510" width="192" height="46" fill="{BLUE}"/>'
    + column(550, 400, 479, '#aeb4c0') + rect(470, 490, 200, 70, '#e6eef3', 8) + f'<rect x="474" y="510" width="192" height="46" fill="#aeb4c0"/>'
    + ''.join(arrow(x, 440, x, 502) for x in (150, 310, 490, 650)) + arrow(285, 300, 285, 120) + arrow(285, 330, 285, 500) + T(285, 320, '10 m', 's') + arrow(620, 450, 620, 480) + T(700, 465, '76 cm', 's') + T(130, 150, 'water', 's') + T(570, 380, 'mercury', 's'))

# ---------------- BODY PLANS ----------------
body = title('A sea anemone from above')
for k in range(16): body += el(400 + 150 * math.cos(math.radians(k * 22.5)), 300 + 150 * math.sin(math.radians(k * 22.5)), 70, 20, PINK if k % 2 else '#f0879f', k * 22.5)
put(PLN, 'term.2', body + circ(400, 300, 70, RED) + el(400, 300, 28, 18, '#6a1f1a') + T(400, 306, 'mouth', 's').replace('class="s"', 'class="s" fill="#fff"') + T(640, 150, 'tentacles', 's'))

fish = (path('M-120,0 Q-60,-70 50,-50 Q110,-30 130,0 Q110,30 50,50 Q-60,70 -120,0Z', ORG) + poly([(120, 0), (190, -60), (180, 0), (190, 60)], RED) + poly([(-10, -50), (30, -100), (60, -50)], RED) + circ(-78, -14, 14, '#fff') + dot(-82, -14, 6))
put(PLN, 'term.4', title('Eyes and mouth at the front') + f'<g transform="translate(330 320) scale(1.3)">{fish}</g>'
    + f'<ellipse cx="190" cy="305" rx="70" ry="60" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="10 8"/>' + T(190, 450, 'front end', 's') + arrow(560, 520, 360, 520) + T(620, 560, 'swims this way', 's'))

def sponge(cut):
    b = rect(130, 520, 540, 60, '#bba37a', 10) + path('M300,520 Q270,420 300,300 Q310,230 330,200 L470,200 Q490,230 500,300 Q530,420 500,520Z', '#e8a23c')
    if cut:
        return (b + path('M345,520 Q330,420 350,300 Q355,240 365,205 L435,205 Q445,240 450,300 Q470,420 455,520Z', '#fbe2a8')
                + ''.join(circ(x, y, 7, '#fff6e0') for x, y in ((312, 300), (300, 380), (305, 450), (488, 300), (498, 380), (492, 450))) + T(400, 380, 'inside space', 's'))
    return b + el(400, 200, 70, 14, '#6a3a1a') + ''.join(dot(x, y, 6, '#8a5a1a') for x, y in ((305, 330), (298, 410), (500, 330), (503, 410)))
put(PLN, 'term.8', title('A sponge moves water through') + sponge(False) + ''.join(arrow(210, y, 292, y) + arrow(590, y, 508, y) for y in (330, 420)) + arrow(400, 185, 400, 112) + T(400, 98, 'water out', 's') + T(190, 320, 'water in', 's') + T(610, 320, 'water in', 's'))
put(PLN, 'expl.7', title('Inside a sponge') + sponge(True) + ''.join(arrow(200, y, 288, y) + arrow(600, y, 512, y) for y in (300, 380, 450)) + arrow(400, 185, 400, 112) + T(400, 98, 'water out', 's')
    + T(150, 240, 'in through', 's') + T(150, 268, 'small holes', 's') + T(650, 240, 'in through', 's') + T(650, 268, 'small holes', 's'))

def clip_bands(cid, shapes, x0, x1, y0, y1):
    w = (x1 - x0) / 5
    st = ''.join(f'<rect x="{x0 + i * w:.0f}" y="{y0}" width="{w + 1:.0f}" height="{y1 - y0}" fill="{c}"/>' for i, c in enumerate((RED, ORG, YEL, GREEN, BLUE)))
    return f'<clipPath id="{cid}">{shapes}</clipPath><g clip-path="url(#{cid})">{st}</g>'
def fly(x, y, cid):
    return g(el(60, -30, 120, 30, '#dcecf5', -20) + ''.join(line([(60 + k * 30, 30), (60 + k * 30 - 20, 72), (60 + k * 30 - 40, 82)]) for k in (-1, 0, 1))
             + clip_bands(cid, '<ellipse cx="170" cy="0" rx="75" ry="42"/><ellipse cx="62" cy="0" rx="50" ry="40"/><circle cx="-14" cy="0" r="32"/>', -46, 245, -45, 45)
             + '<ellipse class="o n" cx="170" cy="0" rx="75" ry="42"/><ellipse class="o n" cx="62" cy="0" rx="50" ry="40"/><circle class="o n" cx="-14" cy="0" r="32"/>' + dot(-24, -8, 6), x, y, .9)
def mouse(x, y, cid):
    return g(line([(110, 10), (190, 20), (230, -20)], 7) + el(-120, -34, 16, 20, PINK) + clip_bands(cid, '<ellipse cx="0" cy="0" rx="110" ry="50"/><ellipse cx="-125" cy="5" rx="45" ry="32"/>', -170, 110, -50, 50)
             + '<ellipse class="o n" cx="0" cy="0" rx="110" ry="50"/><ellipse class="o n" cx="-125" cy="5" rx="45" ry="32"/>' + dot(-150, -2, 5) + circ(-170, 12, 7, '#e88'), x, y, .9)
def blocks(y): return ''.join(rect(250 + i * 60, y, 56, 34, c, 4) for i, c in enumerate((RED, ORG, YEL, GREEN, BLUE))) + T(215, y + 25, 'head', 's', 'end') + T(560, y + 25, 'tail', 's', 'start')
put(PLN, 'term.12', title('Same order, head to tail') + fly(220, 180, 'cf') + T(250, 290, 'head', 's') + T(480, 290, 'tail', 's') + mouse(400, 440, 'cm') + T(280, 530, 'head', 's') + T(600, 530, 'tail', 's'))
put(PLN, 'expl.9', title('One set of coloured blocks') + fly(290, 135, 'cf') + blocks(195) + mouse(420, 340, 'cm') + blocks(430) + T(400, 520, 'colours in the same order in both', 's'))

# ---------------- BIRDS ----------------
put(BRD, 'term.1', title('A beak works like scissors') + tube('M130,420 L320,300 L720,140', 22, STEEL) + tube('M130,180 L320,300 L720,460', 22, GREY) + circ(320, 300, 14, RED)
    + circ(112, 432, 38, CREAM) + circ(112, 168, 38, CREAM) + arrow(330, 215, 322, 285) + T(330, 195, 'hinge', 's') + arrow(400, 420, 400, 350) + T(400, 450, 'near hinge: strong', 's')
    + arrow(690, 540, 700, 480) + T(640, 570, 'tips: wide, fast', 's'))

# ---------------- MIGRATION ----------------
ax = math.radians(23.5)
def axis_pt(d): return (450 - d * math.sin(ax), 300 - d * math.cos(ax))
def lat_line(lat, col):
    c = axis_pt(150 * math.sin(math.radians(lat))); h = 150 * math.cos(math.radians(lat))
    return thin(c[0] - h * math.cos(ax), c[1] + h * math.sin(ax), c[0] + h * math.cos(ax), c[1] - h * math.sin(ax), col, 8)
p0, p1 = axis_pt(-190), axis_pt(190)
put(MIG, 'expl.1', title('Tilted towards the lamp') + '<clipPath id="gl"><circle cx="450" cy="300" r="150"/></clipPath>' + circ(450, 300, 150, '#6fb7e8')
    + '<g clip-path="url(#gl)"><rect x="450" y="140" width="200" height="320" fill="#1f2440" fill-opacity=".55"/></g><circle class="o n" cx="450" cy="300" r="150"/>'
    + thin(p0[0], p0[1], p1[0], p1[1], INK, 4) + lat_line(0, YEL) + lat_line(70, ORG)
    + ''.join(thin(130 + math.cos(a) * 52, 300 + math.sin(a) * 52, 130 + math.cos(a) * 75, 300 + math.sin(a) * 75, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)]) + circ(130, 300, 40, '#ffd84a')
    + arrow(210, 300, 285, 300) + T(130, 380, 'lamp', 's') + T(560, 120, 'north pole leans', 's', 'start') + T(560, 148, 'toward the lamp', 's', 'start')
    + T(450, 525, 'orange ring: always in light as Earth spins', 's') + T(450, 560, 'yellow ring: half in light, half in dark', 's'))

body = title('Two hills that no longer line up')
for oy, lab, o1, o2 in ((70, 'Before', 330, 370), (320, 'Now', 270, 400)):
    body += thin(80, oy + 180, 740, oy + 180, INK, 3) + T(60, oy + 30, lab, 't', 'start')
    body += wl([(x, oy + 180 - 110 * math.exp(-((x - o1) / 60) ** 2)) for x in range(80, 741, 8)], GREEN, 7) + wl([(x, oy + 180 - 110 * math.exp(-((x - o2) / 60) ** 2)) for x in range(80, 741, 8)], ORG, 7)
    body += ''.join(T(190 + i * 170, oy + 210, m, 's') for i, m in enumerate(('Apr', 'May', 'Jun', 'Jul')))
put(MIG, 'expl.8', body + T(270, 105, 'insects', 's') + T(610, 105, 'hungry chicks', 's') + T(270, 355, 'insects', 's') + T(620, 355, 'hungry chicks', 's'))

# ---------------- LIFE CYCLES ----------------
mouse_icon = g(el(0, 0, 40, 24, '#a89078') + el(-38, 2, 20, 16, '#a89078') + circ(-52, -14, 10, PINK) + dot(-56, 0, 3) + line([(40, 4), (75, 0), (92, -26)], 3), 300, 215, 1)
elephant = g(''.join(rect(a, 40, 30, 70, GREY, 6) for a in (-90, -50, 30, 70)) + el(0, 0, 105, 70, STEEL) + circ(-115, -20, 50, STEEL) + el(-100, -10, 28, 42, '#b0b5c0', 10)
             + path('M-150,0 Q-190,40 -170,100 Q-160,115 -148,95 Q-155,50 -135,25Z', STEEL) + dot(-132, -34, 5) + line([(105, -20), (125, 30)], 4), 700, 415, .45)
put(LIF, 'term.0', title('How long a life lasts') + rect(170, 190, 12, 50, RED, 3) + rect(170, 400, 430, 60, BLUE, 3) + mouse_icon + elephant + T(170, 160, 'mouse: about 2 years', 's', 'start')
    + T(170, 370, 'elephant: about 70 years', 's', 'start') + thin(170, 500, 600, 500, INK, 3) + T(170, 535, '0', 's') + T(600, 535, '70 years', 's', 'end'))

def egg(x, y): return el(x, y, 20, 28, '#fff1c9', 15)
butterfly = g(el(-32, -18, 36, 26, ORG, -20) + el(32, -18, 36, 26, ORG, 20) + el(-26, 20, 26, 20, YEL, 20) + el(26, 20, 26, 20, YEL, -20) + el(0, 0, 8, 36, '#3a2a1a') + line([(-3, -34), (-14, -56)], 3) + line([(3, -34), (14, -56)], 3), 670, 190, 1)
pupa = line([(490, 130), (490, 160)], 4) + el(490, 195, 20, 38, BROWN) + line([(476, 185), (504, 185)], 2) + line([(476, 205), (504, 205)], 2)
body = title('Two ways to grow up') + T(40, 100, 'Complete change', 't', 'start') + T(40, 350, 'Incomplete change', 't', 'start')
body += egg(120, 190) + caterpillar(300, 190, .45) + pupa + butterfly + egg(120, 440) + g(hopper('none', '#8bc34a'), 310, 430, .3) + g(hopper('buds', '#8bc34a'), 490, 430, .42) + g(hopper('full', '#8bc34a'), 670, 430, .46)
body += ''.join(T(x, 275, s, 's') for x, s in zip((120, 300, 490, 670), ('egg', 'caterpillar', 'pupa', 'butterfly'))) + ''.join(T(x, 525, s, 's') for x, s in zip((120, 310, 490, 670), ('egg', 'small, no wings', 'bigger, wing buds', 'adult, winged')))
body += ''.join(arrow(a, 190, b, 190) for a, b in ((150, 195), (390, 440), (525, 595))) + ''.join(arrow(a, 440, b, 440) for a, b in ((150, 250), (365, 420), (560, 600)))
put(LIF, 'expl.3', body)

# ---------------- ANIMAL MINDS ----------------
def dots_card(x, y, w, h, pts): return rect(x, y, w, h, '#fff', 12) + ''.join(dot(x + w * px, y + h * py, 14, RED) for px, py in pts)
P = {3: [(.3, .25), (.5, .5), (.7, .75)], 4: [(.3, .3), (.7, .3), (.3, .7), (.7, .7)], 5: [(.3, .25), (.7, .25), (.5, .5), (.3, .75), (.7, .75)],
     8: [(.3, .15 + .23 * i) for i in range(4)] + [(.7, .15 + .23 * i) for i in range(4)], 9: [(.2 + .3 * i, .2 + .3 * j) for i in range(3) for j in range(3)]}
put(MND, 'term.3', title('Which card has more dots?') + dots_card(140, 130, 220, 300, P[3]) + dots_card(440, 130, 220, 300, P[5]) + T(250, 490, 'three', 's') + T(550, 490, 'five', 's'))
put(MND, 'expl.2', title('Easy to tell, hard to tell') + dots_card(40, 120, 150, 230, P[4]) + dots_card(210, 120, 150, 230, P[8]) + T(200, 400, 'easy', 't') + dots_card(440, 120, 150, 230, P[8]) + dots_card(610, 120, 150, 230, P[9]) + T(600, 400, 'hard', 't')
    + T(400, 520, 'the closer the numbers, the harder', 's'))

def beans(x, y, n):
    per = 6 if n > 6 else 3
    return path(f'M{x-125},{y} L{x+125},{y} Q{x+115},{y+100} {x},{y+100} Q{x-115},{y+100} {x-125},{y}Z', '#b5651d') + ''.join(
        el(x - 85 + (i % per) * (170 / (per - 1)), y - 8 - (i // per) * 20, 15, 9, '#6b3a1a' if i % 2 else '#8a4b22', 20 if i % 2 else -20) for i in range(n))
put(MND, 'term.4', title('Two bowls of beans') + beans(220, 340, 6) + beans(580, 340, 12) + T(220, 480, 'fewer', 's') + T(580, 480, 'more', 's'))

put(MND, 'expl.1', title('Seeing three and three') + rect(250, 130, 300, 300, '#fff', 40) + ''.join(dot(x, y, 24, INK) for x in (330, 470) for y in (210, 280, 350))
    + ''.join(f'<rect x="{x-45}" y="170" width="90" height="220" rx="45" fill="none" stroke="{c}" stroke-width="7"/>' for x, c in ((330, RED), (470, BLUE))) + T(400, 490, 'two groups of three', 's'))

def battery(x, y, c): return rect(x, y, 56, 90, c, 8) + rect(x + 18, y - 12, 20, 14, GREY, 3) + rect(x, y + 22, 56, 14, YEL, 0)
put(MND, 'expl.9', title('One for one, without counting') + ''.join(dashed(118 + i * 95, 230, 118 + i * 95, 330, GREY, 3) + battery(90 + i * 95, 140, GREEN) + battery(90 + i * 95, 340, BLUE) for i in range(7)) + T(400, 520, 'each one has a partner', 's'))

def bee(x, y, s=1):
    return g(el(-6, -26, 26, 14, '#dcecf5', -30) + el(14, -26, 26, 14, '#dcecf5', 20) + el(0, 0, 40, 24, YEL) + ''.join(f'<rect x="{k}" y="-22" width="9" height="44" fill="#3a2a1a"/>' for k in (-14, 4, 20))
             + el(0, 0, 40, 24, 'none') + circ(-46, 0, 16, '#3a2a1a') + dot(-52, -4, 4, '#fff') + line([(-50, -14), (-64, -30)], 3), x, y, s)
body = title('Counting stripes in a tunnel') + rect(50, 170, 700, 240, '#fbe9c0', 10)
for i, x in enumerate((190, 300, 410, 520)): body += rect(x, 175, 24, 230, '#2e4a8a', 2) + T(x + 12, 160, str(i + 1), 's')
put(MND, 'expl.4', body + el(465, 392, 30, 10, '#ffd84a') + path('M440,392 Q465,420 490,392Z', '#c9ced8') + T(465, 450, 'sugar', 's') + bee(110, 290, 1.1) + arrow(150, 290, 185, 290) + T(400, 520, 'the sugar is after the third stripe', 's'))

pts = ((470, 300), (550, 240), (620, 310), (540, 370))
put(MND, 'expl.8', title('A tiny head, a tiny network') + circ(180, 250, 80, '#3a2a1a') + el(130, 240, 34, 44, '#8b6b3a', -10) + el(230, 240, 34, 44, '#8b6b3a', 10) + line([(150, 175), (110, 110)], 4) + line([(210, 175), (250, 110)], 4)
    + T(180, 380, 'bee head', 's') + el(180, 450, 70, 28, '#f3eede') + T(180, 520, 'rice grain', 's')
    + ''.join(thin(*pts[a], *pts[b], INK, 4) for a, b in ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2))) + ''.join(circ(px, py, 16, PINK) for px, py in pts) + T(555, 440, 'nerve cells', 's') + T(555, 190, 'joined together', 's'))

chick = g(el(0, 0, 36, 28, YEL) + circ(34, -26, 20, YEL) + poly([(52, -26), (68, -20), (52, -14)], ORG) + dot(40, -32, 4) + line([(-6, 26), (-6, 46)], 4) + line([(10, 26), (10, 46)], 4), 120, 400, 1.6)
def pile(x, y, rows): return ''.join(circ(x + (j - (n - 1) / 2) * 38, y - i * 34, 18, RED if (i + j) % 2 else ORG) for i, n in enumerate(rows) for j in range(n))
put(MND, 'term.0', title('A chick looks at two piles') + ground(450) + chick + pile(390, 520, (3, 2)) + pile(620, 520, (6, 5, 4, 3, 2, 1)) + T(390, 575, 'small pile', 's') + T(620, 585, 'big pile', 's'))

# ---------------- ANIMAL LEARNING ----------------
def axes(x0, y0, w, h): return thin(x0, y0, x0, y0 + h, INK, 4) + thin(x0, y0 + h, x0 + w, y0 + h, INK, 4) + T(x0 + w / 2, y0 + h + 40, 'time', 's') + T(x0 + 10, y0 - 12, 'response', 's', 'start')
def fall(x0, top, span, w=300): return [(x0 + i, top + span * (1 - math.exp(-3 * i / w))) for i in range(0, w + 1, 6)]
put(LRN, 'expl.2', title('Tired, or just used to it?') + axes(60, 160, 300, 280) + axes(440, 160, 300, 280) + wl(fall(60, 170, 250), RED, 7) + wl(fall(60, 182, 240), BLUE, 7)
    + T(210, 112, 'tiredness', 't') + T(210, 530, 'all sounds fall', 's') + T(590, 112, 'habituation', 't') + T(590, 530, 'only the old sound falls', 's')
    + wl(fall(440, 170, 250)[:38], RED, 7) + wl([(660, 410), (660, 185)], BLUE, 7) + wl([(660 + i, 185 + 215 * (1 - math.exp(-3 * i / 300))) for i in range(0, 81, 6)], BLUE, 7)
    + T(520, 215, 'old sound', 's', 'start') + T(670, 165, 'new sound', 's'))

slug = el(0, 0, 80, 26, '#7b4ea3') + el(-10, -14, 60, 12, '#a77ccf') + circ(-80, -6, 18, '#7b4ea3') + line([(-86, -22), (-96, -44)], 4) + line([(-76, -22), (-70, -46)], 4) + path('M-40,-26 Q-20,-70 0,-26Z', '#e8793b')
put(LRN, 'expl.10', title('Spread it out, remember longer') + thin(90, 130, 90, 480, INK, 4) + thin(90, 480, 520, 480, INK, 4) + T(90, 110, 'remembered for longer', 's', 'start')
    + rect(140, 380, 130, 100, ORG, 4) + rect(340, 200, 130, 280, GREEN, 4) + T(205, 515, 'all at once', 's') + T(405, 515, 'spread out', 's') + g(slug, 650, 360, 1.2) + T(650, 440, 'sea slug', 's'))

# ---------------- ANIMAL COMMUNICATION ----------------
body = title('Four ways to send a message') + rect(40, 100, 720, 440, '#fff', 8) + ''.join(thin(170 + i * 148, 100, 170 + i * 148, 540, '#c9d3e3', 2) for i in range(4)) + ''.join(thin(40, 100 + j * 88, 760, 100 + j * 88, '#c9d3e3', 2) for j in range(1, 5))
for i, (a, b) in enumerate((('Works in', 'the dark'), ('Goes round', 'corners'), ('Lasts after', 'sender goes'), ('Fast', ''))): body += T(244 + i * 148, 135 if b else 150, a, 's') + (T(244 + i * 148, 162, b, 's') if b else '')
for j, (nm, vals) in enumerate((('smell', (1, 1, 1, 0)), ('sight', (0, 0, 0, 1)), ('sound', (1, 1, 0, 1)), ('touch', (1, 0, 0, 1)))):
    body += T(105, 240 + j * 88, nm, 't') + ''.join(tick(244 + i * 148, 232 + j * 88) if v else cross(244 + i * 148, 232 + j * 88) for i, v in enumerate(vals))
put(COM, 'expl.7', body.replace('class="s"', 'class="s" style="font-size:19px"', 8))

# ---------------- ANIMAL BODIES ----------------
body = title('Two eyes, two separate paths') + circ(400, 125, 20, '#e8e8f2') + T(400, 175, 'simple light-sensing cells', 's') + arrow(350, 150, 225, 260) + arrow(450, 150, 575, 260)
body += T(205, 205, 'separate', 's') + T(205, 233, 'paths', 's') + T(595, 205, 'separate', 's') + T(595, 233, 'paths', 's')
for x, nm in ((200, 'octopus eye'), (600, 'human eye')):
    body += circ(x, 400, 100, '#fff') + f'<path d="M{x-80},340 A100,100 0 0 0 {x-80},460" fill="none" stroke="{RED}" stroke-width="10"/>' + el(x + 50, 400, 22, 52, '#bfe3f5') + el(x + 94, 400, 8, 24, INK) + T(x, 545, nm, 's')
put(BOD, 'term.14', body)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

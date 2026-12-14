"""Code-drawn diagrams for Science units: food chains, cycles and decomposers, circuits, safety, populations, day and night and more (Level 4).
python3 app/build/drawings_py/l45_h142.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, STEEL = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#c9ced8'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def TW(x, y, s, c='s'): return T(x, y, s, c).replace(f'class="{c}"', f'class="{c}" style="fill:#fff;stroke:none"')
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def box(x, y, w, h, s, f='#fff'): return rect(x, y, w, h, f, 14) + T(x + w / 2, y + h / 2 + 7, s, 's')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def tarrow(x1, y1, x2, y2, col, w=16):
    a = math.atan2(y2 - y1, x2 - x1); L = math.hypot(x2 - x1, y2 - y1) - 2 * w
    ex, ey = x1 + math.cos(a) * L, y1 + math.sin(a) * L; nx, ny = -math.sin(a) * w / 2, math.cos(a) * w / 2
    pts = [(x1 + nx, y1 + ny), (ex + nx, ey + ny), (ex + 2 * nx, ey + 2 * ny), (x2, y2), (ex - 2 * nx, ey - 2 * ny), (ex - nx, ey - ny), (x1 - nx, y1 - ny)]
    return poly(pts, col)
def tag(x, y, s, f='#fff'):
    w = 11 * len(s) + 20
    return rect(x - w / 2, y - 20, w, 36, f, 10) + T(x, y + 6, s, 's')
def hoppy(x, y, s=.3): return sc(hopper_body(), x, y, s)
def hopper_body():
    from insects_l3 import hopper
    return hopper()
def leafy(x, y, s=1): return sc(el(0, 0, 40, 18, '#5fae4a', -25) + thin(-32, 12, 30, -14, INK, 3), x, y, s)
def rice(x, y, s=1):
    b = ''
    for dx, a in ((-16, -12), (0, 0), (16, 12)):
        b += f'<path class="o n" d="M{dx*.4},0 Q{dx},-40 {dx*1.6},-80" style="stroke:#3b8a2c;stroke-width:5"/>' + el(dx * 1.6, -88, 5, 12, '#f2d05a', a)
    return sc(b, x, y, s)
def frog(x, y, s=1): return sc(el(0, 0, 36, 24, '#6fbf4a') + circ(-14, -22, 10, '#6fbf4a') + circ(14, -22, 10, '#6fbf4a') + dot(-14, -23, 4) + dot(14, -23, 4), x, y, s)
def snake(x, y, s=1): return sc(f'<path class="o n" d="M-50,10 q25,-40 50,0 t50,0" style="stroke:#8a6d2a;stroke-width:16"/>' + circ(58, 6, 12, '#8a6d2a') + dot(62, 2, 3, '#fff'), x, y, s)
def goat(x, y, s=1):
    b = ''.join(thin(dx, 18, dx, 52, INK, 6) for dx in (-30, -14, 14, 30)) + el(0, 0, 44, 24, '#d9c7a6') + el(52, -22, 18, 14, '#d9c7a6', -20)
    b += thin(52, -34, 44, -52, INK, 4) + thin(58, -34, 60, -52, INK, 4) + dot(56, -24, 3) + thin(-44, -6, -56, -18, INK, 4)
    return sc(b, x, y, s)
def mushroom(x, y, s=1): return sc(rect(-8, 0, 16, 34, '#f1e6d0', 4) + f'<path class="o" d="M-34,2 Q0,-50 34,2Z" fill="#d9704a"/>' + dot(-10, -12, 4, '#fff') + dot(10, -8, 4, '#fff'), x, y, s)
def arr(pts, col=INK, w=5):
    return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#a)"/>'
def pyr(cx, ybot, h, widths, cols):
    return ''.join(rect(cx - w / 2, ybot - (i + 1) * h, w, h, cols[i], 4) for i, w in enumerate(widths))
LV = ['#7ab648', '#f6c744', '#4aa3df', '#e8593b']
def legend4(y, names=('grass', 'grasshopper', 'frog', 'snake')):
    return ''.join(circ(130 + k * 170, y, 12, LV[k]) + T(150 + k * 170, y + 7, n, 's', 'start') for k, n in enumerate(names))

# ---------- food chains ----------
FC = 'sci.ecology.food-chains.L4'
b = title('Each step up is a new level')
for k, nm in enumerate(('rice plant', 'grasshopper', 'frog', 'snake')):
    x, h = 80 + k * 170, 70 + k * 70
    b += rect(x, 540 - h, 160, h, ['#cfe8a8', '#ffe9a8', '#bfe3f5', '#f8c2b4'][k], 4) + T(x + 80, 540 - h + 36, f'level {k+1}', 's')
    icon = rice(x + 80, 470 - h, .7) if k == 0 else hoppy(x + 80, 490 - h, .32) if k == 1 else frog(x + 80, 490 - h, .9) if k == 2 else snake(x + 80, 490 - h, .9)
    b += icon + T(x + 80, 574, nm, 's')
    if k < 3: b += arrow(x + 128, 540 - h - 50, x + 178, 540 - h - 96)
put(FC, 'expl.0', b)

def panel(x, widths, name):
    return pyr(x, 470, 70, widths, LV) + T(x, 520, name, 't')
put(FC, 'expl.5', title('One grass field, three pyramids') + panel(140, [210, 150, 80, 30], 'numbers') + panel(400, [210, 170, 110, 60], 'biomass') + panel(660, [220, 150, 90, 40], 'energy')
    + legend4(570))
put(FC, 'expl.6', title('Two pyramids that look different')
    + pyr(200, 470, 76, [40, 230, 130, 30], ['#5a9a3a', '#f6c744', '#4aa3df', '#e8593b']) + T(200, 515, 'banyan numbers', 's') + T(200, 550, 'narrow in the middle', 's')
    + pyr(600, 470, 76, [40, 130, 210, 270], ['#7ab648', '#f6c744', '#4aa3df', '#e8593b']) + T(600, 515, 'open sea biomass', 's') + T(600, 550, 'tiny algae at the thin base', 's')
    + T(335, 440, 'banyan', 's', 'start') + T(335, 345, 'fig wasps', 's', 'start') + T(335, 285, 'birds', 's', 'start')
    + T(625, 440, 'algae', 's', 'start') + T(450, 195, 'big fish', 's', 'end'))
put(FC, 'expl.9', title('Atoms go round. Energy goes through.') + sun(90, 140, 34) + tarrow(140, 140, 600, 140, '#ffb199', 14) + T(370, 112, 'energy from the Sun', 's') + T(690, 150, 'heat to space', 's')
    + box(310, 230, 180, 56, 'air', '#dff1f7') + box(560, 350, 150, 56, 'leaf', '#d8f0c8') + box(310, 470, 180, 56, 'deer', '#fde5c8') + box(90, 350, 150, 56, 'soil', '#e6c98a')
    + arrow(470, 290, 580, 345) + arrow(600, 410, 470, 480) + arrow(320, 520, 200, 415).replace('x2="200" y2="415"', 'x2="190" y2="418"') + arrow(160, 345, 320, 290)
    + T(400, 395, 'atoms', 's') + T(400, 421, 'go round', 's'))
OF = lambda x, y, s, f: box(x, y, 170, 52, s, f)
put(FC, 'expl.10', title('Who controls the web?')
    + OF(100, 170, 'hunters', '#f8c2b4') + OF(100, 290, 'grazers', '#ffe9a8') + OF(100, 410, 'plants', '#cfe8a8') + tarrow(60, 470, 60, 170, GREEN) + T(185, 540, 'from the plants up', 's')
    + OF(530, 170, 'hunters', '#f8c2b4') + OF(530, 290, 'grazers', '#ffe9a8') + OF(530, 410, 'plants', '#cfe8a8') + tarrow(750, 170, 750, 470, RED) + T(615, 540, 'from the hunters down', 's')
    + T(185, 120, 'first view', 't') + T(615, 120, 'second view', 't'))
put(FC, 'expl.1', title('Most of the sunlight never becomes grain') + sun(400, 125, 34)
    + arr([(330, 185), (330, 300)], '#f2a516', 5) + arr([(400, 185), (400, 300)], '#f2a516', 5) + arr([(470, 185), (470, 300)], '#f2a516', 5)
    + arr([(300, 175), (240, 300)], '#f2a516', 5) + arr([(500, 175), (560, 300)], '#f2a516', 5)
    + arr([(240, 300), (150, 220)], GREY, 5) + arr([(560, 300), (650, 220)], GREY, 5) + T(110, 190, 'bounced', 's') + T(690, 190, 'away', 's')
    + ground(430, '#8a6d4a') + ''.join(rice(100 + k * 85, 430, .9) for k in range(8))
    + T(400, 500, 'most turns to heat', 's') + T(400, 540, 'only a thin share ends up in the grains', 's'))

# ---------- cycles and decomposers ----------
CD = 'sci.ecology.cycles-and-decomposers.L4'
def beaker(x, y, liquid, h=190):
    return f'<path class="o" d="M{x-60},{y} L{x-52},{y+h} Q{x},{y+h+14} {x+52},{y+h} L{x+60},{y}" fill="#eef7fb"/><path d="M{x-56},{y+50} L{x-52},{y+h-4} Q{x},{y+h+8} {x+52},{y+h-4} L{x+56},{y+50}Z" fill="{liquid}" stroke="{INK}" stroke-width="3"/>'
bub = lambda x, y: ''.join(circ(x + dx, y - dy, r, '#fff') for dx, dy, r in ((0, 0, 8), (14, 40, 6), (-12, 80, 7)))
put(CD, 'term.5', title('Limewater and carbon dioxide') + beaker(230, 200, '#d6edf7') + T(230, 450, 'clear limewater', 's') + beaker(570, 200, '#f4f1ea') + bub(570, 380)
    + T(570, 450, 'milky after carbon dioxide', 's') + arrow(340, 300, 450, 300))
put(CD, 'term.6', title('Roots take up nutrients') + ground(300, '#7a5a3a') + rice(400, 300, 1.3) + ''.join(wl([(400, 300), (400 + d * .4, 360), (400 + d, 420 + (abs(d) % 40))], '#e8d9b8', 5) for d in (-160, -90, 90, 160)) + ''.join(wl([(400, 300), (400, 400), (400 + d, 470)], '#e8d9b8', 5) for d in (-30, 40))
    + ''.join(circ(x, y, 9, '#ffd84a') for x, y in ((240, 430), (310, 480), (490, 480), (560, 430), (370, 510), (430, 530), (200, 350), (600, 350)))
    + T(400, 585, 'nutrients in the soil', 's'))
put(CD, 'expl.2', title('A rotting log gives back') + ground(420, '#6e4f33') + rect(240, 300, 320, 110, '#9a6a3a', 40) + circ(240, 355, 28, '#caa06a') + circ(240, 355, 12, '#9a6a3a') + mushroom(450, 300, .6)
    + tarrow(400, 285, 400, 120, '#9fd0e8', 22) + T(400, 100, 'carbon dioxide into the air', 's') + tarrow(400, 430, 400, 540, '#d1a15f', 22) + T(400, 566, 'minerals and humus into the soil', 's')
    + T(120, 380, 'log', 's'))
put(CD, 'expl.1', title('Fire and rot use the same things') + ''.join(
    rect(x - 130, 380, 260, 70, '#9a6a3a', 30) + tarrow(x - 140, 220, x - 80, 330, '#9fd0e8', 12) + T(x - 120, 200, 'oxygen in', 's') + tarrow(x + 70, 330, x + 70, 200, '#d9d9d9', 12) + T(x + 70, 170, 'carbon dioxide out', 's')
    + tarrow(x + 110, 330, x + 150, 250, '#ff9a6b', 12) + T(x + 150, 230, 'heat', 's') for x in (200, 600)) + f'<path class="o" d="M130,380 q-30,-60 20,-110 q10,40 40,20 q30,50 20,90Z" fill="{ORG}" transform="translate(10 0)"/>' + f'<path class="o" d="M185,380 q-20,-40 20,-70 q40,30 10,70Z" fill="{YEL}" transform="translate(10 0)"/>' + mushroom(640, 380, .5) + mushroom(560, 380, .4)
    + T(200, 500, 'burning: fast', 's') + T(600, 500, 'rotting: slow', 's'))
put(CD, 'expl.5', title('Nutrients go down, then up again') + ground(330, '#6e4f33') + ''.join(el(110 + i * 62, 318 + (i % 2) * 6, 34, 10, ['#b5732f', '#c98a3c', '#8c5a24'][i % 3], (i * 17) % 30 - 15) for i in range(11))
    + tarrow(250, 350, 250, 500, '#e8d9b8', 20) + T(250, 540, 'nutrients wash down', 's') + rice(560, 330, 1.2) + ''.join(wl([(560, 330), (560 + d * .5, 400), (560 + d, 470)], '#e8d9b8', 5) for d in (-70, 0, 70))
    + T(560, 540, 'roots take them up', 's') + T(300, 260, 'dead leaves', 's'))
put(CD, 'term.11', title('Energy flows one way') + sun(90, 170, 32) + tarrow(140, 300, 700, 300, '#ffb199', 10)
    + leafy(260, 300, 1.2) + goat(430, 300, 1) + mushroom(600, 290, .8) + T(260, 360, 'leaf', 's') + T(430, 380, 'goat', 's') + T(600, 360, 'mushroom', 's') + T(400, 120, 'from the Sun', 's')
    + thin(130, 190, 200, 285, '#f2a516', 5) + T(690, 260, 'heat', 's') + ''.join(thin(680 + k * 14, 320, 680 + k * 14, 350, RED, 4) for k in range(3)) + T(400, 520, 'at every step, some turns to heat and is gone', 's'))

# ---------- electricity ----------
FOIL = '#dfe3ea'
def cell(x, y, w=90):
    return rect(x - w / 2, y - 22, w, 44, '#e9b44c', 8) + rect(x + w / 2, y - 9, 12, 18, STEEL, 3) + rect(x - w / 2, y - 22, 26, 44, '#5b5f73', 8) + T(x - w / 2 + 13, y + 8, '-', 't') .replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + T(x + w / 2 - 22, y + 8, '+', 't')
def bulb(x, y, lit=False, r=34):
    b = rect(x - 16, y + r - 6, 32, 26, GREY, 4) + circ(x, y, r, '#ffe680' if lit else '#e7f3f8')
    b += f'<path d="M{x-12},{y+r-6} L{x-8},{y-4} L{x+8},{y-4} L{x+12},{y+r-6}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return (''.join(thin(*pol(x, y, r + 8, a), *pol(x, y, r + 24, a), '#f2a516', 5) for a in range(-120, 121, 40)) if lit else '') + b
def meter(x, y): return circ(x, y, 24, '#fff') + T(x, y + 8, 'A', 's')
def wire(pts): return wl(pts, '#3a3a48', 6)
def gap_loop(bridged):
    b = wire([(445, 440), (600, 440), (600, 330)]) + wire([(600, 290), (600, 180), (434, 180)]) + wire([(366, 180), (200, 180), (200, 440), (355, 440)])
    b += cell(400, 440) + bulb(400, 180) + (rect(580, 276, 40, 68, FOIL, 4) + T(630, 306, 'foil strip', 's', 'start') if bridged else circ(600, 330, 8, YEL) + circ(600, 290, 8, YEL) + T(630, 306, 'gap', 's', 'start'))
    return b + T(400, 505, 'cell', 's') + T(400, 100, 'bulb', 's')
put('sci.electricity.circuits.L4', 'term.46', title('Foil joins the circuit') + gap_loop(True) + T(630, 336, 'closes the gap', 's', 'start'))
put('sci.electricity.conductors-and-insulators.L4', 'term.6', title('A tester: two free ends held apart') + gap_loop(False) + T(630, 336, 'bulb stays', 's', 'start') + T(630, 362, 'dark', 's', 'start'))
EL = 'sci.electricity.circuits.L4'
put(EL, 'term.33', title('A roof panel lights a bulb inside') + rect(150, 290, 500, 270, '#f3d9b1', 4) + poly([(120, 295), (400, 130), (680, 295)], '#c25d3f')
    + poly([(330, 205), (470, 160), (560, 225), (420, 275)], '#3b6fb0') + T(400, 118, 'solar panel', 's')
    + wire([(440, 240), (440, 330), (400, 330), (400, 360)]) + bulb(400, 400, True, 28) + rect(520, 420, 80, 140, '#8a6d4a', 4) + T(300, 540, 'bulb inside the house', 's'))
CS = 'sci.electricity.conductors-and-insulators.L4'
def pin(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-7, 0, 14, 70, STEEL, 3) + '</g>'
put(CS, 'term.10', title('Danger: a cracked plug') + rect(270, 240, 260, 200, '#7a8099', 30) + pin(340, 170) + pin(460, 170) + rect(380, 440, 40, 70, '#3a3a48', 6)
    + f'<path d="M300,250 L340,300 L310,340 L360,390 L330,440" fill="none" stroke="{INK}" stroke-width="5"/>' + rect(318, 310, 38, 22, '#d6a35b', 4)
    + poly([(640, 140), (700, 250), (580, 250)], RED) + T(640, 238, '!', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
    + T(400, 120, 'bare metal inside', 's') + thin(400, 130, 340, 318, INK, 2) + T(400, 550, 'do not touch, do not use', 's'))
put(CS, 'term.9', title('Power reaches the house') + rect(110, 120, 20, 400, '#8a6d4a', 3) + rect(80, 160, 80, 12, '#8a6d4a', 3) + rect(60, 220, 120, 12, '#8a6d4a', 3)
    + wl([(0, 250), (70, 240), (400, 270), (500, 300)], '#3a3a48', 4) + wl([(0, 190), (90, 170), (420, 255), (500, 290)], '#3a3a48', 4)
    + rect(450, 300, 300, 220, '#f3d9b1', 4) + poly([(430, 305), (600, 210), (770, 305)], '#c25d3f') + circ(540, 390, 34, '#fff') + ''.join(thin(540, 390, 540 + math.cos(a) * 28, 390 + math.sin(a) * 28, INK, 4) for a in (0.3, 2.4, 4.5))
    + rect(640, 340, 60, 150, '#e9eef2', 8) + thin(640, 400, 700, 400, INK, 3) + T(540, 450, 'fan', 's') + T(670, 512, 'fridge', 's') + T(200, 560, 'wires carry current', 's'))

# ---------- electrical safety ----------
ES = 'sci.electricity.electrical-safety.L4'
def pan(x, y, label, f):
    return thin(x, y, x - 55, y + 90, INK, 3) + thin(x, y, x + 55, y + 90, INK, 3) + f'<path class="o" d="M{x-75},{y+90} L{x+75},{y+90} Q{x+60},{y+140} {x},{y+140} Q{x-60},{y+140} {x-75},{y+90}Z" fill="{f}"/>' + T(x, y + 82, label, 's')
_a = math.radians(5); _lx, _ly, _rx, _ry = 400 - 230 * math.cos(_a), 300 + 230 * math.sin(_a), 400 + 230 * math.cos(_a), 300 - 230 * math.sin(_a)
put(ES, 'expl.14', title('A safety switch compares two currents') + poly([(400, 300), (360, 430), (440, 430)], GREY)
    + thin(_lx, _ly, _rx, _ry, INK, 14) + thin(_lx, _ly, _rx, _ry, '#d6a35b', 8) + circ(400, 300, 12, '#fff')
    + pan(_lx, _ly, 'current out', '#ffd0c4').replace('y="%d"' % (_ly + 82), 'y="%d"' % (_ly + 120)) + pan(_rx, _ry, 'current back', '#cfe9f7').replace('y="%d"' % (_ry + 82), 'y="%d"' % (_ry + 120))
    + ground(520, '#8a6d4a') + dashed([(_lx, _ly + 145), (_lx, 560)], RED, 5) + T(_lx + 20, 572, 'the missing part leaks to the ground', 's', 'start') + T(400, 130, 'out and back should be equal', 's') + T(400, 460, 'a difference turns it off', 's'))
put(ES, 'expl.17', title('Lightning looks for an easy way down') + ground(470, '#8a6d4a') + rect(105, 360, 22, 110, '#8a6d4a', 4) + circ(115, 320, 70, '#5fae4a') + circ(80, 360, 45, '#5fae4a')
    + el(130, 120, 70, 30, '#9aa0b4') + el(80, 135, 45, 24, '#9aa0b4') + el(180, 136, 48, 22, '#9aa0b4') + f'<polygon points="140,140 120,205 150,205 100,320 175,215 135,215 165,140" fill="#ffd84a" stroke="{INK}" stroke-width="3"/>'
    + ''.join(f'<ellipse cx="116" cy="{490 + k * 4}" rx="{45 + k * 40}" ry="{12 + k * 10}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>' for k in range(1, 4)) + T(40, 580, 'current spreads in the ground', 's', 'start')
    + rect(470, 330, 260, 140, '#f3d9b1', 4) + rect(470, 320, 260, 14, '#8a6d4a', 3) + thin(600, 320, 600, 240, INK, 6) + poly([(600, 200), (592, 245), (608, 245)], STEEL) + wl([(740, 330), (740, 520)], '#3a3a48', 5) + wl([(740, 520), (740, 540)], '#3a3a48', 5)
    + T(600, 180, 'metal rod on the roof', 's') + T(560, 400, 'low building', 's') + T(420, 580, 'strip leads it to the soil', 's', 'start'))
def foil(pts): return wl(pts, INK, 11) + wl(pts, FOIL, 6)
put(ES, 'setup.e1.1', title('Join the cells, the plate and the LED') + el(560, 470, 150, 50, '#e4e8ee') + el(560, 470, 118, 34, '#f4f6f9') + cell(170, 400) + cell(282, 400)
    + foil([(123, 400), (123, 500), (430, 480)]) + foil([(339, 400), (339, 310), (545, 310), (545, 300)])
    + thin(545, 262, 545, 300, INK, 4) + thin(580, 262, 580, 285, INK, 4) + f'<path class="o" d="M525,262 L525,225 A35,35 0 0 1 595,225 L595,262Z" fill="{RED}"/>'
    + T(123, 560, 'minus end to the plate rim', 's', 'start') + T(400, 345, 'plus end', 's', 'start').replace('x="400" y="345"', 'x="190" y="340"') + T(620, 170, 'LED: long leg', 's', 'start') + T(620, 196, 'to the plus end', 's', 'start') + thin(612, 175, 548, 290, INK, 2) + T(640, 540, 'plate', 's'))

# ---------- day and night ----------
DN = 'sci.day-night-seasons.day-and-night.L4'
def city(x, y, name, tx, ty):
    return circ(x, y, 9, RED) + thin(x + 9, y, tx - 6, ty - 6, INK, 2) + T(tx, ty, name, 's', 'start')
_ax, _ay = pol(420, 330, 150, 60); _bx, _by = pol(420, 330, 150, -30)
put(DN, 'expl.0', title('Looking down on the North Pole') + sun(70, 330, 36) + arr([(140, 330), (215, 330)], '#f2a516', 5)
    + circ(420, 330, 190, '#bfe3f5') + '<path d="M420,140 A190,190 0 0 1 420,520 Z" fill="#2e3a66"/>' + '<circle class="o n" cx="420" cy="330" r="190"/>'
    + dashed([(420, 130), (420, 530)], '#ffd84a', 4) + dot(420, 330, 6) + T(420, 112, 'day-night line', 's')
    + f'<path class="o n" d="M{_ax:.0f},{_ay:.0f} A150,150 0 0 0 {_bx:.0f},{_by:.0f}" marker-end="url(#a)" style="stroke:#e8593b"/>'
    + city(*pol(420, 330, 110, 10), 'Dong', 650, 190) + city(*pol(420, 330, 110, 30), 'Guwahati', 650, 240) + city(*pol(420, 330, 110, 65), 'Mumbai', 650, 290)
    + T(320, 400, 'day', 't') + TW(520, 470, 'night', 't') + T(400, 575, 'the Earth turns anticlockwise: Dong meets sunrise first', 's'))
put(DN, 'term.10', rect(0, 0, 800, 600, '#232a4d', 0) + TW(400, 52, 'The same star, two nights', 't') + ''.join(
    rect(x, 330, 220, 190, '#8a6d4a', 4) + poly([(x - 10, 330), (x + 110, 250), (x + 230, 330)], '#c25d3f') for x in (80, 500))
    + ''.join(circ(x, y, 12, '#ffd84a') + ''.join(thin(x + dx, y + dy, x + dx * 1.8, y + dy * 1.8, '#ffd84a', 3) for dx, dy in ((0, -16), (0, 16), (-16, 0), (16, 0))) for x, y in ((190, 210), (610, 170)))
    + TW(190, 120, 'night 1', 't') + TW(610, 120, 'night 2', 't') + TW(400, 580, 'same time each night: the star is a little higher', 's')
    + dashed([(190, 210), (700, 210)], '#fff6e0', 2))

def scale_dial(x, y, ang, label):
    b = rect(x - 90, y, 180, 60, '#e9eef2', 14) + f'<path class="o" d="M{x-50},{y} A50,50 0 0 1 {x+50},{y}Z" fill="#fff"/>'
    nx, ny = pol(x, y, 42, ang)
    return b + thin(x, y, nx, ny, RED, 5) + dot(x, y, 5) + T(x, y + 110, label, 's')
put(DN, 'expl.4', title('Earth is very slightly squashed') + f'<circle class="o" cx="220" cy="300" r="140" fill="none" style="stroke-dasharray:10 8;stroke-width:3"/>'
    + f'<ellipse class="o" cx="220" cy="300" rx="148" ry="132" fill="#bfe3f5"/>' + T(220, 490, 'squashing drawn bigger', 's') + T(220, 518, 'than the real Earth', 's')
    + scale_dial(590, 190, 44, 'at the equator: a little less') + scale_dial(590, 400, 52, 'at the pole: a little more'))
put(DN, 'expl.8', rect(0, 0, 800, 600, '#232a4d', 0) + TW(400, 52, 'A moth circles the lamp', 't')
    + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="#ffd84a" opacity="{o}"/>' for r, o in ((110, .15), (75, .25))) + circ(400, 300, 34, '#ffd84a')
    + dashed([pol(400, 300, 230 - k * 1.55, k * 4) for k in range(0, 90)], '#fff6e0', 3)
    + sc(el(-14, 0, 26, 16, '#c9a77a', 20) + el(14, 0, 26, 16, '#c9a77a', -20) + el(0, 4, 6, 18, '#6b4a3a'), *pol(400, 300, 95, 356), 1.2) + TW(400, 570, "the moth's path curls in towards the lamp", 's'))

# ---------- sending messages and keeping time ----------
TC = 'sci.community.transport-and-communication.L4'
LET = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
def grid_letters():
    b = ''
    for i, ch in enumerate(LET):
        r, c = divmod(i, 5)
        b += rect(190 + c * 70, 120 + r * 70, 70, 70, '#fff', 4) + T(225 + c * 70, 168 + r * 70, ch, 't')
    return b + ''.join(T(225 + c * 70, 108, str(c + 1), 's') + T(160, 164 + c * 70, str(c + 1), 's') for c in range(5))
put(TC, 'setup.e1.1', title('Letters in a grid: row, then column') + grid_letters().replace('fill="#fff"', 'fill="#fff"', 1)
    + '<circle cx="295" cy="295" r="36" fill="none" stroke="#e8593b" stroke-width="6"/>'
    + poly([(318, 322), (345, 318), (460, 440), (430, 470)], YEL) + poly([(318, 322), (345, 318), (330, 345)], '#f4d9b0') + T(580, 250, 'M is row 3,', 's', 'start') + T(580, 278, 'column 2', 's', 'start') + T(580, 330, 'three knocks,', 's', 'start') + T(580, 358, 'pause, two knocks', 's', 'start'))
def table_top(): return ground(430, '#a9794a')
def rice_bag(x, y): return f'<path class="o" d="M{x-90},{y} Q{x-100},{y-80} {x-60},{y-90} Q{x},{y-110} {x+60},{y-90} Q{x+100},{y-80} {x+90},{y}Z" fill="#f3e6c8"/>' + T(x, y - 30, 'rice', 's')
def band(x1, x2, y): return f'<path class="o n" d="M{x1},{y-6} L{x2},{y-6} M{x1},{y+6} L{x2},{y+6}" style="stroke:#d9923c;stroke-width:5"/>'
def ruler(x, y, L): return rect(x, y, L, 36, '#f6c744', 3) + ''.join(thin(x + k * 20, y, x + k * 20, y + (22 if k % 5 == 0 else 12), INK, 2) for k in range(0, L // 20 + 1))
put(TC, 'setup.e2.0', title('Rice bag and rubber band') + table_top() + rice_bag(260, 420) + band(340, 600, 400) + circ(600, 400, 8, '#d9923c') + ruler(340, 470, 260) + T(470, 380, 'relaxed band', 's') + T(470, 540, 'measure its length', 's'))
put(TC, 'setup.e2.2', title('Five pencils under the bag') + table_top() + ''.join(circ(190 + k * 26, 418, 12, '#f6c744') for k in range(5)) + sc(rice_bag(0, 0), 255, 395, 1) + band(345, 700, 360)
    + arrow(600, 340, 700, 340) + T(560, 330, 'pull', 's') + ruler(345, 470, 355) + T(520, 540, 'read the stretched length', 's'))

# ---------- festivals: year strips ----------
FE = 'sci.community.festivals.L4'
def strip(x, y, L, f, label=None):
    return rect(x, y, L, 36, f, 3) + (T(x + L / 2, y + 26, label, 's') if label else '')
put(FE, 'setup.e1.1', title('One day is one millimetre') + ground(470, '#c9b17a') + strip(60, 190, 365 * 1.9, '#fff', '365 mm: a sun year') + strip(60, 260, 354 * 1.9, '#d8f0c8', '354 mm: twelve moon months')
    + thin(60 + 354 * 1.9, 250, 60 + 354 * 1.9, 310, RED, 3) + thin(60 + 365 * 1.9, 180, 60 + 365 * 1.9, 310, RED, 3) + T(640, 345, '11 mm shorter', 's')
    + T(400, 540, 'cut the strips and lay them on the floor', 's'))
def row(y, L, f, n=3): return ''.join(strip(40 + k * L, y, L, f) for k in range(n))
put(FE, 'setup.e1.2', title('Strip after strip: the gap grows') + ground(470, '#c9b17a') + row(200, 365 * .55, '#fff') + row(250, 354 * .55, '#d8f0c8')
    + T(40, 185, 'three sun years', 's', 'start') + T(40, 310, 'three moon years', 's', 'start')
    + f'<path class="o n" d="M{40+354*1.65},330 L{40+365*1.65},330" style="stroke:{RED}"/>' + thin(40 + 354 * 1.65, 300, 40 + 354 * 1.65, 340, RED, 3) + thin(40 + 365 * 1.65, 190, 40 + 365 * 1.65, 340, RED, 3) + T(633, 372, 'the gap', 's') + T(400, 540, 'measure the gap after each year', 's'))

# ---------- community and helpers ----------
CH = 'sci.community.community-and-helpers.L4'
def card(x, y, w, h, f='#fff', lines=3): return rect(x, y, w, h, f, 6) + ''.join(thin(x + 12, y + 18 + k * 16, x + w - 12, y + 18 + k * 16, GREY, 3) for k in range(lines) if 18 + k * 16 < h - 8)
put(CH, 'setup.e1.0', title('Six trader cards in a ring') + ground(470, '#c9b17a') + ''.join(card(*[round(v) for v in (400 + 190 * math.sin(math.radians(k * 60)) - 55, 275 - 130 * math.cos(math.radians(k * 60)) - 40)], 110, 80, '#fff') for k in range(6))
    + T(400, 270, 'name', 's') + T(400, 296, 'has / wants', 's') + T(400, 560, 'each card: a name, a good they have, a good they want', 's'))
put(CH, 'setup.e1.1', title('A goods card beside each trader') + ''.join(card(80 + (k % 3) * 230, 150 + (k // 3) * 190, 90, 110, '#fff', 4) + card(180 + (k % 3) * 230, 150 + (k // 3) * 190 + 20, 90, 70, ['#ffe9a8', '#d8f0c8', '#fde5c8', '#bfe3f5', '#f4c6d8', '#e6c98a'][k], 0) + T(225 + (k % 3) * 230, 235 + (k // 3) * 190, 'good', 's') for k in range(6))
    + T(400, 560, 'trader card and goods card side by side', 's'))
put(CH, 'setup.e1.2', title('Bottle caps: keep for round two') + ground(450, '#c9b17a') + ''.join(circ(300 + (k % 3) * 52 + (k // 3) * 26, 420 - (k // 3) * 36, 26, ['#e8593b', '#4aa3df', '#f6c744'][k % 3]) for k in range(6)) + T(400, 520, 'six caps in a pile', 's') + T(400, 556, 'not used until round two', 's'))
def table(x, y, cols, rows, cw, rh):
    b = ''
    for r in range(len(rows) + 1):
        for c in range(len(cols)):
            b += rect(x + c * cw, y + r * rh, cw, rh, '#e9eef2' if r == 0 else '#fff', 0) + T(x + c * cw + cw / 2, y + r * rh + rh / 2 + 7, cols[c] if r == 0 else rows[r - 1][c], 's')
    return b
put(CH, 'setup.e1.3', title('The results table') + table(100, 150, ['', 'swaps made', 'traders stuck'], [['round 1', '', ''], ['round 2', '', '']], 200, 80) + T(400, 480, 'fill it in after each round', 's'))
put(CH, 'setup.e2.0', title('Eighteen newspaper squares') + ground(450, '#c9b17a') + ''.join(rect(260 + (k % 3) * 4, 420 - k * 7, 190, 24, '#ebe6da', 3) for k in range(18))
    + circ(560, 400, 34, '#d9c7a6') + circ(560, 400, 16, CREAM) + poly([(110, 430), (290, 410), (292, 424), (112, 444)], YEL) + poly([(110, 430), (92, 439), (112, 444)], '#f4d9b0')
    + T(350, 290, 'stack of 18', 's') + T(560, 355, 'tape', 's') + T(180, 400, 'pencil', 's'))

# ---------- populations: rabbit and rat games ----------
PO = 'sci.ecology.populations.L4'
BEAN = '#f1e3c0'
def bean(x, y, slip=None):
    return (rect(x - 13, y + 2, 26, 18, slip, 2) if slip else '') + el(x, y, 14, 10, BEAN, 20)
def plate(x, y, rx, ry): return el(x, y, rx, ry, '#fff') + el(x, y, rx * .8, ry * .8, '#f4f6f9')
put(PO, 'setup.e1.0', title('A plate of beans: rabbits') + plate(400, 330, 240, 160) + ''.join(bean(268 + (k % 6) * 52 + (k // 6 % 2) * 24, 235 + (k // 6) * 40) for k in range(36))
    + bean(130, 490, RED) + bean(190, 490, RED) + bean(250, 490, BLUE) + bean(310, 490, BLUE) + T(220, 550, 'sick rabbits: red and blue slips', 's') + T(400, 130, '36 healthy beans', 's'))
put(PO, 'setup.e1.1', title('A mosquito spreads the sickness') + f'<g transform="translate(95 170)">' + rect(0, 0, 90, 90, '#fff', 14) + ''.join(dot(x, y, 8) for x, y in ((22, 22), (68, 22), (45, 45), (22, 68), (68, 68))) + '</g>'
    + T(140, 300, 'roll the die', 's') + T(140, 330, '4, 5 or 6', 's') + bean(360, 220, BLUE) + T(360, 290, 'sick rabbit', 's') + arrow(420, 220, 560, 220) + bean(640, 220) + T(640, 290, 'healthy rabbit', 's')
    + arrow(640, 310, 640, 370).replace('y2="370"', 'y2="360"') + bean(640, 440, BLUE) + T(640, 510, 'now sick: new blue slip', 's'))
def mini(x, y, label): return plate(x, y, 90, 55) + T(x, y + 100, label, 's')
put(PO, 'setup.e1.2', title('Plates for the days of sickness') + mini(150, 220, 'Red') + mini(400, 220, 'Blue 3') + mini(650, 220, 'Blue 2') + mini(150, 440, 'Blue 1') + bean(130, 215, RED) + bean(380, 215, BLUE) + bean(420, 225, BLUE) + bean(640, 215, BLUE)
    + bean(150, 435, BLUE) + f'<path class="o" d="M330,400 L470,400 Q460,470 400,475 Q340,470 330,400Z" fill="#e9eef2"/>' + T(400, 530, 'bowl: rabbits who are gone', 's') + arrow(250, 440, 320, 440))
put(PO, 'setup.e1.3', title('Write the numbers each round') + table(90, 140, ['round', 'healthy', 'sick', 'gone'], [['1', '', '', ''], ['2', '', '', ''], ['3', '', '', '']], 155, 70) + plate(400, 520, 70, 40).replace('<ellipse', '<ellipse', 1) + ''.join(bean(360 + k * 40, 515) for k in range(3)) + T(560, 530, 'fewer healthy beans', 's', 'start'))
def rat(x, y, s=1):
    return sc(wl([(-30, 6), (-60, 14), (-70, 4)], '#c58a8a', 4) + el(0, 0, 32, 18, '#a9a9b3') + circ(34, -4, 13, '#a9a9b3') + circ(30, -16, 7, '#f4b6c6') + dot(40, -6, 3), x, y, s)
put(PO, 'setup.e2.0', title('Two patches, three rats each') + plate(190, 270, 120, 60) + T(190, 360, 'plate A', 't') + plate(610, 270, 120, 60) + T(610, 360, 'plate B', 't')
    + ''.join(rat(90 + k * 110, 450, 1.1) for k in range(3)) + ''.join(rat(510 + k * 110, 450, 1.1) for k in range(3))
    + ''.join(bean(345 + (k % 4) * 36 + (k // 4 % 2) * 16, 200 + (k // 4) * 26) for k in range(24)) + T(400, 560, '24 beans in a pile: the bamboo seeds', 's'))
put(PO, 'setup.e2.3', title('Seeds left: count each patch') + table(80, 130, ['trial', 'patch A', 'patch B'], [['1', '', ''], ['2', '', ''], ['3', '', '']], 150, 60) + T(660, 190, 'two heaps', 's') + T(660, 218, 'of leftover', 's') + T(660, 246, 'beans', 's')
    + ''.join(bean(640 + (k % 3) * 30, 330 - (k // 3) * 24) for k in range(7)) + ''.join(bean(640 + (k % 3) * 30, 470 - (k // 3) * 24) for k in range(4)) + T(600, 340, 'A', 't') + T(600, 480, 'B', 't'))

# ---------- biodiversity ----------
BD = 'sci.ecology.biodiversity.L4'
RISK = [('least concern', '#7ab648'), ('near threatened', '#b9d34a'), ('vulnerable', '#f6c744'), ('endangered', '#f28c28'), ('critically endangered', '#e8593b'), ('extinct in the wild', '#8a4a6a'), ('extinct', '#2a2a2f')]
b = title('A ladder of risk')
for k, (nm, f) in enumerate(RISK):
    y = 100 + k * 65
    b += rect(40 + k * 14, y, 360, 52, f, 8) + (TW if k > 4 else T)(40 + k * 14 + 180, y + 33, nm, 's')
for k, (an, at) in enumerate((('crow', 0), ('rhinoceros', 2), ('tiger', 3), ('Great Indian bustard', 4))):
    y = 100 + at * 65
    b += thin(440 + at * 14, y + 26, 500, y + 26, INK, 3) + tag(510 + len(an) * 5.5, y + 26, an, '#fff')
put(BD, 'expl.11', b)
def sack(x, y, label): return f'<path class="o" d="M{x-55},{y} Q{x-70},{y-90} {x-40},{y-120} L{x+40},{y-120} Q{x+70},{y-90} {x+55},{y}Z" fill="#e6d3a8"/>' + T(x, y - 50, label, 's') + ''
put(BD, 'setup.e1.1', title('A page listing the meals') + table(90, 120, ['kind', 'group', 'dish'], [['rice', 'plant', 'idli'], ['coconut', 'plant', 'sambar'], ['', '', ''], ['', '', '']], 200, 70) + T(400, 520, 'each kind of living being once', 's'))
put(BD, 'setup.e1.2', title('Four piles from the list') + ''.join(rect(40 + k * 190, 200, 170, 220, f, 14) + T(125 + k * 190, 180, n, 't') + ''.join(card(60 + k * 190, 225 + j * 50, 130, 38, '#fff', 0) for j in range(3)) for k, (n, f) in enumerate((('plants', '#d8f0c8'), ('animals', '#fde5c8'), ('fungi', '#e9d9f2'), ('bacteria', '#bfe3f5')))) + T(400, 520, 'plant, animal, fungus, bacterium', 's'))
put(BD, 'setup.e1.3', title('Count again, naming varieties') + ground(420, '#c9b17a') + ''.join(sack(x, 420, n) for x, n in ((130, 'Basmati'), (290, 'Ponni'), (450, 'Alphonso'), (610, 'Dasheri'))) + T(400, 560, 'each variety is counted as a separate kind', 's'))

# ---------- classification: fish, dolphin, shark ----------
CL = 'sci.classification.sorting-living-things.L4'
def fish(x, y, s, col):
    return sc(poly([(-70, 0), (-112, -42), (-112, 42)], col) + el(0, 0, 80, 40, col) + dot(48, -8, 5) + poly([(-10, -38), (10, -64), (30, -36)], col), x, y, s)
put(CL, 'term.7', title('Gills: a rohu breathes in water') + fish(380, 320, 2.1, '#d98e2b') + f'<path class="o" d="M470,255 Q545,320 470,385 Q500,320 470,255Z" fill="#e8593b"/>' + ''.join(thin(470 + k * 6, 285 + k * 12, 520 + k * 4, 275 + k * 18, '#b32f1a', 3) for k in range(4))
    + T(640, 250, 'gill flap lifted', 's') + thin(600, 258, 520, 285, INK, 2) + T(640, 460, 'red feathery gills', 's') + thin(630, 450, 520, 345, INK, 2) + T(400, 560, 'water flows over the gills', 's'))
def torpedo(col, tail):
    b = f'<path class="o" d="M165,12 C125,-8 100,-38 50,-52 C-10,-66 -80,-40 -135,-5 C-80,35 0,52 60,42 C110,34 140,24 165,12Z" fill="{col}"/>'
    b += poly([(5, -56), (-30, -105), (-50, -42)], col) + poly([(40, 44), (5, 90), (-12, 45)], col) + dot(118, -6, 5)
    return b + tail
SHARK_TAIL = poly([(-128, -5), (-182, -78), (-165, -5), (-182, 62)], '#8c97a8')
DOL_TAIL = poly([(-125, -10), (-150, -12), (-150, 6), (-125, 8)], '#7fa0c8') + el(-160, -3, 34, 9, '#7fa0c8', -12)
put(CL, 'term.12', title('Same shape, different groups') + sc(torpedo('#8c97a8', SHARK_TAIL), 215, 300, 1.0) + sc(torpedo('#7fa0c8', DOL_TAIL), 610, 300, 1.0)
    + T(210, 440, 'shark', 't') + T(210, 475, 'a fish: gills', 's') + T(600, 440, 'dolphin', 't') + T(600, 475, 'a mammal: lungs, milk', 's') + T(400, 560, 'swimming alike, but not close relatives', 's'))
put(CL, 'term.8', title('A dolphin breathes air') + sc(torpedo('#7fa0c8', DOL_TAIL), 400, 300, 1.9) + ''.join(el(400 + dx, 285 + dy, 66, 30, '#f4a6b8', -8) for dx, dy in ((-40, -10), (30, 14)))
    + T(640, 400, 'two lungs', 's') + thin(610, 390, 490, 310, INK, 2) + T(660, 150, 'blowhole', 's') + thin(640, 160, 592, 230, INK, 2) + circ(592, 232, 5, INK) + T(400, 560, 'she breathes air at the surface', 's'))

# ---------- interdependence ----------
IN = 'sci.ecology.interdependence.L4'
def stem(x, h, lean, old):
    c = '#c9b25a' if old else '#5fae4a'
    return wl([(x, 520), (x + lean, 520 - h)], INK, 18) + wl([(x, 520), (x + lean, 520 - h)], c, 11) + ''.join(thin(x + lean * k / 4 - 9, 520 - h * k / 4, x + lean * k / 4 + 9, 520 - h * k / 4, INK, 3) for k in range(1, 4))
put(IN, 'term.10', title('A bamboo clump renews itself') + ground(520, '#a9794a') + ''.join(stem(250 + k * 50, 170 + (k % 3) * 20, (k - 3) * 10, True) for k in range(7) if k in (1, 3, 5))
    + ''.join(stem(250 + k * 50, 120 + (k % 3) * 30, (k - 3) * 8, False) for k in range(7) if k not in (1, 3, 5)) + T(150, 180, 'new green shoots', 's') + thin(180, 195, 262, 400, INK, 2) + T(640, 250, 'a few old stems', 's') + T(640, 278, 'cut for use', 's') + thin(590, 290, 470, 360, INK, 2)
    + T(400, 570, 'the clump keeps growing back', 's'))
put(IN, 'roots.0', title('Rain on a leaf ends up in the well') + ground(380, '#8a6d4a') + leafy(130, 130, 2) + ''.join(drop(120 + k * 20, 60 + (k % 2) * 18, .5) for k in range(3))
    + f'<path d="M150,150 C250,150 260,300 330,380 C360,420 330,480 400,520 C500,560 600,560 640,540" fill="none" stroke="{BLUE}" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 12"/>'
    + ''.join(wl([(300, 380), (300 + d * .6, 440), (300 + d, 500)], '#e8d9b8', 4) for d in (-60, 0, 60)) + wl(sine(200, 450, 70, 8, 35), '#e89aa0', 9)
    + rect(640, 480, 90, 90, '#b8b8c4', 6) + rect(650, 500, 70, 70, '#6fb3d8', 2) + T(685, 460, 'well', 's') + T(130, 245, 'leaf', 's') + T(330, 350, 'roots and a worm', 's', 'start') + T(300, 580, 'leaves and soil slow the water down', 's'))

# ---------- more circuits ----------
put(EL, 'expl.9', title('The same flow all the way round') + wire([(60, 170), (460, 170), (460, 420), (60, 420), (60, 170)])
    + cell(260, 420, 90) + bulb(190, 170, True, 26) + bulb(380, 170, True, 26) + meter(125, 170) + meter(285, 170) + meter(460, 295)
    + T(260, 100, 'two bulbs, equally bright', 's') + T(260, 480, 'all three meters read the same', 's')
    + circ(590, 380, 40, '#e9eef2') + circ(740, 380, 40, '#e9eef2') + wl([(590, 340), (740, 340)], INK, 6) + wl([(590, 420), (740, 420)], INK, 6)
    + ''.join(circ(x, 340, 6, GREY) for x in (620, 660, 700)) + ''.join(circ(x, 420, 6, GREY) for x in (620, 660, 700)) + T(665, 480, 'a bicycle chain:', 's') + T(665, 508, 'every link moves', 's') + T(665, 536, 'at the same pace', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

"""Code-drawn diagrams for Science units: Newton's laws, swings and pendulums, spinning, momentum, speed, chance, entropy, order and chaos.
python3 app/build/drawings_py/l45_h231.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import itertools, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN, WHITE = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#c9ced8', '#a9794a', '#fff'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def barrow(x1, y1, x2, y2, col, w=14):
    d = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); hl = min(30, d * .5)
    return (f'<g transform="translate({x1} {y1}) rotate({a:.1f})"><path class="o" d="M0,{-w/2} L{d-hl},{-w/2} L{d-hl},{-w} L{d},0 L{d-hl},{w} L{d-hl},{w/2} L0,{w/2}Z" fill="{col}"/></g>')
def cart(x, y, w=150, load=0, f='#6aa8d8'):
    b = rect(x, y, w, 36, f, 6) + circ(x + 28, y + 44, 15, '#555') + circ(x + w - 28, y + 44, 15, '#555')
    for k in range(load): b += rect(x + 14 + k * 30, y - 26, 26, 26, '#c9a06a', 3)
    return b
def bag(x, y, s=1, f='#d9a05b'):
    return g(f'<path class="o" d="M-24,-10 Q-34,34 0,38 Q34,34 24,-10 Q10,-26 -24,-10Z" fill="{f}"/><path class="o" d="M-12,-16 L-4,-30 L4,-30 L12,-16" fill="{f}"/>', x, y, s)
def bob(x, y, r=22, f=RED): return circ(x, y, r, f)
def pend(px, py, L, deg, r=22, f=RED):
    bx, by = px + L * math.sin(math.radians(deg)), py + L * math.cos(math.radians(deg))
    return thin(px, py, bx, by, INK, 4) + bob(bx, by, r, f)
def bars(x, base, items, w=44, gap=14):
    b = ''
    for i, (h, c, lab) in enumerate(items):
        b += rect(x + i * (w + gap), base - h, w, h, c, 3) + (T(x + i * (w + gap) + w / 2, base + 24, lab, 's') if lab else '')
    return b

NL, SW, SP = 'sci.motion.newtons-laws.L4', 'sci.motion.swings-and-pendulums.L4', 'sci.motion.spinning.L4'

# ---------- Newton's laws ----------
def pull_panel(ox, bagscale, load, speed, l1, l2):
    b = rect(ox + 8, 250, 234, 18, '#8a6a4a', 3) + rect(ox + 226, 250, 16, 150, '#8a6a4a', 3) + circ(ox + 242, 252, 12, '#ddd')
    b += cart(ox + 40, 205, 130, load)
    b += thin(ox + 170, 222, ox + 242, 222, INK, 3) + thin(ox + 254, 252, ox + 254, 330, INK, 3) + bag(ox + 254, 360, bagscale)
    b += barrow(ox + 40, 160 if not load else 150, ox + 40 + speed, 160 if not load else 150, GREEN, 10) + T(ox + 125, 130, l1, 's') + T(ox + 125, 470, l2, 's')
    return b
put(NL, 'expl.0', title('Pull, load and speeding up')
    + g(pull_panel(0, .6, 0, 40, 'slow', 'light bag, light cart'), 10, 0, .88)
    + g(pull_panel(0, 1.1, 0, 110, 'quick', 'heavy bag, light cart'), 272, 0, .88)
    + g(pull_panel(0, 1.1, 3, 40, 'slow', 'heavy bag, loaded cart'), 534, 0, .88)
    + T(400, 540, 'more pull speeds it up faster; more load speeds it up slower', 's'))

def bike(x, y, s=1, col=RED):
    b = circ(-60, 0, 34, '#fff') + circ(60, 0, 34, '#fff') + dot(-60, 0, 5) + dot(60, 0, 5)
    b += line([(-60, 0), (-20, -52), (30, -52), (60, 0)], 5) + line([(-60, 0), (0, 0), (-20, -52)], 5) + line([(0, 0), (30, -52)], 5)
    b += line([(-26, -64), (-14, -64)], 6) + line([(30, -52), (42, -78), (56, -80)], 5)
    return g(b, x, y, s)
put(NL, 'expl.1', title('Speed grows by 1 metre per second, every second')
    + ground(430) + ''.join(g(bike(0, 0, .8), 110 + k * 250 + k * k * 0, 380) for k in range(3))
    + ''.join(T(110 + k * 250, 200, f'{k} s', 't') + T(110 + k * 250, 250, f'{k} m/s', 's') for k in range(3))
    + ''.join(barrow(60 + k * 250, 300, 60 + k * 250 + 30 * (k + 1) * 1.2 + 10, 300, GREEN, 12) for k in range(3))
    + T(400, 520, 'each second the speed arrow grows by the same step', 's'))

def speedo(x, y, v, maxv=2):
    a = -80 + 160 * v / maxv; px, py = pol(x, y, 38, a)
    return circ(x, y, 50, '#fff') + thin(x, y, px, py, RED, 5) + dot(x, y, 5) + T(x, y + 36, f'{v}', 't')
def cart_panel(ox, push, v):
    return cart(ox + 50, 270, 150) + barrow(ox + 45 - push, 290, ox + 45, 290, ORG, 16) + speedo(ox + 125, 180, v) + T(ox + 125, 400, 'push: 1 unit' if push < 100 else 'push: 2 units', 's')
put(NL, 'expl.2', title('Twice the push, twice the speed gained')
    + ground(360) + cart_panel(190, 70, 1) + cart_panel(520, 140, 2)
    + T(400, 470, 'same cart, same time: the speed meter shows 1 and 2', 's'))

put(NL, 'expl.4', title('Force = mass x acceleration')
    + ground(380) + rect(280, 250, 220, 90, '#6aa8d8', 8) + T(390, 308, '3 kg', 't') + circ(320, 350, 20, '#555') + circ(460, 350, 20, '#555')
    + barrow(110, 295, 270, 295, ORG, 16) + T(190, 262, '6 N', 't')
    + barrow(520, 295, 640, 295, GREEN, 16) + T(580, 262, '+2 m/s', 's') + T(580, 345, 'every second', 's')
    + T(400, 470, '6 N  /  3 kg  =  2 m/s each second', 't') + T(400, 520, 'the same push on a heavier cart gives less', 's'))

def book(x, y, w=90, h=22): return rect(x, y, w, h, '#c0574a', 3) + rect(x + 6, y + 5, w - 12, h - 10, '#f3e6c8', 2)
put(NL, 'expl.5', title('Equal arrows: no change in motion')
    + ground(330) + g(bike(0, 0, .9), 190, 290) + barrow(250, 190, 340, 190, GREEN, 10) + barrow(140, 190, 50, 190, RED, 10)
    + T(195, 160, 'push = drag', 's') + T(195, 390, 'steady speed', 's')
    + rect(500, 330, 240, 22, '#8a6a4a', 4) + book(570, 290) + barrow(645, 288, 645, 215, BLUE, 10) + barrow(595, 215, 595, 288, RED, 10)
    + T(615, 160, 'weight = table push', 's') + T(615, 395, 'at rest', 's'))

put(NL, 'expl.6', '<rect width="800" height="600" fill="#1f2440"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%330+60}" r="{1.5+k%3}" fill="#fff6e0"/>' for k in range(30))
    + T(400, 50, 'On the Moon, a hammer and a feather land together', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"')
    + circ(660, 130, 55, '#4aa3df') + el(650, 125, 25, 14, GREEN, -20) + el(675, 150, 18, 10, GREEN, 30)
    + '<path class="o" d="M-10,470 Q200,440 400,470 Q600,495 810,462 L810,610 L-10,610Z" fill="#b9b9c0"/>'
    + ''.join(el(x, y, w, w * .35, '#a2a2aa') for x, y, w in ((120, 540, 40), (330, 560, 30), (560, 535, 50)))
    + g(rect(-6, -14, 12, 70, '#8a6a4a', 3) + rect(-26, -40, 52, 28, STEEL, 4), 280, 330) + dashed([(280, 290), (280, 440)], '#fff6e0')
    + g(el(0, 0, 8, 38, '#fff', 20) + thin(0, 36, 0, -34, INK, 2), 520, 330) + dashed([(520, 290), (520, 440)], '#fff6e0')
    + T(280, 255, 'hammer', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"') + T(520, 255, 'feather', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
    + T(400, 585, 'no air, so nothing pushes back on the feather', 's'))

def road_vehicle(kind, x, y):
    if kind == 'cycle': return g(bike(0, 0, .55), x, y - 20)
    if kind == 'car': return rect(x - 60, y - 40, 120, 34, '#6aa8d8', 10) + rect(x - 36, y - 66, 72, 30, '#9cc9ec', 8) + circ(x - 34, y - 4, 14, '#444') + circ(x + 34, y - 4, 14, '#444')
    return rect(x - 85, y - 82, 120, 62, '#c9a06a', 5) + rect(x + 35, y - 60, 52, 40, '#e0b13c', 6) + circ(x - 55, y - 6, 15, '#444') + circ(x + 10, y - 6, 15, '#444') + circ(x + 62, y - 6, 15, '#444')
put(NL, 'expl.7', title('Heavier and faster: a longer stop')
    + rect(20, 100, 760, 400, '#6e6e78', 4)
    + ''.join(thin(40, y + 8, 765, y + 8, '#d8d8d8', 3) for y in (150, 280, 410))
    + ''.join(thin(x - 48 - d, y - 24, x - 48, y - 24, '#222', 6) + thin(x - 48 - d, y - 8, x - 48, y - 8, '#222', 6) for d, x, y in [(70, 220, 190), (170, 400, 320), (300, 580, 450)])
    + road_vehicle('cycle', 220, 190) + road_vehicle('car', 400, 320) + road_vehicle('lorry', 600, 450)
    + T(110, 135, 'cycle', 's') + T(110, 265, 'car', 's') + T(110, 395, 'loaded lorry', 's')
    + T(400, 545, 'brake marks get longer from left to right', 's'))

def rocket_stack(stages, x, y, s=1):
    b = ''
    for i in range(stages):
        h = 60; yy = -i * h
        b += rect(-24, yy - h, 48, h, ['#e8e8ee', '#d8dce8', '#c9ced8'][i % 3], 4)
    b += poly([(-24, -stages * 60), (0, -stages * 60 - 50), (24, -stages * 60)], RED)
    b += poly([(-24, 0), (-44, 30), (-24, -30)], RED) + poly([(24, 0), (44, 30), (24, -30)], RED)
    return g(b, x, y, s)
put(NL, 'expl.9', title('Dropping stages: lighter, so it speeds up faster')
    + rocket_stack(3, 200, 450, 1) + poly([(180, 452), (200, 520), (220, 452)], '#ffcf40') + barrow(260, 340, 300, 340, GREEN, 10) + T(280, 310, 'speed', 's')
    + rocket_stack(1, 580, 250, 1) + poly([(560, 252), (580, 320), (600, 252)], '#ffcf40') + barrow(640, 180, 740, 180, GREEN, 10) + T(690, 150, 'speed', 's')
    + T(200, 560, 'launch: 3 stages', 's') + T(580, 560, 'higher: 1 stage left', 's')
    + dashed([(300, 420), (500, 280)], GREY, 3))

# ---------- swings and pendulums ----------
put(SW, 'expl.0', title('Height energy turns into movement energy')
    + rect(60, 200, 240, 16, '#8a6a4a', 3) + bag(180, 170, 1.2) + T(180, 120, 'high up: height energy', 's') + ground(470)
    + bag(600, 420, 1.2) + ''.join(thin(500 - k * 20, 380 + k * 22, 540 - k * 20, 380 + k * 22, GREY, 5) for k in range(3))
    + T(600, 330, 'near the floor: movement energy', 's') + barrow(310, 250, 450, 370, ORG, 14)
    + dashed([(180, 230), (180, 400)], GREY, 3) + T(180, 540, 'height is stored energy', 's') + T(600, 540, 'speed is energy of motion', 's'))

def energy_bars(x, base, hh, mm):
    return rect(x, base - 100, 60, 100, 'none', 2, 'stroke-dasharray="4 4"') + rect(x + 5, base - hh, 22, hh, BLUE, 2) + rect(x + 33, base - mm, 22, mm, ORG, 2)
swing = [(-40, 100, 0), (-20, 55, 45), (0, 0, 100), (20, 55, 45), (40, 100, 0)]
put(SW, 'expl.1', title('Height energy and movement energy swap') + ''.join(
    pend(120 + k * 140, 112, 150, a * .85, 15) + energy_bars(90 + k * 140, 480, hh, mm) for k, (a, hh, mm) in enumerate(swing))
    + rect(60, 100, 680, 12, '#8a6a4a', 3) + rect(520, 530, 24, 16, BLUE, 2) + T(552, 545, 'height', 's', 'start') + rect(630, 530, 24, 16, ORG, 2) + T(662, 545, 'movement', 's', 'start'))

put(SW, 'expl.2', title('A peg changes the path, not the height')
    + rect(330, 84, 140, 14, '#8a6a4a', 3) + thin(400, 98, 400, 250, INK, 4) + circ(400, 250, 9, '#444')
    + thin(400, 98, 207, 329, INK, 4) + bob(207, 329) + thin(400, 250, 527, 329, INK, 4) + bob(527, 329)
    + thin(400, 250, 400, 400, GREY, 3) + dashed([(150, 329), (650, 329)], BLUE, 3)
    + T(207, 380, 'let go', 's') + T(527, 380, 'same height', 's') + T(430, 232, 'peg', 's', 'start')
    + T(400, 480, 'a shorter thread on the right, a quicker swing,', 's') + T(400, 510, 'and still it climbs to the same height', 's'))

put(SW, 'expl.3', title('Four times the length, twice the time (not to scale)')
    + ''.join(rect(60, 80 + r * 150, 180, 12, '#8a6a4a', 3) + pend(150, 92 + r * 150, L, 25, 16) for r, L in enumerate((40, 80, 120)))
    + ''.join(T(330, 150 + r * 150, f'{a} cm', 't', 'start') + T(480, 150 + r * 150, '->', 't') + T(530, 150 + r * 150, f'{b} s', 't', 'start') for r, (a, b) in enumerate(((25, 1), (100, 2), (400, 4))))
    + T(330, 95, 'length', 's', 'start') + T(530, 95, 'one swing', 's', 'start'))

def planet(x, y, r, f, lab): return circ(x, y, r, f) + T(x, y + r + 28, lab, 't')
put(SW, 'expl.4', title('Same pendulum, weaker pull, slower swing')
    + rect(70, 84, 200, 12, '#8a6a4a', 3) + pend(170, 96, 200, 25, 20) + barrow(300, 300, 300, 400, RED, 16) + T(340, 360, 'full pull', 's', 'start')
    + rect(530, 84, 200, 12, '#8a6a4a', 3) + pend(630, 96, 200, 25, 20) + barrow(560, 300, 560, 350, RED, 8) + T(600, 335, 'weaker pull', 's', 'start')
    + planet(170, 470, 40, BLUE, 'Earth: 2 s').replace('y="498"', 'y="540"') + planet(630, 470, 40, '#b9b9c0', 'Moon: about 5 s').replace('y="498"', 'y="540"'))

put(SW, 'expl.8', title('A ruler swings like a shorter pendulum')
    + rect(120, 84, 260, 10, '#e8b84a', 3) + rect(236, 100, 28, 300, '#f2d98a', 3) + circ(250, 115, 6, CREAM)
    + ''.join(thin(236, 100 + k * 30, 246, 100 + k * 30, INK, 2) for k in range(1, 10))
    + rect(520, 84, 160, 10, '#8a6a4a', 3) + thin(600, 94, 600, 300, INK, 3) + circ(600, 312, 18, '#f2c14e')
    + dashed([(180, 300), (680, 300)], BLUE, 3) + T(250, 440, 'ruler hung by a hole', 's') + T(600, 440, 'coin on a thread', 's')
    + T(400, 500, 'thread = two thirds of the ruler', 's') + T(400, 540, 'same swing time', 't'))

# ---------- spinning ----------
def curved(cx, cy, r, d0, d1, col=INK, w=4):
    x0, y0 = pol(cx, cy, r, d0); x1, y1 = pol(cx, cy, r, d1)
    return f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if abs(d1 - d0) > 180 else 0} 1 {x1:.0f},{y1:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#a)"/>'
stone = lambda x, y: el(x, y, 17, 14, '#8f8f98')
b = f'<circle cx="400" cy="320" r="140" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
for a in (0, 120, 240):
    x, y = pol(400, 320, 140, a); dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
    b += barrow(x, y, x + dx * 105, y + dy * 105, GREEN, 8) + stone(x, y)
put(SP, 'expl.1', title('Let go, and the stone flies straight') + b + T(400, 330, 'in a circle', 's') + T(400, 560, 'straight on, along the line it was heading', 's'))

def whirler(cx, cy, n, spd):
    r = 120; b = circ(cx, cy, 10, '#444') + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="3 9"/>'
    bx, by = pol(cx, cy, r, 40)
    b += thin(cx, cy, bx, by, INK, 3) + bag(bx, by, .9)
    for k in range(n): b += circ(bx - 12 + (k % 4) * 8, by - 4 + (k // 4) * 8, 3.5, '#f2c14e')
    return b + curved(cx, cy, r + 26, 60, 60 + spd, ORG, 4)
put(SP, 'expl.2', title('Four times the coins, twice the speed')
    + whirler(210, 290, 4, 40) + whirler(590, 290, 16, 80)
    + T(210, 480, '4 coins hanging', 't') + T(210, 515, 'bag goes round slowly', 's') + T(590, 480, '16 coins hanging', 't') + T(590, 515, 'twice as fast', 's')
    + T(400, 570, 'the pull on the string is four times bigger', 's'))

put(SP, 'expl.3', title('Further from the middle, faster')
    + circ(400, 320, 190, '#e8d8b0') + circ(400, 320, 8, '#444')
    + circ(400, 262, 18, '#f2c14e') + barrow(420, 262, 475, 262, GREEN, 8) + T(490, 268, 'short arrow', 's', 'start')
    + circ(400, 180, 18, '#f2c14e') + barrow(420, 180, 560, 180, GREEN, 8) + T(575, 186, 'long arrow', 's', 'start')
    + curved(400, 320, 210, -35, 35, ORG, 4)
    + T(400, 570, 'seen from above: in one turn the outer coin travels further', 's'))

UP = 'M0,28 L20,28 L20,14 L32,14 L10,-14 L-12,14 L0,14Z'
DOWN = 'M0,-14 L20,-14 L20,0 L32,0 L10,28 L-12,0 L0,0Z'
put(SP, 'expl.4', title('The pull needed for a turn')
    + rect(120, 80, 560, 80, '#fff', 14) + T(400, 133, 'pull  =  mass x speed x speed / radius', 't')
    + ''.join(T(150, y, a, 't', 'start') + T(480, y, b, 's', 'start') + f'<path class="o" d="{ar}" fill="{c}" transform="translate(400 {y - 20})"/>' for y, a, b, c, ar in
              ((250, 'bigger mass', 'bigger pull', GREEN, UP), (370, 'bigger speed', 'much bigger pull', GREEN, UP),
               (490, 'bigger radius', 'smaller pull', RED, DOWN))))

# ---------- chance ----------
CH, EN, OC = 'sci.order-chaos.chance.L4', 'sci.order-chaos.entropy.L4', 'sci.order-chaos.order-and-chaos.L4'
def coin(x, y, r=26, face='H'):
    return circ(x, y, r, '#f2c14e') + circ(x, y, r * .72, '#f6d57a') + T(x, y + 8, face, 's')
put(CH, 'expl.0', title('How likely? A number from 0 to 1')
    + rect(80, 270, 640, 14, '#8a6a4a', 7) + ''.join(thin(80 + k * 320, 255, 80 + k * 320, 300, INK, 4) for k in range(3))
    + T(80, 340, '0', 't') + T(400, 340, '1/2', 't') + T(720, 340, '1', 't')
    + T(80, 375, 'never', 's') + T(720, 375, 'every time', 's') + coin(400, 215, 36, 'H') + T(400, 440, 'a fair coin: heads half the time', 's'))

pts = [(0, 3), (1, -1.6), (2, 1.3), (3, -1.0), (4, .8), (5, -.55), (6, .38), (7, -.25), (8, .15), (9, -.09), (10, .05)]
put(CH, 'expl.3', title('More tosses, the share of heads settles near half')
    + thin(90, 100, 90, 480, INK, 3) + thin(90, 480, 740, 480, INK, 3) + thin(90, 290, 740, 290, BLUE, 3)
    + T(80, 296, '0.5', 's', 'end') + T(80, 110, '1', 's', 'end') + T(80, 490, '0', 's', 'end')
    + wl([(120 + k * 60, 290 - v * 55) for k, v in pts], RED, 4)
    + ''.join(T(x, 520, n, 's') for x, n in ((180, '10'), (330, '100'), (490, '1,000'), (660, '10,000')))
    + ''.join(thin(x, 480, x, 490, INK, 3) for x in (180, 330, 490, 660)) + T(415, 570, 'number of tosses', 's'))

put(CH, 'expl.6', title('The next coin does not remember')
    + ''.join(coin(110 + k * 100, 380, 36, 'H') for k in range(5)) + coin(610, 190, 36, '?')
    + dashed([(610, 230), (610, 340)], GREY, 3) + T(610, 140, 'in the air', 's') + T(610, 270, '1 out of 2', 't', 'start').replace('x="610"', 'x="630"')
    + T(310, 460, 'five heads so far', 's') + T(400, 540, 'heads and tails are still equally likely', 's'))

hs = 'HHHHTTHTTTHHHHHTTHHT'; ms = 'HTHTHTTHTHHTHTHTTHTH'
def strip(y, seq, col): return ''.join(rect(60 + i * 33, y, 30, 40, col if ch == 'H' else '#e8e8f0', 4) + T(75 + i * 33, y + 28, ch, 's') for i, ch in enumerate(seq))
put(CH, 'expl.7', title('Real tosses have long runs')
    + T(400, 130, 'real tosses', 't') + strip(150, hs, '#f6d57a') + T(400, 290, 'made up to look random', 't') + strip(310, ms, '#f6d57a')
    + T(400, 450, 'runs like HHHHH show up in real chance', 's') + T(400, 485, 'people avoid them when they make things up', 's'))

# ---------- entropy ----------
def mini_row(x, y, bits): return ''.join(circ(x + k * 22, y, 9, '#f2c14e' if b else '#e8e8f0') for k, b in enumerate(bits))
piles = [[r for r in itertools.product((0, 1), repeat=4) if sum(r) == n] for n in range(5)]
put(EN, 'expl.2', title('All 16 ways four coins can fall') + ''.join(
    ''.join(mini_row(55 + n * 145, 440 - i * 28, r) for i, r in enumerate(piles[n])) + T(55 + n * 145 + 33, 480, f'{n} heads', 's') + T(55 + n * 145 + 33, 530, str(len(piles[n])), 't')
    for n in range(5)) + T(400, 575, 'gold = heads, pale = tails; the middle pile is the biggest', 's'))

def jar(x, y, w, h, n, cols):
    b = f'<path class="o" d="M{x},{y} L{x},{y+h} Q{x},{y+h+14} {x+14},{y+h+14} L{x+w-14},{y+h+14} Q{x+w},{y+h+14} {x+w},{y+h} L{x+w},{y}" fill="#eaf5fb"/>'
    for k in range(n): b += circ(x + 14 + (k % cols) * ((w - 28) / max(cols - 1, 1)), y + h - 6 - (k // cols) * ((w - 28) / max(cols - 1, 1)), 6 if n > 50 else 10, '#f2c14e')
    return b
put(EN, 'expl.3', title('All heads: the odds fall away fast')
    + jar(70, 200, 180, 220, 10, 5) + jar(310, 200, 180, 220, 20, 5) + jar(550, 200, 180, 220, 100, 10)
    + T(160, 130, '10 coins', 't') + T(160, 460, '1 in 1,024', 's') + T(400, 130, '20 coins', 't') + T(400, 460, '1 in about 10 lakh', 's')
    + T(640, 130, '100 coins', 't') + T(640, 460, '1 in 1 followed by', 's') + T(640, 488, '30 zeros', 's') + T(400, 560, 'chance that every coin lands heads', 's'))

def tumbler(x, y, w=140, h=200): return f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-14},{y+h} L{x+14},{y+h}Z" fill="#eaf5fb"/>'
def ink(x, y, w, h, n, seed, spread):
    rnd = random.Random(seed)
    return ''.join(f'<circle cx="{x + 16 + rnd.random() * (w - 32) * spread:.0f}" cy="{y + 20 + rnd.random() * (h - 40) * spread:.0f}" r="4" fill="#5b3a8c"/>' for _ in range(n))
put(EN, 'expl.6', title('Spreading out has far more ways')
    + ''.join(tumbler(70 + k * 250, 150) + ink(70 + k * 250, 150, 140, 200, 70, k, sp) for k, sp in enumerate((.18, .55, 1)))
    + T(140, 400, 'a drop of ink', 's') + T(390, 400, 'half spread', 's') + T(640, 400, 'fully spread', 's')
    + T(640, 440, 'nearly every arrangement', 's') + T(640, 468, 'looks like this', 's') + thin(210, 250, 310, 250, INK, 3) + thin(460, 250, 560, 250, INK, 3))

put(EN, 'expl.12', title('Earth: one in, about twenty out')
    + circ(150, 300, 55, '#ffd84a') + ''.join(thin(150 + math.cos(a) * 70, 300 + math.sin(a) * 70, 150 + math.cos(a) * 88, 300 + math.sin(a) * 88, '#f2a516', 5) for a in [k * math.pi / 6 for k in range(12)])
    + barrow(235, 300, 330, 300, '#f2c14e', 18) + circ(420, 300, 90, '#4aa3df') + el(395, 280, 34, 20, GREEN, -20) + el(450, 330, 26, 14, GREEN, 30)
    + ''.join(f'<g transform="translate({420 + 92 * math.sin(math.radians(a)):.0f} {300 - 92 * math.cos(math.radians(a)):.0f}) rotate({a - 90})">{thin(0, 0, 70, 0, RED, 3)}{poly([(70, -6), (84, 0), (70, 6)], RED)}</g>' for a in range(20, 161, 7))
    + T(150, 400, 'sunlight', 's') + T(420, 440, 'Earth', 's') + T(640, 150, 'about twenty', 's') + T(640, 176, 'thin heat rays leave', 's') + T(400, 540, 'one thick ray in, many thin ones out: energy in = energy out', 's'))

put(EN, 'expl.17', title('A heat engine always wastes some heat')
    + rect(250, 90, 300, 70, RED, 10) + T(400, 135, 'hot', 't') + rect(250, 440, 300, 70, BLUE, 10) + T(400, 485, 'cold', 't')
    + rect(310, 230, 180, 140, '#e8e8ee', 12) + T(400, 308, 'engine', 't')
    + barrow(400, 165, 400, 225, ORG, 20) + T(360, 200, 'heat in', 's', 'end')
    + barrow(495, 300, 600, 300, GREEN, 10) + circ(660, 300, 44, '#fff') + ''.join(thin(660, 300, 660 + math.cos(a) * 44, 300 + math.sin(a) * 44, INK, 4) for a in [k * math.pi / 3 for k in range(6)]) + T(660, 380, 'work', 's')
    + barrow(400, 375, 400, 435, '#d0603a', 10) + T(360, 410, 'waste heat', 's', 'end'))

# ---------- order and chaos ----------
def lorenz(x, y, z, steps, dt=.01):
    pts = []
    for _ in range(steps):
        dx, dy, dz = 10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z
        x, y, z = x + dx * dt, y + dy * dt, z + dz * dt; pts.append((x, y, z))
    return pts
LZ = lorenz(1, 1, 1, 4000)
put(OC, 'expl.8', title('The Lorenz attractor: one line, two wings')
    + wl([(400 + x * 15, 560 - z * 9) for x, y, z in LZ[200:]], BLUE, 2) + dot(400 + LZ[-1][0] * 15, 560 - LZ[-1][2] * 9, 9, RED)
    + T(400, 585, 'the moving point never repeats and never leaves', 's'))

ra, rb = lorenz(1, 1, 1, 2600)[::8], lorenz(1.000001, 1, 1, 2600)[::8]
put(OC, 'expl.4', title('A tiny change in the starting number')
    + rect(60, 80, 680, 400, '#fffefa', 4) + ''.join(circ(76, 100 + k * 28, 5, '#ddd') + circ(724, 100 + k * 28, 5, '#ddd') for k in range(14))
    + thin(100, 280, 700, 280, '#cfcfcf', 2)
    + wl([(100 + i * 1.85, 280 - p[0] * 7) for i, p in enumerate(ra)], BLUE, 4) + wl([(100 + i * 1.85, 280 - p[0] * 7) for i, p in enumerate(rb)], RED, 3)
    + T(100, 520, 'start 0.506', 's', 'start') + T(700, 520, 'start 0.506127', 's', 'end') + T(400, 565, 'two runs that begin almost alike end up far apart', 's'))

put(OC, 'expl.1', title('Two marbles a hair apart on a dome')
    + '<path class="o" d="M70,540 Q400,40 730,540Z" fill="#c9ced8"/>'
    + circ(392, 148, 13, RED) + circ(408, 148, 13, BLUE)
    + f'<path d="M380,150 Q300,260 170,470" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round" marker-end="url(#a)"/>'
    + f'<path d="M420,150 Q500,260 630,470" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round" marker-end="url(#a)"/>'
    + T(400, 590, 'a tiny gap at the top, a huge gap at the bottom', 's'))

def dbl(t1, t2, steps, dt=.004, l1=1, l2=1):
    g_, m1, m2, w1, w2, pts = 9.8, 1, 1, 0, 0, []
    def acc(a1, a2, w1, w2):
        d = a1 - a2; den = 2 * m1 + m2 - m2 * math.cos(2 * d)
        e1 = (-g_ * (2 * m1 + m2) * math.sin(a1) - m2 * g_ * math.sin(a1 - 2 * a2) - 2 * math.sin(d) * m2 * (w2 * w2 * l2 + w1 * w1 * l1 * math.cos(d))) / (l1 * den)
        e2 = (2 * math.sin(d) * (w1 * w1 * l1 * (m1 + m2) + g_ * (m1 + m2) * math.cos(a1) + w2 * w2 * l2 * m2 * math.cos(d))) / (l2 * den)
        return e1, e2
    for _ in range(steps):
        e1, e2 = acc(t1, t2, w1, w2); w1 += e1 * dt; w2 += e2 * dt; t1 += w1 * dt; t2 += w2 * dt
        pts.append((l1 * math.sin(t1) + l2 * math.sin(t2), l1 * math.cos(t1) + l2 * math.cos(t2), l1 * math.sin(t1), l1 * math.cos(t1)))
    return pts
D1, D2 = dbl(2.0, 2.0, 2800), dbl(2.0, 2.0001, 2800)
tip = lambda D, col: wl([(400 + 135 * p[0], 250 + 135 * p[1]) for p in D[::6]], col, 3)
put(OC, 'expl.3', title('A double pendulum: two almost identical starts')
    + tip(D2, RED) + tip(D1, BLUE) + circ(400, 250, 7, INK)
    + T(400, 580, 'the paths of the lower tip start together, then part', 's'))

# ---------- momentum ----------
MO = 'sci.motion.momentum.L4'
ball = lambda x, y, r=24: circ(x, y, r, '#e8593b') + f'<path d="M{x-r*.7:.0f},{y-r*.3:.0f} Q{x},{y-r*.1:.0f} {x+r*.7:.0f},{y-r*.3:.0f}" fill="none" stroke="#fff" stroke-width="3"/>'
bat = lambda x, y, rot: g(rect(-22, -110, 44, 150, '#e0b36a', 8) + rect(-7, 40, 14, 60, '#8a6a4a', 5), x, y, 1, rot)
put(MO, 'expl.4', title('Force acts only at the touch')
    + dashed([(40, 470), (110, 360), (170, 310), (225, 300)], GREY, 3) + ball(250, 300) + barrow(285, 300, 365, 290, GREEN, 8)
    + T(190, 230, 'no push here', 't') + T(325, 345, 'momentum', 's')
    + bat(640, 410, 30) + ball(625, 344) + barrow(470, 285, 592, 335, ORG, 12) + T(480, 245, 'force at the touch', 's')
    + T(400, 560, 'in the air the ball keeps its momentum; only the bat changes it', 's'))

put(MO, 'expl.10', title('A carrom strike, seen from above')
    + rect(120, 80, 560, 450, '#e8c27a', 12) + ''.join(circ(x, y, 24, '#3a2a1a') for x, y in ((140, 100), (660, 100), (140, 510), (660, 510)))
    + circ(380, 260, 22, '#f6f1e6') + circ(400, 304, 26, '#e8593b') + circ(400, 470, 26, 'none').replace('class="o"', 'class="o" stroke-dasharray="6 6"')
    + barrow(400, 438, 400, 345, GREEN, 8) + barrow(375, 240, 300, 110, ORG, 10) + barrow(430, 290, 540, 245, GREEN, 10)
    + T(250, 105, 'coin', 's') + T(580, 235, 'striker', 's') + T(400, 575, 'off-centre hit: the two leave in different directions', 's'))

put(MO, 'expl.11', title('Sticking or bouncing')
    + T(200, 105, 'clay balls', 't') + T(600, 105, 'steel balls', 't') + thin(400, 90, 400, 540, GREY, 3)
    + T(20, 150, 'before', 's', 'start') + T(20, 340, 'after', 's', 'start')
    + circ(110, 200, 36, '#c9733a') + barrow(150, 200, 195, 200, GREEN, 8) + barrow(300, 200, 255, 200, GREEN, 8) + circ(340, 200, 36, '#c9733a')
    + circ(200, 400, 44, '#c9733a') + circ(236, 400, 44, '#c9733a') + ''.join(wl([(160 + k * 40 + (j % 2) * 10, 350 - j * 10) for j in range(4)], ORG, 3) for k in range(3)) + T(222, 480, 'stuck, still, a little warm', 's')
    + circ(510, 200, 36, STEEL) + barrow(550, 200, 595, 200, GREEN, 8) + barrow(700, 200, 655, 200, GREEN, 8) + circ(740, 200, 36, STEEL)
    + circ(560, 400, 36, STEEL) + barrow(520, 400, 470, 400, GREEN, 8) + circ(650, 400, 36, STEEL) + barrow(690, 400, 740, 400, GREEN, 8) + T(615, 480, 'bounce apart', 's'))

def pair(top, label, before, after): return T(400, top + 45, label, 's') + rect(70, top, 260, 120, '#fff', 12) + before + T(400, top + 90, '=', 't') + rect(470, top, 260, 120, '#fff', 12) + after
put(MO, 'expl.16', title('Different sharing, same total')
    + T(200, 105, 'before', 's') + T(600, 105, 'after', 's')
    + pair(120, 'energy', bars(120, 230, ((90, ORG, ''), (45, ORG, '')), 40, 20) + T(260, 190, '6', 't'), bars(520, 230, ((30, ORG, ''), (105, ORG, '')), 40, 20) + T(660, 190, '6', 't'))
    + pair(270, 'momentum', bars(120, 380, ((75, BLUE, ''), (60, BLUE, '')), 40, 20) + T(260, 340, '9', 't'), bars(520, 380, ((15, BLUE, ''), (120, BLUE, '')), 40, 20) + T(660, 340, '9', 't'))
    + pair(420, 'charge', ''.join(T(130 + k * 45, 480, '+' if k < 3 else '-', 't') for k in range(4)) + T(200, 520, 'net +2', 's'), ''.join(T(570 + k * 45, 480, '+', 't') for k in range(2)) + T(600, 520, 'net +2', 's')))

# ---------- speed ----------
SPD = 'sci.motion.speed.L4'
rungs = [('a continent drifts', 'a few cm a year', 30), ('a fingernail grows', 'about 3 mm a month', 60), ('a snail', 'about 1 mm a second', 90), ('a walker', 'about 1.4 m a second', 120),
         ('sound in air', '343 m a second', 150), ('the space station', '7.7 km a second', 180), ('Earth round the Sun', '30 km a second', 210), ('light', '300,000 km a second', 240)]
COLS = ['#e8d8b0', '#f4c6b0', '#c9e4b0', '#bfe3f5', '#f6d57a', '#d8c6f0', '#f4a6b8', '#ffd84a']
put(SPD, 'expl.3', title('A ladder of speeds: each rung far faster')
    + ''.join(T(270, 507 - i * 52, n, 's', 'end') + rect(290, 480 - i * 52, w, 40, COLS[i], 6) + T(w + 305, 507 - i * 52, v, 's', 'start') for i, (n, v, w) in enumerate(rungs)))

pts = [(60, 470), (140, 440), (230, 360), (330, 250), (400, 170), (480, 130), (560, 190), (640, 330), (740, 440)]
put(SPD, 'expl.4', title('Top speed rises with size, then falls')
    + thin(60, 500, 60, 100, INK, 3) + thin(60, 500, 750, 500, INK, 3) + T(60, 90, 'top speed', 's', 'start') + T(750, 535, 'body size', 's', 'end')
    + f'<path d="M60,480 C200,470 260,360 330,250 S460,100 500,120 S650,300 750,440" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/>'
    + ''.join(circ(x, y, 12, c) + T(x, y - 22 if k != 0 else y - 22, n, 's') for k, (x, y, n, c) in enumerate(((100, 468, 'beetle', '#8a6a4a'), (210, 410, 'mouse', '#c9c4b8'), (500, 125, 'cheetah', '#f2c14e'), (640, 298, 'elephant', GREY), (735, 430, 'whale', '#4a7db8'))))
    )

def phone(x, y): return rect(x - 22, y - 36, 44, 72, '#2a2f45', 8) + rect(x - 16, y - 28, 32, 50, '#9cc9ec', 3)
def tower(x, y): return poly([(x - 28, y + 60), (x, y - 60), (x + 28, y + 60)], '#c9ced8') + line([(x - 14, y + 20), (x + 14, y + 20)], 3) + circ(x, y - 66, 8, RED)
def satellite(x, y): return rect(x - 18, y - 14, 36, 28, '#e8e8ee', 4) + rect(x - 70, y - 8, 46, 16, BLUE, 2) + rect(x + 24, y - 8, 46, 16, BLUE, 2)
bands = [('radio', 200, '#c9ced8'), ('microwave', 140, '#f4c6b0'), ('infrared', 130, '#e8593b'), ('', 36, 'url(#rb)'), ('UV', 90, '#9b6bd4'), ('X-ray', 134, '#4a7db8')]
xs = [sum(b[1] for b in bands[:k]) + 35 for k in range(len(bands))]
put(SPD, 'expl.7', title('All light: one family, one speed in space')
    + '<defs><linearGradient id="rb"><stop offset="0" stop-color="#e8593b"/><stop offset=".25" stop-color="#f6c744"/><stop offset=".5" stop-color="#7ab648"/><stop offset=".75" stop-color="#4aa3df"/><stop offset="1" stop-color="#7a4ad4"/></linearGradient></defs>'
    + ''.join(rect(x, 100, w, 90, c, 0) + (T(x + w / 2, 152, n, 's') if n else '') for x, (n, w, c) in zip(xs, bands))
    + T(35, 86, 'long waves', 's', 'start') + T(765, 86, 'short waves', 's', 'end') + thin(xs[3] + 18, 190, xs[3] + 18, 225, INK, 3) + T(xs[3] + 18, 252, 'visible: a thin slice', 's')
    + phone(120, 400) + tower(400, 410) + satellite(670, 330) + dashed([(145, 380), (370, 360)], BLUE, 4) + dashed([(425, 360), (630, 340)], BLUE, 4)
    + T(120, 480, 'phone', 's') + T(400, 520, 'tower', 's') + T(670, 400, 'satellite', 's') + T(400, 575, 'radio waves carry calls and signals', 's'))

# ---------- more order and chaos ----------
def jar2(x, y, nuts_top):
    b = f'<path class="o" d="M{x},{y} L{x},{y+260} Q{x},{y+280} {x+20},{y+280} L{x+160},{y+280} Q{x+180},{y+280} {x+180},{y+260} L{x+180},{y}" fill="#eaf5fb"/>'
    rnd = random.Random(3)
    lo, hi = (y + 75, y + 262) if nuts_top else (y + 55, y + 215)
    for _ in range(160):
        cx, cy = x + 14 + rnd.random() * 152, lo + rnd.random() * (hi - lo)
        b += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="7" ry="3.5" fill="#fffdf0" stroke="#bbb" stroke-width="1" transform="rotate({rnd.randrange(180)} {cx:.0f} {cy:.0f})"/>'
    return b + ''.join(el(x + 35 + k * 55, y + (38 if nuts_top else 240), 22, 17, '#a9794a', 10) for k in range(3))
put(OC, 'expl.11', title('Shake the jar: the big nuts rise')
    + jar2(110, 160, False) + jar2(510, 160, True) + barrow(330, 300, 470, 300, ORG, 12) + T(400, 270, 'shake', 's')
    + T(200, 480, 'before: nuts under the rice', 's') + T(600, 480, 'after: nuts on top', 's') + T(400, 560, 'groundnuts and rice, shaken', 's'))

LX = 190
put('sci.light.what-is-light.L4', 'expl.2', title('Light spreads out: same rays, bigger patch')
    + circ(LX, 300, 170, '#fffaf0').replace('class="o"', 'class="o" stroke-dasharray="10 8"') + circ(LX, 300, 85, '#fffaf0').replace('class="o"', 'class="o" stroke-dasharray="10 8"')
    + ''.join(thin(LX, 300, LX + 580 * math.cos(math.radians(a)), 300 + 580 * math.sin(math.radians(a)), '#f2a516', 4) for a in (-14, -5, 5, 14))
    + ''.join(f'<path d="M{LX + r * math.cos(math.radians(-14)):.0f},{300 + r * math.sin(math.radians(-14)):.0f} A{r},{r} 0 0 1 {LX + r * math.cos(math.radians(14)):.0f},{300 + r * math.sin(math.radians(14)):.0f}" fill="none" stroke="{RED}" stroke-width="12"/>' for r in (85, 170))
    + circ(LX, 300, 20, '#ffd84a') + T(LX, 345, 'lamp', 's')
    + T(560, 130, 'inner patch: bright', 's') + thin(480, 150, 290, 285, INK, 2)
    + T(560, 500, 'outer patch: 4 times the area, dimmer', 's')
    + T(400, 565, 'twice as far, the same light covers four times the area', 's'))

days = [(k % 7, k // 7) for k in range(28)]
rain = set(random.Random(5).sample(range(28), 12))
def wx(cx, cy, wet): return (g(circ(0, 0, 11, YEL) + ''.join(thin(math.cos(a) * 15, math.sin(a) * 15, math.cos(a) * 21, math.sin(a) * 21, '#f2a516', 3) for a in [k * math.pi / 4 for k in range(8)]), cx, cy)
                             if not wet else g(el(0, -2, 17, 10, '#9aa8b8') + ''.join(thin(-8 + k * 8, 10, -11 + k * 8, 20, BLUE, 3) for k in range(3)), cx, cy))
mm = (20, 20, 40, 120, 270, 700, 650, 400, 300, 300, 170, 40)
put(OC, 'expl.7', title('Day by day: no pattern. Month by month: a clear shape')
    + rect(30, 90, 330, 370, '#fffefa', 6) + ''.join(wx(65 + c * 44, 130 + r * 60, (r * 7 + c) in rain) for c, r in days)
    + T(195, 495, 'each day: rain or sun?', 's')
    + thin(440, 460, 760, 460, INK, 3) + ''.join(rect(445 + k * 26, 460 - v * .32, 20, v * .32, BLUE if k != 5 else '#1f6fa8', 2) + T(455 + k * 26, 482, 'JFMAMJJASOND'[k], 's') for k, v in enumerate(mm))
    + T(600, 130, 'monthly rain, Kochi', 's') + T(560, 232, 'wettest: June', 's', 'end') + T(400, 570, 'the same weather, looked at two ways', 's'))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

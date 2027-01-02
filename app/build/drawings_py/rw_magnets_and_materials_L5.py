"""The pictures of sci.magnets.magnets-and-materials.L5: cards, steps, things needed, flashcards and a few more.
python3 app/build/drawings_py/rw_magnets_and_materials_L5.py <out dir>   writes <key>.svg; render with render_svg.js, add with
app/build/add_drawing.py. Everywhere: N red, S blue, iron grey-blue, copper orange, chromium green, nickel yellow, arrow in a ball = where that tiny magnet points."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
from people_scene import person
O = sys.argv[1]
N, S, RED, BLUE, WHITE, SKIN, WOOD, GREY, PAPER = '#e0483a', '#3f7fd0', '#d23c2a', '#2f6fb5', '#ffffff', '#b9744a', '#d8b07a', '#cdd3de', '#fffdf5'
FE, CU, CR, NI, ZN, MN, AL, CB = '#9db0cc', '#e08a3c', '#7fbf7a', '#f0cf3f', '#d9d4c5', '#b78ad0', '#dfe6ee', '#3a3f55'
GOLD, SILV, BRASS = '#e8b83a', '#d5dbe5', '#e0b23c'
def save(key, title, body, foot=None):
    t = big(400, 52, title, 34 if len(title) < 40 else 28) if title else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + (big(400, 578, foot, 27 if len(foot) < 50 else 24, TEAL) if foot else '')))
def arrow(x1, y1, x2, y2, col=RED, w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = 12 + w; p = lambda d: (round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def turn(b, x, y, a): return f'<g transform="rotate({a} {x} {y})">{b}</g>'
def cross(x, y, s=22, w=9): return line([(x - s, y - s), (x + s, y + s)], w, f'stroke="{RED}"') + line([(x - s, y + s), (x + s, y - s)], w, f'stroke="{RED}"')
def tick(x, y, s=22, w=9): return line([(x - s, y), (x - s * .2, y + s * .8), (x + s, y - s * .8)], w, 'stroke="#2e9a5b"')
def q(x, y, s=70, col=RED): return big(x, y, '?', s, col)
def table(y=440): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{WOOD}"/>' + line([(0, y), (800, y)], 4)
def bar(x, y, w=170, h=50, up=False):  # a bar magnet; up: standing, N at the bottom
    if up: return rect(x - h / 2, y - w / 2, h, w / 2, S, 4) + rect(x - h / 2, y, h, w / 2, N, 4) + big(x, y - w / 4 + 10, 'S', 28, WHITE) + big(x, y + w / 4 + 10, 'N', 28, WHITE)
    return rect(x - w / 2, y - h / 2, w / 2, h, N, 4) + rect(x, y - h / 2, w / 2, h, S, 4) + big(x - w / 4, y + 10, 'N', 28, WHITE) + big(x + w / 4, y + 10, 'S', 28, WHITE)
def hand(x, y):  # a hand from above that holds a magnet standing up; the lower end of the magnet is at y
    return bar(x, y - 55, 110, 44, True) + rect(x - 30, y - 250, 60, 90, '#4f9d8f', 8) + rect(x - 22, y - 168, 44, 50, SKIN, 14) + rect(x - 36, y - 130, 22, 62, SKIN, 11) + rect(x + 14, y - 130, 22, 62, SKIN, 11)
def nail(x, y, L=170, a=0):  # head at the left / top after a turn of 90
    return turn(rect(x - L / 2, y - 16, 10, 32, FE, 3) + poly([(x - L / 2 + 10, y - 7), (x + L / 2 - 20, y - 7), (x + L / 2, y), (x + L / 2 - 20, y + 7), (x - L / 2 + 10, y + 7)], FE), x, y, a)
def clip(x, y, s=1, a=0): return turn(path(f'M{x - 12 * s},{y + 18 * s} V{y - 22 * s} a12,12 0 0 1 {24 * s},0 V{y + 26 * s} a9,9 0 0 1 {-18 * s},0 V{y - 14 * s} a6,6 0 0 1 {11 * s},0 V{y + 14 * s}', w=4 * max(s, .8)), x, y, a)
def pin(x, y, a=0): return turn(rect(x + 50, y - 16, 30, 32, FE, 8) + path(f'M{x + 52},{y - 9} H{x - 60} a10,10 0 1 0 0,18 H{x + 52}', w=5), x, y, a)
def coin(x, y, v, r=46):
    c = {1: SILV, 2: SILV, 5: GOLD, 10: GOLD}.get(v, SILV)
    return circ(x, y, r, c) + (circ(x, y, r * .66, SILV) if v == 10 else circ(x, y, r * .82, c).replace('class="o"', f'stroke="{INK}" stroke-width="1.5"')) + (big(x, y + r * .25, str(v), r * .7) if v else '')
def old2(x, y, r=60, v='2', yr=''):
    p = [(round(x + r * math.sin(2 * math.pi * k / 11), 1), round(y - r * math.cos(2 * math.pi * k / 11), 1)) for k in range(11)]
    return poly(p, SILV) + big(x, y + r * (.15 if yr else .28), v, r * .75) + (big(x, y + r * .68, yr, 24) if yr else '')
def side(x, y, c=SILV, w=90, h=16): return rect(x - w / 2, y - h, w, h, c, 7)
def plate(x, y, w=230): return path(f'M{x - w / 2},{y - 22} Q{x - w / 2 + 20},{y} {x - w / 2 + 50},{y} H{x + w / 2 - 50} Q{x + w / 2 - 20},{y} {x + w / 2},{y - 22} Z', f=SILV, w=5)
def topplate(x, y, r=70): return circ(x, y, r, SILV) + circ(x, y, r * .72, '#e6eaf1')
def spoon(x, y, L=260, a=0, c=SILV): return turn(rect(x - L / 2 + 60, y - 9, L - 60, 18, c, 9) + el(x - L / 2 + 38, y, 42, 28, c) + el(x - L / 2 + 38, y, 30, 17, '#eef1f6'), x, y, a)
def key(x, y, s=1): return g(rect(20, -7, 90, 14, BRASS, 4) + rect(84, 4, 10, 20, BRASS, 2) + rect(100, 4, 9, 15, BRASS, 2) + circ(0, 0, 26, BRASS) + circ(-4, 0, 10, '#fff6e0'), x - 40 * s, y, s)
def bell(x, y, s=1): return g(f'<path class="o" d="M-40,30 Q-28,18 -26,-8 Q-22,-40 0,-40 Q22,-40 26,-8 Q28,18 40,30 Z" fill="{BRASS}"/>' + circ(0, 38, 9, BRASS) + circ(0, -48, 9, BRASS), x, y, s)
def lamp(x, y, s=1, c=BRASS, flame=True): return g(rect(-44, 62, 88, 14, c, 5) + rect(-8, -6, 16, 70, c, 3) + f'<path class="o" d="M-62,-30 H74 Q60,2 0,2 Q-50,2 -62,-30Z" fill="{c}"/>' + (f'<path class="o" d="M70,-34 q-14,-22 2,-44 q16,22 -2,44Z" fill="#f5a524"/>' if flame else ''), x, y, s)
def wire(x, y, s=1): return ''.join(g(f'<ellipse cx="{k * 17}" cy="0" rx="15" ry="34" fill="none" stroke="{INK}" stroke-width="11"/><ellipse cx="{k * 17}" cy="0" rx="15" ry="34" fill="none" stroke="{CU}" stroke-width="6"/>', x, y, s) for k in (-2, -1, 0, 1, 2))
def foil(x, y, r=42, seed=1):
    R = random.Random(seed); p = [(round(x + r * R.uniform(.84, 1.05) * math.cos(k * math.pi / 7), 1), round(y + r * R.uniform(.84, 1.05) * math.sin(k * math.pi / 7), 1)) for k in range(14)]
    return poly(p, AL) + ''.join(line([(x + R.uniform(-.6, .6) * r, y + R.uniform(-.6, .6) * r), (x + R.uniform(-.6, .6) * r, y + R.uniform(-.6, .6) * r)], 2) for _ in range(6))
def sheet(x, y, w=90, h=70): return poly([(x - w / 2, y - h / 2 + 8), (x + w / 2 - 6, y - h / 2), (x + w / 2, y + h / 2 - 6), (x - w / 2 + 8, y + h / 2)], AL) + line([(x - w * .25, y - h * .25), (x + w * .1, y + h * .1)], 2) + line([(x + w * .1, y - h * .25), (x + w * .3, y + h * .2)], 2)
def tumbler(x, y, s=1): return g(f'<path class="o" d="M-46,-60 H46 L36,60 H-36Z" fill="{SILV}"/>' + line([(-45, -46), (45, -46)], 3), x, y, s)
def tawa(x, y, r=46): return rect(x + r - 6, y - 8, 62, 16, '#3d4152', 7) + circ(x, y, r, '#4a4f63') + circ(x, y, r * .78, '#5b6178')
def cap(x, y, r=34): return ''.join(circ(round(x + r * math.cos(k * math.pi / 6), 1), round(y + r * math.sin(k * math.pi / 6), 1), 7, '#d8584a') for k in range(12)) + circ(x, y, r, '#d8584a')
def can(x, y): return rect(x - 26, y - 40, 52, 80, '#8ec7e8', 8) + line([(x - 26, y - 28), (x + 26, y - 28)], 3)
def book(x, y, s=1): return g(rect(-44, -56, 88, 112, '#4aa3dd', 8) + rect(-22, -36, 52, 26, WHITE, 3) + ''.join(dot(-44, k, 5) for k in (-40, -20, 0, 20, 40)), x, y, s)
def pencil(x, y, a=-30, s=1): return turn(g(rect(-60, -9, 100, 18, '#f2c230', 3) + poly([(40, -9), (66, 0), (40, 9)], '#f6e2bd') + rect(-74, -9, 15, 18, '#e88a9a', 3), x, y, s), x, y, a)
def ruler(x, y, w=230, h=40, n=10, up=False):  # marks are 1 cm apart
    b = rect(x, y, w, h, '#ffe08a', 4) + ''.join(line([(x + w * k / n, y), (x + w * k / n, y + (15 if k % 5 else 24))], 2.5) for k in range(1, n))
    return turn(b, x, y, -90) if up else b
def bolt(x, y, L=170): return rect(x - L / 2, y - 26, 26, 52, FE, 4) + rect(x - L / 2 + 26, y - 14, L - 26, 28, FE, 4) + ''.join(line([(x + k, y - 14), (x + k - 6, y + 14)], 2.5) for k in range(0, int(L / 2), 12))
def wrapped(x, y, t, a=0, L=200, h=46): return turn(rect(x - L / 2, y - h / 2, L, h, '#f3e7c6', 8) + line([(x - L / 2 + 26, y - h / 2), (x - L / 2 + 26, y + h / 2)], 2.5) + line([(x + L / 2 - 26, y - h / 2), (x + L / 2 - 26, y + h / 2)], 2.5), x, y, a) + big(x, y + 11, t, 32)
def magn(x, y, s=1): return g(line([(28, 28), (62, 62)], 14) + circ(0, 0, 40, '#dff1fb'), x, y, s)
def cup(x, y, c='#6fa8dc', s=1): return g(f'<path class="o" d="M-40,-40 H40 L30,40 H-30Z" fill="{c}"/>', x, y, s)
def washer(x, y, r=40): return circ(x, y, r, '#b4bccb') + circ(x, y, r * .42, '#fff6e0')
def bowl(x, y, s=1, c='#c98a4b'): return g(f'<path class="o" d="M-90,-30 H90 Q80,50 0,50 Q-80,50 -90,-30Z" fill="{c}"/>', x, y, s)
def beans(x, y, n, sp=24): return ''.join(el(x + (k % 5) * sp, y + (k // 5) * 20, 9, 6.5, '#9a4b2c', 20) for k in range(n))
def slip(x, y, t, w=110, h=56, c=None): return rect(x - w / 2, y - h / 2, w, h, c or {'YES': '#cfeccb', 'NO': '#f7c9c0'}.get(t, PAPER), 6) + (big(x, y + 10, t, 28) if t else '')
def sarrow(x, y, a, L, col=INK, w=4):
    t = math.radians(a - 90); c, s_ = math.cos(t), math.sin(t); x2, y2 = x + L * c, y + L * s_; h = 9 + w; p = lambda d: (round(x2 - h * math.cos(t + d), 1), round(y2 - h * math.sin(t + d), 1)); st = f'stroke="{col}"'
    return line([(round(x - L * c, 1), round(y - L * s_, 1)), (round(x2, 1), round(y2, 1))], w, st) + line([p(.6), (round(x2, 1), round(y2, 1)), p(-.6)], w, st)
def atom(x, y, r, c, a=None, w=4): return circ(x, y, r, c) + (sarrow(x, y, a, r * .6, INK, w) if a is not None else '')
MIX = [20, 200, 95, 310, 150, 250, 45, 175, 290, 120, 340, 220, 70, 265, 10, 135]
def rows(x, y, nx, ny, r, angs, c=FE, tight=False, w=4):  # balls in rows; tight: every second row moved half a ball
    b, k = '', 0
    for j in range(ny):
        for i in range(nx):
            b += atom(round(x + 2 * r * i + (r if tight and j % 2 else 0), 1), round(y + 2 * r * j * (.866 if tight else 1), 1), r, c(i, j) if callable(c) else c, angs[k % len(angs)] if angs else None, w); k += 1
    return b
def zoom(cx, cy, R, inner, fx=None, fy=None):
    i = f'z{int(cx)}{int(cy)}{int(R)}'
    l = dashed([(fx, fy), (cx - R * .7, cy - R * .7)]) + dashed([(fx, fy), (cx - R * .7, cy + R * .7)]) if fx is not None else ''
    return l + f'<clipPath id="{i}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{R}" fill="{PAPER}"/><g clip-path="url(#{i})">{inner}</g><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="5"/>'
def recipe(x, y, w, parts, h=40):  # a bar cut into parts: (share, colour, label)
    b, t = '', sum(p[0] for p in parts)
    for s_, c, l in parts:
        k = w * s_ / t; b += f'<rect x="{x:.1f}" y="{y}" width="{k:.1f}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="3"/>' + ('' if not l else big(x + k / 2, y + h / 2 + 8, l, min(23, round(k / (len(l) * .6)))) if k / (len(l) * .6) > 19 else big(x + k, y + h + 24, l, 23, INK, 'end')); x += k
    return b
def tab(x, y, cols, rh, data, fs=24, head=True):
    b = ''
    for j, r_ in enumerate(data):
        cx = x
        for w, t in zip(cols, r_):
            b += f'<rect x="{cx}" y="{y + j * rh}" width="{w}" height="{rh}" fill="{"#dceefb" if head and j == 0 else PAPER}" stroke="{INK}" stroke-width="3"/>'
            if t == '+': b += tick(cx + w / 2, y + j * rh + rh / 2, 13, 6)
            elif t == '-': b += cross(cx + w / 2, y + j * rh + rh / 2, 12, 6)
            elif t: b += big(cx + w / 2, y + j * rh + rh / 2 + fs * .35, t, fs)
            cx += w
    return b
def things(key_, items):  # the things needed: (drawing, name)
    n = len(items); c = 2 if n == 4 else 3 if n < 7 else 4; r_ = -(-n // c); b = ''
    for k, (f, t) in enumerate(items):
        j, i = divmod(k, c); m = min(c, n - j * c); x = 400 + (i - (m - 1) / 2) * (760 / c); y = (300 if r_ == 1 else 175 + j * (260 if r_ == 2 else 175))
        b += f(x, y) + big(x, y + (105 if r_ < 3 else 84), t, 25 if c < 4 else 23)
    save(key_, 'What you need', b)
COINS = lambda x, y: coin(x - 50, y, 1, 34) + coin(x + 26, y - 20, 2, 34) + coin(x - 10, y + 40, 5, 34) + coin(x + 62, y + 32, 10, 34)
CLIPS = lambda x, y: clip(x - 40, y, 1.1) + clip(x, y, 1.1) + clip(x + 40, y, 1.1)
BP = lambda x, y: book(x - 30, y) + pencil(x + 50, y + 10, -60, .8)
MAG = lambda x, y: bar(x, y, 150, 46)

# ---- opening
save('hook', None, table(470) + bar(200, 150, 190, 56) + nail(150, 265, 170, 90) + tick(300, 265, 24) + bar(600, 150, 190, 56) + plate(600, 440, 260) + arrow(600, 250, 600, 350, INK, 6) + cross(690, 300, 24) + big(200, 530, 'iron nail: held', 32) + big(600, 530, 'steel plate: not held', 32))
save('intro', None, table(330) + bar(400, 120, 200, 56) + q(400, 260, 90) + ''.join(coin(130 + 180 * k, 430, v, 64) for k, v in enumerate((1, 2, 5, 10))) + big(400, 560, 'Which of these will the magnet lift?', 32))
save('summary', None, table(330) + tab(470, 60, [110, 90, 90], 56, [['thing', 'guess', 'test'], ['', '', ''], ['', '', ''], ['', '', '']]) + hand(210, 300) + ''.join(coin(130 + 180 * k, 455, v, 62) for k, v in enumerate((1, 2, 5, 10))))
save('roots.0', 'One atom alone, and very many together', atom(190, 260, 60, FE, 0, 7) + big(190, 400, 'one iron atom', 30) + big(190, 438, 'You notice nothing.', 27) + arrow(290, 260, 380, 260, TEAL) + zoom(590, 260, 165, rows(430, 105, 9, 9, 20, [0], w=3)) + big(590, 478, 'very many, lined up', 30) + big(590, 516, 'The magnet pulls hard.', 27))
# ---- cards
save('expl.0.0', None, line([(400, 40), (400, 560)], 3) + nail(200, 220, 230) + nail(200, 320, 230) + big(200, 110, 'two nails', 34) + big(200, 450, 'no pull', 34, RED) + bar(600, 190, 210, 60) + nail(545, 325, 200, 90) + big(600, 110, 'a magnet and a nail', 34) + big(600, 480, 'The nail hangs on.', 34, TEAL))
save('expl.0.1', None, line([(400, 40), (400, 560)], 3) + bar(200, 120, 210, 56) + nail(150, 245, 190, 90) + turn(nail(0, 0, 90), 0, 0, 90).replace('<g transform="rotate(90 0 0)">', '<g transform="translate(150 393) rotate(90)">') + big(272, 250, 'nail', 30) + big(250, 400, 'pin', 30) + big(200, 510, 'While they touch', 32) + bar(600, 120, 210, 56) + arrow(745, 185, 745, 90) + nail(545, 290, 190, 90) + f'<g transform="translate(560 455) rotate(20)">{nail(0, 0, 90)}</g>' + arrow(640, 380, 640, 450) + big(600, 535, 'Magnet away: the pin drops', 28))
save('expl.0.2', None, ''.join(rect(25 + 255 * k, 90, 240, 400, PAPER, 14) for k in range(3)) + bar(145, 230, 180, 54) + nail(400, 200, 180) + pin(395, 300) + spoon(655, 200, 200, 0, '#c99a5b') + wire(655, 310) + ''.join(big(145 + 255 * k, 430 + 36 * j, t, 27) for k, tt in enumerate((('magnet',), ('magnetic', 'material'), ('non-magnetic',))) for j, t in enumerate(tt)), 'Every thing belongs to one of these three groups.')
b = bar(400, 250, 460, 90)
for x in (180, 196, 214): b += clip(x, 340, 1.1, (x - 196) * .6)
for x in (586, 604, 620): b += clip(x, 340, 1.1, (x - 604) * .6)
save('expl.1.0', None, b + clip(172, 405, 1.1) + clip(628, 405, 1.1) + clip(400, 332, 1.1) + big(180, 130, 'end: strong', 32, TEAL) + big(620, 130, 'end: strong', 32, TEAL) + big(400, 130, 'middle: weak', 32, RED) + big(400, 520, 'The ends are called poles.', 32))
steel = lambda x, y, up=False: (rect(x - 25, y - 95, 50, 190, FE, 4) if up else rect(x - 115, y - 25, 230, 50, FE, 4))
save('expl.1.1', 'The T test', line([(400, 90), (400, 540)], 3) + bar(200, 240, 190, 50, True) + steel(200, 361) + big(300, 250, 'magnet', 27) + big(200, 430, 'plain steel', 27) + big(200, 500, 'holds firmly', 34, TEAL) + steel(600, 240, True) + bar(600, 361, 230, 50) + big(715, 250, 'plain steel', 27) + big(600, 430, 'magnet', 27) + big(600, 500, 'hardly any pull', 34, RED))
b = ''
for k in range(91):
    j, i = divmod(k, 13); x, y = 62 + i * 54, 200 + j * 44; b += rect(x - 21, y - 17, 42, 34, {5: FE, 6: NI, 7: '#8fb8ea'}.get(k, '#e4e0d4'), 5)
save('expl.2.0', None, b + ''.join(slip(x, 85, t, 150, 54, c) + line([(x, 112), (62 + k * 54, 183)], 4) for x, t, c, k in ((200, 'iron', FE, 5), (386, 'nickel', NI, 6), (572, 'cobalt', '#8fb8ea', 7))), 'Each small square is one of about ninety metals.')
pipe = lambda x, y, a, L=170: turn(rect(x - L / 2, y - 13, L, 26, FE, 6), x, y, a)
save('expl.2.1', None, table(500) + line([(290, 0), (290, 70)], 7) + el(290, 105, 120, 36, '#5b6178') + big(290, 115, 'magnet', 28, WHITE) + pipe(230, 190, 80) + pipe(290, 210, 92) + pipe(345, 190, 104) + big(290, 345, 'iron pipes', 32) + arrow(430, 260, 430, 150) + wire(560, 465) + wire(640, 462) + can(720, 460) + turn(can(470, 470), 470, 470, 85) + big(600, 390, 'copper wire and cans stay', 28))
save('expl.3.0', None, lamp(150, 250, 1.3) + big(150, 400, 'brass lamp', 30) + zoom(520, 260, 200, ''.join(atom(330 + 52 * i, 70 + 52 * j, 26, ZN if (i * 7 + j * 5) % 3 == 0 else CU) for i in range(8) for j in range(8)), 190, 290) + circ(330, 520, 20, CU) + big(400, 530, 'copper', 30) + circ(540, 520, 20, ZN) + big(592, 530, 'zinc', 30))
al = lambda y, t, p: big(120, y + 28, t, 27) + recipe(235, y, 530, p)
save('expl.3.1', None, al(70, 'brass', [(70, CU, 'copper'), (30, ZN, 'zinc')]) + al(170, 'bronze', [(85, CU, 'copper'), (15, '#c7c3ea', 'tin')]) + al(270, 'steel', [(98.6, FE, 'iron'), (1.4, CB, '')]) + big(760, 340, 'a little carbon', 25, INK, 'end') + al(380, 'stainless', [(72, FE, 'iron'), (19, CR, 'chromium'), (9, NI, 'nickel')]) + big(400, 480, 'Only some kinds of stainless steel have nickel in them.', 26), 'The longer the piece, the more of it is inside.')
cr = lambda y, d, p: d + recipe(190, y, 575, p, 46)
save('expl.4.0', None, coin(105, 105, 1, 46) + coin(105, 215, 2, 46) + recipe(190, 82, 575, [(83, FE, 'iron'), (17, CR, 'chromium')], 46) + recipe(190, 192, 575, [(83, FE, 'iron'), (17, CR, 'chromium')], 46) + coin(105, 325, 5, 46) + recipe(190, 302, 575, [(75, CU, 'copper'), (20, ZN, 'zinc'), (5, NI, '')], 46) + big(765, 372, 'a little nickel', 23, INK, 'end') + coin(105, 455, 10, 52) + recipe(300, 400, 465, [(75, CU, 'copper'), (20, ZN, 'zinc'), (5, NI, '')], 46) + recipe(300, 466, 465, [(65, CU, 'copper'), (15, ZN, 'zinc'), (20, NI, 'nickel')], 46) + big(232, 432, 'ring', 27) + big(232, 498, 'centre', 27), 'Only the first two have iron. (The 10 is the kind made since 2019.)')
save('expl.4.1', None, old2(210, 220, 120, '2', '1998') + coin(590, 220, 2, 115) + big(590, 300, '2014', 24) + big(210, 395, 'eleven sides', 30) + big(590, 395, 'round', 30) + recipe(60, 430, 300, [(75, CU, 'copper'), (25, NI, 'nickel')], 46) + recipe(440, 430, 300, [(83, FE, 'iron'), (17, CR, '')], 46) + big(740, 502, 'chromium', 23, INK, 'end'), 'The same value, and two different alloys.')
nomag = lambda x, y: bar(x, y, 120, 40) + cross(x, y, 34, 9)
save('expl.5.0', None, big(40, 100, 'a steel plate', 31, INK, 'start') + recipe(40, 125, 560, [(71, FE, 'iron'), (19, CR, 'chromium'), (10, NI, 'nickel')], 64) + nomag(700, 157) + big(40, 320, 'the wire in a room heater', 31, INK, 'start') + recipe(40, 345, 560, [(80, NI, 'nickel'), (20, CR, 'chromium')], 64) + nomag(700, 377), 'Mostly a magnetic metal, and the magnet leaves it.')
b = ''
for k, (c, t) in enumerate(((CU, 'copper'), (MN, 'manganese'), (AL, 'aluminium'))): b += rect(45, 100 + 145 * k, 150, 62, c, 8) + big(120, 192 + 145 * k, t, 26) + nomag(290, 131 + 145 * k)
save('expl.5.1', None, b + arrow(390, 275, 470, 275, TEAL) + bar(630, 180, 210, 56) + rect(560, 210, 140, 70, '#c9b6c2', 6) + big(630, 330, "Heusler's alloy", 30) + big(630, 370, 'of all three', 28) + tick(630, 430, 30), 'None of the three is pulled alone. Together they are.')
e_ = lambda x, y, a: circ(x, y, 44, '#bfe3f5') + sarrow(x, y, a, 27, RED if a == 0 else BLUE, 8)
save('expl.6.0', 'Every electron is a tiny magnet', line([(430, 100), (430, 500)], 3) + e_(160, 230, 0) + e_(275, 230, 180) + big(218, 345, 'a pair', 32) + big(218, 390, 'up and down cancel', 29) + e_(610, 230, 0) + big(610, 345, 'one without a partner', 30) + big(610, 390, 'Its magnet is left over.', 29), 'The arrow shows which way the tiny magnet points.')
save('expl.6.1', None, line([(400, 60), (400, 530)], 3) + rows(110, 130, 3, 3, 44, [0], w=6) + big(200, 420, 'all the same way', 32) + big(200, 465, 'The pulls add up.', 30, TEAL) + rows(512, 130, 3, 3, 44, [0, 180, 90, 270, 45, 180, 225, 90, 270], w=6) + big(600, 420, 'different ways', 32) + big(600, 465, 'They cancel.', 30, RED), 'Each ball is one iron atom.')
def dom(cx, cy, R, regs, sel):
    b = ''
    for pts, a, c in regs:
        b += f'<polygon points="{" ".join(f"{cx + x * R},{cy + y * R}" for x, y in pts)}" fill="{c}" stroke="{INK}" stroke-width="5" stroke-dasharray="10 7"/>'
        mx, my = sel[regs.index((pts, a, c))]
        for dx, dy in ((-.13, -.1), (.13, -.1), (-.13, .12), (.13, .12)): b += sarrow(cx + (mx + dx) * R, cy + (my + dy) * R, a, 15, INK, 4)
    return b
D1 = [([(-1, -1), (0, -1), (-.1, -.1), (-1, .05)], 90, '#dbe6f5'), ([(0, -1), (1, -1), (1, -.1), (-.1, -.1)], 180, '#f7e3c4'), ([(-1, .05), (-.1, -.1), (.05, 1), (-1, 1)], 0, '#d6efd8'), ([(-.1, -.1), (1, -.1), (1, 1), (.05, 1)], 270, '#f3d5dc')]
D2 = [([(-1, -1), (-.3, -1), (-.55, -.45), (-1, -.4)], 180, '#f7e3c4'), ([(-.3, -1), (1, -1), (1, .55), (.45, 1), (-1, 1), (-1, -.4), (-.55, -.45)], 270, '#f3d5dc'), ([(1, .55), (1, 1), (.45, 1)], 0, '#d6efd8')]
save('expl.7.0', 'A nail on its own', nail(150, 300, 230) + zoom(540, 300, 200, dom(540, 300, 200, D1, [(-.48, -.45), (.42, -.5), (-.45, .45), (.45, .4)]), 170, 300), 'Each region is a domain. They point four ways and cancel.')
b = dom(540, 300, 200, D2, [(-.68, -.66), (.3, -.45), (.76, .74)]) + ''.join(sarrow(540 + x * 200, 300 + y * 200, 270, 15, INK, 4) for x, y in ((-.5, .05), (-.2, .05), (.1, .1), (.4, .1), (.7, .1), (-.5, .4), (-.2, .4), (.1, .45), (.4, .45), (-.3, .72), (0, .76), (-.2, -.3)))
save('expl.7.1', 'The same nail close to a magnet', bar(85, 180, 140, 50) + nail(160, 300, 230) + zoom(540, 300, 200, b, 180, 300) + big(85, 130, 'magnet', 27), 'The domain that points to the magnet has grown.')
b = rows(270, 150, 4, 4, 42, [0], w=6)
for i in range(4):
    for j in range(4): x, y = 270 + 84 * i, 150 + 84 * j; b += path(f'M{x - 33},{y - 18} q-7,8 0,16', w=3, col=RED) + path(f'M{x + 33},{y - 18} q7,8 0,16', w=3, col=RED)
save('expl.8.0', 'A nail on your table', b + big(400, 510, 'They shake a little, but the arrows stay in line.', 28), 'The small red curves show the shaking.')
cc = lambda x, a, c, t, u: zoom(x, 240, 115, rows(x - 100, 140, 6, 6, 21, a, c, w=4)) + big(x, 400, t, 32) + big(x, 445, u, 27)
save('expl.8.1', 'The same iron, cold, hot and cold again', cc(135, [0], FE, '30 degrees', 'pulled') + arrow(258, 240, 284, 240, TEAL, 6) + cc(400, MIX[:13], '#f08a6a', '800 degrees', 'not pulled') + arrow(523, 240, 549, 240, TEAL, 6) + cc(665, [0], FE, '30 degrees', 'pulled again'), 'Too hot for home. Scientists do this in an oven.')
P3 = lambda x, y, z: (400 + 150 * x + 75 * z, 325 - 150 * y - 50 * z)
cor = [(x, y, z) for z in (1, -1) for y in (-1, 1) for x in (-1, 1)]; b = ''
for a_, z_ in ((1, 0), (-1, 0)):
    c_ = [P3(x, y, a_) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; b += line(c_ + [c_[0]], 3)
for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): b += line([P3(x, y, 1), P3(x, y, -1)], 3)
num = 0; back = front = ''
for (x, y, z) in cor:
    num += 1; X, Y = P3(x, y, z); d = circ(X, Y, 36, FE) + big(X, Y + 10, str(num), 28); b += ''.join(dashed([P3(0, 0, 0), (X, Y)], RED, 3))
    if z == 1: back += d
    else: front += d
save('expl.9.0', 'In a nail: 8 nearest neighbours', b + back + circ(*P3(0, 0, 0), 40, '#ef7f6d') + front)
L_ = lambda cx, cy, pts, r=38: ''.join(atom(round(cx + x * 2 * r, 1), round(cy + y * 2 * r, 1), r, '#ef7f6d' if (x, y) == (0, 0) and len(pts) == 7 else FE) for x, y in pts)
hexa = [(0, 0), (1, 0), (-1, 0), (.5, .866), (-.5, .866), (.5, -.866), (-.5, -.866)]; tri = [(-.5, -.289), (.5, -.289), (0, .577)]; tri2 = [(-.5, .289), (.5, .289), (0, -.577)]
save('expl.9.1', 'The tighter packing: 12 nearest neighbours', L_(140, 290, tri) + L_(400, 290, hexa) + L_(660, 290, tri2) + big(140, 455, '3 in the gaps', 27) + big(140, 490, 'above', 27) + big(400, 455, '6 around it in the', 27) + big(400, 490, 'same layer', 27) + big(660, 455, '3 in the gaps', 27) + big(660, 490, 'below', 27), 'Three layers, seen from above and laid side by side.')
save('expl.10.0', None, coin(110, 170, 1, 66) + topplate(110, 390, 72) + recipe(220, 140, 540, [(83, FE, 'iron'), (17, CR, 'chromium')], 62) + recipe(220, 360, 540, [(71, FE, 'iron'), (19, CR, 'chromium'), (10, NI, 'nickel')], 62) + big(220, 115, 'one-rupee coin', 29, INK, 'start') + big(220, 335, 'steel plate (most kinds)', 29, INK, 'start'), 'Only the plate has nickel. (In some it is manganese.)')
b1 = ''.join(atom(60 + 74 * i, 120 + 74 * j, 27, '#cfd9ea', 0, 4) for i in range(5) for j in range(5)) + ''.join(atom(97 + 74 * i, 157 + 74 * j, 27, FE, 0, 4) for i in range(4) for j in range(4))
save('expl.10.1', None, big(200, 62, 'one-rupee coin', 33) + big(600, 62, 'steel plate', 33) + zoom(200, 270, 165, b1) + zoom(600, 270, 165, rows(435, 110, 7, 8, 27, MIX, tight=True, w=4)) + big(200, 485, '8 neighbours: lined up', 29, TEAL) + big(600, 485, '12 neighbours: all mixed up', 27, RED), 'The paler balls lie one layer deeper.')
save('expl.11.0', None, tab(30, 70, [420, 320], 110, [['The rule', 'What breaks it'], ['Silver-coloured is magnetic', ''], ['Shiny is magnetic', ''], ['Called steel is magnetic', '']], 29) + sheet(530, 235) + big(665, 245, 'foil', 28) + lamp(530, 335, .6) + big(665, 355, 'brass lamp', 28) + topplate(530, 455, 42) + big(665, 465, 'steel plate', 28), 'A magnet does not pull any of these three.')
save('expl.12.0', 'The same magnet, held in the same way', table(430) + ''.join(bar(x, 210, 130, 46, True) + arrow(x, 295, x, 350, INK, 6) for x in (150, 400, 650)) + nail(150, 400, 170) + key(400, 395) + spoon(650, 400, 200) + big(150, 485, 'nail', 30) + big(400, 485, 'key', 30) + big(650, 485, 'spoon', 30), 'Only the thing under the magnet changes.')
save('expl.12.1', None, tab(70, 90, [200, 220, 240], 84, [['thing', 'I think', 'what happened'], ['paper clip', 'yes', 'yes'], ['eraser', 'no', 'no'], ['brass key', 'yes', 'no'], ['', '', '']], 30) + pencil(650, 480, -35), 'With the key the guess was wrong. That happens, and it stays.')
cut = lambda x, y, R: circ(x, y, R, AL) + ''.join(line([(x + R * .9 * math.cos(a), y + R * .9 * math.sin(a)), (x + R * .55 * math.cos(a + .4), y + R * .55 * math.sin(a + .4))], 2) for a in [k * .7 for k in range(9)])
save('expl.13.0', None, bar(200, 130, 210, 56) + foil(200, 248, 90, 4) + big(200, 410, 'It sticks!', 32) + arrow(320, 250, 420, 250, TEAL) + cut(590, 250, 130) + rect(530, 236, 120, 28, FE, 8) + big(590, 222, 'steel coin', 26) + big(590, 430, 'the ball cut open', 30), 'The magnet pulls the coin and not the foil.')
ch = lambda x, y, inner: ''.join(f'<ellipse cx="{x + 52 * math.cos(a):.0f}" cy="{y + 62 * math.sin(a):.0f}" rx="13" ry="9" fill="{GOLD}" stroke="{INK}" stroke-width="4" transform="rotate({math.degrees(a) + 90:.0f} {x + 52 * math.cos(a):.0f} {y + 62 * math.sin(a):.0f})"/>' for a in [k * math.pi / 8 for k in range(16)])
save('expl.13.1', None, ''.join(bar(x, 120, 170, 50) + ch(x, y, 0) for x, y in ((140, 218), (400, 300), (660, 300))) + ''.join(big(x, 425, t, 28) + big(x, 462, u, 26) + big(x, 515, v, 32, c) for x, t, u, v, c in ((140, 'steel with a', 'golden coat', 'pulled', TEAL), (400, 'brass', '', 'not pulled', RED), (660, 'gold', '', 'not pulled', RED))))
save('expl.14.0', 'An MRI scanner', circ(520, 270, 185, '#e3e9f2') + circ(520, 270, 92, '#4a5573') + rect(70, 300, 560, 26, '#8ea1c4', 8) + rect(130, 326, 60, 150, '#c3cbdb', 6) + el(220, 280, 30, 26, SKIN) + rect(250, 262, 240, 40, '#7fb7a8', 18) + path('M196,268 q22,-26 50,-6', w=12) + big(560, 500, 'a very strong magnet', 28) + big(400, 560, 'The person slides in, lying still.', 27))
save('expl.14.1', None, rect(330, 70, 110, 440, '#f6ecd6', 46) + line([(330, 292), (360, 275), (385, 300), (412, 278), (440, 295)], 5, f'stroke="{RED}"') + rect(345, 170, 46, 250, '#aab4c6', 16) + ''.join(circ(368, y, 12, '#e6eaf1') + line([(361, y), (375, y)], 3) for y in (195, 235, 350, 392)) + big(210, 285, 'the break', 30) + line([(285, 282), (328, 290)], 4) + big(595, 200, 'titanium plate', 30) + line([(485, 195), (394, 195)], 4) + big(590, 400, 'screws', 30) + line([(530, 393), (384, 392)], 4))
hexs = lambda cx, cy, s_: ''.join(line([(cx + i * 1.732 * s_ + (j % 2) * .866 * s_ + s_ * math.sin(t), cy + j * 1.5 * s_ * .42 - s_ * math.cos(t) * .42) for t in [k * math.pi / 3 for k in range(7)]], 3.5) + ''.join(dot(cx + i * 1.732 * s_ + (j % 2) * .866 * s_ + s_ * math.sin(k * math.pi / 3), cy + j * 1.5 * s_ * .42 - s_ * math.cos(k * math.pi / 3) * .42, 7, CB) for k in range(6)) for i in range(3) for j in range(2))
def tet(cx, cy, L): 
    e = [(0, -1), (-.9, .25), (.35, .75), (.95, .2)]; return ''.join(line([(cx, cy), (cx + x * L, cy + y * L)], 6) for x, y in e) + ''.join(circ(cx + x * L, cy + y * L, 20, '#6a7190') for x, y in e) + circ(cx, cy, 24, CB)
save('expl.15.0', None, line([(420, 60), (420, 540)], 3) + big(205, 75, 'graphite: flat sheets', 31) + ''.join(hexs(110, 165 + 120 * k, 52) for k in range(3)) + big(610, 75, 'diamond: a net', 31) + tet(610, 280, 140) + big(610, 450, 'Each atom is tied to', 27) + big(610, 484, 'four others, all around.', 27), 'Every dot is a carbon atom.')
R_ = random.Random(5); mixc = [FE, NI] * 18; R_.shuffle(mixc)
save('expl.16.1', None, big(200, 70, 'mixed anyhow', 32) + ''.join(atom(75 + 50 * (k % 6), 130 + 50 * (k // 6), 25, c) for k, c in enumerate(mixc)) + big(600, 70, 'sorted in layers', 32) + ''.join(atom(475 + 50 * (k % 6), 130 + 50 * (k // 6), 25, FE if (k // 6) % 2 else NI) for k in range(36)) + circ(260, 500, 20, FE) + big(318, 510, 'iron', 30) + circ(460, 500, 20, NI) + big(534, 510, 'nickel', 30) + big(200, 450, 'an ordinary magnetic alloy', 26) + big(600, 450, 'a strong, lasting magnet', 26))
# ---- a1
save('setup.a1.0', None, table(0).replace('y="0" width', 'y="0" width') + ''.join(coin(115 + 190 * k, 200, v, 72) + rect(45 + 190 * k, 320, 140, 120, PAPER, 6) + big(115 + 190 * k, 358, 'I think:', 26) + line([(65 + 190 * k, 410), (165 + 190 * k, 410)], 3) for k, v in enumerate((1, 2, 5, 10))))
save('setup.a1.1', None, table(430) + hand(150, 330) + arrow(225, 250, 225, 330, INK) + arrow(265, 330, 265, 250) + side(150, 430, SILV, 110) + side(330, 430, SILV, 118) + side(500, 430, GOLD, 100) + side(670, 430, GOLD, 118) + ''.join(big(x, 480, t, 30) for x, t in ((150, '1'), (330, '2'), (500, '5'), (670, '10'))) + big(540, 200, 'Touch, then lift slowly.', 32))
save('setup.a1.2', None, tab(100, 90, [160, 220, 230], 82, [['coin', 'my guess', 'what happened'], ['1 rupee', '', ''], ['2 rupees', '', ''], ['5 rupees', '', ''], ['10 rupees', '', '']], 29) + pencil(690, 520, -35))
# ---- a2
save('setup.a2.0', None, table(430) + line([(400, 50), (400, 420)], 3) + nail(190, 260, 200) + nail(190, 350, 200) + arrow(190, 215, 190, 240, INK, 6) + arrow(190, 395, 190, 370, INK, 6) + big(200, 150, 'Push them together.', 30) + bar(600, 110, 190, 54) + nail(545, 230, 180, 90) + clip(545, 400, 1, 90) + big(600, 490, 'The nail is above a clip.', 27))
save('setup.a2.1', None, table(330) + wrapped(220, 400, 'A') + wrapped(570, 400, 'B') + q(395, 250, 120) + big(400, 520, 'One is a magnet, one is only steel.', 32))
save('setup.a2.2', None, line([(400, 60), (400, 540)], 3) + wrapped(200, 220, 'A', 90) + wrapped(200, 345, 'B', 0, 250) + wrapped(600, 220, 'B', 90) + wrapped(600, 345, 'A', 0, 250) + big(200, 450, 'end of A, middle of B', 30) + big(600, 450, 'end of B, middle of A', 30), 'Pull them apart slowly. Which T holds better?')
save('setup.a2.3', None, table(400) + wrapped(400, 340, '', 0, 380, 80) + f'<path class="o" d="M470,300 L640,180 L690,240 L560,380 Z" fill="#f3e7c6"/>' + arrow(640, 300, 720, 200) + q(330, 364, 70) + big(400, 500, 'What is under the paper?', 34))
# ---- a3
sq = lambda x, y, r: ''.join(coin(x + 2 * r * i, y + 2 * r * j, 0, r) for j in range(4) for i in range(4))
sh = lambda x, y, r: ''.join(coin(x + 2 * r * i + (r if j % 2 else 0), y + 1.732 * r * j, 0, r) for j in range(4) for i in range(4))
save('setup.a3.0', 'Four straight rows of four', sq(190, 140, 46) + dashed([(130, 94), (590, 94)], RED) + dashed([(130, 462), (590, 462)], RED) + ruler(600, 470, 385, 60, 9, True) + big(725, 290, 'Measure', 28) + big(725, 325, 'this.', 28))
save('setup.a3.1', 'Push every second row', ''.join(coin(190 + 110 * i, 190, 0, 55) for i in range(4)) + ''.join(coin(190 + 110 * i, 350, 0, 55) for i in range(4)) + arrow(610, 400, 700, 400) + arrow(675, 360, 675, 265) + big(400, 470, 'Half a coin to the side, then up into the gaps.', 29))
save('setup.a3.2', None, line([(460, 70), (460, 520)], 3) + ''.join(coin(120 + 104 * i, 170 + 104 * j, 0, 52) for i in range(3) for j in range(3)) + big(225, 480, 'straight rows', 32) + coin(570, 240, 0, 58) + coin(686, 240, 0, 58) + coin(628, 340, 0, 58) + big(628, 480, 'three that all touch', 30) + big(400, 560, 'Coins that touch must show different sides.', 29, TEAL))
save('setup.a3.3', None, line([(400, 70), (400, 520)], 3) + sq(85, 170, 38) + sh(480, 180, 38) + big(200, 480, 'straight rows', 32) + big(600, 480, 'shifted rows', 32), 'The same 16 coins.')
# ---- a4
fb = lambda y=330, s=36: ''.join(foil(95 + 142 * k, y, s, k + 2) for k in range(4)) + foil(680, y - 34, s * 2, 9) + ''.join(big(95 + 142 * k if k < 4 else 680, y + 100, str(k + 1), 36) for k in range(5))
save('setup.a4.0', None, table(300) + big(400, 130, 'Two 1-rupee coins, a 5-rupee coin, a pin and a stone', 29) + big(400, 180, 'are hidden in here. Which is where?', 29) + fb(400))
save('setup.a4.1', None, table(430) + hand(180, 330) + foil(180, 385, 46, 3) + big(180, 485, 'ball 1', 30) + tab(350, 100, [110, 140, 150], 58, [['ball', 'magnet', 'my guess']] + [[str(k), '', ''] for k in range(1, 6)], 27))
save('setup.a4.2', None, table(420) + circ(400, 300, 120, AL) + f'<path class="o" d="M300,240 L220,150 L350,190 Z" fill="{AL}"/><path class="o" d="M480,210 L580,140 L510,270 Z" fill="{AL}"/>' + circ(400, 300, 66, '#8e97ab') + q(400, 328, 84, WHITE) + big(400, 490, 'Open each ball. Was your guess right?', 32))
# ---- a5
save('setup.a5.0', None, circ(330, 290, 210, SILV) + circ(330, 290, 165, '#e6eaf1') + big(330, 302, 'SS 304', 30) + turn(line([(380, 330), (520, 470)], 20), 0, 0, 0) + f'<circle cx="330" cy="290" r="72" fill="none" stroke="{INK}" stroke-width="9"/>' + big(655, 160, 'the bottom', 30) + big(655, 196, 'of a plate', 30))
save('setup.a5.1', None, table(430) + topplate(120, 330, 74) + tumbler(310, 360, 1.05) + spoon(500, 400, 190) + rect(620, 320, 140, 104, SILV, 12) + line([(620, 350), (760, 350)], 4) + ''.join(q(x, 200, 70) for x in (120, 310, 500, 690)) + ''.join(big(x, 490, t, 29) for x, t in ((120, 'plate'), (310, 'tumbler'), (500, 'spoon'), (690, 'box'))))
save('setup.a5.2', None, tumbler(400, 300, 2.6) + arrow(210, 160, 272, 160) + big(150, 170, 'rim', 34) + arrow(210, 300, 288, 300) + big(148, 310, 'side', 34) + arrow(400, 540, 400, 470) + big(530, 530, 'bottom', 34) + bar(660, 220, 150, 50) + big(660, 300, 'magnet', 28))
save('setup.a5.3', 'What a magnet should do', tab(110, 110, [240, 340], 92, [['stamp', 'magnet'], ['304 or 18/8', 'hardly any pull'], ['202', 'weak or no pull'], ['430', 'holds on well']], 32), 'Does your table agree?')
# ---- e1
b = ''
for j, (v, n) in enumerate(((1, 4), (2, 4), (5, 3), (10, 2))): b += ''.join(coin(60 + 78 * i, 130 + 105 * j, v, 34) for i in range(n))
save('setup.e1.0', None, b + tab(375, 95, [95, 90, 110, 110], 74, [['value', 'year', 'colour', 'lifted?']] + [['', '', '', ''] for _ in range(4)], 26) + big(580, 510, 'The last column stays empty.', 26, TEAL))
save('setup.e1.1', 'Which clue do you trust?', ''.join(rect(40 + 188 * k, 170, 160, 210, PAPER, 12) + big(120 + 188 * k, 260, t, 34) + q(120 + 188 * k, 345, 60) for k, t in enumerate(('value', 'colour', 'year', 'none'))))
save('setup.e1.2', None, table(430) + hand(260, 330) + side(260, 430, SILV, 130) + arrow(345, 250, 345, 330, INK) + arrow(390, 330, 390, 250) + ruler(560, 430, 250, 50, 6, True) + dashed([(420, 222), (560, 222)], RED) + big(700, 232, '5 cm', 32) + big(260, 485, 'The coin lies flat.', 30))
save('setup.e1.3', None, tab(60, 70, [170, 120, 120], 62, [['value', 'yes', 'no'], ['1', '', ''], ['2', '', ''], ['5', '', ''], ['10', '', '']], 29) + tab(510, 70, [130, 60, 60], 62, [['colour', 'yes', 'no'], ['silver', '', ''], ['golden', '', ''], ['both', '', '']], 27) + ''.join(coin(150 + 100 * k, 480, 2, 42) for k in range(6)) + big(55, 490, 'old', 28) + big(745, 490, 'new', 28))
save('setup.e1.4', 'Look for odd coins', old2(150, 260, 85) + side(400, 300, SILV, 150, 46) + coin(650, 260, 0, 78) + big(650, 280, '5', 56) + big(150, 410, 'with corners', 29) + big(400, 410, 'very thick', 29) + big(650, 410, 'a silver five', 29) + ''.join(q(x, 500, 60) for x in (150, 400, 650)))
save('setup.e1.5', 'What is inside?', ''.join(coin(x, 400, 0, 74) + zoom(x + 60, 210, 88, q(x + 60, 240, 90)) + dashed([(x - 10, 390), (x - 15, 245)]) + dashed([(x + 10, 395), (x + 110, 283)]) for x in (190, 540)), 'They look alike, and the magnet says different things.')
# ---- e2
T12 = [(lambda x, y: nail(x, y, 120), 'nail'), (lambda x, y: g(pin(0, 0), x, y, .75), 'safety pin'), (lambda x, y: coin(x, y, 1, 36), '1 rupee'), (lambda x, y: coin(x, y, 5, 36), '5 rupees'), (lambda x, y: topplate(x, y, 46), 'plate'), (lambda x, y: tumbler(x, y, .7), 'tumbler'), (lambda x, y: spoon(x, y, 150), 'spoon'), (lambda x, y: sheet(x, y), 'foil'), (lambda x, y: bell(x, y, .85), 'brass bell'), (lambda x, y: wire(x, y, .9), 'copper wire'), (lambda x, y: tawa(x - 20, y, 40), 'tawa'), (lambda x, y: cap(x, y), 'bottle cap')]
save('setup.e2.0', None, ''.join(f(105 + 196 * (k % 4), 85 + 185 * (k // 4)) + big(105 + 196 * (k % 4), 165 + 185 * (k // 4), t, 26) for k, (f, t) in enumerate(T12)))
save('setup.e2.1', 'Three rules that people use', ''.join(rect(90, 110 + 140 * k, 520, 105, PAPER, 12) + big(350, 175 + 140 * k, t, 32) + q(690, 185 + 140 * k, 70) for k, t in enumerate(('Silver-coloured is magnetic.', 'Shiny is magnetic.', 'Called steel is magnetic.'))))
save('setup.e2.2', None, tab(40, 90, [155, 130, 120, 195, 130], 88, [['thing', 'silver?', 'shiny?', 'called steel?', 'magnet'], ['nail', 'yes', 'yes', 'yes', ''], ['foil', 'yes', 'yes', 'no', ''], ['brass bell', 'no', 'yes', 'no', ''], ['tawa', 'no', 'no', 'no', '']], 28), 'The clues first. The magnet column stays empty.')
save('setup.e2.3', None, table(460) + tumbler(470, 352, 1.7) + bar(250, 330, 160, 50) + arrow(345, 330, 388, 330, INK) + big(250, 400, 'Touch the side,', 28) + arrow(540, 180, 540, 240, INK) + big(545, 160, 'the rim', 28) + arrow(660, 430, 560, 452, INK) + big(715, 420, 'the bottom', 28) + big(400, 530, 'Pull away slowly: yes, weak or no?', 32))
save('setup.e2.4', 'Does it fit the rule?', tab(50, 110, [230, 260, 210], 84, [['the clue says', 'the magnet says', 'so it'], ['yes', 'yes', 'fits'], ['no', 'no', 'fits'], ['yes', 'no', 'breaks it'], ['no', 'yes', 'breaks it']], 29))
save('setup.e2.5', None, coin(200, 230, 1, 80) + topplate(600, 230, 130) + q(400, 260, 100) + ''.join(big(x, 430 + 38 * k, t, 29) for x in (200, 600) for k, t in enumerate(('silver-coloured', 'shiny', 'called steel'))), 'The same three clues for both.')
# ---- e3
sp = lambda x, y: rect(x, y - 13, 420, 26, SILV, 13) + el(x - 50, y, 75, 46, SILV) + el(x - 50, y, 54, 30, '#eef1f6') + circ(x + 130, y, 9, RED) + circ(x + 330, y, 9, BLUE)
save('setup.e3.0', None, sp(190, 340) + bar(320, 195, 120, 46, True) + arrow(375, 250, 375, 310, INK, 6) + big(320, 400, 'dot 1', 30, RED) + big(520, 400, 'dot 2', 30, BLUE) + arrow(440, 450, 322, 450, INK, 5) + arrow(400, 450, 518, 450, INK, 5) + big(420, 500, '5 centimetres', 30))
bent = lambda x, y, a: el(x - 180, y, 75, 46, SILV) + el(x - 180, y, 54, 30, '#eef1f6') + rect(x - 120, y - 13, 130, 26, SILV, 13) + turn(rect(x - 10, y - 13, 290, 26, SILV, 13), x, y, a) + circ(x, y, 9, RED)
save('setup.e3.1', None, bent(330, 400, -35) + big(330, 460, 'dot 1', 30, RED) + q(330, 340, 90) + big(400, 130, 'After many bends,', 32) + big(400, 175, 'what will the magnet do here?', 32))
save('setup.e3.2', None, bent(260, 330, -30) + rect(150, 304, 90, 54, '#8fc1d9', 12) + big(195, 395, 'cloth', 27) + arrow(470, 150, 400, 100) + arrow(500, 250, 480, 360) + big(260, 480, 'A grown-up bends.', 30) + tab(530, 80, [90, 80, 80], 62, [['bends', 'dot 1', 'dot 2']] + [[str(k), '', ''] for k in (0, 4, 8, 12, 16, 20)], 25))
save('setup.e3.3', None, tab(250, 70, [140, 150, 150], 66, [['bends', 'dot 1', 'dot 2']] + [[str(k), '', ''] for k in (0, 4, 8, 12, 16, 20)], 30) + arrow(200, 150, 200, 510) + big(100, 340, 'Read', 28) + big(100, 376, 'down', 28))
# ---- p1
def box_(mark=True, extra=''):
    b = rect(90, 130, 470, 350, '#e6c594', 4) + rect(108, 148, 434, 332, '#f7e6c8', 2) + line([(125, 230), (455, 405)], 12, 'stroke="#8a6a45"')
    return b + turn(rect(252, 322, 76, 24, N, 3), 290, 334, 28) + cup(490, 440) + cup(670, 440, '#e88aa0') + extra
save('setup.p1.0', None, box_(extra=dashed([(125, 230), (70, 230)], RED) + dashed([(455, 405), (60, 405)], RED) + arrow(50, 320, 50, 236, RED, 5) + arrow(50, 320, 50, 399, RED, 5) + big(50, 200, '10 cm', 26, RED) + big(330, 110, 'card slope', 28) + big(250, 395, 'magnet', 28) + big(670, 520, 'cup for steel', 26) + big(490, 520, 'the others', 26)))
save('setup.p1.1', None, box_(extra=turn(rect(262, 284, 64, 13, SILV, 5), 294, 290, 28) + big(222, 200, 'steel: stops', 27) + turn(rect(378, 346, 64, 13, GOLD, 5), 410, 352, 28) + arrow(430, 340, 480, 370) + path('M320,265 C420,60 660,90 670,380', w=4, extra='stroke-dasharray="9 8"') + big(600, 110, 'You move it here.', 27) + big(670, 520, 'cup for steel', 26) + big(490, 520, 'the others', 26)))
save('setup.p1.2', None, tab(80, 130, [150, 190, 160, 140], 90, [['', 'sorted right', 'mistakes', 'percent'], ['run 1', '', '', ''], ['run 2', '', '', ''], ['run 3', '', '', '']], 30), 'Before run 3 you change one thing.')
# ---- c1
save('setup.c1.0', None, ruler(80, 330, 420, 60, 7) + circ(230, 250, 75, SILV) + big(230, 262, '1', 50) + dashed([(155, 250), (155, 350)], RED) + dashed([(305, 250), (305, 350)], RED) + washer(430, 230, 62) + big(430, 130, 'washer', 28) + tab(560, 130, [110, 100], 62, [['', 'mm'], ['coin', ''], ['coin', ''], ['washer', '']], 27) + big(290, 460, 'How wide across the middle?', 31))
save('setup.c1.1', None, ''.join(rect(x, 110, 330, 300, '#e6c594', 6) + rect(x + 80, 240, 170, 26, '#4a4f63', 6) for x in (50, 420)) + rect(150, 180, 130, 20, SILV, 7).replace('y="180"', 'y="150"') + arrow(215, 180, 215, 232) + big(215, 330, 'coin: goes through', 28) + rect(480, 205, 210, 22, '#b4bccb', 7) + big(585, 330, 'washer: too wide', 28) + cross(585, 165, 20), 'The slot is just a little wider than a coin.')
save('setup.c1.2', None, tab(100, 130, [200, 200, 200], 100, [['', 'got through', 'caught'], ['10 coins', '', ''], ['washer', '', '']], 32) + big(400, 510, 'How could somebody still fool it?', 32))
# ---- c2
comp = lambda x, y: circ(x, y, 62, '#e6d9a8') + circ(x, y, 48, WHITE) + poly([(x, y - 40), (x + 11, y), (x - 11, y)], N) + poly([(x, y + 40), (x + 11, y), (x - 11, y)], S)
pan = lambda x, y: rect(x - 70, y - 20, 140, 46, '#8e97ab', 8) + rect(x + 68, y - 14, 74, 15, '#4a4f63', 7) + rect(x - 85, y + 34, 190, 16, '#3a3f55', 5)
bone = lambda x, y: rect(x - 90, y - 20, 180, 40, '#f6ecd6', 18) + line([(x - 5, y - 20), (x + 6, y), (x - 6, y + 20)], 4, f'stroke="{RED}"') + rect(x - 55, y - 8, 110, 16, '#aab4c6', 7)
brd = lambda x, y: rect(x - 85, y - 55, 170, 110, SILV, 8) + rect(x - 50, y - 30, 60, 60, PAPER, 3) + circ(x - 20, y - 28, 9, N) + circ(x + 48, y + 10, 12, S)
J = ((comp, 'compass case'), (pan, 'bottom of a pan'), (bone, 'pin for a bone'), (brd, 'magnet board'))
save('setup.c2.0', 'Must a magnet pull it, or must it not?', ''.join(f(200 + 400 * (k % 2), 155 + 250 * (k // 2)) + big(200 + 400 * (k % 2), 250 + 250 * (k // 2), t, 28) + rect(110 + 400 * (k % 2), 265 + 250 * (k // 2), 180, 44, PAPER, 6) for k, (f, t) in enumerate(J)))
save('setup.c2.1', None, bar(400, 90, 190, 54) + nail(85, 250, 120) + spoon(240, 250, 150) + key(400, 250, .9) + sheet(560, 250) + wire(715, 250) + ''.join(big(x, 340, t, 27) + rect(x - 55, 365, 110, 64, PAPER, 6) for x, t in ((85, 'nail'), (240, 'spoon'), (400, 'brass key'), (560, 'foil'), (715, 'copper'))), 'Write yes, weak or no in each box.')
save('setup.c2.2', None, tab(40, 70, [245, 200, 275], 92, [['job', 'my metal', 'my reason'], ['compass case', '', ''], ['pan bottom', '', ''], ['bone pin', '', ''], ['magnet board', '', '']], 30))
# ---- g1, g2
card_ = lambda x, y, t, u='': rect(x - 85, y - 110, 170, 220, WHITE, 12) + big(x, y - 50, t, 27) + ''.join(line([(x - 60, y - 20 + 26 * k), (x + 60, y - 20 + 26 * k)], 3) for k in range(3)) + big(x, y + 90, u, 24)
save('setup.g1.0', None, table(0) + card_(260, 300, 'Recipe') + bowl(530, 310, 1.1) + beans(460, 258, 10, 32) + big(530, 400, 'the bank: 40 beans', 27) + ''.join(slip(170, y, 'YES') + slip(310, y, 'NO') + beans(440, y - 10, 10) + big(650, y + 10, t, 28) for y, t in ((90, 'player 1'), (510, 'player 2'))))
save('setup.g1.1', None, table(0) + card_(190, 300, 'Brass', '') + big(190, 385, 'copper, zinc', 24) + slip(470, 210, 'YES', 190, 90) + slip(470, 390, 'NO', 190, 90) + el(640, 300, 90, 58, SKIN) + ''.join(rect(520, y, 90, 24, SKIN, 12) for y in (258, 284, 310, 332)) + rect(700, 262, 110, 76, '#4f9d8f', 8) + big(560, 510, 'Bet under your hand.', 31))
save('setup.g1.2', None, table(0) + ''.join(turn(rect(x - 70 + 10 * k, 180 + 8 * k, 140, 190, WHITE, 10), x, 280, -8 + 7 * k) for x in (220, 580) for k in range(3)) + big(220, 450, 'The recipe told me.', 30) + big(580, 450, 'The recipe tricked me.', 30))
mixb = lambda x, y: ''.join(coin(x + dx, y + dy, v, 28) for dx, dy, v in ((-60, -30, 1), (-10, -38, 5), (42, -32, 2), (70, -18, 10), (-34, -12, 2), (16, -12, 1)))
rod = lambda x, y, L: pencil(x, y, 0, 1.1) + line([(x, y + 8), (x, y + L)], 3) + rect(x - 30, y + L, 60, 34, N, 4)
save('setup.g2.0', None, table(450) + rod(220, 120, 200) + big(220, 400, 'magnet on a thread', 28) + mixb(560, 360) + bowl(560, 380, 1.2, '#8ec7e8'))
save('setup.g2.1', None, table(450) + bowl(330, 400, 1.3, '#8ec7e8') + rod(330, 110, 140) + f'<path class="o" d="M190,350 Q200,280 300,270 L360,270 Q460,280 475,350 Q440,390 400,370 Q330,400 270,372 Q220,392 190,350Z" fill="#f2a7a0"/>' + big(333, 345, 'cloth', 28) + rect(560, 190, 190, 200, WHITE, 10) + big(655, 255, 'Catch', 30) + big(655, 295, 'exactly', 30) + big(655, 345, '7 rupees', 32))
save('setup.g2.2', None, table(450) + mixb(400, 340) + bowl(400, 380, 1.5, '#8ec7e8') + q(400, 220, 110) + big(400, 530, 'What is left in the bowl?', 34))
# ---- things needed
SPN = lambda x, y: spoon(x, y, 190)
CARD = lambda x, y: rect(x - 75, y - 50, 150, 100, '#d9a765', 4)
things('flow.a1', [(COINS, 'four coins'), (MAG, 'magnet'), (BP, 'notebook, pencil')])
things('flow.a2', [(lambda x, y: nail(x, y - 25, 160) + nail(x, y + 25, 160), '2 new nails'), (MAG, 'bar magnet'), (lambda x, y: bolt(x, y, 160), 'thick bolt'), (CLIPS, '3 paper clips'), (lambda x, y: rect(x - 75, y - 50, 90, 110, PAPER, 3) + circ(x + 50, y, 38, '#e9d28a') + circ(x + 50, y, 18, '#fff6e0'), 'paper and tape')])
things('flow.a3', [(lambda x, y: sq(x - 60, y - 60, 20), '16 equal coins'), (lambda x, y: ruler(x - 110, y - 20), 'ruler'), (BP, 'notebook, pencil')])
things('flow.a4', [(lambda x, y: sheet(x - 24, y - 4, 120, 110) + sheet(x + 62, y + 30, 42, 40), 'foil: 4 big, 4 small'), (lambda x, y: coin(x - 42, y, 1, 38) + coin(x + 42, y, 1, 38), '2 one-rupees'), (lambda x, y: coin(x, y, 5, 42), 'golden five'), (lambda x, y: pin(x, y), 'safety pin'), (lambda x, y: el(x, y, 56, 38, '#b9ab95'), 'small stone'), (MAG, 'magnet'), (BP, 'notebook, pen')])
things('flow.a5', [(lambda x, y: topplate(x - 45, y, 58) + tumbler(x + 58, y, .75), 'steel vessels'), (MAG, 'magnet'), (lambda x, y: magn(x - 15, y - 15), 'magnifying glass'), (BP, 'notebook, pencil')])
things('flow.e1', [(COINS, '20 coins or more'), (MAG, 'magnet'), (lambda x, y: magn(x - 15, y - 15), 'magnifying glass'), (BP, 'notebook, pencil'), (lambda x, y: ruler(x - 110, y - 20), 'ruler')])
things('flow.e2', [(lambda x, y: nail(x - 10, y - 40, 130) + g(pin(0, 0), x, y + 5, .8) + coin(x, y + 50, 1, 24), 'nail, pin, coin'), (lambda x, y: topplate(x - 40, y - 10, 48) + tumbler(x + 50, y - 10, .6) + spoon(x, y + 60, 150), 'steel vessels'), (lambda x, y: sheet(x, y), 'foil'), (lambda x, y: bell(x, y), 'brass thing'), (lambda x, y: coin(x - 42, y, 5, 36) + coin(x + 42, y, 10, 38), '5 and 10'), (lambda x, y: tawa(x - 20, y, 46), 'tawa'), (MAG, 'magnet'), (BP, 'notebook, pencil')])
things('flow.e3', [(SPN, 'old steel spoon'), (MAG, 'magnet'), (lambda x, y: poly([(x - 65, y - 30), (x + 55, y - 45), (x + 65, y + 35), (x - 50, y + 45)], '#8fc1d9'), 'cloth'), (lambda x, y: turn(rect(x - 70, y - 13, 100, 26, INK, 5) + rect(x + 30, y - 8, 34, 16, GREY, 4), x, y, -25), 'marker pen'), (BP, 'notebook, pencil')])
things('flow.p1', [(lambda x, y: rect(x - 75, y - 40, 150, 90, '#e6c594', 4) + rect(x - 82, y - 58, 164, 24, '#d9a765', 4), 'shoe box'), (CARD, 'thin card'), (MAG, 'strong magnet'), (lambda x, y: cup(x - 75, y) + cup(x + 15, y, '#e88aa0') + circ(x + 82, y + 10, 26, '#e9d28a') + circ(x + 82, y + 10, 12, '#fff6e0'), '2 cups and tape'), (COINS, '20 mixed coins'), (BP, 'notebook, pencil')])
things('flow.c1', [(lambda x, y: rect(x - 80, y - 60, 160, 110, '#e6c594', 4) + line([(x - 65, y - 35), (x + 45, y + 30)], 9, 'stroke="#8a6a45"'), 'your Coin Sorter'), (lambda x, y: washer(x, y, 46), 'steel washer'), (lambda x, y: ruler(x - 110, y - 20), 'ruler'), (lambda x, y: CARD(x, y), 'card'), (lambda x, y: line([(x - 45, y + 20), (x + 55, y - 45)], 8) + line([(x - 45, y - 20), (x + 55, y + 45)], 8) + f'<circle cx="{x - 60}" cy="{y - 28}" r="17" fill="none" stroke="{RED}" stroke-width="9"/><circle cx="{x - 60}" cy="{y + 28}" r="17" fill="none" stroke="{RED}" stroke-width="9"/>', 'scissors'), (lambda x, y: circ(x, y, 42, '#e9d28a') + circ(x, y, 20, '#fff6e0'), 'tape')])
things('flow.c2', [(lambda x, y: nail(x, y, 150), 'steel nail'), (SPN, 'steel spoon'), (lambda x, y: key(x, y), 'brass key'), (lambda x, y: sheet(x, y), 'foil'), (lambda x, y: wire(x, y), 'copper wire'), (MAG, 'magnet'), (BP, 'notebook, pencil')])
# ---- flashcards
save('term.0', None, rect(200, 60, 400, 480, '#cfe0ee', 20) + rect(545, 220, 22, 130, GREY, 8) + rect(290, 210, 190, 220, PAPER, 4) + ''.join(line([(315, 290 + 32 * k), (455, 290 + 32 * k)], 3) for k in range(4)) + bar(385, 205, 140, 46) + big(400, 510, 'fridge door', 28))
fl = ''.join(path(f'M{300},{300 + s_ * 20} C{300 - w_},{300 + s_ * h_} {500 + w_},{300 + s_ * h_} {500},{300 + s_ * 20}', w=3.5, col=TEAL) for s_ in (-1, 1) for w_, h_ in ((60, 120), (140, 200), (220, 290)))
save('term.1', None, fl + bar(400, 300, 220, 60) + g(nail(0, 0, 80), 400, 210) + line([(445, 200), (640, 110)], 3) + big(400, 560, 'The lines show where the force acts.', 28, TEAL) + big(670, 105, 'pin', 30))
save('term.2', None, bar(400, 110, 210, 56) + nail(345, 235, 190, 90) + big(520, 250, 'pulled', 32, TEAL) + line([(80, 370), (720, 370)], 3) + nail(300, 440, 220) + nail(300, 500, 220) + big(560, 480, 'no pull', 32, RED))
glass = lambda x, y: f'<path d="M{x - 42},{y - 60} H{x + 42} L{x + 32},{y + 60} H{x - 32}Z" fill="#d9f0fa" stroke="{INK}" stroke-width="4"/>' + f'<path d="M{x - 37},{y - 10} H{x + 37} L{x + 31},{y + 56} H{x - 31}Z" fill="#8fd0ee"/>'
save('term.3', None, table(420) + bar(400, 120, 200, 56) + spoon(170, 400, 220, 0, '#c99a5b') + glass(420, 358) + wire(640, 385) + big(170, 480, 'wood', 30) + big(420, 480, 'glass', 30) + big(640, 480, 'copper', 30), 'The magnet pulls none of them.')
save('term.4', None, bar(620, 300, 200, 60) + clip(200, 300, 1.8, 90) + arrow(290, 300, 480, 300) + big(400, 440, 'attract: pull closer', 36))
save('term.5', None, nail(210, 180, 200) + wire(590, 180, 1.4) + sheet(210, 400, 140, 110) + f'<circle cx="590" cy="395" r="52" fill="none" stroke="{INK}" stroke-width="26"/><circle cx="590" cy="395" r="52" fill="none" stroke="{GOLD}" stroke-width="18"/>' + big(210, 270, 'iron', 32) + big(590, 285, 'copper', 32) + big(210, 510, 'aluminium', 32) + big(590, 510, 'gold', 32))
save('term.6', None, turn(rect(130, 90, 120, 90, '#6b7186', 8), 190, 135, 35) + turn(rect(550, 90, 120, 90, '#6b7186', 8), 610, 135, -35) + path('M240,190 Q330,230 345,380', w=18, col=CU) + path('M560,190 Q470,230 455,380', w=18, col='#aeb4bd') + f'<path class="o" d="M260,360 H540 L510,520 H290Z" fill="#6b7186"/>' + el(400, 362, 140, 24, BRASS) + big(150, 250, 'copper', 32) + big(650, 250, 'zinc', 32) + big(400, 460, 'brass', 34, WHITE))
save('term.7', None, nail(300, 150, 300) + big(590, 160, 'nail', 34) + g(pin(0, 0), 300, 300, 1.7) + big(610, 310, 'safety pin', 34) + clip(300, 450, 1.7, 90) + big(610, 460, 'paper clip', 34))
save('term.8', None, topplate(200, 260, 130) + tumbler(450, 280, 1.5) + spoon(655, 290, 260, 90) + big(200, 460, 'plate', 32) + big(450, 460, 'tumbler', 32) + big(655, 480, 'spoon', 32))
save('term.9', None, lamp(230, 270, 1.9) + bell(570, 270, 2.2) + big(230, 480, 'lamp', 34) + big(570, 480, 'bell', 34), 'Brass: copper and zinc melted together.')
save('term.10', None, old2(400, 210, 130) + recipe(150, 410, 500, [(75, CU, 'copper'), (25, NI, 'nickel')], 64) + big(400, 530, 'three parts copper, one part nickel', 30))
save('term.11', None, nail(160, 300, 240) + zoom(540, 290, 200, rows(345, 95, 9, 9, 25, None), 170, 300) + big(540, 540, 'iron atoms', 34))
save('term.12', None, rows(205, 110, 5, 4, 48, [0], w=7), 'Neighbours line up by themselves.')
save('term.13', None, spoon(400, 260, 420) + big(190, 130, 'colour: silver', 30) + line([(200, 145), (220, 225)], 4) + big(600, 130, 'hardness: hard', 30) + line([(560, 145), (500, 245)], 4) + big(400, 430, 'pulled by a magnet: test it', 30) + line([(400, 395), (400, 275)], 4), 'Three properties of a spoon')
er = lambda x, y, c: rect(x - 50, y - 28, 100, 56, c, 10)
save('term.14', None, line([(400, 70), (400, 430)], 3) + er(200, 200, '#f2a7b8') + er(600, 200, '#9fd0c4') + ''.join(line([(x - 110, 300), (x + 110, 300)], 9, 'stroke="#7b8194"') + big(x, 370, '5 rubs', 34) for x in (200, 600)) + big(400, 490, 'same pencil line, same number of rubs', 30), 'Only the eraser is different.')
save('term.15', None, rect(190, 60, 420, 470, PAPER, 8) + big(400, 140, 'I think:', 36) + clip(400, 240, 1.7, 90) + big(400, 350, 'The clip will stick,', 31) + big(400, 395, "because it's steel.", 31) + big(400, 480, '(not tested yet)', 27, TEAL))
save('term.16', None, tab(200, 70, [200, 200], 72, [['thing', 'pulled?'], ['clip', 'yes'], ['eraser', 'no']], 32) + rect(90, 340, 620, 130, PAPER, 14) + big(400, 395, 'So the magnet pulls steel', 32) + big(400, 440, "and doesn't pull rubber.", 32))
save('term.17', None, ''.join(rows(x, 160, 3, 3, 34, None, c) + big(x + 68, 385, t, 32) + big(x + 68, 430, u, 27, k) for x, c, t, u, k in ((65, FE, 'iron', 'an element', TEAL), (330, CU, 'copper', 'an element', TEAL), (598, lambda i, j: ZN if (i + 2 * j) % 3 == 0 else CU, 'brass', 'not an element', RED))), 'An element has only one kind of atom.')
R_ = random.Random(7); b = ''
for k in range(26): r_ = R_.uniform(70, 205); a_ = k * 2.4; b += circ(round(400 + r_ * math.cos(a_), 1), round(290 + r_ * .95 * math.sin(a_), 1), 11, '#6db7e8')
save('term.18', None, f'<circle cx="400" cy="290" r="222" fill="#e4f1fa"/>' + b + circ(400, 290, 26, '#ef7f6d') + big(150, 130, 'an iron atom', 30) + big(655, 540, '26 electrons', 30) + line([(600, 515), (500, 430)], 3), None)
save('term.19', None, f'<svg x="150" y="60" width="500" height="430" viewBox="-250 -215 500 430">' + dom(0, 0, 250, D1, [(-.48, -.4), (.42, -.45), (-.45, .4), (.45, .35)]) + '</svg>' + rect(150, 60, 500, 430, 'none', 2), 'Four domains. Each one points its own way.')
# ---- things to spot
save('spot.0', None, rect(200, 50, 400, 480, '#5b7fa6', 16) + rect(350, 110, 100, 20, INK, 6) + big(400, 95, 'coins', 26, WHITE) + rect(250, 170, 300, 330, '#f3ead6', 8) + line([(400, 130), (400, 470)], 4, 'stroke="#8a90a2"') + side(400, 260, GOLD, 20, 60) + arrow(450, 220, 450, 290) + rect(320, 320, 56, 90, N, 5) + big(480, 375, 'magnet', 27))
save('spot.2', None, f'<path class="o" d="M180,210 L240,90 H620 L600,210Z" fill="#8ec7e8"/>' + rect(170, 300, 440, 170, '#5aa0d8', 10) + rect(370, 176, 60, 26, N, 4) + rect(365, 304, 70, 16, FE, 3) + big(715, 180, 'magnet', 30) + line([(655, 175), (432, 188)], 3) + big(715, 345, 'steel', 30) + line([(672, 335), (437, 313)], 3) + line([(190, 300), (190, 215)], 3))
save('spot.4', None, old2(400, 280, 190) + big(400, 540, 'eleven sides', 34))
save('spot.5', None, coin(400, 290, 10, 200) + big(95, 150, 'golden', 30) + big(95, 184, 'ring', 30) + line([(145, 165), (240, 205)], 4) + big(700, 480, 'silver', 30) + big(700, 514, 'centre', 30) + line([(650, 475), (500, 360)], 4))
save('spot.6', None, rect(0, 0, 800, 600, '#4a4f63', 0) + rect(60, 440, 680, 26, '#2c3043', 4) + ''.join(lamp(x, 302, 1.8, '#8a90a3', False) + q(x, 180, 90, '#ffd76a') for x in (220, 570)) + big(400, 535, 'One is brass and one is steel.', 32, WHITE))
save('spot.7', None, rect(70, 60, 300, 460, '#e6eef5', 14) + rect(92, 82, 256, 416, WHITE, 6) + zoom(590, 280, 150, rect(500, 130, 120, 320, '#dfe3ea', 30) + rect(535, 130, 50, 320, '#4a4f63', 4), 360, 280) + big(590, 480, 'a long, thin magnet', 28) + big(590, 516, 'inside the rubber', 28) + big(220, 560, 'fridge door', 28))
save('story.5', None, rect(200, 110, 470, 350, '#e6c594', 4) + rect(218, 128, 434, 332, '#f7e6c8', 2) + line([(235, 210), (565, 385)], 12, 'stroke="#8a6a45"') + turn(rect(362, 302, 76, 24, CB, 3), 400, 314, 28) + cup(600, 420) + cup(110, 420, '#e88aa0') + turn(rect(372, 264, 64, 13, SILV, 5), 404, 270, 28) + old2(510, 320, 27) + arrow(538, 336, 576, 356) + path('M380,246 C330,40 150,90 112,362', w=4, extra='stroke-dasharray="9 8"') + big(262, 46, 'the flap sends it to the left', 26) + big(470, 176, 'steel: stops', 27) + line([(440, 190), (414, 252)], 3) + big(110, 500, 'steel coins', 27) + big(600, 500, 'all other coins', 27) + rect(180, 522, 480, 60, PAPER, 6) + big(420, 562, 'steel left, all others right', 30))
save('story.3', None, rect(0, 0, 800, 600, '#f4e6c6', 0) + ''.join(rect(x, 40, 110, 150, '#cfe7f3', 4) + line([(x + 55, 40), (x + 55, 190)], 4) for x in (330, 480)) + person(610, 236, .85, '#8ab6dc', mouth='o') + person(130, 210, 1.3, '#cfe0f2', ((-50, 90), (150, 2)), 'grey', grown=True, mouth='flat') + rect(150, 262, 24, 16, '#2f6fb5', 2) + person(725, 300, 1.15, '#8ab6dc', ((-20, 66), (20, 66)), 'plait', mouth='sad', skirt='#2f4f8f') + rect(0, 450, 800, 150, WOOD, 0) + line([(0, 450), (800, 450)], 4) + rect(290, 232, 300, 220, '#e6c594', 4) + rect(304, 246, 272, 206, '#f7e6c8', 2) + line([(310, 268), (530, 392)], 12, 'stroke="#8a6a45"') + turn(rect(414, 290, 12, 40, '#b98a55', 2), 420, 320, 28) + cup(540, 414, s=.9) + cup(236, 412, '#e88aa0') + coin(330, 205, 2, 19) + big(460, 290, 'flap', 25) + big(420, 540, "Sravani's machine: one slope and two cups", 29))
save('story.4', None, rect(0, 0, 800, 600, '#f2dcb4', 0) + old2(360, 290, 215, yr='') + big(360, 480, '1998', 44) + turn(rect(560, 330, 300, 120, SKIN, 56) + rect(556, 348, 78, 84, '#f2cdb0', 34), 600, 390, 24) + big(590, 90, 'eleven corners', 32))
save('spot.1', None, circ(400, 300, 230, SILV) + circ(400, 300, 182, '#e6eaf1') + big(400, 312, 'SS 304', 44) + big(110, 90, 'the bottom', 28) + big(110, 124, 'of a plate', 28))

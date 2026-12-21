"""Code-drawn diagrams for Science units: circuits L4, albinism L4, separating mixtures L4, microbes everywhere L4,
colours of fruit and flowers L4, fresh air in the house L5, animal behaviour L5 (communication, learning, societies,
born knowing, foraging, migration).
python3 app/build/drawings_py/l45_h100.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, leaf, hopper, INK

out = {}
RND = random.Random(7)
def scatter(x0, y0, w, h, n): return [(x0 + RND.random() * w, y0 + RND.random() * h) for _ in range(n)]
CREAM, RED, BLUE, GREEN, YEL, ORG, PINK, STEEL, BROWN, WOOD, WHITE, PURPLE = (
    '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#f28c28', '#f4a6b8', '#c9ced8', '#a9794a', '#d9a666', '#ffffff', '#8a4fb3')
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def table(y=430): return rect(-10, y, 820, 620 - y, WOOD, 0)
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def tumbler(cx, by, w=110, h=150, fill=None, lvl=.7, extra=''):
    x0, x1 = cx - w / 2, cx + w / 2
    b = path(f'M{x0 - 8},{by - h} L{x0},{by} L{x1},{by} L{x1 + 8},{by - h}Z', '#eaf6fb')
    if fill:
        top = by - h * lvl
        b += f'<path d="M{x0 - 8 * lvl:.0f},{top:.0f} L{x0},{by - 2} L{x1},{by - 2} L{x1 + 8 * lvl:.0f},{top:.0f}Z" fill="{fill}" stroke="none"/>'
    return b + path(f'M{x0 - 8},{by - h} L{x0},{by} L{x1},{by} L{x1 + 8},{by - h}', 'none') + extra
def saucer(cx, cy, w=130): return el(cx, cy, w / 2, w / 6, WHITE) + el(cx, cy - 3, w / 3, w / 12, '#e6e6ee')
def bowl(cx, by, w=240, h=100, f=STEEL): return path(f'M{cx - w / 2},{by - h} Q{cx - w / 2 + 10},{by} {cx},{by} Q{cx + w / 2 - 10},{by} {cx + w / 2},{by - h}Z', f) + el(cx, by - h, w / 2, 14, '#e6e9ef')
def seeds(pts, f='#b9c24a', s=1): return ''.join(el(x, y, 9 * s, 6 * s, f, r) for x, y, r in pts)
def tag(x, y, s, w=None):
    w = w or 14 * len(s) + 24
    return rect(x - w / 2, y - 22, w, 34, '#fff', 6) + T(x, y + 3, s, 's')
def stack(x, y, n=5, w=110): return ''.join(rect(x, y - 9 * k, w, 10, '#fff', 2) for k in range(n))

# ---------- circuits ----------
def cell(x, y, flip=False, w=150):
    """AA cell lying flat: bump (+) on the left, dark flat end on the right; flip turns it round"""
    dark = x if flip else x + w - 26
    return (rect(x, y - 28, w, 56, '#e8a33b', 6) + rect(dark, y - 28, 26, 56, '#3a3f55', 6)
            + rect(x + w if flip else x - 12, y - 10, 12, 20, '#c9ced8', 2) + T(x + (w - 50 if flip else 50), y + 8, '+', 's'))
def foil(pts):
    p = ' '.join(f'{x},{y}' for x, y in pts)
    return (f'<polyline points="{p}" fill="none" stroke="{INK}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{p}" fill="none" stroke="#e3e6ee" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>')
def bulb(x, y, lit='off'):
    """torch bulb lying flat: globe left of x, metal collar x..x+36, tip to x+46"""
    glow = {'on': '#fff27a', 'dull': '#f6a54a', 'off': '#eef3f6'}[lit]
    b = ''
    if lit != 'off':
        b += f'<circle cx="{x - 34}" cy="{y}" r="60" fill="{glow}" opacity=".4"/>'
        b += ''.join(thin(x - 34 + math.cos(a) * 66, y + math.sin(a) * 66, x - 34 + math.cos(a) * 84, y + math.sin(a) * 84, '#f2a516', 4) for a in [k * math.pi / 4 + .39 for k in range(8)])
    b += circ(x - 34, y, 36, glow) + rect(x, y - 20, 36, 40, '#b9bec9', 4) + rect(x + 36, y - 9, 10, 18, '#8f8f98', 2)
    return b + path(f'M{x - 54},{y + 4} q9,-20 18,0 q9,20 18,0', 'none', 3)
def cells_row(x, y, n, flips=()):
    b = ''
    for k in range(n): b += cell(x + 150 * k, y, k in flips)
    return b, x + 150 * n
def one_bulb(lit, n=1, flips=(), cx=330, y=210):
    cb, ex = cells_row(cx, y, n, flips)
    return cb + bulb(cx - 58, y, lit) + foil([(ex - 8, y), (ex + 26, y), (ex + 26, y + 96), (cx - 70, y + 96), (cx - 70, y + 20)])
def two_bulbs(la, lb, n=2, cx=420):
    cb, ex = cells_row(cx, 190, n)
    b = cb + bulb(cx - 58, 190, la) + foil([(cx - 72, 212), (cx - 72, 292), (cx - 6, 292), (cx - 6, 390)])
    b += bulb(cx - 58, 390, lb) if lb else ''
    return b + foil([(cx - 70, 412), (cx - 70, 500), (ex + 28, 500), (ex + 28, 190), (ex - 8, 190)])
U = 'sci.electricity.circuits.L4'
put(U, 'setup.e1.0', table(380) + title('1 cell, 1 bulb') + one_bulb('on', 1, cx=300) + T(400, 345, 'foil strip', 's'))
put(U, 'setup.e1.1', table(400) + title('2 cells, 1 bulb') + one_bulb('on', 2, cx=250, y=220) + stack(570, 520, 4) + T(625, 565, 'sheets', 's'))
put(U, 'setup.e1.2', table(400) + title('One cell turned round') + one_bulb('off', 2, (0,), cx=250, y=220) + stack(570, 520, 4) + T(625, 565, 'sheets', 's') + T(400, 110, 'bulb stays dark', 's'))
put(U, 'setup.e1.3', table(420) + title('3 cells, 2 bulbs in a row') + two_bulbs('dull', 'dull', 3, 250))
put(U, 'setup.e2.0', table(420) + title('Bulb A and bulb B') + two_bulbs('dull', 'dull', 2, 400) + tag(130, 190, 'A') + tag(130, 390, 'B'))
put(U, 'setup.e2.1', table(420) + title('Swap the bulbs') + two_bulbs('dull', 'dull', 2, 380) + tag(110, 190, 'B') + tag(110, 390, 'A') + stack(680, 560, 4, 90) + T(725, 590, 'sheets', 's'))
put(U, 'setup.e2.2', table(420) + title('Lift out bulb B') + two_bulbs('off', None, 2, 380) + tag(110, 190, 'A') + bulb(600, 540, 'off') + tag(560, 480, 'B') + T(400, 110, 'bulb A goes dark', 's'))
put(U, 'setup.e2.3', table(440) + title('One cell, then two') + sc(two_bulbs('off', 'off', 1, 220), 40, 100, .65) + sc(two_bulbs('dull', 'dull', 2, 220), 400, 100, .65) + thin(400, 90, 400, 440, INK, 2) + T(200, 480, '1 cell', 't') + T(600, 480, '2 cells', 't'))

# ---------- albinism ----------
def clock(x, y, r, hh, mm):
    h = (hh % 12 + mm / 60) * 30; m = mm * 6
    return circ(x, y, r, WHITE) + thin(x, y, *pol(x, y, r * .5, h), INK, 5) + thin(x, y, *pol(x, y, r * .8, m), INK, 3) + dot(x, y, 4)
def cup(cx, by, w=110, h=100, f='#fff'): return path(f'M{cx - w / 2},{by - h} L{cx - w / 2 + 10},{by} L{cx + w / 2 - 10},{by} L{cx + w / 2},{by - h}Z', f)
def slice_(cx, cy, col='#fff1c0', rim=RED, rx=62, ry=24):
    return el(cx, cy, rx, ry, rim) + el(cx, cy - 2, rx - 8, ry - 6, col) + el(cx, cy - 2, 12, 6, '#e3cf8f') + dot(cx - 5, cy - 2, 2, BROWN) + dot(cx + 5, cy - 1, 2, BROWN)
def sprout(x, y, h, col, head, lean=0, leaves=True):
    b = line([(x, y), (x + lean, y - h)], 7, f'stroke="{col}"')
    return b + (el(x + lean - 7, y - h, 9, 6, head, -20) + el(x + lean + 7, y - h, 9, 6, head, 20) if leaves else '')
U = 'sci.genetics.albinism.L4'
put(U, 'setup.e1.0', table(420) + title('Soak moong for 8 to 10 hours') + bowl(330, 410, 300, 130) + '<path d="M185,300 Q330,330 475,300 L470,330 Q330,360 190,330Z" fill="#7cc4ec" opacity=".85" stroke="none"/>'
    + seeds([(250 + 40 * (k % 6) + 12 * (k // 6), 318 + 14 * (k // 6), 20 * k % 70) for k in range(14)], '#8fb83e') + clock(630, 250, 60, 6, 30) + T(630, 345, 'evening', 's') + T(330, 460, 'moong in water', 's'))
def cup_pad(cx, label):
    b = cup(cx, 420, 160, 110, '#eaf6fb') + el(cx, 335, 62, 14, '#fff') + seeds([(cx - 46 + 20 * (k % 5), 335 + 6 * (k // 5) - 4 * (k // 5), 15 * k) for k in range(10)], '#8fb83e')
    return b + tag(cx, 480, label, 56)
put(U, 'setup.e1.1', table(440) + title('10 seeds on a damp pad in each cup') + cup_pad(230, 'D') + cup_pad(570, 'W') + T(230, 545, 'Dark', 's') + T(570, 545, 'Window', 's'))
put(U, 'setup.e1.2', rect(30, 100, 340, 440, '#b88a52', 10) + rect(60, 130, 280, 330, '#6b4a30', 4) + rect(100, 330, 200, 120, '#9aa0ab', 6) + rect(90, 310, 220, 28, '#7f858f', 6)
    + cup(200, 305, 70, 60, '#eaf6fb') + T(200, 270, 'D', 't') + T(200, 495, 'box in a closed cupboard', 's') + rect(30, 100, 340, 440, 'none', 10)
    + rect(450, 110, 300, 300, '#bfe3f5', 6) + sun(640, 190, 36) + rect(430, 410, 340, 30, '#c9a06a', 4) + cup(600, 410, 80, 70, '#eaf6fb') + T(600, 365, 'W', 't') + T(600, 480, 'bright windowsill', 's'))
put(U, 'setup.e1.3', table(450) + title('Day 4: compare') + cup_pad(230, 'D') + cup_pad(570, 'W')
    + ''.join(sprout(190 + 20 * k, 335, 150, '#f4efc8', '#f6e9a0', k - 2) for k in range(5)) + ''.join(sprout(530 + 20 * k, 335, 50, '#7ab648', '#3f8f3a', 0) for k in range(5)) + T(230, 545, 'pale, long', 's') + T(570, 545, 'green, short', 's'))
def paper(x=120, y=90, w=560, h=420): return rect(x, y, w, h, '#fffdf5', 4)
put(U, 'setup.e2.0', table(480) + paper(100, 70, 600, 420) + ''.join(circ(200 + 190 * k, 230, 50, '#fffdf5') + T(200 + 190 * k, 340, w, 's') for k, w in enumerate(('water', 'oil', 'nothing')))
    + thin(200, 410, 390, 410, INK, 3) + thin(200, 400, 200, 420) + thin(390, 400, 390, 420) + T(295, 450, '4 cm', 's') + title('Three circles'))
def bud(x, y, rot, dropcol):
    return g(rect(-4, -10, 8, 120, '#e3c58f', 3) + el(0, -12, 9, 14, '#fff') + el(0, 112, 9, 14, '#fff'), x, y, 1, rot) + dropcol
put(U, 'setup.e2.1', table(480) + paper(100, 70, 600, 420) + ''.join(circ(200 + 190 * k, 330, 50, '#fffdf5') for k in range(3))
    + bud(200, 130, -35, drop(200, 320, .8, '#f2c744')) + bud(390, 130, 35, drop(390, 320, .8, BLUE)) + T(200, 430, 'oil', 's') + T(390, 430, 'water', 's') + T(580, 430, 'dry', 's') + title('A drop in two circles'))
def apple(x, y, s=1): return g(circ(0, 0, 70, RED) + path('M0,-60 q10,-30 30,-34', 'none', 6) + el(30, -80, 22, 10, '#5fae4a', -20), x, y, s)
put(U, 'setup.e3.0', table(380) + title('Four equal slices of one apple') + apple(150, 320, 1) + ''.join(saucer(310 + 130 * k, 440, 120) + slice_(310 + 130 * k, 425, rx=44, ry=16) for k in range(4)))
def treated(cx, label, kind):
    b = saucer(cx, 400, 150) + slice_(cx, 380, rx=52, ry=20)
    if kind == 'lemon': b += el(cx, 378, 36, 12, '#ffe14a', 0) + el(cx + 30, 372, 14, 8, '#fff3a0', 20)
    if kind == 'water': b = el(cx, 400, 75, 30, '#7cc4ec') + slice_(cx, 392, '#fff1c0', RED, 46, 17) + path(f'M{cx - 75},{400} q10,40 75,40 q65,0 75,-40', '#7cc4ec')
    if kind == 'wrapped': b += f'<ellipse cx="{cx}" cy="380" rx="62" ry="30" fill="#fff" opacity=".55" stroke="{INK}" stroke-width="3" stroke-dasharray="5 4"/>'
    return b + T(cx, 470, label, 's')
put(U, 'setup.e3.1', table(300) + title('Four ways to treat a slice') + sc(''.join(treated(130 + 180 * k, l, kd) for k, (l, kd) in enumerate((('air', 'air'), ('lemon', 'lemon'), ('water', 'water'), ('wrapped', 'wrapped')))), -30, -40, 1.05))
put(U, 'setup.e3.2', table(300) + title('After 30 minutes') + sc(''.join(saucer(130 + 180 * k, 400, 150) + slice_(130 + 180 * k, 380, c, '#d98a8a' if k == 0 else RED, 52, 20) + T(130 + 180 * k, 470, l, 's') for k, (l, c) in enumerate((('air', '#b5834a'), ('lemon', '#fff1c0'), ('water', '#fff1c0'), ('wrapped', '#fff1c0')))), -30, -40, 1.05))

# ---------- separating mixtures ----------
MUD = '#9a7048'
def glass(cx, by, fill, lvl=.7, w=120, h=170, specks=0):
    b = tumbler(cx, by, w, h, fill, lvl)
    for k in range(specks): b += dot(cx - w / 2 + 18 + (k * 37) % (w - 36), by - 20 - (k * 53) % int(h * lvl - 30), 4, '#6b4a30')
    return b
U = 'sci.materials.separating-mixtures.L4'
put(U, 'setup.e1.0', table(440) + title('Muddy water and plain water') + glass(250, 430, MUD, .7, specks=9) + glass(550, 430, '#cfeaf7', .7) + T(250, 490, 'soil and salt', 's') + T(550, 490, 'tap water', 's') + T(250, 520, 'stirred', 's'))
def jug(x, y, rot=0): return g(path('M-34,-60 L34,-60 L40,40 Q0,56 -40,40Z', '#e8a33b') + path('M-34,-60 L-62,-74 L-40,-40Z', '#e8a33b') + path('M40,-40 q40,0 40,40 q0,40 -34,40', 'none', 7), x, y, 1, rot)
def strainer_on(cx, y): return path(f'M{cx - 70},{y} L{cx + 70},{y} L{cx + 40},{y + 50} L{cx - 40},{y + 50}Z', '#dfe3ea') + thin(cx - 100, y, cx + 100, y, INK, 6) + path(f'M{cx - 60},{y - 38} L{cx + 60},{y - 38} L{cx},{y + 48}Z', '#fffdf5')
put(U, 'setup.e1.1', table(450) + title('Pour through a filter') + glass(400, 440, '#cfeaf7', .25, 130, 170) + strainer_on(400, 290) + jug(530, 170, -40) + f'<path d="M428,153 Q410,200 404,262" fill="none" stroke="{MUD}" stroke-width="9" stroke-linecap="round"/>' + T(210, 250, 'coffee filter', 's') + T(210, 290, 'in a strainer', 's'))
put(U, 'setup.e1.2', table(470) + rect(120, 430, 560, 50, '#fffdf5', 2) + title('Filtered water beside plain water') + glass(260, 470, '#d5ecf7', .8, 130, 190) + glass(540, 470, '#cfeaf7', .8, 130, 190) + T(260, 525, 'filtered', 's') + T(540, 525, 'plain', 's') + T(400, 130, 'look against white paper', 's'))
def plate(cx, cy, film): return el(cx, cy, 130, 36, STEEL) + el(cx, cy - 4, 100, 24, film if film else '#e6e9ef')
put(U, 'setup.e1.3', rect(60, 80, 680, 300, '#bfe3f5', 4) + sun(630, 170, 40) + rect(40, 380, 720, 40, '#c9a06a', 4) + table(420) + plate(230, 365, '#9fd3ef') + plate(540, 365, '#9fd3ef') + tag(230, 470, 'A', 56) + tag(540, 470, 'B', 56) + T(230, 520, 'filtered water', 's') + T(540, 520, 'plain water', 's') + T(300, 130, 'sunny windowsill', 't'))
def strip_(x, y, w, h, extra=''): return rect(x, y, w, h, '#fffdf5', 2) + extra
put(U, 'setup.e2.0', table(470) + title('A dot of a different pen on each strip') + ''.join(strip_(110 + 160 * k, 100, 70, 330, thin(110 + 160 * k, 360, 180 + 160 * k, 360, '#6a6a72', 4) + circ(145 + 160 * k, 360, 14, c)) for k, c in enumerate(('#1f2440', '#2b6cb0', '#7a3b2e', '#3f8f3a'))) + T(400, 520, 'pencil line 2 cm from the bottom', 's'))
put(U, 'setup.e2.2', table(500) + title('The dot spreads into bands') + rect(330, 100, 140, 350, '#fffdf5', 2)
    + rect(330, 330, 140, 120, '#cfeaf7', 2, 'opacity=".7"') + thin(330, 160, 470, 160, '#6a6a72', 4) + ''.join(rect(330, y, 140, h, c, 0) for y, h, c in ((290, 18, '#4a63d8'), (270, 18, '#e06a9a'), (250, 18, '#f6c744'))) + thin(330, 290, 470, 290, '#fff', 0)
    + circ(400, 420, 11, '#1f2440') + T(560, 170, 'pencil mark', 's') + T(560, 260, 'bands', 's') + T(560, 425, 'start dot', 's') + path('M290,450 L510,450 L490,520 L310,520Z', '#9fd3ef'))
def spoon(x, y, f): return g(el(0, 0, 22, 14, STEEL) + rect(18, -4, 70, 8, STEEL, 4) + el(0, -6, 18, 9, f), x, y)
put(U, 'setup.e3.0', table(450) + title('Same water, three tumblers') + ''.join(glass(150 + 250 * k, 440, '#cfeaf7', .6, 110, 150) + tag(150 + 250 * k, 490, l, 100) for k, l in enumerate(('sand', 'soil', 'salt'))) + ''.join(spoon(200 + 250 * k, 300 - 60, c) for k, c in enumerate(('#e8c86a', '#6b4a30', '#fff'))) + T(400, 560, 'one level tablespoon of each', 's'))
put(U, 'setup.e3.2', table(450) + title('Look at fixed times') + glass(150, 440, '#cfeaf7', .6, 110, 150) + glass(400, 440, '#b88f6a', .6, 110, 150) + glass(650, 440, '#cfeaf7', .6, 110, 150)
    + path('M104,438 L196,438 L194,410 L106,410Z', '#e8c86a') + path('M354,438 L446,438 L444,400 L356,400Z', '#6b4a30') + ''.join(tag(150 + 250 * k, 490, l, 100) for k, l in enumerate(('sand', 'soil', 'salt'))) + T(150, 345, 'settled', 's') + T(400, 345, 'cloudy', 's') + T(650, 345, 'clear', 's'))

# ---------- microbes everywhere ----------
def dish_sim(rounds):
    cells = {(2, 2): 0}
    for r in range(1, rounds + 1):
        for (a, b) in [c for c, v in cells.items() if v < r]:
            for da, db in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                n = (a + da, b + db)
                if 0 <= n[0] < 6 and 0 <= n[1] < 6 and n not in cells: cells[n] = r; break
    return cells
def dish(x, y, cs=60, marks=None, size=6):
    b = ''
    for r in range(size):
        for c in range(size):
            v = (marks or {}).get((r, c))
            b += f'<rect x="{x + c * cs}" y="{y + r * cs}" width="{cs}" height="{cs}" fill="{"#fffdf5" if v is None else ["#7ab648", "#f6c744", "#f28c28", "#e8593b"][min(v, 3)]}" stroke="{INK}" stroke-width="2.5"/>'
            if v is not None: b += T(x + c * cs + cs / 2, y + r * cs + cs / 2 + 8, str(v) if v else 'S', 't')
    return b + f'<rect x="{x}" y="{y}" width="{cs * size}" height="{cs * size}" fill="none" stroke="{INK}" stroke-width="6"/>'
U = 'sci.microorganisms.microbes-everywhere.L4'
put(U, 'setup.e1.0', title('A dish of 6 by 6 squares') + dish(220, 110, 60, {(2, 2): 0}) + T(130, 300, 'row 3', 's') + T(130, 330, 'column 3', 's') + thin(160, 300, 270, 285, INK, 2))
put(U, 'setup.e1.1', title('Each cell shades a neighbour') + dish(120, 110, 60, {(2, 2): 0}) + path('M300,260 L360,260', 'none', 6, extra='marker-end="url(#a)"') + T(290, 90, 'start', 's') + ''.join(T(620, 190 + 50 * k, f'{k + 1}. {w}', 't', 'start') for k, w in enumerate(('right', 'below', 'left', 'above'))))
put(U, 'setup.e1.2', title('Number each new square by its round') + dish(110, 110, 60, {k: v for k, v in dish_sim(3).items()}) + T(600, 220, '0 = start', 's') + T(600, 270, '1, 2, 3 = round', 's') + T(600, 340, '8 cells', 't'))
def bars_chart(x0, y0, series, cw=80):
    b = thin(x0, y0, x0 + cw * 7 + 20, y0, INK, 4) + thin(x0, y0, x0, y0 - 360, INK, 4)
    mx = max(max(a) for a, _ in series)
    for k in range(7):
        for j, (vals, col) in enumerate(series):
            h = 340 * vals[k] / mx; b += rect(x0 + 12 + k * cw + j * 30, y0 - h, 30, h, col, 2)
        b += T(x0 + 12 + k * cw + 30, y0 + 30, str(k), 's')
    return b
_dish = [sum(1 for v in dish_sim(r).values() if v <= r) for r in range(7)]
put(U, 'setup.e1.3', title('Cells in the dish, round by round') + bars_chart(90, 500, ((_dish, GREEN), ([2 ** k for k in range(7)], '#c9ced8'))) + rect(130, 100, 210, 90, '#fff', 8) + rect(146, 116, 22, 22, GREEN, 2) + T(182, 134, 'in the dish', 's', 'start') + rect(146, 150, 22, 22, '#c9ced8', 2) + T(182, 168, 'no limit', 's', 'start') + T(300, 565, 'round', 's'))
def bottle(cx, by, lab, balloon):
    return path(f'M{cx - 50},{by} L{cx - 50},{by - 160} Q{cx - 50},{by - 200} {cx - 20},{by - 220} L{cx - 18},{by - 250} L{cx + 18},{by - 250} L{cx + 20},{by - 220} Q{cx + 50},{by - 200} {cx + 50},{by - 160} L{cx + 50},{by}Z', '#dff2fa') + path(f'M{cx - 49},{by - 2} L{cx - 49},{by - 90} L{cx + 49},{by - 90} L{cx + 49},{by - 2}Z', '#f2d58a', extra='style="stroke:none"') + rect(cx - 22, by - 258, 44, 14, '#c9ced8', 3) + balloon + tag(cx, by + 40, lab)
put('sci.microorganisms.microbes-everywhere.L4', 'setup.e2.0', table(440) + title('Yeast and warm water in both') + bottle(250, 440, 'sugar', path('M232,172 Q222,196 226,246 L274,246 Q278,196 268,172Z', '#e85a8a')) + bottle(550, 440, 'no sugar', path('M532,172 Q522,196 526,246 L574,246 Q578,196 568,172Z', '#e85a8a')))
put('sci.microorganisms.microbes-everywhere.L4', 'setup.e2.2', table(480) + title('A balloon on each bottle') + bottle(250, 480, 'sugar', circ(250, 140, 64, '#e85a8a') + f'<path d="M234,198 L266,198 L264,236 L236,236Z" fill="#e85a8a" stroke="{INK}" stroke-width="4"/>') + bottle(550, 480, 'no sugar', path('M532,212 Q522,236 526,276 L574,276 Q578,236 568,212Z', '#e85a8a')) + T(400, 560, 'measure round with string', 's') + '<ellipse cx="250" cy="140" rx="64" ry="20" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="6 5"/>')
def bread(cx, cy, drops=0, s=1):
    b = g(path('M-60,50 L-60,-20 Q-72,-60 -30,-62 Q0,-76 30,-62 Q72,-60 60,-20 L60,50Z', '#e8c386') + path('M-48,40 L-48,-14 Q-52,-44 -26,-48 Q0,-58 26,-48 Q52,-44 48,-14 L48,40Z', '#fbe9c0', extra='style="stroke:none"'), cx, cy, s)
    for k in range(drops): b += drop(cx - 30 + 15 * k, cy - 4 + 14 * (k % 2), .5)
    return b
def bag(cx, cy, w=170, h=140): return f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="#fff" opacity=".45" stroke="{INK}" stroke-width="4"/>'
put('sci.microorganisms.microbes-everywhere.L4', 'setup.e3.0', table(400) + title('5 drops on each bread') + el(400, 450, 340, 60, WHITE) + ''.join(bread(180 + 220 * k, 400, 5) + T(180 + 220 * k, 500, l, 's') for k, l in enumerate(('counter', 'window', 'sealed'))))
put('sci.microorganisms.microbes-everywhere.L4', 'setup.e3.1', rect(30, 340, 300, 60, '#c9a06a', 4) + rect(30, 400, 300, 200, '#a9794a', 0) + rect(440, 60, 300, 260, '#bfe3f5', 6) + sun(670, 120, 30) + rect(420, 320, 340, 30, '#c9a06a', 4)
    + bread(150, 290, 0, .8) + bread(570, 270, 0, .8) + bread(400, 480, 0, .8) + bag(400, 480) + T(180, 450, 'on the counter', 's') + T(590, 385, 'near the window', 's') + T(400, 575, 'sealed at once', 's') + title('Two open, one sealed'))
put('sci.microorganisms.microbes-everywhere.L4', 'setup.e3.2', rect(60, 80, 680, 460, '#2a2f45', 10) + rect(60, 300, 680, 18, '#8a6a42', 0) + rect(60, 520, 680, 18, '#8a6a42', 0)
    + ''.join(g(bag(0, 0, 150, 120) + bread(0, 0, 0, .65) + rect(-80, -70, 70, 22, '#f6c744', 2, 'opacity=".85"'), 160 + 240 * k, 220) for k in range(3)) + rect(250, 380, 300, 90, '#fff6e0', 8) + T(400, 435, 'do not open', 't') + title('Sealed, in a closed cupboard').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2a2f45"'))

# ---------- colours of fruit and flowers ----------
CAB, TUR, BEET = '#7a3fa0', '#f2b81c', '#c2185b'
def tomato(x, y, r=34, col='#8fcf4a'): return circ(x, y, r, col) + path(f'M{x - 14},{y - r + 4} l14,-10 l14,10 l-14,4Z', '#3f8f3a')
def banana(x, y, s=1): return g(path('M-70,-10 Q-20,60 70,-30 Q80,-40 76,-26 Q10,90 -76,10Z', '#f6d33a') + dot(-20, 22, 3, BROWN) + dot(10, 20, 3, BROWN) + dot(36, 8, 3, BROWN), x, y, s)
U = 'sci.plants.colours-of-fruit-and-flowers.L4'
put(U, 'setup.e1.0', table(430) + title('Three coloured liquids to make') + bowl(190, 420, 240, 100, STEEL) + '<ellipse cx="190" cy="326" rx="108" ry="13" fill="#7a3fa0"/>' + ''.join(circ(150 + 28 * k, 322 + 3 * (k % 2), 12, '#a56bc9') for k in range(3))
    + el(400, 430, 90, 22, WHITE) + path('M330,425 Q400,350 470,425Z', TUR) + bowl(620, 420, 220, 90, STEEL) + '<ellipse cx="620" cy="336" rx="98" ry="12" fill="#c2185b"/>' + ''.join(circ(580 + 26 * k, 332, 10, '#8e0f40') for k in range(4))
    + T(190, 490, 'purple cabbage', 's') + T(400, 490, 'turmeric', 's') + T(620, 490, 'beetroot', 's'))
put(U, 'setup.e1.1', table(560) + rect(150, 90, 620, 440, '#fffdf5', 4) + title('Three cups in a row for each liquid')
    + ''.join(cup(260 + 150 * c, 190 + 130 * r, 80, 80, '#eaf6fb') + f'<path d="M{262 + 150 * c - 38},{190 + 130 * r - 40} L{262 + 150 * c - 34},{190 + 130 * r - 2} L{262 + 150 * c + 34},{190 + 130 * r - 2} L{262 + 150 * c + 38},{190 + 130 * r - 40}Z" fill="{col}" opacity=".85" stroke="none"/>' for r, col in enumerate((CAB, TUR, BEET)) for c in range(3))
    + ''.join(tag(70, 160 + 130 * r, l, 100) for r, l in enumerate(('cabbage', 'turmeric', 'beetroot'))))
put(U, 'setup.e2.0', table(400) + title('Three pairs of green tomatoes') + ''.join(tomato(130 + 150 * k, 340) + tomato(200 + 150 * k, 340) for k in range(3)) + banana(650, 350, .9) + T(650, 440, 'ripe banana', 's') + T(300, 470, '3 equal pairs', 's'))
def paper_bag(cx, by, w=170, h=190): return path(f'M{cx - w / 2},{by} L{cx - w / 2 + 6},{by - h} L{cx + w / 2 - 6},{by - h} L{cx + w / 2},{by}Z', '#c9a06a') + path(f'M{cx - w / 2 + 6},{by - h} q{w / 2 - 6},-22 {w - 12},0', 'none', 4)
def bag_items(cx, by, n, ban):
    return ''.join(tomato(cx - 28 + 56 * k, by - 190, 28) for k in range(n)) + (banana(cx, by - 205, .55) if ban else '')
put(U, 'setup.e2.1', table(430) + title('Banana bag, empty bag, open plate') + paper_bag(170, 430) + bag_items(170, 440, 2, True) + paper_bag(400, 430) + bag_items(400, 440, 2, False) + el(640, 430, 120, 28, WHITE) + tomato(600, 395, 28) + tomato(660, 395, 28)
    + T(170, 480, 'with banana', 's') + T(400, 480, 'empty bag', 's') + T(640, 480, 'open plate', 's'))
put(U, 'setup.e2.2', rect(480, 70, 270, 280, '#bfe3f5', 6) + sun(620, 150, 32) + T(615, 330, 'window', 's') + rect(40, 330, 380, 24, '#a9794a', 4) + rect(60, 354, 16, 160, '#a9794a', 2) + rect(384, 354, 16, 160, '#a9794a', 2)
    + paper_bag(110, 330, 100, 110) + paper_bag(240, 330, 100, 110) + el(360, 322, 54, 12, WHITE) + tomato(340, 300, 20) + tomato(380, 300, 20) + title('One shelf, away from the sun')
    + T(400, 400, 'out of direct sun', 's'))
put(U, 'setup.e3.0', table(430) + title('A green line near the bottom') + rect(250, 100, 90, 360, '#fffdf5', 2) + thin(250, 400, 340, 400, '#2e9a3a', 10) + leaf(560, 330, 90, 50, -25, '#3f9a3e') + T(560, 440, 'crushed spinach', 's') + T(120, 440, '2 cm', 's') + thin(180, 400, 180, 460, INK, 3) + thin(170, 400, 190, 400) + thin(170, 460, 190, 460))
put(U, 'setup.e3.1', table(480) + title('Only the tip touches the liquid') + rect(240, 160, 320, 14, '#e3c58f', 4) + rect(380, 174, 52, 290, '#fffdf5', 2) + thin(380, 380, 432, 380, '#2e9a3a', 8) + tumbler(400, 500, 200, 170, '#d9eef7', .3) + T(400, 560, 'a little alcohol', 's') + T(640, 190, 'pencil', 's') + T(640, 330, 'strip', 's'))
put(U, 'setup.e3.2', table(500) + title('Bands after 30 minutes') + rect(330, 90, 140, 380, '#fffdf5', 2) + ''.join(rect(330, y, 140, h, c, 0) for y, h, c in ((200, 26, '#f2b81c'), (226, 40, '#9bc53d'), (266, 50, '#2e9a3a'))) + thin(330, 130, 470, 130, '#6a6a72', 3) + T(600, 120, 'liquid front', 's') + T(600, 215, 'orange-yellow', 's') + T(600, 255, 'yellow-green', 's') + T(600, 305, 'green', 's') + thin(480, 215, 515, 215, INK, 2) + thin(480, 255, 515, 255, INK, 2) + thin(480, 300, 515, 300, INK, 2))

# ---------- fresh air in the house ----------
def aa(x1, y1, x2, y2, col=BLUE, w=10, dash=False):
    a = math.atan2(y2 - y1, x2 - x1); L = w * 2 + 14
    hx, hy = x2 - math.cos(a) * L * .7, y2 - math.sin(a) * L * .7
    p = [(x2, y2), (hx + math.sin(a) * L * .6, hy - math.cos(a) * L * .6), (hx - math.sin(a) * L * .6, hy + math.cos(a) * L * .6)]
    sh = f'<line x1="{x1}" y1="{y1}" x2="{hx:.0f}" y2="{hy:.0f}" stroke-linecap="round"'
    body = (f'{sh} stroke="{col}" stroke-width="{w}" stroke-dasharray="14 10"/>' if dash else f'{sh} stroke="{INK}" stroke-width="{w + 5}"/>{sh} stroke="{col}" stroke-width="{w}"/>')
    return body + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
def pie(cx, cy, r, fr, cols):
    b, a0 = '', 0
    for f, c in zip(fr, cols):
        x0, y0 = pol(cx, cy, r, a0 * 360); x1, y1 = pol(cx, cy, r, (a0 + f) * 360)
        b += path(f'M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if f > .5 else 0} 1 {x1:.1f},{y1:.1f}Z', c); a0 += f
    return b
def thermo(x, y, h=200, col=RED, lvl=.5):
    return rect(x - 11, y - h, 22, h, '#fff', 11) + rect(x - 5, y - h * lvl, 10, h * lvl, col, 4) + circ(x, y + 6, 20, col) + ''.join(thin(x + 11, y - h + 20 + 20 * k, x + 20, y - h + 20 + 20 * k, INK, 2) for k in range(int((h - 20) / 20)))
def fan(x, y, r=60, rot=0): return circ(x, y, r, '#dfe9f2') + ''.join(g(el(0, -r * .5, r * .22, r * .45, BLUE), x, y, 1, rot + 120 * k) for k in range(3)) + circ(x, y, 9, '#3a3f55')
def window(x, y, w=110, h=140, open_=False): return rect(x, y, w, h, '#bfe3f5', 4) + thin(x + w / 2, y, x + w / 2, y + h, INK, 4) + thin(x, y + h / 2, x + w, y + h / 2, INK, 4)
U = 'sci.air.fresh-air-in-the-house.L5'
put(U, 'term.2', title('What air is made of') + pie(260, 330, 190, (.78, .21, .01), (BLUE, GREEN, YEL)) + T(560, 180, '78 nitrogen', 't', 'start') + T(560, 330, '21 oxygen', 't', 'start') + T(560, 480, '1 other gases', 't', 'start') + rect(520, 160, 30, 30, BLUE, 4) + rect(520, 310, 30, 30, GREEN, 4) + rect(520, 460, 30, 30, YEL, 4) + T(560, 215, 'out of every 100', 's', 'start'))
put(U, 'term.5', table(470) + rect(300, 260, 170, 210, STEEL, 16) + el(385, 262, 85, 14, '#e6e9ef') + ''.join(circ(x, y, 6, '#e8f6ff') for x, y in scatter(318, 290, 135, 150, 16)) + aa(100, 330, 290, 330, '#e8f6ff', 12) + aa(100, 390, 290, 380, '#e8f6ff', 12) + T(190, 290, 'warm breath', 's') + T(385, 520, 'cold steel: mist forms', 's') + title('Mist on a cold tumbler'))
put(U, 'term.7', title('1 part in a million') + rect(150, 100, 500, 370, '#fff', 8) + ''.join(dot(165 + 11 * c, 118 + 11 * r, 2.5, '#a8a8b4') for r in range(31) for c in range(44)) + circ(407, 290, 9, RED) + T(400, 520, 'one red dot among a million', 's') + T(400, 560, 'is 1 ppm', 't'))
put(U, 'term.9', title('Air changes in one hour') + rect(220, 150, 360, 280, '#fbe9c8', 6) + rect(220, 150, 360, 280, 'none', 6) + aa(60, 290, 215, 290) + aa(585, 290, 740, 290) + T(400, 300, 'room', 't') + clock(660, 160, 50, 1, 0) + T(660, 235, '1 hour', 's') + T(150, 260, 'fresh', 's') + T(670, 330, 'old air out', 's'))
put(U, 'term.13', table(380) + title('A pinch of powder') + rect(200, 330, 400, 90, '#c9ced8', 14) + el(400, 330, 110, 24, '#e6e9ef') + path('M360,326 Q400,270 440,326Z', '#fff') + rect(500, 350, 80, 40, '#2a2f45', 6) + T(540, 380, '0.0', 's').replace('class="s"', 'class="s" style="fill:#7fff9a;stroke:none"') + T(400, 480, 'kitchen scale', 's') + T(400, 250, 'a tiny pinch', 's'))
put(U, 'term.14', rect(0, 0, 800, 600, '#1f2440', 0) + path('M150,300 L700,130 L700,470Z', '#fff3a0', extra='opacity=".45" style="stroke:none"') + rect(60, 270, 110, 60, '#c9ced8', 8) + rect(40, 285, 30, 30, '#3a3f55', 4) + ''.join(circ(260 + (k * 97) % 400, 300 + ((k * 61) % 150) - 75 * (260 + (k * 97) % 400 - 150) / 550, 3.5, '#fff') for k in range(26)) + T(400, 80, 'dust floating in the beam', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"'))
def wall_kitchen(): return rect(60, 90, 680, 410, '#f6dca9', 4) + rect(60, 430, 680, 70, '#a9794a', 0) + rect(80, 400, 240, 30, '#9aa0ab', 4)
put(U, 'term.15', wall_kitchen() + rect(560, 130, 120, 70, '#9aa0ab', 6) + ''.join(thin(575, 145 + 14 * k, 665, 145 + 14 * k, INK, 4) for k in range(4)) + aa(620, 125, 620, 40, ORG, 10) + path('M140,330 L260,330 L250,400 L150,400Z', STEEL) + path('M150,320 q-10,-30 20,-40', 'none', 4) + T(620, 250, 'high grill', 's') + T(400, 470, 'kitchen', 's') + T(300, 60, 'warm air goes up and out', 's'))
put(U, 'term.20', wall_kitchen() + circ(580, 220, 85, '#dfe9f2') + ''.join(g(el(0, -40, 20, 40, BLUE), 580, 220, 1, 120 * k + 20) for k in range(3)) + circ(580, 220, 12, '#3a3f55') + aa(670, 190, 760, 170, ORG, 9) + aa(670, 250, 760, 270, ORG, 9) + T(580, 340, 'wall fan', 's') + title('Exhaust fan'))
put(U, 'term.21', rect(100, 270, 600, 18, '#a9794a', 0) + rect(100, 288, 600, 230, '#fbe9c8', 0) + path('M60,270 L400,120 L740,270Z', '#c9783c') + rect(300, 100, 40, 190, '#9aa0ab', 4) + rect(280, 70, 80, 36, '#7f858f', 4) + rect(190, 410, 140, 108, '#8a6a52', 6) + path('M200,410 L320,410 L310,370 L210,370Z', STEEL) + ''.join(aa(320, 60 - 0, 320, 20, '#d7dae2', 8) for _ in range(0)) + wl([(320, 55), (310, 30), (335, 10)], '#bfc3cc', 8) + T(260, 455, 'stove', 's', 'middle') + T(60, 140, 'chimney through the roof', 's', 'start') + T(420, 560, 'smoke leaves the room', 's'))
put(U, 'term.23', title('A hair and a tiny particle') + rect(60, 220, 680, 112, '#5b3c2a', 56) + dot(280, 470, 2.5, '#5b3c2a') + T(400, 200, 'a hair', 't') + T(280, 510, 'a PM2.5 particle', 's') + aa(420, 470, 300, 470, INK, 3) + T(560, 475, 'about 30 times thinner', 's'))
put(U, 'term.27', rect(80, 100, 640, 420, '#fbe9c8', 8) + rect(80, 480, 640, 40, '#c9a06a', 0) + window(120, 140, 120, 150).replace('#bfe3f5', '#9fb8c8') + path('M440,480 L520,480 L505,445 L455,445Z', '#3a3f55') + ''.join(circ(468 + 16 * k, 445, 9, ORG) for k in range(3)) + el(485, 443, 34, 8, '#f25c1c')
    + aa(500, 400, 620, 300, '#a9a9b8', 9, True) + aa(470, 400, 380, 280, '#a9a9b8', 9, True) + T(490, 560, 'glowing sigri', 's') + T(230, 340, 'window shut', 's') + T(560, 210, 'invisible gas', 's') + title('Closed room, sigri burning'))
put(U, 'term.29', table(440) + title('Gas flame') + rect(280, 410, 240, 30, '#3a3f55', 6) + circ(400, 408, 40, '#9aa0ab') + ''.join(path(f'M{400 + dx},410 q{-8 if dx < 0 else 8},-38 0,-60 q{8 if dx < 0 else -8},22 0,60Z', BLUE) for dx in (-22, 0, 22)) + aa(400, 320, 400, 130, '#d7dae2', 9, True) + T(400, 100, 'gas goes into the air', 's') + T(400, 500, 'burner', 's'))
put(U, 'term.30', title('Corner of a bathroom ceiling') + poly([(0, 120), (400, 330), (400, 600), (0, 600)], '#cfe6e8') + poly([(800, 120), (400, 330), (400, 600), (800, 600)], '#e3f0f0') + poly([(0, 0), (800, 0), (800, 120), (400, 330), (0, 120)], '#f4efe4') + thin(400, 330, 400, 600, INK, 4) + thin(0, 120, 400, 330, INK, 4) + thin(800, 120, 400, 330, INK, 4)
    + path('M330,360 Q330,420 380,430 Q420,450 470,420 Q500,380 450,350 Q420,330 380,345Z', '#4b4f52') + T(400, 520, 'grey-black patch', 's'))
def fuzz(cx, cy, r, col='#4f5a46'): return circ(cx, cy, r, col) + ''.join(dot(cx + r * 1.15 * math.cos(k * .9), cy + r * 1.15 * math.sin(k * .9), 6, col) for k in range(7))
put(U, 'term.31', table(440) + title('Two fungi') + rect(130, 240, 54, 190, '#f4efe4', 14) + path('M60,250 Q60,110 157,110 Q254,110 254,250Z', '#c2584a') + ''.join(circ(100 + 45 * k, 190 - 20 * (k % 2), 10, '#fff') for k in range(3)) + T(157, 490, 'mushroom', 's') + rect(430, 130, 280, 300, '#f4efe4', 6) + fuzz(560, 280, 70) + fuzz(620, 230, 40) + T(570, 490, 'mould', 's'))
put(U, 'term.32', rect(60, 100, 380, 420, '#f4efe4', 6) + fuzz(220, 320, 80) + fuzz(290, 260, 40) + ''.join(dot(480 + 40 * (k % 5) + 6 * k, 200 + 50 * (k % 7) + 14 * (k // 5), 5, '#4f5a46') for k in range(18)) + aa(440, 300, 620, 300, '#d7dae2', 8, True) + T(220, 560, 'mould on a wall', 's') + T(620, 130, 'tiny spores float away', 's') + title('Mould spores'))
def mite(x, y, s=1):
    b = ''.join(thin(-34, -6 + 18 * k, -62 - 8 * (k % 2), 4 + 18 * k, '#7b6a5a', 6) + thin(34, -6 + 18 * k, 62 + 8 * (k % 2), 4 + 18 * k, '#7b6a5a', 6) for k in range(4))
    return g(b + el(0, 22, 46, 58, '#e7dccb') + el(0, -42, 22, 18, '#d4c6b0') + dot(-8, -46, 4) + dot(8, -46, 4) + ''.join(thin(-30 + 15 * k, 5 + 22 * (k % 2) + 10, 30 - 15 * k, 5, '#cbbda5', 2) for k in range(0)), x, y, s)
put(U, 'term.33', title('A dust mite, drawn huge') + el(400, 480, 300, 80, '#e6ecf5') + el(400, 470, 270, 62, '#fff') + thin(160, 470, 640, 470, '#c5cbd8', 3) + mite(400, 260, 2.1) + T(400, 575, 'on a pillow', 's'))
put(U, 'term.35', title('Tiny drops hang high in the room') + rect(120, 100, 560, 400, '#fbe9c8', 6) + rect(120, 460, 560, 40, '#c9a06a', 0) + ''.join(circ(x, y, 5, '#9fd3ef') for x, y in scatter(140, 115, 520, 130, 30)) + T(400, 360, 'drops float near the ceiling', 's'))
def jaali(x, y, w, h):
    b = rect(x, y, w, h, '#c9a06a', 4)
    for r in range(4):
        for c in range(6): b += f'<polygon points="{x + 25 + c * (w - 50) / 6 + 20},{y + 22 + r * (h - 44) / 4} {x + 25 + c * (w - 50) / 6 + 40},{y + 22 + r * (h - 44) / 4 + 24} {x + 25 + c * (w - 50) / 6 + 20},{y + 22 + r * (h - 44) / 4 + 48} {x + 25 + c * (w - 50) / 6},{y + 22 + r * (h - 44) / 4 + 24}" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
    return b
put(U, 'term.37', title('A carved stone jaali') + rect(0, 460, 800, 140, '#d9c9a0', 0) + jaali(230, 90, 340, 290) + ''.join(f'<polygon points="{250 + c * 52 + 16},{455 + 40 * r} {250 + c * 52 + 40},{475 + 40 * r} {250 + c * 52 + 16},{495 + 40 * r} {250 + c * 52 - 6},{475 + 40 * r}" fill="#ffe68a" stroke="none"/>' for r in range(2) for c in range(6)) + sun(90, 140, 36) + T(400, 580, 'light patches on the floor', 's'))
def mound(cx, by, w=420, h=380):
    b = path(f'M{cx - w / 2},{by} Q{cx - w / 4},{by - h * .6} {cx - 24},{by - h} L{cx + 24},{by - h} Q{cx + w / 4},{by - h * .6} {cx + w / 2},{by}Z', '#b5764a')
    for k in (-1, 1): b += path(f'M{cx + k * 70},{by} Q{cx + k * 66},{by - h * .5} {cx + k * 30},{by - h + 14}', 'none', 3)
    return b
put(U, 'term.39', rect(-10, 500, 820, 110, '#8a6a42', 0) + mound(400, 500) + aa(320, 440, 350, 200, ORG, 7) + aa(480, 440, 450, 200, ORG, 7) + title('A termite mound') + T(180, 250, 'air moves through', 's') + T(180, 280, 'the ridges', 's'))
put(U, 'term.40', title('A fine mesh catches dust') + rect(360, 110, 18, 380, '#c9ced8', 4) + ''.join(thin(360, 120 + 20 * k, 378, 120 + 20 * k, INK, 2) for k in range(19)) + ''.join(dot(342 + (k * 7) % 14, 125 + 18 * k % 360, 6, '#7a6a5a') for k in range(20)) + aa(80, 300, 330, 300, BLUE, 10) + aa(400, 300, 700, 300, BLUE, 10) + T(220, 240, 'air with dust', 's') + T(560, 240, 'cleaner air', 's') + T(369, 540, 'mesh', 's'))
put(U, 'term.41', rect(0, 0, 800, 600, '#d5d3d0', 0) + ''.join(rect(20 + 90 * k, 130 + 25 * (k % 3), 80, 300 - 25 * (k % 3), c, 4) for k, c in enumerate(('#c9a06a', '#e8b36a', '#b78a6a', '#d9a066', '#c98a6a', '#e0b080', '#c9a06a', '#b8845a', '#d9a066'))) + poly([(0, 560), (800, 560), (800, 600), (0, 600)], '#6e6e78') + rect(0, 430, 800, 130, '#8a8a92', 0) + rect(0, 0, 800, 600, '#b8b6b2', 0, 'opacity=".55"') + title('A city lane in haze') + T(400, 520, 'grey haze', 't'))
put(U, 'term.42', table(470) + title('Fan and air conditioner') + fan(150, 330, 70) + rect(140, 400, 20, 70, '#3a3f55', 4) + rect(250, 420, 70, 50, GREEN, 4) + T(285, 405, 'small', 's') + rect(430, 110, 220, 90, WHITE, 14) + thin(445, 175, 635, 175, INK, 4) + aa(500, 225, 470, 310, '#9fd3ef', 8) + aa(590, 225, 610, 310, '#9fd3ef', 8) + rect(690, 160, 70, 310, RED, 4) + T(725, 145, 'big', 's') + T(200, 530, 'fan', 's') + T(540, 530, 'air conditioner', 's') + T(400, 575, 'electricity used', 's'))
put(U, 'term.44', table(470) + title('Thermometer and ruler') + tumbler(250, 470, 160, 200, '#bfe3f5', .6) + thermo(260, 400, 250, RED, .55) + rect(480, 120, 70, 350, '#f2d58a', 4) + ''.join(thin(480, 140 + 20 * k, 480 + (40 if k % 5 == 0 else 22), 140 + 20 * k, INK, 3) for k in range(17)) + T(515, 505, 'ruler', 's') + T(250, 520, 'thermometer in a cup', 's'))
put(U, 'term.45', title('Air under a door') + rect(60, 80, 680, 450, '#f4efe4', 4) + rect(240, 110, 320, 380, '#a9794a', 6) + rect(250, 110, 300, 370, '#b98a58', 4) + circ(520, 300, 14, '#f6c744') + rect(240, 490, 320, 36, '#fffdf5', 0) + aa(80, 508, 230, 508, BLUE, 8) + aa(570, 508, 720, 508, BLUE, 8) + T(400, 590, 'air through the gap at the bottom', 's'))

def doorway(pole_y, strip, arrows=False):
    """side view: room on the left, hall on the right, the wall above the doorway, a pole with a paper strip"""
    b = rect(-10, 500, 820, 120, '#c9a06a', 0) + rect(-10, 70, 820, 24, '#d8c3a0', 0) + rect(370, 90, 60, 100, '#d8c3a0', 0) + T(200, 150, 'room', 't') + T(600, 150, 'hall', 't')
    if pole_y: b += rect(392, pole_y, 16, 500 - pole_y, '#7f858f', 4) + rect(360, 490, 80, 16, '#7f858f', 4)
    if strip == 'lean': b += path(f'M402,{pole_y} L470,{pole_y + 100} L440,{pole_y + 114} L388,{pole_y + 12}Z', '#fff')
    if strip == 'hang': b += rect(408, pole_y, 24, 110, '#fff', 3)
    if arrows: b += aa(250, 250, 560, 250, ORG, 10) + aa(560, 440, 250, 440, BLUE, 10) + T(660, 235, 'out at the top', 's') + T(160, 480, 'in at the bottom', 's')
    return b
put(U, 'setup.e1.1', title('A strip at the top of the gap') + doorway(190, 'lean') + T(600, 330, 'strip leans out', 's'))
put(U, 'setup.e1.2', title('A strip at waist height') + doorway(330, 'hang') + T(580, 330, 'hangs straight down', 's'))
put(U, 'setup.e1.3', title('Which way does the air go?') + doorway(None, None, True))
put(U, 'setup.e2.0', table(470) + title('One thermometer in the breeze, one out') + rect(60, 400, 700, 20, '#a9794a', 4) + fan(130, 300, 60, 20) + rect(120, 350, 20, 50, '#3a3f55', 4) + aa(210, 290, 290, 290, '#9fd3ef', 9) + aa(210, 340, 290, 340, '#9fd3ef', 9) + thermo(350, 400, 150) + rect(450, 220, 30, 180, '#c9ced8', 4) + thermo(580, 400, 150) + T(350, 460, 'in the breeze', 's') + T(600, 460, 'out of the breeze', 's') + T(465, 210, 'book', 's'))
put(U, 'setup.e2.2', table(470) + title('A wet cloth on one bulb') + rect(60, 400, 700, 20, '#a9794a', 4) + fan(130, 300, 60, 20) + rect(120, 350, 20, 50, '#3a3f55', 4) + aa(210, 290, 290, 290, '#9fd3ef', 9) + aa(210, 340, 290, 340, '#9fd3ef', 9) + thermo(380, 400, 160) + el(380, 403, 28, 26, '#7cc4ec') + ''.join(drop(380 + dx, 450, .4) for dx in (-12, 12)) + thermo(580, 400, 160) + T(380, 495, 'wet cloth', 's') + T(580, 495, 'dry', 's'))

# ---------- bigger pictures ----------
put(U, 'expl.11', title('Same bedroom, two ways to sleep') + thin(400, 90, 400, 560, INK, 2) + rect(30, 120, 350, 400, '#fbe9c8', 6) + rect(30, 480, 350, 40, '#c9a06a', 0) + window(60, 150, 100, 120) + rect(120, 380, 220, 70, '#7ab0d9', 8) + rect(110, 360, 60, 40, WHITE, 8)
    + path('M260,500 q20,-8 40,0 q20,8 30,-6 q-12,-12 -30,-10 q-20,-10 -40,6Z', '#3a3f55') + circ(295, 492, 8, ORG) + ''.join(circ(250 + 18 * k, 420 - 22 * k, 7, '#b8b8c4') for k in range(5)) + T(205, 570, 'coil, windows shut', 's')
    + rect(420, 120, 350, 400, '#fbe9c8', 6) + rect(420, 480, 350, 40, '#c9a06a', 0) + rect(450, 150, 100, 120, '#bfe3f5', 4) + rect(450, 150, 60, 120, '#9fd3ef', 2) + rect(510, 380, 220, 70, '#7ab0d9', 8) + rect(500, 360, 60, 40, WHITE, 8)
    + path('M470,260 L605,340 L740,260 L740,470 L470,470Z', WHITE, extra='opacity=".55"') + aa(440, 190, 520, 220, BLUE, 8) + T(595, 570, 'net, window open', 's'))
put(U, 'expl.12', title('Damp corner, and a sunny balcony') + thin(400, 90, 400, 560, INK, 2) + poly([(30, 110), (210, 200), (210, 520), (30, 520)], '#cfe6e8') + poly([(390, 110), (210, 200), (210, 520), (390, 520)], '#e3f0f0') + poly([(30, 110), (390, 110), (210, 200)], '#f4efe4') + path('M175,225 Q170,280 205,290 Q240,300 255,260 Q250,225 215,215Z', '#4b4f52') + T(210, 570, 'dark mould patch', 's')
    + rect(420, 110, 350, 400, '#bfe3f5', 4) + sun(700, 170, 36) + rect(420, 420, 350, 20, '#a9794a', 0) + g(rect(0, 0, 150, 40, '#9ad0e8', 14) + thin(20, 20, 130, 20, '#f6f6f6', 3), 450, 370, 1, -6) + g(rect(0, 0, 150, 40, '#f4a6b8', 14), 610, 360, 1, 6) + rect(520, 310, 80, 50, WHITE, 18) + T(595, 570, 'mattresses and pillows in the sun', 's'))
put(U, 'expl.15', title('Light and air through a jaali') + rect(0, 470, 800, 130, '#d9c9a0', 0) + jaali(250, 90, 330, 280) + sun(100, 120, 34) + aa(170, 200, 240, 230, '#ffd84a', 7) + ''.join(aa(80 + 0, 180 + 50 * k, 240, 180 + 50 * k, BLUE, 6) for k in range(0)) + ''.join(aa(600, 150 + 45 * k, 720, 150 + 45 * k, BLUE, 7) for k in range(4)) + ''.join(aa(110, 220 + 45 * k, 240, 220 + 45 * k, BLUE, 7) for k in range(1, 4))
    + ''.join(f'<polygon points="{270 + c * 52 + 16},{490 + 40 * r} {270 + c * 52 + 40},{510 + 40 * r} {270 + c * 52 + 16},{530 + 40 * r} {270 + c * 52 - 6},{510 + 40 * r}" fill="#ffe68a" stroke="none"/>' for r in range(2) for c in range(5)) + T(660, 330, 'air out', 's') + T(130, 420, 'air in', 's') + T(400, 585, 'sun patches', 's'))

def bee(x, y, s=1): return g(el(-6, -16, 14, 8, '#dfeaf5', -30) + el(0, 0, 18, 12, YEL) + thin(-4, -11, -4, 11, INK, 4) + thin(6, -11, 6, 11, INK, 4) + circ(-20, 0, 7, INK), x, y, s)
put(U, 'expl.17', title('A termite mound breathes') + rect(-10, 520, 820, 90, '#8a6a42', 0) + mound(230, 520, 380, 400) + rect(205, 150, 50, 370, '#6b4a30', 4) + ''.join(rect(x, 190, 18, 330, '#6b4a30', 4) for x in (120, 340)) + aa(230, 230, 230, 480, BLUE, 8) + ''.join(aa(x + 9, 480, x + 9, 220, ORG, 6) for x in (120, 340)) + T(230, 575, 'centre: air sinks', 's') + T(230, 100, 'ridges: air rises', 's')
    + rect(520, 330, 220, 190, '#e8c386', 10) + rect(560, 480, 140, 40, '#6b4a30', 4) + ''.join(bee(580 + 30 * k, 450, 1.1) for k in range(4)) + ''.join(aa(600 + 30 * k, 395, 600 + 30 * k, 345, '#9fd3ef', 5) for k in range(0)) + aa(630, 560, 630, 530, BLUE, 6) + T(630, 300, 'hive: bees fan air in', 's'))
def pot(x, y, s=1): return g(path('M-14,0 L14,0 L10,22 L-10,22Z', '#c2584a') + line([(0, 0), (0, -26)], 4, 'stroke="#3f8f3a"') + el(-9, -26, 10, 6, '#5fae4a', -30) + el(9, -26, 10, 6, '#5fae4a', 30), x, y, s)
put(U, 'expl.19', title('One plant in a box, a hundred in a room') + thin(400, 90, 400, 560, INK, 2) + rect(60, 150, 280, 240, '#dff2fa', 10) + pot(200, 330, 2.2) + rect(60, 150, 280, 240, 'none', 10) + T(200, 430, 'sealed glass box', 's')
    + thin(110, 470, 110, 560, INK, 3) + thin(110, 560, 300, 560, INK, 3) + wl([(115, 480), (180, 500), (240, 535), (295, 552)], RED, 5) + T(210, 590, 'chemical in the air', 's')
    + rect(440, 150, 320, 240, '#fbe9c8', 6) + ''.join(pot(475 + 28 * c, 215 + 17 * r, .36) for r in range(10) for c in range(10)) + window(690, 160, 56, 50) + '<ellipse cx="718" cy="185" rx="46" ry="40" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="9 7"/>' + T(600, 430, 'a hundred plants', 's') + T(600, 465, 'one open window', 's'))

# ---------- animal behaviour: shared pieces ----------
def bird(x, y, s=1, body='#8a6a50', belly='#e8d9c0', flip=1, beak=ORG, open_=False, cap=None, tail=None):
    """songbird side view facing right (flip=-1 faces left); (x, y) is the middle of the body"""
    b = poly([(-48, 4), (-108, -14), (-102, 18)], tail or body) + el(0, 0, 54, 34, body) + el(8, 12, 38, 20, belly) + el(-10, -4, 32, 18, body, -10) + thin(-30, 2, 10, 6, INK, 3)
    b += circ(50, -26, 23, cap or body) + (el(56, -18, 14, 12, belly) if cap else '') + dot(58, -30, 4)
    b += (poly([(70, -32), (98, -38), (72, -26)], beak) + poly([(72, -24), (96, -16), (70, -18)], beak)) if open_ else poly([(70, -30), (98, -22), (70, -17)], beak)
    b += thin(-4, 32, -4, 56, INK, 4) + thin(14, 32, 14, 56, INK, 4)
    return g(b, x, y, s) if flip == 1 else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def flybird(x, y, s=1, body='#6b4a3a', flip=1):
    b = el(0, 0, 40, 20, body) + circ(40, -6, 14, body) + poly([(52, -8), (70, -4), (52, 0)], ORG) + dot(46, -10, 3) + poly([(-36, 2), (-80, 8), (-36, 12)], body)
    b += path('M-10,-10 Q-30,-70 -62,-80 Q-40,-40 0,-8Z', body) + path('M5,-8 Q10,-70 -10,-96 Q30,-50 28,-8Z', '#8a6a50')
    return f'<g transform="translate({x} {y}) scale({flip * s} {s})">{b}</g>'
def sound(x, y, n=3, col=BLUE, ang=0, r0=34, dr=24, spread=38, w=6):
    return ''.join(f'<path d="M{x + math.cos(math.radians(ang - spread)) * (r0 + dr * k):.0f},{y + math.sin(math.radians(ang - spread)) * (r0 + dr * k):.0f} A{r0 + dr * k},{r0 + dr * k} 0 0 1 {x + math.cos(math.radians(ang + spread)) * (r0 + dr * k):.0f},{y + math.sin(math.radians(ang + spread)) * (r0 + dr * k):.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for k in range(n))
def meerkat(x, y, s=1):
    b = path('M-14,40 Q-60,50 -70,10', 'none', 6) + el(0, 0, 28, 58, '#c9a06a') + el(4, 10, 16, 36, '#e8d3a8') + ''.join(thin(-8, -20 + 18 * k, 14, -20 + 18 * k, '#8a6a42', 4) for k in range(3))
    b += el(6, -72, 18, 24, '#d9b98a') + el(20, -64, 14, 9, '#d9b98a') + dot(32, -64, 4) + el(2, -76, 9, 12, '#4a3a2a') + dot(8, -76, 3, WHITE) + poly([(-6, -92), (-2, -104), (4, -92)], '#4a3a2a')
    b += thin(10, -36, 30, -18, '#4a3a2a', 6) + rect(-14, 54, 14, 10, '#4a3a2a', 3) + rect(6, 54, 14, 10, '#4a3a2a', 3)
    return g(b, x, y, s)
def dolphin(x, y, s=1, rot=0):
    b = path('M-110,10 Q-60,-55 40,-35 Q90,-30 130,-45 L135,-30 Q100,-10 90,5 Q40,30 -40,35 Q-90,40 -110,10Z', '#7a9bb5') + poly([(-20, -38), (-5, -72), (20, -40)], '#6a8ba5') + poly([(-110, 10), (-148, -18), (-132, 10), (-148, 38)], '#6a8ba5') + dot(100, -22, 4) + el(20, 20, 70, 12, '#d6e3ec', -4)
    return g(b, x, y, s, rot)
def plant_flower(x, y, h=80, col=PINK, s=1): return g(thin(0, 0, 0, -h, '#3f8f3a', 6) + ''.join(el(0, -h - 14, 9, 15, col, 72 * k) for k in range(5)) + circ(0, -h, 9, YEL), x, y, s)
def hexes(x0, y0, cols, rows, r=34, f='#f6d98a'):
    b = ''
    for rr in range(rows):
        for c in range(cols):
            cx, cy = x0 + c * r * 1.75 + (r * .875 if rr % 2 else 0), y0 + rr * r * 1.5
            b += f'<polygon points="{" ".join(f"{cx + r * math.cos(math.radians(60 * k + 30)):.0f},{cy + r * math.sin(math.radians(60 * k + 30)):.0f}" for k in range(6))}" fill="{f}" stroke="{INK}" stroke-width="3"/>'
    return b
def card(x, y, w, h, body='', f='#fffdf5'): return rect(x, y, w, h, f, 10) + body
def balance(x, y, left, right):
    """level balance: post, beam, two hanging pans; left and right are labels sitting on the pans"""
    b = thin(x, y, x, y + 330, INK, 8) + rect(x - 70, y + 322, 140, 18, '#7f858f', 6) + thin(x - 200, y, x + 200, y, INK, 10) + circ(x, y, 12, '#7f858f')
    for sx in (-200, 200): b += thin(x + sx, y, x + sx - 70, y + 150, INK, 3) + thin(x + sx, y, x + sx + 70, y + 150, INK, 3) + el(x + sx, y + 150, 85, 16, STEEL)
    return b + left + right
def dotsrow(x0, y0, xs, col=INK, r=12): return ''.join(circ(x0 + dx, y0, r, col) for dx in xs)
CM = 'sci.animal-behaviour.animal-communication.L5'
put(CM, 'summary', rect(-10, 500, 820, 110, '#c9a06a', 0) + thin(-10, 440, 820, 440, '#7a5a3a', 14) + bird(400, 430, 1.25, '#6b6b72', '#f4efe4', 1, ORG, True, '#1f2440', '#6b6b72')
    + rect(70, 60, 270, 150, '#fff', 14) + circ(130, 140, 32, WHITE) + circ(205, 140, 32, WHITE) + dot(138, 140, 12) + dot(213, 140, 12) + wl(sine(250, 140, 70, 24, 34), BLUE, 6)
    + T(400, 150, '+', 't') + rect(460, 60, 270, 150, '#fff', 14) + aa(480, 180, 570, 130, ORG, 8) + wl(sine(600, 140, 110, 24, 34), ORG, 6) + aa(400, 235, 400, 330, INK, 5))
put(CM, 'term.0', title('A myna calls from the wall') + rect(30, 390, 740, 40, '#b8a58a', 4) + rect(30, 430, 740, 170, '#a99274', 0) + bird(160, 330, 1, '#5b3c2a', '#5b3c2a', 1, YEL, True, None) + sound(262, 306, 3, BLUE) + bird(500, 330, 1, '#5b3c2a', '#5b3c2a', -1, YEL) + bird(680, 330, .85, '#5b3c2a', '#5b3c2a', -1, YEL))
put(CM, 'term.1', title('A myna on a wire') + thin(20, 360, 780, 300, '#3a3f55', 6) + bird(400, 290, 1.2, '#5b3c2a', '#5b3c2a', 1, YEL, True) + sound(520, 262, 3, BLUE, -10, 40, 26))
put(CM, 'term.2', rect(-10, 500, 820, 110, '#9ccc6a', 0) + rect(500, 200, 60, 320, '#7a5a3a', 6) + circ(530, 170, 110, '#4f9a3e') + circ(440, 230, 70, '#4f9a3e') + circ(620, 230, 70, '#4f9a3e') + flybird(200, 420, .9) + flybird(300, 340, .9) + flybird(390, 260, .9) + title('Three mynas fly up into a tree'))
put(CM, 'term.5', rect(-10, 500, 820, 110, '#d9b97a', 0) + path('M280,500 Q400,420 520,500Z', '#b88a52') + meerkat(400, 380, 1.5) + sound(470, 290, 3, BLUE, -20, 40, 26) + meerkat(160, 440, .9) + meerkat(660, 440, .9) + title('A meerkat guard calls'))
def mrun(x, y, s=1, flip=1): return f'<g transform="translate({x} {y}) scale({flip * s} {s})">' + path('M-50,0 Q-85,-8 -100,12', 'none', 6) + el(0, 0, 50, 22, '#c9a06a') + el(52, -8, 18, 14, '#d9b98a') + el(66, -4, 12, 7, '#d9b98a') + dot(60, -14, 3) + poly([(44, -22), (48, -34), (54, -22)], '#4a3a2a') + rect(-30, 14, 10, 16, '#4a3a2a', 3) + rect(28, 14, 10, 16, '#4a3a2a', 3) + '</g>'
put(CM, 'term.9', rect(-10, 480, 820, 130, '#d9b97a', 0) + path('M540,490 Q660,330 780,490Z', '#b88a52') + path('M620,490 Q660,400 700,490Z', '#2a2f45') + mrun(100, 470, 1) + mrun(250, 460, 1) + mrun(400, 470, 1) + aa(150, 540, 420, 540, ORG, 8) + title('The group runs to the burrow'))
def blocks(x, y, items, w=70): return ''.join(rect(x + w * k, y, w, 70, c, 6) + T(x + w * k + w / 2, y + 46, l, 't') for k, (l, c) in enumerate(items))
put(CM, 'term.11', title('Two calls join into one') + blocks(60, 150, (('A', BLUE), ('B', GREEN), ('C', YEL))) + blocks(400, 150, (('D', RED),)) + aa(400, 270, 400, 340, INK, 6) + blocks(240, 380, (('A', BLUE), ('B', GREEN), ('C', YEL), ('D', RED))) + T(400, 540, 'ABC + D = ABCD', 't'))
put(CM, 'term.12', title('Same words, new order') + ''.join(card(110 + 200 * k, 130, 170, 130, T(195 + 200 * k, 215, w, 't')) for k, w in enumerate(('look', 'at', 'me'))) + ''.join(card(110 + 200 * k, 340, 170, 130, T(195 + 200 * k, 425, w, 't')) for k, w in enumerate(('me', 'at', 'look'))) + aa(400, 275, 400, 330, INK, 6))
put(CM, 'term.14', rect(0, 0, 800, 600, '#8fcbe6', 0) + rect(0, 520, 800, 80, '#e8d9a0', 0) + dolphin(220, 330, 1.1, -8) + '<g transform="translate(570 250) scale(-1 1)">' + dolphin(0, 0, 1.0, 6) + '</g>' + wl(sine(340, 300, 210, 18, 50), '#fff', 7) + title('Two dolphins whistle'))
put(CM, 'term.15', rect(-10, 480, 820, 130, '#9ccc6a', 0) + rect(160, 380, 16, 120, '#7f858f', 4) + path('M110,300 Q168,420 226,300Z', '#dfe3ea') + thin(168, 360, 230, 250, INK, 5) + circ(230, 248, 8, RED) + ''.join(plant_flower(430 + 70 * k, 500 - 8 * (k % 2), 70 + 14 * (k % 3), c) for k, c in enumerate((PINK, YEL, '#f28c28', PURPLE, PINK))) + T(168, 560, 'radar dish', 's') + T(560, 560, 'flowers', 's') + title('A small radar and a flower field'))
put(CM, 'term.16', rect(60, 80, 680, 460, '#f6e3b0', 10) + hexes(110, 130, 7, 6, 38) + path('M270,470 L350,330 L330,300 L410,160', 'none', 8, '#e8593b', 'stroke-dasharray="1 0"') + g(bee(0, 0, 1.6), 350, 330, 1, -60) + bee(240, 480, 1.1) + bee(300, 520, 1.1) + T(400, 46, 'waggle run on the comb', 't') + aa(300, 495, 270, 475, INK, 3))
put(CM, 'term.19', title('A rhythm of dots') + dotsrow(130, 300, (0, 50, 100, 230, 280, 440, 500), INK, 14) + thin(100, 360, 640, 360, '#6a6a72', 3) + T(400, 420, 'uneven gaps', 't'))
put(CM, 'term.20', title('Same rhythm, one stretched') + dotsrow(100, 200, (0, 32, 64, 150, 182, 270, 302), BLUE, 11) + dotsrow(100, 400, (0, 48, 96, 225, 273, 405, 453), BLUE, 11) + T(400, 280, 'same pattern', 's') + T(400, 480, 'wider: slower', 's'))
def whale(x, y, s=1): return g(path('M-120,0 Q-110,-50 -40,-52 L100,-60 Q150,-62 150,-10 Q150,40 90,44 L-40,40 Q-110,40 -120,0Z', '#6a7b8c') + poly([(-120, 0), (-170, -30), (-160, 5), (-170, 38)], '#5a6b7c') + dot(110, -22, 5) + thin(80, 10, 145, 18, INK, 3), x, y, s)
put(CM, 'term.21', rect(0, 0, 800, 600, '#8fcbe6', 0) + rect(0, 0, 800, 160, '#cfeaf7', 0) + wl(sine(0, 160, 800, 8, 60), '#fff', 6) + whale(160, 300, .8) + whale(400, 340, .8) + whale(640, 300, .8) + title('Sperm whales travel together'))
def tile(x, y, ch, f=YEL): return rect(x, y, 90, 90, f, 10) + T(x + 45, y + 62, ch, 't').replace('class="t"', 'class="t" style="font-size:52px"')
put(CM, 'term.24', title('Same letters, new words') + ''.join(tile(120 + 110 * k, 140, c) for k, c in enumerate('TEA')) + aa(300, 250, 300, 330, INK, 6) + ''.join(tile(120 + 110 * k, 360, c, GREEN) for k, c in enumerate('EAT')) + T(600, 190, 'TEA', 't') + T(600, 410, 'EAT', 't') + ''.join(tile(500, 520, '', '#fff')[:0] for _ in range(0)))
put(CM, 'term.26', title('A box inside a box inside a box') + rect(100, 90, 600, 440, '#bfe3f5', 14) + rect(190, 170, 420, 290, '#f6d98a', 12) + rect(290, 240, 220, 150, '#e8593b', 10))
put(CM, 'expl.6', rect(-10, 500, 820, 110, '#c9a06a', 0) + thin(60, 440, 740, 440, '#7a5a3a', 14) + bird(220, 390, 1.1, '#8a8a92', '#f4efe4', 1, '#3a3f55', False, '#1f2440') + bird(590, 390, 1.1, '#8a7a6a', '#efe4d0', -1, '#3a3f55', False, '#6b5a4a')
    + wl(sine(120, 200, 120, 26, 40), BLUE, 6) + wl(sine(560, 200, 120, 26, 24), ORG, 6) + T(400, 210, '+', 't') + rect(270, 100, 260, 60, '#fff', 10, 'opacity="0"') + T(180, 290, 'Japanese tit', 's') + T(620, 290, 'willow tit', 's') + title('Two kinds of tit, two calls'))
put(CM, 'expl.10', rect(30, 90, 350, 440, '#f6e3b0', 10) + hexes(60, 140, 4, 5, 36) + dashed([(200, 540), (200, 100)], INK, 4) + path('M200,430 L310,240', 'none', 8, '#e8593b') + g(bee(0, 0, 1.4), 200, 430, 1, 120)
    + thin(430, 90, 430, 540, INK, 2) + sun(520, 140, 30) + rect(500, 440, 40, 40, '#c2584a', 4) + circ(520, 440, 0, '#fff') + path('M520,440 L520,210', 'none', 4, INK, 'stroke-dasharray="8 7"') + path('M520,440 L630,250', 'none', 6, '#e8593b') + plant_flower(640, 300, 40, PINK) + plant_flower(690, 310, 40, YEL) + T(560, 500, 'hive', 's') + T(680, 380, 'flowers', 's') + T(580, 150, 'Sun', 's', 'start') + T(205, 80, '', 's') + T(400, 40, 'Same angle on the comb and in the field', 't'))

put(CM, 'story.3', rect(-10, 440, 820, 170, '#c98a5a', 0) + path('M290,470 Q400,300 510,470Z', '#a9794a') + path('M330,470 Q400,380 470,470Z', '#7a5230') + rect(380, 440, 70, 36, '#2a2f45', 6, 'opacity="0"') + rect(340, 470, 60, 28, '#2a2f45', 4) + rect(350, 474, 40, 14, '#bfe3f5', 2) + ''.join(bird(x, y, .7, '#8a6a50', '#e8d9c0', f) for x, y, f in ((120, 400, 1), (230, 480, 1), (620, 400, -1), (700, 490, -1))) + title('A phone hidden under half a coconut shell') + T(400, 560, 'four babblers peer at the shell', 's'))
def dotcard(x, y, xs, lab):
    return card(x, y, 150, 150, ''.join(circ(x + 12 + dx, y + 70, 8, INK) for dx in xs)) + T(x + 75, y + 190, lab, 't')
put(CM, 'setup.e2.0', title('Four pattern cards') + ''.join(dotcard(40 + 190 * k, 180, xs, l) for k, (xs, l) in enumerate((((0, 46, 92, 112, 132), '1+1+3'), ((0, 20, 66, 86, 106), '2+3'), ((0, 30, 60, 90, 120), '5 even'), ((0, 20, 40, 86, 132), '3+1+1')))))

# ---------- animal learning ----------
LE = 'sci.animal-behaviour.animal-learning.L5'
put(LE, 'term.2', rect(-10, 470, 820, 140, '#7a5a3a', 0) + el(360, 400, 190, 52, '#3a3f55') + el(360, 392, 170, 40, '#6a6f7e') + rect(520, 386, 220, 24, '#3a3f55', 8) + ''.join(circ(290 + 38 * k, 388 + 6 * (k % 2), 8, '#2a2a2a') for k in range(4)) + ''.join(thin(300 + 60 * k, 360, 292 + 60 * k, 300 - 20 * (k % 2), '#c9a06a', 3) for k in range(3)) + sound(360, 260, 3, ORG, -90, 40, 26, 50) + T(400, 530, 'oil and mustard seeds sizzle', 's') + title('A sizzling pan'))
def neuron(x, y, dots=False):
    b = ''.join(thin(x - 40, y - 6 + 22 * k, x - 100, y - 40 + 40 * k, '#8a4fb3', 6) + thin(x - 100, y - 40 + 40 * k, x - 130, y - 50 + 44 * k, '#8a4fb3', 4) for k in range(3))
    b += thin(x + 40, y, x + 400, y, '#8a4fb3', 8) + circ(x, y, 46, '#c9a0e0') + circ(x, y, 18, '#8a4fb3')
    b += ''.join(thin(x + 400, y, x + 440, y - 40 + 40 * k, '#8a4fb3', 5) + circ(x + 442, y - 40 + 40 * k, 11, '#c9a0e0') for k in range(3))
    return b + (''.join(circ(x + 490 + 22 * (k % 2), y - 50 + 24 * k, 5, ORG) for k in range(5)) if dots else '')
put(LE, 'term.14', title('A nerve cell passes a message on') + sc(neuron(0, 0, True), 150, 300, .95) + T(600, 400, 'tiny dots leave the tip', 's'))
put(LE, 'term.15', title('A nerve cell: branches and a long tail') + sc(neuron(0, 0), 150, 300, .95) + T(90, 400, 'branches', 's') + T(400, 270, 'long tail', 's') + T(590, 400, 'tail tips', 's'))
def medal(x, y, s=1): return g(poly([(-40, -150), (-10, -150), (20, -30), (-20, -30)], RED) + poly([(40, -150), (10, -150), (-20, -30), (20, -30)], BLUE) + circ(0, 20, 70, '#f6c744') + circ(0, 20, 52, '#ffd84a') + path('M0,-18 L12,12 L44,14 L20,36 L28,66 L0,48 L-28,66 L-20,36 L-44,14 L-12,12Z', '#f2a516'), x, y, s)
put(LE, 'term.26', title('A gold medal') + medal(400, 340, 1.5))
put(LE, 'term.29', title('A message pops up, now and then') + rect(290, 90, 220, 430, '#2a2f45', 36) + rect(308, 140, 184, 330, '#bfe3f5', 8) + path('M340,230 Q340,200 370,200 L440,200 Q470,200 470,230 L470,280 Q470,310 440,310 L390,310 L360,336 L362,310 Q340,306 340,280Z', WHITE) + ''.join(dot(370 + 30 * k, 255, 7) for k in range(3)) + circ(480, 150, 14, RED))
put(LE, 'term.4', title('A pigeon pecks a disc, grain falls') + rect(-10, 500, 820, 110, '#c9a06a', 0) + bird(330, 410, 1.2, '#8f93a0', '#b8bcc8', 1, '#d8a0a0', False, None, '#8f93a0') + rect(488, 300, 12, 200, '#7f858f', 4) + circ(494, 300, 44, '#e8593b') + circ(494, 300, 14, '#fff') + rect(420, 470, 160, 20, '#9aa0ab', 4) + ''.join(dot(470 + 18 * k, 440 + 18 * (k % 2), 5, '#e8c86a') for k in range(5)))
# ---------- animal societies ----------
SO = 'sci.animal-behaviour.animal-societies.L5'
put(SO, 'term.4', rect(-10, 480, 820, 130, '#9ccc6a', 0) + '<ellipse cx="400" cy="500" rx="360" ry="70" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="10 9"/>' + rect(340, 330, 60, 160, '#a9794a', 6) + bird(370, 270, 1, '#1f2440', '#fffdf5', 1, '#3a3f55', True, None, '#1f2440') + sound(472, 250, 3, BLUE, -10, 36, 24) + ''.join(plant_flower(110 + 90 * k, 540, 50, c) for k, c in enumerate((PINK, YEL))) + ''.join(plant_flower(560 + 90 * k, 540, 50, c) for k, c in enumerate((ORG, PINK))) + title('A magpie robin sings, a garden is guarded'))
put(SO, 'term.7', title('Two cards: fight or bluff') + card(80, 120, 280, 340, bird(220, 290, 1.1, '#5b3c2a', '#a9794a', 1, '#3a3f55', False, None, '#5b3c2a') + T(220, 440, 'FIGHT', 't')) + card(440, 120, 280, 340, bird(580, 290, 1.1, '#f4efe4', '#ffffff', -1, '#f2a516', False, None, '#f4efe4') + T(580, 440, 'BLUFF', 't')) + T(220, 160, 'hawk', 's') + T(580, 160, 'dove', 's'))
def token(x, y, ch, f): return rect(x, y, 70, 70, f, 8) + T(x + 35, y + 50, ch, 't')
put(SO, 'term.8', title('Two tokens and a score table') + token(100, 150, 'H', '#f4a6a6') + token(220, 150, 'D', '#a6c9f4') + ''.join(rect(430 + 100 * c, 130 + 70 * r, 100, 70, '#fff', 0) for r in range(3) for c in range(3)) + ''.join(T(480 + 100 * c, 175 + 70 * 0, l, 't') for c, l in ((1, 'H'), (2, 'D'))) + T(480, 245, 'H', 't') + T(480, 315, 'D', 't') + T(400, 460, 'points for each pair', 's'))
put(SO, 'term.9', title('A bag of ten tokens') + path('M270,200 Q250,330 270,500 L530,500 Q550,330 530,200 Q500,170 400,180 Q300,170 270,200Z', '#c9a06a') + rect(330, 160, 140, 30, '#a9794a', 8) + ''.join(token(120 + 56 * k, 100, 'H', '#f4a6a6') for k in range(0)) + ''.join(rect(140 + 70 * (k % 4), 300 + 80 * (k // 4), 60, 60, '#f4a6a6' if k < 4 else '#a6c9f4', 6) + T(170 + 70 * (k % 4), 342 + 80 * (k // 4), 'H' if k < 4 else 'D', 't') for k in range(0)) + ''.join(rect(310 + 45 * (k % 4), 280 + 55 * (k // 4), 40, 46, '#f4a6a6' if k < 4 else '#a6c9f4', 5) + T(330 + 45 * (k % 4), 314 + 55 * (k // 4), 'H' if k < 4 else 'D', 's') for k in range(10)) + T(400, 560, '4 of H, 6 of D', 't'))
_sp = [(400 + (105 - t * 1.05) * math.cos(t * .5), 310 + (105 - t * 1.05) * math.sin(t * .5)) for t in range(60)]
put(SO, 'term.10', title('A ribbon of beads inside a cell') + circ(400, 310, 220, '#fbe3c8') + circ(400, 310, 125, '#e3c7e8') + wl(_sp, INK, 3) + ''.join(circ(x, y, 8, ('#e8593b', '#4aa3df', '#f6c744', '#7ab648')[k % 4]) for k, (x, y) in enumerate(_sp)))
put(SO, 'term.12', title('Cost against gain') + balance(400, 150, rect(140, 255, 120, 50, '#fff', 8) + T(200, 290, 'cost', 't'), rect(520, 255, 160, 50, '#fff', 8) + T(600, 288, 'part of gain', 's')))
put(SO, 'setup.e2.0', title('Ten tokens: H or D') + ''.join(token(100 + 120 * (k % 5), 160 + 140 * (k // 5), 'H' if k in (0, 2, 5, 8) else 'D', '#f4a6a6' if k in (0, 2, 5, 8) else '#a6c9f4') for k in range(10)) + T(400, 480, 'H = hawk, always fights', 's') + T(400, 520, 'D = dove, bluffs', 's'))
put(SO, 'setup.e2.1', title('Draw two tokens, use the rule card') + token(100, 140, 'H', '#f4a6a6') + token(220, 140, 'D', '#a6c9f4') + card(380, 110, 340, 330, T(550, 170, 'rule card', 't') + T(550, 250, 'H and H', 's') + T(550, 320, 'H and D', 's') + T(550, 390, 'D and D', 's')) + T(180, 300, 'two tokens drawn', 's'))

# ---------- born knowing and foraging: shared pieces ----------
def dna(x0, y, L=560, amp=50, wlen=140, hi=None):
    b = ''
    if hi: b += rect(x0 + hi[0], y - amp - 14, hi[1] - hi[0], 2 * amp + 28, '#ffe68a', 8, 'opacity=".8"')
    for k in range(0, L, 14):
        a = amp * math.sin(2 * math.pi * k / wlen)
        b += thin(x0 + k, y - a, x0 + k, y + a, '#e8593b' if hi and hi[0] <= k <= hi[1] else '#8f8f98', 4)
    return b + wl(sine(x0, y, L, amp, wlen), BLUE, 7) + wl(sine(x0, y, L, amp, wlen, math.pi), GREEN, 7)
def coil(cx, cy, r0=105, r1=30, n=140, turns=5, hi=None):
    pts = [(cx + (r0 - (r0 - r1) * t / n) * math.cos(turns * 2 * math.pi * t / n), cy + (r0 - (r0 - r1) * t / n) * math.sin(turns * 2 * math.pi * t / n)) for t in range(n + 1)]
    b = wl(pts, '#6a4fb3', 6)
    return b + (wl(pts[hi[0]:hi[1]], RED, 10) if hi else '')
def cell_big(cx, cy, r=170): return circ(cx, cy, r, '#fbe3c8') + circ(cx, cy, r * .62, '#e3c7e8')
def stars_bg(n=40, seed=3):
    r = random.Random(seed)
    return ''.join(f'<circle cx="{r.random() * 800:.0f}" cy="{r.random() * 300:.0f}" r="{1.5 + r.random() * 2:.1f}" fill="#fff6e0"/>' for _ in range(n))
NIGHT = '#1f2440'
def night(): return rect(0, 0, 800, 600, NIGHT, 0)
def white_title(s): return T(400, 52, s, 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"')
def white_label(x, y, s): return T(x, y, s, 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
def turtle(x, y, s=1, rot=0, col='#5b8a4a'):
    b = ''.join(el(dx, dy, 34, 10, col, a) for dx, dy, a in ((-38, -44, -40), (38, -44, 40), (-34, 40, 40), (34, 40, -40))) + el(0, 0, 44, 56, col) + el(0, 0, 32, 42, '#7aa85a') + circ(0, -68, 16, col) + dot(-6, -72, 3) + dot(6, -72, 3)
    return g(b, x, y, s, rot)
def sandbeach(y=330): return rect(0, y, 800, 600 - y, '#e0c58a', 0) + path(f'M0,{y} Q200,{y - 30} 400,{y} T800,{y} L800,0 L0,0Z', '#2a5f8f')
def grub(x, y, s=1, col='#e8d59a'): return g(''.join(circ(-50 + 26 * k, 0 - (4 if k % 2 else 0), 18 - k * .8, col) for k in range(5)) + circ(-72, 0, 16, '#c28a4a') + dot(-78, -4, 3), x, y, s)
def leaf_big(x, y, rx=220, ry=90, rot=0): return leaf(x, y, rx, ry, rot, '#5fae4a')
def wasp(x, y, s=1, hover=False):
    wing = ''.join(el(-10 + 14 * k, -24, 36, 12, '#dfeaf5', -25 + 50 * k) for k in range(2))
    return g(wing + el(-34, 0, 34, 20, YEL) + ''.join(thin(-48 + 14 * k, -14, -48 + 14 * k, 14, INK, 6) for k in range(3)) + (el(16, 0, 14, 12, YEL) if hover else el(14, 0, 8, 6, INK) + el(36, 0, 18, 15, '#3a3f55')) + circ(60 if not hover else 38, 0, 15, INK if not hover else '#6a4a2a') + (thin(70, -10, 100, -36, INK, 3) + thin(70, 0, 104, -14, INK, 3) if not hover else thin(48, -12, 62, -26, INK, 3)), x, y, s)
def butterfly(x, y, s=1, f='#f28c28', spot=INK): return g(''.join(path('M0,0 Q%d,-90 %d,-20 Q%d,10 0,0Z' % (60 * sg, 90 * sg, 40 * sg), f) + path('M0,0 Q%d,70 %d,50 Q%d,-4 0,0Z' % (50 * sg, 20 * sg, 30 * sg), f) + dot(46 * sg, -40, 8, spot) for sg in (-1, 1)) + el(0, 0, 6, 34, INK), x, y, s)
def firefly(x, y, s=1, glow=True): return g((circ(8, 14, 44, '#fff27a') if glow else '') + el(0, 0, 30, 14, '#3a3f55') + el(18, 0, 10, 12, '#6a6f7e') + el(-20, 0, 14, 10, '#fff27a') + el(-4, -12, 24, 8, '#dfeaf5', -25), x, y, s)
def oat(x, y, r=0): return el(x, y, 30, 18, '#e8d7a8', r)
BK = 'sci.animal-behaviour.born-knowing.L5'
def shutter(up):
    return rect(120, 80, 560, 300, '#d8c3a0', 6) + rect(150, 110 + up, 500, 250 - up, '#9aa0ab', 4) + ''.join(thin(150, 130 + up + 24 * k, 650, 130 + up + 24 * k, '#7f858f', 3) for k in range((250 - up) // 24)) + rect(120, 380, 560, 30, '#a9794a', 0)
def crows(n=5, y=372): return ''.join(bird(160 + 120 * k, y - 28, .55, '#1f2440', '#2a2f45', 1, '#3a3f55', False, None, '#1f2440') for k in range(n))
put(BK, 'term.4', rect(-10, 410, 820, 200, '#b8a58a', 0) + shutter(140) + crows() + T(400, 520, 'crows wait below the shutter', 's') + title('A half-raised shutter'))
put(BK, 'story.3', rect(-10, 410, 820, 200, '#b8a58a', 0) + shutter(40) + crows(6) + aa(700, 250, 700, 130, ORG, 8) + T(400, 520, 'the shutter goes up, crows wait on the wall', 's') + title('The canteen opens'))
put(BK, 'term.6', title('A thread coiled inside a cell') + cell_big(400, 330, 200) + coil(400, 330, 110, 30))
put(BK, 'term.7', title('One stretch of the thread') + cell_big(400, 330, 200) + coil(400, 330, 110, 30, hi=(60, 84)) + T(640, 200, 'one stretch', 's') + aa(620, 215, 540, 290, INK, 4))
put(BK, 'term.8', title('A strand of DNA, one stretch shaded') + dna(120, 310, 560, 70, 160, (200, 320)) + T(400, 460, 'one stretch is a gene', 's'))
put(BK, 'term.15', rect(-10, 500, 820, 110, '#9ccc6a', 0) + plant_flower(560, 520, 180, PURPLE, 1.5) + plant_flower(680, 520, 120, YEL, 1.5) + bee(260, 260, 2.2) + aa(330, 290, 470, 300, ORG, 6) + title('A bee flies to violet and yellow flowers'))
put(BK, 'term.17', title('Life on Earth, a long timeline') + rect(60, 280, 680, 40, '#fff', 8) + rect(190, 280, 120, 40, '#ffe68a', 6) + ''.join(thin(60 + 85 * k, 330, 60 + 85 * k, 350, INK, 4) for k in range(9)) + T(60, 400, 'long ago', 's', 'start') + T(740, 400, 'now', 's', 'end') + T(250, 250, 'one stretch', 's') + aa(250, 255, 250, 272, INK, 3))
put(BK, 'term.22', sandbeach(300) + rect(0, 0, 800, 300, '#2a5f8f', 0) + wl(sine(0, 270, 800, 10, 80), '#fff', 7) + turtle(400, 450, 1.3, 0) + white_title('A tiny turtle crawls to the waves'))
def flower_cup(x, y): return thin(x, y, x, y + 140, '#3f8f3a', 8) + path(f'M{x - 80},{y - 60} Q{x - 40},{y + 30} {x},{y + 30} Q{x + 40},{y + 30} {x + 80},{y - 60} Q{x + 40},{y - 20} {x},{y - 70} Q{x - 40},{y - 20} {x - 80},{y - 60}Z', '#f28c28')
put(BK, 'term.23', rect(-10, 500, 820, 110, '#9ccc6a', 0) + flower_cup(400, 330) + drop(400, 330, 1.1, '#f6c744') + g(bee(0, 0, 2.1), 520, 250, 1, 0) + T(400, 560, 'a drop of nectar', 's') + title('A bee at a flower'))
# ---------- foraging ----------
FO = 'sci.animal-behaviour.foraging-and-survival.L5'
put(FO, 'term.3', rect(-10, 500, 820, 110, '#9ccc6a', 0) + plant_flower(220, 520, 220, PINK, 1.6) + clock(560, 250, 90, 3, 0) + path('M520,420 L555,455 L630,370', 'none', 14, '#3f8f3a') + title('Time at a flower'))
put(FO, 'term.5', rect(-10, 520, 820, 90, '#9ccc6a', 0) + thin(560, 330, 560, 520, '#3f8f3a', 10) + path('M470,250 Q500,330 560,330 Q620,330 650,250 Q600,280 560,210 Q520,280 470,250Z', RED) + g(poly([(-50, 4), (-100, -10), (-96, 16)], '#3f6f5a') + el(0, 0, 50, 30, '#3f6f5a') + el(6, 10, 34, 18, '#e8c34a') + circ(46, -22, 20, '#6a3f9a') + dot(52, -26, 4) + path('M62,-22 Q110,-14 140,30', 'none', 5, INK), 330, 230) + title('A sunbird drinks nectar'))
put(FO, 'term.6', rect(-10, 420, 820, 190, '#5fae4a', 0) + leaf_big(400, 380, 330, 100, 0) + grub(220, 320, 1.6) + grub(560, 340, .7, '#e8d59a') + clock(220, 200, 46, 4, 0) + clock(560, 230, 36, 1, 30) + T(220, 450, 'big: long time', 's') + T(560, 440, 'small: short time', 's') + title('Two grubs eating'))
put(FO, 'term.7', rect(-10, 520, 820, 90, '#c9a06a', 0) + thin(400, 90, 400, 140, '#7f858f', 12) + rect(340, 70, 130, 30, '#7f858f', 8) + drop(400, 200, 1) + drop(400, 270, .9) + path('M300,520 L320,330 L500,330 L520,520Z', '#eaf0f5') + path('M308,450 L312,420 L508,420 L512,450 L516,520 L304,520Z', '#7cc4ec', extra='style="stroke:none"') + path('M300,520 L320,330 L500,330 L520,520Z', 'none') + clock(650, 250, 70, 3, 0) + title('A bucket fills, a timer runs'))
put(FO, 'term.8', rect(-10, 480, 820, 130, '#9ccc6a', 0) + rect(60, 430, 260, 30, '#c9a06a', 6) + ''.join(dot(90 + 30 * k, 424, 6, '#8a5a2a') for k in range(8)) + ''.join(circ(560 + 60 * math.cos(a), 330 + 30 * math.sin(a), 36, '#3f8f3a') for a in range(0, 6)) + circ(580, 340, 100, '#3f8f3a') + rect(470, 430, 220, 30, '#c9a06a', 6) + ''.join(dot(520 + 40 * k, 424, 6, '#8a5a2a') for k in range(3)) + T(190, 520, 'tray in the open', 's') + T(580, 520, 'tray under a bush', 's') + title('Seeds left in two trays'))
put(FO, 'term.12', title('Two insects with the same stripes') + wasp(260, 300, 1.6) + wasp(560, 300, 1.6, True) + T(260, 420, 'wasp', 't') + T(560, 420, 'hoverfly', 't'))
put(FO, 'term.33', title('A hoverfly beside a wasp') + wasp(250, 300, 1.7, True) + wasp(560, 300, 1.7) + T(250, 420, 'hoverfly', 't') + T(560, 420, 'wasp', 't'))
put(FO, 'term.14', title('Two kinds of butterfly, matching wings') + butterfly(240, 320, 1.7, '#f28c28') + butterfly(560, 320, 1.7, '#f28c28') + T(240, 470, 'one family', 's') + T(560, 470, 'another family', 's'))
put(FO, 'term.15', night() + rect(0, 480, 800, 120, '#2a5f3a', 0) + ''.join(thin(60 + 120 * k, 480, 60 + 120 * k + 12 * (k % 2), 400 - 30 * (k % 3), '#3f8f3a', 8) for k in range(7)) + firefly(250, 250, 1.4) + sound(250, 250, 0) + firefly(560, 400, 1.2, False) + white_label(560, 460, 'waits') + white_label(250, 190, 'flashes') + white_title('A firefly flashes, another waits'))
put(FO, 'term.20', title('A strand of DNA, one stretch shaded') + dna(120, 310, 560, 70, 160, (240, 360)))
put(FO, 'term.23', rect(-10, 500, 820, 110, '#9ccc6a', 0) + flower_cup(400, 300) + drop(400, 300, 1.2, '#f6c744') + T(400, 570, 'nectar', 's') + title('A drop of nectar'))
put(FO, 'term.25', title('A gold medal') + medal(400, 340, 1.5))
def slime(pts, w=14): return wl(pts, '#e8c82a', w)
put(FO, 'term.24', title('A yellow network on oat flakes') + rect(70, 90, 660, 440, '#f4efe4', 14) + ''.join(oat(150 + 150 * c, 190 + 200 * r, 20 * (c + r)) for r in range(2) for c in range(4) if (r, c) != (1, 1)) + slime([(150, 190), (300, 250), (450, 190), (600, 190)]) + slime([(300, 250), (300, 390), (450, 390)], 9) + slime([(450, 190), (450, 390), (600, 390)], 12) + slime([(150, 190), (150, 390)], 6) + ''.join(circ(x, y, 24, '#e8c82a') for x, y in ((300, 250), (450, 190))))
put(FO, 'term.31', rect(-10, 450, 820, 160, '#9ccc6a', 0) + ''.join(path(f'M{150 + 80 * k},560 Q{150 + 80 * k + 30},300 {180 + 80 * k + 90},{180 + 20 * k}', 'none', 12, '#5fae4a') for k in range(6)) + path('M300,500 Q420,350 560,180', 'none', 46, '#6fbf4a') + g(hopper('buds', '#6fbf4a'), 420, 330, .9) + title('A grasshopper hidden on a grass blade') + T(400, 570, 'green on green', 's'))
def cater(x, y, s=1): return g(''.join(circ(-80 + 32 * k, 0, 22, (YEL, INK, '#fff')[k % 3]) for k in range(6)) + circ(-100, 0, 20, INK) + dot(-108, -6, 3, WHITE) + thin(-100, -18, -120, -40, INK, 3), x, y, s)
put(FO, 'term.32', rect(-10, 520, 820, 90, '#9ccc6a', 0) + leaf_big(400, 360, 330, 120, -8) + cater(400, 340, 1.7) + title('A striped caterpillar on a milkweed leaf'))
put(FO, 'term.22', rect(-10, 450, 820, 160, '#c9d98a', 0) + ''.join(g(thin(0, 0, 0, -60, '#7a5a3a', 12) + circ(0, -90, 44, '#3f8f3a') + circ(-30, -66, 30, '#3f8f3a') + circ(30, -66, 30, '#4f9a3e'), x, 470, s) for x, s in ((90, 1.4), (200, 1.7), (310, 1.5), (420, 1.8), (70, 1)))
    + rect(540, 400, 130, 90, '#d8c3a0', 6) + poly([(530, 400), (605, 330), (680, 400)], '#c2584a') + rect(585, 440, 40, 50, '#7a5230', 4) + circ(605, 380, 9, YEL) + T(605, 540, 'small shrine', 's') + T(240, 540, 'forest', 's') + title('A small forest with a shrine'))

# ---------- migration ----------
MG = 'sci.animal-behaviour.migration.L5'
def bar_magnet(x, y, w=300, h=80): return rect(x - w / 2, y - h / 2, w / 2, h, '#e8593b', 6) + rect(x, y - h / 2, w / 2, h, BLUE, 6) + T(x - w / 4, y + 14, 'N', 't') + T(x + w / 4, y + 14, 'S', 't')
def field_lines(x, y, w=300, h=80):
    return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2 + 40 * k}" ry="{h / 2 + 55 * k}" fill="none" stroke="#6a4fb3" stroke-width="4" stroke-dasharray="3 0" opacity=".85"/>' for k in (1, 2, 3))
def sea_stars(): return night() + stars_bg(50) + rect(0, 400, 800, 200, '#2a5f8f', 0)
def boat(x, y, s=1): return g(path('M-100,0 L100,0 L70,40 L-70,40Z', '#a9794a') + thin(0, 0, 0, -150, INK, 6) + poly([(8, -140), (8, -10), (80, -10)], WHITE) + poly([(-8, -120), (-8, -10), (-60, -10)], '#f6d98a'), x, y, s)
put(MG, 'term.1', sea_stars() + boat(400, 420, 1.3) + wl(sine(0, 470, 800, 8, 70), '#8fcbe6', 5) + white_title('A boat on the sea under the stars'))
put(MG, 'term.2', title('A needle floats on foam') + el(400, 330, 280, 160, STEEL) + el(400, 322, 250, 135, '#7cc4ec') + circ(400, 322, 55, WHITE) + g(thin(-70, 0, 70, 0, INK, 6) + poly([(0, -8), (70, 0), (0, 8)], RED), 400, 322, 1, -25) + T(400, 540, 'a needle on a bit of foam in water', 's'))
def horseshoe(x, y, s=1): return g(path('M-70,60 L-70,-20 A70,70 0 0 1 70,-20 L70,60', 'none', 34, '#7f858f') + path('M-70,60 L-70,-20 A70,70 0 0 1 70,-20 L70,60', 'none', 30, '#e8593b') + rect(-88, 30, 36, 40, '#dfe3ea', 2) + rect(52, 30, 36, 40, '#dfe3ea', 2), x, y, s)
def clip(x, y, rot=0): return g(f'<path d="M-30,18 L-30,-20 Q-30,-34 -16,-34 Q-2,-34 -2,-20 L-2,24 Q-2,38 12,38 Q26,38 26,24 L26,-14" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M-30,18 L-30,-20 Q-30,-34 -16,-34 Q-2,-34 -2,-20 L-2,24 Q-2,38 12,38 Q26,38 26,24 L26,-14" fill="none" stroke="#c9ced8" stroke-width="4" stroke-linecap="round"/>', x, y, 1.3, rot)
put(MG, 'term.4', table(480) + title('A magnet pulls a paper clip') + horseshoe(300, 380, 1.3) + clip(560, 440, 20) + aa(500, 420, 400, 400, ORG, 8) + T(400, 540, 'magnet and paper clip', 's'))
put(MG, 'term.5', title('A fridge magnet on a steel door') + rect(200, 90, 400, 460, STEEL, 12) + rect(540, 250, 24, 150, '#7f858f', 8) + rect(300, 220, 130, 130, '#f6c744', 10) + circ(365, 285, 30, RED) + T(365, 297, 'M', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"'))
put(MG, 'term.6', title('A bar magnet and its field lines') + field_lines(400, 320) + bar_magnet(400, 320))
put(MG, 'term.8', title('Two ends, two poles') + bar_magnet(400, 300, 440, 120) + T(220, 440, 'north pole', 't') + T(580, 440, 'south pole', 't') + aa(220, 400, 220, 365, INK, 4) + aa(580, 400, 580, 365, INK, 4))
put(MG, 'term.11', title('A full turn: four quarters of 90 degrees') + circ(400, 320, 200, '#fff') + thin(200, 320, 600, 320, INK, 5) + thin(400, 120, 400, 520, INK, 5) + path('M400,320 L400,230 A90,90 0 0 1 490,320Z', '#ffe68a') + T(470, 280, '90', 't'))
def sky_pattern():
    b = ''
    for r in (110, 190, 270, 350):
        for k in range(0, 360, 30 if r < 300 else 24):
            a = math.radians(k); px, py = 400 + r * math.cos(a), 300 + r * math.sin(a)
            if 20 < px < 780 and 40 < py < 580:
                dx, dy = -math.sin(a) * 30, math.cos(a) * 30
                hx, hy = math.cos(a) * 9, math.sin(a) * 9
                b += thin(px - dx, py - dy, px + dx, py + dy, WHITE, 5)
                for sg in (-1, 1): b += f'<polygon points="{px + sg * dx:.0f},{px * 0 + py + sg * dy:.0f} {px + sg * dx * .7 + hx:.0f},{py + sg * dy * .7 + hy:.0f} {px + sg * dx * .7 - hx:.0f},{py + sg * dy * .7 - hy:.0f}" fill="#fff"/>'
    return b
put(MG, 'term.12', rect(0, 0, 800, 600, '#6fb5e8', 0) + sky_pattern() + sun(400, 300, 40) + title('Patterns of light in the blue sky'))
put(MG, 'term.14', night() + path('M80,520 A320,320 0 0 1 720,520Z', '#2a3f6a') + ''.join(circ(150 + 62 * k, 330 - 60 * math.sin(k / 9 * math.pi) - (k % 3) * 20, 4, '#fff6e0') for k in range(10)) + ''.join(circ(250 + 70 * k, 220 + 20 * (k % 2), 3, '#fff6e0') for k in range(6)) + path('M320,520 L355,400 L445,400 L480,520Z', '#dfe3ea') + el(400, 400, 45, 10, '#c9ced8') + rect(60, 520, 680, 30, '#3a3f55', 0) + white_title('A dome of stars, a funnel cage in the middle'))
put(MG, 'term.15', night() + stars_bg(30) + ''.join(f'<path d="M{400 - r * math.cos(.5):.0f},{250 + r * math.sin(.5):.0f} A{r},{r} 0 1 1 {400 + r * math.cos(.5):.0f},{250 + r * math.sin(.5):.0f}" fill="none" stroke="#bfe3f5" stroke-width="4" opacity=".8"/>' for r in (50, 100, 150, 200, 250)) + circ(400, 250, 9, '#fff6e0') + path('M0,520 L800,520 L800,600 L0,600Z', '#2a3f2a') + white_label(400, 560, 'north horizon') + white_label(520, 240, 'the star that hardly moves') + white_title('Star trails around one star'))
put(MG, 'term.16', night() + stars_bg(80, 5) + path('M-20,400 Q200,80 420,230 Q640,380 840,130 L840,230 Q640,500 420,340 Q200,200 -20,500Z', '#c9d4ef', extra='opacity=".45" style="stroke:none"') + path('M0,540 L800,540 L800,600 L0,600Z', '#2a3f2a') + white_title('The Milky Way arches across the sky'))
put(MG, 'term.17', rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 420, 800, 180, '#9ccc6a', 0) + path('M-20,600 L330,420 L400,420 L260,600Z', '#8f8f98') + flybird(300, 250, 1.6, '#8f93a0') + rect(570, 220, 120, 200, '#d8a066', 4) + poly([(580, 220), (630, 150), (680, 220)], '#c2584a') + poly([(590, 150), (630, 100), (670, 150)], '#c2584a') + circ(630, 85, 9, YEL) + ''.join(rect(600 + 30 * k, 300, 20, 40, '#7a5230', 3) for k in range(2)) + title('A pigeon flies over the road'))
put(MG, 'term.18', sandbeach(300) + rect(0, 0, 800, 300, '#2a5f8f', 0) + wl(sine(0, 285, 800, 10, 80), '#fff', 7) + turtle(400, 450, 1.0, 0) + aa(400, 360, 400, 320, INK, 5) + white_title('A tiny turtle heads for the waves'))
def beach_night(): return night() + stars_bg(30) + circ(660, 100, 40, '#fff6e0') + rect(0, 150, 800, 160, '#2a5f8f', 0) + wl(sine(0, 310, 800, 10, 80), '#8fcbe6', 6) + rect(0, 310, 800, 290, '#8a7a5a', 0)
put(MG, 'term.19', beach_night() + turtle(400, 450, 1.9, 0, '#7a8a5a') + white_title('An olive ridley turtle on a night beach'))
put(MG, 'term.20', title('A strong magnet and the Earth') + thin(140, 500, 680, 500, INK, 5) + rect(220, 490, 90, 10, GREEN, 2) + rect(470, 160, 90, 340, RED, 4) + T(265, 540, 'Earth', 't') + T(515, 540, 'bar magnet', 't') + T(400, 100, 'strength of the field', 's'))
_tg = [(400 + 90 * math.sin(3 * t) + 50 * math.cos(7 * t + 1) + 30 * math.sin(11 * t), 330 + 90 * math.cos(2 * t) + 50 * math.sin(5 * t) + 25 * math.cos(13 * t)) for t in [k * .05 for k in range(130)]]
put(MG, 'term.22', title('A tangled thread inside a cell') + cell_big(400, 330, 220) + wl(_tg, '#6a4fb3', 5))
put(MG, 'term.23', title('A tiny crystal and arrows') + poly([(400, 140), (540, 220), (540, 380), (400, 460), (260, 380), (260, 220)], '#3a3f55') + aa(300, 400, 500, 200, ORG, 10) + T(400, 540, 'a dark crystal with a direction', 's'))
put(MG, 'term.24', rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 400, 800, 200, '#4aa3df', 0) + wl(sine(0, 400, 800, 8, 70), '#fff', 6) + boat(480, 410, 1.4) + ''.join(aa(40, 160 + 70 * k, 240, 160 + 70 * k, '#fff', 9) for k in range(3)) + T(140, 130, 'wind', 't') + title('A sailing boat in the wind'))
put(MG, 'term.25', rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 460, 800, 140, '#8a8a92', 0) + ''.join(rect(40 + 90 * k, 460 - h, 70, h, c, 4) + ''.join(rect(52 + 90 * k + 28 * j, 460 - h + 20 + 40 * m, 14, 20, '#ffe68a', 2) for j in range(2) for m in range(int(h / 50))) for k, (h, c) in enumerate(((200, '#c9a06a'), (280, '#b88a6a'), (160, '#d9a066'), (320, '#c98a6a'), (220, '#e0b080'), (260, '#c9a06a'), (180, '#b8845a'), (300, '#d9a066')))) + ''.join(wl([(75 + 90 * k + 10 * math.sin(t / 22 + k), 200 - t) for t in range(0, 150, 6)], '#6a4fb3', 4) for k in (1, 3, 5, 7)) + title('A city with faint waves rising'))
put(MG, 'term.26', title('A salt crystal is a tiny cube') + poly([(400, 150), (590, 240), (400, 330), (210, 240)], '#f4f9ff') + poly([(210, 240), (400, 330), (400, 540), (210, 450)], '#d6e6f4') + poly([(400, 330), (590, 240), (590, 450), (400, 540)], '#e8f1fa') + T(400, 580, 'salt', 't'))
put(MG, 'term.27', rect(0, 0, 800, 400, '#8fcbe6', 0) + rect(0, 400, 800, 200, '#9ccc6a', 0) + thin(0, 400, 800, 400, INK, 6) + T(400, 470, 'horizon', 't') + T(400, 200, 'sky', 't') + title('A flat horizon'))
def cage_bars(x, y, w, h): return rect(x, y, w, h, '#fff', 12, 'fill-opacity=".1"') + ''.join(thin(x + w * k / 8, y, x + w * k / 8, y + h, INK, 4) for k in range(1, 8))
put(MG, 'term.28', rect(0, 0, 800, 600, '#d8c3a0', 0) + rect(60, 90, 420, 420, '#fbe9c8', 10) + rect(160, 150, 220, 160, '#bfe3f5', 6) + cage_bars(190, 330, 160, 150) + bird(270, 420, .45, '#5b4a6a', '#8f7aa0', 1, YEL) + rect(540, 150, 150, 220, '#dfeaf5', 6) + path('M545,155 L600,155 L545,260Z', '#fff', extra='opacity=".6"') + thin(540, 370, 690, 370, '#7f858f', 8) + T(400, 560, 'a starling in a cage, a mirror outside the window', 's') + aa(390, 230, 535, 230, ORG, 7))
put(MG, 'term.30', title('A cage inside two big loops of wire') + ''.join(f'<ellipse cx="{x}" cy="320" rx="70" ry="210" fill="none" stroke="{INK}" stroke-width="16"/><ellipse cx="{x}" cy="320" rx="70" ry="210" fill="none" stroke="#c2784a" stroke-width="9"/>' for x in (230, 570)) + cage_bars(320, 250, 160, 140) + bird(400, 350, .4, '#5b4a6a', '#8f7aa0', 1, YEL) + T(400, 560, 'two loops of wire, a cage between them', 's'))
put(MG, 'summary', sea_stars() + path('M0,520 Q160,470 300,520 L300,600 L0,600Z', '#8a7a5a') + ''.join(f'<path d="M{300 + 40 * k},540 C{300 + 40 * k},300 {640 + 40 * k},300 {640 + 40 * k},540" fill="none" stroke="#bfe3f5" stroke-width="4" stroke-dasharray="6 8" opacity=".8"/>' for k in range(3)) + turtle(520, 470, 1.0, 40, '#7aa85a') + white_label(180, 570, 'beach') + white_label(540, 560, 'the Earth is a giant magnet') + white_title('A hatchling swims away from the beach'))
def sign(x, y, w=240, h=120): return circ(x + w / 2, y + h / 2, w * .8, '#fff27a').replace('class="o"', 'opacity=".25"') + rect(x, y, w, h, '#fff6e0', 10) + T(x + w / 2, y + h / 2 + 12, 'SHOP', 't')
put(MG, 'story.2', beach_night() + rect(0, 450, 800, 150, '#6a5a3a', 0) + sign(280, 470) + ''.join(turtle(220 + 170 * k, 360 + 10 * (k % 2), .8, 180 - 20 * (k - 1), '#7aa85a') for k in range(3)) + white_title('Hatchlings turn to the shop sign'))
put(MG, 'expl.19', beach_night() + wl([(0, 175), (800, 175)], '#8fcbe6', 3) + white_label(130, 130, 'dark sea, faint horizon') + rect(0, 470, 800, 130, '#6a5a3a', 0) + sign(290, 500, 220, 90) + ''.join(turtle(150 + 125 * k, 380 + 14 * (k % 2), .5, 180, '#7aa85a') + aa(150 + 125 * k, 420, 150 + 125 * k, 465, ORG, 5) for k in range(5)) + white_title('Hatchlings crawl towards the bright sign'))
put(MG, 'expl.2', rect(0, 0, 800, 600, '#bfe3f5', 0) + sun(700, 110, 40) + circ(400, 360, 190, '#fbe9c8') + ''.join(g(rect(-14, -200, 28, 26, '#bfe3f5', 3) + g(rect(-24, -250, 48, 10, '#dfe3ea', 3), 0, 0, 1, 0), 400, 360, 1, 45 * k) for k in range(8)) + bird(330, 380, .5, '#5b4a6a', '#8f7aa0', 1, YEL) + T(400, 580, 'a round cage with windows, mirrors outside', 's') + title('A starling in a round cage'))
def ant(x, y, s=1): return g(''.join(thin(-8 + 16 * k, 4, -26 + 24 * k, 30, INK, 4) for k in range(3)) + el(-34, 0, 22, 14, '#5b3c2a') + el(0, 0, 14, 10, '#5b3c2a') + circ(26, -4, 14, '#5b3c2a') + thin(34, -14, 52, -38, INK, 3) + thin(28, -16, 36, -44, INK, 3), x, y, s)
put(MG, 'expl.5', rect(0, 0, 800, 460, '#6fb5e8', 0) + rect(0, 460, 800, 140, '#c9a06a', 0) + sun(150, 340, 38) + ''.join(g(thin(-22, 0, 22, 0, WHITE, 5), 150 + r * math.cos(math.radians(a)), 340 + r * math.sin(math.radians(a)), 1, a + 90) for r in (110, 180, 260) for a in range(-170, 10, 22)) + ant(560, 470, 2.2) + title('The ant looks up at the sky pattern'))
def beetle(x, y, s=1, cap=False): return g(''.join(thin(-12 + 12 * k, 10, -26 + 26 * k, 34, INK, 4) for k in range(3)) + el(0, 0, 32, 22, '#3a3f55') + circ(34, 0, 12, '#3a3f55') + dot(40, -4, 3, WHITE) + (poly([(26, -10), (34, -30), (44, -10)], RED) if cap else ''), x, y, s)
put(MG, 'expl.8', night() + stars_bg(40, 9) + path('M-20,200 Q200,60 420,150 Q640,240 840,70 L840,150 Q640,330 420,240 Q200,150 -20,280Z', '#c9d4ef', extra='opacity=".4" style="stroke:none"') + rect(0, 440, 800, 160, '#8a7a5a', 0) + circ(150, 490, 30, '#6b4a30') + beetle(100, 500, 1.2) + aa(180, 560, 340, 560, ORG, 6) + circ(560, 500, 28, '#6b4a30') + beetle(515, 500, 1.2, True) + path('M560,570 Q620,560 660,520 Q690,490 700,470', 'none', 6, ORG) + white_label(240, 590, 'straight line') + white_label(620, 590, 'wearing a cap: curves') + white_title('Dung beetles roll their balls'))
put(MG, 'expl.15', rect(0, 0, 800, 300, '#bfe3f5', 0) + rect(0, 300, 800, 300, '#4aa3df', 0) + wl(sine(0, 300, 800, 8, 70), '#fff', 6) + flybird(520, 215, 1.2, '#3a3f55') + ''.join(wl(sine(100 + 40 * k, 60 + 30 * k, 360, 10, 60, k), '#9fd3ef', 5) for k in range(3)) + ''.join(wl(sine(30, 440 + 30 * k, 360, 8, 70, k), '#c9d98a', 5) for k in range(2)) + g(el(0, 0, 60, 24, '#c9a8b0') + poly([(-55, 0), (-90, -22), (-90, 22)], '#c9a8b0') + dot(40, -6, 4) + el(0, 8, 46, 8, '#f4d9d9'), 620, 480) + T(200, 580, 'scent in the water', 's') + T(520, 275, 'trails of smell on the wind', 's') + title('Salmon and shearwater follow smell'))
put(MG, 'expl.20', night() + stars_bg(30, 11) + thin(60, 440, 760, 440, '#6a4a30', 16) + bird(300, 390, 1.5, '#8a5a3a', '#e8a060', 1, '#3a3f55') + circ(560, 150, 100, '#2a3f6a') + path('M470,170 L650,120 L650,170 L470,220Z', '#5a6f9a', extra='opacity=".7"') + circ(560, 430, 70, '#2a3f6a') + aa(515, 455, 605, 405, ORG, 6) + white_label(560, 275, 'a faint band in its view') + white_label(560, 530, 'a tug at the beak') + white_title('A robin at night, two pictures'))
put(MG, 'setup.e2.2', table(560) + title('Fill the table') + rect(80, 110, 640, 360, '#fffdf5', 6) + ''.join(thin(80 + 640 * k / 6, 110, 80 + 640 * k / 6, 470, INK, 3) for k in range(1, 6)) + ''.join(thin(80, 110 + 90 * k, 720, 110 + 90 * k, INK, 3) for k in range(1, 4)) + ''.join(T(80 + 640 * (k + .5) / 6 + 0, 168, str(k), 't') for k in range(1, 6)) + T(133, 160, 'distance', 's') + T(133, 250, 'plastic', 's') + T(133, 275, 'spoon', 's') + T(133, 340, 'other', 's') + T(133, 430, 'other', 's') + T(400, 520, 'the plastic spoon is the control', 's'))
put(CM, 'expl.11', rect(40, 90, 720, 460, '#9ccc6a', 10) + rect(110, 420, 70, 60, '#d8a066', 6) + T(145, 510, 'hive', 's') + path('M300,490 L320,470 L340,490Z', '#dfe3ea') + thin(320, 470, 320, 440, INK, 4) + circ(320, 436, 7, RED) + T(320, 525, 'radar', 's') + circ(600, 190, 18, YEL) + T(600, 160, 'feeder', 's')
    + dashed([(180, 440), (585, 200)], INK, 5) + circ(260, 540, 12, ORG) + T(150, 160, 'bee leaves from', 's', 'start') + T(150, 190, 'a shifted spot', 's', 'start') + dashed([(260, 510), (570, 225)], ORG, 5) + title('Radar follows a bee, with and without a shift'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

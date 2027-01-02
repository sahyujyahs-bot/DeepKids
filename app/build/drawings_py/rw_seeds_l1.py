"""Pictures for sci.seeds-and-life-cycles.seeds-and-germination.L1 (rewrite, January 2027).
python3 app/build/drawings_py/rw_seeds_l1.py <out dir>   writes <slot key>.svg; render with render_svg.js, then add with add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, el, g, poly, INK
from l45_h4 import BLUE, RED, dashed, drop, path, rect, sun, thin, tube
from l5_two_strands import big

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
CREAM, WOOD, SOIL, DRY, LEAF, LIME, STEEL, SKIN, SLEEVE = '#fff6e0', '#d9c9a3', '#8a5a3c', '#e0b878', '#5fae4a', '#9bd36b', '#c9ced8', '#b9774e', '#f28c28'
PUMP, PALE, ROOT = '#f28c28', '#f7ecc8', '#fffdf5'


def save(key, body, bg=CREAM):
    with open(f'{OUT}/{key}.svg', 'w') as f:
        f.write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))


def arr(x1, y1, x2, y2, col=RED, w=6):
    a = math.atan2(y2 - y1, x2 - x1)
    h = 20
    p = [(x2, y2)] + [(x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)) for d in (.45, -.45)]
    e = (x2 - 14 * math.cos(a), y2 - 14 * math.sin(a))
    return thin(x1, y1, *e, col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'


def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3)
def table(y=430, f=WOOD): return rect(-10, y, 820, 640, f, 0)
def ask(x, y, s=60): return big(x, y, '?', s, RED)


# seeds: each about 60 wide at s=1, standing at (x, y)
def chana(x, y, s=1, rot=0, f=DRY, wrinkle=True):
    b = path('M-26,-8 C-30,-30 -6,-34 2,-24 C10,-36 32,-22 28,2 C26,26 4,32 -8,28 C-24,26 -28,10 -26,-8Z', f) + path('M2,-24 L-4,-38 L10,-27', f)
    return g(b + (thin(-12, -6, -6, 12, '#a9794a', 3) + thin(8, -8, 12, 10, '#a9794a', 3) if wrinkle else ''), x, y, s, rot)
def rajma(x, y, s=1, rot=0): return g(path('M-38,-6 C-38,-30 -6,-26 6,-20 C22,-28 42,-16 38,8 C34,28 10,20 0,14 C-14,26 -38,18 -38,-6Z', '#9b2335') + thin(-22, -12, -8, -14, '#e59aa5', 4), x, y, s, rot)
def moong(x, y, s=1, rot=0): return g(el(0, 0, 18, 13, '#6fae3c') + thin(-5, -5, 6, -5, '#fff', 3), x, y, s, rot)
def rai(x, y, s=1): return g(circ(0, 0, 6, '#5a3520'), x, y, s)
def nut(x, y, s=1, rot=0): return g(el(0, 0, 32, 20, '#c8785a') + thin(-18, -4, 14, -6, '#8f4a33', 2.5) + thin(-14, 6, 18, 5, '#8f4a33', 2.5), x, y, s, rot)
def tamarind(x, y, s=1, rot=0): return g(rect(-28, -22, 56, 44, '#5a2e1c', 14) + thin(-12, -10, 6, -11, '#b98a72', 4), x, y, s, rot)
def mango(x, y, s=1, rot=0): return g(el(0, 0, 80, 42, '#e6cf94') + ''.join(thin(-56 + 22 * k, -18, -50 + 22 * k, 20, '#b89a58', 3) for k in range(6)), x, y, s, rot)
def pseed(x, y, s=1, rot=0): return g(path('M0,-34 C16,-16 22,4 18,20 C12,34 -12,34 -18,20 C-22,4 -16,-16 0,-34Z', PALE) + path('M0,-20 C9,-8 12,6 10,16 C6,24 -6,24 -10,16 C-12,6 -9,-8 0,-20Z', 'none', 2, '#c9b17a'), x, y, s, rot)
def pebble(x, y, s=1): return g(path('M-32,8 C-34,-16 -8,-28 12,-22 C34,-16 38,8 24,18 C4,26 -26,24 -32,8Z', '#9aa0ab') + thin(-14, -10, 4, -13, '#d5d9e0', 4), x, y, s)


def root(x, y, L, side=0, s=1):
    """A root growing down from (x, y), L long, with side roots."""
    b = ''.join(tube(f'M{x},{y + L * (.35 + .17 * k)} q{d * 22},{14} {d * 38},{34}', 4, ROOT) for k in range(side) for d in ((-1, 1)[k % 2],))
    return b + tube(f'M{x},{y} C{x + 8},{y + L * .35} {x - 8},{y + L * .7} {x + 3},{y + L}', 9 * s, ROOT)
def hook(x, y, h, s=1, f=LIME):
    """A bent shoot, its foot at (x, y), h high."""
    return tube(f'M{x},{y} C{x - 2},{y - h * .6} {x + 2},{y - h} {x + 22 * s},{y - h} C{x + 42 * s},{y - h} {x + 42 * s},{y - h * .82} {x + 38 * s},{y - h * .66}', 10 * s, f) + el(x + 37 * s, y - h * .62, 8 * s, 13 * s, LEAF, 10)
def leafy(x, y, rx, ry, rot, f=LEAF): return g(path(f'M0,0 C{rx * .3},{-ry} {rx * .9},{-ry} {rx},0 C{rx * .9},{ry} {rx * .3},{ry} 0,0Z', f) + thin(4, 0, rx * .8, 0, '#3b7a2c', 2.5), x, y, 1, rot)
def chplant(x, y, h, s=1):
    """A young chana plant: many small leaves along the stem."""
    b = tube(f'M{x},{y} L{x},{y - h}', 7 * s, LIME)
    n = max(2, int(h / (62 * s)))
    for k in range(n):
        yy = y - h * (.35 + .6 * k / max(1, n - 1))
        b += ''.join(leafy(x, yy, 46 * s, 9 * s, r) for r in (-25, -155)) + ''.join(el(x + d * q * s, yy - q * .47 * s + e, 8 * s, 5 * s, LEAF) for d in (-1, 1) for q in (16, 28, 40) for e in (-9 * s, 9 * s))
    return b + el(x, y - h - 8 * s, 8 * s, 13 * s, LEAF)
def seedling(x, y, h, s=1, new=True):
    """A young pumpkin plant: two smooth seed leaves."""
    b = tube(f'M{x},{y} L{x},{y - h}', 9 * s, LIME) + leafy(x, y - h, 92 * s, 34 * s, -14) + leafy(x, y - h, 92 * s, 34 * s, 194)
    return b + (path(f'M{x},{y - h} l{-20 * s},{-26 * s} l{4 * s},{-18 * s} l{12 * s},{2 * s} l{6 * s},{-16 * s} l{10 * s},{14 * s} l{12 * s},0 l{2 * s},{18 * s}Z', '#3f8f3a') if new else '')


def soil(x, y, w, h, n=None, r=0, f=SOIL):
    rnd = random.Random(int(x + y + w))
    return rect(x, y, w, h, f, r) + ''.join(dot(x + 10 + rnd.random() * (w - 20), y + 14 + rnd.random() * (h - 24), 3.5, '#6b4226') for _ in range(n or int(w * h / 2200)))
def cup(x, y, w, h, cut=False, fill=.14):
    """A paper cup with soil, its rim at y. cut: seen from the side, open."""
    k = w * .12
    b = path(f'M{x},{y} L{x + w},{y} L{x + w - k},{y + h} L{x + k},{y + h}Z', '#ffffff')
    if cut:
        t = h * fill
        kk = k * fill
        b += path(f'M{x + kk + 7},{y + t} L{x + w - kk - 7},{y + t} L{x + w - k - 6},{y + h - 7} L{x + k + 6},{y + h - 7}Z', SOIL)
        rnd = random.Random(int(w + h))
        b += ''.join(dot(x + k + 14 + rnd.random() * (w - 2 * k - 28), y + t + 14 + rnd.random() * (h - t - 30), 3.5, '#6b4226') for _ in range(int(w * h / 2400)))
    else:
        b += el(x + w / 2, y, w / 2, w * .1, SOIL)
    return b
def saucer(cx, y, w): return el(cx, y, w, w * .17, STEEL) + el(cx, y - 4, w * .72, w * .1, '#e6e9ef')
def plate(cx, cy, rx, ry): return el(cx, cy, rx, ry, STEEL) + el(cx, cy, rx * .84, ry * .84, '#e6e9ef')
def stick(x, y, n, h=130): return rect(x - 15, y - h, 30, h, '#e9bf73', 12) + big(x, y - h + 36, n, 26)
def finger(x, y, s=1, rot=0):
    """A hand with one finger out; the fingertip is at (x, y), pointing down."""
    b = rect(-44, -270, 88, 90, SLEEVE, 10) + rect(-38, -190, 76, 90, SKIN, 26) + rect(-34, -118, 22, 30, SKIN, 10) + rect(12, -118, 24, 30, SKIN, 10) + rect(-12, -130, 25, 130, SKIN, 12) + thin(-4, -12, 5, -12, '#f0d0b8', 4)
    return g(b, x, y, s, rot)
def spoon(x, y, s=1, rot=0): return g(rect(-7, -200, 14, 170, STEEL, 7) + el(0, 0, 32, 44, STEEL) + el(0, 2, 22, 32, '#e6e9ef'), x, y, s, rot)
def eye(x, y, s=1): return g(path('M-50,0 Q0,-44 50,0 Q0,44 -50,0Z', '#fff') + circ(0, 0, 20, '#6b4226') + dot(0, 0, 9) + dot(6, -7, 5, '#fff'), x, y, s)
def lens(x, y, r, body): return circ(x, y, r, '#ffffff') + body + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="12"/>' + thin(x + r * .76, y + r * .76, x + r * 1.5, y + r * 1.5, INK, 22)
def window(x, y, w, h, night=False):
    return rect(x, y, w, h, '#3a4a7a' if night else '#bfe3f5', 6) + (path(f'M{x + w * .68},{y + 24} a30,30 0 1 0 24,44 a24,24 0 0 1 -24,-44Z', '#f6e7a0') if night else '') + thin(x + w / 2, y, x + w / 2, y + h, '#d99a3a', 12) + thin(x, y + h / 2, x + w, y + h / 2, '#d99a3a', 12) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="#d99a3a" stroke-width="16"/>'
def bowl(cx, y, r, inside, f=STEEL): return path(f'M{cx - r},{y} Q{cx - r * .8},{y + r * .9} {cx},{y + r * .9} Q{cx + r * .8},{y + r * .9} {cx + r},{y}Z', f) + el(cx, y, r, r * .28, '#a9dbf2') + inside
def paper(x, y, w, h, n='', body=''): return rect(x, y, w, h, '#fffef9', 6) + (big(x + 24, y + 36, n, 28) if n else '') + body
def tissue(x, y, w, h): return rect(x, y, w, h, '#d8eefa', 10) + dashed([(x + 12, y + h - 12), (x + w - 12, y + h - 12)], '#8fc3e0', 3)
def card(x, y, w, h, col, body=''): return rect(x, y, w, h, '#fffef9', 10) + f'<rect x="{x + 10}" y="{y + 10}" width="{w - 20}" height="{h - 20}" rx="6" fill="none" stroke="{col}" stroke-width="9"/>' + body
def kid(x, y, arms, s=1, eyes=True, top=SLEEVE):
    """A child standing at (x, y = soles). arms: two lists of points from the shoulder."""
    b = tube('M-20,-110 L-22,-8', 26, '#6a5aa0') + tube('M20,-110 L22,-8', 26, '#6a5aa0') + el(-28, -4, 24, 10, SKIN) + el(28, -4, 24, 10, SKIN)
    b += ''.join(tube('M' + ' L'.join(f'{a},{c}' for a, c in p), 20, top) + circ(*p[-1], 14, SKIN) for p in arms)
    b += rect(-44, -240, 88, 140, top, 22) + rect(-12, -262, 24, 28, SKIN, 6) + circ(0, -300, 48, SKIN) + path('M-48,-304 C-50,-362 50,-362 48,-304 C30,-326 -20,-330 -48,-304Z', '#2b2440')
    b += (dot(-16, -296, 5) + dot(16, -296, 5) if eyes else thin(-24, -296, -10, -294) + thin(10, -294, 24, -296)) + path('M-14,-278 Q0,-266 14,-278', 'none', 3)
    return g(b, x, y, s)
def tree(x, y, s=1, f='#3f8f3a'):
    return g(path('M-22,0 L-14,-120 L14,-120 L22,0Z', '#7a5236') + ''.join(circ(a, b, r, f) for a, b, r in ((-60, -140, 52), (60, -140, 52), (0, -130, 50), (-34, -196, 54), (36, -196, 54))) + ''.join(el(a, b, 46, 36, f).replace('class="o"', '') for a, b in ((0, -150), (-30, -165), (32, -165))), x, y, s)
def heart(x, y, s=1, rot=0): return g(path('M0,0 C-40,-14 -46,-52 -22,-58 C-8,-60 0,-50 0,-44 C0,-50 8,-60 22,-58 C46,-52 40,-14 0,0 L0,24Z', LEAF) + thin(0, -44, 0, 18, '#3b7a2c', 2.5), x, y, s, rot)
def halfpumpkin(cx, cy, s=1, n=18):
    rnd = random.Random(3)
    b = el(0, 0, 170, 120, PUMP) + el(0, 0, 146, 98, '#f9b94a') + el(0, 4, 92, 54, '#e88a1f')
    for k in range(n):
        a = k * 2.4
        r = 12 + 62 * math.sqrt(k / n)
        b += pseed(r * math.cos(a), 4 + r * .55 * math.sin(a), .42, rnd.random() * 360)
    return g(b, cx, cy, s)
def pumpkin(cx, cy, s=1): return g(el(0, 0, 130, 96, PUMP) + el(0, 0, 76, 96, '#f6a043') + el(0, 0, 28, 96, '#f9b35e') + rect(-10, -124, 20, 34, '#4f7f35', 5), cx, cy, s)


# ---------- opening
save('hook', big(200, 60, 'Day 1', 34) + big(600, 60, 'Day 3', 34) + table(470) + cup(90, 270, 220, 250, fill=.1) + finger(200, 268, .72) + chana(204, 262, .5) + cup(490, 270, 220, 250) + ask(600, 220, 110) + dashed([(400, 90), (400, 440)], INK, 3))
save('intro', table(520) + big(200, 56, 'tulsi', 32) + big(580, 56, 'neem', 32)
     + cup(130, 360, 140, 120).replace('#ffffff', '#c8643c') + tube('M200,360 L200,190', 8, LIME) + ''.join(leafy(200, yy, 62, 20, r) for yy in (320, 270, 220) for r in (-25, -155)) + ''.join(el(200 + d, 168 - e, 9, 12, '#8a5aa8') for d, e in ((0, 24), (-8, 8), (8, 8), (0, -6)))
     + tree(580, 520, 1.75) + dot(60, 500, 4, '#5a3520') + el(440, 500, 11, 6, '#e6cf94') + big(74, 566, 'tulsi seed', 24) + big(440, 566, 'neem seed', 24) + arr(76, 484, 120, 420) + arr(446, 484, 500, 420))
save('summary', table(450) + window(120, 50, 420, 340) + saucer(330, 505, 170) + cup(230, 290, 200, 215) + kid(650, 590, [[(-40, -220), (-100, -170), (-70, -120)], [(40, -220), (70, -160), (40, -110)]], 1.15) + ask(330, 250, 80))
save('term.1', table(470) + saucer(400, 530, 220) + ''.join(hook(x, 300, 60, 1) for x in (330,)) + seedling(430, 300, 90, .62, False) + seedling(510, 302, 60, .45, False) + cup(270, 300, 260, 230).replace(f'fill="{SOIL}"/>', f'fill="{SOIL}"/>', 1) + hook(330, 306, 60) + tube('M430,306 L430,290', 6, LIME) + tube('M510,304 L510,290', 5, LIME))

# ---------- card 1: what is inside
def half(x, y, s=1, baby=False, flip=1):
    b = path('M-92,-20 C-96,-100 -20,-124 10,-90 C60,-120 104,-60 92,10 C84,84 20,110 -26,96 C-80,84 -92,30 -92,-20Z', '#f2dc92') + path('M-58,-10 C-58,-62 -10,-78 10,-54 C40,-74 66,-34 58,10 C50,54 12,66 -16,60 C-48,50 -58,20 -58,-10Z', '#e8cb74')
    if baby: b += tube('M6,-84 C26,-112 52,-104 58,-84', 12, ROOT) + el(8, -72, 9, 15, LIME, 20) + el(0, -66, 7, 12, LIME, -30)
    return g(b, x, y, s)
save('expl.0', half(250, 330, 1.5, True) + half(560, 340, 1.5) + big(130, 90, 'baby plant', 32) + lead(190, 104, 300, 196) + big(400, 560, 'food, in both halves', 32) + lead(330, 524, 262, 380) + lead(470, 524, 540, 390)
     + path('M640,90 C690,60 740,90 730,140 C700,120 670,130 650,160 C630,140 626,110 640,90Z', '#b07b45') + big(680, 50, 'seed coat', 32) + lead(690, 62, 690, 84))
save('expl.0.0', ''.join(big(x, 90, n, 44, RED) for x, n in ((140, '1'), (400, '2'), (660, '3'))) + chana(140, 300, 2.9, f='#cf9f62') + chana(400, 300, 2.8, f='#f2dc92', wrinkle=False) + path('M330,390 C300,330 300,250 350,220 C340,280 345,330 380,386Z', '#b07b45')
     + half(600, 300, .75, True) + half(725, 320, .75) + big(140, 470, 'soaked', 30) + big(400, 470, 'coat slips off', 30) + big(660, 470, 'two halves', 30) + arr(235, 300, 285, 300) + arr(492, 300, 520, 300))
# ---------- card 2: alive, and waiting
def plot(x, y, w, h, body): return rect(x, y, w, h, '#dff0f8', 8) + soil(x, y + h * .42, w, h * .58) + body
save('expl.1', big(290, 50, 'Day 1', 32) + big(600, 50, 'Day 10', 32) + big(74, 190, 'stone', 30) + big(74, 450, 'chana', 30)
     + plot(160, 76, 260, 230, pebble(290, 230, 1.1)) + plot(470, 76, 260, 230, pebble(600, 230, 1.1)) + plot(160, 336, 260, 230, chana(290, 490, .9)) + plot(470, 336, 260, 230, root(600, 496, 64, 3) + chplant(600, 480, 104, .9) + chana(600, 486, .9)))
save('expl.1.0', plate(400, 260, 380, 190) + tissue(110, 160, 580, 200) + root(204, 276, 62) + chana(200, 260, 1.3) + g(path('M-50,20 C-50,-40 40,-46 50,14 C20,34 -20,34 -50,20Z', '#f0c95a') + thin(-30, 8, 30, 6, '#c99a2e', 3), 400, 260, .9) + g(el(0, 0, 32, 20, '#8a4a2e') + el(0, 0, 32, 20, '#8a4a2e'), 600, 260, 1.3)
     + ''.join(big(x, 500, t, 30) + big(x, 540, w, 28, c) for x, t, w, c in ((160, 'whole chana', 'grows', '#3b7a2c'), (400, 'split dal', 'does not grow', RED), (646, 'roasted groundnut', 'does not grow', RED))))
# ---------- card 3: water
save('expl.2', table(440) + chana(180, 390, 1.5) + chana(620, 350, 2.5, f='#cf9f62', wrinkle=False) + bowl(400, 320, 80, chana(376, 318, .5) + chana(420, 322, .5)) + arr(250, 380, 305, 365) + arr(495, 365, 545, 360) + big(180, 510, 'dry and hard', 32) + big(400, 250, 'a night in water', 30) + big(630, 510, 'fat and soft', 32))
def gaps(x, col):
    rnd = random.Random(8)
    return ''.join(el(x + dx, dy, 13 + rnd.random() * 9, 9 + rnd.random() * 6, col, rnd.random() * 90) for dx in (30, 80, 130, 180, 226) for dy in (286, 336, 386, 436) if not (dx == 130 and dy in (336, 386)))
save('expl.2.0', big(200, 60, 'damp soil', 34) + big(600, 60, 'too much water', 34)
     + rect(70, 110, 260, 380, '#fff', 10) + soil(76, 250, 248, 234) + gaps(70, '#ffffff') + chana(200, 360, 1.1) + rect(470, 110, 260, 380, '#fff', 10) + rect(476, 200, 248, 60, '#7cc4ee', 0) + soil(476, 250, 248, 234, f='#6f4a34') + gaps(470, '#4aa3df') + chana(600, 360, 1.1, f='#7d5f3c')
     + el(60, 542, 18, 11, '#ffffff') + big(90, 551, 'gap with air', 28, a='start') + el(440, 542, 18, 11, '#4aa3df') + big(470, 551, 'gap full of water', 28, a='start'))
# ---------- card 4: root first
save('expl.3', soil(-10, 110, 820, 400) + ''.join(big(x, 66, f'Day {n}', 32) for n, x in enumerate((110, 300, 490, 680), 1))
     + chana(110, 220, 1.2, f='#cf9f62') + root(302, 246, 22) + chana(300, 220, 1.2, f='#cf9f62') + root(492, 246, 90) + chana(490, 220, 1.2, f='#cf9f62') + root(682, 246, 200, 4) + hook(664, 216, 66, .8) + chana(680, 224, 1.2, f='#cf9f62') + big(400, 564, 'Day 1 is the day of planting. In a cold room it takes longer.', 25))
save('expl.3.0', eye(660, 130, 1.1) + big(250, 110, 'nothing to see on top', 30) + cup(200, 200, 400, 360, True, .1) + arr(600, 150, 480, 228) + root(402, 330, 160, 4) + chana(400, 304, 1.1, f='#cf9f62') + lead(470, 420, 640, 420) + big(700, 428, 'root', 32))
# ---------- card 5: root's jobs
save('expl.4', soil(-10, 300, 820, 310) + ''.join(tube(d, 7, ROOT) for d in ('M400,300 C340,350 250,370 190,420', 'M400,300 C470,350 560,360 620,420', 'M400,330 C380,400 320,450 300,520', 'M400,330 C430,410 480,450 500,520', 'M280,372 q-10,50 -40,80', 'M530,366 q20,50 40,80')) + tube('M400,290 C404,370 396,450 402,550', 11, ROOT)
     + tube('M400,300 C400,240 410,190 430,140', 11, LIME) + ''.join(leafy(a, b, 96, 30, r) for a, b, r in ((404, 230, -165), (408, 220, -12), (416, 175, -150), (428, 145, -30), (430, 142, -80))) + ''.join(arr(60, y, 210, y, '#8f8f98', 7) for y in (120, 170, 220)) + big(130, 90, 'wind', 32)
     + drop(690, 380) + drop(660, 470) + drop(120, 490) + arr(674, 392, 634, 420, BLUE) + big(690, 340, 'water', 32, '#fff') + big(120, 560, 'roots hold on', 30, '#fff'))
save('expl.4.0', soil(-10, -10, 820, 620) + path('M330,-20 L330,360 C330,470 470,470 470,360 L470,-20Z', ROOT) + ''.join(tube(f'M{330 if d < 0 else 470},{y} q{d * 60},{-6 + k % 3 * 6} {d * (110 + k % 3 * 20)},{10}', 5, ROOT) for k, y in enumerate((60, 110, 160, 210, 260)) for d in (-1, 1)) + ''.join(drop(x, y) for x, y in ((140, 50), (130, 190), (160, 310), (660, 90), (680, 240), (640, 330)))
     + ''.join(arr(345 if x < 400 else 455, y, 375 if x < 400 else 425, y, BLUE) for x in (300, 500) for y in (110, 210)) + arr(400, 300, 400, 60, BLUE, 8) + rect(40, 440, 250, 56, CREAM, 10) + big(165, 478, 'tiny root hairs', 30) + lead(180, 438, 228, 275) + rect(560, 440, 200, 56, CREAM, 10) + big(660, 478, 'water drops', 30) + lead(660, 438, 646, 362) + rect(300, 520, 200, 56, CREAM, 10) + big(400, 558, 'tip of the root', 28) + lead(400, 518, 400, 450))
# ---------- card 6: the shoot
def stage(x, n, top, body): return rect(x, 90, 236, 400, '#dff0f8', 8) + soil(x, 290, 236, 200) + body + big(x + 118, 60, n, 40, RED) + big(x + 118, 540, top, 23)
save('expl.5', stage(20, '1', 'bent, in the soil', hook(130, 400, 76) + root(136, 420, 54) + chana(134, 410, .8)) + stage(282, '2', 'the bend comes out', hook(390, 400, 150, 1.1) + root(396, 420, 54) + chana(394, 410, .8)) + stage(544, '3', 'straight, leaves open', root(660, 420, 54, 2) + chplant(660, 404, 260, 1.05) + chana(660, 410, .8) + sun(742, 130, 22)))
# ---------- card 7: where seeds come from
save('expl.6', table(430) + halfpumpkin(400, 300, 1.75, 26) + big(650, 70, 'pumpkin', 32) + lead(640, 82, 600, 170) + big(150, 70, 'seeds', 32) + lead(170, 82, 330, 270))
def ring(k, r=205):
    a = math.radians(72 * k - 90)
    return 400 + 1.3 * r * math.cos(a), 300 + r * math.sin(a)
def flower(x, y, s=1): return g(''.join(el(0, -24, 13, 26, '#f6c744', 72 * k).replace('rotate(%s 0 -24)' % (72 * k), 'rotate(%s 0 0)' % (72 * k)) for k in range(5)) + circ(0, 0, 11, '#e88a1f'), x, y, s)
P = [ring(k) for k in range(5)]
b = pseed(P[0][0], P[0][1] - 4, 1.2) + seedling(P[1][0], P[1][1] + 50, 60, .8, False)
x, y = P[2]
b += tube(f'M{x - 80},{y + 30} C{x - 30},{y - 20} {x + 20},{y + 40} {x + 90},{y}', 8, LIME) + ''.join(circ(x + d, y + e, 26, LEAF) for d, e in ((-60, 0), (60, 30), (-10, 40))) + flower(x + 30, y - 30, 1.1)
b += pumpkin(P[3][0], P[3][1] + 6, .62) + halfpumpkin(P[4][0], P[4][1], .55, 12)
L = [(P[0][0] + 120, P[0][1] + 4, 'seed'), (P[1][0], P[1][1] + 84, 'young plant'), (P[2][0], P[2][1] + 110, 'flower'), (P[3][0], P[3][1] + 106, 'pumpkin'), (P[4][0], P[4][1] + 104, 'new seeds inside')]
b += ''.join(big(x, y, t, 28) for x, y, t in L)
b += arr(490, 130, 590, 175) + arr(640, 345, 600, 395) + arr(450, 480, 360, 480) + arr(215, 395, 185, 350) + arr(200, 175, 310, 125)
save('expl.6.0', b)
# ---------- card 8: size
save('expl.7.0', table(500) + dashed([(400, 30), (400, 570)]) + tree(200, 500, 1.6) + ''.join(tube(f'M{x},{y} L{x},{z}', 5, '#7a5236') for x, y, z in ((90, 290, 500), (136, 300, 470), (262, 300, 500), (310, 290, 460))) + dot(50, 470, 5, '#5a3520') + big(200, 556, 'tiny seed, huge banyan', 28) + arr(60, 456, 96, 420)
     + rajma(480, 450, 1.3) + thin(650, 500, 650, 300, '#c9a06a', 9) + tube('M630,500 C640,460 664,430 644,390 C636,360 660,340 650,310', 6, LIME) + ''.join(leafy(a, b, 46, 22, r) for a, b, r in ((650, 440, -20), (646, 400, 200), (650, 350, -20), (650, 318, 200))) + arr(540, 440, 596, 420) + big(600, 556, 'big seed, small rajma plant', 26))
# ---------- card 9, 10
save('expl.8', soil(-10, 470, 820, 140) + seedling(400, 480, 210, 2, True) + big(140, 150, 'seed leaves', 34) + lead(150, 164, 250, 220) + big(600, 110, 'new leaf', 34) + lead(530, 112, 430, 150))
save('expl.9', rect(-10, -10, 820, 150, '#dff0f8', 0) + soil(-10, 130, 820, 480) + tube('M400,262 C400,190 500,180 510,270 C516,360 500,430 508,520', 15, ROOT) + chana(400, 310, 2.2, 180, f='#cf9f62') + arr(580, 360, 580, 500) + big(650, 440, 'down', 34, '#fff') + big(210, 250, 'upside down', 32, '#fff'))
def tip(rot, x, y, grains): return g(path('M-60,-170 L-60,40 C-60,130 60,130 60,40 L60,-170Z', ROOT) + path('M-44,20 C-44,104 44,104 44,20Z', '#f3e3bb'), x, y, 1, rot) + ''.join(circ(a, b, 9, '#a9794a') for a, b in grains)
save('expl.9.0', soil(-10, -10, 820, 620) + tip(0, 200, 270, [(170, 318), (190, 326), (210, 326), (230, 318), (180, 306), (200, 308), (220, 306)]) + tip(-90, 560, 250, [(588, 276), (606, 274), (624, 270), (596, 260), (614, 258), (638, 262)])
     + path('M700,270 C740,300 745,360 735,410', 'none', 7, RED) + arr(738, 390, 732, 440) + rect(60, 450, 280, 56, CREAM, 10) + big(200, 488, 'root grows down', 30) + rect(410, 470, 360, 56, CREAM, 10) + big(590, 508, 'on its side: it bends', 30) + rect(310, 60, 130, 50, CREAM, 10) + big(375, 95, 'grains', 30) + lead(360, 112, 234, 304) + lead(400, 112, 590, 262))

# ---------- what you need
def need(key, items): save(key, ''.join(b for b in items))
mix = lambda x, y: rajma(x - 40, y - 30, .7) + rajma(x + 20, y - 40, .7, 30) + chana(x + 70, y - 10, .7) + chana(x - 80, y + 10, .7) + nut(x - 20, y + 10, .8) + nut(x + 40, y + 34, .8, 20) + moong(x - 50, y + 40) + moong(x + 4, y + 50) + tamarind(x + 96, y + 36, .6) + tamarind(x - 90, y + 52, .6)
bag = path('M90,160 C130,140 250,140 290,160 C270,200 330,420 300,450 C250,480 120,480 80,450 C50,420 110,200 90,160Z', '#e7dcc0') + el(190, 160, 100, 22, '#b8a888') + path('M100,190 C150,206 230,206 280,190', 'none', 6, '#c8643c')
need('flow.a1', [bag, plate(560, 320, 200, 120), mix(560, 310), big(190, 540, 'a cloth bag', 30), big(560, 540, 'whole seeds on a plate', 30)])
need('flow.a2', [''.join(rai(70 + 16 * k, 190 + 14 * (k % 3)) for k in range(5)), ''.join(moong(190 + 32 * (k % 2), 180 + 30 * (k // 2)) for k in range(4)), chana(320, 190), chana(380, 210, rot=20), rajma(480, 180), rajma(500, 230, rot=30), nut(610, 180), nut(630, 225, rot=20), mango(715, 370, .8),
                 ''.join(big(x, 290, t, 26) for x, t in ((95, 'rai'), (210, 'moong'), (350, 'chana'), (490, 'rajma'), (620, 'groundnut'))), big(715, 440, 'mango stone', 26), rect(70, 400, 540, 70, '#fffef9', 4), big(340, 516, 'a strip of paper', 30)])
sieve = lambda x, y: path(f'M{x - 100},{y} Q{x},{y + 130} {x + 100},{y}Z', STEEL) + el(x, y, 100, 24, '#e6e9ef') + ''.join(dot(x - 60 + 24 * k, y + 40 + (k % 2) * 16, 4) for k in range(6)) + rect(x + 98, y - 8, 90, 16, STEEL, 8)
tap = lambda x, y: path(f'M{x},{y} h70 q30,0 30,30 v20 h-28 v-14 h-72Z', STEEL) + rect(x + 20, y - 34, 50, 14, STEEL, 6) + thin(x + 45, y - 20, x + 45, y, INK, 6) + drop(x + 88, y + 86, .9)
news = lambda x, y, w, h: rect(x, y, w, h, '#f1eee6', 2) + rect(x + 20, y + 18, w - 40, 14, '#8f8f98', 2) + ''.join(thin(x + 20 + c * (w - 40) / 3, y + 50 + 18 * k, x + (c + 1) * (w - 40) / 3 + 6, y + 50 + 18 * k, '#c4c0b4', 4) for c in range(3) for k in range(int((h - 60) / 18)))
need('flow.a3', [halfpumpkin(210, 190, 1), sieve(560, 180), tap(90, 400), news(430, 350, 290, 180), big(210, 345, 'a cut pumpkin', 28), big(580, 305, 'a sieve', 28), big(160, 556, 'water', 28), big(575, 566, 'a newspaper', 28)])
tumb = lambda x, y, s=1: g(path('M-60,-90 L60,-90 L46,90 L-46,90Z', STEEL) + el(0, -90, 60, 14, '#7cc4ee') + thin(-38, -50, -32, 60, '#fff', 6), x, y, s)
need('flow.c1', [bowl(160, 150, 90, ''.join(moong(110 + 24 * k, 148 + 8 * (k % 2), .8) for k in range(5))), tissue(310, 120, 190, 150), rect(580, 130, 190, 44, '#f4a6b8', 4), tumb(200, 430), plate(540, 430, 170, 90), big(160, 290, 'soaked moong', 28), big(405, 310, 'kitchen tissue', 28), big(675, 220, 'cotton strip', 28), big(200, 568, 'water', 28), big(540, 568, 'a plate', 28)])
need('flow.e1', [bowl(130, 130, 90, ''.join(chana(80 + 32 * (k % 4), 124 + 14 * (k // 4), .45) for k in range(6))), rect(290, 110, 230, 100, '#fffef9', 8), soil(298, 120, 214, 82), ''.join(stick(590 + 40 * k, 220, k + 1, 120) for k in range(5)), g(path('M-70,60 L-60,-50 L60,-50 L70,60Z', '#f2c14e') + big(0, 20, 'soil', 30), 120, 400), spoon(300, 450, .9, 20), plate(460, 420, 90, 50), g(rect(-70, -50, 140, 100, '#cfe3f5', 6) + ''.join(thin(-70, k, 70, k, '#8fb8dc', 3) for k in (-25, 0, 25)), 670, 410),
                 big(130, 270, '6 chana in water', 26), big(405, 270, 'a box with holes', 26), big(670, 270, '5 numbered sticks', 26), big(120, 510, 'soil', 26), big(300, 540, 'a spoon', 26), big(460, 510, 'a plate', 26), big(670, 510, 'a damp cloth', 26)])
need('flow.e2', [bowl(140, 130, 90, ''.join(rajma(100 + 38 * (k % 3), 122 + 16 * (k // 3), .5) for k in range(6))), bowl(400, 130, 90, ''.join(moong(360 + 40 * (k % 3), 122 + 18 * (k // 3), .8) for k in range(6))), bowl(660, 130, 90, ''.join(rai(630 + 30 * (k % 3), 124 + 14 * (k // 3), .9) for k in range(6))),
                 plate(180, 410, 150, 90), tissue(95, 365, 170, 90), g(sieve(0, 0), 410, 390, .62), g(path('M-40,-50 L40,-50 L32,60 L-32,60Z', '#fff') + el(0, -50, 40, 10, '#7cc4ee'), 590, 410), spoon(710, 450, .8, 15),
                 big(140, 260, '6 rajma', 28), big(400, 260, '6 moong', 28), big(660, 260, '6 rai', 28), big(180, 540, 'plate and wet tissue', 26), big(420, 500, 'a strainer', 26), big(590, 510, 'water', 26), big(710, 540, 'a spoon', 26)])
need('flow.p1', [''.join(pseed(80 + 46 * k, 200, 1) for k in range(4)), cup(330, 120, 150, 170).replace(SOIL, '#e9dcc4'), g(path('M-70,60 L-60,-50 L60,-50 L70,60Z', '#f2c14e') + big(0, 20, 'soil', 30), 650, 210), saucer(230, 430, 120), spoon(510, 470, .8, 60), big(150, 330, '4 pumpkin seeds', 28), big(405, 330, 'cup with 3 holes', 28), ''.join(dot(x, 283, 5) for x in (380, 405, 430)), big(650, 330, 'soil', 28), big(230, 510, 'a saucer', 28), big(560, 550, 'a spoon', 28)])

# ---------- games
GR, BR = '#3f9a45', '#8a5a2b'
save('setup.g1.1', card(110, 130, 250, 330, BR, mango(235, 270, 1) + big(235, 410, 'A mango stone', 26)) + card(440, 130, 250, 330, GR, tube('M560,370 C570,310 560,270 566,230', 12, '#a9794a') + ''.join(leafy(566, 232, 84, 16, r) for r in (-150, -100, -60, -20, 20, 160)) + big(565, 410, 'A coconut palm', 26)) + ask(400, 320, 80) + big(400, 540, 'a pair, or not?', 32), '#eec98a')
save('setup.g1.2', ''.join(card(60 + 180 * (k % 4) + (0 if c else 0), 90 + 230 * (k // 4), 76, 110, BR) + card(140 + 180 * (k % 4), 90 + 230 * (k // 4), 76, 110, GR) for k in range(8) for c in (1,)) + big(400, 560, '8 pairs, side by side', 32), '#eec98a')
save('setup.g2.1', table(520, '#e6b566') + kid(400, 540, [[(-40, -220), (-90, -300), (-80, -370)], [(40, -220), (90, -300), (80, -370)]], 1.25) + arr(250, 250, 250, 120) + arr(550, 250, 550, 120) + big(150, 200, 'up', 34) + big(650, 200, 'up', 34) + arr(290, 440, 290, 540) + arr(510, 440, 510, 540) + big(170, 490, 'press down', 30) + big(630, 490, 'press down', 30))
save('setup.g2.2', table(520, '#e6b566') + kid(290, 540, [[(-40, -220), (-110, -210), (-150, -250)], [(40, -220), (100, -170), (70, -110)]], 1.25) + path('M470,90 h250 q20,0 20,20 v90 q0,20 -20,20 h-190 l-50,40 l10,-40 q-40,0 -40,-20 v-90 q0,-20 20,-20Z', '#fff') + big(600, 172, 'Freeze!', 44) + ask(600, 400, 120))

# ---------- experiment 1
def box(y=300, h=200): return rect(90, y, 620, h, '#dbe7f0', 10) + soil(100, y + 14, 600, h - 24)
X = (170, 285, 400, 515, 630)
save('setup.e1.0', table(440) + window(520, 50, 220, 230, True) + bowl(300, 330, 190, ''.join(chana(200 + 66 * (k % 4) + 20 * (k // 4), 318 + 32 * (k // 4), .8) for k in range(6))) + big(300, 560, '6 chana, covered with water', 32))
save('setup.e1.1', box() + ''.join(stick(x - 24, 314, k + 1) for k, x in enumerate(X)) + ''.join(el(x + 24, 340, 17, 28, '#5f3a24') + chana(x + 24, 356, .6) for x in X) + finger(654, 342, .62) + thin(154, 150, 254, 150, RED, 5) + thin(154, 138, 154, 162, RED, 5) + thin(254, 138, 254, 162, RED, 5) + big(204, 120, 'two fingers apart', 26) + big(400, 556, 'one seed next to each stick, one finger joint deep', 28))
save('setup.e1.2', ''.join(rect(x, 120, 220, 300, '#fffef9', 12) for x in (40, 290, 540)) + chana(150, 230, 1.2) + root(152, 256, 90) + chana(150, 230, 1.2) + chana(400, 300, 1.2) + tube('M400,270 L400,230', 8, LIME) + leafy(400, 232, 62, 22, -40) + leafy(400, 232, 62, 22, 220) + chana(400, 300, 1.2) + chana(650, 260, 1.2) + ''.join(big(x, 470, t, 32) for x, t in ((150, 'a root?'), (400, 'a leaf?'), (650, 'nothing yet?'))))
save('setup.e1.3', box(330, 180) + stick(190, 344, 1) + path('M215,340 C230,420 330,420 350,340Z', '#5f3a24') + g(el(0, -14, 30, 20, SOIL), 322, 250) + spoon(322, 270, .9, 40) + plate(600, 220, 160, 76) + rect(510, 180, 180, 80, '#cfe3f5', 6) + ''.join(thin(510, y, 690, y, '#8fb8dc', 3) for y in (200, 220, 240)) + big(600, 130, 'damp cloth', 30) + big(290, 556, 'lift the soil slowly', 30))
def cloth(x, y, w, h): return rect(x, y, w, h, '#cfe3f5', 6) + ''.join(thin(x, y + k, x + w, y + k, '#8fb8dc', 3) for k in range(30, int(h), 30))
save('setup.e1.4', table(-10) + paper(90, 120, 260, 320, '1', big(220, 290, 'your drawing', 26) + big(220, 326, 'of seed 1', 26)) + plate(580, 290, 190, 150) + cloth(470, 210, 220, 160) + big(580, 312, 'seed 2', 36) + big(400, 530, 'What is different?', 36))
save('setup.e1.5', box(330, 180) + ''.join(stick(x, 344, k + 1) for k, x in enumerate(X)) + path('M418,340 C426,410 486,410 494,340Z', '#5f3a24') + spoon(456, 310, .85, 3) + big(400, 556, 'Today: seed 3', 34))
save('setup.e1.6', table(-10) + ''.join(paper(40 + 185 * k, 170, 165, 230, k + 1, ask(122 + 185 * k, 320, 70)) for k in range(4)) + arr(60, 450, 740, 450) + big(400, 110, 'your records, in order', 34) + big(400, 520, 'from the first day to the last', 30))
save('setup.e1.7', box(330, 200) + ''.join(stick(x - 20, 344, k + 1) for k, x in enumerate(X)) + eye(670, 110, 1.2) + arr(672, 160, 662, 310) + big(330, 120, 'Look here, on top of the soil', 32) + big(400, 580, 'Don’t dig up seed 5.', 30))
# ---------- experiment 2
def rows(x, y, dx, dy, s=1): return ''.join(rajma(x + dx * k, y, .62 * s) + moong(x + dx * k, y + dy, .9 * s) + rai(x + dx * k, y + 2 * dy, 1.1 * s) for k in range(6))
save('setup.e2.1', plate(400, 300, 380, 250) + tissue(120, 160, 560, 280) + rows(276, 210, 72, 90, 1.1) + big(180, 219, 'rajma', 28) + big(180, 309, 'moong', 28) + big(180, 399, 'rai', 28))
save('setup.e2.2', plate(230, 300, 225, 170) + tissue(90, 210, 280, 180) + rows(118, 240, 45, 60, .72) + rect(480, 130, 290, 330, '#fffef9', 8) + ''.join(thin(480, 130 + 82 * k, 770, 130 + 82 * k) for k in (1, 2, 3)) + thin(600, 130, 600, 460) + thin(685, 130, 685, 460) + big(642, 182, 'Day 2', 25) + big(728, 182, 'Day 3', 25) + ''.join(big(540, 264 + 82 * k, t, 27) for k, t in enumerate(('rajma', 'moong', 'rai'))) + big(625, 520, 'how many have a root?', 27))
save('setup.e2.3', plate(260, 330, 250, 190) + tissue(100, 230, 320, 200) + rows(132, 264, 52, 66, .8) + lens(590, 200, 120, ask(590, 236, 110)) + big(400, 568, 'Look closely at one seed of each kind.', 32))

# ---------- activities
save('setup.a1.2', table(440) + plate(230, 390, 200, 90) + g(mix(0, 0), 230, 385, .95) + arr(440, 350, 530, 330) + cup(560, 310, 170, 180) + ask(645, 260, 110))
save('setup.a2.0', table(-10) + rect(70, 380, 660, 110, '#fffef9', 4) + big(160, 448, 'smallest', 32) + big(640, 448, 'biggest', 32) + arr(250, 437, 540, 437) + mango(480, 190, .9, 20) + rai(300, 160) + moong(360, 230) + chana(250, 230) + rajma(390, 140, rot=20) + nut(330, 290, rot=-20) + big(400, 560, 'one seed of each kind', 32))
save('setup.a3.1', table(-10) + ''.join(pseed(76 + 72 * k, 270, 1) + big(76 + 72 * k, 370, k + 1, 32) for k in range(10)))
# ---------- project
save('setup.p1.1', table(450) + window(40, 60, 210, 230) + saucer(380, 530, 180) + cup(270, 300, 220, 225) + finger(380, 306, .72) + spoon(620, 420, 1, 60) + drop(560, 480, .9) + ask(560, 250, 90))
save('setup.p1.2', table(450) + saucer(330, 530, 190) + cup(210, 290, 240, 235) + eye(660, 130, 1.3) + arr(600, 165, 440, 260) + ask(330, 240, 90))
save('setup.p1.3', table(480) + saucer(400, 545, 180) + seedling(400, 350, 140, 1.7, False) + cup(290, 350, 220, 190) + tube('M400,356 L400,330', 14, LIME) + f'<circle cx="400" cy="160" r="52" fill="#fffef9" stroke="{RED}" stroke-width="6" stroke-dasharray="14 10"/>' + ask(400, 182, 60) + big(150, 90, 'anything new here?', 30) + arr(240, 110, 338, 146))
save('setup.p1.4', plate(110, 280, 95, 70) + g(path('M-60,20 Q0,-70 60,20 Q0,46 -60,20Z', PUMP) + path('M-40,16 Q0,-36 40,16 Q0,30 -40,16Z', '#f9b94a'), 110, 275) + arr(215, 280, 260, 280) + pseed(310, 280, 1.4) + arr(355, 280, 400, 280) + cup(420, 230, 130, 140) + arr(560, 280, 600, 280) + seedling(700, 270, 70, .9, True) + cup(645, 268, 110, 120) + tube('M700,274 L700,256', 7, LIME)
     + ''.join(big(x, 440, t, 28) for x, t in ((110, 'my plate'), (310, 'the seed'), (485, 'the soil'), (700, 'my plant'))) + big(400, 530, 'What happened in between?', 32))
# ---------- challenge
save('setup.c1.0', table(-10) + plate(210, 320, 190, 130) + tissue(110, 250, 200, 140) + ''.join(drop(x, y, .6) for x, y in ((150, 290), (210, 320), (270, 290))) + plate(590, 320, 190, 130) + rect(490, 250, 200, 140, '#fffef9', 10) + ask(590, 350, 90) + sun(210, 90, 34) + big(210, 530, 'wet, in the morning', 30) + big(590, 530, 'the same one, in the evening', 27) + path('M570,60 a34,34 0 1 0 34,52 a28,28 0 0 1 -34,-52Z', '#f6e7a0'))
save('setup.c1.1', table(-10) + tumb(130, 190, .9) + rect(260, 130, 180, 44, '#f4a6b8', 4) + rect(520, 110, 210, 130, '#bfe3f5', 14) + rect(510, 90, 230, 34, '#7cc4ee', 10) + rect(80, 370, 130, 80, '#f6c744', 12) + ''.join(dot(x, y, 6, '#c99a2e') for x, y in ((105, 392), (140, 420), (170, 390), (190, 430))) + plate(480, 410, 170, 90) + tissue(390, 360, 180, 100) + ''.join(moong(420 + 30 * k, 400 + 18 * (k % 2), .8) for k in range(5)) + ask(700, 430, 120)
     + ''.join(big(x, y, t, 27) for x, y, t in ((130, 316, 'water'), (350, 220, 'cotton strip'), (625, 290, 'box with a lid'), (145, 490, 'sponge'), (480, 540, 'moong on wet tissue'))))
save('setup.c1.2', table(-10) + plate(300, 330, 250, 160) + tissue(160, 250, 280, 160) + finger(300, 330, .9) + ''.join(rect(610, 130 + 120 * k, 60, 60, '#fffef9', 6) + big(640, 222 + 120 * k, f'day {k + 1}', 28) for k in range(3)) + big(300, 550, 'still wet?', 34))

# ---------- worksheets
save('ws.ws-core.1', rect(-10, -10, 820, 620, '#fff', 0) + rect(100, 200, 600, 340, '#fff', 6) + thin(100, 260, 700, 260, INK, 5) + stick(400, 260, 3).replace('#e9bf73', '#fff') + big(560, 240, 'top of the soil', 28) + chana(400, 350, 1.1, f='#fff'), '#ffffff')
white = lambda d, w: tube(d, w, '#ffffff')
save('ws.ws-core.4', rect(-10, -10, 820, 620, '#fff', 0) + white('M402,330 C412,400 388,470 404,570', 26) + white('M404,420 q50,20 80,60', 14) + white('M398,470 q-50,20 -76,60', 14) + white('M380,290 C372,180 380,90 440,80 C500,74 510,120 500,160', 30) + el(498, 176, 22, 34, '#fff', 8) + chana(396, 310, 2, f='#fff'), '#ffffff')
sp = lambda x, y, L: (tube(f'M{x + 14},{y + 6} q34,10 {44},{L}', 9, ROOT) if L else '') + moong(x, y, 1.9)
save('ws.ws-core.10', plate(400, 300, 380, 260) + sp(210, 210, 60) + sp(390, 180, 0) + sp(560, 220, 66) + sp(220, 370, 64) + sp(410, 360, 58) + sp(590, 390, 0))
save('ws.ws-stretch.5', rect(-10, -10, 820, 620, '#fff', 0) + cup(250, 300, 240, 260, True, .12) + root(370, 330, 190, 4) + seedling(370, 334, 180, 1, False) + lead(430, 130, 560, 110) + lead(376, 240, 560, 260) + lead(376, 450, 560, 450) + ''.join(rect(560, y, 200, 64, '#fff', 6) for y in (78, 228, 418)), '#ffffff')
# ---------- story: the crack in the wall
save('story.2', rect(-10, -10, 820, 620, '#cfc6b4', 0) + ''.join(thin(0, y, 800, y, '#b5ab97', 3) for y in (110, 300, 480)) + path('M330,120 L420,110 L440,200 L426,300 L446,400 L600,430 L690,470 L600,466 L410,440 L392,310 L402,210Z', '#5a4634', 3)
     + tube('M414,170 C424,250 404,320 420,400 C430,430 560,430 650,462', 8, ROOT) + tube('M414,176 C412,140 404,110 396,84', 7, LIME) + heart(396, 76, .9, -10) + heart(404, 120, .8, -95) + heart(406, 140, .8, 95) + path('M130,300 L390,262 M130,300 C100,304 100,326 130,322 L388,272', 'none', 7, '#6b6b78')
     + big(150, 380, 'hairpin', 30) + big(560, 380, 'long white root', 30) + big(590, 90, 'three small leaves', 30))

# ---------- card 8: each seed and the plant that grows from them
def pod(x, y, s=1, rot=0): return g(tube('M0,0 C-6,26 -2,52 20,70', 13, '#9a6a3c') + ''.join(dot(a, b, 2.5, '#6b4226') for a, b in ((-3, 20), (1, 40), (11, 58))), x, y, s, rot)
def round_mango(x, y): return thin(x, y - 30, x, y - 12, INK, 3) + g(el(0, 0, 11, 16, '#f2a03a'), x + 2, y, 1, 12)
vine = tube('M380,150 C430,118 470,160 530,138 C560,128 590,140 606,120', 7, LEAF) + ''.join(el(a, b, 30, 24, LEAF, r) for a, b, r in ((410, 96, -20), (470, 104, 15), (600, 92, -15))) + g(pumpkin(0, 0), 536, 124, .36)
save('expl.7', ''.join(thin(40, y, 760, y, '#d9c9a3', 3) for y in (200, 395)) + pseed(120, 84, 1.25, 90) + vine + tamarind(120, 282, 1.25) + tree(490, 384, .7) + ''.join(pod(x, y, .5, r) for x, y, r in ((432, 318, 0), (462, 322, 8), (512, 322, -4), (546, 316, 4), (446, 268, 10), (486, 262, 0), (530, 268, -6)))
     + mango(120, 476, .8) + tree(490, 582, .7, '#2f7d3a') + ''.join(round_mango(x, y) for x, y in ((430, 530), (462, 496), (506, 530), (536, 500), (556, 534)))
     + ''.join(arr(230, y, 340, y) for y in (84, 282, 476)) + ''.join(big(x, y, t, 28) for x, y, t in ((120, 160, 'pumpkin seed'), (120, 356, 'tamarind seed'), (120, 552, 'mango stone'), (712, 112, 'pumpkin'), (712, 146, 'plant'), (694, 290, 'tamarind'), (694, 324, 'tree'), (694, 490, 'mango'), (694, 524, 'tree'))))

# ---------- game cards (saved as jpg in app/content/media/cards)
def clip(k, d, f, body): return f'<clipPath id="{k}"><path d="{d}"/></clipPath>' + path(d, f) + f'<g clip-path="url(#{k})">{body}</g>' + path(d)
SUN = 'M400,70 C455,130 520,270 500,400 C486,490 440,535 400,535 C360,535 314,490 300,400 C280,270 345,130 400,70Z'
save('card.g1-0-10', g(clip('sf', SUN, '#2b2735', ''.join(path(f'M400,60 C{400 + k * 30},200 {400 + k * 62},330 {400 + k * 32},545', w=w, col='#f4efe2') for k, w in ((-2.4, 15), (-1.1, 19), (.2, 13), (1.3, 19), (2.5, 14)))), 400, 300, 1, 18).replace('translate(400 300) rotate(18)', 'rotate(18 400 300)'))
TAM = 'M262,170 C330,120 470,118 540,166 C590,206 598,370 556,430 C500,486 330,492 262,446 C206,396 204,224 262,170Z'
save('card.g1-0-06', g(path(TAM, '#4a2214') + path('M300,214 C350,184 450,184 498,212 C532,244 534,350 508,390 C460,420 346,422 302,398 C270,360 270,250 300,214Z', 'none', 4, '#63321f') + path('M268,262 C272,222 292,196 330,182', 'none', 17, '#d9b3a0') + path('M360,172 L388,168', 'none', 14, '#d9b3a0'), 0, 0))
CH = 'M{x},{y} m-62,6 c-4,-40 32,-66 70,-58 c36,8 58,38 50,70 c-8,34 -48,50 -82,38 c-14,-5 -20,-16 -14,-26 c-12,0 -22,-10 -24,-24Z'
save('card.g1-0-14', ''.join(g(path(CH.format(x=0, y=0), '#f5e3ac') + path('M-34,0 C-30,-24 -4,-36 18,-30 C40,-24 50,-4 44,14 C38,32 14,42 -8,36', 'none', 3.5, '#d3b468'), x, y, 1.15, r) for x, y, r in ((210, 180, 0), (420, 150, 120), (600, 250, 210), (300, 400, 300), (520, 440, 40))))
tip = path('M-20,170 L330,170 C460,170 520,230 520,300 C520,372 460,430 330,430 L-20,430Z', SKIN) + path('M390,206 C470,206 506,246 506,300 C506,352 470,392 390,392 C366,360 366,238 390,206Z', '#f3d0bb') + ''.join(path(f'M{x},240 q10,60 0,120', 'none', 3, '#8a5232') for x in (130, 150))
save('card.g1-0-12', tip + ''.join(g(el(0, 0, 11, 8, '#c9a050').replace('/>', ' style="stroke-width:2.5"/>'), x, y, 1, r) for x, y, r in ((585, 300, 10), (622, 262, 60), (640, 326, -30), (690, 290, 20), (604, 366, 80))))
rnd = random.Random(4)
save('card.g2-0-08', rect(-10, 420, 820, 200, '#c9a273', 0) + ''.join(path(d, 'none', 5, '#7a5233') for d in ('M90,420 L130,470 L100,520 L150,600', 'M130,470 L230,490 L270,560', 'M560,420 L590,480 L700,500 L790,480', 'M590,480 L560,540 L590,600', 'M330,600 L350,530 L440,510 L560,540'))
     + tube('M400,424 C392,340 372,250 392,190 C408,142 470,146 482,196 C486,216 484,232 480,244', 15, '#b9bd62') + leafy(480, 242, 190, 40, 74, '#a9ad4e') + leafy(478, 242, 170, 36, 112, '#bdb658') + el(400, 426, 40, 9, '#a87f50'))
save('card.g2-0-00', g(path('M-210,20 C-210,-90 -90,-150 40,-140 C160,-130 226,-60 214,20 C200,110 90,150 -40,142 C-150,134 -210,90 -210,20Z', '#a87a3c') + ''.join(path(d, 'none', 5, '#7d5626') for d in ('M-150,30 C-80,70 60,80 150,34', 'M-120,-30 C-50,4 70,8 160,-36', 'M-90,90 C-30,110 50,112 100,92')) + path('M-150,-40 C-120,-84 -70,-104 -20,-108', 'none', 16, '#e3c183'), 400, 300, 1, -12))

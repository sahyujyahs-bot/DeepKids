"""The pictures of sci.the-very-small.nucleus.L4: the opening, the cards, every step of the activities, the story and some flashcards.
python3 app/build/drawings_py/tvs_nucleus_l4.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red with a plus = proton, blue = neutron, small yellow with a minus = electron."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, BLUE, YEL, AMB, WHITE, GREY, PINK = '#d8402c', '#5b93d6', '#ffd84d', '#e8a317', '#ffffff', '#b9bfcc', '#f6d9d2'
WOOD, CARD, NIGHT, GREEN, BROWN = '#d6a978', '#fdf3dc', '#26305e', '#4f9d69', '#8a6a4f'
def save(key, title, b, foot=None):
    t = big(400, 52, title, 34 if len(title) < 38 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 23, TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + b + f))
def arrow(x1, y1, x2, y2, w=6, col=INK, h=18):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def words(x, y, ls, s=26, col=INK, a='middle', gap=1.25): return ''.join(big(x, y + k * s * gap, t, s, col, a) for k, t in enumerate(ls))
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 12)
def turn(b, x, y, a): return f'<g transform="rotate({a} {x} {y})">{b}</g>'
def prot(x, y, r=18): return circ(x, y, r, RED) + (line([(x - r * .5, y), (x + r * .5, y)], max(3, r * .2), f'stroke="{WHITE}"') + line([(x, y - r * .5), (x, y + r * .5)], max(3, r * .2), f'stroke="{WHITE}"') if r > 9 else '')
def neut(x, y, r=18): return circ(x, y, r, BLUE)
def elec(x, y, r=12): return circ(x, y, r, YEL) + line([(x - r * .5, y), (x + r * .5, y)], 3)
def spots(n, d):
    L = [((a + b / 2) * d, b * d * .866) for a in range(-22, 23) for b in range(-22, 23)]
    ox, oy = (d * .5, d * .29) if n in (3, 12) else ((d * .25, d * .433) if n in (4, 14) else (0, 0))
    return sorted(((x - ox, y - oy) for x, y in L), key=lambda q: (round(math.hypot(*q), 2), math.atan2(q[1], q[0])))[:n]
def nuc(cx, cy, p, n, r=18, seed=1):
    """a nucleus with exactly p red and n blue balls"""
    T = p + n; kinds = [0] * T
    if T <= 20:
        for k in range(p): kinds[int(k * T / p)] = 1
    else: kinds = [1] * p + [0] * n; random.Random(seed).shuffle(kinds)
    out = ''
    for (x, y), k in zip(spots(T, r * 1.86), kinds):
        x, y = round(cx + x, 1), round(cy + y, 1)
        out += (prot if k else neut)(x, y, r) if r > 9 else f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED if k else BLUE}" stroke="{INK}" stroke-width="1.5"/>'
    return out
def alpha(x, y, r=17): return prot(x - r, y - r, r) + neut(x + r, y - r, r) + neut(x - r, y + r, r) + prot(x + r, y + r, r)
def sq(x, y, s=34, cross=False, rot=0, edge=None, dotc=None):
    b = f'<rect x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" rx="3" fill="{CARD}" stroke="{edge or INK}" stroke-width="{6 if edge else 2.5}"/>'
    if cross: k = s * .26; b += line([(x - k, y - k), (x + k, y + k)], 4, f'stroke="{RED}"') + line([(x - k, y + k), (x + k, y - k)], 4, f'stroke="{RED}"')
    if dotc: b += dot(x, y, s * .2, dotc)
    return turn(b, x, y, rot)
def heap(x, y, n, cols, s=16, cross=(), d=None):
    d = d or s + 4; return ''.join(sq(x + (k % cols) * d, y + (k // cols) * d, s, k in cross) for k in range(n))
def tray(x, y, w, h, f=WOOD): return rect(x, y, w, h, f, 10) + rect(x + 14, y + 14, w - 28, h - 28, '#efd9b6', 6)
def wavy(x1, y1, x2, y2, n, amp=12, col=AMB, w=6, head=True, fade=None):
    L = math.hypot(x2 - x1, y2 - y1); a = math.atan2(y2 - y1, x2 - x1); pts = []
    for i in range(121):
        u = i / 120 * (L - 16); A = amp * (1 - (i / 120) * fade if fade else 1); v = A * math.sin(2 * math.pi * n * i / 120)
        pts.append((round(x1 + u * math.cos(a) - v * math.sin(a), 1), round(y1 + u * math.sin(a) + v * math.cos(a), 1)))
    return line(pts, w, f'stroke="{col}"') + (arrow(x2 - 20 * math.cos(a), y2 - 20 * math.sin(a), x2, y2, w, col) if head else '')
def die(x, y, n, s=64):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}[n]
    return rect(x - s / 2, y - s / 2, s, s, WHITE, 12) + ''.join(dot(x + a * s * .27, y + b * s * .27, s * .085) for a, b in P)
def spark(x, y, r=14, c=YEL): return poly([(round(x + (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 8), 1), round(y + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 8), 1)) for k in range(16)], c).replace('class="o"', f'stroke="{INK}" stroke-width="2"')
def sun(x, y, r=46): return ''.join(line([(x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a)), (x + (r + 24) * math.cos(a), y + (r + 24) * math.sin(a))], 5, f'stroke="{AMB}"') for a in (k * math.pi / 5 for k in range(10))) + circ(x, y, r, YEL)
def cloud(x, y, s=1): return ''.join(dot(x + a * s, y + b * s, c * s, '#aab4c6') for a, b, c in ((-34, 6, 24), (0, -8, 32), (34, 4, 26), (8, 12, 24)))
def steam(x, y): return ''.join(path(f'M{x+d},{y} q-14,-16 0,-32 q14,-16 0,-32', w=5, col='#9fb0c9') for d in (-22, 0, 22))
def tree(x, y, s=1, f=GREEN): return rect(x - 11 * s, y - 70 * s, 22 * s, 70 * s, BROWN, 3) + circ(x, y - 110 * s, 56 * s, f)
def earth(x, y, r): return circ(x, y, r, '#8fc1ea') + path(f'M{x-r*.6},{y-r*.45} q{r*.5},{-r*.3} {r*.7},{r*.1} q{r*.1},{r*.5} {-r*.3},{r*.6} q{-r*.5},{-r*.1} {-r*.4},{-r*.7} z', '#86c08a') + path(f'M{x+r*.25},{y+r*.2} q{r*.3},{-r*.1} {r*.4},{r*.1} q{-r*.1},{r*.4} {-r*.3},{r*.4} z', '#86c08a')
def crystal(x, y, s=1): return poly([(x - 34 * s, y), (x - 24 * s, y - 30 * s), (x - 4 * s, y - 40 * s), (x + 10 * s, y)], '#dfe36a') + poly([(x - 2 * s, y), (x + 8 * s, y - 26 * s), (x + 30 * s, y - 22 * s), (x + 38 * s, y)], '#c9cf4b')
def house(x, y, w, h): return rect(x, y, w, h, '#f6e3c4', 2) + poly([(x - 20, y), (x + w / 2, y - 80), (x + w + 20, y)], '#c8664a')
def kid(x, y, c='#4caf7a', s=1, skin='#a86f48', hair='#2b1b12'):
    return f'<g transform="translate({x} {y}) scale({s})">' + rect(-26, -46, 52, 64, c, 14) + line([(-12, 18), (-12, 62)], 11) + line([(12, 18), (12, 62)], 11) + circ(0, -72, 24, skin) + path('M-25,-76 Q-22,-104 4,-102 Q28,-98 25,-74 Q10,-90 -25,-76 Z', hair) + dot(-8, -70, 3) + dot(9, -70, 3) + path('M-7,-60 q7,6 14,0', w=3) + '</g>'
def banana(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-50,-20 Q-30,30 30,20 Q52,14 56,-10 Q36,6 10,0 Q-24,-8 -38,-28 Z', YEL) + '</g>'
def key(x, y, s=25): return prot(x, y, 15) + big(x + 24, y + 9, 'proton', s, INK, 'start') + neut(x + 150, y, 15) + big(x + 174, y + 9, 'neutron', s, INK, 'start')
U = lambda x, y, r=8: nuc(x, y, 92, 146, r, 4)

# ---------- the opening ----------
def drawer(x, y, w, shut=False):
    b = rect(x, y, w, 150, WOOD, 6) + rect(x + 16, y + 16, w - 32, 118, '#3a3350', 4)
    b += rect(x + 50, y + 92, w - 100, 20, INK, 2) + crystal(x + w * .36, y + 92, 1) + crystal(x + w * .64, y + 92, .8); return b
def plate(x, y, w=230, h=150): return rect(x, y, w, h, '#eef0f4', 4) + path(f'M{x+w*.2},{y+h*.62} l14,-44 l26,-10 l22,54 z', '#5a5d6b', 3, '#5a5d6b') + path(f'M{x+w*.56},{y+h*.68} l14,-34 l30,2 l12,32 z', '#5a5d6b', 3, '#5a5d6b')
b = drawer(50, 210, 320) + big(210, 170, 'in the dark drawer', 28) + big(210, 400, 'crystals on a plate', 26) + big(210, 432, 'wrapped in black paper', 26) + arrow(395, 285, 470, 285) + plate(500, 210) + big(615, 170, 'the same plate', 28) + big(615, 400, 'dark shapes, where', 26) + big(615, 432, 'the crystals had been', 26)
save('hook', 'A few days in a dark drawer', b, 'What came out of the crystals?')
b = U(260, 310, 9) + alpha(560, 250, 20) + arrow(430, 285, 510, 262, 6, AMB) + arrow(600, 238, 690, 212, 6, AMB) + big(260, 500, 'the nucleus of a uranium atom', 27) + big(600, 340, 'something flies out', 27)
save('summary', 'It does this all by itself', b, 'Nobody has heated it or hit it')
b = crystal(140, 360, 3) + dot(150, 300, 5) + dashed([(150, 300), (330, 170)]) + dashed([(150, 300), (330, 430)]) + f'<circle cx="420" cy="300" r="120" fill="#e9f0fb" stroke="{INK}" stroke-width="3" stroke-dasharray="6 7"/>' + dot(420, 300, 5, RED) + dashed([(420, 300), (600, 220)]) + dashed([(420, 300), (600, 380)]) + U(675, 300, 5) + big(140, 430, 'a crystal', 27) + big(420, 465, 'one of its atoms', 27) + big(675, 430, 'the nucleus', 27)
save('intro.0', 'Going closer and closer', b, 'Not to scale: the nucleus is much smaller than this')

# ---------- 0 the nucleus ----------
b = circ(400, 310, 215, '#d9c8a4') + circ(400, 310, 165, '#8cc084') + rect(385, 275, 30, 70, '#e0c58c', 2) + dot(400, 310, 5, RED) + ''.join(elec(400 + 190 * math.cos(a), 310 + 190 * math.sin(a), 8) for a in (.5, 1.9, 2.9, 4, 5.1, 5.9)) + line([(404, 306), (560, 190)], 3) + pan(520, 140, 250, 50) + big(645, 174, 'nucleus: a seed', 27) + pan(20, 440, 190, 76) + words(115, 470, ['electrons,', 'far outside'], 25) + line([(205, 445), (230, 404)], 3)
save('expl.0.0', 'If an atom were a cricket stadium', b, 'Nearly all the weight is in that one seed')
b = prot(130, 190, 46) + words(130, 275, ['proton', 'plus charge']) + neut(130, 380, 46) + words(130, 465, ['neutron', 'no charge']) + f'<circle cx="510" cy="310" r="195" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="7 9"/>' + nuc(510, 310, 6, 6, 23) + elec(648, 172, 17) + big(715, 128, 'electron', 27) + big(722, 162, 'minus', 27) + big(510, 445, 'nucleus', 28)
save('expl.0.1', 'What a nucleus is made of', b, 'Not to scale: electrons are much further out')
b = ''
for x, n, nm in ((140, 1, 'hydrogen'), (400, 6, 'carbon'), (660, 92, 'uranium')):
    b += pan(x - 120, 100, 240, 400) + big(x, 150, nm, 32) + (''.join(prot(x + a, 265 + c, r) for (a, c), r in ((q, 24 if n < 7 else 8) for q in spots(n, 45 if n < 7 else 15)))) + big(x, 420, str(n), 52, RED) + big(x, 465, 'proton' + 's' * (n > 1), 27)
save('expl.0.2', 'The number of protons gives the name', b, 'Only the protons are drawn here')
def two(y=270, r=30): return nuc(210, y, 6, 6, r) + nuc(590, y, 6, 8, r)
b = two() + big(210, 440, 'carbon-12', 34) + big(590, 440, 'carbon-14', 34) + big(210, 482, '6 red + 6 blue = 12', 27) + big(590, 482, '6 red + 8 blue = 14', 27) + key(270, 530)
save('expl.0.3', 'Two isotopes of carbon', b); save('term.6', 'Two isotopes of carbon', b)

# ---------- 1 why some last ----------
b = prot(290, 200, 42) + prot(510, 200, 42) + arrow(235, 200, 150, 200, 8, RED) + arrow(565, 200, 650, 200, 8, RED) + big(400, 125, 'plus and plus push apart', 29) + prot(363, 400, 42) + neut(437, 400, 42) + arrow(240, 400, 308, 400, 8, GREEN) + arrow(560, 400, 492, 400, 8, GREEN) + big(400, 320, 'touching: the strong force pulls', 29) + big(400, 500, 'It works between any two of them', 27)
save('expl.1.0', 'A push and a pull', b)
b = nuc(150, 300, 6, 6, 20) + big(150, 430, 'small nucleus', 28) + big(150, 466, 'everybody is close', 25) + U(500, 300, 9)
for a in (2.3, 2.75, 3.15, 3.6, 4.05): b += arrow(500 + 120 * math.cos(a), 300 + 120 * math.sin(a), 620, 300 + 22 * math.sin(a), 4, '#8c1d12', 14)
b += prot(655, 300, 19) + arrow(685, 300, 755, 300, 8, '#8c1d12') + big(500, 490, 'uranium: a proton at the edge', 27) + big(500, 524, 'is pushed from everywhere', 27)
save('expl.1.1', 'The push reaches right across', b)
b = ''
for side, n, f, x in (('protons', 6, prot, 230), ('neutrons', 8, neut, 570)):
    b += big(x, 535, side, 29)
    for k in range(5): y = 480 - k * 78; b += line([(x - 95, y), (x + 95, y)], 5)
    for k in range(n): b += f(x - 40 + 80 * (k % 2), 480 - (k // 2) * 78 - 25, 21)
b += f'<circle cx="190" cy="221" r="21" fill="#fff" stroke="{RED}" stroke-width="4" stroke-dasharray="6 6"/>' + path('M505,215 Q380,150 226,206', w=6, col=AMB) + arrow(250, 197, 222, 212, 6, AMB) + words(400, 110, ['a neutron becomes a proton', 'and gets a lower place'], 25) + arrow(60, 480, 60, 130, 5) + turn(big(35, 300, 'more energy', 25), 35, 300, -90)
b = b.replace('cy="221"', 'cy="221"')
save('expl.1.2', 'Places for protons and neutrons', b)

# ---------- 2 the drawer ----------
b = crystal(200, 190, 1.6) + crystal(310, 190, 1.3) + rect(90, 190, 330, 26, INK, 3) + rect(90, 250, 330, 34, '#dfe5ee', 3) + big(255, 345, 'pulled apart to show the layers', 23) + line([(430, 165), (500, 150)], 3) + big(510, 158, 'crystals with uranium', 26, INK, 'start') + line([(430, 205), (500, 212)], 3) + big(510, 220, 'thick black paper', 26, INK, 'start') + line([(430, 268), (500, 276)], 3) + big(510, 284, 'the plate (glass)', 26, INK, 'start') + plate(150, 385, 210, 130) + big(530, 445, 'the plate afterwards,', 27) + big(530, 480, 'with dark patches', 27)
save('expl.2.0', 'How the test was set up', b)
b = rect(440, 95, 300, 180, '#dfe7f0', 4) + cloud(530, 160, 1) + cloud(650, 190, .9) + line([(590, 95), (590, 275)], 6) + big(590, 312, 'cloudy for days', 26) + drawer(60, 330, 360) + big(240, 305, 'a dark drawer', 27) + arrow(435, 405, 500, 405) + plate(520, 335, 210, 140) + big(625, 515, 'dark all the same', 26)
save('expl.2.1', 'No sunlight this time', b)
b = ''
for k in range(15):
    x, y = 110 + (k % 5) * 110, 160 + (k // 5) * 130
    b += nuc(x, y, 9, 14, 5, k) if k != 8 else spark(x, y, 56) + nuc(x, y, 9, 14, 5, k)
b += arrow(480, 262, 640, 190, 7, AMB) + alpha(680, 172, 13) + big(690, 235, 'flies out', 27) + big(660, 420, 'these wait', 27)
save('expl.2.2', 'One of them is changing now', b, 'Each clump stands for one uranium nucleus')

# ---------- 3 Marie Curie ----------
b = line([(90, 440), (750, 440)], 5)
for x, h, l in ((160, 130, ['dry']), (300, 130, ['wet']), (440, 130, ['heated']), (640, 260, ['dry'])): b += rect(x - 42, 440 - h, 84, h, AMB if h < 200 else RED, 4) + words(x, 474, l, 27)
b += dashed([(90, 310), (750, 310)], GREY) + big(300, 520, '1 spoon of uranium powder', 27) + big(640, 520, '2 spoons', 27) + big(300, 270, 'the meter shows the same', 27) + big(640, 160, 'twice as much', 27)
save('expl.3.0', 'What the meter showed', b)
def ura(x, y): return circ(x, y, 34, '#c9cf4b') + big(x, y + 10, 'U', 28) + wavy(x, y - 36, x, y - 92, 2, 7, AMB, 4)
b = ''.join(ura(x, y) for x, y in ((110, 270), (200, 270), (290, 270), (155, 400), (245, 400))) + big(200, 500, 'pure uranium', 28)
b += ''.join(ura(x, y) + circ(x - 48, y + 12, 20, WHITE) + big(x - 48, y + 20, 'O', 22) + circ(x + 48, y + 12, 20, WHITE) + big(x + 48, y + 20, 'O', 22) for x, y in ((500, 270), (670, 270), (585, 400))) + big(585, 500, 'uranium joined with oxygen', 27) + line([(390, 130), (390, 510)], 3, f'stroke="{GREY}"') + big(400, 105, 'yellow: rays from each uranium atom', 26)
save('expl.3.1', 'New neighbours, same rays', b, 'So the rays come from inside each uranium atom')

# ---------- 4 alpha beta gamma ----------
b = U(210, 300, 9) + arrow(375, 300, 490, 300, 7, AMB) + alpha(560, 300, 32) + big(560, 420, 'alpha particle', 31) + big(560, 458, '2 protons, 2 neutrons', 26) + big(210, 500, 'uranium-238', 28)
save('expl.4.0', 'Alpha: four pieces fly out together', b)
b = neut(130, 290, 52) + big(130, 395, 'neutron', 29) + arrow(210, 290, 300, 290, 7) + prot(390, 290, 52) + big(390, 395, 'proton', 29) + arrow(470, 250, 600, 175, 7, AMB) + elec(640, 153, 22) + big(640, 225, 'electron', 29) + big(640, 260, 'this is the beta particle', 25) + big(400, 490, 'A neutrino, a tiny particle with no charge, flies out too.', 23)
save('expl.4.1', 'Beta: a neutron turns into a proton', b)
b = poly([(40, 250), (95, 205), (150, 235), (160, 360), (95, 400), (35, 350)], '#8b8f9c') + words(98, 440, ['radioactive', 'rock'], 24) + rect(300, 110, 12, 380, WHITE, 2) + rect(470, 110, 26, 380, '#cdd6e2', 2) + rect(620, 110, 130, 380, '#70788a', 4) + big(306, 525, 'paper', 26) + big(483, 525, 'aluminium', 26) + big(685, 525, 'thick lead', 26)
b += arrow(170, 180, 272, 180, 7, RED) + alpha(278, 180, 9) + big(215, 155, 'alpha', 27) + arrow(170, 300, 455, 300, 6, INK) + elec(456, 300, 10) + big(225, 275, 'beta', 27) + wavy(170, 420, 618, 420, 11, 13, AMB, 6, False) + wavy(618, 420, 748, 420, 3.2, 13, YEL, 5, False, .9) + big(228, 392, 'gamma', 27)
save('expl.4.2', 'What stops them?', b); save('term.13', 'Gamma ray', rect(560, 110, 180, 380, '#70788a', 4) + path('M250,500 v-120 q-60,-40 -70,-90 q16,-14 46,26 v-130 q16,-18 32,0 v90 v-120 q16,-18 32,0 v120 v-104 q16,-18 32,0 v112 v-70 q16,-16 30,0 v150 q0,60 -30,90 v46 z', '#c98f66') + wavy(40, 330, 560, 330, 12, 15, AMB, 7, False) + wavy(560, 330, 738, 330, 4, 15, YEL, 6, False, .9) + big(650, 530, 'thick lead', 28), 'Through your hand, and weaker in lead')
b = pan(40, 95, 720, 200) + big(160, 150, 'alpha', 32, RED) + big(185, 225, '92 − 2 = 90', 40) + big(560, 150, 'uranium becomes thorium', 29) + words(560, 205, ['two protons have left', 'with the alpha particle'], 26) + pan(40, 320, 720, 200) + big(160, 375, 'beta', 32, BLUE) + big(185, 450, '90 + 1 = 91', 40) + big(560, 375, 'thorium becomes protactinium', 24) + words(560, 430, ['one neutron has turned', 'into a proton'], 26)
save('expl.4.3', 'Count the protons again', b, 'A new number of protons means a new element')

# ---------- 5 from uranium to lead ----------
b = ''
for x, h, a, c in ((130, 'uranium-238', '92 protons', '238 pieces'), (400, 'alpha', '2 protons', '4 pieces'), (670, 'thorium-234', '90 protons', '234 pieces')): b += pan(x - 115, 340, 230, 160) + big(x, 382, h, 29) + big(x, 428, a, 27, RED) + big(x, 470, c, 27)
b += U(130, 215, 6) + alpha(400, 215, 22) + nuc(670, 215, 90, 144, 6, 5) + big(265, 430, '−', 50) + big(535, 430, '=', 50)
save('expl.5.0', 'The first step, in numbers', b, 'Pieces means protons and neutrons together')
SEQ = [('U', 238, 92), ('Th', 234, 90), ('Pa', 234, 91), ('U', 234, 92), ('Th', 230, 90), ('Ra', 226, 88), ('Rn', 222, 86), ('Po', 218, 84), ('Pb', 214, 82), ('Bi', 214, 83), ('Po', 214, 84), ('Pb', 210, 82), ('Bi', 210, 83), ('Po', 210, 84), ('Pb', 206, 82)]
b = arrow(60, 100, 60, 540, 4) + line([(60, 100), (60, 540)], 4); y = 120; xs = 112
for k, (e, m, p) in enumerate(SEQ):
    x = xs + k * 45; yy = 120 + (238 - m) * 12.2
    al = k and SEQ[k - 1][1] != m
    if al: b += line([(x - 45 + 14, py + 14), (x - 12, yy - 16)], 4, f'stroke="{RED}"')
    b += circ(x, yy, 21, '#bfe0c4' if k in (0, 14) else '#f7c4ba' if al else '#bcd3f2') + big(x, yy + 8, e, 23); py = yy
b += ''.join(big(30, 128 + (238 - m) * 12.2, str(m), 23) for m in (238, 230, 222, 214, 206)) + circ(430, 130, 17, '#f7c4ba') + big(460, 139, 'after an alpha: 4 fewer', 25, INK, 'start') + circ(430, 180, 17, '#bcd3f2') + big(460, 189, 'after a beta: the same', 25, INK, 'start') + big(145, 128, 'uranium-238', 25, INK, 'start') + big(600, 550, 'lead-206, it stays', 26)
save('expl.5.1', '14 steps from uranium to lead', b)

# ---------- 6 half-life ----------
b = heap(50, 170, 64, 8, 20) + arrow(232, 250, 285, 250) + heap(315, 170, 32, 8, 20, d=22) + arrow(510, 250, 560, 250) + heap(590, 170, 16, 4, 20) + arrow(695, 250, 735, 250) 
b = heap(45, 190, 64, 8, 19, d=23) + arrow(232, 250, 268, 250) + heap(292, 190, 32, 6, 19, d=23) + arrow(430, 250, 466, 250) + heap(492, 190, 16, 4, 19, d=23) + arrow(584, 250, 620, 250) + heap(650, 190, 8, 4, 19, d=23)
b += ''.join(big(x, 420, t, 32) + big(x, 460, u, 24) for x, t, u in ((125, '64', 'at the start'), (350, 'about 32', 'after 1 shake'), (527, 'about 16', '2 shakes'), (690, 'about 8', '3 shakes')))
save('expl.6.0', 'Take the crosses away each time', b, 'A different number goes each time, but always about half')
b = line([(70, 460), (760, 460)], 5)
for k, (t, u) in enumerate((('all', 'start'), ('a half', 'after 1'), ('a quarter', 'after 2'), ('an eighth', 'after 3'))): h = 320 / 2 ** k; x = 150 + k * 170; b += f'<rect x="{x-50}" y="140" width="100" height="320" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="7 7"/>' + rect(x - 50, 460 - h, 100, h, AMB, 3) + big(x, 125, t, 29) + big(x, 498, u, 27)
save('expl.6.1', 'How much is left?', b, 'after 1, 2 and 3 half-lives'); save('term.15', 'Half-life', b, 'after 1, 2 and 3 half-lives')
b = ''
for y, n, t, c in ((110, 'technetium-99m', '6 hours', 'for pictures in hospitals'), (255, 'carbon-14', '5,730 years', 'in all living things'), (400, 'uranium-238', 'about 450 crore years', 'in rocks')): b += pan(40, y, 720, 125) + big(65, y + 52, n, 32, INK, 'start') + big(65, y + 95, c, 25, TEAL, 'start') + big(735, y + 75, t, 36, RED, 'end')
save('expl.6.2', 'Three half-lives', b, 'Half of them have changed after this time')
b = U(200, 290, 9) + U(600, 290, 9) + big(400, 320, '?', 100, TEAL) + big(200, 480, 'in the next minute?', 28) + big(600, 480, 'after 500 crore years?', 28)
save('expl.6.3', 'Exactly alike', b, 'Nobody can tell which one will change first')

# ---------- 7 chance ----------
b = path('M70,470 h120 q20,0 24,-40 l26,-250 q10,-50 40,0 l26,210 q6,40 40,40 h108 q34,0 40,-40 l26,-210 q30,-50 40,0 l26,250 q4,40 24,40 h120', w=8, col='#8b8f9c') + alpha(400, 395, 20) + big(400, 345, 'alpha particle', 26) + f'<g opacity=".4">{alpha(675, 435, 20)}</g>' + words(725, 330, ['suddenly', 'outside'], 26) + dashed([(440, 400), (630, 425)], AMB, 5) + words(95, 300, ['the wall:', 'strong', 'force'], 26) + big(400, 510, 'inside the nucleus', 26)
save('expl.7.0', 'How does it get out?', b, 'It can\'t climb the wall, but there\'s a tiny chance')
R = random.Random(11); xs = sorted(R.uniform(80, 730) for _ in range(19)); b = line([(60, 300), (750, 300)], 5) + ''.join(line([(x, 240), (x, 300)], 6, f'stroke="{RED}"') for x in xs) + arrow(690, 380, 750, 380) + big(620, 389, 'time', 27) + big(400, 180, 'click, click-click ... click', 32)
save('expl.7.1', 'Clicks of a Geiger counter', b, 'Each red line is a nucleus that has changed')

# ---------- 8 neutrino ----------
b = ''
for k, f in enumerate((.35, .72, .5)): y = 130 + k * 120; b += rect(250, y, 460, 74, '#f3e3b8', 4) + rect(250, y, 460 * f, 74, AMB, 4) + big(125, y + 46, f'electron {k+1}', 28) + big(250 + 460 * (f + 1) / 2, y + 47, '?', 34)
save('expl.8.0', 'Each one should have the whole bar', b + big(480, 510, 'dark: the energy the electron has', 27), 'Where is the rest?')
b = neut(150, 300, 48) + big(150, 400, 'neutron', 28) + arrow(225, 300, 305, 300, 7) + prot(385, 300, 48) + big(385, 400, 'proton', 28) + arrow(455, 260, 580, 190, 7, AMB) + elec(615, 170, 20) + big(660, 125, 'electron', 28) + dashed([(455, 340), (610, 425)], INK, 5) + f'<circle cx="632" cy="437" r="11" fill="{WHITE}" stroke="{INK}" stroke-width="3" stroke-dasharray="4 4"/>' + big(640, 490, 'neutrino', 28)
save('expl.8.1', 'Two things fly out, not one', b, 'Together they always have the same energy')
def thru(t):
    b = sun(90, 130, 44) + earth(440, 310, 150) + dashed([(150, 165), (760, 480)], AMB, 6) + arrow(735, 467, 765, 483, 6, AMB) + big(190, 110, 'the Sun', 27, INK, 'start') + big(700, 395, 'neutrino', 28); return b
save('expl.8.2', 'Right through the Earth', thru(0), 'It comes out on the other side'); save('term.17', 'Neutrino', thru(0), 'Almost nothing stops it')

# ---------- 9 background ----------
def home(labels=True):
    b = rect(0, 460, 800, 80, '#b08a5e', 0) + house(190, 220, 420, 240) + rect(200, 230, 46, 220, '#c8664a', 2) + ''.join(line([(200, 230 + k * 37), (246, 230 + k * 37)], 3) for k in range(1, 6)) + rect(420, 380, 170, 26, '#8b8f9c', 3) + rect(435, 406, 14, 54, '#8b8f9c', 2) + rect(562, 406, 14, 54, '#8b8f9c', 2) + banana(500, 360, .8) + kid(335, 398, '#e07a3f')
    for x, y in ((75, 495), (700, 500), (223, 300), (460, 393), (515, 364), (335, 375), (390, 495)): b += spark(x, y, 13)
    for x in (90, 170, 660): b += arrow(x + 30, 100, x, 190, 5, '#5b48b8')
    if labels: b += words(600, 110, ['cosmic rays', ], 26) + big(80, 280, 'bricks', 26) + line([(130, 274), (208, 292)], 3) + words(703, 290, ['a banana', ], 26) + line([(645, 285), (535, 350)], 3) + words(705, 380, ['stone', 'counter'], 25) + line([(655, 385), (595, 392)], 3) + big(80, 400, 'you', 27) + line([(108, 392), (305, 370)], 3) + big(560, 530, 'soil and rock', 26, WHITE) + arrow(140, 470, 140, 425, 5, '#3c7a57') + big(190, 530, 'radon gas', 25, WHITE)
    return b
save('expl.9.0', 'Where it comes from', home(), 'Each yellow spark: nuclei are changing here')
save('term.19', 'Background radiation', home(), 'A little, everywhere, all the time')
b = ''.join(f'<circle cx="{160+k%100*4.84:.1f}" cy="{92+k//100*4.5:.1f}" r="1.6" fill="#8fa3c9"/>' for k in range(10000)) + dot(160 + 62 * 4.84, 92 + 40 * 4.5, 7, RED) + line([(468, 270), (670, 230)], 3) + words(722, 215, ['potassium', '-40'], 25)
save('expl.9.1', 'One in 10,000 potassium atoms', b, 'All the small dots are ordinary potassium')
b = line([(120, 480), (700, 480)], 5) + rect(190, 130, 130, 350, GREEN, 4) + rect(480, 465.4, 130, 14.6, RED, 2) + big(255, 112, '2.4', 34) + big(545, 445, '0.1', 34) + words(255, 515, ['from nature in a year'], 27) + words(560, 515, ['one chest X-ray'], 27)
save('expl.9.2', 'Two doses, in millisieverts', b)

# ---------- 10 cells ----------
b = circ(330, 310, 120, '#e3ecfb') + dot(330, 310, 10, RED) + elec(330, 190, 13) + elec(226, 370, 13) + wavy(40, 180, 415, 232, 9, 11, AMB) + f'<circle cx="434" cy="250" r="13" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="4 4"/>' + arrow(455, 262, 600, 330, 6, INK) + elec(628, 343, 15) + big(120, 140, 'a ray', 28) + big(640, 400, 'this electron', 27) + big(640, 434, 'is knocked out', 27) + big(330, 470, 'an atom', 28)
save('expl.10.0', 'An atom loses an electron', b, 'What is left is an ion'); save('term.22', 'Ionising radiation', b, 'It can knock electrons out of atoms')
def dna(y, n=13, brk=None):
    b = ''
    for k in range(n):
        x = 70 + k * 55; b += line([(x, y), (x, y + 110)], 5, f'stroke="{GREY}"')
        for dy, c in ((0, '#6d8fd0'), (110, '#d08a6d')):
            if not (k == brk and dy == 0): b += rect(x - 24, y + dy - 13, 44, 26, c, 5)
    return b
b = dna(260, 13, 6) + wavy(330, 110, 398, 235, 4, 10, AMB) + big(260, 130, 'a ray', 28) + big(560, 225, 'broken here', 28, RED) + line([(480, 228), (418, 255)], 3) + big(400, 440, 'the other side is still whole, so the cell', 27) + big(400, 474, 'can see what was there and repair it', 27)
save('expl.10.1', 'One side of the DNA is broken', b)
b = ''
R = random.Random(5)
for x, t, n in ((205, 'a few breaks', 7), (595, 'very many at once', 60)):
    b += circ(x, 300, 150, '#dff0dc') + big(x, 125, t, 30)
    for k in range(n): a, d = R.uniform(0, 6.28), 122 * math.sqrt(R.random()); px, py = x + d * math.cos(a), 300 + d * math.sin(a); ok = n < 10 or k % 9 == 0; b += line([(px - 8, py - 8), (px + 8, py + 8)], 5, f'stroke="{GREEN if ok else RED}"') + line([(px - 8, py + 8), (px + 8, py - 8)], 5, f'stroke="{GREEN if ok else RED}"')
b += big(205, 495, 'all repaired', 28, GREEN) + big(595, 495, 'the cell can\'t keep up', 28, RED)
save('expl.10.2', 'It depends on how much comes', b, 'green: repaired, red: still broken')
def trefoil(x, y, r, c=INK):
    b = ''
    for k in range(3):
        a0, a1 = math.radians(-90 + 120 * k + 30 + 30), math.radians(-90 + 120 * k + 90 + 30); pt = lambda q, a: f'{x+q*math.cos(a):.1f},{y+q*math.sin(a):.1f}'
        b += f'<path d="M{pt(r*.3,a0)} L{pt(r,a0)} A{r},{r} 0 0 1 {pt(r,a1)} L{pt(r*.3,a1)} A{r*.3},{r*.3} 0 0 0 {pt(r*.3,a0)} Z" fill="{c}"/>'
    return b + dot(x, y, r * .2, c)
b = poly([(400, 95), (620, 455), (180, 455)], YEL) + trefoil(400, 335, 92) + big(400, 510, 'Radiation here. Stay away.', 34, RED)
save('expl.10.3', 'The sign that warns you', b, 'Don\'t touch, don\'t go in, tell a grown-up')

# ---------- 11 small doses ----------
b = line([(110, 110), (110, 490), (750, 490)], 5) + big(430, 535, 'more dose', 28) + turn(big(60, 300, 'more harm', 28), 60, 300, -90) + line([(360, 350), (720, 125)], 6) + ''.join(dot(x, y, 10, RED) for x, y in ((390, 322), (460, 300), (530, 235), (600, 212), (670, 150)))
b += dashed([(360, 350), (110, 490)], BLUE, 6) + dashed([(360, 350), (250, 488), (110, 488)], GREEN, 6) + path('M360,350 Q270,470 210,512 Q150,528 112,492', w=6, col='#8a3fd1', extra='stroke-dasharray="8 7"') + big(590, 330, 'measured', 27, RED) + line([(560, 305), (535, 248)], 3) + big(240, 330, '3 guesses', 28) + line([(240, 342), (235, 405)], 3)
save('expl.11.0', 'What happens near zero?', b)

# ---------- 12 dating ----------
b = tree(200, 430, 1.5) + ''.join(arrow(x, y, x2, y2, 5, TEAL) + dot(x, y, 8, TEAL) for x, y, x2, y2 in ((50, 130, 105, 190), (190, 90, 195, 150), (350, 130, 290, 190))) + big(200, 475, 'alive: new carbon-14', 27) + big(200, 509, 'comes in all the time', 27) + line([(400, 110), (400, 515)], 3, f'stroke="{GREY}"') + poly([(520, 390), (545, 320), (620, 300), (690, 335), (680, 400), (600, 420)], '#3a3a44') + ''.join(dot(x, y, 7, TEAL) for x, y in ((565, 360), (610, 340), (640, 380))) + big(600, 475, 'charcoal: nothing new,', 27) + big(600, 509, 'it only gets less', 27)
save('expl.12.0', 'Where the carbon-14 comes from', b, 'The green dots are carbon-14')
b = line([(70, 440), (760, 440)], 5)
for x, h, t, u in ((170, 280, 'living tree', 'now'), (410, 140, 'half left', '5,730 years'), (650, 70, 'a quarter left', '11,460 years')): b += rect(x - 60, 440 - h, 120, h, TEAL, 4) + big(x, 440 - h - 18, t, 28) + big(x, 480, u, 29)
save('expl.12.1', 'How old is the wood?', b, 'How much carbon-14 is left tells you the age')

# ---------- 13 heat of the Earth ----------
b = circ(400, 300, 185, '#f2a65a') + path('M400,115 A185,185 0 0 1 400,485 Z', RED) + words(305, 290, ['left over from', 'when it was', 'made'], 24) + words(495, 290, ['made by', 'changing', 'nuclei'], 24, WHITE) + arrow(200, 180, 130, 130, 6, AMB) + arrow(600, 180, 670, 130, 6, AMB)
save('expl.13.0', 'Two kinds of heat', b, 'About half of the heat that comes out is from nuclei')
b = f'<clipPath id="c"><rect x="0" y="70" width="800" height="465"/></clipPath><g clip-path="url(#c)">' + circ(400, 760, 560, '#e07a3f') + circ(400, 760, 340, '#ffd27a') + '</g>'
b += poly([(180, 262), (215, 175), (240, 205), (270, 165), (310, 226)], '#8b8f9c') + poly([(520, 222), (566, 130), (590, 130), (640, 255)], BROWN) + path('M572,130 q-10,-30 6,-50 M584,130 q12,-26 22,-36', w=8, col=RED) + ''.join(spark(x, y, 13) for x, y in ((130, 380), (230, 320), (330, 280), (470, 275), (600, 320), (690, 390), (170, 460), (640, 440), (400, 380))) + path('M300,410 q-70,-70 30,-100 q40,0 50,40', w=6) + arrow(378, 335, 382, 356, 6) + path('M500,410 q70,-70 -30,-100 q-40,0 -50,40', w=6) + arrow(422, 335, 418, 356, 6) + big(190, 145, 'mountains', 26) + big(700, 130, 'volcano', 26) + big(400, 500, 'even hotter further in', 27)
save('expl.13.1', 'Slow, hot rock inside the Earth', b, 'Sparks: changing nuclei. Arrows: rock that moves')

# ---------- 14 mass and energy ----------
def bars(t1, t2, gap, t3):
    return rect(70, 160, 600, 70, RED, 4) + big(370, 205, t1, 28, WHITE) + rect(70, 290, 600 - gap, 70, BLUE, 4) + big(70 + (600 - gap) / 2, 335, t2, 28, WHITE) + f'<rect x="{670-gap}" y="290" width="{gap}" height="70" fill="{YEL}" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' + arrow(670 - gap / 2, 372, 670 - gap / 2, 425, 6, AMB) + spark(670 - gap / 2, 460, 34) + big(630 - gap / 2, 470, t3, 29, INK, 'end')
save('expl.14.0', 'Weigh it before and after', bars('the nucleus before', 'all the pieces after', 44, 'missing mass becomes energy'), 'The missing part is drawn much too big')
b = path('M140,330 v-110 q0,-34 34,-34 q34,0 34,34 v140 q0,50 -46,50 q-46,0 -46,-50 v-110', w=9, col='#70788a') + big(160, 465, '1 gram of mass', 29) + big(330, 320, '=', 60) + ''.join(rect(400 + k * 92, 250, 82, 70, '#5b6070', 4) + path(f'M{404+k*92},250 q37,-44 74,0 z', '#26262e') + circ(418 + k * 92, 328, 13, GREY) + circ(464 + k * 92, 328, 13, GREY) for k in range(4)) + line([(380, 345), (780, 345)], 5) + big(580, 400, '... and more wagons', 26) + big(585, 465, '3,000 tonnes of coal', 29)
save('expl.14.1', 'The same energy from both', b, 'A paper clip weighs about 1 gram')

# ---------- 15 fission ----------
b = pan(50, 110, 700, 105) + big(400, 178, 'uranium: 92 protons', 36) + arrow(300, 225, 250, 285) + arrow(500, 225, 560, 285) + pan(50, 300, 400, 130, '#d9efe6') + big(250, 360, 'barium', 32) + big(250, 404, '56 protons', 32, RED) + pan(470, 300, 280, 130, '#fff1bf') + big(610, 360, '?', 46) + big(610, 408, '36 protons', 30, RED) + big(400, 500, '56 + 36 = 92', 38)
save('expl.15.0', 'Where are the other 36?', b)
def four(y):
    c = '#a9c8ee'; b = neut(36, y, 11) + arrow(52, y, 78, y, 5) + circ(150, y, 62, c) + arrow(222, y, 250, y, 5) + f'<ellipse class="o" cx="342" cy="{y}" rx="82" ry="48" fill="{c}"/>' + arrow(434, y, 460, y, 5)
    b += path(f'M470,{y} q0,-46 42,-46 q26,0 40,30 q14,-26 36,-26 q36,0 36,42 q0,42 -36,42 q-22,0 -36,-26 q-14,30 -40,30 q-42,0 -42,-46 z', c) + arrow(632, y, 656, y, 5) + circ(712, y - 62, 44, c) + circ(716, y + 66, 38, c) + ''.join(neut(a, q, 10) for a, q in ((772, y - 14), (780, y + 14), (752, y + 8)))
    return b
b = four(270) + ''.join(big(x, 420, t, 25) for x, t in ((130, 'a neutron'), (342, 'the drop'), (547, 'thin in'), (712, 'two pieces,'))) + ''.join(big(x, 452, t, 25) for x, t in ((130, 'goes in'), (342, 'gets long'), (547, 'the middle'), (706, '3 neutrons')))
save('expl.15.1', 'The nucleus like a drop of water', b, 'The small blue balls are single neutrons'); save('term.29', 'Fission', b, 'One nucleus breaks into two')
save('expl.15.2', 'Together the pieces are lighter', bars('nucleus and neutron before', 'two pieces and neutrons', 40, 'this part becomes energy'), 'Really only about one part in a thousand is missing')

# ---------- 16 chain reaction, reactor ----------
def un(x, y, r=20): return circ(x, y, r, '#c9cf4b')
b = ''; P = {0: [320], 1: [210, 430], 2: [150, 270, 370, 490], 3: [120, 180, 240, 300, 340, 400, 460, 520]}; X = (110, 290, 470, 650)
for k in range(3):
    for i, y in enumerate(P[k]):
        for j in (0, 1): y2 = P[k + 1][2 * i + j]; b += arrow(X[k] + 24, y, X[k + 1] - 28, y2, 3, INK, 13) + neut((X[k] + X[k + 1]) / 2, (y + y2) / 2, 9)
for k in P: b += ''.join(un(X[k], y, 22 if k < 3 else 17) for y in P[k])
b += ''.join(big(x, 90, t, 29, RED) for x, t in zip(X, ('1', '2', '4', '8'))) + big(110, 400, 'one split', 25)
save('expl.16.0', 'If two neutrons hit each time', b, 'yellow: uranium nucleus, blue: neutron'); save('term.30', 'Chain reaction', b, 'yellow: uranium nucleus, blue: neutron')
b = ''
for k in range(4):
    x = 110 + k * 190; b += un(x, 300, 30)
    if k < 3: b += arrow(x + 34, 300, x + 152, 300, 5) + neut(x + 92, 300, 11) + arrow(x + 24, 278, x + 80, 205, 4) + neut(x + 62, 228, 10) + arrow(x + 24, 322, x + 80, 395, 4) + neut(x + 62, 372, 10) + rect(x + 74, 110, 34, 92, '#70788a', 4) + rect(x + 74, 398, 34, 92, '#70788a', 4)
b += ''.join(big(110 + k * 190, 360, '1', 30, RED) for k in range(4)) + line([(620, 150), (590, 150)], 3) + words(700, 145, ['a control rod', 'swallows it'], 25)
save('expl.16.1', 'One split, and then just one more', b, 'The number stays the same, so the heat is steady')
b = rect(30, 190, 210, 250, '#8b8f9c', 10) + rect(48, 250, 174, 172, '#8fc1ea', 4) + ''.join(rect(x, 290, 16, 120, '#c9cf4b', 2) for x in (74, 126, 178)) + ''.join(rect(x, 160, 14, 190, '#4b5162', 2) for x in (101, 153)) + path('M222,265 h110 v40', w=14, col='#cfdcec') + steam(300, 250) + ''.join(turn(rect(345, 255, 16, 130, '#70788a', 4), 353, 320, a) for a in (0, 45, 90, 135)) + circ(353, 320, 18, WHITE) + rect(371, 312, 110, 16, '#4b5162', 2) + rect(480, 260, 130, 120, GREEN, 8) + line([(610, 320), (690, 320), (690, 270)], 5) + circ(690, 235, 36, YEL) + rect(676, 268, 28, 20, GREY, 3)
b += big(135, 475, 'reactor', 28) + big(353, 475, 'turbine', 28) + big(545, 475, 'generator', 28) + big(690, 400, 'lamp', 28) + big(330, 160, 'steam', 28) + line([(108, 158), (108, 128)], 3) + big(120, 120, 'control rods', 25) + line([(186, 405), (230, 510)], 3) + big(260, 535, 'uranium, in hot water', 25)
save('expl.16.2', 'From split nuclei to a lamp', b, 'Simplified: many reactors have a second loop of water')

# ---------- 17 Oklo ----------
b = ''
for x, n, t in ((205, 30, 'back then'), (595, 7, 'today')):
    R = random.Random(n); red = set(R.sample(range(1000), n)); b += big(x, 115, t, 31) + ''.join(f'<circle cx="{x-155+k%40*8:.0f}" cy="{150+k//40*12}" r="{4.4 if k in red else 3}" fill="{RED if k in red else "#a9b4cc"}"/>' for k in range(1000)) + big(x, 500, f'{n} in 1,000', 32, RED)
save('expl.17.0', 'How much uranium-235 there was', b, 'Each dot is a uranium atom, the red ones are uranium-235')
b = ''
for x, y, t in ((400, 145, ['water runs in']), (640, 310, ['the chain', 'starts']), (400, 480, ['it gets hot and the', 'water boils away']), (160, 310, ['the chain stops', 'and it cools'])): b += pan(x - 130, y - 48, 260, 92) + words(x, y + (8 if len(t) == 1 else -8), t, 26)
b += arrow(540, 165, 620, 245) + arrow(620, 365, 545, 430) + arrow(260, 440, 180, 370) + arrow(180, 245, 258, 175)
save('expl.17.1', 'On and off by itself', b, 'About half an hour on, two and a half hours off')

# ---------- 18 bombs, accidents, waste ----------
b = line([(60, 260), (740, 260)], 6) + rect(60, 220, 68, 80, GREEN, 3) + rect(128, 220, 612, 80, '#c98a8a', 3) + words(100, 360, ['people', 'have been', 'writing:', 'about 5,000', 'years'], 24) + words(470, 360, ['used fuel has to be kept safe:', 'tens of thousands of years'], 29)
save('expl.18.0', 'A very long time', b, 'Both bars are drawn to the same scale')
b = ''
for x, h, c, L in ((210, 'for it', '#d9efe6', ['no smoke', 'works day and night', 'needs little land', 'far fewer deaths', 'than coal']), (590, 'against it', '#f8ded7', ['waste for thousands', 'of generations', 'accidents are rare,', 'but very bad', 'costs a lot'])): b += pan(x - 175, 95, 350, 420, c) + big(x, 150, h, 34) + words(x, 215, L, 28, gap=1.9)
save('expl.18.1', 'What people say', b, 'How would you weigh it?')

# ---------- 19 fusion ----------
b = pan(40, 90, 720, 205) + big(160, 130, 'slow', 30) + prot(320, 200, 30) + prot(480, 200, 30) + arrow(282, 200, 215, 200, 7, RED) + arrow(518, 200, 585, 200, 7, RED) + big(400, 275, 'they push each other away', 27) + pan(40, 315, 720, 205) + big(160, 355, 'very fast', 30) + prot(374, 420, 30) + prot(428, 420, 30) + ''.join(line([(x, 420 + d), (x + 70, 420 + d)], 4, f'stroke="{GREY}"') for x in (255, 475) for d in (-16, 0, 16)) + big(400, 500, 'so close that the strong force pulls', 27)
save('expl.19.0', 'How two protons can get together', b)
b = ''.join(prot(x, y, 34) for x, y in ((120, 220), (230, 190), (110, 340), (230, 330))) + arrow(300, 270, 450, 270, 9, AMB) + alpha(580, 270, 36) + big(170, 440, '4 protons', 32) + big(170, 478, '(hydrogen nuclei)', 26) + big(580, 440, '1 helium nucleus', 32) + big(580, 478, '2 protons, 2 neutrons', 26) + big(375, 230, 'in several steps', 24)
save('expl.19.1', 'Hydrogen becomes helium', b, 'Two of the protons have turned into neutrons'); save('term.35', 'Fusion', b, 'Light nuclei join, and energy comes out')
save('expl.19.2', 'The helium is a little lighter', bars('4 protons: 1,000 parts', '1 helium: 993 parts', 40, '7 parts become light and heat'), 'The missing part is drawn too big')

# ---------- 20 fusion on Earth ----------
b = f'<ellipse class="o" cx="400" cy="310" rx="300" ry="170" fill="#8b8f9c"/><ellipse class="o" cx="400" cy="310" rx="268" ry="146" fill="#26262e"/><ellipse cx="400" cy="310" rx="205" ry="100" fill="none" stroke="#ff7fc8" stroke-width="44"/><ellipse class="o" cx="400" cy="310" rx="140" ry="56" fill="#8b8f9c"/>' + ''.join(turn(rect(400 + 300 * math.cos(a) - 17, 310 + 170 * math.sin(a) - 34, 34, 68, BLUE, 5), 400 + 300 * math.cos(a), 310 + 170 * math.sin(a), math.degrees(a) + 90) for a in (k * math.pi / 5 for k in range(10)))
b += big(400, 318, 'seen from above', 23, WHITE) + big(110, 110, 'magnets (blue)', 26) + line([(130, 122), (160, 190)], 3) + big(660, 110, 'plasma (pink)', 26) + line([(650, 122), (560, 240)], 3)
save('expl.20.0', 'A ring of plasma', b, 'The dark gap keeps it away from the wall')
b = line([(70, 470), (760, 470)], 5) + rect(120, 466, 110, 4, AMB, 0) + rect(340, 464, 110, 6, GREEN, 0) + rect(580, 110, 120, 360, RED, 4) + big(175, 440, '2', 34) + big(395, 440, '3', 34) + big(560, 160, 'about 300', 32, INK, 'end') + words(175, 505, ['laser light in'], 25) + words(395, 505, ['energy out'], 25) + words(640, 505, ['electricity used'], 25)
save('expl.20.1', 'The test in December 2022', b, 'Measured in megajoules, a unit of energy')

# ---------- 21 heavy elements ----------
b = path('M70,150 Q150,440 330,455 Q560,450 740,330', w=8, col=INK) + circ(95, 205, 18, RED) + circ(330, 437, 28, GREY) + circ(700, 330, 34, '#c9cf4b') + arrow(130, 260, 190, 365, 6, AMB) + arrow(655, 345, 560, 398, 6, AMB) + big(200, 160, 'hydrogen', 28) + words(300, 255, ['joining', 'gives energy'], 26) + big(330, 515, 'iron', 30) + big(690, 275, 'uranium', 28) + words(545, 300, ['splitting', 'gives energy'], 26)
save('expl.21.0', 'Downhill to iron', b, 'Nuclei at the bottom hold together best')
b = rect(20, 85, 760, 430, NIGHT, 14) + f'<ellipse cx="175" cy="290" rx="95" ry="60" fill="none" stroke="#8fa3c9" stroke-width="3" stroke-dasharray="6 7"/>' + circ(85, 275, 24, '#cfe3ff') + circ(265, 305, 24, '#cfe3ff') + arrow(320, 290, 385, 290, 6, WHITE) + spark(520, 290, 74) + ''.join(arrow(520 + 85 * math.cos(a), 290 + 85 * math.sin(a), 520 + 130 * math.cos(a), 290 + 130 * math.sin(a), 4, WHITE, 12) for a in (-2.2, -1.2, -.2, .8, 1.9)) + big(175, 420, 'two dead stars', 27, WHITE) + big(700, 170, 'gold', 29, YEL) + big(690, 410, 'uranium', 29, '#dfe36a') + big(520, 470, 'they crash', 27, WHITE)
save('expl.21.1', 'Where gold and uranium are made', b)

# ---------- 22 at work ----------
b = rect(120, 410, 420, 24, '#8b8f9c', 4) + rect(160, 434, 16, 70, '#8b8f9c', 2) + rect(490, 434, 16, 70, '#8b8f9c', 2) + circ(165, 380, 28, '#c98f66') + rect(195, 358, 310, 48, '#7fb6d6', 20) + ''.join(wavy(x, 355, x2, 205, 4, 8, AMB, 5) for x, x2 in ((280, 260), (340, 340), (400, 420))) + rect(210, 130, 260, 66, '#4b5162', 8) + big(340, 173, 'camera', 28, WHITE) + spark(340, 380, 12) + rect(590, 130, 170, 290, NIGHT, 6) + circ(675, 180, 20, '#dfe6f2') + line([(675, 205), (675, 300)], 8, 'stroke="#dfe6f2"') + ''.join(line([(645, y), (705, y)], 5, 'stroke="#dfe6f2"') for y in (225, 245, 265)) + line([(675, 300), (652, 390)], 7, 'stroke="#dfe6f2"') + line([(675, 300), (698, 390)], 7, 'stroke="#dfe6f2"') + dot(660, 345, 11, YEL) + big(675, 460, 'the picture', 27) + big(70, 290, 'gamma', 26) + big(70, 320, 'rays', 26) + line([(112, 290), (255, 290)], 3)
save('expl.22.0', 'The rays come from inside the body', b, 'Where the isotope collects, the picture is bright')
b = rect(250, 210, 330, 170, '#e7f2fb', 12) + rect(320, 275, 150, 36, WHITE, 5) + line([(470, 293), (545, 293)], 4) + line([(320, 293), (290, 293)], 7) + line([(290, 273), (290, 313)], 7) + ''.join(wavy(60, y, 740, y, 13, 9, AMB, 5) for y in (235, 350)) + ''.join(line([(x - 9, y - 9), (x + 9, y + 9)], 5, f'stroke="{RED}"') + line([(x - 9, y + 9), (x + 9, y - 9)], 5, f'stroke="{RED}"') for x, y in ((370, 335), (510, 260), (440, 250))) + big(415, 430, 'a syringe in a sealed packet', 28) + big(415, 468, 'red crosses: dead germs', 27) + big(110, 190, 'gamma rays', 27)
save('expl.22.1', 'Clean without opening it', b)

# ---------- e1, e2 ----------
b = heap(90, 120, 64, 8, 42, set(range(64)), 49) + big(260, 535, '64 squares, 2 cm wide', 27) + sq(620, 200, 90, True, 0, GREEN) + sq(620, 380, 90, False, 0, GREEN, '#8a3fd1') + big(620, 115, 'the special square', 27) + big(620, 282, 'one side', 25) + big(620, 462, 'the other side', 25)
save('setup.e1.0', 'A cross on one side', b)
def table(x, y, w, heads, rows, h=62, fs=25):
    c = w / len(heads); b = rect(x, y, w, h * (len(rows) + 1), WHITE, 4) + rect(x, y, w, h, '#ffe9a8', 4)
    for k in range(1, len(heads)): b += line([(x + k * c, y), (x + k * c, y + h * (len(rows) + 1))], 3)
    for k in range(1, len(rows) + 1): b += line([(x, y + k * h), (x + w, y + k * h)], 2)
    return b + ''.join(big(x + (k + .5) * c, y + h * .64, t, fs) for k, t in enumerate(heads)) + ''.join(big(x + (k + .5) * c, y + h * (j + 1.64), t, fs) for j, r in enumerate(rows) for k, t in enumerate(r))
save('setup.e1.1', 'Guess before you shake', table(60, 100, 680, ['shake', 'my guess', 'run 1', 'run 2', 'run 3'], [[str(k), '', '', '', ''] for k in range(1, 6)], 66), 'You start with 64. Fill in only the guesses now')
def boxs(x, y, w=170, h=100, shake=0): return rect(x, y, w, h, WOOD, 6) + rect(x - 8, y - 22, w + 16, 32, '#c4915c', 5) + ''.join(path(f'M{x-22-k*14},{y+10} q-12,{h*.4} 0,{h*.8} M{x+w+22+k*14},{y+10} q12,{h*.4} 0,{h*.8}', w=5, col=AMB) for k in range(shake))
R = random.Random(3); spr = lambda x, y, n, c, s=30, cols=4: ''.join(sq(x + (k % cols) * 46 + R.uniform(-5, 5), y + (k // cols) * 48 + R.uniform(-5, 5), s, k in c, R.uniform(-25, 25)) for k in range(n))
b = boxs(70, 230, 120, 90, 1) + big(130, 400, '1. shake', 27) + tray(260, 170, 220, 210) + spr(300, 210, 12, {0, 3, 5, 6, 10}) + big(370, 425, '2. tip them out', 27) + spr(590, 190, 5, {0, 1, 2, 3, 4}, cols=3) + big(655, 310, 'crosses go away', 25) + arrow(655, 330, 655, 365, 5) + big(655, 425, '3. count the rest', 27) + big(400, 500, 'Write down the number, then shake the rest again', 27)
save('setup.e1.2', 'The same three steps each time', b, 'Only a few squares are drawn here')
b = tray(50, 130, 340, 320) + spr(100, 180, 30, {1, 4, 6, 7, 9, 12, 15, 18, 20, 21, 25, 28}, 28, 6) + sq(240, 300, 44, False, 12, GREEN, '#8a3fd1') + big(220, 490, 'look only at this one', 26) + line([(225, 465), (238, 328)], 4) + table(450, 120, 300, ['my guess', 'it was'], [['', '']] * 5, 62) + big(600, 535, '... up to 10', 26)
save('setup.e1.3', 'Can you say what one will do?', b)
b = heap(90, 190, 16, 4, 44, {1, 6, 8, 15}, 54) + poly([(500, 330), (530, 200), (640, 170), (730, 240), (720, 370), (600, 400)], '#70788a') + ''.join(nuc(x, y, 9, 14, 4.5, x) for x, y in ((575, 260), (655, 235), (600, 340), (680, 320))) + big(172, 450, 'squares', 30) + big(615, 450, 'nuclei in a rock', 30) + big(400, 310, '?', 80, TEAL)
save('setup.e1.4', 'What is alike, and what isn\'t?', b)
for k, (n, s, t, f) in enumerate(((64, 1, 'Test A: a gentle shake', 'about 3 seconds'), (64, 3, 'Test B: a hard shake', 'about 5 seconds, and keep the lid on'), (16, 1, 'Test C: only 16 squares', 'a gentle shake, as in test A'))):
    save(f'setup.e2.{k}', t, heap(60, 180, n, 8 if n > 16 else 4, 20) + big(140, 400, f'{n} squares', 28) + boxs(340, 220, 150, 110, s) + big(415, 400, f, 24 if len(f) < 20 else 0.1) + ''.join(rect(640, 150 + j * 85, 100, 62, WHITE, 6) + big(610, 192 + j * 85, str(j + 1), 28) for j in range(3)) + big(685, 430, 'how many', 25) + big(685, 460, 'are left?', 25), 'Three times, with all of them back each time' if len(f) < 20 else f'{f[0].upper() + f[1:]}, three times')

# ---------- a1 ----------
def disc(x, y, rx=165, ry=150): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#eef1f6"/><ellipse class="o" cx="{x}" cy="{y}" rx="{rx*.78}" ry="{ry*.78}" fill="#ffffff"/>'
b = disc(290, 300, 220, 200) + nuc(290, 300, 6, 6, 33) + prot(590, 210, 28) + big(630, 220, 'proton: 6', 29, INK, 'start') + neut(590, 300, 28) + big(630, 310, 'neutron: 6', 29, INK, 'start') + line([(565, 350), (765, 350)], 4) + big(630, 395, '12 in all', 29, INK, 'start')
save('setup.a1.0', 'Carbon-12 on a plate', b, '6 red balls and 6 blue balls')
b = disc(290, 300, 220, 200) + nuc(290, 300, 6, 8, 33) + prot(590, 210, 28) + big(630, 220, 'proton: 6', 29, INK, 'start') + neut(590, 300, 28) + big(630, 310, 'neutron: 8', 29, INK, 'start') + line([(565, 350), (765, 350)], 4) + big(630, 395, '14 in all', 29, INK, 'start')
save('setup.a1.1', 'Carbon-14 on the other plate', b, '6 red balls and 8 blue balls')
b = nuc(165, 270, 6, 8, 27) + nuc(635, 270, 7, 7, 27) + arrow(320, 290, 480, 290, 8) + neut(345, 180, 27) + big(345, 135, 'out', 27) + prot(455, 180, 27) + big(455, 135, 'in', 27) + big(165, 430, 'carbon-14', 31) + big(165, 470, '6 red, 8 blue', 27) + big(635, 430, 'nitrogen-14', 31) + big(635, 470, '7 red, 7 blue', 27)
save('setup.a1.2', 'One neutron becomes a proton', b, '7 protons: it isn\'t carbon any more')

# ---------- a2 ----------
b = rect(260, 130, 280, 340, WHITE, 6) + big(400, 235, 'U-238', 62) + big(400, 340, '92', 56, RED) + big(400, 430, '238', 56) + line([(250, 215), (190, 190)], 3) + words(110, 165, ['the name:', 'uranium'], 26) + line([(555, 320), (600, 305)], 3) + words(690, 290, ['protons'], 28, RED) + line([(555, 412), (600, 412)], 3) + words(690, 400, ['protons and', 'neutrons', 'together'], 25)
save('setup.a2.0', 'How to read a stone', b)
b = ''
for y, t, c, a, d, e1, e2 in ((100, 'alpha', RED, ('92', '238'), ('90', '234'), '2 less', '4 less'), (320, 'beta', BLUE, ('90', '234'), ('91', '234'), '1 more', 'the same')): b += pan(40, y, 720, 195) + big(120, y + 105, t, 36, c) + pan(215, y + 28, 130, 140, CARD) + big(280, y + 82, a[0], 38, RED) + big(280, y + 142, a[1], 38) + arrow(365, y + 98, 430, y + 98, 7) + pan(450, y + 28, 130, 140, CARD) + big(515, y + 82, d[0], 38, RED) + big(515, y + 142, d[1], 38) + big(672, y + 82, e1, 28, RED) + big(672, y + 142, e2, 28)
save('setup.a2.1', 'Only two kinds of step', b, 'red: protons, black: protons and neutrons together')
b = ''; C = []
for k, (e, m, p) in enumerate(SEQ): r, c = divmod(k, 5); c = c if r % 2 == 0 else 4 - c; C.append((95 + c * 152, 160 + r * 150))
for k in range(14):
    (x, y), (x2, y2) = C[k], C[k + 1]; al = SEQ[k][1] != SEQ[k + 1][1]; col = RED if al else BLUE
    if y == y2: s = 1 if x2 > x else -1; b += arrow(x + s * 54, y, x2 - s * 54, y2, 5, col, 13) + big((x + x2) / 2, y - 16, 'A' if al else 'B', 25, col)
    else: b += arrow(x, y + 44, x2, y2 - 46, 5, col, 13) + big(x - 24, (y + y2) / 2 + 9, 'A' if al else 'B', 25, col)
for (x, y), (e, m, p) in zip(C, SEQ): b += rect(x - 50, y - 42, 100, 84, CARD, 8) + big(x, y - 6, f'{e}-{m}', 25) + big(x, y + 28, str(p), 25, RED)
save('setup.a2.2', 'The whole chain', b, 'A is alpha, B is beta. The red number is the protons')

# ---------- a3, a4 ----------
b = boxs(70, 210, 160, 110) + big(150, 285, '?', 62) + big(150, 380, 'how many shakes?', 26) + spr(350, 190, 11, (), 32, 4) + big(430, 380, 'these are left: 11', 26) + big(400, 465, '64, 32, 16, 8, 4, 2', 42) + big(655, 240, 'between', 27) + big(655, 275, '16 and 8', 27)
save('setup.a3.0', 'Work it out backwards', b, 'How often do you halve 64 to get near 11?')
b = boxs(570, 200, 150, 105, 1) + kid(645, 430, '#5b93d6', .9) + spr(110, 180, 7, (), 32, 4) + big(190, 330, '?', 56) + kid(180, 430, '#e07a3f', .9) + path('M300,150 Q400,90 500,150', w=6) + arrow(480, 138, 502, 152, 6) + path('M500,230 Q400,290 300,230', w=6) + arrow(320, 242, 298, 228, 6) + big(400, 200, 'change places', 28) + big(645, 530, 'shakes in secret', 26) + big(180, 530, 'works it out', 26)
save('setup.a3.1', 'Now the other way', b)
def plan(marks):
    b = rect(40, 90, 720, 80, '#cfe3f7', 4) + rect(40, 170, 720, 290, '#fbf3e1', 4) + rect(40, 460, 720, 70, '#b08a5e', 4) + line([(400, 170), (400, 460)], 8) + rect(60, 190, 150, 50, '#a3a8b5', 4) + rect(600, 190, 130, 190, '#b7cfe8', 8) + circ(290, 360, 50, '#e0b98a') + kid(510, 370, '#e07a3f', .8) + big(120, 142, 'sky', 27) + big(60, 505, 'street and soil', 25, WHITE, 'start') + big(135, 268, 'counter', 24) + big(665, 410, 'bed', 24) + banana(290, 358, .6) + big(290, 438, 'table', 24)
    if marks: b += ''.join(spark(x, y, 15) for x, y in ((420, 130), (620, 120), (500, 495), (180, 215), (290, 356), (510, 350), (400, 225), (560, 430))) + big(520, 140, 'cosmic rays', 23) + big(640, 503, 'uranium, thorium', 23, WHITE) + big(475, 235, 'bricks', 23) + big(455, 345, 'you', 23) + big(620, 443, 'radon', 23) + big(300, 300, 'banana', 23)
    else: b += ''.join(big(x, y, '?', 34, TEAL) for x, y in ((420, 140), (600, 505), (185, 225)))
    return b
save('setup.a4.0', 'Your home with the roof off', plan(0), 'Put a question mark where you think it comes from')
save('setup.a4.1', 'A spark at each place', plan(1), 'It\'s only a drawing. There is nothing to measure')

# ---------- p1, c1, g1 ----------
save('setup.p1.0', 'Three for it, three against it', table(90, 100, 620, ['for', 'against'], [['1.', '1.'], ['2.', '2.'], ['3.', '3.']], 85, 30) + big(400, 500, 'I want to find out: ..................', 29))
save('setup.p1.1', 'Ask three people', table(40, 105, 720, ['who', 'what they think', 'why'], [['a neighbour', '', ''], ['a teacher', '', ''], ['my aunt', '', '']], 95, 27), 'The last column matters most')
save('setup.p1.2', 'Check three things', table(40, 105, 720, ['what they say', 'who says it', 'what I found'], [['', '', ''], ['', '', ''], ['', '', '']], 95, 27), 'Also write down where you found it')
b = ''.join(rect(x - 50, 300, 100, 18, WOOD, 3) + rect(x + (-50 if x < 400 else 34), 180, 16, 120, WOOD, 3) + rect(x - 46, 318, 12, 90, WOOD, 2) + rect(x + 34, 318, 12, 90, WOOD, 2) for x in (190, 610)) + pan(110, 100, 160, 60) + big(190, 141, 'for', 32) + pan(520, 100, 180, 60) + big(610, 141, 'against', 32) + arrow(290, 240, 510, 240, 7) + arrow(510, 330, 290, 330, 7) + big(400, 220, 'change sides', 28) + big(400, 480, 'One minute for each person', 30)
save('setup.p1.3', 'Speak for the other side', b)
b = ''.join(pan(40 + k * 184, 100, 168, 110, CARD) + words(124 + k * 184, 150 if len(t) > 1 else 165, t, 28) for k, t in enumerate((['6 hours'], ['8 days'], ['5,730', 'years'], ['450 crore', 'years']))) + ''.join(rect(56 + k * 86, 320, 86, 60, '#ffe9a8', 2) + big(99 + k * 86, 360, '6', 30) for k in range(8)) + big(400, 300, '2 days = 48 hours', 30) + big(400, 440, 'How many times does 6 fit into 48?', 30)
save('setup.c1.0', 'Four isotopes, two days', b)
b = heap(40, 170, 64, 8, 15, d=18) + ''.join(arrow(204 + k * 70, 235, 238 + k * 70, 235, 4, INK, 12) + rect(244 + k * 70, 208, 32, 54, WHITE, 4) + big(260 + k * 70, 310, str(k + 1), 28) for k in range(8)) + big(110, 355, '64 squares', 26) + big(530, 360, 'number of shakes', 28) + big(400, 440, 'Write how many are left into each box', 28)
save('setup.c1.1', '8 half-lives, 8 shakes', b, 'When all the squares are gone, you can stop')
b = ''
for k, t in enumerate(('8 days', '5,730 years', '450 crore years')): y = 110 + k * 130; b += pan(40, y, 260, 105, CARD) + big(170, y + 64, t, 29) + big(325, y + 45, 'not good, because', 26, INK, 'start') + dashed([(325, y + 88), (755, y + 88)])
save('setup.c1.2', 'What\'s wrong with these?', b, 'How long does it stay? Does the camera see enough?')
b = ''.join(neut(120 + (k % 2) * 60, 190 + (k // 2) * 60, 24) for k in range(4)) + big(150, 330, 'start with 4', 27) + ''.join(neut(330 + (k % 7) * 32, 180 + (k // 7) * 32, 12) for k in range(26)) + big(425, 330, 'spares', 27) + die(680, 210, 5, 90) + ''.join(pan(40 + k * 185, 370, 168, 130, CARD) + ''.join(rect(124 + k * 185 - 13.5 * (k - 1) - 8 + j * 27, 390, 16, 50, '#70788a', 2) for j in range(k)) + big(124 + k * 185, 480, ('no rods', 'one rod', 'two rods', 'three rods')[k], 26) for k in range(4))
save('setup.g1.0', 'What you need on the table', b, 'The blue tokens are neutrons')
b = ''.join(neut(90, 130 + k * 95, 24) + arrow(125, 130 + k * 95, 190, 130 + k * 95, 5) + die(240, 130 + k * 95, n, 70) + big(300, 140 + k * 95, 'a split' if n > 3 else 'no split', 28, GREEN if n > 3 else INK, 'start') + (neut(480, 130 + k * 95, 24) + neut(535, 130 + k * 95, 24) if n > 3 else '') for k, n in enumerate((2, 5, 4, 1))) + words(680, 230, ['2 splits give', '2 x 2 = 4', 'new neutrons'], 27)
save('setup.g1.1', 'One round, with one rod in', b, 'With one rod, 4, 5 and 6 are splits')
b = ''
for k in range(8): x = 30 + k * 93; b += rect(x, 230, 90, 110, '#f8c7bd' if k in (0, 7) else '#cfe8d2' if 1 < k < 5 else '#fff1bf', 4) + big(x + 45, 300, str(k * 2) + ('+' if k == 7 else ''), 38)
b += words(85, 385, ['gone out:', 'you lose'], 25) + words(710, 385, ['runs away:', 'you lose'], 25) + big(400, 390, 'safe', 34, GREEN) + big(400, 190, 'how many neutrons are in the reactor?', 29)
save('setup.g1.2', 'Look at the strip after each round', b, 'Yellow is safe too, but be careful')
# ---------- what you need ----------
def pencil(x, y, s=1): return turn(rect(x - 75 * s, y - 9 * s, 130 * s, 18 * s, YEL, 3) + poly([(x + 55 * s, y - 9 * s), (x + 85 * s, y), (x + 55 * s, y + 9 * s)], '#e8c8a0'), x, y, -18)
def sheet(x, y): return rect(x - 50, y - 65, 100, 130, WHITE, 4) + ''.join(line([(x - 32, y - 35 + k * 24), (x + 32, y - 35 + k * 24)], 3, f'stroke="{GREY}"') for k in range(4))
def sciss(x, y): return line([(x - 40, y + 45), (x + 40, y - 55)], 9, 'stroke="#8b8f9c"') + line([(x + 40, y + 45), (x - 40, y - 55)], 9, 'stroke="#8b8f9c"') + ''.join(f'<circle cx="{x+d}" cy="{y+58}" r="19" fill="none" stroke="{RED}" stroke-width="9"/>' for d in (-50, 50))
IT = {'sq': lambda x, y: heap(x - 70, y - 70, 64, 8, 17, d=20), 'box': lambda x, y: boxs(x - 80, y - 40, 160, 95), 'tray': lambda x, y: tray(x - 90, y - 60, 180, 120), 'pen': lambda x, y: pencil(x, y), 'sc': sciss, 'sp': lambda x, y: sq(x, y, 70, False, 8, GREEN, '#8a3fd1'), 'balls': lambda x, y: ''.join(prot(x - 75 + k % 5 * 38, y - 70 + k // 5 * 38, 15) if k < 13 else neut(x - 75 + k % 5 * 38, y - 70 + k // 5 * 38, 15) for k in range(25)) + neut(x + 115, y + 44, 15) + neut(x + 115, y + 6, 15), 'plates': lambda x, y: disc(x - 45, y, 75, 65) + disc(x + 50, y + 15, 75, 65), 'sheet': sheet, 'sheets': lambda x, y: ''.join(sheet(x - 16 + k * 16, y - 10 + k * 10) for k in range(3)), 'mark': lambda x, y: turn(rect(x - 70, y - 15, 110, 30, BLUE, 6) + rect(x + 40, y - 10, 30, 20, INK, 4), x, y, -15), 'book': lambda x, y: rect(x - 60, y - 75, 120, 150, BLUE, 6) + rect(x - 35, y - 45, 70, 36, WHITE, 3), 'die': lambda x, y: die(x, y, 6, 90), 'tok': lambda x, y: ''.join(neut(x - 75 + k % 6 * 30, y - 60 + k // 6 * 30, 12) for k in range(30)), 'cards': lambda x, y: ''.join(turn(pan(x - 45 + k * 14, y - 60, 90, 120, CARD), x, y, -12 + k * 8) for k in range(4)), 'cards4': lambda x, y: ''.join(pan(x - 80 + k % 2 * 84, y - 60 + k // 2 * 64, 76, 56, CARD) for k in range(4)), 'pens': lambda x, y: ''.join(turn(rect(x - 60, y - 40 + k * 26, 110, 14, c, 3), x, y, -12) for k, c in enumerate((RED, YEL, GREEN, BLUE)))}
NEED = {'e1': [('sq', '64 squares'), ('sp', '1 special square'), ('box', 'box'), ('tray', 'tray'), ('pen', 'pencil'), ('sc', 'scissors')], 'e2': [('sq', '64 squares'), ('box', 'box'), ('tray', 'tray'), ('pen', 'pencil')], 'a1': [('balls', '13 red, 14 blue'), ('plates', '2 plates'), ('sheet', 'paper'), ('pen', 'pencil')], 'a2': [('sheets', '15 sheets'), ('mark', 'marker')], 'a3': [('sq', '64 squares'), ('box', 'box'), ('sheet', 'paper'), ('pen', 'pencil')], 'a4': [('sheet', 'paper'), ('pens', 'coloured pencils')], 'p1': [('book', 'notebook'), ('pen', 'pencil')], 'c1': [('sq', '64 squares'), ('box', 'box'), ('cards4', '4 paper cards'), ('pen', 'pencil')], 'g1': [('tok', '30 tokens'), ('die', 'a die'), ('cards', '4 rod cards'), ('sheet', 'score sheet')]}
for k, L in NEED.items():
    c = 3 if len(L) > 4 else 2; b = rect(25, 85, 750, 490, '#f1dcb0', 16); rows = -(-len(L) // c)
    for i, (n, t) in enumerate(L): x = 25 + 750 / c * (i % c + .5); y = (190 + (i // c) * 240) if rows == 2 else 290; b += IT[n](x, y) + big(x, y + 125, t, 28)
    save('flow.' + k, 'What you need', b)

# ---------- the story ----------
SKIN, COAT = '#f0cfae', '#3b4058'
def pine(x, y, s=1): return rect(x - 7 * s, y - 20 * s, 14 * s, 20 * s, BROWN, 2) + ''.join(poly([(x - (60 - k * 13) * s, y - (20 + k * 45) * s), (x + (60 - k * 13) * s, y - (20 + k * 45) * s), (x, y - (105 + k * 42) * s)], '#3f7a5c') for k in range(3))
def snow(): return rect(-5, -5, 810, 610, '#dbe6f2', 0) + path('M0,400 Q200,350 420,395 T800,370 V600 H0 Z', WHITE)
def lise(x, y): return rect(x - 34, y - 120, 68, 130, COAT, 16) + line([(x - 12, y + 8), (x - 12, y + 30)], 11) + line([(x + 12, y + 8), (x + 12, y + 30)], 11) + circ(x, y - 148, 27, SKIN) + path(f'M{x-29},{y-148} Q{x-32},{y-184} {x},{y-184} Q{x+32},{y-184} {x+29},{y-148} Q{x+14},{y-166} {x-29},{y-148} Z', '#9a9aa4') + rect(x - 34, y - 190, 68, 16, '#2b2f44', 6) + dot(x - 8, y - 146, 3) + dot(x + 10, y - 146, 3) + path(f'M{x-6},{y-134} q7,5 14,0', w=3)
def otto(x, y): return rect(x - 30, y - 115, 60, 90, '#7a5b46', 14) + line([(x - 12, y - 28), (x - 16, y + 24)], 13) + line([(x + 12, y - 28), (x + 14, y + 24)], 13) + circ(x, y - 142, 26, SKIN) + path(f'M{x-27},{y-146} Q{x-20},{y-180} {x+6},{y-176} Q{x+28},{y-170} {x+26},{y-144} Q{x+8},{y-160} {x-27},{y-146} Z', '#3a2a20') + dot(x - 8, y - 140, 3) + dot(x + 10, y - 140, 3) + path(f'M{x-6},{y-128} q7,5 14,0', w=3)
b = rect(0, 0, 800, 600, '#dfe4ea', 0) + rect(40, 90, 720, 270, '#6b3f38', 10) + ''.join(rect(80 + k * 175, 130, 130, 110, '#ffe9a8', 6) for k in range(4)) + ''.join(circ(150 + k * 125, 372, 30, '#4b5162') for k in range(5)) + rect(0, 400, 800, 200, '#b9ab98', 0) + ''.join(rect(x, y, w, h, c, 8) + path(f'M{x+w*.35},{y} v-18 h{w*.3} v18', w=7, col=INK) + line([(x, y + h * .5), (x + w, y + h * .5)], 3) for x, y, w, h, c in ((250, 440, 150, 100, '#8a5a3c'), (420, 460, 125, 80, '#5d4a6b'))) + pan(590, 290, 180, 62) + big(680, 331, 'to Holland', 30) + rect(674, 352, 12, 130, INK, 2)
save('story.0', '', b)
b = snow() + pine(90, 390, 1) + pine(210, 370, .8) + pine(690, 385, 1.05) + pine(590, 365, .7) + lise(330, 470) + otto(480, 470) + line([(425, 500), (560, 500), (575, 490)], 8, f'stroke="{BROWN}"') + line([(516, 400), (540, 505)], 5) + line([(446, 400), (420, 505)], 5) + ''.join(dot(x, y, 4, WHITE) for x, y in ((120, 130), (260, 110), (400, 160), (520, 120), (700, 140), (330, 220), (640, 220)))
save('story.2', '', b)
b = snow() + pine(80, 390, .9) + pine(730, 380, .9) + rect(150, 440, 500, 50, BROWN, 24) + f'<g transform="translate(0 -18)">{lise(290, 455)}{otto(480, 455)}</g>' + rect(300, 395, 50, 36, WHITE, 2) + line([(352, 392), (334, 408)], 4) + pan(190, 92, 420, 130) + path('M250,157 q0,-38 44,-38 q28,0 44,26 h34 q14,-26 44,-26 q44,0 44,38 q0,38 -44,38 q-30,0 -44,-26 h-34 q-16,26 -44,26 q-44,0 -44,-38 z', '#a9c8ee') + arrow(480, 157, 560, 157, 6, RED) + arrow(236, 157, 204, 157, 6, RED)
save('story.3', '', b)
b = turn(rect(120, 90, 560, 400, '#fffdf4', 4), 400, 290, -3) + circ(270, 230, 62, '#a9c8ee') + circ(480, 236, 54, '#a9c8ee') + arrow(195, 232, 145, 236, 6, RED) + arrow(548, 232, 610, 228, 6, RED) + big(270, 242, '56 +', 32) + big(480, 248, '36 +', 32) + turn(words(400, 370, ['a little lighter than before,', 'so energy comes out'], 32), 400, 380, -3)
save('story.4', '', b, 'What was on the scraps of paper, more or less')

# ---------- flashcards ----------
b = earth(400, 560, 250).replace('fill="#8fc1ea"', 'fill="#8fc1ea"') + ''.join(arrow(x, 90, x + d, 250 + abs(x - 400) * .25, 6, '#5b48b8') for x, d in ((180, 50), (290, 30), (400, 0), (510, -30), (620, -50))) + big(660, 300, 'the Earth', 28) + line([(620, 312), (560, 370)], 3)
save('term.18', 'Cosmic rays come from space', b)
b = rect(300, 110, 200, 300, '#eef1f6', 16) + rect(365, 88, 70, 40, '#8b8f9c', 6) + trefoil(400, 225, 46) + rect(330, 310, 140, 60, WHITE, 6) + big(400, 352, '0.1 mSv', 28) + big(400, 460, 'A badge that collects how much you get', 29)
save('term.20', 'Dose: how much you took in', b, 'mSv is short for millisievert')
b = rect(90, 420, 620, 26, '#8b8f9c', 4) + circ(165, 372, 42, '#c98f66') + path('M123,372 Q122,328 166,329 Q150,352 140,392 Z', '#2b1b12') + dot(185, 352, 4) + rect(212, 330, 420, 84, '#7fb6d6', 36)
b += ''.join(line([(x, y), (400, 372)], 9, f'stroke="{AMB}"') for x, y in ((230, 130), (400, 110), (570, 130))) + circ(400, 372, 14, RED) + big(400, 500, 'each beam is weak, and they', 28) + big(400, 536, 'meet only at the tumour', 28) + big(650, 190, 'beams', 28)
save('term.25', 'Radiotherapy', b)
b = rect(200, 220, 400, 300, '#8b8f9c', 12) + rect(222, 270, 356, 230, '#8fc1ea', 4) + ''.join(rect(x, 320, 26, 165, '#c9cf4b', 3) for x in (250, 330, 444, 524)) + ''.join(rect(x, 120, 20, 290, '#4b5162', 3) for x in (293, 390, 487)) + arrow(120, 180, 120, 330, 8) + words(110, 370, ['in:', 'slower'], 28) + arrow(690, 330, 690, 180, 8) + words(690, 370, ['out:', 'faster'], 28) + big(400, 556, 'grey: control rods, yellow: uranium', 27)
save('term.32', 'Control rods', b)
b = nuc(400, 470, 9, 14, 13, 2) + ''.join(wavy(x, 420, x2, 330, 3, 8, RED, 5) for x, x2 in ((350, 330), (400, 400), (450, 470))) + path('M270,200 h260 v90 q0,24 -24,24 h-212 q-24,0 -24,-24 z', '#a3a8b5') + rect(286, 212, 228, 40, '#8fc1ea', 4) + steam(400, 190) + big(620, 480, 'nuclei that change', 27) + big(640, 260, 'hot water', 27)
save('term.27', 'Energy can heat, move and light', b)
b = sun(150, 260, 60) + ''.join(wavy(215, 260 + d * .4, 300, 260 + d, 2, 6, AMB, 4) for d in (-40, 0, 40)) + circ(430, 250, 40, YEL) + rect(414, 286, 32, 26, GREY, 4) + ''.join(wavy(430 + 50 * math.cos(a), 250 + 50 * math.sin(a), 430 + 105 * math.cos(a), 250 + 105 * math.sin(a), 2, 5, AMB, 4) for a in (-2.5, -1.57, -.6)) + nuc(660, 270, 9, 14, 12, 3) + arrow(700, 225, 755, 170, 5, AMB) + wavy(620, 225, 570, 160, 2, 6, AMB, 4) + arrow(660, 330, 660, 390, 5, AMB) + big(150, 440, 'the Sun', 29) + big(430, 440, 'a lamp', 29) + big(660, 440, 'a nucleus', 29)
save('term.10', 'Radiation', b, 'Something flies off and carries energy with it')
b = neut(250, 280, 95) + prot(560, 280, 95) + big(250, 430, 'neutron', 32) + big(250, 468, 'no charge', 27) + big(560, 430, 'proton', 32) + big(560, 468, 'plus charge', 27)
save('term.3', 'A neutron beside a proton', b, 'They weigh about the same')
R = random.Random(8); b = circ(400, 300, 205, '#eef3fb')
for _ in range(330): a, d = R.uniform(0, 6.283), 195 * R.uniform(.1, 1) ** 1.2; b += dot(round(400 + d * math.cos(a), 1), round(300 + d * math.sin(a), 1), 3.5, '#c99a12')
b += nuc(400, 300, 3, 4, 7) + line([(412, 296), (630, 190)], 3) + big(690, 182, 'nucleus', 28) + line([(530, 400), (640, 450)], 3) + big(680, 482, 'electrons', 28) + elec(95, 290, 24) + big(95, 350, 'minus charge', 27)
save('term.4', 'Electrons are around the nucleus', b, 'Yellow dots: places where an electron may be')
b = nuc(190, 290, 6, 8, 30) + big(190, 440, 'carbon-14', 29) + big(190, 474, 'unstable', 27) + arrow(320, 290, 440, 290, 7) + big(380, 250, 'one day', 26) + nuc(580, 290, 7, 7, 30) + big(580, 440, 'nitrogen-14', 29) + big(580, 474, 'stable', 27) + arrow(670, 210, 735, 145, 6, AMB) + elec(750, 128, 15) + big(640, 110, 'radiation', 26)
save('term.8', 'An unstable nucleus changes by itself', b, 'Nobody has to hit it or heat it')
b = sq(230, 250, 150, True, -8) + sq(570, 250, 150, False, 8) + big(230, 400, 'cross up', 30) + big(570, 400, 'no cross', 30) + big(400, 262, 'or', 32) + big(400, 480, '1 chance in 2 for the cross', 32)
save('term.16', 'Throw a paper square', b, 'Before it lands, nobody can say which')
b = rect(40, 90, 720, 50, GREEN, 0) + ''.join(rect(40, 140 + 75 * k, 720, 75, f, 0) for k, f in enumerate(('#c9b08a', '#a9a39a', '#989aa3', '#888b97', '#7b7f8c'))) + rect(150, 90, 54, 400, '#39405c', 0) + rect(150, 440, 540, 54, '#39405c', 0) + ''.join(rect(x, 448, 46, 38, YEL, 6) for x in (330, 410, 490, 570)) + big(460, 425, 'steel cans with used fuel', 27, WHITE) + line([(725, 142), (725, 490)], 4, f'stroke="{WHITE}"') + big(570, 262, 'more than 400 metres', 27, WHITE) + big(470, 125, 'the ground above', 25, WHITE) + big(270, 250, 'shaft', 27, WHITE)
save('term.34', 'A store for radioactive waste', b, 'Deep in hard rock, as in Finland')

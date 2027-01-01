"""The pictures of sci.the-very-small.nucleus.L5: the cards, every step of the activities, the flashcards and a few more.
python3 app/build/drawings_py/tvs_nucleus_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red ball with a plus = proton, grey ball = neutron, blue = electron."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, GREY, BLUE, AMB, WHITE, COIN, GREEN = '#d23c2a', '#b9c3d3', '#2f6fb5', '#e8a317', '#ffffff', '#dcb95c', '#2f8f4e'
PALE, WOOD, WATER, DOUGH = '#eef2f8', '#a9794a', '#cfe8f5', '#ead9ad'
def save(key, title, body, foot=None):
    t = big(400, 52, title, 34 if len(title) < 38 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 23, TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK, h=18):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def at(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))
def pr(x, y, r=26): return circ(x, y, r, RED) + (big(x, y + r * .42, '+', r * 1.25, WHITE) if r > 9 else '')
def ne(x, y, r=26): return circ(x, y, r, GREY)
def el(x, y, r=12, s='−'): return circ(x, y, r, '#5aa0e6') + big(x, y + r * .42, s, r * 1.5, WHITE)
def lattice(n, d):
    P = [((i + (j % 2) / 2) * d, j * d * .866) for i in range(-14, 15) for j in range(-14, 15)]
    return sorted(P, key=lambda p: (round(math.hypot(p[0] - d * .25, p[1] - d * .2), 3), p))[:n]
def nuc(cx, cy, p, n, r=20, seed=2):
    P = lattice(p + n, r * 1.86); R = random.Random(seed); best = None
    mx, my = sum(a for a, _ in P) / len(P), sum(b for _, b in P) / len(P)
    for _ in range(60): # spread the protons: keep the shuffle with the fewest protons side by side
        k = set(R.sample(range(p + n), p)); s = sum(1 for a in k for b in k if a < b and math.dist(P[a], P[b]) < r * 2)
        if best is None or s < best[0]: best = (s, k)
    return ''.join((pr if i in best[1] else ne)(round(cx + a - mx, 1), round(cy + b - my, 1), r) for i, (a, b) in enumerate(P))
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 10)
def hexpts(cx, cy, k, d): # a tight six-sided cluster with k rings round the middle one, row by row
    return [[(cx + (i - (2 * k - abs(j)) / 2) * d, cy + j * d * .866) for i in range(2 * k + 1 - abs(j))] for j in range(-k, k + 1)]
def ties(P, d, w=4, col=RED):
    return ''.join(line([a, b], w, f'stroke="{col}"') for i, a in enumerate(P) for b in P[i + 1:] if math.dist(a, b) < d * 1.05)
def wave(x, y, w, amp, n, col, sw=6, fade=None):
    A = lambda t: amp if not fade else amp * fade(t)
    return path(' '.join(f'{"M" if i == 0 else "L"}{x + w * i / 300:.1f},{y - A(i / 300) * math.sin(2 * math.pi * n * i / 300):.1f}' for i in range(301)), w=sw, col=col)
def rows(x, y, L, s=27, dy=36, col=INK, a='middle'): return ''.join(big(x, y + i * dy, t, s, col, a) for i, t in enumerate(L))
def clock(x, y, r, h=-60): return circ(x, y, r, WHITE) + line([(x, y), at(x, y, r * .7, -90)], 5) + line([(x, y), at(x, y, r * .5, h)], 5)
def grid(x, y, w, h, s, col='#cfdceb'):
    return rect(x, y, w, h, WHITE, 2) + ''.join(line([(x + i * s, y), (x + i * s, y + h)], 1.5, f'stroke="{col}"') for i in range(1, int(w / s + .01))) + ''.join(line([(x, y + i * s), (x + w, y + i * s)], 1.5, f'stroke="{col}"') for i in range(1, int(h / s + .01)))
def rice(x, y, s=''): return path(f'M{x-70},{y} q-14,-80 20,-130 h100 q34,50 20,130 z', '#f2e6c4') + rect(x - 32, y - 146, 64, 18, WOOD, 6) + big(x, y - 52, s or 'rice', 28)

# ---------- the opening ----------
def magnet(x, y, flip=False):
    a, b = ((BLUE, 'S'), (RED, 'N')) if not flip else ((RED, 'N'), (BLUE, 'S'))
    return rect(x, y, 80, 70, a[0], 6) + rect(x + 80, y, 80, 70, b[0], 6) + big(x + 40, y + 47, a[1], 34, WHITE) + big(x + 120, y + 47, b[1], 34, WHITE)
b = big(200, 130, 'two magnets', 29) + magnet(45, 200) + magnet(235, 200, True) + arrow(110, 310, 50, 310) + arrow(330, 310, 390, 310) + rows(215, 380, ['the same ends', 'push apart'])
b += line([(425, 95), (425, 520)], 3, 'stroke="#9aa3b5"') + big(620, 130, 'a uranium nucleus', 29) + nuc(620, 325, 92, 146, 9) + rows(620, 510, ['92 red protons, all', 'pushing. Why no bang?'], 25, 30)
save('hook', 'What holds it together?', b)
b = ''
for x, k, n in ((85, 1, 7), (285, 2, 19), (600, 3, 37)):
    P = [p for q in hexpts(x, 290, k, 44) for p in q]; b += ''.join(circ(*p, 22, COIN) for p in P); R = random.Random(4); b += ''.join(dot(*p, 8, RED) for p in R.sample(P, n // 2)) + big(x, 510, f'{n} coins', 28)
save('summary', 'Is a bigger cluster held better?', b, 'Coins with a red dot stand for protons')
b = ''.join(circ(200, 310, r, c) for r, c in ((170, '#e3effa'), (115, '#cbe0f5'), (60, '#b3d1ef'))) + dot(200, 310, 4, RED) + big(200, 520, 'an atom', 29) + line([(206, 304), (480, 190)], 3) + line([(206, 316), (480, 430)], 3)
b += circ(585, 310, 135, WHITE) + nuc(585, 310, 6, 6, 27) + big(585, 490, 'its nucleus, much bigger here', 25) + big(585, 130, 'red: 6 protons, grey: 6 neutrons', 25)
save('intro.0', 'The nucleus is in the middle of the atom', b, 'Not to scale: a real nucleus is far smaller than this dot')

# ---------- 0 the push ----------
b = nuc(280, 320, 6, 6, 44) + big(620, 200, 'proton', 32, RED) + big(620, 235, 'charge: plus', 26) + big(620, 385, 'neutron', 32) + big(620, 420, 'no charge', 26) + pr(500, 205, 32) + ne(500, 390, 32)
save('expl.0.0', 'The nucleus of a carbon atom', b, '6 protons make it carbon')
b = ''
for y, d, s, L in ((210, 300, 1, 'a small push'), (420, 150, 4, 'half as far: 4 times the push')):
    b += pr(400 - d / 2, y, 36) + pr(400 + d / 2, y, 36) + arrow(400 - d / 2 - 44, y, 400 - d / 2 - 44 - 30 * s, y, 8) + arrow(400 + d / 2 + 44, y, 400 + d / 2 + 44 + 30 * s, y, 8) + big(400, y + 82, L, 29)
save('expl.0.1', 'The closer, the stronger the push', b, 'A longer arrow is a stronger push')
b = pr(180, 250, 52) + pr(290, 250, 52) + arrow(120, 250, 50, 250, 9) + arrow(350, 250, 420, 250, 9) + rows(235, 370, ['the push between two', 'protons side by side'], 26)
b += big(480, 262, '=', 60) + ''.join(rice(x, y, '2 kg') for x, y in ((640, 290), (570, 450), (720, 450))) + big(640, 500, 'the weight of 6 kg of rice', 25)
save('expl.0.2', 'How strong is the push?', b, 'Not to scale: the protons are far too small to see')
# ---------- 1 the strong force ----------
b = ''
for y, f, g, s in ((170, pr, pr, 'proton and proton'), (310, ne, ne, 'neutron and neutron'), (450, pr, ne, 'proton and neutron')):
    b += f(140, y, 40) + g(300, y, 40) + arrow(185, y, 213, y, 7, GREEN) + arrow(255, y, 227, y, 7, GREEN) + big(560, y + 10, s, 30)
save('expl.1.0', 'The strong force pulls all of them', b, 'Green arrows: the pull of the strong force')
b = pr(180, 200, 40) + ne(262, 200, 40) + big(540, 190, 'touching:', 29) + big(540, 225, 'a very strong pull', 29, GREEN) + pr(100, 400, 40) + ne(450, 400, 40) + big(625, 390, 'four widths', 27) + big(625, 424, 'apart: almost', 27) + big(625, 458, 'no pull at all', 27, RED)
b += ''.join(f'<circle cx="{x}" cy="400" r="38" fill="none" stroke="#9aa3b5" stroke-width="3" stroke-dasharray="7 7"/>' for x in (183, 275, 367)) + path('M180,140 q40,-40 82,0', w=8, col=GREEN)
save('expl.1.1', 'It hardly reaches anywhere', b, 'Each dashed circle is the width of one proton')
d = 84; P = [p for q in hexpts(0, 0, 2, d) for p in q]; prot = [0, 2, 7, 11, 5, 9, 14, 16, 18]
def nineteen(cx, cy, who, hold):
    Q = [(cx + x * .78, cy + y * .78) for x, y in P]; s = ''.join((pr if i in prot else ne)(*q, 31) for i, q in enumerate(Q)); w = Q[who]
    if hold: return s + ''.join(line([w, q], 9, f'stroke="{GREEN}"') for q in Q if 0 < math.dist(w, q) < d * .8) + f'<circle cx="{w[0]}" cy="{w[1]}" r="31" fill="none" stroke="{INK}" stroke-width="7"/>'
    return s + ''.join(arrow(*Q[i], *(w[0] + (Q[i][0] - w[0]) * 37 / math.dist(w, Q[i]), w[1] + (Q[i][1] - w[1]) * 37 / math.dist(w, Q[i])), 4, INK, 13) for i in prot if i != who) + f'<circle cx="{w[0]}" cy="{w[1]}" r="31" fill="none" stroke="{INK}" stroke-width="7"/>'
b = nineteen(205, 290, 7, True) + nineteen(595, 290, 7, False) + rows(205, 480, ['held only by the ones', 'that touch it'], 26, 32, GREEN) + rows(595, 480, ['pushed by every other', 'proton, near and far'], 26, 32, RED) + line([(400, 100), (400, 530)], 3, 'stroke="#9aa3b5"')
save('expl.1.2', 'The same proton, twice', b, 'The proton with the thick ring is the one we look at')
# ---------- 2 pairs ----------
def newcomer(cx, cy, p, n, r, lab):
    P = lattice(p + n, r * 1.86); R = random.Random(5); k = R.sample(range(p + n), p); s = ''.join((pr if i in k else ne)(cx + a, cy + c, r) for i, (a, c) in enumerate(P))
    X = (cx - max(a for a, _ in P) - r * 2.1, cy); near = sorted(P, key=lambda q: math.dist((cx + q[0], cy + q[1]), X))[:3]
    s += ''.join(line([(cx + P[i][0], cy + P[i][1]), X], 2.5, f'stroke="{INK}"') for i in k) + ''.join(line([(cx + a, cy + c), X], 7, f'stroke="{GREEN}"') for a, c in near)
    return s + pr(*X, r + 3) + big(cx, 490, lab[0], 26, GREEN) + big(cx, 524, lab[1], 26)
b = newcomer(215, 290, 4, 4, 19, ('3 neighbours hold it', '4 protons push it')) + newcomer(595, 290, 40, 50, 15, ('3 neighbours hold it', '40 protons push it'))
save('expl.2.0', 'A new proton joins from the left', b, 'Green: a hold. Thin black: a push.')
b = ''
for x, n, t in ((205, 5, '10 pushes'), (590, 10, '45 pushes')):
    Q = [at(x, 290, 150, -90 + 360 * i / n) for i in range(n)]; b += ''.join(line([p, q], 3) for i, p in enumerate(Q) for q in Q[i + 1:]) + ''.join(pr(*q, 24) for q in Q) + big(x, 500, f'{n} protons', 30, RED) + big(x, 538, t, 30)
save('expl.2.1', 'Every line is one push', b, 'Twice the protons, but more than four times the pushes')
# ---------- 3 the drop ----------
b = ''
def drop(x, w, h, waist):
    return path(f'M{x-w},300 C{x-w},{300-h} {x-w*.35},{300-h} {x},{300-waist} C{x+w*.35},{300-h} {x+w},{300-h} {x+w},300 C{x+w},{300+h} {x+w*.35},{300+h} {x},{300+waist} C{x-w*.35},{300+h} {x-w},{300+h} {x-w},300 Z', WATER)
b = circ(95, 300, 62, WATER) + drop(275, 78, 62, 46) + drop(480, 92, 66, 16) + circ(652, 300, 42, WATER) + circ(752, 300, 42, WATER) + arrow(165, 300, 188, 300) + arrow(361, 300, 380, 300, 6) + arrow(580, 300, 602, 300) + ''.join(ne(702, y, 9) for y in (215, 250, 385))
b += rows(95, 440, ['round,', 'like water'], 25, 32) + rows(275, 440, ['it wobbles', 'and stretches'], 25, 32) + rows(480, 440, ['a waist', 'in the middle'], 25, 32) + rows(700, 440, ['two nuclei and', 'some neutrons'], 25, 32)
save('expl.3.0', 'A heavy nucleus splits like a drop', b)
# ---------- 4 neutrons and the strip ----------
b = nuc(210, 290, 6, 6, 32) + nuc(590, 290, 6, 8, 32) + big(210, 440, 'carbon-12', 32) + big(590, 440, 'carbon-14', 32) + big(210, 480, '6 protons, 6 neutrons', 26) + big(590, 480, '6 protons, 8 neutrons', 26) + big(210, 515, 'lasts for ever', 26, GREEN) + big(590, 515, 'changes one day', 26, RED)
save('expl.4.0', 'Two isotopes of carbon', b, 'Both are carbon, because both have 6 protons')
BAND = [(0, 1), (2, 2), (8, 8), (20, 20), (28, 24), (34, 28), (45, 35), (60, 44), (70, 50), (82, 59), (100, 69), (118, 78), (126, 82)]
def chart(extra='', x0=130, y0=490, sx=3.9, sy=3.9):
    X = lambda n: x0 + n * sx; Y = lambda z: y0 - z * sy
    b = arrow(x0, y0, x0 + 610, y0, 5) + arrow(x0, y0, x0, 95, 5) + dashed([(X(0), Y(0)), (X(98), Y(98))], '#6b7280', 4)
    b += path('M' + ' L'.join(f'{X(a)},{Y(c)}' for a, c in BAND), w=20, col='#7fbf8f')
    return b + big(X(65), y0 + 45, 'number of neutrons', 27) + f'<g transform="translate(95 300) rotate(-90)">{big(0, 0, "number of protons", 27)}</g>' + extra
X4 = lambda n: 130 + n * 3.9; Y4 = lambda z: 490 - z * 3.9
b = chart(dot(X4(6), Y4(6), 9, INK) + big(X4(6) + 100, Y4(6) + 9, 'carbon-12', 25) + dot(X4(126), Y4(82), 9, INK) + big(X4(126) + 30, Y4(82) - 24, 'lead-208', 25) + big(X4(126) + 30, Y4(82) + 52, 'the strip', 25) + big(X4(126) + 30, Y4(82) + 82, 'ends here', 25) + big(330, 130, 'dashed: equal numbers', 24, '#4b5563') + line([(420, 142), (435, 180)], 3, 'stroke="#6b7280"') + big(560, 395, 'green strip:', 25, GREEN) + big(560, 427, 'nuclei that last', 25, GREEN))
save('expl.4.1', 'Heavy nuclei need more neutrons', b)
# ---------- 5 binding energy ----------
b = line([(170, 300), (630, 250)], 10) + poly([(355, 470), (445, 470), (400, 278)], WOOD) + line([(630, 250), (560, 330), (700, 330), (630, 250)], 4) + line([(170, 300), (90, 400), (250, 400), (170, 300)], 4) + rect(540, 330, 180, 16, GREY, 6) + rect(70, 400, 200, 16, GREY, 6)
b += pr(95, 378, 21) + pr(145, 378, 21) + ne(195, 378, 21) + ne(245, 378, 21) + nuc(630, 292, 2, 2, 21) + rows(170, 460, ['four loose pieces:', 'a little heavier'], 26, 32) + rows(630, 400, ['the same four,', 'joined as helium-4:', 'a little lighter'], 26, 32) + big(400, 140, 'missing: about three quarters of 1 per cent', 27)
save('expl.5.0', 'Joined pieces weigh less', b, 'The missing bit went out as energy. Real tipping is far too small to see.')
b = line([(110, 470), (700, 470)], 5)
for x, h, n, s in ((200, 1.1, 'heavy hydrogen', '2.2 ÷ 2 = 1.1'), (400, 7.1, 'helium-4', '28.4 ÷ 4 = 7.1'), (610, 7.7, 'carbon-12', '92.2 ÷ 12 = 7.7')):
    b += rect(x - 50, 470 - h * 40, 100, h * 40, AMB, 4) + big(x, 458 - h * 40, s, 25) + big(x, 505, n, 26)
save('expl.5.1', 'The hold on each piece', b, 'Energy to pull it apart ÷ number of pieces')
# ---------- 6 the hill ----------
BE = [(1, 0), (2, 1.1), (3, 2.8), (4, 7.07), (6, 5.3), (9, 6.5), (12, 7.68), (16, 7.98), (24, 8.26), (32, 8.48), (40, 8.55), (56, 8.79), (62, 8.79), (75, 8.7), (90, 8.68), (120, 8.5), (150, 8.27), (180, 8.03), (208, 7.87), (238, 7.57)]
SM = [(1, 0), (2, 1.1), (4, 7.07), (12, 7.68), (16, 7.98), (24, 8.26), (32, 8.48), (40, 8.55), (56, 8.79), (62, 8.79), (75, 8.72), (90, 8.65), (120, 8.48), (150, 8.27), (180, 8.03), (208, 7.84), (238, 7.57)]
HX = lambda a: 120 + a * 2.5
HY = lambda e: 480 - e * 40
def hillaxes(lab=True):
    b = arrow(120, 480, 750, 480, 5) + arrow(120, 480, 120, 90, 5)
    b += ''.join(line([(112, HY(e)), (120, HY(e))], 3) + big(95, HY(e) + 9, str(e), 23) for e in (0, 2, 4, 6, 8)) + ''.join(line([(HX(a), 480), (HX(a), 488)], 3) + big(HX(a), 512, str(a), 23) for a in (50, 100, 150, 200))
    return b + big(430, 548, 'pieces in the nucleus', 26) + f'<g transform="translate(50 290) rotate(-90)">{big(0, 0, "hold on each piece", 26)}</g>'
hill = path('M' + ' L'.join(f'{HX(a):.1f},{HY(e):.1f}' for a, e in SM), w=7, col=TEAL)
pts = lambda L: ''.join(circ(HX(a), HY(e), 9, AMB) for a, e in L)
F5 = [(2, 1.1), (4, 7.07), (12, 7.68), (56, 8.79), (238, 7.57)]
b = hillaxes() + hill + pts(F5) + big(HX(2) + 110, HY(1.1) + 9, 'heavy hydrogen', 24) + big(HX(4) + 78, HY(7.07) + 28, 'helium-4', 24) + big(HX(12) + 78, HY(7.68) + 14, 'carbon-12', 24) + big(HX(56) + 20, HY(8.79) - 24, 'iron-56, near the top', 25) + big(HX(222), HY(7.57) + 44, 'uranium-238', 24)
save('expl.6.0', 'The hill', b)
b = hillaxes() + hill + pts([F5[0], F5[3], F5[4]]) + arrow(160, 420, 160, 250, 9, RED) + arrow(690, 245, 480, 195, 9, BLUE) + rows(300, 330, ['small nuclei join:', 'fusion'], 27, 34, RED) + rows(590, 285, ['big ones split:', 'fission'], 27, 34, BLUE) + big(HX(75), HY(8.79) - 24, 'iron and nickel', 25)
save('expl.6.1', 'Both ways go up to the top', b)
# ---------- 7 magic numbers ----------
b = ''; tot = 0
for i, k in enumerate((2, 6, 12, 8, 22, 32, 44)):
    tot += k; y = 500 - i * 62; w = 9.4
    b += line([(190, y), (620, y)], 5) + ''.join(dot(405 + (j - (k - 1) / 2) * w, y - 11, 4, INK) for j in range(k)) + big(95, y, f'{k} places' , 25) + big(710, y, str(tot), 34, RED)
b = big(710, 95, 'all so far', 24) + b
save('expl.7.0', 'Full shelves make the magic numbers', b, 'Each line is a shelf, filled from the bottom')
# ---------- 8 three ways to change ----------
b = nuc(205, 290, 92, 146, 9) + big(205, 480, 'uranium-238', 29) + big(205, 515, '92 protons', 26) + arrow(345, 290, 400, 290, 8) + nuc(530, 320, 90, 144, 7) + big(540, 480, 'thorium-234', 29) + big(540, 515, '90 protons', 26) + nuc(715, 190, 2, 2, 17) + arrow(600, 215, 670, 196, 5) + rows(712, 262, ['alpha:', '2 protons,', '2 neutrons'], 24, 29)
save('expl.8.0', 'Too big: an alpha particle leaves', b)
b = nuc(150, 200, 6, 8, 22) + arrow(260, 200, 315, 200, 7) + nuc(430, 200, 7, 7, 22) + arrow(530, 185, 625, 160, 5) + el(660, 150, 17) + big(700, 205, 'an electron', 25) + big(150, 325, 'carbon-14: 6 and 8', 24) + big(440, 325, 'nitrogen-14: 7 and 7', 24)
b += nuc(150, 436, 9, 9, 17) + arrow(260, 430, 315, 430, 7) + nuc(430, 436, 8, 10, 17) + arrow(530, 415, 625, 390, 5) + el(660, 380, 17, '+') + big(700, 435, 'a positron', 25) + big(150, 540, 'fluorine-18: 9 and 9', 24) + big(440, 540, 'oxygen-18: 8 and 10', 24) + line([(40, 345), (760, 345)], 2, 'stroke="#9aa3b5"')
save('expl.8.1', 'A neutron turns, or a proton turns', b)
b = circ(200, 240, 118, '#ffe08a') + nuc(200, 240, 6, 6, 27) + nuc(600, 240, 6, 6, 27) + big(400, 190, 'then', 27) + arrow(340, 220, 460, 220, 7) + wave(600, 380, 170, 14, 7, AMB, 5) + arrow(765, 380, 785, 380, 5, AMB) + rows(200, 430, ['yellow: energy', 'left over'], 26) + rows(600, 440, ['a gamma ray takes', 'the energy away'], 26)
save('expl.8.2', 'A gamma ray: only energy leaves', b, 'The same 6 protons and 6 neutrons before and after')
STAB = {1: (0, 1), 2: (1, 2), 3: (3, 4), 4: (5,), 5: (5, 6), 6: (6, 7), 7: (7, 8), 8: (8, 9, 10), 9: (10,), 10: (10, 11, 12)}
def small(stab=True, red=True, arr=True, s=38, x0=150, y0=510, upto=10):
    b = grid(x0, y0 - 11 * s, 13 * s, 11 * s, s) + ''.join(big(x0 + (n + .5) * s, y0 + 27, str(n), 23) for n in range(0, 13, 2)) + ''.join(big(x0 - 22, y0 - (z + .5) * s + 8, str(z), 23) for z in range(0, 11, 2))
    sq = lambda n, z, c: rect(x0 + n * s + 2, y0 - (z + 1) * s + 2, s - 4, s - 4, c, 3); m = lambda n, z: (x0 + (n + .5) * s, y0 - (z + .5) * s)
    if stab: b += ''.join(sq(n, z, '#7fbf8f') for z, L in STAB.items() if z <= upto for n in L)
    if red: b += sq(8, 6, RED) + sq(9, 9, RED)
    if arr: b += arrow(*m(8, 6), *m(7.1, 6.9), 5, INK, 13) + arrow(*m(9, 9), *m(9.9, 8.1), 5, INK, 13)
    return b + big(x0 + 6.5 * s, y0 + 58, 'neutrons', 25) + f'<g transform="translate({x0 - 55} {y0 - 5.5 * s}) rotate(-90)">{big(0, 0, "protons", 25)}</g>'
b = small(x0=95, s=35, y0=480) + rows(675, 190, ['green: lasts'], 24, 30, GREEN) + rows(675, 240, ['red: changes'], 24, 30, RED) + rows(675, 320, ['top: fluorine-18', 'to oxygen-18'], 22, 28) + rows(675, 410, ['below: carbon-14', 'to nitrogen-14'], 22, 28)
save('expl.8.3', 'Each change lands on a green square', b)
# ---------- 9, 10, 11 ----------
def quarks(x, y, L, r=80, f=GREY): return circ(x, y, r, f) + ''.join(circ(*at(x, y, r * .5, -90 + 120 * i), 25, AMB if q == 'd' else '#6f5bc4') + big(at(x, y, r * .5, -90 + 120 * i)[0], at(x, y, r * .5, -90 + 120 * i)[1] + 9, q, 27, WHITE) for i, q in enumerate(L))
b = quarks(170, 260, 'ddu') + arrow(270, 260, 350, 260, 8) + quarks(450, 260, 'udu', 80, '#f0a79d') + arrow(545, 225, 625, 180, 5) + el(660, 165, 19) + arrow(545, 285, 625, 330, 5) + dot(660, 345, 7) + big(170, 385, 'a neutron', 28) + big(450, 385, 'a proton', 28) + big(695, 225, 'an electron', 25) + big(695, 390, 'a neutrino', 25) + big(400, 470, 'd: a down quark, u: an up quark', 27) + big(400, 510, 'the top one changed from down to up', 27)
save('expl.9.0', 'What the weak force does', b)
b = path('M110,200 v230 q0,20 20,20 h150 q20,0 20,-20 v-230', WATER) + ''.join(ne(x, y, 15) for x, y in ((150, 420), (200, 360), (255, 410), (165, 300), (240, 270))) + rows(205, 120, ['the bottle: count', 'the neutrons left'], 26, 32) + big(205, 500, 'about 878 seconds', 29, RED) + line([(400, 95), (400, 530)], 3, 'stroke="#9aa3b5"')
b += rows(600, 120, ['the beam: count the', 'protons that appear'], 26, 32) + ''.join(ne(x, 290, 15) for x in (450, 515, 640, 740)) + arrow(445, 335, 750, 335, 5) + pr(578, 290, 17) + arrow(578, 312, 578, 400, 5, RED) + rect(520, 405, 116, 30, '#9aa3b5', 5) + big(578, 465, 'proton counter', 24) + big(600, 500, 'about 888 seconds', 29, RED)
save('expl.10.0', 'Two ways to time a lone neutron', b, 'A newer beam test that counted electrons got about 877')
b = ''.join(line([(70, y), (230, y)], 6) for y in (440, 425, 413)) + wave(240, 428, 130, 12, 2, '#7a3fd1', 6) + big(150, 500, 'atom: tiny steps', 26) + big(325, 385, 'visible light', 25)
b += ''.join(line([(450, y), (610, y)], 6) for y in (440, 290, 170)) + arrow(530, 175, 530, 282, 6, RED) + wave(625, 230, 140, 16, 9, AMB, 5) + big(530, 500, 'nucleus: huge steps', 26) + big(695, 285, 'gamma ray', 25) + big(150, 345, 'steps of', 25) + big(150, 375, 'energy', 25)
save('expl.11.0', 'Both can only stand on certain steps', b, 'Not to scale: the real steps differ about ten lakh times')
# ---------- 12 half-life ----------
b = ''
for i, (n, d) in enumerate(((80, 0), (40, 8), (20, 16), (10, 24))):
    x = 110 + i * 193; b += pan(x - 85, 100, 170, 350) + ''.join(circ(x - 63 + (j % 8) * 18, 128 + (j // 8) * 32, 7, AMB if j < n else '#e6e9f0') for j in range(80)) + big(x, 492, f'day {d}', 28) + big(x, 530, f'{n} left', 30, RED)
save('expl.12.0', 'Iodine-131: half of them change in 8 days', b, 'Orange: not changed yet. Pale: already changed.')
b = line([(60, 300), (745, 300)], 8)
for x, n, t, up in ((90, 'polonium-214', ['164 millionths', 'of a second'], 1), (325, 'technetium-99m', ['6 hours'], 1), (400, 'iodine-131', ['8 days'], 0), (500, 'caesium-137', ['30 years'], 1), (700, 'uranium-238', ['447 crore years'], 1)):
    b += line([(x, 300), (x, 250 if up else 350)], 4) + circ(x, 300, 12, AMB); xx = min(max(x, 125), 665); b += big(xx, (185 if up else 385) - (30 if len(t) > 1 else 0), n, 25, RED) + rows(xx, (215 if up else 415) - (30 if len(t) > 1 else 0), t, 24, 30)
save('expl.12.1', 'Every kind has a half-life of its own', b + big(110, 480, 'very quick', 28, TEAL) + big(670, 480, 'very slow', 28, TEAL), 'Every step to the right is many times longer')
# ---------- 13 tunnelling ----------
b = path('M80,180 C100,470 320,470 340,180', w=12, col=WOOD) + circ(210, 378, 22, AMB) + arrow(180, 352, 135, 300, 5) + arrow(240, 352, 285, 300, 5) + rows(210, 460, ['a ball without enough', 'speed stays in the bowl'], 25, 32)
b += path('M430,200 H470 V400 H610 V200 H650 V400 H760', w=10, col=WOOD) + nuc(540, 372, 2, 2, 13) + rows(595, 460, ['an alpha particle is held', 'in the nucleus like that'], 25, 32) + big(540, 165, 'the wall', 26) + line([(500, 172), (478, 195)], 3) + line([(580, 172), (624, 195)], 3)
save('expl.13.0', 'It should never come out', b, 'And yet, now and then, one does')
f = lambda t: 1 if t < .42 else (.06 if t > .62 else math.exp(-(t - .42) * 14))
b = rect(345, 120, 142, 330, '#d9b98f', 4) + wave(50, 290, 690, 90, 17, BLUE, 5, f) + rows(195, 130, ['inside', 'the nucleus'], 27, 34) + big(416, 105, 'the wall', 27) + rows(625, 130, ['outside: a very', 'weak wave'], 27, 34) + rows(400, 495, ['a weak wave means a small chance of', 'finding the alpha particle out there'], 26, 33)
save('expl.13.1', 'The wave leaks through the wall', b)
b = path('M150,470 V150 C175,300 260,410 740,440 V470 Z', '#d9b98f') + line([(60, 470), (760, 470)], 5)
b += line([(70, 330), (150, 330)], 5, f'stroke="{RED}"') + dashed([(150, 330), (254, 330)], RED, 5) + arrow(258, 330, 370, 330, 5, RED) + line([(70, 418), (150, 418)], 5, f'stroke="{BLUE}"') + dashed([(150, 418), (528, 418)], BLUE, 5) + arrow(532, 418, 660, 418, 5, BLUE)
b += rows(520, 190, ['polonium-214: more energy,', 'so it meets a thin wall'], 26, 33, RED) + rows(560, 320, ['uranium-238: less energy,', 'so it meets a thick wall'], 26, 33, BLUE) + big(255, 120, 'the wall is wide at the bottom', 25) + big(90, 510, 'inside', 26) + big(640, 510, 'outside', 26)
save('expl.13.2', 'A little more energy, a much thinner wall', b)
# ---------- 14 the chain ----------
def split(x, y, r=7): return nuc(x, y, 92, 143, r)
b = ne(40, 210, 14) + arrow(62, 210, 110, 210, 5) + split(215, 210, 6) + arrow(325, 210, 385, 210, 7) + nuc(470, 150, 36, 53, 7) + nuc(470, 303, 56, 86, 6) + ''.join(arrow(540, 215, x, y, 4) + ne(x + 20, y, 14) for x, y in ((625, 130), (650, 215), (625, 300)))
b += rows(215, 355, ['uranium-235', 'catches a neutron'], 25, 31) + rows(470, 415, ['it splits into two', 'middle-sized nuclei'], 25, 31) + rows(690, 345, ['2 or 3 new', 'neutrons'], 25, 31) + big(400, 500, 'Each new neutron can split another uranium-235', 27, RED)
save('expl.14.0', 'One split can start the next', b, 'That is a chain reaction')
b = rect(60, 120, 680, 330, WATER, 12) + ''.join(rect(x, 150, 44, 270, AMB, 5) for x in (130, 620)) + ne(200, 230, 11) + arrow(215, 232, 300, 260, 7, RED) + line([(300, 260), (360, 200), (420, 290), (465, 235), (500, 300)], 4, f'stroke="{RED}"') + arrow(500, 300, 530, 275, 4, RED, 12) + ''.join(circ(x, y, 13, '#5aa0e6') for x, y in ((305, 275), (360, 185), (420, 305), (465, 220), (500, 315))) + big(250, 200, 'fast', 26, RED) + big(560, 250, 'slow', 26, RED)
b += rows(150, 490, ['uranium', 'fuel rod'], 25, 30) + rows(400, 490, ['heavy water: its light nuclei', '(blue) slow the neutron down'], 25, 30) + rows(650, 490, ['next', 'fuel rod'], 25, 30) + big(400, 400, 'the moderator', 29, BLUE)
save('expl.14.1', 'Slowing a neutron down', b)
def thousand(k, c, x0=100, y0=95, s=12): # 50 across, 20 down
    R = random.Random(8); K = set(R.sample(range(1000), k)); return ''.join(circ(x0 + (i % 50) * s, y0 + (i // 50) * 19, 7 if i in K else 3.6, c if i in K else '#c9d0dc') for i in range(1000))
b = thousand(7, RED) + rows(400, 510, ['7 red ones: uranium-235, which slow neutrons split', '993 grey ones: uranium-238'], 26, 34)
save('expl.14.2', '1,000 uranium atoms from the ground', b)
# ---------- 15 steady ----------
b = ''
def split_dot(x, y): return circ(x, y, 13, AMB)
for y, L, t, c in ((150, (4, 3, 2, 1, 1), 'fewer than one: it dies down', BLUE), (300, (2, 2, 2, 2, 2), 'exactly one: it stays steady', GREEN), (450, (1, 2, 3, 4, 6), 'more than one: it grows', RED)):
    for i, n in enumerate(L):
        x = 80 + i * 75; b += ''.join(circ(x, y + (j - (n - 1) / 2) * 23, 10, AMB) for j in range(n)) + (arrow(x + 20, y, x + 54, y, 4, INK, 11) if i < 4 else '')
    b += rows(600, y - 8, t.split(': '), 27, 34, c)
save('expl.15.0', 'How many new splits does each split cause?', b, 'Each orange dot is one uranium nucleus that splits')
b = thousand(7, BLUE) + rows(400, 510, ['993 come out at once', 'the 7 blue ones come seconds later'], 27, 36)
save('expl.15.1', '1,000 neutrons from splitting uranium', b, )
b = ''
for x, d, t, c in ((210, 165, ['rods pushed in:', 'the power goes down'], BLUE), (590, 50, ['rods pulled out:', 'the power goes up'], RED)):
    b += rect(x - 140, 200, 280, 250, WATER, 8) + ''.join(rect(x + o - 13, 225, 26, 205, AMB, 4) for o in (-105, -35, 35, 105)) + ''.join(rect(x + o - 9, 90 + d - 50, 18, 230, INK, 4) for o in (-70, 0, 70)) + rows(x, 495, t, 27, 34, c)
save('expl.15.2', 'Control rods swallow neutrons', b, 'Black: control rods. Orange: uranium fuel.')
# ---------- 16 xenon ----------
b = arrow(110, 470, 740, 470, 5) + arrow(110, 470, 110, 100, 5) + path('M110,465 C130,200 160,180 230,180 C300,180 320,460 380,465 C430,465 440,200 500,182 C570,175 590,460 650,465', w=8, col=RED) + big(430, 515, 'time', 28) + f'<g transform="translate(75 290) rotate(-90)">{big(0, 0, "power", 28)}</g>' + big(230, 150, 'it runs well', 25) + big(380, 430, '') + rows(375, 250, ['xenon has', 'collected'], 24, 29) + rows(590, 120, ['the xenon has gone,', 'so it runs again'], 24, 29)
save('expl.16.0', 'The reactor that kept stopping', b)
# ---------- 17 three stages ----------
b = ''
for x, t, c, L in ((140, 'Stage 1', AMB, ['burns natural', 'uranium,', 'makes plutonium']), (400, 'Stage 2', '#cbb5ea', ['burns plutonium,', 'turns thorium into', 'uranium-233']), (660, 'Stage 3', '#a9d8a0', ['burns uranium-233,', 'makes more of it', 'from thorium'])):
    b += pan(x - 115, 110, 230, 300) + circ(x, 180, 38, c) + big(x, 262, t, 31) + rows(x, 305, L, 23, 32)
b += arrow(258, 180, 282, 180, 6) + arrow(518, 180, 542, 180, 6) + big(140, 455, 'working', 27, GREEN) + big(400, 455, 'just started', 27, GREEN) + big(660, 455, 'still a plan', 27, RED)
save('expl.17.0', "India's plan in three stages", b, 'Each stage makes the fuel that the next one needs')
# ---------- 19 the Sun ----------
b = path('M200,440 C330,440 340,150 400,150 C460,150 470,440 600,440 Z', '#d9b98f') + pr(120, 340, 42) + pr(680, 340, 42) + big(400, 300, 'their push,', 27) + big(400, 332, 'like a wall', 27) + line([(170, 370), (275, 370)], 5, f'stroke="{RED}"') + dashed([(285, 370), (515, 370)], RED, 5) + arrow(525, 370, 625, 370, 5, RED) + rows(400, 490, ['now and then a proton gets through', 'without going over the top'], 27, 35)
save('expl.19.0', 'How protons meet inside the Sun', b)
# ---------- 20 past iron ----------
b = ''
for x, t, c, p, n in ((100, 'iron-56', '', 26, 30), (300, 'iron-57', '+1', 26, 31), (500, 'iron-58', '+1', 26, 32), (700, 'iron-59', '+1', 26, 33)):
    b += nuc(x, 200, p, n, 10) + big(x, 320, t, 26)
b += ''.join(ne(x, 110, 11) + arrow(x + 5, 124, x + 28, 150, 4, INK, 12) for x in (225, 425, 625)) + ''.join(arrow(x, 200, x + 24, 200, 5, INK, 12) for x in (189, 389, 589)) + arrow(700, 332, 700, 370, 6, INK, 14) + big(545, 365, 'a neutron turns', 24) + nuc(700, 455, 27, 32, 10) + big(520, 450, 'cobalt-59', 30, RED) + big(500, 487, 'one proton more', 26) + rows(200, 420, ['each small grey ball', 'is a neutron', 'that gets caught'], 25, 32)
save('expl.20.0', 'Catching neutrons, one by one', b)
# ---------- 21, 22 medicine ----------
def person(cx, cy, s=1): return circ(cx - 190 * s, cy, 34 * s, '#c58a5c') + rect(cx - 150 * s, cy - 38 * s, 190 * s, 76 * s, '#8fc4d8', 30) + rect(cx + 20 * s, cy - 34 * s, 190 * s, 28 * s, '#5f7c9c', 12) + rect(cx + 20 * s, cy + 6 * s, 190 * s, 28 * s, '#5f7c9c', 12)
b = rect(90, 400, 620, 20, '#9aa3b5', 6) + person(400, 355) + rect(200, 150, 260, 70, '#dfe5ee', 10) + big(330, 195, 'gamma camera', 27) + ''.join(wave(0, 0, 90, 7, 4, AMB, 4).replace('<path', f'<path transform="translate({x} 318) rotate(-90)"') for x in (290, 325, 360)) + circ(325, 345, 20, AMB) + big(590, 290, 'the tracer gathers here', 23) + line([(470, 300), (352, 338)], 3) + big(400, 480, 'Gamma rays come out through the body,', 27) + big(400, 515, 'and the camera draws where they started', 27)
save('expl.21.0', 'How a scan sees inside', b)
b = line([(90, 460), (730, 460)], 5)
for i, (h, v) in enumerate(((0, 100), (6, 50), (12, 25), (18, 12.5), (24, 6.25))):
    x = 150 + i * 125; b += rect(x - 40, 460 - v * 3, 80, v * 3, AMB, 3) + big(x, 445 - v * 3, {12.5: '12½', 6.25: 'about 6'}.get(v, str(v)), 26) + big(x, 495, f'{h} hours' if h else 'start', 25)
save('expl.21.1', 'Technetium-99m halves every 6 hours', b, 'After one day, about 6 of every 100 are left')
b = circ(400, 310, 205, '#dfe5ee') + circ(400, 310, 160, WHITE) + person(400, 320, .62) + circ(375, 312, 11, AMB) + wave(0, 0, 150, 8, 6, RED, 4).replace('<path', '<path transform="translate(366 318) rotate(145)"') + wave(0, 0, 165, 8, 6, RED, 4).replace('<path', '<path transform="translate(384 306) rotate(-35)"') + circ(243, 404, 15, GREEN) + circ(521, 212, 15, GREEN) + rows(105, 200, ['two gamma', 'rays, opposite', 'ways'], 25, 30, RED) + rows(695, 330, ['green: where', 'the ring', 'caught them'], 25, 30, GREEN)
save('expl.22.0', 'A PET scan', b, 'The spot must lie on the line between the two green dots')
# ---------- 23 waste ----------
b = big(165, 105, 'half-life', 26) + big(420, 105, 'how fierce a gram is', 26) + big(680, 105, 'guard it for', 26)
for i, (n, t, w, g) in enumerate((('iodine-131', '8 days', 230, 'some months'), ('caesium-137', '30 years', 120, 'a few centuries'), ('plutonium-239', '24,000 years', 45, '2 lakh years'), ('uranium-238', '447 crore years', 5, 'like the rocks'))):
    y = 165 + i * 100; b += big(165, y, n, 27, RED) + big(165, y + 32, t, 24) + rect(305, y - 18, w, 42, AMB, 4) + big(680, y + 12, g, 25)
save('expl.23.0', 'Quick ones are fierce, slow ones are weak', b, 'Bars show the order only. The real differences are far bigger.')
b = rect(-10, 90, 820, 90, '#d6ecf7', 0) + rect(-10, 180, 820, 430, '#a8a29a', 0) + rect(-10, 180, 820, 22, GREEN, 0) + rect(120, 130, 90, 50, '#dfe5ee', 4) + rect(150, 180, 26, 290, '#e9e4da', 0) + rect(150, 430, 560, 62, '#e9e4da', 6) + ''.join(rect(225 + i * 80, 442, 54, 40, '#c87941', 8) for i in range(6)) + arrow(90, 210, 90, 425, 5) + arrow(90, 425, 90, 210, 5) + rows(400, 290, ['about 400 metres', 'of solid rock'], 29, 36) + big(460, 400, 'copper cans with used fuel', 26) + big(330, 160, 'the way in', 25)
save('expl.23.1', 'A store deep in the rock, in Finland', b, None)
# ---------- 24 island ----------
b = rect(-10, 80, 820, 540, '#bfe0f2', 0) + path('M-10,590 L-10,470 C140,410 330,300 520,225 L545,250 C400,350 200,500 90,610 Z', '#dcc07a') + big(215, 430, 'nuclei we have made or found', 25).replace('<text', '<text transform="rotate(-29 215 430)"') + f'<ellipse cx="690" cy="215" rx="62" ry="36" fill="#dcc07a" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8"/>' + big(690, 226, '?', 40) + rows(655, 310, ['about 114 protons', 'and 184 neutrons'], 25, 31) + big(420, 190, '118 protons', 25) + line([(470, 200), (510, 226)], 3) + arrow(560, 560, 740, 560, 5) + big(650, 535, 'more neutrons', 24) + arrow(40, 420, 40, 250, 5) + rows(85, 200, ['more', 'protons'], 24, 28)
save('expl.24.0', 'Is there an island out there?', b)

# ---------- the steps: e1 ----------
def paper(x=60, y=85, w=680, h=450): return rect(x, y, w, h, WHITE, 6)
S7 = [p for q in hexpts(400, 300, 1, 120) for p in q]; M7 = (0, 3, 5)
save('setup.e1.0', '', paper() + ''.join(circ(*p, 59, COIN) for p in S7) + ''.join(dot(*S7[i], 15, RED) for i in M7))
save('setup.e1.1', '', paper() + ''.join(f'<circle cx="{p[0]}" cy="{p[1]}" r="59" fill="none" stroke="{INK}" stroke-width="4"/>' for p in S7) + ties([S7[0], S7[1], S7[3]], 120, 8, GREEN) + ''.join(dot(*S7[i], 13, RED) for i in M7) + big(600, 130, 'draw the rest', 27))
def cl(cx, cy, k, d, mark=0, seed=3):
    P = [p for q in hexpts(cx, cy, k, d) for p in q]; M = random.Random(seed).sample(P, mark); return ''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{d / 2}" fill="#fff" stroke="{INK}" stroke-width="3"/>' for p in P) + ''.join(dot(*p, d * .17, RED) for p in M)
b = paper() + cl(430, 310, 2, 84, 9) + ''.join(big(120, 310 + (j - 2) * 73 + 10, str(n), 34, TEAL) for j, n in enumerate((3, 4, 5, 4, 3))) + big(120, 128, 'in a row', 24, TEAL)
save('setup.e1.2', '', b)
b = paper(30, 85, 360, 450) + paper(410, 85, 360, 450) + cl(210, 290, 3, 46, 18) + cl(590, 290, 4, 37, 30) + big(210, 510, '37 circles', 28) + big(590, 510, '61 circles', 28)
save('setup.e1.3', '', b)
b = grid(150, 110, 520, 360, 40) + line([(150, 470), (680, 470)], 5) + line([(150, 470), (150, 100)], 5) + rect(190, 210, 80, 260, AMB, 2) + ''.join(big(x, 430, '?', 50, '#9aa3b5') for x in (360, 490, 620)) + ''.join(big(x, 508, str(n), 28) for x, n in ((230, 7), (360, 19), (490, 37), (620, 61))) + big(410, 550, 'number of circles', 27) + f'<g transform="translate(105 290) rotate(-90)">{big(0, 0, "hold for each piece", 27)}</g>'
save('setup.e1.4', '', b)
# e2
c6 = lambda L: ''.join(circ(x, y, 50, COIN) for x, y in L)
save('setup.e2.0', '', c6([(150 + i * 100, 300) for i in range(6)]))
save('setup.e2.1', '', c6([at(215, 290, 100, 60 * i) for i in range(6)]) + c6([(510 + i * 100, 240 + j * 100) for i in range(3) for j in range(2)]) + big(215, 480, 'ring', 30) + big(610, 480, 'block', 30))
save('setup.e2.2', '', c6([(400 + (i - r / 2) * 100, 210 + r * 86.6) for r in range(3) for i in range(r + 1)]))
b = ''.join(f'<g transform="translate({x} {y}) scale(.42)">{g}</g>' for x, y, g in ((10, 60, c6([(150 + i * 100, 300) for i in range(6)])), (475, 62, c6([at(215, 290, 100, 60 * i) for i in range(6)])), (75, 300, c6([(110 + i * 100, 240 + j * 100) for i in range(3) for j in range(2)])), (420, 290, c6([(350 + (i - r / 2) * 100, 210 + r * 86.6) for r in range(3) for i in range(r + 1)])))) + ''.join(big(x, y, '__ pairs', 28) for x, y in ((170, 265), (566, 280), (163, 520), (568, 520)))
save('setup.e2.3', '', b)
# a1
save('setup.a1.0', '', hillaxes() + pts(F5[:3]) + big(HX(2) + 130, HY(1.1) + 9, '2 pieces, 1.1', 25) + big(HX(4) + 110, HY(7.07) + 30, '4 pieces, 7.1', 25) + big(HX(12) + 90, HY(7.68) - 18, '12 pieces, 7.7', 25) + rows(530, 330, ['Two more dots to go:', '56 pieces, 8.8', '238 pieces, 7.6'], 27, 38, RED) + rows(540, 190, ['The dots for 2 and 4 sit', 'almost on the upright line.'], 25, 34))
save('setup.a1.1', '', hillaxes() + hill + pts(F5) + arrow(160, 420, 160, 250, 9, RED) + arrow(690, 245, 480, 195, 9, BLUE) + big(250, 340, 'joining', 28, RED) + big(590, 290, 'splitting', 28, BLUE))
b = pr(90, 200, 30) + ne(146, 200, 30) + big(215, 215, '+', 46) + pr(290, 200, 30) + ne(346, 200, 30) + arrow(410, 200, 480, 200, 7) + nuc(590, 200, 2, 2, 34) + big(218, 285, '4 pieces at 1.1 each', 27) + big(218, 325, '4 × 1.1 = 4.4', 31, RED) + big(590, 305, '4 pieces at 7.1 each', 27) + big(590, 345, '4 × 7.1 = 28.4', 31, RED) + big(400, 440, 'energy given out: 28.4 − 4.4 = ?', 32)
save('setup.a1.2', '', b + big(118, 145, 'heavy hydrogen', 24) + big(330, 145, 'heavy hydrogen', 24) + big(590, 125, 'helium-4', 27))
b = nuc(190, 250, 92, 146, 8) + arrow(330, 250, 410, 250, 7) + nuc(510, 250, 46, 73, 7) + nuc(700, 250, 46, 73, 7) + big(190, 420, '238 pieces at 7.6', 27) + big(610, 420, '238 pieces at 8.5', 27) + big(400, 500, 'gain for each piece: 8.5 − 7.6 = ?', 31, RED)
save('setup.a1.3', '', b)
# a2
save('setup.a2.0', '', small(True, False, False, x0=170, upto=4) + big(480, 130, 'carry on with the list', 26))
save('setup.a2.1', '', small(True, True, False, x0=170))
save('setup.a2.2', '', small(True, True, True, x0=170))
b = chart(f'<circle cx="{X4(146)}" cy="{Y4(92)}" r="10" fill="{RED}"/>' + big(X4(128), Y4(92) - 22, 'uranium-238', 25, RED) + big(330, 130, 'the whole chart', 26) + rect(X4(-1), Y4(11), 13.5 * 3.9, 12 * 3.9, 'none', 2) + big(X4(20) + 120, Y4(3), 'your page fits in here', 24))
save('setup.a2.3', '', b)
# a3
def dent(x0=430): return path(f'M{x0},400 H{x0 + 145} q10,16 45,16 q35,0 45,-16 H{x0 + 330} V440 H{x0} Z', DOUGH)
def ramp(extra=''): return rect(20, 440, 770, 20, '#9aa3b5', 6) + ''.join(rect(40, 440 - 40 * (i + 1), 130, 38, c, 4) for i, c in enumerate(('#c86f5a', '#6f9bc8', '#8fbf8a'))) + line([(70, 318), (430, 398)], 14, f'stroke="{WOOD}"') + dent() + extra
b = rect(60, 380, 680, 90, DOUGH, 14) + path('M310,381 q20,36 90,36 q70,0 90,-36', WHITE) + arrow(312, 340, 488, 340, 4) + arrow(488, 340, 312, 340, 4) + big(400, 320, '2 cm wide', 27) + big(590, 420, '4 mm deep', 27) + line([(515, 410), (430, 405)], 3) + rows(400, 200, ['the dough seen from the side,', '1 cm thick and pressed flat'], 28, 36)
save('setup.a3.0', '', b)
save('setup.a3.1', '', ramp(circ(365, 350, 26, BLUE) + big(365, 300, 'let go low', 27)) + big(620, 360, 'the dent', 26) + line([(620, 370), (618, 402)], 3) + big(105, 290, 'books', 26) + big(400, 520, 'slow marble: find the lowest place that still reaches the dent', 25))
save('setup.a3.2', '', ramp(circ(95, 290, 26, BLUE) + big(260, 290, 'let go at the top', 27)) + big(620, 360, 'the dent', 26) + line([(620, 370), (618, 402)], 3) + big(400, 520, 'fast marble', 28))
b = paper(120, 90, 560, 420) + line([(400, 90), (400, 510)], 4) + line([(120, 170), (680, 170)], 4) + big(260, 145, 'slow', 32) + big(540, 145, 'fast', 32) + big(260, 250, 'caught: __ of 10', 29) + big(540, 250, 'caught: __ of 10', 29) + ''
save('setup.a3.3', '', b + big(400, 555, 'what you saw, and why', 27))
# ch1
def face(x, y, r=46): return circ(x, y, r, WHITE) + dot(x - 16, y - 10, 6) + dot(x + 16, y - 10, 6) + f'<ellipse cx="{x}" cy="{y + 20}" rx="11" ry="14" fill="{INK}"/>'
def dig(x, y): return circ(x, y - 60, 20, WHITE) + line([(x, y - 40), (x + 10, y + 10)], 7) + line([(x + 2, y - 25), (x + 45, y + 5)], 6) + line([(x + 10, y + 10), (x - 8, y + 50)], 7) + line([(x + 10, y + 10), (x + 25, y + 50)], 7) + line([(x + 30, y - 20), (x + 65, y + 48)], 5)
b = paper(60, 90, 300, 420) + face(210, 190, 60) + dig(180, 380) + line([(120, 300), (300, 450)], 9, f'stroke="{RED}"') + ''.join(pan(x, 200, 120, 190) for x in (390, 520, 650)) + f'<g transform="translate(432 320) scale(.8)">{dig(0, 0)}</g>' + f'<g transform="translate(584 300) scale(.85)">{line([(-38, 30), (30, 30)], 8)}{circ(-42, 18, 15, WHITE)}{line([(10, 30), (35, 10)], 6)}</g>' + ''.join(poly([(660 + i * 32, 360), (676 + i * 32, 270), (692 + i * 32, 360)], INK) for i in range(3))
save('setup.ch1.0', '', b + big(210, 555, 'one picture', 28) + big(580, 555, 'a story in three pictures', 28))
def kid(x, y, c, hair=INK): return path(f'M{x-50},{y+190} q0,-120 50,-120 q50,0 50,120 z', c) + circ(x, y + 30, 40, '#c58a5c') + path(f'M{x-41},{y+28} q0,-46 41,-46 q41,0 41,46 q-20,-22 -41,-22 q-21,0 -41,22 z', hair)
b = kid(190, 240, '#6f5bc4') + kid(610, 240, TEAL) + paper(320, 270, 160, 150) + face(400, 345, 40) + big(190, 170, 'What does this say?', 28) + big(610, 170, 'I think...', 28) + rect(-10, 430, 820, 190, '#d9b98f', 0)
save('setup.ch1.1', '', b)
b = paper(70, 130, 280, 340) + paper(450, 130, 280, 340) + face(210, 300, 62) + arrow(362, 300, 435, 300, 8) + face(590, 220, 46) + ''.join(poly([(480 + i * 55, 440), (507 + i * 55, 310), (534 + i * 55, 440)], INK) for i in range(4)) + big(210, 515, 'first sign', 28) + big(590, 515, 'changed after the test', 28)
save('setup.ch1.2', '', b)
save('setup.ch1.3', '', paper(120, 90, 560, 420) + big(400, 150, 'this one worked best:', 27)+ f'<g transform="translate(290 170) scale(.55)">{face(200, 110, 60)}</g>' + big(400, 330, 'what can still go wrong:', 27) + ''.join(line([(170, y), (630, y)], 3, 'stroke="#9aa3b5"') for y in (385, 430, 475)))
# p1: India, a few hundred points of its outline would be too much here, so the steps show the page and the list
b = paper(60, 85, 680, 450)
ST = [('Kalpakkam', 'Tamil Nadu'), ('Kudankulam', 'Tamil Nadu'), ('Tarapur', 'Maharashtra'), ('Rawatbhata', 'Rajasthan'), ('Kakrapar', 'Gujarat'), ('Narora', 'Uttar Pradesh'), ('Kaiga', 'Karnataka')]
save('setup.p1.0', '', b + ''.join(dot(130, 130 + i * 57, 11, RED) + big(165, 140 + i * 57, n, 30, INK, 'start') + big(440, 140 + i * 57, s, 28, TEAL, 'start') for i, (n, s) in enumerate(ST)))
save('setup.p1.1', '', rect(-10, 80, 820, 220, WATER, 0) + rect(-10, 300, 820, 320, '#ecd9a4', 0) + path('M-10,350 Q200,320 400,352 T810,345 V385 Q600,360 400,392 T-10,392 Z', '#3b3740') + big(400, 200, 'sea', 32, BLUE) + big(400, 450, 'dark grains in the sand, some with thorium', 29) + big(400, 510, 'Kerala, Tamil Nadu and Odisha', 29))
save('setup.p1.2', '', b + line([(400, 85), (400, 535)], 4) + line([(60, 160), (740, 160)], 4) + big(230, 135, 'for', 32, GREEN) + big(570, 135, 'against', 32, RED) + ''.join(big(x, 210 + k * 105, 'who says it: ____', 26) + big(x, 250 + k * 105, 'why: ________', 26) for x in (230, 570) for k in range(3)))
save('setup.p1.3', '', b + big(400, 145, 'what each side can show', 29) + big(400, 300, 'what nobody knows yet', 29) + big(400, 440, 'my two questions', 29) + ''.join(line([(120, y), (680, y)], 3, 'stroke="#9aa3b5"') for y in (190, 230, 345, 385, 480, 515)))
for k, s in (('flow.a1', 'setup.a1.1'), ('flow.a2', 'setup.a2.1'), ('flow.a3', 'setup.a3.1')): open(f'{O}/{k}.svg', 'w').write(open(f'{O}/{s}.svg').read())

# ---------- flashcards ----------
S = lambda n, b: save(f'term.{n}', '', b)
S(3, pr(270, 180, 50) + pr(530, 180, 50) + arrow(210, 180, 120, 180) + arrow(590, 180, 680, 180) + pr(200, 420, 50) + el(600, 420, 42) + arrow(265, 420, 360, 420) + arrow(545, 420, 440, 420) + big(400, 280, 'the same: they push', 28) + big(400, 520, 'different: they pull', 28))
S(4, magnet(150, 250) + magnet(490, 250, True) + arrow(140, 380, 60, 380) + arrow(660, 380, 740, 380) + big(400, 190, 'the same ends', 29))
d = 84; S(5, nineteen(400, 290, 9, True))
S(6, pr(200, 290, 80) + ne(600, 290, 80) + circ(400, 290, 32, AMB) + arrow(440, 290, 505, 290, 5) + arrow(360, 290, 295, 290, 5) + big(400, 220, 'a pion', 30))
S(7, circ(400, 290, 185, WATER) + nuc(400, 290, 8, 10, 30))
S(8, nuc(210, 270, 6, 6, 32) + nuc(590, 270, 6, 8, 32) + big(210, 440, '6 protons, 6 neutrons', 26) + big(590, 440, '6 protons, 8 neutrons', 26) + big(400, 510, 'both are carbon', 29))
S(9, nuc(400, 250, 6, 6, 40) + big(400, 440, 'carbon-12:', 30) + big(400, 480, 'nobody has ever seen it change', 28))
S(10, nuc(190, 290, 2, 2, 40) + arrow(300, 290, 420, 290, 10, AMB) + big(360, 250, 'energy in', 27) + pr(500, 200, 38) + ne(660, 190, 38) + ne(510, 390, 38) + pr(680, 400, 38))
S(12, pr(110, 200, 36) + ne(178, 200, 36) + pr(110, 380, 36) + ne(178, 380, 36) + arrow(260, 290, 360, 290, 8) + nuc(500, 290, 2, 2, 42) + arrow(600, 290, 710, 290, 10, AMB) + big(655, 250, 'energy', 27))
S(13, nuc(180, 290, 92, 143, 8) + arrow(310, 290, 380, 290, 8) + nuc(490, 180, 36, 53, 9) + nuc(490, 410, 56, 86, 8) + ''.join(ne(680, y, 17) + arrow(620, y, 655, y, 4) for y in (230, 295, 360)))
S(14, rows(400, 210, ['2   8   20   28', '50   82   126'], 62, 90, RED) + big(400, 430, 'full shelves of protons or neutrons', 28))
S(15, ''.join(line([(200, y), (600, y)], 6) for y in (420, 310, 200)) + ''.join(circ(400 + (j - (k - 1) / 2) * 44, y - 20, 17, GREY) for y, k in ((420, 2), (310, 6)) for j in range(k)) + ''.join(circ(290 + j * 44, 180, 17, GREY) for j in range(3)) + big(400, 490, 'two full shelves, and one filling up', 28))
S(16, nuc(270, 300, 30, 45, 16) + arrow(430, 250, 570, 190, 7) + circ(620, 170, 24, AMB) + big(620, 250, 'something flies out', 27))
S(17, nuc(240, 290, 92, 142, 9) + arrow(390, 290, 520, 290, 7) + nuc(610, 290, 2, 2, 34) + big(610, 400, '2 protons, 2 neutrons', 26))
S(18, ne(170, 300, 60) + arrow(250, 300, 360, 300, 8) + pr(450, 300, 60) + arrow(530, 260, 620, 200, 6) + el(660, 175, 24) + big(170, 410, 'neutron', 28) + big(450, 410, 'proton', 28) + big(660, 250, 'electron', 28))
S(19, el(400, 270, 46, '+') + big(400, 390, 'as light as an electron, but plus', 28))
S(20, nuc(220, 290, 27, 33, 15) + wave(370, 290, 320, 30, 8, AMB, 7) + arrow(690, 290, 730, 290, 7, AMB) + big(540, 380, 'light we cannot see', 28))
S(21, path('M250,430 C360,430 350,150 400,150 C450,150 440,430 550,430 Z', '#d9b98f') + circ(140, 380, 28, AMB) + line([(180, 380), (300, 380)], 5) + dashed([(310, 380), (495, 380)], INK, 5) + arrow(505, 380, 620, 380, 5) + circ(665, 380, 28, AMB) + big(400, 490, 'through the wall, not over it', 28))
S(22, ''.join(rect(120, 130 + i * 90, 560 / 2 ** i, 62, AMB, 5) + big(120 + 560 / 2 ** i + 20, 172 + i * 90, t, 27, INK, 'start') for i, t in enumerate(('', 'after 1 half-life', 'after 2', 'after 3'))) + big(400, 172, 'all of them', 28))
S(23, quarks(230, 290, 'ddu', 100) + arrow(350, 290, 450, 290, 8) + quarks(570, 290, 'udu', 100, '#f0a79d') + big(230, 440, 'neutron', 28) + big(570, 440, 'proton', 28))
S(24, quarks(400, 290, 'udu', 150, '#f0a79d') + big(400, 500, 'three quarks in a proton', 28))
S(26, rect(260, 120, 280, 360, WATER, 10) + ne(90, 260, 18) + arrow(115, 260, 300, 260, 9, RED) + line([(300, 260), (370, 200), (420, 320), (480, 260)], 5, f'stroke="{RED}"') + ne(620, 290, 18) + arrow(500, 275, 560, 285, 5, RED, 12) + big(110, 210, 'fast', 28) + big(630, 240, 'slow', 28) + big(400, 440, 'moderator', 28))
S(27, ''.join(circ(x, 250, 80, '#e88b7d') + ''.join(circ(x + d, 335, 48, WHITE) + pr(x + d - (11 if h else 0), 335, 13) + (ne(x + d + 15, 335, 13) if h else '') for d in (-68, 68)) + big(x, 262, 'oxygen', 25) for x, h in ((210, 0), (590, 1))) + big(210, 450, 'water', 30) + big(590, 450, 'heavy water', 30) + big(590, 490, 'a neutron extra in each hydrogen', 22))
def fan():
    b = ''; L = [[290], [190, 390], [140, 240, 340, 440]]
    for i, c in enumerate(L):
        for y in c: b += circ(150 + i * 230, y, 34, AMB)
    for y in (190, 390): b += arrow(190, 290, 338, y, 5)
    for y, q in ((190, (140, 240)), (390, (340, 440))): b += ''.join(arrow(420, y, 568, z, 5) for z in q)
    return b
S(28, fan() + big(400, 530, 'each split starts more splits', 28))
S(29, nuc(230, 290, 36, 53, 11) + clock(460, 200, 60) + arrow(370, 310, 560, 310, 6) + ne(610, 310, 24) + big(500, 400, 'it comes out seconds later', 27))
S(30, rect(200, 260, 400, 240, WATER, 8) + ''.join(rect(x, 285, 34, 190, AMB, 4) for x in (235, 333, 433, 531)) + ''.join(rect(x, 110, 22, 250, INK, 4) for x in (290, 389, 488)) + arrow(650, 130, 650, 240, 7) + big(400, 550, 'black rods go in, the power goes down', 27))
S(32, circ(400, 270, 110, '#cbb5ea') + big(400, 300, 'Pu', 80) + big(400, 450, '94 protons', 30))
S(34, rect(270, 130, 260, 340, '#c87941', 26) + rect(270, 190, 260, 14, '#8d4f22', 0) + rect(270, 400, 260, 14, '#8d4f22', 0) + circ(400, 300, 62, AMB) + ''.join(path(f'M400,300 L{at(400, 300, 52, a - 30)[0]:.1f},{at(400, 300, 52, a - 30)[1]:.1f} A52,52 0 0 1 {at(400, 300, 52, a + 30)[0]:.1f},{at(400, 300, 52, a + 30)[1]:.1f} Z', INK) for a in (-90, 30, 150)) + circ(400, 300, 12, AMB) + big(400, 530, 'a sealed can of used fuel', 28))
S(35, nuc(400, 280, 118, 176, 11) + big(400, 530, '118 protons: oganesson', 29))
S(39, rect(180, 110, 440, 360, '#dfe5ee', 14) + rect(230, 180, 340, 250, WATER, 8) + ''.join(rect(x, 210, 30, 190, AMB, 4) for x in (265, 340, 430, 505)) + ''.join(rect(x, 125, 18, 170, INK, 4) for x in (308, 391, 474)) + arrow(620, 220, 720, 220, 8, RED) + big(690, 265, 'heat', 29, RED) + big(400, 530, 'orange: uranium, blue: water', 27))
# ---------- spotted ----------
save('spot.1', '', magnet(150, 250) + magnet(490, 250, True) + arrow(140, 380, 60, 380) + arrow(660, 380, 740, 380) + big(400, 190, 'N facing N', 29))
b = rect(250, 90, 300, 440, WHITE, 18) + rect(250, 90, 300, 80, GREEN, 14) + big(400, 142, 'dried spices', 30, WHITE) + f'<circle cx="400" cy="330" r="92" fill="none" stroke="{GREEN}" stroke-width="12" stroke-dasharray="44 14"/>' + circ(400, 300, 22, GREEN) + path('M400,345 q-62,-4 -62,24 q40,26 62,-4 q22,30 62,4 q0,-28 -62,-24', GREEN) + big(400, 480, 'irradiated', 28)
save('spot.2', '', b)
# ---------- flashcards: atom, nucleus, energy, matter ----------
def fuzzy(x, y, R): return ''.join(f'<circle cx="{x}" cy="{y}" r="{R * k}" fill="#5aa0e6" opacity="{o}"/>' for k, o in ((1, .14), (.68, .22), (.4, .35)))
b = fuzzy(300, 300, 215) + dot(300, 300, 9, INK) + arrow(590, 300, 322, 300)
save('term.0', '', b + big(670, 310, 'nucleus', 32), 'Really it is far smaller than this dot')
save('term.36', '', b + big(670, 310, 'nucleus', 32) + arrow(590, 180, 445, 195) + big(680, 190, 'electrons', 32), 'The cloud: where the electrons may be')
b = big(400, 120, 'before: two small nuclei', 28) + rect(100, 145, 600, 80, AMB, 6) + big(400, 195, 'all the energy', 29)
b += big(400, 315, 'after: they have joined', 28) + rect(100, 340, 430, 80, AMB, 6) + big(315, 390, 'in the new nucleus', 29) + rect(530, 340, 170, 80, '#f2a08f', 6) + big(615, 374, 'heat', 27) + big(615, 404, 'and light', 27)
b += dashed([(100, 232), (100, 334)]) + dashed([(700, 232), (700, 334)])
save('term.11', 'The total stays the same', b + big(400, 490, 'Both bars are equally long.', 28), 'The heat part is drawn much too big')
b = circ(150, 270, 72, COIN) + circ(150, 270, 56, '#e9cd80') + big(150, 290, '₹', 56) + nuc(400, 270, 6, 6, 22)
b += poly([at(650, 270, 88 if k % 2 == 0 else 40, -90 + 36 * k) for k in range(10)], '#ffd34d') + big(150, 420, 'a coin', 30) + big(400, 420, 'a nucleus', 30) + big(650, 420, 'a star', 30)
save('term.40', 'All of this is matter', b, 'Not to scale')

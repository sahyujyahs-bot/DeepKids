"""The pictures of sci.magnets.poles.L3: cards, steps, flashcards, things needed and two story pages.
python3 app/build/drawings_py/rw_poles_L3.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red = N, blue = S; inside iron or a magnet a short arrow is one tiny magnet, its point is N."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, BLUE, STL, WAT, WOOD, CRM, GRN, SKIN, ORG, GREY, YEL = '#e8593b', '#4aa3df', '#c9ced8', '#9fd6f2', '#d9b27c', '#fffdf5', '#7ab648', '#c98f63', '#f28c28', '#8f8f98', '#f6d860'
DB = '#2f6fb5'; WARN = '#b3261e'
def save(key, title, body, foot='', col=TEAL):
    f = foot if isinstance(foot, list) else [foot] if foot else []
    open(f'{O}/{key}.svg', 'w').write(wrap((big(400, 46, title, 32 if len(title) < 42 else 28) if title else '') + body + ''.join(big(400, 578 - 32 * (len(f) - 1 - i), s, 26 if len(s) < 54 else 24, col) for i, s in enumerate(f))))
def G(b, x=0, y=0, s=1, r=0, sx=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({s * sx} {s})">{b}</g>'
def arrow(x1, y1, x2, y2, w=8, col=INK, size=19):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (round(x2 - size * math.cos(a + d), 1), round(y2 - size * math.sin(a + d), 1)); s = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, s) + line([p(.55), (x2, y2), p(-.55)], w, s)
def av(cx, cy, L, ang, w=4, col=INK, size=12):  # an arrow centred on a point; 0 is up, 90 is to the right
    a = math.radians(ang); dx, dy = L / 2 * math.sin(a), -L / 2 * math.cos(a); return arrow(round(cx - dx, 1), round(cy - dy, 1), round(cx + dx, 1), round(cy + dy, 1), w, col, size)
def turn(cx, cy, r, a1, a2, w=8, col=ORG):  # a curved arrow, clockwise when a2 > a1
    p = lambda a: (round(cx + r * math.sin(math.radians(a)), 1), round(cy - r * math.cos(math.radians(a)), 1)); pts = [p(a1 + (a2 - a1) * i / 24) for i in range(25)]
    return line(pts[:-2], w, f'stroke="{col}"') + arrow(*pts[-4], *pts[-1], w, col)
def bar(cx, cy, w=200, h=56, rot=0, l='N', lab=True):  # a bar magnet; l is the pole at its left end before it is turned; the letters stay upright
    c = (RED, BLUE) if l == 'N' else (BLUE, RED); r = 'S' if l == 'N' else 'N'; a = math.radians(rot); f = h * .62
    b = G(rect(-w / 2, -h / 2, w / 2, h, c[0], 5) + rect(0, -h / 2, w / 2, h, c[1], 5), cx, cy, 1, rot)
    return b + (''.join(big(round(cx + k * w * .3 * math.cos(a), 1), round(cy + k * w * .3 * math.sin(a) + f * .36, 1), t, max(23, f)) for k, t in ((-1, l), (1, r))) if lab else '')
def blank(cx, cy, w=200, h=56, rot=0): return G(rect(-w / 2, -h / 2, w, h, '#b9c0cc', 5), cx, cy, 1, rot)
def clip(x, y, s=1, r=0): return G(path('M-9,24 L-9,-22 Q-9,-34 2,-34 Q13,-34 13,-22 L13,28 Q13,42 1,42 Q-15,42 -15,26 L-15,-16', w=5, col='#5d6475'), x, y, s, r)
def hand(x, y, sx=1, s=1, r=0, col='#2e8b57'): return G(rect(-150, -26, 110, 52, col, 10) + rect(-50, -32, 84, 64, SKIN, 24), x, y, s, r, sx) # a closed hand seen from above, its front at about x + 34
def grip(x, y, sx=1, s=1): return G(rect(6, -38, 24, 76, SKIN, 12) + rect(-18, -38, 24, 76, SKIN, 12) + rect(-42, -36, 24, 72, SKIN, 12), x, y, s, 0, sx) # the fingers, laid over what is held
def held(x, y, sx=1, l='N', w=190, h=54, lab=True, far=True):  # a hand with a bar magnet; the free end points to sx; x, y = that end
    cx = x - sx * w / 2; m = bar(cx, y, w, h, 0, l, lab) if l else blank(cx, y, w, h)
    return hand(x - sx * (w + 14), y, sx) + m + grip(x - sx * (w - 24), y, sx)
def finger(x, y, r=0): return G(rect(-130, -19, 134, 38, SKIN, 19), x, y, 1, r)
def q(x, y, s=80, col=ORG): return big(x, y, '?', s, col)
def table(y, f=WOOD): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def tub(x, y, w, h): return rect(x, y, w, h, '#3aa39a', 34) + rect(x + 16, y + 16, w - 32, h - 32, WAT, 24)
def lid(x, y, r=82): return circ(x, y, r, YEL) + circ(x, y, r * .88, '#fbe9a0')
def boat(x, y, rot=0, l='N', r=82, w=140, lab=True): return lid(x, y, r) + bar(x, y, w, r * .52, rot, l, lab)
def ruler(x, y, L, n, r=0): return G(rect(-8, 0, L + 16, 40, '#f2c879', 4) + ''.join(line([(L * i / n, 0), (L * i / n, 16)], 2.5) for i in range(n + 1)), x, y, 1, r)
def dough(x, y, w=150, h=50): return path(f'M{x-w/2},{y} Q{x-w/2},{y-h} {x},{y-h} Q{x+w/2},{y-h} {x+w/2},{y} Z', '#e9c98f')
def pencil(x, y0, y1): return rect(x - 9, y0 + 34, 18, y1 - y0 - 34, '#f2b632', 2) + poly([(x - 9, y0 + 34), (x, y0), (x + 9, y0 + 34)], '#f6e0b8')
def ring(x, y, up='N', w=170, h=40, r=0, lab=False):  # a ring magnet from the side: the upper half is one pole and the lower half is the other
    a, b = (RED, BLUE) if up == 'N' else (BLUE, RED); return G(rect(-w / 2, -h / 2, w, h / 2, a, 4) + rect(-w / 2, 0, w, h / 2, b, 4), x, y, 1, r) + (big(x + w / 2 + 26, y - 4, up, 25) + big(x + w / 2 + 26, y + 24, 'S' if up == 'N' else 'N', 25) if lab else '')
def parcel(x, y, t, w=230, h=100): return rect(x - w / 2, y - h / 2, w, h, '#ece6d6', 6) + ''.join(line([(x - w / 2 + 14, y + d), (x - w / 2 + 64, y + d)], 2, 'stroke="#9a9588"') + line([(x + w / 2 - 64, y + d), (x + w / 2 - 14, y + d)], 2, 'stroke="#9a9588"') for d in (-24, -8, 8, 24)) + rect(x - 12, y - h / 2, 24, h, YEL, 2) + circ(x, y, 27, '#fff') + big(x, y + 11, t, 32)
def pick(x, y, L=120, ang=0, w=11): return G(rect(-L / 2, -w / 2, L * .66, w, '#e8cf9f', 5) + rect(L * .16, -w / 2, L * .34, w, RED, 5), x, y, 1, ang) # a toothpick, red end right
def bendy(x, y, w=330, h=200, dark=True, r=0): return G(rect(-w / 2, -h / 2, w, h, '#4b4f5c' if dark else '#ffd76a', 8) + ('' if dark else big(0, -10, 'SHARMA', 34, WARN) + big(0, 32, 'SWEETS', 34, WARN)), x, y, 1, r)
def books(x, y, w, n=4): return ''.join(rect(x + i * w / n, y, w / n, 60, (RED, BLUE, GRN, ORG, '#a78bd0')[i % 5], 4) for i in range(n))
def side_kid(x, y, c, f=1, arms=True, badges=True):  # a child from the side, facing right when f = 1
    b = line([(-10, 120), (-10, 176)], 18, 'stroke="#3b4a6b"') + line([(12, 120), (12, 176)], 18, 'stroke="#3b4a6b"') + rect(-32, 6, 64, 124, c, 20) + circ(0, -34, 38, SKIN) + path('M-38,-30 A38,38 0 0 1 24,-64 Q4,-40 -14,-38 Q-20,-16 -32,-14 Z', INK) + circ(38, -30, 6, SKIN) + dot(20, -40, 4.5) + path('M16,-18 Q24,-12 30,-18', w=3)
    b += line([(0, 30), (74, 24)], 20) + line([(0, 30), (74, 24)], 13, f'stroke="{SKIN}"') if arms else line([(0, 36), (4, 96)], 20) + line([(0, 36), (4, 96)], 13, f'stroke="{SKIN}"')
    b = G(b, x, y, 1, 0, f)
    return b + ((rect(x + f * 34 - 17, y + 44, 34, 38, RED, 4) + big(x + f * 34, y + 73, 'N', 27, '#fff') + rect(x - f * 34 - 17, y + 44, 34, 38, BLUE, 4) + big(x - f * 34, y + 73, 'S', 27, '#fff')) if badges else '')
def card(x, y, a, b, s=1):  # a domino card
    half = lambda k, t: rect(k, -60, 90, 120, {'N': RED, 'S': BLUE}[t], 10) + big(k + 45, 18, t, 52, '#fff')
    return G(half(-90, a) + half(0, b), x, y, s) if a != 'I' else G(rect(-90, -60, 180, 120, '#b9c0cc', 10) + rect(-60, -24, 104, 12, '#6b7280', 4) + rect(-70, -34, 12, 32, '#6b7280', 3) + big(0, 36, 'IRON', 32), x, y, s)
def car(x, y, mag=True): return rect(x - 100, y - 54, 200, 54, '#e9a25a', 6) + circ(x - 62, y + 10, 26, TEAL) + circ(x + 62, y + 10, 26, TEAL) + dot(x - 62, y + 10, 6) + dot(x + 62, y + 10, 6) + (bar(x, y - 78, 180, 46, 0, 'N') + rect(x - 8, y - 104, 16, 54, '#fff5c9', 2) if mag else '')
def grains(x, y, w, h, nx, ny, f, L=38, w_=4, col=INK): return ''.join(av(x + w * (i + .5) / nx, y + h * (j + .5) / ny, L, f(i, j), w_, col) for i in range(nx) for j in range(ny))
def jum(seed): R = random.Random(seed); return lambda i, j: R.uniform(0, 360)
def phone(x, y, s=1, t=''): return G(rect(-40, -72, 80, 144, INK, 12) + rect(-32, -56, 64, 108, '#bfe3f5', 4) + (big(0, 8, t, 24) if t else circ(0, 0, 24, '#fff') + poly([(0, -20), (6, 0), (-6, 0)], RED) + poly([(0, 20), (6, 0), (-6, 0)], STL)), x, y, s)
def compass(x, y, r=60): return circ(x, y, r, STL) + circ(x, y, r * .84, '#fff') + poly([(x, y - r * .7), (x + 8, y), (x - 8, y)], RED) + poly([(x, y + r * .7), (x + 8, y), (x - 8, y)], GREY) + dot(x, y, 4)
def scissors(x, y, s=1, r=0): return G(line([(-10, 0), (110, -22)], 13, f'stroke="{GREY}"') + line([(-10, 0), (110, 22)], 13, f'stroke="{GREY}"') + ''.join(f'<ellipse cx="-44" cy="{k}" rx="30" ry="18" fill="none" stroke="{RED}" stroke-width="12"/>' for k in (-20, 20)) + dot(20, 0, 5), x, y, s, r)

# ---- opening
save('hook', 'The same two magnets', held(360, 300, 1, 'S') + held(440, 300, -1, 'S') + q(400, 220, 90), 'They jump together, or they push apart. Why?')
save('intro.0', 'A bar magnet', bar(400, 300, 480, 120) + big(190, 430, 'N end', 32, WARN) + big(610, 430, 'S end', 32, DB))
b = bar(215, 190, 240, 66, 0, 'S') + bar(585, 190, 240, 66, 0, 'S') + arrow(340, 130, 385, 130, 8, GRN) + arrow(460, 130, 415, 130, 8, GRN) + big(400, 268, 'N and S: they attract', 30)
save('summary', '', b + bar(190, 400, 240, 66, 0, 'S') + bar(610, 400, 240, 66, 0, 'N') + arrow(385, 340, 325, 340, 8, WARN) + arrow(415, 340, 475, 340, 8, WARN) + big(400, 480, 'N and N: they repel', 30))

# ---- cards
def clips(x, y, sg=1): R = random.Random(5); return ''.join(clip(x + dx, y + dy, .95, a * sg) for dx, dy, a in ((-46, 50, 24), (-22, 70, -12), (4, 54, 8), (28, 74, -20), (50, 48, 14), (-34, 110, 40), (10, 118, -30), (40, 112, 20)))
save('expl.0.0', 'Lifted out of a box of paper clips', clips(205, 180) + clips(595, 180, -1) + bar(400, 180, 520, 84) + big(205, 420, 'many clips', 29) + big(595, 420, 'many clips', 29) + big(400, 420, 'almost none', 29))
def coin(x, y): return path(f'M{x-120},{y} L{x-120},{y+54} A120,42 0 0 0 {x+120},{y+54} L{x+120},{y}', BLUE) + el(x, y, 120, 42, RED) + big(x, y + 14, 'N', 42) + big(x, y + 82, 'S', 38)
save('expl.0.1', 'Where are the poles?', bar(210, 270, 300, 80) + big(210, 390, 'bar magnet:', 29) + big(210, 428, 'at the two ends', 29) + coin(590, 250) + big(590, 390, 'round, flat magnet:', 29) + big(590, 428, 'on the two flat sides', 29), 'The round one shows its top and its edge.')
save('expl.1.0', 'Nobody is holding the magnet', tub(160, 80, 480, 440) + lid(400, 300, 150) + blank(400, 300, 230, 64, 55) + turn(400, 300, 178, 60, 8) + turn(400, 300, 178, 240, 188) + big(715, 250, 'lid', 29) + line([(690, 246), (540, 270)], 3) + big(80, 190, 'tub', 29) + line([(105, 186), (172, 200)], 3) + big(80, 400, 'water', 29) + line([(122, 394), (210, 420)], 3))
save('expl.1.1', 'Now it has stopped', tub(200, 110, 400, 380) + boat(400, 300, 90, 'N', 130, 210) + arrow(400, 150, 400, 78, 9, WARN) + big(510, 92, 'north', 32, WARN) + arrow(400, 450, 400, 530, 9, DB) + big(510, 530, 'south', 32, DB) + compass(710, 300, 62) + big(710, 400, 'compass', 27))
save('expl.2.0', 'N and S attract', bar(190, 290, 270, 80, 0, 'S') + bar(610, 290, 270, 80, 0, 'S') + arrow(200, 200, 320, 200, 10, GRN) + arrow(600, 200, 480, 200, 10, GRN), 'Each magnet is pulled towards the other one.')
save('expl.2.1', 'N and N repel. S and S repel.', bar(190, 200, 260, 74, 0, 'S') + bar(610, 200, 260, 74, 0, 'N') + arrow(310, 128, 190, 128, 10, WARN) + arrow(490, 128, 610, 128, 10, WARN) + bar(190, 420, 260, 74, 0, 'N') + bar(610, 420, 260, 74, 0, 'S') + arrow(310, 348, 190, 348, 10, WARN) + arrow(490, 348, 610, 348, 10, WARN), 'Each magnet is pushed away from the other one.')
b = ''
for y, gap, L in ((175, 300, 22), (325, 190, 54), (475, 80, 190)): x = 250 + gap; b += held(250, y, 1, 'S', 150) + lid(x + 76, y, 72) + bar(x + 76, y, 130, 40, 0, 'S') + arrow(x + 76, y - 84, x + 76 - L, y - 84, 9, GRN, 15)
save('expl.3.0', 'The closer, the stronger the pull', b, 'The longer the arrow, the stronger the pull.')
def gut(d, c='#f0a9a0'): return path(d, w=96, col=INK) + path(d, w=88, col=c) + path(d, w=52, col='#fbe3de')
b = gut('M-40,170 Q200,150 330,215 Q400,250 470,215 Q600,150 840,170') + gut('M-40,440 Q200,460 330,385 Q400,350 470,385 Q600,460 840,440')
save('expl.3.1', 'Why swallowed magnets are dangerous', b + circ(400, 236, 24, GREY) + circ(400, 364, 24, GREY) + arrow(330, 258, 330, 290, 8, WARN) + arrow(330, 342, 330, 310, 8, WARN) + big(150, 262, 'magnet', 27) + line([(200, 254), (374, 238)], 3) + big(655, 308, 'squeezed walls', 27, WARN) + line([(550, 300), (432, 300)], 3, f'stroke="{WARN}"') + big(180, 104, 'one fold of the gut', 27) + big(155, 528, 'another fold', 27), 'Tell a grown-up and go to a hospital at once.', WARN)
save('expl.4.0', 'One end is pushed, the other is pulled', bar(120, 300, 190, 62, 0, 'S') + lid(500, 300, 150) + bar(500, 300, 240, 66, -58, 'N') + arrow(470, 405, 590, 440, 10, WARN) + big(650, 490, 'N is pushed away', 28, WARN) + arrow(535, 190, 405, 205, 10, DB) + big(300, 150, 'S is pulled in', 28, DB) + turn(500, 300, 178, 80, 40) + turn(500, 300, 178, 260, 220) + big(120, 380, 'the other', 27) + big(120, 412, 'magnet', 27), 'So the boat turns until its S is in front.')
b = ''
for i, x in enumerate((140, 400, 660)): b += tub(x - 124, 110, 248, 380) + big(x, 530, ('1. pushed apart', '2. turning', '3. together')[i], 28)
b += boat(140, 205, 90, 'S', 62, 104) + boat(140, 400, 90, 'N', 62, 104) + arrow(222, 250, 222, 180, 7, WARN, 15) + arrow(222, 350, 222, 420, 7, WARN, 15)
b += boat(400, 205, 90, 'S', 62, 104) + boat(400, 400, 25, 'N', 62, 104) + turn(400, 400, 78, 130, 50, 7)
b += boat(660, 236, 90, 'S', 62, 104) + boat(660, 364, 90, 'S', 62, 104)
save('expl.4.1', 'Two boats, seen from above', b)
def rings(x=400, top=True): return table(500) + dough(x, 500, 230, 64) + pencil(x, 90, 470) + ring(x, 414, 'N', 190, 44, 0, True) + (ring(x, 270, 'S', 190, 44, 0, True) if top else '')
save('expl.5.0', 'Push up and weight down are equal', rings() + arrow(250, 290, 250, 200, 10, WARN) + big(165, 180, 'push from', 27, WARN) + big(165, 212, 'below', 27, WARN) + arrow(250, 310, 250, 400, 10, DB) + big(160, 360, 'its own', 27, DB) + big(160, 392, 'weight', 27, DB) + big(600, 350, 'gap', 27))
save('expl.5.1', 'Without the pencil', table(500) + dough(400, 500, 230, 64) + ring(400, 414, 'N', 190, 44, 0, True) + ring(440, 250, 'S', 190, 44, 38) + turn(440, 250, 130, 40, 110) + big(190, 250, 'it tips over', 30))
save('expl.6.0', 'Cut in the middle', bar(400, 170, 440, 84) + arrow(400, 250, 400, 325, 9) + big(470, 300, 'cut', 30) + bar(210, 410, 240, 84) + bar(590, 410, 240, 84) + line([(330, 470), (365, 510)], 3) + line([(470, 470), (435, 510)], 3) + big(400, 540, 'the two new poles', 29))
def inner(x, y, w, nx, L=True, R_=True): return rect(x, y, w, 180, '#eef1f6', 10) + grains(x + 8, y + 8, w - 16, 164, nx, 4, lambda i, j: 270, 46, 5)
save('expl.6.1', 'Inside a magnet', inner(110, 190, 580, 9) + big(60, 292, 'N', 46, WARN) + big(742, 292, 'S', 46, DB) + big(400, 430, 'All the points face left, so N is on the left.', 28) + big(400, 466, 'In the middle, each point meets a tail.', 28))
save('expl.6.2', 'The same magnet after a cut', inner(70, 190, 290, 5) + inner(440, 190, 290, 5) + big(36, 292, 'N', 40, WARN) + big(382, 250, 'S', 40, DB) + big(418, 330, 'N', 40, WARN) + big(764, 292, 'S', 40, DB) + big(215, 430, 'tails at the cut: S', 28, DB) + big(585, 430, 'points at the cut: N', 28, WARN))
save('expl.7.0', 'Inside plain steel', rect(110, 170, 580, 230, '#dfe4ec', 20) + grains(120, 180, 560, 210, 9, 4, jum(7), 44, 5) + big(400, 470, 'They point in all directions and cancel out.', 28))
def steel(y, ang): return rect(360, y - 62, 400, 124, '#dfe4ec', 16) + grains(368, y - 56, 384, 112, 6, 3, lambda i, j: ang, 42, 5)
save('expl.7.1', 'A magnet comes near', bar(170, 190, 260, 80, 0, 'S') + steel(190, 90) + big(385, 290, 'S', 34, DB) + big(560, 290, 'the steel, near end S', 27) + bar(170, 420, 260, 80, 0, 'N') + steel(420, 270) + big(385, 520, 'N', 34, WARN) + big(560, 520, 'the steel, near end N', 27))
save('expl.7.2', 'A chain of clips', bar(400, 150, 420, 84) + clip(230, 244, 1.5) + clip(230, 334, 1.5) + clip(230, 424, 1.5) + big(520, 330, 'The magnet holds the first clip,', 28) + big(520, 366, 'and each clip holds the next.', 28))
def cell(x, y, t, c): return rect(x, y, 200, 96, c, 8) + big(x + 100, y + 60, t, 34)
save('expl.8.0', 'What does your magnet do?', big(310, 170, 'your N end', 29, WARN) + big(560, 170, 'your S end', 29, DB) + big(110, 250, 'plain iron', 29) + cell(210, 190, 'pulls', '#dcefd0') + cell(460, 190, 'pulls', '#dcefd0') + big(110, 390, 'a magnet', 29) + cell(210, 330, 'pushes', '#ffd9cf') + cell(460, 330, 'pulls', '#dcefd0'), ['Both ends of yours are tried at the same place.', 'Only a magnet can be pushed.'])
def earth(cx, cy, r): return circ(cx, cy, r, '#8fd3f4') + ''.join(G(path(p, GRN, 3), cx, cy, r / 190) for p in ('M-150,-70 Q-110,-130 -50,-128 Q-20,-100 -60,-70 Q-70,-20 -110,-10 Q-150,-20 -150,-70Z', 'M60,-110 Q130,-90 150,-30 Q140,10 100,0 Q80,40 60,0 Q40,-60 60,-110Z', 'M-90,30 Q-40,40 -50,80 Q-70,140 -90,120 Q-120,70 -90,30Z', 'M90,80 Q130,70 120,110 Q100,130 80,110Z'))
save('expl.9.0', 'The Earth is a magnet', earth(300, 310, 205) + bar(300, 310, 290, 74, 90, 'S') + big(300, 92, 'far north', 27) + big(300, 548, 'far south', 27) + compass(650, 290, 92) + big(650, 180, 'N', 34, WARN) + big(650, 424, 'compass needle', 27), '')
save('expl.9.1', 'The top of the globe', f'<clipPath id="c"><rect x="0" y="70" width="800" height="420"/></clipPath><g clip-path="url(#c)">' + circ(400, 620, 470, '#8fd3f4') + path('M60,420 Q120,330 230,330 Q260,390 200,460 L150,620 L30,620Z', GRN, 3) + path('M740,420 Q680,310 560,330 Q540,400 620,460 L700,620 L800,620Z', GRN, 3) + el(400, 300, 190, 70, '#f4fbff') + '</g>' + line([(400, 90), (400, 290)], 5) + dot(400, 292, 11) + big(560, 104, 'North Pole: the Earth', 27) + big(560, 136, 'spins around it', 27) + circ(312, 312, 13, BLUE) + big(165, 150, 'magnetic pole (S)', 27, DB) + line([(190, 164), (304, 300)], 3, f'stroke="{DB}"'), 'They are some hundreds of kilometres apart.')
b = rect(130, 120, 540, 300, '#4b4f5c', 10) + ''.join(rect(130 + i * 54, 120, 54, 300, RED if i % 2 == 0 else BLUE, 0) + big(157 + i * 54, 282, 'NS'[i % 2], 32) for i in range(10))
save('expl.10.0', 'The hidden stripes', b, ['Really the whole side is dark,', 'and a stripe is only 2 or 3 millimetres wide.'])
def strips(x, y, n, first, s=46): return ''.join(rect(x + i * s, y, s, 50, RED if (i + first) % 2 == 0 else BLUE, 0) + big(x + i * s + s / 2, y + 35, 'NS'[(i + first) % 2], 27) for i in range(n))
b = ''
for k, (y, t, c) in enumerate(((120, 'hold', TEAL), (270, 'push', WARN), (420, 'hold', TEAL))): up = 14 if k == 1 else 0; b += strips(90, y + 50, 9, 0) + strips(90 + k * 46, y - up, 7, 1) + big(660, y + 62, t, 38, c)
save('expl.10.1', 'Seen from the side', b + arrow(430, 96, 500, 96, 7, ORG) , 'The top magnet moves one stripe to the right each time.')
def orb(x, y, r): return f'<ellipse cx="{x}" cy="{y}" rx="{r*.5}" ry="{r}" fill="none" stroke="{INK}" stroke-width="18"/><ellipse cx="{x}" cy="{y}" rx="{r*.5}" ry="{r}" fill="none" stroke="#d98b4a" stroke-width="11"/>'
save('expl.11.0', 'It jumped once', orb(170, 300, 130) + circ(60, 300, 30, RED) + big(60, 311, 'N', 30, '#fff') + big(60, 250, '?', 46, ORG) + arrow(96, 300, 150, 300, 7) + big(170, 490, 'ring of cold wire', 27) + rect(350, 130, 410, 300, CRM, 8) + line([(375, 370), (560, 370), (560, 220), (735, 220)], 7, f'stroke="{WARN}"') + big(465, 340, 'before', 27) + big(660, 195, 'after', 27) + big(555, 490, 'electricity in the wire', 27))

# ---- flashcards
T = lambda i, b: save(f'term.{i}', '', b)
T(0, clips(205, 190) + clips(595, 190, -1) + bar(400, 190, 520, 90) + big(205, 430, 'pole', 36) + big(595, 430, 'pole', 36))
T(1, tub(200, 130, 400, 400) + boat(400, 330, 90, 'N', 130, 210) + arrow(400, 185, 400, 84, 10, WARN) + big(520, 92, 'north', 38, WARN))
T(2, tub(200, 60, 400, 400) + boat(400, 260, 90, 'N', 130, 210) + arrow(400, 405, 400, 510, 10, DB) + big(520, 520, 'south', 38, DB))
T(3, bar(190, 320, 280, 90, 0, 'S') + bar(610, 320, 280, 90, 0, 'S') + arrow(190, 210, 330, 210, 12, GRN, 24) + arrow(610, 210, 470, 210, 12, GRN, 24))
T(4, bar(190, 320, 280, 90, 0, 'S') + bar(610, 320, 280, 90, 0, 'N') + arrow(330, 210, 190, 210, 12, WARN, 24) + arrow(470, 210, 610, 210, 12, WARN, 24))
def end(x, y, t, sx): return G(path('M0,-50 L150,-50 L150,-25 L140,-10 L154,10 L142,28 L150,50 L0,50 Z', RED if t == 'N' else BLUE), x, y, 1, 0, sx) + big(x + sx * 62, y + 18, t, 50)
T(5, end(370, 180, 'N', -1) + end(430, 180, 'N', 1) + end(370, 380, 'S', -1) + end(430, 380, 'S', 1) + big(400, 500, 'the same kind', 36))
T(6, end(370, 280, 'N', -1) + end(430, 280, 'S', 1) + big(400, 430, 'different kinds', 36))
T(7, held(290, 300, 1, 'S') + lid(600, 300, 120) + bar(600, 300, 200, 60, 0, 'S') + arrow(470, 210, 340, 210, 11, GRN, 22) + big(405, 180, 'force', 34) + big(395, 420, 'gap', 34))
def fline(a):  # follow the field from the N end (left) to the S end (right)
    x, y = 265 + 12 * math.cos(a), 300 + 12 * math.sin(a); P = []
    for _ in range(2000):
        fx = fy = 0
        for px, g_ in ((265, 1), (535, -1)): d = math.hypot(x - px, y - 300) ** 3; fx += g_ * (x - px) / d; fy += g_ * (y - 300) / d
        m = math.hypot(fx, fy); x += 4 * fx / m; y += 4 * fy / m; P.append((round(x, 1), round(y, 1)))
        if math.hypot(x - 535, y - 300) < 8: break
    return P
b = ''
for deg in (45, 72, 96):
    for sg in (-1, 1): P = fline(math.radians(sg * deg)); m = len(P) // 2; b += line(P, 4, 'stroke="#5b6fc0"') + arrow(*P[m - 3], *P[m + 3], 5, '#5b6fc0', 18)
T(8, b + bar(400, 300, 300, 80))
T(9, bar(400, 130, 420, 90) + clip(230, 236, 1.7) + clip(230, 340, 1.7) + clip(230, 444, 1.7) + big(540, 300, 'each clip is a magnet', 29) + big(540, 338, 'while it hangs here', 29))
T(10, bar(400, 300, 480, 130))

# ---- a1
save('setup.a1.0', '', held(350, 300, 1, 'S') + held(450, 300, -1, 'S') + q(400, 215, 80))
save('setup.a1.1', '', table(360) + held(330, 330, 1, None) + bar(560, 330, 190, 54, 0, 'N') + q(440, 250, 80))
save('setup.a1.2', '', bar(400, 270, 420, 110, 0, 'N', False) + line([(215, 345), (215, 420)], 4) + line([(585, 345), (585, 420)], 4) + big(215, 465, 'pole', 38) + big(585, 465, 'pole', 38))
# ---- e1
save('setup.e1.0', '', tub(120, 60, 560, 480) + lid(400, 300, 140) + blank(400, 300, 220, 62, 30) + big(590, 130, 'water', 30) + big(335, 390, 'lid', 30))
save('setup.e1.1', '', tub(60, 90, 420, 430) + lid(270, 310, 120) + blank(270, 310, 190, 60, 90) + rect(246, 224, 48, 46, '#fff', 4) + big(270, 259, 'N', 34, WARN) + rect(246, 350, 48, 46, '#fff', 4) + big(270, 385, 'S', 34, DB) + arrow(270, 150, 270, 62, 9) + big(355, 66, 'north', 30) + hand(700, 205, -1) + blank(560, 205, 190, 56) + grip(640, 205, -1) + q(440, 190, 70) + phone(700, 430) + big(590, 430, 'compass', 27))
def tubside(y): return path(f'M40,{y} L70,540 L730,540 L760,{y} Z', '#3aa39a') + path(f'M54,{y+22} L80,528 L720,528 L746,{y+22} Z', WAT, 2)
b = tubside(360) + rect(440, 356, 240, 24, YEL, 8) + bar(560, 330, 200, 50, 0, 'N') + held(300, 300, 1, 'N') + ruler(300, 218, 160, 8) + dashed([(300, 262), (300, 330)]) + dashed([(460, 262), (460, 312)]) + big(380, 200, 'gap', 32)
save('setup.e1.2', '', b + arrow(130, 210, 220, 210, 8, ORG) + big(150, 180, 'slowly', 29))
save('setup.e1.3', '', tub(60, 90, 680, 420) + boat(230, 310, 0, 'S', 120, 190) + boat(570, 310, 0, 'N', 120, 190) + q(400, 335, 110))
save('setup.e1.4', '', tub(60, 110, 680, 400) + hand(110, 320, 1) + hand(690, 320, -1) + boat(240, 320, 0, 'S', 112, 190) + boat(560, 320, 0, 'N', 112, 190) + dashed([(335, 290), (335, 210)]) + dashed([(465, 290), (465, 210)]) + line([(335, 222), (465, 222)], 4) + big(400, 200, '5 cm', 34) + G(rect(-20, -16, 70, 30, SKIN, 14), 150, 320) + G(rect(-50, -16, 70, 30, SKIN, 14), 650, 320))
def sheet(x, y, w, h, nx, ny): return rect(x, y, w, h, CRM, 6) + ''.join(line([(x + w * i / nx, y), (x + w * i / nx, y + h)], 3) for i in range(1, nx)) + ''.join(line([(x, y + h * j / ny), (x + w, y + h * j / ny)], 3) for j in range(1, ny))
def pen(x, y, r=-50, c='#f2b632'): return G(rect(0, -11, 130, 22, c, 2) + poly([(0, -11), (-28, 0), (0, 11)], '#f6e0b8'), x, y, 1, r)
save('setup.e1.5', '', sheet(90, 110, 620, 380, 4, 6) + ''.join(big(90 + 155 * (i + .5), 152, t, 25) for i, t in enumerate(('poles', 'try', 'gap', 'after'))) + pen(590, 400))
# ---- e2
save('setup.e2.0', '', bendy(400, 400, 380, 190) + big(400, 412, 'dark side up', 30, '#fff') + G(rect(-190, -95, 380, 190, '#ffd76a', 8), 430, 190, 1, -8) + big(430, 200, 'picture side up', 30) + arrow(660, 230, 660, 330, 9, ORG))
save('setup.e2.1', '', bendy(360, 330, 420, 210) + G(rect(-210, -105, 420, 210, '#ffd76a', 8), 385, 310) + hand(232, 300) + finger(352, 300) + arrow(430, 300, 560, 300, 9, ORG) + arrow(470, 330, 470, 400, 9, ORG) + ruler(175, 470, 420, 14) + big(660, 498, 'ruler', 28) + big(400, 160, 'first along, then across', 30))
save('setup.e2.2', '', bendy(230, 250, 300, 180, False) + bendy(230, 430, 300, 110, False) + big(230, 120, 'picture on picture', 29) + clip(600, 250, 2.2, 20) + big(600, 420, 'paper clip', 29) + q(470, 290, 80))
save('setup.e2.3', '', bendy(250, 300, 330, 220) + dashed([(345, 180), (345, 420)], '#fff', 5) + scissors(350, 480, 1.1, -90) + big(200, 150, 'about 1 cm wide', 28) + arrow(300, 162, 372, 200, 5) + rect(540, 90, 200, 430, '#eef2f7', 16) + line([(540, 230), (740, 230)], 4) + rect(560, 130, 12, 70, GREY, 4) + q(650, 400, 100))
# ---- a2
save('setup.a2.0', '', table(400) + parcel(210, 350, 'A') + parcel(590, 350, 'B') + line([(330, 460), (470, 460)], 4) + big(400, 500, '30 cm apart', 28))
save('setup.a2.1', '', table(440) + parcel(560, 380, 'A', 260, 110) + hand(700, 296, -1, 1, -40) + held(390, 380, 1, 'S') + big(200, 270, 'first N, then S', 30) + big(200, 306, 'at the same place', 30))
save('setup.a2.2', '', parcel(200, 180, 'A', 220, 90) + parcel(200, 340, 'B', 220, 90) + sheet(380, 110, 340, 300, 2, 3) + big(465, 172, 'my N', 28, WARN) + big(635, 172, 'my S', 28, DB) + big(465, 272, '?', 44, ORG) + big(635, 272, '?', 44, ORG) + big(465, 372, '?', 44, ORG) + big(635, 372, '?', 44, ORG), 'pull or push?')
# ---- a3
def gring(x, y, r=0, w=190): return G(rect(-w / 2, -22, w, 44, GREY, 6), x, y, 1, r)
save('setup.a3.0', '', table(500) + dough(400, 500, 230, 64) + pencil(400, 190, 470) + gring(400, 414) + gring(400, 110) + hand(565, 110, -1) + grip(500, 110, -1) + arrow(300, 150, 300, 250, 9, ORG))
save('setup.a3.1', '', table(500) + dough(400, 500, 230, 64) + pencil(400, 110, 470) + gring(400, 414) + gring(400, 290) + finger(330, 262, 50) + arrow(560, 250, 560, 330, 9, ORG) + big(660, 300, 'press', 32))
save('setup.a3.2', '', table(500) + dough(400, 500, 230, 64) + gring(400, 414) + gring(400, 240) + hand(565, 240, -1) + grip(500, 240, -1) + q(400, 355, 80))
# ---- a4
def rows(x, y, n): return ''.join(pick(x + 74 + 138 * i, y + 42 * j, 130, 0, 14) for i in range(n) for j in range(4))
save('setup.a4.0', '', rect(108, 190, 584, 200, CRM, 6) + rows(124, 228, 4) + big(400, 460, '4 rows, 4 toothpicks in each row', 30))
save('setup.a4.1', '', rect(40, 190, 300, 200, CRM, 6) + rows(52, 228, 2) + rect(460, 190, 300, 200, CRM, 6) + rows(472, 228, 2) + q(400, 310, 90) + ''.join(rect(x, 450, 66, 60, '#fff', 4) + big(x + 33, 494, t, 42, c) for x, t, c in ((310, 'N', WARN), (424, 'S', DB))))
save('setup.a4.2', '', rect(140, 190, 170, 200, CRM, 6) + rows(148, 228, 1) + rect(490, 190, 170, 200, CRM, 6) + rows(498, 228, 1) + q(400, 310, 90))
# ---- games
save('setup.g1.0', '', side_kid(250, 210, GRN, 1, False) + side_kid(550, 210, ORG, 1, False) + line([(-10, 390), (810, 390)], 4) + big(400, 480, 'N in front, S at the back', 32))
save('setup.g1.1', '', line([(-10, 380), (810, 380)], 4) + side_kid(110, 200, GRN, 1, False) + side_kid(280, 200, ORG, 1, False) + q(195, 110, 60) + side_kid(530, 200, BLUE, 1, False) + side_kid(700, 200, '#a78bd0', -1, False) + q(615, 110, 60) + big(400, 480, 'Freeze! Attract or repel?', 32))
save('setup.g1.2', '', line([(-10, 400), (810, 400)], 4) + ''.join(side_kid(130 + i * 165, 220, c, 1, True) for i, c in enumerate((GRN, ORG, '#a78bd0', YEL))) + big(400, 500, 'one long magnet', 32))
save('setup.g2.0', '', table(-20, '#f0dfba') + card(180, 180, 'N', 'N') + card(420, 180, 'S', 'S') + card(650, 190, 'I', 'I') + card(200, 400, 'N', 'S') + card(430, 400, 'N', 'S') + card(650, 400, 'N', 'N'))
save('setup.g2.1', '', table(-20, '#f0dfba') + card(150, 250, 'S', 'N') + card(332, 250, 'S', 'S') + card(590, 430, 'S', 'N') + hand(714, 430, -1, .9) + q(500, 275, 90))
save('setup.g2.2', '', table(-20, '#f0dfba') + card(190, 300, 'S', 'N') + card(372, 300, 'S', 'N') + card(554, 300, 'I', 'I') + big(715, 312, 'closed', 32, WARN))
# ---- project and challenge
save('setup.p1.0', '', rect(230, 130, 340, 320, '#e9a25a', 8) + ''.join(rect(130, y - 7, 540, 14, '#c99a62', 6) + rect(236, y - 16, 328, 32, '#ffd0c4', 4) + ''.join(rect(x, y - 20, 24, 40, '#fff5c9', 2) for x in (280, 490)) + rect(104, y - 52, 32, 104, TEAL, 8) + rect(664, y - 52, 32, 104, TEAL, 8) for y in (210, 370)) + big(400, 300, 'straw, with a skewer in it', 27) + big(400, 510, 'the car from below', 30) + big(120, 90, 'bottle cap', 27))
save('setup.p1.1', '', table(420) + car(540, 384) + held(330, 306, 1, None) + q(385, 260, 80) + big(540, 200, 'N at the back', 29))
save('setup.p1.2', '', table(-20, '#f0dfba') + books(120, 150, 560, 5) + books(120, 350, 560, 5) + rect(135, 232, 130, 96, '#e9a25a', 6) + bar(200, 280, 120, 32, 0, 'N') + line([(120, 460), (680, 460)], 4) + line([(120, 448), (120, 472)], 4) + line([(680, 448), (680, 472)], 4) + big(400, 505, '1 metre', 32))
save('setup.p1.3', '', table(-20, '#f0dfba') + books(60, 130, 680, 6) + books(60, 360, 680, 6) + rect(400, 222, 170, 106, '#e9a25a', 6) + bar(485, 275, 150, 36, 0, 'N') + held(345, 275, 1, None, 150, 44) + arrow(590, 275, 700, 275, 9, ORG) + phone(690, 510, .8, '0:08'))
save('setup.c1.0', '', table(430) + bar(400, 396, 300, 64) + bar(400, 250, 300, 64) + hand(650, 250, -1) + grip(572, 250, -1) + q(400, 346, 70))
save('setup.c1.1', '', ''.join(rect(70 + i * 230, 130, 200, 270, CRM, 8) + big(170 + i * 230, 290, f'{i+1}', 70, '#c9c2ae') for i in range(3)) + pen(560, 470, -40))
save('setup.c1.2', '', table(470) + rect(270, 130, 260, 120, '#e7e2f5', 12) + q(400, 220, 80) + rect(270, 330, 260, 120, '#e7e2f5', 12) + q(400, 420, 80) + rect(90, 282, 270, 14, '#fff', 2) + hand(60, 290, 1, .8) + arrow(380, 290, 470, 290, 8, ORG) + big(620, 300, 'paper', 30))
save('setup.c1.3', '', table(450) + bar(400, 418, 300, 60) + bar(400, 290, 300, 60) + q(150, 320, 110) + q(650, 320, 110) + big(400, 160, 'What keeps it in place?', 34))

# ---- things needed
L = lambda x, y, t: big(x, y, t, 25)
two = lambda x, y, w=170: bar(x, y - 30, w, 46) + bar(x, y + 30, w, 46) + L(x, y + 88, '2 bar magnets')
save('flow.a1', '', two(220, 270, 260) + rect(480, 220, 250, 26, WOOD, 4) + rect(500, 246, 18, 110, WOOD, 2) + rect(692, 246, 18, 110, WOOD, 2) + L(605, 400, 'smooth table'))
save('flow.e1', '', two(140, 130) + lid(330, 120, 54) + lid(440, 120, 54) + L(385, 218, '2 plastic lids') + tub(530, 40, 230, 160) + L(645, 236, 'plastic tub, water') + ruler(50, 360, 220, 15) + L(160, 440, 'ruler') + rect(330, 350, 140, 50, '#fff', 3) + pen(420, 360, -40) + L(400, 440, 'paper strip, pen') + phone(650, 370) + L(650, 480, 'compass'))
save('flow.e2', '', bendy(150, 180, 210, 130) + bendy(270, 250, 210, 130, False) + L(210, 360, '2 bendy fridge magnets') + ruler(460, 170, 260, 15) + L(590, 250, 'ruler') + scissors(250, 460, .9) + L(260, 530, 'scissors') + clip(590, 420, 1.7, 20) + L(590, 530, 'steel paper clip'))
bolt = lambda x, y: rect(x - 90, y - 16, 170, 32, GREY, 4) + rect(x - 112, y - 34, 32, 68, GREY, 6) + ''.join(line([(x + k, y - 16), (x + k, y + 16)], 2) for k in range(10, 78, 11))
paper = lambda x, y: rect(x - 90, y - 60, 180, 120, '#ece6d6', 4) + ''.join(line([(x - 74, y - 40 + 16 * k), (x + 74, y - 40 + 16 * k)], 2, 'stroke="#9a9588"') for k in range(6))
tape = lambda x, y: circ(x, y, 42, YEL) + circ(x, y, 22, '#fff')
save('flow.a2', '', two(200, 160, 220) + bolt(590, 150) + L(590, 248, 'steel bolt or nail') + paper(190, 400) + paper(215, 420) + L(200, 530, '2 sheets of newspaper') + tape(590, 410) + L(590, 500, 'tape'))
oring = lambda x, y: f'<path class="o" fill-rule="evenodd" d="M{x-60},{y} a60,60 0 1 0 120,0 a60,60 0 1 0 -120,0 M{x-20},{y} a20,20 0 1 1 40,0 a20,20 0 1 1 -40,0" fill="{GREY}"/>'
save('flow.a3', '', ''.join(oring(120 + i * 135, 190) for i in range(3)) + L(255, 300, '3 or 4 ring magnets') + G(pencil(0, -130, 130), 640, 190) + L(640, 370, 'pencil') + dough(300, 480, 220, 90) + L(300, 530, 'dough or clay'))
save('flow.a4', '', ''.join(rect(80, 110 + 17 * i, 210, 8, '#e8cf9f', 3) for i in range(16)) + L(185, 430, '16 toothpicks') + pen(430, 190, 0, RED) + L(480, 250, 'red pen') + tape(680, 180) + L(680, 262, 'tape or string') + ''.join(rect(x, 360, 70, 60, '#fff', 3) + big(x + 35, 404, t, 38) for x, t in ((450, 'N'), (535, 'S'))) + pen(650, 400, 0) + L(590, 480, 'paper slips, pencil'))
save('flow.p1', '', rect(50, 110, 170, 80, '#e9a25a', 6) + L(135, 232, 'matchbox') + ''.join(circ(300 + 62 * i, 150, 28, TEAL) for i in range(4)) + L(393, 232, '4 bottle caps') + ''.join(rect(540, 110 + 28 * i, 220, 9, '#c99a62', 4) for i in range(2)) + ''.join(rect(540, 170 + 24 * i, 170, 14, '#ffd0c4', 4) for i in range(2)) + L(650, 252, '2 skewers, 2 straws') + two(140, 380, 180) + tape(330, 380) + scissors(440, 390, .7) + L(390, 468, 'tape, scissors') + books(560, 350, 200, 4) + L(660, 468, 'books'))
save('flow.c1', '', two(160, 170, 200) + L(160, 290, 'or ring magnets') + G(pencil(0, -90, 90), 340, 170) + G(pencil(0, -90, 90), 380, 170) + L(365, 300, 'pencils') + ''.join(rect(460, 110 + 26 * i, 160, 14, '#ffd0c4', 4) for i in range(3)) + L(540, 230, 'straws') + path('M690,80 L700,250 L760,250 L770,80 Z', '#dff1fa') + L(715, 300, 'clear glass') + tape(150, 430) + L(150, 510, 'tape') + circ(400, 430, 34, '#fff') + path('M434,430 Q470,470 500,420', w=4) + L(410, 510, 'thread') + dough(640, 470, 190, 76) + L(640, 510, 'dough or clay'))

# ---- roots and story
save('roots.0', 'Magnet boats, seen from above', b0 := ''.join(tub(x - 124, 110, 248, 380) for x in (140, 400, 660)) + boat(140, 205, 90, 'S', 62, 104) + boat(140, 400, 90, 'N', 62, 104) + arrow(222, 250, 222, 180, 7, WARN, 15) + arrow(222, 350, 222, 420, 7, WARN, 15) + boat(400, 205, 90, 'S', 62, 104) + boat(400, 400, 25, 'N', 62, 104) + turn(400, 400, 78, 130, 50, 7) + boat(660, 236, 90, 'S', 62, 104) + boat(660, 364, 90, 'S', 62, 104) + big(140, 530, 'they push apart', 27) + big(400, 530, 'one turns', 27) + big(660, 530, 'they stay together', 27))
def wagon(x, y, c): return rect(x - 95, y - 80, 190, 80, c, 12) + ''.join(rect(x + k, y - 64, 44, 34, CRM, 6) for k in (-66, 22)) + ''.join(circ(x + k, y + 8, 25, '#a8642a') + dot(x + k, y + 8, 7) for k in (-54, 54)) + ''.join(rect(x + k, y - 36, 10, 26, GREY, 3) for k in (-105, 95))
save('story.2', '', rect(-10, -10, 820, 420, '#fbeed3', 0) + table(400, '#b98a55') + wagon(210, 366, YEL) + wagon(560, 366, GRN) + ''.join(line([(330, 300 + 24 * i), (400 - 12 * i, 300 + 24 * i)], 4, f'stroke="{GREY}"') for i in range(3)) + arrow(520, 240, 650, 240, 10, ORG))
save('story.3', '', rect(-10, -10, 820, 360, '#fbeed3', 0) + table(340, '#b98a55') + path('M90,250 L140,520 L560,520 L610,250 Z', '#4aa3df') + el(350, 250, 260, 62, '#3b8fc9') + el(350, 256, 236, 50, WAT) + el(350, 256, 130, 28, '#dfe4ec') + el(350, 250, 118, 22, '#eef2f7') + el(350, 240, 46, 14, '#b5713f') + rect(338, 148, 24, 90, GREY, 10) + big(350, 440, 'plastic tub', 28, '#fff') + big(140, 130, 'round magnet', 28) + line([(248, 130), (332, 170)], 3) + big(590, 130, 'clay', 28) + line([(570, 142), (392, 236)], 3) + big(665, 200, 'tiffin lid', 28) + line([(620, 212), (476, 250)], 3))
def train(x, y, cs, s): return ''.join(G(wagon(0, 0, c) + (rect(-60, -124, 20, 46, '#3a4060', 3) + rect(-34, -112, 100, 34, GREY, 6) if i == 0 else ''), x + 210 * s * i, y, s) for i, c in enumerate(cs))
save('spot.3', '', rect(-10, -10, 820, 410, '#fbeed3', 0) + table(400, '#b98a55') + train(95, 372, (RED, YEL, BLUE, GRN), .92) + ''.join(line([(192 + 193 * i, 250), (192 + 193 * i, 318)], 3) for i in range(3)) + big(385, 232, 'magnets touch and hold', 28))
save('story.5', '', rect(-10, -10, 820, 410, '#fbeed3', 0) + table(400, '#b98a55') + train(70, 380, (RED, YEL, GRN, RED), .62) + path('M540,250 L760,250 L760,440 L540,440 Z', '#d9ab6a') + poly([(540, 250), (490, 200), (620, 205), (650, 250)], '#c9975a') + poly([(760, 250), (800, 205), (690, 205), (650, 250)], '#c9975a') + rect(575, 310, 150, 64, CRM, 3) + big(650, 352, 'Bengaluru', 26) + big(260, 500, 'any carriage fits any other', 28))

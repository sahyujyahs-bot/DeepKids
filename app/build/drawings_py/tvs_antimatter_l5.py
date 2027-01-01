"""The pictures of sci.the-very-small.antimatter.L5: the opening, the cards, every step of the activities and some flashcards.
python3 app/build/drawings_py/tvs_antimatter_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red = plus, blue = minus, grey = no charge, yellow wave = light."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, BLUE, GREY, AMB, WHITE, YEL = '#d23c2a', '#2f6fb5', '#b9c3d3', '#e8a317', '#ffffff', '#ffd84d'
SKIN, WOOD, STEEL, BLACK, PALE, PAPER = '#b97a4b', '#d9b382', '#cfd6df', '#3a2a24', '#f1dfb8', '#fffdf5'

def save(key, title, body, foot=None):
    t = big(400, 52, title, 34 if len(title) < 38 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 23, TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def ball(x, y, r, s, name='', fs=None):
    c = RED if s[0] == '+' else BLUE if s[0] in '−-' else GREY
    return circ(x, y, r, c) + big(x, y + (fs or r) * .36, s, fs or r, WHITE if c != GREY else INK) + (big(x, y + r + 32, name, 25) if name else '')
def ring(x, y, r, col='#9aa3b5', w=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="7 8"/>'
def at(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))
def wave(x1, y1, x2, y2, n=5, amp=11, w=6, col=AMB, head=True):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; M = L - (22 if head else 0); p = []
    for i in range(121):
        t = M * i / 120; s = amp * math.sin(2 * math.pi * n * i / 120); p.append((round(x1 + ux * t - uy * s, 1), round(y1 + uy * t + ux * s, 1)))
    return line(p, w, f'stroke="{col}"') + (arrow(x2 - ux * 24, y2 - uy * 24, x2, y2, w, col) if head else '')
def atom(cx, cy, core, outer, R, r=17, e=12):
    """core: list of signs in the middle, outer: signs on the ring"""
    b = ring(cx, cy, R); n = len(core)
    for k, s in enumerate(core):
        x, y = (cx, cy) if n == 1 else at(cx, cy, r * 1.05, 45 + k * 360 / n); b += ball(x, y, r, s, fs=r * 1.5 if len(s) == 1 else r)
    for k, s in enumerate(outer): x, y = at(cx, cy, R, -40 + k * 360 / len(outer)); b += ball(x, y, e, s, fs=e * 1.7)
    return b
def star(x, y, r, c=YEL, n=10): return poly([(round(a, 1), round(b, 1)) for a, b in (at(x, y, r if k % 2 == 0 else r * .5, k * 180 / n) for k in range(2 * n))], c)
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 10)
def bean(x, y, black, rot=0, s=1): return el(x, y, 15 * s, 10 * s, BLACK if black else PALE, rot, 'style="stroke-width:2.5"')
def banana(x, y, s=1, rot=0):
    b = path('M-120,-30 C-110,45 -20,85 75,45 C100,34 112,8 116,-14 L104,-20 C88,8 40,22 -10,10 C-55,0 -88,-28 -100,-52 L-112,-58 L-120,-48 Z', '#f6cf3a') + path('M-108,-36 C-85,25 -15,55 70,30', w=3, col='#c79a1c') + path('M104,-20 l14,-20 10,5 -12,22 z', '#7a5a2b')
    return g(b, x, y, s, rot)
def bowl(x, y, w, h, body=''):
    """a bowl seen from above and the side: beans are drawn on its open top"""
    return path(f'M{x-w},{y} C{x-w},{y+h} {x-w*.45},{y+h*1.25} {x},{y+h*1.25} C{x+w*.45},{y+h*1.25} {x+w},{y+h} {x+w},{y} Z', STEEL) + el(x, y, w, w * .3, '#eef1f5') + body
def heap(x, y, n, black, cols=8, sx=29, sy=22, seed=1):
    R = random.Random(seed); return ''.join(bean(x + (k % cols) * sx + R.uniform(-2, 2), y + (k // cols) * sy + R.uniform(-2, 2), black, R.choice((-25, 0, 20))) for k in range(n))
def mix(x, y, nb, nw, cols, sx=31, sy=24, seed=2):
    R = random.Random(seed); l = [1] * nb + [0] * nw; R.shuffle(l); return ''.join(bean(x + (k % cols) * sx + (sx / 2 if (k // cols) % 2 else 0), y + (k // cols) * sy, c, R.choice((-25, 0, 20, 40))) for k, c in enumerate(l))
def hand(x, y, s=1, flip=1, c=SKIN):
    """an open hand, fingers up, thumb on the left (flip=-1: thumb on the right)"""
    b = ''.join(rect(px, py, 24, h, c, 12) for px, py, h in ((-46, -112, 92), (-20, -130, 110), (6, -122, 104), (32, -98, 84))) + path('M-46,10 L-84,-34 q-12,-16 2,-26 q14,-8 24,6 L-40,-30 Z', c) + path('M-46,-40 h102 v62 q0,40 -40,44 h-26 q-36,-6 -36,-46 z', c) + f'<rect x="-43" y="-52" width="96" height="40" fill="{c}"/>' + f'<path d="M-43,-24 L-52,-10 L-43,10 Z" fill="{c}"/>'
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def slip(x, y, a, b, w=150, h=92, f=PAPER): return rect(x, y, w, h, f, 5) + big(x + w / 2, y + h * .42, a, 26) + big(x + w / 2, y + h * .82, b, 28, RED if b[0] == '+' else BLUE)
def quark(x, y, a, b, r=52): c = '#f7c9c0' if b[0] == '+' else '#c5d9f0'; return circ(x, y, r, c) + big(x, y - 4, a, 23) + big(x, y + 27, b, 27, RED if b[0] == '+' else BLUE)
def house(x, y, s=1): return rect(x, y, 34 * s, 26 * s, '#f7c98b', 2) + poly([(x - 4 * s, y), (x + 17 * s, y - 18 * s), (x + 38 * s, y)], RED) + rect(x + 11 * s, y + 8 * s, 12 * s, 10 * s, YEL, 1)
def clockring(cx, cy, R, hit=()):
    b = circ(cx, cy, R, PAPER)
    for n in range(1, 13):
        x, y = at(cx, cy, R, n * 30 - 90); tx, ty = at(cx, cy, R + 32, n * 30 - 90); b += dot(x, y, 10, AMB if n in hit else INK) + big(tx, ty + 10, str(n), 28)
    return b
def cl(cx, cy, R, a, b, col): return line([at(cx, cy, R, a * 30 - 90), at(cx, cy, R, b * 30 - 90)], 5, f'stroke="{col}"')
def body_(cx, cy, s=1): return g(el(0, 20, 105, 62, '#a9cfe8') + circ(0, -8, 40, SKIN) + path('M-38,-20 Q0,-66 38,-20 Q20,-34 0,-34 Q-20,-34 -38,-20 Z', INK), cx, cy, s)
def detring(cx, cy, R, lit=()):
    b = ''
    for k in range(24):
        a = k * 15 - 90; x, y = at(cx, cy, R, a); b += f'<g transform="rotate({a} {x:.1f} {y:.1f})">' + rect(x - 15, y - 21, 30, 42, YEL if k in lit else '#9db4c8', 3) + '</g>'
    return b
def paper(x, y, w, h): return rect(x, y, w, h, PAPER, 4)

# ---------- the opening ----------
b = banana(190, 260, 1.35)
b += ball(440, 200, 34, '−') + arrow(482, 200, 522, 200) + ball(610, 200, 34, '+') + arrow(570, 200, 534, 200)
b += big(440, 268, 'particle', 25) + big(612, 268, 'its twin', 25) + arrow(525, 300, 525, 350)
b += star(525, 420, 34) + wave(488, 420, 348, 420) + wave(562, 420, 702, 420) + big(525, 490, 'both gone, only light', 27) + big(190, 400, 'still here!', 30, TEAL)
save('hook', 'Why is anything left?', b)
b = bowl(400, 300, 250, 180, mix(250, 270, 13, 14, 9, 36, 27)) + path('M800,60 L610,120 Q560,130 520,170 L505,196 L522,206 L560,176 L600,176 L566,206 L580,218 L640,186 L800,150 Z', SKIN) + bean(503, 214, 1, 20, 1.3) + bean(560, 228, 0, 20, 1.3)
save('intro.0', 'One black and one white together', b, 'What will stay in the bowl?')
b = banana(150, 230, .95) + big(150, 335, 'banana', 26) + arrow(262, 200, 330, 200) + ball(375, 200, 30, '+') + big(375, 265, 'positron', 25) + arrow(412, 200, 452, 200) + star(500, 200, 38) + ball(640, 200, 24, '−') + arrow(608, 200, 546, 200) + big(645, 265, 'electron', 25) + wave(500, 155, 500, 78) + wave(500, 245, 500, 350)
b += big(560, 120, 'light', 25, AMB) + pan(60, 400, 680, 110) + big(400, 445, 'The positron is the opposite twin of the electron.', 26) + big(400, 485, 'When they meet, both vanish.', 26)
save('summary', 'A banana makes a little antimatter', b)

# ---------- cards 0 to 3 ----------
b = g(el(0, 0, 78, 24, '#fff'), 130, 290, 1, -25) + big(130, 400, 'a grain', 27) + big(130, 432, 'of rice', 27) + dashed([(160, 270), (268, 190)]) + dashed([(160, 290), (268, 370)])
b += circ(345, 285, 105, WHITE) + ''.join(circ(345 + x * 42 + (21 if y % 2 else 0), 285 + y * 37, 20, '#f6d9b8') for y in (-2, -1, 0, 1, 2) for x in (-2, -1, 0, 1, 2) if math.hypot(x * 42 + (21 if y % 2 else 0), y * 37) < 82) + big(345, 432, 'atoms', 27) + dashed([(372, 268), (500, 165)]) + dashed([(372, 292), (500, 400)])
b += atom(625, 285, ['+', '0', '+', '0'], ['−', '−'], 125, 24, 16) + big(715, 450, 'one atom', 27) + line([(625, 336), (560, 500)], 3) + big(560, 528, 'its heavy centre', 25) + line([(730, 218), (725, 118)], 3) + big(690, 106, 'electron', 25)
save('expl.0.0', 'Inside a grain of rice', b)
b = atom(210, 280, ['+'], ['−'], 120, 30, 20) + big(210, 460, 'hydrogen', 30) + atom(580, 280, ['+', '0', '+', '0'], ['−', '−'], 140, 30, 20) + big(580, 470, 'helium', 30) + ball(170, 530, 17, '+') + big(245, 539, 'proton', 25) + ball(350, 530, 17, '0') + big(430, 539, 'neutron', 25) + ball(545, 530, 15, '−') + big(630, 539, 'electron', 25)
save('expl.0.1', 'Two kinds of atoms', b)
b = ''
for k, (p, q, t, d) in enumerate((('+', '−', 'pull each other', 1), ('+', '+', 'push each other away', -1), ('−', '−', 'push each other away', -1))):
    y = 145 + k * 145; b += ball(190, y, 42, p) + ball(390, y, 42, q)
    b += (arrow(242, y, 282, y) + arrow(338, y, 298, y)) if d > 0 else (arrow(138, y, 92, y) + arrow(442, y, 488, y)); b += big(645, y + 9, t, 25)
save('expl.1.0', 'Plus and minus', b, 'Different kinds pull, the same kinds push')
b = atom(210, 290, ['+'], ['−'], 120, 36, 24) + big(210, 470, 'hydrogen atom', 28) + ball(410, 290, 38, '+1') + big(487, 301, 'and', 30) + ball(564, 290, 38, '−1') + big(640, 303, '=', 44) + big(705, 308, '0', 62) + big(570, 385, 'no charge in all', 27)
save('expl.1.1', 'Adding up the charges', b)
def twins(k, title, a, b1, n1, n2, r, foot): save(k, title, ball(230, 270, r, a, n1) + ball(570, 270, r, b1, n2) + dashed([(400, 130), (400, 420)]) + pan(190, 450, 420, 62) + big(400, 491, foot, 28))
twins('expl.2.0', 'The electron and its twin', '−1', '+1', 'electron', 'positron', 52, 'the same mass')
twins('expl.2.1', 'The proton and its twin', '+1', '−1', 'proton', 'antiproton', 105, 'the same mass')
b = atom(210, 290, ['+'], ['−'], 130, 40, 24) + atom(590, 290, ['−'], ['+'], 130, 40, 24) + big(210, 470, 'hydrogen', 30) + big(590, 470, 'antihydrogen', 30) + big(210, 510, 'proton in the middle', 25) + big(590, 510, 'antiproton in the middle', 25) + big(210, 145, 'electron outside', 25) + big(590, 145, 'positron outside', 25)
save('expl.2.2', 'An atom and its twin', b)
def neut(k, title, q, lab):
    b = circ(220, 285, 180, '#f3ead6') + ''.join(quark(x, y, *v, r=67) for (x, y), v in zip(((220, 188), (145, 342), (295, 342)), q)) + big(220, 510, lab, 30)
    b += big(600, 135, 'Count in thirds:', 28); y = 165; up = []; dn = []
    for n, v in q: (up if v[0] == '+' else dn).extend([v] * int(v[1]))
    b += ''.join(rect(500 + i * 100, 165, 80, 80, RED, 4) + big(540 + i * 100, 218, '+1/3', 27, WHITE) for i in range(2)) + ''.join(rect(500 + i * 100, 275, 80, 80, BLUE, 4) + big(540 + i * 100, 328, '−1/3', 27, WHITE) for i in range(2)) + line([(490, 385), (700, 385)], 5) + big(595, 440, '0', 54) + big(595, 490, 'nothing is left', 26)
    save(k, title, b)
neut('expl.3.0', 'A neutron', (('up', '+2/3'), ('down', '−1/3'), ('down', '−1/3')), 'neutron, charge 0')
neut('expl.3.1', 'An antineutron', (('anti-up', '−2/3'), ('anti-down', '+1/3'), ('anti-down', '+1/3')), 'antineutron, charge 0')
# ---------- 4 and 5: Dirac and Anderson ----------
b = pan(60, 130, 680, 150, '#2f4f46') + big(400, 228, '2 × 2 = 4', 64, WHITE) + pan(60, 320, 680, 150, '#2f4f46') + big(400, 418, '(−2) × (−2) = 4', 64, WHITE)
save('expl.4.0', 'Two numbers that make 4', b, 'So there are two right answers')
b = pan(230, 95, 340, 90, '#2f4f46') + big(400, 150, "Dirac's equation", 34, WHITE) + arrow(320, 190, 215, 255) + arrow(480, 190, 585, 255) + big(215, 290, 'first answer', 27) + big(585, 290, 'second answer', 27)
b += ball(215, 365, 46, '−1') + big(215, 450, 'the electron', 27) + circ(585, 365, 46, '#f7c9c0') + big(585, 378, '+1', 42, RED) + big(655, 385, '?', 60) + big(585, 450, 'just as light, but plus', 27) + big(585, 485, 'Nobody had ever seen it.', 25)
save('expl.4.1', 'One answer too many', b)
b = rect(180, 95, 440, 400, '#dff1f7', 12) + path('M390,480 C395,350 420,240 540,150', w=6, col=BLUE) + path('M390,480 C385,350 360,240 240,150', w=6, col=RED) + ball(552, 140, 24, '−') + ball(228, 140, 24, '+') + arrow(390, 555, 390, 490) + big(530, 545, 'they come in here', 25) + big(95, 250, 'plus', 29, RED) + big(95, 284, 'bends left', 25) + big(708, 250, 'minus', 29, BLUE) + big(708, 284, 'bends right', 25) + big(400, 130, 'inside a magnet', 25)
save('expl.5.0', 'A magnet bends their path', b)
m = lambda l: [(round(300 + (x - 398) * .526, 1), round(310 + (y - 392) * .526, 1)) for x, y in l]   # the points of the track in the photo
b = circ(300, 310, 205, '#dfe3e6') + line(m([(222, 722), (262, 664), (300, 600), (320, 563), (335, 530), (350, 485), (362, 432)]), 5) + line(m([(376, 372), (382, 335), (382, 300), (376, 258), (365, 220), (351, 188), (335, 160), (319, 138), (300, 120)]), 5) + rect(97, 300, 406, 26, '#77818c', 2)
b += arrow(80, 490, 198, 486) + big(82, 465, 'it comes in', 25) + big(640, 322, 'plate of lead', 27) + line([(508, 313), (545, 313)], 3) + big(640, 190, 'slower here,', 27) + big(640, 222, 'so it bends more', 27) + line([(520, 200), (296, 232)], 3) + big(640, 430, 'faster here,', 27) + big(640, 462, 'so it bends less', 27) + line([(530, 438), (276, 394)], 3)
save('expl.5.2', 'What you see in the photo', b, 'Going up, it bends to the left. So it was a plus.')
# ---------- 6 to 9 ----------
def ann(b=''):
    for k, t in enumerate(('1. They move closer', '2. They meet', '3. Both are gone')): b += pan(20 + k * 257, 110, 246, 400) + big(143 + k * 257, 150, t, 24)
    b += ball(75, 300, 28, '−') + arrow(108, 300, 134, 300) + ball(212, 300, 28, '+') + arrow(178, 300, 152, 300) + big(78, 360, 'electron', 24) + big(210, 360, 'positron', 24)
    b += star(400, 300, 70) + ball(378, 300, 27, '−') + ball(424, 300, 27, '+') + wave(652, 285, 560, 180, 4) + wave(660, 315, 752, 420, 4) + big(690, 230, 'light', 25, AMB) + big(620, 385, 'light', 25, AMB)
    return b
save('expl.6.0', 'A particle meets its twin', ann())
b = pan(40, 110, 350, 400) + pan(410, 110, 350, 400) + big(215, 155, 'before', 31) + big(585, 155, 'after', 31) + ball(150, 225, 34, '−1') + ball(280, 225, 34, '+1') + wave(560, 225, 450, 225, 4) + wave(610, 225, 720, 225, 4) + big(215, 315, 'charge: 0', 34) + big(585, 315, 'charge: 0', 34) + big(215, 390, 'The energy is stored', 26) + big(215, 424, 'in the two particles.', 26) + big(585, 390, 'The light carries', 26) + big(585, 424, 'the same energy.', 26)
save('expl.6.1', 'Nothing got lost', b)
b = big(70, 150, 'You burn coal', 28, a='start') + rect(70, 175, 660, 80, WHITE, 4) + dot(74, 215, 3, AMB) + line([(78, 225), (150, 285)], 3) + big(160, 300, 'less than a billionth of its energy comes out', 25, a='start') + big(70, 385, 'Matter meets antimatter', 28, a='start') + rect(70, 410, 660, 80, YEL, 4) + big(400, 460, 'all of it', 30)
save('expl.7.0', 'How much of the energy comes out?', b, 'Yellow is the energy that comes out')
b = circ(110, 230, 50, GREY) + big(110, 240, '1 g', 30) + big(110, 315, 'matter', 25) + big(185, 242, '+', 40) + circ(260, 230, 50, '#f7c9c0') + big(260, 240, '1 g', 30) + big(260, 315, 'antimatter', 25) + arrow(325, 230, 385, 230) + ''.join(house(430 + (k % 7) * 47, 130 + (k // 7) * 55) for k in range(35)) + big(590, 420, '40,000 homes,', 30) + big(590, 455, 'for one whole year', 27) + big(180, 420, 'if they could meet', 26)
save('expl.7.1', 'The energy in two grams', b, 'We drew only 35 of the homes')
def ebar(x, full, c, t): return rect(x, 380, 300, 46, WHITE, 4) + rect(x, 380, 300 * full, 46, c, 4) + big(x + 150, 465, t, 25)
ballc = lambda x, y: circ(x, y, 34, '#a8322a') + path(f'M{x-12},{y-31} Q{x+8},{y} {x-12},{y+31}', w=3, col=WHITE)
grass = lambda x: rect(x, 290, 300, 30, '#8fbf6a', 2) + ''.join(line([(x + 12 + i * 23, 290), (x + 18 + i * 23, 272)], 3, 'stroke="#5d8f3e"') for i in range(13))
b = pan(30, 105, 350, 395) + pan(420, 105, 350, 395) + grass(55) + grass(445) + ballc(230, 190) + ''.join(line([(110, 175 + i * 16), (175, 175 + i * 16)], 3) for i in range(3)) + arrow(275, 190, 320, 190) + ballc(590, 258) + ''.join(path(f'M{540+i*50},345 q-10,-10 0,-20 q10,-10 0,-20', w=4, col=AMB) for i in range(3)) + ebar(55, 1, BLUE, 'energy of moving') + ebar(445, 1, AMB, 'energy as heat')
save('expl.8.0', 'The energy changes its place', b, 'Both bars are the same length')
def spiral(x, y, side, col):
    p = [];
    for i in range(140): t = i / 139; a = -90 + side * 0 ; r = 150 * (1 - t) + 14; th = t * 2.1 * math.pi; p.append((x + side * (150 + 14 - r * math.cos(th)) , y - r * math.sin(th) * .95))
    return line([(round(a, 1), round(c, 1)) for a, c in p], 6, f'stroke="{col}"')
b = wave(400, 110, 400, 375, 8) + big(500, 150, 'gamma ray', 27) + circ(445, 420, 30, '#f0b27a') + big(620, 500, 'centre of an atom', 25) + line([(478, 434), (540, 478)], 3) + spiral(400, 390, 1, RED) + spiral(400, 390, -1, BLUE) + big(600, 228, 'positron, +1', 27, RED) + big(200, 228, 'electron, −1', 27, BLUE) + dot(400, 390, 9)
save('expl.9.0', 'Light turns into two particles', b)
def eq(y, l, res, ok):
    b = wave(70, y, 190, y, 4) + big(130, y + 52, 'light: 0', 26) + arrow(225, y, 290, y) + ''.join(ball(350 + i * 110, y, 38, s) for i, s in enumerate(l)) + big(590, y + 14, res, 38)
    return b + (line([(680, y - 30), (740, y + 30)], 9, f'stroke="{RED}"') + line([(740, y - 30), (680, y + 30)], 9, f'stroke="{RED}"') if not ok else line([(678, y + 4), (700, y + 28), (742, y - 28)], 9, 'stroke="#2e8b57"'))
save('expl.9.1', 'Why are there always two?', pan(40, 110, 720, 180) + eq(190, ['−1'], 'makes −1', 0) + pan(40, 320, 720, 180) + eq(400, ['−1', '+1'], 'makes 0', 1), 'There was zero before, so it has to be zero after')
# ---------- 10 to 13 ----------
b = banana(170, 300, 1.15) + big(170, 420, 'banana', 27) + dashed([(190, 300), (335, 205)]) + dashed([(190, 318), (335, 405)]) + circ(410, 305, 92, '#e5d5f5') + big(410, 300, 'one atom of', 23) + big(410, 330, 'potassium-40', 23) + arrow(505, 290, 555, 272) + ball(592, 258, 26, '+') + big(560, 205, 'positron', 25) + ball(690, 258, 22, '−') + arrow(664, 258, 626, 258) + big(715, 308, 'electron', 25) + wave(632, 296, 545, 455) + wave(650, 224, 737, 80) + big(640, 455, 'light', 26, AMB)
save('expl.10.0', 'Antimatter from a banana', b, 'About once in an hour or two')
def cloud(x, y): return path(f'M{x-110},{y+60} q-50,-10 -30,-50 q0,-50 55,-50 q20,-60 80,-45 q60,-30 85,30 q60,5 50,60 q10,45 -40,55 z', '#7f8797') + poly([(x - 10, y + 62), (x + 25, y + 62), (x + 8, y + 105), (x + 32, y + 105), (x - 25, y + 175), (x - 2, y + 118), (x - 28, y + 118)], YEL)
R = random.Random(4); b = pan(20, 95, 375, 410, '#dcecf7') + pan(405, 95, 375, 410, '#dcecf7') + arrow(110, 110, 190, 215, 6) + big(260, 135, 'from space', 25) + dot(190, 220, 10)
for lev in range(3):
    for k in range(2 ** (lev + 1)): x = 190 + (k - (2 ** (lev + 1) - 1) / 2) * 260 / 2 ** (lev + 1) * (.55 + lev * .2); y = 285 + lev * 65; px = 190 + (k // 2 - (2 ** lev - 1) / 2) * 260 / 2 ** lev * (.55 + (lev - 1) * .2) if lev else 190; b += line([(px, y - 65 if lev else 220), (x, y)], 3); b += dot(x, y, 8, RED if k % 4 == 1 else BLUE if k % 4 == 2 else '#8a93a5')
b += big(208, 485, 'a shower of particles', 25) + cloud(585, 285) + arrow(600, 180, 600, 110, 7, RED) + ball(640, 160, 18, '+') + big(500, 135, 'positrons', 25) + big(592, 495, 'a thunderstorm', 25)
save('expl.10.1', 'Antimatter in the sky', b, 'Red dots are positrons')
cx, cy = 300, 325; b = detring(cx, cy, 195, (3, 15)) + body_(cx, cy, 1.15); sx, sy = cx + 26, cy - 26
e1 = at(cx, cy, 170, -45); e2 = at(cx, cy, 170, 135); b += wave(sx, sy, e1[0], e1[1], 4, 8) + wave(sx, sy, e2[0], e2[1], 7, 8) + star(sx, sy, 22) + line([(sx + 24, sy + 4), (545, 300)], 3) + big(655, 296, 'a positron meets', 25) + big(655, 328, 'an electron', 25) + line([(460, 180), (545, 150)], 3) + big(655, 148, 'this one clicks', 25) + line([(185, 475), (545, 480)], 3) + big(655, 478, 'and this one too', 25)
save('expl.11.0', 'Inside the ring', b, 'The ring and a person, seen from behind the head')
b = detring(cx, cy, 195) + body_(cx, cy, 1.15); R = random.Random(7)
for a in range(5, 180, 20):
    ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a)); px, py = sx, sy; B = (px - cx) * ux + (py - cy) * uy; C = (px - cx) ** 2 + (py - cy) ** 2 - 170 ** 2; D = math.sqrt(B * B - C); b += line([(round(px + (-B - D) * ux), round(py + (-B - D) * uy)), (round(px + (-B + D) * ux), round(py + (-B + D) * uy))], 3, f'stroke="{AMB}"')
for a1, a2 in ((200, 300), (100, 215), (330, 60)): b += line([at(cx, cy, 170, a1), at(cx, cy, 170, a2)], 3, f'stroke="#9a8f7a"')
b += circ(sx, sy, 15, RED) + line([(sx + 18, sy), (545, 260)], 3) + big(650, 255, 'here most lines', 25) + big(650, 287, 'cross, so the busy', 25) + big(650, 319, 'cells are here', 25) + big(650, 430, 'grey: a few lines', 24) + big(650, 460, 'from other places', 24)
save('expl.11.1', 'Many lines show the spot', b, 'We drew 12 lines. A real scan has lakhs.')
b = ''.join(ball(60 + k * 62, 300 + (k % 2) * 16, 22, '+') for k in range(3)) + arrow(215, 308, 290, 308) + big(125, 250, 'fast protons', 26) + rect(305, 200, 110, 220, '#a8b0bb', 6) + big(360, 455, 'metal block', 26); R = random.Random(3)
for a in range(-60, 61, 15): x, y = at(420, 310, R.uniform(150, 215), a); b += line([at(420, 310, 25, a), (x, y)], 3, 'stroke="#8a93a5"') + (dot(x, y, 10, '#8a93a5') if a != 15 else '')
x, y = at(420, 310, 250, 15); b += line([at(420, 310, 25, 15), (x, y)], 5, f'stroke="{BLUE}"') + ball(x + 8, y + 4, 27, '−') + big(700, 450, 'antiproton', 27, BLUE) + big(690, 150, 'other particles', 25)
save('expl.12.0', 'How they make antiprotons', b, 'Most of what comes out is something else')
def mag(x, y, w=70, h=52): return rect(x, y, w, h, '#8f9bb0', 4)
def anti(x, y): return circ(x, y, 15, BLUE) + big(x, y + 9, '−', 25, WHITE) + ring(x, y, 25) + dot(x + 20, y - 15, 7, RED)
b = ''.join(mag(100 + i * 115, 120) + mag(100 + i * 115, 418) for i in range(6)) + rect(70, 180, 660, 230, '#eef6fb', 4) + ''.join(anti(x, y) for x, y in ((330, 290), (400, 265), (470, 300), (395, 325))) + arrow(250, 200, 285, 240, 5, TEAL) + arrow(550, 200, 515, 240, 5, TEAL) + arrow(250, 392, 285, 350, 5, TEAL) + arrow(550, 392, 515, 350, 5, TEAL) + arrow(180, 295, 245, 295, 5, TEAL) + arrow(620, 295, 555, 295, 5, TEAL) + big(400, 105, 'magnets', 26) + big(400, 505, 'magnets', 26) + big(655, 385, 'empty pipe', 24)
save('expl.12.1', 'A trap with magnets', b, 'The arrows show how the atoms are pushed back')
def spec(y, t):
    b = rect(90, y, 620, 90, '#1a1c2c', 4)
    for nm, c in ((656, '#ff4a3d'), (486, '#38d0e0'), (434, '#6f63ff'), (410, '#a24cff')): x = 90 + (nm - 390) / 290 * 620; b += f'<line x1="{x:.0f}" y1="{y+4}" x2="{x:.0f}" y2="{y+86}" stroke="{c}" stroke-width="7"/>'
    return b + big(400, y - 16, t, 30)
b = spec(150, 'hydrogen') + spec(360, 'antihydrogen') + ''.join(dashed([(90 + (nm - 390) / 290 * 620, 246), (90 + (nm - 390) / 290 * 620, 318)]) for nm in (656, 486, 410)) + big(133, 500, 'violet', 24) + big(660, 500, 'red', 24)
save('expl.13.0', 'The same colours at the same places', b)
# ---------- 14 to 17 ----------
def tube(x, pts, strong, t):
    b = rect(x, 130, 130, 330, '#eef6fb', 4)
    for y in (150, 400): b += rect(x - 52, y, 46, 44, '#3f5fa8' if strong else '#c9d2e0', 4) + rect(x + 136, y, 46, 44, '#3f5fa8' if strong else '#c9d2e0', 4)
    return b + ''.join(circ(px, py, 11, '#a24cff') for px, py in pts) + big(x + 65, 88 if strong else 88, t, 27)
b = tube(150, [(185, 260), (215, 245), (245, 268), (190, 300), (222, 290), (252, 310), (200, 335), (230, 340), (180, 350), (250, 355)], 1, 'before') + tube(520, [(560, 108), (608, 112)] + [(535 + (i % 4) * 33, 484 + (i // 4) * 30) for i in range(8)], 0, 'after') + big(215, 500, 'strong magnets', 25) + big(215, 530, 'hold them in', 25) + big(745, 122, '2 of 10', 27) + big(745, 505, '8 of 10', 27) + big(745, 300, 'weak', 23) + big(745, 328, 'magnets', 23)
b = b.replace(big(585, 88, 'after', 27), big(425, 300, 'after', 27)).replace(big(215, 88, 'before', 27), big(50, 300, 'before', 27))
save('expl.14.0', 'Which way do they come out?', b, 'Purple dots are atoms of antihydrogen')
b = big(70, 150, 'the energy you put in', 29, a='start') + path('M70,175 H800 V255 H70 Z', YEL) + big(430, 226, 'and so on, far beyond this page', 25) + big(70, 350, 'the energy you get back', 29, a='start') + rect(70, 375, 7, 80, AMB, 1) + big(100, 424, 'this much at the most', 25, a='start')
save('expl.15.0', 'Making antimatter', b, 'Not to scale: the small bar is still drawn far too big')
b = pan(40, 95, 340, 400) + pan(420, 95, 340, 400) + star(210, 215, 88, '#fff1a8', 12) + circ(210, 205, 52, YEL) + rect(190, 254, 40, 34, '#8a93a5', 4) + big(210, 355, 'everything CERN', 26) + big(210, 388, 'has ever made:', 26) + big(210, 440, 'a few minutes', 28, TEAL) + big(210, 472, 'of light', 28, TEAL) + circ(590, 215, 60, '#f7c9c0') + big(590, 229, '1 g', 40) + big(590, 355, 'to make one', 26) + big(590, 388, 'single gram:', 26) + big(590, 440, 'about a billion', 28, TEAL) + big(590, 472, 'years', 28, TEAL)
save('expl.15.1', 'How much antimatter is there?', b)
def boxes(b='', R=random.Random(5)):
    for k, t in enumerate(('very hot', 'cooler', 'today')): b += pan(20 + k * 257, 100, 246, 300, '#fff3ee' if k == 0 else '#f4f6fb' if k == 1 else '#1f2440') + big(143 + k * 257, 440, t, 29)
    for i in range(12): x, y = 62 + (i % 4) * 54, 140 + (i // 4) * 100; b += dot(x, y, 11, RED if i % 2 else BLUE) + dot(x + 20, y + 14, 11, BLUE if i % 2 else RED)
    for i in range(5): b += wave(50 + i * 42, 205, 88 + i * 42, 185, 2, 5, 4, AMB, False) + wave(50 + i * 42, 305, 88 + i * 42, 285, 2, 5, 4, AMB, False)
    for i, (x, y) in enumerate(((330, 150), (440, 190), (350, 270), (450, 330), (320, 360))): b += (dot(x, y, 11, RED) + dot(x + 22, y + 8, 11, BLUE)) if i in (0, 3) else ''
    for x, y in ((420, 145), (310, 210), (395, 225), (470, 260), (400, 300), (360, 350), (305, 300)): b += wave(x, y, x + 42, y - 12, 2, 5, 4, AMB, False)
    for i in range(16): b += wave(550 + (i % 4) * 56, 140 + (i // 4) * 68, 590 + (i % 4) * 56, 128 + (i // 4) * 68, 2, 5, 4, YEL, False)
    b += dot(655, 255, 9, '#ff6a55')
    return b + big(143, 482, 'pairs are made', 24) + big(143, 512, 'and vanish', 24) + big(400, 482, 'pairs vanish,', 24) + big(400, 512, 'no new ones', 24) + big(657, 482, 'light, and a', 24) + big(657, 512, 'bit of matter', 24)
save('expl.16.0', 'What happened to the pairs', boxes())
b = poly([(270, 190), (330, 130), (590, 130), (530, 190)], '#ffffff') + poly([(530, 190), (590, 130), (590, 390), (530, 450)], '#dfe7ee') + rect(270, 190, 260, 260, '#f4f7fb', 2) + ''.join(wave(120 + (i % 3) * 190, 160 + (i // 3) * 75, 300 + (i % 3) * 190, 125 + (i // 3) * 75, 5, 8, 4, AMB, False) for i in range(15)) + big(400, 520, '1 cm on each side: about 400 packets', 28)
save('expl.16.1', 'Old light, right here', b)
b = ''.join(bean(95 + (k % 10) * 62, 150 + (k // 10) * 105, 1) + bean(95 + (k % 10) * 62, 178 + (k // 10) * 105, 0) for k in range(30)) + bean(735, 300, 0, 0, 1.6) + big(735, 352, 'one left', 27) + big(350, 490, '30 pairs, all of them gone', 28)
save('expl.17.0', '30 black beans and 31 white beans', b)
R = random.Random(9); b = rect(120, 90, 560, 410, '#1f2440', 6) + ''.join(dot(round(133 + (i % 32) * 17.3, 1), round(104 + (i // 32) * 17.4, 1), 4, YEL) for i in range(32 * 23) if not (abs(i % 32 - 19) < 2 and abs(i // 32 - 11) < 2)) + dot(462, 296, 11, '#ff5a45') + line([(472, 300), (700, 330)], 4, f'stroke="{RED}"') + big(742, 322, 'one', 23) + big(742, 348, 'particle', 23) + big(742, 374, 'of matter', 22)
save('expl.17.1', 'How much light, and how much matter', b, 'Yellow: packets of light. Really there are over a billion.')
# ---------- 18 to 24 ----------
R = random.Random(6); b = rect(20, 95, 760, 380, '#1f2440', 10) + f'<rect x="375" y="98" width="50" height="374" fill="{YEL}" opacity=".85"/>' + ''.join(dot(R.randint(40, 365), R.randint(175, 455), 5, '#7fb0e8') + dot(R.randint(435, 760), R.randint(175, 455), 5, '#f2907f') for _ in range(45)) + ''.join(wave(400, y, 400 + s * 140, y - 50, 4, 9, 5, '#fff3a8') for y, s in ((220, -1), (300, 1), (420, -1))) + big(195, 150, 'matter', 31, '#9cc4f2') + big(610, 150, 'antimatter', 31, '#f7a698') + big(400, 510, 'the border would glow', 27)
save('expl.18.0', 'If the two met in the sky', b, 'Nobody has found a border like this')
def kid(x, y, c='#2f8f7a'): return circ(x, y - 78, 24, SKIN) + path(f'M{x-25},{y-82} Q{x},{y-118} {x+25},{y-82} Q{x},{y-94} {x-25},{y-82} Z', INK) + path(f'M{x-24},{y-50} h48 l8,62 h-64 z', c) + line([(x - 12, y + 12), (x - 12, y + 60)], 7) + line([(x + 12, y + 12), (x + 12, y + 60)], 7)
b = rect(20, 90, 372, 410, '#eaf4ea', 8) + rect(408, 90, 372, 410, '#dbe9f5', 8) + rect(390, 80, 20, 430, '#8f9bb0', 4) + kid(120, 395) + kid(680, 395) + line([(140, 345), (168, 325)], 7, f'stroke="{SKIN}"') + line([(660, 345), (632, 325)], 7, f'stroke="{SKIN}"')
b += dashed([(175 + i * 9.5, 312 - 130 * math.sin(math.pi * i / 20)) for i in range(21)]) + dashed([(625 - i * 9.5, 312 - 130 * math.sin(math.pi * i / 20)) for i in range(21)]) + circ(270, 182, 17, '#a8322a') + circ(530, 182, 17, '#a8322a') + arrow(300, 205, 340, 250) + arrow(500, 205, 460, 250) + big(205, 130, 'the real ball', 26) + big(595, 130, 'in the mirror', 26)
save('expl.19.0', 'Two throws', b, 'The ball in the mirror does nothing odd')
def cob(x, right, down, t):
    b = circ(x, 320, 62, '#a9c6e8') + big(x, 329, 'cobalt', 24); s = 1 if right else -1
    b += path(f'M{x-s*92},312 Q{x},412 {x+s*88},320', w=6, col=RED) + line([(x + s * 66, 332), (x + s * 90, 316), (x + s * 96, 346)], 6, f'stroke="{RED}"')
    for i in range(6): a = 50 + i * 16; px, py = at(x, 320, 150, a if down else -a); b += arrow(*at(x, 320, 112 if down else 72, a if down else -a), px, py, 4, BLUE) + dot(*at(x, 320, 164, a if down else -a), 8, BLUE)
    for i in range(2): a = 75 + i * 30; px, py = at(x, 320, 135, -a if down else a); b += arrow(*at(x, 320, 72 if down else 112, -a if down else a), px, py, 4, BLUE) + dot(*at(x, 320, 150, -a if down else a), 8, BLUE)
    return b + ''.join(big(x, 92 + i * 26, l, 23) for i, l in enumerate(t))
b = pan(14, 65, 250, 460) + rect(275, 65, 250, 460, '#dbe9f5', 10) + pan(536, 65, 250, 460) + cob(139, 1, 1, ('real atom',)) + cob(400, 0, 1, ('in the mirror',)) + cob(661, 0, 0, ('real atom that', 'spins that way'))
save('expl.20.0', None, big(400, 48, "The real atom doesn't do what the mirror shows", 28) + b, 'Red arrow: how it spins. Blue dots: electrons.')
b = ''.join(dot(50 + (i % 40) * 18, 105 + (i // 40) * 17, 6, RED if i in (371, 788) else '#aab3c2') for i in range(1000)) + ''.join(ring(50 + (i % 40) * 18, 105 + (i // 40) * 17, 14, RED) for i in (371, 788))
save('expl.21.0', 'Two in a thousand', b, 'Each dot is a kaon. Two did what nobody expected.')
b = rect(0, 80, 800, 420, '#1f2440', 0) + circ(20, 290, 130, YEL) + big(75, 300, 'Sun', 32) + circ(640, 290, 95, '#4aa3df') + path('M590,240 q40,-30 70,0 q20,30 -10,50 q-40,20 -60,-10 z', '#7ab648') + path('M640,320 q40,-10 50,20 q-10,30 -40,20 z', '#7ab648') + path('M350,402 V300 q0,-45 40,-45 q40,0 40,45 V402 Z', SKIN) + path('M364,296 q0,-28 26,-28 q26,0 26,28 v14 h-52 z', '#f0cdb0')
b += ''.join(f'<line x1="160" y1="{y}" x2="790" y2="{y}" stroke="#fff3a8" stroke-width="3" stroke-dasharray="14 8"/>' for y in (265, 290, 315)) + big(390, 450, 'your thumb', 27, WHITE) + big(640, 430, 'the Earth', 27, WHITE) + big(270, 235, 'neutrinos', 25, '#fff3a8')
save('expl.22.0', 'They go through nearly everything', b)
def dec(x, t, nu, q=False): return pan(x, 100, 350, 400) + big(x + 175, 145, t, 27) + circ(x + 175, 290, 50, '#a9d8a0') + big(x + 175, 299, 'atom', 25) + arrow(x + 138, 245, x + 85, 195, 5, BLUE) + ball(x + 65, 180, 22, '−') + arrow(x + 212, 245, x + 265, 195, 5, BLUE) + ball(x + 285, 180, 22, '−') + big(x + 175, 205, 'electrons', 24) + ((arrow(x + 138, 335, x + 85, 385, 5) + ball(x + 65, 402, 22, '0') + arrow(x + 212, 335, x + 265, 385, 5) + ball(x + 285, 402, 22, '0') + big(x + 175, 455, 'neutrino twins', 24)) if nu else big(x + 175, 440, 'no neutrinos?', 27, RED))
save('expl.22.1', 'What they are waiting for', dec(30, 'people have seen this', 1) + dec(420, 'nobody has seen this', 0))
def person(x, y, c): return circ(x, y - 42, 17, SKIN) + path(f'M{x-17},{y-44} Q{x},{y-72} {x+17},{y-44} Q{x},{y-54} {x-17},{y-44} Z', INK) + rect(x - 20, y - 24, 40, 40, c, 9)
b = ''; cols = ('#2f8f7a', '#d9622b', '#5b6fc0', '#b0558a', '#c79a1c', '#6a8f3e')
for r in range(3):
    y = 180 + r * 135; who = [1, 2, 3, 4, 5, 6]; empty = 2 + r
    seats = list(range(7)); k = 0
    for s in seats:
        x = 130 + s * 90; b += rect(x - 32, y + 10, 64, 26, '#9a5b3a', 5) + rect(x - 32, y - 34, 64, 46, '#b9714b', 6)
        if s != empty: b += person(x, y, cols[k]); k += 1
        else: b += big(x, y - 48, 'empty', 24, RED)
    if r < 2: b += path(f'M{130+(empty+1)*90},{y+46} q-45,26 -88,2', w=5, col=BLUE) + line([(130 + empty * 90 + 18, y + 42), (130 + empty * 90 + 2, y + 47), (130 + empty * 90 + 12, y + 60)], 5, f'stroke="{BLUE}"')
save('expl.23.0', 'The empty seat moves too', b, 'People move to the left, the empty seat to the right')
def ripple(x, col, s): return path('M' + ' L'.join(f'{x-90+i*3},{290 - s*70*math.exp(-((i-30)/12)**2)*math.cos((i-30)/3.2):.1f}' for i in range(61)), w=7, col=col)
b = line([(30, 290), (150, 290)], 5) + ripple(240, BLUE, 1) + line([(330, 290), (470, 290)], 5) + ripple(560, RED, -1) + line([(650, 290), (770, 290)], 5) + big(240, 440, 'electron, −1', 29, BLUE) + big(560, 440, 'positron, +1', 29, RED) + big(400, 130, 'the same field', 29)
save('expl.23.1', 'Two ripples in one field', b, 'Only a picture to think with')
b = circ(400, 300, 190, WHITE) + path('M400,110 A190,190 0 0 1 400,490 A95,95 0 0 1 400,300 A95,95 0 0 0 400,110 Z', INK) + dot(400, 205, 26, INK) + dot(400, 395, 26, WHITE) + big(120, 270, 'yang', 34) + big(108, 306, 'bright, moving', 24) + big(685, 270, 'yin', 34) + big(685, 306, 'dark, resting', 25)
save('expl.24.0', 'Yin and yang', b)

# ---------- the beans ----------
def table(x, y, w, rows, cols, h=34): return paper(x, y, w, h * rows) + ''.join(line([(x, y + h * i), (x + w, y + h * i)], 2) for i in range(1, rows)) + ''.join(line([(x + w * i / cols, y), (x + w * i / cols, y + h * rows)], 2) for i in range(1, cols))
b = heap(75, 130, 40, 1, 8, 36, 30) + heap(460, 130, 40, 0, 8, 36, 30, 3) + big(200, 310, '40 black', 28) + big(585, 310, '40 white', 28) + table(160, 335, 480, 8, 6, 28) + big(715, 440, 'your', 25) + big(715, 470, 'table', 25)
save('setup.e1.0', 'Get everything ready', b)
b = bowl(290, 320, 230, 160, mix(165, 300, 9, 9, 7, 36, 27)) + path('M800,80 L560,140 Q500,150 460,190 L445,216 L462,226 L500,196 L540,196 L506,226 L520,238 L580,206 L800,170 Z', SKIN) + bean(443, 234, 1, 20, 1.3) + bean(500, 248, 0, 20, 1.3) + big(660, 330, 'one black and', 26) + big(660, 364, 'one white together', 26)
save('setup.e1.1', 'Round 1: 10 black and 10 white', b)
b = ''
for k, (nb, nw, c) in enumerate(((12, 9, 6), (7, 13, 6), (30, 31, 9))):
    x = 135 + k * 265; sx, sy = (28, 21) if k < 2 else (22, 17); n = nb + nw; rows = -(-n // c); cnt = mix(x - (c - .5) * sx / 2, 300 - rows * sy / 2, nb, nw, c, sx, sy, 5 + k); b += circ(x, 290, 122, '#e3e8ee') + circ(x, 290, 106, '#f4f6f9') + (cnt if k < 2 else cnt.replace('rx="15" ry="10"', 'rx="11" ry="7.5"')) + big(x, 130, f'round {k+2}', 29) + big(x, 455, f'{nb} black', 26) + big(x, 487, f'{nw} white', 26)
save('setup.e1.2', 'The bowls at the start', b, 'Guess before you take any out')
b = ''
for k, t in enumerate(('from the left', 'from the edge', 'eyes closed')):
    x = 135 + k * 265; b += circ(x, 290, 122, '#e3e8ee') + circ(x, 290, 106, '#f4f6f9') + mix(x - 77, 240, 15, 14, 6, 28, 21, 8) + big(x, 455, t, 27) + big(x, 130, ('first', 'second', 'third')[k], 29)
b += arrow(20, 290, 62, 290, 7, RED) + ''.join(arrow(*at(400, 290, 116, a), *at(400, 290, 82, a), 6, RED) for a in (0, 60, 120, 180, 240, 300)) + el(665, 205, 46, 22, SKIN) + path('M630,203 q15,14 30,0 M670,203 q15,14 30,0', w=5)
save('setup.e1.3', 'Round 5: 15 black and 14 white', b, 'The same beans, three ways to pick the pairs')
b = paper(60, 100, 680, 400) + big(400, 150, 'What will stay?', 30)
for y, p, q in ((230, '1,000 black', '1,001 white'), (370, '1,000,000,000 black', '1,000,000,001 white')): b += big(90, y, p, 29, a='start') + big(90, y + 42, q, 29, a='start') + arrow(465, y + 12, 530, y + 12) + rect(550, y - 28, 150, 82, '#fff6e0', 6) + big(625, y + 26, '?', 42)
save('setup.e1.4', 'Numbers too big for a bowl', b)
b = ''.join(paper(60, 100 + k * 140, 680, 120) + big(85, 140 + k * 140, t, 28, a='start') + ''.join(line([(85, 172 + k * 140 + j * 26), (715, 172 + k * 140 + j * 26)], 2, 'stroke="#c9c2ae"') for j in range(2)) for k, t in enumerate(('What I thought', 'What I saw', "What the beans can't tell us")))
save('setup.e1.5', 'Three things to write', b)
b = bowl(200, 200, 130, 90) + heap(430, 130, 24, 1, 6, 36, 28) + heap(430, 330, 24, 0, 6, 36, 28, 4) + big(200, 365, 'bowl', 27) + big(520, 275, 'black beans', 26) + big(520, 475, 'white beans', 26) + paper(90, 400, 130, 110) + g(rect(0, 0, 130, 14, YEL, 2) + poly([(130, 0), (152, 7), (130, 14)], '#f3d9b0'), 240, 480, 1, -15) + big(220, 545, 'paper and pencil', 25)
save('flow.e1', 'What you need', b)
# ---------- the scan detective ----------
CX, CY, RR = 400, 308, 178
save('setup.a3.0', 'Your ring, numbered like a clock', clockring(CX, CY, RR))
def rul(a, b_):
    (x1, y1), (x2, y2) = at(CX, CY, RR, a * 30 - 90), at(CX, CY, RR, b_ * 30 - 90); L = math.hypot(x2 - x1, y2 - y1); ang = math.degrees(math.atan2(y2 - y1, x2 - x1)); return f'<g transform="translate({x1:.1f} {y1:.1f}) rotate({ang:.1f})">' + rect(-30, 4, L + 60, 42, '#f6cf6a', 3) + ''.join(line([(i * 20 - 20, 4), (i * 20 - 20, 16 if i % 5 else 24)], 2) for i in range(int((L + 50) / 20))) + '</g>'
save('setup.a3.1', 'The line from 12 to 4', clockring(CX, CY, RR, (12, 4)) + rul(12, 4) + cl(CX, CY, RR, 12, 4, RED))
save('setup.a3.2', 'Where do they cross?', clockring(CX, CY, RR, (12, 4, 1, 6)) + cl(CX, CY, RR, 12, 4, RED) + cl(CX, CY, RR, 1, 6, BLUE) + star(CX + .366 * RR, CY - .366 * RR, 24, YEL, 5), '12 and 4, and 1 and 6. Now draw the other two.')
# ---------- the mirror test ----------
def kolam(x, y, s=1):
    b = ''.join(dot(i * 46, j * 46, 6) for i in (-1, 0, 1) for j in (-1, 0, 1)); b += ''.join(f'<g transform="rotate({a})">' + path('M0,-23 C40,-40 40,-85 0,-85 C-40,-85 -40,-40 0,-23', w=4, col=RED) + path('M23,-23 C60,-20 85,-60 60,-60 C60,-85 20,-60 23,-23', w=4, col=RED) + '</g>' for a in (0, 90, 180, 270)) + poly([(0, -23), (23, 0), (0, 23), (-23, 0)], 'none').replace('fill="none"', f'fill="none" style="stroke:{RED}"')
    return g(b, x, y, s)
def spir(x, y, s=1, f=1): return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + line([(round((6 + i * .62) * math.cos(i * .13), 1), round((6 + i * .62) * math.sin(i * .13), 1)) for i in range(135)], 7) + '</g>'
def L(x, y, ch, s=150, f=1): return f'<g transform="translate({x} {y}) scale({f} 1)">' + big(0, 0, ch, s) + '</g>'
cells = ((30, 95), (410, 95), (30, 310), (410, 310)); b = ''.join(paper(x, y, 360, 200) for x, y in cells) + kolam(210, 195, .95) + spir(590, 195) + L(210, 465, 'A') + L(590, 465, 'R')
save('setup.a1.0', 'Draw these four', b)
def mir(x): return rect(x - 8, 100, 16, 400, '#8f9bb0', 4)
b = rect(30, 110, 350, 380, PAPER, 6) + mir(200) + rect(210, 112, 168, 376, '#dbe9f5', 4) + L(115, 360, 'R', 170) + L(290, 360, 'R', 170, -1) + rect(420, 110, 350, 380, PAPER, 6) + mir(590) + rect(600, 112, 168, 376, '#dbe9f5', 4) + L(505, 360, 'A', 170) + L(680, 360, 'A', 170) + big(115, 460, 'paper', 25) + big(290, 460, 'mirror', 25) + big(505, 460, 'paper', 25) + big(680, 460, 'mirror', 25)
save('setup.a1.1', 'R and A beside a mirror', b, 'The R faces the other way. The A looks the same.')
def two(k, t, foot=None, one=False):
    b = paper(70, 95, 660, 410) + line([(400, 110), (400, 420 if one else 490)], 4) + line([(90, 165), (710, 165)], 3) + big(235, 145, 'same', 30) + big(565, 145, 'different', 30) + ''.join(line([(100, y), (375, y)], 2, 'stroke="#c9c2ae"') + line([(425, y), (700, y)], 2, 'stroke="#c9c2ae"') for y in range(215, 410, 48)) + (line([(90, 425), (710, 425)], 3) + big(95, 462, 'They all', 27, a='start') + line([(215, 465), (700, 465)], 3, 'stroke="#c9c2ae"') if one else '')
    save(k, t, b, foot)
two('setup.a1.2', 'Your two lists', 'How does it look in the mirror?')
# ---------- quarks ----------
KIND = (('up', '+2/3'), ('down', '−1/3'), ('anti-up', '−2/3'), ('anti-down', '+1/3'))
b = ''.join(slip(130 + j * 185, 90 + i * 108, *q, f='#fff' if i < 2 else '#fdebc4') for i, q in enumerate(KIND) for j in range(3))
save('setup.a2.0', 'Write these 12 slips', b, 'Three of each kind')
def nline(y, x0=400, d=82):
    b = line([(x0 - 4 * d, y), (x0 + 4 * d, y)], 5) + ''.join(line([(x0 + i * d, y - 14), (x0 + i * d, y + 14)], 4) for i in range(-4, 5)); return b + big(x0, y + 52, '0', 32) + big(x0 + 3 * d, y + 52, '+1', 32, RED) + big(x0 - 3 * d, y + 52, '−1', 32, BLUE)
def hop(a, b_, y, c, d=82, x0=400): x1, x2 = x0 + a * d, x0 + b_ * d; s = 1 if x2 > x1 else -1; return path(f'M{x1},{y} Q{(x1+x2)/2},{y-62} {x2-s*4},{y-6}', w=6, col=c) + line([(x2 - s * 24, y - 12), (x2 - s * 3, y - 4), (x2 - s * 8, y - 28)], 6, f'stroke="{c}"')
b = ''.join(slip(140 + j * 185, 85, *q) for j, q in enumerate((KIND[0], KIND[0], KIND[1]))) + nline(440) + hop(0, 2, 420, RED) + hop(2, 4, 420, RED) + hop(4, 3, 350, BLUE) + big(482, 350, 'up', 25, RED) + big(646, 373, 'up', 25, RED) + big(690, 285, 'down', 25, BLUE) + big(200, 260, 'Start at 0.', 27) + big(200, 292, 'One step is 1/3.', 27)
save('setup.a2.1', 'Adding up the proton', b, 'It ends at plus 1')
def row(y, t, q): return big(65, y - 18, t, 27, a='start') + ''.join(slip(60 + j * 172, y, *v, f='#fdebc4') for j, v in enumerate(q)) + big(600, y + 60, '=', 40) + rect(635, y + 6, 100, 80, WHITE, 6) + big(685, y + 62, '?', 44)
save('setup.a2.2', 'Now the two twins', row(160, 'antiproton', (KIND[2], KIND[2], KIND[3])) + row(350, 'antineutron', (KIND[2], KIND[3], KIND[3])), 'Add them up on your line, from 0')
b = ''.join(rect(80 + (k % 4) * 105, 110 + (k // 4) * 80, 92, 64, PAPER, 4) for k in range(12)) + big(290, 395, '12 paper slips', 27) + paper(560, 110, 170, 225) + big(645, 375, 'paper', 27) + g(rect(0, 0, 200, 20, YEL, 2) + poly([(200, 0), (232, 10), (200, 20)], '#f3d9b0'), 290, 470, 1, -6) + big(400, 535, 'pencil', 27)
save('flow.a2', 'What you need', b)
# ---------- the game ----------
def card(x, y, n, c, w=140, h=185, f=WHITE): return rect(x, y, w, h, f, 10) + ''.join(big(x + w / 2, y + (48 if h > 150 else 32) + i * 27, l, 23) for i, l in enumerate(n.split('|'))) + (big(x + w / 2, y + h - 30, c, 42 if h > 150 else 34, RED if c[0] == '+' else BLUE if c[0] == '−' else INK) if c else '')
b = card(70, 120, 'electron', '−1') + card(225, 120, 'positron', '+1') + big(218, 360, '−1 and +1', 30) + big(218, 400, 'make 0', 30) + card(470, 120, 'left over', '', f='#fdebc4') + card(625, 120, 'left over', '', f='#fdebc4') + big(617, 360, 'These two', 28) + big(617, 396, 'have no twin.', 28) + dashed([(420, 110), (420, 470)])
save('setup.g1.0', 'Find the twins', b)
def player(x, c, hair): return rect(x - 62, 235, 124, 120, c, 30) + circ(x, 180, 50, SKIN) + path(hair.replace('X', str(x)), INK) + dot(x - 16, 184, 5) + dot(x + 16, 184, 5) + path(f'M{x-15},204 q15,13 30,0', w=4)
def fan(x, y, n, back): return ''.join(f'<g transform="translate({x} {y}) rotate({(i-(n-1)/2)*13})">' + rect(-24, -88, 48, 74, '#8fb5dc' if back else WHITE, 5) + '</g>' for i in range(n))
b = player(190, '#2f8f7a', 'M140,182 Q138,118 190,118 Q242,118 240,182 Q215,140 190,142 Q165,140 140,182 Z') + player(610, '#d9622b', 'M558,200 Q552,116 610,116 Q668,116 662,200 L650,172 Q610,128 570,172 Z') + rect(40, 350, 720, 150, '#c98f5a', 10) + fan(260, 405, 5, 1) + fan(535, 405, 5, 1) + line([(240, 300), (330, 320), (395, 318)], 20, f'stroke="{SKIN}"') + rect(395, 275, 48, 74, '#8fb5dc', 5) + arrow(500, 290, 452, 300, 5) + g(card(0, 0, 'up', '+2/3', 110, 110) + card(118, 0, 'anti-up', '−2/3', 110, 110), 290, 378) + big(400, 130, 'one card,', 26) + big(400, 162, 'without looking', 26)
save('setup.g1.1', 'Take a card', b)
b = ''.join(g(rect(-45, -62, 90, 124, '#8fb5dc' if i % 2 else WHITE, 8), 210 + (i % 5) * 7 - 15, 265 - i * 3, 1, (i * 37) % 30 - 15) for i in range(22)) + big(210, 415, '11 pairs', 30) + big(210, 450, '1 point each', 26) + card(450, 160, 'left over', '', f='#fdebc4') + card(610, 160, 'left over', '', f='#fdebc4') + big(600, 415, '2 left over', 30) + big(600, 450, '3 points each', 26)
save('setup.g1.2', 'At the end', b)
# ---------- the week of left and right ----------
def screw(x, y, f=1): return f'<g transform="translate({x} {y}) scale({f} 1)">' + rect(-42, -130, 84, 26, '#aeb7c4', 6) + path('M-20,-104 H20 V90 L0,130 L-20,90 Z', '#cfd6df') + ''.join(line([(-27, -75 + i * 26), (27, -93 + i * 26)], 6) for i in range(7)) + '</g>'
b = rect(60, 90, 680, 410, PAPER, 6) + mir(400) + rect(410, 92, 328, 406, '#dbe9f5', 4) + screw(300, 300) + screw(500, 300, -1) + big(160, 280, 'the real', 27) + big(160, 312, 'screw', 27) + big(640, 280, 'in the', 27) + big(640, 312, 'mirror', 27)
save('setup.p1.0', 'How to test a thing', b, 'Look which way the lines go')
b = rect(85, 190, 150, 190, '#e9f3f6', 18) + rect(75, 150, 170, 52, '#c0503f', 8) + ''.join(line([(78, 164 + i * 12), (242, 170 + i * 12)], 2) for i in range(3)) + big(160, 425, 'jar with a lid', 25) + el(350, 200, 32, 48, STEEL) + line([(350, 248), (350, 380)], 14) + line([(350, 250), (350, 378)], 7, f'stroke="{STEEL}"') + big(350, 425, 'spoon', 25) + circ(500, 275, 82, STEEL) + circ(500, 275, 56, '#e6ebf0') + big(500, 425, 'plate', 25)
b += path('M640,250 h70 q36,0 36,40 v45 h-34 v-38 h-72 z', STEEL) + rect(664, 205, 22, 46, STEEL, 3) + rect(634, 185, 82, 24, '#7f8797', 8) + big(690, 425, 'tap', 25)
save('setup.p1.1', 'In the kitchen', b, 'Which ones turn to one side?')
def snail(x, y): return path(f'M{x-110},{y+50} q60,-20 130,-16 q40,-30 62,-66 q18,0 16,20 q-10,50 -50,70 z', '#c9a06a') + line([(x + 82, y - 30), (x + 96, y - 62)], 4) + line([(x + 92, y - 26), (x + 114, y - 52)], 4) + circ(x - 10, y - 15, 54, '#a9683c') + line([(round(x - 10 + (4 + i * .46) * math.cos(i * .15), 1), round(y - 15 + (4 + i * .46) * math.sin(i * .15), 1)) for i in range(100)], 5)
b = snail(160, 210) + big(160, 305, 'snail', 25) + path('M470,290 C380,250 390,150 480,110 C560,160 560,250 470,290 Z', '#7ab648') + line([(470, 300), (478, 130)], 4) + ''.join(line([(473, 250 - i * 35), (473 + s * 42, 228 - i * 35)], 3) for i in range(3) for s in (1, -1)) + big(620, 210, 'leaf', 25)
b += rect(195, 335, 20, 175, '#b08a5a', 3) + path('M170,505 C250,480 250,465 205,455 C160,445 165,420 205,412 C250,400 245,385 205,372 C175,362 180,345 205,338', w=8, col='#4f8f3a') + big(340, 440, 'creeper', 25) + el(560, 430, 52, 72, '#e8a93a') + ''.join(line([(516 + i * 22, 384 + i * 2), (556 + i * 16 - 30 * (i > 2), 490 - i * 10)], 3) + line([(604 - i * 22, 384 + i * 2), (564 - i * 16, 490 - i * 10)], 3) for i in range(3)) + poly([(560, 362), (520, 330), (545, 345), (548, 318), (560, 340), (574, 316), (576, 345), (602, 330)], '#4f8f3a') + big(690, 440, 'pineapple', 25)
save('setup.p1.2', 'From outside', b)
b = hand(110, 290, 1, -1) + hand(325, 290, 1, 1) + big(110, 420, 'left hand', 25) + big(325, 420, 'right hand', 25) + paper(430, 130, 320, 130) + L(590, 220, 'RANI', 74) + rect(430, 290, 320, 130, '#dbe9f5', 6) + L(590, 380, 'RANI', 74, -1) + big(590, 460, 'the name in the mirror', 25)
save('setup.p1.3', 'Your hands and your name', b, 'You see the backs of both hands')
two('setup.p1.4', 'Your page for day 5', None, True)
# ---------- the challenge ----------
clip = lambda x, y: path(f'M{x-16},{y+38} V{y-34} q0,-18 16,-18 q16,0 16,18 V{y+44} q0,14 -11,14 q-11,0 -11,-14 V{y-22}', w=5, col='#5b6b85')
b = rect(120, 100, 560, 34, '#c98f5a', 4) + big(240, 90, 'shelf or table', 25) + rect(360, 134, 80, 30, RED, 3) + line([(345, 150), (455, 150)], 3, 'stroke="#9a8f7a"') + big(530, 160, 'magnet', 26) + clip(400, 240) + line([(400, 292), (400, 470)], 3) + rect(120, 470, 560, 30, '#c98f5a', 4) + rect(372, 462, 56, 16, '#f5ecc8', 2) + big(520, 250, 'paper clip', 26) + big(470, 390, 'thread', 26) + big(260, 440, 'tape', 26) + line([(292, 440), (368, 462)], 3) + line([(305, 177), (382, 177)], 4, f'stroke="{TEAL}"') + big(215, 186, 'a small gap', 26, TEAL)
save('setup.ch1.0', 'A floating clip', b)
b = path('M90,500 Q80,360 150,340 Q120,300 130,240 Q150,160 240,165 Q320,175 320,250 L345,285 L322,298 L318,330 Q310,360 250,355 L270,500 Z', SKIN) + path('M128,262 Q110,150 230,145 Q320,150 322,225 Q270,190 220,215 Q200,260 175,262 Q165,310 150,335 Q120,300 128,262 Z', INK) + dot(282, 246, 7) + path('M316,318 H470 Q500,318 500,290 V235', w=14) + path('M316,318 H470 Q500,318 500,290 V235', w=7, col='#f28b7c') + ''.join(arrow(500 + d, 222, 500 + d * 1.6, 176, 4, '#4aa3df') for d in (-16, 0, 16)) + circ(500, 145, 24, '#dfe5ec') + path('M484,140 l14,10 16,-14', w=3) + big(620, 152, 'foil ball', 27) + big(620, 210, 'moving air', 27, '#2f7fb5') + big(620, 290, 'bendy straw', 27)
save('setup.ch1.1', 'A ball on the air', b, 'Blow gently and steadily')
b = paper(90, 100, 620, 390) + ''.join(big(470 + i * 85, 145, str(i + 1), 28) for i in range(3)) + big(120, 145, 'try', 28, a='start') + ''.join(big(120, 230 + k * 110, t, 29, a='start') + ''.join(rect(440 + i * 85, 195 + k * 110, 60, 56, WHITE, 4) for i in range(3)) for k, t in enumerate(('magnet', 'moving air', 'my own way')))
save('setup.ch1.2', 'Three ways, three tries each', b, 'Put a tick when it stayed up for 10 seconds')
b = clip(120, 200) + big(120, 300, 'paper clip', 25) + rect(235, 165, 110, 60, RED, 4) + big(290, 300, 'magnet', 25) + path('M420,160 c60,-30 90,30 40,50 c-60,20 -60,50 0,50 c40,0 60,-20 50,-50', w=4, col='#8a5a2b') + big(465, 300, 'thread', 25) + path('M600,270 V190 L680,140', w=16) + path('M600,270 V190 L680,140', w=9, col='#f28b7c') + big(645, 320, 'bendy straw', 25) + circ(180, 420, 32, '#dfe5ec') + path('M160,414 l16,12 24,-18', w=3) + big(180, 500, 'foil ball', 25) + circ(400, 420, 52, '#f5ecc8') + circ(400, 420, 24, '#fff6e0') + big(400, 510, 'tape', 25) + circ(610, 420, 56, WHITE) + line([(610, 420), (610, 385)], 5) + line([(610, 420), (636, 432)], 5) + big(610, 510, 'clock', 25)
save('flow.ch1', 'What you need', b)
# ---------- flashcards and spotted ----------
b = atom(250, 290, ['+', '0', '+', '0'], ['−', '−'], 150, 32, 20) + line([(292, 290), (520, 250)], 3) + big(640, 245, 'heavy centre', 27) + line([(372, 190), (520, 150)], 3) + big(620, 145, 'electron', 27); save('term.0', 'An atom', b, 'The centre is really far, far smaller')
b = circ(400, 290, 180, '#f3ead6') + quark(400, 195, 'up', '+2/3', 64) + quark(325, 345, 'up', '+2/3', 64) + quark(475, 345, 'down', '−1/3', 64); save('term.5', 'Three quarks in a proton', b)
b = banana(230, 300, 1.35) + arrow(390, 250, 480, 210) + ball(540, 190, 42, '+1') + big(540, 275, 'positron', 30); save('term.8', 'A positron', b)
twins('term.9', 'An antiproton beside a proton', '−1', '+1', 'antiproton', 'proton', 95, 'the same mass')
b = pan(30, 105, 350, 395) + pan(420, 105, 350, 395) + grass(55) + grass(445) + ballc(230, 190) + ''.join(line([(110, 175 + i * 16), (175, 175 + i * 16)], 3) for i in range(3)) + arrow(275, 190, 320, 190) + ballc(590, 258) + ''.join(path(f'M{540+i*50},345 q-10,-10 0,-20 q10,-10 0,-20', w=4, col=AMB) for i in range(3)) + big(205, 400, 'It moves fast.', 27) + big(595, 400, 'It has stopped, and', 25) + big(595, 434, 'the grass is a bit warmer.', 25); save('term.16', 'Energy changes its place', b)
b = rect(140, 100, 520, 380, '#22304a', 10) + ''.join(path(p, w=4, col='#f4f7fb') for p in ('M200,470 C240,330 330,210 480,110', 'M330,470 C330,350 300,230 210,130', 'M600,460 C560,350 520,300 420,280', 'M170,300 C300,310 450,390 640,400')); save('term.18', 'Tracks in a cloud chamber', b, 'Each white line is the trail of one particle')
b = banana(190, 300, 1.2) + dashed([(210, 300), (400, 195)]) + dashed([(210, 318), (400, 415)]) + circ(490, 305, 105, '#e5d5f5') + big(490, 300, 'potassium-40', 25) + big(490, 332, 'atom', 25) + arrow(590, 270, 650, 240) + ball(690, 220, 32, '+') + big(690, 290, 'positron', 25); save('term.19', 'One atom in a banana', b)
b = ''.join(mag(100 + i * 115, 120) + mag(100 + i * 115, 418) for i in range(6)) + rect(70, 180, 660, 230, '#eef6fb', 4) + ''.join(anti(x, y) for x, y in ((330, 290), (400, 265), (470, 300), (395, 325))) + big(400, 105, 'magnets', 26) + big(400, 505, 'magnets', 26); save('term.22', 'Floating in a magnetic trap', b)
b = path('M150,90 L330,110 Q372,120 372,150 L360,165 L300,160 L340,180 L325,195 L150,170 Z', SKIN) + path('M395,215 C445,215 470,255 458,300 C445,345 395,355 365,325 C335,290 345,220 395,215 Z', '#f2a33a') + line([(395, 215), (400, 198)], 5) + arrow(405, 365, 405, 455) + rect(60, 480, 680, 30, '#c9b17a', 2) + big(590, 290, 'the mango falls', 27); save('term.24', 'Gravity pulls the mango down', b)
b = rect(60, 90, 680, 410, PAPER, 6) + mir(400) + rect(410, 92, 328, 406, '#dbe9f5', 4) + hand(240, 320, 1.4, 1) + hand(560, 320, 1.4, -1) + big(215, 465, 'back of a right hand', 25) + big(570, 465, 'in the mirror', 27); save('term.25', 'A mirror swaps left and right', b)
b = line([(30, 290), (150, 290)], 5) + ripple(240, BLUE, 1) + line([(330, 290), (470, 290)], 5) + ripple(560, RED, -1) + line([(650, 290), (770, 290)], 5) + big(240, 440, 'electron', 29, BLUE) + big(560, 440, 'positron', 29, RED); save('term.30', 'Two ripples in one field', b)
b = heap(110, 180, 21, 1, 6, 38, 32) + heap(480, 180, 24, 0, 6, 38, 32, 3) + big(200, 345, 'one kind', 27) + big(580, 345, 'another kind', 27) + bean(365, 430, 1, 0, 1.6) + bean(435, 430, 0, 0, 1.6) + big(400, 500, 'one of each makes a pair', 27); save('spot.5', 'Two heaps from the kitchen', b, 'Will something be left?')
# ---------- flashcards redrawn: no ring for an electron, rays in opposite pairs, tracks that really curl ----------
def haze(x, y, R, c, n=420, r=4):
    G = random.Random(5); b = ''
    for _ in range(n): d = min(abs(G.gauss(0, R * .42)), R); b += dot(*(round(v, 1) for v in at(x, y, d, G.uniform(0, 360))), r, c)
    return b
b = haze(320, 310, 225, '#8db7e0') + circ(320, 310, 12, RED) + ball(430, 205, 22, '−', fs=36) + arrow(600, 185, 460, 200) + big(695, 195, 'electron', 32) + arrow(600, 310, 342, 310) + big(695, 320, 'centre', 32)
save('term.2', 'An electron in an atom', b, 'Blue dots: where the electrons may be')
b = haze(300, 310, 225, '#eba59b') + ball(300, 310, 26, '−', fs=42) + arrow(590, 310, 336, 310) + big(690, 305, 'centre:', 29) + big(690, 340, 'minus', 29, BLUE) + arrow(590, 180, 435, 215) + big(690, 175, 'positrons:', 29) + big(690, 210, 'plus', 29, RED)
save('term.7', 'In an anti-atom the charges are swapped', b, 'Red dots: where the positrons may be')
b = haze(300, 310, 225, '#eba59b') + ball(300, 310, 26, '−', fs=42) + arrow(590, 310, 336, 310) + big(690, 320, 'antiproton', 29) + ball(420, 205, 20, '+', fs=34) + arrow(590, 190, 450, 202) + big(690, 200, 'positron', 29)
save('term.10', 'Antihydrogen', b, 'Red dots: where its one positron may be')
b = detring(400, 310, 205, (8, 20, 11, 23)) + body_(400, 310, 1.1)
for d in (30, 210, 75, 255): b += wave(*at(400, 310, 12, d), *at(400, 310, 183, d), 6, 8, 5, RED)
b += circ(400, 310, 11, AMB) + big(105, 190, 'detectors', 27) + line([(165, 200), (205, 225)], 3) + big(690, 480, 'gamma ray', 27, RED) + line([(620, 470), (505, 378)], 3, f'stroke="{RED}"')
save('term.12', 'Gamma rays in a hospital test', b, 'They fly off in pairs, in opposite directions')
def curl(s, c): # a track that starts to the right and winds up ever tighter
    x, y, a, p = 290, 300, 0, []
    for i in range(330): p.append((round(x, 1), round(y, 1))); k = 1 / (118 - .3 * i); x += 4 * math.cos(a); y += 4 * math.sin(a) * s; a += 4 * k
    return line(p, 6, f'stroke="{c}"')
b = wave(50, 300, 285, 300, 7, 12, 6) + curl(-1, BLUE) + curl(1, RED) + big(160, 260, 'photon', 29) + ball(540, 150, 24, '−', fs=38) + big(660, 160, 'electron', 29) + ball(540, 450, 24, '+', fs=38) + big(660, 460, 'positron', 29)
save('term.14', 'One photon becomes two particles', b, 'A magnet bends their tracks, one each way')
b = rect(0, 0, 800, 170, '#22304a', 0) + rect(0, 170, 800, 370, '#dcecf7', 0) + big(660, 125, 'space', 29, WHITE) + big(660, 225, 'air', 29) + line([(250, 75), (335, 195)], 7, f'stroke="{YEL}"') + big(170, 125, 'one ray in', 27, WHITE)
def shower(x, y, d, n):
    if not n: return ''
    o = ''
    for k, c in ((-1, BLUE), (0, '#8a93a5'), (1, RED)):
        q = at(x, y, 88, d + k * (23 if n == 3 else 15)); o += line([(x, y), q], 4, f'stroke="{c}"') + dot(*q, 6, c) + shower(*q, d + k * 20, n - 1)
    return o
b += shower(335, 195, 72, 3) + star(335, 195, 26) + big(655, 440, 'many new', 27) + big(655, 474, 'particles', 27)
save('term.17', '', big(0, 0, '') + b + big(400, 50, 'A cosmic ray makes a shower', 34, WHITE) + big(400, 578, 'Red dots are positrons', 27, TEAL))
b = ball(220, 270, 85, '0', fs=90) + ball(580, 270, 85, '0', fs=90) + big(400, 295, '=', 90) + big(220, 410, 'the particle', 30) + big(580, 410, 'its antiparticle', 30) + big(400, 490, 'No charge, so there is nothing to swap.', 28)
save('term.29', 'The particle and its twin are the same', b, 'Nobody has found one for sure')
b = line([(400, 240), (260, 390)], 12) + line([(400, 240), (540, 390)], 12) + circ(400, 230, 90, '#e8593b') + big(400, 240, 'oxygen', 30, WHITE) + circ(250, 400, 62, WHITE) + big(250, 408, 'hydrogen', 24) + circ(550, 400, 62, WHITE) + big(550, 408, 'hydrogen', 24)
save('term.34', 'A water molecule', b, 'Three atoms joined together')

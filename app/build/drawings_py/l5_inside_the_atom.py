"""The pictures of sci.the-very-small.inside-the-atom.L5: the cards, every step of the activities, the flashcards and a few more.
python3 app/build/drawings_py/l5_inside_the_atom.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: grey dot = inner electron, red dot = outer electron, dashed ring = free place."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
IN, OUT, BLUE, RED, NUC, AMB, WHITE = '#b9c3d3', '#d23c2a', '#2f6fb5', '#d23c2a', '#8fd0c6', '#e8a317', '#ffffff'
NA, CL = '#f3c58a', '#a9d8a0'
SPEC = {656: '#e0342b', 486: '#27b3c4', 434: '#5a45d6', 410: '#8a3fd1'}
def save(key, title, body, foot=None, good=True):
    t = big(400, 52, title, 34 if len(title) < 40 else 29) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 52 else 24, TEAL if good else '#b3261e') if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def el(x, y, c=OUT, r=12): return circ(x, y, r, c)
def gap(x, y, r=12): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{RED}" stroke-width="4" stroke-dasharray="5 5"/>'
def ring(x, y, r, col='#9aa3b5', w=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="7 8"/>'
def at(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))
def atom(cx, cy, shells, name, rs=(44, 78, 112, 146), r=11, nr=27, free=0, outer=OUT, fs=23, col=NUC):
    """shells [2,8,1]: rings with that many dots; the last is the outer one; free adds dashed places to it"""
    b = ''
    for k, n in enumerate(shells):
        last = k == len(shells) - 1; tot = n + (free if last else 0)
        b += ring(cx, cy, rs[k]); off = -90 if tot > 2 or last else 0
        for j in range(tot):
            x, y = at(cx, cy, rs[k], off + (j * 360 / max(tot, 1)) + (22.5 if k == 1 and not last else 0))
            b += gap(x, y, r) if j >= n else el(x, y, outer if last else IN, r)
    return b + circ(cx, cy, nr, col) + big(cx, cy + fs * .36, name, fs)
def wave(x, y, w, amp, n, col, sw=6):
    p = ' '.join(f'{"M" if i == 0 else "L"}{x + w * i / 200:.1f},{y - amp * math.sin(2 * math.pi * n * i / 200):.1f}' for i in range(201))
    return path(p, w=sw, col=col)
def cloud(cx, cy, n, s, seed=1, c='#5b48b8', r=4):
    R = random.Random(seed); b = ''
    for _ in range(n):
        d = min(R.gammavariate(3, s / 3), s * 2.6); a = R.uniform(0, 360); z = R.uniform(-1, 1); x, y = at(cx, cy, d * math.sqrt(1 - z * z), a); b += dot(round(x, 1), round(y, 1), r, c)
    return b
def lobes(cx, cy, n, dirs, d=62, s=24, seed=3, c='#5b48b8', r=4):
    R = random.Random(seed); b = ''
    for k in range(n):
        t = math.radians(dirs[k % len(dirs)]); u = max(14, R.gauss(d, s)); v = R.gauss(0, s * .75 * min(1, u / d))
        b += dot(round(cx + u * math.cos(t) - v * math.sin(t), 1), round(cy + u * math.sin(t) + v * math.cos(t), 1), r, c)
    return b
def box(x, y, s, n=2): # one orbital, with up to two electrons as an up arrow and a down arrow
    b = rect(x, y, s, s, WHITE, 6); m = s * .3
    if n > 0: b += arrow(x + m, y + s - 9, x + m, y + 9, 4, RED)
    if n > 1: b += arrow(x + s - m, y + 9, x + s - m, y + s - 9, 4, BLUE)
    return b
def sbox(x, y, s=34, n=2):
    b = rect(x, y, s, s, WHITE, 5)
    def a(cx, y1, y2, c):
        d = 7 if y2 > y1 else -7
        return line([(cx, y1), (cx, y2)], 3, f'stroke="{c}"') + line([(cx - 5, y2 - d), (cx, y2), (cx + 5, y2 - d)], 3, f'stroke="{c}"')
    if n > 0: b += a(x + s * .3, y + s - 6, y + 7, RED)
    if n > 1: b += a(x + s * .7, y + 7, y + s - 6, BLUE)
    return b
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 10)
def ball(x, y, r, f, s='', fs=24): return circ(x, y, r, f) + (big(x, y + fs * .36, s, fs) if s else '')
def nucl(cx, cy, n, R=46):
    b = circ(cx, cy, R, '#f6d9d2')
    for k in range(n): x, y = at(cx, cy, R * .5, -90 + k * 360 / n); b += circ(x, y, 16, RED) + big(x, y + 9, '+', 25, WHITE)
    return b

# ---------- the opening ----------
def three():
    b = pan(25, 95, 240, 400) + pan(280, 95, 240, 400) + pan(535, 95, 240, 400)
    b += rect(65, 300, 160, 70, '#cfe8f5', 6) + path('M95,300 Q100,262 135,256 Q185,252 192,300 Z', '#c3c7cf') + ''.join(circ(x, y, r, WHITE) for x, y, r in ((85, 280, 8), (208, 276, 9), (110, 240, 7), (150, 228, 10), (185, 236, 6), (205, 248, 6)))
    b += big(145, 145, 'sodium', 30) + big(145, 420, 'soft metal,', 25) + big(145, 452, 'fizzes in water', 25)
    b += path('M365,195 h70 v30 q40,24 40,60 v70 q0,15 -15,15 h-120 q-15,0 -15,-15 v-70 q0,-36 40,-60 z', '#dff0b8') + rect(358, 178, 84, 22, '#a9794a', 5)
    b += big(400, 145, 'chlorine', 30) + big(400, 420, 'green gas,', 25) + big(400, 452, 'harms lungs', 25)
    b += path('M595,350 v-130 q0,-20 20,-20 h80 q20,0 20,20 v130', w=16, col='#ff6a3d') + rect(583, 345, 24, 26, '#6b7280', 3) + rect(703, 345, 24, 26, '#6b7280', 3)
    return b + big(655, 145, 'neon', 30) + big(655, 420, 'gas in red signs,', 25) + big(655, 452, 'joins with nobody', 25)
save('hook', 'Three very different elements', three(), 'All three are made of the same kinds of pieces')
b = ''
for x, c, n, t, u in ((140, '#c3c7cf', 'sodium', 'soft metal', ''), (400, '#dff0b8', 'chlorine', 'green gas', '')):
    b += ball(x, 220, 72, c) + big(x, 228, n, 27) + big(x, 330, t, 26)
b += big(270, 235, '+', 54) + arrow(500, 220, 570, 220) + ''.join(poly([(x, y), (x + 34, y - 16), (x + 68, y), (x + 34, y + 16)], WHITE) + poly([(x, y), (x + 34, y + 16), (x + 34, y + 54), (x, y + 38)], '#e4e9f2') + poly([(x + 68, y), (x + 34, y + 16), (x + 34, y + 54), (x + 68, y + 38)], '#c6cfde') for x, y in ((625, 180), (595, 238), (668, 240))) + big(665, 330, 'salt', 27)
b += big(400, 430, 'What happens to them when they join?', 29)
save('summary', 'Two dangerous things make one you can eat', b)
save('intro.0', 'We count electrons in shells', atom(210, 320, [2, 8, 1], '11+', (64, 115, 166), 14, 34) + atom(590, 320, [2, 8, 7], '17+', (64, 115, 166), 14, 34, 1) + big(210, 115, 'sodium: 1 on the outside', 26) + big(590, 115, 'chlorine: 7 on the outside', 26), 'Each ring is a shell, and each dot is one electron')

# ---------- 0 what is inside an atom ----------
b = ring(290, 320, 110) + ring(290, 320, 200) + nucl(290, 320, 3, 52) + el(180, 320, BLUE, 17) + el(400, 320, BLUE, 17) + el(290, 120, BLUE, 17) + ''.join(big(x, y + 9, '−', 27, WHITE) for x, y in ((180, 320), (400, 320), (290, 120)))
b += big(620, 130, 'electron (minus)', 27) + line([(505, 122), (318, 120)], 4) + big(640, 240, 'nucleus, with', 27) + big(640, 274, '3 protons (plus)', 27) + line([(530, 255), (340, 305)], 4) + big(650, 400, '3 protons and', 26) + big(650, 434, '3 electrons, so', 26) + big(650, 468, 'this is lithium', 26)
save('expl.0.0', 'The parts of an atom', b, 'Not to scale: a real nucleus is far too small to draw here')
def pm(x, y, s): return circ(x, y, 34, RED if s == '+' else BLUE) + big(x, y + 14, s, 42, WHITE)
b = pm(280, 170, '+') + pm(520, 170, '−') + arrow(325, 170, 380, 170) + arrow(475, 170, 420, 170) + big(690, 180, 'pull', 30)
for y, s in ((310, '+'), (450, '−')): b += pm(330, y, s) + pm(470, y, s) + arrow(286, y, 220, y) + arrow(514, y, 580, y) + big(690, y + 10, 'push', 30)
save('expl.0.1', 'Plus and minus', b, 'Different charges pull each other, same charges push')
b = ''
for x, n, nm in ((140, 1, 'hydrogen'), (400, 11, 'sodium'), (660, 17, 'chlorine')):
    b += pan(x - 115, 110, 230, 380) + big(x, 160, nm, 30) + big(x, 262, str(n), 78, RED) + big(x, 300, 'proton' + 's' * (n > 1), 27) + big(x, 400, str(n), 78, BLUE) + big(x, 440, 'electron' + 's' * (n > 1), 27)
save('expl.0.2', 'The number of protons names the atom', b, 'Plus and minus are equal, so the whole atom has no charge')

# ---------- 1 five models ----------
def model(k, x, y):
    if k == 0: return circ(x, y, 52, '#b9bfcc')
    if k == 1: return circ(x, y, 52, '#f4a9b8') + ''.join(el(x + a, y + c, BLUE, 8) for a, c in ((0, -28), (26, -6), (16, 26), (-18, 24), (-28, -6)))
    if k == 2: return path(f'M{x-56},{y} a56,24 0 1 0 112,0 a56,24 0 1 0 -112,0', w=3, col='#8a93a6') + circ(x, y, 13, RED) + el(x - 40, y + 17, BLUE, 8) + el(x + 46, y - 14, BLUE, 8)
    if k == 3: return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>' for r in (24, 40, 56)) + circ(x, y, 10, RED) + el(x + 40, y, BLUE, 8)
    return cloud(x, y, 260, 26, 4, r=3) + dot(x, y, 6, RED)
b = ''
for k, (nm, yr, a, c) in enumerate((('Dalton', '1808', 'from weights', 'of gases'), ('Thomson', '1904', 'from charge', 'inside atoms'), ('Rutherford', '1911', 'from particles', 'that bounced'), ('Bohr', '1913', 'from colours', 'of hydrogen'), ('Quantum', '1926', 'from all of', 'these together'))):
    x, y = (140 + 260 * k, 165) if k < 3 else (270 + 260 * (k - 3), 420)
    b += model(k, x, y) + big(x, y + 88, f'{nm}, {yr}', 26) + big(x, y + 115, a, 23, TEAL) + big(x, y + 139, c, 23, TEAL)
save('expl.1.0', 'Five models of the atom', b)

# ---------- 2 Dalton ----------
def jar(x, y, c, s, t): return rect(x - 48, y - 45, 96, 90, c, 10) + big(x, y + 10, s, 27) + big(x, y + 78, t, 23)
b = ''
for y, o, l in ((175, '8 g', ''), (400, '10 g', '2 g')):
    b += jar(95, y, '#dbe8fa', '1 g', 'hydrogen') + big(178, y + 14, '+', 40) + jar(262, y, '#f8cfc6', o, 'oxygen') + arrow(330, y, 400, y) + jar(470, y, '#bfe3f2', '9 g', 'water')
    b += big(560, y + 14, '+', 40) + jar(645, y, '#f8cfc6', l, 'oxygen left over') if l else big(655, y + 10, 'nothing left over', 25)
save('expl.2.0', 'Hydrogen joins with 8 times its weight', b, 'The extra oxygen has nothing to join with')
b = circ(300, 290, 105, '#f0978a') + big(300, 285, 'oxygen', 30) + big(300, 322, '16', 34) + circ(165, 385, 52, '#dbe8fa') + big(165, 397, '1', 34) + circ(435, 385, 52, '#dbe8fa') + big(435, 397, '1', 34) + big(120, 470, 'hydrogen', 25) + big(480, 470, 'hydrogen', 25)
b += big(655, 210, 'hydrogen: 1 + 1 = 2', 25) + big(655, 260, 'oxygen: 16', 25) + big(655, 330, '2 and 16 is', 26) + big(655, 366, 'the same as', 26) + big(655, 408, '1 and 8', 34, RED)
save('expl.2.1', 'One piece of water', b, 'The numbers say how heavy each atom is')

# ---------- 3 Thomson, Nagaoka, and the particles that came back ----------
b = circ(200, 290, 130, '#f7bcc8') + ''.join(el(200 + a, 290 + c, BLUE, 14) for a, c in ((0, -80), (76, -25), (47, 65), (-47, 65), (-76, -25))) + big(200, 300, 'plus all over', 25) + big(200, 110, 'Thomson', 30) + big(200, 470, 'a soft ball', 27)
b += path('M420,290 a175,62 0 1 0 350,0 a175,62 0 1 0 -350,0', w=3, col='#8a93a6') + circ(595, 290, 48, RED) + big(595, 303, '+', 42, WHITE) + ''.join(el(595 + 175 * math.cos(t), 290 + 62 * math.sin(t), BLUE, 13) for t in [k * math.pi / 4 + .25 for k in range(8)]) + big(595, 110, 'Nagaoka', 30) + big(595, 470, 'a heavy centre and a ring', 27)
b += el(330, 522, BLUE, 12) + big(352, 531, 'an electron', 25, INK, 'start')
save('expl.3.0', 'Where is the plus?', b)
b = pan(25, 90, 365, 420) + pan(410, 90, 365, 420) + big(207, 130, 'if the plus is spread out', 26) + big(592, 130, 'what really happened', 26)
for x in (210, 595): b += circ(x, 300, 92, '#fbe3c0')
b += ''.join(arrow(45, y, 372, y, 5, AMB) for y in (235, 300, 365)) + big(207, 455, 'all go through', 26) + big(207, 487, 'nearly straight', 26)
b += arrow(430, 232, 757, 232, 5, AMB) + arrow(430, 368, 757, 368, 5, AMB) + line([(430, 300), (568, 300)], 5, f'stroke="{RED}"') + arrow(568, 300, 452, 268, 5, RED) + circ(595, 300, 17, RED) + big(595, 309, '+', 26, WHITE) + big(592, 455, 'most go through,', 26) + big(592, 487, 'a few bounce back', 26)
save('expl.3.1', 'Firing tiny particles at a heavy atom', b, 'A small heavy centre must be throwing them back')

# ---------- 4 falling in ----------
pts = []
for i in range(0, 1000): a = i * 360 * 4 / 1000; r = 185 * (1 - i / 1000) ** .6 + 14; pts.append(at(300, 325, r * .97, a))
b = path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), w=4, col='#6b7280') + circ(300, 320, 20, RED) + big(300, 330, '+', 28, WHITE) + el(499, 320, BLUE, 16)
for x, y, r in ((505, 235, -40), (105, 215, -150), (100, 490, 140)): b += f'<g transform="translate({x} {y}) rotate({r})">' + wave(0, 0, 80, 11, 3, AMB, 5) + '</g>'
b += big(660, 325, 'the electron', 27) + big(672, 160, 'light going out', 27, '#b87a00') + big(655, 430, 'With less energy,', 25) + big(655, 462, 'it comes closer', 25)
save('expl.4.0', 'What should happen to a circling electron', b, 'It should fall in almost at once. Real atoms don’t.', False)

# ---------- 5 lines of light ----------
def spec(x, y, w, h): # 400 to 700 nm, drawn to scale
    return rect(x, y, w, h, '#1d1b2e', 4) + ''.join(rect(x + (n - 390) / 300 * w - 3, y + 3, 6, h - 6, c, 0).replace('class="o"', '') for n, c in SPEC.items())
RB = ['#7a3fd1', '#5a45d6', '#2b62e0', '#27b3c4', '#35a853', '#b5d334', '#f6d32d', '#f39c12', '#e8622b', '#e0342b']
def prism(x, y): return poly([(x, y - 50), (x + 48, y + 36), (x - 48, y + 36)], '#dff1f7')
b = circ(75, 190, 36, '#ffd65c') + big(75, 258, 'sunlight', 25) + arrow(120, 190, 190, 190) + prism(250, 195) + big(250, 262, 'prism', 25) + arrow(308, 190, 360, 190) + ''.join(rect(380 + k * 38, 145, 39, 90, c, 0).replace('class="o"', '') for k, c in enumerate(RB)) + big(570, 272, 'every colour', 26)
b += rect(40, 372, 76, 36, '#f7a8c4', 16) + big(80, 458, 'glowing', 25) + big(80, 486, 'hydrogen', 25) + arrow(128, 390, 190, 390) + prism(250, 395) + big(250, 462, 'prism', 25) + arrow(308, 390, 360, 390) + spec(380, 345, 380, 90) + big(570, 472, 'only four thin lines', 26)
save('expl.5.0', 'Sunlight and hydrogen light', b, 'The same four lines, every time')
b = wave(70, 210, 437.3, 52, 2, SPEC[656], 7) + wave(70, 410, 410, 52, 3, SPEC[410], 7) + arrow(180, 130, 343, 130, 4) + arrow(290, 130, 127, 130, 4) + arrow(180, 332, 238, 332, 4) + arrow(180, 332, 106, 332, 4)
b += big(235, 112, 'one wave', 25) + big(172, 314, 'one wave', 25) + big(655, 200, 'red: 656', 29, SPEC[656]) + big(655, 236, 'nanometres', 25) + big(655, 400, 'violet: 410', 29, SPEC[410]) + big(655, 436, 'nanometres', 25)
save('expl.5.1', 'Wavelength is the length of one wave', b, 'Ten lakh nanometres make one millimetre')

# ---------- 6 Balmer ----------
b = ''.join(big(x, 120, s, 25) for x, s in ((85, 'number'), (225, 'times itself'), (380, 'minus 4'), (590, 'the sum')))
for k, n in enumerate((3, 4, 5, 6)):
    y = 180 + k * 78; c = list(SPEC.values())[k]; q = n * n
    b += big(85, y, str(n), 32) + big(225, y, str(q), 32) + big(380, y, str(q - 4), 32) + big(465, y, f'364.5 × {q} ÷ {q-4} =', 25, INK, 'start') + big(765, y, str(round(364.5 * q / (q - 4))), 30, c, 'end') + line([(40, y + 26), (770, y + 26)], 2)
save('expl.6.0', 'Balmer’s rule', b + big(400, 500, 'red, blue-green and two violets', 27), 'These are the four lines that hydrogen really gives')

# ---------- 7 Bohr ----------
LV = {1: 500, 2: 360, 3: 262, 4: 205, 5: 168, 6: 142}
def levels(x1, x2, ns=(1, 2, 3, 4, 5, 6), lab=True): return ''.join(line([(x1, LV[n]), (x2, LV[n])], 6) + (big(x1 - 14, LV[n] + 9, str(n), 24 if n < 5 else 23, INK, 'end') if lab else '') for n in ns)
b = ''.join(line([(150, y), (430, y)], 7) + big(128, y + 10, str(n), 28) for n, y in ((1, 480), (2, 330), (3, 210))) + el(230, 308, BLUE, 17) + big(560, 340, 'allowed', 27, TEAL) + arrow(500, 330, 445, 330)
b += f'<circle cx="330" cy="268" r="17" fill="#fff" stroke="{RED}" stroke-width="4" stroke-dasharray="5 5"/>' + line([(308, 246), (352, 290)], 6, f'stroke="{RED}"') + line([(352, 246), (308, 290)], 6, f'stroke="{RED}"') + big(615, 278, 'never in between', 27, RED) + arrow(500, 269, 365, 269, 5, RED)
b += arrow(60, 490, 60, 190) + big(60, 165, 'more energy', 24, INK).replace('x="60"', 'x="92"') + big(640, 490, 'the lowest level', 26) + arrow(530, 480, 445, 480)
save('expl.7.0', 'Energy levels', b, 'The electron can have one of these energies and no other')
b = levels(120, 700)
for k, (n, c) in enumerate(zip((3, 4, 5, 6), SPEC)):
    x = 200 + k * 130; b += el(x, LV[n] - 15, BLUE, 11) + arrow(x, LV[n] + 4, x, 350, 6, SPEC[c]) + big(x, 398, str(c), 27, SPEC[c])
b += big(412, 440, 'red, blue-green, violet, violet', 25) + big(90, 110, 'level', 24)
save('expl.7.1', 'Four drops, four colours', b, 'Each drop ends on level 2. The gaps are not to scale.')

# ---------- 8 waves that fit ----------
b = ''
def post(x, y): return circ(x, y, 11, '#a9794a')
for k, (n, s) in enumerate(((.5, 'one loop'), (1, 'two loops'), (1.5, 'three loops'))):
    y = 140 + k * 110; b += wave(110, y, 420, 36, n, BLUE) + f'<g opacity=".35">{wave(110, y, 420, -36, n, BLUE)}</g>' + post(110, y) + post(530, y) + big(660, y + 9, s, 27, TEAL)
b += wave(110, 490, 420, 36, 1.25, RED) + post(110, 490) + post(530, 490) + line([(510, 434), (550, 474)], 6, f'stroke="{RED}"') + line([(550, 434), (510, 474)], 6, f'stroke="{RED}"') + big(665, 485, 'two and a half:', 25, RED) + big(665, 515, 'this end is tied', 25, RED)
save('expl.8.0', 'A string tied at both ends', b)
b = wave(70, 300, 260, 60, .5, BLUE) + f'<g opacity=".35">{wave(70, 300, 260, -60, .5, BLUE)}</g>' + post(70, 300) + post(330, 300) + big(200, 150, 'a string', 30) + big(200, 430, 'held by two knots', 26) + cloud(600, 285, 620, 38, 8) + circ(600, 285, 13, RED) + big(600, 150, 'an electron', 30) + big(600, 430, 'held by the pull', 26) + big(600, 462, 'of the nucleus', 26) + line([(400, 130), (400, 480)], 3)
save('expl.8.1', 'Both are waves that are held', b, 'So only some patterns fit, for both')

# ---------- 9 orbitals ----------
b = ''
for x, n, s in ((140, 1, 'one try'), (400, 30, 'thirty tries'), (660, 1500, 'very many tries')): b += pan(x - 122, 130, 244, 300) + (dot(x + 38, 245, 6, '#5b48b8') if n == 1 else cloud(x, 280, n, 46, 5, r=6 if n < 99 else 3)) + circ(x, 280, 9, RED) + big(x, 470, s, 27)
save('expl.9.0', 'Each dot: where the electron was found once', b + big(400, 110, 'red: the nucleus', 24, RED), 'A new hydrogen atom for each try')
b = path('M60,290 a135,135 0 1 0 270,0 a135,135 0 1 0 -270,0', w=5) + circ(195, 290, 24, AMB) + circ(315, 228, 15, BLUE) + big(195, 110, 'orbit', 32) + big(195, 480, 'a line that a', 26) + big(195, 512, 'planet follows', 26) + cloud(600, 290, 1100, 58, 9) + circ(600, 290, 10, RED) + big(600, 110, 'orbital', 32) + big(600, 480, 'a map of where the', 26) + big(600, 512, 'electron may be found', 26) + line([(400, 100), (400, 510)], 3)
save('expl.9.1', 'Not the same thing', b)
b = cloud(140, 280, 900, 44, 2) + lobes(400, 280, 800, (-90, 90), 75, 25) + dashed([(300, 280), (500, 280)], RED, 4) + lobes(660, 280, 1000, (-45, 45, 135, 225), 75, 23) + ''.join(circ(x, 280, 8, RED) for x in (140, 400, 660)) + big(140, 450, 'round', 28) + big(400, 450, 'two parts', 28) + big(660, 450, 'four parts', 28)
save('expl.9.2', 'Orbitals have different shapes', b + big(400, 500, 'On the dashed line the electron is never found', 26, RED), 'Red dot: the nucleus')

# ---------- 10 spin ----------
b = box(190, 290, 130, 2) + box(520, 110, 130, 0) + big(255, 455, 'this orbital is full', 26) + big(585, 275, 'a higher orbital,', 26) + big(585, 307, 'still free', 26) + arrow(85, 430, 85, 180) + big(95, 155, 'more energy', 24)
b += arrow(430, 440, 430, 350, 6, RED) + big(480, 490, 'a third electron', 26) + path('M432,335 Q435,215 490,190', w=5, extra='stroke-dasharray="10 9"') + line([(470, 183), (494, 189), (482, 210)], 5)
save('expl.10.0', 'Two in one orbital, and then it is full', b, 'Arrow up and arrow down: the two kinds of spin')

# ---------- 11 shells ----------
b = cloud(120, 250, 420, 30, 2, r=3) + lobes(305, 250, 420, (0, 180), 50, 17, r=3) + lobes(490, 250, 420, (-90, 90), 50, 17, 4, r=3) + lobes(675, 250, 420, (-45, 135), 42, 17, 5, r=3) + ''.join(circ(x, 250, 7, RED) for x in (120, 305, 490, 675)) + big(120, 370, 'round', 26) + big(305, 370, 'left and right', 26) + big(490, 370, 'up and down', 26) + big(675, 370, 'front and back', 26) + big(400, 470, '4 orbitals, 2 electrons in each: 8 places', 29)
save('expl.11.0', 'The four orbitals of shell 2', b, 'Shown apart here. In the atom they all share one centre.')
def rows(upto=4, arrows=(2, 2, 2, 2), totals=True, q=False):
    b = ''; y = 110
    for n in range(1, upto + 1):
        k = n * n; per = 8 if n == 4 else 9; big1 = big(95, y + 34, f'shell {n}', 27)
        b += big1 + ''.join(sbox(180 + (j % per) * 46, y + (j // per) * 46, 40, arrows[n - 1]) for j in range(k))
        if totals: b += big(690, y + (34 if n < 4 else 56), f'{k} × 2 = {2*k}', 29, TEAL)
        y += 100
    return b + (big(95, y + 44, 'shell 5', 27) + big(350, y + 46, 'how many boxes?', 27, RED) + big(690, y + 46, '?', 38, RED) if q else '')
save('expl.11.1', 'Each box is one orbital', rows(), 'Two electrons in each, so 2, 8, 18 and 32')

# ---------- 12 building atoms ----------
b = ''
for x, y, s, z, nm in ((210, 190, [2, 8], 10, 'neon: 2, 8'), (590, 190, [2, 8, 1], 11, 'sodium: 2, 8, 1'), (210, 415, [2, 8, 7], 17, 'chlorine: 2, 8, 7'), (590, 415, [2, 8, 8], 18, 'argon: 2, 8, 8')):
    b += atom(x - 70, y + 20, s, f'{z}+', (36, 64, 92), 9, 24) + big(x + 120, y + 4, nm.split(': ')[0], 28) + big(x + 120, y + 42, nm.split(': ')[1], 30, RED)
save('expl.12.0', 'Counting outwards from the centre', b, 'Red dots are in the outermost shell')
EL = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar'.split()
def conf(z): return [z] if z <= 2 else [2, z - 2] if z <= 10 else [2, 8, z - 10]
def table(x0=30, y0=130, w=92, h=112, fill=None, cnt=True):
    b = ''
    for z in range(1, 19):
        c, r = (0, 0) if z == 1 else (7, 0) if z == 2 else ((z - 3) % 8, 1 + (z - 3) // 8)
        x, y = x0 + c * w, y0 + r * h
        b += rect(x + 3, y + 3, w - 6, h - 6, (fill or (lambda c, z: WHITE))(c, z), 8) + big(x + w / 2, y + 34, str(z), 23, '#6b7280') + big(x + w / 2, y + 66, EL[z - 1], 30) + (big(x + w / 2, y + 96, ', '.join(map(str, conf(z))), 23, RED) if cnt else '')
    return b
save('expl.12.1', 'The first 18 atoms', table() + big(400, 510, 'Top: how many protons. Bottom, red: electrons in each shell', 24), 'One proton and one electron more in each box')

# ---------- 13 overlap ----------
def places(x, y, n, full=0, s=30): return ''.join((el(x + k * s, y, IN, 10) if k < full else gap(x + k * s, y, 10)) for k in range(n))
b = arrow(60, 500, 60, 130) + big(95, 110, 'more energy', 24)
b += big(300, 110, 'shell 3', 29) + big(620, 110, 'shell 4', 29) + line([(140, 220), (460, 220)], 6) + places(165, 196, 10) + big(300, 256, '10 higher places', 25) + line([(140, 440), (460, 440)], 6) + places(195, 416, 8, 8) + big(300, 476, '8 lower places, full', 25)
b += line([(520, 300), (720, 300)], 6) + el(590, 276, OUT, 14) + gap(650, 276, 12) + big(620, 338, 'its first 2 places', 25) + big(620, 420, 'Potassium’s last', 25) + big(620, 452, 'electron goes here', 25) + arrow(620, 392, 594, 350, 5)
save('expl.13.0', 'Where does the 19th electron go?', b, 'To the lowest free place, and that one is in shell 4')

# ---------- 14 outer electrons ----------
b = atom(130, 280, [2, 1], '3+', (44, 78)) + atom(375, 280, [2, 8, 1], '11+', (38, 66, 100), 10) + atom(645, 280, [2, 8, 8, 1], '19+', (34, 60, 88, 122), 9, 23) + big(130, 450, 'lithium', 28) + big(375, 450, 'sodium', 28) + big(645, 450, 'potassium', 28)
save('expl.14.0', 'One electron on the outside', b, 'All three are soft metals that react with water')
b = atom(215, 280, [2, 7], '9+', (56, 110), 13, 30) + atom(585, 280, [2, 8, 7], '17+', (48, 88, 130), 12, 28) + big(215, 460, 'fluorine', 28) + big(585, 460, 'chlorine', 28)
save('expl.14.1', 'Seven electrons on the outside', b, 'Both are harsh gases')

# ---------- 15 periodic table ----------
PC = {0: '#f8cfc6', 6: '#cfe8c8', 7: '#dcd8f4'}
b = ''.join(big(30 + c * 92 + 46, 122, str(c + 1), 28, RED) for c in range(8)) + table(30, 135, 92, 112, lambda c, z: PC.get(c, WHITE), False) + big(400, 92, 'electrons in the outermost shell', 25, RED)
b += big(400, 190, 'helium has only 2,', 24) + big(400, 220, 'and its shell is full', 24)
save('expl.15.0', 'Alike elements stand in one column', b + big(400, 512, 'Row 1: shell 1. Row 2: shell 2. Row 3: shell 3.', 26), 'Every row starts when a new shell starts')

# ---------- 16 sodium gives ----------
b = ring(270, 310, 62) + ring(270, 310, 105) + ''.join(el(*at(270, 310, 62, a), IN, 12) for a in (0, 180)) + ''.join(el(*at(270, 310, 105, a * 45 + 22.5), IN, 12) for a in range(8)) + circ(270, 310, 36, RED) + big(270, 320, '11+', 28, WHITE) + el(560, 310, OUT, 18)
b += arrow(540, 292, 420, 292, 6, TEAL) + big(480, 272, 'pull of 11', 25, TEAL) + arrow(580, 330, 700, 330, 6, '#7b8597') + big(650, 368, 'push of 10', 25, '#5b6472') + big(560, 430, 'the outer electron', 26) + line([(560, 402), (560, 336)], 4) + big(200, 480, '10 inner electrons', 26)
save('expl.16.0', 'What sodium’s outer electron feels', b, '11 pull, 10 push. What is left is a pull of about 1.')
b = atom(190, 270, [2, 8, 1], '11+', (48, 84, 122), 12, 28) + arrow(335, 270, 430, 270) + atom(590, 270, [2, 8], '11+', (48, 84), 12, 28, outer=IN) + el(740, 170, OUT, 14) + arrow(690, 200, 722, 180, 5) + big(190, 450, 'sodium atom', 27) + big(190, 484, '11 plus, 11 minus', 25) + big(590, 450, 'sodium ion, plus 1', 27) + big(590, 484, '11 plus, 10 minus', 25)
save('expl.16.1', 'When one electron is gone', b, 'One plus too many, so the whole thing is plus')

# ---------- 17 chlorine takes ----------
b = atom(270, 310, [2, 8, 7], '17+', (62, 110, 160), 14, 34, 1)
gx, gy = at(270, 310, 160, -90 + 7 * 45)
b += el(600, 130, BLUE, 16) + arrow(578, 136, gx + 24, gy - 8, 6, TEAL) + big(650, 180, 'a new electron', 26) + big(630, 290, '17 pull, and the', 26) + big(630, 324, '10 grey ones push', 26) + big(630, 380, 'What is left is a', 26) + big(630, 414, 'pull of about 7', 26, RED) + big(140, 110, 'the free place', 25, RED) + line([(222, 120), (gx - 18, gy - 10)], 4)
b = b.replace(big(140, 110, 'the free place', 25, RED) + line([(222, 120), (gx - 18, gy - 10)], 4), big(150, 112, 'the free place', 25, RED) + line([(150, 122), (gx - 10, gy - 16)], 4))
save('expl.17.0', 'Chlorine has one free place', b, 'The dashed ring is a place where an electron can go')
b = line([(70, 290), (740, 290)], 8)
for s, v, up in (('caesium', .8, 1), ('sodium', .93, 0), ('hydrogen', 2.2, 1), ('carbon', 2.55, 0), ('chlorine', 3.16, 1), ('oxygen', 3.44, 0), ('fluorine', 4.0, 1)):
    x = 70 + (v - .6) / 3.5 * 650; b += circ(x, 290, 13, AMB) + line([(x, 276 if up else 304), (x, 236 if up else 344)], 4) + big(max(80, x), 220 if up else 376, s, 26) + big(max(80, x), 190 if up else 408, f'{v + .001:.1f}', 26, RED)
b += big(130, 480, 'pulls weakly', 27) + big(670, 480, 'pulls strongly', 27) + arrow(250, 471, 560, 471)
save('expl.17.1', 'How strongly atoms pull on electrons', b, 'Pauling’s numbers, from weak to strong')

# ---------- 18 counting the energy ----------
def coin(x, y, s, c, r=52): return circ(x, y, r, c) + big(x, y + 11, s, 29)
b = coin(150, 190, '−5.1', '#f3b9ae') + big(470, 182, 'to pull the electron', 27) + big(470, 216, 'off sodium', 27) + coin(150, 320, '+3.6', '#bfe3c4') + big(470, 312, 'given back when', 27) + big(470, 346, 'chlorine takes it', 27) + line([(80, 395), (720, 395)], 5) + coin(150, 465, '−1.5', '#f3b9ae') + big(470, 476, 'still missing', 29, RED)
save('expl.18.0', 'The swap alone', b, 'Far apart, sodium and chlorine do not swap', False)
def ion(x, y, r, s, c): return circ(x, y, r, c) + big(x, y + 12, s, 32)
b = ion(200, 170, 46, 'Na+', NA) + ion(600, 170, 62, 'Cl−', CL) + arrow(262, 170, 370, 170, 7) + arrow(520, 170, 430, 170, 7) + coin(150, 345, '−1.5', '#f3b9ae') + big(470, 355, 'missing after the swap', 27) + coin(150, 470, '5 +', '#bfe3c4') + big(470, 462, 'more than 5 given out', 27) + big(470, 496, 'as they come together', 27)
save('expl.18.1', 'Then the two ions pull each other', b, 'So more than 3.5 is left over, and the swap happens')

# ---------- 19 inside salt ----------
def grid(cx, cy, n, d, hl=True):
    b = ''; h = n // 2
    for i in range(n):
        for j in range(n):
            na = (i + j) % 2 == 0; x, y = cx + (i - h) * d, cy + (j - h) * d
            b += circ(x, y, d * (.31 if na else .5) - 2, NA if na else CL) + big(x, y + 9, '+' if na else '−', 27)
    if hl: b += f'<circle cx="{cx}" cy="{cy}" r="{d*.31+3}" fill="none" stroke="{RED}" stroke-width="7"/>'
    return b
b = grid(255, 320, 5, 88) + big(640, 170, 'Ringed in red:', 26) + big(640, 204, 'one sodium ion', 26) + big(640, 270, '4 chloride ions', 26) + big(640, 304, 'touch it here,', 26) + big(640, 338, '1 more is in front', 26) + big(640, 372, 'and 1 is behind', 26) + big(640, 438, '4 + 1 + 1 = 6', 31, RED)
save('expl.19.0', 'One layer of a salt crystal', b, None)

# ---------- 20 neon ----------
b = pan(25, 95, 365, 410) + pan(410, 95, 365, 410) + big(207, 138, 'give one away?', 28) + big(592, 138, 'take one more?', 28)
b += atom(150, 285, [2, 8], '10+', (48, 92), 12, 27).replace(el(242.0, 285.0, OUT, 12), gap(242, 285, 12)) + arrow(262, 285, 328, 285) + el(352, 285, OUT, 13) + big(207, 445, 'It costs about 22,', 25) + big(207, 477, 'nobody pays so much', 25)
b += atom(540, 285, [2, 8], '10+', (48, 92), 12, 27) + ring(540, 285, 118) + el(735, 285, BLUE, 13) + line([(712, 285), (670, 285)], 5) + line([(676, 265), (700, 305)], 6, f'stroke="{RED}"') + line([(700, 265), (676, 305)], 6, f'stroke="{RED}"') + big(592, 445, 'No free place inside,', 25) + big(592, 477, 'hardly any pull outside', 25)
save('expl.20.0', 'Neon', b, 'Neither leaves any energy over, so nothing happens')

# ---------- 21 xenon ----------
b = line([(90, 470), (730, 470)], 6)
for x, v, s, c in ((190, 21.6, 'neon', '#dcd8f4'), (410, 12.1, 'oxygen', '#f8cfc6'), (630, 12.1, 'xenon', '#bfe3c4')): b += rect(x - 60, 470 - v * 15, 120, v * 15, c, 4) + big(x, 470 - v * 15 - 14, f'{v}', 30) + big(x, 506, s, 28)
b += big(410, 534, '(two atoms joined)', 23)
save('expl.21.0', 'Energy to pull one electron off', b + big(560, 180, 'almost the same!', 29, RED) + line([(500, 192), (440, 242)], 4) + line([(590, 192), (622, 242)], 4), 'In electron volts')
def flask(x, y, f, s, t=''): return path(f'M{x-22},{y-90} v50 L{x-70},{y+60} q-6,18 14,18 h112 q20,0 14,-18 L{x+22},{y-40} v-50 z', f) + big(x, y + 115, s, 26) + (big(x, y + 145, t, 26) if t else '')
b = flask(130, 270, '#f4f8fa', 'xenon,', 'no colour') + big(250, 290, '+', 46) + flask(370, 270, '#b3322a', 'a dark', 'red gas') + arrow(480, 280, 560, 280) + flask(665, 270, '#f4f8fa', 'an orange-yellow', 'solid') + path('M612,318 L598,334 q-4,10 8,12 h118 q12,-2 8,-12 L718,318 z', '#f2a33a')
save('expl.21.1', 'What Bartlett saw in 1962', b, 'The first compound of xenon')

# ---------- 22 sharing ----------
b = ''
def pair(x, y, c1=OUT, c2=BLUE): return f'<ellipse cx="{x}" cy="{y}" rx="38" ry="24" fill="#fff3c9" stroke="{AMB}" stroke-width="3"/>' + el(x - 16, y, c1, 11) + el(x + 16, y, c2, 11)
for y, a, r1, c, r2, px, t, u in ((160, 'Cl', 56, 'Cl', 56, 250, 'pulling equally:', 'in the middle'), (310, 'H', 38, 'O', 62, 228, 'oxygen pulls more:', 'nearer to oxygen'), (460, 'Na+', 40, 'Cl−', 62, 0, 'chlorine pulls far more:', 'gone to chlorine')):
    b += ion(130, y, r1, a, CL if a == 'Cl' else '#dbe8fa' if a == 'H' else NA) + ion(375 if y < 200 else 350, y, r2, c, '#f0978a' if c == 'O' else CL) + (pair(px if y < 200 else 262, y) if px else '') + big(610, y - 4, t, 26) + big(610, y + 30, u, 26, TEAL)
b += el(350 - 74, 430, OUT, 11)
save('expl.22.0', 'From sharing to giving', b, 'There is no sharp line between the two')
b = rect(60, 130, 680, 320, '#f6e3cf', 12)
R = random.Random(7)
for i in range(6):
    for j in range(3): b += circ(130 + i * 108, 190 + j * 100, 30, '#e8a878') + big(130 + i * 108, 201 + j * 100, '+', 32)
b += ''.join(el(184 + (k % 5) * 108 + R.uniform(-8, 8), (150, 240, 340, 430)[k // 5] + R.uniform(-5, 5), BLUE, 11) for k in range(18)) + el(250, 500, BLUE, 12) + big(275, 509, 'a free outer electron', 26, INK, 'start')
save('expl.22.1', 'A piece of copper', b, 'The free electrons belong to the whole piece')

# ---------- 23 the chain in a cell ----------
b = rect(40, 300, 720, 26, '#e8d6a8', 4) + rect(40, 372, 720, 26, '#e8d6a8', 4)
for k in range(4): x = 130 + k * 150; b += circ(x, 350, 54, ('#dbe8fa', '#bcd5f2', '#96bce8', '#6d9fd9')[k]) + big(x, 361, str(k + 1), 31) + (path(f'M{x+18},{285} Q{x+75},{238} {x+128},{280}', w=5) + line([(x + 106, 276), (x + 130, 282), (x + 126, 257)], 5) if k < 3 else '') + el(x, 282, OUT, 11)
b += circ(690, 190, 34, '#f0978a') + circ(735, 190, 34, '#f0978a') + big(700, 140, 'oxygen', 27) + path('M600,272 Q640,250 668,226', w=5) + line([(646, 226), (670, 224), (664, 248)], 5) + big(130, 200, 'from food', 27) + arrow(130, 215, 130, 262)
b += big(400, 445, 'four proteins in a thin skin inside the cell', 26) + big(400, 490, 'each holds electrons more strongly than the one before', 25)
save('expl.23.0', 'Electrons handed along', b, 'The red dot is an electron. There are more steps in a real cell.')
# ---------- 24 gold ----------
b = ''
for x, c, s, t in ((210, '#d5dae2', 'sums without', 'relativity'), (590, '#f2c230', 'sums with', 'relativity')): b += circ(x, 260, 105, c) + big(x, 272, 'gold', 36) + big(x, 420, s, 28) + big(x, 455, t, 28)
save('expl.24.0', 'What colour should gold be?', b, 'Real gold is yellow')
# ---------- 25 ----------
b = ''
for k in range(5): b += f'<g transform="translate({95 + k * 122} 250) scale(.9)">{model(k, 0, 0)}</g>' + big(95 + k * 122, 345, ('Dalton', 'Thomson', 'Rutherford', 'Bohr', 'quantum')[k], 23)
b += f'<rect x="650" y="190" width="118" height="118" rx="10" fill="#fff" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9"/>' + big(709, 270, '?', 64, '#5b48b8')
save('expl.25.0', 'Will there be a sixth one?', b + arrow(60, 420, 740, 420) + big(400, 465, '1808 to today', 27), None)

# ---------- e1 ----------
SD = '#6f9a3a'
def sheet(shells=None, extra='', hand=False, cx=250, cy=325, rs=(65, 125, 185)):
    b = rect(30, 95, 440, 460, WHITE, 6) + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#6b7280" stroke-width="3"/>' for r in rs) + dot(cx, cy, 7)
    for k, n in enumerate((2, 8, 8)):
        f = shells[k] if shells and k < len(shells) else 0
        for j in range(n):
            x, y = at(cx, cy, rs[k], j * 360 / n + (0 if k == 0 else -90 + (22.5 if k == 1 else 0))); b += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="15" ry="11" fill="{SD}" stroke="{INK}" stroke-width="3"/>' if j < f else circ(x, y, 7, WHITE))
    return b + extra
b = sheet() + line([(250, 325), (435, 325)], 4, f'stroke="{RED}"') + f'<g transform="translate(435 325) rotate(40)">{poly([(0, 0), (-9, -22), (9, -22)], "#f3d9a8")}{rect(-9, -92, 18, 70, AMB, 2)}</g>'
b += big(635, 150, 'Hold the thread', 27) + big(635, 184, 'on the middle dot', 27) + big(635, 260, 'ring 1: 3 cm, 2 places', 25) + big(635, 310, 'ring 2: 6 cm, 8 places', 25) + big(635, 360, 'ring 3: 9 cm, 8 places', 25) + big(635, 440, 'red line: the thread', 25, RED)
save('setup.e1.0', 'Three rings round one dot', b)
b = ''
for x, n, c in ((210, 'sodium', '#c3c7cf'), (590, 'chlorine', '#dff0b8')): b += circ(x, 260, 100, c) + big(x, 255, n, 31) + big(x, 295, '11 electrons' if x < 300 else '17 electrons', 25) + big(x, 430, 'gives or takes?', 28)
save('setup.e1.1', 'Which one gives, which one takes?', b, 'Write your guess and your reason')
b = sheet([2, 1]) + big(635, 150, 'hydrogen: 1', 28) + big(635, 200, 'helium: 2', 28) + big(635, 235, 'ring 1 is full', 25, TEAL) + big(635, 295, 'lithium: 3', 28) + big(635, 330, 'starts ring 2', 25, TEAL) + big(635, 420, 'Go on like this,', 26) + big(635, 454, 'one seed more each', 26) + big(635, 488, 'time, up to argon', 26)
save('setup.e1.2', 'One more seed for each new atom', b)
b = ''
for k, (n, t, c) in enumerate((('1, 2 or 3', 'gives that many away', '#f8cfc6'), ('4', 'shares', WHITE), ('5, 6 or 7', 'takes, to make it 8', '#cfe8c8'), ('full', 'does neither', '#dcd8f4'))): y = 115 + k * 105; b += rect(50, y, 260, 84, c, 10) + big(180, y + 54, n, 32) + arrow(325, y + 42, 385, y + 42) + big(580, y + 52, t, 29)
save('setup.e1.3', 'What the outer count tells you', b, 'Left: how many seeds are on the outermost ring')
b = rect(40, 100, 720, 420, WHITE, 8) + ''.join(line([(40, y), (760, y)], 3) for y in (160, 232, 304, 376, 448)) + line([(250, 100), (250, 520)], 3) + line([(440, 100), (440, 520)], 3) + line([(640, 100), (640, 520)], 3) + big(145, 141, 'atom', 27) + big(345, 141, 'my guess', 27) + big(540, 141, 'the list', 27)
for k, (a, g, l, ok) in enumerate((('lithium', 'gives', 'gives 1', 1), ('beryllium', 'gives', 'shares', 0), ('oxygen', 'takes', 'takes 2', 1), ('neon', 'neither', 'nothing', 1), ('sodium', 'gives', 'gives 1', 1))): y = 206 + k * 72; b += big(145, y, a, 27) + big(345, y, g, 27) + big(540, y, l, 27) + (line([(680, y - 12), (695, y + 4), (725, y - 28)], 7, f'stroke="{TEAL}"') if ok else f'<circle cx="700" cy="{y-9}" r="20" fill="none" stroke="{RED}" stroke-width="6"/>')
save('setup.e1.4', 'Check your guesses', b, 'Tick what matches, circle what doesn’t')
b = atom(190, 245, [2, 8, 1], '', (42, 78, 114), 10, 8) + atom(560, 245, [2, 8, 7], '', (42, 78, 114), 10, 8, 1)
b += line([(176, 117), (204, 145)], 6) + line([(204, 117), (176, 145)], 6) + path('M215,118 Q340,70 462,150', w=5, col=TEAL) + line([(436, 150), (464, 152), (458, 124)], 5, f'stroke="{TEAL}"') + big(190, 400, 'sodium', 27) + big(560, 400, 'chlorine', 27) + big(400, 458, '−5.1 + 3.6 = −1.5', 31) + big(400, 502, '−1.5 + more than 5 = more than 3.5', 29, TEAL)
save('setup.e1.5', 'Move one dot, then do the sum', b)
save('flow.e1', 'The Full Shell Test', sheet([2, 8, 1]) + big(635, 220, 'This is sodium:', 28) + big(635, 262, '11 seeds', 30, RED) + big(635, 340, '2 on ring 1', 27) + big(635, 380, '8 on ring 2', 27) + big(635, 420, '1 on ring 3', 27))

# ---------- a1 the strip: 1 cm = 10 nm, 22 px a cm ----------
def strip(y=230, lines=(), lab=True, ends=True):
    X = lambda cm: 70 + cm * 22
    b = rect(48, y, 704, 110, WHITE, 2) + ''.join(line([(X(c), y + 110), (X(c), y + 110 - (24 if c % 5 == 0 else 13))], 2) for c in range(31))
    if ends: b += big(X(0), y + 146, '360', 25) + big(X(30), y + 146, '660', 25)
    for nm, c, t in lines: b += line([(X((nm - 360) / 10), y + 2), (X((nm - 360) / 10), y + 84)], 5 if t else 3, f'stroke="{c}"') + (big(X((nm - 360) / 10), y + t, str(nm), 25, c) if t else '')
    return b
FOUR = [(656, SPEC[656], -14), (486, SPEC[486], -14), (434, SPEC[434], -14), (410, SPEC[410], -44)]
MORE = [(397, '#8a3fd1', 0), (389, '#8a3fd1', 0), (383, '#8a3fd1', 0), (380, '#8a3fd1', 0)]
save('setup.a1.0', 'A ruler for light', strip() + rect(500, 222, 46, 126, '#f2cf5b', 3) + big(523, 395, 'tape', 25) + arrow(400, 200, 731, 200, 4) + arrow(400, 200, 71, 200, 4) + big(400, 180, '30 centimetres', 27) + big(400, 440, 'Two pieces taped together, 1 centimetre free at each end', 25), '1 centimetre on the strip is 10 nanometres')
save('setup.a1.1', 'Hydrogen’s four lines', strip(250, FOUR) + big(400, 455, 'Place on the strip: take away 360, divide by 10', 26) + big(400, 495, 'Red: 656 − 360 = 296, so 29.6 cm', 26), None)
save('setup.a1.5', 'Now 7, 8, 9 and 10', strip(250, FOUR + MORE) + big(190, 120, '397, 389, 383, 380', 26, SPEC[410]) + line([(150, 130), (132, 242)], 3), 'They come closer and closer together')
X0 = 70 + .45 * 22
save('setup.a1.6', 'Where the lines stop', strip(250, FOUR + MORE) + line([(X0, 240), (X0, 340)], 6) + big(135, 120, '364.5', 27) + line([(110, 132), (X0 + 2, 234)], 3) + big(400, 450, 'Gaps in centimetres, from the right:', 26) + big(400, 490, '17.0,  5.2,  2.4,  1.3,  0.8,  0.6,  0.3', 28), None)
# setup.a1.2 is the picture of expl.7.1 and setup.a1.4 is that of expl.6.0
Y9 = lambda n: 120 + 40 * n
def parts(x, a, b, text, col, side=1): return arrow(x, Y9(a), x, Y9(b), 5, col) + big(x + 16 * side, (Y9(a) + Y9(b)) / 2 + (9 if (a + b) % 2 else 29 if (b - a) % 4 == 0 else 9), text, 28, col, 'start' if side > 0 else 'end')
save('setup.a1.3', 'Where 9, 4 and 5 come from', ''.join(line([(215, Y9(n)), (700, Y9(n))], 1, 'stroke="#c9bfa4"') for n in range(1, 9)) + ''.join(line([(215, Y9(n)), (700, Y9(n))], 6) + big(200, Y9(n) + 9, t, 26, INK, 'end') for n, t in ((0, 'the top'), (4, 'level 3'), (9, 'level 2')))
     + parts(270, 0, 9, '9 parts', INK) + parts(430, 0, 4, '4 parts', INK) + parts(590, 4, 9, '5 parts', RED) + circ(590, Y9(4) - 14, 12, BLUE), 'The red drop has 5 of the 9 parts of energy')
save('flow.a1', 'The Crowding Strip', strip(250, FOUR + MORE), 'Hydrogen’s lines, each in its own place')

# ---------- a2 bars ----------
IE = [13.6, 24.6, 5.4, 9.3, 8.3, 11.3, 14.5, 13.6, 17.4, 21.6, 5.1, 7.6, 6.0, 8.2, 10.5, 10.4, 13.0, 15.8]
def bars(stage):
    Y = lambda v: 510 - v * 16; b = rect(20, 75, 760, 510, WHITE, 6) + ''.join(line([(75, Y(v)), (765, Y(v))], 1) + big(62, Y(v) + 8, str(v), 23, INK, 'end') for v in range(0, 26, 5))
    for k, v in enumerate(IE):
        x = 82 + k * 38; c = '#f0c56a' if stage < 2 else RED if k in (1, 9, 17) else '#6db4f2' if k in (2, 10) else '#f0c56a'
        if stage: b += rect(x, Y(v), 30, v * 16, c, 2)
        b += big(x + 15, 540, EL[k], 23)
    if stage > 1: b += arrow(167, 120, 177, 410, 5) + arrow(471, 170, 481, 415, 5) 
    return b + line([(75, 90), (75, 510), (765, 510)], 5) + big(430, 572, 'the 18 atoms, in order', 24)
save('setup.a2.0', 'Draw the two lines first', bars(0)); save('setup.a2.1', 'One bar for each atom', bars(1)); save('setup.a2.2', 'Colour the tall ones, mark the drops', bars(2)); save('flow.a2', 'Energy to pull one electron off', bars(2))

# ---------- a3 boxes ----------
save('setup.a3.0', 'Draw the boxes', rows(4, (2, 0, 0, 0), False), 'One box is one orbital')
save('setup.a3.1', 'Two arrows in every box', rows(), 'Count the arrows in each row')
save('setup.a3.2', 'What about shell 5?', rows(4, q=True))
save('flow.a3', 'Boxes for electrons', rows(3) + big(400, 440, 'Every box has room for two', 28))

# ---------- p1 the cups ----------
def cup(x, water=True, rust=0, oil=False, label='', sub='', y=150, lie=False):
    b = path(f'M{x-70},{y} L{x-55},{y+220} H{x+55} L{x+70},{y} Z', '#f4fafc')
    w = 100 if lie else 124 # B and C: the water covers the lower half of the nail
    if water: b += path(f'M{x-63},{y+w} L{x-56},{y+218} H{x+56} L{x+63},{y+w} Z', '#cfe6f3', 2)
    if oil: b += path(f'M{x-65},{y+78} L{x-63},{y+102} H{x+63} L{x+65},{y+78} Z', '#f2cf5b', 2)
    if lie: nail = line([(x - 38, y + 200), (x + 40, y + 200)], 10, 'stroke="#7b8597"') + line([(x - 40, y + 190), (x - 40, y + 210)], 7, 'stroke="#7b8597"')
    else: nail = line([(x - 32, y + 205), (x + 30, y + 42)], 10, 'stroke="#7b8597"') + line([(x + 19, y + 38), (x + 42, y + 47)], 7, 'stroke="#7b8597"')
    b += nail
    if rust: b += ''.join(circ(x - 2 + dx, y + 125 + dy, r, '#c2601c') for dx, dy, r in ((0, 0, 13), (-9, 22, 10), (6, -20, 9), (-16, 42, 7))[:rust])
    return b + big(x, y + 262, label, 31) + big(x, y + 294, sub, 25)
def cups(r=(0, 0, 0, 0)): return cup(110, False, r[0], label='A', sub='dry') + cup(305, True, r[1], label='B', sub='water') + cup(500, True, r[2], label='C', sub='salty water') + cup(695, True, r[3], True, 'D', 'water and oil', lie=True)
save('setup.p1.0', 'Day 1: set up four cups', cups(), 'In D the whole nail is under water, with oil on top')
save('setup.p1.1', 'Day 2: look and draw', cups((0, 0, 2, 0)), 'Look where the nail meets both water and air')
save('setup.p1.2', 'Day 3: compare B and C', cups((0, 1, 3, 0)), 'Yours may be quicker or slower than this')
save('setup.p1.3', 'Day 4: what about A and D?', cups((0, 2, 4, 0)), 'Draw all four again')
def nail(y, n, l, t): return big(70, y + 10, l, 32) + line([(150, y), (430, y)], 14, 'stroke="#7b8597"') + line([(150, y - 18), (150, y + 18)], 9, 'stroke="#7b8597"') + ''.join(circ(250 + k * 30, y, 13, '#c2601c') for k in range(n)) + big(610, y + 9, t, 26)
save('setup.p1.4', 'Day 5: put them side by side', nail(145, 0, 'A', 'no water') + nail(245, 3, 'B', 'water and air') + nail(345, 6, 'C', 'water, air and salt') + nail(445, 0, 'D', 'hardly any air'), 'Brown is rust. Yours may look a little different.')
save('flow.p1', 'Rust Race', cups((0, 1, 3, 0)), 'Which nail rusts first?')

# ---------- ch1 the wheel ----------
b = rect(90, 120, 620, 330, WHITE, 8)
for k, z in enumerate((11, 13, 16)): b += big(190, 200 + k * 90, f'atom {z}', 32) + big(470, 200 + k * 90, '2, 8, ' + ('?' if k else '1'), 34, RED)
save('setup.ch1.0', 'First do three by hand', b, 'Time yourself. What makes it slow?')
def wheel(cx, cy, sc=1): # the arrow on the small circle points to 11; the window beside it shows that atom's shells
    b = circ(0, 0, 225, '#fbe3c0')
    for k in range(18): x, y = at(0, 0, 201, k * 20); b += big(round(x, 1), round(y + 9, 1), str((k + 10) % 18 + 1), 25)
    b += circ(0, 0, 176, '#8fd0c6') + rect(38, -19, 104, 38, WHITE, 4) + circ(54, 0, 9, PC[0]) + big(101, 9, '2, 8, 1', 24, RED) + poly([(148, -15), (148, 15), (174, 0)], RED)
    b += ''.join(circ(-110, y, 10, c) + big(-90, y + 9, s, 25, INK, 'start') for y, c, s in ((-72, PC[0], 'gives'), (-30, PC[6], 'takes'), (30, WHITE, 'shares'), (72, PC[7], 'neither')))
    return f'<g transform="translate({cx} {cy}) scale({sc})">{b + circ(0, 0, 8, INK)}</g>'
b = wheel(260, 320, .96) + big(640, 190, 'Turn the red arrow', 27) + big(640, 224, 'to your atom', 27) + big(640, 310, 'The window shows', 27) + big(640, 344, 'its shells', 27) + big(640, 430, 'The dot shows', 27) + big(640, 464, 'what it does', 27)
save('setup.ch1.1', 'One usual design: a wheel', b, 'Here it is set to 11, sodium'); save('flow.ch1', 'The Atom Wheel', wheel(400, 325, 1.05))
b = ''
for k, z in enumerate((3, 9, 10)): x = 150 + k * 250; b += rect(x - 95, 150, 190, 270, '#fbe3c0', 8) + big(x, 205, f'atom {z}', 30) + (rect(x - 75, 240, 150, 150, WHITE, 4) + big(x, 300, ', '.join(map(str, conf(z))), 32, RED) + big(x, 350, ('gives', 'takes', 'neither')[k], 28) if k < 2 else rect(x - 75, 240, 150, 150, '#8fd0c6', 4) + big(x, 322, 'lift me', 28))
save('setup.ch1.2', 'A surprising design: flaps', b, 'Yours can be a song, a board game, anything')
b = rect(110, 110, 580, 380, WHITE, 8) + big(400, 170, 'Warning!', 36, RED) + big(400, 240, 'Hydrogen can give or take.', 29) + big(400, 300, 'Boron mostly shares.', 29) + big(400, 360, 'Works only for atoms 1 to 18.', 29) + big(400, 430, 'For others you need a longer rule.', 27)
save('setup.ch1.3', 'Write on the back where it fails', b)

# ---------- g1 cards ----------
def card(x, y, s, v, c, w=120, h=165): return rect(x - w / 2, y - h / 2, w, h, c, 10) + big(x, y + 2, s, 40) + big(x, y + 50, v, 27)
P, M, D = '#f8cfc6', '#cfe8c8', '#dcd8f4'
save('setup.g1.0', 'Three kinds of card', card(140, 230, 'Na', 'plus 1', P, 170, 220) + card(400, 230, 'O', 'minus 2', M, 170, 220) + card(660, 230, 'Ne', 'none', D, 170, 220) + big(140, 400, '15 cards that', 26) + big(140, 432, 'give', 28, RED) + big(400, 400, '20 cards that', 26) + big(400, 432, 'take', 28, RED) + big(660, 400, '5 cards that', 26) + big(660, 432, 'join nothing', 28, RED), 'Cut them out and shuffle')
b = card(130, 240, 'Mg', 'plus 2', P) + card(265, 240, 'Cl', 'minus 1', M) + card(400, 240, 'Cl', 'minus 1', M) + big(265, 375, '2 − 1 − 1 = 0', 31, TEAL) + big(265, 415, 'a set: 3 points', 27) + ''.join(rect(600 + k * 5, 155 + k * 5, 120, 165, '#2f6fb5', 10) for k in range(4)) + big(670, 375, 'draw pile', 27) + line([(500, 120), (500, 440)], 3)
save('setup.g1.1', 'Lay down a set that adds up to zero', b + big(400, 500, 'Draw one, lay down sets, pass one card to the left', 27))
save('setup.g1.2', 'Count your points', card(110, 200, 'Na', 'plus 1', P) + card(240, 200, 'Cl', 'minus 1', M) + big(175, 325, '2 cards: 2 points', 26) + ''.join(card(420 + k * 78, 200, s, v, c, 76, 150).replace('font-size:27px', 'font-size:0px') for k, (s, v, c) in enumerate((('Al', '', P), ('Al', '', P), ('O', '', M), ('O', '', M), ('O', '', M)))) + big(575, 325, '5 cards: 5 points', 26) + big(400, 440, 'One point for every card in your sets', 29), 'The player with most points wins')
save('flow.g1', 'Salt Makers', card(290, 290, 'Na', 'plus 1', P, 190, 250) + card(510, 290, 'Cl', 'minus 1', M, 190, 250) + big(400, 480, '1 − 1 = 0, so they make a set', 30, TEAL))

# ---------- story ----------
b = rect(110, 90, 580, 420, WHITE, 8) + ''.join(line([(135, y), (665, y)], 2, 'stroke="#c6cfde"') for y in (200, 290, 395)) + line([(135, 320), (665, 320)], 4) + big(360, 180, 'pull the electron off', 28) + big(600, 182, '− 5', 34, RED) + big(360, 270, 'chlorine pays back', 28) + big(600, 272, '+ 3.5', 34, TEAL) + big(360, 378, 'still short by', 28) + big(600, 380, '1.5', 34, RED) + big(400, 460, 'Who pays this?', 30)
save('story.2', 'Imtiaz’s notebook, in coins', b)
save('story.3', 'Inside Pavithra’s crystal', grid(400, 320, 5, 90), 'Each one is held by the ones all around')

# ---------- flashcards ----------
S = lambda k, t, b, f=None: save(f'term.{k}', t, b, f)
S(0, '', model(1, 0, 0).join(('<g transform="translate(210 260) scale(2.1)">', '</g>')) + cloud(590, 250, 900, 42, 3) + circ(590, 260, 10, RED) + big(210, 430, 'an old one', 28) + big(590, 430, 'today’s', 28))
S(1, '', cloud(400, 300, 1500, 82, 3) + circ(400, 300, 14, RED) + big(400, 560, 'nucleus in the middle, electrons around it', 27))
S(2, '', ring(400, 255, 205) + circ(400, 255, 6, RED) + line([(410, 249), (462, 212)], 3) + big(500, 200, 'the nucleus', 28) + big(400, 420, 'the whole atom', 28) + big(400, 515, 'If the atom was as wide as a school hall,', 27) + big(400, 552, 'the nucleus would be like a grain of salt', 27))
S(3, '', ring(400, 290, 90) + ring(400, 290, 165) + nucl(400, 290, 3, 46) + ''.join(el(x, y, BLUE, 20) + big(x, y + 10, '−', 30, WHITE) for x, y in ((310, 290), (490, 290), (400, 125))) + big(400, 540, 'the three blue ones are electrons', 27))
S(4, '', ring(400, 290, 90) + ring(400, 290, 165) + nucl(400, 290, 3, 60) + ''.join(el(x, y, IN, 13) for x, y in ((310, 290), (490, 290), (400, 125))) + big(400, 540, 'the three plus ones are protons', 27))
S(5, '', pm(250, 190, '+') + pm(550, 190, '−') + arrow(296, 190, 380, 190) + arrow(504, 190, 420, 190) + pm(330, 380, '+') + pm(470, 380, '+') + arrow(284, 380, 200, 380) + arrow(516, 380, 600, 380) + big(400, 530, 'some charges pull, some push', 27))
S(8, '', ''.join(line([(150, LV[n]), (560, LV[n])], 7) + big(590, LV[n] + 9, str(n), 27, INK, 'start') for n in (1, 2, 3, 4)) + el(350, LV[2] - 20, BLUE, 17))
S(9, '', cloud(210, 290, 1100, 60, 2) + lobes(580, 290, 1000, (-90, 90), 95, 30) + circ(210, 290, 9, RED) + circ(580, 290, 9, RED))
S(10, '', rows(3, (2, 2, 2, 2), False).join(('<g transform="translate(70 60)">', '</g>')))
S(11, '', rect(170, 170, 190, 220, WHITE, 10) + arrow(265, 350, 265, 210, 12, RED) + rect(440, 170, 190, 220, WHITE, 10) + arrow(535, 210, 535, 350, 12, BLUE) + big(265, 450, 'up', 32) + big(535, 450, 'down', 32))
S(12, '', box(150, 170, 220, 2) + big(260, 440, 'two fit', 30) + rect(440, 170, 220, 220, WHITE, 6) + ''.join(arrow(480 + k * 70, 370, 480 + k * 70, 190, 6, RED) for k in range(3)) + line([(430, 160), (670, 400)], 9, f'stroke="{RED}"') + big(550, 440, 'three never do', 30, RED))
S(13, '', ''.join(ring(400, 290, r) for r in (80, 150, 220)) + circ(400, 290, 26, RED) + ''.join(circ(400 + r, 290, 24, WHITE) + big(400 + r, 300, str(k + 1), 28) for k, r in enumerate((80, 150, 220))))
S(14, '', atom(400, 290, [2, 8, 7], '17+', (80, 145, 215), 18, 40) + big(400, 565, 'the seven red ones', 28, RED))
S(15, '', table(30, 110, 92, 112, lambda c, z: PC.get(c, WHITE), False) + big(400, 510, 'the first 18 boxes of the table', 27))
S(17, '', atom(330, 290, [2, 8], '11+', (80, 145), 16, 40, outer=IN) + el(620, 180, OUT, 18) + arrow(490, 240, 590, 192) + big(400, 530, '11 plus, 10 minus: an ion with plus 1', 28))
S(18, '', atom(260, 290, [2, 8, 1], '11+', (65, 110, 160), 15, 36).replace(el(*at(260, 290, 160, -90), OUT, 15), gap(260, 130, 15)) + arrow(300, 125, 480, 125, 7) + el(510, 125, OUT, 16) + big(600, 290, 'about 5', 42, RED) + big(600, 335, 'electron volts', 28))
S(19, '', coin(400, 280, '1 eV', '#ffd65c', 130) + big(400, 490, 'a tiny amount of energy, for one electron', 27))
S(20, '', ring(250, 290, 70) + ring(250, 290, 120) + ''.join(el(*at(250, 290, 70, a), IN, 14) for a in (0, 180)) + ''.join(el(*at(250, 290, 120, a * 45 + 22.5), IN, 14) for a in range(8)) + circ(250, 290, 36, RED) + big(250, 300, '11+', 27, WHITE) + el(650, 290, OUT, 18) + arrow(625, 290, 520, 290, 4) + big(560, 250, 'a weak pull', 27) + big(250, 480, 'the grey ones are in between', 27))
S(21, '', ion(230, 290, 60, 'H', '#dbe8fa') + ion(570, 290, 100, 'F', CL) + pair(425, 290) + big(400, 470, 'the shared electrons are nearer to fluorine', 27))
S(22, '', atom(400, 280, [2, 8, 8], '', (70, 135, 205), 17, 14) + big(400, 545, 'eight on the outside', 28))
S(24, '', grid(400, 290, 5, 90, False) + big(400, 560, 'sodium and chlorine, joined in salt', 27))
def cube(): # 27 ions, open enough to see every one; the lines join neighbours
    P = lambda i, j, z: (202 + i * 150 + z * 48, 470 - j * 135 - z * 36); R = range(3); b = ''
    for z in (2, 1, 0):
        for j in R:
            for i in R:
                b += ''.join(line([P(i, j, z), P(*n)], 3, 'stroke="#9aa3b5"') for n in ((i + 1, j, z), (i, j + 1, z), (i, j, z + 1)) if max(n) < 3)
    for z in (2, 1, 0):
        for j in R:
            for i in R: na = (i + j + z) % 2 == 0; b += circ(*P(i, j, z), 17 if na else 27, NA if na else CL)
    return b
S(25, '', cube() + big(400, 560, 'the same pattern in every direction', 27))
S(26, '', circ(400, 270, 105, '#f2c230') + big(400, 282, 'gold', 38) + big(400, 450, 'its inner electrons move at more than', 27) + big(400, 486, 'half the speed of light', 27))
S(29, '', poly([(110, 330), (185, 290), (260, 330), (185, 370)], WHITE) + poly([(110, 330), (185, 370), (185, 440), (110, 400)], '#e4e9f2') + poly([(260, 330), (185, 370), (185, 440), (260, 400)], '#c6cfde') + path('M340,290 L355,430 H445 L460,290 Z', '#cfe6f3') + f'<ellipse cx="615" cy="380" rx="70" ry="48" fill="{SD}" stroke="{INK}" stroke-width="4"/>' + big(185, 490, 'salt', 28) + big(400, 490, 'water', 28) + big(615, 490, 'a seed', 28))
S(30, '', path('M90,180 H300 Q360,180 400,300 Q440,430 520,430 H720', w=7) + circ(190, 150, 30, AMB) + circ(620, 400, 30, AMB) + arrow(330, 150, 450, 330, 5, TEAL) + big(200, 250, 'more energy', 27) + big(620, 490, 'less energy', 27))
# ---------- spotted ----------
b = f'<g transform="rotate(-8 400 300)">{rect(140, 220, 430, 130, WHITE, 24)}{rect(566, 245, 70, 80, RED, 8)}{rect(140, 220, 430, 36, "#6db4f2", 10)}{big(340, 310, "sodium fluoride", 34)}</g>'
save('spot.1', '', b)
save('spot.5', '', rect(110, 170, 580, 240, '#1d1b2e', 16) + f'<text x="400" y="325" text-anchor="middle" style="font:700 110px sans-serif;fill:none;stroke:#ff6a3d;stroke-width:6px">OPEN</text>' + big(400, 480, 'neon glows orange-red', 28))

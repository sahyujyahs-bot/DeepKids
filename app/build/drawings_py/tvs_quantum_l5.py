"""The pictures of sci.the-very-small.quantum.L5: the cards, every step of the activities, and the weak flashcards drawn again.
python3 app/build/drawings_py/tvs_quantum_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add with add_drawing.py.
Everywhere: amber dot = photon, round lens with stripes = polarising lens (the stripes show the direction that gets through),
double arrow = the direction in which a photon shakes, tick = passes, cross = stopped."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
AMB, RED, BLUE, GREEN, WHITE, SKY, WOOD, GREY = '#f2b32a', '#d23c2a', '#2f6fb5', '#3f8f4f', '#ffffff', '#cfe8f5', '#d9a86a', '#c3c9d6'
NIGHT, PURPLE = '#1e2340', '#cdb7ee'
def save(key, title, body, foot=None, good=True):
    t = big(400, 52, title, 34 if len(title) < 40 else 29) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 52 else 24, TEAL if good else '#b3261e') if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def pol(x, y, r, d): a = math.radians(d); return x + r * math.sin(a), y - r * math.cos(a)  # 0 is up, turning like a clock
def arrow(x1, y1, x2, y2, w=5, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 17 * math.cos(a + d), y2 - 17 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def shake(x, y, deg, r=34, col=RED, w=6): a, b = pol(x, y, r, deg), pol(x, y, -r, deg); return arrow(x, y, *a, w, col) + arrow(x, y, *b, w, col)
def photon(x, y, deg=None, r=10, al=34): return (shake(x, y, deg, al) if deg is not None else '') + circ(x, y, r, AMB)
def lens(x, y, r, deg, f='#dcecf7'):
    b = circ(x, y, r, f); a = math.radians(deg)
    for k in range(-3, 4):
        o = k * r / 4; h = math.sqrt(r * r - o * o) * .88; cx, cy = x + o * math.cos(a), y + o * math.sin(a)
        b += line([(round(cx - h * math.sin(a), 1), round(cy + h * math.cos(a), 1)), (round(cx + h * math.sin(a), 1), round(cy - h * math.cos(a), 1))], round(max(1.6, r / 14), 1), 'stroke="#6f86a8"')
    return b
def tick(x, y, s=12, col=GREEN): return line([(x - s, y), (x - s * .25, y + s * .8), (x + s, y - s * .9)], 6, f'stroke="{col}"')
def cross(x, y, s=10, col=RED): return line([(x - s, y - s), (x + s, y + s)], 6, f'stroke="{col}"') + line([(x - s, y + s), (x + s, y - s)], 6, f'stroke="{col}"')
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 12)
def coin(x, y, s, r=32, fs=32): return circ(x, y, r, '#ffd766') + big(x, y + fs * .36, s, fs)
def word(x, y, s, w=86, h=44, fs=26): return rect(x - w / 2, y - h / 2, w, h, {'red': RED, 'blue': BLUE}.get(s, WHITE), 8) + big(x, y + fs * .36, s, fs, WHITE)
def wave(x, y, w, amp, n, col, sw=6): return path(' '.join(f'{"M" if i == 0 else "L"}{x + w * i / 200:.1f},{y - amp * math.sin(2 * math.pi * n * i / 200):.1f}' for i in range(201)), w=sw, col=col)
def table(x, y, ws, h, rows, fs=25, head='#dbe6f6'):
    b = ''
    for j, r in enumerate(rows):
        cx = x
        for k, c in enumerate(r):
            b += rect(cx, y + j * h, ws[k], h, head if j == 0 else WHITE, 0); m = cx + ws[k] / 2; v = y + j * h + h / 2
            b += tick(m, v) if c == 'Y' else cross(m, v) if c == 'N' else word(m, v, c, min(ws[k] - 14, 90), h - 14, fs - 2) if c in ('red', 'blue') else big(m, v + fs * .36, str(c), fs)
            cx += ws[k]
    return b
def child(x, y, shirt, hair=False, face=1):
    b = (path(f'M{x-34},{y-4} q-10,70 4,96 h20 q-16,-50 -6,-90 z', INK) if hair else '') + path(f'M{x-52},{y+150} q0,-96 52,-96 q52,0 52,96 z', shirt) + circ(x, y, 38, '#a8703f')
    b += path(f'M{x-39},{y} q-2,-46 39,-46 q41,0 39,46 q-18,-26 -39,-26 q-21,0 -39,26 z', INK) + dot(x - 13 * 1 + 4 * face, y + 4, 4) + dot(x + 13 + 4 * face, y + 4, 4)
    return b + path(f'M{x-10+4*face},{y+18} q10,8 20,0', w=4)
def envelope(x, y, s, w=150, h=90, f='#f6e3c3'): return rect(x - w / 2, y - h / 2, w, h, f, 6) + big(x, y + 9, s, 25)

PL = ['red, red', 'red, blue', 'blue, red', 'blue, blue']
# ---------- opening ----------
H1, H2 = 'HTTHTHHT', 'HTTHTHTT'
b = child(120, 170, '#e58a3c') + child(680, 170, '#5a9bd4', True, -1) + big(120, 370, 'Chennai', 28) + big(680, 370, 'Shillong', 28)
for k in range(8):
    y = 112 + k * 48; same = H1[k] == H2[k]
    b += coin(310, y, H1[k], 21, 24) + coin(490, y, H2[k], 21, 24) + (dashed([(340, y), (460, y)], GREEN, 5) if same else '')
b += big(310, 515, 'their list', 25) + big(490, 515, 'their list', 25)
save('hook', 'Two coins, far apart', b, 'Each list looks like luck. Why do they agree so often?')
b = circ(400, 250, 40, PURPLE) + big(400, 330, 'made together here', 26) + arrow(350, 250, 230, 250) + arrow(450, 250, 570, 250) + photon(285, 250) + photon(515, 250)
b += pan(40, 130, 180, 330) + pan(580, 130, 180, 330) + big(130, 175, 'lab 1', 30) + big(670, 175, 'lab 2', 30)
for k, v in enumerate('YNNYY'): b += ''.join((tick if v == 'Y' else cross)(x, 225 + k * 48) for x in (130, 670))
save('summary', 'Two packets of light, one match', b + big(400, 420, 'more than a kilometre', 26) + big(400, 454, 'between the labs', 26), 'Each list alone looks like coin tosses')
save('intro.0', 'A photon is one packet of light', rect(60, 200, 90, 130, GREY, 8) + poly([(150, 200), (200, 165), (200, 365), (150, 330)], '#8fa0bb') + big(130, 415, 'torch', 27) + ''.join(photon(240 + k * 52 + (k % 2) * 8, 215 + (k * 67) % 110, None, 13) for k in range(10)) + line([(560, 400), (535, 332)], 4) + big(560, 435, 'one photon', 28), 'Not to scale: a real torch sends far too many to draw')

# ---------- 0 quantum ----------
R = random.Random(3); b = pan(40, 105, 340, 390) + pan(420, 105, 340, 390)
for _ in range(70): x, y = R.uniform(90, 330), R.uniform(290, 400); b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="13" ry="5" transform="rotate({R.uniform(0,180):.0f} {x:.0f} {y:.0f})" fill="#fffdf2" stroke="{INK}" stroke-width="2"/>'
b += big(210, 160, 'rice', 32) + big(210, 205, 'comes in grains', 27) + big(590, 160, 'light', 32) + big(590, 205, 'comes in photons', 27) + ''.join(circ(470 + 60 * (k % 5), 290 + 50 * (k // 5), 13, '#6cc070') for k in range(15))
save('expl.0.0', 'Both come in pieces that you can count', b + big(210, 460, 'no half grains', 26) + big(590, 460, 'no half photons', 26))
b = ''
for y, nm, col, n, r in ((165, 'red', '#e0342b', 5, 15), (295, 'blue', '#2f6fb5', 8, 25), (425, 'ultraviolet', '#7b3fb0', 13, 37)):
    b += big(105, y + 10, nm, 28) + wave(200, y, 330, 34, n, col, 5) + circ(660, y, r, col)
save('expl.0.1', 'Faster shaking, bigger packets', b + big(365, 515, 'how fast the light shakes', 26) + big(660, 515, 'energy in one', 26) + big(660, 545, 'photon', 26))
b = ''
for x, nm, n in ((210, 'dim red lamp', 3), (590, 'bright red lamp', 14)):
    b += pan(x - 175, 110, 350, 390) + circ(x - 110, 290, 42, '#e0342b') + rect(x - 128, 330, 36, 34, GREY, 4) + big(x, 160, nm, 29) + ''.join(circ(x - 30 + 42 * (k % 4) + 12 * (k // 4 % 2), 225 + 50 * (k // 4), 12, '#e0342b') for k in range(n)) + big(x, 460, 'few photons' if n < 9 else 'many photons', 27)
save('expl.0.2', 'Brighter means more, not bigger', b, 'Every red photon here is the same size')
# ---------- 1 too small ----------
b = path('M20,480 Q190,210 360,300 Q520,390 620,480 Z', '#e8c680') + big(260, 530, 'from the bus it looks smooth', 27) + circ(640, 220, 125, WHITE)
for k in range(44):
    x, y = R.uniform(-92, 92), R.uniform(-92, 92)
    if x * x + y * y < 9500: b += circ(round(640 + x), round(220 + y), 14, '#e0b566')
save('expl.1.0', 'A sand dune is made of grains', b + line([(400, 322), (528, 262)], 4) + big(640, 385, 'up close: grains', 27))
def stairs(x, y, w, h, n, f=WOOD): return ''.join(rect(x + k * w, y - (k + 1) * h, w, (k + 1) * h, f, 0) for k in range(n))
b = poly([(50, 460), (360, 460), (360, 180)], '#a9cfa6') + circ(215, 288, 20, RED) + big(200, 500, 'a swing seems to', 27) + big(200, 532, 'take any amount', 27)
b += stairs(440, 460, 78, 70, 4) + circ(557, 302, 17, BLUE) + path('M560,280 Q580,190 628,222', w=5, col=RED) + line([(612, 205), (630, 224), (606, 232)], 5, f'stroke="{RED}"') + big(596, 500, 'an electron goes from', 27) + big(596, 532, 'step to step', 27) + big(510, 165, 'one photon in', 26, RED)
save('expl.1.1', 'Any height, or only the steps', b)
# ---------- 2 light ----------
def slits(x, y0=120, y1=480, a=265, b_=335, g=14): return rect(x, y0, 18, a - g - y0, '#6b7280', 0) + rect(x, a + g, 18, b_ - a - 2 * g, '#6b7280', 0) + rect(x, b_ + g, 18, y1 - b_ - g, '#6b7280', 0)
b = rect(40, 262, 90, 76, GREY, 8) + big(95, 385, 'very dim', 26) + big(95, 415, 'light', 26) + photon(190, 300) + arrow(210, 300, 280, 300) + slits(330) + big(340, 520, 'card with two slits', 26) + rect(620, 120, 26, 360, NIGHT, 0) + big(640, 520, 'screen', 26) + dot(633, 215, 9, AMB) + line([(655, 215), (700, 200)], 4) + big(725, 180, 'one dot', 25)
save('expl.2.0', 'One photon at a time', b, 'Seen from the side, and not to scale')
def screen(x, y, w, h, n, seed=5):
    Q = random.Random(seed); b = rect(x, y, w, h, NIGHT, 6); k = 0
    while k < n:
        u = Q.uniform(.03, .97)
        if Q.random() < math.cos(math.pi * 5 * (u - .5)) ** 2: b += dot(round(x + u * w, 1), round(y + Q.uniform(.03, .97) * h, 1), 4 if n < 50 else 2.6, '#ffd766'); k += 1
    return b
save('expl.2.1', 'The dots make stripes', screen(25, 120, 240, 340, 10) + screen(280, 120, 240, 340, 300) + screen(535, 120, 240, 340, 2600) + big(145, 505, '10 dots', 28) + big(400, 505, 'a few hundred', 28) + big(655, 505, 'very many', 28), 'Each dot is one photon')
b = ''
for y, t, am in ((170, 'high meets high', 60), (400, 'high meets low', 0)):
    b += wave(40, y - 45, 190, 26, 2, BLUE) + wave(40, y + 45, 190, 26 if am else -26, 2, GREEN) + big(265, y + 8, '+', 40) + arrow(300, y, 360, y) + (wave(395, y, 190, 54, 2, RED) if am else line([(395, y), (585, y)], 7, f'stroke="{RED}"')) + big(690, y - 8, 'twice as big' if am else 'flat', 27) + big(690, y + 26, 'bright stripe' if am else 'dark stripe', 27) + big(135, y + 112, t, 26)
save('expl.2.2', 'What two waves do when they cross', b)
b = ''
for x, t, u in ((210, 'little balls would', 'make two heaps'), (590, 'light makes', 'many stripes')): b += big(x, 480, t, 27) + big(x, 514, u, 27)
b += rect(40, 110, 340, 320, NIGHT, 6) + rect(420, 110, 340, 320, NIGHT, 6) + rect(115, 125, 50, 290, '#ffd766', 0) + rect(255, 125, 50, 290, '#ffd766', 0) + ''.join(rect(446 + k * 62, 125, 32, 290, '#ffd766', 0) for k in range(5))
save('expl.2.3', 'What the screen shows with two slits', b)
# ---------- 3 matter ----------
b = rect(40, 255, 120, 80, GREY, 8) + big(100, 372, 'shoots', 25) + big(100, 400, 'electrons', 25) + ''.join(circ(190 + 40 * k, 295, 9, BLUE) for k in range(4)) + rect(350, 200, 22, 190, '#e6c34a', 2) + big(361, 430, 'very thin metal', 25) + arrow(385, 295, 460, 295) + rect(490, 130, 270, 320, NIGHT, 8)
for r, n in ((45, 60), (85, 130), (122, 170)): b += ''.join(dot(round(625 + (r + R.gauss(0, 4)) * math.cos(a), 1), round(290 + (r + R.gauss(0, 4)) * math.sin(a), 1), 3, '#ffd766') for a in [R.uniform(0, 6.283) for _ in range(n)])
save('expl.3.0', 'Electrons make a wave pattern too', b + big(625, 490, 'rings of dots on the screen', 25), 'The gaps between the metal atoms do the work of slits')
b = ''
for x, r, n, y1, t in ((120, 8, 'electrons', '1927', 1), (300, 16, 'atoms', '1930', 2), (462, 38, 'molecules of', '2019', 3), (675, 62, 'sodium clumps of', '2026', 4)):
    b += big(x, 130, y1, 30) + (circ(x, 270, r, BLUE) if t < 3 else ''.join(circ(round(x + r * .78 * math.sqrt(k / (60 if t == 4 else 24)) * 1.1 * math.cos(k * 2.4), 1), round(270 + r * .78 * math.sqrt(k / (60 if t == 4 else 24)) * 1.1 * math.sin(k * 2.4), 1), 7, '#8fb0dd') for k in range(60 if t == 4 else 24))) + big(x, 395, n, 24) + (big(x, 426, '2,000 atoms' if t == 3 else '7,000 atoms', 24) if t > 2 else '')
save('expl.3.1', 'Bigger and bigger, and still a wave', b, 'Not to scale')
# ---------- 4 polarising ----------
b = ''
for x, d, t in ((150, 0, 'up and down'), (400, 90, 'side to side'), (650, 45, 'at a slant')): b += photon(x, 260, d, 16, 105) + big(x, 440, t, 28)
save('expl.4.0', 'Ways in which light can shake', b, 'The light is coming straight towards you')
b = ''.join(photon(x, y, d, 9, 30) for x, y, d in ((90, 180, 0), (190, 230, 60), (90, 290, 90), (190, 340, 20), (90, 400, 135))) + arrow(235, 290, 300, 290) + lens(400, 290, 92, 0) + arrow(500, 290, 565, 290) + ''.join(photon(x, y, 0, 9, 30) for x, y in ((620, 230), (700, 290), (620, 350))) + big(140, 480, 'every direction', 26) + big(400, 430, 'polarising lens', 26) + big(400, 462, 'turned upright', 26) + big(665, 480, 'only up and down', 26)
save('expl.4.1', 'What a polarising lens does', b, 'The stripes show which direction gets through')
b = ''
for x, d, f, t, u in ((140, 0, '#fff3b0', 'same way', 'light gets through'), (400, 45, '#c9b76a', 'turned 45 degrees', 'half gets through'), (660, 90, '#20222c', 'quarter turn', 'dark')):
    b += big(x, 110, t, 26) + lens(x - 36, 205, 52, 0) + lens(x + 36, 205, 52, d) + arrow(x, 275, x, 325) + circ(x, 395, 52, f) + big(x, 490, u, 25)
save('expl.4.2', 'Two lenses, one behind the other', b, 'The circle below is what you see through both')
# ---------- 5 chance ----------
b = photon(90, 290, 0, 14, 50) + big(110, 395, 'shakes upright', 26) + arrow(150, 290, 235, 290) + lens(330, 290, 80, 45) + big(330, 420, 'lens at 45 degrees', 26) + arrow(425, 255, 540, 190, 5, GREEN) + arrow(425, 325, 540, 390, 5, RED) + tick(580, 180, 18) + cross(580, 400, 15) + big(690, 170, 'it passes', 28) + big(690, 204, '1 in 2', 28) + big(690, 392, "it's stopped", 28) + big(690, 426, '1 in 2', 28)
save('expl.5.0', 'One photon, two things can happen', b, 'Nobody can say which one it will be')
b = ''
for y, n, lo, hi, t in ((170, '10', .2, .8, '3 or 7 or 5...'), (290, '1,000', .45, .55, 'near 500'), (410, '10 lakh', .492, .508, 'very near 5 lakh')):
    b += big(110, y + 10, n, 30) + rect(210, y - 24, 340, 48, WHITE, 4) + rect(210 + 340 * lo, y - 24, 340 * (hi - lo), 48, AMB, 0) + big(670, y + 10, t, 25)
b += dashed([(380, 115), (380, 450)], RED, 4) + big(380, 485, 'half of them', 26, RED) + big(110, 115, 'photons sent', 25) + big(670, 115, 'how many pass', 25)
save('expl.5.1', 'The more you send, the nearer to half', b, 'Yellow: where the number that pass usually falls')
# ---------- 6 superposition ----------
b = pan(25, 95, 365, 410) + pan(410, 95, 365, 410) + big(207, 135, 'If it were a secret', 27) + big(207, 168, 'upright or sideways', 27) + big(592, 135, 'What really', 27) + big(592, 168, 'happens', 27)
for k in range(4): b += photon(75, 225 + 62 * k, 0 if k % 2 == 0 else 90, 8, 24) + photon(460, 225 + 62 * k, 45, 8, 24) + tick(675, 225 + 62 * k, 13)
b += ''.join((tick if k in (0, 3) else cross)(300, 225 + 62 * k, 13) for k in range(4)) + lens(185, 318, 58, 45) + lens(570, 318, 58, 45) + big(207, 485, 'half get through', 26, RED) + big(592, 485, 'all get through', 26, GREEN)
save('expl.6.0', 'Lens at 45 degrees', b, 'So it was not one or the other in secret')
def parts(cx, cy, L, d):
    ux, uy = L * math.sin(math.radians(d)), L * math.cos(math.radians(d))
    return dashed([(cx, cy - uy), (cx + ux, cy - uy), (cx + ux, cy)], '#8a93a6') + arrow(cx, cy, cx, cy - uy, 6, BLUE) + arrow(cx, cy, cx + ux, cy, 6, GREEN) + arrow(cx, cy, cx + ux, cy - uy, 8, RED) + circ(cx, cy, 11, AMB)
save('expl.6.1', 'Upright and sideways, together', parts(110, 380, 230, 45) + parts(530, 380, 230, 25) + big(200, 425, 'equal parts', 28) + big(200, 460, 'upright lens: 50 in 100 pass', 24) + big(600, 425, 'more upright', 28) + big(600, 460, 'upright lens: 82 in 100 pass', 24) + big(60, 190, '', 20) + big(110, 200, 'upright', 25, BLUE) + big(345, 388, 'sideways', 25, GREEN), 'Red arrow: how the photon shakes')
# ---------- 7 measurement ----------
b = photon(85, 200, 45, 12, 42) + big(95, 285, 'two results', 25) + big(95, 315, 'together', 25) + arrow(145, 200, 205, 200) + lens(275, 200, 56, 0) + arrow(345, 200, 410, 200) + rect(425, 150, 130, 100, GREY, 10) + circ(490, 200, 26, AMB) + big(490, 285, 'detector', 26) + arrow(570, 200, 630, 200) + big(710, 192, 'click or', 27) + big(710, 226, 'no click', 27) + big(710, 285, 'one result', 25)
b += path('M150,360 Q150,400 220,400 H580 Q650,400 650,360', w=5, col=RED) + big(400, 455, 'Where in here did two become one,', 29, RED) + big(400, 492, 'and what made it happen?', 29, RED)
save('expl.7.0', 'The measurement problem', b)
# ---------- 8 entangled ----------
b = rect(30, 262, 130, 56, RED, 8) + big(95, 300, 'laser', 27, WHITE) + line([(160, 290), (300, 290)], 9, 'stroke="#7b3fb0"') + poly([(300, 250), (385, 250), (385, 330), (300, 330)], PURPLE) + big(342, 372, 'crystal', 27) + arrow(395, 272, 690, 150) + arrow(395, 308, 690, 430) + photon(545, 210) + photon(545, 370) + big(620, 130, '', 20) + big(230, 240, 'one photon in', 26) + big(640, 290, 'two come out', 27)
save('expl.8.0', 'Making a linked pair', b, 'Each of the two has a part of the first one’s energy')
def lists(d1, d2, A, B, x1=170, x2=630):
    b = lens(x1, 165, 58, d1) + lens(x2, 165, 58, d2) + pan(x1 - 55, 245, 110, 250) + pan(x2 - 55, 245, 110, 250)
    for k in range(5):
        y = 275 + 48 * k; b += (tick if A[k] == 'Y' else cross)(x1, y) + (tick if B[k] == 'Y' else cross)(x2, y)
        if A[k] == B[k]: b += dashed([(x1 + 70, y), (x2 - 70, y)], GREEN, 4)
    return b
save('expl.8.1', 'Both lenses turned the same way', lists(0, 0, 'YNNYN', 'YNNYN') + big(400, 150, 'tick: it passed', 27) + big(400, 184, 'cross: it was stopped', 27), 'Each list is luck, and the two lists are the same')
save('expl.8.2', 'Turn both to a slant, and they still agree', lists(45, 45, 'NNYNY', 'NNYNY') + big(400, 150, 'new pairs,', 27) + big(400, 184, 'both at 45 degrees', 26), 'It works for any slant, if both have the same one')
# ---------- 9 chappals ----------
def chappal(x, y, m=1): # seen from above; m=1 is the left one, with the big toe on its right side
    b = path('M14,-66 Q36,-64 36,-34 Q34,-4 22,20 Q24,62 0,64 Q-24,62 -22,26 Q-40,-8 -34,-30 Q-22,-58 14,-66 z', '#9a5b33') + line([(13, -42), (-28, 0)], 7) + line([(13, -42), (25, 4)], 7)
    return f'<g transform="translate({x} {y}) scale({m} 1)">{b}</g>'
b = ''
for x, t, m, s in ((190, 'Kochi', 1, 'left'), (610, 'Guwahati', -1, 'right')): b += rect(x - 110, 170, 220, 190, '#d9b07a', 6) + rect(x - 75, 185, 150, 160, '#f6e7cf', 4) + chappal(x, 265, m) + big(x, 145, t, 30) + big(x, 400, s, 29)
save('expl.9.0', 'One pair, two boxes', b + big(400, 480, 'See the left one, and you know the other is the right one.', 27), 'It was settled when the boxes were packed')
def note(x, y): return pan(x - 105, y, 210, 190, '#fffbe2') + big(x, y + 38, 'my answers', 25) + ''.join(lens(x - 62, y + 74 + 44 * k, 17, d) + (tick if v else cross)(x + 20, y + 74 + 44 * k, 11) for k, (d, v) in enumerate(((0, 1), (45, 0), (90, 0))))
save('expl.9.1', 'What Einstein thought', photon(190, 165, None, 24) + photon(610, 165, None, 24) + note(190, 220) + note(610, 220) + big(400, 260, 'both carry', 28) + big(400, 295, 'the same list,', 28) + big(400, 330, 'made at', 28) + big(400, 365, 'the start', 28) + big(400, 480, 'tick: I’ll pass this lens.   cross: it will stop me.', 26), 'We can’t see such a list. Is it there?')
# ---------- 10 Bell ----------
T4 = [['coin 1', 'coin 2', 'to win, say'], ['H', 'H', 'different words'], ['H', 'T', 'the same word'], ['T', 'H', 'the same word'], ['T', 'T', 'the same word']]
save('expl.10.1', 'The rules of the game', table(95, 110, (150, 150, 310), 74, T4, 30), 'H is heads and T is tails')
b = table(40, 105, (100, 100, 140, 140, 150, 90), 62, [['coin 1', 'coin 2', 'player 1', 'player 2', 'need', 'win?'], ['T', 'T', 'red', 'red', 'same', 'Y'], ['H', 'T', 'red', 'red', 'same', 'Y'], ['T', 'H', 'red', 'red', 'same', 'Y'], ['H', 'H', 'red', 'red', 'different', 'N']], 24)
save('expl.10.2', 'Three go right, and the fourth goes wrong', b + big(400, 465, 'The first three rows make every word the same.', 27) + big(400, 503, 'The last row needs them to be different.', 27), 'So no plan wins all four')
# ---------- 11 photons play ----------
b = ''
for k, (d, v, t) in enumerate(((0, 100, '0'), (22.5, 85, '22½'), (45, 50, '45'), (67.5, 15, '67½'), (90, 0, '90'))):
    x = 100 + 150 * k; b += lens(x - 28, 150, 34, 0) + lens(x + 28, 150, 34, d) + big(x, 222, t + '°', 27) + rect(x - 32, 490 - 2.1 * v, 64, max(2.1 * v, 3), AMB, 2) + big(x, 480 - 2.1 * v, str(v), 28)
save('expl.11.0', 'How often do the two photons agree?', b + line([(40, 490), (760, 490)], 5) + big(400, 530, 'out of 100 pairs', 27), 'Above each bar: how far apart the two lenses are turned')
b = ''
for k, (c1, c2, a, c, df, w) in enumerate((('T', 'T', 0, 22.5, '22½°', 'same'), ('T', 'H', 0, -22.5, '22½°', 'same'), ('H', 'T', 45, 22.5, '22½°', 'same'), ('H', 'H', 45, -22.5, '67½°', 'different'))):
    y = 155 + 92 * k; b += coin(70, y, c1, 25, 27) + lens(150, y, 36, a) + coin(260, y, c2, 25, 27) + lens(340, y, 36, c) + big(470, y + 10, df + ' apart', 27) + big(670, y - 4, w, 26) + big(670, y + 26, '85 in 100', 26, GREEN)
save('expl.11.1', 'How the players turn their lenses', b + big(110, 102, 'player 1', 25) + big(300, 102, 'player 2', 25) + big(670, 102, 'what they get', 25), 'Each row is one pair of coins, and each row wins 85 in 100')
b = ''
for y, t, v, c in ((170, 'any plan', 75, GREY), (300, 'photon pairs', 85, AMB)): b += big(140, y + 10, t, 29) + rect(260, y - 36, 4.6 * v, 72, c, 4) + big(260 + 4.6 * v + (-40 if v == 75 else 40), y + 11, str(v), 32)
save('expl.11.2', 'Wins out of 100', b + dashed([(605, 110), (605, 390)], RED, 5) + big(560, 430, 'no hidden list can', 26, RED) + big(560, 462, 'get past this line', 26, RED))
# ---------- 12 experiments ----------
b = line([(60, 300), (740, 300)], 6)
for k, (yr, a, c) in enumerate((('1972', 'California:', 'the first test'), ('1982', 'France: lenses', 'changed in flight'), ('1998', 'Austria: 400 m,', 'set at random'), ('2015', 'Delft: 1.3 km,', 'main gaps closed'))):
    x = 110 + 193 * k; u = k % 2; b += circ(x, 300, 15, AMB) + big(x, 262 if u else 350, yr, 32) + big(x, 190 if u else 395, a, 24) + big(x, 220 if u else 425, c, 24)
save('expl.12.0', 'Each test closed a gap in the one before', b + big(400, 510, 'Every time, real pairs went past the limit.', 29), '2022: Nobel Prize for Clauser, Aspect and Zeilinger')
# ---------- 13 no message ----------
b = pan(25, 95, 365, 420) + pan(410, 95, 365, 420)
for x0, d, B, t in ((25, 0, 'YNNYN', 'lens upright'), (410, 90, 'NYNNY', 'lens turned')):
    b += big(x0 + 95, 135, 'Tenzin', 27) + big(x0 + 275, 135, 'Fathima', 27) + lens(x0 + 95, 205, 42, d) + big(x0 + 95, 285, t, 24) + ''.join((tick if v == 'Y' else cross)(x0 + 275, 185 + 46 * k) for k, v in enumerate(B)) + big(x0 + 182, 450, 'her list: just luck', 27)
    b += big(x0 + 182, 487, 'half pass, half don’t', 25)
save('expl.13.0', 'Can she tell what he did?', b, 'No. Both lists look like coin tosses to her')
b = pan(70, 130, 150, 300) + pan(580, 130, 150, 300) + ''.join((tick if v == 'Y' else cross)(x, 165 + 46 * k) for x in (145, 655) for k, v in enumerate('YNNYNY')) + path('M235,280 Q400,200 565,280', w=6, col=BLUE) + line([(545, 258), (566, 281), (537, 288)], 6, f'stroke="{BLUE}"') + big(400, 195, 'phone call', 29, BLUE) + big(400, 330, 'light speed', 26) + big(400, 362, 'or slower', 26) + big(145, 470, 'Tenzin', 27) + big(655, 470, 'Fathima', 27)
save('expl.13.1', 'The match shows when the lists meet', b, 'And for that somebody has to send a list')
# ---------- 14 four pictures ----------
def two(x, y, mid=''): return photon(x - 95, y, None, 13) + photon(x + 95, y, None, 13) + mid
b = ''
for k, nm in enumerate(('Copenhagen', 'pilot wave', 'many worlds', 'relational')):
    x, y = 210 + 380 * (k % 2), 95 + 218 * (k // 2); b += pan(x - 180, y, 360, 205) + big(x, y + 38, nm, 28)
    if k == 0: b += two(x, y + 100, f'<ellipse cx="{x}" cy="{y+100}" rx="140" ry="32" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8"/>') + big(x, y + 170, 'one thing until the test', 24)
    if k == 1: b += wave(x - 95, y + 100, 190, 20, 4, BLUE, 5) + two(x, y + 100) + big(x, y + 170, 'a real wave joins them', 24)
    if k == 2: b += line([(x - 130, y + 100), (x - 50, y + 100), (x + 20, y + 70)], 5) + line([(x - 50, y + 100), (x + 20, y + 130)], 5) + tick(x + 50, y + 68) + tick(x + 90, y + 68) + cross(x + 50, y + 130) + cross(x + 90, y + 130) + big(x, y + 177, 'both happen, in two branches', 23)
    if k == 3: b += photon(x - 95, y + 100, None, 13) + arrow(x - 75, y + 100, x - 15, y + 100) + rect(x, y + 72, 62, 56, GREY, 8) + tick(x + 31, y + 100) + big(x + 120, y + 110, '?', 40) + big(x, y + 170, 'true for those who met', 24)
save('expl.14.0', 'Four pictures of the same pair', b, 'All four give the same numbers')
# ---------- 15 claims ----------
b = rect(175, 200, 120, 200, '#8fd0dd', 14) + rect(212, 165, 46, 38, BLUE, 5) + rect(175, 260, 120, 62, WHITE, 0) + big(235, 299, 'quantum', 24) + path('M520,200 h110 l-14,200 h-82 z', '#d8eefa') + big(235, 130, 'costly bottle', 27) + big(575, 130, 'from the tap', 27) + line([(80, 402), (720, 402)], 8) + big(235, 450, 'boils at 100 °C', 27) + big(575, 450, 'boils at 100 °C', 27) + big(235, 488, 'water molecules', 27) + big(575, 488, 'water molecules', 27)
save('expl.15.0', 'What is different inside?', b, 'No measurement can tell the two waters apart')
b = ''
for x, t in ((145, 'a detector'), (400, 'a photo film'), (655, 'a speck of dust')): b += pan(x - 115, 130, 230, 300) + big(x, 400, t, 27)
b += rect(95, 200, 100, 90, GREY, 10) + circ(145, 245, 24, AMB) + rect(340, 185, 120, 130, NIGHT, 4) + ''.join(dot(x, y, 6, '#ffd766') for x, y in ((365, 215), (420, 240), (385, 285), (440, 295))) + circ(655, 245, 24, '#a98d6a') + ''.join(arrow(*map(round, pol(655, 245, 78, d)), *map(round, pol(655, 245, 34, d)), 4, BLUE) for d in (20, 95, 160, 235, 300))
save('expl.15.1', 'These are all observers in physics', b + big(400, 490, 'Each one keeps a trace of what happened.', 28), 'Nobody has to be looking')
# ---------- 16 old books ----------
b = ''
for k, (t, u) in enumerate((('In a way,', 'it is.'), ('In a way,', 'it is not.'), ('In a way, it can’t', 'be put in words.'))): x = 145 + 255 * k; b += pan(x - 120, 120, 240, 130, '#fffbe2') + big(x, 175, t, 25) + big(x, 212, u, 25)
b += big(400, 300, 'syadvada, a Jain teaching', 28, TEAL) + pan(120, 345, 250, 110) + pan(430, 345, 250, 110) + wave(155, 400, 180, 26, 3, BLUE) + ''.join(dot(465 + 30 * k, 385 + 28 * (k % 2), 8, RED) for k in range(7)) + big(400, 500, 'light as a wave, and light as packets: Bohr', 28, TEAL)
save('expl.16.0', 'Alike, but not the same thing', b, 'A likeness in thinking doesn’t prove anything about light')
# ---------- 17 decoherence ----------
b = rect(30, 130, 340, 260, NIGHT, 12) + photon(200, 260, None, 15) + big(200, 430, 'a photon in an empty', 26) + big(200, 462, 'tube meets nobody', 26) + circ(600, 260, 58, '#b3261e') + line([(552, 240), (648, 240)], 4, 'stroke="#ffffff"')
for d in range(0, 360, 24): r = 112 + 14 * (d % 3 == 0) + 9 * (d // 24 % 2); b += arrow(*map(round, pol(600, 260, r + 26, d)), *map(round, pol(600, 260, 72, d)), 3, BLUE)
save('expl.17.0', 'Left alone, or hit all the time', b + big(600, 455, 'air and light hit the ball', 26) + big(600, 487, 'all over, all the time', 26))
# ---------- 18 machines ----------
def drop(x, y, h, col, nm, r): return line([(x - 90, y), (x + 90, y)], 6) + line([(x - 90, y + h), (x + 90, y + h)], 6) + circ(x - 40, y - 15, 13, BLUE) + arrow(x - 40, y + 4, x - 40, y + h - 22, 5) + circ(x - 40, y + h - 15, 13, '#a9c4e8') + arrow(x + 5, y + h / 2, x + 75, y + h / 2, 5, col) + circ(x + 100, y + h / 2, r, col) + big(x, 470, nm, 28)
save('expl.18.0', 'An electron drops, and a photon comes out', drop(200, 250, 110, '#e0342b', 'small drop: red', 13) + drop(570, 180, 220, '#2f6fb5', 'big drop: blue', 20) + big(400, 120, 'the lines are two energy levels in the LED', 26), 'Blue dot: an electron')
b = ''
for y, t, l in ((190, 'bulb', 0), (400, 'laser', 1)):
    b += rect(40, y - 40, 130, 80, GREY, 8) + big(105, y + 10, t, 28)
    for k in range(9): c = '#e0342b' if l else ['#e0342b', '#e8a317', '#3f8f4f', '#2f6fb5', '#7b3fb0'][k * 3 % 5]; b += (circ(240 + 58 * k, y, 14, c) if l else circ(230 + 58 * k, y + [0, -48, 32, 55, -25, 40, -60, 12, 62][k], 14, c))
save('expl.18.1', 'Photons from a bulb and from a laser', b + big(440, 300, 'many colours, in every direction', 27) + big(440, 470, 'all of the same kind, all going one way', 27))
# ---------- 19 keys ----------
b = big(140, 150, 'sender', 28) + big(660, 150, 'receiver', 28) + rect(75, 180, 130, 90, GREY, 8) + rect(595, 180, 130, 90, GREY, 8) + ''.join(photon(250 + 45 * k, 225) for k in range(3)) + ''.join(photon(490 + 45 * k, 225) for k in range(2)) + circ(415, 225, 40, '#f4b8ad') + big(415, 237, '?', 36) + big(415, 150, 'a listener', 28, RED) + big(140, 330, '1 0 1 1 0 1', 30) + big(660, 330, '1 1 1 0 0 1', 30) + line([(415, 275), (415, 400)], 5, f'stroke="{RED}"') + big(400, 440, 'To listen, you have to test the photons,', 28) + big(400, 478, 'and that changes some of them.', 28)
save('expl.19.0', 'A secret key made of photons', b, 'The two lists stop matching, so the listener is found out')
b = pan(40, 110, 340, 390) + pan(420, 110, 340, 390) + big(210, 160, 'a bit', 31) + big(590, 160, 'a qubit', 31) + rect(95, 240, 100, 100, WHITE, 8) + big(145, 305, '0', 42) + rect(225, 240, 100, 100, AMB, 8) + big(275, 305, '1', 42) + big(210, 420, 'either 0 or 1', 27) + big(600, 420, '0 and 1 together,', 27) + big(600, 454, 'until it’s measured', 27) + parts(520, 350, 150, 45) + big(520, 195, '0', 27, BLUE) + big(665, 360, '1', 27, GREEN)
save('expl.19.1', 'The working part of a quantum computer', b)
# ---------- 20 tunnelling ----------
b = ''
for x0, t, u, q in ((25, 'a ball', 'too slow, so it rolls back', 0), (410, 'a tiny nucleus', 'sometimes it’s on the far side', 1)):
    b += pan(x0, 100, 365, 400) + big(x0 + 182, 145, t, 29) + path(f'M{x0+20},400 h90 Q{x0+182},120 {x0+255},400 h90 v40 h-325 z', '#b99a68') + big(x0 + 182, 478, u, 24)
    b += circ(x0 + 62, 380, 18, BLUE) + (path(f'M{x0+85},365 q35,-60 20,-80 ', w=5, col=RED) + line([(x0 + 88, 300), (x0 + 106, 284), (x0 + 114, 308)], 5, f'stroke="{RED}"') if not q else dashed([(x0 + 85, 380), (x0 + 275, 380)], WHITE, 5) + circ(x0 + 303, 380, 18, '#a9c4e8'))
save('expl.20.0', 'Tunnelling', b, 'The hill stands for the energy it would need')
# ---------- 21 robin ----------
b = ''
for x, n, t, u in ((145, 1, 'Light enters', 'the robin’s eye.'), (400, 2, 'It makes a linked', 'pair of electrons.'), (655, 3, 'The Earth’s magnet', 'acts on the pair.')): b += pan(x - 122, 120, 244, 340) + big(x, 400, t, 23) + big(x, 430, u, 23) + big(x, 160, str(n), 30, TEAL)
b += circ(165, 270, 55, '#3a2a1c') + circ(150, 255, 13, WHITE) + arrow(50, 205, 108, 240, 6, AMB) + circ(345, 270, 20, BLUE) + circ(455, 270, 20, BLUE) + wave(367, 270, 66, 10, 3, RED, 4) + arrow(345, 246, 345, 205, 5) + arrow(455, 294, 455, 335, 5) + circ(655, 270, 62, '#8fc3e8') + ''.join(path(f'M655,208 Q{655+s*a},270 655,332', w=4, col=RED) for s in (1, -1) for a in (100, 190)) + big(655, 200, 'N', 22)
save('expl.21.1', 'The compass idea, step by step', b, 'The whole chain hasn’t been followed in a living bird')
# ---------- 22 antimatter ----------
b = circ(200, 250, 70, '#a9c4e8') + big(200, 272, '−', 62) + circ(600, 250, 70, '#f4b8ad') + big(600, 272, '+', 62) + dashed([(400, 120), (400, 380)], '#8a93a6', 5) + big(200, 365, 'electron', 30) + big(600, 365, 'positron', 30) + big(400, 440, 'They weigh the same, and their charges are opposite.', 27)
save('expl.22.0', 'An electron and its twin', b)
b = circ(150, 270, 34, '#a9c4e8') + big(150, 283, '−', 36) + arrow(195, 270, 250, 270) + circ(360, 270, 34, '#f4b8ad') + big(360, 283, '+', 36) + arrow(315, 270, 262, 270) + arrow(420, 270, 500, 270, 7) + arrow(640, 250, 640, 140, 6, AMB) + arrow(640, 290, 640, 400, 6, AMB) + photon(640, 270, None, 20) + big(255, 370, 'they meet', 28) + big(640, 450, 'two photons fly apart', 28)
save('expl.22.1', 'When the twins meet', b, 'Both are gone, and their energy leaves as light')
# ---------- 23 strings ----------
b = ''
for y, n, t in ((170, 1, 'one way'), (290, 2, 'another way'), (410, 3, 'a third way')): b += wave(90, y, 380, 36, n / 2, '#9a5b33', 6) + line([(90, y), (470, y)], 2) + circ(90, y, 8, GREY) + circ(470, y, 8, GREY) + big(640, y - 6, t, 26) + big(640, y + 26, f'particle {n}?', 26)
save('expl.23.0', 'One string, shaking in different ways', b, 'This is an idea. No experiment has tested it')
# ---------- 24 best tested ----------
b = rect(60, 180, 680, 60, '#f0cf66', 4) + ''.join(line([(60 + 34 * k, 180), (60 + 34 * k, 205 if k % 5 else 218)], 3) for k in range(1, 20)) + big(130, 285, 'Kanyakumari', 25) + big(670, 285, 'Srinagar', 25) + line([(740, 180), (740, 130)], 4, f'stroke="{RED}"') + big(590, 125, 'wrong by less than a hair', 26, RED)
save('expl.24.0', 'How well it works, and what we don’t know', b + ''.join(pan(x - 115, 350, 230, 130) + big(x, 395, t, 24) + big(x, 455, '?', 46, RED) for x, t in ((145, 'what is a particle'), (400, 'what is the wave'), (655, 'what is measuring'))), 'If India were the number, this is how small the mistake is')

# ---------- experiment e1 ----------
def back(extra=''): return child(300, 200, '#e58a3c', False, -1) + child(500, 200, '#5a9bd4', True, 1) + extra
save('setup.e1.0', 'Sit back to back', back(coin(130, 250, 'H') + coin(670, 250, 'T') + big(130, 325, 'my coin', 26) + big(670, 325, 'my coin', 26) + word(160, 420, 'red', 120, 54, 30) + word(640, 420, 'red', 120, 54, 30)) + big(400, 420, 'on three, one word each', 27), 'Look only at your own coin')
save('setup.e1.1', 'The four plans', table(70, 120, (160, 250, 250), 76, [['plan', 'heads: say', 'tails: say'], ['1', 'red', 'red'], ['2', 'red', 'blue'], ['3', 'blue', 'red'], ['4', 'blue', 'blue']], 30), 'A plan tells you your word for each side of the coin')
def tally(n): return [['round', 'my coin', 'other coin', 'words', 'win?'], ['1', 'H', 'T', 'red, red', 'Y']][:n] + [[str(k), '', '', '', ''] for k in range(n, 9)]
save('setup.e1.2', 'The sheet for 8 rounds', table(60, 92, (100, 130, 160, 180, 110), 50, tally(2), 24), 'Round 1 is filled in to show you how')
save('setup.e1.3', 'A new pair of plans', pan(70, 120, 300, 130) + pan(430, 120, 300, 130) + big(220, 165, 'player 1', 28) + big(580, 165, 'player 2', 28) + big(220, 215, 'plan ?', 34, RED) + big(580, 215, 'plan ?', 34, RED) + big(400, 320, 'Choose two that you haven’t tried together.', 28) + coin(300, 400, 'H') + coin(400, 400, 'T') + big(560, 410, '8 rounds again', 28) + big(400, 490, 'The coins and the rules stay the same.', 28))
g = [['', 'plan 1', 'plan 2', 'plan 3', 'plan 4'], ['plan 1', '3', '', '', ''], ['plan 2', '', '', '', ''], ['plan 3', '', '', '', ''], ['plan 4', '', '', '', '']]
b = table(30, 105, (100, 100, 120, 90), 52, [['coins', 'words', 'need', 'win?'], ['H H', 'red, red', 'different', 'N'], ['H T', 'red, red', 'same', 'Y'], ['T H', 'red, red', 'same', 'Y'], ['T T', 'red, red', 'same', 'Y']], 21) + big(600, 190, 'Both use plan 1,', 27) + big(600, 226, 'so 3 wins out of 4.', 27) + big(600, 262, 'Write 3 in the first box.', 27) + table(140, 380, (104,) * 5, 32, g, 21)
save('setup.e1.4', 'How to fill the first box', b)
b = ''
for k, (c1, c2, t) in enumerate((('T', 'T', 'your tails word = their tails word'), ('H', 'T', 'your heads word = their tails word'), ('T', 'H', 'your tails word = their heads word'))): b += coin(75, 140 + 78 * k, c1, 26, 28) + coin(140, 140 + 78 * k, c2, 26, 28) + big(470, 150 + 78 * k, t, 27)
save('setup.e1.5', 'Why is there no 4?', b + big(400, 385, 'So all four words are the same.', 30) + coin(75, 455, 'H', 26, 28) + coin(140, 455, 'H', 26, 28) + big(470, 465, 'but this one needs them different', 27, RED), 'All four rules can’t be kept together')
# ---------- a1 ----------
def ramp(x, y): return poly([(x, y), (x + 270, y), (x + 270, y - 180)], '#a9cfa6')
def books(x, y): return ''.join(rect(x + 62 * k, y - 45 * (k + 1), 270 - 62 * k, 45, c, 4) for k, c in enumerate(('#d98c6a', '#7fa8d6', '#e2c15a', '#a58bc9')))
def eraser(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">{rect(-22, -24, 44, 24, "#f2a7b5", 4)}</g>'
save('setup.a1.0', 'A ramp and a staircase', ramp(60, 440) + books(440, 440) + line([(30, 440), (770, 440)], 6) + big(195, 490, 'book with a cloth on it', 26) + big(590, 490, '4 books', 26), 'Make both about the same height')
save('setup.a1.1', 'Where does the eraser stay?', ramp(60, 440) + books(440, 440) + line([(30, 440), (770, 440)], 6) + eraser(150, 378, -33.7) + eraser(535, 395) + eraser(250, 311, -33.7) + big(195, 490, 'try 5 places', 26) + big(590, 490, 'try half-way between two steps', 24) + big(535, 275, '?', 52, RED) + arrow(535, 285, 535, 335, 5, RED))
save('setup.a1.2', 'Draw both, and mark the heights', pan(50, 95, 700, 420) + poly([(110, 440), (350, 440), (350, 250)], WHITE) + line([(440, 440), (440, 392), (500, 392), (500, 344), (560, 344), (560, 296), (620, 296), (620, 248), (690, 248), (690, 440), (440, 440)], 5) + dot(160, 392, 9, RED) + big(230, 490, 'ramp', 27) + big(570, 490, 'staircase', 27) + big(400, 160, 'Put a dot at every height where it stayed.', 28) + big(155, 335, 'like this', 25, RED))
# ---------- a2 ----------
save('setup.a2.0', 'Guess before you toss', pan(60, 110, 680, 380) + coin(160, 210, 'H', 44, 42) + big(470, 205, 'The next toss will be: ____', 29) + big(470, 250, 'heads or tails?', 26) + ''.join(coin(115 + 30 * k, 400, '', 20, 10) for k in range(4)) + big(480, 380, 'In 40 tosses, heads', 29) + big(480, 420, 'will come about ____ times.', 29))
save('setup.a2.1', 'Your table', table(50, 110, (200, 160, 170, 170), 72, [['tosses so far', 'heads in', 'heads', 'share'], ['', 'this round', 'so far', ''], ['10', '6', '6', '6 ÷ 10 = 0.6'], ['20', '', '', ''], ['30', '', '', ''], ['40', '', '', '']][:1] + [['10', '6', '6', '0.6'], ['20', '', '', ''], ['30', '', '', ''], ['40', '', '', '']], 25) + big(400, 510, 'share = heads so far ÷ tosses so far', 29), 'The first row is only an example')
b = line([(150, 110), (150, 470), (740, 470)], 5) + dashed([(150, 290), (740, 290)], RED, 4) + big(110, 120, '1', 27) + big(110, 300, '0.5', 27) + big(110, 480, '0', 27) + ''.join(big(150 + 135 * k, 510, str(10 * k), 27) for k in (1, 2, 3, 4)) + circ(285, 254, 11, AMB) + big(450, 548, 'tosses so far', 26) + big(590, 275, 'half of them heads', 25, RED) + big(400, 215, 'the 0.6 after 10 tosses', 25) + line([(300, 243), (330, 222)], 3)
save('setup.a2.2', 'Draw your shares', b)
# ---------- a3 ----------
def strip(x, y, w, n=()):
    b = ''.join(rect(x + w * k, y, w, 70, WHITE, 0) + big(x + w * k + w / 2, y + 100, str(k + 1), 25) for k in range(9))
    for k, c in enumerate(n): b += ''.join(dot(x + w * k + 12 + 13 * (j % 5), y + 12 + 12 * (j // 5), 4.5, RED) for j in range(c))
    return b
save('setup.a3.0', '14 folded slips and 9 boxes', ''.join(rect(70 + 96 * (k % 7), 130 + 90 * (k // 7), 80, 62, '#fffbe2', 4) + line([(110 + 96 * (k % 7), 130 + 90 * (k // 7)), (110 + 96 * (k % 7), 192 + 90 * (k // 7))], 2) for k in range(14)) + strip(85, 350, 70), 'Only the grown-up knows what is on the slips')
save('setup.a3.1', 'Pick, mark, put back', path('M60,250 h210 q-10,120 -105,120 q-95,0 -105,-120 z', GREY) + rect(110, 218, 54, 36, '#fffbe2', 3) + rect(175, 212, 54, 36, '#fffbe2', 3) + arrow(285, 200, 355, 180) + rect(370, 140, 90, 70, '#fffbe2', 4) + big(415, 188, '5', 38) + arrow(475, 175, 545, 175) + big(655, 170, 'one dot', 28) + big(655, 204, 'in box 5', 28) + strip(85, 400, 70, (0, 0, 0, 0, 1, 0, 0, 0, 0)) + path('M415,225 Q400,300 290,300', w=5, col=BLUE) + line([(310, 285), (288, 300), (310, 314)], 5, f'stroke="{BLUE}"') + big(520, 305, 'then put the slip back', 27, BLUE))
save('setup.a3.2', 'Lay the three strips one below another', ''.join(strip(150, 95 + 145 * k, 66) + big(75, 140 + 145 * k, t, 26) for k, t in enumerate(('10 dots', '30 dots', '56 dots'))), 'Copy your dots and compare')
# ---------- a4 ----------
def cards(hl=-1): return ''.join(pan(28 + 190 * k, 110, 174, 150, '#fff0c2' if k == hl else WHITE) + big(115 + 190 * k, 195, n, 23) for k, n in enumerate(('Copenhagen', 'many worlds', 'pilot wave', 'relational')))
save('setup.a4.0', 'Four views and one result', cards() + ''.join(arrow(400, 375, 115 + 190 * k, 275) for k in range(4)) + pan(130, 380, 540, 120) + big(400, 427, 'Each list alone is luck. Together they', 26) + big(400, 463, 'agree more than any plan can.', 26))
save('setup.a4.1', 'Speak for one view', cards(1) + child(300, 330, '#e58a3c') + child(500, 330, '#5a9bd4', True, -1) + big(125, 380, 'What joins', 26) + big(125, 412, 'the two?', 26) + big(670, 380, 'I find it hard', 26) + big(670, 412, 'that...', 26), 'Say it as if you believed it')
save('setup.a4.2', 'What would settle it?', pan(70, 120, 660, 360) + big(400, 180, 'To choose between ______ and ______,', 28) + big(400, 235, 'an experiment would have to show that', 28) + line([(120, 310), (680, 310)], 3) + line([(120, 370), (680, 370)], 3) + big(400, 440, 'I would test ______ first.', 28))
# ---------- g1 ----------
def piles(y=120, n=None): return ''.join(pan(60 + 240 * k, y, 200, 130, c) + big(160 + 240 * k, y + 50, l, 36) + big(160 + 240 * k, y + 95, t, 24) for k, (l, t, c) in enumerate((('A', 'measured', '#d5ecd2'), ('B', 'still argued', '#fff0c2'), ('C', 'not supported', '#f9d5cd'))))
save('setup.g1.0', 'Three piles and one stack', piles() + ''.join(rect(330 + 5 * k, 340 - 5 * k, 130, 150, '#7fa8d6', 8) for k in range(5)) + big(610, 420, '24 claim cards,', 27) + big(610, 454, 'face down', 27))
save('setup.g1.1', 'Read, choose, say why', piles(330) + pan(150, 110, 500, 150, '#fffbe2') + big(400, 165, 'A beam of green light gives its', 27) + big(400, 205, 'energy in whole packets.', 27) + big(400, 510, 'Which pile, and why?', 30, RED), 'The player on your left reads the back')
save('setup.g1.2', 'Talk about the tricky ones', child(180, 190, '#e58a3c') + child(620, 190, '#5a9bd4', True, -1) + ''.join(rect(340 + 8 * k, 200 - 6 * k, 110, 130, '#fffbe2', 8) for k in range(3)) + big(405, 375, 'tricky pile', 27) + big(400, 450, 'Pick one card. Could it go on another pile?', 28) + big(400, 490, 'What would change your mind?', 28))
# ---------- p1 ----------
def page(n): return table(40, 100, (230, 170, 120, 200), 64, [['claim', 'where', 'pile', 'my question']] + [[c if k < n else '' for c in r] for k, r in enumerate((('water heals', 'shop', 'C', 'who tested it?'), ('chip in a phone', 'advert', '', ''), ('', '', '', ''), ('', '', '', ''), ('', '', '', '')))], 24)
save('setup.p1.0', 'Your claim file', page(0), 'Five rows, one for each claim')
save('setup.p1.1', 'Write down two claims', rect(55, 190, 120, 200, '#8fd0dd', 14) + rect(92, 155, 46, 38, BLUE, 5) + big(115, 300, 'quantum', 24) + rect(240, 150, 150, 250, NIGHT, 14) + rect(252, 172, 126, 190, WHITE, 4) + big(315, 235, 'quantum', 23) + big(315, 268, 'healing!', 23) + arrow(410, 280, 480, 280) + pan(500, 140, 250, 290) + ''.join(line([(530, 200 + 50 * k), (720, 200 + 50 * k)], 3) for k in range(4)) + big(115, 440, 'a label', 26) + big(315, 440, 'a message', 26) + big(625, 470, 'copy every word', 26), 'Also write where you found it')
save('setup.p1.2', 'Ask the three questions', ''.join(pan(90, 110 + 130 * k, 620, 105) + circ(145, 162 + 130 * k, 26, AMB) + big(145, 172 + 130 * k, str(k + 1), 28) + big(430, 172 + 130 * k, t, 28) for k, t in enumerate(('Is there an experiment?', 'Do physicists agree on it?', 'Could it be checked by others?'))))
save('setup.p1.3', 'Two more, or the spare ones', pan(70, 120, 660, 150, '#fffbe2') + big(400, 180, 'A quantum bracelet', 29) + big(400, 222, 'balances your energy.', 29) + pan(70, 310, 660, 150, '#fffbe2') + big(400, 370, 'Quantum physics proves that', 29) + big(400, 412, 'your thoughts make the world.', 29), 'Use these only if you found none')
save('setup.p1.4', 'Sort the five claims', piles(120) + ''.join(rect(x, 300 + 62 * j, 170, 50, '#fffbe2', 5) + big(x + 85, 334 + 62 * j, 'claim', 25) for x, n in ((75, 1), (315, 1), (555, 3)) for j in range(n)), 'Yours may fall in other piles')
# ---------- ch1 ----------
def bits(x, y, rows, s=40): return ''.join(rect(x + s * k, y + 56 * j, s, 44, WHITE, 0) + (big(x + s * k + s / 2, y + 56 * j + 32, r[k], 25) if k < len(r) else '') for j, r in enumerate(rows) for k in range(16))
save('setup.ch1.0', 'First row: toss a coin', coin(140, 180, 'H', 42, 40) + big(300, 190, 'write 1', 30) + coin(480, 180, 'T', 42, 40) + big(640, 190, 'write 0', 30) + bits(80, 280, ('10', '', '', '')), '16 tosses fill one row')
save('setup.ch1.1', 'Two ways of your own', ''.join(pan(90 + 230 * k, 110, 160, 130, '#fff0c2') + big(170 + 230 * k, 195, '?', 60) + big(170 + 230 * k, 272, n, 26) for k, n in enumerate(('row 2', 'row 3', 'row 4: the best'))) + bits(80, 300, ('1001110100101101', '', '', '')), 'What can’t you predict? Turn it into 0 or 1')
save('setup.ch1.2', 'Test your list', bits(80, 130, ('1001110100101101',)) + f'<rect x="197" y="122" width="126" height="60" rx="14" fill="none" stroke="{RED}" stroke-width="6"/>' + big(260, 225, 'longest run: 3', 27, RED) + big(590, 225, 'count of 1s: 9', 27, BLUE) + big(400, 320, 'In this one row of 16, the 1s should', 28) + big(400, 356, 'be near 8, which is half.', 28) + big(400, 420, 'In all 64, they should be near 32.', 28), 'A run is the same bit again and again')

# ---------- flashcards and the rest ----------
b = child(260, 190, '#6b7280') + child(540, 190, '#8a5b3a', False, -1) + big(260, 400, 'Niels Bohr', 30) + big(540, 400, 'Werner Heisenberg', 30) + big(400, 470, 'Copenhagen, 1927', 30, TEAL)
save('term.16', 'The view from Copenhagen', b.replace('#a8703f', '#f0c9a4'), 'Ask only what a test will show')
open(f'{O}/term.13.svg', 'w').write(open(f'{O}/expl.9.0.svg').read())
open(f'{O}/term.14.svg', 'w').write(open(f'{O}/expl.10.1.svg').read())
open(f'{O}/term.15.svg', 'w').write(open(f'{O}/expl.14.0.svg').read())
open(f'{O}/term.6.svg', 'w').write(open(f'{O}/expl.4.2.svg').read())
open(f'{O}/term.8.svg', 'w').write(open(f'{O}/expl.6.1.svg').read())
open(f'{O}/term.25.svg', 'w').write(open(f'{O}/expl.20.0.svg').read())
save('term.17', 'The many-worlds view', line([(80, 300), (330, 300), (560, 180)], 9) + line([(330, 300), (560, 420)], 9) + big(190, 265, 'one test', 28) + tick(620, 172, 22) + cross(620, 424, 19) + big(620, 235, 'here it passed', 26) + big(620, 490, 'here it was stopped', 26), 'Both happen, each in a branch of the world')
b = dashed([(150, 260), (650, 260)], '#8a93a6', 5) + photon(150, 260, None, 24) + photon(650, 260, None, 24) + big(400, 235, '?', 90, RED) + big(150, 340, 'photon 1', 28) + big(650, 340, 'photon 2', 28) + big(400, 420, 'more than a kilometre apart', 29)
save('story.3', 'Is there a thread between them?', b, 'Nobody has agreed on the answer yet')
b = f'<rect x="0" y="0" width="800" height="600" fill="{NIGHT}"/>'
pt = {(i, j): (60 + 113 * i + (28 if j % 2 else -5), 70 + 92 * j) for i in range(7) for j in range(6)}
for (i, j), p in pt.items():
    for q in ((i + 1, j), (i, j + 1), (i + (1 if j % 2 else -1), j + 1)):
        if q in pt: b += line([p, pt[q]], 2, 'stroke="#6a78b5"')
b += ''.join(dot(x, y, 20 if (i, j) in ((1, 1), (5, 4)) else 9, '#ffd766' if (i, j) in ((1, 1), (5, 4)) else '#9fc4f0') for (i, j), (x, y) in pt.items())
open(f'{O}/roots.0.svg', 'w').write(wrap(b))
# ---------- four flashcards drawn again ----------
def atom(cx, cy, r, n, s=2): # a nucleus with the electrons as a cloud of dots
    R = random.Random(s); P = [pol(cx, cy, r * R.uniform(.1, 1) ** 1.2, R.uniform(0, 360)) for _ in range(n)]; return circ(cx, cy, r * 1.05, '#eef3fb') + ''.join(dot(round(x, 1), round(y, 1), 3.5, BLUE) for x, y in P) + circ(cx, cy, 11, RED)
b = atom(330, 300, 190, 330) + line([(342, 295), (590, 200)], 3) + big(660, 196, 'nucleus', 29) + line([(450, 390), (580, 430)], 3) + big(660, 436, 'electrons,', 29) + big(660, 470, 'minus charge', 26)
save('term.4', 'Electrons in an atom', b, 'Blue dots: places where an electron may be')
b = atom(130, 280, 75, 90, 3) + wave(215, 280, 300, 38, 6, RED, 5) + arrow(515, 280, 550, 280, 5, RED) + rect(570, 215, 190, 130, '#2b3350', 12) + big(665, 268, 'waves', 27, WHITE) + big(665, 312, '1, 2, 3 …', 32, '#ffd766') + big(115, 410, 'an atom', 28) + big(375, 410, 'its wave, always alike', 28) + big(665, 410, 'a counter', 28) + big(400, 495, '9,192,631,770 waves of caesium make one second', 28)
save('term.23', 'A clock that counts waves', b)
b = ''.join(line([(110, y), (530, y)], 2, 'stroke="#9aa3b5"') + wave(110, y, 420, 38, n / 2, RED, 6) + circ(110, y, 9, GREY) + circ(530, y, 9, GREY) + big(655, y + 10, s, 30) for y, n, s in ((160, 1, 'an electron?'), (300, 2, 'a photon?'), (440, 3, 'a graviton?')))
save('term.29', 'One string, shaking in three ways', b, 'An idea. Nobody knows which shape would be which')
b = photon(150, 200, 45, 15, 52) + photon(650, 200, 45, 15, 52) + line([(215, 200), (575, 200)], 4, f'stroke="{GREY}" stroke-dasharray="12 10"') + arrow(560, 200, 582, 200, 4, '#8a93a8') + big(400, 178, 'the state passes to B', 29) + big(150, 300, 'photon A', 28) + big(650, 300, 'photon B', 28) + path('M150,330 v70 h500 v-60', w=6, col=BLUE) + line([(638, 356), (650, 338), (662, 356)], 6, f'stroke="{BLUE}"') + big(400, 385, 'phone line', 27, BLUE) + big(400, 445, 'an ordinary message goes too', 29) + big(400, 500, 'A loses its state. The photon itself doesn’t travel.', 27)
save('term.38', 'Quantum teleportation', b, 'Red arrows: the direction in which it shakes')

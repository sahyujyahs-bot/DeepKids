"""The pictures of sci.the-very-small.particle-zoo.L5: the cards, every step of the activities, and some flashcards.
python3 app/build/drawings_py/tvs_particle_zoo_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red = up quark, blue = down quark, yellow = electron, grey = neutrino, green = gluon or carrier."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
UP, DN, EL, NU, GL, PRO, NEU = '#e2553d', '#4a8fd6', '#f2b632', '#9aa3b5', '#3f9d57', '#fbdcd2', '#dfe5f0'
WHITE, YEL, HIG, SKIN, GROUND = '#ffffff', '#ffe08a', '#a06cc8', '#b9784a', '#c9b17a'
def save(key, title, body, foot=None):
    t = big(400, 52, title, 34 if len(title) < 40 else 29) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 52 else 24, TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK, h=18):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def at(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))
def ball(x, y, r, f, s='', fs=24, col=INK): return circ(x, y, r, f) + (big(x, y + fs * .36, s, fs, col) if s else '')
def quark(x, y, k, r=34, fs=24): return ball(x, y, r, UP if k == 'u' else DN, 'up' if k == 'u' else 'down', fs, WHITE)
def nucleon(x, y, ks, R=110, r=34, fs=24): # three quarks in a proton (2 ups) or a neutron (1 up)
    b = circ(x, y, R, PRO if ks.count('u') > 1 else NEU)
    return b + ''.join(quark(*at(x, y, R * .5, -90 + 120 * i), k, r, fs) for i, k in enumerate(ks))
def wavy(x1, y1, x2, y2, n=5, amp=9, col=GL, w=6):
    L, a = math.hypot(x2 - x1, y2 - y1), math.atan2(y2 - y1, x2 - x1); p = []
    for i in range(101):
        u, v = L * i / 100, amp * math.sin(2 * math.pi * n * i / 100); p.append((round(x1 + u * math.cos(a) - v * math.sin(a), 1), round(y1 + u * math.sin(a) + v * math.cos(a), 1)))
    return line(p, w, f'stroke="{col}"')
def mark(x, y, s, out=False, r=15): # one third of a charge; a cancelled one is pale and crossed out
    f, g = ((UP, '#f9d9d2') if s == '+' else (DN, '#d3e3f5'))
    return circ(x, y, r, g if out else f) + big(x, y + 10, '+' if s == '+' else '−', 30, INK if out else WHITE) + (line([(x - r - 4, y + r + 4), (x + r + 4, y - r - 4)], 4, 'stroke="#b3261e"') if out else '')
def qcard(x, y, k, w=100, h=140, num=None): # a paper quark card with its marks; x, y is the middle
    b = rect(x - w / 2, y - h / 2, w, h, WHITE, 8) + big(x, y - h / 2 + 34, 'up' if k == 'u' else 'down', 27, UP if k == 'u' else '#2c6db3')
    m = y + (4 if num else 18); b += mark(x - 19, m, '+') + mark(x + 19, m, '+') if k == 'u' else mark(x, m, '−')
    return b + (big(x, y + h / 2 - 12, str(num), 30) if num else '')
def child(x, y, s=1, c='#f08a4b', arms='lr'): # feet at x, y; 130 tall at s = 1; arms: which ones hang down
    la, ra = line([(-21, -86), (-34, -52)], 10, f'stroke="{SKIN}"'), line([(21, -86), (34, -52)], 10, f'stroke="{SKIN}"')
    b = rect(-17, -44, 13, 44, '#3c4a72', 5) + rect(4, -44, 13, 44, '#3c4a72', 5) + path('M-24,-42 L-20,-92 Q0,-100 20,-92 L24,-42 Z', c) + la * ('l' in arms) + ra * ('r' in arms) + circ(0, -112, 19, SKIN) + path('M-20,-112 Q-20,-134 0,-134 Q20,-134 20,-112 Q8,-122 -20,-112 Z', '#2b2320')
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def sun(x, y, r): return circ(x, y, r, '#ffd34d') + ''.join(line([at(x, y, r + 10, d), at(x, y, r + 32, d)], 7, 'stroke="#f0a020"') for d in range(0, 360, 30))
def sq(x, y, w, h, n, f): return rect(x, y, w, h, f, 4)
def table(x, y, cols, rows, h=52, head='#ffe08a', fs=24):
    b, yy = '', y
    for r, row in enumerate(rows):
        xx = x
        for w, t in zip(cols, row): b += rect(xx, yy, w, h, head if r == 0 else WHITE, 2) + big(xx + w / 2, yy + h / 2 + 9, t, fs); xx += w
        yy += h
    return b
def packet(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-70,-170 h140 l8,170 h-156 z', '#dcebd2') + rect(-70, -182, 140, 20, '#a9c79a', 4) + big(0, -90, 'rice', 36) + big(0, -48, '1 kg', 32) + '</g>'
def bowl(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-75,-62 Q-60,0 0,0 Q60,0 75,-62 Z', '#cfd8e6') + path('M-46,-62 Q0,-92 46,-62 Z', WHITE) + ''.join(line([(a, b), (a + 9, b - 4)], 3, 'stroke="#b9a77a"') for a, b in ((-25, -66), (-8, -72), (10, -68), (24, -66), (0, -64), (-14, -76 + 10))) + '</g>'
def pencil(x, y, a=-35): return f'<g transform="translate({x} {y}) rotate({a})">' + rect(-60, -9, 100, 18, '#f2b632', 2) + poly([(40, -9), (62, 0), (40, 9)], '#f3dcb8') + rect(-74, -9, 14, 18, '#ee9aa0', 3) + '</g>'
def scale(x, y, w=200): return rect(x - w / 2, y - 34, w, 34, '#a8b0c0', 8)
def watch(x, y, a, r=46, c=WHITE): # the coloured part is the time gone by
    e = at(x, y, r - 5, -90 + a); return circ(x, y, r, c) + (path(f'M{x},{y} L{x},{y-r+5} A{r-5},{r-5} 0 {1 if a > 180 else 0} 1 {e[0]:.1f},{e[1]:.1f} Z', YEL) if a else '') + line([(x, y), (round(e[0], 1), round(e[1], 1))], 5)
def paper(body='', x=170, y=90, w=460, h=440): return rect(x, y, w, h, WHITE, 6) + body

# ---------- the opening ----------
b = rect(60, 430, 300, 24, '#8a93a8', 6) + path('M100,425 Q80,300 150,270 Q210,240 275,272 Q340,300 320,425 Z', '#e9d3a8') + path('M165,266 Q210,215 255,266', w=9, col='#b99a63')
for x, y in ((160, 365), (255, 365), (208, 320)): b += f'<ellipse class="o" cx="{x}" cy="{y}" rx="42" ry="35" fill="#f4a62a"/>' + path(f'M{x},{y-35} q6,-14 18,-12', w=5, col='#5b7d3a')
b += big(210, 495, 'bag and mangoes', 27) + big(210, 528, 'weigh about the same', 27)
b += nucleon(590, 320, 'uud', 115) + big(590, 495, 'proton: 100 times as', 27) + big(590, 528, 'heavy as its three pieces', 27)
save('hook', 'Three things in a bag', b)
b = big(145, 130, 'around 1930', 27) + ball(145, 230, 34, PRO, 'p', 27) + ball(145, 320, 20, EL, 'e', 24) + big(145, 420, '2 kinds', 30)
R = random.Random(4); pts = []
while len(pts) < 95:
    x, y = R.uniform(-112, 112), R.uniform(-112, 112)
    if x * x + y * y < 12500 and all((x - a) ** 2 + (y - c) ** 2 > 300 for a, c in pts): pts.append((x, y))
b += big(400, 130, 'around 1960', 27) + ''.join(circ(round(400 + x), round(275 + y), 8, R.choice([UP, DN, EL, GL, HIG, NU, '#f59fb5'])) for x, y in pts) + big(400, 420, 'hundreds', 30)
b += big(655, 130, 'today', 27)
for r, c in enumerate((UP, DN, EL, NU)): b += ''.join(rect(565 + 42 * k, 190 + 42 * r, 36, 36, c, 5) for k in range(3))
b += ''.join(rect(700, 190 + 42 * r, 36, 36, GL, 5) for r in range(4)) + rect(700, 148, 36, 36, HIG, 5) + big(655, 420, '17 kinds', 30) + arrow(215, 275, 270, 275) + arrow(520, 275, 555, 275)
save('intro.0', 'The particle zoo gets sorted', b, 'Every dot stands for a kind of particle')
def balance(lx, ly, rx, ry, px=400, py=230): return poly([(px, py), (px + 40, 500), (px - 40, 500)], '#c9b17a') + line([(lx, ly), (rx, ry)], 10) + dot(px, py, 12)
b = balance(190, 290, 610, 170) + line([(190, 290), (110, 430)], 4) + line([(190, 290), (270, 430)], 4) + path('M90,430 h200 q-20,40 -100,40 q-80,0 -100,-40 z', '#e0b64a') + nucleon(190, 372, 'uud', 62, 22, 0)
b = b.replace('font-size:0px', 'display:none') + line([(610, 170), (530, 300)], 4) + line([(610, 170), (690, 300)], 4) + path('M510,300 h200 q-20,40 -100,40 q-80,0 -100,-40 z', '#e0b64a') + circ(565, 282, 20, UP) + circ(610, 282, 20, UP) + circ(655, 282, 20, DN)
save('summary', 'A proton and three quarks on a balance', b + big(190, 520, 'one proton', 29) + big(610, 400, 'three quarks', 29) + big(610, 434, 'by themselves', 29))

# ---------- 0 three kinds ----------
b = circ(140, 290, 105, WHITE) + f'<ellipse class="o" cx="140" cy="290" rx="75" ry="24" fill="#f3e6c4" transform="rotate(-25 140 290)"/>' + big(140, 440, 'a grain of rice', 27)
b += arrow(252, 290, 285, 290) + circ(400, 290, 105, WHITE) + ''.join(f'<circle cx="400" cy="290" r="{r}" fill="none" stroke="{NU}" stroke-width="3" stroke-dasharray="7 8"/>' for r in (48, 86)) + circ(400, 290, 9, UP) + ''.join(circ(*map(round, at(400, 290, r, d)), 9, EL) for r, d in ((48, 30), (48, 210), (86, 80), (86, 170), (86, 260), (86, 350))) + big(400, 440, 'an atom in it', 27) + big(400, 472, '(yellow: electrons)', 24)
b += arrow(512, 290, 545, 290) + circ(660, 290, 105, WHITE) + ''.join(circ(660 + x, 290 + y, 25, c) for x, y, c in ((-40, -45, UP), (5, -58, NU), (45, -30, UP), (-58, 2, NU), (-12, -12, UP), (32, 14, NU), (-35, 42, UP), (12, 52, NU), (52, 52, UP), (62, 14, NU), (-10, 20, UP), (20, -26, NU)))
save('expl.0.0', 'Going in, one step at a time', b + big(660, 440, 'the nucleus in it', 27) + big(660, 472, 'protons and neutrons', 24))
save('expl.0.1', 'Three quarks in each', nucleon(215, 300, 'uud', 145, 46, 27) + nucleon(585, 300, 'udd', 145, 46, 27) + big(215, 500, 'proton: 2 up, 1 down', 29) + big(585, 500, 'neutron: 1 up, 2 down', 29))

# ---------- 1 charge ----------
pm = lambda x, y, s: circ(x, y, 42, UP if s == '+' else DN) + big(x, y + 17, '+' if s == '+' else '−', 52, WHITE)
b = ''
for y, s, t, pull in ((150, '+-', 'a plus and a minus pull each other', 1), (300, '++', 'two pluses push apart', 0), (450, '--', 'two minuses push apart', 0)):
    b += pm(310, y, s[0]) + pm(490, y, s[1]) + (arrow(358, y, 392, y) + arrow(442, y, 408, y) if pull else arrow(262, y, 215, y) + arrow(538, y, 585, y)) + big(400, y + 78, t, 27)
save('expl.1.0', 'What plus and minus do', b)
b = ball(220, 280, 120, '#f7c3b8') + mark(185, 280, '+', r=30) + mark(255, 280, '+', r=30) + ball(580, 280, 120, '#c6dcf3') + mark(580, 280, '-', r=30)
save('expl.1.1', 'One small mark is one third', b + big(220, 450, 'up quark: +2/3', 32) + big(580, 450, 'down quark: −1/3', 32), 'Three marks of one kind make one whole charge')
def count(y, ks, res, name):
    b = ''.join(quark(85 + 85 * i, y, k, 36) for i, k in enumerate(ks)) + arrow(310, y, 345, y); n = ks.count('u') * 2; m = 3 - ks.count('u')
    b += ''.join(mark(380 + 46 * i, y - 30, '+', i < m, 19) for i in range(n)) + ''.join(mark(380 + 46 * i, y + 30, '-', True, 19) for i in range(m))
    return b + big(660, y - 8, res, 42, TEAL) + big(660, y + 32, name, 27)
save('expl.1.2', 'Cross out the pairs and count', count(190, 'uud', '+1', 'a proton') + count(390, 'udd', '0', 'a neutron') + line([(60, 290), (740, 290)], 3) + big(660, 240 + 10, '3 marks left', 24) + big(660, 440 + 10, 'nothing left', 24))

# ---------- 2, 3 never alone, how we know ----------
def mag(x, y, s='N'): return rect(x - 36, y - 30, 36, 60, UP, 4) + rect(x, y - 30, 36, 60, DN, 4)
b = big(215, 115, 'close together', 27) + big(570, 115, 'further apart', 27)
b += mag(120, 200) + mag(310, 200) + arrow(160, 200, 205, 200, 15, h=26) + arrow(270, 200, 225, 200, 15, h=26) + mag(430, 200) + mag(710, 200) + arrow(472, 200, 520, 200, 3, h=12) + arrow(668, 200, 620, 200, 3, h=12) + big(400, 290, 'magnets: the pull gets weak', 29)
b += quark(120, 400, 'u') + quark(310, 400, 'd') + arrow(160, 400, 205, 400, 15, h=26) + arrow(270, 400, 225, 400, 15, h=26) + quark(430, 400, 'u') + quark(710, 400, 'd') + arrow(472, 400, 520, 400, 15, h=26) + arrow(668, 400, 620, 400, 15, h=26) + big(400, 490, 'quarks: the pull stays just as hard', 29)
save('expl.2.0', 'How hard is the pull?', b)
def anti(x, y, r=30): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd9d1" stroke="{UP}" stroke-width="5" stroke-dasharray="8 6"/>' + big(x, y + 9, 'anti', 24)
b = circ(130, 160, 72, PRO) + quark(112, 122, 'u', 28, 0) + quark(112, 196, 'd', 28, 0) + wavy(150, 160, 560, 160, 16, 11) + quark(590, 160, 'u', 30, 0) + arrow(630, 160, 700, 160) + big(360, 125, 'stretched, full of energy', 26) + big(665, 120, 'pull', 26)
b += circ(130, 320, 72, PRO) + quark(112, 282, 'u', 28, 0) + quark(112, 356, 'd', 28, 0) + wavy(150, 320, 290, 320, 5, 11) + quark(322, 320, 'u', 30, 0) + anti(432, 320) + wavy(464, 320, 560, 320, 4, 11) + quark(590, 320, 'u', 30, 0) + big(380, 268, 'two new ones', 26)
b += nucleon(130, 480, 'uud', 74, 26, 0) + f'<ellipse class="o" cx="540" cy="480" rx="100" ry="56" fill="#f3e6f5"/>' + anti(498, 480) + quark(580, 480, 'u', 30, 0) + big(300, 470, 'a complete', 25) + big(300, 500, 'proton', 25) + big(718, 470, 'a pair', 25) + big(718, 500, 'of two', 25)
save('expl.2.1', 'Pulling a quark makes new quarks', b.replace('font-size:0px', 'display:none'))
b = circ(200, 300, 130, PRO) + circ(600, 300, 130, PRO) + circ(590, 235, 13, UP) + circ(545, 335, 13, UP) + circ(655, 345, 13, DN)
for y, e in ((220, 205), (265, 255), (335, 345), (385, 400)): b += path(f'M25,{y} L170,{y} Q260,{y} 372,{e}', w=5, col='#b57a00') + arrow(355, (y + 15 * e) / 16, 374, e, 5, '#b57a00', 14)
b += path('M425,300 L530,300 Q640,300 772,318', w=5, col='#b57a00') + arrow(755, 315, 774, 319, 5, '#b57a00', 14) + path('M425,390 L530,390 Q640,392 772,410', w=5, col='#b57a00') + arrow(755, 407, 774, 411, 5, '#b57a00', 14) + line([(425, 235), (577, 235)], 5, 'stroke="#b57a00"') + arrow(577, 232, 470, 120, 5, '#b57a00')
save('expl.3.0', 'Shooting electrons at a proton', b + big(200, 480, 'if it were soft:', 27) + big(200, 514, 'all bend only a little', 27) + big(600, 480, 'what people saw:', 27) + big(600, 514, 'some are thrown far aside', 27), 'The yellow-brown lines are the paths of the electrons')

# ---------- 4, 5 mass ----------
b = rect(270, 110, 260, 90, '#e9a08f', 8) + big(400, 167, 'strong magnet', 28) + rect(270, 440, 260, 90, '#9fc3ea', 8) + big(400, 497, 'strong magnet', 28)
b += path('M60,300 H290 Q440,300 590,395', w=6, col='#d9781a') + arrow(570, 382, 592, 396, 6, '#d9781a') + circ(80, 300, 12, PRO) + path('M60,270 H290 Q440,270 620,292', w=6, col=UP) + arrow(600, 289, 624, 293, 6, UP) + circ(110, 270, 18, PRO) + big(690, 300, 'heavy', 29) + big(660, 420, 'light', 29)
save('expl.4.0', 'The magnet bends a light one more', b)
b = ''.join(rect(75 + 38 * (i % 10), 100 + 38 * (i // 10), 34, 34, UP if i == 90 else YEL, 3) for i in range(100))
b += big(620, 190, 'A proton:', 30) + big(620, 228, 'about 938 MeV', 30) + big(620, 330, '99 parts:', 29) + big(620, 366, 'what is it?', 29) + big(330, 530, '1 part: two ups and a down, about 9 MeV', 27) + line([(92, 482), (92, 500)], 4)
save('expl.4.1', 'One proton, cut into 100 parts', b)
b = balance(170, 228, 630, 236, 400, 232) + line([(170, 228), (90, 370)], 4) + line([(170, 228), (250, 370)], 4) + rect(70, 370, 200, 16, '#e0b64a', 6) + line([(630, 236), (550, 378)], 4) + line([(630, 236), (710, 378)], 4) + rect(530, 378, 200, 16, '#e0b64a', 6)
b += path('M125,350 q20,-34 50,-20 q40,-14 44,18 q-6,26 -46,16 q-44,10 -48,-14 z', w=9, col='#c2485a') + rect(552, 344, 8, 32, '#8a93a8', 2) + rect(700, 344, 8, 32, '#8a93a8', 2) + line([(556, 350), (704, 350)], 7, 'stroke="#c2485a"') + line([(556, 364), (704, 364)], 7, 'stroke="#c2485a"')
save('expl.5.0', 'A stretched rubber band is heavier', b + big(170, 440, 'lying loose', 28) + big(630, 440, 'stretched: more energy,', 27) + big(630, 474, 'a tiny bit heavier', 27), 'Far too little for any real balance to show')
b = circ(230, 310, 185, PRO); P = [(230, 215), (145, 365), (318, 365)]
b += wavy(*P[0], *P[1], 6) + wavy(*P[1], *P[2], 6) + wavy(*P[2], *P[0], 6) + ''.join(quark(*p, k, 34) for p, k in zip(P, 'uud')) + ''.join(line([(x, y), (x + dx, y + dy)], 5) for x, y, dx, dy in ((190, 190, -38, -12), (186, 212, -40, 0), (190, 234, -36, 10), (112, 395, -10, 30), (132, 405, -6, 34), (355, 345, 34, -14), (358, 368, 36, 0)))
b += big(600, 190, 'the three quarks', 28) + big(600, 230, 'about 9', 36, UP) + big(600, 310, 'rushing about, and gluons', 27) + big(600, 350, 'about 929', 36, '#a87400') + line([(470, 385), (730, 385)], 4) + big(600, 430, 'the whole proton', 28) + big(600, 470, 'about 938 MeV', 36)
save('expl.5.1', 'What is going on inside a proton', b, 'Green waves: gluons. Short black lines: fast movement')
b = scale(200, 500, 190) + child(200, 466, 2.1) + big(200, 540, '30 kg', 32) + rect(400, 120, 90, 396, YEL, 4) + line([(404, 510), (486, 510)], 8, f'stroke="{UP}"') + big(655, 280, 'energy inside', 28) + big(655, 314, 'protons and neutrons', 25) + big(655, 352, '29.7 kg', 34) + big(655, 480, 'quarks and electrons', 25) + big(655, 516, '300 grams', 32, UP)
save('expl.5.2', 'What is your weight made of?', b)

# ---------- 6, 7 neutrino ----------
b = ''.join(f'<circle cx="400" cy="310" r="{r}" fill="none" stroke="{NU}" stroke-width="3" stroke-dasharray="7 8"/>' for r in (100, 190)) + ''.join(circ(400 + x, 310 + y, 15, c) for x, y, c in ((-12, -10, UP), (13, -8, NEU), (-8, 14, NEU), (14, 15, UP))) + ''.join(circ(*map(round, at(400, 310, r, d)), 14, EL) for r, d in ((100, 20), (100, 200), (190, 75), (190, 165), (190, 290), (190, 340)))
b += arrow(60, 270, 750, 215, 6, '#6b7488') + big(110, 245, 'neutrino', 27) + big(620, 400, 'electrons (yellow)', 25) + big(400, 385, 'nucleus', 25)
save('expl.6.0', 'Straight through an atom', b, 'A real nucleus is far smaller than here')
b = sun(75, 300, 62) + circ(450, 300, 150, '#7db6d8') + path('M390,210 q40,-30 80,0 q30,40 -10,70 q-50,10 -70,-70 z', '#8cc084') + path('M450,340 q50,-20 80,20 q-10,50 -60,40 z', '#8cc084') + path('M450,150 A150,150 0 0 1 450,450 Z', '#1f2440', extra='opacity=".28"')
b += f'<g transform="translate(301 300) rotate(-90)">{child(0, 0, .62).replace("translate(0 0)", "translate(0 0)")}</g>' + f'<g transform="translate(599 300) rotate(90)">{child(0, 0, .62, "#8d6cc4")}</g>'
b += ''.join(line([(150 if abs(y - 300) < 50 else 120, y), (760, y)], 3, 'stroke="#6b7488"') + arrow(735, y, 762, y, 4, '#6b7488', 13) for y in (215, 250, 285, 315, 350, 385))
save('expl.6.1', 'Through the day, the night and the Earth', b + big(260, 480, 'day side', 27) + big(645, 480, 'night side', 27) + big(75, 430, 'Sun', 27), 'The grey lines are neutrinos from the Sun')
b = ball(140, 210, 62, PRO) + big(140, 218, 'atom', 27) + arrow(215, 210, 275, 210) + ball(345, 210, 58, NEU) + big(345, 218, 'another', 25) + arrow(415, 190, 500, 145) + ball(530, 130, 22, EL) + big(650, 138, 'an electron', 27) + dashed([(415, 235), (478, 268)], '#6b7488', 5) + big(638, 292, 'something we missed?', 26)
b += big(140, 385, 'energy before', 26) + rect(250, 355, 480, 44, YEL, 4) + big(140, 460, 'energy after', 26) + rect(250, 430, 340, 44, YEL, 4) + f'<rect x="596" y="430" width="134" height="44" fill="#fff" stroke="{INK}" stroke-width="4" stroke-dasharray="9 7"/>' + big(663, 463, '?', 34)
save('expl.7.0', 'Some of the energy is missing', b)
b = rect(-10, 130, 820, 480, '#b98a5e', 0) + rect(-10, 118, 820, 16, '#7fb069', 0) + rect(360, 130, 80, 370, '#4a3a30', 0) + rect(345, 470, 110, 54, '#dfe5f0', 6) + big(400, 505, 'detector', 24)
b += ''.join(arrow(x, 75, x + 8, y, 5, '#b3261e') for x, y in ((70, 215), (140, 250), (210, 205), (560, 240), (650, 210), (730, 255))) + arrow(312, 136, 395, 462, 5, '#ffffff') + line([(298, 82), (311, 134)], 5, 'stroke="#6b7488"') + big(600, 400, 'neutrino', 28, WHITE) + line([(535, 392), (382, 380)], 4, 'stroke="#ffffff"') + big(165, 330, 'other particles', 26, WHITE) + big(165, 362, 'get stuck in the rock', 26, WHITE) + arrow(480, 320, 480, 145, 4, WHITE) + arrow(480, 320, 480, 492, 4, WHITE) + big(600, 325, '2.3 kilometres', 28, WHITE)
save('expl.7.1', 'Deep in the Kolar Gold Fields', b)

# ---------- 8, 9, 10 muons ----------
b = poly([(400, 190), (440, 500), (360, 500)], '#c9b17a') + line([(170, 190), (630, 190)], 10) + dot(400, 190, 12) + line([(170, 190), (80, 370)], 4) + line([(170, 190), (260, 370)], 4) + rect(60, 370, 220, 16, '#e0b64a', 6) + line([(630, 190), (530, 370)], 4) + line([(630, 190), (730, 370)], 4) + rect(510, 370, 240, 16, '#e0b64a', 6) + ball(170, 325, 43, '#e88f2a', 'muon', 25)
b += ''.join(dot(528 + 9 * (i % 23), 365 - 9 * (i // 23), 4.2, '#c98b00') for i in range(207))
save('expl.8.0', 'One muon and 207 electrons', b + big(170, 440, '1 muon', 30) + big(630, 440, '207 electrons', 30), 'This is about weight. A muon isn’t a big ball')
def shower(lines): return ''.join(line([(400, 170), p], 3, 'stroke="#e88f2a"') for p in lines)
b = rect(-10, 80, 820, 90, '#2a2f55', 0) + rect(-10, 170, 820, 350, '#cfe6f3', 0) + rect(-10, 520, 820, 90, '#9cc07f', 0) + arrow(330, 84, 396, 162, 7, WHITE) + big(180, 125, 'fast proton from space', 26, WHITE)
b += ''.join(line([(400, 170), at(400, 170, r, d)], 4, f'stroke="{NU}"') for r, d in ((90, 25), (110, 50), (80, 75), (100, 105), (95, 135), (85, 158)))
b += ''.join(arrow(400, 170, x, y, 4, '#d9781a', 15) for x, y in ((130, 515), (300, 515), (452, 408), (600, 515), (700, 515)))
b += rect(75, 440, 110, 80, '#f0d9a8', 2) + poly([(62, 440), (130, 390), (198, 440)], '#c2604a') + line([(112, 418), (130, 515)], 4, 'stroke="#d9781a"') + child(430, 520, .85, arms='l') + line([(448, 447), (462, 418)], 9, f'stroke="{SKIN}"') + dashed([(470, 425), (500, 512)], '#d9781a', 4)
b += big(660, 210, '15 kilometres up', 26) + path('M600,300 l70,0 q20,0 24,-10 l-94,-6 l-14,-16 l-10,0 l8,24 z', WHITE) + big(690, 335, 'aeroplane, 10 km', 24) + big(215, 330, 'muons', 29, '#b0560a')
save('expl.8.1', 'A shower that starts high in the air', b + big(400, 560, 'The short grey lines are gone again at once', 25))
b = rect(-10, 500, 820, 110, '#9cc07f', 0) + line([(30, 130), (770, 130)], 4) + big(400, 112, '15 kilometres up: a muon is made', 26) + arrow(210, 140, 210, 165, 8, '#d9781a', 14) + big(210, 205, 'gone after', 27) + big(210, 238, '600 metres', 30, '#b3261e') + big(210, 300, 'if its time ran', 27) + big(210, 333, 'like ours', 27) + arrow(570, 140, 570, 495, 8, '#d9781a') + big(435, 225, 'what really', 27) + big(435, 258, 'happens', 27) + watch(665, 220, 15) + big(665, 300, 'muon’s watch', 24) + watch(665, 370, 345) + big(665, 450, 'our watch', 24)
save('expl.9.0', 'How does a muon get so far?', b, 'Yellow: the time that has gone by on each watch')
def track(x0, y0, L, n, seed=5, r=3.6, amp=5):
    R = random.Random(seed); y, s, b = y0, .22, ''
    for i in range(n): s += R.uniform(-.05, .05); y += s * L / n; b += dot(round(x0 + L * i / n + R.uniform(-2, 2), 1), round(y + R.uniform(-2.5, 2.5), 1), round(R.uniform(r * .7, r * 1.2), 1), '#2c2a33')
    return b
b = rect(70, 130, 330, 360, '#dcd8c8', 6) + track(85, 230, 300, 70, 5, 2.4) + circ(590, 300, 155, '#ece8da') + track(458, 280, 265, 15, 9, 7) + line([(290, 292), (445, 250)], 4) + circ(270, 290, 24, 'none')
save('expl.10.0', 'What was on the plate', b + big(235, 530, 'glass plate', 28) + big(590, 500, 'the track, much bigger', 28))
b = rect(-10, 80, 820, 530, '#cfe6f3', 0) + poly([(0, 560), (120, 430), (240, 400), (420, 210), (520, 260), (640, 180), (810, 420), (810, 610), (0, 610)], '#8aa27b') + rect(-10, 545, 820, 70, '#7d9a62', 0)
b += ''.join(arrow(x, 90, x, y, 5, '#d9781a', 15) for x, y in ((380, 228), (415, 200), (450, 212), (485, 228), (520, 244), (165, 408), (215, 396))) + ''.join(line([(x, 90), (x + 2, y)], 3, 'stroke="#d9781a"') for x, y in ((95, 220), (270, 250), (305, 190)))
b += rect(400, 212, 38, 26, WHITE, 3) + rect(178, 400, 38, 26, WHITE, 3) + big(560, 340, 'Sandakphu', 30) + big(560, 374, '3,600 metres', 28) + big(210, 480, 'Darjeeling', 30) + big(210, 514, '2,000 metres', 28)
save('expl.10.1', 'More particles higher up', b + big(400, 585, 'White: wrapped plates. Orange: particles from space', 25))

# ---------- 11 families, 16 the table ----------
def tile(x, y, n, q, c, w=118, h=82, col=WHITE, fs=26): return rect(x, y, w, h, c, 8) + big(x + w / 2, y + (38 if q else 50), n, fs, col) + (big(x + w / 2, y + 68, q, 26, col) if q else '')
ROWS = [(('up', 'charm', 'top'), '+2/3', UP, WHITE), (('down', 'strange', 'bottom'), '−1/3', DN, WHITE), (('electron', 'muon', 'tau'), '−1', EL, INK), (('neutrino',) * 3, '0', '#c9cfdb', INK)]
def matter(x, y, w=150, h=82, gap=10, upto=4, blank=False):
    b = ''
    for r, (ns, q, c, col) in enumerate(ROWS):
        for k, n in enumerate(ns): b += tile(x + k * (w + gap), y + r * (h + gap), n, q, c, w, h, col) if r < upto else (rect(x + k * (w + gap), y + r * (h + gap), w, h, WHITE, 8) if blank else '')
    return b
b = matter(260, 150) + ''.join(big(335 + 160 * k, 130, f'family {k+1}', 28) for k in range(3)) + ''.join(big(130, 190 + 92 * r, t, 25) + big(130, 220 + 92 * r, u, 25) for r, (t, u) in enumerate((('up quark and', 'its copies'), ('down quark', 'and its copies'), ('electron and', 'its copies'), ('three kinds', 'of neutrino'))))
save('expl.11.0', 'Three families of four', b, 'In each row the charge is the same')
def whole(upto=4, car=True, hig=True, blank=False, x=40, y=150):
    b = matter(x, y, 150, 82, 10, upto, blank)
    for r, (n, q) in enumerate((('photon', ''), ('gluon', ''), ('W', ''), ('Z', ''))): b += tile(x + 505, y + r * 92, n, q, GL, 150, 82) if car else (rect(x + 505, y + r * 92, 150, 82, WHITE, 8) if blank else '')
    return b + (tile(x + 505, y - 92, 'Higgs', '', HIG, 150, 82) if hig else (rect(x + 505, y - 92, 150, 82, WHITE, 8) if blank else ''))
b = whole(y=168) + big(275, 130, 'matter: 12', 30) + big(749, 340, 'carriers', 23) + big(749, 372, '4', 30) + big(745, 125, '1', 30)
save('expl.16.0', '', b + big(275, 62, 'All the particles we know: 17', 31), '6 quarks on top, 6 leptons below them')

# ---------- 12 forces, 13 weak, 14 clans ----------
def mango(x, y): return path(f'M{x},{y-30} q40,0 36,36 q-8,34 -44,26 q-30,-14 -22,-40 q8,-20 30,-22 z', '#f4a62a') + path(f'M{x},{y-30} q4,-14 16,-14', w=5, col='#5b7d3a')
b = ''.join(rect(x, y, 360, 205, WHITE, 12) for x, y in ((30, 90), (410, 90), (30, 310), (410, 310)))
b += mango(140, 170) + arrow(140, 215, 140, 268, 7) + big(280, 175, 'gravity', 29) + big(280, 210, 'makes things', 24) + big(280, 238, 'fall', 24) + rect(440, 165, 60, 40, UP, 4) + rect(440, 205, 60, 40, DN, 4) + rect(520, 165, 60, 40, UP, 4).replace('x="520"', 'x="560"') + rect(560, 205, 60, 40, DN, 4) + arrow(508, 205, 528, 205, 5, h=10)[:0] + big(590, 125, 'electromagnetic', 27) + big(695, 190, 'charges', 24) + big(695, 218, 'and', 24) + big(695, 246, 'magnets', 24) + big(530, 280, 'push and pull', 24)
b += nucleon(130, 412, 'uud', 78, 25, 0) + big(290, 395, 'strong', 29) + big(290, 430, 'holds quarks', 24) + big(290, 458, 'together', 24) + quark(465, 410, 'd', 34) + arrow(506, 410, 540, 410) + quark(580, 410, 'u', 34) + big(695, 375, 'weak', 29) + big(690, 410, 'changes one', 23) + big(690, 438, 'into another', 23)
save('expl.12.0', 'The four forces', b.replace('font-size:0px', 'display:none'))
def skater(x, y, c, side): return child(x, y - 10, 1.5, c, 'l' if side > 0 else 'r') + line([(x - 42, y), (x + 42, y)], 8) + line([(x + side * 32, y - 138), (x + side * 78, y - 168)], 14, f'stroke="{SKIN}"')
b = rect(-10, 420, 820, 190, '#dbeef8', 0) + skater(210, 425, '#f08a4b', 1) + skater(590, 425, '#4f9d78', -1) + circ(400, 235, 30, '#6b7488') + ''.join(line([(325 + 0, y), (360, y)], 5) for y in (222, 236, 250)) + arrow(145, 470, 55, 470, 9, '#b3261e') + arrow(655, 470, 745, 470, 9, '#b3261e') + big(400, 185, 'heavy ball', 28) + big(400, 476, 'both roll backwards', 29)
save('expl.12.1', 'Pushing without touching', b)
b = big(210, 130, 'the force', 30) + big(585, 130, 'who carries it', 30)
for i, (f, c) in enumerate((('electromagnetic', ['photon']), ('strong', ['gluon']), ('weak', ['W+', 'W−', 'Z']), ('gravity', ['?']))):
    y = 200 + 92 * i; b += rect(60, y - 36, 300, 72, WHITE, 10) + big(210, y + 11, f, 30) + arrow(375, y, 440, y) + ''.join(ball(585 + 88 * (k - (len(c) - 1) / 2), y, 39, GL if n != '?' else WHITE, n, 23 if len(n) > 2 else 30, WHITE if n != '?' else INK) for k, n in enumerate(c))
save('expl.12.2', 'Three forces have a carrier we know', b.replace(f'r="39" fill="{GL}"', f'r="42" fill="{GL}"'))
b = nucleon(170, 300, 'udd', 125, 40, 25) + arrow(310, 300, 375, 300) + nucleon(520, 300, 'udu', 125, 40, 25) + big(170, 475, 'neutron', 30) + big(520, 475, 'proton', 30) + arrow(635, 220, 690, 170) + circ(708, 152, 15, EL) + big(700, 118, 'electron', 26) + arrow(640, 380, 690, 425, 6, '#6b7488') + big(705, 465, 'neutrino', 26) + big(400, 130, 'one down becomes an up', 28)
save('expl.13.0', 'A neutron turns into a proton', b)
b = ball(85, 220, 45, PRO, 'p', 30) + ball(85, 380, 45, PRO, 'p', 30) + arrow(135, 240, 195, 275) + arrow(135, 360, 195, 325) + big(85, 470, 'two protons', 26) + ball(270, 255, 45, PRO, 'p', 30) + ball(270, 345, 45, NEU, 'n', 30) + big(270, 430, 'one turns into', 26) + big(270, 462, 'a neutron', 26) + arrow(340, 300, 410, 300) + circ(510, 300, 78, '#fff3c9') + ball(482, 300, 42, PRO, 'p', 30) + ball(545, 300, 42, NEU, 'n', 30) + big(510, 430, 'now they stay', 26) + big(510, 462, 'together', 26) + ''.join(arrow(*at(510, 300, 95, d), *at(510, 300, 155, d), 6, '#e88f2a') for d in (-55, -22, 18)) + big(715, 325, 'energy', 29, '#b0560a')
save('expl.13.1', 'How the Sun begins to shine', b, 'p: proton. n: neutron. The weak force does the change')
def seat(x, y): return path(f'M{x-38},{y} v-70 q0,-14 14,-14 h48 q14,0 14,14 v70 z', '#c2604a') + rect(x - 44, y, 88, 24, '#8d3f30', 5)
b = ''.join(seat(x, 400) + ball(x, 340, 26, EL, 'e', 28) for x in (75, 175, 275, 375)) + seat(615, 400) + ''.join(circ(*p, 13, GL) for p in [(615 + 27 * (k - (n - 1) / 2), 388 - 24 * r) for r, n in enumerate((8, 8, 7, 6, 5, 4, 3, 2)) for k in range(n)])
save('expl.14.0', 'One in each seat, or all in one', b + big(225, 475, 'fermions: electrons', 28) + big(225, 508, 'only one in each state', 26) + big(615, 475, 'bosons: photons', 28) + big(615, 508, 'any number in one state', 26) + line([(450, 120), (450, 520)], 3))

# ---------- 15 fields ----------
def room():
    b = rect(50, 90, 700, 420, WHITE, 6) + rect(90, 150, 120, 130, '#bfe0f2', 4) + line([(150, 150), (150, 280)], 4) + rect(560, 400, 140, 108, '#b4bccb', 4) + path('M590,398 q0,-30 14,-34 q-2,18 14,34 z', '#f0a020') + path('M640,398 q0,-30 14,-34 q-2,18 14,34 z', '#f0a020')
    for x, y, t in ((260, 180, 26), (400, 150, 29), (540, 150, 31), (680, 150, 32), (260, 320, 25), (400, 280, 27), (540, 270, 30), (630, 330, 38), (120, 340, 24), (110, 460, 23), (260, 460, 24), (400, 440, 25), (510, 440, 27)): b += dot(x - 34, y - 9, 5, '#b3261e') + big(x, y, f'{t}°', 29)
    return b
save('expl.15.0', 'A temperature at every place', room(), 'Left: a window. Right: a stove with two flames')
def sheet(y, c, name): return poly([(150, y), (760, y), (650, y + 150), (40, y + 150)], c) + ''.join(line([(150 + 122 * k, y), (40 + 122 * k, y + 150)], 2, 'stroke="#ffffff"') for k in range(1, 5)) + big(400, y - 14, name, 28)
def rip(x, y): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.36}" fill="none" stroke="{INK}" stroke-width="4"/>' for r in (14, 30, 46))
b = sheet(125, '#f9dd9a', 'the electron field') + rip(260, 185) + rip(560, 200) + big(260, 245, 'an electron', 25) + big(540, 258, 'another electron', 25) + sheet(350, '#bfe5c6', 'the photon field') + rip(400, 415) + big(400, 475, 'a photon', 25)
save('expl.15.1', 'Each kind has its own field', b, 'Where a sheet is flat, there is no particle')

# ---------- 17 Higgs ----------
b = ''
for i, (n, w, t, c) in enumerate((('photon', 0, 'not at all: no mass', GL), ('electron', 6, 'very little', EL), ('up quark', 20, 'a little more', UP), ('W particle', 300, 'very strongly', HIG))): y = 160 + 95 * i; b += big(230, y + 11, n, 30, INK, 'end') + line([(260, y - 35), (260, y + 35)], 5) + (rect(262, y - 22, w, 44, c, 3) if w else '') + big(262 + w + 22, y + 10, t, 27, INK, 'start')
save('expl.17.0', 'How strongly does it act with the field?', b, 'The longer the bar, the bigger the mass. Not to scale')
b = rect(60, 230, 680, 100, YEL, 4) + rect(60, 230, 8, 100, UP, 0) + big(420, 290, '929 MeV: quarks rushing about, and gluons', 27) + line([(64, 335), (64, 405)], 4) + big(60, 440, '9 MeV: the quarks themselves.', 28, UP, 'start') + big(60, 478, 'This is what the Higgs field gives.', 28, UP, 'start') + big(400, 190, 'a proton, 938 MeV', 30)
save('expl.17.1', 'How much comes from the Higgs field?', b)

# ---------- 18, 19 collider ----------
star = lambda x, y, r, c='#ffd34d': poly([tuple(round(v, 1) for v in at(x, y, r if k % 2 == 0 else r * .5, -90 + 22.5 * k)) for k in range(16)], c)
b = ball(60, 220, 34, PRO, 'p', 28) + arrow(98, 220, 205, 275, 8) + ball(60, 400, 34, PRO, 'p', 28) + arrow(98, 400, 205, 340, 8) + big(125, 480, 'two fast protons', 26) + star(330, 308, 95) + big(330, 317, 'energy', 30) + big(330, 450, 'the crash', 26)
b += arrow(435, 308, 490, 308) + ball(620, 220, 66, HIG, 'heavy', 29, WHITE) + ''.join(ball(x, y, r, c) for x, y, r, c in ((540, 370, 16, UP), (600, 400, 12, EL), (665, 365, 18, DN), (720, 395, 12, EL), (735, 280, 14, GL), (530, 300 - 20, 12, NU))) + big(625, 480, 'particles that', 26) + big(625, 512, 'weren’t there before', 26)
save('expl.18.0', 'Movement turns into new particles', b)
b = rect(-10, 80, 820, 530, '#a9cf8f', 0) + ''.join(rect(x, y, w, h, c, 4) for x, y, w, h, c in ((40, 100, 120, 80, '#cfd98a'), (640, 110, 130, 90, '#d8c98d'), (30, 430, 110, 90, '#d8c98d'), (670, 420, 110, 80, '#cfd98a'))) + ''.join(rect(x, y, 26, 20, '#c2604a', 2) + poly([(x - 4, y), (x + 13, y - 14), (x + 30, y)], '#8d3f30') for x, y in ((90, 240), (700, 290), (60, 330)))
b += f'<circle cx="400" cy="310" r="188" fill="none" stroke="{UP}" stroke-width="6"/><circle cx="400" cy="310" r="176" fill="none" stroke="{DN}" stroke-width="6"/>' + arrow(*at(400, 310, 222, -58), *at(400, 310, 222, -32), 8, UP) + arrow(*at(400, 310, 152, 212), *at(400, 310, 152, 184), 8, DN) + ''.join(star(*at(400, 310, 182, d), 27) for d in (-90, 45, 90, 135))
save('expl.18.2', 'The ring from above', b + big(400, 290, '27 kilometres', 32) + big(400, 328, 'all the way round', 27) + big(400, 560, 'Red goes one way round and blue the opposite way', 26))
def stone(x, y): return path(f'M{x-34},{y+16} q-10,-24 8,-30 q4,-18 20,-10 q14,-16 26,2 q20,2 14,20 q6,18 -14,20 q-40,10 -54,-2 z', '#6b7488')
def wave(x, y, w, amp, n, col): return path(' '.join(f'{"M" if i == 0 else "L"}{x + w * i / 240:.1f},{y - amp * math.sin(2 * math.pi * n * i / 240):.1f}' for i in range(241)), w=6, col=col)
b = ''
for y, n, a, t, u in ((160, 1, 42, 'a long wave:', 'shows nothing of it'), (310, 5, 26, 'a shorter wave:', 'there is something'), (460, 22, 10, 'a very short wave:', 'you can see the bumps')): b += wave(40, y, 450, a, n, DN) + stone(265, y) + big(645, y - 6, t, 26) + big(645, y + 28, u, 26)
save('expl.19.0', 'Three waves and the same small stone', b)

# ---------- 20, 21, 22, 23 ----------
def pug(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-20,14 q-4,-22 20,-24 q24,2 20,24 q-20,12 -40,0 z', '#5a4030') + ''.join(f'<ellipse cx="{a}" cy="{c}" rx="8" ry="11" fill="#5a4030"/>' for a, c in ((-25, -12), (-10, -27), (10, -27), (25, -12))) + '</g>'
b = rect(30, 100, 350, 420, '#d9bd90', 10) + pug(90, 470) + pug(150, 420) + pug(220, 445) + pug(285, 395) + f'<path d="M62,262 Q48,206 84,214 Q100,222 116,232 C150,212 220,224 262,214 Q268,190 286,194 Q296,180 306,194 Q334,202 342,220 Q334,234 312,232 Q298,242 292,258 L294,338 h-22 L266,276 Q220,290 168,274 L158,338 h-22 L128,276 Q110,258 112,240 Q92,232 84,232 Q70,230 74,262 Z" fill="#e9c98f" stroke="{INK}" stroke-width="5" stroke-dasharray="10 7" stroke-linejoin="round"/>' + ''.join(dot(x, y, 5, '#8a6a45') for x, y in ((140, 242), (165, 250), (190, 238), (215, 252), (240, 238), (150, 264), (262, 250), (238, 266), (196, 264))) + dot(312, 210, 4) + big(205, 145, 'nobody saw the leopard', 27)
b += rect(420, 100, 350, 420, WHITE, 10) + f'<circle cx="595" cy="300" r="40" fill="none" stroke="{HIG}" stroke-width="5" stroke-dasharray="9 8"/>' + big(595, 309, 'Higgs', 25) + wavy(560, 335, 465, 440, 6, 8) + wavy(630, 265, 735, 185, 6, 8) + big(595, 145, 'nobody saw the Higgs boson', 24) + big(600, 430, 'two photons', 27) + big(600, 462, 'were caught', 27) + big(205, 360 - 2, '', 20)
save('expl.20.0', 'Known by what was left behind', b)
def detector(cx=270, cy=310, lab=True):
    b = circ(cx, cy, 205, '#b9c3d3') + circ(cx, cy, 150, '#e6f1f8') + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#9db4c6" stroke-width="2.5"/>' for r in (50, 75, 100, 125))
    for d, s, c in ((15, 1, '#d9781a'), (75, -1, UP), (150, 1, DN), (190, -1, '#d9781a'), (250, 1, UP)):
        p = [at(cx, cy, r, d + s * r * .2) for r in range(0, 178, 8)]; b += line([(round(x, 1), round(y, 1)) for x, y in p], 5, f'stroke="{c}"') + dot(*p[-1], 9, c)
    for d in (-35, 118): b += wavy(*at(cx, cy, 8, d), *at(cx, cy, 168, d), 9, 7) + star(*at(cx, cy, 178, d), 18)
    return b + star(cx, cy, 20, '#fff')
b = detector() + big(640, 150, 'outer layer: stops', 26) + big(640, 182, 'particles, measures', 26) + big(640, 214, 'their energy', 26) + line([(510, 170), (455, 225)], 4) + big(640, 300, 'inner layers:', 26) + big(640, 332, 'record the paths', 26) + line([(545, 300), (400, 310)], 4) + big(640, 420, 'green waves:', 26) + big(640, 452, 'two photons', 26) + big(270, 555, '', 20)
save('expl.20.1', 'A detector, cut across', b, 'The white star in the middle is the crash')
f = lambda m: 440 - 300 * math.exp(-(m - 100) / 32) * .95; gx = lambda m: 130 + (m - 100) * 9.6
b = arrow(130, 480, 740, 480, 5) + arrow(130, 480, 130, 105, 5) + line([(round(gx(m), 1), round(f(m) + 20, 1)) for m in range(102, 161, 2)], 5, 'stroke="#8a93a8"').replace('style="', 'stroke-dasharray="12 9" style="')
b += ''.join(dot(round(gx(m), 1), round(f(m) + 20 - 75 * math.exp(-((m - 125) / 3.2) ** 2) + random.Random(m).uniform(-5, 5), 1), 8, UP) for m in range(102, 161, 2)) + line([(round(gx(125), 1), 480), (round(gx(125), 1), 494)], 5) + big(round(gx(125)), 522, '125 GeV', 28) + big(600, 522, 'mass', 28) + big(235, 130, 'how many', 27, INK, 'start') + big(235, 162, 'crashes', 27, INK, 'start') + arrow(500, 215, 395, 285) + big(600, 205, 'the bump', 30, UP)
save('expl.20.2', 'Counting the crashes', b)
b = f'<ellipse cx="400" cy="310" rx="330" ry="210" fill="#c9cfdb" opacity=".75"/>' + big(645, 480, '', 20) + f'<ellipse class="o" cx="400" cy="310" rx="170" ry="72" fill="#3a3f6b"/>' + f'<ellipse class="o" cx="400" cy="310" rx="50" ry="26" fill="#ffe9a8"/>'
R = random.Random(2)
for _ in range(46): a, r = R.uniform(0, 360), R.uniform(.42, .95); b += dot(round(400 + 170 * r * math.cos(math.radians(a))), round(310 + 72 * r * math.sin(math.radians(a))), 4, '#ffe9a8')
b += big(400, 165, 'dark matter?', 32) + big(400, 430, 'the stars that we see', 27) + arrow(165, 230, 230, 262) + arrow(635, 230, 570, 262) + arrow(165, 390, 230, 358) + arrow(635, 390, 570, 358)
save('expl.22.0', 'A galaxy in something we can’t see', b, 'The arrows show its pull. It keeps the stars from flying off')
b = big(180, 125, 'matter', 29) + big(180, 300, 'antimatter', 29)
for k in range(9): x = 310 + 48 * k; b += circ(x, 117, 18, UP) + (circ(x, 290, 18, WHITE) + line([(x, 140), (x, 268)], 4) + line([(x - 15, 189), (x + 15, 219)], 6, 'stroke="#b3261e"') + line([(x - 15, 219), (x + 15, 189)], 6, 'stroke="#b3261e"') if k < 8 else '')
b += big(400, 370, 'each pair is gone', 28) + arrow(694, 145, 694, 410) + circ(694, 445, 24, UP) + big(430, 454, 'one is left over, and that’s us', 29)
save('expl.22.1', 'Why is anything left?', b)
b = ''
for i, (n, t) in enumerate((('atom', 'till 1897'), ('nucleus', 'till 1919'), ('proton', 'till 1968'), ('quark', 'today'))): x, y = 30 + 148 * i, 150 + 78 * i; b += rect(x, y, 148, 520 - y, ('#f3d48a', '#f0b7a5', PRO, '#e9a08f')[i], 0) + big(x + 74, y + 38, n, 30) + big(x + 74, y + 66, t, 24)
b += f'<rect x="622" y="462" width="148" height="58" fill="#fff" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + big(696, 503, '?', 38)
save('expl.23.0', 'Is there one more step?', b, 'Until when people thought that this was the last one')

# ---------- e1: build it from quarks ----------
six = ''.join(qcard(85 + 126 * i, 300, 'uuuddd'[i], 112, 160) for i in range(6))
save('setup.e1.0', 'Six paper quarks', six + big(211, 440, 'three up cards', 28) + big(589, 440, 'three down cards', 28), 'Each mark is one third of a charge')
b = qcard(130, 260, 'u', 130, 180) + qcard(280, 260, 'd', 130, 180) + arrow(365, 260, 420, 260) + rect(445, 160, 310, 200, WHITE, 6) + mark(520, 260, '+', True, 24) + mark(590, 260, '-', True, 24) + mark(680, 260, '+', False, 24) + big(555, 330, 'cancel', 25) + big(680, 330, 'is left', 25)
save('setup.e1.1', 'A plus and a minus cancel', b + big(400, 460, 'One third is left, so it isn’t a whole number', 28))
save('setup.e1.2', 'The groups and your guess', rect(50, 90, 700, 430, '#fffdf5', 6) + big(400, 135, 'My guess: ......................', 29) + table(80, 160, (270, 190, 180), [('group', 'marks left', 'charge')] + [('', '', '')] * 4, 66))
b = ''.join(qcard(80 + 112 * i, 190, k, 102, 140) for i, k in enumerate('uuu')) + big(560, 180, 'How many marks', 29) + big(560, 216, 'are left?', 29) + ''.join(qcard(80 + 112 * i, 400, k, 102, 140) for i, k in enumerate('ddd')) + big(560, 390, 'Three marks', 29) + big(560, 426, 'make one whole', 29)
save('setup.e1.3', 'One group at a time', b + pencil(715, 300))
b = ''.join(qcard(200 + 112 * i, 190, k, 102, 140) for i, k in enumerate('ud')) + big(560, 200, 'two cards: ?', 32) + ''.join(qcard(70 + 112 * i, 400, k, 102, 140) for i, k in enumerate('uudd')) + big(620, 410, 'four cards: ?', 32)
save('setup.e1.4', 'Will two work? Will four?', b)
b = ''.join(qcard(68 + 150 * i, 280, k, 108, 180, n) for i, (k, n) in enumerate((('u', 2), ('u', 2), ('d', 5)))) + big(143, 290, '+', 34) + big(293, 290, '+', 34) + big(448, 290, '=', 34) + rect(472, 240, 90, 80, WHITE, 6) + big(517, 294, '?', 40) + circ(685, 280, 85, PRO) + big(685, 275, 'proton', 27) + big(685, 312, '938', 36)
save('setup.e1.5', 'Now the masses', b + big(250, 430, 'three quarks', 29) + big(675, 430, 'a real proton', 29), 'All numbers are in MeV, a tiny unit of mass')
save('setup.e1.6', 'Three sentences', paper(''.join(big(200, y, t, 29, INK, 'start') + ''.join(line([(200, y + d), (600, y + d)], 2, 'stroke="#9aa3b5"') for d in (34, 62)) for y, t in ((150, 'What I thought'), (280, 'What I saw'), (410, 'What I think the reason is')))) + pencil(690, 440))

# ---------- a1 ----------
save('setup.a1.0', 'The proton and its three quarks', packet(230, 400, 1.35) + bowl(570, 400, 1.2) + rect(-10, 400, 820, 20, '#a9794a', 0) + big(230, 465, 'the whole proton', 29) + big(230, 500, '1,000 grams', 27) + big(570, 465, 'its three quarks', 29) + big(570, 500, '2 teaspoons, 10 grams', 27))
b = packet(215, 370, .9) + bowl(590, 305, .8) + child(400, 530, 2.9, arms='') + line([(339, 281), (290, 340), (215, 378)], 22, f'stroke="{SKIN}"') + line([(461, 281), (510, 330), (590, 312)], 22, f'stroke="{SKIN}"') + big(160, 440, 'goes down', 27) + big(660, 375, 'feels like nothing', 27)
save('setup.a1.1', 'One in each hand', b)
b = scale(220, 480, 210) + child(220, 446, 2.1) + big(220, 530, '30 kilograms', 30) + rect(480, 330, 190, 120, '#e88f2a', 8) + ''.join(circ(520 + 37 * k, 420, 15, '#e8c48a') for k in range(4)) + big(575, 372, 'biscuits', 30) + big(575, 490, '300 grams:', 29) + big(575, 524, 'quarks and electrons', 27) + big(575, 200, '30 × 10 = 300', 38, TEAL)
save('setup.a1.2', 'How much of you is quarks?', b)
save('setup.a1.3', 'Draw and write', paper(packet(290, 380, .9) + bowl(510, 380, .8) + ''.join(line([(x, y), (x + 170, y)], 3, 'stroke="#9aa3b5"') for x in (205, 425) for y in (425, 460))) + pencil(690, 440))
b = packet(150, 300, .95) + big(150, 345, '1 kg of rice', 27) + f'<g transform="translate(400 240) rotate(-20)"><ellipse class="o" cx="-40" cy="0" rx="42" ry="27" fill="#cfd8e6"/>' + rect(0, -6, 120, 12, '#cfd8e6', 5) + '</g>' + big(400, 345, 'teaspoon', 27) + path('M570,210 Q590,290 650,290 Q710,290 730,210 Z', '#cfd8e6') + big(650, 345, 'small bowl', 27) + rect(300, 430, 200, 50, '#a8b0c0', 8) + rect(320, 412, 160, 18, '#dfe5f0', 6) + rect(365, 444, 70, 24, '#d6f0d0', 3) + big(400, 520, 'kitchen scale, if you have one', 27)
save('flow.a1', 'What you need', b)

# ---------- a2 ----------
HAND = [(300, 490), (292, 400), (262, 352), (236, 300), (252, 284), (284, 318), (306, 346), (308, 240), (316, 172), (336, 166), (344, 178), (352, 140), (372, 132), (384, 146), (392, 156), (412, 150), (424, 166), (428, 196), (446, 192), (456, 210), (456, 330), (448, 420), (442, 490)]
def inside(px, py):
    c = False
    for i in range(len(HAND)):
        (x1, y1), (x2, y2) = HAND[i], HAND[i - 1]
        if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1: c = not c
    return c
b = rect(180, 100, 360, 420, WHITE, 2) + ''.join(line([(x, 100), (x, 520)], 1.5, 'stroke="#9cc3e0"') for x in range(210, 540, 30)) + ''.join(line([(180, y), (540, y)], 1.5, 'stroke="#9cc3e0"') for y in range(130, 520, 30)) + poly(HAND, 'none')
for i in range(12):
    for j in range(14):
        x0, y0 = 180 + 30 * i, 100 + 30 * j; n = sum(inside(x0 + u * 5 + 2.5, y0 + v * 5 + 2.5) for u in range(6) for v in range(6))
        if n == 36: b += line([(x0 + 8, y0 + 16), (x0 + 13, y0 + 22), (x0 + 23, y0 + 8)], 3.5, f'stroke="{GL}"')
        elif 11 <= n <= 26: b += dot(x0 + 15, y0 + 15, 5, UP)
b += line([(590, 216), (597, 224), (610, 204)], 5, f'stroke="{GL}"') + big(680, 222, 'whole', 27) + dot(600, 290, 8, UP) + big(680, 300, 'half', 27) + big(660, 400, 'one square', 25) + big(660, 430, 'is 1 cm wide', 25)
save('setup.a2.0', 'Count the squares', b, 'Two halves make one whole square')
b = ''.join(arrow(x, 110, x + 4, 500, 4, '#d9781a', 15) for x in (90, 130, 170, 210, 250, 290)) + path('M50,330 q10,-26 40,-24 h170 q60,-2 90,12 q10,12 -14,16 l-80,6 q-40,24 -110,22 h-70 q-30,-4 -26,-32 z', SKIN) + ''.join(line([(x, 340), (x + 2, 500 - 12)], 4, 'stroke="#d9781a"') for x in (132, 172, 212)) + big(190, 540, 'your hand, palm up', 27)
save('setup.a2.1', 'One muon for each square in a minute', b + table(400, 150, (160, 190), [('time', 'muons'), ('1 minute', ''), ('1 hour', ''), ('1 day', '')], 74, fs=27) + big(575, 490, 'orange: muons', 27))
b = rect(-10, 80, 820, 440, '#cfe6f3', 0) + rect(-10, 490, 820, 120, '#b98a5e', 0) + big(620, 130, '15 kilometres up', 26) + line([(450, 142), (770, 142)], 3) + rect(200, 300, 330, 190, '#f7e6c2', 2) + poly([(170, 300), (365, 205), (560, 300)], '#c2604a') + child(360, 490, 1.15, arms='l') + line([(384, 393), (420, 385)], 12, f'stroke="{SKIN}"') + ''.join(arrow(x, 142, x2, 575, 5, '#d9781a') for x, x2 in ((470, 408), (600, 660), (120, 90))) + big(716, 400, 'through the', 24) + big(716, 432, 'roof and you', 24)
save('setup.a2.2', 'Where they come from', b)

# ---------- a3 ----------
def sit(x, y, c, s=1): return path(f'M{x-28},{y} q-8,-62 28,-66 q36,4 28,66 z', c) + path(f'M{x-34},{y+16} q34,-34 {68},0 z', '#3c4a72') + circ(x, y - 88, 24, SKIN) + path(f'M{x-25},{y-88} q0,-28 25,-28 q25,0 25,28 q-14,-14 -50,0 z', '#2b2320')
def rope(y, bumps, x0=130, x1=670, neg=()): return path(' '.join(f'{"M" if i == 0 else "L"}{x0 + (x1 - x0) * i / 200:.1f},{y - sum(h * math.exp(-((x0 + (x1 - x0) * i / 200 - c) / 24) ** 2) for c, h in bumps):.1f}' for i in range(201)), w=9, col='#a9794a')
save('setup.a3.0', 'One flick, one ripple', rect(-10, 395, 820, 215, '#e9d3a8', 0) + sit(95, 380, '#f08a4b') + sit(705, 380, '#4f9d78') + line([(105, 350), (135, 360)], 11, f'stroke="{SKIN}"') + line([(695, 350), (665, 360)], 11, f'stroke="{SKIN}"') + rope(360, [(330, 75)]) + arrow(375, 290, 460, 290) + big(400, 250, 'one ripple = one electron', 29) + big(400, 440, 'the rope = the electron field', 29))
b = ''.join(big(95, y - 18, t, 25) + big(95, y + 12, u, 25) for y, t, u in ((190, 'they', 'come'), (335, 'they', 'meet'), (480, 'they', 'go on'))) + rope(200, [(330, 55), (570, 55)], 180, 760) + arrow(365, 130, 410, 130) + arrow(535, 130, 490, 130) + rope(360, [(450, 110)], 180, 760) + rope(490, [(330, 55), (570, 55)], 180, 760) + arrow(290, 425, 245, 425) + arrow(612, 425, 657, 425)
save('setup.a3.1', 'Two ripples meet', b)
save('setup.a3.2', 'What you draw', paper(rope(220, [(400, 50)], 210, 590) + big(400, 270, '1 ripple, 1 rope', 29) + rope(400, [(310, 50), (490, 50)], 210, 590) + big(400, 450, '2 ripples, 1 rope', 29)) + pencil(700, 440))

# ---------- g1 ----------
def gcard(x, y, n, q, c, w=101, h=125, col=WHITE): return rect(x - w / 2, y - h / 2, w, h, c, 8) + big(x, y - 4, n, 23, col) + big(x, y + 32, q, 25, col)
U, D, E_, N_ = ('up', '+2/3', UP), ('down', '−1/3', DN), ('electron', '−1', EL, INK), ('neutrino', '0', '#c9cfdb', INK)
def gc(x, y, t): return gcard(x, y, t[0], t[1], t[2], col=t[3] if len(t) > 3 else WHITE)
b = ''.join(rect(270 - 4 * k, 130 - 4 * k, 90, 126, '#6a77b8', 8) for k in range(4)) + big(300, 290, 'draw pile', 27) + gc(490, 190, D) + big(490, 290, 'open pile', 27) + ''.join(gc(76 + 108 * i, 410, t) for i, t in enumerate((U, D, E_, U, N_, D, U)))
save('setup.g1.0', 'Seven cards each', b + big(400, 515, 'your hand: 7 cards', 29))
save('setup.g1.1', 'Lay down a proton', ''.join(gcard(180 + 145 * i, 270, *t, w=125, h=180) for i, t in enumerate((U, U, D))) + big(620, 255, '= +1', 46, TEAL) + big(620, 300, 'a proton', 29) + big(330, 430, '“Two-thirds, two-thirds, minus one-third”', 27))
save('setup.g1.2', 'Add an electron: hydrogen', ''.join(gcard(95 + 125 * i, 270, *t, w=110, h=165) for i, t in enumerate((U, U, D))) + big(440, 282, '+', 46) + gcard(535, 270, 'electron', '−1', EL, 120, 165, INK) + big(690, 265, '= 0', 46, TEAL) + big(690, 310, 'hydrogen', 28) + big(220, 400, 'proton: +1', 29) + big(535, 400, 'electron: −1', 29))

# ---------- p1 ----------
def poster(upto, car, hig, lst=False, s=.84):
    return rect(70, 70, 660, 500, WHITE, 4) + f'<g transform="translate(95 {80}) scale({s})">' + whole(upto, car, hig, True, 5, 112) + '</g>' + (big(260, 128, 'Our 17 particles', 31)) + (big(90, 520, 'What it can’t explain: gravity, dark matter,', 25, '#b3261e', 'start') + big(90, 550, 'mass of neutrinos, why there is matter', 25, '#b3261e', 'start') if lst else '')
for k, a in enumerate(((2, False, False), (4, False, False), (4, True, False), (4, True, True, True))): save(f'setup.p1.{k}', f'Day {k+1}', poster(*a))
b = f'<g transform="translate(20 40) scale(.72)">{poster(4, True, True, True)}</g>' + child(590, 530, 1.9, arms='r') + line([(552, 367), (500, 320)], 17, f'stroke="{SKIN}"') + child(712, 530, 2.15, '#8d6cc4') + path('M669,290 Q669,241 712,241 Q755,241 755,290 Q730,266 669,290 Z', '#d8dae2')
save('setup.p1.4', 'Day 5: explain it to someone', b)

# ---------- ch1 ----------
def plate(x, y, r=100): return circ(x, y, r, '#a8b0c0') + circ(x, y, r - 13, '#fbf6ea')
def p_coin(x, y, r=40): return circ(x, y, r, '#e6dcc4') + f'<circle cx="{x}" cy="{y}" r="{r-9}" fill="none" stroke="#bfb293" stroke-width="3"/>'
def p_cap(x, y, r=42): return poly([tuple(round(v, 1) for v in at(x, y, r if k % 2 else r - 7, k * 360 / 42)) for k in range(42)], '#e6dcc4')
def p_spoon(x, y): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="34" ry="52" fill="#e6dcc4"/><ellipse cx="{x}" cy="{y}" rx="22" ry="36" fill="#cdbf9c"/><ellipse cx="{x}" cy="{y}" rx="10" ry="18" fill="#b3a37c"/>'
b = ''.join(plate(x, 270) + f(x, 270) + big(x, 425, t, 27) for x, f, t in ((140, p_coin, 'print 1'), (400, p_cap, 'print 2'), (660, p_spoon, 'print 3')))
save('setup.ch1.0', 'What made these?', b, 'Darker flour means the print is deeper there')
b = plate(200, 270, 125) + p_cap(200, 270, 52) + rect(125, 330, 190, 34, '#f2d06b', 3) + ''.join(line([(140 + 16 * k, 330), (140 + 16 * k, 342 if k % 2 else 348)], 2.5) for k in range(11)) + big(200, 445, 'a hidden print', 28) + plate(580, 270, 150) + p_coin(520, 215, 32) + p_cap(630, 205, 36) + rect(540, 290, 60, 34, '#e6dcc4', 3) + circ(655, 300, 20, '#e6dcc4') + poly([(480, 275), (520, 285), (500, 320)], '#e6dcc4') + big(580, 470, 'your own prints', 28)
save('setup.ch1.1', 'Measure, and compare', b)
def lst(x, name, a): return rect(x, 120, 320, 340, WHITE, 6) + big(x + 160, 170, name, 29) + ''.join(big(x + 30, 240 + 75 * i, f'{i+1}.  {t}', 29, '#b3261e' if t == '?' else INK, 'start') for i, t in enumerate(a))
save('setup.ch1.2', 'Two readers, two lists', lst(60, 'first reader', ('coin', 'bottle cap', 'spoon')) + lst(420, 'second reader', ('coin', 'small lid', 'spoon')) + f'<rect x="75" y="270" width="650" height="62" rx="10" fill="none" stroke="#b3261e" stroke-width="5"/>', 'They don’t agree on print 2, so look at it again')
b = plate(100, 185, 62) + plate(145, 208, 62) + plate(190, 231, 62) + plate(235, 254, 62) + big(165, 360, '4 plates', 27) + path('M360,300 h110 l10,-150 h-130 z', '#f3e6c4') + big(415, 240, 'atta', 30) + big(415, 360, 'flour', 27) + circ(590, 200, 28, '#d9b64a') + p_cap(665, 205, 30) + f'<g transform="translate(640 285) rotate(-15)"><ellipse class="o" cx="-50" cy="0" rx="26" ry="17" fill="#cfd8e6"/>' + rect(-24, -5, 100, 10, '#cfd8e6', 4) + '</g>' + big(640, 360, '3 things to hide', 27) + rect(120, 430, 220, 40, '#f2d06b', 3) + ''.join(line([(134 + 20 * k, 430), (134 + 20 * k, 446)], 3) for k in range(10)) + big(230, 520, 'ruler', 27) + paper('', 480, 410, 90, 90) + pencil(640, 455) + big(590, 540, 'paper and pencil', 27)
save('flow.ch1', 'What you need', b)

# ---------- the story, and flashcards ----------
save('story.3', 'A track under the microscope', circ(400, 310, 215, '#ddd8c6') + track(205, 270, 390, 42, 12, 4), 'A thin line of small dark specks')
b = ''
for y, n, v, w, c in ((170, 'electron', 'half', 2, EL), (290, 'down quark', 'about 5', 5, DN), (410, 'proton', 'about 938', 470, PRO)): b += big(210, y + 11, n, 29, INK, 'end') + rect(235, y - 24, w, 48, c, 1) + (big(470, y + 11, v, 30) if w > 99 else big(255 + w, y + 11, v, 30, INK, 'start'))
save('term.13', 'Mass in MeV', b, 'MeV is a tiny unit for the mass of particles')
b = circ(400, 310, 170, '#ffffff') + ''.join(circ(400 + x, 310 + y, 13, c) for x, y, c in ((-10, -8, UP), (11, -6, NEU), (0, 13, UP))) + ''.join(circ(*map(round, at(400, 310, 135, d)), 13, EL) for d in (60, 210, 300)) + arrow(90, 260, 720, 260, 7, '#6b7488') + big(165, 235, 'neutrino', 30)
save('term.14', 'Right through an atom', b)
save('term.16', 'Three families', matter(165, 150) + ''.join(big(240 + 160 * k, 130, f'family {k+1}', 28) for k in range(3)))
b = rect(-10, 80, 820, 110, '#2a2f55', 0) + rect(-10, 190, 820, 330, '#cfe6f3', 0) + rect(-10, 520, 820, 90, '#9cc07f', 0) + big(600, 130, 'space', 30, WHITE) + big(660, 240, 'air', 30)
for x0 in (180, 430): b += arrow(x0 - 70, 90, x0 - 4, 226, 7, WHITE) + star(x0, 236, 20) + ''.join(arrow(x0, 240, x0 + d, y, 4, '#d9781a', 14) for d, y in ((-110, 430), (-50, 512), (10, 512), (70, 512), (130, 440)))
save('term.18', 'Cosmic rays hit the air', b + big(400, 565, 'White: cosmic rays. Orange: new particles', 26))
save('term.26', 'A value at every place', room(), 'The temperature in a room is a field')
b = ''
for i, (n, w, t, c) in enumerate((('photon', 0, 'no mass', GL), ('electron', 8, 'a small mass', EL), ('W particle', 280, 'a big mass', HIG))): y = 180 + 110 * i; b += big(230, y + 11, n, 31, INK, 'end') + line([(260, y - 38), (260, y + 38)], 5) + (rect(262, y - 24, w, 48, c, 3) if w else '') + big(262 + w + 22, y + 10, t, 29, INK, 'start')
save('term.29', 'How much they act with the Higgs field', b, 'Not to scale')
save('term.39', 'Space between the Sun and the Earth', sun(130, 300, 75) + circ(690, 300, 26, '#6fb0d8') + arrow(400, 250, 260, 250) + arrow(400, 250, 645, 250) + big(450, 225, 'space', 34) + big(130, 450, 'Sun', 29) + big(690, 450, 'Earth', 29), 'Not to scale: the real gap is far bigger')

# ---------- what you need, for e1 and a2 ----------
def ruler(x, y): return rect(x, y, 260, 46, '#f2d06b', 3) + ''.join(line([(x + 15 + 23 * k, y), (x + 15 + 23 * k, y + (22 if k % 5 == 0 else 14))], 3) for k in range(11))
save('flow.e1', 'What you need', ''.join(rect(90 + 88 * (k % 3), 130 + 120 * (k // 3), 76, 104, WHITE, 5) for k in range(6)) + big(216, 400, '6 small paper cards', 27) + pencil(510, 190, -15).replace('#f2b632', UP) + pencil(660, 190, -15).replace('#f2b632', DN) + big(585, 265, 'red and blue pencil', 27) + rect(510, 300, 150, 190, WHITE, 3) + line([(510, 340), (660, 340)], 3) + line([(560, 300), (560, 490)], 3) + line([(610, 300), (610, 490)], 3) + big(585, 535, 'paper for the table', 27))
save('flow.a2', 'What you need', rect(80, 130, 300, 300, WHITE, 3) + ''.join(line([(80 + 30 * k, 130), (80 + 30 * k, 430)], 1.5, 'stroke="#7fa8d0"') + line([(80, 130 + 30 * k), (380, 130 + 30 * k)], 1.5, 'stroke="#7fa8d0"') for k in range(1, 10)) + big(230, 475, 'squared paper', 28) + big(230, 510, '(1 centimetre squares)', 25) + pencil(590, 190, -15) + big(590, 265, 'pencil', 28) + ruler(465, 340) + big(595, 430, 'ruler, if the', 27) + big(595, 464, 'paper is plain', 27))
# ---------- flashcards with the electrons as a cloud, and energy ----------
def cloud(x, y, R, n=420, r=3.5):
    G = random.Random(5); b = ''
    for _ in range(n): d = min(abs(G.gauss(0, R * .42)), R); b += dot(*(round(v, 1) for v in at(x, y, d, G.uniform(0, 360))), r, '#e0a82e')
    return b
b = path('M110,170 L320,170 L290,470 L140,470 Z', '#e8f4fb') + path('M115,225 L314,225 L290,470 L140,470 Z', '#8fcdec') + dashed([(235, 330), (415, 200)]) + dashed([(235, 340), (420, 420)])
b += dot(232, 335, 5) + circ(560, 310, 165, WHITE) + cloud(560, 310, 150, 320, 3) + circ(560, 310, 9, UP) + big(215, 520, 'water', 28) + big(560, 520, 'one atom', 28)
save('term.0', 'Zooming into water', b, 'Yellow dots: where the electrons may be')
b = cloud(330, 310, 225) + circ(330, 310, 12, UP) + arrow(610, 310, 352, 310)
save('term.1', 'The centre of an atom', b + big(690, 320, 'nucleus', 32), 'Yellow dots: where the electrons may be. Not to scale.')
b = cloud(330, 310, 225) + circ(330, 310, 12, UP) + ball(440, 210, 24, EL, '−1', 26) + arrow(600, 190, 472, 206) + big(695, 198, 'electron', 32)
save('term.4', 'An electron', b, 'Yellow dots: where it may be')
b = rect(30, 100, 360, 390, WHITE, 10) + rect(410, 100, 360, 390, WHITE, 10) + circ(190, 260, 48, '#b3322b') + path('M175,216 Q200,260 175,304', w=4, col=WHITE) + ''.join(line([(70, y), (125, y)], 5) for y in (230, 260, 290)) + arrow(255, 260, 350, 260)
b += big(210, 410, 'A flying ball', 28) + big(210, 446, 'has energy.', 28)
b += circ(450, 260, 24, SKIN) + circ(730, 260, 24, SKIN) + f'<rect x="452" y="240" width="276" height="40" rx="20" fill="none" stroke="{UP}" stroke-width="9"/>' + arrow(500, 210, 455, 210) + arrow(680, 210, 725, 210) + big(590, 410, 'A stretched rubber band', 27) + big(590, 446, 'holds energy inside.', 27)
save('term.12', 'Energy', b)

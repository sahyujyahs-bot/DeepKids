"""The pictures of sci.the-very-small.unfinished-theories.L5: the cards, every step of the activities, the story and the flashcards.
python3 app/build/drawings_py/rw_unfinished_theories_L5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py (the g1.* ones are the fronts of the size cards). Everywhere: dashed = guessed, full = known."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, ant
from l45_h4 import rect, path, dashed, mango
from l5_two_strands import big, TEAL
from people_scene import person as people
O = sys.argv[1]
RED, BLUE, GREEN, AMB, WHITE, NIGHT = '#d23c2a', '#2f6fb5', '#3f8f4f', '#f2b32a', '#ffffff', '#1e2340'
GREY, WOOD, SKY, SAND, PURPLE, SKIN = '#c3c9d6', '#d9a86a', '#cfe8f5', '#ecd3a0', '#b9a3e3', '#a8703f'
def light(x, y, t, size=29, col=WHITE, a='middle'): return big(x, y, t, size, col, a).replace('stroke-width:', 'stroke:none;stroke-width:')  # on the night sky
def save(key, title, body, foot=None, night=False):
    t = big(400, 52, title, 34 if len(title) < 40 else 29) if title else ''
    f = (light(400, 578, foot, 25) if night else big(400, 578, foot, 27 if len(foot) < 52 else 24, TEAL)) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(body + t + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def ring(x, y, r, col='#8a93a8', w=4, dash='9 9'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>'
def at(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))
def curve(fn, x0, x1, n=120, w=5, col=INK, dash=None):
    d = ' '.join(f'{"M" if i == 0 else "L"}{x0 + (x1 - x0) * i / n:.1f},{fn(x0 + (x1 - x0) * i / n):.1f}' for i in range(n + 1))
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def param(fn, n=140, w=5, col=INK, dash=None, fill='none'):
    d = ' '.join('%s%.1f,%.1f' % ('M' if i == 0 else 'L', *fn(i / n)) for i in range(n + 1))
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def cloud(cx, cy, n, s, seed=1, c='#5b48b8', r=4):
    R = random.Random(seed); b = ''
    for _ in range(n):
        x, y = R.gauss(cx, s), R.gauss(cy, s * .8)
        if math.hypot(x - cx, y - cy) < 2.4 * s: b += dot(round(x, 1), round(y, 1), r, c)
    return b
def earth(x, y, r): return circ(x, y, r, '#4aa3df') + g(path('M-50,-40 q25,-30 45,-5 q0,30 -20,45 q-30,-5 -25,-40z', '#6fbf4a') + path('M15,10 q30,-15 40,10 q-5,35 -25,40 q-20,-15 -15,-50z', '#6fbf4a'), x, y, r / 80)
def moon(x, y, r): return circ(x, y, r, '#dfe3ea') + dot(x - r * .3, y - r * .2, r * .17, '#b9c0cc') + dot(x + r * .3, y + r * .25, r * .22, '#b9c0cc')
def sun(x, y, r): return circ(x, y, r, '#ffd23f')
def galaxy(x, y, s=1, rot=-20, c='#f2c14e'): return g(el(0, 0, 70, 24, '#e8dcf7') + el(0, 0, 44, 13, '#f8e6b0') + el(0, 0, 18, 9, c), x, y, s, rot)
def dish(x, y, t, w=180, h=70, f=WHITE, fs=27):
    ls = t.split('|'); return rect(x - w / 2, y - h / 2, w, h, f, 12) + ''.join(big(x, y + fs * .36 + (k - (len(ls) - 1) / 2) * fs * 1.15, s, fs) for k, s in enumerate(ls))
def dbox(x, y, t, w=180, h=70, fs=27): return rect(x - w / 2, y - h / 2, w, h, '#fffdf5', 12, 'stroke-dasharray="10 9"') + big(x, y + fs * .36, t, fs)
def q(x, y, s=70): return big(x, y, '?', s, RED)
def person(x, y, s=1, face=1, shirt='#d9622b', hair=True, arm=None):
    """side view, standing, feet at y; face 1 looks right; arm=(dx,dy) is where the hand is, from the shoulder"""
    b = line([(-9, -70), (-11, -4), (4, -4)], 13, f'stroke="{INK}"') + line([(9, -70), (11, -4), (26, -4)], 13, f'stroke="{INK}"')
    b += path('M-24,-60 L-19,-170 Q0,-184 19,-170 L26,-60 Z', shirt)
    if hair: b += path('M-4,-238 Q-44,-236 -36,-190 Q-40,-160 -30,-140 Q-20,-150 -18,-180 Z', INK)
    b += circ(2, -206, 28, SKIN) + path('M26,-222 Q10,-246 -14,-234 Q-34,-220 -26,-194 Q-8,-206 0,-222 Z', INK) + dot(18, -208, 3.5)
    if arm: b += line([(0, -158), arm], 13, f'stroke="{SKIN}"')
    return f'<g transform="translate({x} {y}) scale({s * face} {s})">{b}</g>'
def hand(x, y, s=1, rot=0): return g(path('M-120,-22 L-20,-26 Q30,-34 50,-14 Q56,-2 40,2 L10,4 Q44,10 34,22 Q0,34 -40,26 L-120,24 Z', SKIN), x, y, s, rot)
def photo(x, y, w, h, kind=0):
    return rect(x, y, w, h, '#a9d8ef', 3) + path(f'M{x},{y+h} L{x},{y+h*.65} Q{x+w*.3},{y+h*.4} {x+w*.55},{y+h*.62} T{x+w},{y+h*.55} L{x+w},{y+h}Z', '#7dbb5c') + circ(x + w * .75, y + h * .25, min(w, h) * .11, '#ffd23f')
def paper(x, y, w, h, f='#f2eee2', shiny=False):
    b = rect(x, y, w, h, f, 3) + photo(x + w * .1, y + h * .1, w * .8, h * .45)
    return b + ''.join(line([(x + w * .1, y + h * k), (x + w * .9, y + h * k)], 3, 'stroke="#9aa3b5"') for k in (.66, .76, .86)) + (line([(x + w * .18, y + h * .5), (x + w * .42, y + h * .14)], 9, 'stroke="#ffffff"') if shiny else '')
def phone(x, y, w, h, scr=WHITE): return rect(x, y, w, h, '#39405f', w * .12) + rect(x + w * .07, y + h * .06, w * .86, h * .88, scr, 5)
def pencil(x, y, s=1, rot=-30): return g(rect(-70, -11, 110, 22, AMB, 2) + poly([(40, -11), (72, 0), (40, 11)], '#f4dcb4') + poly([(61, -4), (72, 0), (61, 4)], INK) + rect(-84, -11, 16, 22, '#e88', 3), x, y, s, rot)
def ruler(x, y, w=300, cm=10, h=46, rot=0):
    b = rect(0, 0, w, h, '#f6e07a', 4)
    for k in range(cm * 10 + 1):
        X = 10 + (w - 20) * k / (cm * 10)
        if w / cm >= 40 or k % 10 == 0: b += line([(X, 0), (X, 22 if k % 10 == 0 else 15 if k % 5 == 0 else 9)], 2)
    return g(b, x, y, 1, rot)
def book(x, y, w=110, n=3, f=('#c55a4a', '#4a7fb5', '#5f9e57', '#d9a441')): return ''.join(rect(x, y - 24 * (k + 1), w, 24, f[k % 4], 4) for k in range(n))
def size_card(x, y, top, pic='', w=120, h=150, f=WHITE, fs=30): return rect(x - w / 2, y - h / 2, w, h, f, 10) + pic + (big(x, y + fs * .36, top, fs) if top else '')
def sup(x, y, n, fs=34, col=INK): return big(x - fs * .35, y, '10', fs, col) + big(x + fs * .3, y - fs * .42, str(n).replace('-', '−'), fs * .62, col, 'start')
def wire(x, y, r, amp, n, col=RED, w=6): return param(lambda t: at(x, y, r + amp * math.sin(2 * math.pi * n * t), 360 * t), 200, w, col)
def crystal(x, y, s=1, op=1): return f'<g opacity="{op}">' + g(poly([(0, -34), (26, -6), (0, 36), (-26, -6)], '#8fd3ee') + line([(-26, -6), (26, -6)], 3), x, y, s) + '</g>'
def tick(x, y, s=12): return line([(x - s, y), (x - s * .25, y + s * .8), (x + s, y - s * .9)], 6, f'stroke="{GREEN}"')
def satellite(x, y, s=1): return g(rect(-90, -18, 60, 36, '#4a7fb5', 3) + rect(30, -18, 60, 36, '#4a7fb5', 3) + rect(-30, -28, 60, 56, AMB, 6), x, y, s)
def clock(x, y, r=40, h=-60, m=90): return circ(x, y, r, WHITE) + line([(x, y), at(x, y, r * .5, h)], 6) + line([(x, y), at(x, y, r * .75, m)], 4)
def lander(x, y, s=1): return g(path('M-26,10 L-18,-22 L18,-22 L26,10 Z', AMB) + line([(-22, 10), (-36, 32)], 5) + line([(22, 10), (36, 32)], 5) + rect(-30, -36, 60, 14, '#4a7fb5', 2), x, y, s)
# ------------------------------------------------------------------ opening
b = f'<rect width="800" height="600" fill="{NIGHT}"/>' + ''.join(dot(random.Random(k).uniform(10, 790), random.Random(k + 99).uniform(70, 590), 2, '#fff') for k in range(60))
for k in (0, 1, 2): b += param(lambda t, k=k: (200 - 30 * k - 0 + (95 + 42 * k) * math.cos(2 * math.pi * t) + 30 * k, 340 + (80 + 26 * k) * math.sin(2 * math.pi * t)), 120, 4, '#f2b32a')
b += param(lambda t: (379 + 241 * t, 340 - 150 * math.sin(math.pi * t * .62) - 25 * t), 80, 4, '#f2b32a') + ''.join(param(lambda t, k=k: (660 + (48 + 20 * k) * math.cos(2 * math.pi * t), 230 + (44 + 16 * k) * math.sin(2 * math.pi * t)), 90, 3, '#f2b32a') for k in (0, 1))
b += earth(200, 340, 55) + moon(660, 230, 30) + lander(500, 188, .8) + light(200, 530, 'Earth') + light(660, 335, 'Moon') + light(500, 130, 'Chandrayaan-3')
save('hook', None, b + light(400, 52, 'Round the Earth, across, round the Moon', 30), 'not to scale', True)
b = phone(70, 200, 150, 270, '#dcebc4') + line([(95, 420), (140, 330), (195, 250)], 12, 'stroke="#ffffff"') + circ(140, 330, 13, BLUE) + rect(330, 395, 110, 80, '#4a5374', 6) + big(385, 445, 'chip', 28, WHITE).replace('stroke:#fff6e0', 'stroke:none') + satellite(385, 200, 1)
b += arrow(325, 430, 232, 400) + arrow(325, 230, 232, 290) + dish(630, 200, 'theory of|gravity', 210, 100, '#f8d9a0') + dish(630, 435, 'quantum|theory', 210, 100, '#cfe3f8') + line([(480, 200), (520, 200)], 5) + line([(450, 435), (520, 435)], 5) + line([(630, 255), (630, 285)], 5) + line([(630, 350), (630, 380)], 5) + q(630, 342, 56)
save('summary', 'One phone, two theories', b, 'How do the two fit together? Nobody knows yet.')
# ------------------------------------------------------------------ cards
b = rect(60, 90, 30, 205, '#f2b873', 10) + rect(60, 305, 30, 215, '#8fc0ea', 10) + line([(330, 90), (330, 525)], 7)
for y, t, p in ((120, 'galaxy', galaxy(430, 120, .8)), (200, 'Earth', earth(430, 200, 33)), (290, 'you', person(430, 332, .34)), (385, 'atom', cloud(430, 385, 90, 13, 3) + dot(430, 385, 5, RED)), (480, 'proton', circ(430, 480, 9, RED))):
    b += line([(315, y), (345, y)], 6) + p + big(520, y + 10, t, 30, INK, 'start')
save('expl.0.0', 'From huge to tiny', b + big(200, 180, 'general', 30) + big(200, 215, 'relativity', 30) + big(200, 410, 'quantum', 30) + big(200, 445, 'theory', 30), 'not to scale')
b = rect(30, 90, 350, 430, '#eef3fb', 14) + rect(420, 90, 350, 430, '#eef3fb', 14) + cloud(205, 250, 170, 42, 5) + circ(205, 250, 15, RED) + big(205, 130, 'inside an atom', 29) + arrow(75, 400, 345, 400, 22, RED) + big(205, 445, 'electric pull', 28) + big(210, 494, 'gravity: nearly nothing', 24)
b += big(595, 130, 'Earth and Moon', 29) + earth(510, 250, 55) + moon(705, 250, 20) + arrow(460, 400, 735, 400, 22, BLUE) + big(595, 445, 'gravity', 28) + big(600, 494, 'electric pull: none', 24)
save('expl.0.1', 'What counts here?', b)
def ball():
    b = circ(400, 330, 215, '#cfe8f5') + param(lambda t: (400 - 215 * math.cos(math.pi * t), 330 + 55 * math.sin(math.pi * t)), 60, 4, INK)
    for sx in (-1, 1): b += param(lambda t, sx=sx: (400 + sx * 75 * math.cos(math.pi / 2 * t), 380 - 250 * math.sin(math.pi / 2 * t)), 60, 6, RED)
    return b
b = ball() + g(ant(), 322, 340, .3, 86) + g(ant(), 478, 340, .3, 94) + dot(400, 130, 9, RED) + big(545, 110, 'they meet here', 27, INK, 'start') + line([(415, 126), (535, 104)], 3) + big(400, 440, 'start side by side', 27)
save('expl.1.0', 'Two ants, both going straight', b)
b = f'<rect width="800" height="600" fill="{NIGHT}"/>' + sun(400, 330, 60) + earth(110, 430, 40) + circ(700, 150, 9, WHITE) + ring(700, 62, 9, '#fff', 3, '4 4') + param(lambda t: ((1 - t) ** 2 * 700 + 2 * t * (1 - t) * 395 + t * t * 148, (1 - t) ** 2 * 150 + 2 * t * (1 - t) * 198 + t * t * 412), 80, 5, '#ffd23f') + f'<line x1="148" y1="412" x2="690" y2="68" stroke="#fff" stroke-width="3" stroke-dasharray="8 9"/>'
save('expl.1.1', None, b + light(400, 435, 'Sun') + light(110, 510, 'Earth') + light(675, 222, 'where the star is', 27) + light(535, 50, 'where it seems to be', 27))
b = satellite(190, 170, 1.1) + clock(190, 260, 40, -90, 30) + earth(190, 480, 70) + path('M0,0', WHITE) + clock(310, 440, 32, -90, 0) + big(190, 110, 'up here', 27) + big(345, 395, 'on the ground', 25)
b += rect(470, 110, 300, 380, WHITE, 12) + big(620, 155, 'in one day', 27) + big(500, 215, 'weaker gravity', 25, INK, 'start') + big(740, 255, '+45', 36, GREEN, 'end') + big(500, 305, 'it moves fast', 25, INK, 'start') + big(740, 345, '−7', 36, RED, 'end') + line([(500, 370), (740, 370)], 4) + big(500, 425, 'ahead by', 27, INK, 'start') + big(740, 430, '38', 44, TEAL, 'end')
save('expl.2.0', 'A clock on a satellite runs fast', b, 'The numbers are millionths of a second.')
b = satellite(170, 160, 1.1) + phone(590, 270, 80, 150, '#dcebc4') + arrow(260, 190, 570, 320, 6, BLUE) + big(470, 215, 'signal', 28) + rect(70, 440, 660, 90, WHITE, 12) + big(400, 497, '38 × 300 metres = 11,400 metres', 34)
save('expl.2.1', 'How far is the satellite?', b, 'One millionth of a second is 300 metres of distance.')
b = rect(90, 440, 110, 80, WOOD, 6) + big(145, 490, 'laser', 26) + rect(200, 462, 480, 34, GREY, 6) + rect(128, 150, 34, 290, GREY, 6) + arrow(700, 479, 760, 479, 6, RED) + arrow(145, 105, 145, 142, 6, BLUE) + big(450, 440, 'this tunnel gets longer', 27, RED) + big(200, 260, 'this one', 27, BLUE, 'start') + big(200, 295, 'gets shorter', 27, BLUE, 'start')
for k in range(3): b += param(lambda t, k=k: (560 + 60 * k + 25 * math.sin(2 * math.pi * t), 110 + 230 * t), 50, 5, PURPLE)
save('expl.2.2', 'A ripple in space goes by', b + big(620, 395, 'ripple', 26), 'Each tunnel is 4 kilometres long.')
b = g(rect(-20, 0, 40, 60, '#8a93a8', 5) + circ(0, -30, 38, '#f6e6a0'), 150, 330) + big(150, 440, 'a very dim lamp', 27) + rect(360, 110, 380, 380, NIGHT, 8)
for x, y in ((430, 180), (610, 150), (520, 270), (680, 330), (450, 410), (590, 430), (660, 220)): b += dot(x, y, 8, '#ffe27a') + dot(x, y, 4, '#fff')
save('expl.3.0', 'Dim light arrives in single dots', b + big(550, 530, 'what the camera records', 27), 'one dot = one photon')
b = ''
for k, (x, y) in enumerate(((90, 440), (250, 330), (410, 180))): b += rect(x, y, 160, 500 - y, '#e7b866', 2) + big(x + 80, y + 46, f'step {k+1}', 27)
b += circ(490, 160, 18, RED) + circ(330, 310, 18, RED) + param(lambda t: (470 - 120 * t, 150 + 140 * t - 45 * math.sin(math.pi * t)), 40, 5, RED, '9 9') + arrow(356, 268, 346, 290, 5, RED) + param(lambda t: (585 + 125 * t, 330 + 16 * math.sin(6 * math.pi * t)), 80, 5, AMB) + arrow(715, 330, 745, 330, 5, AMB)
b += big(670, 290, 'photon', 28) + big(560, 130, 'electron', 28, INK, 'start')
save('expl.3.1', 'The electron drops one step', b, 'It can stand on a step, but never in between.')
b = rect(60, 260, 120, 80, GREY, 10) + big(120, 310, 'source', 27) + rect(640, 100, 30, 400, '#6b7390', 4) + ''.join(f'<line x1="185" y1="300" x2="625" y2="{y}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 10"/>' + circ(640, y, 13, RED) + big(700, y + 11, n, 32, INK, 'start') for n, y in (('2', 270), ('1', 150), ('3', 420))) + big(655, 540, 'screen', 27)
save('expl.4.0', 'Three electrons, all sent the same way', b)
b = rect(40, 100, 340, 380, '#f3effc', 14) + rect(420, 100, 340, 380, '#f3effc', 14) + cloud(125, 280, 110, 26, 2) + cloud(295, 280, 110, 26, 9) + big(125, 390, 'here', 30) + big(295, 390, 'there', 30) + big(210, 150, 'before measuring', 28) + circ(675, 280, 14, '#5b48b8') + ring(505, 280, 14) + big(505, 390, 'here', 30) + big(675, 390, 'there', 30) + big(590, 150, 'after measuring', 28)
save('expl.4.1', 'One electron', b + big(210, 450, 'a mix', 28, TEAL) + big(590, 450, 'one place', 28, TEAL))
b = rect(40, 100, 410, 340, '#eef3fb', 12) + big(245, 490, '17 kinds of particles', 29)
for k in range(17): b += rect(72 + (k % 6) * 60, 130 + (k // 6) * 98, 48, 78, ('#f3a08f', '#9cc4ec', '#a9d8a0')[k // 6], 6)
for k, t in enumerate(('electromagnetic', 'strong', 'weak')): b += dish(625, 135 + 85 * k, t, 260, 66, '#a9d8a0')
save('expl.4.2', 'The Standard Model', b + dbox(625, 465, 'gravity  ?', 260, 80, 30) + big(625, 400, 'left outside', 27, RED))
def dipnet(x0, x1, y, dips, dash=None, col=INK, n=4):
    b = ''
    for k in range(n): b += curve(lambda x, k=k: y + k * 24 + sum(a * math.exp(-((x - c) / 48) ** 2) for c, a in dips) * (1 - .0 * k), x0, x1, 120, 4, col, dash)
    return b
b = dipnet(90, 710, 200, [(400, 130)]) + circ(400, 305, 24, RED) + big(600, 400, 'space bends round it', 28) + big(400, 510, 'one mass, one place, one dip', 29)
save('expl.5.0', 'For Einstein’s theory', b)
b = dipnet(60, 740, 130, [(240, 90)], '4 10', RED, 2) + dipnet(60, 740, 130, [(560, 90)], '14 9', BLUE, 2) + q(400, 320, 110) + cloud(240, 410, 110, 24, 2) + cloud(560, 410, 110, 24, 9) + big(240, 500, 'here', 31) + big(560, 500, 'there', 31) + big(400, 420, 'one electron', 27)
save('expl.5.1', 'Where does space bend now?', b, 'Dotted: a dip here. Dashed: a dip there.')
b = line([(80, 500), (740, 500)], 5)
for k, h in enumerate((60, 120, 210, 330)): b += rect(110 + 120 * k, 500 - h, 80, h, '#f3a08f', 4) + big(150 + 120 * k, 538, str(k + 1), 30)
b += path('M590,500 L590,150 L605,162 L620,148 L640,164 L655,150 L670,160 L670,500 Z', RED) + arrow(630, 138, 630, 80, 7, INK) + big(630, 538, '5', 30)
save('expl.5.2', 'The total never settles', b, 'how many parts we have added')
b = rect(30, 90, 740, 205, '#eef3fb', 12) + rect(30, 315, 740, 205, '#eef3fb', 12)
b += circ(140, 195, 60, '#ffb347') + arrow(225, 195, 290, 195) + circ(365, 195, 32, '#ff8f5a') + arrow(425, 195, 490, 195) + dot(560, 195, 7) + big(680, 205, 'black hole', 27)
b += ''.join(galaxy(90 + 75 * (k % 3) + 20 * (k // 3), 370 + 48 * (k // 3), .4, 20 * k) for k in range(8)) + arrow(300, 415, 365, 415) + ''.join(galaxy(415 + 22 * (k % 3), 395 + 18 * (k // 3), .18, 20 * k) for k in range(8)) + arrow(490, 415, 540, 415) + dot(585, 415, 7) + big(685, 405, 'the first', 27) + big(685, 438, 'moment', 27)
save('expl.6.0', 'Very heavy and very tiny', b, 'For the universe we go backwards in time here.')
b = ''
for x, s, t, n in ((115, 130, '1 litre', '10'), (300, 72, 'a tenth', '100'), (475, 40, 'a hundredth', '1,000')): b += rect(x - s / 2, 330 - s, s, s, '#9cc4ec', 5) + big(x, 150, '10 kg', 29) + big(x, 375, t, 27) + big(x, 460, n, 40, RED)
b += dot(675, 326, 4) + big(675, 150, '10 kg', 29) + big(675, 375, 'no room', 27) + big(675, 465, '?', 54, RED) + big(400, 520, 'kilograms in each litre', 28)
save('expl.6.1', 'The same mass in less and less room', b)
b = f'<rect width="800" height="600" fill="#cfe8f5"/><rect y="400" width="800" height="200" fill="#4a8fc0"/>' + path('M150,360 L650,360 L610,440 L200,440 Z', '#2b3350') + rect(215, 310, 380, 50, WHITE, 4) + rect(260, 268, 280, 42, WHITE, 4) + ''.join(circ(240 + 40 * k, 335, 8, '#4a7fb5') for k in range(9)) + rect(330, 180, 46, 88, '#d9622b', 4) + rect(430, 180, 46, 88, '#d9622b', 4) + param(lambda t: (350 - 190 * t, 165 - 40 * t + 14 * math.sin(7 * t)), 40, 16, '#aab2c2')
b += big(135, 500, 'India', 31) + big(665, 500, 'England', 31) + arrow(200, 490, 585, 490, 5)
save('expl.7.0', 'Summer 1930, on the way to England', b)
def star(x, r, f, out): return circ(x, 290, r, f) + ''.join(arrow(*at(x, 290, r + 62, a), *at(x, 290, r + 14, a), 6, BLUE) + arrow(*at(x, 290, r * .25, a + 45), *at(x, 290, r * .85, a + 45), 6, RED) for a in (0, 90, 180, 270))
b = star(205, 110, '#ffd76a', 1) + star(600, 75, '#eef6ff', 1) + ''.join(dot(600 + 15 * (i - 3), 290 + 15 * (j - 3), 4, '#5b48b8') for i in range(7) for j in range(7) if math.hypot(i - 3, j - 3) < 3.6)
save('expl.7.1', None, b + big(205, 55, 'a burning star', 30) + big(600, 55, 'a white dwarf', 30) + big(205, 520, 'heat pushes out', 28, RED) + big(600, 480, 'packed electrons', 28, RED) + big(600, 513, 'push out', 28, RED), 'Blue arrows: gravity squeezes in.')
b = line([(80, 330), (740, 330)], 7) + ''.join(line([(110 + 300 * (m - .5) , 318), (110 + 300 * (m - .5), 342)], 5) + big(110 + 300 * (m - .5), 385, str(m), 28) for m in (.5, 1.0, 1.5, 2.0, 2.5)) + line([(380, 250), (380, 350)], 8, f'stroke="{RED}"') + big(380, 235, '1.4 Suns', 32, RED) + circ(200, 250, 38, '#eef6ff') + big(200, 190, 'stays a white dwarf', 27) + arrow(560, 190, 560, 228, 6) + arrow(560, 302, 560, 268, 6) + arrow(515, 248, 538, 248, 6) + arrow(605, 248, 582, 248, 6) + dot(560, 248, 9) + big(600, 170, 'goes on falling in', 27)
save('expl.7.2', 'How heavy is the dead star?', b + big(400, 440, 'mass, counted in Suns', 28))
b = dish(130, 480, 'electricity', 190, 66, '#cfe3f8') + dish(350, 480, 'magnetism', 190, 66, '#cfe3f8') + dish(560, 480, 'weak force', 180, 66, '#cfe3f8') + dish(240, 345, 'electromagnetism', 270, 66, '#a9d8a0') + dish(400, 215, 'both in one', 220, 66, '#a9d8a0') + line([(130, 447), (215, 378)], 6) + line([(350, 447), (265, 378)], 6) + line([(240, 312), (370, 248)], 6) + line([(560, 447), (430, 248)], 6)
b += dbox(680, 300, 'strong  ?', 170, 66) + dbox(660, 120, 'gravity  ?', 190, 66) + dashed([(510, 200), (600, 280)], INK, 5) + dashed([(470, 182), (565, 135)], INK, 5)
save('expl.8.0', 'What has been joined, and what not yet', b, 'full line: joined and tested     dashed: a hope')
b = f'<rect width="800" height="600" fill="#cfe8f5"/><rect y="170" width="800" height="430" fill="#a87f5a"/>' + rect(370, 170, 60, 320, '#3a3f55', 0) + rect(370, 430, 250, 80, '#3a3f55', 0) + rect(460, 445, 130, 55, AMB, 4) + big(525, 482, 'detector', 26) + path('M330,170 L400,80 L470,170', 'none', 8) + arrow(200, 190, 200, 500, 5) + arrow(200, 480, 200, 180, 5) + big(185, 345, 'more than', 27, INK, 'end') + big(185, 378, '2 kilometres', 27, INK, 'end') + big(640, 330, 'rock', 32)
for x in (560, 640, 720): b += arrow(x, 80, x - 15, 190, 4, RED)
save('expl.8.1', None, b + big(620, 60, 'particles from space', 27, RED) + big(205, 60, 'Kolar Gold Fields', 29))
b = rect(70, 130, 600, 50, '#9cc4ec', 3) + sup(720, 168, 0, 38) + big(370, 165, 'one metre', 28) + rect(70, 270, 60, 50, '#9cc4ec', 3) + sup(200, 308, -1, 38) + big(290, 306, 'a tenth of a metre', 28, INK, 'start') + rect(70, 410, 6, 50, '#9cc4ec', 1) + sup(200, 448, -2, 38) + big(290, 446, 'a hundredth, 1 centimetre', 28, INK, 'start') + arrow(102, 195, 102, 255, 5, RED) + arrow(74, 335, 74, 395, 5, RED) + big(125, 236, 'divide by ten', 27, RED, 'start') + big(125, 374, 'divide by ten again', 27, RED, 'start')
save('expl.9.0', 'The small number counts the steps', b)
b = dish(180, 150, 'strength of gravity', 290, 74, '#f8d9a0') + dish(180, 290, 'speed of light', 290, 74, '#f8e9a0') + dish(180, 430, 'size of quantum|steps', 290, 90, '#cfe3f8', 27) + ''.join(arrow(335, y, 470, 290 + (y - 290) * .25, 6) for y in (150, 290, 430)) + rect(485, 215, 285, 150, WHITE, 14) + big(627, 275, 'Planck length', 31) + big(627, 330, '1.6 × 10', 30) + big(693, 314, '−35', 20, INK, 'start')
save('expl.9.1', 'Three measured numbers', b, 'Nobody measured the length. It was worked out.')
X = lambda e: 740 + (e + 35) * -0 - (e + 35) * 18.6
b = rect(X(-19), 255, X(-35) - X(-19), 60, '#ffe27a', 0) + line([(X(0) - 10, 285), (X(-35) + 15, 285)], 7) + ''.join(line([(X(-k), 275), (X(-k), 295)], 3) for k in range(36)) + person(X(0) + 4, 250, .5)
for e, t, y in ((-10, 'atom', 215), (-15, 'proton', 165), (-19, 'the collider sees this far', 110)): b += line([(X(e), 270), (X(e), y + 10)], 3) + big(X(e), y, t, 27)
b += line([(X(-35), 270), (X(-35), 225)], 3) + big(765, 215, 'Planck length', 27, INK, 'end') + ''.join(big(X(e), 340, str(e).replace('-', '−'), 25) for e in (0, -10, -15, -19, -35)) + big((X(-19) + X(-35)) / 2, 400, '16 steps, nobody', 29) + big((X(-19) + X(-35)) / 2, 436, 'has looked here', 29) + big(X(0) + 20, 385, 'metre', 26)
save('expl.9.2', 'How far down can we see?', b, 'Each mark is ten times smaller than the one before.')
b = g(rect(-70, -25, 70, 50, RED, 4) + rect(0, -25, 70, 50, '#8a93a8', 4), 400, 170) + line([(400, 200), (400, 275)], 6, 'stroke="#6b7390"') + circ(400, 200, 8, GREY) + path('M100,600 Q400,400 700,600 Z', '#4aa3df') + path('M300,520 q60,-40 110,-5 q-20,40 -110,5z', '#6fbf4a') + arrow(480, 270, 480, 195, 7, RED) + arrow(320, 200, 320, 275, 7, BLUE) + big(510, 240, 'one small magnet', 27, RED, 'start') + big(295, 240, 'the whole Earth', 27, BLUE, 'end') + big(400, 315, 'steel pin', 26) + big(400, 120, 'magnet', 26) + big(400, 570, 'Earth', 32)
save('expl.10.0', 'The magnet wins', b)
def strings():
    b = ''
    for k, (y, t) in enumerate(((160, 'as a whole'), (310, 'in two halves'), (460, 'in three parts'))):
        for s in (1, -1): b += curve(lambda x, s=s, k=k, y=y: y - s * 48 * math.sin(math.pi * (k + 1) * (x - 70) / 430), 70, 500, 120, 5, RED, None if s == 1 else '8 8')
        b += circ(70, y, 11, WOOD) + circ(500, y, 11, WOOD) + big(540, y + 10, t, 29, INK, 'start')
    return b
save('expl.11.0', 'One string can vibrate in many ways', strings(), 'Dashed: where the string is a moment later.')
b = ''
for x, t, n in ((210, 'electron', 4), (590, 'photon', 7)): b += dot(x, 120, 7, INK) + big(x + 20, 130, t, 30, INK, 'start') + line([(x - 5, 128), (x - 105, 250)], 3) + line([(x + 5, 128), (x + 105, 250)], 3) + circ(x, 330, 135, WHITE) + wire(x, 330, 78, 16, n)
save('expl.11.1', 'If you could zoom in far enough', b + big(400, 520, 'the same kind of string, wobbling differently', 28), 'an idea that nobody has tested')
b = rect(40, 110, 330, 330, '#f7efdc', 8) + rect(430, 110, 330, 330, '#f7efdc', 8) + ''.join(circ(205, 275, r, f) for r, f in ((70, WHITE), (44, RED), (18, WHITE))) + line([(60, 400), (190, 285)], 6) + rect(442, 122, 306, 306, '#9cc4ec', 4) + big(595, 285, 'everything', 32)
save('expl.12.0', 'Which guess tells you something?', b + big(205, 490, 'one small spot:', 28) + big(205, 524, 'it can turn out wrong', 28) + big(595, 490, 'the whole wall:', 28) + big(595, 524, 'it can never be wrong', 28))
b = dish(135, 300, 'the same|sums', 180, 100, '#f8d9a0'); R = random.Random(4); n = 0
for cx in range(5):
    for cy in range(5):
        x, y = 385 + cx * 82 + (cy % 2) * 20, 130 + cy * 85; f = ['#f3a08f', '#9cc4ec', '#a9d8a0', '#ffe27a', PURPLE, '#f5bfdc'][R.randrange(6)]; b += circ(x, y, 30, f); n += 1
b += arrow(235, 270, 340, 200, 5) + arrow(235, 300, 340, 300, 5) + arrow(235, 330, 340, 410, 5) + q(385 + 2 * 82, 318, 50)
save('expl.12.1', 'A huge number of possible universes', b, 'Which one is ours? The sums don’t tell us.')
def rope(): return rect(60, 120, 10, 130, WOOD, 2) + rect(730, 120, 10, 130, WOOD, 2) + line([(65, 140), (735, 140)], 4) + big(400, 110, 'from across the road', 28) + ring(400, 140, 16, RED, 4, '5 4') + line([(390, 156), (300, 235)], 3) + line([(410, 156), (500, 235)], 3) + circ(400, 360, 165, WHITE) + rect(262, 310, 276, 100, '#e0bb7c', 2) + ''.join(line([(280 + 45 * k, 312), (310 + 45 * k, 408)], 4, 'stroke="#b98a4a"') for k in range(6)) + g(ant(), 400, 330, .3, -90) + param(lambda t: (440 + 22 * math.sin(math.pi * t), 300 + 120 * t), 30, 5, RED) + arrow(448, 412, 436, 426, 5, RED) + arrow(325, 360, 275, 360, 5, BLUE) + arrow(330, 360, 372, 360, 5, BLUE)
save('expl.13.0', 'A clothes line', rope() + big(683, 360, 'round the rope', 26, RED) + big(683, 394, 'and back', 27, RED) + big(125, 360, 'along the', 27, BLUE) + big(125, 394, 'rope', 27, BLUE), 'close up, with an ant')
def weave(x, y, r):
    b = circ(x, y, r, WHITE)
    for k in range(-2, 3):
        h = math.sqrt(r * r - (k * r * .36) ** 2) * .93; b += line([(x + k * r * .36, y - h), (x + k * r * .36, y + h)], 12, 'stroke="#c9527a"') + line([(x - h, y + k * r * .36), (x + h, y + k * r * .36)], 12, 'stroke="#e88aa8"')
    return b
def loops(x, y, r):
    b = circ(x, y, r, WHITE); s = r * .42
    for i in range(-2, 3):
        for j in range(-2, 3):
            X, Y = x + i * s + (j % 2) * s / 2 - s / 4, y + j * s * .86
            if math.hypot(X - x, Y - y) < r * .74: b += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{s*.62:.1f}" fill="none" stroke="{BLUE}" stroke-width="5"/>'
    return b
def zoom(x, f, inner, t1, t2): return rect(x - 150, 110, 300, 130, f, 6) + ring(x, 175, 15, INK, 4, '5 4') + line([(x - 12, 188), (x - 95, 300)], 3) + line([(x + 12, 188), (x + 95, 300)], 3) + inner + big(x, 105, '', 20) + big(x, 530, t2, 28) + big(x, 95, t1, 28)
save('expl.14.0', None, zoom(205, '#e88aa8', weave(205, 375, 118), 'a cloth, smooth', 'close up: threads') + zoom(595, '#dbe6f6', loops(595, 375, 118), 'space, smooth', 'close up: loops?') , 'Left: you can look. Right: an idea.')
b = rect(120, 90, 560, 400, '#f4f8fc', 16) + crystal(250, 260, 1.2, .55) + crystal(340, 260, 1.2, .55) + crystal(460, 260, 1.2, .55) + crystal(550, 260, 1.2, .55) + arrow(375, 260, 425, 260, 5, RED) + arrow(425, 260, 375, 260, 5, RED) + big(400, 190, 'only gravity', 27, RED) + big(295, 350, 'crystal 1', 28) + big(505, 350, 'crystal 2', 28) + arrow(400, 380, 400, 460, 6) + big(425, 435, 'falling', 27, INK, 'start')
save('expl.15.0', 'Each crystal is in two places at once', b, 'an empty box, with no air in it')
b = big(220, 110, 'known', 29) + big(570, 110, 'partner', 29)
for y, a, c in ((180, 'electron', 'selectron'), (300, 'quark', 'squark'), (420, 'photon', 'photino')): b += dish(220, y, a, 220, 80, '#9cc4ec' if a != 'photon' else '#a9d8a0', 31) + dbox(570, y, c, 220, 80, 31) + dashed([(340, y), (450, y)], INK, 4) + q(725, y + 18, 48)
save('expl.16.0', 'Does every particle have a partner?', b, 'None of the partners has been found.')
def gal():
    b = f'<rect width="800" height="600" fill="{NIGHT}"/>' + param(lambda t: (360 + 230 * t * math.cos(7 * t), 320 + 200 * t * math.sin(7 * t)), 120, 26, '#6a5fa0') + param(lambda t: (360 - 230 * t * math.cos(7 * t), 320 - 200 * t * math.sin(7 * t)), 120, 26, '#6a5fa0') + circ(360, 320, 46, '#ffe9a0'); R = random.Random(5)
    for _ in range(70): a, r = R.uniform(0, 360), R.uniform(50, 225); b += dot(360 + r * math.cos(a), 320 + r * .87 * math.sin(a), 3, '#fff')
    return b
b = gal() + circ(590, 320, 13, AMB) + arrow(590, 305, 590, 245, 7, BLUE).replace(BLUE, '#7fc4ff') + arrow(625, 320, 625, 150, 7, '#ff7a66') + light(715, 200, 'measured', 27, '#ff9c8c') + light(575, 190, 'could', 27, '#9fd4ff', 'end') + light(575, 222, 'be held', 27, '#9fd4ff', 'end')
save('expl.17.0', None, b + light(400, 52, 'An outer star goes too fast', 33), 'A longer arrow means a faster star.', True)
b = ''
for k in range(20): b += rect(50 + (k % 10) * 71, 160 + (k // 10) * 110, 60, 90, '#8a7fc4' if k < 14 else '#4a5374' if k < 19 else '#ffd23f', 6)
b += rect(70, 430, 40, 40, '#8a7fc4', 4) + big(125, 461, '14 dark energy', 27, INK, 'start') + rect(360, 430, 40, 40, '#4a5374', 4) + big(415, 461, '5 dark matter', 27, INK, 'start') + rect(70, 490, 40, 40, '#ffd23f', 4) + big(125, 521, '1 ordinary matter: stars, planets, you', 27, INK, 'start')
save('expl.17.1', 'The whole universe in 20 equal parts', b)
def bk(x, y): return g(rect(-36, -46, 72, 92, '#c55a4a', 5) + rect(-24, -30, 48, 20, WHITE, 2), x, y, 1, 15)
glow = lambda x, r, n, sd: ''.join(dot(*[round(v, 1) for v in at(x, 290, r + random.Random(sd + k).uniform(15, 75), 360 * k / n)], 5, '#e8a317') for k in range(n))
b = ''.join(rect(20 + 258 * k, 100, 244, 400, '#eef3fb', 12) for k in range(3)) + bk(85, 190) + arrow(115, 220, 145, 245) + circ(185, 300, 50, INK) + circ(400, 290, 30, INK) + glow(400, 30, 20, 3) + glow(658, 5, 24, 40)
save('expl.18.0', 'A book falls into a black hole', b + big(142, 450, 'the book falls in', 26) + big(400, 430, 'it glows and', 26) + big(400, 462, 'gets smaller', 26) + big(658, 450, 'only glow is left', 26), 'And where are the words?')
def orbit(cx, cy, rx, ry, col='#8a93a8', w=4, dash=None, rot=0): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="{w}" transform="rotate({rot} {cx} {cy})"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
b = sun(90, 330, 48) + param(lambda t: (90 + 360 * math.cos(-1 + 2 * t), 330 + 360 * math.sin(-1 + 2 * t) * .72), 80, 4, '#8a93a8', '10 10') + param(lambda t: (90 + (360 + 34 * t * t) * math.cos(1 - 1.35 * t), 330 + (360 + 34 * t * t) * math.sin(1 - 1.35 * t) * .72), 80, 6, BLUE) + circ(460, 263, 24, '#8fd3d8') + big(440, 320, 'Uranus', 29, INK, 'end') + ring(660, 220, 34, RED, 5, '8 7') + q(660, 240, 52) + big(660, 300, 'an unseen planet?', 26) + big(90, 420, 'Sun', 29) + line([(425, 490), (475, 490)], 5, f'stroke="{BLUE}"') + big(488, 499, 'where it really went', 26, INK, 'start') + dashed([(425, 530), (475, 530)], '#8a93a8', 4) + big(488, 539, 'where the law said', 26, INK, 'start')
save('expl.19.0', 'Uranus is off the path', b, None)
b = ''.join(orbit(*( [400 + 75 * math.cos(math.radians(a)), 320 + 75 * math.sin(math.radians(a))]), 190, 165, c, 5, None, a) for a, c in ((0, '#9aa3b5'), (28, '#6f8fc0'), (56, BLUE))) + sun(400, 320, 36) + circ(*at(400, 320, 265, 56), 13, '#b08a5a') + ring(490, 262, 17, RED, 5, '6 5') + q(490, 275, 32) + big(600, 185, 'a planet here?', 27, RED, 'start') + line([(508, 252), (595, 190)], 3) + big(575, 560, 'Mercury', 29, INK, 'start')
save('expl.19.1', 'Mercury’s path turns a little each time', b, None)
b = f'<rect width="800" height="600" fill="{NIGHT}"/>' + earth(120, 400, 70) + moon(680, 200, 36) + param(lambda t: (180 + 465 * t, 365 - 150 * t - 70 * math.sin(math.pi * t)), 80, 12, '#7fc4ff') + param(lambda t: (180 + 465 * t, 365 - 150 * t - 70 * math.sin(math.pi * t)), 80, 4, RED) + lander(440, 195, .9) + line([(250, 470), (310, 470)], 5, f'stroke="{RED}"') + light(325, 480, 'Newton', 29, WHITE, 'start') + line([(460, 470), (520, 470)], 12, 'stroke="#7fc4ff"') + light(535, 480, 'Einstein', 29, WHITE, 'start') + light(120, 510, 'Earth') + light(680, 275, 'Moon')
save('expl.20.0', None, b + light(400, 52, 'Two theories, the same path', 33), 'They differ by a metre or a few in 4 lakh kilometres.', True)
b = ring(400, 325, 232, RED, 5, '14 11') + circ(400, 335, 170, '#cfe3f8') + circ(400, 375, 105, '#ffe9a0') + big(400, 335, 'Newton', 30) + lander(360, 405, .8) + path('M400,425 Q435,385 470,425', 'none', 6) + line([(395, 425), (475, 425)], 6) + big(400, 215, 'Einstein', 28) + big(400, 250, 'and quantum theory', 26) + big(400, 140, '?', 48, RED) + big(655, 540, 'not found yet', 27, RED)
save('expl.20.1', 'A new theory must cover everything inside', b)
b = path('M90,240 L330,240 L305,440 L115,440 Z', GREY) + el(210, 240, 120, 24, '#a8642e') + rect(255, 110, 26, 170, WHITE, 12) + rect(262, 180, 12, 95, RED, 5) + big(300, 150, '70 degrees', 29, INK, 'start') + ''.join(param(lambda t, x=x: (x + 9 * math.sin(7 * t), 215 - 75 * t), 20, 4, '#9aa3b5') for x in (140, 190)) + big(210, 495, 'a cup of tea', 29) + circ(600, 320, 125, WHITE) + circ(600, 305, 38, RED) + circ(560, 350, 24, WHITE) + circ(640, 350, 24, WHITE) + big(600, 495, 'one molecule', 29) + big(600, 175, 'how hot?', 30, RED)
save('expl.21.0', 'How hot is it?', b, 'One molecule alone has no temperature.')
def room(x, y, w, d=0):
    h = w * .66; b = rect(x, y, w, h, ('#f7efdc', '#fffdf5', '#f7efdc', '#fffdf5')[d], 4) + rect(x + w * .06, y + h * .08, w * .2, h * .45, '#9cc4ec', 3) + rect(x + w * .06, y + h * .7, w * .16, h * .22, '#c55a4a', 3)
    if d < 3: tx, ty, tw = x + w * .34, y + h * .2, w * .6; b += rect(tx, ty, tw, tw * .78, WOOD, 4) + room(tx + tw * .07, ty + tw * .06, tw * .86, d + 1)
    return b
save('expl.22.0', 'A map of the room, with the map in it', room(60, 85, 680), 'Blue is the bed, red is the chair, brown is the table.')
# ------------------------------------------------------------------ steps
wall = lambda: f'<rect width="800" height="600" fill="#f7e9cf"/><rect y="520" width="800" height="80" fill="#c99f6b"/>' + rect(690, 60, 22, 462, '#d8c6a2', 0)
def win(x): return rect(x, 110, 120, 150, '#cfe8f5', 3) + line([(x + 60, 112), (x + 60, 258)], 5) + line([(x + 2, 185), (x + 118, 185)], 5)
def onwall(f, shiny=False, ph=False):  # the picture seen nearly edge-on, on the wall at the right, and as you see it from the front above
    return rect(680, 250, 11, 80, f, 2)
def e1(pic, x, extra='', helper=False): return wall() + win(300) + pic + person(x, 522, 1.13, 1) + extra
fr = lambda p, t: rect(470, 60, 160, 150, WHITE, 8) + p + big(550, 245, t, 25)
b = e1(onwall('#f2eee2'), 130) + fr(paper(500, 70, 100, 130), 'newspaper') + arrow(160, 555, 685, 555, 5) + arrow(600, 555, 140, 555, 5) + big(420, 590, '2 metres', 27)
save('setup.e1.0', None, b + line([(635, 180), (676, 250)], 3))
b = wall() + onwall('#f2eee2') + person(520, 522, 1.13, 1) + person(405, 522, 1.3, 1, '#4a7fb5', False, (108, -182)) + line([(548, 287), (680, 287)], 8, f'stroke="{AMB}"') + big(600, 215, 'measure this', 27) + arrow(600, 226, 610, 272, 4)
save('setup.e1.1', 'Stop, and let someone measure', b)
b = e1(onwall('#ffffff'), 130) + fr(paper(500, 70, 100, 130, WHITE, True), 'magazine') + arrow(190, 555, 400, 555, 5) + big(290, 590, 'slowly closer', 27)
save('setup.e1.2', None, b + line([(635, 180), (676, 250)], 3))
b = rect(20, 90, 370, 440, '#f7e9cf', 12) + rect(410, 90, 370, 440, '#f7e9cf', 12) + phone(150, 180, 110, 210) + hand(95, 300, .9) + big(205, 135, '1. against the wall', 27) + big(205, 480, 'measure as before', 27) + phone(540, 180, 110, 210) + circ(595, 285, 9, '#bfe3f5') + hand(730, 300, .9, 180) + big(595, 135, '2. flat on the table', 27) + big(595, 480, 'one small drop', 27)
save('setup.e1.3', 'The phone', b, 'Only a grown-up puts the drop on.')
b = rect(60, 100, 680, 380, WHITE, 6); cx = [60, 260, 370, 480, 590, 740]
b += ''.join(line([(x, 100), (x, 480)], 4) for x in cx[1:-1]) + ''.join(line([(60, y), (740, y)], 4) for y in (190, 285, 380)) + ''.join(big((cx[k] + cx[k + 1]) / 2, 155, t, 27) for k, t in enumerate(('picture', 'try 1', 'try 2', 'try 3', 'middle'))) + ''.join(big(160, y, t, 27) for y, t in ((247, 'newspaper'), (342, 'magazine'), (440, 'phone'))) + pencil(660, 500)
save('setup.e1.4', 'Your table', b, 'Write centimetres in the empty boxes.')
def bucket(y=230, dip=0, orange=False):
    b = path(f'M190,{y} L610,{y} L560,{y+250} L240,{y+250} Z', '#8fc0ea')
    if dip: b += param(lambda t: (190 + 420 * t, y + dip * math.exp(-((t - .5) / .13) ** 2)), 90, 12, '#d9622b') + (circ(400, y + dip - 52, 46, '#f59a23') if orange else '')
    else: b += line([(188, y), (612, y)], 12, 'stroke="#d9622b"')
    return b + line([(197, y + 26), (603, y + 26)], 6, f'stroke="{INK}"') + path(f'M188,{y} L180,{y+62} L212,{y+50} L235,{y+66}', '#d9622b') + path(f'M612,{y} L620,{y+62} L588,{y+50} L565,{y+66}', '#d9622b')
tw = path('M80,480 Q400,520 720,480 L740,520 Q400,560 60,520 Z', '#a9d8a0')
b = tw + bucket() + circ(215, 210, 14, '#4a7fb5') + big(400, 205, 'cloth, flat and tight', 28) + big(400, 400, 'bucket', 30) + big(690, 265, 'string', 27, INK, 'start').replace('690', '640') + line([(606, 256), (636, 258)], 3) + big(190, 180, 'marble', 27) + big(400, 535, 'towel', 27)
save('setup.a1.0', 'The cloth is the lid of the bucket', b)
b = tw + bucket(230, 62, True) + circ(215, 212, 14, '#4a7fb5') + hand(140, 190, .7, 15) + big(400, 130, 'orange', 28) + big(215, 140, 'marble', 27) + big(400, 420, 'bucket', 30)
save('setup.a1.1', 'Roll it past the orange, not at it', b)
b = rect(90, 90, 620, 440, WHITE, 6) + rect(125, 165, 260, 300, '#fffdf5', 4, 'stroke-dasharray="10 9"') + rect(415, 165, 260, 300, '#fffdf5', 4, 'stroke-dasharray="10 9"') + big(255, 145, 'from the side', 28) + big(545, 145, 'from above', 28) + pencil(640, 480)
save('setup.a1.2', 'Two drawings', b)
mk = [150 + 50 * k for k in range(1, 8)]
b = ''.join(rect(x, y, 90, 90, '#c55a4a', 4) for x in (80, 530 + 0) for y in (35, 485)).replace('x="80"', 'x="105"').replace('x="530"', 'x="505"') + rect(150, 80, 400, 400 + 50, '#dcb888', 2)
b = ''.join(rect(x, y, 80, 80, '#c55a4a', 4) for x in (140, 580) for y in (52, 492 - 8)) + rect(200, 108, 400, 400, '#dcb888', 2) + ''.join(line([(200 + 50 * k, 108), (200 + 50 * k, 124)], 4) + line([(200 + 50 * k, 508), (200 + 50 * k, 492)], 4) + big(200 + 50 * k, 150, str(k), 25) + big(200 + 50 * k, 484, str(k), 25) + line([(200, 108 + 50 * k), (216, 108 + 50 * k)], 4) + line([(600, 108 + 50 * k), (584, 108 + 50 * k)], 4) + big(230, 117 + 50 * k, str(k), 25) + big(570, 117 + 50 * k, str(k), 25) for k in range(1, 8)) + big(400, 300, 'board', 32) + big(400, 335, '40 cm by 40 cm', 26) + big(95, 300, 'books', 26) + line([(95, 270), (150, 130)], 3) + line([(95, 310), (150, 490)], 3)
save('setup.a2.0', None, b)
b = f'<rect width="800" height="600" fill="#f7e9cf"/><rect y="400" width="800" height="200" fill="#d9c19a"/>' + rect(150, 290, 500, 112, '#4a4f66', 0) + book(70, 402, 110, 4) + book(620, 402, 110, 4) + poly([(140, 306), (660, 306), (600, 215), (200, 215)], '#dcb888') + rect(140, 300, 520, 12, '#b98f58', 1) + ''.join(big(140 + 65 * k, 292, str(k), 25) for k in range(1, 8)) + circ(400, 470, 15, '#4a7fb5') + arrow(400, 448, 400, 385, 5, RED) + hand(300, 490, .9, 0) + big(560, 480, 'marble', 28)
save('setup.a2.1', 'Roll it straight under the board', b, 'It’s dark under the board. Don’t look.')
b = f'<rect width="800" height="600" fill="#f7e9cf"/><rect y="400" width="800" height="200" fill="#d9c19a"/>' + book(70, 402, 110, 4) + poly([(140, 306), (650, 200), (620, 120), (220, 215)], '#dcb888') + line([(140, 306), (650, 200)], 12, 'stroke="#b98f58"') + hand(735, 190, 1, 180) + line([(395, 195), (425, 225)], 8, f'stroke="{RED}"') + line([(425, 190), (395, 230)], 8, f'stroke="{RED}"') + big(330, 150, 'your cross', 28, RED) + big(430, 460, 'What’s under it?', 32)
save('setup.a2.2', 'Draw the cross, then lift', b)
def fan(x, y): return size_card(x, y, '', mango(x, y + 5, .7)) + size_card(x + 140, y, '', earth(x + 140, y, 40)) + size_card(x + 280, y, '', line([(x + 240, y + 30), (x + 320, y - 30)], 7)) + size_card(x + 420, y, '', circ(x + 420, y, 26, '#8a5a3a'))
b = size_card(190, 190, '', sup(190, 200, 1, 46)) + big(190, 300, 'the line starts here', 27) + ''.join(rect(520 + 6 * k, 110 + 5 * k, 120, 150, WHITE, 10) for k in range(4)) + galaxy(598, 200, .7) + big(590, 310, 'the pile', 27) + fan(190, 430)
save('setup.g1.0', None, b + big(400, 55, 'One card, size side up', 30), 'Your 4 cards, picture side up')
b = ''.join(size_card(x, 200, '', sup(x, 212, n, 46)) for x, n in ((180, 2), (400, 0), (620, -4))) + big(180, 315, 'bigger', 28) + big(620, 315, 'smaller', 28) + size_card(400, 440, '', mango(400, 445, .75)) + hand(530, 470, .9, 180) + q(290, 460, 80)
save('setup.g1.1', 'Where does your card go?', b)
b = ''
for k, n in enumerate((27, 9, -10, -19, -35)): x = 85 + 135 * k + (85 if k == 4 else 0); b += size_card(x, 260, '', sup(x - 6, 272, n, 42), 120, 150)
b += arrow(600, 370, 700, 370, 5, RED) + arrow(690, 370, 594, 370, 5, RED) + big(640, 420, 'how many steps?', 28, RED) + big(85, 380, 'biggest', 27) + big(700, 160, 'smallest', 27)
save('setup.g1.2', 'Look at the last two cards', b, 'Only some of the 24 cards are shown.')
def strip(hi, lo, things, gap=None, labels=None):
    n = hi - lo; X = lambda e: 70 + 660 * (hi - e) / max(n, 1); b = rect(25, 200, 750, 230, WHITE, 2)
    if gap: b += rect(X(gap[0]), 202, X(gap[1]) - X(gap[0]), 226, '#ffe27a', 0)
    for e in range(lo, hi + 1): b += line([(X(e), 345), (X(e), 370)], 4) + (big(X(e), 405, str(e).replace('-', '−'), 25 if n < 15 else 23) if labels is None or e in labels else '')
    return b + ''.join(f(X(e)) for e, f in things)
L = lambda x, t, k=0: big(x, 165 - 34 * k, t, 25)
lead = lambda x, k=0: line([(x, 175 - 34 * k), (x, 235)], 3)
b = ''.join(rect(40 + 103 * k, 110, 104, 74, WHITE, 0) + (rect(133 + 103 * k, 120, 20, 54, '#f5e6a8', 2) if k < 6 else '') for k in range(7)) + big(400, 225, '7 sheets, taped together', 27) + rect(40, 290, 720, 170, WHITE, 2) + ''.join(line([(110 + 110 * k, 300), (110 + 110 * k, 340)], 5) + big(110 + 110 * k, 385, str(27 - k), 32) for k in range(6)) + arrow(125, 420, 215, 420, 4, RED) + arrow(205, 420, 114, 420, 4, RED) + big(290, 430, '3 cm', 28, RED) + big(400, 500, 'the left end, close up', 27)
save('setup.p1.0', 'Start with 27', b)
ico = {27: lambda x: galaxy(x, 290, .32) + galaxy(x + 18, 262, .2) + L(x + 20, 'universe') + lead(x), 21: lambda x: galaxy(x, 290, .6) + L(x, 'Milky Way') + lead(x), 17: lambda x: poly([at(x, 290, 24 if k % 2 == 0 else 9, 45 * k) for k in range(8)], AMB) + L(x, 'star') + lead(x), 9: lambda x: sun(x, 290, 26) + L(x - 20, 'Sun') + lead(x), 8: lambda x: circ(x + 2, 312, 13, '#e0b27a') + L(x, 'Jupiter', 1) + lead(x, 1), 7: lambda x: earth(x + 8, 290, 10) + L(x + 20, 'Earth') + lead(x)}
save('setup.p1.1', 'The big things', strip(27, 7, list(ico.items())), 'Every mark is ten times smaller than the one before.')
th = [(5, 'road', lambda x: line([(x - 16, 320), (x - 4, 260)], 5) + line([(x + 16, 320), (x + 4, 260)], 5), 0), (4, 'Everest', lambda x: poly([(x - 24, 320), (x, 262), (x + 24, 320)], '#8a93a8'), 1), (2, 'field', lambda x: rect(x - 25, 275, 50, 34, '#7dbb5c', 2), 0), (1, 'pitch', lambda x: rect(x - 8, 262, 16, 56, '#e3c58f', 1), 1), (0, 'you', lambda x: person(x, 325, .28), 0), (-1, 'mango', lambda x: mango(x, 295, .4), 1), (-2, 'rice', lambda x: el(x, 295, 15, 5, WHITE, -20), 0), (-3, 'mustard', lambda x: circ(x, 295, 8, '#5a3a22'), 1), (-4, 'hair', lambda x: line([(x - 14, 312), (x + 14, 272)], 4), 0), (-5, 'blood cell', lambda x: circ(x, 295, 15, RED) + dot(x, 295, 7, '#f3a08f'), 1), (-6, 'bacterium', lambda x: rect(x - 18, 285, 36, 18, '#8fd07a', 9), 0)]
save('setup.p1.2', None, strip(5, -6, [(e, lambda x, f=f, t=t, k=k: f(x) + L(x - (14 if e == -6 else 0), t, k) + lead(x, k)) for e, t, f, k in th]) + big(400, 60, 'From a road to a bacterium', 34))
th = [(-7, 'virus', lambda x: circ(x, 295, 17, PURPLE) + ''.join(line([at(x, 295, 17, a), at(x, 295, 25, a)], 4) for a in range(0, 360, 45)), 0), (-9, 'DNA', lambda x: param(lambda t: (x + 11 * math.sin(9 * t), 262 + 60 * t), 30, 4, RED) + param(lambda t: (x - 11 * math.sin(9 * t), 262 + 60 * t), 30, 4, BLUE), 1), (-10, 'atom', lambda x: cloud(x, 295, 50, 8, 3, r=3) + dot(x, 295, 4, RED), 0), (-14, 'nucleus', lambda x: circ(x - 7, 290, 9, RED) + circ(x + 7, 290, 9, GREY) + circ(x, 302, 9, GREY), 1), (-15, 'proton', lambda x: circ(x, 295, 9, RED), 0), (-19, 'collider', lambda x: line([(x, 215), (x, 370)], 9, f'stroke="{RED}"'), 1)]
save('setup.p1.3', 'The tiny things', strip(-7, -19, [(e, lambda x, f=f, t=t, k=k: f(x) + L(x, t, k) + lead(x, k)) for e, t, f, k in th]), 'The thick line: the smallest that a machine has shown.')
save('setup.p1.4', 'Nobody has looked in here', strip(-19, -35, [(-35, lambda x: L(x - 60, 'Planck length') + lead(x)), (-19, lambda x: L(x + 10, 'collider') + lead(x))], (-19, -35), (-19, -23, -27, -31, -35)) + q(400, 310, 90))
b = ruler(150, 300, 520, 8, 70) + line([(212, 180), (212, 300)], 3, f'stroke="{INK}"') + hand(120, 210, .9) + big(240, 200, 'one sheet, seen from its edge', 27, INK, 'start') + big(400, 450, 'How thick is it?', 34)
save('setup.ch1.0', 'One sheet and a ruler', b)
b = rect(0, 380, 800, 220, WOOD, 0) + g(rect(-90, -60, 180, 120, '#4a7fb5', 6) + rect(-76, -46, 152, 22, WHITE, 2), 180, 330, 1, -8) + ''.join(g(rect(-80, -55, 160, 110, WHITE, 2), 420 + 7 * k, 340 - 4 * k, 1, 9 * (k % 4) - 12) for k in range(8)) + ruler(520, 470, 250, 6, 46, -8) + pencil(300, 500) + big(180, 240, 'notebook', 28) + big(450, 225, 'paper', 28) + q(660, 300, 130)
save('setup.ch1.1', 'How could these help you?', b)
b = rect(90, 90, 620, 440, WHITE, 6) + line([(90, 190), (710, 190)], 4) + line([(90, 360), (710, 360)], 4) + line([(250, 90), (250, 530)], 4) + line([(480, 90), (480, 530)], 4) + big(365, 150, 'I measured', 27) + big(595, 150, 'one sheet is', 27) + big(170, 285, 'way 1', 32) + big(170, 455, 'way 2', 32) + big(650, 285, 'mm', 27) + big(650, 455, 'mm', 27) + pencil(430, 520)
save('setup.ch1.2', 'Two ways, two answers', b)
# ------------------------------------------------------------------ what you need
def need(key, items):
    n = len(items); cols = 4 if n > 6 else 3; rows = math.ceil(n / cols); b = ''; W = 770 / cols; H = 520 / rows
    for k, (t, f) in enumerate(items): x, y = 15 + W * (k % cols + .5), 65 + H * (k // cols + .5); b += rect(x - W / 2 + 6, y - H / 2 + 6, W - 12, H - 12, WHITE, 12) + f(x, y - 26) + ''.join(big(x, y + H / 2 - 24 - 27 * (t.count('|') - j), l, 24) for j, l in enumerate(t.split('|')))
    save('flow.' + key, 'What you need', b)
tape = lambda x, y: circ(x, y, 42, AMB) + circ(x, y, 19, WHITE); book1 = lambda x, y: g(book(-55, 40, 110, 3), x, y); marble = lambda x, y: circ(x, y, 20, '#4a7fb5') + dot(x - 6, y - 7, 5, WHITE); sheets = lambda x, y: ''.join(rect(x - 45 + 6 * k, y - 55 + 5 * k, 76, 98, WHITE, 2) for k in range(4)); pap = lambda x, y: rect(x - 40, y - 52, 80, 100, '#fffdf5', 2) + pencil(x + 10, y + 10, .7); mag = lambda x, y: line([(x + 20, y + 20), (x + 52, y + 50)], 14, f'stroke="{WOOD}"') + circ(x - 4, y - 8, 36, '#dff1fa'); rul = lambda x, y: ruler(x - 80, y + 10, 160, 10, 36, -10)
need('e1', [('newspaper', lambda x, y: paper(x - 42, y - 58, 84, 112)), ('magazine', lambda x, y: paper(x - 42, y - 58, 84, 112, WHITE, True)), ('phone', lambda x, y: phone(x - 30, y - 56, 60, 112)), ('measuring|tape', lambda x, y: rect(x - 50, y - 40, 76, 76, BLUE, 16) + rect(x + 24, y + 16, 60, 18, AMB, 1)), ('sticky tape', tape), ('drop of|water', lambda x, y: path(f'M{x},{y-32} q30,42 0,58 q-30,-16 0,-58z', '#7cc4ee')), ('magnifying|glass', mag), ('paper, pencil', pap)])
need('a1', [('bucket', lambda x, y: path(f'M{x-50},{y-48} L{x+50},{y-48} L{x+36},{y+44} L{x-36},{y+44}Z', '#8fc0ea')), ('old T-shirt', lambda x, y: path(f'M{x-25},{y-50} L{x-60},{y-28} L{x-48},{y} L{x-32},{y-8} L{x-32},{y+48} L{x+32},{y+48} L{x+32},{y-8} L{x+48},{y} L{x+60},{y-28} L{x+25},{y-50} Q{x},{y-32} {x-25},{y-50}Z', '#d9622b')), ('string,|3 metres', lambda x, y: ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6}" fill="none" stroke="{WOOD}" stroke-width="6"/>' for r in (20, 32, 44))), ('orange', lambda x, y: circ(x, y, 38, '#f59a23')), ('marble', marble), ('towel', lambda x, y: rect(x - 50, y - 34, 100, 70, '#a9d8a0', 6) + line([(x - 50, y + 18), (x + 50, y + 18)], 5)), ('paper, pencil', pap)])
need('a2', [('cardboard,|40 cm', lambda x, y: rect(x - 50, y - 50, 100, 100, '#dcb888', 2)), ('4 piles|of books', book1), ('small|steel bowl', lambda x, y: path(f'M{x-45},{y-20} L{x+45},{y-20} Q{x+35},{y+32} {x},{y+32} Q{x-35},{y+32} {x-45},{y-20}Z', GREY)), ('sticky tape', tape), ('marble', marble), ('ruler', rul), ('pencils', lambda x, y: pencil(x, y - 28, .75, -10) + pencil(x, y + 4, .75, -10).replace(AMB, RED) + pencil(x, y + 36, .75, -10).replace(AMB, BLUE))])
need('p1', [('7 sheets of A4', lambda x, y: ''.join(rect(x - 55 + 6 * k, y - 60 + 4 * k, 76, 98, WHITE, 2) for k in range(7))), ('sticky tape', tape), ('ruler', rul), ('pencil', lambda x, y: pencil(x, y)), ('coloured pencils', lambda x, y: pencil(x, y - 30, .8, -10).replace(AMB, RED) + pencil(x, y + 4, .8, -10).replace(AMB, GREEN) + pencil(x, y + 38, .8, -10).replace(AMB, BLUE))])
need('ch1', [('school ruler', rul), ('old notebook', lambda x, y: rect(x - 45, y - 56, 90, 112, '#4a7fb5', 6) + rect(x - 30, y - 38, 60, 22, WHITE, 2)), ('100 sheets', sheets), ('pencil', lambda x, y: pencil(x, y)), ('a sheet to write on', lambda x, y: rect(x - 40, y - 52, 80, 100, '#fffdf5', 2))])
# ------------------------------------------------------------------ story
sea = lambda: f'<rect width="800" height="600" fill="#f8d9b8"/>' + sun(640, 190, 42) + f'<rect y="190" width="800" height="190" fill="#5f9fc4"/>' + path('M0,330 Q150,300 320,335 T640,330 T800,345 L800,600 L0,600 Z', SAND) + path('M0,330 Q150,300 320,335 T640,330 T800,345 L800,372 Q640,350 480,368 T160,352 T0,366 Z', '#dff1f8')
stick = lambda x, y, h=130: line([(x, y), (x + 6, y - h)], 11, 'stroke="#7a5230"')
IMT, SEL, KAY = dict(col='#8a6a3a', grown=True), dict(col='#8f3a4a', hair='bun', skirt='#c9553a', grown=True), dict(col='#f2b32a', hair='plait', skirt='#c0392b')
def tripod(x, y): return ''.join(line([(x, y - 120), (x + d, y)], 7, 'stroke="#7a5230"') for d in (-38, 0, 38)) + rect(x - 24, y - 150, 48, 28, '#c9a13b', 6) + rect(x + 20, y - 146, 26, 16, '#c9a13b', 3)
save('story.3', None, sea() + stick(590, 372, 120) + param(lambda t: (590 + 26 * math.cos(6.28 * t), 358 + 8 * math.sin(6.28 * t)), 30, 4, '#ffffff') + stick(330, 540) + tripod(70, 560) + people(180, 300, 1.25, hands=((-44, 84), (30, 84)), mouth='o', **IMT) + people(700, 300, 1.25, hands=((-76, 30), (40, 84)), **SEL) + people(500, 375, 1.05, hands=((-44, 70), (40, 74)), **KAY))
def track(): # two rows of flipper marks, up the beach and back again
    b = ''
    for off, d in ((0, 1), (150, -1)):
        for k in range(9):
            y = 375 + 25 * k; x = 330 + off * (1 - .25 * k / 8) - 10 * k; s = .55 + .07 * k
            for sd in (-1, 1): b += path(f'M{x+sd*16*s:.0f},{y:.0f} q{sd*24*s:.0f},{-9*d*s:.0f} {sd*42*s:.0f},{7*s:.0f} q{-sd*20*s:.0f},{9*s:.0f} {-sd*42*s:.0f},{-7*s:.0f}z', '#c9a469', 2, '#a8834e')
    return b
def casuarina(x, y, s, seed): # a thin trunk and grey-green branches with long needles that hang down like hair
    R = random.Random(seed); b = path('M-9,0 Q-3,-150 4,-330 L10,-330 Q10,-150 11,0 Z', '#7a5a40')
    for k in range(11):
        y0 = -120 - 21 * k; w = 96 - 6.5 * k
        for d in (-1, 1):
            tip = (d * w, y0 - 34); b += line([(4, y0), tip], 4, 'stroke="#7a5a40"')
            for t in (.3, .5, .7, .9, 1): x1, y1 = 4 + (tip[0] - 4) * t, y0 - 34 * t; b += ''.join(line([(x1, y1), (x1 + R.uniform(-5, 13) * d, y1 + R.uniform(34, 62))], 3, f'stroke="{c}"') for c in ('#5f8a5f', '#7fa377', '#4f7757'))
    return g(b, x, y, s)
save('story.4', None, sea() + track() + casuarina(70, 560, 1.15, 1) + casuarina(190, 590, .9, 2) + people(560, 400, 1, hands=((-66, 60), (40, 70)), mouth='o', **KAY) + people(690, 345, 1.15, hands=((-50, 84), (44, 80)), **SEL))
b = sea() + people(640, 300, 1.15, hands=((-44, 74), (50, 40)), **KAY) + path('M600,470 Q700,440 800,462 L800,500 Q700,476 600,500 Z', '#dff1f8') + people(210, 210, 1.6, hands=((20, 150), (160, 120)), mouth='flat', **IMT)
b += g(rect(0, 0, 330, 200, '#fff8e6', 4) + path('M10,10 L170,10 Q150,60 176,110 T166,190 L10,190 Z', '#e6efc8') + path('M170,10 Q150,60 176,110 T166,190', 'none', 7, BLUE) + line([(30, 50), (110, 80), (100, 160)], 4, 'stroke="#b98a4a"') + rect(96, 90, 22, 18, '#c55a4a', 2) + circ(55, 110, 7, '#7cc4ee') + ''.join(circ(40 + 30 * k, 165, 7, '#5d9257') for k in range(3)), 170, 370, 1, -4) + pencil(446, 392, .9, 130)
save('story.5', None, b)
# ------------------------------------------------------------------ flashcards
b = path('M-10,110 Q220,90 430,150', 'none', 22, '#8a5a34') + line([(400, 145), (400, 190)], 6, 'stroke="#5d8a3a"') + el(330, 135, 60, 20, '#5d9257', 20) + el(450, 175, 55, 18, '#5d9257', 35) + mango(400, 330, 1.3) + arrow(400, 430, 400, 500, 8) + rect(-10, 530, 820, 90, '#7dbb5c', 0)
save('term.1', 'Down it goes', b)
b = el(330, 340, 260, 160, '#7dbb5c') + rect(290, 250, 60, 180, '#e3c58f', 2) + line([(320, 340), (320, 200)], 5) + poly([(320, 200), (390, 222), (320, 246)], RED) + clock(680, 260, 68, 30, -90) + big(330, 540, 'where it is', 31) + big(680, 380, 'when', 31) + big(680, 415, 'it starts', 31)
save('term.4', 'How to find a cricket match', b)
b = poly([(120, 110), (80, 200), (115, 200), (90, 280), (165, 175), (125, 175), (150, 110)], AMB) + path('M90,345 L90,395 Q90,440 130,440 Q170,440 170,395 L170,345 L145,345 L145,395 Q145,414 130,414 Q115,414 115,395 L115,345 Z', RED) + circ(125, 510, 28, '#ffe27a') + rect(110, 536, 30, 22, GREY, 3) + big(200, 205, 'electricity', 29, INK, 'start') + big(200, 405, 'magnetism', 29, INK, 'start') + big(200, 520, 'light', 29, INK, 'start') + arrow(370, 210, 500, 290) + arrow(370, 395, 500, 330) + arrow(290, 510, 510, 365) + dish(640, 315, 'one theory', 230, 100, '#a9d8a0', 32)
save('term.8', 'Three things, one theory', b)
save('term.9', 'A hydrogen atom', cloud(400, 310, 330, 75, 6) + circ(400, 310, 34, RED) + big(400, 323, '+1', 32, WHITE).replace('stroke:#fff6e0', 'stroke:none') + big(400, 520, 'red: the proton', 29), 'Cloud: the electron. Not to scale.')
b = ''.join(rect(x - s / 2, 340 - s, s, s, '#9cc4ec', 4) + big(x, 400, '10 kg', 29) for x, s in ((140, 170), (350, 90), (520, 36))) + dot(680, 338, 5) + big(680, 400, '10 kg', 29) + arrow(240, 300, 290, 300) + arrow(408, 300, 480, 300) + arrow(555, 320, 640, 320) + big(680, 300, '?', 60, RED) + big(400, 480, 'less and less room, and at last none', 30)
save('term.10', 'The sums stop working', b)
b = line([(90, 480), (720, 480)], 5)
for x, h, t, v in ((170, 24, '1 ÷ 0.1', '10'), (370, 95, '1 ÷ 0.01', '100'), (570, 260, '1 ÷ 0.001', '1,000')): b += rect(x - 50, 480 - h, 100, h, '#f3a08f', 3) + big(x, 520, t, 28) + big(x, 465 - h, v, 32, RED)
save('term.11', 'The answers never stop growing', b + big(725, 300, '...', 50), 'The bars aren’t drawn to scale.')
save('term.12', 'How small is the Planck length?', circ(260, 310, 185, '#f3a08f') + big(260, 320, 'a proton', 34) + big(620, 240, 'Planck length:', 30) + big(620, 285, 'far too small', 30) + big(620, 325, 'to draw here', 30), 'About a 1 with 20 zeros of them fit across a proton.')
b = f'<circle cx="400" cy="310" r="185" fill="none" stroke="{GREY}" stroke-width="44"/>' + ring(400, 310, 207, INK, 4, '1 0') + ring(400, 310, 163, INK, 4, '1 0')
for a in (-50, -42, -34): b += circ(*at(400, 310, 185, a), 10, RED)
for a in (-146, -138, -130): b += circ(*at(400, 310, 185, a), 10, BLUE)
b += poly([at(400, 125, 40 if k % 2 == 0 else 16, 36 * k) for k in range(10)], AMB) + param(lambda t: at(400, 310, 125, -10 - 60 * t), 30, 6, RED) + arrow(*at(400, 310, 125, -66), *at(400, 310, 125, -72), 6, RED) + param(lambda t: at(400, 310, 125, -170 + 60 * t), 30, 6, BLUE) + arrow(*at(400, 310, 125, -114), *at(400, 310, 125, -108), 6, BLUE) + big(400, 330, 'two bunches', 28) + big(400, 364, 'of particles', 28) + big(590, 110, 'crash!', 32)
save('term.13', 'A collider', b, 'The biggest ring is 27 kilometres round.')
save('term.16', 'One string, many ways to vibrate', strings(), 'The idea: each way looks like another particle.')
b = rect(30, 100, 350, 390, NIGHT, 10) + rect(420, 100, 350, 390, NIGHT, 10) + ''.join(galaxy(205 + 52 * i, 295 + 52 * j, .34, 25 * (i + 2 * j)) + galaxy(595 + 105 * i, 295 + 115 * j, .34, 25 * (i + 2 * j)) for i in (-1, 0, 1) for j in (-1, 0, 1))
save('term.26', 'The galaxies move apart', b + big(205, 530, 'earlier', 30) + big(595, 530, 'later', 30), 'and they do it faster and faster')
b = rect(-10, 500, 820, 110, '#7dbb5c', 0) + circ(300, 360, 34, RED) + ''.join(line([(110 + 20 * k, 335 + 25 * k), (240, 335 + 25 * k)], 5, 'stroke="#9aa3b5"') for k in range(3)) + g(rect(-9, -190, 18, 190, '#e3c58f', 4), 500, 505, 1, 26) + g(rect(-9, -190, 18, 190, '#e3c58f', 4), 560, 505, 1, 12) + rect(615, 315, 18, 190, '#e3c58f', 4) + g(rect(-28, -6, 56, 12, WOOD, 3), 600, 250, 1, 35)
save('term.33', 'A fast ball can knock them over', b)
b = path('M110,170 L290,170 L270,440 L130,440 Z', GREY) + line([(140, 210), (152, 410)], 6, 'stroke="#ffffff"') + big(200, 510, 'matter', 33) + poly([(575, 265), (790, 170), (790, 420), (575, 325)], '#ffeeb0') + rect(440, 268, 100, 54, '#4a5374', 6) + poly([(540, 262), (580, 245), (580, 345), (540, 328)], '#6b7390') + big(610, 510, 'light: not matter', 31)
save('term.34', 'Which one is matter?', b)
b = poly([(400, 330), (345, 510), (455, 510)], WOOD) + line([(170, 380), (630, 270)], 12) + circ(185, 322, 50, '#8a93a8') + circ(615, 220, 50, WHITE) + line([(585, 200), (620, 235), (600, 255)], 3) + line([(630, 190), (640, 225)], 3) + big(185, 450, 'steel ball', 31) + big(620, 330, 'paper ball', 31)
save('term.39', 'The same size, but not the same mass', b)
# ------------------------------------------------------------------ fronts of the size cards
save('g1.15', None, f'<rect width="800" height="600" fill="#fbe1de"/>' + ''.join(circ(x, y, r, '#d9402f') + dot(x, y, r * .5, '#ee8d7f') for x, y, r in ((330, 300, 170), (640, 170, 85), (620, 440, 95))))
save('g1.19', None, cloud(400, 300, 420, 95, 6) + dot(400, 300, 8, RED))
save('g1.21', None, circ(400, 300, 200, '#f5b9c9') + circ(400, 205, 55, RED) + circ(310, 365, 55, RED) + circ(490, 365, 55, BLUE))
b = f'<rect width="800" height="600" fill="{NIGHT}"/>' + arrow(60, 300, 330, 300, 9, RED) + arrow(740, 300, 470, 300, 9, '#7fc4ff') + ''.join(line([at(400, 300, 30, a), at(400, 300, 190 + 40 * (a % 3), a)], 5, f'stroke="{AMB}"') for a in range(20, 360, 37)) + circ(400, 300, 18, WHITE)
save('g1.22', None, b)
save('g1.23', None, f'<rect width="800" height="600" fill="#eef3fb"/>' + line([(500, 410), (620, 530)], 40, f'stroke="{WOOD}"') + circ(400, 300, 190, WHITE) + q(400, 350, 150))
# ------------------------------------------------------------------ two flashcards
b = rect(40, 100, 330, 380, NIGHT, 12) + rect(430, 100, 330, 380, NIGHT, 12) + rect(180, 330, 50, 90, '#8d94ab', 6) + circ(205, 305, 24, '#8a7a3a') + ring(205, 305, 46, '#6b6540', 3, '4 9') + big(205, 520, 'a very dim light', 28) + big(595, 520, 'what the camera records', 27)
R = random.Random(5); b += ''.join(circ(round(R.uniform(470, 720)), round(R.uniform(140, 440)), 7, '#ffe27a') for _ in range(13))
save('term.15', 'Light comes in packets', b, 'Each dot on the right is one photon.')
b = ''
for r0, (t, f, ns) in enumerate((('quarks', '#f3a08f', 'up charm top down strange bottom'), ('leptons: the electron and five like it', '#9cc4ec', 'electron muon tau electron_neutrino muon_neutrino tau_neutrino'), ('force carriers, and the Higgs', '#a9d8a0', 'gluon photon W Z Higgs'))):
    y = 112 + 152 * r0; b += big(40, y, t, 24, TEAL, 'start')
    for k, n in enumerate(ns.split()): b += rect(40 + 122 * k, y + 14, 112, 92, '#ffd76a' if n == 'Higgs' else f, 8) + ''.join(big(96 + 122 * k, y + 68 + 28 * (m - (len(n.split('_')) - 1) / 2), w, 23) for m, w in enumerate(n.split('_')))
save('term.30', 'The 17 known particles', b, 'Gravity has no box in this table.')

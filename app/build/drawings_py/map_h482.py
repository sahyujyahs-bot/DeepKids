"""Code-drawn diagrams and MAPS (batch h482): mind, motion, order and chance, patterns, planet Earth, sky and sound slots.
Real places come from Natural Earth (public domain; India and its neighbours from India's own point of view).
The Gondwana and India's-journey pictures are rebuilt from the plate-motion model of Muller et al. 2019 (CC BY 4.0,
rotation file Global_250-0Ma_Rotations_2019_v2.rot); the rotation code is in m482_rot.py next to this file.
Everything else is a flat diagram or a made-up schematic (not a real place or real measurements).
python3 app/build/drawings_py/map_h482.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import (Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, GEO)
from map_h443 import GREEN, TAN, SAND, BROWN, W, Fmap, centred, india, region, fin, clock, smooth, parrow, ell, CN
from insects_l3 import wrap

out = {}
CREAM, GREY, LGREY, PAPER = '#fff6e0', '#9aa0b4', '#d9dce6', '#fffdf5'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, fill, sw=4, rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x, y, r, fill, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def line(x1, y1, x2, y2, col=INK, w=4, dash=None): return thickline([(x1, y1), (x2, y2)], col, w, dash)
def title(s): return T(400, 42, s, 't')
def tx(x, y, s, size=None, a='middle', col=None):
    st = (f'font-size:{size}px;' if size else '') + (f'fill:{col};stroke:none;' if col else '')
    return T(x, y, s, 's', a).replace('class="s"', f'class="s" style="{st}"') if st else T(x, y, s, 's', a)
def ell_(x, y, rx, ry, fill, sw=4): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def phone(x, y, w, h):
    return rect(x, y, w, h, '#3a3f5c', 5, 18) + rect(x + 12, y + 30, w - 24, h - 60, '#eaf4fb', 3, 4)
def face(x, y, kind, r=26):
    mouth = {'happy': f'M{x-11},{y+6} Q{x},{y+18} {x+11},{y+6}', 'sad': f'M{x-11},{y+13} Q{x},{y+3} {x+11},{y+13}', 'flat': f'M{x-10},{y+10} L{x+10},{y+10}',
             'nervous': f'M{x-11},{y+10} q4,-5 7,0 t7,0 t7,0', 'angry': f'M{x-10},{y+12} Q{x},{y+5} {x+10},{y+12}', 'wow': ''}[kind]
    brows = f'<path d="M{x-14},{y-12} L{x-5},{y-9} M{x+14},{y-12} L{x+5},{y-9}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' if kind == 'angry' else ''
    m = f'<circle cx="{x}" cy="{y+9}" r="6" fill="{INK}"/>' if kind == 'wow' else f'<path d="{mouth}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
    return circ(x, y, r, '#ffe08a', 4) + f'<circle cx="{x-9}" cy="{y-6}" r="3" fill="{INK}"/><circle cx="{x+9}" cy="{y-6}" r="3" fill="{INK}"/>' + brows + m

# ================= mind =================
U = 'sci.mind.brain-habits.L5'
body = rect(90, 130, 620, 380, PAPER, 5, 14) + T(400, 175, 'How I feel', 't')
feel = [('happy', 'happy'), ('sad', 'sad'), ('angry', 'angry'), ('nervous', 'nervous'), ('flat', 'tired'), ('wow', 'surprised')]
for i, (k, n) in enumerate(feel):
    cx, cy = 190 + (i % 3) * 210, 270 + (i // 3) * 140
    hi = n == 'nervous'
    body += rect(cx - 80, cy - 52, 160, 112, '#ffe3d6' if hi else '#f4f0e4', 4, 10) + face(cx, cy - 12, k) + T(cx, cy + 46, n, 's')
body += arrowl([(740, 560), (640, 440), (610, 400)], RED, 8) if False else ''
nx, ny = 190 + 0 * 210 + 210 * 0, 0
# arrow from the pointer to "nervous" (first of the second row)
body += arrowl([(48, 520), (62, 470), (100, 420)], RED, 8)
body += rect(420, 535, 300, 52, '#fff', 4, 26) + T(570, 570, '"I notice I feel nervous"', 's')
put(U, 'term.22', body + title('Putting a feeling into words'))

U = 'sci.mind.brains-and-computers.L5'
def glyph(x, y, seed, s=1.0, rot=0, col=INK, w=5):
    r = random.Random(seed); d = ''
    pt = lambda: (x + r.uniform(-24, 24) * s, y + r.uniform(-24, 24) * s)
    for _ in range(r.randint(2, 3)):
        a, b, c = pt(), pt(), pt()
        d += f'M{a[0]:.1f},{a[1]:.1f} Q{b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} '
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w * s:.1f}" stroke-linecap="round" transform="rotate({rot} {x} {y})"/>'
body = rect(40, 120, 190, 220, PAPER, 5, 12) + glyph(135, 230, 7, 2.0, 0, INK, 7) + T(135, 375, 'One new letter', 's') + T(135, 405, 'seen once', 's')
body += arrowl([(240, 230), (300, 230)], INK, 6)
body += rect(310, 110, 460, 380, PAPER, 5, 12)
seeds = [3, 11, 15, 22, 28, 31, 37, 41, 44, 52, 58, 63, 66, 71, 74, 80, 85, 90, 96, 99]
pos = [(360 + (i % 5) * 88, 160 + (i // 5) * 90) for i in range(20)]
match = 9
for i, (sx, sy) in enumerate(pos):
    if i == match: body += circ(sx, sy, 38, '#fff0b8', 4)
    body += glyph(sx, sy, 7 if i == match else seeds[i], 1.0, 18 if i == match else 0)
body += T(540, 530, 'Twenty different letters. Which one matches?', 's') + T(400, 580, 'People can find it after one look', 's')
put(U, 'expl.8', body + title('One look is enough'))

U = 'sci.mind.sense-of-self.L5'
def foot(x, y, a, left):
    s = -1 if left else 1
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><ellipse cx="{s*12}" cy="0" rx="9" ry="16" fill="#a0693a" stroke="{INK}" stroke-width="3"/><ellipse cx="{s*12}" cy="-23" rx="7" ry="5" fill="#a0693a" stroke="{INK}" stroke-width="2.5"/></g>'
body = f'<path d="M70,540 C120,380 330,470 330,300 C330,160 160,190 190,110" fill="none" stroke="#e3d3a0" stroke-width="64" stroke-linecap="round"/>'
body += f'<path d="M70,540 C120,380 330,470 330,300 C330,160 160,190 190,110" fill="none" stroke="#c9b27a" stroke-width="64" stroke-linecap="round" stroke-dasharray="1 0" opacity=".0"/>'
# footprints along path
def bez(t):
    p0, p1, p2, p3 = (70, 540), (120, 380), (330, 470), (330, 300)
    q0, q1, q2, q3 = (330, 300), (330, 160), (160, 190), (190, 110)
    P = (p0, p1, p2, p3) if t < 1 else (q0, q1, q2, q3); u = t if t < 1 else t - 1
    x = (1 - u) ** 3 * P[0][0] + 3 * (1 - u) ** 2 * u * P[1][0] + 3 * (1 - u) * u * u * P[2][0] + u ** 3 * P[3][0]
    y = (1 - u) ** 3 * P[0][1] + 3 * (1 - u) ** 2 * u * P[1][1] + 3 * (1 - u) * u * u * P[2][1] + u ** 3 * P[3][1]
    return x, y
n = 12
for k in range(n):
    t = k * 2 / (n + 1) + .05; x, y = bez(t); x2, y2 = bez(min(1.999, t + .03))
    a = math.degrees(math.atan2(x2 - x, -(y2 - y)))
    body += foot(x, y, a, k % 2 == 0)
body += T(100, 585, 'The way I walked', 's', 'middle')
body += arrowl([(420, 300), (470, 300)], INK, 6)
body += rect(490, 150, 270, 300, '#f4ecd0', 5, 8)
body += f'<path d="M520,420 C540,350 640,380 640,310 C640,260 580,270 600,200" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="4 10" stroke-linecap="round"/>'
body += pin(520, 420, INK, 9) + f'<path d="M600,200 l-12,-30 a14,14 0 1 1 24,0z" fill="{RED}" stroke="{INK}" stroke-width="4" transform="translate(0,2)"/>'
body += T(625, 490, 'The way, remembered', 's') + T(625, 520, 'as a map in the head', 's')
put(U, 'term.17', body + title('Memory of a path'))

U = 'sci.mind.thinking-and-memory.L5'
def book(x, y, open_=True, w=190):
    if open_:
        return (poly([(x - w / 2, y), (x, y - 14), (x + w / 2, y), (x + w / 2, y + 100), (x, y + 86), (x - w / 2, y + 100)], '#fffdf5', 4) + line(x, y - 14, x, y + 86, INK, 4)
                + ''.join(line(x - w / 2 + 20, y + 22 + 16 * i, x - 14, y + 30 + 16 * i, GREY, 3) + line(x + 14, y + 30 + 16 * i, x + w / 2 - 20, y + 22 + 16 * i, GREY, 3) for i in range(4)))
    return rect(x - 70, y - 10, 140, 110, '#4aa3df', 5, 6) + rect(x - 70, y - 10, 18, 110, '#2f6fa0', 4) + rect(x - 36, y + 12, 86, 34, '#fff6e0', 3, 3)
def eye(x, y): return f'<ellipse cx="{x}" cy="{y}" rx="24" ry="14" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="{x+4}" cy="{y}" r="8" fill="{INK}"/>'
body = rect(30, 90, 360, 440, '#fbf3df', 6, 14) + rect(410, 90, 360, 440, '#e6f3df', 6, 14)
body += T(210, 135, 'Reread', 't') + book(210, 270) + eye(160, 215) + eye(260, 215) + T(210, 475, 'Look at it again', 's') + T(210, 510, 'Pathway stays faint', 's')
body += T(590, 135, 'Recall', 't') + book(515, 300, False)
body += circ(630, 225, 66, '#f4d9c4', 4) + f'<path d="M580,235 C600,175 640,265 665,190" fill="none" stroke="#f6c744" stroke-width="16" stroke-linecap="round"/><path d="M580,235 C600,175 640,265 665,190" fill="none" stroke="{ORG}" stroke-width="5" stroke-linecap="round"/>'
body += line(535, 250, 560, 250, INK, 3, '3 7') if False else ''
body += ell_(620, 345, 34, 18, '#c0584a', 4) + f'<path d="M588,345 Q620,330 652,345" fill="none" stroke="{INK}" stroke-width="4"/>'
body += rect(675, 305, 80, 36, '#fff', 3, 14) + tx(715, 330, 'say it', 17) + arrowl([(620, 322), (620, 292)], INK, 4)
body += T(590, 475, 'Book closed, say it out loud', 's') + T(590, 510, 'Pathway grows stronger', 's')
put(U, 'term.27', body + title('Testing effect'))

body = ''
def noteprint(x, y, date, lines_, col):
    b = rect(x, y, 290, 250, PAPER, 5, 6) + T(x + 145, y + 36, date, 's')
    for i, l in enumerate(lines_): b += tx(x + 24, y + 80 + 38 * i, l, 19, 'start')
    return b
def gauge(cx, cy, r=62):
    a = math.radians(180 - 180 * 0.98)
    b = f'<path d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy}" fill="none" stroke="#e8593b" stroke-width="14"/><path d="M{cx},{cy-r} A{r},{r} 0 0 1 {cx+r},{cy}" fill="none" stroke="#5fae4a" stroke-width="14"/>'
    b += line(cx, cy, cx + (r - 8) * math.cos(a), cy - (r - 8) * math.sin(a), INK, 6) + circ(cx, cy, 8, INK, 3) + tx(cx, cy + 36, 'sure', 21)
    return b
body += noteprint(40, 110, 'The next morning, 1986', ['I was in my room,', 'watching TV with', 'my roommate.'], INK) + gauge(185, 440)
body += noteprint(470, 110, 'Two and a half years later', ['I was in class when', 'a friend came in', 'and told us.'], INK) + gauge(615, 440)
body += arrowl([(335, 235), (465, 235)], INK, 5) + tx(400, 205, 'same moment', 18)
body += T(400, 570, 'An example, in made-up words: both notes feel certain, but they disagree', 's').replace('class="s"', 'class="s" style="font-size:18px"')
put(U, 'expl.7', body + title('Sure is not the same as right'))

U = 'sci.mind.thinking-without-brains.L5'
towns = [(90, 300), (170, 170), (190, 420), (280, 250), (330, 140), (350, 380), (430, 280)]
def net(ox, tubes):
    s = ''
    for a, b, w in tubes: s += line(ox + towns[a][0] * .78, towns[a][1] + 40, ox + towns[b][0] * .78, towns[b][1] + 40, '#f2c516' if tubes is TUBES else '#c9c3b0', w)
    return s
TUBES = [(0, 1, 12), (0, 2, 9), (1, 3, 9), (1, 4, 14), (2, 5, 14), (3, 6, 11), (3, 5, 7), (5, 6, 9), (4, 6, 6), (0, 3, 6)]
ROADS = [(0, 1, 7), (0, 2, 7), (1, 3, 7), (1, 4, 7), (2, 5, 7), (3, 6, 7), (3, 5, 7), (5, 6, 7), (4, 6, 7), (0, 3, 7), (2, 3, 7)]
body = rect(30, 100, 360, 400, '#f2e9d0', 5, 12) + net(30, TUBES).replace('x1="', 'x1="') + rect(410, 100, 360, 400, '#ece3c8', 5, 12) + net(410, ROADS)
for ox in (30, 410):
    for i, (x, y) in enumerate(towns): body += circ(ox + x * .78, y + 40, 11, '#f6e7a0' if ox == 30 else '#e8a07a', 3.5)
body += T(210, 540, 'Slime mould tubes', 's') + T(590, 540, 'Road map', 's') + T(590, 575, 'made-up towns', 's').replace('class="s"', 'class="s" style="font-size:16px"')
body += T(210, 575, 'joining food', 's').replace('class="s"', 'class="s" style="font-size:16px"')
put(U, 'term.30', body + title('Same job, same kind of web'))

# ================= motion =================
U = 'sci.motion.momentum.L5'
def kolam(cx, cy, s=1, rot=0):
    b = f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">'
    for dx, dy in [(0, 0), (-40, 0), (40, 0), (0, -40), (0, 40), (-80, 0), (80, 0), (0, -80), (0, 80)]: b += f'<circle cx="{dx}" cy="{dy}" r="5" fill="{INK}"/>'
    for a in range(4):
        b += f'<g transform="rotate({a*90})"><path d="M60,-40 C60,-4 24,-4 0,-40 C-24,-76 -60,-76 -60,-40" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/><path d="M0,-40 C10,-20 40,-20 40,0" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/></g>'
    return b + '</g>'
def kolam2(cx, cy, rot, k=1.3):
    # a pulli kolam with fourfold sameness: dots in a diamond and a loop round each side, drawn once and turned
    b = f'<g transform="translate({cx} {cy}) rotate({rot}) scale({k})">'
    for dx, dy in [(0, 0), (-34, 0), (34, 0), (0, -34), (0, 34)]: b += f'<circle cx="{dx}" cy="{dy}" r="4.5" fill="{INK}"/>'
    for a in range(4):
        b += f'<g transform="rotate({a*90})"><path d="M-34,0 C-34,-26 -8,-44 0,-34 C8,-44 34,-26 34,0" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/><path d="M-60,-6 C-60,-26 -40,-34 -34,-20 C-28,-6 -46,0 -60,-6" fill="none" stroke="{BLUE}" stroke-width="4.5"/></g>'
    return b + '</g>'
body = ''
for i, r in enumerate((0, 90, 180, 270)):
    cx = 120 + i * 188
    body += rect(cx - 82, 110, 164, 164, '#fffdf5', 4, 8) + kolam2(cx, 192, r) + T(cx, 305, ('start', 'quarter turn', 'half turn', 'three quarters')[i], 's').replace('class="s"', 'class="s" style="font-size:19px"')
body += T(400, 350, 'Each turn looks exactly the same: a sameness', 's')
for i, (ic, nm) in enumerate((('pin', 'place'), ('clock', 'time'), ('compass', 'direction'))):
    cx = 160 + i * 240
    if ic == 'pin': g = f'<path d="M{cx},520 C{cx-40},470 {cx-52},448 {cx-52},425 A52,52 0 1 1 {cx+52},425 C{cx+52},448 {cx+40},470 {cx},520Z" fill="{RED}" stroke="{INK}" stroke-width="4"/><circle cx="{cx}" cy="425" r="18" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>'
    elif ic == 'clock': g = clock(cx, 450, 52, 4, 10)
    else: g = circ(cx, 450, 52, '#fff') + f'<polygon points="{cx},{398+10} {cx+13},{450} {cx},{450-0} {cx-13},{450}" fill="{RED}" stroke="{INK}" stroke-width="3"/><polygon points="{cx},{502-10} {cx+13},{450} {cx-13},{450}" fill="#9aa0b4" stroke="{INK}" stroke-width="3"/>' + T(cx, 392, 'N', 's')
    body += g + T(cx, 560, 'same ' + nm, 's')
put(U, 'expl.18', body + title('Sameness: a symmetry'))

body = ''
rowsd = (('pin', 'place', 'momentum', RED), ('clock', 'time', 'energy', ORG), ('compass', 'direction', 'spin', PURPLE))
for i, (ic, nm, res, col) in enumerate(rowsd):
    y = 160 + i * 150
    if ic == 'pin': g = f'<path d="M80,{y+38} C55,{y+8} 46,{y-4} 46,{y-14} A34,34 0 1 1 114,{y-14} C114,{y-4} 105,{y+8} 80,{y+38}Z" fill="{RED}" stroke="{INK}" stroke-width="4"/><circle cx="80" cy="{y-14}" r="12" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>'
    elif ic == 'clock': g = clock(80, y, 38, 4, 10)
    else: g = circ(80, y, 38, '#fff') + f'<polygon points="80,{y-30} 90,{y} 70,{y}" fill="{RED}" stroke="{INK}" stroke-width="3"/><polygon points="80,{y+30} 90,{y} 70,{y}" fill="#9aa0b4" stroke="{INK}" stroke-width="3"/>'
    body += g + tx(80, y + 66, 'same ' + nm, 17) + arrowl([(150, y), (230, y)], INK, 5) + rect(240, y - 28, 150, 56, '#fff', 4, 12) + T(315, y + 8, res, 's')
body += rect(430, 100, 340, 450, '#eef6fb', 5, 12)
ps = [(470 + t * 270, 420 - 4 * 250 * t * (1 - t)) for t in [k / 24 for k in range(25)]]
body += f'<polyline points="{pts(ps)}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="5 9"/>'
for t in (0, .25, .5, .75, 1):
    x = 470 + t * 270; y = 420 - 4 * 250 * t * (1 - t)
    body += circ(x, y, 12, ORG, 3)
    if t < 1: body += arrowl([(x + 16, y), (x + 62, y)], BLUE, 4)
    vy = (1 - 2 * t) * 52
    if t not in (.5,): body += arrowl([(x, y + (-14 if vy > 0 else 14)), (x, y + (-14 if vy > 0 else 14) - vy)], RED, 4)
body += T(600, 130, 'A thrown ball', 's') + tx(600, 520, 'sideways: steady', 18, col=BLUE) + tx(600, 545, 'up and down: always changing', 18, col=RED)
put(U, 'expl.19', body + title('Each sameness keeps one amount'))

U = 'sci.motion.newtons-laws.L5'
def skater(x, y, col, h, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + ell_(0, -h * .48, 24, h * .36, col, 4) + circ(0, -h * .98, 17, '#e8c9a8', 4)
            + line(-10, -h * .16, -16, 0, INK, 6) + line(10, -h * .16, 16, 0, INK, 6) + '</g>')
body = rect(30, 330, 740, 160, '#dff0fa', 5, 10)
body += skater(330, 440, '#e8593b', 120) + skater(470, 440, '#4aa3df', 160)
body += tx(330, 520, 'Meena', 21) + tx(330, 546, '40 kg', 19) + tx(470, 520, 'Her uncle', 21) + tx(470, 546, '60 kg', 19)
body += arrowl([(285, 380), (130, 380)], RED, 10) + tx(207, 410, '60 newtons', 21) + arrowl([(515, 380), (670, 380)], RED, 10) + tx(593, 410, '60 newtons', 21)
body += tx(400, 150, 'The two pushes are equal', 24)
body += arrowl([(300, 215), (150, 215)], BLUE, 12) + tx(225, 195, 'speed 1.5 m/s', 21) + arrowl([(500, 215), (600, 215)], BLUE, 12) + tx(550, 195, 'speed 1.0 m/s', 21)
body += tx(400, 584, 'After one second the lighter skater is moving faster', 19)
put(U, 'expl.6', body + title('Equal pushes, unequal speeds'))

body = f'<defs><radialGradient id="rg"><stop offset="0" stop-color="#c8e6a8"/><stop offset="1" stop-color="#e6f0c8"/></radialGradient></defs>' + rect(30, 80, 740, 490, '#f2ecd2', 5, 14)
cx, cy = 400, 345
body += f'<circle cx="{cx}" cy="{cy}" r="100" fill="url(#rg)" stroke="{INK}" stroke-width="5"/>' + T(cx, cy - 8, 'Everyday things:', 's') + T(cx, cy + 22, 'Newton works', 's')
for ang, lab, th, col in ((-90, 'very fast', 'relativity', RED), (30, 'very small', 'quantum physics', BLUE), (150, 'very heavy', "Einstein's gravity", PURPLE)):
    a = math.radians(ang); x0, y0 = cx + 100 * math.cos(a), cy + 100 * math.sin(a); x1, y1 = cx + 205 * math.cos(a), cy + 205 * math.sin(a)
    body += line(x0, y0, x1, y1, '#7c776a', 34) + line(x0, y0, x1, y1, '#fff6e0', 3, '14 12')
    bx, by = cx + 240 * math.cos(a) + (0 if ang == -90 else 40 * math.cos(a)), cy + 240 * math.sin(a) + (0 if ang == -90 else 10)
    body += rect(bx - 100, by - 36, 200, 72, '#fff', 4, 14) + tx(bx, by - 6, lab, 20, col=col) + tx(bx, by + 22, th, 19)
put(U, 'expl.18', body + title('Where Newton stops being enough') + '')

U = 'sci.motion.speed.L4'
def city(x, y, name, ups):
    b = ''
    for i, (dx, h) in enumerate(((-50, 70), (-14, 110), (22, 84), (54, 56))): b += rect(x + dx - 16, y - h, 32, h, '#c9d6df', 4) + ''.join(rect(x + dx - 7, y - h + 14 + 22 * k, 14, 10, '#f6e7a0', 2) for k in range((h - 20) // 22))
    b += rect(x - 70, y - 4, 140, 12, '#8c93a6', 3) + rect(x - 52, y + 28, 104, 64, '#4aa3df', 4, 8) + circ(x, y + 60, 15, '#fff6e0', 3) + tx(x, y + 66, '', 1)
    b += tx(x, y + 112, 'detector', 17) + tx(x, y + 140, name, 22)
    for i, c in enumerate(ups): b += f'<text x="{x+2}" y="{y+168+30*i}" text-anchor="middle" style="font:700 28px monospace;fill:{INK}">{c}</text>'
    return b
lst = ['↑ ↓ ↓ ↑ ↑ ↓', '↓ ↑ ↓ ↓ ↑ ↑'][:1]
body = city(150, 180, 'City A', ['↑ ↓ ↓ ↑ ↑ ↓']) + city(650, 180, 'City B', ['↑ ↓ ↓ ↑ ↑ ↓'])
body += tx(150, 128, 'detector', 18) if False else ''
body += line(245, 270, 555, 270, INK, 4, '4 12') 
body = body.replace('stroke-dasharray="4 12"', 'stroke-dasharray="4 12"') + rect(305, 245, 190, 50, '#fff', 4, 12) + tx(400, 278, 'phone call', 22) + tx(400, 330, 'to compare the lists', 19)
body += tx(400, 440, 'The lists match perfectly', 22) + line(250, 395, 550, 395, '#5fae4a', 6, '1 0') if False else ''
body += rect(250, 400, 300, 90, '#fff', 4, 14) + tx(400, 440, 'The two lists match.', 22) + tx(400, 475, 'Each list alone looks random.', 20)
body += rect(190, 520, 420, 52, '#ffe3d6', 4, 12) + tx(400, 555, 'cannot send a message', 23)
put(U, 'term.45', body + title('Entanglement: matching lists'))

U = 'sci.motion.spinning.L5'
f = centred(480, 62, 100, 2, 30, 80)
cx0, cy0 = f.P(88.5, 14.5)
body = region(f, '#d7ebb8')
sp = M.spiral(f, 88.5, 14.5, .5, 5.5, 0, 1.6, True, 50)
cl = f.end(thickline(sp, '#7aa0c0', 14) + arrowl(sp[-6:], RED, 8)) if False else ''
body += thickline(sp, '#ffffff', 18, None, 'opacity=".75"') + arrowl(sp[-7:], RED, 8) + circ(cx0, cy0, 8, '#4a5a8a', 3)
body += arrowl([f.P(84, 3.5), f.P(84.6, 5.2), f.P(86.5, 8.0)], INK, 6, '2 12') if False else ''
body += f.end() + T(cx0, cy0 + 150, 'Turns anticlockwise', 's').replace('x="', 'x="') + tx(cx0, cy0 + 178, 'in the north', 21)
body += tx(120, 560, 'Seen from above', 19, 'start') if False else ''
put(U, 'term.37', body + T(400, 40, 'The spinning Earth bends the wind', 't'))

# ================= order and chance =================
U = 'sci.order-chaos.chance.L4'
fm = Fmap(270, 118, 270, 67, 99, 5.5, 37.5)
body = rect(205, 60, 390, 520, '#3a3f5c', 6, 26) + rect(222, 100, 356, 440, '#eaf4fb', 3, 6)
body += india(fm, {'_all': '#d7ebb8'}) + fin(fm)
cl = lambda x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><path d="M-40,18 A22,22 0 0 1 -22,-14 A30,30 0 0 1 36,-6 A18,18 0 0 1 40,18Z" fill="#ffffff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>'
body += cl(330, 450, 1.3) + rect(396, 420, 130, 56, '#fff', 4, 14) + f'<text x="461" y="460" text-anchor="middle" style="font:700 34px sans-serif;fill:{INK}">70%</text>' + tx(400, 520, 'chance of rain', 19)
put(U, 'term.30', body + T(400, 46, 'A forecast is a chance', 't'))

body = ''
cxs, cys, R = 400, 320, 200
dots = [(cxs + R * math.cos(2 * math.pi * k / 23 - 1.57), cys + R * math.sin(2 * math.pi * k / 23 - 1.57)) for k in range(23)]
for i in range(23):
    for j in range(i + 1, 23):
        body += line(*dots[i], *dots[j], '#9aa0b4', 1.3)
for i, (x, y) in enumerate(dots):
    hi = i in (4, 15)
    body += circ(x, y, 13 if hi else 9, RED if hi else '#f6c744', 3.5)
body += line(*dots[4], *dots[15], RED, 5)
body += rect(300, 280, 200, 80, '#fff', 4, 14) + tx(400, 315, '23 children', 22) + tx(400, 346, '253 pairs', 22)
body += tx(dots[4][0] + 70, dots[4][1] - 22, 'same birthday', 19, col=RED) if False else ''
body += tx(400, 575, 'Every line is a pair that might share a birthday. Two do.', 19)
put(U, 'expl.8', body + title('Many pairs, so a match is likely'))

PI = '3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651'
RIB = 'M50,520 C50,400 230,450 330,340 C430,230 610,300 560,190 C530,120 420,140 400,100'
mx, my = 330, 340
def ribtext(): return f'<text style="font:700 30px monospace;fill:{INK};letter-spacing:4px"><textPath href="#ribbon" startOffset="1%">{PI}</textPath></text>'
body = f'<path d="{RIB}" fill="none" stroke="{PAPER}" stroke-width="62" stroke-linecap="round"/><path id="ribbon" d="{RIB}" fill="none"/>' + ribtext()
body += f'<defs><clipPath id="mag"><circle cx="{mx}" cy="{my}" r="64"/></clipPath></defs>'
body += f'<g clip-path="url(#mag)"><circle cx="{mx}" cy="{my}" r="64" fill="{PAPER}"/><g transform="translate({mx} {my}) scale(1.9) translate({-mx} {-my})"><path d="{RIB}" fill="none" stroke="{PAPER}" stroke-width="62"/>' + ribtext() + '</g></g>'
body += line(mx + 46, my + 46, mx + 110, my + 110, '#a0693a', 16) + circ(mx, my, 64, 'none', 7)
body += rect(560, 440, 190, 100, '#fff', 4, 14) + tx(655, 480, 'No pattern', 22) + tx(655, 512, 'to be found', 22)
put('sci.order-chaos.chance.L4', 'expl.14', body + title('The digits of pi: no pattern'))

body = rect(130, 70, 540, 520, '#fffdf5', 5, 10) + rect(130, 70, 540, 56, '#e8593b', 5, 10) + tx(400, 108, 'Last year, turned over', 23, col='#ffffff')
ent = [('70', 'R'), ('20', 'D'), ('70', 'R'), ('70', 'D'), ('20', 'D'), ('70', 'R'), ('20', 'R'), ('70', 'R'), ('70', 'R'), ('20', 'D'), ('70', 'D'), ('20', 'D')]
for i, (n, c) in enumerate(ent):
    x = 190 + (i // 6) * 270; y = 185 + (i % 6) * 56
    body += f'<text x="{x}" y="{y}" style="font:700 34px sans-serif;fill:{INK}">{n}</text>' + f'<text x="{x+90}" y="{y}" style="font:700 34px sans-serif;fill:{"#2a6eaf" if c=="R" else "#c0584a"}">{c}</text>' + line(x - 6, y + 12, x + 200, y + 12, '#cfd6e0', 2)
body += tx(400, 535, '... one row for each evening', 19) + tx(400, 570, 'R = it rained    D = it stayed dry', 19)
put('sci.order-chaos.chance.L4', 'story.2', body + title("Selvi's calendar"))

U = 'sci.order-chaos.order-and-chaos.L4'
f = Fmap(150, 70, 440, 78, 100, 2, 24) if False else centred(420, 78, 100, 2, 24, 80)
arrs = ''
for gx in range(-5, 6):
    for gy in range(-5, 6):
        lo, la = 88 + gx * 1.9, 13 + gy * 1.9
        dx, dy = lo - 88, la - 13; r = math.hypot(dx, dy)
        if r < .1: continue
        a = math.atan2(dy, dx) + math.pi / 2 + .35
        vx, vy = math.cos(a), math.sin(a)
        p = f.P(lo, la); l = min(34, 16 + 40 / (1 + r * .4)) / 2
        arrs += arrowl([(p[0] - l * vx, p[1] + l * vy), (p[0] + l * vx, p[1] - l * vy)], '#2a5fa0', 2.5)
body = rect(f.x - 26, 62, f.w + 52, 470, '#3a3f5c', 6, 20) + region(f, '#d7ebb8') + f.end(arrs) + rect(380, 532, 40, 30, '#8c93a6', 4) + rect(320, 560, 160, 16, '#8c93a6', 4)
put(U, 'term.11', body + title('A computer model of the air'))

U = 'sci.order-chaos.zero-sum.L4'
def kid(x, y, col):
    return ell_(x, y, 30, 44, col, 4) + circ(x, y - 66, 22, '#e8c9a8', 4)
def marbles(x, y, n, offs):
    cols = ['#e8593b', '#4aa3df', '#f6c744', '#5fae4a', '#8a4fb3', '#f28c28']
    return ''.join(circ(x + (i % 3) * 26 - 26, y - (i // 3) * 24, 11, cols[i % 6], 3) for i in range(n))
body = rect(30, 420, 740, 14, '#c9a36a', 3) + kid(150, 380, '#8a4fb3') + kid(650, 380, '#f28c28')
body += marbles(190, 505, 5, 0) + marbles(580, 505, 3, 0) + circ(400, 410, 13, '#e8593b', 3.5) + arrowl([(290, 385), (360, 395)], INK, 6) + arrowl([(440, 395), (510, 385)], INK, 6) if False else ''
body += ''.join(circ(88 + (i % 3) * 28, 520 - (i // 3) * 26, 12, c, 3) for i, c in enumerate(['#e8593b', '#4aa3df', '#f6c744', '#5fae4a', '#8a4fb3']))
body += ''.join(circ(560 + (i % 3) * 28, 520 - (i // 3) * 26, 12, c, 3) for i, c in enumerate(['#f28c28', '#4aa3df', '#e8593b']))
body += circ(400, 360, 13, '#f6c744', 3.5) + arrowl([(250, 335), (360, 345)], INK, 6) + arrowl([(440, 345), (550, 335)], INK, 6) if False else ''
body += circ(400, 330, 14, '#f6c744', 3.5) + arrowl([(215, 300), (370, 322)], INK, 7) + arrowl([(430, 322), (585, 300)], INK, 7)
body += tx(150, 215, '− 1', 54, col='#c0584a') if False else ''
body += f'<text x="150" y="200" text-anchor="middle" style="font:700 56px sans-serif;fill:#c0584a;paint-order:stroke;stroke:#fff6e0;stroke-width:8px">−1</text>' + f'<text x="650" y="200" text-anchor="middle" style="font:700 56px sans-serif;fill:#2f8a3a;paint-order:stroke;stroke:#fff6e0;stroke-width:8px">+1</text>'
body += f'<text x="400" y="200" text-anchor="middle" style="font:700 56px sans-serif;fill:{INK};paint-order:stroke;stroke:#fff6e0;stroke-width:8px">= 0</text>'
body += tx(150, 575, 'loses one marble', 20) + tx(650, 575, 'wins one marble', 20)
put(U, 'expl.0', body.replace('arrowl', 'arrowl') + title('One gains, one loses, the total stays 0'))

# ================= patterns and symmetry =================
U = 'sci.patterns-symmetry.fractals-and-spirals.L4'
def angelfish(x, y, s=1):
    b = (poly([(-70, 0), (-20, -60), (40, -40), (80, 0), (40, 40), (-20, 60)], '#f6d36a', 5) + poly([(80, 0), (118, -34), (118, 34)], '#f6d36a', 5)
         + poly([(-20, -60), (-4, -96), (24, -52)], '#f6d36a', 4) + poly([(-20, 60), (-4, 96), (24, 52)], '#f6d36a', 4))
    for k, xx in enumerate((-40, -10, 20, 50)):
        h = 46 - abs(xx - 5) * .22
        b += f'<line x1="{xx}" y1="{-h}" x2="{xx}" y2="{h}" stroke="#2a5fa0" stroke-width="9" stroke-linecap="round"/>'
    b += circ(-48, -8, 7, '#fff', 3) + circ(-48, -8, 3, INK, 1)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
body = rect(30, 90, 250, 400, '#fffdf5', 5, 12) + angelfish(150, 290, 1.0) + tx(155, 150, 'stripes', 22) + tx(155, 430, 'Stripes slowly move', 19) + tx(155, 458, 'and split', 19)
def spread(x, y, r, col, name, note, h=150):
    g = f'<defs><radialGradient id="rd{x}"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
    return g + rect(x, y, 220, h, '#fffdf5', 5, 10) + f'<circle cx="{x+110}" cy="{y+h/2}" r="{r}" fill="url(#rd{x})"/>' + circ(x + 110, y + h / 2, 5, INK, 2) + tx(x + 110, y - 14, name, 21) + tx(x + 110, y + h + 28, note, 19)
body += spread(330, 115, 36, '#e8593b', 'Chemical A', 'spreads slowly') + spread(330, 355, 80, '#2a6eaf', 'Chemical B', 'spreads fast')
body += tx(670, 250, 'A makes more of', 19, 'start') if False else ''
body += rect(580, 150, 190, 170, '#fff', 4, 12) + tx(675, 190, 'A makes more', 19) + tx(675, 216, 'of itself and', 19) + tx(675, 242, 'of B.', 19) + tx(675, 280, 'B spreads fast', 19) + tx(675, 306, 'and stops A.', 19)
body += tx(675, 400, 'Together: spots', 20) + tx(675, 428, 'or stripes at', 20) + tx(675, 456, 'a set spacing', 20)
put(U, 'expl.9', body + title('Stripes from two spreading chemicals'))

U = 'sci.patterns-symmetry.symmetry-in-nature.L4'
def calpage(x, y, day, col):
    b = rect(x, y, 260, 230, '#fff', 5, 8) + rect(x, y, 260, 56, col, 5, 8) + tx(x + 130, y + 40, day, 25, col='#ffffff')
    for r in range(4):
        for c in range(7): b += circ(x + 32 + c * 33, y + 90 + r * 32, 3, GREY, 1.5)
    return b
def pendulum(x, y):
    return line(x, y, x - 50, y + 120, INK, 3) + line(x, y, x, y + 125, GREY, 2, '4 6') + line(x, y, x + 50, y + 120, INK, 3, '5 8') + circ(x - 50, y + 130, 14, '#e8593b', 3) + circ(x + 50, y + 130, 14, '#e8593b', 3).replace('fill="#e8593b"', 'fill="none"') + rect(x - 20, y - 10, 40, 12, '#8c93a6', 3)
body = calpage(80, 90, 'MONDAY', '#4aa3df') + calpage(460, 90, 'TUESDAY', '#e8a03b')
body += pendulum(210, 360) + pendulum(590, 360) + rect(110, 520, 200, 50, '#e6f3df', 4, 12) + tx(210, 553, 'same result', 22) + rect(490, 520, 200, 50, '#e6f3df', 4, 12) + tx(590, 553, 'same result', 22)
body += arrowl([(350, 200), (440, 200)], INK, 6) + tx(395, 170, 'later', 21) + tx(400, 450, 'The same swinging-weight experiment', 19) if False else ''
body += arrowl([(350, 205), (440, 205)], INK, 6) + tx(395, 180, 'a day later', 19) + tx(400, 345, 'same experiment', 19) if False else arrowl([(350, 205), (440, 205)], INK, 6) + tx(395, 180, 'a day later', 19)
put(U, 'expl.10', body + title('The laws are the same on both days'))

# ================= planet earth: borders and maps =================
def hills(x, y, n=7, seed=1, s=1):
    r = random.Random(seed); b = ''
    for _ in range(n):
        hx, hy = x + r.uniform(-90, 90) * s, y + r.uniform(-50, 50) * s
        b += poly([(hx - 22 * s, hy + 16 * s), (hx, hy - 24 * s), (hx + 22 * s, hy + 16 * s)], '#b59a6a', 3) + poly([(hx, hy - 24 * s), (hx + 7 * s, hy - 10 * s), (hx - 7 * s, hy - 10 * s)], '#fff', 2)
    return b
def land(x, y, w, h):
    return (rect(x, y, w, h, '#bfe3f5', 5, 8) + f'<path d="M{x+20},{y+h-20} L{x+20},{y+60} Q{x+60},{y+20} {x+w*.5},{y+30} Q{x+w-30},{y+10} {x+w-20},{y+70} L{x+w-20},{y+h-20}Z" fill="#e1efc4" stroke="{INK}" stroke-width="3"/>')
U = 'sci.planet-earth.landforms.L5'
def mp(x, y, bord, name):
    return land(x, y, 340, 330) + hills(x + 170, y + 150, 6, 3) + f'<path d="{bord}" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="14 8"/>' + tx(x + 170, y + 365, name, 20)
body = mp(40, 110, f'M60,110 L210,430', 'Map printed in country P') + mp(420, 110, f'M60,110 L210,430', 'Map printed in country Q')
body = land(40, 110, 340, 330) + hills(210, 260, 6, 3) + f'<path d="M150,140 C170,230 230,300 260,430" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="14 8"/>' + tx(210, 475, 'Map printed in country P', 20)
body += land(420, 110, 340, 330) + hills(590, 260, 6, 3) + f'<path d="M330,140 C500,230 530,300 640,430".replace("330","450") fill="none"/>' if False else ''
body += land(420, 110, 340, 330) + hills(590, 260, 6, 3) + f'<path d="M510,140 C520,230 590,300 640,430" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="14 8"/>' + tx(590, 475, 'Map printed in country Q', 20)
body += tx(400, 290, '≠', 44) if False else ''
body += tx(400, 530, 'Same land. The dashed border lines are in different places.', 19) + tx(400, 560, '(made-up countries and a made-up place)', 17)
put(U, 'term.9', body + title('Borders on different maps'))

U = 'sci.planet-earth.maps-and-directions.L5'
body = land(90, 100, 620, 400) + hills(400, 330, 16, 5, 1.8)
body += f'<path d="M280,110 C300,200 380,260 400,300 C420,340 480,400 520,495" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="3 12" stroke-linecap="round"/>'
body += tx(400, 545, 'A boundary: a line drawn by agreement.', 21) + tx(400, 575, 'On the ground there is only rock.', 21)
body += rect(520, 120, 170, 78, '#fff', 4, 10) + line(540, 150, 590, 150, RED, 5, '3 11') + tx(645, 156, 'boundary', 19) + poly([(545, 182), (562, 160), (579, 182)], '#b59a6a', 3) + tx(645, 186, 'mountains', 19)
put(U, 'term.33', body + title('A boundary through the mountains'))

def twomaps_hills(x, y, bord, name, col):
    return land(x, y, 340, 330) + hills(x + 170, y + 165, 8, 9, 1.2) + f'<path d="{bord}" fill="none" stroke="{col}" stroke-width="6" stroke-dasharray="14 8"/>' + tx(x + 170, y + 365, name, 20)
body = twomaps_hills(40, 110, 'M120,125 C140,230 120,280 190,440', 'The map of one country', RED).replace('M120,125 C140,230 120,280 190,440', 'M150,125 C170,230 150,290 220,430')
body = land(40, 110, 340, 330) + hills(210, 275, 8, 9, 1.2) + f'<path d="M150,125 C170,230 150,290 220,430" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 8"/>' + tx(210, 475, 'Map of one country', 20)
body += land(420, 110, 340, 330) + hills(590, 275, 8, 9, 1.2) + f'<path d="M530,125 C500,230 470,300 540,430" fill="none" stroke="{BLUE}" stroke-width="6" stroke-dasharray="14 8"/>' + tx(590, 475, 'Map of another country', 20)
body += tx(400, 530, 'Each map claims the same hills for its own country.', 19) + tx(400, 560, '(made-up countries and a made-up place)', 17)
put(U, 'term.34', body + title('Two claims on the same hills'))

U = 'sci.planet-earth.rocks.L4'
body = ''
zeros = '1' + '0' * 9
for i, ch in enumerate(zeros):
    gx = 60 + i * 66 + (14 if i >= 1 else 0) + 20 * ((i - 1) // 3 if i >= 1 else 0)
    body += rect(gx - 4, 230, 56, 96, '#e8593b' if ch == '1' else '#fffdf5', 5, 10) + f'<text x="{gx+24}" y="298" text-anchor="middle" style="font:700 62px sans-serif;fill:{"#fff" if ch=="1" else INK}">{ch}</text>'
body += tx(400, 175, 'one billion', 36) if False else f'<text x="400" y="180" text-anchor="middle" class="t" style="font-size:40px">1,000,000,000</text>'
body += tx(400, 410, 'a 1 followed by nine zeros', 25) + tx(400, 450, 'a thousand million', 25) + tx(400, 520, 'Earth is about 4.5 of these years old', 21)
put(U, 'term.32', body + title('A billion'))

U = 'sci.planet-earth.soil-and-crops.L5'
body = f'<rect x="20" y="90" width="760" height="460" rx="10" fill="#e8f1d2" stroke="{INK}" stroke-width="5"/>'
body += f'<path d="M20,100 L330,100 L330,380 Q200,420 20,330Z" fill="#c9b27a" stroke="none"/>'
for r in range(6):
    body += f'<path d="M30,{140+r*38} Q130,{120+r*38} 320,{150+r*38}" fill="none" stroke="#6b4a2e" stroke-width="12" opacity=".6"/>'
body += f'<path d="M560,380 L780,330 L780,550 L560,550Z" fill="{OCEAN}"/>' if False else ''
body += f'<path d="M640,550 L640,400 Q690,360 780,350 L780,550Z" fill="{OCEAN}" stroke="none"/><path d="M520,430 Q590,350 700,360 L780,350 L780,550 L520,550Z" fill="{OCEAN}" stroke="none"/>'
body += f'<path d="M470,340 Q540,400 700,420 Q640,330 560,300Z" fill="#7fc15a" stroke="{INK}" stroke-width="4"/>'
RV = [(30, 330), (130, 320), (230, 330), (330, 300), (380, 280)]
body += f'<path d="M30,300 C120,330 200,270 330,290 L400,300 L470,330 Q520,370 600,395" fill="none" stroke="#7fb7e6" stroke-width="20" stroke-linecap="round"/>'
body += f'<ellipse cx="300" cy="288" rx="90" ry="48" fill="#7fb7e6" stroke="{INK}" stroke-width="4"/>'
body += rect(388, 262, 22, 72, '#8c93a6', 4, 3)
for i in range(11): body += circ(60 + i * 22, 322 - (i % 3) * 9 + (6 if i > 4 else 0), 5, '#8a5a2b', 2)
for i in range(6): body += circ(240 + i * 14, 285 + (i % 2) * 8, 5, '#8a5a2b', 2)
for i in range(2): body += circ(430 + i * 40, 318 + i * 22, 5, '#8a5a2b', 2)
for i in range(4): body += circ(540 + i * 22, 375 + (i % 2) * 14, 5, '#8a5a2b', 2)
body += tx(150, 215, 'Hills: dark fields', 21) + tx(300, 238, 'Reservoir', 20) + tx(399, 250, 'Dam', 21) + tx(560, 300, 'Delta', 21) + tx(700, 470, 'Sea', 22)
body += tx(250, 480, 'Brown dots: silt carried by the river', 19) + tx(250, 508, 'the dam holds much of it back', 19)
put(U, 'story.2', body + title('A river from the hills to the sea'))

U = 'sci.planet-earth.maps-and-directions.L4'
body = rect(30, 80, 740, 500, '#dcebc4', 5, 12)
for x in (260, 540): body += rect(x - 14, 80, 28, 500, ROAD if False else '#f4efe0', 0, 0)
body += rect(30, 330, 740, 28, '#f4efe0', 0, 0) + line(30, 344, 770, 344, '#d8d0b8', 2, '10 10') + line(260, 80, 260, 580, '#d8d0b8', 2, '10 10') + line(540, 80, 540, 580, '#d8d0b8', 2, '10 10')
def building(x, y, w, h, col, sym, name):
    b = rect(x, y, w, h, col, 5, 4) + rect(x + w / 2 - 12, y + h - 24, 24, 24, '#6b4a2e', 3) + sym(x + w / 2, y + h / 2 - 12)
    px, py = x + w / 2 + 40, y + h + 22
    b += ell_(px, py + 4, 8, 11, '#8a4fb3', 3) + circ(px, py - 14, 6, '#8a4fb3', 3)
    return b + tx(x + w / 2, y - 12, name, 20)
sym_post = lambda x, y: rect(x - 18, y - 12, 36, 24, '#fff', 3, 2) + f'<path d="M{x-18},{y-12} L{x},{y+3} L{x+18},{y-12}" fill="none" stroke="{INK}" stroke-width="3"/>'
sym_clinic = lambda x, y: rect(x - 16, y - 16, 32, 32, '#fff', 3, 4) + f'<path d="M{x},{y-10} V{y+10} M{x-10},{y} H{x+10}" stroke="{RED}" stroke-width="7"/>'
sym_school = lambda x, y: line(x, y + 16, x, y - 18, INK, 4) + poly([(x, y - 18), (x + 26, y - 10), (x, y - 2)], ORG, 3)
sym_bus = lambda x, y: rect(x - 24, y - 12, 48, 26, '#f6c744', 3, 5) + circ(x - 12, y + 16, 6, INK, 2) + circ(x + 12, y + 16, 6, INK, 2) + rect(x - 18, y - 6, 14, 10, '#fff', 2) + rect(x + 2, y - 6, 14, 10, '#fff', 2)
sym_market = lambda x, y: poly([(x - 24, y - 4), (x - 18, y - 18), (x + 18, y - 18), (x + 24, y - 4)], '#e8593b', 3) + rect(x - 20, y - 4, 40, 18, '#fff', 3) + circ(x - 8, y + 5, 5, '#5fae4a', 2) + circ(x + 8, y + 5, 5, ORG, 2)
body += building(70, 150, 130, 100, '#f0c27b', sym_post, 'Post office') + building(300, 140, 130, 110, '#f2e4c8', sym_clinic, 'Clinic') + building(590, 140, 150, 110, '#e8a07a', sym_school, 'School')
body += rect(100, 410, 130, 12, '#8c93a6', 3) + sym_bus(165, 455) + tx(165, 520, 'Bus stop', 20) + ell_(250, 470, 8, 11, '#8a4fb3', 3) + circ(250, 452, 6, '#8a4fb3', 3)
body += building(330, 400, 170, 100, '#d9e8a8', sym_market, 'Market')
body += circ(650, 450, 42, '#9fd4f0', 4) + tx(650, 462, '', 1) + tx(650, 525, 'Big tree', 20) + circ(650, 450, 18, '#5fae4a', 3)
body += rect(50, 535, 250, 30, '#fff', 3, 8) + ell_(72, 551, 6, 8, '#8a4fb3', 2) + tx(94, 557, '= a person at the door', 16, 'start')
body += f'<g transform="translate(730 110)"><circle r="26" fill="#fff" stroke="{INK}" stroke-width="3"/><polygon points="0,-20 7,4 -7,4" fill="{RED}" stroke="{INK}" stroke-width="2.5"/>{T(0, 21, "N", "s")}</g>' if False else ''
put(U, 'expl.3', body + title('A neighbourhood and its services'))

# ================= sky =================
U = 'sci.sky.exploring-space.L5'
f = Fmap(96, 172, 396, 58, 106, 3, 33)
ph = (f.P(80.2, 16.5))
gcs = [f.P(66, 24), f.P(84, 32), f.P(99, 11)]
sats = [(g[0], 112) for g in gcs]
body = rect(20, 60, 760, 100, '#1f2a5c', 5, 12) if False else rect(20, 60, 760, 100, '#1f2a5c', 5, 12) + ''.join(f'<circle cx="{40+k*53}" cy="{75+(k*37)%70}" r="2" fill="#fff"/>' for k in range(14))
body += india(f, {'_all': '#d7ebb8'}) + fin(f)
cols = ['#e8593b', '#4aa3df', '#8a4fb3']
circs = ''
for (sx, sy), gc, c in zip(sats, gcs, cols):
    r = math.hypot(gc[0] - ph[0], gc[1] - ph[1])
    circs += f'<circle cx="{gc[0]:.0f}" cy="{gc[1]:.0f}" r="{r:.0f}" fill="none" stroke="{c}" stroke-width="5"/>' + line(sx, sy + 20, gc[0], gc[1], c, 3, '4 8') + circ(gc[0], gc[1], 6, c, 2)
clipd = f'<defs><clipPath id="gpsc"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath></defs><g clip-path="url(#gpsc)">{circs}</g>'
body += clipd + ''.join(M.sat(sx, sy, 1.5) for sx, sy in sats)
px, py = ph
body += rect(px - 12, py - 22, 24, 40, '#3a3f5c', 3, 5) + rect(px - 8, py - 16, 16, 24, '#9fd4f0', 1.5) + tx(px + 20, py + 44, 'phone', 20, 'start')
body += tx(400, 592, 'Each satellite gives a distance: a circle. The phone is where the circles meet.', 18)
put(U, 'term.18', body + title('How GPS finds the phone'))

f = centred(380, 67, 82, 22, 35, 160)
body = india(f, {'_all': '#d7ebb8'}) + fin(f, ell(f, 74.5, 28.0, 4.6, 3.4, '#4a5a8a', .55))
cx1, cy1 = f.P(74.5, 28.0)
y1 = 70
body += tx(cx1, cy1 + 6, 'more mass', 20) + tx(cx1, cy1 + 30, 'below', 20)
a1 = (cx1 - 230, 78); a2 = (cx1 - 440 + 120, 78)
a1 = (cx1 - 40, 92); a2 = (cx1 - 220, 92)
body += line(a2[0], a2[1] + 20, a1[0] - 20, a1[1] + 20, GREY, 3, '2 8') if False else ''
body += M.sat(*a2, 1.4) + M.sat(*a1, 1.4) + line(a2[0] + 36, a2[1], a1[0] - 36, a1[1], INK, 4, '3 7')
body += tx((a1[0] + a2[0]) / 2, 128, 'about 220 km apart', 18)
body += arrowl([(a1[0] + 40, a1[1]), (a1[0] + 110, a1[1])], INK, 6) + tx(a1[0] + 80, a1[1] - 26, 'moving', 18) if False else arrowl([(a1[0] + 40, a1[1]), (a1[0] + 100, a1[1])], INK, 6)
body += line(a1[0], a1[1] + 24, cx1 - 26, cy1 - 16, '#4a5a8a', 3, '4 7') + tx(cx1 + 150, 330, 'A heavy patch pulls', 19, 'start') + tx(cx1 + 150, 356, 'the first satellite', 19, 'start') + tx(cx1 + 150, 382, 'ahead a little', 19, 'start')
put(U, 'expl.13', body + title('Two satellites feel the pull of the ground'))

U = 'sci.sky.sun-moon-stars.L4'
body = rect(150, 70, 500, 510, '#fffdf5', 5, 8) + rect(150, 70, 500, 100, '#e6ecf5', 5, 8) + tx(400, 112, 'LETTERHEAD OF AN OFFICE', 22) + tx(400, 142, '(an example page)', 17)
body += circ(205, 120, 34, '#f4e8c0', 3) + f'<circle cx="205" cy="120" r="22" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="3 4"/>' + tx(205, 163, 'stamp', 14)
body += rect(260, 200, 340, 44, '#fff0b8', 4, 6) + tx(430, 232, 'Saka date: 1 Chaitra 1948', 24)
body += arrowl([(700, 150), (610, 218)], RED, 6) + tx(715, 130, 'Saka date', 24, 'end') if False else arrowl([(700, 160), (612, 216)], RED, 6) + tx(700, 145, 'Saka date', 24)
for k in range(9): body += line(185, 290 + k * 30, 615 - (k % 3) * 60 if k % 4 == 3 else 615, 290 + k * 30, '#cfd6e0', 8)
body += tx(400, 600, 'The Saka date sits near the top of an official page', 17) if False else ''
put(U, 'term.22', body + title('The Saka date on a page'))

U = 'sci.sound.doppler-and-shock.L5'
body = rect(30, 80, 740, 480, '#e1efc4', 5, 8) + f'<path d="M30,470 Q150,430 260,490 Q380,560 480,500 Q620,420 770,470 L770,560 L30,560Z" fill="{OCEAN}" stroke="{INK}" stroke-width="4"/>'
body += poly([(30, 230), (770, 130), (770, 250), (30, 350)], '#f6c744', 0, 'fill-opacity=".45"') + line(30, 290, 770, 190, '#f2a516', 3, '0 1') if False else ''
bandp = [(30, 370), (770, 240), (770, 120), (30, 250)]
body += poly(bandp, '#f6c744', 3, 'fill-opacity=".5"') + line(30, 310, 770, 180, INK, 5, '14 10')
for tx_, ty_ in ((120, 160), (330, 420), (600, 120), (610, 330), (200, 340)): body += circ(tx_, ty_, 7, '#c9a36a', 3)
jx, jy = 560, 215
body += f'<g transform="translate({jx} {jy}) rotate(-10)">' + poly([(-52, 0), (30, -9), (62, 0), (30, 9)], '#dfe6f0', 4) + poly([(-6, 0), (-30, -36), (-14, -36), (14, -6)], '#dfe6f0', 4) + poly([(-6, 0), (-30, 36), (-14, 36), (14, 6)], '#dfe6f0', 4) + poly([(-50, 0), (-62, -16), (-52, -16), (-40, -2)], '#dfe6f0', 3) + '</g>'
body += rect(40, 90, 250, 50, '#fff', 4, 10) + tx(165, 124, 'jet flying faster than sound', 17)
body += rect(430, 350, 330, 56, '#fff', 4, 10) + tx(595, 386, 'boom carpet: tens of km wide', 19)
body += line(60, 535, 140, 535, INK, 5) + tx(100, 520, '25 km', 17) if False else ''
body += line(100, 520, 200, 520, INK, 5) + line(100, 510, 100, 530, INK, 4) + line(200, 510, 200, 530, INK, 4) + tx(150, 500, '25 km', 17) + tx(400, 592, 'A made-up map', 17)
put(U, 'term.30', body + title('The boom carpet under a jet'))

# ================= forecast scheme =================
U = 'sci.planet-earth.volcanoes-and-earthquakes.L5'
body = rect(50, 110, 280, 88, '#fff', 5, 12) + tx(190, 148, 'Earthquakes', 21) + tx(190, 178, 'of long ago', 21)
body += rect(50, 230, 280, 88, '#fff', 5, 12) + tx(190, 268, 'Squeeze measured', 21) + tx(190, 298, 'on the rocks', 21)
body += arrowl([(335, 154), (390, 210)], INK, 6) + arrowl([(335, 274), (390, 220)], INK, 6)
body += rect(395, 150, 355, 120, '#ffe3d6', 5, 14) + tx(572, 192, 'Forecast', 27) + tx(572, 224, 'the chance of strong', 19) + tx(572, 250, 'shaking over many years', 19)
body += arrowl([(572, 278), (572, 340)], INK, 6)
body += rect(395, 345, 355, 120, '#fff', 5, 14) + tx(572, 378, 'India\'s zone map: II to V', 21)
for i, (z, c) in enumerate((('II', '#f6e7c8'), ('III', '#f2c58a'), ('IV', '#e8905a'), ('V', '#c0504a'))):
    body += rect(415 + i * 84, 395, 74, 54, c, 4, 6) + tx(452 + i * 84, 432, z, 24)
body += tx(400, 520, 'A forecast says how likely, not which day', 21) + tx(400, 552, 'Higher zone number: stronger shaking likely', 19)
put(U, 'term.23', body + title('How the zone map is made'))

# ================= music =================
def stairs(names, hi, up, uid, key, ttl, sub):
    n = len(names); body = ''
    for i, nm in enumerate(names):
        x = 110 + i * 190; yb = 470; top = 440 - i * 90
        body += rect(x, top, 190, yb - top + 40, '#f4e2b8' if i != hi else '#ffe08a', 4, 4)
        nx, ny = x + 95, top - 28
        body += ell_(nx, ny, 26, 18, '#8a4fb3' if i == hi else '#4aa3df', 4) + line(nx + 26, ny, nx + 26, ny - 62, INK, 4) + tx(x + 95, top + 52, nm, 24 if i == hi else 22)
    hx = 110 + hi * 190 + 95
    ax = hx - (95 if up else -95)
    body += tx(400, 130, sub, 24)
    return body
def stair_pic(uid, key, ttl, names, hi, up, sub):
    body = ''
    for i, nm in enumerate(names):
        x = 90 + i * 200; top = 470 - i * 80
        body += rect(x, top, 200, 560 - top, '#ffe08a' if i == hi else '#f4e2b8', 4, 4)
        nx, ny = x + 100, top - 26
        body += ell_(nx, ny, 28, 19, '#8a4fb3' if i == hi else '#4aa3df', 4) + line(nx + 28, ny, nx + 28, ny - 64, INK, 4) + tx(x + 100, top + 58, nm, 26 if i == hi else 22)
    # arrow between the plain note and the changed one
    other = hi + (1 if not up else -1)
    ox, oy = 90 + other * 200 + 100, 470 - other * 80 - 26
    hx, hy = 90 + hi * 200 + 100, 470 - hi * 80 - 26
    body += arrowl([(ox, oy - 90), (hx, hy - 90)], RED, 7)
    body += tx(400, 130, sub, 25)
    put(uid, key, body + title(ttl))
stair_pic('sci.sound.music.L5', 'term.12', 'Komal re: a step lower', ['Sa', 'komal re', 're'], 1, False, 'komal re sits a step below re')
stair_pic('sci.sound.music.L5', 'term.13', 'Tivra ma: a step higher', ['ma', 'tivra ma', 'pa'], 1, True, 'tivra ma sits a step above ma')

U = 'sci.sound.music.L4'
pos = {'S': (130, 440), 'R': (270, 360), 'G': (410, 280), 'P': (550, 200), 'D': (690, 150)}
body = rect(40, 90, 720, 460, '#f4efe0', 5, 14) + ''.join(line(60, 130 + k * 85, 740, 130 + k * 85, '#e2dcc8', 2) for k in range(5))
ups = [('S', 'R'), ('R', 'G'), ('G', 'P'), ('P', 'D')]
for a, b in ups:
    (x0, y0), (x1, y1) = pos[a], pos[b]
    body += arrowl([(x0 + 28, y0 - 14), (x1 - 30, y1 + 12)], '#2f8a3a', 7)
for a, b in (('D', 'P'), ('P', 'G'), ('G', 'R')):
    (x0, y0), (x1, y1) = pos[a], pos[b]
    body += f'<path d="M{x0-22},{y0+30} Q{(x0+x1)/2+10},{(y0+y1)/2+80} {x1+26},{y1+34}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>' + f'<polygon points="{pts([(x1+26,y1+34),(x1+46,y1+58),(x1+52,y1+26)])}" fill="{RED}" stroke="{RED}" stroke-width="2"/>'
for k, (x, y) in pos.items(): body += circ(x, y, 30, '#fff0b8', 5) + f'<text x="{x}" y="{y+11}" text-anchor="middle" style="font:700 30px sans-serif;fill:{INK}">{k}</text>'
body += line(70, 520, 110, 520, '#2f8a3a', 7) + tx(125, 527, 'goes up', 20, 'start') + line(250, 520, 290, 520, RED, 7) + tx(305, 527, 'goes down', 20, 'start') + tx(740, 527, 'raga: a path through the notes', 20, 'end')
put(U, 'term.32', body + title('A raga is like a map of paths'))

U = 'sci.sound.music.L5'
def mouth(x, y):
    return (f'<path d="M{x-62},{y} Q{x-30},{y-36} {x},{y-26} Q{x+30},{y-36} {x+62},{y} Q{x+30},{y+50} {x},{y+52} Q{x-30},{y+50} {x-62},{y}Z" fill="#c0584a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-48},{y+2} Q{x},{y-14} {x+48},{y+2}" fill="#fff" stroke="{INK}" stroke-width="3"/><ellipse cx="{x}" cy="{y+30}" rx="26" ry="12" fill="#8a2f2f"/>')
body = mouth(130, 190) + f'<path d="M230,120 h330 a20,20 0 0 1 20,20 v90 a20,20 0 0 1 -20,20 h-330 l-40,32 l10,-52 a20,20 0 0 1 -0,0 v-70 a20,20 0 0 1 20,-20z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
syl = ['ta', 'ka', 'di', 'mi']
for i, sy in enumerate(syl): body += f'<text x="{250+i*85}" y="205" style="font:700 46px sans-serif;fill:{INK}">{sy}</text>'
cx, cy = 400, 440
body += ell_(cx, cy + 0, 190, 100, '#c9a36a', 5) + ell_(cx, cy, 150, 76, '#f4e8c8', 4)
mk = [(cx - 90, cy + 10), (cx - 30, cy - 18), (cx + 30, cy - 18), (cx + 90, cy + 10)]
for i, (mx, my) in enumerate(mk):
    body += circ(mx, my, 15, '#e8593b', 3) + f'<text x="{mx}" y="{my+7}" text-anchor="middle" style="font:700 19px sans-serif;fill:#fff;stroke:none">{i+1}</text>'
    body += arrowl([(250 + i * 85 + 22, 222), (mx, my - 22 + (0 if i in (0, 3) else 8))], INK, 3, '4 6') if False else line(250 + i * 85 + 22, 222, mx, my - 20, INK, 3, '3 7')
body += tx(400, 580, 'Each spoken syllable matches one stroke on the drum', 19)
put(U, 'term.26', body + title('Konnakol: say the strokes'))

body = ''
cx, cy, R = 560, 360, 140
for k in range(8):
    a = -math.pi / 2 + k * 2 * math.pi / 8; x, y = cx + R * math.cos(a), cy + R * math.sin(a)
    body += circ(x, y, 24, RED if k == 0 else '#fff0b8', 4) + f'<text x="{x}" y="{y+8}" text-anchor="middle" style="font:700 22px sans-serif;fill:{"#fff" if k==0 else INK};stroke:none">{k+1}</text>'
body += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 9"/>' + tx(cx, cy - 4, 'cycle of', 21) + tx(cx, cy + 24, '8 beats', 21) + tx(cx + 40, cy - R - 42, 'sam', 22) if False else ''
body = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 9"/>' + body + tx(cx, cy - 4, 'cycle of', 21) + tx(cx, cy + 24, '8 beats', 21) + tx(cx + 62, cy - R - 38, 'sam', 22)
for i in range(3):
    x = 50 + i * 100
    body += rect(x, 150, 90, 120, '#e6f3df', 4, 10) + tx(x + 45, 190, 'phrase', 17) + tx(x + 45, 214, str(i + 1), 28)
    nums = [(i * 3 + j) % 8 + 1 for j in range(3)]
    body += ''.join(f'<text x="{x+16+j*29}" y="256" text-anchor="middle" style="font:700 20px sans-serif;fill:{RED if nums[j]==1 and i==2 else INK}">{nums[j]}</text>' for j in range(3))
body += arrowl([(60, 300), (330, 300)], INK, 5) + tx(195, 335, 'played without a rest', 19)
body += circ(320, 262, 0, 'none', 0) if False else ''
body += arrowl([(310, 232), (440, 232), (505, 250)], RED, 5) if False else ''
body += rect(50, 380, 280, 80, '#fff', 4, 12) + tx(190, 414, 'The third phrase ends', 20) + tx(190, 442, 'exactly on sam', 20)
body += tx(190, 520, '3 beats  x  3 phrases  =  9 beats', 20) + tx(190, 548, 'start on sam, land on sam again', 18)
put(U, 'term.27', body + title('Tihai: three phrases, one landing'))

def songmap(key, nodes, edges, hi, ttl, note):
    body = ''
    for (a, b, bend) in edges:
        (x0, y0), (x1, y1) = nodes[a][:2], nodes[b][:2]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0; d = math.hypot(dx, dy) or 1
        ox, oy = -dy / d * bend, dx / d * bend
        sx, sy = x0 + dx / d * 78, y0 + dy / d * 46 if False else y0 + dy / d * 46
        ex, ey = x1 - dx / d * 78, y1 - dy / d * 46
        body += f'<path d="M{sx:.1f},{sy:.1f} Q{mx+ox:.1f},{my+oy:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{RED if bend else INK}" stroke-width="6" stroke-linecap="round"/>'
        qx, qy = mx + ox, my + oy; ang = math.atan2(ey - qy, ex - qx)
        body += f'<polygon points="{pts([(ex,ey),(ex-20*math.cos(ang-.45),ey-20*math.sin(ang-.45)),(ex-20*math.cos(ang+.45),ey-20*math.sin(ang+.45))])}" fill="{RED if bend else INK}"/>'
    for k, (x, y, nm) in nodes.items():
        h = k in hi
        body += rect(x - 80, y - 46, 160, 92, '#ffe08a' if h else '#fff', 5 if h else 4, 16) + tx(x, y + 8, nm, 25 if h else 22)
    put('sci.sound.music.L5', key, body + tx(400, 580, note, 20) + title(ttl))
car = {0: (160, 250, 'pallavi'), 1: (400, 250, 'anupallavi'), 2: (640, 250, 'charanam')}
songmap('term.29', car, [(0, 1, 0), (1, 2, 0), (2, 0, -150)], (0,), 'Pallavi: the part you return to', 'Carnatic song: after each part, back to the pallavi')
songmap('term.30', car, [(0, 1, 0), (1, 2, 0), (2, 0, -150)], (2,), 'Charanam: a later part', 'After the charanam, the singer returns to the pallavi')
film = {0: (400, 160, 'mukhda'), 1: (160, 400, 'antara 1'), 2: (640, 400, 'antara 2')}
songmap('term.31', film, [(0, 1, 70), (1, 0, 70), (0, 2, 70), (2, 0, 70)], (0,), 'Mukhda: the part that returns', 'Hindi film song: after each antara, back to the mukhda') if False else None
def filmmap():
    nodes = {0: (400, 150, 'mukhda'), 1: (150, 420, 'antara 1'), 2: (650, 420, 'antara 2')}
    body = ''
    for a, b in ((0, 1), (1, 0), (0, 2), (2, 0)):
        (x0, y0), (x1, y1) = nodes[a][:2], nodes[b][:2]
        dx, dy = x1 - x0, y1 - y0; d = math.hypot(dx, dy); nx, ny = -dy / d, dx / d
        sgn = 1 if (a, b) in ((0, 1), (2, 0)) else -1
        off = 36
        sx, sy = x0 + dx / d * 90 + nx * off, y0 + dy / d * 58 + ny * off
        ex, ey = x1 - dx / d * 90 + nx * off, y1 - dy / d * 58 + ny * off
        col = RED if b == 0 else INK
        body += arrowl([(sx, sy), (ex, ey)], col, 6)
    for k, (x, y, nm) in nodes.items():
        h = k == 0
        body += rect(x - 80, y - 46, 160, 92, '#ffe08a' if h else '#fff', 5 if h else 4, 16) + tx(x, y + 8, nm, 25 if h else 22)
    body += tx(400, 300, 'black: on to the verse', 19) if False else ''
    body += tx(400, 560, 'Hindi film song: after each antara, back to the mukhda', 20)
    put('sci.sound.music.L5', 'term.31', body + title('Mukhda: the part that returns'))
filmmap()

# tables for the experiments
def table(x, y, cols, rows, cw, rh, head='#e6ecf5'):
    b = ''
    for j, c in enumerate(cols): b += rect(x + sum(cw[:j]), y, cw[j], rh, head, 4) + tx(x + sum(cw[:j]) + cw[j] / 2, y + rh * .64, c, 20)
    for i, r in enumerate(rows):
        for j, c in enumerate(r): b += rect(x + sum(cw[:j]), y + rh * (i + 1), cw[j], rh, '#fffdf5', 4) + (tx(x + sum(cw[:j]) + cw[j] / 2, y + rh * (i + 1) + rh * .64, c, 22) if c else '')
    return b
body = table(60, 150, ['Free length', 'Pitch (tuner)', 'How many times higher'], [['8 cm', '', ''], ['4 cm', '', 'about 4'], ['2 cm', '', 'about 4']], [190, 220, 270], 86)
body += f'<circle cx="{60+190+220+135+34}" cy="{150+86*2.5}" r="40" fill="none" stroke="{RED}" stroke-width="6"/>' if False else ''
body += f'<ellipse cx="{60+190+220+135}" cy="{150+86*3+43}" rx="70" ry="38" fill="none" stroke="{RED}" stroke-width="6"/>'
body += tx(400, 520, 'Halve the free length twice, read each pitch,', 21) + tx(400, 552, 'then work out how many times higher each note is', 21)
put(U, 'setup.e1.3', body + title('Compare the notes'))

e2 = [('Steel glass tap', [4, 4, 4, 4]), ('Hummed note', [5, 3, 4, 2]), ('Rubbing a balloon', [1, 5, 2, 5]), ('Tearing paper', [2, 3, 2, 3]),
      ('Rice in a bowl', [3, 5, 4, 4]), ('Spoon on steel plate', [1, 2, 1, 3]), ('Temple bell', [5, 5, 4, 5]), ('Rain', [4, 5, 5, 3])]
body = table(40, 75, ['Sound', 'A', 'B', 'C', 'D'], [[n] + [str(v) for v in r] for n, r in e2], [270, 110, 110, 110, 110], 48, '#e6ecf5')
body += f'<ellipse cx="{40+270+220}" cy="{120+48*3-24+0}" rx="250" ry="29" fill="none" stroke="#2f8a3a" stroke-width="6"/>' if False else ''
i_best = 0; i_worst = 2
body += f'<rect x="36" y="{75+48*(i_best+1)-3}" width="716" height="54" rx="12" fill="none" stroke="#2f8a3a" stroke-width="6"/>'
body += f'<line x1="44" y1="{75+48*(i_worst+2)-6}" x2="746" y2="{75+48*(i_worst+2)-6}" stroke="{RED}" stroke-width="7"/>'
body += line(54, 560, 90, 560, '#2f8a3a', 7) + tx(100, 567, 'most agreed', 19, 'start') + line(280, 560, 316, 560, RED, 7) + tx(326, 567, 'least agreed', 19, 'start') + tx(750, 567, 'made-up ratings, 1 to 5', 17, 'end')
put(U, 'setup.e2.2', body + title('Compare the ratings'))

# ================= Gondwana and India's journey (plate-motion model, Muller et al. 2019, CC BY 4.0) =================
import m482_rot as PM
F50 = json.load(open(GEO + 'ne_50m_admin_0_countries.geojson'))['features']
def rings50(pred): return [r for f in F50 if pred(f['properties']) for r in rings_of(f['geometry'])]
def clip_lat(r, la0):
    out = []
    for i in range(len(r)):
        a, b = r[i], r[(i + 1) % len(r)]; ia, ib = a[1] <= la0, b[1] <= la0
        if ia: out.append(a)
        if ia != ib:
            t = (la0 - a[1]) / (b[1] - a[1]); out.append((a[0] + t * (b[0] - a[0]), la0))
    return out
ARAB = ('SAU', 'YEM', 'OMN', 'ARE', 'QAT', 'KWT', 'BHR')
INDIA_P = [c for r in [r for f in CN if f['properties']['ADM0_A3'] in ('IND', 'LKA') for r in rings_of(f['geometry'])] for c in [clip_lat(r[::3], 24.5)] if len(c) > 2]
LANDS = {'South America': (201, rings50(lambda p: p['CONTINENT'] == 'South America')),
         'Africa': (701, rings50(lambda p: p['CONTINENT'] == 'Africa' and p['ADM0_A3'] != 'MDG')),
         'Madagascar': (702, rings50(lambda p: p['ADM0_A3'] == 'MDG')),
         'Australia': (801, rings50(lambda p: p['ADM0_A3'] == 'AUS')),
         'Antarctica': (802, rings50(lambda p: p['CONTINENT'] == 'Antarctica')),
         'India': (501, INDIA_P),
         'Arabia': (503, rings50(lambda p: p['ADM0_A3'] in ARAB)),
         'Eurasia': (301, rings50(lambda p: p['CONTINENT'] in ('Asia', 'Europe') and p['ADM0_A3'] not in ARAB + ('IND', 'LKA', 'RUS')) + [r for r in rings50(lambda p: p['ADM0_A3'] == 'RUS')])}
GCOL = {'South America': '#e8b46a', 'Africa': '#9ad07a', 'Madagascar': '#9ad07a', 'Australia': '#f4a0a0', 'Antarctica': '#e4ecf7', 'India': '#c9a2e0', 'Arabia': '#d9d0a0', 'Eurasia': '#d9d0a0'}
def recon(t, frame=701, which=None, sub=1):
    return {k: [[PM.reconstruct(pl, t, x, y, frame) for x, y in r[::sub]] for r in rs] for k, (pl, rs) in LANDS.items() if (not which or k in which)}
def draw_land(rc, ringfn, cols=GCOL):
    """merge countries of one land: thick ink under, colour over, so no inner borders show"""
    s = ''
    for k, rs in rc.items():
        ds = [d for d in (ringfn(r) for r in rs) if d]
        s += ''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>' for d in ds)
    for k, rs in rc.items():
        ds = [d for d in (ringfn(r) for r in rs) if d]
        s += ''.join(f'<path d="{d}" fill="{cols[k]}" stroke="{cols[k]}" stroke-width="2.5" stroke-linejoin="round"/>' for d in ds)
    return s
def gw_globe(g, rc):
    return (f'<defs><clipPath id="{g.id}"><circle cx="{g.cx}" cy="{g.cy}" r="{g.R}"/></clipPath></defs><circle cx="{g.cx}" cy="{g.cy}" r="{g.R}" fill="{OCEAN}"/>'
            f'<g clip-path="url(#{g.id})">' + draw_land(rc, g.ring) + '{X}</g>'
            f'<circle cx="{g.cx}" cy="{g.cy}" r="{g.R}" fill="none" stroke="{INK}" stroke-width="5"/>')
GW_T = 200
GW = recon(GW_T)
GWG = Globe(400, 325, 250, -38, 22)
SITES = {'leaf': {'South America': (-50, -25), 'Africa': (26, -29), 'India': (86.5, 23.3), 'Australia': (150, -33), 'Antarctica': (165, -84)}}
PLATE = {k: v[0] for k, v in LANDS.items()}
def site(land, lon, lat, t=GW_T): return PM.reconstruct(PLATE[land], t, lon, lat, 701)
def gp(land, lon, lat):
    p = GWG.at(*site(land, lon, lat)); return p
def leaf(x, y, rot=-30, s=1):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})"><path d="M-17,0 Q0,-12 17,0 Q0,12 -17,0Z" fill="#3f8a3a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<line x1="-15" y1="0" x2="15" y2="0" stroke="#fff6e0" stroke-width="2"/></g>')
def meso(x, y, s=1):
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s})"><path d="M-22,0 Q-8,-8 6,-4 Q16,-2 22,-9 L28,-3 Q16,4 6,5 Q-8,8 -22,0Z" fill="#fff6e0" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><circle cx="-14" cy="-1" r="2" fill="{INK}"/></g>')
def scratch(x, y):
    return ''.join(line(x - 12 + k * 8, y + 10, x - 2 + k * 8, y - 10, '#2a5fa0', 3.5) for k in range(3))
NAMES = {'South America': (-66, -4, 'South America'), 'Africa': (18, 12, 'Africa'), 'India': (78, 13, 'India'), 'Australia': (130, -22, 'Australia'), 'Antarctica': (90, -76, 'Antarctica')}
def names(sizes=None):
    s = ''
    for k, (lo, la, nm) in NAMES.items():
        x, y = site(k, lo, la); p = GWG.at(x, y)
        if p: s += tx(p[0], p[1] + 6, nm, 19 if k != 'India' else 16)
    return s
def gw_pic(uid, key, ttl, extra, foot=''):
    body = gw_globe(GWG, GW).replace('{X}', '') + names() + extra
    put(uid, key, body + title(ttl) + foot)
LAT = '' 
gw_pic('sci.planet-earth.structure-of-earth.L4', 'term.46', 'Gondwana: the southern lands joined', '', tx(400, 590, 'The lands as they fitted about 200 million years ago (plate-motion model)', 17))

# term.26 and expl.14: same fossils on every land
lp = {k: gp(k, *v) for k, v in SITES['leaf'].items()}
chain = ['South America', 'Africa', 'India', 'Australia', 'Antarctica']
dots = line(0, 0, 0, 0, INK, 0) if False else ''
ex = ''
pp = [lp[k] for k in chain if lp[k]]
ex += thickline(pp, INK, 4, '3 9') + ''.join(leaf(x, y, -25 + 10 * i, 1.4) for i, (x, y) in enumerate(pp))
gw_pic('sci.planet-earth.structure-of-earth.L5', 'term.26', 'Gondwana', ex, tx(400, 590, 'The same fossil leaf (Glossopteris) is found on all five lands', 18))

ex = ''
for k, (lo, la) in SITES['leaf'].items():
    p = gp(k, lo, la)
    if p: ex += leaf(p[0], p[1], -25, 1.3)
for lo, la, k in ((-48, -23, 'South America'), (18, -27, 'Africa')):
    p = gp(k, lo, la)
    if p: ex += meso(p[0] - 4, p[1] + 20, 1.4)
for lo, la, k in ((84.5, 21, 'India'), (24, -31, 'Africa'), (-50, -29, 'South America'), (147, -34, 'Australia')):
    p = gp(k, lo, la)
    if p: ex += scratch(p[0] + 6, p[1] - 2)
leg = rect(560, 440, 220, 120, '#fff', 4, 10) + leaf(590, 470, -25, 1.2) + tx(615, 477, 'Glossopteris', 17, 'start') + meso(590, 503, 1.2) + tx(615, 510, 'Mesosaurus', 17, 'start') + scratch(590, 538) + tx(615, 544, 'ice scratches', 17, 'start')
gw_pic('sci.planet-earth.structure-of-earth.L5', 'expl.14', 'Clues that the southern lands were joined', ex + leg, '')

def frog(x, y, s=1):
    """simple purple frog icon"""
    b = (f'<ellipse cx="0" cy="0" rx="17" ry="12" fill="#8a4fb3" stroke="{INK}" stroke-width="3.5"/><circle cx="-8" cy="-12" r="6" fill="#8a4fb3" stroke="{INK}" stroke-width="3"/>'
         f'<circle cx="8" cy="-12" r="6" fill="#8a4fb3" stroke="{INK}" stroke-width="3"/><circle cx="-8" cy="-12" r="2" fill="#fff"/><circle cx="8" cy="-12" r="2" fill="#fff"/>'
         f'<path d="M-15,6 L-27,14 L-18,14 M15,6 L27,14 L18,14" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'

# India's journey: how far from the Equator (needle tilt follows the latitude)
def dip(lat): return math.degrees(math.atan(2 * math.tan(math.radians(lat))))
U = 'sci.planet-earth.structure-of-earth.L5'
f = Fmap(40, 70, 470, 28, 100, -62, 40)
ages = [120, 80, 50, 0]
body = region(f, '#e8e0bc') + f.end('')
ind = {a: [[PM.reconstruct(501, a, x, y, None) for x, y in r] for r in INDIA_P] for a in ages}
cols = {120: '#8a4fb3', 80: '#4aa3df', 50: '#f28c28', 0: '#5fae4a'}
mk = '' ; side = ''
for k, a in enumerate(ages):
    d = ''.join(f'<path d="{f.path(r)}"/>' for r in ind[a])
    body += f'<g fill="{cols[a]}" fill-opacity=".55" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round">{d}</g>'
    lo, la = PM.reconstruct(501, a, 74, 19.5, None)
    px, py = f.P(lo, la)
    body += circ(px, py, 7, '#fff', 3)
    ry = 150 + (len(ages) - 1 - k) * 125
    I = dip(la)
    body += rect(480 + 60, ry - 50, 240, 100, '#fffdf5', 4, 10) + line(540, ry + 28, 600 + 60 + 0, ry + 28, '#a0693a', 6) if False else ''
    body += rect(560, ry - 52, 210, 104, '#fffdf5', 4, 10) + line(580, ry + 26, 650, ry + 26, '#a0693a', 6)
    cx_, cy_ = 615, ry - 4
    ex, ey = cx_ + 38 * math.cos(math.radians(I)), cy_ + 38 * math.sin(math.radians(I))
    body += line(cx_, cy_, cx_ - (ex - cx_), cy_ - (ey - cy_), '#9aa0b4', 6) + line(cx_, cy_, ex, ey, RED, 6) + circ(cx_, cy_, 5, INK, 2)
    lab = f'{abs(la):.0f}\u00b0 {"S" if la < 0 else "N"}'
    body += tx(704, ry - 14, 'now' if a == 0 else f'{a} million', 19) + tx(704, ry + 8, '' if a == 0 else 'years ago', 17) + tx(704, ry + 36, lab, 21)
    body += line(px + 8, py, 560, ry, cols[a], 3, '4 6')
body += tx(40, 596, 'Positions from a plate-motion model (Muller and others, 2019)', 15, 'start') + tx(40, 574, 'white dot: a lava site in Maharashtra', 15, 'start')
put(U, 'expl.15', body + title('Old lava remembers its latitude'))

# the journey of India as an island, with the purple frog family
T70 = 70
rc = recon(T70, None, ('Africa', 'Madagascar', 'India', 'Eurasia', 'Arabia'), 1)
f = Fmap(160, 70, 450, 10, 110, -50, 42)
body = f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="{OCEAN}"/><defs><clipPath id="{f.id}"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath></defs><g clip-path="url(#{f.id})">'
body += draw_land(rc, lambda r: 'M' + 'L'.join('%.1f,%.1f' % f.P(x, y) for x, y in r) + 'Z', {**GCOL, 'Eurasia': '#d9d0a0', 'Arabia': '#d9d0a0'})
sy_lo, sy_la = PM.reconstruct(704, T70, 55.5, -4.7, None)
ix, iy = f.P(*PM.reconstruct(501, T70, 77, 15, None))
sx, sy = f.P(sy_lo, sy_la)
ax, ay = f.P(*PM.reconstruct(301, T70, 88, 30, None))
body += circ(sx, sy, 9, '#f6c744', 3.5)
body += arrowl([(ix - 6, iy + 24), (sx + 14, sy + 8)], INK, 3.5) if False else ''
body += '</g>' + f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="none" stroke="{INK}" stroke-width="5"/>'
body += frog(ix + 8, iy - 2, 1.1)
body += tx(ix + 60, iy + 52, 'India, an island', 19) + arrowl([(ix + 30, iy - 24), (ax - 20, ay + 40)], INK, 3) + arrowl([(ix - 24, iy - 6), (sx + 14, sy + 4)], INK, 3)
body += tx(sx - 10, sy - 18, 'Seychelles', 19) + tx(ax + 8, ay + 76, 'Asia', 22)
body += tx(250, 62, '', 1) + rect(110, 528, 580, 62, '#fff', 4, 12) + tx(400, 553, 'About 70 million years ago (plate-motion model).', 18) + tx(400, 578, 'Purple frog family: relatives on Seychelles. Did it ride on India?', 18)
put(U, 'expl.22', body + title("India: an island carrying passengers"))

# India's two coasts and two island groups
U = 'sci.planet-earth.landforms.L5'
f = Fmap(182, 85, 395, 68, 94.5, 5.5, 25)
main = max(M.IND_RINGS, key=len)
west = [p for p in main if p[0] < 77.6 and 8.15 < p[1] < 21]
east = [p for p in main if p[0] > 77.9 and 8.2 < p[1] < 21.8 and p[0] < 87.3]
body = india(f, {'_all': '#e8e3b4'})
clip = f'<clipPath id="indclip"><path d="{"".join(f.path(r) for r in M.IND_RINGS)}"/></clipPath>'
def coastline(pts_ll, w, col):
    ps = [f.P(*p) for p in sorted(pts_ll, key=lambda p: p[1])]
    return f'<g clip-path="url(#indclip)">' + thickline(ps, col, w) + '</g>'
ex = f'<defs>{clip}</defs>' + coastline(west, 9, '#3f8a3a') + coastline(east, 24, '#5fae4a')
for lo, la in ((86.8, 20.3), (82.0, 16.6), (80.9, 15.7), (79.8, 11.0)):
    x, y = f.P(lo, la)
    ex += poly([(x - 11, y - 6), (x + 13, y + 2), (x - 5, y + 16)], '#2f8a3a', 2.5)
for lo, la, n in ((73.0, 10.7, 3), (72.7, 8.4, 2)):
    x, y = f.P(lo, la)
    ex += ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="8" fill="#9fe0d8" stroke="{INK}" stroke-width="3"/><circle cx="{x+dx}" cy="{y+dy}" r="3" fill="{OCEAN}"/>' for dx, dy in ((0, 0), (13, 11), (-11, 16))[:n])
for la0 in (13.5, 12.0, 10.8, 9.2, 7.6):
    x, y = f.P(92.8 if la0 > 11 else 93.6, la0)
    ex += poly([(x - 8, y + 7), (x, y - 11), (x + 8, y + 7)], '#a0693a', 2.5)
body += fin(f, ex)
fx = lambda lo, la: f.P(lo, la)
callouts = [('West coast', ['narrow strip,', 'short fast rivers'], (8, 150), fx(75.0, 14.0), 'r'), ('Lakshadweep', ['rings of coral', '(atolls)'], (8, 330), fx(72.6, 10.0), 'r'),
            ('Andaman and', ['Nicobar: tops of', 'undersea mountains'], (624, 200), fx(93.0, 11.0), 'l'), ('East coast', ['wide, with deltas', 'where rivers end'], (624, 330), fx(82.8, 15.8), 'l')]
for nm, ls, (cx2, cy2), (tx2, ty2), side in callouts:
    w = 168; h = 36 + 22 * len(ls)
    body += rect(cx2, cy2, w, h, '#fff', 4, 10) + tx(cx2 + w / 2, cy2 + 25, nm, 17) + ''.join(tx(cx2 + w / 2, cy2 + 48 + 21 * i, l, 14) for i, l in enumerate(ls))
    body += line(cx2 + (w if side == 'r' else 0), cy2 + h / 2, tx2, ty2, INK, 3)
put(U, 'expl.21', body + title("India's coasts and islands") + tx(400, 520, 'Coastal strips are drawn roughly, to show the difference', 16))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

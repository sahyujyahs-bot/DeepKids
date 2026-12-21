"""Code-drawn diagrams for Science L5 units: birth of the solar system, exploring space, moon phases, moons-asteroids-comets.
python3 app/build/drawings_py/l45_h122.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, g, arrow, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, dashed, T, title,
                    ground, stars, pol, arc, sine, wl, tube, drop)

U1, U2, U3, U4 = ('sci.sky.birth-of-solar-system.L5', 'sci.sky.exploring-space.L5', 'sci.sky.moon-phases.L5',
                  'sci.sky.moons-asteroids-comets.L5')
NIGHT, ICE, ROCK, GOLD = '#1f2a4d', '#dff3fb', '#a58a6a', '#ffd84a'
out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def night(uid, key, body): put(uid, key, stars(50) + body, NIGHT)
def orbit(cx, cy, rx, ry, col=INK): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="9 8"/>'
def ball(cx, cy, r, f=BLUE): return circ(cx, cy, r, f)
def earth(cx, cy, r): return circ(cx, cy, r, BLUE) + path(f'M{cx-r*.5},{cy-r*.4} q{r*.4},-{r*.3} {r*.6},{r*.1} q-{r*.1},{r*.5} -{r*.5},{r*.4}z', GREEN, 3) + path(f'M{cx+r*.1},{cy+r*.3} q{r*.4},-{r*.1} {r*.5},{r*.2} q-{r*.2},{r*.3} -{r*.5},{r*.1}z', GREEN, 3)
def moon(cx, cy, r, f='#d9d9de'): return circ(cx, cy, r, f) + dot(cx - r * .3, cy - r * .2, r * .15, '#b4b4bc') + dot(cx + r * .3, cy + r * .3, r * .2, '#b4b4bc')
def rock(cx, cy, s=1, f='#9a9aa3'):
    pts = [(-60, 5), (-40, -30), (0, -42), (40, -28), (62, 4), (38, 32), (-8, 38), (-44, 28)]
    return poly([(cx + x * s, cy + y * s) for x, y in pts], f) + dot(cx - 15 * s, cy - 8 * s, 8 * s, '#74747d') + dot(cx + 22 * s, cy + 8 * s, 6 * s, '#74747d') + dot(cx - 5 * s, cy + 20 * s, 5 * s, '#74747d')
def comet(x, y, ang=200, s=1):
    tail = poly([(0, -16), (0, 16), (200, 38), (200, -38)], '#cfe9f7') + poly([(0, -9), (0, 9), (150, 20), (150, -20)], '#fff')
    return g(tail + circ(0, 0, 22, '#fff6c8') + circ(0, 0, 10, '#f2c94c'), x, y, s, ang)
def cross(x, y, r=10): return thin(x - r, y - r, x + r, y + r, RED, 5) + thin(x - r, y + r, x + r, y - r, RED, 5)
def balance(cx, cy, rl, rr):
    t = 14 if rr > rl else -14
    a = math.radians(t); L = 170
    xl, yl, xr, yr = cx - L * math.cos(a), cy - L * math.sin(a), cx + L * math.cos(a), cy + L * math.sin(a)
    b = poly([(cx - 40, cy + 200), (cx + 40, cy + 200), (cx + 14, cy), (cx - 14, cy)], STEEL) + thin(xl, yl, xr, yr, INK, 10)
    b += circ(cx, cy, 13, YEL)
    for x, y, r in ((xl, yl, rl), (xr, yr, rr)):
        b += thin(x, y, x - 55, y + 70, INK, 3) + thin(x, y, x + 55, y + 70, INK, 3) + rect(x - 60, y + 68, 120, 12, STEEL, 5) + ball(x, y + 68 - r, r, '#f28c28' if r > 30 else '#e8593b')
    return b
def dots_box(x, y, n, f=BLUE):
    b = rect(x, y, 200, 200, '#fff', 10)
    for k in range(n): b += dot(x + 25 + (k * 61) % 140 + (k // 6) * 5, y + 25 + (k * 37) % 150, 7, f)
    return b
def magnet(cx, cy):
    b = ''
    for k in (1, 2, 3): b += f'<path d="M{cx-110},{cy-35} C{cx-110-k*50},{cy-35-k*55} {cx+110+k*50},{cy-35-k*55} {cx+110},{cy-35}" fill="none" stroke="{BLUE}" stroke-width="3.5" marker-end="url(#a)"/>'
    for k in (1, 2, 3): b += f'<path d="M{cx-110},{cy+35} C{cx-110-k*50},{cy+35+k*55} {cx+110+k*50},{cy+35+k*55} {cx+110},{cy+35}" fill="none" stroke="{BLUE}" stroke-width="3.5" marker-end="url(#a)"/>'
    return b + rect(cx - 110, cy - 35, 110, 70, RED, 6) + rect(cx, cy - 35, 110, 70, BLUE, 6) + T(cx - 55, cy + 9, 'N', 't') + T(cx + 55, cy + 9, 'S', 't')
def disc_sun(cx, cy): return circ(cx, cy, 40, GOLD) + ''.join(thin(cx + math.cos(a) * 48, cy + math.sin(a) * 48, cx + math.cos(a) * 64, cy + math.sin(a) * 64, '#f2a516', 5) for a in [k * math.pi / 6 for k in range(12)])
def ring_dots(cx, cy, rx, ry, n, rr=6, f='#a58a6a', wob=14):
    return ''.join(circ(cx + (rx + wob * math.sin(k * 7.3)) * math.cos(k * 6.283 / n), cy + (ry + wob * .6 * math.sin(k * 7.3)) * math.sin(k * 6.283 / n), rr + (k % 3), f) for k in range(n))

# ================= Birth of the solar system L5 =================
put(U1, 'summary', title('Young Sun and its disc') + f'<ellipse class="o" cx="400" cy="330" rx="350" ry="140" fill="#efe0c4"/>' + orbit(400, 330, 175, 70, BLUE)
    + ''.join(circ(400 + a, 330 + b, r, ROCK) for a, b, r in ((-120, 10, 6), (90, -25, 7), (-70, -35, 5), (130, 20, 8), (-100, 40, 5)))
    + ''.join(circ(400 + a, 330 + b, r, ICE) for a, b, r in ((-270, 10, 20), (260, -10, 24), (-215, 60, 16), (215, 70, 18), (-250, -50, 15), (-300, 40, 12)))
    + disc_sun(400, 330) + T(400, 440, 'frost line', 's') + T(200, 140, 'rock inside', 's') + T(600, 140, 'ice outside', 's') + T(400, 560, 'tilted view, not to scale', 's'))
put(U1, 'term.0', f'{orbit(400,300,230,230)}{disc_sun(400,300)}' + ball(630, 300, 28, BLUE) + arc(400, 300, 190, 20, 70) + T(400, 560, 'planet', 't'))
put(U1, 'term.2', disc_sun(150, 300) + earth(650, 300, 34) + arrow(205, 300, 605, 300) + thin(205, 280, 205, 320, INK, 4) + thin(605, 280, 605, 320, INK, 4) + T(400, 270, '1 AU', 't') + T(400, 560, 'Earth to Sun', 's'))
BELT = (disc_sun(400, 300) + orbit(400, 300, 120, 120, ORG) + orbit(400, 300, 250, 250, BLUE)
    + ''.join(circ(400 + (185 + 22 * math.sin(k * 5.1)) * math.cos(k * .21), 300 + (185 + 22 * math.sin(k * 5.1)) * math.sin(k * .21), 5 + k % 3, '#8c8c96') for k in range(30)) + circ(520, 300, 10, '#d9683a') + circ(650, 300, 24, '#d9a066'))
put(U1, 'term.3', BELT + T(400, 575, 'belt of small rocks', 's'))
put(U1, 'term.5', comet(500, 300, 180, 1.4) + disc_sun(710, 300) + T(400, 520, 'head and tail', 's'))
put(U1, 'term.6', balance(400, 250, 22, 55) + T(400, 560, 'small mass, large mass', 's'))
put(U1, 'term.7', dots_box(90, 160, 18) + dots_box(510, 160, 5) + T(190, 410, 'many dots', 't') + T(610, 410, 'few dots', 't') + T(400, 520, 'same size, different mass', 's'))
put(U1, 'term.14', ''.join(arrow(*pol(400, 300, 230, a), *pol(400, 300, 70, a)) for a in range(0, 360, 45)) + circ(400, 300, 42, GOLD) + T(400, 575, 'gravity pulls in', 's'))
put(U1, 'term.20', magnet(400, 300))
put(U1, 'term.22', '<ellipse class="o" cx="400" cy="300" rx="350" ry="140" fill="#efe0c4"/>' + orbit(400, 300, 170, 68, BLUE) + disc_sun(400, 300)
    + ''.join(circ(400 + a, 300 + b, 11, ICE) for a, b in ((-260, 5), (-230, -45), (-290, 45), (250, 0), (225, 55), (280, -40), (-215, 75), (240, -70))) + T(400, 500, 'frost line', 't') + T(400, 545, 'ice grains outside', 's'))
put(U1, 'term.29', circ(400, 290, 130, PINK)
    + ''.join(arrow(*pol(400, 290, 140, a), *pol(400, 290, 200, a)) for a in range(0, 360, 45)) + T(400, 575, 'pressure pushes out', 's'))
put(U1, 'term.31', rect(300, 200, 200, 250, STEEL, 20) + rect(310, 340, 180, 100, '#d6edf7', 12)
    + ''.join(drop(x, y, .45) for x, y in ((330, 260), (390, 300), (440, 250), (470, 320), (345, 370), (420, 400), (365, 330))) + T(400, 515, 'cold tumbler', 't') + T(400, 560, 'water drops on the outside', 's'))
put(U1, 'term.32', circ(400, 290, 200, '#c98a54') + circ(400, 290, 150, '#e0a061') + circ(400, 290, 60, '#f2a516') + T(400, 300, 'core', 's') + T(400, 540, 'planet cut open', 's') + T(400, 580, 'hard ball in the middle', 's'))
put(U1, 'term.36', circ(400, 290, 200, '#bfe3f5') + circ(400, 290, 175, BLUE) + circ(400, 290, 110, '#3b6fb0') + circ(400, 290, 45, '#f2a516')
    + T(400, 300, 'core', 's') + T(400, 565, 'thin gas layer, thick middle', 's'))
put(U1, 'term.38', circ(250, 300, 70, '#9a9aa3') + circ(550, 300, 55, '#b0745a') + arrow(100, 300, 160, 300) + arrow(700, 300, 640, 300) + T(400, 480, 'crash', 't'), CREAM)
put(U1, 'term.42', circ(400, 290, 150, GOLD) + circ(400, 290, 150, 'none') + circ(380, 290, 32, '#3b3f66') + T(400, 540, 'planet crosses the star', 's') + T(400, 575, 'the star dims a little', 's'))
put(U1, 'term.43', circ(250, 300, 190, GOLD) + circ(560, 300, 85, '#d9a066') + path('M475,280 Q560,260 645,280', 'none', 5) + path('M478,320 Q560,340 642,320', 'none', 5) + T(560, 430, 'planet', 's') + T(250, 560, 'star', 's'))
put(U1, 'term.45', rect(230, 220, 340, 220, ICE, 18) + thin(260, 250, 330, 250, '#fff', 8) + thin(260, 275, 300, 275, '#fff', 8) + T(400, 520, 'ice', 't'))
put(U1, 'term.46', circ(400, 290, 200, '#fff') + ''.join(dot(x, y, 9, BLUE) for x, y in ((380, 280), (400, 300), (410, 270), (390, 320), (420, 310))) + ''.join(arrow(400 + dx, 290 + dy, 400 + dx * 1.6, 290 + dy * 1.6) for dx, dy in ((-60, -20), (60, -40), (-50, 50), (60, 50), (0, -70), (0, 75))) + T(400, 560, 'dots spread out', 's'))
put(U1, 'term.17', '<ellipse class="o" cx="400" cy="300" rx="330" ry="26" fill="#efe0c4"/>' + circ(400, 300, 42, GOLD) + thin(400, 250, 400, 200, '#f2a516', 5) + thin(400, 350, 400, 400, '#f2a516', 5) + T(400, 480, 'disc seen from the side', 's'))
put(U1, 'term.13', circ(400, 300, 200, '#7b5ea7') + circ(400, 300, 150, '#a584c9') + circ(400, 300, 90, '#d9c0ee') + ''.join(dot(x, y, 7, '#fff') for x, y in ((380, 280), (430, 320), (340, 330), (450, 260), (400, 360), (370, 230))) + T(400, 565, 'glowing cloud, bright stars inside', 's'))
planets = [('Mercury', 1.9, '#9a9a9a', '5.4'), ('Venus', 4.75, '#e8c27a', '5.2'), ('Earth', 5, BLUE, '5.5'), ('Mars', 2.65, '#d9683a', '3.9'),
           ('Jupiter', 56, '#d9a066', '1.3'), ('Saturn', 47, '#e6cf8a', '0.7'), ('Uranus', 20, '#9fe0e0', '1.3'), ('Neptune', 19.5, '#5a7fe0', '1.6')]
xs = (50, 128, 206, 284, 400, 548, 650, 740)
put(U1, 'expl.1', title('Planets to scale, with density') + ''.join(circ(x, 270, r, f) for x, (n, r, f, d) in zip(xs, planets)) + f'<ellipse cx="548" cy="270" rx="76" ry="13" fill="none" stroke="{INK}" stroke-width="4" transform="rotate(-12 548 270)"/>'
    + ''.join(T(x, 400 + 38 * (i % 2), n, 's') + T(x, 432 + 38 * (i % 2), d, 't') for i, (x, (n, r, f, d)) in enumerate(zip(xs, planets))) + T(400, 575, 'density in grams per cubic centimetre', 's'))
put(U1, 'expl.14', '<ellipse class="o" cx="400" cy="300" rx="360" ry="130" fill="#efe0c4"/>' + disc_sun(130, 300) + thin(330, 190, 330, 410, BLUE, 5) + T(330, 150, 'frost line', 's')
    + ''.join(circ(x, y, 9, ICE) for x, y in ((700, 280), (640, 330), (590, 270), (540, 310), (480, 290))) + ''.join(arrow(x, y, x - 55, y) for x, y in ((640, 345), (570, 285)))
    + ''.join(circ(350 + 14 * i, 300 + 8 * (i % 2), 8, '#fff') for i in range(4)) + ''.join(f'<path d="M{x},{y} q8,-14 0,-28 q-8,-14 0,-28" fill="none" stroke="{GREY}" stroke-width="3"/>' for x, y in ((250, 290), (275, 300), (300, 290)))
    + T(210, 520, 'ice melts to vapour', 's') + T(560, 520, 'new ice grows', 's'))
put(U1, 'expl.2', title('Orbits: from above, and from the side') + disc_sun(210, 300) + ''.join(orbit(210, 300, r, r) for r in (60, 100, 140))
    + ''.join(circ(210 + r * math.cos(a), 300 + r * math.sin(a), 8, f) for r, a, f in ((60, 3.7, '#9a9a9a'), (100, 5.2, BLUE), (140, 1.4, '#d9683a'))) + T(210, 500, 'from above: round orbits', 's')
    + '<ellipse class="o" cx="600" cy="300" rx="170" ry="12" fill="#efe0c4"/>' + circ(600, 300, 24, GOLD) + circ(520, 300, 7, '#9a9a9a') + circ(690, 300, 8, BLUE) + circ(745, 300, 6, '#d9683a') + T(600, 380, 'from the side:', 's') + T(600, 410, 'a thin flat plane', 's'))
put(U1, 'expl.4', title('From cloud to planets') + g(circ(0, 0, 80, '#b79ad6') + circ(-25, 15, 40, '#a584c9') + circ(35, -30, 30, '#cbb3e6'), 100, 280) + g(circ(0, 0, 55, '#a584c9') + circ(0, 0, 22, GOLD), 290, 280)
    + g('<ellipse class="o" cx="0" cy="0" rx="75" ry="22" fill="#efe0c4"/>' + circ(0, 0, 18, GOLD), 490, 280)
    + g(circ(0, 0, 18, GOLD) + orbit(0, 0, 50, 16) + orbit(0, 0, 85, 28) + circ(50, 0, 5, '#d9683a') + circ(-85, 0, 7, BLUE), 685, 280)
    + ''.join(T(x, 420, s_, 's') for x, s_ in ((100, 'big cloud'), (290, 'smaller'), (490, 'flat disc'), (685, 'planets'))) + ''.join(arrow(x, 280, x + 40, 280) for x in (190, 355, 570)))
put(U1, 'expl.20', title('Jupiter and its four big moons') + circ(120, 300, 85, '#d9a066') + path('M40,270 Q120,250 200,270', 'none', 4) + path('M38,320 Q120,340 202,320', 'none', 4)
    + ''.join(circ(x, 300, r, f) + T(x, 380, n, 's') + T(x, 415, d, 't') for x, r, f, n, d in ((290, 14, '#7b6a58', 'Io', '3.5'), (440, 13, '#e8dcc2', 'Europa', '3.0'), (590, 20, '#a8a29a', 'Ganymede', '1.9'), (730, 18, '#8d8780', 'Callisto', '1.8')))
    + T(400, 520, 'density in g per cubic cm', 's') + T(400, 560, 'nearer: rock.  farther: more ice', 's'))

# ================= Exploring space L5 =================
def satellite(cx, cy, s=1, rot=0):
    return g(rect(-60, -8, 40, 16, '#3b6fb0', 2) + rect(20, -8, 40, 16, '#3b6fb0', 2) + rect(-18, -16, 36, 32, '#c9ced8', 4) + thin(0, -16, 0, -30, INK, 3) + circ(0, -32, 4, RED), cx, cy, s, rot)
def dish(cx, cy, s=1, rot=0): return g(path('M-40,0 Q0,40 40,0 Z', STEEL, 4) + thin(0, 14, 0, 40, INK, 5) + thin(0, -5, 0, -34, INK, 3) + circ(0, -36, 4, RED), cx, cy, s, rot)
night(U2, 'term.0', orbit(400, 300, 120, 120, GREY) + orbit(400, 300, 230, 230, GREY) + earth(400, 300, 55) + moon(630, 300, 20) + satellite(400, 180, .5) + T(400, 575, 'Earth, Moon, spacecraft', 's'))
night(U2, 'term.1', orbit(400, 300, 110, 110, GREY) + orbit(400, 300, 190, 190, GREY) + orbit(400, 300, 270, 270, GREY) + circ(400, 300, 70, '#d9a066') + path('M340,280 Q400,265 460,280', 'none', 4) + moon(510, 300, 13) + moon(400, 110, 22, '#e8dcc2') + moon(190, 330, 9) + moon(560, 430, 16, '#c9a37a'))
night(U2, 'term.2', earth(400, 330, 130) + orbit(400, 330, 205, 205, GREY) + satellite(400, 125, 1.1) + T(400, 560, 'satellite', 't'))
put(U2, 'term.7', rect(600, 190, 40, 220, '#a9794a', 4) + wl(sine(60, 260, 480, 40, 120), BLUE) + arrow(80, 300, 200, 300) + wl(sine(80, 360, 480, 25, 120, math.pi), RED) + arrow(520, 400, 100, 400) + T(300, 520, 'wave goes out, wave comes back', 's'))
put(U2, 'term.10', earth(400, 300, 190) + path('M210,300 Q400,350 590,300', 'none', 5, RED) + path('M210,300 Q400,250 590,300', 'none', 3, RED, 'stroke-dasharray="8 7"') + T(400, 560, 'equator', 't'))
night(U2, 'term.12', '<ellipse cx="400" cy="300" rx="90" ry="240" fill="none" stroke="#ffd84a" stroke-width="4" stroke-dasharray="9 8"/>' + earth(400, 300, 105) + thin(400, 170, 400, 60, GREY, 3) + satellite(490, 190, .5, 25) + T(400, 585, 'pole to pole', 't'))
put(U2, 'term.14', circ(400, 800, 450, BLUE) + satellite(400, 100, 1.3) + dashed([(400, 150), (400, 235)], INK, 4) + rect(350, 330, 100, 22, '#d98f5a', 4) + poly([(340, 330), (400, 290), (460, 330)], RED) + dish(400, 250, .8)
    + T(400, 520, 'same spot all day', 's'))
put(U2, 'term.17', rect(0, 420, 800, 180, '#f2d9a0', 0) + rect(0, 250, 800, 190, SKY, 0) + ''.join(wl(sine(0, y, 800, 14, 110, ph), '#fff', 7) for y, ph in ((300, 0), (350, 1.5), (400, 3)))
    + thin(0, 420, 800, 420, '#c9b17a', 4) + ''.join(arrow(60 + k * 6, y, 330 + k * 6, y) for k, y in enumerate((300, 350, 400))) + T(400, 100, 'long waves rolling in', 't') + T(400, 540, 'beach', 's'))
put(U2, 'term.22', rect(0, 230, 800, 90, '#c98a54', 0) + rect(0, 320, 800, 110, '#c9b17a', 0) + rect(0, 430, 800, 170, BLUE, 0) + rect(0, 0, 800, 230, SKY, 0)
    + T(400, 285, 'soil', 's') + T(400, 385, 'rock with cracks', 's') + T(400, 520, 'water fills the lower layers', 's') + ''.join(drop(x, 475, .6) for x in (120, 360, 600)))
put(U2, 'term.24', f'<path class="o" d="M250,520 Q400,330 550,520 Z" fill="{STEEL}"/>' + thin(400, 440, 400, 520, INK, 6) + ''.join(f'<path d="M{400 - r},{250 - r * .35 + 40} A{r},{r} 0 0 1 {400 + r},{250 - r * .35 + 40}" fill="none" stroke="{BLUE}" stroke-width="5"/>' for r in (80, 140, 200)) + T(400, 570, 'dish', 't'))
BANDS = ('#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#7b5ea7')
def band(x0, w, extra_side, label, ex_col, ex_label):
    b = ''.join(rect(x0 + i * w, 250, w, 100, c, 0) for i, c in enumerate(BANDS))
    ex = rect(x0 - 120, 250, 120, 100, ex_col, 0) if extra_side == 'l' else rect(x0 + len(BANDS) * w, 250, 120, 100, ex_col, 0)
    ex_x = x0 - 60 if extra_side == 'l' else x0 + len(BANDS) * w + 60
    return b + ex + T(ex_x, 410, ex_label, 's') + T(400, 150, label, 't')
put(U2, 'term.25', band(200, 70, 'l', 'Beyond red', '#6b2030', 'infrared') + T(235, 235, 'red', 's') + T(585, 235, 'violet', 's'))
put(U2, 'term.27', band(80, 70, 'r', 'Beyond violet', '#4a2a7a', 'ultraviolet') + T(115, 235, 'red', 's') + T(465, 235, 'violet', 's'))
put(U2, 'term.26', thin(40, 300, 290, 300, '#e8c200', 10) + poly([(290, 190), (290, 410), (420, 300)], '#d6edf7') + ''.join(thin(420, 300, 760, 300 + (i - 2.5) * 55, c, 9) for i, c in enumerate(BANDS)) + T(400, 520, 'glass prism splits light', 's') + T(150, 270, 'white light', 's'))
night(U2, 'term.28', circ(400, 560, 260, BLUE) + satellite(400, 250, 1.8) + T(400, 150, 'telescope above the air', 's'))
night(U2, 'term.29', ''.join(dot(60 + k * 36, 400 - k * 14 + 8 * math.sin(k), 5, '#ffe9a0') for k in range(21)) + T(400, 540, 'a string of small satellites', 's'))
night(U2, 'term.30', circ(540, 300, 110, '#d9a066') + dashed([(40, 150), (500, 180)], GOLD, 5) + satellite(300, 165, .9, 5) + T(400, 520, 'flyby: passes and goes on', 's'))
night(U2, 'term.31', circ(400, 300, 100, '#c98a54') + orbit(400, 300, 170, 170, GOLD) + satellite(400, 130, 1) + T(400, 520, 'orbiter: circles the planet', 's'))
put(U2, 'term.32', ground(430, '#a8a29a') + rect(340, 270, 120, 110, '#c9ced8', 10) + ''.join(thin(x, 380, x + d, 430, INK, 6) + rect(x + d - 18, 426, 36, 8, '#8f8f98', 3) for x, d in ((350, -40), (450, 40))) + thin(400, 270, 400, 220, INK, 4) + circ(400, 215, 8, RED) + T(400, 570, 'lander on the ground', 's'))
put(U2, 'term.33', ground(400, '#d9a37a') + rect(260, 290, 280, 70, '#c9ced8', 12) + ''.join(circ(x, 385, 22, '#3b3f66') for x in (290, 400, 510)) + thin(500, 290, 540, 220, INK, 5) + rect(525, 195, 40, 30, STEEL, 4) + ''.join(poly([(300 + dx, 290), (340 + dx, 290), (330 + dx, 270), (310 + dx, 270)], '#3b6fb0') for dx in (0, 80)) + T(400, 570, 'rover on rocky ground', 's'))
put(U2, 'term.34', rect(0, 480, 800, 120, '#7ab648', 0) + path('M260,90 Q400,0 540,90 Z', RED) + thin(260, 90, 380, 270, INK, 3) + thin(540, 90, 420, 270, INK, 3) + poly([(360, 270), (440, 270), (425, 340), (375, 340)], '#c9ced8') + ''.join(arrow(x, 380, x, 450) for x in (330, 400, 470)) + T(400, 570, 'capsule falls home', 's'))
put(U2, 'term.36', circ(400, 290, 215, '#e0a061') + circ(400, 290, 190, '#c98a54') + circ(400, 290, 130, '#d9683a') + circ(400, 290, 62, '#ffd84a') + T(400, 300, 'core', 's') + T(400, 570, 'Earth cut open', 's'))
put(U2, 'term.38', rock(400, 300, 3) + T(400, 520, 'asteroid', 't'))
put(U2, 'term.40', rect(200, 400, 400, 130, '#d98f5a', 6) + poly([(180, 400), (400, 260), (620, 400)], RED) + dish(400, 250, 1.6, 20) + dashed([(445, 170), (560, 80)], GREY, 4) + T(400, 580, 'roof dish', 's'))
night(U2, 'term.46', ''.join(tube('M' + ' L'.join(f'{400 + (14 + t * 5) * math.cos(t * .13 + a):.0f},{300 + (14 + t * 5) * .6 * math.sin(t * .13 + a):.0f}' for t in range(0, 50)), 14, '#ffe9a0') for a in (0, math.pi))
    + circ(400, 300, 34, '#fff6c8') + T(400, 570, 'spiral of stars', 's'))
night(U2, 'term.47', circ(400, 300, 190, '#4a4a6a') + circ(400, 300, 150, '#6a6a8a') + circ(400, 300, 115, '#fff6c8') + circ(400, 300, 100, '#111') + T(400, 565, 'Moon over the Sun, ring of light', 's'))
put(U2, 'term.48', dots_box(90, 160, 18) + dots_box(510, 160, 5) + T(190, 410, 'many dots', 't') + T(610, 410, 'few dots', 't') + T(400, 520, 'same size, different mass', 's'))
night(U2, 'term.51', orbit(400, 300, 200, 200, GREY) + disc_sun(400, 300) + circ(600, 300, 20, '#d9683a') + T(400, 570, 'a ball going round a bright star', 's'))
night(U2, 'expl.9', circ(400, 800, 450, BLUE) + satellite(400, 110, 1.3) + dashed([(400, 160), (400, 235)], INK, 4) + rect(350, 330, 100, 22, '#d98f5a', 4) + poly([(340, 330), (400, 290), (460, 330)], RED) + dish(400, 250, .8) + arrow(100, 400, 200, 400) + T(150, 440, 'Earth turns', 's') + T(400, 560, 'satellite turns with it', 's'))

# ================= Moon phases L5 =================
def phase(cx, cy, r, k, waxing=True):
    b = circ(cx, cy, r, '#3b3f66')
    if k >= 1: b = circ(cx, cy, r, '#fff6c8')
    elif k > 0:
        rx = r * abs(1 - 2 * k)
        b += f'<path d="M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} A{rx:.1f},{r} 0 0 {0 if k < .5 else 1} {cx},{cy - r}Z" fill="#fff6c8"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
    return b if waxing else f'<g transform="translate({2 * cx} 0) scale(-1 1)">{b}</g>'
def moon_row(waxing):
    ks = (.08, .2, .35, .5, .7, .88, 1) if waxing else (1, .88, .7, .5, .35, .2, .08)
    return ''.join(phase(100 + i * 100, 270, 42, k, waxing) for i, k in enumerate(ks))
night(U3, 'term.3', moon_row(True) + arrow(120, 400, 680, 400) + T(110, 460, 'thin', 't') + T(690, 460, 'full', 't') + T(400, 540, 'growing', 't'))
night(U3, 'term.4', moon_row(False) + arrow(120, 400, 680, 400) + T(110, 460, 'full', 't') + T(690, 460, 'thin', 't') + T(400, 540, 'shrinking', 't'))
def fat_arrow(x1, y1, x2, y2, w, f=YEL):
    a = math.atan2(y2 - y1, x2 - x1); ux, uy, nx, ny = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
    hl, hw = w * 1.4 + 8, w * 1.2 + 6; bx, by = x2 - ux * hl, y2 - uy * hl
    pts = [(x1 + nx * w / 2, y1 + ny * w / 2), (bx + nx * w / 2, by + ny * w / 2), (bx + nx * hw, by + ny * hw), (x2, y2), (bx - nx * hw, by - ny * hw), (bx - nx * w / 2, by - ny * w / 2), (x1 - nx * w / 2, y1 - ny * w / 2)]
    return poly(pts, f)
put(U3, 'term.6', ''.join(rect(40 + i * 250, 330, 220, 190, f, 8) + fat_arrow(60 + i * 250, 130, 120 + i * 250, 320, 26) + fat_arrow(170 + i * 250, 320, 220 + i * 250, 150, w) + T(150 + i * 250, 565, n, 't')
    for i, (f, w, n) in enumerate((('#fff', 22, 'white'), ('#8f8f98', 12, 'grey'), ('#2a2c3a', 3, 'dark')))) + T(400, 60, 'light in, light out', 't'))
put(U3, 'term.2', '<defs><linearGradient id="sk" x1="0" x2="1"><stop offset="0" stop-color="#2a3a6d"/><stop offset=".5" stop-color="#7a6a8a"/><stop offset="1" stop-color="#f2994a"/></linearGradient></defs><rect width="800" height="600" fill="url(#sk)"/>'
    + circ(170, 330, 62, '#fff6c8') + poly([(0, 480), (60, 400), (120, 400), (160, 440), (230, 440), (290, 380), (350, 380), (400, 440), (470, 440), (520, 390), (580, 390), (640, 450), (720, 450), (770, 400), (800, 400), (800, 600), (0, 600)], '#1f2440')
    + T(170, 120, 'full Moon rises', 's') + T(620, 120, 'Sun sets', 's'))
put(U3, 'term.8', disc_sun(90, 300) + earth(330, 300, 50) + poly([(330, 250), (740, 288), (740, 312), (330, 350)], '#6b6f8a') + moon(600, 300, 16) + arrow(150, 300, 260, 300)
    + T(90, 400, 'Sun', 's') + T(330, 400, 'Earth', 's') + T(600, 360, 'Moon in shadow', 's') + T(400, 540, 'not to scale', 's'))
put(U3, 'term.9', disc_sun(90, 300) + moon(430, 300, 22) + earth(650, 300, 90) + poly([(430, 278), (560, 298), (560, 302), (430, 322)], '#6b6f8a') + el(560, 300, 7, 12, '#1f2440') + arrow(150, 300, 380, 300)
    + T(90, 400, 'Sun', 's') + T(430, 360, 'Moon', 's') + T(650, 440, 'Earth', 's') + T(480, 240, 'small dark spot', 's') + T(400, 560, 'not to scale', 's'))
def paper_shadow(label, which):
    b = poly([(80, 330), (720, 330), (780, 560), (20, 560)], '#fff') + el(450, 450, 190, 70, '#d0d0d8', -4) + el(450, 450, 100, 34, '#7a7a88', -4)
    b += circ(290, 190, 44, RED) + dot(274, 174, 10, '#ff9d8a') + fat_arrow(60, 60, 200, 130, 14)
    tx, ty = (450, 450) if which == 'dark' else (590, 450)
    return b + thin(tx, 520, tx, 470, INK, 4) + T(tx, 590, label, 's')
put(U3, 'term.11', paper_shadow('dark middle', 'dark') + T(560, 120, 'shadow of a ball', 't'))
put(U3, 'term.12', paper_shadow('pale ring', 'ring') + T(560, 120, 'shadow of a ball', 't'))
def ring_pts(R, tilt, t): return (R * math.cos(t), R * math.sin(t) * math.sin(math.radians(25 + tilt)))
def ring(cx, cy, R, tilt, col):
    pts = [ring_pts(R, tilt, k * math.pi / 60) for k in range(121)]
    return f'<polyline points="{" ".join(f"{cx + x:.0f},{cy - y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
put(U3, 'term.16', ring(400, 300, 300, 0, BLUE) + ring(400, 300, 300, 20, ORG) + cross(100, 300) + cross(700, 300) + T(400, 150, 'Moon\'s path', 's') + T(400, 470, 'Earth\'s path', 's') + T(100, 350, 'cross', 's') + T(700, 350, 'cross', 's'))
put(U3, 'term.17', title('Eclipse seasons in a year') + ''.join(rect(60 + i * 56, 260, 56, 80, '#fff', 0) + T(88 + i * 56, 310, m, 's') for i, m in enumerate('JFMAMJJASOND'))
    + ''.join(rect(x, 240, 70, 120, 'none', 14, f'stroke="{RED}" style="stroke-width:6"') + circ(x + 20, 190, 14, '#d0d0d8') + circ(x + 52, 190, 14, '#2a2c3a') for x in (160, 496))
    + T(195, 410, 'about March', 's') + T(531, 410, 'about September', 's') + circ(300, 520, 14, '#d0d0d8') + T(325, 528, 'Moon eclipse', 's', 'start') + circ(520, 520, 14, '#2a2c3a') + T(545, 528, 'Sun eclipse', 's', 'start'))
def corona(cx, cy, r): return ''.join(circ(cx, cy, r + d, f'rgba(255,246,200,{o})') for d, o in ((70, .12), (45, .2), (22, .35)))
night(U3, 'expl.6', corona(200, 280, 100) + circ(200, 280, 100, '#111') + T(200, 460, 'covers the Sun', 's') + T(200, 500, 'pale glow round it', 's')
    + circ(600, 280, 100, GOLD) + circ(600, 280, 84, '#111') + T(600, 460, 'a ring of Sun', 's') + T(600, 500, 'Moon looks smaller', 's') + T(200, 90, 'total', 't') + T(600, 90, 'ring shaped', 't'))
put(U3, 'expl.7', earth(150, 300, 55) + poly([(150, 245), (740, 295), (740, 305), (150, 355)], '#6b6f8a') + dashed([(470, 190), (470, 410)], GREY, 3)
    + moon(470, 255, 22) + moon(470, 300, 22, '#a8452e') + moon(470, 345, 22) + T(470, 150, 'Moon goes down', 's') + T(470, 460, 'entering, inside (red), leaving', 's') + T(150, 400, 'Earth', 's') + T(560, 540, "Earth's shadow, not to scale", 's'))
put(U3, 'expl.8', stars(40) + circ(400, 240, 135, '#111') + circ(400, 240, 142, 'none') + ''.join(f'<circle cx="400" cy="240" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>' for r, c, w in ((138, '#f2994a', 12), (145, '#ffcf80', 6))) + path('M0,520 Q400,400 800,520 L800,600 L0,600Z', '#8a4a3a') + circ(180, 540, 30, '#6a3a2e') + circ(600, 550, 40, '#6a3a2e')
    + T(400, 60, 'Earth seen from the Moon', 's') + T(400, 570, "Moon's ground", 's'), NIGHT)

# ================= Moons, asteroids and comets L5 =================
def parachute(cx, cy):
    return path(f'M{cx-110},{cy} Q{cx},{cy-120} {cx+110},{cy} Z', RED) + thin(cx - 110, cy, cx - 20, cy + 130, INK, 3) + thin(cx + 110, cy, cx + 20, cy + 130, INK, 3) + poly([(cx - 24, cy + 130), (cx + 24, cy + 130), (cx + 16, cy + 175), (cx - 16, cy + 175)], '#c9ced8')
def crater_side(cx, cy, w):
    return path(f'M{cx-w*1.6},{cy} L{cx-w*1.1},{cy} Q{cx-w},{cy-24} {cx-w*.85},{cy} Q{cx},{cy+w*.55} {cx+w*.85},{cy} Q{cx+w},{cy-24} {cx+w*1.1},{cy} L{cx+w*1.6},{cy} L{cx+w*1.6},{cy+160} L{cx-w*1.6},{cy+160}Z', BROWN)
put(U4, 'term.0', circ(400, 300, 80, '#d9a066') + path('M330,280 Q400,262 470,280', 'none', 4) + orbit(400, 300, 170, 170, GREY) + moon(570, 300, 14) + moon(400, 130, 11) + moon(230, 300, 9) + moon(400, 470, 12, '#c9a37a'))
put(U4, 'term.1', earth(240, 300, 85) + moon(580, 300, 30) + T(240, 440, 'Earth', 's') + T(580, 400, 'Moon', 's'))
put(U4, 'term.2', disc_sun(400, 300) + ''.join(orbit(400, 300, r, r * .9) for r in (90, 140, 190, 250)) + ''.join(circ(400 + r * math.cos(a), 300 + r * .9 * math.sin(a), s_, f) for r, a, s_, f in ((90, 1, 6, '#9a9a9a'), (140, 4, 9, '#e8c27a'), (190, 2.2, 10, BLUE), (250, 5.2, 12, '#d9683a'))))
put(U4, 'term.3', circ(400, 300, 70, '#d9a066') + orbit(400, 300, 170, 170, GREY) + moon(570, 300, 20) + T(400, 560, 'a moon on its ring (orbit)', 's'))
put(U4, 'term.4', ground(480, '#7ab648') + circ(400, 140, 34, RED) + ''.join(thin(400, 190 + k * 60, 400, 215 + k * 60, GREY, 4) for k in range(3)) + arrow(500, 160, 500, 440) + T(560, 300, 'falls', 's', 'start'))
put(U4, 'term.5', magnet(400, 300))
put(U4, 'term.19', rock(400, 300, 3.2) + T(400, 520, 'asteroid', 't'))
put(U4, 'term.20', BELT + T(400, 575, 'a ring of rocks between two orbits', 's'))
night(U4, 'term.21', ''.join(circ(x, 260, r, f) for x, r, f in ((100, 22, '#d9683a'), (200, 26, BLUE), (320, 60, '#d9a066'), (470, 52, '#e6cf8a'))) + circ(620, 260, 8, '#b0a090') + circ(700, 260, 8, '#c9b8a0') + T(660, 340, 'dwarf planets', 's') + T(300, 400, 'planets', 's'))
put(U4, 'term.22', parachute(400, 170) + rect(0, 520, 800, 80, '#d9a37a', 0) + T(400, 575, 'capsule lands softly', 's'))
put(U4, 'term.27', comet(500, 300, 180, 1.4) + disc_sun(710, 300) + T(400, 540, 'bright head, long tail', 's'))
night(U4, 'term.28', disc_sun(400, 300) + orbit(400, 300, 95, 95, GREY) + circ(495, 300, 8, '#5a7fe0') + ring_dots(400, 300, 230, 200, 40, 5, '#dff3fb', 25) + T(400, 560, 'icy lumps beyond Neptune', 's'))
night(U4, 'term.29', f'<circle cx="400" cy="300" r="240" fill="none" stroke="#dff3fb" stroke-width="9" stroke-dasharray="3 14" stroke-linecap="round"/>' + disc_sun(400, 300) + orbit(400, 300, 70, 70, GREY) + T(400, 580, 'a huge sphere of icy lumps', 's'))
put(U4, 'term.34', crater_side(400, 340, 130) + T(400, 560, 'bowl with a raised rim', 's'))
put(U4, 'term.35', crater_side(400, 340, 130) + T(400, 560, 'hole with a raised edge', 's') + arrow(120, 200, 280, 330))
put(U4, 'term.46', poly([(200, 540), (330, 140), (470, 140), (600, 540)], BROWN) + path('M400,150 Q380,260 330,330 Q300,420 290,540', 'none', 24, ORG) + path('M420,150 Q440,250 470,350 Q500,440 520,540', 'none', 18, RED) + circ(400, 130, 26, ORG) + T(400, 580, 'lava flowing down', 's'))
night(U4, 'term.8', ''.join(path(f'M{x},120 Q{x+60},250 {x},360 Q{x-50},420 {x+20},470 L{x+90},470 Q{x+120},300 {x+70},120Z', 'rgba(80,230,140,.55)', 3, '#3fbf7f') for x in (110, 330, 560)) + rect(0, 470, 800, 130, '#fff', 0) + ''.join(el(x, 500, 90, 14, '#e6f0f5') for x in (150, 420, 650)) + T(400, 575, 'green lights over snow', 's'))
put(U4, 'term.10', poly([(150, 520), (330, 200), (470, 200), (650, 520)], BROWN) + poly([(330, 200), (470, 200), (445, 160), (355, 160)], '#6a4a2e') + ''.join(circ(x, y, 14, ORG) for x, y in ((380, 110), (440, 80), (410, 140))) + path('M370,170 Q380,300 330,400 Q310,470 300,520', 'none', 18, ORG) + T(400, 575, 'volcano with glowing lava', 's'))
night(U4, 'term.11', circ(400, 290, 200, '#fff') + circ(400, 290, 170, '#e6f4fb') + circ(400, 290, 120, '#2a4a8a') + circ(400, 290, 55, '#8f7a6a') + T(400, 300, 'rock', 's') + T(400, 195, 'dark ocean', 's') + T(400, 150, 'white shell', 's') + T(400, 570, 'moon cut in half', 's'))
night(U4, 'term.12', circ(400, 290, 200, '#fff') + circ(400, 290, 165, '#3b6fb0') + circ(400, 290, 100, '#8f7a6a') + T(400, 100, 'ice', 's') + T(400, 150, 'water', 's') + T(400, 295, 'rock', 's') + T(400, 570, 'water under the ice', 's'))
put(U4, 'term.36', poly([(120, 200), (680, 460), (680, 500), (120, 240)], '#c98a54') + circ(150, 170, 28, RED) + circ(650, 430, 28, RED) + arrow(210, 200, 560, 360) + T(150, 120, 'top', 's') + T(650, 380, 'bottom', 's'))
night(U4, 'term.57', circ(400, 300, 120, GOLD) + circ(430, 300, 120, '#111') + T(400, 520, 'the Moon in front of the Sun', 's'))
MP = [('Mercury', '#9a9a9a', 7, 0, '0'), ('Venus', '#e8c27a', 10, 0, '0'), ('Earth', BLUE, 11, 1, '1'), ('Mars', '#d9683a', 8, 2, '2'),
      ('Jupiter', '#d9a066', 50, 9, 'many'), ('Saturn', '#e6cf8a', 42, 9, 'many'), ('Uranus', '#9fe0e0', 24, 5, 'many'), ('Neptune', '#5a7fe0', 23, 4, 'many')]
MX = (52, 138, 224, 310, 430, 562, 660, 748)
def moon_dots(x, r, n): return ''.join(dot(x + (r + 14 + 9 * (k // 3)) * math.cos(k * 2.4), 250 + (r + 14 + 9 * (k // 3)) * math.sin(k * 2.4), 4, '#666') for k in range(n))
put(U4, 'expl.0', title('Planets and their moons') + ''.join(circ(x, 250, r, f) + moon_dots(x, r, n) + T(x, 400 + 36 * (i % 2), nm, 's') + T(x, 436 + 34 * (i % 2), c, 't') for i, (x, (nm, f, r, n, c)) in enumerate(zip(MX, MP)))
    + T(400, 585, 'number of moons', 's'))
put(U4, 'expl.14', title('A small rock, a wide crater') + circ(120, 190, 12, '#9a9a9a') + arrow(135, 205, 290, 330) + T(200, 420, '20 km each second', 's') + T(200, 470, 'small rock, from a slant', 's')
    + ''.join(thin(*pol(590, 320, 105, a), *pol(590, 320, 105 + (70 if a % 40 == 0 else 40), a), '#7a6a58', 6) for a in range(0, 360, 20)) + circ(590, 320, 100, BROWN) + circ(590, 320, 76, '#8a5a30') + T(590, 500, 'round crater, many times wider', 's'))
put(U4, 'expl.15', title('One dark band in the rock') + ''.join(rect(60, 100 + i * 55, 400, 55, f, 0) for i, f in enumerate(('#f1e6c8', '#e8d9b0', '#f1e6c8', '#e8d9b0', '#f1e6c8', '#e8d9b0', '#f1e6c8', '#e8d9b0'))) + rect(60, 258, 400, 12, '#3b2f2a', 0)
    + rect(60, 100, 400, 440, 'none', 0) + g(rect(-6, -70, 12, 80, '#a9794a', 3) + rect(-26, -88, 52, 22, STEEL, 4), 130, 540, 1, 70) + T(260, 585, 'hammer for scale', 's')
    + ''.join(rect(500, 108 + i * 55, w, 24, '#b0b0c0', 2) for i, w in enumerate((18, 20, 16, 22, 18, 20, 16, 18)) if i != 2) + rect(500, 252, 220, 24, RED, 2) + T(610, 565, 'rare metal in the rock', 's') + T(610, 595, 'tall spike at the band', 's'))
put(U4, 'expl.19', circ(560, 320, 62, '#9a9a9a') + dot(540, 305, 9, '#74747d') + dot(580, 340, 7, '#74747d') + orbit(560, 320, 135, 135, GREY) + orbit(560, 320, 112, 112, ORG) + circ(560, 185, 14, '#b0b0b8') + satellite(180, 110, .8, 20)
    + arrow(240, 130, 520, 180) + T(180, 190, 'spacecraft', 's') + T(130, 420, 'old path (wider)', 's', 'start') + T(130, 460, 'new path (smaller)', 's', 'start') + T(560, 540, 'moonlet circles an asteroid', 's'))
put(U4, 'setup.e1.0', rect(40, 440, 720, 130, '#fff', 4) + ''.join(thin(70, y, 730, y, '#c9ced8', 2) for y in (470, 500, 530)) + rect(180, 340, 420, 110, STEEL, 10) + rect(195, 360, 390, 80, '#fff1d6', 4)
    + ''.join(dot(205 + (k * 41) % 370, 366 + (k * 13) % 8, 4, '#f6c744') for k in range(22)) + rect(640, 240, 36, 210, '#f6c744', 3) + ''.join(thin(640, 250 + k * 20, 658, 250 + k * 20, INK, 2) for k in range(10))
    + T(390, 300, 'flour with yellow dust on top', 's') + T(660, 215, 'tape', 's') + T(390, 595, 'tray on newspaper', 's'))
put(U4, 'setup.e1.2', rect(100, 70, 600, 440, STEEL, 14) + rect(120, 90, 560, 400, '#f6c744', 8) + circ(400, 290, 125, '#fff1d6') + circ(400, 290, 80, '#e8c46a')
    + rect(150, 270, 500, 40, '#fff', 3) + ''.join(thin(170 + k * 20, 270, 170 + k * 20, 288 if k % 2 else 296, INK, 2) for k in range(24)) + T(400, 560, 'measure rim to rim across the crater', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

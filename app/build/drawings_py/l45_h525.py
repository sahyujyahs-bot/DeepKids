"""Code-drawn diagrams for the Sky L4 units (life beyond Earth, moon phases, solar system, stargazing, stars and galaxies,
sun-moon-stars, the Sun).
python3 app/build/drawings_py/l45_h525.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
import l45_h4 as H
rect, path, thin, dashed, T, title, ground, sc, pol, arc, wl = H.rect, H.path, H.thin, H.dashed, H.T, H.title, H.ground, H.sc, H.pol, H.arc, H.wl

out = {}
LB, MP, OW, SS, SG, SF, SM, SU = ('sci.sky.life-beyond-earth.L4', 'sci.sky.moon-phases.L4', 'sci.sky.other-worlds.L4',
    'sci.sky.solar-system.L4', 'sci.sky.stargazing.L4', 'sci.sky.stars-and-galaxies.L4', 'sci.sky.sun-moon-stars.L4', 'sci.sky.the-sun.L4')
CREAM, NIGHT = '#fff6e0', '#14183a'
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, BROWN, WHITE = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#a9794a', '#ffffff'

def put(uid, key, body, bg=CREAM, nstars=0):
    st = ''
    if bg != CREAM:
        r = random.Random(len(body))
        st = ''.join(f'<circle cx="{r.randint(8, 792)}" cy="{r.randint(8, 592)}" r="{r.choice((1.2, 1.8, 2.4))}" fill="#fff6e0" opacity=".85"/>' for _ in range(nstars))
    out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + st + body)
def night(uid, key, body, n=60): put(uid, key, body, NIGHT, n)
def TW(x, y, s, c='s', a='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" style="fill:#fff6e0;stroke:#14183a">{s}</text>'
def glow(cx, cy, r, col, n=4): return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r * (1 + .28 * k):.0f}" fill="{col}" opacity="{.28 - .06 * k:.2f}"/>' for k in range(n, 0, -1))
def starball(cx, cy, r, col, edge='#fff6e0'): return glow(cx, cy, r, col) + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{edge}" stroke-width="3"/>'
def cart(x1, y1, x2, y2, col, w=8):
    a = math.atan2(y2 - y1, x2 - x1); L = 12 + w
    bx, by = x2 - math.cos(a) * L, y2 - math.sin(a) * L
    px, py = -math.sin(a) * (w + 5), math.cos(a) * (w + 5)
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {bx + px:.0f},{by + py:.0f} {bx - px:.0f},{by - py:.0f}" fill="{col}"/>')
def label_line(x1, y1, x2, y2, col=INK): return thin(x1, y1, x2, y2, col, 3)
def moon(cx, cy, r, f, side='r', lit='#fff3c4', dark='#4b5278'):
    """f = lit fraction 0..1; side 'r' lights the right side."""
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{dark}"/>'
    if f > .995: b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{lit}"/>'
    elif f > .005:
        rx = abs(1 - 2 * f) * r; sw = 0 if f < .5 else 1
        d = f'M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} A{rx:.1f},{r} 0 0 {sw} {cx},{cy - r}Z'
        b += f'<path d="{d}" fill="{lit}"' + (f' transform="translate({2 * cx} 0) scale(-1 1)"' if side == 'l' else '') + '/>'
    return b + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
def swatch(x, y, f, label, dark=False):
    return circ(x, y, 13, f) + (TW if dark else T)(x + 24, y + 8, label, 's', 'start')
def molecule_ball(cx, cy, r, col, s=''):
    return circ(cx, cy, r, col) + (T(cx, cy + r * .35, s, 't') if s else '')
def pole_axis_planet(cx, cy, r, tilt=0): pass

# =====================  LIFE BEYOND EARTH  =====================
# term.0 habitable zone
put(LB, 'term.0', circ(300, 300, 255, '#9fd3f0') + circ(300, 300, 185, '#8fd16a') + circ(300, 300, 105, '#ee7a5a') + starball(300, 300, 42, '#f6c744', INK)
    + label_line(375, 265, 570, 130) + label_line(450, 300, 570, 300) + label_line(458, 455, 580, 480)
    + T(575, 125, 'too hot', 't', 'start') + T(575, 300, 'habitable zone', 't', 'start') + T(585, 500, 'too cold', 't', 'start'))
# term.1 planet and atmosphere
put(LB, 'term.1', circ(330, 310, 215, '#cfe9f7') + circ(330, 310, 170, '#4a8fd6')
    + el(280, 260, 60, 38, '#6fb86a', -20) + el(390, 350, 50, 30, '#6fb86a', 30) + el(300, 390, 30, 18, '#6fb86a', 0)
    + arrow(585, 235, 440, 290) + arrow(585, 145, 480, 170)
    + T(595, 245, 'planet', 't', 'start') + T(595, 150, 'atmosphere', 't', 'start'))
# term.2 greenhouse
def greenhouse():
    b = rect(-10, 250, 820, 80, '#cfe9f7', 0) + rect(-10, 470, 820, 140, '#6fb86a', 0)
    for x in (150, 380, 610): b += cart(x, 40, x + 30, 460, YEL, 9)
    b += cart(265, 460, 255, 345, ORG, 8) + cart(495, 460, 485, 345, ORG, 8) + cart(725, 460, 735, 345, ORG, 8)
    b += cart(300, 305, 310, 440, RED, 8) + cart(530, 305, 540, 440, RED, 8)
    b += cart(735, 335, 745, 100, ORG, 8)
    return b + T(60, 300, 'air', 's') + T(60, 520, 'ground', 's')
put(LB, 'term.2', greenhouse() + T(400, 575, 'greenhouse effect', 't'))
# magnetic field + solar wind
def magnet(cx, cy, r):
    b = ''
    for L, col in ((70, '#2d6fb5'), (115, '#4aa3df'), (160, '#6fb8ea')):
        for sg in (1, -1):
            b += f'<path d="M{cx},{cy - r} C{cx + sg * L * 1.6},{cy - L * 1.1} {cx + sg * L * 1.6},{cy + L * 1.1} {cx},{cy + r}" fill="none" stroke="{col}" stroke-width="5"/>'
    return b + circ(cx, cy, r, '#3f8fd0') + el(cx - 12, cy - 12, 20, 13, '#6fb86a', -30) + el(cx + 14, cy + 20, 15, 10, '#6fb86a', 20)
def wind(cx, cy, dys=(60, 110, 160, 210), x0=130):
    b = ''
    for dy in dys:
        for k in (1, -1):
            y = cy + k * dy; e = k * (dy + 190 * math.exp(-dy / 120))
            d = f'M{x0},{y} L{cx - 230},{y} C{cx - 120},{y} {cx - 60},{cy + e} {cx + 60},{cy + e} L770,{cy + e * 1.05}'
            b += f'<path d="{d}" fill="none" stroke="#f6c744" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 13"/>'
    return b
night(LB, 'term.3', glow(-30, 300, 120, YEL) + circ(-30, 300, 120, YEL) + wind(500, 300) + magnet(500, 300, 48)
    + TW(640, 60, 'magnetic field', 't') + TW(150, 590, 'solar wind', 't', 'start'))

# term.4 tube worm by a vent
def tubeworm(x, y, s=1, h=200):
    b = f'<path class="o" d="M{x - 16 * s},{y} L{x - 12 * s},{y - h * s} Q{x},{y - h * s - 12 * s} {x + 12 * s},{y - h * s} L{x + 16 * s},{y} Z" fill="#f3efe6"/>'
    for k in range(-2, 3): b += el(x + k * 9 * s, y - h * s - 22 * s, 7 * s, 30 * s, RED, k * 12)
    return b
def seafloor(y=470):
    b = f'<rect x="-10" y="{y}" width="820" height="{620 - y}" fill="#3a2f35"/>'
    for x, r in ((40, 40), (200, 28), (330, 36), (560, 30), (700, 44)): b += el(x, y + 22, r * 1.6, r * .6, '#4a3d44')
    return b
def chimney(x, y, w=110, h=260):
    return poly([(x - w / 2, y), (x - w * .3, y - h), (x + w * .3, y - h), (x + w / 2, y)], '#2b2630') + el(x, y - h, w * .3, 10, '#15121a')
def plume(x, y, col='#6a4a4a'):
    return ''.join(circ(x + dx, y - k * 38, 20 + k * 7, col).replace('class="o"', 'class="o" opacity=".75"') for k, dx in enumerate((0, 10, -10, 12, -6)))
def bacteria(cx, cy, r, n=22):
    rr = random.Random(cx + cy); b = ''
    for _ in range(n):
        a, d = rr.uniform(0, 6.28), rr.uniform(0, r - 18)
        b += el(cx + d * math.cos(a), cy + d * math.sin(a), 11, 5, '#7be08a', rr.randint(0, 180)).replace('class="o"', 'class="o" style="stroke-width:2"')
    return b
night(LB, 'term.4', seafloor() + chimney(170, 470) + plume(170, 210, '#c9503a') + tubeworm(340, 470, 1.1, 190) + tubeworm(395, 470, .8, 130)
    + label_line(342, 330, 560, 210, '#fff6e0') + circ(640, 190, 120, '#243a63') + circ(640, 190, 120, 'none') + bacteria(640, 190, 120)
    + TW(640, 345, 'bacteria', 't') + TW(170, 540, 'vent', 't') + TW(330, 565, 'tube worm', 't'), 0)
# term.5 black smoker with crabs and worms
def crab(x, y, s=1):
    b = ''
    for sg in (-1, 1):
        for k in range(3): b += line([(x + sg * 14 * s, y + (k * 8 - 4) * s), (x + sg * 40 * s, y + (k * 12 + 4) * s)], 3)
        b += line([(x + sg * 20 * s, y - 6 * s), (x + sg * 34 * s, y - 26 * s)], 3) + circ(x + sg * 36 * s, y - 30 * s, 8 * s, '#fff6e0')
    return b + el(x, y, 26 * s, 17 * s, '#fff6e0') + dot(x - 8 * s, y - 14 * s, 3) + dot(x + 8 * s, y - 14 * s, 3)
def redworm(x, y, h, s=1): return tubeworm(x, y, s, h)
night(LB, 'term.5', seafloor(480) + chimney(400, 480, 170, 300) + plume(400, 170, '#2a2a30') + redworm(250, 485, 110) + redworm(290, 485, 70, .8) + redworm(540, 485, 100) + redworm(575, 485, 60, .8)
    + crab(165, 520, 1.1) + crab(650, 525, 1) + crab(450, 540, .8) + TW(400, 580, 'hydrothermal vent', 't'), 0)
# term.6 bottle with balloon
def bottle():
    b = f'<path class="o" d="M330,260 L330,310 Q270,340 270,400 L270,520 Q270,540 290,540 L510,540 Q530,540 530,520 L530,400 Q530,340 470,310 L470,260 Z" fill="#dff1f7"/>'
    b += f'<path d="M272,420 L528,420 L528,520 Q528,538 510,538 L290,538 Q272,538 272,520Z" fill="#f2d98a"/>'
    return b
rr = random.Random(5)
bub = ''.join(circ(rr.randint(300, 500), rr.randint(440, 520), rr.randint(5, 9), '#fff6e0') for _ in range(9))
yeast = ''.join(el(rr.randint(300, 500), rr.randint(445, 525), 7, 6, '#c9a066') for _ in range(10))
sugar = ''.join(f'<rect x="{rr.randint(300, 490)}" y="{rr.randint(480, 525)}" width="10" height="10" fill="#fff" stroke="{INK}" stroke-width="2" transform="rotate({rr.randint(0, 80)} 400 500)"/>' for _ in range(5))
put(LB, 'term.6', bottle() + yeast + sugar + bub + f'<rect class="o" x="318" y="250" width="164" height="18" rx="6" fill="#c9ced8"/>'
    + el(400, 160, 78, 95, '#f28bb0') + path('M388,248 L412,248 L405,262 L395,262 Z', '#f28bb0')
    + circ(440, 150, 78, 'none').replace('fill="none"', 'fill="#ffffff" fill-opacity=".3"') + thin(497, 205, 560, 270, INK, 14)
    + T(400, 585, 'sign of life', 't') + T(610, 430, 'yeast', 's', 'start') + T(610, 500, 'sugar', 's', 'start') + arrow(605, 425, 505, 475) + arrow(605, 495, 505, 505))
# term.7 absorption spectrum
cols = ['#8b1d9c', '#3a3ac8', '#2aa0d8', '#3fb44a', '#f2e033', '#f28c28', '#e8352b']
band = ''.join(f'<rect x="{80 + i * 90}" y="170" width="92" height="200" fill="{c}"/>' for i, c in enumerate(cols[::-1]))
lines_x = (150, 250, 285, 410, 520, 560, 650)
dark = ''.join(f'<rect x="{x}" y="170" width="{w}" height="200" fill="{INK}"/>' for x, w in zip(lines_x, (6, 4, 9, 5, 12, 4, 7)))
put(LB, 'term.7', band + dark + f'<rect class="o n" x="80" y="170" width="630" height="200"/>'
    + arrow(285, 470, 288, 378) + arrow(520, 470, 524, 378)
    + T(285, 505, 'dark gaps', 't') + T(520, 505, 'gas', 't'))

# term.8 TRAPPIST-1
pc = ['#d9a066', '#7ab6d9', '#e8593b', '#9ad07a', '#c78bd9', '#f2c744', '#ddd']
b = f'<path d="M150,300 L770,300" stroke="{INK}" stroke-width="2" stroke-dasharray="6 8"/>' + starball(85, 300, 55, '#d9402b')
for i, x in enumerate((190, 270, 350, 435, 525, 620, 720)):
    b += circ(x, 300, 20 + (i % 3) * 4, pc[i])
night(LB, 'term.8', b + TW(400, 160, 'TRAPPIST-1', 't'), 40)
# term.9 transit
star = starball(400, 160, 85, '#f6c744') + circ(430, 160, 30, '#2b2b3a')
gr = f'<path d="M110,300 L110,540 L720,540" fill="none" stroke="#fff6e0" stroke-width="4"/>'
curvep = f'<path d="M115,380 L330,380 Q345,380 350,430 L450,430 Q455,380 470,380 L715,380" fill="none" stroke="{YEL}" stroke-width="7" stroke-linejoin="round"/>'
night(LB, 'term.9', star + TW(560, 130, 'transit', 't', 'start') + arrow(555, 135, 468, 158) + gr + curvep
    + TW(400, 585, 'time', 's') + f'<text class="s" transform="translate(60 420) rotate(-90)" text-anchor="middle" style="fill:#fff6e0;stroke:#14183a">light</text>'
    + TW(400, 490, 'dip', 't') + arrow(400, 462, 400, 440), 50)
# term.10 red dwarf and the Sun
def two_stars(uid, key, la, lb):
    night(uid, key, starball(170, 300, 62, '#d9402b') + starball(560, 300, 160, '#f6c744') + TW(170, 460, la, 't') + TW(560, 520, lb, 't'), 50)
two_stars(LB, 'term.10', 'red dwarf', 'Sun')
# term.11 boxes
b = ''; x = 40
for i, w in enumerate((130, 110, 90, 72, 56, 42)):
    h = w; b += rect(x, 300 - h / 2, w, h, ('#f6c744', '#f2a63a', '#e8b46a', '#9ad07a', '#7ab6d9', '#c78bd9')[i], 8)
    x += w
    if i < 5: b += T(x + 22, 312, '×', 't'); x += 44
put(LB, 'term.11', b)
# term.12 methane, term.13 CO2
def legend_balls(items): return ''.join(swatch(x, 540, c, s) for x, c, s in items)
ball = lambda x, y, r, c, t='': circ(x, y, r, c) + (T(x, y + 9, t, 't') if t else '')
b = ''.join(f'<line x1="400" y1="280" x2="{x}" y2="{y}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>' for x, y in ((270, 170), (530, 170), (300, 410), (520, 380)))
put(LB, 'term.12', b + ball(400, 280, 65, '#6b6f7a') + ''.join(ball(x, y, 36, '#fff') for x, y in ((270, 170), (530, 170), (300, 410), (520, 380)))
    + T(400, 70, 'methane', 't') + legend_balls(((200, '#6b6f7a', 'carbon'), (460, '#fff', 'hydrogen'))))
b = ''.join(f'<line x1="400" y1="{y0}" x2="{x}" y2="{y0}" stroke="{INK}" stroke-width="8"/>' for x in (230, 570) for y0 in (290, 312))
put(LB, 'term.13', b + ball(400, 300, 70, '#6b6f7a') + ball(205, 300, 55, RED) + ball(595, 300, 55, RED) + T(400, 130, 'carbon dioxide', 't')
    + legend_balls(((200, '#6b6f7a', 'carbon'), (460, RED, 'oxygen'))))
# term.14 yeast
rr = random.Random(14); b = ''
for _ in range(26):
    x, y = rr.randint(60, 740), rr.randint(60, 490)
    b += el(x, y, 26, 22, '#e2c28a', rr.randint(0, 180))
    if rr.random() < .4: b += el(x + 28, y - 14, 12, 10, '#e2c28a')
for _ in range(34): b += circ(rr.randint(40, 760), rr.randint(40, 500), rr.randint(5, 11), '#d9f0fa').replace('class="o"', 'class="o" style="stroke-width:2"')
put(LB, 'term.14', b + T(400, 575, 'yeast', 't'))
# term.15 carbon chain
b = ''; pts = [(110 + i * 115, 300 + (40 if i % 2 else -40)) for i in range(6)]
for i, (x, y) in enumerate(pts):
    dy = -1 if i % 2 == 0 else 1
    b += f'<line x1="{x}" y1="{y}" x2="{x - 28}" y2="{y + dy * 80 * -1}" stroke="{INK}" stroke-width="7"/>' if False else ''
for (x1, y1), (x2, y2) in zip(pts, pts[1:]): b += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
for i, (x, y) in enumerate(pts):
    up = -1 if y < 300 else 1
    for dx in (-24, 24): b += f'<line x1="{x}" y1="{y}" x2="{x + dx}" y2="{y + up * 85}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' + circ(x + dx, y + up * 85, 20, '#fff')
for x, y, dx in ((pts[0][0], pts[0][1], -1), (pts[-1][0], pts[-1][1], 1)):
    b += f'<line x1="{x}" y1="{y}" x2="{x + dx * 80}" y2="{y + 40}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' + circ(x + dx * 80, y + 40, 20, '#fff')
for x, y in pts: b += circ(x, y, 34, '#6b6f7a')
put(LB, 'term.15', b + T(400, 70, 'organic molecule', 't') + T(400, 580, 'carbon framework: a chain of carbon balls', 's') + legend_balls(()))
# term.16 light from TRAPPIST-1
b = starball(90, 270, 55, '#d9402b') + circ(710, 270, 28, '#4a8fd6') + el(704, 262, 11, 8, '#6fb86a', 0)
b += f'<line x1="90" y1="400" x2="710" y2="400" stroke="#fff6e0" stroke-width="4"/>'
for i, yr in enumerate((0, 10, 20, 30, 40)):
    x = 90 + i * 155; b += thin(x, 388, x, 412, '#fff6e0', 4) + TW(x, 445, str(yr), 's')
b += cart(150, 270, 650, 270, '#f6c744', 10) + TW(400, 480, 'years', 's')
night(LB, 'term.16', b + TW(90, 180, 'TRAPPIST-1', 's') + TW(710, 215, 'Earth', 's') + TW(400, 225, 'about 40 light-years', 't') + TW(400, 560, 'light left 40 years ago', 's'), 50)
# term.17 Enceladus plume
b = circ(400, 200, 150, '#e8eef2')
for x0, x1 in ((290, 270), (350, 340), (410, 420), (470, 480)):
    b += f'<path d="M{x0},{330} Q{(x0 + x1) / 2 - 10},{360} {x1},{410}" fill="none" stroke="{INK}" stroke-width="3" opacity=".5"/>'
for x0, x1 in ((320, 260), (370, 340), (420, 440), (470, 540), (395, 400)):
    b += f'<path d="M{x0 + 10},{345} Q{(x0 + x1) / 2},{420} {x1},{540}" fill="none" stroke="#fff6e0" stroke-width="14" stroke-linecap="round" opacity=".85"/>'
for _ in range(40): b += circ(rr.randint(200, 620), rr.randint(380, 570), rr.randint(2, 4), '#fff6e0').replace('class="o"', 'class="o" style="stroke-width:0"')
b += f'<path d="M250,300 Q400,350 550,300" fill="none" stroke="#6fb8ea" stroke-width="10" stroke-linecap="round" opacity=".7" transform="translate(0 20)"/>' * 0
b += circ(340, 140, 22, '#cfd8de') + circ(450, 250, 16, '#cfd8de') + circ(360, 260, 12, '#cfd8de')
night(LB, 'term.17', b + TW(130, 110, 'Enceladus', 't', 'start') + TW(640, 480, 'plume', 't') + arrow(630, 455, 560, 430) + TW(540, 120, 'cracks', 's', 'start') * 0, 50)
# story.3 four katoris
def katori(x, y, s=1, lid=True):
    b = f'<path class="o" d="M{x - 60 * s},{y} L{x - 48 * s},{y + 45 * s} L{x + 48 * s},{y + 45 * s} L{x + 60 * s},{y} Z" fill="#d8dde6"/>'
    if lid: b += f'<path class="o" d="M{x - 64 * s},{y} Q{x},{y - 36 * s} {x + 64 * s},{y} Z" fill="#c4cad6"/>' + circ(x, y - 30 * s, 6 * s, '#8f8f98')
    return b
b = ''
# 1 balcony
b += rect(20, 120, 170, 330, '#cfe3f2', 8) + rect(20, 400, 170, 50, '#b9a98a', 0) + katori(105, 355, .9) + T(105, 490, 'cold', 't')
# 2 above fridge
b += rect(215, 160, 150, 290, '#f1f3f6', 8) + thin(215, 270, 365, 270, INK, 3) + rect(335, 200, 8, 30, GREY, 3) + katori(290, 125, .75) + T(290, 490, 'warm', 't')
# 3 oven with light
b += rect(390, 200, 180, 250, '#7a7f8c', 8) + rect(412, 240, 136, 170, '#2b2b33', 6) + el(480, 215, 14, 8, YEL) + glow(480, 330, 60, YEL, 2) + katori(480, 355, .85) + T(480, 490, 'oven light', 't')
# 4 geyser
b += rect(610, 150, 150, 250, '#e9edf2', 20) + circ(685, 215, 22, RED) + thin(610, 400, 760, 400, INK, 4) + katori(685, 125, .8, True) + f'<path d="M660,430 Q670,410 660,395 M705,430 Q715,410 705,395" fill="none" stroke="#e8593b" stroke-width="5"/>' + T(685, 490, 'hot', 't')
put(LB, 'story.3', b)
# story.4 idli dome
b = rect(0, 330, 800, 270, '#cfa87a', 0) + rect(60, 260, 340, 100, '#9aa0ad', 10)
for x in (130, 230, 330): b += circ(x, 235, 0, '#fff') + f'<path d="M{x - 55},{275} Q{x},{140} {x + 55},{275} Z" fill="#fff" stroke="{INK}" stroke-width="3" transform="translate(0 0)" opacity="0"/>'
b = rect(0, 400, 800, 200, '#cfa87a', 0)
b += rect(60, 300, 300, 100, '#9aa0ad', 10) + rect(80, 270, 260, 30, '#c9ced8', 6)
for x in (130, 210, 290):
    b += el(x, 255, 34, 22, '#fffdf5') + f'<path d="M{x - 18},{225} q-8,-28 4,-45 M{x + 6},{225} q-8,-28 4,-45" fill="none" stroke="#bfc6d0" stroke-width="5" stroke-linecap="round"/>'
b += f'<path class="o" d="M450,430 L462,520 L738,520 L750,430 Z" fill="#d8dde6"/>' + el(600, 430, 150, 22, '#c4cad6')
b += f'<path class="o" d="M470,425 Q460,300 560,285 Q600,250 650,285 Q745,300 730,425 Z" fill="#fffdf5"/>'
for x, y, r in ((520, 360, 9), (575, 330, 7), (640, 345, 10), (690, 375, 7), (560, 395, 8), (620, 395, 6), (500, 405, 5)): b += circ(x, y, r, '#fff').replace('class="o"', 'class="o" style="stroke-width:2.5"')
put(LB, 'story.4', b + T(600, 570, 'soft, risen batter', 's') + T(210, 570, 'idlis steaming', 's'))

# =====================  MOON PHASES  =====================
night(MP, 'term.0', moon(400, 300, 190, .5) + dashed([(400, 90), (400, 520)], ORG, 5) + TW(400, 70, 'terminator', 't') + arrow(400, 78, 400, 100) * 0
    + T(500, 310, 'lit', 't') + TW(300, 310, 'dark', 't'), 60)
night(MP, 'term.1', ''.join(cart(30, y, 190, y, YEL, 8) for y in (240, 310, 380)) + moon(430, 310, 125, .5, 'l') + H.arc(430, 310, 178, 12, 348).replace('class="o n"', 'class="o n" style="stroke:#fff6e0"').replace('marker-end="url(#a)"', 'marker-end="url(#aw)"') + '<defs><marker id="aw" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#fff6e0"/></marker></defs>'
    + T(380, 318, 'day', 't') + TW(485, 318, 'night', 't') + TW(430, 75, 'one lunar day', 't') + TW(430, 570, 'the Sun lights one half', 's'), 40)
# term.2 lunar dawn
b = rect(-10, 400, 820, 210, '#9a9aa2', 0) + glow(60, 400, 70, YEL, 3) + f'<path d="M-10,400 A70,70 0 0 1 130,400Z" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
b = b.replace(rect(-10, 400, 820, 210, '#9a9aa2', 0), '')
sh = f'<polygon points="470,425 560,425 790,470 700,500" fill="#3b3b46" opacity=".85"/>'
for x, y, w in ((250, 430, 26), (330, 480, 18), (640, 440, 20), (150, 500, 22)):
    sh += f'<polygon points="{x},{y} {x + w * 4},{y + 12} {x + w * 4 + 24},{y + 30} {x + 10},{y + 18}" fill="#3b3b46" opacity=".85"/>' + el(x + 6, y - 4, w, w * .55, '#c8c8d0')
lander = poly([(430, 360), (520, 360), (535, 410), (415, 410)], '#d9c27a') + rect(440, 320, 70, 42, '#f2f2f2', 10) + thin(430, 410, 400, 440, INK, 5) + thin(520, 410, 550, 440, INK, 5) + thin(415, 440, 385, 440, INK, 6) * 0 + circ(475, 340, 10, '#4aa3df') + thin(475, 320, 475, 295, INK, 4) + dot(475, 292, 5)
night(MP, 'term.2', f'<rect class="o" x="-10" y="400" width="820" height="210" fill="#a7a7b0"/>'.replace('class="o"', 'class="o" style="stroke-width:0"') + glow(50, 400, 60, YEL, 3)
    + f'<path d="M-10,400 A60,60 0 0 1 110,400Z" fill="{YEL}"/>' + f'<rect x="-10" y="400" width="820" height="210" fill="#a7a7b0"/>' + f'<line x1="-10" y1="400" x2="810" y2="400" stroke="{INK}" stroke-width="4"/>' + sh + lander + TW(400, 90, 'lunar dawn', 't'), 40)
# term.3 Moon's age
b = rect(30, 120, 740, 330, '#fff', 14) + f'<rect class="o" x="30" y="120" width="740" height="70" rx="14" fill="{RED}"/>' + T(400, 168, "Moon's age", 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#a33a22"')
for i, fr in enumerate((0, .03, .1, .2, .3, .4, .45, .5)):
    x = 85 + i * 90
    b += moon(x, 290, 32, fr) + T(x, 375, str(i), 't') + ('' if i == 7 else '')
    if i: b += f'<line x1="{x - 45}" y1="215" x2="{x - 45}" y2="410" stroke="{INK}" stroke-width="1.5" opacity=".25"/>'
put(MP, 'term.3', b + T(400, 500, 'days since new Moon', 's') + T(85, 430, 'new', 's'))
# term.4 synodic month ring
b = ''
fr = (0, .25, .5, .75, 1, .75, .5, .25); sd = ('r', 'r', 'r', 'r', 'r', 'l', 'l', 'l')
for i in range(8):
    a = math.radians(i * 45); x, y = 400 + 200 * math.sin(a), 300 - 200 * math.cos(a)
    b += moon(round(x), round(y), 46, fr[i], sd[i])
b += H.arc(400, 300, 135, 25, 335, False) if False else ''
put(MP, 'term.4', b + T(400, 292, '29½ days', 't') + T(400, 330, 'synodic month', 's'))
# term.6 highlands
rr = random.Random(6); b = f'<rect width="800" height="600" fill="#b9b9c0"/>'
cr = [(rr.randint(0, 800), rr.randint(0, 600), r) for r in [110] * 3 + [75] * 6 + [50] * 10 + [32] * 16 + [20] * 20]
for x, y, r in cr:
    b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a2a2ab" stroke="#6e6e78" stroke-width="3"/><path d="M{x - r * .75},{y + r * .5} A{r * .9},{r * .9} 0 0 0 {x + r * .6},{y + r * .65}" fill="none" stroke="#e6e6ea" stroke-width="{max(2, r * .08):.0f}" stroke-linecap="round"/><circle cx="{x + r * .15}" cy="{y + r * .2}" r="{r * .6}" fill="#8e8e98" opacity=".55"/>'
put(MP, 'term.6', b + rect(240, 235, 320, 110, '#fff6e0', 14).replace('class="o"', 'class="o" opacity=".92"') + T(400, 288, 'Highlands', 't') + T(400, 325, 'bright, high and older', 's'))
# term.7 maria
b = circ(300, 300, 225, '#dcdce2')
for x, y, rx, ry, rot in ((250, 175, 62, 44, -20), (345, 190, 36, 30, 0), (388, 255, 44, 34, 10), (330, 262, 28, 22, 0), (200, 300, 42, 95, 10), (270, 365, 44, 32, 0), (430, 190, 18, 14, 0)):
    b += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#6c7080" transform="rotate({rot} {x} {y})"/>'
for x, y, r in ((300, 450, 24), (220, 440, 16), (380, 430, 18), (340, 500, 14), (260, 490, 20), (430, 380, 12)):
    b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c4c4cc" stroke="#8a8a94" stroke-width="3"/>'
b += f'<circle cx="300" cy="300" r="225" fill="none" stroke="{INK}" stroke-width="4"/>'
put(MP, 'term.7', b + arrow(590, 190, 410, 255) + arrow(590, 190, 260, 185) + T(600, 175, 'maria', 't', 'start') + T(600, 205, 'lava plains,', 's', 'start') + T(600, 230, 'not water', 's', 'start')
    + arrow(590, 440, 360, 450) + T(600, 450, 'highlands', 't', 'start') + T(600, 480, 'bright and rough', 's', 'start'))
# term.8 crater cross-section
prof = 'M0,300 L140,300 L210,238 L255,262 Q290,395 345,410 L380,372 L400,322 L420,372 L455,410 Q510,395 545,262 L590,238 L660,300 L800,300 L800,600 L0,600 Z'
b = '<rect width="800" height="600" fill="#dfe8f0"/>' + f'<path class="o" d="{prof}" fill="#b9a27a"/>'
for y, col in ((470, '#a68f68'), (540, '#93805c')): b += f'<path d="M0,{y} Q400,{y - 60} 800,{y}" fill="none" stroke="{col}" stroke-width="6" opacity=".9"/>'
put(MP, 'term.8', b + arrow(170, 150, 205, 232) + T(170, 130, 'rim', 't') + arrow(400, 520, 385, 420) * 0 + arrow(240, 470, 320, 405) + T(220, 500, 'bowl', 't')
    + arrow(560, 150, 408, 316) + T(560, 130, 'central peak', 't') + T(400, 585, 'a crater cut in half', 's'))
# term.10 / 11 tides
def sandy(dx): return 470 - .35 * dx
def tidepanel(x0, level, boat=None, label=''):
    edge = (470 - level) / .35
    b = f'<rect x="{x0}" y="90" width="380" height="410" fill="#cfe9f7"/>' + f'<polygon points="{x0},{level} {x0 + edge},{level} {x0},470" fill="#4aa3df"/>'.replace(f'{x0},470', f'{x0},470')
    b += f'<polygon class="o" points="{x0},470 {x0 + 380},{sandy(380):.0f} {x0 + 380},500 {x0},500" fill="#e8cf8f" style="stroke-width:3"/>'
    b += f'<polygon points="{x0},{level} {x0 + edge:.0f},{level} {x0},470" fill="#4aa3df"/><polygon points="{x0},{level} {x0 + edge:.0f},{level} {x0 + edge:.0f},{level + 3} {x0},{level + 3}" fill="#2d7fb8"/>'
    bx = x0 + 320; by = sandy(320)
    b += f'<path d="M{bx},{by} Q{bx + 4},{by - 80} {bx - 12},{by - 130}" fill="none" stroke="#7a5230" stroke-width="10" stroke-linecap="round"/>' + ''.join(el(bx - 12 + dx * 28, by - 132 + abs(dx) * 14, 34, 9, '#4a9a3a', dx * 30) for dx in (-1.5, -.5, .5, 1.5))
    bx = x0 + 262; by = sandy(262)
    b += f'<path d="M{bx},{by} Q{bx - 4},{by - 60} {bx + 10},{by - 100}" fill="none" stroke="#7a5230" stroke-width="9" stroke-linecap="round"/>' + ''.join(el(bx + 10 + dx * 24, by - 102 + abs(dx) * 12, 30, 8, '#4a9a3a', dx * 30) for dx in (-1.5, -.5, .5, 1.5))
    if boat is not None:
        x = x0 + boat; y = sandy(boat) + 2 if level > sandy(boat) + 6 * 0 and False else boat
    return b
def boatshape(x, y): return poly([(x - 62, y - 34), (x + 62, y - 34), (x + 42, y), (x - 42, y)], '#e8593b') + rect(x - 22, y - 70, 44, 36, '#fff6e0', 4) + thin(x + 30, y - 34, x + 30, y - 100, INK, 4) + poly([(x + 30, y - 100), (x + 62, y - 80), (x + 30, y - 62)], YEL)
put(MP, 'term.10', tidepanel(10, 365) + tidepanel(410, 430) + rect(10, 90, 380, 410, 'none', 0) + rect(410, 90, 380, 410, 'none', 0) + T(200, 545, 'high tide', 't') + T(600, 545, 'low tide', 't'))
# boat panels: low tide left (stranded), high tide right (floating)
bd = 190
put(MP, 'term.11', tidepanel(10, 430) + boatshape(10 + bd, sandy(bd) + 3) + tidepanel(410, 365) + boatshape(410 + bd, 365 + 12) + T(200, 545, 'low tide', 't') + T(600, 545, 'high tide', 't'))
def tidepole(hi, lo, name, note):
    b = rect(0, lo, 330, 600 - lo, '#4aa3df', 0).replace('class="o"', 'class="o" style="stroke-width:0"') + rect(0, hi, 330, lo - hi, '#bfe3f5', 0).replace('class="o"', 'class="o" style="stroke-width:0"') * 0
    b = f'<rect x="0" y="{hi}" width="330" height="{lo - hi}" fill="#bfe3f5"/><rect x="0" y="{lo}" width="330" height="{600 - lo}" fill="#4aa3df"/>'
    b += dashed([(0, hi), (800, hi)], '#2d7fb8', 3) + f'<line x1="0" y1="{lo}" x2="800" y2="{lo}" stroke="#2d7fb8" stroke-width="3"/>'
    b += rect(330, 60, 70, 520, '#fffdf5', 6)
    for i in range(14): b += thin(330, 60 + i * 40, 330 + (45 if i % 2 == 0 else 28), 60 + i * 40, INK, 4) + (f'<rect x="331" y="{60 + i * 40}" width="68" height="40" fill="{RED}" opacity=".28"/>' if i % 2 == 0 else '')
    b += cart(170, lo - 4, 170, hi + 8, INK, 5).replace('stroke-width="5"', 'stroke-width="5"') + cart(170, hi + 8, 170, lo - 4, INK, 5) * 0
    return b + T(560, hi - 12, 'highest water', 't') + T(560, lo + 38, 'lowest water', 't') + T(170, 575, note, 's') + T(560, 40, name, 't')
put(MP, 'term.13', tidepole(140, 460, 'spring tide', 'big difference'))
put(MP, 'term.14', tidepole(280, 380, 'neap tide', 'small difference'))
# term.15 libration
b = ''; fy = ('r',) * 5
for i, dx in enumerate((-16, -8, 0, 8, 16)):
    cx = 90 + i * 155; cid = f'lc{i}'
    b += f'<clipPath id="{cid}"><circle cx="{cx}" cy="300" r="62"/></clipPath><circle cx="{cx}" cy="300" r="62" fill="#dcdce2"/><g clip-path="url(#{cid})">'
    for x, y, rx, ry in ((-20, -35, 22, 16), (18, -30, 12, 10), (28, -5, 16, 12), (-34, 8, 12, 30), (-4, 28, 14, 10)):
        b += f'<ellipse cx="{cx + x + dx}" cy="{300 + y + (i - 2) * 3}" rx="{rx}" ry="{ry}" fill="#6c7080"/>'
    if dx: b += f'<circle cx="{cx - dx * 4.3}" cy="300" r="62" fill="none" stroke="#e8903b" stroke-width="10" opacity=".55"/>'
    b += f'</g><circle cx="{cx}" cy="300" r="62" fill="none" stroke="{INK}" stroke-width="4"/>'
    if dx: b += f'<path d="M{cx + (1 if dx < 0 else -1) * 0},{300 - 78} " />'
put(MP, 'term.15', b + T(400, 130, 'libration', 't') + T(400, 460, 'the Moon seems to nod and turn,', 's') + T(400, 490, 'so we glimpse a little of the edge', 's'))
# term.16 reflected light
b = ''.join(circ(60 + (i % 10) * 20, 190 + (i // 10) * 20, 6, YEL).replace('class="o"', 'class="o" style="stroke-width:1.5"') for i in range(100))
b += cart(285, 290, 340, 290, YEL, 8) + circ(450, 290, 95, '#b7b7c0') + circ(420, 260, 20, '#9a9aa4') + circ(480, 320, 24, '#9a9aa4') + circ(470, 245, 12, '#9a9aa4')
b += ''.join(circ(640 + (i % 4) * 28, 245 + (i // 4) * 28, 8, YEL).replace('class="o"', 'class="o" style="stroke-width:1.5"') for i in range(12)) + cart(555, 290, 625, 290, YEL, 8)
put(MP, 'term.16', b + T(150, 450, 'arrives: 100', 't') + T(660, 450, 'bounces back: 12', 't') + T(450, 570, 'The Moon is a dark grey rock', 's'))

# story.4 half Moon over a terrace
b = '<rect width="800" height="300" fill="#2c3a6e"/><rect y="300" width="800" height="120" fill="#e8884a"/><rect y="230" width="800" height="80" fill="#8a5a8c" opacity=".6"/>'
b += moon(400, 215, 150, .5, 'r', '#fff3c4', '#40476e')
for x, y, r in ((422, 125, 24), (432, 205, 30), (418, 290, 22), (470, 160, 16)):
    b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e6dca8" stroke="#a79a62" stroke-width="3"/><path d="M{x},{y - r} A{r},{r} 0 0 1 {x},{y + r} A{r * .45},{r} 0 0 0 {x},{y - r}Z" fill="#1d2142"/>'
for x, y in ((380, 150), (365, 215), (385, 275)): b += f'<polygon points="{x - 9},{y + 9} {x},{y - 12} {x + 9},{y + 9}" fill="#fff3c4"/>'
b += f'<rect class="o" x="-10" y="420" width="820" height="40" fill="#b9825a"/><rect class="o" x="-10" y="460" width="820" height="150" fill="#e4c49a"/>'
for x in range(40, 800, 120): b += rect(x, 395, 30, 30, '#b9825a', 4) + thin(x + 15, 395, x + 15, 380, INK, 3) + el(x + 15, 372, 7, 10, YEL)
put(MP, 'story.4', b + T(400, 535, 'long shadows show the craters, at the edge of the light', 's'))
# =====================  flat-lays  =====================
TABLE = '#ead7a8'
def paper(x, y, w, h, rot=0, col='#ffffff', grid=False):
    b = f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" style="stroke-width:3"/>'
    if grid:
        for i in range(1, int(w // 24) + 1): b += f'<line x1="{x + i * 24}" y1="{y}" x2="{x + i * 24}" y2="{y + h}" stroke="#7aaed6" stroke-width="1.5"/>'
        for j in range(1, int(h // 24) + 1): b += f'<line x1="{x}" y1="{y + j * 24}" x2="{x + w}" y2="{y + j * 24}" stroke="#7aaed6" stroke-width="1.5"/>'
    return b + '</g>'
def pencil(x, y, rot=0, col='#f2c744', L=240):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect class="o" x="0" y="-11" width="{L}" height="22" fill="{col}" style="stroke-width:3"/>'
            f'<polygon class="o" points="{L},-11 {L + 36},0 {L},11" fill="#f1d9b0" style="stroke-width:3"/><polygon points="{L + 24},-4 {L + 36},0 {L + 24},4" fill="{INK}"/>'
            f'<rect class="o" x="-16" y="-11" width="16" height="22" fill="#e8a0b0" style="stroke-width:3"/></g>')
def ruler(x, y, w=300, rot=0):
    b = f'<g transform="rotate({rot} {x + w / 2} {y + 20})"><rect class="o" x="{x}" y="{y}" width="{w}" height="42" fill="#bfe3f5" style="stroke-width:3"/>'
    for i in range(0, int(w // 15) + 1): b += f'<line x1="{x + i * 15}" y1="{y}" x2="{x + i * 15}" y2="{y + (22 if i % 5 == 0 else 12)}" stroke="{INK}" stroke-width="2"/>'
    return b + '</g>'
def tape(x, y): return circ(x, y, 52, '#f6c744') + circ(x, y, 26, TABLE) + f'<polygon class="o" points="{x + 40},{y + 30} {x + 100},{y + 50} {x + 95},{y + 70} {x + 30},{y + 50}" fill="#fbe49a" style="stroke-width:3"/>'
def scissors(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            + f'<polygon class="o" points="0,0 130,-14 130,-4" fill="#d8dde6" style="stroke-width:3"/><polygon class="o" points="0,0 130,14 130,4" fill="#c4cad6" style="stroke-width:3"/>'
            + f'<ellipse class="o" cx="-40" cy="-26" rx="34" ry="22" fill="#e8593b" transform="rotate(20 -40 -26)"/><ellipse class="o" cx="-40" cy="26" rx="34" ry="22" fill="#e8593b" transform="rotate(-20 -40 26)"/>'
            + circ(0, 0, 6, '#8f8f98') + '</g>')
def clockface(x, y, r=70):
    b = circ(x, y, r, '#fff')
    for i in range(12): b += thin(x + (r - 12) * math.sin(i * .5236), y - (r - 12) * math.cos(i * .5236), x + (r - 3) * math.sin(i * .5236), y - (r - 3) * math.cos(i * .5236), INK, 3)
    return b + thin(x, y, x + 5, y - 42, INK, 5) + thin(x, y, x + 32, y + 12, INK, 4) + dot(x, y, 5)
def pencilset(x, y):
    return ''.join(pencil(x, y + i * 34, -4 + i * 2, c, 190) for i, c in enumerate((RED, BLUE, GREEN)))
put(OW, 'flow.ch1', paper(40, 60, 260, 190, -4) + paper(70, 300, 200, 150, 3, '#f4c88a') + pencil(340, 110, 8) + pencilset(340, 190) + ruler(330, 400, 330, -6) + tape(690, 120) + scissors(590, 300, 20), TABLE)
put(SF, 'flow.a1', paper(60, 90, 330, 400, -5) + paper(360, 120, 330, 400, 4) + pencil(220, 540, -3), TABLE)
put(SM, 'flow.e1', paper(60, 70, 330, 420, -3, '#ffffff', True) + pencilset(430, 120) + pencil(430, 280, 3) + ruler(430, 430, 320, 0), TABLE)
put(SM, 'flow.a2', paper(50, 80, 320, 410, -3) + clockface(590, 190, 90) + ruler(420, 360, 320, 4) + pencil(420, 500, -2), TABLE)
put(SM, 'flow.a3', paper(60, 80, 360, 440, -3) + clockface(600, 250, 100) + pencil(470, 450, 6), TABLE)
# =====================  OTHER WORLDS  =====================
def penguin(x, y, s=1):
    return g(el(0, 0, 42, 62, '#2b2f45') + el(4, 8, 28, 46, '#fff') + poly([(-6, -46), (22, -42), (-6, -34)], ORG) + dot(-6, -30, 0) + circ(-8, -34, 6, '#fff') + dot(-8, -34, 3) + poly([(-18, 62), (6, 62), (-6, 72)], ORG) + poly([(8, 62), (30, 62), (20, 72)], ORG) + el(-44, 10, 12, 34, '#2b2f45', 20), x, y, s)
def camel(x, y, s=1):
    b = ''.join(f'<rect class="o" x="{lx}" y="20" width="16" height="78" rx="6" fill="#c9985a"/>' for lx in (-66, -46, 38, 58))
    b += el(0, 0, 88, 38, '#d9a964') + el(10, -42, 28, 30, '#d9a964')
    b += f'<path class="o" d="M-62,-18 Q-112,-30 -108,-100 L-84,-104 Q-86,-52 -50,-30Z" fill="#d9a964"/>' + el(-100, -112, 30, 17, '#d9a964', -8) + circ(-108, -116, 4, INK)
    return g(b, x, y, s)
def cross(x, y): return f'<g transform="translate({x} {y})"><line x1="-26" y1="-26" x2="26" y2="26" stroke="{RED}" stroke-width="9" stroke-linecap="round"/><line x1="26" y1="-26" x2="-26" y2="26" stroke="{RED}" stroke-width="9" stroke-linecap="round"/></g>'
b = circ(400, 300, 230, '#cfe9f7')
b += f'<clipPath id="pz"><circle cx="400" cy="300" r="230"/></clipPath><g clip-path="url(#pz)"><polygon points="400,60 170,60 170,540 400,540" fill="#e9f5fb"/><polygon points="400,60 640,60 640,540 400,540" fill="#f0c97a"/></g>'
b += f'<path d="M400,70 Q380,300 400,530" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 8"/><circle cx="400" cy="300" r="230" fill="none" stroke="{INK}" stroke-width="4"/>'
b += penguin(275, 380, 1.1) + camel(540, 380, .95) + camel(285, 170, .5) + cross(285, 170) + penguin(525, 175, .55) + cross(525, 175)
put(OW, 'term.26', b + T(400, 40, 'Habitable for whom?', 't') + T(275, 500, 'cold side', 's') + T(540, 520, 'hot side', 's') + T(400, 585, 'red cross: could not live there', 's'))

# =====================  SOLAR SYSTEM  =====================
def balance(cx, cy, L, theta, left, right, bg_ground=True):
    """theta > 0 lowers the left pan. left/right: function(x, y_pan_top) -> svg."""
    t = math.radians(theta); lx, ly = cx - L * math.cos(t), cy + L * math.sin(t); rx, ry = cx + L * math.cos(t), cy - L * math.sin(t)
    b = poly([(cx - 70, 560), (cx + 70, 560), (cx + 18, cy), (cx - 18, cy)], '#8f6a4a') + rect(cx - 110, 548, 220, 24, '#7a5638', 6)
    b += f'<line x1="{lx:.0f}" y1="{ly:.0f}" x2="{rx:.0f}" y2="{ry:.0f}" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><line x1="{lx:.0f}" y1="{ly:.0f}" x2="{rx:.0f}" y2="{ry:.0f}" stroke="#c9985a" stroke-width="8" stroke-linecap="round"/>' + circ(cx, cy, 18, '#c9985a')
    for ex, ey in ((lx, ly), (rx, ry)):
        py = ey + 150
        b += thin(ex, ey, ex - 70, py, INK, 3) + thin(ex, ey, ex + 70, py, INK, 3) + f'<path class="o" d="M{ex - 85:.0f},{py} Q{ex:.0f},{py + 36} {ex + 85:.0f},{py}Z" fill="#d8dde6"/>'
    return b + left(lx, ly + 150) + right(rx, ry + 150)
def nuts_box(x, y):
    b = rect(x - 55, y - 74, 110, 74, '#b9825a', 6)
    for i in range(12): b += f'<polygon class="o" points="{" ".join(f"{x - 44 + (i % 6) * 17 + 8 * math.cos(k * 1.047):.0f},{y - 60 + (i // 6) * 22 + 8 * math.sin(k * 1.047):.0f}" for k in range(6))}" fill="#9aa3b0" style="stroke-width:2"/>'
    return b
def cotton_box(x, y):
    b = rect(x - 55, y - 74, 110, 74, '#b9825a', 6)
    return b + ''.join(circ(x - 40 + i * 20, y - 70 + (i % 2) * -6, 17, '#fff') for i in range(5)) + circ(x - 20, y - 90, 18, '#fff') + circ(x + 12, y - 92, 20, '#fff')
put(SS, 'term.3', balance(400, 190, 230, 9, nuts_box, cotton_box) + T(400, 100, 'same size, different weight', 't') * 0 + T(400, 40, 'same size, different weight', 't'))
# term.4 Earth layers
b = circ(330, 300, 235, '#b98a5c') + circ(330, 300, 223, '#a24a2a') + circ(330, 300, 128, '#f28c28') + circ(330, 300, 46, '#ffd24a')
for lab, y, tx, ty in (('crust', 0, 0, 0),): pass
b += label_line(330, 70, 600, 70) * 0
put(SS, 'term.4', b + arrow(600, 190, 360, 288) + T(610, 190, 'inner core', 't', 'start') + T(610, 218, 'solid', 's', 'start')
    + arrow(600, 330, 380, 360).replace('x2="380"', 'x2="395"') + T(610, 330, 'outer core', 't', 'start') + T(610, 358, 'liquid', 's', 'start')
    + arrow(600, 450, 410, 420) + T(610, 450, 'mantle', 't', 'start') + T(610, 478, 'thick rock', 's', 'start')
    + arrow(600, 90, 480, 90).replace('x2="480"', 'x2="458"') * 0 + arrow(560, 110, 478, 128) + T(570, 105, 'crust', 't', 'start'))
# term.7 planet greenhouse
c = (500, 310); R = 190
b = circ(*c, R + 38, '#dff0f8') + circ(*c, R, '#3f8fd0') + el(450, 230, 55, 32, '#6fb86a', -15) + el(560, 330, 45, 28, '#6fb86a', 25) + el(470, 400, 36, 20, '#6fb86a', 0)
b += glow(-30, 310, 80, YEL, 3) + circ(-30, 310, 80, YEL)
for y in (250, 310, 370):
    xs = c[0] - math.sqrt(R ** 2 - (y - c[1]) ** 2); b += cart(110, y, round(xs), y, YEL, 9)
def radial(a, r0, r1, col):
    return cart(round(c[0] + r0 * math.sin(math.radians(a))), round(c[1] - r0 * math.cos(math.radians(a))), round(c[0] + r1 * math.sin(math.radians(a))), round(c[1] - r1 * math.cos(math.radians(a))), col, 7)
for a in (20, 60, 100): b += radial(a, R + 4, R + 30, ORG) + radial(a + 8, R + 34, R + 6, RED)
b += radial(140, R + 4, R + 85, ORG)
put(SS, 'term.7', b + T(560, 580, 'heat is turned back by the air', 's') + T(270, 130, 'sunlight reaches the ground', 's'))
# term.8 plate and orbit
b = f'<ellipse class="o" cx="190" cy="340" rx="150" ry="62" fill="#9fb4c8"/><ellipse class="o" cx="190" cy="318" rx="150" ry="62" fill="#e8eef4"/><ellipse cx="190" cy="318" rx="118" ry="46" fill="#fff" stroke="#9fb4c8" stroke-width="3"/>'
b += f'<ellipse cx="600" cy="318" rx="150" ry="62" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9"/>' + starball(600, 318, 30, YEL, INK) + circ(700, 296, 14, '#4a8fd6')
b += cart(355, 318, 430, 318, INK, 6)
put(SS, 'term.8', b + T(190, 440, 'a round plate, tilted', 's') + T(600, 440, 'an orbit: only a little stretched', 's') + T(400, 150, 'the same oval shape', 't'))
# term.9 ruler of distances
x0, sc9 = 130, 105
b = rect(90, 380, 640, 60, '#e8c27a', 4)
for i in range(0, 62):
    xx = x0 + i * sc9 / 10; hh = 26 if i % 10 == 0 else (16 if i % 5 == 0 else 9)
    b += thin(xx, 380, xx, 380 + hh, INK, 3)
for i in range(6): b += T(x0 + i * sc9, 432 + 22, str(i), 't')
b = b.replace('432', '432')
b += circ(90, 340, 56, YEL) + circ(x0 + sc9, 355, 16, '#4a8fd6') + el(x0 + sc9 - 4, 350, 6, 4, '#6fb86a') + circ(x0 + 1.5 * sc9, 360, 11, '#d9633f')
jx = x0 + 5.2 * sc9
b += circ(jx, 320, 58, '#e8c9a0') + ''.join(f'<path d="M{jx - 56},{320 + dy} Q{jx},{320 + dy + 8} {jx + 56},{320 + dy}" fill="none" stroke="#b9794a" stroke-width="8" opacity=".8"/>' for dy in (-28, -4, 18, 38))
b += circ(jx, 320, 58, 'none')
put(SS, 'term.9', b + T(x0 + sc9, 300, 'Earth', 's') + T(x0 + 1.5 * sc9 + 20, 330, 'Mars', 's', 'start') * 0 + T(x0 + 1.5 * sc9 + 6, 322, 'Mars', 's') + T(jx, 240, 'Jupiter', 's')
    + T(60, 285, 'Sun', 's') + T(400, 120, 'Earth\'s distance from the Sun = 1', 't') + T(400, 160, 'the other planets measured in the same step', 's'))
# term.10 light takes time
night(SS, 'term.10', glow(-20, 300, 110, YEL) + circ(-20, 300, 110, YEL) + cart(100, 300, 780, 300, YEL, 8) + circ(250, 300, 22, '#4a8fd6') + el(246, 296, 8, 6, '#6fb86a') + circ(640, 300, 18, '#6fa8e8')
    + clockface(250, 180, 55).replace('stroke-dasharray', '') + clockface(640, 180, 55) + TW(250, 400, 'Earth', 's') + TW(640, 400, 'Neptune', 's')
    + TW(250, 495, '8 minutes', 't') + TW(640, 495, '4 hours', 't') + TW(400, 560, 'sunlight takes time to travel', 's'), 40)
# term.11 frost line
rr = random.Random(11)
b = f'<ellipse cx="400" cy="320" rx="380" ry="230" fill="#7a5a44" opacity=".55"/>'
for _ in range(330):
    a = rr.uniform(0, 6.283); d = rr.uniform(.12, .98); x, y = 400 + 370 * d * math.cos(a), 320 + 222 * d * math.sin(a)
    inside = (((x - 400) / 195) ** 2 + ((y - 320) / 118) ** 2) < 1
    if inside:
        b += circ(round(x), round(y), rr.randint(2, 4), '#9c6b45').replace('class="o"', 'class="o" style="stroke-width:1"')
    else:
        if rr.random() < .55: b += f'<polygon points="{x},{y - 8} {x + 5},{y} {x},{y + 8} {x - 5},{y}" fill="#f4fbff" stroke="#9fd0e8" stroke-width="1.5"/>'
        else: b += circ(round(x), round(y), rr.randint(2, 4), '#9c6b45').replace('class="o"', 'class="o" style="stroke-width:1"')
b += f'<ellipse cx="400" cy="320" rx="195" ry="118" fill="none" stroke="#fff6e0" stroke-width="5" stroke-dasharray="3 12"/>' + starball(400, 320, 30, YEL, INK)
night(SS, 'term.11', b + TW(630, 130, 'frost line', 't') + arrow(600, 140, 560, 215).replace('#a', '#a') + TW(400, 580, 'ice only forms beyond the frost line', 's') + TW(400, 440, 'rock grains', 's').replace('fill:#fff6e0', 'fill:#fff6e0') * 0, 30)
# term.12 spin axis
b = circ(400, 310, 170, '#4a8fd6') + el(350, 250, 60, 36, '#6fb86a', -20) + el(450, 360, 50, 30, '#6fb86a', 25)
b += dashed([(400, 80), (400, 540)], INK, 4) + H.arc(400, 310, 215, 215, 330, True) + f'<line x1="330" y1="150" x2="330" y2="110" stroke="{INK}" stroke-width="5"/><polygon points="330,110 360,122 330,134" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
b = b.replace('<line x1="330" y1="150" x2="330" y2="110"', '<line x1="330" y1="146" x2="330" y2="106"')
put(SS, 'term.12', b + T(470, 70, 'axis', 't') + T(120, 330, 'spin', 't') + T(330, 590, 'flag', 's') * 0)

# term.13 Earth field and solar wind (cream-free dark version)
night(SS, 'term.13', glow(-30, 300, 120, YEL) + circ(-30, 300, 120, YEL) + wind(500, 300) + magnet(500, 300, 48) + TW(640, 60, 'magnetic field', 't') + TW(150, 590, 'solar wind', 't', 'start'))
# =====================  STARGAZING  =====================
# term.1 Saptarishi and the Pole Star
pts = {'Dubhe': (250, 250), 'Merak': (275, 360), 'Phecda': (470, 345), 'Megrez': (450, 235), 'Alioth': (545, 200), 'Mizar': (630, 215), 'Alkaid': (720, 270)}
chain = ['Merak', 'Phecda', 'Megrez', 'Dubhe', 'Merak']
b = dashed([pts['Merak'], pts['Dubhe'], (222, 118)], '#f6c744', 4) + ''.join(thin(*pts[a], *pts[c], '#fff6e0', 3) for a, c in zip(chain, chain[1:]))
b += thin(*pts['Megrez'], *pts['Alioth'], '#fff6e0', 3) + thin(*pts['Alioth'], *pts['Mizar'], '#fff6e0', 3) + thin(*pts['Mizar'], *pts['Alkaid'], '#fff6e0', 3)
b += ''.join(starball(x, y, 9, '#fff6e0', '#fff6e0') for x, y in pts.values()) + starball(215, 105, 14, YEL, '#fff6e0')
night(SG, 'term.1', b + TW(300, 80, 'Pole Star (Dhruva)', 't', 'start') + TW(560, 430, 'Saptarishi', 't') + TW(150, 330, 'pointers', 's') + arrow(190, 320, 240, 290) * 0, 80)
# term.5 ecliptic and zodiac
def tinyconst(x, y, k):
    rr = random.Random(k); pts = [(x + rr.randint(-22, 22), y + rr.randint(-16, 16)) for _ in range(4)]
    return ''.join(thin(*a, *c, '#cfe0ff', 2) for a, c in zip(pts, pts[1:])) + ''.join(dot(px, py, 4, '#fff6e0') for px, py in pts)
b = f'<ellipse cx="400" cy="320" rx="330" ry="135" fill="none" stroke="#6fb8ea" stroke-width="22" opacity=".35" transform="rotate(-14 400 320)"/><ellipse cx="400" cy="320" rx="330" ry="135" fill="none" stroke="#6fb8ea" stroke-width="4" transform="rotate(-14 400 320)"/>'
for k in range(12):
    a = math.radians(k * 30 + 15); x, y = 330 * math.cos(a), 135 * math.sin(a); r14 = math.radians(-14)
    X, Y = 400 + x * math.cos(r14) - y * math.sin(r14), 320 + x * math.sin(r14) + y * math.cos(r14)
    if k == 3: b += starball(round(X), round(Y), 22, YEL, '#fff6e0')
    else: b += tinyconst(round(X), round(Y), k)
night(SG, 'term.5', b + TW(400, 80, 'ecliptic: the Sun\'s path', 't') + TW(400, 560, 'zodiac: twelve star groups along it', 't'), 70)
# term.10 star brightness row
stars_ = [(70, 20, YEL, 'Sun', '1'), (190, 11, '#e8593b', 'Proxima', '0.002'), (310, 24, '#f6c744', 'Alpha Cen A', '1.5'), (435, 32, '#fff6e0', 'Sirius A', '25'), (570, 42, '#cfe3ff', 'Spica', '12,000'), (712, 52, '#8fc4ff', 'Rigel', '120,000')]
b = f'<line x1="20" y1="330" x2="780" y2="330" stroke="#fff6e0" stroke-width="4"/>'
for x, r, col, nm, n in stars_: b += starball(x, 290 - 0, r, col, '#fff6e0') + TW(x, 410, nm, 's') + TW(x, 460, n, 't')
night(SG, 'term.10', b + TW(400, 70, 'Suns of light each star gives out', 't') + TW(400, 560, 'Sun = 1', 's'), 50)
# term.11 magnitude scale
b = rect(60, 300, 680, 50, '#fff6e0', 6).replace('fill="#fff6e0"', 'fill="#fff6e0"')
for i in range(6):
    x = 100 + i * 120; b += thin(x, 300, x, 350, INK, 4) + T(x, 392, str(i + 1), 't') + starball(x, 230, 40 - i * 7, '#fff6e0' if i < 3 else '#cfd8ee', '#fff6e0')
b += cart(120, 450, 720, 450, '#fff6e0', 7)
night(SG, 'term.11', b + TW(120, 505, 'brightest', 't') + TW(700, 505, 'faintest', 't'), 40)
# term.15 spinning top precession
b = f'<ellipse cx="400" cy="150" rx="150" ry="40" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="7 8"/>' + H.arc(400, 150, 150, 200, 330, False).replace('class="o n"', 'class="o n" style="stroke:#fff6e0"') * 0
b += dashed([(400, 500), (448, 152)], '#f6c744', 4) + cart(560, 150, 505, 105, '#fff6e0', 5) * 0
top = f'<g transform="translate(400 500) rotate(8)">' + poly([(-85, -150), (85, -150), (0, 0)], '#e8593b').replace('class="o"', 'class="o" style="stroke:#fff6e0"') + f'<ellipse class="o" cx="0" cy="-150" rx="85" ry="20" fill="#f28c28" style="stroke:#fff6e0"/><rect class="o" x="-6" y="-215" width="12" height="70" fill="#c9ced8" style="stroke:#fff6e0"/></g>'
night(SG, 'term.15', b + top + circ(448, 150, 9, YEL) + cart(530, 175, 480, 150, '#fff6e0', 4) * 0 + TW(560, 110, 'slow circle of the axis', 's') + TW(400, 570, 'a wobble that takes about 26,000 years for the Earth', 's'), 60)

# =====================  STARS AND GALAXIES  =====================
night(SF, 'term.0', starball(130, 300, 150, YEL) + starball(700, 300, 14, '#fff6e0') + f'<line x1="290" y1="300" x2="672" y2="300" stroke="#fff6e0" stroke-width="3" stroke-dasharray="3 12" stroke-linecap="round"/>'
    + TW(130, 520, 'the Sun', 't') + TW(700, 360, 'a far star', 't') + TW(400, 80, 'the Sun is a star too', 't'), 60)
# term.1 gas in a jar
rr = random.Random(1)
b = '<path class="o" d="M250,130 L250,170 Q190,200 190,260 L190,500 Q190,540 230,540 L570,540 Q610,540 610,500 L610,260 Q610,200 550,170 L550,130 Z" fill="#eef7fb"/>' + rect(240, 112, 320, 26, '#c9ced8', 8)
pts = [(rr.randint(215, 585), rr.randint(215, 515)) for _ in range(46)]
b += ''.join(circ(x, y, 7, '#8f8f98').replace('class="o"', 'class="o" style="stroke-width:2"') for x, y in pts)
for k in range(10):
    a = k * .628; b += cart(round(400 + 40 * math.cos(a)), round(370 + 40 * math.sin(a)), round(400 + 130 * math.cos(a)), round(370 + 105 * math.sin(a)), '#e8903b', 5)
put(SF, 'term.1', b + T(400, 580, 'gas fills its container', 't'))
# term.2 light-year ruler
b = starball(70, 250, 40, YEL) + starball(735, 250, 11, '#fff6e0') + rect(70, 330, 670, 44, '#fff6e0', 4)
for i in range(0, 34): b += thin(70 + i * 20, 330, 70 + i * 20, 330 + (24 if i % 5 == 0 else 14), INK, 2.5)
b += cart(80, 300, 440, 300, YEL, 9) + clockface(470, 285, 36)
night(SF, 'term.2', b + TW(470, 200, '1 year', 's') + TW(400, 440, 'light-year:', 't') + TW(400, 480, 'the distance light goes in one year', 's') + TW(70, 320, '', 's'), 60)
# term.3 two street lamps
def lamp(x, y, s):
    return glow(x + 24 * s, y - 130 * s, 40 * s, YEL, 3) + thin(x, y, x, y - 130 * s, '#8f8f98', 9 * s) + f'<path d="M{x},{y - 130 * s} Q{x},{y - 160 * s} {x + 24 * s},{y - 150 * s}" fill="none" stroke="#8f8f98" stroke-width="{7 * s}" stroke-linecap="round"/>' + el(x + 24 * s, y - 146 * s, 18 * s, 8 * s, '#fff6e0')
b = poly([(-10, 600), (810, 600), (810, 360), (-10, 360)], '#2c2f4a') + poly([(150, 600), (650, 600), (470, 330), (330, 330)], '#3b3f60')
night(SF, 'term.3', b + lamp(110, 560, 2.2) + lamp(660, 380, .75) + TW(110, 590, 'near', 's') * 0 + TW(400, 70, 'same lamp, different brightness', 't') + TW(210, 120, 'near: bright', 's') + TW(700, 260, 'far: dim', 's'), 40)
# term.4 star thermometer
b = rect(380, 60, 40, 400, '#fff', 20) + circ(400, 490, 48, RED) + rect(390, 100, 20, 380, RED, 6).replace('class="o"', 'class="o" style="stroke-width:0"')
for i in range(9): b += thin(420, 90 + i * 45, 440, 90 + i * 45, INK, 3)
b += starball(150, 130, 44, '#bcd8ff', '#fff6e0') + cart(205, 130, 372, 130, '#fff6e0', 5) + starball(650, 360, 44, '#d9402b', '#fff6e0') + cart(595, 360, 430, 360, '#fff6e0', 5)
night(SG if False else SF, 'term.4', b + TW(150, 215, 'hotter star', 't') + TW(150, 245, 'blue-white', 's') + TW(650, 445, 'cooler star', 't') + TW(650, 475, 'red', 's') + TW(500, 70, 'hot', 't', 'start') + TW(500, 470, 'cool', 't', 'start'), 40)
# term.5 prism and dark lines
cols = ['#e8352b', '#f28c28', '#f2e033', '#3fb44a', '#2aa0d8', '#3a3ac8', '#8b1d9c']
b = poly([(230, 120), (330, 120), (280, 30)], '#cfe9f7') * 0 + f'<polygon class="o" points="250,300 350,300 300,170" fill="#dff1f8" opacity=".9"/>'
b = f'<polygon class="o" points="235,330 345,330 290,190" fill="#dff1f8"/>' + f'<line x1="20" y1="290" x2="262" y2="290" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
for i, c in enumerate(cols): b += f'<line x1="318" y1="285" x2="720" y2="{120 + i * 40}" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
strip = ''.join(f'<rect x="{70 + i * 94}" y="440" width="94" height="90" fill="{c}"/>' for i, c in enumerate(cols))
dl = ''.join(f'<rect x="{x}" y="440" width="{w}" height="90" fill="{INK}"/>' for x, w in ((140, 5), (205, 8), (330, 4), (400, 10), (500, 5), (590, 7)))
put(SF, 'term.5', b + strip + dl + rect(70, 440, 658, 90, 'none', 0) + T(400, 580, 'dark lines', 't') + arrow(420, 560, 405, 535) * 0, bg=NIGHT, nstars=0) if False else None
night(SF, 'term.5', b.replace('stroke="#fff"', 'stroke="#fff6e0"') + strip + dl + cart(404, 560, 404, 538, '#fff6e0', 4) + TW(480, 585, 'dark lines', 't') + TW(150, 335, 'sunlight', 's') + TW(560, 95, 'a band of colours', 's'), 30)
# term.6 salt grain to atom
iso = poly([(80, 300), (170, 255), (260, 300), (170, 345)], '#ffffff') + poly([(80, 300), (170, 345), (170, 440), (80, 395)], '#dfe3ea') + poly([(260, 300), (170, 345), (170, 440), (260, 395)], '#c4cad6')
b = iso + circ(540, 300, 175, '#fff6e0') + thin(262, 280, 370, 150, INK, 3) + thin(262, 400, 370, 450, INK, 3)
b += ''.join(circ(540 + d * math.cos(a), 300 + d * math.sin(a), 13, '#8fb4e8').replace('class="o"', 'class="o" style="stroke-width:2"') for d, a in [(0, 0)] + [(60, k * 1.047) for k in range(6)] + [(118, k * .5236 + .26) for k in range(12)])
put(SF, 'term.6', b + T(170, 490, 'a grain of salt', 's') + T(540, 520, 'atom', 't') + T(400, 575, 'not to scale: the atom is far, far smaller', 's') + T(540, 90, 'zoomed in', 's'))
# term.7 hydrogen atom
b = circ(400, 300, 200, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:4 10;stroke-width:3"') + circ(400, 300, 70, '#f6c744') + T(400, 322, 'H', 't').replace('class="t"', 'class="t" style="font-size:60px"') + circ(400 + 200 * math.cos(-.6), 300 + 200 * math.sin(-.6), 14, '#4a8fd6')
put(SF, 'term.7', b + T(400, 560, 'hydrogen: the lightest atom', 't') + T(640, 210, 'electron', 's', 'start'))
# term.9 fusion
b = ''.join(starball(x, y, 22, '#e8593b', '#fff6e0') for x, y in ((100, 250), (160, 250), (100, 310), (160, 310)))
b += cart(215, 280, 305, 280, '#fff6e0', 7) + starball(390, 280, 40, '#f28c28', '#fff6e0') + cart(450, 280, 520, 280, '#fff6e0', 7) + starball(630, 280, 40, '#f28c28', '#fff6e0')
for k in range(10):
    a = k * .628 + .2; b += f'<line x1="{630 + 58 * math.cos(a):.0f}" y1="{280 + 58 * math.sin(a):.0f}" x2="{630 + 100 * math.cos(a):.0f}" y2="{280 + 100 * math.sin(a):.0f}" stroke="#f6c744" stroke-width="7" stroke-linecap="round"/>'
night(SF, 'term.9', b + TW(130, 400, '4 hydrogen', 's') + TW(390, 400, '1 helium', 's') + TW(630, 420, 'light and heat', 's') + TW(400, 90, 'fusion', 't'), 40)
# term.10 star cut open
b = glow(400, 300, 220, '#f28c28') + circ(400, 300, 220, '#f6c744') + circ(400, 300, 175, '#f6b73c') + circ(400, 300, 120, '#f28c28') + starball(400, 300, 52, '#fffdf5', '#fff6e0')
b += f'<path d="M400,300 L{400 + 230},{300 - 120} L{400 + 230},{300 + 120} Z" fill="{NIGHT}" opacity="0"/>'
night(SF, 'term.10', b + arrow(640, 170, 440, 280).replace('#1f2440', '#fff6e0') * 0 + TW(130, 110, 'hot gas', 't') + TW(400, 575, 'core', 't') + cart(400, 535, 400, 360, '#fff6e0', 5) + cart(150, 125, 235, 200, '#fff6e0', 5), 40)
b = ''
# term.11 Sun gives light and heat
plant = rect(120, 480, 90, 70, '#c9753a', 6) + thin(165, 480, 165, 400, '#3f7d35', 8) + el(130, 420, 36, 16, '#5fae4a', -20) + el(200, 400, 36, 16, '#5fae4a', 20) + el(150, 455, 30, 14, '#5fae4a', -10)
cup = f'<path class="o" d="M560,440 L580,540 L690,540 L710,440 Z" fill="#fff"/>' + el(635, 440, 75, 14, '#c9753a') + f'<path d="M710,455 q50,10 8,60" fill="none" stroke="{INK}" stroke-width="6"/>' + f'<path d="M610,420 q-15,-25 0,-45 M650,420 q-15,-25 0,-45" fill="none" stroke="#bfc6d0" stroke-width="6" stroke-linecap="round"/>'
put(SF, 'term.11', starball(400, 130, 60, YEL, INK) + ''.join(cart(400 + int(90 * math.cos(a)), 130 + int(90 * math.sin(a)), 400 + int(160 * math.cos(a)), 130 + int(160 * math.sin(a)), YEL, 7) for a in (0.2, 0.6, 2.5, 2.95, 0.0 + 3.14)) + cart(350, 205, 230, 360, YEL, 8) + cart(450, 205, 600, 340, ORG, 8)
    + plant + cup + T(400, 585, 'the Sun gives out energy as light and heat', 't') * 0 + T(400, 585, 'the Sun gives out light and heat', 't'))
# term.12 more mass
star_obj = lambda x, y: starball(x, y - 62, 62, YEL, INK)
planet_obj = lambda x, y: circ(x, y - 22, 22, '#4a8fd6')
put(SF, 'term.12', balance(400, 190, 230, 11, star_obj, planet_obj) + T(400, 52, 'more mass', 't'))
# term.13 gravity in, pressure out
b = starball(400, 300, 110, YEL, INK)
for k in range(12):
    a = k * .5236; ox, oy = math.cos(a), math.sin(a)
    b += cart(round(400 + 270 * ox), round(300 + 270 * oy), round(400 + 150 * ox), round(300 + 150 * oy), '#6fb8ea', 9) + cart(round(400 + 20 * ox), round(300 + 20 * oy), round(400 + 70 * ox), round(300 + 70 * oy), RED, 6)
night(SF, 'term.13', b + TW(400, 575, 'gravity pulls in', 't') + TW(120, 70, 'pressure pushes out', 's', 'start') * 0, 50)
# term.14 tyre cut open
b = circ(400, 300, 230, '#2b2b33') + circ(400, 300, 190, '#dff1f8') + circ(400, 300, 190, 'none') + ''.join(cart(round(400 + 30 * math.cos(k * .5236)), round(300 + 30 * math.sin(k * .5236)), round(400 + 165 * math.cos(k * .5236)), round(300 + 165 * math.sin(k * .5236)), RED, 8) for k in range(12))
put(SF, 'term.14', b.replace('class="o" cx="400" cy="300" r="230"', 'class="o" cx="400" cy="300" r="230"') + T(400, 590, 'hot gas pushes out on the wall', 't'))
# term.16 red giant vs the Sun
night(SF, 'term.16', starball(230, 300, 190, '#e8593b') + starball(650, 300, 45, YEL) + TW(230, 540, 'red giant', 't') + TW(650, 540, 'the Sun today', 't'), 40)
# term.17 white dwarf and Sirius
night(SF, 'term.17', starball(150, 300, 7, '#fff6e0') + starball(560, 300, 130, '#cfe3ff') + TW(150, 360, 'white dwarf', 't') + TW(150, 395, 'about the size of Earth', 's') + TW(560, 500, 'Sirius', 't') + TW(400, 90, 'stars come in very different sizes', 't'), 50)

# term.20 black hole
b = ''.join(f'<path d="M0,{300 + dy} Q400,{300 + dy * .45} 800,{300 + dy}" fill="none" stroke="#f6c744" stroke-width="5" stroke-linecap="round"/>' for dy in (-210, -150, 150, 210))
b += circ(400, 300, 112, 'none').replace('class="o"', 'class="o" style="stroke:#f28c28;stroke-width:6;opacity:.8"') + f'<circle cx="400" cy="300" r="90" fill="#05050c" stroke="#fff6e0" stroke-width="3"/>'
night(SF, 'term.20', b + TW(400, 575, 'black hole', 't') + TW(640, 330, 'no light comes out', 's', 'start') * 0 + TW(400, 440, 'no light comes out', 's'), 110)
# term.21 Orion
O = {'Betelgeuse': (310, 160), 'Bellatrix': (490, 160), 'Meissa': (400, 95), 'Alnitak': (365, 290), 'Alnilam': (400, 295), 'Mintaka': (435, 300), 'Saiph': (320, 430), 'Rigel': (485, 435)}
links = (('Meissa', 'Betelgeuse'), ('Meissa', 'Bellatrix'), ('Betelgeuse', 'Alnitak'), ('Bellatrix', 'Mintaka'), ('Alnitak', 'Alnilam'), ('Alnilam', 'Mintaka'), ('Alnitak', 'Saiph'), ('Mintaka', 'Rigel'))
b = ''.join(f'<line x1="{O[a][0]}" y1="{O[a][1]}" x2="{O[c][0]}" y2="{O[c][1]}" stroke="#fff6e0" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/>' for a, c in links)
b += ''.join(starball(x, y, 9 if n in ('Alnitak', 'Alnilam', 'Mintaka', 'Meissa') else 12, '#ffb27a' if n == 'Betelgeuse' else '#bcd8ff' if n in ('Rigel', 'Bellatrix') else '#fff6e0', '#fff6e0') for n, (x, y) in O.items())
b += f'<rect x="560" y="330" width="225" height="225" rx="12" fill="#1d2350" stroke="#fff6e0" stroke-width="2"/>' + thin(578, 372, 578, 560, '#4a8fd6', 6) + TW(672, 360, 'seen from the side', 's') + TW(600, 578, 'Earth', 's', 'start')
for i, (n, ly) in enumerate((('Bellatrix', 250), ('Betelgeuse', 550), ('Saiph', 650), ('Rigel', 860), ('Meissa', 1100), ('Mintaka', 1200), ('Alnitak', 1260), ('Alnilam', 2000))):
    y = 385 + i * 24; x = 578 + ly * .1
    b += f'<line x1="578" y1="{y}" x2="{x:.0f}" y2="{y}" stroke="#fff6e0" stroke-width="2" stroke-dasharray="2 5"/>' + dot(round(x), y, 5, '#fff6e0')
night(SF, 'term.21', b + TW(400, 575, 'Orion', 't') , 60)
# term.22 nakshatra band
b = f'<path d="M0,250 Q400,200 800,250 L800,350 Q400,300 0,350Z" fill="#2a3470" stroke="#6fb8ea" stroke-width="3"/>'
rr = random.Random(22)
def bandy(x, off): return 250 + off + 50 * 0 - 50 * math.sin(math.pi * x / 800) * 1.0
for i in range(27):
    x0 = 14 + i * 28.3
    b += f'<line x1="{x0:.0f}" y1="{bandy(x0, 0) + 8:.0f}" x2="{x0:.0f}" y2="{bandy(x0, 100) + 12:.0f}" stroke="#6fb8ea" stroke-width="1.5"/>'
    for _ in range(3):
        x = x0 + rr.uniform(6, 22); y = bandy(x, 0) + rr.uniform(25, 85); b += dot(round(x), round(y), rr.choice((2, 3, 4)), '#fff6e0')
hx = 14 + 9 * 28.3 + 14
b += f'<rect x="{hx - 14:.0f}" y="{bandy(hx, 0) + 6:.0f}" width="28" height="96" fill="#6fb8ea" opacity=".3"/>' + moon(round(hx), round(bandy(hx, 0)) + 70, 15, .6, 'r')
night(SF, 'term.22', b + arrow(hx, 500, hx, 405).replace('#1f2440', '#fff6e0') * 0 + cart(round(hx), 480, round(hx), 410, '#fff6e0', 5) + TW(round(hx), 520, 'nakshatra', 't') + TW(400, 100, 'the Moon\'s path across the sky: 27 star patches', 't') + TW(400, 565, 'one of 27', 's'), 60)
# term.24 telescope on a hill
b = '<path d="M-10,600 L-10,430 Q150,380 330,450 Q420,500 450,600Z" fill="#4a7d3a" stroke="#1f2440" stroke-width="4"/>'
b += thin(180, 410, 130, 450, INK, 5) + thin(180, 410, 230, 450, INK, 5) + thin(180, 410, 180, 455, INK, 5)
tel = f'<g transform="translate(180 410) rotate(-50)"><rect class="o" x="-30" y="-16" width="60" height="32" fill="#8f8f98"/><rect class="o" x="-10" y="-22" width="300" height="44" fill="#e8eef4"/><rect class="o" x="280" y="-30" width="30" height="60" fill="#8f8f98"/><rect class="o" x="-50" y="-8" width="24" height="16" fill="#2b2b33"/></g>'
nb = '<rect x="450" y="556" width="360" height="50" fill="#4a7d3a"/>' + f'<rect class="o" x="560" y="470" width="220" height="14" fill="#9a6a3a"/><rect class="o" x="580" y="484" width="12" height="70" fill="#9a6a3a"/><rect class="o" x="750" y="484" width="12" height="70" fill="#9a6a3a"/>'
nb += f'<rect class="o" x="580" y="430" width="90" height="40" fill="#fff"/><rect class="o" x="672" y="430" width="90" height="40" fill="#fff"/>' + ''.join(thin(590, 440 + k * 8, 660, 440 + k * 8, '#9fb4c8', 2) for k in range(4)) + thin(690, 445, 750, 440, '#4a8fd6', 3) + thin(690, 455, 740, 457, '#4a8fd6', 3)
nb += rect(560, 410, 150, 16, '#bfe3f5', 2) + pencil(690, 420, -12, YEL, 80).replace('rotate(-12)', 'rotate(-12)')
night(SF, 'term.24', b + tel + nb + TW(400, 60, 'observe · measure · test', 't') + TW(180, 590, 'telescope', 's') + TW(670, 590, 'notebook, ruler, pencil', 's'), 90)
# term.25 astrology chart
b = circ(400, 300, 230, '#fffdf5') + circ(400, 300, 150, '#f4e6c8') + circ(400, 300, 60, '#fffdf5')
for k in range(12):
    a = math.radians(k * 30); b += thin(400 + 60 * math.sin(a), 300 - 60 * math.cos(a), 400 + 230 * math.sin(a), 300 - 230 * math.cos(a), INK, 3)
shapes = ['circle', 'tri', 'sq', 'star', 'dia', 'cres']
for k in range(12):
    a = math.radians(k * 30 + 15); x, y = 400 + 190 * math.sin(a), 300 - 190 * math.cos(a); sh = shapes[k % 6]; c = ('#e8593b', '#4a8fd6', '#7ab648', '#f6c744')[k % 4]
    if sh == 'circle': b += circ(round(x), round(y), 14, c)
    elif sh == 'tri': b += poly([(x, y - 16), (x + 15, y + 12), (x - 15, y + 12)], c)
    elif sh == 'sq': b += rect(round(x) - 13, round(y) - 13, 26, 26, c, 3)
    elif sh == 'star': b += poly([(x + 18 * math.sin(i * 1.2566), y - 18 * math.cos(i * 1.2566)) for i in (0, 2, 4, 1, 3)], c)
    elif sh == 'dia': b += poly([(x, y - 17), (x + 13, y), (x, y + 17), (x - 13, y)], c)
    else: b += moon(round(x), round(y), 14, .35, 'r', c, '#fffdf5')
b += starball(480, 230, 14, YEL, INK) + moon(330, 380, 16, .4, 'r') + circ(440, 380, 9, RED) + circ(350, 250, 8, BLUE)
put(SF, 'term.25', b + T(400, 590, 'astrology chart', 't') + T(400, 66, 'symbols for the Sun, Moon and planets', 's'))
# term.28 orbit
night(SF, 'term.28', starball(400, 300, 52, YEL) + f'<ellipse cx="400" cy="300" rx="260" ry="200" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="3 10"/>' + circ(400 + 260 * math.cos(.7), 300 + 200 * math.sin(.7), 20, '#4a8fd6')
    + f'<path d="M400,100 Q560,110 640,200" fill="none" stroke="#fff6e0" stroke-width="5" marker-end="url(#aw)"/><defs><marker id="aw" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#fff6e0"/></marker></defs>'
    + TW(400, 575, 'orbit', 't') + TW(655, 440, 'Earth', 's'), 50)

# term.29 telescope gathers light
b = thin(300, 360, 230, 570, '#8f8f98', 8) + thin(300, 360, 330, 570, '#8f8f98', 8) + thin(300, 360, 400, 560, '#8f8f98', 8)
rays = ''.join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#f6c744" stroke-width="5" stroke-linecap="round"/>' for x1, y1, x2, y2 in ((690, 120, 560, 190), (720, 160, 590, 230), (665, 90, 530, 165), (745, 200, 615, 272)))
tel = (f'<g transform="translate(240 410) rotate(-30)"><rect class="o" x="-40" y="-9" width="40" height="18" fill="#2b2b33"/><polygon class="o" points="0,-14 0,14 300,40 300,-40" fill="#e8eef4"/>'
       f'<rect class="o" x="296" y="-46" width="24" height="92" fill="#8f8f98"/><ellipse class="o" cx="326" cy="0" rx="12" ry="48" fill="#bfe3f5"/></g>')
night(SF, 'term.29', b + tel + rays + TW(670, 330, 'wide lens', 't') + TW(120, 380, 'eyepiece', 't') + TW(400, 570, 'gathers light', 't') * 0 + TW(560, 75, 'gathers light', 't'), 70)
# term.30 infrared through dust
cloud = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8a6a4a" opacity=".95"/>' for x, y, r in ((300, 300, 80), (360, 240, 80), (420, 330, 90), (480, 260, 80), (530, 320, 75), (400, 270, 85), (330, 350, 60)))
b = starball(70, 300, 30, YEL) + cloud
b += ''.join(cart(110, y, 250, y, YEL, 6) for y in (240, 300, 360)) + ''.join(cart(110, y, 690, y, '#e8352b', 6) for y in (270, 330)) * 0
b += ''.join(f'<line x1="260" y1="{y}" x2="610" y2="{y}" stroke="#e8352b" stroke-width="6" stroke-dasharray="2 12" stroke-linecap="round"/>' for y in (270, 330)) + cart(610, 270, 690, 270, '#e8352b', 6) + cart(610, 330, 690, 330, '#e8352b', 6)
b += rect(700, 255, 70, 90, '#8f8f98', 8) + circ(700, 300, 26, '#2b2b33') + circ(700, 300, 12, '#bfe3f5')
b += ''.join(cart(110, y, 255, y, '#e8352b', 6) for y in (270, 330))
night(SF, 'term.30', b + TW(180, 190, 'visible light stops', 's') + TW(430, 480, 'infrared goes through', 's') + TW(735, 400, 'camera', 's') + TW(400, 565, 'infrared', 't'), 50)
# term.31 expanding balloon with dots
dots = [(.0, .0), (.55, .1), (-.5, .35), (.2, -.6), (-.3, -.45), (.62, .5), (-.65, -.05), (.1, .7), (-.1, .38), (.5, -.35)]
def balloon(cx, cy, r): return circ(cx, cy, r, '#f28bb0') + ''.join(circ(round(cx + dx * r), round(cy + dy * r), 7, '#fff6e0').replace('class="o"', 'class="o" style="stroke-width:2"') for dx, dy in dots) + poly([(cx - 10, cy + r), (cx + 10, cy + r), (cx, cy + r + 20)], '#f28bb0')
put(SF, 'term.31', balloon(190, 300, 90) + balloon(590, 290, 180) + cart(310, 300, 390, 300, INK, 6) + T(190, 470, 'before', 't') + T(590, 520, 'after', 't') + T(400, 60, 'dots drift apart as the balloon grows', 's'))
# term.32 expanding from a point
b = f'<polygon points="80,300 650,70 650,530" fill="#2a2f5e" opacity=".85"/>' + glow(80, 300, 18, '#fff6e0', 4)
for i, x in enumerate((200, 320, 440, 560, 650)):
    rr_ = (x - 80) * .43; b += f'<ellipse cx="{x}" cy="300" rx="{rr_ * .22:.0f}" ry="{rr_:.0f}" fill="none" stroke="#6fb8ea" stroke-width="3"/>'
rr = random.Random(32); b += ''.join(dot(rr.randint(420, 640), rr.randint(150, 450), 3, '#fff6e0') for _ in range(40))
night(SF, 'term.32', b + circ(80, 300, 10, '#fffdf5').replace('class="o"', 'class="o" style="stroke:#fff6e0"') + cart(120, 560, 700, 560, '#fff6e0', 6) + TW(400, 590, 'time', 's') + TW(120, 230, 'Big Bang', 't', 'start') + TW(700, 300, 'now', 's', 'start') * 0, 30)
# term.33 spiral galaxy with a dark matter halo
b = f'<circle cx="400" cy="300" r="270" fill="#5a6fd0" opacity=".28"/><circle cx="400" cy="300" r="270" fill="none" stroke="#7a8fe8" stroke-width="3" stroke-dasharray="4 10"/>'
rr = random.Random(33)
for arm in (0, 3.14159):
    for k in range(160):
        t = k / 160 * 4.6; r = 22 + t * 24; a = t + arm + rr.uniform(-.12, .12); rrr = r + rr.uniform(-9, 9)
        b += circ(round(400 + rrr * math.cos(a)), round(300 + rrr * .62 * math.sin(a)), rr.choice((2, 3, 3, 4)), '#fff6e0').replace('class="o"', 'class="o" style="stroke-width:0"')
b += glow(400, 300, 30, '#f6e08a', 3) + f'<ellipse cx="400" cy="300" rx="30" ry="20" fill="#f6e08a"/>'
night(SF, 'term.33', b + TW(400, 575, 'dark matter halo', 't') + TW(400, 40, 'a faint glow, much larger than the galaxy', 's') * 0, 60)
# term.34 light pollution
b = '<rect y="300" width="800" height="300" fill="#e8884a"/><rect y="200" width="800" height="110" fill="#c6623f" opacity=".85"/><rect y="120" width="800" height="90" fill="#7a3f5a" opacity=".8"/>'
rr = random.Random(34); b += ''.join(dot(rr.randint(5, 795), rr.randint(5, 110), 2, '#fff6e0') for _ in range(55)) + ''.join(dot(rr.randint(5, 795), rr.randint(200, 280), 1.5, '#fff6e0') for _ in range(4))
x = 0
while x < 800:
    w = rr.randint(40, 90); h = rr.randint(110, 240); b += f'<rect x="{x}" y="{560 - h}" width="{w}" height="{h + 60}" fill="#1b1d33" stroke="#0e1022" stroke-width="2"/>'
    for wy in range(560 - h + 14, 548, 26):
        for wx in range(x + 8, x + w - 10, 20):
            if rr.random() < .55: b += f'<rect x="{wx}" y="{wy}" width="9" height="12" fill="#f6c744"/>'
    x += w + 4
put(SF, 'term.34', b + T(400, 60, 'light pollution: the glow hides the stars', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#14183a"'), NIGHT)
# term.35 red dwarf and Sun (same drawing as life-beyond-earth term.10)
two_stars(SF, 'term.35', 'red dwarf', 'the Sun')
# term.36 planet shines by reflected light
b = glow(-30, 300, 150, YEL, 3) + circ(-30, 300, 150, YEL) + ''.join(cart(150, y, 395, 300 + (y - 300) * .62, YEL, 7) for y in (160, 220, 300, 380, 440)) + moon(520, 300, 110, .5, 'l', '#9ad0f0', '#243066') + el(480, 250, 26, 14, '#6fb86a', 0) * 0
night(SF, 'term.36', b + TW(520, 460, 'planet', 't') + TW(400, 70, 'a planet shines by reflecting starlight', 't') + TW(480, 540, 'dark side', 's') * 0, 50)
# term.38 many galaxies
def minigal(x, y, s, rot, k):
    col = ('#bcd8ff', '#ffe9a8', '#ffd0d0')[k % 3]
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse rx="34" ry="14" fill="{col}" opacity=".4"/><path d="M0,0 C10,-14 30,-12 34,-2 M0,0 C-10,14 -30,12 -34,2" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
            f'<ellipse rx="8" ry="5" fill="#fff6e0"/></g>')
rr = random.Random(38); b = ''
for i in range(60):
    big = i < 5; b += minigal(rr.randint(40, 760), rr.randint(60, 520), rr.uniform(1.4, 2.1) if big else rr.uniform(.28, .75), rr.randint(0, 180), i)
night(SF, 'term.38', b + TW(400, 575, 'galaxies in the universe', 't'), 30)
# term.39 thin cloud between two stars
b = starball(90, 300, 28, '#fff6e0') + starball(710, 300, 22, '#bcd8ff')
for x, y, rx, ry, rot in ((300, 280, 120, 26, -10), (420, 320, 140, 22, 8), (520, 270, 110, 18, -5), (380, 300, 160, 14, 0)):
    b += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#a07a9a" opacity=".32" transform="rotate({rot} {x} {y})"/>'
night(SF, 'term.39', b + TW(400, 440, 'a thin cloud of gas and dust', 's'), 70)
# term.40 twinkling
b = starball(400, 90, 28, '#fff6e0')
for i, y in enumerate((220, 300, 380)): b += f'<path d="M0,{y} Q100,{y - 30} 200,{y} T400,{y} T600,{y} T800,{y}" fill="none" stroke="#6fb8ea" stroke-width="22" opacity=".28" stroke-linecap="round"/>'
b += f'<polyline points="400,120 420,190 385,250 425,320 390,390 415,470 400,520" fill="none" stroke="#f6c744" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>' + cart(400, 480, 400, 545, '#f6c744', 5)
night(SF, 'term.40', b + TW(600, 160, 'star', 's') + TW(120, 300, 'moving air', 's') + TW(400, 585, 'moving air bends the light', 't'), 40)
# term.41 matter
b = el(160, 290, 80, 60, '#9a9aa4') + el(140, 270, 24, 16, '#b4b4be') + f'<path class="o" d="M400,360 Q300,300 360,200 Q420,150 480,220 Q520,300 400,360Z" fill="#5fae4a"/><line x1="400" y1="360" x2="400" y2="190" stroke="{INK}" stroke-width="4"/><line x1="400" y1="360" x2="400" y2="395" stroke="{INK}" stroke-width="7"/>' + starball(640, 290, 55, YEL, INK)
b += f'<path d="M110,470 L110,490 L690,490 L690,470 M400,490 L400,515" fill="none" stroke="{INK}" stroke-width="4"/>'
put(SF, 'term.41', b + T(160, 450, 'matter', 't') + T(400, 450, 'matter', 't') + T(640, 450, 'matter', 't') + T(400, 560, 'matter', 't').replace('class="t"', 'class="t" style="font-size:34px"'))
# term.42 microwave between infrared and radio
b = ''
for i, (c, nm, wlen) in enumerate((('#f4a79a', 'infrared', 24), ('#f6c744', 'microwave', 60), ('#9ad07a', 'radio', 140))):
    x0 = 20 + i * 262
    b += rect(x0, 170, 250, 250, c, 12) + wl([(x0 + 10 + k, 295 + 60 * math.sin(2 * math.pi * k / wlen)) for k in range(0, 231, 3)], INK, 5) + T(x0 + 125, 465, nm, 't')
b += cart(50, 530, 750, 530, INK, 5)
put(SF, 'term.42', b + T(400, 100, 'the waves get longer', 't') + T(400, 580, 'microwave sits between infrared and radio', 's') + T(110, 515, 'shorter', 's') + T(690, 515, 'longer', 's') * 0)
# term.44 moonlight is reflected sunlight
night(SF, 'term.44', glow(-40, 100, 100, YEL, 3) + circ(-40, 100, 100, YEL) + cart(80, 120, 335, 222, YEL, 8) + moon(420, 260, 90, .5, 'l') + cart(345, 310, 235, 480, '#fff6e0', 7) + circ(200, 520, 36, '#4a8fd6') + el(190, 512, 14, 10, '#6fb86a')
    + TW(500, 400, 'Moon', 't') + TW(200, 585, 'Earth', 't') + TW(150, 40, 'sunlight', 's') * 0 + TW(190, 235, 'sunlight', 's') + TW(300, 410, 'reflected light', 's', 'start') + TW(600, 60, 'reflection', 't'), 50)
# term.45 particle smaller than an atom
b = circ(580, 300, 150, 'none').replace('class="o"', 'class="o" style="stroke:#fff6e0;stroke-dasharray:4 9"') + starball(580, 300, 40, '#e8593b', '#fff6e0') + circ(580, 150, 12, '#6fb8ea') + circ(710, 340, 12, '#6fb8ea') + circ(480, 420, 12, '#6fb8ea')
b += dot(180, 300, 5, '#fff6e0') + ''.join(cart(150 - k * 50, 300, 118 - k * 50, 300, '#f6c744', 4) for k in range(3))
night(SF, 'term.45', b + TW(180, 360, 'particle', 't') + TW(580, 500, 'atom', 't') + TW(400, 90, 'a particle smaller than an atom', 't'), 40)

# story.2 Pleiades by eye and by telescope
rr = random.Random(2)
b = circ(190, 290, 150, '#0b0f2b') + circ(610, 290, 150, '#0b0f2b')
for x, y in ((150, 250), (190, 240), (225, 270), (170, 300), (215, 315), (195, 280)): b += starball(x, y, 6, '#fff6e0', '#fff6e0')
b += f'<circle cx="610" cy="290" r="110" fill="#6fb8ea" opacity=".22"/>' + ''.join(starball(round(610 + d * math.cos(a)), round(290 + d * math.sin(a)), rr.choice((3, 4, 5, 6)), '#bcd8ff', '#bcd8ff') for d, a in [(rr.uniform(0, 105), rr.uniform(0, 6.28)) for _ in range(46)])
b += circ(190, 290, 150, 'none').replace('class="o"', 'class="o" style="stroke:#fff6e0"') + circ(610, 290, 150, 'none').replace('class="o"', 'class="o" style="stroke:#fff6e0"')
night(SF, 'story.2', b + cart(360, 290, 440, 290, '#fff6e0', 7) + TW(190, 500, 'by eye', 't') + TW(610, 500, 'by telescope', 't') + TW(190, 535, 'six faint stars', 's') + TW(610, 535, 'dozens of stars', 's'), 40)
# story.3 Milky Way over mountains with a dark-lane bird
b = ''.join(f'<ellipse cx="400" cy="270" rx="{rx}" ry="{ry}" fill="#8fa8e8" opacity="{op}" transform="rotate(-28 400 270)"/>' for rx, ry, op in ((470, 110, .18), (420, 85, .22), (360, 60, .3)))
rr = random.Random(3)
for _ in range(160):
    t = rr.uniform(-1, 1); x, y = 400 + t * 380 * math.cos(-.49) + rr.uniform(-60, 60), 270 + t * 380 * math.sin(-.49) + rr.uniform(-45, 45); b += dot(round(x), round(y), rr.choice((1, 1.5, 2, 2.5)), '#fff6e0')
bird = '<g transform="translate(400 275) rotate(-28)"><path d="M-110,10 C-80,-20 -10,-25 40,0 L90,-12 C110,-70 100,-110 120,-105 L132,-95 L112,-85 C120,-40 110,-5 95,12 L50,20 C20,40 -60,40 -110,10Z" fill="#12163a" stroke="#fff6e0" stroke-width="2" stroke-dasharray="4 5"/><path d="M-20,32 L-25,90 M10,34 L12,90" stroke="#12163a" stroke-width="9" stroke-linecap="round"/></g>'
b += bird + '<polygon points="-10,600 -10,470 90,400 170,470 260,350 360,470 450,420 560,500 650,380 740,460 810,430 810,600" fill="#0b0d1f" stroke="#fff6e0" stroke-width="2"/>'
night(SF, 'story.3', b + TW(400, 75, 'the dark lanes of the Milky Way', 't') + TW(400, 110, 'look like a long-necked bird', 's') + TW(400, 575, 'mountains', 's') * 0, 50)
# =====================  SUN, MOON AND STARS  =====================
def moon_ring(label, sub):
    b = ''; fr = (0, .25, .5, .75, 1, .75, .5, .25); sd = ('r', 'r', 'r', 'r', 'r', 'l', 'l', 'l')
    for i in range(8):
        a = math.radians(i * 45); b += moon(round(400 + 200 * math.sin(a)), round(300 - 200 * math.cos(a)), 46, fr[i], sd[i])
    b += f'<path d="M265,130 A200,200 0 0 1 335,100" fill="none" stroke="{INK}" stroke-width="5"/>' * 0
    return b + T(400, 292, label, 't') + T(400, 330, sub, 's')
put(SM, 'term.1', moon_ring('one Moon month', 'new, growing, full, shrinking') + H.arc(400, 300, 128, 12, 78))
# term.0 one turn is a day
b = glow(-30, 300, 130, YEL, 3) + circ(-30, 300, 130, YEL) + circ(480, 300, 160, '#4a8fd6') + el(440, 250, 60, 36, '#6fb86a', -20) + el(520, 350, 50, 30, '#6fb86a', 25)
b += f'<path d="M480,140 A160,160 0 0 1 480,460 Z" fill="#14183a" opacity=".45"/>' + f'<line x1="324" y1="270" x2="324" y2="215" stroke="#fff6e0" stroke-width="5"/><polygon points="324,215 290,228 324,241" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
b += H.arc(480, 300, 205, 150, 30, True).replace('class="o n"', 'class="o n" style="stroke:#fff6e0"').replace('url(#a)', 'url(#aw)') + '<defs><marker id="aw" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#fff6e0"/></marker></defs>'
night(SM, 'term.0', b + TW(480, 560, 'one turn = one day', 't') + TW(250, 190, 'flag', 's') + TW(690, 130, 'spin', 's') * 0 + TW(300, 330, 'day side', 's') * 0, 50)
# term.2 Earth around the Sun, four seasons (northern half)
b = starball(400, 320, 60, YEL, INK) + f'<ellipse cx="400" cy="320" rx="235" ry="180" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="3 10"/>'
for ang, nm in ((90, 'summer'), (0, 'autumn'), (270, 'winter'), (180, 'spring')):
    x, y = 400 + 235 * math.cos(math.radians(ang)), 320 + 180 * math.sin(math.radians(ang))
    b += circ(round(x), round(y), 28, '#4a8fd6') + el(round(x) - 6, round(y) - 6, 10, 7, '#6fb86a') + f'<line x1="{x - 10:.0f}" y1="{y - 40:.0f}" x2="{x + 10:.0f}" y2="{y + 40:.0f}" stroke="#fff6e0" stroke-width="3"/>'
    b += TW(round(x) + (60 if ang == 0 else -60 if ang == 180 else 0), round(y) + (62 if ang == 90 else -44 if ang == 270 else 6), nm, 't', 'start' if ang == 0 else 'end' if ang == 180 else 'middle')
b += f'<path d="M520,545 Q640,520 690,420" fill="none" stroke="#fff6e0" stroke-width="5" marker-end="url(#aw)"/><defs><marker id="aw" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#fff6e0"/></marker></defs>'
night(SM, 'term.2', b + TW(400, 36, 'one year', 't') + TW(400, 590, 'seasons for the northern half of the Earth', 's'), 40)
# term.3 sunrise behind palms
b = '<rect width="800" height="360" fill="#fde9a8"/><rect y="250" width="800" height="110" fill="#f9c37a" opacity=".6"/>' + circ(400, 340, 70, ORG).replace('class="o"', 'class="o" style="stroke-width:4"')
b += f'<rect class="o" x="-10" y="340" width="820" height="270" fill="#3f7d4a"/>'
for x, s_ in ((90, 1.1), (200, 1.4), (320, 1), (500, 1.2), (640, 1.5), (740, 1)):
    h = 150 * s_; b += f'<path d="M{x},350 Q{x + 8},{350 - h / 2} {x - 4},{350 - h}" fill="none" stroke="#2d2a28" stroke-width="{8 * s_}" stroke-linecap="round"/>' + ''.join(el(x - 4 + k * 26 * s_, 350 - h + abs(k) * 10 * s_, 34 * s_, 8 * s_, '#1f4a2a', k * 28) for k in (-1.5, -.5, .5, 1.5))
put(SM, 'term.3', b + T(400, 440, 'horizon', 't') + f'<line x1="-10" y1="340" x2="810" y2="340" stroke="{INK}" stroke-width="4"/>' + arrow(400, 420, 400, 345))
# horizon sunrise marks
def horizon(marks, arrow_pts=None, extra='', note=''):
    b = '<rect width="800" height="330" fill="#fde9a8"/>' + rect(-10, 330, 820, 290, '#3f7d4a', 0) + f'<line x1="-10" y1="330" x2="810" y2="330" stroke="{INK}" stroke-width="5"/>'
    for i, (x, op) in enumerate(marks): b += f'<g opacity="{op}">' + f'<path d="M{x - 38},330 A38,38 0 0 1 {x + 38},330Z" fill="{ORG}" stroke="{INK}" stroke-width="4"/>' + '</g>'
    b += T(60, 380, 'N', 't') + T(740, 380, 'S', 't') + T(400, 380, 'E', 't') + T(400, 430, '(looking east at sunrise)', 's')
    return b + (arrow_pts or '') + extra
put(SM, 'term.4', horizon([(400, 1), (230, .6)]) + f'<path d="M230,250 L520,250 Q580,250 580,200 Q580,150 520,150 L330,150" fill="none" stroke="{INK}" stroke-width="5" marker-end="url(#a)"/>' + T(400, 80, 'the rising point turns round', 't'))
put(SM, 'term.5', horizon([(400, 1)]) + T(400, 80, 'east: day and night equal', 't') + circ(670, 150, 62, '#fff') + f'<path d="M670,150 L670,88 A62,62 0 0 1 670,212Z" fill="{YEL}"/><path d="M670,150 L670,212 A62,62 0 0 1 670,88Z" fill="#4b5278"/><circle cx="670" cy="150" r="62" fill="none" stroke="{INK}" stroke-width="4"/>' + T(670, 245, '12 h day, 12 h night', 's'))
put(SM, 'term.6', horizon([(480, .3), (400, .6), (320, 1)]) + cart(500, 240, 300, 240, INK, 6) + T(400, 80, 'the rising point moves north', 't') + T(400, 290, 'day after day', 's').replace('y="290"', 'y="205"'))
put(SM, 'term.7', horizon([(320, .3), (400, .6), (480, 1)]) + cart(300, 240, 500, 240, INK, 6) + T(400, 80, 'the rising point moves south', 't') + T(400, 205, 'day after day', 's'))

# term.8 29 February
b = rect(70, 70, 660, 460, '#fff', 14) + f'<rect class="o" x="70" y="70" width="660" height="80" rx="14" fill="{RED}"/>' + T(400, 125, 'February', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#a33a22"')
for i in range(29):
    x = 90 + (i % 7) * 90; y = 175 + (i // 7) * 68; gold = i == 28
    b += rect(x, y, 80, 58, '#f6c744' if gold else '#fff', 6) + T(x + 40, y + 38, str(i + 1), 't')
put(SM, 'term.8', b + T(530, 480, '← the extra day: 29 February', 's').replace('y="480"', 'y="474"') + T(400, 575, 'a leap year has one extra day', 's'))
# term.9 Amavasya diyas
def diya(x, y, s=1):
    return glow(x, y - 30 * s, 26 * s, '#f6c744', 3) + f'<path class="o" d="M{x - 34 * s},{y - 14 * s} Q{x},{y + 22 * s} {x + 34 * s},{y - 14 * s} Z" fill="#c9753a"/>' + f'<path d="M{x},{y - 14 * s} Q{x - 10 * s},{y - 34 * s} {x},{y - 52 * s} Q{x + 10 * s},{y - 34 * s} {x},{y - 14 * s}Z" fill="#f6a21c" stroke="#fff6e0" stroke-width="2"/>'
night(SM, 'term.9', f'<rect x="-10" y="470" width="820" height="40" fill="#3a3040" stroke="#1f2440" stroke-width="4"/><rect x="-10" y="510" width="820" height="100" fill="#2a2330"/>' + ''.join(diya(70 + i * 82, 465) for i in range(9)) + TW(400, 100, 'Amavasya', 't') + TW(400, 140, 'the new Moon night: no Moon in the sky', 's') + TW(400, 575, 'a row of lamps', 's') * 0, 80)
# term.12 tithi ring
b = ''
for d in range(30):
    a = math.radians(d * 12); x, y = 400 + 235 * math.sin(a), 300 - 235 * math.cos(a)
    ph = (1 - math.cos(2 * math.pi * d / 29.5)) / 2
    b += moon(round(x), round(y), 21, ph, 'r' if d < 15 else 'l') + f'<text x="{400 + 190 * math.sin(a):.0f}" y="{300 - 190 * math.cos(a) + 5:.0f}" text-anchor="middle" style="font:700 15px sans-serif;fill:#1f2440">{d + 1}</text>'
put(SM, 'term.12', b + T(400, 305, 'tithi', 't') + T(400, 340, '30 in a month', 's') + H.arc(400, 300, 100, 20, 70))
# term.13 two paksha
b = f'<path d="M400,45 A255,255 0 0 1 400,555" fill="none" stroke="#f6c744" stroke-width="44" opacity=".6"/><path d="M400,555 A255,255 0 0 1 400,45" fill="none" stroke="#4a8fd6" stroke-width="44" opacity=".6"/>'
for i in range(16):
    a = math.radians(i * 22.5); ph = (1 - math.cos(2 * math.pi * i / 16)) / 2
    b += moon(round(400 + 255 * math.sin(a)), round(300 - 255 * math.cos(a)), 26, ph, 'r' if i < 8 else 'l')
put(SM, 'term.13', b + T(400, 280, 'Shukla paksha', 't').replace('x="400"', 'x="470"') * 0 + T(520, 300, 'Shukla paksha', 't', 'middle') + T(280, 300, 'Krishna paksha', 't') + T(520, 335, 'growing: new to full', 's') + T(280, 335, 'shrinking: full to new', 's'))
# term.14 Moon in a nakshatra
b = ''
for k in range(27):
    a = math.radians(k * 360 / 27); x, y = 400 + 230 * math.sin(a), 300 - 215 * math.cos(a)
    b += tinyconst(round(x), round(y), k + 5) if k != 8 else f'<circle cx="{x:.0f}" cy="{y:.0f}" r="30" fill="#6fb8ea" opacity=".25"/>' + tinyconst(round(x), round(y), k + 5)
mx, my = 400 + 230 * math.sin(math.radians(8 * 360 / 27)), 300 - 215 * math.cos(math.radians(8 * 360 / 27))
b += moon(round(mx) - 2, round(my) + 40, 16, .6, 'r') + H.arc(400, 300, 140, 100, 130, True).replace('class="o n"', 'class="o n" style="stroke:#fff6e0"').replace('url(#a)', 'url(#aw)') + '<defs><marker id="aw" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#fff6e0"/></marker></defs>'
night(SM, 'term.14', b + TW(400, 290, 'the Moon in a nakshatra', 't') + TW(400, 330, 'about one a day', 's'), 40)
# term.15 twelve rashis
b = ''
for k in range(12):
    a = math.radians(k * 30); x, y = 400 + 220 * math.sin(a), 300 - 220 * math.cos(a)
    b += poly([(x + 32 * math.sin(i * 1.2566), y - 32 * math.cos(i * 1.2566)) for i in (0, 2, 4, 1, 3)], ('#bcd8ff', '#fff6e0', '#ffd0d0', '#d0ffd8')[k % 4]).replace('class="o"', 'class="o" style="stroke:#fff6e0;stroke-width:3"')
sx, sy = 400 + 150 * math.sin(math.radians(60)), 300 - 150 * math.cos(math.radians(60))
night(SM, 'term.15', b + starball(round(sx), round(sy), 26, YEL, '#fff6e0') + TW(400, 295, 'twelve rashis', 't') + TW(400, 335, 'the Sun in one', 's') + cart(round(sx) - 30, round(sy) + 40, round(sx) - 5, round(sy) + 8, '#fff6e0', 4) * 0, 40)
# term.16 panchang
def page(x, y, rows): 
    b = f'<polygon class="o" points="{x},{y} {x + 280},{y + 14} {x + 280},{y + 430} {x},{y + 416}" fill="#fff9e8" style="stroke-width:3"/>' if rows == 'l' else f'<polygon class="o" points="{x},{y + 14} {x + 280},{y} {x + 280},{y + 416} {x},{y + 430}" fill="#fff9e8" style="stroke-width:3"/>'
    return b
b = page(120, 70, 'l') + page(400, 70, 'r')
for side, x0 in ((0, 140), (1, 420)):
    for r in range(8):
        y = 120 + r * 46 + (6 if side == 0 else 6) + r * (1 if side == 0 else -1)
        n = side * 8 + r + 1
        b += f'<text x="{x0}" y="{y + 16}" style="font:700 22px sans-serif;fill:#1f2440">{n}</text>' + thin(x0 + 40, y + 8, x0 + 150, y + 8, '#c9b17a', 2) + moon(x0 + 220, y + 10, 16, (1 - math.cos(2 * math.pi * (n - 1) / 16)) / 2, 'r' if n <= 8 else 'l')
b += f'<line x1="400" y1="76" x2="400" y2="500" stroke="{INK}" stroke-width="3"/>'
b += thin(680, 470, 760, 520, '#c9a227', 10) + thin(680, 470, 760, 520, INK, 3) * 0 + ''.join(el(70 + dx, 505 + dy, 22, 11, '#f28c28', k * 45) for k, (dx, dy) in enumerate(((0, -20), (14, -14), (20, 0), (14, 14), (0, 20), (-14, 14), (-20, 0), (-14, -14)))) + circ(70, 505, 12, '#e8593b')
put(SM, 'term.16', b + T(400, 575, 'panchang: a yearly almanac of dates and Moon phases', 's') + T(400, 45, 'panchang', 't'))

# term.17 twelve Moon months fall short of the year
b = rect(50, 250, 650, 90, '#fff', 6)
for i in range(12):
    x = 50 + i * 52.5; b += f'<line x1="{x:.0f}" y1="250" x2="{x:.0f}" y2="340" stroke="{INK}" stroke-width="2" opacity=".35"/>' + moon(round(x + 26), 295, 21, (1 - math.cos(2 * math.pi * i / 12)) / 2, 'r' if i < 6 else 'l')
b += f'<rect x="680" y="250" width="20" height="90" fill="{RED}" opacity=".4"/><line x1="700" y1="220" x2="700" y2="370" stroke="{RED}" stroke-width="6"/>'
put(SM, 'term.17', b + T(700, 205, 'year line', 's') + T(340, 190, '12 Moon months', 't') + T(340, 410, 'fall short of the year', 't') + T(690, 400, 'about 11 days short', 's').replace('x="690"', 'x="640"') * 0 + arrow(690, 385, 690, 350) * 0 + T(340, 450, 'a gap of about 11 days', 's'))
# term.18 solar calendar
b = ''.join(f'<path d="M400,300 L{400 + 230 * math.sin(math.radians(k * 30)):.0f},{300 - 230 * math.cos(math.radians(k * 30)):.0f} A230,230 0 0 1 {400 + 230 * math.sin(math.radians(k * 30 + 30)):.0f},{300 - 230 * math.cos(math.radians(k * 30 + 30)):.0f}Z" fill="{c}" stroke="{INK}" stroke-width="3"/>'
    for k, c in enumerate(('#f4a6b8', '#f6c744', '#e8903b', '#e8593b', '#a9794a', '#7ab648', '#4aa3df', '#8f8f98', '#c78bd9', '#2d6fb5', '#5fae4a', '#f28c28')))
put(SM, 'term.18', b + starball(400, 300, 60, YEL, INK) + T(400, 580, 'solar calendar: twelve months follow the Sun', 's') + T(400, 40, 'solar calendar', 't'))
# term.19 extra month
b = ''
for r, yy in enumerate((170, 300, 430)):
    n = 13 if r == 2 else 12
    for i in range(n):
        x = 90 + i * 52; gold = r == 2 and i == 12
        b += (circ(x, yy, 22, '#f6c744') if gold else moon(x, yy, 22, (1 - math.cos(2 * math.pi * i / 12)) / 2, 'r' if i < 6 else 'l'))
    b += T(30, yy + 7, f'Y{r + 1}', 's', 'middle').replace('Y', 'Year ') * 0 + T(40, yy - 38, f'year {r + 1}', 's', 'start')
put(SM, 'term.19', b + T(400, 560, 'an extra month', 't') + arrow(630, 528, 740, 470).replace('x1="630"', 'x1="600"') * 0 + arrow(690, 520, 742, 455) * 0)
# term.20 adhika masa
b = ''
for i in range(13):
    x = 55 + i * 55; gold = i == 6
    b += rect(x - 24, 230 if not gold else 205, 48, 70 if not gold else 120, '#f6c744' if gold else '#9fd0ee', 6)
put(SM, 'term.20', b + T(400, 100, 'adhika masa', 't') + T(400, 140, 'the extra month', 's') + arrow(400, 175, 400, 200) * 0 + T(400, 400, 'twelve ordinary months', 's') + T(400, 440, 'and one extra, now and then', 's'))
# term.21 Hijri months slide back
b = ''.join(f'<path d="M400,300 L{400 + 220 * math.sin(math.radians(k * 90)):.0f},{300 - 220 * math.cos(math.radians(k * 90)):.0f} A220,220 0 0 1 {400 + 220 * math.sin(math.radians(k * 90 + 90)):.0f},{300 - 220 * math.cos(math.radians(k * 90 + 90)):.0f}Z" fill="{c}" stroke="{INK}" stroke-width="3"/>' for k, c in enumerate(('#bfe3f5', '#cfe8a8', '#f6d98a', '#f1b88a')))
b += T(500, 200, 'spring', 's') + T(500, 420, 'summer', 's') + T(300, 420, 'autumn', 's') + T(300, 200, 'winter', 's')
for ang in (30, -30 + 0, -90):
    x, y = 400 + 170 * math.sin(math.radians(ang)), 300 - 170 * math.cos(math.radians(ang)); b += f'<path d="M{x:.0f},{y - 24:.0f} A24,24 0 0 1 {x:.0f},{y + 24:.0f} A12,24 0 0 0 {x:.0f},{y - 24:.0f}Z" fill="#fff3c4" stroke="{INK}" stroke-width="4"/>'
b += H.arc(400, 300, 255, 40, -100, True)
put(SM, 'term.21', b + T(400, 40, 'Hijri months slide back', 't') + T(400, 585, 'they arrive a little earlier in the seasons each year', 's'))
# term.23 harbour high and low
def quay(x0, level, boats):
    b = f'<rect x="{x0}" y="90" width="380" height="410" fill="#cfe9f7"/><rect x="{x0}" y="{level}" width="380" height="{500 - level}" fill="#4aa3df"/>'
    steps = ''.join(f'<rect class="o" x="{x0 + 250 + i * 32}" y="{250 + i * 36}" width="{130 - i * 32}" height="36" fill="#b9b0a0" style="stroke-width:3"/>' for i in range(4))
    b += f'<rect class="o" x="{x0 + 250}" y="250" width="130" height="250" fill="#b9b0a0" style="stroke-width:3"/>'
    b = b.replace(f'<rect class="o" x="{x0 + 250}" y="250" width="130" height="250" fill="#b9b0a0" style="stroke-width:3"/>', f'<polygon class="o" points="{x0 + 250},250 {x0 + 380},250 {x0 + 380},500 {x0 + 250},500" fill="#b9b0a0" style="stroke-width:3"/>')
    b += ''.join(thin(x0 + 250, 250 + i * 40, x0 + 380, 250 + i * 40, '#8a8274', 2) for i in range(1, 6))
    b += f'<rect x="{x0 + 250}" y="{level}" width="130" height="{500 - level}" fill="#4aa3df" opacity=".55"/>'
    for bx in boats: b += boatshape(x0 + bx, level + 10)
    return b + f'<line x1="{x0 + 250}" y1="{level}" x2="{x0}" y2="{level}" stroke="#2d7fb8" stroke-width="3"/>'
put(SM, 'term.23', quay(10, 330, (90,)) + quay(410, 440, (90,)) + rect(10, 90, 380, 410, 'none', 0) + T(200, 545, 'high tide', 't') + T(600, 545, 'low tide', 't'))
# term.24 spring tide, low water
b = '<rect width="800" height="600" fill="#cfe9f7"/><rect y="0" width="800" height="120" fill="#4aa3df"/><rect y="120" width="800" height="260" fill="#cdb78c"/><rect y="380" width="800" height="220" fill="#e8cf8f"/>'
b += f'<line x1="0" y1="380" x2="800" y2="380" stroke="{INK}" stroke-width="4" stroke-dasharray="14 10"/>' + f'<line x1="0" y1="120" x2="800" y2="120" stroke="#2d7fb8" stroke-width="4"/>'
for x, y in ((250, 220), (420, 270), (590, 215), (700, 300)): b += boatshape(x, y + 30)
b += cart(60, 135, 60, 368, INK, 5) + cart(60, 368, 60, 135, INK, 5)
put(SM, 'term.24', b + T(78, 255, 'very large', 's', 'start') + T(78, 282, 'gap', 's', 'start') + T(150, 260, 'a very large gap', 's', 'start') * 0 + T(100, 260, 'a very large gap', 's', 'start') * 0 + T(400, 90, 'sea, far out', 't') + T(400, 440, 'high-tide mark', 't') + T(95, 250, 'gap', 's', 'start') * 0 + T(80, 265, 'gap', 's', 'start') * 0 + T(400, 340, 'boats resting on wet sand', 's') * 0 + T(400, 560, 'spring tide, low water: a very large gap', 't'))
# term.25 gravity between Earth and Moon
night(SM, 'term.25', circ(180, 300, 120, '#4a8fd6') + el(150, 260, 40, 26, '#6fb86a', -20) + el(210, 340, 34, 20, '#6fb86a', 20) + moon(650, 300, 60, 1, 'r') + cart(320, 280, 480, 280, YEL, 9) + cart(560, 330, 400, 330, '#fff6e0', 9)
    + TW(180, 470, 'Earth', 't') + TW(650, 400, 'Moon', 't') + TW(400, 245, 'Earth pulls the Moon', 's') + TW(480, 380, 'the Moon pulls the Earth', 's') + TW(400, 560, 'gravity: the pull between two things', 't'), 50)
# term.26 tilted Earth axis
b = circ(400, 310, 170, '#4a8fd6') + el(350, 260, 56, 36, '#6fb86a', -20) + el(460, 370, 50, 30, '#6fb86a', 25)
b = f'<g transform="rotate(23.5 400 310)">' + dashed([(400, 40), (400, 580)], INK, 5) + circ(400, 310, 170, '#4a8fd6') + el(350, 260, 56, 36, '#6fb86a', -20) + el(460, 370, 50, 30, '#6fb86a', 25) + f'<ellipse cx="400" cy="310" rx="170" ry="30" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' + f'<path d="M280,250 A150,50 0 0 1 520,250" fill="none" stroke="{INK}" stroke-width="5" marker-end="url(#a)"/></g>'
put(SM, 'term.26', b + T(520, 70, 'north pole', 's', 'start') + T(280, 575, 'south pole', 's', 'end') + T(630, 330, 'axis: leans to one side', 't', 'start').replace('x="630"', 'x="590"').replace('y="330"', 'y="200"') * 0 + T(630, 280, 'axis', 't', 'start') + T(630, 315, 'leans 23½°', 's', 'start'))

# term.27 wobbling top with the sky circle
def wobbling_top():
    b = f'<ellipse cx="300" cy="170" rx="130" ry="36" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="7 8"/>' + dashed([(300, 500), (342, 172)], '#f6c744', 4)
    top = f'<g transform="translate(300 500) rotate(7)">' + poly([(-80, -140), (80, -140), (0, 0)], '#e8593b').replace('class="o"', 'class="o" style="stroke:#fff6e0"') + f'<ellipse class="o" cx="0" cy="-140" rx="80" ry="19" fill="#f28c28" style="stroke:#fff6e0"/><rect class="o" x="-6" y="-205" width="12" height="70" fill="#c9ced8" style="stroke:#fff6e0"/></g>'
    return b + top + circ(342, 168, 9, YEL)
b = wobbling_top() + circ(630, 300, 130, '#0b0f2b').replace('class="o"', 'class="o" style="stroke:#fff6e0"') + f'<circle cx="630" cy="290" r="62" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="5 8"/>' + starball(630, 228, 9, YEL, '#fff6e0')
rr = random.Random(27); b += ''.join(dot(round(630 + rr.uniform(-100, 100)), round(300 + rr.uniform(-100, 100)), 2, '#fff6e0') for _ in range(26) if True)
night(SM, 'term.27', b + TW(300, 570, 'precession: a slow wobble', 't') + TW(630, 480, 'the sky\'s pole', 's') + TW(630, 510, 'draws a circle', 's'), 40)
# term.29 shadows
def stick_panel(x0, sx, sy, shadow_len, label):
    b = f'<rect x="{x0}" y="90" width="380" height="400" fill="#cfe9f7"/><rect class="o" x="{x0}" y="400" width="380" height="100" fill="#d9c27a" style="stroke-width:3"/>'
    b += f'<polygon points="{x0 + 190},400 {x0 + 190 + shadow_len},400 {x0 + 190 + shadow_len},418 {x0 + 190},418" fill="#4a3a22" opacity=".85"/>'
    b += f'<line x1="{x0 + 190}" y1="400" x2="{x0 + 190}" y2="260" stroke="#7a5230" stroke-width="12" stroke-linecap="round"/>'
    b += glow(sx, sy, 34, YEL, 2) + circ(sx, sy, 34, YEL)
    return b + T(x0 + 190, 545, label, 't')
put(SM, 'term.29', stick_panel(10, 60, 250, 170, 'morning') + stick_panel(410, 600, 120, 24, 'noon') + T(190, 135, 'Sun low, long shadow', 's').replace('x="190"', 'x="210"') * 0 + T(400, 52, 'a stick in the ground, twice', 's') * 0)
# term.30 astronomy telescope and Moon
b = moon(560, 170, 110, 1, 'r', '#fff3c4', '#fff3c4') + circ(520, 150, 22, '#e6dca8').replace('class="o"', 'class="o" style="stroke:#a79a62;stroke-width:3"') + circ(600, 200, 16, '#e6dca8').replace('class="o"', 'class="o" style="stroke:#a79a62;stroke-width:3"')
b += thin(300, 400, 240, 580, '#8f8f98', 9) + thin(300, 400, 330, 580, '#8f8f98', 9) + thin(300, 400, 390, 570, '#8f8f98', 9)
b += f'<g transform="translate(290 405) rotate(-40)"><rect class="o" x="-40" y="-10" width="40" height="20" fill="#2b2b33"/><polygon class="o" points="0,-15 0,15 280,38 280,-38" fill="#e8eef4"/><rect class="o" x="276" y="-44" width="24" height="88" fill="#8f8f98"/><ellipse class="o" cx="304" cy="0" rx="11" ry="46" fill="#bfe3f5"/></g>'
night(SM, 'term.30', b + TW(150, 330, 'telescope', 't') + TW(400, 585, 'astronomy: looking, measuring, testing', 's') + TW(560, 320, 'Moon', 't'), 60)
# term.31 birth chart (North Indian style)
b = rect(100, 80, 420, 420, '#fff', 4) + f'<line x1="100" y1="80" x2="520" y2="500" stroke="{INK}" stroke-width="3"/><line x1="520" y1="80" x2="100" y2="500" stroke="{INK}" stroke-width="3"/><polygon points="310,80 520,290 310,500 100,290" fill="none" stroke="{INK}" stroke-width="3"/>'
for x, y, c in ((310, 150, YEL), (200, 190, '#c9ced8'), (410, 190, RED), (310, 300, GREEN), (160, 290, BLUE), (460, 290, ORG), (230, 410, '#c78bd9'), (390, 410, '#8f6a4a')): b += circ(x, y, 14, c)
b += paper(560, 150, 200, 260, 5) + pencil(580, 470, -20, YEL, 150)
put(SM, 'term.31', b + T(310, 550, 'astrology: a chart of symbols', 's') + T(660, 100, 'different from', 's') + T(660, 128, 'astronomy', 's') + T(310, 45, 'birth chart', 't'))
# term.34 planetarium
b = '<path class="o" d="M40,380 A360,300 0 0 1 760,380 Z" fill="#14183a" style="stroke-width:5"/>'
rr = random.Random(34); b += ''.join(dot(round(400 + rr.uniform(-300, 300)), round(rr.uniform(110, 370)), rr.choice((2, 2.5, 3)), '#fff6e0') for _ in range(70) if True)
b = b.replace('<circle', '<circle')
inside = b
b += f'<rect class="o" x="40" y="380" width="720" height="36" fill="#8f6a4a"/>'
for r, y in enumerate((440, 492, 544)):
    for k in range(9 + r): b += f'<rect class="o" x="{70 + k * (660 / (9 + r))}" y="{y}" width="{50 + r * 3}" height="42" rx="12" fill="#e8593b" style="stroke-width:3"/>'
put(SM, 'term.34', b + T(400, 50, 'planetarium: a night sky indoors', 't'))
# term.35 fossil coral
b = f'<path class="o" d="M90,380 Q80,230 230,190 Q420,150 600,220 Q730,280 700,400 Q600,470 380,470 Q160,470 90,380Z" fill="#b9b0a0"/>'
cx, cy = 390, 330
b += circ(cx, cy, 120, '#cfc7b6').replace('class="o"', 'class="o" style="stroke-width:3"')
for r in (30, 60, 90): b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8a8274" stroke-width="3"/>'
for k in range(14): a = k * .4488; b += thin(round(cx + 18 * math.cos(a)), round(cy + 18 * math.sin(a)), round(cx + 118 * math.cos(a)), round(cy + 118 * math.sin(a)), '#8a8274', 3)
b += circ(660, 130, 54, '#fff').replace('fill="#fff"', 'fill="#ffffff" fill-opacity=".35"') + thin(698, 168, 760, 235, INK, 14)
put(SM, 'term.35', b + T(390, 545, 'fossil coral', 't') + T(390, 580, 'thin growth lines in the stone', 's'))
# term.37 water molecule and a drop
b = f'<line x1="260" y1="300" x2="190" y2="410" stroke="{INK}" stroke-width="10"/><line x1="260" y1="300" x2="340" y2="410" stroke="{INK}" stroke-width="10"/>' + circ(260, 300, 56, RED) + circ(190, 410, 34, '#fff') + circ(340, 410, 34, '#fff')
b += f'<path class="o" d="M600,60 C660,200 740,270 740,380 A140,140 0 0 1 460,380 C460,270 540,200 600,60Z" fill="#6fb8ea"/><path d="M520,380 A80,80 0 0 0 580,455" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
put(SM, 'term.37', b + T(260, 490, 'water molecule', 't') + T(260, 525, 'one large ball and two small', 's') + T(600, 560, 'a water drop', 't'))
# term.38 atomic clock
b = rect(130, 120, 540, 360, '#c9ced8', 20) + circ(400, 300, 130, '#fff')
rr = random.Random(38)
for k in range(16):
    a = k * .3927; x, y = 400 + 95 * math.cos(a), 300 + 95 * math.sin(a)
    b += circ(round(x), round(y), 9, '#e8593b') + f'<line x1="{x - 24 * math.sin(a):.0f}" y1="{y + 24 * math.cos(a):.0f}" x2="{x - 14 * math.sin(a):.0f}" y2="{y + 14 * math.cos(a):.0f}" stroke="{INK}" stroke-width="3"/><line x1="{x + 24 * math.sin(a):.0f}" y1="{y - 24 * math.cos(a):.0f}" x2="{x + 14 * math.sin(a):.0f}" y2="{y - 14 * math.cos(a):.0f}" stroke="{INK}" stroke-width="3"/>'
b += thin(400, 300, 400, 230, INK, 6) + thin(400, 300, 450, 320, INK, 5) + dot(400, 300, 8)
put(SM, 'term.38', b + T(400, 545, 'atoms: the tiny vibrations are counted', 't') + T(400, 80, 'a very exact clock', 's'))
# summary: night terrace
b = '<rect width="800" height="380" fill="#1c2250"/><rect y="250" width="800" height="130" fill="#5a3f70" opacity=".6"/><rect y="320" width="800" height="60" fill="#d9774a" opacity=".6"/>'
rr = random.Random(9); b += ''.join(dot(rr.randint(10, 790), rr.randint(10, 230), 2, '#fff6e0') for _ in range(40) if True)
b += f'<g transform="rotate(-30 600 200)"><path d="M600,150 A50,50 0 0 1 600,250 A30,50 0 0 0 600,150Z" fill="#fff3c4" stroke="#fff6e0" stroke-width="3"/></g>'
b += rect(-10, 380, 820, 40, '#b9825a', 0) + rect(-10, 420, 820, 190, '#e4c49a', 0)
for i in range(10): b += diya(40 + i * 82, 378, .7)
b += rect(110, 450, 580, 120, '#9a6a3a', 8) + rect(150, 470, 500, 70, '#fffdf5', 4)
for i in range(10):
    x = 160 + i * 48; b += rect(x, 478, 40, 54, '#fff', 3) + (moon(x + 20, 505, 14, .4, 'r') if i in (1, 4, 6, 8) else '')
put(SM, 'summary', b + T(400, 598, 'a paper strip of squares, with Moon marks', 's'))

# =====================  THE SUN  =====================
def sun_layers(cx=290, cy=300, k=.88, core_glow=False):
    return circ(cx, cy, 250 * k, '#f6c744') + circ(cx, cy, 235 * k, '#f9d46b') + circ(cx, cy, 160 * k, '#f7e19a') + circ(cx, cy, 62 * k, '#f28c28')
put(SU, 'term.0', sun_layers() + arrow(560, 170, 320, 285) + T(570, 160, 'core', 't', 'start') + T(570, 190, 'the small hot centre', 's', 'start') + T(290, 580, 'a Sun cut open', 's'))
# term.1 radiative zone: zigzag
zz = [(400, 300), (430, 270), (415, 235), (455, 222), (445, 188), (485, 180), (470, 150), (510, 140)]
zz = [(290 + (x - 400) * .88, 300 + (y - 300) * .88) for x, y in zz]
put(SU, 'term.1', sun_layers() + f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in zz)}" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round" marker-end="url(#a)"/>'
    + arrow(555, 300, 400, 300) + T(565, 295, 'radiative zone', 't', 'start') + T(565, 325, 'light zigzags out,', 's', 'start') + T(565, 352, 'turning at each step', 's', 'start'))
# term.2 pot of water convection
b = rect(250, 250, 300, 220, '#c9ced8', 14) + f'<rect x="262" y="262" width="276" height="196" rx="8" fill="#9fd0ee"/>' + rect(235, 240, 330, 20, '#9aa0ad', 8)
b += f'<path d="M300,470 Q320,530 345,470 Q360,520 380,470 Q400,540 420,470 Q440,520 460,470 Q480,530 500,470Z" fill="#f28c28" stroke="{INK}" stroke-width="3"/>'
b += cart(400, 430, 400, 300, RED, 8) + f'<path d="M400,285 Q410,270 470,282" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>' * 0
b += f'<path d="M400,300 Q400,275 330,275" fill="none" stroke="{BLUE}" stroke-width="7"/>' * 0
b += f'<path d="M400,305 Q405,278 330,285 Q290,300 290,360" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>' + cart(290, 330, 290, 405, BLUE, 8) + f'<path d="M290,405 Q300,440 370,440" fill="none" stroke="{BLUE}" stroke-width="8" stroke-linecap="round"/>'
b += f'<path d="M400,305 Q405,278 470,285 Q510,300 510,360" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>' + cart(510, 330, 510, 405, BLUE, 8) + f'<path d="M510,405 Q500,440 430,440" fill="none" stroke="{BLUE}" stroke-width="8" stroke-linecap="round"/>'
b += ''.join(circ(x, y, r, '#fff').replace('class="o"', 'class="o" style="stroke-width:2"') for x, y, r in ((340, 300, 7), (460, 300, 6), (400, 400, 6), (370, 350, 5), (430, 360, 7))) + f'<path d="M340,215 q-14,-24 0,-44 M400,215 q-14,-24 0,-44 M460,215 q-14,-24 0,-44" fill="none" stroke="#bfc6d0" stroke-width="7" stroke-linecap="round"/>'
put(SU, 'term.2', b + T(400, 575, 'convection: hot water rises, cooler water sinks', 's') + T(400, 120, 'convection', 't'))
# term.3 convection zone
loops = ''
for k in range(10):
    a = math.radians(k * 36 + 10); r_in, r_out = 154, 202; x1, y1 = 290 + r_in * math.cos(a), 300 + r_in * math.sin(a); x2, y2 = 290 + r_out * math.cos(a), 300 + r_out * math.sin(a)
    loops += cart(round(x1), round(y1), round(x2), round(y2), RED, 6) if k % 2 == 0 else cart(round(x2), round(y2), round(x1), round(y1), BLUE, 6)
put(SU, 'term.3', sun_layers() + loops + arrow(555, 210, 440, 215) + T(565, 205, 'convection zone', 't', 'start') + T(565, 235, 'gas rises and sinks', 's', 'start') + T(565, 380, 'smooth glow inside,', 's', 'start') + T(565, 408, 'boiling gas outside', 's', 'start'))
# term.4 photosphere grains
rr = random.Random(4); b = '<rect width="800" height="600" fill="#e8883a"/>'
for _ in range(320):
    x, y = rr.randint(-10, 810), rr.randint(-10, 610); r = rr.randint(18, 34); b += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8:.0f}" fill="{rr.choice(("#f6c744", "#f9d46b", "#f2a63a", "#f6b73c"))}" stroke="#c8602a" stroke-width="2.5" transform="rotate({rr.randint(0, 180)} {x} {y})"/>'
b += rect(570, 40, 200, 200, '#fff6e0', 12) + circ(670, 140, 70, '#f6c744') + f'<rect x="652" y="122" width="36" height="36" fill="none" stroke="{RED}" stroke-width="4"/>'
put(SU, 'term.4', b + T(670, 270, 'the whole Sun', 's').replace('class="s"', 'class="s"') + T(400, 570, 'photosphere: a grainy skin', 't') + T(150, 80, 'each grain is about', 's') * 0)
# term.5 granules with arrows
b = '<rect width="800" height="600" fill="#b8502a"/>'
cells = [(140, 150), (330, 130), (520, 160), (690, 140), (240, 300), (430, 290), (610, 310), (130, 450), (330, 460), (530, 450), (700, 460)]
for x, y in cells: b += f'<ellipse cx="{x}" cy="{y}" rx="82" ry="66" fill="#f9d46b" stroke="#e8883a" stroke-width="5"/>' + cart(x, y + 24, x, y - 24, '#fff6e0', 5)
for x, y in ((235, 215), (425, 210), (610, 230), (335, 380), (530, 380), (190, 380), (690, 385)): b += cart(x, y - 18, x, y + 22, '#3a1a10', 5)
put(SU, 'term.5', b + T(400, 570, 'granules: bright bubbles rise, dark lanes sink', 't').replace('class="t"', 'class="t" style="font-size:24px"'))
# term.6 total eclipse, chromosphere
b = glow(400, 300, 175, '#fff6e0', 4) + f'<circle cx="400" cy="300" r="178" fill="none" stroke="#f08098" stroke-width="12"/>' + circ(400, 300, 168, '#05050c').replace('class="o"', 'class="o" style="stroke:#05050c"')
night(SU, 'term.6', b + TW(40, 130, 'chromosphere', 't', 'start') + cart(150, 150, 235, 215, '#f08098', 5) + TW(400, 570, 'a thin pink-red rim around the black Moon', 's') + TW(400, 60, 'total eclipse', 't'), 90)
# term.8 plasma
b = glow(300, 300, 150, '#f28bb0', 3) + circ(300, 300, 150, '#f6a0c0')
rr = random.Random(8)
for _ in range(14):
    x, y = 300 + rr.uniform(-110, 110), 300 + rr.uniform(-110, 110)
    if (x - 300) ** 2 + (y - 300) ** 2 < 120 ** 2: b += f'<text x="{x:.0f}" y="{y + 9:.0f}" text-anchor="middle" style="font:900 28px sans-serif;fill:{"#d9402b" if _ % 2 else "#2d6fb5"}">{"+" if _ % 2 else "−"}</text>'
b += cart(250, 330, 300, 380, INK, 4) + cart(340, 250, 385, 205, INK, 4)
b += f'<path class="o" d="M620,130 L620,300 A70,70 0 0 0 760,300 L760,130 L720,130 L720,300 A10,10 0 0 1 660,300 L660,130Z" fill="#e8593b"/><rect class="o" x="620" y="110" width="40" height="30" fill="#c9ced8"/><rect class="o" x="720" y="110" width="40" height="30" fill="#c9ced8"/>'
b += f'<path d="M455,300 Q540,300 600,380 T690,520" fill="none" stroke="#f28bb0" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 12"/>'
put(SU, 'term.8', b.replace('transform="rotate(0)"', '') + T(300, 520, 'plasma', 't') + T(300, 555, 'gas split into + and − pieces', 's') + T(690, 560, 'a magnet bends the stream', 's').replace('x="690"', 'x="600"'))

# term.11 solar cycle graph
b = f'<path d="M110,90 L110,470 L740,470" fill="none" stroke="{INK}" stroke-width="5"/>'
peaks = [(160, 330), (270, 140), (380, 250), (490, 120), (600, 200), (700, 160)]
pts = [(120, 465)]
xs = [(160, 440), (215, 220), (270, 130), (325, 330), (380, 350), (435, 240), (490, 120), (545, 330), (600, 250), (655, 330), (710, 170)]
pts = [(120, 450)] + [(x, y) for x, y in xs]
b += f'<path d="M{" L".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{ORG}" stroke-width="7" stroke-linejoin="round"/>'.replace('M', 'M', 1) if False else ''
d = 'M120,440 ' + ' '.join(f'Q{(x0 + x1) // 2},{ya} {x1},{yb}' for (x0, ya), (x1, yb) in zip([(120, 440)] + [(x, y) for x, y in ((205, 450), (270, 100), (330, 420), (380, 330), (490, 90), (545, 420), (600, 350), (700, 130))][:-1], [(215, 200), (330, 370), (440, 400), (545, 380), (650, 400), (735, 160)]))
d = 'M120,440 C170,440 200,140 260,130 S330,430 390,430 S440,150 500,120 S560,430 610,430 S660,200 720,170'
b += f'<path d="{d}" fill="none" stroke="{ORG}" stroke-width="8" stroke-linecap="round"/>'
for x, lab in ((260, ''), (500, '')): b += dashed([(x, 130 if x == 260 else 120), (x, 470)], GREY, 3)
b += cart(262, 80, 498, 80, INK, 5) + cart(498, 80, 262, 80, INK, 5)
put(SU, 'term.11', b + T(380, 55, 'about 11 years between peaks', 't') + T(425, 520, 'years', 't') + f'<text class="s" transform="translate(65 280) rotate(-90)" text-anchor="middle">sunspots</text>' + T(425, 570, 'the solar cycle: a rise and fall that repeats', 's'))
# term.14 solar wind past the Earth
night(SU, 'term.14', glow(-30, 300, 120, YEL) + circ(-30, 300, 120, YEL) + wind(600, 300, (50, 105, 165, 225), 120).replace('M130', 'M130') + circ(600, 300, 34, '#4a8fd6') + el(592, 292, 12, 8, '#6fb86a') + TW(640, 60, 'solar wind', 't') + TW(600, 365, 'Earth', 's') + TW(400, 585, 'a stream of charged particles from the Sun', 's'), 50)
# term.16 space weather
b = glow(-30, 160, 110, YEL, 3) + circ(-30, 160, 110, YEL)
b += circ(560, 760, 400, '#4a8fd6') + f'<path d="M160,600 Q560,300 960,600" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="5 9"/>'
for k, r in enumerate((90, 150, 210)): b += f'<path d="M{120 + r * .62:.0f},{160 - r * .78:.0f} A{r},{r} 0 0 1 {120 + r * .62:.0f},{160 + r * .78:.0f}" fill="none" stroke="#f28c28" stroke-width="{14 - k * 3}" stroke-linecap="round" opacity="{.9 - k * .2}"/>' if False else ''
for k, r in enumerate((120, 190, 260)): b += f'<path d="M{150 + r * math.cos(-.9):.0f},{160 + r * math.sin(-.9):.0f} A{r},{r} 0 0 1 {150 + r * math.cos(.9):.0f},{160 + r * math.sin(.9):.0f}" fill="none" stroke="#f28c28" stroke-width="{16 - k * 4}" stroke-linecap="round" opacity="{.95 - k * .2}"/>'
sat = rect(470, 215, 36, 22, '#c9ced8', 3) + rect(420, 220, 40, 12, '#4a8fd6', 2) + rect(516, 220, 40, 12, '#4a8fd6', 2)
pylon = thin(690, 440, 690, 395, '#c9ced8', 6) + thin(670, 415, 710, 415, '#c9ced8', 5) + thin(560, 440, 690, 415, '#fff6e0', 2) + f'<polygon points="700,380 690,404 701,404 692,430 716,396 704,396 712,380" fill="{YEL}" stroke="#fff6e0" stroke-width="2"/>'
night(SU, 'term.16', b + sat + pylon + TW(520, 195, 'satellite', 's') + TW(560, 470, 'power line', 's', 'start') * 0 + TW(740, 360, 'spark on a', 's', 'end') * 0 + TW(120, 60, 'a burst of gas from the Sun', 't', 'start') + TW(400, 585, 'space weather can disturb satellites and power lines', 's'), 50)
# term.17 prism spectrum evenly spaced
cols = ['#e8352b', '#f28c28', '#f2e033', '#3fb44a', '#2aa0d8', '#3a3ac8', '#8b1d9c']
b = f'<polygon class="o" points="185,360 315,360 250,160" fill="#dff1f8"/>' + f'<line x1="20" y1="290" x2="212" y2="290" stroke="#fff" stroke-width="12" stroke-linecap="round"/>' + f'<rect class="o" x="680" y="100" width="70" height="420" fill="#fffdf5"/>'
for i, c in enumerate(cols): b += f'<line x1="292" y1="285" x2="680" y2="{135 + i * 58}" stroke="{c}" stroke-width="12" stroke-linecap="round" opacity=".95"/>' + f'<rect x="681" y="{108 + i * 58}" width="68" height="58" fill="{c}"/>'
put(SU, 'term.17', b + T(100, 330, 'white sunlight', 's') + T(250, 410, 'prism', 's') + T(715, 560, 'screen', 's') + T(400, 560, 'spectrum: red to violet', 't').replace('x="400"', 'x="360"'))
# term.18 spectral lines with atoms
band = ''.join(f'<rect x="{60 + i * 98}" y="160" width="99" height="190" fill="{c}"/>' for i, c in enumerate(cols))
xs = (110, 190, 260, 330, 400, 470, 530, 610, 680)
dark = ''.join(f'<rect x="{x}" y="160" width="{w}" height="190" fill="{INK}"/>' for x, w in zip(xs, (4, 8, 3, 6, 10, 4, 7, 3, 5)))
def atom_icon(x, y, c): return circ(x, y, 12, c) + f'<ellipse cx="{x}" cy="{y}" rx="30" ry="12" fill="none" stroke="{INK}" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="30" ry="12" fill="none" stroke="{INK}" stroke-width="3" transform="rotate(60 {x} {y})"/>'
put(SU, 'term.18', band + dark + f'<rect class="o n" x="60" y="160" width="686" height="190"/>' + atom_icon(262, 450, RED) + atom_icon(402, 450, BLUE) + atom_icon(612, 450, GREEN)
    + thin(262, 420, 262, 355, INK, 3) + thin(402, 420, 402, 355, INK, 3) + thin(612, 420, 612, 355, INK, 3) + T(400, 110, 'spectral lines', 't') + T(400, 540, 'each kind of atom leaves its own dark lines', 's'))
# roots.0 glowing fog and solar wind
b = f'<path class="o" d="M110,230 L130,480 Q135,520 175,520 L245,520 Q285,520 290,480 L310,230 Z" fill="#f4f1ea"/>' + glow(200, 230, 90, '#fff6e0', 3) + el(200, 230, 100, 30, '#fffdf5') + el(200, 255, 70, 20, '#f2efe4', 0)
b = f'<path d="M130,160 Q200,60 270,160" fill="#fff6e0" opacity="0"/>' + glow(200, 260, 110, '#fff3c4', 3) + b + f'<path d="M110,230 L310,230" stroke="{INK}" stroke-width="4"/>' + rect(130, 535, 140, 24, '#ffd96b', 6)
b += glow(560, 120, 40, YEL, 3) + circ(560, 120, 40, YEL).replace('cx="560"', 'cx="560"')
b = b.replace(circ(560, 120, 40, YEL), '') + starball(520, 120, 46, YEL, INK) + circ(720, 400, 24, '#4a8fd6')
for dy, dx in ((-30, 0), (0, 15), (30, 0), (60, 20), (90, 10)): b += f'<path d="M{566},{120 + dy} Q640,{150 + dy * 1.5} 700,{360 + dy * .4}" fill="none" stroke="#f6c744" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round"/>'
put(SU, 'roots.0', b + T(200, 590, 'glowing fog', 't').replace('y="590"', 'y="585"') + T(620, 500, 'solar wind', 't') + T(720, 450, 'Earth', 's').replace('y="450"', 'y="445"') * 0)
# story.3 Kodaikanal
b = '<rect width="800" height="600" fill="#d9dfe3"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f4f6f7" opacity=".8"/>' for x, y, rx, ry in ((120, 420, 160, 40), (620, 400, 200, 45), (380, 540, 300, 40), (250, 330, 130, 28)))
b = '<rect width="800" height="600" fill="#d9dfe3"/>' + f'<path class="o" d="M-10,600 L-10,420 Q150,330 330,380 Q480,300 640,350 Q760,330 810,380 L810,600Z" fill="#6b8a74"/>'
for x, y, s_ in ((60, 430, 1), (130, 450, .8), (230, 410, 1.1), (680, 380, 1.2), (740, 400, .9), (610, 410, .8)):
    b += f'<rect x="{x - 4 * s_}" y="{y + 30 * s_}" width="{8 * s_}" height="{20 * s_}" fill="#5a3f2a"/>' + ''.join(poly([(x - (30 - k * 7) * s_, y + (30 - k * 22) * s_ + 0), (x + (30 - k * 7) * s_, y + (30 - k * 22) * s_), (x, y - (22 + k * 22) * s_ + 0)], '#2f5a3a').replace('class="o"', 'class="o" style="stroke-width:2.5"') for k in range(0, 2))
b += rect(390, 270, 90, 70, '#fff', 4) + f'<path class="o" d="M385,272 A50,50 0 0 1 485,272Z" fill="#f4f6f7"/>' + rect(420, 210, 30, 18, '#c9ced8', 4) * 0 + rect(405, 300, 20, 40, '#8f8f98', 3) + rect(440, 300, 20, 40, '#8f8f98', 3) * 0 + f'<line x1="435" y1="222" x2="445" y2="200" stroke="{INK}" stroke-width="5"/>'
b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f4f6f7" opacity=".82"/>' for x, y, rx, ry in ((120, 470, 180, 36), (620, 450, 220, 40), (380, 400, 160, 22), (250, 540, 280, 40), (700, 540, 200, 40)))
put(SU, 'story.3', b + T(435, 140, 'Kodaikanal Solar Observatory', 't') + arrow(435, 150, 435, 195))

# ---- main
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

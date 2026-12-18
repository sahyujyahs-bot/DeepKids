"""Code-drawn core-idea (expl) pictures for Science L5 units: chemistry, classification, day and night, ecology, motion, plants, seeds.
python3 app/build/drawings_py/l45_h252b.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, g, arrow, curve, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, dashed, T, title,
                    sc, pol, sine, wl, drop, clock)

out = {}
DG, WHITE, PURPLE, NIGHT = '#3f7f34', '#ffffff', '#8e5bb5', '#1f2a55'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def hill(x0, x1, top, base): return f'M{x0},{base} C{x0+(x1-x0)*.3},{base} {x0+(x1-x0)*.35},{top} {(x0+x1)/2},{top} S{x0+(x1-x0)*.7},{base} {x1},{base}'
def mol(x, y, a='#e8593b', b='#4aa3df', r=18, rot=0): return g(circ(-r * .8, 0, r, a) + circ(r * .8, 0, r, b), x, y, 1, rot)
def tree(x, y, s=1, f=GREEN): return g(rect(-9, -70, 18, 70, BROWN, 3) + circ(0, -100, 52, f) + circ(-30, -75, 32, f) + circ(30, -75, 32, f), x, y, s)

# ---- reaction-energy
U = 'sci.chemistry.reaction-energy.L5'
wheel = ''.join(thin(0, 0, 90 * math.cos(math.radians(a)), 90 * math.sin(math.radians(a)), INK, 5) + rect(90 * math.cos(math.radians(a)) - 14, 90 * math.sin(math.radians(a)) - 10, 28, 20, '#c98b4a', 4) for a in range(0, 360, 45))
put(U, 'expl.19', title('A big fall of energy lifts a small load')
    + rect(40, 130, 150, 34, BLUE) + path('M70,164 C60,230 110,270 110,310 L170,310 C170,270 190,230 160,164Z', BLUE)
    + T(115, 112, 'ATP and water', 's') + g(circ(0, 0, 100, '#fff2d0') + wheel + circ(0, 0, 14, '#c98b4a'), 270, 340, 1)
    + rect(40, 440, 520, 80, SKY, 6) + wl(sine(50, 460, 500, 6, 70), BLUE, 4)
    + thin(360, 340, 520, 250, INK, 4) + thin(520, 250, 520, 380, INK, 4) + rect(495, 380, 50, 36, '#c98b4a', 4) + rect(500, 412, 40, 26, GREEN, 4)
    + T(670, 330, 'building a', 's') + T(670, 358, 'protein', 's') + T(400, 575, 'Energy released in one place builds in another', 's'))

# ---- reaction-speed
U = 'sci.chemistry.reaction-speed.L5'
put(U, 'expl.1', title('Three meetings of molecules')
    + mol(85, 250, RED, BLUE, 20) + mol(185, 250, BLUE, RED, 20) + arrow(40, 320, 80, 320) + arrow(230, 320, 190, 320)
    + T(135, 400, 'Too gentle', 's') + T(135, 430, 'they bounce', 's')
    + mol(335, 250, RED, BLUE, 20) + mol(435, 250, BLUE, RED, 20) + arrow(290, 320, 350, 320) + arrow(480, 320, 420, 320)
    + T(385, 400, 'Hard, wrong ends', 's') + T(385, 430, 'they bounce', 's')
    + mol(585, 250, BLUE, RED, 20) + mol(685, 250, RED, BLUE, 20) + arrow(540, 320, 600, 320) + arrow(730, 320, 670, 320)
    + T(635, 400, 'Hard, right ends', 's') + T(635, 430, 'they change', 's')
    + '<ellipse cx="635" cy="250" rx="34" ry="30" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="6 6"/>')
hl = path(hill(70, 730, 170, 440), '#ffe9a8')
put(U, 'expl.4', title('The way over the hill') + hl + rect(60, 440, 680, 8, INK, 2)
    + mol(150, 360, RED, BLUE, 18) + mol(210, 410, RED, BLUE, 18, 0)
    + g(circ(-14, 0, 18, RED) + circ(14, 0, 18, BLUE), 400, 210, 1) + circ(400, 210, 52, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 6"')
    + mol(590, 400, RED, RED, 17) + mol(660, 410, BLUE, BLUE, 17)
    + T(150, 500, 'Start', 's') + T(400, 120, 'Top: loose cluster', 's') + T(650, 500, 'End: new molecules', 's') + T(40, 300, 'energy', 's', 'start').replace('x="40"', 'x="30"'))
def enz(x, y, pocket=True, s=1):
    d = 'M-90,40 C-110,-40 -60,-90 0,-80 C60,-90 110,-40 90,40 C70,80 30,80 20,40 L-20,40 C-30,80 -70,80 -90,40Z' if pocket else 'M-90,40 C-110,-40 -60,-90 0,-80 C60,-90 110,-40 90,40 C70,80 40,70 10,40 L-10,40 C-40,70 -70,80 -90,40Z'
    return g(path(d, '#9bd3a0'), x, y, s)
put(U, 'expl.7', title('An enzyme at work')
    + enz(110, 280, True, .8) + mol(90, 120, ORG, ORG, 16, 0) + arrow(100, 160, 105, 225)
    + enz(300, 280, False, .8) + g(circ(0, 0, 18, ORG) + circ(30, 0, 18, ORG), 285, 255)
    + enz(490, 280, True, .8) + g(circ(-20, 0, 16, ORG), 430, 110, 1) + g(circ(20, 0, 16, YEL), 560, 110, 1) + arrow(440, 140, 450, 215) + arrow(550, 140, 535, 215)
    + T(110, 410, 'Substrate enters', 's') + T(300, 410, 'Enzyme grips', 's') + T(490, 410, 'Pieces leave', 's') + T(300, 500, 'The enzyme is unchanged and ready again', 's')
    + arrow(190, 280, 215, 280) + arrow(380, 280, 405, 280))
put(U, 'expl.16', title('Over the hill, or through it')
    + path(hill(70, 730, 190, 470), '#ffe9a8') + rect(60, 470, 680, 8, INK, 2)
    + curve('M120 440 C220 420 270 220 400 150 C520 220 600 380 660 400').replace('marker-end="url(#a)"', 'marker-end="url(#a)"')
    + f'<path d="M150 400 C300 395 500 395 650 400" fill="none" stroke="{PURPLE}" stroke-width="5" stroke-dasharray="9 8" marker-end="url(#a)"/>'
    + circ(110, 400, 14, YEL) + T(400, 120, 'Over the top: a lot of energy', 's') + T(400, 445, 'Tunnelling: straight through', 's') + T(400, 530, 'Very light particles can slip through a hill', 's'))
steps = ['1 second', '1 millisecond', '1 microsecond', '1 nanosecond', '1 picosecond', '1 femtosecond', '1 attosecond']
b = title('Smaller and smaller steps of time')
for i, s_ in enumerate(steps):
    b += rect(60 + i * 40, 100 + i * 62, 360, 54, ['#cfe8ff', '#bfe3f5', '#a9d6ee', '#93c9e6', '#7dbcdd', '#f6c744', '#f28c28'][i], 6) + T(210 + i * 40, 135 + i * 62, s_, 's')
b += circ(650, 470, 60, '#fff2d0') + circ(650, 470, 14, RED) + el(720, 405, 26, 10, '#4aa3df', -30) + T(650, 560, 'electron: a blur', 's')
put(U, 'expl.15', b)

# ---- classification trees
U = 'sci.classification.keys-and-kingdoms.L5'
def branch(x1, y1, x2, y2, col=BROWN, w=7): return thin(x1, y1, x2, y2, col, w)
put(U, 'expl.5', title('Many branches, and a bag called protists') + sc(
    path('M400,520 L400,400', 'none', 12, BROWN) + branch(400, 400, 160, 230) + branch(400, 400, 400, 200)
    + branch(160, 230, 90, 130) + branch(160, 230, 240, 130) + branch(400, 200, 340, 120) + branch(400, 200, 470, 120) + branch(400, 400, 640, 230) + branch(640, 230, 640, 146)
    + g(circ(0, 0, 46, '#f4a6b8'), 90, 115, 1) + g(circ(0, 0, 46, '#d9b38c'), 240, 115, 1) + g(circ(0, 0, 46, GREEN), 640, 100, 1)
    + T(90, 123, 'Animals', 's') + T(240, 123, 'Fungi', 's') + T(640, 108, 'Plants', 's')
    + circ(340, 100, 16, '#8fd1c4') + circ(470, 100, 16, '#c8a0d8') + circ(400, 170, 14, '#c0e08a')
    + path('M300,180 Q310,60 400,50 Q540,50 520,160 Q480,215 400,215 Q330,230 300,180Z', 'none').replace('fill="none"', 'fill="none" stroke-dasharray="9 7"')
    + T(400, 290, 'Protists: all the rest', 's') + '', 40, 95, .9) + T(400, 570, 'Protists are not one family, just everything left over', 's'))
def tri(x, y, trunks, us=False):
    b = path(f'M{x},520 L{x},430', 'none', 12, BROWN)
    xs = [x - 110, x, x + 110][:trunks] if trunks == 3 else [x - 70, x + 70]
    for k, tx in enumerate(xs):
        b += branch(x, 430, tx, 280, BROWN, 8)
    return b, xs
b1, xs1 = tri(200, 0, 3); b2, xs2 = tri(600, 0, 2)
put(U, 'expl.8', title('Counting trunks: three, or two?') + b1 + b2
    + ''.join(circ(t, 260, 30, c) for t, c in zip(xs1, ['#c8a0d8', '#8fd1c4', '#f4a6b8']))
    + circ(xs2[0], 260, 30, '#8fd1c4') + circ(xs2[1], 260, 30, '#f4a6b8') + branch(648, 330, 705, 275, BROWN, 6) + circ(722, 258, 22, YEL)
    + T(xs1[0], 190, 'Bacteria', 's').replace('y="190"', 'y="215"') + T(xs1[1], 215, 'Archaea', 's') + T(xs1[2], 215, 'Eukaryotes', 's')
    + T(xs2[0], 215, 'Bacteria', 's') + T(xs2[1], 215, 'Archaea', 's') + T(745, 205, 'us', 't')
    + T(200, 565, 'Old view', 's') + T(600, 565, 'Newer view: we grew out of Archaea', 's'))
put(U, 'expl.10', title('One tree, three ways to cut it')
    + ''.join(rect(30 + i * 262, 110, 245, 400, '#fff', 12) + path(f'M{152+i*262},480 L{152+i*262},400', 'none', 10, BROWN) for i in range(3))
    + ''.join(branch(152 + i * 262, 400, 152 + i * 262 + d, 250, BROWN, 6) for i in range(3) for d in (-80, 0, 80))
    + ''.join(circ(152 + i * 262 + d, 235, 22, c) for i, cols in enumerate((['#f4a6b8', '#d9b38c', GREEN], ['#8fd1c4', '#c8a0d8', '#f4a6b8'], ['#f4a6b8', '#d9b38c', GREEN])) for d, c in zip((-80, 0, 80), cols))
    + T(152, 150, 'Five groups', 's') + T(414, 150, 'Three groups', 's') + T(676, 150, 'Seven groups', 's')
    + ''.join(f'<ellipse cx="{152+i*262}" cy="320" rx="112" ry="{ry}" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="3 7" stroke-linecap="round"/>' for i, ry, c in ((0, 130, RED), (1, 130, BLUE), (2, 130, ORG)))
    + T(400, 565, 'Same life, different lines drawn round it', 's'))
def wedge(a0, a1, f, r=340):
    (x0, y0), (x1, y1) = pol(400, 540, r, a0), pol(400, 540, r, a1)
    return f'<path class="o" d="M400,540 L{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}Z" fill="{f}"/>'
put(U, 'expl.12', title('Most of the tree is tiny life')
    + wedge(-55, -10, '#a9d6ee') + wedge(-10, 25, '#cfe8ff') + wedge(25, 55, '#f6e0a8')
    + T(230, 330, 'Bacteria', 't') + T(420, 290, 'Archaea', 't') + T(620, 215, 'Eukaryotes', 's')
    + g(circ(0, 0, 18, '#c94a3a') + rect(-4, 12, 8, 16, '#fff', 2), 590, 280, .9) + g(circ(0, 0, 18, GREEN) + rect(-4, 16, 8, 20, BROWN, 2), 640, 280, .9)
    + g(el(0, 0, 24, 15, '#a8a8b0') + rect(-22, 5, 7, 18, '#a8a8b0', 2) + rect(12, 5, 7, 18, '#a8a8b0', 2), 690, 290, .8)
    + T(400, 580, 'Animals, plants and fungi fill one small corner', 's'))
put(U, 'expl.0', title('Mushroom: nearer the fish than the brinjal')
    + rect(30, 120, 330, 260, '#f4e0b8', 10) + g(circ(0, 0, 40, '#c94a3a') + rect(-8, 30, 16, 30, '#fff', 3), 90, 190, 1) + el(200, 190, 50, 24, BLUE) + poly([(250, 190), (285, 165), (285, 215)], BLUE)
    + g(el(0, 0, 36, 44, '#6b3d8c') + path('M-6,-40 q6,-20 20,-14', 'none', 5, GREEN), 300, 290, .9)
    + path('M580,500 L580,420', 'none', 12, BROWN) + branch(580, 420, 680, 290) + branch(580, 420, 500, 320) + branch(500, 320, 440, 230) + branch(500, 320, 560, 230)
    + circ(440, 215, 22, '#c94a3a') + circ(560, 215, 22, BLUE) + circ(680, 275, 22, '#6b3d8c')
    + T(440, 175, 'mushroom', 's') + T(560, 175, 'fish', 's') + T(690, 235, 'brinjal', 's')
    + T(195, 420, 'At the stall', 's') + T(580, 550, 'Fungi and animals share a twig first', 's'))

# ---- day, night and seasons
def person(x, y, s=1, col='#4aa3df'): return g(circ(0, -78, 14, '#e8c9a0') + rect(-12, -62, 24, 42, col, 8) + rect(-10, -22, 8, 22, INK, 2) + rect(2, -22, 8, 22, INK, 2), x, y, s)
def star5(x, y, r=18, f=YEL):
    pts = [pol(x, y, r if k % 2 == 0 else r * .45, k * 36) for k in range(10)]
    return poly(pts, f)
U = 'sci.day-night-seasons.time-zones.L5'
b = title('How high the Pole Star stands')
for i, (name, ang) in enumerate((('North Pole', 90), ('Srinagar', 34), ('Kanyakumari', 8))):
    cx = 135 + i * 265; gy = 470
    sx, sy = cx + 150 * math.cos(math.radians(ang)) - (0 if ang < 90 else 0), gy - 20 - 230 * math.sin(math.radians(ang))
    b += rect(cx - 125, 110, 250, 440, NIGHT, 14) + rect(cx - 125, gy, 250, 80, '#6b8f4e', 6) + person(cx - 40, gy + 10, .9)
    ox, oy = cx - 40, gy - 60
    ex, ey = (ox, 200) if ang == 90 else (ox + 110 * math.cos(math.radians(ang)), oy - 110 * math.sin(math.radians(ang)))
    b += dashed([(ox, oy), (ex, ey)], '#fff6e0', 3) + star5(ex, ey, 22) + thin(ox, oy, ox + 90, oy, '#fff6e0', 2)
    b += T(cx + 40, gy + 50, f'{ang}°', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a55"') + T(cx, 140, name, 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2a55"')
put(U, 'expl.4', b + T(400, 580, 'The angle equals how far north you are (latitude)', 's'))
U = 'sci.day-night-seasons.seasons.L5'
b = title('Five ways to cut one year')
cols = ['#f6c744', '#7ab648', '#4aa3df', '#f28c28', '#c8a0d8', '#8fd1c4']
for i, (n, lab) in enumerate(((2, 'Two'), (3, 'Three'), (4, 'Four'), (6, 'Six'), (24, 'Twenty-four'))):
    cx, cy, r = 90 + i * 155, 300, 62
    for k in range(n):
        x0, y0 = pol(cx, cy, r, k * 360 / n); x1, y1 = pol(cx, cy, r, (k + 1) * 360 / n)
        b += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}Z" fill="{cols[k % 6] if n < 24 else cols[(k // 4) % 6]}" stroke="{INK}" stroke-width="{3 if n < 24 else 1.5}"/>'
    b += circ(cx, cy, r, 'none') + T(cx, 410, lab, 's') + T(cx, 436, 'parts', 's')
put(U, 'expl.9', b + T(400, 520, 'Each family keeps the cuts that fit its own weather', 's'))
put(U, 'expl.10', title('Pongal, 24 days after the shortest day')
    + thin(80, 330, 720, 330, INK, 6) + circ(160, 330, 12, BLUE) + circ(640, 330, 12, ORG) + T(160, 380, '21 December', 's') + T(160, 408, 'shortest day', 's') + T(640, 380, '14 January', 's') + T(640, 408, 'Pongal', 's')
    + curve('M170 300 C300 170 460 170 590 290') + T(400, 190, '24 days', 't')
    + g(rect(-34, -40, 68, 52, '#c98b4a', 14) + el(0, -42, 36, 10, '#fff') + path('M-20,-50 q-6,-26 8,-30 M0,-52 q8,-26 -4,-34 M20,-50 q6,-24 -6,-30', 'none', 4, '#bfe3f5'), 640, 270, 1)
    + T(400, 520, 'The Sun turns north on this day, and the harvest is thanked', 's'))
# ---- ecology
U = 'sci.ecology.interdependence.L5'
def row(y, a, b_, sa, sb, ia, ib):
    return rect(50, y, 700, 100, '#fff', 12) + ia + T(130, y + 58, a, 's', 'start') + T(330, y + 62, sa, 't') + ib + T(500, y + 58, b_, 's', 'start') + T(710, y + 62, sb, 't')
flowr = lambda x, y: g(''.join(el(0, -18, 8, 15, PINK, k) for k in (0, 72, 144, 216, 288)) + circ(0, 0, 8, YEL), x, y, .9)
bee = lambda x, y: el(x, y, 22, 14, YEL) + thin(x - 8, y - 12, x - 8, y + 12, INK, 4) + thin(x + 6, y - 12, x + 6, y + 12, INK, 4) + el(x - 4, y - 20, 12, 7, '#cfe8ff')
seed2 = lambda x, y: ''.join(thin(x + d, y + 30, x + d, y - 10, DG, 5) + circ(x + d, y - 16, 10, GREEN) for d in (-14, 14))
mosq = lambda x, y: el(x, y, 20, 6, '#6b6b78', -15) + el(x - 8, y - 14, 14, 5, '#cfe8ff', 40) + thin(x + 18, y - 6, x + 36, y + 8, INK, 2)
arm = lambda x, y: rect(x - 30, y - 12, 60, 26, '#e8c9a0', 12)
egret = lambda x, y: el(x, y, 22, 14, WHITE) + thin(x + 16, y - 6, x + 28, y - 30, INK, 4) + circ(x + 30, y - 34, 7, WHITE) + thin(x - 6, y + 12, x - 6, y + 36, INK, 3)
buff = lambda x, y: el(x, y, 42, 24, '#6b6b78') + rect(x + 30, y - 8, 24, 20, '#6b6b78', 8) + thin(x - 24, y + 20, x - 24, y + 42, INK, 6) + thin(x + 20, y + 20, x + 20, y + 42, INK, 6)
put(U, 'expl.0', title('Plus, minus or zero for each one')
    + row(80, 'Bee', 'Flower', '+', '+', bee(85, 130), flowr(430, 135))
    + row(200, 'Seedling', 'Seedling', '−', '−', seed2(85, 250), seed2(430, 250))
    + row(320, 'Mosquito', 'Arm', '+', '−', mosq(80, 372), arm(430, 372))
    + row(440, 'Egret', 'Buffalo', '+', '0', egret(85, 495), buff(425, 488)))
U = 'sci.ecology.populations.L5'
put(U, 'expl.4', title('Adding trees: the most is at the middle')
    + thin(110, 480, 700, 480, INK, 5) + thin(110, 480, 110, 130, INK, 5)
    + path('M110,480 Q330,50 550,480', '#ffe9a8') + dot(330, 265, 10, RED) + dashed([(330, 265), (330, 480)], RED, 3)
    + ''.join(thin(110 + k * 55, 474, 110 + k * 55, 492, INK, 3) for k in range(0, 9)) + T(330, 520, '18', 't') + T(110, 520, '0', 's') + T(550, 520, '36', 's')
    + T(400, 570, 'trees on the island', 's') + g(T(0, 0, 'new trees added', 's'), 60, 300, 1, -90) + T(330, 235, 'the top', 's'))
U = 'sci.ecology.levels-of-life.L5'
put(U, 'expl.6', title('Forest mist travels east and falls as rain')
    + path('M-20,420 Q150,300 300,380 L300,520 L-20,520Z', '#5fae4a') + ''.join(tree(40 + k * 62, 420 - (k % 3) * 14 + (0 if k < 3 else 30), .5, DG) for k in range(5))
    + ''.join(el(130 + k * 70, 270 + (k % 2) * 25, 60, 24, '#fff', 0) for k in range(3))
    + path('M300,520 L300,430 L820,430 L820,520Z', '#d9b38c') + ''.join(thin(430 + k * 70, 340, 410 + k * 70, 380, BLUE, 4) for k in range(4))
    + el(560, 280, 120, 40, '#a8b4c0') + el(480, 300, 70, 30, '#a8b4c0') + arrow(300, 180, 440, 180) + T(220, 160, 'mist drifts east', 's')
    + T(580, 470, 'dry fields drink', 's') + T(130, 560, 'forest breathes out water', 's'))
# ---- motion
U = 'sci.motion.speed.L5'
def wheel_(x, y, r=26): return circ(x, y, r, '#fff') + circ(x, y, 4, INK)
put(U, 'expl.0', title('Speed, distance and time: any two give the third')
    + ''.join(rect(25 + i * 258, 100, 245, 400, '#fff', 14) for i in range(3))
    + rect(50, 190, 100, 50, ORG, 8) + rect(150, 205, 60, 35, ORG, 8) + wheel_(75, 245, 14) + wheel_(180, 245, 14) + thin(40, 262, 215, 262, INK, 4)
    + T(147, 150, 'Train', 't') + T(147, 340, '120 km ÷ 2 h', 's') + T(147, 380, '= 60 km an hour', 's') + T(147, 430, 'speed', 't')
    + wheel_(375, 225) + wheel_(445, 225) + thin(375, 225, 410, 190, INK, 4) + thin(410, 190, 445, 225, INK, 4) + circ(410, 165, 12, '#e8c9a0') + thin(410, 178, 410, 190, BLUE, 8)
    + T(405, 150, 'Cyclist', 't') + T(405, 340, '15 km an hour × 2 h', 's') + T(405, 380, '= 30 km', 's') + T(405, 430, 'distance', 't')
    + person(663, 260, 1) + T(663, 150, 'Walker', 't') + T(663, 340, '12 km ÷ 4 km an hour', 's') + T(663, 380, '= 3 hours', 's') + T(663, 430, 'time', 't'))
put(U, 'expl.1', title('The same walking pace, two ways')
    + person(160, 330, 1.1) + thin(60, 340, 340, 340, INK, 6) + thin(60, 328, 60, 352, INK, 4) + thin(280, 328, 280, 352, INK, 4) + arrow(110, 300, 230, 300)
    + T(170, 385, '1 metre', 's') + clock(300, 190, 40, 1 / 60) + T(300, 250, '1 second', 's') + T(200, 130, '1 metre every second', 't')
    + person(560, 330, 1.1) + thin(450, 340, 760, 340, INK, 6) + thin(450, 328, 450, 352, INK, 4) + thin(740, 328, 740, 352, INK, 4) + arrow(510, 300, 690, 300) + T(595, 385, '3.6 kilometres', 's')
    + clock(700, 190, 40, .999) + T(700, 250, '1 hour', 's') + T(610, 130, '3.6 km every hour', 't') + T(400, 500, 'The same speed', 't') + T(400, 540, '1 m/s = 3.6 km/h', 's'))
boat = lambda x, y, rot: g(el(0, 0, 18, 44, '#c98b4a') + circ(0, -8, 6, '#e8c9a0'), x, y, 1, rot)
put(U, 'expl.7', title('Aim across, and the river carries you')
    + rect(0, 100, 800, 40, '#6b9f4e', 0) + rect(0, 460, 800, 140, '#6b9f4e', 0) + rect(0, 140, 800, 320, SKY, 0)
    + ''.join(arrow(60 + k * 20, 300 + (k % 2) * 40, 150 + k * 20, 300 + (k % 2) * 40) for k in (0, 6)) + T(110, 380, 'river flow', 's')
    + dashed([(260, 440), (260, 200)], GREY) + thin(260, 440, 440, 200, RED, 5) + circ(260, 440, 12, ORG) + circ(440, 200, 8, RED) + T(260, 180, 'aimed here', 's') + T(440, 180, 'lands here', 's')
    + boat(580, 440, -25) + thin(580, 440, 580, 200, BLUE, 5) + T(640, 180, 'straight across', 's') + T(580, 510, 'Ferry points upstream', 's') + T(300, 510, 'Swimmer aims straight', 's'))
def bar(y, w, col, lab, icon): return icon + rect(160, y - 28, w, 56, col, 8) + T(160 + w + 10, y + 8, lab, 's', 'start')
falcon = lambda x, y: el(x, y, 28, 10, '#6b6b78') + poly([(x - 10, y), (x - 40, y - 28), (x + 5, y - 5)], '#8f8f98') + poly([(x - 10, y), (x - 40, y + 28), (x + 5, y + 5)], '#8f8f98')
swift = lambda x, y: el(x, y, 20, 7, '#3a3a4a') + path(f'M{x-6},{y} Q{x-30},{y-30} {x-45},{y-8}', 'none', 5, '#3a3a4a') + path(f'M{x-6},{y} Q{x-30},{y+30} {x-45},{y+8}', 'none', 5, '#3a3a4a')
cheetah = lambda x, y: el(x, y, 34, 14, '#e8b94a') + circ(x + 34, y - 6, 10, '#e8b94a') + thin(x - 20, y + 10, x - 36, y + 34, INK, 5) + thin(x + 22, y + 10, x + 40, y + 32, INK, 5) + ''.join(dot(x - 14 + k * 12, y - 3 + (k % 2) * 6, 2.5) for k in range(5))
put(U, 'expl.9', title('Fast in three different ways')
    + bar(170, 430, '#cfe8ff', 'over 300', falcon(95, 170)) + T(375, 178, 'dive', 's') + bar(310, 160, '#bfe3f5', 'about 110', swift(95, 310)) + T(240, 318, 'level flight', 's') + bar(450, 145, '#f6e0a8', 'about 100', cheetah(80, 450)) + T(232, 458, 'sprint', 's')
    + T(100, 225, 'Peregrine falcon', 's') + T(100, 365, 'Swift', 's') + T(100, 520, 'Cheetah', 's') + T(400, 575, 'Top speeds, in km an hour', 's'))
gy = lambda x: 480 - 320 * math.exp(-(((x - 390) / 160) ** 2))
put(U, 'expl.11', title('Top speed rises, then falls, with body size')
    + thin(80, 480, 740, 480, INK, 5) + thin(80, 480, 80, 110, INK, 5)
    + wl([(x, gy(x)) for x in range(80, 741, 10)], INK, 5)
    + ''.join(circ(x, gy(x), 11, c) for x, c in zip((110, 250, 390, 530, 680), (PINK, '#c9a27a', '#e8b94a', ORG, GREY)))
    + T(110, 440, 'mouse', 's') + T(250, gy(250) - 22, 'hare', 's') + T(390, 130, 'cheetah', 's') + T(530, gy(530) - 22, 'lion', 's') + T(680, 440, 'elephant', 's')
    + T(410, 530, 'body size, small to large', 's') + g(T(0, 0, 'top speed', 's'), 45, 300, 1, -90))
cyc = lambda x, y: circ(x - 70, y + 30, 36, '#fff') + circ(x + 70, y + 30, 36, '#fff') + thin(x - 70, y + 30, x - 10, y - 20, INK, 5) + thin(x - 10, y - 20, x + 70, y + 30, INK, 5) + thin(x - 10, y - 20, x + 40, y - 30, INK, 5) + rect(x - 24, y - 110, 30, 76, BLUE, 12, f'transform="rotate(25 {x - 10} {y - 40})"') + circ(x + 46, y - 122, 15, '#e8c9a0')
put(U, 'expl.14', title('Twice the speed, eight times the effort')
    + rect(30, 90, 360, 420, '#fff', 14) + rect(410, 90, 360, 420, '#fff', 14)
    + cyc(170, 290) + arrow(380, 250, 320, 250) + T(210, 140, '15 km an hour', 't')
    + cyc(560, 290) + ''.join(arrow(745, 175 + k * 50, 685, 175 + k * 50) for k in range(4)) + T(590, 140, '30 km an hour', 't')
    + T(205, 395, 'air push: 1', 's') + T(590, 395, 'air push: 4', 's')
    + rect(190, 440, 24, 24, ORG, 3) + T(205, 500, 'effort: 1', 's')
    + ''.join(rect(480 + (k % 4) * 30, 420 + (k // 4) * 30, 24, 24, ORG, 3) for k in range(8)) + T(590, 500, 'effort: 8', 's'))

# ---- spinning
U = 'sci.motion.spinning.L5'
put(U, 'expl.6', title('The arm is a lever with its pivot at the elbow')
    + rect(200, 262, 340, 36, '#fff', 14) + rect(150, 160, 44, 110, '#fff', 14, 'transform="rotate(-8 172 215)"')
    + circ(190, 280, 24, '#fff') + T(190, 345, 'pivot: elbow', 's')
    + path('M215,180 Q235,230 250,270', 'none', 16, RED) + arrow(250, 250, 250, 150) + T(300, 140, 'muscle: big pull', 's', 'start')
    + rect(500, 215, 90, 46, '#7a62c9', 6) + arrow(545, 270, 545, 335) + T(545, 380, 'book: small push', 's')
    + T(400, 500, 'The muscle works close to the pivot, so it must pull hard', 's'))
put(U, 'expl.15', title('The Earth is a little flattened')
    + f'<ellipse class="o" cx="400" cy="310" rx="235" ry="212" fill="{SKY}"/>' + f'<circle cx="400" cy="310" r="235" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
    + thin(400, 310, 635, 310, RED, 5) + thin(400, 310, 400, 98, BLUE, 5) + circ(400, 310, 8, INK)
    + T(520, 295, 'equator radius', 's') + T(520, 345, '6,378 km', 's') + T(420, 170, 'pole radius', 's', 'start') + T(420, 200, '6,357 km', 's', 'start')
    + T(400, 585, 'Flattening shown far bigger than it really is', 's'))
# ---- swings and pendulums
U = 'sci.motion.swings-and-pendulums.L5'
cx_ = lambda r, t: (r * (t - math.sin(t)), -r * (1 - math.cos(t)))
cyc_pts = [(60 + cx_(45, k / 20 * 2 * math.pi)[0], 250 + cx_(45, k / 20 * 2 * math.pi)[1]) for k in range(0, 41)]
put(U, 'expl.8', title('A rolling spot draws arches')
    + thin(40, 250, 760, 250, INK, 6) + wl(cyc_pts, RED, 5) + circ(340, 205, 45, '#fff2d0') + circ(340, 205, 5, INK) + circ(340 + 45 * math.sin(2.2), 205 - 45 * math.cos(2.2), 8, RED) + arrow(400, 160, 470, 160)
    + T(400, 330, 'A pendulum between two curved cheeks follows the same arch, turned over', 's')
    + path('M400,370 Q330,372 290,430 L290,470', 'none', 7, STEEL) + path('M400,370 Q470,372 510,430 L510,470', 'none', 7, STEEL)
    + circ(400, 370, 7, INK) + thin(400, 370, 400, 530, INK, 3) + circ(400, 540, 20, BROWN)
    + dashed([(300, 490), (340, 530), (400, 548), (460, 530), (500, 490)], BLUE, 4) + thin(345, 400, 330, 512, INK, 2) + circ(330, 520, 14, '#d9b38c'))
put(U, 'expl.7', title('Inside a pendulum clock')
    + rect(250, 80, 300, 480, '#f4e0b8', 14) + path('M400,130 L370,230 M400,130 L430,230', 'none', 8, STEEL)
    + circ(400, 330, 70, '#e8b94a') + ''.join(poly([pol(400, 330, 70, a - 8), pol(400, 330, 98, a), pol(400, 330, 70, a + 8)], '#e8b94a') for a in range(0, 360, 30)) + circ(400, 330, 12, INK)
    + path('M340,225 Q400,185 460,225 L450,250 Q400,215 350,250Z', GREY) + circ(400, 190, 8, INK) + thin(400, 190, 400, 470, INK, 4) + circ(400, 490, 34, BROWN)
    + thin(310, 330, 310, 440, INK, 3) + rect(285, 440, 50, 54, GREY, 4) + T(310, 525, 'weight', 's') + T(150, 330, 'toothed wheel', 's') + thin(220, 330, 325, 330, INK, 2)
    + T(640, 215, 'anchor', 's') + thin(595, 215, 460, 215, INK, 2) + T(655, 490, 'pendulum', 's') + thin(595, 490, 440, 490, INK, 2))
rodm = lambda x, y0, y1, c: rect(x - 7, min(y0, y1), 14, abs(y1 - y0), c, 3)
put(U, 'expl.9', title('A pendulum that keeps its length')
    + rect(250, 80, 300, 22, INK, 4) + rodm(290, 102, 430, STEEL) + rodm(510, 102, 430, STEEL) + rect(270, 430, 260, 18, INK, 4)
    + rodm(340, 430, 250, '#e8b94a') + rodm(460, 430, 250, '#e8b94a') + rect(320, 240, 160, 18, INK, 4)
    + rodm(400, 258, 480, STEEL) + circ(400, 520, 36, BROWN)
    + arrow(590, 140, 590, 220) + T(620, 190, 'steel grows down', 's', 'start') + arrow(590, 400, 590, 330) + T(620, 370, 'brass grows up', 's', 'start')
    + T(400, 585, 'The growths cancel, so the bob stays at the same height', 's'))
# ---- structure of Earth
U = 'sci.planet-earth.structure-of-earth.L5'
def layers(f_arc, cols=('#d9b38c', '#e8b94a', '#c98b4a', '#a9794a', '#8f6a5a')):
    b = ''
    for j, c in enumerate(cols):
        top = [(x, 300 + 45 * j - f_arc(x, j)) for x in range(60, 741, 10)]
        b += f'<polygon class="o" points="{" ".join(f"{x},{y:.0f}" for x, y in top)} 740,500 60,500" fill="{c}"/>'
    return b
put(U, 'expl.11', title('Two plates push, and the layers fold up')
    + layers(lambda x, j: (160 - j * 20) * math.exp(-(((x - 400) / 120) ** 2))) + arrow(40, 390, 130, 390) + arrow(760, 390, 670, 390)
    + T(400, 112, 'Himalaya', 't') + T(400, 560, 'India pushes north into Asia; the crust crumples', 's'))

put(U, 'expl.12', title('Two blocks slide past each other')
    + rect(40, 110, 720, 190, '#c9d9a0', 0) + rect(40, 300, 720, 190, '#d9c28c', 0) + thin(40, 300, 760, 300, RED, 6)
    + arrow(110, 205, 230, 205) + arrow(690, 395, 570, 395)
    + dashed([(420, 130), (420, 300)], BROWN, 6) + dashed([(500, 300), (500, 470)], BROWN, 6)
    + ''.join(circ(420, 130 + k * 42, 6, BROWN) for k in range(5)) + ''.join(circ(500, 300 + k * 42, 6, BROWN) for k in range(5))
    + thin(420, 318, 500, 318, INK, 4) + T(460, 350, 'a few metres', 's') + T(340, 160, 'fence', 's') + T(400, 560, 'Seen from above: the fence is shifted sideways', 's'))
U = 'sci.planet-earth.structure-of-earth.L5'
plates = ''.join(f'<path d="M0,0 L{pol(0, 0, 100, a)[0]:.0f},{pol(0, 0, 100, a)[1]:.0f} A100,100 0 0 1 {pol(0, 0, 100, a + 60)[0]:.0f},{pol(0, 0, 100, a + 60)[1]:.0f}Z" fill="{c}" stroke="{INK}" stroke-width="3" transform="translate({pol(0, 0, 6, a + 30)[0]:.0f} {pol(0, 0, 6, a + 30)[1]:.0f})"/>' for a, c in zip(range(0, 360, 60), ('#8fd1c4', '#e8b94a', '#f4a6b8', '#a9d6ee', '#c8a0d8', '#f6c744')))
put(U, 'expl.23', title('Earth is cracked into plates')
    + g(plates, 150, 280, 1) + g(circ(0, 0, 100, '#f2c27a'), 400, 280) + g(circ(0, 0, 90, '#d9805a'), 640, 280, 1)
    + T(150, 450, 'Earth', 't') + T(150, 485, 'many plates', 's') + T(400, 450, 'Venus', 't') + T(400, 485, 'one shell', 's') + T(640, 450, 'Mars', 't') + T(640, 485, 'one shell', 's')
    + T(400, 560, 'Only Earth is known to have moving plates', 's'))
U = 'sci.planet-earth.volcanoes-and-earthquakes.L5'
def wavefront(r, col, w): return f'<path d="M{90+r*.96:.0f},{450-r*.28:.0f} Q{90+r*1.05:.0f},450 {90+r*.96:.0f},{450+r*.28:.0f}" fill="none" stroke="{col}" stroke-width="{w}"/>'
put(U, 'expl.13', title('The warning runs ahead of the shaking')
    + rect(0, 430, 800, 170, '#a9794a', 0) + star5(90, 450, 28, RED) + T(90, 520, 'fault', 's')
    + ''.join(wavefront(r, BLUE, 3) for r in (330, 360, 390)) + ''.join(wavefront(r, RED, 9) for r in (130, 170))
    + ''.join(rect(570 + k * 60, 330 - (k % 2) * 40, 44, 100 + (k % 2) * 40, STEEL, 4) for k in range(3))
    + rect(560, 100, 90, 150, '#fff', 14) + rect(572, 118, 66, 70, '#ffe0a8', 6) + T(605, 160, 'ALERT', 's') + circ(605, 225, 9, '#e0e0e8')
    + T(420, 395, 'P wave: fast, gentle', 's') + T(200, 395, 'S wave: slow, strong', 's') + T(400, 580, 'The phone alerts you before the strong shaking arrives', 's'))

# ---- photosynthesis
U = 'sci.plants.photosynthesis.L5'
def cellgrid(cx, cy, r):
    b = ''
    for row in range(-3, 4):
        for col in range(-3, 4):
            x, y = cx + col * 52 + (26 if row % 2 else 0), cy + row * 44
            if math.hypot(x - cx, y - cy) < r - 26: b += rect(x - 24, y - 20, 48, 40, '#d6f0c2', 12, 'style="stroke-width:2.5"') + dot(x - 8, y - 4, 4, DG) + dot(x + 8, y + 7, 4, DG)
    return b
chl = lambda x, y, rot: el(x, y, 20, 10, GREEN, rot)
put(U, 'expl.0', title('Into the leaf, then into one cell')
    + g(el(0, 0, 130, 62, GREEN) + thin(-120, 0, 120, 0, DG, 4) + ''.join(thin(-60 + k * 40, 0, -30 + k * 40, -42, DG, 3) + thin(-60 + k * 40, 0, -30 + k * 40, 42, DG, 3) for k in range(4)), 150, 330, 1, -25)
    + circ(190, 300, 24, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="5 5"') + thin(205, 282, 355, 140, INK, 3)
    + circ(430, 215, 130, '#f2f9ea') + cellgrid(430, 215, 130) + circ(500, 185, 30, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="5 5"') + thin(525, 200, 600, 330, INK, 3)
    + circ(640, 430, 120, '#f2f9ea') + el(640, 430, 95, 75, '#d6f0c2') + ''.join(chl(640 + dx, 430 + dy, r_) for dx, dy, r_ in ((-40, -30, 20), (30, -35, -30), (-20, 20, 60), (45, 15, 10), (-55, 10, -10), (10, 45, 40))) + circ(650, 410, 22, '#b7d7a8')
    + T(150, 430, 'leaf', 's') + T(430, 372, 'leaf cells', 's') + T(640, 575, 'chloroplasts in one cell', 's'))
put(U, 'expl.2', title('Inside a chloroplast')
    + el(400, 320, 320, 200, '#d6f0c2') + el(400, 320, 296, 176, 'none')
    + ''.join(el(sx, 270 + k * 18, 52, 10, GREEN) for sx in (230, 400, 570) for k in range(6))
    + ''.join(poly([(x + math.cos(a_) * 11, y + math.sin(a_) * 11) for a_ in [m * math.pi / 3 for m in range(6)]], ORG) for x, y in ((310, 440), (480, 450), (540, 400), (260, 395), (400, 430)))
    + ''.join(thin(sx, 110, sx + 12, 235, YEL, 5) for k, sx in enumerate((230, 400, 570)))
    + T(400, 95, 'light', 's') + T(400, 540, 'green stacks catch the light', 's') + T(400, 575, 'sugars are put together in the watery space', 's'))
U = 'sci.plants.inside-plants.L5'
plate = lambda x: rect(x - 5, 230, 10, 100, '#8c6a3a', 2) + ''.join(circ(x, 250 + h * 30, 4, '#fff2d0') for h in range(3))
put(U, 'expl.5', title('Sugar flows from a high-pressure end to a low one')
    + rect(150, 230, 520, 100, '#fff2d0', 20) + ''.join(plate(x) for x in (260, 370, 480, 590))
    + ''.join(dot(165 + (k * 29) % 90, 245 + (k * 37) % 70, 6, YEL) for k in range(7)) + ''.join(dot(640 + (k * 13) % 20, 260 + k * 40, 6, YEL) for k in range(2))
    + arrow(190, 280, 640, 280)
    + g(el(0, 0, 60, 28, GREEN) + thin(-50, 0, 50, 0, DG, 3), 80, 280, 1, -20) + T(80, 340, 'leaf', 's')
    + path('M690,300 q20,50 0,100 M690,300 q50,30 70,80', 'none', 8, BROWN) + T(740, 430, 'root', 's')
    + T(200, 390, 'high pressure', 't') + T(620, 390, 'low pressure', 't') + T(400, 180, 'sugar is loaded at the leaf and used or stored at the root', 's')
    + T(400, 520, 'Water pushes in at the high end and the sap is squeezed along', 's'))

# ---- seeds and life cycles
U = 'sci.seeds-and-life-cycles.seed-dispersal.L5'
winged = lambda x, y, rot=0: g(el(0, 14, 11, 15, BROWN) + path('M0,2 Q40,-20 70,-60 Q30,-42 -4,-10Z', '#e8c98a'), x, y, 1, rot)
put(U, 'expl.2', title('Weight pulls down, air pulls up')
    + rect(40, 100, 340, 400, '#fff', 14) + rect(420, 100, 340, 400, '#fff', 14)
    + circ(210, 270, 26, BROWN) + arrow(210, 305, 210, 440) + arrow(210, 235, 210, 190) + T(250, 400, 'weight', 's', 'start') + T(250, 205, 'drag', 's', 'start') + T(210, 140, 'Round heavy seed', 's')
    + winged(560, 300, 0) + arrow(595, 340, 595, 410) + arrow(595, 270, 595, 200).replace('y1="270"', 'y1="270"') + T(625, 395, 'weight', 's', 'start') + T(625, 215, 'drag', 's', 'start') + T(590, 140, 'Winged seed', 's')
    + T(210, 475, 'falls fast', 's') + T(590, 475, 'falls slowly, drifts', 's') + T(400, 560, 'A wing makes drag nearly equal to weight', 's'))
pod = lambda x, y, k: g(el(0, 0, 40, 70, '#7ab648') if k == 0 else (el(0, 0, 40, 70, '#7ab648') + thin(-30, -40, 0, 70, INK, 3) + thin(30, -40, 0, 70, INK, 3)) if k == 1 else ''.join(path(f'M0,0 q{30*s_},{20} {10*s_},{50} q{-30*s_},{40} {-40*s_},{10}', 'none', 7, '#7ab648') for s_ in (-1, 1)) + ''.join(thin(0, 0, dx, -30, '#7ab648', 7) for dx in (-30, 0, 30)), x, y)
put(U, 'expl.9', title('A balsam pod bursts')
    + pod(130, 300, 0) + pod(400, 300, 1) + pod(670, 300, 2)
    + ''.join(circ(640 + dx, 170 + dy, 8, BROWN) for dx, dy in ((-60, 20), (10, -30), (70, 0), (-20, 40), (50, 60)))
    + arrow(190, 300, 330, 300) + arrow(460, 300, 600, 300)
    + T(130, 420, 'Closed and fat', 's') + T(400, 420, 'Splits along seams', 's') + T(670, 420, 'Strips curl, seeds fly', 's') + T(400, 520, 'The pod stores tension, then lets go', 's'))
U = 'sci.seeds-and-life-cycles.plant-life-cycle.L5'
put(U, 'expl.2', title('Some live months, some live for centuries')
    + rect(120, 130, 53, 40, GREEN, 6) + T(100, 160, 'Paddy', 's', 'end') + T(190, 160, '4 months', 's', 'start')
    + rect(120, 270, 320, 40, '#e8872a', 6) + T(100, 300, 'Carrot', 's', 'end') + T(460, 300, '2 years', 's', 'start')
    + rect(120, 410, 640, 40, BROWN, 6) + poly([(760, 400), (790, 430), (760, 460)], BROWN) + T(100, 440, 'Mango', 's', 'end') + T(300, 500, 'many decades, the line runs off the page', 's', 'start'))
fl = lambda x, y: g(''.join(el(0, -14, 6, 11, PINK, k) for k in (0, 72, 144, 216, 288)) + circ(0, 0, 6, YEL), x, y)
put(U, 'expl.3', title('When does the first flower come?')
    + rect(220, 110, 70, 36, GREEN, 6) + fl(262, 128) + T(200, 138, 'Mustard', 's', 'end') + T(310, 138, 'a few months', 's', 'start')
    + rect(220, 220, 280, 36, '#c9a27a', 6) + fl(262, 238) + T(200, 248, 'Coconut', 's', 'end') + T(510, 248, 'many years', 's', 'start')
    + rect(220, 330, 520, 36, '#7a9f3a', 6) + fl(262, 348) + T(200, 358, 'Mango', 's', 'end') + T(400, 400, 'a long life, first flowers young', 's', 'start')
    + rect(220, 440, 340, 36, '#4a7fb5', 6) + fl(540, 458) + T(200, 468, 'Neelakurinji', 's', 'end') + T(570, 468, 'about 12 years', 's', 'start')
    + T(400, 540, 'Small flower marks the first flowering; neelakurinji flowers once, at the end', 's'))

# ---- soil and crops
U = 'sci.planet-earth.soil-and-crops.L5'
def slope(x, y, kind):
    b = f'<polygon class="o" points="{x},{y+160} {x},{y+20} {x+80},{y+20} {x+240},{y+120} {x+240},{y+160}" fill="#c98b4a"/>'
    if kind == 0: b = f'<polygon class="o" points="{x},{y+170} {x},{y+30} {x+80},{y+30} {x+240},{y+130} {x+240},{y+170}" fill="#c98b4a"/>' + ''.join(thin(x + 90 + k * 40, y + 20 + k * 25, x + 110 + k * 40, y + 40 + k * 25, '#7a5a3a', 6) for k in range(3))
    if kind == 1: b = f'<polygon class="o" points="{x},{y+170} {x},{y+30} {x+80},{y+30} {x+240},{y+130} {x+240},{y+170}" fill="#c98b4a"/>' + ''.join(f'<path d="M{x+85+k*38},{y+34+k*24} l8,14 l8,-6" fill="none" stroke="#6a4a2a" stroke-width="4"/>' for k in range(4))
    if kind == 2: b = f'<polygon class="o" points="{x},{y+170} {x},{y+30} {x+80},{y+30} {x+130},{y+62} {x+150},{y+130} {x+175},{y+136} {x+190},{y+100} {x+240},{y+130} {x+240},{y+170}" fill="#c98b4a"/>' + ''.join(thin(x + 125 + k * 6, y + 58, x + 118 + k * 10, y + 85, '#6a4a2a', 3) for k in range(3))
    return b
put(U, 'expl.16', title('From a muddy slope to a deep gully')
    + slope(40, 190, 0) + slope(290, 190, 1) + slope(540, 190, 2)
    + ''.join(drop(120 + k * 250, 150, .7) for k in range(3)) + T(160, 420, 'Sheet', 't') + T(160, 450, 'thin layer lost', 's') + T(410, 420, 'Rills', 't') + T(410, 450, 'small channels', 's') + T(660, 420, 'Gully', 't') + T(660, 450, 'deep, roots bare', 's')
    + T(400, 520, 'Each rain makes the next channel deeper', 's'))
put(U, 'expl.8', title('Keep the stubble, hold the soil')
    + rect(40, 150, 350, 300, '#a9794a', 8) + ''.join(thin(60, 180 + k * 38, 370, 180 + k * 38, '#7a5a3a', 6) for k in range(7))
    + rect(410, 150, 350, 300, '#c9b17a', 8) + ''.join(thin(430 + k * 28, 440, 430 + k * 28, 350, '#b59a50', 5) for k in range(12)) + ''.join(thin(440 + k * 56, 440, 440 + k * 56, 300, GREEN, 7) for k in range(6))
    + ''.join(drop(90 + k * 90, 120, .6) for k in range(3)) + ''.join(drop(460 + k * 90, 120, .6) for k in range(3))
    + T(215, 490, 'Ploughed and bare', 's') + T(215, 525, 'rain carries soil away', 's') + T(585, 490, 'Stubble and young crop', 's') + T(585, 525, 'roots and stalks hold it', 's'))
# ---- plants and flowers
U = 'sci.day-night-seasons.rhythms-of-nature.L5'
put(U, 'expl.13', title('Neelakurinji: a hillside of blue, then twelve years')
    + path('M0,330 Q200,170 420,260 Q620,330 800,200 L800,360 L0,360Z', '#6aa84a') + ''.join(circ(60 + (k * 53) % 740, 250 + (k * 37) % 90 - ((k * 53) % 740) * .05 * (1 if k % 2 else 0), 7, '#6a5acd') for k in range(60))
    + ''.join(rect(70 + k * 56, 440, 48, 60, '#6a5acd' if k == 11 else '#fff', 6) for k in range(12)) + T(400, 420, 'years', 's') + T(400, 550, 'Eleven quiet years, then one blue year', 's'))
U = 'sci.seeds-and-life-cycles.pollination.L5'
put(U, 'expl.2', title('The carpel: stigma, style, ovary')
    + g(''.join(circ(dx, -150 + dy, 9, '#f6d77a') for dx, dy in ((-14, 0), (0, -8), (14, 2), (-6, 8), (8, 10))) + rect(-8, -140, 16, 120, '#a8d68a', 5) + path('M-60,-20 Q-70,120 0,130 Q70,120 60,-20 Z', '#a8d68a') + ''.join(circ(dx, dy, 14, '#fff2d0') for dx, dy in ((-20, 20), (20, 20), (-20, 62), (20, 62), (0, 92))), 220, 300)
    + T(330, 150, 'stigma', 's', 'start') + T(330, 220, 'style', 's', 'start') + T(330, 320, 'ovary, ovules', 's', 'start')
    + poly([pol(620, 310, 130, k * 72) for k in range(5)], '#a8d68a') + ''.join(thin(620, 310, *pol(620, 310, 130, k * 72), INK, 3) for k in range(5))
    + ''.join(circ(*pol(620, 310, 70, k * 72 + 36), 11, '#fff2d0') for k in range(5)) + T(620, 490, 'Bhindi cut across: 5 chambers', 's'))
U = 'sci.plants.flower-parts-and-sexes.L5'
put(U, 'expl.14', title('Two cells, two jobs')
    + el(400, 380, 190, 150, '#fff2d0') + el(400, 400, 120, 90, '#d6f0c2') + circ(400, 460, 26, '#f4a6b8') + circ(400, 395, 34, '#c8a0d8')
    + path('M400,80 Q420,160 400,260', 'none', 14, '#a8d68a') + circ(395, 252, 12, YEL) + circ(420, 252, 12, ORG)
    + thin(395, 262, 400, 430, INK, 3) + thin(420, 262, 402, 370, INK, 3)
    + T(600, 465, 'egg cell: embryo', 's', 'start') + T(600, 400, 'central cell: food', 's', 'start')
    + T(480, 150, 'pollen tube', 's', 'start') + T(400, 575, 'One tube delivers two small cells to one ovule', 's'))
U = 'sci.electricity.static-and-charge.L5'
put(U, 'expl.9', title('A charged gap, and a finger on a screen')
    + rect(70, 150, 280, 24, RED, 4) + rect(70, 380, 280, 24, BLUE, 4)
    + ''.join(T(95 + k * 40, 143, '+', 't') for k in range(6)) + ''.join(T(95 + k * 40, 435, '−', 't') for k in range(6))
    + ''.join(arrow(110 + k * 55, 190, 110 + k * 55, 365) for k in range(5)) + T(210, 530, 'field across the gap', 's')
    + rect(450, 250, 280, 190, '#8f9bb0', 14) + ''.join(thin(470 + k * 40, 265, 470 + k * 40, 425, '#cfe8ff', 2) for k in range(7)) + ''.join(thin(465, 275 + k * 30, 715, 275 + k * 30, '#cfe8ff', 2) for k in range(6))
    + rect(540, 150, 60, 140, '#e8c9a0', 28) + T(590, 530, 'fingertip changes the field at one spot', 's'))
U = 'sci.seeds-and-life-cycles.seed-dispersal.L5'
put(U, 'expl.7', title('A coconut, cut in half')
    + circ(300, 280, 200, '#7ab648') + circ(300, 280, 176, '#d9b38c') + circ(300, 280, 110, '#6b4a2a') + circ(300, 280, 94, '#fff') + circ(300, 280, 50, '#e8f4fb')
    + T(560, 150, 'skin', 's', 'start') + thin(550, 143, 410, 150, INK, 2) + T(560, 225, 'thick fibre husk', 's', 'start') + thin(550, 218, 440, 240, INK, 2)
    + T(560, 300, 'hard shell', 's', 'start') + thin(550, 293, 400, 280, INK, 2) + T(560, 375, 'white flesh', 's', 'start') + thin(550, 368, 380, 300, INK, 2)
    + T(560, 450, 'water inside', 's', 'start') + thin(550, 443, 320, 285, INK, 2)
    + rect(0, 500, 800, 100, SKY, 0) + wl(sine(0, 520, 800, 8, 90), BLUE, 4) + T(300, 575, 'the husk floats it across the sea', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

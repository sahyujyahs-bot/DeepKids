"""Code-drawn diagrams for Science units (big bang, atom, molecules, nucleus, weather, cells, air...), flat style.
python3 app/build/drawings_py/l45_h234.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, arrow, INK
from l45_h4 import rect, path, thin, dashed, T, title, sc, pol, wl, sine, barrow, drop, tumbler

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, PINK, DARK, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#bdbdc6', '#f28c28', '#bfe3f5', '#f4a6b8', '#2a2f45', '#a9794a'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def cpos(cx, cy, n, r): return [(round(cx + r * 1.75 * math.sqrt(k + .5) * math.cos(k * 2.4)), round(cy + r * 1.75 * math.sqrt(k + .5) * math.sin(k * 2.4))) for k in range(n)]
def cluster(cx, cy, n, r, col):
    """n touching balls packed round (cx, cy); col(k) gives the colour of ball k."""
    return ''.join(circ(x, y, r, col(k)) for k, (x, y) in enumerate(cpos(cx, cy, n, r)))
def pile(cx, base, rows, r, col):
    """A triangular heap of touching balls standing on y=base, `rows` balls along the bottom."""
    return ''.join(circ(round(cx + (k - (rows - i - 1) / 2) * 2 * r), round(base - r - i * 1.75 * r), r, col) for i in range(rows) for k in range(rows - i))
def bal(cx, cy, tilt, arm=240):
    """A balance; tilt in degrees (positive = right pan lower). Returns (drawing, left pan top, right pan top)."""
    a = math.radians(tilt); lx, ly, rx, ry = cx - arm * math.cos(a), cy - arm * math.sin(a), cx + arm * math.cos(a), cy + arm * math.sin(a)
    b = poly([(cx - 60, cy + 230), (cx + 60, cy + 230), (cx + 10, cy), (cx - 10, cy)], '#c9a06a') + line([(lx, ly), (rx, ry)], 9)
    for x, y in ((lx, ly), (rx, ry)):
        b += thin(x, y, x - 80, y + 90, INK, 3) + thin(x, y, x + 80, y + 90, INK, 3) + f'<path class="o" d="M{x-95},{y+90} L{x+95},{y+90} L{x+75},{y+105} L{x-75},{y+105}Z" fill="#c9ced8"/>'
    return b + circ(cx, cy, 14, YEL), (round(lx), round(ly + 90)), (round(rx), round(ry + 90))
def spring(x1, y1, x2, y2, n=6, amp=9):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    return wl([(x1 + ux * L * i / (2 * n) - uy * amp * (i % 2 * 2 - 1) * (0 < i < 2 * n), y1 + uy * L * i / (2 * n) + ux * amp * (i % 2 * 2 - 1) * (0 < i < 2 * n)) for i in range(2 * n + 1)], INK, 4)
def wave(x1, y1, x2, y2, col=YEL, amp=9, wlen=40, w=6):
    """A wavy arrow of light from (x1, y1) to (x2, y2)."""
    L = math.hypot(x2 - x1, y2 - y1); ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    body = wl([(i, amp * math.sin(2 * math.pi * i / wlen)) for i in range(0, int(L) - 14, 3)], col, w) + poly([(L - 18, -14), (L, 0), (L - 18, 14)], col)
    return f'<g transform="translate({x1} {y1}) rotate({ang:.1f})">{body}</g>'
def wm(x, y, s=1, rot=0, lab=False):
    """A bent water molecule (red oxygen, two white hydrogens) centred on its oxygen."""
    hs = ((-82, 64), (82, 64))
    b = ''.join(f'<line class="o" x1="0" y1="0" x2="{hx}" y2="{hy}" style="stroke-width:10"/>' for hx, hy in hs) + circ(0, 0, 62, RED) + ''.join(circ(hx, hy, 34, '#fff') for hx, hy in hs)
    if lab: b += T(0, 12, 'O', 't') + ''.join(T(hx, hy + 9, 'H', 't') for hx, hy in hs)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def sector(cx, cy, r, d0, d1, col):
    (x0, y0), (x1, y1) = pol(cx, cy, r, d0), pol(cx, cy, r, d1)
    return f'<path class="o" d="M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if d1 - d0 > 180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{col}"/>'
def tick(x, y, s='+', col=RED): return T(x, y + 8, s, 't').replace('class="t"', f'class="t" style="fill:{col}"')
def thermo(x, top, bot, frac, col=RED):
    """A thermometer tube from y=top to y=bot with the bulb below, filled to frac of its length."""
    h = bot - top; f = h * frac
    return rect(x - 14, top, 28, h + 10, '#fff', 14) + rect(x - 8, bot - f + 10, 16, f, col, 6) + circ(x, bot + 24, 24, col)

def cloudy(x, y, s=1, fill='#fff', flat=True):
    """A cloud with its flat base at y, centred on x, drawn in two passes so the outline goes round the whole shape."""
    parts = [(-60, -28, 34), (-14, -48, 44), (38, -34, 38), (78, -14, 26)]
    pass1 = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}" stroke="{INK}" stroke-width="8"/>' for cx, cy, r in parts) + f'<rect x="-86" y="-30" width="190" height="30" rx="14" fill="{INK}" stroke="{INK}" stroke-width="8"/>'
    pass2 = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>' for cx, cy, r in parts) + f'<rect x="-86" y="-30" width="190" height="30" rx="14" fill="{fill}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{pass1}{pass2}</g>'

# ---------- Big Bang ----------
U = 'sci.story-of-universe.big-bang.L4'
spiral = ''.join(el(0, 0, 40, 14, '#cfe2ff', k * 60) for k in range(3))
seg = [rect(50, 190, 140, 170, '#ffe27a', 0), rect(190, 190, 140, 170, '#12142b', 0),
       rect(330, 190, 140, 170, '#12142b', 0) + ''.join(el(360 + 30 * i, 230 + 70 * (i % 2), 11, 7, '#9db4ff', 20 * i) for i in range(4)),
       rect(470, 190, 140, 170, '#12142b', 0) + sc(spiral, 540, 275, 1.3),
       rect(610, 190, 140, 170, '#12142b', 0) + circ(680, 275, 34, BLUE) + path('M660,262 Q680,250 690,270 Q675,285 660,262Z', GREEN)]
labels = ('smooth glow', 'dark gap', 'first galaxies', 'spiral galaxies', 'Earth')
put(U, 'expl.0', title('The universe, left to right') + ''.join(seg) + rect(50, 190, 700, 170, 'none', 6)
    + ''.join(T(120 + 140 * i, 392, w, 's') for i, w in enumerate(('smooth', 'dark', 'first small', 'spiral', 'tiny blue')))
    + ''.join(T(120 + 140 * i, 418, w, 's') for i, w in enumerate(('glow', 'gap', 'galaxies', 'galaxies', 'Earth')))
    + arrow(60, 490, 740, 490) + T(400, 548, '13.8 billion years', 't'))
put(U, 'expl.3', title('Space grew and cooled') + rect(70, 150, 40, 220, '#c9ced8', 8) + rect(50, 370, 80, 70, RED, 10) + thin(90, 110, 90, 150, INK, 8) + thin(60, 108, 120, 108, INK, 8)
    + T(90, 478, 'hot base', 's') + ''.join(thermo(x, 130, 400, f) + T(x, 480, a, 's') + T(x, 506, b, 's') for x, f, a, b in ((260, 1, '1', 'second'), (400, .75, '3', 'minutes'), (540, .4, '3,80,000', 'years'), (680, .03, 'today', '')))
    + T(400, 560, 'enormously hot to almost absolute zero', 's'))
put(U, 'expl.4', title('The first atoms: mostly hydrogen') + rect(30, 100, 400, 400, '#ffb347', 20)
    + ''.join(circ(70 + (k * 97) % 330, 140 + (k * 61) % 300, 14, RED if k % 2 else GREY) for k in range(14))
    + ''.join(circ(x + dx, y + dy, 14, c) + '' for x, y in ((130, 440), (320, 440)) for dx, dy, c in ((-14, -14, RED), (14, -14, GREY), (-14, 14, GREY), (14, 14, RED)))
    + circ(130, 440, 44, 'none') + circ(320, 440, 44, 'none') + T(130, 528, 'helium', 's') + T(320, 528, 'helium', 's')
    + sector(600, 300, 130, 0, 270, '#9ad0f2') + sector(600, 300, 130, 270, 360, YEL) + T(600, 330, 'hydrogen', 's') + T(600, 358, '3 parts', 's') + T(520, 150, 'helium', 's') + T(520, 176, '1 part', 's') + T(600, 480, 'by weight', 's'))
put(U, 'expl.6', title('Fog clears into atoms') + rect(30, 90, 370, 420, '#f6a85a', 16) + rect(400, 90, 370, 420, '#fff6d8', 16)
    + ''.join(dot(60 + (k * 53) % 320, 120 + (k * 71) % 360, 7, BLUE if k % 2 else RED) for k in range(26))
    + wl([(40, 300), (120, 250), (170, 340), (240, 270), (290, 360), (350, 280), (390, 320)], YEL, 6)
    + ''.join(circ(x, y, 24, '#fff') + circ(x - 6, y, 8, RED) + circ(x + 8, y, 6, BLUE) for x, y in ((470, 160), (620, 200), (700, 330), (520, 420), (660, 450), (450, 300)))
    + thin(410, 300, 760, 300, YEL, 7) + T(215, 540, 'loose dots: light bounces', 's') + T(585, 540, 'atoms: light runs free', 's'))
bl, lp, rp = bal(400, 250, -2.5, 250)
put(U, 'expl.17', title('One extra in a billion') + bl + T(lp[0], 125, 'matter', 's') + T(rp[0], 125, 'antimatter', 's')
    + pile(lp[0], lp[1], 4, 15, '#8f8f98') + pile(rp[0], rp[1], 4, 15, '#fff') + circ(lp[0], lp[1] - 98, 15, ORG)
    + T(lp[0] + 20, 180, 'one extra', 's', 'end') + T(400, 520, 'that one extra became every galaxy', 's') + T(400, 556, '(one part in a billion)', 's'))

# ---------- Inside the atom ----------
U = 'sci.the-very-small.inside-the-atom.L4'
paper = ''.join(rect(x, y, 84, 34, '#fff', 3) + T(x + 18, y + 26, '+', 's') + T(x + 64, y + 26, '−', 's') + arrow(x + 42, y + 100, x + 42, y + 52) for x, y in ((170, 250), (300, 300), (430, 240), (560, 310)))
put(U, 'expl.1', title('A charged comb lifts paper') + rect(150, 110, 500, 44, BLUE, 8) + ''.join(thin(170 + 30 * k, 154, 170 + 30 * k, 195, INK, 5) for k in range(16))
    + ''.join(T(190 + 80 * k, 142, '−', 't') for k in range(6)) + paper + rect(60, 450, 680, 20, '#c9a06a', 4) + ''.join(rect(x, 436, 60, 14, '#fff', 3) for x in (150, 330, 470, 600))
    + T(400, 530, 'paper scraps: the + side faces the comb', 's') + T(400, 565, 'opposites pull', 's'))

CLOUD = '<defs><radialGradient id="cl"><stop offset="0" stop-color="#4aa3df" stop-opacity=".95"/><stop offset="1" stop-color="#4aa3df" stop-opacity="0"/></radialGradient></defs>'
RG = lambda k: RED if k % 2 == 0 else GREY
def cloud(cx, cy, r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#cl)"/>'
put(U, 'expl.3', title('Two early pictures of the atom')
    + circ(200, 300, 125, '#e8b66a') + ''.join(circ(200 + dx, 300 + dy, 11, '#5a3a2a') for dx, dy in ((-60, -50), (40, -70), (70, 10), (-20, 20), (-70, 50), (30, 70), (0, -20))) + T(200, 480, 'Thomson', 't') + T(200, 512, 'raisins = electrons', 's')
    + el(600, 300, 150, 44, 'none', -20, 'style="stroke:#4aa3df;stroke-width:10"') + circ(600, 300, 46, RED) + ''.join(circ(600 + 150 * math.cos(t) * math.cos(math.radians(-20)) - 44 * math.sin(t) * math.sin(math.radians(-20)), 300 + 150 * math.cos(t) * math.sin(math.radians(-20)) + 44 * math.sin(t) * math.cos(math.radians(-20)), 11, '#5a3a2a') for t in (0.5, 2.6, 4.2)) + T(600, 480, 'Nagaoka', 't') + T(600, 512, 'a ring round a heavy centre', 's'))
put(U, 'expl.5', title('Mostly straight through, one comes back')
    + ''.join(circ(430, y, 55, '#e6f0ff') + dot(430, y, 4) for y in (210, 310)) + circ(430, 460, 55, '#e6f0ff') + circ(430, 460, 9, RED)
    + ''.join(arrow(60, y, 760, y) for y in (160, 200, 270, 330)) + line([(60, 462), (415, 462)]) + '<line class="o" x1="415" y1="462" x2="130" y2="560" marker-end="url(#a)"/>'
    + T(150, 120, 'fast particles', 's') + T(620, 400, 'almost all pass', 's') + T(620, 428, 'straight through', 's') + T(620, 520, 'one bounces back:', 's') + T(620, 548, 'a tiny, dense centre', 's'))
put(U, 'expl.6', title('An atom as a cricket ground') + el(400, 320, 340, 230, '#6fbf4a') + el(400, 320, 340, 230, 'none', 0, 'style="stroke:#fff;stroke-width:8;stroke-dasharray:14 10"') + el(400, 320, 300, 195, '#4aa3df', 0, 'opacity=".3" style="stroke-width:0"')
    + rect(380, 240, 40, 160, '#d8c08a', 3) + circ(400, 320, 7, YEL) + arrow(570, 200, 412, 308) + T(570, 184, 'nucleus: a mustard seed', 's') + T(400, 482, 'the whole ground: where the electron is', 's')+ T(400, 584, 'the seed is tiny; the ground is huge', 's'))
put(U, 'expl.8', title('The number of red balls names the atom')
    + ''.join(cluster(x, 300, n, r, lambda k: RED) + T(x, 450, name, 't') + T(x, 484, f'{n} proton' + ('s' if n > 1 else ''), 's') for x, n, r, name in ((90, 1, 9, 'hydrogen'), (240, 6, 9, 'carbon'), (390, 8, 9, 'oxygen'), (620, 79, 7, 'gold')))
    + T(400, 560, 'red balls are protons', 's'))
put(U, 'expl.9', title('Same 6 red balls, different grey balls')
    + ''.join(cluster(x, 290, n, 13, lambda k: RED if k < 12 and k % 2 == 0 else GREY) + T(x, 470, f'carbon-{n}', 't') + T(x, 504, f'6 red, {n - 6} grey', 's') for x, n in ((140, 12), (400, 13), (660, 14)))
    + T(400, 565, 'three isotopes of carbon', 's'))
put(U, 'expl.10', title('Push apart, held together')
    + ''.join(barrow(x, y, x + dx, y + dy, BLUE, 22) for x, y, dx, dy in ((400, 90, 0, 60), (400, 520, 0, -60), (150, 300, 70, 0), (650, 300, -70, 0), (230, 140, 50, 40), (570, 460, -50, -40)))
    + cluster(400, 305, 12, 20, lambda k: RED if k % 2 == 0 else GREY)
    + circ(600, 150, 18, RED) + circ(680, 150, 18, RED) + barrow(578, 150, 548, 150, ORG, 8) + barrow(702, 150, 732, 150, ORG, 8)
    + T(640, 100, 'red pushes red apart', 's') + T(640, 215, '(a small push)', 's') + T(150, 530, 'strong pull in', 's') + T(150, 558, 'holds every ball', 's'))
put(U, 'expl.11', title('An electron drops down a rung')
    + circ(120, 320, 34, RED) + circ(100, 310, 15, GREY) + circ(138, 335, 15, GREY) + T(120, 390, 'nucleus', 's')
    + thin(430, 110, 430, 500, INK, 8) + thin(650, 110, 650, 500, INK, 8) + ''.join(thin(430, y, 650, y, BROWN, 10) + T(395, y + 7, str(n), 't') for n, y in ((1, 470), (2, 380), (3, 310), (4, 260)))
    + circ(540, 362, 14, BLUE) + circ(540, 292, 14, 'none') + path('M540,306 L540,346', 'none') + wave(560, 350, 760, 220) + T(690, 200, 'light', 's')
    + T(540, 540, 'rungs are not evenly spaced', 's'))
put(U, 'expl.12', title('Two ways to picture an atom') + CLOUD
    + ''.join(circ(200, 300, r, 'none').replace('class="o"', 'class="o" style="stroke-width:3"') for r in (60, 110)) + cluster(200, 300, 4, 8, RG) + ''.join(circ(*pol(200, 300, r, d), 8, BLUE) for r, d in ((60, 40), (110, 200), (110, 80)))
    + thin(90, 190, 310, 410, '#c0392b', 5) + thin(310, 190, 90, 410, '#c0392b', 5) + T(200, 500, 'simple model', 't') + T(200, 530, 'neat rings: too tidy', 's')
    + cloud(600, 300, 140) + circ(600, 300, 7, RED) + T(600, 500, 'cloud model', 't') + T(600, 530, 'where the electron may be', 's'))
put(U, 'expl.14', title('Atoms touch at the cloud edges') + CLOUD + cloud(240, 300, 165) + cloud(560, 300, 165) + circ(240, 300, 6, RED) + circ(560, 300, 6, RED)
    + thin(246, 300, 554, 300, INK, 3) + T(400, 285, 'nuclei far apart', 's') + arrow(400, 440, 400, 332) + T(400, 480, 'the edges just touch', 's'))
put(U, 'expl.15', title('Alpha decay: a new atom is made') + cluster(170, 300, 22, 11, RG) + T(170, 450, 'uranium-238', 't') + T(170, 482, 'before', 's') + arrow(300, 300, 400, 300)
    + cluster(500, 340, 18, 11, RG) + T(500, 450, 'thorium-234', 't') + T(500, 482, 'after', 's') + cluster(690, 180, 4, 11, lambda k: RED if k < 2 else GREY) + wave(560, 240, 640, 205, BLUE, 4, 20)
    + T(690, 120, 'alpha particle', 's') + T(400, 560, '(only a few balls are drawn)', 's'))
put(U, 'expl.17', title('Inside a proton') + circ(400, 310, 190, '#fbd3dd') + circ(320, 380, 30, RED) + circ(480, 380, 30, RED) + circ(400, 240, 30, BLUE)
    + spring(350, 380, 450, 380) + spring(335, 352, 385, 268) + spring(465, 352, 415, 268)
    + T(320, 440, 'up', 's') + T(480, 440, 'up', 's') + T(400, 195, 'down', 's') + T(400, 570, 'three quarks held by springy lines', 's'))
bl, lp, rp = bal(400, 250, 5, 240)
put(U, 'expl.18', title('Where a proton gets its weight') + bl + ''.join(circ(lp[0] + dx, lp[1] - 8, 7, c) for dx, c in ((-24, RED), (0, RED), (24, BLUE)))
    + circ(rp[0], rp[1] - 56, 56, '#fbd3dd') + circ(rp[0] - 20, rp[1] - 40, 9, RED) + circ(rp[0] + 20, rp[1] - 40, 9, RED) + circ(rp[0], rp[1] - 74, 9, BLUE)
    + T(lp[0], 120, 'three quarks', 's') + T(rp[0], 120, 'one proton', 's') + T(400, 540, 'the rest is energy', 't') + T(400, 576, 'quark weights add up to about 1%', 's'))
put(U, 'expl.19', title('Electron meets positron') + circ(140, 170, 18, BLUE) + circ(660, 170, 18, RED) + arrow(180, 170, 340, 170) + arrow(620, 170, 460, 170) + T(140, 220, 'electron', 's') + T(660, 220, 'positron', 's') + T(400, 150, 'before', 't')
    + poly([(400, 380), (415, 420), (455, 430), (420, 450), (430, 490), (400, 465), (370, 490), (380, 450), (345, 430), (385, 420)], YEL) + wave(385, 440, 130, 340) + wave(415, 440, 670, 540) + T(400, 560, 'two flashes of light fly apart', 's') + T(400, 340, 'after', 't'))
put(U, 'expl.20', title('Boxes inside boxes') + rect(50, 90, 700, 480, '#fff', 20) + T(100, 128, 'atom', 't', 'start') + rect(120, 150, 560, 390, '#ffe9c2', 20) + T(165, 188, 'nucleus', 't', 'start')
    + rect(190, 210, 420, 310, '#fbd3dd', 20) + T(235, 248, 'proton', 't', 'start') + rect(260, 270, 280, 230, '#cfe9f7', 16) + T(300, 306, 'quark', 't', 'start')
    + rect(310, 340, 180, 130, '#c9a06a', 10) + rect(300, 322, 200, 30, '#a9794a', 8) + T(400, 438, '?', 't').replace('class="t"', 'class="t" style="font-size:60px"'))

# ---------- Molecules ----------
U = 'sci.the-very-small.molecules.L4'
def stick_ball(x, y, col, n, r=40):
    return ''.join(thin(x, y, x + 75 * math.cos(math.radians(a)), y + 75 * math.sin(math.radians(a)), INK, 7) + circ(round(x + 75 * math.cos(math.radians(a))), round(y + 75 * math.sin(math.radians(a))), 6, INK) for a in [-90 + 360 * k / n + (45 if n == 2 else 0) for k in range(n)]) + circ(x, y, r, col)
put(U, 'expl.0', title('One water molecule') + wm(400, 220, 1.3, 0, True) + T(400, 470, 'H₂O', 't').replace('class="t"', 'class="t" style="font-size:64px"') + T(400, 530, 'two hydrogens and one oxygen', 's'))
put(U, 'expl.2', title('Sticks show how many bonds') + ''.join(stick_ball(x, 250, c, n) + T(x, 420, a, 't') + T(x, 452, f'{n} stick' + ('s' if n > 1 else ''), 's') for x, c, n, a in ((130, '#fff', 1, 'hydrogen'), (320, RED, 2, 'oxygen'), (510, BLUE, 3, 'nitrogen'), (690, '#3a3a45', 4, 'carbon'))) + T(400, 540, 'each stick joins one atom to another', 's'))
put(U, 'expl.3', title('A water molecule has two sides') + wm(400, 230, 1.3) + T(400, 224, '−', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(400, 118, 'oxygen side: slightly −', 's') + ''.join(T(400 + dx, 335, '+', 't').replace('class="t"', 'class="t" style="font-size:60px"') for dx in (-107, 107)) + T(400, 430, 'hydrogen sides: slightly +', 's') + T(400, 490, 'a small pull, like tiny magnets', 's'))
oil = ''.join(thin(400 + 78 * math.cos(math.radians(a)), 320 + 78 * math.sin(math.radians(a)), 400 + 122 * math.cos(math.radians(a)), 320 + 122 * math.sin(math.radians(a)), INK, 5) + circ(round(400 + 134 * math.cos(math.radians(a))), round(320 + 134 * math.sin(math.radians(a))), 12, ORG) for a in range(0, 360, 20))
put(U, 'expl.5', title('Soap lifts oil into water') + circ(400, 320, 100, YEL) + oil + T(400, 328, 'oil', 't') + T(400, 520, 'tails love oil, heads love water', 's') + T(400, 560, 'so the oil breaks into tiny drops', 's'), '#cfe9f7')

ring = [(round(220 + 110 * math.cos(math.radians(a))), round(300 + 110 * math.sin(math.radians(a)))) for a in range(-90, 270, 60)]
def flake(x, y):
    return ''.join(f'<g transform="translate({x} {y}) rotate({a})">' + thin(0, 0, 0, -110, '#5fb3e6', 8) + thin(0, -60, -28, -88, '#5fb3e6', 6) + thin(0, -60, 28, -88, '#5fb3e6', 6) + '</g>' for a in range(0, 360, 60))
put(U, 'expl.6', title('Ice: rings with a hollow') + ''.join(thin(*ring[k], *ring[(k + 1) % 6], INK, 4).replace('<line', '<line stroke-dasharray="3 8"') for k in range(6)) + ''.join(circ(x, y, 24, RED) + circ(x - 14, y + 22, 11, '#fff') + circ(x + 14, y + 22, 11, '#fff') for x, y in ring)
    + T(220, 305, 'hollow', 's') + T(220, 470, 'six water molecules', 's') + T(220, 498, 'joined by dotted pulls', 's') + flake(590, 300) + T(590, 470, 'six arms,', 's') + T(590, 498, 'from the six-sided rings', 's'))
def ball(x, y, c, r=30): return circ(x, y, r, c)
put(U, 'expl.7', title('Four ways atoms are arranged') + rect(30, 80, 360, 230, '#fff', 14) + rect(410, 80, 360, 230, '#fff', 14) + rect(30, 330, 360, 230, '#fff', 14) + rect(410, 330, 360, 230, '#fff', 14)
    + ''.join(ball(110 + 44 * i, 120 + 44 * j, '#4aa3df' if (i + j) % 2 else '#7ab648', 17) for i in range(5) for j in range(4)) + T(210, 298, 'salt: two kinds, in a cube', 's')
    + ''.join(ball(450 + 40 * i + 20 * (j % 2), 120 + 34 * j, '#d9843a', 17) for i in range(7) for j in range(4)) + T(590, 298, 'copper: one kind, a block', 's')
    + ''.join(thin(120 + 60 * i, 370, 120 + 60 * i, 490, INK, 4) for i in range(5)) + ''.join(thin(120, 370 + 40 * j, 360, 370 + 40 * j, INK, 4) for j in range(4)) + ''.join(ball(120 + 60 * i, 370 + 40 * j, '#3a3a45', 13) for i in range(5) for j in range(4)) + T(210, 540, 'diamond: each links to four', 's')
    + ''.join(ball(x, y, '#bfa0e0', 18) for x, y in ((470, 400), (560, 450), (660, 380), (700, 480), (500, 500), (610, 360))) + T(590, 540, 'argon: single atoms', 's'))
def o2(x, y, s=1): return sc(thin(-30, -8, 30, -8, INK, 8) + thin(-30, 8, 30, 8, INK, 8) + circ(-40, 0, 36, RED) + circ(40, 0, 36, RED), x, y, s)
put(U, 'expl.8', title('Same atoms, different molecule') + sc(thin(-60, 0, 0, -50, INK, 9) + thin(0, -50, 60, 0, INK, 9) + circ(-70, 10, 36, RED) + circ(0, -55, 36, RED) + circ(70, 10, 36, RED), 560, 280) + o2(190, 280, 1.2)
    + T(190, 400, 'O₂', 't') + T(190, 436, 'oxygen: two atoms', 's') + T(190, 466, 'we breathe it', 's') + T(560, 400, 'O₃', 't') + T(560, 436, 'ozone: three atoms', 's') + T(560, 466, 'a different gas', 's') + T(400, 540, 'only the number of atoms differs', 's'))
def h2(x, y): return thin(x - 18, y, x + 18, y, INK, 8) + circ(x - 18, y, 17, '#fff') + circ(x + 18, y, 17, '#fff')
put(U, 'expl.9', title('Atoms are rearranged, none lost') + h2(110, 220) + h2(110, 330) + sc(thin(-30, 0, 30, 0, INK, 8) + circ(-30, 0, 31, RED) + circ(30, 0, 31, RED), 110, 440)
    + arrow(260, 330, 410, 330) + wm(560, 270, .5) + wm(560, 430, .5) + T(110, 530, 'hydrogen + oxygen', 's') + T(560, 530, 'water', 's') + T(400, 575, '4 white and 2 red balls on both sides', 's'))

put(U, 'expl.12', title('One molecule, three pictures') + T(140, 300, 'H₂O', 't').replace('class="t"', 'class="t" style="font-size:64px"') + T(140, 480, 'the letters', 's')
    + wm(400, 270, .8) + T(400, 480, 'balls and sticks', 's')
    + ''.join(circ(x, y, r, c).replace('class="o"', 'class="o" style="stroke-dasharray:6 6" opacity=".85"') for x, y, r, c in ((660, 255, 64, RED), (595, 305, 46, '#fff'), (725, 305, 46, '#fff'))) + ''.join(thin(x, 205 + dy, x + 22, 205 + dy, GREY, 4) for x, dy in ((520, 0), (520, 30), (520, 60)))
    + T(660, 480, 'overlapping, fuzzy, moving', 's'))
def carbons(n, x, y):
    """A chain of n black carbon balls with white hydrogens round them, centred on (x, y)."""
    xs = [x + (i - (n - 1) / 2) * 48 for i in range(n)]
    b = ''.join(thin(a, y, a + 48, y, INK, 6) for a in xs[:-1]) + ''.join(thin(a, y, a + dx, y + dy, INK, 5) + circ(a + dx, y + dy, 11, '#fff') for a in xs for dx, dy in ((-14, -34), (14, -34), (-14, 34), (14, 34)))
    if n > 1: b += thin(xs[0], y, xs[0] - 38, y, INK, 5) + circ(xs[0] - 38, y, 11, '#fff') + thin(xs[-1], y, xs[-1] + 38, y, INK, 5) + circ(xs[-1] + 38, y, 11, '#fff')
    return b + ''.join(circ(a, y, 20, '#3a3a45') for a in xs)
def benzene(x, y):
    pts = [pol(x, y, 46, k * 60) for k in range(6)]
    return ''.join(thin(*pts[k], *pts[(k + 1) % 6], INK, 6) for k in range(6)) + ''.join(thin(*p, *pol(x, y, 82, k * 60), INK, 5) + circ(*pol(x, y, 82, k * 60), 11, '#fff') for k, p in enumerate(pts)) + ''.join(circ(*p, 18, '#3a3a45') for p in pts)
put(U, 'expl.14', title('Carbon builds chains and rings') + carbons(1, 90, 190) + carbons(2, 250, 190) + carbons(3, 450, 190) + carbons(4, 670, 190)
    + T(90, 290, 'methane', 's') + T(250, 290, 'ethane', 's') + T(450, 290, 'propane', 's') + T(670, 290, 'butane', 's') + benzene(400, 450) + T(400, 575, 'six carbons closed into a ring: benzene', 's'))
put(U, 'expl.18', title('A speck jostled by unseen molecules') + wl([(180, 460), (230, 410), (210, 350), (290, 330), (330, 380), (380, 310), (420, 340), (410, 300)], '#e8593b', 4)
    + ''.join(circ(x, y, 7, '#7cc4ee') + thin(x, y, x + dx, y + dy, '#7cc4ee', 4) for x, y, dx, dy in ((330, 200, 30, 25), (500, 230, -30, 20), (530, 330, -35, 0), (500, 430, -28, -22), (410, 490, 0, -30), (300, 470, 28, -22), (250, 260, 28, 25), (270, 380, 30, 5), (560, 220, -25, 30), (190, 330, 30, 10), (360, 160, 18, 28), (620, 400, -30, -10)))
    + circ(410, 300, 40, '#9b7653') + T(410, 306, 'speck', 's') + T(410, 560, 'the zigzag path shows the pushes', 's') + T(650, 300, 'water', 's') + T(650, 326, 'molecules', 's') + T(650, 352, '(far too small', 's') + T(650, 378, 'to see)', 's'))

# ---------- The nucleus ----------
U = 'sci.the-very-small.nucleus.L4'
put(U, 'expl.0', title('Same element, different weight') + cluster(230, 300, 12, 14, lambda k: RED if k % 2 == 0 else GREY) + T(230, 450, 'carbon-12', 't') + T(230, 482, '6 red + 6 grey', 's')
    + cluster(570, 300, 14, 14, lambda k: RED if k < 12 and k % 2 == 0 else GREY) + T(570, 450, 'carbon-14', 't') + T(570, 482, '6 red + 8 grey', 's') + T(400, 556, 'carbon-14 is the one that slowly changes', 's'))
put(U, 'expl.3', title('What stops each ray') + el(70, 300, 50, 42, '#8f8f98') + T(70, 380, 'rock', 's') + rect(250, 110, 10, 380, '#fff', 2) + rect(410, 110, 14, 380, '#c9ced8', 2) + rect(560, 110, 150, 380, '#7f8794', 6)
    + arrow(120, 170, 243, 170) + arrow(120, 300, 403, 300) + arrow(120, 430, 553, 430) + dashed([(565, 430), (640, 430)], INK, 4)
    + T(180, 150, 'alpha', 's') + T(260, 280, 'beta', 's') + T(340, 410, 'gamma', 's') + T(255, 530, 'paper', 's') + T(417, 530, 'thin metal', 's') + T(635, 530, 'thick block', 's'))
steps = 'M170,150 ' + ''.join(f'H{170 + 34 * (i + 1)} V{150 + 24 * (i + 1)} ' for i in range(14)) + 'V540 H170Z'
put(U, 'expl.4', title('Uranium steps down to lead') + path(steps, '#c9a06a') + rect(20, 94, 150, 56, '#f2c14e') + T(95, 130, 'uranium-238', 's') + rect(650, 430, 140, 56, '#8f8f98') + T(720, 465, 'lead-206', 's')
    + ''.join(circ(187 + 34 * i, 128 + 24 * i, 7, BLUE) for i in range(14)) + T(400, 575, '14 small steps; a tiny particle leaves at each', 's'))
put(U, 'expl.5', title('Half is left after each half-life') + thin(70, 470, 740, 470, INK, 4) + ''.join(rect(110 + 130 * i, 470 - 5 * v, 90, 5 * v, ORG, 4) + T(155 + 130 * i, 458 - 5 * v, str(v), 't') + T(155 + 130 * i, 510, str(i), 's') for i, v in enumerate((64, 32, 16, 8, 4))) + T(400, 560, 'number of half-lives gone', 's'))
put(U, 'expl.11', title('An hourglass that runs for thousands of years') + poly([(440, 110), (600, 110), (600, 126), (440, 126)], '#c9a06a') + poly([(440, 490), (600, 490), (600, 506), (440, 506)], '#c9a06a')
    + poly([(450, 126), (590, 126), (524, 300), (516, 300)], '#e8f4fb') + poly([(516, 300), (524, 300), (590, 490), (450, 490)], '#e8f4fb') + poly([(470, 150), (570, 150), (520, 250)], YEL) + poly([(480, 490), (560, 490), (520, 430)], '#8fb0e8') + thin(520, 270, 520, 430, YEL, 4)
    + arrow(330, 200, 480, 190) + T(250, 190, 'carbon-14', 't') + arrow(330, 450, 480, 465) + T(250, 460, 'nitrogen', 't')
    + poly([(60, 430), (110, 390), (150, 420), (130, 470), (70, 475)], '#2b2b33') + poly([(130, 470), (170, 450), (210, 480), (180, 500), (140, 495)], '#3a3a45') + T(130, 530, 'charcoal', 's') + T(520, 560, 'half the carbon-14 is gone in about 5,700 years', 's'))
bl, lp, rp = bal(400, 250, -3, 240)
put(U, 'expl.13', title('The pieces weigh a little less') + bl + cluster(lp[0], lp[1] - 52, 12, 8, RG) + cluster(rp[0] - 40, rp[1] - 36, 6, 8, RG) + cluster(rp[0] + 40, rp[1] - 36, 6, 8, RG)
    + poly([(560, 110), (580, 150), (625, 160), (590, 185), (600, 230), (560, 205), (520, 230), (530, 185), (495, 160), (540, 150)], YEL) + T(lp[0], lp[1] + 45, 'one large nucleus', 's') + T(rp[0], rp[1] + 45, 'two pieces', 's') + T(400, 520, 'the missing weight leaves as energy', 's'))
put(U, 'expl.14', title('A nucleus splits in two') + circ(40, 300, 12, GREY) + arrow(60, 300, 100, 300) + circ(190, 300, 70, '#9ad0f2') + T(190, 410, 'a neutron hits', 's') + arrow(270, 300, 310, 300)
    + el(400, 300, 100, 58, '#9ad0f2') + path('M340,245 Q400,285 460,245', 'none') + path('M340,355 Q400,315 460,355', 'none') + T(400, 410, 'it wobbles and pinches', 's') + arrow(515, 300, 550, 300)
    + circ(620, 300, 46, '#9ad0f2') + circ(720, 300, 46, '#9ad0f2') + ''.join(circ(x + dx, y + dy, 10, GREY) + thin(x, y, x + dx, y + dy, INK, 4) for x, y, dx, dy in ((670, 220, 20, -30), (670, 390, 20, 30), (770, 230, 0, -30))) + T(670, 470, 'two pieces and', 's') + T(670, 498, '3 neutrons fly out', 's'))
put(U, 'expl.18', title('Making light inside the Sun') + circ(200, 320, 170, ORG) + circ(200, 320, 70, '#fff0a0') + T(200, 328, 'core', 't') + dashed([(260, 280), (400, 130)], INK, 3) + dashed([(250, 370), (400, 440)], INK, 3)
    + rect(400, 130, 370, 310, '#fff', 14) + T(585, 168, 'in the core', 't') + cluster(480, 290, 4, 13, lambda k: RED) + T(480, 360, '4 hydrogen', 's') + arrow(540, 290, 600, 290) + cluster(680, 270, 4, 13, lambda k: RED if k < 2 else GREY) + T(680, 340, '1 helium', 's')
    + wave(660, 360, 740, 420) + T(670, 425, 'light', 's') + T(585, 475, '(in several steps)', 's'))
U = 'sci.the-very-small.light-wave-or-packet.L4'
put(U, 'expl.10', title('Colour, not brightness, frees electrons') + rect(30, 440, 340, 60, '#a8afbd', 8) + rect(430, 440, 340, 60, '#a8afbd', 8) + T(200, 535, 'metal', 's') + T(600, 535, 'metal', 's')
    + wave(130, 230, 190, 410, '#8a4fe0', 12, 24, 11) + circ(290, 330, 13, BLUE) + arrow(215, 430, 276, 350) + T(200, 150, 'one violet packet', 's') + T(290, 295, 'electron out', 's')
    + ''.join(wave(470 + 50 * i, 260, 490 + 50 * i, 420, RED, 6, 22, 4) for i in range(5)) + T(600, 150, 'many red packets', 's') + T(600, 190, 'no electron freed', 's'))

# ---------- Waste ----------
U = 'sci.waste.reduce-reuse-recycle.L4'
def books(x, base, n, w=150): return ''.join(rect(x, base - 20 * (i + 1), w, 20, (BLUE, ORG, GREEN, PINK)[i % 4], 3) for i in range(n))
put(U, 'expl.2', title('Write on both sides, use half the paper') + books(120, 480, 12) + books(500, 480, 6) + T(195, 530, 'one side only', 's') + T(575, 530, 'both sides', 's') + T(195, 130, '12 notebooks', 's') + T(575, 290, '6 notebooks', 's'))
put(U, 'expl.12', title('Where plastic waste goes (per 100)') + ''.join(rect(60 + 40 * (k % 10), 100 + 40 * (k // 10), 36, 36, GREEN if k < 9 else ORG if k < 21 else GREY, 3) for k in range(100))
    + rect(500, 150, 36, 36, GREEN, 3) + T(550, 178, '9 recycled', 's', 'start') + rect(500, 220, 36, 36, ORG, 3) + T(550, 248, '12 burned', 's', 'start') + rect(500, 290, 36, 36, GREY, 3) + T(550, 318, '79 dumped', 's', 'start') + T(630, 400, 'each square =', 's') + T(630, 428, '1 of every 100', 's'))
tote = poly([(-50, -30), (50, -30), (60, 50), (-60, 50)], '#e8d9a8') + path('M-30,-30 Q0,-90 30,-30', 'none')
bl, lp, rp = bal(400, 250, 0, 240)
put(U, 'expl.4', title('One cotton bag = about 130 plastic bags') + bl + sc(tote, lp[0], lp[1] - 50) + ''.join(rect(rp[0] - 70 + 24 * (k % 6) + 6 * (k // 6 % 2), rp[1] - 22 - 22 * (k // 6), 38, 18, '#fff', 3) for k in range(24)) + T(lp[0], 135, 'one cotton bag', 's') + T(rp[0], 135, 'about 130 thin bags', 's') + T(400, 520, 'if the cotton bag is used 130 times', 's') + T(400, 552, 'it beats them all', 's'))

# ---------- Climate ----------
U = 'sci.weather.climate-change.L4'
put(U, 'expl.1', title('Five years of rain in one place') + ''.join(rect(100 + 120 * i, 460 - 3 * v, 60, 3 * v, '#fff', 8) + rect(104 + 120 * i, 460 - 3 * v + 4, 52, 3 * v - 8, BLUE, 5) + T(130 + 120 * i, 452 - 3 * v - 12, str(v), 't') + T(130 + 120 * i, 500, f'year {i + 1}', 's') for i, v in enumerate((60, 20, 45, 80, 45)))
    + dashed([(60, 310), (740, 310)], RED, 5) + T(740, 296, 'average 50', 's', 'end') + T(400, 560, 'rain in July, in millimetres', 's'))
mum = (24, 25, 27, 29, 30, 29, 27, 27, 27, 28, 27, 25); nag = (21, 24, 29, 34, 36, 32, 27, 27, 27, 26, 23, 20)
cy = lambda t: 480 - (t - 15) * 14
put(U, 'expl.3', title('Sea keeps Mumbai steady; Nagpur swings') + thin(90, 100, 90, 480, INK, 3) + thin(90, 480, 740, 480, INK, 3) + ''.join(thin(90, cy(t), 740, cy(t), GREY, 2) + T(80, cy(t) + 7, str(t), 's', 'end') for t in (20, 30, 40))
    + wl([(110 + 54 * i, cy(t)) for i, t in enumerate(mum)], BLUE, 7) + wl([(110 + 54 * i, cy(t)) for i, t in enumerate(nag)], RED, 7) + ''.join(T(110 + 54 * i, 512, m, 's') for i, m in enumerate('JFMAMJJASOND'))
    + T(640, 190, 'Nagpur, far inland', 's', 'end').replace('x="640"', 'x="400"') + T(520, 300, 'Mumbai, by the sea', 's') + T(120, 80, '°C, monthly average', 's', 'start') + T(400, 560, 'months of the year', 's'))
def mountain_shadow(uid):
    put(uid, 'expl.5', title('Mountains make a rain shadow') + rect(-10, 440, 200, 170, '#7cc4ee', 0) + rect(190, 440, 490, 170, '#7a9a4a', 0) + rect(680, 440, 140, 170, '#c9a06a', 0) + poly([(190, 440), (430, 130), (680, 440)], '#8a8f6a')
        + barrow(40, 430, 250, 270, BLUE, 22) + cloudy(300, 215, .9, '#cfd6e0') + ''.join(drop(x, y, .7) for x, y in ((250, 305), (292, 275), (334, 245)))
        + barrow(510, 160, 610, 305, '#e8a84a', 20) + T(110, 530, 'wet wind', 's') + T(300, 565, 'heavy rain', 's') + T(540, 120, 'dry air sinks', 's') + T(745, 540, 'rain shadow', 's'))
mountain_shadow(U)
mountain_shadow('sci.weather.monsoon-and-oceans.L4')

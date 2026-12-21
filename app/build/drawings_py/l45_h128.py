"""Code-drawn diagrams for Science units: molecules L5, quantum L5, unfinished theories L5, waves of matter L5.
python3 app/build/drawings_py/l45_h128.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, ant, INK

M, Q, U, W = ('sci.the-very-small.' + n + '.L5' for n in ('molecules', 'quantum', 'unfinished-theories', 'waves-of-matter'))
out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, BROWN, PURP = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#9aa0ab', '#f28c28', '#f4a6b8', '#bfe3f5', '#a9794a', '#6f7be8'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none'): return f'<path class="o" d="{d}" fill="{f}"/>'
def thin(x1, y1, x2, y2, col=INK, w=3, dash=False):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (' stroke-dasharray="8 7"' if dash else '') + '/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def wl(pts, col=INK, w=5, dash=False):
    return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (' stroke-dasharray="9 8"' if dash else '') + '/>'
def sine(x0, y0, L, amp, wlen, ph=0): return [(x0 + i, y0 - amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, 4)]
def ball(x, y, r, f, lab='', ghost=False):
    return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}"' + (' fill-opacity=".5" stroke-dasharray="7 6"' if ghost else '') + '/>' + (T(x, y + 8, lab) if lab else '')
def stick(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 16) + thin(x1, y1, x2, y2, '#d9d9de', 8)
def grass(y): return rect(-10, y, 820, 620 - y, '#9cc86a', 0)

# ---------- molecules ----------
def water(cx, cy, k=1.0, pairs=False, ang=False):
    dx, dy = 95 * k, 74 * k
    b = stick(cx, cy, cx - dx, cy + dy) + stick(cx, cy, cx + dx, cy + dy)
    if ang: b += f'<path d="M{cx - 38 * k:.0f},{cy + 29 * k:.0f} A48,48 0 0 0 {cx + 38 * k:.0f},{cy + 29 * k:.0f}" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="6 5"/>'
    b += ball(cx, cy, 48 * k, RED, 'O') + ball(cx - dx, cy + dy, 32 * k, '#fff', 'H') + ball(cx + dx, cy + dy, 32 * k, '#fff', 'H')
    if pairs:
        for sx in (-1, 1): b += dot(cx + sx * 26 * k, cy - 78 * k, 8, BLUE) + dot(cx + sx * 26 * k + 22, cy - 70 * k, 8, BLUE)
    return b
TETRA = ((0, -150), (-150, 90), (150, 90), (45, 175))
def methane(cx, cy, edges=False):
    b = ''
    if edges:
        for i, j in ((0, 1), (0, 2), (0, 3), (1, 3), (2, 3)): b += thin(cx + TETRA[i][0], cy + TETRA[i][1], cx + TETRA[j][0], cy + TETRA[j][1], '#2a7fb5', 5)
        b += thin(cx - 150, cy + 90, cx + 150, cy + 90, '#2a7fb5', 5, True)
    for x, y in TETRA: b += stick(cx, cy, cx + x, cy + y)
    return b + ball(cx, cy, 42, GREY, 'C') + ''.join(ball(cx + x, cy + y, 30, '#fff', 'H') for x, y in TETRA)
def co2(cx, cy, k=1.0):
    b = ''.join(thin(cx, cy + oy, cx + sx * 135 * k, cy + oy, INK, 6) for sx in (-1, 1) for oy in (-9, 9))
    return b + ball(cx, cy, 40 * k, GREY, 'C') + ball(cx - 135 * k, cy, 42 * k, RED, 'O') + ball(cx + 135 * k, cy, 42 * k, RED, 'O')
def salt(uid, key, ttl):
    b = ''.join(thin(200 + 70 * i, 150, 200 + 70 * i, 500, INK, 4) + thin(200, 150 + 70 * i, 550, 150 + 70 * i, INK, 4) for i in range(6))
    b += ''.join(circ(200 + 70 * i, 150 + 70 * j, 23, PINK if (i + j) % 2 else SKY) for i in range(6) for j in range(6))
    put(uid, key, title(ttl) + b + circ(240, 565, 11, PINK) + T(260, 573, 'sodium', 's', 'start') + circ(430, 565, 11, SKY) + T(450, 573, 'chlorine', 's', 'start'))

put(M, 'term.0', title('One water molecule') + water(400, 230, 1.4) + T(400, 520, 'H₂O: 2 hydrogen, 1 oxygen', 't'))
put(M, 'expl.0', title('Water: a drop and one molecule') + g(path('M0,-90 C50,-20 70,20 70,50 A70,70 0 0 1 -70,50 C-70,20 -50,-20 0,-90Z', BLUE), 170, 280, 1.3)
    + arrow(280, 290, 400, 290) + T(340, 270, 'zoom in') + water(560, 230, 1.15) + T(560, 450, 'oxygen: large, red') + T(560, 485, 'hydrogen: small, white'))
put(M, 'term.1', title('Methane: 5 atoms') + methane(400, 280) + T(400, 575, '1 carbon + 4 hydrogen atoms'))
put(M, 'term.6', title('Methane: 4 bonds') + methane(400, 280) + T(150, 150, 'a bond', 't') + arrow(190, 170, 285, 235) + T(400, 575, 'each stick joins carbon to hydrogen'))
put(M, 'term.11', title('A tetrahedron: 4 corners') + methane(400, 270, True) + T(400, 575, 'four faces, four corners, six edges'))
put(M, 'term.9', title('Lone pairs on water') + water(400, 300, 1.4, True) + T(400, 150, '2 lone pairs on oxygen', 't') + T(400, 540, 'blue dots: electrons not in a bond'))
put(M, 'term.12', title('The angle in water') + water(400, 200, 1.5, False, True) + T(400, 520, '104.5° between the two bonds', 't'))
put(M, 'term.10', title('Double bonds in carbon dioxide') + co2(400, 280, 1.3) + ''.join(T(400 + sx * 88, 410, 'double bond') + arrow(400 + sx * 88, 380, 400 + sx * 88, 305) for sx in (-1, 1))
    + T(400, 540, 'two lines = two bonds between a pair of atoms'))
put(M, 'term.16', title('Carbon dioxide, CO₂') + co2(400, 250, 1.3) + T(400, 420, 'one carbon, two oxygen atoms', 't')
    + ''.join(circ(260 + 95 * i, 500 - 8 * (i % 2), 14 + 3 * (i % 2), '#fff') for i in range(4)) + T(400, 580, 'a gas in the breath you breathe out'))
put(M, 'term.13', title('Degrees in a turn') + thin(100, 400, 700, 400, INK, 6) + f'<path d="M200,400 A200,200 0 0 1 600,400" fill="none" stroke="{RED}" stroke-width="8"/>'
    + thin(400, 400, 400, 200, BLUE, 6, True) + T(400, 300, '180°', 't') + T(400, 470, 'a straight line = half a turn', 't'))
def hexsheet():
    cs, ed = {}, ''
    for r in range(4):
        for c in range(7):
            cx, cy = 130 + 69.3 * c + (34.6 if r % 2 else 0), 170 + 60 * r
            pts = [(cx + 40 * math.sin(math.radians(60 * k)), cy - 40 * math.cos(math.radians(60 * k))) for k in range(6)]
            ed += f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="5"/>'
            for x, y in pts: cs[(round(x), round(y))] = 1
    return ed + ''.join(circ(x, y, 11, GREY) for x, y in cs)
put(M, 'term.19', title('Graphene: one sheet of carbon') + hexsheet() + T(400, 520, 'carbon atoms in a flat net of six-sided rings', 't'))
salt(M, 'term.32', 'Salt: atoms in neat rows')
salt(W, 'term.11', 'Salt: atoms in neat rows')
put(M, 'term.38', title('A marble on a ramp') + poly([(100, 220), (100, 500), (700, 500)], '#d9b98a') + ball(130, 190, 28, BLUE) + ball(620, 470, 28, BLUE) + thin(160, 215, 560, 450, GREY, 4, True)
    + T(130, 140, 'stored energy', 's', 'start') + T(600, 385, 'energy of movement', 's') + T(400, 560, 'rolling down turns stored energy into movement'))
put(M, 'term.2', title('A rubbed pen picks up paper') + el(380, 190, 190, 22, '#4a7fd8', -12)
    + ''.join(rect(210 + 70 * k, 330 + 12 * (k % 3), 36, 24, '#fff', 3) + thin(228 + 70 * k, 320, 228 + 70 * k, 250 + 30 * (k % 2), GREY, 3, True) * (k % 2 == 0) for k in range(6)) + T(400, 520, 'bits of paper jump up to the pen'))
put(M, 'term.14', title('Methane from a gobar-gas plant') + grass(430) + path('M120,430 A140,140 0 0 1 400,430 Z', '#d9d9de') + rect(120, 430, 280, 110, BROWN, 4) + T(260, 495, 'gobar and water', 's') + T(260, 400, 'methane gas collects', 's')
    + thin(260, 290, 260, 240, INK, 8) + thin(260, 240, 560, 240, INK, 8) + thin(560, 240, 560, 400, INK, 8) + rect(500, 400, 180, 50, '#6b6b78', 6) + path('M590,398 C570,360 590,350 590,330 C620,350 620,375 590,398Z', ORG) + T(590, 485, 'stove flame', 's'))

# ---------- shared wave and quantum scenes ----------
def wavelength(uid, key):
    put(uid, key, title('A wave and its wavelength') + wl(sine(80, 290, 640, 70, 220, math.pi / 2), BLUE, 6) + thin(80, 290, 720, 290, GREY, 2)
        + thin(300, 190, 520, 190, INK, 4) + thin(300, 175, 300, 205, INK, 4) + thin(520, 175, 520, 205, INK, 4) + T(410, 165, 'wavelength', 't') + T(410, 450, 'the gap between two crests', 't'))
def coin(uid, key, lab):
    put(uid, key, title('A coin in the air') + el(400, 240, 110, 38, YEL, -10) + T(400, 250, 'H', 't') + T(400, 400, lab, 't') + T(400, 450, 'heads or tails: equal chances'))
def wave_rider(uid, key):
    put(uid, key, title('A dot riding on a wave') + wl(sine(60, 300, 680, 70, 200), BLUE, 7) + circ(210, 300 - 70 * math.sin(2 * math.pi * 150 / 200), 20, RED) + T(210, 160, 'a dot', 't') + T(400, 480, 'the wave guides where the dot may go'))
def hill(uid, key, ttl, note, copy):
    put(uid, key, title(ttl) + path('M80,450 L300,450 Q400,200 500,450 L720,450 L720,520 L80,520Z', '#b99a6a') + ball(180, 420, 30, BLUE) + arrow(220, 400, 290, 400)
        + (ball(640, 420, 30, SKY, '', True) + T(640, 365, 'faint copy') if copy else '') + T(400, 150, note, 's'))
def pair_photons(uid, key, ttl):
    put(uid, key, title(ttl) + circ(150, 300, 18, YEL) + circ(650, 300, 18, YEL) + thin(170, 300, 630, 300, INK, 4, True) + T(400, 280, 'one linked pair', 't') + T(150, 360, 'photon A') + T(650, 360, 'photon B') + T(400, 470, 'far apart, results still match', 's'))
def string_shapes(uid, key, ttl):
    b = ''
    for n, (lab, y) in enumerate((('electron', 150), ('photon', 300), ('graviton?', 450)), 1):
        b += thin(120, y, 560, y, GREY, 2) + wl([(120 + i, y - 30 * math.sin(math.pi * n * i / 440)) for i in range(0, 441, 6)], RED, 6) + circ(120, y, 9, '#d9d9de') + circ(560, y, 9, '#d9d9de') + T(585, y + 8, lab, 't', 'start')
    put(uid, key, title(ttl) + b)
def torch(uid, key):
    put(uid, key, title('A torch beam: one photon at a time') + path('M80,250 L230,215 L230,345 L80,310Z', '#d9d9de') + path('M230,215 L300,170 L300,390 L230,345Z', '#fff3b8')
        + ''.join(circ(330 + 48 * k, 280 + 8 * math.sin(k * 2), 9, YEL) for k in range(9)) + T(500, 440, 'each dot: one photon', 't') + T(500, 500, 'a beam is a stream of equal packets'))
def water_v(uid, key):
    put(uid, key, title('Three atoms in a V') + water(400, 220, 1.5) + T(400, 520, 'one large oxygen, two small hydrogen', 't'))
def fringe_screen(x, y, w, h, n, seed):
    rnd = random.Random(seed); b = rect(x, y, w, h, '#1f2440', 6); k = 0
    while k < n:
        px, py = rnd.random(), rnd.random()
        if rnd.random() < math.cos(px * 9 * math.pi) ** 2:
            b += f'<circle cx="{x + 5 + px * (w - 10):.0f}" cy="{y + 5 + py * (h - 10):.0f}" r="{2 if n > 1500 else 3.4}" fill="#ffd84a"/>'; k += 1
    return b
def rope(uid, key, ttl):
    put(uid, key, title(ttl) + thin(60, 150, 740, 150, INK, 4) + T(400, 120, 'from far: a thin line', 's') + circ(400, 390, 120, '#fff') + circ(400, 390, 55, '#c9a56a')
        + f'<circle cx="400" cy="390" r="82" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + g(ant(), 400, 310, .3, 0) + T(400, 560, 'from close: an ant can walk round the rope', 's'))

wavelength(Q, 'term.5'); wavelength(W, 'term.6')
coin(Q, 'term.7', '1 in 2'); coin(W, 'term.22', '1/2')
wave_rider(Q, 'term.18'); wave_rider(W, 'term.38')
hill(Q, 'term.25', 'A ball and a hill', 'quantum: a small chance to turn up on the far side', True)
hill(W, 'term.28', 'A marble rolls at a hill', 'not enough push: the marble would roll back', False)
pair_photons(Q, 'term.38', 'Two photons, far apart'); pair_photons(U, 'term.21', 'A pair of photons, still linked')
string_shapes(Q, 'term.29', 'One string, three shapes'); string_shapes(U, 'term.16', 'One string, three shapes'); string_shapes(U, 'expl.9', 'One veena string, three shapes')
torch(Q, 'term.1'); torch(U, 'term.15')
water_v(Q, 'term.34'); water_v(U, 'term.37')
rope(U, 'term.19', 'A rope: near and far'); rope(U, 'expl.11', 'A clothes line, near and far')

put(Q, 'expl.0', title('Green light: wave and stream of photons') + wl(sine(40, 230, 330, 55, 90), GREEN, 7) + T(205, 340, 'a smooth wave', 't') + thin(400, 100, 400, 480, GREY, 2, True)
    + ''.join(circ(440 + 36 * k, 230, 11, GREEN) for k in range(9)) + T(600, 340, 'a stream of equal dots', 't') + T(600, 380, 'each dot is one photon', 's') + T(400, 540, 'two ways to picture the same light', 's'))
put(Q, 'term.12', title('Two photons from one crystal') + rect(350, 250, 100, 100, '#c7e8f0', 10) + T(400, 308, 'crystal') + thin(50, 300, 350, 300, GREEN, 6) + T(190, 270, 'laser')
    + arrow(450, 290, 640, 150) + arrow(450, 310, 640, 450) + circ(690, 130, 18, YEL) + circ(690, 470, 18, YEL) + thin(690, 150, 690, 450, INK, 3, True) + T(660, 300, 'a pair', 's', 'end'))
put(Q, 'term.27', title('Electron and positron: a mirror pair') + thin(400, 130, 400, 480, INK, 4, True) + ball(250, 300, 70, SKY) + T(250, 318, '−', 't') + ball(550, 300, 70, PINK) + T(550, 318, '+', 't')
    + T(250, 430, 'electron', 't') + T(550, 430, 'positron', 't') + T(400, 540, 'same mass, opposite charge'))
put(Q, 'term.20', title('A bit and a qubit') + rect(100, 200, 140, 90, '#fff', 12) + T(170, 262, '0', 't') + rect(260, 200, 140, 90, YEL, 12) + T(330, 262, '1', 't') + T(250, 330, 'a bit: 0 or 1', 't')
    + circ(580, 245, 70, '#fff') + f'<path d="M580,175 A70,70 0 0 1 580,315 Z" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + T(580, 360, 'a qubit: a blend', 't') + T(580, 395, 'of 0 and 1', 't'))
put(Q, 'term.14', title('Two players, a score of 3 in 4') + rect(70, 150, 200, 190, '#fff', 12) + T(170, 250, 'room 1', 't') + rect(530, 150, 200, 190, '#fff', 12) + T(630, 250, 'room 2', 't') + thin(270, 245, 530, 245, GREY, 3, True)
    + rect(300, 380, 200, 120, '#2a2f45', 12) + text(400, 460, '3 in 4', 't').replace('class="t"', 'class="t" style="fill:#ffd84a;stroke:none;font-size:44px"') + T(400, 545, 'the scoreboard'))
put(Q, 'expl.1', title('A dune: smooth from far, grains up close') + path('M30,420 Q200,200 400,300 Q520,360 600,420 Z', '#e8c98a') + circ(580, 230, 130, '#fff')
    + ''.join(circ(525 + 28 * i + 14 * (j % 2), 180 + 26 * j, 12, '#e8c98a') for j in range(4) for i in range(4)) + thin(330, 280, 460, 230, GREY, 2, True) + T(230, 480, 'smooth curve from far') + T(580, 540, 'single grains up close'))
put(Q, 'expl.11', title('Two notebooks, two lists') + ''.join(rect(50 + 440 * s, 130, 270, 300, '#fff', 8) + ''.join(T(110 + 440 * s, 190 + 45 * k, '✓' if (k * 3 + s) % 2 else '✗', 't') + thin(150 + 440 * s, 195 + 45 * k, 290 + 440 * s, 195 + 45 * k, GREY, 2) for k in range(6)) for s in (0, 1))
    + thin(320, 280, 490, 280, INK, 4, True) + T(405, 255, 'phone line', 's') + T(400, 520, 'each list looks random alone; read out, they match', 's'))

put(W, 'expl.0', title('Dots on a screen, one at a time') + ''.join(fringe_screen(30 + 255 * i, 150, 240, 300, n, 5 + i) + T(150 + 255 * i, 490, lab) for i, (n, lab) in enumerate(((20, 'about 20 dots'), (400, 'a few hundred'), (3000, 'thousands: stripes')))))
put(Q, 'expl.2', title('Dots build up into stripes') + ''.join(fringe_screen(30 + 255 * i, 150, 240, 300, n, 9 + i) + T(150 + 255 * i, 490, lab) for i, (n, lab) in enumerate(((10, '10 dots'), (500, '1,000 dots'), (3500, '100,000 dots')))))
put(W, 'expl.4', title('The same detector, over time') + ''.join(fringe_screen(20 + 192 * i, 170, 180, 260, n, 20 + i) + T(110 + 192 * i, 470, lab) for i, (n, lab) in enumerate(((10, '10 dots'), (200, '200'), (900, '6,000'), (3000, 'clear stripes')))))
put(W, 'term.4', title('A wall of bright and dark stripes') + rect(120, 130, 560, 340, '#fff', 4) + ''.join(rect(120 + 70 * k, 130, 40, 340, '#ffd84a', 0) for k in range(8)) + T(400, 540, 'bright and dark, side by side'))
put(W, 'term.2', title('A card with two thin slits') + rect(150, 120, 500, 360, '#e8d3a8', 6) + rect(310, 130, 14, 340, '#fff6e0', 3) + rect(476, 130, 14, 340, '#fff6e0', 3) + T(400, 540, 'two slits'))
put(W, 'term.7', title('An electron has a wave') + ball(180, 300, 22, SKY) + T(180, 360, 'electron') + wl(sine(220, 300, 480, 50, 140), BLUE, 6))
put(W, 'term.12', title('Sound spreads from a doorway') + rect(0, 250, 330, 100, '#8a7a66', 0) + rect(470, 250, 330, 100, '#8a7a66', 0) + T(400, 230, 'doorway')
    + ''.join(f'<path d="M{400 - 40 * k},350 A{40 * k},{40 * k} 0 0 0 {400 + 40 * k},350" fill="none" stroke="{BLUE}" stroke-width="5"/>' for k in range(1, 6)))
put(W, 'term.18', title('A hill-shaped wave over a screen') + thin(100, 450, 700, 450, INK, 6) + wl([(100 + i, 450 - 230 * math.exp(-((i - 300) / 110) ** 2)) for i in range(0, 601, 6)], BLUE, 7) + T(400, 510, 'screen') + T(400, 150, 'tall wave: a likely place', 's'))
def landing(x, y, w, h):
    rnd = random.Random(3); b = ''; k = 0
    while k < 110:
        px = rnd.random() * (w - 20)
        if rnd.random() < max(0, math.cos(px / 85) ** 2) * math.exp(-((px - 340) / 380) ** 2) and math.cos(px / 85) ** 2 > .3:
            b += f'<circle cx="{x + 10 + px:.0f}" cy="{y + 10 + rnd.random() * (h - 20):.0f}" r="3.5" fill="#ffd84a"/>'; k += 1
    return b
put(W, 'expl.8', title('Where the wave is tall, dots land') + wl([(60 + i, 330 - 180 * max(0, math.cos(i / 85) ** 2) * math.exp(-((i - 340) / 380) ** 2)) for i in range(0, 681, 4)], BLUE, 6) + rect(60, 380, 680, 90, '#1f2440', 6)
    + landing(60, 380, 680, 90) + T(400, 520, 'tall parts of the wave: many dots', 's'))
put(W, 'term.23', title('Two waves add into one') + wl(sine(40, 200, 300, 40, 120), BLUE, 5) + wl(sine(40, 330, 300, 25, 60), GREEN, 5) + T(400, 290, '=', 't')
    + wl([(430 + i, 265 - 40 * math.sin(2 * math.pi * i / 120) - 25 * math.sin(2 * math.pi * i / 60)) for i in range(0, 301, 4)], RED, 6) + T(580, 400, 'one wave', 't'))
put(W, 'term.24', title('A cricket ball and a marble, same speed') + ball(230, 300, 70, RED) + ball(560, 300, 16, BLUE) + arrow(300, 400, 400, 400) + arrow(560, 400, 660, 400) + T(230, 470, 'cricket ball') + T(560, 470, 'marble') + T(400, 550, 'same speed, different mass'))
put(W, 'term.25', title('Same length, different ways') + arrow(120, 420, 340, 420) + arrow(480, 440, 650, 270) + T(400, 540, 'same speed, different directions'))
put(W, 'term.26', title('Gap size and streak size') + ''.join(rect(60 + 380 * k, 130, 20, 160 - gp, '#8a7a66', 0) + rect(60 + 380 * k, 290 + gp, 20, 160 - gp, '#8a7a66', 0) + rect(300 + 380 * k, 290 - h, 40, 2 * h, YEL, 4) + T(190 + 380 * k, 500, lab)
    for k, (gp, h, lab) in enumerate(((10, 100, 'narrow gap: wide streak'), (80, 30, 'wide gap: narrow streak')))))
put(W, 'term.37', title('A road splits in two') + wl([(60, 300), (330, 300)], '#6b6b78', 36) + wl([(330, 300), (560, 170), (740, 170)], '#6b6b78', 36) + wl([(330, 300), (560, 430), (740, 430)], '#6b6b78', 36) + T(200, 360, 'one road') + T(650, 230, 'branch 1') + T(650, 500, 'branch 2'))
put(W, 'term.44', title('A ball falls') + ball(400, 210, 50, RED) + arrow(400, 290, 400, 430) + rect(100, 460, 600, 40, '#c9b17a', 0) + T(470, 380, 'down', 't'))
put(W, 'term.39', title('A wide wave shrinks to a narrow peak') + ''.join(wl([(60 + 240 * k + i, 350 - h * math.exp(-((i - 100) / wd) ** 2)) for i in range(0, 201, 4)], BLUE, 6) + thin(60 + 240 * k, 350, 260 + 240 * k, 350, GREY, 2) for k, (h, wd) in enumerate(((50, 90), (90, 55), (170, 22))))
    + arrow(262, 250, 295, 250) + arrow(502, 250, 535, 250))
put(W, 'expl.13', title('A marble and a wave meet a barrier') + path('M60,250 L220,250 Q300,90 380,250 L400,250 L400,270 L60,270Z', '#b99a6a') + ball(110, 218, 24, BLUE) + arrow(150, 215, 190, 215) + T(560, 170, 'the marble rolls back', 's')
    + rect(360, 360, 70, 190, '#8a7a66', 0) + wl(sine(60, 450, 300, 55, 100), BLUE, 6) + wl(sine(430, 450, 320, 18, 100), BLUE, 6) + T(395, 340, 'thin wall', 's') + T(620, 530, 'a smaller wave gets through', 's'))
put(W, 'term.27', title('A wave enters a thin wall') + rect(360, 190, 70, 230, '#8a7a66', 0) + wl(sine(60, 300, 300, 60, 100), BLUE, 6) + wl(sine(430, 300, 320, 20, 100), BLUE, 6) + T(395, 460, 'thin wall') + T(580, 400, 'a smaller wave beyond', 's'))
put(W, 'story.3', title('The key that does not fit') + rect(250, 100, 300, 440, '#a9794a', 6) + rect(270, 120, 260, 400, '#c08e5a', 4) + circ(500, 330, 12, YEL) + rect(250, 535, 300, 12, '#fff3b8', 0)
    + circ(110, 470, 40, '#c9a53a') + circ(110, 470, 16, '#fff6e0') + thin(150, 470, 215, 470, '#c9a53a', 16) + thin(190, 470, 190, 500, '#c9a53a', 14) + thin(212, 470, 212, 495, '#c9a53a', 14) + T(130, 560, 'a big old key'))
put(W, 'setup.e1.1', title('Pencils with a paper gap') + ''.join(rect(60, 190 + 170 * k, 680, 36, '#f6c744', 16) for k in (0, 1)) + ''.join(rect(160 + 360 * s, 226, 40, 134, '#fff', 2) for s in (0, 1))
    + ''.join(rect(150 + 360 * s, 205 + 170 * k, 14, 56, RED, 3) for s in (0, 1) for k in (0, 1)) + T(400, 300, 'gap') + T(400, 530, 'paper strips between the pencils, held by rubber bands'))
put(W, 'setup.e1.3', title('Streak length for each gap') + ''.join(rect(30 + 255 * i, 150, 240, 300, '#fff', 8) + circ(150 + 255 * i, 300, 12, YEL) + rect(150 + 255 * i - h, 292, 2 * h, 16, '#ffd84a', 6) + circ(150 + 255 * i, 300, 8, '#fff3b8') + T(150 + 255 * i, 490, lab)
    for i, (h, lab) in enumerate(((35, 'wide gap'), (70, 'middle gap'), (105, 'narrow gap'))))
    + T(400, 560, 'the narrower the gap, the longer the streak', 's'))

# ---------- unfinished theories ----------
def sheet(ox, oy, k):
    return f'<path class="o" d="M{ox},{oy} Q{ox + 150 * k},{oy + 180 * k} {ox + 300 * k},{oy + 180 * k} Q{ox + 450 * k},{oy + 180 * k} {ox + 600 * k},{oy}" fill="none" style="stroke:{RED};stroke-width:8"/>' + ball(ox + 300 * k, oy + 150 * k, 30 * k, GREY) + ball(ox + 120 * k, oy + 65 * k, 14 * k, BLUE)
put(U, 'term.0', title('A ball and its predicted path') + grass(480) + wl([(80 + i, 470 - 300 * (1 - ((i - 320) / 320) ** 2)) for i in range(0, 641, 16)], INK, 4, True) + ball(500, 199, 26, RED) + T(400, 560, 'dotted line: the predicted path'))
put(U, 'term.1', title('A mango falls') + grass(500) + f'<path d="M0,100 Q300,80 520,150" fill="none" stroke="{BROWN}" stroke-width="22" stroke-linecap="round"/>' + el(400, 320, 46, 56, ORG) + el(410, 258, 18, 8, GREEN, -30) + arrow(400, 395, 400, 480))
put(U, 'term.2', title('A heavy ball bends a stretched sheet') + sheet(100, 190, 1) + thin(100, 190, 100, 460, GREY, 3) + thin(700, 190, 700, 460, GREY, 3) + T(400, 520, 'the marble curves towards the heavy ball'))
put(U, 'expl.1', title('A bedsheet and a bent space') + g(sheet(0, 0, .55), 40, 190) + T(190, 440, 'sheet and marble', 's')
    + ''.join(wl([(480 + i, 260 + 22 * j - 70 * math.exp(-(((i - 150) / 55) ** 2)) * (1 - abs(j) / 6)) for i in range(0, 301, 6)], GREY, 3) for j in range(-5, 6)) + ball(630, 285, 30, ORG) + ball(630, 410, 14, BLUE) + T(630, 480, 'Sun and Earth', 's') + T(630, 130, 'bent space', 's'))
put(U, 'term.5', title('A black hole and its glowing ring') + circ(400, 300, 190, '#f9d77a') + circ(400, 300, 150, ORG) + circ(400, 300, 110, RED) + circ(400, 300, 90, '#111522') + T(400, 540, 'dark shadow, ringed by glowing gas', 's'))
put(U, 'term.8', title('Three become one') + arrow(100, 150, 290, 275) + arrow(100, 300, 290, 300) + arrow(100, 450, 290, 325) + circ(330, 300, 8, INK) + arrow(350, 300, 700, 300) + T(540, 270, 'one', 't') + T(100, 110, 'three forces', 's', 'start'))
put(U, 'term.18', title('A line, a square, a cube') + thin(60, 330, 230, 330, RED, 10) + T(145, 400, 'line') + rect(300, 250, 130, 130, SKY, 4) + T(365, 430, 'flat square') + poly([(550, 280), (620, 245), (720, 245), (650, 280)], '#e9f5fb') + poly([(550, 280), (650, 280), (650, 380), (550, 380)], SKY) + poly([(650, 280), (720, 245), (720, 345), (650, 380)], '#8cc9ea') + T(640, 430, 'cube'))
put(U, 'term.32', title('A spacecraft on its way to the Moon') + ball(150, 400, 80, BLUE) + ball(660, 170, 34, '#d9d9de') + f'<path d="M200,330 Q330,120 620,170" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8"/>' + poly([(390, 160), (425, 178), (390, 196)], YEL) + T(150, 520, 'Earth') + T(660, 110, 'Moon') + T(400, 560, 'not to scale', 's'))
put(U, 'term.35', title('The Moon in front of the Sun') + ball(130, 300, 80, '#ffd84a') + ball(430, 300, 30, '#9aa0ab') + poly([(450, 280), (640, 292), (640, 308), (450, 320)], '#cfc6d6') + ball(690, 300, 55, BLUE) + T(130, 420, 'Sun') + T(430, 370, 'Moon') + T(690, 390, 'Earth') + T(400, 550, 'a small shadow reaches Earth: not to scale', 's'))
put(U, 'term.39', title('Steel and paper: same size') + thin(400, 150, 400, 420, INK, 8) + thin(180, 262, 620, 222, INK, 8) + ball(180, 215, 42, GREY) + ball(620, 175, 42, '#fff') + rect(300, 420, 200, 40, BROWN, 6) + T(180, 330, 'steel ball') + T(620, 290, 'paper ball') + T(400, 540, 'same size, different weight'))
put(U, 'term.20', title('Cloth: smooth from far, threads up close') + rect(60, 150, 300, 300, '#d95a6b', 6) + circ(580, 300, 160, '#fff') + ''.join(thin(480 + 40 * k, 190, 480 + 40 * k, 410, '#d95a6b', 14) for k in range(5))
    + ''.join(thin(450, 210 + 45 * k, 710, 210 + 45 * k, '#f4c0c6', 14) for k in range(5)) + T(210, 500, 'looks smooth') + T(580, 500, 'zoom in: threads'))
put(U, 'expl.4', title('Forces join, one by one') + g(rect(70, 440, 180, 60, '#fff', 10) + T(160, 478, 'electricity') + rect(280, 440, 160, 60, '#fff', 10) + T(360, 478, 'magnetism') + thin(160, 440, 240, 360, INK, 4) + thin(360, 440, 290, 360, INK, 4)
    + rect(150, 300, 220, 60, '#ffe9a8', 10) + T(260, 338, 'electromagnetism', 's') + rect(490, 440, 110, 60, '#fff', 10) + T(545, 478, 'weak') + thin(260, 300, 310, 230, INK, 4) + thin(545, 440, 390, 230, INK, 4)
    + rect(210, 170, 200, 60, '#ffd84a', 10) + T(310, 208, 'electroweak') + rect(640, 440, 120, 60, '#fff', 10) + T(700, 478, 'strong') + thin(310, 170, 420, 110, INK, 3, True) + thin(700, 440, 470, 110, INK, 3, True), 0, 40) + T(450, 128, 'and gravity?', 't'))
def pie(a0, a1, f):
    p = lambda d: (400 + 190 * math.sin(math.radians(d)), 320 - 190 * math.cos(math.radians(d)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f'<path d="M400,320 L{x0:.0f},{y0:.0f} A190,190 0 {1 if a1 - a0 > 180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{f}" stroke="{INK}" stroke-width="4"/>'
put(U, 'expl.15', title('What the universe is made of') + pie(0, 18, '#ffd84a') + pie(18, 115, PURP) + pie(115, 360, '#3a3f5c') + T(650, 190, 'dark matter?', 't') + T(120, 480, 'dark energy?', 't') + T(700, 70, 'ordinary matter: a thin slice', 's', 'end').replace('y="70"', 'y="95"') + thin(470, 140, 560, 100, INK, 3) + T(400, 575, 'about 5 parts in 100 are the ordinary kind', 's'))
put(U, 'expl.14', title('Partners not found') + ''.join(rect(40 + 240 * i, 400, 200, 80, '#fff', 10) + T(140 + 240 * i, 450, n, 't') + rect(40 + 240 * i, 190, 200, 80, '#fff6e0', 10).replace('class="o"', 'class="o" stroke-dasharray="8 7" opacity=".7"') + T(140 + 240 * i, 240, s) + T(140 + 240 * i, 300, 'not found', 's') + thin(140 + 240 * i, 380, 140 + 240 * i, 325, INK, 3, True)
    for i, (n, s) in enumerate((('electron', 'selectron'), ('quark', 'squark'), ('photon', 'photino')))) + T(400, 560, 'solid: known   dotted: guessed partners', 's'))
def telescope(x, y, rot, k=1.0):
    return g(rect(-20, -200, 40, 200, '#6b6b78', 6) + rect(-28, -215, 56, 24, '#4a4f66', 4), x, y, k, rot) + thin(x, y, x - 50, y + 90, INK, 6) + thin(x, y, x + 50, y + 90, INK, 6)
put(U, 'expl.18', title('Found, and never found') + thin(400, 90, 400, 520, INK, 3, True) + telescope(210, 420, 25) + ball(330, 190, 18, BLUE) + T(300, 150, 'Neptune, 1846') + T(200, 540, 'found where the sums said')
    + telescope(590, 420, 25) + ball(745, 130, 38, '#ffd84a') + ball(690, 195, 20, '#fff6e0', '', True) + T(560, 150, 'Vulcan, never found') + T(600, 540, 'nothing there'))
put(U, 'expl.19', title('Circles of knowing') + circ(400, 330, 240, '#fff6e0').replace('class="o"', 'class="o" stroke-dasharray="10 8"') + circ(400, 350, 170, '#e9f5fb') + circ(400, 390, 90, '#ffe9a8') + T(400, 120, '?', 't') + T(400, 235, 'Einstein and quantum theory') + T(400, 330, 'Newton', 't')
    + poly([(380, 410), (400, 372), (420, 410)], '#d9d9de') + rect(386, 410, 28, 30, '#d9d9de', 3) + T(400, 480, 'Chandrayaan', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

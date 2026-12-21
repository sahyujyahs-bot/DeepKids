"""Code-drawn diagrams for Science L5 units: acids and bases, bonds, elements, equilibrium.
python3 app/build/drawings_py/l45_h103.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, g, INK
from l45_h4 import rect, path, thin, dashed, T, title, sc, drop, tumbler, pot, heap, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN
from l45_h102 import ar, tag, beaker, bubbles, flame, jar

out = {}
AC, BO, EL, EQ = ('sci.chemistry.acids-and-bases.L5', 'sci.chemistry.bonds.L5', 'sci.chemistry.elements.L5', 'sci.chemistry.equilibrium.L5')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap('<rect width="800" height="600" fill="#fff6e0"/>' + body)
PINKC, PURP, TEAL, WATER, LEMON, SALTW = '#e8689a', '#9a6ad8', '#3fb9a0', '#bfe3f5', '#f6e04a', '#d6ecf7'

def glass(x, y, f, w=110, h=150): return tumbler(x, y, w, h, '#eef7fc') + f'<path d="M{x+4},{y+h*.25} L{x+w-4},{y+h*.25} L{x+w-12},{y+h-3} L{x+12},{y+h-3}Z" fill="{f}" opacity=".95"/>' + tumbler(x, y, w, h, 'none')
def lemon(x, y, s=1): return sc(el(0, 0, 48, 34, LEMON, -10) + circ(-46, 6, 6, LEMON) + circ(46, -6, 6, LEMON), x, y, s)
def ball(x, y, r, f, s=''): return circ(x, y, r, f) + (T(x, y + 7, s, 's') if s else '')
def big(x, y, s): return f'<text class="t" x="{x}" y="{y}" text-anchor="middle" style="font-size:84px">{s}</text>'
def nucleus(x, y, p, n, r=11):
    kinds = ['p', 'n'] * min(p, n) + ['p'] * (p - n) + ['n'] * (n - p)
    return ''.join(circ(x + r * 1.9 * math.sqrt(k) * math.cos(k * 2.4), y + r * 1.9 * math.sqrt(k) * math.sin(k * 2.4), r, RED if c == 'p' else '#a7acb8') for k, c in enumerate(kinds[:p + n]))
def atom_shells(x, y, shells, r0=46, step=38):
    b = ''.join(f'<circle cx="{x}" cy="{y}" r="{r0 + i * step}" fill="none" stroke="{INK}" stroke-width="3"/>' for i in range(len(shells)))
    for i, n in enumerate(shells):
        for k in range(n):
            ex, ey = x + (r0 + i * step) * math.cos(2 * math.pi * k / n + i), y + (r0 + i * step) * math.sin(2 * math.pi * k / n + i)
            b += circ(ex, ey, 7, BLUE)
    return b + circ(x, y, 22, RED)
def water_ball(x, y, s=1, lab=True):
    return sc(thin(0, 0, -44, 34, INK, 6) + thin(0, 0, 44, 34, INK, 6) + ball(0, 0, 28, RED, 'O' if lab else '') + ball(-44, 34, 17, '#fff', 'H' if lab else '') + ball(44, 34, 17, '#fff', 'H' if lab else ''), x, y, s)
def coin_dome(x, y, s=1):
    return sc(el(0, 40, 130, 24, '#c9ced8') + el(0, 30, 130, 24, '#e7c25a') + f'<path class="o" d="M-110,30 Q-90,-40 0,-48 Q90,-40 110,30 Q0,50 -110,30Z" fill="{WATER}" fill-opacity=".85"/>', x, y, s)
def squiggle(x, y, s, f):
    return f'<polyline points="{" ".join(f"{x + i * 8 * s:.0f},{y + (6 if i % 2 else -6) * s:.0f}" for i in range(5))}" fill="none" stroke="{f}" stroke-width="4" stroke-linecap="round"/>'
def thermo_h(x, y, w, f, lab, val):
    return rect(x, y, w, 22, f, 11) + circ(x - 4, y + 11, 18, f) + T(x - 40, y + 17, lab, 's', 'end') + T(x + w + 14, y + 17, val, 's', 'start')

# ================= Acids and bases =================
put(AC, 'term.0', title('Acid') + lemon(180, 280, 1.5)
    + sc(el(0, 0, 80, 26, '#8a5a34', -20) + ''.join(thin(k * 24, -14 + k * 8, k * 24 + 2, 12 + k * 8, INK, 3) for k in range(-2, 3)), 400, 290, 1.1)
    + f'<path class="o" d="M540,300 Q620,380 700,300 Z" fill="#fff"/><ellipse class="o" cx="620" cy="300" rx="80" ry="14" fill="#fffdf0"/>'
    + T(180, 400, 'Lemon juice', 's') + T(400, 400, 'Tamarind', 's') + T(620, 400, 'Curd', 's') + T(400, 500, 'Sour tastes come from acids', 't'))
put(AC, 'term.3', title('Indicator') + glass(180, 220, PINKC, 130, 200) + glass(490, 220, TEAL, 130, 200)
    + T(245, 460, 'Sour liquid', 's') + T(245, 495, 'red-pink', 's') + T(555, 460, 'Baking soda water', 's') + T(555, 495, 'blue-green', 's')
    + T(400, 150, 'Red cabbage water changes colour', 's'))
put(AC, 'expl.1', title('Red cabbage water') + glass(100, 200, PINKC, 130, 200) + glass(335, 200, PURP, 130, 200) + glass(570, 200, TEAL, 130, 200)
    + lemon(165, 140, .7) + T(165, 450, 'Lemon juice', 's') + T(165, 485, 'pink', 's') + T(400, 450, 'Plain water', 's') + T(400, 485, 'purple', 's')
    + T(635, 450, 'Baking soda', 's') + T(635, 485, 'blue-green', 's'))
put(AC, 'term.5', title('Atom') + atom_shells(400, 300, [1], 110) + nucleus(400, 300, 1, 0, 26) + T(400, 307, '+', 't')
    + T(400, 470, 'Hydrogen atom', 's') + T(400, 505, '1 proton + 1 electron', 's'))
put(AC, 'term.6', title('Proton')
    + atom_shells(220, 300, [1], 90) + circ(220, 300, 24, RED) + T(220, 309, '+', 't') + T(220, 440, 'Hydrogen atom', 's') + T(220, 475, '1 proton, 1 electron', 's')
    + circ(580, 300, 24, RED) + T(580, 309, '+', 't') + T(580, 440, 'Proton alone', 's') + T(580, 475, 'no electron: H+', 's') + ar(310, 300, 480, 300))
put(AC, 'term.7', title('Electron') + circ(200, 300, 24, RED) + T(200, 309, '+', 't') + atom_shells(200, 300, [1], 80)
    + ar(310, 300, 440, 300) + T(375, 270, 'electron leaves', 's')
    + circ(520, 300, 24, RED) + T(520, 309, '+', 't') + circ(690, 180, 16, BLUE) + T(690, 150, 'electron', 's') + ar(560, 280, 660, 195)
    + T(200, 440, 'Hydrogen atom', 's') + T(520, 440, 'Left: one proton', 's'))
BAR = ''.join(f'<rect x="{50 + k * 45}" y="330" width="45" height="48" fill="{c}" stroke="{INK}" stroke-width="3"/>' + (T(72 + k * 45, 410, str(k), 's') if k % 2 == 0 else '') for k, c in enumerate(
    ['#e8453b', '#ee6a3b', '#f29a3b', '#f6c744', '#c8d84a', '#8ccf4a', '#5bbf6a', '#3fb9a0', '#3fa9c8', '#4a8fdf', '#5a6ad8', '#6a52c8', '#7a46b0', '#8a3a98', '#6a2a88']))
PH7 = 50 + 7 * 45 + 22
put(AC, 'term.12', title('pH') + BAR + T(50 + 14 * 45 + 22, 410, '14', 's')
    + lemon(162, 220, 1) + thin(162, 260, 162, 322, INK, 4) + T(162, 160, 'Lemon juice', 's')
    + drop(PH7, 220, 1.2) + thin(PH7, 260, PH7, 322, INK, 4) + T(PH7, 160, 'Plain water', 's')
    + T(170, 480, 'lower pH = more acid', 's') + T(560, 480, 'higher = more base', 's'))
put(AC, 'term.13', title('Neutral') + BAR + T(PH7, 460, 'pH 7', 't') + drop(PH7, 230, 1.5) + thin(PH7, 280, PH7, 322, INK, 4) + T(PH7, 170, 'Pure water', 's') + T(400, 530, 'neither acid nor base', 's'))
put(AC, 'term.27', title('Carbon dioxide') + glass(240, 230, '#f6e9a0', 190, 200) + bubbles(335, 300, 7, 120, 150) + bubbles(300, 330, 4, 60, 60)
    + sc(path('M-60,0 Q-30,-50 0,-52 Q30,-50 60,0Z', '#fff') + circ(0, -10, 0, '#fff'), 620, 330, 1.2) + T(620, 380, 'Baking soda', 's')
    + T(335, 470, 'Lemon juice + baking soda', 's') + T(335, 110, 'CO2 gas: the fizz', 's') + ar(560, 290, 450, 250))
put(AC, 'term.40', title('Dissolve')
    + glass(130, 260, WATER, 130, 170) + sc(path('M-50,0 Q-25,-44 0,-46 Q25,-44 50,0Z', '#fff'), 195, 250, 1) + T(195, 200, 'Baking soda', 's') + T(195, 470, 'in water', 's')
    + ar(300, 340, 440, 340) + T(370, 310, 'stir', 's')
    + glass(480, 260, WATER, 130, 170) + ''.join(dot(515 + (k * 37) % 70, 320 + (k * 53) % 90, 3, '#6b7a8f') for k in range(16)) + T(545, 470, 'dissolved: too small to see', 's'))
put(AC, 'term.19', title('Dilute') + beaker(330, 270, 210, 220, .8, '#e8f4fb') + ''.join(circ(380 + (k * 31) % 100, 430 + (k * 17) % 40, 3, '#f6e04a') for k in range(3))
    + drop(220, 230, 1, LEMON) + drop(220, 330, 1, LEMON) + T(220, 400, 'A few drops', 's') + T(220, 435, 'of lemon juice', 's') + ar(250, 250, 310, 330)
    + T(435, 540, 'in a big bucket of water', 's') + T(435, 235, 'very weak sourness', 's'))
put(AC, 'expl.12', title('Same squeeze of acid') + beaker(100, 250, 220, 190, .6, WATER) + beaker(480, 250, 220, 190, .6, '#cfe8c8')
    + drop(210, 170, 1, LEMON) + drop(590, 170, 1, LEMON) + T(210, 480, 'Plain water', 's') + T(590, 480, 'Buffer', 's')
    + ar(380, 270, 380, 450, RED, 9) + ar(740, 270, 740, 300, GREEN, 9) + T(210, 520, 'pH falls a lot', 's') + T(590, 520, 'pH barely moves', 's'))
STRIP = lambda y, cols, lab: ''.join(f'<rect x="{110 + k * 56}" y="{y}" width="56" height="60" fill="{c}" stroke="{INK}" stroke-width="2"/>' for k, c in enumerate(cols)) + T(60, y + 38, lab, 's')
put(AC, 'expl.16', title('Three natural indicators')
    + STRIP(150, ['#e8453b', '#ee5a7a', '#ee6a8b', '#d06ac8', '#9a6ad8', '#8a6ad8', '#4a8fdf', '#3fb9a0', '#7ccf4a', '#c8d84a'], 'Cabbage')
    + STRIP(260, ['#f2d23a'] * 6 + ['#e8602b'] * 4, 'Turmeric') + STRIP(370, ['#f3e4b8', '#f0d9a0', '#e8c888', '#d8b070', '#c89858', '#b88048', '#a06a38', '#8a5a2c', '#764a24', '#643c1c'], 'Tea')
    + ''.join(T(138 + k * 56, 470, str(k * 1 + 2), 's') for k in range(10)) + T(400, 515, 'pH', 's')
    + T(400, 125, 'many colours', 's') + T(400, 235, 'one jump', 's') + T(400, 345, 'slow change', 's'))
put(AC, 'expl.9', title('Safe to taste, safe to touch') + rect(60, 330, 380, 14, '#a9794a', 3) + rect(60, 450, 380, 14, '#a9794a', 3)
    + lemon(130, 305, .9) + rect(230, 260, 44, 70, '#cfe9c8', 8) + rect(240, 242, 24, 20, '#b0b4c0', 3) + sc(path('M-34,0 L34,0 L30,64 L-30,64Z', '#fff'), 360, 266, 1)
    + T(130, 395, 'Lemon', 's') + T(252, 395, 'Vinegar', 's') + T(360, 395, 'Baking soda', 's')
    + rect(500, 120, 210, 340, '#8f8f98', 8) + rect(515, 135, 180, 310, '#a5a8b4', 6) + circ(655, 300, 8, INK)
    + sc(poly([(0, -34), (34, 26), (-34, 26)], YEL) + T(0, 18, '!', 't'), 605, 220, 1.1) + T(605, 500, 'Locked cupboard', 's') + T(605, 535, 'strong acids: grown-ups only', 's'))
put(AC, 'setup.e1.0',
    rect(80, 400, 220, 90, '#e8e0d0', 10) + ''.join(el(120 + k * 38, 420 + (k % 2) * 14, 18, 12, '#9a4ac0', k * 20) for k in range(5)) + T(190, 530, 'Chopped cabbage', 's')
    + f'<path class="o" d="M470,200 L580,200 L540,300 L510,300Z" fill="#dfe3ea"/>' + ''.join(thin(485 + k * 18, 215, 510 + k * 8, 285, '#8f8f98', 2) for k in range(4))
    + thin(525, 300, 525, 400, '#9a4ac0', 8) + rect(480, 395, 90, 130, '#cfc0e8', 18) + rect(505, 360, 40, 40, '#cfc0e8', 6) + rect(505, 395, 40, 130, '#9a4ac0', 6, 'opacity=".9"')
    + T(525, 175, 'Strainer', 's') + T(525, 565, 'Purple cabbage water', 's') + ar(310, 400, 450, 260))

# ================= Bonds =================
put(BO, 'term.0', title('Molecule') + water_ball(400, 270, 2.4) + T(400, 480, 'One water molecule', 't') + T(400, 520, '2 hydrogen atoms + 1 oxygen atom', 's'))
put(BO, 'term.6', title('Attract') + ball(220, 280, 32, RED, '+') + ball(580, 280, 32, BLUE, '-') + ar(265, 280, 335, 280) + ar(535, 280, 465, 280) + T(400, 265, 'pull', 's')
    + T(400, 430, 'Opposite charges attract', 't'))
put(BO, 'term.7', title('Repel') + ball(300, 280, 32, BLUE, '-') + ball(500, 280, 32, BLUE, '-') + ar(260, 280, 160, 280) + ar(540, 280, 640, 280)
    + T(400, 300, 'push', 's') + T(400, 430, 'Same charges repel', 't'))
put(BO, 'term.10', title('Tetrahedron')
    + ''.join(thin(400, 300, x, y, INK, 6) for x, y in ((400, 130), (260, 420), (540, 420), (460, 340)))
    + dashed([(400, 130), (260, 420), (540, 420), (400, 130)]) + dashed([(460, 340), (400, 130)]) + dashed([(460, 340), (260, 420)]) + dashed([(460, 340), (540, 420)])
    + ball(400, 300, 30, '#6b6b78', 'C') + ''.join(ball(x, y, 20, '#fff', 'H') for x, y in ((400, 130), (260, 420), (540, 420), (460, 340)))
    + T(400, 540, 'Methane: 4 hydrogens at 4 corners', 's'))
put(BO, 'term.15', title('Polar bond') + water_ball(400, 230, 2.2)
    + T(400, 140, 'slightly -', 's') + T(230, 420, 'slightly +', 's') + T(570, 420, 'slightly +', 's')
    + ar(300, 380, 360, 330, ORG, 5) + ar(500, 380, 440, 330, ORG, 5) + T(400, 530, 'Oxygen pulls the shared electrons closer', 's'))
put(BO, 'term.18', title('Hydrogen bond') + water_ball(200, 330, 1.8) + water_ball(520, 300, 1.8) + dashed([(250, 380), (490, 318)], RED, 5) + T(360, 300, 'hydrogen bond', 's')
    + T(400, 520, 'A pull between two water molecules', 's'))
put(BO, 'term.20', title('Surface tension') + coin_dome(400, 330, 2.2) + T(400, 520, 'Water stands above the rim of a coin', 's') + T(400, 140, 'dome of water', 's') + thin(400, 150, 400, 215, INK, 3))
put(BO, 'term.22', title('Capillary action') + glass(250, 330, WATER, 180, 170) + rect(325, 150, 36, 330, '#fff', 4) + rect(325, 260, 36, 220, '#7cc4ee', 4)
    + T(140, 270, 'water climbs', 's') + ar(215, 280, 315, 290) + T(400, 560, 'A dipped tissue lifts water, against gravity', 's'))
put(BO, 'term.25', title('Density') + tumbler(250, 250, 300, 220, '#d6ecf7') + rect(340, 272, 120, 50, '#c9a06a', 6) + thin(350, 292, 450, 292, '#a9794a', 3)
    + f'<path d="M262,300 L538,300 L528,466 L272,466Z" fill="{WATER}" opacity=".55"/>' + T(400, 540, 'Dry wood floats: less dense than water', 's') + T(400, 205, 'wood', 's'))
put(BO, 'term.24', title('Boiling point') + pot(400, 380, 1.5, '#a9b6c8') + bubbles(400, 320, 6, 100, 100) + flame(360, 500, 1) + flame(440, 500, 1)
    + ''.join(path(f'M{330 + k * 70},{210 - k % 2 * 20} q-20,-30 0,-60 q20,-30 0,-60', 'none', 4, '#a9b6c8') for k in range(3))
    + T(400, 560, '100 °C: water becomes steam', 's') + T(670, 340, 'bonds between', 's') + T(670, 370, 'molecules break', 's') + T(670, 410, 'H-O bonds stay', 's'))
put(BO, 'expl.7', title('Inside a water drop')
    + '<path class="o" d="M400,90 C480,220 560,300 560,380 A160,160 0 0 1 240,380 C240,300 320,220 400,90Z" fill="#d6ecf7"/>'
    + ''.join(ball(x, y, 14, '#7cc4ee') for x, y in ((400, 400), (340, 340), (460, 340), (340, 460), (460, 460), (400, 520), (300, 400), (500, 400)))
    + ''.join(ar(400 + 30 * math.cos(a), 400 + 30 * math.sin(a), 400 + 58 * math.cos(a), 400 + 58 * math.sin(a), ORG, 4) for a in [k * math.pi / 3 for k in range(6)])
    + ball(400, 250, 14, '#7cc4ee') + ar(345, 250, 380, 250, ORG, 4) + ar(455, 250, 420, 250, ORG, 4) + ar(400, 274, 400, 312, ORG, 4)
    + T(660, 260, 'top: pulled sideways', 's', 'middle') + T(660, 295, 'and down only', 's') + T(130, 400, 'middle: pulled', 's') + T(130, 435, 'all round', 's'))
put(BO, 'expl.9', title('Boiling points')
    + rect(150, 100, 32, 360, '#fff', 16) + rect(156, 104, 20, 356, RED, 10) + circ(166, 490, 34, RED)
    + ''.join(thin(190, y, 220, y, INK, 4) for y in (427, 312, 132)) + T(235, 435, 'Methane: -162 °C', 's', 'start') + T(235, 320, 'Hydrogen sulphide: -60 °C', 's', 'start') + T(235, 140, 'Water: +100 °C', 's', 'start')
    + T(400, 560, 'boiling points: water is far higher', 's'))
put(BO, 'expl.11', title('Sticky cloud') + '<ellipse cx="250" cy="300" rx="120" ry="95" fill="#7cc4ee" opacity=".45"/><ellipse cx="560" cy="300" rx="120" ry="95" fill="#7cc4ee" opacity=".45"/>'
    + circ(290, 300, 60, '#fff') + circ(600, 300, 60, '#fff') + dashed([(350, 300), (540, 300)], RED, 5)
    + T(400, 255, 'tiny pull', 's') + T(250, 460, 'electrons bunched left', 's') + T(560, 460, 'for a moment', 's'))
put(BO, 'expl.13', title('How soap lifts oil') + tumbler(80, 180, 250, 300, '#eef7fc') + f'<path d="M92,300 L318,300 L304,476 L106,476Z" fill="{WATER}"/><path d="M92,230 L322,230 L318,300 L92,300Z" fill="#f2d23a"/>'
    + T(205, 150, 'oil floats on water', 's') + circ(570, 290, 150, '#fff', ) + circ(570, 290, 54, '#f2d23a')
    + ''.join(thin(570 + 54 * math.cos(a), 290 + 54 * math.sin(a), 570 + 100 * math.cos(a), 290 + 100 * math.sin(a), INK, 3) + circ(570 + 110 * math.cos(a), 290 + 110 * math.sin(a), 12, '#e8689a') for a in [k * math.pi / 5 for k in range(10)])
    + T(570, 296, 'oil', 's') + T(570, 500, 'tails in oil, heads in water', 's') + ar(335, 300, 410, 290))
put(BO, 'expl.14', title('DNA ladder')
    + ''.join(thin(220, 130, 220, 500, INK, 10) + thin(580, 130, 580, 500, INK, 10) for _ in (0,))
    + ''.join(rect(220, y, 160, 44, c1, 8) + rect(420, y, 160, 44, c2, 8) + T(300, y + 31, a, 't') + T(500, y + 31, b, 't') for y, c1, c2, a, b in ((150, '#f6c744', '#e8689a', 'A', 'T'), (260, '#4aa3df', '#7ccf4a', 'G', 'C'), (370, '#e8689a', '#f6c744', 'T', 'A')))
    + ''.join(dot(398 + k * 12, y + 22, 4) for y in (150, 370) for k in range(2)) + ''.join(dot(392 + k * 12, 282, 4) for k in range(3))
    + T(400, 560, 'A and T: 2 dots; G and C: 3 dots', 's'))
BEADS = lambda pts, f: ''.join(circ(x, y, 14, f[k % len(f)]) for k, (x, y) in enumerate(pts))
FOLD = [(560, 230), (610, 230), (660, 230), (700, 275), (660, 320), (610, 320), (560, 320), (520, 365), (560, 410), (610, 410), (660, 410)]
put(BO, 'expl.15', title('A protein chain folds') + thin(50, 320, 410, 320, INK, 4) + BEADS([(50 + k * 36, 320) for k in range(11)], [BLUE, GREEN, ORG])
    + ar(450, 320, 500, 320) + ''.join(thin(*a, *b, INK, 4) for a, b in zip(FOLD, FOLD[1:])) + BEADS(FOLD, [BLUE, GREEN, ORG]) + dashed([(560, 230), (560, 320)], RED, 4) + dashed([(610, 230), (610, 320)], RED, 4) + dashed([(610, 320), (610, 410)], RED, 4)
    + T(230, 400, 'Straight chain', 's') + T(600, 490, 'Folded chain: dotted pulls hold it', 's'))
def balloon(x, y, a, c, L=100):
    return g(el(L / 2 + 8, 0, L / 2, 20, c), x, y, 1, a)
put(BO, 'expl.1', title('Balloons that spread apart')
    + ''.join(balloon(130, 270, a, c) for a, c in ((0, RED), (180, BLUE))) + dot(130, 270, 8)
    + ''.join(balloon(400, 270, a, c) for a, c in ((-90, RED), (30, BLUE), (150, YEL))) + dot(400, 270, 8)
    + ''.join(balloon(670, 270, a, c, 90) for a, c in ((-90, RED), (20, BLUE), (160, YEL), (90, GREEN))) + dot(670, 270, 8)
    + T(130, 420, '2: in a line', 's') + T(400, 420, '3: flat triangle', 's') + T(670, 420, '4: corners of a pyramid', 's'))

# ================= Elements =================
put(EL, 'term.1', title('Proton') + nucleus(400, 280, 6, 6) + T(400, 450, 'Carbon: every atom has 6 protons', 's') + ball(130, 500, 12, RED) + T(150, 508, 'proton', 's', 'start') + ball(300, 500, 12, '#a7acb8') + T(320, 508, 'neutron', 's', 'start'))
put(EL, 'term.3', title('Neutron') + nucleus(230, 270, 6, 6) + nucleus(570, 270, 6, 8) + T(230, 400, 'Carbon-12', 't') + T(230, 440, '6 neutrons', 's') + T(570, 400, 'Carbon-14', 't') + T(570, 440, '8 neutrons', 's')
    + circ(80, 520, 12, RED) + T(100, 528, '= proton', 's', 'start') + circ(420, 520, 12, '#a7acb8') + T(440, 528, '= neutron', 's', 'start'))
put(EL, 'term.4', title('Element') + nucleus(400, 270, 8, 8) + T(400, 430, 'Oxygen', 't') + T(400, 470, 'Every atom with 8 protons is oxygen', 's'))
put(EL, 'term.11', title('Shell') + atom_shells(220, 290, [2, 8, 1], 40, 36) + atom_shells(580, 290, [2, 8, 8, 1], 40, 36)
    + T(220, 490, 'Sodium: 3 shells', 's') + T(580, 490, 'Potassium: 4 shells', 's'))
put(EL, 'term.25', title('Atomic number') + rect(260, 130, 280, 340, '#fff', 14) + big(400, 220, '8') + T(400, 330, 'O', 't') + T(400, 400, 'Oxygen', 's')
    + T(400, 520, '8 = the number of protons', 's'))
put(EL, 'term.27', title('Isotope') + nucleus(230, 270, 17, 18, 8) + nucleus(570, 270, 17, 20, 8)
    + T(230, 400, 'Chlorine-35', 't') + T(230, 440, '17 protons, 18 neutrons', 's') + T(570, 400, 'Chlorine-37', 't') + T(570, 440, '17 protons, 20 neutrons', 's') + T(400, 530, 'same element, different weight', 's'))
put(EL, 'term.24', title('Ion') + atom_shells(200, 290, [2, 8, 1], 40, 34) + ar(330, 290, 440, 290) + atom_shells(560, 290, [2, 8], 40, 34)
    + circ(710, 150, 8, BLUE) + T(710, 125, 'electron', 's') + ar(612, 250, 700, 165) + T(200, 460, 'Sodium atom', 's') + T(560, 460, 'Sodium ion: Na+', 's'))
put(EL, 'term.35', title('Alloy') + rect(60, 250, 150, 70, '#c9733a', 10) + T(135, 350, 'Copper', 's') + T(240, 295, '+', 't') + rect(270, 250, 150, 70, '#aeb8c8', 10) + T(345, 350, 'Tin', 's')
    + ar(430, 285, 500, 285) + rect(520, 250, 200, 70, '#b08a3c', 10) + T(620, 350, 'Bronze', 't') + T(400, 480, 'melted together, mixed', 's'))
put(EL, 'term.36', title('Crucible') + flame(285, 425, 1.5) + flame(515, 425, 1.5) + flame(240, 425, 1) + flame(560, 425, 1) + f'<path class="o" d="M300,250 L500,250 L480,390 L320,390Z" fill="#c9733a"/>' + rect(290, 228, 220, 26, '#a85c2a', 6)
    + thin(335, 290, 340, 360, '#a85c2a', 3) + rect(250, 390, 300, 40, '#4a3a30', 14) + T(400, 520, 'Clay crucible with a lid, in the fire', 's') + T(400, 120, 'the metal melts inside', 's'))
put(EL, 'term.30', title('Triad') + ''.join(rect(x, 190, 200, 200, c, 14) + T(x + 100, 260, s, 't') + T(x + 100, 310, w, 't') + T(x + 100, 360, n, 's')
        for x, c, s, w, n in ((60, '#fff', 'Li', '7', 'Lithium'), (300, '#e8f4fb', 'Na', '23', 'Sodium'), (540, '#fff', 'K', '39', 'Potassium')))
    + T(400, 470, 'weight of sodium sits halfway', 's') + T(400, 505, 'between lithium and potassium', 's'))
put(EL, 'term.16', title('Alkali metal') + jar(300, 180, 200, 300, '#f6edc0') + f'<rect x="312" y="200" width="176" height="270" fill="#f2d23a" opacity=".5"/>'
    + rect(375, 400, 50, 35, '#c8ced8', 6) + T(400, 424, 'Na', 's') + T(400, 130, 'kept under oil', 't') + T(400, 540, 'Sodium reacts with air and water', 's'))
SALT = ''.join(circ(120 + c * 56, 190 + r * 56, 22 if (r + c) % 2 else 15, '#7ccf4a' if (r + c) % 2 else '#9a6ad8') for r in range(5) for c in range(6))
put(EL, 'term.20', title('Salt') + SALT + circ(640, 244, 15, '#9a6ad8') + T(640, 210, 'sodium', 's') + circ(640, 380, 22, '#7ccf4a') + T(640, 346, 'chlorine', 's')
    + T(250, 520, 'Sodium chloride: Na and Cl alternate', 's'))
put(EL, 'term.23', title('Square number') + ''.join(circ(250 + c * 60, 190 + r * 60, 20, BLUE) for r in range(3) for c in range(3)) + T(300, 440, '3 x 3 = 9', 't') + T(300, 485, '9 is a square number', 's')
    + ''.join(rect(520 + c * 50, 190 + r * 50, 46, 46, '#f6c744', 4) for r in range(3) for c in range(3)))
PT_ROWS = {1: [1, 18], 2: [1, 2] + list(range(13, 19)), 3: [1, 2] + list(range(13, 19)), 4: list(range(1, 19)), 5: list(range(1, 19)), 6: list(range(1, 19)), 7: list(range(1, 19))}
def ptable(x0, y0, cw, marks=None):
    b = ''
    for r, cols in PT_ROWS.items():
        for c in cols:
            f = (marks or {}).get((r, c), '#fff')
            b += f'<rect x="{x0 + (c - 1) * cw}" y="{y0 + (r - 1) * cw}" width="{cw}" height="{cw}" fill="{f}" stroke="{INK}" stroke-width="1.5"/>'
    return b
put(EL, 'expl.2', title('Rows and columns')
    + ptable(60, 130, 40, {(3, 1): '#f6c744', (3, 17): '#7ccf4a'}) + ''.join(T(80 + k * 40, 118, str(k + 1), 's') for k in range(18)) + ''.join(T(40, 158 + k * 40, str(k + 1), 's') for k in range(7))
    + T(400, 450, 'Rows = periods (1 to 7)', 's') + T(400, 485, 'Columns = groups (1 to 18)', 's')
    + T(250, 560, 'Na (yellow)', 's') + T(540, 560, 'Cl (green): same row', 's'))
put(EL, 'expl.6', title('Four halogens') + ''.join(jar(x, 180, 120, 190, f) + T(x + 60, 410, n, 's') + T(x + 60, 445, d, 's') for x, f, n, d in (
        (50, '#fbf7d0', 'Fluorine', 'pale gas'), (230, '#d4eebd', 'Chlorine', 'pale green gas'), (410, '#fdeee8', 'Bromine', 'red-brown liquid'), (590, '#f0e9f5', 'Iodine', 'grey solid')))
    + '<rect x="238" y="240" width="104" height="124" fill="#7ccf4a" opacity=".45"/><rect x="418" y="310" width="104" height="54" fill="#7a2a1c"/><rect x="418" y="240" width="104" height="70" fill="#c2623a" opacity=".35"/>'
    + '<rect x="598" y="330" width="104" height="34" fill="#5a5f70"/><rect x="598" y="240" width="104" height="90" fill="#9a6ad8" opacity=".4"/>' + T(650, 480, 'and purple vapour', 's'))

# ================= Equilibrium =================
def bucket(x, y, lv, hole=True):
    return (f'<path d="M{x+6},{y+160*(1-lv)} L{x+174},{y+160*(1-lv)} L{x+158},{y+196} L{x+22},{y+196}Z" fill="{WATER}"/>'
            f'<path class="o n" d="M{x},{y} L{x+20},{y+200} L{x+160},{y+200} L{x+180},{y}"/>' + (circ(x + 20, y + 170, 6, '#fff6e0') if hole else ''))
def tap(x, y): return rect(x, y, 90, 24, '#8f8f98', 6) + rect(x + 66, y + 24, 24, 30, '#8f8f98', 6)
put(EQ, 'intro', title('Sugar in water') + glass(250, 230, WATER, 300, 280) + ''.join(el(290 + k * 36, 480, 18, 10, '#fff') for k in range(6)) + ''.join(el(300 + k * 36, 465, 15, 9, '#fff') for k in range(5))
    + rect(395, 120, 14, 270, '#c9ced8', 6) + T(400, 580, 'A layer of sugar stays at the bottom', 's') + T(580, 480, 'sugar', 's', 'start'))
put(EQ, 'roots.0', title('Level beam') + rect(386, 170, 28, 300, '#8f8f98', 6) + rect(300, 470, 200, 24, '#8f8f98', 8) + thin(180, 190, 620, 190, INK, 12)
    + thin(210, 190, 210, 300, INK, 4) + thin(590, 190, 590, 300, INK, 4) + path('M150,300 Q210,340 270,300Z', '#dfe3ea') + path('M530,300 Q590,340 650,300Z', '#dfe3ea')
    + poly([(190, 292), (212, 250), (232, 292)], '#fff') + glass(550, 240, SALTW, 80, 60) + T(210, 380, 'salt crystal', 's') + T(590, 380, 'salty water', 's'))
put(EQ, 'term.3', title('Closed container') + rect(120, 260, 160, 180, '#e8f4fb', 20) + rect(165, 215, 70, 50, '#e8f4fb', 6) + rect(160, 200, 80, 22, BROWN, 6)
    + ''.join(dot(150 + (k * 37) % 100, 290 + (k * 53) % 130, 5, BLUE) for k in range(8)) + T(200, 480, 'Stoppered flask', 's') + T(200, 520, 'closed: nothing gets out', 's')
    + el(580, 320, 150, 36, '#6b6f86') + rect(430, 340, 300, 20, '#4a4f66', 6) + flame(540, 420, .8) + flame(620, 420, .8) + ar(520, 280, 520, 170, BLUE, 4) + ar(620, 280, 640, 180, BLUE, 4)
    + T(580, 480, 'Open pan', 's') + T(580, 520, 'gas drifts away', 's'))
put(EQ, 'term.5', title('Equilibrium') + rect(300, 140, 200, 360, '#e8f4fb', 30) + rect(300, 330, 200, 170, '#d8eaf2', 30) + rect(340, 100, 120, 44, '#e8593b', 8)
    + ar(360, 330, 360, 220, GREEN, 6) + ar(440, 220, 440, 320, RED, 6) + bubbles(400, 440, 4, 80, 60)
    + T(260, 270, 'CO2 leaves liquid', 's', 'end') + T(540, 270, 'CO2 returns', 's', 'start') + T(400, 560, 'Both ways, at the same speed', 's'))
put(EQ, 'term.11', title('Dissolve') + glass(130, 230, WATER, 200, 220) + ''.join(dot(180 + (k * 29) % 100, 330 + (k * 41) % 90, 3, '#6b7a8f') for k in range(10))
    + glass(470, 230, WATER, 200, 220) + ''.join(el(520 + k * 28, 425, 14, 8, '#d9c288') for k in range(5)) + T(230, 490, 'Salt: dissolves', 's') + T(570, 490, 'Sand: does not', 's')
    + T(230, 200, 'vanishes into water', 's') + T(570, 200, 'sinks and stays', 's'))
put(EQ, 'term.12', title('Saturated solution') + glass(300, 200, SALTW, 200, 260) + heap(400, 460, '#fff') + T(400, 540, 'No more salt dissolves: 36 g in 100 g water', 's') + T(400, 160, 'extra salt just sits', 's'))
put(EQ, 'term.26', title('Steady state') + tap(260, 120) + thin(335, 174, 335, 250, BLUE, 8) + bucket(240, 250, .6)
    + dashed([(440, 314), (520, 314)], RED, 3) + T(580, 352, 'level stays', 's', 'start') + ar(235, 420, 150, 470, BLUE, 4) + T(150, 510, 'water leaves', 's')
    + T(200, 160, 'water in', 's') + T(400, 570, 'In = out, so the level holds', 's'))
put(EQ, 'expl.0', title('Both ways at once') + rect(150, 150, 500, 300, '#e8f4fb', 30) + ar(250, 260, 550, 260, GREEN, 8) + ar(550, 340, 250, 340, RED, 8)
    + T(400, 235, 'forward', 's') + T(400, 385, 'backward', 's') + T(400, 520, 'One closed container', 's'))
put(EQ, 'expl.5', title('Leaving and returning') + glass(280, 200, WATER, 240, 280) + heap(400, 480, '#fff')
    + ar(340, 400, 320, 260, GREEN, 5) + ar(480, 260, 470, 380, RED, 5) + T(220, 260, 'leaves', 's', 'end') + T(560, 260, 'returns', 's', 'start') + T(400, 560, 'Same number each way: the heap stays the same', 's'))
put(EQ, 'expl.10', title('Pressing a gas') + rect(60, 220, 280, 110, '#eaf6ff', 16) + rect(300, 205, 14, 140, '#8f8f98', 5) + rect(314, 270, 70, 12, '#8f8f98', 5)
    + ''.join(circ(100 + (k % 3) * 70, 250 + (k // 3) * 55, 12, BLUE) for k in range(6)) + T(200, 380, 'Before', 's')
    + rect(440, 220, 300, 110, '#eaf6ff', 16) + rect(560, 205, 14, 140, '#8f8f98', 5) + rect(574, 270, 150, 12, '#8f8f98', 5)
    + ''.join(circ(470 + (k % 3) * 30, 245 + (k // 3) * 40, 12, BLUE) for k in range(6)) + T(540, 380, 'After', 's')
    + ar(700, 160, 640, 200, RED, 6) + T(400, 500, 'Same molecules, in less room', 's'))
put(EQ, 'expl.16', title('Two kinds of steady')
    + glass(80, 230, '#f2b8d0', 130, 170) + glass(290, 230, '#f2b8d0', 130, 170) + ar(215, 290, 285, 290) + ar(285, 340, 215, 340) + T(250, 450, 'Both tumblers tinted:', 's') + T(250, 490, 'ink swaps, levels stay', 's')
    + tap(470, 150) + thin(545, 204, 545, 270, BLUE, 8) + bucket(480, 270, .6) + T(570, 520, 'bucket level steady', 's'))
put(EQ, 'setup.e2.0', title('Pour through the filter') + g(rect(-50, -60, 100, 120, '#e8e0d0', 10) + rect(-44, -30, 88, 84, '#d9d2c0', 6) + poly([(50, -60), (80, -66), (50, -40)], '#e8e0d0'), 200, 190, 1, 40) + ar(255, 270, 340, 320, '#8a8a70', 5)
    + poly([(330, 280), (470, 280), (420, 360), (380, 360)], '#fff') + thin(400, 360, 400, 430, BLUE, 6) + jar(330, 420, 140, 130, WATER) + T(400, 580, 'Jar', 's'))
put(EQ, 'setup.e2.1', title('Weigh and draw round') + rect(60, 400, 260, 24, '#8f8f98', 8) + rect(80, 330, 220, 70, '#c9ced8', 8) + poly([(160, 330), (190, 270), (220, 300), (250, 330)], '#fff')
    + T(190, 470, 'Weigh it', 's')
    + rect(420, 220, 300, 260, '#fff', 4) + ''.join(thin(420 + k * 30, 220, 420 + k * 30, 480, '#bfe3f5', 2) for k in range(1, 10)) + ''.join(thin(420, 220 + k * 30, 720, 220 + k * 30, '#bfe3f5', 2) for k in range(1, 8))
    + f'<polygon points="500,380 540,300 590,330 620,380 570,420" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="3 3"/>' + T(570, 520, 'Draw round it', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

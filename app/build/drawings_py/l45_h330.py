"""Code-drawn diagrams for Science L5 units (batch h330: bones, food energy, chemistry cards, rhythms, electricity...).
python3 app/build/drawings_py/l45_h330.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import rect, path, thin, dashed, T, title, ground, sc, pol, arc, sine, wl, sun, drop, stars, clock, brain

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
BONE = '#f3e6c4'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def lbl(x, y, s, c='s'): return T(x, y, s, c)
def box(x, y, w, h, f='#fff', r=12): return rect(x, y, w, h, f, r)
def bone(cx, cy, L, th, rot=0, f=BONE):
    b = rect(-L / 2, -th / 2, L, th, f, th / 3)
    for sx in (-1, 1):
        for sy in (-1, 1): b += circ(sx * (L / 2 - 4), sy * (th / 2 + 2), th * .55, f)
    b += rect(-L / 2 + 6, -th / 2 + 3, L - 12, th - 6, f, th / 3).replace('class="o"', 'stroke="none"')
    return g(b, cx, cy, 1, rot)
def mag(cx, cy, r, inner, sx, sy, dsx):
    return circ(cx, cy, r, '#fff') + inner + thin(sx, sy, cx - r * .7, cy + r * .6, GREY, 3)

# ---- bones and joints ----
U = 'sci.body.bones-and-joints.L5'
put(U, 'term.0', title('Three different tissues')
    + box(40, 110, 220, 330) + bone(150, 270, 190, 50, 90) + lbl(150, 480, 'bone')
    + box(290, 110, 220, 330)
    + rect(310, 150, 180, 40, '#f2c9a0', 6) + rect(310, 190, 180, 120, '#f4a6b8', 6) + rect(310, 310, 180, 100, '#fff2b0', 6)
    + ''.join(dot(325 + k * 30, 250, 6, '#c46f8a') for k in range(6)) + lbl(400, 480, 'skin')
    + box(540, 110, 220, 330)
    + ''.join(wl([(560 + i, 150 + k * 50 + 8 * math.sin(i / 14 + k)) for i in range(0, 181, 6)], '#c0392b', 22) + wl([(560 + i, 150 + k * 50 + 8 * math.sin(i / 14 + k)) for i in range(0, 181, 6)], '#e8593b', 16) for k in range(6))
    + lbl(650, 480, 'heart muscle'))
put(U, 'term.1', title('A bone is built of living cells')
    + bone(190, 495, 230, 50, -15)
    + circ(540, 270, 190, '#fff')
    + ''.join(f'<path d="M{385},{200+k*40} Q540,{190+k*40+20} 695,{200+k*40}" fill="none" stroke="#e5d4a6" stroke-width="10" opacity=".7"/>' for k in range(1, 5))
    + ''.join(el(x, y, 20, 14, '#c9a2d8', 0) + dot(x, y, 5, '#7a4a8a') + thin(x + 20, y, x + 38, y - 8, '#7a4a8a', 3) + thin(x - 20, y, x - 38, y + 8, '#7a4a8a', 3) for x, y in ((450, 240), (560, 300), (480, 350), (610, 230), (430, 320)))
    + lbl(540, 505, 'cells, seen with a microscope') + lbl(540, 540, 'too small for the eye alone'))
put(U, 'term.3', title('A broken bone bleeds')
    + rect(120, 200, 260, 160, BONE, 20) + rect(420, 200, 260, 160, BONE, 20)
    + rect(150, 225, 230, 110, '#f4b6c6', 10) + rect(420, 225, 230, 110, '#f4b6c6', 10)
    + wl([(150, 250), (380, 250)], RED, 8) + wl([(150, 310), (380, 310)], RED, 8) + wl([(420, 250), (650, 250)], RED, 8) + wl([(420, 310), (650, 310)], RED, 8)
    + ''.join(drop(400 + (k - 1) * 6, 400 + k * 22, .8 - k * .1, RED) for k in range(2))
    + lbl(250, 400, 'blood vessels run') + lbl(250, 428, 'through the bone') + lbl(540, 160, 'crack = vessels torn', 's').replace('540', '540'))
put(U, 'term.4', title('Why a break hurts')
    + g(brain('#ffb347'), 580, 190, .55)
    + rect(90, 400, 240, 70, BONE, 20) + rect(470, 400, 240, 70, BONE, 20) + poly([(330, 400), (350, 430), (330, 470), (470, 470), (450, 430), (470, 400)], '#fff6e0')
    + wl([(400, 420), (400, 340), (470, 300), (540, 280), (585, 250)], '#e0a800', 6)
    + '<path d="M340,435 l14,-20 l-8,0 l12,-24" fill="none" stroke="#e8593b" stroke-width="5"/>'
    + lbl(250, 540, 'nerves send pain messages') + lbl(640, 320, 'brain', 's') + T(250, 340, 'ouch!', 't'))
put(U, 'term.16', title('Bone bends a little: more bone')
    + rect(60, 170, 280, 120, '#fff', 12)
    + f'<path class="o" d="M85,240 Q200,195 315,240" fill="none" style="stroke-width:34;stroke:{BONE}"/>'
    + f'<path d="M85,215 Q200,170 315,215" fill="none" stroke="{INK}" stroke-width="40" opacity=".0"/>'
    + arrow(200, 125, 200, 190) + lbl(200, 110, 'load bends it')
    + el(200, 360, 36, 26, '#c9a2d8') + dot(200, 360, 8, '#7a4a8a') + lbl(200, 425, 'osteocyte feels it')
    + arrow(200, 295, 200, 322)
    + arrow(360, 360, 440, 360) + lbl(400, 330, 'calls')
    + rect(460, 170, 300, 120, '#fff', 12) + f'<path class="o" d="M485,245 Q610,210 735,245" fill="none" style="stroke-width:56;stroke:{BONE}"/>'
    + lbl(610, 425, 'more bone is laid down') + lbl(610, 150, 'thicker, stronger'))

# ---- energy: goose ----
def goose(f='#c9ced8', s=1):
    b = el(0, 0, 50, 20, f) + f'<path class="o" d="M-40,-8 Q-95,-4 -110,-20 L-60,-18Z" fill="{f}"/>' + wl([(38, -8), (62, -36), (72, -52)], INK, 14) + wl([(38, -8), (62, -36), (72, -52)], f, 8)
    b += el(80, -56, 14, 9, '#fff') + dot(84, -58, 3) + poly([(92, -56), (108, -52), (92, -50)], '#f28c28')
    b += f'<path class="o" d="M-10,-14 Q-30,-80 -60,-96 Q10,-80 30,-14Z" fill="{f}"/>'
    return sc(b, 0, 0, s)
put('sci.body.energy-from-food.L5', 'term.13', title('Bar-headed goose: store shrinks on the way')
    + f'<path d="M80,430 Q400,200 720,430" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="9 8"/>'
    + sc(goose(), 140, 380, .7) + sc(goose(), 400, 275, .7) + sc(goose(), 660, 380, .7)
    + ''.join(rect(x, 480, 120, 26, '#fff', 6) + rect(x, 480, 120 * f, 26, ORG, 6) + lbl(x + 60, 535, 'fat store') for x, f in ((80, 1), (340, .55), (600, .2))))

# ---- kidneys ----
LG = '<defs><linearGradient id="mix" x1="0" x2="1"><stop offset=".3" stop-color="#8fd0c0"/><stop offset=".75" stop-color="#4aa3df"/></linearGradient></defs>'
put('sci.body.kidneys-and-waste.L5', 'term.19', LG + '<rect width="800" height="600" fill="url(#mix)"/>'
    + '<path class="o" d="M-10,-10 L810,-10 L810,150 L560,170 L420,200 L330,250 L-10,250Z" fill="#9bd36b"/>'
    + '<path class="o" d="M-10,370 L330,370 L420,430 L560,470 L810,460 L810,610 L-10,610Z" fill="#9bd36b"/>'
    + ''.join(circ(x, 232 - (x > 250) * (x - 250) * .5, 15, '#2f8f3a') for x in (70, 120, 170, 220, 270)) + ''.join(circ(x, 388 + (x > 250) * (x - 250) * .4, 15, '#2f8f3a') for x in (70, 120, 170, 220, 270, 320))
    + arrow(60, 310, 230, 310) + lbl(330, 316, 'mixing', 's')
    + T(400, 60, 'Where a river meets the sea', 't') + lbl(150, 350, 'fresh river water') + lbl(640, 320, 'salty sea water') + lbl(150, 160, 'mangrove trees on the bank') + lbl(400, 540, 'seen from above'))

def atom(x, y, r, f, s=''):
    return circ(x, y, r, f) + (T(x, y + 7, s, 's') if s else '')
def mol2(x, y, f, r=20, vertical=False):
    return (atom(x, y - r * .8, r, f) + atom(x, y + r * .8, r, f)) if vertical else (atom(x - r * .8, y, r, f) + atom(x + r * .8, y, r, f))
def nh3(x, y):
    return ''.join(thin(x, y, x + dx, y + dy, INK, 4) for dx, dy in ((-34, 28), (34, 28), (0, -38))) + atom(x, y, 22, BLUE) + atom(x - 34, y + 28, 14, '#fff') + atom(x + 34, y + 28, 14, '#fff') + atom(x, y - 38, 14, '#fff')
def spoon(x, y, f, rot=-30):
    return g(rect(-8, 0, 16, 120, '#c9ced8', 6) + el(0, -8, 34, 24, '#c9ced8') + el(0, -10, 26, 16, f), x, y, 1, rot)

# ---- chemistry cards ----
def water(x, y, hs):
    return ''.join(thin(x, y, x + dx, y + dy, INK, 4) for dx, dy in hs) + atom(x, y, 36, '#e8593b', 'O') + ''.join(atom(x + dx, y + dy, 20, '#fff', 'H') for dx, dy in hs)
put('sci.chemistry.bonds.L5', 'term.40', title('Hydrogen bond: defined anew in 2011')
    + water(220, 420, ((58, -40), (-45, 52))) + water(570, 250, ((50, 48), (60, -45)))
    + f'<line x1="285" y1="383" x2="530" y2="262" stroke="{INK}" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round"/>'
    + lbl(330, 290, 'hydrogen bond') + lbl(400, 530, 'IUPAC, the world body of chemists,') + lbl(400, 560, 'wrote the new definition'))
def pie(cx, cy, r, frac, f1, f2):
    x, y = pol(cx, cy, r, frac * 360)
    return circ(cx, cy, r, f2) + f'<path class="o" d="M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 {1 if frac>.5 else 0} 1 {x:.0f},{y:.0f}Z" fill="{f1}"/>'
put('sci.chemistry.electrochemistry.L5', 'term.29', title('Cobalt: more than half is mined in one country')
    + rect(70, 200, 200, 200, '#3b6fd0', 16) + T(170, 330, 'Co', 't').replace('class="t"', 'class="t" style="font-size:80px;fill:#fff;stroke:none"') + lbl(170, 440, 'cobalt', 't')
    + pie(560, 300, 150, .6, '#e8a03b', '#c9ced8')
    + lbl(560, 135, 'DR Congo: more than half', 's') + lbl(560, 500, 'all other countries together') + lbl(630, 310, 'DR Congo', 's').replace('class="s"', 'class="s" style="font-size:20px"'))
U = 'sci.chemistry.elements.L5'
SY = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca'.split()
def cell(z, col, row):
    c = {2: BLUE, 10: BLUE, 18: BLUE, 3: ORG, 11: ORG, 19: ORG, 9: '#c8e06a', 17: '#c8e06a'}.get(z, '#fff')
    x, y = 80 + col * 80, 130 + row * 90
    return rect(x, y, 74, 76, c, 8) + T(x + 37, y + 36, SY[z - 1], 't') + T(x + 37, y + 64, str(z), 's').replace('class="s"', 'class="s" style="font-size:16px"')
cells = cell(1, 0, 0) + cell(2, 7, 0) + ''.join(cell(z, (z - 3) % 8, 1 + (z - 3) // 8) for z in range(3, 21))
put(U, 'term.7', title('Every eighth element is alike') + cells

    + circ(60, 560, 12, BLUE) + T(80, 568, 'gas that does almost nothing', 's', 'start') + circ(430, 560, 12, ORG) + T(450, 568, 'soft metal', 's', 'start') + circ(590, 560, 12, '#c8e06a') + T(610, 568, 'pale gas', 's', 'start'))
put(U, 'term.15', title('A lithium atom: about 145 picometres')
    + circ(300, 310, 170, '#f7d6e0') + circ(300, 310, 170, 'none') + circ(300, 310, 26, RED) + T(300, 318, 'Li', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + f'<line x1="328" y1="310" x2="470" y2="310" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>' + lbl(385, 295, '~145 pm')
    + lbl(300, 530, 'edges of an atom are fuzzy') + rect(540, 200, 220, 200, '#fff', 12) + lbl(650, 260, '1 picometre =') + lbl(650, 300, 'one trillionth') + lbl(650, 340, 'of a metre'))

U = 'sci.chemistry.equilibrium.L5'
put(U, 'term.7', title('K shows where a reaction settles')
    + lbl(400, 120, 'acid + alcohol  \u21cc  ester + water') + lbl(400, 160, 'at room temperature: K is about 4')
    + T(400, 300, 'K  =', 't', 'end').replace('x="400"', 'x="250"') + thin(280, 292, 560, 292, INK, 4)
    + T(420, 270, '[ester] \u00d7 [water]', 't') + T(420, 332, '[acid] \u00d7 [alcohol]', 't')
    + box(80, 400, 640, 130, '#fff') + lbl(400, 450, 'Same temperature, another reaction:') + lbl(400, 490, 'K can be tiny or huge')
    )
put(U, 'term.10', title('A hot star: atoms lose and regain electrons')
    + g(circ(0, 0, 95, '#ffd84a') + ''.join(thin(math.cos(a) * 110, math.sin(a) * 110, math.cos(a) * 140, math.sin(a) * 140, '#f2a516', 7) for a in [k * math.pi / 6 for k in range(12)]), 165, 215, 1)
    + lbl(165, 360, 'hot star')
    + circ(460, 300, 120, 'none').replace('class="o"', 'class="o" stroke-dasharray="6 8" opacity=".5"') + circ(460, 300, 22, RED) + circ(460 + 120 * math.cos(2.3), 300 - 120 * math.sin(2.3), 14, BLUE) + lbl(460, 310, '+', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + circ(640, 190, 14, BLUE) + lbl(640, 160, 'electron')
    + f'<path class="o n" d="M540,240 Q600,170 620,190" marker-end="url(#a)"/>' + lbl(610, 250, 'lost', 's')
    + f'<path class="o n" d="M650,215 Q640,300 560,330" marker-end="url(#a)"/>' + lbl(700, 300, 'regained', 's')
    + lbl(460, 480, 'atom nucleus (+) with its electrons') )
put(U, 'term.14', title('More N\u2082 in: some is used up making more NH\u2083')
    + mol2(110, 200, BLUE) + lbl(110, 255, 'N\u2082') + lbl(190, 205, '+', 't') + mol2(260, 170, '#fff') + mol2(260, 230, '#fff') + mol2(330, 200, '#fff') + lbl(295, 295, '3 H\u2082')
    + lbl(420, 205, '\u21cc', 't') + nh3(520, 200) + nh3(660, 200) + lbl(590, 295, '2 NH\u2083')
    + ''.join(mol2(90 + k * 70, 430, BLUE) for k in range(3)) + lbl(170, 485, 'extra N\u2082 poured in') + arrow(110, 385, 110, 280)
    + arrow(590, 310, 590, 350) + nh3(590, 430) + lbl(590, 505, 'more NH\u2083 forms'))

U = 'sci.chemistry.metals-and-colours.L5'
put(U, 'term.22', title('Heme: an iron atom in a flat ring')
    + circ(400, 310, 170, '#c0392b') + circ(400, 310, 100, CREAM) + circ(400, 310, 40, '#8f9bb0') + T(400, 321, 'Fe', 't')
    + ''.join(circ(400 + 135 * math.cos(a), 310 + 135 * math.sin(a), 16, '#e8593b') for a in [k * math.pi / 2 + math.pi / 4 for k in range(4)])
    + lbl(400, 540, 'the red part of your blood holds iron this way'))
def nail(x, y, r): return g(rect(-70, -6, 140, 12, '#9aa3b2', 4) + el(-78, 0, 18, 18, '#9aa3b2') + poly([(70, -6), (95, 0), (70, 6)], '#9aa3b2'), x, y, 1, r)
put(U, 'expl.1', title('Iron rusts. Copper turns blue and green.')
    + box(30, 100, 350, 400) + nail(150, 230, -25) + '<path class="o" d="M200,420 Q270,300 340,420Z" fill="#d2691e"/>' + '<path class="o" d="M170,420 Q210,370 240,420Z" fill="#e07b30"/>'
    + lbl(180, 160, 'iron nail') + lbl(270, 340, 'rust') + lbl(205, 470, 'iron + air + water')
    + box(420, 100, 350, 400) + g(''.join(f'<ellipse cx="0" cy="{k * 14}" rx="60" ry="9" fill="none" stroke="#b87333" stroke-width="7"/>' for k in range(6)), 520, 200, 1)
    + ''.join(poly([(x, y), (x + 20, y - 40), (x + 40, y), (x + 20, y + 10)], '#3b82e0') for x, y in ((450, 420), (500, 430), (550, 415))) + lbl(520, 340, 'blue crystals')
    + el(690, 410, 40, 28, '#3fa88a') + lbl(690, 350, 'green stone') + lbl(520, 160, 'copper wire') + lbl(595, 470, 'copper: blue and green'))
def cup(x, y, f, label, sub=''):
    return (f'<path class="o" d="M{x-55},{y} L{x+55},{y} L{x+42},{y+100} Q{x},{y+112} {x-42},{y+100}Z" fill="#fff"/>'
            + f'<path d="M{x-52},{y+16} L{x+52},{y+16} L{x+40},{y+98} Q{x},{y+108} {x-40},{y+98}Z" fill="{f}"/>'
            + f'<path class="o n" d="M{x+53},{y+25} q40,5 0,50"/>' + lbl(x, y + 150, label))
put(U, 'expl.13', title('Tea and iron: lemon changes the colour')
    + rect(300, 90, 200, 150, '#e6f0f5', 14) + rect(304, 140, 192, 96, '#e8d08a', 10) + sc(nail(0, 0, 20), 360, 195, .6) + sc(nail(0, 0, -15), 440, 200, .6) + lbl(400, 280, 'rusty nails in vinegar').replace('400', '400')
    + cup(120, 340, '#a0522d', 'plain tea') + cup(300, 340, '#2b2230', 'tea + iron') + cup(480, 340, '#e0c89a', 'lemon first') + cup(660, 340, '#6a5a58', 'iron, then lemon'))
U = 'sci.chemistry.reaction-energy.L5'
put(U, 'term.4', title('A hit, but will they react?')
    + circ(210, 330, 60, BLUE) + circ(520, 330, 60, ORG) + ''.join(thin(60, 300 + k * 30, 120, 300 + k * 30, INK, 5) for k in range(3))
    + arrow(280, 330, 440, 330) + T(520, 190, '?', 't').replace('class="t"', 'class="t" style="font-size:72px"') + lbl(360, 440, 'a collision is not always enough'))
put(U, 'term.16', title('1000 joules = 1 kilojoule')
    + ''.join(dot(60 + i * 8, 170 + j * 8, 2.6, BLUE) for i in range(30) for j in range(33)) + circ(590, 300, 90, BLUE) + arrow(330, 310, 480, 310)
    + lbl(590, 440, '1 kJ') + lbl(180, 470, '1000 small dots'))
put(U, 'term.22', title('Reactants: powder and liquid')
    + spoon(150, 160, '#fff') + spoon(300, 160, '#4aa3df') + lbl(150, 340, 'powder') + lbl(300, 340, 'liquid')
    + arrow(400, 270, 560, 270) + box(590, 200, 160, 140, '#fff') + T(670, 285, '?', 't').replace('class="t"', 'class="t" style="font-size:72px"') + lbl(670, 380, 'what forms?'))
put(U, 'term.37', title('Heat given out vs spreading out')
    + thin(400, 190, 400, 450, INK, 8) + rect(250, 430, 300, 24, BROWN, 6) + circ(400, 190, 14, YEL) + thin(150, 190, 650, 190, INK, 8)
    + ''.join(thin(x, 190, x + dx, 300, INK, 3) for x, dx in ((150, 40), (150, -0), (250, 0))) * 0
    + thin(150, 190, 100, 310, INK, 3) + thin(150, 190, 200, 310, INK, 3) + el(150, 315, 80, 14, '#c9ced8')
    + thin(650, 190, 600, 310, INK, 3) + thin(650, 190, 700, 310, INK, 3) + el(650, 315, 80, 14, '#c9ced8')
    + ''.join(wl([(120 + k * 30, 290), (110 + k * 30, 265), (130 + k * 30, 245)], RED, 5) for k in range(3))
    + ''.join(dot(x, y, 6, BLUE) for x, y in ((590, 295), (625, 285), (660, 295), (700, 285), (610, 265), (680, 262), (640, 238), (710, 250)))
    + lbl(150, 370, 'heat') + lbl(650, 370, 'spreading out'))
put(U, 'term.38', title('A big drop pulls a small climb')
    + circ(400, 150, 36, '#c9ced8') + dot(400, 150, 8) + thin(364, 150, 250, 400, INK, 4) + thin(436, 150, 560, 300, INK, 4)
    + rect(190, 400, 120, 90, ORG, 8) + lbl(250, 455, 'big', 's') + rect(520, 300, 80, 60, BLUE, 8) + lbl(560, 337, 'small', 's')
    + arrow(120, 360, 120, 470) + lbl(120, 340, 'down') + arrow(690, 360, 690, 270) + lbl(690, 395, 'up'))

def lotus(x, y, s=1):
    b = ''.join(el(0, -34, 20, 42, '#f4a6c8', a) for a in (-70, -40, 40, 70)) + el(0, -40, 20, 44, '#f8bdd6') + el(0, -26, 36, 14, YEL)
    return g(b, x, y, s)
def pad(x, y, rx, ry): return el(x, y, rx, ry, '#4f9a3a')
def hand(x, y):
    return rect(x - 55, y - 30, 110, 60, '#e8b48a', 24) + ''.join(rect(x - 52 + k * 26, y - 62, 22, 50, '#e8b48a', 11) for k in range(4)) + rect(x - 82, y - 14, 44, 22, '#e8b48a', 11)
put(U, 'expl.4', title('Three things that take heat in')
    + box(30, 120, 240, 360) + hand(150, 330) + poly([(120, 255), (180, 255), (180, 295), (120, 295)], '#d9f0fa').replace('<polygon class="o"', '<polygon class="o" opacity=".9"') + lbl(150, 450, 'ice on a palm')
    + arrow(40, 250, 100, 270) + arrow(260, 250, 200, 270)
    + box(280, 120, 240, 360) + f'<path class="o" d="M350,250 Q335,350 400,400 Q465,350 450,250Z" fill="#c9774a"/>' + ''.join(drop(x, y, .4) for x, y in ((345, 330), (385, 360), (430, 320), (455, 350))) + lbl(400, 450, 'clay pot sweats')
    + arrow(290, 300, 340, 300) + arrow(510, 300, 460, 300)
    + box(530, 120, 240, 360) + rect(590, 260, 120, 90, '#bfe3f5', 18) + T(650, 316, '\u2744', 't') + lbl(650, 450, 'cold pack')
    + arrow(570, 240, 610, 265) + arrow(730, 240, 690, 265)
    + lbl(400, 560, 'arrows: heat flows in'))
put(U, 'story.2', '<rect width="800" height="360" fill="#aab4c8"/><rect y="360" width="800" height="240" fill="#6aa0b4"/>' + circ(640, 90, 6, '#fff')
    + rect(70, 100, 250, 320, '#2a2f45', 24) + rect(100, 130, 190, 130, '#cfe8d0', 10) + T(195, 235, '32', 't').replace('class="t"', 'class="t" style="font-size:96px;stroke:none"')
    + circ(195, 340, 30, '#c9ced8') + lbl(195, 450, 'thermometer')
    + pad(520, 440, 150, 30) + pad(700, 480, 80, 18) + lotus(540, 440, 1.7) + lbl(540, 560, 'open lotus') + lbl(640, 135, 'one star', 's'))
put(U, 'story.4', '<rect width="800" height="380" fill="#ffe0a0"/><rect y="380" width="800" height="220" fill="#5aa6c0"/>' + circ(400, 380, 90, '#ffb347') + '<rect x="300" y="380" width="200" height="100" fill="#5aa6c0"/>'
    + ''.join(wl([(x, 380), (x + 12, 300), (x + 6, 220)], '#7a5230', 14) + ''.join(el(x + 6 + dx, 220 + dy, 60, 10, '#3b8f3a', a) for dx, dy, a in ((-40, 6, -25), (40, 6, 25), (0, -12, 0))) for x in (80, 140))
    + ''.join(pad(x, y, 60, 14) for x, y in ((260, 520), (520, 540), (660, 500))) + lotus(520, 535, .8)
    + f'<g opacity=".7"><path class="o n" d="M540,120 A70,70 0 0 1 620,180" marker-end="url(#a)"/><path class="o n" d="M610,215 A70,70 0 0 1 560,250" marker-end="url(#a)"/><path class="o n" d="M520,235 A70,70 0 0 1 495,160" marker-end="url(#a)"/><path class="o n" d="M505,130 A70,70 0 0 1 530,115" marker-end="url(#a)"/></g>'
    + lbl(560, 90, 'Sun') + lbl(660, 200, 'leaf') + lbl(560, 275, 'flower') + lbl(440, 180, 'air'))

# ---- reaction speed ----
U = 'sci.chemistry.reaction-speed.L5'
put(U, 'term.11', title('Nickel speeds up making vanaspati')
    + rect(250, 200, 300, 270, '#ffe38a', 20) + rect(250, 200, 300, 40, '#ffd24a', 20)
    + ''.join(dot(300 + (k * 71) % 200, 330 + (k * 53) % 110, 9, '#8f9bb0') for k in range(8)) + lbl(400, 520, 'nickel grains in the oil')
    + ''.join(circ(290 + k * 55, 270 + (k % 2) * 30, 14, '#fff') + T(290 + k * 55, 277 + (k % 2) * 30, 'H', 's').replace('class="s"', 'class="s" style="font-size:16px;stroke:none"') for k in range(5)) + lbl(400, 160, 'hydrogen added to oil'))
put(U, 'term.15', title('Idli, roti and rice are full of starch')
    + ''.join(el(100 + k * 70, 390, 60, 30, '#fff') for k in range(3)) + ''.join(el(100 + k * 70, 370 - k * 0, 55, 40, '#f4f0e6') for k in range(2)) + lbl(165, 470, 'idli')
    + circ(400, 330, 90, '#e8c88a') + ''.join(dot(340 + k * 30, 300 + (k % 3) * 30, 7, '#b88a4a') for k in range(5)) + lbl(400, 470, 'roti')
    + f'<path class="o" d="M570,330 Q580,450 650,450 Q720,450 730,330Z" fill="#fff"/>' + ''.join(el(600 + (k * 29) % 100, 350 + (k * 17) % 30, 12, 7, '#f4f0e6', k * 40) for k in range(8)) + lbl(650, 500, 'boiled rice'))
put(U, 'term.24', title('Aspirin blocks a pain-signal enzyme')
    + f'<path class="o" d="M150,250 Q150,130 300,130 Q430,130 430,250 Q430,340 330,350 L330,300 Q300,270 270,300 L270,350 Q150,350 150,250Z" fill="#c9a2d8"/>'
    + g(rect(-30, -14, 60, 28, '#fff', 14) + thin(0, -14, 0, 14, INK, 3), 300, 285, 1, 0) + lbl(300, 215, 'enzyme', 's')
    + lbl(300, 400, 'aspirin sits in the pocket', 's') + circ(560, 280, 36, ORG) + thin(520, 245, 465, 190, GREY, 5).replace('stroke="#8f8f98"', 'stroke="#8f8f98" stroke-dasharray="6 6"') + lbl(560, 345, 'no pain signal made', 's')
    + T(500, 240, '\u2716', 't').replace('class="t"', 'class="t" style="fill:#e8593b;stroke:none"'))
put(U, 'term.39', title('Enzymes shaped over billions of years')
    + ''.join(f'<path class="o" d="M{x-60},{y+30} Q{x-80},{y-50} {x},{y-60} Q{x+80},{y-50} {x+60},{y+30} L{x+20},{y+30} Q{x},{y-10+k*8} {x-20},{y+30}Z" fill="{c}"/>' for k, (x, y, c) in enumerate(((140, 300, '#d8c8e8'), (400, 300, '#c9a2d8'), (660, 300, '#a870c0'))))
    + arrow(215, 300, 320, 300) + arrow(475, 300, 580, 300) + lbl(140, 400, 'long ago') + lbl(400, 400, 'later') + lbl(660, 400, 'today') + lbl(400, 500, 'living beings changed them, step by step'))
put(U, 'term.42', title('Femtochemistry: filming a reaction')
    + ''.join(circ(110 + k * 250, 300, 40, BLUE) + circ(230 + k * 250 + k * 40, 300, 32, ORG) + (thin(150 + k * 250, 300, 198 + k * 250, 300, INK, 6) if k == 0 else '') for k in range(0, 1))
    + circ(480, 300, 40, BLUE) + circ(590 + 0, 300, 32, ORG) + thin(520, 300, 560, 300, INK, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="4 6"')
    + circ(620, 300, 0, BLUE) + circ(560, 300, 0, BLUE) + lbl(130, 400, 'bonded') + lbl(540, 400, 'coming apart') + arrow(300, 300, 400, 300) + lbl(350, 270, 'flash!')
    + lbl(400, 500, 'a femtosecond is a millionth of a billionth of a second'))

def enzyme(x, y, f='#c9a2d8', s=1):
    return g(f'<path class="o" d="M-130,0 Q-130,-110 0,-110 Q130,-110 130,0 Q130,90 50,100 L50,40 Q0,0 -50,40 L-50,100 Q-130,90 -130,0Z" fill="{f}"/>', x, y, s)
put(U, 'term.47', title('The cell\'s protein-maker has RNA at its core')
    + el(300, 330, 150, 110, '#f0c27a') + el(300, 250, 110, 70, '#e0a050') + el(300, 330, 40, 22, '#e8593b')
    + lbl(300, 337, 'RNA', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + ''.join(circ(520 + k * 40, 150 + (k % 2) * 25, 18, c) for k, c in enumerate((BLUE, GREEN, YEL, PINK, ORG))) + lbl(620, 110, 'amino acids joined in a chain')
    + arrow(450, 330, 520, 230) + lbl(300, 480, 'ribosome') + lbl(300, 525, 'its working centre is RNA'))
put(U, 'expl.9', title('A blocked enzyme, an oiled pickle')
    + enzyme(210, 300) + g(rect(-30, -20, 60, 40, '#e8593b', 12), 210, 372, 1) + lbl(210, 470, 'blocker in the pocket') + circ(110, 470, 0, '#fff')
    + sc(rect(-26, -20, 52, 40, YEL, 8), 340, 220, 1) + arrow(325, 235, 285, 330).replace('<line', '<line stroke-dasharray="5 6"') + lbl(380, 150, 'real substrate') + lbl(380, 180, 'cannot get in')
    + rect(520, 200, 220, 270, '#e6f0f5', 24) + rect(526, 250, 208, 214, '#e8e0a0', 18) + rect(526, 215, 208, 40, '#ffd24a', 12)
    + ''.join(el(590 + k * 50, 380 + (k % 2) * 30, 22, 14, '#7ab648', 20) for k in range(3)) + lbl(630, 520, 'oil layer keeps air out'))
put(U, 'expl.11', title('A leaf: some light is used, green bounces')
    + sun(120, 120, 40) + circ(120, 120, 40, YEL)
    + f'<path class="o" d="M210,330 Q360,200 570,300 Q420,450 210,330Z" fill="#4f9a3a"/>' + thin(230, 335, 540, 300, INK, 3)
    + f'<line x1="180" y1="170" x2="330" y2="270" stroke="{RED}" stroke-width="6" marker-end="url(#a)"/>' + f'<line x1="150" y1="180" x2="270" y2="290" stroke="{BLUE}" stroke-width="6" marker-end="url(#a)"/>'
    + f'<line x1="400" y1="270" x2="460" y2="160" stroke="{GREEN}" stroke-width="7" marker-end="url(#a)"/>' + lbl(520, 130, 'green bounces back') + lbl(110, 290, 'red + blue taken in', 's')
    + circ(620, 440, 100, '#fff') + circ(620, 440, 42, '#7ab648') + circ(620, 440, 18, '#bfe3f5') + lbl(620, 447, 'Mg', 's').replace('class="s"', 'class="s" style="font-size:16px;stroke:none"')
    + circ(740, 380, 11, BLUE) + f'<path class="o n" d="M680,420 Q720,400 735,390" marker-end="url(#a)"/>' + lbl(620, 570, 'chlorophyll passes on an electron') + thin(470, 340, 560, 400, GREY, 3))
U = 'sci.classification.keys-and-kingdoms.L5'
put(U, 'expl.9', title('Life\'s tree, with genes crossing over')
    + wl([(400, 540), (400, 380), (200, 250), (200, 120)], '#8b5a2b', 14) + wl([(400, 380), (600, 250), (600, 120)], '#8b5a2b', 14) + wl([(300, 315), (500, 315)], '#8b5a2b', 6)
    + ''.join(thin(210 + k * 8, 150 + k * 40, 590 - k * 6, 170 + k * 40, '#8b5a2b', 3) for k in range(0, 6))
    + thin(205, 290, 595, 300, RED, 10) + thin(205, 330, 595, 340, RED, 10)
    + lbl(200, 100, 'bacteria') + lbl(600, 100, 'eukaryotes') + lbl(400, 575, 'common ancestor') + lbl(400, 215, 'many fine threads between branches') + lbl(400, 460, 'two thick lines: bacteria to eukaryotes', 's').replace('460', '470'))

# ---- rhythms of nature ----
U = 'sci.day-night-seasons.rhythms-of-nature.L5'
put(U, 'expl.4', title('Light in the eye sets the body clock')
    + circ(250, 320, 150, '#fff') + f'<path class="o" d="M150,200 A150,150 0 0 1 350,200" fill="none"/>' + el(130, 320, 18, 70, '#bfe3f5')
    + circ(150, 320, 30, '#2f4a7a') + ''.join(arrow(20, 280 + k * 40, 100, 300 + k * 20) for k in range(3))
    + ''.join(dot(380 - 6 * abs(k - 3) * 0 - 6, 250 + k * 28, 6, '#9a6fd0') for k in range(0)) + f'<path d="M365,240 A150,150 0 0 1 365,400" fill="none" stroke="#e8c070" stroke-width="12"/>'
    + ''.join(dot(366, 262 + k * 24, 7, '#9a6fd0') for k in range(6)) + lbl(250, 520, 'a few special cells at the back')
    + g(brain('#ffb347'), 620, 270, .7) + circ(600, 300, 10, '#9a6fd0') + wl([(366, 330), (480, 360), (590, 305)], '#9a6fd0', 5) + lbl(620, 430, 'small spot deep') + lbl(620, 460, 'in the brain'))
put(U, 'expl.6', title('A clock inside the cell')
    + circ(400, 330, 235, '#e6f4e0') + circ(400, 330, 235, 'none')
    + box(310, 100, 180, 70, '#fff') + lbl(400, 142, '1 gene is read', 's')
    + box(550, 295, 200, 70, '#fff') + lbl(650, 337, '2 PER piles up', 's')
    + box(310, 490, 180, 70, '#fff') + lbl(400, 532, '3 PER blocks it', 's')
    + box(40, 295, 210, 70, '#fff') + lbl(145, 337, '4 PER breaks down', 's')
    + f'<path class="o n" d="M500,150 A200,200 0 0 1 625,285" marker-end="url(#a)"/><path class="o n" d="M625,380 A200,200 0 0 1 490,500" marker-end="url(#a)"/><path class="o n" d="M310,525 A200,200 0 0 1 175,385" marker-end="url(#a)"/><path class="o n" d="M165,290 A200,200 0 0 1 300,150" marker-end="url(#a)"/>'
    + circ(60, 70, 28, YEL) + lbl(60, 125, 'day') + circ(740, 70, 28, '#dfe6f5') + circ(752, 62, 24, CREAM) + lbl(740, 125, 'night'))
put(U, 'expl.7', title('Pond cells, three proteins, a 24-hour wave')
    + el(130, 450, 110, 40, '#7cc4ee') + circ(150, 220, 90, '#fff') + ''.join(circ(110 + (k * 37) % 90, 190 + (k * 29) % 70, 18, '#4fae4a') for k in range(5)) + thin(120, 410, 120, 300, GREY, 3) + lbl(130, 520, 'pond')
    + rect(330, 150, 70, 320, '#e6f0f5', 30) + circ(365, 410, 24, '#e8593b') + rect(345, 330, 40, 36, '#2f6fb0', 6) + poly([(365, 240), (390, 280), (340, 280)], YEL) + lbl(365, 520, 'test tube')
    + lbl(365, 120, 'three proteins', 's')
    + thin(500, 330, 500, 130, INK, 3) + thin(500, 330, 760, 330, INK, 3) + wl([(500 + i, 230 - 70 * math.sin(2 * math.pi * i / 130)) for i in range(0, 261, 5)], BLUE, 6) + lbl(630, 380, '24 hours', 's') + lbl(630, 110, 'protein level'))
put(U, 'expl.10', '<rect width="800" height="330" fill="#3a3f66"/>' + stars(30) + circ(560, 100, 60, '#fffbe0') + circ(535, 85, 10, '#ece6c0') + circ(585, 120, 8, '#ece6c0')
    + '<rect y="330" width="800" height="270" fill="#a77a4a"/><rect y="330" width="800" height="70" fill="#5aa6c0"/><rect y="330" width="800" height="6" fill="#fff6e0" opacity=".6"/>'
    + ''.join(el(x, 470, 16, 8, '#3a2a1a') + el(x + 50, y + 0, 20, 14, '#e8593b') + thin(x + 30, y, x + 20, y - 18, '#e8593b', 5) + thin(x + 70, y, x + 80, y - 18, '#e8593b', 5) for x, y, in ((70, 500), (260, 480)))
    + box(480, 380, 290, 200, '#7cc4ee') + wl([(560, 560), (560, 480), (540, 430)], '#f28c28', 9) + wl([(560, 480), (590, 440)], '#f28c28', 9) + wl([(620, 560), (620, 500), (650, 450)], '#f28c28', 9) + ''.join(dot(500 + (k * 53) % 250, 400 + (k * 31) % 70, 4, '#fff6e0') for k in range(16))
    + lbl(160, 560, 'crabs feed at low tide').replace('160', '170') + lbl(625, 370, 'coral: eggs released', 's') + lbl(560, 190, 'full Moon'))
U2 = 'sci.day-night-seasons.rhythms-of-nature.L5'
def flam(x, y, s=1):
    b = wl([(0, 0), (0, 70)], INK, 6) + el(0, -10, 40, 22, '#f4a6b8') + wl([(30, -20), (60, -60), (45, -90)], INK, 14) + wl([(30, -20), (60, -60), (45, -90)], '#f4a6b8', 8) + el(48, -94, 12, 8, '#f4a6b8') + poly([(58, -92), (74, -86), (58, -84)], INK)
    return sc(b, x, y, s)
put(U, 'expl.14', title('The Rann of Kutch: same place, two seasons')
    + box(30, 100, 360, 420, '#bfe3f5') + rect(30, 330, 360, 190, '#7cc4ee', 12) + ''.join(poly([(x - 28, 400), (x - 14, 360), (x + 14, 360), (x + 28, 400)], '#a77a4a') for x in (110, 270)) + flam(110, 340, .8) + flam(270, 340, .8) + lbl(210, 500, 'monsoon: shallow water')
    + box(410, 100, 360, 420, '#d9eef8') + rect(410, 330, 360, 190, '#fffdf5', 12) + ''.join(thin(430 + k * 40, 340 + (k * 17) % 60, 460 + k * 40, 420 + (k * 23) % 80, '#c9c9c9', 3) for k in range(8)) + thin(430, 400, 750, 420, '#c9c9c9', 3) + lbl(590, 500, 'winter: white salt plain')
    + circ(590, 180, 34, YEL) + lbl(210, 150, 'flamingos on mud nests'))
put(U, 'term.17', title('A float keeps the level steady')
    + rect(260, 220, 280, 240, '#e6f0f5', 10) + rect(266, 320, 268, 134, '#7cc4ee', 4) + circ(400, 320, 24, '#f6c744') + thin(424, 320, 500, 270, INK, 5) + rect(500, 195, 40, 28, '#c9ced8', 4)
    + wl([(600, 150), (520, 150), (520, 195)], BLUE, 10) + lbl(600, 130, 'water in') + lbl(400, 500, 'rising float shuts the valve')
    + f'<path class="o n" d="M200,360 A170,170 0 0 1 400,130" marker-end="url(#a)" opacity=".5"/>' + f'<path class="o n" d="M640,250 A170,170 0 0 1 640,420" marker-end="url(#a)" opacity=".5"/>')
put(U, 'term.20', title('A small gland sends a signal to the body')
    + g(brain('#ffb347'), 260, 250, 1.1) + circ(235, 300, 14, ORG) + thin(235, 300, 160, 440, GREY, 3) + lbl(150, 480, 'pineal gland') + f'<path d="M270,330 C330,440 420,440 470,440" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round"/>' + arrow(470, 440, 560, 440) + box(570, 380, 170, 120, '#fff') + lbl(655, 450, 'the body'))
put(U, 'term.45', title('Reaction time: a falling ruler')
    + ''.join(thin(0, 0, 0, 0) for _ in range(0)) + g(rect(-24, 0, 48, 300, '#f6d98a', 4) + ''.join(thin(-24, k * 20, -24 + (16 if k % 5 else 28), k * 20, INK, 3) for k in range(1, 15)), 400, 140, 1) + arrow(500, 160, 500, 340) + lbl(580, 250, 'it falls') + lbl(400, 580, 'the ground')
    + rect(150, 520, 500, 30, '#a9794a', 4) + lbl(400, 100, 'how far before it is caught?', 's'))

# ---- time zones ----
U = 'sci.day-night-seasons.time-zones.L5'
ex, ey = 330, 330
a13 = math.radians(13)
put(U, 'term.9', title('Latitude 13\u00b0: 13 degrees north of the equator')
    + circ(ex, ey, 200, '#7cc4ee') + el(ex, ey, 200, 40, 'none').replace('class="o"', 'class="o" stroke-dasharray="6 6" opacity=".4"')
    + f'<path d="M{ex-130},{ey-150} Q{ex-40},{ey-60} {ex-200},{ey}" fill="#7ab648" opacity=".0"/>'
    + thin(ex, ey, ex + 200, ey, INK, 6) + thin(ex, ey, ex + 200 * math.cos(a13), ey - 200 * math.sin(a13), RED, 6)
    + f'<path class="o n" d="M{ex+110},{ey} A110,110 0 0 0 {ex+110*math.cos(a13):.0f},{ey-110*math.sin(a13):.0f}" style="stroke-width:4"/>'
    + dot(ex, ey, 8) + lbl(ex + 150, ey + 36, 'equator') + lbl(ex + 195, ey - 80, '13\u00b0', 't') + thin(ex, ey, ex, ey - 200, GREY, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="6 6"') + lbl(ex, ey - 215, 'North Pole')
    + box(570, 160, 200, 240, '#fff') + lbl(670, 220, 'Bengaluru and') + lbl(670, 255, 'Chennai are') + lbl(670, 290, 'near 13\u00b0 N') + lbl(ex - 10, ey + 30, 'centre', 's'))
put(U, 'term.28', title('One minute of latitude = one nautical mile')
    + '<rect y="330" width="800" height="270" fill="#4aa3df"/>' + wl([(x, 340 + 8 * math.sin(x / 30)) for x in range(0, 801, 10)], '#fff6e0', 5)
    + poly([(220, 300), (580, 300), (520, 370), (270, 370)], '#e8593b') + rect(330, 230, 110, 70, '#fff', 6) + rect(380, 180, 10, 50, INK, 2) + poly([(390, 180), (460, 215), (390, 215)], YEL)
    + ''.join(circ(350 + k * 40, 262, 10, SKY) for k in range(3))
    + thin(150, 470, 650, 470, INK, 6) + ''.join(thin(150 + k * 100, 455, 150 + k * 100, 485, INK, 4) for k in range(6)) + lbl(150, 520, '0') + lbl(650, 520, '1 minute = 1 nautical mile', 's').replace('x="650"', 'x="520"'))
put(U, 'term.41', title('An atomic clock: glowing tube inside')
    + box(100, 190, 600, 260, '#2a2f45', 20) + rect(190, 260, 300, 70, '#bfe3f5', 35) + rect(200, 272, 280, 46, '#ffd84a', 23) + ''.join(thin(220 + k * 40, 295, 240 + k * 40, 295, '#fff6e0', 4) for k in range(6))
    + clock(600, 320, 70, .3) + lbl(340, 380, 'glowing atoms', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + lbl(400, 520, 'atoms keep time, very exactly'))
# ---- electricity ----
put('sci.electricity.current-and-resistance.L5', 'term.32', title('Thermistor: a bead on two wires')
    + rect(340, 90, 120, 420, '#fff', 40) + rect(380, 380, 40, 100, RED, 20) + circ(400, 470, 32, RED)
    + wl([(380, 140), (380, 260), (395, 330)], INK, 6) + wl([(420, 140), (420, 260), (405, 330)], INK, 6) + circ(400, 340, 16, '#a9794a')
    + arrow(280, 340, 360, 340) + lbl(200, 330, 'tiny bead') + lbl(200, 365, 'senses heat') + lbl(400, 560, 'thermometer'))
put('sci.electricity.microcontrollers.L5', 'term.23', title('Water level: air squeezed in a thin tube')
    + rect(150, 200, 260, 320, '#e6f0f5', 14) + rect(154, 340, 252, 176, '#7cc4ee', 8) + rect(440, 150, 26, 300, '#fff', 8) + rect(444, 300, 18, 146, '#7cc4ee', 4) + rect(400, 435, 50, 14, '#c9ced8', 2)
    + rect(430, 106, 46, 44, '#2f6fb0', 8) + lbl(453, 90, 'sensor') + lbl(310, 180, 'drum of water') + lbl(560, 380, 'rising water') + lbl(560, 410, 'squeezes the air') + arrow(470, 360, 470, 310))
# ---- skeleton ----
U = 'sci.body.skeleton.L5'
put(U, 'term.14', title('Thumb base: two saddles across each other')
    + box(40, 110, 340, 380) + f'<path class="o" d="M80,330 Q210,430 340,330 L340,400 Q210,480 80,400Z" fill="{BONE}"/>' + f'<path class="o" d="M110,290 Q210,200 310,290 L310,340 Q210,260 110,340Z" fill="#e6d5aa"/>' + lbl(210, 150, 'front view', 's')
    + box(420, 110, 340, 380) + f'<path class="o" d="M460,380 Q590,280 720,380 L720,440 Q590,340 460,440Z" fill="{BONE}"/>' + f'<path class="o" d="M490,230 Q590,330 690,230 L690,280 Q590,380 490,280Z" fill="#e6d5aa"/>' + lbl(590, 150, 'side view', 's')
    + lbl(400, 540, 'one curves up, the other curves down'))
put(U, 'story.0', '<rect width="800" height="330" fill="#ffb86b"/><rect y="330" width="800" height="270" fill="#4a7ca8"/>' + circ(560, 300, 70, '#ffe08a') + '<rect x="0" y="300" width="800" height="40" fill="#4a7ca8"/>'
    + ''.join(wl([(x, 345 + 6 * math.sin(i)), (x + 60, 345 + 6 * math.cos(i))], '#fff6e0', 4) for i, x in enumerate(range(40, 760, 110)))
    + ''.join(thin(x, 120, x, 400, '#4a2f1a', 10) + thin(x - 70, 160, x + 130, 140, '#4a2f1a', 8) + f'<path class="o" d="M{x-70},{160} L{x+130},{140} L{x+60},{300} L{x-20},{310}Z" fill="#7a8f6a" opacity=".5"/>' for x in (150, 380))
    + '<rect x="0" y="470" width="800" height="130" fill="#c9a96a"/>' + ''.join(circ(100 + k * 70, 520, 16, '#8f8f98') for k in range(3)) + ''.join(thin(100 + k * 70, 504, 150 + k * 40, 400, INK, 3) for k in range(3))
    + lbl(400, 575, 'fishing nets at Kochi: stones on ropes balance the frame', 's'))
# ---- changes, ecology ----
put('sci.changes.reversible-and-irreversible.L5', 'story.4', title('Red grit kneaded into grey clay')
    + rect(120, 380, 360, 40, '#a9794a', 6) + el(300, 370, 120, 50, '#9aa0aa') + ''.join(dot(240 + (k * 41) % 130, 360 + (k * 23) % 30, 5, '#c0392b') for k in range(14))
    + el(620, 440, 110, 30, '#a9794a') + el(620, 410, 70, 30, '#c9774a') + rect(600, 300, 40, 100, '#a9794a', 4) + lbl(300, 470, 'clay + red grit on a board') + lbl(620, 510, 'the wheel waits'))
put('sci.ecology.cycles-and-decomposers.L5', 'story.3', title('Roots under running water')
    + '<rect y="300" width="800" height="300" fill="#7cc4ee"/>' + ''.join(wl([(0, 330 + k * 60), (200, 345 + k * 60), (400, 330 + k * 60), (600, 345 + k * 60), (800, 330 + k * 60)], '#fff6e0', 3) for k in range(4))
    + wl([(200, 160), (200, 330)], '#4f9a3a', 12) + el(160, 210, 40, 16, '#4f9a3a', -30) + el(240, 190, 40, 16, '#4f9a3a', 30)
    + ''.join(wl([(200, 330), (200 + dx, 400), (200 + dx * 1.2, 480)], '#e6d5aa', 4) for dx in (-60, -20, 20, 60))
    + wl([(600, 160), (600, 330)], '#4f9a3a', 12) + el(560, 210, 40, 16, '#4f9a3a', -30) + el(640, 190, 40, 16, '#4f9a3a', 30)
    + ''.join(wl([(600, 330), (600 + dx, 400), (600 + dx * 1.2, 480)], '#e6d5aa', 4) + circ(600 + dx * .6, 380, 8, '#f6c744') + circ(600 + dx * .9, 440, 8, '#f6c744') for dx in (-60, -20, 20, 60))
    + lbl(200, 540, 'bare thread-like roots') + lbl(600, 540, 'small round beads on the roots'))
put('sci.day-night-seasons.seasons.L5', 'expl.11', '<rect width="800" height="600" fill="#3a3f66"/>' + stars(30)
    + '<path class="o" d="M-10,420 Q150,330 300,400 Q420,300 560,380 L560,620 L-10,620Z" fill="#3b8f4a"/><path class="o" d="M130,430 Q280,400 330,450 L300,500 Q180,520 130,430Z" fill="#7cc4ee"/>'
    + '<rect y="480" width="800" height="120" fill="#4a7ca8" opacity=".0"/>'
    + ''.join(g(f'<path class="o" d="M-24,0 Q-6,-14 0,0 Q6,-14 24,0 Q6,-6 0,8 Q-6,-6 -24,0Z" fill="#c9ced8"/>', 230 + k * 55, 170 + (k * 37) % 60 - k * 12, 1) for k in range(6))
    + f'<path d="M520,150 Q620,120 760,60" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="8 10"/>' + lbl(400, 80, 'small falcons gather at dusk', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
    + lbl(230, 560, 'reservoir in the hills', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + lbl(650, 250, 'long route over the sea', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

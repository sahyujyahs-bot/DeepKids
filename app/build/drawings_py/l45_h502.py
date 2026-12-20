"""Code-drawn diagrams for Chemistry, Ecology, Day-night, Electricity L5 units (batch h502).
python3 app/build/drawings_py/l45_h502.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
DR = '#d93a3a'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'

# ---------- atoms ----------
def pt(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def atom(cx, cy, shells, nuc='', nr=22, hl=None, empty=0, step=40, r0=None, dotc=ORG, sc=1.0, nfill=BLUE, grey=()):
    """shells: dots per ring. hl: ring index drawn red. empty: dotted empty places on the last ring."""
    r0 = r0 or (nr + 26)
    b = ''
    rs = [(r0 + i * step) * sc for i in range(len(shells))]
    for i, r in enumerate(rs):
        red = hl == i
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{DR if red else INK}" stroke-width="{6 if red else 2.5}" {"" if red else "opacity=\".55\""}/>'
    b += circ(cx, cy, nr * sc, nfill)
    if nuc: b += T(cx, cy + 7 * sc, nuc, 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none;font-size:%dpx"' % (20 * sc))
    for i, n in enumerate(shells):
        tot = n + (empty if i == len(shells) - 1 else 0)
        off = 20 + i * 17
        for k in range(tot):
            x, y = pt(cx, cy, rs[i], off + k * 360 / tot)
            if k < n:
                b += circ(x, y, 9 * sc if sc >= .8 else 8, DR if hl == i else ('#9aa0ad' if i in grey else dotc))
            else:
                b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="#fff6e0" stroke="{DR if hl == i else INK}" stroke-width="3.5" stroke-dasharray="5 4"/>'
    return b, rs

def lab(x, y, s, c='s'): return T(x, y, s, c)

def sodium(uid, key, labels, hl=None, nuc='11+', shells=False):
    b, rs = atom(400, 290, [2, 8, 1], nuc, nr=26, hl=hl, step=48, r0=62)
    if shells: b += arrow(210, 140, 358, 246) + arrow(185, 545, 318, 372) + arrow(615, 545, 478, 402)
    put(uid, key, b + ''.join(lab(*l) for l in labels))

def chlorine(uid, key, labels, hl=True, empty=1):
    b, rs = atom(400, 290, [2, 8, 7], '17+', nr=26, hl=2 if hl else None, empty=empty, step=48, r0=62, grey=(0, 1))
    put(uid, key, b + ''.join(lab(*l) for l in labels))

def hydrogen(uid, key, labels):
    b, rs = atom(400, 290, [1], '1+', nr=34, step=60, r0=100)
    put(uid, key, b + ''.join(lab(*l) for l in labels))

def oxygen(uid, key, labels, hl=False, empty=0, nuc='8+'):
    b, rs = atom(400, 290, [2, 6], nuc, nr=30, hl=1 if hl else None, empty=empty, step=70, r0=90, grey=(0,) if hl else ())
    put(uid, key, b + ''.join(lab(*l) for l in labels))

def carbon(uid, key, labels):
    b, rs = atom(400, 290, [2, 4], '6+', nr=30, step=70, r0=90)
    put(uid, key, b + ''.join(lab(*l) for l in labels))

def pair_dots(ox, oy, hx, hy, t=.58):
    mx, my = ox + (hx - ox) * t, oy + (hy - oy) * t
    return dot(mx - 9, my - 9, 9, ORG) + dot(mx + 9, my + 9, 9, ORG)

def water(uid, key, labels, pairs=True, ox=400, oy=290):
    b = ''
    hs = [(ox - 125, oy + 105), (ox + 125, oy + 105)]
    if not pairs:
        for hx, hy in hs: b += thin(ox, oy, hx, hy, INK, 8)
    b += circ(ox, oy, 70, RED) + circ(hs[0][0], hs[0][1], 40, '#ffffff') + circ(hs[1][0], hs[1][1], 40, '#ffffff')
    if pairs:
        for hx, hy in hs: b += pair_dots(ox, oy, hx, hy)
    b += T(ox, oy + 10, 'O', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
    for hx, hy in hs: b += T(hx, hy + 9, 'H', 't')
    put(uid, key, b + ''.join(lab(*l) for l in labels))

def h2(uid, key, labels):
    b = circ(335, 290, 62, '#ffffff') + circ(465, 290, 62, '#ffffff')
    b += dot(400, 270, 9, ORG) + dot(400, 310, 9, ORG)
    b += T(310, 300, 'H', 't') + T(490, 300, 'H', 't')
    put(uid, key, b + ''.join(lab(*l) for l in labels))

# ---------- chemistry atoms ----------
U = 'sci.chemistry.elements.L5'
# fix labels with arrows for term.44
def w44():
    ox, oy = 400, 250
    b = ''
    hs = [(275, 355), (525, 355)]
    b += circ(ox, oy, 70, RED) + circ(275, 355, 40, '#fff') + circ(525, 355, 40, '#fff')
    for hx, hy in hs: b += pair_dots(ox, oy, hx, hy)
    b += T(ox, oy + 10, 'O', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + T(275, 364, 'H', 't') + T(525, 364, 'H', 't')
    b += T(400, 120, 'oxygen', 's') + arrow(400, 130, 400, 175)
    b += T(160, 470, 'hydrogen', 's') + arrow(200, 445, 245, 385)
    b += T(640, 470, 'hydrogen', 's') + arrow(600, 445, 555, 385)
    b += T(400, 545, 'shared electrons', 's') + arrow(400, 520, 345, 305)
    b += arrow(400, 520, 455, 305)
    put(U, 'term.44', b)
w44()
h2(U, 'term.45', [(400, 400, 'one bond', 't')])
b, rs = atom(400, 290, [2, 8, 1], '11+', nr=26, hl=2, step=48, r0=62)
put(U, 'term.46', b + T(640, 120, 'valence electron', 't') + arrow(600, 140, 520, 215))

U = 'sci.chemistry.equilibrium.L5'
sodium(U, 'term.27', [(400, 50, 'sodium', 't'), (130, 120, 'first shell 2', 's'), (140, 575, 'second 8', 's'), (660, 575, 'third 1', 's')], shells=True)
chlorine(U, 'term.28', [(400, 50, 'chlorine', 't'), (400, 575, 'outer shell, takes 1 more', 's')])
def ions(uid, key, labs):
    b = circ(310, 290, 105, '#f6b26b') + circ(530, 290, 130, '#9bd18a')
    b += T(310, 305, '+', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(530, 305, '–', 't').replace('class="t"', 'class="t" style="font-size:60px"')
    put(uid, key, b + ''.join(lab(*l) for l in labs))
ions(U, 'term.29', [(310, 470, 'Na plus', 't'), (530, 470, 'Cl minus', 't')])
water(U, 'term.30', [(400, 90, 'water molecule', 't')], pairs=False, oy=250)
h2(U, 'term.31', [(400, 440, 'H2, one shared pair', 't')])
hydrogen(U, 'term.32', [(400, 60, 'hydrogen', 't'), (400, 575, '1 proton, 1 electron', 's')])

U = 'sci.chemistry.kinds-of-reactions.L5'
hydrogen(U, 'term.50', [(400, 60, 'hydrogen', 't'), (400, 575, '1 proton, 1 electron', 's')])
sodium(U, 'term.51', [(400, 50, 'sodium', 't'), (400, 575, 'three shells', 't')])
def two_atoms(uid, key):
    b1, _ = atom(210, 300, [2, 8, 1], '11+', nr=20, hl=2, step=34, r0=46, sc=1)
    b2, _ = atom(590, 300, [2, 8, 7], '17+', nr=20, hl=2, step=34, r0=46, sc=1, grey=(0, 1))
    put(uid, key, b1 + b2 + T(210, 100, 'sodium', 't') + T(590, 100, 'chlorine', 't') + T(210, 520, 'outer 1', 's') + T(590, 520, 'outer 7', 's'))
two_atoms(U, 'term.52')
ions(U, 'term.53', [(310, 470, 'plus', 't'), (530, 470, 'minus', 't')])
water(U, 'term.54', [(400, 90, 'water molecule', 't'), (400, 560, 'shared pairs', 's')], pairs=True, oy=250)

U = 'sci.chemistry.metals-and-colours.L5'
sodium(U, 'term.36', [(400, 50, 'sodium', 't'), (400, 575, '11 protons, 11 electrons', 's')])
sodium(U, 'term.37', [(400, 50, 'sodium', 't'), (400, 575, 'the 1 it gives away', 's')], hl=2)
# ion: outer ring with empty place only
def na_ion(uid, key, labs):
    bb, rs = atom(400, 290, [2, 8], '11+', nr=26, step=48, r0=62)
    x, y = pt(400, 290, 62 + 96, 20 + 2 * 17)
    bb += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{CREAM}" stroke="{INK}" stroke-width="3" stroke-dasharray="4 4"/>'
    bb += f'<circle cx="{400+rs[2] if False else 400}" cy="290" r="{62+96}" fill="none" stroke="{INK}" stroke-width="2.5" opacity=".55"/>'
    bb += T(560, 150, '+', 't').replace('class="t"', 'class="t" style="font-size:64px"')
    put(uid, key, bb + ''.join(lab(*l) for l in labs))
na_ion(U, 'term.38', [(400, 575, 'Na plus', 't')])

U = 'sci.chemistry.names-and-formulas.L5'
sodium(U, 'term.40', [(400, 50, 'sodium', 't'), (400, 575, '11 electrons: 2 8 1', 's')])
chlorine(U, 'term.41', [(400, 50, 'chlorine', 't'), (400, 575, 'takes 1 to fill', 's')])
water(U, 'term.42', [(400, 90, 'water molecule', 't'), (400, 560, 'shared pairs', 's')], pairs=True, oy=250)

U = 'sci.chemistry.polymers.L5'
oxygen(U, 'term.40', [(400, 50, 'oxygen', 't'), (400, 580, '2 and 6', 't')])
def k_arrow():
    b1, rs = atom(200, 300, [2, 8, 8, 1], '19+', nr=18, step=30, r0=42, sc=.9, grey=(0, 1, 2))
    b1 = b1
    b2, rs2 = atom(600, 300, [2, 8, 8], '19+', nr=18, step=30, r0=42, sc=.9, grey=(0, 1, 2))
    b = b1 + b2 + arrow(300, 300, 480, 300) + T(600, 100, '+', 't').replace('class="t"', 'class="t" style="font-size:60px"')
    b += T(200, 110, 'K', 't') + T(600, 150, 'K plus', 't') + T(200, 520, 'one outer dot', 's')
    put(U, 'term.41', b)
k_arrow()
def ethyne():
    b = ''
    for y in (270, 290, 310): b += thin(310, y, 490, y, INK, 8)
    b += thin(150, 290, 255, 290, INK, 6) + thin(545, 290, 650, 290, INK, 6)
    b += circ(310, 290, 52, '#555b6b') + circ(490, 290, 52, '#555b6b')
    b += circ(150, 290, 32, '#fff') + circ(650, 290, 32, '#fff')
    b += T(310, 300, 'C', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + T(490, 300, 'C', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
    b += T(150, 299, 'H', 't') + T(650, 299, 'H', 't')
    b += T(400, 150, 'ethyne', 't') + T(400, 440, 'triple bond', 't') + arrow(400, 415, 400, 335)
    put(U, 'term.42', b)
ethyne()
carbon(U, 'term.43', [(400, 50, 'carbon', 't'), (400, 580, '6 protons, 6 electrons', 's')])

U = 'sci.chemistry.reaction-energy.L5'
def h_c():
    b1, _ = atom(210, 300, [1], '1+', nr=20, step=40, r0=70)
    b2, _ = atom(580, 300, [2, 4], '6+', nr=24, step=55, r0=70)
    put(U, 'term.42', b1 + b2 + T(210, 120, 'hydrogen', 't') + T(580, 120, 'carbon', 't') + T(400, 560, 'electron', 's') + arrow(330, 530, 232, 235))
h_c()
sodium(U, 'term.43', [(400, 50, 'sodium', 't'), (130, 120, 'first shell 2', 's'), (140, 575, 'second 8', 's'), (660, 575, 'third 1', 's')], hl=2, shells=True)
oxygen(U, 'term.44', [(400, 50, 'oxygen', 't'), (400, 580, '6 outer, room for 2', 's')], hl=True, empty=2)
def na_leave(uid, key):
    b1, _ = atom(210, 300, [2, 8, 1], '11+', nr=20, step=34, r0=46, hl=2)
    b2, rs = atom(600, 300, [2, 8], '11+', nr=20, step=34, r0=46)
    b2 += f'<circle cx="600" cy="300" r="114" fill="none" stroke="{INK}" stroke-width="2.5" opacity=".55"/>'
    b = b1 + b2 + arrow(340, 300, 470, 300) + T(655, 190, '+', 't').replace('class="t"', 'class="t" style="font-size:60px"')
    b += T(210, 100, 'Na', 't') + T(600, 100, 'Na plus', 't') + T(400, 280, 'gives 1 away', 's')
    put(uid, key, b)
na_leave(U, 'term.45')
water(U, 'term.46', [(400, 90, 'water molecule', 't'), (400, 560, 'shared pairs', 's')], pairs=True, oy=250)
carbon(U, 'term.47', [(400, 50, 'carbon', 't'), (400, 580, '6 protons, 6 electrons', 's')])

U = 'sci.chemistry.reaction-speed.L5'
hydrogen(U, 'term.53', [(400, 60, 'hydrogen', 't'), (400, 575, '1 proton, 1 electron', 's')])
oxygen(U, 'term.54', [(400, 50, 'oxygen', 't'), (400, 580, '2 and 6', 't')])
chlorine(U, 'term.55', [(400, 50, 'chlorine', 't'), (400, 575, 'room for 1', 't')])
na_leave(U, 'term.56')

# ---------- flat-lay objects (each drawn around 0,0, about 150 x 110) ----------
WOOD, PAPER, STL = '#d9b27c', '#ffffff', '#cfd5df'
def pencil(x=0, y=0, rot=0, col='#f6c744'):
    return g(rect(-60, -7, 100, 14, col, 2) + poly([(40, -7), (62, 0), (40, 7)], '#f0d3a2') + poly([(55, -3), (62, 0), (55, 3)], INK) + rect(-68, -7, 12, 14, '#f4a6b8', 3), x, y, 1, rot)
def sheet(x=0, y=0, rot=0, w=90, h=115, lines=True, col=PAPER):
    b = rect(-w / 2, -h / 2, w, h, col, 3)
    if lines:
        for k in range(4): b += thin(-w / 2 + 12, -h / 2 + 24 + k * 22, w / 2 - 12, -h / 2 + 24 + k * 22, '#9aa0ad', 2.5)
    return g(b, x, y, 1, rot)
def ruler_i(): 
    b = rect(-70, -14, 140, 28, '#f6c744', 2)
    for k in range(15): b += thin(-62 + k * 9, -14, -62 + k * 9, -14 + (13 if k % 5 == 0 else 7), INK, 2)
    return b
def tumbler(col='#cfd5df', fill=None):
    b = path('M-34,-45 L34,-45 L28,45 Q0,52 -28,45 Z', col)
    if fill: b += path('M-31,-15 L31,-15 L28,45 Q0,52 -28,45 Z', fill)
    return b + thin(-22, -35, -18, 30, '#fff', 4)
def bottle(label='vinegar', col='#f2e3b0'):
    return rect(-28, -20, 56, 70, col, 12) + rect(-12, -48, 24, 30, col, 5) + rect(-14, -56, 28, 10, '#a63a3a', 3) + rect(-22, 0, 44, 26, '#fff', 3)
def packet(col='#7bc4e8'):
    return rect(-34, -42, 68, 84, col, 5) + rect(-24, -22, 48, 34, '#fff', 3) + thin(-34, -42, 34, -42, INK, 6)
def spoon():
    return el(-35, 0, 25, 16, STL) + rect(-12, -5, 82, 10, STL, 4)
def thermo(col=RED):
    return rect(-8, -62, 16, 100, '#fff', 8) + circ(0, 42, 15, col) + rect(-3, -20, 6, 62, col, 2) + ''.join(thin(8, -50 + k * 14, 18, -50 + k * 14, INK, 2.5) for k in range(6))
def balance():
    b = rect(-8, -35, 16, 80, '#8b6a4a', 3) + rect(-38, 40, 76, 12, '#8b6a4a', 4) + thin(-65, -35, 65, -35, INK, 6)
    for sx in (-65, 65):
        b += thin(sx, -35, sx - 22, 5, INK, 3) + thin(sx, -35, sx + 22, 5, INK, 3) + path(f'M{sx-34},5 L{sx+34},5 Q{sx},32 {sx-34},5Z', STL)
    return b + circ(0, -38, 8, '#f6c744')
def clipboard():
    b = rect(-50, -62, 100, 124, '#b98a55', 6) + rect(-40, -48, 80, 104, '#fff', 2) + rect(-18, -70, 36, 18, STL, 4)
    for k in range(4):
        b += rect(-32, -34 + k * 22, 14, 14, '#fff', 2) + thin(-10, -27 + k * 22, 28, -27 + k * 22, '#9aa0ad', 3)
    return b + thin(-30, -30, -22, -22, GREEN, 4) + thin(-22, -22, -14, -36, GREEN, 4)
def beads(n=12, cols=(RED, YEL, BLUE, GREEN)):
    b = ''
    for k in range(n): b += circ(-50 + (k % 4) * 33, -35 + (k // 4) * 33, 12, cols[k % len(cols)])
    return b
def katoris(n=6):
    b = ''
    for k in range(n): b += el(-45 + (k % 3) * 45, -25 + (k // 3) * 45, 20, 13, STL) + el(-45 + (k % 3) * 45, -27 + (k // 3) * 45, 14, 7, '#e8ecf3')
    return b
def tagbits():
    return sheet(-25, 0, -8, 70, 90, False) + ''.join(rect(-50 + k * 3, -25 + k * 20, 40, 16, '#fff', 2) for k in range(3)) + pencil(25, 25, -30, '#4aa3df')
def scissors():
    return el(-35, -22, 18, 12, '#e8593b', -20) + el(-35, 22, 18, 12, '#e8593b', 20) + poly([(-20, -14), (70, 10), (66, 18), (-18, -4)], STL) + poly([(-20, 14), (70, -10), (66, -18), (-18, 4)], STL)
def eraser():
    return rect(-28, -14, 56, 28, '#f4a6b8', 5) + rect(-28, -14, 20, 28, '#4aa3df', 3)
def lens():
    return circ(-15, -10, 40, '#dff1fa') + circ(-15, -10, 30, '#fff') + path('M18,20 L62,62 L50,74 L8,32Z', '#8b6a4a')
def cpencils():
    return ''.join(rect(-55 + k * 22, -50, 16, 96, c, 2) + poly([(-55 + k * 22, 46), (-47 + k * 22, 62), (-39 + k * 22, 46)], '#f0d3a2') for k, c in enumerate((RED, BLUE, GREEN, YEL, '#9a5fc7')))
def notebook(sq=False):
    b = rect(-55, -62, 110, 124, '#4aa3df', 5) + rect(-45, -52, 90, 104, '#fff', 2)
    for k in range(1, 7): b += thin(-45, -52 + k * 15, 45, -52 + k * 15, '#9aa0ad', 2)
    if sq:
        for k in range(1, 6): b += thin(-45 + k * 15, -52, -45 + k * 15, 52, '#9aa0ad', 2)
    return b
def globe():
    return path('M-45,60 Q0,45 45,60 L38,70 L-38,70Z', '#8b6a4a') + circ(0, 0, 50, '#6fb7e0') + path('M-25,-20 Q-5,-38 15,-18 Q5,0 -12,8 Q-30,2 -25,-20Z', GREEN) + path('M12,12 Q30,6 34,26 Q22,40 12,28Z', GREEN) + '<path d="M-50,0 A50,50 0 0 1 50,0" fill="none" stroke="#8b6a4a" stroke-width="4" opacity="0"/>'
def clockface(txt=None, r=50):
    b = circ(0, 0, r, '#fff')
    for k in range(12):
        a = math.radians(k * 30); b += thin(math.sin(a) * (r - 6), -math.cos(a) * (r - 6), math.sin(a) * (r - 12), -math.cos(a) * (r - 12), INK, 3)
    return b + thin(0, 0, 0, -r * .6, INK, 5) + thin(0, 0, r * .4, r * .15, INK, 5)
def rolecards():
    return sheet(-45, 5, -12, 60, 85, False, '#f6c744') + sheet(0, -5, 0, 60, 85, False, '#bfe3f5') + sheet(45, 5, 12, 60, 85, False, '#f4a6b8')
def plant_bean():
    return path('M-30,45 L30,45 L24,75 L-24,75Z', '#c66a3f') + thin(0, 45, 0, -20, GREEN, 6) + el(-25, -15, 24, 12, GREEN, -30) + el(25, -25, 24, 12, GREEN, 30) + el(0, -45, 16, 10, GREEN, 90)
def grass():
    return ''.join(thin(0, 40, -30 + k * 15, -40 - (k % 2) * 15, GREEN, 5) for k in range(5)) + el(0, 50, 30, 10, '#8b6a4a')
def trowel():
    return path('M-60,-8 L10,-8 Q36,0 10,8 L-60,8Z', STL) + rect(10, -8, 60, 16, '#8b6a4a', 6)
def news():
    b = ''
    for k, a in enumerate((-8, 3, 10)): b += sheet(0, 0, a, 100, 90, False, '#e8e2d0')
    return b + ''.join(thin(-35, -25 + k * 14, 35, -25 + k * 14, '#6b6b6b', 3) for k in range(5))
def tape():
    return circ(0, 0, 36, '#f2e6b0') + circ(0, 0, 16, CREAM)
def thread():
    return rect(-22, -34, 44, 68, '#e8593b', 4) + rect(-30, -42, 60, 10, '#c9a36a', 3) + rect(-30, 32, 60, 10, '#c9a36a', 3)
def pot():
    return path('M-38,-10 L38,-10 L28,50 L-28,50Z', '#c66a3f') + rect(-44, -26, 88, 20, '#b05a32', 4) + el(0, -26, 38, 8, '#6b4a2a')
def onion():
    return el(0, 8, 42, 38, '#b45f9a') + path('M-8,-24 Q0,-52 8,-24Z', '#d9b27c')
def basin():
    return path('M-70,-15 L70,-15 Q60,40 0,42 Q-60,40 -70,-15Z', STL) + el(0, -15, 70, 14, '#e8ecf3')
def towel(): return rect(-60, -38, 120, 76, '#9bd18a', 6) + ''.join(thin(-60, -12 + k * 24, 60, -12 + k * 24, '#fff', 4) for k in range(2))
def books(): return rect(-60, 10, 120, 28, '#e8593b', 3) + rect(-52, -20, 108, 28, '#4aa3df', 3) + rect(-44, -48, 96, 26, '#f6c744', 3)
def board(): return rect(-70, -45, 140, 90, '#d9b27c', 8) + circ(55, 0, 7, '#8b6a4a')
def bag(): return path('M-40,-35 L40,-35 L48,50 L-48,50Z', '#ffffffcc') + path('M-22,-35 Q-22,-65 0,-60 Q22,-65 22,-35', 'none')
def phone(): return rect(-24, -45, 48, 90, '#2d3350', 8) + rect(-19, -37, 38, 70, '#bfe3f5', 3)
def soilheap(col='#7a5230'): return path('M-60,40 Q0,-50 60,40Z', col)
def seedspile(col='#c9a36a', n=14): return ''.join(el(-45 + (k * 29 % 90), -20 + (k * 17 % 50), 7, 5, col, k * 40) for k in range(n))
def lumpclay(): return el(0, 5, 45, 32, '#c07a4f') + el(-10, -5, 18, 8, '#d9946a', -20)
def dung(): return el(0, 8, 42, 30, '#8a6a3a') + el(-12, -4, 14, 7, '#a0804a')
def plate(): return circ(0, 0, 60, '#ffffff') + circ(0, 0, 40, '#f1f4f8')
def lichen(): return ''.join(el(-35 + (k * 23 % 70), -20 + (k * 31 % 40), 20, 14, '#b9b79a', k * 30) + el(-35 + (k * 23 % 70), -20 + (k * 31 % 40), 10, 6, '#8e9a6a', k * 30) for k in range(5))
def bayleaves(): return ''.join(leaf(-30 + k * 30, 0, 34, 14, -30 + k * 30, '#8a9a3a') for k in range(3))
def scale_k(): return rect(-60, -10, 120, 50, '#e8ecf3', 10) + rect(-38, -40, 76, 28, '#fff', 4) + T(0, -19, '0 g', 's')
def bowl(): return path('M-52,-15 L52,-15 Q46,38 0,40 Q-46,38 -52,-15Z', STL) + el(0, -15, 52, 10, '#e8ecf3')
def cloth(): return rect(-55, -40, 110, 80, '#f6e0b0', 5) + ''.join(thin(-55, -20 + k * 20, 55, -20 + k * 20, '#fff', 3) for k in range(3))
def rajma(n=12): return ''.join(el(-45 + (k * 37 % 90), -25 + (k * 19 % 50), 11, 7, '#a63a3a', k * 40) for k in range(n))
def cardboards(): return rect(-55, -30, 50, 50, '#c9a36a', 2) + rect(-10, -22, 50, 50, '#b8935a', 2, '') + rect(20, -34, 40, 40, '#d9b27c', 2)
def rope(): return '<ellipse cx="0" cy="0" rx="62" ry="40" fill="none" stroke="#1f2440" stroke-width="16"/><ellipse cx="0" cy="0" rx="62" ry="40" fill="none" stroke="#d9b27c" stroke-width="9" stroke-dasharray="6 5"/>'
def stripfloors(): return rect(-30, -56, 60, 112, '#fff', 3) + ''.join(thin(-30, 28 - k * 28, 30, 28 - k * 28, INK, 3) for k in range(3)) + ''.join(T(0, 49 - k * 28, str(k), 's') for k in range(4))
def coin(): return circ(0, 0, 28, '#f2c14e') + circ(0, 0, 18, '#f7d97c')
def card(txt='', w=90, h=62, col='#fff'): return rect(-w / 2, -h / 2, w, h, col, 4) + (T(0, 7, txt, 's') if txt else '')
def cards5(): return ''.join(card('', 70, 50, '#fff').replace('<rect', '<rect transform="translate(%d %d) rotate(%d)"' % (k * 12 - 24, k * 10 - 20, k * 6 - 12), 1) for k in range(5))
def chair(): return rect(-30, -50, 60, 40, '#c66a3f', 5) + rect(-34, -10, 68, 18, '#c66a3f', 5) + thin(-26, 8, -30, 54, INK, 7) + thin(26, 8, 30, 54, INK, 7)
def watch(): return rect(-12, -62, 24, 30, '#2d3350', 4) + rect(-12, 32, 24, 30, '#2d3350', 4) + circ(0, 0, 34, '#fff') + thin(0, 0, 0, -22, INK, 4) + thin(0, 0, 14, 8, INK, 4)
def spectacles(): return circ(-28, 0, 22, '#dff1fa') + circ(28, 0, 22, '#dff1fa') + thin(-6, -2, 6, -2, INK, 4) + thin(-50, 0, -66, -8, INK, 4) + thin(50, 0, 66, -8, INK, 4)
def tray(): return path('M-72,-20 L72,-20 L62,30 L-62,30Z', STL) + path('M-60,-12 L60,-12 L54,22 L-54,22Z', '#e8ecf3')
def plain_paper(): return sheet(0, 0, 0, 100, 120, False)
def slips(n=10): return ''.join(rect(-55 + (k % 5) * 24, -25 + (k // 5) * 36, 20, 30, '#fff', 2) for k in range(n))
def sqpage(): return notebook(True)

def flatlay(uid, key, items):
    n = len(items); cols = 3 if n <= 6 else 4
    rows = (n + cols - 1) // cols
    cw, ch = 780 / cols, 540 / rows
    b = rect(14, 14, 772, 572, '#f0d6a8', 14)
    for k, (fn, label) in enumerate(items):
        r, c = divmod(k, cols)
        cnt = n - r * cols if r == rows - 1 else cols
        cx = 400 + (c - (cnt - 1) / 2) * cw; cy = 30 + ch * r + ch / 2 - 20
        sc = min(1.1, ch / 190, cw / 190)
        b += g(fn(), cx, cy, sc) + T(cx, cy + 95 * sc + 24, label, 's')
    put(uid, key, b, '#f0d6a8')

from insects_l3 import leaf
U = 'sci.chemistry.equilibrium.L5'
flatlay(U, 'flow.a2', [(clipboard, 'tick sheet'), (lambda: pencil(0, 0, -20), 'pencil'), (lambda: g(balance(), 0, 0, .8), 'kitchen balance')])
flatlay('sci.chemistry.kinds-of-reactions.L5', 'flow.a1', [(lambda: beads(12), '12 beads'), (katoris, '6 katoris'), (tagbits, 'labels and pen')])
flatlay('sci.chemistry.reaction-energy.L5', 'flow.e1', [(lambda: tumbler(), 'tumbler'), (lambda: tumbler(), 'tumbler'), (bottle, 'vinegar'), (packet, 'baking soda'), (spoon, 'spoon'), (thermo, 'thermometer'), (tray, 'tray'), (spectacles, 'spectacles')])
U = 'sci.classification.keys-and-kingdoms.L5'
flatlay(U, 'flow.e1', [(plain_paper, 'paper'), (lambda: pencil(0, -10, -15) + eraser().replace('<rect', '<rect transform="translate(0 40)"', 2), 'pencil, eraser'), (scissors, 'scissors'), (lambda: tumbler(), 'steel tumbler'), (ruler_i, 'ruler')])
flatlay(U, 'flow.a1', [(lambda: slips(10), '10 slips'), (plain_paper, 'second sheet'), (lambda: pencil(0, 0, -20), 'pencil')])
flatlay(U, 'flow.p1', [(notebook, 'notebook'), (lambda: pencil(0, 0, -20), 'pencil'), (lens, 'hand lens'), (lambda: sheet(0, 0, 0, 120, 100, False, '#fff3b0'), 'chart paper'), (cpencils, 'colour pencils')])
flatlay('sci.day-night-seasons.time-zones.L5', 'flow.a4', [(globe, 'globe'), (lambda: slips(10), 'paper slips'), (lambda: pencil(0, 0, -20), 'pencil')])
flatlay('sci.ecology.biodiversity.L5', 'flow.a6', [(rolecards, '3 role cards'), (lambda: sheet(-10, 0, -5) + pencil(30, 30, -30), 'paper, pencil'), (lambda: clockface(), 'clock')])
flatlay('sci.ecology.cycles-and-decomposers.L5', 'flow.a6', [(plant_bean, 'bean-family plant'), (grass, 'tuft of grass'), (trowel, 'trowel')])
U = 'sci.ecology.food-chains.L5'
flatlay(U, 'flow.a3', [(sqpage, 'squared page'), (lambda: pencil(0, 0, -20), 'pencil')])
flatlay(U, 'flow.c2', [(news, '4 newspaper sheets'), (tape, 'sticky tape'), (thread, 'thread'), (ruler_i, 'ruler'), (pot, 'pot of soil'), (onion, 'onion')])
U = 'sci.ecology.how-ecosystems-change.L5'
flatlay(U, 'flow.a3', [(board, 'board'), (books, 'two books'), (basin, 'basin'), (towel, 'dry towel'), (lambda: tumbler(), 'tumbler'), (bag, 'plastic bag'), (phone, 'phone timer')])
flatlay(U, 'flow.c1', [(soilheap, 'garden soil'), (lumpclay, 'clay'), (dung, 'compost'), (seedspile, 'methi seeds'), (plate, 'plate'), (ruler_i, 'ruler')])
U = 'sci.ecology.interdependence.L5'
flatlay(U, 'flow.e2', [(lichen, 'kalpasi'), (bayleaves, 'bay leaves'), (scale_k, 'weighing scale'), (bowl, 'steel bowls'), (spoon, 'spoon'), (cloth, 'cotton cloth'), (lens, 'hand lens')])
flatlay(U, 'flow.a3', [(notebook, 'notebook'), (lambda: pencil(0, 0, -20), 'pencil'), (lens, 'hand lens')])
U = 'sci.ecology.populations.L5'
flatlay(U, 'flow.e2', [(towel, 'cloth'), (rajma, 'rajma beans'), (cardboards, 'cardboard squares'), (scissors, 'scissors'), (sqpage, 'squared paper'), (cpencils, 'colour pencils')])
flatlay(U, 'flow.c1', [(sheet, 'paper'), (lambda: pencil(0, 0, -20), 'pencil'), (lambda: rajma(36), '36 beans')])
U = 'sci.electricity.circuits.L5'
flatlay(U, 'flow.a2', [(plain_paper, 'paper'), (lambda: pencil(0, 0, -20), 'pencil'), (ruler_i, 'ruler')])
flatlay(U, 'flow.a3', [(rope, 'loop of rope')])
U = 'sci.electricity.microcontrollers.L5'
flatlay(U, 'flow.e1', [(cards5, '5 cards'), (lambda: slips(3), '3 squares'), (lambda: card('PRESSED', 100, 66), 'PRESSED card'), (lambda: pencil(0, 0, -20), 'pencil'), (watch, 'watch')])
flatlay(U, 'flow.a3', [(chair, 'chair'), (chair, 'chair'), (chair, 'chair'), (chair, 'chair'), (lambda: slips(4), '4 papers'), (lambda: pencil(0, 0, -20), 'pencil')])
flatlay(U, 'flow.ch1', [(stripfloors, 'floors 0 to 3'), (coin, 'coin'), (lambda: pencil(0, 0, -20), 'pencil'), (lambda: sheet(), 'paper')])

# ---------- single diagrams ----------
def hand_clock(cx, cy, r, h, m):
    b = circ(cx, cy, r, '#fff')
    for k in range(12):
        a = math.radians(k * 30); b += thin(cx + math.sin(a) * (r - 6), cy - math.cos(a) * (r - 6), cx + math.sin(a) * (r - 16), cy - math.cos(a) * (r - 16), INK, 4)
    ah = math.radians((h % 12) * 30 + m * .5); am = math.radians(m * 6)
    return b + thin(cx, cy, cx + math.sin(ah) * r * .5, cy - math.cos(ah) * r * .5, INK, 8) + thin(cx, cy, cx + math.sin(am) * r * .78, cy - math.cos(am) * r * .78, INK, 5) + dot(cx, cy, 6)

put('sci.day-night-seasons.time-zones.L5', 'term.35', hand_clock(210, 280, 130, 6, 0) + hand_clock(590, 280, 130, 11, 30) + T(210, 470, 'UTC', 't') + T(590, 470, 'India', 't') + T(400, 290, '+ 5.30', 's') + arrow(340, 330, 460, 330) .replace('y1="330"', 'y1="320"').replace('y2="330"', 'y2="320"'))

def thermo_big(x, y, col, val):
    return rect(x - 11, y - 120, 22, 190, '#fff', 11) + circ(x, y + 72, 22, col) + rect(x - 5, y - 120 + (190 - 50 - val * 1.2) , 10, 50 + val * 1.2 + 20, col, 3) + T(x + 55, y - 50, str(val), 't')
b = path('M120,260 L330,260 L312,420 Q225,440 138,420Z', STL) + rect(325, 290, 40, 20, STL, 10) + el(225, 260, 105, 14, '#b9763a')
b += ''.join(f'<path d="M{x},230 q-14,-24 0,-48 q14,-24 0,-48" fill="none" stroke="#9aa0ad" stroke-width="5" stroke-linecap="round"/>' for x in (180, 225, 270))
b += path('M470,260 L650,260 L636,420 Q560,436 484,420Z', '#dff1fa') + path('M475,300 L645,300 L636,420 Q560,436 484,420Z', '#8fcdf0')
b += thermo_big(130, 330, RED, 70).replace(f'x="{130+11-22}"', 'x="119"') if False else ''
b += T(225, 490, 'tea', 's') + T(560, 490, 'water', 's')
# thermometers drawn simply
def th(x, top, fillh, label):
    return rect(x - 10, top, 20, 170, '#fff', 10) + circ(x, top + 180, 20, RED) + rect(x - 4, top + 170 - fillh, 8, fillh + 10, RED, 2) + T(x + 48, top + 60, label, 't')
b += th(60, 90, 120, '70').replace('class="t"', 'class="t"') + th(712, 90, 35, '25')
put('sci.chemistry.reaction-energy.L5', 'term.5', b)

def ptable(x0, y0, cw, chh, symbols=True, ring=None):
    b = ''
    rows = [[1, 18], [1, 2, 13, 14, 15, 16, 17, 18], [1, 2, 13, 14, 15, 16, 17, 18]] + [list(range(1, 19))] * 4
    first = ['H', 'Li', 'Na', 'K', 'Rb', 'Cs', '']
    for r, cols in enumerate(rows):
        for c in cols:
            x, y = x0 + (c - 1) * cw, y0 + r * chh
            col = ('#f6b26b' if c == 1 else '#9bd18a' if c == 18 else '#bfe3f5' if 13 <= c <= 17 else '#f4a6b8' if c == 2 else '#f6e08a')
            b += f'<rect x="{x}" y="{y}" width="{cw-2}" height="{chh-2}" rx="3" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            if symbols and c == 1 and first[r]: b += f'<text x="{x+cw/2-1}" y="{y+chh/2+5}" text-anchor="middle" style="font:700 15px sans-serif;fill:{INK}">{first[r]}</text>'
    return b

b = rect(30, 15, 740, 90, '#9fb4c4', 8)
for k in range(26): b += thin(60 + k * 28, 25 + (k * 17 % 30), 52 + k * 28, 60 + (k * 17 % 30), '#ffffff', 3)
b += T(400, 90, '', 's')
b += rect(30, 120, 740, 450, '#2f5d4a', 10, 'stroke-width="10"') + f'<rect x="30" y="555" width="740" height="26" rx="6" fill="#b98a55" class="o"/>'
b += ptable(58, 145, 38, 54) .replace(INK, '#f4f0e0')
b += f'<ellipse cx="{58+19}" cy="{145+6*54+25}" rx="26" ry="31" fill="none" stroke="#ffd84a" stroke-width="6"/>' + f'<text x="{58+19}" y="{145+6*54+34}" text-anchor="middle" style="font:700 28px sans-serif;fill:#ffd84a">?</text>'
b += f'<text x="400" y="545" text-anchor="middle" style="font:700 22px sans-serif;fill:#f4f0e0">under caesium</text>'
put('sci.chemistry.elements.L5', 'story.0', b)

# names-and-formulas term.29
b = ptable(60, 130, 38, 52).replace('fill="#f6e08a" stroke', 'fill="#f6e08a" stroke')
b += circ(330, 205, 62, '#4aa3df') + T(330, 214, 'IUPAC', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none;font-size:22px"')
b += T(400, 560, 'agreed names', 't')
put('sci.chemistry.names-and-formulas.L5', 'term.29', b)

# metals story.2 two cloths
b = rect(0, 0, 800, 600, '#cfe8f5', 0) + rect(0, 470, 800, 130, '#c9b17a', 0) + thin(40, 130, 760, 130, INK, 5)
b += rect(190, 130, 150, 220, '#f2cf3a', 4) + rect(460, 130, 150, 220, '#3b3d45', 4)
for x in (200, 320, 470, 590): b += rect(x - 8, 118, 16, 34, '#c66a3f', 3)
b += thin(40, 130, 40, 470, INK, 8) + thin(760, 130, 760, 470, INK, 8)
put('sci.chemistry.metals-and-colours.L5', 'story.2', b, '#cfe8f5')

# electricity circuits term.31 cold ring
b = path('M180,350 L620,350 L590,530 L210,530Z', STL) + el(400, 350, 220, 30, '#e8ecf3')
b += '<ellipse cx="400" cy="270" rx="95" ry="42" fill="none" stroke="#6b717f" stroke-width="30"/><ellipse cx="400" cy="270" rx="95" ry="42" fill="none" stroke="#9aa0ad" stroke-width="16"/>'
b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".92"/>' for x, y, r in ((250, 345, 34), (330, 335, 40), (470, 340, 40), (550, 345, 34), (400, 352, 30)))
b += '<path d="M335,258 A70,28 0 0 1 465,254" fill="none" stroke="#e8593b" stroke-width="5" marker-end="url(#a)"/>'
b += T(400, 580, 'cold ring, current keeps going', 's') + T(400, 150, 'cold ring', 't')
put('sci.electricity.circuits.L5', 'term.31', b)

# lift load cell
b = rect(160, 40, 480, 520, '#e8ecf3', 4) + thin(400, 40, 400, 150, INK, 5) + rect(250, 150, 300, 230, '#dff1fa', 6) + rect(250, 380, 300, 22, '#8b6a4a', 4)
b += rect(300, 402, 120, 20, '#8f8f98', 3) + thin(420, 412, 520, 412, INK, 3) + path('M420,412 Q470,450 580,450', 'none', 'style="stroke-width:3"')
b += rect(580, 400, 90, 80, '#4a5568', 6) + circ(625, 425, 8, '#7ab648') + rect(600, 445, 50, 14, '#9aa0ad', 2)
b += thin(250, 150, 250, 150, INK, 3) + thin(402, 140, 402, 140, INK, 3)
b += T(350, 480, 'load cell', 's') + arrow(350, 460, 360, 430) + T(625, 505, 'control box', 's') + T(400, 275, 'lift car', 's') 
put('sci.electricity.microcontrollers.L5', 'term.24', b)

# caesium + clock
b = ''
for k, rr in enumerate((90, 130, 170)):
    pts = [(250 + (rr + 6 * math.sin(math.radians(a * (6 + 2 * k)))) * math.cos(math.radians(a)), 300 + (rr + 6 * math.sin(math.radians(a * (6 + 2 * k)))) * math.sin(math.radians(a))) for a in range(0, 361, 4)]
    b += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="3" opacity=".7"/>'
b += circ(250, 300, 44, BLUE) + T(250, 310, 'Cs', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
b += arrow(440, 300, 540, 300) + hand_clock(660, 300, 90, 12, 0)
b += T(250, 540, 'caesium', 't') + T(660, 440, 'atomic clock', 't')
put('sci.day-night-seasons.rhythms-of-nature.L5', 'term.43', b)

# lens view bean / thread seed
b = circ(400, 250, 200, '#dff1fa') + circ(400, 250, 178, '#fff6e0') + path('M540,395 L640,490 L615,516 L515,421Z', '#8b6a4a')
b += el(345, 235, 58, 92, '#d9b27c', 10) + el(272, 235, 58, 92, '#c9a36a', -10) + path('M310,200 Q310,170 330,160 Q315,190 322,210Z', GREEN)
b += thin(470, 110, 540, 370, '#8b6a4a', 3) + dot(505, 240, 6)
b += T(310, 530, 'bean seed', 's') + T(470, 570, 'thread-thin seed', 's') + arrow(470, 545, 500, 270)
put('sci.ecology.interdependence.L5', 'story.4', b)

# kamal
b = rect(40, 70, 380, 450, '#fffaf0', 14)
b += '<g transform="translate(230 250) rotate(-8)">' + rect(-60, -45, 120, 90, '#b98a55', 4) + circ(0, 0, 6, INK) + '</g>'
b += path('M226,255 Q215,340 230,450', 'none', 'style="stroke-width:3"') + ''.join(circ(x, y, 7, '#fff6e0') for x, y in ((222, 300), (224, 350), (228, 400), (230, 440)))
b += T(230, 500, 'kamal', 't')
b += rect(450, 70, 320, 450, '#1f2a5a', 14) + rect(450, 400, 320, 120, '#2e4d2e', 14) + thin(450, 400, 770, 400, '#f4f0e0', 3)
for x, y in ((500, 120), (700, 140), (560, 200), (680, 250), (620, 320)): b += dot(x, y, 4, '#f4f0e0')
b += '<path d="M610,150 l9,24 l25,2 l-19,16 l7,25 l-22,-14 l-22,14 l7,-25 l-19,-16 l25,-2z" fill="#ffd84a" stroke="#fff6e0" stroke-width="2"/>'
b += f'<text x="610" y="250" text-anchor="middle" style="font:700 22px sans-serif;fill:#f4f0e0">Pole Star</text><text x="610" y="450" text-anchor="middle" style="font:700 22px sans-serif;fill:#f4f0e0">horizon</text>'
put('sci.day-night-seasons.time-zones.L5', 'term.16', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')

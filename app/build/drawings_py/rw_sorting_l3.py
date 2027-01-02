"""Pictures for Sorting living things L3. python3 app/build/drawings_py/rw_sorting_l3.py <out dir> writes <key>.svg files."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, arrow, leaf
from l45_h4 import rect, path, dashed
from l5_two_strands import big

RED, GREEN, DARK, PURPLE, BROWN, SKIN, CARD, GREY = '#e5533d', '#7cc15a', '#3f8f3f', '#6b3fa0', '#a9794a', '#b9784f', '#ffffff', '#c9cfd8'
GOLD, BLUE, PINK, PALE = '#f6c744', '#bfe0f5', '#f6c9c4', '#dff0d0'
D = {}


def put(k, *parts): D[k] = ''.join(parts)
def title(s, size=32): return big(400, 48, s, size)
def lab(x, y, s, size=25, col=INK, a='middle'): return big(x, y, s, size, col, a)
def stroke(pts, w, col): return path('M' + ' L'.join(f'{x},{y}' for x, y in pts), 'none', w, col)
def q(x, y, size=70): return big(x, y, '?', size, '#d9622b')
def yes(x, y): return path(f'M{x-14},{y} L{x-4},{y+12} L{x+16},{y-14}', 'none', 7, '#2e7d32')


# ---- fruits, each about 100 wide, drawn round 0,0
def cap(y=0, s=1): return poly([(round(math.cos(a) * r * s, 1), round(y + math.sin(a) * r * .55 * s, 1)) for i in range(10) for a, r in [(math.pi * i / 5 - math.pi / 2, 34 if i % 2 == 0 else 13)]], DARK)
def tomato(c=True): return circ(0, 6, 48, RED) + (line([(0, -34), (0, -58)], 7) + cap(-32) if c else '')
def brinjal(): return path('M-20,-30 C-62,10 -50,78 0,78 C50,78 62,10 20,-30 Z', PURPLE) + line([(0, -42), (0, -68)], 8) + path('M-28,-22 L-22,-46 L22,-46 L28,-22 L14,-32 L6,-10 L-4,-30 L-14,-12 L-18,-30 Z', DARK)
def chilli(f=GREEN, f2=None):
    b = path('M-16,-40 C-22,10 -8,62 34,82 C22,40 22,0 16,-40 Z', f)
    if f2: b += path('M-15,8 C-8,48 8,70 34,82 C24,50 21,28 19,4 Z', f2)
    return b + path('M0,-50 C0,-66 8,-72 16,-78', 'none', 7, DARK) + path('M-20,-32 L-16,-52 L16,-52 L20,-32 L8,-38 L0,-30 L-8,-38 Z', DARK)
def cucumber(): return f'<rect class="o" x="-26" y="-56" width="52" height="140" rx="26" fill="#4f9d45"/>' + ''.join(line([(x, -30), (x, 58)], 3, 'stroke="#a9d68a"') for x in (-10, 8)) + line([(0, -56), (0, -74)], 7)
def capsicum(): return path('M-44,-24 C-60,20 -40,66 -18,66 C-8,72 8,72 18,66 C40,66 60,20 44,-24 C30,-42 10,-34 0,-28 C-10,-34 -30,-42 -44,-24 Z', '#5fae4a') + line([(-14, -20), (-16, 50)], 3) + line([(14, -20), (16, 50)], 3) + line([(0, -36), (0, -62)], 9) + cap(-32, .8)
VEG = [('tomato', tomato), ('brinjal', brinjal), ('chilli', chilli), ('cucumber', cucumber), ('capsicum', capsicum)]
def rseed(x, y, r=24): return circ(x, y, r, '#f0dca6') + path(f'M{x+r*.5},{y-r*.5} q{-r*.6},{r*.5} 0,{r}', 'none', 3)
def lseed(x, y, l=62, w=20, rot=0): return f'<path class="o" transform="rotate({rot} {x} {y})" d="M{x-l},{y} C{x-l*.5},{y-w*1.3} {x+l*.5},{y-w*1.3} {x+l},{y} C{x+l*.5},{y+w*1.3} {x-l*.5},{y+w*1.3} {x-l},{y} Z" fill="#f5ead0"/>'


# ---- animals and others, about 100 wide
def crow(): return path('M-50,8 L-84,30 L-46,26 Z', '#3a3a48') + el(-4, 6, 48, 30, '#3a3a48') + el(-12, 4, 30, 16, '#23232e') + circ(42, -18, 22, '#6d6d78') + poly([(60, -24), (90, -14), (60, -8)], '#23232e') + dot(46, -22, 4, '#fff') + line([(-8, 34), (-8, 58)], 4) + line([(10, 34), (10, 58)], 4)
def bat(): return path('M0,-14 C-30,-50 -70,-46 -94,-20 C-76,-18 -72,2 -66,16 C-50,2 -36,8 -26,24 C-18,10 18,10 26,24 C36,8 50,2 66,16 C72,2 76,-18 94,-20 C70,-46 30,-50 0,-14 Z', '#7a5a4c') + el(0, 4, 17, 28, '#8f6a58') + poly([(-14, -24), (-12, -46), (-2, -30)], '#8f6a58') + poly([(14, -24), (12, -46), (2, -30)], '#8f6a58') + circ(0, -20, 15, '#8f6a58') + dot(-6, -22, 3) + dot(6, -22, 3)
def cat(): return poly([(-36, -20), (-38, -58), (-10, -38)], '#e8a04c') + poly([(36, -20), (38, -58), (10, -38)], '#e8a04c') + circ(0, 0, 42, '#e8a04c') + dot(-15, -8, 5) + dot(15, -8, 5) + poly([(-6, 6), (6, 6), (0, 14)], '#c8674f') + ''.join(line([(s * 14, 14 + k * 5), (s * 52, 8 + k * 12)], 2.5) for s in (-1, 1) for k in (0, 1))
def fly(): return el(-34, -18, 36, 26, '#f28c28', 25) + el(34, -18, 36, 26, '#f28c28', -25) + el(-26, 24, 24, 20, GOLD, -25) + el(26, 24, 24, 20, GOLD, 25) + el(0, 2, 7, 36, '#4a3a30') + path('M-2,-34 C-8,-50 -14,-54 -20,-56', 'none', 3) + path('M2,-34 C8,-50 14,-54 20,-56', 'none', 3)
def ant(): return ''.join(line([(x, 4), (x + k, 20), (x + k * 1.6, 40)], 4) + line([(x, -4), (x + k, -20), (x + k * 1.6, -38)], 4) for x, k in ((-8, -12), (2, 0), (12, 12))) + el(-44, 0, 30, 20, '#7a4a36') + el(2, 0, 16, 12, '#7a4a36') + circ(36, 0, 17, '#7a4a36') + line([(48, -8), (64, -24)], 3) + line([(48, 8), (64, 24)], 3)
def spider():
    b = ''
    for s in (-1, 1):
        for a in (-40, -14, 14, 40):
            t = math.radians(a); b += line([(round(s * 14 * math.cos(t)), round(18 * math.sin(t))), (round(s * 48 * math.cos(t)), round(46 * math.sin(t)) - 14), (round(s * 66 * math.cos(t)), round(72 * math.sin(t)) + 6)], 4)
    return b + el(0, 16, 24, 28, '#8a7a6a') + circ(0, -16, 16, '#8a7a6a') + dot(-5, -22, 3) + dot(5, -22, 3)
def snail(): return path('M-60,38 C-30,30 20,40 44,36 C60,34 62,-4 58,-10 L44,-10 C42,10 30,20 0,20 C-30,22 -50,28 -60,38 Z', '#e0bd8c') + line([(48, -10), (42, -36)], 4) + line([(56, -10), (64, -36)], 4) + dot(42, -38, 5) + dot(64, -38, 5) + circ(-6, 0, 36, '#b9784f') + path('M-6,0 q12,-10 14,6 q-4,20 -24,12 q-18,-16 0,-32 q26,-10 34,10', 'none', 4)
def worm(): return path('M-64,20 C-40,-30 -20,-20 0,10 C20,40 40,30 62,-8', 'none', 24, INK) + path('M-64,20 C-40,-30 -20,-20 0,10 C20,40 40,30 62,-8', 'none', 16, '#d98f86')
def mush(f='#c99a6b'): return path('M-14,6 L-12,56 L12,56 L14,6 Z', '#f3e6cf') + path('M-54,10 C-50,-54 50,-54 54,10 Z', f)
def sprig(f='#5fae4a'): return stroke([(0, 62), (0, -50)], 5, DARK) + ''.join(leaf(s * 26, y, 24, 11, s * -25, f) for y in (40, 6, -28) for s in (-1, 1)) + leaf(0, -60, 18, 9, 90, f)
def tree(): return rect(-9, 10, 18, 56, '#8b5a2b', 3) + circ(-26, -6, 30, '#5fae4a') + circ(26, -6, 30, '#5fae4a') + circ(0, -32, 34, '#5fae4a')
def face(skin=SKIN, hair='#2a2233'): return circ(0, 4, 36, skin) + path('M-38,2 C-40,-46 40,-46 38,2 C20,-20 -20,-20 -38,2 Z', hair) + dot(-12, 8, 4) + dot(12, 8, 4) + path('M-10,20 q10,10 20,0', 'none', 4)
def monkey(): return circ(-36, 2, 13, '#d8a58a') + circ(36, 2, 13, '#d8a58a') + circ(0, 0, 36, '#a5866a') + el(0, 8, 24, 24, '#e6b9a0') + dot(-9, 0, 4) + dot(9, 0, 4) + path('M-9,18 q9,7 18,0', 'none', 4)
def person(h=150, shirt='#4f8fc7', hair='#2a2233', skin=SKIN):
    """Feet at 0,0."""
    return rect(-24, -h * .42, 20, h * .42, '#4a5568', 6) + rect(4, -h * .42, 20, h * .42, '#4a5568', 6) + rect(-32, -h * .86, 64, h * .5, shirt, 16) + g(face(skin, hair), 0, -h * .86 - 30, .8)
def lens(x, y, r=56): return stroke([(x + r * .7, y + r * .7), (x + r * 1.7, y + r * 1.7)], 20, INK) + stroke([(x + r * .7, y + r * .7), (x + r * 1.7, y + r * 1.7)], 12, BROWN) + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#dff1fb" fill-opacity=".45" style="stroke-width:8"/>'
def hand(x, y, s=1, rot=0, sleeve='#f28c28'):
    """A pointing hand; the fingertip is at x, y and the arm goes down to the right."""
    return g(rect(44, 20, 90, 50, sleeve, 10) + rect(0, -2, 62, 20, SKIN, 10) + rect(34, 2, 50, 66, SKIN, 20) + line([(40, 34), (62, 34)], 3) + line([(40, 50), (62, 50)], 3), x, y, s, rot)
def card(x, y, w, h, body, name, s=1, f=CARD): return rect(x - w / 2, y - h / 2, w, h, f, 12) + g(body, x, y - 16, s) + lab(x, y + h / 2 - 16, name, 24)
def plate(cx, cy, rx, ry): return el(cx, cy, rx, ry, '#d5dae1') + el(cx, cy, rx * .84, ry * .82, '#e9edf2')
def venn(b1, n1, b2, n2, b3, n3, t1, t2):
    c = lambda x, f: f'<circle class="o" cx="{x}" cy="330" r="200" fill="{f}" fill-opacity=".65"/>'
    return c(290, '#bfe0f5') + c(510, '#f9dca0') + lab(230, 100, t1, 30) + lab(570, 100, t2, 30) + g(b1, 190, 320, .95) + lab(190, 410, n1) + g(b3, 400, 320, .85) + lab(400, 390, n3) + g(b2, 610, 320, 1) + lab(610, 410, n2)


# ---- opening
put('hook', plate(400, 330, 350, 190), g(chilli(), 210, 315, 1.35), g(cucumber(), 400, 315, 1.35), g(tomato(), 585, 325, 1.35), lab(400, 575, 'Which two belong together?', 32))
def tops(): return g(chilli(), 150, 380, 2.6) + g(tomato(), 400, 380, 2.4) + g(cucumber(), 650, 400, 2.6) + rect(0, 470, 800, 130, '#fff6e0', 0, 'style="stroke:none"') + lab(150, 515, 'chilli', 30) + lab(400, 515, 'tomato', 30) + lab(650, 515, 'cucumber', 30)
put('intro', title('The tops, close up'), tops(), lab(150, 560, 'green cap'), lab(400, 560, 'green cap'), lab(650, 560, 'no cap, only a stalk'))
def box(x, y, w, h, f, t): return rect(x, y, w, h, f, 16) + lab(x + w / 2, y + h - 16, t)
put('summary', lab(400, 42, 'Sorted by colour', 30), box(30, 60, 400, 205, PALE, 'green'), box(450, 60, 150, 205, PINK, 'red'), box(620, 60, 150, 205, '#dccdf0', 'purple'),
    g(chilli(), 100, 145, .85), g(cucumber(), 230, 145, .85), g(capsicum(), 360, 145, .9), g(tomato(), 525, 150, .95), g(brinjal(), 695, 145, .9),
    lab(400, 325, 'Sorted by family', 30), box(30, 345, 520, 225, '#fbe3c0', 'tomato family'), box(570, 345, 200, 225, BLUE, 'gourd family'),
    g(tomato(), 100, 445, .95), g(brinjal(), 225, 438, .95), g(chilli(), 350, 438, .9), g(capsicum(), 480, 440, .9), g(cucumber(), 670, 438, .95))

# ---- cards
put('expl.0.0', title('Does this animal have six legs?'), lab(210, 110, 'yes', 32, '#2e7d32'), lab(590, 110, 'no', 32, '#b3392b'), rect(30, 130, 360, 430, PALE, 20), rect(410, 130, 360, 430, PINK, 20),
    g(ant(), 210, 230, 1.4), lab(210, 325, 'ant: 6 legs'), g(fly(), 210, 430, 1.2), lab(210, 535, 'butterfly: 6 legs'), g(crow(), 585, 220, 1.1), lab(590, 325, 'crow: 2 legs'), g(cat(), 590, 430, 1.15), lab(590, 535, 'cat: 4 legs'))
V = venn(crow(), 'crow', cat(), 'cat', bat(), 'bat', 'can fly', 'has hair')
put('expl.1.0', V); put('term.14', V)
cols = ['living', 'animal', 'back-', 'mammal', 'primate']
rows = [('you', face(), 5), ('macaque', monkey(), 5), ('cat', cat(), 4), ('crow', crow(), 3), ('neem tree', tree(), 1)]
t = ''.join(lab(290 + i * 115, 50, c, 24) for i, c in enumerate(cols)) + lab(290, 80, 'thing', 24) + lab(520, 80, 'bone', 24)
for j, (n, b, k) in enumerate(rows):
    y = 100 + j * 97; t += rect(20, y, 760, 88, '#fff' if j % 2 else '#fdeecb', 12) + g(b, 64, y + 42, .5) + lab(122, y + 52, n, 24, a='start') + ''.join(yes(290 + i * 115, y + 44) for i in range(k))
put('expl.2.0', t)
put('expl.4.0', stroke([(400, 490), (400, 400), (160, 250)], 40, BROWN), stroke([(400, 490), (400, 250)], 40, BROWN), stroke([(400, 410), (640, 250)], 40, BROWN),
    g(tomato(), 150, 160, 1.2), lab(150, 50, 'tomato', 28), g(brinjal(), 400, 155, 1.1), lab(400, 50, 'brinjal', 28), g(chilli(), 640, 150, 1), lab(640, 50, 'chilli', 28),
    rect(190, 490, 420, 84, CARD, 14), lab(400, 525, 'plants of long ago:', 27), lab(400, 558, 'ancestors of all three', 27), lab(95, 400, 'today', 27), arrow(95, 480, 95, 420), lab(95, 515, 'long ago', 27))
put('expl.5', g(tomato(), 150, 300, 2.1), g(brinjal(), 400, 280, 2.1), g(chilli(), 640, 280, 2.1), lab(150, 510, 'tomato', 32), lab(400, 510, 'brinjal', 32), lab(640, 510, 'chilli', 32))
T4 = ''.join(g(f(), 100 + i * 200, 330, 1.35) + lab(100 + i * 200, 510, n, 28) for i, (n, f) in enumerate(VEG[:4]))
put('expl.5.0', T4, ''.join(line([(100 + i * 200, 165), (100 + i * 200, y)], 3) + lab(100 + i * 200, 150, 'green cap', 26) for i, y in ((0, 262), (1, 258), (2, 250))), lab(700, 150, 'only a stalk', 26), line([(700, 165), (700, 225)], 3))
put('expl.5.1', title('Seeds, drawn much bigger than real'), ''.join(rect(20 + i * 195, 90, 175, 400, CARD, 14) + lab(107 + i * 195, 540, n, 28) for i, (n, _) in enumerate(VEG[:4])),
    ''.join(rseed(107 + i * 195 + dx, y, 20) for i in range(3) for dx, y in ((-40, 160), (36, 210), (-30, 290), (40, 350), (-30, 420))), lseed(692, 150, 58, 20, 12), lseed(692, 230, 58, 20, -10), lseed(692, 310, 58, 20, 8), lseed(692, 385, 58, 20, -12), lseed(692, 450, 58, 20, 4))
put('expl.5.2', g(chilli(), 130, 300, 1.9), arrow(225, 300, 290, 300), g(chilli(GREEN, RED), 385, 300, 1.9), arrow(485, 300, 550, 300), g(chilli(RED), 645, 300, 1.9), lab(140, 520, 'not ripe yet', 28), lab(395, 520, 'some weeks later', 28), lab(655, 520, 'ripe', 28), lab(400, 90, 'the cap stays green', 28))
put('expl.6.0', path('M130,200 Q215,225 300,200 Q275,285 300,370 Q215,345 130,370 Q155,285 130,200 Z', '#a8d48a'), circ(580, 285, 92, '#a8d48a'), lab(215, 460, 'square stem', 32), lab(580, 460, 'round stem', 32), lab(215, 500, 'tulsi, mint', 28), lab(580, 500, 'most other plants', 28), lab(215, 150, '4 sides, 4 edges', 28), lab(580, 150, 'no edges', 28))
def stem(x, pairs):
    b = stroke([(x, 490), (x, 90)], 10, DARK)
    return b + (''.join(leaf(x + s * 72, y - 14, 62, 26, s * -14) for y in (420, 310, 200) for s in (-1, 1)) if pairs else ''.join(leaf(x + s * 72, y - 14, 62, 26, s * -14) for y, s in ((430, 1), (350, -1), (270, 1), (190, -1)))) + leaf(x, 75, 30, 14, 90)
PAIRS = stem(215, 1) + stem(585, 0) + lab(215, 550, 'in pairs', 32) + lab(585, 550, 'one at a time', 32)
put('expl.6.1', PAIRS); put('setup.e2.2', PAIRS)
def basket(x, y, t): return path(f'M{x-165},{y} L{x+165},{y} L{x+140},{y+105} L{x-140},{y+105} Z', '#c98d4f') + lab(x, y + 62, t, 28, '#fff')
def pod(): return path('M-60,0 C-30,-26 30,-26 60,0 C30,26 -30,26 -60,0 Z', '#7cc15a') + ''.join(circ(x, 0, 11, '#b9e08f') for x in (-28, 0, 28))
def grain(): return stroke([(0, 60), (0, -40)], 4, '#a9803a') + ''.join(el(s * 11, y, 7, 14, '#e6c065', s * 25) for y in (-40, -16, 8) for s in (-1, 1)) + el(0, -58, 7, 14, '#e6c065')
put('expl.7', g(tomato(), 110, 130, .95), g(brinjal(), 210, 120, .95), g(chilli(), 305, 120, .9), basket(205, 165, 'tomato family'), g(cucumber(), 500, 110, .85), circ(600, 110, 55, '#f08c34'), path('M600,56 Q570,110 600,164 M600,56 Q632,110 600,164', 'none', 4), line([(600, 56), (606, 36)], 8), g(cucumber(), 700, 110, .85), basket(600, 165, 'gourd family'),
    g(pod(), 130, 420, 1.1, -20), g(pod(), 265, 410, 1.1, 15), basket(205, 450, 'bean family'), ''.join(g(grain(), x, 400, 1) for x in (520, 570, 620, 670)), basket(600, 450, 'grass family'))
# wings from inside
BONE = '#fdfbf3'
def bone(p, c=BONE, w=13): return stroke(p, w + 6, INK) + stroke(p, w, c)
A, B, C_, F_ = '#f2a65a', '#7fb3dd', '#c9a3e0', '#8fcf7a'
batwing = path('M40,250 L150,110 L330,70 L390,200 Q320,190 290,260 Q240,215 200,290 Q140,240 60,300 Z', '#cfae9c')
put('expl.8.0', lab(200, 50, "bat's wing", 30), g(batwing, 0, 20, .95), g(bone([(50, 255), (105, 170)], A) + bone([(105, 170), (185, 125)], B) + bone([(185, 125), (325, 78)], F_, 7) + bone([(185, 125), (385, 198)], F_, 7) + bone([(185, 125), (290, 255)], F_, 7) + bone([(185, 125), (202, 285)], F_, 7) + bone([(185, 125), (172, 88)], F_, 7), 0, 20, .95), lab(200, 350, 'skin between long fingers'),
    lab(600, 50, "crow's wing", 30), ''.join(el(490 + i * 30, 215 + (i % 2) * 4 - i * 4, 15, 88, '#5b5b6b', -8 - i * 5) for i in range(8)), bone([(470, 190), (530, 130)], A), bone([(530, 130), (640, 150)], B), bone([(640, 150), (715, 125)], F_), lab(600, 350, 'feathers on arm bones'),
    lab(400, 415, "butterfly's wing", 30), path('M300,540 C290,430 450,410 500,460 C500,520 400,560 300,540 Z', '#f28c28'), ''.join(line([(300, 540), p], 3) for p in ((400, 440), (460, 440), (495, 480), (440, 530))), lab(520, 525, 'a thin sheet,', a='start'), lab(520, 558, 'no bones', a='start'))
def limb(y, fl, spread):
    b = bone([(60, y), (230, y)], A, 20) + bone([(245, y - 12), (430, y - 12)], B, 11) + bone([(245, y + 14), (430, y + 14)], B, 11) + circ(456, y, 20, C_)
    for i, a in enumerate(spread):
        t = math.radians(a); L = fl[i]; b += bone([(480, y + (i - 2) * 9), (round(480 + L * math.cos(t)), round(y + (i - 2) * 9 + L * math.sin(t)))], F_, 9)
    return b
put('expl.8.1', lab(60, 60, "a person's arm and hand", 30, a='start'), limb(170, (70, 110, 118, 110, 90), (-50, -16, 0, 14, 30)), lab(60, 320, "a bat's wing", 30, a='start'), limb(430, (60, 200, 290, 260, 190), (-65, -22, -2, 14, 32)),
    lab(145, 260, 'upper arm'), lab(337, 260, 'lower arm'), lab(456, 260, 'wrist'), lab(640, 260, 'five fingers'), lab(400, 585, 'bones only, not to scale', 24))
# a key
def qbox(x, y, t, w): return rect(x - w / 2, y - 30, w, 60, GOLD, 12) + lab(x, y + 9, t, 26)
def yn(x, y, t): return lab(x, y, t, 26, '#2e7d32' if t == 'yes' else '#b3392b')
put('expl.9.0', qbox(400, 60, 'Are there any legs?', 310), arrow(330, 92, 215, 168), yn(235, 125, 'yes'), arrow(470, 92, 585, 168), yn(560, 125, 'no'), qbox(200, 205, 'Are there six legs?', 300), qbox(600, 205, 'Is there a shell?', 300),
    arrow(150, 238, 110, 330), yn(95, 285, 'yes'), arrow(250, 238, 290, 330), yn(305, 285, 'no'), arrow(550, 238, 510, 330), yn(495, 285, 'yes'), arrow(650, 238, 690, 330), yn(705, 285, 'no'),
    g(ant(), 105, 420, 1), g(spider(), 300, 420, 1), g(snail(), 500, 420, 1), g(worm(), 695, 420, 1), *[lab(x, 540, n, 30) for x, n in ((105, 'ant'), (300, 'spider'), (500, 'snail'), (695, 'earthworm'))])
put('expl.9', rect(0, 380, 800, 220, '#d8b48a', 0), ''.join(line([(x, y), (x + 120, y)], 3, 'stroke="#b98f62"') for x, y in ((40, 440), (300, 500), (560, 440), (120, 560), (620, 550))), g(snail(), 380, 310, 2), lens(400, 290, 150), lab(400, 60, 'Who is this?', 34))
put('expl.11', rect(60, 130, 400, 300, '#f3e2b8', 10), line([(260, 130), (260, 430)], 4), g(sprig(), 160, 270, 1.5), g(crow(), 355, 270, 1), lab(260, 480, 'sorted by looks', 28), stroke([(620, 400), (700, 300), (660, 190)], 22, '#5a6478'), rect(600, 130, 46, 150, '#7f8aa0', 10, 'transform="rotate(-25 620 200)"'), rect(540, 330, 130, 16, '#5a6478', 4), rect(540, 405, 190, 26, '#5a6478', 8), lab(635, 480, 'a microscope', 28))
def tile(x, y, w, f, body, name, s=.8): return rect(x, y, w, 185, f, 14) + g(body, x + w / 2, y + 78, s) + lab(x + w / 2, y + 168, name, 24)
def rod(x, y, r=0, f='#9fd08a', s=1): return f'<rect class="o" x="{x-34*s}" y="{y-13*s}" width="{68*s}" height="{26*s}" rx="{13*s}" fill="{f}" transform="rotate({r} {x} {y})"/>'
pro = el(0, 0, 44, 24, '#a8d8c8') + circ(-8, 0, 11, '#7a5aa8') + path('M44,0 q18,-16 32,0', 'none', 4)
put('expl.11.0', lab(20, 50, '1735: two kingdoms', 30, a='start'), tile(20, 70, 180, PALE, sprig(), 'plants'), tile(220, 70, 180, BLUE, crow(), 'animals'), lab(20, 320, '1969: five kingdoms', 30, a='start'),
    *[tile(8 + i * 158, 340, 150, f, b, n, .72) for i, (f, b, n) in enumerate([(PALE, sprig(), 'plants'), (BLUE, crow(), 'animals'), ('#f6dfc0', mush(), 'fungi'), ('#e8d9f5', pro, 'others'), ('#fbeeb4', rod(-20, -20, 20) + rod(20, 22, -30), 'bacteria')])], lab(400, 570, 'others: they have a nucleus, and most are one single cell', 26))
put('expl.12', f'<rect class="o" x="70" y="200" width="290" height="140" rx="70" fill="#a8d48a"/>', path('M130,270 q20,-40 40,0 t40,0 t40,0 t40,0', 'none', 5, '#7a5aa8'), circ(590, 270, 100, '#f3b7a0'), path('M540,270 q14,-34 28,0 t28,0 t28,0 t20,0', 'none', 5, '#7a5aa8'), lab(215, 410, 'a bacterium', 32), lab(590, 410, 'an archaeon', 32), lab(400, 480, 'purple line: the DNA, lying loose in the cell', 27), lab(400, 540, 'drawn many thousand times bigger', 27))
BE = ['#e8593b', '#4aa3df', '#7ab648', '#f6c744']
def beads(y, s, name): return lab(30, y - 42, name, 27, a='start') + line([(40, y), (760, y)], 4) + ''.join(circ(60 + i * 62, y, 24, BE[c]) for i, c in enumerate(s))
s1 = [0, 2, 1, 1, 3, 0, 2, 3, 1, 0, 2, 2]; s2 = s1[:]; s2[7] = 0; s3 = [3, 2, 0, 1, 2, 2, 1, 3, 0, 0, 1, 3]
put('expl.12.0', beads(130, s1, 'living thing 1'), beads(310, s2, 'living thing 2: one bead is different'), rect(462, 276, 64, 68, 'none', 12, 'style="stroke-dasharray:8 7"'), beads(490, s3, 'living thing 3: most beads are different'), lab(400, 575, 'a made-up example', 24))
put('expl.12.1', stroke([(400, 500), (400, 410), (140, 300)], 34, BROWN), stroke([(400, 500), (400, 300)], 34, BROWN), stroke([(400, 410), (655, 300)], 34, BROWN),
    rect(20, 70, 235, 225, '#fbeeb4', 16), rect(283, 70, 235, 225, PINK, 16), rect(546, 70, 235, 225, PALE, 16), rod(100, 130, 20, s=1.3), rod(170, 190, -30, s=1.3), circ(360, 130, 26, '#f3b7a0'), circ(435, 180, 26, '#f3b7a0'), g(crow(), 620, 130, .55), g(sprig(), 725, 130, .6), g(mush(), 620, 205, .55), g(face(), 725, 205, .55),
    lab(137, 275, 'bacteria', 28), lab(400, 275, 'archaea', 28), lab(663, 275, 'have a nucleus', 27), lab(400, 540, 'ancestors of all living things', 30))
put('expl.14', *[rect(x, y, 375, 275, f, 16) + g(b, x + 115, y + 125, 1.25, r) + lab(x + 187, y + 250, n, 27) + e for x, y, f, b, r, n, e in [
    (15, 15, BLUE, crow(), 0, 'a crow sees a cat', g(cat(), 320, 120, .8)), (410, 15, PALE, sprig(), 22, 'a tulsi plant senses light', circ(715, 80, 36, GOLD) + ''.join(line([(715 + 48 * math.cos(a), 80 + 48 * math.sin(a)), (715 + 64 * math.cos(a), 80 + 64 * math.sin(a))], 4) for a in [k * math.pi / 4 for k in range(8)])),
    (15, 310, '#f0dfca', mush(), 0, 'threads grow towards food', stroke([(130, 505), (200, 490), (260, 480)], 4, '#8b7a66') + stroke([(130, 505), (190, 510), (255, 500)], 4, '#8b7a66') + leaf(310, 480, 44, 18, 15, '#a9794a')), (410, 310, '#fbeeb4', rod(0, 0, 0, s=1.1) + path('M-38,0 q-14,-16 -24,0 t-24,0', 'none', 4), 0, 'a bacterium senses sugar', arrow(590, 435, 660, 435) + ''.join(rect(700 + dx, 410 + dy, 20, 20, '#fff', 3) for dx, dy in ((0, 0), (30, 14), (6, 32))))]])

# ---- flashcards
def bloom(x, y): return ''.join(el(x + 34 * math.cos(a), y + 34 * math.sin(a), 30, 15, GOLD, math.degrees(a)) for a in [k * 2 * math.pi / 5 - math.pi / 2 for k in range(5)]) + circ(x, y, 14, '#e8a020')
put('term.9', stroke([(130, 470), (130, 320)], 8, DARK), path('M105,320 C95,250 120,210 130,200 C140,210 165,250 155,320 Z', DARK), lab(130, 530, 'bud', 30), stroke([(390, 470), (390, 330)], 8, DARK), g(cap(0, 2), 390, 300), bloom(390, 275), lab(390, 530, 'flower', 30), g(tomato(), 650, 340, 1.9), lab(650, 530, 'tomato', 30),
    lab(400, 70, 'the same green calyx', 32), line([(330, 85), (145, 195)], 3), line([(375, 85), (324, 288)], 3), line([(470, 85), (620, 250)], 3))
put('term.19', circ(215, 190, 165, BLUE), circ(585, 190, 165, PALE), circ(400, 430, 155, '#f6dfc0'), g(crow(), 210, 165, 1.2), lab(215, 290, 'animals', 30), g(sprig(), 585, 165, 1.2), lab(585, 290, 'plants', 30), g(mush(), 400, 400, 1.3), lab(400, 530, 'fungi', 30))

# ---- pictures of whole activities
four = [('cat', cat()), ('crow', crow()), ('bat', bat()), ('butterfly', fly())]
put('flow.a3', title('Which one is the odd one out?'), *[card(110 + i * 193, 290, 176, 260, b, n, .82) for i, (n, b) in enumerate(four)], q(400, 530, 90))
def grid(x0=170, y0=130, cw=195, rh=95):
    b = rect(30, y0 - 60, x0 - 30 + 3 * cw, 60 + 4 * rh, CARD, 6) + line([(30, y0), (x0 + 3 * cw, y0)], 4)
    for i in range(3): b += line([(x0 + i * cw, y0 - 60), (x0 + i * cw, y0 + 4 * rh)], 4) + lab(x0 + (i + .5) * cw, y0 - 20, f'season {i+1}', 26)
    for j in range(4): b += (line([(30, y0 + j * rh), (x0 + 3 * cw, y0 + j * rh)], 4) if j else '') + lab(30 + (x0 - 30) / 2, y0 + (j + .6) * rh, f'bag {j+1}', 27)
    return b
def mgrid(x, y):
    b = lab(x + 245, y - 14, 'season', 26) + rect(x, y, 390, 280, CARD, 6) + ''.join(line([(x + 100 + i * 97, y), (x + 100 + i * 97, y + 280)], 4) + lab(x + 148 + i * 97, y + 38, str(i + 1), 26) for i in range(3))
    return b + ''.join(line([(x, y + 56 * j), (x + 390, y + 56 * j)], 4) + lab(x + 50, y + 56 * j + 37, f'bag {j}', 24) for j in range(1, 5))
bag = path('M-70,-40 L70,-40 L58,60 L-58,60 Z', '#9a8672') + el(0, -40, 70, 16, '#6b4a34')
put('flow.c2', title('Four bags, three seasons'), *[g(bag, 110 + i * 193, 190, 1) + lab(110 + i * 193, 290, f'bag {i+1}', 28) for i in range(4)], lab(400, 360, 'Who grows in each bag, season by season?', 29), g(tomato(), 90, 455, .75), g(brinjal(), 195, 450, .75), g(chilli(), 295, 450, .75), g(cucumber(), 400, 450, .75), g(pod(), 510, 460, .9), path('M600,400 C585,440 590,460 575,490 C580,535 650,535 650,490 C635,460 640,440 625,400 Z', '#b9e08f'), circ(715, 465, 15, GREEN), circ(748, 465, 15, GREEN), lab(400, 575, 'seven plants to fit in', 27))
def flat5(y, s=.95, names=True): return ''.join(g(f(), 90 + i * 155, y, s) + (lab(90 + i * 155, y + 125, n, 25) if names else '') for i, (n, f) in enumerate(VEG))
put('flow.e1', title('What is the same, and what is different?'), plate(400, 270, 380, 150), flat5(260, .95, False), *[lab(90 + i * 155, 460, n, 27) for i, (n, _) in enumerate(VEG)], lab(400, 540, 'First sort by colour. Then look at the tops and the seeds.', 27))
def upside(x, y): return ''.join([path(f'M{x-90},{y} C{x-80},{y-95} {x+80},{y-95} {x+90},{y} Z', '#c99a6b')])
def sheet(x, y, w, f): return poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2 + 30, y + 110), (x - w / 2 - 30, y + 110)], f)
put('flow.e3', title('Leave the caps on paper overnight'), sheet(210, 260, 250, '#fff'), upside(210, 320), sheet(590, 260, 250, '#3a3a48'), upside(590, 320), lab(210, 420, 'white paper', 28), lab(590, 420, 'dark paper', 28), lab(400, 510, 'What will be on the paper in the morning?', 30), path('M420,120 a46,46 0 1 0 30,80 a38,38 0 1 1 -30,-80', GOLD))
def clue(x, y, t, f, w=180): return rect(x - w / 2, y - 45, w, 90, f, 12) + lab(x, y - 4, t, 25) + lab(x, y + 27, 'family', 25)
CL = [('Grass', PALE), ('Bean', '#fbe3c0'), ('Tomato', PINK), ('Gourd', BLUE)]
put('flow.g1', *[clue(106 + i * 196, 75, t, f) for i, (t, f) in enumerate(CL)], lab(400, 165, '4 clue cards', 27), *[rect(36 + i * 148, 195 + j * 78, 136, 64, CARD, 10) + lab(104 + i * 148, 236 + j * 78, n, 23) for k, n in enumerate(['rice', 'moong', 'tomato', 'cucumber', 'wheat', 'chana', 'brinjal', 'pumpkin', 'ragi', 'peanut', 'chilli', 'maize', 'toor dal', 'potato', 'methi', 'sugarcane', 'capsicum', 'bitter gourd', 'watermelon', 'bottle gourd']) for i, j in [(k % 5, k // 5)]], lab(400, 555, '20 food cards: collect five of one family', 28))
put('flow.g2', title('Which rule puts two together?'), *[card(150 + i * 250, 280, 210, 280, b, n, 1) for i, (n, b) in enumerate([('cow', poly([(-44, -34), (-58, -62), (-26, -42)], '#eee') + poly([(44, -34), (58, -62), (26, -42)], '#eee') + el(-52, -18, 18, 10, '#a8683c') + el(52, -18, 18, 10, '#a8683c') + path('M-36,-40 L36,-40 L28,34 L-28,34 Z', '#a8683c') + el(0, 34, 32, 20, '#f0c9b4') + dot(-16, -12, 5) + dot(16, -12, 5) + dot(-10, 34, 4) + dot(10, 34, 4)), ('pigeon', g(crow().replace('#3a3a48', '#9aa5b5').replace('#23232e', '#7c879a').replace('#6d6d78', '#7fa393'), 0, 0)), ('ant', ant())])], q(400, 530, 90))

# ---- steps: games
pot = el(0, 10, 56, 40, '#d2ac78') + ''.join(dot(x, y, 4, '#8a6a42') for x, y in ((-24, 4), (10, -6), (26, 18), (-6, 26)))
put('setup.g1.1', rect(230, 50, 340, 440, CARD, 20), g(pot, 400, 200, 2), lab(400, 370, 'Potato', 40), lab(400, 430, 'Tomato family', 34, '#b3392b'), lab(400, 555, 'Which family may you ask for?', 31))
def bubble(x, y, w, h, *ls): return rect(x, y, w, h, '#fff', 24) + ''.join(lab(x + w / 2, y + 38 + i * 34, l, 27) for i, l in enumerate(ls))
backs = lambda x, y, n: ''.join(rect(x + i * 24, y - abs(i - n / 2) * 4, 46, 68, '#6fb7b0', 7) for i in range(n))
put('setup.g1.2', bubble(60, 50, 380, 100, 'Anyone from the', 'bean family?'), line([(220, 150), (200, 195)], 4), g(person(210, '#d9622b'), 190, 520), g(person(210, '#4f8fc7', '#3a2a22'), 610, 520), backs(120, 400, 5), backs(540, 400, 5), rect(375, 430, 50, 72, '#6fb7b0', 7), rect(368, 424, 50, 72, '#6fb7b0', 7), lab(400, 540, 'the pile', 26))
mini = lambda x, y, f: rect(x, y, 80, 100, f, 8)
put('setup.g1.3', lab(200, 90, 'Player 1', 30), lab(600, 90, 'Player 2', 30), *[mini(20 + i * 72, y, f) for y, f in ((120, PALE), (250, PINK)) for i in range(5)], *[mini(420 + i * 72, 120, BLUE) for i in range(5)], *[mini(420 + i * 72, 250, '#fbe3c0') for i in range(5)], lab(400, 430, 'Each full row is one family.', 30), lab(400, 480, 'How many families has each player?', 30))
three = [('crow', crow()), ('bat', bat()), ('cat', cat())]
pile = ''.join(rect(40 + i * 6, 200 - i * 6, 130, 190, '#6fb7b0', 12) for i in range(4))
put('setup.g2.0', pile, lab(115, 440, 'the others,', 26), lab(115, 472, 'face down', 26), *[card(300 + i * 190, 285, 172, 230, b, n, .85) for i, (n, b) in enumerate(three)], lab(490, 470, 'three cards for a first try', 28))
put('setup.g2.1', *[card(150 + i * 250, 230, 210, 270, b, n, 1.05) for i, (n, b) in enumerate(three)], q(400, 470, 90), lab(400, 550, 'Which two go together? What is the rule?', 30))
put('setup.g2.2', pile, *[card(300 + i * 190, 190, 172, 230, b, n, .85) for i, (n, b) in enumerate([('snail', snail()), ('mushroom', mush()), ('spider', spider())])], rect(250, 350, 500, 210, CARD, 8), line([(250, 410), (750, 410)], 4), line([(560, 350), (560, 560)], 4), lab(405, 390, 'name', 27), lab(655, 390, 'points', 27), line([(250, 485), (750, 485)], 3))

# ---- steps: vegetables
put('setup.e1.0', plate(400, 260, 385, 190), flat5(250, 1.05, False), *[lab(90 + i * 155, 490, n, 28) for i, (n, _) in enumerate(VEG)], lab(400, 560, 'Which ones go together by colour?', 30))
put('setup.e1.1', flat5(290, 1.05), q(400, 130, 90), lab(400, 540, 'Same seeds inside? Guess before you cut.', 30))
put('setup.e1.2', circ(400, 330, 150, '#e9d5b0'), stroke([(400, 250), (400, 110)], 26, INK), stroke([(400, 250), (400, 114)], 18, DARK), f'<ellipse cx="400" cy="210" rx="120" ry="62" fill="none" stroke="#d9622b" stroke-width="6" stroke-dasharray="14 10"/>', lab(440, 100, 'the stalk', 30, a='start'), hand(525, 215, 1.2), lab(400, 540, 'Is there a green cap around here?', 32))
put('setup.e1.3', rect(40, 330, 400, 40, '#d9a866', 10), lab(240, 410, 'chopping board', 26), path('M110,330 C110,200 370,200 370,330 Z', '#e9d5b0'), dashed([(240, 180), (240, 330)], '#d9622b', 6), poly([(228, 60), (252, 60), (252, 190), (240, 215), (228, 190)], '#cfd6de'), rect(226, 10, 28, 56, '#6b4a34', 8), lab(268, 110, 'a grown-up cuts', 25, a='start'), *[rect(500 + (i % 2) * 145, 20 + (i // 2) * 130, 130, 115, CARD, 6) + lab(565 + (i % 2) * 145, 125 + (i // 2) * 130, n, 24) for i, (n, _) in enumerate(VEG)], lab(400, 480, 'Put five seeds from each vegetable', 30), lab(400, 520, 'on the paper with the right name.', 30))
put('setup.e1.4', rect(90, 110, 330, 330, CARD, 6), lens(265, 260, 110), q(265, 290, 90), lab(490, 200, 'What shape?', 32, a='start'), lab(490, 265, 'Flat or fat?', 32, a='start'), lab(490, 330, 'How big?', 32, a='start'), lab(400, 540, 'Look at one kind of seed at a time.', 30))
put('setup.e1.5', circ(190, 210, 150, PALE), circ(520, 210, 150, '#fbe3c0'), lab(190, 220, 'one group', 28), lab(520, 220, 'another group', 28), flat5(470, .72, False), rect(690, 60, 100, 300, CARD, 6), lab(740, 105, 'my', 24), lab(740, 135, 'colour', 24), lab(740, 165, 'groups', 24), *[line([(706, y), (774, y)], 3) for y in (205, 245, 285, 325)], lab(400, 575, 'Sort by caps and seeds. Then compare with your list.', 27))
CER = ''.join(rect(60, 40 + i * 180, 680, 155, f, 16) + lab(85, 84 + i * 180, n, 32, a='start') + line([(85, 130 + i * 180), (710, 130 + i * 180)], 3) + line([(85, 168 + i * 180), (710, 168 + i * 180)], 3) for i, (n, f) in enumerate([('What I think', '#fbe3c0'), ('What I saw', BLUE), ('Why', PALE)]))
for k in ('setup.e1.6', 'setup.e2.4', 'setup.e3.4'): put(k, CER)

# ---- steps: stems and mushrooms
put('setup.e2.0', g(stroke([(0, -130), (0, 210)], 34, INK) + stroke([(0, -130), (0, 210)], 26, '#8fc46e'), 380, 290, 1, 12), g(rect(0, 0, 250, 66, SKIN, 33) + path('M14,16 q-4,18 2,34', 'none', 3), 400, 250, 1, 8), g(rect(-250, 0, 250, 66, SKIN, 33) + path('M-14,16 q4,18 -2,34', 'none', 3), 370, 260, 1, -6), lab(190, 220, 'thumb', 30), lab(560, 230, 'finger', 30), path('M300,130 C330,90 430,90 460,130', 'none', 5), poly([(450, 112), (474, 142), (440, 138)], INK), poly([(310, 112), (286, 142), (320, 138)], INK), lab(380, 75, 'roll it slowly', 30), lab(400, 570, 'Smooth all around, or flat sides and edges?', 30))
put('setup.e2.1', g(person(330, '#d9622b'), 260, 560), rect(214, 232, 92, 26, '#4f8fc7', 8), lab(70, 250, 'cloth', 28), line([(108, 242), (210, 245)], 3), stroke([(290, 340), (420, 330)], 30, INK), stroke([(290, 340), (420, 330)], 22, SKIN), stroke([(440, 410), (440, 230)], 12, DARK), lab(440, 210, 'a stem', 28), stroke([(460, 320), (600, 350)], 30, INK), stroke([(460, 320), (600, 350)], 22, '#9c6340'), rect(590, 300, 200, 100, '#4f8fc7', 30), bubble(440, 60, 320, 70, 'Square or round?'), lab(640, 470, 'someone hands you', 27), lab(640, 505, 'one at a time', 27))
put('setup.e3.2', poly([(130, 380), (600, 380), (680, 560), (50, 560)], '#fff'), path('M190,200 C210,70 490,70 510,200 Z', '#c99a6b'), ''.join(line([(x, 200), (x, 216)], 3) for x in range(205, 510, 20)), line([(190, 216), (510, 216)], 4), arrow(350, 350, 350, 240), q(365, 500, 110), hand(500, 160, 1.3, -8), lab(540, 345, 'straight up', 30))
put('setup.e3.3', poly([(130, 130), (640, 130), (730, 470), (40, 470)], '#fff'), el(260, 300, 34, 24, '#6f9a3a'), line([(246, 296), (262, 296)], 4, 'stroke="#fff"'), lab(260, 370, 'a moong seed', 28), dashed([(400, 210), (580, 210), (600, 390), (400, 390), (400, 210)], '#d9622b', 4), lab(500, 295, 'what you', 27), lab(500, 328, 'found', 27), lab(400, 540, 'Can you see one single grain by itself?', 30))

# ---- steps: activities
five = ['living thing', 'animal', 'backbone animal', 'mammal', 'primate']
put('setup.a1.3', *[g(b, 130 + i * 270, 100, 1.1) + lab(130 + i * 270, 195, n, 28) for i, (n, b) in enumerate([('cat', cat()), ('crow', crow()), ('monkey', monkey())])], *[rect(x, 470 - h, w, h, f, 10) for x, w, h, f in ((20, 190, 170, '#f9e6a8'), (225, 165, 145, BLUE), (405, 150, 122, PALE), (570, 120, 100, PINK), (705, 85, 78, '#dccdf0'))], lab(115, 510, 'living thing', 24), lab(307, 510, 'animal', 24), lab(480, 510, 'backbone', 24), lab(480, 538, 'animal', 24), lab(630, 510, 'mammal', 24), lab(742, 510, 'primate', 24), lab(400, 260, 'Where does each one have to stop?', 30))
put('setup.a2.2', g(person(250, '#d9622b', '#8a8a95'), 130, 470), g(person(290, '#4f8fc7', '#2a2233', '#8d5a3b'), 310, 470), g(person(230, '#5fa86a', '#3a2a22', '#d9a47c'), 490, 470), g(person(170, '#8a5fb0'), 660, 470), q(400, 110, 80), lab(400, 540, 'What is true of every one of them?', 32))
put('setup.a3.1', *[card(110 + i * 193, 190, 176, 250, b, n, .82) + lab(110 + i * 193, 375, 'because', 26) + line([(40 + i * 193, 425), (180 + i * 193, 425)], 4) + line([(40 + i * 193, 475), (180 + i * 193, 475)], 4) for i, (n, b) in enumerate(four)], lab(400, 560, 'Find a reason for each one.', 32))
put('setup.a4.2', g(person(260, '#8a5fb0'), 160, 480), g(person(300, '#4f8fc7', '#8a8a95'), 630, 480), rect(300, 250, 200, 230, CARD, 8), rect(365, 268, 70, 34, GOLD, 6), arrow(380, 304, 340, 350), arrow(420, 304, 460, 350), rect(312, 358, 56, 30, GOLD, 6), circ(465, 375, 17, '#fff'), arrow(330, 390, 322, 430), arrow(350, 390, 368, 430), circ(320, 452, 15, '#fff'), circ(372, 452, 15, '#fff'), leaf(540, 300, 40, 20, -30), bubble(300, 60, 400, 70, 'Who is this leaf?'), lab(400, 550, 'Only the key may help. Nobody tells the name.', 29))
put('setup.a5.2', *[stroke([(400, 400), (x, y)], 24, INK) + stroke([(400, 400), (x, y)], 16, BROWN) for x, y in ((110, 190), (300, 130), (500, 130), (690, 190))], path('M370,560 L382,390 L418,390 L430,560 Z', BROWN), *[rect(x - 72, y - 62, 144, 66, CARD, 10) + lab(x, y - 33, n, 24) + lab(x, y - 8, 'family', 24) for x, y, n in ((110, 190, 'grass'), (300, 130, 'bean'), (500, 130, 'tomato'), (690, 190, 'gourd'))], path('M640,250 C580,330 490,380 440,430', 'none', 5, '#d9622b'), poly([(452, 408), (432, 438), (468, 432)], '#d9622b'), hand(440, 470, 1.1), q(330, 510, 80))
pg = lambda x, y, b, n, s=.8: rect(x, y, 150, 190, CARD, 4) + g(b, x + 75, y + 80, s) + lab(x + 75, y + 172, n, 25)
put('setup.p1.0', pg(40, 90, sprig(), 'tulsi'), pg(215, 90, ant(), 'ant'), pg(390, 90, spider(), 'spider'), pg(565, 90, g(face(), 0, 0), 'me'), *[rect(60 + i * 10, 330 + i * 8, 150, 190, '#fff', 4) for i in range(5)], lab(540, 400, 'One living thing on each page.', 30), lab(540, 445, 'Keep the pages loose for now.', 30), g(rect(0, 0, 170, 22, GOLD, 4) + poly([(170, 0), (205, 11), (170, 22)], '#f0d6ae'), 440, 490))
put('setup.p1.1', rect(30, 40, 450, 430, '#8b5a2b', 8), rect(52, 62, 406, 386, BLUE, 4), rect(52, 350, 406, 98, '#a5d38a', 0), g(tree(), 150, 300, 1.9), line([(60, 130), (450, 110)], 4), g(crow(), 330, 82, .7), line([(255, 62), (255, 448)], 10, 'stroke="#8b5a2b"'), pg(560, 60, crow(), 'crow', .75), pg(560, 270, tree(), 'tree'), lab(400, 540, 'A new page for everyone you see outside', 30))
def sheet2(x, n): return rect(x, 90, 240, 330, CARD, 8) + lab(x + 120, 130, n, 26) + ''.join(rect(x + 20 + (i % 2) * 105, 150 + (i // 2) * 130, 95, 115, f, 10) for i, f in enumerate([PALE, '#fbe3c0', BLUE, PINK]))
ringed = lambda x, y: g(chilli(), x, y, .5) + f'<circle cx="{x}" cy="{y+4}" r="46" fill="none" stroke="#d9622b" stroke-width="6"/>'
put('setup.c1.2', title('Find the same vegetable on all three'), sheet2(20, "the cook's"), sheet2(280, "the farmer's"), sheet2(540, "the shopkeeper's"), ringed(88, 205), ringed(453, 205), ringed(608, 335), lab(400, 480, 'Who are the neighbours', 30), lab(400, 520, 'on each sheet?', 30))
put('setup.c2.0', *[lab(30, 90 + i * 62, n, 27, a='start') + line([(205, 96 + i * 62), (345, 96 + i * 62)], 3) for i, n in enumerate(['tomato', 'brinjal', 'chilli', 'cucumber', 'bottle gourd', 'beans', 'peas'])], lab(275, 48, 'family', 26), mgrid(390, 70), lab(580, 400, 'one row for each bag,', 26), lab(580, 436, 'one column for each season', 26), lab(400, 560, 'Write the families first, then draw the table.', 30))
put('setup.c2.2', grid(), rect(38, 138, 710, 78, 'none', 10, 'style="stroke:#d9622b;stroke-width:6"'), line([(200, 195), (640, 195)], 5), poly([(636, 184), (664, 195), (636, 206)], INK), hand(215, 205, 1), lab(400, 560, 'Move across one bag. Is the family different each time?', 28))

# ---- story
def wilt(h, dead=True, fruit=RED):
    c = '#8ba05a' if dead else '#79a84e'
    b = path(f'M0,0 C0,{-h*.6} 10,{-h} {40},{-h*.9} C70,{-h*.8} 78,{-h*.55} 80,{-h*.45}', 'none', 8, '#6f8240')
    for x, y, r in ((18, -h * .5, 75), (-16, -h * .42, 105), (36, -h * .72, 80), (70, -h * .55, 85), (86, -h * .25, 92), (10, -h * .75, 100)): b += leaf(x, y + 16, 30, 12, r, c)
    return b + circ(-22, -h * .18, 14, '#a8c46a')
def vine(): return line([(0, 0), (0, -290)], 3, 'stroke="#b08d57"') + path('M0,0 C-26,-60 26,-120 0,-180 C-20,-220 16,-250 4,-290', 'none', 8, DARK) + ''.join(poly([(x + s * 8, y), (x + s * 34, y - 24), (x + s * 62, y - 6), (x + s * 52, y + 24), (x + s * 22, y + 26)], '#5fae4a') for x, y, s in ((-6, -50, -1), (8, -95, 1), (0, -150, -1), (0, -205, 1), (4, -260, -1)))
put('story.2', rect(0, 0, 800, 460, '#cfe6f2', 0, 'style="stroke:none"'), rect(0, 250, 800, 220, '#e3c9a4', 0), rect(0, 470, 800, 130, '#cfae86', 0), *[g(bag, x, 480, 1.1) for x in (150, 400, 650)], g(wilt(190, False), 385, 440), g(vine(), 650, 440), lab(150, 585, 'empty', 30), lab(400, 585, 'chilli', 30), lab(650, 585, 'cucumber', 30))
def half(col, flesh, seeds): return circ(0, 0, 62, col) + circ(0, 0, 50, flesh) + seeds
sm = lambda pts: ''.join(circ(x, y, 6, '#f0dca6') for x, y in pts)
ring = [(round(28 * math.cos(k * math.pi / 4)), round(28 * math.sin(k * math.pi / 4))) for k in range(8)]
put('story.4', el(400, 300, 394, 290, '#d5dae1'), el(400, 300, 378, 274, '#e9edf2'), *[g(b, x, y, 1) + sd for x, y, b, sd in [
    (230, 210, half(RED, '#f59a84', sm(ring)), ''.join(rseed(320 + i * 28, 200, 10) for i in range(4))), (520, 210, half(PURPLE, '#f3ecd2', sm(ring)), ''.join(rseed(610 + i * 26, 200, 10) for i in range(4))),
    (230, 390, half('#5fae4a', '#dcefc4', circ(0, 0, 18, '#f3f7e4') + sm([(0, -24), (22, 10), (-22, 10), (0, 24)])), ''.join(rseed(320 + i * 28, 385, 10) for i in range(4))), (520, 390, half('#3f8f3f', '#e6f3cd', ''.join(lseed(x * .8, y * .8, 11, 4, math.degrees(math.atan2(y, x))) for x, y in ring)), ''.join(lseed(625 + (i % 2) * 54, 370 + (i // 2) * 30, 24, 8, 0) for i in range(4)))]],
    lab(230, 302, 'tomato'), lab(520, 302, 'brinjal'), lab(230, 482, 'chilli'), lab(520, 482, 'cucumber'))
sbox = lambda x, y, t, n: rect(x, y, 310, 190, '#c98d4f', 10) + rect(x + 20, y + 28, 270, 60, CARD, 6) + lab(x + 155, y + 68, t, 29) + lab(x + 155, y + 125, n[0], 24, '#fff') + lab(x + 155, y + 158, n[1], 24, '#fff')
put('story.5', rect(0, 0, 800, 600, '#e9d3ae', 0), sbox(30, 60, 'tomato family', ('tomato, brinjal,', 'chilli')), sbox(30, 300, 'gourd family', ('cucumber,', 'bottle gourd')), mgrid(385, 90), lab(580, 430, "Kavya's chart", 30), lab(580, 470, 'for the grow bags', 27))

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, b in D.items(): open(os.path.join(out, k + '.svg'), 'w').write(wrap(b))
    print(len(D))

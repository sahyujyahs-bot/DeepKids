"""Code-drawn core-idea diagrams for many Science L4/L5 units (flat style).
python3 app/build/drawings_py/l45_h250c.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, arrow, INK
from l45_h4 import (rect, path, thin, dashed, T, title, ground, sc, sine, wl, stars, clock, barrow, drop, sun,
                    CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, BROWN)

out = {}
DK, PUR, SKIN = '#2a2f45', '#9b6fc4', '#e9b48e'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def pn(x, y, w, h, lab=None, f='#fff'): return rect(x, y, w, h, f, 14) + (T(x + w / 2, y + h - 12, lab, 's') if lab else '')
def lab(x, y, s): return T(x, y, s, 's')
def fig(x, y, s=1, col='#4aa3df', skin=SKIN):
    return sc(rect(-18, 0, 36, 62, col, 14) + rect(-16, 56, 14, 52, '#3a3f5c', 5) + rect(2, 56, 14, 52, '#3a3f5c', 5) + circ(0, -20, 20, skin), x, y, s)
def bird(x, y, s=1, col='#8a5a3a'):
    b = el(0, 0, 44, 28, col) + circ(40, -22, 16, col) + poly([(54, -24), (74, -18), (54, -14)], YEL) + poly([(-40, -4), (-84, 12), (-40, 16)], col) + dot(45, -26, 3) + thin(-4, 26, -4, 50, INK, 4) + thin(10, 26, 10, 50, INK, 4)
    return sc(b, x, y, s)
def tree(x, y, s=1, f='#5fae4a'):
    return sc(rect(-10, 0, 20, 70, BROWN, 3) + circ(0, -20, 52, f) + circ(-36, 6, 34, f) + circ(36, 6, 34, f), x, y, s)
def plant(x, y, s=1, f='#5fae4a'):
    return sc(thin(0, 0, 0, 80, '#3b7a2c', 6) + el(-24, 30, 26, 11, f, -30) + el(24, 14, 26, 11, f, 30) + el(0, -6, 12, 24, f), x, y, s)
def cell(x, y, rx=60, ry=48, f='#bfe3f5', nuc=True):
    return el(x, y, rx, ry, f) + (circ(x - rx * .1, y, ry * .38, '#9b6fc4') if nuc else '')
def fsh(x, y, s=1, f='#f4a64a', flip=1):
    b = el(0, 0, 50, 24, f) + poly([(44, 0), (78, -22), (78, 22)], f) + dot(-30, -5, 4) + path('M-10,-22 Q10,-40 28,-20Z', f)
    return f'<g transform="translate({x} {y}) scale({-s*flip} {s})">{b}</g>'
def frog(x, y, s=1, f='#6fbf4a'):
    return sc(el(0, 0, 50, 34, f) + circ(-26, -34, 15, f) + circ(26, -34, 15, f) + dot(-26, -36, 6) + dot(26, -36, 6) + el(-48, 30, 24, 10, f, 20) + el(48, 30, 24, 10, f, -20), x, y, s)
def snake(x, y, s=1, f='#8aa83a'):
    return sc(f'<path d="M-100,20 Q-60,-40 -20,10 T60,0 T110,-20" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M-100,20 Q-60,-40 -20,10 T60,0 T110,-20" fill="none" stroke="{f}" stroke-width="22" stroke-linecap="round"/>' + circ(116, -22, 18, f) + dot(122, -28, 4) + thin(132, -20, 150, -16, RED, 3), x, y, s)
def quad(x, y, s=1, f='#d9a05b', flip=1, stripe=False):
    b = el(0, 0, 70, 36, f) + rect(-66, 20, 14, 52, f, 5) + rect(-34, 20, 14, 52, f, 5) + rect(24, 20, 14, 52, f, 5) + rect(52, 20, 14, 52, f, 5) + el(78, -28, 28, 24, f) + dot(88, -32, 4) + thin(-70, -10, -96, 20, INK, 4)
    if stripe: b += ''.join(thin(-40 + k * 26, -34, -30 + k * 26, -4, INK, 6) for k in range(4))
    return f'<g transform="translate({x} {y}) scale({-s*flip} {s})">{b}</g>'
def label_box(x, y, w, s, f='#fff'): return rect(x, y, w, 40, f, 10) + T(x + w / 2, y + 28, s, 's')
def sunmoon(x, y): return circ(x, y, 22, '#f6e27a') + circ(x + 10, y - 6, 18, CREAM)
def vessel(x1, y1, x2, y2, w=22, col='#e8593b'): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round"/><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def qm(x, y, s=60): return f'<text class="t" x="{x}" y="{y}" text-anchor="middle" style="font-size:{s}px">?</text>'
def star(x, y, r, f='#f6c744'):
    pts = [(x + (r if k % 2 == 0 else r * .45) * math.sin(math.pi * k / 5), y - (r if k % 2 == 0 else r * .45) * math.cos(math.pi * k / 5)) for k in range(10)]
    return poly([(round(a), round(b)) for a, b in pts], f)
def tick(x, y): return f'<path d="M{x-12},{y} L{x-3},{y+10} L{x+14},{y-14}" fill="none" stroke="#2f9a3f" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y): return thin(x - 11, y - 11, x + 11, y + 11, RED, 6) + thin(x - 11, y + 11, x + 11, y - 11, RED, 6)
def tl(x, y, s, a='middle'): return T(x, y, s, 's', a)

# ---------------- animals ----------------
U = 'sci.animal-behaviour.migration.L4'
put(U, 'expl.4', title('Three ways to find the way')
    + pn(40, 90, 230, 400) + pn(285, 90, 230, 400) + pn(530, 90, 230, 400)
    + rect(50, 330, 210, 150, '#e9d9a8', 8) + sc(el(0, 0, 50, 26, '#6b8e5a') + circ(52, -8, 13, '#6b8e5a') + el(-16, 24, 18, 8, '#6b8e5a', 20) + el(16, 24, 18, 8, '#6b8e5a', -20), 150, 330) + sunmoon(220, 140)
    + dot(80, 150, 3) + dot(120, 200, 3) + dot(190, 210, 3) + lab(155, 520, 'Turtle: beach')
    + rect(295, 150, 210, 330, '#bfe3f5', 8) + wl(sine(300, 190, 200, 10, 70), '#fff', 4) + wl(sine(300, 420, 200, 10, 70, 1), '#fff', 4) + fsh(400, 300, .9, '#c9ced8') + arrow(450, 300, 495, 300) + lab(400, 520, 'Hilsa: river')
    + poly([(530, 490), (760, 490), (760, 300), (700, 220), (640, 330)], '#fff') + poly([(530, 330), (600, 250), (650, 330)], '#e8eef5') + bird(680, 200, .75) + arrow(640, 240, 610, 320) + lab(645, 520, 'Bird: slope'))
put(U, 'expl.7', title('Four ways to follow a journey')
    + pn(40, 90, 340, 200) + pn(420, 90, 340, 200) + pn(40, 320, 340, 200) + pn(420, 320, 340, 200)
    + thin(210, 130, 210, 215, '#8a5a3a', 14) + rect(196, 160, 28, 18, YEL, 4) + lab(210, 270, 'ring on a leg')
    + sc(el(0, 0, 70, 38, '#e8e0d0') + circ(78, -30, 18, '#e8e0d0') + poly([(94, -30), (118, -22), (94, -18)], ORG) + rect(-30, -34, 44, 26, RED, 6), 570, 190) + lab(590, 270, 'tag on a goose')
    + circ(210, 410, 60, '#1f3a2f') + ''.join(circ(210 + dx, 410 + dy, r, '#7ae27a') for dx, dy, r in ((-22, -15, 10), (22, 8, 14), (-5, 28, 8))) + lab(210, 505, 'radar blobs')
    + rect(555, 340, 70, 130, DK, 14) + circ(590, 385, 18, YEL) + el(590, 430, 22, 10, GREEN) + lab(590, 505, 'phone sighting'))
U = 'sci.animals.animal-bodies.L4'
def jaw(kind):
    tooth = {'flat': lambda k: rect(-48 + k * 24, 0, 20, 22, '#fff', 4), 'point': lambda k: poly([(-48 + k * 24, 0), (-28 + k * 24, 0), (-38 + k * 24, 28)], '#fff')}
    return ''.join((tooth['flat'] if kind == 'flat' or (kind == 'mix' and k in (1, 2)) else tooth['point'])(k) for k in range(5 if kind != 'mix' else 4))
put(U, 'expl.1', title('Teeth match the food')
    + quad(145, 150, .75, '#f2f2f2') + quad(400, 150, .75, '#f4a64a', 1, True) + fig(655, 75, 1.0)
    + ''.join(sc(rect(-75, 0, 150, 70, '#ffd9d9', 14) + jaw(k), x, 270) for x, k in ((145, 'flat'), (400, 'point'), (655, 'mix')))
    + ''.join(lab(x, 400, s) for x, s in ((145, 'grind and chew'), (400, 'tear and cut'), (655, 'both kinds')))
    + ''.join(el(x, 470, 62, 26, c) + lab(x, 530, s) for x, c, s in ((145, '#bde28a', 'grass'), (400, '#f1a0a0', 'meat'), (655, '#e8c06a', 'plants and meat'))))
U = 'sci.animals.animal-minds.L4'
put(U, 'expl.6', title('A cuttlefish waits for a better meal')
    + rect(50, 90, 700, 440, '#bfe3f5', 20) + sc(el(0, 0, 70, 36, '#c9a5d9') + ''.join(thin(66, -16 + k * 8, 104, -20 + k * 12, '#c9a5d9', 6) for k in range(5)) + dot(-30, -10, 7), 190, 420)
    + el(370, 490, 24, 11, '#f4b6c6') + lab(370, 520, 'plain prawn, now') + rect(520, 250, 14, 250, '#fff', 3) + rect(620, 250, 14, 250, '#fff', 3) + thin(520, 250, 634, 250, '#fff', 8)
    + sc(el(0, 0, 28, 12, '#f2a24c') + thin(-22, -4, -42, -16, INK, 3), 577, 470) + lab(577, 520, 'shrimp, later') + clock(620, 160, 40, .6) + lab(620, 225, 'wait'))
put(U, 'expl.7', title('A raven makes and uses a tool')
    + stars(30).replace('#fff6e0', '#fff') + circ(660, 110, 34, '#f6e27a') + ground(480, '#6a5a4a') + rect(110, 380, 100, 100, '#8a5a3a', 8) + circ(160, 425, 10, YEL) + lab(160, 520, 'locked box')
    + rect(560, 390, 18, 90, BROWN, 3) + thin(520, 390, 640, 390, BROWN, 14) + bird(400, 340, 1.4, DK) + thin(450, 295, 500, 280, '#c9a06a', 6), '#38426a')
U = 'sci.animals.birds.L4'
put(U, 'expl.3', title('A bird locks its toes on a perch')
    + rect(40, 470, 720, 28, BROWN, 14) + path('M150,100 L190,100 L200,300 Q210,380 280,400 L420,410 L420,450 L240,450 Q130,430 140,300Z', '#f4c15d')
    + thin(178, 120, 185, 300, RED, 7) + path('M185,300 Q210,400 340,430', 'none', 7, RED) + lab(260, 140, 'cord')
    + circ(600, 230, 110, '#fff') + thin(510, 230, 690, 230, RED, 8) + ''.join(poly([(528 + k * 36, 230), (546 + k * 36, 208), (564 + k * 36, 230)], '#c9ced8') + poly([(528 + k * 36, 230), (546 + k * 36, 252), (564 + k * 36, 230)], '#c9ced8') for k in range(5)) + lab(600, 380, 'cord catches on ridges'))
put(U, 'expl.5', title('Five nests, five ways to hide')
    + ''.join(pn(20 + k * 154, 90, 146, 360) for k in range(5))
    + ''.join(el(52 + k * 24, 380, 11, 15, '#e8e0d0') for k in range(4)) + el(93, 400, 55, 14, '#c9b17a')
    + circ(247, 250, 52, GREEN) + path('M210,260 Q247,330 284,260Z', '#c9a06a') + el(247, 290, 8, 11, '#e8e0d0')
    + thin(401, 90, 401, 190, '#3b7a2c', 6) + path('M378,190 Q401,340 424,190Z', '#d9b45a')
    + rect(520, 130, 90, 20, BROWN, 4) + path('M530,150 Q570,220 610,150Z', '#a9794a')
    + rect(660, 120, 100, 310, BROWN, 8) + rect(702, 210, 14, 70, '#2a1f18', 6) + poly([(660, 245), (628, 255), (660, 267)], YEL)
    + ''.join(lab(93 + k * 154, 480, s) for k, s in enumerate(('ground', 'cup', 'woven', 'mud', 'tree hole'))))
put(U, 'expl.9', title('Ground birds after a fire') + ground(330, '#4a3f38')
    + ''.join(f'<g transform="translate({140 + k * 250} 360) rotate({70 - k * 8})">{rect(-10, -90, 20, 190, "#2a1f18", 3)}</g>' for k in range(3))
    + ''.join(bird(160 + k * 190, 450, .8, '#b58a5a') + dot(215 + k * 190, 505, 3) + dot(185 + k * 190, 515, 3) for k in range(3)) + circ(650, 140, 40, '#bdb4aa') + lab(400, 580, 'dark ground, dusty seeds'), '#6a625c')

# ---------------- vertebrates, body ----------------
U = 'sci.animals.courtship-and-mates.L4'
def crane(x, y, s=1, leap=False):
    b = el(0, 0, 40, 24, '#c9ced8') + thin(24, -14, 40, -80, '#c9ced8', 14) + circ(42, -86, 12, RED) + poly([(52, -88), (100, -84), (52, -80)], '#6b4a3a') + thin(-6, 20, -6, 100, GREY, 5) + thin(10, 20, 10, 100, GREY, 5)
    b += (el(-10, -40, 20, 70, '#c9ced8', -30) + el(10, -50, 20, 70, '#c9ced8', 30)) if leap else el(-14, 0, 40, 14, GREY, 10)
    return sc(b, x, y, s)
put(U, 'expl.4', title('A pair of sarus cranes dances') + ground(470, '#7cc4ee') + wl(sine(40, 480, 720, 5, 70), '#fff', 4) + crane(250, 290, 1.5, True) + sc(el(0, 0, 40, 24, '#c9ced8') + thin(-36, -8, -70, -30, '#c9ced8', 14) + circ(-76, -34, 12, RED) + poly([(-86, -34), (-130, -22), (-86, -28)], '#6b4a3a') + thin(-6, 20, -6, 90, GREY, 5) + thin(10, 20, 10, 90, GREY, 5), 550, 330, 1.4) + thin(300, 480, 300, 500, GREEN, 4))
put(U, 'expl.5', title('A baya weaver shows his nest')
    + rect(60, 80, 12, 500, BROWN, 3) + thin(72, 120, 700, 120, BROWN, 14)
    + path('M380,120 L380,180', 'none', 6, '#9a8a3a') + path('M340,180 Q380,360 480,300 Q500,240 480,180Z', '#d9c45a') + path('M380,300 Q420,380 480,300', 'none', 5, '#9a8a3a')
    + sc(el(0, 0, 34, 20, '#f2c030') + circ(30, -14, 14, '#f2c030') + poly([(42, -14), (62, -10), (42, -6)], '#6b4a3a') + dot(34, -18, 3), 380, 330).replace('<g', '<g') + bird(560, 100, .8, '#a9794a') + lab(400, 520, 'He weaves. She looks inside.'))
U = 'sci.animals.vertebrate-groups.L4'
put(U, 'expl.2', title('A frog hears with eardrums')
    + rect(0, 300, 800, 300, '#7cc4ee', 0) + wl(sine(0, 300, 800, 8, 80), '#fff', 4) + ground(480, '#a98b5a')
    + circ(300, 300, 64, '#6fbf4a') + circ(250, 262, 22, '#6fbf4a') + circ(350, 262, 22, '#6fbf4a') + dot(246, 258, 8) + dot(354, 258, 8) + circ(210, 300, 24, '#9bd36b') + circ(210, 300, 24, 'none') + path('M186,300 a24,24 0 1,0 48,0 a24,24 0 1,0 -48,0', 'none', 4, RED)
    + lab(150, 350, 'eardrum') + sc(el(0, 0, 14, 8, '#222') + el(-10, -10, 14, 6, '#cfe8f5', -30) + el(10, -10, 14, 6, '#cfe8f5', 30), 560, 220) + arrow(530, 220, 420, 270) + lab(560, 190, 'fly'))
put(U, 'expl.8', title('Hidden senses: electric, heat, magnetic')
    + pn(30, 90, 240, 400) + pn(280, 90, 240, 400) + pn(530, 90, 240, 400)
    + fsh(150, 260, 1.2, '#8a9aa8', -1) + ''.join(f'<ellipse cx="150" cy="260" rx="{70 + k * 18}" ry="{36 + k * 10}" fill="none" stroke="#f2c030" stroke-width="3" stroke-dasharray="6 6"/>' for k in range(1, 4)) + lab(150, 460, 'shark: electric')
    + snake(400, 270, 1.0) + circ(400, 190, 40, '#ff8a3a').replace('class="o"', 'opacity=".4" class="o"') + lab(400, 460, 'python: heat')
    + bird(650, 220, 1.0) + ''.join(f'<path d="M{590 + k * 30},330 Q{560 + k * 30},260 {590 + k * 30},160" fill="none" stroke="{BLUE}" stroke-width="3"/>' for k in range(1, 5)) + lab(650, 460, 'bird: magnetic'))
put(U, 'expl.9', title('Feeling water without eyes')
    + rect(40, 90, 330, 420, '#2a3a4a', 14) + sc(el(0, 0, 70, 30, '#e8d9d0') + poly([(66, 0), (100, -24), (100, 24)], '#e8d9d0') + path('M-50,6 L50,6', 'none', 3, '#6b4a3a'), 200, 290) + ''.join(f'<path d="M{110 + k * 22},{230 - k * 6} q20,-20 40,0" fill="none" stroke="#7cc4ee" stroke-width="3"/>' for k in range(3)) + lab(205, 470, 'cave fish: lateral line')
    + rect(430, 90, 330, 420, '#b79a6e', 14) + sc(poly([(0, 0), (-90, 0), (-130, -30), (-90, -22), (60, -28), (100, -10), (110, 10), (90, 20), (0, 20)], '#9aa5b0') + circ(110, -2, 4, INK), 590, 280) + ''.join(f'<path d="M{480 - k * 4},{250 + k * 12} q-30,10 0,20" fill="none" stroke="{INK}" stroke-width="3"/>' for k in range(3)) + lab(595, 470, 'Ganges dolphin: clicks'))
U = 'sci.body.digestion.L4'
put(U, 'expl.5', title('Liver, gall bag and pancreas join the gut')
    + path('M200,150 Q330,100 360,200 Q380,320 260,330 Q190,310 200,230Z', '#f2a0a0') + lab(270, 240, 'stomach')
    + path('M260,330 Q150,380 220,470 Q330,540 460,480 Q580,430 520,350', 'none', 40, '#f4c8a8') + lab(330, 440, 'small intestine')
    + path('M390,160 Q470,90 600,150 Q630,220 520,240 Q430,240 390,160Z', '#8a4a3a') + lab(520, 190, 'liver').replace('s"', 's" fill="#fff"')
    + circ(470, 260, 22, GREEN) + lab(560, 280, 'gall bag') + path('M300,360 Q360,330 460,340', 'none', 22, '#f6d57a') + lab(400, 372, 'pancreas')
    + thin(470, 280, 430, 362, '#9a8a3a', 5))
put(U, 'expl.7', title('Gut bacteria live in the large gut')
    + path('M120,150 L680,150 L680,440 L560,440 L560,260 L240,260 L240,440 L120,440Z', '#f4c8a8') + lab(400, 215, 'large gut')
    + circ(620, 470, 80, '#fff') + ''.join(el(590 + dx, 450 + dy, 18, 7, '#7ab648', ang) for dx, dy, ang in ((0, 0, 20), (30, 12, -30), (14, 36, 70), (-8, 30, -10), (40, -20, 40))) + lab(620, 580, 'bacteria, magnified'))
put(U, 'expl.9', title('The gut has its own nerve net and talks to the brain')
    + path('M80,300 Q400,220 720,300 L720,420 Q400,340 80,420Z', '#f4c8a8') + ''.join(circ(110 + k * 55, 340 + 25 * math.sin(k / 2) , 9, '#9b6fc4') for k in range(12)) + ''.join(thin(110 + k * 55, 340 + 25 * math.sin(k / 2), 110 + (k + 1) * 55, 340 + 25 * math.sin((k + 1) / 2), '#9b6fc4', 3) for k in range(11))
    + lab(400, 460, 'gut wall with a net of nerve cells') + thin(400, 280, 400, 150, '#9b6fc4', 8) + sc(el(0, 0, 80, 56, '#f4b6c6'), 400, 120))
U = 'sci.body.heart-blood-breath.L4'
put(U, 'expl.6', title('Sensors tell the heart and lungs to speed up')
    + fig(150, 280, 1.4, '#e8593b') + lab(150, 520, 'working muscles') + circ(330, 150, 20, YEL) + lab(330, 120, 'neck sensor') + sc(el(0, 0, 50, 36, '#f4b6c6'), 450, 150) + lab(450, 110, 'brain')
    + arrow(210, 280, 310, 170) + arrow(350, 150, 400, 150) + circ(590, 270, 46, RED) + lab(590, 345, 'heart') + el(690, 400, 50, 60, '#f4a6b8') + lab(690, 490, 'lungs') + arrow(470, 190, 560, 245) + arrow(470, 190, 650, 370)
    + sc(circ(0, 0, 30, '#fff') + thin(0, 0, 18, -14, RED, 5), 590, 440) + sc(circ(0, 0, 30, '#fff') + thin(0, 0, 18, -14, RED, 5), 740, 330).replace('740', '740'))
U = 'sci.body.how-babies-grow.L4'
put(U, 'expl.0', title('Same recipe book, different pages')
    + rect(250, 230, 300, 180, '#fff', 8) + thin(400, 230, 400, 410, INK, 4) + ''.join(thin(270, 260 + k * 30, 380, 260 + k * 30, GREY, 3) + thin(420, 260 + k * 30, 530, 260 + k * 30, GREY, 3) for k in range(4))
    + cell(140, 300, 90, 70, '#f1d0b0') + lab(140, 400, 'skin cell') + arrow(230, 300, 255, 310) + sc(el(0, 0, 60, 60, RED) + el(0, 0, 22, 22, '#9a2a1a'), 660, 300) + lab(660, 400, 'red blood cell') + arrow(600, 300, 545, 310)
    + lab(400, 150, 'every cell holds the whole book') + lab(300, 450, 'skin pages open') + lab(500, 480, 'haemoglobin page open'))
def heart_diag(shortcut):
    b = path('M0,-40 Q80,-90 110,-20 Q110,60 0,120 Q-110,60 -110,-20 Q-80,-90 0,-40Z', '#f4a6b8')
    b += thin(0, -40, 0, 100, INK, 4) + thin(-80, 20, 80, 20, INK, 4)
    return b + (rect(-12, -30, 24, 40, '#fff', 6) if shortcut else '') + (arrow(-60, -70, -20, -10) if shortcut else '')
put(U, 'expl.6', title('A baby\'s heart changes at birth') + sc(heart_diag(True), 200, 300, 1.4) + lab(200, 490, 'before birth: shortcut open')
    + sc(heart_diag(False), 600, 300, 1.4) + lab(600, 490, 'after birth: shortcut closed') + el(600, 130, 70, 40, '#bfe3f5') + lab(600, 140, 'lungs') + arrow(600, 180, 600, 215))
U = 'sci.body.immune-system.L4'
put(U, 'expl.6', title('A scout cell shows a piece of germ')
    + rect(30, 400, 200, 130, '#f1d0b0', 10) + path('M110,400 L130,440 L150,400', RED, 4) + cell(110, 360, 34, 28, '#7ab648', False) + dot(110, 330, 6, RED) + lab(130, 570, 'cut: germs get in')
    + path('M200,360 Q400,300 560,240', 'none', 22, '#f6d57a') + sc(cell(0, 0, 18, 15, GREEN, False), 330, 330) + arrow(380, 300, 440, 270)
    + circ(640, 220, 70, '#cfe9f7') + lab(640, 130, 'lymph node') + cell(620, 230, 36, 30, '#f6c744') + dot(590, 220, 4) + sc(cell(0, 0, 30, 24, '#f4b6c6', False), 700, 260) + lab(700, 320, 'T cell'))


# ---------------- body, changes ----------------
U = 'sci.body.inside-a-tooth.L4'
put(U, 'expl.18', title('Five ways to bite and chew')
    + ''.join(pn(20 + k * 154, 100, 146, 300) for k in range(5))
    + sc(rect(-50, 0, 100, 30, '#f4c8c8', 12) + ''.join(poly([(-44 + j * 20, 0), (-34 + j * 20, 0), (-39 + j * 20, 26)], '#fff') for j in range(5)) + rect(-50, 80, 100, 30, '#f4c8c8', 12) + ''.join(poly([(-44 + j * 20, 110), (-34 + j * 20, 110), (-39 + j * 20, 84)], '#fff') for j in range(5)), 93, 190)
    + sc(rect(-14, -30, 28, 90, '#fff', 12, 'transform="rotate(-10)"') + rect(-14, 80, 28, 90, '#fff', 12), 247, 170).replace('rotate(-10)', 'rotate(-10)')
    + sc(rect(-30, 0, 60, 70, '#e8e0d0', 12) + thin(-8, 0, -8, 70, INK, 3) + thin(8, 0, 8, 70, INK, 3) + thin(30, 0, 52, 90, '#fff', 14), 401, 140)
    + sc(rect(-50, 20, 100, 24, '#f4c8c8', 12) + ''.join(rect(-42 + j * 22, 100, 18, 36, '#fff', 4) for j in range(4)), 555, 160)
    + sc(poly([(-40, 40), (40, 40), (0, 110)], '#f6c744') + poly([(-40, 40), (40, 40), (0, 0)], '#f6c744'), 709, 150)
    + ''.join(lab(93 + k * 154, 430, s) for k, s in enumerate(('shark', 'squirrel', 'elephant', 'cow', 'bird'))) + ''.join(lab(93 + k * 154, 460, s) for k, s in enumerate(('rows', 'grow on', 'one molar', 'a pad', 'no teeth'))))
put(U, 'expl.19', title('Shark skin and a shark tooth: the same three layers')
    + el(160, 320, 120, 50, '#9aa5b0') + path('M60,320 Q160,260 260,320', 'none', 4) + circ(580, 220, 70, '#fff') + ''.join(poly([(520 + k * 30, 250), (535 + k * 30, 190), (550 + k * 30, 250)], '#fff') for k in range(3))
    + path('M530,290 L630,290 L600,430 L560,430Z', '#fff') + path('M570,300 L590,300 L585,400 L575,400Z', '#e8593b') + lab(580, 470, 'enamel, dentine, pulp')
    + sc(poly([(-20, 30), (20, 30), (0, -30)], '#f6e8c8') + poly([(-10, 30), (10, 30), (0, -5)], '#d9a05b'), 160, 150, 1.5) + lab(160, 420, 'skin: tiny tooth-shaped scales'))
U = 'sci.body.keeping-balance.L4'
put(U, 'expl.3', title('Insulin lowers sugar, glucagon raises it')
    + path('M80,120 L720,120 L720,500 L80,500Z', '#fbe3d6') + lab(150, 160, 'gut') + ''.join(rect(120 + k * 28, 190, 18, 18, '#fff', 3) for k in range(4)) + lab(180, 240, 'sugar in blood')
    + circ(520, 220, 50, '#f6d57a') + lab(520, 225, 'pancreas') + path('M350,330 Q500,300 700,340 L700,460 Q500,420 350,450Z', '#8a4a3a') + lab(520, 410, 'liver').replace('s"', 's" fill="#fff"')
    + barrow(480, 280, 480, 335, '#2f9a3f', 22) + barrow(570, 335, 570, 280, RED, 22) + lab(400, 270, 'insulin: down') + lab(650, 270, 'glucagon: up'))
put(U, 'expl.5', title('Too much carbon dioxide: the brain says breathe')
    + cell(150, 300, 100, 80, '#bfe3f5') + ''.join(circ(110 + k * 30, 300 + (k % 2) * 20, 12, GREY) for k in range(3)) + lab(150, 420, 'cell makes CO2')
    + vessel(250, 300, 480, 300, 30) + ''.join(circ(300 + k * 50, 300, 10, GREY) for k in range(4)) + circ(520, 170, 36, '#f4b6c6') + lab(520, 120, 'brainstem sensor') + arrow(430, 270, 500, 200) 
    + sc(el(0, 0, 40, 50, SKIN) + path('M10,0 L50,20 L10,30', SKIN), 640, 330) + ''.join(circ(720 + k * 20, 320 - k * 12, 8, GREY) for k in range(3)) + arrow(540, 200, 630, 290) + lab(660, 420, 'breathe out extra CO2'))
put(U, 'expl.11', title('Keeping balance: pore, star, forest')
    + ''.join(pn(20 + k * 260, 100, 240, 400) for k in range(3))
    + el(140, 280, 70, 40, '#7ab648') + el(140, 280, 20, 10, '#fff') + lab(140, 400, 'guard cells') + lab(140, 450, 'a leaf pore')
    + star(400, 270, 60, '#f6c744') + ''.join(arrow(400 + 90 * math.cos(a), 270 + 90 * math.sin(a), 400 + 70 * math.cos(a), 270 + 70 * math.sin(a)) for a in (0, 1.5, 3, 4.5)) + lab(400, 400, 'pull in, push out') + lab(400, 450, 'a star')
    + tree(620, 230, .7) + quad(580, 370, .35, '#d9a05b') + quad(670, 370, .35, '#f4a64a', 1, True) + path('M560,420 Q620,470 680,420', 'none', 4) + lab(660, 480, 'deer and tiger').replace('660', '640'))
U = 'sci.body.kidneys-and-waste.L4'
put(U, 'expl.7', title('Carbon dioxide leaves the blood in the lung')
    + circ(300, 300, 150, '#cfe9f7') + path('M300,300 m-150,0 a150,150 0 1,0 300,0 a150,150 0 1,0 -300,0', 'none', 36, '#e8593b').replace('stroke-width:36', 'stroke-width:36') + lab(300, 305, 'air sac') + ''.join(circ(300 + 70 * math.cos(a), 300 + 70 * math.sin(a), 8, GREY) for a in (0.5, 2, 3.5, 5)) + ''.join(arrow(300 + 130 * math.cos(a), 300 + 130 * math.sin(a), 300 + 100 * math.cos(a), 300 + 100 * math.sin(a)) for a in (0.5, 2, 3.5, 5))
    + lab(300, 500, 'blood vessel around the sac') + lab(600, 270, 'CO2 dots cross') + lab(600, 300, 'from blood into air') + circ(570, 360, 10, GREY) + arrow(570, 380, 570, 420))
put(U, 'expl.8', title('Sweat: salt taken back, water out')
    + rect(60, 90, 400, 130, '#f1d0b0', 8) + rect(60, 220, 400, 280, '#e8a98a', 8) + path('M260,500 Q200,440 260,400 Q320,360 260,320 Q200,280 260,250', 'none', 14, '#f6c744') + circ(260, 510, 30, '#f6c744') + thin(260, 250, 260, 90, '#8ecae6', 12) + arrow(290, 340, 310, 300) + lab(400, 370, 'salt taken back')
    + ''.join(drop(120 + k * 70, 80, .7) for k in range(4)) + ''.join(f'<path d="M{540 + k * 50},210 q15,-25 0,-50 q-15,-25 0,-50" fill="none" stroke="{GREY}" stroke-width="5"/>' for k in range(4)) + lab(640, 260, 'drops become vapour'))
U = 'sci.body.messages-in-the-body.L4'
put(U, 'expl.4', title('A gland puts hormones into the blood')
    + circ(160, 280, 70, '#f6d57a') + lab(160, 290, 'gland') + vessel(20, 280, 300, 280, 24) + ''.join(dot(200 + k * 26, 280, 6, '#fff') for k in range(4)) + vessel(300, 280, 560, 400, 24) + ''.join(dot(330 + k * 40, 296 + k * 18, 6, '#fff') for k in range(5))
    + path('M640,330 Q700,300 730,370 Q710,440 650,430 Q620,380 640,330Z', '#8a4a3a') + lab(680, 480, 'kidney') + lab(160, 400, 'dots leave the gland') + lab(520, 470, 'same dots arrive far away'))
put(U, 'expl.9', title('Chemical messages are very old')
    + ''.join(pn(20 + k * 192, 120, 182, 330) for k in range(4))
    + ''.join(circ(60 + dx, 200 + dy, 16, '#9bd36b') + dot(60 + dx + 40, 200 + dy + 20, 3, '#f2a516') for dx, dy in ((0, 0), (60, 20), (20, 80), (80, 90)))
    + el(305, 280, 60, 70, '#e8d27a') + ''.join(circ(285 + (k % 3) * 20, 250 + (k // 3) * 24, 6, '#b79a4a') for k in range(6))
    + path('M460,200 Q500,150 540,200 L550,290 Q500,310 450,290Z', '#f4b6c6') + ''.join(wl(sine(465, 220 + k * 20, 70, 4, 30), '#9b6fc4', 3) for k in range(3))
    + fsh(690, 250, .8, '#c9ced8') + sc(el(0, 0, 18, 12, '#f4b6c6'), 680, 215) + thin(700, 250, 640, 250, '#9b6fc4', 4)
    + ''.join(lab(111 + k * 192, 420, s) for k, s in enumerate(('bacteria', 'sponge', 'jellyfish', 'fish'))))
U = 'sci.body.organs-inside.L4'
put(U, 'expl.1', title('The heart beats from its own pacemaker')
    + el(400, 400, 300, 80, '#bfe3f5') + wl(sine(120, 340, 560, 5, 80), '#fff', 4) + path('M400,150 Q500,110 520,220 Q520,330 400,400 Q280,330 280,220 Q300,110 400,150Z', '#e8593b') + circ(400, 190, 26, '#fff7a8')
    + ''.join(f'<circle cx="400" cy="190" r="{50 + k * 28}" fill="none" stroke="#f6c744" stroke-width="4" opacity="{1 - k * .3}"/>' for k in range(3)) + lab(400, 500, 'ripples spread from the top patch') + lab(650, 380, 'salty water'))
put(U, 'expl.7', title('Two paths drive the breathing muscles')
    + rect(250, 100, 300, 130, '#f4b6c6', 40) + lab(400, 170, 'top of brain') + rect(340, 230, 120, 160, '#ffb347', 20) + circ(400, 300, 28, YEL) + lab(400, 306, 'rhythm') .replace('s"', 's"') + lab(400, 420, 'brainstem')
    + thin(400, 390, 400, 460, '#9b6fc4', 8) + sc(path('M-100,0 Q0,60 100,0 L100,40 Q0,100 -100,40Z', '#f2a0a0'), 400, 480).replace('<g', '<g') + lab(400, 560, 'breathing muscles')
    + path('M300,200 Q130,260 220,480', 'none', 6, '#9b6fc4') + arrow(215, 470, 290, 495) + lab(110, 330, 'from the top'))
U = 'sci.body.skeleton.L4'
put(U, 'expl.11', title('An early jawless fish and a sea scorpion')
    + rect(0, 0, 800, 600, '#4a8fb8', 0) + ground(500, '#c9b17a') + sc(path('M-80,0 Q-20,-50 50,-30 L60,30 Q-20,40 -80,20Z', '#b9a88a') + poly([(50, -10), (130, -30), (130, 40), (50, 20)], '#d9a05b') + dot(-50, -8, 5) + path('M-60,-30 Q0,-60 40,-30', 'none', 4), 220, 380, 1.4)
    + sc(el(0, 0, 90, 30, '#6a4a3a') + poly([(-90, 0), (-140, -20), (-140, 20)], '#6a4a3a') + ''.join(thin(40 - k * 18, 20, 60 - k * 22, 60, '#6a4a3a', 6) for k in range(4)) + path('M80,-10 L120,-30 L130,-20', 'none', 6, '#6a4a3a') + path('M80,10 L120,30 L130,20', 'none', 6, '#6a4a3a'), 600, 250, 1.1) + lab(220, 560, 'jawless fish: head shield') + lab(600, 340, 'sea scorpion'), '#8fcbe8')
U = 'sci.changes.fire.L4'
put(U, 'expl.9', title('A flame in space is round and blue')
    + pn(30, 100, 350, 390) + pn(420, 100, 350, 390) + circ(205, 300, 44, '#7cc4ee') + circ(205, 300, 28, '#bfe3f5') + sc(fig(0, 0, .8, '#dddddd'), 120, 330) + lab(205, 450, 'space station: round flame')
    + rect(560, 380, 70, 80, '#fff1c9', 6) + path('M595,380 Q570,320 595,270 Q620,320 595,380Z', '#f6a43a') + path('M595,380 Q585,340 595,320 Q605,340 595,380Z', '#fff7a8') + lab(595, 520, 'Earth: teardrop flame') + lab(595, 160, 'hot air rises').replace('s"', 's"'))
put(U, 'expl.10', title('Inside a flame: a few charged particles')
    + path('M250,500 Q130,360 250,230 Q320,150 250,60 Q420,160 380,300 Q440,360 360,500Z', '#f6a43a') + path('M280,500 Q220,400 290,330 Q310,380 340,400 Q350,450 320,500Z', '#fff7a8')
    + circ(580, 300, 150, '#fff') + ''.join(circ(480 + (k * 53) % 190, 220 + (k * 37) % 170, 11, GREY) for k in range(14)) + ''.join(circ(500 + k * 55, 260 + k * 40, 11, RED) + T(500 + k * 55, 270 + k * 40, '+', 's') for k in range(3)) + lab(580, 500, 'few charged, many ordinary'))
U = 'sci.changes.kitchen-science.L4'
put(U, 'expl.5', title('Three ways food rises')
    + ''.join(pn(20 + k * 260, 100, 240, 370) for k in range(3))
    + el(140, 250, 80, 50, '#d9a05b') + circ(120, 380, 30, '#fff') + ''.join(el(105 + k * 20, 380 + (k % 2) * 10, 8, 5, '#e8d27a') for k in range(3)) + lab(140, 440, 'pav: yeast')
    + rect(340, 220, 120, 70, '#f6e27a', 6) + el(400, 340, 50, 18, '#fff') + lab(400, 440, 'dhokla: powder')
    + el(660, 260, 70, 50, '#d9a05b') + ''.join(f'<path d="M{630 + k * 30},200 q12,-22 0,-44" fill="none" stroke="{GREY}" stroke-width="4"/>' for k in range(3)) + lab(660, 440, 'puri: steam'))
put(U, 'expl.9', title('An onion defends itself with bitterness')
    + ground(380, '#a9794a') + el(300, 380, 90, 70, '#e8d0a0') + thin(300, 310, 300, 120, GREEN, 18) + thin(270, 310, 250, 150, GREEN, 14) + path('M360,370 q30,-10 40,10 q-20,10 -40,-10', '#8a5a3a') + lab(380, 440, 'bite mark')
    + sc(el(0, 0, 18, 12, '#3a3f5c') + thin(-12, -4, -26, -16, INK, 3), 520, 340).replace('<g', '<g') + arrow(500, 340, 430, 360) + lab(560, 280, 'beetle turns away'))
U = 'sci.changes.reversible-and-irreversible.L4'
put(U, 'expl.8', title('Cooking cannot be undone')
    + ''.join(pn(30 + s * 380, 110, 360, 300) for s in (0, 1))
    + el(120, 300, 50, 30, '#e8e0d0') + lab(120, 360, 'raw rice') + el(240, 300, 40, 26, '#8a3a2a') + lab(240, 395, 'rajma') .replace('395', '395') + el(330, 250, 26, 34, '#fff')
    + el(500, 300, 50, 30, '#fff') + ''.join(circ(480 + k * 20, 292 + (k % 2) * 12, 5, '#f6e8c8') for k in range(3)) + lab(500, 360, 'cooked rice') + el(620, 300, 50, 26, '#c9602a') + lab(620, 395, 'rajma curry').replace('s"', 's"') + el(710, 250, 28, 36, '#fff') + circ(710, 255, 12, YEL) + arrow(370, 260, 410, 260))
put(U, 'expl.10', title('Boiling an egg: not undone; the other can be')
    + pn(40, 110, 340, 380) + el(210, 280, 70, 90, '#fff') + circ(210, 285, 34, YEL) + thin(140, 280, 280, 280, INK, 4) + lab(210, 440, 'boiled egg, cut: stays set')
    + pn(420, 110, 340, 380) + rect(570, 150, 12, 280, GREY, 3) + rect(520, 430, 110, 16, GREY, 4) + path('M530,220 L620,220 L620,300 L530,300Z', '#cfe9f7') + path('M520,200 A20,20 0 0 1 560,200', 'none', 4) + lab(590, 470, 'spinning glass tube'))



# ---------------- chemistry ----------------
U = 'sci.chemistry.acids-and-bases.L4'
STOMACH = 'M120,150 Q400,60 640,170 Q720,320 560,440 Q360,520 200,430 Q80,320 120,150Z'
put(U, 'expl.4', title('The stomach: acid, pumps and pepsin')
    + path(STOMACH, '#f2a0a0') + path('M165,185 Q400,115 600,195 Q660,320 540,395 Q360,465 225,395 Q135,310 165,185Z', '#fbe3d6')
    + ''.join(rect(125 + dx, 160 + dy, 26, 20, YEL, 5) for dx, dy in ((0, 0), (40, 80), (100, 150), (200, 205)))
    + ''.join(circ(270 + k * 45, 290 + (k % 2) * 45, 9, RED) + T(270 + k * 45, 296 + (k % 2) * 45, '+', 's') for k in range(5))
    + el(70, 80, 56, 26, '#fff') + lab(70, 130, 'dal, rice') + path('M430,310 q25,-40 50,0 q25,40 50,0', 'none', 6, PUR) + lab(480, 360, 'pepsin cuts protein') + lab(400, 560, 'pumps push acid ions in'))
put(U, 'expl.6', title('A little acid creeps up: heartburn')
    + rect(360, 70, 60, 170, '#f4c8a8', 8) + path('M300,230 Q300,250 280,290 Q250,420 340,480 Q480,540 560,440 Q620,350 540,260 Q480,210 420,230Z', '#f2a0a0') + rect(358, 212, 66, 22, RED, 6)
    + ''.join(drop(392 + k * 6, 300 - k * 28, .55, '#d9e84a') for k in range(3)) + el(440, 440, 40, 18, '#fff') + lab(440, 420, 'tablet') + lab(250, 140, 'food pipe') + lab(250, 215, 'top door') + lab(440, 540, 'stomach acid'))
put(U, 'expl.7', title('How acidic is each place?')
    + ''.join(rect(120, y, 560, 64, c, 12) + circ(170, y + 32, 18, c) + T(400, y + 42, s, 't') for y, c, s in ((90, '#ffe8a0', 'mouth: about 7'), (170, '#ff9b8a', 'stomach: about 2'), (250, '#cfe9f7', 'small gut: 7 to 8'), (330, '#bfd8ff', 'blood: about 7.4'), (410, '#f6d57a', 'skin: about 5')))
    + lab(400, 540, 'lower number = more acid'))
put(U, 'expl.8', title('A spiral bacterium wears an ammonia bubble')
    + path('M0,330 Q400,250 800,330 L800,560 L0,560Z', '#f6d57a') + path('M0,100 L800,100 L800,250 Q400,170 0,250Z', '#f2a0a0') + lab(400, 170, 'acid, kept outside') + lab(400, 590, 'mucus layer')
    + circ(400, 390, 90, '#e8f6d8') + path('M330,400 q18,-44 36,0 q18,44 36,0 q18,-44 36,0 q18,44 36,0', 'none', 12, '#3b7a2c') + lab(400, 520, 'ammonia bubble'))
put(U, 'expl.10', title('A cell makes energy: a tiny water wheel')
    + path('M80,150 L720,150 L720,450 L80,450Z', '#e8f6f5') + rect(380, 150, 40, 300, '#c9a06a', 6) + ''.join(circ(150 + (k % 4) * 45, 220 + (k // 4) * 55, 10, RED) for k in range(8)) + lab(220, 400, 'many dots on one side')
    + sc(circ(0, 0, 40, '#bfe3f5') + ''.join(thin(0, 0, 40 * math.cos(a), 40 * math.sin(a), INK, 5) for a in (0, 1.05, 2.1, 3.15, 4.2, 5.25)), 400, 300) + arrow(340, 300, 360, 300) + circ(560, 300, 10, RED) + circ(600, 320, 10, RED) + lab(560, 380, 'fewer dots here') + lab(400, 520, 'dots pour through, the wheel turns'))
put(U, 'expl.11', title('Soil acidity changes colour and dye')
    + path('M0,420 Q200,300 400,380 Q600,300 800,400 L800,600 L0,600Z', '#7ab648') + rect(130, 330, 24, 200, '#e8e0d0', 4) + ''.join(thin(130, 360 + k * 40, 154, 360 + k * 40, INK, 3) for k in range(4)) + lab(140, 560, 'pH ruler in soil')
    + ''.join(circ(330 + dx, 330 + dy, 24, c) for dx, dy, c in ((0, 0, '#4a7fd9'), (30, -20, '#4a7fd9'), (-26, -16, '#4a7fd9'))) + lab(350, 400, 'blue hydrangea') + ''.join(circ(510 + dx, 330 + dy, 24, '#f4a6b8') for dx, dy in ((0, 0), (30, -20), (-26, -16))) + lab(520, 400, 'pink hydrangea')
    + rect(640, 400, 100, 120, '#2f3f8a', 14) + el(690, 400, 50, 14, '#4a5fb0') + rect(750, 470, 30, 50, '#fff', 6) + lab(690, 560, 'indigo vat, lime bag'), '#bfe3f5')
U = 'sci.chemistry.bonds.L4'
put(U, 'expl.3', title('Shared electrons in water; chains in wax')
    + circ(190, 250, 70, RED) + circ(100, 340, 38, '#fff') + circ(280, 340, 38, '#fff') + dot(125, 305, 5) + dot(142, 296, 5) + dot(255, 305, 5) + dot(238, 296, 5) + lab(190, 420, 'water: O and 2 H share') + lab(190, 450, 'two dots at each overlap')
    + rect(430, 90, 80, 150, '#fff1c9', 10) + path('M470,90 Q460,60 470,40', 'none', 5, ORG) + circ(640, 330, 130, '#fff') + ''.join(wl(sine(540, 260 + k * 36, 200, 8, 50, k), '#a9794a', 5) for k in range(4)) + lab(620, 490, 'candle wax chains'))
put(U, 'expl.9', title('Jupiter: gas outside, metal sea inside')
    + circ(400, 300, 190, '#e8b27a') + circ(400, 300, 130, '#c9c9d9') + ''.join(circ(340 + (k * 37) % 130, 250 + (k * 53) % 110, 5, '#8f8fa8') for k in range(30)) + lab(400, 300, 'metal sea') .replace('s"', 's"') + lab(400, 150, 'thin gas layer')
    + circ(170, 120, 18, '#9bd36b') + circ(200, 120, 18, '#9bd36b') + lab(170, 170, 'H2 molecules') + lab(600, 540, 'pool of shared electrons'), '#dbe7f4')
put(U, 'expl.10', title('Drawing and photo of a molecule')
    + pn(40, 100, 340, 380) + pn(420, 100, 340, 380) + ''.join(circ(*c, 30, f) for c, f in (((150, 250), '#555'), ((260, 250), '#555'), ((205, 340), '#555'))) + ''.join(thin(*a, INK, 8) for a in ((150, 250, 260, 250), (150, 250, 205, 340), (260, 250, 205, 340))) + lab(210, 440, 'chemist drawing')
    + ''.join(f'<circle cx="{x}" cy="{y}" r="44" fill="#b8b8c8" opacity=".7"/>' for x, y in ((540, 250), (660, 250), (600, 350))) + ''.join(thin(*a, '#999', 5) for a in ((540, 250, 660, 250), (540, 250, 600, 350), (660, 250, 600, 350))) + lab(590, 440, 'microscope picture'))





U = 'sci.chemistry.carbon-chemistry.L4'
put(U, 'expl.4', title('Fuels: longer carbon chains, thicker fuel')
    + ''.join(pn(20 + k * 154, 100, 146, 260) for k in range(5))
    + path('M93,300 Q60,250 93,190 Q126,250 93,300Z', '#4aa3df') + rect(215, 210, 70, 110, '#8f8f98', 14) + rect(340, 200, 80, 120, RED, 8) + thin(420, 240, 450, 270, INK, 5)
    + rect(500, 240, 100, 70, ORG, 6) + circ(520, 320, 16, DK) + circ(580, 320, 16, DK) + rect(675, 220, 40, 90, '#fff1c9', 6) + path('M695,220 Q684,200 695,180 Q706,200 695,220Z', '#f6a43a')
    + ''.join(''.join(circ(48 + k * 154 + j * 20, 140, 6, INK) for j in range(k + 1)) for k in range(5)) + ''.join(lab(93 + k * 154, 410, s) for k, s in enumerate(('gas flame', 'LPG', 'petrol', 'diesel', 'candle'))) + arrow(60, 480, 740, 480) + lab(400, 520, 'along the row: longer carbon chains'))
put(U, 'expl.8', title('A dying red star seeds a new planet with carbon')
    + circ(190, 300, 100, '#e8593b') + circ(190, 300, 140, '#f2a0a0').replace('class="o"', 'opacity=".4" class="o"') + ''.join(circ(340 + k * 55, 300 + 40 * math.sin(k * 1.7), 9, DK) for k in range(5)) + arrow(330, 340, 560, 340) + circ(660, 330, 70, '#4aa3df') + circ(640, 310, 20, '#9bd36b') + lab(190, 480, 'red star sheds gas shells') + lab(660, 450, 'new planet'), '#2a2f55')
put(U, 'expl.9', title('Life on other worlds: chains or crystals?')
    + rect(0, 0, 800, 600, '#4a3a6a', 0) + stars(30).replace('#fff6e0', '#fff') + ground(470, '#6a4a7a') + sc(el(0, 0, 70, 50, '#9bd36b') + ''.join(wl([(-40 + k * 20, -20), (-30 + k * 20, 0), (-40 + k * 20, 20)], DK, 4) for k in range(4)) + thin(-30, 50, -30, 90, '#9bd36b', 10) + thin(30, 50, 30, 90, '#9bd36b', 10), 200, 360)
    + sc(poly([(-60, 40), (-30, -50), (30, -50), (60, 40)], '#cfd6e0') + ''.join(poly(p, '#e8eef5') for p in (((-20, -50), (0, -90), (20, -50)),)) + thin(-20, 40, -20, 90, '#cfd6e0', 10) + thin(20, 40, 20, 90, '#cfd6e0', 10), 600, 360) + qm(400, 340, 110) + lab(200, 520, 'black chains inside') + lab(600, 520, 'grey crystals inside'), '#6a5a9a')
U = 'sci.chemistry.chemistry-in-industry.L4'
put(U, 'expl.5', title('Medicines from a tree, a mould and a plant')
    + rect(40, 110, 160, 90, BROWN, 8) + lab(120, 230, 'tree bark') + el(120, 340, 70, 40, '#5fa8a0') + lab(120, 410, 'blue-green mould') + plant(120, 450, .9) + lab(120, 570, 'wormwood')
    + arrow(220, 160, 520, 300) + arrow(220, 340, 520, 330) + arrow(220, 480, 520, 360) + rect(540, 290, 220, 70, '#fff', 8) + ''.join(el(580 + k * 50, 325, 18, 12, k % 2 and '#f4a6b8' or '#cfe9f7') for k in range(4)) + lab(650, 400, 'tablets'))
put(U, 'expl.8', title('Paint dries, oil paint hardens, wax sets')
    + ''.join(pn(20 + k * 260, 100, 240, 380) for k in range(3))
    + rect(50, 260, 180, 200, '#f6d57a', 4) + ''.join(f'<path d="M{80 + k * 50},250 q12,-30 0,-60" fill="none" stroke="{GREY}" stroke-width="4"/>' for k in range(4)) + lab(140, 520, 'water leaves as vapour')
    + rect(320, 300, 180, 100, '#d9b45a', 4) + ''.join(circ(350 + k * 50, 270 - (k % 2) * 30, 10, RED) + circ(364 + k * 50, 270 - (k % 2) * 30, 10, RED) for k in range(3)) + lab(400, 520, 'oxygen joins the oil')
    + rect(590, 300, 40, 140, RED, 6) + path('M600,300 Q610,250 620,300', RED, 4) + sc(rect(-40, 0, 80, 40, BROWN, 8) + circ(-20, 50, 14, DK) + circ(20, 50, 14, DK), 670, 380) + lab(660, 520, 'melted wax cools'))
U = 'sci.chemistry.chemistry-of-earth-and-space.L4'
put(U, 'expl.1', title('Dust shows the beam; a cold tumbler mists')
    + poly([(0, 100), (500, 220), (500, 360), (0, 220)], '#fff7a8') + ''.join(circ(100 + (k * 71) % 380, 160 + (k * 43) % 120 + k, 4, '#fff') for k in range(20)) + sun(60, 100, 36) + lab(260, 420, 'dust glows in the sunbeam')
    + rect(600, 360, 90, 130, '#c9ced8', 12) + ''.join(drop(618 + k * 22, 400 + (k % 2) * 40, .35) for k in range(3)) + rect(570, 490, 150, 16, BROWN, 4) + lab(645, 540, 'cold tumbler: drops'))
put(U, 'expl.5', title('Rain with a little acid breaks rock into grains')
    + drop(250, 140, 2.0) + ''.join(circ(190 + (k * 41) % 120, 120 + (k * 29) % 60, 5, GREY) for k in range(6)) + lab(250, 220, 'air gases dissolve') + arrow(250, 250, 250, 340)
    + path('M60,520 L90,400 L200,360 L320,390 L420,520Z', '#8f8f98') + ''.join(circ(120 + k * 30, 540, 6, '#8f8f98') for k in range(10)) + lab(240, 580, 'crumbling rock, grains fall') + sun(640, 130, 40))
put(U, 'expl.7', title('Limestone lake and granite lake')
    + pn(30, 100, 350, 400) + pn(420, 100, 350, 400) + rect(50, 280, 310, 200, '#7cc4ee', 8) + rect(50, 400, 310, 80, '#efe6d0', 8) + fsh(150, 340, .5) + fsh(250, 370, .5, '#f4c15d') + plant(310, 400, .6) + lab(205, 520, 'limestone: life-rich')
    + rect(440, 280, 310, 200, '#a8dcf0', 8) + rect(440, 400, 310, 80, '#8f8f98', 8) + lab(595, 520, 'granite: clear, empty')
    + ''.join(drop(120 + k * 80, 170, .6) for k in range(4)) + ''.join(drop(510 + k * 80, 170, .6) for k in range(4)))
put(U, 'expl.8', title('A scrubber catches sulphur from chimney smoke')
    + rect(60, 150, 90, 330, '#8f8f98', 6) + ''.join(wl(sine(80, 130 - k * 30, 50, 8, 30), GREY, 6) for k in range(2)) + rect(300, 200, 220, 280, '#e8eef5', 10) + ''.join(circ(340 + (k * 37) % 150, 250 + (k * 53) % 200, 6, '#fff') for k in range(14)) + arrow(150, 400, 300, 400) + lab(410, 180, 'scrubber: powder sprayed') + sc(rect(-50, 0, 100, 40, '#c9a06a', 6) + circ(-24, 46, 14, DK) + circ(24, 46, 14, DK), 650, 420) + ''.join(rect(610, 380 - k * 14, 80, 10, '#fff', 2) for k in range(3)) + arrow(530, 440, 580, 440) + lab(650, 530, 'white boards'))
put(U, 'expl.9', title('The sea takes in carbon dioxide')
    + rect(0, 250, 800, 350, '#7cc4ee', 0) + wl(sine(0, 250, 800, 8, 90), '#fff', 4) + ''.join(circ(150 + k * 130, 120, 14, GREY) + arrow(150 + k * 130, 150, 150 + k * 130, 240) for k in range(5)) + lab(400, 80, 'CO2 from the air') + ground(520, '#c9b17a') + ''.join(circ(150 + k * 90, 490, 26, ['#f4a6b8', '#f6a43a', '#e8593b'][k % 3]) for k in range(7)) + lab(400, 580, 'coral reef'), '#e8f4fb')
U = 'sci.chemistry.electrochemistry.L4'
put(U, 'expl.11', title('A vent chimney on the sea floor')
    + ground(480, '#3a3a4a') + rect(330, 180, 140, 300, '#d9d2c0', 10) + ''.join(f'<path d="M{380 + k * 20},170 q12,-30 0,-60" fill="none" stroke="#ff9b4a" stroke-width="5"/>' for k in range(3)) + circ(640, 250, 100, '#fff') + rect(600, 200, 30, 100, '#d9d2c0', 4) + ''.join(T(580, 230 + k * 30, '+', 't') for k in range(3)) + lab(640, 380, 'thin mineral wall') + lab(400, 560, 'warm water rises'), '#2c4a6a')
U = 'sci.chemistry.names-and-formulas.L4'
put(U, 'expl.7', title('Cold plate: drops on one, dry on the other')
    + ''.join(pn(40 + k * 380, 100, 340, 400) for k in range(2))
    + rect(80, 260, 260, 18, '#c9ced8', 4) + ''.join(drop(110 + k * 50, 300, .3) for k in range(5)) + rect(90, 400, 240, 40, '#8f8f98', 6) + path('M120,400 q15,-40 30,0', ORG, 4) + lab(210, 480, 'cold plate: drops')
    + rect(460, 220, 260, 18, '#c9ced8', 4) + rect(470, 400, 240, 40, '#8f8f98', 6) + path('M500,400 q15,-40 30,0', ORG, 4) + lab(590, 480, 'warm plate: dry'))
U = 'sci.chemistry.polymers.L4'
put(U, 'expl.6', title('A cooker handle: a net of tied chains')
    + rect(60, 240, 300, 60, DK, 28) + circ(60, 270, 40, '#8f8f98') + circ(560, 300, 160, '#fff') + ''.join(thin(430 + k * 40, 180, 430 + k * 40, 420, DK, 4) for k in range(7)) + ''.join(thin(430, 180 + k * 40, 690, 180 + k * 40, DK, 4) for k in range(7)) + ''.join(circ(430 + a * 40, 180 + b * 40, 6, RED) for a in range(7) for b in range(7) if (a + b) % 2 == 0) + qm(210, 440, 90) + lab(560, 510, 'chains tied to each other'))
U = 'sci.chemistry.reaction-energy.L4'
put(U, 'expl.15', title('Hand warmer pouch and kulfi on ice and salt')
    + pn(30, 100, 350, 400) + pn(420, 100, 350, 400) + rect(80, 190, 250, 160, '#cfe9f7', 40) + ''.join(poly([(130 + k * 40, 350), (150 + k * 40, 280), (170 + k * 40, 350)], '#fff') for k in range(5)) + circ(205, 250, 16, '#c9ced8') + lab(205, 420, 'pouch: crystals spread')
    + rect(480, 300, 250, 120, '#7cc4ee', 10) + ''.join(rect(510 + k * 60, 240, 34, 70, '#fff1c9', 6) for k in range(4)) + ''.join(rect(500 + k * 40, 330 + (k % 2) * 30, 24, 24, '#fff', 4) for k in range(6)) + ''.join(circ(500 + k * 60, 205, 5, '#fff') for k in range(4)) + lab(590, 470, 'ice + salt: very cold'))




# ---------------- classification, community ----------------
U = 'sci.classification.keys-and-kingdoms.L4'
put(U, 'expl.12', title('A physician speaks, a clerk writes, an artist draws')
    + rect(0, 80, 800, 40, '#a9794a', 0) + poly([(60, 150), (400, 80), (740, 150)], '#c9602a') + ground(500, '#c9b17a')
    + fig(150, 280, 1.5, '#fff') + plant(260, 330, 1.1) + fig(400, 330, 1.2, '#e8593b') + rect(450, 400, 120, 20, BROWN, 4) + rect(480, 380, 60, 16, '#fff', 2) + fig(640, 330, 1.2, '#4aa3df') + rect(580, 410, 120, 80, '#fff', 6) + path('M620,430 q20,-30 40,0 q-20,20 -40,0', GREEN, 3)
    + lab(150, 560, 'physician speaks') + lab(420, 560, 'clerk writes') + lab(640, 560, 'artist draws'))
put(U, 'expl.13', title('One plant, three names at once')
    + fig(150, 250, 1.6, '#e8593b') + ''.join(plant(140 + k * 40, 460, .7) for k in range(3)) + circ(480, 200, 130, '#fff') + ''.join(label_box(380, 120 + k * 52, 200, s) for k, s in enumerate(('local name', 'trade name', 'science name')))
    + lab(400, 560, 'three names, one plant'))
put(U, 'expl.17', title('Keys are branching choices')
    + ''.join(pn(20 + k * 260, 100, 240, 400) for k in range(3)) + ''.join(T(140 + k * 260, 150, s, 't') for k, s in enumerate(('nurse', 'phone repair', 'computer')))
    + ''.join(label_box(70 + k * 260, 180, 140, q) + thin(140 + k * 260, 220, 90 + k * 260, 270, INK, 3) + thin(140 + k * 260, 220, 190 + k * 260, 270, INK, 3) + label_box(35 + k * 260, 270, 90, 'yes') + label_box(155 + k * 260, 270, 90, 'no') + thin(80 + k * 260, 310, 80 + k * 260, 350, INK, 3) + label_box(35 + k * 260, 350, 100, 'act') for k, q in enumerate(('fever?', 'dead?', 'on?'))))
U = 'sci.classification.sorting-living-things.L4'
put(U, 'expl.0', title('A rule on a card lets some in, keeps some out')
    + rect(330, 120, 140, 200, '#fff', 12) + T(400, 190, 'has', 's') + T(400, 220, 'feathers', 's') + sc(el(0, 0, 36, 58, DK) + el(0, 12, 22, 42, '#fff') + circ(0, -62, 20, DK) + poly([(14, -62), (36, -56), (14, -50)], ORG), 130, 380) + sc(el(0, 0, 50, 40, '#3a3f5c') + thin(-30, -16, -70, 6, '#3a3f5c', 14) + circ(40, -34, 16, '#3a3f5c'), 130, 200)
    + arrow(200, 370, 320, 300) + tick(600, 380) + lab(600, 440, 'feathers: in') + cross(600, 200) + lab(600, 250, 'no feathers: out')
    + sc(el(0, 0, 40, 22, '#6a4a3a') + path('M-20,0 L-80,-30 L-60,20Z', '#6a4a3a') + path('M20,0 L80,-30 L60,20Z', '#6a4a3a'), 120, 160) + lab(130, 470, 'penguin') + lab(130, 280, 'bat'))
put(U, 'expl.2', title('Five groups, two clue words each')
    + ''.join(pn(20 + k * 154, 100, 146, 340) for k in range(5))
    + fsh(93, 220, .8) + frog(247, 230, .7) + snake(401, 230, .5) + bird(555, 230, .7, '#5a8a3a') + quad(709, 240, .6, '#d9a05b')
    + ''.join(lab(93 + k * 154, 360 + 0, s) for k, s in enumerate(('gills', 'moist skin', 'dry scales', 'feathers', 'hair'))) + ''.join(lab(93 + k * 154, 400, s) for k, s in enumerate(('fins', 'water, land', 'tough skin', 'wings', 'milk'))))
put(U, 'expl.3', title('Which group? Look at the clues, not the place')
    + qm(400, 330, 110) + ''.join(sc({0: fsh(0, 0, .7), 1: frog(0, 0, .6), 2: quad(0, 0, .5, '#c9b17a'), 3: snake(0, 0, .4), 4: bird(0, 0, .6, DK), 5: fsh(0, 0, .6, '#e8d27a'), 6: quad(0, 0, .5, '#9aa5b0'), 7: snake(0, 0, .4, '#c9602a')}[k], 400 + 230 * math.cos(k * math.pi / 4), 300 + 200 * math.sin(k * math.pi / 4)) for k in range(8)))
U = 'sci.community.community-and-helpers.L4'
put(U, 'expl.3', title('Helping each other: bees, elephants, bats')
    + ''.join(pn(20 + k * 260, 100, 240, 380) for k in range(3))
    + ''.join(sc(poly([(0, -20), (17, -10), (17, 10), (0, 20), (-17, 10), (-17, -10)], '#f2b01e'), 70 + (k % 3) * 55, 190 + (k // 3) * 60) for k in range(9)) + sc(el(0, 0, 16, 10, '#f2c030') + el(-8, -8, 10, 6, '#cfe9f7'), 140, 380) + lab(140, 450, 'bees: shared jobs')
    + sc(el(0, 0, 70, 50, '#9a9aa8') + circ(70, -20, 26, '#9a9aa8') + thin(90, -10, 100, 60, '#9a9aa8', 14) + rect(-50, 30, 18, 50, '#9a9aa8', 6) + rect(30, 30, 18, 50, '#9a9aa8', 6), 380, 290, .9) + sc(el(0, 0, 38, 26, '#b6b6c4') + rect(-20, 20, 10, 28, '#b6b6c4', 4) + rect(14, 20, 10, 28, '#b6b6c4', 4), 330, 340, .5) + lab(400, 450, 'old elephant leads')
    + rect(560, 130, 200, 16, BROWN, 4) + sc(el(0, 0, 14, 26, '#6a4a3a'), 640, 180) + sc(el(0, 0, 14, 26, '#6a4a3a'), 680, 180) + lab(660, 450, 'bats roost close'))
U = 'sci.community.festivals.L4'
put(U, 'expl.10', title('Nature keeps its own calendar')
    + ''.join(pn(20 + k * 192, 100, 182, 340) for k in range(4))
    + thin(111, 130, 111, 330, '#6a4a3a', 8) + ''.join(thin(80 + k * 22, 140, 80 + k * 22, 140 + 80 + (k % 2) * 40, YEL, 8) for k in range(3)) + lab(111, 400, 'konna: yellow')
    + thin(303, 130, 303, 330, '#6a4a3a', 8) + ''.join(circ(270 + k * 20, 220 + (k % 2) * 40, 12, '#fffdf5') for k in range(4)) + lab(303, 400, 'sal in flower')
    + circ(495, 170, 30, '#f6e27a') + el(495, 330, 70, 30, '#7cc4ee') + ''.join(circ(470 + k * 20, 330 - k * 12, 6, '#f4a6b8') for k in range(4)) + lab(495, 400, 'coral eggs')
    + thin(600, 250, 760, 250, INK, 4) + ''.join(sc(el(0, 0, 14, 8, '#8a8a98') + circ(10, -6, 5, '#8a8a98'), 625 + k * 30, 238) for k in range(5)) + lab(687, 400, 'falcons on a wire'))
put(U, 'expl.11', title('Cherry blossom dates over centuries')
    + rect(60, 150, 680, 330, '#fff', 12) + thin(100, 440, 700, 440, INK, 4) + thin(100, 440, 100, 170, INK, 4) + ''.join(circ(110 + k * 8.5, 280 + 14 * math.sin(k * 1.9), 4, '#d96a8a') for k in range(60) if k < 52) + ''.join(circ(110 + k * 8.5, 280 + (k - 52) * 7 + 14 * math.sin(k * 1.9), 4, '#d96a8a') for k in range(52, 70)) + lab(400, 520, '1,200 years: level, then earlier at the right end') + path('M600,100 q40,-40 90,-10', 'none', 8, BROWN) + ''.join(circ(620 + k * 20, 90 - (k % 2) * 14, 9, '#f4a6b8') for k in range(4)))
put(U, 'expl.13', title('Grain shared out: a neighbourhood store')
    + pn(30, 110, 300, 380) + rect(100, 200, 160, 140, '#e8d27a', 10) + el(180, 200, 80, 20, '#f6e27a') + sc(el(0, 0, 24, 14, '#8a7a6a') + thin(-22, 0, -50, 12, '#8a7a6a', 3), 280, 380) + lab(180, 440, 'one full bin: rats, risk')
    + ''.join(sc(rect(-20, -20, 40, 40, '#a9794a', 10) + circ(0, -20, 14, '#e8d27a'), 460 + k * 100, 200) for k in range(3)) + ''.join(thin(460 + a * 100, 250, 460 + b * 100, 250, INK, 3) for a, b in ((0, 1), (1, 2), (0, 2))) + ''.join(rect(440 + k * 100, 270, 40, 70, '#e8d9c0', 4) + poly([(436 + k * 100, 270), (460 + k * 100, 245), (484 + k * 100, 270)], RED) for k in range(3)) + lab(560, 400, 'three houses, linked lines') + lab(560, 440, 'grain shared in pots'))
put(U, 'expl.16', title('Kite string, idol and seedling')
    + stars(30).replace('#fff6e0', '#fff') + ''.join(bird(100 + k * 70, 100 + (k % 2) * 30, .35, '#6a6a8a') for k in range(4)) + poly([(400, 160), (470, 230), (400, 310), (330, 230)], '#f4a6b8') + thin(400, 310, 360, 480, '#fffdf5', 3) + lab(380, 530, 'cotton string')
    + rect(580, 380, 150, 110, '#c9ced8', 8) + path('M620,380 Q650,300 680,380Z', '#c9602a') + plant(740, 430, .7) + lab(640, 540, 'idol melts, seed grows'), '#38426a')
put(U, 'expl.18', title('A fair under the full moon')
    + circ(660, 110, 44, '#f6e27a') + ground(420, '#c9b17a') + ''.join(rect(40 + k * 130, 300, 100, 120, c, 6) + poly([(30 + k * 130, 300), (90 + k * 130, 250), (150 + k * 130, 300)], '#e8593b') for k, c in enumerate(('#a9794a', '#4aa3df', '#f6c744'))) + ''.join(quad(80 + k * 130, 500, .45, '#c9a05b') for k in range(4)) + ''.join(fig(60 + k * 160, 430, .5, ['#e8593b', '#7ab648'][k % 2]) for k in range(5)), '#7a6aa8')
U = 'sci.community.transport-and-communication.L4'
put(U, 'expl.20', title('An electric car then and now')
    + ground(430, '#c9b17a') + sc(rect(-70, -40, 140, 50, '#7a4a8a', 14) + path('M-50,-40 L-30,-90 L40,-90 L60,-40Z', '#7a4a8a') + circ(-45, 20, 38, '#fff') + circ(45, 20, 38, '#fff') + circ(-45, 20, 8, INK) + circ(45, 20, 8, INK), 200, 380, 1.1) + lab(200, 500, 'about 1900')
    + sc(rect(-10, -80, 20, 80, '#4aa3df', 4) + rect(-60, -10, 120, 24, '#4aa3df', 12) + circ(-48, 28, 20, DK) + circ(48, 28, 20, DK), 560, 380, 1.1) + rect(660, 320, 30, 70, '#8f8f98', 6) + dashed([(690, 350), (780, 280)]) + lab(560, 500, 'electric scooter, charging') + rect(740, 200, 40, 30, '#2a4a8a', 2))


# ---------------- ecology ----------------
def zoom(x, y, inner, r=48): return circ(x, y, r, '#fff') + inner
U = 'sci.day-night-seasons.day-and-night.L4'
put(U, 'expl.7', title('A fossil coral keeps a record of old days')
    + path('M80,420 Q60,200 200,160 Q340,140 380,300 Q400,420 340,470Z', '#e8d9b0') + ''.join(path(f'M{110 + k * 22},{400 - k * 8} Q{150 + k * 20},{300 - k * 10} {260 + k * 10},{240 + k * 6}', 'none', 3) for k in range(5)) + lab(220, 520, 'fine lines: days; thick bands: years')
    + clock(600, 300, 100, 22 / 24) + T(600, 170, '22 hour day', 't') + lab(600, 440, 'of the 24 hours now'))
U = 'sci.ecology.biodiversity.L4'
SMALL = (((120, 130), el(120, 130, 18, 9, DK) + thin(110, 134, 106, 146, DK, 2) + thin(130, 134, 134, 146, DK, 2)), ((680, 130), bird(680, 130, .7)), ((120, 340), el(120, 340, 20, 12, '#8a5a3a') + path('M140,340 q24,-30 6,-36', 'none', 6, '#8a5a3a')),
         ((680, 340), el(680, 340, 12, 9, DK) + ''.join(thin(680, 340, 680 + 18 * math.cos(a), 340 + 18 * math.sin(a), DK, 2) for a in (0.5, 1.5, 2.5, 3.5, 4.5, 5.5))), ((120, 500), el(120, 500, 30, 12, '#5fae4a')), ((680, 500), el(680, 500, 8, 5, DK) + el(672, 494, 8, 3, '#cfe9f7')))
put(U, 'expl.0', title('One banyan holds a whole community') + tree(400, 300, 2.2, '#4a9a3a')
    + ''.join(thin(x, y, 400 + (x - 400) * .5, 300 + (y - 300) * .6, INK, 2) for (x, y), _ in SMALL) + ''.join(zoom(x, y, d) for (x, y), d in SMALL) + lab(400, 580, 'ant, myna, squirrel, spider, moss, fig wasp'))
put(U, 'expl.8', title('One keystone: fig tree and arch')
    + path('M60,500 L60,300 Q140,100 240,300 L240,500 L190,500 L190,320 Q150,200 110,320 L110,500Z', '#c9c9d4') + poly([(100, 190), (150, 130), (200, 190)], '#c9c9d4') + star(150, 175, 26, '#e8593b') + lab(150, 550, 'take the top stone: it falls')
    + tree(560, 280, 1.8, '#4a9a3a') + ''.join(circ(500 + k * 30, 250 + (k % 2) * 30, 9, '#c9602a') for k in range(5)) + bird(430, 460, .5, DK) + bird(700, 460, .5, DK) + quad(560, 440, .35, '#d9a05b') + lab(560, 550, 'many animals need the fig'))
put(U, 'expl.14', title('Lost species: the empty frames grow')
    + quad(170, 230, .9, '#e8d9b0') + bird(350, 260, .9, '#f4a6b8') + rect(500, 120, 120, 150, '#fff', 8) + rect(500, 120, 120, 30, RED, 6) + T(560, 220, '1952', 't') + lab(560, 310, 'a calendar page')
    + ''.join(rect(60 + k * 105, 400, 80, 100, 'none', 6, 'stroke-dasharray="8 6"') for k in range(7)) + lab(400, 550, 'empty frames stretch away'))
put(U, 'expl.17', title('Elephants cross the park line')
    + thin(0, 300, 800, 300, '#8f8f98', 6) + rect(40, 160, 240, 60, '#a9794a', 8) + T(160, 200, 'National Park', 's') + thin(70, 220, 70, 300, BROWN, 8) + thin(250, 220, 250, 300, BROWN, 8)
    + ''.join(tree(540 + k * 80, 130, .6) for k in range(3)) + ''.join(sc(el(0, 0, 50, 36, '#9a9aa8') + circ(54, -14, 18, '#9a9aa8') + thin(70, -4, 78, 36, '#9a9aa8', 10) + rect(-34, 20, 14, 40, '#9a9aa8', 4) + rect(20, 20, 14, 40, '#9a9aa8', 4), 300 + k * 130, 290 + k * 30, .9) for k in range(2))
    + rect(60, 440, 120, 60, '#e8d9c0', 6) + poly([(50, 440), (120, 400), (190, 440)], RED) + el(300, 480, 60, 24, '#7cc4ee') + ''.join(rect(480 + k * 70, 450, 60, 50, '#e8d27a', 4) for k in range(3)) + lab(400, 570, 'village, tank and farms just outside'), '#e8f4d8')
U = 'sci.ecology.food-chains.L4'
put(U, 'expl.11', title('In the sea: microbes recycle, the chain goes on')
    + circ(190, 300, 140, '#fff') + circ(190, 300, 126, '#bfe3f5') + ''.join(el(150 + k * 30, 260 + (k % 2) * 60, 18, 7, '#7ab648', k * 30) for k in range(3)) + ''.join(circ(140 + k * 36, 340 + (k % 2) * 20, 6, '#f2a516') for k in range(4)) + lab(190, 490, 'bacteria, viruses, burst alga')
    + circ(480, 200, 26, '#7ab648') + arrow(520, 200, 570, 200) + el(620, 200, 24, 14, '#f4a6b8') + arrow(660, 200, 700, 200) + fsh(745, 200, .4) + lab(620, 270, 'algae, tiny animals, fish'))
U = 'sci.ecology.interdependence.L4'
put(U, 'expl.6', title('A forest: one body, or many beings?')
    + pn(30, 100, 360, 400) + pn(410, 100, 360, 400) + path('M210,150 Q330,250 210,420 Q90,250 210,150Z', '#bfe3a8') + tree(210, 270, .9) + lab(210, 470, 'one big body?')
    + ''.join(tree(470 + k * 70, 280 + (k % 2) * 20, .45) for k in range(4)) + quad(500, 400, .4, '#d9a05b') + bird(660, 400, .4) + lab(590, 470, 'many separate beings'))
put(U, 'expl.7', title('A sacred grove keeps the spring alive')
    + ground(300, '#c9d86a') + ''.join(tree(300 + k * 60, 220 + (k % 2) * 10, .7, '#2f6a2a') for k in range(5)) + rect(420, 290, 60, 40, '#c9ced8', 8) + path('M450,330 Q440,420 360,500', 'none', 14, '#7cc4ee') + lab(560, 470, 'spring from the foot') + lab(400, 100, 'bright farmland all around'), '#e8f4d8')
put(U, 'expl.10', title('The pond has rules, and families take turns')
    + ground(400, '#c9b17a') + el(300, 470, 220, 70, '#7cc4ee') + rect(520, 180, 220, 200, '#e8d9c0', 6) + rect(550, 210, 160, 90, '#fff', 4) + T(630, 265, 'RULES', 's') + ''.join(fig(80 + k * 90, 270, .8, ['#e8593b', '#4aa3df', '#7ab648'][k]) for k in range(3)) + ''.join(rect(95 + k * 90, 400, 34, 26, '#c9602a', 6) for k in range(3)) + lab(400, 570, 'one by one, a turn each'))
U = 'sci.ecology.levels-of-life.L4'
put(U, 'expl.14', title('A river with a court and a carved post')
    + path('M100,100 Q400,250 250,340 Q100,430 400,500 Q650,560 700,520', 'none', 60, '#7cc4ee') + rect(40, 360, 130, 90, '#e8d9c0', 6) + poly([(30, 360), (105, 300), (180, 360)], RED) + lab(105, 480, 'court') + rect(600, 150, 40, 220, '#8a4a2a', 8) + circ(620, 190, 22, '#c9602a') + lab(620, 410, 'carved post'), '#d9ecb0')
put(U, 'expl.15', title('Biosphere 2: a closed glass world')
    + ground(500, '#c9b17a') + path('M80,500 L80,300 Q400,60 720,300 L720,500Z', '#e8f6f5') + ''.join(tree(180 + k * 100, 400, .5) for k in range(5)) + ''.join(fig(330 + k * 30, 470, .3, '#4aa3df') for k in range(8)) + circ(700, 120, 50, '#fff') + thin(700, 120, 685, 90, RED, 6) + lab(700, 200, 'gauge falling') + lab(400, 570, 'eight people, sealed in'), '#f6e8b0')



# ---------------- electricity, energy, environment, food, forces ----------------
def bulb(x, y, s=1, on=True):
    return sc(circ(0, 0, 36, '#fff7a8' if on else '#e8e8ee') + rect(-16, 34, 32, 26, GREY, 4) + ''.join(thin(40 * math.cos(a), 40 * math.sin(a), 58 * math.cos(a), 58 * math.sin(a), '#f2a516', 4) for a in ((0, .8, 1.6, 2.4, 3.1, 3.9, 4.7, 5.5) if on else ())), x, y, s)
U = 'sci.electricity.circuits.L4'
put(U, 'expl.18', title('The same bulb: bright in the dark, faint in sunlight')
    + pn(40, 100, 340, 400, None, DK) + bulb(210, 260, 1.4) + T(210, 440, 'dark room: dazzles', 's').replace('class="s"', 'class="s" fill="#fff"') + pn(420, 100, 340, 400, None, '#bfe3f5') + sun(700, 150, 26) + bulb(590, 260, 1.4, False) + lab(590, 440, 'sunny window: looks faint'))
U = 'sci.electricity.electrical-safety.L4'
put(U, 'expl.19', title('Living batteries: eel cells and a bee\'s field')
    + rect(0, 0, 800, 600, '#bfe3f5', 0) + sc(path('M-200,0 Q-100,-40 0,-30 Q120,-30 220,10 Q120,30 0,30 Q-100,40 -200,0Z', '#6a6a58') + ''.join(rect(-150 + k * 28, -14, 18, 28, k % 2 and '#f6c744' or '#cfe9f7', 4) for k in range(9)) + circ(-190, 0, 4, INK), 260, 220, .9) + lab(260, 330, 'eel: stacked cells') + plant(600, 400, 1.3) + circ(600, 330, 20, '#f4a6b8') + sc(el(0, 0, 20, 14, '#f2c030') + el(-6, -12, 10, 5, '#cfe9f7'), 500, 260) + ''.join(f'<circle cx="600" cy="330" r="{40 + k * 22}" fill="none" stroke="{PUR}" stroke-width="3" stroke-dasharray="5 7"/>' for k in range(3)) + lab(560, 540, 'bee near a flower: faint rings'), '#e8f4fb')
U = 'sci.electricity.static-and-charge.L4'
put(U, 'expl.2', title('The ladder of charge: electrons move down')
    + rect(250, 80, 20, 460, BROWN, 4) + rect(530, 80, 20, 460, BROWN, 4) + ''.join(rect(250, 110 + k * 36, 300, 12, '#c9a06a', 3) for k in range(12)) + barrow(660, 120, 660, 500, RED, 22) + lab(660, 540, 'electrons') + lab(130, 120, 'human hair') + lab(130, 510, 'PVC') + lab(400, 580, 'hair gives up electrons; PVC takes them'))
put(U, 'expl.11', title('Charge on a drum; charge on plates')
    + circ(200, 300, 100, '#c9ced8') + ''.join(circ(200 + 100 * math.cos(a), 300 + 100 * math.sin(a), 8, DK) for a in (3.6, 4.0, 4.4, 4.8, 5.2)) + lab(200, 440, 'printer drum: powder sticks')
    + rect(520, 130, 70, 360, '#8f8f98', 6) + rect(660, 80, 40, 60, '#8f8f98', 6) + ''.join(rect(640, 200 + k * 50, 8, 30, DK, 2) for k in range(5)) + ''.join(circ(610 + (k % 2) * 20, 180 + k * 30, 5, '#a9794a') for k in range(8)) + lab(620, 540, 'chimney plates catch dust'))
U = 'sci.energy.energy-around-us.L4'
U = 'sci.energy.energy-in-living-things.L4'
U = 'sci.energy.engines-and-fridges.L4'
put(U, 'expl.8', title('Hot gas pushes: turbine, jet, rocket')
    + ''.join(pn(20 + k * 260, 110, 240, 360) for k in range(3))
    + circ(140, 270, 56, '#c9ced8') + ''.join(thin(140, 270, 140 + 56 * math.cos(a), 270 + 56 * math.sin(a), INK, 8) for a in (0, 1.05, 2.1, 3.15, 4.2, 5.25)) + barrow(40, 200, 90, 240, '#ffd9d9', 18) + lab(140, 430, 'steam spins the wheel')
    + path('M330,260 L450,240 L470,300 L330,310Z', '#c9ced8') + barrow(470, 275, 505, 275, '#ff9b4a', 22) + lab(400, 430, 'jet: gas out the back')
    + path('M640,170 L670,260 L670,360 L610,360 L610,260Z', '#c9ced8') + poly([(610, 360), (600, 400), (630, 360)], RED) + poly([(670, 360), (680, 400), (650, 360)], RED) + path('M630,360 Q640,420 650,360', '#ff9b4a', 4) + lab(640, 450, 'rocket rises'))
put(U, 'expl.10', title('A cyclist: one quarter moves, three quarters heat')
    + sc(circ(-60, 20, 40, 'none') + circ(60, 20, 40, 'none') + thin(-60, 20, 0, -40, INK, 6) + thin(0, -40, 60, 20, INK, 6) + fig(0, -120, .7), 220, 300, 1.2) + rect(80, 480, 400, 40, '#fff', 8) + rect(80, 480, 100, 40, '#7ab648', 8) + rect(180, 480, 300, 40, RED, 8) + lab(130, 470, 'movement') + lab(330, 470, 'heat')
    + circ(660, 220, 90, '#fff') + path('M600,200 L720,200', 'none', 16, '#f4a6b8') + ''.join(circ(610 + k * 22, 240, 7, DK) for k in range(6)) + lab(640, 350, 'muscle fibre'))
put(U, 'expl.14', title('A fridge moves heat out of the food into the room')
    + rect(40, 200, 200, 320, '#e8eef5', 14) + rect(60, 220, 160, 280, '#cfe9f7', 8) + thin(240, 230, 330, 230, RED, 8) + arrow(240, 300, 330, 300) + lab(170, 560, 'fridge: heat out')
    + rect(430, 150, 330, 240, '#e8d9c0', 6) + rect(460, 190, 120, 44, '#fff', 8) + barrow(480, 260, 480, 330, '#7cc4ee', 16) + rect(660, 400, 100, 70, GREY, 8) + barrow(700, 420, 700, 490, RED, 18).replace('700', '700') + lab(560, 560, 'AC: cool in, hot out'))
put(U, 'expl.16', title('Cooling without electricity')
    + ''.join(pn(20 + k * 260, 100, 240, 380) for k in range(3))
    + path('M80,200 Q50,300 100,400 L180,400 Q230,300 200,200Z', '#c9602a') + ''.join(drop(80 + k * 30, 280 + (k % 2) * 50, .35) for k in range(4)) + lab(140, 450, 'matka: drops on outside')
    + ''.join(rect(310 + k * 50, 300, 40, 24, '#c9602a', 4) for k in range(4)) + stars(0) + circ(430, 180, 26, '#f6e27a') + lab(400, 450, 'shallow pans on straw')
    + circ(660, 330, 70, '#fff') + rect(620, 330, 80, 70, '#fff', 4) + path('M600,330 Q660,240 720,330Z', '#fff') + lab(660, 450, 'round white store'))
U = 'sci.energy.heat-moves.L4'
put(U, 'expl.4', title('Slow loops inside the Earth; grainy Sun')
    + circ(210, 300, 170, '#e8b27a') + circ(210, 300, 120, '#d9602a') + circ(210, 300, 50, '#f6c744') + ''.join(arrow(210 + 140 * math.cos(a), 300 + 140 * math.sin(a), 210 + 140 * math.cos(a + .6), 300 + 140 * math.sin(a + .6)) for a in (0, 2.1, 4.2)) + lab(210, 520, 'mantle: slow loops')
    + circ(600, 300, 140, '#f6c744') + ''.join(circ(540 + (k * 47) % 120, 240 + (k * 31) % 120, 14, '#f2a516') for k in range(16)) + lab(600, 490, 'Sun: grainy surface'))
U = 'sci.energy.sources-and-saving.L4'
put(U, 'expl.3', title('Four old ways to use energy')
    + ''.join(pn(20 + k * 192, 100, 182, 340) for k in range(4))
    + circ(111, 220, 50, '#a9794a') + sc(quad(0, 0, .35, '#e8e0d0'), 90, 320) + lab(111, 400, 'bullocks, oil press') + path('M290,330 q15,-60 30,0Z', ORG) + rect(270, 330, 70, 14, BROWN, 3) + sc(rect(-30, 0, 60, 40, '#c9602a', 8), 303, 300) + lab(303, 400, 'wood fire, pot')
    + path('M440,330 L560,330 L540,370 L460,370Z', BROWN) + thin(500, 330, 500, 180, INK, 5) + poly([(500, 180), (500, 320), (560, 320)], '#fff') + lab(495, 400, 'sailing boat') + rect(640, 250, 100, 70, '#a9794a', 6) + circ(710, 350, 36, '#cfe9f7') + path('M690,330 L730,370', 'none', 5, BROWN) + lab(690, 420, 'stream wheel'))
put(U, 'expl.16', title('Bigger watts, bigger electricity use')
    + rect(60, 100, 680, 420, '#e8d9c0', 8) + ''.join(pn(80 + k * 220, 140, 200, 230, None, '#fff') for k in range(3))
    + circ(180, 250, 10, '#fff7a8') + lab(180, 340, 'LED: 5 W') + circ(400, 250, 30, '#cfe9f7') + lab(400, 340, 'fan: 60 W') + rect(580, 240, 80, 30, '#8f8f98', 6) + lab(620, 340, 'iron: 1000 W')
    + rect(120, 400, 180, 90, '#cfe9f7', 8) + lab(210, 520, 'water heater: 2000 W').replace('520', '540') + rect(340, 400, 200, 70, '#e8eef5', 8) + lab(440, 520, 'air conditioner').replace('520', '540') + sc(rect(-30, -20, 60, 40, '#c9ced8', 6), 640, 440) + lab(640, 500, 'cooker'))
U = 'sci.environment.caring.L4'
put(U, 'expl.13', title('Grassland is not wasteland')
    + ground(400, '#c9d86a') + rect(0, 0, 800, 0, '#fff') + circ(100, 120, 40, '#f6e27a') + bird(300, 330, 1.3, '#8a6a4a') + el(520, 440, 30, 12, '#a9794a') + ''.join(circ(510 + k * 14, 438, 5, '#e8e0d0') for k in range(2)) + quad(700, 300, .5, '#c9a05b') + rect(560, 150, 200, 70, '#a9794a', 6) + T(660, 195, 'WASTELAND?', 's') + thin(660, 220, 660, 330, BROWN, 8) + lab(520, 500, 'lark nest on the ground'), '#f6e8b0')
put(U, 'expl.17', title('A caring lane and an uncared lane')
    + pn(20, 100, 370, 400) + pn(410, 100, 370, 400) + rect(40, 140, 330, 180, '#e8f4d8', 6) + rect(430, 140, 330, 180, '#cfc9b8', 6) + ''.join(thin(480 + k * 50, 160 + (k % 3) * 40, 510 + k * 50, 200 + (k % 3) * 40, '#555', 5) for k in range(5)) + ''.join(rect(60 + k * 40, 440, 20, 10, '#fff', 2) for k in range(1)) + rect(120, 450, 24, 14, '#fff', 2) + ''.join(rect(440 + k * 40, 430 + (k % 2) * 25, 24, 14, '#fff', 2) for k in range(7)) + ''.join(sc(circ(-14, 10, 16, 'none') + circ(14, 10, 16, 'none') + thin(-14, 10, 0, -10, INK, 3) + thin(0, -10, 14, 10, INK, 3), 100 + k * 120, 380 + 0) for k in range(3)) + lab(205, 540, 'clean walls, one flyer') + lab(595, 540, 'scribbled walls, many flyers'))
U = 'sci.environment.conservation.L4'
put(U, 'expl.11', title('A cheetah in grassland, a jeep, a fence')
    + ground(400, '#c9d86a') + quad(330, 340, 1.2, '#e8c06a', 1) + ''.join(circ(260 + k * 40, 330 + (k % 2) * 10, 4, INK) for k in range(4)) + rect(560, 330, 120, 50, '#7a8a5a', 8) + circ(590, 392, 14, DK) + circ(650, 392, 14, DK) + thin(0, 300, 800, 300, '#8f8f98', 4) + ''.join(thin(k * 50, 280, k * 50, 330, '#8f8f98', 4) for k in range(17)) + lab(620, 440, 'forest guard\'s jeep') + lab(130, 270, 'long fence'), '#e8f4fb')
U = 'sci.environment.pollution.L4'
put(U, 'expl.5', title('Waste in a pond uses up the oxygen')
    + rect(0, 250, 800, 350, '#7cc4ee', 0) + wl(sine(0, 250, 800, 8, 90), '#fff', 4) + ''.join(fsh(130 + k * 80, 240, .35, '#f4a64a') for k in range(3)) + circ(600, 380, 150, '#fff') + ''.join(el(540 + k * 40, 340 + (k % 2) * 50, 20, 8, '#7ab648', k * 40) for k in range(4)) + ''.join(circ(535 + k * 40, 330 + (k % 2) * 50, 5, '#bfe3f5') for k in range(4)) + lab(600, 540, 'bacteria use oxygen bubbles') + lab(260, 340, 'fish gasping'), '#e8f4fb')
put(U, 'expl.8', title('Two paths: eaten by microbes, or building up')
    + circ(400, 300, 50, '#c9ced8') + lab(400, 306, 'atoms') + arrow(360, 280, 200, 220) + arrow(440, 280, 600, 220) + circ(150, 200, 40, '#e8d27a') + lab(150, 270, 'microbes eat peel') + el(150, 400, 60, 30, '#a9794a') + lab(150, 460, 'soil and gas') + arrow(150, 250, 150, 360)
    + circ(660, 200, 20, '#8f8f98') + el(660, 350, 40, 18, '#6a6a58') + el(700, 420, 50, 22, '#f4a64a') + arrow(660, 230, 660, 330) + arrow(680, 370, 690, 400) + lab(640, 500, 'mercury stays whole'))




# ---------------- evolution, food, forces, genetics ----------------
U = 'sci.evolution.family-tree-of-life.L4'
put(U, 'expl.18', title('A purple frog and its island cousin')
    + ground(380, '#8a6a4a') + rect(0, 380, 800, 0, '#fff') + sc(el(0, 0, 70, 54, '#9b4a8a') + circ(66, -4, 22, '#9b4a8a') + poly([(80, -4), (110, 4), (80, 10)], '#9b4a8a') + dot(70, -14, 5, '#fff') + rect(-50, 34, 24, 14, '#9b4a8a', 6) + rect(10, 34, 24, 14, '#9b4a8a', 6), 220, 330) + el(300, 400, 60, 20, '#3a2a1a') + lab(220, 450, 'purple frog, burrow')
    + rect(0, 380, 0, 0, '#fff') + path('M420,330 Q560,300 700,330', 'none', 5, INK).replace('class="o"', 'class="o" stroke-dasharray="8 7"') + path('M0,480 L800,480 L800,600 L0,600Z', '#7cc4ee') + path('M630,480 Q680,400 730,480Z', '#c9b17a') + frog(680, 440, .35, '#6fbf4a') + lab(580, 560, 'tiny island frog, across the sea'))
U = 'sci.evolution.fossils-and-extinction.L4'
put(U, 'expl.2', title('Three ways a past life is kept')
    + ''.join(pn(20 + k * 260, 100, 240, 380) for k in range(3))
    + rect(50, 200, 180, 150, '#8f8f98', 10) + path('M90,300 q40,-80 80,0 q-40,20 -80,0', '#6a6a78') + lab(140, 400, 'shell hollow, cast')
    + path('M360,200 Q440,160 500,230 Q520,320 440,360 Q350,340 360,200Z', '#f2a516') + el(430, 280, 24, 8, '#3a2a1a') + thin(410, 270, 450, 250, '#3a2a1a', 3) + lab(400, 430, 'amber: an insect')
    + rect(560, 330, 180, 130, '#e8f6f5', 6) + sc(el(0, 0, 50, 36, '#8a6a5a') + circ(54, -10, 20, '#8a6a5a') + thin(70, -4, 80, 36, '#8a6a5a', 10), 650, 290, .9) + lab(650, 420, 'mammoth in ice'))
put(U, 'expl.8', title('Dinosaur legs go straight down')
    + ''.join(pn(20, 100, 370, 400) + pn(410, 100, 370, 400) for _ in (0,)) + sc(el(0, 0, 70, 24, '#8aa83a') + circ(80, -10, 20, '#8aa83a') + path('M-70,0 L-130,20', 'none', 12, '#8aa83a') + path('M-30,16 l-30,28 l-14,0', 'none', 10, '#8aa83a') + path('M40,16 l30,28 l14,0', 'none', 10, '#8aa83a'), 210, 300) + lab(200, 440, 'lizard: legs sprawl')
    + sc(el(0, 0, 70, 30, '#c9602a') + circ(80, -24, 20, '#c9602a') + path('M-70,0 L-140,20', 'none', 12, '#c9602a') + rect(-20, 20, 18, 60, '#c9602a', 6) + rect(20, 20, 18, 60, '#c9602a', 6), 580, 290) + lab(590, 440, 'dinosaur: legs under hips') + lab(400, 560, 'plesiosaurs and pterosaurs are not dinosaurs'))
put(U, 'expl.18', title('After the big fire: ferns and small survivors')
    + ground(380, '#6a5a4a') + ''.join(path(f'M{80 + k * 130},380 q-20,-60 -50,-90 M{80 + k * 130},380 q10,-60 40,-100', 'none', 5, '#3b7a2c') for k in range(6)) + bird(150, 340, .6, '#8a6a4a') + el(330, 410, 30, 12, '#8a8a98') + circ(300, 400, 12, '#3a2a1a') + path('M480,420 Q540,400 620,430', 'none', 20, '#7cc4ee') + sc(el(0, 0, 50, 12, '#6a8a3a'), 560, 410) + sc(el(0, 0, 26, 18, '#6a8a3a'), 700, 440) + lab(400, 560, 'ground bird, shrew-like mammal, crocodile, turtle'), '#d8d0c0')
U = 'sci.evolution.human-origins.L4'
put(U, 'expl.4', title('Why might our ancestors have walked upright?')
    + ''.join(pn(20 + k * 192, 100, 182, 340) for k in range(4))
    + ''.join(fig(111 + k * 192, 220, .8, '#a9794a') + qm(150 + k * 192, 150, 40) for k in range(4)) + circ(80, 300, 12, RED) + sun(400, 160, 20) + thin(400, 330, 560, 400, '#c9b17a', 20) + wl(sine(600, 380, 150, 6, 40), '#7cc4ee', 10)
    + ''.join(lab(111 + k * 192, 480, s) for k, s in enumerate(('carry fruit', 'stay cool', 'travel far', 'wade'))))
U = 'sci.evolution.inheritance.L4'
put(U, 'expl.1', title('No two tigers share a stripe pattern')
    + ''.join(quad(130 + k * 270, 200, .9, '#f4a64a', 1, True) + circ(130 + k * 270, 360, 80, '#fff') + ''.join(thin(80 + k * 270 + j * 24, 320 + (j * (k + 1) * 13) % 30, 90 + k * 270 + j * 24, 390 - ((j * (k + 2) * 7) % 30), INK, 7) for j in range(6)) for k in range(3)))
put(U, 'expl.14', title('Clones fall together; a mixed plot holds')
    + ''.join(plant(90 + k * 60, 220, .9, '#6a8a3a' if k > 2 else '#5fae4a') for k in range(6)) + ''.join(plant(90 + k * 60, 220, .9, '#a98a3a') for k in range(3, 6)) + lab(250, 340, 'identical plants: wilt spreads') + ''.join(plant(480 + k * 56, 440, .9, '#a98a3a' if k == 2 else '#5fae4a') for k in range(5)) + lab(620, 560, 'mixed plot: one in five wilts'))
U = 'sci.food.balanced-diet.L4'
put(U, 'expl.2', title('Six rasas, five taste sensors')
    + ''.join(label_box(60, 100 + k * 62, 200, s) for k, s in enumerate(('sweet', 'sour', 'salty', 'pungent', 'bitter', 'astringent'))) + ''.join(label_box(540, 100 + k * 76, 200, s) for k, s in enumerate(('sweet', 'sour', 'salty', 'bitter', 'umami')))
    + ''.join(thin(260, 120 + a * 62, 540, 120 + b * 76, INK, 3) for a, b in ((0, 0), (1, 1), (2, 2), (4, 3))) + lab(400, 560, 'some rasas match a sensor; some do not'))
U = 'sci.food.food-safety.L4'
put(U, 'expl.10', title('A street stall: clean water and clean hands')
    + ground(430, '#c9b17a') + rect(120, 240, 240, 100, '#e8d9c0', 6) + poly([(100, 240), (240, 180), (380, 240)], RED) + el(240, 300, 50, 16, '#3a3f5c') + fig(160, 330, 1.0, '#7ab648') + ''.join(fig(480 + k * 70, 340, .9, ['#4aa3df', '#e8593b', '#f6c744'][k]) for k in range(3)) + sc(rect(-26, 0, 52, 60, '#c9ced8', 6) + thin(26, 14, 44, 14, GREY, 5), 700, 380) + lab(700, 470, 'bucket, tap') + lab(240, 480, 'frying bajji').replace('240', '240'))
U = 'sci.food.where-food-comes-from.L4'
put(U, 'expl.4', title('Harvest: cut, beat, toss')
    + ''.join(pn(20 + k * 260, 100, 240, 380) for k in range(3))
    + ''.join(thin(70 + k * 18, 380, 80 + k * 18, 240, '#d9b45a', 5) for k in range(7)) + path('M60,260 Q110,240 160,270', 'none', 6, GREY) + lab(140, 440, 'cut stalks')
    + rect(330, 350, 160, 20, BROWN, 4) + thin(360, 330, 420, 280, '#d9b45a', 14) + thin(420, 280, 400, 230, INK, 8) + lab(400, 440, 'beat to free grain')
    + path('M590,300 L700,300 L680,340 L610,340Z', '#c9a06a') + ''.join(circ(620 + k * 14, 250 - k * 6, 5, '#e8d27a') for k in range(5)) + ''.join(f'<path d="M{700 + k * 12},{230 + k * 14} l30,-6" fill="none" stroke="{GREY}" stroke-width="4"/>' for k in range(3)) + lab(660, 440, 'toss; wind takes chaff'))
put(U, 'expl.11', title('A paddy field is a whole community')
    + rect(0, 330, 800, 270, '#7cc4ee', 0) + rect(0, 340, 800, 70, '#7cc4ee', 0) + rect(0, 400, 800, 200, '#8a6a4a', 0) + ''.join(thin(40 + k * 50, 400, 40 + k * 50, 180, '#7ab648', 6) for k in range(15)) + wl(sine(0, 400, 800, 6, 80), '#fff', 4) + frog(100, 300, .5) + sc(el(0, 0, 24, 5, '#2a6aa8') + el(-10, -8, 12, 4, '#cfe9f7') + el(10, -8, 12, 4, '#cfe9f7'), 330, 230) + circ(520, 250, 8, DK) + ''.join(thin(520, 250, 520 + 20 * math.cos(a), 250 + 20 * math.sin(a), DK, 2) for a in (0.5, 1.5, 2.5, 3.5, 4.5, 5.5)) + ''.join(fsh(160 + k * 110, 450, .35, '#c9ced8') for k in range(4)) + ''.join(wl(sine(90 + k * 130, 520, 50, 8, 25), '#e8a0a0', 5) for k in range(5)) + ''.join(dot(50 + k * 70, 560, 3, '#f2a516') for k in range(11)) + lab(400, 590, 'frog, dragonfly, spider, fish, worms, microbes'), '#e8f4fb')
U = 'sci.forces.air-water-resistance.L4'
put(U, 'expl.7', title('Smooth long shapes slip through water')
    + ''.join(el(300, 130 + k * 110, 200, 34, c) for k, c in enumerate(('#9aa5b8', '#8a9ab0', '#3a3f5c'))) + poly([(500, 130), (560, 100), (560, 160)], '#9aa5b8') + path('M130,250 Q200,210 280,250', 'none', 4) + lab(130, 140, 'mackerel') + lab(130, 250, 'dolphin') + lab(130, 360, 'penguin') + rect(560, 220, 220, 36, '#a9794a', 18) + rect(580, 320, 200, 20, '#a9794a', 10) + lab(670, 280, 'Kerala snake boat'))
put(U, 'expl.15', title('Staying afloat: bladder, liver, air channels, tanks')
    + ''.join(pn(20 + (k % 2) * 380, 100 + (k // 2) * 210, 360, 200) for k in range(4))
    + fsh(200, 210, .8) + el(210, 215, 24, 10, '#fff') + lab(200, 280, 'fish: swim bladder') + fsh(580, 210, .8, '#9aa5b8') + el(560, 215, 30, 12, '#e8d27a') + lab(580, 280, 'shark: big liver')
    + thin(130, 400, 290, 400, '#5fae4a', 24) + ''.join(circ(150 + k * 30, 400, 6, '#fff') for k in range(5)) + lab(200, 480, 'lotus stalk: air channels').replace('480', '490') + path('M500,380 L660,380 L650,420 L510,420Z', '#4a6a8a') + rect(530, 340, 60, 40, '#4a6a8a', 4) + rect(540, 395, 100, 18, '#7cc4ee', 3) + lab(580, 490, 'submarine: water tanks'))
U = 'sci.forces.flight.L4'
put(U, 'expl.9', title('A capsule glows as it falls back')
    + stars(30).replace('#fff6e0', '#fff') + sc(poly([(-50, 40), (50, 40), (30, -40), (-30, -40)], '#c9ced8') + path('M-50,40 Q0,90 50,40Z', '#ff9b4a'), 400, 280, 1.6) + ''.join(path(f'M{360 + k * 40},380 Q{350 + k * 40},470 {370 + k * 40},550', 'none', 12, '#ffb347') for k in range(3)) + path('M100,100 L250,180', 'none', 6, '#fff') + lab(180, 220, 'shooting star') + lab(400, 580, 'hot air trail'), '#1f2440')
U = 'sci.forces.how-toys-work.L4'
put(U, 'expl.5', title('Spinning egg and liquid core')
    + circ(200, 320, 130, '#c9b17a') + circ(200, 320, 80, '#f2a516') + circ(200, 320, 40, '#8f8f98') + lab(200, 500, 'Mercury: liquid layer inside') + el(560, 300, 60, 80, '#fff1c9') + path('M520,240 q40,-30 80,0', 'none', 4, ORG) + lab(560, 440, 'raw egg spins slowly'))
U = 'sci.forces.simple-machines.L4'

# ---------------- plants, seeds, senses ----------------
U = 'sci.plants.plant-senses.L4'
put(U, 'expl.7', title('A touch-me-not in the dark still keeps its clock')
    + rect(120, 100, 340, 400, '#6a4a3a', 10) + rect(150, 130, 280, 340, '#2a1f18', 6) + plant(290, 330, 1.6) + rect(430, 130, 60, 340, '#6a4a3a', 4) + clock(640, 260, 80, .33) + lab(640, 390, 'morning: leaves open') + lab(290, 540, 'dark cupboard, door ajar'))
put(U, 'expl.11', title('Water leaves the cells and the joint droops')
    + path('M80,420 Q200,380 330,300', 'none', 10, '#3b7a2c') + ''.join(el(120 + k * 50, 380 - k * 28, 30, 12, '#7ab648', -30) for k in range(3)) + circ(580, 300, 160, '#fff') + ''.join(circ(500 + k * 50, 250, 22, '#9bd36b') for k in range(4)) + ''.join(el(500 + k * 50, 350, 22, 10, '#6a9a4a') for k in range(4)) + ''.join(drop(520 + k * 50, 300, .35) for k in range(3)) + lab(580, 140, 'top: plump; below: shrunken') + lab(330, 540, 'joint at the leaf base'))
put(U, 'expl.13', title('A tendril feels, then winds')
    + thin(400, 100, 400, 520, '#3b7a2c', 12) + thin(600, 160, 600, 500, BROWN, 14) + path('M400,200 Q500,150 540,230', 'none', 5, '#3b7a2c') + path('M400,300 Q520,300 590,280', 'none', 5, '#3b7a2c') + path('M400,420 q80,-30 150,10 q40,-40 40,-80', 'none', 5, '#3b7a2c') + ''.join(path(f'M{590 - 14},{320 + k * 16} q14,-8 28,0', 'none', 5, '#3b7a2c') for k in range(5)) + lab(200, 200, 'reaching in a circle') + lab(200, 300, 'just touching') + lab(200, 430, 'wound tightly, coiled'))
put(U, 'expl.20', title('A thirsty tomato clicks: sound from the stem')
    + rect(250, 380, 300, 120, '#a9794a', 10) + thin(400, 380, 400, 250, '#7ab648', 14) + path('M400,260 Q330,330 300,380', 'none', 10, '#7ab648') + path('M400,280 Q470,330 500,380', 'none', 10, '#7ab648') + ''.join(el(340 + k * 60, 220 + (k % 2) * 20, 34, 14, '#7ab648', 20 - k * 12) for k in range(3)) + rect(640, 240, 40, 100, DK, 12) + circ(660, 230, 24, DK) + ''.join(f'<path d="M{440 + k * 20},{300 - k * 20} l10,-18" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for k in range(4)) + lab(660, 380, 'microphone'))
U = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
put(U, 'expl.13', title('A squirrel buries seeds and forgets some')
    + ground(380, '#a9794a') + sc(el(0, 0, 40, 26, '#8a6a5a') + circ(40, -16, 16, '#8a6a5a') + path('M-30,-10 q-40,-50 -10,-70', 'none', 16, '#8a6a5a') + rect(26, 18, 10, 30, '#8a6a5a', 4), 300, 340) + circ(350, 390, 10, '#6a4a3a') + ''.join(circ(480 + k * 70, 420 + (k % 2) * 20, 10, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="4 4"') for k in range(3)) + thin(620, 420, 620, 340, '#7ab648', 6) + el(630, 330, 16, 8, '#7ab648', -20) + lab(400, 520, 'dotted: buried seeds; one sprouts'))
U = 'sci.senses.five-senses.L4'
put(U, 'expl.8', title('Senses we lack: electric, magnetic, heat')
    + ''.join(pn(20 + k * 260, 100, 240, 380) for k in range(3))
    + rect(30, 330, 220, 120, '#c9b17a', 6) + fsh(140, 380, .5, '#8a9aa8') + ''.join(f'<ellipse cx="140" cy="380" rx="{40 + k * 22}" ry="{20 + k * 12}" fill="none" stroke="#f2c030" stroke-width="3" stroke-dasharray="5 5"/>' for k in range(1, 4)) + sc(poly([(-60, 0), (60, 0), (0, -40)], '#9aa5b0') + circ(50, -6, 5, '#fff'), 140, 220) + lab(140, 470, 'shark finds buried fish')
    + bird(400, 250, 1.0) + ''.join(f'<path d="M{330 + k * 30},350 Q{300 + k * 30},270 {330 + k * 30},170" fill="none" stroke="{BLUE}" stroke-width="3"/>' for k in range(1, 5)) + lab(400, 470, 'robin: magnetic lines')
    + snake(660, 300, .8) + el(700, 220, 24, 14, '#ff8a3a') + lab(660, 470, 'snake: warm mouse'))
U = 'sci.sound.doppler-and-shock.L4'
put(U, 'expl.11', title('A bat reads the echo: leaves flat, moth rippled')
    + sc(el(0, 0, 40, 18, '#6a4a3a') + path('M0,0 L-50,-40 L-20,10Z', '#6a4a3a') + path('M0,0 L50,-40 L20,10Z', '#6a4a3a') + circ(44, -4, 12, '#6a4a3a'), 120, 220) + ''.join(f'<path d="M{200 + k * 40},{190} q22,30 0,60" fill="none" stroke="{BLUE}" stroke-width="4"/>' for k in range(4)) + sc(el(0, 0, 22, 12, '#c9b17a') + el(-14, -6, 14, 8, '#e8d9c0', -20) + el(14, -6, 14, 8, '#e8d9c0', 20), 480, 220) + ''.join(el(560 + k * 60, 350 + (k % 2) * 40, 26, 12, '#5fae4a', 20) for k in range(3))
    + thin(40, 500, 360, 500, GREEN, 4) + lab(200, 540, 'echo from leaves: flat') + wl(sine(440, 500, 320, 18, 40), RED, 4) + lab(600, 540, 'echo from moth: rippled'))




if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

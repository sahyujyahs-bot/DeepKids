"""Pictures for Animal Bodies L4 (sci.animals.animal-bodies.L4): camel, woodpecker, octopus, the steps and the story.
python3 app/build/drawings_py/rw_bodies_l4.py <out dir>   writes <slot key>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import rect, path, dashed, thin, tube, sun, drop, clock
from l5_two_strands import big, TEAL

SAND, TAN, DARK, FAT, SKIN, RED, BLUE, WOOD = '#ecd08c', '#d9a860', '#b98542', '#ffe58a', '#b87a50', '#d8402f', '#3d8fd1', '#9a6a42'
OCT, PAPER, CREAM = '#e07a4f', '#fffdf5', '#fff6e0'


def arr(x1, y1, x2, y2, col=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = f'{x2},{y2} {bx - h * .6 * math.sin(a):.0f},{by + h * .6 * math.cos(a):.0f} {bx + h * .6 * math.sin(a):.0f},{by - h * .6 * math.cos(a):.0f}'
    return thin(x1, y1, round(bx), round(by), col, w) + f'<polygon points="{p}" fill="{col}"/>'
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def under(y, f): return f'<rect x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}" stroke="{INK}" stroke-width="4"/>'
def rows(x, y, lines, size=26, col=INK, a='middle', gap=32): return ''.join(big(x, y + k * gap, s, size, col, a) for k, s in enumerate(lines))


HUMP = {'firm': 'C-52,-150 42,-150 48,-70', 'flop': 'C-40,-96 -10,-104 0,-88 C22,-96 46,-64 30,-50 C22,-58 30,-66 48,-62', 'none': 'C-20,-80 20,-80 48,-70'}
def camel(hump='firm', cut=False, allfat=False, splay=0):
    b = tube('M-112,-20 C-135,10 -128,40 -130,62', 7, DARK)
    for x, k in ((-66, -1), (84, 1)): b += tube(f'M{x},20 L{x + k * splay},146', 18, DARK) + el(x + k * splay + 4, 154, 21, 9, DARK)
    outline = f'M-118,0 C-126,-48 -84,-70 -50,-72 {HUMP[hump]} C88,-66 112,-46 118,-16 C112,38 60,52 0,50 C-76,50 -112,42 -118,0Z'
    if allfat: b += path(outline, 'none', 38, INK) + path(outline, FAT, 30, FAT)
    b += tube('M100,-16 C146,26 176,-20 178,-98', 34, TAN)
    b += path(outline, TAN)
    if cut: b += path('M-42,-72 C-46,-140 36,-140 40,-70Z', FAT)
    for x, k in ((-92, -1), (58, 1)): b += tube(f'M{x},24 L{x + k * splay},154', 20, TAN) + el(x + k * splay + 4, 163, 24, 10, DARK)
    b += path('M164,-92 C160,-130 186,-140 206,-128 L236,-114 C246,-104 240,-94 226,-94 L192,-88 C178,-84 168,-84 164,-92Z', TAN) + el(170, -138, 7, 14, TAN, -20)
    return b + dot(196, -116, 5) + thin(226, -102, 238, -104, INK, 3)


def pecker():  # the trunk's surface is at x = 0, she clings to it from the right
    b = poly([(62, 70), (4, 168), (22, 176), (100, 80)], '#25222b')
    b += path('M44,-84 C6,-40 10,60 62,92 C104,80 112,-20 88,-84Z', '#f6f0e2')
    b += path('M88,-84 C122,-30 118,50 62,96 C80,20 64,-30 60,-84Z', '#e0a020') + path('M104,10 C106,50 84,84 62,96 C76,60 82,30 84,4Z', '#25222b')
    b += ''.join(dot(x, y, 4) for x, y in ((36, -40), (32, -10), (36, 20), (46, 48), (50, -20), (50, 14)))
    b += path('M36,-112 C40,-146 84,-150 92,-116 C96,-96 88,-80 66,-78 C46,-78 34,-92 36,-112Z', '#f6f0e2')
    b += path('M50,-138 C70,-164 104,-160 118,-142 C108,-138 98,-128 92,-116 C84,-132 66,-140 50,-138Z', RED) + path('M40,-112 C56,-116 76,-112 92,-98 L90,-88 C74,-100 56,-104 38,-102Z', '#25222b')
    b += dot(60, -118, 6) + poly([(38, -118), (-4, -108), (38, -98)], '#6c6f7d')
    for y in (-6, 46): b += line([(36, y + 4), (8, y)], 8) + line([(8, y), (-8, y - 24)], 6) + line([(8, y), (-1, y - 28)], 6) + line([(8, y), (-8, y + 24)], 6) + line([(8, y), (-1, y + 28)], 6)
    return b


def octo(arms='trail', funnel=True):  # her mantle is on the right and her arms on the left
    b = ''
    for k in range(8):
        y = -6 + k * 9; e = -60 + k * 26
        b += tube(f'M20,{y} C-50,{y + (e - y) * .3:.0f} -100,{e + 8} {-190 + abs(k - 4) * 10},{e}', 15, OCT)
    b += path('M30,-34 C50,-100 210,-110 214,-20 C212,50 100,62 52,42 C10,52 -14,14 6,-14 C10,-26 20,-32 30,-34Z', OCT) + circ(34, -10, 15, '#fff') + el(34, -10, 9, 4, INK)
    return b + (poly([(62, 36), (88, 42), (66, 66), (46, 56)], '#f3b08c') if funnel else '')


def girl(x, y, s=1, skin=SKIN):
    b = rect(-16, 120, 12, 50, skin, 4) + rect(4, 120, 12, 50, skin, 4) + poly([(-24, 20), (24, 20), (44, 126), (-44, 126)], '#4f8fc0')
    b += circ(0, -18, 30, skin) + path('M-32,-14 C-36,-60 36,-60 32,-14 C20,-34 -14,-36 -32,-14Z', '#2b2436') + path('M-26,16 C-10,30 10,30 26,16 L30,30 C10,44 -10,44 -30,30Z', RED)
    return g(b + dot(-10, -16, 4) + dot(10, -16, 4) + path('M-9,-4 C-4,3 4,3 9,-4', w=3), x, y, s)


def places():
    b = ''
    for k, (a, c) in enumerate((('a sand dune', ('staying cool', 'not sinking')), ('a tree trunk', ('holding on', 'getting the food out')), ('a reef', ('not being eaten', 'finding a place to hide')))):
        x = 18 + k * 258; b += rect(x, 90, 248, 290, ('#cfe8f5', '#dcedc8', '#4f9ac4')[k], 14)
        if k == 0: b += sun(x + 190, 150, 26) + path(f'M{x + 2},330 C{x + 60},220 {x + 120},230 {x + 160},280 C{x + 190},310 {x + 220},310 {x + 246},300 L{x + 246},366 Q{x + 246},378 {x + 232},378 L{x + 14},378 Q{x + 2},378 {x + 2},366Z', SAND)
        if k == 1: b += rect(x + 78, 92, 92, 286, WOOD, 0) + ''.join(thin(x + 96 + j * 22, 120 + j * 20, x + 96 + j * 22, 340, '#6f4728', 4) for j in range(3)) + el(x + 134, 250, 26, 9, '#4a2f1b') + el(x + 136, 250, 13, 5, '#f6e6c0')
        if k == 2:
            b += path(f'M{x + 2},378 L{x + 2},300 C{x + 30},250 {x + 60},280 {x + 80},300 L{x + 92},376 L{x + 120},376 L{x + 128},290 C{x + 160},240 {x + 220},260 {x + 246},300 L{x + 246},366 Q{x + 246},378 {x + 232},378Z', '#c97f8e')
            b += el(x + 130, 170, 66, 28, '#5b6678') + poly([(x + 188, 170), (x + 224, 142), (x + 224, 198)], '#5b6678') + dot(x + 88, 164, 6, '#fff') + line([(x + 68, 180), (x + 96, 184)], 4)
        b += big(x + 124, 74, a, 29) + rows(x + 124, 430, c, 23, TEAL, gap=42)
    return b


def six():
    b = ''
    for k, t in enumerate(('food', 'water', 'oxygen', 'getting around', 'warm or cool', 'staying safe')):
        x, y = 20 + k % 3 * 258, 22 + k // 3 * 284; cx, cy = x + 122, y + 110; b += rect(x, y, 244, 268, '#fff', 14) + big(cx, y + 240, t, 25)
        if k == 0: b += el(cx, cy + 30, 80, 26, '#c9d3de') + el(cx, cy + 16, 58, 24, '#e9c27c') + ''.join(dot(cx + p, cy + 14 + q, 6, '#b5793a') for p, q in ((-26, 0), (4, -8), (28, 4), (-4, 10)))
        if k == 1: b += drop(cx, cy + 4, 3)
        if k == 2: b += ''.join(path(f'M{cx - 80},{cy - 30 + j * 32} q30,-22 60,0 t60,0', w=6, col=BLUE) + arr(cx + 36, cy - 30 + j * 32, cx + 82, cy - 30 + j * 32, BLUE, 6) for j in range(3))
        if k == 3: b += ''.join(el(cx - 70 + j * 46, cy + (18 if j % 2 else -14), 17, 10, DARK) for j in range(3)) + arr(cx + 44, cy, cx + 100, cy, TEAL, 8)
        if k == 4: b += rect(cx - 13, cy - 76, 26, 110, '#fff', 13) + circ(cx, cy + 48, 26, RED) + f'<rect x="{cx - 6}" y="{cy - 20}" width="12" height="60" fill="{RED}"/>' + sun(cx - 76, cy - 20, 20) + ''.join(thin(round(cx + 76 - 24 * math.cos(j * math.pi / 3)), round(cy - 20 - 24 * math.sin(j * math.pi / 3)), round(cx + 76 + 24 * math.cos(j * math.pi / 3)), round(cy - 20 + 24 * math.sin(j * math.pi / 3)), BLUE, 5) for j in range(3))
        if k == 5: b += path(f'M{cx - 100},{cy + 70} C{cx - 100},{cy - 60} {cx - 30},{cy - 90} {cx + 20},{cy - 70} C{cx + 90},{cy - 60} {cx + 100},{cy + 20} {cx + 100},{cy + 70}Z', '#9aa3b0') + path(f'M{cx - 50},{cy + 70} C{cx - 50},{cy - 30} {cx + 50},{cy - 30} {cx + 50},{cy + 70}Z', INK) + circ(cx - 17, cy + 28, 12, '#fff') + circ(cx + 17, cy + 28, 12, '#fff') + dot(cx - 14, cy + 28, 5) + dot(cx + 20, cy + 28, 5)
    return b


def humpcut():
    b = under(520, SAND) + g(camel(cut=True), 330, 300, 1.35)
    b += ''.join(el(330 + x * 1.35, 300 - 60 * 1.35, 13, 11, '#fff') for x in range(-84, 92, 20))
    return b + big(330, 168, 'fat', 34) + big(560, 92, 'backbone', 30, a='start') + thin(590, 104, 452, 212) + big(40, 92, 'the hump, cut open', 28, a='start') + thin(180, 104, 284, 150)
def humps(): return under(430, SAND) + g(camel('firm'), 170, 290, .86) + g(camel('flop'), 560, 290, .86) + thin(402, 90, 402, 420, '#b9a77c', 4) + rows(190, 500, ('plenty to eat:', 'a tall, firm hump')) + rows(585, 500, ('too little for weeks:', 'small, and flopped over'))
def fats():
    b = under(470, SAND) + g(camel('none', allfat=True), 180, 322, .84) + g(camel(cut=True), 575, 322, .84)
    b += ''.join(arr(*p, w=4) for p in ((120, 372, 112, 396), (186, 376, 186, 400), (250, 372, 258, 396)))
    b += ''.join(arr(*p, w=11) for p in ((500, 340, 462, 400), (560, 340, 548, 414), (610, 340, 618, 414), (480, 280, 420, 262), (676, 262, 722, 226)))
    return b + rows(190, 516, ('fat all around:', 'the heat stays in'), 27) + rows(590, 516, ('fat in one lump:', 'the heat can get out'), 27) + rect(300, 36, 30, 26, FAT, 4) + big(340, 58, 'fat', 26, a='start') + arr(420, 49, 470, 49) + big(482, 58, "her body's heat", 26, a='start')
def temp():
    Y = lambda t: 470 - (t - 33) * 46
    b = rect(110, 50, 660, 420, '#fff', 4) + ''.join(f'<rect x="{x}" y="52" width="{w}" height="416" fill="#dfe3f1"/>' for x, w in ((500, 210),))
    for t in (34, 37, 41): b += thin(112, Y(t), 768, Y(t), '#c9cbd6', 2) + big(98, Y(t) + 9, f'{t}°', 26, a='end')
    b += path(f'M140,{Y(34)} C260,{Y(35)} 330,{Y(41)} 440,{Y(41)} C540,{Y(41)} 600,{Y(34.6)} 740,{Y(34)}', w=9, col='#d9742b') + dashed([(116, Y(37)), (764, Y(37))], BLUE, 6)
    b += circ(140, Y(34), 10, '#d9742b') + circ(440, Y(41), 10, '#d9742b')
    return b + big(226, 108, 'a thirsty camel', 28, '#b3561a') + big(250, Y(37) - 14, 'you', 28, BLUE) + big(606, 440, 'night', 27) + ''.join(big(x, 506, s, 25) for x, s in ((150, 'morning'), (290, 'noon'), (445, 'evening'), (730, 'morning'))) + big(440, 566, "the body's temperature, in degrees Celsius", 26)
def nose():
    b = path('M70,560 C60,330 120,140 300,110 C420,92 560,170 680,250 C730,290 720,350 660,360 C560,372 470,380 400,430 C360,460 350,520 350,560Z', TAN) + el(210, 110, 26, 56, TAN, -24) + circ(330, 200, 22, '#fff') + dot(334, 202, 12)
    b += path('M330,440 C340,330 430,290 520,270 L690,292 L690,318 C600,330 540,330 480,344 C430,360 390,390 384,452Z', '#fde5dc')
    b += ''.join(path(f'M{440 + k * 52},{322 - k * 7} q12,-20 24,-4 q12,18 26,-4', w=6, col='#c9685c') for k in range(4))
    b += ''.join(dot(x, y, 7, BLUE) for x, y in ((448, 298), (476, 326), (500, 286), (528, 316), (552, 276), (580, 308), (606, 282), (632, 304)))
    b += arr(360, 520, 366, 440, '#7a7f92') + arr(700, 306, 772, 306, '#7a7f92') + rows(600, 476, ('the breath comes up', 'from her lungs'), 25, a='middle') + thin(462, 484, 378, 490)
    return b + rows(600, 62, ('drops of water stay on', 'the cool, folded walls'), 25) + thin(590, 104, 556, 262) + rows(690, 400, ('drier air', 'goes out'), 25)
def bottles():
    b = ''
    for k in range(50):
        x, y = 62 + k % 10 * 70, 34 + k // 10 * 100
        b += rect(x, y + 20, 38, 66, '#9fd4f2', 8) + rect(x + 11, y + 6, 16, 16, '#dff1fb', 2) + rect(x + 9, y, 20, 9, BLUE, 2)
    return b + big(400, 576, '50 bottles of 2 litres = 100 litres', 30)
def feet():
    b = path('M-10,340 L150,340 L160,440 L240,440 L250,340 L560,340 C570,352 690,352 700,340 L810,340 L810,620 L-10,620Z', SAND)
    b += rect(168, 190, 64, 250, TAN, 6) + rect(540, 190, 180, 160, TAN, 10)
    b += rect(120, 120, 160, 70, '#8c93a8', 10) + rect(550, 120, 160, 70, '#8c93a8', 10) + big(200, 165, '150 kg', 30, '#fff') + big(630, 165, '150 kg', 30, '#fff')
    b += arr(200, 452, 200, 545, w=20) + ''.join(arr(x, 360, x, 404, w=8) for x in (560, 595, 630, 665, 700))
    return b + big(200, 90, 'narrow foot', 30) + big(630, 90, 'wide foot', 30) + rows(630, 450, ('each patch of sand', 'gets a small push')) + rows(330, 500, ('one patch', 'gets it all'), a='middle')
def clay():
    b = under(380, '#a8714c') + ''.join(path(f'M{x},{y} q40,-12 80,0', w=5, col='#e6c6ad') for x, y in ((30, 410), (300, 450), (620, 412), (120, 500), (500, 520)))
    b += tube('M170,140 L150,290', 54, TAN) + path('M84,372 C80,310 110,280 160,280 C220,280 262,320 262,372Z', DARK) + el(246, 358, 14, 10, '#6c4a26')
    b += ''.join(thin(40 - k * 8, 330 + k * 16, 76, 330 + k * 16, '#fff', 6) for k in range(3)) + arr(280, 340, 370, 340, w=10)
    b += tube('M600,130 L604,290', 30, '#8a7f78') + path('M566,290 L644,290 L664,404 L608,392 L552,404Z', '#3a3540') + thin(608, 300, 608, 390, '#8d8794', 5)
    return b + rows(180, 48, ("a camel's soft pad", 'slides'), 28) + rows(610, 48, ("a goat's hard hoof", 'digs in its edge'), 28) + big(400, 570, 'wet clay', 30, '#fff')
def squares():
    b = rect(110, 260, 110, 110, TAN, 2) + ''.join(rect(460 + i * 110, 205 + j * 110, 110, 110, TAN, 2) for i in (0, 1) for j in (0, 1))
    b += arr(165, 100, 165, 250, w=26) + ''.join(arr(515 + i * 110, 250 + j * 110, 515 + i * 110, 300 + j * 110, w=7) for i in (0, 1) for j in (0, 1))
    return b + big(165, 412, '1 cm', 28) + big(570, 466, '2 cm', 28) + big(66, 324, '1 cm', 26) + big(720, 324, '2 cm', 26) + rows(165, 500, ('1 patch', 'takes the whole push'), 28) + rows(570, 520, ('4 patches,', 'a quarter of the push for each'), 26) + big(570, 150, 'the same weight', 28) + big(165, 74, 'the weight', 28)
def bark(x, w): return rect(x, -10, w, 620, WOOD, 0) + ''.join(thin(x + 24 + j * 40, 20 + (j * 97) % 90, x + 24 + j * 40, 560 - (j * 61) % 120, '#6f4728', 4) for j in range(int(w / 42)))
def clings():
    b = bg('#e3f0d8') + bark(60, 220) + g(pecker(), 280, 320, 1.6)
    b += rows(150, 50, ('straight,', 'hard beak'), 28, '#fff') + thin(206, 92, 262, 140, '#fff') + big(614, 232, 'two toes up', 28) + thin(528, 222, 290, 262) + big(620, 400, 'two toes down', 28) + thin(516, 392, 290, 436)
    return b + rows(600, 520, ('stiff tail, pressed', 'on the trunk'), 28) + thin(470, 520, 318, 570)
def tunnel():
    b = bg('#e3f0d8') + rect(-10, -10, 400, 620, '#d6ab78', 0) + rect(330, -10, 60, 250, WOOD, 0) + rect(330, 300, 60, 320, WOOD, 0) + path('M394,244 L330,256 C250,262 160,240 96,290 C74,316 104,340 130,318 C190,280 260,290 330,286 L394,296Z', '#5b3a22', 0)
    b += f'<rect x="384" y="246" width="12" height="48" fill="#e3f0d8"/>' + el(112, 304, 24, 15, '#f7ecd0', -30) + line([(104, 296), (110, 312)], 3) + line([(116, 290), (122, 306)], 3)
    b += path('M470,272 C380,270 300,268 240,266 C200,264 160,272 136,292', w=7, col='#e0607a') + ''.join(thin(x, y, x + 9, y - 9, '#e0607a', 4) + thin(x, y, x + 11, y + 6, '#e0607a', 4) for x, y in ((142, 288), (158, 280)))
    b += g(path('M36,-112 C40,-146 84,-150 92,-116 C130,-60 130,0 120,60 L30,60 C40,0 50,-40 44,-84Z', '#f6f0e2') + path('M50,-138 C70,-164 104,-160 118,-142 C108,-138 98,-128 92,-116 C84,-132 66,-140 50,-138Z', RED) + path('M40,-112 C56,-116 76,-112 92,-98 L90,-88 C74,-100 56,-104 38,-102Z', '#25222b') + dot(60, -120, 6) + poly([(38, -116), (-8, -110), (38, -106)], '#6c6f7d') + poly([(40, -98), (-4, -101), (40, -90)], '#6c6f7d'), 430, 560, 2.7)
    return b + big(160, 380, 'an insect', 28) + thin(140, 352, 118, 324) + big(180, 200, 'her tongue', 28) + thin(190, 210, 220, 262) + big(200, 560, 'inside the wood', 28) + big(560, 70, 'beak', 28) + thin(540, 82, 480, 252)
def skull():
    b = path('M250,300 C250,170 420,130 510,200 C560,240 570,290 560,330 C550,400 440,430 340,400 C290,386 252,350 250,300Z', '#f4ead2')
    b = poly([(540, 262), (760, 312), (546, 322)], '#8c90a0') + poly([(530, 334), (742, 322), (540, 362)], '#8c90a0') + b + circ(470, 264, 44, '#4a4358')
    b += path('M782,318 L560,328 C480,350 420,440 320,422 C220,400 200,280 250,200 C310,120 430,106 510,160 C550,188 570,220 580,258', w=10, col=RED)
    b += el(588, 274, 10, 6, INK)
    return b + rows(680, 420, ('the tip of', 'the tongue'), 27) + thin(700, 394, 774, 332) + big(660, 196, 'nostril', 27) + thin(640, 206, 594, 264) + rows(120, 210, ('around', 'the back'), 27) + big(400, 82, 'over the top', 27) + big(330, 486, 'under the jaw', 27) + big(400, 560, 'red: the tongue and its long bones', 28, RED)
def heads():
    b = ''
    for k, t in enumerate((('a cushion', 'soaks it up'), ('a stiff hammer', 'hits hard'), ('a small, light brain', 'is pushed less'))):
        x = 14 + k * 260; b += rect(x, 40, 252, 420, '#fff', 14) + rows(x + 126, 510, t, 25, gap=36); cx = x + 152
        sk = lambda s, cy, br: g(poly([(-52, -12), (-130, 6), (-52, 20)], '#8c90a0') + el(0, 0, 66, 54, '#f4ead2') + br, cx, cy, s)
        if k == 0: b += sk(1, 240, rect(-66, -30, 24, 60, '#f2b6c4', 10) + ''.join(dot(-54, y, 4, '#fff') for y in (-18, -2, 14)) + el(16, -4, 32, 26, '#f29ab0')) + big(x + 126, 360, 'spongy bone', 24) + thin(x + 112, 336, x + 100, 274)
        if k == 1: b += sk(1, 170, el(8, -4, 34, 28, '#f29ab0')) + rect(x + 120, 330, 18, 110, WOOD, 4) + rect(x + 74, 290, 120, 48, '#8c90a0', 6)
        if k == 2: b += sk(.8, 140, el(8, -4, 34, 28, '#f29ab0')) + el(x + 126, 320, 92, 74, '#f29ab0') + ''.join(path(f'M{x + 60 + j * 44},{290 + j % 2 * 20} q22,-26 40,0', w=4) for j in range(3)) + big(x + 126, 218, "a woodpecker's", 23) + big(x + 126, 436, "a human's", 23)
    return b
def squeeze():
    b = bg('#4f9ac4') + path('M330,-10 L470,-10 C480,120 450,200 440,262 L350,262 C360,180 330,120 330,-10Z', '#8a7568') + path('M350,338 L440,338 C460,430 480,520 470,610 L320,610 C330,520 350,420 350,338Z', '#8a7568')
    for k, (ex, ey) in enumerate(((60, 120), (40, 200), (30, 280), (40, 360), (70, 440), (120, 500))): b += tube(f'M360,{286 + k * 5} C280,{286 + k * 5} 200,{300 + (ey - 300) * .5:.0f} {ex},{ey}', 15, OCT)
    b += path('M330,272 C400,262 430,268 470,250 C520,170 690,170 700,300 C690,430 520,430 470,352 C430,330 400,338 330,328 C312,312 312,288 330,272Z', OCT) + circ(512, 268, 17, '#fff') + el(512, 268, 10, 5, INK)
    b += path('M372,282 C392,276 402,290 400,300 C398,316 384,320 370,316 C380,306 380,294 372,282Z', INK)
    return b + big(600, 480, 'her beak', 30, '#fff') + thin(540, 462, 404, 314, '#fff', 4) + big(600, 62, 'her soft body', 30, '#fff') + thin(600, 76, 600, 196, '#fff', 4) + big(160, 62, 'her arms', 30, '#fff') + thin(150, 76, 110, 140, '#fff', 4)
def breathe():
    b = bg('#d5ebf5') + thin(400, 20, 400, 580, '#8fb7cb', 4)
    for k in (0, 1):
        x = 30 + k * 400; w = 1 if k == 0 else .72
        b += ''.join(tube(f'M{x + 70},{300 + j * 8} C{x + 50},{360 + j * 10} {x + 20 + j * 22},420 {x + 14 + j * 24},470', 13, OCT) for j in range(5))
        b += f'<g transform="translate({x + 200} 250) scale(1 {w})">' + path('M-90,-40 C-60,-140 130,-140 150,0 C140,110 -40,110 -90,60Z', OCT, 5) + path('M-60,-30 C-36,-106 106,-106 122,0 C112,78 -30,80 -60,40Z', '#bfe3f4') + '</g>'
        b += circ(x + 90, 262, 42, OCT) + circ(x + 84, 250, 13, '#fff') + el(x + 84, 250, 8, 4, INK)
        b += ''.join(path(f'M{x + 190 + j * 24},{216 + k * 10} q14,{34 - k * 8} 0,{64 - k * 12}', w=6, col='#c0507a') for j in range(5)) + poly([(x + 120, 300), (x + 150, 312), (x + 118, 346), (x + 96, 330)], '#f3b08c')
    b += arr(100, 120, 176, 190, BLUE, 9) + arr(530, 340, 490, 404, BLUE, 11) + big(84, 104, 'water in', 27, BLUE) + big(620, 430, 'water out', 27, BLUE) + thin(560, 420, 522, 384, BLUE, 3)
    b += arr(640, 70, 640, 126, '#7a4030', 7) + arr(640, 400, 640, 346, '#7a4030', 7)
    return b + big(300, 420, 'gills', 27) + thin(292, 394, 282, 290) + big(300, 70, 'the mantle', 27) + thin(290, 82, 280, 134) + big(660, 54, 'it squeezes', 27) + rows(200, 530, ('1. The mantle gets wide.',), 27) + rows(600, 530, ('2. The mantle squeezes.',), 27)
def jet():
    b = bg('#4f9ac4') + g(octo(), 420, 270, 1.25) + ''.join(el(440 - j * 34, 362 + j * 22, 26 + j * 5, 11, '#dff3fc', -32) for j in range(5)) + arr(400, 430, 190, 560, '#fff', 12)
    return b + arr(700, 220, 785, 200, '#ffd84a', 14) + big(630, 110, 'she goes this way', 28, '#fff') + big(560, 572, 'the jet of water goes this way', 28, '#fff') + big(640, 400, 'funnel', 28, '#fff') + thin(584, 392, 514, 340, '#fff', 4) + big(620, 260, 'mantle', 28)
def hearts():
    H = lambda x, y, s: g(path('M0,30 C-50,-4 -30,-40 0,-18 C30,-40 50,-4 0,30Z', '#4a7fc0'), x, y, s)
    b = rect(290, 480, 220, 84, '#f6c9ae', 30) + big(400, 532, 'her body', 29)
    for sx in (-1, 1):
        X = lambda v: 400 + sx * v
        b += path(f'M{X(112)},522 C{X(250)},510 {X(280)},460 {X(280)},420', w=9, col='#8fa6c8') + H(X(280), 380, 1.5) + arr(X(280), 330, X(280), 262, '#8fa6c8', 9)
        b += ''.join(path(f'M{X(240)},{160 + j * 20} q{sx * 40},-14 {sx * 80},0', w=7, col='#c0507a') for j in range(5)) + arr(X(230), 190, X(72), 196, BLUE, 9)
    b += H(400, 196, 2.4) + arr(400, 282, 400, 470, BLUE, 11)
    return b + big(400, 92, 'the bigger heart', 28) + big(120, 120, 'a gill', 27) + big(680, 120, 'a gill', 27) + big(174, 388, 'a small heart', 25, a='start') + big(626, 388, 'a small heart', 25, a='end') + big(418, 446, 'with oxygen', 25, BLUE, 'start')
def nerves():
    b = bg('#d5ebf5')
    for k in range(8):
        e = 60 + k * 97; b += tube(f'M{358 + k * 12},210 C{340 + k * 17},280 {e + (400 - e) * .2:.0f},260 {e},360', 18, OCT) + ''.join(dot(round(e + (400 - e) * t * t * .9), round(360 - 150 * t + 20 * t), 4, '#ffe9a8') for t in (.05, .2, .35))
    b += path('M330,210 C300,60 500,60 470,210 C450,240 350,240 330,210Z', OCT) + circ(366, 196, 14, '#fff') + circ(434, 196, 14, '#fff') + dot(366, 196, 7) + dot(434, 196, 7) + el(400, 160, 34, 20, '#ffe9a8')
    b += rect(40, 430, 226, 80, '#ffe9a8', 10) + rect(286, 430, 226, 80, '#f0a582', 10) + rect(532, 430, 226, 80, '#f0a582', 10)
    return b + big(153, 480, 'brain and eyes', 26) + big(399, 480, 'arms', 28) + big(645, 480, 'arms', 28) + big(400, 560, 'each box: about one third of her nerve cells', 27) + big(600, 130, 'brain', 27) + thin(560, 124, 436, 156)
def sacs():
    P = [(90, 130), (210, 200), (300, 110), (120, 290), (260, 320)]; C = ('#7a3b22', '#e8b62c', '#c8402f', '#7a3b22', '#e8b62c'); b = ''
    for k in (0, 1):
        ox = 14 + k * 396; b += rect(ox, 50, 376, 370, '#f6e3d6', 16)
        for (x, y), c in zip(P, C):
            x += ox - 10
            for j in range(6):
                a = j * math.pi / 3 + .4; r0, r1 = (44, 62) if k == 0 else (9, 52)
                b += thin(round(x + r0 * math.cos(a)), round(y + r0 * math.sin(a)), round(x + r1 * math.cos(a)), round(y + r1 * math.sin(a)), '#9c8b9a', 5)
            b += circ(x, y, 44 if k == 0 else 8, c)
    return b + rows(202, 470, ('the muscles pull:', 'big spots of colour'), 28, gap=38) + rows(598, 470, ('the muscles let go:', 'only small dots'), 28, gap=38) + big(400, 570, 'grey lines: the tiny muscles around each bag', 25)
def table(cols, rws, xs, y0=60, rh=100, size=25):
    b = rect(16, 16, 768, 568, PAPER, 12)
    b += ''.join(big(xs[i] + 14, y0, c, size + 1, TEAL, 'start') for i, c in enumerate(cols)) + thin(18, y0 + 24, 782, y0 + 24)
    for k, r in enumerate(rws):
        y = y0 + 24 + k * rh
        b += ''.join(rows(xs[i] + 14, y + rh / 2 + 9 - (len(c) - 1) * 15, c, size, a='start', gap=31) for i, c in enumerate(r)) + (thin(18, y + rh, 782, y + rh, '#b9b3a4', 2) if k < len(rws) - 1 else '')
    return b + ''.join(thin(x, 18, x, 582, '#b9b3a4', 2) for x in xs[1:])
def prices(): return table(('the part', 'what it gives', 'what it costs'), ((("camel's", 'wide foot'), ("doesn't sink", 'in sand'), ('slips on', 'wet clay')), (("woodpecker's", 'beak'), ('opens', 'hard wood'), ('needs places with', 'old trees')), (("octopus's", 'soft body'), ('hides in', 'any crack'), ('no armour, and', 'she tires soon')), (("your upright", 'back'), ('hands are', 'free'), ('it can', 'ache'))), (16, 250, 500), rh=122, size=27)
def teeth():
    b = ''
    for k, (n, f) in enumerate((('a cow', 'grass'), ('a tiger', 'meat'), ('a human', 'plants and animals'))):
        y = 24 + k * 192; b += rect(20, y, 760, 176, '#fff', 14) + big(50, y + 76, n, 32, a='start') + big(50, y + 116, f, 25, TEAL, 'start') + f'<rect x="330" y="{y + 20}" width="420" height="46" rx="10" fill="#f0a3a3" stroke="{INK}" stroke-width="4"/>'
        T = y + 60
        if k == 0: b += ''.join(path(f'M{400 + j * 56},{T} l0,42 q13,16 26,0 q13,16 26,0 l0,-42Z', '#fff') for j in range(6)) + big(570, y + 156, 'wide and flat: for grinding', 25)
        if k == 1: b += ''.join(poly([(346 + j * 13, T), (359 + j * 13, T), (352 + j * 13, T + 16)], '#fff') for j in range(4)) + path(f'M416,{T} C414,{T + 30} 424,{T + 52} 434,{T + 66} C446,{T + 44} 452,{T + 24} 450,{T}Z', '#fff') + ''.join(path(f'M{500 + j * 76},{T} l0,18 l20,22 l16,-14 l18,16 l16,-20 l0,-22Z', '#fff') for j in range(3)) + big(560, y + 156, 'pointed, and sharp like blades', 25)
        if k == 2: b += ''.join(rect(346 + j * 34, T, 31, 38, '#fff', 5) for j in range(2)) + poly([(418, T), (450, T), (444, T + 30), (434, T + 42), (424, T + 30)], '#fff') + ''.join(path(f'M{462 + j * 56},{T} l0,28 q12,14 25,2 q13,12 26,-2 l0,-28Z', '#fff') for j in range(5)) + big(550, y + 156, 'thin, pointed and wide ones', 25)
    return b
def eyes():
    b = ''
    for k, n in enumerate(('a human eye', 'an octopus eye')):
        cx = 205 + k * 395; cy = 260; b += circ(cx, cy, 140, '#fff') + big(cx, 62, n, 31)
        arc = lambda r, d0, d1: f'M{cx + r * math.cos(math.radians(d0)):.0f},{cy + r * math.sin(math.radians(d0)):.0f} A{r},{r} 0 0 1 {cx + r * math.cos(math.radians(d1)):.0f},{cy + r * math.sin(math.radians(d1)):.0f}'
        R, N = (126, 108) if k == 0 else (116, 131)
        if k == 0: b += path(arc(R, -75, 8), w=14, col=RED) + path(arc(R, 26, 75), w=14, col=RED) + path(arc(N, -72, 14), w=7, col='#e5a800') + path(arc(N, 20, 72), w=7, col='#e5a800') + tube(f'M{cx + 104},{cy + 32} L{cx + 166},{cy + 50}', 10, '#f6c744')
        else: b += path(arc(R, -75, 75), w=14, col=RED) + path(arc(N, -72, 72), w=7, col='#e5a800') + tube(f'M{cx + 132},{cy + 40} L{cx + 172},{cy + 54}', 10, '#f6c744')
        b += (el(cx - 92, cy, 20, 44, '#bfe3f4') if k == 0 else circ(cx - 84, cy, 34, '#bfe3f4')) + arr(cx - 198, cy, cx - 130, cy, '#d99a00', 8) + big(cx - 170, cy - 24, 'light', 24) * (k == 0) + big(cx - 30, cy - 60, 'lens', 26)
    b += rows(205, 450, ('The nerves run in front.', 'Blind spot where they go out.'), 25) + thin(300, 424, 314, 312) + rows(600, 450, ('The nerves run behind.', 'No blind spot.'), 25)
    return b + rect(130, 536, 34, 18, RED, 3) + big(174, 556, 'cells that sense light', 25, a='start') + rect(520, 536, 34, 18, '#f6c744', 3) + big(564, 556, 'nerves', 25, a='start')
def wings():
    B = lambda p, w=11: path(p, w=w + 6, col=INK) + path(p, w=w, col='#fff')
    b = thin(400, 30, 400, 570, '#d8cba6', 4) + big(200, 62, "a bird's wing", 31) + big(600, 62, "a bat's wing", 31)
    for j in range(9): b += el(round(100 + j * 26), round(330 - (8 - j) * 3 + j * 4), 20, 120 - abs(j - 7) * 5, '#9db7cf', -4 - j * 5)
    b += path('M40,250 C90,180 260,150 360,220 C340,262 160,262 60,290Z', '#6f93b5') + B('M56,262 L140,206 L250,236 L340,216') + circ(140, 206, 8, '#fff') + circ(250, 236, 8, '#fff')
    b += path('M430,270 L510,196 L620,230 C660,160 720,150 784,190 C770,290 772,360 760,440 C730,400 700,400 680,470 C650,410 610,420 590,480 C560,420 500,420 440,440Z', '#c9a48e')
    b += B('M436,268 L512,200 L618,232') + ''.join(B(p, 6) for p in ('M618,232 C670,180 720,164 776,192', 'M618,232 C690,240 740,330 758,430', 'M618,232 C660,290 680,380 680,458', 'M618,232 C620,310 600,400 592,466')) + B('M618,232 L612,196', 6) + circ(512, 200, 8, '#fff') + circ(618, 232, 8, '#fff')
    return b + rows(200, 530, ('long feathers', 'grow from the arm'), 27) + rows(600, 530, ('thin skin between', 'four long fingers'), 27)
def gens():
    R = ((0, 1, 0, 2, 0), (1, 0, 2, 0, 1), (1, 2, 1, 2, 0), (2, 2, 1, 2, 2)); b = ''
    for r, row in enumerate(R):
        y = 90 + r * 128; b += big(28, y + 6, ('long ago', 'later', 'later still', 'today')[r], 27, a='start')
        if r: b += arr(110, y - 78, 110, y - 34, '#8c90a0', 6)
        for c, k in enumerate(row):
            x = 270 + c * 112; rx = (20, 31, 44)[k]
            b += tube(f'M{x},{y - 52} L{x},{y}', 18, TAN) + el(x, y + 22, rx, 20, (TAN, '#e3b04a', '#e8893a')[k]) + thin(x, y + 24, x, y + 40, INK, 3)
    return b + ''.join(el(190 + j * 200, 572, (20, 31, 44)[j], 16, (TAN, '#e3b04a', '#e8893a')[j]) + big(246 + j * 200, 581, ('narrow', 'wider', 'wide')[j], 25, a='start') for j in range(3))
def claim():
    b = ''
    for k, (t, c, l) in enumerate((('claim', '#cfe8f5', ("The hump is not a tank of water.",)), ('evidence', '#ffe9a8', ('The camel lost about 150 kg of water.', 'Her hump holds only about 30 kg, and it is fat.')), ('reasoning', '#d3ebc8', ('That is far more than fits in a hump.', 'So the water came from her whole body.')))):
        y = 20 + k * 196; b += rect(20, y, 760, 152, c, 16) + big(48, y + 44, t, 32, TEAL, 'start') + rows(48, y + 88 + (k == 0) * 8, l, 29, a='start', gap=38) + (arr(400, y + 156, 400, y + 192, INK, 7) if k < 2 else '')
    return b


def blockset(x, y, kind, s=1, letter=''):  # a steel katori with an ice block
    ice = poly([(-34, 0), (-28, -74), (28, -74), (34, 0)], '#cfeaf8'); pad = ''.join(rect(-38, -94 + j * 9, 76, 11, '#f0c9a0', 5) for j in range(3))
    if kind == 'B': ice = path('M-44,2 C-50,-50 -40,-84 0,-88 C40,-84 50,-50 44,2Z', '#f0c9a0') + path('M-24,-70 C-10,-50 -20,-20 -28,0 M10,-80 C14,-50 24,-30 22,0', w=3) + poly([(-20, -104), (0, -88), (20, -104), (14, -84), (-14, -84)], '#f0c9a0')
    return g(ice + (pad if kind == 'C' else '') + path('M-70,-10 L70,-10 C64,34 30,44 0,44 C-30,44 -64,34 -70,-10Z', '#c4ccd6') + (big(0, 26, letter, 28) if letter else ''), x, y, s)
def tumbler(x, y, s=1): return g(poly([(-50, -130), (50, -130), (42, 0), (-42, 0)], '#c4ccd6') + el(0, -130, 50, 12, '#9fd4f2') + thin(-28, -100, -24, -30, '#fff', 6), x, y, s)
def hand(x, y, s=1, fl=1): return f'<g transform="translate({x} {y}) scale({s * fl} {s})">' + tube('M0,0 L44,6', 14, SKIN) + path('M36,-14 C60,-26 92,-20 96,6 C94,30 60,34 40,22Z', SKIN) + rect(90, -22, 50, 48, '#f0932b', 6) + '</g>'
def dough(y=330, h=90): return rect(50, y + h - 6, 700, 34, '#9aa3b4', 8) + rect(80, y, 640, h, '#e9cf9a', 12)
def need(items):  # the things needed, laid out with their names
    b = ''; n = len(items); cols = 3 if n > 4 else n; rws = math.ceil(n / cols); w = 780 / cols; h = 590 / rws
    for k, (lab, f) in enumerate(items):
        cx = 10 + w * (k % cols + .5); cy = 5 + h * (k // cols) + h * .42; b += g(f, cx, cy) + rows(cx, cy + h * .36, lab, 23, gap=27)
    return b
RULER = rect(-90, -18, 180, 36, '#f6d878', 4) + ''.join(thin(-80 + j * 16, -18, -80 + j * 16, -4 + (j % 5 == 0) * 8, INK, 2) for j in range(11))
PENCIL = g(rect(-80, -9, 130, 18, '#f2b632', 2) + poly([(50, -9), (82, 0), (50, 9)], '#f3d9b0') + poly([(70, -3.5), (82, 0), (70, 3.5)], INK), 0, 0, 1, -20)
CUP = poly([(-32, -46), (32, -46), (24, 40), (-24, 40)], '#dff1fb') + f'<polygon points="-28,-16 28,-16 23,38 -23,38" fill="#9fd4f2"/>'
BOWL = path('M-52,-14 L52,-14 C48,20 24,28 0,28 C-24,28 -48,20 -52,-14Z', '#c4ccd6')
CLOTH = rect(-52, -40, 104, 80, '#f0c9a0', 4) + ''.join(thin(-44, -24 + j * 24, 44, -24 + j * 24, '#d99a62', 3) for j in range(3))
BALL = circ(0, 0, 42, '#4a7fc0') + el(-14, -14, 10, 7, '#fff'); DBALL = circ(0, 0, 42, '#e9cf9a')
SCISS = circ(-40, 24, 18, 'none') + circ(-40, -24, 18, 'none') + thin(-24, 16, 66, -24, '#8c90a0', 11) + thin(-24, -16, 66, 24, '#8c90a0', 11)
TUBE = rect(-80, -16, 160, 32, '#fdfaf0', 16); RAIS = ''.join(el(x, y, 15, 10, '#6b3a2a', 15) for x, y in ((-40, 0), (-8, -18), (26, -4), (-12, 18), (30, 22)))
FORK = rect(-80, -6, 110, 12, '#c4ccd6', 5) + ''.join(rect(28, -18 + j * 12, 54, 7, '#c4ccd6', 2) for j in range(4)) + rect(22, -18, 12, 43, '#c4ccd6', 4)
SPOON = rect(-80, -6, 110, 12, '#c4ccd6', 5) + el(54, 0, 32, 20, '#c4ccd6')
CLIP = path('M-80,0 L60,0 q16,-2 10,-16', w=6, col='#7a7f92'); STICK = rect(-80, -8, 150, 16, '#e0b878', 8) + rect(30, -12, 44, 24, '#dff1fb', 4)
TIMER = clock(0, 0, 46, .16)
TOOLS = ((('fork',), FORK), (('pencil',), PENCIL), (('spoon',), SPOON), (('bent paper clip',), CLIP), (('stick with tape,', 'sticky side out'), STICK))
def watchtable():  # the notebook table for twelve minutes at the window, still empty
    b = bg(TAN) + rect(40, 30, 720, 540, PAPER, 10) + rect(40, 30, 46, 540, WOOD, 8) + big(425, 90, 'my notebook', 32)
    for k, l in enumerate((('how she', 'moves'), ('how she', 'eats'), ('when she', 'rests'))): b += rect(110 + k * 210, 120, 210, 96, '#f2d77a', 2) + rows(215 + k * 210, 160, l, 28) + rect(110 + k * 210, 216, 210, 250, '#fff', 2)
    return b + g(PENCIL, 620, 520, 1.1)

def needs(k):
    if k == 'e1': return need(((('3 plastic cups', 'of water, to freeze'), g(CUP, -66, 0, .8) + g(CUP, 0, 0, .8) + g(CUP, 66, 0, .8)), (('3 steel katoris',), g(BOWL, -52, -24, .8) + g(BOWL, 52, -24, .8) + g(BOWL, 0, 26, .8)), (('2 cloths of', 'the same size'), g(CLOTH, -40, -14) + g(CLOTH, 40, 14)), (('a tall, narrow glass',), rect(-26, -66, 52, 130, '#e8f5fb', 6)), (('a ruler',), RULER), (('a timer, a pencil', 'and your table'), g(TIMER, -60, 0, .9) + g(PENCIL, 50, 0, .7) + rect(18, 20, 66, 40, '#fff', 3))))
    if k == 'e2': return need(((('soft dough', 'and a tray'), rect(-96, 6, 192, 34, '#9aa3b4', 8) + el(0, -6, 70, 34, '#e9cf9a')), (('a rolling pin',), rect(-62, -18, 124, 36, '#d9a860', 12) + rect(-92, -8, 30, 16, WOOD, 6) + rect(62, -8, 30, 16, WOOD, 6)), (('a tumbler with', '300 ml of water'), tumbler(0, 62, .95)), (('a bottle cap',), rect(-26, -14, 52, 28, '#3f6fb0', 6)), (('a plate',), el(0, 0, 96, 34, '#dfe4ea') + el(0, -3, 62, 20, '#f2f5f8')), (('spoon, ruler, toothpick,', 'pencil and your table'), g(SPOON, -30, -46, .8) + g(RULER, 0, 0, .8) + thin(-80, 40, -30, 40, '#b98542', 5) + g(PENCIL, 42, 46, .6))))
    if k == 'a1': return need(((('stiff cardboard',), rect(-90, -62, 180, 124, '#c9975c', 4)), (('ruler, pencil', 'and scissors'), g(RULER, 0, -46, .9) + g(PENCIL, -36, 18, .7) + g(SCISS, 56, 24, .7)), (('soft dough',), el(0, 6, 78, 46, '#e9cf9a')), (('a marble',), circ(0, 0, 18, '#4fa37a') + el(-5, -6, 5, 3, '#fff')), (('a hard ball',), BALL)))
    return need(((('a paper tube', 'closed at one end'), TUBE), (('5 raisins',), RAIS)) + TOOLS[:4] + ((('stick with tape',), STICK), (('a timer',), TIMER)))
def grid(heads, left, x0=230):
    n = len(heads); w = (784 - x0) / n; rh = min(110, 440 / len(left)); b = rect(16, 30, 768, 92 + rh * len(left), PAPER, 10) + thin(18, 122, 782, 122)
    b += ''.join(rows(x0 + w * (i + .5), 84 - (len(h) - 1) * 15, h, 24, TEAL, gap=30) + thin(x0 + w * i, 32, x0 + w * i, 120 + rh * len(left)) for i, h in enumerate(heads))
    return b + ''.join(big(36, 122 + rh * (k + .5) + 9, l, 27, a='start') + (thin(18, 122 + rh * (k + 1), 782, 122 + rh * (k + 1), '#b9b3a4', 2) if k < len(left) - 1 else '') for k, l in enumerate(left)) + (g(PENCIL, 690, 540, .9) if len(left) < 4 else '')
def measure():
    b = thin(400, 20, 400, 580, '#d8cba6', 4) + rect(20, 400, 360, 90, '#e9cf9a', 8) + rect(420, 300, 360, 190, '#e9cf9a', 8)
    b += rect(168, 384, 64, 22, '#3f6fb0', 4) + tumbler(200, 384, 1.3) + hand(252, 290, .9)
    b += path('M520,298 L524,390 Q600,420 676,390 L680,298Z', CREAM) + thin(600, 210, 600, 404, '#b98542', 8) + rect(470, 282, 260, 16, '#f2b632', 3) + poly([(730, 282), (764, 290), (730, 298)], '#f3d9b0') + tube('M690,214 C660,214 640,240 612,268', 15, SKIN) + tube('M690,214 C660,190 630,226 592,262', 15, SKIN) + path('M680,190 C720,176 760,190 764,214 C760,240 712,244 684,232Z', SKIN)
    return b + big(200, 70, '30 seconds', 30) + big(200, 550, 'the cap on the dough', 26) + big(600, 70, 'how deep is it?', 30) + big(500, 200, 'toothpick', 25) + thin(540, 210, 594, 232) + big(480, 262, 'pencil', 25) + big(600, 550, 'the dough, cut open', 26)
def ontop(): return dough() + tumbler(400, 338, 1.5) + hand(460, 230, 1) + big(400, 70, 'the tumbler stands straight on the dough', 29) + big(400, 530, '30 seconds', 30)
def shawl():
    def kid(x, lump):
        b = rect(-26, 150, 20, 90, '#5a4f7a', 4) + rect(6, 150, 20, 90, '#5a4f7a', 4) + rect(-42, 30, 84, 130, '#f0932b', 18) + tube('M-38,50 C-62,80 -60,110 -54,130', 16, SKIN) + tube('M38,50 C62,80 60,110 54,130', 16, SKIN)
        if lump: b += path('M28,34 C80,30 92,100 42,118Z', '#b5443c') + path('M44,46 C66,60 66,90 48,106', w=3) + thin(-30, 40, 36, 50, '#b5443c', 8)
        else: b += path('M-38,18 C-80,40 -86,150 -70,196 L70,196 C86,150 80,40 38,18 C20,36 -20,36 -38,18Z', '#b5443c') + path('M-10,34 C10,90 30,140 34,194', w=4)
        b += circ(0, -18, 46, SKIN) + path('M-48,-14 C-54,-80 54,-80 48,-14 C30,-44 -22,-46 -48,-14Z', '#2b2436') + dot(-15, -14, 5) + dot(15, -14, 5) + path('M-12,6 C-5,14 5,14 12,6', w=3)
        return g(b, x, 190, 1.25)
    return under(486, '#e8d6ae') + kid(200, 0) + kid(590, 1) + big(200, 560, 'the shawl all around', 28) + big(590, 560, 'the same shawl, folded', 28)
def try_tool():
    b = rect(40, 250, 720, 190, '#d9b06a', 12) + rect(150, 300, 420, 84, '#fdfaf0', 40) + f'<rect x="200" y="294" width="34" height="96" fill="#cfe8f5" opacity=".8" stroke="{INK}" stroke-width="3"/><rect x="440" y="294" width="34" height="96" fill="#cfe8f5" opacity=".8" stroke="{INK}" stroke-width="3"/>'
    b += ''.join(el(x, y, 15, 10, '#6b3a2a', 15) for x, y in ((178, 330), (186, 358), (208, 342), (214, 318), (222, 364))) + rect(360, 332, 330, 20, '#f2b632', 2) + poly([(360, 332), (318, 342), (360, 352)], '#f3d9b0') + poly([(332, 338), (318, 342), (332, 346)], INK) + hand(650, 342, 1.1)
    return b + g(TIMER, 400, 146, 1.7) + big(400, 36, '1 minute', 30) + big(190, 500, 'closed end', 27) + big(520, 500, 'open end', 27) + big(400, 560, 'here the tube is drawn as if you could see through it', 24)
def pile():
    b = under(330, '#e0c48e') + ''.join(rect(170 - j * 5, 250 - j * 5, 220, 250, '#fff', 12) for j in range(6)) + big(255, 282, 'Camel', 30) + g(camel(), 246, 376, .46)
    return b + rows(255, 92, ('24 cards in one pile,', 'the animal side up'), 28) + rect(500, 250, 230, 250, PAPER, 6) + big(615, 296, 'points', 29, TEAL) + ''.join(thin(524, 340 + j * 44, 706, 340 + j * 44, '#b9b3a4', 3) for j in range(4)) + g(PENCIL, 640, 540)
def turned():
    b = under(470, '#e0c48e') + rect(50, 60, 400, 380, '#fff', 14) + big(250, 108, 'the back of the card', 28, TEAL) + thin(70, 130, 430, 130) + big(74, 180, 'Problem:', 28, a='start') + ''.join(thin(74, y, 420, y, '#b9b3a4', 5) for y in (214, 246, 346, 378)) + big(74, 310, 'Price:', 28, a='start')
    return b + rect(500, 110, 260, 290, PAPER, 6) + big(630, 156, 'points', 29, TEAL) + big(524, 226, 'Asha', 28, a='start') + big(524, 306, 'Kabir', 28, a='start') + ''.join(thin(x, 200, x, 232, RED, 6) for x in (650, 672)) + thin(650, 280, 650, 312, RED, 6) + thin(516, 250, 744, 250, '#b9b3a4', 2) + rows(400, 530, ('1 point for the problem, 1 point for the price',), 28)
def total():
    b = under(470, '#e0c48e') + rect(50, 90, 320, 330, PAPER, 6) + big(210, 138, 'points', 30, TEAL) + big(80, 214, 'Asha', 29, a='start') + big(80, 304, 'Kabir', 29, a='start') + big(330, 214, '9', 32, RED, 'end') + big(330, 304, '11', 32, RED, 'end')
    return b + rect(450, 90, 290, 330, '#fff', 14) + big(595, 136, 'Elephant', 29) + g(el(0, 0, 76, 52, '#9aa3b0') + circ(74, -28, 34, '#9aa3b0') + tube('M100,-22 C124,10 112,40 122,60', 13, '#9aa3b0') + el(52, -24, 24, 34, '#b6bdc8') + dot(86, -36, 4) + rect(-56, 36, 22, 50, '#9aa3b0', 4) + rect(28, 36, 22, 50, '#9aa3b0', 4), 570, 270) + big(595, 530, 'this one surprised me most', 28) + big(210, 530, 'add up the points', 28)


def hook():
    a = under(430, SAND) + path('M0,430 C140,350 280,350 398,410 L398,600 L0,600Z', SAND) + g(camel(), 180, 262, .8) + sun(330, 70, 28)
    b = '<g transform="translate(400 0)">' + f'<rect width="400" height="600" fill="#c3d3dc"/><rect x="0" y="400" width="410" height="210" fill="#a8714c" stroke="{INK}" stroke-width="4"/>' + ''.join(path(f'M{x},{y} q40,-12 80,0', w=5, col='#e6c6ad') for x, y in ((30, 440), (260, 470), (90, 480))) + g(camel(splay=44), 180, 268, .8) + ''.join(thin(x, y, x - 8, y + 24, '#6e93ab', 4) for x, y in ((50, 60), (130, 30), (210, 70), (300, 40), (360, 110))) + '</g>'
    return a + b + thin(400, 0, 400, 600, INK, 5) + big(200, 540, 'on dry, soft sand', 31) + big(600, 540, 'on wet clay', 31, '#fff')
def summary():
    b = bg('#bfe0ee') + path('M-10,380 C100,290 240,330 330,400 L330,620 L-10,620Z', SAND) + g(camel(), 130, 322, .72) + rect(330, -10, 90, 620, WOOD, 0) + g(pecker(), 420, 270, 1) + rect(560, 220, 250, 400, '#3d86b0', 0) + g(octo(), 672, 420, .5)
    return b + path('M560,620 L560,540 C620,500 720,560 810,520 L810,620Z', '#c97f8e')
def jeep():
    b = bg('#cfe8f5') + path('M-10,440 C200,380 500,360 810,270 L810,620 L-10,620Z', SAND)
    J = circ(-120, 62, 46, '#3a3540') + circ(-120, 62, 18, '#9aa3b4') + circ(120, 62, 46, '#3a3540') + circ(120, 62, 18, '#9aa3b4') + path('M-190,50 L-190,-20 L-120,-24 L-100,-100 L50,-100 L70,-24 L170,-10 L186,50Z', '#5d7a4c') + rect(-84, -84, 56, 52, '#dff1fb', 4) + rect(-16, -84, 56, 52, '#dff1fb', 4)
    b += g(J, 420, 340, 1.15, -10) + path('M120,520 C220,452 300,458 420,424 C540,404 600,364 700,360 L760,620 L100,620Z', SAND, 0, SAND)
    return b + path('M200,464 C300,450 560,404 690,362', w=4) + ''.join(dot(230 - j * 21, round(396 - 60 * math.sin(j / 2.6) - (j * 37) % 40), 4 + j % 4, '#c9a355') for j in range(9)) + ''.join(path(f'M{238},{410} C{200 - j * 14},{340 - j * 22} {150 - j * 22},{330 - j * 20} {100 - j * 18},{380 - j * 16}', w=5, col='#c9a355') for j in range(3))
def slip():
    b = bg('#c3d3dc') + under(390, '#a8714c') + ''.join(path(f'M{x},{y} q50,-12 100,0', w=5, col='#e6c6ad') for x, y in ((40, 440), (330, 500), (560, 430), (120, 550), (620, 560)))
    b += g(camel(splay=52), 270, 276, 1.15) + path('M540,150 C548,210 560,250 574,300', w=5, col='#7a4f2b') + girl(590, 280, 1.15) + tube('M622,250 C640,270 636,300 632,320', 9, '#2b2436')
    goat = ''.join(rect(x, 20, 9, 46, '#efe6d8', 2) + rect(x - 1, 62, 11, 12, '#3a3540', 2) for x in (-44, -28, 26, 40)) + el(0, 0, 58, 30, '#efe6d8') + el(62, -34, 24, 15, '#efe6d8', 20) + tube('M40,-8 L54,-30', 14, '#efe6d8') + path('M54,-46 C44,-66 34,-64 28,-58', w=6) + dot(66, -38, 4) + tube('M-56,-8 L-70,-20', 6, '#efe6d8')
    return b + g(goat, 700, 392, .84)


out = {'hook': hook(), 'summary': summary(), 'story.0': jeep(), 'story.5': slip(),
       'expl.0.0': six(), 'expl.0.1': places(), 'expl.1.0': humpcut(), 'expl.1.1': humps(), 'expl.2.0': fats(), 'expl.3.0': temp(), 'expl.4.0': nose(), 'expl.4.1': bottles(),
       'expl.5.0': feet(), 'expl.5.1': clay(), 'expl.6.0': squares(), 'expl.7.0': clings(), 'expl.7.1': tunnel(), 'expl.8.0': skull(), 'expl.9.0': heads(), 'expl.10.0': squeeze(),
       'expl.11.0': breathe(), 'expl.11.1': jet(), 'expl.12.0': hearts(), 'expl.13.0': nerves(), 'expl.14.0': sacs(), 'expl.15.0': prices(), 'expl.16.0': teeth(), 'expl.17.0': eyes(),
       'expl.17.1': wings(), 'expl.18.0': gens(), 'expl.19.0': claim(), 'term.7': skull(), 'term.11': sacs(), 'term.13': gens(), 'term.14': wings(),
       **{f'flow.{k}': needs(k) for k in ('e1', 'e2', 'a1', 'a2')},
       'setup.e1.4': shawl(), 'setup.e1.6': grid((('what is', 'on it'), ('height of', 'the water (cm)'), ('1 = melted', 'least')), ('block A', 'block B', 'block C'), 200),
       'setup.e2.2': measure(), 'setup.e2.3': ontop(), 'setup.e2.5': grid((('width', '(cm)'), ('try 1', '(mm)'), ('try 2', '(mm)'), ('average', '(mm)')), ('cap', 'tumbler', 'plate'), 190),
       'setup.a1.3': grid((('my guess:', 'smallest hole'), ('the smallest hole', 'it went through')), ('hard ball', 'soft dough', 'dough, marble'), 262),
       'setup.a3.0': watchtable(), 'setup.a2.2': try_tool(), 'setup.a2.3': grid((('raisins in', '1 minute'),), ('fork', 'pencil', 'spoon', 'bent paper clip', 'stick with tape'), 420),
       'setup.g1.0': pile(), 'setup.g1.2': turned(), 'setup.g1.3': total()}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))

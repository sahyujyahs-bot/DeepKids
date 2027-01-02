"""Pictures for sci.body.how-babies-grow.L5: cards, words, story, things needed and steps.
python3 app/build/drawings_py/rw_how_babies_grow_l5.py <out dir>   writes <slot key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, INK
from l45_h4 import rect, path, dashed, thin, sc
from l5_two_strands import big, TEAL

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
RED, PINK, DEEP, PALE, PUR, YEL, STEEL, WOOD, SKIN, HAIR = '#d9483b', '#f4a6b8', '#c95b7e', '#fbd9d3', '#6a55c9', '#f6c744', '#c9ced8', '#e3c08f', '#a86b45', '#2b2230'
BLUE, WHITE, BEAN = '#3f86c9', '#ffffff', '#9a3b2e'


def put(key, title, body, bg=None):
    b = f'<rect width="800" height="600" fill="{bg}"/>' if bg else ''
    open(f'{OUT}/{key}.svg', 'w').write(wrap(b + body + (big(400, 50, title, 31) if title else '')))


def L(x, y, s, a='middle', size=25, col=INK): return ''.join(big(x, y + k * (size + 5), t, size, col, a) for k, t in enumerate(s.split('|')))
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); h = 16
    p = [(x2, y2)] + [(round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1)) for d in (-.45, .45)]
    return thin(x1, y1, round(x2 - 10 * math.cos(a), 1), round(y2 - 10 * math.sin(a), 1), col, w) + f'<polygon points="{" ".join(f"{x},{y}" for x, y in p)}" fill="{col}"/>'
def rot(b, x, y, r=0, s=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{b}</g>'


def sperm(x, y, s=1, r=0, col=PUR):
    pts = [(-16 - k * 4, round(9 * math.sin(k / 2.6) * min(1, k / 5), 1)) for k in range(26)]
    return rot(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>' + el(0, 0, 18, 11, col), x, y, r, s)
def egg(x, y, r, coat=True, nuc=True): return (circ(x, y, r * 1.16, '#f8ecb4') if coat else '') + circ(x, y, r, PALE) + (circ(x, y, r * .24, '#e78fa0') if nuc else '')
def cells(x, y, r, n):  # an embryo of n cells inside the old coat, always the same size
    b = circ(x, y, r * 1.16, '#f8ecb4')
    if n == 1: return egg(x, y, r)
    if n == 2: return b + ''.join(circ(x + d * r * .5, y, r * .5, PALE) for d in (-1, 1))
    if n == 4: return b + ''.join(circ(x + a * r * .44, y + c * r * .44, r * .46, PALE) for a in (-1, 1) for c in (-1, 1))
    k = [(round(x + r * .64 * math.cos(i * math.pi / 3.5), 1), round(y + r * .64 * math.sin(i * math.pi / 3.5), 1)) for i in range(n - 1)]
    return b + ''.join(circ(a, c, r * .33, PALE) for a, c in k) + circ(x, y, r * .33, PALE)
def ball(x, y, r, n=18):  # hollow ball with a clump on the inside of the wall
    b = circ(x, y, r, '#eaf4fb')
    for dx, dy in ((-.42, -.3), (-.2, -.5), (-.5, -.02), (-.18, -.2)): b += circ(x + dx * r, y + dy * r, r * .17, DEEP)
    return b + ''.join(circ(round(x + r * math.cos(2 * math.pi * i / n), 1), round(y + r * math.sin(2 * math.pi * i / n), 1), r * .17, PALE) for i in range(n))


def female(clean=False):
    b = ''
    for m in (1, -1):
        X = lambda v: 400 + m * (v - 400)
        d = f'M{X(310)},212 C{X(260)},150 {X(170)},150 {X(150)},225'
        b += path(d, 'none', 26, INK) + path(d, 'none', 19, PINK)
        b += ''.join(thin(X(150), 226, X(150 + k), 254, DEEP, 6) for k in (-20, -7, 7, 20))
        b += el(X(165), 292, 44, 29, '#f3d9a0') + ''.join(dot(X(165) + a, 292 + c, 5, DEEP) for a, c in ((-22, 2), (-4, -12), (12, 6), (24, -8), (-6, 12)))
    b += path('M300,205 Q400,165 500,205 Q512,300 440,372 L436,408 L364,408 L360,372 Q288,300 300,205Z', DEEP)
    b += path('M330,226 Q400,205 470,226 Q440,300 410,350 L410,408 L390,408 L390,350 Q360,300 330,226Z', '#f9c4cf', 3)
    b += path('M366,408 L434,408 L430,530 L370,530Z', PINK) + path('M390,408 L410,408 L412,530 L388,530Z', '#fbe3e6', 2)
    return b


fl = female() + L(165, 128, 'egg tube') + L(635, 128, 'egg tube') + L(165, 358, 'ovary') + L(635, 358, 'ovary') + L(400, 290, 'womb', col=WHITE).replace('fill:#ffffff', 'fill:#1f2440')
fl += thin(440, 392, 530, 392) + L(540, 400, 'neck of the womb', 'start') + thin(430, 480, 530, 480) + L(540, 488, 'vagina', 'start')
put('expl.3', "The parts inside a woman's belly", fl + L(40, 560, 'Seen from the front', 'start', 24))
put('term.2', 'The two ovaries', female() + ''.join(f'<ellipse cx="{x}" cy="292" rx="62" ry="46" fill="none" stroke="{TEAL}" stroke-width="7"/>' for x in (165, 635)) + L(165, 380, 'ovary', size=32, col=TEAL) + L(635, 380, 'ovary', size=32, col=TEAL) + L(400, 290, 'womb'))
put('term.5', 'The two egg tubes', female() + L(165, 120, 'egg tube', size=32, col=TEAL) + L(635, 120, 'egg tube', size=32, col=TEAL) + L(165, 358, 'ovary') + L(635, 358, 'ovary') + L(400, 290, 'womb') + thin(108, 250, 128, 246) + L(64, 222, 'soft|fringes', size=24))
put('term.4', 'The womb, cut open', sc(path('M300,205 Q400,165 500,205 Q512,300 440,372 L436,408 L364,408 L360,372 Q288,300 300,205Z', DEEP) + path('M322,222 Q400,196 478,222 Q450,300 416,352 L412,408 L388,408 L384,352 Q350,300 322,222Z', PINK, 3) + path('M352,238 Q400,226 448,238 Q424,290 404,340 L396,340 Q376,290 352,238Z', '#fff6e0', 2), -240, -210, 1.6)
    + thin(508, 300, 590, 250) + L(598, 258, 'muscle wall', 'start') + thin(470, 300, 590, 340) + L(598, 348, 'soft lining', 'start') + thin(405, 220, 590, 170) + L(598, 178, 'hollow inside', 'start') + thin(456, 430, 590, 440) + L(598, 448, 'narrow neck', 'start') + L(400, 560, 'About the size of a small pear when there is no baby', size=24))
put('expl.3.0', 'Ovulation', el(250, 400, 190, 120, '#f3d9a0') + ''.join(circ(x, y, r, '#f9e7c0') + dot(x, y, r * .35, DEEP) for x, y, r in ((130, 400, 18), (190, 450, 24), (270, 470, 20), (200, 360, 28)))
    + path('M330,300 Q370,260 400,310', '#f9e7c0') + egg(440, 250, 30) + path('M760,150 C660,110 580,130 540,190', 'none', 60, INK) + path('M760,150 C660,110 580,130 540,190', 'none', 52, PINK)
    + ''.join(path(f'M{528+k*12},{176+k*9} Q{500+k*14},{200+k*10} {478+k*18},{214+k*16}', 'none', 11, DEEP) for k in range(4)) + L(250, 548, 'ovary') + L(660, 220, 'egg tube') + thin(470, 275, 560, 330) + L(570, 345, 'ripe egg cell', 'start') + thin(486, 200, 400, 150) + L(330, 145, 'soft fringes') + L(120, 205, 'unripe|egg cells', size=24) + thin(140, 245, 185, 336))

# male
def male():
    d = lambda m: f'M{400+m*92},420 C{400+m*130},340 {400+m*120},170 {400+m*50},170 C{400+m*16},170 400,190 400,215 L400,330'
    b = rect(215, 105, 370, 236, '#f8e6d6', 26) + ''.join(path(d(m), 'none', 18, INK) for m in (1, -1)) + ''.join(path(d(m), 'none', 11, '#e9c46a') for m in (1, -1))
    b += path('M285,341 C250,420 262,545 340,545 C375,545 390,532 400,522 C410,532 425,545 460,545 C538,545 550,420 515,341Z', '#dca47e')
    b += ''.join(path(f'M{400+m*92},420 C{400+m*104},390 {400+m*106},365 {400+m*104},341', 'none', 11, '#e9c46a') + el(400 + m * 76, 455, 38, 54, '#f6dfd0') for m in (1, -1))
    return b + path('M370,334 L370,436 Q362,446 366,462 Q374,492 400,492 Q426,492 434,462 Q438,446 430,436 L430,334Z', '#cf9069') + path('M368,440 Q400,426 432,440', 'none', 3) + line([(400, 480), (400, 489)], 4)
def namemale(col, size): return thin(506, 460, 610, 480) + L(620, 490, 'testis', 'start', size, col) + thin(294, 460, 190, 480) + L(180, 490, 'testis', 'end', size, col) + thin(526, 400, 610, 400) + L(620, 408, 'scrotum', 'start') + thin(424, 372, 610, 340) + L(620, 348, 'penis', 'start') + L(400, 140, 'inside the belly', size=24) + L(400, 590, 'Seen from the front', size=24)
put('expl.5', 'Where sperm cells are made', male() + namemale(INK, 25) + thin(290, 220, 190, 220) + L(180, 200, 'tubes that|carry sperm|cells', 'end'))
put('term.3', 'The two testes', male() + namemale(TEAL, 32))

# cards
def pair(x, y, h, mix=False):
    A, B = '#e0679a', '#4b8fd6'
    def one(x, a, c): return rect(x, y, 46, h, a, 22) + (rect(x, y + h - 80, 46, 80, c, 22) + f'<rect x="{x+3}" y="{y+h-80}" width="40" height="22" fill="{c}"/>' if mix else '')
    return one(x, A, B) + one(x + 70, B, A)
put('expl.2', 'A pair of chromosomes swaps pieces', pair(150, 150, 300) + arr(330, 300, 450, 300) + pair(530, 150, 300, True) + L(208, 500, 'before') + L(588, 500, 'after the swap') + L(400, 560, 'Pink came from one parent, blue from the other', size=24))
def cell(x, y, r, n, f=PALE): return circ(x, y, r, f) + big(x, y + 12, n, 34)
put('expl.1.0', 'Why half?', L(400, 100, 'If sex cells did not halve the number', size=27, col=RED) + cell(120, 190, 52, '46') + big(205, 202, '+', 40) + cell(290, 190, 52, '46') + arr(355, 190, 420, 190) + cell(500, 190, 62, '92', '#e6dcf6') + arr(575, 190, 630, 190) + cell(710, 190, 62, '184', '#e6dcf6') + L(500, 285, 'baby', size=24) + L(700, 285, "baby's baby", size=24)
    + thin(40, 315, 760, 315, '#b9b2a0', 3) + L(400, 360, 'What really happens', size=27, col=TEAL) + cell(120, 450, 52, '23') + big(205, 462, '+', 40) + cell(290, 450, 52, '23') + arr(355, 450, 420, 450) + cell(500, 450, 62, '46', '#e6dcf6') + arr(575, 450, 630, 450) + cell(710, 450, 62, '46', '#e6dcf6') + L(120, 535, 'egg cell', size=24) + L(290, 535, 'sperm cell', size=24) + L(500, 545, 'baby', size=24) + L(700, 545, "baby's baby", size=24))

def woman(x, y, s, sari='#2f8f83', hair=HAIR, skin=SKIN):
    return sc(path('M-60,-120 Q0,-150 60,-120 L96,250 L-96,250Z', sari) + rect(-16, -165, 32, 40, skin, 6) + circ(0, -205, 46, skin) + path('M-48,-200 Q-46,-262 0,-262 Q46,-262 48,-200 Q20,-235 0,-236 Q-20,-235 -48,-200Z', hair) + dot(-16, -204, 4) + dot(16, -204, 4) + path('M-12,-184 Q0,-174 12,-184', 'none', 4), x, y, s)
def baby(x, y, s=1, f=SKIN): return sc(path('M10,-30 C90,-50 110,60 30,80 C-10,90 -50,70 -40,40 Z', f) + circ(-30, -50, 46, f) + path('M-60,-50 q8,8 16,0', 'none', 4) + path('M30,70 C-30,90 -60,60 -50,30', 'none', 18, INK) + path('M30,70 C-30,90 -60,60 -50,30', 'none', 11, f), x, y, s)
put('expl.4', 'Three generations at once', woman(190, 320, .95) + circ(190, 360, 40, PINK) + baby(190, 362, .32) + thin(190, 320, 430, 130, INK, 3) + thin(190, 400, 430, 475, INK, 3) + circ(520, 300, 175, '#f9c4cf') + baby(515, 300, 1.5)
    + circ(556, 372, 24, '#f3d9a0') + dot(556, 372, 7, DEEP) + thin(562, 396, 610, 500) + L(620, 528, 'an egg cell in|the baby’s ovary', size=25) + L(190, 592, 'your grandmother') + L(520, 108, 'your mother, before she was born'))

way = 'M400,545 L400,360 Q396,290 330,232 C270,165 185,160 158,215'
put('expl.6', 'The way the sperm cells go', female() + f'<path d="{way}" fill="none" stroke="{PUR}" stroke-width="7" stroke-dasharray="4 14" stroke-linecap="round"/>' + egg(232, 176, 13, False, False) + thin(228, 160, 190, 112) + L(150, 100, 'egg cell') + ''.join(circ(x, y, 19, WHITE) + big(x, y + 9, n, 26) for x, y, n in ((450, 490, '1'), (460, 395, '2'), (430, 270, '3'), (290, 250, '4')))
    + L(540, 440, '1  vagina|2  neck of the womb|3  womb|4  egg tube', 'start', 26) + L(165, 358, 'ovary') + L(635, 358, 'ovary'))
rows = [('tens of millions or more', 'set out', 640, PUR), ('about 5,000', 'reach the egg tubes', 420, '#7d6bd2'), ('about 1,000', 'go into a tube', 300, '#9485da'), ('about 200', 'come near the egg cell', 200, '#aba0e2'), ('1', 'joins the egg cell', 70, DEEP)]
b = ''
for k, (n, t, w, c) in enumerate(rows):
    y = 90 + k * 88
    b += rect(40, y, w, 62, c, 14) + (L(60, y + 41, n + ' ' + t, 'start', 27, WHITE) if k == 0 else big(40 + w / 2, y + 41, n.replace('about ', ''), 27, WHITE) + L(w + 60, y + 41, t, 'start', 27))
put('expl.7', 'How many get how far', b + L(400, 560, 'Rough estimates. The bars are not to scale.', size=24))
b = thin(110, 470, 720, 470) + thin(110, 470, 110, 110)
for k, (n, v) in enumerate(((6, 16), (18, 40), (72, 87))): b += rect(170 + k * 190, 470 - v * 3.6, 110, v * 3.6, (YEL, '#f28c28', TEAL)[k], 4) + big(225 + k * 190, 458 - v * 3.6, str(v), 32) + L(225 + k * 190, 508, f'{n} beans start', size=25)
put('expl.7.0', 'In how many of 100 runs does a bean arrive?', b + L(400, 560, 'Worked out from the chances, 1 in 36 for each bean', size=24))
outs = ''.join(sperm(400 + 245 * math.cos(math.radians(a)), 320 + 245 * math.sin(math.radians(a)), 1, a + 180) for a in (5, 35, 158, 190, 222))
put('expl.8', 'One sperm cell gets in', egg(400, 320, 165) + outs + sperm(505, 190, 1.05, 129, RED) + thin(530, 165, 610, 120) + L(620, 112, 'one is|getting in', 'start', col=RED) + thin(290, 463, 230, 510) + L(160, 535, 'clear coat') + L(400, 420, 'egg cell') + L(480, 575, 'the others stay outside'))
b = ''
for k, t in enumerate(('1  many work|at the coat', '2  one is in, and|the coat changes', '3  the two half-sets|come together')):
    x = 140 + k * 260; b += L(x, 475, t, size=25)
    if k == 0: b += egg(x, 260, 80) + ''.join(sperm(x + 106 * math.cos(math.radians(a)), 260 + 106 * math.sin(math.radians(a)), .6, a + 180) for a in (0, 50, 100, 150, 205, 260, 310))
    if k == 1: b += circ(x, 260, 94, TEAL) + egg(x, 260, 80, False) + el(x + 44, 226, 15, 9, PUR, 140) + ''.join(sperm(x + 128 * math.cos(math.radians(a)), 260 + 128 * math.sin(math.radians(a)), .6, a + 180) for a in (60, 120, 270))
    if k == 2: b += circ(x, 260, 94, TEAL) + egg(x, 260, 80, False, False) + circ(x - 42, 260, 22, '#e78fa0') + circ(x + 42, 260, 22, '#a99be6') + arr(x - 18, 260, x - 2, 260, w=4) + arr(x + 18, 260, x + 2, 260, w=4) + L(x - 42, 220, '23', size=24) + L(x + 42, 220, '23', size=24)
put('expl.8.0', 'How the two cells join', b + L(400, 545, 'Green shows the changed coat', size=24))
b = ''.join(dot(round(400 + r * math.cos(a), 1), round(310 + r * math.sin(a), 1), s, YEL) for r, s, n, o in ((175, 9, 26, 0), (205, 7, 28, .1), (235, 5, 30, .05)) for a in [o + 2 * math.pi * i / n for i in range(n)])
put('expl.9', '', egg(400, 310, 130).replace('#f8ecb4', '#3b3f66') + b + L(400, 50, 'The zinc spark', size=31, col=WHITE) + L(400, 400, 'egg cell') + arr(660, 130, 560, 190, WHITE) + L(680, 110, 'zinc', col=WHITE) + L(400, 585, 'The glow comes from a dye that lights up when it meets zinc', size=24, col=WHITE), '#1b2047')
b = ''
for k, (n, t) in enumerate(((1, '1 cell'), (2, '2 cells'), (4, '4 cells'), (8, '8 cells'))): b += cells(115 + k * 190, 280, 68, n) + L(115 + k * 190, 420, t, size=28)
put('expl.10.0', 'More cells, but the same size', dashed([(20, 201), (780, 201)], TEAL) + dashed([(20, 359), (780, 359)], TEAL) + b + L(400, 500, 'The yellow ring is the egg cell’s old coat.|The dashed lines show that the size stays the same.', size=25))
lin = path('M-10,330 Q200,290 330,330 L470,330 Q620,290 810,330 L810,610 L-10,610Z', PINK) + path('M-10,520 L810,520 L810,610 L-10,610Z', DEEP) + ''.join(path(f'M{x},520 C{x-30},480 {x+30},440 {x},385', 'none', 9, RED) for x in (90, 200, 290, 520, 620, 720))
put('expl.11', 'The embryo attaches', lin + ball(400, 330, 92) + thin(470, 260, 530, 185) + L(600, 145, 'embryo, a hollow|ball of cells') + L(150, 372, 'soft lining') + L(400, 568, 'muscle of the womb', col=WHITE) + thin(296, 450, 325, 470) + L(410, 488, 'blood vessels') + L(160, 180, 'inside the womb'))
b = thin(60, 290, 740, 290, INK, 7); W = lambda w: 60 + w * 17
for w, t, up in ((0, 'last period|starts', 1), (2, 'the two|cells join', 0), (40, 'due|date', 1)): b += dot(W(w), 290, 13, RED) + (L(W(w) + (30 if w == 0 else -20), 190, t) + big(W(w), 270, str(w), 26).replace(f'x="{W(w)}"', f'x="{W(w)}"') if up else thin(W(w), 300, 150, 350, INK, 3) + L(170, 380, t) + big(W(w) + 4, 270, '2', 26))
put('expl.11.0', 'Counting the weeks', b + arr(330, 400, 740, 400, TEAL) + arr(330, 400, 258, 400, TEAL) + L(510, 445, 'the baby grows for about 38 weeks', size=26, col=TEAL) + L(400, 540, 'Doctors count 40 weeks from the last period', size=26))
b = ''.join(circ(175 + (k % 10) * 50, 110 + (k // 10) * 40, 14, DEEP if k < 10 else '#f3b9c6' if k < 40 else WHITE) for k in range(100))
put('expl.12', 'Out of 100 fertilised egg cells', b + circ(70, 525, 13, DEEP) + L(95, 534, '10: at least this many are lost', 'start', 24) + circ(70, 568, 13, '#f3b9c6') + L(95, 577, '30: perhaps lost', 'start', 24) + circ(470, 568, 13, WHITE) + L(495, 577, '60: go on to attach', 'start', 24))
org = lambda x, y, f: el(x - 30, y, 20, 28, f) + el(x + 30, y, 20, 28, f)
put('expl.14', 'The same start, two usual ways', circ(400, 160, 78, PALE) + org(400, 160, '#cfd3dc') + L(500, 150, 'two small organs|that can become either', 'start', 24) + arr(340, 230, 230, 330) + arr(460, 230, 570, 330) + L(200, 275, 'with SRY', col=TEAL, size=28) + L(620, 275, 'without SRY', col=TEAL, size=28) + org(200, 400, '#f6dfd0') + org(600, 400, '#f3d9a0') + L(200, 475, 'testes', size=30) + L(600, 475, 'ovaries', size=30) + L(400, 560, 'Some bodies grow in another way, in between', size=25))
def outline(x, shirt, organs, name):
    b = circ(x, 165, 52, SKIN) + path(f'M{x-50},158 Q{x-50},104 {x},104 Q{x+50},104 {x+50},158 Q{x},120 {x-50},158Z', HAIR) + rect(x - 16, 212, 32, 26, SKIN, 4) + path(f'M{x-82},250 Q{x},222 {x+82},250 L{x+70},440 L{x-70},440Z', shirt) + rect(x - 66, 436, 60, 90, '#5b6a8a', 6) + rect(x + 6, 436, 60, 90, '#5b6a8a', 6)
    return b + circ(x, 150, 10, '#f28c28') + dashed([(x, 164), (x, 395)], RED, 5) + organs + L(x, 570, name)
put('expl.15', 'Hormones travel in the blood', outline(210, '#8fc7bd', el(182, 410, 15, 10, '#f3d9a0') + el(238, 410, 15, 10, '#f3d9a0'), 'a girl') + outline(590, '#9db8e0', el(578, 455, 11, 15, '#f6dfd0') + el(602, 455, 11, 15, '#f6dfd0'), 'a boy') + thin(222, 150, 320, 130) + thin(578, 150, 480, 130) + L(400, 120, 'gland under|the brain') + thin(216, 300, 330, 290) + thin(584, 300, 470, 290) + L(400, 285, 'hormones|in the|blood') + thin(252, 412, 330, 420) + L(372, 428, 'ovaries', size=24) + thin(566, 455, 490, 475) + L(446, 484, 'testes', size=24))

def wheel(cx, cy, r, col=True, nums=True, lab=True):
    b = ''
    for i in range(28):
        a, c = math.radians(i * 360 / 28), math.radians((i + 1) * 360 / 28)
        f = WHITE if not col else RED if i < 5 else '#fbd3dc' if i < 13 else YEL if i == 13 else '#d9698c'
        b += f'<path class="o" style="stroke-width:3" d="M{cx},{cy} L{cx+r*math.sin(a):.1f},{cy-r*math.cos(a):.1f} A{r},{r} 0 0 1 {cx+r*math.sin(c):.1f},{cy-r*math.cos(c):.1f}Z" fill="{f}"/>'
        m = (a + c) / 2
        if nums: b += big(round(cx + r * .87 * math.sin(m), 1), round(cy - r * .87 * math.cos(m) + 8, 1), str(i + 1), 23)
    return b
put('expl.16', 'One cycle of 28 days', wheel(330, 325, 235) + dot(330 + 140 * math.sin(math.radians(173.5)), 325 - 140 * math.cos(math.radians(173.5)), 8) + L(600, 130, 'red: the period', 'start', 24) + L(590, 250, 'light pink: a new|lining builds up', 'start', 24) + L(590, 390, 'yellow: an egg|cell leaves the|ovary', 'start', 24) + L(590, 520, 'dark pink: the|lining waits', 'start', 24))
b = ''
for k, (h, t, d) in enumerate(((60, 'comes away', 'days 1 to 5'), (45, 'builds up', 'days 6 to 13'), (105, 'an egg cell|leaves the ovary', 'about day 14'), (120, 'waits', 'days 15 to 28'))):
    x = 15 + k * 196; b += rect(x, 120, 182, 230, '#fff', 8) + rect(x, 300, 182, 50, DEEP, 4) + rect(x, 300 - h, 182, h, PINK, 4) + L(x + 91, 395, d, size=25, col=TEAL) + L(x + 91, 432, t, size=24)
    if k == 0: b += ''.join(path(f'M{x+30+j*40},{200+(j%2)*16} q10,16 0,26 q-10,-10 0,-26', RED, 2) for j in range(4)) + ''.join(el(x + 30 + j * 42, 238, 15, 9, RED) for j in range(4))
put('expl.16.0', 'The lining of the womb', b + L(400, 530, 'Light pink: the lining. Dark pink: the muscle under it.', size=25) + L(400, 568, 'Red: lining and blood leaving.', size=25))
def dish(x, y, rx): return el(x, y + 14, rx, rx * .42, '#9fc9dd') + el(x, y, rx, rx * .42, '#e9f6fc')
F4 = [('1  egg cells are taken|from an ovary', el(200, 190, 105, 62, '#f3d9a0') + egg(170, 190, 22) + egg(232, 175, 22) + path('M360,110 L262,165', 'none', 8, '#8a93a5')), ('2  egg cells and sperm|cells meet in a dish', dish(600, 180, 125) + egg(570, 175, 22) + egg(640, 185, 22) + sperm(520, 165, .5) + sperm(530, 200, .5, -10) + sperm(605, 150, .5, 60) + sperm(685, 160, .5, 160)), ('3  an embryo grows|for a few days', dish(200, 440, 125) + cells(150, 436, 26, 2) + cells(215, 440, 26, 4) + cells(277, 436, 24, 8)), ('4  the embryo is placed|in the womb', sc(path('M300,205 Q400,165 500,205 Q512,300 440,372 L436,408 L364,408 L360,372 Q288,300 300,205Z', DEEP) + path('M330,226 Q400,205 470,226 Q440,300 410,350 L410,408 L390,408 L390,350 Q360,300 330,226Z', '#fbe3e6', 3), 384, 242, .55) + path('M604,500 L604,395', 'none', 7, BLUE) + circ(604, 382, 11, PALE))]
put('expl.17', '', big(400, 40, 'The steps of IVF', 31) + ''.join(b for _, b in F4) + thin(400, 70, 400, 590, '#cfc6ac', 3) + thin(20, 325, 780, 325, '#cfc6ac', 3) + L(200, 278, F4[0][0], size=24) + L(600, 278, F4[1][0], size=24) + L(200, 540, F4[2][0], size=24) + L(600, 540, F4[3][0], size=24))
put('expl.18', 'Who, and when', thin(70, 90, 70, 540, INK, 6) + ''.join(dot(70, y, 13, RED) + L(105, y + 2, t, 'start', 27, TEAL) + L(105, y + 36, u, 'start', 25) for y, t, u in ((110, '1944, Boston', 'Miriam Menkin: a human egg cell fertilised in a dish'), (220, 'July 1978, England', 'Edwards, Purdy and Steptoe: Louise Brown is born'), (330, 'October 1978, Kolkata', 'Mukhopadhyay, Mukherji, Bhattacharya: Durga is born'), (440, '1997', 'Anand Kumar reads the notes: Mukhopadhyay was right'))))

# opening
crowd = ''.join(sperm(45 + (k * 97) % 255, 90 + (k * 61) % 450, .32 + (k % 3) * .1, (k * 13) % 24 - 12) for k in range(60))
put('hook', '', egg(620, 310, 120) + crowd + sperm(470, 300, .8, 4, RED) + L(620, 480, 'one egg cell') + L(210, 575, 'many millions set out') + L(400, 262, 'one joins', col=RED) + L(620, 565, 'not to scale', size=24))
put('summary', '', egg(560, 300, 170) + ''.join(sperm(50 + (k % 4) * 78 + (k // 4) % 2 * 30, 45 + (k // 4) * 44, .35 + (k % 3) * .1, (k * 13) % 24 - 12, '#8d7be0') for k in range(50)) + sperm(350, 300, 1.1, 0, RED), '#e9e3f7')

# words
put('term.0', 'An egg cell and a grain of salt', egg(170, 300, 43) + rect(330, 165, 300, 270, '#f4f8fb', 6) + L(170, 400, 'egg cell|0.1 mm wide') + L(480, 480, 'grain of table salt|about 0.3 mm wide') + L(400, 575, 'The same scale for both', size=24))
put('term.10', 'An embryo on about day 5', ball(400, 310, 165, 22) + thin(330, 225, 180, 140) + L(150, 100, 'clump of cells|on the inside') + thin(570, 300, 640, 260) + L(650, 250, 'outer|cells', 'start') + L(440, 350, 'hollow') + L(400, 565, 'Cut open, so you can see inside', size=24))

# story
FAIR, HR2 = '#efcdb4', '#5a3a28'
def lab(x, y, s=1, hair=HR2, skin=FAIR, back=False):
    b = path('M-70,-90 Q0,-120 70,-90 L90,170 L-90,170Z', '#f7f5ee') + rect(-14, -130, 28, 34, skin, 4) + circ(0, -165, 42, skin)
    b += circ(0, -172, 44, hair) + el(0, -140, 40, 22, hair) if back else path('M-46,-150 Q-60,-218 0,-216 Q60,-218 46,-150 Q48,-190 10,-192 Q-30,-190 -46,-150Z', hair) + dot(-14, -164, 4) + dot(14, -164, 4) + path('M-9,-146 Q0,-141 9,-146', 'none', 3) + thin(0, -98, 0, 168, INK, 3)
    return sc(b, x, y, s)
put('story.0', '', rect(0, 0, 800, 430, '#57606f', 0) + rect(60, 60, 200, 16, '#8a6a4a', 2) + ''.join(rect(80 + k * 44, 20, 28, 40, c, 4) for k, c in enumerate(('#7fb3c8', '#c9a15a', '#9bbf9a', '#c98a7a'))) + path('M560,430 L640,190 L760,430Z', '#fbe9a8').replace('class="o"', 'opacity=".5"') + lab(420, 300, 1.15) + rect(-10, 430, 820, 180, '#8a6a4a', 0) + dish(560, 455, 95) + path('M480,330 Q520,380 548,395', 'none', 34, INK) + path('M480,330 Q520,380 548,395', 'none', 27, '#f7f5ee') + circ(552, 400, 15, FAIR) + thin(556, 392, 574, 452, '#bfe3f5', 7) + rect(690, 200, 12, 230, INK, 4) + path('M610,200 L720,160 L740,210 L640,235Z', '#3e7d5a'))
put('story.3', '', rect(430, 70, 260, 270, '#7e8aa8', 4) + thin(560, 70, 560, 340, INK, 8) + thin(430, 205, 690, 205, INK, 8) + rect(-10, 500, 820, 110, '#4a3b46', 0) + sc(lab(0, 0).replace('#f7f5ee', '#7c9cc4'), 270, 320, 1.15) + circ(325, 200, 30, FAIR) + path('M296,215 Q340,200 362,230 L352,310 Q310,330 290,290Z', '#f3e2b8') + path('M205,250 Q240,330 330,305', 'none', 32, INK) + path('M205,250 Q240,330 330,305', 'none', 25, '#7c9cc4') + circ(336, 303, 14, FAIR) + path('M318,206 q7,8 14,0', 'none', 3) + dot(316, 195, 3) + dot(333, 195, 3), '#353a58')
mic = rect(-60, 60, 120, 18, INK, 6) + path('M30,62 Q70,0 20,-60', 'none', 16, INK) + rect(-26, -110, 30, 110, '#4a4f66', 6).replace('class="o"', 'class="o" transform="rotate(18)"') + rect(-50, 24, 76, 12, '#4a4f66', 3)
put('story.6', '', rect(0, 0, 800, 420, '#cfc8b5', 0) + rect(60, 60, 180, 14, '#8a6a4a', 2) + ''.join(rect(75 + k * 40, 25, 26, 35, c, 4) for k, c in enumerate(('#7fb3c8', '#c9a15a', '#9bbf9a', '#c98a7a'))) + lab(110, 380, .95, '#8a8a8a') + lab(250, 390, .95, '#3a2a20', '#e3b795') + lab(390, 380, .95, '#b98a4a') + lab(690, 360, 1.1) + rect(-10, 470, 820, 140, '#8a6a4a', 0) + sc(mic, 540, 392, 1))

# things needed
def sheet(f=WHITE, w=110, h=140): return rect(-w / 2, -h / 2, w, h, f, 4)
def plate(r=72): return el(0, 0, r, r, STEEL) + circ(0, 0, r * .72, '#e6e9ef')
def bowl(s=1): return sc(path('M-60,-20 L60,-20 Q50,45 0,45 Q-50,45 -60,-20Z', STEEL) + el(0, -20, 60, 14, '#e6e9ef'), 0, 0, s)
def bean(x=0, y=0, r=0, s=1): return rot(el(0, 0, 12, 7.5, BEAN), x, y, r, s)
def beans(n, w, x0=0, y0=0, dx=27, dy=21): return ''.join(bean(x0 + (k % w) * dx, y0 + (k // w) * dy, (k * 47) % 60 - 30, .9) for k in range(n))
def die(n=6, s=1):
    P = {5: [(-20, -20), (20, -20), (0, 0), (-20, 20), (20, 20)], 6: [(a, b) for a in (-20, 20) for b in (-22, 0, 22)]}[n]
    return sc(rect(-40, -40, 80, 80, WHITE, 12) + ''.join(dot(a, b, 7) for a, b in P), 0, 0, s)
def ruler(w=160): return rect(-w / 2, -17, w, 34, YEL, 4) + ''.join(thin(-w / 2 + 12 + k * 14, -17, -w / 2 + 12 + k * 14, -5 if k % 2 else 1, INK, 3) for k in range(int((w - 14) / 14)))
def pencil(f=YEL): return rect(-60, -9, 100, 18, f, 2) + poly([(40, -9), (66, 0), (40, 9)], '#f3dcb8') + dot(62, 0, 4)
def pencils(cs=(RED, BLUE, '#5fae4a', YEL)): return ''.join(rot(pencil(c), 0, -38 + k * 26, 0) for k, c in enumerate(cs))
def note(): return rect(-52, -68, 104, 136, BLUE, 8) + rect(-40, -58, 84, 116, WHITE, 3) + ''.join(thin(-28, -36 + k * 22, 32, -36 + k * 22, '#9aa5bd', 3) for k in range(4))
def scissors(): return path('M-10,-10 L55,-50 M-10,10 L55,50', 'none', 10, '#7a8396') + ''.join(f'<circle cx="-35" cy="{c}" r="20" fill="none" stroke="{RED}" stroke-width="10"/>' for c in (-26, 26))
def slips(n): return ''.join(rot(rect(-42, -12, 84, 24, WHITE, 3), (k % 2) * 30 - 15, -50 + k * 100 / max(1, n - 1), (k * 7) % 12 - 6) for k in range(n))
def lens(): return path('M28,28 L68,68', 'none', 15, '#8a5a34') + circ(0, 0, 42, '#e3f3fb')
def ricethread(): return el(50, 0, 15, 7, WHITE) + path('M35,0 Q20,-22 4,0 T-28,0 T-62,0', 'none', 4, RED)
def salt(): return path('M-62,30 Q0,-70 62,30Z', WHITE) + ''.join(dot(-36 + k * 14, 22 - (k % 3) * 9, 2.5, '#9aa5bd') for k in range(6))
def bag(): return rect(-52, -50, 104, 118, BLUE, 22) + rect(-36, 8, 72, 44, '#2f6aa3', 8) + path('M-20,-50 Q0,-84 20,-50', 'none', 8)
def bottle(x=0, s=1): return sc(rect(-18, -40, 36, 104, '#bfe3f5', 10) + rect(-10, -58, 20, 18, BLUE, 3) + rect(-18, -8, 36, 30, WHITE, 0), x, 0, s)
def phone(): return rect(-32, -62, 64, 124, INK, 10) + rect(-25, -48, 50, 92, '#cfe7f5', 3)
def box(slit=False): return rect(-62, -18, 124, 78, '#d99a55', 4) + rect(-70, -40, 140, 26, '#c07f3c', 4) + (rect(-26, -31, 52, 8, INK, 2) if slit else '')
def frame(): return path('M-45,70 L-45,-70 L45,-70 L45,70', 'none', 16, '#8a5a34')
def squared(): return sheet() + ''.join(thin(-55 + k * 18, -70, -55 + k * 18, 70, '#9fc0dc', 2) for k in range(1, 6)) + ''.join(thin(-55, -70 + k * 20, 55, -70 + k * 20, '#9fc0dc', 2) for k in range(1, 7))
def stapler(): return path('M-62,20 L60,20 L60,34 L-62,34Z', '#7a8396') + path('M-62,16 L-50,-12 L62,2 L62,14Z', RED)
def glue(): return rect(-20, -30, 40, 86, WHITE, 6) + poly([(-20, -30), (20, -30), (6, -62), (-6, -62)], '#f28c28') + rect(-20, 0, 40, 26, '#f28c28', 0)
def photos(): return rot(rect(-50, -38, 100, 76, WHITE, 3) + rect(-42, -30, 84, 60, '#bcdcc6', 0) + circ(-16, -8, 10, SKIN) + circ(16, -8, 10, SKIN) + path('M-32,30 Q-16,-4 0,30 Q16,-4 32,30Z', RED), 0, 0, -6)
def arrowpin(): return poly([(-50, -8), (20, -8), (20, -22), (54, 0), (20, 22), (20, 8), (-50, 8)], TEAL) + circ(-34, 40, 9, RED) + thin(-34, 49, -34, 68, '#7a8396', 4)
def child(x, y, s=1, shirt='#5fae9a', hair='short', extra=''):
    b = rect(-34, 60, 28, 110, '#4f5d80', 6) + rect(6, 60, 28, 110, '#4f5d80', 6) + path('M-44,-40 Q0,-58 44,-40 L40,70 L-40,70Z', shirt) + path('M-42,-30 L-64,40', 'none', 20, INK) + path('M-42,-30 L-64,40', 'none', 13, SKIN) + path('M42,-30 L64,40', 'none', 20, INK) + path('M42,-30 L64,40', 'none', 13, SKIN) + (path('M34,-110 Q66,-60 52,-10', 'none', 14, HAIR) if hair == 'plait' else '')
    return sc(b + circ(0, -90, 40, SKIN) + path('M-42,-86 Q-44,-136 0,-136 Q44,-136 42,-86 Q20,-114 0,-114 Q-20,-114 -42,-86Z', HAIR) + dot(-14, -90, 4) + dot(14, -90, 4) + path('M-10,-72 Q0,-64 10,-72', 'none', 4) + extra, x, y, s)
def mats(key, items):
    n = len(items); w = 4 if n > 6 else 3 if n > 4 else 2; rws = math.ceil(n / w); b = rect(14, 74, 772, 512, '#f3e2bf', 16)
    for k, (ic, t) in enumerate(items):
        c = min(w, n - (k // w) * w); x = 400 + ((k % w) - (c - 1) / 2) * (760 / w); y = 185 + (k // w) * 250 if rws > 1 else 300
        b += rot(ic, x, y, 0, 1.05 if w < 4 else .95) + L(x, y + 105, t, size=24)
    put(key, 'What you need', b)
mats('flow.a1', [(salt(), 'table salt'), (sheet('#3a3550'), 'dark paper or cloth'), (plate(), 'steel plate'), (ricethread(), '1 grain of rice,|10 cm of thread'), (ruler(), 'ruler'), (lens(), 'magnifying glass,|if you have one')])
mats('flow.a2', [(sheet('#f6efe0'), 'thick paper'), (plate(64), 'plate or bowl'), (pencil(), 'pencil'), (ruler(150), 'ruler'), (scissors(), 'scissors'), (pencils((RED, PINK, YEL)), 'red, pink,|yellow'), (arrowpin(), 'paper arrow|and a pin')])
mats('flow.a3', [(rot(bowl(), -100, 0, 0, .95) + rot(bowl(), 20, 12, 0, .7) + rot(bowl(), 104, 20, 0, .48), '3 bowls, each a different size'), (circ(0, 0, 9, '#b98a2a'), '1 mustard seed'), (slips(3), '3 slips of paper'), (pencil(), 'pencil')])
mats('flow.a4', [(sheet(WHITE, 170, 130), 'large sheet of paper'), (pencils(), 'colour pencils'), (slips(6), '6 slips of paper')])
mats('flow.a5', [(bag(), 'school bag'), (bottle(-46) + bottle(0) + bottle(46), '3 one-litre bottles|of water'), (frame(), 'door frame or|corner of a wall'), (rot(child(0, 0, .45), 0, 0), 'a helper'), (ruler(), 'ruler'), (note(), 'notebook')])
mats('flow.a6', [(sheet(WHITE, 170, 130), 'chart paper'), (pencils(), 'colour pens'), (box(), 'small box with a lid'), (slips(4), 'slips of paper')])
mats('flow.e1', [(beans(72, 9, -75, -52, 19, 15).replace('scale(0.9)', 'scale(.62)'), '72 dried beans'), (die(), '1 die'), (sheet(WHITE, 150, 130), 'large sheet|of paper'), (pencil(BLUE), 'pen'), (bowl(), 'bowl'), (note(), 'notebook'), (pencil(), 'pencil'), (ruler(150), 'ruler')])
mats('flow.e2', [(note(), 'notebook'), (pencil(), 'pencil'), (ruler(), 'ruler'), (phone(), 'phone, with a|grown-up'), (squared(), 'squared or|plain paper')])
mats('flow.p1', [(rot(sheet(), -12, -6) + rot(sheet(), 0, 0) + rot(sheet(), 12, 6), '3 sheets of paper'), (pencils(), 'pencil and|colour pencils'), (glue(), 'glue'), (photos(), 'copies of photos,|if you have them'), (stapler(), 'stapler, or needle|and thread')])

# steps
TABLE = '#ecd3a6'
def page(x, y, w, h): return rect(x, y, w, h, WHITE, 6)
put('setup.a1.0', '', rect(120, 90, 560, 420, '#332f4a', 6) + ''.join(rect(x, y, 13, 13, WHITE, 2) for x, y in ((200, 170), (260, 420), (330, 210), (560, 180), (600, 400), (230, 300), (470, 460))) + path('M500,400 L640,540', 'none', 34, '#8a5a34') + circ(415, 310, 120, '#4b4668') + rect(385, 280, 60, 60, WHITE, 5) + L(400, 50, 'Look at just one grain of salt', size=31), TABLE)
put('setup.a1.1', 'The egg cell and the sperm cell, 2,000 times bigger', rot(plate(160), 230, 300) + thin(70, 490, 390, 490, INK, 4) + thin(70, 478, 70, 502, INK, 4) + thin(390, 478, 390, 502, INK, 4) + L(230, 530, 'measure across the plate') + L(230, 306, 'egg cell') + el(500, 290, 17, 7, WHITE) + path('M517,290 Q535,262 553,290 T589,290 T625,290 T661,290', 'none', 5, RED) + thin(483, 350, 661, 350, INK, 4) + thin(483, 338, 483, 362, INK, 4) + thin(661, 338, 661, 362, INK, 4) + L(572, 390, 'measure the rice|and the thread') + L(572, 230, 'sperm cell'), TABLE)
put('setup.a1.2', 'Draw and write', page(150, 80, 500, 490) + rect(180, 105, 440, 190, '#f7f5ee', 4) + L(400, 210, 'my drawing') + ''.join(L(185, 345 + k * 75, t, 'start') + thin(330, 350 + k * 75, 615, 350 + k * 75, '#9aa5bd', 3) for k, t in enumerate(('I notice', 'I notice', 'I wonder'))), TABLE)
put('setup.a2.0', 'Fold into quarters, then 7 days in each', wheel(400, 330, 235, False) + dashed([(400, 90), (400, 570)], RED, 5) + dashed([(160, 330), (640, 330)], RED, 5) + L(690, 130, 'red: the|two folds', size=24, col=RED))
put('setup.a2.1', 'Colour the four parts', wheel(300, 330, 230) + dot(300 + 130 * math.sin(math.radians(173.5)), 330 - 130 * math.cos(math.radians(173.5)), 8) + ''.join(rect(560, 130 + k * 100, 40, 40, c, 4) + L(612, 145 + k * 100, t, 'start', 24) for k, (c, t) in enumerate(((RED, 'days 1 to 5|period'), ('#fbd3dc', 'days 6 to 13|lining builds'), (YEL, 'day 14|ovulation'), ('#d9698c', 'days 15 to 28|lining waits')))))
put('setup.a2.2', 'Pin on an arrow that can turn', wheel(400, 330, 235) + rot(poly([(-30, -9), (130, -9), (130, -24), (170, 0), (130, 24), (130, 9), (-30, 9)], TEAL), 400, 330, 20) + circ(400, 330, 10, YEL) + path('M655,300 Q665,360 640,420', 'none', 6, TEAL) + arr(650, 395, 632, 440, TEAL, 6) + L(700, 250, 'turn it', col=TEAL))
lb = lambda x, y, t: rect(x - 90, y - 24, 180, 62, WHITE, 4) + L(x, y, t, size=24)
put('setup.a3.0', 'Three labels for three bowls', rot(bowl(), 165, 250, 0, 2) + rot(bowl(), 430, 275, 0, 1.4) + rot(bowl(), 650, 295, 0, .9) + lb(165, 410, 'grandmother|(biggest)') + lb(430, 410, 'mother, before|she was born') + lb(650, 410, "mother's|ovary") + circ(400, 520, 8, '#b98a2a') + L(425, 528, 'mustard seed', 'start', 24), TABLE)
put('setup.a3.1', 'One inside the other', circ(330, 330, 225, STEEL) + circ(330, 330, 200, '#e6e9ef') + circ(330, 330, 140, STEEL) + circ(330, 330, 120, '#e6e9ef') + circ(330, 330, 72, STEEL) + circ(330, 330, 56, '#e6e9ef') + circ(330, 330, 9, '#b98a2a') + ''.join(thin(x, y, 590, w, INK, 3) + L(600, w + 8, t, 'start', 24) for x, y, w, t in ((500, 210, 150, 'grandmother'), (446, 270, 240, 'mother, before'), (392, 300, 350, "mother's ovary"), (340, 332, 440, 'mustard seed'))) + L(600, 278, 'she was born', 'start', 24), TABLE)
def twobox(key, a, c): put(key, 'Draw and write', page(60, 90, 680, 470) + rect(90, 170, 300, 260, '#f7f5ee', 4) + rect(410, 170, 300, 260, '#f7f5ee', 4) + L(240, 145, a, size=26) + L(560, 145, c, size=26) + ''.join(thin(95 + k * 320, 470 + j * 40, 380 + k * 320, 470 + j * 40, '#9aa5bd', 3) for k in (0, 1) for j in (0, 1)), TABLE)
twobox('setup.a3.2', 'what it shows', "what isn't true")
twobox('setup.a5.2', 'without the bag', 'with the bag')
def fmap(y=330):
    b = ''; P = [(190, 190), (400, 150), (610, 190), (620, 400), (180, 400)]
    for x, v in P: b += thin(400, 290, x, v, INK, 4)
    return b + ''.join(circ(x, v, 52, c) for (x, v), c in zip(P, ('#bcdcc6', '#f6d9a8', '#c9d8f0', '#f3c6cf', '#dccdf0'))) + circ(400, 290, 62, YEL) + big(400, 301, 'me', 34)
put('setup.a4.0', 'The people who care for you', page(50, 80, 700, 480) + fmap() + L(190, 198, 'name', size=24) + L(400, 158, 'name', size=24) + L(610, 198, 'name', size=24) + L(620, 408, 'name', size=24) + L(180, 408, 'name', size=24) + L(620, 490, 'cooks with me', size=24) + L(180, 490, 'tells me stories', size=24), TABLE)
put('setup.a4.1', 'Six families', ''.join(rect(40 + (k % 2) * 370, 90 + (k // 2) * 160, 350, 140, WHITE, 8) + L(215 + (k % 2) * 370, 150 + (k // 2) * 160, t, size=25) for k, t in enumerate(('1  a mother and a father,|child born to them', '2  one parent|and a child', '3  parents who|adopted their child', '4  grandparents and|a grandchild', '5  two mothers,|or two fathers', '6  help from IVF, a|donor or a surrogate'))), TABLE)
put('setup.a4.2', 'Under your map, finish the sentence', page(50, 80, 700, 490) + sc(fmap(), 110, 30, .72) + L(90, 480, 'A family is', 'start', 30) + thin(260, 484, 710, 484, '#9aa5bd', 3) + thin(90, 535, 710, 535, '#9aa5bd', 3), TABLE)
def side(x, y, s=1, load=False):  # a child seen from the side, facing right, ankle at x
    b = rect(-16, 20, 30, 150, '#4f5d80', 8) + path('M-18,168 L44,168 L44,186 L-18,186Z', '#7a4a2e') + rect(-28, -110, 56, 140, '#5fae9a', 18) + circ(4, -160, 40, SKIN) + path('M34,-196 Q-44,-226 -40,-140 Q-20,-150 -10,-178 Q20,-176 34,-196Z', HAIR) + dot(26, -162, 4) + path('M24,-142 L36,-144', 'none', 4) + poly([(42, -162), (52, -152), (41, -150)], SKIN)
    b += (rect(28, -100, 62, 100, BLUE, 14) + path('M30,-92 Q0,-112 -14,-92 L-10,-20 L30,-10', 'none', 9, '#2f6aa3')) if load else ''
    return sc(b + path('M0,-84 L4,10', 'none', 20, INK) + path('M0,-84 L4,10', 'none', 13, SKIN) + circ(0, -88, 7, RED) + circ(0, 168, 7, RED), x, y, s)
def door(x): return rect(x - 150, 70, 150, 500, '#e5d3ae', 0) + rect(x - 30, 70, 30, 500, '#8a5a34', 0) + rect(0, 560, 800, 40, '#c9a06a', 0)
def measure(load): return door(330) + side(345, 372, 1.05, load) + rot(ruler(150), 375, 262) .replace('<g', '<g opacity=".92"') + path('M520,262 L452,262', 'none', 24, INK) + path('M520,262 L452,262', 'none', 17, '#c98a5e') + L(540, 262, "helper's hand|with a ruler", 'start') + thin(360, 548, 470, 520) + L(480, 528, 'ankle bone at the edge', 'start', 24)
put('setup.a5.0', 'Measure from the edge to your shoulder', measure(False) + L(90, 150, 'door|frame') + thin(130, 160, 305, 190))
put('setup.a5.1', 'Now with the bag in front', rot(bag(), 130, 200) + rot(bottle(-46, .8) + bottle(0, .8) + bottle(46, .8), 130, 370) + L(130, 470, '3 bottles|= 3 kilograms') + side(420, 372, 1.05, True) + rect(0, 560, 800, 40, '#c9a06a', 0) + arr(200, 250, 320, 290) + L(560, 250, 'bag on|your front', 'start') + L(560, 390, 'stand here|for 1 minute', 'start'))
put('setup.a6.0', 'Three rules', page(110, 80, 580, 490) + ''.join(big(150, 175 + k * 155, t, 42, c, 'start') + L(150, 212 + k * 155, u, 'start', 24) + rect(500, 110 + k * 155, 160, 125, '#f7f5ee', 6) + L(580, 180 + k * 155, 'drawing', size=24) for k, (t, c, u) in enumerate((('ASK', TEAL, 'before you touch|someone'), ('RESPECT', BLUE, 'a no, at once'), ('TELL', RED, 'a grown-up you|trust')))), TABLE)
def say(x, y, w, h, t, tx, ty): return poly([(x + w / 2 - 14, y + h - 4), (x + w / 2 + 14, y + h - 4), (tx, ty)], WHITE) + rect(x, y, w, h, WHITE, 20) + L(x + w / 2, y + h / 2 + (8 if '|' not in t else -6), t, size=26)
put('setup.a6.1', 'Practise asking, and hearing the answer', child(230, 400, 1.1) + child(570, 400, 1.1, '#e39a6b', 'plait') + say(70, 90, 300, 90, 'May I hug you?', 230, 235) + say(440, 90, 290, 110, 'Yes, no,|or not now.', 570, 240))
put('setup.a6.2', 'A box for questions', rot(box(True), 300, 300, 0, 2.4) + rot(rect(-50, -30, 100, 60, WHITE, 3) + big(0, 12, '?', 34), 300, 165, -4) + arr(440, 130, 360, 200) + L(520, 120, 'a question') + rot(slips(4), 640, 350, 0, 1.2) + L(640, 465, 'paper slips') + L(300, 490, 'a slit in the lid'), TABLE)
def zones(): return page(30, 90, 740, 420) + thin(300, 90, 300, 510, INK, 6) + thin(540, 90, 540, 510, INK, 6) + L(165, 130, 'Start', size=28) + L(420, 130, 'Past gate 1', size=28) + L(655, 130, 'At the egg cell', size=27) + circ(655, 430, 46, PALE) + L(300, 550, 'gate 1', col=RED) + L(540, 550, 'gate 2', col=RED) + thin(300, 512, 300, 526, RED, 5) + thin(540, 512, 540, 526, RED, 5)
put('setup.e1.0', 'Three zones and two gates', zones(), TABLE)
put('setup.e1.1', 'Only a 6 gets through a gate', zones() + beans(5, 2, 100, 220, 60, 60) + bean(360, 250) + arr(200, 250, 335, 250, RED) + rot(die(6), 225, 430, -8), TABLE)
put('setup.e1.2', '18 beans start', zones() + beans(18, 6, 75, 210, 36, 50), TABLE)
put('setup.e1.3', 'All 72 beans start', zones() + beans(72, 9, 55, 160, 27, 42), TABLE)
CO = ('Run', 'Started', 'Past|gate 1', 'Arrived', 'At least|one?')
put('setup.e1.4', 'Look down the last column', page(40, 80, 720, 490) + ''.join(L(110 + k * 145, 115 if '|' in t else 130, t, size=24) for k, t in enumerate(CO)) + ''.join(thin(40, 160 + k * 58, 760, 160 + k * 58, INK, 3) for k in range(7)) + ''.join(thin(182 + k * 145, 80, 182 + k * 145, 570, INK, 3) for k in range(4)) + ''.join(big(110, 198 + k * 58, str(k + 1), 26) + big(255, 198 + k * 58, n, 26) for k, n in enumerate(('6', '6', '6', '18', '18', '18', '72'))) + f'<rect x="620" y="84" width="136" height="482" fill="none" stroke="{RED}" stroke-width="7" rx="8"/>', TABLE)
put('setup.e2.0', 'Your two questions and your table', page(50, 80, 700, 490) + L(80, 135, '1  Was the baby born before, on|or after the due date?', 'start', 26) + L(80, 215, '2  By about how many days?', 'start', 26) + ''.join(thin(50, 250 + k * 80, 750, 250 + k * 80, INK, 3) for k in range(4)) + ''.join(thin(225 + k * 175, 250, 225 + k * 175, 570, INK, 3) for k in range(3)) + ''.join(L(137 + k * 175, 285, t, size=24) for k, t in enumerate(('whose|birth', 'before, on|or after', 'how many|days', 'chosen by|doctors?'))), TABLE)
put('setup.e2.2', 'One square up for each baby', page(70, 80, 660, 490) + ''.join(thin(150, 480 - k * 34, 690, 480 - k * 34, '#b9cfe2', 2) for k in range(11)) + ''.join(thin(150 + k * 36, 120, 150 + k * 36, 480, '#b9cfe2', 2) for k in range(16)) + arr(150, 480, 150, 105) + thin(150, 480, 700, 480, INK, 5) + ''.join(L(x, 515, t, size=25) for x, t in ((240, 'before'), (420, 'on the date'), (600, 'after'))) + ''.join(big(128, 488 - k * 34, str(k), 23) for k in (0, 2, 4, 6, 8, 10)) + L(420, 556, 'when the baby came', size=24), TABLE)
def track(extra=''):
    P = [(95 + (k % 5 if (k // 5) % 2 == 0 else 4 - k % 5) * 152, 150 + (k // 5) * 112) for k in range(20)]
    return ''.join(thin(*P[k], *P[k + 1], '#b59a66', 16) for k in range(19)) + ''.join(circ(x, y, 38, RED if (k + 1) % 4 == 0 else WHITE) + big(x, y + 11, str(k + 1), 30, WHITE if (k + 1) % 4 == 0 else INK) for k, (x, y) in enumerate(P)) + extra
put('setup.g1.0', 'The track', track() + L(95, 98, 'ovary', size=26) + L(95, 560, 'womb lining', size=26) + L(480, 560, 'red: you must stop here', size=26, col=RED), TABLE)
put('setup.g1.1', 'You rolled 5, but space 4 is red, so stop there', track(rot(die(5, .6), 590, 557, 8) + bean(247, 192, 0, 1.3) + arr(270, 205, 545, 205, TEAL, 7)) + L(330, 560, 'from space 2 to space 4', size=26, col=TEAL), TABLE)
put('setup.g1.2', 'The score sheet', page(70, 90, 660, 450) + ''.join(thin(70, y, 730, y, INK, 3) for y in (190, 306, 422)) + thin(260, 90, 260, 540, INK, 3) + thin(500, 90, 500, 540, INK, 3) + L(165, 150, 'player', size=26) + L(380, 130, 'went back|to space 1', size=26) + L(615, 150, 'turns', size=26) + ''.join(L(165, 258 + k * 116, f'player {k+1}') for k in range(3)) + ''.join(thin(340 + j * 22, 225 + k * 116, 340 + j * 22, 272 + k * 116, INK, 5) for k, n in enumerate((2, 0, 1)) for j in range(n)) + ''.join(thin(560 + j * 14, 225 + k * 116, 560 + j * 14, 272 + k * 116, INK, 4) for k, n in enumerate((9, 7, 8)) for j in range(n)) + L(400, 575, 'an example: one line for each time', size=24), TABLE)
card = lambda x, y, t, w=300, h=190: rect(x + 8, y + 8, w, h, '#d9c9a3', 12) + rect(x, y, w, h, WHITE, 12) + L(x + w / 2, y + h / 2 - 12, t, size=26)
put('setup.g2.0', 'Cards face up, beans beside them', ''.join(rect(150 + k * 7, 190 + k * 7, 340, 230, WHITE, 12) for k in range(4)) + L(341, 300, 'A sperm cell carries|23 chromosomes.', size=26) + rot(bowl(), 640, 340, 0, 1.3) + beans(5, 5, 596, 308, 22, 10) + L(640, 440, 'beans for|extra points'), TABLE)
put('setup.g2.1', 'Choose one, and say why', card(40, 200, 'A claim|to think about') + child(460, 400, 1.05, '#e39a6b', 'plait') + ''.join(rect(570, 110 + k * 120, 210, 84, c, 20) + L(675, 160 + k * 120 - (14 if '|' in t else 0), t, size=26) for k, (t, c) in enumerate((('true', '#bfe3cf'), ('false', '#f5c9c2'), ('nobody|knows yet', '#f8e2a0')))), TABLE)
put('setup.g2.2', 'Nobody knows yet', ''.join(rect(40 + k * 148, 180, 132, 190, WHITE, 10) + big(106 + k * 148, 300, '?', 74, TEAL) for k in range(5)) + L(400, 450, 'Which one would you like to find out?', size=27), TABLE)
put('setup.p1.0', 'Three questions to ask', page(130, 90, 540, 470) + ''.join(L(165, 145 + k * 145, t, 'start', 27) + thin(165, 185 + k * 145, 635, 185 + k * 145, '#9aa5bd', 3) + thin(165, 220 + k * 145, 635, 220 + k * 145, '#9aa5bd', 3) for k, t in enumerate(('How did you know I was coming?', 'Who was there to welcome me?', 'Who has helped to raise me?'))), TABLE)
put('setup.p1.1', 'Fold three sheets together', ''.join(path(f'M400,{470+k*9} L{120-k*6},{440+k*9} L{120-k*6},{200+k*9} L400,{230+k*9} L{680+k*6},{200+k*9} L{680+k*6},{440+k*9}Z', c) for k, c in ((2, '#f0b97d'), (1, WHITE), (0, WHITE))) + thin(400, 230, 400, 470) + thin(400, 285, 400, 320, RED, 9) + thin(400, 385, 400, 420, RED, 9) + thin(408, 300, 500, 130, INK, 3) + L(520, 118, 'two staples in the fold') + thin(130, 455, 180, 530, INK, 3) + L(260, 556, 'outer sheet: the cover') + L(260, 340, 'page 4') + L(540, 340, 'page 5'), TABLE)
put('setup.p1.2', 'Your book', path('M400,500 L90,460 L90,120 L400,160 L710,120 L710,460Z', WHITE) + thin(400, 160, 400, 500) + egg(210, 270, 56) + sperm(330, 250, .7, 170) + L(245, 395, 'true for|everyone', size=26) + rect(450, 190, 220, 160, '#f7f5ee', 4) + L(560, 262, 'your|drawing', size=25) + L(560, 395, 'only for|your family', size=26) + L(400, 560, 'pages 1 to 4, then pages 5 to 8', size=26), TABLE)
towel = lambda: path('M60,330 L700,330 L740,430 L30,430Z', '#f3f1ea') + path('M60,330 Q380,350 700,330 L710,352 Q380,385 52,352Z', '#dcd8cc', 3) + path('M36,412 Q380,392 734,412', 'none', 3, '#b9b4a4')
put('setup.c1.0', 'A towel channel, 30 centimetres long', towel() + circ(120, 385, 9, '#b98a2a') + thin(120, 372, 120, 290, INK, 3) + L(140, 275, 'mustard seed') + arr(150, 385, 590, 385, TEAL) + rect(120, 470, 480, 44, YEL, 4) + ''.join(thin(120 + k * 16, 470, 120 + k * 16, 488 if k % 10 else 498, INK, 2) for k in range(31)) + L(120, 548, '0', size=26) + L(600, 548, '30 cm', size=26), TABLE)
put('setup.c1.1', 'Three tries for each design', towel() + circ(330, 385, 9, '#b98a2a') + path('M150,180 L255,330', 'none', 16, '#8a5a34') + path('M250,322 L282,372', 'none', 24, '#3b3038') + L(110, 165, 'soft brush') + rect(360, 180, 150, 30, TEAL, 6) + ''.join(thin(368 + k * 12, 210, 368 + k * 12, 250, TEAL, 5) for k in range(12)) + L(435, 165, 'comb') + rot(phone(), 670, 195, 0, 1.35) + big(670, 200, '0:42', 24) + L(560, 205, 'timer') + page(150, 460, 500, 110) + L(400, 505, 'times:  1 ____   2 ____   3 ____', size=26) + L(400, 548, 'seed lost or crushed?  ____', size=24), TABLE)
hairs = ''.join(path(f'M{70+k*22},{y0} q{12},{d*14} {20},{d*26}', 'none', 4, DEEP) for k in range(30) for y0, d in ((230, 1), (440, -1)))
put('setup.c1.2', 'Inside an egg tube', rect(40, 130, 720, 410, '#c0506f', 10) + rect(40, 190, 720, 290, PINK, 0) + rect(40, 230, 720, 210, '#fdf1ee', 0) + hairs + cells(330, 345, 44, 4) + arr(430, 335, 560, 335, TEAL, 7) + L(655, 343, 'to the womb', col=TEAL) + L(400, 170, 'muscle', col=WHITE, size=28) + L(400, 522, 'muscle', col=WHITE, size=28) + L(160, 325, 'tiny hairs|on the wall') + L(330, 278, 'embryo', size=24) + L(400, 585, 'Cut open, so you can see inside', size=24))
put('setup.c2.0', 'Choose something for each part', rot(bowl(), 210, 320, 0, 2) + ''.join(path(f'M{130+k*18},{262+(k%3)*6} q12,-26 24,0', 'none', 6, RED) for k in range(8)) + bean(560, 290, 0, 2.6) + ''.join(path(f'M{532-k*3},{280+k*7} q-30,-14 -60,{k*6-8}', 'none', 5, BLUE) for k in range(5)) + L(210, 460, 'egg cell: a bowl,|with red threads in it') + L(580, 400, 'sperm cell: a bean,|with blue threads') + L(400, 560, 'The threads are the instructions. This is one idea.', size=24), TABLE)
put('setup.c2.1', 'Check the four rules', page(70, 80, 660, 490) + ''.join(rect(100, 115 + k * 112, 50, 50, WHITE, 6) + L(175, 136 + k * 112, t, 'start', 26) for k, t in enumerate(('two cells, one from each|of two people', 'each cell brings half|of the instructions', 'one sperm cell joins,|then the cell divides', 'explained in less than|two minutes'))), TABLE)
put('setup.c2.2', 'Explain it, and listen', child(250, 390, 1.15, '#e39a6b', 'plait') + rot(bowl(), 380, 440, 0, .8) + child(560, 455, .8) + say(480, 100, 210, 110, 'Why two?', 560, 320))

"""Drawings for sci.body.how-babies-grow.L4: python3 app/build/drawings_py/rw_babies_l4.py <out dir>   writes <key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from insects_l3 import wrap, circ, dot, line, poly, el, INK
from l45_h4 import rect, path, dashed
from l5_two_strands import big
from people_scene import person as fig, SKIN
from rw_babies_l3 import arr, lead, limb, cell, tube, baby, embryo, g, table, heart, RED, BLUE, GREEN, YEL, PINK, CELL, NUC, SK, SK2, WAT, WALL, PLA, HAIR, WOOD, PAPER, DOUGH

O = {}
GREY, DARK, PALE = '#a9a9b0', '#5a5f7d', '#f3e2b8'
REDS = ('#a8281c', '#d8402f', '#e8796b', '#f3b0a6', '#f9d8d2', '#fffdf5')
def put(k, *b): O[k] = wrap(''.join(b))
def L(x, y, s, size=27, a='middle', col=INK): return big(x, y, s, size, col, a)
def ls(x, y, *t, size=27, a='middle', gap=33): return ''.join(L(x, y + i * gap, s, size, a) for i, s in enumerate(t))
def title(s, size=34): return L(400, 62, s, size)
def helix(x1, x2, y, amp=26, n=4, w=6):
    P = lambda s: [(x1 + (x2 - x1) * i / 80, y + s * amp * math.sin(i / 80 * n * 2 * math.pi)) for i in range(81)]
    r = ''.join(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{DARK}" stroke-width="2.5"/>' for a, b in list(zip(P(1), P(-1)))[2::3])
    return r + line([(round(a, 1), round(b, 1)) for a, b in P(1)], w, f'stroke="{RED}"') + line([(round(a, 1), round(b, 1)) for a, b in P(-1)], w, f'stroke="{BLUE}"')
def nerve(x, y, s=1, n=190, f='#cdb7ea'):
    b = ''.join(line([(0, 0), (42 * math.cos(a), 42 * math.sin(a)), (62 * math.cos(a + .2), 62 * math.sin(a + .2))], 7) for a in (1.6, 2.4, 3.1, 3.9, 4.7))
    b += line([(20, 0), (n, 0)], 9) + ''.join(line([(n, 0), (n + 26, d)], 6) for d in (-20, 0, 20))
    return g(b + circ(0, 0, 30, f) + circ(0, 0, 11, '#7f62b3'), x, y, s)
def rbc(x, y, r=45): return circ(x, y, r, RED) + f'<circle cx="{x}" cy="{y}" r="{r * .48}" fill="#b02f20"/>'
def skin(x, y, s=1): return g(''.join(path(f'M{a} {b} q46 -22 92 0 q-46 22 -92 0Z', '#efbd94') + dot(a + 46, b, 6, SK2) for a, b in ((-92, -22), (0, -22), (-46, 2), (-92, 26), (0, 26))), x, y, s)
def muscle(x, y, s=1): return g(path('M-110 0 Q0 -50 110 0 Q0 50 -110 0Z', '#e2695c') + ''.join(line([(a, -18), (a, 18)], 3) for a in range(-60, 61, 20)), x, y, s)
def bone(x, y, s=1, r=0, h=200, f=PAPER): return g(rect(-20, -h / 2, 40, h, f, 6) + ''.join(circ(a, b, 27, f) for a in (-20, 20) for b in (-h / 2, h / 2)) + f'<rect x="-17" y="{-h / 2}" width="34" height="{h}" fill="{f}"/>', x, y, s, r)
def ball(x, y, r, f=CELL):
    b = circ(x, y, r, f); k = r * .25
    for d, n in ((.0, 1), (.38, 6), (.74, 12)): b += ''.join(circ(round(x + d * r * math.cos(2 * math.pi * i / n), 1), round(y + d * r * math.sin(2 * math.pi * i / n), 1), round(k * .8, 1), f) for i in range(n))
    return b
def bat(x, y, s=1, mode=0):
    """A hand in the womb: 0 flat, 1 finger lines with dying cells, 2 five fingers."""
    if mode < 2:
        b = path('M-34 150 L-34 70 C-120 40 -118 -110 0 -112 C118 -110 120 40 34 70 L34 150Z', '#dca47c')
        if mode:
            for i, a in enumerate((-58, -29, 0, 29, 58)):
                t = math.radians(a); b += line([(round(38 * math.sin(t)), round(30 - 38 * math.cos(t))), (round(116 * math.sin(t)), round(16 - 108 * math.cos(t)))], 17, f'stroke="{SK2}"')
            for a in (-43.5, -14.5, 14.5, 43.5):
                t = math.radians(a); b += ''.join(circ(round(r * math.sin(t)), round(14 - r * .97 * math.cos(t)), 8.5, GREY) for r in (62, 82, 102))
        return g(b, x, y, s)
    b = ''.join(limb([(38 * math.sin(math.radians(a)), 30 - 38 * math.cos(math.radians(a))), (l * math.sin(math.radians(a)), 30 - l * math.cos(math.radians(a)))], 27, '#dca47c') for a, l in ((-64, 104), (-27, 138), (-3, 146), (21, 138), (45, 116)))
    return g(b + path('M-34 150 L-34 74 C-62 56 -58 -6 -30 -14 L36 -14 C60 0 58 56 34 74 L34 150Z', '#dca47c') + f'<path d="M-44 20 C-40 0 -20 -12 0 -12 C24 -12 44 0 46 20Z" fill="#dca47c"/>', x, y, s)
def womb(x, y, s=1):
    """Womb, fluid, baby, cord, placenta."""
    b = path('M0 -230 C190 -230 240 -60 190 80 C160 170 70 220 40 250 L-40 250 C-70 220 -160 170 -190 80 C-240 -60 -190 -230 0 -230Z', WALL) + path('M0 -196 C150 -196 196 -50 156 66 C130 140 60 190 0 196 C-60 190 -130 140 -156 66 C-196 -50 -150 -196 0 -196Z', WAT)
    b += path('M52 -190 C140 -176 186 -90 168 10 C140 -10 120 -60 96 -100 C80 -130 56 -150 52 -190Z', PLA)
    b += tube('M118 -62 C70 -10 130 50 60 52 C20 54 0 62 -28 64', PINK, 12)
    return g(b + baby(-30, -40, 1.05), x, y, s)
def sheet(x, y, w, h, t=None): return rect(x, y, w, h, PAPER, 6) + (L(x + w / 2, y + 38, t, 26) if t else '')
def katori(x, y, s=1, f='#e0574a'): return g(path('M-70 0 C-66 60 -40 70 0 70 C40 70 66 60 70 0Z', '#c6ccd6') + el(0, 0, 70, 15, f), x, y, s)
def axes(x0, y0, x1, y1): return arr(x0, y0, x1, y0, INK, 5, 16) + arr(x0, y0, x0, y1, INK, 5, 16)
def qm(x, y, r=34): return circ(x, y, r, YEL) + L(x, y + r * .36, '?', r * 1.15)

# --- the front pages
put('summary', title('All of these came from one cell'), cell(140, 320, 62), L(140, 430, 'one cell'), arr(225, 320, 320, 320), skin(470, 180, .95), L(470, 260, 'skin cells'), bone(690, 175, .55, 20), L(690, 275, 'bone'), nerve(420, 400, .9, 130), L(460, 500, 'nerve cell'), rbc(690, 400, 52), L(690, 500, 'red blood cell'))
def hook():
    h = bat(330, 380, 2.1, 2).replace('#dca47c', SK)
    b = ''.join(line([(330 + 2.1 * 46 * math.sin(math.radians(a)), 380 + 2.1 * (30 - 46 * math.cos(math.radians(a)))), (330 + 2.1 * (l - 8) * math.sin(math.radians(a)), 380 + 2.1 * (30 - (l - 8) * math.cos(math.radians(a))))], 11, f'stroke="{PAPER}"') for a, l in ((-64, 104), (-27, 138), (-3, 146), (21, 138), (45, 116)))
    return h + b + ''.join(line([(330 + x * 9, 500 - abs(x) * 2), (330 + x * 26, 412)], 11, f'stroke="{PAPER}"') for x in (-2, -.9, .2, 1.3, 2.3))
put('hook', hook(), lead(590, 200, 408, 205), ls(600, 195, 'hard bone', 'inside', a='start'), lead(590, 440, 420, 470), ls(600, 435, 'soft skin', 'outside', a='start'))

# --- the cards
def splits():
    b = title('One cell divides, and divides again') + cell(80, 210, 44)
    for cx, pts in ((240, ((-26, 0), (26, 0))), (420, ((-26, -26), (26, -26), (-26, 26), (26, 26))), (630, tuple((a, c) for c in (-26, 26) for a in (-78, -26, 26, 78)))):
        b += ''.join(cell(cx + a, 210 + c, 27) for a, c in pts)
    b += arr(135, 210, 178, 210) + arr(305, 210, 355, 210) + arr(484, 210, 520, 210)
    return b + ''.join(L(x, 310, t, 30) for x, t in ((80, '1'), (240, '2'), (420, '4'), (630, '8'))) + arr(630, 335, 480, 410) + ball(400, 450, 80) + ls(510, 455, 'day 5: about 100 cells', 'in a little ball', a='start', size=25)
put('expl.0', splits())
put('expl.0.0', title('An egg cell and a sperm cell'), circ(300, 320, 150, '#f9d3d8'), circ(300, 320, 46, RED), L(300, 520, 'egg cell', 30), path('M560 320 Q610 290 650 320 T740 320', 'none', 6), el(538, 320, 26, 15, '#dce9f7'), L(640, 390, 'sperm cell', 30), L(400, 575, 'The egg cell is much bigger.', 25))
GEN = (('keratin', '#f0b04a'), ('haemoglobin', RED), ('clear protein', '#7cc4e8'), ('muscle part', '#c98ad0'), ('getting energy', GREEN))
def twocells():
    b = title('The same genes, but different ones are on')
    for x, nm, f, on in ((205, 'skin cell', '#fbe3cd', (0, 4)), (595, 'young red blood cell', '#f9d2cc', (1, 4))):
        b += rect(x - 180, 100, 360, 400, f, 70)
        for i, (t, c) in enumerate(GEN):
            o = i in on; b += rect(x - 145, 135 + i * 68, 290, 54, c if o else '#e4e1dc', 8) + L(x - 130, 171 + i * 68, t, 25, 'start', INK if o else '#77747e') + L(x + 130, 171 + i * 68, 'on' if o else 'off', 25, 'end', INK if o else '#77747e')
        b += L(x, 540, nm, 30)
    return b
put('expl.1', twocells())
put('expl.1.0', title('From DNA to a protein'), circ(170, 260, 140, '#fbe3cd'), circ(170, 260, 62, '#d9c4ee'), L(170, 269, 'nucleus', 25), L(170, 440, 'cell', 29), dashed([(228, 240), (330, 190)]), dashed([(228, 282), (330, 262)]), helix(330, 770, 226, 32, 5), rect(506, 180, 88, 92, 'none', 8, 'style="stroke-width:6"'), L(700, 165, 'DNA', 29), L(550, 165, 'a gene', 29), arr(550, 285, 550, 370), path('M490 430 C480 380 540 380 550 410 C570 380 630 390 610 440 C630 480 560 490 545 460 C520 490 480 470 490 430Z', GREEN), L(550, 530, 'a protein', 29))
def gurdon():
    b = title('The nucleus of a gut cell in an egg'); tad = lambda x, y, s=1: g(path('M40 0 Q100 -34 170 0 Q100 34 40 0Z', '#8fae6a') + el(0, 0, 58, 40, '#7f9e57') + circ(-28, -12, 7, INK), x, y, s)
    b += tad(110, 190, .9) + L(150, 275, '1. a tadpole') + arr(290, 190, 380, 190) + circ(480, 190, 62, '#f3c9a0') + circ(480, 190, 24, '#9b6fc4') + L(480, 290, '2. one gut cell') + arr(480, 310, 480, 360, '#9b6fc4') + L(505, 343, 'only the nucleus moves', 24, 'start')
    b += circ(480, 440, 74, '#7d8f6a') + circ(480, 440, 24, '#9b6fc4') + L(480, 550, '3. an egg without its own nucleus', 25) + arr(390, 440, 300, 440) + tad(110, 430, .9) + L(150, 500, '4. a whole tadpole', 25)
    return b
put('expl.2', gurdon())
put('expl.3', title('Four kinds of cell, four kinds of work'), cell(400, 320, 50), L(400, 400, 'early cell', 25), arr(350, 285, 270, 235), arr(450, 285, 530, 235), arr(350, 350, 270, 400), arr(450, 350, 530, 400), nerve(90, 170, .9, 130), ls(150, 262, 'nerve cell:', 'carries messages', size=25), muscle(650, 175), ls(650, 245, 'muscle cell:', 'shortens and pulls', size=25), rbc(150, 420, 50), ls(150, 510, 'red blood cell:', 'carries oxygen', size=25), skin(650, 425), ls(650, 510, 'skin cells:', 'cover and protect', size=25))
put('expl.4', title('What happens when a stem cell divides'), cell(400, 170, 62, '#e9d9f6', '#9b6fc4'), L(490, 178, 'stem cell', 28, 'start'), arr(350, 235, 250, 320), arr(450, 235, 550, 320), cell(210, 390, 62, '#e9d9f6', '#9b6fc4'), skin(600, 385, 1.1), ls(210, 495, 'one stays', 'a stem cell'), ls(600, 495, 'one goes on and', 'becomes a skin cell'))
def signal():
    b = title('A signal gets weaker as it spreads') + circ(70, 300, 42, YEL) + ls(70, 390, 'cells that', 'make it', size=25)
    n = (11, 9, 8, 5, 4, 3, 1, 1, 0); col = ('#8fb8dd',) * 3 + ('#a9d6a0',) * 3 + ('#f4d58a',) * 3; import random; R = random.Random(4)
    for i in range(9):
        x = 155 + i * 74; b += circ(x, 300, 34, col[i]) + circ(x, 300, 10, '#fffdf5')
        for k in range(n[i]): b += dot(x - 30 + (k % 4) * 20 + R.randint(-3, 3), 222 - (k // 4) * 18 + R.randint(-3, 3), 6, RED)
    for i, t in enumerate(('job 1', 'job 2', 'job 3')):
        x = 229 + i * 222; b += line([(x - 100, 365), (x + 100, 365)], 5) + L(x, 405, t, 30)
    return b + dot(75, 500, 7, RED) + L(92, 509, 'the signal: a lot on the left, very little on the right', 25, 'start')
put('expl.5', signal())
def receptor():
    b = title('How a cell senses a signal') + path('M-10 610 V360 Q400 250 810 360 V610Z', '#fbe3cd') + L(400, 520, 'inside the cell', 29)
    for x, y in ((180, 322), (400, 306), (620, 322)): b += path(f'M{x - 32} {y - 48} V{y + 40} H{x + 32} V{y - 48} H{x + 20} A20 20 0 0 1 {x - 20} {y - 48}Z', BLUE)
    b += circ(400, 258, 18, RED) + ''.join(circ(x, y, 18, RED) for x, y in ((250, 150), (330, 190), (560, 130))) + arr(560, 160, 612, 225, RED, 5, 15)
    return b + L(600, 125, 'signal', 28, 'start') + ls(170, 410, 'a protein on', 'the outside', size=26)
put('expl.5.0', receptor())
def fly():
    egg = '<defs><linearGradient id="q"><stop offset="0" stop-color="#a8281c"/><stop offset=".6" stop-color="#f3b0a6"/><stop offset="1" stop-color="#fffdf5"/></linearGradient></defs>'
    b = title('A signal in the egg of a fruit fly') + egg + el(400, 190, 250, 80, 'url(#q)') + L(95, 198, 'a lot', 27) + L(705, 198, 'little', 27) + arr(210, 290, 210, 350) + arr(590, 290, 590, 350)
    b += el(480, 435, 130, 44, '#d9a75f') + ''.join(line([(x, 398), (x, 472)], 4) for x in (470, 510, 550)) + el(340, 430, 58, 48, '#c08a45') + circ(250, 430, 40, '#d9a75f') + el(238, 420, 17, 22, RED) + el(460, 385, 130, 24, '#dff0f7', 6) + ''.join(line([(x, 470), (x - 14, 520)], 5) for x in (310, 345, 380))
    return b + L(150, 440, 'head', 29) + L(690, 440, 'tail end', 29)
put('expl.6', fly())
def mangold(): return title('What Hilde Mangold did') + circ(190, 300, 125, PALE) + circ(590, 300, 125, DARK) + el(208, 190, 40, 17, '#fffdf5') + arr(250, 178, 480, 268) + el(486, 300, 16, 38, '#fffdf5') + L(190, 470, 'pale newt embryo', 28) + L(590, 470, 'dark newt embryo', 28) + L(590, 505, '(the host)', 26) + ls(385, 120, 'a tiny piece is moved', size=26) + L(190, 306, 'back at the top', 24) + L(400, 565, 'Each embryo is about 2 millimetres wide.', 25)
put('expl.7', mangold())
def second():
    nb = path('M-170 0 C-190 -60 -110 -78 -70 -50 C10 -70 110 -40 210 0 C110 30 -10 54 -70 40 C-110 66 -170 50 -170 0Z', DARK)
    b = title('Afterwards: a second body') + f'<g transform="translate(420 350) scale(.82 -.82)">{nb}' + circ(-130, -18, 9, '#fffdf5') + path('M-60 -40 C0 -52 60 -40 110 -22 C60 -24 0 -30 -60 -26Z', '#fffdf5') + '</g>'
    b += g(nb + circ(-130, -18, 9, '#fffdf5'), 420, 250, 1.1) + f'<path d="M335 270 C380 262 440 262 480 268 L470 332 C430 342 380 340 340 334Z" fill="{DARK}"/>' + path('M484 280 Q464 302 478 324', 'none', 5)
    b += L(420, 145, 'the first body', 28) + ls(685, 400, 'the second body,', 'joined at the belly', size=26)
    return b + lead(620, 480, 455, 384) + ls(630, 510, 'pale cells from', 'the moved piece', size=26) + lead(190, 480, 365, 345) + ls(190, 510, 'dark cells that', 'belonged to the host', size=26)
put('expl.7.0', second())
def twins():
    b = L(20, 45, 'identical twins', 30, 'start') + L(20, 340, 'non-identical twins', 30, 'start') + dashed([(20, 292), (780, 292)])
    b += ball(90, 165, 50) + arr(155, 145, 250, 110) + arr(155, 185, 250, 220) + ball(300, 105, 36) + ball(300, 225, 36)
    for y in (105, 225, 405, 525): b += arr(350, y, 450, y) + baby(530, y - 28, .46)
    for y in (405, 525): b += circ(90, y, 42, '#f9d3d8') + circ(90, y, 12, RED) + path(f'M158 {y} q14 -12 26 0 t26 0', 'none', 5) + el(150, y, 13, 8, '#dce9f7') + arr(222, y, 258, y) + ball(305, y, 36)
    return b + ls(600, 155, 'one ball splits:', 'same genes', size=24, a='start') + ls(600, 455, 'two egg cells:', 'different genes', size=24, a='start')
put('expl.8', twins())
put('expl.9', title('How your hand got its fingers'), bat(140, 260, 1, 0), bat(400, 260, 1, 1), bat(665, 260, 1, 2), arr(252, 300, 290, 300), arr(512, 300, 548, 300), ls(140, 455, 'about 5 weeks', 'flat, no fingers', size=26), ls(400, 455, 'about 7 weeks', 'grey cells are dying', size=26), ls(665, 455, 'about 8 weeks', 'five fingers', size=26), L(400, 565, 'Much larger than in real life.', 25))
def feet():
    T = ((-70, -150), (0, -180), (70, -150)); fo = lambda f: line([(0, 110), (0, 0)], 34) + line([(0, 110), (0, 0)], 26, f'stroke="{f}"') + ''.join(limb([(0, 0), p], 22, f) + poly([(p[0] * 1.02 - 8, p[1] - 8), (p[0] * 1.02 + 8, p[1] - 8), (p[0] * 1.1, p[1] - 30)], DARK) for p in T)
    return title('Three front toes on each foot') + g(fo('#eab54a') + limb([(0, 20), (44, 62)], 16, '#eab54a'), 210, 340, 1) + g(path('M0 10 L-76 -152 Q-36 -140 0 -182 Q36 -140 76 -152Z', '#f6b26a') + fo('#e8893b'), 590, 340, 1) + ls(210, 500, "a chick's foot:", 'the toes are separate') + ls(590, 500, "a duck's foot:", 'skin between the toes')
put('expl.10', feet())
def frogs():
    bd = lambda t: (path(f'M34 -6 Q{50 + t * .6} -36 {40 + t} 0 Q{50 + t * .6} 36 34 6Z', '#8fae6a') if t else '') + el(0, 0, 58, 42, '#7f9e57') + circ(-30, -22, 11, '#dfe8b8') + dot(-32, -23, 5)
    lg = limb([(24, 24), (62, 44), (34, 66)], 12, '#7f9e57') + limb([(-26, 30), (-44, 62)], 10, '#7f9e57')
    return title('The tail of a tadpole goes away') + g(bd(130), 110, 290) + g(lg + bd(56), 405, 290) + g(lg + bd(0), 670, 290) + arr(285, 290, 330, 290) + arr(535, 290, 585, 290) + ls(150, 410, 'tadpole:', 'a long tail') + ls(415, 410, 'young frog:', 'a short tail') + ls(670, 410, 'frog:', 'no tail')
put('expl.10.0', frogs())
def inwomb(): return womb(330, 300, 1.12) + lead(620, 120, 505, 200) + L(630, 128, 'placenta', 29, 'start') + lead(620, 250, 440, 300) + L(630, 258, 'cord', 29, 'start') + lead(620, 380, 470, 400) + L(630, 388, 'fluid', 29, 'start') + lead(620, 500, 490, 458) + L(630, 508, 'womb', 29, 'start')
put('expl.11', inwomb()); put('term.7', inwomb())
def villus():
    b = rect(20, 90, 760, 400, '#d98a92', 20) + path('M330 490 V330 C240 330 170 300 180 210 C188 150 262 160 270 214 C290 240 330 240 340 200 C340 130 460 130 460 200 C470 240 510 240 530 214 C538 160 612 150 620 210 C630 300 560 330 470 330 V490Z', '#f6ded6', 7)
    b += tube('M375 490 V330 C300 300 230 300 225 220', RED, 15) + tube('M400 490 V190', RED, 15) + tube('M425 490 V330 C500 300 570 300 575 220', RED, 15)
    b += L(140, 140, "mother's blood", 27) + arr(50, 275, 205, 275, BLUE) + ls(45, 215, 'oxygen', 'and food', size=25, a='start', gap=29) + arr(600, 290, 735, 340, INK) + ls(640, 385, 'carbon dioxide', 'and waste', size=24, gap=29)
    return title('One branch inside the placenta') + b + lead(560, 130, 455, 172) + L(570, 138, 'thin wall', 27, 'start') + lead(300, 545, 378, 455) + L(290, 553, "baby's blood", 27, 'end') + L(440, 553, 'to and from the cord', 25, 'start')
put('expl.11.0', villus())
put('expl.12', title('About 12 square metres, folded up small'), rect(60, 140, 400, 300, '#dfeadb', 2), ''.join(line([(60 + i * 100, 140), (60 + i * 100, 440)], 3) for i in (1, 2, 3)), ''.join(line([(60, 140 + i * 100), (460, 140 + i * 100)], 3) for i in (1, 2)), L(260, 122, '4 metres', 27), L(478, 300, '3 m', 27, 'start'), ls(260, 485, "the surface of all its branches,", 'as big as this floor', size=25), arr(545, 290, 615, 290), circ(672, 290, 11, PLA), ls(672, 360, 'the placenta', 'on the same scale', '(20 cm wide)', size=23))
def lungs(x, air, t):
    f = '#cfe9f7' if air else '#8ec3de'; w = 1.15 if air else .85
    l = lambda s: f'<g transform="translate({x + s * 78} 250) scale({s * w} {w})">' + path('M-26 -96 C20 -130 60 -40 66 60 C60 96 0 80 -26 60Z', f) + '</g>'
    b = l(-1) + l(1) + line([(x, 110), (x, 190)], 16) + line([(x, 110), (x, 190)], 8, f'stroke="{f}"') + line([(x - 42, 212), (x, 188), (x + 42, 212)], 8) + heart(x, 330, 1.5)
    if air: b += arr(x - 34, 312, x - 88, 262) + arr(x + 88, 262, x + 34, 312)
    else: b += path(f'M{x + 22} 322 C{x + 150} 360 {x + 110} 400 {x + 20} 420', 'none', 7, RED) + arr(x + 40, 415, x + 10, 423) + path(f'M{x - 30} 312 L{x - 66} 282', 'none', 3, RED)
    return b + L(x, 82, t, 29)
put('expl.13', lungs(200, 0, 'before birth'), lungs(600, 1, 'after the first breath'), ls(200, 480, 'Lungs full of fluid.', 'Most of the blood', 'goes past them.', size=26), ls(600, 480, 'Lungs full of air.', 'Blood flows in, and', 'back with oxygen.', size=26), line([(400, 90), (400, 560)], 3))
H = ((0, 50), (1, 75), (2, 87), (3, 95), (4, 102), (5, 109), (6, 115), (7, 121), (8, 127), (9, 132), (10, 138), (11, 144), (12, 151), (13, 158), (14, 163), (15, 166), (16, 168), (17, 169), (18, 170), (20, 170))
gx, gy = lambda a: 110 + a * 32, lambda h: 500 - h * 2.2
def growth():
    b = title('How tall one child was at each age') + axes(110, 500, 780, 90) + line([(gx(a), round(gy(h), 1)) for a, h in H], 7, f'stroke="{RED}"')
    b += ''.join(line([(gx(a), 500), (gx(a), 509)], 4) + L(gx(a), 537, str(a), 25) for a in (0, 2, 5, 10, 15, 20)) + ''.join(line([(101, gy(h)), (110, gy(h))], 4) + L(94, gy(h) + 9, str(h), 25, 'end') for h in (50, 100, 150))
    return b + L(440, 575, 'age in years', 26) + L(125, 100, 'height in centimetres', 25, 'start') + ls(200, 395, 'fast', '(0 to 2)', size=25, a='start') + ls(350, 310, 'slow and steady', '(3 to 10)', size=25, a='start') + ls(500, 240, 'fast again', '(about 11 to 14)', size=25, a='start') + L(700, 108, 'stops', 25)
put('expl.14', growth())
put('expl.14.0', title('Centimetres gained in the first year'), line([(120, 480), (760, 480)], 5), ''.join(rect(160 + i * 150, 480 - v * 30, 100, v * 30, c, 4) + L(210 + i * 150, 468 - v * 30, f'{v} cm', 30) + L(210 + i * 150, 520, t, 26) for i, (v, t, c) in enumerate(((11, '0 to 3', RED), (6, '3 to 6', '#e8796b'), (4, '6 to 9', '#f3b0a6'), (4, '9 to 12', '#f3b0a6')))), L(440, 565, 'age in months', 27))
def own():
    b = title('Three healthy children, three lines') + axes(110, 500, 640, 100)
    for n, o, c in (('Asha', 12, BLUE), ('Meher', 0, GREEN), ('Kabir', -12, RED)):
        P = [(round(110 + (a - 2) * 62), round(470 - (h + o * (.5 + a / 20) - 75) * 4.4)) for a, h in H[2:11]]; b += line(P, 6, f'stroke="{c}"') + ''.join(dot(*p, 7, c) for p in P) + L(P[-1][0] + 16, P[-1][1] + 9, n, 29, 'start')
    return b + ''.join(L(110 + (a - 2) * 62, 535, str(a), 25) for a in range(2, 11, 2)) + L(360, 575, 'age in years', 26) + L(130, 115, 'height', 26, 'start')
put('expl.15', own())
def femur(x, top, bot):
    return rect(x - 24, top + 20, 48, bot - top - 40, PAPER, 4) + ''.join(circ(x + a, y, 32, PAPER) for a in (-20, 20) for y in (top, bot)) + f'<rect x="{x - 36}" y="{top - 20}" width="72" height="40" fill="{PAPER}"/><rect x="{x - 36}" y="{bot - 20}" width="72" height="40" fill="{PAPER}"/>' + rect(x - 30, top + 32, 60, 18, BLUE, 3) + rect(x - 30, bot - 50, 60, 18, BLUE, 3)
put('expl.16', title('A thigh bone gets longer'), femur(210, 190, 440), femur(600, 150, 480), arr(300, 315, 500, 315), L(400, 295, '2 years later', 26), lead(360, 200, 244, 230), L(370, 208, 'growth plate', 27, 'start'), lead(360, 430, 244, 400), L(370, 438, 'growth plate', 27, 'start'), L(210, 550, 'shorter', 28), L(600, 565, 'longer', 28))
def xray():
    b = rect(170, 90, 460, 490, '#14182b', 14); W = '#eef1f6'
    R = lambda x, y, w, h, r: f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="6" fill="{W}" transform="translate({x} {y}) rotate({r})"/>'
    for x, y, r, seg in ((335, 440, -16, (88, 52, 32, 22)), (372, 428, -5, (92, 60, 40, 24)), (408, 428, 4, (88, 56, 38, 24)), (443, 440, 14, (78, 44, 30, 20))):
        t = math.radians(r)
        for h in seg:
            b += R(x, y, 20, h, r) ; x += (h + 5) * math.sin(t); y -= (h + 5) * math.cos(t); b += R(x, y, 20, 6, r); x += 12 * math.sin(t); y -= 12 * math.cos(t)
    x, y, r = 310, 470, -48; t = math.radians(r)
    for h in (56, 42, 30): b += R(x, y, 20, 6, r); x += 11 * math.sin(t); y -= 11 * math.cos(t); b += R(x, y, 20, h, r); x += (h + 7) * math.sin(t); y -= (h + 7) * math.cos(t)
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}"/>' for x, y, r in ((358, 468, 11), (388, 462, 13), (416, 466, 11), (372, 494, 9), (402, 492, 10), (428, 488, 8))) + f'<rect x="352" y="516" width="44" height="8" rx="3" fill="{W}"/><rect x="352" y="530" width="44" height="50" fill="{W}"/><rect x="410" y="520" width="24" height="7" rx="3" fill="{W}"/><rect x="410" y="533" width="24" height="47" fill="{W}"/>'
    return title("A child's hand on an X-ray") + b + f'<line x1="650" y1="520" x2="402" y2="527" stroke="{YEL}" stroke-width="4"/>' + ls(655, 510, 'thin gap:', 'a growth', 'plate', size=25, a='start')
put('expl.16.0', xray())
def skull(lab=True):
    b = el(400, 320, 190, 225, '#f3ead6') + line([(400, 97), (400, 170)], 9) + line([(400, 262), (400, 470)], 9) + line([(212, 250), (320, 220)], 9) + line([(588, 250), (480, 220)], 9) + line([(400, 470), (262, 480)], 9) + line([(400, 470), (538, 480)], 9)
    b += poly([(400, 160), (486, 220), (400, 290), (314, 220)], '#f0a3a0') + poly([(400, 448), (420, 478), (380, 478)], '#f0a3a0') + path('M376 98 Q400 66 424 98Z', SK)
    return title("A baby's skull seen from above") + b + lead(604, 150, 450, 215) + ls(612, 125, 'large soft spot:', 'closes between', '1 and 2 years', size=23, a='start', gap=29) + lead(640, 470, 412, 470) + ls(650, 465, 'small', 'soft spot', size=24, a='start', gap=29) + lead(150, 380, 290, 380) + ls(140, 375, 'skull', 'plate', size=25, a='end') + L(260, 110, 'nose', 25, 'end') + line([(268, 102), (376, 92)], 3)
put('expl.17', skull()); put('term.14', skull())
def syn():
    b = title('Where one nerve cell meets the next') + path('M-10 250 H230 C260 170 380 170 385 320 C380 470 260 470 230 390 H-10Z', '#cdb7ea') + path('M810 210 H520 C450 210 430 270 430 320 C430 370 450 430 520 430 H810Z', '#bfe3c0')
    b += ''.join(circ(x, y, 9, RED) for x, y in ((300, 260), (330, 300), (290, 330), (330, 370), (300, 400), (408, 265), (404, 305), (410, 345), (405, 385))) + arr(70, 320, 190, 320, INK)
    return b + L(130, 220, 'first nerve cell', 27) + L(620, 330, 'next nerve cell', 27) + lead(408, 510, 408, 440) + L(408, 545, 'the tiny gap', 28) + lead(250, 510, 300, 410) + L(200, 545, 'chemical', 28) + L(130, 365, 'message', 25)
put('expl.18', syn())
def paths():
    b = title('The path you use gets stronger')
    for y, t, w, c in ((210, 'first try', 4, 5), (450, 'after many tries', 17, 3)):
        X = (110, 300, 490, 680); b += line([(110, y), (680, y)], w) + (line([(300, y), (395, y + 84)], 5) if w == 4 else dashed([(300, y), (395, y + 84)], GREY, 3)) + ''.join(circ(x, y, 32, '#cdb7ea') + circ(x, y, 11, '#7f62b3') for x in X) + circ(405, y + 90, 24, '#e6dcf3') + L(110, y - 58, t, 29, 'start')
    return b + ls(440, 296, 'a connection that', 'is hardly used', size=25, a='start') + L(440, 548, 'this one has got weak', 25, 'start')
put('expl.18.0', paths())
def pots():
    pot = lambda x, s: path(f'M{x - 80} 400 H{x + 80} L{x + 58} 510 H{x - 58}Z', '#c96b43') + el(x, 400, 80, 18, s)
    lf = lambda x, y, s, c: el(x - 26 * s, y, 28 * s, 12 * s, c, 25) + el(x + 26 * s, y - 8 * s, 28 * s, 12 * s, c, -25)
    return title('The same seeds in different soil') + pot(200, '#4b3324') + pot(600, '#d8c08c') + line([(200, 398), (200, 130)], 8, f'stroke="{GREEN}"') + ''.join(lf(200, y, 1.3, GREEN) for y in (150, 215, 280, 345)) + line([(600, 398), (600, 320)], 6, f'stroke="{GREEN}"') + lf(600, 325, .8, '#a9c46a') + lf(600, 365, .7, '#a9c46a') + rect(345, 190, 110, 140, PAPER, 6) + ls(400, 250, 'same', 'seeds') + L(200, 555, 'rich soil', 29) + L(600, 555, 'poor soil', 29)
put('expl.19', pots())

# --- flashcards
put('term.0', title('The DNA of one cell, pulled out straight'), circ(110, 300, 62, '#fbe3cd'), circ(110, 300, 26, '#d9c4ee'), L(110, 400, 'one cell', 27), helix(185, 760, 200, 24, 9, 5), L(480, 270, 'much enlarged', 24), g(fig(0, 0, 1, GREEN, grown=True, hair='bun', skirt='#2f6fb5'), 330, 405, .78), arr(440, 560, 440, 330, INK, 5, 16), arr(440, 340, 440, 562, INK, 5, 16), ls(465, 435, 'about 2 metres long,', 'taller than most', 'grown-ups', a='start', size=26))
put('term.2', title('A stem cell in the bone marrow'), cell(400, 180, 66, '#e9d9f6', '#9b6fc4'), L(490, 190, 'stem cell', 29, 'start'), arr(350, 245, 200, 350), arr(400, 260, 400, 345), arr(450, 245, 600, 350), rbc(160, 420, 50), cell(400, 420, 54, '#f2eef8', '#7f62b3'), ''.join(el(x, y, 15, 10, '#eab08a', 20) for x, y in ((610, 400), (660, 425), (620, 450))), ls(160, 515, 'red', 'blood cell'), ls(400, 515, 'white', 'blood cell'), ls(640, 515, 'platelets, which', 'help stop bleeding', size=25))
def rice():
    b = title('About the same length') + g(path('M-6 -46 C-50 -48 -58 4 -28 12 C-22 40 -4 58 26 58 C48 58 56 40 46 30 C38 44 18 40 16 18 C40 2 34 -44 -6 -46Z', '#f0b49c') + circ(-8, 20, 9, RED) + el(6, 14, 7, 4, '#f0b49c', 30) + el(34, 50, 7, 4, '#f0b49c', -30), 250, 290, 3.1)
    b += el(560, 308, 48, 161, '#fffdf5') + path('M545 190 Q530 300 548 420', 'none', 3, '#d9c9a3') + dashed([(90, 147), (710, 147)], GREY) + dashed([(90, 470), (710, 470)], GREY)
    return b + L(250, 515, 'embryo, 4 weeks', 28) + L(560, 515, 'rice grain', 28) + lead(95, 400, 222, 354) + L(85, 430, 'heart', 27) + L(400, 568, 'Both are drawn very big.', 26)
put('term.6', rice())
put('term.8', title('The cells between the fingers'), bat(300, 300, 1.55, 1), lead(560, 190, 410, 220), ls(570, 180, 'grey: cells', 'that will die', a='start'), lead(560, 370, 397, 284), ls(570, 375, 'brown: lines that', 'become fingers', a='start', size=26))
put('term.9', title('An organiser moved to a new place'), circ(190, 290, 120, DARK), el(190, 185, 42, 18, YEL), lead(330, 130, 215, 178), L(340, 138, 'organiser', 28, 'start'), L(170, 460, 'a newt embryo', 28), circ(570, 290, 120, DARK), el(570, 185, 42, 18, YEL), el(462, 300, 18, 42, YEL), path('M448 250 C390 240 360 290 372 340 C384 380 440 370 452 348Z', DARK), ls(610, 460, 'with a second organiser,', 'a second body begins', size=26), lead(345, 510, 392, 355), L(335, 540, 'second body', 27))
put('term.11', title('Haemoglobin in a red blood cell'), rbc(180, 300, 120), ''.join(dot(180 + a, 300 + b, 5, '#5e120b') for a, b in ((-80, -40), (-60, 50), (-85, 10), (60, -70), (85, 0), (70, 55), (0, 90), (-10, -90), (30, 85))), dashed([(265, 300), (430, 190)]), dashed([(265, 300), (430, 410)]), ''.join(circ(560 + a, 300 + b, 62, '#c93a2b') + circ(560 + a, 300 + b, 21, '#bfe4f7') for a, b in ((-58, -58), (58, -58), (-58, 58), (58, 58))), L(180, 480, 'red blood cell', 28), ls(560, 480, 'one haemoglobin,', 'much enlarged'), lead(700, 150, 622, 236), ls(700, 110, 'an oxygen', size=26))

# --- the story
GR, AB = '#3f8f58', '#2f6fb5'
def crowd(y=210, skip=()):
    c = ('#c98b5a', '#9a7fb0', '#c96b5a', '#7d9a6a', '#d0a24c', '#6f8fb0'); return rect(-10, -10, 820, 620, '#2c2f57', 0) + path('M-10 60 Q200 130 400 60 T810 60', 'none', 4, '#f4c542') + ''.join(dot(20 + i * 40, 84 + 20 * math.sin(i * .8), 8, YEL) for i in range(20)) + rect(-10, 430, 820, 200, '#b98d5e', 0) + ''.join(path(f'M{x - 36} {y + 230} V{y + 70} Q{x} {y + 20} {x + 36} {y + 70} V{y + 230}Z', c[i % 6]) + circ(x, y + 20, 24, HAIR) for i, x in enumerate(range(20, 800, 68)) if x not in skip)
then = lambda x, y, s=1, **k: fig(x, y, s, GR, hair='plait', skirt=GR, **k)
put('story.0', crowd(), fig(470, 300, 1.25, AB, grown=True, hair='bun', skirt=AB, hands=((-60, 95), (50, 80))), then(330, 350, 1.15, hands=((-40, 70), (62, 44))), path('M396 400 Q420 396 440 420 L436 450 Q414 430 398 420Z', AB), rect(600, 400, 190, 110, '#8a5a34', 6), el(695, 392, 74, 20, '#3a3a44'), ''.join(circ(x, 386, 15, '#d08a3a') for x in (655, 692, 730)), g(big(695, 470, 'vadai', 32, '#fffdf5'), 0, 0))
drum = lambda x: fig(x, 300, 1.05, '#e0d3b0', grown=True, hands=((-30, 60), (34, 60))) + el(x, 372, 52, 32, '#b0552f') + el(x - 46, 372, 12, 30, '#f3e6c8')
put('story.2', crowd(), drum(560), drum(700), then(260, 340, 1.3, hands=((-60, 40), (60, 40)), mouth='flat'), qm(360, 200, 30))
def smells():
    w = lambda x, y, c, n, s: ''.join(path(f'M{x + s * i * 26} {y + i * 34} q{s * 30} -24 {s * 60} 0 t{s * 60} 0', 'none', 7, c) for i in range(n))
    return rect(-10, -10, 820, 620, '#3b3f6b', 0) + rect(-10, 500, 820, 120, '#b98d5e', 0) + rect(330, 20, 140, 490, '#cbb694', 4) + rect(305, 490, 190, 30, '#b8a07a', 4) + then(400, 300, 1.35, hands=((-34, 74), (34, 74))) + w(70, 200, '#e8a04a', 7, 1) + ''.join(path(f'M640 {y} q-26 -20 -52 0 t-52 0', 'none', 3, '#fffdf5') for y in (300, 360)) + ls(160, 120, 'frying: strong', size=30).replace(INK, '#fffdf5') + ls(630, 220, 'jasmine: faint', size=30).replace(INK, '#fffdf5') + ''.join(circ(700 + 13 * math.cos(a), 320 + 13 * math.sin(a), 8, '#fffdf5') for a in (0, 1.26, 2.5, 3.8, 5))
put('story.3', smells())

# --- two picture cards of the timeline game (saved as app/content/media/cards/how-babies-grow-L4-g1-0-03.jpg and -09.jpg)
def tubeheart():
    b = title('A tiny tube that beats') + el(190, 320, 150, 190, '#f7d9d3') + el(190, 320, 128, 168, '#fdf1e6') + path('M190 200 C232 200 236 250 216 280 C208 300 212 330 218 360 C224 410 212 445 190 445 C168 445 156 410 162 360 C168 330 172 300 164 280 C144 250 148 200 190 200Z', PINK) + line([(190, 285), (190, 425)], 4, 'stroke="#c9787f"') + line([(190, 240), (190, 272)], 13, f'stroke="{RED}"')
    b += f'<circle cx="190" cy="256" r="32" fill="none" stroke="{INK}" stroke-width="4"/>' + line([(216, 237), (430, 156)], 3) + line([(214, 277), (430, 444)], 3) + circ(560, 300, 190, '#fdf1e6')
    b += tube('M560 300 C520 360 500 400 490 440', '#e2695c', 26) + tube('M560 300 C600 360 620 400 630 440', '#e2695c', 26) + tube('M560 300 C530 210 520 190 480 165', '#e2695c', 22) + tube('M560 300 C590 210 600 190 640 165', '#e2695c', 22) + path('M530 215 C515 260 515 330 528 385 Q560 405 592 385 C605 330 605 260 590 215 Q560 195 530 215Z', RED)
    b += ''.join(path(f'M{560 + s * (62 + k * 24)} {270 - k * 10} Q{560 + s * (76 + k * 26)} 300 {560 + s * (62 + k * 24)} {330 + k * 10}', 'none', 6, RED) for s in (-1, 1) for k in (0, 1))
    return b + L(190, 550, 'embryo', 30) + L(560, 550, 'the heart, very much bigger', 30)
put('card.03', tubeheart())
def born():
    b = rect(-10, -10, 820, 620, '#dfeaf0', 0) + rect(150, 30, 500, 250, '#fffdf5', 50) + path('M285 150 C270 40 530 40 515 150 C530 220 520 270 500 290 H300 C280 270 270 220 285 150Z', HAIR)
    b += path('M130 610 C130 400 160 290 330 275 H470 C640 290 670 400 670 610Z', SK) + rect(358, 215, 84, 90, SK, 20) + f'<path d="M350 285 H450 V320 H350Z" fill="{SK}"/>' + el(400, 155, 78, 92, SK) + path('M322 150 C322 40 478 40 478 150 C460 100 430 84 400 82 C370 84 340 100 322 150Z', HAIR)
    b += path('M358 160 q14 10 28 0 M414 160 q14 10 28 0', 'none', 4) + path('M376 200 q24 20 48 0', 'none', 4) + path('M400 166 q-8 16 2 18', 'none', 3) + dot(400, 112, 6, RED)
    b += path('M360 430 C380 380 470 376 500 430 C530 500 520 560 470 580 C410 590 360 560 352 510Z', SK2) + limb([(385, 430), (330, 420), (322, 380)], 20, SK2) + circ(322, 376, 14, SK2)
    b += circ(405, 375, 56, SK2) + path('M352 358 C356 300 450 296 460 372 C462 400 452 420 440 426 C440 380 400 350 352 358Z', HAIR) + el(428, 392, 9, 13, SK) + path('M368 380 q10 8 20 0', 'none', 4) + path('M364 408 q8 6 16 0', 'none', 4) + path('M351 386 q-9 8 2 11', SK2, 3)
    b += path('M330 470 C400 445 480 450 540 475 L560 620 H300Z', '#f4c542') + ''.join(line([(345 + k * 50, 500), (340 + k * 54, 596)], 4, 'stroke="#d8402f"') for k in range(4))
    return b + limb([(175, 420), (190, 545), (380, 530)], 52, SK) + circ(392, 528, 30, SK) + limb([(625, 420), (610, 500), (475, 470)], 52, SK) + circ(466, 468, 30, SK)
put('card.09', born())
# --- things needed
bottle = lambda x, y: rect(x - 32, y - 40, 64, 100, RED, 10) + rect(x - 18, y - 68, 36, 30, DARK, 5)
sciss = lambda x, y: line([(x - 40, y - 46), (x + 22, y + 30)], 9, 'stroke="#9aa3b5"') + line([(x + 40, y - 46), (x - 22, y + 30)], 9, 'stroke="#9aa3b5"') + ''.join(f'<circle cx="{x + a}" cy="{y + 44}" r="17" fill="none" stroke="{RED}" stroke-width="8"/>' for a in (-30, 30))
ruler = lambda x, y, w=150: rect(x - w / 2, y - 16, w, 32, YEL, 3) + ''.join(line([(x - w / 2 + 12 + i * 14, y - 16), (x - w / 2 + 12 + i * 14, y - 4)], 2) for i in range(int((w - 16) / 14)))
pencil = lambda x, y, c=YEL, r=0: g(rect(-52, -9, 84, 18, c, 2) + poly([(32, -9), (32, 9), (54, 0)], '#f0d9ac'), x, y, 1, r)
clock = lambda x, y, r=44: circ(x, y, r, PAPER) + line([(x, y), (x, y - r * .7)], 4) + line([(x, y), (x + r * .5, y)], 4)
strip = lambda x, y, w=60, h=150: rect(x - w / 2, y - h / 2, w, h, '#fffefa', 2)
drop = lambda x, y, s=1: g(path('M0 -16 C10 -2 12 4 12 8 A12 12 0 0 1 -12 8 C-12 4 -10 -2 0 -16Z', RED), x, y, s)
spoon = lambda x, y: line([(x, y), (x + 80, y - 30)], 9, 'stroke="#9aa3b5"') + el(x - 6, y + 3, 26, 16, '#c6ccd6', -20)
put('flow.e1', ''.join(strip(x, 130, 30, 130) for x in (50, 92, 134)), ls(95, 230, '3 paper strips,', '1 dry sheet', size=25), strip(200, 130, 76, 110), bottle(325, 145), ls(325, 230, 'liquid', 'food colour', size=25), katori(480, 130, .62, '#cfe9f7'), spoon(545, 140), ls(540, 230, 'plain water,', 'tablespoon', size=25), clock(715, 130), L(715, 230, 'timer', 25), pencil(90, 350), ruler(95, 410, 130), sciss(250, 370), ls(165, 480, 'pencil, ruler, scissors', size=25), el(440, 375, 95, 52, '#dfe7ee') + el(440, 372, 66, 34, '#eef2f6'), L(440, 480, 'large flat plate', 25), rect(610, 320, 150, 110, '#e2ded3', 2), ''.join(line([(625, 340 + i * 20), (745, 340 + i * 20)], 3, 'stroke="#8d8a92"') for i in range(4)), L(685, 480, 'old newspaper', 25), L(400, 560, 'And the results table.', 25))
put('flow.a3', sheet(60, 120, 170, 220), sheet(250, 120, 170, 220), ls(240, 390, '2 sheets of paper'), ''.join(rect(500 + a, 130 + b, 120, 60, '#fff0a8', 3) for a, b in ((0, 0), (140, 0), (0, 90), (140, 90))), ls(630, 330, '4 small slips'), pencil(330, 480, RED), pencil(470, 480, BLUE), L(400, 545, '2 pencils in different colours'))
put('flow.c1', strip(70, 130, 30, 110), strip(115, 130, 30, 110), strip(160, 130, 30, 110), ls(115, 230, 'paper strips', size=25), bottle(310, 130), ls(310, 230, 'food colour', size=25), ''.join(katori(470 + i * 110, 120, .6) for i in range(3)), ls(580, 230, '3 or more katoris', size=25), line([(70, 400), (150, 370)], 9, 'stroke="#9aa3b5"'), el(64, 403, 26, 16, '#c6ccd6', -20), L(110, 480, 'tablespoon', 25), sciss(290, 370), L(290, 480, 'scissors', 25), circ(460, 375, 46, '#f3e6b0'), circ(460, 375, 22, '#fff6e0'), L(460, 480, 'tape', 25), ruler(650, 375, 180), L(650, 480, 'ruler', 25))

# --- steps
def card(x, y, t, f=PAPER, w=90, h=120): return rect(x - w / 2, y - h / 2, w, h, f, 8) + L(x, y + 8, t, 23)
TC = '#f6e3b4'
put('setup.g1.3', title('The last cards'), ''.join(card(x, 340, 'time', TC) for x in (70, 170, 270, 530, 630, 730)), dashed([(355, 280), (445, 280), (445, 400), (355, 400), (355, 280)]), card(400, 170, 'event'), arr(400, 240, 400, 272), lead(270, 480, 270, 410), lead(530, 480, 530, 410), ls(400, 500, 'Read the times on both sides', 'before you place the card.'))
put('setup.g1.4', title('Read the whole line'), ''.join(card(70 + i * 94, 300, 'time', TC, 82, 112) for i in range(8)), arr(60, 420, 740, 420), L(60, 470, 'earlier', 28, 'start'), L(740, 470, 'later', 28, 'end'))
def six(x, y, w, h, n='', fills=None, flip=False): return ''.join(rect(x + i * w, y, w, h, (fills or ['#fffefa'] * 6)[i], 0) + L(x + i * w + w / 2, y + h / 2 + 10, str(i + 1), 27) for i in range(6)) + (L(x - 20, y + h / 2 + 11, n, 32, 'end') if n else '')
WET = '#dcebf3'
pour = lambda x, y, r=150: g(bottle(0, 0), x, y, 1, r)
put('setup.e1.0', title('What will the strip look like?'), rect(160, 350, 540, 90, WET, 2), qm(430, 395), pour(205, 190, 180), drop(205, 302), L(430, 490, 'a wet paper strip', 28), L(270, 200, 'a few drops of colour on this end', 27, 'start'))
put('setup.e1.1', title('Two strips with six pieces each'), six(110, 110, 100, 72, 'A'), six(110, 210, 100, 72, 'B'), arr(400, 312, 112, 312, INK, 4, 14), arr(400, 312, 708, 312, INK, 4, 14), L(400, 352, '12 cm long, every piece 2 cm', 28), rect(110, 410, 600, 72, WET, 0), L(410, 456, 'spare strip', 28), L(400, 540, 'Wet the spare one and try 3 drops on it first.', 27))
def drops():
    wet = [WET] * 6; b = title('A: drops on piece 1. B: drops on piece 6.', 32) + rect(20, 95, 760, 440, '#eef2f6', 60)
    b += six(145, 210, 85, 72, 'A', wet) + six(145, 395, 85, 72, 'B', wet) + ''.join(drop(x + k, y, .8) for x, y in ((187, 185), (612, 370)) for k in (-24, 0, 24))
    return b + L(235, 190, '3 drops', 28, 'start') + L(565, 375, '3 drops', 28, 'end') + dashed([(400, 165), (400, 500)], RED, 5) + L(400, 150, 'stop line', 28) + L(400, 575, 'Both strips are wet, flat on a plate, and don\'t touch.', 26)
put('setup.e1.2', drops())
put('setup.e1.3', title('Write a colour and a job for each piece', 32), ''.join(L(40, 155 + j * 90, n, 32) + ''.join(rect(75 + i * 115, 110 + j * 90, 108, 72, '#fffefa', 4) + L(92 + i * 115, 138 + j * 90, str(i + 1), 23) for i in range(6)) for j, n in enumerate('AB')), ''.join(circ(150, 345 + i * 56, 20, c) + L(190, 354 + i * 56, t, 28, 'start') for i, (c, t) in enumerate(((REDS[0], 'dark: bone'), (REDS[2], 'medium: muscle'), (REDS[4], 'pale: skin'), ('#fffefa', 'no colour: still waiting')))))
put('setup.e1.4', title('Compare piece 1 with piece 1'), ''.join(rect(x - 90, 170, 180, 180, '#e4e1dc', 6) + L(x, 285, '1', 70) + limb([(x + s * 190, 520), (x + s * 110, 330)], 44, SK) + circ(x + s * 104, 318, 30, SK) + L(x, 400, t, 29) for x, s, t in ((240, -1, 'from strip A'), (560, 1, 'from strip B'))), qm(400, 260), L(400, 480, 'The same job, or not?', 29))
def desk(h=''): return table(430) + h
hd = lambda *p: ''.join(circ(x, 438, 15, SKIN) for x in p)
put('setup.e2.0', fig(300, 260, 1.5, GREEN, hands=((-90, 120), (80, 120))), desk(), hd(165, 420), rect(330, 440, 170, 110, PAPER, 4), pencil(405, 425, YEL, 150), L(415, 500, 'I am growing', 23), L(415, 530, 'today', 23), arr(110, 260, 155, 400), ls(110, 205, 'this hand', 'will write', size=28), ls(640, 300, 'How many', 'seconds?', size=32))
put('setup.e2.1', fig(250, 260, 1.5, GREEN, hands=((-70, 110), (80, 122))), fig(620, 250, 1.5, '#8a6fb5', hair='bun', grown=True, hands=((-60, 78), (60, 120))), desk(), hd(145, 370, 710), rect(280, 455, 190, 110, PAPER, 4), pencil(355, 428, YEL, 150), clock(520, 360, 42), L(375, 520, 'once', 27), L(250, 130, 'usual hand', 29), L(620, 90, 'helper', 29))
put('setup.e2.2', title('Six tries with the other hand'), ''.join(rect(x, 100 + r * 62, w, 62, TC if r == 0 or x == 110 else PAPER, 0) + (L(x + w / 2, 140 + r * 62, t if r == 0 else (str(r) if x == 110 else ''), 26)) for r in range(7) for x, w, t in ((110, 110, 'Try'), (220, 200, 'Seconds'), (420, 270, 'Seconds saved'))), dashed([(440, 193), (670, 193)], GREY), L(400, 575, 'Rest for one minute after each try.', 27))
def gr(t, xs, ys, xl, yl, x0=120, xm=740): return title(t) + axes(x0, 480, 770, 95) + ''.join(line([(x, 480), (x, 490)], 4) + L(x, 520, s, 26) for x, s in xs) + ''.join(line([(x0 - 10, y), (x0, y)], 4) + L(x0 - 16, y + 9, s, 25, 'end') for y, s in ys) + L(450, 568, xl, 27) + L(x0 + 18, 112, yl, 26, 'start')
put('setup.e2.3', gr('Your graph', [(120 + i * 100, str(i)) for i in range(1, 7)], [(480, '0'), (400, '10'), (320, '20'), (240, '30'), (160, '40')], 'number of the try', 'seconds'), L(460, 300, 'one dot above each try', 27))
def three(k, m):
    put(k, title('Say three things'), ''.join(rect(130, 115 + i * 145, 540, 115, c, 18) + circ(195, 172 + i * 145, 34, PAPER) + L(195, 183 + i * 145, str(i + 1), 32) + L(260, 183 + i * 145, t, 32, 'start') for i, (t, c) in enumerate((('What I thought', '#f6d98a'), (m, '#bfe3c0'), ('Why I think so', '#bcdcf2')))))
three('setup.e2.4', 'What I saw')
put('setup.a1.0', table(400), path('M180 480 C180 380 300 350 420 356 C560 360 600 420 590 490 C580 560 200 560 180 480Z', DOUGH), rect(250, 290, 300, 62, '#c98a4a', 28), rect(200, 306, 50, 30, '#a86f35', 12), rect(550, 306, 50, 30, '#a86f35', 12), title('Roll half the dough flat'), L(400, 150, 'as thick as your finger', 28), L(390, 470, 'a little wider than your hand', 26), L(690, 300, 'belan', 27))
def doughs():
    b = table(0) + rect(-10, -10, 820, 620, '#e9d2a6', 0) + L(210, 60, 'hand one', 32) + L(600, 60, 'hand two', 32)
    b += path('M90 480 C60 380 70 160 130 120 C180 95 250 95 300 120 C355 160 360 380 330 480 C310 530 110 530 90 480Z', DOUGH) + ''.join(rect(x - 9, y, 18, 240, '#c9a66b', 8) for x, y in ((136, 136), (186, 108), (238, 108), (288, 136)))
    b += pencil(186, 200, YEL, 90) + circ(600, 440, 92, DOUGH) + ''.join(rect(480 + i * 50, 130, 34, 140, DOUGH, 16) for i in range(5)) + arr(600, 285, 600, 340)
    return b + ls(210, 555, 'cut out the 4 grooves') + ls(600, 565, 'stick 5 rolls on the palm')
put('setup.a1.1', doughs())
def spread():
    b = bat(330, 360, 1.9, 2).replace('#dca47c', SK)
    return title('Spread your fingers wide') + b + lead(600, 210, 352, 348) + ls(610, 200, 'a small fold', 'of skin', a='start') + lead(600, 360, 408, 352) + L(610, 368, 'another one', 27, 'start')
put('setup.a1.2', spread())
def tab(t, cols, rows, ws, x0, size=28):
    b = title(t); hh = 430 / (len(rows) + 1)
    for r, row in enumerate([cols] + rows):
        x = x0
        for w, c in zip(ws, row): b += rect(x, 105 + r * hh, w, hh, TC if r == 0 else PAPER, 0) + ls(x + w / 2, 105 + r * hh + hh / 2 + 9 - 15 * c.count('|'), *c.split('|'), size=size, gap=30); x += w
    return b
put('setup.a2.0', tab("A typical baby's length", ('Age', 'Length'), [('birth', '50 cm'), ('3 months', '61 cm'), ('6 months', '67 cm'), ('9 months', '71 cm'), ('12 months', '75 cm'), ('24 months', '87 cm')], (260, 260), 140))
put('setup.a2.1', gr('The first dot', [(120 + m * 25, str(m)) for m in range(0, 25, 3)], [(480 - i * 70, str(40 + i * 10)) for i in range(6)], 'age in months', 'length in centimetres'), dot(120, 410, 11, RED), lead(260, 350, 136, 404), ls(270, 340, '0 months,', '50 centimetres', a='start'))
put('setup.a2.2', tab('Work it out for each step', ('From, to', 'Centimetres|gained', 'Number of|months', 'Centimetres|a month'), [('0 to 3', '', '3', ''), ('3 to 6', '', '3', ''), ('6 to 9', '', '3', ''), ('9 to 12', '', '3', ''), ('12 to 24', '', '12', '')], (170, 190, 180, 190), 35, 26))
LN = ('1 keratin', '2 haemoglobin', '3 collagen', '4 muscle parts', '5 clear protein', '6 food juice', '7 nerve parts', '8 energy, repair')
def bk(x, y, t): return sheet(x, y, 250, 350, t) + ''.join(L(x + 22, y + 78 + i * 35, s, 24, 'start') for i, s in enumerate(LN))
slip = lambda x, y, t, w=210: rect(x - w / 2, y - 28, w, 56, '#fff0a8', 4) + L(x, y + 9, t, 25)
put('setup.a3.0', bk(110, 30, 'sheet 1'), bk(440, 30, 'sheet 2'), ''.join(slip(x, y, t, 260) for x, y, t in ((235, 445, 'in the scalp'), (565, 445, 'in the bone marrow'), (235, 530, 'in the eye'), (565, 530, 'in the gut'))))
put('setup.a3.1', slip(235, 90, 'in the scalp', 250), slip(565, 90, 'in the bone marrow', 250), arr(235, 128, 235, 180), arr(565, 128, 565, 180), bk(110, 190, 'cell A'), bk(440, 190, 'cell B'), L(400, 582, 'Which lines does each cell need?', 27))
put('setup.a3.2', bk(50, 100, 'cell A'), bk(500, 100, 'cell B'), qm(400, 280, 46), ls(400, 510, 'Compare the eight lines first,', 'and then the circles.'))
put('setup.p1.0', rect(-10, 470, 820, 140, '#d9c3a0', 0), rect(110, 300, 580, 210, '#7a9fb8', 26), fig(270, 265, 1.3, '#e8893b', hair='plait', sit=1, hands=((40, 80), (66, 64))), rect(300, 335, 80, 60, PAPER, 3), fig(530, 255, 1.35, '#a04f7a', hair='grey', sit=-1, grown=True, skirt='#a04f7a'), circ(530, 160, 18, '#9a9aa2'), rect(120, 50, 270, 84, PAPER, 24), ls(255, 84, 'When did you', 'grow fastest?', size=26), poly([(230, 132), (270, 132), (262, 168)], PAPER))
def measure():
    b = rect(-10, 520, 820, 100, '#d9c3a0', 0) + rect(120, 90, 190, 430, '#b98d5e', 4) + circ(290, 320, 9, YEL) + rect(310, 60, 150, 460, '#e6cfa4', 3)
    b += fig(385, 238, 1.45, '#3f8f58', grown=True, hands=((-40, 100), (40, 100))) + rect(318, 134, 134, 22, BLUE, 3) + rect(464, 156, 22, 364, YEL, 2) + ''.join(line([(464, y), (476, y)], 3) for y in range(170, 520, 18))
    b += rect(548, 440, 110, 80, WOOD, 4) + fig(600, 265, 1.15, '#e8793b', hair='plait', hands=((-106, -92), (46, 70))) + g(pencil(0, 0), 470, 153, .55, 180)
    return b + L(400, 45, 'Back against the door frame', 32) + lead(600, 110, 448, 140) + L(610, 118, 'flat book', 27, 'start') + lead(690, 380, 488, 380) + L(700, 389, 'tape', 27, 'start')
put('setup.p1.1', measure())
put('setup.p1.2', gr('One sheet for three people', [(120 + i * 75, str(i * 10)) for i in range(9)], [(480 - i * 85, str(i * 50)) for i in range(5)], 'age in years', 'height in centimetres'), pencil(560, 190, RED, -30), pencil(620, 215, BLUE, -30), pencil(680, 240, GREEN, -30), ls(420, 300, 'one colour for each person'))
put('setup.c1.0', title('Three bands from one bottle'), bottle(180, 210), L(180, 320, 'one colour', 28), rect(330, 160, 400, 70, '#fffefa', 2), L(530, 275, 'a white strip', 28), arr(400, 320, 400, 385), ''.join(rect(160 + i * 160, 400, 160, 90, PAPER, 0) + L(240 + i * 160, 455, t, 29) for i, t in enumerate(('dark', 'medium', 'pale'))), L(400, 545, 'This is what you have to make.', 27))
put('setup.c1.1', title('Test two ideas'), el(250, 310, 210, 150, '#dfe7ee'), strip(190, 290, 60, 170), strip(310, 290, 60, 170), L(190, 300, '1', 32), L(310, 300, '2', 32), L(250, 430, 'short strips', 25), sheet(500, 130, 270, 340, 'My notes'), ''.join(L(520, 225 + i * 62, t, 25, 'start') + dashed([(655, 228 + i * 62), (750, 228 + i * 62)], GREY) for i, t in enumerate(('water', 'drops', 'minutes', 'result'))), L(250, 515, 'on a plate, until dry', 27))
put('setup.c1.2', fig(220, 240, 1.4, GREEN, hair='plait', skirt='#2f6fb5', hands=((-70, 60), (90, 20))), rect(310, 190, 210, 78, '#fffefa', 2), qm(415, 229, 28), fig(640, 240, 1.4, '#e8893b', hands=((-76, 10), (66, 90))), ls(400, 90, 'Which band is dark?', 'Medium? Pale?', size=30))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, s in O.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(s)
    print(len(O))

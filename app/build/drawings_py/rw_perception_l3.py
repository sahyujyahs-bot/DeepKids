"""Drawings for the Illusions L3 lesson. python3 app/build/drawings_py/rw_perception_l3.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed, tube, sun
from l5_two_strands import big, TEAL
out = {}
RED, SKIN, SKIN2, OR, YEL, BLUE, PAPER, WOOD, PINK = '#d9422b', '#b9784f', '#8d5a3a', '#f39a3b', '#ffd34d', '#5a8fd6', '#fffdf5', '#e9bd76', '#f4a0bd'
def put(k, *b): out[k] = wrap(''.join(b))
def arr(x1, y1, x2, y2, col=RED, w=5):
    a = math.atan2(y2 - y1, x2 - x1); h = 18
    p = [(x2 - h * math.cos(a + s), y2 - h * math.sin(a + s)) for s in (.45, -.45)]
    return line([(x1, y1), (x2, y2)], w, f'stroke="{col}"') + line([p[0], (x2, y2), p[1]], w, f'stroke="{col}"')
def al(x, y, L, kind, w=7, f=38, col=INK):  # a test line starting at x: 'in' arrowheads, 'out' open fins, '' plain
    b = line([(x, y), (x + L, y)], w, f'stroke="{col}"')
    s = {'in': 1, 'out': -1}.get(kind)
    if s:
        for px, d in ((x, 1), (x + L, -1)):
            for v in (-1, 1): b += line([(px, y), (px + s * d * f * .8, y + v * f * .6)], w, f'stroke="{col}"')
    return b
def ruler(x, y, cm, px, h=52, nums=True):
    b = rect(x - 16, y, cm * px + 32, h, '#f6c65b', 5)
    for i in range(cm + 1):
        b += line([(x + i * px, y), (x + i * px, y + 16)], 3)
        if nums and px >= 30: b += big(x + i * px, y + 42, str(i), 23)
    return b
def page(x, y, w, h, f=PAPER): return rect(x, y, w, h, f, 6)
def mango(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-60,10 C-60,-40 -10,-55 30,-42 C72,-28 70,25 30,42 C-10,58 -60,50 -60,10 Z', '#f5a623') + path('M28,-42 C34,-66 62,-72 74,-62 C66,-46 46,-40 28,-42 Z', '#58a848') + '</g>'
def eye(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + el(0, 0, 60, 36, '#fff') + circ(0, 0, 25, BLUE) + dot(0, 0, 12) + '</g>'
def bus(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + rect(-70, -100, 140, 84, RED, 12) + ''.join(rect(-58 + k * 42, -88, 32, 30, '#cfe8f7', 4) for k in range(3)) + circ(-38, -14, 15, '#444') + circ(38, -14, 15, '#444') + '</g>'
def face(x, y, hair='short', col=SKIN, shirt=OR, s=1, look=0, mouth='smile', eyes=True):  # head and shoulders; y is the chin
    b = path('M-78,120 C-78,40 -40,22 0,22 C40,22 78,40 78,120 Z', shirt) + rect(-16, -10, 32, 44, col, 8)
    if hair == 'long': b = path('M-62,-70 C-70,-140 70,-140 62,-70 L66,40 L-66,40 Z', '#2b2233') + b
    b += el(0, -58, 52, 60, col)
    b += path('M-54,-66 C-58,-134 58,-134 54,-66 C34,-96 -14,-98 -54,-66 Z', '#8f8b95' if hair == 'grey' else '#2b2233')
    b += (dot(-19 + look, -56, 6) + dot(19 + look, -56, 6)) if eyes else path('M-30,-54 Q-20,-46 -10,-54', w=4) + path('M10,-54 Q20,-46 30,-54', w=4)
    b += path('M-16,-28 Q0,-14 16,-28', w=4) if mouth == 'smile' else el(0, -24, 9, 10, '#7a2f2f')
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def bubble(x, y, rx, ry, tx, ty):
    return el(x, y, rx, ry, '#fff') + ''.join(circ(x + (tx - x) * k, y + (ty - y) * k, r, '#fff') for k, r in ((.8, 12), (.95, 7)))
def tracks(cx, y0, y1, wt, wb): return line([(cx - wt / 2, y0), (cx - wb / 2, y1)], 7) + line([(cx + wt / 2, y0), (cx + wb / 2, y1)], 7)
def strip(x, y, w=90, h=28): return rect(x - w / 2, y - h / 2, w, h, YEL, 3)
n = [0]
def shade(x, y, r, top):  # light at the top if top is True
    n[0] += 1; a, b = ('#ffffff', '#3c3c46') if top else ('#3c3c46', '#ffffff')
    return f'<defs><linearGradient id="s{n[0]}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><circle cx="{x}" cy="{y}" r="{r}" fill="url(#s{n[0]})"/>'
def ring(x, y, r, R, D, k, mid=OR, ro=0): return ''.join(circ(round(x + D * math.sin(ro + 2 * math.pi * i / k), 1), round(y - D * math.cos(ro + 2 * math.pi * i / k), 1), R, '#bcd8f0') for i in range(k)) + circ(x, y, r, mid)
def finger(x0, y0, x1, y1, w=56, col=SKIN):
    a = math.atan2(y1 - y0, x1 - x0)
    return tube(f'M{x0},{y0} L{x1},{y1}', w, col)
def head_side(x, y, s=1):  # looks to the left; the brain and the optic nerve are seen inside
    b = path('M-120,20 L-150,42 L-118,56 L-112,100 C-90,130 -50,120 -40,160 L90,160 C80,110 140,60 130,-30 C120,-130 -20,-160 -90,-100 C-122,-70 -126,-20 -120,20 Z', SKIN)
    b += path('M-40,-20 C-76,-50 -30,-112 22,-102 C74,-110 120,-62 104,-16 C108,24 50,34 20,12 C-10,18 -36,8 -40,-20 Z', PINK)
    b += ''.join(path(p, w=3) for p in ('M-10,-70 Q14,-52 2,-28', 'M36,-84 Q30,-58 54,-48', 'M66,-20 Q46,-16 40,2', 'M78,-64 Q92,-44 76,-30'))
    b += tube('M-82,10 C-40,26 20,0 84,-4', 9, YEL) + circ(-96, 6, 20, '#fff') + dot(-108, 6, 9)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def q(x, y, s=70, col=RED): return big(x, y, '?', s, col)
def lab(x, y, s, col=INK, size=26, a='middle'): return big(x, y, s, size, col, a)
LINES = al(250, 210, 300, 'in') + al(250, 380, 300, 'out')
# ------ opening and cards
put('hook', page(110, 80, 580, 430), al(220, 210, 360, 'in', 8, 46), al(220, 380, 360, 'out', 8, 46))
put('expl.0', page(140, 80, 520, 430), LINES)
put('expl.0.0', page(90, 40, 620, 510), al(220, 130, 360, 'in'), ruler(220, 190, 10, 36), al(220, 360, 360, 'out'), ruler(220, 420, 10, 36), lab(400, 530, '10 cm and 10 cm'))
put('expl.1', rect(-10, 430, 820, 200, WOOD, 0), mango(560, 360, 1.5), eye(200, 190, 1.7), arr(450, 300, 300, 222, '#f2a516'), lab(200, 90, 'light comes in'), lab(560, 500, 'a mango on the table'))
def seeing(ls):
    b = rect(-10, 470, 420, 140, WOOD, 0) + mango(150, 420, 1.15) + head_side(565, 320, 1.35)
    b += arr(235, 390, 395, 338, '#f2a516', 6) + arr(230, 370, 395, 322, '#f2a516', 6)
    for (x, y, t, tx, ty) in ls: b += line([(x, y), (tx, ty)], 3) + t
    return b
put('expl.1.0', seeing([(210, 300, lab(210, 285, 'light from the mango'), 300, 350), (330, 150, lab(300, 140, 'eye'), 425, 312), (600, 560, rect(500, 540, 210, 44, PAPER) + lab(605, 571, 'optic nerve'), 600, 332), (680, 90, lab(680, 75, 'brain'), 640, 200)]))
def num(x, y, k): return circ(x, y, 26, '#fff') + big(x, y + 10, str(k), 30)
put('ws.ws-core.14', seeing([(230, 290, '', 300, 350), (330, 140, '', 425, 312), (600, 560, '', 600, 332), (680, 75, '', 640, 200)]), num(225, 275, 1), num(320, 125, 2), num(600, 560, 3), num(685, 65, 4))
MG = ['..........', '......gg..', '..yyyggg..', '.yyyyyy...', 'yyyoyyyy..', 'yyoooyyy..', '.yoooyy...', 'bbyyybbbbb', 'bbbbbbbbbb']
CO = {'.': '#efe6d2', 'y': '#f5b93a', 'o': '#e8902a', 'g': '#67a84f', 'b': '#c99a5b'}
put('expl.1.1', ''.join(f'<rect x="{50 + i * 32}" y="{150 + j * 32}" width="29" height="29" rx="14" fill="{CO[c]}" stroke="#1f2440" stroke-width="1"/>' for j, r_ in enumerate(MG) for i, c in enumerate(r_)), lab(210, 110, 'spots of light'), arr(385, 290, 445, 290), rect(460, 150, 300, 288, '#efe6d2'), rect(460, 372, 300, 66, '#c99a5b', 0), mango(605, 330, 1.5), lab(610, 110, 'what you see'))
put('expl.2', rect(-10, 330, 820, 290, '#b9c0c8', 0), rect(-10, 320, 820, 20, '#8bbf6a', 0), bus(440, 335, .95), tube('M440,620 L440,330', 120, SKIN), el(440, 285, 34, 30, '#f0cdb6'), lab(400, 70, 'Your thumb can hide a bus that is far away'))
def eyerow(y, bx, h=100):
    ex, R = 610, 82; px = ex - R + 4; ix = ex + R - 6; k = (ix - px) / (px - bx); im = h * k
    return bus(bx, y + 50, 1) + circ(ex, y, R, '#fff') + el(px + 6, y, 9, 24, BLUE) + dashed([(bx, y - h / 2), (ix, y + im / 2)], '#c98b12', 3) + dashed([(bx, y + h / 2), (ix, y - im / 2)], '#c98b12', 3) + line([(ix + 2, y - im / 2), (ix + 2, y + im / 2)], 13, f'stroke="{RED}"')
put('expl.2.0', eyerow(165, 330, 100), eyerow(430, 100, 100), lab(190, 90, 'near bus', a='middle'), lab(190, 350, 'far bus'), lab(600, 55, 'your eye'), lab(600, 285, 'big picture on the retina', RED, 24), lab(600, 550, 'small picture', RED, 24))
put('expl.2.1', '<rect width="800" height="300" fill="#cfe8f7"/><rect y="300" width="800" height="300" fill="#a8cf7f"/>', poly([(385, 300), (415, 300), (640, 600), (160, 600)], '#aab0b8'), rect(560, 190, 190, 130, '#f0d2a0', 2), poly([(545, 195), (655, 120), (765, 195)], '#c96a4a'), rect(690, 250, 40, 70, '#8d5a3a', 2), rect(590, 250, 26, 140, '#7a5230', 4), circ(603, 210, 66, '#4f9a48'), dashed([(150, 590), (380, 300)], RED, 5), dashed([(650, 590), (420, 300)], RED, 5), lab(190, 190, 'The sides come'), lab(190, 224, 'together: far away'), lab(590, 50, 'The tree hides a part'), lab(590, 84, 'of the house: behind'))
TR = tracks(400, 70, 540, 130, 420)
put('expl.3', page(140, 30, 520, 540), TR, strip(400, 120, 100, 30), strip(400, 480, 100, 30))
put('expl.3.0', page(20, 60, 400, 490), tracks(220, 100, 510, 110, 330), strip(220, 140), strip(220, 470), lab(620, 115, 'seems far away,'), lab(620, 150, 'so: a longer strip'), arr(490, 140, 290, 140), lab(600, 465, 'seems near'), arr(520, 458, 290, 468), ruler(500, 290, 6, 32, 50, True), strip(548, 272, 96, 28), lab(600, 385, 'Ruler: 3 cm for both'))
put('expl.4', ring(230, 300, 36, 62, 128, 6), ring(590, 300, 36, 17, 64, 8))
put('expl.4.0', rect(20, 80, 380, 440, '#1d1d22', 0), rect(400, 80, 380, 440, '#ffffff', 0), ''.join(f'<rect x="{x}" y="235" width="130" height="130" fill="#8f8f8f"/>' for x in (145, 525)))
put('expl.5', f'<rect width="800" height="600" fill="#9c9ca4"/>', shade(230, 300, 130, True), shade(570, 300, 130, False))
def wallcut(x, bump):  # a wall seen from the side, the light above it
    c = path(f'M{x},140 L{x},230 {"C"+str(x+130)+",230 "+str(x+130)+",430 "+str(x)+",430" if bump else "C"+str(x-110)+",230 "+str(x-110)+",430 "+str(x)+",430"} L{x},520 L{x-150},520 L{x-150},140 Z', '#c9c4bb')
    return c
put('expl.5.0', wallcut(230, True), path('M230,230 C300,232 322,270 328,318', w=14, col='#ffe27a'), path('M328,345 C318,400 290,426 232,430', w=14, col='#4a4a55'), wallcut(600, False), path('M598,234 C545,240 520,282 517,322', w=14, col='#4a4a55'), path('M517,338 C524,396 552,424 598,428', w=14, col='#ffe27a'), ''.join(arr(x, 70, x - 34, 190, '#f2a516', 5) for x in (350, 400)), ''.join(arr(x, 70, x - 50, 250, '#f2a516', 5) for x in (700, 750)), lab(190, 90, 'light from above', size=24), lab(190, 565, 'a bump sticks out'), lab(570, 565, 'a dent goes in'), lab(372, 262, 'bright', size=24, a='start'), lab(345, 425, 'dark', size=24, a='start'), lab(615, 290, 'dark', size=24, a='start'), lab(615, 415, 'bright', size=24, a='start'))
def pencil(x, y, a=-45, s=1): return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + poly([(0, 0), (26, -11), (26, 11)], '#f3d9b0') + rect(26, -11, 130, 22, YEL, 0) + rect(156, -11, 20, 22, PINK, 4) + '</g>'
def hand(x, y, a=0, col=SKIN, sl=OR):  # a fist that holds a pencil whose tip is at x, y
    return pencil(x, y, -50) + f'<g transform="translate({x} {y}) rotate({a})">' + tube('M110,-62 L230,60', 52, sl) + tube('M92,-82 L120,-50', 44, col) + ''.join(tube(f'M{52+i*13},{-64-i*16} L{82+i*12},{-54-i*12}', 15, col) for i in range(3)) + '</g>'
def strips(copyx, upto, kind='out', pen=True):
    b = page(40, 110, 560, 130) + al(130, 175, 330, kind) + page(150, 330, 610, 120)
    return b + dot(240, 390, 9) + line([(240, 390), (upto, 390)], 7) + (hand(upto, 390) if pen else '')
put('expl.6', strips(0, 420), lab(300, 75, 'test line, 10 cm'), lab(330, 500, 'copy it, starting at the dot'))
put('expl.6.0', page(60, 60, 660, 130), lab(150, 50 + 60, 'copy', size=24), dot(150, 140, 9), line([(150, 140), (570, 140)], 7), ruler(150, 220, 15, 35, 56), dashed([(570, 140), (570, 215)], RED, 5), lab(570, 320, '12 cm', RED, 34), lab(400, 420, 'The dot is at 0.'), lab(400, 465, 'Read the number where the copy ends.'))
def bar(x, y, cm, f): return rect(x, y, cm * 32, 42, f, 3) + lab(x + cm * 32 + 14, y + 31, f'{cm} cm', a='start')
put('expl.6.1', lab(110, 185, 'Ravi', size=34), lab(110, 425, 'Meena', size=34), lab(215, 60 + 50, 'plain line', size=24, a='start'), bar(215, 120, 10, '#9fc4ea'), lab(215, 200, 'open fins', size=24, a='start'), bar(215, 210, 12, OR), lab(215, 350, 'plain line', size=24, a='start'), bar(215, 360, 12, '#9fc4ea'), lab(215, 440, 'open fins', size=24, a='start'), bar(215, 450, 12, OR), dashed([(535, 120), (535, 262)], RED, 4), lab(400, 292, 'the fins added 2 cm', RED, 24), lab(400, 535, 'the fins added nothing', RED, 24), lab(400, 50, 'Both lines were really 10 cm'))
put('expl.7', al(70, 300, 270, 'in', 8, 44), al(470, 300, 270, 'out', 8, 44), q(400, 130, 110))
def vline(x, y, L): return line([(x, y), (x, y + L)], 14)
put('expl.7.0', poly([(200, 190), (60, 120), (60, 480), (200, 410)], '#d9c6e8'), poly([(200, 190), (340, 120), (340, 480), (200, 410)], '#c3aedb'), poly([(200, 190), (60, 120), (340, 120)], '#f5eeff'), poly([(200, 410), (60, 480), (340, 480)], '#b99a6b'), vline(200, 190, 220), poly([(600, 190), (470, 245), (470, 355), (600, 410)], '#eec08a'), poly([(600, 190), (730, 245), (730, 355), (600, 410)], '#d9a266'), vline(600, 190, 220), lab(200, 90, 'corner inside a room'), lab(600, 90, 'corner of a building'), lab(200, 535, 'far from you'), lab(600, 535, 'near you'))
put('expl.7.1', line([(260, 200), (540, 200)], 7), circ(304, 200, 44, 'none'), circ(496, 200, 44, 'none'), line([(260, 420), (540, 420)], 7), circ(216, 420, 44, 'none'), circ(584, 420, 44, 'none'))
put('expl.8', page(120, 50, 560, 330), al(250, 130, 300, 'in'), al(250, 250, 300, 'out'), ruler(250, 290, 10, 30, 52), lab(400, 455, 'Measured: 10 cm and 10 cm'), lab(400, 510, 'Look again. Which one looks longer?'))
put('expl.8.0', face(400, 440, 'long', s=1.25), bubble(190, 160, 165, 100, 330, 330), al(110, 120, 110, 'in', 5, 20), al(110, 190, 150, 'out', 5, 20), bubble(610, 160, 165, 100, 475, 330), lab(610, 172, '10 = 10', size=42), lab(190, 310, 'seeing', RED), lab(610, 310, 'knowing', RED))
def frames(x, y, pos, w=130, h=150, film=True):
    b = rect(x - 14, y - 30, len(pos) * (w + 12) + 16, h + 60, '#33313f', 4) if film else ''
    for i, (a, c) in enumerate(pos):
        fx = x + i * (w + 12); b += rect(fx, y, w, h, '#cfe8f7' if film else PAPER, 2) + circ(fx + a * w, y + c * h, 15, RED)
        if film: b += ''.join(f'<rect x="{fx+10+j*30}" y="{yy}" width="14" height="14" rx="3" fill="#fff"/>' for j in range(4) for yy in (y - 22, y + h + 9))
    return b
B5 = [(.15, .2), (.33, .5), (.5, .86), (.67, .5), (.85, .2)]
put('expl.9', rect(100, 70, 600, 370, '#33313f'), rect(125, 95, 550, 320, '#cfe8f7', 2), ''.join(tube(d, 26, c) for d, c in (('M400,250 L350,310 L300,300', BLUE), ('M400,250 L450,300 L430,365', BLUE), ('M405,175 L450,220 L490,190', SKIN), ('M400,180 L355,220 L330,185', SKIN), ('M402,175 L400,245', OR))), circ(410, 130, 32, SKIN), lab(400, 500, 'Is anybody really running here?'))
put('expl.9.0', frames(50, 200, B5), ''.join(lab(115 + i * 142, 430, str(i + 1)) for i in range(5)), lab(400, 110, 'five frames of a film'), lab(400, 500, 'The ball falls, hits the ground and goes up'))
def dp(x, a, b_): return page(x, 130, 210, 200) + (circ(x + a, 230, 16, INK) if a else '') + (circ(x + b_, 230, 16, INK) if b_ else '')
put('expl.9.1', dp(40, 50, 0), dp(290, 0, 160), lab(145, 380, 'first'), lab(395, 380, 'then'), arr(520, 230, 560, 230), rect(575, 130, 200, 200, '#eef5ff', 40), circ(620, 245, 16, INK), dashed([(620, 220), (675, 180), (725, 220)], RED, 5), arr(718, 212, 728, 226), circ(730, 245, 16, INK), lab(675, 380, 'what you see'), lab(400, 480, 'The brain takes them to be the same dot.'))
put('expl.10', circ(220, 230, 100, '#fff2a8'), rect(185, 320, 70, 60, '#9aa0aa'), ''.join(line([(220 + 125 * math.cos(a), 230 + 125 * math.sin(a)), (220 + 155 * math.cos(a), 230 + 155 * math.sin(a))], 6, 'stroke="#f2a516"') for a in [math.pi * k / 6 for k in range(-7, 2)]), rect(470, 90, 280, 300, '#2c2a3a'), f'<circle cx="610" cy="220" r="70" fill="#b9b27a" opacity=".55"/>', lab(220, 470, 'a bright bulb'), lab(610, 440, 'eyes shut: you still'), lab(610, 475, 'see it for a moment'))
put('expl.10.0', rect(60, 130, 310, 290, '#cfe8f7'), f'<g opacity=".6">{circ(150, 330, 34, RED)}</g>', f'<g opacity=".6">{circ(280, 220, 34, RED)}</g>', rect(430, 130, 310, 290, '#cfe8f7'), circ(650, 220, 34, RED), dashed([(510, 330), (600, 255)], RED, 6), arr(592, 262, 612, 246), lab(215, 90, 'only blurring'), lab(585, 90, 'what you really see'), lab(215, 475, 'two balls, both still'), lab(585, 475, 'one ball, moving'))
def wr(y, t, k):
    b = lab(40, y + 8, t, a='start') + rect(330, y - 62, 430, 124, '#2c2a3a')
    L = lambda x, c='#ffe27a': line([(x, y - 38), (x, y + 38)], 9, f'stroke="{c}"')
    if k == 0: b += L(400) + big(450, y + 10, 'then', 24, '#fff') + L(500) + big(640, y + 10, 'one, then one', 24, '#fff')
    if k == 1: b += L(400) + arr(418, y, 482, y, '#ffe27a', 5) + L(500, '#ffe27a') + big(640, y + 10, 'one that moves', 24, '#fff')
    if k == 2: b += L(400) + L(500) + big(640, y + 10, 'two together', 24, '#fff')
    return b
put('expl.10.1', lab(40, 60, 'How long he waited', a='start'), lab(545, 60, 'What people saw'), wr(150, 'a long wait', 0), wr(300, 'a short wait', 1), wr(450, 'hardly any wait', 2), lab(400, 560, 'Every wait was less than a second.', size=24))
def two(cross, x=400):
    if cross: b = finger(x + 62, 560, x - 42, 190, 66, SKIN) + finger(x - 62, 560, x + 42, 190, 66, '#a86b45')
    else: b = finger(x - 42, 560, x - 42, 190, 76, SKIN) + finger(x + 42, 560, x + 42, 170, 76, '#a86b45')
    return b
put('expl.11', lab(400, 80, 'One pea. What do the fingers feel?'), two(True), circ(400, 158, 24, '#7cc04f'))
put('expl.11.0', two(False), line([(318, 200), (318, 420)], 12, f'stroke="{RED}"'), line([(482, 180), (482, 420)], 12, f'stroke="{RED}"'), lab(290, 290, 'outer side', RED, a='end'), lab(510, 290, 'outer side', RED, a='start'), lab(290, 480, 'first finger', a='end'), lab(510, 480, 'middle finger', a='start'), lab(400, 70, 'The red sides are far apart'))
put('expl.11.1', two(True), line([(391, 196), (400, 232)], 11, f'stroke="{RED}"'), line([(409, 196), (400, 232)], 11, f'stroke="{RED}"'), circ(400, 168, 25, '#7cc04f'), lab(270, 200, 'outer side of', RED, 24, 'end'), lab(270, 230, 'the first finger', RED, 24, 'end'), line([(280, 212), (385, 208)], 3, f'stroke="{RED}"'), lab(530, 200, 'outer side of', RED, 24, 'start'), lab(530, 230, 'the middle finger', RED, 24, 'start'), line([(520, 212), (415, 208)], 3, f'stroke="{RED}"'), lab(400, 70, 'Now they meet, and one pea touches both'))
def train(x, y, w, col): return rect(x, y, w, 190, col, 14) + ''.join(rect(x + 24 + k * 92, y + 34, 66, 60, '#cfe8f7', 6) for k in range(int((w - 30) // 92))) + rect(x, y + 116, w, 16, YEL, 0)
put('expl.12', '<rect width="800" height="600" fill="#6b5a4c"/>', rect(90, 70, 620, 400, '#dfeaf2', 18), f'<clipPath id="c"><rect x="94" y="74" width="612" height="392" rx="16"/></clipPath><g clip-path="url(#c)">{train(60, 170, 760, RED)}{rect(60, 390, 760, 90, "#9aa0a8", 0)}</g>', rect(90, 70, 620, 400, 'none', 18), big(400, 540, 'Is it us, or is it them?', 32, '#fff'))
put('expl.12.0', rect(290, 60, 220, 480, '#4f9f95', 26), *[rect(302, 100 + k * 110, 20, 74, '#cfe8f7', 4) + rect(478, 100 + k * 110, 20, 74, '#cfe8f7', 4) for k in range(4)], circ(400, 250, 34, '#2b2233'), rect(90, -20, 140, 640, RED, 10), arr(60, 420, 60, 180), rect(570, -20, 250, 640, '#d8cdb9', 0), *[circ(620, y, 20, '#8d8577') for y in (120, 320, 520)], rect(690, 200, 50, 150, '#a8743f'), big(160, 300, 'other', 26, '#fff'), big(160, 332, 'train', 26, '#fff'), big(400, 360, 'your', 26, '#fff'), big(400, 392, 'train', 26, '#fff'), lab(700, 70, 'platform'), lab(700, 105, 'stays still', size=24), lab(715, 385, 'bench', size=24), lab(690, 528, 'pillar', size=24), big(400, 320, 'you', 24, '#fff'), lab(400, 35, 'Seen from above', size=24))
def dots(x, y, n_, hit):
    return ''.join(circ(x + (i % 10) * 36, y + (i // 10) * 36, 13, RED if i < hit else '#a9d18e') for i in range(n_))
put('expl.13.0', lab(200, 90, 'with eyespots'), dots(40, 150, 34, 1), lab(200, 330, '1 of 34 eaten', RED, 30), lab(600, 90, 'eyespots painted over'), dots(440, 150, 20, 13), lab(600, 330, '13 of 20 eaten', RED, 30), circ(190, 440, 13, '#a9d18e'), lab(215, 449, 'one butterfly who lived', a='start'), circ(190, 495, 13, RED), lab(215, 504, 'one butterfly who was eaten', a='start'))
def bird(x, y, s=1, f='#a89a86', leg=True): return f'<g transform="translate({x} {y}) scale({s})">' + poly([(40, 0), (110, 26), (104, 44), (34, 26)], f) + el(0, 0, 58, 36, f, 14) + circ(-52, -32, 25, f) + poly([(-74, -38), (-104, -28), (-74, -24)], '#555') + dot(-58, -38, 5) + (line([(-4, 34), (-4, 66)], 4) + line([(14, 34), (14, 66)], 4) if leg else '') + '</g>'
ST = [(470, 12), (420, 17), (360, 23), (288, 31), (200, 41), (92, 53)]
ex, ey = 568, 296
put('expl.14.0', rect(-10, 430, 820, 180, '#d8b98a', 0), rect(560, 250, 230, 180, '#a98a62', 4), *[line([(565 + i * 15, 425), (560 + i * 16, 235 + (i % 3) * 12)], 4) for i in range(15)], bird(640, 340, .95), *[el(x, 430 - r_ * .75, r_, r_ * .8, '#e6e3de') for x, r_ in ST], *[dashed([(576, 304), (x, 430 - r_ * 1.5)], '#c98b12', 2.5) for x, r_ in ST[::5]], *[dashed([(576, 304), (x - (0 if 1 else r_), 430)], '#c98b12', 2.5) for x, r_ in ST[::5]], lab(300, 90, 'the court, seen from the side'), lab(630, 200, 'the female stands here'), lab(490, 490, 'small stones'), lab(140, 490, 'big stones'), arr(420, 540, 200, 540), lab(310, 580, 'further away from her', size=24))
put('roots.0', face(400, 360, 'short', s=1.2, shirt=TEAL), page(250, 400, 300, 180), al(330, 440, 140, 'in', 5, 22), al(330, 495, 140, 'out', 5, 22), ruler(330, 525, 10, 14, 36), tube('M300,470 L262,520', 34, SKIN), tube('M500,470 L538,520', 34, SKIN), bubble(165, 130, 145, 88, 320, 250), al(95, 100, 100, 'in', 5, 20), al(95, 160, 140, 'out', 5, 20), bubble(635, 130, 145, 88, 480, 250), lab(635, 144, '10 = 10', size=40))
# ------ terms
put('term.8', f'<rect width="800" height="600" fill="#9c9ca4"/>', shade(230, 280, 125, True), shade(570, 280, 125, False), big(230, 480, 'light at the top', 28), big(570, 480, 'light at the bottom', 28))
def tank(x, y, s): return f'<g transform="translate({x} {y}) scale({s})">' + line([(-40, 0), (-34, -80)], 7) + line([(40, 0), (34, -80)], 7) + rect(-56, -150, 112, 78, '#c9d2dc', 8) + '</g>'
def pinch(x, y, gap, col=SKIN): return tube(f'M{x+190},{y+30} C{x+150},{y-90} {x+70},{y-gap/2-30} {x},{y-gap/2-26}', 44, col) + tube(f'M{x+190},{y+50} C{x+130},{y+90} {x+70},{y+gap/2+36} {x},{y+gap/2+26}', 44, col) + tube(f'M{x+215},{y+60} L{x+400},{y+190}', 96, col)
SC = '<rect width="800" height="400" fill="#cfe8f7"/><rect y="400" width="800" height="200" fill="#a8cf7f"/>'
put('term.13', SC, tank(330, 400, .85), pinch(330, 337, 136), lab(400, 60, 'The tank is big and far away.'), lab(300, 560, 'The fingers are near.'))
# ------ covers of activities: only the question
put('flow.a1', page(160, 30, 480, 540), TR, strip(120, 200, 110, 32), strip(700, 420, 110, 32), lab(400, 320, 'Does it matter'), lab(400, 356, 'where you put them?'))
put('flow.a2', page(130, 70, 540, 430), *[circ(x, y, 62, '#fff') for x in (230, 400, 570) for y in (185, 375)], hand(630, 400), lab(400, 560, 'Can a flat circle stick out?'))
def birdy(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + poly([(38, -4), (78, -18), (76, 14)], BLUE) + el(0, 0, 46, 30, BLUE) + circ(-38, -24, 21, BLUE) + poly([(-58, -28), (-80, -20), (-56, -16)], OR) + dot(-43, -29, 4) + '</g>'
def cage(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + path('M-80,90 L-80,-20 C-80,-110 80,-110 80,-20 L80,90 Z', w=5) + ''.join(line([(k, 90), (k, -88 + abs(k) * .5)], 4) for k in (-48, -16, 16, 48)) + rect(-92, 88, 184, 18, WOOD, 4) + circ(0, -102, 10, 'none') + '</g>'
put('flow.a3', circ(210, 290, 155, PAPER), birdy(210, 300, 1.2), circ(590, 290, 155, PAPER), cage(590, 300, 1), lab(210, 500, 'front'), lab(590, 500, 'back'), q(400, 320))
def topview():
    b = circ(400, 480, 88, '#2b2233') + poly([(385, 398), (400, 374), (415, 398)], SKIN) + tube('M250,590 L320,575', 60, OR) + tube('M550,590 L480,575', 60, OR) + el(362, 408, 15, 10, '#fff') + el(438, 408, 15, 10, '#fff')
    b += rect(422, 130, 46, 262, '#fdf8ea', 4) + tube('M570,560 L590,400 L490,300', 40, SKIN)
    return b
put('flow.a4', rect(150, 230, 300, 90, '#fdf8ea', 6), el(450, 275, 22, 45, '#e9dfc8'), el(150, 275, 22, 45, '#fff'), rect(545, 270, 130, 170, SKIN, 40), *[tube(f'M{566+i*29},{290} L{564+i*31},{[170,145,155,185][i]}', 24, SKIN) for i in range(4)], tube('M548,400 L505,340', 26, SKIN), lab(300, 400, 'a paper tube'), lab(610, 500, 'your hand'), q(470, 130))
put('setup.a4.1', topview(), tube('M235,560 L215,400 L345,262', 40, SKIN), rect(336, 236, 86, 22, SKIN, 10), arr(300, 200, 300, 320), lab(400, 45, 'Seen from above', size=24), lab(600, 180, 'tube at the right eye'), lab(165, 180, 'left hand, flat,'), lab(165, 212, 'palm facing you'), line([(300, 225), (345, 240)], 3))
put('flow.a6', page(70, 70, 660, 450), ring(250, 290, 34, 66, 104, 4), ring(570, 290, 34, 24, 64, 8))
put('flow.a7', page(80, 140, 280, 300), circ(160, 360, 18, INK), page(440, 140, 280, 300), circ(620, 360, 18, INK), lab(220, 490, 'page 1'), lab(580, 490, 'page 2'), q(400, 100))
put('flow.c1', *[rect(180 + i * 6, 130 + i * 6, 400, 340, PAPER, 6) for i in range(6, -1, -1)], rect(160, 130, 36, 340, TEAL, 4), circ(480, 250, 22, RED), lab(400, 560, 'How few pages make a smooth bounce?'))
put('flow.e1', *[page(60, 60 + i * 160, 680, 120) + al(230, 120 + i * 160, 340, k) for i, k in enumerate(('', 'in', 'out'))], lab(400, 570, 'How long will people draw them?'))
put('flow.e2', two(True, x=300), circ(560, 250, 28, '#7cc04f'), circ(650, 250, 28, '#7cc04f'), lab(605, 350, 'one or two?', size=32))
# ------ steps
put('setup.e1.1', *[page(60, 50 + i * 120, 480, 96) + al(160, 98 + i * 120, 270, k, 6, 32) for i, k in enumerate(('', 'in', 'out'))], lab(665, 130, 'too long?', size=30), lab(665, 210, 'too short?', size=30), lab(665, 290, 'just right?', size=30), lab(400, 500, 'Write your guess down'))
put('setup.e1.2', strips(0, 400, 'in'), lab(320, 75, 'test line'), lab(310, 500, 'copy, pushed to the right'), lab(310, 540, 'start at the dot, no ruler', size=24))
put('setup.e1.3', page(60, 130, 680, 130), dot(150, 200, 9), line([(150, 200), (720, 200)], 7), rect(560, 120, 200, 150, '#fff6e0', 0).replace('class="o"', ''), ruler(150, 270, 16, 35, 56), lab(150, 385, '0 at the dot', RED), arr(150, 355, 150, 335), lab(640, 205, '?', RED, 70), lab(400, 470, 'Measure from the dot to the end'))
put('setup.e1.4', *[page(40, 40 + i * 118, 440, 100) + al(110, 76 + i * 118, 300, k, 5, 26) + ruler(110, 98 + i * 118, 10, 30, 36, False) for i, k in enumerate(('', 'in', 'out'))], lab(640, 130, 'All are 10 cm!', size=30), page(240, 440, 500, 100), dot(310, 490, 8), lab(520, 499, 'now copy this one again', size=24), arr(190, 395, 260, 440))
put('setup.e1.5', face(200, 400, 'long', s=1.3, mouth='o'), *[rect(390, 70 + i * 150, 370, 110, PAPER, 20) + lab(575, 135 + i * 150, t, size=28) for i, t in enumerate(('What I think now', 'What I saw', 'Why I think so'))])
put('setup.e2.0', page(90, 50, 330, 500), *[lab(150, 110 + i * 62, ('1', '2', '3', '4', '5', '…', '20')[i]) + line([(190, 112 + i * 62), (380, 112 + i * 62)], 3) for i in range(7)], circ(590, 190, 74, '#cfd3da'), lab(590, 200, 'coin', size=30), lab(590, 340, 'heads: one pea'), lab(590, 385, 'tails: two peas'), lab(590, 490, 'Keep the list secret!', RED))
put('setup.e2.1', two(False, x=210), two(True, x=590), circ(360, 140, 20, '#7cc04f'), circ(420, 140, 20, '#7cc04f'), lab(400, 70, 'one pea or two?', size=32))
def tbl(x, t): return rect(x, 130, 300, 340, PAPER, 6) + lab(x + 150, 110, t) + ''.join(line([(x, 130 + k * 68), (x + 300, 130 + k * 68)], 3) for k in range(1, 5)) + line([(x + 150, 130), (x + 150, 470)], 3)
put('setup.e2.4', tbl(70, 'tries 1 to 10'), tbl(430, 'tries 11 to 20'), lab(220, 525, 'side by side: … of 10'), lab(580, 525, 'crossed: … of 10'))
def six(up, flip=False):
    b = page(150, 40, 500, 480)
    for i in range(6):
        x, y = 250 + (i % 3) * 150, 150 + (i // 3) * 220
        b += (shade(x, y, 60, i < 3) if up else '') + f'<circle cx="{x}" cy="{y}" r="60" fill="none" stroke="{INK}" stroke-width="3"/>' + big(x, y + 98, str(i + 1), 30)
    return f'<g transform="rotate(180 400 280)">{b}</g>' if flip else b
put('setup.a2.0', six(True), circ(85, 300, 40, '#c8453a'), lab(85, 375, 'bottle', size=24), lab(85, 403, 'cap', size=24), pencil(660, 330, -40), lab(400, 568, '1, 2, 3 dark at the bottom. 4, 5, 6 dark at the top.', size=24))
put('setup.a2.1', six(True), lab(75, 250, 'bump', size=28), lab(75, 290, 'or'), lab(75, 330, 'dent?', size=28), lab(400, 568, 'Look from a little distance', size=26))
put('setup.a2.2', six(True, True), path('M690,420 C780,320 780,220 690,120', w=6, col=RED), arr(706, 138, 688, 116), lab(400, 568, 'Upside down. Where is number 1 now?', size=26))
put('setup.a2.3', rect(90, 90, 620, 420, '#f7ead0', 0), rect(440, 170, 200, 180, '#bfe3f7', 2), sun(540, 225, 26), line([(260, 90), (260, 170)], 5), poly([(210, 220), (310, 220), (285, 170), (235, 170)], OR), dot(260, 232, 14, '#ffd84a'), face(290, 505, 'short', s=.8), lab(540, 395, 'the Sun outside', size=24), lab(260, 75, 'a lamp', size=24), rect(-10, 510, 820, 100, '#c99a5b', 0))
put('setup.a3.0', circ(190, 300, 145, PAPER), birdy(190, 308, 1.15), circ(610, 300, 145, PAPER), cage(610, 308, .95), lab(190, 490, 'front: a bird'), lab(610, 490, 'back: a cage'), path('M360,180 C440,200 440,400 360,420', w=6, col=RED), arr(380, 412, 356, 422), lab(400, 75, 'Turn it from top to bottom,'), lab(400, 110, 'like a wall calendar'))
put('setup.a3.3', circ(220, 250, 110, PAPER), birdy(220, 256, .9), circ(580, 250, 110, PAPER), cage(580, 256, .72), lab(400, 262, 'and'), lab(400, 450, 'Two pictures, never on the same side.'), lab(400, 495, 'So why did you see one?'))
TUM, CAP, COIN = 66, 28, 23
def rings(a=True): return page(60, 60, 680, 470) + ring(250, 295, CAP, TUM, 97, 4, '#fff').replace('#bcd8f0', '#fff') + ring(590, 295, CAP, COIN, 64, 8, '#fff').replace('#bcd8f0', '#fff')
put('setup.a6.0', rings(), lab(250, 110 - 10, 'tumbler, 4 times', size=24), lab(590, 180, 'coin, 8 times', size=24), lab(420, 575, 'The two middle circles come from the same cap', size=25), line([(420, 550), (262, 315)], 3), line([(440, 550), (580, 315)], 3))
put('setup.a6.1', rings(), lab(400, 575, 'Look only at the two middle circles', size=26))
put('setup.a6.2', rings(), *[ruler(x - CAP, 300, 6, 18.7, 40, False) + dashed([(x - CAP, 250), (x - CAP, 300)], RED, 4) + dashed([(x + CAP, 250), (x + CAP, 300)], RED, 4) for x in (250, 590)], lab(400, 575, 'How wide is each middle circle?', size=26))
put('setup.a7.0', page(40, 110, 330, 380), circ(200, 430, 15, INK), lab(205, 80, 'page 1'), page(430, 110, 330, 380), circ(590, 430, 15, '#fff').replace('stroke', 'x'), dashed([(575, 430), (590, 415), (605, 430), (590, 445), (575, 430)], '#888', 3), circ(690, 430, 15, INK), arr(606, 390, 690, 390), lab(648, 372, '3 cm'), lab(595, 80, 'page 2'), lab(400, 550, 'Both dots at the same height'))
put('setup.a7.1', page(140, 80, 480, 420), circ(560, 440, 15, INK), path('M140,80 L620,80 L620,300 C560,330 520,380 510,500 L140,500 Z', '#fbf3df'), circ(450, 440, 15, INK), path('M620,300 C560,330 520,380 510,500 C540,440 580,400 640,380 Z', '#e5d9bd'), tube('M760,300 L690,350 L634,378', 34, SKIN), arr(700, 470, 700, 410), arr(740, 410, 740, 470), lab(380, 50, 'lift the corner of page 1, let it drop, lift it again'), lab(330, 560, 'first slowly, then fast'))
put('setup.a7.2', page(60, 130, 290, 280), circ(150, 330, 16, INK), page(450, 130, 290, 280), circ(630, 330, 16, INK), lab(205, 460, 'stays here'), lab(595, 460, 'stays here'), lab(400, 540, 'So what made the movement?'), q(400, 290))
put('setup.c1.0', lab(400, 60, 'the path, on scrap paper'), page(90, 85, 620, 190), dashed([(150, 115), (230, 165), (290, 205), (400, 250), (510, 205), (570, 165), (650, 115)], RED, 5), line([(110, 268), (690, 268)], 5), lab(400, 330, 'the pages'), *[page(50 + i * 144, 355, 124, 150) + line([(54 + i * 144, 490), (170 + i * 144, 490)], 4) + circ(50 + i * 144 + [20, 42, 62, 82, 104][i], [385, 425, 475, 425, 385][i], 14, RED) + lab(112 + i * 144, 550, str(i + 1)) for i in range(5)])
put('setup.c1.2', *[rect(70 + i * 138, 190, 120, 150, PAPER, 4) + line([(74 + i * 138, 325), (186 + i * 138, 325)], 4) + circ(70 + i * 138 + [18, 40, 60, 80, 102][i], [215, 260, 310, 260, 215][i], 13, RED) for i in range(5)], lab(400, 120, 'Every page is still.', size=30), lab(400, 440, 'So where does the bounce come from?', size=30))
def body(x, y, s, col, hair='short'): return f'<g transform="translate({x} {y}) scale({s})">' + tube('M-16,0 L-16,-80', 24, '#5b5f8f') + tube('M16,0 L16,-80', 24, '#5b5f8f') + rect(-34, -170, 68, 100, col, 16) + tube('M-34,-150 L-46,-92', 18, SKIN) + tube('M34,-150 L46,-92', 18, SKIN) + circ(0, -200, 32, SKIN) + path('M-33,-202 C-34,-246 34,-246 33,-202 C14,-218 -14,-218 -33,-202 Z', '#2b2233') + '</g>'
put('setup.c2.0', rect(-10, 480, 820, 130, WOOD, 0), body(720, 490, 1, BLUE), rect(70, 330, 26, 100, '#33313f', 6), rect(30, 430, 110, 54, '#b98a55', 4), lab(85, 310, 'phone'), f'<g transform="translate(205 385) scale(.5)">{rect(-50, -40, 110, 70, "#9aa0aa", 24)}{circ(70, -40, 34, "#9aa0aa")}{tube("M98,-28 C124,0 112,40 130,46", 12, "#9aa0aa")}{rect(-44, 20, 26, 60, "#9aa0aa", 6)}{rect(26, 20, 26, 60, "#9aa0aa", 6)}</g>', rect(165, 425, 90, 59, '#b98a55', 4), lab(225, 310, 'toy, close'), arr(300, 540, 690, 540), lab(480, 580, '5 metres or more', size=26), lab(650, 220, 'person, far away'))
put('setup.c2.2', face(210, 430, 'grey', s=1.15, shirt=PINK), face(590, 430, 'short', s=1.05, shirt=OR), rect(345, 330, 110, 200, '#33313f', 12), rect(355, 348, 90, 160, '#cfe8f7', 4), tube('M560,540 L470,470', 34, SKIN), rect(60, 60, 300, 100, '#fff', 30), lab(210, 120, 'What do I see?', size=28), lab(590, 120, 'Don\'t tell them anything!', size=26))
put('setup.g1.2', rect(-10, 380, 820, 230, WOOD, 0), face(200, 320, 'long', s=1.05), face(600, 320, 'short', s=1.05, shirt=BLUE), *[el(110 + (i % 7) * 30, 440 + (i // 7) * 32, 10, 8, '#6b4226') for i in range(14)], *[el(520 + (i % 7) * 30, 440 + (i // 7) * 32, 10, 8, '#6b4226') for i in range(9)], page(340, 410, 130, 90), al(372, 440, 64, 'in', 4, 14), al(372, 474, 64, 'out', 4, 14), lab(200, 540, '14 tokens'), lab(610, 540, '9 tokens'), lab(405, 540, 'fooled me!', RED, 24))
put('setup.g2.2', rect(-10, 400, 820, 210, WOOD, 0), face(210, 350, 'long', s=1.15, mouth='o', shirt='#8b6cc4'), rect(350, 60, 400, 190, '#fff', 30), lab(550, 130, 'What did the brain'), lab(550, 165, 'get wrong, and which'), lab(550, 200, 'clue fooled it?'), page(380, 430, 160, 120), tracks(460, 445, 535, 40, 120), strip(460, 462, 34, 11), strip(460, 520, 34, 11))
put('story.5', rect(-10, -10, 820, 620, '#b98a55', 0), page(90, 50, 300, 500), page(390, 50, 300, 500), tracks(240, 90, 510, 80, 240), strip(240, 135, 66, 22).replace(YEL, '#fff'), strip(240, 460, 66, 22).replace(YEL, '#fff'), tube('M760,420 C660,420 640,330 540,330', 30, '#f6c65b'), circ(745, 420, 46, TEAL), lab(560, 200, '3 cm and 3 cm', size=28), lab(590, 400, 'tape', size=24), tube('M380,640 L330,560 L275,480', 40, SKIN))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

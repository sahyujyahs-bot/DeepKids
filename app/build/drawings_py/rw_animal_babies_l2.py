"""Code-drawn pictures for the Animal babies L2 lesson: python3 rw_animal_babies_l2.py <out folder>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, caterpillar
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
import math
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def save(k, b): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
Y, O, B, K = '#ffd23f', '#f28c28', '#7a4a2a', '#23202b'
CLOTH, PINK, SKIN, GREEN, SKY = '#3a2f3f', '#eeb3a3', '#a9683f', '#8fbf6a', '#cfe8f5'
def flip(b, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def thin(pts, w=3): return line(pts, w)
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def panel(x, y, w, h, f='#fffdf5'): return rect(x, y, w, h, f, 16)
# ---- animals: feet at 0,0, facing right ----
def hen(wing=False, kids=0, mouth=False):
    b = poly([(-70, -95), (-125, -150), (-118, -80), (-75, -60)], '#8a4b25') + line([(-10, -30), (-10, 0), (6, 0)], 6) + line([(18, -30), (18, 0), (34, 0)], 6)
    b += el(0, -75, 82, 55, '#b5652f') + el(62, -125, 26, 40, '#b5652f', 20) + circ(78, -158, 27, '#b5652f')
    b += path('M62,-182 q4,-20 14,-4 q6,-20 14,-1 q10,-12 8,10 Z', '#d93a35') + el(96, -132, 7, 13, '#d93a35')
    b += (poly([(103, -168), (130, -172), (104, -158)], Y) + poly([(103, -154), (126, -144), (102, -148)], Y)) if mouth else poly([(103, -166), (130, -156), (103, -148)], Y)
    b += dot(84, -163, 5)
    if kids:
        b += path('M-60,-95 Q-10,-130 40,-85 Q30,-10 -20,-14 Q-65,-20 -60,-95 Z', '#8a4b25')
        for x in (-48, -12, 24)[:kids]: b += circ(x, -16, 17, '#ffe07a') + dot(x + 6, -20, 3) + poly([(x + 15, -20), (x + 25, -15), (x + 15, -11)], O)
    else: b += path('M-50,-90 Q-5,-120 30,-80 Q0,-40 -50,-90 Z', '#8a4b25')
    return b
def hchick(peck=False):
    b = line([(-6, -14), (-6, 0), (2, 0)], 4) + line([(8, -14), (8, 0), (16, 0)], 4) + el(0, -32, 27, 22, '#ffe07a')
    if peck: return b + circ(30, -28, 16, '#ffe07a') + dot(33, -31, 3) + poly([(40, -22), (50, -6), (32, -14)], O)
    return b + circ(20, -60, 17, '#ffe07a') + dot(26, -63, 3) + poly([(36, -64), (49, -58), (36, -53)], O) + path('M-14,-36 q12,-8 20,4 q-10,8 -20,-4 Z', '#f6c744')
def nestling(open_=True, edge=Y, inside='#e0493f'):  # a bare chick, feet at 0,0, about 430 high when begging
    wing = path('M-60,-120 Q0,-160 50,-100 Q-10,-60 -60,-120 Z', '#e59f8d') + line([(-40, -6), (-40, 0), (-10, 0)], 6) + line([(40, -6), (40, 0), (70, 0)], 6)
    fluff = ''.join(path(f'M{x-330},{y-500} q-6,-22 -18,-26 M{x-330},{y-500} q2,-24 -4,-34 M{x-330},{y-500} q10,-18 14,-28', w=3) for x, y in ((250, 318), (300, 304), (350, 302), (205, 352)))
    b = el(0, -100, 150, 105, PINK)
    if open_:
        b += path('M90,-160 L140,-270 L210,-240 L140,-120 Z', PINK) + f'<path d="M85,-155 L138,-262 L203,-233 L135,-115 Z" fill="{PINK}"/>' + circ(180, -285, 68, PINK)
        b += path('M215,-340 L310,-418 L278,-310 L325,-232 L218,-238 Q190,-290 215,-340 Z', edge) + path('M230,-328 L286,-378 L258,-308 L290,-252 L232,-256 Q216,-292 230,-328 Z', inside, w=2) + path('M152,-300 q14,14 28,0', w=6)
    else: b += circ(125, -185, 68, PINK) + path('M172,-212 L236,-182 L172,-150 Z', edge) + path('M172,-182 L232,-182', w=3) + path('M110,-200 q14,14 28,0', w=6)
    return b + fluff + wing
def chick(x, y, s, *a, **k): return g(nestling(*a, **k).replace('class="o', 'vector-effect="non-scaling-stroke" class="o'), x, y, s)
def nest(w=150): return path(f'M{-w},-40 Q0,-10 {w},-40 Q{w-20},50 0,54 Q{-w+20},50 {-w},-40 Z', '#a9794a') + ''.join(thin([(x, -12 + abs(x) / -12), (x + 30, 14)]) for x in range(-w + 40, w - 50, 34))
def sparrow(male=False, food=None, fly=False, young=False, gape=False):
    b = poly([(-62, -52), (-128, -46), (-126, -24), (-58, -32)], '#7a5230')
    if not fly: b += line([(-4, -14), (-4, 0), (10, 0)], 4) + line([(14, -14), (14, 0), (28, 0)], 4)
    if fly: b += path('M10,-62 Q-10,-150 -90,-160 Q-60,-90 -30,-50 Z', '#8a5a33')
    b += el(-8, -46, 62, 36, '#d3c2a8') + circ(52, -82, 29, '#d3c2a8' if not male else '#9a9a9a')
    if male: b += path('M68,-66 Q60,-36 34,-40 Q40,-60 58,-70 Z', '#23202b') + path('M26,-84 Q34,-60 46,-58 Q40,-80 46,-100 Z', '#8a4b25')
    b += path('M-50,-64 Q0,-82 26,-46 Q-10,-20 -50,-64 Z', '#9c6238') + thin([(-32, -58), (8, -42)]) + dot(60, -88, 5)
    if gape: b += poly([(76, -96), (112, -122), (92, -84)], Y) + poly([(76, -72), (112, -58), (92, -84)], Y) + poly([(82, -89), (98, -101), (89, -84), (98, -71), (82, -79)], '#e0493f')
    else:
        b += poly([(78, -92), (106, -80), (78, -70)], '#4a4038' if male else '#b98a55')
        if young: b += path('M76,-78 L90,-76 L78,-69 Z', Y)
    if food == 'worm': b += caterpillar(124, -74, .42)
    if food == 'moth': b += el(112, -92, 20, 11, '#cdb58a', -30) + el(112, -66, 20, 11, '#cdb58a', 30) + el(114, -79, 15, 6, '#7a5230')
    return b
def cow(c='#b87a48', calf=False, hy=-158):
    b = ''.join(rect(x, -66, 17, 66, c, 5) for x in (-74, -46, 34, 62)) + line([(-88, -130), (-108, -100), (-104, -62)], 5) + rect(-90, -142, 180, 88, c, 34)
    if not calf: b += el(-36, -52, 24, 13, '#f0b6a8')
    b += path(f'M62,-136 L{112},{hy-16} L{112},{hy+26} L78,-84 Z', c) + el(118, hy, 30, 36, c, -18) + el(130, hy + 24, 22, 15, '#f0c9b4') + dot(137, hy + 21, 3)
    b += el(90, hy - 20, 19, 9, c, 20) + dot(124, hy - 8, 5)
    if not calf: b += path(f'M108,{hy-32} q-8,-26 10,-34 M{84},{hy-32} q-12,-18 -2,-32', w=6)
    return b
def cat(stage, c='#e79b4f'):  # 0 newborn, 1 eyes open, 2 running, 3 adult
    if stage < 2:
        b = line([(-60, -12), (-84, -22)], 8) + el(0, -24, 64, 25, c) + el(34, -4, 15, 7, c) + el(-34, -4, 15, 7, c)
        hx, hy, r = 62, -32, 28
    else:
        b = line([(-66, -66), (-104, -90), (-100, -124)], 9) + ''.join(rect(x, -44, 14, 44, c, 5) for x in (-58, -36, 26, 48)) + rect(-70, -88, 140, 56, c, 27)
        hx, hy, r = 78, -102, 30
    b += poly([(hx - 26, hy - 12), (hx - 20, hy - 42), (hx - 2, hy - 25)], c) + poly([(hx + 26, hy - 12), (hx + 20, hy - 42), (hx + 2, hy - 25)], c) if stage else el(hx - 20, hy - 22, 9, 7, c) + el(hx + 20, hy - 22, 9, 7, c)
    b += circ(hx, hy, r, c)
    b += (path(f'M{hx-17},{hy-3} q6,6 12,0', w=3) + path(f'M{hx+5},{hy-3} q6,6 12,0', w=3)) if stage == 0 else dot(hx - 10, hy - 4, 4) + dot(hx + 10, hy - 4, 4)
    return b + poly([(hx - 4, hy + 7), (hx + 4, hy + 7), (hx, hy + 12)], '#d9717a')
def dog(c='#a87445'):
    b = line([(-70, -84), (-100, -116)], 9) + ''.join(rect(x, -50, 15, 50, c, 5) for x in (-60, -36, 28, 50)) + rect(-72, -96, 144, 58, c, 27)
    return b + circ(82, -112, 30, c) + el(106, -102, 19, 13, c) + dot(122, -105, 5) + el(64, -112, 11, 25, '#6d4526', 12) + dot(90, -119, 4)
def kite(): return path('M-70,-16 Q-30,-34 0,-6 Q30,-34 70,-16 Q36,-6 8,10 L12,32 L0,26 L-12,32 L-8,10 Q-36,-6 -70,-16 Z', '#6d4526')
# ---- people: feet at 0,0 ----
def person(h, shirt='#3f8fc4', legs='#4d4660', hair='short', head=.15, arms='down', skin=SKIN):
    r = h * head / 1.1; top = -h + 2 * r; w = h * .13; hip = -h * .42
    b = rect(-w * .8, hip, w * .7, -hip, legs, 5) + rect(w * .1, hip, w * .7, -hip, legs, 5)
    if arms == 'up': b += line([(-w, top + 18), (-w - h * .12, top - r * .6)], 13, f'stroke="{skin}"') + line([(w, top + 18), (w + h * .12, top - r * .6)], 13, f'stroke="{skin}"')
    else: b += line([(-w, top + 14), (-w - h * .05, hip + 4)], 13, f'stroke="{skin}"') + line([(w, top + 14), (w + h * .05, hip + 4)], 13, f'stroke="{skin}"')
    cy = -h + r
    if hair == 'long': b += rect(-r * 1.3, cy - r * .8, r * 2.6, r * 2.5, K, r * .8)
    b += rect(-w, top + 2, 2 * w, hip - top + 8, shirt, 12)
    b += circ(0, cy, r, skin) + path(f'M{-r},{cy-r*.1} Q{-r*.9},{cy-r*1.15} 0,{cy-r*1.1} Q{r*.9},{cy-r*1.15} {r},{cy-r*.1} Q{r*.3},{cy-r*.65} {-r},{cy-r*.1} Z', K)
    return b + dot(-r * .36, cy + r * .08, max(3, r * .1)) + dot(r * .36, cy + r * .08, max(3, r * .1)) + path(f'M{-r*.35},{cy+r*.45} q{r*.35},{r*.3} {r*.7},0', w=3)
def face(mood, r=58, skin=SKIN):
    b = circ(0, 0, r, skin) + path(f'M-16,{-r+4} q14,-26 26,-6', w=6)
    if mood == 'cry': b += path('M-32,-10 l18,8 M32,-10 l-18,8', w=5) + el(0, 24, 20, 16, '#b23a3a') + el(-34, 18, 6, 10, '#7cc3ee') + el(34, 18, 6, 10, '#7cc3ee')
    else: b += dot(-20, -6, 6) + dot(20, -6, 6) + path('M-24,16 Q0,44 24,16 Z', '#b23a3a')
    return b
def baby(c='#f4b942'):  # lying on a mat
    return el(0, 6, 120, 16, '#9fd0c7') + el(20, -24, 66, 27, c) + el(84, -14, 18, 11, SKIN, 10) + el(20, -50, 9, 22, SKIN, 25) + circ(-58, -30, 32, SKIN) + path('M-66,-62 q6,-14 16,-4', w=5) + dot(-68, -34, 4) + dot(-48, -34, 4) + path('M-66,-20 q8,8 16,0', w=3)
def hand(chana=True):  # pointing down, finger tips at 0,0
    b = rect(-34, -190, 68, 90, '#3f8fc4', 10) + rect(-25, -112, 50, 40, SKIN, 8) + rect(-34, -86, 68, 52, SKIN, 20)
    b += ''.join(rect(x, -46, 15, l, SKIN, 7) for x, l in ((-33, 30), (-16, 42), (1, 42), (18, 30)))
    return b + (dot(0, 6, 11, INK) + dot(0, 6, 8, '#d9a860') if chana else '')
def chana(x, y): return circ(x, y, 9, '#d9a860')
# ---- experiment ----
SPOT = [(230, 250, Y), (385, 235, K), (545, 255, O), (300, 345, B), (455, 335, Y), (590, 375, K), (215, 435, O), (430, 445, B)]
def box(spots=SPOT, dim=0, x=140, y=170, w=520, h=350):
    b = rect(x, y, w, h, '#c99a62', 18) + rect(x + 24, y + 24, w - 48, h - 48, CLOTH, 10)
    return b + ''.join(circ(a, c, 34, f) for a, c, f in spots) + (f'<rect width="800" height="600" fill="#15132a" opacity="{dim}"/>' if dim else '')

save('hook', bg('#d9a878') + ''.join(line([(0, y), (800, y)], 3) + ''.join(line([(x, y), (x, y + 60)], 3) for x in range(60 if (y // 60) % 2 else 0, 800, 120)) for y in range(0, 600, 60))
     + el(290, 320, 195, 165, '#231d2b') + big(290, 365, '?', 130, '#ffffff') + flip(sparrow(food='worm', fly=True), 650, 300, 1.25))
xs = [(95, .72), (265, .78), (440, .72), (655, 1.12)]
save('expl.0.0', line([(30, 400), (770, 400)], 5) + ''.join(g(cat(i), x, 398, s) for i, (x, s) in enumerate(xs))
     + big(95, 440, 'just born', 25) + big(265, 440, '2 weeks', 25) + big(440, 440, '5 weeks', 25) + big(655, 440, 'adult', 25)
     + big(95, 474, 'eyes shut', 24, TEAL) + big(265, 474, 'eyes open', 24, TEAL) + big(440, 474, 'runs, has teeth', 24, TEAL) + big(655, 474, 'hunts', 24, TEAL))
def humans(labels):
    b = line([(20, 480), (780, 480)], 5) + g(baby(), 95, 462, .62) + g(person(150, '#e8745a', head=.2), 245, 478) + g(person(232, '#5aa469', hair='long', head=.15), 385, 478) + g(person(330, '#3f8fc4', head=.12), 530, 478) + g(person(365, '#b0568f', hair='long', head=.11), 690, 478)
    for x, t in zip((95, 245, 385, 530, 690), labels): b += big(x, 530, t, 27)
    return b
save('expl.0.1', humans(['baby', 'toddler', 'child', 'teenager', 'adult']))
save('ws.ws-stretch.7', humans('12345'))
def years(y, n, c, soft=0): return ''.join(rect(44 + i * 40, y, 36, 50, c if i < n else ('#f8dca0' if i < n + soft else '#ffffff'), 5) for i in range(18))
save('expl.1.0', g(dog(), 120, 170, .8) + big(230, 140, 'a dog: 1 to 2 years', 30, a='start') + years(195, 2, O)
     + g(person(150, '#5aa469', head=.17), 105, 418) + big(230, 380, 'a human: about 18 years', 30, a='start') + years(440, 18, TEAL)
     + big(400, 545, 'one box = one year', 27))
save('expl.2.0', rect(0, 440, 800, 160, GREEN, 0) + g(cow(calf=True), 250, 470, 1.55) + g(hchick(True), 590, 480, 1.9) + ''.join(dot(x, y, 5, '#a8702a') for x, y in ((688, 476), (712, 488), (664, 492))) + big(260, 550, 'calf', 30) + big(600, 550, "hen's chick", 30))
save('expl.2.1', ''.join(panel(x, 90, 236, 400) for x in (24, 282, 540)) + chick(135, 345, .4, False) + g(nest(100), 142, 350) + g(cat(0), 388, 360, 1.15) + g(baby(), 658, 360, .88)
     + big(142, 462, 'sparrow chick', 28) + big(400, 462, 'kitten', 28) + big(658, 462, 'human baby', 28))
def three(a, b, c, la, lb, lc): return ''.join(panel(x, 90, 250, 420) for x in (14, 275, 536)) + a + b + c + big(139, 480, la, 26) + big(400, 480, lb, 26) + big(661, 480, lc, 26)
save('expl.3.0', three(g(cow(), 122, 420, .8) + flip(cow('#d9a06a', True, -100), 148, 420, .42), chick(345, 395, .28) + chick(425, 395, .28) + g(nest(90), 398, 395) + flip(sparrow(food='worm', fly=True), 430, 225, .72), g(hen(kids=3), 658, 420, .8), 'giving milk', 'bringing insects', 'keeping warm'))
save('expl.3.1', three(g(kite(), 139, 165) + g(hen(mouth=True), 152, 420, .72) + g(hchick(), 45, 424, .8), g(cow(hy=-80), 352, 420, .64) + flip(cow('#d9a06a', True), 472, 420, .4), g(hen(), 632, 420, .7) + path('M640,424 l-20,10 M655,426 l-22,12', w=4) + g(hchick(True), 725, 424, .8) + ''.join(dot(x, 428, 4, '#a8702a') for x in (767, 774, 760)), 'keeping safe', 'keeping clean', 'teaching'))
def hexa(cx, cy, r, f): return poly([(round(cx + r * math.sin(math.radians(a))), round(cy + r * math.cos(math.radians(a)))) for a in range(0, 360, 60)], f)
h = ''
cells = [(x * 156 + (78 if r % 2 else 0) + 20, r * 135 + 40) for r in range(5) for x in range(-1, 6)]
for n, (x, y) in enumerate(cells): h += hexa(x, y, 88, '#e9a93a') + hexa(x, y, 72, '#8a5418')
def grub(x, y): return path(f'M{x-26},{y-14} q-10,42 26,42 q36,0 26,-42', w=32, col=INK) + path(f'M{x-26},{y-14} q-10,42 26,42 q36,0 26,-42', w=24, col='#fffaf0')
h += ''.join(grub(x, y) for x, y in ((176, 310), (332, 310), (254, 445), (566, 445), (254, 175), (644, 310)))
bee = el(-58, -46, 74, 28, '#dff0f8', 24) + el(-50, 46, 74, 28, '#dff0f8', -24) + el(-62, 0, 76, 42, '#f2b632') + ''.join(path(f'M{x},{-w} Q{x+12},0 {x},{w}', w=13) for x, w in ((-104, 32), (-76, 38), (-48, 38))) + circ(30, 0, 36, '#8a5a2a') + circ(76, 0, 24, '#5a3a1c') + line([(92, -14), (116, -28)], 4) + line([(92, 14), (116, 28)], 4)
save('expl.4.0', h + g(bee, 462, 210, 1, 128) + rect(470, 22, 250, 50, '#fff6e0', 12) + big(595, 57, 'worker bee', 29) + rect(64, 530, 300, 50, '#fff6e0', 12) + big(214, 565, 'young bee (white)', 29) + arrow(210, 528, 244, 482))
save('expl.5.0', chick(215, 480, .55) + chick(390, 480, .55) + chick(545, 480, .5, False) + g(nest(270), 390, 480, 1) + flip(sparrow(food='worm'), 660, 160, 1.2) + line([(560, 163), (800, 163)], 10) + big(270, 580, 'hungry, begging', 29) + big(590, 580, 'just been fed', 29))
save('expl.5.1', three(g(face('cry'), 139, 280, 1.25), rect(275 + 20, 262, 120, 52, SKIN, 24) + rect(500, 210, 22, 130, '#3f8fc4', 6) + rect(330, 276, 175, 27, '#c48a5e', 13) + circ(355, 292, 40, SKIN) + ''.join(rect(336 + i * 17, 262, 17, 50, SKIN, 8) for i in range(4)), g(face('smile'), 661, 280, 1.25), 'crying', 'holding on', 'smiling'))
def feed(x, dim):
    b = rect(x, 110, 360, 330, '#c99a62', 16) + rect(x + 20, 130, 320, 290, '#4b4358' if dim else '#fdf3cf', 8)
    b += chick(x + 72, 405, .34, edge=Y, inside=Y) + chick(x + 218, 405, .34, edge='#c8352f', inside='#c8352f')
    for cx, n in ((105, 3 if dim else 2), (255, 1 if dim else 2)): b += ''.join(caterpillar(x + cx, 232 - i * 32, .42) for i in range(n))
    return b + big(x + 180, 480, 'little light' if dim else 'a lot of light', 30)
save('expl.6.0', feed(26, 1) + feed(414, 0) + big(206, 90, 'yellow got more food', 29, TEAL) + big(594, 90, 'both got the same', 29, TEAL) + big(400, 550, 'mouths painted yellow and red', 27))
def tray(x, sp): return rect(x, 130, 350, 330, '#c99a62', 16) + rect(x + 18, 148, 314, 294, CLOTH, 8) + ''.join(circ(x + a, b, 29, c) for a, b, c in sp)
save('expl.7.0', tray(30, [(140, 295, Y), (210, 295, Y), (62, 195, K), (288, 395, K), (62, 395, B), (288, 195, B), (175, 190, O), (175, 400, O)]) + tray(420, [(70, 205, Y), (240, 320, Y), (165, 195, K), (70, 385, K), (285, 210, B), (150, 295, B), (290, 395, O), (180, 390, O)]) + big(205, 90, 'not fair', 32) + big(595, 90, 'fair', 32, TEAL) + big(205, 510, 'yellow always in the middle', 26) + big(595, 510, 'colours mixed up', 26))
def days(y, n, c): return ''.join(rect(40 + i * 34.5, y, 30, 48, c, 5) for i in range(n))
save('expl.8.0', el(90, 130, 38, 50, '#f3dcc0') + big(160, 145, "hen's egg: 21 days", 31, a='start') + days(200, 21, O) + el(90, 380, 21, 28, '#e6e4dc') + ''.join(dot(90 + a, 380 + b, 3, '#7a6a58') for a, b in ((-8, -10), (6, -4), (-4, 8), (9, 12), (2, -18))) + big(160, 395, "sparrow's egg: about 12 days", 31, a='start') + days(425, 12, TEAL) + big(400, 545, 'one box = one day in the egg', 27))
gk = path('M-20,10 Q60,-30 130,-10 Q170,0 190,-20', w=54, col=INK) + path('M-20,10 Q60,-30 130,-10 Q170,0 190,-20', w=46, col='#cbb48c') + ''.join(line(p, 20) + line(p, 12, 'stroke="#cbb48c"') + ''.join(dot(p[-1][0] + a, p[-1][1] + b, 6, '#a98f63') for a, b in ((-9, 2), (0, 7), (9, 2))) for p in ([(120, -30), (112, -62), (140, -76)], [(116, 10), (120, 40), (148, 48)])) + el(210, -24, 46, 31, '#cbb48c', -12) + circ(216, -36, 9, '#ffffff') + dot(218, -36, 4) + path('M218,-12 q16,0 24,-10', w=3)
save('expl.9.0', bg('#efe3c8') + path('M40,420 Q200,330 420,400 T780,380 L780,470 Q560,500 400,480 T40,490 Z', '#5d5348') + circ(230, 400, 62, '#fffdf7') + g(gk, 285, 385, 1.25) + path('M262,345 l16,18 l-14,16 l18,16 l-14,18 l12,20', w=5) + circ(120, 420, 50, '#fffdf7') + path('M92,385 l16,14 l14,-16 l14,18 l14,-12', w=5) + big(120, 530, 'empty egg', 28) + big(590, 262, 'baby gecko', 30) + path('M650,210 l14,-8 M650,222 l14,6', w=3) + el(636, 216, 15, 8, INK) + el(630, 204, 14, 7, '#dff0f8', -25) + big(636, 180, 'a fly', 26))
bush = ''.join(circ(x, y, 62, '#6fa85a') for x, y in ((60, 400), (130, 360), (30, 330), (150, 430), (90, 440)))
save('expl.10.0', bg(SKY) + rect(-5, 450, 810, 160, '#c9a877', 0) + bush + g(sparrow(young=True, gape=True), 310, 490, 1.35) + flip(sparrow(male=True, food='worm', fly=True), 610, 330, 1.35) + big(310, 550, 'young sparrow', 29) + big(640, 400, 'her father', 29))
# ---- experiment steps ----
def thinker(x, y, s=1): return g(person(330, '#e8745a', hair='long', head=.15), x, y, s)
save('setup.e1.1', thinker(150, 540) + big(290, 210, '?', 90, TEAL) + ''.join(circ(x, 350, 50, c) + big(x, 445, t, 27) for x, c, t in ((310, Y, 'yellow'), (440, O, 'orange'), (570, B, 'brown'), (700, K, 'black'))))
save('setup.e1.2', box() + big(400, 120, 'dark cloth in a box, mouths mixed up', 29))
def bowl(x, y): return path(f'M{x-70},{y} Q{x-60},{y+62} {x},{y+62} Q{x+60},{y+62} {x+70},{y} Z', '#c9d0d8') + ''.join(chana(x + a, y - b) for a, b in ((-46, 2), (-22, 6), (4, 3), (30, 6), (50, 2), (-10, 18), (16, 18)))
small = [(x - 70, y + 20, c) for x, y, c in SPOT]
save('setup.e1.3', box(small, .5, 70, 190) + bowl(700, 450) + g(hand(), 385, 290) + rect(560, 30, 210, 60, '#fff6e0', 14) + big(665, 71, '10 seconds', 32) + rect(30, 30, 200, 60, '#fff6e0', 14) + big(130, 71, 'dim light', 32))
lamp = rect(655, 30, 12, 60, INK, 2) + path('M610,140 Q615,88 661,88 Q707,88 712,140 Z', '#e8745a') + el(661, 145, 32, 15, Y) + ''.join(line(p, 4) for p in ([(600, 165), (570, 185)], [(661, 175), (661, 205)], [(722, 165), (748, 185)]))
save('setup.e1.4', box([(x - 70, y + 20, c) for x, y, c in [(230, 250, O), (385, 235, B), (545, 255, K), (300, 345, Y), (455, 335, K), (590, 375, B), (215, 435, Y), (430, 445, O)]], 0, 70, 190) + bowl(700, 450) + g(hand(), 385, 285) + lamp + rect(30, 30, 230, 60, '#ffffff', 14) + big(145, 71, 'lights on', 32))
save('setup.e1.5', ''.join(''.join(dashed([(x - 30, 380 - i * 54), (x + 30, 380 - i * 54), (x + 30, 430 - i * 54), (x - 30, 430 - i * 54), (x - 30, 380 - i * 54)], '#8c869c') for i in range(6)) + circ(x, 486, 42, c) + big(x, 562, t, 27) for x, c, t in ((130, Y, 'yellow'), (310, O, 'orange'), (490, B, 'brown'), (670, K, 'black'))) + big(400, 64, 'one chana in each box, from the bottom up', 29))
# ---- activities, games, project, challenge ----
def card(x, y, pic='', t='', w=120, h=150, f='#fffdf5', rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h / 2, w, h, f, 10) + pic + (big(0, h / 2 - 14, t, 23) if t else '') + '</g>'
WOOD = '#e2bd88'
save('setup.a1.2', bg(WOOD) + line([(40, 230), (760, 230)], 9) + ''.join(rect(x - 61, 150, 122, 50, '#fffdf5', 8) + big(x, 183, t, 23) for x, t in ((70, 'just born'), (202, 'one hour'), (334, 'one day'), (466, 'one month'), (598, 'one year'), (730, 'two years'))) + card(330, 400, big(0, 10, 'baby', 30), '', 150, 120, rot=-6) + card(560, 320, '', '', 150, 120, '#f0d9b4') + path('M410,385 Q450,330 478,330', w=6) + poly([(474, 318), (498, 328), (476, 342)], INK) + big(400, 540, 'Is this card in the right place?', 30))
save('setup.a1.3', rect(0, 440, 400, 160, GREEN, 0) + line([(400, 60), (400, 540)], 4) + g(cow(), 150, 470, 1.15) + g(cow('#d9a06a', True), 315, 480, .5) + g(baby(), 510, 480, .85) + g(person(300, '#b0568f', hair='long', head=.13), 695, 500) + big(200, 545, 'calf', 30) + big(590, 550, 'human baby', 30))
plant = poly([(-50, -80), (50, -80), (36, 0), (-36, 0)], '#c9603c') + line([(0, -80), (0, -190)], 7) + el(-34, -150, 36, 17, '#6fa85a', 25) + el(34, -175, 36, 17, '#6fa85a', -25) + el(0, -205, 17, 32, '#6fa85a')
save('setup.a2.2', line([(20, 500), (780, 500)], 5) + g(person(300, '#e8745a', head=.15), 160, 498) + path('M205,350 l44,22 l-8,34 l-44,-22 Z', '#7cc3ee') + el(340, 482, 66, 18, '#c9d0d8') + el(340, 477, 48, 9, '#7cc3ee') + flip(dog(), 490, 498, 1.15) + g(plant, 680, 498, 1.1) + big(160, 560, 'you', 29) + big(470, 560, 'a pet', 29) + big(680, 560, 'a plant', 29))
def tally(x, y, n, s=1, c=INK):
    b = ''
    for i in range(n):
        q, r = divmod(i, 5); X = x + q * 130 * s
        b += line([(X - 12 * s, y + 52 * s), (X + 90 * s, y + 8 * s)], 7, f'stroke="{c}"') if r == 4 else line([(X + r * 26 * s, y), (X + r * 26 * s, y + 60 * s)], 7, f'stroke="{c}"')
    return b
save('setup.a3.2', panel(110, 90, 580, 400) + tally(210, 190, 7, 1.7) + big(276, 360, '5', 50, TEAL) + big(454, 360, '2', 50, TEAL) + big(400, 440, 'count the bundle, then the rest', 29))
mouse = el(0, -20, 30, 19, '#a9a3a8') + circ(28, -28, 15, '#a9a3a8') + circ(22, -44, 9, '#e8b9bd') + dot(33, -30, 3) + line([(-28, -14), (-54, -8), (-62, -24)], 4)
eleph = ''.join(rect(x, -60, 24, 60, '#8f959e', 5) for x in (-70, -40, 20, 48)) + rect(-82, -140, 164, 92, '#8f959e', 40) + circ(92, -124, 42, '#8f959e') + path('M118,-118 Q150,-90 136,-30', w=22, col=INK) + path('M118,-118 Q150,-90 136,-30', w=15, col='#8f959e') + el(74, -122, 27, 36, '#a7adb6') + dot(108, -134, 4)
pics = [(mouse, .9, 'mouse', 'about', '2 months'), (dog(), .55, 'dog', '1 to 2', 'years'), (cow(), .5, 'cow', '2 to 3', 'years'), (eleph, .46, 'elephant', 'about', '15 years'), (person(150, head=.16), .8, 'human', 'about', '18 years')]
save('setup.a4.1', bg(WOOD) + ''.join(rect(14 + i * 156, 130, 148, 190, '#fffdf5', 10) + g(p, 82 + i * 156 if t != 'human' else 88 + i * 156, 262, s) + big(88 + i * 156, 302, t, 26) + big(88 + i * 156, 372, a, 27) + big(88 + i * 156, 406, b, 27) for i, (p, s, t, a, b) in enumerate(pics)) + line([(60, 470), (720, 470)], 6) + poly([(716, 458), (742, 470), (716, 482)], INK) + big(110, 515, 'fastest', 29) + big(690, 515, 'slowest', 29))
save('setup.a4.2', ''.join(rect(52 + (i % 6) * 118, 110 + (i // 6) * 118, 106, 106, TEAL if i < 7 else '#ffffff', 10) + big(105 + (i % 6) * 118, 176 + (i // 6) * 118, str(i + 1), 36, '#ffffff' if i < 7 else INK) for i in range(18)) + big(400, 70, 'one box = one year', 30) + big(400, 530, 'coloured: a child who is 7', 29))
def pile(x, n, f='#cdb9ee'): return ''.join(rect(x - 75, 380 - i * 13, 150, 100, f, 10) for i in range(n))
save('setup.g1.2', bg(WOOD) + pile(230, 6, '#fffdf5') + pile(570, 6, '#fffdf5') + big(230, 270, '?', 80, '#ffffff') + big(570, 270, '?', 80, '#ffffff') + big(230, 540, 'player 1', 30) + big(570, 540, 'player 2', 30))
save('setup.g2.1', bg(WOOD) + card(230, 290, g(cow('#d9a06a', True), -10, 60, .85), 'calf', 290, 320, rot=-4) + card(570, 290, g(cow(hy=-70), -38, 62, .85) + flip(cow('#d9a06a', True), 88, 62, .44), 'mother cow', 290, 320, rot=4) + big(400, 530, 'a baby, and who cares for that baby', 29))
def pair(x, y): return rect(x - 48, y - 60, 84, 112, '#cdb9ee', 9) + rect(x - 30, y - 44, 84, 112, '#fffdf5', 9)
save('setup.g2.2', bg(WOOD) + ''.join(pair(x, y) for x in (130, 260) for y in (220, 370)) + ''.join(pair(x, y) for x in (530, 660) for y in (220, 370)) + line([(400, 120), (400, 480)], 4) + big(200, 110, 'player 1', 30) + big(600, 110, 'player 2', 30) + big(400, 550, 'two cards = one pair', 30))
save('setup.p1.2', panel(50, 50, 700, 500) + line([(400, 60), (400, 540)]) + big(225, 105, 'Someone cared', 28) + big(225, 139, 'for me', 28) + big(575, 105, 'I cared', 28) + big(575, 139, 'for someone', 28) + tally(100, 200, 10, 1, '#2f6fb0') + tally(100, 300, 4, 1, '#2f6fb0') + tally(450, 200, 7, 1, '#d9622b') + big(160, 480, 'total', 30) + rect(220, 438, 110, 64, '#ffffff') + big(510, 480, 'total', 30) + rect(570, 438, 110, 64, '#ffffff'))
save('setup.c1.0', circ(230, 290, 110, Y) + f'<circle cx="570" cy="290" r="110" fill="#ffffff" stroke="{INK}" stroke-width="4" stroke-dasharray="14 12"/>' + big(570, 330, '?', 120, TEAL) + big(230, 460, 'plain yellow', 31) + big(570, 460, 'your own design', 31))
cray = lambda x, c: rect(x, 330, 30, 120, c, 5) + poly([(x + 3, 330), (x + 27, 330), (x + 15, 300)], c)
save('setup.c1.1', circ(200, 190, 85, '#ffffff') + big(200, 320, 'paper circle', 27) + circ(430, 190, 85, '#d93a35') + circ(430, 190, 66, '#e8635c') + big(430, 320, 'bottle cap', 27) + poly([(560, 120), (740, 110), (750, 250), (640, 262), (565, 250)], '#c9d0d8') + thin([(600, 130), (640, 200), (610, 245)]) + thin([(700, 125), (680, 190), (725, 240)]) + big(655, 320, 'silver foil', 27)
     + g(''.join(cray(x, c) for x, c in ((130, Y), (172, '#ffffff'), (214, '#e0493f'), (256, '#3f8fc4'))), 0, 60) + big(208, 555, 'crayons', 27) + rect(540, 400, 90, 110, '#fffdf5', 10) + rect(560, 372, 50, 28, O, 5) + big(585, 555, 'glue', 27))
save('setup.c1.2', box([(300, 400, Y)], 0, 130, 220, 540, 320) + f'<circle cx="500" cy="400" r="34" fill="#9a93a8" stroke="#ffffff" stroke-width="4" stroke-dasharray="9 8"/>' + '<rect width="800" height="600" fill="#15132a" opacity=".45"/>' + big(500, 413, '?', 40, '#ffffff') + g(hand(False), 400, 300) + big(300, 478, 'plain yellow', 27, '#ffffff') + big(500, 478, 'yours', 27, '#ffffff') + rect(30, 30, 200, 60, '#fff6e0', 14) + big(130, 71, 'dim light', 32))
# ---- story ----
clock = circ(0, 0, 105, '#ffffff') + path('M0,0 L0,-92 A92,92 0 0 1 0,92 Z', '#bfe3dc') + ''.join(line([(round(88 * math.sin(a * math.pi / 6)), round(-88 * math.cos(a * math.pi / 6))), (round(98 * math.sin(a * math.pi / 6)), round(-98 * math.cos(a * math.pi / 6)))], 4) for a in range(12)) + line([(0, 0), (0, 78)], 7) + line([(0, 0), (46, -24)], 9) + dot(0, 0, 8)
save('story.2', bg('#e9d3b4') + panel(50, 90, 430, 420) + ''.join(line([(70, y), (460, y)], 2, 'stroke="#b9cde0"') for y in range(190, 500, 60)) + big(265, 150, 'parents bring food', 30) + tally(130, 250, 8, 1.5) + g(rect(-9, -90, 18, 110, O, 3) + poly([(-9, 20), (9, 20), (0, 46)], '#f3dcc0'), 420, 400, 1, 30) + g(clock, 635, 260) + big(635, 420, 'half an hour', 31))
save('story.4', bg('#f6e3c3') + rect(-5, 430, 810, 26, '#7a5230', 0) + ''.join(rect(x, 456, 22, 150, '#7a5230', 0) for x in (60, 260, 460, 660)) + g(sparrow(young=True, gape=True), 185, 430, 1.4) + flip(sparrow(male=True, food='moth'), 640, 430, 1.5))
# ---- worksheets ----
ch = g(nestling(), 330, 500)
num = lambda x, y, n: circ(x, y, 27, '#ffffff') + big(x, y + 11, n, 30)
save('ws.ws-core.7', ch + line([(590, 200), (712, 200)], 3) + num(738, 200, '1') + line([(628, 96), (712, 70)], 3) + num(738, 62, '2') + line([(490, 196), (400, 110)], 3) + num(380, 90, '3') + line([(245, 292), (160, 215)], 3) + num(140, 195, '4'))
def q(x, y, n, b): return panel(x, y, 370, 275) + b + num(x + 40, y + 40, n)
save('ws.ws-challenge.7', q(20, 15, '1', g(hen(kids=3), 205, 265, .95)) + q(410, 15, '2', g(hen(), 560, 262, .9) + path('M570,266 l-22,12 M588,268 l-24,12', w=4) + g(hchick(True), 700, 264) + ''.join(dot(x, 268, 4, '#a8702a') for x in (752, 742, 760)))
     + q(20, 305, '3', g(hen(mouth=True), 165, 556, .8) + g(kite(), 300, 370, .9) + flip(hchick(), 330, 556, .9)) + q(410, 305, '4', g(hchick(), 455, 556, .75) + g(hen(), 560, 556, .7) + flip(cat(3, '#8f8a90'), 712, 556, .55)))
# ---- spot it ----
save('spot.0', bg('#e9d3b4') + rect(60, 150, 290, 210, '#b9c0c6', 10) + rect(90, 190, 230, 70, '#dfe5e9') + big(205, 236, 'meter', 32) + el(205, 110, 120, 34, '#2b2430') + flip(sparrow(fly=True), 560, 260, 1.3) + line([(425, 158), (370, 128)], 4, 'stroke="#a88a35"') + line([(425, 158), (376, 176)], 4, 'stroke="#a88a35"') + line([(425, 158), (364, 152)], 4, 'stroke="#a88a35"') + rect(-5, 520, 810, 90, '#c9a877', 0))
save('spot.1', bg('#f3e2bf') + rect(-5, 440, 810, 170, '#c9a06a', 0) + g(hen(kids=3), 390, 490, 1.9) + g(hchick(True), 640, 510, 1.3))
save('setup.p1.1', bg('#f4dcc0') + rect(-10, 480, 820, 130, '#c9b797', 0) + rect(40, 40, 420, 250, '#fffdf5', 8) + line([(250, 40), (250, 290)], 4) + line([(40, 100), (460, 100)], 4) + big(145, 80, 'cared for me', 27) + big(355, 80, 'I cared', 27)
     + ''.join(line([(x, 125), (x, 175)], 6, 'stroke="#2f6fc4"') for x in (70, 90, 110)) + line([(280, 125), (280, 175)], 6, 'stroke="#e07a1f"')
     + g(rect(-26, 130, 22, 92, '#4d4660', 8) + rect(4, 130, 22, 92, '#4d4660', 8) + path('M-26,62 L-52,112', 'none', w=22) + path('M26,62 L104,64', 'none', w=22) + line([(-26, 62), (-52, 112)], 15, f'stroke="{SKIN}"') + line([(26, 62), (104, 64)], 15, f'stroke="{SKIN}"') + rect(-32, 42, 64, 98, O, 18) + circ(0, 0, 40, SKIN) + path('M-40,-4 Q-38,-46 0,-44 Q38,-46 40,-4 Q20,-26 0,-24 Q-20,-26 -40,-4Z', K) + dot(-13, 2, 4) + dot(13, 2, 4) + path('M-10,17 Q0,25 10,17', 'none', w=3), 330, 335) + g(path('M-30,-28 L30,-28 L24,30 L-24,30 Z', '#3fb0a6') + path('M-34,-10 q-26,8 -2,30', 'none', w=7), 452, 395, 1, 68) + '<path d="M484,412 Q530,418 550,458" fill="none" stroke="#4a9fd8" stroke-width="8" stroke-linecap="round"/>'
     + line([(580, 462), (580, 330)], 9, 'stroke="#4f9a3a"') + el(545, 365, 40, 18, GREEN, 28) + el(617, 345, 40, 18, GREEN, -28) + el(580, 315, 18, 34, GREEN) + path('M500,462 L660,462 L638,565 L522,565 Z', '#d9533a') + el(580, 462, 80, 15, '#5b3a22') + big(165, 550, 'a mark each time', 27))

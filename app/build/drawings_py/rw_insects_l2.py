"""Drawings for Insects L2. python3 app/build/drawings_py/rw_insects_l2.py <out dir> writes <key>.svg files."""
import math, os, sys
out = sys.argv[1]; sys.argv = ['x', '/tmp/rw_ins_l2_unused']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
RED, ORG, BROWN, SOIL, TILE, WOOD, CRUMB, SKIN, GREEN = '#c8402f', '#d9622b', '#6b4a3a', '#a9794a', '#e9dcc0', '#d9a566', '#e6b45c', '#a86a42', '#5fae4a'

def save(key, body): open(os.path.join(out, key + '.svg'), 'w').write(wrap(body))
def at(x1, y1, x2, y2, col=RED, w=6):  # an arrow
    a = math.atan2(y2 - y1, x2 - x1); h = 16 + w
    p = [(x2, y2)] + [(x2 - h * math.cos(a + t), y2 - h * math.sin(a + t)) for t in (.45, -.45)]
    return f'<line x1="{x1}" y1="{y1}" x2="{x2 - 10 * math.cos(a):.0f}" y2="{y2 - 10 * math.sin(a):.0f}" stroke="{col}" stroke-width="{w}"/>' + '<polygon points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in p) + f'" fill="{col}"/>'
def lead(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3"/>' + dot(x2, y2, 6)
def ant(h=BROWN, t=BROWN, a=BROWN):  # from above, facing left; feet at (-95, -25, 45; +-95)
    b = ''
    for sg in (-1, 1):
        for x, kx, tx in ((-34, -58, -95), (-18, -22, -25), (-2, 28, 45)): b += line([(x, sg * 10), (kx, sg * 52), (tx, sg * 95)], 6)
        b += line([(-108, sg * 12), (-138, sg * 38), (-178, sg * 26)], 5)
    return b + el(88, 0, 62, 40, a) + el(38, 0, 14, 11, t) + el(-18, 0, 40, 22, t) + el(-90, 0, 33, 28, h) + dot(-98, -13, 4) + dot(-98, 13, 4)
LEGS = ((-95, 95), (-25, 95), (45, 95))
def spider(f='#7a6a5a', b2='#8f7d68'):  # from above, facing left; feet at SP
    b = ''
    for sg in (-1, 1):
        for (x, kx, tx) in SP: b += line([(x, sg * 14), (kx, sg * 66), (tx, sg * 100)], 6)
    return b + el(52, 0, 60, 50, b2) + el(-32, 0, 38, 32, f) + ''.join(dot(-60 + dx, y, 4) for dx, y in ((0, -7), (0, 7), (8, -17), (8, 17)))
SP = ((-50, -88, -128), (-38, -52, -68), (-24, -8, -8), (-10, 34, 56))
def bee(stripes=True):  # from above, facing left
    b = ''
    for sg in (-1, 1):
        for x, kx, tx in ((-42, -62, -92), (-28, -26, -30), (-10, 20, 34)): b += line([(x, sg * 20), (kx, sg * 62), (tx, sg * 96)], 6)
        b += line([(-106, sg * 10), (-130, sg * 34), (-160, sg * 26)], 5)
    b += el(90, 0, 68, 42, '#f2c14e') + ''.join(el(x, 0, 7, h, '#4a3526') for x, h in ((62, 36), (92, 40), (122, 34))) + el(-22, 0, 44, 36, '#d99a3a') + el(-90, 0, 27, 32, '#4a3526')
    for sg in (-1, 1): b += f'<g opacity=".8">{el(50, sg * 74, 78, 22, "#dff0f7", sg * 38)}{el(62, sg * 46, 50, 15, "#dff0f7", sg * 22)}</g>'
    return b
def side_ant(f='#3a3038'):  # walking left, seen from the side, feet on y=90
    b = ''.join(line([(x, 12), (kx, -18), (tx, 90)], 7) for x, kx, tx in ((-34, -74, -98), (-16, -34, -46), (4, 24, 16), (12, 66, 88), (-26, -52, -72), (-4, 2, -14)))
    b += el(84, -2, 62, 38, f, -12) + el(-10, 2, 42, 20, f) + el(-82, -22, 34, 29, f, -15) + circ(-92, -30, 6, '#fff') + line([(-96, -48), (-122, -84), (-160, -80)], 5) + line([(-84, -50), (-92, -96), (-124, -112)], 5)
    return b + line([(-108, -10), (-132, -6)], 7) + line([(-104, -2), (-126, 14)], 7)
def crumb(x, y, r, f=CRUMB):
    p = [(x + r * m * math.cos(k * math.pi / 4.5), y + r * m * math.sin(k * math.pi / 4.5)) for k, m in enumerate((1, .88, 1.02, .9, 1, .86, 1.03, .92, .96))]
    return poly([(round(a), round(b)) for a, b in p], f) + (''.join(dot(x + dx * r, y + dy * r, max(2, r * .07), '#b5812f') for dx, dy in ((-.3, -.2), (.3, .1), (0, .45), (.1, -.5))) if r > 12 else '')
def kid(x, y, s=1, shirt='#4aa3df', pants='#4d4660', arms=((-50, 90), (50, 90)), bun=False, face=True):  # standing; head centre at (0,0), feet at 232
    b = rect(-26, 130, 22, 100, pants, 8) + rect(4, 130, 22, 100, pants, 8)
    for (ax, ay), sg in zip(arms, (-1, 1)): b += f'<polyline points="{sg * 26},60 {ax},{ay}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><polyline points="{sg * 26},60 {ax},{ay}" fill="none" stroke="{SKIN}" stroke-width="15" stroke-linecap="round"/>'
    b += rect(-32, 42, 64, 98, shirt, 18) + (circ(0, -48, 16, '#2b2230') if bun else '') + circ(0, 0, 40, SKIN)
    b += path('M-40,-4 Q-38,-46 0,-44 Q38,-46 40,-4 Q20,-26 0,-24 Q-20,-26 -40,-4Z', '#2b2230')
    if face: b += dot(-13, 2, 4) + dot(13, 2, 4) + path('M-10,17 Q0,25 10,17', 'none', 3)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def sit(x, y, s=1, shirt='#e8743b', arm=(70, 80)):  # sitting on the floor, seen from the side, looking right
    b = f'<polyline points="0,150 70,120 90,170" fill="none" stroke="{INK}" stroke-width="32" stroke-linejoin="round" stroke-linecap="round"/><polyline points="0,150 70,120 90,170" fill="none" stroke="#4d4660" stroke-width="25" stroke-linejoin="round" stroke-linecap="round"/>'
    b += rect(-32, 42, 64, 120, shirt, 22) + f'<polyline points="6,70 {arm[0]},{arm[1]}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><polyline points="6,70 {arm[0]},{arm[1]}" fill="none" stroke="{SKIN}" stroke-width="15" stroke-linecap="round"/>'
    b += circ(0, 0, 40, SKIN) + path('M34,-22 Q20,-46 -4,-44 Q-44,-40 -40,10 Q-36,30 -22,32 Q-26,0 -4,-16 Q14,-24 34,-22Z', '#2b2230') + dot(20, 0, 4) + path('M14,18 Q22,22 28,16', 'none', 3)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def q(x, y, size=54): return big(x, y, '?', size, RED)
def timer(x, y, n, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + rect(-60, -100, 120, 200, '#2b2f45', 18) + rect(-48, -78, 96, 150, '#dff0f7', 6) + big(0, 10, n, 52) + big(0, 48, 'min', 26) + '</g>'
def flower(x, y, s=1, f='#f08cb8'):
    return g(''.join(el(0, -30, 17, 28, f).replace('<ellipse', f'<ellipse').replace('transform="rotate(0 0 -30)"', f'transform="rotate({k * 72})"') for k in range(5)) + circ(0, 0, 11, '#f6d24a'), x, y, s)
def butterfly(x, y, s=1, fold=INK):  # side view on a flower, facing left, feet at y=100
    b = path('M10,10 Q40,-190 190,-170 Q220,-90 60,16Z', '#f0872e') + path('M20,16 Q120,-50 190,0 Q180,90 50,40Z', '#f0872e')
    b += path('M52,-106 Q110,-196 190,-170 Q206,-130 176,-92 Q150,-150 52,-106Z', INK) + ''.join(circ(a, c, 6, '#fff') for a, c in ((104, -140), (132, -150), (160, -146), (178, -124)))
    b += path('M190,0 Q186,64 120,56 Q176,40 172,-6Z', INK) + ''.join(dot(a, c, 4, '#fff') for a, c in ((180, 18), (172, 38), (154, 51)))
    for a, c, e in ((0, -14, -34), (14, 6, -8), (26, 48, 26), (36, 76, 58)): b += line([(a, 24), (c, 56), (e, 100)], 6)
    b += el(70, 34, 62, 12, '#3a3038', 14) + el(8, 14, 34, 18, '#3a3038', 12) + circ(-32, -2, 20, '#3a3038') + circ(-38, -6, 6, '#fff')
    b += line([(-14, 20), (-32, 34), (-16, 42)], 5, f'stroke="{fold}"') + line([(-8, 26), (-24, 44), (-6, 48)], 5, f'stroke="{fold}"')
    b += line([(-38, -20), (-72, -70)], 4) + circ(-72, -70, 5, INK) + line([(-28, -22), (-46, -84)], 4) + circ(-46, -84, 5, INK)
    b += path('M-50,4 Q-78,30 -72,74 Q-70,92 -62,104', 'none', 4)
    return g(b, x, y, s)
def worm(x, y, parts):  # parts: (width, half height) from the back end to the front
    b = ''; X = x
    for w, h, n in parts:
        for k in range(n): b += el(X + w / 2, y, w / 2 + 2, h, '#d98a86'); X += w
    return b
def page(x, y, w, h): return rect(x, y, w, h, '#fffdf5', 6)
def paper(x, y, w, h): return rect(x, y, w, h, '#ffffff', 3)
def floor(y=430): return rect(-10, y, 820, 640 - y, TILE, 0)

# ---- opening and cards
save('hook', rect(-10, -10, 820, 420, '#f6e7c8', 0) + rect(-10, 380, 820, 30, '#c9a06a', 0) + floor(410) + g(side_ant(), 470, 380, 1.5) + crumb(214, 326, 74) + big(125, 232, 'crumb', 32) + big(400, 110, 'The crumb is bigger than her head', 32))
n6 = ''.join(circ(400 + x * 1.9, 305 + sg * (95 * 1.9 + 30), 24, '#fff') + big(400 + x * 1.9, 315 + sg * (95 * 1.9 + 30), str(k + (1 if sg < 0 else 4)), 30) for sg in (-1, 1) for k, (x, _) in enumerate(LEGS))
save('expl.0', g(ant(), 400, 305, 1.9) + n6 + big(400, 50, '3 legs on this side', 32) + big(400, 585, '3 legs on that side', 32))
save('expl.0.0', rect(-10, 530, 820, 110, '#dfeec8', 0) + line([(330, 600), (330, 455)], 9, 'stroke="#3b7a2c"') + el(330, 448, 130, 26, '#f08cb8') + el(330, 440, 40, 12, '#f6d24a') + butterfly(340, 290, 1.5, RED) + big(630, 470, '4 legs on', 30) + big(630, 505, 'the flower', 30) + at(550, 462, 440, 425, INK, 4) + big(120, 290, '2 small legs,', 30, RED) + big(120, 325, 'folded up', 30, RED) + at(215, 310, 288, 334, RED, 4) + big(140, 150, '2 antennae', 30) + at(212, 158, 244, 176, INK, 4) + big(110, 420, 'tongue', 30) + at(162, 410, 224, 400, INK, 4))
CH, CT, CA = '#e88a5a', '#6fb3a8', '#b79ad6'
save('expl.1', g(ant(CH, CT, CA), 410, 300, 1.9) + big(110, 130, 'head', 34, ORG) + at(130, 145, 212, 246, ORG, 4) + big(390, 70, 'thorax', 34, TEAL) + at(385, 84, 378, 256, TEAL, 4) + big(620, 170, 'abdomen', 34, '#7a52a8') + at(615, 184, 590, 222, '#7a52a8', 4) + big(96, 480, '2 antennae', 32) + at(92, 448, 96, 362, INK, 4) + big(480, 570, 'All 6 legs are joined to the thorax', 30, TEAL))
cat = ''.join(line([(x, 292), (x - 12, 340)], 7) for x in (196, 226, 256)) + ''.join(rect(x, 290, 34, 50, '#8cc86a', 12) for x in (366, 416, 466, 516, 640)) + ''.join(circ(x, 265, 48, '#7bbf4e' if k % 2 else '#94cf68') for k, x in enumerate(range(660, 190, -44))) + circ(160, 262, 42, '#e8743b') + dot(146, 254, 6)
save('expl.2', path('M40,344 Q400,330 770,344 Q600,440 380,430 Q160,420 40,344Z', '#4f9a3e') + cat + big(220, 130, '6 real legs, 3 on each side', 30, RED) + at(215, 145, 222, 212, RED, 4) + big(505, 500, 'soft stumps, holding on to the leaf', 30) + at(490, 470, 450, 350, INK, 4) + at(600, 470, 650, 350, INK, 4) + big(110, 480, 'the leaf', 30))
def numbered(body, feet, cx, cy, s, off): return g(body, cx, cy, s) + ''.join(big(cx + x * s, cy + sg * off + 10, str(k + (1 if sg < 0 else len(feet) + 1)), 30, RED) for sg in (-1, 1) for k, x in enumerate(feet))
save('expl.3', big(205, 60, 'ant', 38) + big(600, 60, 'spider', 38) + numbered(ant(), [x for x, _ in LEGS], 225, 270, 1.15, 138) + numbered(spider(), [p[2] for p in SP], 600, 270, 1.2, 148) + big(205, 490, '6 legs', 32, RED) + big(205, 530, '3 body parts', 32) + big(205, 570, '2 antennae', 32) + big(600, 490, '8 legs', 32, RED) + big(600, 530, '2 body parts', 32) + big(600, 570, 'no antennae', 32))
thin_, fat = (22, 15), (11, 32)
save('expl.4.0', rect(-10, 555, 820, 60, SOIL, 0) + dashed([(150, 90), (150, 545)]) + big(150, 62, 'start', 28)
  + ''.join(big(60, y + 12, str(n), 44, RED) for n, y in ((1, 160), (2, 310), (3, 460)))
  + worm(150, 160, [(14, 26, 12), (24, 15, 9)]) + at(545, 160, 620, 160) + big(400, 110, 'front end gets long and thin', 28)
  + worm(292, 310, [(12, 32, 19)]) + at(200, 310, 276, 310) + big(480, 256, 'body gets short and fat', 28)
  + worm(292, 460, [(14, 26, 12), (24, 15, 9)]) + at(690, 460, 765, 460) + big(520, 410, 'front end gets long again', 28) + big(560, 530, 'the worm moves this way', 28, RED))
sack = lambda x, y, s=1, t='rice': g(path('M-80,-90 Q-60,-120 0,-112 Q60,-120 80,-90 Q108,20 90,110 L-90,110 Q-108,20 -80,-90Z', '#e8d3a2') + line([(-60, -84), (60, -84)], 5) + big(0, 10, t, 34), x, y, s)
save('expl.6.0', floor(440) + f'<line x1="400" y1="40" x2="400" y2="545" stroke="{INK}" stroke-width="3"/>' + g(side_ant(), 235, 372, .9) + crumb(78, 345, 52) + big(200, 100, 'Her crumb is heavier', 30) + big(200, 136, 'than she is', 30) + kid(490, 240, 1, '#e8743b', arms=((34, 104), (62, 92)), bun=True) + sack(650, 362, 1) + big(600, 100, 'This sack weighs as', 30) + big(600, 136, 'much as the girl', 30) + big(400, 590, 'The ant is drawn much bigger than she really is', 26))
def cube(x, y, a, f='#9fd0e8', f2='#c6e6f4', f3='#6fb0cf'):
    k = a * .42; return poly([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], f) + poly([(x, y), (x + k, y - k), (x + a + k, y - k), (x + a, y)], f2) + poly([(x + a, y), (x + a + k, y - k), (x + a + k, y + a - k), (x + a, y + a)], f3)
def layer(x, y, a): k = a * .42; return cube(x + k, y - k, a) + cube(x + a + k, y - k, a) + cube(x, y, a) + cube(x + a, y, a)
save('expl.7', floor(470) + g(side_ant(BROWN), 160, 424, .5) + big(160, 560, 'weighs 1', 36) + g(side_ant(BROWN), 540, 379, 1) + big(540, 560, 'weighs about 8', 36, RED) + big(400, 70, 'Twice as long, twice as wide, twice as tall', 32) + at(270, 400, 340, 400, INK, 5))
save('expl.7.0', cube(80, 330, 100) + big(145, 490, '1 cube', 34) + layer(430, 190, 100) + layer(430, 400, 100) + big(315, 220, 'top', 32) + big(315, 255, '4 cubes', 32) + big(315, 430, 'bottom', 32) + big(315, 465, '4 cubes', 32) + big(530, 575, '4 and 4 make 8 cubes', 34, RED) + big(400, 60, 'Twice as long, wide and tall', 34))
save('expl.8', floor(470) + big(400, 70, 'As big as a dog, could she carry hers?', 34) + g(side_ant(BROWN), 130, 442, .3) + crumb(76, 434, 17) + at(210, 400, 290, 360, INK, 5) + g(side_ant(BROWN), 560, 348, 1.35) + q(240, 210, 90))
def muscle(x, y, a, n):
    L = 150 * (1 if n == 1 else 1.15); b = ''
    for i in range(n):
        for j in range(n): b += ''
    w = a * n
    b += poly([(x + w, y), (x + w + L, y - L * .3), (x + w + L, y + w - L * .3), (x + w, y + w)], '#c8564a') + poly([(x, y), (x + L, y - L * .3), (x + w + L, y - L * .3), (x + w, y)], '#e07a6a')
    for i in range(n):
        for j in range(n): b += rect(x + i * a, y + j * a, a, a, '#f3b0a2', 2) + ''.join(dot(x + i * a + a * (.25 + .25 * p), y + j * a + a * (.25 + .25 * r), 5, '#a03a30') for p in range(3) for r in range(3))
    return b
save('expl.8.0', big(400, 56, 'Cut across two muscles and look at the ends', 32) + muscle(70, 290, 90, 1) + big(160, 440, 'thin muscle', 32) + big(160, 478, 'strength 1', 32, TEAL) + muscle(390, 210, 90, 2) + big(530, 440, 'twice as wide, twice as tall', 30) + big(530, 478, 'strength about 4', 32, TEAL) + big(400, 560, 'The dots are the threads that pull', 30, '#a03a30'))
save('expl.8.1', rect(40, 60, 720, 110, '#efe3c6', 6) + rect(40, 170, 720, 180, '#fffdf5', 6) + rect(40, 350, 720, 180, '#fffdf5', 6) + f'<line x1="350" y1="60" x2="350" y2="530" stroke="{INK}" stroke-width="4"/><line x1="555" y1="60" x2="555" y2="530" stroke="{INK}" stroke-width="4"/>' + big(452, 126, 'strength', 34, TEAL) + big(657, 126, 'weight', 34, RED) + big(195, 126, 'ant', 34) + g(side_ant(BROWN), 195, 255, .33) + big(195, 332, 'small', 30) + g(side_ant(BROWN), 200, 420, .66) + big(195, 515, 'twice as big each way', 28) + big(452, 280, '1', 60, TEAL) + big(657, 280, '1', 60, RED) + big(452, 462, '4', 60, TEAL) + big(657, 462, '8', 60, RED))
dog = el(0, 0, 92, 42, '#c99a5b') + ''.join(rect(x, 20, 20, 92, '#c99a5b', 8) for x in (-76, -46, 36, 64)) + path('M88,-14 Q130,-40 126,-84', 'none', 14) + circ(-98, -46, 38, '#c99a5b') + el(-132, -34, 24, 16, '#e3c08a') + dot(-152, -38, 7) + dot(-104, -56, 5) + el(-76, -50, 14, 30, '#8c6232', -15)
flat = ''.join(line([(x, 20), (kx, -22), (tx, 56)], 7) for x, kx, tx in ((-34, -96, -150), (-20, -66, -108), (-4, 60, 130), (4, 92, 176))) + el(92, 20, 66, 36, BROWN) + el(-8, 30, 44, 20, BROWN) + el(-84, 30, 36, 28, BROWN) + circ(-94, 24, 6, '#fff') + line([(-104, 10), (-132, -16), (-168, 2)], 5) + line([(-92, 4), (-112, -32), (-146, -30)], 5)
save('expl.8.2', floor(430) + big(190, 70, 'a dog', 34) + big(570, 70, 'an ant as big as a dog', 34) + g(dog, 200, 400, 1.1) + g(flat, 570, 460, 1.05) + big(400, 585, 'Her legs could not hold her up', 32, RED))
trail = [(150, 470), (230, 420), (330, 430), (430, 380), (530, 330), (620, 250)]
save('expl.9.0', rect(-10, -10, 820, 620, TILE, 0) + el(110, 490, 60, 34, '#7a5230') + el(110, 490, 30, 16, INK) + big(120, 570, 'hole to the nest', 30) + crumb(690, 200, 50) + big(680, 110, 'crumb', 30) + ''.join(dot(x1 + (x2 - x1) * t / 6, y1 + (y2 - y1) * t / 6, 5, RED) for (x1, y1), (x2, y2) in zip(trail, trail[1:]) for t in range(6)) + g(ant(), 245, 420, .32, 180) + g(ant(), 400, 395, .32, 155) + g(ant(), 575, 290, .32, 140) + big(540, 480, 'smell trail', 30, RED) + at(520, 450, 494, 362, RED, 4))
def zig(x, y, L, sg=1): return '<polyline points="' + ' '.join(f'{x + k * 14},{y + (18 if k % 2 else -18)}' for k in range(int(L / 14) + 1)) + f'" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/>'
def dances(t1, t2, title):
    return big(400, 56, title, 32) + g(bee(), 130, 200, .55, 180) + zig(232, 200, 90) + big(292, 262, t1, 28, RED) + ''.join(flower(x, y, .9) for x, y in ((420, 190), (480, 215))) + big(480, 304, 'near flowers', 30) + g(bee(), 130, 430, .55, 180) + zig(232, 430, 330) + big(400, 500, t2, 30, RED) + ''.join(flower(x, y, .9) for x, y in ((680, 410), (735, 440))) + big(690, 510, 'far flowers', 30)
save('expl.9.1', dances('short waggle', 'long waggle', 'The bee shakes as she walks') )
ball = circ(0, 0, 42, '#f6c744')
bb = lambda x, y, s, r: g(el(40, 0, 74, 50, '#f2c14e', 0) + el(60, 0, 16, 48, '#3a3038') + el(-4, 0, 14, 44, '#3a3038') + el(106, 0, 14, 22, '#fff') + circ(-58, 2, 28, '#3a3038') + circ(-66, -4, 6, '#fff') + line([(-70, -20), (-98, -42)], 4) + line([(-60, -24), (-80, -54)], 4) + ''.join(line([(a, 40), (b, 62), (c, 88)], 6) for a, b, c in ((-20, -44, -62), (16, 10, 2), (50, 56, 66))) + f'<g opacity=".8">{el(50, -58, 62, 22, "#dff0f7", -22)}{el(76, -40, 42, 15, "#dff0f7", -8)}</g>', x, y, s, r)
save('expl.10', floor(400) + bb(330, 380, 1.25, 0) + circ(206, 444, 46, '#f6c744') + at(170, 360, 90, 360, INK, 5) + bb(600, 360, .7, 0) + bb(690, 480, .7, 0) + big(200, 560, 'wooden ball', 30) + big(390, 80, 'bumblebees', 34))
save('term.0', big(140, 530, 'ant', 34) + big(400, 530, 'honeybee', 34) + big(650, 530, 'butterfly', 34) + g(ant(), 140, 290, .9, 90) + g(bee(), 400, 290, .95, 90) + g('' + ''.join(el(sg * 62, -44, 62, 40, '#f0872e', sg * -28) + el(sg * 46, 34, 46, 36, '#f6a95a', sg * 28) for sg in (-1, 1)) + ''.join(line([(sg * 8, y), (sg * 44, y + d), (sg * 78, y + d * 2.3)], 6) for sg in (-1, 1) for y, d in ((-34, -28), (-20, -4), (-6, 26))) + el(0, 6, 11, 62, '#3a3038') + circ(0, -62, 14, '#3a3038') + line([(-4, -74), (-26, -112)], 4) + line([(4, -74), (26, -112)], 4) + dot(-26, -112, 6) + dot(26, -112, 6), 650, 290, 1.05) + big(400, 70, 'Each of them has 6 legs', 34))
tin = poly([(210, 470), (470, 470), (450, 610), (230, 610)], '#9aa7b8') + rect(200, 455, 280, 26, '#c3ccd8', 6)
save('story.3', rect(-10, -10, 820, 620, '#d6ecf5', 0) + tin + ''.join(line([(340, 460), (x, y)], 7, 'stroke="#3b7a2c"') for x, y in ((230, 360), (340, 380), (460, 400))) + ''.join(el(x, y, 34, 14, GREEN, r) for x, y, r in ((280, 430, 30), (400, 440, -25), (330, 425, 0))) + flower(220, 340, 1.3) + flower(465, 400, 1.2) + el(345, 372, 82, 20, '#f08cb8') + el(345, 366, 24, 8, '#f6d24a') + butterfly(365, 238, 1.3))

# ---- steps
def glass(x, y, r, inner=''): return f'<line x1="{x - r * .7}" y1="{y + r * .7}" x2="{x - r * 1.7}" y2="{y + r * 1.7}" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>' + circ(x, y, r, '#eef8fb') + inner
save('setup.e1.0', rect(-10, -10, 820, 420, '#f6e7c8', 0) + rect(-10, 395, 820, 20, '#c9a06a', 0) + floor(410) + ''.join(g(ant('#3a3038', '#3a3038', '#3a3038'), x, 470, .2) for x in (360, 450, 540, 630, 720)) + sit(130, 260, 1, '#e8743b', (100, 120)) + glass(390, 255, 104, g(ant('#3a3038', '#3a3038', '#3a3038'), 390, 255, .5)) + line([(224, 380), (275, 370)], 16, f'stroke="{SKIN}"') + big(560, 560, 'a line of ants', 32) + big(648, 200, 'look closely', 32) + big(648, 238, 'and count her legs', 32))
SZ = ((110, 9, 'sugar'), (290, 20, 'rice'), (480, 38, 'chana'), (680, 66, 'thumbnail'))
save('setup.e1.2', big(400, 80, 'Which ones will the ants take away?', 34) + ''.join(crumb(x, 350, r) + q(x, 230, 64) + big(x, 480, n, 32) for x, r, n in SZ) + big(400, 560, 'Crumbs as big as...', 30))
mix = [2, 0, 1, 3, 0, 2, 1, 0, 3, 1, 2, 0, 3, 2, 1, 0, 3, 1, 2, 3]; RR = (4, 7, 11, 17); xs = []; X0 = 96
for m in mix: xs.append((X0 + RR[m], RR[m])); X0 += 2 * RR[m] + 11.4
save('setup.e1.3', rect(-10, -10, 820, 620, TILE, 0) + ''.join(g(ant('#3a3038', '#3a3038', '#3a3038'), x, 130, .26, 180) for x in (80, 200, 320, 440, 560, 680)) + big(400, 70, 'the line of ants', 32) + ''.join(dot(x, 205 + (x % 3) * 6, 3.5, '#fff') + f'<circle cx="{x}" cy="{205 + (x % 3) * 6}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>' for x in range(300, 520, 22)) + big(640, 222, 'sugar', 28) + paper(70, 250, 660, 300) + f'<line x1="80" y1="300" x2="720" y2="300" stroke="#8a8a96" stroke-width="3"/>' + ''.join(crumb(x, 300, r) for x, r in xs) + big(400, 400, '20 crumbs on the pencil line,', 32) + big(400, 440, 'sizes mixed up', 32) + big(400, 525, 'white paper', 28))
def mat(x, y): return poly([(x, y), (x + 300, y), (x + 250, y + 70), (x - 50, y + 70)], '#fff') + ''.join(crumb(x + 10 + k * 27, y + 22, (4, 9, 6, 13, 5, 10, 4, 12, 7, 5, 9)[k]) for k in range(11))
save('setup.e1.4', floor(380) + sit(150, 230, 1.05, '#4aa3df', (60, 110)) + mat(350, 460) + ''.join(g(ant('#3a3038', '#3a3038', '#3a3038'), x, 425, .14, 180) for x in (330, 400, 470, 540, 610)) + timer(690, 200, '10') + big(440, 90, 'Watch, and don’t touch', 34) + big(440, 585, 'Start when the first ant steps on the paper', 30))
def table(x, y, heads, rows, cw, rh, w0):
    W = w0 + cw * len(heads); b = page(x, y, W, rh * (rows + 1)); 
    for r in range(1, rows + 1): b += f'<line x1="{x}" y1="{y + rh * r}" x2="{x + W}" y2="{y + rh * r}" stroke="{INK}" stroke-width="3"/>'
    for c in range(len(heads)): b += f'<line x1="{x + w0 + cw * c}" y1="{y}" x2="{x + w0 + cw * c}" y2="{y + rh * (rows + 1)}" stroke="{INK}" stroke-width="3"/>' + big(x + w0 + cw * (c + .5), y + rh * .62, heads[c], 28)
    return b
save('setup.e1.5', timer(690, 290, '20') + big(330, 62, 'How many are left?', 34) + table(40, 100, ['start', '10 min', '20 min'], 4, 135, 90, 140) + ''.join(crumb(110, 235 + k * 90, r) + big(247, 247 + k * 90, '5', 34) for k, r in enumerate((6, 13, 23, 36))))
save('setup.e1.6', page(50, 120, 320, 400) + page(430, 120, 320, 400) + big(210, 175, 'my guess', 34, TEAL) + big(590, 175, 'what happened', 34, RED) + ''.join(crumb(a, 235 + k * 75, r) + rect(a + 70, 210 + k * 75, 150, 50, '#fff', 6) for a in (115, 495) for k, r in enumerate((6, 12, 20, 30))) + big(400, 70, 'Put them side by side', 34) + big(400, 575, 'Which went, and which stayed?', 32))
def tray(x, y, w, h, body=''): return rect(x - 16, y - 16, w + 32, h + 32, '#b9c2cf', 18) + rect(x, y, w / 2, h, '#7f9fb5', 2) + rect(x + w / 2, y, w / 2, h, '#fbf4e2', 2) + body
def w3(x, y, L=110): return ''.join(f'<path d="M{x - L / 2},{y + k * 42} q{L / 4},-16 {L / 2},0 t{L / 2},0" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="M{x - L / 2},{y + k * 42} q{L / 4},-16 {L / 2},0 t{L / 2},0" fill="none" stroke="#d98a86" stroke-width="13" stroke-linecap="round"/>' for k in (-1, 0, 1))
save('setup.e2.1', big(400, 70, 'Which side will the worms choose?', 34) + tray(140, 130, 520, 320) + big(230, 420, 'damp', 34, '#fff') + big(580, 420, 'dry', 34) + q(400, 250, 90) + at(350, 320, 220, 320) + at(450, 320, 590, 320))
save('setup.e2.2', tray(50, 170, 310, 260, w3(205, 300, 100)) + big(125, 410, 'damp', 30, '#fff') + big(290, 410, 'dry', 30) + big(205, 110, 'first', 34) + big(205, 510, 'worms in the middle', 30) + big(560, 110, 'then', 34) + rect(434, 154, 342, 292, '#b9c2cf', 18) + path('M424,160 Q600,140 786,160 Q776,300 788,452 Q600,436 422,452 Q436,300 424,160Z', '#f0c8a8') + ''.join(path(f'M{x},165 Q{x + 12},300 {x},440', 'none', 2) for x in (500, 610, 700)) + timer(605, 300, '10', .9) + big(605, 510, 'covered, for 10 minutes', 30))
hand = lambda x, y, s=1, r=0: g(rect(-26, -110, 52, 90, '#e8743b', 10) + rect(-24, -30, 48, 56, SKIN, 16) + ''.join(rect(-24 + k * 12.5, 14, 11, 36, SKIN, 5) for k in range(4)) + rect(18, -8, 14, 40, SKIN, 7), x, y, s, r)
save('setup.e2.3', poly([(70, 330), (370, 330), (335, 530), (105, 530)], '#c8693f') + rect(58, 300, 324, 42, '#d97a4c', 6) + el(220, 302, 148, 22, '#6b4a30') + path('M170,296 q24,-16 50,0 t50,0', 'none', 20) + path('M170,296 q24,-16 50,0 t50,0', 'none', 13, '#d98a86') + hand(220, 210, 1.1) + big(220, 585, 'back on damp soil', 30) + rect(560, 90, 110, 34, '#9aa7b8', 8) + rect(560, 90, 34, 90, '#9aa7b8', 8) + ''.join(f'<line x1="{x}" y1="186" x2="{x}" y2="330" stroke="#4aa3df" stroke-width="6"/>' for x in (568, 577, 586)) + g(rect(-24, -30, 48, 60, SKIN, 16) + ''.join(rect(-24 + k * 12.5, 20, 11, 36, SKIN, 5) for k in range(4)) + rect(-26, -120, 52, 94, '#e8743b', 10), 520, 380, 1.2, -70) + g(rect(-24, -30, 48, 60, SKIN, 16) + ''.join(rect(-24 + k * 12.5, 20, 11, 36, SKIN, 5) for k in range(4)) + rect(-26, -120, 52, 94, '#e8743b', 10), 640, 380, 1.2, 70) + ''.join(circ(x, y, r, '#fff') for x, y, r in ((560, 345, 12), (590, 400, 16), (615, 360, 10), (560, 420, 9))) + big(580, 510, 'wash with soap', 30))
def cols(heads): return page(50, 120, 700, 420) + ''.join(f'<line x1="{50 + 700 / len(heads) * k:.0f}" y1="120" x2="{50 + 700 / len(heads) * k:.0f}" y2="540" stroke="{INK}" stroke-width="4"/>' for k in range(1, len(heads))) + ''.join(big(50 + 700 / len(heads) * (k + .5), 176, h, 34) for k, h in enumerate(heads)) + f'<line x1="50" y1="200" x2="750" y2="200" stroke="{INK}" stroke-width="4"/>'
pencil = lambda x, y, r=35: g(rect(-10, -130, 20, 110, '#f2b134', 2) + poly([(-10, -20), (10, -20), (0, 6)], '#f0d2a8') + rect(-10, -146, 20, 18, '#e0567a', 4), x, y, 1, r)
save('setup.a1.2', big(400, 70, 'Who goes where?', 36) + cols(['6 legs', '8 legs', 'other']) + pencil(170, 330))
DO = '#ecc98e'
def dough(body, x, y, s): return g(body, x, y, s)
dant = ''.join(line([(-10 + k * 16, sg * 20), (-34 + k * 34, sg * 88)], 7, 'stroke="#7a5230"') for sg in (-1, 1) for k in (0, 1, 2)) + ''.join(line([(-74, sg * 14), (-112, sg * 44)], 6, 'stroke="#7a5230"') for sg in (-1, 1)) + circ(68, 0, 46, DO) + circ(4, 0, 28, DO) + circ(-52, 0, 30, DO)
dspi = ''.join(line([(-50 + k * 17, sg * 22), (-86 + k * 40, sg * 94)], 7, 'stroke="#7a5230"') for sg in (-1, 1) for k in range(4)) + circ(52, 0, 52, DO) + circ(-26, 0, 36, DO)
save('setup.a2.2', rect(-10, 400, 820, 220, WOOD, 0) + el(400, 330, 370, 190, '#b9c2cf') + el(400, 322, 330, 160, '#dfe5ec') + dough(dant, 235, 320, 1) + dough(dspi, 560, 320, 1) + big(235, 105, 'your ant', 34) + big(560, 105, 'your spider', 34) + big(400, 572, 'What is the same? What is different?', 32))
save('setup.a3.2', floor(430) + kid(260, 230, 1.15, '#e8743b', bun=True) + sack(540, 372, 1.15, '25 kg') + big(540, 430, 'rice', 30) + q(400, 190, 110) + big(400, 70, 'Could you run home with it?', 36))
bush = line([(600, 440), (600, 300)], 9, 'stroke="#3b7a2c"') + line([(600, 400), (540, 330)], 7, 'stroke="#3b7a2c"') + line([(600, 390), (670, 320)], 7, 'stroke="#3b7a2c"') + flower(540, 310, 1.1) + flower(680, 300, 1.1) + el(600, 288, 48, 13, '#f08cb8') + poly([(530, 440), (670, 440), (650, 560), (550, 560)], '#c8693f')
save('setup.a4.1', rect(-10, -10, 820, 620, '#d6ecf5', 0) + rect(-10, 540, 820, 80, '#c9b899', 0) + bush + g(butterfly(0, 0, 1), 612, 210, .72) + kid(180, 310, 1, '#4aa3df', arms=((48, 76), (76, 60))) + g(rect(-20, -36, 40, 72, '#2b2f45', 8) + rect(-14, -28, 28, 54, '#dff0f7', 3), 268, 352, 1, 0) + big(400, 70, 'Stay back, and zoom in', 36))
def mats(extra=''):
    b = rect(-10, -10, 820, 620, '#e3d2ab', 0)
    for x, y, f, t in ((40, 40, '#fde9a5', 'Six legs'), (440, 40, '#d4ecd0', 'Eight legs'), (40, 370, '#ded6f0', 'No legs'), (440, 370, '#f8d2c8', 'Lots of legs')): b += rect(x, y, 320, 190, f, 12) + big(x + 160, y + 40, t, 32)
    return b + extra
def arm(x1, y1, x2, y2, col): 
    a = math.degrees(math.atan2(y2 - y1, x2 - x1)) - 90
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="44"/><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="36"/>' + g(rect(-22, -10, 44, 44, SKIN, 14) + ''.join(rect(-22 + k * 11.5, 24, 10, 32, SKIN, 5) for k in range(4)) + rect(16, -2, 14, 34, SKIN, 7), x2, y2, 1, a)
save('setup.g1.1', mats(rect(345, 250, 110, 100, '#fff', 8) + big(400, 312, '?', 60, RED) + arm(-10, 150, 110, 150, '#4aa3df') + arm(810, 160, 680, 160, '#e8743b') + arm(-10, 480, 110, 480, '#7ab648') + big(600, 316, 'the card you', 28) + big(600, 348, 'turned over', 28)))
def cards(x, y, f): return ''.join(rect(x + k * 9, y - k * 9, 90, 74, f if k == 2 else '#fff', 6) for k in range(3))
save('setup.g1.2', mats(''.join(cards(x, y, '#fff') + q(x + 190, y + 62, 64) for x, y in ((80, 130), (480, 130), (80, 460), (480, 460))) + big(400, 312, 'How many cards on each mat?', 34)))
save('setup.g2.0', dances('short: near', 'long: far', 'How a bee tells her sisters'))
save('setup.g2.1', floor(440) + kid(200, 250, 1, '#7ab648', bun=True, arms=((-60, 84), (60, 84))) + zig(290, 420, 190) + at(500, 420, 570, 420) + kid(610, 130, .62, '#4aa3df') + kid(710, 130, .62, '#e8743b') + big(660, 320, 'watching', 30) + big(200, 180, 'the dancer', 30) + big(390, 480, 'towards the flower', 30, RED) + big(300, 70, 'Shake from side to side as you walk', 32))
sofa = rect(330, 300, 420, 120, '#8f74b8', 24) + rect(310, 350, 60, 130, '#7a5fa5', 18) + rect(710, 350, 60, 130, '#7a5fa5', 18) + rect(350, 400, 380, 80, '#a58ac9', 12)
save('setup.g2.2', floor(470) + sofa + flower(560, 380, 1.1) + g(rect(-70, -50, 140, 100, '#f6c744', 20), 470, 320, 1, -28) + kid(290, 232, 1.05, '#4aa3df', arms=((-54, 92), (120, 76))) + big(400, 80, 'Found it! You dance next', 36))
save('setup.p1.2', page(110, 120, 580, 410) + big(400, 70, 'Count your tally marks', 36) + ''.join(big(150, 220 + k * 120, n, 36, a='start') + rect(460, 174 + k * 120, 180, 76, '#fff', 8) for k, n in enumerate(('insects', 'spiders', 'others'))) + pencil(560, 226))
cx, cy = 400, 310; web = ''; A = [k * math.pi / 6 + .1 for k in range(12)]; RAD = [250 + 22 * ((k * 5) % 3) for k in range(12)]
for a, r in zip(A, RAD): web += f'<line x1="{cx}" y1="{cy}" x2="{cx + r * math.cos(a):.0f}" y2="{cy + r * .88 * math.sin(a):.0f}" stroke="#fff" stroke-width="4"/>'
sp = ' '.join(f'{cx + (26 + 1.72 * k) * math.cos(A[0] + k * math.pi / 6):.0f},{cy + (26 + 1.72 * k) * .88 * math.sin(A[0] + k * math.pi / 6):.0f}' for k in range(122))
save('setup.c1.0', rect(-10, -10, 820, 620, '#34506b', 0) + web + f'<polyline points="{sp}" fill="none" stroke="#dff0f7" stroke-width="3"/>' + big(400, 42, 'straight threads, from the middle to the edge', 30, '#fff') + big(400, 590, 'one thread going round and round', 30, '#dff0f7'))

# ---- worksheets
def blank(x, y, tx, ty): return rect(x - 85, y - 26, 170, 52, '#fff', 6) + f'<line x1="{x}" y1="{y + (26 if ty > y else -26)}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width="3"/>' + dot(tx, ty, 7, RED)
save('ws.ws-core.0', g(ant(), 415, 300, 2.1))
save('ws.ws-core.1', g(ant(), 410, 300, 1.7) + blank(120, 60, 255, 290) + blank(400, 50, 382, 300) + blank(670, 90, 570, 290) + blank(110, 540, 112, 346))
save('ws.ws-stretch.6', g(spider(), 400, 300, 1.8) + blank(230, 50, 350, 300) + blank(660, 60, 500, 290) + blank(670, 540, 484, 455) + blank(110, 540, 292, 312))
save('ws.ws-challenge.7', g(bee(), 400, 300, 1.6) + blank(110, 60, 166, 256) + blank(360, 50, 362, 300) + blank(690, 80, 500, 190) + blank(690, 540, 570, 310) + blank(110, 540, 250, 440))
save('expl.6', floor(470) + f'<line x1="330" y1="110" x2="330" y2="560" stroke="{INK}" stroke-width="3"/>' + g(side_ant(), 195, 430, .8) + crumb(62, 402, 42) + big(165, 150, 'One ant can', 30) + big(165, 186, 'carry this one', 30) + crumb(565, 400, 125) + ''.join(g(side_ant(), x, y, .26, r) for x, y, r in ((500, 440, 0), (545, 263, 0), (694, 330, 62), (420, 490, 0), (730, 490, 0), (560, 380, 0), (620, 450, 10))) + big(565, 150, 'This one is too heavy, so', 30) + big(565, 186, 'they bite off small bits', 30))
save('flow.e1', floor(400) + g(side_ant(), 590, 320, 1.1) + ''.join(crumb(x, 480, r) for x, r in ((90, 9), (180, 20), (290, 38), (430, 66))) + big(260, 110, 'Which crumbs can', 38) + big(260, 156, 'she carry?', 38))

big_plate = rect(-10, 400, 820, 220, WOOD, 0) + el(400, 325, 385, 215, '#b9c2cf') + el(400, 318, 345, 185, '#dfe5ec')
save('setup.a2.0', big_plate + dough(dant, 400, 320, 1.9) + big(301, 329, 'head', 26) + big(408, 329, 'middle', 26) + big(529, 329, 'back', 28) + big(430, 62, '3 legs on each side', 34) + big(120, 92, '2 antennae', 32) + at(130, 108, 190, 220))
save('setup.a2.1', big_plate + dough(dspi, 380, 320, 1.9) + big(331, 330, 'front', 28) + big(479, 330, 'back', 28) + big(400, 62, '4 legs on each side', 34))

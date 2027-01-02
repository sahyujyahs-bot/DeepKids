"""Pictures for Organs Inside L3. python3 app/build/drawings_py/rw_organs_inside_l3.py <out dir>"""
import math, os, sys
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin, tube, clock, mango
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SKIN, SEE, RED, BLUE, PINK, LUNG, STOM, GUT, YEL, WATER, PAPER = '#b97a4b', '#f6dcbc', '#d8392f', '#3f74c9', '#f3a9c0', '#f29db6', '#ee9a78', '#eabf72', '#f2c230', '#a9d8f5', '#fffdf5'
HAIR = '#2b2233'
def save(k, b): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
def arr(pts, col=INK, w=6):  # an arrow along points, in its own colour
    (x0, y0), (x1, y1) = pts[-2], pts[-1]; a = math.atan2(y1 - y0, x1 - x0); h = w * 3.2
    tip = [(x1, y1)] + [(round(x1 - h * math.cos(a + s * .5)), round(y1 - h * math.sin(a + s * .5))) for s in (1, -1)]
    b = pts[:-1] + [(round(x1 - h * .7 * math.cos(a)), round(y1 - h * .7 * math.sin(a)))]
    return f'<polyline points="{" ".join(f"{x},{y}" for x, y in b)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/><polygon points="{" ".join(f"{x},{y}" for x, y in tip)}" fill="{col}"/>'
def lab(x, y, s, tx, ty, a='start', size=27, two=None):  # words with a thin line to the thing
    ex = x - 8 if a == 'start' else x + 8
    return thin(ex, y - 9, tx, ty, INK, 3) + dot(tx, ty, 6) + big(x, y, s, size, INK, a) + (big(x, y + 31, two, size, INK, a) if two else '')
# ---------- organs, each in the body's own units (body middle = 0, chest about y -140 to 0)
def brain(x=0, y=-232, s=1):
    return g(path('M-44,8 C-52,-22 -28,-40 0,-36 C28,-40 52,-22 44,8 C40,26 18,26 0,24 C-18,26 -40,26 -44,8Z', PINK, 3) + ''.join(path(d, 'none', 3, '#b85c7c') for d in ('M0,-35 L0,23', 'M-36,-8 Q-24,-20 -12,-8', 'M36,-8 Q24,-20 12,-8', 'M-34,10 Q-22,0 -10,12', 'M34,10 Q22,0 10,12')), x, y, s)
def lungs(x=0, y=-62, s=1, f=LUNG):
    return g(path('M-12,-78 C-40,-100 -78,-40 -80,30 C-81,52 -40,44 -14,30Z', f) + path('M12,-78 C40,-100 78,-40 80,30 C81,52 62,48 56,40 C50,14 32,-6 12,-14Z', f), x, y, s)
def windpipe(x=0, y=-62, s=1):
    return g(tube('M0,-122 L0,-58 M0,-58 Q-10,-44 -34,-30 M0,-58 Q10,-44 34,-34', 9, '#dfeaf2'), x, y, s)
def heart(x=8, y=-46, s=1):
    return g(path('M0,-22 C-14,-44 -46,-30 -36,2 C-30,22 -8,36 6,46 C22,30 42,8 36,-14 C30,-36 8,-38 0,-22Z', RED) + tube('M-10,-26 L-12,-44', 8, '#6f93d6') + tube('M4,-26 Q6,-52 22,-44', 8, RED), x, y, s, -22)
def stomach(x=14, y=20, s=1, f=STOM):
    return g(path('M0,-14 C4,-40 54,-40 56,-2 C58,36 24,52 -18,46 C-30,44 -28,28 -14,28 C8,28 4,4 0,-14Z', f), x, y, s)
def guts(x=0, y=96, s=1):
    b = tube('M-54,34 L-54,-16 L56,-16 L56,38 L4,44 L4,58', 15, '#d98f5c')
    return g(b + tube('M-8,-30 L-32,0 L34,2 L34,13 L-34,15 L-34,26 L32,27', 8, GUT), x, y, s)
def foodpipe(x=0): return tube('M4,-176 L6,-60 L14,8', 8, '#e7907a')
def body(f=SEE, legs=True, face=False):  # facing us; the child's left is on our right
    b = path('M-26,-186 L-26,-160 C-60,-154 -100,-150 -106,-118 L-134,60 L-112,66 L-88,-60 L-82,150 L82,150 L88,-60 L112,66 L134,60 L106,-118 C100,-150 60,-154 26,-160 L26,-186Z', f)
    if legs: b = path('M-82,140 L-74,330 L-20,330 L0,170 L20,330 L74,330 L82,140Z', f) + b
    b += circ(0, -232, 60, f)
    if face: b += dot(-18, -214, 4) + dot(18, -214, 4) + path('M-12,-190 Q0,-182 12,-190', 'none', 3)
    return b
def ribs(x=0, y=-70, s=1, n=6, col='#fff'):
    b = ''
    for k in range(n):
        yy, w = -66 + k * 23, 62 + min(k, 3) * 9
        for m in (-1, 1): b += tube(f'M{m*6},{yy+8} C{m*w*.6:.0f},{yy+14} {m*w},{yy+8} {m*w},{yy-10}', 6, col)
    return g(b + rect(-7, -72, 14, n * 23 - 2, col, 6), x, y, s)
# ---------- people
def kid(x, y, s=1, shirt='#f08a3c', la=((-62, -20), (-50, 40)), ra=((62, -20), (50, 40)), legs='stand', hair='short', skin=SKIN, pants='#45507a', mouth='M-12,-132 Q0,-124 12,-132'):
    """la = the arm on our left, ra = on our right: elbow then hand"""
    b = ''
    if legs == 'stand': b += tube('M-22,40 L-24,160', 30, pants) + tube('M22,40 L24,160', 30, pants) + el(-28, 176, 24, 11, HAIR) + el(28, 176, 24, 11, HAIR)
    if legs == 'sit': b += tube('M-26,52 L-88,84 L8,98', 28, pants) + tube('M26,52 L88,84 L-8,102', 28, pants)
    if hair == 'long': b += rect(-56, -170, 112, 92, HAIR, 40)
    if hair == 'bun': b += circ(0, -208, 20, HAIR)
    b += rect(-12, -108, 24, 24, skin, 6) + rect(-50, -92, 100, 146, shirt, 26) + circ(0, -146, 50, skin)
    b += path('M-50,-148 C-52,-216 52,-216 50,-148 C30,-178 -20,-182 -50,-148Z', HAIR, 3) + dot(-17, -144, 5) + dot(17, -144, 5) + path(mouth, 'none', 3)
    for sx, a in ((-40, la), (40, ra)):
        if a: (e0, e1), (h0, h1) = a; b += tube(f'M{sx},-72 L{e0},{e1} L{h0},{h1}', 20, skin) + circ(h0, h1, 15, skin)
    return g(b, x, y, s)
def hnd(x, y, s=1, rot=0, sleeve='#f08a3c', fist=False, L=190):  # a hand coming in, fingers up
    b = rect(-30, 62, 60, L, sleeve, 10) + rect(-24, 40, 48, 40, SKIN, 8) + rect(-38, -16, 76, 74, SKIN, 22)
    if fist: b += ''.join(rect(-38 + k * 19, -24, 19, 42, SKIN, 9) for k in range(4)) + rect(-44, 12, 52, 22, SKIN, 10)
    else: b += ''.join(rect(-38 + k * 19, -24 - h, 18, h + 30, SKIN, 9) for k, h in enumerate((38, 52, 54, 36))) + tube('M36,30 L56,0', 14, SKIN)
    return g(b, x, y, s, rot)
def sign(x, y, s, f='#fff', w=130): return rect(x - w / 2, y - 26, w, 44, f, 6) + big(x, y + 6, s, 25)
def jar(x, y, water=True, egg=True, lid=True, w=170, h=240, s=1):  # x,y = middle of the bottom
    b = rect(-w / 2, -h, w, h, '#f4fafc', 22)
    if water: b += f'<rect x="{-w/2+3}" y="{-h+3}" width="{w-6}" height="{h-6}" rx="20" fill="{WATER}"/>'
    if egg: b += el(0, -38 if not water else -52, 42, 32, '#fbeedb')
    if lid: b += rect(-w / 2 + 8, -h - 30, w - 16, 36, '#3aa79a', 8)
    else: b += rect(-w / 2 + 10, -h - 12, w - 20, 16, '#f4fafc', 6)
    return g(b, x, y, s)
def zip_(x, y, body_='', w=210, h=250, water=70):
    b = rect(-w / 2, -h, w, h, '#f4fafc', 14) + (f'<rect x="{-w/2+4}" y="{-water}" width="{w-8}" height="{water-4}" rx="10" fill="{WATER}"/>' if water else '')
    return g(b + body_ + rect(-w / 2, -h, w, 20, '#4b86d8', 8), x, y)
def bisc(x=0, y=-62, r=46): return circ(x, y, r, '#e2b46a') + ''.join(dot(x + a, y + c, 4, '#9a6a2c') for a, c in ((-20, -14), (0, -22), (20, -14), (-20, 12), (0, 4), (20, 12), (0, 26)))
def glass(x, y, b='', lvl=90): return path(f'M{x-72},{y-190} L{x+72},{y-190} L{x+56},{y} L{x-56},{y}Z', '#f4fafc') + f'<path d="M{x-62},{y-lvl} L{x+62},{y-lvl} L{x+54},{y-3} L{x-54},{y-3}Z" fill="{WATER}"/>' + b
def lump(x, y, s=1): return g(poly([(-40, 20), (-46, -12), (-14, -36), (30, -28), (46, 6), (24, 32), (-12, 34)], '#fffdf0') + line([(-14, -36), (-4, -4), (46, 6)], 3) + line([(-4, -4), (-12, 34)], 3), x, y, s)
def bits(x, y, s=1): return ''.join(poly([(x + s * a, y + s * b), (x + s * (a + 11), y + s * (b - 7)), (x + s * (a + 17), y + s * (b + 5)), (x + s * (a + 5), y + s * (b + 9))], '#fffdf0') for a, b in ((-46, 0), (-28, -10), (-24, 10), (-6, 0), (-6, -20), (12, 10), (14, -12), (32, 0)))
def spoon(x, y, s=1, rot=0): return g(rect(-5, -150, 10, 130, '#c9ced8', 5) + el(0, 0, 20, 28, '#c9ced8'), x, y, s, rot)
def table(y=470): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="#e9c48d"/>'
def bubble(x, y, w, h, s, f='#fff'): return rect(x, y, w, h, f, 24) + poly([(x + 40, y + h - 3), (x + 84, y + h - 3), (x + 44, y + h + 34)], f).replace('<polygon class="o"', '<polygon stroke="none"') + line([(x + 40, y + h), (x + 44, y + h + 34), (x + 84, y + h)]) + big(x + w / 2, y + 44, s, 27)
def three(a, b_, c):
    return kid(400, 400, .95, la=((-80, -30), (-70, 30))) + bubble(30, 60, 220, 190, a) + bubble(290, 20, 220, 160, b_) + bubble(550, 60, 220, 190, c)
def mapp(x, y, s, organs='', lr=True):  # the paper map, facing us
    b = rect(-200, -330, 400, 690, PAPER, 4) + body('#fff') + organs
    if lr: b += big(150, 104, 'LEFT', 26) + big(-150, 104, 'RIGHT', 26)
    return g(b, x, y, s)
ORG = brain() + lungs() + heart() + stomach() + guts()
def tablefig(x, y, cols, rows, cw, rh, first=150):
    b = ''; W = first + cw * (len(cols) - 1)
    b += rect(x, y, W, rh * (len(rows) + 1), '#fff', 4) + rect(x, y, W, rh, '#ffe3a8', 4)
    for k in range(1, len(rows) + 1): b += thin(x, y + rh * k, x + W, y + rh * k)
    xs = [x + first + cw * k for k in range(len(cols) - 1)]
    for xx in xs: b += thin(xx, y, xx, y + rh * (len(rows) + 1))
    for xx, w, c in zip([x] + xs, [first] + [cw] * 9, cols): b += big(xx + w / 2, y + rh / 2 + 9, c, 25)
    for k, r in enumerate(rows): b += big(x + first / 2, y + rh * (k + 1.5) + 9, r, 26)
    return b

# ========== opening
stairs = ''.join(rect(-10 + k * 90, 560 - k * 52, 900, 600, '#d9b98c', 0) for k in range(5))
puff = kid(560, 222, 1.0, la=((-92, -6), (-30, -34)), ra=((84, -10), (62, 44)), mouth='M-9,-126 A10,10 0 1 0 9,-126 A10,10 0 1 0 -9,-126')
save('hook', stairs + puff + lab(330, 90, 'breathing fast', 540, 96, 'end', 30) + lab(330, 190, 'heart thumping', 514, 188, 'end', 30) + lab(330, 300, 'legs tired', 530, 322, 'end', 30))
save('intro', stairs + puff)
# ========== card 2: the map
save('expl.1', g(body(SEE, False) + foodpipe() + windpipe() + ORG, 400, 362, 1.22)
     + lab(560, 70, 'brain', 430, 78) + lab(580, 200, 'left lung', 470, 260) + lab(600, 300, 'heart', 424, 310) + lab(600, 400, 'stomach', 456, 388) + lab(600, 490, 'intestines', 463, 485)
     + lab(200, 250, 'right lung', 330, 270, 'end') + big(110, 540, 'the child’s', 26) + big(110, 572, 'RIGHT side', 26) + big(690, 548, 'the child’s', 26) + big(690, 580, 'LEFT side', 26))
save('expl.1.0', g(path('M-150,-216 L-130,160 L130,160 L150,-230Z', SEE) + stomach(14, 0, 1.15) + guts(0, 92, 1.35) + ribs(0, -98, 1.35, 6), 390, 360, 1.35) + dot(390, 470, 9) + lab(620, 90, 'ribs', 500, 120) + lab(620, 340, 'stomach', 452, 384)
     + lab(620, 440, 'intestines', 490, 440) + lab(190, 500, 'belly button', 382, 472, 'end'))
def back(x, y, s, shirt): return g(tube('M-22,40 L-24,160', 30, '#45507a') + tube('M22,40 L24,160', 30, '#45507a') + rect(-50, -92, 100, 146, shirt, 26) + circ(0, -146, 50, HAIR) + tube('M40,-72 L64,-10 L54,44', 20, SKIN) + tube('M-40,-72 L-84,-120 L-80,-196', 20, SKIN) + circ(-80, -200, 16, SKIN), x, y, s)
save('expl.1.1', back(220, 360, 1.25, '#3aa79a') + kid(590, 360, 1.25, ra=((84, -120), (80, -196)), hair='bun') + big(220, 50, 'you, from behind', 28) + big(590, 50, 'your friend, facing you', 28) + big(110, 300, 'left', 30, RED) + big(720, 300, 'left', 30, RED) + arr([(110, 262), (112, 148)], RED) + arr([(720, 262), (704, 148)], RED))
# ========== card 3: what a cell needs
def o2(x, y): return circ(x, y, 11, '#58a6ef')
def food(x, y): return rect(x - 10, y - 10, 20, 20, '#e0a33a', 4)
def co2(x, y): return circ(x, y, 11, '#9a98a8')
vessel = path('M-20,90 L820,90 L820,230 L-20,230Z', '#f6b0a8') + ''.join(el(x, y, 32, 21, RED) for x, y in ((70, 130), (210, 195), (350, 130), (510, 190), (660, 135), (760, 195)))
save('expl.2', vessel + big(150, 62, 'blood, flowing along', 30) + arr([(330, 52), (430, 52)], RED) + el(400, 430, 250, 120, '#fbe0e6') + circ(480, 450, 42, '#9a78c8') + big(290, 500, 'one cell', 32)
     + o2(190, 250) + o2(225, 300) + o2(262, 360) + arr([(200, 262), (262, 372)], '#2f7fd0', 5) + food(372, 262) + food(382, 320) + arr([(376, 262), (392, 372)], '#b87a1c', 5) + co2(560, 385) + co2(594, 320) + co2(620, 262) + arr([(566, 372), (622, 246)], '#6d6a80', 5)
     + big(100, 300, 'oxygen', 28, '#1d62ad') + big(300, 300, 'food', 28, '#94600f') + big(715, 320, 'carbon', 28, '#55526a') + big(715, 352, 'dioxide', 28, '#55526a') + big(400, 585, 'the blue, yellow and grey pieces are drawn far too big', 23))
save('expl.2.0', g(body(SEE) + heart() + tube('M14,-10 L10,120 L44,190 L46,300', 8, RED) + tube('M50,300 L64,318', 6, RED), 300, 300, .86) + lab(520, 110, 'nose and mouth', 318, 118) + lab(520, 270, 'heart', 325, 262) + lab(520, 400, 'a blood vessel', 342, 440, two='down the leg') + lab(520, 545, 'big toe', 352, 575))
# ========== card 4: heart
fistp = hnd(0, 0, 1, 0, fist=True)
save('expl.3', g(body(SEE, False) + lungs(f='#fbd5df') + heart(), 270, 420, 1.4) + lab(510, 120, 'heart, as big as', 300, 345, two='this child’s fist') + lab(510, 240, 'its lower end', 368, 432, two='points to their left') + arr([(308, 392), (366, 430)], INK, 5) + g(fistp, 640, 420, 1.1))
save('expl.3.0', g(lungs(0, 0, 1.25) + windpipe(0, 0, 1.1), 400, 130) + circ(400, 330, 92, '#fbe0e6') + heart(400, 335, 1.5) + rect(270, 480, 260, 86, SEE, 18) + big(400, 518, 'the rest of the body:', 24) + big(400, 550, 'brain, belly, legs…', 24)
     + arr([(272, 520), (170, 480), (170, 380), (304, 348)], BLUE, 9) + arr([(318, 285), (230, 240), (222, 150), (292, 130)], BLUE, 9) + arr([(506, 130), (580, 150), (572, 240), (486, 285)], RED, 9) + arr([(496, 348), (630, 380), (630, 480), (534, 520)], RED, 9)
     + big(110, 60, 'blue: needs', 26, BLUE) + big(110, 92, 'oxygen', 26, BLUE) + big(690, 60, 'red: has', 26, RED) + big(690, 92, 'oxygen', 26, RED) + big(655, 200, 'lungs', 28) + big(655, 335, 'heart', 28) + thin(612, 190, 490, 110) + thin(615, 326, 440, 330))
save('expl.3.1', g(path('M-150,-170 L-135,90 L135,90 L150,-170Z', SEE) + ribs(0, -60, 1.3, 6, '#fffaf0') + heart(12, -50, 1.5), 390, 340, 1.5) + dashed([(390, 60), (390, 480)], BLUE, 5) + big(390, 46, 'middle line', 27, BLUE) + lab(640, 170, 'heart', 420, 270) + circ(474, 342, 19, YEL) + lab(640, 420, 'you feel the', 476, 344, two='beat here') + big(390, 540, 'the child is facing you, so their left is on your right', 25))
# ========== card 5: lungs
tree = ''.join(tube(d, w, '#dfeaf2') for d, w in (('M0,-58 Q-14,-40 -40,-20 L-58,20 M-40,-20 L-28,16 M-50,0 L-66,0', 7), ('M0,-58 Q14,-40 38,-30 L62,14 M38,-30 L60,-34 M52,-6 L68,-8', 7)))
save('expl.4', g(lungs() + windpipe() + tree.replace('<path', '<path transform="translate(0 -62)"') + heart(10, -26, .72), 400, 400, 2.3) + lab(560, 60, 'windpipe', 408, 70) + lab(190, 250, 'right lung', 290, 290, 'end') + lab(620, 210, 'left lung', 520, 250) + lab(630, 450, 'the dent for', 498, 262, two='the heart') + lab(200, 470, 'branches', 308, 300, 'end') + lab(390, 560, 'heart', 424, 360))
save('expl.4.0', circ(330, 260, 190, '#eaf6ff') + path('M290,10 L290,80 L370,80 L370,10Z', '#eaf6ff').replace('class="o"', '') + thin(290, 0, 290, 76, INK, 4) + thin(370, 0, 370, 76, INK, 4) + path('M30,560 Q100,470 330,470 Q560,470 560,260 L640,260 Q650,560 330,560Z', '#f6b0a8')
     + ''.join(el(x, y, 32, 20, RED) for x, y in ((130, 530), (290, 520), (585, 410))) + ''.join(o2(x, y) for x, y in ((270, 180), (380, 200), (300, 280), (230, 250), (420, 300))) + ''.join(co2(x, y) for x, y in ((400, 130), (340, 340)))
     + arr([(280, 380), (250, 500)], '#2f7fd0', 7) + arr([(430, 510), (400, 400)], '#6d6a80', 7) + big(330, 235, 'air', 34) + big(190, 410, 'oxygen', 27, '#1d62ad') + lab(620, 510, 'carbon', 418, 462, two='dioxide') + lab(600, 110, 'the wall of', 510, 200, two='the air bag') + lab(670, 240, 'blood', 620, 300))
save('expl.4.1', path('M180,40 C300,10 470,40 480,160 C488,260 470,330 480,600 L200,600 C214,470 210,420 190,380 C150,380 120,370 130,330 L120,300 L134,284 L110,250 L130,190 C130,110 130,70 180,40Z', SEE) + path('M150,292 C230,300 300,270 330,300 L330,360', 'none', 30, '#fffaf0')
     + tube('M262,420 L262,620', 40, '#dfeaf2') + tube('M334,330 L338,400 L338,620', 36, '#e7907a') + rect(326, 400, 26, 26, '#e0a33a', 6) + path('M232,412 Q262,378 308,408 L300,420 L236,424Z', '#d8392f') + arr([(338, 440), (338, 520)], INK, 6)
     + lab(560, 250, 'a bite of food', 352, 410) + lab(560, 360, 'the flap is closed', 300, 404) + lab(560, 470, 'food pipe', 350, 500, two='to the stomach') + lab(160, 520, 'windpipe', 250, 530, 'end', two='to the lungs') + lab(560, 130, 'mouth', 175, 297))
# ========== card 6: how air gets in
def chest(x, big_, t):
    k = 1.22 if big_ else 1
    b = path(f'M{-116*k:.0f},-150 L{-124*k:.0f},150 L{124*k:.0f},150 L{116*k:.0f},-150Z', SEE) + lungs(0, -24 if not big_ else -6, 1.15 * k) + windpipe(0, -24 if not big_ else -6, 1.15 * k)
    b += (path('M-104,62 Q0,-30 104,62', 'none', 14, '#c2452f') if not big_ else path('M-142,92 Q0,62 142,92', 'none', 14, '#c2452f'))
    return g(b, x, 300) + big(x, 60, t, 30)
save('expl.5', chest(190, False, 'breathing out') + chest(580, True, 'breathing in') + arr([(580, 404), (580, 476)], RED, 8) + arr([(412, 290), (378, 262)], RED, 8) + arr([(748, 290), (782, 262)], RED, 8) + big(300, 555, 'diaphragm', 27) + thin(280, 528, 190, 325) + dot(190, 325, 6) + thin(330, 528, 510, 386, INK, 3) + dot(510, 386, 6) + big(640, 510, 'it moves down', 26) + big(640, 542, 'and the ribs move out', 26))
# ========== card 7: stomach
def bigstom(x, y, s=1, soup=True):
    p = 'M-30,-130 C-20,-200 150,-210 170,-60 C190,110 60,190 -110,170 C-160,164 -150,90 -100,92 C0,96 -20,-40 -30,-130Z'
    return g(tube('M-46,-240 L-20,-120', 30, '#e7907a') + path(p, '#f7b79b', 12) + f'<clipPath id="st"><path d="{p}"/></clipPath><g clip-path="url(#st)"><rect x="-200" y="20" width="420" height="200" fill="#d9a657"/></g>' + path(p, 'none', 12, '#c9603f') + tube('M-132,132 L-210,150', 26, GUT), x, y, s)
save('expl.6', bigstom(350, 300, 1.15) + ''.join(rect(x, y, 52, 36, '#b9783a', 8) for x, y in ((370, 190), (430, 245), (360, 270))) + arr([(620, 250), (552, 262)], RED, 9) + arr([(590, 440), (520, 402)], RED, 9) + arr([(230, 290), (318, 300)], RED, 9) + lab(150, 90, 'food pipe', 312, 70, 'end') + lab(600, 130, 'lumps of food', 420, 205) + big(640, 330, 'the walls', 28, RED) + big(640, 362, 'squeeze', 28, RED) + lab(600, 530, 'thick soup', 420, 450) + big(140, 560, 'to the intestines', 27) + thin(130, 530, 130, 480))
save('expl.6.0', g(path('M0,-14 C4,-34 40,-34 42,-2 C44,26 20,40 -14,36 C-26,34 -24,20 -12,20 C6,20 4,2 0,-14Z', STOM) + line([(14, -20), (24, 0), (14, 24)], 2.5) + line([(28, -18), (34, 2), (22, 26)], 2.5), 130, 320, 2.1) + g(fistp, 300, 350, .8)
     + stomach(450, 320, 3.0) + g(rect(-50, -190, 100, 330, '#bfe3f7', 22) + rect(-20, -226, 40, 40, '#3f74c9', 6) + big(0, -10, '1 litre', 27), 715, 330, .95) + big(210, 210, 'empty', 32) + big(210, 245, 'about as big as a fist', 25) + big(590, 90, 'comfortably full', 32) + big(590, 560, 'holds about 1 litre', 25))
save('expl.6.1', g(body(SEE, False) + foodpipe() + stomach() + guts() + rect(-12, -190, 24, 10, '#7a3030', 5), 260, 395, 1.35) + lab(480, 130, '1  mouth', 274, 144) + lab(480, 220, '2  food pipe', 268, 273) + lab(480, 320, '3  stomach', 321, 422) + lab(480, 400, '4  intestines', 334, 510)
     + circ(650, 490, 64, '#fff') + path('M592,474 L708,474 L708,512 L592,512Z', '#f6b0a8') + food(626, 446) + food(664, 452) + arr([(634, 454), (644, 496)], '#b87a1c', 5) + arr([(674, 460), (680, 496)], '#b87a1c', 5) + thin(330, 540, 588, 500) + big(590, 590, 'food passes into the blood', 25))
# ========== card 8: intestines
fing = ''.join(path(f'M{x},470 L{x},360 Q{x+18},330 {x+36},360 L{x+36},470', '#f7b79b') for x in range(50, 340, 42))
save('expl.7', rect(30, 90, 340, 400, '#fff6ee', 20) + path('M30,130 Q200,100 370,130 L370,90 L30,90Z', '#e7907a') + ''.join(path(f'M{x},128 L{x},228 Q{x+18},258 {x+36},228 L{x+36},128', '#f7b79b') for x in range(50, 340, 42)) + fing + rect(30, 462, 340, 40, '#e7907a', 6) + ''.join(food(x, y) for x, y in ((80, 290), (150, 300), (230, 285), (310, 300)))
     + big(200, 50, 'inside a piece of intestine', 28) + big(200, 548, 'yellow: bits of food', 25) + path('M500,540 L500,260 Q590,130 680,260 L680,540', '#f7b79b', 6) + path('M540,540 L540,280 Q590,200 640,280 L640,540', 'none', 16, RED) + food(480, 330) + food(720, 360) + arr([(440, 330), (530, 330)], '#b87a1c', 6) + arr([(750, 360), (652, 360)], '#b87a1c', 6) + big(590, 50, 'one finger, very big', 28) + lab(700, 200, 'blood', 628, 262) + thin(372, 400, 496, 300) + big(590, 582, 'really less than 1 mm tall', 25))
# ========== card 9: brain
save('expl.8', circ(230, 46, 30, '#c23b2e') + path('M212,22 Q234,46 216,70', 'none', 4, '#fff') + dashed([(20, 20), (190, 40)]) + g(kid(0, 0, 1, la=((-104, -130), (-50, -226)), ra=((104, -130), (50, -226))), 230, 380, 1.15) + brain(230, 168, .72) + ''.join(circ(x, y, 19, '#fff') + big(x, y + 9, n, 26) for x, y, n in ((290, 212, '1'), (288, 150, '2'), (352, 232, '3')))
     + arr([(270, 176), (300, 268), (340, 246)], RED, 6) + big(430, 130, '1  the eyes see the ball', 27, INK, 'start') + big(430, 220, '2  the brain works out', 27, INK, 'start') + big(465, 252, 'where the ball will be', 27, INK, 'start') + big(430, 342, '3  a message goes to', 27, INK, 'start') + big(465, 374, 'the muscles of the arms', 27, INK, 'start'))
nerv = ''.join(tube(d, 4, '#3aa79a') for d in ('M0,-206 L0,140', 'M0,-130 L-90,-110 L-116,50', 'M0,-130 L90,-110 L116,50', 'M0,140 L-44,200 L-48,320', 'M0,140 L44,200 L48,320', 'M0,-60 L-50,-40 M0,-60 L50,-40 M0,10 L-50,30 M0,10 L50,30'))
save('expl.8.0', g(body() + nerv + brain(), 330, 300, .86) + lab(520, 90, 'brain', 356, 98) + lab(520, 230, 'spinal cord', 334, 260, two='(inside the backbone)') + lab(520, 440, 'nerves', 372, 470) + arr([(180, 330), (196, 230)], RED, 6) + arr([(150, 230), (134, 330)], BLUE, 6) + big(100, 395, 'messages go', 26) + big(100, 427, 'both ways', 26))
# ========== card 10: bones
def headcut(x, y, s=1, labs=True): return g(path('M-150,-60 C-150,-200 130,-210 140,-50 C146,20 110,60 104,160 L-60,160 L-64,110 C-120,112 -130,90 -124,56 L-160,30Z', SEE) + path('M-126,-50 C-126,-176 110,-186 116,-46 C118,6 80,50 20,46 L-60,42 C-100,40 -124,-4 -126,-50Z', '#fffdf5', 5) + path('M-106,-50 C-106,-156 92,-164 97,-46 C98,-6 66,30 16,28 L-54,24 C-86,22 -104,-10 -106,-50Z', WATER, 3) + path('M-92,-50 C-92,-140 76,-148 82,-46 C84,-16 58,14 14,14 L-50,10 C-76,8 -90,-16 -92,-50Z', PINK, 3) + ''.join(path(q, 'none', 3, '#b85c7c') for q in ('M-70,-60 Q-50,-100 -24,-66', 'M-20,-90 Q10,-120 30,-80', 'M-60,-20 Q-30,-46 0,-14', 'M20,-40 Q44,-66 62,-30', 'M-10,-50 Q4,-60 14,-44')) + dot(-130, 20, 5), x, y, s)
save('expl.9', headcut(330, 330, 1.6) + lab(575, 110, 'skull: hard bone', 500, 190) + lab(600, 220, 'a thin layer', 474, 250, two='of clear liquid') + lab(620, 380, 'brain', 400, 290) + big(400, 44, 'a head, as if cut down the middle, seen from the side', 25))
save('expl.9.0', g(lungs(0, -40, 1.1) + heart(10, -20, 1.1) + ribs(0, -56, 1.15, 7), 400, 360, 2) + lab(630, 110, 'ribs', 560, 190) + lab(650, 260, 'a gap', 560, 290) + lab(170, 300, 'lung', 320, 268, 'end') + lab(170, 440, 'heart', 446, 372, 'end'))
# ========== card 11: team
def orgbox(x, y, b, t, w=170): return rect(x - w / 2, y - 62, w, 124, '#fff', 16) + b + big(x, y + 92, t, 27)
save('expl.10', orgbox(360, 80, brain(360, 84, 1.1), '') + orgbox(130, 290, g(lungs(0, 0, .62) + windpipe(0, 0, .6), 130, 300), 'lungs') + orgbox(590, 290, heart(586, 292, 1.0), 'heart') + orgbox(130, 490, guts(130, 480, .8), 'intestines') + orgbox(590, 490, g(tube('M-20,-50 L10,0 L-10,50 L26,52', 26, SKIN), 590, 486), 'leg muscles')
     + big(222, 80, 'brain', 28) + dashed([(300, 150), (200, 224)], '#8a5cc0', 6) + dashed([(420, 150), (520, 224)], '#8a5cc0', 6) + big(360, 190, 'messages:', 25, '#6d3fa6') + big(360, 220, '“go faster!”', 25, '#6d3fa6') + arr([(220, 292), (500, 292)], '#2f7fd0', 8) + big(360, 276, 'blood with oxygen', 25, '#1d62ad') + arr([(220, 480), (500, 336)], '#b87a1c', 8) + big(410, 460, 'blood', 25, '#94600f') + big(410, 490, 'with food', 25, '#94600f') + arr([(680, 300), (706, 395), (682, 480)], RED, 8) + ''.join(big(756, 370 + k * 30, s, 25, RED) for k, s in enumerate(('blood', 'with', 'both'))))
def bar(x, h, c): return rect(x, 420 - h, 50, h, c, 4)
save('expl.10.0', kid(150, 250, .95, legs='sit') + g(''.join(rect(k * 50, -k * 34, 300 - k * 50, 40 + k * 34, '#d9b98c', 0) for k in range(5)), 480, 536) + kid(610, 250, .85, la=((-70, -40), (-30, -60)), ra=((70, -30), (80, 20)), mouth='M-9,-126 A10,10 0 1 0 9,-126 A10,10 0 1 0 -9,-126') + bar(260, 60, '#58a6ef') + bar(325, 90, RED) + bar(420 - 20, 170, '#58a6ef') + bar(465, 180, RED) + thin(245, 420, 530, 420) + big(150, 50, 'sitting', 30) + big(640, 50, 'climbing', 30) + big(317, 456, 'sitting', 25) + big(457, 456, 'climbing', 25) + circ(70, 520, 13, '#58a6ef') + big(95, 529, 'breaths in a minute', 25, INK, 'start') + circ(70, 562, 13, RED) + big(95, 571, 'heartbeats in a minute', 25, INK, 'start'))
# ========== card 17: mini-organs
save('expl.16', el(330, 330, 270, 170, '#eaf6ff') + el(330, 318, 244, 146, '#f9d7df') + ''.join(circ(x, y, 15, '#f3a9c0') + dot(x - 4, y - 4, 4, '#b85c7c') for x, y in ((230, 270), (330, 240), (420, 300), (300, 350), (390, 390))) + el(690, 330, 16, 14, '#e2703a') + lab(560, 110, 'five mini-brains', 342, 236) + big(690, 400, 'a masoor dal', 26) + big(690, 430, 'seed, for size', 26) + big(330, 545, 'a lab dish with liquid food for the cells', 26))
# ========== e1
eggr = el(0, 0, 50, 38, '#fbeedb')
jugw = lambda x, y: g(path('M-60,-150 L60,-150 L50,0 L-50,0Z', '#eaf6ff') + f'<path d="M-52,-100 L52,-100 L47,-4 L-47,-4Z" fill="{WATER}"/>' + path('M58,-120 Q110,-110 54,-40', 'none', 8), x, y)
e10 = table(440) + g(eggr, 110, 420) + jar(300, 450, False, False) + jar(480, 450, False, False) + jugw(680, 450)
save('setup.e1.0', e10 + big(112, 340, 'egg = brain', 27) + big(390, 130, 'jar = skull', 27) + big(685, 270, 'water = liquid', 27))
ab = table(440) + jar(230, 460, False) + jar(570, 460, True)
save('setup.e1.1', ab + big(230, 520, 'egg and air', 29) + big(570, 520, 'egg and water, full', 29) + big(230, 130, '?', 70, RED) + big(570, 130, '?', 70, RED)); save('flow.e1', ab)
save('setup.e1.2', f'<path class="o" d="M-10,470 L140,470 L200,560 L600,560 L660,470 L820,470 L820,620 L-10,620Z" fill="#c9ced8"/>' + jar(400, 400, False, False, h=230) + hnd(262, 300, .9, 90) + hnd(538, 300, .9, -90).replace('M36,30 L56,0', 'M-36,30 L-56,0') + arr([(120, 210), (120, 90)], RED, 10) + arr([(680, 90), (680, 210)], RED, 10) + big(400, 70, 'up and down, 5 times', 32) + big(400, 530, 'over the sink', 28))
save('setup.e1.3', table(470) + el(210, 500, 180, 40, '#c9ced8') + jar(110, 480, False, False, False, s=.8) + g(eggr, 270, 440, 1.1) + hnd(300, 320, .7, 200) + tablefig(410, 120, ['jar', '5 shakes', '10 shakes'], ['air', 'water'], 138, 70, 100) + big(600, 380, 'write what you see', 27))
save('setup.e1.4', headcut(210, 290, 1.15) + jar(600, 470, True) + big(210, 530, 'a real head', 30) + big(600, 530, 'our jar', 30) + big(410, 290, '?', 90, RED))
save('setup.e1.5', three('I think…', 'I saw…', 'because…')); save('setup.e2.5', three('I think…', 'I saw…', 'because…').replace('#f08a3c', '#3aa79a')); save('setup.e3.4', three('I think…', 'I saw…', 'because…').replace('#f08a3c', '#d86a8c'))
# ========== e2
save('setup.e2.0', kid(230, 330, 1.35, la=((-72, -20), (-58, 44)), ra=((84, -4), (28, 2)), legs=None) + lab(400, 150, 'under your ribs,', 272, 318, two='on your left') + zip_(620, 480, water=0) + big(620, 530, 'our stomach', 30))
two = table(440) + zip_(220, 470, bisc()) + zip_(560, 470, bisc())
save('setup.e2.1', two + spoon(190, 150, 1, 70) + spoon(530, 150, 1, 70) + big(400, 60, '4 tablespoons of water in each', 30) + arr([(215, 168), (220, 212)], BLUE, 7) + arr([(555, 168), (560, 212)], BLUE, 7) + big(220, 530, 'bag 1', 28) + big(560, 530, 'bag 2', 28))
sq = table(470) + zip_(230, 440, bisc()) + hnd(120, 360, .75, 90) + hnd(340, 360, .75, -90) + g(rect(-125, -30, 250, 60, '#f4fafc', 14) + f'<rect x="-118" y="-10" width="226" height="36" rx="10" fill="{WATER}"/>' + el(0, 6, 54, 16, '#e2b46a') + rect(105, -30, 20, 60, '#4b86d8', 6), 640, 460)
save('flow.e2', two)
save('setup.e2.2', sq + clock(470, 130, 62, 5 / 60) + big(630, 140, '5 minutes', 30) + big(230, 540, 'squeeze this one', 28) + big(630, 540, 'don’t touch this one', 28))
save('setup.e2.3', rect(90, 40, 620, 460, '#d8effb', 6) + thin(400, 40, 400, 500, INK, 8) + thin(90, 270, 710, 270, INK, 8) + zip_(250, 430, big(0, -90, '?', 80, RED), water=0) + zip_(550, 430, big(0, -90, '?', 80, RED), water=0) + hnd(250, 470, .8) + hnd(550, 470, .8))
save('setup.e2.4', zip_(190, 430, bisc(), water=80) + big(190, 480, 'biscuit + water', 28) + bigstom(560, 290, .8) + big(570, 480, 'food + …', 28) + big(590, 250, '?', 80, INK))
# ========== e3
save('setup.e3.0', hnd(160, 330, 1.1, 0) + lump(160, 240, .9) + lump(500, 270, 3) + big(500, 440, 'the lump, drawn bigger', 27) + big(500, 110, 'which part can touch', 29) + big(500, 145, 'the water?', 29))
save('setup.e3.1', table(330) + lump(170, 290, 1.5) + big(170, 400, 'leave this one whole', 27) + rect(430, 240, 300, 110, '#cfe8df', 16) + ''.join(thin(430 + k * 50, 244, 430 + k * 50, 346, '#3aa79a', 3) for k in range(1, 6)) + thin(434, 295, 726, 295, '#3aa79a', 3) + el(580, 290, 50, 30, '#e6f3ee') + g(rect(-120, -20, 240, 40, '#d99a4a', 18) + rect(-160, -9, 42, 18, '#b9783a', 8) + rect(118, -9, 42, 18, '#b9783a', 8), 590, 130, 1, -14) + arr([(585, 160), (583, 226)], RED, 8) + big(580, 400, 'crush this one in a cloth', 27))
save('setup.e3.2', table(440) + glass(200, 470, lump(190, 430, .8)) + glass(560, 470, bits(560, 450, 1)) + spoon(235, 410, 1.2, 14) + spoon(595, 410, 1.2, 14) + clock(385, 170, 62, .004) + big(200, 530, 'whole', 29) + big(560, 530, 'crushed', 29) + big(385, 74, 'start both together', 29))
ax = thin(170, 90, 170, 480, INK, 5) + thin(170, 480, 680, 480, INK, 5) + ''.join(big(140, 490 - k * 60, str(k), 27) + thin(160, 480 - k * 60, 180, 480 - k * 60) for k in range(7))
save('setup.e3.3', rect(60, 20, 680, 560, '#fff', 10) + ax + big(110, 66, 'minutes', 27, INK, 'start') + dashed([(250, 480), (250, 200), (350, 200), (350, 480)], '#9a98a8', 4) + dashed([(480, 480), (480, 200), (580, 200), (580, 480)], '#9a98a8', 4) + big(300, 350, '?', 60, RED) + big(530, 350, '?', 60, RED) + big(300, 525, 'whole lump', 27) + big(530, 525, 'crushed', 27))
# ========== a1
a10 = kid(400, 365, 1.6, la=((-96, -10), (-8, -34)), ra=((86, 0), (84, 66)), legs='sit')
save('setup.a1.0', a10 + arr([(408, 311), (462, 311)], RED, 8) + lab(590, 130, 'move it slowly', 450, 298, size=27, two='to your left')); save('flow.a1', a10)
save('setup.a1.1', kid(400, 365, 1.6, la=((-112, -20), (-46, 4)), ra=((112, -20), (46, 4)), legs='sit') + lab(545, 130, 'hands on your ribs', 474, 371))
save('setup.a1.2', kid(400, 365, 1.6, la=((-96, -30), (-6, -98)), ra=((92, -10), (96, -60)), legs='sit') + g(path('M-26,-40 L26,-40 L20,40 L-20,40Z', '#eaf6ff') + f'<path d="M-22,-8 L22,-8 L18,37 L-18,37Z" fill="{WATER}"/>', 566, 236) + lab(230, 130, 'fingers lightly', 390, 208, 'end', two='on your neck') + big(690, 130, 'one sip', 27))
save('setup.a1.3', kid(400, 400, 1.4, la=((-84, 0), (-76, 60)), ra=((118, -130), (34, -212)), legs='sit') + lab(535, 60, 'one knuckle, gently', 458, 98))
# ========== a2
save('setup.a2.0', rect(90, 30, 620, 540, PAPER, 6) + g(kid(0, 0, 1.15, la=((-96, -30), (-130, 20)), ra=((96, -30), (130, 20))) , 400, 320) + path('M335,150 C335,60 465,60 465,150 C465,190 470,205 480,215 L570,325 C590,350 560,375 535,360 L468,300 L470,550 L330,550 L332,300 L265,360 C240,375 210,350 230,325 L320,215 C330,205 335,190 335,150Z', 'none', 5, BLUE, 'stroke-dasharray="14 10"') + g(rect(-9, -120, 18, 100, INK, 6), 640, 440, 1, -70) + hnd(640, 440, .7, -70, '#8a5cc0', True) + big(635, 290, 'LEFT', 30, RED) + big(160, 290, 'RIGHT', 30, RED))
save('setup.a2.1', mapp(280, 290, .84) + ''.join(circ(x, y, 36, '#fff') + big(x, y + 11, t, 32) for x, y, t in ((560, 130, 'B'), (650, 130, 'H'), (560, 230, 'L'), (650, 230, 'L'), (605, 330, 'S'))) + big(620, 430, 'brain, heart,', 27) + big(620, 462, 'two lungs, stomach:', 27) + big(620, 494, 'where?', 27))
fist2 = hnd(0, 0, 1, 0, fist=True, L=30)
save('setup.a2.2', g(fist2, 90, 130, .7) + heart(220, 130, 1.5) + g(fist2, 440, 130, .7) + g(fist2, 520, 130, .7) + brain(690, 130, 1.5) + g(hnd(0, 0, L=30), 90, 420, .8) + path('M200,300 C240,280 262,360 262,470 C262,500 220,500 180,490 C176,420 176,330 200,300Z', LUNG) + g(hnd(0, 0, L=30), 450, 420, .8) + stomach(630, 410, 1.7, YEL)
     + big(150, 228, 'heart = 1 fist', 27) + big(590, 228, 'brain = 2 fists', 27) + big(160, 546, 'lung = 1 and a half hands', 25) + big(590, 546, 'stomach = an open hand', 25))
row = lambda x, y: brain(x, y, .9) + lungs(x + 110, y, .6) + heart(x, y + 120, .9) + stomach(x + 95, y + 115, .8, YEL) + guts(x + 50, y + 230, .8)
save('setup.a2.3', mapp(250, 290, .84) + row(480, 130) + kid(690, 330, 1.05, la=((-70, -20), (-96, 30))))
save('setup.a2.4', mapp(400, 420, 1.5, lungs() + heart()) + dot(506, 350, 9, '#444') + big(506, 392, 'H', 30) + g(rect(-24, -120, 48, 110, '#f2c230', 8) + rect(-18, -14, 36, 26, '#fff', 4), 330, 200, 1, 160) + lab(610, 90, 'glue', 350, 250) + lab(610, 300, 'your pencil', 510, 346, two='dot'))
save('setup.a2.5', mapp(560, 290, .84, ORG) + kid(210, 360, 1.1, ra=((90, -60), (140, -100))) + bubble(20, 20, 240, 110, 'My … is …') + big(140, 100, 'I know, because…', 24))
# ========== a3, a4
save('setup.a3.3', rect(60, 40, 680, 480, '#fff', 10) + tablefig(100, 110, ['organ', 'weighs the same', 'grams'], ['heart', 'brain'], 220, 100, 160) + g(rect(-9, -150, 18, 140, YEL, 4) + poly([(-9, -10), (9, -10), (0, 14)], '#f6dcbc'), 620, 470, 1, 30))
toy = lambda x, y, f, t: circ(x - 26, y - 100, 14, f) + circ(x + 26, y - 100, 14, f) + el(x, y - 20, 48, 56, f) + circ(x, y - 80, 36, f) + dot(x - 12, y - 84, 4) + dot(x + 12, y - 84, 4) + sign(x, y + 4, t)
chair = rect(70, 300, 150, 24, '#b9783a', 4) + rect(80, 320, 16, 150, '#b9783a', 4) + rect(194, 320, 16, 150, '#b9783a', 4) + rect(70, 140, 16, 170, '#b9783a', 4)
save('setup.a4.0', table(470) + chair + kid(150, 255, 1, legs=None) + rect(118, 306, 64, 40, '#45507a', 12) + rect(112, 330, 30, 120, '#45507a', 10) + rect(158, 330, 30, 120, '#45507a', 10) + sign(150, 240, 'BRAIN') + kid(390, 290, 1.1, '#3f74c9', la=((-66, 0), (-50, 60)), ra=((66, 0), (40, 60)), legs=None, hair='bun') + rect(300, 356, 180, 24, '#b9783a', 4) + rect(310, 378, 14, 100, '#b9783a', 2) + rect(456, 378, 14, 100, '#b9783a', 2) + sign(390, 284, 'HEART') + toy(560, 440, '#f3a9c0', 'LUNGS') + toy(710, 440, '#a8d06a', 'STOMACH'))
dog = lambda x, y: g(el(0, 0, 100, 58, '#a9794a') + tube('M-60,40 L-62,130', 22, '#a9794a') + tube('M60,40 L62,130', 22, '#a9794a') + tube('M-96,-20 L-140,-70', 14, '#a9794a') + circ(110, -66, 52, '#a9794a') + path('M80,-112 L62,-50 L96,-70Z', '#6b4a3a') + poly([(140, -74), (206, -96), (150, -56)], '#a9794a') + poly([(140, -50), (196, -34), (136, -34)], '#a9794a') + dot(122, -80, 6), x, y)
a41 = dog(170, 380) + big(330, 180, 'WOOF!', 44, RED) + kid(600, 340, 1.3, la=((-90, -60), (-120, -120)), ra=((84, -20), (110, -80)), mouth='M-9,-126 A10,10 0 1 0 9,-126 A10,10 0 1 0 -9,-126') + sign(600, 320, 'BRAIN')
save('setup.a4.1', a41 + bubble(560, 14, 220, 76, 'What now?')); 
save('setup.a4.2', rect(20, 30, 370, 300, '#fff6c8', 16) + rect(410, 30, 370, 300, '#27305c', 16) + el(205, 190, 130, 40, '#c9ced8') + el(205, 178, 96, 26, '#fff') + el(180, 168, 40, 18, '#fffdf5') + circ(240, 168, 20, '#e0a33a') + path('M590,100 A80,80 0 1 0 660,230 A66,66 0 1 1 590,100Z', '#ffe9a0') + big(205, 80, 'a big lunch', 30) + big(595, 306, 'fast asleep', 30, '#fff6e0') + ''.join(sign(110 + k * 194, 420, t, w=150) + big(110 + k * 194, 510, '?', 60, RED) for k, t in enumerate(('BRAIN', 'HEART', 'LUNGS', 'STOMACH'))))
save('setup.a4.3', kid(220, 340, 1.3, ra=((84, -40), (120, -20))) + sign(330, 220, 'HEART') + kid(580, 340, 1.3, '#3f74c9', la=((-84, -40), (-120, -20)), hair='bun') + sign(470, 330, 'BRAIN') + arr([(300, 130), (400, 90), (500, 130)], RED, 8) + big(400, 60, 'swap', 30))
save('flow.a4', g(toy(0, 0, '#f3a9c0', 'LUNGS') + toy(150, 0, '#a8d06a', 'STOMACH'), 520, 500) + kid(150, 340, 1.1) + sign(150, 330, 'BRAIN') + kid(350, 340, 1.1, '#3f74c9', hair='bun') + sign(350, 330, 'HEART'))
# ========== a5
fishb = path('M60,300 C150,130 480,130 620,290 L740,190 L740,420 L620,320 C480,470 150,460 60,300Z', '#cfe3ee', 5)
fish = fishb + path('M200,210 Q160,300 200,390', 'none', 6) + ''.join(path(f'M{214+k*12},230 Q{184+k*12},300 {214+k*12},370', 'none', 4, RED) for k in range(3)) + circ(120, 270, 13, '#fff') + dot(118, 270, 6) + el(186, 232, 26, 14, PINK) + g(path('M0,-12 C-10,-26 -30,-14 -22,4 C-16,16 -4,22 0,28 C4,22 16,16 22,4 C30,-14 10,-26 0,-12Z', RED), 250, 400, .85) + el(360, 320, 70, 34, STOM) + tube('M426,330 L500,350 L470,380 L560,360', 12, GUT) + el(420, 226, 96, 22, '#fffdf5')
def letter(x, y, t, tx, ty): return thin(x, y, tx, ty) + circ(x, y, 28, '#fff') + big(x, y + 11, t, 32)
save('setup.a5.0', fish + letter(110, 110, 'A', 182, 226) + letter(250, 520, 'B', 250, 412) + letter(400, 520, 'C', 370, 336) + letter(480, 90, 'D', 430, 208) + lab(110, 500, 'gills', 208, 358, 'end'))
cow = path('M90,150 C60,140 30,190 40,240 C50,270 90,270 110,240 L130,300 C120,360 140,390 150,400 L150,500 L185,500 L190,410 L400,410 L405,500 L440,500 L445,330 C460,250 440,190 400,180 L160,170 C130,120 110,130 90,150Z', '#eddcc6', 5) + dot(74, 190, 6) + path('M100,150 L90,112 M120,146 L134,110', 'none', 7) + g(RED and path('M0,-12 C-10,-26 -30,-14 -22,4 C-16,16 -4,22 0,28 C4,22 16,16 22,4 C30,-14 10,-26 0,-12Z', RED), 180, 330, .9) + el(310, 270, 74, 58, YEL) + circ(226, 292, 28, YEL) + circ(242, 350, 25, YEL) + el(306, 360, 40, 24, YEL)
arms = ''.join(tube(f'M{600+a},330 C{600+a*2.0:.0f},400 {600+a*2.2:.0f},{440+abs(a)*.3:.0f} {600+a*2.9:.0f},{520-abs(a)*.6:.0f}', 15, '#e9b7a4') for a in (-56, -40, -24, -8, 8, 24, 40, 56))
hh = path('M0,-12 C-10,-26 -30,-14 -22,4 C-16,16 -4,22 0,28 C4,22 16,16 22,4 C30,-14 10,-26 0,-12Z', RED)
octo = arms + path('M540,330 C490,120 710,120 660,330 C640,372 560,372 540,330Z', '#f3cdbf', 5) + g(hh, 600, 200, 1) + g(hh, 560, 262, .8) + g(hh, 640, 262, .8) + circ(574, 322, 12, '#fff') + dot(574, 322, 6) + circ(626, 322, 12, '#fff') + dot(626, 322, 6)
save('setup.a5.1', cow + g(octo, 75, 25, .93) + big(260, 570, 'cow: yellow = stomach', 27) + big(630, 570, 'octopus: red = hearts', 27) + big(240, 70, 'How many parts?', 29) + big(630, 70, 'How many hearts?', 29))
save('setup.a5.2', rect(-10, -10, 820, 620, '#bfe3f2', 0) + rect(-10, 500, 820, 120, '#e6cf9c', 0) + path('M270,510 C230,350 250,210 300,150 L500,150 C550,210 570,350 530,510Z', '#e8a33c', 5) + el(400, 152, 100, 28, '#7a4a1c') + ''.join(el(x, y, 9, 7, '#7a4a1c') for x, y in ((300, 260), (350, 300), (450, 270), (500, 320), (290, 380), (370, 400), (440, 380), (510, 430), (330, 460), (460, 470), (400, 340)))
     + ''.join(arr([(x, y), (x2, y2)], BLUE, 8) for x, y, x2, y2 in ((120, 260, 250, 270), (110, 400, 240, 400), (680, 260, 550, 270), (690, 400, 560, 400))) + arr([(370, 130), (370, 50)], BLUE, 8) + arr([(430, 130), (430, 50)], BLUE, 8) + big(130, 210, 'water goes in', 28) + big(590, 70, 'water comes out', 28))
save('setup.a5.3', rect(60, 40, 680, 510, '#fff', 10) + tablefig(90, 80, ['', 'How many hearts?', 'Lungs or gills?'], ['me', 'fish', 'cow', 'octopus'], 240, 85, 140))
save('flow.a5', g(body(SEE, False) + ORG, 190, 360, .95) + g(fish, 350, 150, .58))
# ========== a6
M0 = rect(0, 0, 0, 0, 'none')
def m6(extra, labs=''): return mapp(330, 290, .84, ORG + path('M-4,-214 L0,-222 L6,-214', 'none', 3) + path('M-12,-196 Q0,-190 12,-196', 'none', 4) + extra) + labs
def st(d, col): return path(d, 'none', 7, col)
bl = st('M0,-212 L0,-150 M0,-150 L-42,-70 M0,-150 L40,-84', '#2563c9'); ye = st('M4,-192 L10,-60 L36,20 L0,60 L-34,82 L34,96 L-30,110 L30,122', '#e6a800')
def rr(extra=''): return st('M0,-66 C-40,-90 -66,-60 -50,-44 C-40,-34 -10,-36 0,-46', '#c01f1f') + st('M14,-20 C60,40 40,100 0,110 C-20,80 -4,20 2,-16', '#c01f1f') + st('M6,-76 C34,-130 30,-190 16,-226 C-6,-226 -20,-180 0,-80', '#c01f1f') + st('M22,-16 C60,120 60,240 54,318 C30,310 34,160 12,-14', '#c01f1f')
save('setup.a6.0', m6(bl, lab(560, 110, 'nose', 336, 112) + lab(560, 300, 'both lungs', 366, 230) + big(620, 420, 'blue = air', 30, '#2563c9')))
save('setup.a6.1', m6(ye, lab(560, 130, 'mouth', 338, 127) + lab(560, 290, 'stomach', 368, 310) + lab(560, 390, 'intestines', 360, 380) + big(620, 490, 'yellow = food', 30, '#a87a00')))
save('setup.a6.2', m6(rr(), lab(560, 90, 'brain', 350, 102) + lab(560, 210, 'lungs', 294, 240) + lab(560, 300, 'heart', 340, 260) + lab(560, 400, 'intestines', 342, 384) + lab(560, 540, 'toe', 378, 556) + big(90, 60, 'red =', 30, '#c01f1f') + big(90, 95, 'blood', 30, '#c01f1f')))
save('setup.a6.3', m6(bl + ye + rr()) + hnd(470, 130, .7, -62) + big(650, 330, 'Which string', 30) + big(650, 366, 'comes here?', 30)); save('flow.a6', m6(bl + ye))
# ========== challenges, games
hel = lambda x, y, s=1, extra='': g(path('M-70,-90 L70,-90 L54,70 L-54,70Z', '#bfe3f7') + ''.join(circ(a, b, 30, '#fff') for a, b in ((-44, -86), (0, -100), (44, -86))) + el(0, -84, 32, 26, '#fbeedb') + extra, x, y, s)
save('setup.c1.3', hel(210, 330, 1.5) + hel(590, 330, 1.5, rect(-66, -20, 132, 14, '#d86a8c', 6) + rect(-62, 14, 124, 14, '#d86a8c', 6)) + el(590, 330, 128, 52, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED}"') + big(210, 500, 'first helmet', 29) + big(590, 500, 'second helmet', 29) + big(590, 90, 'one thing is changed', 28, RED) + arr([(330, 320), (430, 320)], INK, 8))
lid = lambda b: rect(90, 130, 620, 360, '#d99a4a', 12) + rect(112, 152, 576, 316, '#f0cf95', 8) + b
save('setup.c2.1', lid(heart(400, 310, 2.3) + path('M150,180 L250,170 L270,440 L160,440Z', '#f3c6d2') + path('M560,170 L660,180 L650,440 L550,440Z', '#f3c6d2')) + hnd(190, 420, .8, 12) + hnd(620, 420, .8, -12) + arr([(282, 300), (322, 300)], RED, 9) + arr([(536, 300), (496, 300)], RED, 9) + big(400, 90, 'press until there is no empty space', 29))
clung = path('M130,175 C260,150 330,180 320,300 C316,400 300,450 130,445Z', '#f3a9c0') + path('M670,175 C540,150 450,160 440,230 C520,300 520,400 540,445 L670,445Z', '#f3a9c0')
save('flow.c2', lid(heart(400, 310, 2.3)))
save('setup.c2.3', kid(210, 330, 1.25, ra=((80, 10), (130, 0)), la=((-70, 10), (30, 20))) + g(rect(-130, -80, 260, 160, '#d99a4a', 8) + rect(-118, -68, 236, 136, '#f0cf95', 6) + g(clung + heart(405, 320, 2.3), -152, -124, .38) + ''.join(rect(-134, -62 + k * 28, 268, 9, '#fff', 3) for k in range(5)), 400, 320) + kid(640, 350, 1.25, '#8a5cc0', hair='bun'))
toks = ''.join(circ(x, y, 44, '#fff') + b for x, y, b in ((560, 90, brain(560, 95, .65)), (680, 90, heart(680, 92, .75)), (560, 200, g(path('M-12,-78 C-40,-100 -78,-40 -80,30 C-81,52 -40,44 -14,30Z', LUNG), 580, 210, .4)), (680, 200, g(path('M12,-78 C40,-100 78,-40 80,30 C81,52 62,48 56,40 C50,14 32,-6 12,-14Z', LUNG), 662, 210, .4)), (560, 310, stomach(548, 308, .7)), (680, 310, guts(680, 302, .46)), (560, 420, tube('M558,392 L562,446', 10, '#e7907a')), (680, 420, g(tube('M0,-60 L0,0 M0,0 L-26,30 M0,0 L26,30', 16, '#dfeaf2'), 680, 430, .6))))
gm = lambda b='': mapp(250, 290, .84, circ(0, -232, 46, '#fffdf5') + ribs(0, -70, 1) + tube('M0,40 L0,140', 8, '#fff') + b)
save('setup.g1.0', gm() + toks + big(620, 515, '8 organ tokens', 28))
save('setup.g1.3', gm() + g(rect(-150, -90, 300, 180, '#fff6c8', 14) + big(0, -44, 'TEAM CARD', 30, RED) + big(0, 0, 'Running for the bus:', 26) + big(0, 36, 'which two speed up?', 26), 620, 150) + hnd(470, 400, .75, -50) + hnd(560, 480, .75, -50, '#3f74c9'))
def pile(x, y, n, f='#3aa79a'): return ''.join(rect(x - 45 + k * 3, y - k * 8, 90, 60, f, 6) for k in range(n))
save('setup.g1.4', kid(230, 320, 1.3, la=((-96, -130), (-34, -190)), ra=((80, 0), (10, -30))) + kid(560, 320, 1.3, '#3f74c9', la=((-80, 0), (-10, -30)), ra=((96, -130), (34, -190)), hair='bun') + pile(395, 500, 5) + pile(720, 500, 3) + big(400, 50, 'Where is yours?', 30))
save('setup.g2.3', ''.join(rect(40 + k * 188, 120, 160, 190, '#fff', 14) + b + big(120 + k * 188, 296, t, 26) + ''.join(circ(80 + k * 188 + (j % 3) * 40, 380 + (j // 3) * 46, 18, YEL) + path(f'M{84+k*188+(j%3)*40},{368+(j//3)*46} l-9,14 h8 l-5,12', 'none', 3) for j in range(n)) for k, (b, t, n) in enumerate(((heart(120, 200, 1.1), 'Heart', 5), (lungs(308, 206, .75), 'Lungs', 4), (stomach(482, 200, 1), 'Stomach', 3), (brain(684, 205, 1.1), 'Brain', 6)))) + big(400, 70, 'Does every organ have 3 or more?', 31))
# ========== flashcards
save('term.14', chest(190, False, 'before') + chest(580, True, 'breathing in') + arr([(580, 404), (580, 476)], RED, 8) + big(300, 555, 'diaphragm', 27) + thin(280, 528, 190, 325) + dot(190, 325, 6) + thin(330, 528, 510, 386, INK, 3) + dot(510, 386, 6))
save('term.15', g(body(SEE, False) + foodpipe() + stomach() + rect(-12, -190, 24, 10, '#7a3030', 5), 330, 395, 1.35) + lab(570, 140, 'mouth', 344, 144) + lab(570, 270, 'food pipe', 338, 273) + lab(570, 410, 'stomach', 391, 422))
save('term.16', g(stomach() + guts(), 360, 200, 2.3) + lab(600, 170, 'stomach', 498, 210) + lab(600, 440, 'intestines', 489, 440))
dr = lambda x, y: path(f'M{x},{y-16} C{x+10},{y-2} {x+12},{y+4} {x+12},{y+8} A12,12 0 0 1 {x-12},{y+8} C{x-12},{y+4} {x-10},{y-2} {x},{y-16}Z', '#e8e05a', 3)
save('term.17', bigstom(350, 300, 1.15) + ''.join(rect(x, y, 46, 32, '#b9783a', 8) for x, y in ((380, 230), (440, 270))) + dr(400, 180) + dr(460, 190) + dr(500, 250) + dr(360, 200) + lab(580, 110, 'digestive juice', 470, 190) + lab(600, 330, 'food', 470, 288) + lab(600, 500, 'thick soup', 440, 430))
save('term.18', g(body(SEE, False) + foodpipe() + stomach() + guts() + rect(-12, -190, 24, 10, '#7a3030', 5), 330, 395, 1.35) + lab(570, 140, 'mouth', 344, 144) + lab(570, 260, 'food pipe', 338, 273) + lab(570, 380, 'stomach', 391, 422) + lab(570, 480, 'intestines', 404, 520))
# ========== story and spotted
night = rect(-10, -10, 820, 620, '#2b3156', 0) + circ(690, 90, 34, '#ffd27a') + circ(120, 70, 22, '#ffd27a')
auto = rect(60, 130, 680, 90, '#2a2733', 30) + rect(60, 200, 30, 300, '#2a2733', 6) + rect(710, 200, 30, 300, '#2a2733', 6) + rect(90, 390, 620, 110, '#3b3550', 16)
fr = rect(50, 470, 700, 110, '#f2c230', 20) + rect(50, 470, 700, 26, '#2f8a4c', 8)
amma = lambda x, y, s, la=None, ra=None: kid(x, y, s, '#2f8a6a', la or ((-62, -10), (-20, 30)), ra or ((62, -10), (20, 30)), legs=None, hair='bun', mouth='M-10,-126 L10,-126')
save('story.3', night + auto + kid(200, 330, 1.15, '#7d8fb3', legs=None, mouth='M-10,-126 L10,-126') + amma(410, 330, 1.15) + kid(610, 350, 1.0, '#f08a3c', la=((-62, 20), (-112, 86)), ra=((60, 0), (40, 50)), legs=None, hair='long', mouth='M-10,-126 L10,-126') + kid(410, 400, .62, '#f6dcbc', la=((-60, -10), (-20, 0)), ra=((60, -10), (20, 0)), legs=None, mouth='M-12,-124 Q0,-134 12,-124') + tube('M420,432 L500,436', 18, '#45507a') + circ(506, 436, 13, SKIN) + fr)
save('story.5', night + auto + kid(300, 350, 1.25, '#f08a3c', ra=((90, -10), (150, 50)), legs=None, hair='long') + kid(500, 385, .95, '#f6dcbc', la=((-76, -10), (-30, 22)), ra=((76, 0), (30, 16)), legs=None) + circ(462, 402, 14, SKIN) + fr)
bone = '#eef4fb'
save('story.4', rect(-10, -10, 820, 620, '#20242f', 0) + rect(170, 20, 460, 560, '#0c1222', 12) + el(400, 410, 130, 190, '#2c3a55').replace('class="o"', '') + circ(400, 95, 62, bone) + dot(378, 100, 13, '#4b5a78') + dot(422, 100, 13, '#4b5a78') + rect(382, 136, 36, 24, bone, 8) + ''.join(rect(388, 168 + k * 25, 24, 18, bone, 6) for k in range(15))
     + el(325, 290, 52, 92, '#0a0f1c').replace('class="o"', '') + el(475, 290, 52, 92, '#0a0f1c').replace('class="o"', '') + path('M392,290 C380,250 430,240 450,290 C474,340 450,380 420,376 C396,372 396,330 392,290Z', '#8ea0bf').replace('class="o"', '') + ''.join(tube(f'M{400+m*12},{205+k*32} C{400+m*70},{190+k*32} {400+m*(96+min(k,3)*8)},{205+k*32} {400+m*(92+min(k,3)*8)},{240+k*30}', 7, bone) for k in range(6) for m in (-1, 1)) + circ(456, 440, 19, '#ffffff') + tube('M385,186 L290,176 M415,186 L510,176', 9, bone))
sc_ = tube('M170,430 L330,430 L470,430 L560,250', 26, '#3aa79a') + rect(130, 340, 250, 90, '#3aa79a', 30) + rect(120, 318, 250, 30, '#2a2733', 14) + tube('M560,250 L520,226', 12, '#4a4f66') + circ(190, 480, 62, '#3b3b46') + circ(190, 480, 26, '#c9ced8') + circ(600, 480, 62, '#3b3b46') + circ(600, 480, 26, '#c9ced8') + tube('M560,250 L600,480', 16, '#4a4f66')
helm = lambda x, y, s, f: g(path('M-58,-4 C-62,-76 62,-76 58,-4 L58,14 L30,14 L28,-16 L-28,-16 L-30,14 L-58,14Z', f), x, y, s)
def rider(x, y, s, shirt, arm, f): return g(tube('M0,50 L74,60 L70,150', 30, '#45507a') + rect(-46, -92, 92, 150, shirt, 26) + circ(4, -146, 48, SKIN) + dot(-10, -140, 5) + dot(22, -140, 5) + path('M-4,-122 Q8,-114 18,-122', 'none', 3) + tube(f'M10,-70 L{arm[0][0]},{arm[0][1]} L{arm[1][0]},{arm[1][1]}', 20, SKIN) + helm(4, -150, .98, f), x, y, s)
save('spot.3', rect(-10, 540, 820, 80, '#b8b4ac', 0) + sc_ + rider(200, 270, .82, '#f08a3c', ((60, -40), (96, -30)), RED) + rider(330, 260, 1.05, '#3f74c9', ((90, -30), (176, -30)), '#f2c230'))
xray = open(f'{OUT}/story.4.svg').read().split('</style>')[1].split('fill="#fff6e0"/>', 1)[1].rsplit('</svg>', 1)[0].replace(circ(456, 440, 19, '#ffffff'), '')
save('expl.15.0', f'<rect width="800" height="600" fill="#0c1222"/><g transform="translate(-360 -290) scale(1.9)">{xray}</g>' + ''.join(rect(x, y, w, 44, '#fff6e0', 8) + big(x + w / 2, y + 31, s, 26) + thin(x + w / 2 if x > 200 else x + w, y + 22 if x < 200 else (y if y > 300 else y + 44), tx, ty, '#ffe08a', 4) + dot(tx, ty, 7, '#ffe08a') for x, y, w, s, tx, ty in ((20, 200, 110, 'lung', 240, 290), (670, 420, 110, 'heart', 460, 330), (670, 40, 110, 'ribs', 606, 150))))
qm = lambda x, y: circ(x, y, 24, '#fff') + big(x, y + 12, '?', 34, RED)
save('intro', g(body(SEE, False, True), 400, 362, 1.22) + qm(400, 38) + qm(345, 285) + qm(400, 320) + qm(455, 285) + qm(440, 395) + big(150, 250, 'Which organ', 30) + big(150, 288, 'is where?', 30))
save('expl.11', path('M20,330 L30,250 Q150,250 210,330 Q260,350 262,385 Q262,420 220,420 L20,420Z', SEE) + circ(240, 388, 16, '#fff') + dashed([(232, 374), (420, 130)]) + dashed([(246, 403), (430, 470)]) + circ(520, 300, 190, '#fbe0e6') + ''.join(g(rect(-3, -214, 6, 26, '#3aa79a', 2) + circ(0, -218, 9, '#3aa79a'), 520, 300, 1, a) for a in range(0, 360, 40))
     + circ(540, 240, 46, '#c9b4e6') + ''.join(g(el(0, 0, 42, 24, '#a63a34') + line([(-26, 0), (-12, -10), (0, 8), (12, -10), (26, 0)], 3), x, y, 1, a) for x, y, a in ((440, 330, -25), (560, 410, 20), (430, 220, 30))) + circ(620, 320, 26, '#e8dc6a') + lab(150, 60, 'sensors', 378, 130, 'end') + lab(210, 180, 'mitochondria', 424, 214, 'end') + big(700, 560, 'a bag of juice', 26) + thin(700, 532, 626, 334) + dot(626, 334, 6) + big(120, 480, 'your toe', 28) + big(420, 575, 'one cell, very big', 28))
net = ''.join(thin(x, 46, x + 18, 128, '#c98a00', 2) + thin(x + 18, 46, x, 128, '#c98a00', 2) for x in range(-62, 60, 20)) + ''.join(thin(x, -14, x + 16, 42, '#c98a00', 2) + thin(x + 16, -14, x, 42, '#c98a00', 2) for x in (22, 38, 52))
save('expl.12', g(body(SEE, False) + brain() + foodpipe() + stomach() + guts() + net, 330, 362, 1.22) + arr([(300, 380), (296, 140)], '#a87a00', 7) + arr([(364, 140), (372, 330)], '#8a5cc0', 5) + lab(580, 80, 'brain', 360, 80) + lab(580, 300, 'messages from', 372, 250, two='the brain') + lab(580, 430, 'a net of nerve', 400, 470, two='cells in the gut') + big(100, 270, 'more', 27, '#8a6200') + big(100, 302, 'messages', 27, '#8a6200') + big(100, 334, 'go up', 27, '#8a6200') + thin(172, 296, 288, 262, '#8a6200'))
# worksheet: five numbered arrows, no names
save('ws.ws-core.9', g(body(SEE, False, True), 400, 372, 1.22) + ''.join(arr([(x + (36 if x < 400 else -36), y), p], RED, 6) + circ(x, y, 30, '#ffffff') + big(x, y + 11, str(n), 32) + line([(x - 40 - 130 * (x < 400) + 80 * (x > 400), y + 20), (x - 40 + 130 * (x > 400) + 50 * (x > 400), y + 20)], 3)
     for n, x, y, p in ((1, 600, 80, (446, 80)), (2, 190, 230, (338, 274)), (3, 600, 230, (470, 274)), (4, 190, 400, (396, 312)), (5, 600, 400, (462, 394)))))

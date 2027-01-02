# Drawings for sci.senses.five-senses.L3. python3 rw_five_senses_l3.py <out folder>
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, curve
from l45_h4 import rect, path, thin, dashed, tube, mango, clock, coin, T, sc
from l5_two_strands import big, TEAL
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
SK, SK2, PINK, YEL, PAPER, BG, BLUE, RED = '#c98a5e', '#e9bf9c', '#f4b6c6', '#ffd84a', '#fffdf5', '#f6f0e0', '#9fd3f2', '#d9402f'
GREEN, PUR, ORA = '#6fae4a', '#8d6fc9', '#f2963a'
def put(k, b, bg=BG): open(f'{O}/{k}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b))
def L(x, y, s, a='middle', z=25, c=INK): return big(x, y, s, z, c, a)
def ld(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 2.5) + dot(x2, y2, 5)
def spark(x, y, r=13, f=YEL): return poly([(x + (r if i % 2 == 0 else r * .4) * math.sin(i * math.pi / 4), y - (r if i % 2 == 0 else r * .4) * math.cos(i * math.pi / 4)) for i in range(8)], f).replace('class="o"', 'class="o" style="stroke-width:2"')
def sparks(pts, r=13): return ''.join(spark(x, y, r) for x, y in pts)
def red(d, w=6): return f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#r)"/>'
RD = f'<defs><marker id="r" markerWidth="5" markerHeight="5" refX="3" refY="2.5" orient="auto"><path d="M0,0 L5,2.5 L0,5z" fill="{RED}"/></marker></defs>'
def waves(x, y, rs, a0=-40, a1=40, col='#2f7fb5', w=5):
    b = ''
    for r in rs:
        p = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 8)]
        b += f'<polyline points="{" ".join(f"{i:.0f},{j:.0f}" for i, j in p)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return b
def kid(x, y, s=1, eyes='open', shirt=ORA, hair='bun', arms=(), mouth='smile', back=False, over=''):
    b = rect(-22, 45, 44, 45, SK, 6) + rect(-75, 78, 150, 190, shirt, 38)
    b += (circ(46, -52, 26, '#2d2440') if hair == 'bun' else '') + circ(-62, 4, 12, SK) + circ(62, 4, 12, SK) + circ(0, 0, 62, '#2d2440' if back else SK)
    if not back:
        b += f'<path class="o" d="M-61,-10 A62,62 0 0 1 61,-10 Q0,-44 -61,-10Z" fill="#2d2440"/>'
        if eyes == 'open': b += dot(-22, 4, 6) + dot(22, 4, 6)
        if eyes == 'shut': b += path('M-32,4 Q-22,13 -12,4', w=4) + path('M12,4 Q22,13 32,4', w=4)
        if eyes == 'one': b += path('M-32,4 Q-22,13 -12,4', w=4) + dot(22, 4, 6)
        if eyes == 'band': b += rect(-64, -12, 128, 32, TEAL, 6)
        b += path('M-4,14 Q-9,24 2,25', w=3)
        b += path('M-16,38 Q0,50 16,38', w=4) if mouth == 'smile' else el(0, 41, 9, 8, '#7a2b35') if mouth == 'o' else path('M-12,42 L12,42', w=4)
    b += over
    for sx, e, h in arms: b += tube(f'M{sx},108 Q{e[0]},{e[1]} {h[0]},{h[1]}', 26, shirt) + circ(h[0], h[1], 17, SK)
    return g(b, x, y, s)
def bell(x, y, s=1): return g(path('M-42,40 C-30,20 -34,-46 0,-50 C34,-46 30,20 42,40 Z', '#ffc93c') + circ(0, 52, 11, '#c9862a') + circ(0, -58, 9, '#ffc93c'), x, y, s)
def qm(x, y, z=90): return big(x, y, '?', z, RED)
def brainp(x, y, s=1): return g(path('M-120,20 C-150,-40 -90,-95 -30,-85 C20,-110 110,-90 125,-30 C150,20 110,60 60,58 C40,90 0,80 -10,62 C-60,80 -110,60 -120,20Z', PINK) + path('M-80,-20 Q-50,-50 -30,-20 M0,-60 Q20,-20 60,-40 M-50,30 Q-10,5 20,30 M60,10 Q90,-10 100,15', w=3), x, y, s)
# head cut open from the side, facing left
HEAD = ('M365,592 L352,528 Q300,540 262,512 Q236,492 246,466 L230,446 Q222,432 242,424 Q218,412 234,394 L246,380 L200,362 Q186,350 202,334 Q236,290 244,236 '
        'Q250,96 425,80 Q606,74 622,240 Q628,345 566,425 L572,592 Z')
CAV = ('M214,360 Q232,330 262,282 Q300,242 380,250 Q470,270 482,372 L486,592 L436,592 L434,492 Q430,470 400,470 L262,470 L240,428 L268,406 L400,404 Q428,408 426,388 Q420,368 392,368 L262,370 L240,374 Z')
def head(nose=True):
    b = path(HEAD, SK) + path(CAV, '#f7d9dd') + path('M262,470 Q266,432 330,426 Q410,424 432,490 Q350,510 262,470Z', '#e5697f')
    b += g(brainp(0, 0), 440, 168, .98)
    for i in range(7): b += circ(296 + i * 16, 256 - (i in (2, 3, 4)) * 3, 8, YEL)
    return b
def mol(pts, f='#4a9f5a', r=8): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="2"/>' for x, y in pts)
def eye(x=520, y=300):
    b = circ(x, y, 165, '#fff') + f'<path d="M{x+20},{y-152} A153,153 0 0 1 {x+20},{y+152}" fill="none" stroke="#e5697f" stroke-width="20"/>'
    b += path(f'M{x-145},{y-80} Q{x-215},{y} {x-145},{y+80}', '#d8eef8') + el(x - 112, y, 24, 58, '#cfe8f5')
    b += tube(f'M{x-142},{y-82} L{x-142},{y-28}', 10, '#7a5230') + tube(f'M{x-142},{y+28} L{x-142},{y+82}', 10, '#7a5230')
    return tube(f'M{x+160},{y+40} Q{x+210},{y+60} {x+270},{y+56}', 26, YEL) + b
def tree(x, y, s=1, rot=0): return g(rect(-9, 0, 18, 80, '#8b5a2b', 2) + circ(0, -30, 46, GREEN) + circ(-30, -6, 28, GREEN) + circ(30, -6, 28, GREEN), x, y, s, rot)
def ear(lab=True):
    b = path('M150,150 C60,110 20,230 55,320 C70,370 90,440 140,430 C175,420 165,370 190,345 L190,255 C215,220 205,170 150,150Z', SK) + path('M140,190 C95,190 80,260 105,310 M150,235 C125,250 125,300 150,320', w=4)
    b += path('M185,262 L430,262 L430,340 L185,340', SK2) + path('M176,272 L425,272 L425,330 L176,330Z', '#fff', 1)
    b += f'<ellipse class="o" cx="428" cy="301" rx="11" ry="44" fill="#e5697f"/>'
    b += tube('M440,300 L470,262', 11, PAPER) + tube('M472,262 L500,296', 11, PAPER) + tube('M502,298 L540,300 M540,284 L540,316', 9, PAPER)
    b += circ(628, 300, 82, '#bfe3f5') + path('M560,300 C560,250 610,228 650,238 C700,252 706,330 655,354 C610,370 585,330 605,300 C620,276 662,286 654,312 C648,328 630,322 632,312', w=6)
    b += tube('M700,330 Q735,350 790,346', 22, YEL)
    return b
def hairs(x, y, bend=0, broken=False, f=TEAL):
    b = rect(x - 32, y, 64, 74, f, 12)
    for k in (-16, 0, 16):
        if broken: b += f'<polyline class="o n" points="{x+k},{y} {x+k+(8 if k else -8)},{y-20} {x+k+30 - (k>0)*50},{y-16}"/>'
        else: b += path(f'M{x+k},{y} Q{x+k+bend*.3},{y-28} {x+k+bend},{y-50}', w=6)
    return b
def hand_h(x, y, f=SK, rot=0): return g(rect(-6, -18, 70, 36, f, 16), x, y, 1, rot)
def spoon(x, y, s=1, rot=0): return g(rect(20, -6, 210, 12, '#c9d1dc', 6) + el(0, 0, 42, 25, '#dfe5ee'), x, y, s, rot)
def three():
    b = rect(70, 40, 660, 520, PAPER)
    for i, t in enumerate(('What I think now', 'What I noticed', 'Why I think it happened')): b += L(100, 88 + i * 165, t, 'start', 30) + rect(100, 104 + i * 165, 600, 96, '#fff', 10)
    return b
def jar(x, y, f, w=100, h=130): return rect(x, y, w, h, '#e4f1f4', 12) + rect(x + 6, y + h * .45, w - 12, h * .55 - 6, f, 8) + rect(x - 5, y - 20, w + 10, 26, '#8f9bb0', 6)
def table(cols, rows, x, y, cw, ch, fw=None, z=24):
    fw = fw or cw; b = ''
    for r, row in enumerate([cols] + rows):
        for c, v in enumerate(row):
            X = x + (0 if c == 0 else fw + (c - 1) * cw); W = fw if c == 0 else cw
            b += rect(X, y + r * ch, W, ch, '#dcefee' if r == 0 else PAPER, 0) + (L(X + W / 2, y + r * ch + ch / 2 + 9, v, z=z) if v else '')
    return b

# hook
def sugar_spoon(x, y): return spoon(x, y, 1, 12) + el(x, y - 10, 30, 13, '#fff') + mol([(x - 12, y - 12), (x + 8, y - 15), (x + 2, y - 6)], GREEN, 4)
put('hook', kid(300, 210, 1.5, 'shut', arms=(), mouth='o') + tube('M215,420 Q110,420 268,246', 36, ORA) + circ(276, 240, 24, SK) + tube('M280,232 L304,222', 13, SK) + tube('M284,252 L306,242', 13, SK) + sugar_spoon(390, 300) + circ(612, 346, 24, SK2) + L(600, 440, 'sugar with a') + L(600, 472, 'pinch of elaichi') + L(600, 110, 'nose pinched, eyes shut'))

# card pictures
b = ''
for i, (t1, t2) in enumerate((('1. A bell shakes', 'the air'), ('2. Receptors in your', 'ear notice it'), ('3. A nerve carries a', 'signal to your brain'))):
    b += rect(18 + i * 259, 70, 246, 440, PAPER, 16) + L(141 + i * 259, 420, t1, z=23) + L(141 + i * 259, 452, t2, z=23)
b += bell(105, 250, 1.3) + waves(120, 250, (70, 95, 120)) + g(path('M0,-80 C-50,-90 -70,-20 -50,30 C-40,70 -20,90 5,80 C25,70 15,45 35,20 C60,-20 50,-75 0,-80Z', SK) + path('M0,-52 C-32,-48 -40,-5 -22,28 M8,-25 C-8,-15 -8,12 4,22', w=4), 400, 245, 1.2)
b += brainp(658, 175, .62) + tube('M600,360 Q640,320 655,232', 14, '#ffe9a0') + sparks([(604, 354), (632, 322), (650, 282)], 14)
put('expl.0', b)

b = path('M120,560 L130,470 Q60,470 66,410 L50,400 L60,372 L26,352 Q50,300 60,250 Q70,60 300,50 Q520,50 530,260 Q530,370 470,430 L480,560Z', SK2) + g(brainp(0, 0), 300, 200, 1.35)
b += path('M418,120 C480,130 490,210 440,240 C410,230 395,160 418,120Z', '#b8a5e6') + el(285, 262, 44, 24, '#8fd0a8')
b += el(85, 268, 16, 22, '#fff') + dot(78, 268, 8) + path('M300,330 C270,330 268,380 290,400 C320,400 335,340 300,330Z', SK)
b += dashed([(102, 262), (190, 232), (310, 190), (425, 176)], '#b07b00', 5) + sparks([(145, 248), (210, 224), (280, 200), (360, 182)]) + dashed([(298, 330), (290, 285)], '#b07b00', 5) + sparks([(296, 318), (292, 294)], 11)
b += ld(560, 130, 462, 175) + L(570, 138, 'seeing part', 'start') + ld(560, 330, 318, 268) + L(570, 338, 'hearing part', 'start') + L(570, 460, 'the same kind of', 'start', 23) + L(570, 490, 'pulses from both', 'start', 23) + spark(545, 468)
put('expl.1.0', b)

def body(): return circ(400, 105, 72, SK) + rect(375, 165, 50, 40, SK, 4) + path('M315,195 Q400,180 485,195 L500,440 L300,440 Z', SK) + tube('M320,215 L255,400', 40, SK) + tube('M480,215 L545,400', 40, SK) + tube('M345,440 L340,590', 50, SK) + tube('M455,440 L460,590', 50, SK) + rect(302, 395, 196, 90, '#5b7fc4', 22)
b = body() + brainp(400, 82, .36) + el(400, 300, 42, 26, '#f2963a') + el(400, 418, 24, 20, YEL)
for x1, y1, x2, y2, t, a in ((560, 60, 405, 80, 'thirst', 'start'), (240, 90, 340, 118, 'balance, in the ear', 'end'), (230, 300, 278, 330, 'where your arm is', 'end'), (570, 250, 505, 290, 'warm, cold, pain', 'start'), (570, 330, 405, 302, 'full stomach', 'start'), (570, 455, 408, 420, 'full bladder', 'start')): b += ld(x1, y1, x2, y2) + L(x1 + (8 if a == 'start' else -8), y1 + 8, t, a, 24)
put('expl.2', b.replace('balance, in the ear', 'balance (ear)').replace('where your arm is', 'body position'))

def armpic(x, bent):
    b = ''
    if not bent:
        b += tube(f'M{x},150 L{x},470', 74, SK) + circ(x, 490, 32, SK) + el(x + 20, 230, 15, 62, '#d9605a')
        for i in range(3): b += spark(x + 20, 190 + i * 40, 9, '#fff')
    else:
        b += tube(f'M{x},150 L{x},330 L{x-130},250', 74, SK) + circ(x - 150, 238, 32, SK) + path(f'M{x+22},150 Q{x+38},250 {x+20},345 Q{x+6},250 {x+22},150Z', '#d9605a')
        for i in range(4): b += spark(x + 24, 180 + i * 42, 11)
    return b
b = armpic(190, False) + armpic(635, True) + L(190, 70, 'arm straight') + L(600, 70, 'arm bent') + ld(290, 340, 214, 260) + L(296, 356, 'muscle at', 'start', 23) + L(296, 384, 'the back', 'start', 23) + ld(660, 420, 660, 300) + L(630, 450, 'stretched: its sensors', z=23) + L(630, 480, 'send signals', z=23)
put('expl.2.0', b)

b = circ(520, 410, 96, '#bfe3f5') + path('M440,410 C440,350 500,325 545,337 C600,355 606,440 550,466 C500,482 474,440 495,407 C512,380 556,392 548,420', w=6)
b += tube('M330,330 C300,200 420,140 420,330', 24, '#c7b3ea') + tube('M320,335 C180,300 170,430 330,390', 24, '#c7b3ea') + tube('M330,345 C250,180 200,230 325,370', 24, '#a78fe0') + el(365, 365, 60, 42, '#c7b3ea')
b += ld(520, 130, 396, 200) + L(530, 138, 'three tubes of liquid:', 'start', 23) + L(530, 166, 'they notice turning', 'start', 23) + ld(310, 500, 362, 372) + L(290, 530, 'crystals in here notice', z=23) + L(290, 558, 'which way is down', z=23) + L(560, 540, 'cochlea, for hearing', z=23)
put('expl.3', b)
def jelly(cx, rot):
    b = rect(-130, 60, 260, 60, TEAL, 8)
    sh = 34 if rot else 0
    for k in range(-5, 6): b += path(f'M{k*23},60 Q{k*23},38 {k*23+sh},14', w=5)
    b += g(rect(-135, -32, 270, 46, '#cfe9f7', 20), sh, 0) + ''.join(rect(-118 + i * 27 + sh, -56 + (i % 2) * 4, 19, 19, '#fff', 3) for i in range(9))
    return g(b, cx, 300, 1, rot)
put('expl.3.0', jelly(205, 0) + jelly(590, 28) + L(205, 130, 'head straight') + L(590, 130, 'head tilted') + L(205, 480, 'tufts stand up', z=24) + L(590, 500, 'crystals slid down,', z=24) + L(590, 530, 'tufts are bent', z=24) + ld(60, 205, 120, 250) + L(75, 192, 'crystals', z=24) + ld(360, 190, 300, 290) + L(385, 180, 'jelly', z=24))

E = ear()
b = E
for x1, y1, x2, y2, t in ((110, 480, 110, 380, '1 ear flap'), (290, 420, 290, 305, '2 ear canal'), (400, 200, 426, 268, '3 eardrum'), (560, 150, 490, 272, '4 three tiny bones'), (630, 440, 630, 350, '5 cochlea'), (745, 250, 745, 338, '6 nerve')): b += ld(x1, y1 + (-26 if y1 > 300 else 10), x2, y2) + L(x1 - (6 if '6' in t else 0), y1, t, z=24)
put('expl.4', b + L(400, 560, 'parts not drawn to their true size', z=23))
b = bell(85, 290, 1.4) + g(path('M0,-80 C-50,-90 -70,-20 -50,30 C-40,70 -20,90 5,80 C25,70 15,45 35,20 C60,-20 50,-75 0,-80Z', SK) + path('M0,-52 C-32,-48 -40,-5 -22,28', w=4), 735, 290, 1.1)
for r in range(7):
    for k in range(46):
        u = k / 46; x = 165 + 510 * u + 13 * math.sin(u * 2 * math.pi * 4); b += dot(round(x + (r % 2) * 4), 200 + r * 30, 4, '#2f7fb5')
b += ld(230, 130, 262, 192) + L(230, 118, 'squeezed together', z=24) + ld(520, 130, 452, 192) + L(540, 118, 'spread apart', z=24) + L(400, 470, 'each dot stands for a bit of air', z=25)
put('expl.4.0', b)

def gatecell(cx, bend):
    b = rect(cx - 75, 290, 150, 170, TEAL, 24)
    for k in (-36, 0, 36): b += tube(f'M{cx+k},290 Q{cx+k+bend*.25},230 {cx+k+bend},180', 16, '#e8fbf8')
    return b
b = '<rect x="0" y="90" width="800" height="200" fill="#cfe9f7"/>' + gatecell(200, 0) + gatecell(560, 60) + red('M640,140 L760,140') + RD + L(700, 120, 'liquid moves', z=23)
b += L(200, 60, 'quiet') + L(560, 60, 'a sound')
for k in (-36, 0, 36): b += mol([(560 + k + 84, 190), (560 + k + 78, 214)], RED, 6) + rect(200 + k - 5, 170, 10, 12, RED, 2)
b += tube('M560,460 L560,560', 14, '#ffe9a0') + sparks([(560, 480), (560, 515), (560, 548)], 15) + tube('M200,460 L200,560', 14, '#ffe9a0') + L(70, 385, 'hair', z=24) + L(70, 412, 'cell', z=24) + L(310, 145, 'tuft, gates shut', z=23) + ld(300, 155, 212, 184) + L(700, 340, 'gates open', z=23) + ld(700, 318, 655, 212) + L(680, 530, 'signal', z=25) + L(290, 530, 'nerve', z=25)
put('expl.5', b)
b = path('M90,230 L720,275 L720,325 L90,370 Z', '#bfe3f5')
for i in range(22): b += hairs(0, 0, 0) if False else thin(120 + i * 27, 345 - i * 1.2, 120 + i * 27, 318 - i * .8, TEAL, 7)
b += L(150, 180, 'high sounds', z=27) + L(150, 210, 'shake this end', z=23) + L(650, 180, 'low sounds', z=27) + L(650, 210, 'shake that end', z=23) + tube('M30,300 L85,300 M85,270 L85,330', 10, PAPER) + L(60, 420, 'stirrup', z=24) + ld(60, 395, 60, 310) + L(420, 440, 'rows of hair cells along the whole coil', z=24) + ld(420, 412, 420, 330) + L(400, 540, 'the coil, drawn as if it were rolled out straight', z=24)
put('expl.5.0', b)

b = path('M372,190 L400,140 L428,190Z', SK) + el(268, 300, 20, 34, SK) + el(532, 300, 20, 34, SK) + circ(400, 300, 130, '#2d2440') + bell(690, 250, .9) + RD
b += red('M640,265 L566,290') + red('M640,285 C620,520 250,520 238,350') + L(650, 130, 'right ear:', z=25) + L(650, 160, 'sooner and louder', z=24) + L(150, 200, 'left ear:', z=25) + L(150, 230, 'later and softer', z=24) + L(400, 120, 'nose', z=24) + L(400, 550, 'a head seen from above', z=24)
put('expl.6', b)

b = rect(30, 120, 740, 70, '#e3a77e', 0) + rect(30, 190, 740, 270, '#f4bdb0', 0) + path('M30,190 ' + ' '.join(f'Q{30+i*74+18},215 {30+i*74+37},190 T{30+(i+1)*74},190' for i in range(10)), w=4)
b += el(110, 222, 15, 24, '#fff') + el(255, 214, 28, 9, YEL) + el(420, 330, 62, 15, '#c7b3ea') + el(570, 410, 52, 30, BLUE) + el(570, 410, 32, 17, '#d8eef8') + el(570, 410, 14, 7, '#fff') + path('M700,400 L700,240 M700,280 L680,220 L684,165 M700,290 L722,225 L716,160', w=4, col='#b03a2e')
for x, y in ((110, 246), (255, 223), (420, 345), (570, 440), (700, 400)): b += thin(x, y, x, 500, '#b07b00', 5)
b += thin(40, 500, 760, 500, '#b07b00', 8) + L(400, 545, 'nerve to the brain', z=24) + L(110, 60, 'light', z=24) + L(110, 88, 'touch', z=24) + L(255, 75, 'pressing', z=24) + L(420, 75, 'stretching', z=24) + L(570, 75, 'shaking', z=24) + L(706, 60, 'heat, cold,', z=24) + L(706, 88, 'pain', z=24)
for x, y in ((110, 194), (255, 202), (420, 312), (570, 378), (706, 150)): b += dashed([(x, 98), (x, y)], INK, 2)
put('expl.7', b)
def patch(x, n, t):
    b = rect(x, 190, 330, 230, '#f4bdb0', 10) + rect(x, 190, 330, 40, '#e3a77e', 6)
    for i in range(n):
        X = x + 165 + (i - (n - 1) / 2) * (330 / n); hit = (abs(X - x - 165) in (0,) and n < 4) or (n > 4 and i in (3, 7)); b += el(X, 262, 9, 15, YEL if hit else '#fff') + thin(X, 278, X, 420, '#b07b00', 3)
        if hit: b += sparks([(X, 320), (X, 365)], 11)
    for dx in (-60, 60): b += poly([(x + 165 + dx - 9, 110), (x + 165 + dx + 9, 110), (x + 165 + dx + 6, 198), (x + 165 + dx - 6, 198)], '#e0b56a')
    return b + L(x + 165, 80, t, z=27)
b = patch(40, 11, 'fingertip') + patch(430, 3, 'back') + L(205, 470, 'signals from two places:', z=23) + L(205, 500, 'you feel two points', z=23) + L(595, 470, 'signals from one place:', z=23) + L(595, 500, 'you feel one point', z=23) + L(400, 565, 'points 0.5 cm apart, drawn much bigger', z=23)
b = b.replace('M0', 'M0')
put('expl.7.0', b)

put('expl.8', kid(330, 200, 1.4, 'open', shirt='#5b9bd5', arms=((68, (120, 190), (190, 200)),), mouth='flat') + g(el(0, 0, 13, 6, INK) + path('M-8,0 L-16,14 M0,2 L0,16 M8,0 L16,14 M-4,-4 L-16,-16 M4,-4 L14,-16', w=3), 540, 420) + ld(620, 360, 556, 412) + L(640, 348, 'mosquito: noticed', z=24) + ld(150, 470, 250, 480) + L(110, 430, 'shirt:', z=24) + L(110, 458, 'not noticed', z=24))
b = thin(60, 360, 760, 360, INK, 4) + L(400, 440, 'time', z=25) + RD + red('M440,432 L540,432', 4)
xs = [90 + i * 9 for i in range(11)] + [200, 216, 236, 262, 300, 350, 420] + [560 + i * 9 for i in range(10)] + [662, 684, 716]
b += ''.join(thin(x, 360, x, 270, '#b07b00', 4) for x in xs) + coin(120, 180, 30) + coin(590, 180, 30) + red('M640,180 L690,180', 5) + L(150, 120, 'coin lands on your arm', z=23) + L(390, 230, 'coin lies still', z=23) + L(610, 120, 'coin is pushed', z=23) + L(400, 510, 'each line is one signal', z=25)
put('expl.8.0', b)

b = path('M200,90 Q400,40 600,90 L590,400 Q560,560 400,565 Q240,560 210,400Z', '#e98092') + thin(400, 110, 400, 470, '#c45a70', 4)
cols = (('sweet', ORA), ('sour', YEL), ('salty', '#fff'), ('bitter', GREEN), ('umami', PUR))
for cx, cy in ((290, 160), (510, 160), (262, 290), (538, 290), (290, 420), (510, 420), (400, 515)):
    for i, (n, f) in enumerate(cols): b += f'<circle cx="{cx+26*math.sin(i*1.257):.0f}" cy="{cy-26*math.cos(i*1.257):.0f}" r="10" fill="{f}" stroke="{INK}" stroke-width="2.5"/>'
for i, (n, f) in enumerate(cols): b += circ(655, 190 + i * 50, 12, f) + L(678, 199 + i * 50, n, 'start', 24)
put('expl.9', b + L(95, 120, 'back', z=24) + L(95, 290, 'side', z=24) + L(95, 530, 'tip', z=24))
def bud(x, y, s=1, lab=False):
    b = path('M-60,70 C-95,0 -50,-70 -10,-80 L10,-80 C50,-70 95,0 60,70 Q0,95 -60,70Z', '#ffe2c4')
    for k in (-36, -12, 12, 36): b += path(f'M{k},82 C{k*2.1},20 {k*1.4},-40 {k*.25},-78', w=3)
    for k in (-34, 0, 34): b += el(k, 20, 8, 14, '#c7b3ea')
    return g(b, x, y, s)
def budpic(lab):
    b = path('M40,560 L40,440 Q60,430 75,440 L80,220 Q90,140 200,140 Q310,140 320,220 L325,440 Q340,430 360,440 L360,560Z', '#e98092') + bud(108, 300, .38) .replace('rotate(0)', 'rotate(-90)') + bud(292, 300, .38).replace('rotate(0)', 'rotate(90)')
    b += '<rect x="420" y="90" width="360" height="110" fill="#cfe9f7"/>' + rect(420, 200, 360, 290, '#f4bdb0', 0) + bud(600, 330, 1.55) + rect(588, 192, 24, 20, '#cfe9f7', 0, 'style="stroke:none"')
    b += mol([(520, 130), (560, 160), (600, 130), (650, 150), (690, 120), (600, 182)], '#fff', 9) + dashed([(325, 290), (420, 120)], INK, 2.5) + dashed([(325, 312), (420, 488)], INK, 2.5)
    b += L(200, 110, 'one bump on the tongue', z=23) + L(600, 70, 'sugar molecules in spit', z=23) + tube('M600,455 L600,520', 12, YEL) + L(600, 560, 'nerve', z=24) + ld(740, 416, 668, 372) + L(742, 440, 'taste', z=23) + L(200, 360, 'taste buds', z=24) + ld(165, 335, 130, 312) + ld(235, 335, 270, 312)
    return b + ld(470, 250, 586, 206) + L(460, 275, 'small', z=23) + L(460, 300, 'hole', z=23) + L(742, 466, 'cells', z=23)
put('expl.9.0', budpic(True)); put('term.14', budpic(True))

b = ''
for i, (t, u, op) in enumerate((('nothing hot', 'gate shut', 0), ('heat, over 43 °C', 'gate open', 1), ('capsaicin from chilli', 'gate open', 2))):
    x = 140 + i * 262; b += rect(x - 115, 230, 230, 40, '#e3a77e', 0) + rect(x - 115, 270, 230, 170, '#f4bdb0', 0) + tube(f'M{x},275 L{x},520', 34, '#ffe9a0')
    b += f'<rect x="{x-30}" y="226" width="60" height="50" fill="{BG if op else "#e3a77e"}"/>'
    b += (rect(x - 30, 226, 28, 50, TEAL, 4) + rect(x + 2, 226, 28, 50, TEAL, 4)) if not op else (rect(x - 50, 226, 20, 50, TEAL, 4) + rect(x + 30, 226, 20, 50, TEAL, 4))
    if op == 1: b += ''.join(path(f'M{x+k},200 q-12,-18 0,-36 q12,-18 0,-36', col=RED, w=6) for k in (-30, 0, 30))
    if op == 2: b += poly([(x - 24, 215), (x, 195), (x + 24, 215), (x + 24, 256), (x - 24, 256)], RED) + g(path('M-60,0 Q-20,-34 60,-6 Q0,26 -60,0Z', RED) + path('M-60,0 l-18,-14', w=7, col=GREEN), x, 140)
    if op: b += sparks([(x, 320), (x, 380), (x, 440)], 15)
    b += L(x, 70, t, z=23) + L(x, 565, u + ('' if not op else ': signal'), z=23)
put('expl.10.0', b)

b = head() + RD + circ(85, 470, 52, ORA) + mol([(60, 455), (100, 480), (85, 440)], YEL, 6) + mol([(110, 400), (135, 372), (170, 366), (205, 356), (240, 330), (268, 300), (300, 280), (330, 275), (360, 276)]) + sparks([(345, 232), (360, 208)], 13)
b += L(85, 555, 'laddoo', z=24) + ld(640, 330, 396, 262) + L(648, 338, 'smell', 'start', 24) + L(648, 366, 'receptors', 'start', 24) + L(680, 150, 'brain', z=24) + ld(645, 142, 545, 160) + L(95, 330, 'molecules', z=24)
put('expl.14', b)
def pat(y, on, t, f):
    b = L(20, y + 8, t, 'start', 26)
    for i in range(6): b += el(230 + i * 100, y, 32, 40, f if i in on else '#fff') + (spark(230 + i * 100, y + 74, 14) if i in on else '')
    return b
put('expl.14.0', L(480, 70, 'six kinds of smell receptor', z=26) + pat(190, (0, 2, 3), 'laddoo', ORA) + pat(410, (1, 2, 5), 'coffee', '#a9744a') + L(400, 560, 'a different group answers each time', z=25))

def food(): return el(325, 428, 52, 14, '#fff') + mol([(300, 424), (330, 420), (352, 428)], GREEN, 6)
b = head() + RD + food() + mol([(405, 440), (445, 415), (462, 375), (452, 330), (420, 300), (385, 282), (350, 276)], GREEN) + red('M455,440 C490,380 470,300 400,290', 5) + sparks([(345, 232), (362, 208), (480, 250)], 13)
b += L(20, 560, 'elaichi sugar in the mouth', 'start', 23) + ld(200, 535, 300, 438) + ld(640, 420, 488, 400) + L(630, 450, 'passage to', 'start', 23) + L(630, 478, 'the nose', 'start', 23) + ld(140, 210, 300, 250) + L(110, 170, 'smell', z=24) + L(110, 198, 'receptors', z=24) + L(690, 150, 'brain', z=24) + ld(655, 142, 545, 160)
put('expl.15', b)
b = head() + food() + mol([(405, 440), (440, 425), (385, 432)], GREEN) + tube('M60,420 Q110,400 190,366', 26, SK2) + tube('M40,330 Q110,310 196,330', 26, SK2)
b += L(120, 280, 'nose pinched', z=24) + L(130, 120, 'no signals from', z=23) + L(130, 148, 'the receptors', z=23) + ld(180, 160, 296, 246) + L(640, 430, 'the air is', 'start', 23) + L(640, 458, 'not moving', 'start', 23) + ld(632, 425, 470, 330) + L(20, 560, 'the smell stays down here', 'start', 23) + ld(250, 535, 396, 446)
put('expl.15.0', b)

def eyepic():
    b = tree(105, 290, 1.5) + eye(500, 300)
    b += f'<polyline points="105,178 358,300 640,374" fill="none" stroke="#f2a516" stroke-width="5"/><polyline points="105,410 358,300 640,226" fill="none" stroke="#2f7fb5" stroke-width="5"/>' + tree(634, 300, .72, 180)
    b += L(310, 130, 'pupil', z=24) + ld(312, 142, 354, 286) + L(430, 540, 'lens', z=24) + ld(428, 514, 392, 350) + L(640, 90, 'retina', z=25) + ld(640, 100, 606, 184) + L(715, 440, 'nerve to', z=23) + L(715, 468, 'the brain', z=23) + L(105, 500, 'tree', z=24)
    return b
put('expl.17', eyepic()); put('term.18', eyepic())
b = rect(40, 420, 720, 40, '#f4b6c6', 6)
for i in range(6): b += rect(75 + i * 48, 170, 30, 250, '#d5d8e6', 14)
for i, f in enumerate((RED, GREEN, '#4a8fe0')): b += poly([(450 + i * 95, 420), (490 + i * 95, 230), (530 + i * 95, 420)], f)
put('expl.17.0', b + L(210, 110, 'rods', z=32) + L(590, 110, 'cones', z=32) + L(210, 510, 'work in dim light,', z=24) + L(210, 540, 'cannot tell colours', z=24) + L(590, 510, 'need bright light,', z=24) + L(590, 540, 'tell colours apart', z=24))
def mangoB(x, y, s, f, lf, dt=True, op=1): return f'<g opacity="{op}">' + g(el(0, 0, 80, 98, f, 18) + el(50, -112, 38, 16, lf, -25) + (dot(0, 0, 8) if dt else ''), x, y, s) + '</g>'
put('expl.18', rect(50, 90, 320, 400, '#fff', 6) + mangoB(205, 305, 1.25, '#2f6fe0', '#f283b0') + rect(430, 90, 320, 400, '#fff', 6) + mangoB(585, 305, 1.25, '#f8e58a', '#bfe5b0', False, .75) + L(210, 540, 'stare at this', z=25) + L(590, 540, 'blank paper: what you see', z=25))
def bars(x, hs, t, u, f):
    b = thin(x, 400, x + 300, 400)
    for i, (h, c) in enumerate(zip(hs, (RED, GREEN, '#4a8fe0'))): b += rect(x + 25 + i * 92, 400 - h, 66, h, c, 4) + L(x + 58 + i * 92, 432, ('red', 'green', 'blue')[i], z=23)
    return b + L(x + 150, 70, t, z=25) + circ(x + 75, 505, 30, f) + L(x + 120, 514, u, 'start', 25)
put('expl.18.0', bars(60, (250, 250, 250), 'fresh cones', 'you see white', '#fff') + bars(440, (250, 250, 110), 'after staring at blue', 'you see yellow', '#f8e04a') + L(400, 575, 'how strongly each kind of cone answers', z=23))

# flashcards
b = circ(150, 130, 46, YEL) + RD + red('M195,170 L330,265') + L(150, 60, 'light', z=25) + tube('M360,285 L470,330', 24, BLUE) + el(540, 360, 100, 72, BLUE) + circ(545, 362, 28, PUR) + tube('M635,390 Q690,410 770,400', 14, '#ffe9a0') + sparks([(665, 401), (705, 407), (745, 404)], 15)
put('term.5', b + L(520, 250, 'receptor cell', z=26) + L(690, 470, 'electric signal', z=25) + ld(700, 444, 705, 420))
put('term.12', circ(290, 300, 150, '#bfe3f5') + path('M160,300 C160,205 255,165 330,183 C425,210 435,355 340,400 C255,430 210,355 247,298 C275,255 352,272 338,320 C326,350 292,338 296,320', w=8) + circ(610, 300, 145, '#8cc152') + el(560, 250, 34, 20, '#b6dc88', -30) + L(290, 510, 'cochlea', z=30) + L(610, 510, 'a green pea', z=30) + L(440, 80, 'both drawn much bigger than they are', z=24))

# covers that gave a result away
put('flow.a5', rect(60, 110, 310, 380, '#fff', 6) + mangoB(210, 320, 1.2, '#2f6fe0', '#f283b0') + rect(430, 110, 310, 380, '#fff', 6) + qm(585, 335, 110))
def tester(x, y, gap, w=230, rot=0): return g(rect(-w / 2, -22, w, 44, '#b9854f', 5) + ''.join(poly([(k - 6, 22), (k + 6, 22), (k + 5, 70), (k - 5, 70)], '#f0cf8c') for k in (-gap / 2, gap / 2)), x, y, 1, rot)
put('flow.e2', rect(-20, 400, 640, 90, SK, 44) + tester(360, 325, 90) + L(360, 210, 'one point or two?', z=34) + L(360, 550, 'forearm', z=26))

# setup pictures
def gcard(x, y, h, t, rot, f): return g(rect(-120, -165, 240, 330, f, 14) + big(0, -120, h, 25) + t, x, y, 1, rot)
bat = g(path('M0,-10 Q-50,-70 -100,-20 Q-70,-15 -66,20 Q-40,5 -20,28 L20,28 Q40,5 66,20 Q70,-15 100,-20 Q50,-70 0,-10Z', '#5b4a86') + circ(0, 0, 24, '#5b4a86') + poly([(-20, -14), (-14, -44), (-2, -20)], '#5b4a86') + poly([(20, -14), (14, -44), (2, -20)], '#5b4a86') + dot(-8, -2, 3, '#fff') + dot(8, -2, 3, '#fff'), 0, 0)
put('setup.g1.1', gcard(220, 300, 'ANIMAL', bat + big(0, 110, 'Bat', 30), -4, PAPER) + gcard(560, 300, 'SENSE', big(0, -30, 'I squeak', 28) + big(0, 10, 'and listen', 28) + big(0, 50, 'for echoes.', 28), 4, '#e4f4f2'), '#eecb90')
b = ''
for x, n in ((170, 4), (400, 3)):
    for i in range(n): b += g(rect(-55, -75, 110, 150, '#8d6fc9' if i % 2 else '#5b9bd5', 10), x + i * 12, 300 - i * 14)
b += rect(560, 130, 200, 320, PAPER, 8) + L(660, 175, 'Score sheet', z=24) + ''.join(thin(585, 230 + i * 50, 735, 230 + i * 50, INK, 2) for i in range(4))
put('setup.g1.3', b + L(190, 440, 'your pairs', z=25) + L(425, 440, 'their pairs', z=25), '#eecb90')
put('setup.g2.1', kid(220, 250, 1.2, back=True, arms=((-68, (-120, 200), (-60, 240)), (68, (120, 200), (60, 240)))) + kid(620, 190, 1, shirt='#5b7fc4', hair='', arms=((-68, (-110, 170), (-90, 210)), (68, (110, 170), (80, 210)))) + waves(470, 390, (30, 60, 90), 140, 220) + rect(490, 390, 90, 70, '#c9d1dc', 10) + rect(484, 378, 102, 18, '#8f9bb0', 6) + '<rect x="440" y="460" width="360" height="140" fill="#d9b27a" stroke="#1f2440" stroke-width="4"/>' + L(220, 60, 'back turned, listening', z=25) + L(620, 540, 'game-master', z=25))
b = ''
for i in range(4): b += g(spoon(0, 0, .8, 90) + el(0, -4, 22, 11, '#d8eef8'), 110 + i * 150, 250) + circ(110 + i * 150, 490, 26, PAPER) + L(110 + i * 150, 499, str(i + 1), z=27)
put('setup.g2.4', b + path('M670,200 L770,200 L755,400 L685,400Z', '#e4f1f4') + path('M677,270 L763,270 L755,396 L685,396Z', BLUE, 2) + L(720, 450, 'water', z=25) + L(330, 110, 'what taste is on each spoon?', z=27))
put('setup.e1.1', kid(250, 230, 1.35, 'band') + path('M420,90 L770,90 L770,270 L500,270 L400,310 L440,270 L420,270Z', '#fff') + L(595, 165, 'I think I will taste', z=27) + L(595, 212, '. . .', z=34))
put('setup.e1.3', kid(300, 230, 1.5, 'band', mouth='flat') + tube('M390,430 Q560,470 560,250', 38, ORA) + circ(560, 240, 24, SK) + tube('M548,226 L520,205', 13, SK) + tube('M556,218 L545,190', 13, SK) + RD + red('M430,240 L500,232') + L(600, 110, 'let go!', z=34))
for k in ('setup.e1.4', 'setup.e2.3', 'setup.e3.4'): put(k, three())
b = ''
for i, (c, px) in enumerate(((.5, 40), (1, 80), (2, 160), (4, 320))):
    y = 110 + i * 110; b += rect(60, y, 480, 44, '#b9854f', 5) + ''.join(rect(k - 6, y - 42, 12, 42, '#f0cf8c', 2) for k in (110, 110 + px)) + thin(118, y - 22, 110 + px - 8, y - 22, RED, 4) + L(660, y + 30, f'{c} cm', z=28)
put('setup.e2.0', b + L(400, 560, 'two blunt points on each strip (drawn bigger)', z=24))
def four():
    b = rect(-20, 120, 260, 70, SK, 35) + el(222, 155, 14, 20, SK2) + L(120, 80, 'fingertip', z=26) + circ(208, 155, 10, RED)
    b += el(560, 165, 70, 62, SK) + ''.join(tube(f'M{510+i*32},120 L{506+i*34},50', 24, SK) for i in range(4)) + tube('M620,170 L670,130', 24, SK) + circ(560, 172, 10, RED) + L(730, 200, 'palm', z=26)
    b += rect(-20, 400, 330, 90, SK, 44) + circ(150, 445, 10, RED) + L(150, 370, 'forearm', z=26)
    return b + g(kid(0, 0, 1, back=True, hair=''), 560, 340, .8) + circ(560, 440, 10, RED) + L(700, 320, 'upper back', z=26)
put('setup.e2.1', four())
put('setup.e2.2', table(['place', '0.5 cm', '1 cm', '2 cm', '4 cm'], [[p, '', '', '', ''] for p in ('fingertip', 'palm', 'forearm', 'upper back')], 60, 90, 130, 80, 160) + L(400, 550, 'where is the first yes in each row?', z=26))
b = ''
for r, t in enumerate(('two ears', 'one ear blocked')):
    b += L(70, 150 + r * 190, t, 'start', 28) + ''.join(rect(70 + i * 83, 175 + r * 190, 74, 74, PAPER, 8) for i in range(8))
put('setup.e3.3', b + L(400, 540, 'put one bean in a box for each right answer', z=25))
put('setup.a2.3', g(el(0, 0, 90, 108, '#e8506a') + poly([(-10, 106), (10, 106), (0, 120)], '#e8506a'), 150, 250) + L(150, 430, 'balloon', z=26) + path('M300,260 L500,260 Q480,370 400,372 Q320,370 300,260Z', '#c9d1dc') + el(400, 260, 102, 20, '#e6f3fb') + mol([(370, 254), (400, 262), (430, 255), (415, 266)], '#fff', 5) + L(400, 430, 'cling film', z=26) + rect(560, 260, 210, 26, '#b9854f', 4) + rect(580, 286, 20, 100, '#b9854f', 2) + rect(730, 286, 20, 100, '#b9854f', 2) + L(665, 430, 'table', z=26) + L(400, 110, 'What did all three do?', z=32))
def ridged(x, y): return circ(x, y, 62, '#f2c14e') + ''.join(thin(x + 52 * math.cos(a), y + 52 * math.sin(a), x + 60 * math.cos(a), y + 60 * math.sin(a), INK, 2) for a in [i * math.pi / 18 for i in range(36)]) + circ(x, y, 42, '#f6d57a')
put('setup.a3.3', ridged(200, 390) + tube('M200,60 L200,290', 56, SK) + path('M182,302 Q200,324 218,302', w=3) + ridged(600, 390) + tube('M500,60 L596,280 L720,90', 76, SK) + L(200, 520, 'fingertip', z=28) + L(600, 520, 'elbow', z=28))
put('setup.a4.2', kid(330, 210, 1.4, 'open', shirt='#5b9bd5', arms=((68, (120, 200), (30, 220)),)) + qm(600, 260, 130) + L(600, 360, 'your shirt? your hair?', z=25) + L(600, 395, 'the chair you sit on?', z=25))
b = ''
for i, (n, f) in enumerate((('red', RED), ('green', GREEN), ('blue', '#4a8fe0'))): b += poly([(400 + i * 125, 400), (445 + i * 125, 190), (490 + i * 125, 400)], f) + L(445 + i * 125, 440, n, z=26)
put('setup.a5.2', rect(40, 130, 290, 330, '#fff', 6) + mangoB(180, 310, 1.05, '#2f6fe0', '#f283b0') + b + L(570, 480, 'the light each cone notices', z=24) + L(400, 80, 'which cones had to work the whole time?', z=27))
put('setup.a5.3', rect(50, 200, 200, 260, '#fff', 6) + el(400, 330, 85, 50, '#fff') + circ(400, 330, 36, '#7a5230') + dot(400, 330, 17) + brainp(650, 325, .8) + L(150, 510, 'paper', z=26) + L(400, 510, 'eye', z=26) + L(650, 510, 'brain', z=26) + L(400, 110, 'Where was the mango you saw?', z=30))
put('setup.a7.0', rect(-10, -10, 130, 530, '#e3cfa6', 0) + rect(-10, 510, 820, 100, '#c9b17a', 0) + tube('M335,370 L335,490', 32, '#4a5a8a') + tube('M390,370 L430,430 L375,450', 32, '#4a5a8a') + kid(360, 160, .9, 'open', arms=((-68, (-120, 130), (-175, 120)), (68, (120, 130), (175, 120)))) + tube('M610,370 L610,495', 36, '#3c4a6e') + tube('M665,370 L665,495', 36, '#3c4a6e') + kid(640, 130, 1, shirt='#5b7fc4', hair='', arms=((-68, (-110, 160), (-95, 120)), (68, (105, 170), (85, 220)))) + L(60, 260, 'wall', z=26) + L(400, 568, 'one foot, and a grown-up close by', z=26))
put('setup.a7.3', kid(280, 210, 1.45, 'shut', arms=((-68, (-130, 200), (-20, 210)), (68, (130, 200), (22, 190)))) + L(600, 190, 'hungry, or full?', z=30) + L(600, 280, 'thirsty?', z=30) + L(600, 370, 'toilet?', z=30))
b = jar(80, 260, '#a9744a', 150, 190) + ''.join(path(f'M{k},220 q-14,-20 0,-40 q14,-20 0,-40', col='#8f9bb0', w=6) for k in (120, 155, 190)) + rect(310, 90, 450, 420, PAPER) + table(['name', 'one word'], [['coffee', ''], ['', ''], ['', '']], 335, 150, 200, 75)
put('setup.p1.2', b + L(155, 510, 'smell it, say it', z=25) + L(535, 130, 'my notebook', z=25))
b = ''
for r, t in enumerate(('day 1', 'day 4')): b += L(60, 220 + r * 190, t, 'start', 32) + ''.join(el(235 + i * 95, 210 + r * 190, 36, 26, PAPER) for i in range(6))
put('setup.p1.4', b + L(400, 90, 'one bean for each smell you got right', z=27))
b = g(path('M0,-80 C-50,-90 -70,-20 -50,30 C-40,70 -20,90 5,80 C25,70 15,45 35,20 C60,-20 50,-75 0,-80Z', SK) + path('M0,-52 C-32,-48 -40,-5 -22,28 M8,-25 C-8,-15 -8,12 4,22', w=4), 170, 270, 1.6) + waves(330, 270, (30, 60, 90), 145, 215)
for i in range(3): b += rect(480, 70 + i * 165, 270, 140, PAPER, 10) + L(500, 105 + i * 165, f'idea {i + 1}', 'start', 25)
put('setup.c1.1', b + L(170, 470, 'the ear flap', z=25) + L(170, 500, 'collects sound', z=25))
b = rect(60, 50, 680, 500, PAPER)
for i, t in enumerate(('sugar', 'salt', 'turmeric', 'chilli powder', 'jeera', 'rice')): x = 90 + (i % 3) * 215; y = 110 + (i // 3) * 220; b += rect(x, y, 190, 130, '#fff', 8) + L(x + 95, y + 165, t, z=25)
put('setup.c2.1', b + L(400, 92, 'my plan', z=28))

# story: Arjun and Tara in the dark passage
DK = '#2a2d4a'
b = rect(-10, -10, 200, 620, '#3a3d5e', 0) + rect(620, -10, 200, 620, '#3a3d5e', 0) + rect(-10, 530, 820, 90, '#23253c', 0) + rect(655, 190, 110, 340, '#1b1d30', 4)
b += tube('M310,410 L310,540', 34, '#54597c') + tube('M355,410 L355,540', 34, '#54597c') + tube('M500,410 L500,540', 30, '#8a5a78') + tube('M545,410 L545,540', 30, '#8a5a78')
b += kid(330, 190, .95, 'shut', shirt='#b98a3c', hair='', mouth='o', arms=((-68, (-110, 180), (-85, 230)), (68, (95, 190), (100, 215)))) + kid(525, 190, .95, 'shut', shirt='#a04a68', mouth='o', arms=((-68, (-95, 190), (-100, 215)), (68, (110, 180), (85, 230)))) + waves(570, 225, (40, 62, 84), -25, 25, '#9fd3f2', 4)
b = f'<g opacity="1">{b}</g><rect width="800" height="600" fill="#15182c" opacity=".1"/>'
put('story.4', b, DK)

# worksheets
b = E + ''.join(circ(x, y, 15, RED) for x, y in ((90, 300), (300, 300), (428, 250), (490, 275), (628, 232), (752, 346)))
put('ws.ws-core.1', b)
b = head() + path('M30,470 L200,470 Q190,550 115,552 Q40,550 30,470Z', '#c9d1dc') + el(115, 470, 86, 16, '#f6e2b4') + ''.join(path(f'M{k},440 q-10,-16 0,-32', col='#8f9bb0', w=5) for k in (85, 115, 145)) + L(115, 585, 'hot payasam', z=23)
for i in range(7): b = b.replace(circ(296 + i * 16, 256 - (i in (2, 3, 4)) * 3, 8, YEL), '')
put('ws.ws-core.14', b)
b = ''
for i, t in enumerate(('as you see it', 'as a dog smells it', 'as a fly tastes it')): b += rect(20 + i * 258, 110, 244, 350, '#fff', 10) + L(142 + i * 258, 510, t, z=24) + g(path('M0,-60 C60,-70 75,10 40,55 C10,90 -50,70 -58,15 C-64,-30 -40,-58 0,-60Z', '#fff') + path('M0,-60 L6,-84', w=5), 142 + i * 258, 300)
put('ws.ws-challenge.12', b)
b = ''
for x, t in ((60, 'my list'), (430, 'your list')): b += rect(x, 110, 310, 380, PAPER) + L(x + 155, 155, t, z=27) + ''.join(thin(x + 30, 210 + i * 50, x + 280, 210 + i * 50, INK, 2) for i in range(5))
put('setup.a1.2', b + L(400, 550, 'what did only one of us notice?', z=27))
b = rect(600, 40, 170, 520, PINK, 24) + brainp(685, 270, .55) + L(685, 380, 'brain', z=28) + RD
for i, (x, o) in enumerate((('light', 'eye'), ('sound', 'ear'), ('smell', 'nose'), ('sugar', 'tongue'), ('a push', 'skin'))):
    y = 85 + i * 105; b += L(75, y + 9, x, z=27) + red(f'M140,{y} L184,{y}', 5) + rect(205, y - 32, 130, 64, '#cfe9f7', 12) + L(270, y + 9, o, z=27) + thin(336, y, 598, y, '#b07b00', 5) + sparks([(385, y), (455, y), (525, y)], 16)
put('expl.1', b + L(460, 585, 'the same kind of signal from all five', z=23))
b = mango(100, 280, 1.5) + RD + red('M185,290 L235,290', 6) + sparks([(275, 290), (325, 290), (375, 290)], 18) + brainp(510, 290, .7) + red('M610,290 L655,290', 6) + qm(715, 322, 110)
put('expl.23', b + L(325, 240, 'signals', z=26) + L(100, 420, 'a mango', z=26) + L(510, 400, 'brain', z=26) + L(400, 510, 'How do signals become yellow and sweet?', z=28))
b = ''.join(rect(18 + i * 259, 90, 246, 420, PAPER, 16) for i in range(3)) + g(bat, 141, 240, 1) + waves(141, 290, (30, 55), 50, 130)
b += mango(400, 330, 1.1) + g(el(-38, -26, 40, 13, '#d8eef8', 24) + el(38, -26, 40, 13, '#d8eef8', -24) + el(0, 0, 22, 30, '#4a4f6a') + circ(0, -36, 17, '#4a4f6a') + dot(-8, -40, 6, RED) + dot(8, -40, 6, RED) + ''.join(path(f'M{k*18},{y} l{k*16},18', w=3) for k in (-1, 1) for y in (0, 12, 22)), 395, 232, .9)
b += tube('M560,350 Q600,380 620,330 Q640,280 680,310 Q700,325 715,262', 26, GREEN) + el(716, 245, 25, 31, GREEN) + dot(707, 234, 4) + dot(725, 234, 4) + dot(705, 250, 3, RED) + dot(727, 250, 3, RED) + path('M716,276 L716,294 l-7,9 M716,294 l7,9', w=3, col=RED)
for i, (t, u, v) in enumerate((('a bat', 'hears echoes from', 'squeaks'), ('a fly', 'tastes with', 'their feet'), ('a pit viper', 'notices warmth', 'in the dark'))): b += L(141 + i * 259, 138, t, z=27) + L(141 + i * 259, 445, u, z=23) + L(141 + i * 259, 475, v, z=23)
put('intro', b)
# redrawn: steps and covers that gave the answer away, or hands that floated
arm = lambda d, f=ORA, w=30: tube(d, w, f)
b = rect(130, 330, 620, 30, '#dba860', 6) + rect(170, 360, 26, 190, '#b9854f', 2) + rect(690, 360, 26, 190, '#b9854f', 2)
adult = arm('M640,255 Q585,262 570,278', '#8d6fc9', 24) + circ(566, 284, 15, SK) + g(rect(-44, -7, 78, 14, '#d9402f', 3) + poly([(34, -7), (54, 0), (34, 7)], '#fffdf5'), 560, 290, 1, 100)
put('setup.a2.2', tube('M70,440 L70,560', 32, '#4a5a8a') + tube('M108,440 L108,560', 32, '#4a5a8a') + b + tube('M88,420 Q86,330 180,300', 66, ORA) + g(kid(0, 0, .8, hair='', shirt=ORA).replace(rect(-75, 78, 150, 190, ORA, 38), ''), 268, 276, 1, 90) + g(kid(0, 0, .8, shirt='#8d6fc9'), 672, 130) + b[:b.index('<rect', 9)] + adult
    + L(300, 180, 'one ear flat on the table', z=27) + L(430, 440, 'a gentle tap at the far end', z=27))
phone = rect(-46, -84, 92, 168, '#2d3250', 12) + rect(-37, -70, 74, 128, '#9fd3f2', 4) + path('M-10,14 L-10,-32 L16,-38 L16,8', 'none', 5) + el(-17, 15, 9, 7, INK) + el(9, 9, 9, 7, INK)
grains = ''.join(dot(x, y, 4, '#fff').replace('/>', f' stroke="{INK}" stroke-width="1.5"/>') for x, y in ((-60, 2), (-34, -6), (-12, 4), (8, -8), (30, 3), (54, -3), (-46, 10), (18, 12)))
put('flow.a2', rect(-10, 450, 820, 160, '#dba860', 0) + el(140, 250, 82, 104, '#f28aa8') + poly([(140, 352), (126, 376), (154, 376)], '#f28aa8') + path('M140,376 q-14,40 4,74', w=3) + path('M100,200 q8,-26 30,-32', w=5, col='#fff') + g(phone, 300, 366) + path('M400,366 Q404,470 470,472 L530,472 Q596,470 600,366 Z', '#c9d1dc') + el(500, 366, 100, 26, '#e4f1f8') + g(grains, 500, 365)
    + el(700, 448, 84, 17, '#c9d1dc') + tube('M650,440 L758,300', 11, '#8f9bb0') + el(648, 440, 26, 16, '#c9d1dc', -20) + L(140, 530, 'balloon', z=27) + L(300, 530, 'phone', z=27) + L(500, 530, 'grains on film', z=27) + L(700, 530, 'steel plate', z=27) + L(400, 70, 'How can you feel a sound?', z=34))
foot = lambda x: el(x, 545, 26, 11, '#cbb98f')
put('flow.c1', rect(-10, 500, 820, 110, '#e3d4ae', 0) + tube('M95,400 L95,515', 32, '#4a5a8a') + tube('M145,400 L145,515', 32, '#4a5a8a') + g(kid(0, 0, .95, shirt='#5b7fc4', hair='', mouth='o', arms=((-68, (-100, 160), (-84, 220)), (68, (100, 160), (84, 220)))), 120, 190) + tube('M640,410 L634,515', 32, '#4a5a8a') + tube('M690,410 L696,515', 32, '#4a5a8a')
    + g(kid(0, 0, .95, mouth='flat', arms=((-68, (-104, 160), (-84, 225)), (68, (104, 160), (84, 225)), ), over=path('M-34,-16 L-12,-8 M34,-16 L12,-8', w=5)), 655, 200, 1, -9) + waves(190, 224, (20, 38), -30, 30, '#8fb6cf', 4) + ''.join(foot(x) for x in range(250, 580, 62)) + qm(560, 130, 90) + L(385, 300, 'a whisper, far away', z=28))
tin = lambda x: rect(x - 48, 372, 96, 108, '#c9d1dc', 8) + rect(x - 54, 352, 108, 28, '#e4e9ef', 6) + path(f'M{x-32},394 L{x-32},462', w=5, col='#fff')
put('flow.c2', g(kid(0, 0, 1.05, 'band', mouth='flat', arms=((-68, (-130, 130), (-128, 176)), (68, (130, 130), (128, 176)))), 400, 150) + rect(-10, 478, 820, 130, '#dba860', 0) + ''.join(tin(75 + k * 130) for k in range(6)) + circ(266, 340, 18, SK) + circ(534, 340, 18, SK) + L(400, 555, 'Six jars, all alike. Which one has the sugar?', z=30))
put('setup.e1.2', g(kid(0, 0, 1.55, 'band', mouth='o'), 420, 210) + arm('M-20,470 Q120,440 205,356', '#5b7fc4', 44) + tube('M222,334 L372,284', 10, '#c9d1dc') + el(392, 277, 26, 15, '#dfe5ee', -18) + el(392, 272, 17, 7, '#fff', -18) + circ(216, 340, 27, '#8a5a3c') + tube('M226,322 L244,326', 11, '#8a5a3c')
    + arm('M526,410 Q660,470 628,350 Q600,280 492,262', ORA, 42) + circ(478, 256, 25, SK) + tube('M462,246 L433,229', 14, SK) + tube('M464,262 L433,249', 14, SK) + L(130, 250, 'a little sugar', z=28) + L(640, 190, 'nose pinched', z=28))
put('setup.e3.2', g(kid(0, 0, 1.45, 'band', mouth='flat', arms=((-68, (-150, 130), (-190, 20)),)), 400, 215) + circ(486, 222, 15, '#fff') + circ(500, 212, 12, '#fff') + circ(500, 232, 12, '#fff') + arm('M500,380 Q640,400 548,292', ORA, 40) + g(rect(-26, -36, 52, 70, SK, 20) + ''.join(tube(f'M{-17+i*11.5},-34 L{-19+i*13},-76', 9, SK) for i in range(4)) + tube('M-22,10 L-44,-12', 11, SK), 526, 246, 1, -14)
    + ld(590, 150, 494, 222) + L(660, 110, 'cotton at the', z=28) + L(660, 144, 'opening, not inside', z=28) + L(675, 470, 'palm flat on it', z=28) + L(110, 200, 'point', z=28))
pen = lambda f: rect(-95, -12, 165, 24, f, 3) + poly([(70, -12), (104, 0), (70, 12)], '#f6ddb0') + poly([(92, -4), (104, 0), (92, 4)], INK)
put('setup.a6.1', g(kid(0, 0, 1.5, 'one', mouth='flat'), 200, 210) + g(pen('#f2b632'), 445, 330) + arm('M282,372 Q310,420 362,346', ORA, 40) + circ(376, 334, 26, SK) + g(pen('#4fb3a8'), 640, 205, 1, 90) + arm('M830,250 Q740,240 668,180', '#8d6fc9', 40) + circ(648, 168, 26, '#8a5a3c') + L(430, 100, 'one eye shut', z=30) + L(560, 480, 'Touch the two tips together.', z=28) + L(560, 520, '5 more times', z=28))
IN = [(lambda: ''.join(g(el(0, 0, 11, 4, '#a07a3a'), x, y, 1, r) for x, y, r in ((-28, 0, 20), (-8, -4, -30), (12, 2, 10), (30, -2, 50), (-16, -14, 70), (6, -16, -10), (22, -14, 30)))), (lambda: ''.join(g(rect(-3, -14, 6, 26, '#5e3a24', 2) + circ(0, -16, 7, '#7a4b2a'), x, 0, 1, r) for x, r in ((-28, -20), (-10, 15), (10, -10), (28, 25)))),
      (lambda: el(-4, 0, 36, 17, '#d9b46a') + el(-4, -2, 26, 10, '#f3dfa0')), (lambda: ''.join(el(x, y, 17, 9, GREEN, r) for x, y, r in ((-22, 2, 20), (4, 4, -20), (26, -2, 30), (-8, -12, -30), (16, -16, 10)))), (lambda: ''.join(el(x, y, 10, 7, '#5b3420', r) for x, y, r in ((-28, 4, 20), (-8, 4, -20), (12, 4, 20), (30, 4, 0), (-18, -8, 40), (2, -8, 0), (22, -8, -30)))), (lambda: path('M-36,-10 Q0,26 36,-10 L26,-20 Q0,6 -26,-20 Z', '#f6d32d'))]
put('flow.p1', rect(-10, 330, 820, 280, '#e6cfa0', 0) + ''.join(rect(18 + k * 130, 170, 112, 160, '#e4f1f4', 12) + rect(12 + k * 130, 148, 124, 28, '#8f9bb0', 6) + g(IN[k](), 74 + k * 130, 304) + rect(48 + k * 130, 352, 52, 52, '#ffe9a8', 4) + L(74 + k * 130, 390, str(k + 1), z=34) for k in range(6))
    + ''.join(L(74 + k * 130, 442 + (0 if k % 2 == 0 else 36), t, z=26) for k, t in enumerate(('jeera', 'laung', 'ginger', 'curry leaves', 'coffee', 'lemon peel'))) + L(400, 90, 'Can your nose get better with practice?', z=32) + L(400, 560, 'the number goes under each jar', z=27))

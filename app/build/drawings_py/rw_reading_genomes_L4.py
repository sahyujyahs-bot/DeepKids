"""The pictures of sci.genetics.reading-genomes.L4: the opening, the cards, every step and the flashcards that needed a new one.
python3 app/build/drawings_py/rw_reading_genomes_L4.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: one blue block = one GATA, yellow = from the egg cell, blue = from the sperm cell."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed, thin, wl
from l5_two_strands import big
O = sys.argv[1]
COL = {'A': '#e8593b', 'T': '#4aa3df', 'G': '#7ab648', 'C': '#f6c744'}
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
TEAL, RED, GREEN, GREY, W, SKIN, NUC, CELL = '#0f766e', '#d23c2a', '#2e9e5b', '#c9ced8', '#ffffff', '#c98d63', '#c9a6e0', '#fde3c4'
EGG, SP, ORG, PUR, SIDE = '#f6c744', '#7cc4ee', '#f2913d', '#a678d8', '#4d4660'
def save(keys, title, body, foot=None):
    t = big(400, 52, title, 34 if len(title) < 40 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 24, TEAL) if foot else ''
    for k in keys.split(): open(f'{O}/{k}.svg', 'w').write(wrap(t + body + f))
def ar(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def L(x, y, c, w=40, h=46, fs=27): return rect(x, y, w, h, COL[c], 5) + big(x + w / 2, y + h / 2 + fs * .36, c, fs)
def tick(x, y, s=1): return f'<path d="M{x - 18 * s},{y} L{x - 5 * s},{y + 14 * s} L{x + 20 * s},{y - 16 * s}" fill="none" stroke="{GREEN}" stroke-width="{9 * s}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, s=1): return thin(x - 15 * s, y - 15 * s, x + 15 * s, y + 15 * s, RED, 8 * s) + thin(x - 15 * s, y + 15 * s, x + 15 * s, y - 15 * s, RED, 8 * s)
def ring(x, y, rx, ry=None, col=RED, w=5): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry or rx}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def gata(x, y, n, w=58, h=46, f=SP, num=False, fs=18): return ''.join(rect(x + k * w, y, w, h, f, 4) + big(x + k * w + w / 2, y + h / 2 + 7, 'GATA', fs) + (big(x + k * w + w / 2, y + h + 27, str(k + 1), 23) if num else '') for k in range(n))
def blocks(x, y, n, f, w=20, h=34): return ''.join(rect(x + k * w, y, w, h, f, 2) for k in range(n))
def cell(x, y, r=60, f=CELL): return circ(x, y, r, f) + circ(x, y, r * .38, NUC)
def sperm(x, y, s=1, f=SP): return wl([(x - 24 * s - t * 4 * s, y + 9 * s * math.sin(t * .8)) for t in range(18)], INK, 5 * s) + el(x, y, 30 * s, 19 * s, f)
def helix(cx, y0, y1, amp=52, period=190, w=12):
    b, n, c = '', int((y1 - y0) / 24), 'ATGCCGTAATGC'
    for k in range(n):
        y = y0 + 12 + k * 24; x = amp * math.sin((y - y0) / period * 2 * math.pi)
        if abs(x) > 14: a, m = c[k % 12], PAIR[c[k % 12]]; b += thin(cx - x, y, cx, y, COL[a], 9) + thin(cx, y, cx + x, y, COL[m], 9)
    for s in (1, -1): b += wl([(cx + s * amp * math.sin((y - y0) / period * 2 * math.pi), y) for y in range(y0, y1 + 1, 6)], SIDE, w)
    return b
def ladder(x, y, seq, dy=52, gap=170):
    b = thin(x, y - 20, x, y + len(seq) * dy, SIDE, 14) + thin(x + gap, y - 20, x + gap, y + len(seq) * dy, SIDE, 14)
    for k, c in enumerate(seq): b += L(x + 7, y + k * dy, c, gap / 2 - 7, 40) + L(x + gap / 2, y + k * dy, PAIR[c], gap / 2 - 7, 40)
    return b
def man(x, y, s=1, f='#7f8fb5', skin=SKIN): return rect(x - 22 * s, y, 44 * s, 66 * s, f, 16 * s) + circ(x, y - 20 * s, 20 * s, skin) + rect(x - 18 * s, y + 62 * s, 15 * s, 46 * s, '#4a4f66', 5) + rect(x + 3 * s, y + 62 * s, 15 * s, 46 * s, '#4a4f66', 5)
def girl(x, y, s=1, f='#e58fb1'): # a child with two plaits
    return thin(x - 24 * s, y - 24 * s, x - 30 * s, y + 20 * s, '#2a2130', 9 * s) + thin(x + 24 * s, y - 24 * s, x + 30 * s, y + 20 * s, '#2a2130', 9 * s) + rect(x - 20 * s, y + 80 * s, 14 * s, 42 * s, SKIN, 5) + rect(x + 6 * s, y + 80 * s, 14 * s, 42 * s, SKIN, 5) + path(f'M{x - 18 * s},{y} L{x + 18 * s},{y} L{x + 38 * s},{y + 86 * s} L{x - 38 * s},{y + 86 * s}Z', f) + circ(x, y - 24 * s, 26 * s, SKIN) + f'<path d="M{x - 27 * s},{y - 24 * s} A{27 * s},{27 * s} 0 0 1 {x + 27 * s},{y - 24 * s} Q{x},{y - 50 * s} {x - 27 * s},{y - 24 * s}Z" fill="#2a2130"/>' + dot(x - 9 * s, y - 20 * s, 3 * s) + dot(x + 9 * s, y - 20 * s, 3 * s)
def slip(x, y, w, head, rows, mark=None, f=W, fs=30, rh=52):
    b = rect(x, y, w, 62 + rh * len(rows), f, 8) + big(x + w / 2, y + 40, head, 26)
    for k, r in enumerate(rows):
        yy = y + 62 + rh * k + rh * .62
        b += (rect(x + 8, yy - 33, w - 16, 44, '#ffd9d2', 6, 'style="stroke:none"') if k == mark else '') + big(x + w / 2, yy, r, fs, RED if k == mark else INK)
    return b
def tumbler(x, y, s=1): return path(f'M{x - 60 * s},{y} L{x + 60 * s},{y} L{x + 46 * s},{y + 180 * s} L{x - 46 * s},{y + 180 * s}Z', GREY) + el(x, y, 60 * s, 13 * s, '#e8ebf0') + thin(x - 34 * s, y + 30 * s, x - 27 * s, y + 150 * s, W, 6 * s)
def die(x, y, n, s=70):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}
    return rect(x - s / 2, y - s / 2, s, s, W, s * .18) + ''.join(dot(x + a * s * .26, y + b * s * .26, s * .085) for a, b in P[n])
def swab(x, y, x2, y2, r=15): a = math.degrees(math.atan2(y2 - y, x2 - x)); return thin(x, y, x2, y2, INK, 12) + thin(x, y, x2, y2, '#e9d2a8', 7) + el(x, y, r * 1.9, r, W, a)
def hand(x, y, rot=0, s=1, f=SKIN): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-34, 0, 68, 74, f, 20) + ''.join(rect(dx, -h + 20, 17, h, f, 8) for dx, h in ((-34, 62), (-17, 76), (0, 78), (17, 66))) + f'<g transform="translate(-30 44) rotate(-50)">{rect(-9, -56, 18, 60, f, 9)}</g></g>'
def mini(x, y, w=34, a='#4aa3df', b='#e8593b'): return rect(x, y, w, 9, a, 2, 'style="stroke-width:2"') + rect(x, y + 11, w, 9, b, 2, 'style="stroke-width:2"')

# ---------- the opening
b = tumbler(140, 250) + ring(185, 246, 26, 20, INK, 4) + dashed([(205, 232), (300, 165)]) + dashed([(205, 262), (300, 385)]) + circ(385, 275, 125, '#eef1f6')
for x, y in ((335, 225), (420, 205), (375, 290), (450, 300), (350, 355)): b += el(x, y, 30, 24, '#f7c9b0') + circ(x, y, 9, NUC)
b += big(140, 480, 'steel tumbler', 26) + big(385, 440, 'five cells on the rim,', 25) + big(385, 470, 'made much bigger', 25) + ar(522, 275, 578, 275) + slip(592, 130, 170, 'the list', ['8, 11', '14, 15', '9, 9', '29, 31', '…'])
save('hook', '', b)
b = cell(200, 300, 150) + big(200, 490, 'one cell', 28) + big(200, 110, 'the nucleus', 26) + thin(200, 120, 200, 246, INK, 3)
b += wl([(252 + t * 2.1, 300 + 16 * math.sin(t / 7)) for t in range(0, 118)], SIDE, 5) + big(390, 262, 'DNA', 28) + ring(505, 300, 24, 24, INK, 4) + dashed([(522, 282), (600, 130)]) + dashed([(522, 318), (600, 480)]) + helix(665, 110, 500, 56, 195) + big(665, 545, 'the same thread,', 25) + big(665, 573, 'made much bigger', 25)
save('intro.0', 'The DNA is inside the nucleus', b)

# ---------- cards
b = helix(170, 100, 500, 60, 200) + big(170, 548, 'twisted', 27) + ar(270, 300, 375, 300) + ladder(430, 120, 'GATTACA') + big(515, 548, 'untwisted', 27)
b += big(700, 150, 'one rung:', 25) + big(700, 182, 'two bases', 25) + thin(640, 148, 608, 142, INK, 3)
save('expl.0.0', 'DNA is a twisted ladder', b)
b = ''
random.seed(4)
for k in range(44): b += rect(30 + k * 16.8, 200 - (k * 7) % 22, 16.8, 120 + (k * 7) % 22, ['#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#b48ae0'][(k * 3) % 5], 2, 'style="stroke-width:2.5"')
b += rect(20, 320, 760, 16, '#a9763f', 3) + big(400, 130, '2,000 books full of letters', 30)
for k in range(4):
    x = 32 + k * 186; b += rect(x, 395, 178, 74, '#d9622b', 12) + ''.join(rect(x + 14 + j * 38, 408, 30, 24, '#dff0fa', 4) for j in range(4)) + circ(x + 42, 472, 15, '#4a4f66') + circ(x + 136, 472, 15, '#4a4f66')
b += big(400, 540, 'about 50 metres, as long as four buses', 28) + big(400, 572, '(only some of the books are drawn)', 23)
save('expl.0.1', 'If your genome were printed', b)
s1 = 'GATCCATTGACA'; b = ''
for y, n, s in ((170, 'you', s1), (350, 'your neighbour', s1[:5] + 'G' + s1[6:])):
    b += big(60, y - 18, n, 28, INK, 'start') + ''.join(L(60 + k * 57, y, c, 52, 62, 32) for k, c in enumerate(s))
b += ring(60 + 5 * 57 + 26, 201, 40, 46) + ring(60 + 5 * 57 + 26, 381, 40, 46) + thin(371, 430, 371, 480, RED, 4) + big(371, 515, 'a variant: here the letters are different', 27, RED)
save('expl.1.0 term.5', 'The same place in two people', b)
b = big(30, 150, 'one copy: 8 times', 27, INK, 'start') + rect(8, 180, 30, 30, GREY, 3) + gata(38, 170, 8, 64, 50, num=True, fs=20) + rect(38 + 512, 180, 30, 30, GREY, 3)
b += big(30, 335, 'another copy: 11 times', 27, INK, 'start') + rect(8, 365, 30, 30, GREY, 3) + gata(38, 355, 11, 64, 50, num=True, fs=20) + rect(38 + 704, 365, 30, 30, GREY, 3)
save('expl.2.0 term.7', 'The same word, again and again', b, 'The repeat count: 8 in one, 11 in the other')
b = gata(60, 230, 4, 170, 100, fs=46) + ''.join(big(145 + k * 170, 375, str(k + 1), 30) for k in range(4))
save('term.6', 'The same word, one right behind the other', b, 'GATA, four times in a row')
b = circ(150, 170, 62, '#fdeebb') + circ(150, 170, 22, NUC) + big(150, 268, 'egg cell', 26) + blocks(270, 152, 8, EGG, 34, 40) + big(660, 182, '8 times', 28)
b += sperm(160, 350, 1.1) + big(150, 405, 'sperm cell', 26) + blocks(270, 332, 11, SP, 34, 40) + big(715, 362, '11 times', 28) + rect(300, 440, 200, 74, W, 10) + big(400, 490, '8, 11', 42) + big(400, 552, 'your pair at this place', 27)
save('expl.3.0', 'One copy from each', b)
b = ''.join(man(85 + k * 70, 230, 1.15, ORG if k == 3 else '#aab4c8') for k in range(10)) + rect(215, 110, 160, 56, W, 10) + big(295, 149, '8, 11', 32) + thin(295, 168, 295, 176, INK, 4)
save('expl.3.1', '1 person in 10 has this pair', b + big(400, 450, '10 people. In the whole world', 28) + big(400, 488, "it's 80 crore people.", 28))
P = ['8, 11', '14, 15', '9, 9', '29, 31', '12, 13', '6, 9', '10, 12', '16, 18', '11, 11', '13, 17', '7, 9', '15, 15', '20, 24', '8, 10', '12, 14', '17, 19', '11, 13', '9, 12', '22, 23', '10, 10']
b = rect(70, 85, 660, 470, W, 10) + ''.join(big(150 + (k // 10) * 320, 130 + (k % 10) * 44, str(k + 1), 24, '#7a8296') + big(260 + (k // 10) * 320, 131 + (k % 10) * 44, p, 31) for k, p in enumerate(P)) + thin(400, 105, 400, 535, GREY, 3)
save('expl.4.0', 'A DNA profile (made up)', b)
def crowd(x, y, n, cols, sp, r, last=ORG): return ''.join(dot(x + (k % cols) * sp, y + (k // cols) * sp, r, last if k == n - 1 else '#3f5fa8') for k in range(n))
b = crowd(20, 130, 1000, 25, 9.6, 3.5) + crowd(345, 190, 100, 10, 15, 5.5) + crowd(560, 225, 10, 5, 22, 8) + circ(745, 240, 15, ORG)
b += ''.join(big(x, 560, t, 32) for x, t in ((135, '1,000'), (412, '100'), (604, '10'), (745, '1'))) + ''.join(ar(x - 22, 300, x + 22, 300) + big(x, 375, 'place', 24) + big(x, 402, n, 26) for x, n in ((305, '1'), (522, '2'), (686, '3')))
save('expl.5.0', 'Only 1 in 10 stays at each place', b)
def ball(x, y, f='#f7c9b0'): return ''.join(circ(x + dx, y + dy, 17, f) for dx, dy in ((-16, -14), (16, -14), (0, 14), (-28, 12), (28, 12), (0, -32)))
b = cell(110, 290, 58) + big(110, 385, 'one cell', 26) + ar(180, 260, 260, 190) + ar(180, 320, 260, 400) + ball(320, 185) + ball(320, 415) + ar(385, 185, 445, 185) + ar(385, 415, 445, 415) + girl(510, 160, 1.05) + girl(510, 390, 1.05)
b += ''.join(rect(590, y, 170, 120, W, 8) + big(675, y + 50, '8, 11', 30) + big(675, y + 94, '14, 15', 30) for y in (125, 355))
save('expl.5.1 term.15', 'Identical twins begin as one cell', b, 'The same numbers on both lists')
# the cheek
b = path('M640,560 L640,300 Q650,110 450,110 Q310,110 285,230 L245,318 Q244,334 274,338 L268,362 L400,392 L275,410 L282,436 Q276,500 340,506 L440,500 L446,560Z', SKIN)
b += path('M650,420 Q700,90 450,84 Q340,84 300,180 Q400,150 480,210 L500,300 Q560,290 560,350 L580,420Z', '#2a2130') + el(524, 335, 20, 30, SKIN) + el(338, 255, 13, 9, W) + dot(334, 255, 6) + thin(318, 226, 362, 222, '#2a2130', 7) + path('M270,364 Q340,330 420,390 Q340,425 276,408Z', '#8c2f2a')
b += swab(388, 384, 80, 452, 13) + rect(40, 430, 70, 48, '#9fd0e8', 16) + big(120, 520, 'swab', 27) + ring(388, 384, 36, 30, INK, 4) + big(450, 450, 'the cheek', 26) + dashed([(362, 362), (176, 230)]) + circ(125, 165, 80, W) + ''.join(el(x, y, 22, 17, '#f7c9b0') + circ(x, y, 7, NUC) for x, y in ((95, 140), (150, 155), (118, 200))) + big(130, 275, 'cells on the', 25) + big(130, 304, 'cotton', 25)
save('expl.6.0 term.45', '', b)
# one round of PCR
def strand(x, y, seq, up=True, dx=27, new=None, h=30):
    o = thin(x - 6, y, x + len(seq) * dx + 2, y, SIDE, 9); return o + ''.join(rect(x + k * dx, y + 4 if up else y - 4 - h, dx - 3, h, PUR if new and k in new else COL[c], 3, 'style="stroke-width:2"') for k, c in enumerate(seq))
q = 'GATTACAG'; r = ''.join(PAIR[c] for c in q)
def dbl(x, y, n1=(), n2=()): return strand(x, y, q, True, new=n1) + strand(x, y + 74, r, False, new=n2)
b = dbl(30, 130) + ar(150, 222, 150, 262) + strand(30, 285, q) + strand(30, 440, r, False) + big(150, 510, '1. Hot: the two', 25) + big(150, 540, 'sides come apart', 25)
b += strand(290, 285, q) + strand(290 + 135, 359, r[5:], False, new=(0, 1, 2)) + strand(290, 440, r, False) + strand(290, 366, q[:3], True, new=(0, 1, 2)) + big(405, 510, '2. Cooler:', 25) + big(405, 540, 'primers stick on', 25) + big(405, 240, 'primer = purple', 24, '#7a45b0')
b += dbl(555, 210, (), (5, 6, 7)) + dbl(555, 366, (0, 1, 2), ()) + big(660, 510, '3. The missing', 25) + big(660, 540, 'letters go in', 25) + big(660, 175, 'two ladders', 26)
save('expl.6.1', 'One round of PCR', b)
save('term.17', 'An enzyme at work', strand(90, 200, 'GATTACAGGCTA', dx=52, h=70) + strand(90, 358, 'CTAATG', False, dx=52, h=70) + circ(455, 300, 74, '#8fd0c6') + big(455, 310, 'enzyme', 30) + ar(545, 300, 680, 300) + big(200, 420, 'letters already put in', 26) + big(600, 420, 'still to do', 26), 'This enzyme fills in the other side of the ladder')
b = strand(90, 230, 'GATTACAGGCTA', dx=52, h=70) + strand(90 + 9 * 52, 388, 'CGA', False, new=(0, 1, 2), dx=52, h=70) + ar(540, 340, 440, 340, PUR) + big(640, 440, 'the primer', 30, '#7a45b0') + big(290, 348, 'copying starts here', 26)
save('term.46', 'A primer marks the start', b)
b = ''
for k, (n, lab) in enumerate(((1, 'start'), (2, 'round 1'), (4, 'round 2'), (8, 'round 3'), (16, 'round 4'))):
    y = 115 + k * 90; b += big(100, y + 22, lab, 27) + ''.join(mini(180 + j * 35, y, 30) for j in range(n)) + big(765, y + 24, str(n), 30, TEAL)
save('expl.6.2 term.16', 'The copies double in every round', b, 'After 30 rounds: more than 100 crore')
b = path('M70,190 L730,190 L730,350 L70,350Z', '#dff3ee') + ''.join(dot(random.randint(85, 715), random.randint(205, 335), 5, '#9fd6c9') for _ in range(190)) + circ(40, 270, 26, '#9bd0f5') + big(40, 281, '–', 34) + circ(760, 270, 26, '#ffd84a') + big(760, 282, '+', 34)
for x, y, n in ((470, 230, 8), (540, 300, 8), (120, 225, 11), (180, 295, 11)): b += blocks(x, y, n, SP, 13, 24) + ar(x + n * 13 + 8, y + 12, x + n * 13 + 46, y + 12, INK, 5)
b += big(230, 405, '11 repeats: slower', 27) + big(580, 405, '8 repeats: faster', 27) + big(400, 150, 'a tube with jelly', 27) + big(400, 480, 'The dots are the jelly. Not to scale.', 24)
save('expl.7.0 term.18', 'A race towards plus', b)
def peak(x, h): return f'<path d="M{x - 34},460 C{x - 12},460 {x - 12},{460 - h} {x},{460 - h} C{x + 12},{460 - h} {x + 12},460 {x + 34},460Z" fill="{SP}" stroke="{INK}" stroke-width="4"/>'
b = ar(90, 460, 730, 460) + ar(90, 460, 90, 120) + peak(300, 250) + peak(520, 250) + big(300, 185, '8 repeats', 28) + big(520, 185, '11 repeats', 28) + big(410, 505, 'time: early on the left, late on the right', 26)
save('expl.7.1', 'What the machine draws', b, 'This person has the pair 8, 11')
def trio(nm, x, a, c2, f): return rect(x, 150, 200, 210, f, 14) + big(x + 100, 200, nm, 30) + rect(x + 18, 240, 76, 76, W, 8) + big(x + 56, 290, a, 36) + rect(x + 106, 240, 76, 76, W, 8) + big(x + 144, 290, c2, 36)
b = trio('woman', 30, '8', '11', '#f9d3c8') + trio('child', 300, '11', '14', '#fbe7a8') + trio('man', 570, '14', '9', '#cfe3f7') + thin(214, 278, 314, 278, RED, 8) + thin(486, 278, 584, 278, '#2f6fb5', 8)
b += big(230, 420, 'came with', 26, RED) + big(230, 452, 'the egg cell', 26, RED) + big(570, 420, 'came with', 26, '#2f6fb5') + big(570, 452, 'the sperm cell', 26, '#2f6fb5')
save('expl.8.0 term.19', "Where the child's two numbers came from", b)
def num(x, y, a, c2, ca, cb): return rect(x - 62, y, 60, 54, ca, 8) + big(x - 32, y + 38, a, 30) + rect(x + 2, y, 60, 54, cb, 8) + big(x + 32, y + 38, c2, 30)
b = big(250, 120, 'mother', 27) + num(250, 140, '8', '11', '#f7b894', '#fbe0a0') + big(550, 120, 'father', 27) + num(550, 140, '9', '14', '#b9dcf5', '#9bd36a') + thin(320, 168, 482, 168, INK, 4) + thin(400, 168, 400, 270, INK, 4) + thin(150, 270, 650, 270, INK, 4)
for x, a, c2, ca, cb in ((150, '11', '14', '#fbe0a0', '#9bd36a'), (400, '8', '14', '#f7b894', '#9bd36a'), (650, '8', '9', '#f7b894', '#b9dcf5')): b += thin(x, 270, x, 300, INK, 4) + girl(x, 360, .8, '#c9b6e8') + num(x, 475, a, c2, ca, cb)
save('expl.8.1', 'Three children of the same parents', b, 'The same colour means the same number from the same parent')
b = slip(90, 100, 250, 'the cup', ['1:  8, 11', '2:  14, 15', '3:  9, 9', '4:  29, 31'], 2, rh=80, fs=34) + slip(460, 100, 250, 'the person', ['1:  8, 11', '2:  14, 15', '3:  7, 12', '4:  29, 31'], 2, rh=80, fs=34)
b += tick(400, 208) + tick(400, 288) + cross(400, 368) + tick(400, 448)
save('expl.9.0', "At place 3 they're different", b, "The cells on the cup are somebody else's")
def cap(x, y, s=1): return path(f'M{x - 32 * s},{y} A{32 * s},{30 * s} 0 0 1 {x + 32 * s},{y}Z', RED) + path(f'M{x + 20 * s},{y} L{x + 62 * s},{y + 6 * s} L{x + 20 * s},{y + 10 * s}Z', '#a92a1c')
b = girl(125, 250, 1.5) + cap(125, 190, 1.35) + big(125, 490, 'you', 28) + ar(215, 300, 275, 300) + man(385, 250, 1.5, '#7ab648') + cap(385, 200, 1.1) + big(385, 490, 'your friend', 28) + ar(470, 300, 530, 300)
b += rect(570, 190, 46, 200, '#3f5fa8', 12) + rect(570, 350, 190, 56, '#3f5fa8', 12) + rect(590, 404, 20, 50, '#4a4f66', 3) + rect(722, 404, 20, 50, '#4a4f66', 3) + cap(670, 338, 1.3) + ''.join(el(x, y, 9, 7, '#ffe3c8') for x, y in ((655, 320), (675, 312), (688, 328))) + ring(672, 318, 40, 28, INK, 4) + big(695, 262, 'your cells', 25) + big(665, 490, 'a bus seat', 28)
save('expl.10.0', "Your cells travel, and you don't", b)
b = rect(30, 330, 330, 22, '#c9a06a', 4) + rect(60, 352, 18, 100, '#c9a06a', 2) + rect(312, 352, 18, 100, '#c9a06a', 2) + swab(150, 300, 290, 310, 13) + hand(235, 190, 180, 1.1) + ''.join(el(x, y, 9, 7, '#f7b894') for x, y in ((150, 298), (162, 262), (138, 238), (170, 222))) + big(195, 500, 'the factory', 28) + big(195, 532, 'a few cells fall on a swab', 24)
b += ar(385, 300, 455, 300) + rect(490, 210, 280, 130, '#e8f2f8', 12) + swab(560, 275, 730, 275, 15) + ''.join(el(x, y, 9, 7, '#f7b894') for x, y in ((552, 272), (568, 280), (560, 264))) + big(630, 500, 'the police laboratory', 28) + big(622, 532, 'the same cells are still there', 23) + big(630, 390, 'a new swab in its packet', 24)
save('expl.10.1', 'How the wrong DNA got in', b)
b = strand(60, 170, 'ACGATAGATAGATACC', dx=24, h=36) + strand(60 + 3 * 24, 252, 'TATCTATCTA'[:10], False, dx=24, h=36, new=range(10)) + big(250, 140, 'DNA from a person', 26) + big(250, 300, 'the probe (purple) sticks', 25) + big(250, 332, 'where the letters fit', 25)
b += rect(500, 120, 250, 380, '#dfe5ee', 8)
for x, ys in ((565, (160, 205, 290, 380, 440)), (685, (175, 240, 290, 345, 455))): b += ''.join(rect(x - 42, y, 84, 13, '#2a2f45', 2, 'style="stroke:none"') for y in ys)
b += big(565, 535, 'person 1', 25) + big(685, 535, 'person 2', 25) + big(625, 102, 'the X-ray film', 25) + ar(430, 250, 490, 250) + big(230, 450, 'Each dark band is a piece', 24) + big(230, 480, 'of DNA with the probe on it.', 24)
save('expl.11.0', 'A probe finds the repeats', b)
# family trees: circle = woman, square = man
def wom(x, y, f=GREY, r=24): return circ(x, y, r, f)
def mn(x, y, f=GREY, r=22): return rect(x - r, y - r, 2 * r, 2 * r, f, 4)
def tree(red=False, names=None):
    b, R = '', '#ee7a68'
    g = [(8, 120), (4, 240), (2, 360), (1, 480)]; pos = [[90 + (j + .5) * 560 / n for j in range(n)] for n, _ in g]
    for lv in range(3):
        for j, x in enumerate(pos[lv + 1]):
            x1, x2, y, y2 = pos[lv][2 * j], pos[lv][2 * j + 1], g[lv][1], g[lv + 1][1]; b += thin(x1, y, x2, y, INK, 4) + thin(x, y, x, y2, INK, 4)
    for lv in range(4):
        for j, x in enumerate(pos[lv]): b += (mn if j % 2 == 0 and lv < 3 else wom)(x, g[lv][1], R if red and j == len(pos[lv]) - 1 else ('#fbe7a8' if lv == 3 and not red else GREY))
        if red: x = pos[lv][-1]; b += ring(x + 52, g[lv][1], 15, 15, RED, 6)
    return b
leg = mn(60, 560, GREY, 14) + big(85, 569, 'man', 24, INK, 'start') + wom(170, 560, GREY, 15) + big(195, 569, 'woman', 24, INK, 'start')
b = tree(True) + big(370, 540, 'a girl', 26) + leg + ring(560, 560, 13, 13, RED, 6) + big(585, 569, 'the ring of DNA', 24, INK, 'start') + big(690, 368, 'her mother', 25) + line([(618, 360), (588, 360)], 3)
save('expl.12.0', 'The ring follows one line of mothers', b)
b = tree() + big(470, 492, 'you', 28, INK) + leg + big(600, 372, 'your parents', 25, INK, 'start')
save('term.30', 'All of these are your ancestors', b, None)
b = thin(250, 170, 550, 170, INK, 4) + thin(400, 170, 400, 250, INK, 4) + thin(220, 250, 580, 250, INK, 4) + thin(220, 250, 220, 300, INK, 4) + thin(580, 250, 580, 300, INK, 4) + thin(220, 325, 220, 420, INK, 4) + thin(580, 325, 580, 420, INK, 4)
b += mn(250, 170, '#cfe3f7', 32) + wom(550, 170, '#f9d3c8', 34) + big(400, 118, 'two of your grandparents', 27) + wom(220, 320, '#f9d3c8', 32) + mn(580, 320, '#cfe3f7', 30) + big(100, 328, 'your mother', 24) + big(700, 328, 'her brother', 24) + wom(220, 440, '#fbe7a8', 34) + mn(580, 440, '#fbe7a8', 32) + big(220, 510, 'you', 30) + big(580, 510, 'your cousin', 30)
save('term.20', 'You and a cousin are relatives', b, 'You have some of the same ancestors')
# reading a genome
full = 'ACGGATTACCTGAAGTC'; b = ''
for y, a, e in ((120, 0, 8), (200, 4, 13), (280, 9, 17)): b += ''.join(L(36 + k * 43, y, full[k], 40, 50, 27) for k in range(a, e))
b += ar(400, 350, 400, 405) + ''.join(L(36 + k * 43, 425, c, 40, 56, 28) for k, c in enumerate(full)) + big(660, 155, 'three short pieces', 27) + big(400, 525, 'the long row', 28)
b += ''.join(rect(36 + a * 43 - 4, y - 5, (e - a) * 43 + 4, 60, 'none', 6, f'style="stroke:{RED};stroke-width:4;stroke-dasharray:8 7"') for y, a, e in ((120, 4, 8), (200, 4, 8), (200, 9, 13), (280, 9, 13)))
save('expl.14.0', 'Pieces that have the same ends', b, 'Red: the same letters on two pieces')
b = ar(60, 260, 750, 260) + ''.join(circ(x, 260, 16, c) + big(x, 215, y, 32) + big(x, 310, t, 24) + big(x, 340, t2, 24) for x, y, t, t2, c in ((130, '1990', 'work', 'begins', EGG), (370, '2003', 'the first human', 'genome is read', ORG), (670, '2022', 'the last gaps', 'are filled', GREEN))) + big(250, 130, '13 years', 30, RED) + path('M140,165 Q250,120 360,165', 'none', 5, RED) + rect(190, 420, 420, 90, W, 14) + big(400, 475, 'today: about one day', 32, TEAL)
save('expl.14.1 term.34', 'Reading one human genome', b)
b = big(400, 120, 'DNA in a living cell: one very long piece', 27) + strand(60, 145, 'ATGCCGTAATTGCCATGACTGGCA'[:22], dx=31, h=26) + strand(60, 211, ''.join(PAIR[c] for c in 'ATGCCGTAATTGCCATGACTGGCA'[:22]), False, dx=31, h=26)
b += big(400, 290, 'DNA in an old bone: short pieces, all mixed', 27); random.seed(8); cells = [(c, r) for c in range(9) for r in range(4)]; pick = {(2, 0), (6, 1), (4, 2), (0, 3)}
b += ''.join(mini(60 + c * 78 + random.randint(0, 14), 320 + r * 46, 34 + random.randint(0, 20), ORG if (c, r) in pick else GREEN, ORG if (c, r) in pick else GREEN) for c, r in cells)
b += rect(150, 530, 26, 20, ORG, 3) + big(188, 548, "the person's DNA", 25, INK, 'start') + rect(440, 530, 26, 20, GREEN, 3) + big(478, 548, "microbes' DNA", 25, INK, 'start')
save('expl.15.0', '', b.replace('y="120"', 'y="70"', 1))
b = rect(90, 110, 50, 400, '#f3d9a4', 4) + ''.join(thin(90, 140 + k * 36, 116, 140 + k * 36, INK, 3) for k in range(10)) + girl(230, 300, 1.55)
for k, (t, y) in enumerate((('many places in the DNA', 150), ('what she eats', 250), ('if she is often ill', 350), ('how well she sleeps', 450))): b += rect(440, y - 38, 330, 62, ('#dcd0f2', '#fbe0a0', '#f9d3c8', '#cfe3f7')[k], 12) + big(605, y + 2, t, 26) + ar(432, y - 6, 310, 300 + (k - 1.5) * 26, INK, 5)
save('expl.16.0 term.37', 'How tall will she get?', b)
R = lambda x, y, f, t=None: wom(x, y, f, 26) + (big(x, y + 56, t, 24) if t else '')
b = ''.join(thin(*p, INK, 4) for p in ((340, 130, 460, 130), (400, 130, 400, 200), (200, 200, 600, 200), (200, 200, 200, 260), (600, 200, 600, 260), (200, 286, 200, 330), (600, 286, 600, 330), (110, 330, 290, 330), (110, 330, 110, 400), (290, 330, 290, 400), (600, 330, 600, 400)))
b += mn(340, 130) + wom(460, 130) + wom(200, 260) + mn(600, 260) + mn(600, 330 + 0) + wom(110, 420, '#9bd36a', 28) + mn(290, 420, '#9bd36a', 26) + mn(600, 420, ORG, 26) + big(200, 490, 'two cousins', 26) + big(200, 520, 'on the website', 26) + big(600, 490, 'a man who never', 26) + big(600, 520, 'gave any DNA', 26) + big(160, 138, 'ancestors of all three', 24)
b += path('M140,380 C150,250 330,60 400,90', 'none', 6, RED, 'stroke-dasharray="10 10"') + path('M400,90 C520,70 560,300 560,385', 'none', 6, RED, 'stroke-dasharray="10 10"') + ar(561, 372, 563, 396, RED)
save('expl.18.0', 'From the cousins, up and down the tree', b)

# ---------- flashcards
b = ''
for k, (n, c, t) in enumerate((('a rice plant', 5, '#9bd36a'), ('a tiger', 30, ORG), ('a child', 34, '#7cc4ee'))): y = 110 + k * 145; b += ''.join(rect(230 + j * 15, y + (j * 5) % 12, 15, 84 - (j * 5) % 12, t, 2, 'style="stroke-width:2"') for j in range(c)) + rect(222, y + 84, 540, 12, '#a9763f', 3) + big(115, y + 58, n, 29)
save('term.3', 'Each has a genome of their own', b, 'More letters need more books')
b = circ(480, 310, 150, '#fdeebb') + circ(480, 310, 52, NUC) + sperm(240, 310, 1.3) + big(480, 505, 'egg cell', 30) + big(200, 385, 'sperm cell', 30) + big(400, 552, 'A real egg cell is even bigger than this beside a sperm cell.', 24)
save('term.8 term.9', 'Two cells that can become one', b)
b = el(330, 320, 260, 200, CELL) + circ(300, 320, 80, NUC) + big(300, 330, 'nucleus', 26) + ''.join(el(x, y, 44, 22, '#f2a65a', a) for x, y, a in ((170, 230, 30), (190, 430, -20), (400, 180, 10), (440, 440, 25), (500, 300, 80))) + ring(500, 300, 11, 15, RED, 4)
b += dashed([(515, 285), (600, 200)]) + dashed([(515, 318), (620, 400)]) + circ(680, 300, 92, '#f9d3a8') + ring(680, 300, 46, 46, RED, 10) + big(680, 435, 'ring of DNA', 26) + big(300, 555, 'orange: mitochondria', 26)
save('term.28', "A ring that isn't in the nucleus", b)
def chrom(x, y, h1, h2, f, w=44): return rect(x - w - 3, y - h1, w, h1 + h2, f, 22) + rect(x + 3, y - h1, w, h1 + h2, f, 22) + el(x, y, 22, 15, f)
save('term.29', 'The two sex chromosomes', chrom(260, 260, 130, 220, '#e58fb1') + chrom(540, 300, 40, 90, '#4aa3df') + big(260, 530, 'X chromosome', 29) + big(540, 530, 'Y chromosome', 29) + big(540, 440, 'much smaller', 26))
b = wl([(70 + t, 300 + 34 * math.sin(t / 9)) for t in range(0, 260, 3)], SIDE, 6) + big(190, 400, 'a long thread of DNA', 26) + ar(355, 300, 440, 300) + ''.join(path(f'M{590 + e * 72},160 Q{590 + e * 4},260 {590 + e * 13},290 Q{590 + e * 4},330 {590 + e * 72},430', 'none', w, c) for w, c in ((56, INK), (46, '#a678d8')) for e in (-1, 1)) + el(590, 290, 24, 16, '#8a5cc4') + big(590, 515, 'a chromosome', 28)
save('term.10', 'The thread is wound up', b, 'Just before a cell divides, each one looks like an X')
b = path('M0,260 L800,200 L800,600 L0,600Z', '#c9ab78')
b += path('M130,450 Q210,310 360,320 Q310,430 130,450Z', '#8d93a6') + thin(100, 462, 352, 326, INK, 4) + big(240, 510, 'a feather', 28)
b += ''.join(el(570 + d, y, 15, 20, '#6b4a3a') for d, y in ((-44, 370), (-16, 348), (16, 348), (44, 370))) + el(570, 412, 36, 28, '#6b4a3a') + big(570, 510, 'a paw print', 28)
save('spot.4', 'Who was here?', b)

# ---------- the experiment
def grid(x, y, c, r, s, lab=True): return ''.join(rect(x + (k % c) * s, y + (k // c) * s, s - 8, s - 8, W, 6) + (big(x + (k % c) * s + (s - 8) / 2, y + (k // c) * s + (s - 8) / 2 + 9, str(k + 1), 25, '#8d93a6') if lab else '') for k in range(c * r))
save('setup.e1.0', '36 boxes, 36 made-up people', grid(168, 82, 6, 6, 79), None)
b = tumbler(140, 190, 1.1) + big(140, 440, 'the cup', 27) + die(330, 290, 5, 90) + big(330, 380, 'roll 4 times', 26) + rect(440, 170, 330, 220, W, 10) + big(605, 215, 'the list', 28) + ''.join(rect(456 + k * 77, 240, 66, 74, '#fff6e0', 6) + big(489 + k * 77, 346, str(k + 1), 25, TEAL) for k in range(4))
b += big(605, 376, 'place 1 to place 4', 24, TEAL)
save('setup.e1.1', 'Make the list from the cup', b, 'Write one number in each empty box')
b = big(400, 120, 'the first number on this list is 3', 28)
for x, n, ok in ((210, 5, 0), (590, 3, 1)): b += die(x, 220, n, 90) + ar(x, 280, x, 325) + rect(x - 60, 340, 120, 120, W, 10) + (tick(x, 400, 2) if ok else cross(x, 400, 2)) + big(x, 505, 'fits: stays' if ok else "doesn't fit: out", 28)
save('setup.e1.2', 'Two examples', b)
b = ''.join(rect(x - 70, 220, 140, 140, W, 10) + (tick(x, 290, 2) if ok else cross(x, 290, 2)) + big(x, 410, 'roll again' if ok else 'skip', 30, TEAL if ok else INK) for x, ok in ((160, 0), (400, 1), (640, 0))) + die(400, 150, 2, 80)
save('setup.e1.3', 'Only the ticked boxes', b, 'A tick means: still in the crowd')
xs = [25, 85, 245, 378, 511, 644, 777]; b = rect(25, 130, 752, 380, W, 4) + ''.join(thin(x, 130, x, 510, INK, 4) for x in xs[1:-1]) + ''.join(thin(25, y, 777, y, INK, 4) for y in (250, 337, 424)) + big(55, 200, 'try', 25) + big(165, 200, 'your list', 25)
b += ''.join(big((xs[k] + xs[k + 1]) / 2, 175, 'left after', 23) + big((xs[k] + xs[k + 1]) / 2, 210, f'place {k - 1}', 23) for k in range(2, 6)) + ''.join(big(55, 305 + k * 87, str(k + 1), 32) for k in range(3))
save('setup.e1.4', 'Your table for three tries', b)
b = ar(110, 480, 760, 480) + ar(110, 480, 110, 90) + ''.join(thin(102, 480 - v * 10, 118, 480 - v * 10, INK, 4) + big(75, 489 - v * 10, str(v), 26) for v in (0, 6, 12, 18, 24, 30, 36)) + ''.join(big(190 + k * 125, 520, t, 24) for k, t in enumerate(('start', 'place 1', 'place 2', 'place 3', 'place 4')))
save('setup.e1.5', 'How many are still there?', b, 'Draw one bar above each word')

# ---------- activities
b = ''.join(rect(40 + k * 90, 190, 90, 120, W, 2) + (big(85 + k * 90, 260, 'GATA', 27) if k < 3 else '') for k in range(8)) + rect(40, 360, 720, 70, '#f6d57a', 4) + ''.join(thin(40 + k * 30, 360, 40 + k * 30, 388 if k % 2 == 0 else 376, INK, 3) for k in range(25)) + ''.join(big(40 + k * 60 + (14 if k == 0 else 0), 418, str(k), 24) for k in range(12)) + big(400, 480, 'centimetres', 26)
save('setup.a1.0', 'One strip, with 1.5 centimetres for each word', b)
b = ''
for x, y, w, a in ((140, 150, 330, -8), (250, 250, 440, 6), (120, 360, 240, -14), (430, 375, 300, 6)): b += f'<g transform="rotate({a} {x} {y})">{rect(x, y, w, 52, "#fffdf4", 2)}{big(x + w / 2, y + 37, "?", 32, "#8d93a6")}</g>'
b += rect(90, 480, 620, 50, '#f6d57a', 4) + ''.join(thin(90 + k * 25, 480, 90 + k * 25, 502 if k % 2 == 0 else 492, INK, 3) for k in range(25))
save('setup.a1.1', 'The letters are face down. Use only the ruler', b)
b = rect(230, 110, 340, 400, '#dff3ee', 10) + ''.join(rect(255 + k * 78, 125, 54, 16, W, 3) for k in range(4)) + circ(180, 140, 26, '#9bd0f5') + big(180, 151, '–', 34) + circ(180, 480, 26, '#ffd84a') + big(180, 492, '+', 34) + ar(640, 160, 640, 460) + big(700, 320, 'pull', 28) + big(400, 330, 'the jelly', 30, TEAL)
save('setup.a1.2', 'All four start at the top', b, 'Draw the bands where you think they will be')
b = path('M70,330 q30,-70 120,-60 q90,0 100,60 q0,70 -100,70 q-110,10 -120,-70Z', '#8d93a6') + ''.join(thin(90 + k * 22, 380, 120 + k * 22, 285, '#6f7588', 5) for k in range(8)) + big(180, 450, 'pencil patch', 27) + rect(330, 210, 92, 260, SKIN, 46) + el(376, 262, 34, 42, '#7b7f90') + big(376, 510, 'grey fingertip', 27) + ar(560, 270, 440, 262) + f'<rect x="550" y="215" width="190" height="90" rx="4" fill="#dff0fa" stroke="{INK}" stroke-width="4" opacity=".9"/>' + big(645, 350, 'clear tape', 27)
save('setup.a2.0', 'Lift the print of a finger', b)
def print_(x, kind):
    b = f'<clipPath id="p{kind}"><ellipse cx="{x}" cy="290" rx="92" ry="125"/></clipPath>' + el(x, 290, 92, 125, '#f3e3d3') + f'<g clip-path="url(#p{kind})" fill="none" stroke="#5b3a2e" stroke-width="5">'
    if kind == 'whorl': b += ''.join(f'<ellipse cx="{x}" cy="285" rx="{9 + 15 * k}" ry="{12 + 18 * k}"/>' for k in range(9))
    if kind == 'arch': b += ''.join(f'<path d="M{x - 110},{205 + 24 * k} C{x - 40},{205 + 24 * k} {x - 30},{140 + 27 * k} {x},{140 + 27 * k} C{x + 30},{140 + 27 * k} {x + 40},{205 + 24 * k} {x + 110},{205 + 24 * k}"/>' for k in range(-2, 11))
    if kind == 'loop': b += f'<g transform="translate({x + 14} 268) rotate(38)">' + ''.join(f'<path d="M{-5 - 14 * k},320 L{-5 - 14 * k},0 A{5 + 14 * k},{7 + 17 * k} 0 0 1 {5 + 14 * k},0 L{5 + 14 * k},320"/>' for k in range(13)) + '</g>'
    return b + '</g>'
b = print_(140, 'loop') + print_(400, 'whorl') + print_(660, 'arch') + ''.join(big(x, 470, t, 32) + big(x, 508, t2, 23) for x, t, t2 in ((140, 'loop', 'turns back'), (400, 'whorl', 'goes round'), (660, 'arch', 'makes a hill')))
save('setup.a2.1', 'The three main patterns', b)
b = path('M260,130 L540,130 L500,500 L300,500Z', '#dff0fa') + f'<g transform="translate(400 310) scale(.62) translate(-400 -290)">{print_(400, "whorl")}</g>' + line([(478, 132), (462, 176), (484, 208), (458, 250), (474, 286)], 5) + line([(484, 208), (508, 226)], 4) + thin(600, 170, 492, 190, INK, 3) + big(655, 168, 'the crack', 27) + thin(600, 400, 452, 340, INK, 3) + big(665, 408, 'your print', 27)
save('setup.a2.2', 'A print on a cracked glass', b, 'What does the print tell you, and what not?')
def bit(x, y, rot, seq, f=None): # a short broken piece of DNA; f: one grey for the pieces that come from microbes
    n = len(seq); return f'<g transform="translate({x} {y}) rotate({rot})">' + ''.join(thin(-n * 9 + 9 + 18 * k, -20, -n * 9 + 9 + 18 * k, 0, f or COL[c], 9) + thin(-n * 9 + 9 + 18 * k, 0, -n * 9 + 9 + 18 * k, 20, f or COL[PAIR[c]], 9) for k, c in enumerate(seq)) + thin(-n * 9, -22, n * 9, -22, SIDE, 7) + thin(-n * 9, 22, n * 9, 22, SIDE, 7) + '</g>'
b = f'<g transform="translate(165 280) rotate(-28)">' + ''.join(circ(x, y, 27, '#f0e6cf') for x in (-95, 95) for y in (-20, 20)) + rect(-95, -19, 190, 38, '#f0e6cf', 8) + rect(-90, -16, 180, 32, '#f0e6cf', 0, 'style="stroke:none"') + '</g>' + big(165, 410, 'a bone, thousands', 26) + big(165, 442, 'of years old', 26) + ar(290, 270, 350, 270)
b += bit(445, 160, 14, 'GATCA') + bit(690, 250, -24, 'TTGA') + bit(520, 375, 8, 'CATGG') + ''.join(bit(x, y, r, s, '#b4b9c4') for x, y, r, s in ((590, 145, -12, 'GATC'), (725, 140, 30, 'GAT'), (430, 260, -30, 'GATC'), (565, 260, 20, 'GATCA'), (400, 400, 24, 'GAT'), (660, 370, -8, 'GATCA'), (745, 330, 60, 'GAT')))
save('term.35', 'Old DNA is broken and mixed', b + big(570, 470, 'coloured: from the person who died', 25) + big(575, 504, 'grey: pieces from microbes', 25))
def table(rows, h=('round', 'copies'), y=100, rh=62): return rect(210, y, 380, rh * (len(rows) + 1), W, 6) + thin(390, y, 390, y + rh * (len(rows) + 1), INK, 4) + big(300, y + 42, h[0], 28) + big(490, y + 42, h[1], 28) + ''.join(thin(210, y + rh * (k + 1), 590, y + rh * (k + 1), INK, 3) + big(300, y + rh * (k + 1) + 43, a, 30) + big(490, y + rh * (k + 1) + 43, c, 30) for k, (a, c) in enumerate(rows))
save('setup.a3.0', 'Each number is twice the one above', table([('0', '1'), ('1', '2'), ('2', '4'), ('3', ''), ('4', ''), ('5', '')]), 'Go on like this to round 10')
b = rect(90, 110, 250, 420, '#2a2f45', 26) + rect(112, 140, 206, 90, '#dfe9f2', 8) + big(215, 198, '1,024 × 2', 32) + ''.join(rect(116 + (k % 4) * 51, 260 + (k // 4) * 62, 42, 48, '#f2a516' if t in '×=' else W, 8) + big(137 + (k % 4) * 51, 294 + (k // 4) * 62, t, 27) for k, t in enumerate('789×456–123+.0=C'))
b += rect(440, 170, 300, 250, W, 6) + big(515, 212, 'round', 27) + big(660, 212, 'copies', 27) + ''.join(thin(440, y, 740, y, INK, 3) + big(515, y + 46, a, 30) + big(660, y + 46, c, 30) for y, a, c in ((230, '10', '1,024'), (293, '20', '?'), (356, '30', '?'))) + thin(585, 170, 585, 420, INK, 4)
save('setup.a3.1', 'Go on with a calculator', b)
b = path('M300,120 L300,430 Q300,520 400,520 Q500,520 500,430 L500,120', '#eaf4fb') + mini(345, 400, 60, GREEN, GREEN) + mini(400, 450, 60, RED, RED) + thin(345, 410, 250, 380, INK, 3) + thin(460, 460, 560, 440, INK, 3) + big(145, 375, 'the DNA', 27) + big(145, 407, 'from the cup', 27) + big(660, 440, 'a stray piece', 27) + big(660, 250, '?', 100, RED)
save('setup.a3.2', 'Two pieces in one tube', b, 'What will 30 rounds do to them?')

# ---------- the game, the project, the challenge
def card(x, y, t, rows, f, w=150, h=170): return rect(x, y, w, h, f, 10) + big(x + w / 2, y + 36, t, 26) + ''.join(big(x + w / 2, y + 76 + k * 36, r, 26) for k, r in enumerate(rows))
K = {'A': ['7, 8', '10, 13', '7, 8'], 'B': ['10, 11', '9, 10', '6, 7'], 'C': ['7, 12', '7, 10', '7, 12'], 'D': ['9, 12', '10, 12', '10, 13']}
b = ''.join(card(50 + k * 183, 110, 'Child ' + c, K[c], '#fbe7a8') for k, c in enumerate('ABCD')) + ''.join(rect(315 + k * 5, 350 - k * 5, 150, 170, '#7cc4ee', 10) for k in range(5)) + big(230, 450, '12 adults', 27)
save('setup.g1.0', 'Lay out the cards', b)
def bigc(x, t, r1, f): return rect(x, 120, 280, 380, f, 14) + big(x + 140, 170, t, 31) + ''.join(big(x + 65, 250 + k * 90, f'place {k + 1}', 24) + big(x + 195, 252 + k * 90, r1 if k == 0 else '?', 36) for k in range(3))
b = bigc(90, 'Adult 1', '11, 11', '#cfe3f7') + bigc(430, 'Child B', '10, 11', '#fbe7a8') + ring(257, 240, 28, 30) + ring(655, 240, 28, 30) 
save('setup.g1.1', 'Is there a number on both cards?', b, 'At place 1 both have an 11. Now look at place 2')
b = card(60, 180, 'Child B', K['B'], '#fbe7a8', 160, 180) + card(250, 180, 'Adult', ['', '', ''], '#cfe3f7', 130, 180) + card(395, 180, 'Adult', ['', '', ''], '#cfe3f7', 130, 180) + big(390, 405, 'two adults who fit', 26) + f'<g transform="rotate(7 660 270)">{rect(595, 190, 130, 160, "#cfe3f7", 10)}{rect(605, 200, 130, 160, "#cfe3f7", 10)}{big(670, 300, "?", 60)}</g>' + big(665, 410, 'tricky pile', 27)
save('setup.g1.2', 'Check them together', b)
b = path('M90,240 Q150,130 300,120 Q270,220 90,240Z', '#8d93a6') + thin(66, 252, 296, 122, INK, 4) + big(190, 290, 'feather', 26)
b += ''.join(el(590 + d, y, 15, 21, '#6b4a3a') for d, y in ((-42, 165), (-15, 142), (15, 142), (42, 165))) + el(590, 205, 36, 29, '#6b4a3a') + big(590, 290, "dog's footprint", 26)
c0 = (190, 420); b += ''.join(thin(*c0, 190 + 110 * math.cos(a * math.pi / 4), 420 + 90 * math.sin(a * math.pi / 4), INK, 3) for a in range(8)) + ''.join(poly([(round(190 + r * 110 * math.cos(a * math.pi / 4)), round(420 + r * 90 * math.sin(a * math.pi / 4))) for a in range(8)], 'none').replace('class="o"', f'stroke="{INK}" stroke-width="3"') for r in (.3, .6, .9)) + big(190, 548, 'web', 26)
b += path('M480,440 Q540,340 720,400 Q640,500 480,440Z', '#5fae4a') + thin(460, 444, 700, 405, INK, 4) + circ(590, 372, 24, '#fff6e0') + circ(650, 462, 22, '#fff6e0') + circ(560, 470, 16, '#fff6e0') + big(590, 548, 'nibbled leaf', 26)
save('setup.p1.0', 'Traces you can look for', b.replace(f'<circle class="o" cx="590" cy="372" r="24"', '<circle cx="590" cy="364" r="26"').replace('<circle class="o" cx="650" cy="462" r="22"', '<circle cx="650" cy="470" r="24"').replace('<circle class="o" cx="560" cy="470" r="16"', '<circle cx="556" cy="478" r="18"'))
b = ''.join(rect(x, 110, 310, 420, W, 6) + big(x + 155, 155, t, 30) + f'<rect x="{x + 30}" y="180" width="250" height="190" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + big(x + 155, 285, 'your drawing', 25, '#8d93a6') + ''.join(thin(x + 30, y, x + 280, y, GREY, 3) for y in (420, 460, 500)) for x, t in ((70, 'day 2'), (420, 'day 3')))
save('setup.p1.1', 'Look again and write the date', b)
b = rect(60, 100, 680, 440, W, 6) + f'<g transform="translate(-390 130)">' + ''.join(el(590 + d, y, 15, 21, '#6b4a3a') for d, y in ((-42, 165), (-15, 142), (15, 142), (42, 165))) + el(590, 205, 36, 29, '#6b4a3a') + '</g>' + ''.join(big(x, 160, t, 28) + ''.join(thin(x - 85, y, x + 85, y, GREY, 3) for y in (230, 290, 350, 410)) for x, t in ((430, 'It shows'), (632, "It can't show")))
save('setup.p1.2', 'One page for each trace', b)
def tag(x, y, cols): return path(f'M{x - 20},{y + 45} L{x + 10},{y} L{x + 190},{y} L{x + 190},{y + 90} L{x + 10},{y + 90}Z', W) + circ(x + 6, y + 45, 7, '#fff6e0') + ''.join(rect(x + 30 + k * 78, y + 14, 62, 62, c, 6) for k, c in enumerate(cols))
rb = (RED, '#2f6fb5'); b = ''.join(tag(140 + i * 330, 150 + j * 170, (rb[i], rb[j])) for i in (0, 1) for j in (0, 1))
save('setup.ch1.0', '2 colours and 2 boxes make 4 tags', b, 'Every box multiplies the number of tags by 2')
b = rect(90, 120, 620, 390, W, 6) + ''.join(thin(x, 120, x, 510, INK, 4) for x in (290, 490)) + ''.join(thin(90, y, 710, y, INK, 3) for y in (200, 278, 356, 434)) + ''.join(big(x, 172, t, 27) for x, t in ((190, 'colours'), (390, 'boxes'), (600, 'tags'))) + ''.join(big(x, 250, t, 31) for x, t in ((190, '2'), (390, '2'), (600, '2 × 2 = 4')))
save('setup.ch1.1', 'Try at least three codes', b, 'Which one makes 100 tags with the fewest boxes?')
b = tag(300, 250, ('#fff6e0', '#fff6e0')) + big(361, 308, '?', 42) + big(439, 308, '?', 42) + poly([(150 + (46 if k % 2 == 0 else 19) * math.sin(k * math.pi / 5), 190 - (46 if k % 2 == 0 else 19) * math.cos(k * math.pi / 5)) for k in range(10)], '#f2a516') + poly([(150, 400), (105, 480), (195, 480)], '#7ab648') + rect(610, 150, 90, 80, W, 6) + ''.join(thin(x, 156, x, 224, '#2f6fb5', w) for x, w in ((632, 12), (655, 5), (680, 16))) + big(655, 470, '7', 80, PUR)
save('setup.ch1.2', 'What else could be in a box?', b)
def bag(x, y): return path(f'M{x - 22},{y - 42} Q{x},{y - 76} {x + 22},{y - 42}', 'none', 6) + rect(x - 44, y - 44, 88, 104, '#3f5fa8', 18) + rect(x - 30, y + 6, 60, 40, '#5f7fc8', 8) + rect(x - 24, y - 30, 48, 24, W, 3)
save('setup.ch1.3', 'Ten bags that look the same', ''.join(bag(110 + (k % 5) * 145, 200 + (k // 5) * 190) for k in range(10)), 'The white label is for your tag')

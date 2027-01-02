"""Drawings for sci.classification.keys-and-kingdoms.L4: python3 rw_keys_l4.py <out dir>"""
import math, os, sys
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, arrow
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
GREEN, RED, PAPER, YEL, WOOD = '#2f8f3a', '#d4452f', '#fffdf5', '#ffeaa8', '#d9b27c'
def save(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(''.join(b)))

# seeds, p = pixels for one millimetre
def seed(k, x, y, p, rot=0):
    r = {
        'rajma': lambda: path('M-7.5,0.4 C-7.5,-3.6 -4,-4.6 0,-4.6 C4,-4.6 7.5,-3.6 7.5,0.4 C7.5,3.6 4.2,4 2.2,2.9 C.9,2.1 -.9,2.1 -2.2,2.9 C-4.2,4 -7.5,3.6 -7.5,0.4 Z', '#9c2f26'),
        'chana': lambda: path('M-4.8,0.6 C-5,-3.4 -1.5,-4.8 1,-4.2 C2.6,-3.8 3.6,-3 4.2,-2 L6.4,-1.6 L4.8,0 C5,3.4 2,4.9 -0.6,4.6 C-3.2,4.3 -4.7,3 -4.8,0.6 Z', '#e3bd7c'),
        'mustard': lambda: circ(0, 0, 1, '#4b3022'),
        'pepper': lambda: circ(0, 0, 2.5, '#3b322d'),
        'jeera': lambda: el(0, 0, 3.1, .85, '#a98a4f') + thin(-2.2, 0, 2.2, 0, '#6b5427', .3),
        'moong': lambda: el(0, 0, 2.5, 1.9, '#6fae3c') + thin(-.8, -1.1, .8, -1.1, '#fff', .45),
        'masoor': lambda: circ(0, 0, 2.9, '#8a5a3c') + el(0, 0, 1.6, 1.6, '#a06c48').replace('class="o"', ''),
        'rice': lambda: el(0, 0, 3.4, 1, '#fdf8e8'),
        'urad': lambda: el(0, 0, 2.5, 1.9, '#2b2b30') + thin(-.8, -1.1, .8, -1.1, '#fff', .45),
        'peanut': lambda: path('M-6,0 C-6,-4 -2,-4.2 1,-3.8 C4,-3.4 5.4,-1.6 7.4,-.4 C5.4,1.6 4,3.4 1,3.8 C-2,4.2 -6,4 -6,0 Z', '#c77b56'),
        'methi': lambda: rect(-2, -1.4, 4, 2.8, '#c79a3a', .8),
    }[k]()
    r = r.replace('class="o"', f'stroke="{INK}" stroke-width="{3 / p:.2f}" stroke-linejoin="round"')
    return g(r, x, y, p, rot)

def qb(cx, cy, w, s, f=PAPER, size=24, r=10):
    L = s.split('|'); h = (size + 5) * len(L) + 22
    return rect(cx - w / 2, cy - h / 2, w, h, f, r) + ''.join(big(cx, cy - h / 2 + 11 + size * .88 + i * (size + 5), t, size) for i, t in enumerate(L))
def br(x1, y1, x2, y2, lab='', col=None, dx=None, size=25, w=4):
    c = {'yes': GREEN, 'no': RED}.get(lab, INK)
    a = arrow(x1, y1, x2, y2) if not col else f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    dx = dx if dx is not None else (-32 if x2 < x1 else 28)
    return a + (big((x1 + x2) / 2 + dx, (y1 + y2) / 2 + 4, lab, size, c) if lab else '')
def sheet(x, y, w, h, rot=0): return f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">' + rect(x, y, w, h, PAPER, 6) + '</g>'
def pencil(x, y, rot=-25, L=150):
    return g(rect(0, -11, L, 22, '#f6c744', 2) + poly([(L, -11), (L + 30, 0), (L, 11)], '#f3dcb4') + poly([(L + 20, -4), (L + 30, 0), (L + 20, 4)], INK) + rect(-18, -11, 18, 22, '#f4a3b5', 3), x, y, 1, rot)
def plate(cx, cy, rx, ry): return el(cx, cy, rx, ry, '#dfe5ec') + el(cx, cy, rx * .82, ry * .8, '#f6f8fa')
def bowl(cx, cy, w, f='#c8703c'): return path(f'M{cx - w / 2},{cy} A{w / 2},{w / 2.2} 0 0 0 {cx + w / 2},{cy} Z', f) + el(cx, cy, w / 2, w / 9, '#e9a273')
def table(f='#ead3a5'): return rect(25, 25, 750, 550, f, 22)
def tick(x, y, s=1): return path(f'M{x - 12 * s},{y} L{x - 3 * s},{y + 10 * s} L{x + 15 * s},{y - 13 * s}', 'none', 6 * s, GREEN)
def cross(x, y, s=1): return thin(x - 11 * s, y - 11 * s, x + 11 * s, y + 11 * s, RED, 6 * s) + thin(x + 11 * s, y - 11 * s, x - 11 * s, y + 11 * s, RED, 6 * s)
def bubble(x, y, w, h, s, tx, size=30):
    return rect(x, y, w, h, PAPER, 18) + path(f'M{tx},{y + h} l12,34 l22,-34', PAPER) + f'<rect x="{tx + 2}" y="{y + h - 5}" width="30" height="9" fill="{PAPER}"/>' + ''.join(big(x + w / 2, y + h / 2 + 11 + (i - (len(s.split("|")) - 1) / 2) * (size + 4), t, size) for i, t in enumerate(s.split('|')))

# leaves
def lf(x, y, L, wd, rot, f='#57a345'): return g(el(L / 2, 0, L / 2, wd / 2, f) + f'<line x1="4" y1="0" x2="{L * .92}" y2="0" stroke="{INK}" stroke-width="2"/>', x, y, 1, rot)
def mango_leaf(x, y, s=1, rot=0, f='#3f8f3c'): return g(line([(-26, 0), (4, 0)], 5) + path('M0,0 C30,-26 110,-24 160,0 C110,24 30,26 0,0 Z', f) + thin(4, 0, 150, 0, INK, 2.5) + ''.join(thin(25 + i * 22, 0, 40 + i * 22, -13, INK, 1.5) + thin(25 + i * 22, 0, 40 + i * 22, 13, INK, 1.5) for i in range(5)), x, y, s, rot)
def many(x, y, s=1, rot=0, n=5, f='#57a345', L=38, wd=20): return g(line([(-20, 0), (n * 26 + 6, 0)], 4) + ''.join(lf(10 + i * 26, 0, L, wd, -60, f) + lf(10 + i * 26, 0, L, wd, 60, f) for i in range(n)) + lf(n * 26 + 4, 0, L, wd, 0, f), x, y, s, rot)
def methi(x, y, s=1, rot=0): return g(line([(-60, 0), (0, 0)], 5) + ''.join(g(path('M0,0 C14,-30 50,-28 58,-10 L62,0 L58,10 C50,28 14,30 0,0 Z', '#6bb24a'), 0, 0, 1, a) for a in (-75, 75, 0)), x, y, s, rot)
def coriander(x, y, s=1, rot=0):
    lob = lambda: path('M0,0 L24,-30 L34,-18 L46,-30 L52,-14 L68,-14 L60,0 L68,14 L52,14 L46,30 L34,18 L24,30 Z', '#4f9e3f')
    return g(line([(-60, 0), (0, 0)], 5) + ''.join(g(lob(), 0, 0, 1, a) for a in (-70, 70, 0)), x, y, s, rot)
def mint(x, y, s=1, rot=0):
    top = [(0, 0)] + [(i * 14 + (7 if i % 1 else 0), -34 * math.sin(math.pi * i / 9) - (5 if i % 2 else 0)) for i in range(1, 9)] + [(128, 0)]
    return g(line([(-26, 0), (4, 0)], 5) + poly(top + [(a, -b) for a, b in top[::-1][1:-1]], '#3c9a58') + thin(4, 0, 118, 0, INK, 2.5) + ''.join(thin(18 + i * 20, 0, 32 + i * 20, -18, INK, 1.5) + thin(18 + i * 20, 0, 32 + i * 20, 18, INK, 1.5) for i in range(4)), x, y, s, rot)
def drum(x, y, s=1, rot=0):
    o = line([(-30, 0), (150, 0)], 4)
    for i in range(5):
        for sg in (-1, 1): o += line([(10 + i * 28, 0), (18 + i * 28, sg * 42)], 2.5) + el(6 + i * 28, sg * 24, 9, 7, '#7cc05a') + el(28 + i * 28, sg * 30, 9, 7, '#7cc05a') + el(18 + i * 28, sg * 48, 9, 8, '#7cc05a')
    return g(o + el(158, 0, 11, 9, '#7cc05a'), x, y, s, rot)
def curry(x, y, s=1, rot=0): return many(x, y, s, rot, 5, '#2f8040', 40, 17)
def mushroom(x, y, s=1): return g(path('M-14,0 C-12,30 -18,52 -20,62 L20,62 C18,52 12,30 14,0 Z', '#f5ead6') + path('M-62,6 C-58,-50 58,-50 62,6 C30,16 -30,16 -62,6 Z', '#c99a6b'), x, y, s)
def crow(x, y, s=1, food=False):
    b = poly([(-60, 10), (-120, 40), (-112, 52), (-48, 34)], '#2b2b30') + el(-5, 12, 66, 38, '#77777f') + path('M-60,10 C-30,-30 20,-24 30,6 C10,40 -40,46 -60,10 Z', '#2b2b30') + circ(62, -24, 26, '#2b2b30') + poly([(84, -32), (124, -20), (84, -12)], '#4a4a52') + dot(68, -29, 4.5, '#fff') + line([(0, 48), (-4, 84)], 5) + line([(22, 46), (24, 84)], 5)
    return g(b, x, y, s)
def parakeet(x, y, s=1): return g(poly([(-16, 50), (-50, 150), (-34, 152), (10, 62)], '#3f9a3a') + el(0, 20, 34, 56, '#63bf45', 14) + el(-14, 26, 20, 46, '#3f9a3a', 14) + circ(14, -42, 26, '#63bf45') + path('M34,-54 C56,-48 54,-28 42,-22 C42,-32 36,-34 32,-36 Z', '#d4452f') + path('M-8,-26 C6,-12 24,-12 36,-24', 'none', 4) + dot(20, -46, 4.5), x, y, s)
def tree(x, y, s=1): return g(rect(-12, 0, 24, 70, '#8a5c36', 3) + circ(-34, -14, 34, '#4f9e3f') + circ(34, -14, 34, '#4f9e3f') + circ(0, -44, 42, '#5fb04a'), x, y, s)

def key4(y0=70, paint=None, names=True, seeds=True, dy=0, f2=PAPER):
    o = br(330, y0 + 40, 215, y0 + 130, 'yes', dx=-38) + br(470, y0 + 40, 585, y0 + 130, 'no', dx=34)
    o += br(160, y0 + 206, 100, y0 + 290, 'yes', dx=-34) + br(240, y0 + 206, 300, y0 + 290, 'no') + br(560, y0 + 206, 500, y0 + 290, 'yes', dx=-34) + br(640, y0 + 206, 700, y0 + 290, 'no')
    o += qb(400, y0, 420, 'Thicker than a peppercorn?', YEL, 26) + qb(200, y0 + 168, 250, 'Has a small|pointed tip?', YEL, 26) + qb(600, y0 + 168, 250, 'Round|like a ball?', YEL, 26)
    for x, k, n in ((100, 'chana', 'chana'), (300, 'rajma', 'rajma'), (500, 'mustard', 'mustard'), (700, 'jeera', 'jeera')):
        o += (seed(k, x, y0 + 335, 7) if seeds else '') + big(x, y0 + 408, n, 28)
    return o

# 0 identify
save('expl.0.0', big(200, 60, 'Sorting', 34), big(600, 60, 'Identifying', 34), line([(400, 30), (400, 570)], 3),
     *[seed(k, x, y, 5, r) for k, x, y, r in (('rajma', 120, 120, 20), ('chana', 200, 112, 0), ('moong', 280, 125, 30), ('rajma', 245, 175, -20), ('moong', 150, 180, 0), ('chana', 200, 205, 40))],
     *[br(200, 245, x, 335) for x in (90, 200, 310)], *[bowl(x, 380, 96) + big(x, 480, '?', 34) for x in (90, 200, 310)], big(200, 545, 'You make the groups.', 26),
     seed('moong', 600, 135, 11), big(660, 148, '?', 44), *[br(600, 190, x, 335) for x in (490, 600, 710)], *[bowl(x, 380, 96) + seed(k, x, 372, 4) + big(x, 480, k, 26) for x, k in ((490, 'rajma'), (600, 'chana'), (710, 'moong'))], big(600, 545, 'Which group is this from?', 26))
# 1 the key
save('expl.1', plate(400, 285, 390, 245), *[seed(k, x, y, 12) + big(x, y + d, k, 30) for k, x, y, d in (('rajma', 250, 210, 90), ('chana', 530, 205, 95), ('mustard', 245, 365, 50), ('jeera', 395, 365, 50))], seed('pepper', 560, 352, 12), big(550, 418, 'peppercorn', 28), big(400, 560, 'Four seeds, and a peppercorn to compare with', 28))
save('expl.1.0', qb(400, 110, 470, 'Is the seed thicker|than a peppercorn?', YEL, 32), br(300, 165, 200, 290, 'yes', dx=-45, size=32), br(500, 165, 600, 290, 'no', dx=40, size=32), rect(50, 300, 310, 200, '#eef6e4', 20), rect(440, 300, 310, 200, '#fbe9e2', 20),
     seed('rajma', 130, 375, 9), big(130, 465, 'rajma', 30), seed('chana', 280, 375, 9), big(280, 465, 'chana', 30), seed('mustard', 520, 375, 9), big(520, 465, 'mustard', 30), seed('jeera', 670, 375, 9), big(670, 465, 'jeera', 30), big(400, 555, 'One question, two groups', 30))
save('expl.1.1', key4(75), big(400, 560, '3 questions, 4 names', 30))
# 2 good question
save('expl.2', seed('moong', 400, 410, 30), big(400, 530, 'one green moong', 30), big(400, 60, 'Is this seed small?', 36), bubble(70, 120, 270, 120, 'Yes, small.', 230, 32), bubble(460, 120, 270, 120, 'No, not small.', 520, 32))
save('expl.2.0', big(400, 60, 'Is this seed smaller than a chana?', 34), seed('moong', 290, 400, 20), seed('chana', 510, 385, 20), big(290, 530, 'moong', 30), big(510, 530, 'chana', 30), bubble(70, 110, 250, 110, 'Yes.', 220, 34), bubble(480, 110, 250, 110, 'Yes.', 545, 34))
save('expl.2.1', rect(40, 90, 340, 440, '#fbe9e2', 18), rect(420, 90, 340, 440, '#eef6e4', 18), big(210, 62, 'People disagree', 30, RED), big(590, 62, 'Anyone can check', 30, GREEN),
     *[qb(210, y, 300, a, PAPER, 27) + qb(590, y, 300, b, PAPER, 27) + arrow(364, y, 434, y) for y, a, b in ((170, 'Is the bird|big?', 'Bigger than|a crow?'), (310, 'Is the flower|pretty?', 'Are there|5 petals?'), (450, 'Is the leaf|rough?', 'Teeth along|the edge?'))])
# 3 one fewer
S8 = ['rajma', 'chana', 'rice', 'masoor', 'jeera', 'pepper', 'moong', 'mustard']
save('expl.3', big(400, 90, 'Eight kinds of seeds', 36), *[seed(k, 95 + i * 88, 230, 5.2) for i, k in enumerate(S8)], line([(50, 290), (750, 290)], 3), qb(400, 410, 520, 'How many yes-or-no questions|do we need to name them all?', YEL, 32))
def groups(y, cuts):
    o = ''; b = [0] + cuts + [8]
    for a, c in zip(b, b[1:]): o += rect(250 + a * 50 + 4, y - 32, (c - a) * 50 - 8, 64, '#eef6e4', 16) + ''.join(seed(S8[i], 275 + i * 50, y, 2.9) for i in range(a, c))
    return o
save('expl.3.0', big(120, 50, 'questions', 28), big(450, 50, 'groups', 28), big(735, 50, 'count', 28), *[big(120, y + 12, str(n), 38) + groups(y, c) + big(735, y + 12, str(n + 1), 38, GREEN) for n, (y, c) in enumerate(((115, []), (230, [4]), (345, [2, 4]), (460, [2, 4, 6])))], big(400, 565, 'One more question makes one more group.', 28))
def qn(x, y, n, r=30): return circ(x, y, r, YEL) + big(x, y + 11, str(n), 32)
def tree8(num=True):
    X = [60 + i * 97 for i in range(8)]; o = ''
    L1, L2, L3 = (400, 100), [(205, 210), (595, 210)], [(108.5, 330), (302.5, 330), (497, 330), (691, 330)]
    for a in L2: o += thin(*L1, *a, INK, 4)
    for i, a in enumerate(L3): o += thin(*L2[i // 2], *a, INK, 4)
    for i, x in enumerate(X): o += thin(*L3[i // 2], x, 420, INK, 4)
    for n, a in enumerate([L1] + L2 + L3): o += qn(*a, n + 1 if num else '?')
    return o, X
o, X = tree8()
save('expl.3.1', o, *[rect(x - 47, 420, 94, 90, PAPER, 10) + seed(k, x, 450, 3.4) + big(x, 498, {'mustard': 'rai'}.get(k, k), 23) for x, k in zip(X, ['rajma', 'chana', 'rice', 'jeera', 'pepper', 'masoor', 'moong', 'mustard'])], big(400, 50, '7 questions, 8 names', 34), big(400, 560, 'rai = mustard', 25))
# 4 doubling
pos = lambda r, i: (40 + 520 * (i + .5) / 2 ** r, 60 + r * 108)
save('expl.4', *[thin(*pos(r, i), *pos(r + 1, i * 2 + k), INK, 3) for r in range(4) for i in range(2 ** r) for k in (0, 1)], *[rect(pos(r, i)[0] - 13, pos(r, i)[1] - 13, 26, 26, YEL, 4) for r in range(4) for i in range(2 ** r)], *[circ(*pos(4, i), 12, '#8fc36b') for i in range(16)], *[big(595, 78 + r * 108, f'{r} answer' + ('s' if r > 1 else ''), 26, a='start') + big(765, 80 + r * 108, str(2 ** r), 36, GREEN, 'end') for r in range(1, 5)], big(595, 78, 'start', 26, a='start') + big(765, 80, '1', 36, GREEN, 'end'), big(400, 560, 'One more answer: twice as many things.', 30))
# 6 a wrong answer
save('expl.6', seed('chana', 392, 290, 24), circ(400, 290, 185, 'none').replace('fill="none"', 'fill="#cfe8f5" fill-opacity=".25"'), line([(530, 420), (650, 540)], 22, 'stroke="#8a5c36"'), big(160, 120, 'Is the name', 34), big(160, 165, 'right?', 34))
def paint(pts, col): return f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>'
save('expl.6.0', paint([(400, 130), (480, 130), (585, 222), (600, 260), (500, 380), (500, 420)], RED), key4(95), seed('chana', 90, 105, 8), big(90, 185, 'a chana', 27), arrow(135, 98, 183, 96), big(400, 568, 'Wrong answer at the top: the key says mustard.', 27))
save('expl.6.1', paint([(400, 130), (320, 130), (215, 222), (200, 260), (100, 380), (100, 420)], GREEN), key4(95), f'<path d="M728,250 C800,200 760,105 622,97" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9" marker-end="url(#a)"/>', seed('chana', 90, 105, 8), big(90, 185, 'a chana', 27), arrow(135, 98, 183, 96), big(400, 568, 'Back to the top, and the other answer: chana.', 27))
# 7 only its group
save('expl.7', seed('peanut', 200, 290, 15), big(200, 410, 'a peanut', 32), arrow(325, 290, 410, 290), rect(430, 120, 320, 350, PAPER, 12), big(590, 170, 'A key for:', 32), *[seed(k, 500, 222 + i * 65, 5) + big(560, 232 + i * 65, k, 30, a='start') for i, k in enumerate(('chana', 'rajma', 'mustard', 'jeera'))], big(400, 550, 'What will this key say about the peanut?', 30))
save('expl.7.0', paint([(400, 130), (320, 130), (215, 222), (200, 260), (100, 380), (100, 420)], RED), key4(95), seed('peanut', 90, 105, 7), big(90, 180, 'a peanut', 27), arrow(140, 98, 183, 96), big(400, 568, 'yes, yes: the key calls the peanut a chana', 28))
# 9 key and family tree
save('expl.9', big(400, 60, 'A key that asks about colour', 34), qb(400, 160, 380, 'Is the seed green?', YEL, 32), br(310, 195, 210, 320, 'yes', dx=-45, size=32), br(490, 195, 590, 320, 'no', dx=40, size=32), seed('moong', 200, 390, 22), big(200, 500, 'green moong', 30), seed('urad', 600, 390, 22), big(600, 500, 'black urad', 30))
save('expl.9.0', big(400, 55, 'A family tree', 34), *[line(p, 9, 'stroke="#7a5426"') for p in ([(400, 520), (400, 420)], [(400, 420), (230, 330), (230, 300)], [(230, 300), (150, 200)], [(230, 300), (310, 200)], [(400, 420), (640, 200)])], seed('moong', 150, 160, 15), big(150, 110, 'moong', 30), seed('urad', 310, 160, 15), big(310, 110, 'urad', 30), seed('rice', 650, 160, 15), big(650, 110, 'rice', 30),
     dot(230, 300, 13, RED), dot(400, 420, 13, RED), big(118, 340, 'ancestors of', 25), big(118, 370, 'moong and urad', 25), big(430, 440, 'much older ancestors', 25, a='start'), big(430, 470, 'of all three', 25, a='start'), big(400, 570, 'time goes up, from long ago to now', 25))
# 10 kingdoms
save('expl.10', qb(330, 75, 400, 'Makes food using light?', YEL, 29), br(240, 105, 150, 210, 'yes', dx=-42, size=29), br(420, 105, 510, 205, 'no', dx=38, size=29), tree(140, 320, 1), big(140, 445, 'plants', 34), qb(530, 245, 400, 'Digests food inside the body?', YEL, 26), br(460, 275, 390, 360, 'yes', dx=-42, size=29), br(600, 275, 660, 360, 'no', dx=38, size=29), crow(390, 410, .75), big(390, 520, 'animals', 34), mushroom(665, 415, .95), big(665, 520, 'fungi', 34), big(400, 575, 'Bacteria and other microbes need more questions.', 25))
P3 = ((20, '#eef6e4'), (277, '#e3eff8'), (534, '#fbf0da'))
def drops(pts): return ''.join(path(f'M{x},{y} c-10,14 -10,24 0,24 c10,0 10,-10 0,-24 Z', '#4aa3df', 2) for x, y in pts)
save('expl.10.1', *[rect(x, 30, 246, 540, f, 16) for x, f in P3], *[big(x + 123, 78, t, 32) for (x, _), t in zip(P3, ('Plants', 'Animals', 'Fungi'))],
     circ(75, 140, 28, '#f6c744'), big(75, 200, 'light', 25), arrow(105, 155, 138, 218), g(path('M0,0 C60,-60 60,-120 0,-170 C-60,-120 -60,-60 0,0 Z', '#57a345') + line([(0, 60), (0, -140)], 4), 150, 370), big(220, 240, 'air', 25), arrow(222, 252, 188, 290), arrow(150, 490, 150, 440), big(150, 515, 'water', 25), big(143, 555, 'make food', 27),
     crow(385, 300, .82), el(385, 312, 26, 14, '#f6c744'), line([(385, 326), (385, 420)], 3), big(400, 448, 'food inside', 25), big(400, 477, 'the body', 25), big(400, 555, 'digest inside', 27),
     path('M560,190 C560,150 600,140 657,150 C714,140 754,150 754,190 L744,250 L570,250 Z', '#e7c58d'), *[circ(x, 190, 17, '#8fa89a') for x in (620, 660, 700)], big(657, 290, 'bread with mould', 24), rect(560, 310, 195, 170, '#f3dcb0', 12), *[path(d, 'none', 4, '#5f7d6e') for d in ('M600,312 C600,370 575,390 590,450', 'M600,350 C640,380 630,420 650,470', 'M680,312 C670,370 700,400 690,470', 'M685,380 C720,390 725,420 738,440')], *[dot(x, y, 5, '#d9622b') for x, y in ((575, 420), (625, 350), (660, 430), (715, 350), (722, 460), (612, 460), (655, 360))], big(657, 508, 'threads and', 23), big(657, 532, 'food (orange)', 23), big(657, 561, 'soak food up', 26))
# 11 how many
save('expl.11', big(400, 90, 'How many kingdoms are there?', 36), *[rect(x, 190, 190, 250, f, 8) + big(x + 95, 260, 'book', 28) + big(x + 95, 360, n, 80) for x, f, n in ((70, '#f6d6c8', '2'), (305, '#dcedc8', '5'), (540, '#d6e6f5', '6'))], big(400, 530, 'Three books, three answers', 30))
save('expl.11.0', big(200, 50, '1969: 5 kingdoms', 30), big(600, 50, '1990: 3 domains', 30), line([(400, 25), (400, 575)], 3), *[qb(200, 115 + i * 98, 330, t, f, 25) for i, (t, f) in enumerate((('animals', '#f6c9d2'), ('plants', '#bfe0a8'), ('fungi', '#e7c58d'), ('tiny beings|with a nucleus', '#bfe0f2'), ('bacteria|(no nucleus)', '#f6d6c8')))],
     circ(505, 150, 78, '#f6d6c8'), big(505, 158, 'bacteria', 28), circ(695, 150, 78, '#ffeaa8'), big(695, 158, 'archaea', 28), circ(600, 400, 168, '#e3f1d8'), big(600, 275, 'cells with', 25), big(600, 303, 'a nucleus', 25), *[qb(x, y, 130, t, f, 24) for x, y, t, f in ((530, 360, 'animals', '#f6c9d2'), (672, 360, 'plants', '#bfe0a8'), (530, 425, 'fungi', '#e7c58d'), (672, 425, 'others', '#bfe0f2'))], big(600, 500, 'you are in here', 25))
# 13 senses
SEN = [('touch', '#f6c9d2'), ('taste', '#ffd9a8'), ('smell', '#ffeaa8'), ('sight', '#cfe8b8'), ('hearing', '#bfe0f2'), ('mind', '#d9cdf0')]
save('expl.13', big(400, 50, 'The steps in the Tolkappiyam', 32), *[rect(20 + j * 96, 80 + i * 82, 92, 58, SEN[j][1], 8) + big(66 + j * 96, 117 + i * 82, SEN[j][0], 23) for i in range(6) for j in range(i + 1)], *[big(32 + (i + 1) * 96, 118 + i * 82, t, 25, a='start') for i, t in enumerate(('grass and trees', 'snails', 'termites and ants', 'crabs and bees', 'four-legged animals', 'people'))])
# 14 the book
save('expl.14', table('#c9a06a'), poly([(90, 110), (400, 130), (400, 520), (90, 500)], '#f7ecd0'), poly([(710, 110), (400, 130), (400, 520), (710, 500)], '#f7ecd0'), g(line([(0, 180), (0, -90)], 4) + ''.join(f'<ellipse cx="{sx * 42}" cy="{y}" rx="44" ry="17" fill="none" stroke="{INK}" stroke-width="3" transform="rotate({-sx * 25} {sx * 42} {y})"/>' + f'<line x1="0" y1="{y + 18}" x2="{sx * 78}" y2="{y - 16}" stroke="{INK}" stroke-width="2"/>' for y in (110, 50, -10, -70) for sx in (-1, 1)) + ''.join(f'<ellipse cx="0" cy="-112" rx="10" ry="24" fill="none" stroke="{INK}" stroke-width="3" transform="rotate({a} 0 -92)"/>' for a in (-60, -20, 20, 60)), 245, 310),
     big(555, 190, 'HORTUS', 34), big(555, 232, 'MALABARICUS', 30), *[line([(450, y), (660, y)], 3) for y in (290, 325, 360, 395, 430)], big(400, 80, 'Plants of Malabar, printed from 1678', 28))
# 15 at a glance
K = '#1f2440'
save('expl.15', big(400, 60, 'Who is this? No details, only the shape', 32), path('M70,270 C60,190 110,160 170,165 C200,130 260,140 268,185 C275,215 272,250 276,290 C278,310 292,312 296,300 L304,304 C298,334 262,332 256,302 C252,280 250,262 240,252 L236,320 L206,320 L204,262 L128,262 L126,320 L96,320 L94,262 C90,262 84,270 78,300 Z', K),
     g(path('M0,-10 C-30,-70 -110,-80 -104,-30 C-100,0 -60,10 -20,8 C-70,20 -76,70 -40,70 C-16,68 -4,30 0,14 C4,30 16,68 40,70 C76,70 70,20 20,8 C60,10 100,0 104,-30 C110,-80 30,-70 0,-10 Z', K) + line([(0, -14), (-16, -50)], 4) + line([(0, -14), (16, -50)], 4) + el(0, 18, 7, 36, K), 590, 230),
     g(el(0, 0, 100, 42, K) + poly([(-86, 0), (-150, -44), (-136, 0), (-150, 44)], K) + poly([(-20, -36), (10, -72), (50, -30)], K) + dot(66, -10, 5, '#fff'), 210, 450),
     g(path('M-8,160 C0,90 10,40 0,-40 L14,-40 C26,40 16,90 14,160 Z', K) + ''.join(path(f'M6,-40 C{a * .5},{b - 30} {a},{b} {a * 1.25},{b + 50} C{a * .8},{b + 24} {a * .4},{b + 14} 6,-40 Z', K) for a, b in ((-90, -60), (-70, -100), (-88, -20), (100, -60), (80, -100), (96, -20))), 590, 420), )
# 16 app
def phone(x, y, w, h): return rect(x, y, w, h, '#3b3f63', 20) + rect(x + 12, y + 26, w - 24, h - 52, '#f2f7ff', 6)
save('expl.16', parakeet(170, 230, 1.35), line([(40, 322), (320, 322)], 8), big(180, 500, 'a green bird', 30), dashed([(225, 200), (400, 130)]), dashed([(225, 300), (400, 430)]), phone(400, 50, 300, 500), rect(425, 90, 250, 190, '#cfe8f5', 8), parakeet(545, 165, .68), *[qb(550, y, 260, t, f, 23) for y, t, f in ((330, 'rose-ringed|parakeet?', '#cfe8b8'), (405, 'barbet?', PAPER), (470, 'bee-eater?', PAPER))])
def card(x, y, d, n, f='#cfe8f5'): return rect(x, y, 110, 120, PAPER, 6) + rect(x + 8, y + 8, 94, 76, f, 4) + d + big(x + 55, y + 110, n, 23)
save('expl.16.0', big(165, 50, 'named photos', 29), *[card(40, 75 + i * 135, parakeet(95, 110 + i * 135, .28), 'parakeet') + card(175, 75 + i * 135, crow(228, 120 + i * 135, .36), 'crow') for i in range(3)], big(165, 515, 'and lakhs more', 27), arrow(300, 270, 365, 270), rect(380, 170, 190, 200, '#3b3f63', 16), big(475, 245, 'program', 30, '#fff'), big(475, 285, 'finds', 27, '#fff'), big(475, 318, 'patterns', 27, '#fff'), card(420, 430, crow(473, 475, .36), '?'), big(545, 480, 'your new', 27, a='start'), big(545, 512, 'photo', 27, a='start'), arrow(475, 425, 475, 385), arrow(575, 270, 622, 270), qb(706, 270, 150, 'crow?', '#cfe8b8', 32), big(706, 345, 'likely name', 26))
# 17 DNA
COL = {'A': '#e8593b', 'C': '#4aa3df', 'G': '#7ab648', 'T': '#f6c744'}
def helix(x, y, n, L, a=26):
    o = ''; p = lambda t, s: (x + t * L / n, y + s * a * math.sin(t * .55))
    for t in range(n + 1):
        if abs(math.sin(t * .55)) > .25: o += thin(*p(t, 1), *p(t, -1), list(COL.values())[t % 4], 5)
    return o + ''.join(line([p(t / 3, s) for t in range(n * 3 + 1)], 5) for s in (1, -1))
save('expl.17.0', path('M70,250 C60,160 120,80 190,50 C200,130 150,220 80,262 Z', '#2b2b30') + line([(190, 50), (52, 300)], 4, 'stroke="#d8d8de"'), big(120, 350, 'a feather', 27), dashed([(56, 296), (232, 250)]), circ(330, 190, 100, '#d6efc9'), circ(330, 190, 46, '#f6c9d2'), big(330, 72, 'one cell, with DNA', 27), helix(302, 190, 12, 56, 12).replace('stroke-width="5"', 'stroke-width="2"').replace('stroke-width:5', 'stroke-width:2'), arrow(440, 190, 500, 190), helix(515, 190, 34, 265), rect(605, 150, 84, 80, 'none', 8, f'style="stroke:{RED};stroke-width:6"'), big(648, 120, 'one short part', 27), line([(605, 232), (60, 420)], 3, f'stroke="{RED}"'), line([(689, 232), (740, 420)], 3, f'stroke="{RED}"'), rect(50, 420, 700, 80, PAPER, 8), *[rect(62 + i * 48.5, 432, 44, 56, COL[c], 4) + big(84 + i * 48.5, 471, c, 30) for i, c in enumerate('GATTCAGGTACCTA')], big(400, 550, 'the letters in this part: the barcode', 29))
# 18 any order
save('expl.18', tree(190, 300, 1.9), big(190, 510, 'no flowers now', 30), rect(400, 90, 350, 400, PAPER, 10), qb(575, 170, 300, 'How many petals|has the flower?', YEL, 27), br(575, 212, 575, 300), big(575, 350, '?', 60), big(575, 440, 'stuck here', 30, RED))
ROWS = (('rajma', 1, 1, 0), ('moong', 1, 0, 1), ('mustard', 1, 0, 0), ('jeera', 0, 0, 0))
save('expl.18.0', big(400, 50, 'You see: smooth, and not green', 31), rect(40, 80, 720, 460, PAPER, 8), *[line([(x, 80), (x, 540)], 3) for x in (280, 430, 620)], *[line([(40, y), (760, y)], 3) for y in (172, 264, 356, 448)], big(355, 136, 'smooth?', 27), big(525, 120, 'thicker than', 25), big(525, 150, 'a peppercorn?', 25), big(690, 136, 'green?', 27),
     *[seed(k, 90, 218 + i * 92, 5) + big(135, 229 + i * 92, k, 28, a='start') + ''.join(big(x, 229 + i * 92, 'yes' if v else 'no', 28, GREEN if v else RED) for x, v in ((355, a), (525, b), (690, c))) for i, (k, a, b, c) in enumerate(ROWS)], *[thin(50, 218 + i * 92, 750, 218 + i * 92, RED, 9) for i in (1, 3)], big(400, 578, 'Two rows are out. Two names are left.', 28))
# 20 repair
save('expl.20', qb(400, 80, 420, 'Does the screen light up?', YEL, 30), br(300, 115, 200, 215, 'yes', dx=-42, size=30), br(500, 115, 590, 205, 'no', dx=42, size=30), qb(190, 260, 290, 'Look for a fault|in an app.', '#cfe8b8', 28), qb(590, 255, 360, 'Does the phone charge|with another cable?', YEL, 28), br(530, 300, 440, 405, 'yes', dx=-42, size=30), br(650, 300, 690, 405, 'no', dx=42, size=30), qb(400, 450, 260, 'Buy a|new cable.', '#cfe8b8', 28), qb(680, 450, 210, 'Open and|look inside.', '#cfe8b8', 28), big(400, 560, 'Each ending is something to do.', 30))
# 21 lines
mix = lambda t: '#%02x%02x%02x' % tuple(round(a + (b - a) * t) for a, b in zip((0xf2, 0x9a, 0x3c), (0x2f, 0x7f, 0xb8)))
fish = lambda x, y, t: g(poly([(-24, 0), (-46, -18), (-46, 18)], mix(t)) + el(0, 0, 32, 20, mix(t)) + dot(16, -5, 4), x + 6, y, .8)
def row(y, cuts): return ''.join(fish(90 + i * 90, y, i / 7) for i in range(8)) + ''.join(line([(43 + c * 90, y - 50), (43 + c * 90, y + 50)], 7, f'stroke="{RED}"') for c in cuts)
save('expl.21.0', big(400, 70, 'One scientist: 2 species', 32), row(170, [4]), big(400, 340, 'Another scientist: 4 species', 32), row(440, [2, 4, 6]), big(400, 555, 'The same eight fish. Red lines: where people divide them', 26))
# hook
save('hook', rect(40, 50, 380, 360, PAPER, 8), *[big(70, 110 + i * 78, t, 28, a='start') + big(70, 145 + i * 78, 'yes / no', 25, '#77777f', a='start') for i, t in enumerate(('Is the seed small?', 'Is the seed round?', 'Is the seed shiny?', '. . .'))], plate(610, 210, 150, 90), seed('moong', 610, 205, 11), big(610, 350, 'one seed', 30), *[rect(45 + i * 90, 470, 80, 70, YEL, 6) + big(85 + i * 90, 518, '?', 36) for i in range(8)], big(400, 450, 'Which of these eight names?', 28))

# things needed
def bowls8(x, y, d=80): return ''.join(bowl(x + (i % 4) * d, y + (i // 4) * 75, 66) + seed(k, x + (i % 4) * d, y - 1 + (i // 4) * 75, 2.4) for i, k in enumerate(S8))
def slips(x, y): return ''.join(rect(x + (i % 4) * 52, y + (i // 4) * 42, 46, 36, YEL, 3) for i in range(8))
save('flow.e1', table(), bowls8(90, 110), big(210, 255, '8 kinds of seeds, 8 bowls', 25), seed('methi', 590, 130, 11), big(590, 200, 'a 9th kind', 25), big(590, 232, '(kept hidden)', 25), sheet(80, 310, 200, 150), pencil(110, 420), big(180, 505, 'big sheet, pencil', 25), slips(335, 340), big(440, 505, '8 paper slips', 25), circ(650, 350, 34, '#b9793f'), path('M590,465 C590,400 710,400 710,465 Z', '#7a6fb0'), big(650, 505, 'one more person', 25))
save('flow.e2', table(), bowls8(110, 120, 95), big(250, 275, 'the same 8 kinds of seeds', 26), g(tree8(False)[0], 480, 60, .32), rect(470, 70, 270, 160, 'none', 6), big(605, 275, 'your first key', 26), sheet(110, 340, 220, 150), big(220, 535, 'a second sheet', 26), pencil(390, 440), big(460, 535, 'pencil', 26), rect(560, 390, 190, 44, '#f6c744', 4), *[line([(572 + i * 14, 390), (572 + i * 14, 404 if i % 5 else 412)], 2) for i in range(13)], big(655, 535, 'ruler', 26))
LEM = lambda x, y, s=1: g(path('M-70,0 C-60,-50 50,-56 66,-10 L84,0 L66,12 C50,54 -60,50 -70,0 Z', '#f6d13c'), x, y, s)
ONI = lambda x, y, s=1: g(path('M0,-66 C8,-44 62,-34 62,10 C62,48 24,58 0,58 C-24,58 -62,48 -62,10 C-62,-34 -8,-44 0,-66 Z', '#b5536b') + path('M0,-50 C-30,-20 -30,30 0,56 M0,-50 C30,-20 30,30 0,56', 'none', 2.5), x, y, s)
SPO = lambda x, y, s=1, r=0: g(el(0, 0, 44, 28, '#cfd6de') + el(0, 0, 32, 18, '#e9eef3') + rect(42, -7, 130, 14, '#cfd6de', 6), x, y, s, r)
CLO = lambda x, y, s=1: g(rect(-80, -45, 160, 90, '#4aa3df', 8) + line([(-80, 0), (80, 0)], 3) + ''.join(line([(a, -45), (a, 45)], 2, 'stroke="#fff"') for a in (-50, -20, 10, 40)), x, y, s)
save('flow.a1', table(), LEM(140, 130), big(140, 230, 'lemon', 27), ONI(330, 130), big(330, 230, 'onion', 27), SPO(490, 130), big(560, 230, 'steel spoon', 27), curry(70, 340, 1.15), big(170, 460, 'curry leaves', 27), CLO(400, 350), big(400, 460, 'cloth for the eyes', 27), sheet(560, 290, 150, 130), pencil(580, 390, -25, 110), big(640, 460, 'paper, pencil', 27))
save('setup.a1.0', table(), LEM(170, 180, 1.2), ONI(480, 170, 1.2), SPO(110, 400, 1.3), curry(390, 420, 1.1), CLO(650, 330, 1), big(165, 290, 'lemon', 28), big(480, 275, 'onion', 28), big(190, 480, 'spoon', 28), big(480, 510, 'curry leaves', 28), big(650, 420, 'cloth', 28))
def blank(n3='touch or smell?'):
    return br(330, 130, 220, 215, 'yes', dx=-40) + br(470, 130, 580, 215, 'no', dx=38) + br(160, 315, 110, 410, 'yes', dx=-38) + br(250, 315, 300, 410, 'no') + br(550, 315, 500, 410, 'yes', dx=-38) + br(640, 315, 690, 410, 'no') + qb(400, 90, 330, 'question 1 |' + n3, YEL, 27) + qb(205, 265, 300, 'question 2 |' + n3, YEL, 27) + qb(595, 265, 300, 'question 3 |' + n3, YEL, 27) + ''.join(qb(x, 445, 150, 'name', '#dcedc8', 28) for x in (110, 300, 500, 690))
def mini(x, y, s): return g(''.join(thin(*a, *b, INK, 6) for a, b in (((400, 90), (205, 265)), ((400, 90), (595, 265)), ((205, 265), (110, 445)), ((205, 265), (300, 445)), ((595, 265), (500, 445)), ((595, 265), (690, 445)))) + ''.join(rect(a - w / 2, b - 40, w, 80, f, 10) for a, b, w, f in ((400, 90, 260, YEL), (205, 265, 230, YEL), (595, 265, 230, YEL), (110, 445, 150, '#dcedc8'), (300, 445, 150, '#dcedc8'), (500, 445, 150, '#dcedc8'), (690, 445, 150, '#dcedc8'))), x, y, s)
save('setup.a1.1', blank(), big(400, 560, 'Your key may branch in another way.', 27))
save('setup.a1.2', table(), rect(70, 90, 330, 330, PAPER, 8), mini(78, 140, .39), big(235, 470, 'your key', 30), CLO(590, 160, 1.1), big(590, 250, 'eyes closed', 30), plate(590, 370, 130, 60), path('M490,372 C500,290 680,290 690,372 Z', '#e7a3a3'), big(590, 385, '?', 44), big(590, 480, 'one thing, hidden', 30))
MAN = lambda x, y, s=1: g(path('M-60,10 C-60,-50 30,-70 62,-20 C84,20 40,70 -6,66 C-40,62 -60,44 -60,10 Z', '#f5b93a') + line([(10, -52), (18, -78)], 6), x, y, s)
save('flow.a2', table(), MAN(140, 160), big(140, 270, 'mango', 27), coriander(320, 175, 1.1, -50), big(350, 270, 'coriander', 27), many(520, 150, 1.05, 0, 6, '#57a345', 52, 17), big(600, 270, 'neem leaf', 27), sheet(110, 330, 180, 140), pencil(130, 430), big(200, 525, 'paper, pencil', 27), phone(500, 310, 105, 165), big(555, 525, 'phone or book', 27))
def names_table(last=False): return rect(40, 290, 720, 250, PAPER, 6) + (rect(560, 290, 200, 250, '#ffeaa8', 6) if last else '') + ''.join(line([(x, 290), (x, 540)], 3) for x in (180, 306, 432, 560)) + ''.join(line([(40, y), (760, y)], 3) for y in (360, 420, 480)) + ''.join(big(x, 335, t, 23) for x, t in ((110, 'plant'), (243, 'person 1'), (369, 'person 2'), (496, 'person 3'))) + big(660, 320, 'scientific', 24) + big(660, 348, 'name', 24) + ''.join(big(110, y, t, 24) for y, t in ((399, 'mango'), (459, 'coriander'), (519, 'neem')))
save('setup.a2.0', MAN(150, 130, 1.1), coriander(360, 150, 1.2, -50), many(530, 130, 1.1, 0, 6, '#57a345', 52, 17), names_table())
save('setup.a2.1', MAN(400, 400, 1.7), *[bubble(x, 80, 210, 130, '?', x + t, 60) for x, t in ((40, 130), (295, 90), (550, 40))], big(400, 560, 'What do you call this?', 32))
save('setup.a2.2', big(400, 90, 'Look up the scientific names', 32), big(660, 190, 'this column', 28), arrow(660, 210, 660, 275), names_table(True))
SIX = ((curry, 'curry leaf'), (mint, 'mint'), (coriander, 'coriander'), (methi, 'methi'), (drum, 'drumstick'), (mango_leaf, 'mango'))
def six(y1, y2, lab=True, s=.95, slip=False, x0=60, dx=245):
    o = ''
    for i, (f, n) in enumerate(SIX):
        x, y = x0 + (i % 3) * dx, (y1, y2)[i // 3]; off = {'coriander': 75, 'methi': 75}.get(n, 25)
        o += f(x + off * s, y, s) + (big(x + 95 * s, y + 95 * s, n, 25) if lab else '') + (rect(x + 50 * s, y + 66 * s, 90 * s, 34 * s, PAPER, 3) if slip else '')
    return o
save('flow.p1', table(), six(95, 235, True, .8, x0=70, dx=235), *[rect(70 + i * 5, 400 - i * 7, 150, 90, '#e9e9e2', 3) for i in range(4)], *[line([(95, 400 + j * 18), (225, 400 + j * 18)], 2) for j in range(4)], big(155, 530, 'newspaper', 24), rect(270, 440, 140, 36, '#4a62a8', 4), rect(278, 402, 124, 36, '#b5563c', 4), big(340, 530, 'heavy books', 24), sheet(450, 370, 90, 115), big(497, 530, 'paper', 24), rect(585, 400, 36, 85, '#f2f7ff', 5), rect(588, 375, 30, 26, '#d4452f', 4), big(605, 530, 'glue', 24), circ(700, 410, 32, '#d6ecf8'), line([(722, 434), (745, 470)], 10), big(705, 530, 'lens', 24))
save('setup.p1.0', rect(25, 30, 750, 540, '#e9e9e2', 6), *[line([(45, y), (755, y)], 1.5, 'stroke="#b8b8b0"') for y in range(55, 560, 26)], six(150, 400, False, 1.15, True, 50, 245))
save('setup.p1.2', rect(30, 30, 430, 540, PAPER, 6), *[f(x + (38 if f in (coriander, methi) else 14), y, .72) + line([(x + 5, y + 72), (x + 150, y + 72)], 3) for (f, n), x, y in zip(SIX, (70, 275) * 3, (105, 105, 270, 270, 435, 435))], big(620, 70, '5 questions', 30), *[rect(520, 100 + i * 86, 220, 60, YEL, 8) + big(630, 141 + i * 86, '?', 32) for i in range(5)])
save('setup.p1.3', table(), rect(50, 60, 330, 440, PAPER, 6), *[f(x + (34 if f in (coriander, methi) else 12), y, .58) + rect(x - 2, y + 38, 125, 26, '#9aa3b5', 2) for (f, n), x, y in zip(SIX, (75, 230) * 3, (120, 120, 255, 255, 390, 390))], big(215, 545, 'names covered', 28), rect(430, 60, 300, 260, PAPER, 6), mini(440, 85, .35), big(580, 365, 'your key', 28), mint(500, 440, 1.1), big(580, 530, 'one leaf at a time', 28))
def four(x, y, dx, p=3.2): return ''.join(el(x + i * dx, y + 14, 62, 26, '#f2e2bd') + ''.join(seed(k, x + i * dx + a * q, y + b * q, p, r) for a, b, r in ((-9, 2, 10), (0, -3, 70), (9, 2, -20), (2, 5, 40), (-4, -2, 0))) + big(x + i * dx, y + 75, k, 26) for i, (k, q) in enumerate((('rajma', 4), ('chana', 3.4), ('mustard', 2), ('rice', 3))))
save('flow.ch1', table(), four(120, 110, 185), rect(60, 260, 220, 130, '#c99a5e', 4), big(170, 430, 'cardboard', 26), pencil(330, 350), big(410, 430, 'pencil', 26), g(line([(0, 0), (90, -46)], 8) + line([(0, -46), (90, 0)], 8) + circ(-20, 8, 20, 'none') + circ(-20, -54, 20, 'none'), 560, 360), big(600, 430, 'scissors', 26), big(600, 462, '(grown-up)', 25), bowl(130, 490, 90), bowl(240, 490, 90), big(330, 520, '2 cups', 26, a='start'), circ(690, 500, 32, '#fff3c4'), circ(690, 500, 14, '#ead3a5'), big(640, 520, 'paper tape', 26, a='end'))
save('setup.ch1.0', table('#dfe5ec'), four(120, 170, 185, 4), big(400, 320, 'Roll? Slide? Stay? Fall through?', 32), sheet(230, 360, 240, 170), pencil(510, 480))
def piccard(x, y, k, p=6): return rect(x - 60, y - 45, 120, 90, PAPER, 6) + seed(k, x, y, p)
save('setup.ch1.1', table(), rect(70, 70, 330, 200, '#c99a5e', 4), big(235, 310, 'cardboard', 27), bowl(500, 130, 110), bowl(650, 130, 110), big(575, 212, 'cups', 27), pencil(470, 325), big(590, 345, 'pencil', 27), *[piccard(135 + i * 140, 430, k) for i, k in enumerate(('rajma', 'chana', 'mustard', 'rice'))], big(345, 520, 'pictures of the seeds', 27), circ(695, 430, 40, '#fff3c4'), circ(695, 430, 17, '#ead3a5'), big(695, 520, 'tape', 27))
save('setup.ch1.2', plate(400, 160, 150, 75), seed('chana', 400, 155, 8), big(400, 280, 'one seed, and nobody says which', 30), *[br(400, 300, 115 + i * 190, 395) for i in range(4)], *[piccard(115 + i * 190, 450, k, 7) for i, k in enumerate(('rajma', 'chana', 'mustard', 'rice'))], big(400, 560, 'Which picture will your friend reach?', 30))
# experiment 1
save('setup.e1.0', table(), *[bowl(110 + (i % 4) * 193, 130 + (i // 4) * 160, 120) + seed(k, 110 + (i % 4) * 193, 128 + (i // 4) * 160, 4.5) + big(110 + (i % 4) * 193, 222 + (i // 4) * 160, {'pepper': 'peppercorn'}.get(k, k), 26) for i, k in enumerate(('moong', 'rajma', 'jeera', 'chana', 'pepper', 'rice', 'mustard', 'masoor'))], rect(120, 420, 420, 125, PAPER, 6), big(330, 465, 'questions: ____', 30), big(330, 515, 'right names: ____', 30), pencil(580, 520))
save('setup.e1.1', rect(40, 30, 720, 430, PAPER, 8), qb(400, 90, 340, 'Is the seed small?', YEL, 32), br(310, 122, 215, 215, 'yes', dx=-45, size=32), br(490, 122, 585, 215, 'no', dx=42, size=32), *[rect(x - 125, 225, 250, 80, PAPER, 10, 'stroke-dasharray="10 8"') + big(x, 274, 'your question', 28) for x in (200, 600)], *[br(a, 308, b, 385, l) for a, b, l in ((160, 110, 'yes'), (240, 290, 'no'), (560, 510, 'yes'), (640, 690, 'no'))], *[big(x, 425, '...', 40) for x in (110, 290, 510, 690)], bowl(200, 495, 130), big(200, 590, 'yes', 30, GREEN), bowl(600, 495, 130), big(600, 590, 'no', 30, RED))
save('setup.e1.2', big(400, 70, 'Count both kinds of boxes', 34), rect(90, 170, 270, 130, YEL, 12), big(225, 230, 'question box', 32), big(225, 272, 'Is the seed ...?', 27), rect(440, 170, 270, 130, '#dcedc8', 12), big(575, 230, 'name box', 32), big(575, 272, 'rajma', 27), big(225, 410, 'how many? ____', 32), big(575, 410, 'how many? ____', 32))
save('setup.e1.3', table(), rect(60, 60, 330, 350, PAPER, 8), mini(68, 120, .39), big(225, 460, 'your key', 30), plate(570, 150, 110, 58), seed('masoor', 570, 146, 6), big(570, 250, 'one seed', 30), rect(440, 290, 290, 200, PAPER, 6), line([(440, 350), (730, 350)], 3), line([(440, 420), (730, 420)], 3), line([(565, 290), (565, 490)], 3), big(502, 330, 'bowl', 26), big(648, 330, 'name', 26), big(502, 396, '3', 30), big(585, 540, 'your table', 30))
save('setup.e1.4', rect(60, 50, 680, 490, PAPER, 8), qb(330, 130, 360, 'Is the seed small?', YEL, 32), thin(150, 150, 510, 110, RED, 8), br(330, 170, 330, 260), rect(110, 270, 440, 110, YEL, 10, 'stroke-dasharray="10 8"'), big(330, 336, 'your new question', 32), seed('pepper', 645, 325, 11), rect(600, 312, 90, 26, '#f3e3a5', 2, 'opacity=".75"'), big(645, 400, 'a seed to', 26), big(645, 430, 'compare with', 26), big(330, 470, 'count, shape or comparison', 30))
save('setup.e1.5', seed('methi', 150, 130, 14), big(150, 230, 'the 9th kind', 28), arrow(210, 130, 300, 130), g(tree8(False)[0], 280, 30, .62), *[rect(296 + i * 60, 295, 52, 50, '#dcedc8', 6) for i in range(8)], big(535, 395, 'your eight names', 30), big(400, 510, 'Where will this seed end?', 34))
# experiment 2
o2, X2 = tree8(False)
save('setup.e2.0', big(400, 50, 'Key A', 34), o2, *[rect(x - 42, 420, 84, 60, '#dcedc8', 8) + big(x, 459, 'name', 24) for x in X2], big(400, 545, 'Put your own questions in the circles.', 28))
save('setup.e2.1', big(620, 60, 'Key B', 34), *[qb(200 + i * 110, 90 + i * 130, 270, t, YEL, 27) + br(338 + i * 110, 90 + i * 130, 425 + i * 110, 90 + i * 130) + big(374 + i * 110, 74 + i * 130, 'yes', 25, GREEN) + qb(495 + i * 110, 90 + i * 130, 130, n, '#dcedc8', 27) + br(235 + i * 110, 120 + i * 130, 290 + i * 110, 188 + i * 130, 'no', dx=-38) for i, (t, n) in enumerate((('Is this a rajma?', 'rajma'), ('Is this a chana?', 'chana'), ('Is this a moong?', 'moong')))], big(545, 500, '. . .', 44), big(400, 570, 'Go on until all eight kinds have a name.', 28))
save('setup.e2.2', rect(110, 30, 580, 540, PAPER, 6), rect(110, 514, 580, 56, YEL, 4), *[line([(x, 30), (x, 570)], 3) for x in (330, 510)], *[line([(110, 82 + i * 54), (690, 82 + i * 54)], 3) for i in range(9)], big(220, 66, 'seed', 27), big(420, 66, 'key A', 27), big(600, 66, 'key B', 27), *[big(220, 119 + i * 54, {'pepper': 'peppercorn'}.get(k, k), 26) for i, k in enumerate(S8)], big(220, 552, 'total', 28))
# game
save('setup.g1.0', table('#cfe3d6'), *[rect(80 + i * 4, 110 - i * 4, 170, 230, '#4a62a8', 10) for i in range(5)], big(180, 220, '20', 50, '#fff'), big(175, 400, 'face down', 28), *[rect(330 + (i % 3) * 138, 70 + (i // 3) * 130, 128, 115, YEL, 8) + big(394 + (i % 3) * 138, 142 + (i // 3) * 130, '?', 44) for i in range(6)], big(530, 370, '6 helper cards', 28), rect(330, 405, 400, 140, PAPER, 6), line([(330, 450), (730, 450)], 3), *[line([(330 + i * 133, 405), (330 + i * 133, 545)], 3) for i in (1, 2)], *[big(397 + i * 133, 438, t, 24) for i, t in enumerate(('player 1', 'player 2', 'player 3'))])
save('setup.g1.1', table('#cfe3d6'), rect(90, 130, 200, 270, '#4a62a8', 12), big(190, 290, '?', 90, '#fff'), big(190, 460, 'the secret card', 28), bubble(360, 80, 370, 90, 'Is this being big?', 420, 31), bubble(360, 230, 370, 90, 'Vague! Ask again.', 640, 31), bubble(360, 380, 370, 90, 'Bigger than a crow?', 420, 31))
save('setup.g1.2', rect(90, 60, 620, 460, PAPER, 8), big(400, 120, 'round 1', 32), line([(90, 145), (710, 145)], 3), big(130, 220, 'questions:', 31, a='start'), *[line([(340 + i * 32, 185), (340 + i * 32, 235)], 6) for i in range(4)], big(130, 310, 'name found?', 31, a='start'), rect(360, 278, 44, 44, '#fff', 4), big(130, 400, 'points: 11 − 4 = 7', 31, a='start'), big(400, 480, 'You have 10 questions.', 31))
# story
save('story.0', rect(30, 20, 740, 560, '#fbeecb', 6), big(400, 62, "Ilakkiya's key", 32), br(320, 130, 205, 190, 'yes', dx=-48), br(480, 130, 560, 190, 'no', dx=42), qb(400, 105, 400, 'Separate leaflets on one stalk?', YEL, 24), qb(190, 225, 250, 'More than three?', YEL, 24), br(150, 250, 110, 330, 'yes', dx=-38), br(230, 250, 275, 330, 'no', dx=34), drum(65, 370, .55), big(110, 440, 'drumstick', 24), methi(275, 370, .7), big(290, 440, 'methi', 24), qb(570, 225, 320, 'Pairs, with small teeth?', YEL, 24), br(510, 250, 440, 330, 'yes', dx=-38), br(630, 250, 680, 330, 'no', dx=34), mint(385, 372, .8), big(430, 440, 'mint', 24), big(680, 375, '...', 44), big(680, 440, 'three more', 24), coriander(200, 520, .7, -20), big(265, 535, 'coriander and two other greens', 24, a='start'))
save('story.2', '<rect width="800" height="600" fill="#23263a"/>', *[path(f'M{x - 95},{y} C{x - 80},{y - 80} {x + 80},{y - 80} {x + 95},{y} Z', '#4f5a6e') for x, y in ((120, 230), (330, 230), (540, 230), (120, 380), (330, 380), (540, 380))], dot(740, 70, 14, '#ffe9a0'), dot(740, 70, 34, '#ffe9a033'), big(650, 140, 'a battery lamp, far away', 24, '#cfd6ea'), big(280, 90, 'six heaps in the dark', 30, '#cfd6ea'), circ(620, 450, 130, '#e9f0dd'), rect(575, 385, 90, 90, '#6fb36a', 6), rect(593, 403, 54, 54, '#b7dba8', 4), big(620, 515, 'mint stem,', 24), big(620, 543, 'cut across', 24), big(230, 500, 'four corners', 30, '#fff'), line([(330, 490), (565, 440)], 4, 'stroke="#fff"'))
# flashcards
save('term.2', key4(95), big(400, 565, 'a key for four seeds', 30))
save('term.4', big(400, 55, 'A balanced key', 34), *[thin(*a, *b, INK, 4) for a, b in (((400, 110), (205, 230)), ((400, 110), (595, 230)), ((205, 230), (108, 360)), ((205, 230), (302, 360)), ((595, 230), (497, 360)), ((595, 230), (691, 360)))], *[qb(x, y, w, t, YEL, 28) for x, y, w, t in ((400, 110, 180, '8 seeds'), (205, 230, 90, '4'), (595, 230, 90, '4'), (108, 360, 80, '2'), (302, 360, 80, '2'), (497, 360, 80, '2'), (691, 360, 80, '2'))], *[thin((108, 302, 497, 691)[i // 2], 387, 60 + i * 97, 450, INK, 4) + seed(k, 60 + i * 97, 475, 4) for i, k in enumerate(S8)], big(400, 560, 'Each question splits a group in half.', 29))
save('term.6', rect(180, 50, 440, 490, PAPER, 4), mango_leaf(400, 440, 1.9, -90), rect(350, 300, 100, 26, '#f3e3a5', 2, 'opacity=".8"'), rect(360, 448, 80, 24, '#f3e3a5', 2, 'opacity=".8"'), rect(455, 455, 150, 70, '#fff', 3), big(530, 485, 'mango', 26), big(530, 513, 'Madurai', 23), big(400, 580, 'one pressed, dried leaf on paper', 28))
save('term.28', path('M150,160 C110,230 90,270 90,310 A60,60 0 0 0 210,310 C210,270 190,230 150,160 Z', '#fdfbf2'), big(150, 430, 'a drop of curd', 28), arrow(235, 300, 325, 300), circ(545, 290, 205, '#fdfbf2'), *[g(rect(-45, -17, 90, 34, '#8fc36b', 17), x, y, 1, r) for x, y, r in ((450, 220, 30), (620, 180, -20), (640, 300, 60), (470, 360, -35), (590, 410, 10))], g(rect(-45, -17, 90, 34, '#f6c744', 17), 545, 285, 1), line([(545, 265), (545, 160)], 3), big(545, 148, 'one cell', 27), big(545, 550, 'bacteria, much bigger than in life', 27))
BAT = g(path('M0,-6 C-20,-40 -70,-46 -110,-10 C-90,-12 -84,4 -80,14 C-66,4 -54,8 -48,22 C-36,10 -22,14 -14,26 L0,40 L14,26 C22,14 36,10 48,22 C54,8 66,4 80,14 C84,4 90,-12 110,-10 C70,-46 20,-40 0,-6 Z', '#6b4a3a') + el(0, 8, 15, 24, '#8a6450') + circ(0, -20, 13, '#8a6450') + poly([(-11, -28), (-9, -46), (-2, -32)], '#8a6450') + poly([(11, -28), (9, -46), (2, -32)], '#8a6450') + dot(-5, -22, 2.5) + dot(5, -22, 2.5), 150, 130)
MOU = g(path('M-50,16 C-90,20 -96,-10 -120,-4', 'none', 5) + path('M-52,18 C-52,-30 10,-34 40,-10 L70,8 C66,20 50,22 40,22 L-40,22 Z', '#9a8a7c') + circ(24, -20, 13, '#c9b3a5') + dot(48, -2, 3.5) + dot(70, 8, 4), 390, 140)
from insects_l3 import butterfly
save('term.36', BAT, MOU, butterfly(660, 150, 1), big(150, 60, 'bat', 30), big(380, 60, 'mouse', 30), big(660, 60, 'butterfly', 30), *[line(p, 9, 'stroke="#7a5426"') for p in ([(150, 200), (265, 320)], [(385, 200), (265, 320)], [(265, 320), (420, 450)], [(660, 230), (420, 450)], [(420, 450), (420, 520)])], dot(265, 320, 14, RED), dot(420, 450, 14, RED), big(235, 335, 'ancestor of bat', 25, a='end'), big(235, 365, 'and mouse', 25, a='end'), big(450, 480, 'much older ancestor', 25, a='start'), big(450, 510, 'of all three', 25, a='start'), big(400, 575, 'long ago at the bottom, now at the top', 25))

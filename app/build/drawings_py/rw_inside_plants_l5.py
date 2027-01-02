"""Drawings for Inside a stem (sci.plants.inside-plants.L5): python3 rw_inside_plants_l5.py <out>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, poly, leaf, el
from l45_h4 import rect, path, dashed, thin, sun, pol, clock
from l5_two_strands import big
BL, GO, GR, SK, WO, HW, BK, IB, CA, SOIL, W = '#3f9be0', '#e0a92e', '#5fae4a', '#4f8f3a', '#ecd2a0', '#a8733f', '#6b4630', '#d9a066', '#2fae55', '#8a6242', '#fff'
DYE, PALE, ORA, GL = '#1d4f9a', '#f3efcf', '#f28a2e', '#e4f2fa'
P = {}
def B(x, y, s, size=25, col=INK, a='middle'):
    L = s.split('|'); return ''.join(big(x, y + i * (size + 5), t, size, col, a) for i, t in enumerate(L))
def tl(s): return B(400, 50, s, 30)
def A(x1, y1, x2, y2, col=INK, w=7):
    d = math.hypot(x2 - x1, y2 - y1); u, v = (x2 - x1) / d, (y2 - y1) / d; h = w * 2.8
    bx, by = x2 - u * h, y2 - v * h
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2:.1f},{y2:.1f} {bx - v * h * .6:.1f},{by + u * h * .6:.1f} {bx + v * h * .6:.1f},{by - u * h * .6:.1f}" fill="{col}"/>'
def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 6)
def bundle(cx, cy, r, deg, s=1, blue=BL, gold=GO):
    a, b = pol(cx, cy, r, deg), pol(cx, cy, r + 20 * s, deg)
    return circ(b[0], b[1], 9 * s, gold) + circ(a[0], a[1], 13 * s, blue)
def stem(cx, cy, R, n=10, s=1, **k): return circ(cx, cy, R, SK) + circ(cx, cy, R - 12 * s, PALE) + ''.join(bundle(cx, cy, R * .66, i * 360 / n, s, **k) for i in range(n))
def scatter(cx, cy, R, f=BL, n=46, r=7, face=PALE, skin=SK):
    b = circ(cx, cy, R, skin) + circ(cx, cy, R - 10, face)
    for i in range(n):
        q = (R - 24) * math.sqrt((i + .5) / n); a = i * 2.39996; b += f'<circle cx="{cx + q * math.cos(a):.1f}" cy="{cy + q * math.sin(a):.1f}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="2"/>'
    return b
def q(x, y, s=60): return B(x, y, '?', s, '#d9622b')
def glass(x, y, w=110, h=150, lev=.6, col=DYE):  # top left corner; water is see-through so the stem shows
    t = y + h * (1 - lev); return path(f'M{x},{y} L{x + w},{y} L{x + w - 10},{y + h} L{x + 10},{y + h} Z', GL) + f'<path d="M{x + 10 * (1 - lev) + 2},{t} L{x + w - 10 * (1 - lev) - 2},{t} L{x + w - 12},{y + h - 2} L{x + 12},{y + h - 2} Z" fill="{col}" opacity=".85"/>'
def table(y=480): return f'<rect class="o" x="-10" y="{y}" width="820" height="200" fill="#e0c390"/>'
def carrot(cx, y, L=200, w=34): return ''.join(thin(cx, y, cx + d, y - 60, GR, 8) for d in (-22, 0, 22)) + path(f'M{cx - w},{y + 8} Q{cx},{y - 14} {cx + w},{y + 8} L{cx + 5},{y + L} L{cx - 5},{y + L} Z', ORA)
def cori(cx, y, L=230, lf=True): return thin(cx, y, cx, y + L, SK, 9) + (''.join(leaf(cx + dx, y + dy, 30, 17, r) for dx, dy, r in ((-30, 30, 20), (30, 50, -20), (0, -8, 90))) if lf else '')
def caul(cx, y, L=230): return path(f'M{cx - 11},{y + L} L{cx - 15},{y + 60} L{cx + 15},{y + 60} L{cx + 11},{y + L} Z', '#eef3d6') + path(f'M{cx},{y + 100} C{cx - 90},{y + 80} {cx - 80},{y - 30} {cx},{y - 30} C{cx + 80},{y - 30} {cx + 90},{y + 80} {cx},{y + 100} Z', '#8fc06a') + thin(cx, y + 95, cx, y, '#eef3d6', 9)
def twig(cx, y, L, w=22): return rect(cx - w / 2, y, w, L, '#8a6a3c', 4) + ''.join(leaf(cx + s * 48, y + 20 + i * 46, 36, 18, -s * 25) for i, s in enumerate((-1, 1, -1, 1))) 
def knife(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path('M0,0 L120,0 Q150,0 160,22 L0,22 Z', '#cfd6dd') + rect(-70, -3, 72, 28, '#6b4630', 6) + '</g>'
def lens(x, y, r=42): return thin(x + r * .7, y + r * .7, x + r * 1.7, y + r * 1.7, '#8a5a34', 14) + f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#e6f4fc" fill-opacity=".6"/>'
def pencil(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, -9, 100, 18, '#f2c14e', 2) + poly([(100, -9), (124, 0), (100, 9)], '#f7e3c0') + rect(-16, -9, 16, 18, '#f09ab0', 3) + '</g>'
def ruler(x, y, w=200, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, w, 34, '#f6dc7c', 3) + ''.join(thin(i, 0, i, 14 if k % 5 == 0 else 8, INK, 2) for k, i in enumerate(range(10, int(w), 10))) + '</g>'
def crown(cx, cy, s=1, f=GR): return ''.join(circ(cx + a * s, cy + b * s, r * s, f) for a, b, r in ((-60, 15, 48), (60, 15, 48), (-28, -30, 52), (32, -32, 52))) + f'<circle cx="{cx}" cy="{cy + 5 * s}" r="{58 * s}" fill="{f}"/>'
def roots(cx, y, s=1, col=BK, w=9): return ''.join(path(f'M{cx + a * .2 * s},{y} Q{cx + a * .5 * s},{y + 30 * s} {cx + a * s},{y + b * s}', w=w * s, col=col) for a, b in ((-95, 55), (-45, 85), (0, 95), (45, 85), (95, 55)))
def potato(cx, cy): return el(cx, cy, 85, 52, '#c9a063') + dot(cx - 30, cy + 8, 5) + dot(cx + 28, cy + 16, 5)
def banana(x, y): return path(f'M{x},{y} Q{x + 130},{y + 150} {x + 330},{y + 70} L{x + 338},{y + 100} Q{x + 130},{y + 230} {x - 28},{y + 24} Z', '#fbf3cf') + ''.join(path(f'M{x - 4 - k * 8},{y + 12 + k * 6} Q{x + 130 - k * 2},{y + 166 + k * 15} {x + 322},{y + 80 + k * 5}', w=3, col='#cdb878') for k in range(3))
def plant(cx, top, soil):
    b = thin(cx, top, cx, soil, SK, 26) + roots(cx, soil, 1, '#c79a62', 11)
    return b
# ---- hook, cards
def hook():
    b = f'<rect x="0" y="400" width="800" height="200" fill="#cfe0a5"/>' + B(210, 48, 'hollow trunk: still green', 26) + B(600, 48, 'ring of bark gone: dying', 26)
    b += path('M140,420 L150,220 L270,220 L285,420 Z', BK) + el(212, 350, 38, 74, '#2a1c14') + crown(210, 180, 1.25)
    b += path('M570,420 L576,200 L628,200 L636,420 Z', BK) + rect(572, 318, 62, 22, WO, 0) + ''.join(path(f'M602,215 Q{602 + a * .4},170 {602 + a},{y}', w=9, col=BK) for a, y in ((-95, 130), (-40, 95), (45, 95), (95, 135)))
    b += ''.join(leaf(x, y, 18, 9, 30, '#c9a63c') for x, y in ((505, 140), (560, 100), (650, 105), (700, 150), (530, 440), (680, 450), (610, 455)))
    return b + lead(700, 318, 636, 328) + B(715, 270, 'bark cut off|all round', 23)
P['hook'] = hook
def e0():
    return tl('The cut face of a stem') + stem(330, 325, 220, 10, 1.5) + lead(620, 170, 509, 203) + B(630, 178, 'skin', 26, a='start') + lead(620, 300, 492, 283) + B(630, 300, 'bundle|of pipes', 26, a='start') + lead(620, 440, 372, 390) + B(630, 440, 'ground|tissue', 26, a='start')
P['expl.0'] = e0
def e00():
    b = tl('Three tissues, close up') + ''.join(rect(40 + i * 54, 180, 54, 40, '#a9d48a', 3) for i in range(4)) + rect(40, 166, 216, 14, '#f6f1c0', 3)
    b += B(148, 130, 'wax', 24) + thin(148, 138, 148, 172) + ''.join(rect(40 + i * 54, 220, 54, 120, '#eef3d6', 6) for i in range(4)) + B(148, 400, 'skin: flat,|fits tightly', 25)
    b += ''.join(rect(310 + i * 46, 130, 40, 210, c, 4) for i, c in enumerate((BL, BL, GO, GO))) + B(400, 400, 'pipes:|long, thin', 25)
    for x, y in ((590, 180), (680, 175), (560, 265), (645, 262), (728, 260)): b += circ(x, y, 44, PALE) + ''.join(el(x + a, y + c, 10, 8, '#fff') for a, c in ((-12, -10), (14, 2), (-6, 18)))
    return b + B(655, 400, 'ground tissue: round,|stores food grains', 25)
P['expl.0.0'] = e00
def bigbundle(cx, cy, s=1):
    b = el(cx, cy, 200 * s, 130 * s, PALE)
    b += ''.join(circ(cx + x * s, cy + y * s, r * s, BL) for x, y, r in ((-120, 0, 40), (-50, -52, 42), (-50, 50, 42), (-28, 0, 12))) + ''.join(circ(cx + x * s, cy + y * s, 15 * s, GO) for x, y in ((70, -60), (105, -32), (70, -20), (108, 8), (72, 22), (105, 46), (68, 62), (142, -10), (140, 30)))
    return b
def e1():
    b = tl('One bundle has two kinds of pipe') + stem(145, 320, 115, 8, 1) + f'<circle cx="230" cy="320" r="40" fill="none" stroke="#d9622b" stroke-width="6"/>' + dashed([(240, 281), (420, 190)], '#d9622b', 4) + dashed([(240, 359), (420, 450)], '#d9622b', 4)
    b += bigbundle(545, 320) + B(145, 480, 'the whole stem', 25) + B(450, 150, 'xylem: water', 26, '#1d6fb5') + thin(455, 160, 480, 230) + B(672, 150, 'phloem: sugar', 26, '#96660a') + thin(665, 160, 645, 250)
    return b + A(420, 520, 350, 520) + B(430, 528, 'to the middle', 24, a='start') + A(715, 560, 785, 560) + B(700, 568, 'to the skin', 24, a='end')
P['expl.1'] = e1
def wplant(label=False):
    b = f'<rect x="0" y="430" width="800" height="170" fill="{SOIL}"/>' + sun(95, 140, 40) + plant(400, 110, 430) + leaf(270, 240, 115, 48, 15) + leaf(400, 95, 34, 20, 90, '#9ad07a') + path('M410,250 Q470,215 530,215', w=12, col=SK) + circ(570, 218, 46, '#e8593b')
    return b
def e10():
    b = tl('Water goes up, sugar goes where it is needed') + wplant()
    b += A(393, 500, 393, 290, BL, 8) + A(392, 268, 300, 246, BL, 7) + A(330, 222, 404, 205, GO, 7) + A(412, 232, 516, 200, GO, 7) + A(409, 275, 409, 505, GO, 8)
    return b + B(650, 226, 'fruit', 26, a='start') + B(150, 320, 'leaf: makes|sugar', 26) + B(600, 490, 'roots', 28, '#fff') .replace('stroke-width:0', 'stroke:none') + B(600, 340, 'blue: water', 26, '#1d6fb5') + B(600, 380, 'gold: sugar', 26, '#96660a')
P['expl.1.0'] = e10
def spiral(x, y, w, h, n, col='#8a5a34'): return ''.join(thin(x, y + (i + .8) * h / n, x + w, y + (i + .2) * h / n, col, 6) for i in range(n))
def e2():
    b = tl('How one cell becomes a water pipe')
    for i, (x, s) in enumerate(((100, '1. young|living cell'), (300, '2. it grows|long'.replace('it grows', 'grown')), (500, '3. thick wall|with lignin'), (700, '4. dead, empty,|water inside'))):
        h = 110 if i == 0 else 300; y = 420 - h
        b += rect(x - 45, y, 90, h, (BL if i == 3 else '#cfe9b0'), 10)
        if i < 3: b += circ(x, y + h / 2, 20, '#a07cc0') + ''.join(dot(x + a, y + h / 2 + c, 6, '#5fae4a') for a, c in ((-28, -30), (28, 24), (-24, 36)) )
        if i > 1: b += spiral(x - 45, y, 90, h, 8)
        if i == 3: b += A(x, 400, x, 150, '#fff', 8)
        b += B(x, 470, s, 24)
        if i < 3: b += A(x + 65, 300, x + 128, 300)
    return b + lead(215, 560, 110, 372) + B(225, 568, 'nucleus: holds the instructions', 23, a='start')
P['expl.2'] = e2
def e20():
    b = tl('Many short cells, one long pipe') + ''.join(rect(180, 100 + i * 80, 90, 80, '#dbeaf4', 4) for i in range(5)) + A(310, 300, 450, 300) + rect(500, 100, 90, 400, '#dbeaf4', 4) + f'<rect x="504" y="104" width="82" height="392" fill="{BL}"/>'
    b += ''.join(thin(500, 100 + i * 80, 510, 100 + i * 80, INK, 4) + thin(580, 100 + i * 80, 590, 100 + i * 80, INK, 4) for i in range(1, 5)) + A(545, 485, 545, 120, '#fff', 9)
    return b + B(225, 545, 'five dead cells,|walls between them', 24) + B(545, 545, 'end walls gone:|one vessel', 24) + lead(95, 220, 200, 180) + B(75, 250, 'end wall', 24)
P['expl.2.0'] = e20; P['term.7'] = lambda: tl('One vessel: many cells, one open tube') + rect(330, 90, 140, 440, '#dbeaf4', 4) + f'<rect x="334" y="94" width="132" height="432" fill="{BL}" opacity=".55"/>' + spiral(330, 90, 140, 440, 14) + ''.join(thin(330, y, 346, y, INK, 6) + thin(454, y, 470, y, INK, 6) for y in (200, 310, 420)) + A(400, 510, 400, 110, '#fff', 10) + lead(560, 200, 466, 200) + B(575, 195, 'one cell ends|and the next begins', 23, a='start') + lead(250, 330, 334, 330) + B(240, 325, 'spiral of|thicker wall', 24, a='end')
def e3():
    b = tl('The pull on the water also pulls the walls in')
    b += path('M150,110 L150,230 Q190,310 150,390 L150,500 L270,500 L270,390 Q230,310 270,230 L270,110 Z', '#dbeaf4') + A(210, 220, 210, 120, BL, 10) + A(95, 310, 165, 310, '#d9622b', 8) + A(325, 310, 255, 310, '#d9622b', 8)
    b += rect(530, 110, 120, 390, '#dbeaf4', 4) + spiral(530, 110, 120, 390, 11) + A(590, 480, 590, 130, BL, 12) + A(475, 310, 525, 310, '#d9622b', 8) + A(705, 310, 655, 310, '#d9622b', 8)
    return b + B(210, 545, 'soft wall:|the pipe folds', 25) + B(590, 545, 'hard spiral of lignin:|the pipe stays open', 25)
P['expl.3'] = e3
def e4():
    b = tl('Cut above the water line') + table(510) + glass(230, 300, 170, 210, .62) + cori(315, 120, 372) 
    b += thin(180, 380, 470, 380, BL, 4) + B(485, 388, 'water line', 26, '#1d6fb5', 'start') + dashed([(180, 262), (470, 262)], '#d9622b', 5) + B(485, 270, 'cut here', 28, '#d9622b', 'start') + A(160, 322, 160, 268, INK, 4) + A(160, 322, 160, 376, INK, 4) + B(140, 330, '3 cm', 26, a='end')
    return b + B(485, 470, 'here colour can|soak in from the side', 24, a='start')
P['expl.4'] = e4
def e40():
    b = tl('Claim, evidence, reasoning')
    for i, (h, t, c) in enumerate((('Claim', 'Water goes up a stem|in separate pipes.', '#cfe6f7'), ('Evidence', 'Only small dots were|coloured. The rest was pale.', '#fbe3a8'), ('Reasoning', 'If it soaked up like a sponge,|the whole face would be blue.', '#d6ecc4'))):
        y = 90 + i * 165; b += rect(40, y, 720, 140, c, 16) + B(65, y + 80, h, 30, a='start') + B(480, y + 62, t, 25)
    return b
P['expl.4.0'] = e40
def sieve(cx, y0, n=3, w=110, h=140, cc=True):
    b = ''
    for i in range(n):
        y = y0 + i * h; b += rect(cx - w / 2, y, w, h, '#f6dd95', 6)
        if cc: b += rect(cx + w / 2 + 3, y + 30, 46, h - 60, '#cfe9b0', 8) + circ(cx + w / 2 + 26, y + h / 2, 13, '#a07cc0') + ''.join(thin(cx + w / 2 - 6, y + h / 2 + d, cx + w / 2 + 10, y + h / 2 + d, INK, 3) for d in (-20, 20))
    for i in range(1, n): b += f'<rect x="{cx - w / 2}" y="{y0 + i * h - 7}" width="{w}" height="14" fill="{INK}"/>' + ''.join(f'<rect x="{cx - w / 2 + 12 + k * (w - 24) / 4 - 5:.0f}" y="{y0 + i * h - 8}" width="10" height="16" fill="#f6dd95"/>' for k in range(5))
    return b
def e5(): return tl('A food pipe: living cells in a line') + sieve(360, 95, 3) + A(360, 130, 360, 490, '#b87a10', 9) + lead(230, 170, 318, 170) + B(220, 165, 'sieve tube|cell', 25, a='end') + lead(230, 290, 306, 240) + B(220, 300, 'wall with|holes', 25, a='end') + lead(560, 165, 430, 165) + B(572, 160, 'companion cell', 25, a='start') + lead(560, 305, 441, 305) + B(572, 300, 'nucleus of the|companion cell', 25, a='start') + B(360, 560, 'gold arrow: sugary sap', 25, '#96660a')
P['expl.5'] = e5
def e50():
    b = tl('Looking down each pipe') + circ(220, 300, 140, '#f6dd95') + ''.join(circ(*(220 + r * math.cos(a * 2 * math.pi / n + .2), 300 + r * math.sin(a * 2 * math.pi / n + .2)), 15, '#4a3510') for n, r in ((1, 0), (6, 52), (12, 104)) for a in range(n))
    return b + circ(580, 300, 140, '#8a5a34') + circ(580, 300, 116, '#dff0fb') + B(220, 490, 'food pipe (phloem):|a wall with holes', 26) + B(580, 490, 'water pipe (xylem):|open all the way', 26)
P['expl.5.0'] = e50
def e6():
    b = tl('From a source to the sinks') + wplant() + A(330, 222, 388, 208, GO, 7) + A(404, 228, 516, 196, GO, 8) + A(400, 260, 400, 505, GO, 9) + B(190, 325, 'leaf in the sun:|SOURCE', 26) + B(665, 300, 'fruit: SINK', 26) + A(400, 190, 400, 125, GO, 8) + B(540, 108, 'growing tip: SINK', 25) 
    return b + rect(520, 470, 200, 50, '#fff6e0', 10) + B(620, 504, 'roots: SINK', 26)
P['expl.6'] = e6
def e60():
    b = tl('One carrot, two seasons') + f'<rect x="0" y="330" width="800" height="270" fill="{SOIL}"/>' + thin(400, 80, 400, 600, INK, 3)
    b += ''.join(path(f'M200,330 Q{200 + a * .4},230 {200 + a},{y}', w=9, col=SK) + leaf(200 + a, y, 34, 17, r) for a, y, r in ((-90, 200, 20), (-35, 150, 70), (40, 150, -70), (92, 200, -20))) + path('M150,335 Q200,312 250,335 L206,520 L194,520 Z', ORA) + A(200, 250, 200, 440, '#ffd84a', 9)
    b += thin(600, 330, 600, 150, SK, 12) + ''.join(thin(600, 180, 600 + a, 125, SK, 5) + circ(600 + a, 120, 17, '#fff') for a in (-60, -30, 0, 30, 60)) + leaf(560, 280, 34, 16, 20) + path('M558,335 Q600,314 642,335 L606,500 L594,500 Z', '#e9a765') + A(600, 450, 600, 200, '#ffd84a', 9)
    return b + ''.join(rect(x - 155, 532, 310, 60, '#fff6e0', 10) + B(x, 570, s, 24) for x, s in ((200, 'season 1: carrot = sink'), (600, 'season 2: = source'))) + B(700, 130, 'flower', 24, a='start')
P['expl.6.0'] = e60
def e7():
    b = tl('Pressure pushes the sap along') + rect(200, 230, 400, 130, '#f6dd95', 10) + ''.join(f'<rect x="{x}" y="230" width="10" height="130" fill="{INK}"/>' + ''.join(f'<rect x="{x - 1}" y="{y}" width="12" height="12" fill="#f6dd95"/>' for y in range(244, 350, 24)) for x in (330, 460))
    b += ''.join(dot(215 + (i * 37) % 105, 245 + (i * 53) % 105, 8, '#b87a10') for i in range(16)) + ''.join(dot(x, y, 8, '#b87a10') for x, y in ((370, 260), (420, 325), (385, 335), (430, 255), (500, 330), (560, 260)))
    b += leaf(95, 295, 75, 38, 0) + ''.join(path(f'M640,295 Q700,295 {x},{y}', w=9, col='#c79a62') for x, y in ((760, 230), (775, 300), (760, 365))) + A(300, 295, 560, 295, INK, 9)
    b += A(155, 180, 235, 222, GO, 8) + B(110, 170, 'sugar in', 25, '#96660a') + A(290, 450, 290, 368, BL, 9) + B(290, 485, 'water in', 25, '#1d6fb5') + A(570, 222, 640, 170, GO, 8) + B(690, 160, 'sugar out', 25, '#96660a') + A(540, 368, 540, 450, BL, 9) + B(540, 485, 'water out', 25, '#1d6fb5')
    return b + B(95, 375, 'leaf', 26) + B(715, 415, 'root', 26) + B(250, 545, 'high pressure', 28) + B(560, 545, 'low pressure', 28)
P['expl.7'] = e7
def rootx(cx, cy, R): return circ(cx, cy, R, '#d8b98a') + circ(cx, cy, R - 9, PALE) + ''.join(poly([(pol(cx, cy, 10, a - 90)), pol(cx, cy, R * .42, a), pol(cx, cy, 10, a + 90)], BL) for a in (0, 90, 180, 270)) + dot(cx, cy, 13, BL) + ''.join(circ(*pol(cx, cy, R * .32, a), 9, GO) for a in (45, 135, 225, 315))
def stalkx(cx, cy):
    b = path(f'M{cx - 110},{cy - 70} Q{cx - 110},{cy + 100} {cx},{cy + 100} Q{cx + 110},{cy + 100} {cx + 110},{cy - 70} Q{cx},{cy + 20} {cx - 110},{cy - 70} Z', PALE, 10, SK)
    for a in (-66, -33, 0, 33, 66): x, y = cx + 78 * math.sin(math.radians(a)) * 1.02, cy - 18 + 78 * math.cos(math.radians(a)); u, v = math.sin(math.radians(a)), math.cos(math.radians(a)); b += circ(x + u * 15, y + v * 15 - 2, 7, GO) + circ(x, y - 2, 10, BL)
    return b
def e8(): return tl('Where the pipes sit') + rootx(135, 270, 110) + stem(400, 270, 115, 10, .9) + stalkx(665, 260) + B(135, 440, 'root:|in the centre', 26) + B(400, 440, 'stem: in a ring|near the outside', 26) + B(665, 440, 'leaf stalk:|in a curve', 26) + B(400, 565, 'blue: water pipes, gold: food pipes', 24)
P['expl.8'] = e8
def e80(): return tl('Bending a stem') + path('M130,420 Q400,110 670,420', w=86, col=INK) + path('M130,420 Q400,110 670,420', w=78, col='#a9d48a') + path('M130,420 Q400,110 670,420', w=4, col=INK, extra='stroke-dasharray="10 9"') + A(330, 190, 215, 255, '#d9622b', 8) + A(470, 190, 585, 255, '#d9622b', 8) + B(400, 140, 'outer side: stretched', 27, '#b8441a') + A(270, 400, 345, 345, '#1d6fb5', 8) + A(530, 400, 455, 345, '#1d6fb5', 8) + B(400, 450, 'inner side: squeezed', 27, '#1d6fb5') + lead(640, 530, 620, 368) + B(520, 560, 'the middle line hardly changes', 26)
P['expl.8.0'] = e80
def netleaf(cx, cy, s=1): return f'<g transform="translate({cx} {cy}) scale({s})">' + path('M-120,0 Q-40,-80 120,0 Q-40,80 -120,0 Z', GR) + thin(-118, 0, 112, 0, '#eaf5d6', 5) + ''.join(thin(x, 0, x + 32, sg * h, '#eaf5d6', 3) for x, h in ((-85, 24), (-50, 36), (-12, 34), (28, 24)) for sg in (-1, 1)) + ''.join(path(f'M-58,{sg * 18} L-38,{sg * 12} L-28,{sg * 24} L2,{sg * 12} L12,{sg * 22} L40,{sg * 9}', w=2, col='#eaf5d6') for sg in (-1, 1)) + '</g>'
def strleaf(cx, cy, s=1): return f'<g transform="translate({cx} {cy}) scale({s})">' + path('M-150,0 Q-60,-50 150,0 Q-60,50 -150,0 Z', GR) + ''.join(path(f'M-146,0 Q-60,{k * 11} 140,0', w=3, col='#eaf5d6') for k in range(-3, 4)) + '</g>'
def e9(): return tl('Two kinds of stem, two kinds of leaf') + stem(200, 220, 125, 10, .9) + scatter(600, 220, 125) + netleaf(200, 440) + strleaf(600, 440) + B(200, 380, 'bundles in a ring', 25) + B(600, 380, 'bundles scattered', 25) + B(200, 520, 'veins like a net|(mango, hibiscus)', 24) + B(600, 520, 'straight veins|(sugarcane, coconut)', 24)
P['expl.9'] = e9
def nail(x, y): return rect(x - 30, y - 5, 36, 10, '#9aa3ad', 2) + rect(x - 36, y - 11, 8, 22, '#9aa3ad', 2)
def trees(quest=False):
    b = f'<rect x="0" y="500" width="800" height="100" fill="#cfe0a5"/>' + rect(188, 300, 34, 205, BK, 2) + crown(205, 265, .7) + rect(552, 200, 46, 305, BK, 2) + crown(575, 160, 1) + nail(190, 420) + (q(480, 440) + q(650, 330) if quest else nail(554, 420) + dashed([(60, 420), (150, 420)]) + dashed([(226, 420), (514, 420)]))
    b += B(205, 555, 'now' if quest else 'small tree', 26) + B(575, 555, 'ten years later', 26) + A(285, 460, 285, 498, INK, 4) + A(285, 460, 285, 424, INK, 4) + B(300, 470, '1 metre', 25, a='start')
    return b
def e10n(): return tl('The nail stays where it was') + trees() + ''.join(dot(x, y, 11, '#ffe14a') for x, y in ((170, 228), (228, 226), (540, 84), (610, 82), (160, 275), (680, 165), (470, 165))) + B(290, 125, 'yellow: growing tips', 24)
P['expl.10'] = e10n
def wedge(lab, arrows=False, green=False):
    b = ''
    cols = (HW, WO, CA, IB, BK) if not green else (HW, WO, '#3fb54a', '#3fb54a', BK)
    for r, c in zip((230, 380, 392, 425, 480), cols): pass
    for r, c in reversed(list(zip((210, 370, 384, 424, 480), cols))): b += path(f'M60,300 L{60 + r * math.cos(.5):.0f},{300 - r * math.sin(.5):.0f} A{r},{r} 0 0 1 {60 + r * math.cos(.5):.0f},{300 + r * math.sin(.5):.0f} Z', c)
    return b
LAY = ((150, 300, 'heartwood'), (350, 300, 'sapwood'), (437, 300, 'cambium'), (464, 300, 'inner bark'), (512, 300, 'outer bark'))
def e11():
    b = tl('A piece cut from a trunk') + wedge(0) + A(425, 260, 340, 260, '#1d6fb5', 9) + A(430, 345, 478, 345, '#96660a', 9).replace('#96660a', '#ffd84a')
    for (x, y, s), (tx, ty) in zip((( 210, 330, 'wood (xylem)'), (434, 300, 'cambium: thin, alive'), (466, 300, 'inner bark (phloem)'), (515, 320, 'outer bark (cork)')), ((130, 540), (590, 110), (590, 220), (590, 480))): b += lead(tx if tx < 200 else tx - 12, ty - 8 if tx > 200 else ty - 25, x, y) + B(tx, ty, s.replace(': ', ':|').replace(' (', '|('), 25, a='start' if tx > 200 else 'middle')
    return b + B(330, 562, 'blue arrow: new wood goes inward', 23, '#1d6fb5', 'start') + B(330, 590, 'yellow arrow: new phloem goes outward', 23, '#96660a', 'start')
P['expl.11'] = e11; P['term.17'] = e11
def e110():
    b = tl('When a cambium cell divides')
    for y, side in ((110, 0), (350, 1)):
        b += rect(70, y + 40, 90, 90, CA, 6) + A(180, y + 85, 245, y + 85) + rect(270, y + 40, 90, 90, CA, 6) + rect(360, y + 40, 90, 90, CA, 6) + A(470, y + 85, 535, y + 85)
        b += (rect(560, y + 40, 90, 90, BL, 6) + spiral(560, y + 40, 90, 90, 4) + rect(650, y + 40, 90, 90, CA, 6) if not side else rect(560, y + 40, 90, 90, CA, 6) + rect(650, y + 40, 90, 90, GO, 6))
        b += B(605 if not side else 695, y + 165, 'new wood cell' if not side else 'new phloem cell', 24) + B(115, y + 165, 'cambium', 24) + B(360, y + 165, 'two cells', 24)
    return b + A(560, 325, 490, 325, INK, 5) + B(480, 333, 'to the middle', 23, a='end') + A(680, 565, 750, 565, INK, 5) + B(670, 573, 'to the bark', 23, a='end')
P['expl.11.0'] = e110
def e12():
    b = tl('What is alive in a trunk?') + circ(290, 325, 235, BK) + circ(290, 325, 205, '#3fb54a') + circ(290, 325, 176, WO) + circ(290, 325, 95, HW) + ''.join(thin(*pol(290, 325, 100, a), *pol(290, 325, 172, a), '#3fb54a', 3) for a in range(0, 360, 20))
    for y, s, (x2, y2) in ((120, 'outer bark:|dead', (430, 142)), (220, 'inner bark and|cambium: alive', (463, 245)), (350, 'sapwood: dead pipes,|a few living cells', (430, 350)), (490, 'heartwood:|dead', (340, 380))): b += lead(545, y - 5, x2, y2) + B(555, y, s, 23, a='start')
    return b + B(660, 575, 'green = alive', 26, '#2c8a38')
P['expl.12'] = e12
def e120():
    b = tl('A hollow trunk, cut across') + circ(290, 325, 235, BK) + circ(290, 325, 205, '#3fb54a') + circ(290, 325, 176, WO) + circ(290, 325, 112, '#2a1c14') + ''.join(dot(*pol(290, 325, r, a + r), 7, BL) for r in (130, 156) for a in range(0, 360, 20))
    for y, s, (x2, y2) in ((150, 'outer bark', (440, 155)), (240, 'living layer', (465, 250)), (350, 'sapwood: blue dots|carry water', (440, 350)), (490, 'empty: the heartwood|has rotted away', (350, 380))): b += lead(540, y - 5, x2, y2) + B(550, y, s, 23, a='start')
    return b.replace('<circle cx="350" cy="380" r="6" fill="#1f2440"/>', '<circle cx="350" cy="380" r="8" fill="#fff"/>')
P['expl.12.0'] = e120
def e13():
    b = tl('Water gets past the gap, sugar does not') + f'<rect x="0" y="490" width="800" height="110" fill="{SOIL}"/>' + roots(330, 488, .9, BK, 16)
    b += path('M210,80 L210,230 Q195,290 225,306 L435,306 Q465,290 450,230 L450,80 Z', BK) + rect(210, 360, 240, 132, BK, 0) + path('M228,80 L228,230 Q215,285 240,302 L420,302 Q445,285 432,230 L432,80 Z', IB) + rect(228, 364, 204, 128, IB, 0) + rect(260, 80, 140, 412, WO, 0)
    b += ''.join(A(x, 480, x, 100, BL, 9) for x in (295, 330, 365)) + ''.join(A(x, 100, x, 290, '#b8740a', 9) for x in (244, 416))
    b += lead(560, 140, 365, 140) + B(570, 138, 'wood: water|goes up', 24, '#1d6fb5', 'start') + lead(560, 245, 420, 245) + B(570, 243, 'inner bark: sugar|comes down, stops', 24, '#96660a', 'start') + lead(560, 335, 405, 335) + B(570, 340, 'bark is gone', 24, a='start') + B(95, 275, 'swollen', 25) + A(150, 268, 198, 268, INK, 5)
    return b + rect(540, 500, 250, 76, '#fff6e0', 10) + B(665, 532, 'the roots get|no sugar', 24)
P['expl.13'] = e13
def gtree(x, leafcol, ring, dead):
    b = rect(x - 18, 260, 36, 180, BK, 2) + (rect(x - 18, 350, 36, 16, WO, 0) if ring else '') + roots(x, 440, .75, '#4a423c' if dead else '#c79a62', 9)
    return b + (crown(x, 220, .95, leafcol) if not dead else ''.join(path(f'M{x},275 Q{x + a * .4},220 {x + a},{y}', w=8, col=BK) for a, y in ((-80, 170), (-32, 130), (36, 130), (80, 175))))
def e130(): return tl('The roots starve first') + f'<rect x="0" y="440" width="800" height="160" fill="#b99570"/>' + gtree(135, GR, 0, 0) + gtree(400, GR, 1, 0) + gtree(665, GR, 1, 1) + B(135, 560, 'whole bark', 24) + B(400, 560, 'ring cut: still green', 24) + B(665, 560, 'roots dead, then leaves', 23) + A(235, 330, 300, 330) + A(500, 330, 565, 330)
P['expl.13.0'] = e130
def e14():
    b = tl('Three rings, close up'); x = 60
    for k in range(3):
        for w, c in ((64, '#fbeecb'), (56, '#f2dcae'), (44, '#dcb880'), (26, '#b98a52'), (18, '#8a5c30'), (14, '#6e4522')): b += ''.join(f'<rect x="{x}" y="{150 + j * 52}" width="{w}" height="52" fill="{c}" stroke="#6e4522" stroke-width="{2 + (64 - w) / 12:.1f}"/>' for j in range(5)); x += w
        b += thin(x, 130, x, 430, '#d9622b', 6)
    b += A(60, 470, 278, 470, INK, 5) + A(278, 470, 64, 470, INK, 5) + B(170, 510, 'one ring =|one season', 25) + lead(330, 110, 320, 180) + B(330, 100, 'early: wide, pale', 24) + lead(620, 110, 484 + 0, 180) + B(620, 100, 'late: narrow, dark', 24)
    return b + B(560, 490, 'orange line: growth stopped,|then started again', 24, '#b8441a')
P['expl.14'] = e14
def rings(cx, cy, ws, s, face='#f0d9ab', ln='#8a5c30'):
    R = sum(ws) * s; b = circ(cx, cy, R + 16, BK); r = R; 
    for w in reversed(ws): b += f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{face}" stroke="{ln}" stroke-width="5"/>'; r -= w * s
    return b + dot(cx, cy, 4, ln)
def e140(): return tl('A stump with one narrow ring') + rings(290, 330, (6, 6, 5, 6, 1.9, 6, 5), 6) + lead(560, 200, 290 + 6 * 24 * math.cos(.5), 330 - 6 * 24 * math.sin(.5)) + B(570, 195, 'narrow ring: a year|with little rain', 24, a='start') + lead(560, 340, 290 + 6 * 15, 340) + B(570, 345, 'wide ring: a|good year', 24, a='start') + lead(560, 470, 480, 455) + B(570, 475, 'bark', 24, a='start')
P['expl.14.0'] = e140
def e15():
    b = tl('Counting can go wrong') + rings(135, 260, (5, 5, 5, 5), 5) + circ(400, 260, 116, BK) + circ(400, 260, 100, '#f0d9ab') + rings(665, 260, (5, 5, 5, 5), 5) + f'<circle cx="665" cy="260" r="62" fill="none" stroke="#d9622b" stroke-width="4" stroke-dasharray="9 6"/>'
    return b + B(135, 430, 'clear rings:|4 years', 25) + B(400, 430, 'grew all year:|no clear rings', 25) + B(665, 430, 'orange: a false ring|from a dry spell', 25) + B(665, 510, '(4 years, looks like 5)', 23)
P['expl.15'] = e15
def strip(x, y, ws, k=6):
    b = rect(x, y, sum(ws) * k, 80, '#f0d9ab', 2)
    for w in ws[:-1]: x += w * k; b += thin(x, y, x, y + 80, '#8a5c30', 6)
    return b
def e16():
    ser = [4, 7, 3, 5, 2, 6, 3, 7, 2, 2, 6, 4, 7, 3, 2, 5, 7, 4, 6, 3, 5, 6, 2, 7]; k = 6; cum = lambda n: 60 + sum(ser[:n]) * k
    b = tl('Matching rings, older and older') + f'<rect x="{cum(13)}" y="90" width="{cum(17) - cum(13)}" height="280" fill="#fbd9a0"/><rect x="{cum(6)}" y="230" width="{cum(10) - cum(6)}" height="280" fill="#fbd9a0"/>'
    b += strip(cum(13), 110, ser[13:], k) + strip(cum(6), 250, ser[6:17], k) + strip(cum(0), 390, ser[:10], k) + B(cum(13) - 15, 160, 'living tree', 25, a='end') + B(cum(17) + 15, 300, 'beam from a house', 25, a='start') + B(cum(10) + 15, 440, 'very old log', 25, a='start')
    return b + A(700, 540, 90, 540, INK, 6) + B(400, 580, 'older and older wood', 25)
P['expl.16'] = e16
def e17():
    b = tl('Two trunks, cut across') + path('M60,290 L60,150 Q205,70 350,150 L350,290Z', '#a08a6a') + ''.join(path(f'M62,{y} Q205,{y - 76} 348,{y}', w=3, col='#6f5c40') for y in (185, 222)) + path('M450,290 L450,150 Q595,70 740,150 L740,290Z', BK) + ''.join(thin(x, 140 + abs(x - 595) * .16, x, 220, '#4e3420', 3) for x in (480, 520, 560, 630, 670, 710))
    b += circ(205, 300, 145, '#a08a6a') + circ(205, 300, 133, '#e6cfa0')
    for i in range(120):  # solid wood with dark bundles, closer together near the outside
        r = 126 * ((i + .5) / 120) ** .42; a = i * 2.39996; b += dot(round(205 + r * math.cos(a), 1), round(300 + r * math.sin(a), 1), 4.2, '#4a2c18')
    return b + rings(595, 300, (5, 4, 5, 4, 5), 5.6) + B(205, 490, 'coconut palm', 29) + B(205, 524, 'dark dots: bundles|no rings', 25) + B(595, 490, 'mango', 29) + B(595, 524, 'rings, one for|each year', 25)
P['expl.17'] = e17
def e18():
    b = tl('Plants grow taller') + f'<rect x="0" y="470" width="800" height="130" fill="#cfe0a5"/>' + ''.join(el(70 + i * 22, 462, 13, 16, '#6fae45') for i in range(5)) + thin(330, 470, 330, 390, SK, 8) + thin(330, 420, 355, 385, SK, 7) + thin(330, 430, 306, 395, SK, 7) + ''.join(circ(x, y, 8, '#c98a3a') for x, y in ((330, 384), (357, 380), (304, 390)))
    for x, y in ((520, 190), (560, 130), (610, 95), (660, 130), (700, 190)):  # a woody trunk that forks at the top, ferny sprays, no flowers
        b += path(f'M610,250 Q{(610 + x) / 2},{y + 60} {x},{y}', w=13, col=BK) + ''.join(el(x + d * 19, y + abs(d) * 9 - 8, 15, 9, GR, d * 28) for d in (-2, -1, 0, 1, 2)) + ''.join(el((610 + x) / 2 + d * 22, y + 52, 15, 8, GR, d * 30) for d in (-1, 1))
    b += poly([(594, 250), (626, 250), (640, 472), (580, 472)], BK) + ''.join(thin(610 + d, 280 + k * 46, 610 + d, 304 + k * 46, '#4e3420', 3) for k in range(4) for d in (-9, 8))
    return b + B(115, 510, 'moss: no pipes,|a few cm', 24) + B(345, 510, 'first pipes: over|420 million years ago', 24) + B(640, 510, 'trees: 385 million|years ago', 24) + B(160, 110, 'not to scale', 23)
P['expl.18'] = e18
def e19():
    b = tl('From swamp forest to coal')
    for i, s in enumerate(('1. trees fall|in a swamp', '2. mud and sand|cover them', '3. pressed and hot:|coal')):
        x = 20 + i * 262; b += rect(x, 90, 236, 380, '#dcecf5', 6)
        if i == 0: b += rect(x, 330, 236, 140, '#8a7a4a', 6) + f'<rect x="{x + 2}" y="320" width="232" height="34" fill="#7fb7c9"/>' + ''.join(rect(x + d, 190, 18, 140, BK, 2) + crown(x + d + 9, 180, .5) for d in (40, 170)) + rect(x + 50, 345, 140, 20, BK, 4)
        if i == 1: b += rect(x, 180, 236, 290, '#8a7a4a', 6) + f'<rect x="{x + 2}" y="182" width="232" height="90" fill="#dcc48a"/>' + ''.join(rect(x + a, y, 130, 20, BK, 4) for a, y in ((20, 400), (80, 430), (60, 370))) + B(x + 118, 235, 'sand', 24) + B(x + 118, 330, 'mud', 24, '#fff')
        if i == 2: b += rect(x, 150, 236, 320, '#8a7a4a', 6) + f'<rect x="{x + 2}" y="152" width="232" height="120" fill="#dcc48a"/><rect x="{x + 2}" y="410" width="232" height="38" fill="#1b1b22"/>' + B(x + 118, 395, 'coal', 25, '#fff') + A(x + 118, 200, x + 118, 350, INK, 8)
        b += B(x + 118, 510, s, 24)
    return b + B(400, 585, 'millions of years', 25)
P['expl.19'] = e19
def e20s():
    b = tl('A bite on one leaf, news for the others') + thin(400, 90, 400, 560, SK, 18) + leaf(260, 400, 130, 46, 12) + leaf(540, 300, 130, 46, -12) + leaf(270, 200, 120, 42, 12)
    b += ''.join(circ(150 + i * 17, 352 + (i % 2) * 5, 13, '#a6c93f') for i in range(5)) + dot(146, 349, 3) + poly([(128, 372), (160, 392), (136, 402)], '#fff6e0') + A(290, 404, 388, 418, '#f08a24', 9) + A(400, 400, 400, 130, '#f08a24', 9) + A(412, 322, 560, 292, '#f08a24', 9) + A(388, 222, 250, 192, '#f08a24', 9)
    return b + B(170, 480, 'a caterpillar|bites here', 25) + B(630, 185, 'leaf not|bitten yet', 25) + B(165, 100, 'leaf not|bitten yet', 25) + B(600, 480, 'orange: the signal,|along the veins', 25, '#b8441a')
P['expl.20'] = e20s
# ---- flashcards
P['term.2'] = lambda: tl('A leaf, cut and seen from the side') + rect(120, 180, 560, 14, '#f6f1c0', 2) + ''.join(rect(120 + i * 70, 194, 70, 48, '#f2a8b8', 4) + rect(120 + i * 70, 402, 70, 42, '#f2a8b8', 4) for i in range(8)) + rect(120, 242, 560, 160, '#cfe9b0', 0) + ''.join(rect(128 + i * 50, 248, 40, 84, GR, 14) for i in range(11)) + ''.join(circ(150 + i * 56, 368, 21, '#8fc96e') for i in range(10)) + B(400, 130, 'skin (epidermis), with wax on top', 26) + thin(400, 140, 400, 212, INK, 3) + B(400, 500, 'skin on the underside too', 26) + thin(400, 472, 400, 425, INK, 3)
def t4():
    b = tl('Two kinds of pipe in every vein') + path('M330,540 Q120,330 330,90 Q540,330 330,540 Z', '#a9d77e')
    for dx, c in ((-5, BL), (5, GO)): b += thin(330 + dx, 560, 330 + dx, 120, c, 8) + ''.join(thin(330 + dx, y + dx, 330 + s * w, y - w * .55 + dx, c, 5) for y, w in ((470, 62), (400, 84), (330, 84), (255, 62)) for s in (-1, 1))
    return b + B(570, 270, 'blue: water', 27, '#1d6fb5', 'start') + B(570, 320, 'gold: sugar', 27, '#96660a', 'start')
P['term.4'] = t4
P['term.5'] = lambda: tl('One bundle, drawn large') + bigbundle(400, 300, 1.25) + B(190, 510, 'xylem:|water pipes', 26, '#1d6fb5') + thin(200, 478, 250, 335) + B(620, 510, 'phloem:|food pipes', 26, '#96660a') + thin(615, 478, 560, 380)
P['term.9'] = lambda: tl('Sugar can go up or down') + sieve(290, 130, 3, 100, 120, False) + sieve(510, 130, 3, 100, 120, False) + A(290, 470, 290, 150, '#b87a10', 10) + A(510, 150, 510, 470, '#b87a10', 10) + B(290, 110, 'up to a fruit', 25) + B(510, 540, 'down to a root', 25) + lead(150, 250, 240, 250) + B(140, 245, 'wall with|holes', 24, a='end')
P['term.10'] = lambda: tl('Two cells of one sieve tube') + f'<g transform="translate(650 75) rotate(90)">' + sieve(225, -0, 2, 150, 250, False) + '</g>' + A(180, 300, 620, 300, '#b87a10', 10) + lead(400, 440, 400, 378) + B(400, 480, 'the wall between them has holes', 26) + B(270, 200, 'living cell', 26) + B(540, 200, 'living cell', 26)
P['term.14'] = lambda: tl('Sugar arrives at the sinks') + f'<rect x="0" y="340" width="800" height="260" fill="{SOIL}"/>' + thin(250, 100, 250, 150, SK, 12) + circ(250, 220, 75, '#e8593b') + ''.join(dot(x, y, 10, '#ffd84a') for x, y in ((250, 110), (250, 135), (225, 210), (275, 225), (250, 245))) + path('M530,340 L530,500 Q560,560 590,500 L590,340 Z', '#f1e2c4') + ''.join(dot(560, y, 10, GO) for y in (360, 395, 430, 465, 500)) + B(410, 230, 'growing fruit', 26, a='start') + rect(290, 450, 200, 50, '#fff6e0', 8) + B(390, 484, 'tip of a root', 25)
def t19():
    b = tl('The edge of a trunk') + rect(120, 130, 290, 330, WO, 0) + ''.join(thin(x, 132, x, 458, '#c39a5f', 4) for x in (190, 260, 325)) + rect(410, 130, 12, 330, CA, 0) + rect(422, 130, 62, 330, IB, 0) + path('M484,130 L570,130 L590,175 L568,215 L600,270 L572,320 L602,375 L575,460 L484,460 Z', BK) + ''.join(thin(590, y, 530, y + 8, '#3c2618', 6) for y in (215, 320))
    return b + B(260, 300, 'wood', 28) + lead(453, 510, 453, 430) + B(380, 545, 'inner bark: alive', 25) + lead(645, 300, 560, 300) + B(655, 295, 'outer bark:|dead cork', 24, a='start') + lead(416, 105, 416, 150) + B(416, 96, 'cambium', 24)
P['term.19'] = t19
P['term.22'] = lambda: tl('A full ring of bark is missing') + f'<rect x="0" y="500" width="800" height="100" fill="#cfe0a5"/>' + path('M330,80 L330,240 Q312,295 342,306 L458,306 Q488,295 470,240 L470,80 Z', BK) + rect(330, 356, 140, 150, BK, 0) + rect(346, 306, 108, 50, WO, 0) + lead(570, 275, 474, 275) + B(582, 282, 'swollen above', 25, a='start') + lead(570, 332, 440, 332) + B(582, 340, 'bare wood', 25, a='start')
P['term.23'] = lambda: tl('A core: a thin stick of wood from a tree') + rect(70, 260, 660, 56, '#e8c890', 28) + ''.join(thin(x, 264, x, 312, '#8a5c30', 5) for x in (110, 150, 196, 232, 246, 290, 338, 352, 368, 412, 462, 498, 540, 590, 612, 660, 696)) + lead(300, 200, 318, 262) + B(290, 190, 'each line: the end of one ring', 25) + lead(360, 400, 360, 312) + B(360, 435, 'close together: dry years', 25) + B(400, 540, 'really about as thick as a pencil', 25)
# ---- steps
def tape(x, y): return circ(x, y, 34, '#9fd0ee') + circ(x, y, 16, W)
def paper(x, y, w=110, h=140): return rect(x, y, w, h, W, 3)
S = lambda uid, n, f: P.__setitem__(f'setup.{uid}.{n}', f)
S('a1', 0, lambda: banana(230, 190) + path('M226,196 Q140,170 110,260 Q170,250 218,214 Z', '#f5cf3a') + path('M226,196 Q250,100 340,110 Q300,160 250,212 Z', '#f5cf3a') + path('M300,305 Q330,400 480,470', w=4, col='#b89c50') + lead(600, 500, 480, 470) + B(610, 508, 'one string', 26, a='start') + tl('Pull off one string'))
S('a1', 1, lambda: tl('Pull apart slowly') + rect(120, 260, 230, 80, '#eef3d6', 12) + rect(450, 260, 230, 80, '#eef3d6', 12) + A(180, 400, 90, 400) + A(620, 400, 710, 400) + lead(400, 470, 400, 310) + B(400, 505, 'watch this gap', 27) + B(400, 200, 'a snapped leaf stalk', 26))
S('a1', 2, lambda: tl('Compare your strings') + circ(210, 310, 130, '#f6a43a') + ''.join(path(f'M210,184 Q{210 + a},310 210,436', w=4, col='#fffbe8') for a in (-210, -120, -40, 40, 120, 210)) + rect(450, 140, 280, 330, W, 4) + ''.join(path(f'M{x},190 Q{x + 14},300 {x},420', w=5, col=c) + rect(x - 22, 176, 44, 20, '#9fd0ee', 2) for x, c in ((510, '#cdb878'), (590, '#a9c47a'), (670, '#e3d3a8'))) + B(210, 490, 'peeled orange', 26) + B(590, 515, 'your strings, taped', 26))
S('a2', 0, lambda: tl('Two parts of a carrot slice') + circ(360, 320, 190, '#e2701a') + circ(360, 320, 178, ORA) + circ(360, 320, 78, '#f9c56b') + lead(590, 230, 480, 250) + B(602, 235, 'orange ring', 27, a='start') + lead(590, 400, 400, 350) + B(602, 408, 'core', 27, a='start'))
S('a2', 1, lambda: tl('Eyes shut, one from each plate') + table(430) + el(180, 450, 130, 46, W) + el(620, 450, 130, 46, W) + ''.join(circ(x, y, 17, '#f9c56b') for x, y in ((120, 445), (165, 440), (210, 440), (240, 455), (145, 463), (195, 465))) + ''.join(circ(x, y, 24, ORA) + circ(x, y, 10, W) for x, y in ((550, 447), (605, 438), (660, 442), (580, 466), (640, 468), (695, 458))) + glass(350, 300, 100, 150, .6, '#7cc4ee') + B(400, 490, 'sip of water', 24) + B(180, 540, 'A', 36) + B(620, 540, 'B', 36) + path('M280,140 Q400,110 520,140 L515,185 Q400,160 285,185 Z', '#8a6ab0') + B(400, 235, 'cloth to cover your eyes', 24))
S('a2', 2, lambda: tl('Your tally') + rect(90, 130, 620, 340, W, 4) + thin(297, 130, 297, 470) + thin(503, 130, 503, 470) + thin(90, 210, 710, 210) + B(193, 182, 'core', 26) + B(400, 182, 'orange ring', 26) + B(607, 182, "can't tell", 26) + pencil(560, 420, -130) + B(400, 530, 'one mark for each try', 26))
S('a3', 1, lambda: tl('Cut above the water line') + table(520) + glass(110, 350, 120, 170, .6) + cori(170, 150, 355) + glass(490, 350, 120, 170, .6) + thin(550, 130, 550, 505, SK, 20) + ''.join(leaf(550 + s * 50, 180 + i * 55, 42, 14, -s * 30) for i, s in enumerate((-1, 1))) + ''.join(dashed([(x - 70, 320), (x + 70, 320)], '#d9622b', 5) for x in (170, 550)) + B(360, 328, 'cut here', 26, '#d9622b') + ''.join(circ(x, 200, 54, W) + q(x, 222) for x in (320, 700)) + B(320, 285, 'leafy stem', 23) + B(700, 285, 'maize', 23))
S('a3', 2, lambda: tl('Look at the veins') + strleaf(400, 210, 1.9) + netleaf(400, 440, 1.5) + B(140, 130, 'grass leaf', 26) + B(140, 560, 'hibiscus leaf', 26))
WS = (6, 5, 6, 2, 5, 4, 1, 2, 5, 6, 4, 5)
def core(y, n=12, lab=True, k=13):
    x = 65; b = thin(x, y, min(x + 51 * k + 20, 750), y, INK, 5) + dot(x, y, 10)
    for i, w in enumerate(WS[:n]):
        if lab: b += B(x + w * k / 2 + (0 if w > 1 else 0), y + 52, str(i + 1), 23 if w > 1 else 23)
        x += w * k; b += thin(x, y - 24, x, y + 24, INK, 5)
    return b
S('a4', 0, lambda: tl('Measure from the last mark') + core(300, 2, False, 34) + B(65, 365, 'middle of|the tree', 24) + A(110, 245, 70, 245, INK, 4) + A(220, 245, 264, 245, INK, 4) + B(167, 253, '6 mm', 25) + A(310, 245, 274, 245, INK, 4) + A(395, 245, 434, 245, INK, 4) + B(352, 253, '5 mm', 25) + B(575, 360, 'go on: 6, 2, 5, 4 …', 26) + ruler(65, 420, 480) + pencil(470, 190, 60))
S('a4', 1, lambda: tl('Your 12 rings') + core(260) + B(400, 400, 'Which three are the narrowest?', 28) + pencil(560, 500, 200))
def a42():
    b = tl('Slide the strip until the gaps match') + core(190) + rect(40, 330, 25 * 13 + 30, 90, W, 3); x = 55
    for w in (6, 2, 5, 4, 1, 2, 5): b += thin(x, 350, x, 400, INK, 5); x += w * 13
    return b + thin(x, 350, x, 400, INK, 5) + thin(55, 375, x, 375, INK, 4) + A(420, 375, 560, 375, '#d9622b', 9) + B(205, 465, "the beam's strip", 26) + B(640, 383, 'slide', 27, '#d9622b')
S('a4', 2, a42)
def palm(x, y): return path(f'M{x - 12},{y} Q{x + 4},{y - 150} {x - 8},{y - 290} L{x + 12},{y - 290} Q{x + 24},{y - 150} {x + 14},{y} Z', '#a88a62') + ''.join(path(f'M{x},{y - 290} Q{x + a * .6},{y - 350 + abs(a) * .2} {x + a},{y - 300 + abs(a) * .5}', w=12, col=GR) for a in (-100, -60, -20, 30, 70, 105))
S('a4', 3, lambda: tl('Would it work with every tree?') + f'<rect x="0" y="470" width="800" height="130" fill="#cfe0a5"/>' + rect(120, 260, 34, 215, BK, 2) + crown(137, 210, 1) + palm(400, 475) + rect(645, 200, 46, 275, BK, 2) + crown(668, 170, 1.15, '#3f8f3c') + ''.join(q(x, 420, 46) for x in (210, 470, 745)) + B(137, 530, 'teak,|dry season', 24) + B(400, 530, 'coconut palm', 24) + B(668, 530, 'forest where it|rains all year', 24))
S('a5', 0, lambda: tl('Look at the end, then at the side') + poly([(120, 260), (560, 260), (560, 400), (120, 400)], '#e3bd80') + poly([(120, 260), (220, 180), (660, 180), (560, 260)], '#eecf98') + poly([(560, 260), (660, 180), (660, 320), (560, 400)], '#d3a768') + B(340, 455, 'long side', 27) + B(690, 400, 'cut end', 27) + lens(700, 250, 50))
S('a5', 1, lambda: tl('Two sticks, two ways to bend') + rect(90, 230, 260, 64, '#ecd2a0', 30) + A(220, 180, 220, 224, '#d9622b') + A(220, 345, 220, 300, '#d9622b') + B(220, 400, 'hold the long edges|and bend', 25) + rect(450, 230, 260, 64, '#ecd2a0', 30) + A(470, 350, 470, 302, '#d9622b') + A(690, 350, 690, 302, '#d9622b') + A(580, 170, 580, 222, '#d9622b') + B(580, 400, 'hold the two ends|and bend', 25) + B(220, 130, '1', 32) + B(580, 130, '2', 32))
S('a5', 2, lambda: tl('Where is the nail now?') + trees(True))
def pap(x, y, n=3, hole=False, thread=False, w=90, h=130): return ''.join(rect(x, y + i * h, w, h, '#fbfbf4', 4) + ''.join(thin(x + 8, y + i * h + d, x + w - 8, y + i * h + d, '#b9cbe0', 2) for d in range(18, h, 18)) for i in range(n)) + ''.join(f'<rect x="{x - 4}" y="{y + i * h - 10}" width="{w + 8}" height="20" fill="#9fd0ee" opacity=".9"/>' for i in range(1, n)) + (spiral(x, y, w, n * h, 11, '#d9622b') if thread else '')
def disc(x, y, r=52): return circ(x, y, r, W) + ''.join(dot(x + a, y + c, 6) for a, c in ((0, 0), (-24, 0), (24, 0), (-13, -22), (13, -22), (-13, 22), (13, 22), (0, -38), (-34, 20), (34, 20)))
S('a6', 0, lambda: tl('The water pipe') + pap(355, 100, 3, thread=True) + lead(560, 180, 445, 180) + B(572, 188, 'thread = lignin', 26, a='start') + lead(240, 230, 352, 230) + B(230, 225, 'tape', 26, a='end') + lead(240, 400, 355, 400) + B(230, 395, 'one tube =|one dead cell', 25, a='end'))
S('a6', 1, lambda: tl('The food pipe') + pap(355, 100, 3) + rect(450, 110, 26, 370, '#fbfbf4', 6) + disc(650, 200) + lead(598, 210, 440, 230) + lead(615, 242, 440, 360) + B(640, 100, 'circle with 10 holes,|between two tubes', 24) + lead(580, 440, 474, 440) + B(592, 440, 'thin tube =|companion cell', 24, a='start') + lead(240, 400, 355, 400) + B(230, 395, 'one tube =|one living cell', 25, a='end'))
S('a6', 2, lambda: tl('Pour the same rice into each') + el(400, 530, 330, 42, W) + pap(200, 210, 3, thread=True, h=100) + pap(510, 210, 3, h=100) + rect(604, 218, 22, 286, '#fbfbf4', 6) + ''.join(el(x, 150, 50, 20, '#cfd6dd') + thin(x + 48, 148, x + 130, 120, '#9aa3ad', 10) + ''.join(el(x + d, 145 + (d % 7), 8, 4, W, 20) for d in range(-34, 36, 12)) for x in (245, 555)) + B(245, 110, 'water pipe', 24) + B(545, 110, 'food pipe', 24))
def branch(y=300, x0=40, x1=760): return thin(x0, y, x1, y, INK, 42) + thin(x0, y, x1, y, '#7d9a4a', 34)
def p10():
    b = tl('Ring, wrap, tie')
    for i, s in enumerate(('1. ring of bark off,|2 cm wide', '2. damp coco peat|round it', '3. plastic, tied at|both ends')):
        x = 135 + i * 265; b += thin(x, 120, x, 440, INK, 42) + thin(x, 120, x, 440, '#7d9a4a', 34) + leaf(x - 50, 130, 36, 18, 20) + leaf(x + 50, 150, 36, 18, -20)
        if i == 0: b += rect(x - 15, 262, 30, 40, WO, 0)
        if i: b += el(x, 282, 62, 74, '#7a5636')
        if i == 2: b += f'<ellipse class="o" cx="{x}" cy="282" rx="74" ry="92" fill="#d8eefa" fill-opacity=".45"/>' + rect(x - 24, 190, 48, 12, '#d9622b', 4) + rect(x - 24, 362, 48, 12, '#d9622b', 4)
        b += B(x, 490, s, 24)
    return b
S('p1', 0, p10)
S('p1', 1, lambda: tl('Three things to check each week') + thin(330, 90, 330, 560, INK, 42) + thin(330, 90, 330, 560, '#7d9a4a', 34) + leaf(265, 120, 50, 24, 20) + leaf(395, 140, 50, 24, -20) + el(330, 360, 95, 110, '#7a5636') + rect(315, 335, 30, 50, WO, 0) + f'<ellipse class="o" cx="330" cy="360" rx="110" ry="130" fill="#d8eefa" fill-opacity=".35"/>' + rect(304, 226, 52, 13, '#d9622b', 4) + rect(304, 480, 52, 13, '#d9622b', 4) + lead(540, 150, 425, 145) + B(552, 145, '1. are the leaves|above fresh?', 25, a='start') + lead(540, 320, 348, 335) + B(552, 315, '2. upper edge:|a bump? roots?', 25, a='start') + lead(540, 430, 348, 385) + B(552, 435, '3. lower edge:|a bump? roots?', 25, a='start'))
S('p1', 2, lambda: tl('Cut, then plant') + thin(190, 90, 190, 540, INK, 42) + thin(190, 90, 190, 540, '#7d9a4a', 34) + leaf(125, 130, 44, 22, 20) + leaf(255, 150, 44, 22, -20) + el(190, 320, 80, 90, '#7a5636') + ''.join(path(f'M190,{290} Q{190 + a},{310} {190 + a * 1.3},{y}', w=5, col=W) for a, y in ((-45, 370), (-22, 390), (25, 390), (46, 365))) + dashed([(90, 440), (300, 440)], '#d9622b', 6) + B(320, 448, 'cut here', 26, '#d9622b', 'start') + A(370, 300, 480, 300) + thin(630, 130, 630, 360, '#7d9a4a', 20) + leaf(575, 170, 44, 22, 20) + leaf(685, 190, 44, 22, -20) + path('M520,350 L740,350 L710,540 L550,540 Z', '#c9693c') + rect(508, 330, 244, 34, '#c9693c', 6))
def trunk24(x, y, w, h, cut=None):
    b = rect(x, y, w, h, '#fffdf2', 4) + ''.join(thin(x + w * (i + .5) / n, y + 4, x + w * (i + .5) / n, y + h - 4, '#8a9ab0', 3) for n in (12 if w < 250 else 24,) for i in range(n))
    return b
S('c1', 0, lambda: tl('24 lines make the bark') + trunk24(50, 150, 400, 250) + B(250, 450, '24 lines,|1 cm apart', 25) + A(480, 280, 550, 280) + rect(625, 110, 50, 40, '#9fd0ee', 4) + trunk24(580, 150, 140, 300) + B(650, 500, 'wrapped round|a bottle', 25))
S('c1', 1, lambda: tl('A cut half the way round') + rect(365, 90, 70, 40, '#9fd0ee', 4) + trunk24(300, 130, 200, 360) + thin(304, 210, 496, 320, '#d8281e', 10) + path('M490,330 L550,330 Q545,385 520,385 Q495,385 490,330 Z', '#b98a52') + lead(200, 190, 306, 210) + B(190, 195, 'high end', 25, a='end') + B(570, 365, 'cup at the|low end', 25, a='start'))
S('c1', 2, lambda: tl('Your own cut') + rect(225, 90, 70, 40, '#9fd0ee', 4) + trunk24(160, 130, 200, 360) + q(260, 340, 110) + rect(450, 190, 300, 200, W, 8) + B(475, 245, 'lines cut:', 27, a='start') + B(475, 300, 'lines whole:', 27, a='start') + B(475, 355, '(at least 12)', 25, a='start') + f'<g transform="translate(470 470) rotate(-15)">' + rect(0, 0, 130, 20, '#d8281e', 5) + poly([(130, 0), (152, 10), (130, 20)], W) + '</g>')
def flower(x, y, c=W): return ''.join(el(*pol(x, y, 30, a), 24, 16, c, a - 90) for a in range(0, 360, 60)) + circ(x, y, 14, '#ffd84a')
S('c2', 0, lambda: tl('Let go of the strip. What happens?') + table(500) + glass(320, 330, 160, 170, .35) + path('M390,480 L390,250 Q390,170 450,190 Q530,220 540,330 L512,330 Q500,250 445,230 Q418,225 418,280 L418,480 Z', W) + lead(600, 250, 520, 262) + B(612, 250, 'kitchen|roll', 25, a='start'))
def mstem(x, top, w, c=W): return rect(x - w / 2, top, w, 490 - top, c, 4)
S('c2', 1, lambda: tl('Flower and coin on top') + table(500) + glass(320, 360, 150, 140, .35) + mstem(395, 200, 34) + rect(389, 200, 12, 290, '#bcd8ee', 2) + flower(395, 150) + el(395, 112, 30, 9, '#f2c14e') + ruler(255, 500, 310, -90) + B(150, 330, 'at least|12 cm', 26) + lead(540, 112, 424, 112) + B(552, 120, '5 rupee coin', 25, a='start') + lead(540, 180, 420, 160) + B(552, 190, 'paper flower', 25, a='start') + clock(640, 360, 60, .5))
S('c2', 2, lambda: tl('Change one thing, test again') + table(500) + glass(120, 360, 150, 140, .35) + mstem(195, 200, 34) + rect(189, 200, 12, 290, '#bcd8ee', 2) + flower(195, 150) + el(195, 112, 30, 9, '#f2c14e') + glass(530, 360, 150, 140, .35) + mstem(605, 200, 70) + ''.join(rect(605 + d, 200, 10, 290, '#bcd8ee', 2) for d in (-25, -5, 15)) + flower(605, 150) + el(605, 112, 30, 9, '#f2c14e') + clock(400, 260, 60, .5) + B(195, 550, 'first stem', 25) + B(605, 550, 'new stem', 25))
def cutpair(x): return circ(x, 420, 60, W) + q(x, 442)
S('e1', 0, lambda: tl('Guess: where will the colour be?') + carrot(140, 160, 180) + cori(400, 130, 210) + caul(660, 130, 210) + ''.join(cutpair(x) for x in (140, 400, 660)) + B(140, 525, 'carrot|(a root)', 25) + B(400, 525, 'coriander|(a stem)', 25) + B(660, 525, 'cauliflower|(a leaf stalk)', 25))
S('e1', 1, lambda: tl('Three glasses, side by side') + table(470) + glass(80, 300, 120, 170, .5) + carrot(140, 220, 235) + glass(340, 300, 120, 170, .5) + ''.join(cori(x, 170, 285) for x in (385, 415)) + glass(600, 300, 120, 170, .5) + caul(660, 170, 285) + B(140, 520, 'carrot', 25) + B(400, 520, 'stems', 25) + B(660, 520, 'leaf stalk', 25) + B(400, 570, 'same colour, same depth: 3 cm', 24))
S('e1', 2, lambda: tl('Mark the line, then wait') + table(500) + glass(200, 290, 160, 210, .6) + cori(280, 130, 350) + thin(262, 374, 298, 374, '#d9622b', 9) + lead(420, 374, 300, 374) + B(432, 382, 'pencil line or thread', 25, a='start') + clock(620, 210, 75, .1) + B(620, 325, 'look after 1 hour', 24))
S('e1', 4, lambda: tl('Fill in your table') + rect(60, 110, 680, 340, W, 4) + thin(60, 190, 740, 190) + ''.join(thin(x, 110, x, 450) for x in (250, 510)) + ''.join(thin(60, y, 740, y) for y in (277, 363)) + B(155, 160, 'part', 25) + B(380, 145, 'centre, ring,|arc, all over', 23) + B(625, 160, 'how many?', 25) + ''.join(B(155, y, s, 25) for y, s in ((242, 'carrot'), (328, 'stem'), (415, 'leaf stalk'))) + lens(600, 500, 36) + pencil(300, 510, 0))
S('e1', 5, lambda: tl('What does the wind do to each?') + path('M120,200 Q260,180 400,200 T680,200', w=26, col=INK) + path('M120,200 Q260,180 400,200 T680,200', w=18, col='#d9b98a') + A(110, 200, 40, 200, '#d9622b', 9) + A(690, 200, 760, 200, '#d9622b', 9) + B(400, 270, 'a root is pulled, like a rope', 27) + path('M230,480 Q400,300 570,480', w=34, col=INK) + path('M230,480 Q400,300 570,480', w=26, col='#a9d48a') + A(190, 440, 210, 510, '#d9622b', 9) + A(610, 440, 590, 510, '#d9622b', 9) + B(400, 560, 'a stem is bent', 27))
S('e2', 0, lambda: tl('The cut end of a twig') + circ(330, 320, 200, '#6f8f3c') + circ(330, 320, 172, WO) + circ(330, 320, 48, '#fbf7e4') + lead(600, 190, 500, 245) + B(612, 198, 'bark', 27, a='start') + lead(600, 320, 440, 320) + B(612, 328, 'wood', 27, a='start') + lead(600, 450, 345, 340) + B(612, 458, 'soft centre', 27, a='start') + B(330, 565, 'Which one carries the water?', 26))
def tw(x, wins, cut=False):
    b = rect(x - 24, 90, 48, 440, '#7a8a45', 6) + leaf(x - 62, 100, 40, 20, 20) + leaf(x + 62, 112, 40, 20, -20) + thin(x - 60, 480, x + 60, 480, BL, 5) + B(x + 75, 488, 'water line', 24, '#1d6fb5', 'start')
    for c in wins: y = 480 - c * 22; b += f'<rect x="{x - 15}" y="{y - 20}" width="30" height="40" fill="#fff6e0" stroke="#d9622b" stroke-width="4" stroke-dasharray="7 5"/>' + lead(x + 130, y, x + 18, y) + B(x + 142, y + 8, f'{c} cm', 26, a='start')
    return b
S('e2', 2, lambda: tl('The first window in the bark') + tw(300, (5,)) + knife(150, 250, .9, 35) + B(610, 270, 'Ask a grown-up|to peel here', 25))
S('e2', 3, lambda: tl('Two more windows, then a cut') + tw(300, (5, 10, 15)) + dashed([(200, 395), (400, 395)], '#d8281e', 6) + B(190, 403, 'cut across', 25, '#d8281e', 'end'))
S('e2', 4, lambda: tl('What does your table say?') + rect(60, 120, 680, 340, W, 4) + thin(60, 200, 740, 200) + ''.join(thin(x, 120, x, 460) for x in (200, 380, 560)) + ''.join(thin(60, y, 740, y) for y in (287, 373)) + ''.join(B(x, 170, s, 25) for x, s in ((130, 'height'), (290, 'bark'), (470, 'wood'), (650, 'centre'))) + ''.join(B(130, y, s, 26) for y, s in ((252, '5 cm'), (338, '10 cm'), (425, '15 cm'))) + pencil(330, 520, 0))
def mat(x, beans, w=300):
    b = ''
    for i, (s, c) in enumerate((('GROWING TIP', '#d8f0c4'), ('FRUIT', '#fbd6d2'), ('LEAF', '#a9d77e'), ('ROOT', '#eddcb8'))): y = 85 + i * 122; b += rect(x, y, w, 105, c, 8) + B(x + w / 2, y + 40, s, 25) + ''.join(el(x + w / 2 + (k - (beans[i] - 1) / 2) * 50, y + 76, 17, 11, '#8a4a2a', 20) for k in range(beans[i]))
    return b
S('g1', 0, lambda: tl('Your plant at the start') + mat(150, (0, 0, 2, 0), 340) + B(520, 390, '2 sugars|on LEAF', 27, a='start'))
S('g1', 1, lambda: tl('A delivery card') + mat(60, (0, 0, 2, 0), 290) + path('M360,370 Q430,310 362,262', w=8, col='#b87a10') + poly([(352, 252), (378, 262), (362, 282)], '#b87a10') + path('M360,395 Q430,450 362,492', w=8, col='#b87a10') + poly([(352, 502), (362, 474), (378, 494)], '#b87a10') + B(420, 300, 'up', 26, a='start') + B(420, 460, 'or down', 26, a='start') + rect(560, 190, 200, 260, W, 12) + B(660, 250, 'Phloem|delivery', 27) + B(660, 345, 'Move up to|2 sugars to|one sink', 24))
S('g1', 2, lambda: tl('This plant has won') + mat(230, (3, 3, 1, 3), 340))
S('g2', 2, lambda: tl('Count, then look at the middle') + ''.join(rect(70 + k * 4, 180 - k * 4, 130, 180, W, 8) + rect(590 + k * 4, 180 - k * 4, 130, 180, W, 8) for k in range(5)) + ''.join(f'<g transform="rotate({r} {x} 300)">' + rect(x - 50, 220, 100, 140, '#fbeec2', 8) + B(x, 300, 'answer', 23) + '</g>' for x, r in ((290, -3), (400, 0), (510, 3))) + B(150, 420, 'player 1', 25) + B(670, 420, 'player 2', 25) + B(400, 420, 'the ones that|fooled you', 25))
# ---- things needed
def tray(items):
    n = len(items); c = 4 if n > 6 else 3 if n > 4 or n == 3 else 2; r = math.ceil(n / c); b = f'<rect class="o" x="16" y="16" width="768" height="568" rx="26" fill="#ecd5a6"/>'
    for i, (f, s) in enumerate(items):
        cx = 400 + ((i % c) - (min(c, n - i // c * c) - 1) / 2) * 752 / c; cy = 16 + 568 * (i // c + .5) / r
        b += f'<g transform="translate({cx:.0f} {cy - 24:.0f})">{f}</g>' + B(cx, cy + 92 + (0 if r < 3 else -12), s, 23)
    return b
I_gl = glass(-36, -50, 72, 100, .5, '#7cc4ee'); I_dye = rect(-20, -25, 40, 70, DYE, 8) + rect(-10, -50, 20, 24, '#d9622b', 4)
I_tape = circ(0, 0, 40, '#9fd0ee') + circ(0, 0, 18, '#ecd5a6'); I_pap = rect(-40, -55, 80, 105, W, 3); I_pen = pencil(-55, 20, -25); I_rul = ruler(-80, -15, 160)
I_kn = f'<g transform="scale(.62)">' + rect(-130, -50, 260, 130, '#c9965a', 10) + knife(-40, 0) + '</g>'
P['flow.e1'] = lambda: tray(((f'<g transform="translate(0 -45) scale(.55)">{carrot(0, 30, 160)}</g>', 'carrot'), (f'<g transform="translate(0 -40) scale(.5)">{cori(-40, 0, 190)}{cori(0, 0, 190)}{cori(40, 0, 190)}</g>', '3 leafy stems'), (f'<g transform="translate(0 -35) scale(.5)">{caul(-60, 0, 170)}{caul(70, 0, 170)}</g>', '2 leaf stalks'), (I_dye, 'food colour'), (f'<g transform="scale(.7)"><g transform="translate(-80 0)">{I_gl}</g>{I_gl}<g transform="translate(80 0)">{I_gl}</g></g>', '3 glasses'), (I_kn, 'knife, board'), (lens(-15, -15, 34), 'lens'), (f'<g transform="scale(.7)">{I_pap}<g transform="translate(0 70)">{I_rul}</g><g transform="translate(40 -10)">{I_pen}</g></g>', 'ruler, paper')))
def I_ban(): return f'<g transform="translate(-75 -40) scale(.45)">' + banana(30, 0).replace('#fbf3cf', '#f5cf3a') + '</g>'
P['flow.a1'] = lambda: tray(((I_ban(), 'ripe banana'), (circ(0, 0, 52, '#f6a43a') + leaf(22, -56, 22, 10, -20), 'orange'), (f'<g transform="translate(0 -35) scale(.55)">{caul(0, 0, 170)}</g>', 'thick leaf stalk'), (rect(-45, -50, 90, 100, '#dcc48a', 30) + ''.join(path(f'M-40,{y} Q0,{y + 18} 40,{y}', w=3, col='#a88a52') for y in range(-36, 40, 15)) + ''.join(path(f'M{x},-44 Q{x + 12},0 {x},44', w=3, col='#a88a52') for x in range(-28, 32, 14)), 'loofah, if you have one')))
P['flow.a4'] = lambda: tray(((I_pap, 'plain paper'), (I_pen, 'sharp pencil'), (I_rul, 'ruler with millimetres'), (rect(-90, -14, 180, 32, W, 2), 'paper strip, 2 × 10 cm')))
P['flow.c1'] = lambda: tray(((I_pap, 'plain paper'), (rect(-26, -30, 52, 85, '#9fd0ee', 10) + rect(-12, -56, 24, 28, '#3f6fa0', 4), 'bottle'), (I_tape, 'tape'), (I_rul, 'ruler'), (I_pen, 'pencil'), (f'<g transform="rotate(-25)">' + rect(-55, -9, 100, 18, '#d8281e', 4) + poly([(45, -9), (64, 0), (45, 9)], W) + '</g>', 'red pen')))
P['flow.c2'] = lambda: tray(((rect(-32, -45, 64, 95, W, 12) + el(0, -45, 32, 11, '#e6ddc8') + el(0, -45, 10, 4, '#a88a62'), 'kitchen roll'), (I_pap, 'plain paper'), (rect(-22, -60, 12, 115, '#e8593b', 3) + rect(12, -60, 12, 115, '#4aa3df', 3), '2 straws'), (f'<g transform="scale(.75)"><g transform="translate(-45 0)">{I_tape}</g><g transform="translate(50 0)">{rect(-22, -30, 44, 60, "#d9622b", 4)}{rect(-30, -42, 60, 14, "#a88a62", 3)}{rect(-30, 28, 60, 14, "#a88a62", 3)}</g></g>', 'tape, thread'), (thin(-22, 20, 20, -52, '#9aa3ad', 10) + thin(22, 20, -20, -52, '#9aa3ad', 10) + ''.join(f'<circle cx="{x}" cy="36" r="17" fill="none" stroke="#e8593b" stroke-width="10"/>' for x in (-26, 26)), 'scissors'), (I_gl, 'coloured water'), (circ(0, 0, 32, '#f2c14e') + B(0, 9, '5', 28), '5 rupee coin'), (f'<g transform="scale(.75)">{clock(0, -25, 45, .25)}<g transform="translate(0 50)">{I_rul}</g></g>', 'clock, ruler')))
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in P.items(): open(os.path.join(out, k + '.svg'), 'w').write(wrap(f()))
    print(len(P))

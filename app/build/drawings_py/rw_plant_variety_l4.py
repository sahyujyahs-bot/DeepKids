"""Pictures for sci.plants.plant-variety.L4: python3 rw_plant_variety_l4.py <out folder> [ne_10m countries geojson, for the maps]"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, caterpillar
from l45_h4 import rect, path, dashed, thin, drop, sun
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
GEO = sys.argv[2] if len(sys.argv) > 2 else None
CREAM, GREEN, DARK, BROWN, SOIL, WATER, CLAY, RED, SKIN, GREY, YEL = '#fff6e0', '#6fb84e', '#3f8f3a', '#8a5a34', '#7a5230', '#8fcdf0', '#cf7446', '#d8412f', '#b9794a', '#cfd5df', '#f3b61f'
o = {}
def put(k, body, bg=CREAM): o[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def B(x, y, s, size=26, a='middle', col=INK): return ''.join(big(x, y + i * (size + 5), t, size, col, a) for i, t in enumerate(s.split('|')))
def head(s): return B(400, 48, s, 32)
def arr(x1, y1, x2, y2, col=RED, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 20
    p = [(x2, y2), (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)), (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))]
    return thin(x1, y1, x2 - 12 * math.cos(a), y2 - 12 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 6)
def leaf(x, y, L=60, rot=0, f=GREEN):  # from its stalk end at x,y
    return g(f'<path class="o" d="M0,0 Q{L*.45},{-L*.38} {L},0 Q{L*.45},{L*.38} 0,0Z" fill="{f}"/>' + thin(4, 0, L * .8, 0, DARK, 3), x, y, 1, rot)
def heart(x, y, s=1, rot=0, f=GREEN): return g(f'<path class="o" d="M0,0 C-10,-34 30,-46 42,-26 C70,-20 84,6 96,22 C66,34 20,40 0,0Z" fill="{f}"/>' + thin(6, 0, 74, 12, DARK, 3), x, y, s, rot)
def stem(pts, w=10, f=DARK): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{f}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sprig(x, y, h=130, n=4, L=46, f=GREEN):
    b = stem([(x, y), (x, y - h)], 7)
    for i in range(n):
        yy = y - h * (i + 1) / (n + .3); b += leaf(x, yy, L, -28, f) + leaf(x, yy, L, 208, f)
    return b + leaf(x, y - h, L * .8, -90, f)
def pot(x, y, w=150, h=120, hole=True, f=CLAY):  # x centre, y bottom
    return poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w * .36, y), (x - w * .36, y)], f) + rect(x - w / 2 - 10, y - h - 20, w + 20, 26, f, 5) + (rect(x - 12, y - 7, 24, 8, INK, 2) if hole else '')
def cup(x, y, w=130, h=130, f='#e8eef4', soil=None, top=12):
    b = poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w * .37, y), (x - w * .37, y)], f)
    if soil: b += poly([(x - w / 2 + 2, y - h + top), (x + w / 2 - 2, y - h + top), (x + w * .37 - 2, y - 2), (x - w * .37 + 2, y - 2)], soil)
    return b
def glass(x, y, w=110, h=170, water=.6):
    hw = h * water
    return f'<polygon points="{x-w/2+6},{y-hw} {x+w/2-6},{y-hw} {x+w*.42},{y} {x-w*.42},{y}" fill="{WATER}"/>' + f'<polygon class="o" points="{x-w/2},{y-h} {x+w/2},{y-h} {x+w*.42},{y} {x-w*.42},{y}" fill="none"/>'
def ruler(x, y, L, cm, rot=0, h=46, nums=True):  # 0 at x
    b = rect(0, 0, L, h, '#f6d56b', 3); u = (L - 20) / cm
    for i in range(cm * 2 + 1): b += thin(10 + i * u / 2, 0, 10 + i * u / 2, 18 if i % 2 == 0 else 10, INK, 3)
    if nums: b += ''.join(B(10 + i * u, 42, str(i), 23) for i in range(0, cm + 1, max(1, cm // 5)))
    return g(b, x, y, 1, rot)
def person(x, y, s=1, shirt='#e48b2f', skin=SKIN, hair='#2b2030', mood=1, arms=True):  # x,y = chin
    b = poly([(-46, 110), (-36, 14), (36, 14), (46, 110)], shirt) + circ(0, -30, 34, skin)
    b += f'<path d="M-36,-34 Q-34,-72 0,-72 Q34,-72 36,-34 Q18,-52 -6,-50 Q-26,-48 -36,-34Z" fill="{hair}" stroke="{INK}" stroke-width="4"/>'
    b += dot(-12, -28, 4) + dot(12, -28, 4) + path(f'M-12,{-12 if mood > 0 else -8} Q0,{-2 if mood > 0 else -18} 12,{-12 if mood > 0 else -8}', 'none', 4)
    return g(b, x, y, s)
def hand(x, y, rot=0, s=1, skin=SKIN, sleeve='#2f8f8a'):  # pointing finger downwards, fingertip at x,y
    return g(rect(-34, -230, 68, 70, sleeve, 8) + rect(-28, -165, 56, 62, skin, 18) + rect(-13, -112, 26, 112, skin, 13) + thin(-7, -58, 7, -58, '#8a5430', 3), x, y, s, rot)
def qm(x, y, s=60, col=RED): return B(x, y, '?', s, 'middle', col)
def bud(x, y, s=1): return g(rect(-9, 0, 18, 70, '#7a4a2c', 8) + ''.join(poly([(0, 6), (dx, -18), (dx * .4, 4)], '#7a4a2c') for dx in (-24, -10, 10, 24)) + circ(0, -12, 13, '#a66b3d'), x, y, s)
def chilli(x, y, s=1, rot=0): return g('<path class="o" d="M-16,0 Q-22,70 20,120 Q16,60 18,0Z" fill="#d8352a"/>' + rect(-20, -14, 42, 16, DARK, 7) + thin(0, -14, -6, -34, DARK, 7), x, y, s, rot)
def garlic(x, y, s=1): return g('<path class="o" d="M0,-60 Q8,-20 44,0 Q66,44 0,54 Q-66,44 -44,0 Q-8,-20 0,-60Z" fill="#fbf4ea"/>' + path('M0,-40 Q-22,10 -6,52 M0,-40 Q22,10 8,52', 'none', 3), x, y, s)
def turmeric(x, y, s=1): return g(el(0, 0, 62, 24, '#c98a3a', -14) + el(-26, 24, 34, 16, '#c98a3a', 40) + el(34, 16, 30, 14, '#c98a3a', 60) + circ(60, -14, 15, '#f2981c'), x, y, s)
def neem(x, y, s=1, rot=0):
    b = stem([(0, 0), (130, 0)], 6)
    for i in range(5): b += leaf(12 + i * 24, 0, 48, -62) + leaf(12 + i * 24, 0, 48, 62)
    return g(b + leaf(130, 0, 44, 0), x, y, s, rot)
def goat(x, y, s=1):
    return g(el(0, 0, 76, 44, '#f1ece2') + ''.join(rect(dx, 30, 15, 66, '#f1ece2', 4) for dx in (-58, -34, 24, 46)) + el(88, -52, 36, 25, '#f1ece2', 24) + poly([(50, -32), (78, -58), (82, -30), (62, -6)], '#f1ece2') + path('M76,-74 Q62,-106 40,-106', 'none', 7) + el(56, -60, 20, 8, '#d9cdb8', 30) + dot(94, -58, 5) + path('M112,-32 Q108,-12 104,-4', 'none', 4), x, y, s)
def water_cells(x, y, w, h, full, cols=6, rows=5):  # soil grains with gaps: blue water, white air
    b = rect(x, y, w, h, WATER if full else '#ffffff', 0); dx, dy = w / cols, h / rows
    if not full:
        for i in range(cols + 1):
            for j in range(rows + 1):
                if (i * 2 + j) % 3 == 0 and 0 < i < cols and 0 < j < rows: b += f'<circle cx="{x+i*dx}" cy="{y+j*dy}" r="{dx*.42}" fill="{WATER}"/>'
    for i in range(cols):
        for j in range(rows): b += circ(x + (i + .5) * dx, y + (j + .5) * dy, min(dx, dy) * .42, '#a9774a')
    return b
def graph(xs, ymax, step, xt, yt, lines=(), x0=130, y0=490, W=590, H=370):
    b = ''; n = len(xs) - 1; X = lambda i: x0 + 30 + i * (W - 60) / n; Y = lambda v: y0 - v * H / ymax
    for v in range(0, ymax + 1, step): b += thin(x0, Y(v), x0 + W, Y(v), '#d9cfb4', 2) + B(x0 - 16, Y(v) + 9, str(v), 24, 'end')
    b += thin(x0, y0, x0 + W, y0, INK, 5) + thin(x0, y0, x0, y0 - H, INK, 5)
    b += ''.join(B(X(i), y0 + 34, str(t), 25) for i, t in enumerate(xs)) + B(x0 + W / 2, y0 + 76, xt, 26) + f'<g transform="rotate(-90 42 {y0-H/2})">{B(42, y0-H/2, yt, 26)}</g>'
    for vals, col in lines:
        b += f'<polyline points="{" ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(vals))}" fill="none" stroke="{col}" stroke-width="6"/>' + ''.join(dot(X(i), Y(v), 10, col) for i, v in enumerate(vals))
    return b, X, Y
def page(x, y, w, h): return rect(x, y, w, h, '#fffdf6', 10)
def tin(x, y, leaves, h=180, new=True):
    return rect(x - 85, y - h, 170, h, GREY, 8) + el(x, y - h, 85, 24, '#eef1f5') + el(x, y - h + 3, 70, 16, '#fff' if new else '#dcc79a') + (leaf(x - 50, y - h, 46, -14) + leaf(x, y - h + 4, 46, 12) + leaf(x - 20, y - h - 8, 46, -30) if leaves else '')

# ---- cards
b = rect(-10, 470, 820, 140, SOIL, 0) + path('M400,470 L400,560 M400,500 L350,545 M400,505 L452,552 M400,530 L376,580', 'none', 6, '#f4e4c4')
b += sprig(400, 470, 250, 5, 74) + goat(150, 372, 1.1) + caterpillar(575, 448, .6) + circ(470, 330, 15, '#dfe7e2') + circ(486, 342, 11, '#b9cfb4') + circ(462, 347, 9, '#dfe7e2')
b += B(150, 232, 'a goat') + B(600, 412, 'a caterpillar') + B(640, 300, 'a spot of mould') + lead(540, 296, 486, 328) + B(630, 545, 'roots hold the|plant in one place', 26, 'middle', '#fff') + lead(505, 540, 452, 540)
put('expl.0', head("The plant can't walk away from them") + b)
b = head('Defence chemicals in plants you may know')
for i, (d, n, c, e) in enumerate([(neem(-60, 0, .72), 'neem leaf', 'azadirachtin', 'bitter'), (bud(0, -40, 1.3), 'clove bud', 'eugenol', 'smells strong'), (chilli(0, -44, 1), 'chilli', 'capsaicin', 'burns'), (garlic(0, 6, 1.1), 'garlic, crushed', 'allicin', 'sharp smell')]):
    x = 106 + i * 196; b += rect(x - 90, 90, 180, 440, '#fffdf6', 14) + g(d, x, 210) + B(x, 340, n, 23) + thin(x - 60, 362, x + 60, 362, '#c9b98f', 3) + B(x, 412, c, 25, 'middle', '#a2321f') + B(x, 470, e, 25)
put('expl.0.0', b)
b = rect(-10, 530, 820, 90, SOIL, 0) + stem([(400, 530), (400, 130)], 14)
for x, y, r in [(400, 420, 190), (400, 330, -12), (400, 240, 194), (400, 160, -16)]: b += leaf(x, y, 150, r)
b += f'<circle cx="290" cy="390" r="20" fill="{CREAM}"/><circle cx="322" cy="424" r="15" fill="{CREAM}"/>' + caterpillar(300, 362, .62)
b += arr(382, 400, 382, 190) + arr(420, 290, 480, 276) + arr(372, 212, 318, 200) + arr(424, 136, 484, 118)
b += B(130, 440, 'bitten leaf') + lead(200, 430, 262, 412) + B(640, 420, 'red arrows:|the signal goes|through the stem') + B(630, 215, 'these leaves make|more defence chemicals') + B(130, 205, 'this one too')
put('expl.1', head('One leaf is bitten, and the others get ready') + b)
b = head('Four ways without a bad taste')
def cell(i, d, t): x, y = 30 + (i % 2) * 380, 80 + (i // 2) * 260; return rect(x, y, 360, 245, '#fffdf6', 14) + g(d, x + 180, y + 95) + B(x + 180, y + 222, t, 25)
b += cell(0, stem([(-140, 40), (140, 10)], 16, BROWN) + ''.join(poly([(x, 36 - x * .1), (x + 14, 32 - x * .1), (x + 4, -44 - x * .1)], '#f0e2c0') for x in (-100, -30, 40, 100)) + leaf(-60, 40, 56, 60) + leaf(70, 26, 56, 55), 'bael: long thorns')
b += cell(1, ''.join(thin(130 * math.cos(a), 66 * math.sin(a), 152 * math.cos(a), 88 * math.sin(a), DARK, 3) for a in [k * math.pi / 18 for k in range(36)]) + el(0, 0, 130, 66, GREEN) + thin(-110, 0, 110, 0, DARK, 4) + ''.join(thin(x, y, x + 5, y - 15, '#e5f6d8', 3) for x in range(-90, 100, 30) for y in (-26, 30)), 'bhindi leaf: tiny hairs')
b += cell(2, rect(-60, -90, 120, 190, BROWN, 4) + path('M-44,-34 L44,-4', 'none', 9, '#4a2f1b') + path('M30,-6 Q34,30 26,66 Q24,88 36,92 Q48,86 42,62 Q36,30 42,-4Z', '#ffffff', 3) + el(112, 60, 20, 11, INK) + lead(96, 54, 46, 54) + B(122, 30, 'insect', 23), 'rubber tree: sticky latex')
mim = lambda a: stem([(0, 40), (0, -60)], 6) + ''.join(leaf(0, y, 48, r) for y in (-50, -30, -10, 10) for r in ((-20, 200) if a else (-76, 256)))
b += cell(3, g(mim(True), -90, 10) + arr(-24, 0, 24, 0) + g(mim(False), 82, 10) + hand(122, -32, 24, .42), 'touch-me-not: folds up')
put('expl.2', b)
b = head('A chilli is eaten: what happens to the seeds?') + thin(400, 84, 400, 580, '#c9b98f', 4)
bird = lambda s=1: g(el(0, 0, 58, 36, '#6b5444', -14) + circ(50, -32, 25, '#2b2422') + poly([(72, -40), (100, -30), (72, -24)], '#e0a030') + dot(56, -38, 5, '#fff') + poly([(-50, 10), (-112, 36), (-46, 32)], '#6b5444') + el(-8, 30, 18, 8, '#d8412f') + thin(0, 34, 0, 58) + thin(16, 32, 16, 58), 0, 0, s)
mouse = el(0, 0, 62, 36, '#a79c92') + el(56, -10, 30, 23, '#a79c92', 20) + circ(40, -34, 15, '#e2b8b0') + dot(64, -14, 5) + path('M-58,6 Q-110,0 -120,-40', 'none', 6) + thin(-20, 34, -20, 46) + thin(26, 34, 26, 46)
seeds = lambda ok: ''.join(circ(x, y, 9, '#f6dd92') + ('' if ok else thin(x - 9, y - 9, x + 9, y + 9, RED, 4) + thin(x + 9, y - 9, x - 9, y + 9, RED, 4)) for x, y in ((-34, 0), (0, -10), (34, 2)))
b += g(bird(), 130, 190) + chilli(285, 130, .9) + arr(200, 262, 200, 312) + g(seeds(True), 200, 342) + B(200, 395, 'swallowed whole') + arr(200, 408, 200, 450) + rect(20, 530, 360, 20, SOIL, 0) + stem([(200, 530), (200, 490)], 7) + leaf(200, 492, 40, -30) + leaf(200, 492, 40, 210) + B(200, 582, 'they grow somewhere else')
b += g(mouse, 560, 190) + chilli(700, 130, .9) + arr(600, 262, 600, 312) + g(seeds(False), 600, 342) + B(600, 395, 'chewed and crushed') + arr(600, 408, 600, 450) + B(600, 510, "they can't grow") + B(130, 105, 'bird') + B(540, 105, 'mouse')
put('expl.3', b)
b = B(130, 52, 'the plant', 27) + B(395, 52, 'its chemical', 27) + B(655, 52, 'what we use it for', 27)
for i, (d, n, c, u) in enumerate([(neem(-52, 0, .62), 'neem', 'azadirachtin', 'keep weevils|out of grain'), (bud(0, -36, .95), 'clove', 'eugenol', 'make an aching|tooth numb'), (chilli(0, -34, .62), 'chilli', 'capsaicin', 'a cream for|sore joints'), (turmeric(0, 0, .66), 'turmeric', 'curcumin', 'colour food|and cloth')]):
    y = 138 + i * 125; b += rect(20, y - 58, 760, 114, '#fffdf6', 12) + g(d, 90, y) + B(206, y + 9, n, 24) + arr(270, y, 306, y) + B(395, y + 9, c, 26, 'middle', '#a2321f') + arr(486, y, 522, y) + B(655, y - 6, u, 26)
put('expl.4', b)
b = rect(-10, 390, 820, 220, '#6e5138', 0) + f'<rect y="360" width="800" height="32" fill="{WATER}" opacity=".8"/>' + rect(368, 190, 64, 220, BROWN, 6) + el(400, 142, 190, 68, DARK) + el(304, 166, 96, 42, GREEN) + el(496, 166, 96, 42, GREEN)
b += path('M384,400 Q240,470 60,450 M416,400 Q560,470 740,450', 'none', 20, BROWN)
for x in (80, 140, 200, 260, 540, 600, 660, 720): b += rect(x - 9, 290, 18, 160, BROWN, 9)
b += arr(200, 226, 200, 276, '#2f7fd0') + arr(600, 226, 600, 276, '#2f7fd0') + arr(140, 330, 140, 430, '#bfe2ff', 5) + arr(660, 330, 660, 430, '#bfe2ff', 5) + B(120, 262, 'air goes in') + B(700, 262, 'air goes in') + B(400, 540, 'mud with hardly any air in it', 28, 'middle', '#fff') + B(460, 490, 'sea water', 26, 'middle', '#fff') + thin(470, 464, 480, 380, '#fff', 3) + dot(480, 378, 6, '#fff')
put('expl.5', head('Mangrove roots that stick up into the air') + b)
b = thin(400, 30, 400, 580, '#c9b98f', 4) + rect(0, 500, 396, 110, '#e5c684', 0) + sun(50, 120, 20) + rect(165, 190, 92, 320, '#4e9a4a', 46) + rect(183, 220, 56, 280, '#a8dcc8', 28) + rect(92, 270, 44, 110, '#4e9a4a', 22) + rect(120, 350, 52, 34, '#4e9a4a', 12) + rect(284, 240, 44, 110, '#4e9a4a', 22) + rect(250, 320, 52, 34, '#4e9a4a', 12)
b += ''.join(thin(x, y, x + 12, y - 8, INK, 3) for x in (262,) for y in (230, 300, 420, 470)) + B(224, 150, 'thick, waxy skin') + lead(210, 160, 224, 196) + B(206, 560, 'water is stored inside')
b += rect(404, 250, 410, 260, WATER, 0) + rect(404, 500, 410, 110, '#6e5138', 0) + el(560, 250, 90, 18, GREEN) + path('M560,256 Q580,400 550,520', 'none', 20, DARK) + path('M560,262 Q580,400 550,512', 'none', 6, '#eaf6ff') + path('M550,520 L480,560 M550,520 L620,565 M550,520 L556,580', 'none', 7, '#f4e4c4') + arr(600, 310, 592, 440, '#2f7fd0')
b += circ(710, 400, 56, '#b9dba0') + ''.join(circ(710 + 28 * math.cos(a), 400 + 28 * math.sin(a), 12, '#eaf6ff') for a in [k * math.pi / 3 for k in range(6)]) + lead(660, 378, 576, 360) + B(690, 300, 'stalk, cut across:|air tubes', 24) + B(600, 190, 'lotus: air goes down|to the roots')
put('expl.5.0', b + B(210, 52, 'a cactus, dry place', 28) + B(600, 52, 'a lotus, pond', 28))
def shelf(y): return rect(-10, y, 820, 22, '#b98b55', 0)
b = tin(220, 400, True) + tin(580, 400, False) + shelf(400) + B(220, 130, 'neem leaves:|the one thing we change') + lead(220, 172, 214, 206) + B(580, 130, 'nothing added:|this is the control') + lead(580, 172, 580, 206) + B(400, 480, 'the same: rice, amount, tin, shelf, number of days', 27) + B(400, 540, 'After a month, count the insects in one cup from each.', 27)
put('expl.7', head('A fair test') + b)
b = tin(200, 400, True) + tin(560, 400, False, new=False) + shelf(400) + rect(670, 310, 110, 90, '#5a6068', 6) + path('M700,300 Q690,275 705,258 Q722,280 716,300Z M740,300 Q730,275 745,258 Q762,280 756,300Z', '#f28a2c', 3) + B(200, 176, 'neem leaves') + B(560, 176, 'no leaves') + B(200, 320, 'new rice') + B(560, 320, 'old rice') + B(725, 236, 'hot stove') + B(400, 482, 'Different: the leaves, the rice and the place.', 27) + B(400, 530, 'So which one made the difference?', 27, 'middle', RED)
put('expl.7.0', head('Not a fair test') + b)
b = page(190, 120, 420, 410) + thin(400, 120, 400, 530, INK, 4) + B(295, 170, 'Day', 28) + B(505, 170, 'Tallest shoot|(cm)', 26)
for i, (a, c) in enumerate([(0, 2), (7, 3), (14, 5), (21, 9)]): y = 222 + i * 77; b += thin(190, y, 610, y, INK, 3) + B(295, y + 50, str(a), 32) + B(505, y + 50, str(c), 32)
put('expl.8', head('First a table: one row for each day') + b + B(400, 576, 'example numbers', 25))
gr, X, Y = graph([0, 7, 14, 21], 10, 2, 'day', 'tallest shoot (cm)', [([2, 3, 5, 9], '#2f8f3a')])
put('expl.8.0', B(420, 52, 'Then a line graph of the same numbers', 30) + gr + dashed([(X(1), 490), (X(1), Y(3)), (130, Y(3))], RED, 4) + B(560, 420, 'day 7: go up|till you are level with 3', 25, 'middle', RED) + B(385, 220, 'steep: the mint|grew fast here', 25) + lead(470, 236, X(2) + 95, Y(7)))
b = rect(-10, 420, 820, 190, WATER, 0) + rect(-10, 520, 820, 90, SOIL, 0) + path('M100,540 Q400,520 700,540', 'none', 10, BROWN)
def fern(x, y, s=1): return stem([(x, 536), (x, y)], 6) + ''.join(g(f'<path class="o" d="M0,0 Q16,-62 54,-46 Q62,-14 0,0Z" fill="{GREEN}"/>', x, y, s, r) for r in (-52, 38, 128, 218))
b += fern(170, 260, 1.1) + fern(330, 210, 1.3) + fern(500, 270, 1.1) + fern(640, 230, 1.2) + B(400, 585, 'shallow water and mud', 26, 'middle', '#fff') + B(400, 112, 'four leaflets on each stalk')+ lead(350, 124, 340, 168)
put('expl.9.0', head('Sushni shak, a water fern') + b)
b = head('A fair trial of a remedy')
for k, (x, t, c) in enumerate([(205, 'gets the remedy', '#e48b2f'), (595, 'gets the placebo', '#4a86c8')]):
    b += rect(x - 180, 80, 360, 380, '#fffdf6', 14) + B(x, 124, ['one group', 'the control group'][k], 27) + B(x, 158, t, 26, 'middle', '#a2321f') + cup(x, 250, 64, 70, '#b9c2cc') + el(x, 181, 31, 8, '#9a6430')
    b += ''.join(person(x - 130 + i * 65, 315 + j * 92, .48, c, [SKIN, '#8a5430', '#d09a6a'][(i + j) % 3], mood=1) for i in range(5) for j in range(2))
b += B(400, 510, 'Same number of people, same illness, same kind of cup.', 27) + B(400, 556, 'Nobody is told which group they are in.', 27)
put('expl.10', b)
b = head('A cold, and no remedy at all')
for i in range(7): b += rect(24 + i * 108, 110, 104, 300, '#fffdf6' if i < 6 else '#e3f3d6', 8) + B(76 + i * 108, 150, f'day {i+1}', 25)
for i in range(7): b += person(76 + i * 108, 270, .78, '#4a86c8', SKIN, mood=-1 if i < 4 else 1) + (el(76 + i * 108, 252, 8, 6, RED) if i < 5 else '')
b += B(76, 452, 'ill', 27) + B(724, 452, 'well', 27) + arr(120, 443, 670, 443) + B(400, 502, 'Most colds go away in about a week by themselves.', 28) + B(400, 546, "So one person who gets well doesn't|show that the remedy did it.", 27)
put('expl.10.0', b)
b = thin(400, 90, 400, 580, '#c9b98f', 4) + B(200, 110, 'one drop on a tooth', 28) + path('M110,330 Q110,240 200,262 Q290,240 290,330 Q284,390 262,470 Q240,500 228,420 Q200,380 172,420 Q160,500 138,470 Q116,390 110,330Z', '#fdfbf2') + el(200, 270, 54, 22, '#ffffff') + drop(200, 205, .9, '#d79a3a') + B(200, 550, 'this one place goes numb') + B(312, 225, 'cotton', 24) + lead(300, 234, 246, 264)
child = lambda f: circ(0, -130, 46, f) + rect(-46, -80, 92, 150, f, 26) + rect(-84, -76, 30, 130, f, 15) + rect(54, -76, 30, 130, f, 15) + rect(-42, 60, 36, 130, f, 14) + rect(6, 60, 36, 130, f, 14)
b += B(600, 110, 'a spoonful swallowed', 28) + g(child('#f0998a'), 640, 335, .95) + el(480, 260, 40, 20, GREY) + el(480, 256, 30, 11, '#d79a3a') + thin(440, 264, 412, 290, INK, 10) + arr(524, 246, 580, 220) + B(600, 550, 'it reaches the whole body')
put('expl.11', head('The same clove oil') + b)
pat = lambda x: page(x - 95, 150, 190, 240) + B(x, 200, 'PATENT', 30) + ''.join(thin(x - 66, y, x + 66, y, '#b5b0a0', 4) for y in (226, 246, 266)) + circ(x + 52, 352, 20, YEL) + turmeric(x - 24, 330, .6)
b = B(140, 118, '1995', 32) + pat(140) + B(140, 438, 'a patent for haldi|on wounds') + arr(246, 270, 292, 270) + ''.join(rect(305, 180 + i * 44, 190, 34, '#ead3a0', 6) + ''.join(thin(322 + k * 26, 197 + i * 44, 338 + k * 26, 197 + i * 44, '#7a5230', 4) for k in range(6)) for i in range(4)) + B(400, 438, 'old Indian writings|already say it') + arr(506, 270, 552, 270) + B(660, 118, '1997', 32) + pat(660) + thin(575, 160, 745, 380, RED, 12) + thin(745, 160, 575, 380, RED, 12) + B(660, 438, 'the patent|is cancelled')
put('expl.13', b + B(400, 545, 'You get a patent only for something new.', 28))
b = head('How many years before they flower?')
for i, (n, v, t, c) in enumerate([('neelakurinji', 12, 'about 12', '#7d74d6'), ('muli bamboo', 48, 'about 48', '#6fb84e'), ('talipot palm', 80, '30 to 80', '#e0a93a')]):
    y = 130 + i * 130; b += B(230, y + 46, n, 27, 'end') + rect(250, y, v * 5, 70, c, 4) + (f'<rect x="402" y="{y+2}" width="246" height="66" fill="#f7e2ae"/>' + dashed([(400, y), (400, y + 70)], INK, 4) if i == 2 else '') + B(250 + v * 5 + 14, y + 46, t, 27, 'start')
b += thin(250, 510, 660, 510, INK, 4) + ''.join(thin(250 + v * 5, 510, 250 + v * 5, 522, INK, 4) + B(250 + v * 5, 552, str(v), 25) for v in (0, 20, 40, 60, 80)) + B(455, 586, 'years', 25)
put('expl.15', b)
b = head('Where they first grew')
for i, (n, w, c) in enumerate([('neem, peepal, amaltas', 'India', '#dff0cf'), ('tamarind', 'Africa', '#fffdf6'), ('gulmohar', 'Madagascar', '#fffdf6'), ('chilli, potato, lantana', 'the Americas', '#fffdf6'), ('eucalyptus', 'Australia', '#fffdf6'), ('clove', 'islands of Indonesia', '#fffdf6')]):
    y = 84 + i * 82; b += rect(40, y, 720, 72, c, 8) + B(64, y + 46, n, 27, 'start') + arr(400, y + 36, 440, y + 36) + B(470, y + 46, w, 27, 'start')
put('expl.16.1', b)
b = head('Inside the soil of two pots')
for x, full in ((205, False), (595, True)):
    b += rect(x - 160, 250, 320, 262, CLAY, 10) + water_cells(x - 142, 256, 284, 240, full) + (rect(x - 20, 494, 40, 20, CREAM, 0) + drop(x, 540, .7, WATER) if not full else '')
    rc = '#fffdf0' if not full else '#5b3a1e'
    for p in ([(x, 250), (x - 30, 330), (x - 62, 420 if not full else 340)], [(x, 250), (x + 16, 340), (x + 4, 450 if not full else 350)], [(x, 250), (x + 50, 320), (x + 92, 410 if not full else 330)]): b += stem(p, 15, INK) + stem(p, 9, rc)
    b += sprig(x, 250, 120, 3, 46, GREEN if not full else '#d9c552')
b += B(205, 585, 'hole: some water, some air', 26) + B(595, 585, 'no hole: only water, no air', 26) + B(400, 130, 'blue: water', 25) + B(400, 166, 'white: air', 25)
put('expl.18', b)
b = pot(400, 560, 420, 250) + f'<rect x="206" y="312" width="388" height="36" fill="{SOIL}"/>' + sprig(270, 300, 170, 4, 50)
hx = 440; b += f'<path d="M206,314 L594,314 L566,470 L234,470Z" fill="{SOIL}"/>' + hand(hx, 404, 0, 1.3) + dashed([(hx + 30, 318), (660, 318)], INK, 4) + dashed([(hx + 24, 404), (660, 404)], INK, 4) + arr(650, 340, 650, 322) + arr(650, 382, 650, 400) + B(716, 372, '2 cm', 30)
b += B(680, 210, 'the first line|on your finger') + lead(584, 222, 452, 326)
put('expl.18.0', head('How dry is it down here?') + b)
b = stem([(40, 380), (760, 380)], 48, INK) + stem([(40, 380), (760, 380)], 40, '#7cc25a')
for x in (250, 620): b += rect(x - 12, 352, 24, 56, '#4f9440', 4) + path(f'M{x},354 Q{x+10},270 {x+40},240', 'none', 14, DARK) + heart(x + 36, 240, 1.25, -50) + el(x + 32, 344, 14, 18, '#cdeaa8', 20) + el(x - 2, 414, 15, 19, '#8a5a34')
b += B(120, 250, 'leaf') + lead(160, 242, 300, 200) + B(440, 262, 'bud: can become|a new shoot') + lead(400, 300, 296, 342) + B(150, 500, 'brown bump:|a root starts here') + lead(200, 470, 242, 426) + B(636, 476, 'node') + lead(636, 448, 626, 404) + thin(290, 446, 574, 446, INK, 4) + B(430, 486, 'internode: no bud,|no bump')
put('expl.19', head('A money plant stem from close by') + b)
b = rect(-10, 300, 820, 310, SOIL, 0) + rect(90, 370, 620, 70, '#b5a04a', 20)
for x in (250, 550): b += rect(x - 12, 364, 24, 82, '#8f7a30', 5) + path(f'M{x},366 Q{x},250 {x+10},140', 'none', 14, GREEN) + leaf(x + 6, 190, 120, -56) + leaf(x + 2, 230, 120, 226) + leaf(x + 2, 270, 90, -30) + ''.join(stem([(x + dx, 444), (x + dx * 2.2, 500), (x + dx * 3, 548)], 6, '#f4e4c4') for dx in (-18, -6, 8, 20))
b += B(400, 350, 'nothing grows here', 25, 'middle', '#fff') + B(112, 480, 'node', 27, 'middle', '#fff') + lead(140, 462, 238, 428) + B(400, 560, 'new roots', 27, 'middle', '#fff') + B(716, 210, 'new shoots', 27) + lead(660, 222, 572, 250)
put('expl.19.0', head('A piece of sugarcane in the soil') + b)

# ---- flashcards
b = ''
for x, n, f, t in ((210, 'A', '#f0dd9a', 'nothing added:|the control'), (590, 'B', '#8a5a34', 'powder added:|this one we test')): b += rect(x - 140, 170, 280, 240, '#dfe9f0', 16) + rect(x - 84, 220, 168, 140, '#f0dd9a', 8) + (rect(x - 84, 220, 168, 46, f, 8) if n == 'B' else '') + B(x, 145, n, 34) + B(x, 456, t, 28)
put('term.7', head('control') + b + B(400, 560, 'You compare B with A.', 27))
b = rect(300, 190, 150, 300, '#c97b3a', 18) + rect(330, 130, 90, 64, '#f5f5f5', 8) + page(312, 260, 126, 150) + B(375, 300, '5 ml', 32) + B(375, 346, 'twice|a day', 27) + el(570, 360, 60, 26, GREY) + el(570, 356, 46, 16, '#c97b3a') + thin(628, 352, 740, 310, INK, 12) + B(590, 440, '5 ml, one small|spoonful') + B(150, 320, 'how much,|and how often') + lead(226, 320, 318, 320)
put('term.9', head('dose') + b)
b = f'<rect width="800" height="600" fill="#dff0f7"/>' + rect(-10, 430, 820, 180, '#d8c67a', 0) + ''.join(thin(x, 470, x + 50, 470, '#a8954a', 5) + thin(x + 20, 520, x + 70, 520, '#a8954a', 5) + thin(x - 10, 566, x + 40, 566, '#a8954a', 5) for x in (20, 90, 660, 730))
for x, s in ((230, 1), (330, 1.25), (440, 1.3), (560, 1.05)): b += rect(x - 16, 300, 32, 170, BROWN, 4) + el(x, 240, 84 * s, 92 * s, DARK if x % 20 else '#4f9a44')
b += rect(376, 416, 64, 64, '#b9b4aa', 4) + poly([(366, 418), (408, 380), (450, 418)], '#a39d92') + rect(396, 440, 24, 40, INK, 10) + B(110, 400, 'fields') + B(700, 400, 'fields') + B(400, 560, 'nobody cuts these old trees', 28)
put('term.13', b + head('sacred grove'))
put('term.14', head('node') + stem([(400, 560), (400, 110)], 34, INK) + stem([(400, 560), (400, 110)], 26, '#7cc25a') + ''.join(rect(380, y - 10, 40, 20, '#4f9440', 4) + path(f'M400,{y} Q{400+d*50},{y-20} {400+d*80},{y-60}', 'none', 10, DARK) + (heart(480, y - 60, 1.1, -30) if d > 0 else g(heart(0, 0, 1.1, -30), 320, y - 60).replace('scale(1)', 'scale(-1 1)')) + el(400 - d * 24, y + 4, 11, 14, '#8a5a34') for y, d in ((230, 1), (430, -1))) + B(160, 236, 'node') + lead(200, 228, 378, 230) + B(640, 438, 'node') + lead(600, 430, 424, 430) + B(680, 220, 'leaf') + lead(646, 212, 540, 180) + B(600, 330, 'a smooth piece|between two nodes') + lead(490, 330, 420, 330))

# ---- story
b = page(110, 90, 580, 480) + thin(220, 140, 220, 480, INK, 4) + thin(220, 480, 650, 480, INK, 4) + ''.join(B(206, 489 - v * 20, str(v), 24, 'end') + thin(214, 480 - v * 20, 220, 480 - v * 20) for v in (0, 5, 10, 15))
for i, (n, v) in enumerate((('hibiscus', 14), ('tulsi', 2), ('neem', 1))): x = 250 + i * 135; b += rect(x, 480 - v * 20, 90, v * 20, GREEN, 2) + B(x + 45, 480 - v * 20 - 12, str(v), 27) + B(x + 45, 520, n, 26)
put('story.2', B(400, 62, "Meenakshi's count: bitten leaves out of 20", 30) + b)

# ---- steps
gr, X, Y = graph([2, 3, 4, 5, 6, 7], 16, 4, 'day', 'squares with mould', [], W=430)
key = rect(576, 110, 214, 190, '#fffdf6', 10) + ''.join(rect(588, 126 + i * 42, 30, 26, c, 4) + B(626, 148 + i * 42, t, 24, 'start') for i, (c, t) in enumerate((('#4a86c8', 'A plain'), ('#9aa2ab', 'B rice flour'), (YEL, 'C haldi'), ('#7a4a2c', 'D clove'))))
put('setup.e1.5', head('Your graph, still empty') + gr + key)
put('setup.e1.6', page(60, 90, 680, 480) + ''.join(rect(90, 112 + i * 150, 620, 134, '#fff', 8) + B(112, 150 + i * 150, t, 28, 'start') + ''.join(thin(112, 186 + i * 150 + k * 36, 680, 186 + i * 150 + k * 36, '#c9d3dd', 3) for k in (0, 1)) for i, t in enumerate(('What I think now:', 'What I saw (my numbers):', 'Why I think it happened:'))) + head('Three things to say or write'))
b = poly([(270, 300), (530, 300), (500, 570), (300, 570)], '#6f8a78') + rect(250, 276, 300, 30, '#5b7464', 8) + g(rect(0, 0, 300, 26, '#5b7464', 8), 552, 270, 1, -60)
for i, (x, y, r) in enumerate(((330, 226, -10), (430, 220, 8), (370, 150, 4), (460, 140, -8))): b += g(rect(-46, -32, 92, 64, '#dfe9f0', 8) + rect(-26, -18, 52, 36, '#e7d48e', 4) + B(36, 26, 'ABCD'[i], 23), x, y, 1, r)
b += arr(210, 130, 250, 240) + B(120, 130, 'closed boxes,|straight into|the bin', 27) + B(130, 420, 'then wash|your hands|with soap', 27)
put('setup.e1.7', b)
b = stem([(150, 70), (150, 560)], 40, INK) + stem([(150, 70), (150, 560)], 32, '#7cc25a') + path('M168,300 Q300,290 420,300 Q520,306 610,300', 'none', 20, INK) + path('M168,300 Q300,290 420,300 Q520,306 610,300', 'none', 13, '#fffdf0') + ruler(160, 340, 540, 6, 0, 60, False)
b = b + ''.join(B(170 + i * 520 / 6, 392, str(i * 10), 24) for i in range(7)) + B(90, 300, 'stem', 26) + dashed([(170, 300), (170, 340)], RED, 4) + dashed([(610, 300), (610, 340)], RED, 4) + B(290, 206, '0 is where the root|leaves the stem') + lead(196, 250, 172, 292) + B(610, 206, 'read here,|at the tip') + lead(610, 246, 610, 292) + B(430, 470, 'ruler in millimetres (drawn much bigger)', 26) + B(430, 520, 'This root is about 51 mm long.', 26)
put('setup.e2.3', head('Measuring one root') + b)
b = page(80, 100, 640, 440) + thin(120, 450, 680, 450, INK, 5) + ''.join(f'<rect x="{180+i*180}" y="200" width="80" height="250" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="12 10"/>' + qm(220 + i * 180, 345) + B(220 + i * 180, 500, n, 34) for i, n in enumerate('ABC'))
put('setup.e2.4', head('One strip, as long as the longest root') + b + B(400, 580, 'No root? Then leave its place empty.', 26))
b = pot(400, 560, 330, 230) + poly([(250, 340), (550, 340), (520, 540), (280, 540)], SOIL) + stem([(400, 440), (400, 180)], 14) + ''.join(stem([(400, 420), (400 + d, 470), (400 + d * 1.5, 510)], 7, '#fffdf0') for d in (-44, -16, 16, 44)) + heart(400, 250, 1.3, -30) + g(heart(0, 0, 1.1, -30), 400, 210).replace('scale(1)', 'scale(-1 1)')
b += path('M640,150 L740,110 L770,190 L670,230Z', '#cfd5df', 4) + path('M640,170 Q560,210 520,310', 'none', 9, WATER) + B(150, 440, 'roots in|the soil') + lead(206, 440, 340, 480) + B(190, 590, 'hole for extra water', 25) + lead(312, 580, 388, 566) + B(690, 290, 'water|slowly')
put('setup.e2.5', b + head('Your new plant moves into soil'))
b = rect(-10, 470, 820, 140, '#eceae2', 0) + ''.join(thin(40, y, 760, y, '#c9c6ba', 3) for y in (500, 530, 560)) + g(cup(0, 65, 150, 160, '#e8eef4'), 250, 330, 1, 110) + g(poly([(-72, -74), (72, -74), (55, 74), (-55, 74)], SOIL) + ''.join(stem([(x, -60), (x + d, 0), (x - d, 60)], 6, '#efe2c6') for x, d in ((-44, 8), (-14, -9), (16, 8), (44, -6))), 480, 400, 1, 100) + hand(190, 250, -50, .9)
b += arr(310, 250, 420, 300) + B(560, 200, 'let the lump of soil|slide out') + B(670, 330, 'look at the roots|on the sides') + lead(620, 372, 530, 400) + B(400, 590, 'newspaper', 26)
put('setup.e3.4', b + head('Tip the cup on newspaper'))
b = ''.join(rect(40, 110 + i * 145, 720, 125, '#fffdf6', 12) + B(90, 188 + i * 145, n, 40) + circ(170, 172 + i * 145, 32, YEL) + ''.join(f'<circle cx="{246+k*76}" cy="{172+i*145}" r="30" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8"/>' for k in range(6)) + B(718, 182 + i * 145, '…', 34) for i, n in enumerate('ABC'))
put('setup.e3.5', head('One coin for each healthy seedling') + b + B(400, 580, 'How many coins does each row get?', 27))
b = ''.join(rect(50 + i * 240, 120, 220, 380, '#fffdf6', 14) + circ(160 + i * 240, 210, 56, c) + rect(95 + i * 240, 300, 130, 90, '#fff', 8) + qm(160 + i * 240, 365, 54) + B(160 + i * 240, 440, t, 26) for i, (c, t) in enumerate((('#5aa84a', 'tested,|it works'), ('#f5cf45', 'not tested|yet'), ('#e0503a', "tested, didn't|work"))))
put('setup.a1.3', head('How many of each?') + b)
b = rect(20, 80, 300, 500, '#dff0cf', 14) + B(170, 124, 'Native to India', 30) + ''.join(B(170, 172 + i * 50, t, 27) for i, t in enumerate(('neem', 'peepal', 'banyan', 'mango', 'jamun', 'amaltas', 'palash', 'ashoka'))) + rect(336, 80, 444, 500, '#fffdf6', 14) + B(558, 124, 'Visitors', 30)
b += ''.join(B(356, 172 + i * 53, n, 26, 'start') + B(764, 172 + i * 53, w, 25, 'end', '#a2321f') for i, (n, w) in enumerate((('gulmohar', 'Madagascar'), ('tamarind', 'Africa'), ('eucalyptus', 'Australia'), ('rain tree', 'the Americas'), ('papaya', 'the Americas'), ('bougainvillea', 'South America'), ('money plant', 'Pacific island'), ('coconut', 'still argued'))))
put('setup.a2.0', head('Where did they first grow?') + b)
if GEO:
    F = json.load(open(GEO))['features']; R = []
    for f in F:
        if f['properties']['ADMIN'] == 'India':
            G = f['geometry']; R += [r for p in (G['coordinates'] if G['type'] == 'MultiPolygon' else [G['coordinates']]) for r in p]
    k = math.cos(math.radians(22)); S = 540 / 31.5
    P = lambda lo, la, x0=150: (x0 + (lo - 68) * k * S, 575 - (la - 6.3) * S)
    def india(x0): return ''.join('<path d="M' + 'L'.join('%.1f,%.1f' % P(*p[:2], x0) for p in r) + f'Z" fill="#f6e3b0" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' for r in R)
    def spot(lo, la, rx, ry, c, x0, rot=0): x, y = P(lo, la, x0); return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{c}" stroke="{INK}" stroke-width="3" transform="rotate({rot} {x:.0f} {y:.0f})"/>', x, y
    x0 = 20; a, ax, ay = spot(91.3, 25.5, 22, 9, '#5aa84a', x0); c, cx, cy = spot(79.1, 14.0, 9, 15, '#c8402f', x0, 10); e, ex, ey = spot(77.0, 10.6, 8, 17, '#7d74d6', x0, -12)
    put('expl.14.0', f'<rect width="800" height="600" fill="#dceff7"/>' + india(x0) + a + c + e + B(640, 330, 'pitcher plant:|Meghalaya', 27) + lead(540, 322, ax + 6, ay) + B(630, 420, 'red sanders:|southern Andhra Pradesh', 27) + lead(530, 412, cx + 4, cy) + B(630, 515, 'neelakurinji:|hills of Kerala and|Tamil Nadu', 27) + lead(530, 506, ex + 4, ey))
    put('setup.a3.1', f'<rect width="800" height="600" fill="#dceff7"/>' + india(40) + B(620, 220, 'Find the home|of your plant', 30) + B(620, 330, 'colour it, and write|the name of the state', 27) + g(rect(0, -14, 170, 28, '#7d74d6', 4) + poly([(0, -14), (-36, 0), (0, 14)], '#f0d9b0') + poly([(-22, -5), (-36, 0), (-22, 5)], '#7d74d6'), 540, 470, 1, -20))
b = rect(70, 130, 270, 380, '#2f6f8f', 14) + B(205, 190, 'PASSPORT', 32, 'middle', '#fff') + circ(205, 340, 86, CREAM) + sprig(205, 412, 110, 3, 40) + person(600, 430, 1.3, '#d9622b') + rect(400, 110, 370, 170, '#fff', 30) + poly([(560, 278), (606, 278), (590, 322)], '#fff') + thin(563, 278, 603, 278, '#fff', 7) + B(585, 176, 'Endemic means …|and my plant shows it,|because …', 27)
put('setup.a3.3', b + head('Explain the word with your plant'))
b = page(40, 90, 720, 480) + ''.join(thin(x, 90, x, 570, INK, 3) for x in (140, 360, 580)) + ''.join(B(x, 136, t, 27) for x, t in ((90, 'Day'), (250, 'Soil 2 cm down'), (470, 'Weight'), (670, 'Watered?'))) + ''.join(thin(40, 156 + i * 59, 760, 156 + i * 59, INK, 3) + B(90, 197 + i * 59, str(i + 1), 28) for i in range(7))
put('setup.a4.2', head('Your table for the week') + b)
b = page(60, 90, 680, 480) + ''.join((rect(76, 106 + i * 57 - 2, 648, 52, '#fdeca8', 6) if t in ('Date', 'Place') else '') + B(96, 142 + i * 57, t + ':', 28, 'start') + thin(330, 146 + i * 57, 700, 146 + i * 57, '#8a93a5', 3) for i, t in enumerate(('Name', 'Scientific name', 'Date', 'Place', 'Collected by', 'Part used', 'Used for', 'How sure we are')))
put('setup.a5.2', head('The label, from close by') + b)
b = stem([(300, 90), (300, 540)], 18, '#7a8f4a') + ''.join(leaf(300, y, 90, r) for y in (150, 210) for r in (-25, 205)) + f'<rect x="100" y="330" width="400" height="230" fill="{WATER}" opacity=".45"/>' + circ(300, 430, 92, '#fffdf6') + qm(300, 462, 90) + thin(366, 496, 420, 550, INK, 16) + ruler(600, 556, 440, 10, -90, 54, False) + B(690, 200, 'ruler', 26) + B(160, 250, 'this part was|under water') + lead(170, 290, 190, 350) + B(480, 320, 'look closely here', 26) + lead(470, 330, 380, 390)
put('setup.p1.1', head('Where do the roots come out?') + b)
gr, X, Y = graph([14, 21, 28], 20, 4, 'day', 'tallest shoot (cm)', [])
put('setup.p1.4', head('Your graph, ready for three numbers') + gr)
b = rect(-10, 470, 820, 140, '#d9b27a', 0) + pot(180, 470, 170, 130) + sprig(180, 322, 170, 4, 56) + page(330, 190, 220, 220) + rect(330, 190, 220, 44, RED, 8) + ''.join(rect(346 + (i % 4) * 50, 252 + (i // 4) * 70, 42, 54, '#fff', 4) + B(367 + (i % 4) * 50, 288 + (i // 4) * 70, str(i + 1), 26) for i in range(7)) + rect(600, 330, 160, 140, '#4a86c8', 14) + path('M650,330 Q650,296 680,296 Q710,296 710,330', 'none', 8) + B(440, 450, '7 days', 27) + B(680, 525, 'everyone is away', 26) + B(180, 525, 'who will water?', 26)
put('setup.c1.0', head('Seven days alone') + b)
b = thin(400, 90, 400, 580, '#c9b98f', 4)
for x, c, t, q in ((200, '#4a3320', 'soaked', 'How could less|water come?'), (600, '#c49a68', 'dry', 'How could more|water come?')): b += pot(x, 430, 260, 180) + poly([(x - 128, 262), (x + 128, 262), (x + 120, 300), (x - 120, 300)], c) + hand(x, 294, 0, .8) + B(x + 100, 190, t, 30, 'middle', RED) + B(x, 490, q, 28)
put('setup.c1.3', head('Too wet or too dry? Change one thing') + b)
b = person(170, 260, 1.5, '#4a86c8', mood=-1) + el(170, 222, 11, 8, RED) + cup(290, 340, 60, 70, '#b9c2cc') + B(170, 120, 'day 1: a cold', 29) + person(630, 260, 1.5, '#4a86c8', mood=1) + B(630, 120, 'day 6: well', 29) + arr(340, 250, 490, 250) + qm(415, 220, 80) + B(400, 510, 'They drank kadha every day.|What else could have made them well?', 29) + B(300, 380, 'kadha', 25)
put('setup.c2.0', b)
b = cup(220, 330, 150, 170, '#eef4f8') + poly([(150, 190), (290, 190), (276, 326), (164, 326)], '#8a5a2c') + cup(580, 330, 150, 170, '#eef4f8') + poly([(510, 190), (650, 190), (636, 326), (524, 326)], '#d6edf8') + B(220, 372, 'kadha', 28) + B(580, 372, 'water', 28) + person(400, 250, 1, '#d9622b') + qm(400, 168, 50) + B(220, 412, 'one group', 26) + B(580, 412, 'the other group', 26) + B(400, 510, 'What would each person think about their drink?', 29)
put('setup.c2.3', head('What if the drinks look like this?') + b)
b = rect(-10, 300, 820, 310, '#d9b27a', 0) + ''.join(rect(x - 150, 340, 300, 180, 'none', 12, 'stroke-dasharray="14 10"') + rect(x - 150, 130, 300, 110, '#fffdf6', 12) + B(x, 178, t, 28) + arr(x, 250, x, 320) for x, t in ((210, 'protected by|a chemical'), (590, 'protected in|some other way')))
put('setup.g1.2', head('Make two heaps') + b + B(210, 440, 'pairs go here', 27) + B(590, 440, 'pairs go here', 27))
b = page(50, 110, 700, 430) + ''.join(thin(x, 110, x, 540, INK, 3) for x in (290, 530)) + B(170, 166, 'Player', 28) + B(410, 166, 'Right answers', 27) + B(640, 166, 'Good fixes', 27) + ''.join(thin(50, 190 + i * 88, 750, 190 + i * 88, INK, 3) for i in range(4))
put('setup.g2.2', head('The score sheet') + b + B(400, 582, '1 point for each', 26))

# ---- things needed
I = dict(
 potato=el(0, 0, 58, 42, '#c9a05e', -12) + dot(-20, -6, 4) + dot(16, 12, 4) + dot(24, -14, 4),
 knife=rect(-70, -34, 140, 76, '#e0b878', 10) + rect(-56, -8, 74, 20, GREY, 3) + rect(18, -10, 44, 24, '#5a3a22', 5),
 boxes=''.join(rect(-62 + (i % 2) * 66, -52 + (i // 2) * 54, 58, 46, '#dfe9f0', 6) + rect(-62 + (i % 2) * 66, -52 + (i // 2) * 54, 58, 12, '#9fc3dc', 4) for i in range(4)),
 tissue=''.join(rect(-60 + i * 32, -24, 26, 40, '#fff', 3) for i in range(4)),
 haldi=path('M-58,34 Q-20,-50 0,-44 Q24,-46 58,34Z', YEL), clovep=path('M-58,34 Q-20,-50 0,-44 Q24,-46 58,34Z', '#7a4a2c'), flour=path('M-58,34 Q-20,-50 0,-44 Q24,-46 58,34Z', '#ffffff'),
 ruler=ruler(-70, -18, 140, 6, 0, 36, False), marker=g(rect(-56, -11, 92, 22, INK, 6) + rect(36, -7, 20, 14, RED, 4), 0, 0, 1, -24), pencil=g(rect(-56, -10, 92, 20, YEL, 2) + poly([(36, -10), (62, 0), (36, 10)], '#f4dfba'), 0, 0, 1, -24),
 table=rect(-60, -46, 120, 92, '#fffdf6', 6) + ''.join(thin(-60, y, 60, y) for y in (-20, 2, 24)) + ''.join(thin(x, -46, x, 46) for x in (-24, 18)),
 lens=circ(-10, -12, 36, '#e6f4fb') + thin(18, 16, 48, 44, INK, 12),
 money=pot(0, 52, 70, 50, False) + path('M0,-16 Q30,-50 60,-20', 'none', 6, DARK) + path('M0,-16 Q-20,-60 -50,-40', 'none', 6, DARK) + heart(46, -26, .36, 40) + heart(-36, -46, .36, 200) + heart(0, -30, .5, -80),
 scissors=circ(-26, 30, 15, '#4a86c8') + circ(22, 30, 15, '#4a86c8') + thin(-18, 16, 24, -50, INK, 8) + thin(14, 16, -28, -50, INK, 8),
 glasses=''.join(g(glass(0, 44, 36, 84, .5), x, 0) for x in (-46, 0, 46)), glass2=''.join(g(glass(0, 44, 46, 88, .5), x, 0) for x in (-30, 30)),
 jug=rect(-34, -44, 68, 88, '#dff0fa', 8) + rect(-30, -14, 60, 54, WATER, 4) + path('M34,-26 Q64,-20 58,10 Q52,24 34,22', 'none', 8),
 labels=''.join(rect(-58 + i * 42, -18, 34, 36, '#fff', 3) + B(-41 + i * 42, 9, 'ABC'[i], 24) for i in range(3)),
 cups=''.join(g(cup(0, 40, 42, 74), x, 0) for x in (-48, 0, 48)), nail=g(rect(-44, -5, 90, 10, GREY, 2) + rect(-54, -15, 10, 30, GREY, 2), 0, 0, 1, -30),
 soil=path('M-64,36 Q-30,-44 0,-40 Q34,-44 64,36Z', SOIL), methi=''.join(el(-44 + (i % 6) * 18, -24 + (i // 6) * 13, 6, 4.5, '#c8963c', 30 * i) for i in range(30)),
 spoon=el(-34, 0, 24, 16, GREY) + thin(-10, 0, 62, -14, INK, 9), saucers=''.join(el(0, -24 + i * 24, 56, 14, '#f4f4f0') for i in range(3)),
 mint=''.join(g(sprig(0, 50, 84, 3, 24), x, 0, 1, r) for x, r in ((-20, -14), (0, 0), (20, 14))) + rect(-22, 26, 44, 12, RED, 4),
 lemongrass=''.join(path(f'M{x},50 Q{x},0 {x*2.4},-54', 'none', 9, '#9ec46a') + rect(x - 7, 22, 14, 32, '#f6efda', 5) for x in (-20, 0, 20)),
 potsoil=pot(0, 50, 110, 84) + f'<rect x="-50" y="-48" width="100" height="10" fill="{SOIL}"/>', note=rect(-46, -54, 92, 108, '#4a86c8', 8) + rect(-28, -36, 56, 34, '#fff', 4),
 plant=pot(0, 54, 80, 56) + g(sprig(0, -16, 50, 2, 30), 0, 0), bottle=rect(-26, -26, 52, 78, '#d6edf8', 10) + rect(-12, -48, 24, 24, '#d6edf8', 2) + rect(-15, -60, 30, 14, RED, 3), strip=path('M-60,20 Q-30,-40 0,0 Q30,40 60,-20', 'none', 24) + path('M-60,20 Q-30,-40 0,0 Q30,40 60,-20', 'none', 16, '#fffdf6'),
 mcup=rect(-40, -44, 80, 90, '#e6f2f8', 6) + ''.join(thin(-40, y, -18, y) for y in (-22, 0, 22)) + path('M40,-24 Q66,-16 60,8 Q54,20 40,18', 'none', 7), kulhad=path('M-44,-40 L44,-40 Q50,20 24,46 L-24,46 Q-50,20 -44,-40Z', '#c9733f'),
 sprig=sprig(0, 54, 96, 3, 38), news=rect(-58, -46, 116, 92, '#eceae2', 2) + rect(-46, -36, 92, 16, INK, 1) + ''.join(thin(-46, y, 46, y, '#8a8a80', 3) for y in (-6, 10, 26)), books=rect(-60, 14, 120, 28, RED, 4) + rect(-52, -14, 108, 28, DARK, 4) + rect(-58, -42, 112, 28, '#4a86c8', 4),
 paper=rect(-50, -56, 78, 104, '#fff', 3) + circ(40, 24, 26, '#e8a13a') + circ(40, 24, 12, CREAM), map=rect(-58, -52, 116, 104, '#fff', 3) + g('<path class="o" d="M-10,-40 L8,-38 L16,-16 L44,-14 L20,2 L2,44 L-14,8 L-38,0 L-22,-16Z" fill="#f6e3b0"/>', 0, 0), folded=poly([(-54, -46), (0, -34), (0, 52), (-54, 40)], '#fff') + poly([(0, -34), (54, -46), (54, 40), (0, 52)], '#f4efe2'),
 crayons=''.join(rect(-50 + i * 26, -36, 20, 76, c, 3) + poly([(-50 + i * 26, -36), (-40 + i * 26, -56), (-30 + i * 26, -36)], c) for i, c in enumerate((RED, YEL, DARK, '#4a86c8'))))
def things(k, L, cols=4):
    rows = math.ceil(len(L) / cols); w, h = 800 / cols, 590 / rows; s = min(1.3, h / 215, w / 175); b = rect(8, 8, 784, 584, '#f6ead0', 18)
    for i, (n, t) in enumerate(L):
        r = i // cols; m = min(cols, len(L) - r * cols); x = 400 + (i % cols - (m - 1) / 2) * w; y = 8 + r * h; b += g(I[n], x, y + h * (.37 if rows > 2 else .41), s) + B(x, y + h - 30 - (28 if '|' in t else 0), t, 23)
    put('flow.' + k, b)
if GEO: I['map'] = rect(-58, -60, 116, 120, '#fff', 3) + g(india(150).replace('stroke-width="3"', 'stroke-width="12"'), -82, -66, .2)
things('e1', [('potato', 'boiled potato'), ('knife', 'knife and board|(grown-up)'), ('boxes', '4 boxes'), ('tissue', '4 damp tissues'), ('haldi', 'haldi'), ('clovep', 'clove powder'), ('flour', 'rice flour'), ('ruler', 'ruler'), ('marker', 'marker'), ('pencil', 'pencil'), ('table', 'results table'), ('lens', 'hand lens|(optional)')])
things('e2', [('money', 'money plant'), ('scissors', 'scissors|(grown-up)'), ('glasses', '3 narrow glasses'), ('jug', 'tap water'), ('ruler', 'ruler'), ('labels', 'labels'), ('lens', 'hand lens|(optional)')])
things('e3', [('cups', '3 plastic cups'), ('nail', 'nail or skewer|(grown-up)'), ('soil', 'soil'), ('methi', '30 methi seeds'), ('spoon', 'tablespoon'), ('saucers', '3 saucers'), ('ruler', 'ruler')])
things('p1', [('mint', 'fresh mint'), ('lemongrass', 'lemongrass|(if you find it)'), ('glass2', '2 glasses of water'), ('potsoil', 'pot and soil'), ('ruler', 'ruler'), ('note', 'notebook'), ('lens', 'hand lens|(optional)')])
things('c1', [('plant', 'pot plant'), ('bottle', 'plastic bottle'), ('strip', 'cotton strip'), ('nail', 'nail or skewer|(grown-up)'), ('mcup', 'measuring cup'), ('kulhad', 'small clay pot')], 3)
things('a5', [('sprig', 'tulsi, curry leaf|or mint'), ('news', 'old newspaper'), ('books', 'heavy books'), ('paper', 'thick paper, tape'), ('ruler', 'ruler')], 3)
things('a3', [('map', 'outline map'), ('folded', 'folded paper'), ('crayons', 'colour pencils')], 3)
# ---- game cards drawn for g1: turmeric, garlic, onion (kept in media/cards as plant-variety-L4-g1b-0-NN.jpg)
def card(k, b): o['card.' + k] = wrap('<rect width="800" height="600" fill="#fff6e0"/>' + b)
RZ, RZD = '#c8893a', '#8f5a1e'
def knob(x, y, rx, ry, rot): return g(el(0, 0, rx, ry, RZ) + ''.join(path(f'M{d * rx:.0f},{-ry * (1 - d * d) ** .5:.0f} q10,{ry * (1 - d * d) ** .5:.0f} 0,{2 * ry * (1 - d * d) ** .5:.0f}', 'none', 3, RZD) for d in (-.6, -.25, .1, .45)), x, y, 1, rot)
card('04', path('M300,300 C290,200 250,120 170,70 C250,70 330,140 345,300Z M360,300 C360,190 400,100 470,40 C470,140 430,220 400,300Z', '#6fae45') + path('M325,300 C312,210 270,130 190,80 M378,300 C385,210 420,120 462,55', 'none', 4, '#3f7a2a') + rect(308, 270, 84, 70, '#a9c46a', 14)
    + knob(250, 420, 100, 34, 28) + knob(470, 430, 110, 34, -24) + knob(330, 500, 86, 30, 75) + knob(350, 390, 84, 70, 0) + ''.join(path(f'M{x},{y} q{d},30 {d * 2},54', 'none', 3, RZD) for x, y, d in ((270, 455, -8), (390, 455, 8), (440, 470, 4)))
    + el(640, 470, 74, 66, RZ) + el(640, 470, 60, 52, '#f79a12') + el(640, 470, 34, 28, '#ffb534') + B(640, 575, 'cut open', 28) + B(640, 300, 'grows|underground', 28) + thin(600, 346, 520, 404, INK, 3))
card('12', path('M330,230 C340,170 338,110 330,60 L376,56 C374,110 380,170 390,230Z', '#efe3cf') + ''.join(path(f'M{x},215 C{x + 3},160 {x},120 {x - 3},75', 'none', 3, '#b9a58a') for x in (348, 364))
    + path('M334,196 C330,262 160,290 150,410 C146,470 190,512 236,508 C270,532 320,532 360,526 C400,532 450,532 484,508 C530,512 574,470 570,410 C560,290 390,262 386,196Z', '#fdf7f4') + path('M346,230 C300,300 226,380 236,508 M354,236 C330,320 296,420 306,524 M366,236 C390,320 424,420 414,524 M374,230 C420,300 494,380 484,508', 'none', 4)
    + path('M312,270 C250,310 190,360 184,430 M344,300 C330,370 336,440 346,500 M408,270 C470,310 530,360 536,430', 'none', 3, '#c9a3c4')
    + el(360, 526, 62, 13, '#c9a878') + ''.join(path(f'M{330 + k * 12},532 q{(k - 2.5) * 5},18 {(k - 2.5) * 9},36', 'none', 3, '#8f7248') for k in range(6)) + g(path('M0,-80 C34,-40 46,20 34,62 C14,78 -14,78 -34,62 C-46,20 -34,-40 0,-80Z', '#fffaf0') + rect(-26, 62, 52, 10, '#d8bd90', 4), 660, 440) + B(660, 560, 'one clove', 28))
def onionbody(f, lines): return path('M360,150 C378,220 560,250 560,390 C560,500 460,540 360,540 C260,540 160,500 160,390 C160,250 342,220 360,150Z', f) + lines
card('16', onionbody('#b5476b', ''.join(path(f'M360,190 C{360 + d * .5:.0f},250 {360 + d},320 {360 + d},400 C{360 + d},470 {360 + d * .6:.0f},520 360,538', 'none', 4, '#7d2747') for d in (-150, -100, -50, 0, 50, 100, 150))) + path('M350,200 C342,150 336,110 318,64 C350,90 356,100 362,70 C368,110 380,96 402,76 C384,120 378,160 372,200Z', '#d9a24e') + path('M470,262 C540,290 566,350 556,420 C540,380 520,330 470,262Z', '#e0a95c')
    + el(360, 540, 46, 11, '#c9a878') + ''.join(path(f'M{326 + k * 11},546 q{(k - 3) * 4},18 {(k - 3) * 7},40', 'none', 3, '#8f7248') for k in range(7)) + B(660, 300, 'dry, papery|skin', 28) + thin(620, 342, 552, 372, INK, 3) + B(560, 585, 'roots', 28) + thin(516, 576, 400, 570, INK, 3))

for k, v in o.items(): open(f'{OUT}/{k}.svg', 'w').write(v)
print(len(o))

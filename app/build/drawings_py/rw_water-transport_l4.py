"""Pictures for sci.plants.water-transport.L4: python3 app/build/drawings_py/rw_water-transport_l4.py <out dir>"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, INK
from l45_h4 import rect, path, thin, dashed, sun, drop, sc
from l5_two_strands import big

P = {}
W, SAP, SOIL, DARK, LEAF, STEM, ROOT, SUG, KAL, WOOD, CUKE, STEEL, BL = ('#8fd0f2', '#cfeaf8', '#b98a5c', '#8a6038', '#6fb64f', '#5a9b43', '#f3e3c2', '#f6c744', '#f28c28', '#d9b98a', '#dff0bf', '#d5dae3', '#2f7fc4')
def put(k, *b): P[k] = wrap(''.join(b))
def L(x, y, s, size=25, a='middle', col=INK):
    return ''.join(big(x, y + i * (size + 5), t, size, col, a) for i, t in enumerate(s.split('|')))
def arr(x1, y1, x2, y2, col=BL, w=9):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; h = w * 2.2; bx, by = x2 - ux * h, y2 - uy * h
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2},{y2} {bx - uy * h * .7},{by + ux * h * .7} {bx + uy * h * .7},{by - ux * h * .7}" fill="{col}"/>'
def flat(x, y, w, h, f, op=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" opacity="{op}"/>'
def tip(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3)  # a line from a label to the thing
def Q(x, y, s=60): return big(x, y, '?', s, '#c0392b')
def glass(x, y, w=110, h=150, lvl=.75, salt=0, f=W):
    t = h * (1 - lvl); i = w * .09
    random.seed(int(x)); b = f'<path d="M{x + i * t / h},{y + t} L{x + w - i * t / h},{y + t} L{x + w - i},{y + h} L{x + i},{y + h}Z" fill="{f}"/>'
    b += ''.join(dot(random.uniform(x + 20, x + w - 20), random.uniform(y + t + 10, y + h - 10), 3.5, '#fff') for _ in range(salt))
    return b + path(f'M{x},{y} L{x + i},{y + h} L{x + w - i},{y + h} L{x + w},{y}', 'none')
def plant(x, y, s=1, droop=False, pot=True, col=LEAF, wet='#7a5230'):
    b = ''
    if droop:
        b += path('M0,0 C0,-80 -6,-120 -40,-128 C-72,-134 -88,-100 -90,-76', 'none') + path('M0,-50 C20,-80 44,-70 50,-34', 'none')
        for p, r in (((-94, -54), 95), ((-64, -104), 120), ((-30, -104), 75), ((54, -14), 85), ((30, -50), 60)): b += el(*p, 30, 13, '#a9b85a', r)
    else:
        b += path('M0,0 L0,-150', 'none')
        for p, r in (((-32, -66), 25), ((32, -80), -25), ((-32, -116), 30), ((32, -126), -30), ((0, -166), 90)): b += el(*p, 32, 14, col, r)
    if pot: b += f'<path class="o" d="M-62,0 L62,0 L48,92 L-48,92Z" fill="#d98a58"/>' + el(0, 0, 62, 11, wet)
    return sc(b, x, y, s)
def rice(x, y, s=1, droop=False, roots=True):
    b = ''
    if roots: b += ''.join(path(f'M0,0 Q{d / 3},30 {d},{70 - abs(d) / 3}', 'none', 4, '#f3e3c2') for d in (-44, -24, 0, 22, 42))
    for d in (-30, -12, 8, 28):
        b += path(f'M0,0 C{d / 3},-70 {d * 1.5},-120 {d * 1.5 + (1 if d > 0 else -1) * 66},-58', 'none', 9, '#a9b85a') if droop else path(f'M0,0 Q{d / 4},-90 {d * 1.7},-150', 'none', 9, STEM)
    return sc(b, x, y, s)
def sprig(x, y, s=1):
    b = path('M0,90 L0,-120', 'none', 7, STEM)
    for i in range(5):
        for k in (-1, 1): b += el(k * 27, -10 - i * 26, 27, 12, LEAF, -k * 28)
    return sc(b, x, y, s)
def bottle(x, y, n='', bag=False, spr=True, line=True, used=0):  # x is the middle, y is the base; 250 high
    b = f'<path d="M-44,0 L-44,-130 Q-44,-160 -17,-172 L-17,{-212 + used} L17,{-212 + used} L17,-172 Q44,-160 44,-130 L44,0Z" fill="{W}"/>' + flat(-17, -218 + used, 34, 7, '#f0d060')
    if spr: b += path('M0,-200 L0,-112', 'none', 7, STEM) + sc(sprig(0, 0), 0, -268, .95)
    b += path('M-17,-240 L-17,-172 Q-44,-160 -44,-130 L-44,0 L44,0 L44,-130 Q44,-160 17,-172 L17,-240', 'none')
    b += rect(18, -236, 14, 62, '#fff', 2) + (thin(15, -218, 34, -218, '#c0392b', 5) if line else '')
    if bag: b += path('M-12,-250 C-90,-290 -80,-420 -50,-430 L50,-430 C80,-420 90,-290 12,-250Z', '#dfeff8', None, None, 'opacity="0.55"') + path('M-12,-250 C-90,-290 -80,-420 -50,-430 L50,-430 C80,-420 90,-290 12,-250', 'none') + rect(-14, -256, 28, 10, KAL, 3)
    if n: b += rect(-20, -96, 40, 44, '#fff', 6) + big(0, -64, n, 30)
    return sc(b, x, y)
def fan(x, y, s=1): return sc(rect(-10, 60, 20, 90, STEEL, 4) + rect(-46, 146, 92, 16, STEEL, 6) + circ(0, 0, 66, '#eef2f7') + el(0, -32, 16, 30, '#7fa8c9') + el(28, 17, 16, 30, '#7fa8c9', 120) + el(-28, 17, 16, 30, '#7fa8c9', 240) + circ(0, 0, 10, INK), x, y, s)
def breeze(x, y): return ''.join(path(f'M{x},{y + i * 32} q16,-14 32,0 t32,0', 'none', 5, '#7fb2d6') for i in range(3))
def slice_(x, y, r=26): return circ(x, y, r, CUKE) + f'<circle cx="{x}" cy="{y}" r="{r - 1}" fill="none" stroke="#4f9140" stroke-width="5"/>' + ''.join(el(x + r * .42 * math.cos(a), y + r * .42 * math.sin(a), 4, 2.4, '#fffbe6', math.degrees(a)) for a in [k * math.pi / 3 for k in range(6)])
def plate(x, y, r=112, n=8, top=None):
    b = circ(x, y, r, '#eef1f6') + f'<circle cx="{x}" cy="{y}" r="{r - 13}" fill="#fff" stroke="#b7bfcc" stroke-width="2"/>'
    random.seed(4)
    for k in range(n):
        a = k * 2 * math.pi / n; cx, cy = x + r * .62 * math.cos(a), y + r * .62 * math.sin(a); b += slice_(cx, cy, r * .215)
        if top: b += ''.join(dot(cx + random.uniform(-15, 15), cy + random.uniform(-15, 15), 2.6, top) for _ in range(9))
    return b
def spoon(x, y, f='#fff', s=1, fill=1): return sc(path('M26,0 L110,-26', 'none', 9, '#9aa3b2') + el(0, 4, 30, 18, STEEL) + (el(0, 1, 23 * fill ** .5, 11 * fill ** .5, f) if fill else ''), x, y, s)
def katori(x, y, n='', lid=False, w=130):
    b = f'<path class="o" d="M{x - w / 2},{y} L{x + w / 2},{y} Q{x + w / 2 - 10},{y + 62} {x + w / 4},{y + 62} L{x - w / 4},{y + 62} Q{x - w / 2 + 10},{y + 62} {x - w / 2},{y}Z" fill="{STEEL}"/>'
    if lid: b += el(x, y - 2, w / 2 + 12, 12, '#eef1f6')
    return b + (rect(x - 20, y + 74, 40, 42, '#fff', 6) + big(x, y + 105, n, 30) if n else '')
def moong(x, y, root=0, r=0): return sc((path(f'M10,2 q{root * .5},-8 {root},4', 'none', 8, INK) + path(f'M10,2 q{root * .5},-8 {root},4', 'none', 5, '#fffdf2') if root else '') + el(0, 0, 15, 11, '#6f9a3a') + el(3, -3, 5, 2, '#fff'), x, y)
def ruler(x, y, mm=40, px=8):
    b = rect(x - 10, y, mm * px + 20, 46, '#f6d58a', 4)
    for i in range(mm + 1): b += thin(x + i * px, y, x + i * px, y + (20 if i % 10 == 0 else 14 if i % 5 == 0 else 9), INK, 2)
    return b + ''.join(big(x + i * px, y + 41, str(i), 23) for i in range(0, mm + 1, 10))
def soil(y, h=None, f=SOIL, n=90, seed=2):
    random.seed(seed); return flat(0, y, 800, h or 600 - y, f) + ''.join(dot(random.uniform(0, 800), random.uniform(y + 8, y + (h or 600 - y) - 6), random.uniform(2, 5), DARK) for _ in range(n)) + thin(0, y, 800, y, INK, 4)
def note(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 8)
def cell(x, y, w, h, full=True, nuc=True):
    b = rect(x, y, w, h, '#a9cf86', 14) + rect(x + 12, y + 12, w - 24, h - 24, '#f7fbef' if not full else SAP, 8)
    if not full: b += f'<path class="o" d="M{x + w * .25},{y + h * .24} Q{x + w * .5},{y + h * .3} {x + w * .75},{y + h * .22} Q{x + w * .7},{y + h * .5} {x + w * .77},{y + h * .76} Q{x + w * .5},{y + h * .7} {x + w * .24},{y + h * .78} Q{x + w * .31},{y + h * .5} {x + w * .25},{y + h * .24}Z" fill="{SAP}"/>'
    return b + (circ(x + w * .5, y + h * .5, min(w, h) * .09, '#c98bc0') if nuc else '')
def stoma(x, y, s=1, op=True):
    b = path('M0,-92 C40,-60 44,-30 44,0 C44,30 40,60 0,92 C-40,60 -44,30 -44,0 C-44,-30 -40,-60 0,-92Z', '#33443a') if op else ''
    for k in (-1, 1):
        if op: b += f'<path class="o" d="M0,-92 C{k * 74},-96 {k * 104},-40 {k * 104},0 C{k * 104},40 {k * 74},96 0,92 C{k * 40},60 {k * 44},30 {k * 44},0 C{k * 44},-30 {k * 40},-60 0,-92Z" fill="{LEAF}"/>' + path(f'M0,-92 C{k * 40},-60 {k * 44},-30 {k * 44},0 C{k * 44},30 {k * 40},60 0,92', 'none', 9, '#2f6b2a')
        else: b += f'<path class="o" d="M0,-96 C{k * 46},-96 {k * 54},-40 {k * 54},0 C{k * 54},40 {k * 46},96 0,96Z" fill="#b9d59a"/>' + thin(k * 4, -92, k * 4, 92, '#2f6b2a', 7)
    return sc(b, x, y, s)
def grain(x, y, r, film=True): return (circ(x, y, r + 11, '#9fd6f3').replace('class="o"', '') if film else '') + circ(x, y, r, '#c79a68')
def salt(x, y, r=11): return circ(x, y, r, '#fff')
def water3(x, y, r=7): return dot(x, y, r, BL)
def crowd(x, y, n=7, R=25): return ''.join(water3(x + R * math.cos(k * 2 * math.pi / n), y + R * math.sin(k * 2 * math.pi / n)) for k in range(n)) + salt(x, y)
def num(x, y, s, f='#fff'): return rect(x - 42, y - 27, 84, 42, f, 20) + big(x, y + 4, s, 27)

# ------------------------------------------------ opening
put('hook', rect(-10, 440, 820, 180, WOOD, 0), plant(330, 340, 1.5, True), glass(560, 300, 110, 140, .05), L(615, 480, 'empty glass|of sea water', 26), L(330, 530, 'The soil is soaking wet.', 28))
put('summary', soil(330, None, '#a17a4f'), flat(0, 300, 400, 34, W), flat(400, 300, 400, 34, '#9cc4c9'), rice(200, 350, 1.5), rice(600, 350, 1.5, True), ''.join(salt(x, y, 7) for x, y in ((470, 350), (520, 420), (560, 470), (680, 450), (720, 380), (640, 490), (490, 480), (745, 470))), dashed([(400, 0), (400, 600)]), L(200, 560, 'fresh water', 30), L(600, 560, 'sea water', 30))
# ------------------------------------------------ cards
put('expl.0', glass(70, 190, 180, 230, .75), circ(400, 320, 105, SOIL), ''.join(dot(400 + 88 * math.cos(a) * r, 320 + 88 * math.sin(a) * r, 7, DARK) for a, r in zip([i * 2.4 for i in range(26)], [(i / 26) ** .5 for i in range(26)])), ''.join(drop(x, y, .5) for x, y in ((360, 290), (430, 270), (400, 350), (450, 350), (350, 360))), glass(550, 190, 180, 230, .75, 40), L(160, 470, 'plain water', 28), L(400, 470, 'damp soil', 28), L(640, 470, 'salt water', 28), L(160, 515, 'held loosely', 26, col=BL), L(400, 515, 'held tightly', 26, col=BL), L(640, 515, 'held tightly', 26, col=BL), L(400, 90, 'All three have water in them.', 30))
g3 = [(190, 200, 90), (430, 170, 100), (290, 420, 105), (560, 400, 95)]
put('expl.0.0', flat(60, 50, 610, 490, '#e4f4fc'), ''.join(circ(x, y, r + 20, '#5fb0e0').replace('class="o"', '') for x, y, r in g3), ''.join(circ(x, y, r, '#c79a68') for x, y, r in g3), ''.join(L(x, y + 8, 'grain', 25) for x, y, r in g3), L(395, 318, 'loose', 25), tip(628, 318, 700, 250), L(722, 130, 'thin|coat of|water,|tight', 25))
random.seed(9); ws = [(random.uniform(60, 740), random.uniform(90, 500)) for _ in range(60)]; sl = [(170, 190), (400, 150), (620, 220), (260, 390), (500, 400), (680, 440)]
put('expl.0.1', flat(30, 60, 740, 460, '#e4f4fc'), ''.join(water3(x, y) for x, y in ws if all(math.hypot(x - a, y - b) > 62 for a, b in sl)), ''.join(crowd(x, y, 8, 30) for x, y in sl), salt(150, 560, 11), L(175, 569, 'a bit of salt', 26, 'start'), water3(450, 560, 9), L(470, 569, 'a tiny bit of water', 26, 'start'))
X = lambda v: 80 + v * 200
put('expl.1', L(400, 70, 'Pull numbers', 34), thin(X(0), 330, X(3.1), 330, INK, 6), ''.join(thin(X(v), 318, X(v), 342, INK, 4) + L(X(v), 375, str(v), 25) for v in (0, 1, 2, 3)), dot(X(0), 330, 13, BL), dot(X(.1), 330, 13, '#8a6038'), rect(X(1), 318, 100, 24, LEAF, 10), dot(X(2.5), 330, 13, '#1f4e7a'), tip(X(0), 310, X(0), 250), L(85, 210, 'plain|water, 0', 25), tip(X(.1), 346, X(.1) + 70, 430), L(X(.1) + 90, 460, 'wet soil, 0.1', 25), tip(X(1.25), 312, X(1.25), 250), L(X(1.25), 210, 'inside a leaf|cell, 1 to 1.5', 25), tip(X(2.5), 312, X(2.5), 250), L(X(2.5), 210, 'sea water,|2.5', 25), arr(560, 530, 760, 530, KAL), L(540, 520, 'Dry air is 94. For that, the line would have to|be more than 30 times as long as this one.', 23, 'end'))
put('expl.1.0', rect(60, 170, 300, 250, SOIL), rect(440, 170, 300, 250, ROOT), L(210, 240, 'wet soil', 30), L(590, 240, 'root cell', 30), num(210, 330, '0.1'), num(590, 330, '0.5'), arr(290, 375, 520, 375, BL, 14), L(400, 480, 'The water goes to the bigger number.', 30))
put('expl.2', cell(190, 110, 420, 380), ''.join(dot(x, y, 7, SUG) for x, y in ((260, 190), (330, 420), (500, 180), (530, 400), (270, 330), (450, 440), (540, 280), (360, 200))), f'<rect x="202" y="122" width="396" height="356" rx="8" fill="none" stroke="#c0392b" stroke-width="5"/>', tip(196, 200, 130, 200), L(75, 190, 'wall|(stiff)', 27), tip(600, 200, 650, 200), L(725, 190, 'membrane|(red, very|thin)', 26), tip(530, 400, 660, 430), L(728, 425, 'sugar and|minerals', 26), L(400, 380, 'sap', 32), tip(430, 300, 660, 320), L(728, 318, 'nucleus', 26), L(400, 550, 'One cell of a plant, cut open. Far too small to see.', 26))
put('expl.2.0', flat(0, 90, 800, 180, '#e4f4fc'), flat(0, 330, 800, 180, SAP), ''.join(rect(20 + k * 98, 270, 74, 60, '#e59a8c', 16) for k in range(8)), ''.join(water3(x, y, 9) for x, y in ((60, 130), (150, 200), (270, 140), (400, 200), (520, 130), (690, 190), (80, 480), (210, 400), (330, 470), (470, 390), (610, 480), (740, 400), (106, 300), (302, 300), (596, 300))), ''.join(circ(x, y, 19, SUG) for x, y in ((140, 440), (270, 380), (400, 450), (540, 440), (670, 380))), arr(375, 235, 375, 0 + 262, BL, 6), L(400, 60, 'outside the cell', 28), L(400, 555, 'inside the cell', 28), L(590, 245, 'membrane', 27), water3(60, 555, 9), L(78, 563, 'water', 25, 'start'), circ(600, 553, 15, SUG), L(625, 563, 'sugar', 25, 'start'))
put('expl.3', flat(20, 90, 370, 400, '#e4f4fc'), flat(410, 90, 370, 400, '#d3e6ea'), cell(95, 180, 220, 220), cell(485, 180, 220, 220, False), ''.join(salt(x, y, 7) for x, y in ((440, 120), (530, 130), (640, 115), (750, 150), (435, 260), (440, 420), (755, 330), (540, 460), (670, 450), (745, 455), (590, 140))), ''.join(arr(*a) for a in ((205, 110, 205, 205), (205, 470, 205, 375), (40, 290, 130, 290), (370, 290, 280, 290), (595, 240, 595, 160), (595, 340, 595, 425), (545, 290, 465, 290), (645, 290, 725, 290))), L(205, 60, 'in plain water', 29), L(595, 60, 'in strong salt water', 29), L(205, 530, 'Water goes in.|The cell is full.', 27), L(595, 530, 'Water goes out. The inside|comes away from the wall.', 26))
def slab(): return rect(140, 260, 520, 170, CUKE, 20) + ''.join(rect(150 + c * 64, 270 + r * 52, 58, 46, '#eef8d8', 8) for c in range(8) for r in range(3))
put('expl.3.0', flat(60, 425, 680, 20, W), slab(), ''.join(rect(160 + (i * 37) % 480, 232 - (i * 7) % 22, 15, 15, '#fff', 2) for i in range(24)), ''.join(arr(x, 345, x, 262) for x in (210, 335, 465, 590)), L(400, 170, 'salt', 30), L(400, 120 - 40, 'A slice of cucumber, seen from the side', 28), L(400, 500, 'Water comes up out of the cells', 28), L(400, 540, 'and runs down to make the puddle.', 28))
put('expl.4', plant(140, 420, 1.35), plant(560, 420, 1.35, True), circ(290, 190, 88, '#fff'), cell(235, 135, 110, 110, True, False), ''.join(arr(290 + 14 * a, 190 + 14 * b, 290 + 41 * a, 190 + 41 * b, BL, 5) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))), circ(700, 190, 92, '#fff'), cell(645, 135, 110, 110, False, False), dashed([(400, 30), (400, 580)]), L(200, 575, 'full cells press on their walls', 24), L(600, 575, 'soft cells can’t hold her up', 24), L(290, 75, 'full', 27), L(700, 75, 'soft', 27))
def hairs(x, y0, y1, l=46, step=7): return ''.join(thin(x, y, x + k * (l * (.6 + .4 * math.sin((y - y0) / (y1 - y0) * math.pi))), y + 8, '#fffdf2', 3) for y in range(y0, y1, step) for k in (-1, 1))
put('expl.5', flat(0, 0, 800, 600, '#9fb7a3'), hairs(330, 300, 470, 80), path('M330,110 C325,250 332,400 330,540', 'none', 30, INK), path('M330,110 C325,250 332,400 330,540', 'none', 22, '#fbf1d8'), sc(el(0, 0, 58, 40, '#6f9a3a'), 330, 100), tip(392, 100, 480, 100), L(490, 110, 'seed', 29, 'start'), tip(346, 220, 480, 220), L(490, 230, 'root', 29, 'start'), tip(412, 390, 480, 390), L(490, 385, 'root hairs, a white|fuzz behind the tip', 29, 'start'), tip(346, 535, 480, 535), L(490, 545, 'tip of the root', 29, 'start'))
gs = [(330, 90, 62), (500, 70, 55), (680, 110, 70), (360, 480, 72), (540, 500, 62), (710, 470, 66), (770, 290, 50)]
put('expl.5.0', flat(190, 0, 610, 600, '#e8d6bb'), ''.join(grain(*x) for x in gs), ''.join(rect(0 if c == 0 else 95, r * 150, 95, 150, ROOT, 10) for c in range(2) for r in range(4)), '<path class="o" d="M95,160 L190,160 L190,255 L610,255 Q650,280 610,305 L190,305 L190,440 L95,440Z" fill="#fdf6e2"/>', ''.join(drop(x, y, .7) for x, y in ((440, 200), (560, 205), (450, 370), (640, 380))), arr(440, 225, 440, 275, BL, 7), arr(560, 228, 560, 278, BL, 7), arr(450, 345, 450, 292, BL, 7), arr(400, 282, 130, 282, BL, 7), L(48, 85, 'root', 29), L(330, 343, 'one root hair', 27), L(330, 98, 'grain', 26), L(540, 508, 'grain', 26), L(620, 205 + 30, 'water', 25))
def rootcut(band=False):
    b = circ(330, 300, 250, ROOT); 
    for R, n in ((215, 22), (165, 17), (118, 12)): b += ''.join(circ(330 + R * math.cos(a), 300 + R * math.sin(a), 25, '#fdf6e2') for a in [k * 2 * math.pi / n for k in range(n)])
    b += f'<circle cx="330" cy="300" r="90" fill="#e9f3dc" stroke="{"#c0392b" if band else INK}" stroke-width="{12 if band else 3}"/>'
    return b + ''.join(circ(330 + 42 * math.cos(a), 300 + 42 * math.sin(a), 21, W) for a in [k * math.pi / 2 for k in range(4)])
put('expl.5.1', flat(0, 0, 800, 600, SOIL), '<path class="o" d="M540,285 L760,285 Q775,300 760,315 L540,315Z" fill="#fdf6e2"/>', rootcut(), arr(700, 300, 380, 300, BL, 10), num(700, 235, '0.1', '#e8d6bb'), num(600, 360, '0.5'), L(690, 190, 'wet soil', 27), L(650, 410, 'root hair', 27), rect(230, 300 - 34 + 130, 200, 44, '#fff', 20), L(330, 427, 'xylem tubes', 26), tip(330, 396, 330, 360), L(680, 530, 'a root,|cut across', 27))
put('expl.6', flat(0, 0, 800, 600, SOIL), rootcut(True), path('M590,150 C540,190 500,215 480,236 C460,250 440,255 424,262', 'none', 8, KAL), circ(418, 265, 9, KAL), arr(600, 330, 375, 318, BL, 9), rect(600, 60, 190, 100, '#fff'), L(695, 97, 'between the|cells: stopped', 25, col='#b85c10'), rect(600, 290, 190, 100, '#fff'), L(695, 327, 'through a|cell: gets in', 25, col=BL), rect(230, 520, 200, 50, '#fff'), L(330, 553, 'waxy band', 27, col='#c0392b'), tip(330, 520, 330, 398))
def fung():
    random.seed(5); b = ''
    for k in range(16):
        a = math.pi * (k + .5) / 16; x, y = 300, 300; pts = [(x, y)]
        for _ in range(6): a += random.uniform(-.25, .25); x += 52 * math.cos(a); y += 40 * math.sin(a); pts.append((x, y))
        b += f'<polyline points="{" ".join(f"{p:.0f},{q:.0f}" for p, q in pts)}" fill="none" stroke="#fffdf2" stroke-width="3"/>'
    return b
put('expl.7', soil(200), fung(), plant(300, 200, .9, False, False), ''.join(path(f'M300,200 Q{300 + d / 2},260 {300 + d},{330 - abs(d) / 4}', 'none', 12, INK) + path(f'M300,200 Q{300 + d / 2},260 {300 + d},{330 - abs(d) / 4}', 'none', 7, ROOT) for d in (-70, 0, 70)), arr(560, 410, 380, 320, BL, 10), arr(250, 350, 130, 440, SUG, 10), rect(570, 380, 220, 80, '#fff'), L(680, 412, 'water and|minerals in', 25), rect(20, 450, 180, 50, '#fff'), L(110, 484, 'sugar out', 26), rect(560, 240, 220, 80, '#fff'), L(670, 272, 'threads of|the fungus', 25), tip(560, 290, 470, 340), tip(330, 290, 450, 120), L(460, 110, 'root', 27, 'start'))
def hairin(x, out):
    b = flat(x, 90, 380, 400, '#a9835a' if out else SOIL) + rect(x + 10, 90, 90, 400, ROOT, 0) + f'<path class="o" d="M{x + 100},250 L{x + 260},250 Q{x + 285},280 {x + 260},310 L{x + 100},310Z" fill="#fdf6e2"/>'
    b += ''.join(grain(x + a, c, r) for a, c, r in ((180, 160, 34), (300, 150, 30), (170, 420, 36), (300, 430, 32)))
    if out: b += ''.join(salt(x + a, c, 8) for a, c in ((140, 215), (230, 200), (330, 220), (335, 290), (345, 360), (240, 365), (130, 360), (250, 110), (235, 460), (350, 120)))
    return b + (arr(x + 200, 280, x + 335, 280, BL, 11) if out else arr(x + 335, 280, x + 200, 280, BL, 11)) + num(x + 55, 200, '0.5') + num(x + 250, 345, '2.5' if out else '0.1')
put('expl.8', hairin(10, False), hairin(410, True), L(200, 60, 'soil with fresh water', 28), L(600, 60, 'soil with sea water', 28), L(200, 535, 'Water goes into|the root.', 27), L(600, 535, 'Water goes out|of the root.', 27))
def cup4(y=300): 
    b = ''
    for i, n in enumerate('ABCD'):
        x = 110 + i * 193; b += circ(x, y, 84, STEEL) + rect(x - 52, y - 46, 104, 92, '#bfe0f2', 6) + ''.join(el(x - 40 + k % 5 * 20, y - 18 + k // 5 * 36, 8, 6, '#6f9a3a') for k in range(10)) + L(x, y - 105, n, 32)
    return b
put('expl.8.0', cup4(260), L(110, 430, 'no salt', 27), ''.join(spoon(x, 400, '#fff', .8, f) + L(x + 10, 455, s, 26) for x, f, s in ((290, .3, 'a little'), (483, .6, 'more'), (676, 1, 'most'))), L(400, 80, 'The same seeds, cloth, water and place.', 29), L(400, 550, 'Only the salt is different.', 29))
def field(x, t, k):
    b = flat(x, 100, 250, 200, '#dff0f8') + flat(x, 300, 250, 170, SOIL)
    b += rect(x, 100, 250, 370, 'none', 4) + L(x + 125, 515, t, 24)
    if k == 1: b += flat(x + 3, 286, 244, 16, W) + sc(rice(0, 0, .6, False, False), x + 70, 290) + sc(rice(0, 0, .6, False, False), x + 180, 290) + ''.join(salt(x + a, c, 5) for a, c in ((40, 293), (125, 293), (215, 293)))
    if k == 2: b += sun(x + 200, 150, 24) + ''.join(arr(x + a, 285, x + a, 200, BL, 7) for a in (50, 110, 165)) + ''.join(salt(x + a, c, 5) for a, c in ((40, 320), (90, 340), (150, 325), (210, 335)))
    if k == 3: b += sun(x + 200, 150, 24) + rect(x + 2, 292, 246, 18, '#fff', 6) + ''.join(salt(x + a, c, 5) for a, c in ((30, 340), (70, 330), (110, 350), (150, 332), (190, 345), (225, 330), (60, 380), (130, 385), (200, 390))) + sc(rice(0, 0, .5, True, False), x + 90, 295)
    return b
put('expl.9', field(15, '1. Watered, with a|little salt in it', 1), field(275, '2. Water goes up.|Salt stays.', 2), field(535, '3. After many years:|a white crust', 3), L(400, 65, 'White dots are salt.', 27))
def skin(cx, cy, R, holes, s):
    b = f'<defs><clipPath id="c{cx}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs><g clip-path="url(#c{cx})">' + flat(cx - R, cy - R, 2 * R, 2 * R, '#c9e6ae')
    for r in range(8):
        for c in range(8): b += path(f'M{cx - R + c * 62},{cy - R + r * 54} q14,-14 30,0 t32,0 q12,24 0,54', 'none', 3, '#8fbf6b')
    return b + ''.join(stoma(cx + a, cy + d, s) for a, d in holes) + f'</g><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="6"/>'
def leafback(x, y, s=1): return sc('<path class="o" d="M0,170 C-120,80 -110,-90 0,-180 C110,-90 120,80 0,170Z" fill="#a8d488"/>' + thin(0, 220, 0, -170, STEM, 6) + ''.join(thin(0, 90 - k * 55, j * (70 - k * 4), 50 - k * 55, STEM, 3) for k in range(4) for j in (-1, 1)), x, y, s)
put('expl.10', leafback(160, 290, 1.1), rect(190, 300, 12, 12, 'none', 1), thin(202, 300, 400, 130, INK, 3), thin(202, 312, 400, 460, INK, 3), skin(530, 295, 210, [(-90, -90), (80, -60), (-30, 70), (120, 100), (-140, 60), (20, -165)], .42), L(160, 560, 'the underside of a leaf', 26), L(530, 560, 'a tiny piece, much bigger', 26), L(530, 50, 'The dark gaps are stomata.', 27))
put('expl.10.0', rect(60, 120, 680, 46, '#e4f0c8'), flat(62, 110, 676, 10, '#f6d98a'), rect(60, 166, 680, 90, '#dff0cf', 0), ''.join(rect(66 + k * 48, 170, 42, 82, LEAF, 12) for k in range(14)), rect(60, 256, 680, 100, '#eaf6fb', 0), ''.join(circ(x, y, 22, LEAF) for x, y in ((100, 290), (160, 320), (230, 285), (290, 322), (520, 290), (580, 322), (650, 286), (710, 320))), rect(60, 356, 290, 46, '#e4f0c8'), rect(450, 356, 290, 46, '#e4f0c8'), el(362, 379, 20, 30, '#4f9140'), el(438, 379, 20, 30, '#4f9140'), arr(385, 520, 385, 300, '#c0392b', 9), arr(415, 300, 415, 520, BL, 9), L(365, 490, 'carbon dioxide in', 27, 'end', '#c0392b'), L(440, 490, 'water vapour out', 27, 'start', BL), L(400, 75, 'top of the leaf, with a coat of wax', 27), tip(458, 385, 560, 430), L(570, 440, 'guard cell', 25, 'start'), L(400, 570, 'underside of the leaf', 27))
put('expl.10.1', ''.join(drop(130 + k % 10 * 60, 90 + k // 10 * 42, .72, BL if k > 97 else '#d5ecf8') for k in range(100)), L(400, 535, 'the 2 dark drops stay in the plant,|and the rest go out into the air', 27))
def tallplant(): return path('M330,470 L330,120', 'none', 30, INK) + path('M330,470 L330,120', 'none', 23, '#a8d488') + ''.join(path(f'M330,470 Q{330 + d / 2},500 {330 + d},{560 - abs(d) / 5}', 'none', 15, INK) + path(f'M330,470 Q{330 + d / 2},500 {330 + d},{560 - abs(d) / 5}', 'none', 10, ROOT) for d in (-120, -60, 60, 120)) + el(225, 150, 100, 36, LEAF, 14) + el(435, 150, 100, 36, LEAF, -14) + el(240, 265, 90, 32, LEAF, 14) + el(420, 265, 90, 32, LEAF, -14) + el(330, 90, 30, 62, LEAF)
put('expl.11', flat(0, 0, 800, 440, '#eaf6fb'), soil(440), tallplant(), path('M220,548 Q280,520 330,470 L330,160 Q380,150 470,140', 'none', 7, BL), arr(470, 140, 560, 70, BL, 7), num(130, 545, '0.1', '#e8d6bb'), L(130, 510, 'wet soil', 26), num(545, 520, '0.5'), L(610, 528, 'root', 26, 'start'), tip(440, 545, 502, 520), num(480, 360, '1'), L(535, 368, 'stem', 26, 'start'), tip(346, 360, 438, 360), num(620, 230, '1.5'), L(672, 238, 'leaf', 26, 'start'), tip(510, 150, 590, 205), num(640, 60, '94', '#ffe3c2'), L(695, 68, 'dry air', 26, 'start'), L(95, 50, 'blue: the path|of the water', 24))
V = [('wet soil', .1, SOIL), ('root', .5, ROOT), ('stem', 1, '#a8d488'), ('leaf', 1.5, LEAF), ('dry air', 94, '#ffcf8f')]
put('expl.11.0', ''.join(L(150, 138 + i * 85, n, 27, 'end') + f'<rect x="165" y="{108 + i * 85}" width="{max(v * 5.6, .8):.1f}" height="44" fill="{INK if v < 2 else f}"/>' + L(165 + v * 5.6 + 14 if v < 50 else 640, 138 + i * 85, str(v), 27, 'start' if v < 50 else 'middle') for i, (n, v, f) in enumerate(V)), L(400, 570, 'drawn to scale', 26), L(400, 60, 'Pull numbers on a dry afternoon', 30))
def tubew(x, bub=False):
    b = rect(x, 50, 90, 500, '#eaf6fb', 4) + ''.join(thin(x + 45, 70 + k * 30, x + 45, 100 + k * 30, '#7fb2d6', 4) for k in range(15)) + ''.join(water3(x + 45 + d, 70 + k * 30, 9) for k in range(16) for d in (-28, 0, 28))
    return b + (el(x + 45, 300, 41, 90, '#fff') if bub else '')
put('expl.12', tubew(90), tubew(400, True), tubew(520), flat(486, 130, 40, 40, '#eaf6fb'), flat(486, 430, 40, 40, '#eaf6fb'), arr(450, 455, 560, 455, BL, 8), arr(560, 150, 450, 150, BL, 8), arr(135, 38, 135, 4, BL, 7), tip(184, 300, 210, 300), L(290, 260, 'bits of|water hold|on to each|other', 26), L(445, 308, 'air', 27), L(705, 260, 'water goes|around the|bubble', 26))
put('expl.13', circ(210, 290, 170, '#c9e6ae'), stoma(210, 290, 1.3), circ(590, 290, 170, '#c9e6ae'), stoma(590, 290, 1.3, False), L(210, 510, 'Guard cells full of water:|the hole is open.', 27), L(590, 510, 'Guard cells gone soft:|the hole is shut.', 27), L(210, 300, 'hole', 27, col='#fff'), L(400, 70, 'One stoma, seen from below', 30), tip(95, 290, 60, 130), L(85, 115, 'guard cell', 25))
put('expl.13.0', sun(400, 60, 30), circ(210, 300, 170, '#c9e6ae'), stoma(210, 300, 1.3, False), circ(590, 300, 170, '#c9e6ae'), stoma(590, 300, 1.3), ''.join(arr(210 + k * 155, 300 + d, 210 + k * 85, 300 + d * .7, KAL, 8) for k in (-1, 1) for d in (-50, 50)), ''.join(dot(590 + k * 95, 300 + d, 8, KAL) for k in (-1, 1) for d in (-50, 0, 50)), ''.join(arr(590 + k * 168, 300 + d, 590 + k * 118, 300 + d * .8, BL, 8) for k in (-1, 1) for d in (-35, 35)), L(210, 515, '1. Potassium goes in|(orange)', 27), L(590, 515, '2. Water follows (blue),|and the cells bend', 27))
def mroot(): return rect(0, 200, 250, 260, '#a9744a', 0) + ''.join(rect(262 + c * 78, 205 + r * 62, 72, 56, ROOT, 10) for c in range(2) for r in range(4))
put('expl.14', flat(0, 90, 800, 440, '#a9d3df'), rect(-10, 190, 430, 270, '#d9b98a', 0), ''.join(rect(c * 92 + 158, 200 + r * 64, 84, 58, ROOT, 10) for c in range(2) for r in range(4)), rect(40, 190, 90, 270, W, 0), L(85, 320, 'xylem', 26), f'<rect x="346" y="190" width="14" height="270" fill="#c0392b"/>'.replace('346', '350'), ''.join(salt(x, y, 10) for x, y in ((440, 150), (470, 230), (455, 300), (450, 380), (480, 450), (560, 180), (590, 270), (570, 360), (600, 440), (690, 210), (700, 320), (680, 480), (740, 400), (600, 500), (720, 150))), ''.join(arr(560, y, 110, y, BL, 8) for y in (262, 390)), num(250, 325, '4'), num(690, 265, '2.5'), L(400, 60, 'White dots are salt. Blue arrows are water.', 27), L(210, 575, 'mangrove root, cut open', 26), tip(357, 460, 357, 500), L(300, 522, 'waxy layer (red)', 25), L(620, 570, 'sea water', 27))
put('expl.15', rect(20, 100, 370, 360, '#dff0f8', 6), flat(23, 330, 364, 127, '#a17a4f'), flat(23, 312, 364, 26, W), ''.join(sc(rice(0, 0, .8, False, False), x, 320) for x in (80, 160, 240, 320)), ''.join(thin(x, 120 + (x * 7) % 40, x - 8, 145 + (x * 7) % 40, BL, 4) for x in range(50, 380, 30)), rect(410, 100, 370, 360, '#dff0f8', 6), flat(413, 250, 364, 207, '#9cc4c9'), flat(413, 420, 364, 37, '#a17a4f'), ''.join(salt(x, y, 5) for x, y in ((450, 290), (520, 390), (600, 280), (690, 380), (750, 300), (470, 350))), ''.join(sc(path('M-34,8 Q-20,-24 14,-14 Q34,-6 40,8 Q20,2 0,8 Q-14,14 -34,8Z', '#f2a98a') + path('M38,4 q24,-10 30,-30', 'none', 3) + ''.join(thin(a, 6, a - 5, 20, INK, 3) for a in (-10, 2, 14)) + dot(30, -2, 3), x, y) for x, y in ((500, 330), (640, 345), (580, 395))), L(205, 505, 'June to October: rain washes|the salt out, and rice grows', 25), L(595, 505, 'November to April: the sea|comes in, and prawns grow', 25), L(400, 60, 'The same Pokkali field', 30))
def trunk(ring=False):
    b = rect(250, 40, 300, 500, '#8a6038', 4) + rect(270, 40, 260, 500, SUG, 0) + rect(295, 40, 210, 500, '#ead3a4', 0) + ''.join(rect(x, 40, 22, 500, W, 0) for x in (325, 389, 453))
    return b
put('expl.16', trunk(), ''.join(arr(x + 11, 480, x + 11, 100, BL, 7) for x in (325, 389, 453)), arr(282, 120, 282, 460, '#9a6a00', 7), arr(518, 460, 518, 120, '#9a6a00', 7), tip(282, 200, 220, 200), L(210, 180, 'phloem,|sugary sap,|goes down|or up', 27, 'end'), tip(464, 300, 585, 300), L(595, 270, 'xylem in|the wood,|water goes|up', 27, 'start'), tip(258, 480, 210, 500), L(200, 510, 'bark', 27, 'end'), L(400, 582, 'A trunk, cut open from top to bottom', 27))
put('expl.16.0', trunk(), flat(240, 262, 56, 66, '#fff6e0'), flat(504, 262, 56, 66, '#fff6e0'), thin(296, 260, 296, 330, INK, 4), thin(504, 260, 504, 330, INK, 4), ''.join(arr(x + 11, 480, x + 11, 100, BL, 7) for x in (325, 389, 453)), el(268, 238, 34, 30, SUG), el(532, 238, 34, 30, SUG), arr(282, 90, 282, 195, '#9a6a00', 7), arr(518, 90, 518, 195, '#9a6a00', 7), L(400, 28, 'to the leaves', 25), tip(564, 235, 600, 200), L(605, 170, 'sugar stops|here, and the|bark swells', 27, 'start'), L(225, 285, 'the ring|cut off', 27, 'end'), L(400, 582, 'to the roots', 25), L(605, 400, 'water still|goes up', 27, 'start', BL))
put('expl.17', rect(150, 50, 110, 500, W, 4), rect(330, 50, 110, 500, '#fbe3a0', 4), L(205, 580, 'xylem', 27), L(385, 580, 'phloem', 27), rect(520, 60, 240, 110, LEAF), L(640, 125, 'leaf', 31), rect(520, 430, 240, 110, ROOT), L(640, 495, 'root', 31), arr(520, 100, 400, 100, '#9a6a00', 10), arr(240, 150, 375, 150, BL, 10), arr(385, 200, 385, 410, '#9a6a00', 14), arr(400, 470, 520, 470, '#9a6a00', 10), arr(375, 520, 240, 520, BL, 10), arr(205, 420, 205, 230, BL, 10), L(480, 215, '1. Sugar is loaded.', 25, 'start'), L(480, 255, '2. Water follows it in.', 25, 'start'), L(480, 295, '3. Pressure pushes the', 25, 'start'), L(480, 325, '    sap along.', 25, 'start'), L(480, 365, '4. Sugar is taken out,', 25, 'start'), L(480, 395, '    and water leaves.', 25, 'start'))
# ------------------------------------------------ flashcards, story, others
put('term.0', glass(130, 150, 190, 270, .8), glass(480, 150, 190, 270, .8, 45), L(225, 480, 'plain water', 29), L(575, 480, 'sea water', 29), num(225, 540, '0'), num(575, 540, '2.5'), L(400, 80, 'How tightly is the water held?', 31))
put('term.7', sc('<path class="o" d="M-300,0 C-180,-110 160,-120 300,0 C160,90 -180,90 -300,0Z" fill="#6fb64f"/>' + thin(-380, 0, 290, 0, STEM, 8), 420, 220), ''.join(arr(x, 300, x + 20, 430, BL, 9) for x in (260, 360, 460, 560)), L(420, 500, 'water vapour, a gas you can’t see,|leaves from the underside', 29))
put('term.8', leafback(150, 290, 1), rect(176, 300, 12, 12, 'none', 1), thin(188, 300, 390, 130, INK, 3), thin(188, 312, 390, 460, INK, 3), skin(530, 295, 210, [(0, 0)], 1.25), L(530, 303, 'stoma', 27, col='#fff'), L(150, 560, 'a leaf from below', 26), L(530, 560, 'one stoma, hundreds of times bigger', 25))
def heap(x, y, s): return f'<path class="o" d="M{x - 60 * s},{y} Q{x},{y - 90 * s} {x + 60 * s},{y}Z" fill="#fff"/>'
put('term.12', *(glass(90 + i * 240, 120, 140, 220, .85, n) for i, n in enumerate((0, 8, 45))), heap(400, 430, .45), heap(640, 430, .9), L(160, 420, 'no salt', 26), L(160, 490, 'rain water', 28), L(400, 490, 'a little salty', 28), L(640, 490, 'sea water', 28), L(400, 530, '5 grams', 26), L(640, 530, '35 grams', 26), L(160, 530, '0 grams', 26), L(400, 70, 'Salt in one litre of water', 31))
put('story.3', rect(-10, 430, 820, 180, '#c98a5c', 0), *(path(f'M{x + d},300 C{x + d * 1.5},200 {x + d * 2 - 60},210 {x - 130 + d},330', 'none', 9, '#a9b85a') for x in (230,) for d in (-20, 0, 20)), *(path(f'M{580 + d},320 Q{580 + d},200 {580 + d * 2.6},120', 'none', 9, STEM) for d in (-22, 0, 22)), glass(160, 270, 140, 180, .8, 20, '#b9c9b0'), glass(510, 270, 140, 180, .8), L(230, 510, 'pond water', 30), L(580, 510, 'rain water', 30))
def mang(x, y, s=1): return sc(''.join(path(f'M0,-70 Q{d * .7},-60 {d},40', 'none', 11, INK) + path(f'M0,-70 Q{d * .7},-60 {d},40', 'none', 6, '#9a6a44') for d in (-80, -48, -20, 20, 48, 80)) + path('M0,-60 L0,-150', 'none', 20, INK) + path('M0,-60 L0,-150', 'none', 14, '#9a6a44') + circ(-50, -170, 46, '#4f9a4a') + circ(50, -170, 46, '#4f9a4a') + circ(0, -210, 56, '#5fae55'), x, y, s)
put('story.4', flat(0, 0, 800, 330, '#dff0f8'), flat(0, 330, 800, 270, '#7fa9a8'), mang(130, 330, 1.1), mang(330, 320, 1.0), mang(700, 320, 1.1), path('M420,600 L800,430 L800,480 L520,600Z', '#a9744a'), ''.join(thin(480 + k * 60, 575 - k * 27, 480 + k * 60, 510 - k * 27, INK, 6) for k in range(6)), thin(470, 520, 800, 370, INK, 6), sc(rect(-22, -70, 44, 74, '#2f5fa8', 10) + circ(0, -96, 26, '#a5683f') + '<path class="o" d="M-27,-98 Q-28,-128 0,-126 Q28,-128 27,-98 Q10,-112 -27,-98Z" fill="#1d1a1a"/>' + path('M22,-100 q18,30 8,60', 'none', 9, '#1d1a1a'), 600, 500, 1.15), path('M60,480 q20,-12 40,0 t40,0 M220,540 q20,-12 40,0 t40,0 M260,420 q20,-12 40,0 t40,0', 'none', 4, '#dff0f8'))
put('roots.0', flat(0, 0, 800, 300, '#eaf6fb'), soil(330), flat(0, 290, 800, 42, '#9cc4c9'), rice(150, 340, 1.3, True), f'<circle cx="530" cy="300" r="225" fill="#c9a77c" stroke="{INK}" stroke-width="6"/>', '<path class="o" d="M316,265 L520,265 Q550,300 520,335 L316,335Z" fill="#fdf6e2"/>', *(crowd(x, y, 8, 27) for x, y in ((450, 170), (580, 150), (640, 260), (600, 380), (470, 430), (680, 340))), L(415, 309, 'root hair', 27), thin(185, 400, 320, 350, INK, 3), L(530, 565, 'blue: water held by the salt', 26), L(150, 560, 'rice seedling', 26))
def cori(x, y, s=1, limp=False):
    b = ''
    for d in (-30, -10, 12, 32):
        if limp: b += path(f'M0,0 C{d},-60 {d + 60},-70 {110 + d},{-10 + d / 2}', 'none', 6, '#8fae4f') + ''.join(circ(110 + d + a, -10 + d / 2 + c, 11, '#a9b85a') for a, c in ((0, 0), (14, 10), (-6, 14)))
        else: b += path(f'M0,0 Q{d / 2},-60 {d * 1.5},-120', 'none', 6, STEM) + ''.join(circ(d * 1.5 + a, -122 + c, 12, LEAF) for a, c in ((0, -6), (-13, 5), (13, 5)))
    return sc(b, x, y, s)
put('spot.4', rect(-10, 400, 820, 210, WOOD, 0), cori(130, 400, 1.5, True), cori(570, 290, 1.5), f'<path class="o" d="M480,250 L660,250 L640,420 L500,420Z" fill="{STEEL}"/>', L(220, 500, 'out of water', 29), L(570, 500, 'in a bucket of water', 29))
# ------------------------------------------------ things you need
def kit(k, things):
    n = len(things); c = 3 if n > 4 else 2; r = math.ceil(n / c); w, h = 780 / c, 580 / r; b = ''
    for i, (art, lab) in enumerate(things):
        x, y = 10 + i % c * w, 10 + i // c * h; m = lab.count('|')
        b += rect(x + 5, y + 5, w - 10, h - 10, '#fff', 14) + sc(art, x + w / 2, y + (h - 30 - 28 * m) / 2) + L(x + w / 2, y + h - 24 - 28 * m, lab, 23)
    put(k, b)
cup = lambda f='#f7f3ea': f'<path class="o" d="M-38,-40 L38,-40 L28,44 L-28,44Z" fill="{f}"/>'
tum = glass(-36, -50, 72, 96, .7)
seeds = lambda n: ''.join(el(-54 + k % 10 * 12, -20 + k // 10 * 13, 5, 4, '#6f9a3a') for k in range(n))
tspoon = spoon(-36, 10, '#fff', 1, 0)
rul = sc(ruler(0, 0, 20, 8), -80, -22)
pencil = sc(rect(-70, -7, 120, 14, '#f6c744', 2) + poly([(50, -7), (74, 0), (50, 7)], '#f3e3c2'), 0, 0)
tape = circ(0, 0, 40, '#e9dca8') + circ(0, 0, 22, '#fff')
lens = circ(-14, -12, 34, '#dfeff8') + path('M12,14 L48,50', 'none', 12)
scis = path('M-46,-30 L36,22 M-46,30 L36,-22', 'none', 9, '#9aa3b2') + circ(50, 30, 16, '#e8593b') + circ(50, -30, 16, '#e8593b')
saltbox = heap(0, 40, 1)
cuke = el(0, 0, 86, 24, '#5a9b43') + el(-70, 0, 8, 20, CUKE)
kit('flow.a1', [(cuke, 'a cucumber'), (''.join(el((k - 1) * 46, (k - 1) * 14, 44, 16, '#eef1f6') for k in range(3)), '3 plates'), (''.join(sc(cup(), (k - 1) * 66, 0, .75) for k in range(3)), '3 small cups'), (spoon(-50, 0, '#fff', .8) , 'half a teaspoon|of salt'), (spoon(-50, 0, '#fff', .8), 'half a teaspoon|of sugar'), (circ(-38, 0, 38, '#fff') + thin(-38, 0, -38, -24, INK, 5) + thin(-38, 0, -20, 8, INK, 5) + rect(20, -40, 62, 80, '#cfe0f5', 4), 'a clock and|a notebook')])
strip = lambda c: rect(-14, -60, 28, 120, c, 3)
kit('flow.a2', [(sc(strip('#33405f'), -26, 0, .8) + sc(strip('#33405f'), 26, 0, .8), '2 strips of|dark cloth'), (sc(tum, -46, 0) + sc(tum, 46, 0), '2 tall glasses'), (spoon(-50, -24, '#fff', .8) + spoon(-50, 24, '#fff', .8), '2 teaspoons of salt'), (tum, '200 ml of|plain water'), (sc(pencil, 0, -18) + sc(pencil, 0, 18), '2 pencils'), (sc(tape, -45, 0, .8) + sc(lens, 50, 0, .8), 'tape, and a|magnifying glass')])
kit('flow.a3', [(rect(-50, -56, 78, 104, '#fff', 2) + rect(-28, -44, 78, 104, '#fff', 2), 'sheets of paper'), (scis, 'scissors'), (tape, 'sticky tape'), (rul, 'a ruler'), (pencil, 'a pencil'), (''.join(rect(-90 + k % 3 * 62, -36 + k // 3 * 40, 54, 30, '#fdf3c4', 3) for k in range(6)), '6 small labels')])
kit('flow.c1', [(sc(cup(), -46, 0) + sc(cup(), 46, 0), '2 cups with 4 small|holes below'), (el(-46, 0, 48, 14, '#eef1f6') + el(46, 14, 48, 14, '#eef1f6'), '2 saucers'), (heap(0, 40, 1.2).replace('#fff', '#8a6038'), '300 grams of|dry soil'), (spoon(-50, 0, '#fff', .8), 'half a teaspoon|of salt'), (glass(-40, -56, 80, 104, .8) + path('M40,-30 q34,20 0,48', 'none'), '700 ml of water'), (''.join(el(-42 + k % 8 * 12, -6 + k // 8 * 14, 5, 4, '#d9a441') for k in range(16)), '16 methi seeds')])
kit('flow.e1', [(seeds(40), '40 whole moong|seeds, soaked'), (''.join(sc(katori(0, 0, '', True, 90), -46 + k % 2 * 92, -62 + k // 2 * 58, .8) for k in range(4)), '4 katoris and|4 plates as lids'), (''.join(rect(-60 + k * 14, -40 + k * 10, 76, 50, '#fff', 3) for k in range(4)), '4 paper towels'), (''.join(sc(tum, -78 + k * 52, 0, .66) for k in range(4)), '4 tumblers'), (sc(saltbox, -50, 0, .8) + spoon(14, -24, '#fff', .55, 0) + spoon(14, 24, '#fff', .8, 0), 'salt, a teaspoon|and a tablespoon'), (sc(rul, 0, -10, .9) + sc(pencil, -30, 46, .8) + rect(40, 32, 40, 28, '#fdf3c4', 3), 'a ruler, labels and|a pencil')])
bt = sc(bottle(0, 0, '', False, False, False), 0, 54, .45)
kit('flow.e2', [(''.join(sc(bt, (k - 1) * 52, 0) for k in range(3)), '3 bottles, all|the same'), (''.join(sc(sprig(0, 0), (k - 1) * 66, 8, .45) for k in range(3)), '3 sprigs of mint,|tulsi or coriander'), (spoon(-50, 0, '#f0d060', .9), 'a little|cooking oil'), (rect(-42, -52, 84, 92, '#dfeff8', 6) + el(70, 20, 18, 12, 'none'), 'a clear bag and|a rubber band'), (sc(rul, 0, -10, .9) + sc(tape, -50, 42, .5) + sc(pencil, 24, 44, .8), 'a ruler, tape|and a marker'), (sc(fan(0, 0), 0, -34, .5), 'a fan')])
# ------------------------------------------------ steps
def book(x, y, w, h, lines): return rect(x, y, w, h, '#fff', 8) + ''.join(thin(x + 20, y + 50 + i * 46, x + w - 20, y + 50 + i * 46, '#c9d4e6', 3) for i in range(int((h - 40) / 46))) + lines
def table(x, y, cols, rows, cw, rh=58, size=24):
    b = ''; xs = [x]
    for w in cw: xs.append(xs[-1] + w)
    for r in range(len(rows) + 1):
        for c in range(len(cw)):
            t = cols[c] if r == 0 else rows[r - 1][c] if c < len(rows[r - 1]) else ''
            b += rect(xs[c], y + r * rh, cw[c], rh, '#dfeaf7' if r == 0 else '#fff', 0) + L(xs[c] + cw[c] / 2, y + r * rh + rh / 2 + 9, t, size)
    return b
put('setup.e1.0', *(katori(110 + i * 193, 230, n, True, 150) + Q(110 + i * 193, 180) for i, n in enumerate('ABCD')), L(110, 400, 'no salt', 27), L(303, 400, 'a little', 27), L(496, 400, 'more', 27), L(689, 400, 'most', 27), rect(150, 440, 500, 120, '#fff'), *(L(210 + i * 126, 480, n, 27) + rect(180 + i * 126, 494, 60, 48, '#fdf3c4', 4) for i, n in enumerate('ABCD')), L(400, 60, 'How many of 10 will sprout?', 31))
put('setup.e1.3', flat(0, 0, 800, 380, '#e6dccb'), rect(-10, 380, 820, 30, '#a9794a', 0), *(katori(110 + i * 193, 318, n, True, 150) for i, n in enumerate('ABCD')), L(400, 90, 'on a kitchen shelf, in the shade', 30), L(400, 520, 'All four are covered with a plate.', 29))
put('setup.e1.4', el(180, 200, 45, 33, '#6f9a3a'), ruler(480, 260, 20, 14), sc(el(-45, 0, 45, 33, '#6f9a3a'), 480, 215), path('M480,222 L508,232', 'none', 15, INK), path('M480,222 L508,232', 'none', 9, '#fffdf2'), L(180, 330, 'no root:', 29), L(180, 370, 'don’t count this seed', 27), L(610, 370, 'a root of 2 mm:', 29), L(610, 410, 'count this seed', 27), L(620, 345 - 15, '', 24), L(400, 90, 'Which seeds do you count?', 31), L(610, 480, '(drawn much bigger)', 24))
put('setup.e1.5', *(glass(x, 130, 130, 180, .7, s) + rect(x + 42, 200, 46, 46, '#fff', 6) + big(x + 65, 234, n, 32) + arr(x + 65, 330, x + 65, 410, BL, 10) + katori(x + 65, 430, '', False, 190) + rect(x + 45, 440, 40, 44, '#fff', 6) + big(x + 65, 472, n, 30) + L(x + 150, 380, '2 tablespoons', 26, 'start') for x, n, s in ((120, 'A', 0), (450, 'D', 30))), L(400, 80, 'Each katori gets its own water.', 30), L(400, 560, 'Do the same for B and C.', 28))
put('setup.e1.7', katori(180, 230, '', False, 230), ''.join(moong(110 + k * 36, 222 - k % 2 * 14) for k in range(5)), rect(160, 240, 40, 44, '#fff', 6), big(180, 272, 'D', 30), arr(315, 250, 460, 250, INK, 9), L(388, 215, 'rinse', 27), circ(620, 260, 130, STEEL), rect(540, 190, 160, 140, '#bfe0f2', 6), ''.join(moong(570 + k % 3 * 48, 230 + k // 3 * 56) for k in range(5)), L(620, 440, 'clean towel,|plain water', 28), L(180, 350, 'seeds that|didn’t sprout', 28), L(400, 550, 'Look again after 2 days.', 29))
put('setup.e2.0', fan(75, 320, .8), breeze(140, 180), bottle(260, 520, 'A'), bottle(470, 520, 'B'), bottle(680, 520, 'C', True), *(Q(x, 75, 50) for x in (260, 470, 680)), L(260, 565, 'breeze', 27), L(470, 565, 'still air', 27), L(680, 565, 'bag', 27))
put('setup.e2.2', sc(bottle(0, 0, 'C', True), 300, 580, 1.25), tip(322, 265, 470, 265), L(480, 255, 'rubber band round|the stem', 27, 'start'), tip(344, 307, 470, 345), L(480, 345, 'starting line, at the|top of the oil', 27, 'start'), tip(390, 120, 470, 120), L(480, 130, 'bag over the leaves', 27, 'start'), tip(300, 395, 470, 450), L(480, 460, 'the cut end is well|down in the water', 27, 'start'))
put('setup.e2.3', fan(75, 330, .85), breeze(145, 190), bottle(270, 530, 'A'), rect(400, 230, 46, 300, '#7c5cb0', 4), L(423, 565, 'book', 25), bottle(540, 530, 'B'), bottle(700, 530, 'C', True), L(400, 60, 'Same room, same light', 29))
put('setup.e2.4', '<path d="M250,330 L250,520 L130,600 L410,600 L290,520" fill="none"/>', rect(200, 60, 180, 480, '#eef7fc', 6), flat(203, 250, 174, 287, W), flat(203, 238, 174, 14, '#f0d060'), rect(330, 90, 44, 380, '#fff', 2), thin(320, 150, 384, 150, '#c0392b', 7), sc(ruler(0, 0, 20, 16), 470, 150).replace('translate(470 150) scale(1)', 'translate(520 150) rotate(90)'), thin(384, 150, 474, 150, '#c0392b', 3), dashed([(380, 240), (474, 240)]), arr(430, 155, 430, 235, INK, 6), L(660, 130, 'starting line', 26), L(660, 250, 'top of the oil|now', 26), L(290, 585, 'the neck of the bottle, close up', 26))
put('setup.e2.5', L(400, 90, 'How far has the oil gone down? (mm)', 29), table(60, 150, ['', 'after 3 hours', 'next morning'], [['A, breeze'], ['B, still air'], ['C, bag']], [220, 230, 230], 80, 27))
put('setup.e2.6', fan(65, 330, .75), breeze(118, 250), sprig(240, 340, 1.3), sprig(440, 340, 1.3), sprig(670, 340, 1.3), path('M655,420 C560,380 560,150 610,130 L730,130 C780,150 780,380 685,420', 'none'), *(L(x, 520, s, 28) for x, s in ((215, 'moving air'), (440, 'still air'), (670, 'air in a bag'))), L(400, 80, 'What was different about the air?', 31))
put('setup.a1.0', *(plate(135 + i * 265, 270, 122, 8) + L(135 + i * 265, 450, n, 29) + Q(135 + i * 265, 120) for i, n in enumerate(('nothing', 'salt', 'sugar'))), L(400, 540, 'Which will have the most liquid after 20 minutes?', 28))
put('setup.a1.3', f'<g transform="rotate(-24 200 250)">{el(200, 250, 170, 40, "#eef1f6")}{"".join(slice_(95 + k * 52, 238, 23) for k in range(5))}</g>', drop(50, 345, .8), sc(cup('#eaf6fb'), 60, 430, 1.3), spoon(180, 470, '#cfeaf8', 1), L(240, 560, 'Measure with a teaspoon.', 27), sc(f'<path class="o" d="M-60,-30 Q-30,-42 0,-30 L80,-30 Q96,-16 80,-4 L10,-4 L10,90 L-70,90Z" fill="#a5683f"/>', 570, 330), slice_(650, 250, 62), L(610, 480, 'Hold it by the edge.', 27), L(610, 520, 'Straight, or drooping?', 27))
put('setup.a1.4', soil(190), path('M400,0 L400,480', 'none', 70, INK), path('M400,0 L400,480', 'none', 62, ROOT), *(path(f'M{400 + k * 30},{y} l{k * 90},12', 'none', 10, INK) + path(f'M{400 + k * 30},{y} l{k * 88},12', 'none', 5, '#fffdf2') for k in (-1, 1) for y in (260, 310, 360, 410)), *(salt(x, y, 9) for x, y in ((90, 260), (190, 330), (130, 420), (250, 480), (230, 240), (560, 240), (620, 330), (700, 270), (580, 460), (720, 420), (330, 540), (480, 540))), Q(620, 130, 90), L(160, 110, 'root', 31), tip(200, 100, 366, 120), rect(60, 530, 220, 50, '#fff'), L(170, 564, 'white dots: salt', 26))
def stripglass(x, c='#33405f', wet=0, s=0, lab=''):
    b = f'<g transform="rotate(9 {x + 70} 330)">' + rect(x + 52, 90, 34, 330, c, 2) + (rect(x + 52, 420 - wet, 34, wet, '#1a2238', 2) if wet else '') + rect(x + 64, 70, 11, 340, SUG, 2) + '</g>'
    return b + glass(x, 260, 140, 190, .4, s) + L(x + 70, 500, lab, 28)
put('setup.a2.0', stripglass(150, lab='salty water', s=25), stripglass(500, lab='plain water'), Q(330, 150, 80), Q(680, 150, 80), L(400, 565, 'How will the strips look tomorrow?', 29))
put('setup.a2.3', rect(180, 60, 80, 460, '#33405f', 4), rect(560, 60, 80, 460, '#33405f', 4), f'<circle cx="220" cy="170" r="92" fill="#dfeff8" fill-opacity="0.35" stroke="{INK}" stroke-width="9"/>', path('M285,236 L372,320', 'none', 18), Q(220, 195, 80), L(220, 560, 'from salty water', 28), L(600, 560, 'from plain water', 28))
put('setup.a2.4', flat(0, 0, 800, 300, '#dff0f8'), soil(300), sun(680, 90, 42), path('M0,300 L170,300 L150,345 L0,345Z', W), L(90, 285, 'canal', 26), *(sc(rice(0, 0, .8, False, False), x, 302) for x in (250, 370, 490, 610)), *(arr(x, 190, x, 90, BL, 9) for x in (300, 430, 550)), L(425, 60, 'The water goes into the air.', 28), rect(200, 410, 400, 100, '#fff'), L(400, 470, 'Where does the salt go?', 30))
put('setup.a3.0', *(rect(x, y, 200, 90, '#fdf3c4', 6) + L(x + 100, y + 55, s, 30) for x, y, s in ((60, 120, 'root'), (300, 90, 'dry air'), (540, 130, 'leaf'), (90, 290, 'wet soil'), (320, 260, 'damp air'), (555, 300, 'stem'))), L(130, 490, 'shortest', 29), arr(210, 480, 590, 480, INK, 9), L(670, 490, 'longest', 29), L(400, 560, 'Which order do you think is right?', 29))
put('setup.a3.1', L(400, 90, 'Our scale', 33), L(70, 200, 'pull number 0.1  =  1 mm of paper', 29, 'start'), flat(620, 180, 14, 26, KAL), L(70, 280, 'pull number 1  =  10 mm of paper', 29, 'start'), flat(620, 260, 140, 26, KAL), ruler(120, 380, 40, 14), L(400, 500, '(millimetres, drawn bigger than on your ruler)', 25))
put('setup.a3.3', flat(0, 0, 800, 470, '#eaf6fb'), flat(0, 470, 800, 130, '#a8c98a'), *(path(f'M{x},470 L{x},{470 - h * .6}', 'none', 26, '#8a6038') + el(x, 470 - h * .7, w, h * .3, '#4f9a4a') for x, h, w in ((230, 200, 58), (520, 400, 84))), dashed([(150, 270), (230, 270)]), thin(150, 270, 150, 470, INK, 4), L(90, 380, '50 m', 29), thin(650, 70, 650, 470, INK, 4), dashed([(520, 70), (650, 70)]), L(715, 280, '100 m', 29), L(400, 530, '10 metres of tree = 1 millimetre of strip', 29))
put('setup.a3.4', flat(0, 0, 400, 600, '#fdeec6'), flat(400, 0, 400, 600, '#cfd8de'), sun(90, 90, 40), sc(el(0, 0, 110, 44, LEAF, -14) + thin(-150, 36, 100, -24, STEM, 7), 210, 300), sc(el(0, 0, 110, 44, LEAF, -14) + thin(-150, 36, 100, -24, STEM, 7), 610, 300), *(rect(420 + (k * 97) % 250, 80 + k * 62, 130, 24, '#eef2f4', 12).replace('class="o"', 'opacity="0.8"') for k in range(7)), arr(255, 240, 285, 140, BL, 9), Q(650, 190, 80), L(200, 530, 'dry air', 31), L(600, 530, 'fog', 31))
def pot2(x, n, seeds=False): return el(x, 440, 110, 16, '#eef1f6') + f'<path class="o" d="M{x - 90},230 L{x + 90},230 L{x + 70},432 L{x - 70},432Z" fill="#f7f3ea"/><path class="o" d="M{x - 84},262 L{x + 84},262 L{x + 70},430 L{x - 70},430Z" fill="#8a6038"/>' + (''.join(el(x - 56 + k * 16, 282, 6, 5, '#e0b050') for k in range(8)) if seeds else '') + L(x, 500, n, 33)
put('setup.c1.3', pot2(220, 'A', True), pot2(580, 'B', True), *(spoon(x - 30 + d, 170, W, .8) for x in (220, 580) for d in (-40, 50)), L(400, 80, '2 tablespoons of plain water each, every day', 28), L(400, 560, '8 seeds just under the soil', 28))
put('setup.c1.4', pot2(190, 'B'), sc(ruler(0, 0, 20, 9), 0, 0).replace('translate(0 0) scale(1)', 'translate(88 255) rotate(-90)'), path('M190,262 q-10,-50 8,-90', 'none', 7, STEM), el(184, 166, 20, 9, LEAF, 20), el(216, 164, 20, 9, LEAF, -20), table(350, 180, ['', 'sprouts', 'tallest (mm)'], [['A'], ['B']], [70, 140, 200], 80, 26), L(560, 480, 'Count and measure|in both cups.', 28))
put('setup.g1.3', table(70, 130, ['player', 'right token', 'right reason'], [[''], [''], ['']], [200, 230, 230], 85, 29), L(400, 75, 'Score sheet', 33), L(385, 540, '1 point for each tick', 29))
put('setup.g1.4', *(f'<g transform="rotate({r} {x + 90} {y + 65})">' + rect(x, y, 180, 130, '#fff', 10) + rect(x + 14, y + 14, 152, 44, '#dff0cf', 6) + L(x + 90, y + 45, 'A', 27) + rect(x + 14, y + 70, 152, 44, '#f3dcc0', 6) + L(x + 90, y + 101, 'B', 27) + '</g>' for x, y, r in ((70, 120, -6), (300, 100, 4), (540, 130, -3), (110, 300, 5), (350, 310, -4), (560, 320, 6))), L(400, 530, 'In which ones was the soil wet,|and the plant still couldn’t drink?', 28))

def markstrip(x, s, lab):  # the wet part of a dark strip, with a chalk mark at its top
    wet = f'<g transform="rotate(9 {x + 70} 330)">' + rect(x + 52, 90, 34, 330, '#56678f', 2) + rect(x + 52, 210, 34, 210, '#141b33', 2) + rect(x + 64, 70, 11, 340, SUG, 2) + thin(x + 46, 210, x + 92, 210, '#e0352b', 8) + '</g>'
    return wet + glass(x, 260, 140, 190, .4, s) + L(x + 70, 500, lab, 28) + arr(x + 168, 300, x + 168, 212, '#c0392b', 6) + arr(x + 168, 300, x + 168, 372, '#c0392b', 6) + dashed([(x + 130, 376), (x + 186, 376)]) + tip(x + 116, 205, x + 186, 205)
put('setup.a2.1', stripglass(150, lab='salty water', s=25), stripglass(500, lab='plain water'), L(400, 48, 'A dark strip, taped to a pencil', 29), L(400, 565, 'Only the bottom end is in the water.', 28))
put('setup.a2.2', markstrip(130, 25, 'salty water'), markstrip(480, 0, 'plain water'), L(400, 48, 'Mark where the wet part ends', 29), L(400, 565, 'Measure from the water up to the mark.', 28))
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, s in P.items():
        open(os.path.join(o, k + '.svg'), 'w').write(s)
    print(len(P))

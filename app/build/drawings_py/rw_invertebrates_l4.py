"""Drawings for the lesson sci.animals.invertebrates.L4 (how animals without backbones breathe).
python3 app/build/drawings_py/rw_invertebrates_l4.py <out dir>   writes <key>.svg files."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, arrow, INK
from l45_h4 import rect, path, dashed
from l5_two_strands import big

OX, RED, SKIN, WATER, AIR, JELLY, WOOD, LEAF = '#2f7fc8', '#d6402e', '#f0b7a0', '#a9d8f0', '#f3f9fd', '#dff1f7', '#e6c590', '#f6cdbd'
CRAB, PAPER, TUBE, BLUEB = '#7d8c4f', '#ffffff', '#ffffff', '#8fb6e8'
out = {}
def t(x, y, s, size=26, a='middle', col=INK): return big(x, y, s, size, col, a)
def lead(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 6)
def flow(x1, y1, x2, y2, col=OX, w=7):
    k = math.atan2(y2 - y1, x2 - x1); h = 20
    ex, ey = x2 - h * .8 * math.cos(k), y2 - h * .8 * math.sin(k)
    p = [(x2, y2)] + [(round(x2 - h * math.cos(k + s), 1), round(y2 - h * math.sin(k + s), 1)) for s in (.5, -.5)]
    return (f'<line x1="{x1}" y1="{y1}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{" ".join(f"{a},{b}" for a, b in p)}" fill="{col}"/>')
def bent(d, col, w=8): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def tube(d, w=12, col=TUBE): return bent(d, INK, w) + bent(d, col, max(w - 6, 2))
def scatter(n, x1, y1, x2, y2, r=8, col=OX, seed=1, gap=26):
    R = random.Random(seed); pts = []
    for _ in range(9000):
        x, y = R.uniform(x1, x2), R.uniform(y1, y2)
        if all((x - a) ** 2 + (y - b) ** 2 > gap * gap for a, b in pts): pts.append((x, y))
        if len(pts) == n: break
    return ''.join(dot(round(x), round(y), r, col) for x, y in pts)
def cube(x, y, s, f='#f6c744', top='#fbe08a', side='#d9a52f', k=.4):
    d = s * k
    return (poly([(x, y), (x + d, y - d), (x + s + d, y - d), (x + s, y)], top) + poly([(x + s, y), (x + s + d, y - d), (x + s + d, y + s - d), (x + s, y + s)], side)
            + rect(x, y, s, s, f, 0))
def jcube(x, y, s, red=False): return cube(x, y, s, *(('#e0563f', '#ee7d68', '#b83c29') if red else (JELLY, '#eef9fc', '#bfdfea')))
def clock(x, y, s, r=62):
    return rect(x - 13, y - r - 20, 26, 20, '#8f8f98', 4) + circ(x, y, r, '#3a9a92') + circ(x, y, r - 12, PAPER) + t(x, y + 3, s, 34) + t(x, y + 30, 'min', 23)
def sheet(title, rows, x=130, y=70, w=540, h=460, cols=1, first=0):
    b = rect(x, y, w, h, PAPER, 10) + t(x + w / 2, y + 50, title, 30); rh = (h - 90) / len(rows)
    for i, r in enumerate(rows):
        yy = y + 80 + i * rh
        b += t(x + 25, yy + rh / 2 + 9, r, 26, 'start'); cw = (w - first - 30) / cols
        for c in range(cols): b += rect(round(x + first + c * cw), round(yy + rh / 2 - 27), round(cw - 12), 54, '#eef3fa', 6)
    return b
def glass(x, y, w=130, h=230, level=.75, f=WATER):
    k = 12; top = y + h * (1 - level); i = k * (1 - level)
    return poly([(x + i, top), (x + w - i, top), (x + w - k, y + h), (x + k, y + h)], f) + line([(x, y), (x + k, y + h), (x + w - k, y + h), (x + w, y)])
def table(y=480, f='#e9d3ac'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/>' + line([(0, y), (800, y)], 3)
def pencil(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, -9, 110, 18, '#f6c744', 2) + poly([(110, -9), (136, 0), (110, 9)], '#f5dfb5') + '</g>'
def ruler(x, y, mm, px, cm=True):
    b = rect(x, y, mm * px + 16, 52, '#f2d98b', 4)
    for i in range(mm + 1): b += line([(x + 8 + i * px, y), (x + 8 + i * px, y + (22 if i % 10 == 0 else 15 if i % 5 == 0 else 10))], 2)
    return b + ''.join(t(x + 8 + i * 10 * px + (8 if i == 0 else -8 if i * 10 == mm else 0), y + 45, str(i), 23) for i in range(mm // 10 + 1))
def spoon(x, y, rot): return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(20, -6, 170, 12, '#c9ced8', 6) + el(0, 0, 34, 22, '#c9ced8') + '</g>'
def heart(x, y, s): return path(f'M{x},{y+26*s} C{x-52*s},{y-8*s} {x-26*s},{y-42*s} {x},{y-16*s} C{x+26*s},{y-42*s} {x+52*s},{y-8*s} {x},{y+26*s} Z', RED)

def ant(x, y, s=1, tubes=False, col='#a9623d'):
    b = ''
    for sg in (-1, 1):
        for px, kx, fx in ((-58, -95, -130), (-34, -34, -50), (-10, 40, 75)): b += line([(px, sg * 18), (kx, sg * 78), (fx, sg * 135)], 9)
        b += line([(-150, sg * 12), (-195, sg * 62), (-245, sg * 50)], 6)
    b += el(0, 0, 12, 12, col) + el(-35, 0, 52, 30, col) + el(-122, 0, 46, 40, col) + el(95, 0, 88, 58, col) + el(13, 0, 13, 15, col)
    b += dot(-136, -24, 7) + dot(-136, 24, 7)
    if tubes:
        for sg in (-1, 1):
            b += tube(f'M-130,{sg*10} L150,{sg*10}', 10)
            for px in (40, 75, 110, 145): b += tube(f'M{px},{sg*10} L{px},{sg*(45 if px in (75,110) else 33)}', 9)
            b += tube(f'M-35,{sg*10} L-35,{sg*22}', 9) + bent(f'M-58,{sg*12} L-62,{sg*30} L-93,{sg*76} M-34,{sg*12} L-34,{sg*76} M-10,{sg*12} L-8,{sg*26} L38,{sg*76}', '#ffffff', 3)
            b += ''.join(dot(px, sg * yy, 6) for px, yy in ((40, 44), (75, 54), (110, 55), (145, 45), (-48, 27), (-20, 27)))
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def crab(x, y, s=1, cut=False, mark=False):
    b = ''
    for sg in (-1, 1):
        for i, (py, ky, fy) in enumerate(((-15, -45, 25), (12, -5, 72), (38, 35, 112), (58, 78, 150))): b += line([(sg * 120, py), (sg * (205 - i * 8), ky), (sg * (235 - i * 20), fy)], 13) + bent(f'M{sg*120},{py} L{sg*(205-i*8)},{ky} L{sg*(235-i*20)},{fy}', CRAB, 7)
        b += line([(sg * 105, -50), (sg * 165, -95), (sg * 150, -140)], 24) + bent(f'M{sg*105},-50 L{sg*165},-95 L{sg*150},-140', CRAB, 16)
        b += path(f'M{sg*128},-140 Q{sg*120},-200 {sg*150},-225 L{sg*152},-178 L{sg*178},-222 Q{sg*195},-165 {sg*165},-135 Z', CRAB)
        b += line([(sg * 26, -75), (sg * 30, -98)], 6) + dot(sg * 30, -102, 10)
    b += path('M-150,-20 Q-100,-85 0,-82 Q100,-85 150,-20 Q120,80 0,86 Q-120,80 -150,-20 Z', CRAB)
    if cut:
        b += path('M45,-60 Q100,-62 132,-18 Q108,52 45,66 Z', '#5d4a52')
        for i in range(7):
            x0 = 55 + i * 11; h = 50 - i * 5.5
            b += f'<ellipse cx="{x0}" cy="{2 - i*1.5}" rx="5" ry="{h}" fill="{LEAF}" stroke="{INK}" stroke-width="2"/>'
    if mark: b += dashed([(45, -60), (95, -56), (132, -18), (106, 40), (45, 66), (45, -60)], '#ffffff', 5)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def worm(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + bent('M-130,20 Q-60,-45 0,10 T130,-10', INK, 36) + bent('M-130,20 Q-60,-45 0,10 T130,-10', '#d98b7c', 28) + bent('M-78,-9 L-52,-13', '#eab1a2', 28) + '</g>'
def spider(x, y, s=1):
    b = ''
    for i, (kx, fx) in enumerate(((-95, -150), (-55, -75), (-5, 10), (40, 90))): b += line([(-40 + i * 12, 10), (kx, -62), (fx, 78)], 7)
    b += el(70, 0, 78, 56, '#8b6b52') + el(-38, 6, 44, 30, '#8b6b52') + dot(-70, -4, 5) + dot(-60, -12, 5)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def kid(x, y, s=1, lungs=False):
    b = path('M-75,190 L-75,95 Q-75,62 -30,60 L30,60 Q75,62 75,95 L75,190 Z', '#f2a13c') + rect(-15, 34, 30, 34, '#a8704c', 6) + circ(0, 0, 44, '#a8704c')
    b += path('M-46,-4 Q-50,-56 0,-54 Q50,-56 46,-4 Q30,-30 0,-28 Q-30,-30 -46,-4 Z', '#2a2230') + dot(-15, 2, 4) + dot(15, 2, 4) + bent('M-12,20 Q0,30 12,20', INK, 3)
    if lungs:
        b += path('M-8,100 Q-50,90 -52,160 Q-30,176 -8,160 Z', LEAF) + path('M8,100 Q50,90 52,160 Q30,176 8,160 Z', LEAF) + tube('M0,46 L0,104 L-24,128 M0,104 L24,128', 9)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'

# ---- opening
b = f'<rect width="800" height="600" fill="#eaf5fb"/>' + t(400, 48, 'How does oxygen get to the middle?', 32)
b += worm(200, 150, .85) + crab(590, 190, .55)
b += dot(200, 420, 40, INK) + dot(200, 420, 36, SKIN) + path('M430,420 Q430,310 590,310 Q750,310 750,420 Q750,500 590,500 Q430,500 430,420 Z', '#dfe2b8')
for k in range(8):
    a = k * math.pi / 4; b += flow(round(200 + 92 * math.cos(a)), round(420 + 92 * math.sin(a)), round(200 + 44 * math.cos(a)), round(420 + 44 * math.sin(a)), OX, 5)
for x1, y1, x2, y2 in ((395, 410, 465, 410), (785, 410, 715, 410), (590, 285, 590, 350), (590, 528, 590, 465), (465, 315, 508, 358), (715, 315, 672, 358)): b += flow(x1, y1, x2, y2, OX, 5)
b += t(590, 436, '?', 46) + t(200, 434, '?', 40) + t(200, 562, 'worm, cut across', 26) + t(590, 562, 'crab, cut across', 26) + t(310, 330, 'oxygen', 25, col=OX)
out['hook'] = b

# ---- cards
b = t(400, 50, 'One cell, drawn very large', 32) + el(400, 315, 165, 150, '#fbd9c8') + circ(360, 360, 34, '#c98fb6') + t(360, 420, 'nucleus', 23)
b += flow(70, 220, 275, 265) + t(130, 195, 'oxygen', 28, col=OX) + flow(70, 400, 250, 365, '#b57a1f') + t(130, 448, 'food', 28, col='#8a5a10')
b += flow(535, 265, 730, 220, '#7a7a85') + t(660, 190, 'carbon dioxide', 28) + flow(550, 365, 730, 400, '#7a7a85') + t(660, 448, 'water', 28) + t(410, 262, 'energy', 34, col=RED) + t(410, 295, 'for the cell', 25)
out['expl.0'] = b
b = t(400, 50, 'Nobody pushes them. They wander.', 32)
for x, s in ((60, 'at the start'), (430, 'later')): b += rect(x, 130, 310, 320, AIR, 6) + t(x + 155, 495, s, 30)
out['expl.1'] = b + scatter(30, 78, 148, 150, 432, 8, seed=3, gap=20) + scatter(30, 450, 150, 720, 430, 8, seed=5, gap=34) + t(400, 560, 'Each blue dot is a particle of oxygen', 27, col=OX)
R = random.Random(21); p = [(400, 300)]
while len(p) < 31:
    a = R.uniform(0, 2 * math.pi); q = (p[-1][0] + 62 * math.cos(a), p[-1][1] + 62 * math.sin(a))
    if 180 < q[0] < 660 and 120 < q[1] < 480: p.append((round(q[0]), round(q[1])))
sx, sy = p[0]; ex, ey = p[-1]
out['expl.1.0'] = t(400, 50, 'The path of one particle', 32) + line(p, 4, f'stroke="{OX}"') + dot(sx, sy, 15, '#3f9a4a') + dot(ex, ey, 15, RED) + dot(215, 545, 13, '#3f9a4a') + t(240, 554, 'start', 28, 'start') + dot(440, 545, 13, RED) + t(465, 554, 'after 30 steps', 28, 'start')
b = t(400, 50, 'How long does colour take in jelly?', 32)
for i, (mm, h, s) in enumerate(((2, .5, 'half an hour'), (4, 2, '2 hours'), (6, 4.5, '4 and a half hours'))):
    y = 125 + i * 130; b += t(40, y + 48, f'{mm} millimetres', 28, 'start') + rect(250, y, round(h * 90), 70, '#e0705c', 4) + (t(250 + h * 90 + 18, y + 46, s, 28, 'start') if h < 3 else t(250 + h * 45, y + 46, s, 28))
out['expl.2'] = b + t(400, 545, 'Longer bar, longer time (worked out with the rule)', 26)
b = t(400, 50, 'A 2 centimetre cube, cut in half', 32) + rect(230, 110, 340, 340, '#e0563f', 4) + rect(281, 161, 238, 238, JELLY, 2)
b += t(400, 290, 'clear middle', 32) + lead(150, 210, 250, 250) + t(110, 175, 'coloured', 27) + t(110, 203, 'edge', 27) + line([(230, 480), (570, 480)]) + line([(230, 466), (230, 494)]) + line([(570, 466), (570, 494)]) + t(400, 525, '2 centimetres', 28)
out['expl.2.0'] = b
S = 90
b = t(400, 50, 'Twice as wide', 32) + cube(150, 300, S) + cube(430, 210, S * 2) + line([(430 + S, 210), (430 + S, 390)], 2) + line([(430, 210 + S), (610, 210 + S)], 2)
b += line([(466, 174), (646, 174)], 2) + line([(520, 210), (592, 138)], 2) + line([(646, 174), (646, 354)], 2) + line([(610, 300), (682, 228)], 2)
for x, w, o, i in ((205, '1 cm wide', 6, 1), (545, '2 cm wide', 24, 8)): b += t(x, 435, w, 30) + t(x, 480, f'outside: {o} square cm', 27) + t(x, 522, f'inside: {i} cubic cm', 27)
out['expl.3'] = b
b = t(400, 50, 'Outside for each 1 cubic cm of inside', 31)
b += cube(70, 190, 90) + t(125, 330, 'the small cube', 26) + cube(70, 420, 90) + t(25, 560, '1 of the 8 parts of the big one', 23, 'start')
b += ''.join(rect(300 + i * 78, 175, 66, 66, '#f6c744', 2) for i in range(6)) + t(530, 290, '6 square centimetres', 28)
b += ''.join(rect(300 + i * 78, 405, 66, 66, '#f6c744', 2) for i in range(3)) + t(416, 520, '3 square centimetres', 28)
out['expl.3.0'] = b
b = f'<rect y="80" width="800" height="150" fill="{AIR}"/><rect y="230" width="800" height="70" fill="{WATER}"/><rect y="300" width="800" height="95" fill="{SKIN}"/><rect y="395" width="800" height="205" fill="#f7d9cc"/>'
b += line([(0, 230), (800, 230)]) + line([(0, 300), (800, 300)]) + line([(0, 395), (800, 395)]) + rect(-20, 425, 840, 80, RED, 30) + t(400, 50, "A slice through a worm's skin", 32)
b += t(30, 160, 'air', 30, 'start') + t(30, 275, 'wet slime', 30, 'start') + t(30, 358, 'thin skin', 30, 'start') + big(30, 475, 'blood', 30, '#3a0d08', 'start') + t(400, 560, 'Blue dots: oxygen on the way in', 27, col=OX)
for x in (330, 480, 630): b += flow(x, 130, x, 415) + ''.join(dot(x + 38, y, 9, OX) for y in (125, 200, 262, 345, 450))
out['expl.4'] = b
b = t(400, 50, 'Inside an earthworm', 32) + path('M60,300 Q70,205 160,200 L700,215 Q770,225 770,300 Q770,375 700,385 L160,400 Q70,395 60,300 Z', '#efb9a6')
b += ''.join(line([(x, 203), (x - 4, 224)], 2) + line([(x, 397), (x - 4, 376)], 2) for x in range(150, 720, 30))
b += bent('M110,245 L740,255', INK, 17) + bent('M110,245 L740,255', RED, 11) + bent('M110,355 L740,345', INK, 17) + bent('M110,355 L740,345', RED, 11)
b += ''.join(bent(f'M{x},247 Q{x+24},300 {x},353', INK, 26) + bent(f'M{x},247 Q{x+24},300 {x},353', RED, 20) for x in (170, 215, 270, 315))
b += lead(560, 150, 560, 250) + t(560, 138, 'blood vessel along her back', 27) + lead(560, 445, 560, 346) + t(560, 478, 'blood vessel along her belly', 27) + lead(200, 490, 226, 330) + t(200, 520, 'four pairs of tubes', 27) + t(200, 552, 'push the blood', 27) + t(85, 180, 'head end', 25)
out['expl.4.0'] = b + t(590, 560, 'the tubes on this side are shown', 23)
b = t(400, 50, 'Oxygen in 1 litre of each', 32)
for x, f, s in ((90, AIR, 'air'), (450, WATER, 'water')): b += rect(x + 85, 95, 90, 45, '#c9ced8', 6) + rect(x, 135, 260, 320, f, 30) + t(x + 130, 500, s, 32)
b += scatter(28, 112, 160, 330, 432, 9, seed=2, gap=36) + dot(585, 300, 9, OX) + t(400, 560, 'Each dot: about 10 milligrams of oxygen', 27, col=OX)
out['expl.5'] = b
b = t(400, 50, 'Oxygen in 1 litre of water', 32)
for x, v, s, c in ((170, 9, 'cool, 20 degrees', '#5aa7dc'), (470, 7.5, 'warm, 30 degrees', '#e79a5c')):
    h = round(v * 38); b += rect(x, 470 - h, 160, h, c, 4) + t(x + 80, 470 - h - 18, f'{v:g} milligrams', 28) + t(x + 80, 510, s, 28)
out['expl.5.0'] = b + line([(100, 470), (700, 470)])
b = f'<rect width="800" height="600" fill="#d7ecf7"/>' + t(400, 48, 'Gills under the side of the shell', 32) + crab(400, 365, 1, True)
b += lead(445, 528, 470, 395) + t(445, 560, 'gills', 30) + flow(765, 505, 560, 415) + t(675, 560, 'fresh water in', 27, col=OX) + flow(400, 275, 400, 160) + t(400, 105, 'used water out', 27, col=OX) + t(400, 137, 'near her mouth', 27, col=OX)
out['expl.6'] = b
b = f'<rect width="800" height="600" fill="{WATER}"/>' + t(400, 50, 'Gill leaves from very close', 32)
for i in range(4):
    y = 120 + i * 110; b += rect(150, y, 500, 46, LEAF, 22) + bent(f'M185,{y+23} L615,{y+23}', BLUEB, 20)
    b += ''.join(dot(x, y + 62, 8, OX) for x in range(200, 640, 85)) + ''.join(flow(x, y + 62, x, y + 32, OX, 4) for x in (242, 412, 582))
b += t(400, 575, 'blue dots: oxygen in the water', 26, col=OX) + lead(75, 200, 200, 143) + t(70, 232, 'blood', 27) + lead(725, 330, 640, 363) + t(725, 312, 'thin leaf', 27)
out['expl.6.0'] = b
b = t(400, 50, 'Air tubes inside an ant', 32) + ant(405, 305, 1.35, True) + lead(635, 130, 553, 232) + t(635, 115, 'spiracle (hole)', 28) + lead(610, 500, 590, 318) + t(610, 532, 'air tube (white)', 28) + lead(180, 500, 283, 398) + t(165, 532, 'thin tube in a leg', 28)
out['expl.7'] = out['term.7'] = b
b = f'<rect x="0" y="80" width="150" height="520" fill="{AIR}"/><rect x="150" y="80" width="650" height="520" fill="#fbe3d3"/>' + t(400, 50, 'From the hole to the cells', 32)
b += rect(150, 80, 34, 205, '#a9623d', 0) + rect(150, 345, 34, 255, '#a9623d', 0)
b += tube('M165,315 L380,315', 56) + tube('M375,300 L500,200 M375,330 L500,430', 32) + tube('M495,203 L620,150 M495,203 L620,250 M495,428 L620,380 M495,428 L620,480', 17)
b += bent('M170,315 L384,315', '#fff', 46) + bent('M375,302 L497,203 M375,328 L497,427', '#fff', 24)
b += ''.join(circ(675, y, 50, '#f4a98c') for y in (145, 262, 372, 488)) + flow(40, 315, 250, 315) + t(75, 275, 'air in', 28, col=OX) + lead(260, 430, 168, 355) + t(262, 460, 'spiracle', 28) + lead(330, 215, 330, 300) + t(330, 200, 'wide air tube', 28) + t(560, 325, 'finest tubes', 27) + t(675, 570, 'cells', 30)
out['expl.7.0'] = b + ''.join(dot(x, y, 7, OX) for x, y in ((280, 315), (350, 312), (440, 250), (440, 380), (560, 175), (560, 228), (560, 403), (560, 454), (640, 150), (640, 255), (640, 377), (640, 482)))
def bee(x, y, ry, lab, inn):
    b = el(x - 20, y - 78, 78, 24, '#e9f5fb', 25) + ''.join(line([(x + 15 + i * 20, y + 28), (x + 5 + i * 24, y + 72)], 5) for i in range(3))
    b += el(x - 95, y + 8, 92, ry, '#f2b632') + ''.join(line([(x - 95 + k, y + 8 - ry * (1 - (k / 92) ** 2) ** .5 + 3), (x - 95 + k, y + 8 + ry * (1 - (k / 92) ** 2) ** .5 - 3)], 9) for k in (-45, -12, 21))
    b += circ(x + 35, y, 42, '#8a6230') + circ(x + 95, y + 6, 30, '#4a3a2c') + el(x + 102, y, 9, 15, '#111', 0) + line([(x + 112, y - 18), (x + 135, y - 40)], 5)
    return b + ''.join(flow(x - 95 + k, y + 8 + ry + 62, x - 95 + k, y + 8 + ry + 12) if inn else flow(x - 95 + k, y + 8 + ry + 8, x - 95 + k, y + 8 + ry + 58) for k in (-35, 30)) + t(x - 5, 520, lab, 28)
out['expl.8'] = t(400, 50, 'A bee pumping air with her belly', 32) + bee(235, 270, 62, 'belly widens: air in', True) + bee(620, 270, 40, 'belly squeezes: air out', False)
b = f'<rect width="800" height="600" fill="#bfe0ee"/><rect width="800" height="90" fill="{AIR}"/>' + line([(0, 90), (800, 90)], 3) + t(400, 50, 'A diving beetle under water', 32)
b += '<g transform="translate(400 330) rotate(28)">' + el(-178, 6, 40, 30, '#eef6fa') + ''.join(line([(kx, 50), (kx - 20, 100), (kx - 70 + 25 * (kx > 60), 130)], 8) for kx in (-20, 45, 95)) + el(0, 0, 165, 66, '#5a4632') + line([(-160, 10), (60, 10), (70, -58)], 3) + el(120, 2, 55, 50, '#6d5840') + el(175, 6, 32, 32, '#5a4632') + dot(186, -6, 7) + '</g>'
out['expl.8.0'] = b + lead(140, 150, 232, 243) + t(150, 138, 'bubble of air', 28) + lead(560, 200, 400, 300) + t(590, 190, 'wing cover', 28)
b = t(400, 50, 'Where a spider keeps her book lung', 32) + spider(360, 300, 1.9)
bl = ''.join(rect(440 + i * 2, 318 + i * 11, 78 - i * 4, 7, '#ffffff', 2) for i in range(6))
out['expl.9'] = b + path('M428,306 L540,306 Q530,380 470,398 Q430,370 428,306 Z', '#5d4a52') + bl + lead(520, 505, 480, 350) + t(540, 538, 'book lung (stack of plates)', 28) + lead(640, 130, 560, 225) + t(650, 115, 'belly', 28)
b = f'<rect width="800" height="600" fill="{SKIN}"/>' + t(400, 50, 'A book lung from very close', 32) + path('M30,490 L100,420 L100,120 Q100,95 130,95 L680,95 Q710,95 710,125 L710,500 Q710,530 680,530 L130,530 Z', AIR)
for i in range(5):
    y = 125 + i * 80; b += rect(210, y, 530, 44, LEAF, 20) + bent(f'M245,{y+22} L722,{y+22}', BLUEB, 18) + ''.join(dot(x, y + 61, 7, OX) for x in range(250, 690, 90))
b += flow(20, 560, 150, 460) + t(190, 580, 'air comes in through a slit', 26, col=OX) + t(155, 260, 'air', 28, col=OX) + t(480, 156, 'blood inside the plate', 25) + t(480, 316, 'blood inside the plate', 25)
out['expl.9.0'] = out['term.8'] = b
b = f'<rect width="800" height="600" fill="#eef4e4"/>' + path('M90,470 Q120,410 250,410 L560,405 Q640,395 660,330 Q690,300 720,330 Q735,420 660,470 Z', '#c9a77a')
b += line([(690, 320), (715, 235)], 9) + line([(665, 325), (670, 250)], 9) + dot(715, 232, 11) + dot(670, 247, 11) + circ(390, 300, 150, '#b06d3a') + bent('M540,300 A150,150 0 1 0 390,450 M505,310 A112,112 0 1 0 390,412 M470,305 A76,76 0 1 0 395,375 M435,300 A42,42 0 1 0 395,340', INK, 4)
out['expl.9.1'] = b + el(566, 416, 17, 13, '#3a2a2a') + lead(590, 540, 568, 420) + t(590, 572, 'breathing pore, open', 28) + lead(150, 160, 262, 225) + t(150, 148, 'shell', 28) + t(400, 50, 'A snail has one lung, under her shell', 32)
def organs(x, y): return el(x - 48, y, 38, 24, '#c9b3de') + el(x + 38, y - 8, 34, 26, '#f2cf6a') + el(x, y + 42, 42, 20, '#e7a3b4')
b = t(200, 50, 'Closed blood', 32) + t(600, 50, 'Open blood', 32) + line([(400, 80), (400, 560)], 3)
b += rect(40, 110, 320, 340, '#fdeee2', 60) + bent('M200,175 L110,175 Q85,175 85,215 L85,370 Q85,405 125,405 L275,405 Q315,405 315,370 L315,215 Q315,175 290,175 L200,175', INK, 26) + bent('M200,175 L110,175 Q85,175 85,215 L85,370 Q85,405 125,405 L275,405 Q315,405 315,370 L315,215 Q315,175 290,175 L200,175', '#ee8a7c', 18)
b += heart(200, 178, 1.2) + organs(203, 285) + flow(85, 250, 85, 335, '#7a1a10', 5) + flow(315, 335, 315, 250, '#7a1a10', 5) + flow(160, 405, 245, 405, '#7a1a10', 5)
b += rect(440, 110, 320, 340, '#cfe0f5', 60) + bent('M600,175 L520,175', INK, 26) + bent('M600,175 L520,175', BLUEB, 18) + heart(600, 178, 1.2) + organs(603, 285) + flow(508, 175, 478, 235) + flow(475, 300, 500, 375) + flow(555, 405, 650, 405) + flow(710, 370, 728, 290) + flow(718, 235, 645, 190)
out['expl.11'] = b + t(200, 490, 'stays in a tube', 27) + t(200, 525, 'all the way round', 27) + t(600, 490, 'flows out of the tube', 27) + t(600, 525, 'and round the organs', 27) + t(400, 582, 'the three round shapes are organs', 24)
loop = 'M400,160 L230,160 Q190,160 190,210 L190,400 Q190,445 235,445 L565,445 Q610,445 610,400 L610,210 Q610,160 570,160 L400,160'
out['term.11'] = t(400, 50, 'The blood stays inside the tube', 32) + rect(120, 95, 560, 410, '#fdeee2', 80) + bent(loop, INK, 30) + bent(loop, '#ee8a7c', 22) + heart(400, 165, 1.5) + el(330, 305, 56, 34, '#c9b3de') + el(465, 295, 50, 36, '#f2cf6a') + el(395, 375, 60, 26, '#e7a3b4') + flow(190, 260, 190, 350, '#7a1a10', 5) + flow(610, 350, 610, 260, '#7a1a10', 5) + flow(340, 445, 460, 445, '#7a1a10', 5) + t(400, 560, 'heart at the top, organs in the middle', 26)
out['term.10'] = t(400, 50, 'The blood flows round the organs', 32) + rect(120, 95, 560, 410, '#cfe0f5', 80) + bent('M400,160 L285,160', INK, 30) + bent('M400,160 L285,160', BLUEB, 22) + heart(400, 165, 1.5) + el(330, 305, 56, 34, '#c9b3de') + el(465, 295, 50, 36, '#f2cf6a') + el(395, 375, 60, 26, '#e7a3b4') + flow(265, 165, 200, 235) + flow(185, 300, 215, 400) + flow(330, 450, 470, 450) + flow(585, 400, 615, 300) + flow(600, 235, 465, 180) + t(400, 560, 'heart at the top, organs in the middle', 26)
b = t(400, 50, 'Blood holding oxygen', 32)
for x, c, l1, l2, l3 in ((200, RED, 'you, earthworm', 'iron in it', 'red'), (600, '#7fa9e6', 'crab, spider, octopus', 'copper in it', 'blue')): b += path(f'M{x-55},120 L{x-55},340 Q{x-55},395 {x},395 Q{x+55},395 {x+55},340 L{x+55},120', AIR) + path(f'M{x-55},190 L{x-55},340 Q{x-55},395 {x},395 Q{x+55},395 {x+55},340 L{x+55},190 Z', c) + t(x, 300, l3, 32) + t(x, 450, l1, 28) + t(x, 490, l2, 28)
out['expl.12'] = b
b = t(400, 42, 'How each one gets her oxygen', 32) + worm(140, 150, .75) + t(140, 235, 'worm: wet skin', 27) + crab(400, 155, .42, True) + t(400, 265, 'crab: gills', 27) + ant(655, 145, .55, True) + t(655, 265, 'ant: air tubes', 27)
out['expl.13'] = b + spider(240, 400, .95) + t(240, 530, 'spider: book lungs', 27) + kid(560, 355, .8, True) + t(560, 548, 'you: lungs', 27)
b = t(400, 50, 'Your lungs, and one tiny air bag', 32) + kid(190, 190, 1.75, True) + line([(245, 445), (455, 200)], 3) + line([(245, 445), (470, 470)], 3) + dot(245, 445, 6)
b += circ(600, 320, 165, RED) + circ(600, 320, 118, '#fbe3d8') + circ(600, 320, 108, AIR) + tube('M600,218 L600,130', 44) + bent('M600,230 L600,132', AIR, 36)
b += t(600, 330, 'air', 30) + ''.join(dot(round(600 + r * math.cos(a)), round(320 + r * math.sin(a)), 8, OX) for a in [k * math.pi / 4 + .4 for k in range(8)] for r in (80, 112, 140)) + t(600, 528, 'red: blood all round it', 27) + t(600, 562, 'blue dots: oxygen', 27, col=OX)
out['expl.13.0'] = b
b = f'<rect width="800" height="230" fill="#dff1fa"/><rect y="230" width="800" height="370" fill="#8cc4e4"/>' + line([(0, 230), (800, 230)], 3) + circ(90, 130, 46, '#ffd84a') + ''.join(line([(90 + 62 * math.cos(a), 130 + 62 * math.sin(a)), (90 + 84 * math.cos(a), 130 + 84 * math.sin(a))], 5) for a in [k * math.pi / 4 for k in range(8)]) + t(430, 50, 'Plants make oxygen in the light', 32)
b += flow(150, 185, 215, 290, '#e0a010') + t(300, 200, 'sunlight', 27) + path('M0,560 Q200,535 400,555 T800,550 L800,600 L0,600 Z', '#c9a77a')
for x in (190, 240, 290): b += bent(f'M{x},558 Q{x-18},440 {x+8},320', '#2f6b32', 7) + ''.join(path(f'M{x-4},{y} q{sg*40},-34 {sg*58},-8 q{-sg*20},20 {-sg*58},8 Z', '#5fae4a') for y, sg in ((510, 1), (470, -1), (420, 1), (380, -1)))
b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f4fbff" stroke="{OX}" stroke-width="3"/>' for x, y, r in ((215, 300, 7), (255, 275, 9), (310, 300, 7), (330, 262, 8))) + lead(470, 290, 340, 263) + t(615, 299, 'bubbles of oxygen', 27)
b += ''.join(dot(x, y, 8, OX) for x, y in ((370, 380), (415, 420), (455, 385), (490, 440), (400, 480), (520, 400), (460, 500))) + crab(655, 478, .5) + t(430, 585, 'blue dots: oxygen in the water', 26)
out['expl.16'] = b

# ---- word cards
b = t(400, 50, 'The same amount, cut into slices', 32)
b += cube(90, 220, 200) + t(215, 470, 'one block', 30)
for i in range(5): b += poly([(460, 400 - i * 62), (520, 350 - i * 62), (720, 350 - i * 62), (660, 400 - i * 62)], '#fbe08a') + rect(460, 400 - i * 62, 200, 26, '#f6c744', 0) + poly([(660, 400 - i * 62), (720, 350 - i * 62), (720, 376 - i * 62), (660, 426 - i * 62)], '#d9a52f')
out['term.3'] = b + t(590, 470, 'five slices', 30) + t(400, 545, 'The slices have more outside', 28)
b = f'<rect width="800" height="600" fill="#eef7e6"/>' + t(400, 50, 'Spiracles of a caterpillar', 32) + line([(40, 440), (760, 440)], 12, 'stroke="#8a6a45"')
for i in range(11): x = 110 + i * 52; b += ''.join([rect(x - 8, 372, 16, 64, '#6aa84a', 6)] if i in (4, 5, 6, 7, 10) else [line([(x, 375), (x + 10, 432)], 7)] if i in (0, 1, 2) else [])
for i in reversed(range(11)): b += el(110 + i * 52, 330, 36, 58, '#8cc860')
b += circ(70, 335, 42, '#c9823c') + dot(50, 330, 6) + ''.join(dot(110 + i * 52, 340, 9, '#7a2a1a') for i in (0, 3, 4, 5, 6, 7, 8, 9, 10))
out['term.6'] = b + lead(420, 190, 370, 334) + t(420, 175, 'spiracles, one on most parts', 28) + t(75, 262, 'head', 26)

# ---- pictures of steps and covers
W1 = '<rect width="800" height="600" fill="#efe5cf"/>'
def jelly3(y=330, q=True):
    return (poly([(90, y - 85), (106, y - 100), (106, y + 20), (90, y + 35)], '#bfdfea') + rect(70, y - 85, 22, 120, JELLY, 0) + poly([(70, y - 85), (86, y - 100), (106, y - 100), (92, y - 85)], '#eef9fc') + t(100, y + 80, 'thin slice', 26) + t(100, y + 112, 'half a cm', 25)
            + jcube(290, y - 25, 60) + t(335, y + 80, 'small cube', 26) + t(335, y + 112, '1 cm', 25) + jcube(520, y - 85, 120) + t(600, y + 80, 'big cube', 26) + t(600, y + 112, '2 cm', 25))
out['setup.e1.0'] = W1 + t(400, 70, 'Which will be coloured to the middle?', 31) + jelly3()
out['flow.e1'] = W1 + path('M60,330 L360,330 Q350,500 210,500 Q70,500 60,330 Z', '#c9ced8') + el(210, 330, 150, 34, RED) + rect(480, 250, 24, 120, JELLY, 0) + jcube(560, 300, 60) + jcube(480, 395, 120) + t(210, 560, 'strong colour', 28) + t(560, 560, 'clear jelly', 28) + t(400, 90, 'How far in will the colour get?', 32) + flow(440, 220, 300, 285, INK, 5)
b = W1 + poly([(170, 300), (240, 250), (630, 250), (560, 300)], JELLY) + rect(170, 300, 390, 130, '#c9ced8', 4) + poly([(560, 300), (630, 250), (630, 380), (560, 430)], '#aab2c0') + t(365, 375, 'jelly setting', 30)
out['setup.e1.2'] = b + clock(675, 130, '15-30', 78) + lead(400, 190, 400, 272) + t(330, 178, 'tilt it: does it still run?', 28)
b = W1 + path('M150,330 L550,330 Q535,520 350,520 Q165,520 150,330 Z', '#c9ced8') + el(350, 330, 200, 48, RED) + spoon(350, 235, -28) + jcube(318, 150, 72, True)
out['setup.e1.5'] = b + clock(680, 420, '10') + t(390, 75, 'only the spare big cube', 30)
b = W1 + rect(60, 250, 520, 230, PAPER, 4) + rect(110, 300, 24, 120, '#e0563f', 0) + jcube(220, 360, 60, True) + jcube(370, 300, 120, True)
out['setup.e1.6'] = b + clock(680, 200, '40') + t(320, 180, 'outside, they all look the same', 29) + t(320, 530, 'not cut yet', 29)
b = W1 + rect(40, 400, 380, 40, WOOD, 6) + jcube(130, 270, 130, True) + rect(180, 90, 30, 90, '#3a3a44', 6) + poly([(184, 180), (206, 180), (206, 262), (184, 250)], '#dfe5ec') + flow(270, 120, 270, 200, RED) + t(250, 490, 'a grown-up cuts', 28)
b += rect(450, 90, 320, 360, PAPER, 8) + t(690, 130, 'mm', 25) + ''.join(t(464, 195 + i * 95, s, 23, 'start') + rect(640, 158 + i * 95, 110, 58, '#eef3fa', 6) for i, s in enumerate(('edge', 'clear middle', 'right through?')))
out['setup.e1.7'] = b + ruler(60, 520, 30, 9)
out['setup.e1.8'] = W1 + sheet('The big cubes', ['edge after 10 min', 'edge after 40 min'], 100, 110, 600, 340, first=270) + pencil(560, 520, 10) + t(400, 560, 'in millimetres', 28)
TSS = W1 + sheet('My test', ['I thought', 'I saw', 'because'], 100, 70, 600, 420, first=150) + pencil(580, 545, -8)
out['setup.e2.4'] = out['setup.e3.4'] = TSS
out['flow.e2'] = W1 + table(450) + ''.join(glass(90 + i * 240, 220) for i in range(3)) + cube(130, 110, 50, '#fff', '#fff', '#e3e6ea') + ''.join(cube(352 + a, 130 + c, 17, '#fff', '#fff', '#e3e6ea') for a, c in ((0, 0), (30, 4), (60, 0), (10, 28), (42, 30), (72, 26), (-18, 27), (28, -28))) + path('M580,160 Q635,105 690,160 Z', '#ffffff') + t(155, 520, 'whole', 29) + t(395, 520, 'broken', 29) + t(635, 520, 'powder', 29) + t(400, 60, 'The same sugar. Which goes first?', 32)
def abc(y=540): return ''.join(t(x, y, s, 28) for x, s in ((150, 'A: cold'), (400, 'B: warm'), (650, 'C: cold, stirred')))
out['flow.e3'] = W1 + table(450) + ''.join(glass(85 + i * 250, 220) for i in range(3)) + ''.join(path(f'M{x},100 q-18,32 0,44 q18,-12 0,-44 Z', RED) for x in (150, 400, 650)) + abc() + t(400, 55, 'One drop in each', 32)
b = W1 + rect(40, 90, 720, 360, PAPER, 4) + table(450) + glass(85, 210) + glass(335, 210, level=.03) + glass(585, 210, level=.03)
b += path('M255,75 L375,40 L395,120 L290,160 Z', '#c9ced8') + path('M245,78 Q190,100 165,215 L165,262', 'none', 12, '#7fbfe0') + t(590, 150, '200 ml in each', 30)
out['setup.e3.1'] = b + abc()
b = W1 + ''.join(glass(60 + i * 110, 120, 90, 170) + t(105 + i * 110, 225, '?', 40) + t(105 + i * 110, 330, s, 28) for i, s in enumerate('ABC'))
b += rect(410, 70, 360, 470, PAPER, 8) + ''.join(t(490 + i * 110, 115, s, 30) for i, s in enumerate('ABC')) + ''.join(t(425, 195 + i * 130, s, 23, 'start') + ''.join(rect(450 + c * 104, 205 + i * 130, 94, 62, '#eef3fa', 6) for c in range(3)) for i, s in enumerate(('after 1 minute', 'after 5 minutes', 'after 10 minutes')))
out['setup.e3.3'] = b + pencil(190, 440, -15)
def grid(n, x, y, c, ring=None, mid=None):
    return ''.join(f'<rect x="{x+i*c}" y="{y+j*c}" width="{c}" height="{c}" fill="{(ring if i in (0,n-1) or j in (0,n-1) else mid) or "#fff"}" stroke="{INK}" stroke-width="2"/>' for i in range(n) for j in range(n))
b = W1 + t(400, 60, 'Four flat animals', 32) + ''.join(grid(n, x, 400 - n * 26, 26) + t(x + n * 13, 440, str(n), 30) for n, x in ((2, 50), (4, 150), (6, 300), (8, 500))) + t(400, 480, 'cells wide', 27)
out['flow.a1'] = b + f'<g>{pencil(180, 545)}</g>' + f'<g>{pencil(440, 545)}</g>'.replace('#f6c744', BLUEB)
out['flow.a1'] = out['flow.a1'].replace('translate(180 545) rotate(0)"><rect class="o" x="0" y="-9" width="110" height="18" rx="2" fill="#f6c744"', 'translate(180 545) rotate(0)"><rect class="o" x="0" y="-9" width="110" height="18" rx="2" fill="#e0563f"')
b = W1 + grid(8, 220, 110, 45, '#e0705c', BLUEB) + ''.join(t(x, y, '?', 48) for x, y in ((355, 260), (445, 260), (355, 350), (445, 350)))
out['setup.a1.3'] = b + t(95, 300, 'air', 32) + t(705, 300, 'air', 32) + t(400, 540, 'How could air get to the blue cells?', 30) + pencil(600, 480, -20)
FING = '#a8704c'
def finger(x, y, h=190): return rect(x - 28, y - h, 56, h + 28, FING, 28) + el(x, y + 2, 15, 18, '#e9c3ac')
def bowl(x, y, w, h, powder=False):
    b = path(f'M{x},{y} L{x+w},{y} Q{x+w-20},{y+h} {x+w/2},{y+h} Q{x+20},{y+h} {x},{y} Z', AIR) + path(f'M{x+5},{y+40} L{x+w-5},{y+40} Q{x+w-30},{y+h-4} {x+w/2},{y+h-4} Q{x+30},{y+h-4} {x+5},{y+40} Z', WATER)
    return b + (rect(x + 6, y + 32, w - 12, 12, '#b5702f', 6) if powder else '')
out['flow.a3'] = W1 + table(520) + bowl(150, 280, 500, 230, True) + finger(400, 190) + flow(480, 110, 480, 220, RED) + t(190, 100, 'a dry finger', 29) + lead(660, 215, 600, 316) + t(660, 200, 'powder', 29)
out['setup.a3.2'] = W1 + finger(250, 250) + finger(550, 250) + poly([(120, 400), (680, 400), (740, 520), (60, 520)], PAPER) + flow(250, 300, 250, 380, RED) + flow(550, 300, 550, 380, RED) + t(140, 110, 'through', 27) + t(140, 142, 'powder', 27) + t(670, 110, 'plain', 27) + t(670, 142, 'water', 27) + t(400, 470, 'dry tissue', 30)
b = W1 + crab(330, 340, 1.2, mark=True) + lead(585, 210, 450, 300) + t(630, 195, 'lift the shell', 28)
out['setup.a4.1'] = b + f'<circle cx="520" cy="435" r="70" fill="#ffffff" fill-opacity=".45" stroke="{INK}" stroke-width="9"/>' + line([(570, 485), (660, 565)], 18) + t(210, 575, 'magnifying glass ready', 28)
out['setup.a4.2'] = W1 + rect(70, 60, 480, 480, PAPER, 6) + t(310, 300, 'your drawing', 30, col='#8a8a95') + ''.join(rect(600, 130 + i * 120, 150, 64, '#fff6e0', 10) + t(675, 172 + i * 120, s, 30) for i, s in enumerate(('gill', 'shell', 'leg'))) + pencil(440, 500, 200)
straw = lambda x, y, w: rect(x, y, w, 26, '#f3f9fd', 10)
def sponge(x, y, w, h=70): return rect(x, y, w, h, '#f2d36b', 14) + ''.join(el(x + 30 + i * 41, y + (22 if i % 2 else 46), 8, 5, '#d9b545') for i in range(int((w - 40) / 41)))
out['setup.a5.0'] = out['flow.a5'] = W1 + t(400, 70, 'Which carries the colour faster?', 32) + straw(160, 200, 480) + t(400, 280, 'straw: closed blood', 29) + sponge(160, 360, 480) + t(400, 480, 'damp sponge: open blood', 29)
b = W1 + table(520) + rect(50, 235, 200, 76, AIR, 8) + rect(110, 240, 136, 66, RED, 2) + rect(20, 250, 14, 46, '#8f8f98', 3) + rect(34, 264, 72, 18, '#8f8f98', 2) + rect(100, 240, 12, 66, '#3a3a44', 2) + rect(250, 262, 30, 20, AIR, 2) + straw(275, 259, 330) + circ(285, 272, 26, '#b8865a') + poly([(560, 360), (710, 360), (695, 516), (575, 516)], AIR)
out['setup.a5.1'] = b + t(150, 210, 'syringe', 28) + lead(285, 390, 285, 296) + t(285, 422, 'clay', 28) + t(440, 235, 'straw', 28) + t(635, 450, 'cup', 28) + flow(30, 350, 130, 350, RED) + t(85, 390, 'push', 27)
b = W1 + el(160, 300, 95, 62, '#e9c9a5') + heart(125, 305, .7) + dot(205, 300, 12, OX) + flow(150, 300, 190, 300, INK, 4) + t(160, 420, 'small body', 30)
b += el(530, 300, 235, 165, '#e9c9a5') + heart(390, 310, 1.1) + dot(715, 300, 12, OX) + flow(425, 300, 695, 300, INK, 4) + t(530, 520, 'big body', 30)
out['setup.a5.3'] = b + t(400, 70, 'How far does the blood have to go?', 32) + dot(250, 571, 11, OX) + t(275, 580, 'a cell far from the heart', 27, 'start')
b = W1 + table(460) + rect(130, 360, 540, 100, '#c9a06a', 40) + el(160, 410, 26, 50, '#6d4b2a') + el(645, 410, 26, 50, '#c96f3c')
for i in range(4): x = 270 + i * 100; b += rect(x - 10, 190, 20, 175, '#f6a6b8', 4) + el(x, 365, 30, 13, '#c96f3c') + path(f'M{x-8},192 Q{x+4},165 {x+26},185 L{x+30},240', 'none', 9, '#ffffff') + bent(f'M{x-8},192 Q{x+4},165 {x+26},185 L{x+30},240', INK, 12) + bent(f'M{x-8},192 Q{x+4},165 {x+26},185 L{x+30},240', '#ffffff', 7)
out['flow.p1'] = b + flow(20, 410, 125, 410) + t(75, 380, 'blow', 29) + t(400, 70, 'Which paper strips will move?', 32) + lead(640, 140, 600, 190) + t(660, 128, 'paper strip', 27) + t(400, 530, 'roll, 4 straws, clay', 28)
def things(y=0):
    b = spoon(70, 400 + y, -25) + t(150, 455 + y, 'spoon', 26) + path(f'M300,{330+y} L390,{330+y} L378,{425+y} L312,{425+y} Z', '#f2a13c') + t(345, 460 + y, 'cup', 26) + rect(450, 325 + y, 14, 105, '#f6a6b8', 5) + t(458, 460 + y, 'straw', 26) + rect(520, 345 + y, 100, 75, '#fff6e0', 4) + t(570, 460 + y, 'card', 26)
    return b + path(f'M665,{330+y} L750,{330+y} L745,{425+y} L675,{425+y} Z M750,{345+y} Q785,{375+y} 748,{405+y}', '#c9ced8') + t(710, 460 + y, 'jug', 26)
out['flow.c1'] = W1 + things(85) + path('M200,130 L600,130 Q585,310 400,310 Q215,310 200,130 Z', '#c9ced8') + el(400, 130, 200, 46, WATER) + el(245, 130, 16, 8, RED) + clock(700, 190, '0', 56) + t(400, 60, 'Spread the drop through all the water', 31)
out['setup.c1.0'] = W1 + rect(170, 50, 460, 290, PAPER, 6) + t(400, 200, 'your ideas', 30, col='#8a8a95') + pencil(560, 300, 205) + things(85)
out['setup.c1.2'] = W1 + sheet('My best design', ['first time', 'I changed', 'second time'], 100, 70, 600, 420, first=190) + pencil(580, 545, -8)
b = W1 + f'<g transform="translate(200 330) scale(.72)">{crab(0, 0, 1.15)}</g>' + flow(185, 250, 185, 140) + flow(215, 250, 215, 140) + t(200, 105, 'used water out', 27, col=OX) + t(200, 540, "the crab's flap", 29)
out['setup.c1.3'] = b + rect(450, 150, 300, 320, PAPER, 8) + t(600, 320, '?', 70) + t(600, 540, 'your design', 29)
def bug(x, y, s=1):
    b = ''
    for sg in (-1, 1):
        for px, kx, fx in ((-95, -140, -170), (-60, -60, -75), (-25, 25, 50)): b += line([(px, sg * 45), (kx, sg * 100), (fx, sg * 155)], 5)
        b += line([(-215, sg * 18), (-250, sg * 55)], 4)
    return f'<g transform="translate({x} {y}) scale({s})">{b}' + el(-60, 0, 72, 52, PAPER) + el(-172, 0, 44, 38, PAPER) + el(125, 0, 122, 58, PAPER) + dot(-190, -16, 6) + dot(-190, 16, 6) + '</g>'
out['setup.c2.1'] = W1 + rect(40, 40, 720, 380, PAPER, 6) + bug(400, 235, 1.05) + ''.join(rect(50 + i * 240, 455, 222, 90, '#fff6e0', 10) + t(161 + i * 240, 494, a, 26) + t(161 + i * 240, 526, c, 26) for i, (a, c) in enumerate((('where air', 'goes in'), ('tubes to', 'every part'), ('what moves', 'the air'))))
b = W1 + rect(40, 40, 720, 470, PAPER, 6) + bug(345, 250, 1.1) + f'<circle cx="520" cy="250" r="42" fill="{OX}" fill-opacity=".15" stroke="{OX}" stroke-width="4" stroke-dasharray="9 7"/>' + dot(520, 250, 7, RED) + line([(520, 250), (562, 250)], 3)
out['setup.c2.2'] = b + lead(610, 110, 545, 217) + t(600, 98, '2 cm round the spot', 27) + t(400, 560, 'Is there a tube inside the circle?', 30) + t(400, 485, 'choose any spot, and check', 26)
def strip(y, tok=0): return ''.join(rect(40 + i * 80, y, 80, 80, WATER if i == 0 else PAPER, 0) + t(80 + i * 80, y + 53, str(i), 34) for i in range(9)) + (circ(80 + tok * 80, y - 32, 20, RED) if tok is not None else '')
b = W1 + strip(270) + line([(720, 255), (720, 160)], 5) + poly([(720, 160), (775, 182), (720, 204)], '#e0705c') + t(600, 145, 'hungry cell', 28) + t(85, 395, 'air', 28) + t(715, 395, 'middle', 28)
out['setup.g1.3'] = b + t(400, 480, 'Stop a try at 100 flips', 32)
b = W1 + strip(300, 3) + bent('M320,235 Q400,140 470,222', RED, 7) + poly([(486, 246), (452, 226), (480, 206)], RED) + t(420, 130, 'heads: two in', 30) + bent('M300,232 Q270,190 250,222', INK, 6) + poly([(240, 246), (238, 212), (264, 226)], INK) + t(190, 180, 'tails: one back', 30)
out['setup.g1.4'] = b + t(400, 480, 'The crab with a pump', 32)
out['setup.g1.5'] = W1 + sheet('Flips, three tries together', ['flat worm (square 2)', 'ant (square 4)', 'crab (square 8)', 'crab with a pump'], 90, 50, 620, 490, first=310)
out['setup.g2.3'] = W1 + rect(310, 60, 180, 240, '#3a9a92', 14) + big(400, 205, '?', 90, '#ffffff') + ''.join(rect(30 + i * 150, 380, 138, 100, PAPER, 10) + t(99 + i * 150, 438, s, 23) for i, s in enumerate(('skin', 'gills', 'air tubes', 'book lungs', 'lung')))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(v))

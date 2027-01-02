"""Drawings for sci.body.gut-and-bladder-health.L4. python3 app/build/drawings_py/rw_gut_bladder_l4.py <out dir> writes <key>.svg files."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, el, line, poly, g, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big
SKIN, WALL, LUMEN, LI, SI, STOOL, URINE, WATER, RED, GREEN, STEEL, TAN = '#f7dcc8', '#ee9d8f', '#fff3ee', '#c98243', '#f2a65a', '#8a5a2b', '#f5d84a', '#4aa3df', '#d9483b', '#5fa845', '#c9ced8', '#e9d3a4'
HAND = '#b67a50'
o = {}
def t(x, y, s, size=25, col=INK, a='middle'): return ''.join(big(x, y + i * (size + 7), l, size, col, a) for i, l in enumerate(s.split('|')))
def ar(x1, y1, x2, y2, col=INK, w=5, h=18, dash=False):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a); p = h * .6
    pts = f'{x2},{y2} {bx - p * math.sin(a)},{by + p * math.cos(a)} {bx + p * math.sin(a)},{by - p * math.cos(a)}'
    return (dashed([(x1, y1), (bx, by)], col, w) if dash else thin(x1, y1, bx, by, col, w)) + f'<polygon points="{pts}" fill="{col}"/>'
def tube(d, w, col): return ''.join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round" stroke-linejoin="round"/>' for c, k in ((INK, w + 8), (col, w)))
def drop(x, y, s=1, col=WATER): return g(path('M0,-18 Q14,2 12,10 A12 12 0 1 1 -12,10 Q-14,2 0,-18 Z', col, 3), x, y, s)
def germ(x, y, r=9, col='#6a4bb0'): return ''.join(thin(x, y, x + 1.7 * r * math.cos(k), y + 1.7 * r * math.sin(k), col, 3) for k in [i * math.pi / 4 for i in range(8)]) + dot(x, y, r, col)
def rod(x, y, rot=0, col=GREEN): return f'<rect x="{x-12}" y="{y-6}" width="24" height="12" rx="6" fill="{col}" stroke="{INK}" stroke-width="2.5" transform="rotate({rot} {x} {y})"/>'
def box(x, y, w, h, s, f='#fffdf6', size=26): n = s.count('|') + 1; return rect(x, y, w, h, f, 12) + t(x + w / 2, y + h / 2 + size * .35 - (n - 1) * (size + 7) / 2, s, size)
def torso(): return circ(0, -225, 52, SKIN) + path('M-52,-165 C-115,-155 -128,-110 -128,-60 L-118,215 L118,215 L128,-60 C128,-110 115,-155 52,-165 Z', SKIN)
LIP = 'M-78,115 L-78,0 Q-78,-14 -64,-14 L64,-14 Q78,-14 78,0 L78,105 Q78,132 45,137 Q0,142 0,170 L0,212'
def large(col=LI): return tube(LIP, 26, col)
def small(col=SI): return tube('M10,-38 Q0,10 -38,16 L38,26 Q52,42 30,46 L-32,50 Q-50,64 -30,70 L32,74 Q50,88 28,94 L-30,98 Q-50,104 -74,104', 11, col)
def gullet(): return tube('M0,-205 L0,-92 Q4,-82 24,-76', 11, SI)
def stomach(): return path('M14,-92 C60,-118 92,-82 74,-52 C60,-28 26,-26 8,-38 C22,-56 20,-76 14,-92 Z', '#f08a7a')
def liver(): return path('M-98,-92 C-60,-112 0,-102 20,-88 C0,-70 -40,-40 -92,-42 Z', '#9c4f33')
def kid(): return path('M-58,-30 C-88,-30 -88,38 -58,34 C-42,30 -58,8 -44,2 C-58,-4 -42,-28 -58,-30 Z', '#c2453b') + path('M58,-30 C88,-30 88,38 58,34 C42,30 58,8 44,2 C58,-4 42,-28 58,-30 Z', '#c2453b')
def ureter(): return tube('M-46,6 Q-40,80 -18,128', 5, URINE) + tube('M46,6 Q40,80 18,128', 5, URINE)
def blad0(): return tube('M0,170 L0,212', 8, URINE) + path('M-36,128 Q0,112 36,128 Q40,172 0,180 Q-40,172 -36,128 Z', URINE)
def lead(x1, y1, x2, y2, s, a='start', size=25): return thin(x1, y1, x2, y2) + dot(x2, y2, 5) + t(x1 + (-8 if a == 'end' else 8), y1 + 8, s, size, a=a)
def food(): return gullet() + small() + large() + stomach()
# ---- cards
o['expl.0'] = (t(260, 42, 'path of the food|and the stool', 25) + t(560, 42, 'path of|the urine', 25) + g(torso() + food(), 260, 358, .9) + g(torso() + kid() + ureter() + blad0(), 560, 358, .9)
  + lead(118, 185, 254, 185, 'mouth', 'end') + lead(118, 300, 284, 300, 'stomach', 'end') + lead(118, 410, 190, 410, 'gut', 'end') + lead(118, 575, 256, 548, 'anus', 'end')
  + lead(690, 350, 620, 358, 'kidney') + lead(690, 490, 588, 492, 'bladder') + lead(690, 415, 598, 420, 'thin tube', size=23))
o['expl.1'] = (g(torso() + gullet() + small() + large() + stomach(), 400, 350, 1.05) + lead(190, 300, 315, 340, 'goes up|one side', 'end') + lead(600, 275, 430, 335, 'across|the top') + lead(600, 420, 484, 420, 'down the|other side')
  + lead(190, 450, 378, 424, 'small|intestine', 'end') + t(400, 42, 'The brown tube is the large intestine', 28, LI))
b = t(400, 46, 'Liquid in a grown-up\'s gut in one day', 28)
for x, h, top, s in ((150, 405, '9 litres', 'enters the gut'), (400, 68, '1.5 litres', 'reaches the|large intestine'), (650, 6, 'half a tumbler', 'is left in|the stool')):
    b += rect(x - 65, 505 - h, 130, h, WATER, 2) + t(x, 490 - h, top, 27) + t(x, 540, s, 24)
b += t(560, 130, '2 litres are food and drink.|7 litres are juices that|the body makes.', 24) + dashed([(85, 415), (215, 415)], '#fff') + t(150, 468, '2 drink', 23) + t(150, 270, '7 juices', 23)
o['expl.1.0'] = b
b = t(400, 46, 'Stool that waits in the large intestine', 28)
for i, (y, rx, ry, col, n) in enumerate(((135, 120, 40, '#a8763f', 5), (295, 98, 32, '#8a5a2b', 3), (455, 74, 24, '#5d3a18', 1))):
    b += rect(190, y - 58, 480, 116, WALL, 30) + rect(190, y - 42, 480, 84, LUMEN, 20) + el(430, y, rx, ry, col) + t(100, y + 9, f'day {i+1}', 28)
    b += ''.join(drop(430 + (k - (n - 1) / 2) * 62, y + 82, .8) for k in range(n))
b += ''.join(line([(430 + a, 455 - 12), (430 + a + 8, 455), (430 + a - 2, 455 + 12)], 3) for a in (-36, 0, 34)) + t(400, 588, 'blue: water going through the wall, back into the body', 24)
o['expl.1.1'] = b
b = t(400, 48, '100 grams of stool: one box is 1 gram', 28)
for i in range(100): b += rect(50 + i % 10 * 42, 85 + i // 10 * 46, 42, 46, WATER if i < 75 else GREEN if i < 84 else '#e0b070', 2)
for y, c, s in ((160, WATER, '75 grams:|water'), (300, GREEN, '6 to 12 grams:|bacteria|(9 drawn)'), (440, '#e0b070', 'the rest: fibre,|worn-out cells,|other waste')): b += rect(500, y - 24, 32, 32, c, 4) + t(545, y, s, 25, a='start')
o['expl.2'] = b
KID = path('M-10,-34 C34,-44 40,42 -6,38 C-22,34 -4,12 8,2 C-4,-8 -24,-30 -10,-34 Z', '#c2453b')
o['expl.3'] = (circ(330, 70, 38, '#dd4b3e') + circ(330, 70, 15, '#c23a30') + t(382, 78, 'an old red blood cell', 25, a='start') + ar(300, 104, 262, 138) + g(liver(), 250, 240, 1.2) + t(310, 180, 'the liver takes|the colour out', 24, a='start')
  + ar(200, 205, 200, 288) + tube('M90,320 L430,320', 40, '#f4bdb0') + ''.join(rod(x, 320 + d, a) for x, d, a in ((130, -6, 20), (230, 8, -30), (310, -6, 50), (380, 6, 0))) + t(260, 382, 'gut: bacteria turn it brown', 24)
  + ar(200, 400, 200, 462, w=9, h=26) + el(200, 498, 62, 22, STOOL) + t(200, 560, 'most of it: brown stool', 25) + ar(456, 320, 596, 320) + t(500, 250, 'a little goes back|into the blood', 24) + g(KID, 635, 320, 1.3) + t(725, 330, 'kidney', 25) + ar(635, 385, 635, 448) + drop(635, 490, 2, URINE) + t(625, 560, 'a little: yellow urine', 25))
b = t(400, 46, 'Inside the gut', 28) + rect(0, 80, 800, 250, LUMEN, 0) + rect(0, 330, 800, 60, WALL, 0) + rect(0, 390, 800, 110, '#f2a49a', 0) + t(110, 368, 'gut wall', 25) + t(110, 455, 'blood', 27)
for i, x in enumerate((250, 330, 410, 490, 570)): b += dot(x, 290, 11, ('#f6c744', '#4f8fd0', '#f28c28')[i % 3]) + ar(x, 305, x, 410, w=4, h=15) + dot(x, 430, 11, ('#f6c744', '#4f8fd0', '#f28c28')[i % 3])
for y in (130, 175, 220): b += path(f'M180,{y} q40,-28 80,0 t80,0 t80,0 t80,0', 'none', 9, GREEN)
b += ar(560, 175, 690, 175) + t(690, 130, 'fibre goes on', 26) + t(400, 540, 'dots: starch, protein and fat, cut into small pieces|green threads: fibre', 24)
o['expl.4.0'] = b
b = t(200, 52, 'gel fibre', 30) + t(600, 52, 'stringy fibre', 30) + circ(200, 270, 170, '#eaf5fb') + circ(600, 270, 170, '#eaf5fb')
for k in range(5): b += path(f'M{70+k*12},{190+k*40} q50,{-60+k*8} 110,10 t{130-k*10},{10-k*5}', 'none', 6, GREEN)
b += ''.join(drop(x, y, .9) for x, y in ((130, 205), (200, 165), (265, 205), (170, 265), (245, 290), (150, 335), (225, 365)))
for x in (540, 600, 660): b += ''.join(thin(x + k * 8, 165, x + k * 8, 375, GREEN, 6) for k in (-2, -1, 0, 1, 2))
b += ''.join(drop(x, y, .9) for x, y in ((485, 270), (570, 250), (630, 310), (715, 260), (600, 135), (600, 410)))
o['expl.5'] = b + t(200, 490, 'The threads open out|and water is caught between.', 24) + t(600, 490, 'The threads are packed tight.|Most of the water stays outside.', 24)
def gutseg(y, rx, ry, col, sq=0): return rect(80, y - 82, 640, 164, WALL, 24) + rect(80, y - 58, 640, 116, LUMEN, 8) + el(430, y, rx, ry, col)
b = gutseg(165, 48, 20, '#5d3a18') + gutseg(420, 150, 56, '#a8763f') + path('M225,106 Q262,106 262,165 Q262,224 225,224 Z', WALL) + path('M225,361 Q262,361 275,420 Q262,479 225,479 Z', WALL)
b += path('M225,104 h40', 'none', 4) + ar(285, 420, 335, 420, '#fff', 7, 22) + t(400, 50, 'small, dry, hard: the wall has little to push on', 26) + t(400, 306, 'large and soft: the wall pushes it along', 26) + t(400, 560, 'pink: gut wall (muscle), brown: stool', 24)
o['expl.6'] = b.replace(path('M225,104 h40', 'none', 4), '')
b = t(400, 44, 'Inside the large intestine', 28) + rect(0, 75, 800, 300, '#d9b184', 0) + rect(0, 375, 800, 70, WALL, 0) + t(110, 418, 'wall', 27)
for y in (120, 170, 220, 270): b += path(f'M170,{y} q50,-34 100,0 t100,0 t100,0 t100,0', 'none', 8, GREEN)
b += ''.join(drop(x, y, 1) for x, y in ((220, 145), (320, 150), (420, 145), (520, 150), (270, 198), (370, 200), (470, 198), (220, 248), (320, 250), (420, 246), (520, 250))) + ''.join(drop(x, 335, 1) + ar(x, 358, x, 470, WATER, 5) + drop(x, 500, 1) for x in (270, 430, 590))
o['expl.6.0'] = b + t(685, 190, 'fibre with|water caught|between', 24) + t(400, 568, 'Loose water leaves. Water in the fibre stays in the stool.', 25)
b = t(400, 44, 'Fibre in 100 grams of dry food', 28) + thin(60, 480, 760, 480)
for i, (n, v) in enumerate((('rajma', 17), ('atta', 11), ('ragi', 11), ('white|rice', 3), ('maida', 3), ('milk', 0))):
    x = 115 + i * 115; b += (rect(x - 38, 480 - v * 22, 76, v * 22, GREEN, 3) if v else '') + t(x, 468 - v * 22, f'{v} g', 26) + t(x, 515, n, 26)
o['expl.7'] = b + t(400, 585, 'g: grams, rounded (milk is not dry, but it has none at all)', 23)
def grain(x, y, s=1): return g(path('M0,-120 C70,-110 78,60 0,122 C-78,60 -70,-110 0,-120 Z', '#a8672c') + path('M0,-106 C58,-94 64,54 0,106 C-64,54 -58,-94 0,-106 Z', '#fbf1d8') + thin(0, -70, 0, 80, '#d8c398', 3), x, y, s)
def heap(x, y, c): return path(f'M{x-85},{y} Q{x-40},{y-85} {x},{y-88} Q{x+40},{y-85} {x+85},{y} Z', c)
o['expl.7.0'] = (grain(170, 290, 1.5) + t(170, 60, 'a wheat grain, cut in half', 26).replace('170', '190') + lead(300, 180, 240, 200, 'brown coat') + lead(300, 330, 190, 320, 'white inside') + ar(450, 190, 540, 160) + ar(470, 340, 540, 400)
  + heap(645, 200, '#c08a4e') + t(645, 238, 'atta', 28) + t(645, 92, 'the whole grain, ground', 24) + heap(645, 470, '#fffaf0') + t(645, 508, 'maida', 28) + t(630, 365, 'only the white inside', 24))
b = t(400, 42, 'The same piece of gut, a little later each time', 27)
for y, x in ((140, 240), (310, 400), (480, 560)):
    top, bot = y - 56, y + 56
    b += path(f'M60,{top} L{x-130},{top} Q{x-95},{top} {x-88},{y-10} Q{x-80},{top} {x-45},{top} L740,{top} L740,{bot} L{x-45},{bot} Q{x-80},{bot} {x-88},{y+10} Q{x-95},{bot} {x-130},{bot} L60,{bot} Z', LUMEN, 14, WALL) + el(x, y, 62, 38, LI)
    b += ar(x - 88, y - 82, x - 88, y - 24, w=6) + ar(x - 88, y + 82, x - 88, y + 24, w=6)
o['expl.8'] = b + t(400, 588, 'black arrows: the ring that squeezes, brown: what is inside', 24)
def panel(x, y, w, h): return rect(x, y, w, h, '#fffdf6', 16)
def face(x, y, r=46, m='sad'):
    b = circ(x, y, r, '#c98a5e') + path(f'M{x-r},{y-6} A{r} {r} 0 0 1 {x+r},{y-6} Q{x},{y-r*.95} {x-r},{y-6} Z', INK) + dot(x - 16, y, 5) + dot(x + 16, y, 5)
    return b + (path(f'M{x-16},{y+26} Q{x},{y+10} {x+16},{y+26}', 'none', 4) if m == 'sad' else path(f'M{x-16},{y+16} Q{x},{y+32} {x+16},{y+16}', 'none', 4))
def seat(x, y, s=1): return g(rect(20, -95, 44, 80, '#fff', 6) + path('M-50,-15 H64 V2 H-50 Z', '#fff') + path('M-44,2 Q-40,45 -5,50 L-5,85 H45 L45,40 Q52,20 52,2 Z', '#fff'), x, y, s)
def ball(x, y, r=26): return circ(x, y, r, RED) + path(f'M{x-r},{y} Q{x},{y-14} {x+r},{y}', 'none', 3)
b = panel(50, 40, 300, 215) + panel(450, 40, 300, 215) + panel(450, 345, 300, 215) + panel(50, 345, 300, 215)
b += face(140, 120, 44, 'ok') + ball(250, 135, 30) + t(200, 205, 'busy playing:|holds on', 25) + rect(490, 75, 220, 78, WALL, 30) + rect(500, 88, 200, 52, LUMEN, 22) + el(600, 114, 44, 20, '#5d3a18') + drop(560, 172, .6) + drop(600, 172, .6) + drop(640, 172, .6) + t(600, 212, 'the stool gets|drier and harder', 25)
b += face(550, 415, 42) + seat(660, 420, .68) + t(600, 525, 'passing it hurts', 25) + face(130, 415, 42) + seat(270, 420, .68) + line([(215, 365), (325, 475)], 7, 'stroke="#d9483b"') + t(200, 515, 'afraid to go:|holds on again', 25).replace('y="515"', 'y="518"')
o['expl.10'] = b + ar(362, 145, 438, 145, RED, 9, 28) + ar(600, 265, 600, 335, RED, 9, 28) + ar(438, 455, 362, 455, RED, 9, 28) + ar(200, 335, 200, 265, RED, 9, 28)
def rectum(sw=1): return path('M250,70 L250,190 C170,240 170,400 262,440 L262,520 L318,520 L318,440 C410,400 410,240 330,190 L330,70 Z', WALL) + path('M268,70 L268,200 C196,246 196,388 278,430 L278,520 L302,520 L302,430 C384,388 384,246 312,200 L312,70 Z', LUMEN)
b = rectum() + el(290, 318, 82, 98, STOOL) + ar(190, 318, 120, 318, w=7, h=22) + ar(390, 318, 460, 318, w=7, h=22) + ar(210, 232, 155, 185, w=7, h=22) + ''.join(dot(x, y, 9, '#7a3fb0') for x, y in ((372, 245), (382, 380), (198, 380)))
b += dashed([(376, 242), (470, 190), (560, 150)], '#7a3fb0', 5) + ar(545, 156, 590, 138, '#7a3fb0', 5) + path('M600,130 C590,80 650,60 680,75 C730,60 765,100 745,140 C750,175 690,185 670,165 C640,185 600,165 600,130 Z', '#f4a6b8') + t(675, 215, 'brain', 27) + lead(470, 420, 340, 400, 'stool in the rectum') + lead(470, 500, 296, 512, 'anus') + t(560, 300, 'the wall|stretches', 26) + lead(400, 110, 325, 110, 'large intestine') + dot(430, 556, 9, '#7a3fb0') + t(450, 565, 'sensors in the wall', 25, a='start')
o['expl.10.0'] = b
b = t(400, 50, 'Seven types of stool', 28); S = STOOL
b += ''.join(circ(x, y, 15, '#5d3a18') for x, y in ((100, 130), (140, 150), (95, 175), (135, 195))) + ''.join(circ(x, 165 + d, 18, '#6b431d') for x, d in ((255, -6), (282, 5), (308, -5), (334, 6)))
b += rect(420, 140, 130, 48, S, 24) + ''.join(line([(x, 148), (x + 8, 162), (x - 2, 178)], 3) for x in (450, 484, 518)) + rect(615, 140, 130, 48, '#9a6a35', 24) + el(85, 400, 22, 16, '#a8763f') + el(130, 382, 24, 17, '#a8763f') + el(150, 420, 22, 15, '#a8763f')
b += path('M300,420 Q305,380 335,392 Q350,362 380,386 Q415,372 415,405 Q440,420 410,428 Q350,440 300,420 Z', '#b98a50') + el(630, 415, 85, 20, '#cfa468')
for x, y, s in ((118, 245, '1|hard lumps'), (295, 245, '2|lumps, stuck|together'), (485, 245, '3|with cracks'), (680, 245, '4|smooth, soft'), (118, 475, '5|soft blobs'), (358, 475, '6|mushy'), (630, 475, '7|all liquid')): b += t(x, y, s, 25)
o['expl.11'] = b + f'<rect x="400" y="95" width="375" height="210" rx="40" fill="none" stroke="{GREEN}" stroke-width="7"/>' + t(588, 340, 'the healthy middle', 25, GREEN)
def bladder(x, y, r, fill=1, open_=False, wr=False, w=12):
    b = tube(f'M{x},{y+r*.9} L{x},{y+r+70}', 16, URINE if open_ else LUMEN)
    b += path(f'M{x-r},{y-r*.1} C{x-r},{y-r*1.15} {x+r},{y-r*1.15} {x+r},{y-r*.1} C{x+r},{y+r*.75} {x+r*.35},{y+r} {x},{y+r} C{x-r*.35},{y+r} {x-r},{y+r*.75} {x-r},{y-r*.1} Z', URINE if not wr else '#f6c9b4', w, WALL)
    if wr: b += ''.join(path(f'M{x-r*.6},{y+k} q{r*.3},-10 {r*.6},0 t{r*.6},0', 'none', 4, '#b5654f') for k in (-14, 4, 22))
    dx = 20 if open_ else 11
    return b + el(x - dx, y + r + 22, 9, 14, RED) + el(x + dx, y + r + 22, 9, 14, RED)
b = t(400, 44, 'How the bladder fills', 28) + bladder(130, 300, 46, wr=True) + bladder(380, 275, 76) + bladder(655, 250, 104) + ar(380, 180, 380, 105, '#7a3fb0', 6) + t(380, 92, 'first signal to the brain', 24, '#7a3fb0')
b += t(130, 470, 'nearly empty:|small and wrinkled', 24) + t(380, 470, 'about half full:|150 millilitres', 24) + t(655, 470, 'full: about|300 millilitres', 24) + el(190, 560, 9, 14, RED) + el(212, 560, 9, 14, RED) + t(232, 568, 'the ring of muscle, squeezed shut', 25, a='start')
o['expl.12'] = b
b = t(200, 50, 'going in time', 30) + t(600, 50, 'holding for many hours', 30) + bladder(200, 220, 105, open_=True) + bladder(600, 220, 105)
b += ''.join(rod(x, y, r) for x, y, r in ((170, 260, 20), (230, 290, 70), (200, 375, 90), (200, 440, 80))) + ar(200, 455, 200, 510, WATER, 7, 24) + ''.join(rod(x, y, r) for x, y, r in ((540, 200, 20), (575, 170, 60), (620, 190, 0), (660, 220, 40), (550, 245, 80), (595, 240, 10), (640, 260, 110), (575, 285, 30), (620, 295, 70), (600, 215, 130), (655, 180, 20), (525, 225, 100)))
o['expl.13'] = b + t(200, 545, 'The flow carries|the bacteria out.', 25) + t(600, 430, 'The ring is shut.|The bacteria multiply.', 25) + rod(480, 545) + t(505, 553, 'bacteria (not to scale)', 24, a='start')
b = t(400, 60, 'What colour is your urine?', 30)
for i, (c, s) in enumerate((('#fdf6c9', 'very|pale'), ('#f9e682', 'pale'), ('#e2a92a', 'like apple|juice'), ('#a8660f', 'brownish|yellow'))): b += rect(60 + i * 175, 130, 155, 190, c, 12) + t(137 + i * 175, 360, str(i + 1), 34) + t(137 + i * 175, 398, s, 25)
o['expl.15'] = b + thin(70, 470, 380, 470, GREEN, 7) + t(225, 515, 'you have enough water', 26, GREEN) + thin(420, 470, 730, 470, RED, 7) + t(575, 515, 'drink more', 26, RED)
RY = (110, 230, 350, 470)
def routes(n, wall=False):
    b = box(20, 255, 120, 90, 'stool', '#dcb78a') + ''.join(box(280, y - 32, 130, 64, s) for y, s in zip(RY, ('fingers', 'flies', 'fields', 'fluids'))) + box(510, 258, 100, 84, 'food', '#d5ecc4') + box(680, 258, 105, 84, 'mouth', '#f6b9c4')
    if n > 0: b += ''.join(ar(142, 285 + i * 11, 274, y) for i, y in enumerate(RY))
    if n > 1: b += ''.join(ar(414, y, 504, 278 + i * 15) for i, y in enumerate(RY)) + ar(614, 300, 674, 300) + path('M414,100 Q700,90 730,236', 'none', 5) + ar(727, 220, 732, 254) + path('M414,482 Q700,500 730,362', 'none', 5) + ar(727, 380, 732, 346)
    return b + (rect(196, 262, 18, 142, RED, 4) + t(120, 440, 'toilet', 28, RED) if wall else '')
o['expl.16'] = routes(2, True) + t(400, 42, 'How germs can get from stool to a mouth', 28) + t(400, 565, 'A toilet stops three routes. The one by fingers stays open.', 25)
b = t(200, 50, 'water only', 30) + t(600, 50, 'soap and rubbing', 30) + rect(30, 330, 340, 90, HAND, 6) + rect(430, 330, 340, 90, HAND, 6) + t(200, 388, 'skin', 27, '#fff').replace('#fff6e0', HAND) + t(600, 388, 'skin', 27, '#fff') + rect(30, 290, 340, 42, '#f3d65c', 10) + ''.join(germ(x, 311) for x in (75, 135, 200, 265, 325))
b += ''.join(drop(x, 245, 1.2) for x in (90, 160, 230)) + ar(265, 245, 350, 245, WATER, 7, 24) + t(200, 155, 'The water slides|over the oil.', 25)
for x, y in ((470, 235), (545, 285), (610, 215), (690, 265)): b += ''.join(thin(x + 27 * math.cos(k), y + 27 * math.sin(k), x + 40 * math.cos(k), y + 40 * math.sin(k), '#d06aa8', 5) for k in [i * math.pi / 5 for i in range(10)]) + circ(x, y, 26, '#f3d65c') + germ(x, y, 7)
o['expl.17'] = b + ar(700, 190, 775, 165, WATER, 7, 24) + t(585, 110, 'The oil breaks into drops,|and the water takes them away.', 24) + rect(60, 462, 40, 24, '#f3d65c', 6) + t(112, 483, 'oil', 25, a='start') + germ(210, 474) + t(235, 483, 'germ', 25, a='start') + thin(360, 474, 385, 474, '#d06aa8', 6) + t(398, 483, 'soap', 25, a='start') + t(400, 560, 'not to scale: germs and soap are far too small to see', 24)
b = rect(0, 250, 800, 350, '#a9794a', 0) + rect(0, 240, 800, 14, GREEN, 0) + rect(60, 90, 170, 150, '#f4ead2', 4) + poly([(45, 92), (145, 30), (245, 92)], RED) + rect(85, 120, 62, 120, '#8fbfd8', 3) + el(188, 232, 24, 9, '#fff') + tube('M188,244 L188,290 L330,320', 16, STEEL)
for x, c in ((330, '#7a5230'), (570, '#3a2716')): b += rect(x, 270, 180, 260, '#d9b184', 6) + rect(x + 14, 350 if x == 330 else 300, 152, 216 if x != 330 else 166, c, 4) + rect(x - 10, 244, 200, 24, STEEL, 4)
o['expl.18'] = b + t(420, 180, 'pit in use|now', 26) + t(660, 148, 'full pit, closed:|rests for about|two years', 26) + lead(150, 460, 270, 306, 'pipe', 'end').replace('x="142"', 'x="142"') + t(420, 440, 'fresh|waste', 26, '#fff') + t(660, 400, 'like soil|now', 26, '#fff') + t(400, 575, 'cut open below the ground', 24)
def plate(x, y): return circ(x, y, 58, '#fff') + el(x - 20, y - 15, 24, 18, '#e8c25a') + el(x + 22, y - 12, 20, 18, GREEN) + el(x, y + 24, 28, 16, '#8a5a3a')
def bottle(x, y, s=1, f=WATER): return g(rect(-26, -50, 52, 108, f, 12) + rect(-14, -72, 28, 24, STEEL, 4), x, y, s)
def soap(x, y, s=1): return g(rect(-42, -22, 84, 44, '#f4a6c4', 16) + circ(-34, -34, 9, '#fff') + circ(20, -36, 12, '#fff') + circ(44, -26, 7, '#fff'), x, y, s)
def foot(x, y): return path(f'M{x-20},{y-70} L{x+14},{y-70} L{x+16},{y-22} Q{x+62},{y-16} {x+62},{y} L{x-22},{y} Z', HAND)
def pot(x, y): return path(f'M{x-32},{y-40} Q{x-75},{y+10} {x-30},{y+50} L{x+30},{y+50} Q{x+75},{y+10} {x+32},{y-40} Z', '#c56a3c') + rect(x - 44, y - 56, 88, 16, STEEL, 6) + dot(x, y - 62, 8)
def shoe(x, y): return path(f'M{x-55},{y-35} L{x-15},{y-40} Q{x+10},{y-5} {x+60},{y} L{x+62},{y+22} L{x-55},{y+22} Z', WATER) + thin(x - 55, y + 22, x + 62, y + 22, '#fff', 8) + line([(x - 5, y - 24), (x + 8, y - 34)], 4)
b = ''
for i, (f, s) in enumerate(((plate, 'plant foods'), (lambda x, y: bottle(x, y + 8, .85), 'water'), (shoe, 'moving'), (lambda x, y: seat(x - 5, y + 5, .7), 'go in time'), (lambda x, y: rect(x - 60, y + 30, 120, 30, '#c58b50', 4) + foot(x - 32, y + 30) + foot(x + 18, y + 30), 'feet up, no hurry'), (soap, 'soap'), (pot, 'safe food|and water'))):
    x, y = ((110 + i * 193, 120) if i < 4 else (165 + (i - 4) * 235, 400)); b += f(x, y) + circ(x - 78, y - 62, 21, '#fff') + t(x - 78, y - 53, str(i + 1), 26) + t(x, y + 102, s, 25)
o['expl.20'] = b
b = rect(0, 0, 800, 250, '#cfe6f0', 0) + rect(0, 380, 800, 220, '#d8b98a', 0)
for x, w, h in ((20, 220, 250), (270, 200, 290), (500, 270, 240)):
    b += rect(x, 385 - h, w, h, '#c87f50', 2) + ''.join(thin(x + 4, y, x + w - 4, y, '#a8623a', 2) for y in range(int(385 - h) + 22, 380, 22)) + rect(x + w / 2 - 28, 290, 56, 95, '#5d3a24', 2)
b += poly([(0, 470), (800, 440), (800, 530), (0, 560)], '#b06a40') + poly([(0, 490), (800, 460), (800, 508), (0, 538)], '#6fa8bd')
for i in range(5): x = i * 98; b += poly([(x, 466 - x * .0375), (x + 92, 466 - (x + 92) * .0375), (x + 92, 560 - (x + 92) * .0375), (x, 562 - x * .0375)], '#cdb9a0')
o['expl.22'] = b + lead(600, 410, 640, 488, 'brick drain') + lead(80, 415, 150, 500, 'stone covers')
def leafp(x, y): return thin(x, y + 50, x, y - 50, GREEN, 7) + path(f'M{x},{y+20} Q{x-45},{y-5} {x-60},{y-35}', 'none', 7, GREEN) + path(f'M{x},{y+20} Q{x+45},{y-5} {x+60},{y-35}', 'none', 7, GREEN) + ''.join(el(x + d, y - 58, 8, 22, '#9c5a2c', d * 1.5) for d in (-18, 0, 18))
P = [(400, 100), (670, 250), (570, 470), (230, 470), (130, 250)]; b = ''
b += plate(*P[0]) + seat(P[1][0] - 5, P[1][1], .75) + rect(510, 420, 120, 90, '#5d3a24', 4) + rect(502, 406, 136, 18, STEEL, 4) + path('M170,500 Q190,425 230,420 Q275,425 292,500 Z', '#3a2716') + leafp(P[4][0], P[4][1])
for a, c in (((478, 118), (600, 175)), ((660, 335), (620, 395)), ((485, 470), (310, 470)), ((180, 410), (145, 330)), ((190, 185), (322, 120))): b += ar(*a, *c, RED, 8, 26)
o['expl.23'] = b + t(400, 195, 'food', 26) + t(715, 360, 'toilet', 26) + t(570, 548, 'a pit that rests|for two years', 25) + t(230, 548, 'dark, crumbly|soil', 25) + t(80, 345, 'ragi', 26)
o['hook'] = panel(40, 90, 340, 380) + panel(420, 90, 340, 380) + t(210, 150, 'one day', 30) + t(590, 150, 'another day', 30) + rect(105, 255, 210, 72, '#9a6a35', 36) + ''.join(circ(x, y, 22, '#5d3a18') for x, y in ((525, 270), (580, 300), (635, 262), (545, 335), (612, 345), (665, 318))) + t(210, 420, 'soft, easy to pass', 26) + t(590, 420, 'hard and dry, it hurts', 26) + t(400, 540, 'Why?', 36)
# ---- steps
def cup(x, y, f='#a9d8f0', s=1): return g(path('M-48,-50 L48,-50 L38,60 L-38,60 Z', '#fff') + path('M-45,-15 L45,-15 L38,60 L-38,60 Z', f), x, y, s)
b = t(400, 42, '100 millilitres of water in every cup', 28)
for r, sfx in enumerate(('', 'B')):
    for i, s in enumerate(('sugar', 'puffed rice', 'oats', 'isabgol')): b += cup(115 + i * 190, 145 + r * 260) + t(115 + i * 190, 245 + r * 260, f'{i+1}{sfx}', 30) + t(115 + i * 190, 280 + r * 260, s, 25)
o['setup.e1.0'] = b
def clock(x, y, r, wedge=0):
    b = circ(x, y, r, '#fff')
    if wedge: a = wedge / 60 * 2 * math.pi; b += path(f'M{x},{y} L{x},{y-r+6} A{r-6} {r-6} 0 0 1 {x+(r-6)*math.sin(a)},{y-(r-6)*math.cos(a)} Z', '#bfe3f5', 3)
    return b + ''.join(thin(x + (r - 14) * math.sin(k), y - (r - 14) * math.cos(k), x + (r - 5) * math.sin(k), y - (r - 5) * math.cos(k)) for k in [i * math.pi / 6 for i in range(12)])
def hand(x, y, rot=0, s=1): return g(rect(-170, -30, 130, 60, HAND, 20) + rect(-60, -42, 90, 84, HAND, 26) + rect(10, -40, 62, 24, HAND, 12) + rect(10, 16, 62, 24, HAND, 12), x, y, s, rot)
o['setup.e1.2'] = clock(165, 250, 115, 20) + t(165, 440, 'wait 20 minutes', 28) + g(cup(0, 0, '#cfd6dc', 1.7), 605, 260, 1, 24) + hand(462, 290, -5, .9) + t(600, 440, 'tip each cup a little', 28) + t(400, 540, 'Look after 5 minutes and after 15 minutes.', 27)
o['setup.e1.3'] = g(cup(0, 0, '#cfd6dc', 1.3), 250, 130, 1, 75) + path('M320,175 Q345,190 350,232', 'none', 12, '#9fc8dc') + path('M290,235 L470,235 Q455,310 380,312 Q305,310 290,235 Z', STEEL) + line([(470, 237), (600, 215)], 9) + ''.join(drop(x, y, .7) for x, y in ((350, 335), (380, 348), (410, 335))) + path('M295,375 L465,375 L455,545 L305,545 Z', '#fff') + path('M301,470 L459,470 L455,545 L305,545 Z', '#a9d8f0') + ''.join(thin(430, y, 456, y) for y in (400, 430, 460, 490, 520)) + t(660, 285, 'tea strainer:|drip for 1 minute', 25) + t(630, 440, 'measuring cup:|read the|millilitres', 25) + t(120, 260, 'pour in|all of it', 25)
o['setup.e1.4'] = t(400, 70, 'an example', 27) + box(60, 130, 260, 90, 'test 1:  80', size=30) + box(60, 260, 260, 90, 'test 2:  84', size=30) + t(470, 190, '80 + 84 = 164', 32, a='start') + t(470, 320, '164 ÷ 2 = 82', 32, a='start') + thin(120, 460, 680, 460) + ''.join(thin(x, 445, x, 475) + t(x, 515, n, 30) for x, n in ((180, '80'), (400, '82'), (620, '84'))) + dot(400, 460, 13, RED) + t(400, 420, 'the halfway number', 27, RED)
o['setup.e1.5'] = cup(190, 270, s=2) + rect(440, 190, 310, 160, WALL, 40) + rect(440, 218, 310, 104, LUMEN, 20) + el(590, 270, 80, 38, LI) + t(190, 450, 'a cup', 30) + t(595, 450, 'a piece of your gut', 30) + t(370, 300, '?', 90, RED) + t(400, 545, 'What is different?', 30)
def tissue(x, y, s='', f=''): return rect(x - 75, y - 75, 150, 150, '#fff', 4) + dashed([(x, y - 70), (x, y + 70)], '#c9ced8') + f + t(x, y + 110, s, 24)
def person(x, y, r, c): return path(f'M{x-r*1.7},{y+r*3.4} Q{x-r*1.7},{y+r*1.1} {x},{y+r*1.1} Q{x+r*1.7},{y+r*1.1} {x+r*1.7},{y+r*3.4} Z', c) + face(x, y, r, 'ok') 
def wash(ch, ad, title): return t(400, 44, title, 30) + person(210, 190, 42, '#f6c744') + person(590, 150, 54, '#6fb0a5') + t(210, 380, 'you', 28) + t(590, 380, 'grown-up', 28) + sum_(ch, 210) + sum_(ad, 590) + t(400, 575, 'Both rub for 20 seconds.', 26)
def sum_(k, x): return (drop(x, 440, 1.5) + t(x, 510, 'water only', 27)) if k == 'w' else (drop(x - 60, 440, 1.5) + soap(x + 30, 445, .9) + t(x, 510, 'soap and water', 27))
o['setup.e2.1'] = wash('w', 's', 'Round 1'); o['setup.e2.2'] = wash('s', 'w', 'Round 2: swap')
o['setup.e2.3'] = ''.join(tissue(110 + i * 193, 220, s) for i, s in enumerate(('round 1|water only', 'round 1|soap', 'round 2|water only', 'round 2|soap'))) + ar(120, 470, 680, 470, w=6, h=24) + t(130, 520, 'cleanest', 27) + t(670, 520, 'most brown', 27) + t(400, 60, 'Lay out your four tissues', 29)
def bubble(x, y, s): return rect(x, y, 215, 170, '#fffdf6', 26) + poly([(x + 60, y + 168), (x + 105, y + 168), (x + 62, y + 210)], '#fffdf6') + t(x + 107, y + 78, s, 28)
o['setup.e2.4'] = bubble(30, 110, 'What did|I think?') + bubble(292, 110, 'What did|I see?') + bubble(555, 110, 'Why did it|happen?') + face(400, 450, 70, 'ok')
b = rect(190, 50, 420, 500, TAN, 10) + t(400, 105, 'ATTA', 34) + rect(225, 140, 350, 370, '#fff', 4) + t(400, 180, 'in 100 grams', 25)
for i, s in enumerate(('energy', 'protein', 'sugar', 'dietary fibre', 'fat')): b += t(245, 235 + i * 60, s, 26, a='start') + t(555, 235 + i * 60, '... g' if i else '... kcal', 25, a='end') + thin(235, 252 + i * 60, 565, 252 + i * 60, '#c9ced8')
o['setup.a1.0'] = b + f'<rect x="230" y="380" width="340" height="52" rx="14" fill="none" stroke="{RED}" stroke-width="6"/>' + t(700, 415, 'find this|line', 27, RED)
o['setup.a1.2'] = rect(200, 50, 400, 500, '#fff', 6) + t(400, 110, 'My meal tomorrow', 30) + circ(400, 290, 125, '#fff') + circ(400, 290, 95, '#f7f4ec') + t(400, 300, '?', 60) + ''.join(thin(250, y, 550, y, '#9fb8d0') for y in (460, 500)) + g(rect(-9, -110, 18, 200, '#f6c744', 2) + poly([(-9, 90), (9, 90), (0, 118)], TAN), 660, 380, 1, 35)
o['setup.a2.0'] = t(400, 42, 'Six boxes and one more for food', 28).replace('Six boxes and one more for food', 'Your seven boxes') + routes(0)
o['setup.a2.1'] = t(400, 42, 'Start with these four arrows', 28) + routes(1) + t(400, 565, 'Which arrows come next?', 28)
o['setup.a2.2'] = box(60, 220, 170, 110, 'box', size=30) + box(570, 220, 170, 110, 'box', size=30) + ar(240, 275, 560, 275, w=7, h=26) + rect(385, 170, 30, 210, RED, 4) + t(400, 430, 'a wall: germs can\'t go this way', 28) + t(400, 130, 'write what the wall is', 28)
QS = ('water?', 'soap next to it?', 'clean?', 'light?', 'door closes and locks?', 'can everyone use it?')
def checklist(x, ticks): return rect(x, 40, 400, 520, '#fff', 8) + ''.join(rect(x + 28, 85 + i * 76, 42, 42, '#fff', 5) + t(x + 90, 115 + i * 76, s, 26, a='start') + (path(f'M{x+36},{106+i*76} l12,14 l22,-34', 'none', 7, GREEN) if i in ticks else '') for i, s in enumerate(QS))
o['setup.a3.0'] = checklist(200, ())
o['setup.a3.1'] = checklist(30, (0, 3)) + rect(520, 60, 210, 490, '#c58b50', 4) + rect(690, 200, 26, 50, STEEL, 4) + t(625, 190, 'latch', 26) + dashed([(460, 380), (780, 380)], RED, 5) + t(625, 425, 'eyes of a|small child', 26, '#fff')
o['setup.a3.2'] = line([(480, 130), (480, 90), (330, 90), (330, 420)], 22, 'stroke="#9aa3b2"') + rect(455, 125, 50, 30, '#9aa3b2', 4) + rect(435, 60, 90, 22, '#9aa3b2', 6) + path('M380,330 L720,330 Q700,450 550,455 Q400,450 380,330 Z', '#fff') + el(210, 400, 90, 18, STEEL) + soap(210, 370) + ar(205, 215, 205, 310, RED, 7, 24) + t(205, 190, 'soap, next|to the tap', 27).replace('y="190"', 'y="160"').replace('y="224"', 'y="192"') + t(400, 540, 'one small thing that helps', 27)
o['setup.a4.0'] = rect(230, 50, 340, 490, '#f7dc8c', 10) + t(400, 125, 'ORS', 50) + rect(255, 170, 290, 340, '#fff', 4) + t(400, 215, 'How to use', 27) + ''.join(thin(280, y, 520, y, '#c9ced8') for y in (250, 275, 375, 400)) + t(400, 325, 'water: ... ml', 29) + t(400, 455, 'keep for: ... hours', 27) + ''.join(f'<rect x="268" y="{y}" width="264" height="50" rx="14" fill="none" stroke="{RED}" stroke-width="5"/>' for y in (290, 420)) + t(680, 330, 'find these|two numbers', 25, RED) + t(115, 300, 'ml means|millilitres', 25)
o['setup.a4.2'] = rect(60, 400, 680, 26, '#a9794a', 3) + rect(130, 200, 190, 200, '#f7dc8c', 6) + t(225, 295, 'ORS', 44) + t(225, 340, 'check the date', 23) + rect(480, 130, 150, 270, '#3c4358', 20) + rect(496, 155, 118, 195, '#dff1f8', 4) + circ(555, 374, 11, '#fff') + t(555, 235, 'doctor', 27) + t(555, 275, '. . .', 30) + t(400, 500, 'When would you use the packet?|When would you also call a doctor?', 27)
def sock(x, y, s=1, rot=0): return g(path('M-250,-48 L180,-58 Q250,-52 250,0 Q250,52 180,58 L-250,48 Z', '#8fb8e0') + ''.join(thin(k, -49, k, 49, '#fff', 7) for k in (-225, -205)) , x, y, s, rot)
def pinch(x, y, up=True): d = -1 if up else 1; return g(rect(-20, -150, 40, 130, HAND, 20) + rect(-13, -52, 26, 30, '#e5b795', 10), x, y, 1, 0 if up else 180)
SQ = 'M-250,-48 L95,-54 Q128,-54 135,-16 Q142,-50 190,-50 Q245,-46 245,0 Q245,46 190,50 Q142,50 135,16 Q128,54 95,54 L-250,48 Z'
def sockb(ballx, px): return path(f'M{-250},-46 L{ballx-70},-50 Q{ballx},-72 {ballx+62},-44 Q{px-4},-34 {px},-12 Q{px+6},-44 {px+40},-44 L225,-42 Q250,-36 250,0 Q250,36 225,42 L{px+40},44 Q{px+6},44 {px},12 Q{px-4},34 {ballx+62},44 Q{ballx},72 {ballx-70},50 L-250,46 Z', '#8fb8e0') + f'<circle cx="{ballx}" cy="0" r="44" fill="{TAN}" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>' + ''.join(thin(k, -45, k, 45, '#fff', 7) for k in (-228, -208))
o['setup.a5.0'] = g(sockb(90, 168), 400, 290, 1.25) + pinch(610, 268) + pinch(610, 312, False) + t(140, 190, 'open end', 27) + t(505, 190, 'ball inside', 27) + t(715, 400, 'toe', 27) + t(400, 540, 'Put your fingers just behind the ball.', 28) + t(690, 90, 'fingers', 27)
o['setup.a5.1'] = g(sockb(90, 168), 330, 300, 1, 90) + g(pinch(0, -14) , 346, 468, .8, -90) + g(pinch(0, -14), 314, 468, .8, 90) + lead(480, 70, 375, 70, 'open end at the top', size=27) + lead(480, 385, 375, 390, 'ball', size=27) + lead(480, 545, 360, 535, 'toe at the bottom', size=27) + t(600, 230, 'Can the ball|climb?', 32, RED) + t(560, 480, 'fingers below|the ball', 26)
o['setup.a5.2'] = rect(110, 210, 560, 130, TAN, 6) + el(670, 275, 24, 65, '#8a6a3a') + f'<circle cx="400" cy="275" r="56" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-dasharray="10 7"/>' + pinch(500, 210) + pinch(500, 340, False) + t(220, 180, 'stiff paper tube', 28) + t(380, 180, 'ball inside', 26).replace('x="380"', 'x="400"').replace('y="180"', 'y="395"') + t(400, 560, 'Press behind the ball. Does it move?', 29)
def balloon(x, y, r, c=RED): return path(f'M{x-12},{y+r+46} L{x+12},{y+r+46} L{x+7},{y+r-4} L{x-7},{y+r-4} Z', c) + el(x, y, r, r * 1.08, c) + el(x - r * .35, y - r * .4, r * .12, r * .24, '#f7b0a6', 25).replace('class="o"', '')
def nip(x, y): return rect(x - 135, y - 17, 125, 34, HAND, 17) + rect(x + 10, y - 17, 125, 34, HAND, 17)
o['setup.a6.0'] = path('M200,205 Q158,215 168,290 Q174,330 192,345 L186,392 L214,392 L208,345 Q226,330 232,290 Q242,215 200,205 Z', RED) + t(200, 460, 'empty', 29) + ar(300, 300, 400, 300, w=7, h=24) + balloon(580, 250, 100) + nip(580, 365) + t(580, 460, 'as big as an orange', 29) + t(580, 510, 'two fingers pinch the neck', 25)
o['setup.a6.1'] = balloon(400, 220, 110) + rect(225, 328, 140, 34, HAND, 17) + rect(435, 328, 140, 34, HAND, 17) + ''.join(ar(400 + d, 395, 400 + 2.4 * d, 470, WATER, 6) for d in (-22, 0, 22)) + t(600, 430, 'air comes out', 28) + t(400, 545, 'Open your fingers a tiny bit, then pinch again.', 28)
o['setup.a6.2'] = balloon(330, 240, 170) + nip(330, 428) + t(630, 200, 'as big as a|small melon', 29) + t(630, 340, 'count:|1, 2, 3 ... 30', 29, RED) + t(400, 550, 'Is it harder to hold shut now?', 29)
def diary(full): 
    b = ''
    for r, n in enumerate(('', 'morning', 'midday', 'evening', 'tumblers')):
        for c in range(4): b += rect(60 + c * 170, 70 + r * 84, 170, 84, '#dfe9f6' if r == 0 or c == 0 else '#fff', 0)
        b += t(145, 122 + r * 84, n, 27)
    for c in range(3): b += t(315 + c * 170, 122, f'day {c+1}', 28)
    return b + ''.join(t(315, 124 + r * 84, v, 32, '#2f6fb0') for r, v in enumerate(('3', '2', '2', '6'), 1))
o['setup.p1.1'] = diary(0) + t(400, 545, 'day 1 is filled in as an example', 27)
o['setup.p1.2'] = ''.join(rect(70 + i * 235, 80, 190, 300, '#fff', 8) + t(165 + i * 235, 130, f'day {i+1}', 30) + t(165 + i * 235, 270, '?', 70, '#2f6fb0') for i in range(3)) + t(400, 460, 'Which day was the palest?|Which day was the darkest?|What did you drink and do that day?', 28)
def mug(x, y, s=1): return g(path('M-45,-50 L45,-50 L38,55 L-38,55 Z', STEEL) + path('M45,-30 Q85,-25 42,30', 'none', 8), x, y, s)
def bucket(x, y, s=1): return g(path('M-85,-70 L85,-70 L62,85 L-62,85 Z', '#5b9bd5') + el(0, -70, 85, 18, '#dff1f8'), x, y, s)
def hands(x, y): return rect(x - 150, y - 18, 130, 40, HAND, 18) + rect(x - 60, y - 30, 120, 34, HAND, 16) + rect(x - 60, y + 4, 120, 34, '#a56b44', 16) + rect(x + 20, y - 18, 130, 40, HAND, 18)
o['setup.ch1.0'] = bottle(130, 280, 2) + t(130, 450, '1 litre', 30) + mug(330, 320, 1.3) + t(330, 450, 'mug', 30) + bucket(530, 290, 1.2) + t(530, 450, 'bucket', 30) + soap(705, 340, 1.1) + t(705, 450, 'soap', 30)
o['setup.ch1.1'] = g(mug(0, 0, 1.3), 330, 120, 1, 62) + path('M385,150 Q405,170 405,255', 'none', 14, '#7fc0e4') + hands(400, 285) + bucket(400, 470, 1.2) + soap(660, 490) + el(660, 520, 70, 12, STEEL) + t(620, 110, 'one pours,|then stops', 28) + t(660, 300, 'the other|washes', 28)
b = thin(110, 60, 690, 60, '#8a5a2b', 16) + line([(330, 60), (365, 168)], 5) + g(rect(-120, -45, 200, 90, '#a9d8f0', 20) + path('M78,-28 L112,-16 L112,16 L78,28 Z', STEEL), 400, 220, 1, 28) + path('M503,268 Q520,330 520,385', 'none', 7, '#5fb0dc') + hands(520, 405) + bucket(520, 520, .65)
o['setup.ch1.2'] = b + lead(620, 220, 506, 268, 'tiny hole|in the cap', size=26) + t(230, 130, 'string', 27) + t(190, 300, 'bottle that|tips', 27)
b = ''
for r, n in enumerate(('', 'How clean is the tissue?', 'How much water is left?', 'Can a child do it alone?', 'Where is the soap?')): b += ''.join(rect(x, 70 + r * 92, w, 92, '#dfe9f6' if r == 0 or x == 40 else '#fff', 0) for x, w in ((40, 380), (420, 170), (590, 170))) + t(230, 125 + r * 92, n, 26)
o['setup.ch1.3'] = b + t(505, 125, 'design 1', 27) + t(675, 125, 'design 2', 27)
def card(x, y, s, c='#fff', w=112): return rect(x - w / 2, y - 75, w, 150, c, 10) + t(x, y - 8 if '|' in s else y + 8, s, 23)
FC = '#fdf3dc'; DC = '#dff1f8'
H = (('ragi|mudde|★★★', FC), ('dal|★★', FC), ('idli|★', FC), ('water', DC), ('butter-|milk', DC), ('egg|0', FC))
hnd = ''.join(card(80 + i * 128, 465, s, c).replace('stroke-width:0', 'stroke-width:0') for i, (s, c) in enumerate(H))
o['setup.g1.1'] = card(300, 180, '', '#5b9bd5') + card(308, 174, '', '#5b9bd5') + card(500, 180, 'maida|biscuits|0') + t(300, 70, 'take one', 27) + t(500, 70, 'put one down', 27) + t(120, 190, 'draw pile', 26) + t(680, 190, 'discard pile', 26) + hnd + t(400, 360, 'your 6 cards (only you can see them)', 27)
o['setup.g1.2'] = g(hnd, 0, -300) + t(400, 310, 'stars: 3 + 2 + 1 = 6', 30) + t(400, 360, 'drinks: 2', 30) + t(400, 440, '6 stars, but only 2 drinks:|a Nearly Day, 3 points', 30, RED) + t(400, 560, 'one more drink would make a Soft Day', 27)
# ---- things needed
def paper(x, y): return rect(x - 42, y - 55, 84, 110, '#fff', 3) + ''.join(thin(x - 28, y + k, x + 28, y + k, '#9fb8d0') for k in (-30, -10, 10, 30))
def pencil(x, y, c='#f6c744'): return g(rect(-8, -60, 16, 100, c, 2) + poly([(-8, 40), (8, 40), (0, 62)], TAN), x, y, 1, 40)
def bowl(x, y, c): return path(f'M{x-58},{y} Q{x},{y-42} {x+58},{y} Z', c) + path(f'M{x-62},{y} L{x+62},{y} Q{x+50},{y+48} {x},{y+48} Q{x-50},{y+48} {x-62},{y} Z', STEEL)
def spoon(x, y): return g(el(0, -38, 20, 27, STEEL) + rect(-5, -12, 10, 75, STEEL, 4), x, y, 1, 35)
def strainer(x, y): return path(f'M{x-45},{y-15} L{x+35},{y-15} Q{x+28},{y+32} {x-5},{y+32} Q{x-38},{y+32} {x-45},{y-15} Z', STEEL) + line([(x + 35, y - 14), (x + 75, y - 30)], 7)
def measure(x, y): return path(f'M{x-42},{y-50} L{x+42},{y-50} L{x+36},{y+52} L{x-36},{y+52} Z', '#fff') + ''.join(thin(x + 15, y + k, x + 36, y + k) for k in (-25, -5, 15, 35)) + path(f'M{x-42},{y-30} Q{x-80},{y-20} {x-38},{y+25}', 'none', 7)
def sheet(L):
    n = len(L); cols = 4 if n > 6 else 3 if n > 2 else 2; rows = -(-n // cols); b = ''
    for i, (f, s) in enumerate(L): x = 800 / cols * (i % cols + .5); y = 600 / rows * (i // cols + .5); b += f(x, y - 32) + t(x, y + 62, s, 24)
    return b
def jug(x, y): return path(f'M{x-42},{y-50} L{x+42},{y-50} L{x+36},{y+52} L{x-36},{y+52} Z', '#a9d8f0') + path(f'M{x+42},{y-30} Q{x+80},{y-20} {x+38},{y+25}', 'none', 7)
def tis(x, y): return ''.join(rect(x - 45 + k * 8, y - 40 + k * 8, 76, 70, '#fff', 3) for k in range(4))
def packet(x, y): return ''.join(rect(x - 75 + (k % 3) * 52, y - 55 + (k // 3) * 56, 46, 52, c, 3) for k, c in enumerate(('#e0b04a', '#d9622b', '#4aa3df', '#5fa845', '#8a5ab0', '#f28c28')))
def ruler(x, y): return g(rect(-75, -14, 150, 28, '#f6c744', 2) + ''.join(thin(k, -14, k, -2) for k in range(-60, 70, 15)), x, y, 1, -15)
o['flow.e1'] = sheet(((measure, 'measuring cup'), (lambda x, y: cup(x - 30, y, '#fff', .7) + cup(x + 30, y + 8, '#fff', .7), '8 small cups'), (strainer, 'tea strainer'), (spoon, 'spoon'), (lambda x, y: bowl(x, y, '#fff'), 'sugar'), (lambda x, y: bowl(x, y, '#f6ead0'), 'puffed rice'), (lambda x, y: bowl(x, y, '#d9b57c'), 'oats'), (lambda x, y: bowl(x, y, '#e6d3b8'), 'isabgol'), (lambda x, y: clock(x, y, 48), 'timer'), (lambda x, y: pencil(x, y, '#3c4358'), 'marker'), (lambda x, y: ''.join(rect(x - 48 + k * 9, y - 30 + k * 9, 70, 32, '#fff', 3) for k in range(4)), '8 labels'), (lambda x, y: paper(x - 10, y) + pencil(x + 45, y), 'paper, pencil')))
o['flow.e2'] = sheet(((lambda x, y: bottle(x, y + 10, .8, '#f3d65c'), 'cooking oil'), (lambda x, y: bowl(x, y, '#6b3f22'), 'cocoa or coffee'), (soap, 'bar of soap'), (jug, 'jug of water'), (tis, '4 white tissues'), (lambda x, y: paper(x - 10, y) + pencil(x + 45, y), 'paper, pencil'), (lambda x, y: clock(x, y, 48), 'clock')))
o['flow.a1'] = sheet(((packet, '6 food packets'), (lambda x, y: paper(x - 10, y) + pencil(x + 45, y), 'paper and pencil'), (ruler, 'ruler')))
o['flow.a5'] = sheet(((lambda x, y: sock(x, y, .42), 'a long sock'), (lambda x, y: circ(x, y, 34, TAN), 'ball of dough'), (lambda x, y: rect(x - 95, y - 30, 180, 60, '#c9a26a', 4) + el(x + 85, y, 11, 30, '#8a6a3a'), 'stiff paper tube')))
o['flow.p1'] = sheet(((paper, 'paper'), (lambda x, y: pencil(x - 45, y, '#f6d84a') + pencil(x, y, '#f28c28') + pencil(x + 45, y, '#8a5a2b'), 'yellow, orange, brown'), (pencil, 'pencil'), (lambda x, y: mug(x, y).replace('M45,-30 Q85,-25 42,30', 'M0,0'), 'tumbler')))
o['flow.ch1'] = sheet(((bottle, 'empty bottle'), (jug, 'jug or mug'), (lambda x, y: bucket(x, y, .7), 'bucket'), (lambda x, y: soap(x, y) + el(x, y + 28, 60, 10, STEEL), 'soap on a dish'), (lambda x, y: circ(x, y, 32, '#e0b04a') + path(f'M{x+30},{y+10} q30,30 55,5', 'none', 5), 'string, 1 metre'), (lambda x, y: bowl(x, y, '#6b3f22'), 'cocoa, a little oil'), (tis, 'white tissues'), (measure, 'measuring jug')))
# ---- flashcards
o['term.0'] = g(torso() + food(), 400, 330, 1.08) + lead(190, 110, 392, 120, 'mouth', 'end', 28) + lead(600, 330, 490, 350, 'the gut', size=28) + lead(590, 585, 404, 560, 'anus', size=28)
o['term.6'] = g(torso() + gullet() + liver() + small() + large() + stomach(), 400, 330, 1.08) + lead(170, 250, 320, 255, 'liver', 'end', 27) + lead(600, 240, 462, 265, 'stomach', size=27) + lead(600, 390, 488, 390, 'large|intestine', size=27) + lead(200, 440, 380, 408, 'small|intestine', 'end', 27)
o['term.7'] = g(torso() + kid() + ureter() + blad0(), 400, 330, 1.08) + lead(600, 320, 470, 325, 'kidney', size=28) + lead(600, 490, 430, 490, 'bladder', size=28)
o['term.8'] = g(torso() + small('#f6dcc0') + large(), 400, 330, 1.08) + lead(600, 360, 488, 370, 'large|intestine', size=28)
o['term.11'] = g(torso() + kid() + ureter() + blad0(), 400, 330, 1.08) + lead(600, 490, 430, 490, 'bladder', size=30)
o['term.46'] = g(torso() + small() + large(), 400, 330, 1.08) + lead(600, 360, 488, 370, 'large|intestine', size=28) + lead(190, 440, 380, 408, 'small|intestine', 'end', 28)
o['term.4'] = seat(400, 290, 2.6) + t(400, 575, 'passing stool', 30)
random.seed(4)
o['term.20'] = g(el(0, 0, 130, 62, STEEL) + rect(120, -14, 300, 28, STEEL, 12), 230, 260, 1, 0) + ''.join(el(230 + random.uniform(-90, 90), 245 + random.uniform(-30, 22), 17, 8, '#eadbc0', random.randint(0, 180)).replace('class="o"', f'stroke="#b89f78" stroke-width="2"') for _ in range(90)) + t(230, 380, 'dry husk', 29) + ''.join(el(x, y, 20, 11, '#9c6b45', r) for x, y, r in ((520, 440, 20), (570, 420, -15), (610, 455, 40), (560, 470, 0))) + t(565, 530, 'the seeds, without the husk', 27)
o['term.21'] = grain(360, 290, 1.9) + lead(570, 180, 446, 200, 'brown coat', size=28) + lead(570, 340, 390, 330, 'white inside', size=28) + t(360, 570, 'a wheat grain, cut in half', 28)
b = ''
for i in range(14): x, y = 105 + i % 7 * 85, 130 + i // 7 * 150; b += rect(x, y, 80, 130, '#fff', 4) + (path(f'M{x+20},{y+66} l16,20 l28,-46', 'none', 9, GREEN) if i % 2 == 0 else '')
o['term.27'] = b + t(400, 80, 'two weeks', 30) + t(400, 480, 'A tick: soft stool, without pain.|Every second day is regular too.', 28)
o['term.41'] = bottle(210, 330, 2.6, '#fdf6ea') + t(210, 540, 'a drink', 29) + circ(560, 290, 170, '#fdf6ea') + thin(262, 300, 400, 230) + thin(262, 360, 420, 385) + ''.join(rod(560 + math.cos(k) * r, 290 + math.sin(k) * r, k * 70) for k, r in [(i * 1.3, 25 + i * 7.5) for i in range(16)]) + t(560, 510, 'live bacteria in the drink,|magnified', 28)
o['term.48'] = rect(0, 470, 800, 130, '#d8b98a', 0) + bucket(230, 380, 1.15) + mug(430, 420, .95) + rect(560, 400, 150, 72, '#a9794a', 4) + soap(635, 372) + t(230, 530, 'water', 29) + t(430, 530, 'mug', 29) + t(635, 530, 'soap', 29)
o['summary'] = mug(150, 300, 1.9).replace('M45,-30 Q85,-25 42,30', 'M0,0') + t(150, 460, 'water', 30) + grain(360, 290, .9) + t(360, 460, 'fibre', 30) + g(torso() + small() + large(), 620, 320, .95)

def sp(x, y, f, s=1): return g(rect(18, -6, 96, 12, STEEL, 5) + el(0, 0, 32, 15, STEEL) + el(0, -6, 26, 11, f), x, y, s, -32)
b = ''
for k, (n, a, f) in enumerate((('sugar', '1 level|teaspoon', '#ffffff'), ('puffed rice', '1|tablespoon', '#f6ecd0'), ('oats', '1|tablespoon', '#dcb277'), ('isabgol', '1 level|teaspoon', '#d9b9a0'))):
    x = 104 + k * 197; s = .72 if 'tea' in a else 1
    b += t(x, 44, n, 27) + t(x, 82, a, 24) + sp(x - 24, 190, f, s) + ''.join(dot(x - 22 + d, 218 + e, 4, f) + f'<circle cx="{x-22+d}" cy="{218+e}" r="4" fill="none" stroke="{INK}" stroke-width="1.5"/>' for d, e in ((-7, 0), (6, 10), (-3, 22)))
    b += ''.join(cup(x + d, 312, s=.84) + t(x + d, 400, m, 25) for d, m in ((-44, str(k + 1)), (46, f'{k + 1}B')))
b += g(cup(0, 0, s=1) + rect(6, -72, 12, 104, STEEL, 5) + path('M-40,-10 Q0,14 40,-10', 'none', 4, WATER), 250, 522) + path('M200,448 Q150,490 186,530', 'none', 6, RED) + poly([(196, 542), (172, 530), (194, 516)], RED)
o['setup.e1.1'] = b + t(360, 500, 'stir each cup|for 10 seconds', 29, a='start')
b = t(400, 50, 'Inside a slice of carrot', 31) + path('M70,215 Q190,170 240,262 Q190,420 120,500 Q40,350 70,215Z', '#f28c28') + ''.join(thin(x, y, x + 34, y + 6, '#b8601a', 4) for x, y in ((84, 290), (120, 350), (96, 410))) + ''.join(thin(140, 205, x, 105, GREEN, 9) for x in (95, 140, 190))
b += el(178, 300, 40, 40, '#f9b25e') + thin(206, 272, 372, 150) + thin(206, 328, 372, 452) + '<clipPath id="sl"><circle cx="490" cy="300" r="186"/></clipPath><g clip-path="url(#sl)"><rect x="300" y="100" width="400" height="400" fill="#b8601a"/>'
b += ''.join(rect(300 + i * 96 - (j % 2) * 48, 112 + j * 78, 82, 64, '#fbc27c', 14, 'style="stroke-width:2"') for i in range(6) for j in range(5)) + f'</g><circle cx="490" cy="300" r="186" fill="none" stroke="{INK}" stroke-width="6"/>'
o['expl.4'] = b + thin(700, 150, 629, 222) + dot(629, 222, 6) + t(712, 90, 'cell wall:|fibre', 27) + thin(712, 396, 560, 300) + dot(560, 300, 6) + t(728, 430, 'one cell', 27) + t(130, 548, 'carrot', 27) + t(490, 548, 'plant cells, much bigger', 27)
b = t(400, 56, 'Gel: soft, wobbly, full of water', 31) + el(400, 455, 250, 36, STEEL) + path('M250,448 C236,330 262,226 330,206 C380,190 440,192 486,210 C548,232 560,340 550,448 Q400,486 250,448Z', '#a7e0c4') + path('M284,400 C276,320 292,254 336,236', 'none', 10, '#e6fbf1')
b += ''.join(drop(x, y, 1.1) for x, y in ((350, 310), (430, 270), (480, 350), (390, 395), (330, 420), (495, 420))) + ''.join(path(f'M{400+m*a},{y} q{m*18},34 0,68 q{-m*18},34 0,68', 'none', 5, RED) for m in (-1, 1) for a, y in ((196, 240), (232, 262)))
o['term.19'] = b + t(690, 340, 'it|wobbles', 27) + t(400, 556, 'The drops show the water held inside.', 27)
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))

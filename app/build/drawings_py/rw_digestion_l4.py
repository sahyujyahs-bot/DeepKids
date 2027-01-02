"""The pictures of sci.body.digestion.L4: cards, flashcards, steps, worksheets and the things needed.
python3 app/build/drawings_py/rw_digestion_l4.py <out dir>   writes <key>.svg (render_svg.js, then add_drawing.py).
The helpers, the body and the colours are those of rw_digestion_l5.py: yellow beads = sugar units, blue squares = amino acids, orange = fat, green = fibre."""
import sys, tempfile
OUT = sys.argv[1]; sys.argv[1] = tempfile.mkdtemp()
import rw_digestion_l5 as D
from rw_digestion_l5 import *
D.O = OUT
save, words = D.save, D.words
HEAD = 'M250,120 C330,60 520,70 560,190 C590,290 560,340 556,400 L560,540 L360,540 L350,470 C320,478 270,480 262,452 L262,420 L244,400 L258,384 L254,360 C236,350 226,340 232,326 L256,280 C240,230 220,170 250,120Z'
LARGE = 'M316,520 L316,424 L484,424 L484,510 L440,540 L400,540 L400,590'
SMALL = 'M384,372 C350,392 350,404 360,446 L444,446 L444,466 L350,466 L350,486 L446,486 L446,506 L330,506'
STOM = 'M392,262 C410,262 420,250 446,250 C500,250 512,330 470,362 C445,382 410,380 388,372 L384,352 C410,352 420,340 412,318 C400,300 388,290 392,262Z'
GUT = '#e9a070'
def gut(pipe='#eee3d6', st='#eee3d6', sm='#eee3d6', lg='#eee3d6'): return tube('M400,126 L400,270', 14, pipe) + path(STOM, st) + tube(LARGE, 24, lg) + tube(SMALL, 12, sm)
def qm(x, y, s=70): return D.q(x, y, s)
def box(x, y, w, h, f='#fdf3dd'): return rect(x, y, w, h, f, 12)
def tag_(x, y, n): return circ(x, y, 21, INK) + big(x, y + 9, str(n), 26, WHITE)

# ---------------------------------------------------------------- opening
def whole(x, y, s=1):  # a standing child, arms out
    return g(tube('M0,60 L-120,150', 34, SKIN) + tube('M0,60 L120,150', 34, SKIN) + tube('M-26,210 L-34,370', 38, SKIN) + tube('M26,210 L34,370', 38, SKIN) + rect(-56, 40, 112, 190, '#f3c775', 30) + face(0, -20, 54) + path('M-14,4 Q0,14 14,4', w=4), x, y, s)
b = whole(400, 175) + el(412, 300, 40, 30, DEEP) + el(412, 300, 24, 12, WHITE)
b += words(190, 190, ['an idli in', 'the stomach'], 27) + lead(276, 214, 388, 300)
b += arrow(440, 285, 505, 318, 7, RED) + arrow(405, 345, 426, 480, 7, RED) + arrow(425, 268, 418, 196, 7, RED) + qm(560, 320, 52) + big(640, 350, 'fingers?', 27) + qm(490, 500, 52) + big(560, 500, 'legs?', 27) + qm(500, 200, 52) + big(580, 195, 'brain?', 27)
save('hook', 'How does it get there?', b)
def bent(x=0, y=0, s=1, skin=body):  # a child bending forward: hip high on the left, head low on the right
    return g(tube('M300,350 L290,540', 44, skin) + tube('M330,350 L330,540', 44, skin) + tube('M470,440 L500,532', 26, skin) + tube('M320,340 L450,418', 92, skin) + circ(530, 468, 50, skin) + path('M548,500 l22,-6', w=5), x, y, s)
bag = lambda x, y, s=1: g(path('M-26,-22 C6,-40 40,-16 30,14 C18,36 -18,32 -28,14Z', DEEP), x, y, s)
bed = lambda x, y: rect(x, y, 250, 40, '#9a7bd0', 10) + rect(x + 15, y + 40, 24, 30, WOOD, 2) + rect(x + 210, y + 40, 24, 30, WOOD, 2)
b = D.table(540) + bed(480, 480) + bent() + bag(375, 372, 1.2) + dot(556, 498, 9, RED) + dashed([(40, 372), (760, 372)]) + qm(470, 340) + big(150, 350, 'stomach', 28) + lead(210, 340, 362, 366) + big(680, 420, 'mouth', 28) + lead(660, 430, 566, 494)
save('summary', 'Can you swallow like this?', b)

# ---------------------------------------------------------------- cards
def idli(x, y, s=1): return g(path('M-60,0 C-50,-34 50,-34 60,0 C50,26 -50,26 -60,0Z', WHITE) + ''.join(dot(k * 18, -6 + (k % 2) * 8, 2.5, GREY) for k in range(-2, 3)), x, y, s)
b = f'<rect x="40" y="200" width="720" height="170" fill="{PINK}"/><rect x="38" y="224" width="724" height="122" fill="#fffaf0"/>' + ''.join(line([(40, y), (760, y)], 3) for y in (200, 224, 346, 370)) + idli(230, 290) + idli(400, 282, .8) + idli(540, 296, .6)
b += big(400, 150, 'inside the gut: pieces of idli', 28) + big(40, 180, 'mouth end', 25, INK, 'start') + big(760, 180, 'other end', 25, INK, 'end') + big(620, 420, 'the wall, made of cells', 26) + lead(600, 396, 560, 360) + rect(0, 450, 800, 74, '#f3a59c', 0) + big(400, 496, 'blood, on its way to every part of you', 28) + arrow(300, 385, 300, 446, 7, RED) + big(280, 420, 'how?', 27, RED, 'end')
save('expl.0.0', 'The idli is still inside a tube', b)
b = big(40, 120, 'Starch (rice, idli, roti)', 28, INK, 'start') + beads(70, 170, 12) + big(40, 222, 'yellow: sugar units, hundreds or thousands in a row', 25, TEAL, 'start')
b += big(40, 295, 'Protein (dal, egg, paneer)', 28, INK, 'start') + beads(70, 345, 12, 'half', AMI, sq=True) + big(40, 397, 'blue: amino acids, often hundreds in a row', 25, TEAL, 'start')
b += big(40, 470, 'Fat (ghee, oil)', 28, INK, 'start') + fat(330, 510, .95) + words(600, 490, ['three long tails', 'on one small piece'], 25, TEAL)
save('expl.0.1', 'Big molecules in your food', b)
b = f'<rect x="0" y="440" width="800" height="160" fill="#f9d0cc"/>' + big(40, 110, 'in the gut', 27, INK, 'start') + big(40, 560, 'in the blood', 27, RED, 'start')
for k in range(5): b += rect(8 + k * 158, 300, 150, 130, PINK, 14) + circ(50 + k * 158, 372, 22, DEEP)
b += beads(60, 175, 7) + words(590, 165, ['a whole chain', "can't get in"], 27, RED) + ''.join(circ(x, y, 14, SUG) for x, y in ((140, 256), (270, 268), (560, 262), (118, 350), (432, 372), (752, 330), (280, 490), (440, 500), (600, 484), (430, 262))) + ''.join(arrow(x, 285, x, 330, 5) for x in (272, 592)) + ''.join(arrow(x, 410, x, 466, 5) for x in (116, 748))
b += big(590, 560, 'single sugar units', 27) + lead(540, 532, 455, 506) + lead(680, 250, 640, 300) + big(700, 240, 'a cell', 26)
save('expl.0.2', 'Only single units get through', b)
b = lump(150, 250, 105) + beads(78, 250, 5, gap=36, r=13) + arrow(280, 250, 380, 250, 8) + big(330, 215, 'crush', 27, RED)
for x, y in ((470, 170), (630, 150), (500, 300), (670, 290), (580, 400)): b += lump(x, y, 62) + beads(x - 44, y, 4, gap=29, r=10)
b += words(400, 500, ['The lumps are small now, but the chains inside', 'are as long as they were before.'], 27)
save('expl.1.0', 'Breaking by force', b)
b = tag_(50, 130, 1) + beads(130, 180, 9) + enz(264, 158, 'tri', s=.62) + words(680, 150, ['the enzyme', 'holds on'], 26) + dashed([(30, 232), (770, 232)])
b += tag_(50, 280, 2) + beads(110, 352, 3) + beads(310, 352, 6) + enz(264, 318, 'tri', s=.62) + words(700, 300, ['one join', 'is cut'], 26) + dashed([(30, 395), (770, 395)])
b += tag_(50, 440, 3) + ''.join(circ(130 + k * 68, 480, 19, SUG) for k in range(9)) + big(400, 550, 'after many cuts: single sugar units', 27)
save('expl.1.1', 'An enzyme cutting a starch chain', b)
def labels(L, fs=26): return ''.join(big(x, y + 8, s, fs, INK, a) + (lead(x + (8 if a == 'end' else -8), y, tx, ty) if tx else '') for x, y, s, tx, ty, a in L)
b = torso() + organs() + labels([(210, 110, 'mouth', 392, 126, 'end'), (210, 200, 'oesophagus', 396, 200, 'end'), (210, 232, '(food pipe)', 0, 0, 'end'), (210, 300, 'liver', 300, 296, 'end'), (210, 400, 'pancreas', 395, 394, 'end'), (600, 300, 'stomach', 470, 300, 'start'), (600, 395, 'large', 486, 430, 'start'), (600, 427, 'intestine', 0, 0, 'start'), (600, 486, 'small', 444, 486, 'start'), (600, 518, 'intestine', 0, 0, 'start'), (600, 575, 'anus', 404, 588, 'start')])
save('expl.2.0', '', b)
b = ''; x = 40
for L, f in ((22.5, DEEP), (22.5, '#b5526a'), (540, PINK), (135, GUT)): b += rect(x, 260, L, 90, f, 0); x += L
b += words(20, 165, ['oesophagus', '25 cm'], 25, INK, 'start') + lead(50, 205, 51, 275) + words(190, 420, ['stomach, 25 cm'], 25) + lead(110, 402, 74, 335) + words(355, 295, ['small intestine', '6 metres'], 28) + words(692, 190, ['large intestine', '1.5 metres'], 25) + lead(692, 228, 692, 280)
b += line([(40, 480), (760, 480)], 4) + line([(40, 466), (40, 494)], 4) + line([(760, 466), (760, 494)], 4) + big(400, 525, 'about 8 metres in all', 28)
save('expl.2.1', 'How long is each part?', b)
def mouth(teeth=True, bol=False, gl=False):
    b = path(HEAD, body) + path('M254,386 C300,346 390,346 436,366 L446,540 L412,540 L404,436 C350,448 300,446 264,424Z', '#a8434f')
    b += path('M290,426 C300,398 340,392 380,398 C408,402 420,420 412,438 C370,448 320,446 290,436Z', '#ee8f9a')
    b += ''.join(rect(x, y, w, h, WHITE, 4) for x, y, w, h in ((262, 366, 15, 26), (262, 406, 15, 24), (336, 354, 24, 22), (364, 354, 24, 22), (392, 358, 22, 20)))
    return b + (circ(376, 386, 17, '#d9a25a') if bol else '') + circ(292, 240, 9, INK)
b = mouth() + labels([(170, 330, 'front teeth:', 260, 378, 'end'), (170, 362, 'they cut', 0, 0, 'end'), (610, 250, 'back teeth:', 408, 364, 'start'), (610, 282, 'they grind', 0, 0, 'start'), (170, 480, 'tongue', 318, 420, 'end'), (610, 480, 'to the throat', 430, 480, 'start')])
save('expl.3.0', 'Inside your mouth', b)
b = mouth(bol=True) + el(500, 310, 30, 42, TEAL) + el(440, 480, 36, 20, TEAL) + el(330, 462, 30, 11, TEAL) + line([(480, 330), (408, 352)], 6, f'stroke="{TEAL}"') + line([(412, 470), (352, 446)], 6, f'stroke="{TEAL}"') + ''.join(drop(x, y, .42, WATER) for x, y in ((404, 372), (348, 384), (304, 388), (326, 430)))
b += labels([(610, 250, 'gland in front', 518, 300, 'start'), (610, 282, 'of the ear', 0, 0, 'start'), (610, 450, 'gland under', 470, 480, 'start'), (610, 482, 'the jaw', 0, 0, 'start'), (180, 500, 'gland under', 306, 464, 'end'), (180, 532, 'the tongue', 0, 0, 'end'), (180, 300, 'bolus', 362, 382, 'end')])
save('expl.3.1', 'Saliva and the bolus', b, 'teal: glands, blue drops: saliva')
b = throat(20, False) + throat(410, True) + big(205, 556, 'breathing: the flap is up', 26) + big(595, 556, 'swallowing: the flap is down', 26) + big(40, 330, 'flap', 25, RED, 'start') + big(430, 330, 'flap', 25, RED, 'start')
save('expl.4.0', 'Two openings in your throat', b)
b = ''
for i, bx in enumerate((210, 340, 470)):
    y = 170 + i * 135
    b += path(f'M60,{y-34} L{bx-95},{y-34} C{bx-70},{y-34} {bx-70},{y-9} {bx-56},{y-9} C{bx-44},{y-9} {bx-40},{y-44} {bx},{y-44} C{bx+36},{y-44} {bx+40},{y-34} {bx+70},{y-34} L640,{y-34} L640,{y+34} L{bx+70},{y+34} C{bx+40},{y+34} {bx+36},{y+44} {bx},{y+44} C{bx-40},{y+44} {bx-44},{y+9} {bx-56},{y+9} C{bx-70},{y+9} {bx-70},{y+34} {bx-95},{y+34} L60,{y+34}Z', PINK) + el(bx, y, 34, 28, '#d9a25a') + ''.join(line([(x, y - 34), (x, y + 34)], 2, 'stroke="#d98a98"') for x in range(85, 640, 28) if not bx - 90 < x < bx + 66) + tag_(32, y, i + 1)
b += arrow(290, 170, 370, 170, 6, RED) + arrow(420, 305, 500, 305, 6, RED) + arrow(550, 440, 620, 440, 6, RED) + words(720, 165, ['to the', 'stomach'], 25) + big(120, 108, 'tight ring', 26, RED) + lead(150, 116, 153, 158) + big(345, 108, 'bolus', 26) + lead(296, 106, 222, 150)
save('expl.5.0', 'The squeeze moves along', b, 'The thin lines are the rings of muscle.')
def pondcow():
    f = '#e9d3b0'; b = f'<rect x="0" y="470" width="800" height="130" fill="#cfe3a8"/>' + el(170, 510, 165, 40, WATER)
    b += ''.join(rect(x, 330, 26, 160, f, 5) for x in (370, 420, 620, 665)) + el(530, 290, 185, 92, f) + path('M708,250 C745,300 735,380 728,420', w=8) + path('M385,235 C320,260 262,340 232,420 L286,452 C320,400 360,370 420,350Z', f) + el(232, 458, 34, 56, f, 28) + el(208, 494, 22, 18, '#f6e6cf', 28) + dot(232, 440, 5) + el(282, 418, 26, 11, '#d8b98c', 30) + path('M258,404 C262,376 286,372 288,384', w=7)
    return b
b = pondcow() + dashed([(212, 486), (244, 446), (288, 380), (340, 310), (420, 280), (520, 290)], RED, 7) + arrow(286, 384, 316, 338, 7, RED) + big(615, 300, 'stomach', 27) + circ(524, 290, 12, RED) + words(130, 130, ['the way the water goes:', 'up the neck'], 27, INK, 'start') + lead(250, 175, 306, 340) + big(130, 575, 'pond', 27)
save('expl.5.1', 'A cow drinks with her head down', b)
SB = 'M330,70 L330,150 C250,190 210,300 260,400 C300,480 420,500 500,440 L560,470 L580,420 L520,380 C590,330 590,200 500,170 C450,150 400,170 390,150 L390,70Z'
SI = 'M346,70 L346,160 C290,200 250,300 290,380 C330,450 420,460 500,410 L566,440 L568,432 L500,376 C560,320 556,220 490,200 C440,180 390,200 374,160 L374,70Z'
def stomach(ring=True, food=True):
    b = path(SB, DEEP) + path(SI, '#fff6e0') + (path('M266,300 C340,280 440,320 545,290 C540,330 520,355 500,376 L530,404 L500,410 C420,460 330,450 290,380 C276,350 266,330 266,300Z', '#e5bd72', 3) if food else '')
    if ring: b += rect(334, 138, 52, 18, RED, 6) + g(rect(-10, -26, 18, 52, RED, 6), 540, 425, 1, 28)
    return b
b = stomach() + ''.join(drop(x, y, .5, '#c9e06a') for x, y in ((320, 340), (400, 360), (470, 340), (360, 410), (440, 400), (290, 320))) + labels([(230, 110, 'food comes in', 352, 100, 'end'), (230, 170, 'ring, closed', 338, 148, 'end'), (190, 330, 'thick wall', 254, 330, 'end'), (190, 362, 'of muscle', 0, 0, 'end'), (620, 250, 'food being', 480, 320, 'start'), (620, 282, 'churned', 0, 0, 'start'), (620, 400, 'ring, closed', 556, 424, 'start'), (620, 500, 'to the small', 572, 450, 'start'), (620, 532, 'intestine', 0, 0, 'start')])
save('expl.6.0', 'Inside the stomach', b, 'green drops: stomach juice, with acid and pepsin')
b = g(path(SB, DEEP) + path(SI, '#fff6e0') + path('M266,300 C340,280 440,320 545,290 C540,330 520,355 500,376 L568,434 L560,446 L500,410 C420,460 330,450 290,380 C276,350 266,330 266,300Z', '#e5bd72', 3) + rect(334, 138, 52, 18, RED, 6) + g(rect(-10, -30, 18, 16, RED, 5) + rect(-10, 16, 18, 16, RED, 5), 540, 425, 1, 28), -130, 20) + tube('M436,470 C520,510 640,480 700,560', 46, PINK) + el(505, 498, 26, 13, '#e5bd72') + arrow(545, 502, 610, 510, 6, RED)
b += words(560, 260, ['the lower ring', 'opens a little'], 28) + lead(530, 302, 424, 430) + words(610, 400, ['a small spoonful', 'of chyme'], 28) + lead(560, 440, 512, 486) + big(560, 585, 'small intestine', 27) + lead(640, 562, 664, 520)
save('expl.6.1', 'A little at a time', b)
b = f'<rect x="0" y="80" width="800" height="200" fill="#f3dfae"/><rect x="0" y="280" width="800" height="90" fill="#cfe9f2"/>' + line([(0, 280), (800, 280)], 3) + line([(0, 370), (800, 370)], 3) + ''.join(rect(6 + k * 100, 372, 94, 110, PINK, 10) + circ(53 + k * 100, 430, 17, DEEP) for k in range(8)) + ''.join(drop(x, y, .8, RED) for x, y in ((90, 200), (210, 235), (330, 180), (470, 240), (590, 190), (710, 230), (380, 250))) + big(400, 125, 'food and stomach juice', 28) + big(400, 336, 'thick, slippery mucus', 28) + big(400, 525, 'cells of the stomach wall', 28)
save('expl.7.0', 'What keeps the acid away', b, 'red drops: acid')
def panc(juice=True):
    return path('M310,80 C420,50 560,90 530,210 C505,300 370,320 282,304 L276,262 C330,262 370,250 356,200 C344,150 290,120 310,80Z', DEEP) + path('M330,345 C440,310 600,350 700,328 C712,382 560,418 344,404Z', PAN) + tube('M276,284 C170,290 156,350 168,410 C182,490 320,510 700,500', 50, PINK) + (tube('M336,376 C280,388 240,396 204,402', 11, '#e0b030') if juice else '')
b = panc() + big(450, 180, 'stomach', 28) + big(530, 378, 'pancreas', 28) + big(460, 510, 'small intestine', 27) + ''.join(drop(x, y, .5, RED) for x, y in ((232, 292), (196, 306), (176, 340))) + ''.join(drop(x, y, .5, '#f0c93a') for x, y in ((190, 410), (196, 444), (226, 470))) + words(90, 200, ['sour', 'chyme'], 26) + lead(120, 242, 180, 318) + words(70, 450, ['juice', 'comes in'], 26) + lead(120, 440, 186, 414)
save('expl.8.0', 'The pancreas sends in its juice', b, 'red drops: acid, yellow drops: juice from the pancreas')
save('expl.8.1', 'Where is each one cut?', D.grid(20, 90, [140, 185, 185, 250], [70, 110, 110, 110], [['', 'mouth', 'stomach', 'small intestine'], ['starch', 'a start is|made', 'hardly', 'most of it,|into sugars'], ['protein', 'no', 'a start is|made', 'most of it, into|amino acids'], ['fat', 'hardly', 'hardly', 'nearly all, into|fatty acids']], 25) + words(400, 530, ['The small intestine does most of the cutting.'], 28))
b = path('M90,190 C140,90 400,90 490,170 C500,250 300,310 180,310 C100,300 60,260 90,190Z', LIVER) + big(290, 205, 'liver', 32, WHITE) + el(330, 322, 34, 58, BILE, 12) + tube('M336,378 C350,430 400,440 470,440', 12, BILE) + tube('M500,120 C500,200 500,300 500,420 C500,520 620,520 780,510', 54, PINK) + ''.join(drop(x, y, .5, BILE) for x, y in ((500, 440), (512, 470), (545, 500))) + words(190, 400, ['gall bladder'], 28) + lead(260, 378, 312, 342) + big(330, 490, 'bile', 28) + lead(346, 466, 400, 440) + big(660, 440, 'small intestine', 28) + lead(600, 452, 572, 500) + words(650, 190, ['from the', 'stomach'], 26) + arrow(500, 110, 500, 180, 6, RED)
save('expl.9.0', 'Where bile comes from', b)
b = box(20, 90, 360, 400, '#e2f1fa') + box(420, 90, 360, 400, '#e2f1fa') + circ(200, 290, 130, '#f4d35e') + ''.join(circ(470 + (k % 5) * 65, 140 + (k // 5) * 75, 21, BILE) + dot(470 + (k % 5) * 65, 140 + (k // 5) * 75, 14, '#f4d35e') for k in range(25)) + big(200, 530, 'one big drop of fat', 28) + big(600, 530, 'many tiny droplets', 28)
save('expl.9.1', 'What bile does', b, 'yellow: fat, green coat: bile, blue: water')
b = tube('M110,250 L310,250', 170, PINK) + f'<rect x="88" y="190" width="246" height="120" fill="#fde4e2"/>' + ''.join(path(f'M{x},165 C{x+6},190 {x+26},190 {x+32},165 M{x},335 C{x+6},310 {x+26},310 {x+32},335', PINK, 4) for x in range(94, 320, 40)) + big(210, 258, 'inside', 26) + big(190, 400, 'a cut piece of the', 26) + big(190, 432, 'small intestine, with folds', 26)
b += circ(310, 176, 22, 'none') + line([(326, 160), (470, 130)], 3) + line([(326, 192), (470, 440)], 3) + box(470, 90, 310, 360, '#fde4e2') + path('M474,446 L474,400 C530,400 540,250 625,240 C710,250 720,400 776,400 L776,446Z', PINK)
import math
for (x, y, r) in ((528, 372, -40), (546, 332, -55), (566, 290, -48), (594, 256, -25), (625, 242, 0), (656, 256, 25), (684, 290, 48), (704, 332, 55), (722, 372, 40)): b += g(path('M-11,4 L-11,-42 C-11,-58 11,-58 11,-42 L11,4Z', DEEP), x, y, 1, r)
b += big(625, 400, 'one fold', 27) + big(625, 140, 'villi', 28) + lead(625, 150, 625, 196) + big(625, 490, 'one fold, magnified', 26)
save('expl.10.0', 'Folds, and villi on the folds', b)
b = path('M250,560 L250,210 C250,60 550,60 550,210 L550,560Z', PINK) + path('M290,560 L290,215 C290,110 510,110 510,215 L510,560Z', '#fde4e2') + tube('M335,556 L335,230 C335,150 465,150 465,230 L465,556', 16, '#e0574a') + tube('M400,556 L400,250', 16, '#f4e29a')
for k in range(7): y = 170 + k * 52; b += circ(150, y, 12, SUG) + arrow(168, y, 236, y, 4)
b += ''.join(circ(335, y, 8, SUG) for y in (270, 340, 410, 480)) + words(110, 100, ['sugar units', 'in the gut'], 26) + words(685, 180, ['the wall is only', 'one cell thick'], 25) + lead(576, 192, 532, 215) + words(685, 300, ['blood vessel'], 26) + lead(592, 292, 470, 310) + words(690, 420, ['lymph vessel,', 'for fat'], 26) + lead(594, 412, 406, 430)
save('expl.10.1', 'One villus, cut open', b)
b = box(20, 190, 190, 150) + big(115, 255, 'small', 28) + big(115, 290, 'intestine', 28) + box(300, 190, 150, 150, '#dfb39c') + big(375, 275, 'liver', 28) + box(540, 190, 150, 150, '#f3a59c') + big(615, 275, 'heart', 28) + arrow(214, 265, 294, 265, 9, RED) + arrow(454, 265, 534, 265, 9, RED)
for x, t in ((130, 'brain'), (330, 'fingers'), (520, 'legs'), (700, 'skin')): b += box(x - 85, 460, 170, 70, '#e3f0da') + big(x, 505, t, 28)
b += line([(615, 344), (615, 400)], 9, f'stroke="{RED}"') + line([(130, 400), (700, 400)], 9, f'stroke="{RED}"') + ''.join(arrow(x, 400, x, 454, 9, RED) for x in (130, 330, 520, 700)) + ''.join(circ(x, y, 11, SUG) for x, y in ((250, 265), (490, 265), (615, 375), (230, 400), (430, 400), (600, 400))) + big(400, 130, 'the red lines are blood vessels', 27, RED)
save('expl.11.0', 'The way of the sugar from your idli', b, 'yellow: sugar units')
import random; random.seed(4)
b = tube('M150,500 L150,210 L620,210 L620,470 L520,540', 96, GUT) + tube('M150,490 L150,350', 64, '#b9a36a') + tube('M150,350 L150,210 L320,210', 62, '#a58a52') + tube('M320,210 L620,210 L620,300', 56, '#93703f') + tube('M620,300 L620,466 L524,536', 50, '#7b5330') + ''.join(drop(x, y, .7, WATER) for x, y in ((150, 420), (150, 300), (270, 210), (430, 210))) + ''.join(arrow(x, y, X, Y, 6, '#2f7fb5') for x, y, X, Y in ((176, 420, 262, 420), (176, 320, 262, 320), (280, 232, 280, 320), (430, 232, 430, 320)))
b += words(400, 375, ['water goes back', 'into the blood'], 28, '#2f7fb5') + big(150, 575, 'starts watery', 27) + big(690, 560, 'ends firm', 27) + big(385, 140, 'large intestine', 28)
save('expl.12.0', 'The leftovers get firmer', b)
b = rect(40, 220, 540, 120, WATER, 0) + big(310, 290, 'water, about three quarters', 30) + rect(580, 220, 90, 120, PEP, 0) + rect(670, 220, 90, 120, FIB, 0) + words(560, 130, ['bacteria'], 28) + lead(590, 142, 622, 236) + words(540, 420, ['fibre, worn-out cells', 'and a little more'], 28) + lead(640, 392, 712, 326)
save('expl.12.1', 'What are faeces made of?', b, 'The two small parts change a lot with what you eat.')
b = tube('M90,520 L90,200 L330,200 L330,470', 60, GUT) + big(210, 290, 'large', 27) + big(210, 322, 'intestine', 27) + circ(560, 320, 210, '#fff6e0') + line([(345, 350), (378, 230)], 3) + line([(345, 380), (400, 458)], 3) + path('M400,330 C450,270 500,390 560,320 C610,260 660,380 715,320', w=18, col=INK) + path('M400,330 C450,270 500,390 560,320 C610,260 660,380 715,320', w=12, col=FIB)
for x, y, c, r in ((430, 260, '#6fb7ea', 20), (480, 390, PEP, -30), (530, 260, LIP, 40), (600, 380, '#6fb7ea', -20), (640, 230, '#e57368', 15), (680, 390, PEP, 60), (560, 180, '#e57368', 0), (540, 440, LIP, 10), (450, 330, '#e57368', 70), (700, 280, '#6fb7ea', 40), (620, 300, PEP, -60)): b += D.bac(x, y, c, r, 1.2)
save('expl.13.0', 'Bacteria around a strand of fibre', b, 'green: fibre. Each coloured rod is one bacterium.')
b = f'<rect x="0" y="85" width="800" height="250" fill="#d5ecfa"/><rect x="0" y="450" width="800" height="90" fill="#f9d0cc"/>' + ''.join(rect(8 + k * 158, 338, 150, 108, PINK, 14) + circ(60 + k * 158, 395, 20, DEEP) for k in range(5)) + ''.join(circ(x, y, 14, SUG) for x, y in ((90, 200), (200, 250), (300, 180), (420, 260), (520, 190), (640, 240), (730, 180), (270, 395), (590, 395), (160, 500), (400, 490), (640, 500))) + arrow(214, 268, 262, 352, 5) + arrow(428, 282, 428, 346, 5) + big(400, 130, 'watery liquid in the gut', 28) + big(300, 528, 'blood', 27)
save('expl.14.0', 'The units travel in water', b, 'yellow: sugar units')
b = ''
for i, (n, t, w, f) in enumerate((('food pipe', 'less than 10 seconds', 5, DEEP), ('stomach', '2 to 4 hours', 50, '#b5526a'), ('small intestine', '3 to 5 hours', 67, PINK), ('large intestine', '1 to 2 days', 600, GUT))):
    y = 110 + i * 112; b += big(40, y + 8, n, 28, INK, 'start') + big(760, y + 8, t, 28, TEAL, 'end') + rect(40, y + 24, w, 44, f, 0)
save('expl.15.0', 'How long does food stay?', b, 'The longer the bar, the longer the food stays there.')
b = f'<rect x="0" y="85" width="800" height="150" fill="#d5ecfa"/><rect x="0" y="425" width="800" height="100" fill="#f9d0cc"/>' + ''.join(rect(20 + k * 260, 240, 240, 180, PINK, 18) for k in range(3)) + rect(360, 232, 80, 196, '#fff6e0', 6) + cube(372, 290, 26, WHITE) + circ(418, 304, 15, SUG) + arrow(400, 335, 400, 440, 7, RED) + ''.join(drop(x, y, .8, '#5aa9dd') for x, y in ((470, 200), (500, 285), (490, 350), (500, 470), (540, 200))) + arrow(520, 300, 520, 440, 7, '#2f7fb5') + big(400, 125, 'in the gut', 27) + big(160, 480, 'in the blood', 27) + words(130, 320, ['a cell of', 'the gut wall'], 26) + words(655, 300, ['water', 'follows'], 27, '#2f7fb5') + lead(310, 190, 380, 290) + big(210, 190, 'sugar and salt', 27)
save('expl.16.0', 'Sugar and salt go in together', b, 'yellow: sugar, white: salt, blue: water')
b = tube('M40,430 L760,430', 150, PINK) + f'<rect x="38" y="385" width="724" height="90" fill="#fffaf0"/>' + el(330, 430, 60, 34, '#d9a25a') + big(560, 440, 'inside the tube', 26)
for y0 in (366, 494):
    pts = [(60 + k * 62, y0 + (8 if k % 2 else -8)) for k in range(12)]; b += line(pts, 4, f'stroke="{PEP}"') + ''.join(circ(x, y, 9, PEP) for x, y in pts)
b += path('M330,150 C330,80 470,70 490,130 C520,170 480,215 430,205 C380,225 330,200 330,150Z', '#f3c0cc') + path('M360,130 C390,110 400,160 430,130 M380,180 C410,160 430,190 460,165', w=4) + path('M420,210 C440,270 400,300 408,352', w=8, col='#5d3fa0') + big(590, 150, 'brain', 28) + big(560, 275, 'vagus nerve', 28) + lead(466, 268, 424, 262) + words(160, 260, ['net of nerve', 'cells in the wall'], 27) + lead(180, 298, 186, 352) + words(330, 560, ['food'], 27) + lead(330, 535, 330, 466)
save('expl.17.0', 'The gut has its own net of nerves', b)
b = panc() + big(450, 180, 'stomach', 28) + big(530, 378, 'pancreas', 28) + ''.join(drop(x, y, .5, RED) for x, y in ((232, 292), (196, 306), (176, 340))) + tag_(120, 300, 1) + path('M196,470 C230,575 720,590 760,500 C780,430 740,390 700,372', w=16, col='#e0574a') + ''.join(D.el(x, y, 12, 9, PEP) for x, y in ((240, 530), (400, 564), (600, 562), (762, 480), (730, 394))) + tag_(480, 520, 2) + tag_(270, 430, 3) + lead(270, 408, 272, 388) + words(560, 90, ['red drops: acid', 'purple: messenger', 'red line: blood'], 24, INK, 'start')
save('expl.18.0', '', b)
b = path('M320,130 C320,60 470,50 490,110 C520,150 480,195 430,185 C380,205 320,180 320,130Z', '#f3c0cc') + path('M350,110 C380,90 390,140 420,110 M370,160 C400,140 420,170 450,145', w=4) + big(600, 130, 'brain', 28) + tube('M250,520 L250,410 L560,410 L560,520', 60, GUT) + ''.join(D.bac(x, y, c, r, .8) for x, y, c, r in ((250, 470, PEP, 20), (300, 410, '#6fb7ea', -20), (370, 412, '#e57368', 30), (450, 408, LIP, 0), (520, 412, PEP, 40), (560, 470, '#6fb7ea', 60))) + big(405, 500, 'bacteria', 28) + lead(405, 474, 380, 424) + path('M310,374 C240,320 270,220 330,172', w=12, col='#e0574a') + path('M500,374 C570,320 540,230 474,180', w=7, col='#5d3fa0') + words(130, 260, ['through', 'the blood?'], 28) + words(680, 260, ['along', 'a nerve?'], 28) + qm(405, 300, 80)
save('expl.19.0', 'From the bacteria to the brain?', b)

# ---------------------------------------------------------------- flashcards
save('term.1', '', torso() + gut(DEEP, DEEP, PINK, GUT) + labels([(210, 120, 'mouth', 392, 126, 'end'), (600, 575, 'anus', 404, 588, 'start'), (600, 330, 'one tube,', 0, 0, 'start'), (600, 362, 'all the way', 0, 0, 'start')], 28))
save('term.2', 'Glands send saliva into the mouth', mouth() + el(500, 310, 30, 42, TEAL) + el(440, 480, 36, 20, TEAL) + el(330, 462, 30, 11, TEAL) + line([(480, 330), (408, 352)], 6, f'stroke="{TEAL}"') + line([(412, 470), (352, 446)], 6, f'stroke="{TEAL}"') + ''.join(drop(x, y, .5, WATER) for x, y in ((404, 376), (348, 388), (304, 392), (326, 430))) + labels([(610, 310, 'a gland', 530, 310, 'start'), (180, 330, 'saliva', 296, 388, 'end')], 28))
save('term.3', 'Ready to swallow', mouth(bol=True) + labels([(170, 340, 'bolus', 360, 384, 'end'), (170, 480, 'tongue', 318, 424, 'end')], 28))
save('term.9', '', torso() + gut(sm=DEEP) + labels([(600, 486, 'small', 448, 486, 'start'), (600, 520, 'intestine', 0, 0, 'start')], 30))
save('term.13', '', torso() + gut(lg=GUT) + labels([(600, 430, 'large', 496, 440, 'start'), (600, 464, 'intestine', 0, 0, 'start')], 30))

# ---------------------------------------------------------------- steps
sit = tube('M330,330 L330,450', 90, body) + circ(330, 238, 52, body) + tube('M330,470 L440,480 L440,545', 42, body) + rect(260, 490, 110, 50, WOOD, 4) + path('M362,258 l18,0', w=5)
b = g(sit + bag(338, 400, 1.1) + dot(372, 258, 9, RED), -60, 20, .95) + g(bent() + bag(375, 372, 1.1) + dot(556, 498, 9, RED), 220, 20, .95) + D.table(540) + qm(345, 340, 60) + qm(700, 400, 60) + big(330, 130, 'red dot: the bite, in your mouth', 27, RED) + words(130, 330, ['stomach'], 26) + lead(180, 330, 236, 392)
save('setup.a1.0', 'Can it get to the stomach both times?', b)
b = D.table(540) + bed(480, 480) + bent() + bag(375, 372, 1.3) + dot(556, 498, 9, RED) + path('M554,494 C530,470 500,450 470,425 C440,405 420,395 402,386', w=6, col=RED, extra='stroke-dasharray="4 12"') + qm(500, 370, 80) + big(170, 340, 'stomach', 28) + lead(232, 340, 350, 366) + big(690, 430, 'mouth', 28) + lead(665, 440, 566, 494)
save('setup.a1.3', 'What moved the bite up here?', b)
slip = lambda x, y: g(el(0, 0, 36, 70, '#6fa8dc') + el(0, 0, 24, 56, '#b9d4ee') + path('M-32,-10 Q0,-44 32,-10', w=10, col='#d23c2a'), x, y)
b = D.table(200) + slip(110, 390) + slip(690, 390) + dashed([(170, 390), (630, 390)], INK, 5) + qm(400, 360, 90) + big(110, 510, 'start', 28) + big(690, 510, 'end', 28)
save('setup.a2.0', "How long is a grown-up's food tube?", b, 'Put the slippers as far apart as you think.')
W4 = (('#e5483a', 'M60,180 L112,180'), ('#35a79c', 'M112,180 L164,180'), ('#8a6bd1', 'M164,180 L800,180'))
b = D.table(90) + ''.join(tube(d, 10, c) for c, d in W4) + circ(112, 180, 9, '#e5483a') + circ(164, 180, 9, '#35a79c') + circ(100, 330, 46, '#2b2030') + circ(106, 332, 38, SKIN) + rect(146, 290, 110, 84, '#e8a13c', 20) + tube('M262,312 L380,312', 30, '#5b4a86') + tube('M262,352 L380,352', 30, '#5b4a86') + line([(60, 220), (60, 430)], 4, f'stroke="{RED}"') + line([(396, 220), (396, 430)], 4, f'stroke="{RED}"') + big(228, 430, '1 of you', 28, RED) + arrow(420, 410, 500, 410, 7, RED) + words(650, 320, ['move your head here', 'and lie down again'], 26) + lead(508, 332, 404, 332) + big(600, 150, 'the wool goes on and on', 27)
save('setup.a2.2', 'How many of you?', b, 'The wool is not drawn to scale.')
b = ''
for i, (n, t, c) in enumerate((('food pipe', 'less than 10 seconds', '#e5483a'), ('stomach', '2 to 4 hours', '#35a79c'), ('small intestine', '3 to 5 hours', '#8a6bd1'), ('large intestine', '1 to 2 days', '#eeb44f'))): y = 105 + i * 115; b += tube(f'M50,{y+45} L150,{y+45}', 12, c) + rect(190, y, 560, 90, WHITE, 6) + big(215, y + 55, n, 29, INK, 'start') + big(730, y + 55, t, 28, TEAL, 'end')
save('setup.a2.3', 'Write the time on each label', b)
b = D.table(90) + tube('M60,200 L250,200 C360,200 360,330 250,330 L60,330', 20, '#d23c2a') + circ(296, 265, 26, SUG) + dot(296, 265, 6) + D.tick(200, 265, 1.6) + words(200, 430, ['the pencil fits:', 'wide enough'], 28)
b += tube('M470,240 L720,240 L722,272 L470,272', 20, '#d23c2a') + circ(700, 180, 26, SUG) + dot(700, 180, 6) + cross(560, 180, 1.4) + words(600, 430, ["the pencil doesn't fit:", 'too sharp'], 28) + line([(400, 130), (400, 500)], 3)
save('setup.c1.1', 'Test each bend with a pencil', b, 'The yellow circle is the pencil, seen from its end.')
b = ''
for i, t in enumerate(('everything is inside the lid', 'a pencil fits in every bend', 'nothing moved when it was shaken', 'no knot when one end was pulled')): y = 110 + i * 110; b += rect(80, y, 60, 60, WHITE, 6) + big(175, y + 42, t, 30, INK, 'start')
save('setup.c1.3', 'Which tests did it pass?', b)
bis = lambda x, y, s=1, f='#e2b56a': g(path('M-52,18 A52,52 0 0 1 52,18Z', f) + ''.join(dot(k, -2 - (k % 3) * 4, 3, BROWN) for k in (-28, -10, 8, 26)), x, y, s)
car = lambda x, y, s=1: g(path('M-26,-20 L-26,20 C-26,32 26,32 26,20 L26,-20Z', '#f08a35') + el(0, -20, 26, 10, '#f7a65b'), x, y, s)
b = D.table(330) + qm(400, 170, 100)
for i, (f, t) in enumerate(((bis, 'dry biscuit'), (bis, 'dipped biscuit'), (car, 'dry carrot'), (car, 'dipped carrot'))):
    x = 105 + i * 197; b += el(x, 350, 84, 24, STEEL) + f(x, 322) + (''.join(drop(x + k, 268 + abs(k) * .3, .5, WATER) for k in (-30, 0, 30)) if i % 2 else '') + words(x, 430, t.split(), 28)
save('setup.e1.0', 'Which needs the most chews?', b, 'The blue drops show which ones were dipped.')
b = D.table(430) + bis(140, 290, 1.3) + big(140, 380, 'half a dry biscuit', 26) + arrow(225, 280, 300, 280, 8, RED) + face(410, 270, 96) + el(410, 318, 36, 15, '#a8434f') + ''.join(line([(590 + k * 32, 230), (590 + k * 32, 310)], 6) for k in range(5)) + big(655, 360, '1 mark for each chew', 25) + words(400, 490, ['Stop when it feels ready to swallow,', 'and write the number.'], 27)
save('setup.e1.2', 'Chew it dry, and count', b)
b = D.table(360) + big(200, 110, 'dry', 30) + big(590, 110, 'dipped for a count of 3', 28) + el(200, 360, 130, 36, STEEL) + car(160, 330, 1.2) + car(245, 330, 1.2) + D.katori(590, 300, WATER, 2) + car(550, 296, .9) + car(630, 296, .9) + line([(400, 130), (400, 480)], 3) + words(400, 520, ['one dry, one dipped, one dry, one dipped'], 28)
save('setup.e1.4', 'Now the carrot', b)
def bottle(x, y, n, top=True, soap='', water=WATER): return rect(x - 22, y - 214, 44, 26, '#eaf5fc', 4) + path(f'M{x-20},{y-188} C{x-20},{y-165} {x-52},{y-165} {x-52},{y-130} L{x-52},{y} L{x+52},{y} L{x+52},{y-130} C{x+52},{y-165} {x+20},{y-165} {x+20},{y-188}Z', '#f4fafd') + f'<rect x="{x-50}" y="{y-66}" width="100" height="64" fill="{water}"/>' + (f'<rect x="{x-50}" y="{y-76}" width="100" height="10" fill="#f3c62f"/>' if top else '') + rect(x - 22, y - 48, 44, 38, WHITE, 4) + big(x, y - 19, n, 28)
b = D.table(430) + ''.join(bottle(330 + i * 160, 470, 'ABC'[i]) for i in range(3)) + g(tumb(WATER)(0, 0), 100, 250, 1.3) + words(100, 345, ['half a tumbler', 'of water'], 25) + spoon(185, 480, 35, 1.1) + big(150, 560, '2 teaspoons of oil', 25) + big(490, 130, 'the same into each bottle', 28, RED) + ''.join(arrow(330 + i * 160, 150, 330 + i * 160, 240, 6, RED) for i in range(3)) + big(490, 530, 'a thin yellow layer of oil on top', 26) + lead(700, 506, 680, 402)
save('setup.e2.0', 'Same water, same oil', b)
b = f'<rect x="120" y="360" width="330" height="170" fill="{WATER}"/><rect x="120" y="290" width="330" height="70" fill="#f3c62f"/>' + line([(120, 110), (120, 530), (450, 530), (450, 110)], 5) + rect(480, 110, 80, 420, '#f2dc8a', 4) + ''.join(line([(480, 130 + k * 23), (480 + (40 if k % 5 == 0 else 24), 130 + k * 23)], 3) for k in range(17)) + dashed([(100, 290), (590, 290)], RED, 4) + dashed([(100, 360), (590, 360)], RED, 4) + words(685, 300, ['measure from', 'line to line,', 'in millimetres'], 26, RED) + big(285, 335, 'clear yellow oil', 27) + big(285, 450, 'water', 27)
save('setup.e2.4', 'Measure only the oil', b, 'The top of one bottle, seen very close.')
save('setup.e2.5', 'What did your bottles do?', D.grid(20, 110, [180, 193, 193, 194], [80, 95, 95, 95], [['minutes', 'A, no soap', 'B, 2 drops', 'C, 10 drops'], ['1', '', '', ''], ['5', '', '', ''], ['15', '', '', '']], 27) + words(400, 530, ['oil layer in millimetres, and: can you read the headline?'], 26))
b = D.table(330) + D.katori(210, 300, WATER, 1.7) + D.katori(590, 300, WATER, 1.7) + rect(155, 470, 110, 80, WHITE, 2) + ''.join(rect(535 + k * 4, 485 - k * 9, 110, 72, WHITE, 2) for k in range(4)) + big(310, 520, 'flat', 28, INK, 'start') + big(520, 520, 'folded', 28, INK, 'end') + qm(210, 200) + qm(590, 200) + big(400, 110, '10 level teaspoons of water in each', 28, RED)
save('setup.e3.2', 'How many will each cloth take up?', b)
save('setup.e3.5', 'How much did each cloth take up?', D.grid(20, 110, [250, 250, 260], [90, 85, 85, 85, 85], [['the cloth', 'teaspoons left', '10 minus|what is left'], ['flat, try 1', '', ''], ['flat, try 2', '', ''], ['folded, try 1', '', ''], ['folded, try 2', '', '']], 27))
P5 = (('mouth', '#f4a3b8'), ('food|pipe', '#f0a052'), ('stomach', '#f6d155'), ('small|intestine', '#a5d37e'), ('large|intestine', '#9dbcf0'))
b = D.table(90)
for i, (n, c) in enumerate(P5): x = 84 + i * 158; b += rect(x - 70, 130, 140, 86, c, 10) + words(x, 183 - (len(n.split('|')) - 1) * 16, n.split('|'), 26) + ''.join(rect(x - 62 + k * 44, 280, 38, 56, '#5b8fd6', 4) for k in range(3))
b += arrow(40, 390, 760, 390, 8, RED) + big(400, 440, 'the order the bite goes', 28, RED) + big(400, 500, 'Lay every card under its place.', 28)
save('setup.g1.3', 'One long line of cards', b, 'You have 20 cards. Only a few are drawn here.')
ZC = lambda n: P5[0][1] if n < 3 else P5[1][1] if n < 5 else P5[2][1] if n < 10 else P5[3][1] if n < 20 else P5[4][1] if n < 30 else WHITE
b = ''
for n in range(1, 31): r, k = divmod(n - 1, 6); k = k if r % 2 == 0 else 5 - k; b += rect(25 + k * 82, 440 - r * 82, 82, 82, ZC(n), 4) + big(66 + k * 82, 492 - r * 82, str(n), 29)
for i, (n, c) in enumerate(P5): b += rect(545, 112 + i * 46, 36, 34, c, 4) + big(592, 138 + i * 46, n.replace('|', ' '), 25, INK, 'start')
b += D.katori(620, 400, BROWN, .9) + big(620, 505, 'about 60 beans', 25) + rect(700, 395, 56, 56, WHITE, 8) + ''.join(dot(700 + a, 395 + c, 5) for a, c in ((14, 14), (42, 14), (28, 28), (14, 42), (42, 42))) + big(66, 556, 'start', 26) 
save('setup.g2.0', 'The board: 30 squares', b)
bean = lambda x, y, r=20: el(x, y, 15, 10, '#9c3b2e', r)
btn = lambda x, y, f: circ(x, y, 22, f) + dot(x - 6, y - 6, 3) + dot(x + 6, y - 6, 3) + dot(x - 6, y + 6, 3) + dot(x + 6, y + 6, 3)
b = rect(90, 120, 90, 90, WHITE, 12) + ''.join(dot(90 + a, 120 + c, 7) for a, c in ((22, 22), (45, 45), (68, 68))) + big(135, 250, 'roll: 3', 27) + words(480, 150, ['Choose: move 3 squares,', 'or move just 1.'], 28)
for k in range(5): n = 10 + k; b += rect(60 + k * 136, 300, 136, 110, ZC(n), 4) + big(90 + k * 136, 335, str(n), 27)
b += btn(140, 370, '#f0894a') + arrow(170, 290, 262, 290, 7, '#2f7fb5') + path('M140,285 C240,215 440,215 540,288', w=7, col=RED) + line([(520, 284), (541, 289), (543, 266)], 7, f'stroke="{RED}"') + bean(660, 470) + bean(700, 476, -15) + big(400, 480, 'Your turn ends here: 2 beans', 27) + lead(470, 455, 536, 400)
save('setup.g2.1', 'In the small intestine', b, 'green squares: small intestine')
b = D.grid(30, 110, [250, 180], [70, 80, 80], [['player', 'beans'], ['1', ''], ['2', '']], 27) + ''.join(bean(100 + (k % 7) * 38, 410 + (k // 7) * 34, k * 23) for k in range(21)) + big(215, 540, 'count them all', 27) + rect(520, 110, 230, 230, ZC(17), 8) + big(560, 155, '17', 32) + words(635, 205, ['A harmful', 'microbe!', 'Give back', '2 beans.'], 27) + path('M635,350 C635,420 600,430 600,440', w=7, col=RED) + line([(586, 424), (600, 442), (616, 426)], 7, f'stroke="{RED}"') + rect(540, 450, 120, 100, ZC(24), 8) + big(600, 510, '24', 32)
save('setup.g2.2', 'Count your beans', b)

# ---------------------------------------------------------------- worksheets
save('ws.ws-core.12', '', torso() + big(400, 110, 'mouth', 24) + line([(385, 126), (415, 126)], 5))
save('ws.ws-stretch.14', '', torso() + gut(DEEP, '#d98a98', PINK, GUT) + ''.join(tag_(x, y, n) + lead(x + (-22 if x > 400 else 22), y, tx, ty) for n, x, y, tx, ty in ((1, 180, 200, 396, 200), (2, 630, 300, 470, 300), (3, 630, 440, 490, 440), (4, 180, 486, 352, 486))))
save('ws.ws-challenge.14', '', rect(40, 40, 720, 520, WHITE, 6) + rect(40, 470, 720, 90, PINK, 0) + big(400, 525, 'wall of the small intestine', 28))

# ---------------------------------------------------------------- things needed
wool = lambda x, y: circ(x, y, 44, '#d23c2a') + path(f'M{x-36},{y-18} Q{x},{y-30} {x+36},{y-16} M{x-42},{y+4} Q{x},{y-10} {x+42},{y+6} M{x-34},{y+26} Q{x},{y+8} {x+34},{y+26}', w=3)
slips = lambda x, y: ''.join(rect(x - 56 + k * 30, y - 26 + k * 6, 46, 34, WHITE, 3) for k in range(3)) + rect(x + 34, y - 8, 46, 34, WHITE, 3)
tape = lambda x, y: circ(x - 20, y, 38, '#f2c94c') + rect(x + 6, y + 14, 90, 20, '#fff1b8', 2) + ''.join(line([(x + 22 + k * 16, y + 14), (x + 22 + k * 16, y + 24)], 3) for k in range(5))
shirt = lambda x, y: path(f'M{x-34},{y-50} L{x-14},{y-50} Q{x},{y-36} {x+14},{y-50} L{x+34},{y-50} L{x+96},{y+20} L{x+74},{y+38} L{x+38},{y} L{x+38},{y+56} L{x-38},{y+56} L{x-38},{y} L{x-74},{y+38} L{x-96},{y+20}Z', '#6fa8dc')
D.things('flow.a2', [(wool, '8 metres of wool'), (tape, 'measuring tape|or ruler'), (D.sci_, 'scissors'), (slips, '4 slips of paper'), (D.pen, 'pen')])
D.things('flow.a3', [(shirt, 'old shirt with|long sleeves'), (D.lm, 'lemon or|small ball'), (D.ruler, 'ruler')])
ban = lambda x, y: path(f'M{x-62},{y-22} C{x-44},{y+44} {x+40},{y+44} {x+62},{y-30} L{x+46},{y-38} C{x+24},{y+4} {x-24},{y+6} {x-48},{y-28}Z', '#f4cf3c')
bedd = lambda x, y: rect(x - 96, y - 50, 14, 92, WOOD, 3) + rect(x + 82, y - 22, 14, 64, WOOD, 3) + rect(x - 84, y - 8, 168, 32, '#9a7bd0', 8) + rect(x - 80, y - 26, 48, 20, WHITE, 8)
straw = lambda x, y: line([(x - 8, y + 30), (x + 8, y - 78)], 12) + line([(x - 8, y + 30), (x + 8, y - 78)], 6, 'stroke="#e57368"') + path(f'M{x-32},{y-36} L{x+32},{y-36} L{x+25},{y+45} L{x-25},{y+45}Z', '#dcebf5')
D.things('flow.a1', [(ban, 'ripe banana'), (bedd, 'bed, sofa or mat'), (straw, 'water and a straw,|if you have one')])
news = lambda x, y: rect(x - 50, y - 50, 100, 96, '#e9e5da', 2) + rect(x - 40, y - 40, 80, 16, GREY, 0) + ''.join(line([(x - 40, y - 12 + k * 14), (x + 40, y - 12 + k * 14)], 3, 'stroke="#8d8a92"') for k in range(4))
bots = lambda x, y: ''.join(g(bottle(0, 0, n, False), x - 58 + k * 58, y + 46, .46) for k, n in enumerate('ABC'))
oil_ = lambda x, y: g(bottle(0, 0, '', False, water='#f3c62f'), x, y + 46, .46)
soap = lambda x, y: g(bottle(0, 0, '', False, water='#8cc97a'), x, y + 46, .46)
pap = lambda x, y: rect(x - 62, y - 34, 74, 62, WHITE, 3) + g(D.pen(0, 0), x + 44, y, .8)
D.things('flow.e2', [(bots, '3 bottles|with lids'), (oil_, 'cooking oil'), (soap, 'dish wash|liquid'), (D.tumb(WATER), 'water'), (D.sp, 'teaspoon'), (D.ruler, 'ruler'), (D.clk, 'clock'), (news, 'newspaper page'), (pap, 'paper and pen|for labels')])

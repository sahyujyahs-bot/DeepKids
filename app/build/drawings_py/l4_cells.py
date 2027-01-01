"""The pictures of the lesson Inside a cell (sci.what-is-life.cells.L4): its cards, flashcards, steps and opening.
python3 app/build/drawings_py/l4_cells.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly, el
from l45_h4 import rect, path, sc
from l5_two_strands import big, TEAL
O = sys.argv[1]
INK = '#1f2440'; SKIN = '#e07b2e'; JEL = '#fdecbf'; NUC = '#cdb8ea'; DNA = '#7a4fc0'; MIT = '#f29b85'; GRN = '#4caf50'; WALL = '#8fbf5a'
WAT = '#bfe3f7'; VAC = '#8fcdf0'; H2O = '#2f7fc4'; SALT = '#d23c2a'; SUG = '#ffffff'; PROT = '#8c93c7'; FAT = '#f6c244'; WOOD = '#e2b36a'; POT = '#f3e2a6'

def save(key, title, body, foot='', size=33):
    b = (big(400, 52, title, size) if title else '') + body + (big(400, 578, foot, 26, TEAL) if foot else '')
    open(f'{O}/{key}.svg', 'w').write(wrap(b))
def arrow(x1, y1, x2, y2, w=6, c=INK):
    a = math.atan2(y2 - y1, x2 - x1); h = 10 + w
    p = lambda d: (round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1))
    return line([(x1, y1), (x2, y2)], w, f'stroke="{c}"') + line([p(.55), (x2, y2), p(-.55)], w, f'stroke="{c}"')
def lab(tx, ty, s, x1, y1, x2, y2, size=25, anchor='middle'): return line([(x1, y1), (x2, y2)], 3) + circ(x2, y2, 4, INK) + big(tx, ty, s, size, INK, anchor)
def oval(x, y, rx, ry, f, sw=4, c=INK, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{c}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def mito(x, y, s=1, rot=0, loop=False):
    z = ' '.join(f'L{-34 + k * 11},{(-10, 10)[k % 2]}' for k in range(1, 7)) if not loop else ''
    inner = f'<path d="M-34,0 {z}" fill="none" stroke="#9c3f2b" stroke-width="4" stroke-linejoin="round"/>' if not loop else f'<circle r="10" fill="none" stroke="{DNA}" stroke-width="5"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{oval(0, 0, 48, 25, MIT)}{oval(0, 0, 39, 17, "#fbd3c8", 2.5)}{inner}</g>'
def chl(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{oval(0, 0, 32, 17, GRN)}' + ''.join(f'<line x1="{k}" y1="-8" x2="{k}" y2="8" stroke="#1f6b2b" stroke-width="4"/>' for k in (-14, 0, 14)) + '</g>'
def scrib(x, y, r, w=4): return f'<path d="M{x - r * .6},{y - r * .2} q{r * .3},{-r * .6} {r * .6},0 t{r * .55},{r * .1} M{x - r * .6},{y + r * .25} q{r * .3},{-r * .5} {r * .6},0 t{r * .55},{r * .1}" fill="none" stroke="{DNA}" stroke-width="{w}" stroke-linecap="round"/>'
def nuc(x, y, r): return oval(x, y, r, r, NUC, 5, DNA) + scrib(x, y, r, max(3, r / 14))
def cell(x, y, rx, ry, sw=9): return oval(x, y, rx, ry, JEL, sw, SKIN)
def box(x, y, w, h, t=16, vac=True, full=True, lim=0):
    """a plant cell: wall, skin, jelly, and the big water bag"""
    b = rect(x, y, w, h, WALL, 14); i = t + lim
    b += f'<rect x="{x + t}" y="{y + t}" width="{w - 2 * t}" height="{h - 2 * t}" rx="8" fill="#eef6df"/>'
    b += f'<rect x="{x + i + 3}" y="{y + i + 3}" width="{w - 2 * i - 6}" height="{h - 2 * i - 6}" rx="{10 + lim}" fill="{JEL}" stroke="{SKIN}" stroke-width="7"/>'
    return b
def scat(n, x, y, w, h, k0=0): return [(round(x + w * ((k + k0) * .7549 % 1)), round(y + h * ((k + k0) * .5698 % 1))) for k in range(1, n + 1)]
def wd(x, y, r=9): return circ(x, y, r, H2O)
def sd(x, y, r=11): return circ(x, y, r, SALT)
def lip(x, y, up=True, s=1):
    d = 1 if up else -1
    return f'<path d="M{x - 6 * s},{y + d * 12 * s} q{-6 * s},{d * 18 * s} 0,{d * 30 * s} q{5 * s},{d * 14 * s} 0,{d * 26 * s} M{x + 6 * s},{y + d * 12 * s} q{6 * s},{d * 18 * s} 0,{d * 30 * s} q{-5 * s},{d * 14 * s} 0,{d * 26 * s}" fill="none" stroke="{INK}" stroke-width="{4 * s}" stroke-linecap="round"/>' + circ(x, y, 14 * s, FAT)
def stp(n, x, y): return circ(x, y, 24, '#fff') + big(x, y + 10, n, 28)
def mem(y, x0, x1, skip=()): # two layers of fat molecules, 150 high, from y
    return ''.join(lip(x, y) + lip(x, y + 156, False) for x in range(x0, x1, 32) if not any(a < x < b for a, b in skip))
def bact(x, y, w=200, h=90): return f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="#dfeec6" stroke="{WALL}" stroke-width="13"/><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="none" stroke="{SKIN}" stroke-width="5"/><path d="M{x - w * .28},{y} q{w * .07},{-h * .5} {w * .2},{-h * .12} t{w * .25},{-h * .05} q{w * .15},{h * .2} {-w * .05},{h * .3} t{-w * .25},{-h * .02} q{-w * .2},{h * .12} {-w * .15},{-h * .11}" fill="none" stroke="{DNA}" stroke-width="5"/>'

# ---------- the opening ----------
def herb(x, y, up=True, s=1):
    b = ''
    for k, a in enumerate((-32, -14, 4, 20, 36)):
        if up: ex, ey = x + a * 1.9, y - 150 - (k % 2) * 26; b += path(f'M{x + a * .4},{y + 70} Q{x + a},{y - 40} {ex},{ey}', w=7, col='#4c8f3a')
        else:
            sgn = -1 if a < 4 else 1; ex, ey = x + sgn * (82 + k * 5), y + 12 + (k % 3) * 17; b += path(f'M{x + a * .4},{y + 70} Q{x + a * .8},{y - 92} {ex},{ey}', w=7, col='#7d9a52')
        f = '#5fae4a' if up else '#9db36a'
        b += ''.join(circ(ex + dx, ey + dy, 15, f) for dx, dy in ((-15, 6), (15, 6), (0, -9)))
    return b
def glass(x, y, w=150, h=170, f=WAT, lvl=.7): return f'<path d="M{x - w / 2 + 6},{y + h * (1 - lvl)} L{x + w / 2 - 6},{y + h * (1 - lvl)} L{x + w / 2 - 14},{y + h} L{x - w / 2 + 14},{y + h}Z" fill="{f}" opacity=".85"/><path d="M{x - w / 2},{y} L{x - w / 2 + 14},{y + h} L{x + w / 2 - 14},{y + h} L{x + w / 2},{y}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
table = lambda y: rect(-10, y, 820, 620 - y, WOOD, 0)
b = table(470) + herb(210, 300) + glass(210, 300) + herb(590, 300, False) + glass(590, 300)
save('hook', 'One hour later', b + big(210, 520, 'plain water', 29) + big(590, 520, 'salty water', 29))
# a leaf, a tiny piece, the cells
b = f'<path d="M110,420 C40,300 90,170 190,150 C260,250 240,380 110,420Z" fill="#5fae4a" stroke="{INK}" stroke-width="5"/>' + path('M110,420 Q150,290 190,150', w=5) + rect(165, 262, 24, 24, '#fff6e0', 2) + big(150, 470, 'a leaf', 27)
b += arrow(262, 285, 345, 285) + circ(560, 290, 190, '#eef6df') + '<clipPath id="c1"><circle cx="560" cy="290" r="186"/></clipPath><g clip-path="url(#c1)">'
for r in range(5):
    for c in range(5):
        x, y = 345 + c * 108 - (r % 2) * 54, 100 + r * 84; b += box(x, y, 106, 82, 7) + ''.join(chl(x + dx, y + dy, .42, (dx * 7) % 50) for dx, dy in ((28, 22), (78, 22), (24, 58), (82, 60))) + circ(x + 54, y + 40, 10, NUC)
b += f'</g><circle cx="560" cy="290" r="188" fill="none" stroke="{INK}" stroke-width="6"/>' + big(560, 530, 'a tiny piece, seen very big', 27)
save('intro.0', 'A leaf is made of cells', b)
b = big(210, 110, 'just stirred in', 27) + big(590, 110, 'after a minute', 27) + glass(210, 140, 230, 300, lvl=.85) + glass(590, 140, 230, 300, lvl=.85)
b += ''.join(f'<rect x="{135 + (k * 29) % 140}" y="{395 + (k * 13) % 34}" width="15" height="15" fill="#fff" stroke="{INK}" stroke-width="3"/>' for k in range(13))
b += ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{SALT}"/>' for x, y in scat(40, 505, 205, 170, 222)) + big(210, 480, 'salt you can see', 27) + big(590, 480, 'bits too small to see', 27)
save('intro.1', 'What “dissolved” means', b, 'The real bits are far smaller than these dots')
b = table(430)
for x, d, s in ((210, 0, 'plain water'), (590, 1, 'salty water')):
    b += (rect(x - 120, 250, 240, 34, POT, 8) if not d else f'<path d="M{x - 120},250 L{x - 30},250 Q{x + 75},254 {x + 104},372 L{x + 70},380 Q{x + 48},290 {x - 30},284 L{x - 120},284Z" fill="{POT}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    b += f'<path d="M{x - 190},226 l74,6 q22,10 0,22 l-74,-4Z M{x - 190},312 l74,-10 q22,-10 0,-22 l-74,6Z" fill="#b87a4b" stroke="{INK}" stroke-width="4"/>' + big(x, 190, ('stays stiff', 'goes floppy')[d], 29) + big(x, 490, 'was in', 27) + big(x, 524, s, 27)
save('summary', 'Two strips from the same potato', b)

# ---------- 0 three things ----------
def three(x=330, y=310): return cell(x, y, 265, 190, 12) + nuc(x + 15, y - 5, 74)
b = three(300) + lab(690, 160, 'skin', 655, 160, 528, 207, 29) + big(690, 190, '(membrane)', 23) + lab(690, 330, 'jelly', 645, 322, 500, 335, 29) + big(690, 360, '(cytoplasm)', 23) + lab(690, 475, 'nucleus', 625, 465, 372, 345, 29) + big(690, 507, 'DNA inside', 23)
save('expl.0.1', 'One cell, cut open', b, 'Skin, jelly, and instructions in the nucleus')
b = ''
for x, y, rot, s in ((190, 220, 0, 1), (430, 200, 70, .95), (300, 400, 160, 1), (590, 360, 30, 1.05)):
    b += f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-105,-20 L-60,-82 L30,-92 L104,-40 L96,46 L24,90 L-70,76Z" fill="#cfe0f4" stroke="#5f8fc9" stroke-width="5" stroke-linejoin="round"/>' + oval(4, -4, 21, 17, '#2f4fa8', 3) + '</g>'
b += lab(675, 180, 'the darker dot', 670, 192, 602, 346, 26) + lab(120, 510, 'the edge', 130, 482, 207, 405, 26)
save('expl.0.0', 'Cheek cells under a microscope', f'<rect x="20" y="75" width="760" height="460" rx="16" fill="#f3f6fa"/>' + b, 'A drop of blue dye makes them easier to see')
# ---------- 1 the skin ----------
b = f'<g transform="translate(330 170) scale(3.1)">{lip(0, 0)}</g>' + lab(590, 160, 'the head', 520, 152, 372, 168, 30, 'start') + big(590, 192, 'mixes with water', 25, INK, 'start')[:-7] + '</text>'
b += lab(590, 360, 'two tails', 575, 352, 358, 345, 30, 'start') + big(590, 392, 'stay away', 25, INK, 'start') + big(590, 422, 'from water', 25, INK, 'start')
save('expl.1.0', 'One fat molecule', b.replace('x="590"', 'x="530"').replace('590,', '530,').replace('520,152', '515,152').replace('575,352', '515,352'), 'A cell’s skin has crores and crores of these')
b = f'<rect y="85" width="800" height="120" fill="{WAT}"/><rect y="375" width="800" height="120" fill="{JEL}"/>' + mem(212, 40, 780) + big(400, 130, 'water outside the cell', 28) + big(400, 455, 'the cell’s jelly, which is mostly water', 28)
save('expl.1.1', 'Two layers, with the tails in the middle', b, 'All the heads touch water, and no tail has to')
# ---------- 2 who gets through ----------
def sides(t='outside', u='inside the cell'): return f'<rect y="80" width="800" height="150" fill="{WAT}"/><rect y="386" width="800" height="110" fill="{JEL}"/>' + big(95, 112, t, 25) + big(115, 482, u, 25)
def o2(x, y): return circ(x - 10, y, 12, '#e5e9f2') + circ(x + 10, y, 12, '#e5e9f2')
def co2(x, y): return circ(x - 20, y, 11, '#e5e9f2') + circ(x + 20, y, 11, '#e5e9f2') + circ(x, y, 12, '#6b7280')
M2 = lambda skip: mem(230, 30, 790, skip)
b = sides() + M2(((270, 300), (500, 530))) + o2(286, 150) + arrow(286, 180, 286, 425, 6, H2O) + co2(510, 435) + arrow(510, 412, 510, 165, 6, H2O) + big(360, 158, 'oxygen', 26) + big(655, 445, 'carbon dioxide', 26)
save('expl.2.0', 'Small ones slip between the fat molecules', b, 'No helper, and no energy spent', 31)
hexa = lambda x, y, r=22: poly([(round(x + r * math.cos(math.radians(60 * k))), round(y + r * math.sin(math.radians(60 * k)))) for k in range(6)], '#fff')
def helper(x, top=True):
    return (f'<path d="M{x - 62},222 L{x - 30},222 L{x - 24},320 L{x + 24},320 L{x + 30},222 L{x + 62},222 L{x + 52},394 L{x - 52},394Z"' if top else f'<path d="M{x - 52},222 L{x + 52},222 L{x + 62},394 L{x + 30},394 L{x + 24},296 L{x - 24},296 L{x - 30},394 L{x - 62},394Z"') + f' fill="{PROT}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b = sides() + M2(((130, 272), (530, 672))) + helper(200) + helper(600, False) + hexa(200, 292) + arrow(200, 130, 200, 258) + hexa(600, 326) + arrow(600, 358, 600, 440) + big(305, 150, 'sugar goes in', 25) + big(575, 168, 'then it opens below', 25) + stp('1', 75, 160) + stp('2', 735, 160)
save('expl.2.1', 'A helper carries sugar across', b, 'The purple helper is a protein', 32)
b = sides() + M2(((320, 480),)) + f'<path d="M335,222 L380,222 L380,394 L335,394Z M420,222 L465,222 L465,394 L420,394Z" fill="{PROT}" stroke="{INK}" stroke-width="5"/>' + ''.join(sd(x, y) for x, y in ((240, 110), (290, 150), (230, 185), (330, 115), (480, 110), (530, 160), (590, 115), (640, 180), (700, 130), (560, 200))) + sd(250, 430) + sd(560, 450) + sd(400, 430) + arrow(400, 405, 400, 150)
b += poly([(520, 300), (492, 318), (507, 320), (480, 345), (530, 322), (512, 318)], '#ffd84a').replace('520,300', '520,290') + big(150, 300, '') + rect(535, 270, 190, 76, '#fff6e0', 10) + big(630, 300, 'energy', 26) + big(630, 330, 'goes in here', 24)
save('expl.2.2', 'A pump pushes salt out', b, 'There’s more salt outside already, so it takes energy', 33)
# ---------- 3 water both ways ----------
def strip(nl, nr, al, ar, t1, t2):
    b = f'<rect x="40" y="130" width="325" height="330" fill="{JEL}"/><rect x="435" y="130" width="325" height="330" fill="{WAT}"/>'
    for y in [y for k in range(-1, 6) for y in (165 + k * 54 + 18, 165 + k * 54 + 36) if 135 < y < 458]: b += circ(376, y, 10, FAT) + circ(424, y, 10, FAT) + line([(386, y), (414, y)], 4)
    b += ''.join(wd(x, y) for x, y in scat(17, 55, 150, 225, 290, 3)) + ''.join(wd(x, y) for x, y in scat(17, 525, 150, 222, 290, 3))
    b += ''.join(sd(x, y, 13) for x, y in scat(nl, 65, 160, 205, 270, 40)) + ''.join(sd(x, y, 13) for x, y in scat(nr, 530, 155, 212, 285, 40))
    ys = [165 + k * 270 / (al + ar - 1) for k in range(al + ar)]; out = [y for k, y in enumerate(ys) if k % 3 != 1][:al] if al != ar else ys[::2]
    b += ''.join((arrow(300, y, 505, y, 7, H2O) if y in out else arrow(500, y, 295, y, 7, '#7fb6e6')) for y in ys)
    b += big(400, 96, 'her skin', 27) + line([(400, 104), (400, 138)], 4)
    return b + big(190, 115, t1, 27) + big(610, 115, t2, 27) + wd(190, 500) + big(212, 509, 'water', 25, INK, 'start') + sd(390, 500, 13) + big(414, 509, 'something dissolved', 25, INK, 'start')
save('expl.3.0', 'The same on both sides', strip(4, 4, 3, 3, 'inside the cell', 'outside'), '3 arrows out and 3 arrows in, so she stays the same')
save('expl.3.1', 'Now with a lot of salt outside', strip(4, 13, 4, 2, 'inside the cell', 'salty water'), '4 arrows out and only 2 in, so she gets smaller')
def potato(x, y, full):
    b = box(x, y, 230, 230, 16, lim=0 if full else 27); m = 30 if full else 62
    b += oval(x + 115, y + 115, 78 if full else 42, 72 if full else 38, VAC)
    return b + circ(x + (47 if full else 66), y + (48 if full else 68), 12 if full else 11, NUC)
b = f'<rect x="15" y="85" width="315" height="400" rx="16" fill="{WAT}"/><rect x="470" y="85" width="315" height="400" rx="16" fill="{WAT}"/>' + potato(58, 165, True) + potato(512, 165, False) + ''.join(sd(x, y, 10) for x, y in ((492, 120), (545, 145), (597, 108), (667, 140), (737, 112), (762, 190), (764, 330), (490, 210), (490, 330), (488, 430), (562, 450), (670, 430), (720, 452), (762, 410)))
for cx, inn in ((173, 1), (627, 0)):
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        a, z = (150, 90) if inn else (72, 142); b += arrow(cx + dx * a, 280 + dy * a, cx + dx * z, 280 + dy * z, 7, H2O)
for y, s, l, r in ((130, 'wall', (281, 185), (519, 185)), (205, 'skin', (268, 225), (558, 262)), (345, 'nucleus', (105, 213), (578, 233)), (415, 'bag of water', (200, 325), (610, 308))):
    w = 40 if s == 'bag of water' else len(s) * 7 + 6
    b += ''.join(line([(400 + d * w, y - 8), q], 3) + circ(*q, 4, INK) for d, q in ((-1, l), (1, r))) + (big(400, y, s, 24) if s != 'bag of water' else big(400, y - 12, 'bag of', 24) + big(400, y + 14, 'water', 24))
b += big(173, 525, 'plain water', 28) + big(627, 525, 'salty water', 28)
save('expl.3.2', 'Two potato cells', b, 'Blue arrows: where more of the water is going')
# ---------- 4 jelly ----------
b = cell(330, 310, 290, 200, 11) + nuc(240, 290, 70) + mito(420, 200, 1.1, 20) + mito(470, 380, 1.1, -25) + mito(300, 440, 1.1, 8)
b += ''.join(circ(140 + (k * 83) % 380, 185 + (k * 59) % 260, 4, INK) for k in range(0))
b += path('M120,390 Q230,400 330,360 T560,290', w=4, col='#9a7a3a') + path('M170,200 Q330,160 380,270 T480,290', w=4, col='#9a7a3a') + circ(345, 352, 14, '#ffd84a')
b += lab(700, 120, 'mitochondrion', 640, 130, 452, 205, 24) + lab(700, 250, 'nucleus', 645, 244, 300, 272, 24) + lab(700, 375, 'a thread', 645, 368, 560, 292, 24) + lab(700, 490, 'something', 630, 478, 352, 358, 24) + big(700, 518, 'being carried', 24)
save('expl.4.0', 'What is in the jelly', b, 'The parts with their own skin are called organelles')
b = box(60, 130, 680, 340, 18) + f'<rect x="170" y="232" width="460" height="136" rx="50" fill="{VAC}" stroke="{INK}" stroke-width="4"/>' + big(400, 310, 'bag of water', 27)
b += ''.join(chl(x, 192, .9) for x in (160, 270, 380, 490, 600)) + ''.join(chl(x, 408, .9) for x in (210, 320, 430, 540, 640)) + chl(122, 300, .9, 90) + chl(678, 300, .9, 90)
b += arrow(300, 88, 500, 88, 7, H2O) + arrow(500, 512, 300, 512, 7, H2O) + lab(660, 100, 'green parts', 625, 108, 606, 188, 25)
save('expl.4.1', 'The jelly flows round and round', b, 'and the green parts are carried along with it')
# ---------- 5 mitochondria ----------
b = f'<g transform="translate(400 290) scale(3)">{mito(0, 0)}</g>' + big(130, 150, 'pieces of', 27) + big(130, 182, 'sugar', 27) + arrow(185, 190, 268, 250, 7) + big(130, 400, 'oxygen', 27) + arrow(185, 385, 268, 335, 7) + arrow(532, 250, 615, 190, 7, '#d99400') + big(675, 140, 'ATP', 32, '#b87a00') + big(675, 172, '(energy to use)', 24) + arrow(532, 335, 615, 385, 7) + big(675, 412, 'water and', 26) + big(675, 444, 'carbon dioxide', 26)
save('expl.5.0', 'One mitochondrion, cut open', b, 'What goes in is on the left, what comes out is on the right')
# ---------- 6 nucleus ----------
b = oval(290, 320, 200, 200, '#e6dbf6', 9, DNA) + oval(290, 320, 184, 184, '#efe8fa', 5, DNA)
for a in (20, 75, 130, 200, 255, 320): x, y = 290 + 192 * math.cos(math.radians(a)), 320 + 192 * math.sin(math.radians(a)); b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#fff6e0"/>'
pts = [(185, 240), (265, 215), (345, 240), (395, 305), (330, 320), (250, 300), (180, 330), (230, 390), (310, 400), (385, 400)]
b += path('M' + ' L'.join(f'{x},{y}' for x, y in pts), w=5, col=DNA) + ''.join(oval(x, y, 20, 16, '#f6c244', 3) + path(f'M{x - 20},{y + 4} Q{x},{y + 16} {x + 20},{y + 2} M{x - 19},{y - 6} Q{x},{y + 5} {x + 19},{y - 7}', w=4, col=DNA) for x, y in pts)
b += lab(650, 150, 'an opening', 575, 145, 438, 197, 26) + lab(650, 265, 'DNA thread', 575, 260, 372, 275, 26) + lab(650, 385, 'a spool', 590, 378, 398, 398, 26) + big(650, 415, '(protein)', 23) + lab(650, 500, 'double skin', 570, 492, 425, 455, 26)
save('expl.6.0', 'Inside the nucleus', b, 'Two metres of thread, wound on lots of tiny spools')
# ---------- 7 copy ----------
b = oval(185, 300, 160, 190, '#e6dbf6', 9, DNA) + f'<rect x="325" y="270" width="36" height="60" fill="#fff6e0"/>' + path('M70,290 q28,-50 56,0 t56,0 t56,0 t56,0', w=8, col=DNA) + path('M70,290 q28,50 56,0 t56,0 t56,0 t56,0', w=8, col='#b79be6') + big(180, 210, 'DNA', 28) + path('M130,385 q16,-16 32,0 t32,0 t32,0', w=7, col=SALT) + big(180, 432, 'copy (RNA)', 24) + stp('1', 90, 130)
b += path('M245,350 Q330,290 410,300', w=5) + arrow(390, 299, 425, 302) + path('M435,300 q16,-16 32,0 t32,0 t32,0', w=7, col=SALT) + stp('2', 480, 235)
b += arrow(540, 310, 575, 345) + path('M530,410 q16,-16 32,0 t32,0 t32,0 t32,0 t32,0 t32,0', w=7, col=SALT) + oval(620, 395, 42, 28, '#9fd6c9') + oval(620, 428, 54, 20, '#9fd6c9') + ''.join(circ(620 + dx, 360 + dy, 11, c) for dx, dy, c in ((0, 0, PROT), (16, -18, FAT), (38, -28, MIT), (62, -24, PROT), (84, -36, FAT))) + stp('3', 515, 455) + big(645, 490, 'ribosome', 25) + big(660, 280, 'new protein', 25)
save('expl.7.0', 'From DNA to a protein', b, 'The cell copies one part, and a ribosome builds from the copy', size=33)
# ---------- 8 no nucleus ----------
b = bact(330, 310, 500, 230) + lab(690, 130, 'wall', 660, 135, 535, 210, 26) + lab(690, 245, 'skin', 655, 240, 565, 268, 26) + lab(690, 360, 'jelly', 655, 352, 510, 340, 26) + lab(690, 480, 'loop of DNA', 615, 470, 378, 347, 26)
save('expl.8.0', 'A bacterium, cut open', b, 'No nucleus. The DNA is in the jelly.')
def rbc(x, y, rx=82, ry=74, f='#e2574c'): return oval(x, y, rx, ry, f, 6, '#a32c23') + f'<ellipse cx="{x}" cy="{y}" rx="{rx * .48}" ry="{ry * .46}" fill="#f0867c"/>'
b = oval(150, 290, 92, 92, '#f4a59d', 6, '#a32c23') + nuc(150, 290, 46) + arrow(258, 290, 300, 290) + oval(395, 290, 82, 82, '#ec7a70', 6, '#a32c23') + nuc(480, 232, 36) + arrow(505, 200, 535, 165, 5) + arrow(520, 290, 562, 290) + rbc(665, 290) + big(150, 430, 'young,', 26) + big(150, 462, 'with a nucleus', 26) + big(400, 430, 'pushes the', 26) + big(400, 462, 'nucleus out', 26) + big(665, 430, 'in the blood,', 26) + big(665, 462, 'without one', 26)
save('expl.8.1', 'How a red blood cell loses her nucleus', b, 'The last one is a little thinner in the middle', 32)
# ---------- 9 plant and animal ----------
def plant(x, y, w=330, h=330):
    b = box(x, y, w, h, 20) + f'<rect x="{x + 88}" y="{y + 75}" width="{w - 145}" height="{h - 135}" rx="34" fill="{VAC}" stroke="{INK}" stroke-width="4"/>' + nuc(x + 56, y + 62, 26)
    return b + ''.join(chl(x + dx, y + dy, .72, r) for dx, dy, r in ((130, 50, 0), (210, 50, 0), (280, 52, 0), (56, 140, 90), (56, 215, 90))) + mito(x + 100, y + h - 42, .62) + mito(x + 220, y + h - 42, .62)
b = plant(40, 110) + cell(600, 275, 165, 150, 10) + nuc(610, 280, 42) + mito(520, 220, .7, 20) + mito(690, 350, .7, -20) + mito(540, 355, .7, 10)
b += lab(95, 490, 'wall', 95, 465, 95, 432, 26) + lab(225, 490, 'bag of water', 225, 465, 225, 320, 26) + big(205, 95, 'plant cell', 28) + big(600, 95, 'your cell', 28) + lab(385, 540, 'chloroplast', 385, 513, 325, 165, 26)
b += lab(620, 490, 'nucleus', 620, 465, 618, 300, 26) + lab(680, 540, 'mitochondrion', 700, 513, 693, 358, 24)
save('expl.9.0', '', b)
# ---------- 10 shapes ----------
b = rbc(130, 180, 62, 58) + big(130, 285, 'red blood cell', 24)
b += f'<path d="M250,170 l60,-52 l90,14 l46,48 l-38,58 l-90,8Z" fill="{JEL}" stroke="{SKIN}" stroke-width="7" stroke-linejoin="round"/>' + nuc(350, 178, 20) + big(350, 285, 'cheek cell', 24)
b += f'<path d="M500,180 Q630,110 765,180 Q630,250 500,180Z" fill="#f4b3a5" stroke="{SKIN}" stroke-width="7"/>' + oval(630, 180, 30, 14, NUC, 4, DNA) + big(632, 285, 'a muscle cell of the gut', 23)
b += path('M165,430 L700,430', w=16, col=SKIN) + path('M165,430 L700,430', w=6, col=JEL) + ''.join(path(f'M130,430 L{x},{y}', w=8, col=SKIN) for x, y in ((60, 360), (45, 430), (65, 505), (150, 345), (150, 515))) + ''.join(path(f'M700,430 L{x},{y}', w=8, col=SKIN) for x, y in ((750, 385), (762, 430), (750, 478))) + cell(130, 430, 46, 42, 7) + nuc(130, 430, 18) + big(420, 400, 'nerve cell, with her long thin arm', 24)
save('expl.10.0', 'Four of your cells', b, 'In real life their sizes are very different')
rows = (('', 'plant', 'animal', 'fungus', 'bacterium'), ('cell wall', 1, 0, 1, 1), ('nucleus', 1, 1, 1, 0), ('chloroplasts', 1, 0, 0, 0), ('mitochondria', 1, 1, 1, 0), ('skin and DNA', 1, 1, 1, 1))
b = ''
for r, row in enumerate(rows):
    y = 130 + r * 76
    if r: b += line([(30, y - 46), (770, y - 46)], 2)
    for c, v in enumerate(row):
        x = 125 if c == 0 else 205 + c * 125
        b += big(x, y + 9, v, 26 if c == 0 else 25) if isinstance(v, str) else (path(f'M{x - 18},{y} l13,15 l26,-32', w=8, col='#2e8b3d') if v else line([(x - 13, y - 13), (x + 13, y + 13)], 6, f'stroke="{SALT}"') + line([(x - 13, y + 13), (x + 13, y - 13)], 6, f'stroke="{SALT}"'))
save('expl.10.1', 'Who has what', b, 'In a plant, only the cells of the green parts have chloroplasts')
# ---------- 11 standing up ----------
def firm(x, y, full, w=250, h=270):
    b = box(x, y, w, h, 18, lim=0 if full else 20)
    rx, ry = (88, 98) if full else (48, 56)
    b += oval(x + w / 2, y + h / 2, rx, ry, VAC) + circ(x + (46 if full else 64), y + (46 if full else 66), 13, NUC)
    if full: b += arrow(x + w / 2 + 20, y + h / 2, x + w - 14, y + h / 2) + arrow(x + w / 2 - 20, y + h / 2, x + 14, y + h / 2) + arrow(x + w / 2, y + h / 2 - 20, x + w / 2, y + 14) + arrow(x + w / 2, y + h / 2 + 20, x + w / 2, y + h - 14)
    return b
b = firm(80, 120, True) + firm(470, 120, False) + big(205, 430, 'bag full:', 28) + big(205, 464, 'it presses on the wall', 25) + big(595, 430, 'bag half empty:', 28) + big(595, 464, 'nothing presses', 25)
save('expl.11.0', 'The bag of water and the wall', b, 'The left one is firm, and the right one is soft')
def stem(x, up):
    b = table(500) + ''
    g = ''
    for r in range(5):
        for c in range(3):
            g += rect(c * 38, r * 50, 38, 50, WALL, 6) + (rect(c * 38 + 5, r * 50 + 5, 28, 40, VAC, 8) if up else oval(c * 38 + 19, r * 50 + 25, 8, 13, VAC, 3))
    return g
b = table(505) + path('M150,505 Q148,330 150,190', w=16, col='#4c8f3a') + ''.join(el(150 + d * 52, y, 48, 20, '#5fae4a', -24 * d) for d, y in ((-1, 210), (1, 250), (-1, 320), (1, 360))) + el(150, 160, 20, 44, '#5fae4a')
b += sc(stem(0, True), 262, 170, 1) + line([(158, 400), (258, 420)], 3) + line([(158, 380), (258, 172)], 3)
b += path('M520,505 Q515,330 560,290 Q620,260 640,390', w=16, col='#7d9a52') + ''.join(el(x, y, 20, 46, '#9db36a', r) for x, y, r in ((515, 410, 25), (548, 375, -15), (600, 335, 8), (645, 430, 0))) + sc(stem(0, False), 672, 170, 1) + line([(528, 480), (668, 420)], 3) + line([(528, 460), (668, 172)], 3)
b += big(200, 555, 'enough water', 28) + big(600, 555, 'too little water', 28) + big(318, 150, 'cells', 25) + big(728, 150, 'cells', 25)
save('expl.11.1', 'The same plant, and her cells seen very big', b, '', 32)
# ---------- 12 touch-me-not ----------
def joint(x, up):
    b = rect(x - 130, 130, 34, 260, '#8a5a3a', 8) + big(x - 113, 118, 'stem', 25)
    ang = 0 if up else 42
    b += f'<g transform="rotate({ang} {x - 96} 300)">' + path(f'M{x + 10},300 L{x + 170},300', w=14, col='#4c8f3a')
    for k in range(4): b += circ(x - 78 + k * 30, 284, 16, VAC) + (circ(x - 78 + k * 30, 316, 16, VAC) if up else circ(x - 78 + k * 30, 311, 9, '#dfeaf0'))
    return b + '</g>'
b = joint(190, True) + joint(580, False) + big(230, 160, 'before', 28) + big(640, 160, 'after a touch', 28) + big(200, 430, 'top and bottom', 25) + big(200, 460, 'both full', 25) + big(290, 275, 'leaf stalk', 25) + lab(560, 480, 'bottom cells', 545, 452, 522, 362, 25) + big(560, 510, 'lost their water', 25)
save('expl.12.1', 'Where the leaf stalk joins the stem', b, 'The full cells on top push the stalk down')
# ---------- 13 small ----------
def cube(x, y, n, u=70):
    b = ''; dx, dy = u * .5, u * .36
    for i in range(n):
        for j in range(n):
            b += poly([(x + i * u, y - j * u), (x + (i + 1) * u, y - j * u), (x + (i + 1) * u, y - (j + 1) * u), (x + i * u, y - (j + 1) * u)], '#ffcf7a')
            X, Y = x + n * u + i * dx, y - i * dy - j * u; b += poly([(X, Y), (X + dx, Y - dy), (X + dx, Y - dy - u), (X, Y - u)], '#e59a3c')
            X, Y = x + i * u + j * dx, y - n * u - j * dy; b += poly([(X, Y), (X + u, Y), (X + u + dx, Y - dy), (X + dx, Y - dy)], '#ffe3ad')
    return b
b = cube(120, 360, 1, 88) + cube(430, 360, 2, 88) + big(165, 400, '1 cm', 26) + big(518, 400, '2 cm', 26)
for x, l in ((185, ('6 squares outside', '1 cube inside', '6 squares for each')), (560, ('24 squares outside', '8 cubes inside', '3 squares for each'))): b += ''.join(big(x, 450 + k * 36, s, 27, SALT if k == 2 else INK) for k, s in enumerate(l))
save('expl.13.0', 'Twice as wide, but half the skin for each bit', b, '', 30)
def reach(x, y, r, d):
    return oval(x, y, r, r, '#f3b04d', 8, SKIN) + (circ(x, y, r - d, '#e6e1d6') if r > d else '') + ''.join(arrow(x + (r + 48) * math.cos(t), y + (r + 48) * math.sin(t), x + (r + 12) * math.cos(t), y + (r + 12) * math.sin(t), 5) for t in [math.pi / 4 * k for k in range(8)])
b = reach(165, 300, 52, 60) + reach(540, 300, 168, 60) + big(540, 296, 'no food', 27) + big(540, 328, 'gets here', 27) + big(165, 440, 'food gets', 27) + big(165, 472, 'everywhere', 27)
save('expl.13.1', 'A small cell, and one that grew too big', b, 'The arrows are food coming in through the skin')
# ---------- 14 big cells ----------
b = oval(400, 310, 330, 185, '#fdfdfd', 7) + circ(400, 310, 120, '#f6b93b') + oval(400, 208, 36, 10, '#fff3cf', 4) + big(640, 92, 'the living spot,', 26) + lab(640, 122, 'with her nucleus', 560, 134, 432, 204, 26) + lab(135, 520, 'yolk: stored food', 180, 492, 330, 350, 26) + lab(660, 520, 'egg white', 650, 492, 620, 370, 26)
save('expl.14.0', 'An egg, cut open', b, 'The whole yolk is one cell, if no chick has started to grow', 33)
# ---------- 15 amoeba ----------
def am(x, y, d, food, bub=False):
    f = f'<path d="{d}" transform="translate({x} {y})" fill="#d6e6f5" stroke="{SKIN}" stroke-width="6" stroke-linejoin="round"/>' + nuc(x - 38, y + 4, 20)
    return f + (circ(x + food[0], y + food[1], 27, WAT) if bub else '') + (circ(x + food[0], y + food[1], 15, GRN) if not bub or bub == 1 else ''.join(circ(x + food[0] + a, y + food[1] + c, 5, GRN) for a, c in ((-9, -6), (7, -8), (0, 8))))
D1 = 'M-95,0 C-100,-60 -40,-70 0,-55 C30,-45 40,-25 40,0 C40,30 20,60 -20,62 C-70,64 -92,40 -95,0Z'
D2 = 'M-95,0 C-100,-60 -40,-75 0,-62 C45,-62 85,-60 92,-42 C96,-28 60,-28 46,-18 C36,-8 36,10 46,18 C60,28 96,28 92,44 C84,62 40,62 -10,64 C-70,64 -92,40 -95,0Z'
D3 = 'M-95,0 C-100,-60 -40,-75 10,-62 C70,-58 108,-40 108,0 C108,42 70,62 -10,64 C-70,64 -92,40 -95,0Z'
b = ''
for k, (x, y, d, f, bb, s) in enumerate(((190, 190, D1, (95, 0), 0, 'she meets food'), (580, 190, D2, (72, 0), 0, 'two arms go round'), (190, 430, D3, (62, 0), 1, 'food in a bubble'), (580, 430, D3, (62, 0), 2, 'it gets broken up'))): b += am(x, y, d, f, bb) + stp(str(k + 1), x - 150, y - 60) + big(x, y + 102, s, 26)
save('expl.15.0', 'How an amoeba eats', b)
# ---------- 16 paramecium ----------
def para(hair=True):
    d = 'M120,330 C110,250 230,190 400,200 C560,205 680,250 690,310 C695,370 590,420 450,425 C330,430 300,385 230,400 C160,412 125,385 120,330Z'; b = ''
    for t in range(0, 360, 7):
        x, y = 405 + 292 * math.cos(math.radians(t)), 315 + 117 * math.sin(math.radians(t)); b += line([(round(x), round(y)), (round(x + 30 * math.cos(math.radians(t)) - 8), round(y + 26 * math.sin(math.radians(t))))], 3)
    return b + oval(405, 315, 292, 117, '#f4ead0', 7, SKIN)
def star(x, y, r, tubes=True): return ''.join(line([(x + (r + 2) * math.cos(a), y + (r + 2) * math.sin(a)), (x + (r + 28) * math.cos(a), y + (r + 28) * math.sin(a))], 7 if tubes else 3, f'stroke="{H2O}"') for a in [k * math.pi / 3 + .3 for k in range(6)]) + circ(x, y, r, VAC)
b = para() + path('M468,426 Q440,395 402,388 Q380,386 372,374', w=20, col='#c9a66b') + path('M462,418 Q436,393 400,386', w=3, col=INK) + star(225, 315, 22) + star(590, 315, 22) + oval(430, 305, 62, 32, NUC, 5, DNA) + ''.join(oval(x, y, 17, 15, WAT) + circ(x, y, 6, GRN) for x, y in ((322, 352), (290, 300), (505, 345)))
b += lab(160, 130, 'hairs (cilia)', 170, 142, 205, 195, 26) + lab(590, 130, 'pump', 590, 142, 590, 292, 26) + lab(205, 500, 'pump', 210, 475, 225, 338, 26) + lab(400, 130, 'nucleus', 402, 142, 425, 292, 26) + lab(420, 515, 'groove, with her mouth', 420, 488, 400, 388, 26) + lab(680, 500, 'skin', 672, 475, 622, 398, 26)
save('expl.16.0', 'A paramecium', b, 'About a fifth of a millimetre long')
b = ''
for x, r, s1, s2, t in ((140, 14, 'water collects', 'in the tubes', 1), (400, 46, 'the round bag', 'fills up', 1), (660, 10, 'it squeezes the', 'water outside', 0)):
    b += f'<rect x="{x - 110}" y="210" width="220" height="200" fill="#f4ead0"/>' + line([(x - 110, 210), (x + 110, 210)], 9, f'stroke="{SKIN}"') + star(x, 310, r, t) + big(x, 455, s1, 25) + big(x, 487, s2, 25)
b += f'<rect x="648" y="203" width="24" height="14" fill="#fff6e0"/>' + arrow(660, 292, 660, 150, 7, H2O) + big(400, 130, 'pond', 26) + big(265, 300, '→', 40) + big(530, 300, '→', 40)
save('expl.16.1', 'How the pump works', b, 'Then it starts again')
# ---------- 17 euglena ----------
b = f'<path d="M95,330 Q180,300 250,240 C380,160 560,190 640,290 C660,330 640,360 600,380 C470,440 300,430 210,370 Q150,340 95,330Z" fill="#dff0c8" stroke="{SKIN}" stroke-width="7"/>' + path('M632,300 q30,-60 55,-20 t50,-10 t40,-25', w=5) + circ(594, 292, 13, SALT) + circ(622, 310, 8, '#ffd84a') + ''.join(chl(x, y, .85, r) for x, y, r in ((260, 290, -30), (330, 245, -10), (330, 370, 20), (420, 232, 0), (440, 385, 0), (520, 255, 20), (530, 365, -20))) + nuc(410, 308, 36)
b += lab(250, 130, 'chloroplasts', 265, 142, 322, 232, 26) + lab(560, 130, 'red spot', 565, 142, 592, 278, 26) + lab(690, 470, 'light sensor', 680, 442, 626, 320, 26) + lab(705, 205, 'tail', 705, 215, 690, 268, 26) + lab(400, 500, 'nucleus', 400, 473, 408, 345, 26)
save('expl.17.0', 'A euglena', b, 'The tail is at the front, and it pulls her along')
# ---------- 18 moving in ----------
def bac(x, y, c=MIT, s=1): return f'<g transform="translate({x} {y}) scale({s})">{oval(0, 0, 36, 20, c)}<circle r="9" fill="none" stroke="{DNA}" stroke-width="5"/></g>'
b = ''
for k, (x, y, s) in enumerate(((180, 185, 'a small one outside'), (610, 185, 'now she’s inside'), (180, 430, 'she divides'), (610, 430, 'now: mitochondria'))):
    b += cell(x, y, 115, 84, 8) + nuc(x - 48, y, 27) + stp(str(k + 1), x - 138, y - 76) + big(x, y + 120, s, 26)
b += bac(355, 185) + arrow(405, 185, 440, 185) + bac(650, 190) + bac(215, 395) + bac(228, 455) + mito(645, 385, .68, 0, True) + mito(670, 430, .68, 0, True) + mito(638, 475, .68, 0, True)
save('expl.18.0', 'A bacterium who moved in and stayed', b, '')
# ---------- 19 first cell ----------
b = f'<circle cx="400" cy="300" r="172" fill="{WAT}"/>'
for k in range(36): t = math.pi * k / 18; c, s = math.cos(t), math.sin(t); b += line([(400 + 176 * c, 300 + 176 * s), (400 + 146 * c, 300 + 146 * s)], 4) + circ(round(400 + 182 * c), round(300 + 182 * s), 10, FAT)
for k in range(22): t = math.pi * k / 11; c, s = math.cos(t), math.sin(t); b += line([(400 + 104 * c, 300 + 104 * s), (400 + 132 * c, 300 + 132 * s)], 4) + circ(round(400 + 98 * c), round(300 + 98 * s), 10, FAT)
save('expl.19.0', 'A bubble of fat molecules in water', f'<rect x="0" y="80" width="800" height="450" fill="{WAT}"/>' + b + big(400, 296, 'water', 26) + big(400, 326, 'inside', 26), 'Two layers, tails in the middle, like a cell’s skin')
b = path('M160,210 q30,-44 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0', w=10, col=SALT) + big(400, 130, 'RNA: one thread, not two', 27) + arrow(400, 250, 250, 320) + arrow(400, 250, 550, 320) + big(230, 365, 'the links in order', 26) + big(230, 397, 'hold a message', 26) + big(570, 365, 'folded up, it can', 26) + big(570, 397, 'help others join', 26) + path('M505,480 q-40,-50 20,-50 q60,0 20,40 q-50,40 30,40 q70,0 40,-50 q-20,-30 20,-36', w=10, col=SALT) + path('M150,470 q20,-28 40,0 t40,0 t40,0 t40,0', w=10, col=SALT)
save('expl.19.1', 'Two things RNA can do', b)
b = f'<rect y="80" width="800" height="440" fill="#8fbfe0"/><rect y="470" width="800" height="60" fill="#8a7a66"/>' + poly([(310, 470), (345, 300), (335, 230), (375, 190), (425, 190), (462, 250), (450, 320), (495, 470)], '#cfc6b4') + ''.join(circ(380 + (k * 31) % 50, 180 - k * 11, 7, '#ffe08a') for k in range(8)) + line([(520, 330), (462, 330)], 4) + ''.join(circ(360 + (k * 41) % 90, 260 + (k * 37) % 180, 8, '#5b5346') for k in range(13))
b += big(650, 325, 'tiny holes', 27) + big(650, 357, 'in the rock', 27) + big(170, 190, 'warm water', 27) + big(170, 222, 'from below', 27) + line([(255, 190), (360, 165)], 4)
save('expl.19.2', 'A warm vent on the sea floor', b, 'Simple reactions can run in the holes')

# ---------- flashcards ----------
b = box(95, 190, 260, 220, 16) + oval(232, 300, 80, 66, VAC) + nuc(150, 250, 20) + cell(580, 300, 140, 110, 9) + nuc(585, 300, 38) + big(225, 460, 'from a leaf', 28) + big(580, 460, 'from your body', 28)
save('term.0', 'Two cells', b)
save('term.1', 'The skin around a cell', f'<ellipse cx="400" cy="310" rx="270" ry="190" fill="{JEL}" stroke="{SKIN}" stroke-width="22"/>' + nuc(400, 310, 66) + lab(150, 110, 'membrane', 175, 122, 215, 168, 30) + arrow(600, 90, 545, 180) + arrow(620, 420, 700, 500))
save('term.2', 'The jelly inside', cell(400, 310, 280, 195, 11) + nuc(270, 290, 58) + mito(420, 200, .9, 10) + mito(510, 390, .9, -20) + mito(330, 440, .9, 5) + big(500, 300, 'cytoplasm', 32))
save('term.3', 'The nucleus', cell(400, 310, 280, 195, 11) + nuc(380, 310, 110) + lab(640, 130, 'nucleus', 620, 142, 470, 240, 30), 'The thread inside is DNA')
b = cell(330, 310, 280, 195, 11) + nuc(260, 300, 62) + mito(430, 220, 1, 15) + mito(300, 430, 1, -8) + lab(690, 190, 'mitochondrion', 600, 183, 462, 218, 25) + lab(690, 400, 'nucleus', 635, 392, 308, 325, 25)
save('term.4', 'Two kinds of organelle', b)
save('term.6', 'Chloroplasts in a leaf cell', box(90, 130, 620, 360, 20) + ''.join(chl(185 + c * 142 + (r % 2) * 20, 205 + r * 104, 1.35, (-14, 10, 0)[(r + c) % 3]) for r in range(3) for c in range(4)) + lab(590, 545, 'chloroplast', 560, 520, 485, 435, 30))
save('term.7', 'The bag of water', box(130, 110, 540, 390, 22) + f'<rect x="235" y="175" width="385" height="262" rx="60" fill="{VAC}" stroke="{INK}" stroke-width="5"/>' + nuc(192, 195, 30) + big(428, 318, 'vacuole', 36) + chl(192, 300, .9, 90) + chl(192, 390, .9, 90), 'It takes up most of a plant cell')
save('term.8', 'Mitochondria', cell(400, 310, 290, 200, 11) + nuc(230, 300, 52) + mito(430, 190, 1.3, 12) + mito(540, 330, 1.3, -30) + mito(360, 420, 1.3, 6), 'One is called a mitochondrion')
b = f'<path d="M150,140 L150,470 L650,470 L650,140" fill="none" stroke="{INK}" stroke-width="8"/><rect x="154" y="220" width="244" height="246" fill="{WAT}"/><rect x="402" y="175" width="244" height="291" fill="{WAT}"/>' + ''.join(sd(x, y, 12) for x, y in scat(13, 490, 200, 140, 245, 40)) + ''.join(sd(x, y, 12) for x, y in ((190, 260), (230, 430))) + f'<line x1="400" y1="140" x2="400" y2="466" stroke="{SKIN}" stroke-width="10" stroke-dasharray="20 8"/>' + ''.join(arrow(320, y, 470, y, 8, H2O) for y in (270, 350, 430)) + arrow(470, 310, 360, 310, 5, '#7fb6e6') + big(275, 515, 'little dissolved', 26) + big(525, 515, 'a lot dissolved', 26)
save('term.9', 'More water goes to one side', b, 'The dashed orange line is a skin')
b = circ(400, 320, 220, WAT) + sc(am(0, 0, D2, (72, 0)), 330, 230, .9) + sc(para(), 275, 330, .38) + sc(f'<path d="M95,330 Q180,300 250,240 C380,160 560,190 640,290 C660,330 640,360 600,380 C470,440 300,430 210,370 Q150,340 95,330Z" fill="#8fd07a" stroke="{SKIN}" stroke-width="12"/>' + path('M632,300 q30,-60 55,-20 t50,-10 t40,-25', w=9) + circ(594, 292, 18, SALT), 245, 270, .3) + big(95, 180, 'amoeba', 27) + line([(145, 175), (250, 215)], 3) + big(690, 300, 'euglena', 27) + line([(640, 300), (455, 360)], 3) + big(690, 480, 'paramecium', 26) + line([(610, 470), (515, 455)], 3)
save('term.10', 'Three beings, each made of one cell', b, 'In real life their sizes are very different')
save('term.11', 'A bacterium', bact(400, 300, 540, 230) + lab(400, 500, 'DNA, loose in the jelly', 400, 470, 400, 345, 29))
save('term.12', 'An amoeba reaching for food', sc(am(0, 0, D2, (72, 0)), 380, 310, 2.3) + lab(690, 500, 'food', 672, 472, 560, 335, 30))
b = rect(40, 440, 720, 80, '#f0c04a', 6) + ''.join(line([(60 + k * 68, 440), (60 + k * 68, 480 if k % 10 else 500)], 5) for k in range(11)) + big(60, 425, '0', 27) + big(735, 425, '1 mm', 27) + big(400, 560, '1 millimetre, seen very big', 27)
b += ''.join(f'<rect x="{60 + k * 5.44:.1f}" y="385" width="4.6" height="15" rx="2" fill="#e2574c"/>' for k in range(125)) + big(400, 365, '125 red blood cells in a row', 28) + rbc(400, 210, 70, 66) + line([(330, 295), (470, 295)], 5) + line([(330, 284), (330, 306)], 5) + line([(470, 284), (470, 306)], 5) + big(600, 304, '8 micrometres', 27)
save('term.15', 'How wide is a red blood cell?', b)
b = ''.join(oval(150 + dx, 250 + dy, 34, 34, c) for dx, dy, c in ((-34, 20, '#f4f4f8'), (34, 20, '#f4f4f8'), (0, -8, SALT))) + big(150, 350, 'water', 28) + o2(400, 250).replace('r="12"', 'r="38"').replace('cx="390"', 'cx="366"').replace('cx="410"', 'cx="434"').replace('#e5e9f2', SALT) + big(400, 350, 'oxygen', 28) + hexa(650, 245, 62) + ''.join(circ(round(650 + 62 * math.cos(math.radians(60 * k))), round(245 + 62 * math.sin(math.radians(60 * k))), 17, SALT if k == 5 else '#4b5263') for k in range(6)) + big(650, 350, 'sugar', 28)
save('term.16', 'Three molecules', b, 'Each ball is an atom. Sugar has more than are shown.')
b = ''.join(line([(110 + k * 46, 210 + 50 * math.sin(k * .8)), (110 + (k + 1) * 46, 210 + 50 * math.sin((k + 1) * .8))], 5) for k in range(12)) + ''.join(circ(110 + k * 46, round(210 + 50 * math.sin(k * .8)), 20, (PROT, FAT, MIT, '#9fd6c9')[(k * 7) % 4]) for k in range(13)) + big(400, 320, 'a chain of small pieces', 27)
pp = [(330, 420), (365, 395), (405, 388), (440, 408), (445, 445), (412, 462), (378, 448), (372, 480), (405, 502), (445, 495), (475, 468), (480, 428), (470, 390)]
b += line(pp, 5) + ''.join(circ(x, y, 20, (PROT, FAT, MIT, '#9fd6c9')[(k * 7) % 4]) for k, (x, y) in enumerate(pp)) + big(620, 450, 'folded up', 27)
save('term.17', 'A protein', b)
b = ''
for k in range(23):
    y = 110 + k * 18; a = k * .42; x1, x2 = 400 + 90 * math.sin(a), 400 - 90 * math.sin(a); b += line([(x1, y), (400, y)], 6, f'stroke="{(SALT, H2O, GRN, FAT)[k * 3 % 4]}"') + line([(400, y), (x2, y)], 6, f'stroke="{(H2O, SALT, FAT, GRN)[k * 3 % 4]}"')
b += line([(round(400 + 90 * math.sin(k * .1), 1), 110 + k * 4.29) for k in range(93)], 9, f'stroke="{DNA}"') + line([(round(400 - 90 * math.sin(k * .1), 1), 110 + k * 4.29) for k in range(93)], 9, f'stroke="{DNA}"')
save('term.18', 'A very short piece of DNA', b, 'The order of the coloured links is the instruction')

# ---------- spotted, roots ----------
b = table(430) + big(200, 110, 'dry soil', 28) + big(600, 110, 'after watering', 28)
for x, up in ((200, 0), (600, 1)):
    b += (path(f'M{x},330 Q{x},250 {x},170', w=12, col='#4c8f3a') + ''.join(el(x + d * 50, y, 48, 20, '#5fae4a', -25 * d) for d, y in ((-1, 190), (1, 215), (-1, 260), (1, 285))) if up else path(f'M{x},330 Q{x - 5},210 {x + 75},270', w=12, col='#7d9a52') + ''.join(el(x + dx, y, 18, 44, '#9db36a', r) for dx, y, r in ((-28, 290, 28), (18, 275, -8), (48, 300, 6), (86, 318, 0)))) + poly([(x - 75, 330), (x + 75, 330), (x + 55, 430), (x - 55, 430)], '#c8683e')
save('spot.5', 'The same plant', b)
save('spot.1', 'The next morning, in the bowl', table(450) + f'<path d="M170,370 Q400,350 630,370 Q600,440 540,450 L260,450 Q200,440 170,370Z" fill="{H2O}" opacity=".45"/>' + ''.join(f'<path d="M{x - 42},{y} Q{x},{y - 46} {x + 42},{y} Q{x},{y + 22} {x - 42},{y}Z" fill="#f2b84a" stroke="#4f8a3a" stroke-width="7"/>' for x, y in ((250, 300), (350, 285), (450, 285), (550, 300), (300, 345), (400, 340), (500, 345), (350, 395), (450, 395))) + f'<path d="M140,240 Q150,440 270,452 L530,452 Q650,440 660,240" fill="none" stroke="#8b93a5" stroke-width="12" stroke-linecap="round"/>' + big(400, 170, 'mango pieces with salt', 28) + line([(400, 185), (400, 262)], 3) + big(400, 520, 'the water came out of the mango', 28))
save('spot.4', 'A green pond', f'<rect y="85" width="390" height="515" fill="#bfe3f5"/><path d="M0,300 Q190,270 390,300 L390,600 L0,600Z" fill="#7dbb5e"/>' + path('M40,400 q40,-14 80,0 t80,0 M180,490 q40,-14 80,0 t80,0', w=5, col='#5c9a44') + rect(190, 350, 26, 26, 'none', 4) + line([(216, 352), (432, 210)], 3) + line([(216, 376), (432, 420)], 3) + circ(580, 310, 175, '#dff0f7') + ''.join(circ(x, y, 27, '#6fb84e') for x, y in ((500, 230), (580, 200), (660, 240), (470, 320), (550, 290), (635, 320), (520, 395), (600, 405), (680, 380))) + big(580, 535, 'one drop, seen very big', 28))
save('spot.0', 'The same bunch of coriander', table(470) + herb(210, 300, False) + glass(210, 300) + herb(590, 300) + glass(590, 300) + big(210, 520, 'just put in water', 28) + big(590, 520, 'an hour later', 28))
b = cell(400, 310, 205, 180, 14) + nuc(400, 310, 62) + ''.join(arrow(*a, 7, c) for a, c in (((90, 200, 215, 245), H2O), ((90, 320, 190, 320), H2O), ((90, 440, 215, 385), H2O), ((585, 245, 700, 200), '#c0622a'), ((610, 320, 700, 320), '#c0622a'), ((585, 385, 700, 440), '#c0622a')))
b += big(85, 165, 'water', 27) + big(80, 295, 'oxygen', 27) + big(80, 485, 'sugar', 27) + big(715, 165, 'water', 27) + big(705, 295, 'waste', 27) + big(700, 485, 'salt', 27)
save('roots.0', 'Through her skin, all day and all night', b, 'Some things go in and some go out')

# ---------- steps ----------
def tum(x, y, s, w=130, h=150, f=WAT): return glass(x, y, w, h, f) + rect(x - 22, y + h * .48, 44, 40, '#fff', 4) + big(x, y + h * .48 + 31, s, 29)
save('setup.a1.0', 'Leave the bunch out overnight', table(400) + ''.join(path(f'M{230 + k * 9},{372 - k * 7} Q{350},{345 - k * 8} {470 + k * 22},{372 - (k % 3) * 22}', w=7, col='#7d9a52') + ''.join(circ(470 + k * 22 + a, 372 - (k % 3) * 22 + c, 15, '#9db36a') for a, c in ((0, 0), (20, 8), (10, -14))) for k in range(5)) + circ(640, 180, 62, '#fff') + line([(640, 180), (640, 140)], 6) + line([(640, 180), (612, 196)], 6) + big(640, 280, 'next morning', 26) + big(400, 460, 'by morning the leaves hang down', 27))
save('setup.a1.1', 'Half in each tumbler', table(470) + herb(210, 300, False) + glass(210, 300) + herb(590, 300, False) + glass(590, 300) + big(210, 515, 'plain water', 28) + big(590, 515, 'very salty water', 28), 'Which half will stand up?')
def ice(x, y, u=90): return f'<g opacity=".9">{cube(x, y, 1, u).replace("#ffcf7a", "#d8f0fa").replace("#e59a3c", "#a9d8ee").replace("#ffe3ad", "#f0fafe")}</g>'
save('setup.a2.0', 'Two cubes from the same tray', table(400) + ice(160, 400) + ice(500, 400) + big(220, 460, 'this one stays whole', 26) + big(570, 460, 'this one gets crushed', 26), 'Which will melt first?')
def kat(x, y): return f'<path d="M{x - 150},{y} Q{x - 130},{y + 95} {x - 60},{y + 100} L{x + 60},{y + 100} Q{x + 130},{y + 95} {x + 150},{y}Z" fill="#d5dae3" stroke="{INK}" stroke-width="5"/><ellipse cx="{x}" cy="{y}" rx="150" ry="26" fill="{WAT}" stroke="{INK}" stroke-width="5"/>'
def rais(x, y, big_=False): return (oval(x, y, 34, 24, '#8a4a3a') if big_ else oval(x, y, 23, 15, '#5a2a30') + path(f'M{x - 14},{y - 3} q7,-6 14,0 t14,0 M{x - 12},{y + 5} q6,-5 12,0 t12,0', w=3, col='#2c1218'))
b = kat(210, 290) + kat(590, 290) + ''.join(rais(210 + dx, 288 + dy, True) for dx, dy in ((-88, 0), (-20, -12), (-22, 14), (50, 4), (108, -4))) + rais(-99, -99) + ''.join(rais(590 + dx, 288 + dy) for dx, dy in ((-95, 0), (-45, -8), (-30, 12), (20, -2), (62, 8), (100, -4)))
b = b.replace('cx="260" cy="292"', 'cx="255" cy="278"') + rais(262, 308, True)
save('setup.a4.1', 'The next morning', table(390) + b + big(210, 450, 'plain water:', 27) + big(210, 482, 'big and smooth', 27) + big(590, 450, 'salt water:', 27) + big(590, 482, 'still wrinkled', 27), 'Measure 3 from each cup')
it = [('box', 'wall'), ('plastic sheet or zip bag', 'skin'), ('curd', 'jelly'), ('dough ball', 'nucleus'), ('green peas', 'chloroplasts'), ('rajma beans', 'mitochondria'), ('bag of water', 'big vacuole')]
b = ''
for k, (i, j) in enumerate(it):
    y = 120 + k * 64; b += big(470, y + 9, i, 27, INK, 'start') if 0 else big(330, y + 9, i, 27, INK, 'end') + arrow(352, y, 430, y, 5) + big(455, y + 9, j, 27, TEAL, 'start')
save('setup.a3.0', 'Kitchen thing, and the part it can stand for', b, 'You can choose other things', 31)
def models(fl=False):
    b = rect(50, 200, 310, 260, '#b98b5a', 10) + rect(68, 218, 274, 224, '#fdf8ea', 8) + rect(210, 235, 122, 190, VAC, 20) + circ(140, 290, 34, '#e0b36c') + ''.join(circ(x, y, 12, GRN) for x, y in ((95, 245), (150, 240), (185, 330), (90, 350), (120, 400), (185, 400))) + ''.join(oval(x, y, 16, 9, '#8c2f2f') for x, y in ((95, 312), (150, 360)))
    b += rect(440, 200, 310, 260, '#eaf3f8', 24) + rect(458, 226, 274, 218, '#fdf8ea', 20) + line([(446, 212), (744, 212)], 6, f'stroke="{H2O}"') + circ(590, 330, 38, '#e0b36c') + ''.join(oval(x, y, 17, 10, '#8c2f2f') for x, y in ((510, 270), (680, 280), (520, 400), (670, 400)))
    return b
b = models() + big(205, 170, 'plant cell, in a box', 27) + big(595, 170, 'animal cell, in a zip bag', 27) + big(270, 335, 'water', 24) + big(205, 500, 'plastic sheet under the curd', 24)
save('setup.a3.1', 'Build both cells', b, 'Brown ball: dough.  Green: peas.  Red: rajma.')
def flag(x, y, s, w, h=70, d=1): return line([(x, y), (x, y - h)], 5, 'stroke="#b98b5a"') + rect(x if d > 0 else x - w, y - h - 36, w, 38, '#fff', 3) + big(x + d * w / 2, y - h - 9, s, 24)
def tag(x, y, s, px, py): w = len(s) * 13 + 22; return line([(px, py), (x, y)], 5, 'stroke="#b98b5a"') + circ(px, py, 5, INK) + rect(x - w / 2, y - 19, w, 38, '#fff', 3) + big(x, y + 8, s, 24)
b = models() + tag(75, 160, 'wall', 58, 230) + tag(135, 112, 'mitochondrion', 95, 312) + tag(295, 135, 'nucleus', 142, 280) + tag(270, 300, 'vacuole', 270, 385) + tag(75, 505, 'skin', 72, 405) + tag(165, 505, 'jelly', 152, 430) + tag(287, 505, 'chloroplast', 185, 400)
b += tag(500, 150, 'skin', 480, 210) + tag(650, 150, 'nucleus', 592, 318) + tag(510, 505, 'jelly', 560, 420) + tag(660, 505, 'mitochondrion', 672, 404)
save('setup.a3.2', 'A paper flag on every part', b, '', 31)
def spoons(x, y, n): return big(x, y, n, 27)
b = table(420) + ''.join(tum(x, 200, s, 150, 200) for x, s in ((150, 'A'), (400, 'B'), (650, 'C'))) + big(150, 465, 'no salt', 27) + big(400, 465, '1 teaspoon', 27) + big(650, 465, '4 teaspoons', 27) + big(150, 160, 'plain water', 26) + big(400, 160, 'a little salt', 26) + big(650, 160, 'a lot of salt', 26)
save('setup.e1.0', 'Which strip will be the floppiest?', b, 'Guess first, and write down your reason')
b = ''.join(rect(70, 130 + k * 52, 250, 34, POT, 4) for k in range(6)) + line([(70, 470), (320, 470)], 4) + line([(70, 458), (70, 482)], 4) + line([(320, 458), (320, 482)], 4) + big(195, 510, '6 cm', 28) + big(195, 112, '6 strips, 1 cm wide', 25) + ''.join(tum(x, 230, s, 104, 170) for x, s in ((430, 'A'), (560, 'B'), (690, 'C'))) + big(430, 440, 'no salt', 24) + big(560, 440, '1 spoon', 24) + big(690, 440, '4 spoons', 24) + big(560, 190, '200 ml of water in each', 25)
save('setup.e1.1', 'A grown-up cuts. You fill and stir.', b, 'Stir C till you can’t see any salt')
b = line([(140, 100), (140, 460), (730, 460)], 6) + big(435, 545, 'minutes', 27) + ''.join(big(x, 495, s, 26) for x, s in ((140, '0'), (400, '20'), (660, '40'))) + ''.join(big(118, 470 - v * 12, str(v), 25, INK, 'end') for v in (0, 10, 20))
Y = lambda v: 460 - v * 12
for s, c, v in (('A', H2O, (1, 1, 2)), ('B', '#d99400', (2, 5, 8)), ('C', SALT, (2, 11, 24))): b += line([(140, Y(v[0])), (400, Y(v[1])), (660, Y(v[2]))], 7, f'stroke="{c}"') + ''.join(circ(x, Y(u), 9, c) for x, u in zip((140, 400, 660), v)) + big(700, Y(v[2]) + 10, s, 32, c)
save('setup.e1.4', 'How far the tip hangs down (mm)', b, 'Only an example. Yours will have your own numbers.', 31)
def egg(x, y, s, shell=False): return oval(x, y, 62 * s, 82 * s, '#fbf3dc' if shell else '#fdf0cf', 5) + (circ(x, y + 6, 30 * s, '#f2b84a') if not shell else '') + path(f'M{x - 62 * s},{y} Q{x},{y + 26 * s} {x + 62 * s},{y}', w=5, col=SALT)
b = egg(140, 280, 1) + egg(400, 280, 1.14) + egg(660, 280, .9) + big(140, 430, 'no shell', 27) + big(400, 430, 'after plain water', 27) + big(660, 430, 'after honey', 27) + big(140, 462, 'day 3', 25) + big(400, 462, 'day 4', 25) + big(660, 462, 'day 5', 25)
save('setup.e2.4', 'The same egg on three days', b, 'The red line is the string you measure with')
def card(x, y, s, f='#fff', w=150, h=200): return rect(x, y, w, h, f, 12) + ''.join(big(x + w / 2, y + h / 2 + 8 + (k - (len(s) - 1) / 2) * 32, t, 25) for k, t in enumerate(s))
save('setup.g1.3', 'Say the hardest one in your own words', card(120, 160, ('the clue', 'side'), '#fff', 220, 270) + arrow(365, 295, 435, 295) + card(460, 160, ('the answer', 'and why'), '#dff0ea', 220, 270), 'Cover the back, explain it, then check', 31)
b = card(70, 170, ('cards you', 'got right'), '#dff0ea', 230, 220) + ''.join(circ(420 + k * 72, 240, 30, '#ffd84a') + big(420 + k * 72, 251, 'E', 30) for k in range(3)) + ''.join(f'<circle cx="{420 + k * 72}" cy="240" r="30" fill="none" stroke="#9aa3b5" stroke-width="4" stroke-dasharray="8 7"/>' for k in (3, 4)) + big(565, 330, 'energy still left: 3', 27) + big(565, 364, 'energy spent: 2', 27)
save('setup.g2.2', 'Count both at the end', b, 'If any energy is left, the cell is still working')
def jar(x, c, n): return glass(x, 200, 140, 190, c, .8) + big(x, 440, f'day {n}', 27) + ''.join(path(f'M{x - 30 + k * 18},385 l{8 - k * 5},-50', w=4, col='#a98b4a') for k in range(4))
save('setup.p1.3', 'Put your four pictures in a row', ''.join(jar(110 + k * 193, c, n) for k, (c, n) in enumerate((('#d4ecf7', 1), ('#dfe6d2', 3), ('#d5dcb8', 5), ('#ccd5a6', 7)))), 'What changed, and who do you think is living there?')
def fil(x, y): return f'<path d="M{x - 110},{y} L{x + 110},{y} L{x + 26},{y + 120} L{x + 26},{y + 160} L{x - 26},{y + 160} L{x - 26},{y + 120}Z" fill="#dcecf5" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M{x - 90},{y + 8} L{x + 90},{y + 8} L{x},{y + 118}Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
b = fil(400, 230) + ''.join(oval(330 + k * 22, 222 - (k % 2) * 10, 11, 5, '#fff', 3) for k in range(7)) + big(400, 180, 'stop these: rice, sago, sand', 28, SALT) + arrow(400, 400, 400, 470, 7, H2O) + big(400, 515, 'let these through: water, salt', 28, TEAL)
save('setup.c1.0', 'What your filter has to do', b)
b = fil(190, 210) + big(190, 160, 'your filter', 28) + big(190, 420, 'stops what is', 26) + big(190, 452, 'too big', 26) + f'<g transform="translate(420 165) scale(.72)">{mem(70, 30, 460, ((140, 260), (320, 430)))}<path d="M165,62 L205,62 L205,234 L165,234Z M225,62 L240,62 L240,234 L225,234Z" fill="{PROT}" stroke="{INK}" stroke-width="5"/><path d="M345,62 L405,62 L415,234 L335,234Z" fill="{PROT}" stroke="{INK}" stroke-width="5"/></g>' + big(600, 160, 'a cell’s skin', 28) + big(600, 420, 'also has proteins that', 26) + big(600, 452, 'know sugar from salt', 26)
save('setup.c1.3', 'Two things that let some through', b)
# ---------- redrawn after the check ----------
EUG = f'<path d="M95,330 Q180,300 250,240 C380,160 560,190 640,290 C660,330 640,360 600,380 C470,440 300,430 210,370 Q150,340 95,330Z" fill="#dff0c8" stroke="{SKIN}" stroke-width="7"/>' + ''.join(chl(x, y, .85, r) for x, y, r in ((260, 290, -30), (330, 245, -10), (330, 370, 20), (420, 232, 0), (440, 385, 0), (520, 255, 20), (530, 365, -20))) + nuc(410, 308, 36)
save('term.14', 'A euglena', EUG + path('M632,300 q30,-60 55,-20 t50,-10 t40,-25', w=6) + circ(594, 292, 15, SALT) + lab(690, 400, 'one long tail', 690, 372, 690, 276, 28) + lab(560, 130, 'red spot', 565, 142, 592, 276, 28) + arrow(300, 490, 520, 490, 8, H2O) + big(410, 530, 'she swims this way', 27))
b = f'<path d="M90,120 L430,120 L430,480 L90,480Z" fill="{JEL}"/><rect x="90" y="120" width="62" height="360" fill="{WALL}"/><rect x="90" y="120" width="340" height="62" fill="{WALL}"/>' + path('M166,480 L166,196 L430,196', w=10, col=SKIN) + path('M90,480 L90,120 L430,120', w=5) + ''.join(line([(x, 184), (x + 26, 118)], 3, 'stroke="#6f9c40"') for x in range(150, 400, 36)) + ''.join(line([(152, y), (90, y + 26)], 3, 'stroke="#6f9c40"') for y in range(196, 440, 36)) + chl(300, 290, 1.1, 20) + chl(240, 400, 1.1, -30)
b += lab(330, 95, 'cell wall', 300, 102, 290, 146, 30) + lab(330, 245, 'skin', 302, 236, 262, 198, 28) + big(350, 440, 'jelly', 28) + cell(635, 310, 115, 100, 10) + nuc(635, 310, 34) + big(250, 525, 'corner of a plant cell', 26) + big(635, 460, 'your cell has', 26) + big(635, 492, 'only the skin', 26)
save('term.5', 'The stiff wall outside the skin', b)
def dkat(x, y): return f'<path d="M{x - 150},{y} Q{x - 130},{y + 95} {x - 60},{y + 100} L{x + 60},{y + 100} Q{x + 130},{y + 95} {x + 150},{y}Z" fill="#d5dae3" stroke="{INK}" stroke-width="5"/>'
rim = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="150" ry="36" fill="#aab2c2" stroke="{INK}" stroke-width="5"/><ellipse cx="{x}" cy="{y + 9}" rx="118" ry="20" fill="#c3c9d6"/>'
bits = ''.join(f'<g transform="translate({x} {y}) rotate({r})"><path d="M-17,10 L-10,-13 L14,-10 L18,9Z" fill="#e8f6fc" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>' for x, y, r in ((500, 300, 0), (540, 288, 40), (580, 292, 15), (622, 288, 70), (662, 298, 30), (522, 314, 60), (562, 316, 10), (602, 314, 35), (642, 316, 80), (580, 302, 50)))
two = table(390) + dkat(210, 300) + rim(210, 300) + ice(162, 314, 74) + dkat(590, 300) + rim(590, 300) + bits
save('flow.a2', 'The race begins', two + big(210, 460, 'one whole cube', 27) + big(590, 460, 'one crushed cube', 27), 'The same amount of ice in each')
save('setup.a2.2', 'One in each katori', two + big(210, 460, 'whole', 27) + big(590, 460, 'crushed', 27), 'Look every 5 minutes')
# hand, strip and ruler
b = f'<path d="M20,262 L120,238 Q172,232 196,250 L196,270 L120,300 L20,330Z" fill="#b87a4b" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + f'<path d="M176,244 L400,246 Q520,248 590,262 L588,296 Q516,282 400,280 L176,278Z" fill="{POT}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + f'<path d="M110,290 Q150,300 200,284 Q216,276 204,266 Q160,268 120,270Z" fill="#b87a4b" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += rect(612, 150, 62, 300, '#f0c04a', 4) + ''.join(line([(612, 244 + k * 9), (612 + (34 if k % 10 == 0 else 24 if k % 5 == 0 else 15), 244 + k * 9)], 3) for k in range(21)) + big(660, 252, '0', 22) + big(658, 342, '10', 22) + big(658, 432, '20', 22) + line([(400, 244), (608, 244)], 3, f'stroke="{SALT}" stroke-dasharray="10 8"') + big(370, 190, 'a fresh strip hardly hangs down', 27) + big(350, 350, 'hold about 1 cm of it', 26) + line([(210, 340), (186, 292)], 3) + big(645, 485, 'millimetres', 25)
save('setup.e1.2', 'How far does the tip hang down?', b, 'The red line is level with where you hold the strip')
# the old vinegar out, the egg stays in
b = table(480) + f'<path d="M110,400 Q125,478 200,480 L330,480 Q405,478 420,400Z" fill="#d5dae3" stroke="{INK}" stroke-width="5"/><ellipse cx="265" cy="400" rx="155" ry="24" fill="#e9e3c4" stroke="{INK}" stroke-width="5"/>'
b += f'<path d="M262,222 Q232,260 246,402 L272,402 Q262,280 290,240Z" fill="#e3dbb0" stroke="#b9ae7a" stroke-width="3"/>'
b += f'<g transform="translate(262 226) rotate(-62)"><path d="M0,0 L0,230 Q0,252 22,252 L138,252 Q160,252 160,230 L160,0" fill="#eef5f8" stroke="{INK}" stroke-width="5"/><path d="M3,0 L3,228 Q4,249 24,249 L60,249 L26,0Z" fill="#e3dbb0"/>{oval(84, 140, 50, 66, "#fdf0cf", 4)}<path d="M52,106 q18,-18 34,-4 M96,176 q16,2 24,-16" fill="none" stroke="#b7a98a" stroke-width="9" stroke-linecap="round"/><path d="M0,0 L0,230 Q0,252 22,252 L138,252 Q160,252 160,230 L160,0" fill="none" stroke="{INK}" stroke-width="5"/></g>'
b += path('M322,232 Q350,120 420,92', w=11, col='#8b93a5') + oval(328, 224, 30, 17, '#aab2c2', 4, INK, 30)
b += f'<path d="M640,480 L640,300 Q640,270 662,262 L662,215 L698,215 L698,262 Q720,270 720,300 L720,480Z" fill="#dff0f7" stroke="{INK}" stroke-width="5"/>' + rect(658, 200, 44, 20, SALT, 3) + rect(640, 345, 80, 70, '#fff', 2) + big(680, 375, 'fresh', 22) + big(680, 400, 'vinegar', 22) + lab(500, 105, 'spoon', 462, 100, 420, 96, 27) + big(265, 530, 'old vinegar', 27) + big(680, 530, 'goes in next', 27)
save('setup.e2.1', 'Old vinegar out, and the egg stays in', b, '', 32)
# glucose card: her skin, the sugar outside
b = f'<rect width="800" height="270" fill="{WAT}"/><rect y="390" width="800" height="210" fill="#f4b3a5"/>' + mem(230, 30, 790) + ''.join(hexa(x, y, 34) for x, y in ((130, 120), (290, 175), (420, 90), (560, 160), (690, 100))) + big(400, 30, '', 20) + lab(300, 60, 'glucose', 320, 72, 396, 84, 30) + big(400, 470, 'inside a muscle cell', 32) + lab(120, 440, 'her skin', 120, 412, 120, 372, 28)
open(f'{O}/g2-glucose.svg', 'w').write(wrap(b))
# the story: what goes on in the roots
b = table(470) + glass(190, 210, 190, 260, lvl=.72) + path('M188,400 Q186,250 200,170 Q220,110 285,170', w=8, col='#7d9a52') + path('M200,190 Q150,120 108,190', w=8, col='#8fa45c') + path('M193,240 Q245,200 268,262', w=8, col='#8fa45c') + ''.join(path(f'M188,396 Q{188 + k * 12},{420} {188 + k * 20},{446 - abs(k) * 4}', w=4, col='#d9c9a0') for k in (-2, -1, 0, 1, 2)) + ''.join(sd(x, y, 4) for x, y in scat(26, 112, 290, 156, 165))
b += rect(200, 425, 24, 20, 'none', 3) + line([(224, 425), (372, 110)], 3) + line([(224, 445), (372, 450)], 3) + f'<rect x="372" y="110" width="400" height="340" rx="14" fill="{WAT}" stroke="{INK}" stroke-width="5"/>'
for x in (410, 585): b += box(x, 200, 150, 160, 12, lim=14) + oval(x + 78, 286, 27, 25, VAC) + circ(x + 46, 246, 9, NUC)
b += ''.join(sd(x, y, 9) for x, y in ((395, 140), (455, 128), (520, 150), (590, 130), (655, 148), (735, 135), (752, 200), (392, 290), (750, 320), (400, 395), (460, 425), (530, 395), (600, 428), (690, 398), (740, 425)))
b += ''.join(arrow(x + 75, y1, x + 75, y2, 7, H2O) for x in (410, 585) for y1, y2 in ((256, 172), (316, 396))) + big(190, 515, 'salty water', 27) + big(572, 508, 'two of her root cells, seen very big', 26)
save('story.4', 'What is going on in her roots', b, 'Blue arrows: water going out.  Red dots: salt.')

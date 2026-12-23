"""Code-drawn set-up and spot-it pictures (batch h616) for Science units: flat everyday objects and plain diagrams.
python3 app/build/drawings_py/map_h616.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
RED, ORG, YEL, PURPLE, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#8a4fb3', '#4aa3df', '#5fae4a'
WATER, GREY, LGREY, PAPER, W, STEEL, WOOD, BROWN = '#bfe3f5', '#9aa0b4', '#d9dce6', '#fffdf5', '#ffffff', '#c9ced9', '#c9a778', '#8a6a45'
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s): return text(400, 40, s, 't')
def txt(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 11 + w * 2
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int(h // 46)): b += ln(x + 10, y + 36 + k * 46, x + w - 10, y + 36 + k * 46, '#c9d8ee', 1.5)
    return b
def table_top(y=470): return rect(0, y, 800, 600 - y, WOOD, 0) + ln(0, y, 800, y, INK, 4)
def sunburst(x, y, r=30):
    return ''.join(ln(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 6) for a in [k * math.pi / 4 for k in range(8)]) + circ(x, y, r, '#ffd84a')
def tomato(x, y, r=26, col=RED): return circ(x, y, r, col, 3.5) + pth(f'M{x-8},{y-r+3} l8,-8 l8,8', 'none', 3.5, '#2f7a3a')

# ---------- batch 1 ----------
# everyday-forces p2.1: clear cup, tissue inside, six seeds against the wall
U = 'sci.forces.everyday-forces.L4'
b = table_top(500)
b += poly([(250, 150), (550, 150), (520, 490), (280, 490)], '#e6f4fb', 5)
b += poly([(262, 230), (538, 230), (512, 482), (288, 482)], '#fbf3ea', 3, 'opacity=".95"')   # crumpled tissue filling the cup
b += ''.join(pth(f'M{x1},{y1} q14,-12 28,0 t28,0', 'none', 2.5, '#cdbfae') for x1, y1 in ((300, 280), (400, 300), (330, 350), (430, 380), (310, 430), (410, 450)))
seeds = [(272, 250), (276, 320), (284, 390), (290, 450), (528, 280), (520, 400)]
for sx, sy in seeds: b += elp(sx, sy, 11, 7, '#8a5a2b', 3, -20 if sx < 400 else 20)
b += txt(160, 300, 'clear cup', 22, a='middle') + arr(205, 310, 250, 330, INK, 3)
b += txt(640, 340, 'seeds pressed', 21, a='middle') + txt(640, 366, 'to the wall', 21, a='middle') + arr(590, 350, 538, 350, INK, 3)
b += txt(400, 540, 'tissue packed inside', 22) + arr(400, 515, 400, 440, INK, 3)
put(U, 'setup.p2.1', b + title('Seeds against the clear wall'))

# everyday-forces ch2.0: plastic parachute
U = 'sci.forces.everyday-forces.L4'
b = ''
b += poly([(220, 130), (580, 130), (600, 190), (200, 190)], '#ffffff', 5, 'fill-opacity=".55"')
b += pth('M220,130 L200,190 M580,130 L600,190', 'none', 3)
for x0, y0 in ((200, 190), (600, 190), (220, 130), (580, 130)): b += ln(x0, y0, 400, 420, INK, 3)
b += circ(400, 445, 26, '#e3b341', 4)
b += txt(400, 118, 'square of plastic bag', 22) + txt(130, 245, 'thread at', 21, a='middle') + txt(130, 270, 'each corner', 21, a='middle')
b += arr(170, 220, 205, 195, INK, 3) + txt(580, 360, 'threads joined', 21, a='middle') + txt(580, 385, 'below', 21, a='middle') + arr(520, 370, 420, 410, INK, 3)
b += txt(520, 455, 'coin', 22, a='start') + arr(515, 448, 435, 446, INK, 3) + txt(400, 530, 'coin tied to the joined threads', 22)
put(U, 'setup.ch2.0', b + title('The plastic-bag parachute'))

# how-toys-work spot.2: round-bottomed doll in three positions
U = 'sci.forces.how-toys-work.L4'
def doll(x, rot):
    # round base centre at (0,0) radius 46; body above; rolls about the base's lowest point (0,46)
    inner = circ(0, 0, 46, '#e8593b', 4) + pth('M-46,-8 Q0,10 46,-8', 'none', 3) + poly([(-28, -34), (28, -34), (20, -110), (-20, -110)], '#e8593b', 4) + circ(0, -130, 26, '#f3d9b0', 4) + pth('M-26,-136 Q0,-168 26,-136', '#1f2440', 3)
    return f'<g transform="translate({x} {420}) rotate({rot} 0 46)">{inner}</g>'
b = table_top(470)
b += doll(160, -24) + doll(400, 0) + doll(640, 24)
b += txt(160, 530, 'leans', 22) + txt(400, 530, 'upright', 22) + txt(640, 530, 'leans', 22)
b += pth('M110,230 Q160,190 210,230', 'none', 4, INK, 'marker-end="url(#a)"') + pth('M690,230 Q640,190 590,230', 'none', 4, INK, 'marker-end="url(#a)"')
b += txt(400, 90, 'it rocks and comes back to stand upright', 22)
put(U, 'spot.2', b + title('A round-based doll, three positions'))

# weight-and-mass spot.0: pan of tomatoes hanging from a spring balance
U = 'sci.gravity.weight-and-mass.L3'
b = ln(400, 60, 400, 90, INK, 5) + circ(400, 70, 14, W, 4)
b += rect(352, 100, 96, 170, '#f6e3b0', 4, 16) + rect(366, 114, 28, 140, W, 3, 6) + rect(372, 160, 16, 94, '#e8593b', 0, 4) + ''.join(ln(396, 130 + k * 20, 412, 130 + k * 20, INK, 3) for k in range(7))
b += ln(400, 270, 400, 300, INK, 5) + circ(400, 310, 10, W, 4)
b += ln(400, 320, 250, 480, INK, 3.5) + ln(400, 320, 550, 480, INK, 3.5)
b += pth('M240,480 L560,480 Q545,545 400,555 Q255,545 240,480Z', STEEL, 5) + ln(252, 492, 548, 492, INK, 3)
for x, y in ((300, 455), (352, 450), (404, 452), (456, 450), (508, 455), (326, 405), (378, 400), (430, 402), (482, 405)): b += tomato(x, y, 26)
b += txt(500, 200, 'spring balance', 22, a='start') + arr(490, 195, 458, 195, INK, 3)
b += txt(500, 232, 'the spring stretches', 20, a='start') + txt(500, 256, 'more for a heavier load', 20, a='start')
b += txt(170, 440, 'tomatoes', 22, a='middle') + arr(220, 440, 270, 452, INK, 3) + txt(620, 535, 'steel pan', 22, a='start') + arr(612, 530, 560, 520, INK, 3)
put(U, 'spot.0', b + title('Weighing tomatoes on a spring balance'))

# dna-and-rna a3.1: scissors, introns and exons
U = 'sci.genetics.dna-and-rna.L5'
b = notebook(40, 150, 720, 330)
cols = [('exon', '#4aa3df', 80), ('intron', '#b9bcc8', 110), ('exon', '#f28c28', 80), ('intron', '#b9bcc8', 140), ('exon', '#8a4fb3', 90)]
x = 70; seq = []
for kind, c, w_ in cols:
    seq.append((x, w_, kind, c)); b += rect(x, 270, w_, 56, c, 4, 6); x += w_ + 6
b += txt(seq[1][0] + 55, 255, 'intron', 21) + txt(seq[3][0] + 70, 255, 'intron', 21)
for i in (0, 2, 4): b += txt(seq[i][0] + seq[i][1] / 2, 255, 'exon', 21)
# dashed cut lines
for cx_ in (seq[1][0] - 3, seq[1][0] + 113, seq[3][0] - 3, seq[3][0] + 143): b += ln(cx_, 275, cx_, 345, RED, 3, '6 6')
b += txt(400, 200, 'cut out the grey introns, keep the coloured exons in order', 22)
# scissors: two blades and two rings, open
b += f'<g transform="translate(153 425) rotate(-90)">' + poly([(0, 0), (110, -10), (110, -3)], STEEL, 3.5) + poly([(0, 0), (110, 10), (110, 3)], STEEL, 3.5) + ln(0, 0, -50, -22, INK, 5) + ln(0, 0, -50, 22, INK, 5) + circ(-66, -26, 18, '#e8593b', 5) + circ(-66, 26, 18, '#e8593b', 5) + circ(0, 0, 5, INK, 1) + '</g>'
put(U, 'setup.a3.1', b + title('Scissors: exons stay, introns go'))

# fair-tests spot.0: steel bowl with water and cut brinjal
U = 'sci.how-we-know.fair-tests.L3'
b = table_top(430)
b += pth('M150,300 L650,300 Q640,430 560,440 L240,440 Q160,430 150,300Z', STEEL, 5) + elp(400, 300, 250, 34, '#e8f1f6', 4) + elp(400, 304, 232, 26, '#9fd0ea', 0)
for x, y, r in ((300, 304, -10), (360, 312, 15), (430, 300, -25), (500, 310, 5)):
    b += f'<g transform="translate({x} {y}) rotate({r})">' + elp(0, 0, 26, 12, '#5b2a6e', 3.5) + elp(0, 0, 20, 8, '#f6efc8', 0) + pth('M-26,0 Q-30,0 -26,3 M26,0 Q30,0 26,3', 'none', 0) + '</g>'
    b += ln(x - 22, y - 2, x + 22, y - 2, '#7a3b8a', 3) if False else ''
b += txt(400, 500, 'steel bowl', 22) + txt(700, 255, 'water', 22) + arr(690, 262, 640, 295, INK, 3) + txt(400, 232, 'cut pieces of brinjal', 22) + arr(400, 240, 400, 285, INK, 3)
b += txt(700, 510, 'kitchen counter', 21)
put(U, 'spot.0', b + title('Brinjal pieces in a bowl of water'))

# measuring-things a3.2: guess and measured table
U = 'sci.how-we-know.measuring-things.L4'
b = notebook(100, 70, 600, 465)
x0, y0 = 140, 120
b += rect(x0, y0, 520, 56, '#dfe9f7', 4) + ln(400, y0, 400, y0 + 56 + 5 * 56, INK, 3) + ln(580, y0, 580, y0 + 56 + 5 * 56, INK, 3)
for r in range(1, 7): b += ln(x0, y0 + 56 * r, x0 + 520, y0 + 56 * r, INK, 3)
b += rect(x0, y0, 520, 56 * 7, 'none', 4)
b += txt(270, y0 + 38, 'guess', 24, w=700) + txt(490, y0 + 38, 'measured', 24, w=700) + txt(620, y0 + 38, 'close?', 22, w=700)
rows = (('about 20 cm', '23 cm', 1), ('about 30 cm', '45 cm', 0), ('about 10 cm', '11 cm', 1), ('about 50 cm', '48 cm', 1), ('about 15 cm', '25 cm', 0), ('about 40 cm', '38 cm', 1))
for i, (g, m, ok) in enumerate(rows):
    y = y0 + 56 * (i + 1) + 38; b += txt(270, y, g, 21) + txt(490, y, m, 21)
    b += pth(f'M606,{y-10} l10,11 l20,-24', 'none', 7, '#2a9d5c') if ok else ln(606, y - 16, 632, y + 4, '#d7263d', 0)
b += txt(400, 570, 'a tick beside each guess that was close', 21)
put(U, 'setup.a3.2', b + title('Guess first, then measure'))

# city-nature ch1.2: torch with orange paper over the front, foil lining in the shade
U = 'sci.habitats.city-nature.L3'
b = ''
b += poly([(180, 270), (440, 270), (440, 330), (180, 330)], '#2b2f45', 5)      # torch body
b += rect(180, 280, 90, 40, '#e8593b', 0) if False else ''
b += poly([(440, 255), (440, 345), (520, 400), (520, 200)], '#e3e6ee', 5)     # shade (cone)
b += poly([(448, 266), (448, 334), (508, 372), (508, 228)], '#f2f2f2', 0)      # foil lining inside
b += ''.join(ln(454, 270 + k * 18, 504, 250 + k * 28, '#ffffff', 3) for k in range(0, 4))
b += rect(514, 200, 14, 200, '#f28c28', 4, 3, 'fill-opacity=".85"')           # orange paper over the front
b += poly([(528, 290), (700, 210), (700, 390)], '#f28c28', 0, 'fill-opacity=".28"')
b += circ(150, 300, 18, '#c9ced9', 4) + rect(260, 262, 14, 76, '#c9ced9', 3, 3)  # button strip
b += txt(450, 160, 'orange paper over the front', 21) + arr(480, 170, 518, 205, INK, 3)
b += txt(370, 450, 'foil lining inside the shade', 21) + arr(420, 430, 460, 385, INK, 3)
b += txt(180, 380, 'torch', 22) + arr(190, 360, 215, 335, INK, 3)
b += txt(620, 440, 'a soft orange glow', 21)
put(U, 'setup.ch1.2', b + title('A torch with a shade'))

# sleep ch1.1: road edge with ridges of folded paper
U = 'sci.health.sleep.L4'
b = poly([(0, 600), (800, 600), (800, 250), (0, 250)], '#8e93a3', 0)
b += rect(0, 90, 800, 200, '#6fae5a', 0) + ln(0, 290, 800, 290, INK, 4)
b += rect(0, 290, 800, 30, '#e8e8e8', 0) + ln(0, 320, 800, 320, '#fff6e0', 4)  # edge line
b += ln(0, 320, 800, 320, INK, 3) + ln(0, 520, 800, 520, '#fffdf5', 8, '40 30')
for k in range(9):
    x = 40 + k * 85
    b += poly([(x, 322), (x + 44, 322), (x + 36, 306), (x + 8, 306)], '#ffffff', 3.5)
    b += rect(x + 4, 322, 40, 9, '#e0e3ea', 2.5)
for k in range(8): b += arr(40 + k * 85 + 44, 355, 40 + (k + 1) * 85, 355, '#2a9d5c', 3) if False else ''
b += arr(50, 372, 130, 372, INK, 3) + arr(130, 372, 50, 372, INK, 3) + txt(90, 405, 'same gap', 21)
b += txt(400, 480, 'ridges of folded paper stuck along the road edge', 22) + txt(600, 200, 'grass verge', 22) + txt(400, 570, 'a toy car rolled over the ridges would rumble', 20)
put(U, 'setup.ch1.1', b + title('Rumble ridges along the edge'))

# measuring-things ch2.0: nail through the middle of a cup's base
U = 'sci.how-we-know.measuring-things.L4'
b = table_top(480)
b += poly([(250, 480), (550, 480), (510, 230), (290, 230)], '#e6f4fb', 5)
b += txt(400, 395, 'cup, upside down', 21) if False else ''
b += pth('M250,480 Q400,515 550,480', 'none', 5)
b += elp(400, 230, 110, 20, '#cfe3ee', 4)
b += circ(400, 230, 5, RED, 1.5)
b += poly([(396, 150), (404, 150), (404, 222), (400, 232), (396, 222)], '#9aa0b4', 3) + rect(380, 140, 40, 12, '#9aa0b4', 3.5, 3)
b += arr(400, 70, 400, 122, INK, 4) + txt(540, 100, 'push the nail down', 21, a='start')
b += txt(400, 540, 'through the middle of the bottom', 22) + txt(130, 300, 'plastic cup', 22) + arr(190, 300, 262, 330, INK, 3)
b += txt(600, 200, 'middle of the', 21, a='start') + txt(600, 224, 'bottom', 21, a='start') + arr(595, 228, 410, 232, INK, 3)
put(U, 'setup.ch2.0', b + title('Make a hole in the middle'))

# models-and-diagrams a2.0: tomato cut across
U = 'sci.how-we-know.models-and-diagrams.L3'
b = rect(60, 460, 680, 60, '#e8eef5', 4, 30) if False else ''
b += elp(400, 330, 260, 40, '#fff6ee', 4) if False else ''
b += elp(400, 520, 300, 40, '#fffdf5', 4) + elp(400, 330, 220, 220, '#e8593b', 5) if False else ''
b += elp(400, 500, 320, 50, '#fffdf5', 4)
b += circ(400, 310, 200, '#e8593b', 5) + circ(400, 310, 178, '#f58a6a', 3)
# six chambers: wedges with seeds in jelly
for k in range(6):
    a = math.radians(60 * k + 30)
    cx_, cy_ = 400 + math.cos(a) * 88, 310 + math.sin(a) * 88
    b += f'<g transform="translate({cx_:.1f} {cy_:.1f}) rotate({60*k+30})">' + elp(0, 0, 50, 34, '#f4d36a', 3) + ''.join(elp(sx, sy, 7, 4.5, '#fff3c4', 1.5, r) for sx, sy, r in ((-22, -8, 20), (-6, 10, -30), (8, -10, 10), (24, 6, -20), (14, 16, 40))) + '</g>'
b += circ(400, 310, 30, '#f6d3b8', 3) + ''.join(ln(400 + math.cos(math.radians(60 * k)) * 30, 310 + math.sin(math.radians(60 * k)) * 30, 400 + math.cos(math.radians(60 * k)) * 178, 310 + math.sin(math.radians(60 * k)) * 178, '#f58a6a', 0) for k in range(6))
b += txt(670, 190, 'seeds in jelly', 22) + arr(620, 200, 500, 260, INK, 3) + txt(110, 180, 'skin', 22) + arr(150, 190, 222, 250, INK, 3) + txt(110, 400, 'separate', 22) + txt(110, 426, 'chambers', 22) + arr(160, 380, 275, 330, INK, 3)
put(U, 'setup.a2.0', b + title('A tomato cut across'))

# questioning-evidence spot.1: toothpaste tube
U = 'sci.how-we-know.questioning-evidence.L3'
b = ''
b += poly([(180, 260), (560, 240), (560, 360), (180, 340)], '#f4f4fb', 5)           # tube body lying down
b += poly([(180, 260), (140, 290), (140, 310), (180, 340)], '#f4f4fb', 5) if False else ''
b += rect(560, 262, 40, 76, '#e8593b', 5, 4) + rect(600, 276, 22, 48, '#e8593b', 5, 3)    # shoulder + cap
b += poly([(180, 260), (150, 265), (150, 335), (180, 340)], '#c9ced9', 4) + ln(160, 268, 160, 332, INK, 3)   # crimped end
b += rect(200, 270, 340, 20, '#4aa3df', 0, 0, 'transform="rotate(-3 200 270)"')
b += rect(200, 318, 340, 14, '#4aa3df', 0, 0, 'transform="rotate(3 200 318)"') if False else ''
b += f'<g transform="rotate(-3 370 300)">' + txt(370, 308, 'Fresh Smile', 30, '#1f2440', 'middle', 800) + '</g>'
b += f'<g transform="rotate(-3 370 300)">' + txt(370, 336, 'recommended by experts', 15, '#1f2440', 'middle', 600) + '</g>'
b += arr(440, 470, 400, 345, INK, 3) + txt(440, 510, 'tiny print: who are the experts,', 22) + txt(440, 538, 'and what did they find out?', 22)
b += txt(400, 150, 'Ask: what is the evidence?', 26) + txt(400, 190, 'A claim on a label is not yet a reason.', 21)
put(U, 'spot.1', b + title('A claim on a tube'))

# molecules-of-life a1.2: strip of 12 beads, four colours, brackets of three
U = 'sci.life-chemistry.molecules-of-life.L5'
b = notebook(30, 120, 740, 360)
cols = ['#e8593b', '#4aa3df', '#f6c744', '#5fae4a']
seq = [0, 1, 2, 1, 3, 0, 2, 2, 0, 3, 1, 1]
b += ln(70, 270, 730, 270, INK, 4)
for i, c in enumerate(seq): b += circ(90 + i * 54.5, 270, 22, cols[c], 4)
for g in range(4):
    x1, x2 = 90 + g * 3 * 54.5 - 26, 90 + (g * 3 + 2) * 54.5 + 26
    b += pth(f'M{x1},235 Q{x1},222 {x1+10},222 L{(x1+x2)/2-10},222 Q{(x1+x2)/2},222 {(x1+x2)/2},212 Q{(x1+x2)/2},222 {(x1+x2)/2+10},222 L{x2-10},222 Q{x2},222 {x2},235', 'none', 4)
    b += txt((x1 + x2) / 2, 195, f'group {g+1}', 20)
b += txt(400, 340, 'every 3 beads together = one group', 24)
for i, (c, n) in enumerate(zip(cols, ('red', 'blue', 'yellow', 'green'))): b += circ(160 + i * 150, 410, 16, c, 3.5) + txt(185 + i * 150, 418, n, 20, a='start')
put(U, 'setup.a1.2', b + title('A strip of 12 beads'))

# viruses a2.0: row of ten shapes
U = 'sci.microorganisms.viruses.L4'
b = notebook(30, 150, 740, 280)
def shp(k, x, y):
    c = ('#e8593b', '#4aa3df', '#f6c744', '#8a4fb3')[k]
    if k == 0: return circ(x, y, 26, c, 4)
    if k == 1: return rect(x - 25, y - 25, 50, 50, c, 4, 3)
    if k == 2: return poly([(x, y - 30), (x + 30, y + 22), (x - 30, y + 22)], c, 4)
    return poly([(x + 30 * math.sin(math.radians(36 * j)) * (1 if j % 2 == 0 else .45), y - 30 * math.cos(math.radians(36 * j)) * (1 if j % 2 == 0 else .45)) for j in range(10)], c, 4)
for i in range(10): b += shp(i % 4, 106 + i * 68, 270)
b += txt(400, 350, 'circle, square, triangle, star, then again', 22) + txt(400, 395, 'ten shapes in a row', 22)
put(U, 'setup.a2.0', b + title('A pattern of ten shapes'))

def plain(x, y, s_, size=21, col=INK, a='middle', w=600): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s_}</text>'
# invisible-light: remote pointed at phone camera (spot.2 and a1.0)
def remote_phone(glow_txt, ttl):
    b = ''
    b += f'<g transform="translate(110 330)">' + rect(0, 0, 220, 70, '#2b2f45', 5, 14) + ''.join(circ(40 + k * 34, 35, 10, c, 3) for k, c in enumerate((RED, '#9aa0b4', '#9aa0b4', '#4aa3df', '#5fae4a'))) + circ(222, 35, 8, '#5b2a6e', 3) + '</g>'
    b += ln(340, 365, 480, 330, '#8a4fb3', 3, '4 10') + ln(340, 365, 480, 400, '#8a4fb3', 3, '4 10') + ln(340, 365, 480, 365, '#8a4fb3', 3, '4 10')
    b += f'<g transform="translate(480 150)">' + rect(0, 0, 180, 330, '#2b2f45', 5, 24) + rect(14, 34, 152, 262, '#12162b', 3, 6) + circ(90, 18, 5, '#6a6f8a', 1.5) + '</g>'
    b += '<radialGradient id="gl"><stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="#d9a8ff"/><stop offset="1" stop-color="#8a4fb3" stop-opacity="0"/></radialGradient>'
    b += '<circle cx="540" cy="340" r="42" fill="url(#gl)"/>'
    b += plain(570, 280, 'camera on', 18, '#9aa0b4') + txt(220, 300, 'remote control', 22)
    b += txt(130, 470, 'press a button', 21, a='start') + arr(180, 455, 180, 410, INK, 3)
    b += txt(400, 110, glow_txt, 23) + txt(400, 540, 'the dotted line stands for light our eyes cannot see', 20)
    return b + title(ttl)
put('sci.light.invisible-light.L5', 'spot.2', remote_phone('a purple spot shows on the screen', 'Remote control seen by a phone camera'))
put('sci.light.invisible-light.L5', 'setup.a1.0', remote_phone('look for a purple glow on the screen', 'Point the remote at the camera'))

# light-in-space spot.0: shaft of window light with dust
U = 'sci.light.light-in-space.L4'
import random
rnd = random.Random(7)
BEAM = [(210, 75), (210, 240), (450, 480), (615, 480)]
def inside(p, poly_):
    x, y = p; c = False
    for (x1, y1), (x2, y2) in zip(poly_, poly_[1:] + poly_[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
b = rect(0, 0, 800, 600, '#3a3f5e', 0) + poly([(0, 480), (800, 480), (800, 600), (0, 600)], '#2c3048', 0)
b += rect(60, 70, 150, 170, '#ffeeb0', 6) + ln(135, 70, 135, 240, INK, 5) + ln(60, 155, 210, 155, INK, 5)
b += poly(BEAM, '#fff2c0', 0, 'fill-opacity=".26"') + poly([(450, 480), (615, 480), (690, 548), (525, 548)], '#fff2c0', 0, 'fill-opacity=".5"')
n = 0
while n < 90:
    p = (rnd.uniform(215, 615), rnd.uniform(80, 480))
    if inside(p, BEAM): b += circ(p[0], p[1], rnd.choice((1.6, 2.2, 3)), '#ffffff', 0); n += 1
b += plain(135, 275, 'window', 22, '#ffffff') + plain(640, 330, 'dust specks glow', 22, '#ffffff') + plain(640, 358, 'inside the light', 22, '#ffffff') + arr(600, 380, 520, 400, '#ffffff', 3)
b += plain(400, 580, 'in a dim room the beam shows because dust lights up', 20, '#ffffff')
put(U, 'spot.0', b)

# reflection spot.1: ceiling of mirror pieces
U = 'sci.light.reflection.L3'
b = rect(0, 0, 800, 600, '#2a2440', 0)
rnd = random.Random(3)
for r in range(10):
    for c in range(14):
        x = 20 + c * 56 + (28 if r % 2 else 0); y = 60 + r * 46 + rnd.uniform(-3, 3)
        col = rnd.choice(('#d8ecff', '#ffe9b0', '#ffffff', '#bfe3f5', '#ffd0a0'))
        b += poly([(x - 20, y - 8), (x + 8 + rnd.uniform(-3, 3), y - 18), (x + 22, y + 4), (x - 6, y + 16)], col, 2, 'stroke-opacity=".6"')
b += rect(120, 535, 560, 55, '#2a2440', 0, 14, 'fill-opacity=".9"')
b += plain(400, 568, 'a lamp lights thousands of tiny mirror pieces', 21, '#ffffff')
put(U, 'spot.1', b)

# refraction a3.2: small upside-down window and tree on paper
U = 'sci.light.refraction.L3'
def window_tree(): return rect(-70, -90, 140, 180, '#cfe9ff', 5) + rect(-8, 20, 16, 70, '#8a6a45', 3) + circ(0, -5, 38, '#5fae4a', 4)
b = ''
b += f'<g transform="translate(130 210)">{window_tree()}</g>' + txt(130, 335, 'window with a tree', 21)
b += rect(285, 150, 18, 120, '#9aa0b4', 4, 3) if False else ''
b += elp(330, 260, 14, 70, '#bfe3f5', 4) + txt(330, 360, 'lens', 21)
b += ln(190, 190, 330, 235, '#f6c744', 2.5, '6 5') + ln(190, 240, 330, 255, '#f6c744', 2.5, '6 5') + ln(190, 270, 330, 285, '#f6c744', 2.5, '6 5')
b += ln(330, 235, 560, 292, '#f6c744', 2.5, '6 5') + ln(330, 255, 560, 270, '#f6c744', 2.5, '6 5') + ln(330, 285, 560, 255, '#f6c744', 2.5, '6 5')
b += rect(560, 190, 16, 150, W, 4, 2) + txt(600, 380, 'white paper', 21)
b += f'<g transform="translate(545 265) rotate(180) scale(.34)">{window_tree()}</g>' if False else ''
b += f'<g transform="translate(610 265) rotate(180) scale(.34)">{window_tree()}</g>' + txt(640, 150, 'tiny and', 21) + txt(640, 176, 'upside down', 21) + arr(620, 190, 612, 225, INK, 3)
put(U, 'setup.a3.2', b + title('A small upside-down picture'))

# light-sources spot.2 : skip (bus + car) -- see report
# shadows spot.0: pencil and water bottle with shadows lying side by side
U = 'sci.light.shadows.L5'
b = rect(0, 0, 800, 330, '#cfe9ff', 0) + rect(0, 330, 800, 270, '#d8c7a5', 0) + ln(0, 330, 800, 330, INK, 4)
b += poly([(262, 418), (314, 418), (500, 462), (470, 450)], '#4a4f6a', 0, 'fill-opacity=".7"')
b += poly([(560, 414), (582, 414), (700, 440), (684, 432)], '#4a4f6a', 0, 'fill-opacity=".7"')
b += '<g transform="translate(0 82)">' + rect(260, 150, 56, 186, '#d6efff', 5, 12) + rect(276, 118, 24, 36, '#d6efff', 5, 6) + rect(272, 106, 32, 16, '#4aa3df', 4, 4) + rect(266, 220, 44, 100, '#9fd0ea', 0, 6)
b += rect(560, 180, 22, 150, '#f6c744', 4) + poly([(560, 180), (582, 180), (571, 150)], '#f3d9b0', 4) + poly([(566, 165), (576, 165), (571, 150)], INK, 1) + rect(560, 322, 22, 12, '#e8798a', 4) + '</g>'
b += sunburst(90, 80, 28) + txt(90, 160, 'sunlight', 22) + arr(130, 100, 230, 190, '#f2a516', 5)
b += txt(288, 520, 'water bottle', 22) + txt(571, 520, 'pencil', 22) + txt(400, 570, 'both shadows fall the same way, away from the sun', 22)
put(U, 'spot.0', b)

# compass-and-earth a3.2: steel almirah near a bowl with a floating needle
U = 'sci.magnets.compass-and-earth.L4'
b = table_top(500)
b += rect(60, 120, 260, 380, STEEL, 5, 6) + ln(190, 120, 190, 500, INK, 4) + circ(172, 310, 7, '#7a7f94', 3) + circ(208, 310, 7, '#7a7f94', 3) + rect(80, 500, 220, 14, '#9aa0b4', 3)
b += txt(190, 90, 'steel almirah', 22)
b += elp(560, 430, 130, 32, '#cfe3ee', 4) + pth('M430,430 Q440,500 560,505 Q680,500 690,430', '#e6f4fb', 4) + elp(560, 430, 130, 32, '#9fd0ea', 4)
# needle (floating), turned toward the almirah (left)
b += f'<g transform="translate(560 432) rotate(-8)">' + poly([(-95, 0), (95, -8), (95, 8)], '#9aa0b4', 0) + poly([(-95, 0), (0, -8), (0, 8)], RED, 0) + poly([(-95, 0), (95, -8), (95, 8)], 'none', 3) + '</g>'
b += txt(560, 545, 'bowl of water, needle floating', 21) + arr(540, 330, 350, 330, INK, 4) + txt(470, 300, 'the needle turns towards it', 21)
b += txt(680, 360, 'needle', 22) + arr(670, 372, 640, 415, INK, 3)
put(U, 'setup.a3.2', b + title('The needle turns towards the almirah'))

# magnets spot.2: fridge magnet on two steel tumblers
U = 'sci.magnets.poles.L5'
b = table_top(470)
def tumbler(x, tag): return poly([(x - 70, 250), (x + 70, 250), (x + 55, 470), (x - 55, 470)], STEEL, 5) + ln(x - 66, 275, x + 66, 275, '#e8eaf0', 4) + ln(x - 60, 270, x - 50, 440, '#e8eaf0', 5)
b += tumbler(230, 'a') + tumbler(570, 'b')
b += rect(158, 330, 40, 52, RED, 4, 6) + rect(158, 330, 40, 18, W, 3, 4)    # magnet stuck on first
b += f'<g transform="translate(468 448) rotate(80)">' + rect(-20, -26, 40, 52, RED, 4, 6) + rect(-20, -26, 40, 18, W, 3, 4) + '</g>'

b += pth('M205,205 l12,14 l26,-30', 'none', 8, '#2a9d5c') + ln(550, 200, 590, 235, '#d7263d', 8) + ln(590, 200, 550, 235, '#d7263d', 8)
b += txt(230, 520, 'holds the magnet', 22) + txt(570, 520, 'does not hold it', 22) + txt(400, 120, 'fridge magnet tried on two steel tumblers', 22)
put(U, 'spot.2', b)

# separating-mixtures spot.7: steel tea strainer above a cup
U = 'sci.materials.separating-mixtures.L4'
b = table_top(500)
b += poly([(230, 400), (570, 400), (545, 500), (255, 500)], '#fffdf5', 5) + poly([(236, 425), (564, 425), (548, 500), (252, 500)], '#c0813f', 0)   # cup with tea
b += elp(400, 400, 170, 16, '#e8e0cf', 4) if False else ''
b += pth('M570,420 q60,0 60,40 q0,35 -60,35', 'none', 8) + pth('M570,420 q60,0 60,40 q0,35 -60,35', 'none', 3, '#fffdf5')
# strainer: bowl with mesh and handle, held above the cup
b += pth('M250,250 L550,250 Q540,350 400,365 Q260,350 250,250Z', STEEL, 5) + elp(400, 250, 150, 14, '#e8eaf0', 4)
b += ''.join(ln(262 + k * 26, 262, 290 + k * 22 - 6, 340, '#7a7f94', 1.8) for k in range(10)) + ''.join(pth(f'M{275+j*8},{290+j*22} Q400,{310+j*22} {525-j*8},{290+j*22}', 'none', 1.8, '#7a7f94') for j in range(3))
for x, y, r in ((320, 245, 20), (370, 250, 70), (420, 244, -30), (470, 249, 10), (345, 262, 0), (440, 262, 40)): b += elp(x, y + 18, 18, 8, '#4f7a2a', 3, r)
b += rect(550, 242, 130, 14, STEEL, 4, 7)
b += ''.join(circ(400 + dx, 380 + dy, 3, '#c0813f', 0) for dx, dy in ((-30, 30), (0, 48), (40, 34)))
b += txt(190, 200, 'tea leaves stay', 22) + txt(190, 226, 'in the strainer', 22) + arr(200, 232, 275, 272, INK, 3) + txt(400, 540, 'liquid tea runs through the holes into the cup', 21)
b += txt(680, 330, 'steel strainer', 22) + arr(660, 300, 640, 262, INK, 3)
put(U, 'spot.7', b)

# what-is-it-made-of spot.0: shelf with round steel tiffin boxes stacked
U = 'sci.materials.what-is-it-made-of.L1'
b = rect(0, 0, 800, 600, '#f0e2c4', 0) + rect(30, 440, 740, 24, WOOD, 5)
def tiffin(x, y, n=3):
    t = ''
    for k in range(n): t += rect(x - 70, y - (k + 1) * 60, 140, 60, STEEL, 4.5, 10) + ln(x - 56, y - (k + 1) * 60 + 14, x + 56, y - (k + 1) * 60 + 14, '#ffffff', 5) + ln(x - 62, y - (k + 1) * 60 + 8, x - 62, y - k * 60 - 10, '#f0f0f6', 4)
    t += pth(f'M{x-70},{y-n*60} L{x+70},{y-n*60}', 'none', 0) + rect(x - 14, y - n * 60 - 22, 28, 22, '#9aa0b4', 4, 8)
    return t
b += tiffin(140, 440, 3) + tiffin(300, 440, 2) + tiffin(470, 440, 4) + tiffin(640, 440, 3)
b += ln(60, 120, 740, 120, '#c9a778', 6) if False else ''
b += txt(400, 510, 'a shelf of steel tiffin boxes, stacked and shining', 24) + txt(400, 550, 'what are they made of?', 22)
put(U, 'spot.0', b)

# soil spot.? skipped. pumice in steel bucket
U = 'sci.planet-earth.volcanoes-and-earthquakes.L4'
b = table_top(520)
b += poly([(200, 230), (600, 230), (560, 520), (240, 520)], STEEL, 5) + elp(400, 230, 200, 24, '#e8eaf0', 4) + pth('M200,230 Q400,290 600,230', 'none', 0)
b += poly([(212, 280), (588, 280), (574, 380), (226, 380)], '#9fd0ea', 0, 'fill-opacity=".0"') if False else ''
b += elp(400, 238, 186, 18, '#9fd0ea', 0)
b += rect(180, 224, 12, 28, STEEL, 0) if False else ''
b += pth('M200,230 Q150,200 160,150', 'none', 5)   # handle arc
b += pth('M600,230 Q650,200 640,150', 'none', 5) + pth('M160,150 Q400,90 640,150', 'none', 5)
b += f'<g transform="translate(400 232)">' + pth('M-52,0 Q-60,-26 -24,-34 Q10,-48 40,-30 Q66,-14 50,6 Q10,20 -52,0Z', '#b8b4ae', 5) + ''.join(circ(x, y, r, '#6c6a66', 0) for x, y, r in ((-28, -14, 5), (-8, -26, 4), (14, -18, 6), (32, -8, 4), (-12, -4, 4), (6, -4, 5), (24, 2, 3), (-34, -2, 3), (0, -34, 3))) + '</g>'
b += txt(700, 290, 'pumice', 22) + txt(700, 316, 'floats', 22) + arr(660, 300, 462, 242, INK, 3) + txt(400, 570, 'a grey stone full of small holes, floating in water', 21)
put(U, 'spot.0', b)

# measuring-things spot.4: roadside milestone, a bus behind
U = 'sci.how-we-know.measuring-things.L4'
b = rect(0, 0, 800, 600, '#cfe9ff', 0) + rect(0, 330, 800, 270, '#6fae5a', 0) + rect(0, 380, 800, 140, '#8e93a3', 0) + ln(0, 450, 800, 450, '#fffdf5', 6, '40 28') + ln(0, 380, 800, 380, INK, 3) + ln(0, 520, 800, 520, INK, 3)
# bus (side view, simple) behind, on the road
b += rect(430, 285, 300, 100, '#e8593b', 5, 12) + rect(440, 300, 60, 40, '#cfe9ff', 3, 4) + ''.join(rect(512 + k * 58, 300, 48, 40, '#cfe9ff', 3, 4) for k in range(3)) + ln(430, 360, 730, 360, INK, 3) + circ(500, 388, 24, '#2b2f45', 4) + circ(660, 388, 24, '#2b2f45', 4) + circ(500, 388, 8, STEEL, 2) + circ(660, 388, 8, STEEL, 2)
# milestone in front, stone with round top
b += poly([(170, 560), (330, 560), (320, 260), (180, 260)], '#e9e4d2', 5) + pth('M180,260 Q250,205 320,260', '#e9e4d2', 5) + rect(168, 525, 164, 36, '#c8c2ac', 4)
b += rect(195, 245, 110, 18, W, 0, 0, 'opacity="0"')
b += txt(250, 305, 'TOWN', 30, INK, 'middle', 800) + ln(200, 322, 300, 322, INK, 3) + txt(250, 400, '24', 64, INK, 'middle', 800) + txt(250, 450, 'km', 28, INK, 'middle', 700)
b += txt(560, 230, 'a bus passing behind', 22) + txt(250, 590, 'milestone: town name and distance', 21) if False else ''
b += txt(560, 240, 'bus passing', 22) + txt(250, 140, 'milestone: a town name', 22) + txt(250, 168, 'and how far it is', 22) + arr(250, 180, 250, 225, INK, 3)
put(U, 'spot.4', b)

# zero spot.1: lift panel
U = 'sci.nothing-and-forever.zero.L3'
b = rect(0, 0, 800, 600, '#e7e3d8', 0) + rect(250, 40, 300, 520, STEEL, 6, 18) + rect(272, 64, 256, 70, '#12162b', 4, 8) + txt(400, 112, 'G', 40, '#ffd84a', 'middle', 800) if False else ''
b = rect(0, 0, 800, 600, '#e7e3d8', 0) + rect(250, 40, 300, 520, STEEL, 6, 18) + rect(272, 64, 256, 70, '#12162b', 4, 8) + plain(400, 112, 'G', 40, '#ffd84a', 'middle', 800)
labels = ['2', '3', 'G', '1', 'B2', 'B1']
for i, l in enumerate(labels):
    x = 340 + (i % 2) * 120; y = 190 + (i // 2) * 105
    b += circ(x, y, 34, '#e8eaf0', 5) + plain(x, y + 12, l, 32 if len(l) < 2 else 28, INK, 'middle', 800)
b += circ(340, 505, 28, '#e8eaf0', 5) + circ(460, 505, 28, '#e8eaf0', 5) + plain(340, 515, '&gt;|&lt;', 22, INK, 'middle', 800) + plain(460, 515, '&lt;|&gt;', 22, INK, 'middle', 800)
b += txt(660, 297, 'ground floor', 22) + arr(620, 285, 505, 297, INK, 3) if False else ''
b += txt(120, 230, 'G is the', 21) + txt(120, 256, 'ground floor', 21) + arr(170, 262, 296, 292, INK, 3) + txt(120, 440, 'B1, B2: floors', 21) + txt(120, 466, 'below the ground', 21) + arr(200, 420, 300, 395, INK, 3)
b += txt(400, 590, 'floors in a lift: below G the numbers go B1, B2', 21)
put(U, 'spot.1', b)

# chance spot.4: cowrie shells next to a chalk board of squares
U = 'sci.order-chaos.chance.L2'
b = rect(0, 0, 800, 600, '#cdbba0', 0)
for k in range(0, 800, 120): b += ln(k, 0, k, 600, '#bba88b', 3)
for k in range(0, 600, 120): b += ln(0, k, 800, k, '#bba88b', 3)
# chalk board of squares: 5 x 5 with a cross-shaped path
b += rect(70, 130, 300, 300, 'none', 0)
for k in range(6): b += ln(80 + k * 58, 140, 80 + k * 58, 430, '#f4f1e6', 4) + ln(80, 140 + k * 58, 370, 140 + k * 58, '#f4f1e6', 4)
def cowrie(x, y, rot, up):
    g_ = elp(0, 0, 40, 27, '#f3e5c4', 4)
    if up: g_ += pth('M-30,0 Q0,-9 30,0 Q0,9 -30,0Z', '#7a5a30', 3) + ''.join(ln(-18 + 6 * k, -4, -18 + 6 * k, 4, '#f3e5c4', 2) for k in range(7))
    else: g_ += elp(-6, -4, 24, 12, '#fff6e0', 0) + pth('M-28,6 Q0,26 28,6', 'none', 2, '#c9b78d') + elp(12, 8, 14, 8, '#e7d6b0', 0)
    return f'<g transform="translate({x} {y}) rotate({rot})">{g_}</g>'
b += cowrie(500, 200, -20, True) + cowrie(620, 230, 30, False) + cowrie(540, 320, 70, True) + cowrie(660, 340, -40, False)
b += txt(225, 470, 'chalk-drawn board', 22) + txt(580, 420, 'four cowrie shells', 22) + txt(580, 448, 'thrown on the floor', 22) + txt(400, 560, 'some land with the opening up, some with it down', 21)
put(U, 'spot.4', b)

# momentum spot.3: carrom board, two shots drawn with arrows
U = 'sci.motion.momentum.L4'
b = rect(40, 60, 500, 500, '#c9a778', 6, 8) + rect(80, 100, 420, 420, '#f0d9a0', 5, 4)
for cx, cy in ((92, 112), (488, 112), (92, 508), (488, 508)): b += circ(cx, cy, 20, '#2b2f45', 4)
def coin(x, y, c): return circ(x, y, 17, c, 3.5) + circ(x, y, 9, c, 2)
# shot 1: straight on (red): striker meets the coin head on, the coin goes on straight
b += coin(190, 470, '#4aa3df') + coin(190, 300, '#f2e8d0') + arr(190, 446, 190, 326, RED, 5) + arr(190, 274, 190, 160, RED, 5, ) + txt(150, 140, 'straight', 20, RED)
# shot 2: thin (green): striker only clips the edge of the coin
b += coin(380, 470, '#4aa3df') + coin(356, 300, '#f2e8d0') + arr(380, 446, 382, 336, '#2a9d5c', 5) + arr(348, 276, 322, 170, '#2a9d5c', 5) + arr(388, 316, 410, 200, '#2a9d5c', 4) + txt(380, 140, 'thin', 20, '#2a9d5c')
b += txt(670, 200, 'two shots', 24) + txt(670, 238, 'red: straight', 21, RED) + txt(670, 266, 'green: a thin touch', 21, '#2a9d5c')
b += txt(670, 330, 'blue: striker', 21, '#4aa3df') + txt(670, 358, 'cream: coin', 21)
put(U, 'spot.3', b)

# swing a1.2: cup sunk in a bucket of water, phone stopwatch
U = 'sci.motion.swings-and-pendulums.L5'
b = table_top(500)
b += poly([(180, 230), (480, 230), (450, 500), (210, 500)], '#7fb7e6', 5, 'fill-opacity=".35"') + pth('M180,230 L210,500 L450,500 L480,230', 'none', 5)
b += elp(330, 230, 150, 14, '#cfe3ee', 4)
b += poly([(260, 380), (400, 380), (385, 450), (275, 450)], '#fffdf5', 4, 'fill-opacity=".85"') + txt(330, 346, 'cup', 21)
b += rect(580, 190, 150, 260, '#2b2f45', 5, 20) + rect(592, 220, 126, 190, '#12162b', 3, 6) + plain(655, 330, '12.4 s', 34, '#ffd84a', 'middle', 800) + plain(655, 262, 'stopwatch', 20, '#9aa0b4')
b += txt(655, 480, 'phone: time', 21) if False else ''
b += txt(655, 150, 'phone timer', 21) + txt(330, 200, 'bucket of water', 22) + txt(400, 550, 'time how long until the cup fills and sinks', 21) if False else ''
b += txt(655, 150, 'phone timer', 22) + txt(330, 198, 'bucket of water', 22) + txt(330, 550, 'a cup under the water, timed on a phone', 21)
put(U, 'setup.a1.2', b + title('Time with a phone stopwatch'))

# swing p1.2: graph on squared paper, five points, a ruler along a straight line
U = 'sci.motion.swings-and-pendulums.L5'
b = rect(60, 80, 680, 460, PAPER, 4, 6)
for k in range(14): b += ln(110 + k * 45, 100, 110 + k * 45, 500, '#c9d8ee', 1.5)
for k in range(10): b += ln(100, 120 + k * 40, 700, 120 + k * 40, '#c9d8ee', 1.5)
b += ln(110, 480, 110, 110, INK, 4) + ln(110, 480, 700, 480, INK, 4)
b += txt(400, 530, 'length of string', 21) + f'<g transform="translate(78 300) rotate(-90)">' + txt(0, 0, 'time of 10 swings', 21) + '</g>'
pts_ = [(200, 420), (290, 360), (380, 300), (470, 235), (560, 175)]
b += rect(150, 440, 480, 22, '#f6c744', 4, 3, 'transform="rotate(-27.4 160 450) translate(0 -8)"') if False else ''
# ruler along the points
b += f'<g transform="translate(150 442) rotate(-28.3)">' + rect(0, -12, 470, 24, '#f6c744', 4, 3) + ''.join(ln(k * 20, -12, k * 20, -2 if k % 5 else 4, INK, 2) for k in range(1, 23)) + '</g>'
for x, y in pts_: b += circ(x, y, 9, RED, 3)
put(U, 'setup.p1.2', b + title('A graph with a ruler'))

# symmetry-in-nature a2.2: kolam with four matching quarters and dotted mirror lines
U = 'sci.patterns-symmetry.symmetry-in-nature.L3'
b = rect(150, 70, 500, 470, PAPER, 4, 8)
cx, cy, g = 400, 305, 100
dots = [(cx + (i + .5) * g, cy + (j + .5) * g) for i in (-2, -1, 0, 1) for j in (-2, -1, 0, 1)]
loops = ''
for sx in (-1, 1):
    for sy in (-1, 1):
        x1, x2 = sorted((cx + sx * g * .5, cx + sx * g * 1.5)); y1, y2 = sorted((cy + sy * g * .5, cy + sy * g * 1.5))
        loops += f'<rect x="{x1-32}" y="{y1-32}" width="{x2-x1+64}" height="{y2-y1+64}" rx="44" fill="none" stroke="{PURPLE}" stroke-width="7"/>'
        # a small loop round the dot nearest the centre of the picture
        loops += f'<circle cx="{cx+sx*g*.5}" cy="{cy+sy*g*.5}" r="18" fill="none" stroke="{RED}" stroke-width="6"/>'
b += loops + ln(cx, 78, cx, 532, BLUE, 3.5, '8 8') + ln(158, cy, 642, cy, BLUE, 3.5, '8 8')
b += ''.join(circ(x, y, 6, INK, 0) for x, y in dots)
b += txt(400, 575, 'dotted lines: fold here and the two halves match', 21)
put(U, 'setup.a2.2', b + title('A kolam with four matching quarters'))

# rocks p1.0: ribbon unrolled along a corridor with a tape measure, seen from above
U = 'sci.planet-earth.rocks.L4'
b = '<g transform="translate(0 40)">' + rect(0, 120, 800, 360, '#d8ccb0', 0) + rect(0, 120, 800, 20, '#efe6d0', 0) + rect(0, 460, 800, 20, '#efe6d0', 0) + ln(0, 140, 800, 140, INK, 4) + ln(0, 460, 800, 460, INK, 4)
for k in range(1, 8): b += ln(k * 100, 140, k * 100, 460, '#c2b698', 2)
b += rect(70, 235, 670, 36, '#f6c744', 4, 3) + ''.join(ln(100 + k * 60, 235, 100 + k * 60, 271, '#e0a92a', 2) for k in range(11)) + circ(64, 253, 34, '#e8593b', 5) + circ(64, 253, 12, '#f2e8d0', 3)
b += rect(70, 330, 670, 40, '#fff7c9', 4, 5) + ''.join(ln(100 + k * 20, 330, 100 + k * 20, 350 if k % 5 else 360, INK, 2.5) for k in range(0, 32)) + plain(100, 395, '0', 22, INK, 'middle', 800)
b += txt(400, 205, 'ribbon unrolled along the corridor', 22) + txt(400, 430, 'tape measure beside it', 22) + txt(64, 310, 'roll', 20) if False else ''
b += txt(400, 205, 'ribbon unrolled along the corridor', 22) + txt(400, 430, 'tape measure beside it, starting at 0', 22) + '</g>'
put(U, 'setup.p1.0', b + title('Unroll the ribbon along the floor'))

# colours-of-fruit a2.0: plate, white kitchen towel soaking in purple cabbage water
U = 'sci.plants.colours-of-fruit-and-flowers.L4'
b = table_top(430)
b += elp(400, 400, 300, 56, '#fffdf5', 5) + elp(400, 396, 250, 40, '#f0f2f6', 3)
b += poly([(220, 396), (560, 380), (590, 410), (250, 424)], '#fffdf5', 3) if False else ''
b += f'<g transform="translate(400 395) rotate(-3)">' + rect(-170, -30, 340, 60, '#fdfdfd', 4, 6) + '</g>'
b += f'<g transform="translate(400 395) rotate(-3)">' + rect(-120, -30, 240, 60, '#c9a2e6', 0, 0, 'fill-opacity=".8"') + pth('M-170,-30 Q-140,-20 -120,-30', 'none', 0) + ''.join(pth(f'M{-100+k*45},-26 q10,26 0,52', 'none', 0) for k in range(5)) + rect(-170, -30, 340, 60, 'none', 4, 6) + '</g>'
b += circ(400, 395, 6, '#7a4fb3', 0, 'fill-opacity=".0"') if False else ''
b += txt(400, 230, 'white kitchen towel on a plate', 22) + arr(330, 245, 300, 360, INK, 3) + txt(400, 280, 'it turns purple where it soaks up cabbage water', 21)
b += txt(400, 520, 'plate', 22) + txt(400, 555, 'purple cabbage water soaks in', 21) if False else ''
b += txt(400, 520, 'plate', 22) + arr(400, 495, 400, 450, INK, 3)
put(U, 'setup.a2.0', b + title('The towel soaks up purple water'))

# inside-plants a3.0: two glasses of blue water with a tuberose stalk and a coriander stem
U = 'sci.plants.inside-plants.L5'
b = table_top(500)
def glass(x): return poly([(x - 70, 300), (x + 70, 300), (x + 55, 500), (x - 55, 500)], '#e6f4fb', 5) + poly([(x - 64, 350), (x + 64, 350), (x + 54, 495), (x - 54, 495)], '#4a7fe0', 0, 'fill-opacity=".55"') + elp(x, 300, 70, 12, '#cfe3ee', 4)
b += glass(220) + glass(580)
# tuberose: a straight stalk with a few buds at the top (white flowers)
b += rect(212, 150, 12, 340, '#7fbf5a', 3) + ''.join(elp(218 + dx, y, 24, 7, '#7fbf5a', 3, -25 if dx < 0 else 25) for dx, y in ((-18, 400), (18, 360), (-18, 320), (18, 280))) if False else ''
b += pth('M220,500 L220,160', 'none', 12, '#5fae4a') + pth('M220,500 L220,160', 'none', 4)
b += ''.join(elp(220 + (16 if k % 2 else -16), 240 - k * 28 + 40, 14, 8, '#ffffff', 3, 30 if k % 2 else -30) for k in range(4)) + elp(220, 150, 14, 24, '#ffffff', 3)
# coriander: stem with divided leaves
b += pth('M580,500 L580,190', 'none', 10, '#7fbf5a') + pth('M580,500 L580,190', 'none', 3)
for k in range(4):
    y = 260 + k * 0; 
b += ''.join(circ(580 + dx, y, 20, '#5fae4a', 3) for dx, y in ((-34, 240), (34, 210), (-30, 170)))
b += ''.join(pth(f'M580,{y} L{580+dx},{yy}', 'none', 4) for y, dx, yy in ((260, -34, 240), (230, 34, 210), (200, -30, 170)))
b += txt(220, 120, 'tuberose stalk', 22) + txt(580, 120, 'coriander stem', 22) + txt(400, 565, 'two glasses of blue water', 22)
put(U, 'setup.a3.0', b + title('Two stems in blue water'))

# plants photosynthesis p1.2: one print taped in a sunny window, the other put in a drawer
U = 'sci.plants.photosynthesis.L5'
b = rect(30, 100, 340, 400, '#cfe9ff', 6) + ln(200, 100, 200, 500, INK, 5) + ln(30, 300, 370, 300, INK, 5) + sunburst(100, 170, 26)
b += rect(230, 150, 100, 130, W, 4) + rect(236, 140, 88, 20, '#c9ced9', 0, 0, 'opacity="0"') + circ(250, 150, 3, INK, 0) + circ(310, 150, 3, INK, 0)
b += poly([(228, 160), (260, 140), (265, 150), (233, 170)], '#e3dcc0', 3) + poly([(298, 142), (330, 156), (326, 168), (296, 154)], '#e3dcc0', 3)  # tape bits
b += pth('M255,240 q10,-60 35,-60 q-10,50 -35,60Z', '#8fcf7a', 3) + ln(255, 240, 285, 190, INK, 2)   # print: a leaf shape on paper
b += txt(200, 540, 'taped inside a sunny window', 22)
b += rect(450, 190, 320, 300, '#d2b48c', 6, 4) + rect(470, 330, 280, 140, '#e6c99f', 5, 3) + rect(580, 395, 60, 14, '#9a7b52', 3, 6) + rect(480, 210, 260, 100, '#b99a6a', 4, 3)
b += txt(610, 275, 'inside a dark drawer', 22) + rect(530, 345, 160, 20, W, 3) if False else ''
b += rect(500, 340, 100, 15, W, 3) + arr(650, 300, 640, 340, INK, 3)
b += txt(610, 540, 'the other print goes in a drawer', 22) + txt(610, 160, 'drawer', 22)
put(U, 'setup.p1.2', b + title('Same print, light or dark'))

# milestone-style plans skipped; new-plants spot.4: sugarcane piece with rings and nodes + juice machine
U = 'sci.plants.new-plants-without-seeds.L5'
b = table_top(520)
b += f'<g transform="translate(200 270) rotate(-30)">' + rect(-30, -230, 60, 460, '#7a4b8a', 5, 8) + ''.join(rect(-32, y, 64, 12, '#c9a2d8', 4, 3) + circ(-14 + (k % 2) * 28, y + 4, 4, '#f2e8d0', 0) for k, y in enumerate((-130, 0, 130))) + '</g>'
b += rect(470, 230, 260, 250, '#c9ced9', 5, 12) + rect(490, 250, 220, 100, '#2b2f45', 4, 6) + circ(560, 300, 34, STEEL, 4) + circ(640, 300, 34, STEEL, 4) + ln(560, 300, 560, 300, INK, 0)
b += rect(500, 490, 200, 30, '#9aa0b4', 4, 4) + rect(570, 490, 60, 20, '#e8dd8a', 0)
b += txt(200, 540, 'piece of sugarcane', 22) if False else ''
b += txt(200, 560, 'sugarcane piece', 22) + txt(600, 200, 'juice machine', 22) + txt(200, 90, 'rings and bumps at each joint', 22) + arr(210, 105, 232, 215, INK, 3)
put(U, 'spot.4', b)

# molecules-of-life p1.2: ants gather on the rice flour line, not on the stone powder line
U = 'sci.life-chemistry.molecules-of-life.L4'
b = elp(400, 330, 330, 210, '#fffdf5', 5) + elp(400, 326, 290, 176, '#f0f2f6', 3)
def ant(x, y, r=0, s=1):
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">' + elp(-14, 0, 9, 6, '#2b2f45', 2) + elp(0, 0, 6, 5, '#2b2f45', 2) + elp(12, 0, 7, 6, '#2b2f45', 2) + ''.join(ln(x_, 0, x_ - 4, h_, '#2b2f45', 2) for x_, h_ in ((-3, -12), (0, -13), (3, -12))) + ''.join(ln(x_, 0, x_ - 4, -h_, '#2b2f45', 2) for x_, h_ in ((-3, -12), (0, -13), (3, -12))) + '</g>'
# two lines drawn on the plate: rice flour (left), stone powder (right)
b += ln(300, 220, 300, 440, '#fff6e0', 16) + ln(300, 220, 300, 440, '#e8dfc4', 3, '2 8') + ln(500, 220, 500, 440, '#d0d3dc', 16) + ln(500, 220, 500, 440, '#9aa0b4', 3, '2 8')
b = b.replace(ln(300, 220, 300, 440, '#fff6e0', 16), ln(300, 220, 300, 440, '#fffef2', 16) + ln(300, 220, 300, 440, '#cfc7a8', 20, '1 100')).replace("stroke-width=\"16\"", "stroke-width=\"16\"")
for k in range(7): b += ant(300 + (-5 if k % 2 else 5), 245 + k * 30, 90, .85)
b += ant(500, 300, 20, .9) if False else ''
b += txt(300, 470, 'rice flour line', 22) + txt(500, 470, 'stone powder line', 22) + txt(300, 205, 'ants gather', 22) + txt(500, 205, 'no ants', 22)
put(U, 'setup.p1.2', b + title('Where do the ants go?'))

# biomimicry p1.2: final tripod with legs trimmed and wide feet on a bumpy surface
U = 'sci.making-things.biomimicry.L5'
b = pth('M0,470 Q80,430 160,470 T330,462 T500,474 T670,458 T800,470 L800,600 L0,600Z', '#c9a778', 5)
b += rect(0, 0, 800, 0, 'none', 0)
for x1, x2, fy in ((330, 215, 462), (400, 400, 470), (470, 590, 464)):
    b += poly([(400, 230), (x1 - 8 if x1 != 400 else 392, 230)], 'none', 0)
legs = [(360, 235, 245, 462), (400, 240, 400, 474), (440, 235, 560, 458)]
for x0, y0, x1, y1 in legs: b += ln(x0, y0, x1, y1, '#8a6a45', 16) + ln(x0, y0, x1, y1, '#c9a778', 8)
b += rect(330, 195, 140, 50, '#4aa3df', 5, 10)   # top plate
for x1, y1 in ((245, 462), (400, 474), (560, 458)): b += elp(x1, y1 + 4, 40, 12, '#e8593b', 4)   # wide feet
b += txt(400, 160, 'platform on top', 22) + arr(400, 172, 400, 192, INK, 3) + txt(180, 380, 'trimmed legs', 22) + arr(210, 392, 270, 420, INK, 3) + txt(660, 400, 'wide feet', 22) + arr(650, 412, 590, 450, INK, 3)
b += txt(400, 555, 'the tripod stands on a bumpy surface', 22)
put(U, 'setup.p1.2', b + title('The final tripod'))

# order-and-chaos p1.1: thin layer of salty water on a dark plate on a bright window ledge
U = 'sci.order-chaos.order-and-chaos.L4'
b = rect(0, 0, 800, 600, '#cfe9ff', 0) + rect(0, 380, 800, 220, '#d8c7a5', 0) + ln(0, 380, 800, 380, INK, 5) + sunburst(680, 120, 36)
b += poly([(140, 360), (560, 360), (600, 385), (100, 385)], '#2b2f45', 5)
b += elp(350, 360, 205, 10, '#3d6a8a', 0, 0) if False else ''
b += poly([(160, 361), (540, 361), (570, 376), (130, 376)], '#4a7fa0', 0, 'fill-opacity=".8"')
b += rect(0, 100, 600, 6, '#f6e3b0', 0, 0, 'opacity="0"')
b += txt(350, 330, 'dark plate with a thin layer of salty water', 22) + arr(350, 340, 350, 366, INK, 3)
b += txt(250, 450, 'bright window ledge', 22) + txt(250, 490, 'leave it for a day or two', 21)
b += ln(560, 140, 460, 340, '#f2a516', 5, '10 10') + ln(600, 160, 500, 350, '#f2a516', 5, '10 10')
put(U, 'setup.p1.1', b)

# asking-questions spot.1: a printed calendar hanging on a nail beside a kitchen door
U = 'sci.how-we-know.asking-questions.L2'
b = rect(0, 0, 800, 600, '#efe6d0', 0) + rect(480, 40, 270, 520, '#8a6a45', 6) + rect(500, 60, 230, 500, '#c9a778', 0)   # door
b += circ(700, 320, 10, '#9aa0b4', 4)
b += circ(250, 90, 9, '#9aa0b4', 4) + ln(250, 99, 250, 120, INK, 3)
b += rect(110, 120, 280, 400, '#fff7e0', 5, 4) + rect(110, 120, 280, 70, '#e8593b', 5, 4)
b += ''.join(circ(150 + c * 38, 250 + r * 52, 4, '#c9bfa5', 0) for r in range(5) for c in range(6)) if False else ''
for r in range(5):
    for c in range(6): b += rect(124 + c * 40, 205 + r * 52, 36, 44, 'none', 1.5, 0, 'style="stroke:#c9bfa5"') if False else ''
for r in range(6):
    for c in range(7): b += rect(122 + c * 37, 262 + r * 40, 33, 36, '#fffdf5', 1.5, 2, 'style="stroke:#c9bfa5"') if False else ''
b += ''.join(ln(122 + c * 36, 202, 122 + c * 36, 502, '#c9bfa5', 2) for c in range(8)) + ''.join(ln(122, 202 + r * 50, 374, 202 + r * 50, '#c9bfa5', 2) for r in range(7))
b += ''.join(circ(150 + (c * 36), 227, 4, '#e8593b', 0) for c in range(7)) if False else ''
b += ''.join(ln(135 + 20 * k, 150, 150 + 20 * k, 150, '#ffffff', 5) for k in range(0, 10, 2) if False)
b += ''.join(ln(140, 140 + k * 14, 360 - (k % 2) * 80, 140 + k * 14, '#ffffff', 4) for k in range(3))
b += txt(250, 560, 'printed calendar on a nail', 22) if False else ''
b += txt(250, 580, 'a printed calendar hanging on a nail', 22) + txt(615, 100, 'kitchen door', 22) if False else ''
b += txt(250, 575, 'a printed calendar hung on a nail', 22) + txt(615, 20, '', 1) + txt(615, 200, 'kitchen', 22) + txt(615, 228, 'door', 22)
put(U, 'spot.1', b)

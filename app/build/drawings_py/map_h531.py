"""Code-drawn flat pictures (batch h531) for Science units: 'Spot it around you' objects and set-up step pictures
(tables, graphs, simple tools). Everything is a flat diagram or a made-up example, not a real place or measurement.
python3 app/build/drawings_py/map_h531.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

out = {}
W, PAPER, CREAM = '#ffffff', '#fffdf5', '#fff6e0'
WATER, GREY, LGREY, WOOD, DWOOD = '#7fb7e6', '#9aa0b4', '#d9dce6', '#c99a5e', '#a0693a'
RED, ORG, YEL, GREEN, BLUE, PURPLE = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 40, s, 't')
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def pth(d, fill='none', sw=4, extra='', col=INK): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def txt(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:{5 if size < 40 else 0}px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def arrow(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 12 + w * 2
    head = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def table(x, y, colw, rowh, nrows, head_fill='#dfe9f7'):
    w = sum(colw); b = rect(x, y, w, rowh * nrows, W, 4) + rect(x, y, w, rowh, head_fill, 4)
    cx = x; cols = []
    for i, cw in enumerate(colw):
        if i: b += ln(cx, y, cx, y + rowh * nrows, INK, 3)
        cols.append(cx + cw / 2); cx += cw
    for r in range(1, nrows): b += ln(x, y + r * rowh, x + w, y + r * rowh, INK, 3)
    return b, (lambda r, c: (cols[c], y + r * rowh + rowh / 2 + 7))
def notebook(x, y, w, h):
    b = rect(x, y, w, h, PAPER, 4, 8)
    for k in range(int((h - 20) // 56)): b += circ(x + 10, y + 26 + k * 56, 6, LGREY, 2.5)
    return b
def table_of(x, y, colw, rowh, rows, size=21, head_size=None):
    """rows[0] is the header; returns svg"""
    b, cell = table(x, y, colw, rowh, len(rows))
    for r, row in enumerate(rows):
        for c, s in enumerate(row):
            if s != '': b += plain(*cell(r, c), s, head_size or size if r == 0 else size, w=700 if r == 0 else 600)
    return b
def ground(y, col='#d9c9a0'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{col}"/>' + ln(0, y, 800, y, INK, 4)
def leaf(x, y, ang, s=1, col=GREEN):
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})"><path d="M0,0 C14,-14 38,-14 52,0 C38,14 14,14 0,0Z" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><line x1="4" y1="0" x2="44" y2="0" stroke="{INK}" stroke-width="2"/></g>'
def katori(x, y, w, h, fill='#cfd3dc'):
    return pth(f'M{x-w/2},{y} L{x-w/2+10},{y+h} L{x+w/2-10},{y+h} L{x+w/2},{y}Z', fill, 4)
def hatch(x, y, w, h, step=14, col='#c9ced9'):
    return ''.join(ln(x + k, y + h, x + k + h * .6, y, col, 2) for k in range(-int(h * .6), int(w), step))
def cup(x, y, w, h, fill=W, liquid=None, lvl=.6):
    """tumbler/cup side view with top at y"""
    b = ''
    if liquid:
        ty = y + h * (1 - lvl); wl = w - (w * .16) * (ty - y) / h
        b += poly([(x - w / 2 + (w * .08) * (ty - y) / h * 2 / 2, ty), (x + w / 2 - (w * .08) * (ty - y) / h, ty), (x + w / 2 - w * .08, y + h), (x - w / 2 + w * .08, y + h)], liquid, 0)
    return b + pth(f'M{x-w/2},{y} L{x-w/2+w*.08},{y+h} L{x+w/2-w*.08},{y+h} L{x+w/2},{y}', 'none', 4)

def graph_axes(x0, y0, x1, y1, xl, yl, ticks_x=None):
    b = ln(x0, y0, x0, y1, INK, 5) + ln(x0, y0, x1, y0, INK, 5)
    b += f'<polygon points="{x0-8},{y1+6} {x0+8},{y1+6} {x0},{y1-8}" fill="{INK}"/><polygon points="{x1-6},{y0-8} {x1-6},{y0+8} {x1+8},{y0}" fill="{INK}"/>'
    b += plain((x0 + x1) / 2, y0 + 62, xl, 22) + f'<g transform="translate({x0-62} {(y0+y1)/2}) rotate(-90)">{plain(0, 0, yl, 22)}</g>'
    return b

# ===== how-diseases-spread a2.1: folds table =====
U = 'sci.health.how-diseases-spread.L4'
rows = [['Fold', 'Layers']] + [[str(i), str(2 ** i)] for i in range(1, 7)]
put(U, 'setup.a2.1', table_of(210, 90, [190, 190], 62, rows, 30) + title('Folds and layers'))

# ===== measuring-things p1.2: shadow clock card with dots on a curve =====
U = 'sci.how-we-know.measuring-things.L4'
body = poly([(60, 470), (740, 470), (700, 540), (20, 540)], '#e9dcc0', 4)  # sill
body += poly([(110, 120), (690, 120), (720, 470), (80, 470)], '#fffdf5', 4)  # card
hrs = ['9', '10', '11', '12', '1', '2', '3']
P = [(150, 395), (235, 335), (330, 295), (410, 285), (490, 292), (575, 322), (640, 372)]
body += pth('M' + ' L'.join(f'{x},{y}' for x, y in P).replace(' L', ' L'), 'none', 4, 'stroke-dasharray="3 12"')
for (x, y), h in zip(P, hrs):
    body += circ(x, y, 9, RED, 3) + plain(x, y + 38, h, 24, w=800)
body += pth(f'M{P[0][0]-60},{P[0][1]+70} L{P[0][0]-60},{P[0][1]+70}', 'none', 1)
body += rect(366, 168, 28, 76, '#f6c744', 3.5) + poly([(366, 168), (394, 168), (380, 140)], '#f3d9b0', 3.5) + elp(380, 246, 30, 11, '#a9c8e6', 3.5)
body += plain(400, 520, 'hours written beside each dot', 22) + plain(400, 108, 'pencil and plasticine', 21)
put(U, 'setup.p1.2', body + title('Dots make a curve'))

# ===== measuring-things ch2.1: empty cup floating in bucket =====
body = ground(440, '#e9dcc0')
body += poly([(170, 190), (630, 190), (590, 520), (210, 520)], '#cfd3dc', 5)
body += poly([(180, 235), (620, 235), (584, 515), (216, 515)], WATER, 0, 'fill-opacity=".85"') + ln(180, 235, 620, 235, '#3f7fb5', 4)
body += ln(205, 230, 330, 230, W, 3) + ln(470, 240, 560, 240, W, 3)
body += poly([(330, 170), (470, 170), (452, 285), (348, 285)], '#fdf4ea', 4) + ln(334, 200, 466, 200, '#e8593b', 5)
body += poly([(348, 285), (452, 285), (450, 296), (350, 296)], '#fdf4ea', 0) + ln(344, 235, 456, 235, '#3f7fb5', 4)
body += circ(400, 287, 4, INK, 1) + txt(400, 150, 'empty cup, floating upright', 22)
body += arrow(400, 352, 400, 304, INK, 4) + plain(400, 382, 'small hole in the bottom', 22)
body += txt(400, 560, 'bucket of water', 22)
put('sci.how-we-know.measuring-things.L4', 'setup.ch2.1', body + title('Float the cup'))

# ===== brain-and-nerves p1.2: falling line graph =====
body = graph_axes(150, 470, 700, 100, 'Day', 'Average time')
P = [(230, 160), (330, 250), (430, 310), (530, 345), (630, 365)]
body += pth('M' + ' L'.join(f'{x},{y}' for x, y in P), 'none', 6, '', RED) + ''.join(circ(x, y, 9, RED, 3) for x, y in P)
body += ''.join(ln(x, 470, x, 482, INK, 3) + plain(x, 504, str(i + 1), 24, w=800) for i, (x, y) in enumerate(P))
put('sci.mind.brain-and-nerves.L5', 'setup.p1.2', body.replace('y="532"', 'y="540"') + title('Plot the time for each day'))

# ===== sense-of-self p1.0: table 5 rows 4 columns =====
body = ''
heads = ['The line', 'Keeps apart', 'Lets cross', 'Who decided']
b = table_of(100, 130, [150, 160, 150, 160], 70, [heads] + [[''] * 4 for _ in range(5)], 21)
for r in range(1, 6): b += plain(78, 130 + r * 70 + 45, str(r), 24, w=800)
b += plain(78, 130 + 40, 'Day', 18)
put('sci.mind.sense-of-self.L4', 'setup.p1.0', b + title('Five rows, four columns'))

# ===== speed a2.2: slanted line on paper river =====
body = ground(500, '#e9dcc0')
body += poly([(60, 200), (740, 200), (700, 460), (20, 460)], '#fffdf5', 4)
body += ''.join(ln(80 + 60 * k, 225 + 0, 60 + 60 * k, 435, '#9fc6ea', 2.5, '2 14') for k in range(0, 11))
body += pth('M250,420 L520,250', 'none', 7, '', RED) + circ(250, 420, 8, RED, 3) + circ(520, 250, 8, RED, 3)
body += arrow(200, 118, 600, 118, BLUE, 7) + txt(400, 98, 'the river carries the paper along', 24)
body += txt(228, 440, 'start', 22, a='end') + txt(570, 232, 'end', 22) + txt(400, 570, 'a slanted line, though the pencil went straight across', 22)
put('sci.motion.speed.L5', 'setup.a2.2', body + title('The line on the strip'))

# ===== infinity p1.2: calculator beside table =====
body = poly([(540, 120), (740, 120), (740, 520), (540, 520)], '#e1e5ee', 5) 
body = rect(520, 120, 220, 380, '#4a5578', 5, 18) + rect(540, 142, 180, 64, '#d6efd0', 4, 6) + plain(710, 190, '67108864', 36, w=800, a='end')
for r in range(4):
    for c in range(4): body += rect(540 + c * 47, 230 + r * 62, 40, 50, '#e8eaf2' if c < 3 else ORG, 3, 8)
b = table_of(40, 130, [78, 160, 190][:3], 58, [['Square', 'Grains', 'Total'], ['1', '1', '1'], ['2', '2', '3'], ['3', '4', '7'], ['4', '8', '15'], ['...', '...', '...'], ['27', '67108864', '134217727']], 20)
put('sci.nothing-and-forever.infinity.L5', 'setup.p1.2', b + body + plain(630, 540, 'a long number', 22) + plain(210, 560, 'notebook table', 22) + title('Work the piles out'))

# ===== colours-of-fruit-and-flowers p2.1: dark card over left half of five strips =====
U = 'sci.plants.colours-of-fruit-and-flowers.L4'
body = ''
cols = [('#f2c230', 'turmeric'), ('#c2185b', 'beetroot'), ('#7b4fa3', 'cabbage'), ('#3f9a3c', 'spinach'), ('#d93a4a', 'hibiscus')]
for i, (c, n) in enumerate(cols):
    x = 70 + i * 140
    body += rect(x, 110, 100, 400, PAPER, 4) + rect(x, 300, 100, 40, c, 3)
    body += rect(x - 8, 110, 58, 400, '#3b3f55', 4) + ln(x - 8, 118, x - 8, 502, '#575c78', 4)
    body += rect(x + 12, 124, 22, 14, '#e9d9a8', 2, 0, 'fill-opacity=".9"') + rect(x + 12, 482, 22, 14, '#e9d9a8', 2)
    body += plain(x + 50, 536, n, 19, w=600)
body += plain(400, 575, 'dark card taped over the left half of each strip', 21)
put(U, 'setup.p2.1', body + title('Cover the left half'))

# ===== colours p ch1.1: six cups pink to green =====
body = ground(470, '#e9dcc0')
cs = ['#f08aa8', '#e8588a', '#b867c6', '#7e6fd1', '#4a8ee0', '#4bbf8a']
for i, c in enumerate(cs):
    x = 110 + i * 116
    body += poly([(x - 42, 250), (x + 42, 250), (x + 32, 450), (x - 32, 450)], c, 0, 'fill-opacity=".9"')
    body += pth(f'M{x-48},200 L{x-34},452 Q{x},462 {x+34},452 L{x+48},200', 'none', 5) + ln(x - 44, 250, x + 44, 250, INK, 3) + ln(x - 30, 225, x - 24, 410, W, 4)
put('sci.plants.colours-of-fruit-and-flowers.L4', 'setup.ch1.1', body + txt(400, 520, 'six cups of cabbage water, six colours', 24) + title('Colours from pink to green'))

# ===== seed-dispersal a3.0: green and yellow banana on a plate =====
def banana(x, y, col, flip=1, rot=0):
    d = 'M-110,10 C-70,70 40,70 110,-30 C112,-40 100,-44 94,-38 C40,30 -60,40 -96,-8 C-104,-14 -114,0 -110,10Z'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({flip} 1)"><path d="{d}" fill="{col}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/><path d="M-100,2 C-60,50 30,50 92,-26" fill="none" stroke="#00000033" stroke-width="3"/><rect x="92" y="-48" width="10" height="14" rx="3" transform="rotate(25 97 -41)" fill="#6b4a2a" stroke="{INK}" stroke-width="3"/></g>'
body = elp(400, 400, 330, 120, W, 5) + elp(400, 400, 255, 85, '#eef1f8', 3)
body += banana(270, 385, '#7cc24a', 1, -6) + banana(535, 385, '#f6d13a', -1, 6)
body += txt(270, 565, 'green: raw', 24) + txt(535, 565, 'yellow: ripe', 24) + txt(400, 120, 'a banana of the same kind', 22)
put('sci.seeds-and-life-cycles.seed-dispersal.L3', 'setup.a3.0', body + title('Raw and ripe, side by side'))

# ===== seed-dispersal a2.0: paper strip on plate beside bowl of water =====
body = elp(300, 380, 270, 130, W, 5) + elp(300, 380, 210, 95, '#eef1f8', 3)
body += rect(170, 365, 260, 36, '#fffdf5', 4) + ln(180, 383, 420, 383, '#c9d8ee', 2)
body += pth('M600,330 L612,470 Q690,490 768,470 L780,330', '#e6edf7', 5) + f'<path d="M604,372 L615,466 Q690,484 765,466 L776,372Z" fill="{WATER}"/>' + ln(604, 372, 776, 372, '#3f7fb5', 4) + elp(690, 330, 90, 16, '#f4f7fb', 4)
body += txt(300, 540, 'dry paper strip, lying flat', 23) + txt(690, 540, 'small bowl of water', 23) + txt(300, 275, 'a plate', 22)
put('sci.seeds-and-life-cycles.seed-dispersal.L4', 'setup.a2.0', body + title('A dry strip, flat on a plate'))

# ===== sun-moon-stars ch1.2: strip of 30 squares =====
body = ''
for r in range(2):
    for c in range(15):
        n = r * 15 + c
        body += rect(40 + c * 48, 200 + r * 70, 48, 62, '#f6d96a' if n < 12 else W, 3.5)
body += plain(400, 160, '30 squares for a Moon month', 24)
body += plain(400, 390, 'colour in one square each night', 24) + plain(400, 430, 'the coloured squares show how many nights have passed', 22) 
put('sci.sky.sun-moon-stars.L2', 'setup.ch1.2', body + title('A paper strip of 30 squares'))

# ===== waves p1.2: six points on a straight line from the corner =====
body = graph_axes(150, 470, 700, 100, '1 divided by the wavelength', 'Pitch (Hz)')
P = [(150 + k * 77, 470 - k * 62) for k in range(1, 7)]
body += pth(f'M150,470 L{P[-1][0]+55},{P[-1][1]-37}', 'none', 5, 'stroke-dasharray="2 12"') + ''.join(circ(x, y, 10, RED, 3.5) for x, y in P)
put('sci.sound.waves.L5', 'setup.p1.2', body + title('Six points, one straight line'))

# ===== expanding-when-hot ch1.2: two thermometers =====
def thermo(x, tube_w, climb, name, tube_h):
    b = elp(x, 460, 62, 46, '#a9cdec', 5) + rect(x - 24, 395, 48, 28, '#d9c27a', 3.5) + ''
    b += rect(x - tube_w / 2, 395 - tube_h, tube_w, tube_h + 4, '#eef4fa', 3.5) + rect(x - tube_w / 2 + 2, 395 - climb, tube_w - 4, climb + 2, WATER, 0)
    return b
body = ground(520, '#e9dcc0')
for x, tw, cold, warm, name in ((200, 20, 40, 100, 'first: a straw'), (520, 9, 40, 220, 'new: a thinner tube')):
    body += thermo(x, tw, warm, name, 300)
    for yy, lab in ((395 - cold, 'cold'), (395 - warm, 'warm')):
        body += ln(x + tw / 2 + 4, yy, x + 80, yy, RED, 3, '6 5') + plain(x + 88, yy + 7, lab, 20, a='start')
    body += arrow(x - 70, 395 - cold, x - 70, 395 - warm + 4, INK, 4) + plain(x - 78, 395 - (cold + warm) / 2 + 6, 'climb', 20, a='end')
    body += txt(x, 570, name, 23)
body += rect(330, 460, 100, 50, '#fffdf5', 0, 0, 'opacity="0"')
put('sci.states.expanding-when-hot.L5', 'setup.ch1.2', body + title('The thinner tube climbs further'))

# ===== liquids-up-close ch1.2: ramp dusted with flour, drop as bead =====
# ramp: from (150,300)? keep simple tilted card with flour dots
body = ground(500, '#e9dcc0') + rect(90, 440, 300, 60, '#c0584a', 4) + ln(90, 468, 390, 468, '#a0392e', 3)
body += poly([(150, 440), (150, 410), (610, 270), (610, 300)], '#e9dcc0', 4)
rnd = random.Random(3)
for k in range(70):
    t = rnd.random(); x = 160 + t * 440; y = 408 - t * 140 - rnd.random() * 10 + 0
    body += circ(round(x), round(y - 14 + rnd.random() * 6), 3, W, 0)
body += elp(470, 313, 17, 14, WATER, 4) + ln(462, 304, 468, 300, W, 3) + arrow(520, 355, 400, 387, INK, 5)
body += txt(480, 250, 'a drop rolls as a bead', 23) + txt(400, 548, 'card ramp lightly dusted with flour', 23) + txt(240, 487, 'book', 22) 
put('sci.states.liquids-up-close.L5', 'setup.ch1.2', body.replace('stroke="#1f2440" stroke-width="0"', 'stroke="none"') + title('A dusting of flour'))

# ===== balls-and-ripples a4.2: strip with 14 dots in columns 1,3,5,7,9 =====
body = rect(60, 190, 680, 280, PAPER, 4)
for c in range(9):
    x = 60 + 680 / 9 * (c + .5)
    body += ln(60 + 680 / 9 * c, 190, 60 + 680 / 9 * c, 470, '#c9d8ee', 3) + plain(x, 505, str(c + 1), 26, w=800)
body += ln(60 + 680, 190, 60 + 680, 470, '#c9d8ee', 3)
rnd = random.Random(11); cols = [1, 1, 1, 3, 3, 3, 5, 5, 5, 7, 7, 7, 9, 9]
used = {}
for c in cols:
    n_ = used.get(c, 0); used[c] = n_ + 1
    x = 60 + 680 / 9 * (c - .5) + rnd.randint(-8, 8); y = 225 + (n_ * 97 + c * 41) % 225
    body += circ(round(x), y, 9, INK, 0)
body += plain(400, 560, 'after 14 dots the pattern looks random', 24)
put('sci.the-very-small.balls-and-ripples.L3', 'setup.a4.2', body + title('Fourteen dots'))

# ===== light-as-particles p1.1: table, three days and a total =====
rows = [['Day', 'Tosses', 'Doubles', 'Not doubles'], ['1', '60', '', ''], ['2', '60', '', ''], ['3', '60', '', ''], ['Total', '180', '', '']]
b = table_of(80, 150, [130, 160, 190, 190], 82, rows, 28, 26)
put('sci.the-very-small.light-as-particles.L5', 'setup.p1.1', b + plain(400, 588, 'fill in the empty boxes after each day', 22) + title('Three days and a total'))

# ===== light-wave-or-packet g1.3: marker moves one dot toward Packet =====
body = ln(80, 300, 720, 300, INK, 5)
xs = [80 + k * 64 for k in range(11)]
body += ''.join(circ(x, 300, 11, W, 4) for x in xs)
body += circ(xs[5], 300, 24, '#f2f2f2', 3, 'stroke-dasharray="6 6"') + circ(xs[6], 300, 24, YEL, 5) 
body += arrow(xs[5] - 6, 245, xs[6] + 6, 245, RED, 6) 
body += plain(80, 390, 'Wave', 32, w=800) + plain(720, 390, 'Packet', 32, w=800)
body += plain(xs[5] - 30, 222, 'was here', 21) + plain(xs[6] + 20, 440, 'now here', 21) + arrow(xs[6] + 20, 420, xs[6] + 2, 330, INK, 3)
body += plain(400, 520, 'a right answer: move the marker one dot', 24) + plain(400, 555, 'towards Packet', 24)
body += plain(400, 140, 'a line of 11 dots', 22)
put('sci.the-very-small.light-wave-or-packet.L4', 'setup.g1.3', body + title('The marker moves one dot'))

# ===== electromagnets a3.2: loop upright, arrows only stretch it =====
body = rect(260, 150, 280, 300, '#fbe9d0', 5)
body += ln(262, 150, 538, 150, RED, 12) + ln(262, 450, 538, 450, BLUE, 12)
body += rect(130, 291, 540, 18, '#f6c744', 4) + poly([(130, 291), (130, 309), (98, 300)], '#f3d9b0', 3.5) + rect(670, 291, 24, 18, '#e8798a', 3.5)
body += arrow(400, 140, 400, 80, RED, 7) + arrow(400, 460, 400, 520, BLUE, 7)
body += plain(480, 98, 'push up on the red side', 22, a='start') + plain(480, 512, 'push down on the blue side', 22, a='start')
body += plain(400, 385, 'the loop stands upright:', 21) + plain(400, 415, 'the pushes only stretch it', 21)
body += plain(90, 270, 'pencil axle', 21, a='start')
put('sci.magnets.electromagnets.L5', 'setup.a3.2', body + title('A quarter turn: only stretching'))

# ===== brain-habits a3.1: slip beside the school bag hook =====
body = f'<rect x="0" y="60" width="800" height="540" fill="#f3e3c0"/>' + rect(0, 520, 800, 80, '#c9a778', 4)
body += rect(560, 60, 200, 460, '#a0693a', 5, 6) + rect(580, 90, 160, 410, '#b97d46', 3, 4) + circ(610, 300, 7, '#e3c07a', 3)
body += ln(110, 300, 190, 300, '#3b3f55', 8) + circ(110, 300, 8, '#3b3f55', 3) + circ(190, 300, 8, '#3b3f55', 3)
body += ln(150, 95, 150, 128, '#3b3f55', 6) + circ(150, 95, 9, '#3b3f55', 3)
body += rect(70, 170, 160, 130, '#4a6fa5', 4, 20) + rect(85, 215, 130, 60, '#3d5c8b', 3, 10) + pth('M110,172 C110,140 190,140 190,172', 'none', 7)
body += rect(70, 180, 160, 10, '#6f8fc0', 0)
body += pth('M100,172 C100,120 200,120 200,172', 'none', 5) 
body += poly([(262, 205), (396, 200), (402, 304), (268, 310)], '#fff3a8', 3.5) 
for k, s in enumerate(['When I get', 'home, I will', 'hang my bag', 'on the hook']): body += plain(333, 236 + k * 22, s, 17, w=700).replace('<text', f'<text transform="rotate(-2 333 {236+k*22})"', 1)
body += txt(150, 345, 'school bag on the hook', 21) + txt(330, 345, 'the slip', 21) + txt(660, 548, 'door', 21)
put('sci.mind.brain-habits.L4', 'setup.a3.1', body + title('Stick the plan where the cue happens'))

# ======================= SPOT IT AROUND YOU =======================
def bg(col): return f'<rect x="0" y="0" width="800" height="600" fill="{col}"/>'
def lines(x, y, w, n, gap=16, col='#aab0c0', sw=4, last=.6):
    return ''.join(ln(x, y + k * gap, x + (w * last if k == n - 1 else w), y + k * gap, col, sw) for k in range(n))
def newsprint(x, y, w, h): return rect(x, y, w, h, '#f1ede1', 4)

# --- fair-tests spot.7: tulsi pot on balcony wall beside a window at dusk ---
body = bg('#e9c9a8') + rect(70, 110, 250, 330, '#2d3a6b', 6) + f'<rect x="80" y="120" width="230" height="310" fill="url(#dusk)"/>'
body = body.replace('<rect x="70"', '<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3f8c"/><stop offset=".7" stop-color="#e98a5a"/><stop offset="1" stop-color="#f6c57a"/></linearGradient></defs><rect x="70"', 1)
body += ln(195, 120, 195, 430, INK, 5) + ln(80, 275, 310, 275, INK, 5) + circ(255, 90, 0, W, 0)
body += rect(0, 440, 800, 40, '#b9a99a', 5) + rect(0, 480, 800, 120, '#d8c4a8', 0) + ln(0, 480, 800, 480, INK, 4)
body += rect(400, 100, 0, 0, W, 0)
px, py = 520, 440
body += poly([(px - 62, py - 90), (px + 62, py - 90), (px + 46, py), (px - 46, py)], '#c8663f', 5) + rect(px - 70, py - 108, 140, 24, '#d97a50', 5, 4)
for ang, ln_ in ((-40, 1.0), (-10, 1.2), (20, 1.0), (50, 0.8), (-70, .8)):
    a = math.radians(ang - 90 + 90)
    body += pth(f'M{px},{py-108} L{px+110*ln_*math.sin(math.radians(ang)):.0f},{py-108-110*ln_*math.cos(math.radians(ang)):.0f}', 'none', 5, '', '#3f8a3a')
for x, y, r in ((px - 70, py - 190, -30), (px - 30, py - 210, -10), (px + 10, py - 230, 10), (px + 50, py - 210, 30), (px + 80, py - 180, 50), (px - 100, py - 160, -55), (px, py - 150, 0), (px - 50, py - 170, -20), (px + 40, py - 170, 20)):
    body += leaf(x, y + 16, r - 90, .55)
body += txt(190, 520, 'window at dusk', 22) + txt(520, 520, 'tulsi pot on the balcony wall', 22)
put('sci.how-we-know.fair-tests.L4', 'spot.7', body + title('A tulsi pot beside a window'))

# --- questioning-evidence L3 spot.4: Correction box in a newspaper ---
body = bg('#e8dfc8') + newsprint(130, 70, 540, 480)
body += rect(150, 90, 500, 56, '#cfd3dc', 3) + plain(400, 130, 'THE DAILY NEWS', 32, w=800)
body += lines(150, 170, 230, 5) + lines(420, 170, 230, 5) + lines(150, 270, 230, 4) 
body += rect(420, 268, 230, 150, W, 5) + plain(535, 302, 'Correction', 26, w=800) + ln(430, 314, 640, 314, INK, 3) + lines(432, 338, 206, 4, 20, '#7a8094', 4)
body += lines(150, 400, 230, 5) + lines(420, 440, 230, 4) + lines(150, 500, 500, 2)
body += arrow(740, 340, 662, 340, RED, 6) + txt(730, 395, 'a small box', 21, a='middle')
put('sci.how-we-know.questioning-evidence.L3', 'spot.4', body + title('A Correction in the newspaper'))

# --- questioning-evidence L4 spot.1: bar graph whose scale starts at 90 ---
body = bg('#e8dfc8') + newsprint(100, 70, 600, 480) + lines(120, 100, 560, 2, 18, '#aab0c0', 5)
body += rect(130, 150, 540, 370, W, 4)
gx, gy0, gy1 = 220, 480, 200
for k, v in enumerate((90, 92, 94, 96)):
    y = gy0 - k * (gy0 - gy1) / 3
    body += ln(gx, y, 650, y, '#d9dce6', 2.5) + plain(gx - 12, y + 7, str(v), 20, a='end', w=700)
body += ln(gx, gy0, gx, gy1 - 14, INK, 4) + ln(gx, gy0, 650, gy0, INK, 4)
body += rect(290, 330, 100, 150, BLUE, 4) + rect(470, 230, 100, 250, ORG, 4)
body += plain(340, 515, 'Before', 22) + plain(520, 515, 'After', 22)
body += txt(400, 188, 'the scale starts at 90, not 0', 22)
put('sci.how-we-know.questioning-evidence.L4', 'spot.1', body + title('A newspaper graph with two bars'))

# --- national-identity spot.5: vegetable stall chalk board ---
body = bg('#f3e3c0') + poly([(60, 60), (740, 60), (770, 150), (30, 150)], '#d9553a', 5) + ''.join(poly([(60 + k * 136, 60), (196 + k * 136, 60), (206 + k * 136 + 0, 150), (50 + k * 136 + 0, 150)], W, 0) for k in (1, 3)) + ln(30, 150, 770, 150, INK, 5)
body += rect(60, 340, 680, 170, WOOD, 5) + ln(60, 380, 740, 380, '#a0693a', 3) + rect(80, 510, 30, 60, DWOOD, 4) + rect(690, 510, 30, 60, DWOOD, 4)
body += rect(110, 185, 230, 120, '#2f3a36', 6) + plain(225, 232, 'Tomato', 36, W, w=800) + plain(225, 282, '₹ 40', 40, W, w=800) + ln(110, 305, 340, 305, '#7a5a3a', 8)
rnd = random.Random(2)
for row, (y, n) in enumerate(((330, 9), (305, 8), (282, 6))):
    for k in range(n):
        x = 440 + k * 33 - (n - 9) * 15 + 0 + (row % 2) * 10 - 0
        body += circ(x, y, 20, '#e63b2b', 3.5) + circ(x - 6, y - 6, 4, '#f6877a', 0) + pth(f'M{x-8},{y-18} l8,4 l8,-4', 'none', 3, '', '#3f8a3a')
body += txt(225, 345 - 0, '', 1) + txt(400, 560, 'a vegetable stall', 22)
put('sci.india.national-identity.L3', 'spot.5', body + title('Tomato ₹ 40'))

# --- enzymes spot.3: shelf with ragi flour, ragi malt, wheat grain ---
def bag(x, y, w, h, col, label, label2='', band='#fff6e0'):
    b = pth(f'M{x-w/2},{y} L{x-w/2-4},{y+h} L{x+w/2+4},{y+h} L{x+w/2},{y}Z', col, 5)
    b += rect(x - w / 2 - 2, y - 14, w + 4, 22, col, 4, 4) + rect(x - w / 2 + 6, y + h * .3, w - 12, h * .38, band, 3, 6)
    b += plain(x, y + h * .3 + 31, label, 21, w=800) + (plain(x, y + h * .3 + 54, label2, 21, w=800) if label2 else '')
    return b
body = bg('#efe2c4') + rect(40, 480, 720, 26, '#a0693a', 5) + rect(40, 235, 720, 20, '#a0693a', 5)
body += bag(190, 290, 150, 190, '#8a5a3a', 'Ragi', 'flour') + bag(400, 290, 150, 190, '#c0584a', 'Ragi', 'malt') + bag(610, 290, 150, 190, '#d9b25a', 'Wheat', 'grain')
body += rect(40, 90, 0, 0, W, 0)
put('sci.life-chemistry.enzymes.L4', 'spot.3', body + title('A shelf: ragi flour, ragi malt, wheat grain'))

# --- molecules-of-life spot.2: steel bowl of curd, thin pool of liquid on top ---
def steelbowl(cx, top, w, h, inner=None):
    return pth(f'M{cx-w/2},{top} C{cx-w/2+10},{top+h} {cx+w/2-10},{top+h} {cx+w/2},{top}Z', '#cfd3dc', 5)
body = bg('#f3e8d0') + ground(440, '#d9c9a0')
body += elp(400, 428, 190, 20, '#b7bccb', 4) + steelbowl(400, 270, 480, 200)
body += pth('M165,270 C175,470 625,470 635,270 Z', '#dfe3ee', 0) + elp(400, 270, 240, 46, '#f6f2e6', 5)
body += elp(400, 272, 214, 36, '#fffdf5', 0) + elp(395, 278, 170, 26, '#e9eec7', 0, 0, 'fill-opacity=".95"') + elp(395, 278, 170, 26, 'none', 3, 0, 'stroke-opacity=".5"')
body += pth('M180,300 C190,460 610,460 620,300', 'none', 5) + ln(215, 330, 230, 400, W, 5)
body += arrow(660, 190, 520, 265, INK, 4) + txt(680, 170, 'thin pool of liquid', 22) + txt(400, 560, 'a steel bowl of set curd', 24)
put('sci.life-chemistry.molecules-of-life.L5', 'spot.2', body + title('Liquid on top of set curd'))

# --- colour spot.3: sky deep blue overhead, pale near the horizon ---
body = '<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d4fa8"/><stop offset=".55" stop-color="#5e9be0"/><stop offset="1" stop-color="#dcebf5"/></linearGradient></defs>'
body += '<rect x="0" y="0" width="800" height="470" fill="url(#sk)"/>' + rect(-10, 470, 820, 140, '#6f8a5a', 5)
for x, h in ((90, 38), (170, 26), (610, 34), (700, 22)): body += rect(x, 470 - h, 40, h, '#8a8fa6', 4)
body += plain(400, 120, 'deep blue overhead', 28, W, w=800) + plain(400, 440, 'pale near the horizon', 26, '#1f2440', w=800)
body += arrow(700, 400, 700, 150, W, 5) + plain(400, 540, 'looking at the sky on a clear day', 24, W, w=700)
put('sci.light.colour.L5', 'spot.3', body + plain(400, 42, 'Deep blue above, pale below', 28, W, w=800))

# --- paper spot.0: torn ticket corner with fine fibres at the torn edge ---
body = bg('#e8dfc8')
tick = [(110, 140), (640, 140), (640, 470), (340, 470)]
edge = [(340, 470)]
rnd = random.Random(8)
for k in range(1, 18): edge.append((340 - k * 12 + rnd.randint(-5, 5), 470 - k * 17 + rnd.randint(-7, 7)))
edge.append((110, 160))
body += poly([(110, 140)] + [(640, 140), (640, 470)] + edge, '#f7e7a8', 5)
body += rect(130, 160, 0, 0, W, 0) + plain(400, 235, 'BUS TICKET', 34, w=800) + lines(190, 270, 340, 3, 28, '#b8a76a', 5)
for (x, y) in edge[1:-1]:
    for _ in range(4):
        a = rnd.uniform(2.4, 3.9); l = rnd.randint(10, 22)
        body += ln(round(x), round(y), round(x + l * math.cos(a)), round(y + l * math.sin(a)), '#fffbe6', 2.5)
body += arrow(150, 430, 280, 340, INK, 4) + txt(200, 475, 'torn edge, fine fibres', 22)
body += txt(400, 560, 'a torn bus ticket corner', 22)
put('sci.making-things.paper.L4', 'spot.0', body.replace('A torn', 'A torn') + title('Fibres at a torn edge'))

# --- testing-materials spot.1: helmet with an ISI sticker ---
body = bg('#e8dfc8') + ground(500, '#d9c9a0')
body += pth('M150,430 C130,230 260,110 420,110 C600,110 690,250 660,430 Z', '#d9553a', 6)
body += pth('M130,430 L690,430 L700,470 L120,470 Z', '#2f3a52', 5, '', INK)
body += pth('M330,140 C420,122 520,128 580,170', 'none', 6, '', '#f4a28e') + ln(425, 120, 425, 420, '#b83a22', 5)
body += rect(470, 300, 110, 56, W, 4, 10) + plain(525, 338, 'ISI', 36, w=800)
body += arrow(660, 245, 590, 300, INK, 4) + txt(660, 225, 'small ISI sticker', 22) + txt(400, 560, 'the back of a scooter helmet', 22)
put('sci.materials.testing-materials.L4', 'spot.1', body + title('A helmet with an ISI mark'))

# --- helpful-microbes spot.6: fridge shelf with curd, buttermilk, paneer packets ---
def packet(x, y, w, h, col, name, band):
    return (poly([(x - w / 2, y + 10), (x - w / 2 + 14, y), (x + w / 2 - 14, y), (x + w / 2, y + 10), (x + w / 2, y + h - 10), (x + w / 2 - 14, y + h), (x - w / 2 + 14, y + h), (x - w / 2, y + h - 10)], col, 5)
            + rect(x - w / 2 + 12, y + h * .35, w - 24, 52, band, 3, 6) + plain(x, y + h * .35 + 36, name, 22, w=800))
body = bg('#dfeaf2') + rect(40, 60, 720, 480, '#eef6fb', 6) + rect(40, 460, 720, 18, '#9fb7c8', 5) + rect(40, 300, 0, 0, W, 0)
body += rect(40, 300, 720, 0, W, 0)
body += packet(180, 250, 170, 210, '#f4f4f4', 'Curd', '#cfe6f6') + packet(400, 250, 170, 210, '#bfe3a8', 'Buttermilk', W) + packet(620, 250, 170, 210, '#f6e7a8', 'Paneer', W)
body += txt(400, 520, 'a fridge shelf', 22)
put('sci.microorganisms.helpful-microbes.L4', 'spot.6', body + title('Curd, buttermilk and paneer'))

# --- microbes-everywhere L2 spot.2: orange with a round patch of blue-green mould ---
body = bg('#f0e3c4') + ground(480, '#d9c9a0')
body += circ(400, 320, 160, '#f08a24', 6) + pth('M400,160 q-14,-30 6,-40', 'none', 6) + leaf(404, 160, -20, .6)
rnd = random.Random(4)
body += circ(440, 380, 60, '#9fd3c4', 4, 'fill-opacity=".95"')
for _ in range(120):
    a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 58)
    body += circ(round(440 + r * math.cos(a)), round(380 + r * math.sin(a)), rnd.choice((2, 3, 4)), rnd.choice(('#3f9f8f', '#6bbfb0', '#bfe8dc')), 0)
body += circ(440, 380, 66, 'none', 3, 'stroke-dasharray="3 6" stroke-opacity=".6"')
body += arrow(640, 330, 515, 370, INK, 4) + txt(660, 305, 'blue-green', 22) + txt(660, 332, 'fuzzy mould', 22) + txt(400, 560, 'an old orange', 22)
put('sci.microorganisms.microbes-everywhere.L2', 'spot.2', body + title('A patch of mould on an orange'))

# --- microbes-everywhere L4 spot.0: steel bowl of set curd with a spoon standing in it ---
body = bg('#f3e8d0') + ground(440, '#d9c9a0')
body += elp(400, 428, 190, 20, '#b7bccb', 4) + steelbowl(400, 270, 480, 200)
body += pth('M165,270 C175,470 625,470 635,270 Z', '#dfe3ee', 0) + elp(400, 270, 240, 46, '#f6f2e6', 5) + elp(400, 272, 214, 36, '#fffdf5', 0)
body += pth('M180,300 C190,460 610,460 620,300', 'none', 5) + ln(215, 330, 230, 400, W, 5)
body += pth('M455,285 L520,70', 'none', 14, '', INK) + pth('M455,285 L520,70', 'none', 8, '', '#cfd3dc') + elp(452, 288, 22, 12, '#cfd3dc', 4, -15)
body += txt(400, 560, 'a steel bowl of set curd, a spoon standing in it', 22)
put('sci.microorganisms.microbes-everywhere.L4', 'spot.0', body + title('Set curd with a spoon'))

# --- thinking-without-brains spot.2: tendril wound three times round a thin metal rail ---
body = bg('#e6efd8') + ground(520, '#cdbb90')
body += rect(40, 306, 720, 22, '#b9bdc9', 5, 11) + ln(60, 313, 740, 313, W, 4)
body += pth('M120,520 C130,460 110,400 150,330 C190,270 180,200 230,150', 'none', 9, '', '#3f8a3a')
body += leaf(160, 395, -140, .8) + leaf(142, 440, -30, .7) + leaf(215, 190, -60, .8)
t = '<path d="M232,152 C300,100 340,200 360,330 '
cx = 400
d = 'M232,152 C290,110 330,200 350,300 '
# a tendril: three coils around the rail, drawn as slanted loops (front arcs and back arcs)
x0 = 350
front = ''; back = ''
for k in range(3):
    xa = x0 + k * 56
    back += f'M{xa},290 C{xa+10},282 {xa+44},282 {xa+54},308 '
    front += f'M{xa+54},308 C{xa+46},348 {xa+8},348 {xa+2},318 '
body += pth('M232,152 C290,110 330,200 350,300', 'none', 6, '', '#6bbf4a')
body += pth(back, 'none', 6, '', '#6bbf4a') + rect(40, 306, 720, 22, 'none', 0)
body += ln(40, 317, 760, 317, '#00000000', 1)
body += pth(front, 'none', 6, '', '#6bbf4a')
body += pth(f'M{x0+3*56},310 C{x0+3*56+30},290 {x0+3*56+70},330 {x0+3*56+90},312', 'none', 6, '', '#6bbf4a')
body += txt(560, 400, 'the tendril winds round the rail', 22) + txt(560, 430, 'three times', 22) + txt(400, 570, 'a thin metal rail', 22)
put('sci.mind.thinking-without-brains.L5', 'spot.2', body + title('A tendril round a rail'))

# --- thinking-without-brains spot.3: potato with one long pale shoot bending toward a window ---
body = bg('#e9d3b0') + rect(380, 90, 360, 330, '#9ad0f0', 6) + f'<polygon points="380,90 560,90 380,300" fill="#fff8c8" fill-opacity=".6"/>' + ln(560, 90, 560, 420, INK, 5) + ln(380, 255, 740, 255, INK, 5)
body += rect(0, 420, 800, 180, '#c9a778', 0) + ln(0, 420, 800, 420, INK, 5) + rect(380, 405, 360, 22, '#a0693a', 5)
body += elp(240, 380, 105, 62, '#b98a5a', 5, -6) + ''.join(circ(*p, 4, '#8a6a42', 0) for p in ((190, 370), (260, 400), (290, 365), (210, 410), (250, 345)))
body += pth('M290,345 C330,260 280,200 330,150 C350,130 420,150 470,200', 'none', 10, '', INK) + pth('M290,345 C330,260 280,200 330,150 C350,130 420,150 470,200', 'none', 6, '', '#f4efd2')
body += circ(470, 200, 9, '#f4efd2', 4)
body += txt(240, 500, 'potato', 24) + txt(560, 470, 'window', 24) + txt(400, 560, 'one long pale shoot, bending towards the light', 22)
put('sci.mind.thinking-without-brains.L5', 'spot.3', body + title('A potato shoot bends to the window'))

# --- symmetry-in-nature spot.3: shoe rack with chappals, left and right ---
def chappal(x, y, flip, col, strap):
    return (f'<g transform="translate({x} {y}) scale({flip} 1)"><path d="M-6,-40 C16,-46 34,-34 32,-10 C30,16 22,36 14,46 C4,56 -22,52 -22,32 C-22,10 -24,-14 -16,-32 C-14,-38 -10,-40 -6,-40Z" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-20,8 L8,-10 L30,4" fill="none" stroke="{strap}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M8,-10 L8,-26" fill="none" stroke="{strap}" stroke-width="7" stroke-linecap="round"/><circle cx="8" cy="-10" r="5" fill="{INK}"/></g>')
body = bg('#e8dfc8') + rect(90, 90, 620, 440, '#c99a5e', 6) + rect(90, 230, 620, 18, '#a0693a', 5) + rect(90, 380, 620, 18, '#a0693a', 5) + rect(90, 512, 620, 18, '#a0693a', 5)
pairs = [('#4aa3df', '#fff6e0'), ('#e8593b', '#f6c744'), ('#5fae4a', '#fff6e0'), ('#8a4fb3', '#f6c744'), ('#f6c744', '#e8593b'), ('#2f3a52', '#4aa3df')]
for i, (c, st) in enumerate(pairs):
    row = i // 2; x = 200 + (i % 2) * 300; y = 175 + row * 150 - (0 if row else 5) + (0)
    y = (225, 375, 507)[row] - 50
    body += chappal(x - 44, y, 1, c, st) + chappal(x + 44, y, -1, c, st)
body += txt(400, 575, 'a shoe rack with pairs of chappals', 22) 
put('sci.patterns-symmetry.symmetry-in-nature.L4', 'spot.3', body + title('Left and right chappals'))

# --- colours-of-fruit-and-flowers spot.0: ripe banana beside a green mango on a plate ---
body = bg('#f3e8d0') + rect(0, 380, 800, 220, '#d9b98a', 0) + ln(0, 380, 800, 380, INK, 5)
body += elp(400, 440, 330, 110, W, 5) + elp(400, 440, 255, 72, '#eef1f8', 3)
body += banana(300, 430, '#f6d13a', 1, -4)
body += elp(545, 415, 78, 54, '#7cc24a', 5, -28) + pth('M590,368 C598,352 612,346 624,350', 'none', 6, '', '#6b4a2a') + leaf(592, 372, -50, .5) + pth('M495,400 C505,382 520,372 535,368', 'none', 4, '', '#c5e6a0')
body += txt(300, 580, 'ripe banana', 24) + txt(540, 580, 'green mango', 24) + txt(400, 120, 'in a kitchen: ripe and raw side by side', 22)
put('sci.plants.colours-of-fruit-and-flowers.L4', 'spot.0', body + title('A banana and a mango on a plate'))

# --- photosynthesis spot.7: coal split open showing a fern leaf print ---
body = bg('#e8dfc8') + ground(480, '#d9c9a0')
body += poly([(110, 420), (130, 200), (260, 120), (400, 150), (440, 260), (420, 440), (300, 470)], '#2b2f3a', 6) + poly([(450, 270), (470, 150), (590, 110), (700, 170), (720, 330), (680, 440), (540, 470), (460, 430)], '#2b2f3a', 6)
body += ln(140, 220, 250, 160, '#4a4f60', 4) + ln(500, 160, 580, 140, '#4a4f60', 4) + ln(250, 400, 360, 440, '#4a4f60', 4)
cx = 585; stem = [(cx, 440), (cx - 10, 300), (cx - 5, 160)]
body += pth(f'M{cx},435 C{cx-14},330 {cx-6},230 {cx},145', 'none', 5, '', '#9aa0b4')
for k in range(9):
    y = 410 - k * 32; l = 90 - k * 7
    body += pth(f'M{cx-6},{y} C{cx-30-l*.4},{y-12} {cx-l},{y-10} {cx-l-8},{y+14}', 'none', 4, '', '#9aa0b4') + pth(f'M{cx-6},{y} C{cx+22+l*.4},{y-12} {cx+l},{y-10} {cx+l+8},{y+14}', 'none', 4, '', '#9aa0b4')
body += arrow(670, 500, 640, 400, INK, 4) + txt(660, 535, 'print of a fern leaf', 22) + txt(250, 520, 'a lump of coal, split open', 22)
put('sci.plants.photosynthesis.L4', 'spot.7', body + title('A fern print in coal'))

# --- what-plants-need L3 spot.4: potato in a dark basket with long pale spidery sprouts ---
body = bg('#2e2a3a') + ground(500, '#3b3548')
body += pth('M150,300 C150,440 200,500 400,500 C600,500 650,440 650,300 Z', '#6b4a2a', 6) + ''.join(pth(f'M{160+k*40},310 C{170+k*40},400 {200+k*40},470 {210+k*40},498', 'none', 3, '', '#8a6238') for k in range(12))
body += pth('M140,300 L660,300', 'none', 8) + elp(400, 300, 262, 26, '#4a3418', 6)
for (x, y, w) in ((310, 270, 60), (400, 262, 66), (480, 272, 52)): body += elp(x, y, w, 36, '#b98a5a', 5)
rnd = random.Random(6)
for k, (x, y, ang) in enumerate(((290, 245, -125), (330, 235, -100), (400, 228, -85), (440, 235, -50), (490, 250, -35), (370, 240, -150), (520, 262, -20))):
    pts_ = [(x, y)]; a = math.radians(ang); l = 70 + 40 * (k % 3)
    for j in range(1, 6):
        a += rnd.uniform(-.35, .35); pts_.append((pts_[-1][0] + l / 5 * math.cos(a), pts_[-1][1] + l / 5 * math.sin(a)))
    body += pth('M' + ' L'.join(f'{px:.0f},{py:.0f}' for px, py in pts_), 'none', 5, '', '#f4efd2')
body += plain(400, 565, 'potatoes in a dark basket, with long pale sprouts', 22, W, w=700)
put('sci.plants.what-plants-need.L3', 'spot.4', body + plain(400, 42, 'Sprouts in the dark', 28, W, w=800))

# --- sky exploring-space L5 spot.5: QR code with one corner torn off, phone scanning ---
def qr(x, y, n, s, seed):
    r = random.Random(seed); b = ''
    for i in range(n):
        for j in range(n):
            inder = lambda a, c: a < 7 and c < 7
            if (i < 7 and j < 7) or (i < 7 and j >= n - 7) or (i >= n - 7 and j < 7): continue
            if r.random() < .5: b += f'<rect x="{x+j*s}" y="{y+i*s}" width="{s}" height="{s}" fill="{INK}"/>'
    for (a, c) in ((0, 0), (0, n - 7), (n - 7, 0)):
        b += f'<rect x="{x+c*s}" y="{y+a*s}" width="{7*s}" height="{7*s}" fill="{INK}"/><rect x="{x+(c+1)*s}" y="{y+(a+1)*s}" width="{5*s}" height="{5*s}" fill="{W}"/><rect x="{x+(c+2)*s}" y="{y+(a+2)*s}" width="{3*s}" height="{3*s}" fill="{INK}"/>'
    return b
body = bg('#e8dfc8') + rect(90, 120, 390, 390, W, 5)
body += f'<defs><clipPath id="qc"><polygon points="94,124 476,124 476,350 400,372 380,420 330,430 300,470 250,506 94,506"/></clipPath></defs><g clip-path="url(#qc)">{qr(105, 135, 21, 17, 7)}</g>'
body += poly([(476, 350), (400, 372), (380, 420), (330, 430), (300, 470), (250, 506), (480, 506), (480, 350)], '#e8dfc8', 0) + pth('M478,350 L400,372 L380,420 L330,430 L300,470 L250,506', 'none', 5)
body += rect(90, 120, 390, 390, 'none', 5) 
body += rect(520, 190, 180, 340, '#2f3a52', 6, 26) + rect(534, 214, 152, 290, '#cfe6f6', 3, 8) + circ(610, 202, 4, '#8a8fa6', 0)
body += '<g stroke="#e8593b" stroke-width="6" fill="none" stroke-linecap="round"><path d="M548,250 v-20 h20"/><path d="M672,250 v-20 h-20"/><path d="M548,470 v20 h20"/><path d="M672,470 v20 h-20"/></g>'
body += rect(574, 320, 72, 72, W, 3) 
body += txt(285, 560, 'one corner torn off', 22) + txt(610, 565, 'phone scanning', 22) + title('A torn QR code')
put('sci.sky.exploring-space.L5', 'spot.5', body)

# --- life-beyond-earth spot.6: small spacecraft with solar panels orbiting a red planet ---
rnd = random.Random(9)
body = bg('#10163a') + ''.join(circ(rnd.randint(10, 790), rnd.randint(60, 590), rnd.choice((2, 3)), '#fff6e0', 0) for _ in range(40))
body += circ(310, 330, 170, '#c8553d', 5) + pth('M200,260 C250,230 300,250 340,225 M190,350 C250,330 330,370 420,330 M240,430 C290,410 340,440 400,420', 'none', 6, '', '#a63f2b')
body += circ(250, 300, 22, '#b04a34', 3) + circ(380, 400, 14, '#b04a34', 3)
body += f'<ellipse cx="310" cy="330" rx="330" ry="120" transform="rotate(-18 310 330)" fill="none" stroke="#fff6e0" stroke-width="3.5" stroke-dasharray="4 14"/>'
sx, sy = 610, 210
body += f'<g transform="translate({sx} {sy}) rotate(-20)">' + rect(-30, -22, 60, 44, '#d9dce6', 4, 6) + rect(-100, -12, 60, 24, '#3a66c2', 4) + rect(40, -12, 60, 24, '#3a66c2', 4) + ln(-30, 0, -40, 0, INK, 4) + ln(30, 0, 40, 0, INK, 4)
body += ''.join(ln(-100 + 15 * k, -12, -100 + 15 * k, 12, '#8ab0ee', 2) + ln(40 + 15 * k, -12, 40 + 15 * k, 12, '#8ab0ee', 2) for k in range(1, 4)) + circ(0, -34, 8, '#d9dce6', 3) + ln(0, -22, 0, -28, INK, 3) + '</g>'
body += plain(620, 290, 'spacecraft with solar panels', 21, W, w=700) + plain(310, 560, 'a red planet', 24, W, w=700) + plain(400, 100, 'orbit', 22, W, w=700)
put('sci.sky.life-beyond-earth.L4', 'spot.6', body + plain(400, 42, 'A spacecraft orbiting a red planet', 28, W, w=800))

# --- the-sun spot.4: round bright spots of sunlight on a road under a neem tree ---
body = bg('#5d6172') + ln(0, 270, 800, 270, '#8f93a4', 7, '40 30')
rnd = random.Random(13)
for k in range(30):
    body += circ(rnd.randint(30, 770), rnd.randint(70, 540), rnd.choice((13, 16, 18, 22, 26)), '#f6e9ae', 0)
body += txt(400, 580, 'round bright spots of sunlight under a neem tree', 22)
put('sci.sky.the-sun.L4', 'spot.4', body + title('Round spots of light on a road'))

# --- doppler-and-shock spot.0: speedboat on a lake with a narrow V of ripples behind it ---
body = bg('#7fb7e6')
bx, by = 560, 300
for off in (0, 30, 60):
    body += pth(f'M{bx-300-off*2},{by-95-off*.6} L{bx-40},{by-4}', 'none', 5, '', W) + pth(f'M{bx-300-off*2},{by+95+off*.6} L{bx-40},{by+4}', 'none', 5, '', W)
body += pth(f'M{bx+90},{by} C{bx+60},{by-34} {bx-30},{by-34} {bx-50},{by-26} L{bx-50},{by+26} C{bx-30},{by+34} {bx+60},{by+34} {bx+90},{by}Z', '#fff6e0', 5)
body += rect(bx - 30, by - 14, 38, 28, '#e8593b', 4, 6) + ln(bx - 50, by, bx + 90, by, '#cfd3dc', 3)
body += arrow(bx + 30, by + 110, bx + 140, by + 110, INK, 5) + txt(bx + 100, by + 145, 'boat moves this way', 22) + txt(250, 560, 'a narrow V of ripples behind it', 22)
put('sci.sound.doppler-and-shock.L5', 'spot.0', body + title('A speedboat on a lake, from above'))

# --- noise-and-ears spot.2: no-horn road sign beside a hospital gate sign ---
body = bg('#e8dfc8') + ground(500, '#b9bdc9')
body += rect(60, 170, 360, 330, '#d9c9a0', 5) + rect(110, 340, 260, 160, '#9fb7c8', 5) + ln(240, 340, 240, 500, INK, 4)
body += rect(100, 124, 280, 46, W, 5, 6) + plain(240, 158, 'HOSPITAL', 28, w=800)
body += rect(206, 50, 68, 68, RED, 4, 6) + rect(236, 60, 8, 48, W, 0) + rect(216, 80, 48, 8, W, 0) + ln(240, 118, 240, 124, INK, 4)
body += txt(240, 540, 'hospital gate', 22)
body += ln(580, 200, 580, 520, '#6b6f80', 10) + circ(580, 200, 98, W, 6) + circ(580, 200, 82, 'none', 14).replace(f'stroke="{INK}"', f'stroke="{RED}"')
body += pth('M550,185 L570,185 L600,162 L600,238 L570,215 L550,215 Z', INK, 3) + pth('M612,180 q12,20 0,40', 'none', 5) + pth('M628,168 q20,32 0,64', 'none', 5)
body += ln(522, 142, 638, 258, RED, 14) + txt(580, 540, 'sign: no horn', 22)
put('sci.sound.noise-and-ears.L5', 'spot.2', body + title('No horn near a hospital'))

# --- crystals spot.5: white lump of phitkari on a barber's shelf beside a comb ---
body = bg('#e8dfc8') + rect(40, 400, 720, 30, '#a0693a', 5) + rect(60, 100, 680, 300, '#cfe0e6', 5) + rect(70, 110, 660, 280, '#e9f3f6', 0)
body += poly([(250, 400), (240, 330), (290, 280), (350, 260), (410, 290), (430, 350), (400, 400)], '#f5f9fb', 5)
body += ln(290, 280, 300, 400, '#cfe0e6', 3) + ln(350, 260, 340, 400, '#cfe0e6', 3) + ln(260, 330, 420, 340, '#cfe0e6', 3) + ln(255, 322, 275, 305, W, 5)
body += rect(520, 360, 220, 40, '#2f3a52', 4, 6) + ''.join(ln(528 + 12 * k, 400, 528 + 12 * k, 418, INK, 3) for k in range(17))
body += txt(335, 460, 'a lump of phitkari', 22) + txt(630, 460, 'comb', 22) + txt(400, 520, "on a barber's shelf", 22)
body += rect(120, 150, 150, 120, '#b8d0dc', 4) + ln(130, 260, 260, 160, W, 4)
put('sci.states.crystals.L3', 'spot.5', body + title('Phitkari on a barber shelf'))

# --- expanding-when-hot spot.5: newspaper weather box with a high and a low ---
body = bg('#e8dfc8') + newsprint(100, 70, 600, 480) + rect(120, 90, 560, 50, '#cfd3dc', 3) + plain(400, 127, 'THE DAILY NEWS', 30, w=800)
body += lines(120, 170, 260, 4) + lines(120, 250, 260, 3)
body += rect(420, 160, 260, 200, W, 5) + plain(550, 195, 'Weather today', 22, w=800) + ln(430, 208, 670, 208, INK, 3)
body += plain(450, 255, 'High', 24, a='start') + plain(660, 255, '34°C', 28, RED, a='end', w=800) + plain(450, 320, 'Low', 24, a='start') + plain(660, 320, '24°C', 28, BLUE, a='end', w=800)
body += lines(120, 400, 560, 4, 18) + lines(120, 480, 560, 2, 18)
body += plain(550, 392, 'an example, not a real forecast', 18, '#5a5f78', w=600)
put('sci.states.expanding-when-hot.L5', 'spot.5', body + title('The weather box, a high and a low'))

# --- particles spot.1: two steel pots of batter, one high and frothy, one flat ---
def pot(cx, top, w, h, level, frothy):
    b = poly([(cx - w / 2, top), (cx - w / 2 + 14, top + h), (cx + w / 2 - 14, top + h), (cx + w / 2, top)], '#cfd3dc', 5)
    ly = top + h * (1 - level)
    b += poly([(cx - w / 2 + 14 * (ly - top) / h + 4, ly), (cx + w / 2 - 14 * (ly - top) / h - 4, ly), (cx + w / 2 - 18, top + h - 4), (cx - w / 2 + 18, top + h - 4)], '#fff3d0', 0)
    if frothy:
        n = 9; xs = [cx - w / 2 + 24 + k * (w - 48) / (n - 1) for k in range(n)]
        for k, x in enumerate(xs): b += circ(round(x), ly - 4 - (k % 3) * 4, 16 + (k % 2) * 4, '#fff9e6', 4) 
    else: b += ln(cx - w / 2 + 14 * (ly - top) / h + 4, ly, cx + w / 2 - 14 * (ly - top) / h - 4, ly, INK, 4)
    b += pth(f'M{cx-w/2},{top} L{cx-w/2+14},{top+h} L{cx+w/2-14},{top+h} L{cx+w/2},{top}', 'none', 5) + rect(cx - w / 2 - 22, top + 18, 24, 16, '#8a8fa6', 3, 6) + rect(cx + w / 2 - 2, top + 18, 24, 16, '#8a8fa6', 3, 6)
    return b
body = bg('#f3e8d0') + ground(470, '#d9c9a0') + pot(215, 170, 270, 300, .88, True) + pot(585, 170, 270, 300, .38, False)
body += txt(215, 530, 'batter, high and frothy', 22) + txt(585, 530, 'batter, flat', 22) + txt(400, 580, 'two steel pots', 22)
put('sci.states.particles.L5', 'spot.1', body + title('Two pots of batter'))

# --- molecules spot.1: steel tumbler with a dome of water above the rim ---
body = bg('#f3e8d0') + ground(470, '#d9c9a0')
body += poly([(260, 190), (540, 190), (510, 470), (290, 470)], '#cfd3dc', 5) + poly([(272, 200), (528, 200), (503, 462), (297, 462)], WATER, 0) + ln(285, 215, 300, 440, W, 5)
body += f'<path d="M272,200 C282,118 518,118 528,200Z" fill="{WATER}"/>' + pth('M272,198 C282,112 518,112 528,198', 'none', 5) + pth('M310,150 C350,128 400,124 440,130', 'none', 5, '', W) + ln(252, 190, 272, 190, '#8a8fa6', 8) + ln(528, 190, 548, 190, '#8a8fa6', 8)
body += arrow(640, 120, 510, 148, INK, 4) + txt(650, 95, 'water bulges', 22) + txt(650, 122, 'above the rim', 22)
body += txt(400, 540, 'a steel tumbler, filled to the brim and a little more', 22)
put('sci.the-very-small.molecules.L4', 'spot.1', body + title('A dome of water above the rim'))

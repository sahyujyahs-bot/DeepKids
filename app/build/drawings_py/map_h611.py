"""Code-drawn set-up and 'spot it around you' pictures (batch h611): single objects, simple tools, plans and diagrams.
python3 app/build/drawings_py/map_h611.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h320 import T, pin, arrowl, thickline, pts, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE
from insects_l3 import wrap

GREEN, BROWN, W, CREAM, STEEL, DSTEEL = '#5fae4a', '#a0693a', '#ffffff', '#fff6e0', '#c9d6df', '#8c93a6'
WOOD, SAND, SKY = '#c9a36a', '#ecd9a0', '#bfe3f5'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, fill, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def ell(x, y, rx, ry, fill, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def path(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def line(x1, y1, x2, y2, col=INK, w=4, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s): return T(400, 40, s, 't')
def WT(x, y, s, size=22, col='#fff', a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:600 {size}px sans-serif;fill:{col}">{s}</text>'
def bg(col): return f'<rect width="800" height="600" fill="{col}"/>'
def paperclip(x, y, s=1, rot=0, col='#9aa3b5'):
    d = 'M-30,-8 L-30,-34 A20,20 0 0 1 10,-34 L10,12 A14,14 0 0 1 -18,12 L-18,-20'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="{d}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></g>')
def ruler(x, y, w, h, n, ticks_every=1):
    s = rect(x, y, w, h, '#f6e08a', 3)
    for i in range(n + 1):
        L = h * (.5 if i % 5 == 0 else .28)
        s += line(x + 10 + i * (w - 20) / n, y, x + 10 + i * (w - 20) / n, y + L, INK, 2)
    return s

# ---------- changing motion L2: tape on the floor ----------
body = rect(0, 400, 800, 200, '#e9dcc0', 0, 0) + line(0, 400, 800, 400, INK, 4)
for i in range(0, 8): body += line(i * 100 + 20, 400, i * 100 - 40, 600, '#d3c4a0', 3)
# catapult: stack of sticks, spoon on top, bowl hanging out
body += '<g transform="translate(-60 -360) scale(1.9)">' + rect(80, 345, 100, 55, '#e8c48a', 3) + ''.join(line(82, 345 + k * 13.7, 178, 345 + k * 13.7, INK, 2) for k in (1, 2, 3))
body += path('M70,338 L190,338 L240,322', 'none', 9) + path('M70,338 L190,338 L240,322', 'none', 4, 'style="stroke:#e8593b"')
body += ell(250, 322, 28, 14, '#e8593b', 4, -15) + rect(70, 355, 10, 8, '#f2a516', 2) + rect(165, 330, 12, 22, '#f2a516', 2)
body += '</g>' + T(215, 225, 'catapult', 's')
# tape
body += rect(100, 450, 600, 52, '#f6c744', 4) + ''.join(line(100 + i * 20, 450, 100 + i * 20, 450 + (30 if i % 5 == 0 else 16), INK, 2.5) for i in range(1, 30))
body += ell(660, 420, 15, 13, W, 4) + line(650, 416, 668, 424, '#bbb', 2)
body += thickline([(660, 392), (660, 372)], INK, 3) + T(660, 360, 'where the ball landed', 's') + T(100, 535, '0', 's') + T(400, 535, 'tape measure along the floor', 's')
put('sci.forces.changing-motion.L2', 'setup.p1x.2', body + title('Measure how far the ball went'))

# ---------- direction and size L4: sprouts on plate against wall ----------
body = bg('#e6cfae')
for r in range(0, 9):
    y = 60 + r * 55; body += line(0, y, 800, y, '#c9ad84', 3)
    for c in range(-1, 9): x = c * 110 + (55 if r % 2 else 0); body += line(x, y, x, y + 55, '#c9ad84', 3)
body += rect(0, 520, 800, 80, '#a9a08e', 0, 4)
body += circ(400, 320, 195, STEEL, 5) + circ(400, 320, 155, '#e1ebf1', 3)
body += rect(290, 215, 220, 210, '#f4f1e6', 8, 3) + rect(298, 225, 204, 190, '#dfe9e8', 6, 0)
rn = random.Random(4)
for sx, sy, ang in [(330, 255, 40), (400, 250, 160), (465, 262, 100), (345, 320, 130), (420, 315, 20), (480, 330, 70), (330, 385, 170), (395, 385, 60), (460, 390, 120)]:
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    body += thickline([(sx, sy), (sx + 14 * ca, sy + 14 * sa), (sx + 22 * ca, sy + 24 * sa)], W, 5) + ell(sx, sy, 15, 10, '#7cc05a', 3.5, ang - 10)
body += arrowl([(640, 200), (640, 410)], RED, 7) + T(640, 440, 'down', 't') + T(400, 560, 'plate leaning on the wall', 's')
put('sci.forces.direction-and-size.L4', 'setup.p1.1', body + title('Sprouts between damp tissue'))

# ---------- direction and size L5: washing line ----------
body = bg('#dff0f8') + rect(0, 470, 800, 130, '#9ad07a', 0, 4)
def sag(t): return (110 * (1 - t) ** 2 + 2 * 400 * t * (1 - t) + 690 * t * t, 190 * (1 - t) ** 2 + 2 * 480 * t * (1 - t) + 190 * t * t)
body += line(110, 190, 690, 190, '#8a98a8', 3, '8 8')
body += rect(96, 170, 28, 330, '#b08850', 4) + rect(676, 170, 28, 330, '#b08850', 4)
rope = [sag(i / 40) for i in range(41)]
mid = [p for p in rope if 290 <= p[0] <= 510]
cloth = mid + [(510, mid[-1][1] + 150), (480, mid[-1][1] + 160), (450, mid[-1][1] + 148), (400, mid[-1][1] + 165), (350, mid[-1][1] + 150), (320, mid[-1][1] + 160), (290, mid[0][1] + 150)]
body += poly(cloth, '#4a7fc4', 4) + ''.join(line(x, mid[len(mid) // 2][1] + 8, x + (4 if x > 400 else -4), mid[len(mid) // 2][1] + 135, '#3a66a0', 3) for x in range(320, 500, 45))
body += thickline(rope, INK, 5) + ''.join(rect(x - 6, sag((x - 110) / 580)[1] - 10, 12, 26, '#f6c744', 2, 3) for x in (310, 400, 490))
body += arrowl([(130, 215), (130, 330)], RED, 5) + T(220, 270, 'it sags', 's') if False else ''
body += line(690, 190, 690, 330, '#8a98a8', 2) + T(740, 265, 'sag', 's') + line(700, 190, 730, 190, INK, 2) + line(700, 330, 730, 330, INK, 2) + ''
put('sci.forces.direction-and-size.L5', 'spot.5', body + title('A washing line sags under a heavy cloth'))

# ---------- four forces L5: clip on plate, magnet on ruler ----------
body = bg('#e9d6b2') + circ(220, 330, 150, '#f0f4f7', 5) + circ(220, 330, 112, W, 3)
body += paperclip(250, 340, .8, 90)
body += rect(375, 305, 380, 56, '#f6e08a', 3) + ''.join(line(390 + i * 18.5, 305, 390 + i * 18.5, 305 + (28 if i % 5 == 0 else 15), INK, 2) for i in range(20))
body += rect(560, 262, 70, 108, '#e8593b', 6, 5) + rect(560, 262, 70, 30, '#c9d6df', 4, 5) if False else ''
body += rect(555, 255, 78, 105, '#8c93a6', 6) + rect(555, 255, 78, 52, '#e8593b', 6)
body += arrowl([(545, 300), (445, 300)], INK, 6) + T(500, 262, 'slide', 's')
body += T(220, 520, 'smooth plate and clip', 's') + T(570, 520, 'magnet on a ruler', 's')
put('sci.forces.four-forces.L5', 'setup.a2.0', body + title('Slide the magnet towards the clip'))

# ---------- four forces L5 ch1: magnets in a stack above the clip ----------
body = rect(0, 520, 800, 80, WOOD, 0, 4)
body += rect(560, 120, 24, 400, DSTEEL, 3) + rect(480, 120, 104, 24, DSTEEL, 3) + rect(480, 125, 14, 20, '#6a7388', 3) + rect(520, 515, 120, 14, '#6a7388', 4)
for i in range(3):
    body += rect(300, 144 + i * 52, 150, 52, ['#e8593b', '#4aa3df', '#e8593b'][i], 3, 4)
body += path('M375,370 C395,420 355,450 375,515', 'none', 2.5) + rect(358, 505, 34, 16, '#f6e8c0', 2, 3)
body += paperclip(375, 360, .9, 0)
body += rect(190, 125, 46, 395, '#f6e08a', 3) + ''.join(line(190, 140 + i * 19, 190 + (24 if i % 5 == 0 else 13), 140 + i * 19, INK, 2) for i in range(20))
body += arrowl([(380, 300), (380, 345)], INK, 4) if False else ''
body += line(485, 300, 485, 345, RED, 5, '2 8') if False else ''
body += path('M470,300 L490,300 L490,345 L470,345', 'none', 4, f'style="stroke:{RED}"') + T(620, 330, 'the gap', 's', 'start') if False else ''
body += path('M470,300 L492,300 M470,345 L492,345 M481,300 L481,345', 'none', 4, f'style="stroke:{RED}"') + T(505, 330, 'the gap', 's', 'start')
body += T(300, 560, 'thread taped to the table', 's') if False else T(375, 560, 'clip on a thread', 's')
put('sci.forces.four-forces.L5', 'setup.ch1.0', body + title('Three magnets above the clip'))

# ---------- DNA and RNA L4: a tree of words ----------
BASE = {'A': '#e8593b', 'T': '#4aa3df', 'G': '#5fae4a', 'C': '#f6c744'}
def word(x, y, letters, r=22):
    n = len(letters); x0 = x - (n - 1) * (r + 3)
    return ''.join(circ(x0 + i * (2 * r + 6), y, r, BASE[c], 4) + f'<text x="{x0 + i * (2 * r + 6)}" y="{y + 9}" text-anchor="middle" style="font:700 26px sans-serif;fill:{INK}">{c}</text>' for i, c in enumerate(letters))
body = ''
tops = [(120, 'ATA'), (280, 'ATT'), (440, 'ATG'), (600, 'ATC')]
tops = [(110 + i * 193, 'AT' + c) for i, c in enumerate('ATGC')]
for x, w in tops: body += thickline([(400, 190), (x, 380)], INK, 4)
body += word(400, 160, 'AT', 30) + ''.join(word(x, 410, w, 20) for x, w in tops)
body += T(400, 255, 'add a third base', 's') if False else ''
body += T(400, 98, 'one two-base word', 's') + T(400, 490, 'four new three-base words', 's')
body += ''.join(T(x, 360 - 20, '+ ' + w[-1], 's') for x, w in tops) if False else ''
put('sci.genetics.dna-and-rna.L4', 'setup.a1.2', body + title('A small tree of words'))

# ---------- diseases and medicines L4: strip of 14 boxes ----------
body = ''
bw = 700 / 14
for i in range(14):
    body += rect(50 + i * bw, 240, bw, 110, W, 0, 4) + T(50 + i * bw + bw / 2, 305, str(i + 1), 't')
body += T(400, 210, 'one box for each day', 's') + T(400, 400, '14 boxes: the days of an imagined case of chickenpox', 's')
put('sci.health.diseases-and-medicines.L4', 'setup.a3.0', body + title('A paper strip of 14 days'))

# ---------- how diseases spread: covered pot with tap and ladle ----------
body = bg('#f1e2c0') + rect(0, 520, 800, 80, '#cdb88a', 0, 4)
body += rect(230, 430, 230, 20, '#8c6a46', 4) + rect(250, 450, 18, 70, '#8c6a46', 3) + rect(422, 450, 18, 70, '#8c6a46', 3)
body += path('M250,190 C170,250 175,420 255,432 L435,432 C515,420 520,250 440,190Z', '#c9703a', 5)
body += path('M215,300 C300,330 395,330 480,300', 'none', 3, 'style="stroke:#a35526"')
body += path('M225,190 L465,190 C455,150 235,150 225,190Z', '#b3602c', 5) + circ(345, 140, 16, '#8c4a20', 4) + rect(325, 130, 40, 10, '#b3602c', 4) if False else ''
body += path('M240,196 L450,196 L440,170 C400,130 290,130 250,170Z', '#b3602c', 5) + circ(345, 128, 14, '#8c4a20', 4)
body += rect(430, 340, 70, 22, '#c9d6df', 6) + rect(488, 340, 14, 52, '#c9d6df', 4) + rect(480, 388, 30, 12, '#8c93a6', 3)
body += circ(555, 380, 9, '#6a7388', 3) if False else ''
body += line(640, 70, 640, 100, INK, 4) + path('M640,100 L640,330', 'none', 7, 'style="stroke:#6a7388"') + circ(640, 400, 36, '#c9d6df', 5) + ell(640, 388, 28, 9, '#8c93a6', 3)
body += rect(615, 60, 50, 14, '#6a7388', 4) + path('M640,74 C660,78 665,92 650,96', 'none', 5)
body += T(335, 560, 'covered pot with a tap', 's') + T(640, 475, 'ladle on a hook', 's')
put('sci.health.how-diseases-spread.L2', 'spot.1', body + title('A covered water pot'))

# ---------- models and diagrams L3: bus shelter board ----------
body = bg('#e8f1f5') + rect(0, 500, 800, 100, '#b9b4a6', 0, 4)
body += rect(120, 120, 560, 40, '#4aa3df', 6) + rect(140, 160, 20, 340, DSTEEL, 3) + rect(640, 160, 20, 340, DSTEEL, 3)
body += rect(190, 190, 430, 250, W, 8, 5)
xs = [225 + i * 62 for i in range(7)]
body += thickline([(xs[0], 290), (xs[-1], 290)], '#e8593b', 9)
for i, x in enumerate(xs): body += circ(x, 290, 17 if i in (0, 6) else 12, YEL if i in (0, 6) else W, 4)
body += ''.join(rect(x - 20, 330 + 0, 40, 8, '#cfd6dd', 3, 0) for x in xs)
body += rect(215, 210, 90, 20, '#cfd6dd', 3, 0) + rect(215, 232, 60, 12, '#cfd6dd', 3, 0)
body += rect(190, 470, 420, 18, '#a77d44', 4)
body += T(400, 570, 'a route drawn as a row of stops joined by a line', 's')
put('sci.how-we-know.models-and-diagrams.L3', 'spot.6', body + title('A bus shelter route board'))

# ---------- stories of discovery L1: shirt in bucket ----------
body = bg('#e9f2f6') + rect(0, 500, 800, 100, '#d8c9a8', 0, 4)
body += poly([(240, 380), (560, 380), (525, 515), (275, 515)], '#7aa3d4', 5) + ell(400, 380, 160, 34, '#bfe3f5', 5)
body += poly([(300, 330), (345, 270), (385, 290), (415, 290), (455, 270), (500, 330), (470, 385), (452, 362), (450, 395), (350, 395), (348, 362), (330, 385)], W, 5)
body += path('M385,290 Q400,318 415,290', 'none', 4) + ell(414, 345, 22, 18, RED, 3, 20)
body += path('M240,380 C250,420 330,432 400,432 C470,432 550,420 560,380 L525,515 L275,515Z', '#7aa3d4', 5)
body += path('M240,380 C250,420 330,432 400,432 C470,432 550,420 560,380', 'none', 5)
for x, y, r in [(310, 405, 7), (360, 418, 5), (450, 412, 8), (500, 400, 5)]: body += circ(x, y, r, W, 2.5, 'fill-opacity=".85"')
body += T(400, 562, 'a white shirt in a bucket: a red spot where the stain was', 's')
put('sci.how-we-know.stories-of-discovery.L1', 'spot.0', body + title('A yellow stain turned red'))

# ---------- lasers L4: lens gathers torch light ----------
body = bg('#2b3350') + rect(640, 60, 60, 480, '#e9dcc0', 0, 4) + rect(0, 540, 800, 60, '#5b6280', 0, 4)
body += '<polygon points="215,280 330,215 330,385 215,320" fill="#f6e08a" fill-opacity=".35"/>'
body += '<polygon points="330,215 640,300 640,300 330,385" fill="#f6e08a" fill-opacity=".35"/>'
for y0, y1 in ((215, 215), (385, 385)): body += line(330, y0, 640, 300, '#f6e08a', 3)
body += line(215, 280, 330, 215, '#f6e08a', 3) + line(215, 320, 330, 385, '#f6e08a', 3) + line(215, 300, 330, 300, '#f6e08a', 3) + line(330, 300, 640, 300, '#f6e08a', 3)
body += rect(60, 270, 110, 60, '#e8593b', 6) + poly([(170, 262), (215, 280), (215, 320), (170, 338)], '#c9d6df', 4) + rect(40, 285, 20, 30, '#6a7388', 4)
body += path('M330,200 C375,260 375,340 330,400 C285,340 285,260 330,200Z', '#bfe3f5', 5, 'fill-opacity=".75"') + circ(330, 300, 112, 'none', 6, 'style="stroke:#8c93a6" stroke-dasharray="0" fill-opacity="0"') if False else ''
body += ell(330, 300, 30, 100, '#bfe3f5', 5, 0, 'fill-opacity=".7"') + path('M330,400 L330,470', 'none', 12, 'style="stroke:#1f2440"') + path('M330,400 L330,470', 'none', 6, 'style="stroke:#a77d44"')
body += circ(640, 300, 16, '#fff6c0', 3, 'style="stroke:#f6c744"')
body += WT(115, 360, 'torch', 22) + WT(330, 510, 'magnifying glass', 22) + WT(670, 520, 'wall', 22) + WT(560, 250, 'small spot', 22) if False else ''
body += WT(115, 370, 'torch', 22) + WT(330, 510, 'magnifying glass', 22) + WT(752, 306, 'wall', 22) + WT(560, 250, 'small spot', 22)
put('sci.light.lasers.L4', 'setup.ch1.2', body + WT(400, 40, 'A lens gathers the light into a small spot', 26))

# ---------- lasers L5: three plates ----------
body = ''
plates = [('Top', 150, [(-22, -10), (24, 14), (0, 28)]), ('Middle', 300, [(-30, 4), (18, -22)]), ('Bottom', 450, [(-34, -16), (14, -26), (-8, 6), (34, 12), (-30, 28)])]
bean = lambda x, y, a: ell(x, y, 12, 8, '#a5683a', 3, a)
rn = random.Random(7)
for nm, y, bs in plates:
    body += ell(330, y + 12, 130, 42, '#aab3c0', 5) + ell(330, y, 130, 42, STEEL, 5) + ell(330, y, 100, 28, '#e1ebf1', 3)
    body += ''.join(bean(330 + dx * 1.8, y + dy * .9, rn.randint(0, 150)) for dx, dy in bs)
    body += T(500, y + 8, nm, 't', 'start')
body += T(400, 570, '10 beans in all: an example of how they might sit', 's')
put('sci.light.lasers.L5', 'setup.a1.1', body + title('Three plates for the three-tray game'))

# ---------- light in space L4: crescent moon ----------
body = bg('#10152e')
rn = random.Random(3)
for _ in range(60):
    x, y = rn.randint(10, 790), rn.randint(60, 590)
    if (x - 380) ** 2 + (y - 270) ** 2 > 200 ** 2: body += circ(x, y, rn.choice([1.5, 2, 2.5]), '#fff6e0', 0)
body += '<defs><mask id="cr"><rect width="800" height="600" fill="#000"/><circle cx="380" cy="270" r="110" fill="#fff"/><circle cx="335" cy="225" r="100" fill="#000"/></mask></defs>'
body += circ(380, 270, 110, '#1b2140', 0) + '<circle cx="380" cy="270" r="110" fill="#f6e8b0" mask="url(#cr)"/>'
body += line(800, 600, 470, 345, '#f6e08a', 5, '3 14') + line(740, 570, 700, 540, '#f6e08a', 0)
body += WT(480, 480, 'sunlight from', 22, '#f6e08a') + WT(480, 508, 'beyond the page', 22, '#f6e08a')
put('sci.light.light-in-space.L4', 'spot.1', body + WT(400, 40, 'A crescent Moon in the night sky', 26))

# ---------- light in space L4: where a lamp's light goes ----------
body = bg('#1d2548') + rect(0, 520, 800, 80, '#3a4468', 0, 4)
body += rect(390, 300, 20, 230, '#6a7388', 4) + rect(350, 515, 100, 14, '#6a7388', 4)
body += path('M335,235 Q400,150 465,235 Q470,300 400,305 Q330,300 335,235Z', '#fff2b0', 5) + path('M340,215 Q400,130 460,215', 'none', 8, 'style="stroke:#6a7388"')
for a, lab in ((-90, 'up'), (-45, ''), (0, 'sideways'), (45, ''), (90, 'down'), (135, ''), (180, 'sideways'), (-135, '')):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    if a != 90: body += arrowl([(400 + 95 * ca, 245 + 85 * sa), (400 + 175 * ca, 245 + 150 * sa)], '#f6e08a', 6)
body += arrowl([(355, 320), (355, 410)], '#f6e08a', 6) + arrowl([(445, 320), (445, 410)], '#f6e08a', 6)
body += WT(400, 50 + 20, 'up', 24, '#f6e08a') if False else ''
body += WT(400, 62, 'up', 24, '#f6e08a') + WT(690, 255, 'sideways', 24, '#f6e08a') + WT(110, 255, 'sideways', 24, '#f6e08a') + WT(400, 506, 'down', 24, '#f6e08a') if False else ''
body += WT(400, 78, 'up', 24, '#f6e08a') + WT(676, 258, 'sideways', 24, '#f6e08a') + WT(124, 258, 'sideways', 24, '#f6e08a') + WT(520, 430, 'down', 24, '#f6e08a')
put('sci.light.light-in-space.L4', 'setup.a3.1', body + WT(400, 40, 'A lamp lights in every direction', 26) if False else body + WT(400, 36, 'A lamp lights in every direction', 26))

# ---------- transparent and opaque L3: glass on steel table, bright patch ----------
def glass(x, y, w, h, wl=.62, bubbles=False):
    top, bot = w, w * .72
    g = poly([(x - top / 2, y - h), (x + top / 2, y - h), (x + bot / 2, y), (x - bot / 2, y)], '#e9f6fb', 4, 'fill-opacity=".75"')
    yw = y - h * wl; tw = top - (top - bot) * (1 - wl)
    g += poly([(x - tw / 2, yw), (x + tw / 2, yw), (x + bot / 2 - 3, y - 3), (x - bot / 2 + 3, y - 3)], '#9fd4f0', 0, 'fill-opacity=".7"')
    g += line(x - tw / 2, yw, x + tw / 2, yw, '#5aa5d2', 3)
    g += poly([(x - top / 2, y - h), (x + top / 2, y - h), (x + bot / 2, y), (x - bot / 2, y)], 'none', 4)
    return g
body = bg('#e6eef3') + poly([(0, 330), (800, 330), (800, 600), (0, 600)], '#b9c3cc', 0) + line(0, 330, 800, 330, INK, 4)
for k in range(1, 7): body += line(0, 330 + k * k * 7.5, 800, 330 + k * k * 7.5, '#a5b0ba', 2)
body += ell(300, 470, 80, 18, '#8e99a4', 0, 0, 'fill-opacity=".5"') + glass(300, 470, 130, 210)
body += path('M470,470 C500,440 560,445 600,462 C640,478 650,505 610,520 C560,535 500,520 470,470Z', '#fff7c4', 0) + path('M510,478 C540,462 585,468 600,485 C590,500 550,505 520,495Z', '#fffbe0', 0)
body += '<polygon points="470,470 600,462 610,520" fill="#fff7c4" fill-opacity="0"/>'
body += WT(300, 560, 'glass of water', 22, INK) if False else T(300, 565, 'glass of water', 's') + T(560, 565, 'bright patch of light', 's')
put('sci.light.transparent-opaque.L3', 'spot.7', body + title('Light through a glass of water'))

# ---------- what is light L4: phone sees remote's light ----------
body = bg('#dfe7ee') + rect(250, 70, 300, 480, '#2b2f3e', 34, 6) + rect(268, 108, 264, 404, '#12142a', 12, 0) + circ(400, 90, 6, '#555a70', 0)
body += '<defs><radialGradient id="gl"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#e6d4ff"/><stop offset="1" stop-color="#8a4fb3" stop-opacity="0"/></radialGradient></defs>'
body += rect(370, 330, 60, 182, '#3a3f55', 14, 3) + rect(380, 345, 40, 14, '#555a70', 4, 0) + ell(400, 330, 30, 12, '#2b2f3e', 3)
body += '<circle cx="400" cy="322" r="64" fill="url(#gl)"/>' + circ(400, 322, 9, W, 0)
for a in (-60, -30, 0, 30, 60, 150, 180, 210):
    r = math.radians(a - 90); body += line(400 + 52 * math.cos(r), 322 + 52 * math.sin(r), 400 + 82 * math.cos(r), 322 + 82 * math.sin(r), '#d9bfff', 4) if False else ''
body += WT(400, 206, 'phone screen', 22, '#8c93a6') + T(660, 330, 'tip of a TV remote', 's') + T(660, 358, 'seen on the screen', 's')
body += thickline([(560, 322), (470, 322)], INK, 3, '6 6') if False else ''
body += T(150, 330, 'purple-white', 's') + T(150, 358, 'flicker', 's') + arrowl([(215, 330), (330, 322)], INK, 4)
put('sci.light.what-is-light.L4', 'spot.1', body + title('A phone screen shows the remote\'s light'))

# ---------- compass and earth L4: bowl with floating needle, plan being turned ----------
body = bg('#e9d6b2')
body += circ(230, 330, 150, '#c9d6df', 6) + circ(230, 330, 125, '#9fd4f0', 3)
body += f'<g transform="rotate(-28 230 330)">' + poly([(230, 283), (221, 330), (239, 330)], '#e8593b', 3) + poly([(230, 377), (221, 330), (239, 330)], '#e1ebf1', 3) + '</g>' + circ(230, 330, 5, INK, 0)
body += T(230, 520, 'bowl of water, floating needle', 's')
pl = '<g transform="translate(580 320) rotate(14)">' + rect(-130, -130, 260, 260, W, 4, 4) + rect(-110, -110, 110, 100, '#ffe3d0', 0, 3) + rect(0, -110, 110, 100, '#d9f0d0', 0, 3) + rect(-110, 0, 110, 110, '#d6e6f7', 0, 3) + rect(0, 0, 110, 110, '#fff2c0', 0, 3) + '</g>'
body += pl + path('M740,200 A175,175 0 0 1 720,250', 'none', 5) if False else pl
body += path('M705,170 C745,210 750,270 725,320', 'none', 5) + poly([(725, 322), (712, 306), (738, 302)], INK, 3)
body += T(580, 520, 'paper plan, being turned', 's')
put('sci.magnets.compass-and-earth.L4', 'setup.a1.1', body + title('Float the needle beside your plan'))

# ---------- electromagnets L4: pencil box with magnetic clasp ----------
body = bg('#e1ebe9') + rect(0, 440, 800, 160, '#c9a36a', 0, 4)
body += rect(150, 250, 400, 190, '#4aa3df', 14, 5) + rect(150, 250, 400, 62, '#3b8cc4', 14, 5) + rect(150, 296, 400, 16, '#3b8cc4', 0, 0) + line(150, 312, 550, 312, INK, 4)
body += rect(325, 290, 50, 40, '#c9d6df', 8, 5) + circ(350, 310, 9, '#8c93a6', 3)
body += paperclip(412, 345, 1.0, 90) + paperclip(0, 0, 0)
body += ''.join(line(x, y, x + 16, y - 16, '#fff', 0) for x, y in [])
body += T(350, 210, 'magnetic clasp', 's') + arrowl([(350, 222), (350, 282)], INK, 4) + T(500, 400, 'steel paper clip', 's') if False else ''
body += T(350, 215, 'magnetic clasp', 's') + arrowl([(350, 226), (350, 284)], INK, 4) + T(560, 400, 'steel paper clip', 's', 'start') + arrowl([(550, 392), (445, 360)], INK, 4)
body += T(350, 500, 'a pencil box', 's')
put('sci.magnets.electromagnets.L4', 'spot.3', body + title('A magnetic clasp holds a paper clip'))

# ---------- making things: cloth L5: sari cradle ----------
body = bg('#e9f0f4') + rect(0, 0, 800, 70, '#cdb88a', 0, 4) + rect(0, 520, 800, 80, '#d8c9a8', 0, 4)
body += circ(400, 74, 12, '#6a7388', 4) + path('M400,86 L400,120', 'none', 6)
cx = 400
body += path(f'M{cx},120 C{cx - 90},160 {cx - 190},230 {cx - 200},300 C{cx - 190},400 {cx - 90},440 {cx},440 C{cx + 90},440 {cx + 190},400 {cx + 200},300 C{cx + 190},230 {cx + 90},160 {cx},120Z', '#d6478f', 5)
body += path(f'M{cx},120 C{cx - 60},200 {cx - 120},300 {cx - 160},400', 'none', 3, 'style="stroke:#9c2d68"') + path(f'M{cx},120 C{cx + 60},200 {cx + 120},300 {cx + 160},400', 'none', 3, 'style="stroke:#9c2d68"')
body += path(f'M{cx - 200},300 C{cx - 190},400 {cx - 90},440 {cx},440 C{cx + 90},440 {cx + 190},400 {cx + 200},300', 'none', 12, 'style="stroke:#f6c744"') + path(f'M{cx - 200},300 C{cx - 190},400 {cx - 90},440 {cx},440 C{cx + 90},440 {cx + 190},400 {cx + 200},300', 'none', 4)
body += path('M230,490 Q400,545 570,490', 'none', 5) + poly([(222, 484), (244, 478), (236, 500)], INK, 3) + poly([(578, 484), (556, 478), (564, 500)], INK, 3) + T(400, 575, 'swings gently', 's')
put('sci.making-things.cloth.L5', 'spot.5', body + title('A sari hung from a hook as a cradle'))

# ---------- magnetic materials L4: electricity meter ----------
body = bg('#e4e9ee') + rect(0, 540, 800, 60, '#b9b4a6', 0, 4)
body += rect(250, 60, 300, 440, '#e9ecef', 26, 6) + rect(300, 100, 200, 60, '#1f2440', 8, 4)
for i, d in enumerate('00472'): body += rect(308 + i * 38, 108, 34, 44, W, 3, 3) + f'<text x="{325 + i * 38}" y="141" text-anchor="middle" style="font:700 30px monospace;fill:{INK}">{d}</text>'
body += circ(400, 310, 100, '#cfd6dd', 6) + circ(400, 310, 84, '#d9eef8', 3, 'fill-opacity=".9"')
body += circ(400, 310, 72, '#c0c6cf', 4) + rect(400, 303, 72, 14, '#e8593b', 0, 3)
body += path('M320,230 A100,100 0 0 1 400,210', 'none', 0)
body += path('M455,235 A100,100 0 0 1 495,310', 'none', 5) + poly([(496, 318), (484, 300), (507, 300)], INK, 3)
body += rect(290, 440, 40, 42, '#8c93a6', 4) + rect(380, 440, 40, 42, '#8c93a6', 4) + rect(470, 440, 40, 42, '#8c93a6', 4)
body += T(400, 195, 'counter', 's') if False else T(585, 140, 'the counter', 's', 'start') + arrowl([(578, 130), (512, 130)], INK, 4)
body += T(585, 330, 'disc with a red mark', 's', 'start') + T(585, 358, 'the disc turns', 's', 'start') + arrowl([(578, 312), (512, 312)], INK, 4)
put('sci.materials.magnetic-materials.L4', 'spot.6', body + title('An old electricity meter'))

# ---------- germs L3: lift buttons ----------
body = bg('#b9c0cc') + rect(300, 60, 200, 490, '#d4d9e0', 22, 6)
labels = ['4', '3', '2', '1', 'G']
for i, l in enumerate(labels):
    y = 130 + i * 90; sh = (l == 'G')
    body += circ(400, y, 34, '#f0f3f6' if sh else '#a9b0bb', 5) + circ(400, y, 25, '#ffffff' if sh else '#8c93a6', 3)
    body += f'<text x="400" y="{y + 10}" text-anchor="middle" style="font:700 28px sans-serif;fill:{INK}">{l}</text>'
body += ''.join(line(400 + 46 * math.cos(math.radians(a)), 490 + 46 * math.sin(math.radians(a)), 400 + 62 * math.cos(math.radians(a)), 490 + 62 * math.sin(math.radians(a)), '#f6c744', 5) for a in (-150, -110, -70, -30))
body += T(535, 485, 'ground floor', 't', 'start') + T(535, 515, 'shinier than the rest', 's', 'start')
put('sci.microorganisms.germs.L3', 'spot.1', body + title('A row of lift buttons'))

# ---------- microbes everywhere L4: bread in a closed box ----------
body = bg('#e9efe9') + rect(0, 440, 800, 30, '#a77d44', 0, 4) + rect(0, 470, 800, 130, '#c9a36a', 0, 0) + line(0, 470, 800, 470, INK, 3)
body += path('M290,365 C250,340 270,260 340,258 C360,215 450,215 465,258 C535,260 545,345 505,365 L505,420 L290,420Z', '#e8c27a', 5)
body += path('M300,372 C265,345 280,272 345,270 C365,230 440,230 455,270 C520,272 530,340 495,372 L495,412 L300,412Z', '#f7e6b8', 0)
rn = random.Random(9)
for cx0, cy0, n, col in [(350, 300, 9, '#7aa88a'), (440, 330, 8, '#9fb7a2'), (400, 270, 6, '#cfd8d0'), (330, 380, 6, '#7aa88a'), (470, 385, 5, '#cfd8d0')]:
    for _ in range(n): body += circ(cx0 + rn.randint(-26, 26), cy0 + rn.randint(-18, 18), rn.randint(7, 13), col, 0, 'fill-opacity=".85"')
body += rect(230, 190, 340, 250, '#d8f0f8', 14, 5, 'fill-opacity=".28"') + rect(222, 178, 356, 26, '#bfe3f5', 8, 5, 'fill-opacity=".6"')
body += line(250, 215, 250, 330, W, 6) + T(400, 520, 'a slice of bread in a closed clear box', 's') + T(400, 560, 'fuzzy patches have grown on it', 's')
put('sci.microorganisms.microbes-everywhere.L4', 'spot.2', body + title('Fuzzy patches on bread'))

# ---------- microbes everywhere L5: tiffin of curd rice ----------
body = bg('#f2e6c8') + circ(400, 320, 235, '#aab3c0', 6) + circ(400, 320, 210, STEEL, 4) + circ(400, 320, 175, '#ffffff', 4)
rn = random.Random(11)
for _ in range(120):
    a, r = rn.random() * 6.283, rn.random() ** .5 * 160
    body += ell(400 + r * math.cos(a), 320 + r * math.sin(a), 8, 4, '#f4efe0', 0, rn.randint(0, 180))
for _ in range(16):
    a, r = rn.random() * 6.283, rn.random() ** .5 * 130
    x, y = 400 + r * math.cos(a), 320 + r * math.sin(a)
    body += ell(x, y, 12, 9, '#c4243b', 3, rn.randint(0, 180)) + ell(x - 3, y - 3, 4, 3, '#ff8a96', 0, 0)
body += T(400, 590, 'curd rice in a steel tiffin box, with pomegranate seeds', 's')
put('sci.microorganisms.microbes-everywhere.L5', 'spot.5', body.replace(bg('#f2e6c8'), bg('#f2e6c8')) + title('Curd rice, seen from above'))

# ---------- parasites L4: stepwell from above ----------
body = bg('#e3d3a8')
x0, y0, sz = 160, 70, 480
n, st = 8, 24
for i in range(n):
    d = i * st; body += rect(x0 + d, y0 + d, sz - 2 * d, sz - 2 * d, ['#d9c9a0', '#c4ae7e'][i % 2], 0, 3)
d = n * st
body += rect(x0 + d, y0 + d, sz - 2 * d, sz - 2 * d, '#4f8f4a', 0, 5)
body += T(400, 575, 'a deep stone stepwell, seen from above: steps go down to green water', 's')
put('sci.microorganisms.parasites.L4', 'spot.2', body + title('Steps going down to the water'))

# ---------- symmetry in nature L4: footprints on a beach ----------
body = bg('#efdfaf') + f'<path d="M0,0 L800,0 L800,150 C700,175 620,130 520,160 C420,190 330,135 230,160 C130,185 60,140 0,165Z" fill="#8fd0ea"/>'
body += path('M0,165 C60,140 130,185 230,160 C330,135 420,190 520,160 C620,130 700,175 800,150', 'none', 4)
body += path('M0,195 C60,170 130,215 230,190 C330,165 420,220 520,190 C620,160 700,205 800,180', 'none', 3, 'style="stroke:#ffffff;stroke-opacity:.8"')
def foot(x, y, left, rot=0):
    m = 1 if left else -1
    g = path('M-20,-20 C-24,-50 22,-50 22,-18 C22,0 10,10 12,28 C12,52 -12,52 -12,28 C-12,10 -20,0 -20,-20Z', '#b89a63', 0, 'style="stroke:none"') if False else ''
    g = ell(0, -12, 21, 32, '#b89a63', 0) + ell(0, 30, 13, 18, '#b89a63', 0) + ell(0, 8, 14, 22, '#b89a63', 0)
    g += ''.join(ell(m * (15 - k * 8.5), -48 + k * 3, 7.5 - k * .9, 7.5 - k * .9, '#b89a63', 0) for k in range(5))
    return f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>'
for k in range(5):
    y = 520 - k * 72; left = k % 2 == 0
    body += foot(345 if left else 455, y, left, -4 if left else 4)
body += T(400, 590, 'left, right, left, right: the sea behind', 's')
put('sci.patterns-symmetry.symmetry-in-nature.L4', 'spot.0', body + title('Footprints along a beach'))

# ---------- maps and directions L4: zigzag hill road ----------
body = bg('#dff0f8') + path('M0,520 C120,300 250,120 400,100 C560,90 680,300 800,520Z', '#8fcf6a', 5) + rect(0, 520, 800, 80, '#6fae52', 0, 4)
road = [(300, 540), (560, 470), (260, 400), (540, 330), (290, 270), (500, 205), (360, 150)]
body += thickline(road, INK, 26) + thickline(road, '#a9a08e', 18) + thickline(road, '#f4efe0', 2, '10 10')
bx, by = 540, 330
body += f'<g transform="translate({bx} {by - 12}) rotate(-18)">' + rect(-34, -18, 68, 34, '#e8593b', 6, 4) + ''.join(rect(-26 + k * 17, -11, 13, 11, '#bfe3f5', 1, 2.5) for k in range(4)) + circ(-18, 17, 6, INK, 0) + circ(18, 17, 6, INK, 0) + '</g>'
body += T(635, 336, 'bus on a bend', 's', 'start') + arrowl([(628, 326), (588, 316)], INK, 4)
body += T(400, 575, 'a road winding up a green hill in zigzag bends', 's')
put('sci.planet-earth.maps-and-directions.L4', 'spot.4', body + title('A zigzag road up a hill'))

# ---------- volcanoes and earthquakes L5: toothpicks on a sand hill ----------
body = bg('#fff6e0') + rect(60, 330, 680, 190, '#c9a36a', 6, 5) + rect(60, 330, 680, 190, 'none', 6, 5)
body += path('M64,420 C160,360 260,345 330,300 C380,270 420,270 470,300 C540,345 640,360 736,420 L736,516 L64,516Z', '#ecd9a0', 5)
body += ell(400, 440, 120, 58, '#e8593b', 5, 0, 'fill-opacity=".9"') + rect(20, 436, 280, 14, '#bfe3f5', 4, 4, 'fill-opacity=".9"') + rect(20, 436, 280, 14, 'none', 4, 4) if False else ''
body += ell(400, 448, 115, 50, '#e8593b', 5) + rect(4, 442, 285, 14, '#f6e08a', 3) + rect(4, 442, 285, 14, 'none', 3)
for x, y, a in [(215, 372, -22), (305, 318, -11), (400, 288, 0), (495, 318, 11), (585, 372, 22)]:
    body += f'<g transform="translate({x} {y}) rotate({a})">' + line(0, -80, 0, 28, INK, 9) + line(0, -80, 0, 28, '#e8c48a', 5) + '</g>'
body += T(400, 195, 'toothpicks stand upright in a line', 's') + T(400, 560, 'the balloon grows under the sand: the outer toothpicks lean outward', 's')
body += T(40, 424, 'straw', 's', 'start')
body += T(400, 456, 'balloon', 's')
put('sci.planet-earth.volcanoes-and-earthquakes.L5', 'setup.a2.1', body + title('Toothpicks tilt as the ground bulges'))

# ---------- photosynthesis L5: strain through cotton cloth ----------
body = bg('#f1e8d2') + rect(0, 500, 800, 100, WOOD, 0, 4)
body += '<g transform="rotate(-38 250 300)">' + path('M150,240 L350,240 L330,350 C320,375 180,375 170,350Z', '#c9d6df', 5) + path('M160,262 L340,262 L328,350 C320,368 180,368 172,350Z', '#3f8a3a', 0) + '</g>'
body += path('M338,330 C380,380 400,420 405,455', 'none', 12, 'style="stroke:#3f8a3a"') + path('M338,330 C380,380 400,420 405,455', 'none', 3, 'style="stroke:#7cc05a"')
body += path('M345,440 L465,440 L455,500 L355,500Z', '#e9f6fb', 4, 'fill-opacity=".5"') if False else ''
gx, gy = 405, 500
body += poly([(gx - 70, gy - 120), (gx + 70, gy - 120), (gx + 52, gy), (gx - 52, gy)], '#e9f6fb', 4, 'fill-opacity=".6"') + poly([(gx - 62, gy - 50), (gx + 62, gy - 50), (gx + 52, gy - 4), (gx - 52, gy - 4)], '#4f9a45', 0, 'fill-opacity=".9"')
body += path(f'M{gx - 95},{gy - 128} C{gx - 60},{gy - 100} {gx + 60},{gy - 100} {gx + 95},{gy - 128} L{gx + 70},{gy - 118} C{gx + 40},{gy - 134} {gx - 40},{gy - 134} {gx - 70},{gy - 118}Z', '#ffffff', 4)
body += path(f'M{gx - 78},{gy - 122} C{gx - 40},{gy - 108} {gx + 40},{gy - 108} {gx + 78},{gy - 122}', 'none', 2, 'style="stroke:#c9c2b0"')
body += poly([(gx - 70, gy - 120), (gx + 70, gy - 120), (gx + 52, gy), (gx - 52, gy)], 'none', 4)
body += T(190, 450, 'bowl of green liquid', 's') + T(690, 380, 'cotton cloth over a', 's') + T(690, 408, 'small clear glass', 's') + arrowl([(600, 390), (520, 372)], INK, 4)
put('sci.plants.photosynthesis.L5', 'setup.a3.1', body + title('Strain the green liquid through cloth'))

# ---------- seed dispersal L3: crowded cup, roomy cup ----------
def cup(x, y):
    return poly([(x - 100, y - 150), (x + 100, y - 150), (x + 78, y), (x - 78, y)], '#f6e8c0', 5) + poly([(x - 97, y - 118), (x + 97, y - 118), (x + 78, y - 3), (x - 78, y - 3)], '#7a5638', 0) + path(f'M{x - 100},{y - 150} L{x + 100},{y - 150}', 'none', 5)
def seedling(x, y, h, sc=1):
    return (line(x, y, x, y - h, '#4f9a45', 4 * sc) + ell(x - 11 * sc, y - h, 11 * sc, 6 * sc, '#7cc05a', 2.5 * sc, -25) + ell(x + 11 * sc, y - h, 11 * sc, 6 * sc, '#7cc05a', 2.5 * sc, 25))
body = bg('#e6f0f4') + rect(0, 460, 800, 140, WOOD, 0, 4)
body += cup(210, 470) + cup(590, 470)
rn = random.Random(5)
body += ''.join(seedling(130 + (i % 10) * 15 + rn.randint(-3, 3), 335 + (i // 10) * 3, rn.randint(40, 62), .72) for i in range(20))
body += ''.join(seedling(x, 335, h) for x, h in [(525, 75), (590, 85), (655, 70)])
body += cup(210, 470) if False else ''
body += T(210, 530, 'crowded cup', 't') + T(590, 530, 'roomy cup', 't') + T(210, 565, '20 seeds', 's') + T(590, 565, '3 seeds', 's')
put('sci.seeds-and-life-cycles.seed-dispersal.L3', 'setup.p1.0', body + title('Same soil, same water, same light'))

# ---------- seed dispersal L4: floating model seed vs paperclip ----------
body = bg('#e9f2f6') + rect(0, 520, 800, 80, WOOD, 0, 4)
body += path('M110,230 L690,230 C680,400 620,500 520,500 L280,500 C180,500 120,400 110,230Z', '#e9f6fb', 5, 'fill-opacity=".5"')
body += path('M118,270 L682,270 C674,410 616,494 520,494 L280,494 C184,494 126,410 118,270Z', '#9fd4f0', 0, 'fill-opacity=".8"') + line(118, 270, 682, 270, '#5aa5d2', 4)
body += path('M110,230 L690,230 C680,400 620,500 520,500 L280,500 C180,500 120,400 110,230Z', 'none', 5)
body += f'<g transform="translate(250 262)">' + ell(0, 6, 60, 22, W, 4, 0, 'fill-opacity=".85"') + ell(-6, -2, 26, 10, W, 0, 0, 'fill-opacity=".9"') + paperclip(0, 6, .55, 90) + '</g>'
body += paperclip(520, 462, .75, 90)
body += T(250, 190, 'model seed floats', 's') + arrowl([(250, 200), (250, 236)], INK, 4) + T(520, 190, 'bare paperclip', 's') + T(520, 215, 'lies on the bottom', 's') + arrowl([(520, 225), (520, 410)], INK, 4)
body += T(400, 565, 'a bowl of water', 's')
put('sci.seeds-and-life-cycles.seed-dispersal.L4', 'setup.ch1.1', body + title('A floater test in a bowl of water'))

# ---------- air and water resistance L5: silk cotton ----------
def tuft(x, y, s=1, rot=0):
    g = ''.join(circ(dx, dy, r, W, 3) for dx, dy, r in [(-16, 4, 14), (0, -8, 17), (16, 4, 14), (0, 10, 13)]) + ''.join(circ(dx, dy, r, W, 0) for dx, dy, r in [(-16, 4, 11), (0, -8, 14), (16, 4, 11), (0, 10, 10)])
    g += ell(0, 4, 5, 4, '#3a2616', 0)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{g}</g>'
body = bg('#dff0f8') + rect(0, 520, 800, 80, '#9ad07a', 0, 4)
body += path('M-10,100 C150,90 260,70 480,60 C600,55 700,70 810,60', 'none', 20, 'style="stroke:#6e4a2a"') + path('M-10,100 C150,90 260,70 480,60 C600,55 700,70 810,60', 'none', 11, 'style="stroke:#8a6238"')
for px, py in [(190, 90), (400, 72), (610, 62)]:
    body += line(px, py, px, py + 24, '#6e4a2a', 5)
    body += path(f'M{px},{py + 20} C{px + 34},{py + 60} {px + 34},{py + 140} {px},{py + 190} C{px - 34},{py + 140} {px - 34},{py + 60} {px},{py + 20}Z', '#7a4e2a', 5)
    body += poly([(px, py + 90), (px + 13, py + 175), (px - 13, py + 175)], W, 0) + path(f'M{px},{py + 92} L{px + 11},{py + 176} M{px},{py + 92} L{px - 11},{py + 176}', 'none', 3)
    body += ''.join(circ(px + dx, py + 150 + dy, r, W, 3) for dx, dy, r in [(-20, 10, 15), (18, 5, 16), (-4, 32, 15), (22, 36, 12), (-22, 38, 11)])
for x, y, s, r in [(285, 300, .9, 15), (470, 350, 1.0, -10), (640, 280, .8, 25), (130, 400, 1.0, 10), (360, 460, .9, -20), (560, 430, 1.1, 5)]: body += tuft(x, y, s, r)
body += T(400, 570, 'tufts of white silk cotton drift down from the open pods', 's')
put('sci.forces.air-water-resistance.L5', 'spot.3', body + title('Silk cotton floating down'))

# ---------- flight L4: shuttlecock flipping ----------
def shuttle(x, y, rot, s=1):
    g = ''.join(line(-8 + k * 8, 0, -20 + k * 10, 62, '#8c93a6', 2.2) for k in range(5))
    g = poly([(-10, 2), (10, 2), (24, 66), (-24, 66)], '#fffdf5', 4) + ''.join(line(-5 + k * 5, 6, -14 + k * 7, 62, '#c9c2b0', 2) for k in range(3)) + path('M-24,66 L24,66', 'none', 4)
    g += path('M-12,2 A12,12 0 0 1 12,2Z', '#d9a066', 4)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{g}</g>'
body = bg('#dff0f8') + rect(0, 520, 800, 80, '#9ad07a', 0, 4)
arc = [(60 + t * 680, 420 - 300 * math.sin(math.pi * t)) for t in [i / 30 for i in range(31)]]
body += thickline(arc, '#8c93a6', 3, '2 12')
for t, rot in [(.08, 200), (.26, 220), (.44, 270), (.62, 320), (.80, 355), (.94, 0)]:
    x, y = 60 + t * 680, 420 - 300 * math.sin(math.pi * t)
    body += shuttle(x, y, rot - 180 + 0, 1.0)
body += T(400, 570, 'one shuttlecock, drawn in six frames as it flips', 's')
put('sci.forces.flight.L4', 'spot.5', body + title('A shuttlecock flips in mid-air'))

# ---------- water habitats L3: glass of water with tiny bubbles ----------
body = bg('#e9efe9') + rect(0, 470, 800, 130, WOOD, 0, 4) + ell(400, 470, 180, 22, '#a9834e', 0, 0, 'fill-opacity=".6"')
top, bot = 270, 200
body += poly([(400 - top / 2, 130), (400 + top / 2, 130), (400 + bot / 2, 470), (400 - bot / 2, 470)], '#eef9fc', 5, 'fill-opacity=".8"')
body += poly([(400 - 128, 200), (400 + 128, 200), (400 + bot / 2 - 4, 466), (400 - bot / 2 + 4, 466)], '#a9dcf2', 0, 'fill-opacity=".75"') + line(272, 200, 528, 200, '#5aa5d2', 4)
rn = random.Random(8)
for _ in range(34):
    y = rn.randint(215, 450); half_w = 135 - (y - 200) * (35 / 270) - 6
    side = rn.choice([-1, 1]); x = 400 + side * (half_w - rn.randint(0, 10)); r = rn.choice([4, 5, 6, 8, 10])
    body += circ(x, y, r, '#f2f8fb', 2.5) + circ(x - r * .3, y - r * .3, r * .25, W, 0)
body += poly([(400 - top / 2, 130), (400 + top / 2, 130), (400 + bot / 2, 470), (400 - bot / 2, 470)], 'none', 5)
body += T(400, 530, 'a glass of water on the table', 's') + T(400, 565, 'tiny silver bubbles cling to the inside of the glass', 's')
put('sci.habitats.water-habitats.L3', 'spot.0', body + title('Bubbles on the inside of a glass'))

# ---------- speed L5: start line moved nearer the middle ----------
body = bg('#fff6e0') + rect(60, 220, 640, 190, '#e9dcc0', 0, 5)
for k in range(1, 9): body += line(60 + k * 71.1, 220, 60 + k * 71.1, 410, '#d3c4a0', 2)
body += line(400, 200, 400, 430, '#f2a516', 10) + T(400, 190, 'middle', 's')
body += line(70, 235, 70, 395, INK, 7) + T(70, 445, 'start line of', 's') + T(70, 473, 'the faster walker', 's') if False else ''
body += line(700, 225, 700, 405, INK, 8) + T(690, 445, 'start line of the', 's') + T(690, 473, 'faster walker', 's')
body += line(70, 225, 70, 405, INK, 5, '10 10') + line(230, 225, 230, 405, INK, 8) + arrowl([(100, 315), (212, 315)], RED, 7)
body += T(150, 445, 'old start line', 's') + T(260, 473, 'new start line of the', 's') + T(260, 501, 'slower walker', 's') if False else ''
body += T(70, 445, 'old line', 's') + T(230, 445, 'new start line', 's') + T(230, 473, 'of the slower walker', 's')
body += T(400, 560, 'the arrow shows the slower walker\'s line moving nearer the middle', 's')
put('sci.motion.speed.L5', 'setup.ch1.1', body + title('Give the slower walker a head start'))

# ---------- invisible light L4: coloured signal plan ----------
body = bg('#fff6e0')
rooms = [(80, 90, 330, 230, 'Living room', '#8fd37a'), (410, 90, 310, 230, 'Bedroom', '#b6e08a'), (80, 320, 210, 200, 'Kitchen', '#b6e08a'), (290, 320, 200, 200, 'Passage', '#f0a06a'), (490, 320, 230, 200, 'Bathroom', '#e8593b')]
for x, y, w, h, nm, c in rooms: body += rect(x, y, w, h, c, 0, 8) + T(x + w / 2, y + 36, nm, 's')
body += rect(80, 90, 640, 430, 'none', 0, 12)
for x, y in [(130, 70), (330, 70), (560, 70), (80, 190), (720, 190)]:
    body += rect(x - 35 if y == 70 else x - 6, y - 6 if y == 70 else 160, 70 if y == 70 else 12, 12 if y == 70 else 60, '#4aa3df', 0, 3) if False else ''
for x0, w0 in [(150, 80), (330, 80), (540, 90)]: body += rect(x0, 84, w0, 12, '#4aa3df', 0, 3)
body += rect(74, 170, 12, 80, '#4aa3df', 0, 3)
for x, y in [(160, 200), (360, 160), (560, 180), (640, 270), (130, 420), (390, 430), (570, 475), (650, 400)]: body += line(x - 10, y - 10, x + 10, y + 10, INK, 5) + line(x - 10, y + 10, x + 10, y - 10, INK, 5)
body += rect(90, 540, 22, 22, '#8fd37a', 3, 3) + T(120, 559, 'strong', 's', 'start') + rect(220, 540, 22, 22, '#e8593b', 3, 3) + T(250, 559, 'weak', 's', 'start') + rect(340, 540, 22, 22, '#4aa3df', 0, 3) + T(370, 559, 'window', 's', 'start') + T(560, 559, '+ = a spot', 's', 'start') if False else ''
body += rect(100, 545, 20, 20, '#8fd37a', 0, 3) + T(128, 563, 'strong signal', 's', 'start') + rect(300, 545, 20, 20, '#e8593b', 0, 3) + T(328, 563, 'weak signal', 's', 'start') + rect(490, 545, 30, 12, '#4aa3df', 0, 3) + T(528, 563, 'window', 's', 'start')
put('sci.light.invisible-light.L4', 'setup.a4.2', body + title('A signal map: an example plan'))

# ---------- city nature L2: rock bee hive under a ledge ----------
body = bg('#dff0f8') + rect(120, 60, 560, 520, '#d9cdb4', 0, 5)
for r in range(0, 5):
    for c in range(0, 3): body += rect(160 + c * 180, 400 + 0 - r * 0 if False else 80 + r * 0, 0, 0, 'none', 0, 0)
for c in range(3): body += rect(160 + c * 180, 90, 100, 100, '#8fb4cf', 4, 4) + line(210 + c * 180, 90, 210 + c * 180, 190, INK, 3)
body += rect(90, 260, 620, 34, '#b3a98f', 0, 5)
body += path('M290,294 A110,200 0 0 0 510,294Z', '#3a2f28', 5)
rn = random.Random(14)
for _ in range(120):
    a = rn.random() * math.pi; r = rn.random() ** .6
    x = 400 + math.cos(a) * 100 * r * 1.0; y = 294 + math.sin(a) * 185 * r
    body += ell(x, y, 8, 4.5, '#b98a3e', 0, rn.randint(0, 180))
body += ''.join(line(x - 1, y, x - 1, y, INK, 0) for x, y in [])
for x, y in [(240, 330), (570, 340), (215, 380), (610, 395)]: body += ell(x, y, 10, 6, '#b98a3e', 2.5, 20) + ell(x - 5, y - 8, 8, 4, W, 2, -30, 'fill-opacity=".7"') + ell(x + 5, y - 8, 8, 4, W, 2, 30, 'fill-opacity=".7"')
body += T(400, 520, 'a large dark half-moon of rock bees', 's') + T(400, 552, 'hanging under the ledge of a tall building', 's')
put('sci.habitats.city-nature.L2', 'spot.2', body + title('A rock bees\' hive under a ledge'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

"""Code-drawn diagrams for Science units: compost and disposal L5, rivers L5, saving water L5, water cycle L5.
python3 app/build/drawings_py/l45_h129.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, INK

WASTE, RIVERS, SAVING, CYCLE = 'sci.waste.compost-and-disposal.L5', 'sci.water.rivers.L5', 'sci.water.saving-water.L5', 'sci.water.water-cycle.L5'
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, BROWN, DBLUE = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#a9794a', '#2f7fb8'
out = {}
def put(uid, key, body):
    ttl = re.search(r'<text class="t" x="400" y="50".*?</text>', body)
    out[f'{uid}__{key}'] = wrap(body.replace(ttl.group(0), '') + ttl.group(0) if ttl else body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def head(x1, y1, x2, y2, r=7):
    a = math.atan2(y2 - y1, x2 - x1)
    return poly([(x2, y2), (x2 - r * 2 * math.cos(a - .5), y2 - r * 2 * math.sin(a - .5)), (x2 - r * 2 * math.cos(a + .5), y2 - r * 2 * math.sin(a + .5))], INK).replace('class="o"', 'class="o" style="stroke-width:2"')
def arrow(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 4) + head(x1, y1, x2, y2, 9)
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def cloud(x, y, s=1, f='#fff'): return g(el(0, 0, 70, 32, f) + el(-40, 10, 40, 24, f) + el(40, 12, 44, 24, f) + el(-10, -22, 38, 28, f), x, y, s)
def sun(x, y, r=36): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def sky(h=330, f=SKY): return f'<rect x="0" y="0" width="800" height="{h}" fill="{f}"/>'
def waves(x0, x1, y, col=BLUE, n=None):
    n = n or int((x1 - x0) / 50)
    return ''.join(f'<path d="M{x0+i*(x1-x0)/n:.0f},{y} q{(x1-x0)/n/4:.0f},-12 {(x1-x0)/n/2:.0f},0 t{(x1-x0)/n/2:.0f},0" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>' for i in range(n))
def tumbler(x, y, w=90, h=130, lv=.6, col='#7cc4ee'):
    top = y + h * (1 - lv)
    return (f'<path d="M{x},{top} L{x+w},{top} L{x+w-10},{y+h} L{x+10},{y+h}Z" fill="{col}"/>'
            f'<path class="o n" d="M{x},{y} L{x+10},{y+h} L{x+w-10},{y+h} L{x+w},{y}"/>')
def bottle(x, y, s=1, col='#cfe9f7', cap=BLUE, lv=0, wcol='#7cc4ee'):
    b = path('M-22,-60 L22,-60 L22,-40 Q40,-30 40,0 L40,80 Q40,95 25,95 L-25,95 Q-40,95 -40,80 L-40,0 Q-40,-30 -22,-40Z', col)
    if lv: b += f'<rect x="-38" y="{95-lv}" width="76" height="{lv-3}" fill="{wcol}"/>'
    return g(b + rect(-18, -78, 36, 20, cap, 4), x, y, s)
def bucket(x, y, s=1, col='#8f8f98'):
    return g(path('M-50,-40 L50,-40 L38,50 L-38,50Z', col) + f'<path class="o n" d="M-50,-40 Q0,-90 50,-40"/>', x, y, s)
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def hill(pts, f=GREEN): return f'<path class="o" d="M{pts}Z" fill="{f}"/>'
def tree(x, y, s=1, f='#4f9a3e'): return g(rect(-6, 0, 12, 40, BROWN, 2) + circ(0, -14, 30, f) + circ(-20, 6, 22, f) + circ(20, 6, 22, f), x, y, s)
def house(x, y, s=1, f='#f4b6a0'): return g(rect(-40, -10, 80, 60, f, 3) + poly([(-50, -10), (0, -50), (50, -10)], '#b5483a') + rect(-9, 18, 18, 32, BROWN, 2), x, y, s)
def mol(x, y, s=1): return g(thin(0, 0, -34, 28, INK, 6) + thin(0, 0, 34, 28, INK, 6) + circ(0, 0, 24, RED) + circ(-38, 32, 15, '#dfe9f2') + circ(38, 32, 15, '#dfe9f2'), x, y, s)
def arc_arrow(d): return f'<path class="o n" d="{d}" marker-end="url(#a)"/>'
def mound(cx, y, w, h, f='#9a7b55'): return path(f'M{cx-w},{y} Q{cx-w*.4},{y-h*1.3} {cx},{y-h} Q{cx+w*.4},{y-h*1.3} {cx+w},{y}Z', f)

# ---------------- waste ----------------
def peel(x, y, c='#f28c28'): return el(x, y, 34, 18, c, -15) + f'<path d="M{x-20},{y} q20,-12 40,-2" fill="none" stroke="#c46a10" stroke-width="3"/>'
def table(y=420): return rect(60, y, 680, 26, '#c9a06a', 6) + rect(110, y + 26, 22, 120, '#a9794a', 2) + rect(668, y + 26, 22, 120, '#a9794a', 2)
def glass_bottle(x, y, s=1): return g(path('M-14,-60 L14,-60 L14,-30 Q30,-20 30,0 L30,60 L-30,60 L-30,0 Q-14,-20 -14,-30Z', '#9fd9c2'), x, y, s)
def tin(x, y, s=1): return g(rect(-30, -34, 60, 68, '#c9ced8', 4) + thin(-30, -14, 30, -14) + thin(-30, 14, 30, 14), x, y, s)
def foil(x, y, s=1): return g(path('M-30,0 L-14,-26 L10,-30 L30,-8 L24,22 L-4,30 L-26,20Z', '#e6e9ef') + thin(-14, -26, 0, 0, GREY, 2) + thin(10, -30, 0, 0, GREY, 2) + thin(0, 0, -4, 30, GREY, 2), x, y, s)
def tile(x, y, s=1): return g(poly([(-40, 12), (-30, -22), (8, -30), (40, -6), (22, 24)], '#e8a98b') + thin(-30, -22, 0, 4, INK, 3), x, y, s)
def leaf_dry(x, y): return el(x, y, 34, 16, '#b9772e', -20) + thin(x - 28, y + 9, x + 28, y - 9, '#7a4a18', 2)
def paper(x, y): return poly([(x - 36, y - 20), (x + 30, y - 28), (x + 38, y + 20), (x - 30, y + 26)], '#f3f0e6') + thin(x - 22, y - 8, x + 22, y - 12, GREY, 2) + thin(x - 20, y + 6, x + 24, y + 2, GREY, 2)
def rag(x, y): return path(f'M{x-34},{y+16} Q{x-30},{y-24} {x},{y-18} Q{x+34},{y-24} {x+34},{y+16} Q{x},{y+26} {x-34},{y+16}Z', '#e8b7d0')

put(WASTE, 'term.2', title('Waste that rots') + table() + peel(250, 380) + peel(290, 360, YEL) + el(330, 385, 24, 18, '#e8d9a8') + leaf_dry(430, 385) + paper(530, 385) + rag(630, 392) + T(400, 560, 'peels, leaf, paper, cotton', 's') + T(400, 100, 'once part of living things', 's'))
put(WASTE, 'term.3', title('Waste that does not rot') + table() + glass_bottle(230, 360, 1.1) + tin(340, 390) + foil(450, 395, 1.1) + tile(570, 395) + T(400, 560, 'glass, steel, foil, tile', 's') + T(400, 100, 'from rock, sand and metal', 's'))
put(WASTE, 'expl.0', title('Two groups of waste') + thin(400, 100, 400, 540, INK, 4) + rect(60, 460, 330, 24, '#c9a06a', 6) + rect(410, 460, 330, 24, '#c9a06a', 6)
    + peel(120, 440) + paper(215, 440) + rag(300, 440) + leaf_dry(330, 395) + glass_bottle(500, 410, .9) + tin(560, 435, .9) + foil(650, 445) + bottle(400, 400, .8, '#d6ecf6', BLUE)
    + T(225, 120, 'rots', 't') + T(575, 120, 'does not rot', 't') + T(225, 520, 'once part of living things', 's') + T(575, 520, 'rock, sand, metal', 's') + T(400, 580, 'plastic: in between', 's'))
put(WASTE, 'term.7', title('Three bins in a kitchen corner') + rect(0, 470, 800, 130, '#e8d4a8', 0) + thin(0, 470, 800, 470, INK, 4)
    + path('M130,260 L330,260 L310,470 L150,470Z', '#4caf50') + rect(120, 240, 220, 30, '#3a8c3d', 6) + T(230, 380, 'green', 't')
    + g(path('M-70,0 Q-80,-100 -40,-150 L40,-150 Q80,-100 70,0Z', '#4aa3df') + thin(-40, -150, 0, -175, INK, 4) + thin(40, -150, 0, -175, INK, 4), 480, 470) + T(480, 400, 'blue', 't')
    + rect(580, 380, 150, 90, '#e8593b', 6) + rect(572, 360, 166, 26, '#c9402a', 6) + T(655, 440, 'red', 't') + T(400, 560, 'one for each kind of waste', 's'))
put(WASTE, 'term.9', title('Gas from the packed bottom') + rect(0, 440, 800, 160, '#8a6a46', 0) + mound(400, 440, 300, 190, '#b09468') + path('M130,440 Q400,330 670,440 L640,520 L160,520Z', '#4a3a2a') + path('M170,440 Q400,360 630,440 L610,480 L190,480Z', '#6b523a')
    + ''.join(circ(x, y, r, '#d9f0ff') for x, y, r in [(300, 495, 9), (380, 480, 12), (460, 500, 8), (350, 440, 8), (420, 410, 10), (480, 380, 7), (380, 360, 7)])
    + ''.join(arrow(x, 330, x, 262) for x in (330, 400, 470)) + T(400, 222, 'gas rising', 's') + T(400, 560, 'dark, packed, little air', 's'))
put(WASTE, 'term.13', title('A dark trickle from the heap') + rect(0, 380, 800, 220, '#a9794a', 0) + mound(260, 380, 220, 150, '#b09468') + path('M110,380 Q260,330 400,380Z', '#6b523a')
    + '<path d="M385,382 q30,40 50,70 q25,35 45,50" fill="none" stroke="#1f2440" stroke-width="16" stroke-linecap="round"/><path d="M385,382 q30,40 50,70 q25,35 45,50" fill="none" stroke="#3b2f2f" stroke-width="9" stroke-linecap="round"/>'
    + T(520, 330, 'dark liquid', 's') + arrow(520, 340, 450, 440) + T(400, 580, 'it can soak into soil and water', 's'))
put(WASTE, 'term.19', title('Which plastic floats?') + rect(160, 190, 480, 280, '#e8f4fa', 40) + rect(166, 250, 468, 214, '#7cc4ee', 36) + thin(166, 250, 634, 250, INK, 3) + rect(250, 420, 110, 22, '#d9eef7', 4) + rect(450, 232, 110, 22, '#3a7fd8', 4)
    + T(305, 400, 'sinks', 's') + T(505, 215, 'floats', 's') + T(400, 540, 'clear piece sinks, blue piece floats', 's'))
put(WASTE, 'expl.3', title('Burning mixed waste') + ground(470, '#b9a07a') + mound(300, 470, 150, 110, '#8a6a46') + ''.join(poly([(x - 18, 400 + k), (x, 330 + k), (x + 18, 400 + k)], c) for x, k, c in ((250, 10, ORG), (300, -10, RED), (350, 10, YEL))) + ''.join(el(x, y, r, r * .7, '#b8b8c0') for x, y, r in ((330, 270, 40), (380, 200, 50), (440, 130, 55)))
    + ''.join(arrow(x, 330, x, 230) for x in (520, 580)) + T(550, 200, 'unseen gases', 's')
    + mound(640, 470, 70, 40, '#9a9aa2') + T(640, 520, 'ash', 's') + T(400, 580, 'smoke and gases go up, ash stays', 's'))

def pyramid(labels, cols, y0=110, h=84):
    b = ''
    for i, (lb, c) in enumerate(zip(labels, cols)):
        w0, w1 = 620 - i * 124, 620 - (i + 1) * 124
        b += poly([(400 - w0 / 2, y0 + i * h), (400 + w0 / 2, y0 + i * h), (400 + w1 / 2, y0 + (i + 1) * h), (400 - w1 / 2, y0 + (i + 1) * h)], c)
        b += T(400, y0 + i * h + h / 2 + 8, lb, 's')
    return b
LAD = ['reduce', 'reuse', 'recycle', 'recover', 'dispose']
LADC = ['#7ab648', '#a8d060', YEL, ORG, '#c9a06a']
put(WASTE, 'term.24', title('Best choice at the top') + pyramid(LAD, LADC) + T(400, 580, 'the less we throw away, the better', 's'))
put(WASTE, 'expl.9', title('The waste ladder') + pyramid(['refuse, reduce', 'reuse', 'recycle', 'recover', 'dispose'], LADC) + T(400, 580, 'start at the top, last choice at the bottom', 's'))

def thing_icon(n):
    return {1: bottle(0, 10, .7, '#d6ecf6', BLUE),
            2: rect(-24, -20, 48, 80, '#f4a6b8', 10) + rect(-9, -42, 18, 24, RED, 3),
            3: rect(-14, -40, 28, 100, '#cfd3da', 4) + rect(-20, -40, 40, 12, GREY, 3),
            4: path('M-30,-30 L30,-30 L26,56 L-26,56Z', '#fff') + thin(-30, -30, 30, -30),
            5: path('M-40,0 L40,0 L30,50 L-30,50Z', '#fffdf5') + path('M-40,0 L40,0 L40,-14 L-40,-14Z', '#e8d4a8'),
            6: path('M-28,-20 L28,-20 L20,56 L-20,56Z', '#fff') + thin(-32, -20, 32, -20, INK, 5),
            7: circ(0, 0, 22, YEL) + rect(-28, 20, 56, 36, ORG, 6)}[n]
def tri(n, x, y, k):
    pts = [(0, -50), (44, 30), (-44, 30)]
    b = ''
    for a, c in zip(pts, pts[1:] + pts[:1]):
        p1, p2 = (a[0] + (c[0] - a[0]) * .12, a[1] + (c[1] - a[1]) * .12), (a[0] + (c[0] - a[0]) * .85, a[1] + (c[1] - a[1]) * .85)
        b += thin(p1[0], p1[1], p2[0], p2[1], INK, 5) + head(p1[0], p1[1], p2[0], p2[1])
    return g(b + T(0, 14, str(n), 't'), x, y, k)
def resin(n, x, thing):
    return (g(thing_icon(n), x, 220, 1) + T(x, 330, thing, 's')
            + tri(n, x, 430, 1.05))
put(WASTE, 'expl.4', title('Seven plastics, seven numbers') + ''.join(resin(n, 70 + (n - 1) * 110, t) for n, t in enumerate(('bottle', 'shampoo', 'pipe', 'milk', 'box', 'cup', 'toy'), 1)) + T(400, 560, 'the number tells which plastic it is', 's'))
put(WASTE, 'term.18', title('Plastic number 1') + circ(400, 310, 190, '#d6ecf6') + circ(400, 310, 150, '#bfe3f5') + tri(1, 400, 330, 2.6) + T(400, 540, 'base of a drink bottle', 's'))
put(WASTE, 'expl.5', title('Three loops') + T(135, 110, 'glass', 't') + T(400, 110, 'paper', 't') + T(665, 110, 'plastic', 't')
    + '<path class="o n" d="M135,215 A85,85 0 1 1 90,232" marker-end="url(#a)"/>' + glass_bottle(135, 300, .8) + T(135, 440, 'same bottle again', 's') + T(135, 470, 'and again', 's')
    + '<path class="o n" d="M400,208 A92,92 0 1 1 312,300 A64,64 0 1 1 400,364 A38,38 0 1 1 438,300" marker-end="url(#a)"/>' + paper(400, 300) + T(400, 440, 'fibres wear shorter', 's') + T(400, 470, 'loop gets smaller', 's')
    + bottle(590, 300, .7, '#d6ecf6', BLUE) + arrow(630, 300, 690, 300) + path('M700,240 q30,-10 60,0 L770,340 L690,340Z', '#4aa3df') + arrow(730, 350, 730, 395) + path('M705,400 L755,400 L748,450 L712,450Z', '#8f8f98') + T(665, 490, 'bottle to jacket,', 's') + T(665, 520, 'then the bin', 's'))
put(WASTE, 'term.21', title('Handle with care') + rect(180, 260, 440, 240, '#d9b98a', 8) + poly([(160, 260), (640, 260), (610, 200), (190, 200)], '#c9a06a')
    + circ(400, 230, 0, 'none') + poly([(400, 130), (450, 215), (350, 215)], YEL) + T(400, 205, '!', 't')
    + rect(215, 320, 50, 90, '#4a4a55', 4) + rect(225, 306, 30, 16, GREY, 2) + rect(285, 350, 90, 36, '#fff', 4) + ''.join(circ(305 + k * 28, 368, 9, '#e8593b') for k in range(3))
    + rect(405, 330, 130, 20, '#f3f0e6', 10) + rect(545, 316, 40, 80, '#cfd3da', 8) + rect(552, 300, 26, 18, RED, 3) + T(400, 560, 'battery, tablets, tube light, spray can', 's'))
put(WASTE, 'term.6', title('Fungus feeds on peel') + circ(400, 300, 190, '#f28c28') + circ(400, 300, 150, '#fbb04e') + ''.join(thin(300 + k * 20, 300 + (k % 3) * 40 - 40, 330 + k * 25, 250 + (k * 37) % 140, '#fff', 4) for k in range(8))
    + ''.join(f'<path d="M{x},{y} q30,-30 60,0 t60,-10" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for x, y in ((290, 330), (320, 280), (360, 360), (400, 240), (430, 310))) + T(400, 540, 'white threads spread over the peel', 's'))

# ---------------- rivers ----------------
def river_path(d, w=14): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#5fb4ee" stroke-width="{w}" stroke-linecap="round"/>'
def book(x, y, w, h, f): return rect(x, y, w, h, f, 3)
put(RIVERS, 'term.3', title('Water runs downhill') + g(rect(-170, -14, 340, 28, '#c9ced8', 4) + rect(-170, -14, 340, 8, '#7cc4ee', 2), 400, 300, 1, 12) + book(520, 360, 130, 28, '#e8593b') + book(530, 388, 120, 28, '#4aa3df') + book(515, 416, 135, 28, '#7ab648') + book(525, 332, 120, 28, YEL)
    + arrow(290, 250, 220, 300) + T(150, 340, 'downhill', 's') + T(400, 520, 'tray tilted on a stack of books', 's') + rect(560, 445, 0, 0, 'none'))
put(RIVERS, 'term.4', title('A ball falls down') + ground(480) + circ(400, 220, 40, RED) + arrow(400, 280, 400, 460) + T(400, 520, 'pulled to the ground', 's') + T(560, 220, 'gravity', 's'))
put(RIVERS, 'term.22', title('Muddy water settles') + path('M300,110 L500,110 L480,490 L320,490Z', '#fff', 'opacity=".3"') + path('M304,170 L496,170 L480,490 L320,490Z', '#a97c50') + path('M320,430 L480,430 L478,486 L322,486Z', '#7a5230') + path('M300,110 L500,110 L480,490 L320,490Z', 'none') + T(400, 560, 'silt settles at the bottom', 's') + arrow(560, 290, 500, 300) + T(620, 270, 'muddy water', 's') + arrow(580, 460, 490, 462) + T(650, 440, 'silt', 's'))
put(RIVERS, 'term.24', title('Slowing water drops sand') + rect(40, 180, 720, 180, '#7cc4ee', 8) + ''.join(arrow(60 + k * 8, 270 - k * 0, 220 - k * 0, 270) for k in range(0)) + arrow(70, 250, 330, 250) + arrow(450, 250, 580, 250) + ''.join(dot(x, y, 5, '#a9794a') for x, y in ((120, 210), (200, 300), (260, 215), (340, 330), (400, 300), (420, 340), (500, 335), (540, 330))) + path('M380,360 Q520,300 700,360Z', '#e8d4a8') + T(150, 160, 'fast, carries grains', 's') + T(620, 160, 'slow, drops grains', 's') + T(540, 400, 'sandbank', 's'))
put(RIVERS, 'term.35', title('A channel between two banks') + ground(0, '#d9ecb8') + poly([(0, 280), (800, 280), (800, 340), (0, 340)], '#a9794a') + rect(0, 340, 800, 110, '#5fb4ee', 0) + poly([(0, 450), (800, 450), (800, 520), (0, 520)], '#a9794a') + ''.join(arrow(100 + k * 200, 395, 220 + k * 200, 395) for k in range(3)) + T(400, 250, 'bank', 's') + T(400, 560, 'bank', 's') + T(400, 400, '', 's'))
put(RIVERS, 'term.39', title('The river overflows') + sky(300, '#d9ecf5') + ground(300, '#d9ecb8') + rect(0, 360, 800, 200, '#8cc4ec', 0) + waves(0, 800, 385, DBLUE, 16) + house(180, 330, 1.1) + house(520, 330, 1.1) + tree(350, 285, .8) + tree(670, 285, .8) + T(400, 480, 'water over fields and banks', 's') + rect(0, 560, 800, 40, '#a9794a', 0))
put(RIVERS, 'term.42', title('A dam holds a lake') + sky(280, '#d9ecf5') + path('M0,280 L0,130 L180,170 L260,280Z', '#8a8a92') + path('M260,130 L360,130 L400,520 L240,520Z', '#c9ced8') + path('M0,520 L800,520 L800,600 L0,600Z', '#a9794a') + path('M0,280 L260,280 L280,520 L0,520Z', '#5fb4ee') + waves(10, 250, 300, DBLUE, 5) + path('M360,520 q200,-30 440,0 L800,560 L360,560Z', '#5fb4ee') + T(130, 400, 'lake', 't') + T(330, 100, 'dam wall', 's') + T(580, 480, 'river below', 's'))
put(RIVERS, 'term.44', title('Water turns a wheel') + rect(60, 220, 680, 160, '#b9c0cc', 70) + rect(70, 235, 660, 130, '#7cc4ee', 60) + g(''.join(poly([(0, 0), (60 * math.cos(a), 60 * math.sin(a)), (40 * math.cos(a + .6), 40 * math.sin(a + .6))], '#8f8f98') for a in [k * math.pi / 3 for k in range(6)]) + circ(0, 0, 14, INK), 400, 300) + arrow(120, 300, 300, 300) + arrow(500, 300, 680, 300) + T(400, 440, 'rushing water turns the blades', 's'))
put(RIVERS, 'term.51', title('Rolling on two floors') + rect(40, 280, 340, 30, '#e8b7a0', 4) + rect(420, 280, 340, 30, '#d9d9e0', 4) + ''.join(thin(430 + k * 80, 280, 430 + k * 80, 310, GREY, 3) for k in range(4)) + circ(120, 252, 28, RED) + circ(500, 252, 28, RED) + arrow(160, 252, 300, 252) + arrow(540, 252, 750, 252) + T(210, 350, 'rug: stops soon', 's') + T(590, 350, 'tiles: rolls far', 's') + T(400, 460, 'less rubbing, less slowing', 's'))
put(RIVERS, 'term.53', title('Weigh the rice') + rect(180, 440, 440, 60, '#c9ced8', 10) + rect(230, 300, 340, 140, '#e8e8ee', 8) + path('M330,300 L470,300 L490,200 Q400,160 310,200Z', '#f3f0e6') + path('M360,380 a40,40 0 0 1 80,0', 'none') + T(400, 400, 'kg', 't') + T(400, 560, 'a bag of rice on a kitchen scale', 's'))
put(RIVERS, 'term.54', title('Water finds the notch') + ground(400, '#a9794a') + path('M120,400 L120,300 L360,300 L360,330 L440,330 L440,300 L680,300 L680,400Z', '#e8d4a8') + path('M40,300 L120,300 L120,400 L40,400Z', '#5fb4ee') + rect(40, 250, 80, 60, '#5fb4ee', 0) + path('M360,330 L440,330 L430,400 L370,400Z', '#5fb4ee') + arrow(300, 280, 400, 300) + T(400, 250, 'notch', 's') + T(400, 480, 'water flows where the wall is lowest', 's'))
put(RIVERS, 'term.55', title('Three walls across a stream') + ground(0, '#d9ecb8') + river_path('M0,300 L800,300', 80) + ''.join(rect(150 + k * 220, 240, 24, 120, '#a9a9b2', 3) for k in range(3)) + ''.join(arrow(60 + k * 220, 300, 130 + k * 220, 300) for k in range(3)) + T(400, 540, 'each wall slows the stream', 's'))
put(RIVERS, 'expl.0', title('From source to mouth') + sky(600, '#d9ecf5') + path('M0,600 L0,170 L120,110 L300,260 L520,400 L660,470 L800,490 L800,600Z', '#8fc86a') + rect(560, 470, 240, 130, '#5fb4ee', 0) + '<path d="M140,130 L300,260 L520,400 L660,470" fill="none" stroke="#1f2440" stroke-width="12" stroke-linecap="round"/><path d="M140,130 L300,260 L520,400 L660,470" fill="none" stroke="#5fb4ee" stroke-width="7" stroke-linecap="round"/>'
    + T(150, 100, 'source', 's') + T(690, 540, 'mouth', 's') + arrow(330, 200, 400, 262) + T(420, 235, 'gravity', 's') + T(720, 440, 'sea', 's'))
# ---------------- saving water ----------------
def tap(x, y, s=1): return g(rect(-60, -30, 120, 28, '#c9ced8', 8) + rect(24, -2, 30, 36, '#c9ced8', 4) + rect(-8, -52, 16, 24, RED, 3), x, y, s)
def spoon(x, y, s=1): return g(thin(0, 0, 90, 0, '#8f8f98', 10) + el(-14, 0, 30, 20, '#c9ced8'), x, y, s)
put(SAVING, 'term.2', title('A drop into a tumbler') + tap(400, 120, 1.3) + drop(430, 260, 1.1) + tumbler(340, 340, 120, 170, .12) + T(400, 560, 'drip, drip', 's'))
put(SAVING, 'term.4', title('One litre and a bucket') + bottle(250, 300, 2) + T(250, 540, '1 litre', 't') + bucket(560, 330, 2.4) + T(560, 540, 'bucket', 't'))
put(SAVING, 'term.5', title('A tablespoon and a tumbler') + spoon(190, 330, 1.8) + tumbler(470, 220, 160, 240, .7) + T(260, 420, 'tablespoon', 's') + T(550, 520, 'tumbler', 's'))
put(SAVING, 'term.7', title('A water meter') + rect(0, 300, 800, 70, '#c9ced8', 0) + circ(400, 335, 130, '#e8eef2') + circ(400, 335, 100, '#fff') + ''.join(thin(400 + 80 * math.sin(a), 335 - 80 * math.cos(a), 400 + 94 * math.sin(a), 335 - 94 * math.cos(a), INK, 4) for a in [k * math.pi / 6 for k in range(12)])
    + thin(400, 335, 460, 290, RED, 8) + circ(400, 335, 10, INK) + T(400, 520, 'the dial turns as water flows', 's') + arrow(160, 335, 260, 335))
put(SAVING, 'term.18', title('A rain gauge') + path('M300,130 L500,130 L460,520 L340,520Z', '#fff', 'opacity=".6"') + path('M348,380 L452,380 L460,520 L340,520Z', '#7cc4ee') + ''.join(thin(344 + (k % 2) * 0, 130 + k * 55, 372, 130 + k * 55, INK, 3) for k in range(1, 7)) + path('M300,130 L500,130 L460,520 L340,520Z', 'none') + ''.join(drop(x, y, .6) for x, y in ((250, 60), (400, 70), (550, 60))) + T(660, 388, 'water level', 's') + arrow(595, 380, 475, 380))
put(SAVING, 'term.19', title('A ruler in millimetres') + rect(80, 220, 640, 120, '#f4d98a', 6) + ''.join(thin(100 + k * 12, 220, 100 + k * 12, 236 if k % 5 else 252, INK, 2) for k in range(0, 51)) + ''.join(T(100 + k * 60, 285, str(k * 5), 's') for k in range(0, 11)) + T(400, 400, 'each small mark is 1 millimetre', 's'))
put(SAVING, 'term.24', title('First flush goes out') + rect(380, 110, 40, 300, '#c9ced8', 4) + circ(400, 300, 22, RED) + rect(380, 410, 40, 30, '#c9ced8', 4) + path('M360,460 L440,460 L430,520 L370,520Z', '#8a6a3a') + T(540, 308, 'valve', 's') + arrow(500, 300, 430, 300) + T(580, 498, 'dirty water first', 's') + arrow(490, 490, 450, 490) + T(400, 580, 'clean water goes on to the tank', 's'))
put(SAVING, 'term.25', title('A cloth catches mud') + path('M300,300 L500,300 L480,500 L320,500Z', '#fff', 'opacity=".5"') + path('M296,300 Q400,330 504,300 L496,330 Q400,360 304,330Z', '#e8e8ee') + el(400, 322, 70, 14, '#8a6a3a') + path('M300,300 L500,300 L480,500 L320,500Z', 'none') + ''.join(drop(x, 150 + k * 30, .5, '#8a6a3a') for k, x in enumerate((390, 410, 400))) + T(640, 338, 'mud stays on cloth', 's') + arrow(520, 322, 475, 322))
put(SAVING, 'term.47', title('Salt vanishes in water') + tumbler(330, 220, 150, 240, .7) + el(405, 215, 60, 12, 'none') + spoon(560, 140, 1.2) + ''.join(dot(380 + k * 14, 180 - (k % 2) * 12, 5, '#fff') for k in range(4)) + T(400, 520, 'salt is still there, too small to see', 's'))
put(SAVING, 'term.61', title('A water molecule') + mol(400, 300, 3.4) + T(400, 520, 'one oxygen, two hydrogen', 's') + T(400, 312, 'O', 't') + T(271, 420, 'H', 't') + T(529, 420, 'H', 't'))
put(SAVING, 'term.65', title('A tap low on a tall tank') + rect(250, 100, 160, 400, '#e8eef2', 10) + rect(256, 160, 148, 334, '#7cc4ee', 6) + rect(410, 440, 50, 20, '#c9ced8', 4) + '<path d="M460,450 Q540,450 580,520" fill="none" stroke="#5fb4ee" stroke-width="10" stroke-linecap="round"/>' + ground(520) + T(330, 130, 'deep water', 's') + T(620, 420, 'strong jet', 's'))
put(SAVING, 'term.12', title('A well and the ground') + rect(0, 220, 800, 380, '#c9a06a', 0) + rect(0, 380, 800, 220, '#9a9aa2', 0) + rect(0, 460, 800, 140, '#7cc4ee', 0) + thin(0, 460, 800, 460, DBLUE, 3) + rect(300, 140, 120, 14, GREY, 3) + rect(310, 100, 100, 50, '#a9a9b2', 4) + rect(320, 220, 80, 240, '#fff', 0, 'opacity=".5"') + rect(320, 154, 12, 306, '#8f8f98', 0) + rect(388, 154, 12, 306, '#8f8f98', 0) + T(600, 300, 'wet soil', 's') + T(600, 420, 'rock', 's') + T(600, 530, 'water', 's'))
put(SAVING, 'term.17', title('A pit lets water in') + sky(240, '#d9ecf5') + rect(0, 240, 800, 360, '#c9a06a', 0) + rect(280, 240, 240, 220, '#8a6a46', 0) + ''.join(el(300 + (k % 5) * 50, 290 + (k // 5) * 60, 14, 10, '#c9c9d0') for k in range(15)) + ''.join(arrow(x, 262, x, 330) for x in (330, 400, 470)) + ''.join(drop(x, 120, .6) for x in (300, 400, 500)) + rect(0, 510, 800, 90, '#7cc4ee', 0) + T(400, 492, 'rain soaks into the soil', 's') + T(400, 560, 'groundwater', 's'))

def cup(x, y, w=80, h=90, lv=.6, col='#7cc4ee'): return tumbler(x, y, w, h, lv, col)
def cloth(x, y, w=100): return path(f'M{x},{y} Q{x+w/2},{y+20} {x+w},{y} L{x+w-8},{y+16} Q{x+w/2},{y+36} {x+8},{y+16}Z', '#f3f0e6')
def sink(): return rect(100, 470, 600, 40, '#c9ced8', 6) + rect(100, 510, 600, 80, '#e8eef2', 4)
put(SAVING, 'setup.e1.0', sink() + tap(400, 200, 1.4) + drop(445, 330, 1) + tumbler(350, 360, 100, 110, .15, '#7cc4ee') + T(400, 100, 'one slow, steady drip', 't'))
put(SAVING, 'setup.e1.2', cup(250, 260, 140, 200, .2) + spoon(480, 400, 1.6) + T(320, 520, 'a little water', 's') + T(580, 460, 'tablespoon', 's') + T(400, 100, 'count level spoonfuls', 't'))
put(SAVING, 'setup.e2.0', rect(150, 180, 500, 300, '#c9ced8', 20) + rect(180, 210, 440, 240, '#e8eef2', 12) + rect(190, 224, 420, 34, '#f4d98a', 3) + ''.join(thin(200 + k * 20, 224, 200 + k * 20, 238 if k % 5 else 248, INK, 2) for k in range(0, 21)) + arrow(400, 320, 190, 320) + arrow(400, 320, 610, 320) + T(400, 380, 'length', 's') + T(400, 100, 'inside of a tiffin box', 't') + T(400, 540, 'length x width = area', 's'))
put(SAVING, 'setup.e2.2', rect(150, 300, 500, 200, '#c9ced8', 14) + rect(165, 330, 470, 155, '#e8eef2', 8) + rect(165, 450, 470, 35, '#7cc4ee', 4) + rect(400, 170, 36, 316, '#f4d98a', 3) + ''.join(thin(400, 200 + k * 28, 420 if k % 2 else 428, 200 + k * 28, INK, 2) for k in range(10)) + T(560, 255, 'ruler', 's') + T(300, 438, '1 cm of water', 's') + T(400, 100, 'measure the depth', 't'))
put(SAVING, 'setup.e3.0', cup(120, 280, 120, 150, .6, '#a97c50') + cup(340, 280, 120, 150, .6, '#a97c50') + cup(560, 280, 120, 150, .6, '#e8593b') + T(180, 480, 'mud', 's') + T(400, 480, 'mud', 's') + T(620, 480, 'red', 's') + T(400, 120, 'three cups', 't') + T(400, 540, 'muddy, muddy, clean but red', 's'))
put(SAVING, 'setup.e3.1', cup(110, 130, 120, 140, .5, '#a97c50') + arrow(250, 180, 330, 250) + cloth(330, 300, 160) + cup(335, 330, 150, 170, 0) + rect(325, 298, 170, 12, '#8f8f98', 4) + T(410, 560, 'pour through the cloth', 's') + T(400, 90, '', 's') + T(170, 310, 'muddy', 's'))
put(SAVING, 'setup.e3.2', cloth(300, 230, 200) + cup(310, 270, 180, 230, .35, '#e8593b') + T(400, 150, 'still red', 't') + T(400, 560, 'food colour passes through', 's') + drop(400, 205, .8, '#e8593b'))
put(SAVING, 'setup.e3.3', cup(300, 150, 200, 300, .85, '#c9d9e2') + path('M308,402 L492,402 L488,448 L312,448Z', '#a97c50') + T(400, 520, 'mud has settled', 's') + T(665, 250, 'clearer top', 's') + arrow(590, 250, 510, 250) + T(640, 400, 'mud', 's') + arrow(600, 410, 500, 420))
put(SAVING, 'expl.7', title('Rain on a roof') + rect(160, 150, 330, 330, '#f4d9b0', 4) + rect(160, 150, 33, 33, '#7cc4ee', 0) + arrow(180, 510, 490, 510) + arrow(490, 510, 180, 510) + T(325, 548, '10 metres', 's') + ''.join(drop(x, 110, .45) for x in (200, 290, 380, 450)) + T(325, 330, 'roof', 't')
    + T(640, 130, '1 square metre', 's') + thin(200, 160, 560, 150, GREY, 2) + bottle(660, 370, 1.2, '#d6ecf6', BLUE, 40) + T(660, 520, '1 litre = 1 mm of rain', 's') + T(660, 550, 'on that square', 's'))
put(SAVING, 'expl.6', title('Wells reach one water layer') + rect(0, 150, 800, 450, '#c9a06a', 0) + path('M0,395 Q400,400 520,430 Q640,520 800,420 L800,600 L0,600Z', '#7cc4ee')
    + ''.join(rect(x, 110, 24, h, '#8f8f98', 2) + rect(x - 14, 100, 52, 22, '#a9a9b2', 4) for x, h in ((120, 330), (380, 360), (640, 430))) + T(130, 570, 'shallow', 's') + T(390, 570, 'deeper', 's') + T(650, 570, 'deepest', 's') + T(400, 290, 'water level dips near the deepest pump', 's'))

# ---------------- water cycle ----------------
def vapour(x, y, h=90): return f'<path d="M{x},{y} q-14,-{h/3:.0f} 0,-{h/3:.0f} t0,-{h/3:.0f}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round"/>' + head(x, y - h + 4, x, y - h - 6)
put(CYCLE, 'term.2', title('A wet towel dries') + sky(600, '#d9ecf5') + thin(120, 200, 680, 200, INK, 5) + thin(120, 200, 120, 540, INK, 6) + thin(680, 200, 680, 540, INK, 6) + path('M270,200 L530,200 L530,420 Q400,440 270,420Z', '#4aa3df') + ''.join(vapour(x, 190, 80) for x in (320, 400, 480)) + sun(660, 110, 30) + T(400, 560, 'water leaves the towel as vapour', 's'))
put(CYCLE, 'term.12', title('A twig in a bag') + path('M240,150 Q400,110 560,150 L580,500 Q400,540 220,500Z', '#e8f4fa') + thin(400, 480, 400, 300, '#6b4a2a', 8) + ''.join(el(400 + dx, y, 44, 18, GREEN, a) for dx, y, a in ((-50, 360, -20), (55, 330, 20), (-40, 280, -25), (50, 250, 25), (0, 220, 0))) + ''.join(dot(x, y, 5, '#fff') for x, y in ((270, 260), (300, 380), (500, 400), (520, 280), (460, 190), (320, 190))) + T(400, 580, 'the leaves give off water, the bag mists up', 's') + T(650, 300, 'mist', 's') + arrow(620, 300, 530, 300) + rect(200, 500, 400, 20, '#a9794a', 4))
put(CYCLE, 'term.18', title('A well reaches groundwater') + rect(0, 200, 800, 400, '#c9a06a', 0) + rect(0, 420, 800, 180, '#7cc4ee', 0) + thin(0, 420, 800, 420, DBLUE, 3) + rect(300, 200, 200, 230, '#8f8f98', 0) + rect(320, 180, 160, 250, '#fff', 0, 'opacity=".6"') + rect(310, 170, 180, 22, '#a9a9b2', 4) + rect(320, 360, 160, 70, '#7cc4ee', 0) + T(640, 380, 'dug down', 's') + T(640, 500, 'groundwater', 's') + T(400, 130, 'a hole dug to the water', 's'))
put(CYCLE, 'term.23', title('One oxygen, two hydrogen') + mol(400, 300, 3.4) + T(400, 312, 'O', 't') + T(271, 420, 'H', 't') + T(529, 420, 'H', 't') + T(400, 520, 'H2O: one oxygen, two hydrogen', 's'))
put(CYCLE, 'term.36', title('A dam holds the monsoon') + sky(300, '#d9ecf5') + path('M0,300 L0,160 L200,200 L280,300Z', '#8fc86a') + rect(0, 300, 280, 0, 'none') + path('M0,300 L340,300 L340,520 L0,520Z', '#5fb4ee') + path('M340,180 L440,180 L480,520 L300,520Z', '#c9ced8') + rect(0, 520, 800, 80, '#a9794a', 0) + path('M480,520 q150,-40 320,0 L800,560 L480,560Z', '#5fb4ee') + waves(10, 330, 330, DBLUE, 6) + T(160, 430, 'water kept', 't') + T(390, 140, 'dam', 's') + T(640, 470, 'let out slowly', 's') + ''.join(drop(x, 100, .6) for x in (80, 200)))
put(CYCLE, 'term.38', title('A comet grows a tail') + f'<rect x="0" y="0" width="800" height="600" fill="#1f2440"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+k%3}" fill="#fff6e0"/>' for k in range(40)) + circ(130, 300, 70, '#ffd84a') + ''.join(thin(130 + math.cos(a) * 80, 300 + math.sin(a) * 80, 130 + math.cos(a) * 105, 300 + math.sin(a) * 105, '#f2a516', 5) for a in [k * math.pi / 6 for k in range(12)])
    + poly([(480, 300), (780, 250), (780, 350)], '#cfe9f7').replace('class="o"', 'class="o" opacity=".55"') + circ(480, 300, 24, '#e8e8f0') + T(570, 440, 'tail points away from the Sun', 's').replace('class="s"', 'class="s" fill="#fff6e0"') + T(130, 430, 'Sun', 's'))
put(CYCLE, 'term.16', title('Forest and tarred road') + sky(330, '#d9ecf5') + ground(330, '#a9794a') + rect(430, 330, 380, 40, '#4a4a55', 0) + ''.join(tree(60 + k * 90, 290, .9) for k in range(4)) + ''.join(arrow(x, 300, x, 400) for x in (80, 170, 260)) + ''.join(drop(x, 130 + (x % 3) * 20, .5) for x in (90, 180, 270, 480, 580, 690)) + ''.join(arrow(x, 345, x + 90, 345).replace('stroke="#1f2440"', 'stroke="#4aa3df"') for x in (470, 600)) + T(190, 470, 'soaks in', 's') + T(620, 420, 'runs off', 's'))
put(CYCLE, 'expl.3', title('The sun draws water up') + sky(600, '#d9ecf5') + sun(130, 110) + ''.join(arrow(180 + k * 70, 120 + k * 20, 260 + k * 70, 170 + k * 20) for k in range(3)) + rect(0, 330, 600, 270, '#5fb4ee', 0) + waves(10, 590, 350, DBLUE, 10) + ''.join(vapour(x, 330, 100) for x in (300, 400, 480)) + path('M560,520 L800,520 L800,600 L580,600Z', '#e8d4a8') + path('M600,480 L800,480 L800,530 L620,530Z', '#c9b17a') + ''.join(poly([(x, 500), (x + 14, 488), (x + 28, 500)], '#fff') for x in (650, 700, 750)) + T(280, 460, 'sea water', 's') + T(700, 450, 'salt left in a pan', 's'))
put(CYCLE, 'expl.13', title('Heavier first, lighter later') + sky(600, '#d9ecf5') + path('M0,600 L0,520 L200,500 L400,420 L520,300 L620,250 L700,320 L800,420 L800,600Z', '#8a8a92') + cloud(160, 120, 1.3, '#cdd5de') + ''.join(drop(x, y, 1.1) for x, y in ((120, 250), (200, 290))) + ''.join(drop(x, y, .5) for x, y in ((520, 140), (590, 170))) + arrow(260, 80, 420, 80) + T(160, 340, 'heavier', 's') + T(560, 220, 'lighter', 's') + T(400, 570, 'the cloud moves inland', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

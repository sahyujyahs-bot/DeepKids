"""Code-drawn set-up and 'spot it' pictures (batch h615): single objects, simple tools, plans and tables for Science units.
Everything is schematic; numbers on a page are examples, not results.
python3 app/build/drawings_py/map_h615.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

CREAM, W = '#fff6e0', '#ffffff'
RED, ORG, YEL, GRN, BLU, PUR = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
STEEL, STEEL2, GREY, TAN, BROWN, SKY, PAPER = '#cfd6de', '#aab4c0', '#b9b4a6', '#e3d3a0', '#a0693a', '#bfe3f5', '#fffdf5'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def K(sw, extra): return f'stroke-width="{sw}"' if 'stroke="' in extra else f'stroke="{INK}" stroke-width="{sw}"'
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {K(sw, extra)} stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {K(sw, extra)} {extra}/>'
def E(x, y, rx, ry, f, sw=4, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {K(sw, extra)} {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{f}" {K(sw, extra)} stroke-linejoin="round" {extra}/>'
def PA(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" {K(sw, extra)} stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def L(ps, col=INK, w=4, dash=None): return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def TX(x, y, s, size=21, fill=INK, a='middle', wt=600, halo=True):
    h = f' paint-order="stroke" stroke="{CREAM}" stroke-width="6" stroke-linejoin="round"' if halo else ''
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{wt} {size}px sans-serif" fill="{fill}"{h}>{s}</text>'
def lab(x, y, s, a='middle'): return TX(x, y, s, 21, INK, a)
def ttl(s): return TX(400, 44, s, 26, INK, 'middle', 700)
def arr(ps, col=INK, w=4, dash=None):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); Ln = 12 + w * 1.5
    head = [(x1, y1), (x1 - Ln * math.cos(a - .45), y1 - Ln * math.sin(a - .45)), (x1 - Ln * math.cos(a + .45), y1 - Ln * math.sin(a + .45))]
    return L(ps[:-1] + [(x1 - Ln * .6 * math.cos(a), y1 - Ln * .6 * math.sin(a))], col, w, dash) + f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def table(y=500, x0=0, x1=800, f='#d9b98a'): return f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{600 - y}" fill="{f}"/><line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="4"/>'
def clip(i, shape): return f'<defs><clipPath id="cp{i}">{shape}</clipPath></defs>'
def card(x, y, w, h, f, rot=0, sw=3.5, rx=8): return f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">{R(x, y, w, h, f, rx, sw)}</g>'
def cloud(x, y, s=1, f=W):
    return (f'<g transform="translate({x} {y}) scale({s})">' + PA('M-60,20 C-90,20 -90,-20 -55,-18 C-50,-50 -10,-55 0,-30 C15,-55 60,-45 55,-12 C90,-12 90,20 60,20Z', f, 4) + '</g>')

# ============ atoms L5 ch1.1: corridor with a tape and a hair ============
U = 'sci.the-very-small.atoms.L5'
b = P([(0, 0), (340, 215), (340, 305), (0, 600)], '#e9dcc0') + P([(800, 0), (460, 215), (460, 305), (800, 600)], '#e9dcc0')
b += P([(0, 0), (800, 0), (460, 215), (340, 215)], '#f3ead3') + P([(0, 600), (800, 600), (460, 305), (340, 305)], '#cfb88f')
b += R(340, 215, 120, 90, '#f7efdc', 0, 4) + R(375, 240, 50, 65, '#b88a5a', 3, 3) + C(415, 275, 3, INK, 2)
b += P([(394, 305), (406, 305), (462, 600), (338, 600)], YEL, 3.5)
for y in (330, 365, 410, 465, 535):
    t = (y - 305) / 295; hw = 6 + 56 * t; b += L([(400 - hw, y), (400 + hw, y)], INK, 2)
t = (430 - 305) / 295; hw = 6 + 56 * t
b += PA(f'M{400 - hw - 22},{430} C{400 - hw},{424} {400 - hw / 2},{438} 400,{430} S{400 + hw},{424} {400 + hw + 22},{432}', 'none', 3, 'stroke="#3a2a22"')
b += P([(400 - hw - 6, 424), (400 - hw + 10, 424), (400 - hw + 10, 438), (400 - hw - 6, 438)], '#fff6e0', 2, 'fill-opacity=".7"') + P([(400 + hw - 10, 424), (400 + hw + 6, 424), (400 + hw + 6, 438), (400 + hw - 10, 438)], '#fff6e0', 2, 'fill-opacity=".7"')
b += arr([(150, 470), (330, 520)], INK, 3) + lab(150, 455, 'Tape along the floor') + arr([(650, 380), (480, 428)], INK, 3) + lab(650, 365, 'A hair taped at the middle')
put(U, 'setup.ch1.1', b + ttl('A long corridor, seen from one end'))

# ============ light-as-particles g1.0: two piles ============
U = 'sci.the-very-small.light-as-particles.L5'
b = table(430)
for i in range(7): b += card(110 - i * 2, 270 - i * 11, 200, 130, ['#ffe9a8', '#ffd0d0', '#d0e8ff', '#e3d0ff'][i % 4], (i % 3 - 1) * 2.5)
b += R(122, 230, 200, 130, '#fff3c4', 8, 3.5) + C(222, 295, 22, YEL, 3.5)
for a in range(0, 360, 45): b += L([(222 + 30 * math.cos(math.radians(a)), 295 + 30 * math.sin(math.radians(a))), (222 + 42 * math.cos(math.radians(a)), 295 + 42 * math.sin(math.radians(a)))], '#f2a516', 4)
for i in range(5): b += card(500 - i * 2, 320 - i * 12, 170, 110, '#c5ccd6', (i % 3 - 1) * 3)
b += R(500, 262, 170, 110, STEEL, 8, 3.5) + P([(520, 360), (560, 275), (580, 275), (540, 360)], W, 0, 'fill-opacity=".55"')
b += lab(222, 500, '24 light cards') if False else ''
b += TX(215, 480, '24 light cards', 24, INK, 'middle', 700) + TX(590, 480, '8 metal cards', 24, INK, 'middle', 700)
b += TX(215, 515, 'cut out and shuffled', 20, INK) + TX(590, 515, 'cut out and shuffled', 20, INK)
put(U, 'setup.g1.0', b + ttl('Two piles of cards'))

# ============ quantum spot.0: red LED charger and white LED torch ============
U = 'sci.the-very-small.quantum.L5'
b = table(430, 0, 800, '#d9b98a')
b += PA('M60,440 C20,400 90,370 140,395', 'none', 5)  # cable
b += R(135, 330, 150, 105, W, 14, 4) + R(150, 345, 120, 12, '#eef1f5', 5, 2)
b += f'<circle cx="210" cy="385" r="26" fill="{RED}" fill-opacity=".25"/>' + C(210, 385, 9, RED, 3) + C(206, 382, 3, '#ffd2c8', 0)
b += L([(210, 360), (210, 345)], RED, 3) if False else ''
b += R(285, 372, 28, 26, '#8d949c', 3, 3) + L([(313, 380), (330, 380)], INK, 5) + L([(313, 391), (330, 391)], INK, 5)
b += P([(470, 370), (470, 430), (700, 440), (700, 360)], '#3e4863', 4) + R(390, 380, 90, 52, '#6a7691', 8, 4)
b += P([(690, 350), (690, 450), (740, 480), (740, 320)], '#3e4863', 4)
b += f'<polygon points="740,330 790,250 790,330 740,330" fill="none"/>'
b = b.replace(P([(470, 370), (470, 430), (700, 440), (700, 360)], '#3e4863', 4), '')
b = b.replace(P([(690, 350), (690, 450), (740, 480), (740, 320)], '#3e4863', 4), '').replace(R(390, 380, 90, 52, '#6a7691', 8, 4), '')
# torch lying on its side, pointing left-up
b += R(430, 390, 190, 46, '#3e4863', 12, 4) + R(400, 380, 52, 66, '#6a7691', 8, 4) + R(404, 388, 10, 50, '#ffffff', 4, 0, 'fill-opacity=".9"')
b += R(468, 400, 80, 8, '#5a6684', 4, 0) + R(468, 418, 80, 8, '#5a6684', 4, 0)
b += lab(210, 480, 'Red LED on a charger') + lab(520, 480, 'White LED torch') + TX(210, 515, 'one colour', 20, '#c0392b') + TX(520, 515, 'a mix of colours', 20, INK)
b += TX(210, 300, 'a small red light', 20, INK)
put(U, 'spot.0', b + ttl('Two LEDs on a table'))

# ============ water-cycle L5 ch1.0: tilted tray ============
U = 'sci.water.water-cycle.L5'
b = table(480) + R(60, 340, 140, 140, '#c0504d', 6, 4) + R(60, 340, 140, 28, '#e8e0cf', 3, 0) + L([(66, 370), (194, 370)], INK, 3) + R(60, 400, 140, 26, '#f4e4a8', 0, 3)
b += P([(110, 338), (610, 438), (606, 462), (106, 362)], '#9aa5b3', 4) + P([(110, 338), (110, 322), (610, 422), (610, 438)], '#b6c0cc', 4)
b += P([(124, 331), (600, 424), (602, 430), (126, 337)], '#cfe9f6', 3)
b += R(600, 424, 70, 60, '#f1f1f1', 6, 4, 'fill-opacity=".8"') + PA('M604,452 C625,458 650,458 668,452', 'none', 3, 'stroke="#4aa3df"')
b += arr([(250, 304), (480, 352)], BLU, 5, '10 8')
b += TX(130, 508, 'book', 21, INK) + lab(580, 340, 'Water runs downhill') + lab(240, 250, 'Plastic sheet laid on the tray', 'middle') + arr([(280, 262), (300, 318)], INK, 3)
b += lab(620, 560, 'Catching cup at the low end') + arr([(640, 538), (638, 490)], INK, 3)
b += lab(380, 530, 'Tray tilted on a book', 'middle')
put(U, 'setup.ch1.0', b + ttl('A tilted courtyard on a tray'))

# ============ forecasting L5 spot.0: phone forecast ============
U = 'sci.weather.forecasting.L5'
b = R(250, 70, 300, 500, '#2c3350', 38, 5) + R(266, 108, 268, 424, '#7fc3ea', 14, 3) + R(366, 82, 68, 10, '#171c30', 5, 0)
b += TX(400, 150, 'Tomorrow', 26, W, 'middle', 700, False)
b += cloud(400, 235, 1.35, W)
for x in (350, 400, 450): b += L([(x, 280), (x - 10, 305)], '#1d6fb8', 6)
b += TX(400, 395, '60%', 78, W, 'middle', 800, False) + TX(400, 432, 'chance of rain', 24, W, 'middle', 600, False)
b += R(284, 455, 112, 56, '#5aa7d8', 10, 2) + R(404, 455, 112, 56, '#5aa7d8', 10, 2)
b += TX(340, 478, 'Morning', 17, W, 'middle', 600, False) + TX(340, 502, '40%', 22, W, 'middle', 700, False) + TX(460, 478, 'Evening', 17, W, 'middle', 600, False) + TX(460, 502, '70%', 22, W, 'middle', 700, False)
put(U, 'spot.0', b + TX(130, 300, 'The number', 22, INK, 'middle', 700) + arr([(180, 310), (290, 380)], INK, 3) + TX(670, 300, 'Out of 100', 22, INK, 'middle', 700) + TX(670, 326, 'days like this', 20, INK) + arr([(610, 336), (520, 390)], INK, 3))

# ============ forecasting L5 ch1.0: cut bottle with a ruler ============
U = 'sci.weather.forecasting.L5'
b = table(470) + R(180, 500, 440, 60, '#e2e0d6', 0, 0) + R(190, 455, 420, 40, '#b8c2cd', 6, 4) + R(200, 440, 400, 26, '#f1e3b8', 0, 3)
b += R(360, 150, 100, 305, '#dff1fa', 12, 4, 'fill-opacity=".75"') + L([(360, 152), (460, 152)], INK, 4) + E(410, 152, 50, 8, '#ecf7fc', 3)
b += R(318, 150, 38, 305, YEL, 3, 4)
for i, y in enumerate(range(450, 152, -15)): b += L([(318, y), (318 + (24 if i % 5 == 0 else 14), y)], INK, 2.5)
b += TX(300, 460, '0', 22, INK, 'end', 700)
b += lab(520, 120, 'Cut off the top') + arr([(500, 128), (470, 150)], INK, 3)
b += lab(160, 280, 'Ruler taped', 'middle') + lab(160, 306, 'on the outside', 'middle') + arr([(165, 316), (318, 380)], INK, 3)
b += lab(650, 300, 'Straight sides') + arr([(630, 310), (462, 340)], INK, 3)
b += lab(660, 425, 'Tray on a towel') + arr([(650, 435), (610, 456)], INK, 3) if False else lab(680, 438, 'Tray') + arr([(660, 446), (612, 470)], INK, 3)
b += lab(110, 470, 'Towel', 'middle') if False else ''
b += lab(690, 548, 'Towel') + arr([(660, 540), (622, 532)], INK, 3) + lab(400, 590, '0 is at the bottom of the bottle')
put(U, 'setup.ch1.0', b + ttl('A rain gauge from a bottle'))

# ============ other-minds L4 p1.0: three-column diary page ============
U = 'sci.what-is-real.other-minds.L4'
b = R(90, 90, 620, 470, PAPER, 10, 4)
for y in range(110, 540, 8): pass
for x in (160, 640): b += L([(x, 95), (x, 555)], '#e8593b', 2.5) if False else ''
cols = [(100, 'What I saw', '#4aa3df'), (303, 'What I added', '#f28c28'), (506, 'What I do not know', '#8a4fb3')]
for x, t, c in cols:
    b += R(x + 4, 110, 190, 56, c, 8, 3.5, 'fill-opacity=".30"') + TX(x + 99, 146, t, 19 if len(t) > 14 else 21, INK, 'middle', 700, False)
    for y in range(205, 545, 36): b += L([(x + 6, y), (x + 192, y)], '#9aa5b3', 2)
for x in (298, 501): b += L([(x, 110), (x, 550)], INK, 3)
for x in (130, 330, 500): pass
b += P([(618, 560), (690, 520), (704, 548), (632, 586)], YEL, 3.5) if False else ''
b += TX(400, 585, 'A page ruled into three columns', 21, INK)
put(U, 'setup.p1.0', b + ttl('The signs diary'))

# ============ perception L4 spot.3: remote and phone with a purple dot ============
U = 'sci.what-is-real.perception-and-reality.L4'
b = table(500)
b += '<g transform="rotate(-18 200 330)">' + R(160, 150, 82, 330, '#333a52', 20, 4) + R(168, 142, 66, 28, '#262c42', 8, 3) + C(201, 156, 7, '#444b66', 2)
for i in range(4):
    for j in range(3): b += C(180 + j * 21, 215 + i * 36, 7, [RED, '#5a6684', '#5a6684'][((i + j) % 3)], 2)
b += '</g>'
b += R(450, 90, 250, 410, '#2c3350', 34, 5) + R(466, 124, 218, 340, '#171c30', 10, 3)
b += R(540, 245, 70, 215, '#333a52', 16, 3) + R(548, 237, 54, 22, '#262c42', 8, 3)
b += f'<circle cx="575" cy="248" r="44" fill="{PUR}" fill-opacity=".30"/><circle cx="575" cy="248" r="26" fill="{PUR}" fill-opacity=".55"/>' + C(575, 248, 9, '#f1dcff', 0)
b += TX(575, 175, 'phone screen', 20, W, 'middle', 600, False) + C(575, 108, 5, '#444b66', 2)
b += lab(190, 535, 'TV remote') + lab(575, 535, 'Phone camera shows a purple glow') if False else lab(190, 535, 'TV remote') + lab(575, 535, 'Phone camera shows a glow')
b += arr([(330, 310), (430, 270)], INK, 3) + lab(310, 200, 'You press a button') if False else ''
put(U, 'spot.3', b + ttl('Your eye cannot see it. The camera can.'))

# ============ animal-learning L5 c1.0: tumbler with foam ============
U = 'sci.animal-behaviour.animal-learning.L5'
b = table(480)
b += P([(280, 150), (520, 150), (490, 490), (310, 490)], '#e4f4fb', 4, 'fill-opacity=".8"') + P([(288, 250), (512, 250), (490, 480), (310, 480)], '#bfe3f5', 0)
b += L([(288, 250), (512, 250)], '#4aa3df', 4) + L([(280, 150), (310, 490)], INK, 4) + L([(520, 150), (490, 490)], INK, 4) + L([(310, 490), (490, 490)], INK, 4)
b += R(380, 232, 44, 20, '#fff2a8', 5, 3.5) + L([(386, 238), (418, 238)], '#e8c850', 2)
b += arr([(580, 160), (520, 160)], INK, 3) if False else ''
b += L([(560, 150), (560, 250)], INK, 3) + L([(552, 150), (568, 150)], INK, 3) + L([(552, 250), (568, 250)], INK, 3) + lab(645, 205, '3 cm below the rim') if False else ''
b += lab(640, 210, 'Water level') + arr([(600, 218), (520, 246)], INK, 3)
b += lab(260, 360, 'Clear tumbler', 'end') if False else ''
b += lab(130, 210, 'Bit of foam', 'middle') + arr([(170, 218), (378, 240)], INK, 3)
b += lab(400, 548, 'Fill to 3 centimetres below the rim')
put(U, 'setup.c1.0', b + ttl('A tumbler of water with a bit of foam'))

# ============ insects L3 c1.1: bowl of sugar in a plate of water ============
U = 'sci.animals.insects.L3'
b = table(330, 0, 800, '#d9b98a')
b += E(320, 440, 250, 54, '#f1f1f1', 4) + E(320, 436, 226, 42, '#bfe3f5', 3) + PA('M110,436 C200,448 440,448 530,436', 'none', 2, 'stroke="#4aa3df"')
b += PA('M225,395 L415,395 C410,450 230,450 225,395Z', '#c9dff2', 4) + E(320, 395, 95, 14, '#c9dff2', 4)
b += PA('M232,392 C236,330 300,285 320,285 C340,285 404,330 408,392 C370,404 270,404 232,392Z', '#fffaf0', 4)
for x, y in ((275, 330), (320, 305), (365, 335), (300, 365), (345, 372), (260, 375)): b += C(x, y, 4, '#e8e0d0', 1.5)
b += lab(320, 540, 'The bowl stands in a ring of shallow water')
b += lab(630, 330, 'Bowl of sugar') + arr([(590, 336), (430, 345)], INK, 3) + lab(130, 330, 'Ring of water', 'middle') + arr([(135, 340), (190, 425)], INK, 3)
b += lab(670, 465, 'Plate') + arr([(640, 460), (570, 450)], INK, 3)
put(U, 'setup.c1.1', b + ttl('Sugar on an island'))

# ============ organs-inside L5 spot.2: lab report ============
U = 'sci.body.organs-inside.L5'
b = R(150, 70, 500, 510, W, 6, 4, 'transform="rotate(-2 400 320)"') + '<g transform="rotate(-2 400 320)">'
b += R(150, 70, 500, 56, '#cfe3f2', 6, 4) + TX(400, 107, 'Laboratory report', 26, INK, 'middle', 700, False) + R(176, 140, 160, 12, '#b9b4a6', 5, 0) + R(176, 160, 110, 12, '#d9d4c6', 5, 0)
for y0, name in ((200, 'Liver tests'), (390, 'Kidney tests')):
    b += R(170, y0, 460, 36, '#ffe9a8', 4, 3) + TX(185, y0 + 26, name, 22, INK, 'start', 700, False)
    for k, (a, c) in enumerate(((210, 250), (210, 250), (210, 250))):
        y = y0 + 62 + k * 42
        b += R(184, y, 190, 14, '#cfd3da', 6, 0) + R(430, y, 62, 14, '#6a7691', 6, 0) + R(530, y, 80, 14, '#cfd3da', 6, 0)
    b += L([(170, y0 + 44), (630, y0 + 44)], INK, 2)
b += '</g>' + table(0, 0, 0)
put(U, 'spot.2', b)

# ============ chemistry-of-earth L4 spot.6: kettle base with crust ============
U = 'sci.chemistry.chemistry-of-earth-and-space.L4'
b = C(400, 320, 250, STEEL2, 5) + C(400, 320, 214, '#e1e6eb', 4)
for cx, cy, r, f in ((330, 270, 90, 1), (480, 360, 100, 1), (400, 330, 30, 1)):
    pass
crust = 'M205,330 C215,250 300,205 380,225 C440,180 560,225 560,300 C610,330 600,410 540,440 C500,490 400,480 370,450 C300,470 230,430 205,330Z'
b += PA(crust, '#fffdf8', 4) + PA('M270,330 C290,290 340,280 360,300', 'none', 2.5, 'stroke="#c9c4b5"') + PA('M430,380 C470,350 520,370 515,410', 'none', 2.5, 'stroke="#c9c4b5"') + PA('M400,270 C440,250 480,280 470,300', 'none', 2.5, 'stroke="#c9c4b5"')
for x, y in ((310, 380), (350, 340), (450, 300), (500, 330), (420, 420), (320, 290)): b += C(x, y, 6, '#ece6d6', 2)
b += E(118, 320, 30, 12, STEEL2, 0) if False else ''
b += lab(130, 120, 'Inside the kettle,') + lab(130, 146, 'seen from above') + lab(690, 535, 'White crust:') + lab(690, 561, 'minerals left behind') + arr([(640, 510), (560, 440)], INK, 3)
b += lab(130, 540, 'Steel base') + arr([(150, 520), (225, 440)], INK, 3)
put(U, 'spot.6', b)

# ============ elements L2 spot.4: copper pot with steel tumbler ============
U = 'sci.chemistry.elements.L2'
b = R(80, 470, 640, 40, '#c99a64', 4, 4) + R(80, 510, 640, 24, '#a97b47', 0, 4) + R(60, 160, 30, 30, W, 0, 0) if False else R(80, 470, 640, 40, '#c99a64', 4, 4) + R(80, 510, 640, 24, '#a97b47', 0, 4)
b += PA('M290,200 C150,230 140,470 300,470 L500,470 C660,470 650,230 510,200 Z', '#d9824a', 4)
b += PA('M290,200 C250,205 235,270 230,320 C225,380 245,440 300,470 L330,470 C270,430 260,370 270,310 C280,250 300,215 320,200Z', '#f0a56b', 0)
b += R(320, 160, 160, 50, '#c26f3a', 6, 4) + E(400, 160, 80, 14, '#8f4a22', 4)
for y in (300, 360): b += PA(f'M{210 + (y - 300) * .1:.0f},{y} C300,{y + 14} 500,{y + 14} {590 - (y - 300) * .1:.0f},{y}', 'none', 3, 'stroke="#a8582c"')
b += P([(340, 80), (460, 80), (450, 160), (350, 160)], STEEL, 4) + E(400, 80, 60, 11, '#e2e8ee', 4) + L([(360, 100), (362, 140)], W, 4)
b += lab(690, 250, 'Copper pot of water') + arr([(660, 262), (600, 300)], INK, 3) + lab(160, 100, 'Steel tumbler', 'middle') + lab(160, 126, 'on the top') + arr([(220, 108), (335, 108)], INK, 3)
b += lab(400, 570, 'Kitchen shelf')
put(U, 'spot.4', b)

# ============ equilibrium L5 spot.2: salt pans from the road ============
U = 'sci.chemistry.equilibrium.L5'
b = f'<rect y="0" width="800" height="150" fill="{SKY}"/><rect y="150" width="800" height="450" fill="#e9e1c4"/><line x1="0" y1="150" x2="800" y2="150" stroke="{INK}" stroke-width="4"/>'
cols = [['#b8b4ac', '#a8815a', '#e8a0b0', '#b8b4ac'], ['#a8815a', '#e8a0b0', '#b8b4ac', '#a8815a'], ['#e8a0b0', '#b8b4ac', '#a8815a', '#e8a0b0']]
def gx(y, u): return 400 + (u - 400) * (y - 150) / 450
for r, (ya, yb) in enumerate(((175, 255), (285, 385), (415, 520))):
    for k in range(4):
        u0 = -300 + k * 400; u1 = u0 + 360
        b += P([(gx(ya, u0), ya), (gx(ya, u1), ya), (gx(yb, u1), yb), (gx(yb, u0), yb)], cols[r][k], 4)
b += R(0, 540, 800, 60, '#7c808c', 0, 4) + L([(30, 575), (110, 575)], W, 5, '30 24') + L([(250, 575), (330, 575)], W, 5) + L([(470, 575), (550, 575)], W, 5) + L([(690, 575), (770, 575)], W, 5)
b += lab(400, 120, 'Squares of shallow water in different colours') + lab(120, 532, 'Road', 'middle') if False else lab(400, 120, 'Squares of shallow water, in different colours')
b += TX(80, 566, 'Road', 20, W, 'middle', 700, False) if False else ''
put(U, 'spot.2', b + ttl('Salt pans seen from a coast road'))

# ============ metals-and-colours L5 a1.0: four sheets ============
U = 'sci.chemistry.metals-and-colours.L5'
b = table(70, 0, 800, '#d9b98a') if False else '<rect width="800" height="600" fill="#d9b98a"/>'
for i, (name, c) in enumerate((('Iron', '#e8593b'), ('Copper', '#f28c28'), ('Magnesium', '#8fcf6a'), ('No metal', '#9aa5b3'))):
    x = 40 + i * 180; rot = (-2, 1.5, -1, 2)[i]
    b += f'<g transform="rotate({rot} {x + 75} 300)">' + R(x, 140, 150, 330, PAPER, 6, 4) + R(x + 14, 156, 122, 12, c, 6, 0) + TX(x + 75, 320, name, 24 if len(name) < 9 else 20, INK, 'middle', 700, False) + R(x + 14, 440, 122, 8, c, 4, 0, 'fill-opacity=".5"') + '</g>'
put(U, 'setup.a1.0', b + TX(400, 100, 'Sort the slips onto the sheet that fits', 24, INK, 'middle', 700) + TX(400, 540, 'Four sheets in a row', 21, INK, 'middle', 600))

# ============ reaction-speed L3 spot.0: rusty bar and puddle ============
U = 'sci.chemistry.reaction-speed.L3'
b = '<rect y="470" width="800" height="130" fill="#cfc7b2"/><rect y="0" width="800" height="470" fill="#efe6cf"/>' + L([(0, 470), (800, 470)], INK, 4)
b += L([(0, 520), (800, 520)], '#a8a290', 3) + L([(266, 470), (230, 600)], '#a8a290', 3) + L([(533, 470), (510, 600)], '#a8a290', 3)
for x in (150, 290, 430, 570, 700): b += R(x, 100, 16, 360, '#3f4a5e', 3, 4)
b += R(110, 90, 640, 22, '#3f4a5e', 4, 4) + R(110, 440, 640, 26, '#a85a2a', 4, 4)
for x in (150, 290, 430, 570, 700): b += R(x, 370, 16, 90, '#a85a2a', 3, 4) + L([(x + 4, 380), (x + 4, 420)], '#c9772f', 3)
import random
rn = random.Random(4)
for _ in range(26): b += E(rn.randint(125, 735), rn.randint(446, 462), rn.randint(5, 12), rn.randint(2, 5), rn.choice(['#c9772f', '#8a431d', '#d98c3a']), 0)
for x in (200, 430): b += PA(f'M{x},470 C{x - 3},482 {x + 3},486 {x},492', 'none', 4, 'stroke="#4aa3df"')
b += E(400, 540, 230, 36, '#a9d4ee', 4) + PA('M260,540 C330,532 470,532 540,540', 'none', 2.5, 'stroke="#fff"')
b += lab(660, 330, 'Rust on the bars') + arr([(640, 344), (580, 420)], INK, 3) + lab(130, 570, 'Puddle', 'middle') if False else lab(660, 330, 'Rust on the bars') + arr([(640, 344), (580, 420)], INK, 3)
b += lab(660, 572, 'Rainwater puddle') + arr([(600, 556), (560, 546)], INK, 3)
put(U, 'spot.0', b + ttl('A balcony grill, bottom bar'))

# ============ pressure cooker (L4 reaction-speed spot.2, L5 engines spot.5) ============
def cooker(lifted):
    dy = -26
    b = '<rect width="800" height="600" fill="#f3ead3"/>' + R(120, 470, 560, 90, '#8d949c', 8, 4) + R(120, 470, 560, 22, '#c3c9d0', 6, 4)
    b += C(200, 530, 14, '#3f4a5e', 3) + C(260, 530, 14, '#3f4a5e', 3) + C(620, 530, 14, '#3f4a5e', 3)
    b += L([(250, 470), (250, 452)], INK, 4) + L([(550, 470), (550, 452)], INK, 4) + R(240, 440, 320, 12, '#3f4a5e', 3, 3)
    b += PA('M340,468 C335,454 352,446 362,458 C372,438 392,446 388,468Z', '#f6c744', 3) + PA('M352,468 C350,460 358,456 364,464 C370,454 380,458 378,468Z', '#4aa3df', 2)
    b += PA('M420,468 C414,452 432,446 440,458 C450,438 470,450 462,468Z', '#f6c744', 3) + PA('M432,468 C430,460 438,456 444,464 C450,456 458,460 456,468Z', '#4aa3df', 2)
    b += f'<g transform="translate(0 {dy})">'
    b += R(260, 220, 280, 222, STEEL, 14, 4) + R(272, 240, 36, 190, W, 8, 0, 'fill-opacity=".45"')
    b += R(236, 196, 328, 40, '#aab4c0', 12, 4) + R(205, 255, 36, 22, '#3f4a5e', 6, 3) + R(559, 255, 36, 22, '#3f4a5e', 6, 3)
    b += R(380, 150, 40, 48, '#8d949c', 5, 4)
    if not lifted: b += R(372, 118, 56, 40, '#3f4a5e', 6, 4) + R(388, 100, 24, 22, '#5a6684', 4, 3)
    else: b += R(372, 80, 56, 40, '#3f4a5e', 6, 4) + R(388, 62, 24, 22, '#5a6684', 4, 3) + L([(382, 150), (374, 124)], '#4aa3df', 4) + L([(418, 150), (426, 124)], '#4aa3df', 4)
    puffs = ((300, 135, .7), (270, 100, .85), (500, 125, .8), (535, 95, .95)) if not lifted else ((315, 130, .75), (275, 98, .9), (495, 130, .8), (535, 98, .95))
    for x, y, s in puffs: b += cloud(x, y, s, '#ffffff')
    return b + '</g>'
put('sci.chemistry.reaction-speed.L4', 'spot.2', cooker(False) + lab(690, 140, 'Whistle') + arr([(660, 146), (440, 100)], INK, 3) + lab(125, 330, 'Steel pressure cooker', 'middle') + lab(738, 520, 'Gas stove') + lab(400, 590, 'Steam escapes from the whistle'))
put('sci.energy.engines-and-fridges.L5', 'spot.5', cooker(True) + lab(670, 130, 'The weight lifts') + arr([(640, 136), (440, 80)], INK, 3) + lab(110, 330, 'Pressure cooker', 'middle') + lab(738, 520, 'Gas stove') + lab(400, 590, 'The steam pushes the weight up, like a small piston'))

# ============ phones-and-internet L2 spot.1: signal bars ============
U = 'sci.community.phones-and-internet.L2'
def phone(x, y, bars, wave=False):
    s = R(x, y, 190, 340, '#2c3350', 28, 5) + R(x + 14, y + 40, 162, 262, '#bfe3f5', 8, 3) + R(x + 70, y + 14, 50, 8, '#171c30', 4, 0)
    for i in range(4): s += R(x + 40 + i * 28, y + 120 - i * 16 + 30, 20, 30 + i * 16, RED if i < bars else '#d0d4da', 4, 3)
    return s
b = R(450, 100, 310, 440, '#b9c0c8', 8, 4) + R(470, 120, 270, 400, '#cfd6de', 4, 3) + phone(90, 150, 4) + phone(510, 170, 1)
b += arr([(300, 320), (430, 320)], INK, 4) + TX(185, 105, 'In the open', 24, INK, 'middle', 700) + TX(605, 70, 'In a lift', 24, INK, 'middle', 700)
b += lab(185, 540, 'Four bars') + lab(615, 570, 'One bar')
b += TX(370, 285, 'Thick concrete', 18, INK) + TX(370, 306, 'and metal', 18, INK) if False else ''
put(U, 'spot.1', b)

# ============ interdependence L5 a2.0: empty four-band box ============
U = 'sci.ecology.interdependence.L5'
b = '<rect width="800" height="600" fill="#d9b98a"/>' + R(200, 40, 400, 520, PAPER, 8, 4) + R(280, 95, 240, 420, W, 0, 4)
for y in (200, 305, 410): b += L([(280, y), (520, y)], INK, 4)
b += TX(400, 80, 'A long box in four bands', 20, INK, 'middle', 600) if False else ''
b += P([(630, 350), (650, 342), (730, 520), (716, 530)], YEL, 3.5) + P([(716, 530), (730, 520), (722, 552)], '#e3b79a', 3) if False else ''
b += '<g transform="rotate(25 660 300)">' + R(640, 180, 24, 190, YEL, 3, 4) + P([(640, 370), (664, 370), (652, 405)], '#f1d3a8', 3.5) + P([(646, 392), (658, 392), (652, 405)], INK, 2) + R(640, 170, 24, 18, '#e8593b', 3, 4) + '</g>'
put(U, 'setup.a2.0', b + lab(150, 120, 'Top') + lab(150, 500, 'Bottom') + arr([(150, 135), (150, 480)], INK, 3))

# ============ switches L4 spot.0: fridge door ajar ============
U = 'sci.electricity.switches.L4'
b = '<rect width="800" height="600" fill="#f3ead3"/>' + R(230, 50, 340, 510, W, 14, 5)
b += R(250, 70, 300, 470, '#ffe9a8', 8, 4) + '<g>'
for y in (170, 270, 370, 450): b += R(250, y, 300, 12, '#d0e8ff', 0, 3)
b += R(300, 120, 50, 50, '#e8593b', 10, 3) + R(380, 100, 40, 70, '#5fae4a', 8, 3) + R(450, 210, 70, 60, '#f6c744', 8, 3) + R(290, 305, 70, 62, '#4aa3df', 8, 3) + R(420, 330, 60, 38, '#e3d3a0', 8, 3)
b += '</g>' + P([(570, 60), (665, 85), (665, 530), (570, 550)], '#f1f1f1', 5) + R(636, 220, 12, 130, '#9aa5b3', 5, 3)
b += R(552, 108, 16, 34, '#6a7691', 4, 3) + R(558, 112, 6, 26, '#b9c0d0', 3, 0)
b += f'<circle cx="400" cy="75" r="38" fill="#fff7c2" fill-opacity=".85"/>' + C(400, 76, 10, '#fffbe0', 3)
b += lab(130, 100, 'Inside light on') + arr([(190, 112), (352, 82)], INK, 3)
b += lab(150, 420, 'Small button in the', 'middle') + lab(150, 446, 'door frame') + arr([(200, 400), (270, 270), (548, 135)], INK, 3) if False else lab(640, 28, 'Small button in the door frame') + arr([(600, 38), (568, 108)], INK, 3)
b += lab(720, 330, 'Door', 'middle') + lab(720, 356, 'ajar') + arr([(700, 366), (672, 400)], INK, 3)
put(U, 'spot.0', b)

# ============ engines-and-fridges L5 a1.1: loop on squared paper ============
U = 'sci.energy.engines-and-fridges.L5'
b = R(70, 70, 660, 480, PAPER, 8, 4)
x0, y0, sq = 160, 480, 56
for i in range(0, 10): b += L([(x0 + i * sq, 100), (x0 + i * sq, y0)], '#cde3f0', 2)
for j in range(0, 8): b += L([(x0, y0 - j * sq), (x0 + 9 * sq, y0 - j * sq)], '#cde3f0', 2)
b += R(x0 + 2 * sq, y0 - 5 * sq, 4 * sq, 3 * sq, '#ffd2a0', 0, 0, 'fill-opacity=".85"')
for i in range(5): b += L([(x0 + (2 + i) * sq, y0 - 5 * sq), (x0 + (2 + i) * sq, y0 - 2 * sq)], '#e8a050', 2)
for j in range(4): b += L([(x0 + 2 * sq, y0 - (5 - j) * sq), (x0 + 6 * sq, y0 - (5 - j) * sq)], '#e8a050', 2)
b += L([(x0 + 2 * sq, y0 - 5 * sq), (x0 + 6 * sq, y0 - 5 * sq), (x0 + 6 * sq, y0 - 2 * sq), (x0 + 2 * sq, y0 - 2 * sq), (x0 + 2 * sq, y0 - 5 * sq)], RED, 6)
b += arr([(x0 + 3.0 * sq, y0 - 5 * sq), (x0 + 4.4 * sq, y0 - 5 * sq)], RED, 6) + arr([(x0 + 6 * sq, y0 - 4.4 * sq), (x0 + 6 * sq, y0 - 3.0 * sq)], RED, 6) + arr([(x0 + 5 * sq, y0 - 2 * sq), (x0 + 3.6 * sq, y0 - 2 * sq)], RED, 6) + arr([(x0 + 2 * sq, y0 - 2.6 * sq), (x0 + 2 * sq, y0 - 4.0 * sq)], RED, 6)
b += L([(x0, 100), (x0, y0), (x0 + 9 * sq, y0)], INK, 5) + arr([(x0, 120), (x0, 90)], INK, 5) if False else L([(x0, 96), (x0, y0), (x0 + 9 * sq + 10, y0)], INK, 5)
b += lab(x0 + 4.5 * sq, 530, 'Volume (litres)') + f'<text transform="translate(110 290) rotate(-90)" text-anchor="middle" style="font:600 21px sans-serif" fill="{INK}">Pressure (kilopascals)</text>'
b += lab(640, 190, '12 squares', 'middle') + lab(640, 216, 'inside the loop') + arr([(600, 226), (535, 290)], INK, 3)
put(U, 'setup.a1.1', b + ttl('The loop and its shaded squares'))

# ============ heat-moves L5 g1.0: problem and barrier cards ============
U = 'sci.energy.heat-moves.L5'
b = '<rect width="800" height="600" fill="#d9b98a"/>'
for i in range(7): b += card(70 - i * 2, 260 - i * 9, 180, 120, '#f4b0a0', (i % 3 - 1) * 3)
b += R(78, 258, 180, 120, '#ffd0c4', 8, 3.5) + C(168, 318, 24, ORG, 3) + L([(168, 296), (168, 340)], INK, 3) if False else R(78, 192, 180, 120, '#ffd0c4', 8, 3.5) + C(168, 252, 24, ORG, 3.5)
for k in range(8):
    col, row = k % 4, k // 4; x = 310 + col * 112; y = 190 + row * 150
    b += R(x, y, 100, 130, ['#d0e8ff', '#e0f3d0'][(col + row) % 2], 8, 3.5) + R(x + 14, y + 16, 72, 38, '#9aa5b3', 6, 2.5, 'fill-opacity=".5"') + L([(x + 14, y + 80), (x + 86, y + 80)], INK, 2.5) + L([(x + 14, y + 100), (x + 70, y + 100)], INK, 2.5)
b += TX(168, 420, '12 problem cards', 22, INK, 'middle', 700) + TX(168, 450, 'in a pile', 20, INK) + TX(535, 500, '8 barrier cards in two rows', 22, INK, 'middle', 700)
put(U, 'setup.g1.0', b + ttl('Cards for Barrier Builder'))

# ============ renewable-and-not L3 spot.1: coal train ============
U = 'sci.energy.renewable-and-not.L3'
b = f'<rect width="800" height="600" fill="{SKY}"/><rect y="500" width="800" height="100" fill="#8a7a62"/>' + R(0, 497, 800, 12, '#9aa5b3', 0, 4) + R(0, 530, 800, 70, '#cfc7b2', 0, 4) + L([(0, 548), (800, 548)], YEL, 6)
for k in range(2):
    x = 40 + k * 340
    b += R(x, 350, 310, 100, '#7a4a30', 6, 4) + L([(x + 78, 352), (x + 78, 448)], INK, 3) + L([(x + 156, 352), (x + 156, 448)], INK, 3) + L([(x + 233, 352), (x + 233, 448)], INK, 3)
    b += PA(f'M{x + 6},352 C{x + 20},300 {x + 60},295 {x + 90},318 C{x + 110},285 {x + 160},288 {x + 185},312 C{x + 215},285 {x + 270},295 {x + 292},322 C{x + 302},330 {x + 305},340 {x + 304},352Z', '#2b2b33', 4)
    for cx, cy in ((x + 60, 320), (x + 130, 308), (x + 210, 312), (x + 260, 325)): b += C(cx, cy, 4, '#4a4a55', 0)
    b += C(x + 55, 470, 22, '#3f4a5e', 4) + C(x + 255, 470, 22, '#3f4a5e', 4) + C(x + 55, 470, 6, '#9aa5b3', 2) + C(x + 255, 470, 6, '#9aa5b3', 2)
b += L([(350, 435), (380, 435)], INK, 6)
b += lab(160, 270, 'Open wagons full of coal') + arr([(180, 282), (190, 305)], INK, 3) + lab(650, 580, 'Platform') + lab(120, 522, 'Rails', 'middle')
put(U, 'spot.1', b + ttl('A goods train beside a platform'))

# ============ sources-and-saving L4 spot.4: cooling towers through a window ============
U = 'sci.energy.sources-and-saving.L4'
b = '<rect width="800" height="600" fill="#e8d7b4"/>' + '<defs><clipPath id="win"><rect x="90" y="90" width="620" height="430" rx="24"/></clipPath></defs>'
b += '<g clip-path="url(#win)">' + R(90, 90, 620, 430, '#bfe3f5', 0, 0) + R(90, 440, 620, 80, '#9ad07a', 0, 0)
for cx, w, top in ((300, 130, 190), (500, 110, 215)):
    b += PA(f'M{cx - w},450 C{cx - w + 10},400 {cx - w * .6},340 {cx - w * .55},{top} L{cx + w * .55},{top} C{cx + w * .6},340 {cx + w - 10},400 {cx + w},450 Z', '#c9c4b5', 4)
    for y in range(top + 40, 440, 38): b += L([(cx - w * .55 - (y - top) * .02, y), (cx + w * .55 + (y - top) * .02, y)], '#a8a290', 2)
    b += E(cx, top, w * .55, 10, '#e0dccd', 3)
b += cloud(300, 150, 1.0) + cloud(375, 122, .8) + cloud(500, 160, .95) + cloud(580, 136, .7)
b += '</g>' + R(90, 90, 620, 430, 'none', 24, 14, 'stroke="#6a7691"') + R(90, 90, 620, 430, 'none', 24, 4)
put(U, 'spot.4', b + lab(400, 560, 'The white cloud is water vapour. The heat is given away.') + ttl('Cooling towers from a train window'))

# ============ transfers L4 a1.2: torch on a wall and dough on a plate ============
U = 'sci.energy.transfers.L4'
b = '<rect width="800" height="600" fill="#e9dcc0"/>' + R(0, 440, 800, 160, '#d9b98a', 0, 4) + R(0, 80, 90, 360, '#f7efdc', 0, 4)
b += R(250, 325, 200, 82, '#3e4863', 16, 4) + R(222, 318, 40, 96, '#6a7691', 8, 4) + R(226, 330, 8, 72, W, 3, 0, 'fill-opacity=".9"') + R(300, 336, 70, 10, '#5a6684', 4, 0)
b += P([(224, 338), (224, 390), (92, 440), (92, 292)], '#fff7c2', 0, 'fill-opacity=".6"') + E(92, 364, 8, 62, '#fff7a0', 0, 'fill-opacity=".8"')
b += E(620, 480, 150, 32, STEEL2, 4) + E(620, 474, 128, 24, STEEL, 3) + PA('M530,474 C535,440 560,430 620,430 C680,430 705,440 710,474 C690,484 550,484 530,474Z', '#f1dcae', 4) + PA('M556,456 C580,452 640,450 690,456', 'none', 2, 'stroke="#d8bf86"')
b += lab(190, 520, 'Torch shining on the wall') + arr([(130, 500), (110, 460)], INK, 3) + lab(620, 400, 'Dough flattened on a steel plate') + lab(350, 285, 'Torch') + arr([(350, 295), (350, 320)], INK, 3) + lab(45, 60, 'Wall', 'middle')
put(U, 'setup.a1.2', b + ttl('Torch and dough'))

# ============ using-the-sun L3 ch1.1: thermometer in tumbler, clock ============
U = 'sci.energy.using-the-sun.L3'
b = table(470)
b += P([(180, 230), (400, 230), (380, 480), (200, 480)], '#dfe5ea', 4) + P([(186, 280), (394, 280), (378, 474), (202, 474)], '#d9eefa', 0) + L([(186, 280), (394, 280)], '#4aa3df', 4) + L([(180, 230), (200, 480)], INK, 4) + L([(400, 230), (380, 480)], INK, 4) + L([(200, 480), (380, 480)], INK, 4)
b += R(284, 70, 20, 380, '#f1f1f1', 10, 4) + R(289, 220, 10, 220, RED, 5, 0) + C(294, 440, 14, RED, 3)
for y in range(110, 400, 30): b += L([(304, y), (318, y)], INK, 2.5)
for x, y in ((235, 205), (275, 185), (340, 195)): b += PA(f'M{x},{y} C{x - 12},{y - 20} {x + 12},{y - 30} {x},{y - 52}', 'none', 3, 'stroke="#9aa5b3"')
b += C(600, 300, 100, W, 5) + C(600, 300, 7, INK, 0)
for k in range(12):
    a = math.radians(k * 30); b += L([(600 + 82 * math.sin(a), 300 - 82 * math.cos(a)), (600 + 94 * math.sin(a), 300 - 94 * math.cos(a))], INK, 4 if k % 3 == 0 else 2.5)
b += L([(600, 300), (600, 232)], INK, 6) + L([(600, 300), (655, 328)], INK, 4)
b += lab(150, 150, 'Kitchen thermometer', 'middle') if False else lab(430, 90, 'Kitchen thermometer', 'start') + arr([(425, 90), (322, 120)], INK, 3)
b += lab(290, 540, 'Tumbler of warm water') + lab(600, 440, 'Clock')
put(U, 'setup.ch1.1', b + ttl('Read the temperature, and the time'))

# ============ family-tree L4 ch1.1: round tree ============
U = 'sci.evolution.family-tree-of-life.L4'
cx, cy, Rr = 400, 320, 215
b = C(cx, cy, Rr, 'none', 3, 'stroke-dasharray="4 10"')
groups = [[0, 1, 2], [3, 4], [5, 6]]
def pt(r, a): return (cx + r * math.cos(a), cy + r * math.sin(a))
ang = [math.radians(-90 + k * 360 / 7) for k in range(7)]
cols = [RED, ORG, YEL, GRN, BLU, PUR, '#e878a0']
for gi, g in enumerate(groups):
    am = sum(ang[k] for k in g) / len(g); node = pt(100 + gi * 6, am)
    b += L([(cx, cy), node], INK, 5)
    for k in g: b += L([node, pt(Rr, ang[k])], INK, 5)
for k in range(7):
    x, y = pt(Rr, ang[k]); b += C(x, y, 17, cols[k], 4)
b += C(cx, cy, 20, '#8a6a3a', 4) + lab(cx + 6, cy + 48, 'Root') + lab(400, 585, 'Every tip is the same distance from the root')
put(U, 'setup.ch1.1', b + ttl('A round tree, seven tips'))

# ============ family-tree L4 g1.0: six boxes ============
b = R(40, 80, 720, 440, PAPER, 8, 4)
names = ['No backbone', 'Backbone and fins', 'Four limbs, young start in water', 'Scaly skin, shelled egg', 'Feathers', 'Hair and milk']
for i, n in enumerate(names):
    x = 60 + (i % 3) * 232; y = 100 + (i // 3) * 205
    b += R(x, y, 216, 190, W, 8, 4) + TX(x + 108, y + 28, f'Box {i + 1}', 20, '#6a7691', 'middle', 700, False)
    words = n.split(' '); lines = []; cur = ''
    for w in words:
        if len(cur + ' ' + w) > 14 and cur: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines.append(cur)
    for j, ln in enumerate(lines): b += TX(x + 108, y + 100 + (j - (len(lines) - 1) / 2) * 30, ln, 23, INK, 'middle', 700, False)
put('sci.evolution.family-tree-of-life.L4', 'setup.g1.0', b + TX(400, 560, 'Six boxes on one big sheet, a name in each', 21, INK, 'middle', 600))

# ============ inheritance L4 a2.2: tally ============
U = 'sci.evolution.inheritance.L4'
b = R(90, 110, 620, 380, PAPER, 10, 4) + L([(90, 300), (710, 300)], INK, 4) + L([(290, 110), (290, 490)], INK, 4)
b += TX(190, 215, 'Shows A', 30, INK, 'middle', 700, False) + TX(190, 405, 'Only O', 30, INK, 'middle', 700, False)
def crosses(n, y):
    s = ''
    for k in range(n):
        x = 325 + (k % 7) * 52; yy = y + (k // 7) * 52; s += L([(x, yy), (x + 30, yy + 30)], '#c0392b', 5) + L([(x + 30, yy), (x, yy + 30)], '#c0392b', 5)
    return s
b += crosses(14, 150) + crosses(6, 340)
put(U, 'setup.a2.2', b + ttl('The tally of twenty children') + TX(400, 540, 'One cross for each child. The numbers here are an example.', 20, INK, 'middle', 600))

# ============ balanced-diet L3 spot.6: tray of buttermilk tumblers ============
U = 'sci.food.balanced-diet.L3'
b = R(60, 440, 680, 40, '#a8a290', 14, 4) + R(60, 470, 680, 16, '#8d949c', 6, 4) if False else R(60, 450, 680, 36, '#a8a290', 14, 4)
for i in range(4):
    x = 130 + i * 155
    b += P([(x - 52, 250), (x + 52, 250), (x + 40, 450), (x - 40, 450)], STEEL, 4) + P([(x - 40, 260), (x - 28, 260), (x - 22, 440), (x - 32, 440)], W, 0, 'fill-opacity=".6"')
    b += E(x, 250, 52, 12, '#fffaf0', 4) + PA(f'M{x - 48},248 C{x - 44},225 {x - 20},215 {x - 10},230 C{x},210 {x + 30},215 {x + 40},235 C{x + 50},240 {x + 50},248 {x + 48},250', '#fffaf0', 3.5)
    for dx, dy in ((-28, 238), (-6, 230), (18, 236), (34, 244)): b += C(x + dx, dy, 3.5, '#fffaf0', 1.8)
    b += PA(f'M{x - 20},232 C{x - 10},205 {x + 5},200 {x + 14},212', 'none', 3, 'stroke="#3f8a3a"') + PA(f'M{x - 8},220 C{x},195 {x + 22},200 {x + 24},215', '#7cc060', 3, 'stroke="#3f8a3a"') + PA(f'M{x - 2},212 C{x + 6},192 {x + 28},194 {x + 22},210', '#5fae4a', 3)
put(U, 'spot.6', b + lab(400, 540, 'Steel tumblers of frothy buttermilk, coriander on top') + ttl('A tray for guests'))

# ============ circuits L4 a4.0: torch under paper sheets in a dim room ============
U = 'sci.electricity.circuits.L4'
b = '<rect width="800" height="600" fill="#3a3f57"/>' + table(440, 0, 800, '#6b5a44')
b += R(210, 410, 380, 30, '#2c3350', 8, 4) + R(220, 396, 70, 14, '#5a6684', 4, 3) + C(255, 403, 8, '#fffbe0', 2)
b += f'<ellipse cx="255" cy="395" rx="60" ry="14" fill="#fff7c2" fill-opacity=".25"/>'
for i in range(6):
    y = 380 - i * 9; b += P([(190 + i * 2, y), (420 + i * 2, y), (440 + i * 2, y - 12), (210 + i * 2, y - 12)], W, 3, 'fill-opacity=".92"')
b += TX(420, 520, 'Phone torch face up, thin white sheets laid on it one at a time', 21, W, 'middle', 600, False) + TX(400, 558, 'Count the sheets that hide the glow', 21, W, 'middle', 600, False)
b += TX(560, 270, 'Stack of sheets', 21, W, 'start', 600, False) + arr([(555, 270), (440, 330)], W, 3) + TX(110, 330, 'Torch', 21, W, 'middle', 600, False) + arr([(130, 345), (212, 395)], W, 3)
put(U, 'setup.a4.0', b + TX(400, 60, 'A dim room', 26, W, 'middle', 700, False))

# ============ current-and-resistance L5 a3.2: lead with two clips, 9 cm ============
U = 'sci.electricity.current-and-resistance.L5'
b = '<rect width="800" height="600" fill="#f3ead3"/>' + R(60, 440, 680, 44, '#f4e4a8', 4, 4)
sc = 52
for k in range(0, 13):
    x = 120 + k * sc; b += L([(x, 440), (x, 456 if k % 5 else 466)], INK, 2.5)
b += TX(120, 506, '0', 20, INK) + TX(120 + 9 * sc, 506, '9 cm', 20, INK) if False else TX(120, 508, '0', 20, INK) + TX(120 + 9 * sc, 508, '9', 20, INK) + TX(400, 540, 'centimetres', 20, INK)
b += R(110, 405, 12 * sc + 20, 16, '#4a4a55', 8, 4)
b += R(100, 380, 36, 48, RED, 6, 4) + R(120 + 9 * sc - 18, 380, 36, 48, '#2c3350', 6, 4)
b += L([(200, 280), (260, 280)], RED, 5) + R(260, 255, 70, 50, '#cfd6de', 6, 4) + R(330, 262, 70, 36, '#cfd6de', 6, 4) + R(398, 275, 8, 10, INK, 2, 2) if False else ''
b += R(230, 245, 110, 70, '#d0d6dd', 8, 4) + R(340, 258, 14, 44, '#8d949c', 3, 3) + TX(285, 292, 'cells', 20, INK, 'middle', 600, False)
b += L([(118, 380), (118, 280), (230, 280)], RED, 5) + L([(354, 280), (430, 280), (430, 298), (500, 298)], RED, 5)
b += C(520, 240, 50, '#fff3c0', 4, 'fill-opacity=".9"') + R(500, 285, 40, 26, '#8d949c', 4, 4) + PA('M500,252 C505,230 515,262 520,238 C525,262 535,230 540,252', 'none', 3, 'stroke="#c8a03a"')
b += L([(540, 298), (588, 298), (588, 380)], INK, 5)
b += lab(520, 170, 'Dimmer bulb') + lab(285, 225, 'Cells') + lab(52, 400, 'Clip 1') + lab(670, 372, 'Clip 2') + lab(300, 396, 'Pencil lead')
put(U, 'setup.a3.2', b + ttl('Clip 2 moved 9 centimetres along the lead'))

# ============ electrical-safety L2 spot.2: kites on wires ============
U = 'sci.electricity.electrical-safety.L2'
b = f'<rect width="800" height="600" fill="{SKY}"/>' + R(60, 150, 26, 450, '#8a6a4a', 4, 4) + R(714, 150, 26, 450, '#8a6a4a', 4, 4) + R(20, 160, 100, 14, '#8a6a4a', 4, 4) + R(680, 160, 100, 14, '#8a6a4a', 4, 4)
for ya, yb, s in ((167, 167, 40), (150, 175, 70), (176, 150, 60)):
    b += PA(f'M73,{ya} C250,{ya + s} 450,{yb - s + 30} 727,{yb}', 'none', 4)
b += PA('M73,168 C300,120 500,230 727,170', 'none', 3)
def kite(x, y, w, h, col, tail, rot=0, torn=False):
    s = f'<g transform="rotate({rot} {x} {y})">' + L([(x, y - h * .4), (x, y - 100)], INK, 2.5) + P([(x, y - h * .5), (x + w / 2, y - h * .1), (x, y + h * .5), (x - w / 2, y - h * .1)], col, 3.5)
    s += L([(x, y - h * .5), (x, y + h * .5)], INK, 2) + L([(x - w / 2, y - h * .1), (x + w / 2, y - h * .1)], INK, 2)
    if torn: s += P([(x + w * .1, y + h * .15), (x + w * .28, y + h * .0), (x + w * .22, y + h * .24)], SKY, 2.5)
    s += PA(f'M{x},{y + h * .5} C{x - 22},{y + h * .5 + 30} {x + 22},{y + h * .5 + 55} {x - 6},{y + h * .5 + tail}', 'none', 3)
    return s + '</g>'
b += kite(180, 330, 90, 110, '#e8593b', 70, -8, True) + kite(330, 310, 80, 100, YEL, 60, 6) + kite(480, 350, 94, 114, '#8a4fb3', 80, -4) + kite(620, 300, 84, 104, '#4aaf8a', 50, 10, True)
put(U, 'spot.2', b + ttl('Kites caught on wires') + TX(400, 575, 'Never touch a kite or a wire. Tell a grown-up.', 21, INK, 'middle', 600))

# ============ ecology biodiversity L4 spot.4: floating mat ============
U = 'sci.ecology.biodiversity.L4'
b = '<rect width="800" height="600" fill="#b9d89a"/>' + E(400, 320, 360, 220, '#8fc8e8', 5)
rn = random.Random(11)
for _ in range(210):
    a = rn.random() * 6.283; r = rn.random() ** .6
    x = 400 + 335 * r * math.cos(a); y = 320 + 200 * r * math.sin(a)
    if x < 205 and y > 330 and r < .98 and (x - 250) ** 2 / 90 ** 2 + (y - 430) ** 2 / 55 ** 2 < 1: continue
    b += E(x, y, rn.randint(20, 32), rn.randint(14, 22), rn.choice(['#4a9a3a', '#5fae4a', '#3f8a3a']), 2.5)
b += f'<ellipse cx="250" cy="430" rx="85" ry="48" fill="#8fc8e8" stroke="{INK}" stroke-width="3"/>' + PA('M200,430 C230,422 270,422 300,430', 'none', 2.5, 'stroke="#fff"')
b += lab(610, 565, 'A thick green mat of floating plants') + lab(110, 560, 'Open water') + arr([(150, 548), (205, 470)], INK, 3)
put(U, 'spot.4', b + ttl('A pond, seen from the bank') + TX(130, 570, 'Do not touch the water or the plants', 19, INK, 'start', 600) if False else b + ttl('A pond, seen from the bank'))

# ============ signs-of-life L3 spot.0: risen batter ============
U = 'sci.what-is-life.signs-of-life.L3'
b = table(460, 0, 800, '#d9b98a')
b += PA('M232,230 C225,170 330,120 400,120 C470,120 575,170 568,230Z', '#fff4d6', 4)
b += P([(220, 230), (580, 230), (558, 460), (242, 460)], STEEL, 4) + E(400, 230, 180, 24, '#fff4d6', 4) + P([(240, 245), (262, 245), (270, 445), (252, 445)], W, 0, 'fill-opacity=".55"')
b += R(196, 262, 26, 14, STEEL2, 6, 3) + R(578, 262, 26, 14, STEEL2, 6, 3) + L([(232, 322), (568, 322)], '#aab4c0', 2.5)
for x, y, r in ((300, 190, 7), (350, 150, 9), (420, 140, 7), (470, 170, 10), (520, 205, 6), (395, 190, 8), (330, 222, 5), (450, 218, 6), (370, 120, 4), (500, 150, 5)): b += C(x, y, r, '#fffaf0', 2.5)
b += lab(650, 130, 'Batter has risen') + lab(650, 156, 'above the rim') + arr([(620, 170), (545, 205)], INK, 3) + lab(150, 130, 'Tiny bubbles') + arr([(180, 140), (290, 185)], INK, 3)
b += lab(400, 520, 'Steel vessel of idli or dosa batter, after a night')
put(U, 'spot.0', b)

# ============ signs-of-life L3 spot.3: mouldy bread under a lens ============
U = 'sci.what-is-life.signs-of-life.L3'
b = table(470, 0, 800, '#d9b98a')
b += PA('M120,450 C95,330 150,310 190,305 C190,255 260,235 330,240 C400,235 470,255 470,305 C510,310 540,330 520,450Z', '#e6b667', 4) + PA('M140,435 C122,345 160,330 205,325 C205,285 260,265 330,268 C400,265 450,285 450,325 C490,330 510,350 500,435Z', '#fbe9c0', 0)
b += PA('M240,350 C250,320 300,310 330,330 C370,320 400,345 385,375 C370,400 300,410 260,395 C235,385 232,365 240,350Z', '#7fb069', 3.5)
rn = random.Random(3)
for _ in range(40): b += C(rn.randint(255, 375), rn.randint(335, 392), rn.randint(2, 5), rn.choice(['#a8d08d', '#5b8f4a', '#d8ecc8']), 0)
b += '<defs><clipPath id="lens"><circle cx="560" cy="270" r="115"/></clipPath></defs>' + C(560, 270, 120, '#cfe9f6', 5) + '<g clip-path="url(#lens)">' + C(560, 270, 115, '#fbe9c0', 0)
b += PA('M470,240 C500,180 600,170 640,210 C690,230 680,320 620,350 C560,380 490,350 470,300Z', '#7fb069', 3.5)
for _ in range(220):
    a = rn.random() * 6.283; r = rn.random() ** .5 * 80; x = 570 + r * math.cos(a) * 1.0; y = 270 + r * math.sin(a) * .8
    b += L([(x, y), (x + rn.randint(-5, 5), y - rn.randint(6, 13))], rn.choice(['#e4f1d6', '#4c8a3a', '#a8d08d']), 2)
b += '</g>' + C(560, 270, 120, 'none', 8, 'stroke="#6a4a2a"') + C(560, 270, 120, 'none', 4) + P([(645, 358), (690, 405), (740, 480), (720, 492), (668, 420), (630, 372)], '#6a4a2a', 4)
b += lab(250, 195, 'Slice of bread') if False else lab(250, 200, 'Old bread')
b += lab(310, 540, 'A fuzzy green patch: mould, a living fungus') + lab(580, 120, 'Magnifying glass')
put(U, 'spot.3', b)

# ============ natural-selection L4 spot.1: brinjals ============
U = 'sci.evolution.natural-selection.L4'
b = R(30, 440, 740, 150, '#a97b47', 6, 4) + L([(30, 500), (770, 500)], '#8a6335', 3)
def brinjal(x, y, l, w, rot, col='#5b2a7a'):
    return (f'<g transform="translate({x} {y}) rotate({rot})">' + PA(f'M{-l / 2},0 C{-l / 2},{-w} {l / 4},{-w * 1.1} {l / 2},{-w * .35} C{l / 2 + 4},{w * .2} {l / 4},{w} {-l / 4},{w} C{-l / 2 + 4},{w} {-l / 2},{w * .5} {-l / 2},0Z', col, 3.5)
            + PA(f'M{-l / 2 - 3},{-w * .45} C{-l / 2 - 14},{-w * .9} {-l / 2 + 8},{-w * 1.1} {-l / 2 + 12},{-w * .6} L{-l / 2 + 10},{w * .55} C{-l / 2 - 8},{w * .8} {-l / 2 - 8},{w * .2} {-l / 2 - 3},{-w * .45}Z', '#4aa03a', 3) + '</g>')
heap = [(150, 430, 150, 50, -8), (300, 440, 120, 44, 6), (430, 425, 190, 56, -4), (200, 375, 120, 42, 14), (330, 380, 170, 52, -10), (470, 360, 110, 40, 10), (260, 325, 140, 48, -6), (390, 315, 120, 42, 8), (130, 340, 100, 36, -12)]
for x, y, l, w, r in heap: b += brinjal(x, y, l, w, r, ['#5b2a7a', '#6a3a8a', '#4f2470'][(int(x) // 10) % 3])
b += PA('M545,470 C545,540 705,540 705,470Z', '#c99a64', 4) + E(625, 470, 80, 18, '#a97b47', 4)
for x in (575, 600, 625, 650, 675): b += L([(x, 482), (x - 4, 520)], '#8a6335', 2.5)
b += brinjal(630, 455, 130, 42, -6, '#6a3a8a') if False else brinjal(625, 452, 120, 38, -4, '#6a3a8a')
b += lab(300, 275, 'A heap of brinjals: no two the same size') if False else lab(300, 255, 'A heap of brinjals, none quite alike')
b += lab(630, 580, 'One set apart') + arr([(640, 560), (632, 480)], INK, 3) if False else lab(625, 570, 'One kept apart, in a basket')
put(U, 'spot.1', b)

# ============ clouds-and-rain L3 a3.1: sky with three cloud types ============
U = 'sci.weather.clouds-and-rain.L3'
b = '<rect width="800" height="600" fill="#8fc8ea"/><rect y="540" width="800" height="60" fill="#9ad07a"/>' + L([(0, 540), (800, 540)], INK, 4)
b += PA('M60,130 C140,95 250,110 330,95', 'none', 5, 'stroke="#ffffff"') + PA('M110,160 C190,130 270,150 360,125', 'none', 4, 'stroke="#ffffff"') + PA('M180,100 C230,84 290,92 350,70', 'none', 3, 'stroke="#ffffff"') + PA('M60,190 C120,170 190,184 240,166', 'none', 3, 'stroke="#ffffff"')
b += PA('M455,170 C440,150 470,120 500,135 C510,100 560,95 580,125 C610,105 660,125 650,160 C690,165 695,205 650,210 L470,210 C440,205 435,180 455,170Z', W, 4.5)
b += PA('M470,210 L650,210', 'none', 4)
b += PA('M60,320 L740,320 L740,380 L60,380Z', '#c4ccd6', 4.5) + PA('M110,395 L690,395 L690,430 L110,430Z', '#d3d9e1', 4.5) if False else R(60, 300, 680, 62, '#c4ccd6', 20, 4.5) + R(120, 378, 560, 40, '#d3d9e1', 16, 4.5)
b += lab(190, 225, 'wisps (cirrus)') + lab(560, 245, 'heaps (cumulus)') + lab(400, 345, 'sheets (stratus)', 'middle')
b += lab(400, 580, 'High wisps, a lumpy heap, a grey flat sheet') if False else ''
put(U, 'setup.a3.1', b + ttl('Three kinds of cloud'))

# ============ wind-and-air L5 a2.1: page with the working ============
U = 'sci.weather.wind-and-air.L5'
b = R(110, 60, 580, 490, PAPER, 8, 4)
for y in range(130, 530, 40): b += L([(130, y), (670, y)], '#cde3f0', 2)
b += L([(170, 60), (170, 550)], '#e8a0a0', 2.5)
b += TX(190, 112, 'My room (an example)', 26, INK, 'start', 700, False)
b += TX(190, 190, 'length  4 m', 28, INK, 'start', 600, False) + TX(190, 232, 'width   3 m', 28, INK, 'start', 600, False) + TX(190, 274, 'height  3 m', 28, INK, 'start', 600, False)
b += L([(190, 292), (500, 292)], INK, 3) + TX(190, 340, '4 × 3 × 3 = 36 cubic metres', 28, INK, 'start', 700, False)
b += TX(190, 410, 'Air weighs about 1.2 kg', 26, INK, 'start', 600, False) + TX(190, 444, 'in each cubic metre', 26, INK, 'start', 600, False)
b += TX(190, 505, '36 × 1.2 = 43.2 kg of air', 28, '#c0392b', 'start', 700, False)
put(U, 'setup.a2.1', b)

# ============ bits for the lines still missing ============
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')

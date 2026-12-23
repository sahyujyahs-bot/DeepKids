"""Code-drawn set-up and 'spot it' pictures (batch h631): simple objects, plans and set-ups, flat house look.
python3 app/build/drawings_py/map_h631.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

RED, ORG, YEL, BLUE, GREEN, PURPLE = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#8a4fb3'
STEEL, PAPER, WOOD, SKY, CREAM, BROWN, PINK = '#c9d1da', '#fffdf5', '#c9a36a', '#bfe3f5', '#fff6e0', '#a0693a', '#e88aa0'
out = {}
def put(uid, key, body, ttl=None, sub=None):
    if ttl: body += text(400, 42, ttl, 't')
    if sub: body += text(400, 580, sub, 's')
    out[f'{uid}__{key}'] = wrap(body)
def _st(sw, extra):
    """one style attribute from a stroke width and an extra string that may hold its own style"""
    css = f'stroke-width:{sw}' if sw else ''
    m = re.search(r'style="([^"]*)"', extra or '')
    if m: css = (css + ';' if css else '') + m.group(1); extra = extra.replace(m.group(0), '')
    return (f'style="{css}" ' if css else '') + (extra or '')
def R(x, y, w, h, f, rx=0, sw=None, extra=''):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {_st(sw, extra)}/>'
def C(x, y, r, f, sw=None, extra=''):
    return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" {_st(sw, extra)}/>'
def E(x, y, rx, ry, f, rot=0, sw=None, extra=''):
    return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})" {_st(sw, extra)}/>'
def P(ps, f, sw=None, extra=''):
    return f'<polygon class="o" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" {_st(sw, extra)}/>'
def L(x1, y1, x2, y2, w=4, col=INK, dash=None, cap='round'):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def PL(ps, w=4, col=INK, dash=None, f='none'):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def D(d, f='none', w=4, col=INK, dash=None):
    return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def AR(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); Ln = 14 + w
    h = [(x2, y2), (x2 - Ln * math.cos(a - .45), y2 - Ln * math.sin(a - .45)), (x2 - Ln * math.cos(a + .45), y2 - Ln * math.sin(a + .45))]
    return L(x1, y1, x2 - Ln * .6 * math.cos(a), y2 - Ln * .6 * math.sin(a), w, col) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def sun(x, y, r=34):
    rays = ''.join(L(x + math.cos(a) * (r + 10), y + math.sin(a) * (r + 10), x + math.cos(a) * (r + 28), y + math.sin(a) * (r + 28), 6, '#f2a516') for a in [k * math.pi / 6 for k in range(12)])
    return rays + C(x, y, r, '#ffd84a')
def cloud(x, y, s=1, f='#cfd5de'):
    return f'<g transform="translate({x} {y}) scale({s})">' + E(-34, 8, 36, 24, f) + E(8, -8, 44, 34, f) + E(46, 10, 34, 22, f) + R(-40, 4, 100, 30, f, 0, 0, 'style="stroke:none"') + '</g>'
def cell(x, y, w=110, h=44, horiz=True):
    return R(x, y, w, h, '#4aa3df', 8) + R(x + w, y + h / 2 - 9, 12, 18, STEEL, 3) + R(x + 8, y, 22, h, '#f6c744', 0, 3) + T(x + w / 2 + 10, y + h / 2 + 7, '+', 's')
def bulb(x, y, r=30, glow=None):
    g = ''
    if glow:
        g = ''.join(L(x + math.cos(a) * (r + 10), y - 6 + math.sin(a) * (r + 10), x + math.cos(a) * (r + 26), y - 6 + math.sin(a) * (r + 26), 5, '#f2a516') for a in [k * math.pi / 5 + math.pi for k in range(6)])
    return g + C(x, y - 6, r, glow or '#e9f0f5') + R(x - 14, y + r - 10, 28, 22, STEEL, 4) + PL([(x - 8, y + 10), (x - 5, y - 8), (x, y), (x + 5, y - 8), (x + 8, y + 10)], 3)
def shirt(x, y, f, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + P([(-26, 0), (-16, -6), (-8, 0), (8, 0), (16, -6), (26, 0), (36, 26), (24, 32), (16, 20), (16, 70), (-16, 70), (-16, 20), (-24, 32), (-36, 26)], f) + '</g>'
def letters(x, y, s, w, col=INK, size=22):
    return ''.join(f'<text x="{x + i * w}" y="{y}" text-anchor="middle" style="font:700 {size}px monospace;fill:{col}">{c}</text>' for i, c in enumerate(s))

def ring(x, y, rx, ry, col, w): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def paper(x=70, y=80, w=660, h=450): return R(x, y, w, h, PAPER, 6)
def sym_bulb(x, y, r=30): return C(x, y, r, '#fff', 4) + L(x - 21, y - 21, x + 21, y + 21, 4) + L(x + 21, y - 21, x - 21, y + 21, 4)
def waves(x, y, h, col=ORG, n=1):
    return D(f'M{x} {y} C{x - 16} {y - h * .25} {x + 16} {y - h * .4} {x} {y - h * .6} C{x - 16} {y - h * .75} {x + 16} {y - h * .9} {x} {y - h}', w=6, col=col)
def line_clothes(x0, x1, y, cols, wet=False):
    s = L(x0, y, x1, y, 5)
    n = len(cols); step = (x1 - x0) / (n + 1)
    for i, c in enumerate(cols):
        s += shirt(x0 + step * (i + 1), y + 2, c, .9)
    return s
def shirt(x, y, f, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + P([(-26, 0), (-16, -4), (-8, 2), (8, 2), (16, -4), (26, 0), (38, 28), (26, 34), (18, 22), (18, 78), (-18, 78), (-18, 22), (-26, 34), (-38, 28)], f) + '</g>'

# ============ circuits L4 ============
U = 'sci.electricity.circuits.L4'
b = paper() + PL([(190, 410), (190, 180), (330, 180)], 5) + PL([(430, 180), (620, 180), (620, 265)], 5) + PL([(620, 335), (620, 410), (190, 410)], 5)
b += C(330, 180, 8, INK) + C(430, 180, 8, INK) + L(334, 176, 420, 140, 5) + T(380, 122, 'switch')
b += R(150, 270, 80, 60, PAPER, 0, 0, 'style="stroke:none"') + L(160, 286, 220, 286, 5) + L(175, 316, 205, 316, 12) + T(110, 305, 'cell')
b += sym_bulb(620, 300) + T(690, 306, 'bulb') + AR(300, 410, 440, 410, RED, 6) + AR(620, 375, 620, 398, RED, 5)
put(U, 'setup.a1.2', b, 'Draw the loop, name each part', 'a plan on paper: the arrow goes round the loop')

b = paper() + PL([(170, 430), (170, 175), (330, 175)], 5) + PL([(430, 175), (630, 175), (630, 265)], 5) + PL([(630, 335), (630, 430), (170, 430)], 5)
b += C(330, 175, 8, INK) + C(430, 175, 8, INK) + L(334, 171, 420, 135, 5) + T(380, 118, 'switch gap')
b += R(130, 245, 80, 160, PAPER, 0, 0, 'style="stroke:none"')
for cy in (270, 340):
    b += L(140, cy, 200, cy, 5) + L(155, cy + 26, 185, cy + 26, 12)
b += T(100, 460, 'two cells') + sym_bulb(630, 300) + T(630, 362, 'bulb')
b += AR(260, 430, 400, 430, RED, 6) + AR(630, 372, 630, 400, RED, 5) + AR(480, 175, 570, 175, RED, 6) + AR(170, 245, 170, 208, RED, 5)
put(U, 'setup.p1.0', b, 'A plan for the lamp', 'arrows show the way round')

b = R(30, 110, 740, 420, '#e8d9b5', 10)
def topcell(x, y):
    return R(x, y, 150, 56, BLUE, 12) + R(x + 150, y + 19, 14, 18, STEEL, 3) + R(x + 8, y, 26, 56, YEL, 0, 3) + T(x + 85, y + 36, 'cell')
def topbulb(x, y):
    g = ''.join(L(x + math.cos(a) * 44, y + math.sin(a) * 44, x + math.cos(a) * 62, y + math.sin(a) * 62, 6, '#f2a516') for a in [k * math.pi / 6 for k in range(12)])
    return g + C(x, y, 34, '#f9b25a') + C(x, y, 12, '#e9f0f5', 3)
b += PL([(150, 296), (150, 440), (680, 440)], 12, '#aab4c0') + PL([(214, 296), (214, 250)], 0)
b += PL([(520, 290), (460, 290)], 0)
b += topcell(70, 240) + topcell(240, 240)
b += PL([(404, 268), (480, 268)], 12, '#aab4c0') + PL([(514, 268), (574, 268)], 12, '#aab4c0') + PL([(640, 268), (680, 268), (680, 440)], 12, '#aab4c0')
b += topbulb(497, 268) + topbulb(606, 268) + T(497, 340, 'bulb') + T(606, 205, 'bulb') + T(400, 490, 'foil strips close the loop')
put(U, 'setup.ch1.0', b, 'Dim setting: both bulbs glow dull orange')

# ============ energy ============
U = 'sci.energy.energy-around-us.L4'
b = R(100, 70, 600, 480, '#f3ead2', 14)
b += R(300, 330, 200, 150, '#d9d2c0', 18) + R(358, 395, 14, 34, INK, 4) + R(428, 395, 14, 34, INK, 4)
b += R(340, 300, 120, 110, '#f5f5f5', 16) + R(375, 283, 20, 20, STEEL, 3) + R(405, 283, 20, 20, STEEL, 3) + D('M400 410 C400 470 520 450 520 520', w=9)
b += waves(360, 275, 160) + waves(400, 262, 170) + waves(440, 275, 160) + T(560, 180, 'faint warmth', 's', 'start') + AR(556, 190, 475, 215, INK, 3)
put(U, 'spot.5', b, 'A charger at the wall socket', 'warm waves rise from it')

U = 'sci.energy.energy-around-us.L5'
def balcony_line(sunny=True):
    b = R(40, 440, 720, 50, '#b7b0a3', 4) + R(40, 490, 720, 70, '#d4cdbf', 0)
    b += R(60, 170, 14, 280, '#b7b0a3', 3) + R(726, 170, 14, 280, '#b7b0a3', 3) + L(67, 190, 733, 190, 6, '#7a7468')
    return b
b = balcony_line() + sun(150, 100, 32)
for i, (x, c) in enumerate(((190, '#e8593b'), (300, '#4aa3df'), (410, '#f6c744'), (520, '#8a4fb3'), (630, '#5fae4a'))):
    b += f'<g transform="rotate({-5 if i % 2 else 5} {x} 190)">' + shirt(x, 190, c, 1.15) + '</g>'
b += D('M440 90 C500 70 520 110 580 90 C620 78 650 100 690 88', w=5, col='#7ab0d4') + D('M470 125 C520 108 540 140 600 124', w=5, col='#7ab0d4')
put(U, 'spot.1', b, 'Washing on a balcony line', 'sunshine and a breeze')

U = 'sci.energy.laws-of-energy.L5'
b = R(0, 90, 400, 420, '#cfeaf8', 0, 0, 'style="stroke:none"') + R(400, 90, 400, 420, '#c3c9d3', 0, 0, 'style="stroke:none"') + L(400, 90, 400, 510, 5)
b += sun(110, 160, 30) + cloud(500, 160, 1.2) + cloud(660, 200, 1.0, '#aeb5c0')
for k, x in enumerate((540, 620, 700)): b += L(x, 230, x - 12, 262, 4, '#4a7aa8')
for k, x in enumerate((570, 650, 740)): b += L(x, 250, x - 12, 282, 4, '#4a7aa8')
b += L(40, 330, 360, 330, 5) + L(440, 330, 760, 330, 5)
for i, x in enumerate((100, 200, 300)): b += shirt(x, 332, ('#e8593b', '#f6c744', '#4aa3df')[i], .9)
for i, x in enumerate((500, 600, 700)): b += shirt(x, 332, ('#a85a4a', '#7a8fb0', '#8a7a4a')[i], .9)
b += T(200, 470, 'dry, hot day') + T(600, 470, 'monsoon')
put(U, 'spot.3', b, 'The same washing line twice', 'which dries faster?')

# ============ energy: idli cooker, kelvin ladder, vehicles ============
U = 'sci.energy.heat-moves.L4'
b = R(40, 80, 720, 440, '#f3ead2', 8) + R(40, 80, 720, 40, '#e4dcc4', 0) + T(120, 108, 'ceiling', 's') + R(40, 480, 720, 40, '#b7b0a3', 0)
b += R(230, 470, 340, 20, '#8c93a6', 6)
b += P([(290, 470), (310, 340), (490, 340), (510, 470)], STEEL) + R(300, 330, 200, 16, '#aab4c0', 6) + P([(300, 330), (320, 290), (480, 290), (500, 330)], '#dfe5ea') + C(400, 280, 12, INK)
b += R(260, 405, 20, 12, INK, 5) + R(520, 405, 20, 12, INK, 5)
b += D('M360 268 C330 230 390 210 360 170 C340 145 380 135 360 120', w=7, col='#ffffff') + D('M440 268 C410 235 470 215 440 175 C420 150 460 138 440 122', w=7, col='#ffffff')
b += D('M400 262 C380 225 430 205 400 165', w=7, col='#ffffff')
b += T(580, 250, 'steam rises', 's', 'start') + AR(575, 255, 470, 210, INK, 3)
put(U, 'spot.0', b, 'An idli cooker in the kitchen', 'the steam drifts up to the ceiling')

U = 'sci.energy.laws-of-energy.L5'
put(U, 'setup.a5.0', R(300, 100, 200, 400, PAPER, 4) + R(300, 478, 200, 22, INK) + T(400, 534, '0 kelvin') + AR(400, 455, 400, 130, RED, 6)
      + T(400, 85, 'and it goes on up', 's') + T(640, 300, 'the floor is the', 's') + T(640, 328, 'bottom line', 's') + AR(585, 345, 510, 480, INK, 3), 'The kelvin ladder')

U = 'sci.energy.vehicles-and-fuels.L2'
rows = ['walker', 'cycle', 'two-wheeler', 'auto', 'car', 'bus', 'lorry', 'animal cart', 'other']
b = paper(70, 70, 660, 480) + L(70, 112, 730, 112, 4) + L(300, 70, 300, 550, 3) + L(630, 70, 630, 550, 3) + T(185, 100, 'what', 's') + T(465, 100, 'marks', 's') + T(680, 100, 'total', 's')
for i, n in enumerate(rows):
    y = 112 + 48 * (i + 1)
    b += L(70, y, 730, y, 2.5) + T(80, y - 16, n, 's', 'start')
put(U, 'setup.a2.2', b + T(400, 575, 'make a mark for each one; then add up each row', 's'), None)

U = 'sci.energy.vehicles-and-fuels.L2'
b = R(30, 440, 740, 100, '#e4dcc4', 0, 4) + R(200, 300, 280, 100, '#e8c07a', 8) + R(200, 300, 280, 22, '#d6a85a', 4)
for i in range(10): b += C(220 + i * 24, 360, 10, '#d8d8d8', 3)
for wx in (250, 430): b += C(wx, 412, 28, '#aab4c0', 5) + C(wx, 412, 10, INK)
b += L(470, 300, 470, 150, 6) + P([(470, 150), (470, 295), (590, 295)], '#fffdf5')
b += AR(40, 200, 140, 200, '#7ab0d4', 6) + AR(40, 240, 140, 240, '#7ab0d4', 6) + T(95, 170, 'a puff of breath', 's') + T(340, 495, '10 coins in a row', 's')
put(U, 'setup.ch1.1', b, 'A cart with a paper sail', 'the sail stands up at the front')

# ============ swachh bharat ============
def glass(x, y, fill, level=.8, w=110, h=170, extra=''):
    top = y + h * (1 - level)
    return (f'<path d="M{x - w / 2} {y} L{x - w / 2 + 12} {y + h} L{x + w / 2 - 12} {y + h} L{x + w / 2} {y} Z" fill="#eef6fa" stroke="none"/>'
            f'<path d="M{x - w / 2 + 2} {top} L{x - w / 2 + 12} {y + h} L{x + w / 2 - 12} {y + h} L{x + w / 2 - 2} {top} Z" fill="{fill}" stroke="none"/>'
            f'<path class="o n" d="M{x - w / 2} {y} L{x - w / 2 + 12} {y + h} L{x + w / 2 - 12} {y + h} L{x + w / 2} {y}"/>' + extra)
U = 'sci.environment.swachh-bharat.L3'
b = R(0, 440, 800, 160, '#d8c8a2', 0, 0, 'style="stroke:none"') + L(0, 440, 800, 440, 5)
b += glass(250, 250, '#b8a37a', .85) + glass(550, 250, '#dff1fa', .85)
b += T(250, 490, 'water from the bowl') + T(550, 490, 'clean tap water') + L(210, 290, 215, 300, 0)
for dx, dy in ((-22, 20), (10, 40), (-6, 80), (24, 70), (-28, 100)): b += C(250 + dx, 250 + 40 + dy - 20, 4, '#8a7550', 0)
put(U, 'setup.a3.2', b, 'Compare the two glasses', 'one has carried the dirt of the tray')

b = R(0, 480, 800, 120, '#d8c8a2', 0, 0, 'style="stroke:none"') + L(0, 480, 800, 480, 5)
b += L(130, 90, 600, 90, 9) + L(180, 90, 180, 480, 0)
b += L(300, 90, 300, 135, 4) + R(250, 135, 100, 200, '#dff1fa', 26) + R(280, 112, 40, 24, '#4aa3df', 4) + R(252, 240, 96, 93, '#bfe3f5', 22, 0, 'style="stroke:none"') + R(250, 135, 100, 200, 'none', 26)
b += C(250, 300, 4, INK, 0) + C(250, 320, 4, INK, 0)
b += D('M246 300 C226 340 232 380 244 420', w=4, col='#4aa3df')
b += E(270, 440, 110, 22, '#8c93a6') + P([(160, 440), (380, 440), (360, 500), (180, 500)], '#b9c1cc') + E(270, 440, 110, 22, '#eaf6fc', 0, 3)
b += L(500, 90, 500, 250, 4) + R(470, 250, 62, 40, '#f2e0a0', 10) + T(500, 330, 'soap on a string', 's')
b += T(410, 190, 'bottle with', 's', 'start') + T(410, 216, 'small holes', 's', 'start') + T(270, 540, 'bowl or bucket')
put(U, 'setup.ch3.0', b, 'A hand-wash station', 'the soap is tied close by')

# ============ levels of life: 10x10 grid ============
U = 'sci.ecology.levels-of-life.L4'
b = R(150, 70, 500, 500, PAPER, 6)
for r in range(10):
    for c in range(10):
        col = '#8fd07a' if r < 4 else '#fffdf5'
        b += f'<rect x="{170 + c * 46}" y="{90 + r * 46}" width="46" height="46" fill="{col}" stroke="#7a86a8" stroke-width="2"/>'
b += R(170, 90, 460, 460, 'none', 0) + T(400, 40, 'All the weight of life on Earth', 't') + AR(690, 130, 640, 130, INK, 3) + T(700, 125, 'first', 's', 'start') + T(700, 150, 'rows', 's', 'start') + T(700, 175, 'coloured', 's', 'start') + T(700, 200, 'green', 's', 'start')
put(U, 'setup.a2.0', b)

# ============ fossils: two strips taped, ruler ============
U = 'sci.evolution.fossils-and-extinction.L5'
b = R(0, 150, 800, 450, '#d8c8a2', 0, 0, 'style="stroke:none"') + L(0, 150, 800, 150, 4)
b += T(400, 120, 'taped end to end', 's') + R(60, 240, 340, 70, PAPER, 2) + R(380, 240, 360, 70, PAPER, 2) + R(360, 230, 60, 90, '#f2e3a8', 3)
b += T(210, 224, 'strip 1', 's') + T(570, 224, 'strip 2', 's')
b += R(80, 380, 600, 56, '#f6c744', 4)
for i in range(31): b += L(90 + i * 19.5, 380, 90 + i * 19.5, 380 + (28 if i % 5 == 0 else 15), 3)
b += T(390, 490, 'a ruler lies along them', 's')
put(U, 'setup.a2.0', b, 'One long strip on the floor', 'at least 55 centimetres')

# ============ forces: torch and wall ============
U = 'sci.forces.fields.L4'
b = R(380, 110, 30, 380, '#d8c8a2', 0, 4) + R(366, 170, 14, 260, '#fffdf5', 0, 3)
cy = 300
b += P([(190, cy - 16), (366, cy - 42), (366, cy + 42), (190, cy + 16)], '#fff3b0', 0, 'style="stroke:none;opacity:.85"')
b += R(90, 275, 100, 50, '#4aa3df', 10) + R(190, 270, 14, 60, STEEL, 3) + R(120, 262, 20, 14, INK, 3)
b += L(204, 400, 366, 400, 4) + L(204, 390, 204, 410, 4) + L(366, 390, 366, 410, 4) + T(285, 440, '1 metre') + T(150, 225, 'torch', 's') + T(395, 140, 'wall', 's', 'middle')
b += R(520, 150, 230, 230, PAPER, 4)
for k in range(1, 8): b += L(520 + k * 230 / 8, 150, 520 + k * 230 / 8, 380, 1.5, '#7a86a8') + L(520, 150 + k * 230 / 8, 750, 150 + k * 230 / 8, 1.5, '#7a86a8')
b += C(635, 265, 48, '#fff3b0', 4, 'fill-opacity=".9"') + T(635, 120, 'squared paper', 's') + T(635, 420, 'the round bright patch', 's')
b += AR(420, 300, 505, 280, INK, 3)
put(U, 'setup.a3.0', b, 'A round bright patch on the squares', 'draw the patch')

# ============ forces: stretching / springs ============
U = 'sci.forces.stretching-springs.L5'
def cellbox(i, inner, name):
    cx, cy = 150 + (i % 3) * 250, 180 + (i // 3) * 190
    return R(cx - 105, cy - 70, 210, 170, '#fffdf5', 12) + f'<g transform="translate({cx} {cy}) scale(1.6)">{inner}</g>' + T(cx, cy + 88, name, 's')
sponge = R(-28, -16, 56, 36, '#f6e05a', 8) + ''.join(C(-18 + (i * 13) % 36, -6 + (i * 7) % 20, 3.5, '#d9b83a', 0) for i in range(6))
band = ring(0, 0, 30, 15, '#e8593b', 6)
elastic = ring(0, 0, 24, 18, '#8a4fb3', 9)
ruler = R(-40, -11, 80, 22, 'rgba(160,215,240,.85)', 3) + ''.join(L(-34 + i * 8.5, -11, -34 + i * 8.5, -11 + (9 if i % 2 else 6), 1.5) for i in range(9))
pen = R(-38, -8, 60, 16, '#4aa3df', 6) + P([(22, -8), (36, 0), (22, 8)], '#eeeeee', 3) + R(-38, -8, 16, 16, INK, 4)
spoon = E(26, 0, 17, 11, STEEL, 0, 3) + R(-40, -4, 66, 8, STEEL, 3)
b = ''
for i, (it, n) in enumerate(((sponge, 'sponge'), (band, 'rubber band'), (elastic, 'hair elastic'), (ruler, 'plastic ruler'), (pen, 'pen'), (spoon, 'steel spoon'))):
    b += cellbox(i, it, n)
put(U, 'setup.a1.1', b, 'Six things to squeeze, stretch or bend', 'try each one in turn')
b = ''

# ============ genetics ============
U = 'sci.genetics.mutations.L5'
rn = random.Random(11)
b = R(120, 90, 560, 430, '#fffdf5', 6)
pos = []
while len(pos) < 20:
    x, y = rn.randint(160, 640), rn.randint(130, 480)
    if all((x - px) ** 2 + (y - py) ** 2 > 52 ** 2 for px, py in pos): pos.append((x, y))
for i, (x, y) in enumerate(pos):
    ang = rn.randint(0, 180)
    b += E(x, y, 17, 8, '#f3f0e6' if i < 10 else '#2b2a33', ang, 3)
b += T(400, 560, '10 white rice grains and 10 black urad grains', 's')
put(U, 'setup.a1.0', b, 'Grains on a white cloth')

U = 'sci.frontiers.gene-editing.L4'
def strip(x, y, s, w=34, col='#fffdf5', hl=()):
    b = R(x - 20, y - 26, len(s) * w + 8, 52, col, 3)
    for i, ch in enumerate(s): b += f'<text x="{x + i * w + 14}" y="{y + 9}" text-anchor="middle" style="font:700 26px monospace;fill:#1f2440">{ch}</text>'
    return b
b = T(400, 95, 'A letter dropped', 's') + strip(150, 150, 'ATGCCA', 40) + R(398, 124, 12, 52, '#fffdf5', 0, 3) + strip(410, 150, 'TTGAC', 40)
b = T(400, 95, 'One letter dropped: the gap is closed', 's') + strip(190, 140, 'ATGCCA') + strip(400, 140, 'TTGAC')
b = T(400, 100, 'Repair 1: a letter dropped, the strip taped shut', 's') + strip(200, 160, 'ATGCCTTGAC', 40)
b += T(400, 300, 'Repair 2: a new piece taped in', 's') + strip(120, 360, 'ATGCC', 40) + strip(330, 360, 'GGAT', 40, '#bfe3f5') + strip(500, 360, 'TTGAC', 40)
b += R(318, 328, 24, 70, 'rgba(240,220,150,.75)', 3) + R(488, 328, 24, 70, 'rgba(240,220,150,.75)', 3) + R(300, 160 - 36, 20, 72, 'rgba(240,220,150,.75)', 3)
b += T(400, 460, 'blue: the new piece', 's')
put(U, 'setup.a3.2', b, 'Two repaired strips', 'letters here are only an example')

# ============ habitats: two plates with ice and a table of times ============
U = 'sci.habitats.habitats.L4'
def plate(x, y, ice):
    b = E(x, y + 8, 120, 34, '#d9dde3') + E(x, y, 120, 34, '#f4f6f8')
    if ice: b += R(x - ice / 2, y - ice * .55, ice, ice * .7, '#dff2fb', 8, 3) + L(x - ice / 2 + 8, y - ice * .45, x - ice / 2 + 8 + ice * .3, y - ice * .45, 3, '#fff')
    return b
b = plate(210, 190, 70) + plate(590, 190, 26) + T(210, 270, 'open sun') + T(590, 270, 'cool corner')
b += R(110, 330, 580, 190, PAPER, 6) + L(110, 380, 690, 380, 3) + L(400, 330, 400, 520, 3)
b += T(255, 366, 'plate', 's') + T(545, 366, 'time the ice lasts', 's')
for i, n in enumerate(('open sun', 'cool corner')):
    y = 380 + 70 * (i + 1)
    b += T(255, y - 26, n, 's') + L(110, y, 690, y, 3)
put(U, 'setup.ch1.2', b, 'Which ice cube lasts longer?', 'write the time for each plate')

# ============ light ============
U = 'sci.light.colour.L4'
b = R(200, 280, 400, 270, '#2a2f45', 26) + R(220, 300, 360, 230, '#ffffff', 10)
b += R(220, 300, 360, 230, '#e9eef6', 10)
b += C(400, 270, 150, 'rgba(255,255,255,.0)', 0, 'style="stroke:none"')
b = R(120, 100, 270, 450, '#2a2f45', 34) + R(140, 135, 230, 380, '#f2f4f8', 10) + C(255, 118, 5, '#6a708a', 0)
b += R(160, 160, 190, 24, '#cfd6e6', 6, 0) + R(160, 200, 120, 24, '#cfd6e6', 6, 0) + R(160, 240, 190, 120, '#dfe8f5', 10, 0)
b += '<defs><clipPath id="mag"><circle cx="265" cy="350" r="92"/></clipPath></defs><circle cx="265" cy="350" r="92" fill="#ffffff"/><g clip-path="url(#mag)">'
x, i = 160, 0
while x < 380:
    b += f'<rect x="{x}" y="250" width="16" height="200" fill="{["#e8353b", "#2fbf4a", "#2f5fe8"][i % 3]}"/>'
    x += 16; i += 1
b += '</g>' + f'<circle cx="265" cy="350" r="92" fill="none" stroke="{INK}" stroke-width="9"/>' + L(330, 415, 440, 525, 18) + L(330, 415, 440, 525, 9, '#c98a4a')
b += T(580, 280, 'tiny stripes:', 's') + T(580, 308, 'red, green, blue', 's') + AR(520, 320, 372, 345, INK, 3)
put(U, 'spot.0', b, 'A phone screen through a magnifying glass')

U = 'sci.light.light-in-space.L4'
b = R(0, 380, 800, 220, '#6e7280', 0, 0, 'style="stroke:none"') + L(0, 380, 800, 380, 4) + L(0, 560, 800, 560, 4)
b = R(0, 0, 800, 600, '#243060', 0, 0, 'style="stroke:none"') + R(0, 380, 800, 220, '#5a5f70', 0, 0, 'style="stroke:none"') + L(0, 380, 800, 380, 4)
for x in (160, 400, 640):
    b += f'<ellipse cx="{x}" cy="470" rx="110" ry="34" fill="#ffe27a" fill-opacity=".5" style="stroke:none"/>' + f'<ellipse cx="{x}" cy="470" rx="55" ry="18" fill="#fff3b0" fill-opacity=".55" style="stroke:none"/>'
    b += R(x - 6, 150, 12, 230, '#9aa0b0', 3) + P([(x - 30, 150), (x + 30, 150), (x + 20, 120), (x - 20, 120)], '#9aa0b0', 4)
    b += P([(x - 26, 152), (x + 26, 152), (x + 90, 470), (x - 90, 470)], '#ffe27a', 0, 'style="stroke:none;opacity:.28"')
    b += E(x, 152, 20, 6, '#fff3b0', 0, 2)
b += T(400, 540, 'light on the ground gets dimmer away from each lamp', 's')
put(U, 'spot.3', b, 'Streetlamps along a road at dusk')

U = 'sci.light.reflection.L3'
def mirror(x, y, r=26):
    g = C(x, y, r, '#cfe9f5', 3) + P([(x - r * .55, y + r * .1), (x - r * .1, y - r * .55), (x + r * .05, y - r * .4), (x - r * .4, y + r * .25)], '#ffffff', 0, 'style="stroke:none"')
    for k in range(8):
        a = k * math.pi / 4 + .2
        g += L(x + math.cos(a) * (r + 2), y + math.sin(a) * (r + 2), x + math.cos(a) * (r + 13), y + math.sin(a) * (r + 13), 4, ('#f6c744', '#2f5fe8', '#2fbf4a', '#f28c28')[k % 4])
    return g
b = R(110, 70, 580, 480, '#d8283c', 28)
for r_ in range(4):
    for c_ in range(5 if r_ % 2 == 0 else 4):
        b += mirror(190 + c_ * 105 + (52 if r_ % 2 else 0), 140 + r_ * 115)
put(U, 'spot.0', b, 'Mirror-work on a cushion cover', 'tiny mirrors held on by coloured thread')

U = 'sci.magnets.compass-and-earth.L5'
b = R(0, 90, 800, 510, '#d9b98a', 0, 0, 'style="stroke:none"')
b += C(250, 320, 140, '#f5f5f5', 5) + C(250, 320, 116, '#e8f2f7', 3)
for k, lab in enumerate('NESW'):
    a = k * math.pi / 2 - math.pi / 2
    b += T(250 + math.cos(a) * 92, 320 + math.sin(a) * 92 + 8, lab, 's')
b += f'<g transform="rotate(28 250 320)">' + P([(250, 232), (264, 320), (236, 320)], '#e8353b', 3) + P([(250, 408), (264, 320), (236, 320)], '#f5f5f5', 3) + '</g>' + C(250, 320, 8, INK)
b += E(600, 300, 30, 20, STEEL, 0, 4) + R(480, 292, 100, 16, STEEL, 6) + T(560, 360, 'steel spoon', 's') + T(250, 500, 'compass', 's')
put(U, 'spot.0', b, 'The needle leans towards the steel', 'before the spoon touches it')

# ============ fridge door: gasket and light switch ============
U = 'sci.magnets.poles.L4'
b = R(110, 80, 580, 440, '#eef3f6', 20)
b += f'<rect x="136" y="106" width="528" height="388" rx="16" fill="none" stroke="#2b2a33" stroke-width="30" stroke-linejoin="round"/>'
b += f'<rect x="120" y="90" width="560" height="420" rx="22" fill="none" stroke="{INK}" stroke-width="4"/><rect x="151" y="121" width="498" height="358" rx="8" fill="none" stroke="{INK}" stroke-width="4"/>'
b += R(250, 330, 300, 14, '#cfd6de', 4) + R(250, 240, 300, 14, '#cfd6de', 4)
b += T(400, 305, 'inside of the door', 's')
put(U, 'spot.0', b, 'A fridge door, inside face', 'the dark strip all round the edge is a flexible magnet')

U = 'sci.how-we-know.asking-questions.L4'
def switch_panel(x, pressed):
    b = R(x, 120, 90, 300, '#cfd6de', 6) + R(x + 90, 120, 20, 300, '#eef3f6', 0, 0, 'style="stroke:none"')
    ext = 6 if pressed else 36
    b += R(x + 90, 245, ext, 50, '#2b2a33', 6)
    gap = 0 if pressed else 90
    b += R(x + 90 + 6 + gap, 120, 70, 300, '#f4f6f8', 6)
    glow = '' if pressed else ''.join(L(x + 45 + math.cos(a) * 44, 80 + math.sin(a) * 44, x + 45 + math.cos(a) * 62, 80 + math.sin(a) * 62, 5, '#f2a516') for a in [k * math.pi / 5 + math.pi for k in range(6)])
    b += glow + C(x + 45, 80, 28, '#f9d86a' if not pressed else '#9aa0ac') 
    return b
b = switch_panel(60, False) + switch_panel(440, True)
b += T(210, 470, 'door open: switch pops out', 's') + T(210, 498, 'the light is on', 's') + T(590, 470, 'door shut: switch pressed in', 's') + T(590, 498, 'the light is off', 's')
put(U, 'spot.7', b, 'The little switch in a fridge', 'seen from above, at the edge of the door')

# ============ viruses: size string ============
U = 'sci.microorganisms.viruses.L4'
b = L(60, 330, 740, 330, 7, '#a0693a') + L(60, 320, 60, 340, 4)
for m, name, up in ((2, 'bacterium', 0), (20, 'cell', 1), (70, 'hair', 0)):
    x = 60 + m * 680 / 70
    b += L(x, 300, x, 360, 4) + C(x, 330, 9, RED, 3) + T(x, 410 if not up else 250, f'{m} m', 't') + T(x, 440 if not up else 280, name, 's')
b = b.replace(T(60 + 2 * 680 / 70, 410, '2 m', 't'), T(60 + 2 * 680 / 70 + 30, 410, '2 m', 't')).replace(T(60 + 2 * 680 / 70, 440, 'bacterium', 's'), T(60 + 2 * 680 / 70 + 30, 440, 'bacterium', 's'))
b += T(60, 480, 'start', 's')
put(U, 'setup.a1.1', b, 'A million times bigger', 'marks along a long string')

# ============ mind: beans ============
U = 'sci.mind.sense-of-self.L4'
def bean(x, y, rot, tag):
    g = E(x, y, 24, 15, '#c9955a', rot, 3)
    if tag: g += f'<g transform="rotate({rot} {x} {y})">' + R(x - 5, y - 19, 10, 38, '#fffdf5', 0, 2) + '</g>'
    return g
b = R(40, 110, 340, 400, '#e8d9b5', 14) + R(420, 110, 340, 400, '#e8d9b5', 14)
for i in range(10):
    x, y = 95 + (i % 5) * 58, 190 + (i // 5) * 120
    b += bean(x, y + (i * 7) % 20, (i * 37) % 60 - 30, True) + bean(x + 380, y + (i * 11) % 20, (i * 29) % 60 - 30, False)
b += T(210, 480, 'ten with a ring of tape', 's') + T(590, 480, 'ten plain beans', 's')
put(U, 'setup.ch1.0', b, 'Tagged beans and plain beans')

# ============ momentum: tape measure on a wall ============
U = 'sci.motion.momentum.L5'
b = R(0, 90, 800, 510, '#ece3c8', 0, 0, 'style="stroke:none"') + R(0, 520, 800, 80, '#c9a36a', 0, 4)
b += R(300, 100, 60, 420, '#f6c744', 4)
for i in range(0, 21):
    y = 520 - i * 20
    b += L(300, y, 300 + (34 if i % 5 == 0 else 20), y, 3)
    if i % 5 == 0 and i: b += f'<text x="355" y="{y + 7}" text-anchor="end" style="font:700 17px sans-serif;fill:#1f2440">{i * 5}</text>'
b += C(430, 88, 32, '#4aa3df', 4) + L(398, 120, 362, 120, 3, INK, '6 5') + T(560, 118, 'ball held at', 's', 'start') + T(560, 146, '100 centimetres', 's', 'start')
b += T(330, 565, 'floor', 's') 
b = b.replace(T(330, 565, 'floor', 's'), T(700, 560, 'floor', 's'))
b += T(150, 250, 'tape measure', 's') + AR(210, 260, 295, 330, INK, 3)
put(U, 'setup.a1.0', b, 'Tape measure up a wall', 'the bottom of the ball at 100')

# ============ motion ============
U = 'sci.motion.newtons-laws.L3'
b = R(100, 70, 600, 460, '#d9a85a', 20) + R(130, 100, 540, 400, '#f3d9a0', 6)
b += L(130, 100, 670, 500, 0)
for cx, cy in ((150, 120), (650, 120), (150, 480), (650, 480)): b += C(cx, cy, 24, '#2b2a33', 3)
b += R(130, 100, 540, 400, 'none', 4) + R(170, 140, 460, 320, 'none', 3, 0, 'style="stroke:#c0392b;stroke-width:3"') + C(400, 300, 70, 'none', 3, 'style="stroke:#c0392b;stroke-width:3"') + C(400, 300, 10, '#c0392b', 0)
rn = random.Random(3)
for _ in range(60): b += C(rn.randint(150, 650), rn.randint(130, 470), 2, '#ffffff', 0, 'style="stroke:none;opacity:.9"')
b += C(220, 300, 26, '#f6c744', 4) + C(220, 300, 14, 'none', 2.5) + AR(255, 300, 600, 300, RED, 8) + T(430, 270, 'a long glide', 's')
put(U, 'spot.4', b, 'A carrom striker on a powdered board', 'seen from above')

U = 'sci.motion.speed.L4'
b = R(0, 420, 800, 180, '#d8c8a2', 0, 0, 'style="stroke:none"') + L(0, 420, 800, 420, 4)
b += E(400, 400, 200, 60, STEEL, 0, 5) + P([(200, 400), (230, 480), (570, 480), (600, 400)], '#aab4c0', 5, 'style="stroke:#1f2440"') + E(400, 400, 200, 60, '#b9d8ea', 0, 5)
rn = random.Random(8)
for _ in range(34):
    a_, r_ = rn.random() * 6.28, rn.random() ** .5
    b += E(400 + math.cos(a_) * 165 * r_, 405 + math.sin(a_) * 38 * r_, 15, 9, '#9fbf5a', rn.randint(0, 180), 3)
b += T(400, 520, 'a steel bowl of moong seeds under water', 's') + T(560, 200, 'evening: soak them', 's') + T(560, 228, 'overnight', 's') + AR(520, 240, 470, 330, INK, 3)
put(U, 'setup.p1.0', b, 'Day 1: soak the seeds')

U = 'sci.motion.speed.L4'
b = R(0, 460, 800, 140, '#d8c8a2', 0, 0, 'style="stroke:none"') + L(0, 460, 800, 460, 4)
# ruler, vertical, in mm
b += R(110, 90, 90, 370, '#f6c744', 4)
for i in range(0, 41):
    y = 460 - i * 9
    b += L(110, y, 110 + (36 if i % 10 == 0 else 24 if i % 5 == 0 else 14), y, 2.5)
    if i % 10 == 0 and i: b += f'<text x="190" y="{y + 6}" text-anchor="end" style="font:700 15px sans-serif;fill:#1f2440">{i}</text>'
b += T(155, 80, 'mm', 's')
# seed and shoot
b += D('M395 425 C385 380 420 350 400 292', w=18, col=INK) + D('M395 425 C385 380 420 350 400 292', w=10, col='#f2efe0') + E(400, 440, 46, 22, '#9fbf5a', -10, 4)
b += L(205, 290, 380, 290, 3, INK, '8 6') + T(610, 285, 'top of the shoot', 's') + AR(520, 290, 425, 291, INK, 3) + T(400, 500, 'moong seed', 's')
put(U, 'setup.p1.2', b, 'Measure the shoot in millimetres', 'at the same time each day')

# ============ speed cards ============
U = 'sci.motion.speed.L5'
b = ''
for r_ in range(4):
    for c_ in range(6):
        x, y = 70 + c_ * 112 + (r_ % 2) * 6, 80 + r_ * 95
        b += f'<g transform="rotate({(r_ * 6 + c_) % 5 * 2 - 4} {x + 45} {y + 35})">' + R(x, y, 90, 68, '#fffdf5', 8) + L(x + 12, y + 22, x + 78, y + 22, 3, '#7a86a8') + L(x + 12, y + 38, x + 60, y + 38, 3, '#7a86a8') + '</g>'
b += R(250, 460, 300, 80, '#bfe3f5', 10) + T(400, 492, 'converter card', 's') + L(280, 508, 520, 508, 3, '#7a86a8') + L(280, 524, 440, 524, 3, '#7a86a8')
put(U, 'setup.g1.0', b, 'Cards cut out and shuffled', '24 speed cards and one converter card')

# ============ rhythms strip ============
U = 'sci.day-night-seasons.rhythms-of-nature.L5'
names = [('a', 'heartbeat'), ('a', 'breath'), ('a high', 'tide'), ('a', 'day'), ('a Moon', 'month'), ('a', 'year')]
b = R(50, 200, 700, 200, PAPER, 6)
for i, n in enumerate(names):
    x = 50 + i * 700 / 6
    if i: b += L(x, 200, x, 400, 3, '#7a86a8')
    b += T(x + 700 / 12, 295, n[0], 's') + T(x + 700 / 12, 325, n[1], 's')
b += AR(110, 470, 700, 470, RED, 6) + T(110, 520, 'shortest period', 's', 'middle') + T(690, 520, 'longest period', 's', 'middle')
put(U, 'setup.a1.1', b, 'Six rhythms on a strip')

# ============ kitchen: kadai and steel vessel on a stove ============
U = 'sci.health.diseases-of-modern-living.L5'
b = R(0, 400, 800, 200, '#b7b0a3', 0, 4) + R(60, 380, 680, 40, '#8c93a6', 8)
for cx in (250, 550):
    b += R(cx - 90, 350, 180, 30, '#5a5f70', 6) + L(cx - 70, 350, cx - 40, 330, 8, '#2b2a33') + L(cx + 70, 350, cx + 40, 330, 8, '#2b2a33')
    b += ''.join(P([(cx + dx - 8, 380), (cx + dx, 360), (cx + dx + 8, 380)], '#f28c28', 3) for dx in (-40, -14, 14, 40))
# kadai (left): dark iron, rounded, two ring handles
b += D('M150 250 C150 345 350 345 350 250 Z', '#3a3d4a', 5) + E(250, 250, 100, 20, '#3a3d4a', 0, 5) + E(250, 252, 88, 14, '#c0392b', 0, 3)
b += C(128, 262, 14, 'none', 6) + C(372, 262, 14, 'none', 6)
# steel vessel (right): tall with lid and handles
b += R(480, 210, 140, 140, '#d9dee6', 10) + R(472, 200, 156, 20, '#c3cad4', 8) + R(535, 182, 30, 20, '#8c93a6', 6) + R(450, 250, 32, 12, '#8c93a6', 5) + R(618, 250, 32, 12, '#8c93a6', 5)
b += L(500, 230, 500, 330, 6, '#ffffff') 
b += T(250, 450, 'iron kadai', 's') + T(250, 478, 'rasam in it', 's') + T(550, 450, 'steel vessel', 's')
put(U, 'spot.2', b, 'Two pans on a stove', 'which is iron, which is steel?')

# ============ orange peel ============
U = 'sci.how-we-know.models-and-diagrams.L3'
b = E(400, 440, 270, 80, '#e9edf2') + E(400, 425, 270, 80, '#f9fafc')
pts_ = []
rj = random.Random(21)
for k in range(10):
    a_ = k * math.pi / 5 - math.pi / 2 + rj.uniform(-.12, .12); r_ = (190 if k % 2 == 0 else 95) * rj.uniform(.72, 1.1)
    pts_.append((400 + math.cos(a_) * r_ * 1.15, 300 + math.sin(a_) * r_ * .85 + (0 if k % 2 == 0 else 0)))
b += P(pts_, '#f9a03c', 5, 'style="stroke-linejoin:round"')
rn = random.Random(4)
for _ in range(70):
    a_, r_ = rn.random() * 6.28, rn.random() ** .5 * 150
    b += C(400 + math.cos(a_) * r_ * 1.0, 300 + math.sin(a_) * r_ * .75, 2, '#e07b12', 0, 'style="stroke:none"')
put(U, 'setup.a5.1', b, 'The orange peel, all in one piece', 'laid out on a plate in a rough star')

# ============ DNA and RNA: codon groups and table ============
U = 'sci.genetics.dna-and-rna.L4'
seq = 'AUGGGCAAACCCGAAUGGUAA'
b = R(30, 110, 740, 70, PAPER, 4)
cols_ = ['#bfe3f5', '#f6e08a', '#bfe3f5', '#f6e08a', '#bfe3f5', '#f6e08a', '#f4b9b0']
for g_ in range(7):
    x0 = 46 + g_ * 101
    b += f'<rect x="{x0 - 4}" y="118" width="98" height="54" rx="26" fill="{cols_[g_]}" stroke="{INK}" stroke-width="3.5"/>'
    for j in range(3): b += f'<text x="{x0 + 13 + j * 33}" y="156" text-anchor="middle" style="font:700 28px monospace;fill:#1f2440">{seq[g_ * 3 + j]}</text>'
b += R(180, 230, 440, 320, PAPER, 6) + T(400, 268, 'codon table (part)', 's')
rows = [('AUG', 'Met'), ('GGC', 'Gly'), ('AAA', 'Lys'), ('CCC', 'Pro'), ('GAA', 'Glu'), ('UGG', 'Trp'), ('UAA', 'stop')]
for i, (c_, a_) in enumerate(rows):
    y = 300 + i * 36
    b += L(180, y - 22, 620, y - 22, 2) + f'<text x="280" y="{y + 4}" text-anchor="middle" style="font:700 24px monospace;fill:#1f2440">{c_}</text>' + T(500, y + 4, a_, 's')
put(U, 'setup.a2.1', b, 'Three letters at a time')

# ============ newspaper and notebook table ============
U = 'sci.frontiers.synthetic-life.L5'
b = R(40, 110, 300, 430, '#f1ece0', 4)
b += R(60, 130, 260, 44, '#3a3d4a', 4) 
for k in range(3): b += L(60, 200 + k * 16, 320, 200 + k * 16, 4, '#8c93a6')
b += R(60, 260, 120, 90, '#c9d6df', 3) + ''.join(L(195, 265 + k * 16, 320, 265 + k * 16, 4, '#8c93a6') for k in range(6)) + ''.join(L(60, 370 + k * 16, 320, 370 + k * 16, 4, '#8c93a6') for k in range(7))
b += R(380, 110, 380, 430, PAPER, 6)
colx = [380, 440, 560, 670, 760]
b += L(380, 160, 760, 160, 3)
b += R(380, 110, 380, 50, '#bfe3f5', 6)
b += R(380, 160, 380, 76, '#f4b9b0', 0, 3, 'fill-opacity=".6"')
for i in range(1, 4): b += L(colx[i], 110, colx[i], 540, 2.5)
for r_ in range(1, 5): b += L(380, 160 + r_ * 76, 760, 160 + r_ * 76, 2.5)
b += L(395, 198, 425, 198, 4, '#8c93a6') + L(455, 198, 545, 198, 4, '#8c93a6') + L(575, 198, 655, 198, 4, '#8c93a6') + C(715, 198, 14, '#e8593b', 3)
b += T(560, 575, 'one row filled in and coloured', 's') + T(190, 575, 'a news page', 's')
put(U, 'setup.p1.2', b, 'The headline table')

# ============ electromagnets: paper motor loop ============
U = 'sci.magnets.electromagnets.L5'
b = R(250, 200, 300, 200, '#d9b98a', 8) + R(250, 200, 300, 40, '#e8593b', 0, 4) + R(250, 360, 300, 40, '#4aa3df', 0, 4) + R(250, 200, 300, 200, 'none', 8)
b += R(190, 292, 420, 16, '#f6c744', 6) + P([(190, 292), (160, 300), (190, 308)], '#e8c07a', 4) + R(590, 292, 20, 16, '#e88aa0', 5)
b += T(400, 228, 'red long side', 's') + T(400, 388, 'blue long side', 's') + T(400, 460, 'pencil through the middle: the axle', 's')
put(U, 'setup.a3.0', b, 'A cardboard loop on a pencil')

# ============ stripes in the rock ============
U = 'sci.magnets.compass-and-earth.L4'
bands = [(50, 1), (30, 0), (70, 1), (40, 0), (90, 1), (30, 0), (60, 1), (50, 0), (80, 1), (40, 0), (60, 1)]
b = ''
for y in (170, 320):
    x = 105
    for w_, dk in bands:
        b += f'<rect x="{x}" y="{y}" width="{w_}" height="90" fill="{"#2b2a33" if dk else "#f6f3e8"}"/>'
        x += w_
    b += R(105, y, x - 105, 90, 'none', 0)
b += T(400, 140, 'strip 1', 's') + T(400, 440, 'strip 2: the same stripes, in the same order', 's')
b += R(60, 490, 26, 26, '#2b2a33', 3) + T(96, 511, 'field as it is today', 's', 'start') + R(400, 490, 26, 26, '#f6f3e8', 3) + T(436, 511, 'field reversed', 's', 'start')
put(U, 'setup.a2.1', b, 'Two strips, the same stripes')

# ============ microcontrollers: two wheels on the same line ============
U = 'sci.electricity.microcontrollers.L5'
b = R(0, 400, 800, 200, '#d8c8a2', 0, 0, 'style="stroke:none"') + L(0, 400, 800, 400, 4) + R(60, 400, 680, 8, '#f6c744', 2)
b += L(60, 392, 60, 418, 5) + L(740, 392, 740, 418, 5) + T(400, 450, 'the same line of tape on the floor', 's')
b += C(160, 356, 44, '#d9dee6', 5) + C(160, 356, 32, '#eef3f6', 3) + C(160, 392, 8, '#e8593b', 3) + T(160, 270, 'small tin', 's')
b += C(400, 334, 66, '#d9dee6', 5) + C(400, 334, 54, '#eef3f6', 3) + C(400, 392, 8, '#e8593b', 3) + T(400, 230, 'bigger tin', 's')
b += R(540, 130, 200, 170, PAPER, 5) + T(640, 168, 'second tally', 's') + T(640, 195, 'sheet', 's') + ''.join(L(570 + k * 30, 215, 570 + k * 30, 270, 5) for k in range(4)) + L(562, 262, 680, 222, 5)
put(U, 'setup.a2.2', b, 'A bigger wheel on the same line', 'a tape dot at the edge of each wheel')

# ============ medicines: twelve slips ============
U = 'sci.health.medicines-and-poisons.L4'
b = ''
for r_ in range(2):
    for c_ in range(6):
        x, y = 45 + c_ * 120, 170 + r_ * 150
        b += f'<g transform="rotate({((r_ * 6 + c_) * 5) % 7 - 3} {x + 50} {y + 40})">' + R(x, y, 100, 80, '#fffdf5', 6) + L(x + 12, y + 26, x + 88, y + 26, 4, '#8c93a6') + L(x + 12, y + 46, x + 72, y + 46, 4, '#8c93a6') + '</g>'
b += T(400, 140, 'two rows of six', 's') + T(400, 490, 'one short habit written on each slip', 's')
put(U, 'setup.a2.0', b, 'Twelve habit slips')

# ============ well and floating pot ============
U = 'sci.forces.air-water-resistance.L5'
b = R(0, 110, 800, 70, '#8a7a56', 0, 4) + R(170, 110, 460, 70, '#b9a77a', 0, 0, 'style="stroke:none"')
b += R(170, 180, 50, 340, '#b9b4a6', 0, 4) + R(580, 180, 50, 340, '#b9b4a6', 0, 4) + R(220, 180, 360, 340, '#7a8fa0', 0, 0, 'style="stroke:none"')
for y in range(210, 520, 44): b += L(170, y, 220, y, 3) + L(580, y, 630, y, 3)
b += R(0, 180, 170, 340, '#8a7a56', 0, 4) + R(630, 180, 170, 340, '#8a7a56', 0, 4)
b += R(220, 400, 360, 120, '#6fb4dd', 0, 0, 'style="stroke:none"') + L(220, 400, 580, 400, 4, '#2f7fb0')
b += f'<g transform="rotate(-22 400 405)">' + E(400, 410, 52, 46, '#c9955a', 0, 5) + R(380, 345, 40, 26, '#c9955a', 6) + E(400, 345, 24, 7, '#8a5a2a', 0, 4) + '</g>'
b += R(220, 400, 360, 120, '#6fb4dd', 0, 0, 'style="stroke:none;opacity:.35"')
b += D('M386 352 C340 320 300 250 330 118', w=5, col='#8a5a2a') + L(330, 118, 330, 70, 5, '#8a5a2a') + L(300, 70, 360, 70, 8) + L(310, 70, 310, 118, 6) + L(350, 70, 350, 118, 6)
b += T(110, 350, 'well', 's') + T(690, 350, 'the pot floats', 's') + T(690, 378, 'tilted', 's') + AR(640, 385, 560, 410, INK, 3) + T(400, 490, 'water', 's')
put(U, 'spot.4', b, 'A pot on a rope, in a well', 'it floats tilted until it fills and sinks')

# ============ bicycle dynamo ============
U = 'sci.magnets.electromagnets.L4'
def wheel(cx, cy, r):
    b = C(cx, cy, r, 'none', 9) + C(cx, cy, r - 7, 'none', 2.5, 'style="stroke:#8c93a6"')
    b += ''.join(L(cx, cy, cx + math.cos(a_ * math.pi / 8) * (r - 7), cy + math.sin(a_ * math.pi / 8) * (r - 7), 1.5, '#8c93a6') for a_ in range(16)) + C(cx, cy, 8, '#8c93a6', 3)
    return b
b = L(0, 530, 800, 530, 5) + wheel(210, 430, 100) + wheel(590, 430, 100)
fr = [(210, 430), (330, 430), (290, 320), (210, 430)]
b += PL([(210, 430), (300, 320), (480, 320), (330, 430), (210, 430)], 9, '#4aa3df') + PL([(330, 430), (300, 320)], 9, '#4aa3df') + PL([(480, 320), (590, 430)], 9, '#4aa3df')
b += L(480, 320, 465, 270, 8) + L(440, 266, 500, 262, 9) + L(300, 320, 296, 290, 8) + R(270, 280, 56, 14, INK, 5) + C(330, 430, 14, '#8c93a6', 3) + L(330, 430, 360, 470, 7) + R(352, 466, 30, 12, INK, 4)
# lamp and dynamo
b += P([(520, 270), (545, 258), (545, 290), (520, 290)], '#f6c744', 4) + PL([(548, 274), (590, 262)], 0) + ''.join(L(550, 274 + dy, 585, 274 + dy * 1.6, 5, '#f2a516') for dy in (-14, 0, 14))
b += R(660, 360, 22, 52, '#aab4c0', 6) + R(655, 372, 10, 28, '#6f7a8c', 3)
b += T(700, 330, 'dynamo wheel', 's') + AR(700, 340, 680, 362, INK, 3) + T(560, 200, 'lamp', 's') + AR(560, 215, 548, 262, INK, 3)
put(U, 'spot.5', b, 'A bicycle with a dynamo', 'the small wheel touches the tyre; the lamp lights while it turns')

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

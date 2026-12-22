"""Code-drawn pictures (batch h534) for Science units: 'Spot it around you' pictures and set-up cards, flat house look.
All are made-up schematic scenes (not real places or measured data).
python3 app/build/drawings_py/map_h534.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, WATER, GREY, LGREY, PAPER, W = '#fff6e0', '#7fb7e6', '#9aa0b4', '#d9dce6', '#fffdf5', '#ffffff'
RED, ORG, YEL, GRN, BRN, STEEL = '#e8593b', '#f28c28', '#f6c744', '#5fae4e', '#8a5a33', '#c9ced9'
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, extra=''):
    extra = extra.replace('stroke="', 'style="stroke:') if 'style=' not in extra else extra
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s): return text(400, 40, s, 't')
def txt(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def arrow(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 12 + w * 2
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def flame(x, y, s=1, col='#3d7be0'):
    return f'<g transform="translate({x} {y}) scale({s})">' + pth('M0,0 C-14,-12 -12,-30 0,-52 C12,-30 14,-12 0,0Z', col, 3) + pth('M0,-2 C-6,-8 -5,-18 0,-28 C5,-18 6,-8 0,-2Z', '#bfe3ff', 2) + '</g>'
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int(h // 46)): b += ln(x + 10, y + 36 + k * 46, x + w - 10, y + 36 + k * 46, '#c9d8ee', 1.5)
    return b
def sky(top='#cfeaff', h=600): return f'<rect width="800" height="{h}" fill="{top}"/>'
def phone(x, y, w, h, screen='#e8f1ff'):
    return rect(x, y, w, h, '#2b2f45', 4, 18) + rect(x + 9, y + 24, w - 18, h - 48, screen, 2.5, 4) + circ(x + w / 2, y + h - 12, 5, '#6a6f8a', 1.5)
def finger(x, y, s=1, rot=0, skin='#e9b48a'):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-11, 0, 22, 90, skin, 3.5, 11) + f'<path d="M-6,22 q6,-8 12,0" fill="none" stroke="{INK}" stroke-width="2"/></g>'

# ---- roti on a gas flame
U = 'sci.chemistry.carbon-chemistry.L4'
b = rect(60, 440, 680, 120, '#8f96a8', 4) + rect(60, 440, 680, 22, '#aab0c0', 4)
b += rect(300, 400, 200, 40, '#3b3f55', 4, 8) + ''.join(rect(x, 380, 22, 22, '#3b3f55', 3) for x in (310, 468))
for fx in (320, 360, 400, 440, 480): b += flame(fx, 400, 1.8 + (0.3 if fx == 400 else 0))
b += elp(400, 240, 220, 85, '#e8c27a', 4) + elp(400, 230, 205, 70, '#f0d08e', 3)
for x, y, r in ((300, 220, 17), (360, 262, 13), (440, 212, 19), (500, 255, 14), (400, 235, 11), (270, 255, 10), (540, 225, 10), (350, 200, 8)):
    b += elp(x, y, r * 1.4, r, '#6b3a1e', 0)
b += txt(400, 110, 'dark spots where the flame touches', 24) + arrow(400, 122, 438, 195, INK, 4) + txt(400, 590, 'a roti puffing over the flame', 21)
put(U, 'spot.0', b + title('A roti on the flame'))

# ---- two steel tumblers
U = 'sci.chemistry.reaction-energy.L5'
def tumbler(x, y, w=120, h=170):
    return poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 14, y), (x - w / 2 + 14, y)], '#d5d9e4', 4) + elp(x, y - h, w / 2, 12, '#eef0f6', 4) + ln(x - w / 2 + 16, y - h + 18, x - w / 2 + 26, y - 14, W, 6)
b = rect(40, 440, 720, 22, '#c9a778', 4) + tumbler(230, 440) + tumbler(570, 440)
cloth = poly([(500, 300), (640, 300), (632, 440), (508, 440)], '#8ec3ea', 4) + pth('M502,330 q24,12 46,0 t46,0 t46,0', 'none', 3, 'stroke="#4a87b8"') + pth('M504,380 q22,12 44,0 t44,0 t44,0', 'none', 3, 'stroke="#4a87b8"')
b += cloth + ''.join(pth(f'M{x},{y} q-7,12 0,16 q7,-4 0,-16Z', '#4aa3df', 2) for x, y in ((540, 350), (590, 405), (615, 340)))
b += txt(230, 500, 'plain tumbler', 24) + txt(570, 500, 'wrapped in a damp cloth', 24)
put(U, 'setup.a1.1', b + title('Two steel tumblers side by side'))

# ---- open fridge
U = 'sci.chemistry.reaction-speed.L4'
b = rect(150, 60, 400, 500, '#e6eef7', 4, 14) + rect(172, 84, 356, 452, '#f7fbff', 3, 8)
for y in (210, 340, 450): b += rect(172, y, 356, 10, '#b9d6ee', 3)
b += poly([(550, 60), (700, 100), (700, 520), (550, 560)], '#cfd9e6', 4) + rect(668, 270, 10, 90, '#9aa0b4', 3, 4)
# top shelf: milk packets, curd bowl
for x in (205, 255): b += poly([(x, 200), (x + 36, 200), (x + 40, 140), (x - 4, 140)], W, 3.5) + rect(x - 4, 140, 44, 14, '#4aa3df', 3) + pth(f'M{x-2},170 h40', 'none', 3, 'stroke="#4aa3df"')
b += pth('M330,160 h110 q-6,40 -55,40 q-49,0 -55,-40Z', W, 4) + elp(385, 160, 55, 9, '#fffaf0', 3) + txt(385, 120, 'curd', 20) + txt(240, 120, 'milk', 20)
# middle shelf: vegetables
b += circ(220, 305, 26, RED, 4) + circ(278, 312, 22, RED, 4) + poly([(330, 300), (400, 310), (332, 332)], ORG, 3.5) + poly([(340, 312), (420, 322), (342, 336)], ORG, 3.5)
b += ''.join(pth(f'M{x},{y} q18,-34 34,-4 q-12,30 -34,4Z', GRN, 3.5) for x, y in ((440, 330), (470, 310)))
# low shelf
b += elp(250, 420, 50, 28, '#9a5fb3', 4) + pth('M232,396 q18,-12 36,0', 'none', 3, 'stroke="#5fae4e"') + circ(380, 410, 34, '#8fc96a', 4) + circ(448, 416, 28, '#d4e9a3', 4)
put(U, 'spot.7', b + title('An open fridge'))

# ---- vegetable cart
U = 'sci.classification.sorting-living-things.L1'
b = rect(110, 330, 580, 30, '#c9a778', 4, 6) + poly([(130, 360), (670, 360), (650, 400), (150, 400)], '#a8794a', 4)
b += circ(250, 470, 56, '#6b4a2e', 4) + circ(250, 470, 22, '#c9a778', 3) + circ(560, 470, 56, '#6b4a2e', 4) + circ(560, 470, 22, '#c9a778', 3)
b += ln(130, 360, 90, 300, INK, 5) + ln(90, 300, 40, 300, INK, 7) + ln(670, 360, 690, 300, INK, 5)
def bundle(x, y, col, dark, kind):
    s = ''
    if kind == 0:
        for a in (-30, -15, 0, 15, 30): s += f'<g transform="translate({x} {y}) rotate({a})">' + elp(0, -48, 15, 40, col, 3.5) + '</g>'
    elif kind == 1:
        for a in (-34, -17, 0, 17, 34): s += f'<g transform="translate({x} {y}) rotate({a})">' + pth('M0,0 L-14,-40 L0,-80 L14,-40Z', col, 3.5) + '</g>'
    else:
        for a in (-36, -18, 0, 18, 36): s += f'<g transform="translate({x} {y}) rotate({a})">' + ln(0, 0, 0, -70, dark, 5) + circ(0, -78, 15, col, 3.5) + '</g>'
    return s + rect(x - 16, y - 8, 32, 12, '#e8c27a', 3, 4)
cols = (('#2f8f3a', '#1f6a2a'), ('#7ccf5a', '#4a9a35'), ('#a5d85a', '#6aa030'))
for i, x in enumerate((180, 275, 370, 465, 560, 640)): b += bundle(x, 330, cols[i % 3][0], cols[i % 3][1], i % 3)
b += txt(400, 560, 'neat bundles of different green leaves', 22)
put(U, 'spot.1', b + title('A vegetable cart'))

# ---- fridge card with 112
U = 'sci.community.community-and-helpers.L4'
b = rect(60, 20, 680, 570, '#e6eef7', 4, 16) + rect(690, 160, 22, 150, '#9aa0b4', 3, 8)
b += rect(190, 70, 420, 480, W, 5, 12) + rect(190, 70, 420, 120, '#e8593b', 5, 12) + rect(190, 130, 420, 60, '#e8593b', 0)
b += plain(400, 168, '112', 110, W, w=800)
for i in range(4):
    y = 235 + i * 70
    b += circ(240, y, 22, YEL, 3.5) + plain(240, y + 9, str(i + 1), 26, w=800) + ln(285, y + 12, 570, y + 12, '#9aa0b4', 4)
b += circ(400, 82, 13, '#2a9d5c', 3.5) + circ(220, 530, 11, '#4aa3df', 3) + circ(580, 530, 11, '#f28c28', 3)
put(U, 'setup.p1.2', b)

# ---- taped square on the floor
U = 'sci.community.festivals.L4'
b = ''
floor = [(60, 150), (740, 150), (790, 590), (10, 590)]
b += poly(floor, '#e8d4ae', 4)
for k in range(1, 6): b += ln(60 + (740 - 60) * k / 6 - 0, 150, 10 + (790 - 10) * k / 6, 590, '#d3bb8e', 2)
for k in range(1, 5): y = 150 + 440 * (k / 5) ** 1.15; b += ln(60 - 50 * (y - 150) / 440, y, 740 + 50 * (y - 150) / 440, y, '#d3bb8e', 2)
sq = [(250, 250), (550, 250), (590, 450), (210, 450)]
b += poly(sq, '#f4e3c0', 8, f'style="stroke:#e0a81a"') .replace(f'stroke="{INK}"', 'stroke="#e0a81a"')
b += poly(sq, 'none', 2)
b += arrow(250, 236, 550, 236, INK, 4) + arrow(550, 236, 250, 236, INK, 4) + txt(400, 224, '1 metre', 26)
b += arrow(618, 250, 658, 450, INK, 4) + arrow(658, 450, 618, 250, INK, 4) + txt(710, 360, '1 metre', 26)
b += txt(400, 490, 'a square of tape on the floor', 22) + txt(400, 520, 'one metre each way', 22)
put(U, 'setup.a2.0', b + title('Mark the square'))

# ---- parcel with PIN
U = 'sci.community.transport-and-communication.L4'
b = poly([(70, 160), (690, 160), (740, 110), (130, 110)], '#d9a870', 4) + rect(70, 160, 620, 380, '#c9935a', 4) + poly([(690, 160), (740, 110), (740, 490), (690, 540)], '#a8763f', 4)
b += rect(70, 160, 620, 48, '#e6d3a8', 0, 0) + ln(70, 208, 690, 208, '#a8763f', 3)
b += rect(100, 250, 540, 270, W, 4, 6) + ln(130, 285, 400, 285, '#9aa0b4', 5) + ln(130, 318, 340, 318, '#9aa0b4', 5)
b += plain(130, 385, 'PIN', 28, w=800, a='start')
for k, d in enumerate('560001'): b += plain(270 + k * 46, 387, d, 54, w=800)
for n, yy, col in ((1, 400, RED), (2, 413, ORG), (3, 426, '#2a9d5c')): b += ln(250, yy, 270 + (n - 1) * 46 + 22, yy, col, 5)
b += plain(130, 462, 'red: first digit, the region', 19, '#c43f26', 'start', 700) + plain(130, 484, 'orange: first two, the sub-region', 19, '#c46a00', 'start', 700) + plain(130, 506, 'green: first three, the sorting district', 19, '#1f7a45', 'start', 700)
put(U, 'spot.2', b + title('A PIN code in three parts'))

# ---- airport board
U = 'sci.day-night-seasons.time-zones.L5'
b = rect(40, 90, 720, 400, '#1b2140', 5, 14) + rect(60, 110, 680, 56, '#2c3566', 3, 6)
b += plain(90, 148, 'ARRIVALS', 30, YEL, 'start', 800) + plain(360, 148, 'FROM', 24, W, 'start', 700) + plain(620, 148, 'LOCAL TIME', 24, '#7fe0a5', 'middle', 800)
for i, (c, t) in enumerate((('Dubai', '14:20'), ('London', '09:45'), ('Singapore', '22:10'), ('Tokyo', '18:35'))):
    y = 220 + i * 62
    b += ln(60, y + 24, 740, y + 24, '#2c3566', 2) + plain(360, y + 10, c, 28, W, 'start', 600) + plain(620, y + 10, t, 34, '#7fe0a5', 'middle', 800)
b += rect(110, 490, 24, 70, '#6a6f8a', 3) + rect(666, 490, 24, 70, '#6a6f8a', 3)
b += plain(400, 590, 'the board says local time: the clock at the airport itself', 20, a='middle')
put(U, 'spot.6', b + title('An airport board'))

# ---- torch with a cell turned the wrong way
U = 'sci.electricity.circuits.L4'
def cell(x, y, plus_right, w=130, h=64):
    nub = rect(x + w, y + h / 2 - 11, 14, 22, '#c9ced9', 3) if plus_right else rect(x - 14, y + h / 2 - 11, 14, 22, '#c9ced9', 3)
    body = rect(x, y, w, h, '#4a87b8', 4, 6) + rect(x + (w - 34 if plus_right else 0), y, 34, h, '#f6c744', 3, 4)
    px = x + w + 40 if plus_right else x - 40
    return nub + body, plus_right
b = rect(60, 220, 560, 160, '#e8793b', 5, 40) + rect(80, 238, 520, 124, '#fdeccb', 3, 30)
b += poly([(620, 200), (700, 170), (700, 430), (620, 400)], '#c9ced9', 5) + circ(700, 300, 0, 'none', 0)
b += ln(100, 300, 120, 300, INK, 4) + pth('M92,270 q22,10 0,20 q-22,10 0,20 q22,10 0,20', 'none', 3)
cx1, cx2 = 130, 290
c1, _ = cell(cx1 + 10, 268, True); c2, _ = cell(cx2 + 40, 268, False)
b += c1 + c2
b += plain(cx1 + 10 + 130 - 24, 308, '+', 38, INK, 'middle', 800) + plain(cx1 + 10 + 24, 308, '–', 38, INK, 'middle', 800)
b += plain(cx2 + 40 + 24, 308, '+', 38, INK, 'middle', 800) + plain(cx2 + 40 + 130 - 24, 308, '–', 38, INK, 'middle', 800)
# bulb at the right, dark
b += pth('M560,300 h40', 'none', 4)
b += circ(720, 300, 44, '#6a6f8a', 4) + elp(712, 290, 12, 18, '#8a8fa6', 0) + pth('M700,310 q10,-24 20,0', 'none', 3, 'stroke="#2b2f45"')
b += rect(670, 280, 12, 40, '#b8bdd0', 0) if False else ''
b += txt(250, 440, 'one cell is turned the wrong way', 24) + arrow(330, 410, 380, 350, INK, 4)
b += txt(700, 380, 'dark bulb', 24) if False else txt(710, 390, 'dark bulb', 22)
b += txt(190, 190, 'cell, + end right', 20) + txt(440, 190, 'cell, + end left', 20) + arrow(190, 200, 190, 262, INK, 3) + arrow(440, 200, 440, 262, INK, 3)
put(U, 'setup.a5.1', b + title('The torch will not light'))

# ---- toy car, battery box open, three cells
U = 'sci.electricity.circuits.L5'
b = rect(160, 70, 480, 460, '#e8593b', 5, 40)
b += rect(110, 110, 60, 110, '#2b2f45', 4, 10) + rect(630, 110, 60, 110, '#2b2f45', 4, 10) + rect(110, 380, 60, 110, '#2b2f45', 4, 10) + rect(630, 380, 60, 110, '#2b2f45', 4, 10)
b += ln(170, 165, 630, 165, '#6a6f8a', 7) + ln(170, 435, 630, 435, '#6a6f8a', 7)
b += rect(220, 230, 360, 140, '#3b3f55', 4, 10)
for i in range(3):
    x = 238 + i * 112
    b += rect(x + 2, 246, 92, 108, '#4a87b8', 4, 8) + rect(x + 2, 246, 92, 26, '#f6c744', 3, 6) + plain(x + 48, 268, '+', 24, INK, 'middle', 800) + plain(x + 48, 342, '–', 28, W, 'middle', 800)
b += poly([(220, 230), (580, 230), (610, 160), (190, 160)], '#c43f26', 4) if False else ''
b += rect(220, 150, 360, 56, '#c9ced9', 4, 8) + circ(250, 178, 8, '#9aa0b4', 3) + circ(550, 178, 8, '#9aa0b4', 3) + plain(400, 188, 'lid open', 22, INK)
b += txt(400, 570, 'three cells in a row, all the same way round', 22)
put(U, 'spot.4', b + title('A toy car, seen from underneath'))

# ---- sealed fan switch box
U = 'sci.electricity.storing-charge.L5'
b = rect(0, 0, 800, 600, '#e8dfc9', 0) + ''.join(ln(0, y, 800, y, '#d4c8aa', 2) for y in range(60, 600, 60))
b += rect(250, 100, 300, 360, '#9aa0b4', 6, 16) + rect(272, 122, 256, 316, '#c9ced9', 4, 8)
for x, y in ((290, 140), (510, 140), (290, 420), (510, 420)): b += circ(x, y, 8, '#6a6f8a', 3) + ln(x - 5, y + 2, x + 5, y - 2, INK, 2)
b += poly([(400, 170), (480, 320), (320, 320)], YEL, 5) + pth('M410,205 l-24,56 h22 l-10,40 l34,-60 h-24 l12,-36Z', INK, 2, f'style="fill:{INK}"')
b += rect(330, 345, 140, 56, '#e8593b', 3, 6) + plain(400, 382, 'SEALED', 30, W, 'middle', 800)
b += rect(380, 62, 40, 38, '#6a6f8a', 4)
b += txt(400, 520, 'closed lid. Never open it.', 24) + txt(400, 560, 'it may hold a capacitor that keeps its charge', 20)
put(U, 'spot.4', b + title('The sealed fan switch box'))

# ---- table of three resistors
b = notebook(60, 70, 680, 440)
cx = [60, 260, 500, 740]
for x in cx[1:-1]: b += ln(x, 110, x, 480, INK, 3)
b += rect(60, 110, 680, 60, '#dfe9f7', 4) + ln(60, 110, 740, 110, INK, 4)
for i, h in enumerate(('Resistor', 'Brightness', 'Time')): b += plain((cx[i] + cx[i + 1]) / 2, 150, h, 28, w=800)
for r in range(3):
    y = 170 + r * 100; b += ln(60, y + 100, 740, y + 100, INK, 3) if r < 2 else ''
    b += plain(160, y + 62, 'ABC'[r], 38, w=800)
    for xx in (60, 260, 500, 740): pass
b += rect(60, 110, 680, 360 + 0, 'none', 4)
b += ln(60, 470, 740, 470, INK, 4) + txt(400, 560, 'write what you see for each resistor', 22)
put('sci.electricity.storing-charge.L5', 'setup.ch1.2', b)

# ---- gas cylinder, regulator and stove
U = 'sci.energy.stored-energy.L4'
b = rect(0, 400, 800, 200, '#e0d2b4', 0) + ln(0, 400, 800, 400, INK, 4)
b += rect(40, 330, 460, 70, '#c9a778', 4) + rect(60, 280, 420, 52, '#2b2f45', 4, 8)
for x in (160, 380): b += circ(x, 306, 24, '#6a6f8a', 4) + circ(x, 306, 10, '#3b3f55', 3)
b += flame(160, 292, .5) + flame(145, 296, .4) + flame(175, 296, .4)
b += rect(570, 200, 110, 330, RED, 5, 14) + elp(625, 205, 55, 20, '#c43f26', 5) + rect(595, 160, 60, 40, '#6a6f8a', 4, 6)
b += rect(582, 140, 86, 30, '#4a87b8', 4, 8) + rect(600, 110, 50, 34, '#f6c744', 4, 6) + circ(625, 127, 8, INK, 2)
b += pth('M582,155 C500,160 500,260 440,300 L400,298', 'none', 7, 'stroke="#1f2440"')
b += rect(570, 400, 110, 18, '#c43f26', 3)
b += txt(625, 90, 'regulator', 22) + txt(500, 560, 'gas cylinder', 24) + txt(250, 250, 'stove', 22) + txt(500, 220, 'hose', 21, a='end') if False else ''
b += txt(625, 90, 'regulator', 22) + txt(625, 565, 'gas cylinder', 24) + txt(250, 250, 'stove', 22) + txt(440, 215, 'hose', 21)
put(U, 'spot.4', b + title('A gas cylinder in the kitchen'))

# ---- meter box
U = 'sci.energy.work-and-power.L5'
b = rect(0, 0, 800, 600, '#d9d2c0', 0) + ''.join(ln(0, y, 800, y, '#c6bda5', 2) for y in range(50, 600, 50))
b += rect(160, 70, 480, 440, '#aab0c0', 6, 18) + rect(185, 95, 430, 390, '#c9ced9', 4, 10)
b += rect(230, 130, 340, 110, '#1f2440', 5, 8) + rect(230, 130, 340, 110, 'none', 2)
for i, d in enumerate('04729'):
    b += rect(244 + i * 62, 148, 54, 74, '#f7f7f0' if i < 4 else '#e8593b', 3, 4) + plain(244 + i * 62 + 27, 207, d, 54, INK if i < 4 else W, 'middle', 800)
b += plain(400, 275, 'kWh', 28, INK, 'middle', 800)
b += circ(230, 340, 16, '#e8593b', 4) + ln(212, 340, 190, 340, '#e8593b', 3) if False else circ(230, 340, 16, '#e8593b', 4)
b += rect(270, 322, 300, 36, '#fffdf5', 3, 4) + ln(280, 340, 560, 340, '#9aa0b4', 3)
b += rect(260, 400, 280, 60, '#6a6f8a', 3, 6) + circ(290, 430, 10, '#c9ced9', 3) + circ(510, 430, 10, '#c9ced9', 3)
b += txt(180, 318, 'small light', 21, a='start') if False else ''
b += txt(230, 390, 'light', 20) + txt(400, 570, 'a row of digits and a small light on the meter', 22)
put(U, 'spot.5', b + title('The electricity meter'))

# ---- two kolams on two doorsteps
U = 'sci.evolution.closest-cousins.L5'
def dots(cx, cy, rows, sp=36):
    ps = []
    for r, n in enumerate(rows):
        for k in range(n): ps.append((cx + (k - (n - 1) / 2) * sp, cy + (r - (len(rows) - 1) / 2) * sp))
    return ps
def kolam(cx, cy, rows, loops, sp=36):
    s = ''.join(circ(x, y, 3.5, W, 0) for x, y in dots(cx, cy, rows, sp))
    return s + ''.join(f'<path d="{d}" fill="none" stroke="{W}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' for d in loops)
def doorstep(x): return rect(x, 120, 340, 330, '#c9bda0', 4, 6) + rect(x - 10, 450, 360, 40, '#9a8f78', 4, 4) + rect(x + 50, 160, 240, 260, '#2b2f45', 3, 4)
# A: a diamond of dots joined by a looping line; B: a square grid with a four-petal pattern
cA, cB = (205, 290), (595, 290)
def loopd(cx, cy, r): return f'M{cx-r},{cy} A{r},{r} 0 1 1 {cx+r},{cy} A{r},{r} 0 1 1 {cx-r},{cy}Z'
sp = 42
A = dots(*cA, (1, 3, 5, 3, 1), sp)
b = doorstep(35) + doorstep(425)
b += ''.join(circ(x, y, 5, W, 0) for x, y in A)
for k, r in enumerate((118, 62)):
    b += f'<polygon points="{cA[0]},{cA[1]-r} {cA[0]+r},{cA[1]} {cA[0]},{cA[1]+r} {cA[0]-r},{cA[1]}" fill="none" stroke="#f6c744" stroke-width="5" stroke-linejoin="round"/>'
BB = dots(*cB, (4, 4, 4, 4), 42)
b += ''.join(circ(x, y, 5, W, 0) for x, y in BB)
for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    px, py = cB[0] + dx * 21, cB[1] + dy * 21
    b += f'<path d="{loopd(px, py, 21)}" fill="none" stroke="#ff9db4" stroke-width="5" stroke-linecap="round"/>'
b += txt(205, 530, 'one doorstep', 22) + txt(595, 530, 'another doorstep', 22)
b += txt(400, 580, 'a different kolam on each', 22)
put(U, 'spot.4', b + title('Two kolams'))

# ---- tap with white crust
U = 'sci.evolution.fossils-and-extinction.L4'
b = rect(0, 0, 800, 600, '#cfe3dc', 0) + ''.join(ln(x, 0, x, 600, '#bcd3ca', 2) for x in range(0, 800, 100)) + ''.join(ln(0, y, 800, y, '#bcd3ca', 2) for y in range(0, 600, 100))
b += rect(150, 120, 100, 80, '#b8bdd0', 5, 8)
b += pth('M200,200 v50 q0,60 60,60 h140 v40', '#e1e4ed', 5, 'stroke-width="62"') if False else ''
b += rect(180, 200, 40, 70, '#c9ced9', 5) + pth('M200,260 Q200,320 260,320 L420,320', 'none', 44, 'style="stroke:#1f2440"') + pth('M200,260 Q200,320 260,320 L420,320', 'none', 34, 'style="stroke:#c9ced9"')
b += rect(396, 300, 56, 70, '#c9ced9', 5, 6)
b += rect(380, 360, 90, 26, W, 4, 10) + ''.join(elp(x, 388, 8, 5, W, 2) for x in (390, 410, 430, 450, 465)) + ''.join(circ(x, y, 3, '#ece8d8', 0) for x, y in ((395, 372), (420, 376), (445, 372)))
b += circ(425, 450, 0, W, 0) + pth('M425,412 q-16,32 0,44 q16,-12 0,-44Z', '#7fb7e6', 3.5)
b += rect(260, 520, 300, 28, '#e1e4ed', 4, 6)
b += txt(530, 396, 'white crust', 24, a='start') + arrow(528, 390, 478, 378, INK, 3)
b += txt(470, 470, 'a drop', 22, a='start') + txt(400, 585, 'a white crust where the drops dry', 22)
put(U, 'spot.2', b + title('A tap with a white crust'))

# ---- forces: tub pulled at right angles
U = 'sci.forces.direction-and-size.L4'
b = rect(0, 0, 800, 600, '#efe3c4', 0) + ''.join(ln(0, y, 800, y, '#e0d2ac', 2) for y in range(60, 600, 60))
tx, ty = 290, 400
b += poly([(tx, ty), (tx + 300, ty - 300), (tx + 300, ty), (tx, ty)], 'none', 0) if False else ''
b += f'<g stroke="{INK}" stroke-width="3" fill="none" stroke-dasharray="9 9"><line x1="{tx+210}" y1="{ty}" x2="{tx+210}" y2="{ty-210}"/><line x1="{tx}" y1="{ty-210}" x2="{tx+210}" y2="{ty-210}"/></g>'
b += arrow(tx, ty, tx + 210, ty - 210, '#2a9d5c', 8) + arrow(tx, ty, tx + 210, ty, '#e8593b', 7) + arrow(tx, ty, tx, ty - 210, '#4a87b8', 7)
b += elp(tx, ty, 62, 44, '#e8793b', 5) + elp(tx, ty, 46, 30, '#f6a96b', 3) + rect(tx - 76, ty - 8, 14, 16, '#c43f26', 3, 3) + rect(tx + 62, ty - 8, 14, 16, '#c43f26', 3, 3)
b += txt(tx + 120, ty + 40, 'pull 1', 26) + txt(tx - 18, ty - 220, 'pull 2', 26, a='middle') + txt(tx + 230, ty - 245, 'the tub moves', 24, a='start') + txt(tx + 230, ty - 217, 'this way', 24, a='start')
b += pth(f'M{tx+30},{ty-30} h28 v-28', 'none', 3) if False else ''
b += rect(tx + 4, ty - 34, 28, 28, 'none', 2.5).replace(f'stroke="{INK}"', f'stroke="{INK}"') if False else ''
b += ln(tx + 22, ty, tx + 22, ty - 22, INK, 3) + ln(tx, ty - 22, tx + 22, ty - 22, INK, 3)
put(U, 'setup.a3.1', b + title('Two pulls at a right angle'))

# ---- road zigzag up a hill with a bus
U = 'sci.forces.simple-machines.L3'
b = sky('#cfeaff') + sun_ if False else sky('#cfeaff')
b += circ(680, 90, 40, '#ffd84a', 4)
b += poly([(-20, 600), (400, 90), (820, 600)], '#7ccf5a', 5)
road = [(560, 520), (240, 470), (520, 400), (290, 330), (480, 270), (350, 215), (410, 150)]
b += thickline if False else ''
b += f'<polyline points="{pts(road)}" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>'
b += f'<polyline points="{pts(road)}" fill="none" stroke="#9aa0b4" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
b += f'<polyline points="{pts(road)}" fill="none" stroke="{W}" stroke-width="3" stroke-dasharray="14 12" stroke-linejoin="round"/>'
bx, by = 335, 302
b += f'<g transform="translate({bx} {by}) rotate(-14)">' + rect(-52, -34, 104, 46, '#f6c744', 4, 6) + ''.join(rect(x, -26, 16, 16, '#cfeaff', 2.5, 2) for x in (-42, -20, 2, 24)) + circ(-32, 14, 11, '#2b2f45', 3) + circ(32, 14, 11, '#2b2f45', 3) + '</g>'
b += txt(560, 560, 'a road zigzagging up the hill', 22)
put(U, 'spot.4', b + title('A road up a hill'))

# ---- brinjals on a mat
U = 'sci.frontiers.gene-editing.L4'
b = rect(60, 130, 680, 420, '#d9b878', 4, 10)
for k in range(0, 700, 28): b += ln(60 + k, 130, 60 + k, 550, '#c4a15f', 2)
for k in range(0, 420, 28): b += ln(60, 130 + k, 740, 130 + k, '#b99452', 2)
def brinjal(x, y, rx, ry, col, rot=0, stripe=None, cal='#4f9a3e'):
    s = f'<g transform="translate({x} {y}) rotate({rot})">' + elp(0, 0, rx, ry, col, 4)
    if stripe: s += ''.join(pth(f'M{sx},{-ry*.8} q-8,{ry*.8} 0,{ry*1.6}', 'none', 3, f'style="stroke:{stripe}"') for sx in (-rx * .5, 0, rx * .5))
    s += ln(-rx * .6, -ry * .35, -rx * .5, ry * .15, W, 4) if col not in ('#d9e8a6',) else ''
    return s + poly([(-ry * 0 - rx * 1.0 + 4, -10), (-rx - 12, 0), (-rx + 4, 10)], cal, 3) + '</g>'
b += brinjal(190, 250, 100, 38, '#5b2a86', -20) + brinjal(360, 220, 56, 52, '#8e3fa5', 10) + brinjal(540, 245, 50, 48, '#d9e8a6', -8, '#8fb66a') + brinjal(250, 400, 90, 28, '#b99ad6', 15)
b += brinjal(470, 405, 42, 40, '#7a9a3a', 0, '#a9c36a') + brinjal(620, 400, 60, 36, '#2c1a52', -15)
b += txt(400, 585, 'five shapes and colours, one pile', 22)
put(U, 'spot.3', b + title('A pile of brinjals'))

# ---- full moon over rooftops
U = 'sci.gravity.orbits.L4'
b = rect(0, 0, 800, 600, '#1b2150', 0)
rnd = random.Random(5)
b += ''.join(circ(rnd.randint(10, 790), rnd.randint(10, 300), rnd.choice((1.5, 2, 2.5)), W, 0) for _ in range(50))
b += circ(400, 230, 150, '#f3ecd0', 5)
patches = ((350, 170, 44, 34, -20), (420, 150, 30, 20, 10), (330, 250, 30, 36, 0), (440, 235, 52, 28, 20), (385, 310, 46, 22, 0), (470, 300, 22, 18, 0), (310, 195, 16, 12, 0))
for x, y, rx, ry, rot in patches: b += elp(x, y, rx, ry, '#b9b6a2', 0, rot)
b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx+12}" ry="{ry+12}" fill="none" stroke="#ffd84a" stroke-width="4" stroke-dasharray="8 7" transform="rotate({rot} {x} {y})"/>' for x, y, rx, ry, rot in patches[:4])
b += poly([(0, 470), (0, 600), (800, 600), (800, 480), (700, 480), (660, 430), (610, 480), (520, 480), (520, 450), (400, 450), (400, 500), (320, 500), (270, 440), (210, 500), (110, 500), (110, 460), (50, 460), (50, 470)], '#10142e', 4)
b += rect(450, 400, 12, 50, '#10142e', 0) + rect(155, 420, 12, 50, '#10142e', 0) + rect(740, 430, 12, 50, '#10142e', 0)
b += plain(400, 585, 'the full Moon, with its dark patches circled', 21, W, 'middle', 600)
put(U, 'spot.0', b + plain(400, 40, 'The full Moon over rooftops', 26, W, 'middle', 700))

# ---- moss on a wet wall
U = 'sci.habitats.local-environments.L1'
b = rect(0, 0, 800, 600, '#c6d5df', 0) + rect(0, 120, 800, 400, '#d8d2c2', 4) + rect(0, 100, 800, 36, '#b9b2a0', 4)
b += ''.join(ln(x, 140, x, 520, '#c8c1af', 2) for x in range(100, 800, 160))
rnd = random.Random(11)
for _ in range(240):
    x = rnd.randint(0, 800); y = rnd.randint(330, 520) if rnd.random() < .7 else rnd.randint(150, 330)
    if y < 330 and rnd.random() < .8: continue
    b += circ(x, y, rnd.randint(7, 15), rnd.choice(('#5fae4e', '#7ccf5a', '#3f9a3a', '#8fd65e')), 0)
b += rect(0, 515, 800, 85, '#8f96a8', 4)
for _ in range(60):
    x = rnd.randint(0, 800); y = rnd.randint(0, 110); b += ln(x, y, x - 8, y + 26, '#4aa3df', 3)
for _ in range(40):
    x = rnd.randint(0, 800); y = rnd.randint(140, 470); b += ln(x, y, x - 4, y + 18, '#4aa3df', 2.5)
b += txt(400, 575, 'bright green moss on a wet compound wall', 22)
put(U, 'spot.2', b + title('Moss in the rain'))

# ---- pond with two paddle wheels
U = 'sci.habitats.water-habitats.L5'
b = rect(0, 0, 800, 600, '#9ad07a', 0) + rect(80, 90, 640, 440, '#8a5a33', 5, 6) + rect(110, 120, 580, 380, '#4aa3df', 4, 4)
for x, y in ((250, 300), (550, 300)):
    b += rect(x - 60, y - 14, 120, 28, '#e8793b', 4, 6) + ''.join(rect(x - 54 + k * 22, y - 30, 14, 60, '#f6c744', 3) for k in range(5))
    b += ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="{r}" fill="{W}" stroke="#cfeaff" stroke-width="2"/>' for dx, dy, r in ((-40, -45, 9), (-10, -62, 11), (30, -50, 8), (60, -30, 9), (-60, 40, 8), (-20, 58, 10), (25, 52, 9), (55, 38, 8), (0, -40, 7), (-65, -20, 7)))
b += ln(110, 120, 690, 120, W, 3, '10 12') if False else ''
b += txt(400, 575, 'a square pond with two paddle wheels throwing up spray', 22)
put(U, 'spot.2', b + title('A pond with paddle wheels'))

# ---- risen batter
def vessel_side(bubbles):
    b = rect(0, 0, 800, 600, '#e8dfc9', 0) + rect(0, 470, 800, 130, '#c9a778', 0) + ln(0, 470, 800, 470, INK, 4)
    b += elp(400, 420, 190, 40, '#8a8fa6', 0) if False else ''
    b += pth('M230,200 q170,-90 340,0 v10 h-340z', '#f3e9d0', 4) + ''.join(circ(x, y, r, '#fffdf5', 2.5) for x, y, r in bubbles)
    b += poly([(220, 200), (580, 200), (560, 470), (240, 470)], '#d5d9e4', 5) + elp(400, 200, 180, 22, '#eef0f6', 4)
    b += ln(250, 230, 262, 440, W, 8) + rect(190, 220, 30, 20, '#aab0c0', 3, 6) + rect(580, 220, 30, 20, '#aab0c0', 3, 6)
    return b
bub = ((300, 150, 9), (350, 125, 12), (410, 118, 8), (460, 130, 13), (505, 155, 8), (375, 160, 6), (440, 165, 7), (330, 175, 7))
U = 'sci.life-chemistry.energy-currency.L5'
b = vessel_side(bub) + txt(400, 560, 'risen batter with small bubbles at the top', 23) + txt(640, 120, 'bubbles', 22) + arrow(620, 130, 520, 150, INK, 3)
put(U, 'spot.2', b + title('A vessel of risen batter'))
U = 'sci.microorganisms.microbes-everywhere.L2'
b = vessel_side(((310, 140, 7), (370, 118, 10), (430, 122, 7), (485, 146, 11), (400, 160, 8), (335, 168, 9), (455, 168, 6), (520, 170, 6))) + txt(400, 560, 'idli batter risen overnight, with tiny bubbles on top', 22) + txt(640, 120, 'tiny bubbles', 22) + arrow(620, 130, 520, 150, INK, 3)
put(U, 'spot.3', b + title('Risen idli batter'))

# ---- oil film on a puddle
U = 'sci.life-chemistry.molecules-of-life.L4'
b = rect(0, 0, 800, 600, '#8f96a8', 0)
rnd = random.Random(3)
b += ''.join(circ(rnd.randint(0, 800), rnd.randint(0, 600), rnd.randint(2, 4), '#aab0c0', 0) for _ in range(120))
b += elp(400, 330, 330, 190, '#6f8fb0', 5)
for rx, ry, col in ((300, 160, '#8a4fb3'), (260, 135, '#4aa3df'), (215, 110, '#5fd0a0'), (165, 85, '#f6c744'), (115, 62, '#f28c28'), (65, 38, '#e8593b')):
    b += f'<ellipse cx="{400+rx*.08}" cy="{330-6}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity=".8" transform="rotate(-6 400 330)"/>'
b += elp(400, 330, 330, 190, 'none', 5)
b += f'<path d="M180,260 q60,-60 160,-75" fill="none" stroke="{W}" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
b += txt(400, 580, 'a rainbow film on the water in a road puddle', 23)
put(U, 'spot.3', b + title('Oil on a puddle'))

# ---- marigold garlands at a gate
U = 'sci.light.colour.L1'
b = sky('#cfeaff') + rect(0, 470, 800, 130, '#c9bda0', 0) + ln(0, 470, 800, 470, INK, 4)
b += rect(150, 120, 100, 350, '#e8d4ae', 5) + rect(550, 120, 100, 350, '#e8d4ae', 5) + rect(120, 100, 560, 40, '#d9bf8a', 5, 6) + poly([(290, 100), (400, 54), (510, 100)], '#e8793b', 5)
b += rect(250, 190, 300, 280, '#2b2f45', 4)
def flower(x, y, col, r=17): return circ(x, y, r, col, 3) + circ(x, y, r * .4, '#d9742a' if col == YEL else '#b94a1a', 0)
def garland(x1, y1, x2, y2, sag, n, start):
    s = ''
    for k in range(n + 1):
        t = k / n; x = x1 + (x2 - x1) * t; y = y1 + (y2 - y1) * t + sag * 4 * t * (1 - t)
        s += flower(x, y, (ORG, YEL)[(k + start) % 2])
    return s
b += garland(120, 150, 680, 150, 70, 20, 0)
for x in (170, 630):
    for k in range(6): b += flower(x, 190 + k * 44, (ORG, YEL)[k % 2]) + (ln(x, 170, x, 190, INK, 2) if k == 0 else '')
for x in (300, 400, 500):
    b += ln(x, 150, x, 168, INK, 2)
    for k in range(5): b += flower(x, 178 + k * 36, (YEL, ORG)[(k + x // 100) % 2], 15)
b += txt(400, 540, 'orange and yellow marigolds, strung in garlands', 22)
put(U, 'spot.4', b + title('Marigold garlands at the gate'))

# ---- rangoli close up and far
U = 'sci.light.colour.L4'
b = rect(30, 80, 360, 380, '#2b2f45', 4, 10) + rect(410, 80, 360, 380, '#2b2f45', 4, 10)
rows = 8
for r in range(rows):
    for c in range(8):
        x, y = 62 + c * 42, 112 + r * 44
        col = RED if (r + c) % 2 == 0 else YEL
        b += circ(x, y, 14, col, 2)
b += rect(430, 100, 320, 340, '#f28c28', 0, 6, 'opacity=".85"')
b += f'<rect x="430" y="100" width="320" height="340" rx="6" fill="#ee9a22" opacity="1"/>' + f'<rect x="430" y="100" width="320" height="340" rx="6" fill="url(#none)" />' if False else ''
b += '<clipPath id="far"><rect x="412" y="82" width="356" height="376" rx="8"/></clipPath><filter id="bl" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="14"/></filter><g clip-path="url(#far)"><g filter="url(#bl)">' + ''.join(f'<circle cx="{450+c*42}" cy="{112+r*44}" r="15" fill="{(RED, YEL)[(r+c)%2]}"/>' for r in range(-1, 10) for c in range(-1, 9)) + '</g></g>'
b += txt(210, 500, 'close up: red dots and yellow dots', 22) + txt(590, 500, 'from far: one orange', 22) + txt(400, 560, 'the same rangoli, nothing changed but the distance', 21)
put(U, 'spot.5', b + title('A rangoli of two colours'))

# ---- fingertip tapping water in a tray
U = 'sci.light.lasers.L4'
b = poly([(80, 300), (720, 300), (680, 520), (120, 520)], '#e1e4ed', 5) + elp(400, 360, 300, 90, '#9fd0f2', 4)
b += ''.join(f'<ellipse cx="420" cy="370" rx="{r}" ry="{r*.3}" fill="none" stroke="{W}" stroke-width="4" opacity="{1-k*.15}"/>' for k, r in enumerate((26, 62, 104, 150, 200, 250)))
b += finger(420, 150, 1.1, 0) + pth('M394,247 q-6,18 6,26', 'none', 0) if False else finger(420, 250, 1.0, 0)
b += circ(420, 372, 6, W, 2)
b += txt(520, 480, 'rings spread out', 24, a='start') + arrow(570, 462, 540, 410, INK, 3) + txt(390, 245, 'a fingertip taps the water', 24, a='end')
put(U, 'setup.a1.0', b + title('Tap the water'))

# ---- torch on the shiny side of a disc
U = 'sci.light.lasers.L4'
b = rect(520, 60, 270, 480, '#e8dfc9', 5, 4) + rect(0, 520, 800, 80, '#c9a778', 0) + ln(0, 520, 800, 520, INK, 4)
b += rect(60, 400, 90, 36, '#e8793b', 4, 6) + poly([(150, 394), (180, 380), (180, 456), (150, 442)], '#c9ced9', 4)
b += poly([(180, 395), (330, 395), (330, 440), (180, 440)], '#fff3b0', 0, 'opacity=".55"') if False else ''
b += poly([(180, 395), (340, 340), (340, 500), (180, 440)], '#fff3b0', 0, 'opacity=".6"')
b += poly([(340, 300), (370, 270), (390, 540), (360, 540)], '#9aa0b4', 0) if False else ''
b += f'<g transform="translate(360 390) rotate(-8)">' + elp(0, 0, 30, 118, '#e1e4ed', 5) + elp(0, 0, 22, 108, '#f3f6fb', 3) + elp(0, 0, 6, 22, '#e8dfc9', 3) + ln(-6, -90, -6, 80, W, 5) + '</g>'
b += poly([(345, 330), (530, 160), (530, 260), (370, 400)], '#fff3b0', 0, 'opacity=".5"')
b += elp(600, 210, 75, 55, '#fff3b0', 4, -10) + elp(600, 210, 44, 30, W, 0, -10)
b += rect(352, 490, 16, 30, '#e8793b', 3, 3)
b += txt(110, 360, 'torch', 24) + txt(380, 560, 'shiny side of a disc', 24) + txt(640, 330, 'light patch on the wall', 22)
put(U, 'setup.a2.0', b + title('Shine the torch on the disc'))

# ---- drop on a phone screen with coloured stripes
U = 'sci.light.light-fingerprints.L5'
b = phone(120, 70, 250, 480, '#1f2a5c') + elp(245, 300, 28, 24, '#cfeaff', 3)
b += ln(245, 276, 245, 276, W, 0) + f'<path d="M232,292 q6,-8 14,-6" fill="none" stroke="{W}" stroke-width="4" stroke-linecap="round"/>'
b += f'<g><circle cx="560" cy="300" r="170" fill="#1f2a5c" stroke="{INK}" stroke-width="5"/><clipPath id="cp"><circle cx="560" cy="300" r="164"/></clipPath><g clip-path="url(#cp)">'
cols = ('#8a4fb3', '#4a5fd0', '#4aa3df', '#5fae4e', '#f6c744', '#f28c28', '#e8593b')
b += ''.join(f'<rect x="{390+k*(340/7)}" y="130" width="{340/7+1}" height="340" fill="{c}"/>' for k, c in enumerate(cols))
b += '</g></g>'
b += ln(270, 292, 400, 200, INK, 3, '8 7') + ln(266, 312, 420, 380, INK, 3, '8 7')
b += txt(245, 590, 'a drop on the screen', 22) + txt(580, 520, 'looked at closely: tiny stripes', 21) + elp(245, 300, 28, 24, 'none', 3)
put(U, 'spot.4', b + title('A drop on a phone screen'))

# ---- beams from a high window
U = 'sci.light.what-is-light.L3'
b = rect(0, 0, 800, 600, '#4a4f6a', 0) + rect(0, 470, 800, 130, '#6b5a47', 0) + ln(0, 470, 800, 470, INK, 4)
b += rect(40, 60, 160, 150, '#2b2f45', 5) + rect(54, 74, 132, 122, '#fff3b0', 3) + ln(120, 74, 120, 196, '#2b2f45', 5) + ln(54, 135, 186, 135, '#2b2f45', 5)
for x0, x1 in ((54, 20), (120, 150), (186, 190)): pass
for (ax, bx, ex) in ((60, 110, 470), (110, 160, 580), (160, 195, 690)):
    b += poly([(ax, 150), (bx + 10, 150), (ex + 80, 470), (ex - 60, 470)], '#fff3b0', 0, 'opacity=".28"')
b += ''.join(circ(x, y, 3, '#fff3b0', 0) for x, y in ((260, 240), (330, 290), (400, 330), (470, 300), (520, 380), (300, 380), (600, 420), (380, 220), (440, 400)))
b += plain(540, 140, "straight beams of light", 24, W) + arrow(520, 150, 420, 230, W, 3) + plain(400, 570, 'a dim room with a high window', 22, W)
put(U, 'spot.6', b + plain(400, 40, 'Beams across a dim room', 26, W, 'middle', 700))

# ---- brass lamp, bell metal bowl, temple bell
U = 'sci.materials.using-materials.L4'
b = rect(0, 0, 800, 600, '#e8dfc9', 0) + rect(40, 420, 720, 36, '#a8794a', 5, 4) + rect(70, 456, 20, 110, '#8a5a33', 4) + rect(710, 456, 20, 110, '#8a5a33', 4)
BR, BM = '#e0a81a', '#8a7a68'
# lamp
b += pth('M110,420 v-20 q50,-18 100,0 v20Z', BR, 4) + pth('M140,400 q0,-90 30,-90 q30,0 30,90Z', BR, 4) if False else ''
b += poly([(100, 420), (115, 395), (205, 395), (220, 420)], BR, 4) + rect(150, 330, 20, 66, BR, 4) + pth('M120,330 q40,40 80,0 l-14,-26 h-52Z', BR, 4) + flame(160, 308, .5, '#f28c28')
b += pth('M104,300 q10,-30 20,0', 'none', 0)
# bowl
b += pth('M300,360 h190 q-10,60 -95,60 q-85,0 -95,-60Z', BM, 4) + elp(395, 360, 95, 14, '#b3a590', 4) + ln(320, 380, 345, 408, '#cfc3ad', 5)
# bell hung from a bar
b += rect(540, 100, 220, 20, '#6b4a2e', 4, 4) + ln(650, 120, 650, 170, INK, 5) + pth('M650,170 q-6,0 -10,10 h20 q-4,-10 -10,-10', BR, 3) + pth('M590,300 q4,-124 60,-124 q56,0 60,124 q18,12 18,20 h-156 q0,-8 18,-20Z', BR, 4) + elp(650, 322, 78, 12, '#b78510', 4) + circ(650, 346, 12, BR, 4) + ln(610, 230, 604, 290, '#f6d98a', 6)
b += txt(160, 480, 'brass lamp', 22) + txt(395, 480, 'bell metal bowl', 22) + txt(650, 400, 'temple bell', 22)
put(U, 'spot.3', b + title('Metal things on a shelf'))

# ---- coir doormat with a coconut
U = 'sci.materials.what-is-it-made-of.L3'
b = rect(0, 0, 800, 600, '#e8d4ae', 0) + rect(0, 0, 800, 180, '#d9bf8a', 0) + ln(0, 180, 800, 180, INK, 4)
b += rect(240, 70, 320, 110, '#a8794a', 5, 4) + circ(520, 125, 10, '#e0a81a', 3)
b += poly([(120, 520), (680, 520), (610, 270), (190, 270)], '#8a5a33', 5)
rnd = random.Random(9)
for _ in range(330):
    t = rnd.random(); u = rnd.random(); y = 270 + t * 250; x0 = 190 - 70 * t; x1 = 610 + 70 * t; x = x0 + (x1 - x0) * u
    a = rnd.uniform(-.6, .6); b += ln(f'{x:.0f}', f'{y:.0f}', f'{x+math.sin(a)*14:.0f}', f'{y+math.cos(a)*14:.0f}', rnd.choice(('#6b4a2e', '#a8794a', '#c9a778')), 3)
b += poly([(120, 520), (680, 520), (610, 270), (190, 270)], 'none', 5)
b += circ(560, 470, 56, '#7b5230', 5) + ''.join(ln(560 + math.cos(a) * 40, 470 + math.sin(a) * 40, 560 + math.cos(a) * 52, 470 + math.sin(a) * 52, '#a8794a', 3) for a in [k * .5 for k in range(13)])
b += circ(545, 455, 7, '#3b2514', 2) + circ(572, 455, 7, '#3b2514', 2) + circ(558, 478, 7, '#3b2514', 2)
b += txt(400, 585, 'a brown coir doormat, and a coconut beside it', 22)
put(U, 'spot.7', b + title('A coir doormat'))

# ---- dodder on a hedge
U = 'sci.microorganisms.parasites.L3'
b = sky('#cfeaff') + rect(0, 520, 800, 80, '#8a5a33', 0) + ln(0, 520, 800, 520, INK, 4)
rnd = random.Random(21)
hedge = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="{INK}" stroke-width="3" transform="rotate({r} {x} {y})"/>' for x, y, rx, ry, r, c in ((rnd.randint(60, 740), rnd.randint(190, 500), 26, 13, rnd.randint(0, 180), rnd.choice(('#3f9a3a', '#5fae4e', '#2f8f3a'))) for _ in range(150)))
b += hedge
for k in range(9):
    pts_ = [(rnd.randint(70, 730), rnd.randint(200, 500)) for _ in range(7)]
    d = f'M{pts_[0][0]},{pts_[0][1]}' + ''.join(f' Q{pts_[i][0]},{pts_[i][1]} {(pts_[i][0]+pts_[i+1][0])//2},{(pts_[i][1]+pts_[i+1][1])//2}' for i in range(1, 6))
    b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#f2c230" stroke-width="3.5" stroke-linecap="round"/>'
b += txt(400, 575, 'tangled yellow threads wrapped round a green hedge', 22)
put(U, 'spot.4', b + title('Dodder on a hedge'))

# ---- twenty dough balls
U = 'sci.mind.brain-and-nerves.L5'
b = rect(30, 220, 740, 180, '#e1e4ed', 5, 90) + rect(50, 240, 700, 140, '#f3f6fb', 3, 70)
for i in range(20):
    x = 85 + i * 33.5; b += circ(x, 310, 15, '#f0d9a8', 3)
b += ''.join(plain(85 + k * 33.5, 360, str(k + 1), 15, '#6a6f8a', 'middle', 700) if k % 5 == 4 else '' for k in range(20))
b += txt(400, 460, 'twenty small balls of dough, in a row on a plate', 24)
put(U, 'setup.a2.0', b + title('Count out twenty'))

# ---- phone with three suggested words
U = 'sci.mind.brains-and-computers.L5'
b = phone(230, 50, 340, 520, W)
b += rect(250, 90, 300, 100, '#f3f6fb', 2, 6) + plain(266, 130, 'I am going to the', 26, INK, 'start', 600) + rect(466, 108, 3, 30, '#4a87b8', 0)
b += rect(250, 215, 300, 54, '#e1e4ed', 2, 4) + ln(350, 222, 350, 262, '#9aa0b4', 2) + ln(450, 222, 450, 262, '#9aa0b4', 2)
for x, w_ in ((300, 'market'), (400, 'park'), (500, 'shop')): b += plain(x, 252, w_, 22, INK, 'middle', 600)
for r in range(3):
    n = (10, 9, 7)[r]
    for k in range(n): b += rect(252 + (300 - n * 29.5) / 2 + k * 29.5, 300 + r * 62, 26, 52, '#c9ced9', 2.5, 5)
b += rect(300, 490, 200, 36, '#c9ced9', 2.5, 5) + arrow(180, 235, 245, 240, INK, 4) + txt(160, 215, 'three words', 22, a='end') if False else rect(300, 490, 200, 36, '#c9ced9', 2.5, 5) + txt(170, 215, 'three', 22, a='end') + txt(170, 241, 'suggested', 22, a='end') + txt(170, 267, 'words', 22, a='end') + arrow(180, 240, 246, 240, INK, 4)
put(U, 'spot.0', b)

# ---- bowl of mixed paper pieces with letters
U = 'sci.evolution.human-origins.L5'
b = ''
b += pth('M100,300 q300,50 600,0 q-20,200 -300,200 q-280,0 -300,-200Z', '#d9bf8a', 5)
rnd = random.Random(2)
for k in range(26):
    x = 175 + (k % 7) * 75 + rnd.randint(-14, 14); y = 262 + (k // 7) * 22 + rnd.randint(-6, 6); r = rnd.randint(-35, 35)
    b += f'<g transform="translate({x} {y}) rotate({r})">' + rect(-34, -15, 68, 30, W, 3, 3) + plain(0, 9, rnd.choice('ABCDEFGHKLMNPRSTU'), 24, INK, 'middle', 800) + '</g>'
b += txt(400, 560, 'a bowl full of mixed short paper pieces, each with a letter', 22)
put(U, 'setup.a3.1', b + title('Mix the paper pieces'))

# ---- rice fields through a train window
U = 'sci.food.where-food-comes-from.L3'
b = sky('#cfeaff') + poly([(0, 300), (800, 300), (800, 600), (0, 600)], '#7ccf5a', 0)
rnd = random.Random(8)
for k in range(8):
    y = 300 + k * k * 4.6 + k * 6; h = 14 + k * 8
    for j in range(6):
        x = rnd.randint(-40, 760); w_ = rnd.randint(120, 260)
        b += rect(x, y, w_, h, '#8fe05a' if (j + k) % 2 else '#6fc84a', 0) if False else ''
b += ''.join(f'<rect x="{x}" y="{y}" width="{w_}" height="{h}" rx="6" fill="{"#9ad9f2" if k%2==0 else "#6fcf48"}"/>' for k in range(7) for x, y, w_, h in ((-20 + k * 30, 305 + k * k * 5 + k * 8, 300, 8 + k * 6), (320 + k * 20, 305 + k * k * 5 + k * 8, 330, 8 + k * 6)))
b += ''.join(circ(x, 250 + rnd.randint(-6, 6), 0, 'none', 0) for x in range(10))
b += pth('M0,300 q100,-30 200,0 t200,0 t200,0 t200,0', '#5fae4e', 3) + ''.join(ln(x, 300, x, 262, '#6b4a2e', 5) + pth(f'M{x},262 q-26,-10 -34,10 M{x},262 q26,-10 34,10 M{x},262 v-26', 'none', 4, 'style="stroke:#2f8f3a"') for x in (90, 300, 560, 700))
b += poly([(100, 100), (240, 80), (320, 110), (250, 140), (150, 140)], W, 0, 'opacity=".9"') + poly([(520, 70), (650, 60), (700, 90), (620, 110), (540, 110)], W, 0, 'opacity=".9"')
# window frame
b += f'<path d="M0,0 H800 V600 H0Z M70,60 V540 H730 V60Z" fill="#6b4a2e" fill-rule="evenodd" stroke="{INK}" stroke-width="5"/>' + rect(70, 60, 660, 480, 'none', 5) + ln(70, 480, 730, 480, INK, 4) + rect(40, 520, 720, 60, '#a8794a', 4, 4) if False else ''
b += f'<path d="M0,0 H800 V600 H0Z M70,60 H730 V500 H70Z" fill="#6b4a2e" fill-rule="evenodd" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + rect(40, 500, 720, 70, '#a8794a', 5, 4)
b += ''.join(ln(x, 60, x, 500, '#2b2f45', 5) for x in (215, 360)) if False else ''
b += txt(400, 545, 'bright green flooded rice fields, seen from a train window', 22)
put(U, 'spot.2', b + title('Rice fields from a train'))

# ---- rotting mango, ants
U = 'sci.ecology.cycles-and-decomposers.L4'
b = rect(0, 0, 800, 600, '#c9e6a8', 0) + rect(0, 420, 800, 180, '#8a5a33', 0) + ln(0, 420, 800, 420, INK, 4)
b += rect(660, 0, 100, 440, '#6b4a2e', 5) + ''.join(elp(x, y, 70, 38, '#4f9a3e', 4, r) for x, y, r in ((620, 70, -20), (760, 90, 20), (690, 20, 0)))
b += '<g transform="translate(330 470) rotate(-14)">' + pth('M-100,0 C-100,-70 30,-90 95,-30 C125,0 80,70 0,68 C-70,68 -100,45 -100,0Z', '#f2b630', 5) + pth('M-100,0 C-100,-40 -60,-70 -20,-76 C-30,-30 -60,0 -100,0Z', '#8fc04a', 0) + pth('M10,0 C10,-30 60,-40 80,-10 C90,20 50,50 20,40 C0,34 10,10 10,0Z', '#5b3a1e', 0) + pth('M-100,0 C-100,-70 30,-90 95,-30 C125,0 80,70 0,68 C-70,68 -100,45 -100,0Z', 'none', 5) + pth('M-60,-72 q-6,-22 14,-30', 'none', 5, 'stroke="#4f9a3e"') + '</g>'
def ant(x, y, rot=0, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + ''.join(ln(dx, 0, dx + 8, dy, INK, 2.5) for dx in (-8, 0, 8) for dy in (-11, 11)) + circ(-14, 0, 5.5, '#2b2f45', 2) + elp(0, 0, 6.5, 5, '#2b2f45', 2) + elp(14, 0, 9, 6.5, '#2b2f45', 2) + '</g>'
for i, (x, y, r) in enumerate(((570, 438, 180), (535, 462, 160), (500, 492, 165), (470, 520, 145), (430, 545, 150), (385, 560, 160), (520, 440, 200), (475, 466, 190))): b += ant(x, y, r + 0, 1.0)
def fly(x, y):
    return elp(x - 7, y - 5, 9, 5, '#cfeaff', 1.5, -25) + elp(x + 7, y - 5, 9, 5, '#cfeaff', 1.5, 25) + elp(x, y, 6, 8, '#2b2f45', 2) + circ(x, y - 9, 4.5, '#2b2f45', 1.5)
b += fly(300, 360) + fly(370, 340) + fly(335, 320)
b += txt(560, 395, 'a stream of ants', 22) + txt(250, 300, 'flies', 22) + txt(400, 590, 'a rotting mango on the ground under the tree', 22, W) if False else txt(560, 395, 'a stream of ants', 22) + txt(335, 300, 'flies', 22) + plain(400, 590, 'a rotting mango under a tree', 22, W)
put(U, 'spot.5', b + title('A rotting mango'))

# ---- laptop-free: sixteen? skipped
#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

"""Code-drawn single objects, setups and diagrams (batch h553): Science 'Spot it around you' and set-up step pictures.
python3 app/build/drawings_py/map_h553.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK

W, CREAM = '#ffffff', '#fff6e0'
STEEL, STEEL2, BLUE, WATER = '#c9d1da', '#9aa6b4', '#4aa3df', '#bfe3f5'
RED, ORG, YEL, GREEN, BROWN, WOOD = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#a0693a', '#c9a36a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def Pa(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def L(x1, y1, x2, y2, sw=4, col=INK, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def AR(x1, y1, x2, y2, col=INK, sw=5):
    a = math.atan2(y2 - y1, x2 - x1); n = 15
    h = [(x2, y2), (x2 - n * math.cos(a - .5), y2 - n * math.sin(a - .5)), (x2 - n * math.cos(a + .5), y2 - n * math.sin(a + .5))]
    return L(x1, y1, x2 - n * .7 * math.cos(a), y2 - n * .7 * math.sin(a), sw, col) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return T(400, 40, s, 't')
def sub(s, y=580): return T(400, y, s, 's')
def table(x, y, w, h=20, col=WOOD): return R(x, y, w, h, col, 4)
def sun(x, y, r=34):
    return ''.join(L(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), 5, '#f2a516') for a in [k * math.pi / 6 for k in range(12)]) + C(x, y, r, '#ffd84a')
def cloud(x, y, s=1, f=W):
    return f'<g transform="translate({x} {y}) scale({s})">' + Pa('M-70,25 C-95,25 -95,-12 -60,-12 C-60,-45 -15,-55 0,-28 C20,-52 70,-40 62,-5 C95,-5 95,25 65,25Z', f) + '</g>'
def bulb(x, y, on=False, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + Pa('M-16,22 C-40,0 -34,-40 0,-44 C34,-40 40,0 16,22Z', '#ffe27a' if on else '#e6edf2')
            + R(-14, 22, 28, 16, STEEL2, 3) + R(-11, 38, 22, 8, '#6b7482', 3) + Pa('M-8,22 L-8,2 L0,12 L8,2 L8,22', 'none', 3) + '</g>')
def grid(x, y, w, h, n, m, col='#8fb3d9', sw=1.5):
    return ''.join(L(x + w * i / n, y, x + w * i / n, y + h, sw, col) for i in range(n + 1)) + ''.join(L(x, y + h * j / m, x + w, y + h * j / m, sw, col) for j in range(m + 1))
def paper(x, y, w, h, extra=''): return R(x, y, w, h, '#fffdf5', 4, 3, extra)

# 1 rainwater harvesting: tilted tray, half-bottle gutter, covered jar
U = 'sci.water.rainwater-harvesting.L3'
b = table(40, 520, 720)
b += R(500, 340, 120, 180, '#e6f2f6', 16, 4, 'fill-opacity=".8"') + R(512, 450, 96, 62, WATER, 8, 0) + R(490, 336, 140, 14, '#f2e4c8', 6)
b += P([(130, 190), (470, 262), (460, 296), (120, 224)], '#7ec3e8', 4)
b += P([(450, 262), (560, 300), (556, 326), (440, 292)], '#e6f2f6', 4) + Pa('M452,278 L556,312', 'none', 5, BLUE)
b += L(250, 130, 250, 170, 5, BLUE) + AR(250, 135, 250, 185, BLUE, 5) + T(250, 115, 'Rain falls here', 's')
b += T(230, 310, 'Tilted tray', 's') + T(520, 230, 'Half-bottle gutter', 's') + T(690, 430, 'Jar with', 's') + T(690, 458, 'a cover', 's') + AR(650, 400, 628, 342, INK, 3)
b += AR(500, 240, 520, 288, INK, 3)
put(U, 'setup.p1.1', b + title('A tray, a gutter and a jar') + sub('The tray slopes into the gutter, and the gutter into the jar', 592))

# 2 saving water spot.2: thin pipe pouring at the top of a building
U = 'sci.water.saving-water.L3'
b = R(220, 120, 300, 440, '#e8c9a4', 4)
for r in range(5):
    for c in range(3):
        b += R(250 + c * 90, 160 + r * 80, 56, 50, '#9fd4f0', 3, 3.5)
b += R(205, 106, 330, 20, '#b9b4a6', 4) + R(560, 540, 160, 20, '#8a7a62', 4)
b += R(500, 110, 80, 14, STEEL2, 4) + R(570, 110, 14, 22, STEEL2, 4)
b += ''.join(L(577, 140 + i * 40, 577, 160 + i * 40, 7, BLUE) for i in range(10)) + E(577, 548, 36, 10, '#7ec3e8', 3)
b += T(660, 250, 'Thin pipe,', 's') + T(660, 278, 'water pouring', 's')
put(U, 'spot.2', b + title('Water pouring from a pipe at the top') + sub('An apartment building seen from the street', 592))

# 3 spot.3 bucket with drips
b = R(0, 470, 800, 130, '#e3d3a0', 0, 0) + L(0, 470, 800, 470, 4)
b += P([(280, 330), (520, 330), (490, 520), (310, 520)], '#4aa3df') + E(400, 330, 120, 22, '#2f82bd') + E(400, 328, 108, 15, '#7ec3e8', 3)
b += Pa('M285,350 C250,300 280,250 400,255 C520,250 550,300 515,350', 'none', 6)
b += R(420, 100, 20, 120, STEEL, 6) + R(415, 90, 30, 16, STEEL2, 4) + Pa('M420,220 L440,220 L440,235 L420,235Z', STEEL2, 3)
b += ''.join(Pa(f'M{x},{y} C{x-7},{y+16} {x-7},{y+26} {x},{y+28} C{x+7},{y+26} {x+7},{y+16} {x},{y}Z', '#4aa3df', 3) for x, y in ((430, 252),(430, 300)))
b += T(430, 140, '') + T(640, 190, 'Thin pipe', 's') + L(575, 190, 447, 190, 3) + T(660, 520, 'Blue bucket', 's') + T(140, 540, 'Kitchen floor', 's')
put(U, 'spot.3', b + title('A pipe dripping into a bucket') + sub('Drip, drip, drip: it all adds up', 575))

# 5 climate science spot.4 two night scenes
U = 'sci.weather.climate-science.L5'
def star(x, y, r=9):
    ps = [(x + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5)) for i in range(10)]
    return P(ps, '#ffe27a', 2.5)
b = R(30, 80, 360, 440, '#3b4a7a', 14) + R(410, 80, 360, 440, '#1f2a5c', 14)
b += cloud(210, 230, 1.6, '#aeb7c9') + cloud(130, 340, 1.0, '#8d97ae') + cloud(300, 330, 1.1, '#8d97ae') + Pa('M60,500 L360,500', 'none', 0)
b += ''.join(star(x, y, r) for x, y, r in ((470, 150, 12), (560, 220, 9), (640, 130, 14), (710, 250, 10), (520, 330, 11), (620, 360, 9), (700, 420, 12), (480, 440, 9), (580, 460, 12), (440, 250, 8)))
b += C(700, 140, 0, 'none', 0) + T(210, 555, 'Cloudy night', 's') + T(590, 555, 'Clear night', 's')
put(U, 'spot.4', b + title('Two nights, side by side'))

# 6 clouds-and-rain spot.1 washing line
U = 'sci.weather.clouds-and-rain.L3'
b = R(60, 110, 16, 440, '#8a7a62', 4) + R(724, 110, 16, 440, '#8a7a62', 4) + Pa('M76,140 Q400,200 724,140', 'none', 4, '#6a5a44')
def cloth(x, y, w, h, col, sway, stripe=False):
    d = f'M{x},{y} L{x+w},{y} L{x+w+sway},{y+h} L{x+sway},{y+h}Z'
    return Pa(d, col, 4) + (''.join(L(x + sway * (k / 5) + 0, y + h * k / 5 + 4, x + w + sway * (k / 5), y + h * k / 5 + 4, 3, '#fff') for k in (1, 2, 3, 4)) if stripe else '')
def shirt(x, y, col, s):
    return (f'<g transform="translate({x+s*0} {y})">' + Pa('M0,0 L-48,18 L-36,48 L-20,40 L-24,130 L24,130 L20,40 L36,48 L48,18 L0,0Z' if False else 'M-18,0 L-52,22 L-38,54 L-22,44 L-26,140 L26,140 L22,44 L38,54 L52,22 L18,0 Q0,16 -18,0Z', col, 4) + '</g>')
sy = lambda x: 140 + 60 * (1 - ((x - 400) / 324) ** 2) * 0.58 + 0
b += shirt(160, 178, '#e8593b', 1) + cloth(230, 190, 90, 150, '#4aa3df', 14, True) + shirt(400, 190, '#f6c744', 1) + cloth(470, 188, 90, 160, '#5fae4a', 18, True) + shirt(640, 178, '#8a4fb3', 1)
b += ''.join(R(x - 6, y, 12, 20, '#8a7a62', 3) for x, y in ((130, 160), (190, 158), (240, 178), (310, 180), (370, 178), (430, 180), (480, 178), (550, 176), (610, 166), (670, 160)))
b += AR(90, 450, 200, 450, '#6a7a8a', 5) + AR(100, 490, 170, 490, '#6a7a8a', 5) + T(300, 470, 'A gentle breeze', 's')
put(U, 'spot.1', b + title('Washing on the line') + sub('Shirts and towels moving in the breeze', 585))

# 7 monsoon p1.0 notebook page, seven rows two columns
U = 'sci.weather.monsoon-and-oceans.L5'
b = R(150, 70, 500, 500, '#fffdf5', 10) + ''.join(C(150, 100 + i * 52, 7, '#8a7a62', 3) for i in range(9))
b += R(200, 110, 400, 56, '#f6e6b0', 0, 3) + T(300, 148, 'Town A', 's') + T(500, 148, 'Town B', 's') + T(236, 148, '', 's')
for i in range(7):
    y = 166 + i * 50
    b += R(200, y, 80, 50, W, 0, 3) + R(280, y, 160, 50, W, 0, 3) + R(440, y, 160, 50, W, 0, 3) + T(240, y + 33, f'Day {i + 1}', 's')
put(U, 'setup.p1.0', b + title('A page for seven days') + sub('Two columns, one for each town', 592))

# 8 monsoon ch1.1 tray with card dividers with gaps at bottom
b = R(90, 380, 620, 120, '#d9eef9', 12) + R(105, 440, 590, 48, WATER, 8, 0) + R(90, 380, 620, 120, 'none', 12)
for x in (230, 400, 570):
    b += R(x - 5, 250, 10, 180, '#f2e4c8', 2, 4)
b = b
b += T(400, 215, 'Card dividers, each with a gap at the bottom', 's') + T(160, 540, 'Water in tray', 's')
b += AR(160, 470, 215, 470, BLUE, 5) + AR(250, 470, 385, 470, BLUE, 5)
put('sci.weather.monsoon-and-oceans.L5', 'setup.ch1.1', b + title('Dividers across the tray') + sub('Water can pass only through the gaps at the bottom', 590))

# 9 weather a1.0 steel dabba with chana, lid pressed on
b = table(80, 500, 640)
b += Pa('M250,340 L250,470 A150,28 0 0 0 550,470 L550,340', STEEL, 4)
b += Pa('M270,420 L270,470 A130,24 0 0 0 530,470 L530,420Z', '#fffdf5', 3) + ''.join(E(x, y, 14, 10, '#d9a85a', 3) for x, y in ((330, 480), (372, 490), (420, 486), (462, 482), (396, 470), (350, 468)))
b += E(400, 340, 150, 28, STEEL2) + E(400, 334, 150, 28, STEEL) + E(400, 322, 156, 30, '#dfe5ea') + E(400, 316, 140, 22, 'none', 3) + R(385, 292, 30, 12, STEEL2, 5)
b += AR(400, 170, 400, 270, INK, 5) + T(400, 150, 'Press the lid on tight', 's') + T(400, 545, 'A few chana inside the steel dabba', 's')
b += T(660, 450, 'cut-away', 's') + L(600, 440, 545, 450, 3)
put('sci.weather.weather.L4', 'setup.a1.0', b + title('Chana in a closed dabba') + sub('Lid pressed on tight', 585))

# 10 air spot.1 water poured into steel vessel of rice with bubbles
U = 'sci.air.air-around-us.L3'
b = Pa('M230,300 L250,500 A150,26 0 0 0 550,500 L570,300', STEEL, 4) + E(400, 300, 170, 30, STEEL2) + E(400, 304, 156, 24, '#f4efe0', 4)
b += E(400, 310, 140, 18, '#bfe3f5', 0, 'fill-opacity=".7"')
for x, y in ((320, 306), (360, 316), (410, 304), (450, 316), (480, 306), (380, 296)): b += E(x, y, 14, 6, '#fffdf5', 2.5)
for x, y, r in ((340, 280, 7), (380, 262, 9), (430, 250, 6), (470, 270, 8), (410, 222, 5)): b += C(x, y, r, 'none', 3, 'stroke-opacity=".8"')
b += f'<g transform="rotate(-35 600 130)">' + R(540, 90, 110, 100, '#e8593b', 10) + Pa('M650,110 C690,110 690,170 650,170', 'none', 6) + P([(540, 100), (515, 96), (540, 124)], '#e8593b', 4) + '</g>'
b += Pa('M505,150 C490,190 480,230 470,262', 'none', 6, BLUE)
b += T(680, 230, 'Jug of water', 's') + T(400, 548, 'Steel vessel of rice', 's')
put(U, 'spot.1', b + title('Bubbles rise as the water goes in') + sub('The rice grains have air between them', 588))

# 11 animal-societies L4 spot.2 door frame with mud tubes
U = 'sci.animal-behaviour.animal-societies.L4'
b = R(150, 60, 70, 490, '#a77d44', 0) + R(580, 60, 70, 490, '#a77d44', 0) + R(150, 60, 500, 70, '#a77d44', 0) + R(0, 550, 800, 10, '#8a7a62', 0)
for k in range(8): b += L(160, 100 + k * 60, 210, 120 + k * 60, 2, '#7d5a30')
for x, w in ((190, 12), (175, 9), (205, 9)): b += Pa(f'M{x},550 L{x},330 C{x},300 {x+14},290 {x+14},260 L{x+14},220', 'none', w, '#8a5a2e')
b += Pa('M190,550 L190,330 C190,300 204,290 204,260 L204,220', 'none', 12, '#8a5a2e', '') + Pa('M175,550 L175,420 L180,380', 'none', 8, '#8a5a2e') + Pa('M200,550 L200,470', 'none', 8, '#6b4423')
b += T(400, 250, 'Narrow brown mud tubes', 's') + AR(330, 270, 222, 340, INK, 3) + T(400, 330, 'running up the door frame', 's')
put(U, 'spot.2', b + title('Mud tubes on a door frame') + sub('A wooden door frame, seen from the front', 593))

# 12 immune spot.1 vaccine booklet
U = 'sci.body.immune-system.L4'
b = f'<g transform="rotate(-6 400 320)">' + R(210, 90, 380, 460, '#4aa3df', 14) + R(235, 120, 330, 400, '#fffdf5', 6, 3)
b += T(400, 170, 'Vaccination card', 's') + L(260, 190, 540, 190, 3)
for i in range(5):
    y = 215 + i * 55
    b += R(258, y, 70, 42, W, 2, 3) + Pa(f'M338,{y+30} C360,{y+8} 380,{y+40} 400,{y+20} S450,{y+34} 470,{y+24}', 'none', 2.5, '#2a4a8a') + (f'<circle cx="500" cy="{y+21}" r="18" fill="none" stroke="#c0392b" stroke-width="3" stroke-opacity=".8"/>' if i else '')
b += '</g>'
b += T(400, 592, 'Dates, stamps and handwriting', 's')
put(U, 'spot.1', b + title('A small folded booklet of dates'))

# 13 kitchen science a2.0 two jars, water and oil
U = 'sci.changes.kitchen-science.L5'
def jar(x, label):
    j = R(x - 80, 190, 160, 250, '#eef6f8', 18, 4, 'fill-opacity=".5"') + R(x - 72, 340, 144, 92, '#9fd4f0', 12, 0) + R(x - 72, 290, 144, 50, '#f6c744', 0, 0) + R(x - 80, 190, 160, 250, 'none', 18, 4) + R(x - 90, 170, 180, 22, '#f2e4c8', 6)
    return j + L(x - 72, 290, x + 72, 290, 2) + T(x, 480, label, 's')
b = table(60, 440, 680, 20) + R(0, 0, 0, 0, 'none', 0, 0) + jar(220, 'Jar 1') + jar(580, 'Jar 2')
b += T(400, 130, 'Each jar holds 2 spoons of water and 2 of oil', 's') + T(400, 540, 'Oil floats on top', 's') + T(400, 575, 'water sits underneath', 's')
put(U, 'setup.a2.0', b + title('Two jars, same amounts'))
# fix: table drawn under jars

# ---------- batch 3: electricity and energy ----------
# pylon with insulator discs
U = 'sci.electricity.current-and-resistance.L5'
b = R(0, 540, 800, 60, '#9ad07a', 0, 0) + L(0, 540, 800, 540, 4)
b += Pa('M300,540 L370,150 L430,150 L500,540', 'none', 8, '#7d8794') + Pa('M345,380 L455,380 M330,460 L470,460 M360,270 L440,270', 'none', 6, '#7d8794')
b += Pa('M345,380 L420,270 M455,380 L380,270 M330,460 L400,380 M470,460 L400,380 M330,460 L440,380 M470,460 L360,380', 'none', 4, '#7d8794')
b += Pa('M370,150 L400,100 L430,150', 'none', 8, '#7d8794') + Pa('M340,190 L460,190', 'none', 8, '#7d8794') + Pa('M395,190 L330,190', 'none', 0)
b += Pa('M120,190 L340,190', 'none', 8, '#7d8794', '') if False else ''
for ax in (340, 460, 400):
    pass
arms = ((120, 215), (680, 215))
b += Pa('M345,200 L90,200', 'none', 8, '#7d8794') + Pa('M455,200 L710,200', 'none', 8, '#7d8794') + Pa('M345,300 L130,300', 'none', 8, '#7d8794') + Pa('M455,300 L670,300', 'none', 8, '#7d8794')
for x, y in ((130, 200), (240, 200), (560, 200), (670, 200), (170, 300), (270, 300), (530, 300), (630, 300)):
    b += L(x, y, x, y + 14, 3) + ''.join(E(x, y + 20 + k * 14, 17 - k * .2, 6, '#9fd4f0', 3) for k in range(5)) + L(x, y + 20 + 5 * 14 - 6, x, y + 96, 3)
b += Pa('M0,296 Q100,330 170,396 M830,296 Q700,330 630,396', 'none', 0)
b += Pa('M0,330 Q85,370 170,394', 'none', 3, INK) + Pa('M800,330 Q715,370 630,394', 'none', 3, INK)
b += T(400, 585, 'Glass discs strung one below another', 's')
put(U, 'spot.2', b + title('A steel pylon with glass discs') + sub('Stacks of discs hang from its arms', 592) if False else b + title('A steel pylon with glass discs'))

# three bulbs, one unscrewed
U = 'sci.electricity.current-and-resistance.L5'
b = Pa('M120,300 L120,430 L680,430 L680,300', 'none', 6, '#6b7482')
b += R(100, 220, 40, 100, '#6b7482', 6) + R(104, 240, 32, 30, '#f6c744', 3) + T(120, 205, 'Battery', 's')
for x, y, on in ((260, 300, False), (400, 300, False), (540, 300, False)):
    b += R(x - 22, y + 10, 44, 24, STEEL2, 4) if x != 400 else R(x - 22, y + 10, 44, 24, STEEL2, 4)
b += Pa('M120,300 L238,300', 'none', 6, '#6b7482') + Pa('M562,300 L680,300', 'none', 6, '#6b7482')
b += bulb(260, 270, False, 1.1) + bulb(540, 270, False, 1.1) + bulb(400, 190, False, 1.1) + AR(400, 225, 400, 260, INK, 4) if False else ''
b = Pa('M120,330 L120,470 L680,470 L680,330', 'none', 6, '#6b7482') + Pa('M120,330 L120,300', 'none', 6, '#6b7482')
b += R(95, 250, 50, 100, '#6b7482', 6) + R(104, 262, 32, 24, '#f6c744', 3) + T(120, 205, 'Battery', 's')
b += R(238, 300, 44, 36, STEEL2, 4) + R(518, 300, 44, 36, STEEL2, 4) + R(378, 300, 44, 36, STEEL2, 4)
b += Pa('M120,250 L120,230 L238,230 L238,300', 'none', 6, '#6b7482') + Pa('M282,318 L378,318', 'none', 6, '#6b7482') + Pa('M422,318 L518,318', 'none', 6, '#6b7482') + Pa('M562,318 L680,318 L680,330', 'none', 6, '#6b7482')
b += bulb(260, 258, False, 1.1) + bulb(540, 258, False, 1.1) + bulb(400, 150, False, 1.1) + AR(400, 205, 400, 285, INK, 4)
b += T(560, 130, 'Bulb unscrewed', 's') + T(400, 520, 'Three bulbs in a row: all dark', 's')
put(U, 'setup.p1.3', b + title('One bulb out of the row') + sub('The ring is broken, so no bulb lights', 585))

# switchboard
U = 'sci.electricity.simple-circuits.L3'
b = R(0, 0, 800, 600, '#e8e0cc', 0, 0) + ''.join(L(0, y, 800, y, 2, '#d3c9ae') for y in range(60, 600, 60))
b += R(160, 130, 500, 230, '#f4f4f0', 18, 5)
for i in range(4):
    x = 190 + i * 88
    b += R(x, 190, 66, 130, '#ffffff', 10, 4) + R(x + 11, 204 + (0 if i % 2 == 0 else 56), 44, 56, '#dfe5ea', 6, 3)
b += R(540, 190, 100, 130, '#ffffff', 12, 4) + C(570, 235, 8, INK, 2) + C(610, 235, 8, INK, 2) + C(590, 280, 9, INK, 2)
b += T(400, 420, 'A row of switches and one socket', 's')
put(U, 'spot.0', b + title('A switchboard on the wall'))

# lightning over sea with palms (made simple)
U = 'sci.electricity.static-and-charge.L3'
b = R(0, 0, 800, 600, '#2a335f', 0, 0) + R(0, 330, 800, 150, '#2f5f8f', 0, 0) + R(0, 460, 800, 140, '#e3d3a0', 0, 0) + Pa('M0,460 Q200,440 400,460 T800,455', '#e3d3a0', 4)
b += cloud(300, 150, 2.0, '#6b7391') + cloud(560, 140, 1.7, '#7a82a1')
b += P([(380, 200), (420, 200), (395, 270), (435, 270), (350, 390), (370, 300), (335, 300)], '#ffe27a', 4)
for x, h, lean in ((110, 250, -30), (680, 230, 24)):
    b += Pa(f'M{x},520 Q{x+lean/2},{520-h/2} {x+lean},{520-h}', 'none', 14, INK) + Pa(f'M{x},520 Q{x+lean/2},{520-h/2} {x+lean},{520-h}', 'none', 8, '#a0693a')
    tx, ty = x + lean, 520 - h
    for a in (-160, -120, -60, -20, 20, 200):
        r = math.radians(a); b += Pa(f'M{tx},{ty} Q{tx+70*math.cos(r)},{ty+60*math.sin(r)-30} {tx+110*math.cos(r)},{ty+80*abs(math.sin(r))*0.4+20}', 'none', 10, INK) + Pa(f'M{tx},{ty} Q{tx+70*math.cos(r)},{ty+60*math.sin(r)-30} {tx+110*math.cos(r)},{ty+80*abs(math.sin(r))*0.4+20}', 'none', 5, GREEN)
put(U, 'spot.4', b + title('Lightning over a dark sea') + sub('Seen from a beach with palm trees', 590))

# mixer grinder back with label 500 W
U = 'sci.energy.energy-around-us.L4'
b = R(0, 0, 800, 600, '#e8e0cc', 0, 0) + R(160, 130, 480, 380, STEEL, 40, 5) + R(190, 160, 420, 320, STEEL2, 30, 3, 'fill-opacity=".35"')
b += R(280, 215, 240, 150, '#f4f4f0', 10, 4) + T(400, 260, 'Mixer grinder', 's') + T(400, 310, '500 W', 't') + L(300, 275, 500, 275, 2) + T(400, 345, 'Power', 's')
b += Pa('M400,510 C400,540 340,545 300,560', 'none', 8, INK) + R(240, 120, 320, 16, '#6b7482', 6) + L(180, 450, 220, 450, 6, '#6b7482') + L(580, 450, 620, 450, 6, '#6b7482')
put(U, 'spot.0', b + title('The back of a mixer grinder') + sub('A silver label shows its power', 592))

# ---------- batch 4 ----------
def sky(): return R(0, 0, 800, 600, '#bfe3f5', 0, 0)
# school roof solar panels and tank
U = 'sci.energy.energy-around-us.L5'
b = sky() + sun(690, 110, 36) + R(120, 420, 560, 160, '#e8c9a4', 0) + R(100, 400, 600, 30, '#b9b4a6', 0)
for r in range(2):
    for c in range(4):
        x = 150 + c * 100; y = 290 + r * 56
        b += P([(x + 14, y), (x + 100, y), (x + 86, y + 50), (x, y + 50)], '#27448a', 3.5) + L(x + 57, y, x + 43, y + 50, 2, '#9fb8e6') + L(x + 7, y + 25, x + 93, y + 25, 2, '#9fb8e6')
b += R(580, 330, 90, 70, '#dfe5ea', 10) + E(625, 330, 45, 12, '#c9d1da') + L(580, 370, 670, 370, 3)
b += T(625, 300, 'Water tank', 's') + T(300, 265, 'Solar panels', 's') + T(400, 500, 'Flat school roof', 's')
put(U, 'spot.3', b + title('Solar panels on a school roof') + sub('Seen from the side', 593))

# pressure cooker on gas stove
U = 'sci.energy.heat-moves.L3'
b = R(100, 430, 600, 70, '#c9d1da', 8) + R(100, 500, 600, 60, '#a8b2be', 0)
b += ''.join(C(x, 465, 7, INK, 2) for x in (180, 620)) + P([(300, 430), (500, 430), (480, 410), (320, 410)], '#6b7482', 4)
b += ''.join(L(x, 412, x, 395, 5, ORG) for x in (350, 400, 450)) + ''.join(Pa(f'M{x},392 C{x-10},375 {x+10},370 {x},350', 'none', 4, ORG) for x in (350, 400, 450)) if False else ''
b += Pa('M345,410 Q350,385 360,400 Q375,375 380,410Z', '#4aa3df', 2.5) + Pa('M425,410 Q430,385 440,400 Q455,375 460,410Z', '#4aa3df', 2.5) + Pa('M385,410 Q392,370 405,410Z', '#f28c28', 2.5)
b += R(250, 220, 300, 170, STEEL, 14) + R(240, 200, 320, 36, STEEL2, 10)
b += R(180, 280, 70, 22, '#2a2a33', 8) + R(550, 280, 70, 22, '#2a2a33', 8)
b += R(380, 168, 40, 36, '#2a2a33', 6) + R(390, 148, 20, 24, '#d9a85a', 4)
b += R(270, 250, 18, 100, '#ffffff', 0, 0, 'fill-opacity=".35"')
b += T(400, 120, 'Whistle', 's') + T(130, 260, 'Black handles', 's') + T(400, 540, 'Pressure cooker on a gas stove', 's')
put(U, 'spot.1', b + title('A pressure cooker on the flame'))

# steaming cup before dark wall
U = 'sci.energy.heat-moves.L5'
b = R(0, 0, 800, 600, '#3b3f5c', 0, 0) + R(0, 470, 800, 130, '#6a5a44', 0, 0) + L(0, 470, 800, 470, 4)
b += Pa('M270,320 L290,460 A80,16 0 0 0 450,460 L470,320Z', '#f4f4f0', 4) + E(370, 320, 100, 18, '#f4f4f0') + E(370, 322, 86, 13, '#b4783a', 3) + Pa('M470,350 C540,340 540,430 462,430', 'none', 12, INK) + Pa('M470,350 C540,340 540,430 462,430', 'none', 6, '#f4f4f0')
b += ''.join(Pa(d, 'none', 8, INK) + Pa(d, 'none', 4, '#ffffff', 'stroke-opacity=".9"') for d in ('M340,290 C300,250 380,220 340,170 C320,140 350,110 340,80', 'M395,290 C355,250 435,220 395,170 C375,140 405,110 395,80'))
b += T(530, 200, 'Curl of steam', 's') + T(370, 520, 'Steaming cup', 's') + T(110, 130, 'Dark wall', 's')
put(U, 'spot.1', b + title('Steam against a dark wall') + sub('The dark wall helps the steam show up', 590))

# wind turbines on hill
U = 'sci.energy.renewable-and-not.L3'
b = sky() + cloud(160, 110, .9) + cloud(620, 90, .8) + Pa('M0,600 L0,430 Q200,330 400,400 Q600,450 800,360 L800,600Z', '#7fbf5e', 4)
def turbine(x, y, h, rot):
    t = R(x - 5, y - h, 10, h, W, 2, 3) + C(x, y - h, 9, W, 3)
    for k in range(3):
        a = math.radians(rot + k * 120)
        t += P([(x, y - h), (x + 6 * math.cos(a + 1.5), y - h + 6 * math.sin(a + 1.5)), (x + 90 * math.cos(a), y - h + 90 * math.sin(a))], W, 3)
    return t
b += turbine(200, 400, 160, 10) + turbine(400, 410, 190, 70) + turbine(600, 410, 160, 40) + turbine(110, 440, 90, 25)
b += T(400, 520, 'Some blades turn, some stand still', 's')
put(U, 'spot.3', b + title('A row of wind turbines') + sub('On a hill: where the wind blows, the blades turn', 590))

# solar street lamp
U = 'sci.energy.renewable-and-not.L3'
b = sky() + sun(110, 100, 36) + R(0, 480, 800, 120, '#8a8d96', 0, 0) + L(0, 480, 800, 480, 4) + ''.join(R(x, 535, 70, 10, W, 0, 0) for x in (60, 260, 460, 660))
b += R(395, 160, 14, 320, '#6b7482', 4) + Pa('M402,170 L520,160', 'none', 14, INK) + Pa('M402,170 L520,160', 'none', 8, '#6b7482')
b += P([(500, 154), (560, 150), (550, 180), (506, 184)], '#ffe27a', 4)
b += P([(300, 90), (440, 70), (480, 120), (320, 140)], '#27448a', 4) + L(370, 80, 400, 130, 2, '#9fb8e6') + L(310, 115, 460, 95, 2, '#9fb8e6')
b += T(640, 110, 'Small panel', 's') + T(640, 138, 'facing the Sun', 's') + AR(560, 125, 478, 118, INK, 3) + T(560, 215, 'Lamp', 's') + T(400, 580, 'Solar street lamp beside a road', 's')
put(U, 'spot.4', b + title('A lamp powered by the Sun'))

# calculator with half of dark strip hidden under card
U = 'sci.energy.using-the-sun.L3'
b = table(60, 500, 680) + R(240, 130, 320, 370, '#4a4f66', 20) + R(262, 152, 276, 80, '#cfe0d0', 6, 3)
for r in range(4):
    for c in range(4): b += R(268 + c * 68, 262 + r * 56, 54, 42, '#e8e0cc', 8, 3)
b += R(300, 168, 100, 48, '#2a2a33', 4, 3) + R(400, 168, 100, 48, '#2a2a33', 4, 0) + R(400, 168, 100, 48, 'none', 4, 3)
b += R(395, 150, 150, 90, '#f6c744', 6, 4) + T(470, 205, 'Card', 's')
b += AR(630, 190, 556, 190, INK, 4) + T(675, 140, 'Dark strip', 's') + T(675, 168, '(solar cell)', 's') + AR(660, 205, 505, 205, INK, 0) if False else ''
b += T(130, 175, 'Dark strip', 's') + T(130, 203, '(solar cell)', 's') + AR(200, 210, 296, 192, INK, 3)
b += T(660, 250, 'Card covers', 's') + T(660, 278, 'half of it', 's') + AR(620, 230, 548, 200, INK, 3)
put(U, 'setup.a4.1', b + title('Half the dark strip under a card') + sub('Same calculator as before', 590))

# candle on brass stand
U = 'sci.changes.reversible-and-irreversible.L4'
b = R(0, 520, 800, 80, '#c9a36a', 0, 0) + L(0, 520, 800, 520, 4)
b += Pa('M320,520 L340,460 L460,460 L480,520Z', '#d9a63a', 4) + R(380, 360, 40, 100, '#d9a63a', 4) + E(400, 360, 70, 16, '#e5b84a') + Pa('M330,470 Q400,430 470,470', 'none', 0)
b += R(360, 150, 80, 220, '#fff4dc', 12) + Pa('M362,200 C364,230 372,236 374,215 M392,170 C392,215 402,215 402,185 M426,200 C426,250 440,250 438,220', 'none', 5, '#fff4dc') if False else R(360, 150, 80, 210, '#fff4dc', 12)
b += Pa('M364,165 L364,215 Q364,240 376,240 Q388,240 388,215 L388,165', '#fff9ec', 3) + Pa('M424,200 L424,300 Q424,322 434,322 Q440,322 440,300', '#fff9ec', 3)
b += E(398, 355, 55, 12, '#fff4dc', 3) + E(335, 468, 0, 0, 'none', 0)
b += L(400, 150, 400, 128, 4) + Pa('M400,128 C375,100 385,70 400,50 C415,70 425,100 400,128Z', '#f6c744', 3) if False else L(400, 150, 400, 128, 4)
b += Pa('M360,380 Q320,400 350,440 Q375,450 380,400', '#fff4dc', 3) + Pa('M440,375 Q480,395 455,445 Q430,455 425,395', '#fff4dc', 3)
b += T(580, 250, 'Drips of wax', 's') + AR(520, 265, 445, 295, INK, 3) + T(220, 330, 'Brass stand', 's') + AR(260, 345, 332, 440, INK, 3) + T(400, 575, 'A white candle', 's')
put(U, 'spot.2', b + title('Wax drips, set hard'))

# inside of kettle with white crust
U = 'sci.chemistry.kinds-of-reactions.L4'
b = Pa('M120,200 C120,150 680,150 680,200 L640,500 C600,560 200,560 160,500Z', STEEL, 4) + E(400, 200, 280, 50, STEEL2) + E(400, 215, 250, 36, '#cfd6dc', 3) + E(400, 440, 220, 60, '#e8e8e0', 4)
import random
rn = random.Random(3)
for _ in range(60):
    x = 400 + rn.uniform(-200, 200); y = 440 + rn.uniform(-45, 45)
    if ((x - 400) / 215) ** 2 + ((y - 440) / 56) ** 2 < 1: b += E(round(x), round(y), rn.randint(8, 22), rn.randint(5, 10), rn.choice(['#fffdf5', '#f4efe0', '#dcd6c4']), 2)
b += T(400, 125, 'Inside of a steel kettle', 's') + T(400, 560, 'Rough white crust on the bottom', 's')
put(U, 'spot.2', b + title('Hard white crust in the kettle'))

# green gate with rust
U = 'sci.chemistry.reaction-speed.L4'
b = R(0, 0, 800, 600, '#e8e0cc', 0, 0) + R(0, 540, 800, 60, '#8a8d96', 0, 0) + R(60, 60, 30, 490, '#7d8794', 4) + R(710, 60, 30, 490, '#7d8794', 4)
for x in range(110, 700, 55): b += R(x, 100, 22, 430, '#2f9f5a', 4)
b += R(90, 100, 620, 22, '#2f9f5a', 4) + R(90, 330, 620, 22, '#2f9f5a', 4) + R(90, 510, 620, 22, '#2f9f5a', 4)
b += Pa('M420,350 C410,380 440,420 470,400 C500,390 495,350 470,340 C450,330 430,330 420,350Z', '#c9702a', 3) + Pa('M440,370 C440,385 455,395 465,385 C472,372 460,360 440,370Z', '#a8531c', 2)
b += T(560, 430, 'Chipped spot,', 's') + T(560, 458, 'orange rust', 's') + AR(500, 440, 480, 400, INK, 3)
put(U, 'spot.5', b + title('A green iron gate with one rusty spot'))

# equilibrium: two squared papers matching axes
U = 'sci.chemistry.equilibrium.L5'
def sheet(x, name):
    return R(x, 100, 320, 380, '#fffdf5', 4, 3) + grid(x + 25, 125, 270, 290, 9, 10) + L(x + 25, 125, x + 25, 415, 5) + L(x + 25, 415, x + 295, 415, 5) + AR(x + 25, 160, x + 25, 122, INK, 4) + AR(x + 260, 415, x + 296, 415, INK, 4) + T(x + 160, 450, name, 's')
b = sheet(50, 'Sheet 1') + sheet(430, 'Sheet 2') + T(400, 560, 'Same pencil axes on both, so lines can be compared', 's')
put(U, 'setup.a3.1', b + title('Two sheets of squared paper'))

# transport page: stuck vehicle, line beneath
U = 'sci.community.transport-and-communication.L3'
b = paper(100, 70, 600, 490) + L(100, 115, 700, 115, 2, '#8fb3d9') + ''.join(L(130, y, 670, y, 1.5, '#8fb3d9') for y in range(400, 540, 40))
b += R(0, 0, 0, 0, 'none', 0, 0)
b += R(260, 230, 220, 70, '#4aa3df', 14) + R(380, 200, 100, 40, '#4aa3df', 8) + R(392, 208, 76, 26, '#bfe3f5', 4, 3) + C(320, 310, 22, '#2a2a33') + C(320, 310, 8, STEEL, 2) + C(430, 310, 22, '#2a2a33') + C(430, 310, 8, STEEL, 2)
b += R(300, 215, 70, 8, '#fff', 2, 0)
b += Pa('M180,340 L620,340', 'none', 4, '#6b7482') + ''.join(L(x, 336, x + 6, 336, 3, '#fff6e0') for x in range(190, 620, 30))
b += Pa('M510,210 L560,170 M510,170 L560,210', 'none', 8, RED) + T(540, 150, 'Stuck', 's')
b += T(400, 440, 'Road. Diesel.', 't')
put(U, 'setup.a7.1', b + title('Stuck vehicle, and what it needs'))

# tumblers with a pinch of different powder
U = 'sci.food.is-my-food-pure.L5'
b = table(60, 440, 680)
for k, (x, col, nm) in enumerate(((140, '#f4f4f0', 'Powder A'), (310, '#f6c744', 'Powder B'), (480, '#c9702a', 'Powder C'), (650, '#e8593b', 'Powder D'))):
    b += Pa(f'M{x-45},260 L{x-35},440 L{x+35},440 L{x+45},260Z', '#eef6f8', 4, INK, 'fill-opacity=".6"') + Pa(f'M{x-42},320 L{x-35},440 L{x+35},440 L{x+42},320Z', '#bfe3f5', 0, INK, 'stroke="none"') if False else Pa(f'M{x-42},320 L{x-35},436 L{x+35},436 L{x+42},320Z', '#bfe3f5', 0, 'none') + Pa(f'M{x-45},260 L{x-35},440 L{x+35},440 L{x+45},260', 'none', 4)
    b += Pa(f'M{x-14},238 Q{x},222 {x+14},238 Q{x},248 {x-14},238Z', col, 3) + L(x, 252, x, 296, 0, col) + T(x, 495, nm, 's')
b += T(400, 150, 'A pinch of a different powder in each tumbler of water', 's')
put(U, 'setup.p2.1', b + title('Four tumblers of water'))

# 33-letter strip with letter 10 crossed
U = 'sci.genetics.dna-and-rna.L5'
b = ''
for k in range(33):
    row, col = divmod(k, 11); x = 80 + col * 60; y = 200 + row * 90
    b += R(x, y, 54, 54, '#fffdf5', 6, 3) + T(x + 27, y + 76, str(k + 1), 's') if False else R(x, y, 54, 54, '#fffdf5', 6, 3) + (T(x + 27, y + 38, str(k + 1), 's'))
    if k == 9: b += L(x + 6, y + 6, x + 48, y + 48, 6, RED) + L(x + 48, y + 6, x + 6, y + 48, 6, RED)
b += T(400, 140, '33 numbered boxes, laid out in rows', 's') + T(400, 520, 'Number 10 is crossed out', 's')
put(U, 'setup.a1.0', b + title('The 33-letter strip, one crossed out'))

# ---------- batch 5 ----------
# kitchen scale, three pieces and two sticks, one at a time
U = 'sci.forces.balanced-forces.L5'
b = table(60, 500, 680) + R(240, 380, 320, 120, '#8c93a6', 16) + R(250, 340, 300, 40, '#c9d1da', 8) + R(300, 400, 200, 60, '#cfe0d0', 8, 3)
b += R(360, 295, 70, 45, '#d9a85a', 6) + T(395, 270, 'On the scale now', 's')
for x, y in ((70, 455), (125, 460), (180, 450)): b += R(x, y, 45, 40, '#d9a85a', 6)
b += T(125, 430, 'Three small pieces', 's') + R(590, 470, 140, 12, '#c9a36a', 3) + R(590, 440, 140, 12, '#c9a36a', 3) + T(660, 420, 'Two sticks', 's')
b += T(400, 560, 'Weigh each one on the kitchen scale, one at a time', 's')
put(U, 'setup.p1.0', b + title('Weighing the pieces and sticks'))

# two lines with distance marked where each first moved
U = 'sci.forces.four-forces.L5'
b = paper(60, 80, 680, 460)
for y, nm, d in ((200, 'Line 1', 210), (380, 'Line 2', 380)):
    b += L(110, y, 690, y, 5) + L(110, y - 20, 110, y + 20, 5) + T(110, y - 30, 'Start', 's') + Pa(f'M{110+d},{y-20} L{110+d},{y+20}', 'none', 5, RED) + AR(112, y + 38, 110 + d - 2, y + 38, BLUE, 4) + T(110 + d, y - 30, 'first moved', 's') + T(110 + d / 2, y + 72, 'distance', 's') + T(660, y + 40, nm, 's')
b += T(400, 520, 'Distance marked where each first moved', 's')
put(U, 'setup.a2.2', b + title('Two lines on a page'))

# carrom board dusted with powder, striker
U = 'sci.forces.friction.L5'
b = R(100, 100, 600, 400, '#c9a36a', 14) + R(135, 135, 530, 330, '#f1d9a0', 6)
for x, y in ((145, 145), (655, 145), (145, 455), (655, 455)): b += C(x, y, 18, '#2a2a33')
b += R(135, 135, 530, 330, 'none', 6) + Pa('M200,200 L600,200 M200,400 L600,400', 'none', 3, '#c9702a')
b += ''.join(C(x, y, 1.5, '#ffffff', 0) for x in range(160, 640, 14) for y in range(155, 450, 14))
b += Pa('M420,330 C330,330 250,310 200,300', 'none', 0)
b += C(500, 300, 22, '#f4f4f0', 4) + C(500, 300, 12, 'none', 2.5) + AR(470, 300, 250, 300, INK, 5) + T(500, 360, 'Striker', 's') + T(350, 270, 'slides', 's')
b += T(400, 545, 'Board dusted with a fine powder', 's')
put(U, 'spot.3', b + title('A striker sliding on a carrom board'))

# pencil blunt end pressed into dough
U = 'sci.forces.normal-force.L4'
b = table(60, 480, 680) + Pa('M180,480 C150,400 220,350 400,350 C580,350 650,400 620,480Z', '#f1d9a0', 4) + E(400, 380, 60, 16, '#e0c070', 3)
b += f'<g transform="rotate(8 400 250)">' + R(375, 60, 50, 300, '#f6c744', 6) + R(375, 60, 50, 36, '#e8a0a0', 4) + R(375, 96, 50, 14, '#9aa6b4', 2) + '</g>'
b += AR(520, 130, 440, 200, RED, 5) + T(580, 110, 'Same push', 's') + T(400, 540, 'Blunt end pressed into dough', 's')
put(U, 'setup.a4.1', b + title('The blunt end of a pencil'))

# matka wrapped in wet cloth, ice cube in breeze
U = 'sci.health.diseases-and-medicines.L4'
b = table(60, 500, 680) + Pa('M300,200 C250,260 230,400 290,480 L510,480 C570,400 550,260 500,200Z', '#c9702a', 4) + R(330, 170, 140, 40, '#c9702a', 12)
b += Pa('M262,330 L538,330 L520,430 C500,460 300,460 282,430Z', '#9fd4f0', 3, INK, 'fill-opacity=".75"') + ''.join(Pa(f'M{x},335 C{x-6},350 {x+6},360 {x},372', 'none', 2.5, '#fff') for x in (310, 360, 410, 460, 500))
b += R(375, 130, 50, 44, '#dff2fb', 8, 3) + L(385, 140, 400, 160, 2, '#9fd4f0') + T(400, 110, 'Ice cube inside', 's')
b += ''.join(AR(60, y, 190, y, '#6a7a8a', 5) for y in (260, 330)) + T(115, 240, 'Breeze', 's') + T(620, 330, 'Wet cloth', 's') + AR(610, 345, 530, 380, INK, 3) + T(400, 560, 'A matka wrapped in a wet cloth', 's')
put(U, 'setup.ch1.2', b + title('Cool matka in a breeze'))

# calculator beside sheet: weight divided by height twice
U = 'sci.health.diseases-of-modern-living.L5'
b = R(80, 120, 230, 340, '#4a4f66', 20) + R(100, 142, 190, 60, '#cfe0d0', 6, 3)
for r in range(4):
    for c in range(3): b += R(102 + c * 62, 222 + r * 58, 50, 44, '#e8e0cc', 8, 3)
b += paper(380, 100, 340, 380)
b += T(550, 170, 'weight', 's') + L(480, 186, 620, 186, 4) + T(550, 220, 'height', 's') + T(550, 300, 'then divide', 's') + T(550, 332, 'by height again', 's')
b += AR(550, 236, 550, 270, INK, 4) + T(195, 100, 'Calculator', 's') + T(550, 440, 'Weight divided by height twice', 's')
put(U, 'setup.a2.1', b + title('Calculator beside the sheet'))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

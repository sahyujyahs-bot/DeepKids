"""Code-drawn set-up and 'Spot it' pictures (batch h620): simple objects, tools, set-ups and plans.
python3 app/build/drawings_py/map_h620.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK

RED, ORG, YEL, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
CREAM, SOIL, DSOIL, STEEL, WOOD, PAPER = '#fff6e0', '#a0693a', '#5b3d26', '#c9d2dc', '#c9a36a', '#fdfbf3'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def S(extra=''): return f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" {extra}'
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def PA(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def L(x1, y1, x2, y2, sw=4, col=INK, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def AR(x1, y1, x2, y2, col=INK, sw=4):
    a = math.atan2(y2 - y1, x2 - x1); l = 12 + sw * 1.5
    h = [(x2, y2), (x2 - l * math.cos(a - .45), y2 - l * math.sin(a - .45)), (x2 - l * math.cos(a + .45), y2 - l * math.sin(a + .45))]
    return L(x1, y1, x2 - l * .6 * math.cos(a), y2 - l * .6 * math.sin(a), sw, col) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return T(400, 42, s, 't')
def lines(x, y, w, n, gap=16, col='#8a8f9c', sw=3):  # stand-ins for writing
    return ''.join(L(x, y + i * gap, x + w * (1 if i < n - 1 else .6), y + i * gap, sw, col) for i in range(n))
def star(cx, cy, r, f='#ffd84a', sw=3):
    ps = [(cx + (r if i % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + i * math.pi / 5), cy + (r if i % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    return P(ps, f, sw)
def grid(x, y, w, h, n, m, col='#9fb4d0', sw=2):
    s = ''
    for i in range(n + 1): s += L(x + w * i / n, y, x + w * i / n, y + h, sw, col)
    for j in range(m + 1): s += L(x, y + h * j / m, x + w, y + h * j / m, sw, col)
    return s
BG = lambda col: f'<rect width="800" height="600" fill="{col}"/>'

# ===== compost pit =====
U = 'sci.community.festivals-around-me.L1'
rn = random.Random(4)
b = R(0, 150, 800, 450, '#b98a5a', 0, 0) + R(0, 120, 800, 40, '#8fcf6a', 0, 0) + L(0, 150, 800, 150, 4)
b += R(150, 150, 440, 380, '#d9bf94', 0, 4)
b += R(154, 154, 432, 100, '#f7e9c9', 0, 0) + R(154, 254, 432, 110, '#9b6a3c', 0, 0) + R(154, 364, 432, 162, DSOIL, 0, 0)
for i in range(26):
    x, y = 170 + rn.random() * 400, 165 + rn.random() * 80
    c = rn.choice(['#f28fb0', '#f6a623', '#ffd84a', '#f7c6d6', '#e8593b'])
    b += E(x, y, 14, 7, c, 2.5, rn.randint(0, 170))
for i in range(9):
    x, y = 185 + rn.random() * 370, 175 + rn.random() * 60
    b += PA(f'M{x - 14},{y} q14,-14 28,0 q-14,6 -28,0z', rn.choice(['#f6a623', '#e8c84a', '#8fcf6a']), 3)
for i in range(30):
    x, y = 165 + rn.random() * 410, 262 + rn.random() * 92
    b += E(x, y, 10, 5, rn.choice(['#8a5a2e', '#b4793c', '#7a6a2a']), 2, rn.randint(0, 170))
for i in range(40):
    x, y = 165 + rn.random() * 410, 375 + rn.random() * 140
    b += C(x, y, 3, '#3a2616', 0)
b += R(150, 150, 440, 380, 'none', 0, 4)
for yy, t1, t2 in ((205, 'Petals and peels', 'on top'), (310, 'Breaking down', 'into soil'), (445, 'Dark soil', 'near the bottom')):
    b += L(594, yy, 620, yy, 3) + T(626, yy - 2, t1, 's', 'start') + T(626, yy + 24, t2, 's', 'start')
put(U, 'spot.4', b + title('Inside a compost pit'))

# ===== six slips =====
U = 'sci.community.phones-and-internet.L2'
b = R(30, 130, 740, 420, '#c9a36a', 14) + R(48, 148, 704, 384, '#d9b883', 8, 2)
for r in range(2):
    for c in range(3):
        x, y = 90 + c * 228, 170 + r * 185; rot = (-3, 2, -2, 3, -2, 2)[r * 3 + c]
        b += f'<g transform="rotate({rot} {x + 100} {y + 65})">' + R(x, y, 200, 130, PAPER, 4) + lines(x + 20, y + 36, 160, 3, 26) + '</g>'
put(U, 'setup.a4.0', b + title('Six slips, two rows'))

# ===== envelope =====
U = 'sci.community.sending-messages.L1'
b = R(80, 110, 640, 400, '#f6e7c6', 10)
b += R(560, 140, 120, 140, '#fff', 3) + R(572, 152, 96, 116, '#9ad07a', 2) + C(620, 190, 22, YEL, 3) + P([(590, 262), (620, 218), (650, 262)], '#4aa3df', 3)
b += C(540, 232, 52, 'none', 3, 'stroke-dasharray="none"') + PA('M470,220 q20,-14 40,0 t40,0 t40,0 M470,248 q20,-14 40,0 t40,0 t40,0', 'none', 3, '#5a5f78')
b += lines(200, 330, 260, 3, 28, '#555b70', 4)
for i, d in enumerate('123456'): b += R(200 + i * 46, 430, 40, 52, '#fff', 2, 4).replace(INK, RED) + T(220 + i * 46, 468, d, 't')
b += R(190, 420, 292, 72, 'none', 6).replace(INK, RED)
b += T(620, 304, 'Stamp', 's') + T(470, 168, 'Postmark', 's') + T(336, 540, 'PIN code in a red box', 's') + T(330, 312, 'Address', 's')
put(U, 'spot.4', b + title('A letter, front side') + T(400, 582, 'a made-up address', 's'))

# ===== three strips of twelve months =====
U = 'sci.ecology.biodiversity.L4'
b = ''
mo = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
for r in range(3):
    y = 110 + r * 160
    b += T(40, y - 12, f'Strip {r + 1}', 's', 'start')
    for i, m in enumerate(mo): b += R(40 + i * 60, y, 60, 70, '#fdfbf3' if i % 2 == 0 else '#f3ead2', 0, 3) + T(70 + i * 60, y + 43, m, 's').replace('class="s"', 'class="s" style="font-size:18px"')
put(U, 'setup.a2.0', b + title('Three strips, twelve boxes each'))

# ===== sacred grove in open fields =====
U = 'sci.ecology.biodiversity.L5'
b = BG('#cfe9f7') + R(0, 330, 800, 270, '#d9d27a', 0, 0) + R(0, 330, 800, 6, '#8aa84a', 0, 0)
for i in range(9): b += L(-50 + i * 110, 600, 120 + i * 80, 340, 18, '#c7bf62' if i % 2 else '#e3dc92')
rn = random.Random(9)
b += PA('M0,336 L800,336', 'none', 3)
for x, y, r in sorted([(rn.randint(250, 550), rn.randint(250, 330), rn.randint(38, 55)) for _ in range(16)], key=lambda t: t[1]):
    b += R(x - 5, y, 10, 70, '#7a5230', 0, 3) + C(x, y - 10, r, rn.choice(['#3f8a3a', '#4a9a44', '#357a34']), 4)
b += R(375, 378, 70, 50, '#d8cdb5', 0, 4) + P([(365, 380), (410, 345), (455, 380)], '#c0584a', 4) + R(398, 396, 24, 32, '#5b3d26', 0, 3)
b += T(410, 470, 'Shrine', 's') + T(150, 450, 'Open fields', 's') + T(650, 450, 'Open fields', 's') + T(410, 130, 'Old trees, close together', 's')
put(U, 'spot.1', b + title('A sacred grove among fields'))

# ===== kapok pillow and pod =====
U = 'sci.ecology.interdependence.L3'
def fluff(x, y, r): return C(x, y, r, '#fff', 3)
b = PA('M80,330 Q70,430 100,500 Q300,540 500,500 Q530,430 520,330 Q300,290 80,330z', '#bcd6ee', 4)
b += PA('M100,340 Q300,300 500,340', 'none', 3)
for x, y, r in [(140, 320, 50), (210, 285, 62), (290, 270, 66), (370, 285, 60), (440, 310, 52), (180, 330, 40), (260, 320, 46), (340, 322, 46), (400, 335, 38)]: b += fluff(x, y, r)
b += T(300, 440, 'Pillow stuffing', 's')
b += PA('M600,540 Q560,420 610,320 Q640,270 700,250 Q720,380 650,540 Q625,552 600,540z', '#8a7a3a', 4) + PA('M640,300 Q650,420 640,520', 'none', 3, '#5e5322')
for x, y, r in [(665, 215, 34), (710, 235, 30), (630, 245, 30), (680, 270, 28), (650, 175, 28), (700, 190, 26)]: b += fluff(x, y, r)
b += T(650, 580, 'Kapok pod, splitting open', 's')
put(U, 'spot.6', b + title('Kapok cotton'))

# ===== ceiling fan and regulator =====
U = 'sci.electricity.simple-circuits.L4'
b = R(0, 90, 800, 24, '#d9d2c0', 0, 0) + L(0, 114, 800, 114, 4)
fx, fy = 230, 330
for a in (-90, 30, 150):
    b += f'<g transform="rotate({a} {fx} {fy})">' + PA(f'M{fx + 28},{fy - 22} L{fx + 175},{fy - 28} Q{fx + 195},{fy} {fx + 175},{fy + 28} L{fx + 28},{fy + 22}z', '#b98a5a', 4) + '</g>'
b += C(fx, fy, 38, '#8c93a6', 4) + C(fx, fy, 14, '#d9dee8', 3) + T(fx, 560, 'Ceiling fan, seen from below', 's')
b += R(520, 170, 190, 330, '#efe8d4', 14) + C(615, 330, 62, '#f7f2e4', 5)
for k in range(5):
    a = math.radians(-210 + k * 60); x1, y1, x2, y2 = 615 + 70 * math.cos(a), 330 + 70 * math.sin(a), 615 + 84 * math.cos(a), 330 + 84 * math.sin(a)
    b += L(x1, y1, x2, y2, 4) + T(615 + 108 * math.cos(a), 330 + 108 * math.sin(a) + 9, str(k + 1), 't')
a = math.radians(-90); b += C(615, 330, 34, '#3b4a7a', 4) + L(615, 330, 615 + 56 * math.cos(a), 330 + 56 * math.sin(a), 8, YEL) + C(615, 330, 10, '#d9dee8', 3)
b += T(615, 560, 'Wall regulator, knob 1 to 5', 's')
put(U, 'spot.6', b + title('A fan and its regulator'))

# ===== tub with line and bottle cap =====
U = 'sci.electricity.switches.L4'
b = R(0, 470, 800, 130, '#c9a36a', 0, 0) + L(0, 470, 800, 470, 4)
b += PA('M170,200 L630,200 L590,470 L210,470z', '#cfe6f5', 4)
b += PA('M178,262 L622,262 L592,470 L208,470z', '#7fc2ea', 0, '#7fc2ea') + PA('M178,262 Q250,250 320,262 T470,262 T622,262', 'none', 3, '#3a8cc0')
b += PA('M170,200 L630,200 L590,470 L210,470z', 'none', 5) + R(160, 188, 480, 20, '#9fb0c0', 8)
b += L(174, 262, 626, 262, 3, RED, '14 8') + PA('M330,254 L400,254 L396,240 L334,240z', '#e8c84a', 4) + PA('M330,254 Q365,284 400,254', '#e8c84a', 4)
b += T(520, 178, 'Line on the wall', 's') + L(520, 186, 560, 254, 3) + T(365, 316, 'Bottle cap', 's') + T(490, 400, 'Water', 's')
put(U, 'setup.ch1.0', b + title('A tub, a line and a floating cap'))

# ===== fridge with star label =====
U = 'sci.energy.energy-around-us.L4'
b = R(0, 520, 800, 80, '#d9cfb8', 0, 0) + L(0, 520, 800, 520, 4)
b += R(250, 90, 300, 430, '#e8eef4', 18) + L(250, 250, 550, 250, 4) + R(270, 150, 12, 70, '#8c93a6', 5) + R(270, 280, 12, 120, '#8c93a6', 5)
b += R(330, 290, 190, 210, '#fff', 6) + R(338, 298, 174, 36, '#4aa557', 2) + R(338, 334, 174, 20, '#9ad07a', 2) + R(338, 354, 174, 20, '#f6c744', 2) + R(338, 374, 174, 20, ORG, 2) + R(338, 394, 174, 20, RED, 2)
for i in range(5): b += star(366 + i * 32, 316, 13, '#ffd84a' if i < 4 else '#fff')
b += L(338, 440, 460, 440, 3, '#8a8f9c') + L(338, 460, 430, 460, 3, '#8a8f9c')
b += T(660, 200, 'Star label', 's') + AR(610, 212, 530, 330)
put(U, 'spot.2', b + title('A fridge in a shop') + T(400, 566, 'The label on its door has red and green bands and stars', 's'))

# ===== gas cylinder under the counter =====
U = 'sci.energy.stored-energy.L3'
b = R(0, 520, 800, 80, '#d9cfb8', 0, 0) + R(60, 290, 680, 30, '#9aa3b2', 6) + R(80, 320, 640, 200, '#efe8d4', 0, 4)
b += R(300, 230, 240, 60, '#c9d2dc', 8) + C(360, 268, 16, '#444a5e', 4) + C(480, 268, 16, '#444a5e', 4)
b += C(360, 240, 7, YEL, 2) + C(480, 240, 7, YEL, 2) + C(420, 242, 5, '#222', 0)
b += R(150, 360, 130, 160, RED, 30) + R(190, 342, 50, 22, '#8c93a6', 5) + R(204, 328, 22, 18, '#444a5e', 4) + L(160, 420, 270, 420, 4, '#a63a22')
b += PA('M215,330 C215,300 140,330 140,260 C140,230 250,200 330,230 L330,262', 'none', 9, '#2f3a4f') + PA('M215,330 C215,300 140,330 140,260 C140,230 250,200 330,230 L330,262', 'none', 4, '#6a78a8')
b += T(215, 570, 'Gas cylinder', 's') + T(420, 200, 'Stove', 's') + T(580, 420, 'Pipe goes up to the stove', 's')
put(U, 'spot.2', b + title('Cooking gas in the kitchen'))

# ===== peepal in a wall =====
U = 'sci.environment.caring.L3'
b = ''
for r in range(10):
    for c in range(9):
        x = c * 110 - (55 if r % 2 else 0); y = 60 + r * 54
        b += R(x, y, 110, 54, ['#c9714f', '#bf6a48', '#d07a58', '#b8613f'][(r * 3 + c) % 4], 0, 3)
b += PA('M360,560 L385,470 L370,420 L400,360 L388,330', '#2a1a10', 14) + PA('M388,330 Q388,250 330,180', 'none', 8, '#5b8a3a')
def heart_leaf(x, y, rot, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + PA('M0,-6 C-20,18 -62,-10 -50,-60 C-42,-100 -10,-110 0,-150 C10,-110 42,-100 50,-60 C62,-10 20,18 0,-6z', '#6fbf4e', 4) + L(0, -4, 0, -120, 3, '#3f8a3a') + '</g>'
b += PA('M388,330 Q360,300 300,260', 'none', 7, '#5b8a3a') + PA('M388,330 Q410,300 470,270', 'none', 7, '#5b8a3a')
b += heart_leaf(330, 190, -25, .8) + heart_leaf(300, 262, -75, .8) + heart_leaf(472, 270, 75, .8) + heart_leaf(388, 330, 5, .55)
b += T(190, 560, 'Crack in the brick wall', 's') + T(590, 150, 'Heart-shaped leaves', 's')
put(U, 'spot.2', b + title('A peepal growing from a wall'))

# ===== two newspapers =====
U = 'sci.environment.conservation.L3'
b = R(0, 440, 800, 160, '#c9a36a', 0, 0)
for x, patch, lab in ((60, 'big', 'Big grey patch'), (440, 'small', 'Almost none')):
    b += R(x, 110, 300, 340, '#f1ecdc', 3) + R(x + 16, 126, 268, 40, '#d9d4c2', 0, 0) + T(x + 150, 156, 'NEWS', 't')
    for k in range(9): b += L(x + 20, 190 + k * 26, x + 280, 190 + k * 26, 3, '#b8b4a4')
    if patch == 'big': b += PA(f'M{x + 60},300 Q{x + 40},230 {x + 130},220 Q{x + 240},200 {x + 250},300 Q{x + 270},390 {x + 150},395 Q{x + 60},400 {x + 60},300z', '#8f8f93', 3, INK, 'fill-opacity=".85"')
    else:
        b += PA(f'M{x + 170},330 Q{x + 160},308 {x + 195},306 Q{x + 225},310 {x + 222},336 Q{x + 205},352 {x + 170},330z', '#8f8f93', 3, INK, 'fill-opacity=".85"')
    b += T(x + 150, 490, lab, 's')
put(U, 'setup.a5.2', b + title('Two newspapers, side by side'))

# ===== skyline with haze =====
U = 'sci.environment.pollution.L5'
b = R(0, 0, 800, 600, '#a9d6f0', 0, 0)
rn = random.Random(3)
tops = []
x = -20
while x < 800:
    w = rn.randint(50, 90); h = rn.randint(120, 330); tops.append((x, w, h)); x += w - 6
for x, w, h in tops:
    b += R(x, 520 - h, w, h, rn.choice(['#8f9bb3', '#9aa5bd', '#7d8aa6']), 0, 4)
    for wy in range(520 - h + 16, 505, 24):
        for wx in range(x + 12, x + w - 14, 20): b += R(wx, wy, 10, 12, '#e8e3c8', 0, 0)
b += R(0, 520, 800, 80, '#6a6f80', 0, 0) + L(0, 520, 800, 520, 4)
b += R(0, 215, 800, 70, '#b8a07a', 0, 0, 'fill-opacity=".72"') + R(0, 200, 800, 15, '#b8a07a', 0, 0, 'fill-opacity=".35"') + R(0, 285, 800, 15, '#b8a07a', 0, 0, 'fill-opacity=".35"')
b += T(690, 252, 'Flat layer of haze', 's')
put(U, 'spot.0', b + title('A city seen across rooftops'))

# ===== footprints =====
U = 'sci.evolution.human-origins.L4'
b = R(0, 100, 800, 500, '#ecd9a6', 0, 0) + PA('M0,100 Q200,130 400,105 T800,115', 'none', 4)
b += R(0, 100, 800, 18, '#9fd0e8', 0, 0, 'fill-opacity=".8"')
def foot(x, y, rot, left):
    m = -1 if left else 1
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({m} 1)">'
    g += E(0, 38, 20, 28, '#a88a55', 3) + E(2, -20, 24, 34, '#a88a55', 3)
    g += C(-18, -62, 11, '#a88a55', 3) + C(-3, -66, 6, '#a88a55', 2.5) + C(8, -63, 6, '#a88a55', 2.5) + C(17, -57, 5.5, '#a88a55', 2.5) + C(24, -48, 5, '#a88a55', 2.5)
    g += f'<circle cx="-18" cy="-62" r="19" fill="none" stroke="{RED}" stroke-width="4"/>'
    return g + '</g>'
for i in range(5):
    b += foot(120 + i * 140, 400 - i * 42, 55, i % 2 == 0)
b += T(560, 540, 'Big toe circled in each', 's') + T(400, 580, 'footprints seen from above', 's')
put(U, 'spot.2', b + title('Footprints on beach sand'))

# ===== notebook with two rows of numbers =====
U = 'sci.evolution.natural-selection.L5'
b = R(100, 90, 600, 440, '#fdfbf3', 10)
for i in range(11): b += L(112, 150 + i * 34, 688, 150 + i * 34, 2, '#9fc0e0')
b += L(150, 90, 150, 530, 3, '#e8a0a0')
for i in range(8): b += C(100, 120 + i * 50, 9, '#6a6f80', 3)
b += T(180, 252, '1, 2, 4, 8, 16', 't', 'start').replace('class="t"', 'class="t" style="font-size:46px"') + T(180, 392, '1, 0, 0, 0, 0', 't', 'start').replace('class="t"', 'class="t" style="font-size:46px"')
put(U, 'setup.a2.2', b + title('Two rows in the notebook'))

# ===== thali =====
U = 'sci.food.balanced-diet.L4'
b = BG('#f1e6cc') + C(400, 320, 250, '#d5dae3', 5) + C(400, 320, 232, '#e8ecf2', 3)
bowls = [(400, 130, '#f6c744'), (570, 200, '#9ad07a'), (570, 440, '#fff'), (400, 510, '#e8a07a'), (230, 440, '#d98c5f'), (230, 200, '#f2d27a')]
for x, y, c in bowls: b += C(x, y, 52, '#c9d2dc', 4) + C(x, y, 40, c, 3)
b += E(400, 330, 70, 55, '#fff', 4) + ''.join(C(400 + 58 * math.cos(a), 330 + 44 * math.sin(a), 5, '#f1f1ee', 0) for a in [k * .8 for k in range(8)])
b += C(340, 335, 3.5, '#e6e6e0', 0) + C(440, 315, 3.5, '#e6e6e0', 0) + C(400, 350, 3.5, '#e6e6e0', 0)
b += C(335, 300, 50, '#e6c07a', 4) + C(470, 360, 50, '#e6c07a', 4) + C(320, 290, 8, '#b98a4a', 0) + C(350, 315, 7, '#b98a4a', 0) + C(335, 280, 6, '#b98a4a', 0) + C(455, 345, 8, '#b98a4a', 0) + C(485, 372, 7, '#b98a4a', 0) + C(470, 385, 6, '#b98a4a', 0)
b += T(400, 594, 'six bowls, rice, two rotis', 's')
put(U, 'spot.1', b + title('A round steel thali'))

# ===== bowl and cloth: whey and curd =====
U = 'sci.food.is-my-food-pure.L5'
b = R(0, 440, 800, 160, '#d9c9a0', 0, 0) + L(0, 440, 800, 440, 4)
b += PA('M60,300 L350,300 Q340,440 205,450 Q70,440 60,300z', '#e8ecf2', 4) + E(205, 300, 145, 26, '#f3e7a4', 4)
b += T(205, 520, 'Thin yellowish whey', 's')
b += PA('M440,430 Q470,350 520,340 Q570,330 650,350 Q740,360 765,430 Q650,460 440,430z', '#f6f1e4', 4)
for i in range(6): b += PA(f'M{470 + i * 50},{380 + (i % 2) * 20} l30,10', 'none', 2, '#d6cfb8')
b += PA('M520,400 Q530,320 600,315 Q690,315 690,385 Q690,430 600,435 Q530,435 520,400z', '#fffdf4', 4) + PA('M550,360 Q600,340 660,362', 'none', 3, '#e5dcc0')
b += T(600, 520, 'Thick curd in the cloth', 's')
put(U, 'setup.a5.2', b + title('Whey and curd'))

# ===== one arrow, dotted line up to the flat line =====
U = 'sci.forces.direction-and-size.L5'
b = L(80, 200, 720, 200, 7, '#6a6f80') + T(660, 176, 'Flat line', 's')
b += AR(200, 200, 520, 380, RED, 7) + L(520, 380, 520, 206, 4, INK, '3 12')
b += T(330, 330, 'The arrow', 's') + T(640, 300, 'Dotted line,', 's') + T(640, 330, 'straight up', 's') + T(640, 360, 'from the tip', 's')
put(U, 'setup.a3.1', b + title('From the tip, straight up'))

# ===== plan of a flat with eight arrows =====
U = 'sci.forces.fields.L4'
b = R(80, 100, 640, 440, '#f6efe0', 0, 8) + L(300, 100, 300, 330, 6) + L(520, 100, 520, 330, 6) + L(80, 330, 720, 330, 6) + L(380, 330, 380, 540, 6)
for x, y, w, h in ((294, 190, 12, 60), (514, 190, 12, 60), (150, 324, 80, 12), (560, 324, 80, 12), (374, 440, 12, 60)): b += R(x, y, w, h, '#f6efe0', 0, 0)
for x, y in ((190, 210), (410, 210), (620, 210), (230, 435), (500, 435), (610, 480)): b += AR(x - 40, y + 14, x + 40, y - 14, BLUE, 6)
b += AR(170, 500, 230, 470, ORG, 6) + AR(450, 495, 450, 445, ORG, 6)
put(U, 'setup.a1.1', b + title('A plan of a flat, eight arrows'))

# ===== torch two metres away =====
U = 'sci.forces.fields.L4'
b = R(40, 130, 430, 330, '#fdfbf3', 6) + R(70, 280, 70, 30, '#6a78a8', 6) + PA('M140,288 L160,278 L160,312 L140,302z', '#d9dee8', 4)
b += P([(160, 282), (400, 190), (400, 400), (160, 308)], YEL, 0, 'fill-opacity=".45"').replace(f'stroke="{INK}" ', '') + R(400, 150, 14, 290, '#c9d2dc', 3) + L(400, 190, 400, 400, 12, '#ffd84a')
b += L(100, 440, 400, 440, 3) + L(100, 428, 100, 452, 3) + L(400, 428, 400, 452, 3) + T(250, 428, '2 m', 't') + T(100, 345, 'Torch', 's') + T(424, 176, 'Wall', 's', 'start')
b += T(250, 485, 'seen from above', 's')
b += grid(500, 170, 270, 270, 9, 9, '#7a96b8', 2) + C(635, 305, 110, YEL, 0, 'fill-opacity=".55"') + f'<circle cx="635" cy="305" r="110" fill="none" stroke="{ORG}" stroke-width="3" stroke-dasharray="8 6"/>'
b += grid(500, 170, 270, 270, 9, 9, '#7a96b8', 2) + T(635, 485, 'bigger patch, same squares', 's')
put(U, 'setup.a3.1', b + title('The torch, 2 metres from the wall'))

# ===== paper dart with wings outlined and ruler =====
U = 'sci.forces.flight.L5'
b = R(0, 0, 800, 600, '#f1e6cc', 0, 0) + P([(400, 110), (230, 430), (400, 395)], '#fff', 4) + P([(400, 110), (570, 430), (400, 395)], '#f4f4f0', 4) + L(400, 110, 400, 395, 3, '#8c93a6')
b += PA('M400,98 L214,444 L400,408 L586,444z', 'none', 4, '#555b70', 'stroke-dasharray="12 7"')
rx = 150
b += R(rx, 500, 500, 54, '#f6d36a', 4)
for i in range(0, 25):
    x = rx + 10 + i * 20; hh = 26 if i % 5 == 0 else 14
    b += L(x, 500, x, 500 + hh, 3)
    if i % 5 == 0: b += T(x, 548, str(i), 's').replace('class="s"', 'class="s" style="font-size:16px"')
b += T(670, 546, 'cm', 's')
put(U, 'setup.a3.0', b + title('Outline the wings, then measure'))

# ===== street lamp: bright circle at its foot =====
U = 'sci.forces.four-forces.L5'
b = BG('#1f2a5c') + R(0, 430, 800, 170, '#3a3f58', 0, 0) + L(0, 430, 800, 430, 4, '#10143a')
for i in range(30): b += C((i * 331) % 780 + 10, (i * 137) % 230 + 70, 2.2, '#fff6e0', 0)
b += E(300, 515, 330, 62, '#f6c744', 0, 0, 'fill-opacity=".14"') + E(300, 515, 240, 44, '#f6c744', 0, 0, 'fill-opacity=".2"') + E(300, 515, 150, 28, '#f6c744', 0, 0, 'fill-opacity=".3"') + E(300, 515, 70, 14, '#fff0a0', 0, 0, 'fill-opacity=".85"')
b += P([(262, 130), (338, 130), (560, 520), (40, 520)], '#f6c744', 0, 'fill-opacity=".12"')
b += R(293, 150, 14, 365, '#8c93a6', 3) + R(270, 515, 60, 12, '#6a6f80', 4) + R(250, 120, 100, 34, '#6a6f80', 12) + E(300, 160, 40, 10, '#fff0a0', 3)
b += T(300, 580, 'Bright at the foot', 's') + T(640, 505, 'Dimmer ring', 's') + L(570, 520, 600, 510, 3, '#fff6e0')
put(U, 'spot.1', b + title('Light from a street lamp').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a5c"'))

# ===== tray tilted, packet sliding on a plastic sheet =====
U = 'sci.forces.normal-force.L5'
b = R(0, 440, 800, 160, '#c9a36a', 0, 0) + L(0, 440, 800, 440, 4)
b += R(470, 330, 150, 36, '#4a8fd0', 4) + R(462, 366, 160, 38, '#e8593b', 4) + R(476, 404, 146, 36, '#6fbf4e', 4)
b += '<g transform="translate(110 440) rotate(-20)">' + R(0, -22, 480, 22, '#d6dae2', 4) + R(8, -27, 464, 6, '#bfe3f5', 2) + R(280, -78, 90, 50, '#e8593b', 4) + PA('M290,-78 l10,-10 l10,10 l10,-10 l10,10 l10,-10 l10,10 l10,-10 l10,10 l8,-8', 'none', 3) + L(300, -48, 350, -48, 3, '#fff') + '</g>'
b += AR(300, 270, 230, 300, INK, 5)
b += T(250, 240, 'Packet slides down', 's') + T(300, 500, 'Tray at a steady tilt', 's') + T(690, 400, 'Books hold it up', 's')
b += T(160, 372, 'Smooth plastic sheet', 's')
put(U, 'setup.ch1.0', b + title('A packet on a tilted tray'))

# ===== results board =====
U = 'sci.frontiers.human-enhancement.L5'
b = R(110, 90, 580, 440, '#f4f4ee', 12) + R(110, 90, 580, 64, '#2f4a7a', 12) + R(110, 120, 580, 34, '#2f4a7a', 0, 0) + T(400, 134, 'Results', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#2f4a7a"')
for i, code in enumerate(('T64', 'T47', 'T54', 'T11', 'T64')):
    y = 180 + i * 68
    b += C(158, y + 28, 22, '#e8c84a', 3) + T(158, y + 38, str(i + 1), 't') + lines(210, y + 14, 220, 2, 22, '#8a8f9c', 5) + R(500, y + 4, 128, 48, '#fff', 8, 3) + T(564, y + 40, code, 't')
b += T(564, 560, 'Code beside each name', 's') + T(320, 560, 'Names and countries', 's')
put(U, 'spot.1', b + title('A results board'))

# ===== notebook table for jars =====
U = 'sci.genetics.dna-and-rna.L4'
b = R(70, 90, 660, 440, '#fdfbf3', 10)
cx = [70, 190, 370, 500, 730]
b += R(70, 90, 660, 60, '#eaf2fb', 10, 4) + L(70, 150, 730, 150, 4)
for i, h in enumerate(('Jar', 'Root length', 'Leaves', 'Colour')): b += T((cx[i] + cx[i + 1]) / 2, 128, h, 't')
for j in range(4):
    y = 150 + j * 95; b += L(70, y + 95, 730, y + 95, 3) + T(130, y + 58, str(j + 1), 't')
for x in cx[1:-1]: b += L(x, 90, x, 530, 3)
put(U, 'setup.p1.2', b + title('A table for each jar'))

# ===== a strip with three boxes taken out =====
U = 'sci.genetics.dna-and-rna.L5'
b = T(40, 140, 'Before', 's', 'start') + T(40, 350, 'After closing up', 's', 'start')
for i in range(12):
    x = 40 + i * 60; cut = i >= 9
    b += R(x, 160, 60, 70, '#e3e9f2' if cut else '#fdfbf3', 0, 3) + T(x + 30, 204, str(i + 1), 's')
    if cut: b += L(x + 8, 168, x + 52, 222, 5, RED) + L(x + 52, 168, x + 8, 222, 5, RED)
    if i < 9: b += R(x, 370, 60, 70, '#fdfbf3', 0, 3) + T(x + 30, 414, str(i + 1), 's')
b += R(40 + 9 * 60, 370, 0, 0, 'none', 0, 0) + T(580, 275, 'Boxes 10, 11 and 12 crossed out', 's')
put(U, 'setup.a1.2', b + title('Take three boxes out'))

# ===== moon farther from the water tank, three evenings =====
U = 'sci.gravity.orbits.L5'
b = ''
for k in range(3):
    x0 = 16 + k * 262
    b += R(x0, 90, 252, 440, '#1f2a5c', 0, 4) + R(x0, 440, 252, 90, '#2a2f4a', 0, 4)
    b += R(x0 + 14, 400, 90, 40, '#4a4f68', 3) + R(x0 + 34, 340, 50, 60, '#8c93a6', 3) + E(x0 + 59, 340, 25, 8, '#a5acbc', 3) + R(x0 + 54, 326, 10, 10, '#8c93a6', 2)
    mx = x0 + 130 + k * 40; my = 250 - k * 4
    b += C(mx, my, 24, '#fff0a0', 3) + L(x0 + 90, 300 - 0, mx - 28, my + 4, 3, '#fff6e0', '4 8')
    b += T(x0 + 126, 490, f'Evening {k + 1}', 's')
b += T(400, 570, 'The Moon is farther from the tank each evening', 's')
put(U, 'spot.2', b + title('Moon and water tank'))

# ===== four ice cubes in four wrapped cups =====
U = 'sci.health.diseases-and-medicines.L4'
b = R(40, 250, 560, 270, '#c9d2dc', 14) + R(60, 270, 520, 230, '#dde3ea', 8, 3)
wraps = ['#e8ecf2', '#d98c7a', '#dfe3e8', '#f1ecdc']
for i in range(4):
    x = 140 + i * 125
    b += PA(f'M{x - 40},330 L{x + 40},330 L{x + 32},460 L{x - 32},460z', wraps[i], 4)
    b += R(x - 18, 306, 36, 30, '#d9f0fb', 5, 3).replace('fill="#d9f0fb"', 'fill="#d9f0fb" fill-opacity=".85"')
    if i == 1:
        for k in range(4): b += L(x - 38 + k * 20, 332, x - 31 + k * 20, 458, 4, '#f1d6cc')
    if i == 2:
        for k in range(5): b += L(x - 30 + k * 14, 338 + (k % 2) * 8, x - 24 + k * 14, 380 + (k % 2) * 10, 2, '#fff')
    if i == 3:
        for k in range(5): b += L(x - 30, 350 + k * 22, x + 30, 350 + k * 22, 2, '#b8b4a4')
    b += T(x, 490, 'ABCD'[i], 't')
b += C(690, 330, 80, '#fff', 5)
for k in range(12):
    a = k * math.pi / 6; b += L(690 + 66 * math.cos(a), 330 + 66 * math.sin(a), 690 + 74 * math.cos(a), 330 + 74 * math.sin(a), 3)
b += L(690, 330, 690, 280, 5) + L(690, 330, 725, 345, 5) + C(690, 330, 6, INK, 0) + T(690, 450, 'Clock', 's') + T(320, 560, 'Four cups, each wrapped differently', 's')
put(U, 'setup.ch1.0', b + title('Ice cubes, wraps and a clock'))

# ===== village card with three markers =====
U = 'sci.health.how-diseases-spread.L5'
b = R(80, 120, 440, 360, '#f6efe0', 10) + R(80, 120, 440, 54, '#9ad07a', 10) + T(300, 158, 'Village', 't')
rn = random.Random(2)
for r in range(3):
    for c in range(4):
        x, y = 130 + c * 100, 240 + r * 80
        b += R(x, y + 16, 54, 36, rn.choice(['#e8a07a', '#f0c27b', '#d98c7a']), 0, 3) + P([(x - 6, y + 18), (x + 27, y - 8), (x + 60, y + 18)], '#c0584a', 3) + R(x + 20, y + 30, 14, 22, '#5b3d26', 0, 2)
for y, c, name in ((200, BLUE, 'Blue marker'), (320, RED, 'Red marker'), (440, '#fff', 'White marker')):
    b += C(620, y, 40, c, 5) + T(620, y + 74 if y < 440 else y + 74, name, 's').replace('y="%d"' % (y + 74), 'y="%d"' % (y + 70))
put(U, 'setup.g1.2', b + title('A village card and three markers'))

# ===== three paper bridges =====
U = 'sci.how-we-know.models-and-diagrams.L3'
b = R(0, 440, 800, 160, '#c9a36a', 0, 0) + L(0, 440, 800, 440, 4)
for k, name in enumerate(('Folded zigzag', 'Rolled tube', 'Arch')):
    x0 = 30 + k * 260
    b += f'<g transform="translate({x0 + 100} 440) scale(1.2) translate({-x0 - 100} -440)">' + R(x0, 360, 50, 80, '#6a78a8', 4) + R(x0 + 150, 360, 50, 80, '#6a78a8', 4)
    if k == 0:
        zz = [(x0 + 50, 360)]
        for i in range(1, 9): zz.append((x0 + 50 + i * 12.5, 360 - 22 if i % 2 else 360))
        b += P(zz + [(x0 + 150, 360), (x0 + 150, 380), (x0 + 50, 380)], '#fdfbf3', 4)
        b += ''.join(L(x0 + 50 + i * 12.5, 360 - (22 if i % 2 else 0), x0 + 50 + i * 12.5, 380, 2.5, '#9aa0b2') for i in range(1, 8))
    if k == 1:
        b += R(x0 + 40, 336, 130, 36, '#fdfbf3', 18) + E(x0 + 52, 354, 10, 17, '#e8e3d0', 3) + E(x0 + 158, 354, 10, 17, '#e8e3d0', 3)
    if k == 2:
        b += PA(f'M{x0 + 50},360 Q{x0 + 100},255 {x0 + 150},360 L{x0 + 150},384 Q{x0 + 100},300 {x0 + 50},384z', '#fdfbf3', 4)
    b += '</g>' + T(x0 + 100, 495, name, 's')
put(U, 'setup.ch2.1', b + title('Three bridges made of paper'))

# ===== box on a wide card base with a heavy bag =====
U = 'sci.health.safe-at-home.L2'
b = R(0, 470, 800, 130, '#d9cfb8', 0, 0) + L(0, 470, 800, 470, 4)
b += R(150, 450, 500, 20, '#e8c88a', 3) + R(250, 130, 300, 320, '#d9a05a', 4) + R(250, 130, 300, 40, '#e8b878', 4)
b += R(260, 140, 280, 300, '#f6e7c6', 0, 0, 'fill-opacity=".0"')
b += PA('M300,420 Q300,360 350,355 L450,355 Q500,360 500,420z', '#6a78a8', 4) + L(350, 355, 350, 340, 5) + L(450, 355, 450, 340, 5) + PA('M350,342 Q400,318 450,342', 'none', 5) + T(400, 405, 'heavy bag', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#6a78a8"')
b += R(228, 436, 14, 44, '#f4efe0', 2, 2, 'fill-opacity=".9"') + R(558, 436, 14, 44, '#f4efe0', 2, 2, 'fill-opacity=".9"')
b += T(180, 520, 'Wide card base,', 's', 'start').replace('x="180"', 'x="60"') + T(60, 548, 'taped under the box', 's', 'start') + T(620, 260, 'Box', 's', 'start')
put(U, 'setup.c2.1', b + title('A box that is hard to tip'))

# ===== medicine cup, jug, milk pouch =====
U = 'sci.how-we-know.safe-practical-work.L4'
b = R(0, 480, 800, 120, '#d9cfb8', 0, 0) + L(0, 480, 800, 480, 4)
b += PA('M70,300 L190,300 L170,480 L90,480z', '#e8f4fb', 4)
for k, v in enumerate((5, 10, 15, 20)):
    y = 465 - k * 38; b += L(90 + k * 3, y, 125 + k * 3, y, 3) + T(150 - k * 2, y + 7, str(v), 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += C(128, 389, 24, 'none', 4).replace(INK, RED).replace('stroke="#1f2440"', '') + T(130, 530, 'Medicine cup', 's') + T(130, 556, '(ml)', 's')
b += PA('M300,210 L420,210 L410,480 L310,480z', '#e8f4fb', 4) + PA('M300,210 L284,206 L284,232 L300,230', 'none', 4) + PA('M420,240 Q480,240 480,310 Q480,380 414,380', 'none', 12, '#c9d2dc') + PA('M420,240 Q480,240 480,310 Q480,380 414,380', 'none', 4)
for k, v in enumerate((250, 500, 750)):
    y = 440 - k * 80; b += L(318 + k * 3, y, 372 + k * 3, y, 3) + T(396, y + 7, str(v), 's').replace('class="s"', 'class="s" style="font-size:17px;text-anchor:start"').replace('x="396"', 'x="378"')
b += f'<ellipse cx="365" cy="360" rx="58" ry="22" fill="none" stroke="{RED}" stroke-width="4"/>' + T(360, 530, 'Measuring jug', 's') + T(360, 556, '(ml)', 's')
b += PA('M540,300 Q640,285 740,300 Q750,390 740,470 Q640,485 540,470 Q530,390 540,300z', '#f4f8fc', 4) + PA('M540,300 L552,318 M740,300 L728,318 M540,470 L552,452 M740,470 L728,452', 'none', 3)
b += R(568, 340, 144, 60, '#4aa3df', 10, 3) + T(640, 378, 'MILK', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#4aa3df"') + T(640, 436, '500 ml', 't') + f'<ellipse cx="640" cy="426" rx="62" ry="20" fill="none" stroke="{RED}" stroke-width="4"/>'
b += T(640, 530, 'Milk pouch', 's')
put(U, 'spot.1', b + title('Read the marks that tell the amount'))

# ===== ruler from magnifier to card =====
U = 'sci.light.refraction.L5'
b = R(0, 400, 800, 200, '#c9a36a', 0, 0) + L(0, 400, 800, 400, 4)
rx0 = 130
b += R(rx0, 470, 560, 56, '#f6d36a', 4)
for i in range(0, 26):
    x = rx0 + 20 + i * 20; hh = 28 if i % 5 == 0 else 15
    b += L(x, 470, x, 470 + hh, 3)
    if i % 5 == 0: b += T(x, 520, str(i), 's').replace('class="s"', 'class="s" style="font-size:16px"')
b += T(710, 560, 'cm', 's') + R(560, 200, 14, 200, '#fff', 3) + R(520, 380, 94, 22, '#b9b4a6', 4) + T(567, 170, 'White card', 's')
b += C(190, 290, 62, '#d8eefa', 6, 'fill-opacity=".7"') + '<circle cx="190" cy="290" r="48" fill="none" stroke="#8bbbd8" stroke-width="2"/>' + PA('M236,336 L290,400', 'none', 18, '#5b3d26') + PA('M236,336 L290,400', 'none', 6, '#a0693a') + T(190, 180, 'Magnifier', 's')
b += L(190, 440, 190, 468, 3, INK, '4 5') + L(567, 440, 567, 468, 3, INK, '4 5') + AR(200, 440, 557, 440, INK, 3) + AR(557, 440, 200, 440, INK, 3) + T(380, 430, 'distance, in cm', 's')
put(U, 'setup.a1.1', b + title('Measure from lens to card'))

# ===== night sky with a bright star and a compass =====
U = 'sci.magnets.compass-and-earth.L4'
b = BG('#101a44')
rn = random.Random(11)
for i in range(70): b += C(rn.randint(10, 790), rn.randint(60, 380), rn.choice((1.5, 2, 2.5)), '#fff6e0', 0)
b += star(400, 190, 30, '#fff3a0', 3) + ''.join(L(400 + 40 * math.cos(a), 190 + 40 * math.sin(a), 400 + 58 * math.cos(a), 190 + 58 * math.sin(a), 3, '#fff3a0') for a in [k * math.pi / 4 for k in range(8)])
b += P([(0, 600), (0, 430), (120, 400), (230, 440), (380, 410), (520, 450), (650, 405), (800, 430), (800, 600)], '#0a0e26', 4)
b += T(400, 280, 'A bright star', 's')
cx, cy = 690, 490
b += C(cx, cy, 58, '#e8ecf2', 4) + C(cx, cy, 46, '#fff', 3) + P([(cx, cy - 40), (cx - 10, cy), (cx + 10, cy)], RED, 3) + P([(cx, cy + 40), (cx - 10, cy), (cx + 10, cy)], '#c9d2dc', 3) + C(cx, cy, 4, INK, 0)
b += T(cx, cy - 66, 'N', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#101a44"') + T(cx, cy + 90, 'Compass', 's')
put(U, 'spot.5', b + title('A night sky').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#101a44"'))

# ===== compass lying flat, needle at rest =====
U = 'sci.magnets.electromagnets.L4'
b = R(0, 0, 800, 600, '#c9a36a', 0, 0)
for i in range(12): b += PA(f'M0,{40 + i * 50} Q200,{28 + i * 50} 400,{42 + i * 50} T800,{38 + i * 50}', 'none', 2, '#b58f55')
cx, cy = 400, 310
b += C(cx, cy, 190, '#e8ecf2', 5) + C(cx, cy, 160, '#fff', 4)
for k in range(36):
    a = math.radians(k * 10 - 90); r1 = 150 if k % 9 == 0 else 154
    b += L(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + 160 * math.cos(a), cy + 160 * math.sin(a), 3)
for ang, lab in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'W')):
    a = math.radians(ang - 90); b += T(cx + 120 * math.cos(a), cy + 120 * math.sin(a) + 9, lab, 't')
b += P([(cx, cy - 95), (cx - 16, cy), (cx + 16, cy)], RED, 4) + P([(cx, cy + 95), (cx - 16, cy), (cx + 16, cy)], '#e8ecf2', 4) + C(cx, cy, 8, '#8c93a6', 3)
b += T(cx, 560, 'The needle rests, pointing one way', 's')
put(U, 'setup.a3.0', b + title('A compass lying flat'))

# ===== fridge door seal =====
U = 'sci.magnets.magnets-and-materials.L5'
b = R(80, 90, 400, 470, '#e8eef4', 14) + R(120, 130, 320, 390, '#f6f9fc', 6, 3) + R(80, 90, 400, 470, 'none', 14)
b += R(100, 110, 360, 430, 'none', 4, 22).replace('stroke="#1f2440"', 'stroke="#3a3f50"') + R(100, 110, 360, 430, 'none', 4, 3)
for y in (240, 340, 440): b += R(130, y, 300, 14, '#c9d2dc', 3, 3)
b += f'<circle cx="640" cy="320" r="118" fill="#fffdf5" stroke="{INK}" stroke-width="5"/>'
b += R(560, 280, 160, 80, '#6a6f80', 6) + R(584, 296, 112, 48, '#2f3340', 4, 4) + T(640, 270, 'Rubber seal', 's') + T(640, 392, 'dark strip inside', 's')
b += L(440, 140, 530, 240, 3, INK, '6 6') + L(440, 520, 535, 400, 3, INK, '6 6')
put(U, 'spot.7', b + title('The seal along a fridge door edge'))

# ===== bamboo pole cut open: solid walls at regular distances =====
U = 'sci.making-things.design-and-build.L5'
b = BG('#e5f0f8') + R(0, 540, 800, 60, '#b98a5a', 0, 0) + L(0, 540, 800, 540, 4)
b += R(180, 380, 520, 26, '#a8c070', 4) + R(180, 140, 520, 26, '#a8c070', 4)
b += R(320, 80, 140, 465, '#c8d68a', 4)
b += R(334, 80, 112, 465, '#fdf3d0', 0, 0)
for y in (150, 250, 350, 450): b += R(318, y - 7, 144, 14, '#b3c05e', 3, 4) + R(334, y - 5, 112, 10, '#7a6a2a', 0, 0)
b += R(320, 80, 140, 465, 'none', 0, 4)
for y in (160, 395): b += PA(f'M300,{y - 14} L480,{y + 14}', 'none', 4, '#8a6a3a') + PA(f'M300,{y + 6} L480,{y + 34}', 'none', 4, '#8a6a3a') + PA(f'M300,{y - 6} L480,{y + 22}', 'none', 3, '#d8c08a')
b += T(560, 255, 'Solid wall', 's', 'start') + L(466, 250, 552, 250, 3) + T(560, 305, 'Hollow between', 's', 'start') + L(466, 300, 552, 300, 3)
b += T(130, 330, 'Pole', 's') + T(130, 358, 'cut open', 's')
put(U, 'spot.1', b + title('Inside a bamboo pole'))

# ===== rubber tree with a spiral cut =====
U = 'sci.materials.what-is-it-made-of.L3'
b = BG('#e2efdc') + R(0, 520, 800, 80, '#9a7a4a', 0, 0) + L(0, 520, 800, 520, 4)
b += R(300, 70, 170, 450, '#a69c8c', 4)
for x in (330, 365, 400, 435): b += L(x, 50, x + (3 if x % 2 else -3), 510, 2, '#8b8172')
b += PA('M300,170 L470,260', 'none', 5, '#7a6a52') + PA('M300,195 L470,285', 'none', 5, '#7a6a52')
b += PA('M300,170 L470,260 L470,285 L300,195z', '#e8dcc0', 0, '#e8dcc0') + PA('M300,170 L470,260 M300,195 L470,285', 'none', 4)
b += PA('M300,195 L330,200 L330,208', 'none', 0) + R(455, 285, 40, 8, '#8c93a6', 3) + PA('M470,285 L470,350', 'none', 3, '#fff') + C(470, 360, 5, '#fff', 2)
b += PA('M440,425 Q440,490 510,490 Q580,490 580,425z', '#5b3d26', 4) + E(510, 425, 70, 14, '#fffdf4', 4) + T(560, 385, 'Cup', 's', 'start').replace('Cup', 'Coconut-shell cup')
b += T(130, 215, 'Spiral cut', 's') + L(190, 215, 290, 195, 3) + T(690, 480, 'White latex', 's') + L(560, 436, 625, 470, 3)
put(U, 'spot.1', b + title('Tapping a rubber tree'))

# ===== tea strainer, flour sieve, muslin =====
U = 'sci.microorganisms.parasites.L4'
b = R(0, 470, 800, 130, '#d9cfb8', 0, 0) + L(0, 470, 800, 470, 4)
b += '<defs><pattern id="mesh" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0,0 L8,0 M0,0 L0,8" stroke="#6a6f80" stroke-width="1.4"/></pattern></defs>'
b += PA('M150,330 L150,310 Q150,270 90,260 L45,260', 'none', 12, '#8c93a6') + PA('M150,330 L150,310 Q150,270 90,260 L45,260', 'none', 4)
b += PA('M60,330 L240,330 Q235,430 150,440 Q65,430 60,330z', '#e8ecf2', 4) + PA('M66,336 L234,336 Q230,424 150,433 Q70,424 66,336z', 'url(#mesh)', 0) + E(150, 330, 90, 12, '#d5dae3', 4) + T(150, 520, 'Steel tea strainer', 's')
b += E(400, 440, 100, 14, '#c9d2dc', 4) + R(300, 330, 200, 110, '#d5dae3', 0, 4).replace('fill="#d5dae3"', 'fill="#e8ecf2"') + R(306, 338, 188, 94, 'url(#mesh)', 0, 0) + E(400, 330, 100, 16, '#c9d2dc', 4) + E(400, 332, 90, 11, '#f4f6fa', 2) + R(300, 424, 200, 30, '#e8ecf2', 0, 0, 'fill-opacity=".0"') + T(400, 520, 'Flour sieve', 's')
b += PA('M560,340 Q650,325 740,340 Q750,400 740,455 Q650,470 560,455 Q550,400 560,340z', '#f6f1e4', 4)
for i in range(7): b += L(565 + i * 26, 345 + (i % 2), 568 + i * 26, 460, 1.5, '#cfc7b0')
for j in range(5): b += L(558, 365 + j * 22, 745, 365 + j * 22, 1.5, '#cfc7b0')
b += T(650, 520, 'Muslin cloth', 's')
put(U, 'spot.7', b + title('Three ways to strain'))

# ===== houseboat on backwater =====
U = 'sci.materials.what-is-it-made-of.L1'
b = BG('#d3ecf8') + R(0, 330, 800, 270, '#6fb58a', 0, 0) + L(0, 330, 800, 330, 4)
for i in range(7): b += PA(f'M{40 + (i * 130) % 700},{400 + (i * 47) % 150} q20,-8 40,0 t40,0', 'none', 3, '#9fd4ac')
b += PA('M90,360 L710,360 L670,430 Q400,450 130,430z', '#8a5a2e', 4) + L(112, 395, 690, 395, 3, '#5b3d26') + L(100, 376, 700, 376, 3, '#5b3d26')
b += R(150, 300, 500, 62, '#c9a36a', 4)
for x in range(180, 640, 90): b += R(x, 316, 56, 30, '#bfe3f5', 4, 3)
b += PA('M130,305 Q400,170 670,305z', '#d9b878', 4)
b += '<defs><clipPath id="roof"><path d="M130,305 Q400,170 670,305z"/></clipPath></defs><g clip-path="url(#roof)">' + ''.join(L(100 + k * 28, 310, 140 + k * 28, 190, 2.5, '#a8864a') + L(700 - k * 28, 310, 660 - k * 28, 190, 2.5, '#a8864a') for k in range(0, 24)) + '</g>' + PA('M130,305 Q400,170 670,305z', 'none', 4)
b += T(400, 540, 'Wooden houseboat, curved woven roof', 's') + T(400, 570, 'on green backwater', 's')
put(U, 'spot.2', b + title('A houseboat'))

# ===== tray of moong and tissue above a sheet =====
U = 'sci.energy.sources-and-saving.L4'
b = R(0, 480, 800, 120, '#d9cfb8', 0, 0) + L(0, 480, 800, 480, 4)
b += R(200, 485, 400, 12, '#f4efe0', 3) + T(400, 545, 'Sheet on the floor', 's')
b += R(180, 350, 40, 130, '#a77d44', 4) + R(580, 350, 40, 130, '#a77d44', 4) + R(160, 330, 480, 22, '#c9d2dc', 5)
b += PA('M170,330 L200,260 L600,260 L630,330z', '#dde3ea', 4)
rn = random.Random(6)
for i in range(46): b += E(rn.randint(220, 580), rn.randint(300, 322), 9, 5, '#7fb84a', 2, rn.randint(0, 170))
for i in range(12): b += PA(f'M{(x := rn.randint(230, 570))},{(y := rn.randint(296, 322))} l14,-5 l8,8 l-10,6z', '#fff', 2)
b += T(400, 222, 'Tray: moong grains mixed with tissue bits', 's')
put(U, 'setup.a3.0', b + title('The tray above the sheet'))

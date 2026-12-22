"""Code-drawn everyday objects, set-ups and plans (batch h622): 'Spot it around you' pictures and activity set-up pictures.
python3 app/build/drawings_py/map_h622.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

RED, ORG, YEL, BLUE, GREEN, W = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#ffffff'
STEEL, WOOD, SKY, CREAM, PAPER, TAN, BROWN = '#b8c2cc', '#c9a36a', '#bfe3f5', '#fff6e0', '#fbf7ea', '#e3d3a0', '#8a5a2b'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def pt(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def C(x, y, r, f, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}"/>'
def E(x, y, rx, ry, f, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def P(ps, f, sw=4): return f'<polygon points="{pt(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def D(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def Ln(x0, y0, x1, y1, sw=4, col=INK, dash=None): return f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def T(x, y, s, c='s', a='middle'): return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}">{s}</text>'
def title(s): return T(400, 44, s, 't')
def arrow(x0, y0, x1, y1, col=INK, w=5):
    a = math.atan2(y1 - y0, x1 - x0); L = 14 + w
    hd = [(x1, y1), (x1 - L * math.cos(a - .45), y1 - L * math.sin(a - .45)), (x1 - L * math.cos(a + .45), y1 - L * math.sin(a + .45))]
    return Ln(x0, y0, x1 - L * .6 * math.cos(a), y1 - L * .6 * math.sin(a), w, col) + f'<polygon points="{pt(hd)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def steam(x, y, h=90, n=1, col='#e6eef5'):
    return D(f'M{x},{y} c-18,-{h*.25} 18,-{h*.5} 0,-{h*.75} c-10,-{h*.15} -4,-{h*.25} 0,-{h*.25}', 'none', 9, col) 

# ---------- my-house spot.1: steam from a pot towards an open window ----------
b = R(0, 60, 800, 540, '#f3e3c4', 0, 0)
b += R(430, 90, 260, 230, SKY, 6, 8) + Ln(560, 90, 560, 320, 6) + Ln(430, 205, 690, 205, 6)
b += P([(430, 90), (385, 110), (385, 300), (430, 320)], '#d9b48a', 5) + P([(690, 90), (735, 110), (735, 300), (690, 320)], '#d9b48a', 5)
b += R(0, 420, 800, 180, '#c9a36a', 0, 0) + R(60, 400, 400, 30, '#8c93a6', 6)
b += R(110, 310, 150, 90, STEEL, 10) + R(100, 290, 170, 26, STEEL, 8) + Ln(150, 290, 150, 270, 5) + C(150, 266, 7, INK, 3)
b += R(120, 330, 130, 12, '#8c93a6', 4)
b += D('M140,405 q0,-20 -12,-30 M190,405 q0,-20 0,-30', 'none', 3)
for x in (130, 180, 230): b += E(x, 392, 18, 6, '#e8593b' if x == 180 else '#444', 3)
for x in (170, 205, 240):
    b += D(f'M{x},262 c-20,-26 20,-48 0,-72 c-14,-22 8,-34 0,-52', 'none', 11, '#ffffff', 'opacity=".95"') + D(f'M{x},262 c-20,-26 20,-48 0,-72 c-14,-22 8,-34 0,-52', 'none', 3, '#9aa7b3')
b += D('M270,150 C320,110 360,120 400,140', 'none', 7, RED) + P([(425,150),(392,122),(388,160)], RED, 3)
b += T(190, 460, 'Pot on the stove', 's') + T(560, 360, 'Open window', 's')
put('sci.basic-needs.my-house.L1', 'spot.1', b + title('Where does the steam go?'))

# ---------- bones L5 a3.1: three plates with food names ----------
b = ''
plates = [(150, 'Plate 1', ['dal', 'milk', 'ragi']), (400, 'Plate 2', ['rice', 'ghee', 'egg']), (650, 'Plate 3', ['spinach', 'curd', 'fish'])]
for x, n, foods in plates:
    b += C(x, 300, 112, W, 6) + C(x, 300, 84, '#fbf7ea', 3) + T(x, 150 - 12 + 0, n, 't')
    for i, f in enumerate(foods): b += T(x, 275 + i * 36, f, 's')
b += T(400, 520, 'Three circles drawn on paper, each a plate', 's') + T(400, 556, 'Write a few foods in each one', 's')
put('sci.body.bones-and-joints.L5', 'setup.a3.1', b + title('Plates on paper'))

# ---------- elements L2 spot.0: open steel box with anklets, toe ring, coin ----------
b = R(110, 330, 580, 215, STEEL, 12) + R(110, 330, 580, 36, '#d6dde3', 12) + R(150, 372, 500, 150, '#8c93a6', 8)
# things lie inside the open box: draw them sitting in the dark inner space
b += E(270, 422, 82, 34, 'none', 12).replace(f'stroke="{INK}"', 'stroke="#d3dae0"') + E(270, 422, 92, 40, 'none', 3) + E(270, 422, 72, 28, 'none', 3)
b += E(450, 432, 32, 22, 'none', 9).replace(f'stroke="{INK}"', 'stroke="#d3dae0"') + E(450, 432, 38, 27, 'none', 3) + E(450, 432, 26, 17, 'none', 3)
b += C(560, 427, 38, '#c4c4bc', 5) + C(560, 427, 28, '#a6a69f', 3) + D('M544,427 h32 M560,411 v32', 'none', 3, '#6f6f69')
b += P([(110, 330), (150, 280), (650, 280), (690, 330)], '#e4e9ed') + T(270, 505, 'Anklets', 's') + T(450, 505, 'Toe ring', 's') + T(560, 505, 'Old coin', 's')
b += T(400, 585, 'An open steel box with silver-looking things', 's')
put('sci.chemistry.elements.L2', 'spot.0', b + title('Grey and shiny, but not all alike'))

# ---------- reaction-energy L4 g1.2: card turned over and a score sheet ----------
b = P([(80, 200), (330, 170), (360, 380), (110, 410)], '#fff', 5) + T(220, 280, 'Answer:', 't') + T(220, 325, 'on the back', 's')
b += P([(110, 410), (360, 380), (385, 400), (135, 440)], '#d9d2bd', 4)
b += R(450, 150, 280, 330, '#fff', 6)
for i, lab in enumerate(['Round 1', 'Round 2', 'Round 3', 'Round 4']):
    y = 215 + i * 60
    b += T(475, y, lab, 's', 'start') + Ln(600, y + 6, 710, y + 6, 3)
b += T(475, 455, 'Total', 't', 'start') + C(660, 442, 22, YEL, 4)
b += D('M390,300 q30,-60 -10,-90', 'none', 5, RED) + P([(380, 205), (396, 232), (368, 225)], RED, 3)
put('sci.chemistry.reaction-energy.L4', 'setup.g1.2', b + title('Turn the card, then score') + T(400, 560, 'Card turned over, score sheet beside it', 's'))

# ---------- reaction-speed L4 spot.1: two apple slices ----------
b = E(400, 430, 370, 120, '#fff', 6) + E(400, 430, 310, 92, '#f0ece0', 3)
def slice_(x, flesh, skin, rot=0):
    s = D(f'M{x},300 C{x-40},270 {x-120},290 {x-115},380 C{x-110},460 {x-50},500 {x},480 C{x+50},500 {x+110},460 {x+115},380 C{x+120},290 {x+40},270 {x},300Z', skin, 5)
    s += D(f'M{x},312 C{x-35},288 {x-100},306 {x-97},380 C{x-94},448 {x-44},482 {x},464 C{x+44},482 {x+94},448 {x+97},380 C{x+100},306 {x+35},288 {x},312Z', flesh, 0)
    s += D(f'M{x},352 C{x-26},352 {x-28},420 {x},428 C{x+28},420 {x+26},352 {x},352Z', '#f4ecc8' if flesh == '#fbf3d0' else '#b88a4e', 3)
    s += E(x - 8, 392, 4, 8, '#5a3a1e', 2) + E(x + 8, 392, 4, 8, '#5a3a1e', 2)
    return s
b += slice_(215, '#fbf3d0', '#d6453b') + slice_(585, '#c99a58', '#d6453b')
b += D('M470,350 C480,330 505,326 520,340', 'none', 0)
b += T(215, 180, 'Fresh', 't') + T(215, 215, 'pale cut face', 's') + T(585, 180, 'Browning', 't') + T(585, 215, 'cut face turning brown', 's')
put('sci.chemistry.reaction-speed.L4', 'spot.1', b + title('Two apple slices'))

# ---------- community-helpers L4 spot.0: a lane with school, post office, shop, each with a flag ----------
def flag(x, y, col):
    return Ln(x, y, x, y - 70, 5) + P([(x, y - 70), (x + 42, y - 56), (x, y - 42)], col, 4)
b = R(0, 60, 800, 540, '#dcebc4', 0, 0) + R(0, 380, 800, 90, '#f4efe0', 0, 4) + Ln(0, 425, 800, 425, 4, '#cfc8b0', '18 14')
def school(x): return R(x - 90, 220, 180, 150, '#f0c27b', 6) + P([(x - 100, 220), (x, 160), (x + 100, 220)], '#d98c7a') + R(x - 20, 300, 40, 70, '#8a5a2b', 4) + R(x - 70, 250, 34, 30, SKY, 3) + R(x + 36, 250, 34, 30, SKY, 3)
def post(x): return R(x - 80, 240, 160, 130, '#e9b58f', 6) + R(x - 85, 225, 170, 24, RED, 5) + R(x - 20, 300, 40, 70, '#8a5a2b', 4) + R(x + 38, 270, 30, 40, '#d6453b', 4) + Ln(x + 44, 282, x + 62, 282, 3, '#fff')
def shop(x): return R(x - 80, 240, 160, 130, '#d9d2bd', 6) + P([(x - 95, 240), (x - 80, 195), (x + 80, 195), (x + 95, 240)], YEL) + ''.join(R(x - 95 + i * 38, 238, 38, 14, W if i % 2 else RED, 3) for i in range(5)) + R(x - 60, 275, 120, 50, SKY, 3) + R(x - 60, 325, 120, 45, '#c9a36a', 3)
b += school(150) + flag(150, 160, BLUE) + post(400) + flag(400, 225, RED) + shop(650) + flag(650, 195, GREEN)
b += T(150, 510, 'School', 't') + T(400, 510, 'Post office', 't') + T(650, 510, 'Shop', 't') + T(400, 570, 'One lane, three places, each with a flag', 's')
put('sci.community.community-and-helpers.L4', 'spot.0', b + title('Along the lane'))

# ---------- neighbourhood L2 a7.1: five bubbles, four in, six out ----------
b = ''
xs = [120, 260, 400, 540, 680]
for i, x in enumerate(xs): b += C(x, 300, 52 + i * 0, '#cfeaf8', 5) + D(f'M{x-30},280 a34,34 0 0 1 22,-16', 'none', 5, W)
for x in xs: b += T(x, 400, 'in 4', 's') + T(x, 430, 'out 6', 's')
b += T(400, 520, 'Five bubbles, one for each breath', 's')
put('sci.community.neighbourhood-and-help.L2', 'setup.a7.1', b + title('A line of five breaths'))

# ---------- seasons L5 a2.1: wall calendar with two dates circled, April and August ----------
def month(x, name, days, circ):
    s = R(x, 110, 300, 400, '#fff', 8) + R(x, 110, 300, 62, RED, 8) + T(x + 150, 152, name, 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#e8593b"')
    s += C(x + 60, 110, 7, INK, 3) + C(x + 240, 110, 7, INK, 3)
    for d in range(1, days + 1):
        cx, cy = x + 36 + ((d - 1) % 7) * 38, 205 + ((d - 1) // 7) * 58
        if d == circ: s += E(cx, cy - 7, 22, 22, 'none', 5).replace(f'stroke="{INK}"', f'stroke="{RED}"')
        s += T(cx, cy, str(d), 's')
    return s
b = month(60, 'April', 30, 12) + month(440, 'August', 31, 20) + T(400, 560, 'Two dates circled in red', 's')
put('sci.day-night-seasons.seasons.L5', 'setup.a2.1', b + title('Circle your two dates'))

# ---------- biodiversity L4 a4.0: ten squares as fields ----------
b = R(60, 120, 680, 360, '#fbf7ea', 8)
cols = ['#f6e08a', '#bfe3a0', '#e8c48a', '#a9d98a']
for i in range(10):
    r, c = divmod(i, 5); x, y = 85 + c * 130, 160 + r * 150
    b += R(x, y, 110, 110, cols[i % 4], 4, 4) + T(x + 55, y + 62, str(i + 1), 't')
b += T(400, 520, 'Row of five fields, and another row of five', 's') + T(400, 556, 'Each paper square is one field', 's')
put('sci.ecology.biodiversity.L4', 'setup.a4.0', b + title('Ten paper fields'))

# ---------- cycles-and-decomposers L3 p1.1: bottle weeks later ----------
b = D('M300,150 L300,100 L360,100 L360,150 C400,180 420,200 420,260 L420,520 C420,545 395,560 370,560 L250,560 C225,560 200,545 200,520 L200,260 C200,200 230,180 300,150Z', '#e8f4fb', 6)
b = D('M300,150 L300,100 L360,100 L360,150', 'none', 6) + b
b += D('M200,380 L420,380 L420,520 C420,545 395,560 370,560 L250,560 C225,560 200,545 200,520Z', '#5a3d28', 0)
for x, y in [(250, 480), (330, 440), (380, 510), (270, 530), (340, 520), (230, 420), (390, 420)]: b += C(x, y, 5, '#3a281a', 0)
for x, y, a in [(240, 395, -15), (300, 390, 10), (360, 395, -5)]:
    b += E(x, y, 30, 8, '#a6c27a', 3, a)
for x, y in [(255, 420), (310, 430), (360, 435), (285, 455)]: b += D(f'M{x},{y} q10,-8 18,2 q8,6 16,-4', 'none', 3, '#fff')
b += D('M200,260 C200,200 230,180 300,150 L360,150 C400,180 420,200 420,260 L420,520 C420,545 395,560 370,560 L250,560 C225,560 200,545 200,520Z', 'none', 6)
b += Ln(430, 290, 640, 290, 3, INK, '8 6') + T(640, 280, 'pile began here', 's', 'end') + arrow(520, 296, 520, 376, RED, 5) + T(530, 345, 'now lower', 's', 'start')
b += Ln(430, 470, 600, 470, 3) + T(605, 476, 'dark soil', 's', 'start') + Ln(375, 430, 600, 420, 3) + T(605, 418, 'white threads', 's', 'start')
put('sci.ecology.cycles-and-decomposers.L3', 'setup.p1.1', b + title('The same bottle, weeks later'))

# ---------- circuits L4 p1.2: box with bulb through the lid and a paper shade ----------
b = P([(190, 360), (610, 360), (650, 320), (230, 320)], '#d9b57e') + R(190, 360, 420, 190, '#b98a4e', 4) + P([(610, 360), (650, 320), (650, 510), (610, 550)], '#a37640')
b += R(380, 280, 40, 80, '#d8dde2', 4) + Ln(380, 300, 420, 300, 3) + Ln(380, 320, 420, 320, 3)
b += C(400, 240, 44, '#fff3a8', 5) + D('M388,262 q12,-34 24,0', 'none', 3) + R(385, 262, 30, 20, '#d8dde2', 3)
b += P([(340, 255), (460, 255), (505, 130), (295, 130)], '#ffffff', 4).replace('fill="#ffffff"', 'fill="#ffffff" fill-opacity=".8"')
b += Ln(500, 150, 570, 130, 3) + T(575, 136, 'paper shade', 's', 'start') + Ln(420, 330, 520, 410, 3) + T(525, 416, 'bulb holder', 's', 'start')
b += T(300, 460, 'Cardboard box', 't') + T(400, 585, 'The bulb pokes through the lid', 's')
put('sci.electricity.circuits.L4', 'setup.p1.2', b + title('Bulb, lid and shade'))

# ---------- current-and-resistance L5 a2.0: AA cell and torch bulb with printed numbers circled ----------
b = R(60, 100, 680, 440, '#fff', 6)
b += R(130, 300, 190, 80, '#3b6bb5', 10) + R(110, 322, 24, 36, '#d6dde3', 4) + R(300, 300, 20, 80, '#d6dde3', 3) + T(222, 348, 'AA cell', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:#3b6bb5"')
b += T(222, 275, 'Printed on the cell:', 's') + E(222, 400, 52, 24, 'none', 5).replace(f'stroke="{INK}"', f'stroke="{RED}"') + T(222, 408, '1.5 V', 't')
b += C(540, 290, 50, '#fff3a8', 5) + D('M520,320 q20,-60 40,0', 'none', 3) + R(512, 330, 56, 50, '#d6dde3', 4) + Ln(512, 348, 568, 348, 3) + Ln(512, 364, 568, 364, 3)
b += T(540, 215, 'Torch bulb', 's') + T(540, 425, 'Printed on the bulb:', 's') + E(540, 470, 90, 30, 'none', 5).replace(f'stroke="{INK}"', f'stroke="{RED}"') + T(540, 478, '… V   … A', 't')
b += T(222, 480, 'Circle the numbers you find', 's')
put('sci.electricity.current-and-resistance.L5', 'setup.a2.0', b + title('Numbers on a cell and a bulb'))

# ---------- microcontrollers L5 p1.2: life story strip ----------
def box(x, lab, inner):
    return R(x, 200, 150, 220, '#fff', 8) + inner + T(x + 75, 465, lab, 't')
def i_shop(x): return R(x + 25, 290, 100, 80, '#d9d2bd', 4) + P([(x + 15, 290), (x + 25, 255), (x + 125, 255), (x + 135, 290)], YEL) + R(x + 60, 320, 30, 50, '#8a5a2b', 3)
def i_home(x): return R(x + 30, 290, 90, 80, '#e9b58f', 4) + P([(x + 20, 290), (x + 75, 240), (x + 130, 290)], '#d98c7a') + R(x + 62, 322, 26, 48, '#8a5a2b', 3)
def i_repair(x): return R(x + 20, 330, 110, 40, WOOD, 4) + Ln(x + 30, 370, x + 30, 400, 5) + Ln(x + 120, 370, x + 120, 400, 5) + P([(x + 10, 255), (x + 140, 255), (x + 125, 290), (x + 25, 290)], '#6fb3d9') + Ln(x + 30, 290, x + 30, 330, 4) + Ln(x + 120, 290, x + 120, 330, 4) + R(x + 55, 310, 40, 20, '#2f7a4a', 3)
def i_heap(x): return ''.join(R(x + dx, y, w, h, c, 3) for dx, y, w, h, c in [(25, 350, 60, 22, '#2f7a4a'), (70, 335, 55, 22, '#3b6bb5'), (40, 320, 50, 20, '#2f7a4a'), (85, 360, 45, 14, '#8c93a6'), (55, 300, 40, 24, '#3b6bb5')])
b = box(30, 'Shop', i_shop(30)) + box(225, 'Home', i_home(225)) + box(420, 'Repair stall', i_repair(420)) + box(615, 'Heap', i_heap(615))
for x in (180, 375, 570): b += arrow(x + 2, 310, x + 43, 310, INK, 6)
b += T(400, 540, 'A small circuit board device, from new to thrown away', 's')
put('sci.electricity.microcontrollers.L5', 'setup.p1.2', b + title('The life story of a device'))

# ---------- renewable-and-not L3 a1.2: page with three columns ----------
b = R(60, 100, 680, 440, '#fff', 6)
heads = ['Days to years', 'Millions of years', 'Not sure']
cols3 = ['#bfe3a0', '#e3d3a0', '#d7c8ee']
for i, h in enumerate(heads):
    x = 60 + i * 680 / 3
    b += R(x, 100, 680 / 3, 70, cols3[i], 6) + T(x + 680 / 6, 143, h, 's')
b += Ln(60 + 680 / 3, 170, 60 + 680 / 3, 540, 4) + Ln(60 + 1360 / 3, 170, 60 + 1360 / 3, 540, 4)
for i in range(3):
    x = 60 + i * 680 / 3
    for k in range(4): b += Ln(x + 30, 230 + k * 70, x + 680 / 3 - 30, 230 + k * 70, 3, '#cfc8b0')
b += T(400, 580, 'Write each source in the column where it belongs', 's')
put('sci.energy.renewable-and-not.L3', 'setup.a1.2', b + title('Three columns'))

# ---------- stored-energy L3 spot.3: inverter box and a large battery in a room corner ----------
b = R(0, 60, 400, 540, '#f3e3c4', 0, 0) + R(400, 60, 400, 540, '#ead9b6', 0, 0) + Ln(400, 60, 400, 480, 4) + R(0, 480, 800, 120, '#c9a36a', 0, 0) + Ln(0, 480, 400, 480, 4) + Ln(400, 480, 800, 480, 4)
b += R(270, 300, 130, 180, '#d6dde3', 8) + R(290, 320, 90, 50, '#2f3a50', 4) + C(305, 400, 7, GREEN, 3) + C(335, 400, 7, YEL, 3) + Ln(290, 440, 380, 440, 4) + Ln(290, 455, 380, 455, 4)
b += R(440, 280, 230, 200, '#2f4f8f', 10) + R(470, 255, 40, 25, '#8c93a6', 4) + R(600, 255, 40, 25, '#8c93a6', 4) + T(520, 245, '+', 't').replace('x="520"', 'x="490"') + T(620, 245, '−', 't')
b += R(470, 320, 170, 80, '#fff', 4) + T(555, 372, 'BATTERY', 't')
b += D('M400,420 C415,440 425,400 440,420', 'none', 6, '#222') 
b += T(335, 520, 'Inverter', 's') + T(555, 520, 'Large battery', 's') + T(400, 575, 'In the corner of a room', 's')
put('sci.energy.stored-energy.L3', 'spot.3', b + title('A box and a big battery'))

# ---------- transfers L4 spot.0: pressure cooker with steam lifting the weight ----------
b = R(0, 470, 800, 130, '#c9a36a', 0, 0) + R(0, 60, 800, 410, '#f3e3c4', 0, 0)
b += R(200, 470, 400, 20, '#8c93a6', 5) + C(250, 485, 12, '#444', 3) + C(550, 485, 12, '#444', 3)
b += P([(280, 470), (520, 470), (520, 330), (280, 330)], STEEL).replace('stroke-linejoin', 'stroke-linejoin') + D('M270,335 C290,310 510,310 530,335 L520,350 L280,350Z', '#d6dde3', 5)
b += R(230, 380, 52, 18, '#2f3a50', 6) + R(518, 380, 52, 18, '#2f3a50', 6)
b += R(385, 288, 30, 30, '#8c93a6', 4) + R(380, 240, 40, 36, '#2f3a50', 5) 
for dx in (-26, 0, 26): b += D(f'M{400+dx},240 c-16,-20 16,-34 0,-56 c-12,-16 6,-24 0,-40', 'none', 12, '#fff') + D(f'M{400+dx},240 c-16,-20 16,-34 0,-56 c-12,-16 6,-24 0,-40', 'none', 3, '#9aa7b3')
b += T(400, 552, 'Pressure cooker', 't') + T(640, 215, 'steam pushes the weight up', 's', 'end').replace('end', 'middle').replace('x="640"', 'x="600"')
b += Ln(440, 255, 520, 225, 3)
put('sci.energy.transfers.L4', 'spot.0', b + title('The steam lifts the weight'))

# ---------- swachh-bharat L3 a4.2: litter sorted on newspaper with tally marks ----------
b = R(60, 90, 680, 460, '#f1ede0', 4)
for k in range(8): b += Ln(90, 120 + k * 12, 710, 120 + k * 12, 2, '#d4cfbf') if False else ''
kinds = [('Plastic wrappers', 5), ('Paper bits', 3), ('Leaves and peels', 7), ('Bottle caps', 2)]
def tally(x, y, n):
    s = ''
    for g in range(n // 5 + 1):
        m = 5 if g < n // 5 else n % 5
        for i in range(min(m, 4)): s += Ln(x + g * 52 + i * 10, y - 18, x + g * 52 + i * 10, y + 18, 4)
        if m == 5: s += Ln(x + g * 52 - 6, y + 10, x + g * 52 + 40, y - 10, 4)
    return s
def litter(i, x, y):
    if i == 0: return P([(x - 18, y - 10), (x + 18, y - 14), (x + 12, y + 12), (x - 14, y + 10)], '#e56b8a', 3) + P([(x - 18, y - 10), (x - 30, y - 16), (x - 26, y + 2)], '#e56b8a', 3)
    if i == 1: return R(x - 16, y - 14, 32, 28, W, 2, 3) + Ln(x - 9, y - 4, x + 9, y - 4, 2) + Ln(x - 9, y + 4, x + 9, y + 4, 2)
    if i == 2: return E(x, y, 20, 10, '#7fbf5a', 3, -25) + Ln(x - 14, y + 5, x + 14, y - 5, 2)
    return C(x, y, 14, '#c9503a', 3) + C(x, y, 7, '#e8a07a', 2)
for i, (n, c) in enumerate(kinds):
    y = 170 + i * 105
    b += litter(i, 120, y) + litter(i, 160, y + 6) + T(240, y + 8, n, 's', 'start') + tally(520, y, c)
b += T(400, 590, 'Each kind in its own row, with a tally mark for each piece', 's')
put('sci.environment.swachh-bharat.L3', 'setup.a4.2', b + title('Sorted litter on newspaper'))

# ---------- swachh L3 a5.2: finished T-shirt bag with vegetables ----------
b = D('M270,150 C270,260 280,300 300,330 L300,520 L500,520 L500,330 C520,300 530,260 530,150 L480,150 C480,230 470,270 400,280 C330,270 320,230 320,150Z', '#6fb3d9', 5)
b += D('M300,520 L500,520', 'none', 5) + Ln(300, 500, 500, 500, 3, '#4b8fb8', '10 8')
for dx, y, r, c in [(340, 360, 26, '#d6453b'), (400, 345, 24, '#e8593b'), (455, 360, 26, '#d6453b')]: b += C(dx, y, r, c, 4) + D(f'M{dx-8},{y-r+3} l8,-10 l8,10', '#5fae4a', 3)
b += P([(330, 400), (355, 400), (342, 450)], '#f28c28', 3) + P([(430, 395), (455, 395), (443, 445)], '#f28c28', 3)
for x in (330, 430): b += D(f'M{x},400 q3,-20 8,-30 M{x+10},400 q0,-20 -4,-28', 'none', 4, '#5fae4a')
b += E(400, 450, 40, 20, '#9ad07a', 4) + E(360, 470, 28, 18, '#bfe3a0', 4)
b += Ln(270, 150, 530, 150, 5) 
b += T(400, 570, 'Shoulder straps on top, vegetables inside', 's') + T(160, 200, 'Strap', 's') + Ln(205, 195, 285, 175, 3) + T(640, 200, 'Strap', 's') + Ln(595, 195, 515, 175, 3)
put('sci.environment.swachh-bharat.L3', 'setup.a5.2', b + title('A bag from an old T-shirt'))

# ---------- swachh L3 ch3.2: bowl of used water and measuring mug ----------
b = R(0, 460, 800, 140, '#c9a36a', 0, 0)
b += D('M120,300 L520,300 C510,420 470,470 320,470 C170,470 130,420 120,300Z', '#e8f0f5', 5) + D('M130,340 L510,340 C500,430 465,460 320,460 C175,460 140,430 130,340Z', '#9ad0e8', 0)
b += E(320, 300, 200, 22, '#cfe9f5', 5) + E(320, 340, 192, 16, '#7fbad6', 0)
b += R(260, 466, 120, 14, '#8c93a6', 4) 
b += D('M590,230 L700,230 L690,450 C690,470 600,470 600,450Z', '#e8f0f5', 5) + D('M601,330 L689,330 L683,448 C683,462 607,462 607,448Z', '#9ad0e8', 0) + D('M700,260 C760,260 760,360 693,350', 'none', 8)
for i, (y, lab) in enumerate([(300, '500'), (330, '400'), (360, '300'), (390, '200'), (420, '100')]):
    b += Ln(600, y, 622, y, 3) 
    b += T(640, y + 6, lab, 's', 'start').replace('class="s"', 'class="s" style="font-size:16px"')
b += T(335, 520, 'Bowl of used water', 's') + T(645, 520, 'Measuring mug', 's') + T(400, 570, 'Pour the used water into the mug and read the level', 's')
put('sci.environment.swachh-bharat.L3', 'setup.ch3.2', b + title('How much water did we use?') + T(740, 215, 'ml', 's', 'middle'))

# ---------- family-tree L4 a3.0: paper strip with pencil dot ----------
b = R(60, 260, 680, 60, W, 4) + C(110, 290, 9, INK, 2) + T(110, 375, '1 bacterium', 't', 'start').replace('x="110"', 'x="90"') + Ln(110, 340, 110, 310, 3)
b += T(400, 460, 'A long strip of paper, laid flat', 's') + T(400, 500, 'The pencil dot at one end stands for one bacterium', 's')
put('sci.evolution.family-tree-of-life.L4', 'setup.a3.0', b + title('The strip of paper'))

# ---------- family-tree L4 a4.1: two piles ----------
def pile(x, lab, cols, shapes):
    s = ''
    for i, (dx, dy) in enumerate([(-50, 0), (0, 0), (50, 0), (-25, -28), (25, -28), (0, -56)]):
        s += R(x + dx - 38, 360 + dy - 30, 76, 56, W, 4) + R(x + dx - 30, 360 + dy - 22, 60, 40, cols[i % len(cols)], 3)
    return s + T(x, 485, lab, 't')
b = pile(210, 'close cousins', ['#bfe3a0', '#e8c48a'], 0) + pile(590, 'look-alikes only', ['#bfe3f5', '#f6e08a'], 0)
b += T(400, 555, 'Two piles on a table, one for each choice', 's') + R(40, 420, 720, 14, WOOD, 3)
put('sci.evolution.family-tree-of-life.L4', 'setup.a4.1', b + title('Two piles'))

# ---------- fossils L4 a5.2: string with flags at 6.6 cm and 23 cm from the NOW end ----------
b = Ln(70, 330, 730, 330, 6, '#a77d44')
b += R(40, 290, 80, 80, W, 6, 4).replace('rx="6"', 'rx="6"') if False else ''
b += C(70, 330, 11, INK, 2) + T(70, 395, 'NOW end', 't')
def sflag(x, lab, col):
    return Ln(x, 330, x, 230, 5) + P([(x, 230), (x + 70, 250), (x, 270)], col, 4) + C(x, 330, 7, INK, 2) + T(x, 375, lab, 't')
x1, x2 = 70 + 6.6 * 25, 70 + 23 * 25
b += sflag(x1, '6.6 cm', RED) + sflag(x2, '23 cm', BLUE)
b += Ln(70, 440, x1, 440, 4) + T((70 + x1) / 2, 475, '6.6', 's')
b += Ln(70, 500, x2, 500, 4) + T((70 + x2) / 2, 535, '23', 's') + T(400, 585, 'distances in centimetres from the NOW end', 's')
put('sci.evolution.fossils-and-extinction.L4', 'setup.a5.2', b + title('Flags on the string'))

# ---------- food-safety L4 spot.3: idli under a mesh net, a fly outside ----------
def idli(x, y): return D(f'M{x-45},{y} C{x-45},{y-40} {x+45},{y-40} {x+45},{y} C{x+30},{y+14} {x-30},{y+14} {x-45},{y}Z', '#fffdf2', 4)
b = R(0, 440, 800, 160, '#c9a36a', 0, 0)
b += E(250, 440, 150, 36, W, 5) + E(250, 440, 120, 24, '#f4efe0', 3) + idli(205, 425) + idli(295, 425) + idli(250, 450)
b += D('M80,430 C80,250 420,250 420,430', 'rgba(255,255,255,.35)', 5, INK)
for k in range(6): b += D(f'M{110+k*50},{300+abs(k-2.5)*18} L{110+k*50},{436}', 'none', 1.5, '#8c93a6')
for k in range(5): b += D(f'M{90},{330+k*24} L{410},{330+k*24}', 'none', 1.5, '#8c93a6')
b += T(250, 290, 'Mesh net', 't') + T(250, 520, 'Plate of idli', 's')
b += E(590, 330, 12, 8, '#3b4a7a', 3) + E(580, 316, 14, 7, '#dfeaf2', 2.5, -30) + E(600, 316, 14, 7, '#dfeaf2', 2.5, 30) + C(603, 326, 5, '#c9503a', 2)
b += D('M590,280 q-10,10 0,20 q10,10 0,20', 'none', 3, '#9aa7b3', 'stroke-dasharray="6 6"') + T(620, 380, 'Fly stays outside', 's')
put('sci.food.food-safety.L4', 'spot.3', b + title('A net over the idli'))

# ---------- junk-food L5 a3.1: tally chart ----------
rows = ['Cartoon', 'Star', 'Colours', 'Free toy', 'Claim', 'Price']
b = R(120, 90, 560, 450, '#fff', 6) + R(120, 90, 560, 56, '#f2e4c8', 6) + T(240, 127, 'Trick', 't') + T(520, 127, 'Tally', 't') + Ln(380, 90, 380, 540, 4)
for i, r in enumerate(rows):
    y = 146 + i * 65
    b += Ln(120, y, 680, y, 3) + T(240, y + 42, r, 's')
b += T(400, 575, 'One tally mark for each trick you see', 's')
put('sci.food.junk-food.L5', 'setup.a3.1', b + title('Count the tricks'))

# ---------- junk-food L5 p1.0: diary table ----------
cols = ['What', 'When', 'Where', 'With whom', 'Hungry?', 'Taste']
b = R(40, 100, 720, 420, '#fff', 6) + R(40, 100, 720, 56, '#f2e4c8', 6)
w = 720 / 6
for i, c in enumerate(cols):
    b += T(40 + w * i + w / 2, 137, c, 's').replace('class="s"', 'class="s" style="font-size:18px"')
    if i: b += Ln(40 + w * i, 100, 40 + w * i, 520, 3)
for k in range(1, 6): b += Ln(40, 156 + k * 72, 760, 156 + k * 72, 3)
b += T(400, 570, 'Draw columns, then fill one row for each snack', 's')
put('sci.food.junk-food.L5', 'setup.p1.0', b + title('A food diary'))

# ---------- where-food-comes-from L4 spot.1: sacks of rice on wooden planks, gap along the wall ----------
b = R(0, 60, 800, 440, '#e9dcc0', 0, 0) + R(0, 500, 800, 100, '#b8a98a', 0, 0) + Ln(0, 500, 800, 500, 4)
b += R(30, 60, 50, 440, '#c9bfa5', 0, 4)
b += R(160, 440, 560, 26, WOOD, 3) + R(160, 466, 560, 26, '#b98a4e', 3) + Ln(350, 440, 350, 492, 3) + Ln(560, 440, 560, 492, 3)
def sack(x, y, w=130, h=150):
    return D(f'M{x},{y} C{x-10},{y-60} {x+w+10},{y-60} {x+w},{y} L{x+w+6},{y-h+30} L{x+w-20},{y-h} L{x+20},{y-h} L{x-6},{y-h+30}Z', '#e8dcc0', 5) + Ln(x + 20, y - h + 14, x + w - 20, y - h + 14, 3, '#a58a5a', '6 5') + T(x + w / 2, y - 60, 'RICE', 't')
for x in (190, 340, 490): b += sack(x, 440)
b += Ln(84, 330, 156, 330, 4, RED) + Ln(84, 318, 84, 342, 4, RED) + Ln(156, 318, 156, 342, 4, RED) + T(120, 300, 'gap', 't')
b += T(400, 545, 'Sacks stand on wooden planks, with a gap along the wall', 's') + T(55, 545, 'wall', 's')
put('sci.food.where-food-comes-from.L4', 'spot.1', b + title('Sacks of rice in a shop'))

# ---------- where-food-comes-from L4 a1.0: newspaper on floor, plate of rice mixed with tissue bits ----------
b = R(0, 380, 800, 220, '#d8c9a6', 0, 0) + P([(110, 180), (700, 160), (740, 520), (80, 540)], '#f1ede0', 5)
for k in range(9): b += Ln(125 + k * 6, 215 + k * 36, 690 + k * 5, 200 + k * 36, 2, '#cfc8b0')
b += E(400, 360, 190, 80, W, 6) + E(400, 360, 150, 58, '#f4efe0', 3)
import random as _r; rn = _r.Random(3)
for i in range(70):
    a, r = rn.random() * 6.283, rn.random() ** .5 * 130
    x, y = 400 + r * math.cos(a), 360 + r * .38 * math.sin(a)
    b += E(round(x), round(y), 9, 3.5, '#fffdf2', 1.5, rn.randint(0, 170))
for i in range(14):
    a, r = rn.random() * 6.283, rn.random() ** .5 * 120
    x, y = 400 + r * math.cos(a), 360 + r * .38 * math.sin(a)
    b += P([(x - 7, y - 4), (x + 3, y - 6), (x + 7, y + 3), (x - 3, y + 5)], '#f0b9c8', 2)
b += T(400, 255, 'Plate of rice mixed with torn tissue', 't') + T(400, 470, 'Newspaper spread on the floor', 's')
put('sci.food.where-food-comes-from.L4', 'setup.a1.0', b + title('Rice and tissue on a plate'))

# ---------- direction-and-size L5 p1.2: three arrows tip to tail and the long sum ----------
b = R(60, 90, 680, 440, '#fff', 6)
p0 = (130, 440); p1 = (270, 340); p2 = (420, 380); p3 = (560, 250)
b += arrow(*p0, *p1, BLUE, 6) + arrow(*p1, *p2, ORG, 6) + arrow(*p2, *p3, GREEN, 6)
b += arrow(p0[0], p0[1] + 30, p3[0], p3[1] + 30, RED, 8)
b += C(p0[0], p0[1], 8, INK, 2) + T(p0[0] - 10, p0[1] + 70, 'start', 's') + T(p3[0] + 20, p3[1] - 20, 'end', 's')
b += T(180, 350, '1', 't') + T(350, 400, '2', 't') + T(500, 330, '3', 't') + T(380, 505, 'Long arrow: the straight sum', 's')
put('sci.forces.direction-and-size.L5', 'setup.p1.2', b + title('Arrows tip to tail'))

# ---------- direction-and-size L5 ch1.2: ruler beside the sag ----------
b = R(0, 480, 800, 120, '#c9a36a', 0, 0)
b += Ln(120, 120, 120, 480, 8, '#8c93a6') + Ln(680, 120, 680, 480, 8, '#8c93a6') + C(120, 150, 9, INK, 2) + C(680, 150, 9, INK, 2)
b += Ln(120, 150, 680, 150, 3, '#cfc8b0', '10 8') + D('M120,150 Q400,450 680,150', 'none', 4, INK)
b += Ln(400, 150, 400, 300, 4, RED, '8 6')
b += R(460, 150, 40, 150, '#f6e08a', 4)
for k in range(21):
    y = 150 + k * 7.5
    b += Ln(460, y, 460 + (26 if k % 5 == 0 else 14), y, 3)
b += T(515, 235, '20 cm', 't', 'start') + T(400, 100, 'The sag: from the line of the hooks to the middle of the thread', 's')
b += T(120, 520, 'Chair hook', 's') + T(680, 520, 'Chair hook', 's') + arrow(425, 150, 425, 296, INK, 4) if False else ''
b += T(120, 520, 'Chair', 's') + T(680, 520, 'Chair', 's')
put('sci.forces.direction-and-size.L5', 'setup.ch1.2', b + title('Measure the sag'))

# ---------- everyday-forces L4 a6.2: four copies of a tilted book, each with a different surface ----------
b = ''
surf = [('Bare ramp', None), ('Paper', '#fffdf2'), ('Cloth', '#c9503a'), ('Plastic bag', '#d7ecf7')]
for i, (lab, top) in enumerate(surf):
    x0, y0 = 30 + i * 190, 450
    b += P([(x0, y0), (x0 + 140, y0), (x0 + 140, y0 - 50)], '#e0d4b0', 0).replace('stroke-width="0"', 'stroke-width="0"') if False else ''
    g = f'<g transform="rotate(-18 {x0} {y0})">' + R(x0, y0 - 12, 165, 12, '#b98a4e', 3)
    if top:
        g += R(x0 + 2, y0 - 18, 161, 7, top, 2)
        if lab == 'Cloth': g += ''.join(Ln(x0 + 8 + k * 12, y0 - 18, x0 + 8 + k * 12, y0 - 11, 2, '#8a2a1a') for k in range(13))
    g += R(x0 + 40, y0 - 18 - 32 - (3 if top else 0), 80, 32, '#3b6bb5', 4) + R(x0 + 44, y0 - 18 - 28 - (3 if top else 0), 72, 6, '#f1ede0', 0) + '</g>'
    b += g + Ln(x0, y0, x0 + 150, y0, 4, '#8c93a6', '8 6') + T(x0 + 75, 510, lab, 's')
b += T(400, 575, 'The same tilted book, four different surfaces', 's')
put('sci.forces.everyday-forces.L4', 'setup.a6.2', b + title('Four surfaces, one book'))

# ---------- four-forces L4 spot.4: rainy sky through a window with lightning ----------
b = R(0, 60, 800, 540, '#e9dcc0', 0, 0) + R(150, 100, 500, 400, '#5a6a8a', 10, 10)
b += D('M170,120 L630,120 L630,480 L170,480Z', '#4a5878', 0)
b += E(260, 190, 90, 46, '#6c7a96', 0) + E(340, 170, 100, 56, '#6c7a96', 0) + E(430, 185, 90, 46, '#6c7a96', 0) + E(520, 175, 100, 54, '#6c7a96', 0)
b += P([(400, 215), (440, 215), (410, 300), (450, 300), (385, 440), (400, 330), (365, 330)], '#fff3a8', 4)
b += R(170, 440, 460, 40, '#3a4a38', 0, 0)
for k in range(46):
    x = 180 + (k * 37) % 440; y = 240 + (k * 53) % 190
    b += Ln(x, y, x - 8, y + 20, 3, '#bfe3f5')
b += Ln(400, 100, 400, 500, 8) + Ln(150, 300, 650, 300, 8)
b += R(150, 100, 500, 400, 'none', 10, 10)
b += T(400, 545, 'Rain and a bright bolt between cloud and ground', 's') + T(400, 585, 'seen through a window', 's')
put('sci.forces.four-forces.L4', 'spot.4', b + title('A bolt in the rain'))

# ---------- four-forces L4 a1.1: ten paper slips ----------
notes = ['Fridge magnet', 'Dropped spoon', 'Pushing a door', 'Pulling a cart', 'Kicked ball', 'Stretched rubber band', 'Rubbing hands', 'Falling leaf', 'Opening a drawer', 'Swinging a bat']
b = ''
for i, n in enumerate(notes):
    r, c = divmod(i, 5)
    x, y = 30 + c * 148, 140 + r * 190
    rot = [-3, 2, -2, 3, -1][c] * (1 if r == 0 else -1)
    b += f'<g transform="rotate({rot} {x + 66} {y + 70})">' + R(x, y, 132, 140, '#fffdf2', 4) + Ln(x + 12, y + 28, x + 120, y + 28, 2, '#e56b8a') + '</g>'
    words = n.split(' ', 1) if len(n) > 11 else [n]
    for j, w in enumerate(words): b += T(x + 66, y + 70 + j * 26, w, 's').replace('class="s"', 'class="s" style="font-size:18px"')
b += T(400, 560, 'Ten slips, one push or pull on each', 's')
put('sci.forces.four-forces.L4', 'setup.a1.1', b + title('Slips of paper'))

# ---------- four-forces L5 a3.2: two plates, plus and minus, arrows pulling together ----------
b = R(150, 190, 40, 280, '#c9d6df', 6) + R(610, 190, 40, 280, '#c9d6df', 6)
for k in range(5):
    b += T(170, 235 + k * 55, '+', 't') if False else ''
    b += T(212, 245 + k * 55, '+', 't') + T(588, 245 + k * 55, '−', 't')
b += arrow(240, 330, 380, 330, RED, 8) + arrow(560, 330, 420, 330, RED, 8)
b += T(170, 170, 'Plate A', 's') + T(630, 170, 'Plate B', 's') + T(400, 290, 'pull', 't')
b += T(400, 545, 'Unlike charges pull the plates together', 's')
put('sci.forces.four-forces.L5', 'setup.a3.2', b + title('Plus and minus pull'))

# ---------- pollution L5 spot.4: two patches of soil, one green and one bare grey ----------
def sprout(x, y, h=70):
    return D(f'M{x},{y} L{x},{y-h}', 'none', 5, '#3f8a3a') + E(x - 16, y - h * .6, 18, 8, '#5fae4a', 3, -30) + E(x + 16, y - h, 18, 8, '#5fae4a', 3, 30)
b = R(40, 300, 340, 200, '#6b4a2e', 10) + R(420, 300, 340, 200, '#a9a39a', 10)
b += R(40, 300, 340, 24, '#8a6a46', 0, 0) + R(420, 300, 340, 24, '#c5bfb5', 0, 0)
for x in (90, 150, 210, 270, 330): b += sprout(x, 300, 60 + (x % 3) * 12)
for x, y in [(470, 360), (540, 420), (610, 380), (680, 440), (720, 360), (500, 470), (640, 470)]: b += E(x, y, 9, 5, '#8c867c', 2)
b += T(210, 540, 'Green plants growing', 't') + T(590, 540, 'Bare, grey soil', 't') + T(400, 580, 'Two patches of soil side by side', 's')
put('sci.environment.pollution.L5', 'spot.4', b + title('Two patches of soil'))

# ---------- local-environments L1 spot.1: peepal sapling growing from the top of an old wall ----------
b = R(0, 460, 800, 140, '#c9a36a', 0, 0) + R(100, 330, 600, 170, '#d9b48a', 6)
for k in range(5): b += Ln(100, 330 + k * 34, 700, 330 + k * 34, 3, '#a8845a')
for r, off in enumerate((0, 60)):
    for x in range(100 + off, 700, 120): b += Ln(x, 330 + r * 68, x, 330 + r * 68 + 34, 3, '#a8845a')
b += R(90, 310, 620, 28, '#c4a07a', 6)
b += D('M400,312 C395,270 410,240 400,200', 'none', 8, '#7a5a3a')
def heart(x, y, rot, sc=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})"><path d="M0,0 C-30,-18 -42,-52 -16,-62 C-6,-65 0,-58 0,-52 C0,-58 6,-65 16,-62 C42,-52 30,-18 0,0Z" fill="#5fae4a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M0,0 L0,-46" stroke="{INK}" stroke-width="2.5"/></g>'
b += D('M400,230 L350,205', 'none', 4, '#7a5a3a') + D('M400,200 L440,170', 'none', 4, '#7a5a3a') + D('M400,255 L450,235', 'none', 4, '#7a5a3a')
b += heart(350, 205, -60, 1) + heart(440, 170, 60, 1) + heart(450, 235, 80, .9) + heart(400, 200, 0, 1.1)
b += T(400, 540, 'Peepal sapling on top of an old wall', 't') + T(560, 220, 'heart-shaped leaves', 's', 'start') + Ln(520, 215, 475, 195, 3)
put('sci.habitats.local-environments.L1', 'spot.1', b + title('A tree starts on a wall'))

# ---------- lands-and-lives L4 spot.0: street with flat and sloping roofs, a gutter ----------
b = R(0, 60, 800, 540, '#dcebc4', 0, 0) + R(0, 460, 800, 140, '#f4efe0', 0, 0) + Ln(0, 520, 800, 520, 4, '#cfc8b0', '18 14') + Ln(0, 460, 800, 460, 4)
def h_flat(x, col): return R(x, 300, 150, 160, col, 4) + R(x - 8, 288, 166, 16, '#b8b2a4', 4) + R(x + 20, 335, 36, 40, SKY, 3) + R(x + 90, 335, 36, 40, SKY, 3) + R(x + 55, 400, 40, 60, '#8a5a2b', 3)
def h_slope(x, col, gut=False):
    s = R(x, 320, 150, 140, col, 4) + P([(x - 14, 322), (x + 75, 240), (x + 164, 322)], '#c9503a') + R(x + 20, 355, 36, 36, SKY, 3) + R(x + 94, 355, 36, 36, SKY, 3) + R(x + 55, 400, 40, 60, '#8a5a2b', 3)
    if gut: s += Ln(x - 14, 328, x + 75, 248, 7, '#6a7a8a') + Ln(x - 14, 328, x - 24, 328, 7, '#6a7a8a') + Ln(x - 24, 328, x - 24, 440, 6, '#6a7a8a')
    return s
b += h_slope(30, '#f0c27b', True) + h_flat(220, '#e9b58f') + h_slope(410, '#d9d2bd') + h_flat(600, '#f0c27b')
b += T(100, 190, 'Sloping roof', 's') + T(100, 215, 'with a gutter', 's') + T(295, 270, 'Flat roof', 's') + T(485, 215, 'Sloping roof', 's') + Ln(40, 230, 40, 300, 0) 
b += T(30, 500, 'gutter', 's', 'start').replace('x="30"', 'x="46"').replace('y="500"', 'y="478"') if False else ''
b += T(400, 570, 'A street: some roofs flat, some sloping, one with a gutter', 's')
put('sci.habitats.lands-and-lives.L4', 'spot.0', b + title('Roofs along a street'))

# ---------- finding-out-whats-inside L3 spot.5: water bottle label with a small table ----------
b = '<g transform="translate(32 20) scale(.92)">' + D('M330,100 L330,60 L470,60 L470,100 C560,130 590,170 590,240 L590,540 C590,570 560,580 530,580 L270,580 C240,580 210,570 210,540 L210,240 C210,170 240,130 330,100Z', '#e8f4fb', 6)
b += R(205, 270, 390, 250, W, 6) + R(205, 270, 390, 50, BLUE, 6) + T(400, 305, 'Mineral water', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#4aa3df"')
b += T(400, 352, 'What is in it', 's') + T(300, 352, '', 's')
rows = [('Calcium', 'mg per litre'), ('Magnesium', 'mg per litre'), ('Sodium', 'mg per litre')]
b += Ln(400, 365, 400, 505, 3) + Ln(215, 365, 585, 365, 3)
for i, (n, u) in enumerate(rows):
    y = 365 + (i + 1) * 46
    b += T(225, y - 14, n, 's', 'start') + Ln(215, y, 585, y, 3) + Ln(430, y - 14, 560, y - 14, 3, '#cfc8b0')
b += T(400, 300 - 0, '', 's')
b += R(330, 40, 140, 30, '#4aa3df', 6) + '</g>' + T(400, 590, 'A table on the label lists what is in the water', 's')
put('sci.chemistry-detectives.finding-out-whats-inside.L3', 'spot.5', b)

# ---------- polymers L4 spot.5: frayed edge of a cotton cloth, threads coming apart into loose fibres ----------
b = R(40, 90, 520, 420, '#e56b8a', 0, 0)
for k in range(0, 420, 14): b += Ln(40, 90 + k, 560, 90 + k, 5, '#d4577a') + Ln(40 + k * 1.2 % 520, 90, 40 + k * 1.2 % 520, 510, 5, '#f0a0b8') if False else ''
for k in range(34): b += Ln(40, 100 + k * 12.4, 560, 100 + k * 12.4, 4, '#d4577a')
for k in range(44): b += Ln(50 + k * 12, 90, 50 + k * 12, 510, 3, '#f0a0b8')
b += R(560, 90, 190, 420, '#fff6e0', 0, 0)
for k in range(34):
    y = 100 + k * 12.4
    L = 70 + (k * 37) % 110
    b += D(f'M560,{y} q{L*.4},{(k%5)-2} {L*.7},{(k%7)-3} t{L*.3},{(k%3)-1}', 'none', 3, '#d4577a')
for k in range(12):
    y = 105 + k * 34 + (k % 3) * 6
    b += D(f'M650,{y} q30,-8 60,2 q20,6 30,-2', 'none', 1.5, '#f0b4c4')
b += Ln(560, 90, 560, 510, 4, INK, '6 5') + T(300, 550, 'Woven cloth', 's') + T(655, 550, 'Frayed edge', 's') + T(400, 585, 'Threads come apart into loose fibres', 's')
put('sci.chemistry.polymers.L4', 'spot.5', b + title('The edge of a cotton sari'))

# ---------- keys-and-kingdoms L5 spot.4: square salt pans seen from above, pale pink water, white heaps ----------
b = R(40, 90, 720, 420, '#e9dcc0', 6)
for i in range(3):
    for j in range(2):
        x, y = 70 + i * 232, 120 + j * 200
        b += R(x, y, 200, 170, '#f3c9d0', 4) + R(x + 12, y + 12, 176, 146, '#f9d9de', 0)
for j in range(2):
    for i in range(3):
        x, y = 70 + i * 232, 120 + j * 200
        b += P([(x, y + 170), (x + 50, y + 150), (x + 100, y + 170)], W, 3) + P([(x + 120, y + 170), (x + 150, y + 142), (x + 190, y + 170)], W, 3)
        b += Ln(x + 10, y + 8, x + 190, y + 8, 6, '#ffffff')
b += T(400, 545, 'Square pans: pale pink water, heaps of white salt along the edges', 's')
put('sci.classification.keys-and-kingdoms.L5', 'spot.4', b + title('Salt pans from above'))

# ---------- engines-and-fridges L4 spot.2: pavement stall under a row of outdoor AC boxes ----------
b = R(0, 60, 800, 540, '#e9dcc0', 0, 0) + R(0, 520, 800, 80, '#b8a98a', 0, 0) + Ln(0, 520, 800, 520, 4)
for x in (80, 330, 580):
    b += R(x, 90, 150, 100, '#e6ebef', 6) + C(x + 75, 140, 36, '#c9d2da', 4) + ''.join(Ln(x + 75, 140, x + 75 + 32 * math.cos(a), 140 + 32 * math.sin(a), 3) for a in (0, 2.1, 4.2)) + R(x + 10, 105, 20, 5, '#8c93a6', 2, 2)
    for k in range(3): b += D(f'M{x+30+k*45},205 q10,15 0,30 t0,30', 'none', 5, '#f6a27a') + D(f'M{x+30+k*45},205 q10,15 0,30 t0,30', 'none', 2, '#e8593b')
b += R(30, 300, 740, 12, '#8c93a6', 3)
b += R(160, 350, 220, 30, WOOD, 4) + Ln(180, 380, 180, 520, 6) + Ln(360, 380, 360, 520, 6) + R(210, 320, 120, 30, YEL, 4) + C(250, 335, 10, '#e8593b', 3) + C(290, 335, 10, '#5fae4a', 3)
b += R(500, 360, 180, 160, '#b98a4e', 4) + R(520, 380, 60, 60, '#e8a24a', 3) + R(600, 380, 60, 60, '#9ad07a', 3)
b += T(400, 300 - 12, '', 's') + T(270, 548, 'Stall', 's') + T(590, 548, 'Shelf of goods', 's') + T(400, 590, 'Hot air from the AC boxes blows down on the pavement', 's')
put('sci.energy.engines-and-fridges.L4', 'spot.2', b + title('Hot air over a pavement stall'))

# ---------- cycles-and-decomposers L4 spot.0: tree with a thick layer of fallen leaves, lowest layer dark and crumbly ----------
b = R(0, 60, 800, 270, '#dff0f7', 0, 0) + '<g transform="translate(365 330) scale(.72) translate(-365 -330)">'
b += R(330, 150, 70, 220, '#8a5a2b', 5) + D('M365,170 C320,120 250,110 230,60 L300,60 C320,100 380,120 395,100 C400,80 380,60 370,60 L430,60 C450,110 480,100 520,70 L560,60 C540,120 440,140 365,170Z', '#5fae4a', 0)
b += E(250, 130, 120, 60, '#5fae4a', 5) + E(380, 90, 130, 70, '#6fbf56', 5) + E(500, 140, 110, 56, '#5fae4a', 5)
b += R(330, 150, 70, 180, '#8a5a2b', 5) + '</g>'
b += R(0, 330, 800, 270, '#6b4a2e', 0, 0)
layers = [(330, 380, '#e8a24a', 'Fresh leaves'), (380, 440, '#a9702e', 'Older, browner'), (440, 520, '#4a3220', 'Dark and crumbly')]
for y0, y1, col, lab in layers:
    b += R(0, y0, 800, y1 - y0, col, 0, 0) + Ln(0, y0, 800, y0, 3)
for k in range(30): b += E(30 + k * 26, 345 + (k % 3) * 9, 14, 5, '#d2791e', 2, (k * 47) % 180)
for k in range(24): b += E(40 + k * 33, 395 + (k % 3) * 10, 13, 4, '#7a4a20', 2, (k * 31) % 180)
for k in range(40): b += C(20 + k * 20, 460 + (k * 13) % 50, 4, '#2e1e12', 0)
b += R(0, 520, 800, 80, '#8a6a46', 0, 0) + Ln(0, 520, 800, 520, 3)
b += R(560, 335, 220, 40, '#fff', 4).replace('fill="#fff"', 'fill="#fff" fill-opacity=".85"') + T(670, 363, 'Fresh leaves', 's')
b += R(560, 392, 220, 40, '#fff', 4).replace('fill="#fff"', 'fill="#fff" fill-opacity=".85"') + T(670, 420, 'Older, browner', 's')
b += R(560, 450, 220, 40, '#fff', 4).replace('fill="#fff"', 'fill="#fff" fill-opacity=".85"') + T(670, 478, 'Dark and crumbly', 's')
b += T(400, 570, 'Cut through the ground under a tree, side view', 's')
put('sci.ecology.cycles-and-decomposers.L4', 'spot.0', b + title('Layers under a tree'))

# ---------- levels-of-life L5 spot.6: tall red termite mound beside a dry road, tiny termites at one opening ----------
b = R(0, 60, 800, 330, '#fbe6c0', 0, 0) + R(0, 390, 800, 210, '#d8b078', 0, 0) + R(0, 440, 800, 90, '#c9a36a', 0, 0) + Ln(0, 440, 800, 440, 4) + Ln(0, 530, 800, 530, 4)
b += Ln(0, 485, 800, 485, 4, '#a98a5a', '20 16')
b += D('M470,440 C470,380 480,330 490,260 C495,200 500,150 520,110 C530,95 545,95 555,110 C575,150 580,200 590,260 C600,330 620,380 640,440Z', '#b8502e', 5)
for k in range(5): b += D(f'M{490+k*5},{300+k*30} C{520},{290+k*30} {560},{300+k*30} {600+k*4},{310+k*30}', 'none', 2.5, '#8a3a1e')
b += E(515, 380, 13, 22, '#2e1e12', 3)
for x, y in [(505, 392), (512, 400), (522, 394), (530, 402), (508, 408)]: b += E(x, y, 3.5, 2, '#fff6e0', 1.5)
b += T(270, 330, 'Termite mound', 't') + Ln(400, 322, 480, 300, 3) + T(270, 540, 'Dry road', 's', 'middle').replace('y="540"', 'y="500"') + T(250, 585, 'Tiny termites at one opening', 's') + Ln(330, 570, 500, 405, 3)
put('sci.ecology.levels-of-life.L5', 'spot.6', b + title('A tall mound by the road'))

# ---------- body-plans L5 spot.4: jetty post covered with small grey cone-shaped barnacles ----------
b = R(0, 60, 800, 540, SKY, 0, 0) + R(0, 360, 800, 240, '#6fb3d9', 0, 0) + D('M0,360 q50,-14 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0', 'none', 4)
b += R(330, 90, 140, 500, '#8a5a2b', 6)
for k in range(8): b += Ln(335, 130 + k * 55, 465, 140 + k * 55, 2, '#6a4220')
import random as _r2; rb = _r2.Random(11)
for i in range(90):
    x, y = rb.randint(345, 455), rb.randint(310, 520); r = rb.randint(7, 13)
    b += P([(x - r, y + r * .6), (x + r, y + r * .6), (x + r * .35, y - r), (x - r * .35, y - r)], '#b9b9b2', 2.5) + Ln(x - r * .35, y - r, x + r * .35, y - r, 2.5)
b += Ln(330, 360, 470, 360, 5, '#ffffff', '10 8')
b += T(230, 300, 'Wooden jetty post', 's') + Ln(290, 310, 330, 330, 3) + T(600, 440, 'Small grey cones', 's') + Ln(540, 430, 460, 430, 3) + T(600, 240, 'low tide', 's') + T(250, 395, 'water level', 's') if False else ''
b += T(215, 250, 'Jetty post', 's') + Ln(275, 255, 330, 275, 3) + T(620, 450, 'Barnacles:', 's') + T(620, 478, 'small grey cones', 's') + Ln(555, 450, 465, 440, 3)
b += T(630, 330, 'water at low tide', 's') + Ln(570, 342, 475, 360, 3)
put('sci.animals.body-plans.L5', 'spot.4', b + title('Barnacles on a post'))

"""Code-drawn 'Spot it around you' pictures and set-up pictures (batch h543): single objects, tools, tables, set-ups.
python3 app/build/drawings_py/map_h543.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

W, CREAM = '#ffffff', '#fff6e0'
RED, ORG, YEL, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
WOOD, STEEL, SKY, WALL, BROWN = '#c9a36a', '#c9d3dc', '#bfe3f5', '#f2e4c8', '#a0693a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 40, s, 't')
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def C(x, y, r, f, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}"/>'
def E(x, y, rx, ry, f, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def P(ps, f, sw=4): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def D(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" ' + ('' if 'stroke="' in extra else f'stroke="{INK}" ') + f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def L(x1, y1, x2, y2, col=INK, w=4, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); n = 15
    h = [(x2, y2), (x2 - n * math.cos(a - .45), y2 - n * math.sin(a - .45)), (x2 - n * math.cos(a + .45), y2 - n * math.sin(a + .45))]
    return L(x1, y1, x2 - n * .6 * math.cos(a), y2 - n * .6 * math.sin(a), col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def table(x, y, cw, rh, cols, rows, head=None, rowhead=None, hf='#f6e3a8'):
    """cols x rows grid; head = column titles; rowhead = row titles (extra first column of width cw)"""
    s = ''; n0 = 1 if rowhead else 0; nc = cols + n0
    for r in range(rows + 1):
        for c in range(nc):
            top = r == 0
            f = hf if (top or (rowhead and c == 0)) else W
            s += R(x + c * cw, y + r * rh, cw, rh, f, 0, 3)
            t = None
            if top and head and c - n0 >= 0: t = head[c - n0]
            if (not top) and rowhead and c == 0: t = rowhead[r - 1]
            if t: s += T(x + c * cw + cw / 2, y + r * rh + rh / 2 + 7, t, 's')
    return s
def ground(y=500, col='#dcebc4'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{col}"/>'
def bgrect(col): return f'<rect x="0" y="0" width="800" height="600" fill="{col}"/>'
def table_top(y=430): return R(40, y, 720, 36, WOOD, 6) + R(90, y + 36, 24, 120, '#a77d44') + R(686, y + 36, 24, 120, '#a77d44')
def idli(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + D('M-34,0 C-34,-30 34,-30 34,0 C34,10 -34,10 -34,0Z', '#fdfaf0') + D('M-20,-12 C-8,-20 8,-20 20,-12', 'none', 3, 'opacity=".5"') + '</g>'

# ===== germs.L3 spot.3: upturned cane basket over idlis =====
b = bgrect('#f3ead0') + table_top(430)
b += E(400, 428, 190, 26, '#f4f4f4') + E(400, 424, 160, 18, '#e6e6e6', 3)
for x in (330, 400, 470): b += idli(x, 418)
b += f'<defs><clipPath id="bk"><path d="M205,425 C205,170 595,170 595,425Z"/></clipPath></defs>'
b += D('M205,425 C205,170 595,170 595,425Z', '#d9a85c')
w = '<g clip-path="url(#bk)">'
for x in range(205, 600, 36): w += L(x, 180, x, 430, '#8a5a25', 3)
for y in range(230, 430, 36): w += L(200, y, 600, y, '#8a5a25', 3)
b += w + '</g>' + D('M205,425 C205,170 595,170 595,425Z', 'none', 5) + C(400, 232, 14, '#8a5a25', 4)
put('sci.microorganisms.germs.L3', 'spot.3', b + title('A basket over the idlis') + T(400, 585, 'a plate of idlis on the dining table', 's'))

# ===== microbes-everywhere.L2 spot.0: katori covered with a plate =====
b = bgrect('#2b3a6b') + '<circle cx="690" cy="100" r="28" fill="#fff3b0"/><circle cx="704" cy="92" r="24" fill="#2b3a6b"/>'
b += R(60, 380, 680, 26, WOOD, 4) + R(60, 406, 680, 14, '#a77d44', 3)
b += P([(300, 300), (500, 300), (475, 380), (325, 380)], STEEL, 4) + E(400, 300, 100, 14, '#e4eaf0', 3)
b += E(400, 296, 170, 20, '#eef2f5') + E(400, 292, 120, 11, '#d8dfe6', 3)
put('sci.microorganisms.microbes-everywhere.L2', 'spot.0', b + T(400, 40, 'A katori under a plate', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#2b3a6b"') + T(400, 470, 'on a kitchen shelf at night', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2b3a6b"'))

# ===== microbes-everywhere.L5 setup.a2.0: paper strip, six boxes =====
b = R(30, 220, 740, 130, '#fffdf4', 4, 5)
for i in range(6):
    b += R(30 + i * 123.3, 220, 123.3, 130, 'none', 0, 4) + T(30 + i * 123.3 + 61.6, 300, str(i + 1), 't').replace('class="t"', 'class="t" style="font-size:44px"')
put('sci.microorganisms.microbes-everywhere.L5', 'setup.a2.0', b + title('One paper strip, six equal boxes') + T(400, 410, 'fold it to make six equal boxes, then number them 1 to 6', 's'))

# ===== brain-habits.L5 setup.a3.0: cup, spoon, timer, paper =====
b = bgrect('#f3ead0') + table_top(400)
b += P([(110, 280), (250, 280), (232, 400), (128, 400)], '#f7f7f7') + E(180, 280, 70, 10, '#eaeaea', 4)
b += L(310, 392, 400, 365, INK, 12) + L(310, 392, 400, 365, STEEL, 7) + E(420, 358, 26, 13, STEEL, 4, -18)
b += R(610, 384, 130, 16, '#fffdf4', 2, 4)
b += C(520, 358, 40, '#f7c8c0') + C(520, 358, 28, W, 3) + L(520, 358, 520, 338, INK, 4) + L(520, 358, 534, 364, INK, 4) + R(510, 310, 20, 10, INK, 2, 2)
b += T(180, 250, 'paper cup', 's') + T(520, 290, 'timer', 's') + T(675, 372, 'paper', 's') + T(380, 330, 'steel spoon', 's')
put('sci.mind.brain-habits.L5', 'setup.a3.0', b + title('Cup, spoon, timer and paper'))

# ===== momentum.L5 setup.a1.2: table 3 rows (balls) x 3 columns (heights) =====
b = table(100, 120, 150, 80, 3, 3, ['Height 1', 'Height 2', 'Height 3'], ['Ball 1', 'Ball 2', 'Ball 3'])
put('sci.motion.momentum.L5', 'setup.a1.2', b + title('Three balls, three heights') + T(400, 500, 'a row for each ball, a column for each height', 's'))

# ===== cause-and-effect.L4 spot.5: kite and air pushed down =====
b = bgrect(SKY) + ground(545, '#dcebc4')
b += P([(400, 110), (470, 200), (400, 330), (330, 200)], RED) + P([(400, 110), (470, 200), (400, 215)], '#f7a08c', 3) + P([(400, 215), (470, 200), (400, 330)], '#c84028', 3) + P([(400, 215), (330, 200), (400, 110)], '#f08060', 3)
b += L(400, 110, 400, 330, INK, 3) + L(330, 200, 470, 200, INK, 3)
b += D('M400,335 C390,380 420,420 400,470 C385,490 420,510 410,525', 'none', 3)
b += P([(400, 330), (365, 360), (385, 370)], YEL, 3) + P([(400, 330), (435, 358), (418, 370)], BLUE, 3)
for x in (290, 340, 460, 510): b += arr(x, 300, x, 440, '#2a6fa8', 6)
put('sci.order-chaos.cause-and-effect.L4', 'spot.5', b + title('A kite pushes the air down') + T(400, 585, 'arrows show the air being pushed down by the kite', 's'))

# ===== entropy.L4 spot.3: fridge from the side, warm air rising behind =====
b = bgrect('#f3ead0') + R(0, 520, 800, 80, '#d8c9a0', 0, 0) + R(540, 80, 30, 440, '#e6d8b6', 0, 4)
b += R(220, 150, 230, 370, '#e9f1f6', 10) + R(224, 154, 8, 362, '#cfd9e0', 0, 0) + R(258, 200, 10, 80, STEEL, 5, 3)
b += R(450, 160, 26, 350, '#6b7388', 4)
for y in range(180, 500, 22): b += L(455, y, 471, y, '#b9c0d0', 3)
b += R(240, 520, 20, 14, '#8c93a6', 3) + R(420, 520, 20, 14, '#8c93a6', 3)
for x in (492, 516):
    b += f'<path d="M{x},480 C{x - 14},430 {x + 14},400 {x},350 C{x - 14},300 {x + 14},270 {x},220 C{x - 14},180 {x + 14},150 {x},110" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
    b += P([(x, 92), (x - 9, 116), (x + 9, 116)], RED, 3)
b += T(590, 300, 'warm air rises', 's', 'start') + T(590, 330, 'from the back', 's', 'start') + T(335, 340, 'fridge, side view', 's')
put('sci.order-chaos.entropy.L4', 'spot.3', b + title('Warm air behind the fridge'))

# ===== soil-and-crops.L3 spot.6: brown river after heavy rain =====
b = bgrect('#aab2bd')
for x, y, r in ((150, 110, 70), (260, 90, 85), (380, 120, 75), (520, 90, 90), (650, 120, 72)): b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8a93a0"/>'
b += R(0, 200, 800, 160, '#7da35a', 0, 0)
b += D('M0,360 C200,330 300,400 450,380 C600,360 700,400 800,370 L800,600 L0,600Z', '#9c6b3e', 4)
for x, y in ((120, 450), (300, 500), (480, 440), (650, 510), (560, 560), (200, 560)): b += f'<path d="M{x},{y} q40,-14 80,0" fill="none" stroke="#c99a68" stroke-width="3" stroke-linecap="round"/>'
put('sci.planet-earth.soil-and-crops.L3', 'spot.6', b + title('A river running brown after rain') + T(400, 590, 'the brown is soil carried by the water', 's'))

# ===== inside-plants.L5 spot.4: street tree, iron guard cutting into the trunk =====
b = bgrect(SKY) + ground(480, '#c9c4b2')
b += D('M345,480 C350,440 352,400 356,380 L356,360 C345,330 320,300 318,250 L482,250 C480,300 455,330 444,360 L444,380 C448,400 450,440 455,480Z', '#8a5a30')
b += D('M240,260 C220,120 330,60 400,70 C480,60 580,120 560,260 C520,290 280,290 240,260Z', '#5fae4a')
b += R(338, 366, 124, 18, '#555b6a', 4, 4) + R(336, 360, 8, 30, '#555b6a', 2, 3) + R(456, 360, 8, 30, '#555b6a', 2, 3)
b += T(600, 345, 'iron guard', 's', 'start') + L(594, 340, 466, 375, INK, 3) + T(600, 300, 'swollen trunk', 's', 'start') + L(594, 296, 490, 300, INK, 3)
put('sci.plants.inside-plants.L5', 'spot.4', b + title('A guard cutting into a tree'))

# ===== plant-senses.L4 setup.ch1.2: three tries, how many times bigger =====
b = table(50, 110, 175, 80, 3, 3, ['Start', 'After', 'Times bigger'], ['Try 1', 'Try 2', 'Try 3'])
put('sci.plants.plant-senses.L4', 'setup.ch1.2', b + title('Three tries, how many times bigger') + T(400, 490, 'divide the size after by the size at the start', 's'))

# ===== plant-life-cycle.L5 spot.3: sprouting onion with a flower stalk =====
b = bgrect('#f3ead0') + R(0, 500, 800, 100, '#d8c9a0', 0, 0)
b += D('M400,500 C300,500 290,380 360,330 C380,315 390,300 392,280 L408,280 C410,300 420,315 440,330 C510,380 500,500 400,500Z', '#e3b98a')
b += D('M400,495 C350,470 350,400 380,340', 'none', 3, 'opacity=".5"') + D('M400,495 C450,470 450,400 420,340', 'none', 3, 'opacity=".5"')
for x in (370, 390, 410, 430): b += D(f'M{x},500 q-8,22 {-4 if x < 400 else 4},40', 'none', 3)
b += R(396, 150, 8, 135, '#7fbf5f', 3, 3)
for k in range(14):
    a = k / 14 * 6.283; b += L(400, 135, 400 + 44 * math.cos(a), 135 + 44 * math.sin(a), '#7fbf5f', 3)
    b += C(400 + 48 * math.cos(a), 135 + 48 * math.sin(a), 8, W, 3)
b += C(400, 135, 12, '#7fbf5f', 3)
b += D('M385,282 C340,240 330,200 345,170', 'none', 5, 'stroke="#5fae4a"') + D('M415,282 C465,240 470,200 455,180', 'none', 5, 'stroke="#5fae4a"')
b += T(560, 125, 'flower stalk', 's', 'start') + T(560, 155, 'with a ball of flowers', 's', 'start') + T(560, 350, 'the onion', 's', 'start')
put('sci.seeds-and-life-cycles.plant-life-cycle.L5', 'spot.3', b + title('An onion that has sprouted'))

# ===== more-senses.L5 setup.a3.0: phone and remote a few cm apart in a dim room =====
b = bgrect('#3a3f5c') + R(0, 430, 800, 170, '#2b2f48', 0, 0) + R(100, 400, 600, 30, '#7a5a34', 6)
b += R(260, 190, 120, 210, '#30364f', 14, 4) + R(272, 206, 96, 150, '#6b86c9', 4, 3) + C(320, 378, 9, '#30364f', 3) + C(350, 214, 5, '#1f2440', 2)
b += R(480, 330, 190, 46, '#30364f', 10, 4).replace(INK, '#9aa0b8') + C(676, 353, 0, 'none', 0) + R(668, 340, 10, 22, '#cfd3e6', 3, 3)
for k, col in enumerate(('#e8593b', '#f6c744', '#5fae4a', '#4aa3df')): b += C(505 + k * 30, 353, 8, col, 3)
b += L(388, 340, 474, 340, '#fff6e0', 4, '10 8') + T(430, 322, 'a few cm', 's')
b += T(320, 160, 'phone', 's') + T(575, 300, 'remote', 's')
put('sci.senses.more-senses.L5', 'setup.a3.0', b.replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#3a3f5c"') + T(400, 40, 'Phone and remote, a few cm apart', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#3a3f5c"'))

# ===== exploring-space.L5 spot.0: roofs with dishes leaning the same way =====
b = bgrect(SKY)
def dish(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + L(0, 0, 0, -10, INK, 5) + f'<g transform="rotate(35 0 -10)">' + D('M-30,-14 C-14,16 14,16 30,-14Z', '#e4eaf0', 4) + L(0, -4, 0, -42, INK, 4) + C(0, -44, 5, INK, 2) + '</g></g>')
for i, (x0, w, h, col) in enumerate(((20, 220, 150, '#e8a07a'), (260, 260, 200, '#f0c27b'), (540, 240, 170, '#d98c7a'))):
    b += R(x0, 560 - h, w, h, col, 0, 4) + R(x0 - 8, 560 - h - 14, w + 16, 16, '#9a9482', 0, 4)
    for k, wx in enumerate(range(x0 + 30, x0 + w - 40, 70)):
        for wy in range(560 - h + 30, 520, 60): b += R(wx, wy, 36, 36, '#8fb8d8', 2, 3)
    b += dish(x0 + w * .3, 560 - h - 14, 1.5) + dish(x0 + w * .75, 560 - h - 14, 1.2)
put('sci.sky.exploring-space.L5', 'spot.0', b + title('Roof dishes all lean the same way') + T(400, 590, 'they point to the same part of the sky', 's'))

# ===== other-worlds.L4 setup.g1.2: score sheet with tally marks and cards with no home =====
b = R(60, 120, 330, 380, '#fffdf4', 6, 5)
b += T(225, 165, 'Score sheet', 't')
for i, name in enumerate(('Team A', 'Team B')):
    y = 230 + i * 120; b += T(100, y - 42, name, 's', 'start') + L(100, y + 14, 350, y + 14, INK, 3)
    for k in range(3 + i):
        x = 110 + k * 50
        for j in range(4): b += L(x + j * 9, y - 28, x + j * 9, y + 4, INK, 4)
        b += L(x - 6, y - 4, x + 34, y - 20, INK, 4)
b += T(225, 475, 'one tally mark for each point', 's')
import random
rn = random.Random(4)
for i in range(7):
    x, y = 480 + rn.randint(-20, 130) , 190 + i * 45 + rn.randint(-6, 6); b += f'<g transform="rotate({rn.randint(-20, 20)} {x} {y})">' + R(x, y, 110, 70, W, 6, 4) + L(x + 14, y + 22, x + 96, y + 22, '#c9c4b2', 4) + L(x + 14, y + 42, x + 70, y + 42, '#c9c4b2', 4) + '</g>'
b += T(570, 160, 'cards with no home', 's')
put('sci.sky.other-worlds.L4', 'setup.g1.2', b + title('Score sheet and left-over cards'))

# ===== the-sun.L4 spot.2: compass on a steel table =====
b = bgrect('#e9edf0') + R(0, 330, 800, 270, STEEL, 0, 0) + L(0, 330, 800, 330, INK, 4)
cx, cy = 400, 330
b += E(cx, cy + 40, 170, 60, '#9aa6b2', 4) + E(cx, cy + 20, 170, 60, '#b9c2cc', 4)
b += f'<g transform="translate({cx} {cy + 20}) scale(1 .35)">' + C(0, 0, 130, '#fffdf4', 6) + C(0, 0, 112, W, 3)
for k in range(24): a = k * math.pi / 12; b += L(112 * math.cos(a), 112 * math.sin(a), (96 if k % 6 == 0 else 104) * math.cos(a), (96 if k % 6 == 0 else 104) * math.sin(a), INK, 3)
b += P([(0, -100), (14, 0), (-14, 0)], RED, 4) + P([(0, 100), (14, 0), (-14, 0)], '#e4eaf0', 4) + C(0, 0, 8, INK, 2) + '</g>'
b += T(cx, cy - 55, 'N', 't') + T(cx, cy + 130, 'S', 's') + T(cx - 230, cy + 36, 'W', 's') + T(cx + 230, cy + 36, 'E', 's')
b += arr(cx, 250, cx, 160, RED, 6) + T(cx + 50, 190, 'needle points north', 's', 'start')
put('sci.sky.the-sun.L4', 'spot.2', b + title('A compass on a steel table'))

# ===== doppler-and-shock.L4 setup.p1.2: three notebook pages with times at the top =====
b = ''
for i in range(3):
    x = 40 + i * 250
    b += R(x, 110, 220, 330, '#fffdf4', 6, 4)
    for y in range(190, 430, 32): b += L(x + 16, y, x + 204, y, '#b8d4ea', 3)
    b += L(x + 34, 110, x + 34, 440, '#e8a0a0', 3) + T(x + 110, 160, 'Time: ____', 's')
    for y in (130, 200, 270, 340, 410): b += C(x + 14, y, 0, 'none', 0)
put('sci.sound.doppler-and-shock.L4', 'setup.p1.2', b + title('Three pages, a time at the top of each') + T(400, 490, 'one page for each try', 's'))

# ===== sound-moves.L2 setup.ch1.2: three shoeboxes lined with cloth, sponge, newspaper =====
b = bgrect('#f3ead0') + R(40, 440, 720, 30, WOOD, 6)
for i, (name, col) in enumerate((('cloth', '#e8a0c8'), ('sponge', '#f6e04a'), ('newspaper', '#e6e2d6'))):
    x = 50 + i * 245
    b += P([(x, 250), (x + 220, 250), (x + 220, 440), (x, 440)], '#b98a52') + R(x + 14, 262, 192, 166, col, 4, 3)
    if name == 'sponge':
        for px, py in ((40, 300), (110, 340), (160, 290), (70, 390), (150, 400), (30, 360)): b += E(x + px + 14, py, 8, 6, '#d9c23a', 3)
    if name == 'newspaper':
        for y in range(285, 420, 16): b += L(x + 30, y, x + 190, y, '#8a8a8a', 3)
        b += R(x + 30, 275, 70, 24, '#8a8a8a', 0, 0)
    if name == 'cloth':
        for y in range(290, 420, 22): b += D(f'M{x + 24},{y} q20,-12 40,0 t40,0 t40,0 t30,0', 'none', 3, 'stroke="#c0689c"')
    b += T(x + 110, 225, name, 't')
put('sci.sound.sound-moves.L2', 'setup.ch1.2', b + title('Three shoeboxes, three linings'))

# ===== dimensions.L2 spot.2: carrom board from above =====
b = bgrect('#e6d8b6') + R(110, 70, 580, 510, '#a77d44', 10, 5) + R(150, 110, 500, 430, '#f1d9a0', 4, 4)
for x, y in ((150, 90), (650, 90), (150, 530), (650, 530)): b += C(x + (14 if x < 400 else -14), y + (14 if y < 300 else -14), 24, '#2b2f3a', 3)
b += C(400, 310, 80, 'none', 3) + C(400, 310, 14, RED, 3)
for k in range(8):
    a = k * math.pi / 4 + .2; b += C(400 + 46 * math.cos(a), 310 + 46 * math.sin(a), 15, '#fffdf4' if k % 2 == 0 else '#2b2f3a', 3)
for x, y in ((200, 490), (600, 490)): b += R(x - 60, y - 10, 120, 20, 'none', 6, 3)
b += C(400, 490, 20, YEL, 4) + C(400, 490, 12, 'none', 2)
put('sci.space-time.dimensions.L2', 'spot.2', b + T(400, 36, 'A carrom board from above', 't'))

# ===== space.L4 setup.a3.1: tape laid round the ball, meeting its own start =====
b = bgrect('#f3ead0') + R(40, 470, 720, 30, WOOD, 6)
b += C(400, 300, 150, '#e8593b', 5) + f'<path d="M262,300 C262,350 538,350 538,300" fill="none" stroke="{INK}" stroke-width="3" opacity=".25"/>'
b += E(400, 300, 154, 40, 'none', 12).replace(INK, '#f6e3a8') + E(400, 300, 154, 40, 'none', 4)
b += L(270, 305, 240, 340, INK, 4) + R(236, 336, 46, 16, '#f6e3a8', 4, 3).replace('fill="#f6e3a8"', 'fill="#f6e3a8" transform="rotate(-40 259 344)"')
b += arr(560, 250, 510, 285, INK, 5) + T(600, 235, 'the tape meets', 's', 'start') + T(600, 262, 'its own start', 's', 'start')
put('sci.space-time.space.L4', 'setup.a3.1', b + title('Tape laid straight round the ball'))

# ===== crystals.L3 spot.1: a small leaf cup of clear kalkandu crystals =====
b = bgrect('#f3ead0') + R(0, 430, 800, 170, '#a77d44', 0, 0) + L(0, 430, 800, 430, INK, 4)
b += D('M250,300 C270,420 530,420 550,300 C520,330 280,330 250,300Z', '#6fae4a') + D('M250,300 C270,350 290,380 330,400', 'none', 3, 'opacity=".5"') + D('M550,300 C530,350 510,380 470,400', 'none', 3, 'opacity=".5"')
for x, y, w, h, r in ((330, 300, 46, 36, -15), (400, 280, 54, 44, 10), (470, 304, 44, 34, 25), (365, 262, 40, 36, 30), (440, 250, 46, 38, -20), (300, 270, 34, 30, 15), (500, 272, 36, 30, -10)):
    b += f'<g transform="rotate({r} {x} {y})">' + P([(x - w / 2, y), (x - w / 4, y - h / 2), (x + w / 4, y - h / 2), (x + w / 2, y), (x + w / 4, y + h / 2), (x - w / 4, y + h / 2)], 'rgba(255,255,255,.75)', 3) + L(x - w / 4, y - h / 2, x, y, '#b8d4ea', 2) + '</g>'
b += T(400, 495, 'leaf cup of kalkandu', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#4a3012"')
put('sci.states.crystals.L3', 'spot.1', b + title('Kalkandu crystals in a leaf cup'))

# ===== evaporation-and-condensation.L3 spot.6: round white vadams drying on cloth =====
b = bgrect(SKY) + '<circle cx="680" cy="110" r="46" fill="#ffd84a" stroke="#1f2440" stroke-width="4"/>' + P([(60, 330), (740, 330), (790, 560), (10, 560)], '#e8a0c8', 4)
for r in range(4):
    n = 7 - 0; y = 370 + r * 48
    for k in range(n):
        x = 70 + r * -10 + k * (680 + r * 20) / (n - .5) / 1.1 + 20
        b += E(x, y, 34 - r * 0, 14, '#fffdf4', 3)
put('sci.states.evaporation-and-condensation.L3', 'spot.6', b + title('Vadams drying in the sun') + T(400, 590, 'round vadams in rows on a cloth, on a terrace', 's'))

# ===== expanding-when-hot.L4 spot.4: wooden door pressed tight in its frame, rainy window =====
b = bgrect(WALL) + R(0, 540, 800, 60, '#b9a57a', 0, 0)
b += R(80, 60, 300, 480, '#8a5a30', 4, 5) + R(110, 90, 240, 450, '#c98a4a', 0, 4) + R(130, 120, 90, 160, '#b87a3c', 3, 3) + R(240, 120, 90, 160, '#b87a3c', 3, 3) + R(130, 310, 90, 190, '#b87a3c', 3, 3) + R(240, 310, 90, 190, '#b87a3c', 3, 3)
b += C(318, 300, 9, STEEL, 3)
b += R(100, 85, 6, 455, 'none', 0, 0)
b += R(470, 120, 260, 300, '#8a5a30', 4, 5) + R(484, 134, 232, 272, '#8fb8d8', 0, 4) + L(600, 134, 600, 406, INK, 4)
for x, y in ((510, 160), (540, 230), (520, 330), (650, 180), (680, 280), (640, 360), (560, 380), (700, 360)): b += D(f'M{x},{y} q-7,16 0,22 q7,-6 0,-22Z', '#e4f2fb', 2.5)
b += f'<path d="M110,300 L110,540" stroke="{RED}" stroke-width="0"/>'
put('sci.states.expanding-when-hot.L4', 'spot.4', b + title('A door stuck tight in the rain') + T(220, 585, 'the wood has swelled in the damp air', 's').replace('y="585"', 'y="575"') + T(600, 460, 'rainy window', 's'))

# ===== expanding-when-hot.L5 spot.0: room thermometer with red thread and round bulb =====
b = bgrect(WALL) + R(300, 40, 200, 40, 'none', 0, 0)
b += R(360, 50, 80, 410, '#fffdf4', 16, 5) + C(400, 495, 52, '#fffdf4', 5) + R(386, 80, 28, 400, '#e4eaf0', 12, 3)
b += C(400, 495, 40, RED, 4) + R(392, 190, 16, 305, RED, 0, 0).replace(f'stroke="{INK}" stroke-width="0"', '')
for k in range(0, 9):
    y = 110 + k * 40; b += L(414, y, 434 if k % 2 == 0 else 426, y, INK, 3)
for k, t in ((0, '40'), (2, '30'), (4, '20'), (6, '10'), (8, '0')): b += T(456, 118 + k * 40, t, 's', 'start')
b += T(400, 570, 'the red thread has a round bulb at the bottom', 's')
put('sci.states.expanding-when-hot.L5', 'spot.0', b.replace('x="392" y="190" width="16" height="305" fill="#e8593b" stroke="#1f2440"', 'x="394" y="200" width="12" height="300" fill="#e8593b" stroke="none"') + title('A room thermometer on the wall'))

# ===== expanding-when-hot.L5 spot.4: glass of water, ice cube floating, about a tenth above =====
b = bgrect('#f3ead0') + R(0, 480, 800, 120, WOOD, 0, 0) + L(0, 480, 800, 480, INK, 4)
b += P([(270, 150), (530, 150), (500, 480), (300, 480)], 'rgba(214,236,250,.45)', 4)
b += P([(280, 220), (520, 220), (500, 480), (300, 480)], '#a9d4ee', 0) + L(278, 220, 522, 220, INK, 3, '10 6') + R(0, 0, 0, 0, 'none', 0, 0)
b += R(345, 209, 110, 110, 'rgba(240,250,255,.85)', 14, 4) + P([(270, 150), (530, 150), (500, 480), (300, 480)], 'none', 5)
b += L(535, 216, 600, 216, INK, 3) + T(610, 222, 'water level', 's', 'start')
b += L(458, 212, 545, 150, INK, 3) + T(550, 145, 'about a tenth above', 's', 'start')
b += T(400, 560, 'most of the ice is below the surface', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#4a3012"')
put('sci.states.expanding-when-hot.L5', 'spot.4', b + title('An ice cube floating in water'))

# ===== liquids-up-close.L5 setup.ch1.0: card ramp on two books, drop at the top =====
b = bgrect('#f3ead0') + R(40, 480, 720, 30, WOOD, 6)
b += R(130, 400, 160, 40, '#4aa3df', 3, 4) + R(130, 440, 160, 40, '#e8593b', 3, 4)
b += P([(120, 400), (180, 400), (660, 480), (600, 480)], '#fffdf4', 4).replace(f'points="120.0,400.0 180.0,400.0 660.0,480.0 600.0,480.0"', 'points="140.0,392.0 190.0,392.0 650.0,478.0 590.0,478.0"')
b += E(205, 372, 11, 14, '#9ad0f0', 3) + T(205, 335, 'a drop of water', 's') + arr(270, 400, 420, 428, RED, 5)
b += T(210, 540, 'two books', 's').replace('x="210"', 'x="210"') + T(540, 440, 'card ramp', 's')
put('sci.states.liquids-up-close.L5', 'setup.ch1.0', b + title('A card ramp tilted on two books'))

# ===== natural-events.L4 setup.a3.1: tray with water 5 mm deep and a ruler standing in it =====
b = bgrect('#f3ead0') + R(40, 480, 720, 30, WOOD, 6)
b += P([(120, 340), (680, 340), (650, 480), (150, 480)], '#e4eaf0', 5) + P([(134, 392), (666, 392), (650, 480), (150, 480)], '#a9d4ee', 3)
b += R(430, 110, 56, 372, '#f6e04a', 3, 4)
for k in range(0, 21):
    y = 480 - k * 17.5; b += L(430, y, 430 + (28 if k % 5 == 0 else 14), y, INK, 2.5)
for k, t in ((0, '0'), (5, '5'), (10, '10'), (15, '15'), (20, '20')): b += T(470, 480 - k * 17.5 + 6 - 0, t, 's').replace('class="s"', 'class="s" style="font-size:15px;stroke-width:3px"') if k else ''
b += L(180, 392, 420, 392, INK, 3, '8 6') + T(200, 375, 'water 5 mm deep', 's', 'start') + T(480, 100, 'ruler, in mm', 's', 'start').replace('x="480"', 'x="458"')
put('sci.weather.natural-events.L4', 'setup.a3.1', b + title('A tray of water, a ruler standing in it'))

# ===== natural-events.L4 setup.ch1.0: bare tilted plate, bowl at the foot, measuring jug =====
b = bgrect('#f3ead0') + R(40, 480, 720, 30, WOOD, 6)
b += P([(90, 330), (130, 306), (480, 440), (440, 462)], '#f7f7f7', 5) + R(100, 400, 60, 80, '#8a5a30', 3, 4)
b += P([(380, 440), (520, 440), (500, 478), (400, 478)], '#c9d3dc', 4) + E(450, 440, 70, 10, '#e4eaf0', 3)
b += P([(590, 330), (700, 330), (690, 478), (600, 478)], 'rgba(220,240,250,.7)', 4) + L(590, 330, 570, 322, INK, 4)
for k in range(5): b += L(692 if k % 2 == 0 else 680, 360 + k * 28, 700 if k % 2 == 0 else 700, 360 + k * 28, INK, 3)
b += T(290, 300, 'bare tilted plate', 's') + T(450, 515, 'bowl', 's').replace('y="515"', 'y="505"') + T(645, 305, 'measuring jug', 's').replace('x="645"', 'x="640"')
b += arr(300, 335, 400, 405, RED, 5)
put('sci.weather.natural-events.L4', 'setup.ch1.0', b + title('Tilted plate, bowl and jug') + T(400, 570, 'rain on the plate runs down into the bowl', 's').replace('y="570"', 'y="560"'))

# ===== rainwater-harvesting.L3 setup.ch2.2: two tumblers, nearly full and nearly empty =====
b = bgrect('#f3ead0') + R(40, 450, 720, 30, WOOD, 6)
for x, lvl, name in ((220, 150, 'nearly full'), (580, 340, 'nearly empty')):
    b += P([(x - 90, 220), (x + 90, 220), (x + 70, 450), (x - 70, 450)], 'rgba(255,255,255,.35)', 4)
    ty = lvl + 80; wl = (x - 90) + (x + 90 - 70 - (x - 90)) * (ty - 220) / 230; wr = (x + 90) - (x + 90 - 70 - (x - 90) + 0) * 0
    f = (ty - 220) / 230
    b += P([(x - 90 + 20 * f, ty), (x + 90 - 20 * f, ty), (x + 70, 450), (x - 70, 450)], '#a9d4ee', 0) + P([(x - 90, 220), (x + 90, 220), (x + 70, 450), (x - 70, 450)], 'none', 5)
    b += L(x - 90 + 20 * f, ty, x + 90 - 20 * f, ty, INK, 3) + T(x, 530, name, 't')
put('sci.water.rainwater-harvesting.L3', 'setup.ch2.2', b + title('Two tumblers'))

# ===== plasma.L4 setup.a1.1: ten beads in a ring around the clay ball, each marked minus =====
b = bgrect('#f3ead0') + R(40, 500, 720, 30, WOOD, 6) + R(0, 0, 0, 0, 'none', 0, 0)
cx, cy = 400, 290
b += C(cx, cy, 70, '#c9785a', 5)
for k in range(10):
    a = k * 2 * math.pi / 10 - math.pi / 2; x, y = cx + 150 * math.cos(a), cy + 150 * math.sin(a)
    b += C(x, y, 28, '#4aa3df', 4) + L(x - 11, y, x + 11, y, INK, 6)
b += T(cx, cy + 8, 'clay', 't') + T(400, 520 + 0, '', 's') + T(400, 575, 'ten beads in a ring, each one marked minus', 's').replace('y="575"', 'y="570"')
put('sci.states.plasma.L4', 'setup.a1.1', b + title('Beads in a ring round the clay ball'))

# ===== solids-liquids-gases.L4 setup.a1.2: jar with the marble now sitting at the top of the rice =====
b = bgrect('#f3ead0') + R(40, 500, 720, 30, WOOD, 6)
b += D('M300,130 L300,160 C300,170 290,175 290,190 L290,500 L510,500 L510,190 C510,175 500,170 500,160 L500,130Z', 'rgba(255,255,255,.4)', 5)
b += D('M290,260 L510,260 L510,500 L290,500Z', '#f2e4b8', 0)
import random
rn = random.Random(9)
for _ in range(120):
    x, y = rn.randint(298, 502), rn.randint(270, 490); b += E(x, y, 6, 2.5, '#fffdf4', 1.5, rn.randint(0, 180))
b += D('M300,130 L300,160 C300,170 290,175 290,190 L290,500 L510,500 L510,190 C510,175 500,170 500,160 L500,130Z', 'none', 5)
b += R(296, 110, 208, 26, '#c9d3dc', 6, 4) + C(400, 238, 22, '#4aa3df', 4) + E(392, 230, 6, 4, W, 0)
b += L(520, 260, 560, 260, INK, 3) + T(570, 266, 'top of the rice', 's', 'start') + T(570, 236, 'marble', 's', 'start').replace('x="570"', 'x="570"')
put('sci.states.solids-liquids-gases.L4', 'setup.a1.2', b + title('The marble now sits on top of the rice'))

# ===== inside-the-atom.L4 spot.4: yellow sign with three black blades on a closed hospital door =====
b = bgrect(WALL) + R(0, 540, 800, 60, '#b9a57a', 0, 0)
b += R(180, 62, 440, 478, '#bcd7c7', 4, 5) + R(210, 88, 380, 452, '#dbe9df', 0, 4) + L(400, 88, 400, 540, INK, 4)
b += C(385, 340, 9, STEEL, 3) + C(415, 340, 9, STEEL, 3)
cx, cy, r = 400, 200, 70
b += P([(cx, cy - 100), (cx + 87, cy + 50), (cx - 87, cy + 50)], '#f6c744', 6)
b += C(cx, cy + 10, 8, INK, 0)
for k in range(3):
    a0 = math.radians(-90 + k * 120 - 30); a1 = math.radians(-90 + k * 120 + 30)
    ps = [(cx + 8 * math.cos(a0), cy + 10 + 8 * math.sin(a0)), (cx + 8 * math.cos(a1), cy + 10 + 8 * math.sin(a1))]
    b += f'<path d="M{cx},{cy + 10} L{cx + 40 * math.cos(a0):.1f},{cy + 10 + 40 * math.sin(a0):.1f} A40,40 0 0 1 {cx + 40 * math.cos(a1):.1f},{cy + 10 + 40 * math.sin(a1):.1f}Z" fill="{INK}"/>'
b += C(cx, cy + 10, 6, '#f6c744', 0)
b += R(300, 450, 200, 50, '#fffdf4', 4, 3) + T(400, 482, 'DOOR CLOSED', 's').replace('DOOR CLOSED', 'Closed')
put('sci.the-very-small.inside-the-atom.L4', 'spot.4', b + title('A sign on a closed hospital door'))

# ===== compost-and-disposal.L3 spot.3: big raindrops on dry red earth making small dark spots =====
b = bgrect('#c4623e')
import random
rn = random.Random(11)
for _ in range(34):
    x, y = rn.randint(40, 760), rn.randint(70, 560); r = rn.randint(9, 17)
    b += E(x, y, r, r * .85, '#7a3320', 0) + E(x, y, r + 6, (r + 6) * .85, 'none', 2).replace(f'stroke="{INK}"', 'stroke="#9a4a2e"')
for _ in range(40):
    x, y = rn.randint(20, 780), rn.randint(60, 580); b += E(x, y, 2, 2, '#a84f2f', 0)
for x, y in ((140, 160), (450, 230), (660, 400), (300, 480)):
    b += f'<path d="M{x},{y - 44} q-14,26 0,36 q14,-10 0,-36Z" fill="#bfe3f5" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
put('sci.waste.compost-and-disposal.L3', 'spot.3', b + title('First raindrops on dry red earth').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#6b2e18"') + T(400, 588, 'each drop leaves a small dark spot', 's'))

# ===== saving-water.L3 spot.4: balcony row of pots with brown coconut husk on the soil =====
b = bgrect(WALL) + R(0, 440, 800, 20, '#9a9482', 0, 4) + R(0, 460, 800, 140, '#cfc7ae', 0, 0)
b += R(40, 380, 720, 14, '#8c93a6', 3, 4)
for x in (110, 260, 410, 560, 700):
    b += P([(x - 55, 330), (x + 55, 330), (x + 40, 380), (x - 40, 380)], '#c9785a', 4) + R(x - 62, 318, 124, 16, '#b3644a', 4, 4)
    b += E(x, 318, 56, 10, '#6b4a2e', 3)
    for k in range(8): b += D(f'M{x - 44 + k * 12},{318 + (k % 2) * 3} q5,-14 10,-2', 'none', 3, 'stroke="#8a5a30"')
    b += E(x, 316, 40, 8, '#8a5a30', 3)
    for k in range(7): b += L(x - 34 + k * 11, 318, x - 28 + k * 11, 311, '#5a3a1a', 3)
b += T(400, 520, 'brown coconut husk covers the soil in every pot', 's')
put('sci.water.saving-water.L3', 'spot.4', b + title('Pots mulched with coconut husk'))

# ===== water-cycle.L3 spot.6: clothes on a terrace line under a bright sky =====
b = bgrect(SKY) + '<circle cx="660" cy="100" r="46" fill="#ffd84a" stroke="#1f2440" stroke-width="4"/>' + R(0, 500, 800, 100, '#d8d0b8', 0, 0) + L(0, 500, 800, 500, INK, 4)
b += R(40, 150, 14, 350, '#8c93a6', 2, 4) + R(746, 150, 14, 350, '#8c93a6', 2, 4) + D('M47,160 C250,215 550,215 753,160', 'none', 4)
def cloth(x, y, w, h, col, kind):
    if kind == 'shirt': return P([(x, y), (x + w, y), (x + w + 26, y + 36), (x + w - 8, y + 44), (x + w - 8, y + h), (x + 8, y + h), (x + 8, y + 44), (x - 26, y + 36)], col, 4)
    return P([(x, y), (x + w, y), (x + w + 4, y + h), (x - 4, y + h)], col, 4)
for x, col, kind, h in ((100, '#e8593b', 'shirt', 100), (210, '#4aa3df', 'cloth', 140), (320, '#f6c744', 'shirt', 100), (420, '#5fae4a', 'cloth', 130), (530, '#e8a0c8', 'shirt', 100), (640, '#8a4fb3', 'cloth', 120)):
    y = 160 + 55 * (1 - ((x - 400) / 360) ** 2) * .55 + 6
    b += cloth(x, y, 70, h, col, kind) + L(x + 14, y - 4, x + 14, y + 6, INK, 5) + L(x + 56, y - 4, x + 56, y + 6, INK, 5)
put('sci.water.water-cycle.L3', 'spot.6', b + title('Clothes drying on the terrace') + T(400, 560, 'a bright, sunny sky', 's'))

# ===== air-around-us.L5 spot.1: pressure cooker on a stove with whistle and steam =====
b = bgrect(WALL) + R(0, 440, 800, 160, '#8c93a6', 0, 4) + R(260, 410, 280, 30, '#2b2f3a', 4, 4)
for x in (310, 400, 490): b += C(x, 425, 7, '#e8593b', 2)
b += R(250, 390, 300, 24, '#6b7388', 4, 3)
b += R(260, 240, 280, 150, STEEL, 12) + P([(255, 240), (545, 240), (525, 212), (275, 212)], '#9aa6b2', 4) + R(262, 300, 276, 4, '#9aa6b2', 0, 0)
b += R(180, 295, 82, 22, '#2b2f3a', 8, 4) + R(538, 295, 82, 22, '#2b2f3a', 8, 4)
b += R(390, 190, 20, 24, '#6b7388', 3, 3) + R(384, 158, 32, 34, '#2b2f3a', 6, 4) + R(396, 176, 8, 0, 'none', 0, 0)
for x0 in (350, 400, 450):
    b += f'<path d="M{x0},150 C{x0 - 30},120 {x0 + 30},100 {x0},60" fill="none" stroke="#cfd8e0" stroke-width="12" stroke-linecap="round"/>'
put('sci.air.air-around-us.L5', 'spot.1', b + title('Cooker whistling on the stove') + T(560, 160, 'whistle', 's', 'start') + L(552, 164, 420, 175, INK, 3) + T(560, 100, 'steam', 's', 'start'))

# ===== air-around-us.L5 setup.a2.1: drops on the outside of the tumbler, with a clock =====
b = bgrect('#f3ead0') + R(40, 470, 720, 30, WOOD, 6)
b += P([(170, 200), (330, 200), (310, 470), (190, 470)], 'rgba(214,236,250,.4)', 5) + P([(178, 300), (322, 300), (310, 470), (190, 470)], '#bfe3f5', 0) + P([(170, 200), (330, 200), (310, 470), (190, 470)], 'none', 5)
for x, y in ((190, 250), (230, 330), (275, 270), (210, 400), (290, 380), (250, 440), (305, 320)): b += f'<path d="M{x},{y - 12} q-8,12 0,17 q8,-5 0,-17Z" fill="#e4f2fb" stroke="{INK}" stroke-width="2.5"/>'
b += T(250, 170, 'tiny drops outside', 's') + T(250, 540, 'water inside', 's')
b += C(560, 300, 100, W, 6) + C(560, 300, 86, 'none', 2)
for k in range(12):
    a = k * math.pi / 6; b += L(560 + 84 * math.cos(a), 300 + 84 * math.sin(a), 560 + (70 if k % 3 == 0 else 76) * math.cos(a), 300 + (70 if k % 3 == 0 else 76) * math.sin(a), INK, 4 if k % 3 == 0 else 2.5)
b += L(560, 300, 560, 240, INK, 6) + L(560, 300, 600, 320, INK, 5) + C(560, 300, 7, INK, 0) + T(560, 440, 'clock beside it', 's')
put('sci.air.air-around-us.L5', 'setup.a2.1', b + title('Drops on the tumbler, a clock beside it'))

# ===== cells.L3 spot.0: onion cut open, a fine see-through skin lifting from a layer =====
b = bgrect('#f3ead0') + R(40, 470, 720, 30, WOOD, 6)
b += E(400, 330, 170, 140, '#f1dcc0', 5)
for k, (rx, ry) in enumerate(((140, 112), (110, 88), (80, 62), (50, 38))): b += E(400, 330, rx, ry, 'none', 3).replace(f'stroke="{INK}"', 'stroke="#c99a68"')
b += E(400, 330, 22, 16, '#e8d2a8', 3).replace(f'stroke="{INK}"', 'stroke="#c99a68"')
b += D('M470,235 C520,200 590,200 640,220 C660,250 640,300 600,330 C570,320 530,290 490,250Z', 'rgba(225,240,250,.75)', 3) + D('M500,240 C540,225 590,225 620,240', 'none', 2, 'opacity=".5"')
b += T(610, 190, 'thin skin lifting', 's') + T(400, 520, 'half an onion, cut open', 's').replace('y="520"', 'y="540"')
put('sci.what-is-life.cells.L3', 'spot.0', b + title('An onion cut open'))

# ===== photosynthesis.L4 spot.2: paddle wheel in a shrimp pond throwing up white spray at dusk =====
b = bgrect('#e9a06a') + R(0, 0, 800, 220, '#5a5f9a', 0, 0).replace(f'stroke="{INK}" stroke-width="0"', '')
b = bgrect('#5a5f9a') + R(0, 150, 800, 120, '#f0a56a', 0, 0) + R(0, 265, 800, 335, '#2f6f8a', 0, 0) + L(0, 265, 800, 265, INK, 4)
b += C(140, 215, 40, '#ffd1a0', 0)
cx, cy = 400, 262
b += R(150, 276, 500, 16, '#6b7388', 4, 4) + R(385, 250, 30, 30, '#6b7388', 3, 4)
for k in range(8):
    a = k * math.pi / 4 + .2; u, v = math.cos(a), math.sin(a)
    b += P([(cx + 30 * u - 12 * v, cy + 30 * v + 12 * u), (cx + 84 * u - 12 * v, cy + 84 * v + 12 * u), (cx + 84 * u + 12 * v, cy + 84 * v - 12 * u), (cx + 30 * u + 12 * v, cy + 30 * v - 12 * u)], '#e8a85a', 3)
b += C(cx, cy, 16, '#6b7388', 4)
import random
rn = random.Random(2)
for _ in range(40):
    side = rn.choice((-1, 1)); x = cx + side * rn.uniform(30, 200); y = rn.uniform(120, 250) - abs(x - cx) * .2
    b += C(round(x), round(y), rn.randint(4, 9), W, 2)
for _ in range(26):
    x, y = rn.randint(160, 640), rn.randint(400, 560); b += L(x, y, x + 34, y, '#7fb8cc', 3)
put('sci.plants.photosynthesis.L4', 'spot.2', b + T(400, 40, 'A paddle wheel in a pond at dusk', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#5a5f9a"') + T(400, 585, 'the spray mixes air into the water', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2f6f8a"'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

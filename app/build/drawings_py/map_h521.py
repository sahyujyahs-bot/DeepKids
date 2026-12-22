"""Code-drawn single objects, set-ups and diagrams (batch h521): 'Spot it around you' and step pictures, Science.
python3 app/build/drawings_py/map_h521.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py. All scenes are made-up illustrations of everyday things; no people."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK, el, poly
def circ(x, y, r, f, sw=4): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" style="stroke-width:{sw}"/>'

RED, ORG, YEL, GRN, BLUE, PUR = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
CREAM, W, GREY, STEEL, WOOD, CLAY = '#fff6e0', '#ffffff', '#c9ccd4', '#b8c2cf', '#c98f56', '#c8643c'
SKY, ICE, PAPER = '#bfe3f5', '#d6f1fb', '#fbf3dc'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 44, s, 't')
def R(x, y, w, h, f, rx=0, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'
def P(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def L(ps, w=4, col=None, dash=None):
    st = f'stroke-width:{w}' + (f';stroke:{col}' if col else '') + (f';stroke-dasharray:{dash}' if dash else '')
    return f'<polyline class="o n" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" style="{st}"/>'
def arr(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); n = 15
    h = [(x2, y2), (x2 - n * math.cos(a - .45), y2 - n * math.sin(a - .45)), (x2 - n * math.cos(a + .45), y2 - n * math.sin(a + .45))]
    return L([(x1, y1), (x2 - n * .6 * math.cos(a), y2 - n * .6 * math.sin(a))], w, col) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def sun(x, y, r=34):
    rays = ''.join(f'<line x1="{x + math.cos(a) * (r + 8):.0f}" y1="{y + math.sin(a) * (r + 8):.0f}" x2="{x + math.cos(a) * (r + 24):.0f}" y2="{y + math.sin(a) * (r + 24):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>'
def floor(y, f='#e9dcc0'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/><line x1="0" y1="{y}" x2="800" y2="{y}" stroke="{INK}" stroke-width="4"/>'
def clip(id_, shape, body): return f'<defs><clipPath id="{id_}">{shape}</clipPath></defs><g clip-path="url(#{id_})">{body}</g>'
def tsvg(x, y, body, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'

# ---------- shared objects ----------
def cart(x, y, heap, sign=''):
    """wooden handcart, x,y = centre of the base; heap = svg of goods drawn above the base"""
    b = R(x - 150, y - 30, 300, 60, WOOD, 6) + L([(x - 150, y - 8), (x + 150, y - 8)], 3) + heap
    b += R(x - 150, y - 30, 300, 60, 'none', 6)
    b += L([(x - 150, y), (x - 215, y - 40)], 8, WOOD) + L([(x - 150, y + 14), (x - 215, y - 30)], 8, WOOD)
    for wx in (x - 85, x + 85): b += circ(wx, y + 58, 48, '#8a5a30') + circ(wx, y + 58, 40, '#e9c9a0') + circ(wx, y + 58, 9, INK)
    for wx in (x - 85, x + 85):
        for a in range(0, 180, 45): b += f'<line x1="{wx + 40 * math.cos(math.radians(a)):.0f}" y1="{y + 58 - 40 * math.sin(math.radians(a)):.0f}" x2="{wx - 40 * math.cos(math.radians(a)):.0f}" y2="{y + 58 + 40 * math.sin(math.radians(a)):.0f}" stroke="{INK}" stroke-width="3"/>'
    return b
def mango(x, y, rot=-20, f='#f2b630', g='#7bb542'):
    return (el(x, y, 25, 21, f, rot) + el(x - 6, y - 5, 11, 8, g, rot, 'opacity=".55"')
            + f'<path class="o n" d="M{x + 14 * math.cos(math.radians(rot - 90)) :.0f},{y - 17:.0f} q3,-9 10,-10" style="stroke-width:3"/>')
def coconut(x, y, green=True):
    f = '#7bb542' if green else '#7a4a24'
    return (circ(x, y, 27, f) + (f'<path class="o n" d="M{x - 14},{y - 14} q14,-12 28,0" style="stroke-width:2.5"/><path class="o n" d="M{x - 6},{y - 27} q6,8 12,0" style="stroke-width:2.5"/>' if green
            else f'<circle cx="{x - 8}" cy="{y - 6}" r="3.5" fill="{INK}"/><circle cx="{x + 8}" cy="{y - 6}" r="3.5" fill="{INK}"/><circle cx="{x}" cy="{y + 6}" r="3.5" fill="{INK}"/>'))
def steel_vessel(x, y, w, h, lid=False):
    return (R(x - w / 2, y - h, w, h, STEEL, 10) + f'<rect x="{x - w / 2 + 14}" y="{y - h + 22}" width="10" height="{h - 44}" rx="5" fill="#fff" opacity=".6"/>'
            + L([(x - w / 2, y - h + 14), (x + w / 2, y - h + 14)], 3))
def bubbles(x, y, n, spread, seed=1, rmax=9):
    r = random.Random(seed); s = ''
    for _ in range(n): s += f'<circle cx="{x + (r.random() - .5) * 2 * spread:.0f}" cy="{y + (r.random() - .5) * 18:.0f}" r="{r.uniform(3, rmax):.0f}" fill="#fffdf2" stroke="{INK}" stroke-width="2.5"/>'
    return s

# =============== sci.energy.heat-moves.L5 a2.0 : ice tray in a freezer ===============
U = 'sci.energy.heat-moves.L5'
b = R(70, 110, 660, 400, '#e4f4fb', 16) + R(100, 140, 600, 340, '#f6fcff', 8)
for y in (300, 420): b += L([(100, y), (700, y)], 3, '#9fc3d3')
b += T(150, 178, 'Freezer', 's', 'start')
# tray: 3 x 6 wells
b += R(160, 215, 480, 240, '#d7dce6', 14)
cols = [RED, BLUE, BLUE, RED, BLUE, RED, RED, BLUE, RED, BLUE, RED, BLUE, BLUE, RED, RED, BLUE, BLUE, RED]
i = 0
for r in range(3):
    for c in range(6):
        x, y = 182 + c * 76, 232 + r * 72
        b += R(x, y, 62, 58, '#b9bfce', 8) + R(x + 6, y + 6, 50, 46, cols[i], 6, 'fill-opacity=".85"') + f'<path d="M{x + 12},{y + 14} h12" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'; i += 1
put(U, 'setup.a2.0', b + title('Coloured ice in the freezer') + T(400, 560, 'red cubes and blue cubes in one tray', 's'))

# =============== sci.energy.using-the-sun.L3 p1.3 : box A with flap, box B without ===============
U = 'sci.energy.using-the-sun.L3'
def sunbox(cx, flap):
    s = ''
    if flap: s += P(f'M{cx - 100},{250} L{cx + 100},{250} L{cx + 130},{140} L{cx - 70},{140}Z', '#e6ebf2') + L([(cx - 60, 235), (cx - 30, 160)], 5, W) + L([(cx - 20, 240), (cx + 10, 165)], 5, W)
    s += P(f'M{cx - 120},{300} L{cx - 90},{250} L{cx + 110},{250} L{cx + 140},{300}Z', '#2d2d3a')  # inside, dark lining
    s += R(cx - 130, 300, 280, 130, '#d2a46a', 6) + L([(cx - 130, 330), (cx + 150, 330)], 3) + f'<path d="M{cx - 120},{300} L{cx - 90},{250} L{cx + 110},{250} L{cx + 140},{300}Z" fill="#dfeff6" fill-opacity=".35" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return s
b = floor(450) + sun(110, 130, 30) + sunbox(230, True) + sunbox(590, False)
b += T(230, 480 + 30, 'Box A', 't') + T(230, 540, 'foil flap up', 's') + T(590, 480 + 30, 'Box B', 't') + T(590, 540, 'foil flap taken off', 's')
put(U, 'setup.p1.3', b + title('Day 4: only the flap is different'))

# =============== sci.evolution.closest-cousins.L5 a2.2 : hundred square ===============
U = 'sci.evolution.closest-cousins.L5'
x0, y0, s = 200, 80, 40
b = R(x0 - 8, y0 - 8, 416, 416, W, 4)
for k in range(11): b += f'<line x1="{x0 + k * s}" y1="{y0}" x2="{x0 + k * s}" y2="{y0 + 400}" stroke="#7a8fb8" stroke-width="2"/><line x1="{x0}" y1="{y0 + k * s}" x2="{x0 + 400}" y2="{y0 + k * s}" stroke="#7a8fb8" stroke-width="2"/>'
for (c, r, f) in ((6, 1, RED), (2, 5, BLUE), (7, 6, BLUE), (4, 8, BLUE)): b += f'<rect x="{x0 + c * s}" y="{y0 + r * s}" width="{s}" height="{s}" fill="{f}" stroke="{INK}" stroke-width="3"/>'
b += R(x0, y0, 400, 400, 'none', 0)
b += T(400, 520, '100 boxes: 1 red, 3 blue, 96 plain', 's') + T(400, 560, 'plain boxes are the letters that match', 's')
put(U, 'setup.a2.2', b)

# =============== sci.evolution.story-of-life.L3 spot.5 : curd pot ===============
U = 'sci.evolution.story-of-life.L3'
b = floor(430) + P('M240,260 C190,300 190,420 270,470 L430,470 C510,420 510,300 460,260Z', CLAY) + f'<path d="M222,330 C260,350 440,350 478,330" fill="none" stroke="{INK}" stroke-width="3"/>'
b += el(350, 255, 118, 34, '#a8512d') + el(350, 258, 104, 27, '#fffdf4') + f'<path d="M262,262 q40,12 80,0 q40,-12 90,2" fill="none" stroke="#e7e0c4" stroke-width="4" stroke-linecap="round"/>'
b += P('M560,200 L640,420 L612,430 L538,222Z', STEEL) + el(650, 436, 38, 22, STEEL, -18) + el(650, 436, 24, 12, '#9ba6b6', -18)
put(U, 'spot.5', b + title('Thick curd in a clay pot') + T(350, 520, 'clay pot of curd', 's') + T(620, 520, 'spoon', 's'))

# =============== sci.food.caring-for-food.L1 spot.1 : vadam drying ===============
U = 'sci.food.caring-for-food.L1'
b = f'<rect width="800" height="600" fill="{SKY}"/>' + sun(110, 120, 40) + floor(250, '#cfc7b6')
b += R(0, 250, 800, 24, '#a89f8c') + P('M120,470 L690,470 L760,330 L190,330Z', '#fbf7ea')
r = random.Random(3)
for row in range(4):
    y = 352 + row * 34; n = 7
    for k in range(n):
        x0 = 215 + row * -10 + k * 80 - (n - 1) * 0 + row * 0
        t = (y - 330) / 140; xl = 190 - 70 * t; xr = 760 - 70 * t
        x = xl + (k + .6) * (xr - xl) / (n + .2)
        b += el(x, y, 27 - row * -2, 11 + row * 2, '#fffdf5') + f'<path d="M{x - 12},{y + 1} q12,-6 24,0" stroke="#d8d0b8" stroke-width="2" fill="none"/>'
b += T(450, 525, 'Vadam spread to dry on a cloth in the Sun', 's') + T(150, 300, 'terrace', 's') 
put(U, 'spot.1', b + title('Vadam drying in the Sun'))

# =============== sci.food.where-food-comes-from.L3 spot.5 : fruit cart ===============
U = 'sci.food.where-food-comes-from.L3'
heap = ''.join(mango(310 + (k % 6) * 36 + (k // 6) * 18, 388 - (k // 6) * 26, -10 + (k % 4) * 8, ['#f2b630', '#e8933a', '#9bc54a'][k % 3]) for k in range(15))
b = floor(470) + cart(400, 430, heap) + L([(555, 400), (555, 200)], 8, '#7a5a3a') + R(495, 130, 120, 90, CREAM, 8) + sun(555, 175, 18)
b += T(400, 575, 'mangoes, and a sign with a sun', 's')
put(U, 'spot.5', b + title('A fruit cart'))

# =============== sci.food.where-food-comes-from.L3 spot.7 : tall vessel, risen idli batter ===============
b = floor(480) + R(300, 120, 200, 360, STEEL, 12) + R(316, 150, 14, 300, '#fff', 6, 'opacity=".55"') + L([(300, 150), (500, 150)], 3)
b += P('M300,120 C300,60 500,60 500,120Z', '#fffdf2') + f'<path d="M300,118 C310,56 490,56 500,118" fill="#f4f0e0" stroke="{INK}" stroke-width="4"/>'
b += bubbles(400, 112, 9, 85, 4, 8) + L([(520, 100), (580, 100)], 4, INK, '10 8') + T(660, 88, 'top of the batter', 's') + T(660, 116, 'now', 's')
b += L([(520, 340), (580, 340)], 4, INK, '10 8') + T(660, 346, 'where it began', 's') + arr(550, 332, 550, 112)
b += T(400, 560, 'tall steel vessel of idli batter', 's')
put('sci.food.where-food-comes-from.L3', 'spot.7', b + title('The batter has risen'))

# =============== sci.health.how-diseases-spread.L2 spot.5 : bowl of risen idli batter ===============
b = floor(430) + P('M170,300 L630,300 C610,430 540,480 400,480 C260,480 190,430 170,300Z', STEEL) + R(166, 288, 468, 20, '#d9dfe8', 10)
b += P('M200,296 C210,205 330,170 400,170 C470,170 590,205 600,296Z', '#fffdf2') + bubbles(400, 215, 12, 120, 8, 12) + bubbles(400, 255, 8, 150, 9, 7)
put('sci.health.how-diseases-spread.L2', 'spot.5', b + title('Risen batter in a steel bowl') + T(400, 548, 'bubbles on top: tiny living yeast and bacteria made the gas', 's'))

# =============== sci.health.how-diseases-spread.L4 spot.4 : flowerpot tray with wrigglers ===============
U = 'sci.health.how-diseases-spread.L4'
def wrig(x, y, s=1, rot=0):
    return tsvg(x, y, (f'<path class="o" d="M0,0 C6,14 14,26 8,44 C6,52 -2,52 -4,44 C-8,26 -4,12 -2,0Z" fill="#6b5a4a" style="stroke-width:{3 / s}"/>'
                       f'<circle class="o" cx="-1" cy="52" r="6" fill="#6b5a4a" style="stroke-width:{3 / s}"/><circle class="o" cx="-4" cy="14" r="5" fill="#7d6a58" style="stroke-width:{3 / s}"/>'
                       f'<path class="o n" d="M-2,2 L-2,-12" style="stroke-width:{5 / s}"/><path class="o n" d="M-9,-14 L5,-14" style="stroke-width:{3 / s}"/>'), s, rot)
b = floor(430) + P('M80,330 L720,330 L690,430 L110,430Z', CLAY) + P('M104,336 L696,336 L676,424 L124,424Z', '#e9d8b8') + P('M104,356 L696,356 L682,422 L118,422Z', '#7cc3e8', 'fill-opacity=".85"')
b += L([(104, 356), (696, 356)], 4, '#3d8fc2')
for x, rot in ((200, 4), (310, -6), (440, 3), (560, -4)): b += wrig(x, 358, .7, rot)
b += circ(640, 215, 92, W) + wrig(642, 180, 1.9, 0)
b += T(640, 100, 'a wriggler, magnified', 's') + T(300, 500, 'water in a flowerpot tray', 's') + T(300, 292, 'wrigglers hang from the water surface', 's')
b += L([(640, 310), (600, 360)], 3, INK, '6 6')
put(U, 'spot.4', b + title('Wrigglers in standing water'))

# =============== sci.health.hygiene.L3 spot.0 : soap on a string by a school tap ===============
U = 'sci.health.hygiene.L3'
b = f'<rect width="800" height="600" fill="#e8efe4"/>' + R(0, 420, 800, 180, '#c7c7c0') + R(60, 330, 460, 90, '#b9bcc4', 6) + R(60, 330, 460, 14, '#9fa3ad')
b += R(150, 170, 40, 160, STEEL, 6) + P('M170,170 L170,150 C170,120 260,120 270,150 L270,170 L246,170 L246,155 C240,142 196,142 194,155 L194,170Z', STEEL) + R(236, 160, 46, 30, STEEL, 6)
b += R(244, 188, 30, 14, '#8a95a6', 3) + P('M258,214 q-8,16 0,22 q8,-6 0,-22Z', '#6ec6ef')
b += circ(170, 150, 20, RED) + L([(158, 150), (182, 150)], 4, W)
b += circ(440, 90, 8, '#8a95a6') + L([(440, 98), (440, 190)], 4, '#8a6a3a') + P('M410,190 L470,190 Q480,190 480,205 L480,270 Q480,285 470,285 L410,285 Q400,285 400,270 L400,205 Q400,190 410,190Z', '#f7c9d8') + circ(440, 205, 6, '#e8e8e8', 3)
b += T(630, 240, 'soap on a string', 's') + T(150, 110, 'school tap', 's')
put(U, 'spot.0', b + title('Soap hung beside the tap') + T(400, 560, 'it cannot fall on the wet floor', 's'))

# =============== sci.health.safe-at-home.L2 setup.p1.2 : 112 card on fridge ===============
U = 'sci.health.safe-at-home.L2'
b = f'<rect width="800" height="600" fill="#f0e9dc"/>' + R(200, 70, 400, 500, W, 18) + L([(200, 250), (600, 250)], 5) + R(236, 120, 14, 100, '#9ba6b6', 6) + R(236, 290, 14, 150, '#9ba6b6', 6)
b += R(300, 300, 230, 150, '#fff2a8', 6, 'transform="rotate(-2 415 375)"') + f'<g transform="rotate(-2 415 375)"><text x="415" y="408" text-anchor="middle" style="font:800 96px sans-serif;fill:{RED};paint-order:stroke;stroke:{INK};stroke-width:3px">112</text></g>'
b += R(375, 292, 80, 24, '#e8e2c0', 2, 'opacity=".85" transform="rotate(-3 415 304)"') + R(375, 438, 80, 24, '#e8e2c0', 2, 'opacity=".85" transform="rotate(1 415 450)"')
put(U, 'setup.p1.2', b + title('The emergency number, on the fridge') + T(400, 590, 'big numbers, taped where everyone can see', 's'))

# =============== sci.how-we-know.measuring-things.L4 spot.5 : wall clock and phone ===============
U = 'sci.how-we-know.measuring-things.L4'
def clock(cx, cy, r, h, m):
    s = circ(cx, cy, r, W, 5) + circ(cx, cy, r - 10, '#fffdf4', 2)
    for k in range(60):
        a = math.radians(k * 6 - 90); l = 14 if k % 5 == 0 else 6
        s += f'<line x1="{cx + (r - 12) * math.cos(a):.1f}" y1="{cy + (r - 12) * math.sin(a):.1f}" x2="{cx + (r - 12 - l) * math.cos(a):.1f}" y2="{cy + (r - 12 - l) * math.sin(a):.1f}" stroke="{INK}" stroke-width="{3 if k % 5 == 0 else 1.5}"/>'
    ah = math.radians((h % 12) * 30 + m * .5 - 90); am = math.radians(m * 6 - 90)
    s += L([(cx, cy), (cx + r * .5 * math.cos(ah), cy + r * .5 * math.sin(ah))], 8) + L([(cx, cy), (cx + r * .75 * math.cos(am), cy + r * .75 * math.sin(am))], 5) + circ(cx, cy, 7, INK)
    return s
b = clock(240, 300, 150, 10, 8) + R(520, 120, 200, 360, '#2b3350', 26) + R(534, 150, 172, 290, '#dff1f7', 10)
b += f'<text x="620" y="320" text-anchor="middle" style="font:800 56px sans-serif;fill:{INK}">10:09</text>' + circ(620, 465, 7, '#6a7290', 2)
b += T(240, 490, 'Wall clock', 's') + T(620, 535, 'Phone', 's') + T(400, 560, 'two clocks, one minute apart', 's')
put(U, 'spot.5', b + title('Whose time is right?'))

# =============== sci.life-chemistry.molecules-of-life.L5 a3.1 : bottle shaken, then clearing ===============
U = 'sci.life-chemistry.molecules-of-life.L5'
def bottle(cx, liquid):
    s = P(f'M{cx - 70},200 L{cx - 70},500 Q{cx - 70},520 {cx - 50},520 L{cx + 50},520 Q{cx + 70},520 {cx + 70},500 L{cx + 70},200 Q{cx + 70},170 {cx + 40},150 L{cx + 28},118 L{cx - 28},118 L{cx - 40},150 Q{cx - 70},170 {cx - 70},200Z', '#eaf6fb')
    s += clip(f'bt{cx}', P(f'M{cx - 70},200 L{cx - 70},500 Q{cx - 70},520 {cx - 50},520 L{cx + 50},520 Q{cx + 70},520 {cx + 70},500 L{cx + 70},200Z'), liquid)
    s += P(f'M{cx - 70},200 L{cx - 70},500 Q{cx - 70},520 {cx - 50},520 L{cx + 50},520 Q{cx + 70},520 {cx + 70},500 L{cx + 70},200 Q{cx + 70},170 {cx + 40},150 L{cx + 28},118 L{cx - 28},118 L{cx - 40},150 Q{cx - 70},170 {cx - 70},200Z')
    return s + R(cx - 32, 96, 64, 24, BLUE, 4)
rr = random.Random(2)
def specks(cx, y0, y1, n, col='#f2c94a'):
    return ''.join(f'<circle cx="{cx + rr.uniform(-62, 62):.0f}" cy="{rr.uniform(y0, y1):.0f}" r="{rr.uniform(3, 8):.0f}" fill="{col}" stroke="{INK}" stroke-width="1.5" opacity=".9"/>' for _ in range(n))
cloud = f'<rect x="200" y="200" width="200" height="330" fill="#f4e7b2"/>' 
b = bottle(200, f'<rect x="100" y="230" width="200" height="300" fill="#f5eec8"/>' + specks(200, 235, 515, 55))
b += bottle(600, f'<rect x="500" y="230" width="200" height="300" fill="#e6f3f9"/><rect x="500" y="230" width="200" height="40" fill="#f2c94a"/><rect x="500" y="400" width="200" height="130" fill="#f5eec8"/>' + specks(600, 275, 400, 18) + specks(600, 405, 515, 30))
b += arr(300, 330, 500, 330) + T(200, 570, 'just shaken: cloudy all through', 's') + T(600, 570, 'a minute later: clearing from the top', 's')
put(U, 'setup.a3.1', b + title('Shake it, then watch'))

# =============== sci.health.diseases-and-medicines.L4 ch1.1 : tin with ice wrapped ===============
U = 'sci.health.diseases-and-medicines.L4'
b = floor(470) + R(100, 220, 260, 250, STEEL, 12) + el(230, 220, 130, 30, '#dce2ea') + el(230, 224, 108, 20, '#7d8696') + R(116, 250, 14, 190, W, 6, 'opacity=".5"')
# bundle in tin
b += R(170, 196, 120, 80, '#e6c07a', 14) + L([(176, 220), (284, 220)], 3, '#c59a52') + L([(176, 244), (284, 244)], 3, '#c59a52')
# layers diagram
cx, cy = 590, 290
b += R(cx - 150, cy - 150, 300, 300, '#e6c07a', 26) + R(cx - 112, cy - 112, 224, 224, '#f2f2ee', 14)
for k in range(-4, 5): b += f'<line x1="{cx - 100}" y1="{cy + k * 24}" x2="{cx + 100}" y2="{cy + k * 24}" stroke="#a8a8a2" stroke-width="3" stroke-dasharray="14 6"/>'
b += R(cx - 60, cy - 60, 120, 120, ICE, 14) + f'<path d="M{cx - 44},{cy - 36} h22" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
b += T(cx, cy - 165, 'cut open: the layers', 's') + T(cx + 100, 520, 'cloth', 's') + T(cx - 100, 520, 'newspaper', 's') + L([(cx + 100, 502), (cx + 130, cy + 140)], 3) + L([(cx - 100, 502), (cx - 90, cy + 90)], 3) + T(cx, cy + 6, 'ice', 's')
b += T(230, 520, 'a tin, with the wrapped ice inside', 's')
put(U, 'setup.ch1.1', b + title('Ice wrapped in newspaper and cloth'))

# =============== sci.forces.stretching-springs.L3 spot.6 : hair bands and a waistband ===============
U = 'sci.forces.stretching-springs.L3'
def band(x, y, rx, ry, col, rot=0, th=14):
    return (f'<g transform="rotate({rot} {x} {y})"><ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" style="stroke-width:{th + 8}"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="{th}"/></g>')
b = floor(470, '#ece2c8')
for x, y, rx, ry, c, rot in ((120, 400, 70, 40, '#e8593b', -10), (230, 420, 70, 36, '#4aa3df', 8), (170, 340, 66, 40, '#f6c744', 20), (270, 350, 62, 36, '#8a4fb3', -15), (90, 460, 52, 26, '#5fae4a', 0), (200, 300, 56, 32, '#f28c28', -5), (300, 440, 54, 26, '#ff8fb8', 10)):
    b += band(x, y, rx, ry, c, rot, 12)
# waistband of a pyjama: flat cloth tube with elastic
b += R(420, 300, 330, 120, '#8fc1e6', 10) + L([(420, 322), (750, 322)], 3, INK, '10 6') + L([(420, 398), (750, 398)], 3, INK, '10 6') + R(420, 336, 330, 48, '#f2e6c8', 0) 
b += L([(420, 360), (750, 360)], 8, '#4a4a58') + f'<polygon points="420,420 750,420 780,520 390,520" fill="#8fc1e6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' 
b += L([(450, 440), (440, 510)], 3, '#5f95bd') + L([(520, 440), (515, 510)], 3, '#5f95bd') + L([(600, 440), (600, 510)], 3, '#5f95bd') + L([(680, 440), (685, 510)], 3, '#5f95bd')
put(U, 'spot.6', b + title('Things that stretch and spring back') + T(190, 530, 'hair bands', 's') + T(580, 280, 'pyjama waistband, with elastic inside', 's'))

# =============== sci.genetics.dna-and-rna.L5 spot.5 : film strip and scissors ===============
U = 'sci.genetics.dna-and-rna.L5'
b = R(40, 180, 720, 200, '#2b2f3f', 6)
for k in range(20):
    for y in (192, 354): b += f'<rect x="{52 + k * 36}" y="{y}" width="18" height="18" rx="3" fill="{CREAM}"/>'
cols = ['#f6c744', '#e8593b', '#4aa3df', '#5fae4a', '#f28c28', '#8a4fb3']
for k in range(6):
    x = 62 + k * 112
    if k in (2, 3): b += R(x, 220, 100, 120, CREAM, 0, 'opacity="0" ') + f'<rect x="{x}" y="220" width="100" height="120" fill="{CREAM}" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>'
    else: b += R(x, 220, 100, 120, cols[k], 4) + circ(x + 50, 280, 24, W, 3)

# scissors
b += tsvg(430, 440, (L([(0, 0), (80, -70)], 8, '#9aa3b2') + L([(0, 0), (80, 70)], 8, '#9aa3b2') + circ(-34, -34, 22, 'none', 7) + circ(-34, 34, 22, 'none', 7)
                     + L([(0, 0), (-18, -18)], 8, RED) + L([(0, 0), (-18, 18)], 8, RED) + circ(0, 0, 6, INK)), 1.3, -90)

put(U, 'spot.5', b + title('Cutting frames out of a film strip') + T(400, 540, 'the frames that are cut out are gone from the strip', 's'))

# =============== sci.health.exercise-and-rest.L4 p1.1 : seven-row table ===============
U = 'sci.health.exercise-and-rest.L4'
b = R(150, 90, 500, 438, W, 6) + R(150, 90, 500, 56, '#e7edf7', 6)
for x in (300, 470): b += L([(x, 90), (x, 528)], 3)
for k in range(8): b += L([(150, 146 + k * 54.5), (650, 146 + k * 54.5)], 3 if k else 4)
b += T(225, 126, 'Day') + T(385, 126, 'Number') + T(560, 126, 'Colour')
for k in range(7):
    y = 146 + 27 + k * 54.5
    b += T(225, y + 7, f'Day {k + 1}', 's')
    if k < 3: b += f'<rect x="505" y="{y - 17}" width="110" height="34" rx="6" fill="{[GRN, YEL, ORG][k]}" stroke="{INK}" stroke-width="3"/>'
b += tsvg(700, 330, R(-12, -80, 24, 150, YEL, 4) + f'<polygon points="-12,70 12,70 0,100" fill="#f0d2a8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><polygon points="-4,88 4,88 0,100" fill="{INK}"/>' + R(-12, -102, 24, 22, '#f2a0b0', 4), 1, 30)
put(U, 'setup.p1.1', b + title('A table with a row for each day') + T(400, 575, 'number and colour written in each day, about the same time', 's'))

# =============== sci.health.exercise-and-rest.L4 p1.2 : bar chart, seven bars ===============
b = L([(130, 100), (130, 480), (700, 480)], 5)
for k, (h, c) in enumerate(((120, GRN), (150, YEL), (210, ORG), (170, YEL), (110, GRN), (240, ORG), (190, YEL))):
    x = 160 + k * 76
    b += R(x, 480 - h, 56, h, c, 3) + T(x + 28, 512, 'MTWTFSS'[k], 's')
b += T(100, 300, '', 's') + T(420, 556, 'an example: one bar a day, coloured by band', 's')
put('sci.health.exercise-and-rest.L4', 'setup.p1.2', b + title('Seven days, seven bars'))

# =============== sci.light.invisible-light.L4 p1.2 : squares inside a closed book on a shelf ===============
U = 'sci.light.invisible-light.L4'
b = R(60, 480, 680, 24, WOOD, 4) + R(60, 504, 680, 30, '#a9743f', 0)
for x, w, h, c in ((90, 46, 190, '#4aa3df'), (136, 40, 215, '#e8593b'), (176, 50, 175, '#5fae4a'), (560, 44, 205, '#8a4fb3'), (604, 52, 180, '#f28c28'), (656, 40, 220, '#4a6b8a')):
    b += R(x, 480 - h, w, h, c, 3)
b += R(226, 290, 330, 190, '#d4a24a', 5) + R(226, 290, 20, 190, '#a77a28', 3) + T(400, 395, 'closed book', 't')
b += L([(300, 232), (330, 290)], 3, INK, '8 6') + L([(500, 232), (470, 290)], 3, INK, '8 6')
b += R(240, 86, 320, 146, '#fffdf4', 18, 'stroke-dasharray="10 7"') + T(400, 118, 'inside the book', 's')
for k, c in enumerate((RED, BLUE, GRN)): b += R(268 + k * 90, 140, 66, 66, c, 3)
b += T(400, 575, 'matching squares kept shut in the dark, as the control', 's')
put(U, 'setup.p1.2', b + title('The control squares stay inside'))

# =============== sci.light.lasers.L4 spot.1 : barcode reader over a packet ===============
U = 'sci.light.lasers.L4'
b = floor(420, '#e6d8b8') + R(150, 330, 500, 120, '#f2c94a', 8) + R(150, 330, 500, 120, 'none', 8)
b += R(260, 352, 280, 78, W, 4)
r = random.Random(11); x = 276
while x < 520:
    w = r.choice((3, 5, 8)); b += f'<rect x="{x}" y="358" width="{w}" height="50" fill="{INK}"/>'; x += w + r.choice((3, 5, 7))
b += L([(250, 391), (550, 391)], 6, RED) 
b += P('M380,120 L560,120 Q600,120 600,160 L600,210 Q600,240 570,240 L520,240 L480,330 L420,330 L440,240 L400,240 Q360,240 360,200 L360,150 Q360,120 380,120Z', '#4a5578')
b += R(375, 140, 190, 22, '#aab6d8', 4) + R(436, 300, 80, 14, '#2b3350', 3)

b += T(400, 520, 'a red line across the bars of the packet', 's')
put(U, 'spot.1', b + title('The checkout barcode reader'))

# =============== sci.light.light-carries-messages.L4 spot.1 : broadband box, three lights ===============
U = 'sci.light.light-carries-messages.L4'
b = floor(470, '#e6d8b8') + R(190, 280, 420, 190, '#f2f4f8', 18) + R(190, 280, 420, 40, '#dde2ec', 18) 
for x in (250, 530): b += R(x - 14, 140, 28, 140, '#3a4058', 8)
b += R(230, 400, 340, 44, '#2b3350', 8)
for k, (x, c) in enumerate(((270, GRN), (400, GRN), (530, GRN))):
    b += circ(x, 350, 22, c if k < 2 else '#d6f0c8') 
b += ''.join(f'<line x1="{530 + 36 * math.cos(a):.0f}" y1="{350 + 36 * math.sin(a):.0f}" x2="{530 + 52 * math.cos(a):.0f}" y2="{350 + 52 * math.sin(a):.0f}" stroke="#f2a516" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
put(U, 'spot.1', b + title('The broadband box') + T(400, 540, 'one light is blinking', 's'))

# =============== sci.magnets.electromagnets.L5 p1.1 : fan label, watts circled ===============
U = 'sci.magnets.electromagnets.L5'
b = R(100, 120, 600, 380, '#d7dae2', 18) + R(130, 150, 540, 320, '#f5f6f8', 10)
for x, y in ((115, 135), (685, 135), (115, 485), (685, 485)): b += circ(x, y, 7, '#8a93a6', 3)
b += f'<text x="400" y="215" text-anchor="middle" style="font:800 40px sans-serif;fill:{INK}">CEILING FAN</text>'
for k, (a_, v) in enumerate((('Voltage', '230 V'), ('Frequency', '50 Hz'), ('Power', '75 W'), ('Sweep', '1200 mm'))):
    y = 280 + k * 46
    b += T(180, y, a_, 's', 'start') + T(620, y, v, 's', 'end') + L([(180, y + 12), (620, y + 12)], 1.5, '#b9bdc8')
b += f'<ellipse cx="578" cy="{280 + 2 * 46 - 7}" rx="64" ry="28" fill="none" stroke="{RED}" stroke-width="7"/>'
put(U, 'setup.p1.1', b + title('The label on a fan') + T(400, 560, 'an example label: find the watts and circle them', 's'))

# =============== sci.magnets.poles.L3 spot.2 : ceiling fan cut-away motor ===============
U = 'sci.magnets.poles.L3'
b = R(0, 60, 800, 40, '#d9d3c2', 0) + R(388, 100, 24, 90, '#8a93a6', 3)
# blades
for sx in (-1, 1):
    b += P(f'M{400 + sx * 150},300 L{400 + sx * 350},315 Q{400 + sx * 372},328 {400 + sx * 350},342 L{400 + sx * 150},345Z', '#c98f56')
# housing
b += P('M240,300 Q240,190 400,190 Q560,190 560,300 L560,400 Q560,440 400,450 Q240,440 240,400Z', '#dfe3ea')
b += clip('mh', P('M250,300 Q250,200 400,200 Q550,200 550,300 L550,400 Q550,432 400,442 Q250,432 250,400Z'),
          f'<rect x="240" y="190" width="320" height="260" fill="#f6f6f2"/>' + el(400, 320, 140, 120, '#e8a07a') + el(400, 320, 112, 94, '#b9bfcc'))
b += el(400, 320, 140, 120, 'none') + el(400, 320, 112, 94, 'none')
# stator coils: spokes
for k in range(8):
    a = math.radians(k * 45 + 22)
    b += f'<ellipse cx="{400 + 62 * math.cos(a):.0f}" cy="{320 + 52 * math.sin(a):.0f}" rx="27" ry="22" fill="#d3772f" stroke="{INK}" stroke-width="3.5"/>'
b += el(400, 320, 34, 28, '#6a7290') + el(400, 320, 12, 10, INK)
b += P('M240,300 Q240,190 400,190 Q560,190 560,300 L560,400 Q560,440 400,450 Q240,440 240,400Z', 'none')
b += T(130, 230, 'outer part turns', 's') + L([(190, 238), (260, 300)], 3) + T(690, 230, 'coils stay still', 's') + L([(640, 238), (440, 300)], 3)
b += T(130, 480 - 10, 'blades are fixed', 's') + T(130, 505 - 8, 'to the outer part', 's')
put(U, 'spot.2', b + title('Inside a ceiling fan motor (cut open)') + T(400, 565, 'a drawing of the idea, not of one make of fan', 's'))

# =============== sci.making-things.design-and-build.L3 spot.5 : cloth bag of rice ===============
U = 'sci.making-things.design-and-build.L3'
b = floor(470, '#e6d8b8')
b += P('M300,200 C330,150 470,150 500,200 C560,240 590,330 580,400 C575,460 520,470 400,470 C280,470 225,460 220,400 C210,330 240,240 300,200Z', '#f2c94a')
b += f'<path d="M262,310 C300,330 500,330 540,310" fill="none" stroke="#c99a1c" stroke-width="4"/>' 
b += f'<path d="M262,380 C320,405 480,405 538,380" fill="none" stroke="#c99a1c" stroke-width="4"/><path d="M300,240 C320,270 330,300 326,330" fill="none" stroke="#c99a1c" stroke-width="4"/>'
b += P('M300,200 C290,110 350,70 370,140 C375,165 345,190 340,200Z', 'none', 'style="stroke-width:12"') + P('M500,200 C510,110 450,70 430,140 C425,165 455,190 460,200Z', 'none', 'style="stroke-width:12"')
b += el(400, 202, 70, 22, '#e5b72e') + circ(400, 190, 20, '#e5b72e')
put(U, 'spot.5', b + title('A cloth bag full of rice') + T(400, 540, 'the handles are tied together', 's'))

# =============== sci.materials.properties.L3 spot.1 : stone jaali with light on the floor ===============
U = 'sci.materials.properties.L3'
b = f'<rect width="800" height="600" fill="#f0e6cf"/>' + R(120, 60, 560, 300, '#c9a77c', 6)
holes = [(x, y) for y in (110, 190, 270) for x in (170, 250, 330, 410, 490, 570, 640)]
jf = ''
for x, y in holes:
    jf += P(f'M{x},{y - 30} L{x + 28},{y} L{x},{y + 30} L{x - 28},{y}Z', '#ffe58a')
b += jf
b += floor(360, '#e2d3b0') + R(120, 350, 560, 20, '#a8845a', 0)
# beams to the floor
for x, y in holes[::3]: pass
for i, x in enumerate((170, 330, 490, 640)):
    b += f'<polygon points="{x - 28},330 {x + 28},330 {x + 28 + 40},520 {x - 28 + 40},520" fill="#ffe58a" opacity=".35"/>'
for row, y in enumerate((420, 470, 520)):
    for k, x in enumerate(range(200, 700, 85)): b += f'<polygon points="{x},{y - 18} {x + 24},{y} {x},{y + 18} {x - 24},{y}" fill="#ffe58a" stroke="#d9b13c" stroke-width="2.5"/>'
put(U, 'spot.1', b + title('Light through a stone jaali') + T(400, 580, 'the holes in the stone print their shape on the floor', 's'))

# =============== sci.materials.properties.L3 spot.3 : clay pot with water beads ===============
b = floor(470, '#e6d8b8') + P('M330,150 Q310,150 310,170 L310,200 C200,250 170,400 260,455 Q330,480 400,480 Q470,480 540,455 C630,400 600,250 490,200 L490,170 Q490,150 470,150Z', CLAY)
b += el(400, 152, 80, 18, '#a8512d') + el(400, 152, 62, 11, '#4a2a18')
b += f'<path d="M262,330 C320,350 480,350 538,330" fill="none" stroke="#a8512d" stroke-width="4"/>'
r = random.Random(7)
for _ in range(34):
    x, y = r.uniform(235, 565), r.uniform(240, 450)
    if ((x - 400) / 170) ** 2 + ((y - 345) / 130) ** 2 < 1: b += f'<path d="M{x:.0f},{y - 9:.0f} q-7,10 0,15 q7,-5 0,-15Z" fill="#9fd8f2" stroke="{INK}" stroke-width="2"/>'
put('sci.materials.properties.L3', 'spot.3', b + title('A clay pot, sweating') + T(400, 545, 'beads of water on the outside of a pot of cool water', 's'))

# =============== sci.materials.sorting-materials.L4 spot.6 : eggs in an egg box (from above) ===============
U = 'sci.materials.sorting-materials.L4'
b = f'<rect width="800" height="600" fill="#e6d8b8"/>' + R(110, 150, 580, 330, '#c9c2b0', 20)
for r_ in range(2):
    for k in range(3):
        x, y = 215 + k * 185, 255 + r_ * 150
        b += circ(x, y, 66, '#b0a891') + circ(x, y, 52, '#9d957e', 3) + el(x, y, 36, 47, '#f7ecd6', 0) + el(x - 11, y - 14, 8, 14, W, 20, 'opacity=".7"')
put(U, 'spot.6', b + title('Eggs of one size in an egg box') + T(400, 540, 'seen from above: each egg sits in its own cup', 's'))

# =============== sci.microorganisms.parasites.L3 spot.0 : lice comb on a hook ===============
U = 'sci.microorganisms.parasites.L3'
b = f'<rect width="800" height="600" fill="#d9e6ef"/>'
for y in range(90, 560, 60):
    for x in range(40, 780, 60): b += circ(x, y, 4, '#aebfce', 2)
b += L([(300, 90), (300, 205)], 7, '#7a8090')
b += P('M290,200 L510,200 Q540,200 540,230 L540,270 Q540,290 510,290 L290,290 Q260,290 260,270 L260,230 Q260,200 290,200Z', '#e8593b') + circ(300, 215, 8, '#d9e6ef', 3)
b += R(270, 290, 260, 16, '#e8593b', 3)
for k in range(24): b += f'<rect x="{272 + k * 10.4:.0f}" y="306" width="5" height="190" rx="2" fill="#e8593b" stroke="{INK}" stroke-width="2.5"/>'
b += R(370, 220, 60, 30, '#f4a99a', 6)
put(U, 'spot.0', b + title('A small lice comb on a shop hook') + T(400, 550, 'the teeth are very close together', 's'))

# =============== sci.motion.newtons-laws.L5 ch1.0 : balloon, straw, thread, coins ===============
U = 'sci.motion.newtons-laws.L5'
b = L([(40, 190), (760, 190)], 4, '#6a7290') + R(30, 160, 20, 60, '#8a93a6', 3) + R(750, 160, 20, 60, '#8a93a6', 3)
b += R(280, 178, 240, 26, '#e8d9a0', 13) + L([(300, 191), (500, 191)], 2, '#b9a35a', '10 8')
b += L([(330, 204), (330, 240)], 12, '#f2e6c8') + L([(470, 204), (470, 240)], 12, '#f2e6c8')
b += el(400, 350, 110, 120, '#e8593b') + P('M385,462 L415,462 L408,484 L392,484Z', '#c94a2f') + el(355, 300, 22, 40, '#f08a76', 20, 'opacity=".7"')
for x, y in ((450, 330), (450, 372)): b += circ(x, y, 26, '#d9b44a', 4) + f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#a8861f" stroke-width="3"/>'
b += R(425, 336, 50, 12, '#e8e2c0', 2, 'opacity=".85" transform="rotate(-10 450 342)"')
put(U, 'setup.ch1.0', b + title('A balloon with a load, on a thread') + T(400, 560, 'balloon taped under a straw; two coins taped on', 's'))

# =============== sci.motion.physics-of-sport.L5 spot.2 : sole of a sports shoe ===============
U = 'sci.motion.physics-of-sport.L5'
sole = ('M310,70 C250,70 215,125 220,205 C225,290 255,350 245,430 C240,500 270,545 330,545 C395,545 420,500 410,440 '
        'C400,370 450,320 465,240 C480,150 440,70 380,70Z')
b = P(sole, '#3d4666', 'style="stroke-width:6"') + clip('sh', P(sole), '')
r = random.Random(5)
studs = [(285, 120), (335, 105), (385, 120), (430, 150), (260, 165), (310, 160), (360, 160), (410, 195), (265, 220), (315, 215), (365, 215), (430, 245), (300, 380), (345, 395), (385, 410), (305, 440), (350, 455), (390, 470), (320, 500), (370, 510), (270, 400), (275, 460)]
for x, y in studs: b += el(x, y, 16, 13, '#f6c744')
b += L([(240, 285), (440, 285)], 5, '#2a3150') + L([(235, 335), (400, 345)], 5, '#2a3150') + L([(330, 250), (340, 540)], 4, '#2a3150')
b += clip('sh2', P(sole), ''.join(el(x, y, 17, 14, '#f6c744') for x, y in studs) + ''.join(f'<line x1="{x}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#2a3150" stroke-width="5"/>' for x, y1, x2, y2 in ()))
b += T(620, 200, 'studs', 't') + arr(560, 215, 440, 150) + T(620, 400, 'grooves', 't') + arr(560, 380, 420, 340)
put(U, 'spot.2', b + title('Under a sports shoe') + T(400, 585, 'studs and grooves bite into the ground', 's'))

# =============== sci.motion.swings-and-pendulums.L5 p1.1 : table, five lengths, five times ===============
U = 'sci.motion.swings-and-pendulums.L5'
b = R(160, 100, 480, 400, W, 6) + R(160, 100, 480, 64, '#e7edf7', 6) + L([(400, 100), (400, 500)], 3)
b += T(280, 142, 'Length (cm)') + T(520, 142, 'Time for 20 swings (s)', 's')
for k in range(6): b += L([(160, 164 + k * 67.2), (640, 164 + k * 67.2)], 3 if k else 4)
for k, v in enumerate((20, 40, 60, 80, 100)):
    y = 164 + 33.6 + k * 67.2
    b += T(280, y + 7, str(v), 's') + L([(450, y + 14), (590, y + 14)], 2, '#8a93a6', '3 7')
b += tsvg(700, 380, R(-12, -80, 24, 150, YEL, 4) + f'<polygon points="-12,70 12,70 0,100" fill="#f0d2a8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><polygon points="-4,88 4,88 0,100" fill="{INK}"/>' + R(-12, -102, 24, 22, '#f2a0b0', 4), 1, 30)
put(U, 'setup.p1.1', b + title('Five lengths, five times') + T(400, 555, 'an example: your own times go in the blanks', 's'))

# =============== sci.planet-earth.rocks.L4 spot.0 : granite grains magnified ===============
U = 'sci.planet-earth.rocks.L4'
b = f'<rect width="800" height="600" fill="#f0e6cf"/>' + R(60, 330, 250, 130, '#a8a39a', 6)
rr = random.Random(4)
for _ in range(110): b += circ(rr.uniform(70, 300), rr.uniform(340, 450), rr.uniform(2, 4), rr.choice(['#2b2b32', '#e8c4b0', '#ecebe6']), 0.01)
b += R(60, 460, 250, 24, '#6a655d', 4) + T(185, 520, 'granite counter', 's')
cx, cy, Rr = 560, 300, 210
rr = random.Random(9)
cells = ''
cols = (('#d9d9d2', 'a'), ('#e8a99a', 'b'), ('#2b2b32', 'c'))
for gy in range(-5, 6):
    for gx in range(-5, 6):
        x = cx + gx * 56 + rr.uniform(-18, 18) + (gy % 2) * 28; y = cy + gy * 56 + rr.uniform(-18, 18)
        n = 7; ps = [(x + math.cos(2 * math.pi * i / n + rr.uniform(-.2, .2)) * rr.uniform(34, 52), y + math.sin(2 * math.pi * i / n + rr.uniform(-.2, .2)) * rr.uniform(30, 48)) for i in range(n)]
        c = rr.choices(['#d9d9d2', '#e8a99a', '#2b2b32'], weights=[4, 4, 2])[0]
        cells += poly(ps, c)
b += clip('mag', f'<circle cx="{cx}" cy="{cy}" r="{Rr}"/>', f'<rect x="{cx - Rr}" y="{cy - Rr}" width="{2 * Rr}" height="{2 * Rr}" fill="#d9d9d2"/>' + cells)
b += circ(cx, cy, Rr, 'none', 8)
b += L([(310, 390), (cx - Rr + 8, cy + 40)], 3, INK, '8 6') + L([(310, 340), (cx - Rr + 30, cy - 60)], 3, INK, '8 6')
b += circ(420, 580, 11, '#d9d9d2', 3) + T(440, 588, 'clear grey', 's', 'start') + circ(570, 580, 11, '#e8a99a', 3) + T(590, 588, 'pink', 's', 'start') + circ(660, 580, 11, '#2b2b32', 3) + T(680, 588, 'black', 's', 'start')
put(U, 'spot.0', b + title('Granite, magnified') + T(560, 548, 'three kinds of grain, locked together', 's'))

# =============== sci.planet-earth.rocks.L4 spot.4 : spoon, pressure cooker, copper wire ===============
b = floor(450, '#e6d8b8')
# spoon
b += P('M100,140 Q100,110 125,110 Q150,110 150,140 Q150,190 135,215 L130,420 Q128,430 120,430 Q112,430 110,420 L115,215 Q100,190 100,140Z', STEEL)
b += el(125, 150, 18, 28, '#dde4ee')
# cooker
b += P('M250,230 Q250,200 280,200 L520,200 Q550,200 550,230 L550,430 Q550,450 530,450 L270,450 Q250,450 250,430Z', STEEL) + R(240, 190, 320, 28, '#98a4b6', 8)
b += R(560, 260, 60, 22, '#3a4058', 8) + R(180, 260, 70, 22, '#3a4058', 8) + R(385, 160, 30, 34, '#5a6380', 5) + circ(400, 154, 12, '#3a4058')
b += R(270, 245, 14, 175, W, 6, 'opacity=".5"')
# copper wire coil
for k in range(7): b += f'<ellipse cx="700" cy="{300 + k * 18}" rx="48" ry="22" fill="none" style="stroke:{INK};stroke-width:16"/>'
for k in range(7): b += f'<ellipse cx="700" cy="{300 + k * 18}" rx="48" ry="22" fill="none" stroke="#d0763a" stroke-width="9"/>'
b += L([(742, 408), (775, 440)], 15, INK) + L([(742, 408), (775, 440)], 9, '#d0763a')
put('sci.planet-earth.rocks.L4', 'spot.4', b + title('Metals in the kitchen and the wire') + T(125, 500, 'steel spoon', 's') + T(400, 500, 'pressure cooker', 's') + T(700, 500, 'copper wire', 's'))

# =============== sci.seeds-and-life-cycles.seed-dispersal.L3 spot.3 : coconut cart ===============
heap = ''.join(coconut(300 + (k % 6) * 40 + (k // 6) * 20, 392 - (k // 6) * 32, k % 3 != 0) for k in range(15))
b = floor(470) + cart(400, 430, heap)
b += L([(555, 410), (555, 190)], 8, '#7a5a3a') + R(480, 100, 150, 90, CREAM, 8) + T(555, 152, 'COCONUT', 's')
put('sci.seeds-and-life-cycles.seed-dispersal.L3', 'spot.3', b + title('A coconut seller\'s cart') + T(400, 575, 'green and brown coconuts', 's'))

# =============== sci.senses.more-senses.L5 ch1.1 : bright round patch with a ruler ===============
b = f'<rect width="800" height="600" fill="#e6dccb"/>' + floor(500, '#c9bca4')
b += f'<circle cx="320" cy="270" r="170" fill="#fff6c0" opacity=".5"/><circle cx="320" cy="270" r="120" fill="#fffbe0" stroke="#e8c94a" stroke-width="5"/>'
rl = R(520, 100, 70, 380, '#f2d37a', 4)
for k in range(0, 38): b += f'<line x1="520" y1="{100 + k * 10}" x2="{520 + (30 if k % 5 == 0 else 16)}" y2="{100 + k * 10}" stroke="{INK}" stroke-width="2.5"/>'
b += rl + ''.join(f'<line x1="520" y1="{100 + k * 10}" x2="{520 + (30 if k % 5 == 0 else 16)}" y2="{100 + k * 10}" stroke="{INK}" stroke-width="2.5"/>' for k in range(0, 38))
b += L([(320, 150), (520, 150)], 3, INK, '8 6') + L([(320, 390), (520, 390)], 3, INK, '8 6') + arr(470, 270, 470, 152) + arr(470, 270, 470, 388)
b += T(440, 270, '', 's') + T(220, 470, 'bright patch on the wall', 's') + T(555, 520, 'ruler', 's')
put('sci.senses.more-senses.L5', 'setup.ch1.1', b + title('Measure the height of the bright spot'))

# =============== sci.senses.perception.L5 spot.4 : bag on a chair, dark then lit ===============
U = 'sci.senses.perception.L5'
def chair_bag(lit):
    wall, flo = ('#e9dcc0', '#cdbd9c') if lit else ('#1b2040', '#14183a')
    s = f'<rect width="400" height="520" fill="{wall}"/><rect y="400" width="400" height="120" fill="{flo}"/>'
    ink = INK if lit else '#6a7290'
    s += f'<g stroke="{ink}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">'
    s += f'<path d="M130,400 L130,490 M270,400 L270,490" fill="none"/><path d="M110,190 L110,330 L290,330 L290,190" fill="none"/>'
    s += f'<rect x="100" y="330" width="200" height="30" rx="4" fill="{"#c98f56" if lit else "#232a52"}"/>'
    s += f'<path d="M110,360 L110,490 M290,360 L290,490" fill="none"/></g>'
    if lit:
        s += f'<path d="M150,330 C130,260 150,215 200,205 C250,215 275,260 255,330Z" fill="#4aa3df" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
        s += f'<path d="M180,215 C175,170 225,170 220,215" fill="none" stroke="{INK}" stroke-width="6"/><rect x="170" y="255" width="60" height="38" rx="6" fill="#2d7fb8" stroke="{INK}" stroke-width="4"/>'
    else:
        s += '<path d="M150,330 C130,260 150,215 200,205 C250,215 275,260 255,330Z" fill="#0d1030"/><path d="M180,215 C175,170 225,170 220,215" fill="none" stroke="#0d1030" stroke-width="8"/>'
    return s
b = clip('pa', '<rect x="0" y="70" width="400" height="520"/>', tsvg(0, 70, chair_bag(False))) + clip('pb', '<rect x="400" y="70" width="400" height="520"/>', tsvg(400, 70, chair_bag(True)))
b += f'<line x1="400" y1="70" x2="400" y2="590" stroke="{INK}" stroke-width="6"/>'
b += f'<text x="200" y="112" text-anchor="middle" style="font:700 26px sans-serif;fill:#e8ecff">In the dark</text>' + T(600, 112, 'With the lamp on', 't')
put(U, 'spot.4', b + title('What is on the chair?'))

# =============== sci.sky.history-of-astronomy.L4 spot.7 : half Moon over rooftops, morning ===============
def roofs(col, y0=470):
    s = f'<rect y="{y0}" width="800" height="{600 - y0}" fill="{col}"/>'
    for x, w, h in ((0, 120, 40), (120, 90, 80), (210, 130, 30), (340, 100, 70), (440, 140, 45), (580, 90, 95), (670, 130, 55)):
        s += f'<rect class="o" x="{x}" y="{y0 - h}" width="{w}" height="{h + 4}" fill="{col}"/>'
    s += f'<rect class="o" x="150" y="{y0 - 80 - 24}" width="34" height="26" fill="#4a89c2"/><rect class="o" x="600" y="{y0 - 95 - 22}" width="34" height="22" fill="#4a89c2"/><path class="o n" d="M370,{y0 - 70} v-26 M360,{y0 - 96} h20" />'
    return s
b = f'<defs><linearGradient id="mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb7e6"/><stop offset="1" stop-color="#f6e3c4"/></linearGradient></defs><rect width="800" height="600" fill="url(#mg)"/>'
b += f'<circle cx="440" cy="190" r="78" fill="#a9cde8" stroke="#8aa9c4" stroke-width="3"/>' + clip('hm', '<circle cx="440" cy="190" r="78"/>', '<rect x="360" y="110" width="80" height="160" fill="#fffaf0"/>')
b += f'<circle cx="440" cy="190" r="78" fill="none" stroke="#c9d8e6" stroke-width="3"/>' + roofs('#8a8fa6')
put('sci.sky.history-astronomy.L4' if False else 'sci.sky.history-of-astronomy.L4', 'spot.7', b + title('A pale half Moon in the morning') + T(400, 570, 'daytime sky, rooftops below', 's'))

# =============== sci.sky.solar-system.L3 spot.1 : bright dot among faint stars above flats ===============
U = 'sci.sky.solar-system.L3'
b = f'<rect width="800" height="600" fill="#1f2a5c"/>'
r = random.Random(12)
for _ in range(70): b += f'<circle cx="{r.uniform(10, 790):.0f}" cy="{r.uniform(70, 360):.0f}" r="{r.uniform(1.2, 2.6):.1f}" fill="#d9defa" opacity=".75"/>'
b += circ(520, 150, 13, '#fffbe0', 2) + f'<circle cx="520" cy="150" r="26" fill="#fffbe0" opacity=".25"/>'
b += f'<rect y="440" width="800" height="160" fill="#10153a"/>'
for x, w, h in ((60, 220, 300), (330, 180, 240), (560, 200, 280)):
    b += f'<rect x="{x}" y="{600 - h}" width="{w}" height="{h}" fill="#2a3158" stroke="#0d1030" stroke-width="4"/>'
    for yy in range(600 - h + 24, 585, 46):
        for xx in range(x + 20, x + w - 30, 42): b += f'<rect x="{xx}" y="{yy}" width="22" height="26" fill="{"#f6c744" if r.random() < .4 else "#171c40"}"/>'
put(U, 'spot.1', b + f'<text x="400" y="44" text-anchor="middle" class="t" style="fill:#fff6e0;stroke:#1f2a5c">A bright dot among faint stars</text>' + f'<text x="640" y="190" text-anchor="middle" class="s" style="fill:#fff6e0;stroke:#1f2a5c">brightest dot</text>')

# =============== sci.sound.sources-of-sound.L3 spot.2 : pressure cooker, whistle lifting ===============
U = 'sci.sound.sources-of-sound.L3'
b = R(160, 440, 480, 40, '#3a4058', 6) + R(210, 425, 380, 18, '#6a7290', 4)
for k in range(5): b += P(f'M{250 + k * 75},440 q-10,-25 0,-32 q10,7 0,32Z', '#f28c28')
b += P('M230,230 Q230,200 260,200 L540,200 Q570,200 570,230 L570,410 Q570,430 550,430 L250,430 Q230,430 230,410Z', STEEL) + R(215, 188, 370, 30, '#98a4b6', 8)
b += R(585, 262, 90, 24, '#3a4058', 8) + R(125, 262, 90, 24, '#3a4058', 8) + R(386, 140, 28, 50, '#5a6380', 4)
b += R(375, 98, 50, 22, '#3a4058', 5) + L([(400, 120), (400, 140)], 5)  # whistle lifted off
b += R(255, 235, 14, 160, W, 6, 'opacity=".5"')
for k, (x, y) in enumerate(((330, 80), (460, 70), (420, 40), (350, 40))): b += f'<path class="o n" d="M{x},{y + 20} q-12,-10 0,-20 q12,-10 0,-20" style="stroke-width:4;stroke:#9fb4c8"/>'
b = floor(470, '#e6d8b8') + tsvg(48, 66, b, .88) + T(660, 170, 'whistle', 's') + arr(640, 178, 440, 168) + T(400, 530, 'steam pushes the whistle up, and it sings', 's')
put(U, 'spot.2', b + title('A pressure cooker on the stove'))

# =============== sci.space-time.dimensions.L4 spot.3 : train timetable ===============
U = 'sci.space-time.dimensions.L4'
b = R(100, 90, 600, 440, '#1f3d6b', 12) + R(100, 90, 600, 60, '#2a559a', 12)
b += f'<text x="400" y="130" text-anchor="middle" style="font:700 30px sans-serif;fill:#fff6e0">TRAIN TIMETABLE</text>'
for x in (330, 500): b += L([(x, 150), (x, 530)], 3, '#8fb0e0')
b += T(215, 190, 'Station', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f3d6b"') + T(415, 190, 'Arrives', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f3d6b"') + T(600, 190, 'Leaves', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f3d6b"')
for k, (st, a_, d_) in enumerate((('Station A', '--', '06:10'), ('Station B', '07:05', '07:08'), ('Station C', '08:20', '08:22'), ('Station D', '09:40', '09:45'), ('Station E', '10:30', '--'))):
    y = 250 + k * 56
    b += L([(100, y - 28), (700, y - 28)], 2, '#8fb0e0')
    for x, v in ((215, st), (415, a_), (600, d_)): b += f'<text x="{x}" y="{y + 8}" text-anchor="middle" style="font:600 24px sans-serif;fill:#fff6e0">{v}</text>'
put(U, 'spot.3', b + title('A timetable: places and times') + T(400, 568, 'an example: each row pairs a place with a time', 's'))

# =============== sci.states.liquids-up-close.L5 ch1.1 : plastic-covered ramp with a drop ===============
U = 'sci.states.liquids-up-close.L5'
b = floor(480, '#e6d8b8')
b += R(70, 330, 130, 150, '#a9743f', 3) + R(70, 380, 130, 3, INK) + R(70, 430, 130, 3, INK)
b += f'<polygon points="130,330 680,470 680,488 130,348" fill="#d9c08a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<polygon points="126,320 686,462 686,478 126,336" fill="#bfe3f5" fill-opacity=".6" stroke="#4a89c2" stroke-width="3" stroke-linejoin="round"/>'
b += f'<g transform="translate(400 392) rotate(14)"><path class="o" d="M-34,0 C-34,-30 34,-30 34,0 C34,18 -34,18 -34,0Z" fill="#6ec6ef"/><path d="M-18,-8 q6,-8 16,-8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
b += arr(480, 300, 580, 345) + T(300, 540, 'card ramp, covered in plastic', 's') + T(430, 270, 'the drop runs down', 's', 'start')
put(U, 'setup.ch1.1', b + title('The drop slides down the plastic'))

# =============== sci.states.solids-liquids-gases.L4 ch1.0 : flour cone with a pebble house ===============
U = 'sci.states.solids-liquids-gases.L4'
b = floor(440, '#e6d8b8') + P('M60,430 L740,430 L710,480 L90,480Z', '#a9b0bc') + P('M80,420 L720,420 L700,450 L100,450Z', '#c9ced8')
b += P('M170,432 C260,420 330,320 350,250 C360,225 440,225 450,250 C470,320 540,420 630,432Z', '#fffdf4')
# pebble house
for x, y in ((372, 236), (400, 236), (428, 236), (372, 210), (428, 210)): b += el(x, y, 17, 14, '#8a7f72')
for x, y in ((386, 184), (414, 184), (400, 160)): b += el(x, y, 17, 14, '#a89c8c')
b += el(400, 210, 13, 11, '#4a4a58')
put(U, 'setup.ch1.0', b + title('A balloon with a load, on a thread') + T(400, 560, 'balloon taped under a straw; two coins taped on', 's'))

# =============== sci.motion.physics-of-sport.L5 spot.2 : sole of a sports shoe ===============
U = 'sci.motion.physics-of-sport.L5'
sole = ('M310,70 C250,70 215,125 220,205 C225,290 255,350 245,430 C240,500 270,545 330,545 C395,545 420,500 410,440 '
        'C400,370 450,320 465,240 C480,150 440,70 380,70Z')
b = P(sole, '#3d4666', 'style="stroke-width:6"') + clip('sh', P(sole), '')
r = random.Random(5)
studs = [(285, 120), (335, 105), (385, 120), (430, 150), (260, 165), (310, 160), (360, 160), (410, 195), (265, 220), (315, 215), (365, 215), (430, 245), (300, 380), (345, 395), (385, 410), (305, 440), (350, 455), (390, 470), (320, 500), (370, 510), (270, 400), (275, 460)]
for x, y in studs: b += el(x, y, 16, 13, '#f6c744')
b += L([(240, 285), (440, 285)], 5, '#2a3150') + L([(235, 335), (400, 345)], 5, '#2a3150') + L([(330, 250), (340, 540)], 4, '#2a3150')
b += clip('sh2', P(sole), ''.join(el(x, y, 17, 14, '#f6c744') for x, y in studs) + ''.join(f'<line x1="{x}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#2a3150" stroke-width="5"/>' for x, y1, x2, y2 in ()))
b += T(620, 200, 'studs', 't') + arr(560, 215, 440, 150) + T(620, 400, 'grooves', 't') + arr(560, 380, 420, 340)
put(U, 'spot.2', b + title('Under a sports shoe') + T(400, 585, 'studs and grooves bite into the ground', 's'))

# =============== sci.motion.swings-and-pendulums.L5 p1.1 : table, five lengths, five times ===============
U = 'sci.motion.swings-and-pendulums.L5'
b = R(160, 100, 480, 400, W, 6) + R(160, 100, 480, 64, '#e7edf7', 6) + L([(400, 100), (400, 500)], 3)
b += T(280, 142, 'Length (cm)') + T(520, 142, 'Time for 20 swings (s)', 's')
for k in range(6): b += L([(160, 164 + k * 67.2), (640, 164 + k * 67.2)], 3 if k else 4)
for k, v in enumerate((20, 40, 60, 80, 100)):
    y = 164 + 33.6 + k * 67.2
    b += T(280, y + 7, str(v), 's') + L([(450, y + 14), (590, y + 14)], 2, '#8a93a6', '3 7')
b += tsvg(700, 380, R(-12, -80, 24, 150, YEL, 4) + f'<polygon points="-12,70 12,70 0,100" fill="#f0d2a8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><polygon points="-4,88 4,88 0,100" fill="{INK}"/>' + R(-12, -102, 24, 22, '#f2a0b0', 4), 1, 30)
put(U, 'setup.p1.1', b + title('Five lengths, five times') + T(400, 555, 'an example: your own times go in the blanks', 's'))

# =============== sci.planet-earth.rocks.L4 spot.0 : granite grains magnified ===============
U = 'sci.planet-earth.rocks.L4'
b = f'<rect width="800" height="600" fill="#f0e6cf"/>' + R(60, 330, 250, 130, '#a8a39a', 6)
rr = random.Random(4)
for _ in range(110): b += circ(rr.uniform(70, 300), rr.uniform(340, 450), rr.uniform(2, 4), rr.choice(['#2b2b32', '#e8c4b0', '#ecebe6']), 0.01)
b += R(60, 460, 250, 24, '#6a655d', 4) + T(185, 520, 'granite counter', 's')
cx, cy, Rr = 560, 300, 210
rr = random.Random(9)
cells = ''
cols = (('#d9d9d2', 'a'), ('#e8a99a', 'b'), ('#2b2b32', 'c'))
for gy in range(-5, 6):
    for gx in range(-5, 6):
        x = cx + gx * 56 + rr.uniform(-18, 18) + (gy % 2) * 28; y = cy + gy * 56 + rr.uniform(-18, 18)
        n = 7; ps = [(x + math.cos(2 * math.pi * i / n + rr.uniform(-.2, .2)) * rr.uniform(34, 52), y + math.sin(2 * math.pi * i / n + rr.uniform(-.2, .2)) * rr.uniform(30, 48)) for i in range(n)]
        c = rr.choices(['#d9d9d2', '#e8a99a', '#2b2b32'], weights=[4, 4, 2])[0]
        cells += poly(ps, c)
b += clip('mag', f'<circle cx="{cx}" cy="{cy}" r="{Rr}"/>', f'<rect x="{cx - Rr}" y="{cy - Rr}" width="{2 * Rr}" height="{2 * Rr}" fill="#d9d9d2"/>' + cells)
b += circ(cx, cy, Rr, 'none', 8)
b += L([(310, 390), (cx - Rr + 8, cy + 40)], 3, INK, '8 6') + L([(310, 340), (cx - Rr + 30, cy - 60)], 3, INK, '8 6')
b += circ(420, 580, 11, '#d9d9d2', 3) + T(440, 588, 'clear grey', 's', 'start') + circ(570, 580, 11, '#e8a99a', 3) + T(590, 588, 'pink', 's', 'start') + circ(660, 580, 11, '#2b2b32', 3) + T(680, 588, 'black', 's', 'start')
put(U, 'spot.0', b + title('Granite, magnified') + T(560, 548, 'three kinds of grain, locked together', 's'))

# =============== sci.planet-earth.rocks.L4 spot.4 : spoon, pressure cooker, copper wire ===============
b = floor(450, '#e6d8b8')
# spoon
b += P('M100,140 Q100,110 125,110 Q150,110 150,140 Q150,190 135,215 L130,420 Q128,430 120,430 Q112,430 110,420 L115,215 Q100,190 100,140Z', STEEL)
b += el(125, 150, 18, 28, '#dde4ee')
# cooker
b += P('M250,230 Q250,200 280,200 L520,200 Q550,200 550,230 L550,430 Q550,450 530,450 L270,450 Q250,450 250,430Z', STEEL) + R(240, 190, 320, 28, '#98a4b6', 8)
b += R(560, 260, 60, 22, '#3a4058', 8) + R(180, 260, 70, 22, '#3a4058', 8) + R(385, 160, 30, 34, '#5a6380', 5) + circ(400, 154, 12, '#3a4058')
b += R(270, 245, 14, 175, W, 6, 'opacity=".5"')
# copper wire coil
for k in range(7): b += f'<ellipse cx="700" cy="{300 + k * 18}" rx="48" ry="22" fill="none" style="stroke:{INK};stroke-width:16"/>'
for k in range(7): b += f'<ellipse cx="700" cy="{300 + k * 18}" rx="48" ry="22" fill="none" stroke="#d0763a" stroke-width="9"/>'
b += L([(742, 408), (775, 440)], 15, INK) + L([(742, 408), (775, 440)], 9, '#d0763a')
put('sci.planet-earth.rocks.L4', 'spot.4', b + title('Metals in the kitchen and the wire') + T(125, 500, 'steel spoon', 's') + T(400, 500, 'pressure cooker', 's') + T(700, 500, 'copper wire', 's'))

# =============== sci.seeds-and-life-cycles.seed-dispersal.L3 spot.3 : coconut cart ===============
heap = ''.join(coconut(300 + (k % 6) * 40 + (k // 6) * 20, 392 - (k // 6) * 32, k % 3 != 0) for k in range(15))
b = floor(470) + cart(400, 430, heap)
b += L([(555, 410), (555, 190)], 8, '#7a5a3a') + R(480, 100, 150, 90, CREAM, 8) + T(555, 152, 'COCONUT', 's')
put('sci.seeds-and-life-cycles.seed-dispersal.L3', 'spot.3', b + title('A coconut seller\'s cart') + T(400, 575, 'green and brown coconuts', 's'))

# =============== sci.senses.more-senses.L5 ch1.1 : bright round patch with a ruler ===============
b = f'<rect width="800" height="600" fill="#e6dccb"/>' + floor(500, '#c9bca4')
b += f'<circle cx="320" cy="270" r="170" fill="#fff6c0" opacity=".5"/><circle cx="320" cy="270" r="120" fill="#fffbe0" stroke="#e8c94a" stroke-width="5"/>'
rl = R(520, 100, 70, 380, '#f2d37a', 4)
for k in range(0, 38): b += f'<line x1="520" y1="{100 + k * 10}" x2="{520 + (30 if k % 5 == 0 else 16)}" y2="{100 + k * 10}" stroke="{INK}" stroke-width="2.5"/>'
b += rl + ''.join(f'<line x1="520" y1="{100 + k * 10}" x2="{520 + (30 if k % 5 == 0 else 16)}" y2="{100 + k * 10}" stroke="{INK}" stroke-width="2.5"/>' for k in range(0, 38))
b += L([(320, 150), (520, 150)], 3, INK, '8 6') + L([(320, 390), (520, 390)], 3, INK, '8 6') + arr(470, 270, 470, 152) + arr(470, 270, 470, 388)
b += T(440, 270, '', 's') + T(220, 470, 'bright patch on the wall', 's') + T(555, 520, 'ruler', 's')
put('sci.senses.more-senses.L5', 'setup.ch1.1', b + title('Measure the height of the bright spot'))

# =============== sci.senses.perception.L5 spot.4 : bag on a chair, dark then lit ===============
U = 'sci.senses.perception.L5'
def chair_bag(lit):
    wall, flo = ('#e9dcc0', '#cdbd9c') if lit else ('#1b2040', '#14183a')
    s = f'<rect width="400" height="520" fill="{wall}"/><rect y="400" width="400" height="120" fill="{flo}"/>'
    ink = INK if lit else '#6a7290'
    s += f'<g stroke="{ink}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">'
    s += f'<path d="M130,400 L130,490 M270,400 L270,490" fill="none"/><path d="M110,190 L110,330 L290,330 L290,190" fill="none"/>'
    s += f'<rect x="100" y="330" width="200" height="30" rx="4" fill="{"#c98f56" if lit else "#232a52"}"/>'
    s += f'<path d="M110,360 L110,490 M290,360 L290,490" fill="none"/></g>'
    if lit:
        s += f'<path d="M150,330 C130,260 150,215 200,205 C250,215 275,260 255,330Z" fill="#4aa3df" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
        s += f'<path d="M180,215 C175,170 225,170 220,215" fill="none" stroke="{INK}" stroke-width="6"/><rect x="170" y="255" width="60" height="38" rx="6" fill="#2d7fb8" stroke="{INK}" stroke-width="4"/>'
    else:
        s += '<path d="M150,330 C130,260 150,215 200,205 C250,215 275,260 255,330Z" fill="#0d1030"/><path d="M180,215 C175,170 225,170 220,215" fill="none" stroke="#0d1030" stroke-width="8"/>'
    return s
b = clip('pa', '<rect x="0" y="70" width="400" height="520"/>', tsvg(0, 70, chair_bag(False))) + clip('pb', '<rect x="400" y="70" width="400" height="520"/>', tsvg(400, 70, chair_bag(True)))
b += f'<line x1="400" y1="70" x2="400" y2="590" stroke="{INK}" stroke-width="6"/>'
b += f'<text x="200" y="112" text-anchor="middle" style="font:700 26px sans-serif;fill:#e8ecff">In the dark</text>' + T(600, 112, 'With the lamp on', 't')
put(U, 'spot.4', b + title('What is on the chair?'))

# =============== sci.sky.history-of-astronomy.L4 spot.7 : half Moon over rooftops, morning ===============
def roofs(col, y0=470):
    s = f'<rect y="{y0}" width="800" height="{600 - y0}" fill="{col}"/>'
    for x, w, h in ((0, 120, 40), (120, 90, 80), (210, 130, 30), (340, 100, 70), (440, 140, 45), (580, 90, 95), (670, 130, 55)):
        s += f'<rect class="o" x="{x}" y="{y0 - h}" width="{w}" height="{h + 4}" fill="{col}"/>'
    s += f'<rect class="o" x="150" y="{y0 - 80 - 24}" width="34" height="26" fill="#4a89c2"/><rect class="o" x="600" y="{y0 - 95 - 22}" width="34" height="22" fill="#4a89c2"/><path class="o n" d="M370,{y0 - 70} v-26 M360,{y0 - 96} h20" />'
    return s
b = f'<defs><linearGradient id="mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb7e6"/><stop offset="1" stop-color="#f6e3c4"/></linearGradient></defs><rect width="800" height="600" fill="url(#mg)"/>'
b += f'<circle cx="440" cy="190" r="78" fill="#a9cde8" stroke="#8aa9c4" stroke-width="3"/>' + clip('hm', '<circle cx="440" cy="190" r="78"/>', '<rect x="360" y="110" width="80" height="160" fill="#fffaf0"/>')
b += f'<circle cx="440" cy="190" r="78" fill="none" stroke="#c9d8e6" stroke-width="3"/>' + roofs('#8a8fa6')
put('sci.sky.history-astronomy.L4' if False else 'sci.sky.history-of-astronomy.L4', 'spot.7', b + title('A pale half Moon in the morning') + T(400, 570, 'daytime sky, rooftops below', 's'))

# =============== sci.sky.solar-system.L3 spot.1 : bright dot among faint stars above flats ===============
U = 'sci.sky.solar-system.L3'
b = f'<rect width="800" height="600" fill="#1f2a5c"/>'
r = random.Random(12)
for _ in range(70): b += f'<circle cx="{r.uniform(10, 790):.0f}" cy="{r.uniform(70, 360):.0f}" r="{r.uniform(1.2, 2.6):.1f}" fill="#d9defa" opacity=".75"/>'
b += circ(520, 150, 13, '#fffbe0', 2) + f'<circle cx="520" cy="150" r="26" fill="#fffbe0" opacity=".25"/>'
b += f'<rect y="440" width="800" height="160" fill="#10153a"/>'
for x, w, h in ((60, 220, 300), (330, 180, 240), (560, 200, 280)):
    b += f'<rect x="{x}" y="{600 - h}" width="{w}" height="{h}" fill="#2a3158" stroke="#0d1030" stroke-width="4"/>'
    for yy in range(600 - h + 24, 585, 46):
        for xx in range(x + 20, x + w - 30, 42): b += f'<rect x="{xx}" y="{yy}" width="22" height="26" fill="{"#f6c744" if r.random() < .4 else "#171c40"}"/>'
put(U, 'spot.1', b + f'<text x="400" y="44" text-anchor="middle" class="t" style="fill:#fff6e0;stroke:#1f2a5c">A bright dot among faint stars</text>' + f'<text x="640" y="190" text-anchor="middle" class="s" style="fill:#fff6e0;stroke:#1f2a5c">brightest dot</text>')

# =============== sci.sound.sources-of-sound.L3 spot.2 : pressure cooker, whistle lifting ===============
U = 'sci.sound.sources-of-sound.L3'
b = R(160, 440, 480, 40, '#3a4058', 6) + R(210, 425, 380, 18, '#6a7290', 4)
for k in range(5): b += P(f'M{250 + k * 75},440 q-10,-25 0,-32 q10,7 0,32Z', '#f28c28')
b += P('M230,230 Q230,200 260,200 L540,200 Q570,200 570,230 L570,410 Q570,430 550,430 L250,430 Q230,430 230,410Z', STEEL) + R(215, 188, 370, 30, '#98a4b6', 8)
b += R(585, 262, 90, 24, '#3a4058', 8) + R(125, 262, 90, 24, '#3a4058', 8) + R(386, 140, 28, 50, '#5a6380', 4)
b += R(375, 98, 50, 22, '#3a4058', 5) + L([(400, 120), (400, 140)], 5)  # whistle lifted off
b += R(255, 235, 14, 160, W, 6, 'opacity=".5"')
for k, (x, y) in enumerate(((330, 80), (460, 70), (420, 40), (350, 40))): b += f'<path class="o n" d="M{x},{y + 20} q-12,-10 0,-20 q12,-10 0,-20" style="stroke-width:4;stroke:#9fb4c8"/>'
b = floor(470, '#e6d8b8') + tsvg(48, 66, b, .88) + T(660, 170, 'whistle', 's') + arr(640, 178, 440, 168) + T(400, 530, 'steam pushes the whistle up, and it sings', 's')
put(U, 'spot.2', b + title('A pressure cooker on the stove'))

# =============== sci.space-time.dimensions.L4 spot.3 : train timetable ===============
U = 'sci.space-time.dimensions.L4'
b = R(100, 90, 600, 440, '#1f3d6b', 12) + R(100, 90, 600, 60, '#2a559a', 12)
b += f'<text x="400" y="130" text-anchor="middle" style="font:700 30px sans-serif;fill:#fff6e0">TRAIN TIMETABLE</text>'
for x in (330, 500): b += L([(x, 150), (x, 530)], 3, '#8fb0e0')
b += T(215, 190, 'Station', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f3d6b"') + T(415, 190, 'Arrives', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f3d6b"') + T(600, 190, 'Leaves', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f3d6b"')
for k, (st, a_, d_) in enumerate((('Station A', '--', '06:10'), ('Station B', '07:05', '07:08'), ('Station C', '08:20', '08:22'), ('Station D', '09:40', '09:45'), ('Station E', '10:30', '--'))):
    y = 250 + k * 56
    b += L([(100, y - 28), (700, y - 28)], 2, '#8fb0e0')
    for x, v in ((215, st), (415, a_), (600, d_)): b += f'<text x="{x}" y="{y + 8}" text-anchor="middle" style="font:600 24px sans-serif;fill:#fff6e0">{v}</text>'
put(U, 'spot.3', b + title('A timetable: places and times') + T(400, 568, 'an example: each row pairs a place with a time', 's'))

# =============== sci.states.liquids-up-close.L5 ch1.1 : plastic-covered ramp with a drop ===============
U = 'sci.states.liquids-up-close.L5'
b = floor(480, '#e6d8b8')
b += R(70, 330, 130, 150, '#a9743f', 3) + R(70, 380, 130, 3, INK) + R(70, 430, 130, 3, INK)
b += f'<polygon points="130,330 680,470 680,488 130,348" fill="#d9c08a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<polygon points="126,320 686,462 686,478 126,336" fill="#bfe3f5" fill-opacity=".6" stroke="#4a89c2" stroke-width="3" stroke-linejoin="round"/>'
b += f'<g transform="translate(400 392) rotate(14)"><path class="o" d="M-34,0 C-34,-30 34,-30 34,0 C34,18 -34,18 -34,0Z" fill="#6ec6ef"/><path d="M-18,-8 q6,-8 16,-8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
b += arr(480, 300, 580, 345) + T(300, 540, 'card ramp, covered in plastic', 's') + T(430, 270, 'the drop runs down', 's', 'start')
put(U, 'setup.ch1.1', b + title('The drop slides down the plastic'))

# =============== sci.states.solids-liquids-gases.L4 ch1.0 : flour cone with a pebble house ===============
U = 'sci.states.solids-liquids-gases.L4'
b = floor(440, '#e6d8b8') + P('M60,430 L740,430 L710,480 L90,480Z', '#a9b0bc') + P('M80,420 L720,420 L700,450 L100,450Z', '#c9ced8')
b += P('M170,432 C260,420 330,320 350,250 C360,225 440,225 450,250 C470,320 540,420 630,432Z', '#fffdf4')
# pebble house
peb = lambda x, y, w, h, c: el(x, y, w, h, c)
for x, y in ((372, 196), (404, 196), (372, 172), (404, 172), (356, 196), (420, 196)): b += peb(x, y, 17, 14, '#8a7f72')
for x, y, c in ((372, 150, '#a89c8c'), (404, 150, '#a89c8c'), (388, 130, '#7a6f62'), (388, 112, '#8a7f72')): b += peb(x, y, 16, 13, c)
put(U, 'setup.ch1.0', b + title('A hill of flour with a pebble house') + T(400, 550, 'on a tray with a rim', 's'))

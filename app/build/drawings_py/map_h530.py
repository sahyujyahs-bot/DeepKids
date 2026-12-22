"""Code-drawn set-up and spot pictures (batch h530): single objects, simple tools, set-ups and plans in the flat house look.
python3 app/build/drawings_py/map_h530.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK

W, CREAM, RED, ORG, YEL, BLUE, GREEN = '#ffffff', '#fff6e0', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
STEEL, STEEL2, WOOD, WOOD2, SKY, DK = '#c9d1d9', '#e4e9ee', '#c9955c', '#e0b57e', '#bfe3f5', '#3b4a7a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def A(extra): return ' '.join(f'{k}="{v}"' for k, v in extra.items())
def R(x, y, w, h, f, rx=0, sw=None, op=None):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"' + (f' style="stroke-width:{sw}"' if sw else '') + (f' fill-opacity="{op}"' if op else '') + '/>'
def C(x, y, r, f, sw=None):
    return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}"' + (f' style="stroke-width:{sw}"' if sw else '') + '/>'
def E(x, y, rx, ry, f, rot=0, sw=None):
    return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})"' + (f' style="stroke-width:{sw}"' if sw else '') + '/>'
def P(ps, f, sw=None):
    return f'<polygon class="o" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{f}"' + (f' style="stroke-width:{sw}"' if sw else '') + '/>'
def PA(d, f='none', sw=None, col=None, dash=None):
    st = (f'stroke-width:{sw};' if sw else '') + (f'stroke:{col};' if col else '')
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def L(x1, y1, x2, y2, sw=4, col=INK, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def AR(x1, y1, x2, y2, col=INK, sw=5):
    a = math.atan2(y2 - y1, x2 - x1); n = 16
    return (L(x1, y1, x2 - n * .6 * math.cos(a), y2 - n * .6 * math.sin(a), sw, col) +
            f'<polygon points="{x2},{y2} {x2 - n * math.cos(a - .45):.1f},{y2 - n * math.sin(a - .45):.1f} {x2 - n * math.cos(a + .45):.1f},{y2 - n * math.sin(a + .45):.1f}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
def title(s): return T(400, 44, s, 't')
def table(y=470, col=WOOD2, x=0, w=800):
    return R(x - 10, y, w + 20, 600 - y + 10, col, 0) + L(x, y + 14, x + w, y + 14, 2.5, '#a8743c')
def wall(): return R(-10, -10, 820, 480, '#f3e6c8', 0, 0.01) .replace('stroke-width:0.01', 'stroke-width:0')
def tile(x, y, w, h, f):  # card/paper with no outline weight change
    return R(x, y, w, h, f, 6)
def paper(x, y, w, h, extra=''):
    return R(x + 6, y + 8, w, h, '#d9ceb0', 4, 0) + R(x, y, w, h, W, 4) + extra
def steel_katori(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + PA('M-70,-30 L70,-30 C66,20 40,40 0,40 C-40,40 -66,20 -70,-30Z', STEEL) + E(0, -30, 70, 14, STEEL2) + '</g>'
def clock(cx, cy, r, h=3, m=0):
    s = C(cx, cy, r, W)
    for k in range(12):
        a = k * math.pi / 6; s += L(cx + (r - 9) * math.sin(a), cy - (r - 9) * math.cos(a), cx + (r - 3) * math.sin(a), cy - (r - 3) * math.cos(a), 3)
    ah, am = (h % 12 + m / 60) * math.pi / 6, m * math.pi / 30
    return s + L(cx, cy, cx + r * .5 * math.sin(ah), cy - r * .5 * math.cos(ah), 6) + L(cx, cy, cx + r * .78 * math.sin(am), cy - r * .78 * math.cos(am), 4) + C(cx, cy, 4, INK)
def bin_(x, y, w, h, body, lid):
    return PA(f'M{x},{y} L{x + w},{y} L{x + w - 10},{y + h} L{x + 10},{y + h}Z', body) + R(x - 6, y - 16, w + 12, 18, lid, 5)
def grid_lines(x, y, w, h, n, m, sw=3):
    s = ''
    for i in range(1, n): s += L(x + w * i / n, y, x + w * i / n, y + h, sw)
    for j in range(1, m): s += L(x, y + h * j / m, x + w, y + h * j / m, sw)
    return s

# ---------- quantum.L5 a2.0: coin spinning above a steel plate ----------
b = table(400)
b += E(400, 430, 230, 40, STEEL) + E(400, 424, 190, 28, STEEL2)
b += E(400, 200, 62, 50, '#e8c46a', -20) + E(400, 196, 56, 44, '#f6dc8a', -20) + C(400, 196, 6, '#e8c46a', 3)
b += PA('M300,150 C330,110 370,100 410,100', 'none', 3, '#8a8fa8', '10 9') + PA('M300,255 C330,290 380,305 430,300', 'none', 3, '#8a8fa8', '10 9')
b += L(400, 255, 400, 380, 3, '#8a8fa8', '4 10')
b += T(400, 520, 'A coin spins in the air above a steel plate', 's') + T(400, 345, 'plate', 's').replace('x="400"', 'x="640"').replace('y="345"', 'y="390"')
put('sci.the-very-small.quantum.L5', 'setup.a2.0', b + title('Spinning coin and steel plate'))

# ---------- waves-of-matter p1.2: notebook page with four boxes ----------
b = paper(130, 70, 540, 490)
for i in range(8): b += L(160, 120 + i * 0 + 0, 160, 120, 0)
b += R(110, 70, 28, 490, '#e8593b', 0, 0) if False else ''
for k in range(7): b += C(145, 100 + k * 70, 7, '#d9ceb0', 2.5)
b += T(400, 110, 'My four explanations', 't')
for i, (x, y) in enumerate([(190, 150), (410, 150), (190, 350), (410, 350)]):
    b += R(x, y, 200, 170, '#fffbe8', 8) + T(x + 20, y + 34, str(i + 1), 't', 'start')
    for k in range(3): b += L(x + 20, y + 78 + k * 28, x + 180, y + 78 + k * 28, 2.5, '#b9b4a6')
put('sci.the-very-small.waves-of-matter.L5', 'setup.p1.2', b)

# ---------- waste reduce-reuse-recycle p1.1: bar graph + five-box plan ----------
b = R(40, 80, 440, 450, W, 8)
b += L(90, 130, 90, 470, 5) + L(90, 470, 450, 470, 5)
for i, hh in enumerate([220, 150, 260, 110, 190, 90, 170]):
    x = 108 + i * 48; b += R(x, 470 - hh, 34, hh, [BLUE, GREEN, ORG, BLUE, GREEN, ORG, BLUE][i], 3)
    b += T(x + 17, 500, str(i + 1), 's')
b += T(270, 112, 'Waste each day', 's')
b += T(610, 112, 'My plan', 's')
for i in range(5):
    y = 135 + i * 78; b += R(520, y, 240, 62, '#fffbe8', 8) + C(550, y + 31, 15, YEL, 3) + T(550, y + 39, str(i + 1), 's') + L(580, y + 31, 740, y + 31, 2.5, '#b9b4a6')
put('sci.waste.reduce-reuse-recycle.L4', 'setup.p1.1', b + title('Seven days of waste, and a plan'))

# ---------- sorting-waste spot.3: coloured hospital bins ----------
b = R(0, 380, 800, 220, '#d8d2c0', 0) + L(0, 380, 800, 380, 3)
def hosp(x, col, sym):
    s = bin_(x, 190, 140, 190, col, col) + R(x + 20, 240, 100, 90, W, 8)
    return s + sym(x + 70, 285)
def biohaz(cx, cy):
    s = ''
    for k in range(3):
        a = k * 2 * math.pi / 3 - math.pi / 2
        s += C(cx + 17 * math.cos(a), cy + 17 * math.sin(a), 13, 'none', 4)
    return s + C(cx, cy, 5, INK, 2)
def sharp(cx, cy): return P([(cx - 5, cy - 32), (cx + 5, cy - 32), (cx + 3, cy + 18), (cx, cy + 32), (cx - 3, cy + 18)], STEEL, 3)
def bagsym(cx, cy): return PA(f'M{cx - 24},{cy - 24} L{cx + 24},{cy - 24} L{cx + 30},{cy + 26} L{cx - 30},{cy + 26}Z', '#f4f4f4', 3) + L(cx - 12, cy - 24, cx - 12, cy - 34, 3) + L(cx + 12, cy - 24, cx + 12, cy - 34, 3)
def glass(cx, cy): return PA(f'M{cx - 10},{cy - 30} L{cx + 10},{cy - 30} L{cx + 10},{cy - 14} L{cx + 22},{cy + 4} L{cx + 22},{cy + 28} L{cx - 22},{cy + 28} L{cx - 22},{cy + 4} L{cx - 10},{cy - 14}Z', '#cfe9f6', 3)
b += hosp(55, '#f6d23a', biohaz) + hosp(235, '#e8593b', bagsym) + hosp(415, '#f2f2f2', sharp) + hosp(595, '#4aa3df', glass)
b += T(125, 430, 'Yellow', 's') + T(305, 430, 'Red', 's') + T(485, 430, 'White', 's') + T(665, 430, 'Blue', 's')
put('sci.waste.sorting-waste.L3', 'spot.3', b + title('Hospital waste bins, one colour for each kind'))

# ---------- water meter ----------
b = R(-10, 380, 820, 30, '#8a8fa8', 0) if False else ''
b += R(0, 260, 190, 80, '#b8c0c8', 6) + R(610, 260, 190, 80, '#b8c0c8', 6) + R(170, 248, 30, 104, '#9aa3ad', 5) + R(600, 248, 30, 104, '#9aa3ad', 5)
b += C(400, 300, 190, '#d6a24a', 5) + C(400, 300, 165, '#e8bf6a') + C(400, 300, 142, W, 4)
b += R(300, 215, 200, 50, '#1f2440', 6)
for i, d in enumerate('01482'): b += R(310 + i * 38, 222, 32, 36, W, 3, 2.5) + T(326 + i * 38, 252, d, 's')
b += R(310 + 5 * 38 - 0, 222, 0, 0, W) if False else ''
b += T(400, 310, 'm³', 's')
sub = C(400, 372, 46, W, 3)
for k in range(10):
    a = k * math.pi / 5; sub += L(400 + 36 * math.sin(a), 372 - 36 * math.cos(a), 400 + 44 * math.sin(a), 372 - 44 * math.cos(a), 3)
b += sub + L(400, 372, 420, 345, 4, RED) + C(400, 372, 4, INK)
b += AR(40, 200, 120, 245, BLUE, 5) + AR(760, 200, 680, 245, BLUE, 5) + T(400, 560, 'Water goes through the meter on a pipe', 's')
put('sci.water.water-at-home.L1', 'spot.6', b + title('A water meter'))

# ---------- migration spot.1: night sky, pole star and trails ----------
b = R(0, 0, 800, 600, '#1f2a5c', 0, 0)
import random; rn = random.Random(3)
for _ in range(70):
    x, y = rn.randint(10, 790), rn.randint(60, 560); b += C(x, y, rn.choice([1.5, 2, 2.5]), '#fff6e0', 0)
px, py = 400, 290
for r, op in ((50, 1), (95, .95), (140, .9), (185, .85), (230, .8), (275, .7)):
    a0, a1 = math.radians(190), math.radians(355)
    b += f'<path d="M{px + r * math.cos(a0):.0f},{py + r * math.sin(a0):.0f} A{r},{r} 0 0 1 {px + r * math.cos(a1):.0f},{py + r * math.sin(a1):.0f}" fill="none" stroke="#fff6e0" stroke-width="3" stroke-linecap="round" opacity="{op}"/>'
b += f'<polygon points="{px},{py - 18} {px + 5},{py - 5} {px + 18},{py} {px + 5},{py + 5} {px},{py + 18} {px - 5},{py + 5} {px - 18},{py} {px - 5},{py - 5}" fill="{YEL}" stroke="{YEL}" stroke-width="2"/>'
b += R(0, 520, 800, 80, '#10163a', 0, 0) + T(px + 14, py + 50, 'Pole Star', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2a5c"')
b += T(400, 570, 'Stars draw circles around it in a long night photo', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#10163a"')
put('sci.animal-behaviour.migration.L5', 'spot.1', b)

# ---------- migration a1.1: paper with three dots and lines radiating from the stick ----------
b = paper(100, 80, 600, 440)
sx, sy = 400, 420
dots = [(220, 190), (420, 150), (610, 230)]
for dx, dy in dots:
    b += L(sx, sy, dx, dy, 3, '#8a8fa8', '12 8') + C(dx, dy, 13, RED, 3.5)
b += R(sx - 6, sy - 40, 12, 80, WOOD, 3) + C(sx, sy - 40, 9, WOOD2, 3)
b += T(sx, sy + 70, 'stick', 's') + T(dots[0][0], dots[0][1] - 26, '1', 's') + T(dots[1][0], dots[1][1] - 26, '2', 's') + T(dots[2][0], dots[2][1] - 26, '3', 's')
put('sci.animal-behaviour.migration.L5', 'setup.a1.1', b + title('Dots and lines from the stick'))

# ---------- growing-old a3.0: room plan ----------
b = R(100, 90, 600, 440, '#f9f2df', 6, 7)
b += R(300, 84, 130, 16, '#f9f2df', 0, 0) + PA('M300,92 L300,530', 'none', 0) if False else ''
b += R(95, 330, 12, 110, CREAM, 0, 0) + PA('M100,330 L100,440 A110,110 0 0 1 210,440', 'none', 3, INK, '8 7') if False else ''
b += R(98, 340, 14, 110, '#f6d79a', 2) + PA('M112,340 A110,110 0 0 1 222,450', 'none', 3, INK, '8 7') + T(78, 520, 'door', 's').replace('x="78"', 'x="62"').replace('y="520"', 'y="480"') if False else ''
b += R(94, 340, 14, 100, '#f6d79a', 2) + PA('M108,340 L208,340 A100,100 0 0 1 108,440', 'none', 3, INK, '8 7') + T(160, 470, 'door', 's')
b += R(300, 200, 220, 140, '#e8593b', 10, 4, .75) + R(316, 216, 188, 108, 'none', 4, 2.5) + T(410, 280, 'rug', 's')
b += C(600, 440, 36, WOOD2, 4) + C(600, 440, 22, WOOD, 3) + T(600, 506, 'stool', 's')
b += T(400, 80, '', 's')
put('sci.body.growing-old.L5', 'setup.a3.0', b + title('A room plan from above'))

# ---------- changes spot.1: ladle spreading batter on a tawa ----------
b = table(470, '#9a8f7a') if False else ''
b += E(330, 360, 250, 100, '#2b2f3e') + E(330, 346, 232, 88, '#3d4256')
b += E(330, 346, 130, 46, '#fffaf0', 0) + PA('M260,346 C300,326 370,326 410,348', 'none', 3, '#d9ceb0')
b += PA('M610,330 C690,320 760,340 790,330', 'none', 22, '#2b2f3e') + L(610, 336, 790, 336, 18, '#2b2f3e') if False else ''
b += R(540, 335, 220, 22, '#2b2f3e', 8)
b += C(540, 235, 46, STEEL, 4) + PA('M498,225 A46,46 0 0 0 582,225Z', STEEL2, 4) if False else ''
b += PA('M420,200 C420,140 510,140 510,200 C510,232 420,232 420,200Z', STEEL) + E(465, 202, 36, 20, '#fffaf0') + R(506, 175, 160, 14, WOOD, 6) + C(440, 240, 0, '#fff', 0)
b += PA('M505,260 C490,290 470,310 440,326', 'none', 11, '#fffaf0') + PA('M505,260 C490,290 470,310 440,326', 'none', 3, '#d9ceb0') if False else ''
b += T(400, 520, 'Batter is spread in a circle on the hot tawa', 's')
put('sci.changes.reversible-and-irreversible.L2', 'spot.1', b + title('Dosa batter on a tawa'))

# ---------- carbon-chemistry spot.1: LPG cylinder beside stove ----------
b = R(0, 430, 800, 170, '#d9c9a3', 0) + L(0, 430, 800, 430, 3)
b += R(430, 330, 330, 100, '#8a8fa8', 8) + R(446, 300, 298, 34, STEEL, 6)
for cx in (510, 660): b += C(cx, 285, 30, '#3a3f55') + C(cx, 285, 12, STEEL)
b += R(450, 390, 70, 30, STEEL2, 4) + [C(485 + i * 0, 405, 0, W, 0) for i in range(1)][0] + C(560, 405, 10, RED, 3) + C(610, 405, 10, RED, 3)
b += R(430, 400, 0, 0, W) if False else ''
b += PA('M110,340 C100,260 130,190 190,170 C250,190 280,260 270,340 L270,500 C270,520 250,530 230,530 L150,530 C130,530 110,520 110,500Z', RED)
b += R(160, 130, 60, 40, STEEL, 6) + C(190, 112, 22, STEEL, 4) + R(150, 160, 80, 14, '#8a8fa8', 4) + E(190, 330, 80, 14, '#b83b22', 0, 3)
b += R(120, 520, 140, 24, '#8a2f1c', 6) + T(190, 440, 'LPG', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#8a2f1c"')
b += PA('M215,150 C260,150 300,200 340,270 C380,320 430,330 460,330', 'none', 9, '#3a3f55') + PA('M215,150 C260,150 300,200 340,270 C380,320 430,330 460,330', 'none', 3, '#6b708a')
b += T(190, 580, 'Gas cylinder', 's') + T(590, 470, 'Gas stove', 's')
put('sci.chemistry.carbon-chemistry.L4', 'spot.1', b + title('Cooking gas in the kitchen'))

# ---------- metals-and-colours p1.1: six cloth squares into one bowl of tea ----------
b = table(420) + E(400, 440, 230, 50, '#c9c2b0')
b += PA('M200,330 L600,330 C590,420 520,490 400,490 C280,490 210,420 200,330Z', '#f4f4f4') + E(400, 330, 200, 36, '#8a4a2a') + E(400, 330, 168, 26, '#6b3419', 0, 0)
cols = ['#f4f4f4', '#f7e48a', '#f4b8c8', '#bfe3f5', '#c9e8b0', '#e8c8f0']
for i, c in enumerate(cols):
    a = (i - 2.5) * .35; x = 400 + (i - 2.5) * 62; y = 200 - abs(i - 2.5) * 6
    b += f'<g transform="rotate({(i - 2.5) * 14} {x} {y})">' + R(x - 28, y - 28, 56, 56, c, 4) + '</g>'
    b += L(x, y + 30, 400 + (i - 2.5) * 22, 322, 3, '#8a8fa8', '7 8')
b += T(400, 560, 'Six cloth squares go in together', 's')
put('sci.chemistry.metals-and-colours.L5', 'setup.p1.1', b + title('Six squares, one bowl of tea'))

# ---------- reaction-energy a2.0: two cups, cool and warm ----------
b = table(400)
def cup(x, water, label, col):
    s = PA(f'M{x - 70},300 L{x + 70},300 L{x + 56},420 C{x + 54},440 {x - 54},440 {x - 56},420Z', '#e8f4fb', 4)
    s += PA(f'M{x - 66},335 L{x + 66},335 L{x + 55},420 C{x + 52},432 {x - 52},432 {x - 55},420Z', col, 0) + E(x, 335, 66, 11, water, 0, 0)
    return s + E(x, 300, 70, 14, 'none') + T(x, 500, label, 't')
b += cup(250, '#a8d8f0', 'cool', '#bfe3f5') + cup(550, '#f6b090', 'warm', '#f6b090')
for dx in (-24, 0, 24): b += PA(f'M{550 + dx},270 C{550 + dx - 14},245 {550 + dx + 14},225 {550 + dx},200', 'none', 4, '#8a8fa8')
b = b.replace('class="t" x="250" y="500"', 'class="t" x="250" y="520"').replace('class="t" x="550" y="500"', 'class="t" x="550" y="520"')
put('sci.chemistry.reaction-energy.L4', 'setup.a2.0', b + title('Two cups on a table'))

# ---------- sorting-living-things spot.7: dal dabbas ----------
b = R(40, 360, 720, 22, WOOD, 4) + R(40, 540, 720, 22, WOOD, 4) + R(0, 0, 0, 0, W) if False else ''
b += R(40, 470, 720, 24, WOOD, 4)
dals = [('#e8b830', 'Toor'), ('#d9702a', 'Masoor'), ('#8a9a3a', 'Moong'), ('#5a3a22', 'Rajma'), ('#e6d9a8', 'Chana'), ('#3a3a3a', 'Urad')]
for i, (c, n) in enumerate(dals):
    x = 70 + i * 117
    b += R(x, 300, 100, 170, STEEL, 8) + R(x + 6, 284, 88, 22, STEEL2, 6) + R(x + 40, 270, 20, 16, '#8a8fa8', 4)
    b += R(x + 14, 340, 72, 70, c, 6, 2.5, .95) + T(x + 50, 445, n, 's').replace('class="s"', 'class="s" style="font-size:16px"')
b += R(40, 245, 720, 0, W) if False else ''
b += T(400, 560, 'Steel dabbas of different dals', 's')
put('sci.classification.sorting-living-things.L3', 'spot.7', b + title('A kitchen shelf of dals'))

# ---------- sending-messages spot.0: red post box ----------
b = R(0, 480, 800, 120, '#cfc8b4', 0) + L(0, 480, 800, 480, 3)
b += PA('M270,200 C270,110 530,110 530,200 L530,470 L270,470Z', RED) + R(250, 450, 300, 32, '#b83b22', 6)
b += R(300, 215, 200, 18, '#2b2f3e', 8) + R(310, 270, 180, 130, W, 6) + L(330, 300, 470, 300, 3) + L(330, 330, 470, 330, 3) + L(330, 360, 420, 360, 3)
b += T(400, 292, '', 's') + C(400, 160, 20, YEL, 4)
b += T(400, 536, 'A red post box', 's') + T(560, 335, 'times', 's').replace('x="560"', 'x="620"').replace('y="335"', 'y="300"')
b += AR(612, 310, 495, 320, INK, 4)
put('sci.community.sending-messages.L1', 'spot.0', b + title('A post box with collection times'))

# ---------- transport spot.5: dish on a balcony rail ----------
b = R(0, 0, 800, 600, '#cfeaf8', 0, 0) + E(180, 120, 70, 24, W, 0, 0) + E(240, 130, 50, 20, W, 0, 0)
b += R(0, 400, 800, 200, '#e3d3a0', 0) + L(0, 400, 800, 400, 3)
b += R(40, 380, 720, 20, '#8a8fa8', 4) + ''.join(R(70 + i * 100, 400, 14, 140, '#8a8fa8', 3) for i in range(7))
b += f'<g transform="translate(400 350) rotate(-35)">' + PA('M-90,0 C-60,50 60,50 90,0 C50,22 -50,22 -90,0Z', STEEL2, 5) + E(0, 0, 90, 22, STEEL, 0, 5) + '</g>'
b += R(385, 330, 28, 58, '#8a8fa8', 4) if False else ''
b += L(400, 372, 400, 382, 8, '#8a8fa8') + R(375, 372, 50, 12, '#8a8fa8', 3)
b += L(400, 345, 470, 250, 4) + C(470, 250, 9, RED, 3)
b += AR(560, 160, 500, 215, INK, 4) + T(600, 150, 'sky', 's')
put('sci.community.transport-and-communication.L3', 'spot.5', b + title('A dish tilted up at the sky'))

# ---------- ecology.populations ch1.0: katori of dried chana, spoon, notebook ----------
b = table(330) + E(260, 470, 150, 20, '#a8743c', 0, 0) if False else table(330)
b += paper(430, 330, 280, 220) if False else ''
b += R(450, 340, 280, 200, '#8fc9e8', 8) + R(470, 355, 240, 170, W, 4)
for k in range(5): b += L(490, 395 + k * 28, 690, 395 + k * 28, 2.5, '#b9b4a6')
b += T(590, 380, 'Counts', 's').replace('class="s"', 'class="s" style="font-size:18px"')
b += steel_katori(230, 400, 1.5)
for (x, y) in [(175, 356), (210, 366), (245, 360), (282, 368), (195, 340), (265, 344), (230, 350), (150, 350), (300, 350)]: b += E(x, y, 9, 7, '#c9a24a', 20, 2.5)
b += R(300, 490, 130, 12, STEEL, 6) + E(445, 496, 22, 15, STEEL, 0, 4) if False else ''
b += L(120, 500, 300, 480, 10, STEEL2) + L(120, 500, 300, 480, 4, INK) if False else ''
b += PA('M90,520 L250,500', 'none', 14, '#8a8fa8') + PA('M90,520 L250,500', 'none', 9, STEEL2) + E(75, 522, 22, 14, STEEL, -10, 4)
b += T(230, 575, 'dried chana', 's')
put('sci.ecology.populations.L4', 'setup.ch1.0', b + title('Chana, a spoon and a notebook'))

# ---------- heat ch1.0: katori with ice cube on a plate, beside a clock ----------
b = table(400)
b += E(280, 480, 230, 50, STEEL2) + E(280, 472, 185, 36, STEEL)
b += steel_katori(300, 400, 1.0) if False else ''
b += f'<g transform="translate(280 450) scale(1.3)">' + PA('M-80,-60 L80,-60 C74,0 44,28 0,28 C-44,28 -74,0 -80,-60Z', STEEL) + E(0, -60, 80, 16, STEEL2) + '</g>'
b += P([(260, 330), (330, 330), (338, 380), (252, 380)], '#e4f4fb', 3) + P([(260, 330), (330, 330), (320, 316), (270, 316)], W, 3) if False else ''
b += R(236, 346, 90, 80, '#dff1fb', 14, 4, .95) + L(250, 362, 275, 362, 5, W) + L(250, 376, 262, 376, 5, W)
b += clock(600, 300, 90, 3, 0) + R(580, 392, 40, 60, '#8a8fa8', 4) if False else ''
b += clock(640, 250, 90, 3, 0) + T(640, 370, 'clock', 's') + T(400, 570, 'a steel katori with an ice cube, on a plate', 's')
put('sci.energy.heat.L5', 'setup.ch1.0', b + title('Ice in a steel katori'))

# ---------- wheel with spoons (sources-and-saving ch1.0, ch1.1) ----------
def wheel(cups, deep, clips):
    s = R(0, 540, 800, 60, '#8a8fa8', 0) + R(380, 280, 40, 260, '#8a8fa8', 6) + R(300, 520, 200, 26, '#8a8fa8', 6)
    cx, cy, r = 400, 280, 150
    s += C(cx, cy, r, 'none', 4)
    for i in range(cups):
        a = i * 2 * math.pi / cups
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        s += L(cx, cy, x, y, 5, '#8a6a3a')
        d = deep
        s += f'<g transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(a) + 90:.1f})">' + PA(f'M-14,0 L14,0 L{10 + 0},{22 * d:.0f} L-10,{22 * d:.0f}Z', STEEL, 3.5) + '</g>'
    s += C(cx, cy, 20, WOOD2, 4)
    # clips on a string rising on the right
    s += L(620, 140, 620, 380, 3, '#8a8fa8') + R(600, 128, 40, 14, '#8a8fa8', 3)
    for k in range(clips): s += R(608, 360 - k * 38, 24, 30, 'none', 8, 3.5) + R(612, 364 - k * 38, 16, 20, 'none', 6, 2.5)
    return s + AR(560, 300, 560, 210, INK, 4)
put('sci.energy.sources-and-saving.L4', 'setup.ch1.0', wheel(6, 1.0, 3) + title('A plain wheel with six spoons').replace('Aplain', 'A plain'))
put('sci.energy.sources-and-saving.L4', 'setup.ch1.1', wheel(8, 1.9, 5) + title('A wheel with more, deeper cups'))

# ---------- stored-energy spot.0: black water tanks on flat roofs ----------
b = R(0, 0, 800, 600, '#cfeaf8', 0, 0)
for i, (x, h, c) in enumerate([(30, 300, '#e8a07a'), (230, 360, '#f0c27b'), (430, 280, '#d98c7a'), (620, 330, '#e9b58f')]):
    b += R(x, 560 - h, 160, h, c, 0) + R(x - 8, 548 - h, 176, 16, '#c7bfa8', 3)
    for r in range(int((h - 60) // 80)):
        for k in range(3): b += R(x + 20 + k * 46, 520 - h + 56 + r * 80, 28, 36, '#fff6e0', 3, 2.5)
    tx = x + 80; ty = 548 - h
    b += R(tx - 38, ty - 62, 76, 62, '#2b2f3e', 8) + E(tx, ty - 62, 38, 10, '#3d4256')
b += T(400, 592, 'Black water tanks on the roofs of flats', 's').replace('y="592"', 'y="588"')
put('sci.energy.stored-energy.L4', 'spot.0', b + title('Roof tanks hold water high up'))

# ---------- using-the-sun a1.2: three sheets labelled coolest, middle, warmest ----------
b = table(400)
for x, c, n in [(150, '#fdfdfd', 'coolest'), (400, '#a9b4c0', 'middle'), (650, '#2b2f3e', 'warmest')]:
    b += P([(x - 110, 440), (x + 90, 440), (x + 130, 350), (x - 70, 350)], c, 4) + T(x, 530, n, 't')
b += title('Three sheets, three warmths')
put('sci.energy.using-the-sun.L3', 'setup.a1.2', b)

# ---------- caring spot.2: green and blue bins ----------
b = R(0, 0, 800, 600, '#f1e6c8', 0, 0) + R(0, 430, 800, 170, '#cfc8b4', 0) + L(0, 430, 800, 430, 3)
b += R(60, 60, 680, 370, '#e8a07a', 0, 4) + R(90, 90, 100, 130, SKY, 4) + R(250, 90, 100, 130, SKY, 4) + R(450, 90, 100, 130, SKY, 4) + R(610, 90, 100, 130, SKY, 4)
b += R(300, 270, 200, 160, '#c7a068', 4) + R(310, 280, 180, 150, WOOD, 3)
def wbin(x, col):
    return PA(f'M{x},260 L{x + 150},260 L{x + 134},470 L{x + 16},470Z', col) + R(x - 10, 236, 170, 26, col, 6) + R(x + 55, 224, 40, 14, col, 4) + R(x + 40, 300, 70, 70, W, 6, 3, .9)
b += wbin(130, GREEN) + wbin(520, BLUE)
b += T(205, 560, 'Green bin', 's') + T(595, 560, 'Blue bin', 's')
put('sci.environment.caring.L2', 'spot.2', b + title('Two bins side by side'))

# ---------- caring L3 spot.0: tiffin lid with drops ----------
b = table(470, '#d9c9a3') if False else ''
b += E(400, 330, 280, 220, STEEL) + E(400, 330, 240, 184, STEEL2) + E(400, 330, 40, 30, STEEL, 0, 3)
b += R(375, 240, 50, 20, '#8a8fa8', 6) if False else ''
for (x, y, r) in [(280, 280, 14), (330, 250, 10), (440, 230, 12), (500, 290, 16), (310, 370, 12), (420, 400, 10), (490, 380, 13), (370, 300, 8), (545, 340, 9)]:
    b += f'<path class="o" d="M{x},{y - r * 1.5} C{x + r},{y - r * .3} {x + r},{y + r} {x},{y + r} C{x - r},{y + r} {x - r},{y - r * .3} {x},{y - r * 1.5}Z" fill="#8fd0f0" style="stroke-width:3"/>'
b += T(400, 580, 'Drops of water on the inside of the lid', 's')
put('sci.environment.caring.L3', 'spot.0', b + title('A tiffin lid, opened'))

# ---------- family-tree p1.2: sideways tree with six tips ----------
b = R(60, 80, 680, 460, W, 8) if False else ''
b += PA('M70,310 L240,310', 'none', 8) + R(40, 290, 40, 40, WOOD, 6) if False else ''
def br(x1, y1, x2, y2): return PA(f'M{x1},{y1} C{(x1 + x2) / 2},{y1} {(x1 + x2) / 2},{y2} {x2},{y2}', 'none', 7, INK)
tips = [120, 205, 290, 375, 460, 545]
b += br(70, 330, 240, 200) + br(70, 330, 240, 460) + br(240, 200, 430, 130) + br(240, 200, 430, 270) + br(240, 460, 430, 400) + br(240, 460, 430, 520)
b += br(430, 130, 600, 100) if False else ''
tp = [(430, 130), (430, 270), (430, 400), (430, 520)]
b += br(430, 130, 620, 90) + br(430, 130, 620, 170) + br(430, 400, 620, 360) + br(430, 400, 620, 440) if False else ''
b = PA('', 'none') if False else b
put('sci.evolution.family-tree-of-life.L4', 'setup.p1.2', '')
del out['sci.evolution.family-tree-of-life.L4__setup.p1.2']
b = ''
b += br(80, 320, 260, 190) + br(80, 320, 260, 450)
b += br(260, 190, 480, 120) + br(260, 190, 480, 260) + br(260, 450, 480, 380) + br(260, 450, 480, 520)
b += br(480, 120, 650, 100) if False else ''
b += br(480, 260, 650, 260) if False else ''
b = ''
# six tips: 100,... build a clean binary-ish tree
b += br(80, 320, 230, 200) + br(80, 320, 230, 440)
b += br(230, 200, 400, 130) + br(230, 200, 400, 270)
b += br(230, 440, 400, 380) + br(230, 440, 400, 500)
b += br(400, 130, 590, 100) + br(400, 130, 590, 170)
b += br(400, 500, 590, 470) + br(400, 500, 590, 530)
tipsxy = [(590, 100), (590, 170), (400, 270), (400, 380), (590, 470), (590, 530)]
b += C(80, 320, 12, WOOD2, 4)
for i, (x, y) in enumerate(tipsxy):
    b += C(x, y, 16, GREEN, 4) + L(x + 20, y, x + 130, y, 2.5, '#b9b4a6') + T(x, y + 7, str(i + 1), 's').replace('class="s"', 'class="s" style="font-size:18px"')
put('sci.evolution.family-tree-of-life.L4', 'setup.p1.2', b + title('A sideways tree with six tips'))

# ---------- human-origins a2.1: two flat footprints in flour with ruler ----------
b = table(120, '#e8e0cc', -10, 820) if False else ''
b += R(0, 0, 800, 600, '#efe6d0', 0, 0) + R(70, 110, 660, 380, '#f9f6ee', 14, 4)
def foot(cx, cy, rot, left):
    s = f'<g transform="translate({cx} {cy}) rotate({rot}) scale({-1 if left else 1} 1)">'
    s += PA('M-30,-90 C-50,-60 -42,-10 -34,30 C-30,70 -16,100 4,100 C28,100 40,70 36,30 C34,-10 38,-50 20,-80 C10,-96 -22,-102 -30,-90Z', '#e6dcc0', 3.5)
    for (x, y, r) in [(-24, -98, 11), (-5, -108, 9), (12, -106, 8.5), (26, -98, 8), (34, -84, 7)]: s += C(x, y, r, '#e6dcc0', 3)
    return s + '</g>'
b += foot(250, 300, -6, False) + foot(520, 300, 6, True)
b += R(80, 470, 640, 28, '#f6d79a', 3) if False else ''
b += R(120, 120, 560, 30, '#f6d79a', 4) + ''.join(L(135 + i * 20, 120, 135 + i * 20, 134 if i % 5 else 144, 2.5) for i in range(28))
b += T(400, 540, 'Two flat footprints in flour, a ruler beside them', 's')
put('sci.evolution.human-origins.L4', 'setup.a2.1', b + title('Footprints in flour'))

# ---------- food-safety spot.2: milk packet with date and FSSAI mark circled ----------
b = R(0, 0, 800, 600, '#f1e6c8', 0, 0)
b += PA('M250,90 L550,90 L560,120 L550,140 L550,470 L560,490 L550,510 L250,510 L240,490 L250,470 L250,140 L240,120Z', '#e9f3fb')
b += R(280, 200, 240, 120, '#4aa3df', 10) + T(400, 285, 'MILK', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#4aa3df;font-size:44px"')
b += E(400, 380, 110, 36, W, 0, 0) if False else ''
b += R(290, 420, 140, 40, W, 6, 3) + T(360, 449, 'USE BY', 's').replace('class="s"', 'class="s" style="font-size:17px"') if False else ''
b += T(340, 449, '12 JUN', 's').replace('class="s"', 'class="s" style="font-size:20px"')
b += '<ellipse cx="340" cy="440" rx="76" ry="30" fill="none" stroke="#e8593b" stroke-width="5"/>'
b += R(440, 405, 70, 70, W, 8, 3) + T(475, 450, 'FSSAI', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += '<ellipse cx="475" cy="440" rx="48" ry="44" fill="none" stroke="#e8593b" stroke-width="5"/>'
b += T(400, 568, 'The printed date and the FSSAI mark', 's')
put('sci.food.food-safety.L3', 'spot.2', b + title('Read the milk packet'))

# ---------- nutrients spot.6: shop shelf with jars ----------
b = R(0, 0, 800, 600, '#f1e6c8', 0, 0)
b += R(40, 400, 720, 22, WOOD, 4)
def jar(x, y, f, fill_c, label):
    return R(x, y, 120, 150, '#eaf5fb', 12, 4, .9) + R(x + 6, y - 22, 108, 26, '#8a8fa8', 6) + R(x + 12, y + 50, 96, 90, fill_c, 8, 0) + R(x + 12, y + 50, 96, 90, 'none', 8, 2.5) + T(x + 60, y + 36, label, 's').replace('class="s"', 'class="s" style="font-size:18px"')
for i, (c, n) in enumerate([('#d99a4a', 'Chikki'), ('#f6d56a', 'Banana chips'), ('#f2ead2', 'Murmura')]):
    b += jar(110 + i * 220, 250, 0, c, n if i != 1 else 'Chips') 
    b += jar(110 + i * 220, 320, 0, ['#c97a3a', '#e8c25a', '#e9ddb4'][i], ['Sweet', 'Salty', 'Puffed'][i]) if False else ''
b += T(400, 500, 'Chikki, banana chips and murmura on a shop shelf', 's')
put('sci.food.nutrients.L4', 'spot.6', b + title('A snack shelf'))

# ---------- direction-and-size a1.1: string held straight from start tile to end tile ----------
b = table(330)
b += R(100, 400, 100, 80, '#9ad07a', 6) + T(150, 450, 'START', 's').replace('class="s"', 'class="s" style="font-size:18px"')
b += R(600, 400, 100, 80, '#f28c28', 6) + T(650, 450, 'END', 's').replace('class="s"', 'class="s" style="font-size:18px"')
b += L(150, 400, 650, 400, 6, '#8a8fa8') + L(150, 400, 650, 400, 3, '#f4f4f4')
b += C(150, 400, 8, INK, 0) + C(650, 400, 8, INK, 0)
b += AR(150, 530, 650, 530, INK, 4) + T(400, 575, 'length of the string = the size of the move', 's')
put('sci.forces.direction-and-size.L5', 'setup.a1.1', b + title('A straight string from start to end'))

def styled(t, css, cls='s'): return t.replace(f'class="{cls}"', f'class="{cls}" style="{css}"')

# ---------- four-forces spot.0: fridge magnet near a steel spoon, ruler ----------
b = table(330)
b += R(100, 440, 600, 36, '#f6d79a', 4) + ''.join(L(116 + i * 20, 440, 116 + i * 20, 454 if i % 5 else 462, 2.5) for i in range(30))
b += PA('M120,350 L330,350 L330,395 L120,395Z', 'none') if False else ''
b += R(110, 260, 90, 130, '#e8593b', 10) + R(110, 260, 90, 44, STEEL2, 10) + R(125, 320, 60, 54, W, 6, 3)
b += T(155, 360, 'N S', 's').replace('class="s"', 'class="s" style="font-size:0px"')
b += PA('M300,420 L520,420', 'none', 14, '#8a8fa8') + PA('M300,420 L520,420', 'none', 9, STEEL2) + E(560, 420, 40, 20, STEEL, 0, 4) + E(560, 420, 26, 11, STEEL2, 0, 0)
b += AR(215, 330, 285, 330, INK, 4) + L(200, 400, 300, 400, 2.5, '#8a8fa8', '6 8')
b += T(155, 232, 'fridge magnet', 's') + T(520, 390, 'steel spoon', 's') + T(400, 520, 'ruler', 's')
put('sci.forces.four-forces.L5', 'spot.0', b + title('A magnet, a spoon and a ruler'))

# ---------- four-forces a3.0: two plates, five buttons and five coins in pairs ----------
b = table(400)
for cx in (210, 590):
    b += E(cx, 440, 170, 48, STEEL2) + E(cx, 432, 135, 34, W)
    for k in range(5):
        x = cx - 100 + k * 50
        b += C(x, 420, 17, '#4aa3df', 3) + C(x - 4, 417, 3, INK, 0) + C(x + 4, 417, 3, INK, 0) + C(x, 456, 17, '#e8c46a', 3) + E(x, 456, 7, 7, 'none', 0, 2)
b += T(210, 545, 'Plate 1', 's') + T(590, 545, 'Plate 2', 's')
put('sci.forces.four-forces.L5', 'setup.a3.0', b + title('Five buttons and five coins on each plate'))

# ---------- friction spot.4: hill road with hairpin bends and a sign ----------
b = R(0, 0, 800, 600, '#cfeaf8', 0, 0) + P([(0, 600), (0, 300), (150, 170), (280, 250), (430, 120), (560, 210), (700, 150), (800, 220), (800, 600)], '#9ad07a')
b += P([(300, 600), (430, 120), (560, 210)], '#7fbf66', 0) if False else ''
road = 'M60,590 C300,560 560,540 620,500 C700,450 300,430 250,390 C190,340 560,330 540,280 C520,235 300,240 330,200 C350,170 450,160 470,150'
b += PA(road, 'none', 44, '#8a8fa8') + PA(road, 'none', 34, '#6b708a') + PA(road, 'none', 3, '#fff6e0', '14 12')
sx, sy = 120, 440
b += L(sx, sy, sx, sy + 110, 7, '#8a8fa8') + P([(sx, sy - 80), (sx - 62, sy + 26), (sx + 62, sy + 26)], '#e8593b', 5) + P([(sx, sy - 58), (sx - 44, sy + 14), (sx + 44, sy + 14)], W, 0)
b += R(sx - 30, sy - 12, 34, 20, INK, 2) + R(sx + 6, sy - 4, 22, 12, INK, 2) + C(sx - 20, sy + 12, 6, INK, 0) + C(sx + 16, sy + 12, 6, INK, 0)
put('sci.forces.friction.L5', 'spot.4', b + T(640, 580, 'A hill road with hairpin bends', 's') + title('Hairpin bends and a warning sign'))

# ---------- human-enhancement g1.0: sixteen cards in a pile beside two paper labels ----------
b = table(300)
for k in range(16):
    b += f'<g transform="rotate({(k * 37 % 15) - 7} 220 380)">' + R(150 + (k * 13 % 20) - 10, 320 + (k % 4) * 3, 140, 90, ['#fdfdfd', '#fff6e0'][k % 2], 8, 3) + '</g>'
b += R(170, 330, 140, 90, '#fff6e0', 8) + L(190, 360, 290, 360, 3, '#b9b4a6') + L(190, 385, 270, 385, 3, '#b9b4a6')
b += R(430, 330, 150, 90, '#f6d56a', 6) + R(610, 330, 150, 90, '#a8d8f0', 6)
b += T(505, 385, 'label 1', 's') + T(685, 385, 'label 2', 's') + T(240, 470, '16 cards', 's')
put('sci.frontiers.human-enhancement.L5', 'setup.g1.0', b + title('Sixteen cards and two labels'))

# ---------- orbits spot.4: bright dot crossing a dusk sky above coconut palms ----------
b = R(0, 0, 800, 600, '#e08a5a', 0, 0) + R(0, 0, 800, 330, '#2b3a7a', 0, 0) + R(0, 200, 800, 130, '#8a5fa0', 0, 0) + R(0, 300, 800, 150, '#f0a860', 0, 0)
b = R(0, 0, 800, 600, '#2b3a7a', 0, 0) + R(0, 180, 800, 140, '#7a5aa0', 0, 0) + R(0, 300, 800, 130, '#e8955a', 0, 0) + R(0, 410, 800, 190, '#1c2230', 0, 0)
for (x, y) in [(90, 80), (200, 130), (330, 60), (480, 100), (610, 70), (720, 150), (560, 170)]: b += C(x, y, 2.5, '#fff6e0', 0)
b += PA('M120,230 C280,150 480,120 680,90', 'none', 3, '#fff6e0', '4 12')
b += C(560, 108, 10, W, 0) + f'<circle cx="560" cy="108" r="20" fill="#fff6e0" opacity=".35"/>'
def palm(x, base, h, lean):
    tx, ty = x + lean, base - h
    s = PA(f'M{x - 7},{base} C{x - 7 + lean * .3},{base - h * .5} {tx - 5},{ty + h * .3} {tx - 4},{ty} L{tx + 4},{ty} C{tx + 5},{ty + h * .3} {x + 7 + lean * .3},{base - h * .5} {x + 7},{base}Z', '#0e1220', 0)
    for a in (-160, -125, -90, -55, -20, 15, 195):
        r = math.radians(a); s += PA(f'M{tx},{ty} Q{tx + 50 * math.cos(r):.0f},{ty + 50 * math.sin(r) - 24:.0f} {tx + 95 * math.cos(r):.0f},{ty + 95 * math.sin(r) + 10:.0f}', 'none', 7, '#0e1220') 
    return s
b += palm(130, 600, 300, 25) + palm(320, 600, 360, -20) + palm(640, 600, 330, 15) + palm(750, 600, 250, -15)
b = b.replace('class="o" d="M', 'class="o" d="M')
put('sci.gravity.orbits.L4', 'spot.4', b + T(400, 575, 'A bright dot moves across the dusk sky', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1c2230"'))

# ---------- adaptations spot.2: balcony with aloe vera and a small cactus ----------
b = R(0, 0, 800, 600, "#bfe3f5", 0, 0)
b += C(680, 110, 46, '#ffd84a', 4) + ''.join(L(680 + math.cos(a) * 62, 110 + math.sin(a) * 62, 680 + math.cos(a) * 84, 110 + math.sin(a) * 84, 6, '#f2a516') for a in [k * math.pi / 6 for k in range(12)])
b += R(0, 400, 800, 200, '#cfc8b4', 0) + R(0, 380, 800, 24, '#8a8fa8', 4)
b += ''.join(R(30 + i * 90, 300, 12, 80, '#8a8fa8', 3) for i in range(9)) + L(0, 300, 800, 300, 6, '#8a8fa8') if False else ''
# aloe vera
b += PA('M170,380 L330,380 L310,500 L190,500Z', '#d9702a') + R(160, 360, 180, 28, '#c25f1c', 6)
for ang, ln in [(-70, 190), (-40, 200), (-95, 180), (-120, 190), (-150, 170), (-15, 150), (-175, 150)]:
    r = math.radians(ang); x2, y2 = 250 + ln * math.cos(r), 360 + ln * math.sin(r)
    b += f'<g><path class="o" d="M250,364 Q{250 + ln * .6 * math.cos(r) - 20 * math.sin(r):.0f},{360 + ln * .6 * math.sin(r) + 20 * math.cos(r):.0f} {x2:.0f},{y2:.0f} Q{250 + ln * .6 * math.cos(r) + 20 * math.sin(r):.0f},{360 + ln * .6 * math.sin(r) - 20 * math.cos(r):.0f} 250,364Z" fill="#6fb356"/></g>'
# cactus
b += PA('M520,420 L600,420 L592,500 L528,500Z', '#c9955c') + R(510, 402, 100, 24, '#b07a42', 6)
b += R(536, 290, 48, 120, '#4f9a4a', 22) + R(500, 330, 22, 50, '#4f9a4a', 11) + R(510, 360, 40, 20, '#4f9a4a', 8) + R(598, 320, 22, 48, '#4f9a4a', 11) + R(572, 350, 46, 20, '#4f9a4a', 8)
for (x, y) in [(552, 315), (568, 335), (552, 360), (568, 385), (510, 345), (609, 335)]: b += L(x, y, x + 5, y - 5, 2.5, W) if False else L(x - 4, y, x + 4, y, 2.5, '#fff6e0')
b += T(250, 548, 'aloe vera', 's') + T(560, 548, 'cactus', 's')
put('sci.habitats.adaptations.L3', 'spot.2', b + title('A sunny balcony, two potted plants'))

# ---------- city-nature p1.2: bar chart with seven bars for seven days on paper ----------
b = paper(100, 70, 600, 470)
b += L(160, 130, 160, 460, 5) + L(160, 460, 660, 460, 5)
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
for i in range(7):
    x = 180 + i * 68; b += R(x, 440, 44, 20, '#fffbe8', 3, 2.5) if False else ''
    b += T(x + 22, 492, days[i], 's').replace('class="s"', 'class="s" style="font-size:18px"')
for k in range(5): b += L(160, 420 - k * 70, 660, 420 - k * 70, 1.5, '#d9ceb0') if False else ''
for i, hh in enumerate([120, 200, 80, 250, 160, 220, 140]): b += R(180 + i * 68, 460 - hh, 44, hh, [GREEN, BLUE][i % 2], 3)
b += T(400, 112, 'Count for each day', 's')
put('sci.habitats.city-nature.L3', 'setup.p1.2', b + title('A bar chart for seven days'))

# ---------- city-nature spot.4: a street sign with the word Tank beside a small pond ----------
b = R(0, 0, 800, 600, '#cfeaf8', 0, 0) + R(0, 330, 800, 270, '#9ad07a', 0) + L(0, 330, 800, 330, 3)
b += E(560, 440, 210, 80, '#8fd0f0', 0, 4) + E(560, 436, 180, 60, '#a8dcf5', 0, 0) + PA('M460,436 C500,426 540,448 580,436', 'none', 3, W)
b += R(80, 470, 700, 0, W) if False else ''
b += L(200, 260, 200, 520, 9, '#8a8fa8') + R(70, 240, 260, 90, '#2f7a4a', 8) + R(80, 250, 240, 70, 'none', 4, 3) 
b += T(200, 298, 'Kere Tank Road', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#2f7a4a;font-size:26px"').replace('Kere Tank Road', 'Tank Road')
b += T(400, 580, 'A street named after the tank beside it', 's')
put('sci.habitats.city-nature.L4', 'spot.4', b + title('A street sign and a small pond'))
b = None

# ---------- habitats a3.1: windowsill at noon with a short crisp shadow ----------
b = R(0, 0, 800, 600, '#bfe3f5', 0, 0) if False else R(0, 0, 800, 600, '#f1e6c8', 0, 0)
b += R(80, 70, 640, 330, '#cfeaf8', 4, 7) + L(400, 70, 400, 400, 6) + L(80, 235, 720, 235, 6)
b += C(300, 130, 40, '#ffd84a', 4) + ''.join(L(300 + math.cos(a) * 54, 130 + math.sin(a) * 54, 300 + math.cos(a) * 72, 130 + math.sin(a) * 72, 5, '#f2a516') for a in [k * math.pi / 6 for k in range(12)])
b += R(40, 400, 720, 40, WOOD2, 4) + R(60, 440, 680, 160, '#cfc8b4', 0)
b += E(430, 430, 70, 8, '#8a6a4a', 0, 0) if False else ''
b += E(475, 428, 58, 8, '#8a7a5a', 0, 0)
b += PA('M420,400 L420,350 L440,350 L440,360 L470,360 L470,340 L505,340 L505,400Z', '#d98c7a') if False else ''
b += R(400, 335, 70, 65, '#d98c7a', 6) + R(412, 350, 20, 24, SKY, 3) + PA('M430,335 L435,305 L445,335Z', '#d98c7a', 3) if False else ''
b += PA('M430,400 C430,360 520,360 520,400Z', '#5fae4a') + R(445, 380, 50, 20, '#d9702a', 4) if False else ''
b += R(520, 340, 50, 60, '#d9702a', 4) + R(512, 330, 66, 14, '#c25f1c', 4) + C(545, 318, 18, '#5fae4a', 4) + C(530, 312, 12, '#5fae4a', 4) + C(560, 310, 12, '#5fae4a', 4)
b += P([(520, 410), (572, 410), (600, 424), (546, 424)], '#8a7a5a', 0) if False else ''
b += T(400, 505, 'Noon: a short, sharp shadow', 't') + T(400, 548, 'the same windowsill as in the morning', 's')
put('sci.habitats.habitats.L4', 'setup.a3.1', b)

# ---------- lands-and-lives spot.2: cotton shirt and woollen sweater on a bed ----------
b = R(0, 0, 800, 600, '#f1e6c8', 0, 0) + R(0, 280, 800, 320, '#b7d3e8', 0) + R(0, 280, 800, 24, '#8a6a4a', 0)
b += PA('M70,360 L170,330 L220,350 L270,350 L320,330 L420,360 L390,430 L350,410 L350,540 L140,540 L140,410 L100,430Z', '#9ad0f0') + PA('M220,350 C240,380 270,380 270,350', '#7ab8e0') + L(245, 385, 245, 540, 2.5, '#7ab8e0')
for y in (400, 440): b += C(244, y, 4, W, 2)
b += PA('M440,360 L540,330 L590,350 L640,350 L690,330 L790,360 L760,430 L720,410 L720,540 L510,540 L510,410 L470,430Z', '#c25f4a')
for k in range(10): b += L(525 + k * 20, 380, 525 + k * 20, 535, 3, '#a8473a')
b += PA('M590,350 C610,375 640,375 640,350', '#a8473a')
b += T(245, 580, 'cotton shirt', 's') + T(615, 580, 'woollen sweater', 's')
put('sci.habitats.lands-and-lives.L4', 'spot.2', b + title('Two clothes for two weathers'))

# ---------- nucleus spot.3: door with the radiation sign and a lead apron on a hook ----------
b = R(0, 0, 800, 600, '#e9e2cf', 0, 0) + R(0, 540, 800, 60, '#cfc8b4', 0)
b += R(180, 90, 240, 450, '#8a8fa8', 4) + R(200, 110, 200, 430, '#a5abc0', 3) + C(380, 340, 10, STEEL2, 3)
def trefoil(cx, cy, r):
    s = C(cx, cy, r, YEL, 4)
    for k in range(3):
        a0 = math.radians(k * 120 - 90 - 30); a1 = a0 + math.radians(60)
        s += f'<path d="M{cx},{cy} L{cx + r * .85 * math.cos(a0):.1f},{cy + r * .85 * math.sin(a0):.1f} A{r * .85:.1f},{r * .85:.1f} 0 0 1 {cx + r * .85 * math.cos(a1):.1f},{cy + r * .85 * math.sin(a1):.1f}Z" fill="{INK}"/>'
    return s + C(cx, cy, r * .13, YEL, 3)
b += trefoil(300, 220, 70)
b += L(560, 120, 560, 150, 8, '#8a8fa8') + PA('M530,150 C530,130 590,130 590,150', 'none', 8, '#8a8fa8')
b += PA('M505,185 L545,170 L575,185 L610,170 L650,185 L640,330 L630,420 L520,420 L510,330Z', '#6b708a') + R(515, 355, 120, 40, '#585d78', 6) + PA('M545,170 L575,185 L605,170', 'none', 4)
b += T(300, 580, 'lead door', 's').replace('x="300"', 'x="300"') + T(575, 470, 'lead apron', 's')
put('sci.the-very-small.nucleus.L4', 'spot.3', b + title('A radiation room door and an apron'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

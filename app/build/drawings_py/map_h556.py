"""Code-drawn single objects, set-ups, tables and diagrams (batch h556) for Science units: 'Spot it around you' pictures and
activity, project, challenge and game step pictures. Flat style, bold dark outline. Everything is a made-up illustration.
python3 app/build/drawings_py/map_h556.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

CREAM, W = '#fff6e0', '#ffffff'
RED, ORG, YEL, GRN, BLU, PUR = '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
GREY, LGREY, BROWN, TAN, WOOD, STEEL = '#b9b4a6', '#dcd8cc', '#a0693a', '#e3d3a0', '#c9965a', '#c8ced6'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle', sz=None, fill=None, rot=0):
    st = (f' style="{"font-size:%spx;" % sz if sz else ""}{"fill:%s;" % fill if fill else ""}"') if (sz or fill) else ''
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}"{st}{tr}>{s}</text>'
def _st(extra, sw):
    import re
    m = re.search(r'stroke="([^"]+)"', extra)
    return (m.group(1), re.sub(r'stroke="[^"]+"', '', extra)) if m else (INK, extra)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, extra=''):
    c, extra = _st(extra, sw); return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''):
    c, extra = _st(extra, sw); return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, rot=0, extra=''):
    c, extra = _st(extra, sw); return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{c}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def P(ps, f, sw=4, extra=''):
    c, extra = _st(extra, sw); return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def PA(d, f='none', sw=4, extra=''):
    c, extra = _st(extra, sw); return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def LN(x1, y1, x2, y2, sw=4, col=INK, extra=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'
def AR(x1, y1, x2, y2, col=INK, sw=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 12 + sw * 2
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.cos(0) * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return LN(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), sw, col) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return T(400, 44, s, 't')
def steam(x, y, n=3, h=70, op=1):
    s = ''
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * 24
        s += f'<path d="M{xx},{y} c-12,-{h*.25} 12,-{h*.4} 0,-{h*.65} c-8,-{h*.2} 4,-{h*.3} 0,-{h*.35}" fill="none" stroke="#8aa0b8" stroke-width="5" stroke-linecap="round" opacity="{op}"/>'
    return s

# ================= time-zone ruler: five places =================
U = 'sci.day-night-seasons.time-zones.L5'
x0, step, y = 60, 48.6, 330
body = R(40, y - 36, 720, 80, '#f3e6c0', 6)
body += LN(x0 + 5 * step, y - 36, x0 + 5 * step, y - 6, 6, RED)
for k in range(-5, 10):
    x = x0 + (k + 5) * step
    body += LN(x, y - 36, x, y - 10, 3) + T(x, y + 30, ('+' if k > 0 else '−' if k < 0 else '') + str(abs(k)), 's', sz=20)
places = [(0, 'Greenwich', 215, '#4aa3df'), (4, 'UAE', 215, '#f6c744'), (5.5, 'India', 150, '#f28c28'), (8, 'Singapore', 215, '#5fae4a'), (9, 'Japan', 100, '#e8593b')]
for h, name, ty, col in places:
    x = x0 + (h + 5) * step
    body += LN(x, ty + 12, x, y - 36, 3, INK, 'stroke-dasharray="6 5"') + C(x, y - 36, 9, col, 3.5)
    body += R(x - len(name) * 7.5 - 12, ty - 26, len(name) * 15 + 24, 40, col, 10, 3.5) + T(x, ty + 3, name, 's')
body += T(400, 440, 'hours from Greenwich: ahead (+) or behind (−)', 's')
put(U, 'setup.a3.1', body + title('The ruler with five places'))

# ================= biodiversity: two bar drawings =================
U = 'sci.ecology.biodiversity.L4'
def bars(x0, vals, cols):
    s = LN(x0 - 15, 470, x0 + 5 + len(vals) * 62, 470, 5) + LN(x0 - 15, 470, x0 - 15, 130, 5)
    for i, v in enumerate(vals): s += R(x0 + i * 62, 470 - v, 50, v, cols[i], 4)
    return s
cols = [GRN, YEL, ORG, BLU, PUR]
body = bars(60, [150, 150, 150, 150, 150], cols) + T(200, 520, 'Spread evenly') + T(200, 553, 'many kinds, about as many of each', 's', sz=18)
body += bars(450, [320, 40, 30, 25, 20], cols) + T(590, 520, 'One kind takes over') + T(590, 553, 'one kind has most of the animals', 's', sz=18)
body += T(80, 118, 'how many', 's', 'start', 18) + T(470, 118, 'how many', 's', 'start', 18)
put(U, 'setup.p1.3', body + title('Two ways to add up a count'))

# ================= compost heap =================
U = 'sci.ecology.levels-of-life.L5'
body = R(0, 0, 800, 600, '#d9e8ee', 0, 0) + R(0, 410, 800, 190, '#b9a77a', 0, 0) + LN(0, 410, 800, 410, 4)
body += PA('M150,430 C170,330 260,260 400,255 C540,260 640,330 670,430 C560,450 260,450 150,430Z', '#6b4a2f')
rn = random.Random(3)
for _ in range(36):
    x = rn.randint(210, 600); y = rn.randint(290, 420)
    if (x - 400) ** 2 / 230 ** 2 + (y - 430) ** 2 / 170 ** 2 < 1:
        body += LN(x, y, x + rn.randint(-18, 18), y + rn.randint(-6, 6), 5, rn.choice(['#8a6a3f', '#5e8a3a', '#3a2a1c', '#a98a55']))
body += steam(380, 255, 3, 120) + steam(480, 275, 2, 90)
body += T(400, 520, 'Warm inside the heap: tiny living cells are at work', 's')
put(U, 'spot.5', body + title('A compost heap on a cool morning'))

# ================= electrical safety: main switch =================
U = 'sci.electricity.electrical-safety.L4'
body = R(0, 0, 800, 600, '#e9dfc4', 0, 0)
body += R(250, 120, 300, 380, '#aeb4bc', 14) + R(275, 145, 250, 330, '#c8ced6', 8, 3) + C(268, 138, 5, INK, 2) + C(532, 138, 5, INK, 2) + C(268, 482, 5, INK, 2) + C(532, 482, 5, INK, 2)
body += R(335, 215, 130, 190, '#3a3f4a', 10) + R(360, 240, 80, 140, '#e8e8e8', 6, 3) + R(365, 245, 70, 62, YEL, 5, 3) + T(400, 285, 'ON', 's', sz=22) + T(400, 348, 'OFF', 's', sz=22)
body += AR(640, 310, 475, 310, RED, 7) + T(650, 300, 'Main', 's', 'start') + T(650, 328, 'switch', 's', 'start')
body += T(400, 545, 'A big switch in a grey box on the wall', 's')
put(U, 'setup.a4.1', body + title('Find the main switch'))

# ================= coconut-shell ladle in curry =================
U = 'sci.energy.heat-moves.L3'
body = R(0, 0, 800, 600, '#f1e8d0', 0, 0)
body += PA('M160,250 L180,470 C185,500 615,500 620,470 L640,250Z', STEEL) + E(400, 250, 240, 62, '#9aa3ae') + E(400, 256, 214, 48, '#d9822b', 3)
body += R(165, 300, 14, 90, '#9aa3ae', 5, 3, 'transform="rotate(8 170 300)"')
for x, y in [(330, 262), (420, 270), (480, 248), (360, 246)]: body += E(x, y, 12, 4, '#f2b23c', 2.5)
body += PA('M395,255 C395,320 455,340 500,285 C540,245 460,215 395,255Z', '#7a4a2a', 4)  # ladle bowl, in curry
body += P([(500, 280), (640, 120), (668, 142), (520, 300)], WOOD, 4) + LN(560, 200, 620, 130, 3, '#8a5a2a')
body += steam(300, 205, 2, 70) + steam(470, 190, 2, 60)
body += T(785, 105, 'wooden handle', 's', 'end', 19) + T(155, 175, 'coconut shell', 's', 'start', 19) + AR(250, 185, 405, 255, INK, 3)
body += T(400, 550, 'The handle stays cool to hold', 's')
put(U, 'spot.2', body + title('A ladle in a hot pot of curry'))

# ================= tea cooling three times =================
U = 'sci.energy.laws-of-energy.L5'
def cup(x, y, steam_n, tcol, op=1):
    s = f'<path d="M{x-62},{y-50} L{x-48},{y+55} C{x-45},{y+78} {x+45},{y+78} {x+48},{y+55} L{x+62},{y-50}Z" fill="{W}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<path d="M{x+58},{y-20} c40,-5 40,55 -8,52" fill="none" stroke="{INK}" stroke-width="5"/>' + E(x, y - 50, 62, 14, tcol, 4)
    s += E(x, y + 85, 82, 12, LGREY, 3, 0) if False else ''
    return s + (steam(x, y - 62, steam_n, 90, op) if steam_n else '')
body = cup(145, 360, 3, '#b26a2f') + cup(400, 360, 2, '#b8773a', .7) + cup(655, 360, 1, '#bf8344', .35)
body += T(145, 520, 'at first', 's') + T(400, 520, 'a while later', 's') + T(655, 520, 'much later', 's')
body += AR(215, 545, 330, 545, INK, 4) + AR(470, 545, 585, 545, INK, 4)
put(U, 'spot.0', body + title('A cup of tea cooling'))

# ================= watt hunt table =================
U = 'sci.energy.renewable-and-not.L3'
body = ''
cw = [210, 130, 170, 160]; xs = [50]
for w in cw: xs.append(xs[-1] + w)
hd = ['The thing', 'Watts', 'Hours in a day', 'Energy']
body += R(50, 120, 670, 60, '#f6c744', 6)
for i, h in enumerate(hd): body += T(xs[i] + cw[i] / 2, 160, h, 's', sz=22)
for r in range(4):
    yy = 180 + r * 68
    body += R(50, yy, 670, 68, W if r % 2 == 0 else '#f3ead0', 0)
rows = [('Fan', '60', '10', '600')] + [('', '', '', '')] * 3
for r, row in enumerate(rows):
    for i, v in enumerate(row):
        if v: body += T(xs[i] + cw[i] / 2, 180 + r * 68 + 44, v, 't')
for x in xs[1:-1]: body += LN(x, 120, x, 452, 4)
body += R(50, 120, 670, 332, 'none', 6) + LN(50, 180, 720, 180, 4)
body += T(xs[3] + 80, 108, 'watts × hours', 's', sz=18) + T(400, 500, 'The first row is an example: a 60 watt fan on for 10 hours', 's', sz=19)
put(U, 'setup.a3.1', body + title('A table for the watt hunt'))

# ================= electricity bill =================
U = 'sci.energy.work-and-power.L5'
body = R(190, 75, 420, 480, W, 8, 5, 'transform="rotate(-1.5 400 300)"')
body += '<g transform="rotate(-1.5 400 300)">' + R(190, 75, 420, 80, '#f6c744', 8) + T(400, 125, 'Electricity bill', 't')
for i in range(4): body += LN(225, 195 + i * 26, 360 + (i % 2) * 70, 195 + i * 26, 6, LGREY)
body += T(230, 330, 'Units', 't', 'start') + LN(380, 328, 560, 328, 4, LGREY) + E(272, 322, 64, 28, 'none', 5, 0, f'style="stroke:{RED}"')
body += T(230, 400, 'Number of days', 't', 'start') + LN(230, 412, 430, 412, 6, RED) + LN(450, 398, 560, 398, 4, LGREY)
for i in range(3): body += LN(225, 460 + i * 26, 360 + (i % 2) * 90, 460 + i * 26, 6, LGREY)
put(U, 'setup.a4.0', body + '</g>' + T(655, 330, 'circled', 's', 'start', 19, RED) + T(655, 412, 'underlined', 's', 'start', 19, RED) + T(400, 590, 'A made-up bill, with the numbers left blank', 's', sz=18))

# ================= stone hand axe in a case =================
U = 'sci.evolution.human-origins.L4'
body = R(0, 0, 800, 600, '#e7ddc6', 0, 0) + R(150, 440, 500, 100, '#8a6a4a', 8) + R(190, 190, 420, 250, '#dcecf3', 10, 5, 'fill-opacity=".6"')
body += R(190, 190, 420, 250, 'none', 10) + PA('M215,215 L215,300', 'none', 5, 'stroke="#ffffff" opacity=".8"') + R(205, 395, 390, 45, '#7a8a9a', 4)
body += P([(400, 245), (428, 268), (440, 262), (462, 305), (452, 322), (462, 345), (436, 372), (440, 388), (400, 396), (360, 388), (364, 372), (338, 345), (348, 322), (338, 305), (360, 262), (372, 268)], '#b9a58a', 4.5)
body += PA('M400,275 L400,370', 'none', 3, 'stroke="#8a7658"') + PA('M372,300 L384,326 L372,352', 'none', 3, 'stroke="#8a7658"') + PA('M428,300 L416,326 L428,352', 'none', 3, 'stroke="#8a7658"')
body += R(470, 395, 100, 36, W, 3, 3) + LN(482, 408, 558, 408, 3, GREY) + LN(482, 420, 540, 420, 3, GREY)
body += T(400, 575, 'A stone tool in a museum case, with its label', 's') + R(175, 205, 440, 8, 'none', 0, 0)
put(U, 'spot.4', body + title('An old stone tool'))

# ================= two plates with slips =================
U = 'sci.evolution.natural-selection.L4'
body = E(215, 330, 170, 120, '#f3f0e6', 5) + E(215, 330, 130, 85, '#e4dfcf', 3) + E(585, 330, 170, 120, '#f3f0e6', 5) + E(585, 330, 130, 85, '#e4dfcf', 3)
rn = random.Random(11)
def slip(x, y, rot, col): return R(x - 26, y - 14, 52, 28, col, 3, 3.5, f'transform="rotate({rot} {x} {y})"')
for cx, cols_, pts_ in ((215, '#cfe6f7', [(165, 305), (230, 300), (270, 335), (180, 355), (235, 360)]), (585, '#fde3b5', [(535, 310), (600, 295), (640, 340), (550, 360), (610, 365)])):
    for (x, y) in pts_:
        body += slip(x, y, rn.randint(-25, 25), cols_) + LN(x - 14, y - 3, x + 14, y - 3, 2.5, GREY) + LN(x - 14, y + 6, x + 8, y + 6, 2.5, GREY)
body += slip(385, 330, -15, W) + slip(415, 318, 20, W) + slip(400, 350, 5, W)
for x, y in ((385, 330), (415, 318), (400, 350)): body += LN(x - 12, y - 2, x + 12, y - 2, 2.5, GREY)
body += T(215, 495, 'In the genes') + T(585, 495, 'Gained in life') + T(400, 410, 'unsure', 's', sz=18) + T(400, 555, 'Slips sorted onto two plates; a few left between', 's', sz=19)
put(U, 'setup.a2.2', body + title('Sorting the slips'))

# ================= vadams drying =================
U = 'sci.food.food-safety.L3'
body = R(0, 0, 800, 600, '#e8d9b4', 0, 0) + P([(110, 500), (170, 160), (690, 160), (730, 500)], W, 5)
for r in range(4):
    for c in range(6):
        y = 205 + r * 70; x = 215 + c * 74 + (r % 2) * 12 - r * 14
        body += E(x, y, 28, 20, '#fdf8ea', 3.5) + E(x - 6, y - 4, 10, 6, W, 0, 0, 'opacity=".9"')
body += f'<g><circle cx="680" cy="95" r="34" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>' + ''.join(LN(680 + math.cos(a) * 46, 95 + math.sin(a) * 46, 680 + math.cos(a) * 62, 95 + math.sin(a) * 62, 6, '#f2a516') for a in [k * math.pi / 4 for k in range(8)]) + '</g>'
body += T(400, 550, 'Vadams drying on a white cloth in the sun', 's')
put(U, 'spot.1', body + title('Drying in the sun'))

# ================= food packet with date =================
U = 'sci.food.food-safety.L4'
body = P([(190, 110), (610, 110), (630, 150), (630, 500), (610, 540), (190, 540), (170, 500), (170, 150)], '#f6c744', 5)
for x in range(190, 610, 22): body += LN(x, 112, x + 8, 140, 3, '#c9a21c') + LN(x, 538, x + 8, 510, 3, '#c9a21c')
body += R(215, 180, 370, 130, '#fde3b5', 14) + T(400, 250, 'Crunchy Rings', 't', sz=38) + T(400, 290, 'example packet', 's', sz=18)
body += R(240, 360, 320, 100, W, 8, 4) + T(400, 400, 'USE BY', 't', sz=30) + T(400, 440, '14 JUN 2027', 't', sz=32, fill=RED)
body += T(400, 580, 'The date is printed on the packet', 's', sz=19) + LN(235, 485, 565, 485, 3, '#c9a21c')
put(U, 'spot.0', body + title('A date on a packet'))

# ================= coat-hanger balance =================
U = 'sci.forces.balanced-forces'  + '.L4'
body = R(0, 0, 800, 600, '#eadfc6', 0, 0) + PA('M400,90 L400,125', 'none', 8) + PA('M400,100 c0,-30 36,-40 36,-12', 'none', 7)
body += PA('M400,125 L400,140 L130,300 L670,300 L400,140', 'none', 8, f'stroke="#6f7886"') + PA('M130,300 L670,300', 'none', 8, 'stroke="#6f7886"')
for x in (130, 670):
    body += LN(x, 300, x, 380, 4) + PA(f'M{x-45},380 L{x-35},470 C{x-30},500 {x+30},500 {x+35},470 L{x+45},380Z', W, 5) + E(x, 380, 45, 10, '#e4dfcf', 4)
body += T(130, 545, 'cup', 's') + T(670, 545, 'cup', 's') + AR(560, 190, 440, 150, INK, 3) + T(570, 190, 'hook', 's', 'start')
body += T(400, 345, 'level', 's', fill=GRN) + LN(300, 300, 500, 300, 3, GRN, 'stroke-dasharray="8 6"')
put(U, 'setup.a5.0', body + title('A coat hanger with a cup at each end'))

# ================= direction-and-size: plate with sprouts, roots follow the pull =================
U = 'sci.forces.direction-and-size.L4'
body = E(470, 320, 215, 235, '#f3f0e6', 5) + E(470, 320, 160, 175, '#e8e2cf', 3)
for sx, sy, ang in [(410, 270, 0), (470, 300, 0), (530, 270, 0), (440, 360, 0), (510, 360, 0)]:
    body += E(sx, sy, 13, 9, '#c9b24a', 3.5) + PA(f'M{sx},{sy+8} C{sx},{sy+50} {sx+10},{sy+70} {sx+4},{sy+105}', 'none', 5, 'stroke="#ece8dc"') + PA(f'M{sx},{sy+8} C{sx},{sy+50} {sx+10},{sy+70} {sx+4},{sy+105}', 'none', 2.5, 'stroke="#6b5a3a"')
    body += PA(f'M{sx},{sy-8} C{sx},{sy-30} {sx+6},{sy-45} {sx+2},{sy-62}', 'none', 4, f'stroke="{GRN}"')
body += AR(745, 160, 745, 470, RED, 8) + T(738, 330, 'Earth’s', 's', 'end', 20, RED) + T(738, 356, 'pull', 's', 'end', 20, RED)
body += AR(95, 380, 95, 470, INK, 4) + T(95, 500, 'roots turn', 's', sz=18) + T(95, 522, 'this way', 's', sz=18) + AR(95, 240, 95, 150, GRN, 4) + T(95, 125, 'shoots turn', 's', sz=18) + T(95, 147, 'this way', 's', sz=18).replace('y="147"','y="147"')
body += T(400, 590, 'The plate stands upright, as in the project', 's', sz=18)
put(U, 'setup.p1.3', body + title('Roots follow the Earth’s pull'))

# ================= four forces: coins moved between plates =================
U = 'sci.forces.four-forces.L5'
def button(x, y): return C(x, y, 17, '#6aa8d8', 3.5) + C(x - 5, y - 4, 2.5, INK, 0) + C(x + 5, y - 4, 2.5, INK, 0) + C(x - 5, y + 5, 2.5, INK, 0) + C(x + 5, y + 5, 2.5, INK, 0)
def coin(x, y): return C(x, y, 17, '#e8b44a', 3.5) + C(x, y, 10, 'none', 2, 'stroke="#b88a22"')
body = E(235, 340, 175, 130, '#f3f0e6', 5) + E(595, 340, 175, 130, '#f3f0e6', 5)
bl = [(150, 300), (205, 300), (260, 300), (150, 355), (205, 355)]
for x, y in bl: body += button(x, y)
for x, y in [(260, 355), (315, 300), (315, 355)]: body += coin(x, y)
br = [(515, 285), (570, 285), (625, 285), (515, 335), (570, 335)]
for x, y in br: body += button(x, y)
for x, y in [(625, 335), (680, 285), (680, 335), (515, 385), (570, 385), (625, 385), (680, 385)]: body += coin(x, y)
body += AR(330, 240, 490, 240, RED, 7) + T(410, 215, 'two coins move', 's', sz=20, fill=RED)
body += T(235, 510, 'Left plate') + T(595, 510, 'Right plate') + T(400, 570, 'Buttons (blue) stay; coins (gold) move across', 's', sz=19)
put(U, 'setup.a3.1', body + title('Moving two coins'))

# ================= spinning lid on a counter =================
def spinner(U, key, ttl, cap, kind):
    body = R(0, 0, 800, 600, '#eadfc6', 0, 0) + R(0, 400, 800, 200, '#c9b79a', 0, 0) + LN(0, 400, 800, 400, 4)
    if kind == 'lid':
        body += f'<g transform="rotate(-14 400 380)">' + E(400, 300, 100, 150, STEEL, 5) + E(400, 300, 70, 108, '#dde2e8', 3) + C(400, 300, 16, '#8a929c', 4) + '</g>'
    else:
        body += E(400, 410, 205, 42, STEEL, 5) + E(400, 400, 205, 42, '#dde2e8', 5) + E(400, 400, 150, 28, STEEL, 3.5) + E(400, 400, 100, 17, '#dde2e8', 3)
    cx, cy = (400, 300) if kind == 'lid' else (400, 400)
    if kind == 'lid':
        for sgn in (-1, 1):
            body += PA(f'M{400+sgn*190},{250} c{sgn*40},50 {sgn*40},120 0,180', 'none', 5, f'stroke="{RED}"') + PA(f'M{400+sgn*150},{235} c{sgn*40},60 {sgn*40},140 0,200', 'none', 4, f'stroke="{ORG}"')
    else:
        body += PA('M180,360 C240,305 560,305 625,360', 'none', 5, f'stroke="{RED}"') + P([(628, 366), (600, 358), (618, 342)], RED, 2, f'stroke="{RED}"')
        body += PA('M625,440 C560,495 240,495 175,440', 'none', 5, f'stroke="{RED}"') + P([(172, 434), (200, 442), (182, 458)], RED, 2, f'stroke="{RED}"')
    body += T(400, 570, cap, 's')
    put(U, key, body + title(ttl))
spinner('sci.forces.how-toys-work.L4', 'spot.3', 'A steel lid spinning on its rim', 'Curved lines show the spin and the rattle', 'lid')
spinner('sci.motion.momentum.L5', 'spot.3', 'A steel plate spinning on the counter', 'Curved arrows show the spinning', 'plate')

# ================= tray with cardboard steps =================
U = 'sci.forces.normal-force.L5'
body = R(0, 0, 800, 600, '#eadfc6', 0, 0) + LN(60, 520, 740, 520, 5)
body += '<g transform="rotate(-24 140 480)">' + R(140, 470, 520, 22, '#8aa0b8', 6) + R(140, 440, 14, 40, '#8aa0b8', 3) + R(646, 440, 14, 40, '#8aa0b8', 3)
for i, x in enumerate((260, 380, 500)): body += R(x, 436, 56, 34, '#c9965a', 3, 4)
body += R(352, 382, 56, 54, '#f28c28', 6, 4) + LN(360, 400, 400, 400, 3, W) + '</g>'
body += LN(60, 520, 300, 520, 5)
body += T(560, 250, 'cardboard steps', 's', 'start', 21) + AR(600, 265, 540, 330, INK, 3) + T(120, 300, 'packet on a step', 's', 'start', 21) + AR(250, 312, 360, 352, INK, 3)
body += T(400, 575, 'Steps turn the slope into small flat shelves', 's', sz=19)
put(U, 'setup.ch1.2', body + title('A stepped tray'))

# ================= etram: beam on a forked post by a well =================
U = 'sci.forces.simple-machines.L5'
body = R(0, 0, 800, 600, '#e6eef2', 0, 0) + R(0, 460, 800, 140, '#c9a46a', 0, 0) + LN(0, 460, 800, 460, 4)
body += P([(520, 460), (520, 360), (700, 360), (700, 460)], '#d8c6a0', 5) + E(610, 360, 90, 24, '#8a6a4a', 5) + E(610, 362, 70, 15, '#3a5a7a', 3)
body += PA('M290,460 L290,225 M290,225 L262,180 M290,225 L318,180', 'none', 14, 'stroke="#6b4a2a"') + PA('M290,460 L290,225 M290,225 L262,180 M290,225 L318,180', 'none', 7, f'stroke="{WOOD}"')
body += PA('M120,230 L700,165', 'none', 16, 'stroke="#6b4a2a"') + PA('M120,230 L700,165', 'none', 8, f'stroke="{WOOD}"')
body += LN(655, 170, 655, 290, 3.5) + PA('M630,285 L640,340 C645,360 665,360 670,340 L680,285Z', '#a0693a', 4.5) + E(655, 285, 25, 7, '#7a4a2a', 3)
body += C(132, 295, 38, '#9b9b92', 5) + LN(132, 228, 132, 260, 4) + T(120, 395, 'stone', 's', 'end', 21) + T(560, 300, 'bucket', 's', 'middle', 21) + T(215, 150, 'beam', 's', 'middle', 21) + T(290, 500, 'post', 's')
body += T(610, 505, 'well', 's') + T(400, 570, 'The post is the pivot; the stone balances the bucket', 's', sz=19)
put(U, 'spot.4', body + title('The etram at a village well'))

# ================= see-saw game score sheet =================
U = 'sci.forces.simple-machines.L5'
body = R(50, 110, 360, 400, W, 8) + R(50, 110, 360, 60, '#f6c744', 8) + T(230, 152, 'Score sheet', 't')
for i, (r, c) in enumerate((('Round 1', ''), ('Round 2', ''), ('Round 3', ''))):
    yy = 200 + i * 90
    body += T(75, yy + 40, r, 's', 'start') + R(230, yy + 10, 150, 50, '#f3ead0', 4, 3.5)
body += T(230, 488, 'Total', 's')
bx = 600
body += P([(bx, 360), (bx - 55, 450), (bx + 55, 450)], '#c9965a', 5)
body += '<g transform="rotate(-9 600 360)">' + R(450, 346, 300, 22, WOOD, 5) + R(465, 296, 50, 50, '#f28c28', 4) + R(690, 320, 40, 26, '#5fae4a', 4) + '</g>'
body += T(600, 500, 'the see-saw is tipped', 's', sz=20) + T(600, 140, 'Is it level?', 's', sz=22)
put(U, 'setup.g1.2', body + title('Three rounds, one tipped beam'))

# ================= fingerprints =================
U = 'sci.genetics.dna-and-rna.L4'
def print_whorl(cx, cy):
    s = ''
    for i in range(9): s += E(cx + i * .8, cy + i * .5, 105 - i * 11.5, 140 - i * 15.5, 'none', 5, 0, f'stroke="#2a2f55"')
    return s
def print_loop(cx, cy):
    s = ''
    for i in range(9):
        r = 105 - i * 11.5
        s += PA(f'M{cx-r},{cy+150} L{cx-r},{cy-20} A{r},{r*1.15} 0 0 1 {cx+r},{cy-20} L{cx+r},{cy+60-i*5} C{cx+r},{cy+110-i*4} {cx+r*.5},{cy+120} {cx+r*.1},{cy+110-i*8}', 'none', 5, 'stroke="#2a2f55"')
    return s
body = R(60, 90, 300, 410, W, 8, 4) + R(440, 90, 300, 410, W, 8, 4)
body += f'<g clip-path="url(#p1)">' + print_whorl(210, 300) + '</g>' + f'<g clip-path="url(#p2)">' + print_loop(590, 270) + '</g>'
body = '<defs><clipPath id="p1"><ellipse cx="210" cy="300" rx="105" ry="140"/></clipPath><clipPath id="p2"><rect x="480" y="115" width="220" height="370"/></clipPath></defs>' + body
body += T(210, 535, 'One print') + T(590, 535, 'Another print') + T(400, 580, 'Swirls and loops differ from finger to finger', 's', sz=19)
put(U, 'spot.4', body + title('Two fingerprints'))

# ================= reading frame: strip closed up, brackets under each three =================
U = 'sci.genetics.dna-and-rna.L5'
strip = 'AUGGCUGAAUCAAAGGUCUUACCGACUGGUAA'
body = T(400, 150, 'AUGGCUGAA', 'n', sz=1, fill=W) if False else ''
cw = 21.5; x0 = 400 - len(strip) * cw / 2
body += R(x0 - 14, 200, len(strip) * cw + 28, 70, '#f3e6c0', 8)
for i, ch in enumerate(strip): body += T(x0 + i * cw + cw / 2, 248, ch, 't', sz=24)
for k in range(0, len(strip), 3):
    a = x0 + k * cw + 2; b = x0 + min(k + 3, len(strip)) * cw - 2
    col = BLU if (k // 3) % 2 == 0 else ORG
    body += PA(f'M{a},282 v10 H{b} v-10', 'none', 4, f'stroke="{col}"')
body += T(400, 140, 'The strip with letter 10 taken out and the gap closed up', 's', sz=21)
body += T(400, 360, '32 letters: ten whole threes, and two letters left over', 's', sz=21)
body += T(x0 + 30 * cw + cw, 320, 'left over', 's', sz=17)
body += T(400, 450, 'Brackets mark each group of three letters, from the start', 's', sz=21)
put(U, 'setup.a1.1', body + title('Closed up and bracketed in threes'))

# ================= plumb line against a brick wall =================
U = 'sci.gravity.weight-and-mass.L3'
body = R(0, 0, 800, 600, '#e6eef2', 0, 0) + R(0, 520, 800, 80, '#c9a46a', 0, 0) + LN(0, 520, 800, 520, 4)
body += R(230, 90, 340, 430, '#d98c6a', 5)
for r in range(0, 11):
    yy = 90 + r * 39
    body += LN(230, yy, 570, yy, 3, '#8a4a30')
    for c in range(0, 8):
        xx = 230 + c * 49 + (24 if r % 2 else 0)
        if 230 < xx < 570: body += LN(xx, yy, xx, yy + 39, 3, '#8a4a30')
body += R(215, 88, 20, 6, '#8a4a30', 0, 0)
body += R(300, 60, 90, 30, WOOD, 5) + LN(345, 90, 345, 380, 4, '#f4ead0') + LN(345, 90, 345, 380, 2, '#8a6a3a')
body += P([(345, 380), (318, 420), (345, 470), (372, 420)], '#8a929c', 4.5)
body += AR(640, 220, 640, 420, RED, 6) + T(630, 215, 'straight down', 's', 'end', 20) 
body += T(400, 570, 'A stone on a string shows the true up and down', 's', sz=20)
put(U, 'spot.7', body + title('A plumb line on a wall'))

# ================= AQI phone =================
U = 'sci.health.exercise-and-rest.L4'
body = R(250, 70, 300, 500, '#2a2f45', 40, 6) + R(270, 110, 260, 420, '#fff6e0', 16, 3) + R(350, 82, 100, 14, '#444a60', 7, 0)
body += T(400, 160, 'Your city', 't') + T(400, 190, 'Air Quality Index', 's', sz=17)
body += R(300, 215, 200, 140, '#f6c744', 14, 4) + T(400, 305, '142', 't', sz=84) 
body += T(400, 345, 'Moderate', 's', sz=22)
bands = [('#3a9a4a', 'Good'), ('#9acb4a', 'Satisfactory'), ('#f6c744', 'Moderate'), ('#f28c28', 'Poor'), ('#e8593b', 'Very poor'), ('#a02a2a', 'Severe')]
for i, (c, n) in enumerate(bands): body += R(290 + i * 37, 385, 37, 26, c, 0, 2)
body += R(290, 385, 222, 26, 'none', 3, 3) + P([(290 + 2 * 37 + 18, 418), (290 + 2 * 37 + 8, 432), (290 + 2 * 37 + 28, 432)], INK, 3)
body += T(400, 470, 'a band colour for each range', 's', sz=17) + T(400, 500, 'example numbers', 's', sz=15)
body += T(150, 330, 'city', 's', 'end', 20) + AR(160, 326, 285, 175, INK, 3) + T(650, 290, 'number', 's', 'start', 20) + AR(640, 290, 520, 285, INK, 3) + T(650, 400, 'coloured', 's', 'start', 20) + T(650, 424, 'band', 's', 'start', 20) + AR(640, 400, 520, 398, INK, 3)
put(U, 'setup.p1.0', body + title('The air number on a phone'))

# ================= outbreak grid =================
U = 'sci.health.how-diseases-spread.L5'
gx, gy, cs = 150, 120, 62
body = ''
for r in range(6):
    for c in range(8): body += R(gx + c * cs, gy + r * cs, cs, cs, W if (r + c) % 2 == 0 else '#f3ead0', 0, 2)
body += R(gx, gy, cs * 8, cs * 6, 'none', 0, 5)
for c in range(8): body += T(gx + c * cs + cs / 2, gy - 12, 'ABCDEFGH'[c], 's')
for r in range(6): body += T(gx - 22, gy + r * cs + cs / 2 + 7, str(r + 1), 's')
def cell(name): return gx + 'ABCDEFGH'.index(name[0]) * cs + cs / 2, gy + (int(name[1]) - 1) * cs + cs / 2
for n in ('D3', 'A6', 'H1'):
    x, y = cell(n); body += P([(x, y - 22), (x - 21, y + 16), (x + 21, y + 16)], BLU, 4)
for n in 'C2 C3 C4 D2 D3 D4 D5 E2 E3 E4 B3 F3 A5 H2 F6'.split():
    x, y = cell(n); body += C(x + (14 if n == 'D3' else 0), y + (8 if n == 'D3' else 0), 11, RED, 3)
x, y = cell('G5'); body += R(x - 17, y - 17, 34, 34, '#9b9b92', 3, 4)
body += T(400, 535, 'Triangles: water points. Red dots: sick people. Grey square: the brewery', 's', sz=19)
put(U, 'setup.a2.1', body + title('Plot the cases on the grid'))

# ================= medicines poster =================
U = 'sci.health.medicines-and-poisons.L4'
body = R(60, 80, 680, 460, '#fde3b5', 12, 6)
cols3 = [('Up and away', GRN), ('Own containers', BLU), ('Never mix', RED)]
for i, (t, c) in enumerate(cols3):
    x = 85 + i * 220
    body += R(x, 110, 200, 60, c, 10) + T(x + 100, 150, t, 's', sz=22) + R(x, 185, 200, 330, W, 10, 4)
# up and away: high shelf with bottles
x = 85
body += R(x + 20, 230, 160, 12, WOOD, 3) + R(x + 25, 195, 28, 35, '#c9a36a', 4) + R(x + 65, 190, 24, 40, '#e8593b', 4) + R(x + 100, 200, 40, 30, '#f6c744', 4)
body += R(x + 20, 440, 160, 12, WOOD, 3) + AR(x + 100, 420, x + 100, 300, INK, 4) + T(x + 100, 480, 'high, out of reach', 's', sz=17)
# own containers: bottle with label
x = 305
body += R(x + 70, 230, 60, 18, '#f6c744', 4) + R(x + 60, 248, 80, 130, '#e0a050', 8) + R(x + 66, 280, 68, 52, W, 3, 3) + LN(x + 74, 295, x + 126, 295, 3, GREY) + LN(x + 74, 308, x + 112, 308, 3, GREY) + T(x + 100, 420, 'label on', 's', sz=19) + T(x + 100, 450, 'the original bottle', 's', sz=17)
# never mix: two bottles with a crossed circle
x = 525
body += R(x + 25, 250, 40, 90, '#8cc4e8', 6) + R(x + 135, 250, 40, 90, '#e8a0c0', 6) + C(x + 100, 290, 34, 'none', 7, f'stroke="{RED}"') + LN(x + 76, 266, x + 124, 314, 7, RED)
body += T(x + 100, 420, 'one at a time,', 's', sz=19) + T(x + 100, 450, 'never together', 's', sz=19)
put(U, 'setup.p1.3', body + title('The three-habit poster'))

# ================= syrup bottle and its cap =================
U = 'sci.how-we-know.measuring-things.L4'
body = R(0, 0, 800, 600, '#eadfc6', 0, 0) + R(0, 500, 800, 100, '#c9b79a', 0, 0) + LN(0, 500, 800, 500, 4)
body += R(120, 170, 170, 330, '#c9792a', 16) + R(165, 110, 80, 60, '#c9792a', 6) + R(158, 70, 94, 46, '#f6c744', 8) + R(135, 270, 140, 150, W, 6, 3.5) + LN(150, 305, 260, 305, 3, GREY) + LN(150, 330, 245, 330, 3, GREY) + LN(150, 355, 255, 355, 3, GREY)
body += R(165, 85, 80, 6, 'none', 0, 0)
cx = 540
body += PA(f'M{cx-80},180 L{cx-70},420 Q{cx},450 {cx+70},420 L{cx+80},180Z', '#fdf6e4', 5) + E(cx, 180, 80, 20, '#f0e8d0', 4)
for yy, lab in ((380, '5'), (300, '10')):
    body += LN(cx - 78 + (420 - yy) * .04, yy, cx + 78 - (420 - yy) * .04, yy, 5, RED) + T(cx + 108, yy + 7, lab + ' ml', 's', 'start', 21)
body += T(cx, 485, 'the cap', 's') + T(205, 540, 'the bottle', 's')
body += T(400, 580, 'Two lines on the cap: 5 and 10 millilitres', 's', sz=19)
put(U, 'spot.0', body + title('A measuring cap'))

# ================= washing powder packet back =================
U = 'sci.life-chemistry.enzymes.L4'
body = P([(210, 100), (590, 100), (606, 140), (606, 520), (590, 560), (210, 560), (194, 520), (194, 140)], '#6aa8d8', 5)
for x in range(212, 590, 22): body += LN(x, 102, x + 7, 128, 3, '#3f7aa8') + LN(x, 558, x + 7, 532, 3, '#3f7aa8')
body += R(225, 160, 350, 360, W, 8, 4) + T(400, 205, 'Washing powder', 't', sz=28) + T(400, 232, 'example packet, back', 's', sz=16)
for i in range(3): body += LN(250, 265 + i * 24, 550 - (i % 2) * 60, 265 + i * 24, 5, LGREY)
body += T(250, 360, 'Ingredients:', 's', 'start', 19)
body += T(250, 395, 'surfactants, …,', 's', 'start', 19) + T(250, 430, 'enzymes', 't', 'start', 28) + LN(250, 440, 400, 440, 5, RED) + T(410, 430, '(protease, amylase)', 's', 'start', 17)
for i in range(2): body += LN(250, 470 + i * 24, 520 - i * 80, 470 + i * 24, 5, LGREY)
put(U, 'spot.4', body + title('Look for the word enzymes'))

# ================= bowl of sambar with oil drops =================
U = 'sci.life-chemistry.molecules-of-life.L5'
body = R(0, 0, 800, 600, '#eadfc6', 0, 0) + E(400, 330, 300, 190, '#b8bec6', 5) + E(400, 320, 275, 170, STEEL, 4) + E(400, 320, 240, 145, '#c9792a', 4)
rn = random.Random(4)
for k in range(14):
    a = rn.random() * 6.283; r = rn.random() ** .5
    x = 400 + math.cos(a) * 215 * r; y = 320 + math.sin(a) * 120 * r; rr = rn.randint(11, 22)
    body += E(x, y, rr, rr * .82, '#f6c744', 3) + E(x - rr * .3, y - rr * .3, rr * .25, rr * .18, W, 0, 0, 'opacity=".8"')
for x, y in [(300, 260), (500, 380), (360, 390)]: body += E(x, y, 6, 4, '#6b8a3a', 2) 
body += T(400, 555, 'Round drops of oil float on top and do not mix in', 's')
put(U, 'spot.0', body + title('Sambar with drops of oil'))

# ================= bottle: soap drops, creamy cloud =================
U = 'sci.life-chemistry.molecules-of-life.L5'
body = R(0, 0, 800, 600, '#eef0f2', 0, 0)
body += PA('M330,150 L330,130 L470,130 L470,150 C470,175 520,200 520,260 L520,520 C520,545 480,555 400,555 C320,555 280,545 280,520 L280,260 C280,200 330,175 330,150Z', '#dff0f8', 5)
body += PA('M283,250 L517,250 L517,520 C517,545 480,552 400,552 C320,552 283,545 283,520Z', '#f1e8cf', 0)
rn = random.Random(8)
for k in range(46):
    x = rn.randint(300, 500); y = rn.randint(265, 535); rr = rn.randint(10, 24)
    body += C(x, y, rr, '#fbf2dc', 0, 'opacity=".85"')
body += PA('M330,150 L330,130 L470,130 L470,150 C470,175 520,200 520,260 L520,520 C520,545 480,555 400,555 C320,555 280,545 280,520 L280,260 C280,200 330,175 330,150Z', 'none', 5)
body += R(330, 108, 140, 26, '#4aa3df', 6, 5, 'transform="translate(70 -40) rotate(40 330 108)"') if False else ''
for x, y in [(400, 78), (400, 112), (400, 150)]: body += PA(f'M{x-11},{y+8} Q{x},{y-30} {x+11},{y+8} Q{x},{y+24} {x-11},{y+8}Z', '#7ad0a0', 3.5)
body += T(640, 330, 'creamy cloud', 's', 'start', 22) + AR(630, 330, 520, 380, INK, 3) + T(640, 90, 'drops of soap', 's', 'start', 22) + AR(630, 90, 420, 108, INK, 3)
body += T(400, 590, 'Oil and water, now mixed into a creamy cloud', 's', sz=19)
put(U, 'setup.a3.2', body + title('A few drops of soap go in'))

# ================= newspaper dots under a magnifier =================
U = 'sci.light.colour.L4'
body = R(0, 0, 800, 600, '#eadfc6', 0, 0)
body += R(70, 110, 420, 410, '#f0ecdf', 6, 5, 'transform="rotate(-3 280 315)"')
body += '<g transform="rotate(-3 280 315)">' + R(100, 140, 360, 40, '#d6d2c4', 0, 0) + T(280, 170, 'NEWS', 't', sz=34) + R(110, 200, 340, 220, '#9acbe8', 4) + E(250, 340, 120, 90, '#5fae4a', 0) + C(360, 260, 30, '#ffd84a', 0) + P([(150, 420), (210, 300), (270, 420)], '#e8593b', 0) + R(110, 200, 340, 220, 'none', 4)
for i in range(4): body += LN(110, 440 + i * 18, 450 - (i % 2) * 70, 440 + i * 18, 4, LGREY)
body += '</g>'
mx, my, mr = 560, 320, 140
body += f'<defs><clipPath id="mg"><circle cx="{mx}" cy="{my}" r="{mr}"/></clipPath></defs>' + C(mx, my, mr, W, 0)
body += '<g clip-path="url(#mg)">'
for r in range(-9, 10):
    for c in range(-9, 10):
        x = mx + c * 30 + (r % 2) * 15; y = my + r * 26
        base = '#9acbe8' if y < my + 20 else '#5fae4a'
        if x > mx + 20 and y < my - 40: base = '#ffd84a'
        cols_ = {'#9acbe8': ['#00aeef', '#f6e84a'], '#5fae4a': ['#00aeef', '#f6e84a'], '#ffd84a': ['#f6e84a', '#ec008c']}[base]
        body += C(x - 6, y - 4, 9, cols_[0], 0) + C(x + 7, y - 2, 9, '#ec008c' if base != '#5fae4a' else '#f6e84a', 0, 'opacity=".85"') + C(x, y + 8, 7, '#2a2a2a', 0, 'opacity=".75"')
body += '</g>' + C(mx, my, mr, 'none', 8) + PA(f'M{mx+105},{my+105} L{mx+185},{my+185}', 'none', 22, f'stroke="{INK}"') + PA(f'M{mx+105},{my+105} L{mx+185},{my+185}', 'none', 12, f'stroke="{WOOD}"')
body += T(400, 570, 'Tiny dots of colour, seen through a magnifier', 's', sz=19)
put(U, 'spot.2', body + title('The dots in a newspaper photo'))

# ================= barcode on a biscuit packet =================
U = 'sci.light.lasers.L4'
def ean13(d):
    L = ['0001101','0011001','0010011','0111101','0100011','0110001','0101111','0111011','0110111','0001011']
    G = ['0100111','0110011','0011011','0100001','0011101','0111001','0000101','0010001','0001001','0010111']
    Rr = ['1110010','1100110','1101100','1000010','1011100','1001110','1010000','1000100','1001000','1110100']
    par = ['LLLLLL','LLGLGG','LLGGLG','LLGGGL','LGLLGG','LGGLLG','LGGGLL','LGLGLG','LGLGGL','LGGLGL']
    bits = '101'
    for i, ch in enumerate(d[1:7]): bits += (L if par[int(d[0])][i] == 'L' else G)[int(ch)]
    bits += '01010'
    for ch in d[7:]: bits += Rr[int(ch)]
    return bits + '101'
digs = '890123456789'
chk = (10 - (sum(int(c) for c in digs[0::2]) + 3 * sum(int(c) for c in digs[1::2])) % 10) % 10
digs += str(chk)
bits = ean13(digs); bw = 4; bx0 = 400 - len(bits) * bw / 2
body = P([(150, 90), (650, 90), (668, 130), (668, 520), (650, 560), (150, 560), (132, 520), (132, 130)], '#e8a050', 5)
for x in range(152, 650, 22): body += LN(x, 92, x + 7, 118, 3, '#b87020') + LN(x, 558, x + 7, 532, 3, '#b87020')
body += R(190, 150, 420, 370, W, 8, 4) + T(400, 195, 'Biscuits', 't', sz=28) + T(400, 222, 'example packet, back', 's', sz=16)
for i in range(2): body += LN(225, 250 + i * 24, 575 - i * 80, 250 + i * 24, 5, LGREY)
guard = {0, 1, 2, 45, 46, 47, 48, 49, 92, 93, 94}
for i, b in enumerate(bits):
    if b == '1':
        ext = 16 if i in guard else 0
        body += f'<rect x="{bx0 + i * bw:.1f}" y="320" width="{bw}" height="{100 + ext}" fill="{INK}"/>'
body += T(bx0 - 14, 442, digs[0], 's', 'end', 20) + T(bx0 + 3 * bw + 21 * bw, 442, digs[1:7], 's', 'middle', 20) + T(bx0 + 50 * bw + 21 * bw, 442, digs[7:], 's', 'middle', 20)
body += T(400, 490, 'a made-up number', 's', sz=16)
put(U, 'setup.a4.0', body + title('The barcode and its numbers'))

# ================= runway number =================
U = 'sci.magnets.compass-and-earth.L4'
body = R(0, 0, 800, 600, '#9ac86a', 0, 0) + R(60, 195, 680, 210, '#4a4f58', 6, 5)
for x in range(250, 600, 70): body += R(x, 296, 40, 8, W, 0, 0)
for k in range(8): body += R(80, 210 + k * 22, 40, 10, W, 0, 0) + R(680, 210 + k * 22, 40, 10, W, 0, 0)
body += '<text x="640" y="322" text-anchor="middle" transform="rotate(-90 640 300)" style="font:700 64px sans-serif;fill:#fff;stroke:none">27</text>'
body += '<text x="160" y="322" text-anchor="middle" transform="rotate(90 160 300)" style="font:700 64px sans-serif;fill:#fff;stroke:none">09</text>'
body += T(400, 120, 'Landing towards the west: 270 degrees, so 27', 's', sz=21) + AR(500, 155, 300, 155, INK, 5)
body += T(400, 480, 'The number is the compass direction divided by ten', 's', sz=21) + T(400, 520, 'The other end is 09: the opposite way, 90 degrees', 's', sz=19)
body += C(660, 105, 40, W, 4) + P([(660, 70), (672, 105), (660, 98), (648, 105)], RED, 2.5) + P([(660, 140), (672, 105), (660, 112), (648, 105)], '#4a5058', 2.5) + T(660, 62, 'N', 's', sz=18) if False else ''
put(U, 'spot.3', body + title('A runway seen from above'))

# ================= magnet under paper on a tray =================
U = 'sci.magnets.electromagnets.L4'
body = R(0, 0, 800, 600, '#eadfc6', 0, 0) + R(90, 150, 620, 340, '#aeb6c0', 18) + R(110, 170, 580, 300, '#c8ced6', 12, 3)
body += R(250, 275, 300, 90, W, 0, 3, 'fill-opacity=".45" stroke-dasharray="1 0"') if False else ''
body += R(260, 300, 280, 60, '#e8593b', 4) + R(400, 300, 140, 60, '#4a88d8', 4) + T(330, 342, 'N', 't', sz=34) + T(470, 342, 'S', 't', sz=34)
body += P([(150, 230), (620, 215), (665, 440), (170, 455)], W, 4, 'fill-opacity=".72"')
body += T(400, 535, 'The magnet lies under thin paper', 's', sz=21) + AR(640, 150, 580, 230, INK, 3) + T(650, 140, 'paper', 's', 'start', 21) + AR(130, 140, 270, 305, INK, 3) + T(60, 130, 'magnet', 's', 'start', 21)
put(U, 'setup.a4.0', body + title('A magnet under a sheet of paper'))

# ================= fridge door with magnets =================
U = 'sci.magnets.poles.L5'
body = R(0, 0, 800, 600, '#e9dfc4', 0, 0) + '<g transform="translate(70 72) scale(.85)">' + R(200, 40, 400, 540, '#e8eef2', 24, 5) + R(200, 40, 400, 540, 'none', 24)
body += LN(200, 230, 600, 230, 4) + R(560, 120, 14, 70, '#aeb6c0', 5, 3) + R(560, 300, 14, 120, '#aeb6c0', 5, 3)
# calendar
body += R(250, 270, 190, 220, W, 4, 3.5) + R(250, 270, 190, 40, RED, 4, 3.5)
for r in range(4):
    for c in range(5): body += R(264 + c * 32, 328 + r * 36, 24, 26, '#f3ead0', 2, 2)
body += R(488, 265, 90, 100, '#fde3b5', 3, 3.5, 'transform="rotate(4 530 315)"') + LN(500, 290, 565, 292, 3, GREY) + LN(500, 310, 560, 312, 3, GREY)
body += R(260, 90, 100, 100, '#cfe6f7', 4, 3.5, 'transform="rotate(-3 310 140)"') + LN(272, 125, 345, 123, 3, GREY) + LN(272, 150, 335, 148, 3, GREY)
def mag(x, y, c): return C(x, y, 17, c, 4) + C(x - 5, y - 5, 4, W, 0, 'opacity=".7"')
for x, y, c in [(345, 285, RED), (430, 283, BLU), (515, 270, YEL), (550, 360, GRN), (300, 105, ORG), (350, 175, PUR)]: body += mag(x, y, c)
body += '</g>' + T(400, 592, 'Flat magnets hold up paper and a calendar', 's', sz=19)
put(U, 'spot.0', body + title('A fridge door'))

# ================= veshti edge =================
U = 'sci.making-things.cloth.L5'
body = R(0, 0, 800, 600, '#e9dfc4', 0, 0) + R(60, 110, 680, 400, '#fbf8ef', 6, 5)
for i in range(0, 400, 8): body += LN(62, 110 + i, 738, 110 + i, 1.5, '#d9d2bd')
for i in range(0, 680, 8): body += LN(60 + i, 112, 60 + i, 508, 1.5, '#e4ddc8')
body += R(60, 110, 120, 400, '#fbf8ef', 0, 0)
body += R(110, 110, 90, 400, '#e8593b', 0, 0) + R(110, 110, 90, 400, 'none', 0, 4) + R(200, 110, 24, 400, '#fbf8ef', 0, 0) + R(224, 110, 20, 400, '#d4a020', 0, 0)
for i in range(0, 400, 6): body += LN(112, 112 + i, 198, 112 + i, 1.5, '#b83a22') + LN(226, 112 + i, 242, 112 + i, 1.5, '#a07818')
body += R(60, 110, 680, 400, 'none', 6, 5) + AR(80, 560, 125, 530, INK, 3) + T(95, 580, 'edge that never frays', 's', 'start', 20) + AR(560, 560, 230, 525, INK, 3) + T(420, 580, 'coloured border', 's', 'start', 20) if False else ''
body += R(60, 110, 680, 400, 'none', 6, 5)
body += T(155, 560, 'coloured border', 's', 'middle', 20) + AR(155, 538, 155, 505, INK, 3) + T(480, 330, 'white cloth', 't', 'middle', 30) + T(480, 365, 'woven threads, seen close', 's', sz=19) + LN(60, 530, 60, 530, 1)
body += T(400, 590, 'The firm side edge is the selvedge', 's', sz=19)
put(U, 'spot.0', body + title('The edge of a veshti'))

# ================= traffic light =================
U = 'sci.me-and-others.me-and-others.L3'
body = R(0, 0, 800, 600, '#e6eef2', 0, 0) + R(0, 500, 800, 100, '#aab0b8', 0, 0) + R(380, 140, 40, 360, '#6b7380', 5)
body += R(320, 70, 160, 280, '#2a2f3a', 20)
for i, (c, o) in enumerate(((RED, 1), ('#6b3a30', 1), ('#2f5a3a', 1))):
    body += C(400, 130 + i * 80, 32, c, 4)
body += C(400, 130, 32, RED, 4) + C(388, 118, 8, W, 0, 'opacity=".6"')
body += T(560, 145, 'red on top', 's', 'start', 24) + T(560, 225, 'amber in the middle', 's', 'start', 24) + T(560, 305, 'green at the bottom', 's', 'start', 24)
for y in (130, 210, 290): body += LN(480, y, 550, y, 3)
body += T(400, 570, 'The same order everywhere, so position tells you', 's', sz=19)
put(U, 'spot.3', body + title('A traffic light'))

# ================= school notice board =================
U = 'sci.microorganisms.germs.L3'
body = R(0, 0, 800, 600, '#d8cfb8', 0, 0) + R(100, 100, 600, 400, '#c08a50', 10) + R(115, 115, 570, 370, '#d9a86a', 6, 3)
body += R(150, 150, 230, 300, W, 3, 3.5, 'transform="rotate(-2 265 300)"') + '<g transform="rotate(-2 265 300)">' + R(150, 150, 230, 52, '#f6c744', 3, 3.5) + T(265, 188, 'NOTICE', 't', sz=28) + T(265, 245, 'Chickenpox', 't', sz=28) + T(265, 288, 'A child with', 's', sz=21) + T(265, 316, 'chickenpox', 's', sz=21) + T(265, 344, 'must stay home.', 's', sz=21) + LN(185, 390, 345, 390, 4, LGREY) + LN(185, 414, 320, 414, 4, LGREY) + '</g>'
body += R(430, 160, 100, 130, '#cfe6f7', 3, 3.5, 'transform="rotate(3 480 225)"') + LN(445, 195, 515, 197, 3, GREY) + LN(445, 220, 505, 222, 3, GREY) + LN(445, 245, 510, 247, 3, GREY)
body += R(545, 270, 110, 150, '#e0f0d4', 3, 3.5, 'transform="rotate(-3 600 345)"') + LN(560, 310, 640, 308, 3, GREY) + LN(560, 335, 630, 333, 3, GREY) + LN(560, 360, 635, 358, 3, GREY)
body += R(430, 330, 100, 120, '#fde3b5', 3, 3.5, 'transform="rotate(2 480 390)"') + LN(445, 370, 515, 372, 3, GREY) + LN(445, 395, 505, 397, 3, GREY)
for x, y, c in ((265, 160, RED), (480, 168, BLU), (600, 278, GRN), (480, 338, YEL)): body += C(x, y, 8, c, 3)
body += T(400, 555, 'A school notice board', 's')
put(U, 'spot.5', body + title('A notice about chickenpox'))

# ================= parasite graph =================
U = 'sci.microorganisms.parasites.L5'
gx0, gy0, gw, gh = 110, 110, 600, 360
body = R(gx0, gy0, gw, gh, W, 0, 3)
for i in range(1, 20): body += LN(gx0 + i * 30, gy0, gx0 + i * 30, gy0 + gh, 1.5, '#d9e4ec')
for i in range(1, 12): body += LN(gx0, gy0 + i * 30, gx0 + gw, gy0 + i * 30, 1.5, '#d9e4ec')
body += LN(gx0, gy0, gx0, gy0 + gh, 5) + LN(gx0, gy0 + gh, gx0 + gw, gy0 + gh, 5)
tot = [1, 2, 4, 8, 17, 2, 4, 8, 17, 2, 4, 8, 17]
pp = [(gx0 + 30 + i * 43, gy0 + gh - v * 19) for i, v in enumerate(tot)]
body += PA('M' + 'L'.join(f'{x},{y}' for x, y in pp), 'none', 5, f'stroke="{RED}"') + ''.join(C(x, y, 5, RED, 2) for x, y in pp)
for i in range(13): body += T(gx0 + 30 + i * 43, gy0 + gh + 28, str(i + 1), 's', sz=17)
body += T(gx0 + gw / 2, gy0 + gh + 62, 'Day', 's') + T(60, gy0 + gh / 2, 'Parasites', 's', 'middle', 20, None, -90)
body += T(400, 100, 'Total number of parasites each day (a made-up model)', 's', sz=19)
put(U, 'setup.a2.2', body + title('Three waves of the same height'))

# ================= ferry crossing a river =================
U = 'sci.motion.speed.L5'
body = R(0, 0, 800, 600, '#d9e8c4', 0, 0) + R(0, 140, 800, 320, '#9fd0ea', 0, 0) + LN(0, 140, 800, 140, 5) + LN(0, 460, 800, 460, 5)
for y in (200, 270, 340, 410):
    for x in (90, 300, 520): body += AR(x, y, x + 110, y, '#5a9ac0', 4)
body += T(100, 505, 'near bank', 's') + T(100, 115, 'far bank', 's')
body += AR(250, 430, 270, 175, INK, 5, ) if False else ''
body += LN(300, 430, 520, 170, 4, INK, 'stroke-dasharray="10 8"') + T(525, 160, 'where it is going', 's', 'start', 19)
body += '<g transform="translate(410 300) rotate(-72)">' + P([(-70, -22), (50, -22), (80, 0), (50, 22), (-70, 22)], '#e8593b', 5) + R(-45, -14, 60, 28, '#fde3b5', 4, 3.5) + '</g>'
body += T(300, 305, 'ferry points a little', 's', 'end', 19) + T(300, 330, 'upstream', 's', 'end', 19)
body += E(640, 250, 22, 10, GRN, 3.5, -20) + LN(640, 250, 700, 250, 3, '#5a9ac0') + AR(660, 290, 740, 290, INK, 4) + T(600, 215, 'leaf drifts with', 's', 'start', 19) + T(600, 238, 'the water', 's', 'start', 19) if False else ''
body += E(630, 380, 24, 11, GRN, 3.5, -15) + T(630, 425, 'leaf', 's', sz=19) + AR(670, 380, 760, 380, INK, 5)
body += T(400, 560, 'The river carries the ferry and the leaf downstream', 's', sz=19) + T(740, 360, 'flow', 's', 'end', 19)
put(U, 'spot.1', body + title('A ferry on a river'))

# ================= rubber-band pull meter scale =================
U = 'sci.order-chaos.cause-and-effect.L4'
body = R(0, 0, 800, 600, '#eadfc6', 0, 0) + R(40, 70, 720, 36, '#8a6a4a', 6)
body += R(250, 106, 14, 24, '#8a929c', 3, 3.5)
body += PA('M257,130 C225,160 289,190 257,220 C225,250 289,280 257,310', 'none', 7, 'stroke="#d48a2a"')
body += R(318, 130, 64, 400, '#f6c744', 4, 4) + R(340, 130, 70, 400, '#f8f4e6', 0, 4)
for i in range(0, 21):
    y = 150 + i * 18; body += LN(340, y, 340 + (26 if i % 5 == 0 else 14), y, 3)
for y, lab in ((150, 'no pull'), (258, '250 g'), (366, '500 g')):
    body += LN(410, y, 520, y, 4, RED) + T(530, y + 7, lab, 's', 'start', 21)
body += R(238, 450, 38, 80, '#e8e8e0', 8, 4) + LN(257, 310, 257, 450, 4)
body += T(180, 580, 'rice packet', 's', 'middle', 19) + T(410, 580, 'paper strip, taped beside the band', 's', 'start', 18) if False else ''
body += T(257, 565, 'weight', 's', sz=19) + T(380, 565, 'paper scale', 's', sz=19)
body += PA('M330,150 L330,530', 'none', 0, 'stroke="none"')
put(U, 'setup.ch1.1', body + title('A paper scale beside the rubber band'))

# ================= thinking card =================
U = 'sci.mind.thinking-and-memory.L5'
words = 'rain falls on the dry red earth'.split()
body = R(80, 170, 640, 230, W, 14, 5) + LN(110, 215, 690, 215, 3, '#9ac6e8')
for k in range(1, 4): body += LN(110, 215 + k * 55, 690, 215 + k * 55, 2, '#cfe0ec')
body += T(400, 255, 'rain  falls  on  the', 't', sz=44) + T(400, 335, 'dry  red  earth', 't', sz=44)
body += T(400, 470, 'Eight words, with a space between each one', 's', sz=22)
body += ''.join(R(110 + i * 72, 520, 62, 16, [BLU, ORG][i % 2], 4, 3) for i in range(8))
put(U, 'setup.a3.0', body + title('The line on a card'))

# ================= frosted window =================
U = 'sci.light.transparent-opaque.L3'
body = R(0, 0, 800, 600, '#e9dfc4', 0, 0) + R(190, 60, 420, 480, '#b8a07a', 12) + R(215, 85, 370, 430, '#e9f2f4', 6, 4)
body += '<defs><filter id="bl"><feGaussianBlur stdDeviation="14"/></filter><clipPath id="wn"><rect x="217" y="87" width="366" height="426"/></clipPath></defs>'
body += '<g clip-path="url(#wn)"><g filter="url(#bl)"><ellipse cx="400" cy="400" rx="60" ry="90" fill="#4f9a4a"/><ellipse cx="340" cy="350" rx="40" ry="60" fill="#6fb85a" transform="rotate(-30 340 350)"/><ellipse cx="465" cy="340" rx="40" ry="60" fill="#5fae4a" transform="rotate(30 465 340)"/><rect x="370" y="440" width="60" height="100" fill="#8a6a3a"/></g>'
rn = random.Random(2)
for _ in range(300): body += C(rn.randint(217, 583), rn.randint(87, 513), rn.randint(1, 3), W, 0, 'opacity=".5"')
body += '</g>' + R(215, 85, 370, 430, 'none', 6, 4) + LN(400, 85, 400, 515, 5) + LN(215, 300, 585, 300, 5)
body += T(400, 575, 'Light comes through, but the plant is only a blur', 's', sz=20)
put(U, 'spot.0', body + title('A frosted bathroom window'))

# ================= drain grill blocked =================
U = 'sci.environment.pollution.L4'
body = R(0, 0, 800, 600, '#8a8f98', 0, 0)
for x in range(0, 800, 90): body += LN(x, 0, x, 600, 3, '#7a7f88')
body += R(120, 150, 560, 300, '#4a4f58', 14) + R(145, 175, 510, 250, '#2a2f38', 8, 3)
for i in range(11): body += R(160 + i * 45, 175, 14, 250, '#6b7380', 3, 3)
body += PA('M180,380 C220,300 300,290 360,330 C420,280 480,330 470,390 C400,430 250,430 180,380Z', '#eaf0f4', 4, 'fill-opacity=".85"') + PA('M450,260 C510,240 580,270 600,330 C580,390 500,370 470,330Z', '#b8d8ee', 4, 'fill-opacity=".8"')
for x, y, r in [(250, 200, 0), (330, 410, 30), (520, 400, -20), (580, 220, 10), (210, 300, 50)]: body += E(x, y, 26, 11, '#7aa84a', 3.5, r)
for k in range(9):
    a = k / 9 * 6.283; body += C(390 + math.cos(a) * 52, 255 + math.sin(a) * 26, 15, ['#f28c28', '#f6c744'][k % 2], 3)
body += PA('M338,258 C360,320 420,320 442,258', 'none', 4, 'stroke="#c0701a"')
body += T(400, 505, 'Plastic bags, leaves and a flower garland block the drain', 's', sz=20) + T(400, 538, 'seen from above', 's', sz=18)
put(U, 'spot.3', body + title('A clogged drain grill'))

# ================= solar panels on a flat roof =================
U = 'sci.energy.transfers.L4'
body = R(0, 0, 800, 600, '#cfe6f2', 0, 0) + R(0, 440, 800, 160, '#b8b4a6', 0, 0) + LN(0, 440, 800, 440, 5)
body += f'<circle cx="680" cy="110" r="38" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>' + ''.join(LN(680 + math.cos(a) * 52, 110 + math.sin(a) * 52, 680 + math.cos(a) * 68, 110 + math.sin(a) * 68, 6, '#f2a516') for a in [k * math.pi / 4 for k in range(8)])
for x in (130, 330, 540):
    body += R(x, 220, 90, 130, '#c8ced6', 6) + E(x + 45, 218, 45, 10, '#aeb6c0', 4) + R(x + 6, 232, 78, 118, 'none', 0, 0) + E(x + 45, 352, 45, 6, '#aeb6c0', 0, 0) + R(x + 15, 190, 60, 36, '#c8ced6', 5, 4)
body = body.replace('', '')
panels = ''
for k in range(5):
    x = 70 + k * 135
    panels += P([(x, 430), (x + 120, 430), (x + 120, 345), (x, 345)], '#2b5fa8', 5) + ''.join(LN(x + j * 30, 345, x + j * 30, 430, 2.5, '#8fb8e8') for j in range(1, 4)) + LN(x, 388, x + 120, 388, 2.5, '#8fb8e8') + LN(x + 20, 430, x + 20, 460, 5) + LN(x + 100, 430, x + 100, 460, 5)
body += panels + T(400, 505, 'A row of solar panels on a flat roof', 's') + T(400, 540, 'with water tanks behind', 's', sz=19)
put(U, 'spot.4', body + title('Solar panels on a roof'))

# ================= green film on a tank =================
U = 'sci.evolution.story-of-life.L2'
body = R(0, 0, 800, 600, '#cfe6f2', 0, 0) + R(0, 470, 800, 130, '#b8b4a6', 0, 0) + LN(0, 470, 800, 470, 4)
body += R(250, 100, 300, 370, '#3a3f4a', 20) + R(250, 100, 300, 370, 'none', 20) + R(310, 55, 180, 55, '#3a3f4a', 10)
body += PA('M250,230 C260,260 250,300 262,340 C300,370 330,350 370,380 C380,420 360,450 380,470 L250,470Z', '#4f9a3a', 0, 'opacity=".9"')
rn = random.Random(6)
for _ in range(70):
    x = rn.randint(252, 380); y = rn.randint(250, 468)
    if x < 262 + (y - 250) * .3 + 60: body += E(x, y, rn.randint(3, 9), rn.randint(2, 6), rn.choice(['#6fb85a', '#3a7a2a']), 0)
for x in (300, 380, 460): body += PA(f'M{x},120 L{x-6},180', 'none', 5, 'stroke="#7aa8d8"')
body += R(250, 100, 300, 370, 'none', 20, 5)
body += T(150, 300, 'green film', 's', 'middle', 22) + AR(190, 315, 270, 340, INK, 3) + T(640, 220, 'wet side of', 's', 'middle', 20) + T(640, 246, 'the water tank', 's', 'middle', 20)
body += T(400, 555, 'Tiny water-living cells make the green film', 's', sz=20)
put(U, 'spot.3', body + title('Green on a wet tank'))

# ================= cloth bag from an old sari on a door handle =================
U = 'sci.materials.what-is-it-made-of.L3'
body = R(0, 0, 800, 600, '#e9dfc4', 0, 0) + R(380, 80, 360, 500, '#b8895a', 8) + R(405, 105, 310, 175, '#c9965a', 6, 3) + R(405, 315, 310, 235, '#c9965a', 6, 3)
body += R(380, 270, 50, 22, '#8a929c', 8) + C(405, 281, 6, '#6b7380', 2) + R(395, 272, 110, 18, '#aeb6c0', 9, 4) if False else ''
body += R(420, 280, 120, 22, '#aeb6c0', 11, 4) + C(428, 291, 14, '#8a929c', 4)
body += PA('M470,290 C430,250 380,260 360,330', 'none', 9, 'stroke="#f6c744"')
body += PA('M470,290 C505,250 560,262 575,330', 'none', 9, 'stroke="#f6c744"')
body += P([(335, 320), (600, 320), (625, 520), (310, 520)], '#e8593b', 5)
body += R(310, 320, 315, 36, '#f6c744', 0, 0, 'transform="skewX(0)"')
for k in range(0, 9): body += P([(335 + k * 30, 332), (350 + k * 30, 350), (320 + k * 30, 350)], '#fde3b5', 2.5) if False else ''
body += P([(335, 320), (600, 320), (603, 340), (332, 340)], '#f6c744', 4) + P([(330, 490), (612, 490), (625, 520), (310, 520)], '#f6c744', 4)
for k in range(10): body += C(360 + k * 26, 415, 8, '#fde3b5', 2.5) if k % 2 == 0 else C(373 + k * 26, 445, 8, '#fde3b5', 2.5)
body += T(150, 170, 'made from an', 's', 'middle', 21) + T(150, 198, 'old sari', 's', 'middle', 21) + AR(190, 215, 320, 380, INK, 3)
body += T(150, 330, 'the straps hang', 's', 'middle', 20) + T(150, 356, 'on the handle', 's', 'middle', 20) + AR(210, 340, 360, 292, INK, 3)
body += T(400, 575, 'A finished cloth bag, ready to use again and again', 's', sz=19, fill=INK) if False else ''
put(U, 'setup.c2.2', body + title('A cloth bag on the door handle'))

# ================= four voice cards =================
U = 'sci.light.lasers.L5'
names = [('Colonel Kavitha', 'engineer', '#cfe6f7'), ('Fatima', 'teacher', '#fde3b5'), ('Dr. Anjali', 'physicist', '#e0f0d4'), ('Dr. Lakshmi', 'eye doctor', '#f2d6ec')]
body = R(30, 130, 740, 380, '#c9b79a', 14, 4)
for i, (n, role, col) in enumerate(names):
    x = 60 + i * 178; rot = [-3, 2, -2, 3][i]
    body += f'<g transform="rotate({rot} {x+80} 320)">' + R(x, 165, 160, 310, col, 8, 4) + T(x + 80, 210, n, 's', sz=19 if len(n) > 10 else 22) + T(x + 80, 238, role, 's', sz=17)
    for k in range(6): body += LN(x + 18, 280 + k * 28, x + 142 - (k % 3) * 20 - (24 if k == 2 or k == 5 else 0), 280 + k * 28, 4, '#8f8a7c')
    body += '</g>'
body += T(400, 565, 'Four cards, each with a name and two sentences', 's', sz=20)
put(U, 'setup.a3.0', body + title('Four voices on the table'))

# ================= lake with white froth =================
U = 'sci.environment.caring.L3'
body = R(0, 0, 800, 600, '#cfe6f2', 0, 0) + R(0, 330, 800, 270, '#9fd0ea', 0, 0)
body += PA('M0,330 C150,305 300,340 450,320 C600,300 700,330 800,320 L800,360 L0,360Z', '#9ac86a', 0)
body += R(0, 470, 800, 130, '#aab0b8', 0, 0) + LN(0, 470, 800, 470, 5) + LN(0, 535, 800, 535, 4, W, 'stroke-dasharray="40 30"')
body += PA('M0,360 C120,380 200,395 330,372 C460,395 600,385 800,368', 'none', 5)
rn = random.Random(9)
for k in range(46):
    x = 20 + k * 17 + rn.randint(-5, 5); y = 385 + math.sin(k / 3) * 8 + rn.randint(-6, 6); r = rn.randint(11, 22)
    body += C(x, y, r, W, 3, 'fill-opacity=".95"')
body += T(400, 250, 'White froth along the edge of the lake', 's', sz=22) + AR(400, 270, 380, 360, INK, 3)
body += T(400, 515, 'road', 's', sz=19, fill=W) if False else T(130, 508, 'road', 's', sz=21)
put(U, 'spot.5', body + title('Froth on a lake'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

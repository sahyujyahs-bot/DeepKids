"""Code-drawn set-up cards and spot-it pictures (batch h601) for Science units. Flat diagrams and plain everyday things;
nothing here is a real place or a lifelike animal or plant.
python3 app/build/drawings_py/map_h601.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK, text
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, WATER, GREY, LGREY, PAPER, SKIN, W = '#fff6e0', '#bfe3f5', '#9aa0b4', '#d9dce6', '#fffdf5', '#e9b48a', '#ffffff'
WOOD, RED, ORG, YEL, GREEN, BLUE = '#c9a778', '#e8593b', '#f28c28', '#f6c744', '#9ad07a', '#4aa3df'
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s): return T(400, 40, s, 't')
def txt(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def arrow(ps, col=INK, w=4):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); L = 11 + w * 2
    head = [(x1, y1), (x1 - L * math.cos(a - .45), y1 - L * math.sin(a - .45)), (x1 - L * math.cos(a + .45), y1 - L * math.sin(a + .45))]
    body = ps[:-1] + [(x1 - L * .6 * math.cos(a), y1 - L * .6 * math.sin(a))]
    return f'<polyline points="{pts(body)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/><polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def pointer(x, y, tx, ty): return ln(x, y, tx, ty, INK, 2.5)
def table_top(y=470, h=22): return rect(30, y, 740, h, WOOD, 4)
def pencil(x, y, ang=0, L_=110):
    return (f'<g transform="translate({x} {y}) rotate({ang})">' + rect(0, -9, L_, 18, YEL, 3.5) + poly([(0, -9), (-28, 0), (0, 9)], '#f3d9b0', 3.5)
            + poly([(-28, 0), (-17, -4), (-17, 4)], INK, 1) + rect(L_, -9, 16, 18, '#e8798a', 3.5) + '</g>')
def cup(x, yb, wt=120, wb=88, h=150, water=0.7, col='#eaf6fd', wcol=WATER):
    b = poly([(x - wt / 2, yb - h), (x + wt / 2, yb - h), (x + wb / 2, yb), (x - wb / 2, yb)], col, 4)
    lv = yb - h * water; wl = wb + (wt - wb) * water
    b += poly([(x - wl / 2, lv), (x + wl / 2, lv), (x + wb / 2 - 2, yb - 2), (x - wb / 2 + 2, yb - 2)], wcol, 0, 'fill-opacity=".85"')
    b += ln(x - wl / 2, lv, x + wl / 2, lv, '#5f9fd0', 3) + ln(x - wt / 2 + 12, yb - h + 14, x - wb / 2 + 14, yb - 24, W, 4)
    return b + pth(f'M{x-wt/2},{yb-h} L{x+wt/2},{yb-h}', 'none', 5)
def ruler(x, y, w, h=34, n=20, col='#f6d98a'):
    b = rect(x, y, w, h, col, 3.5, 3)
    for i in range(n + 1): b += ln(x + 8 + i * (w - 16) / n, y, x + 8 + i * (w - 16) / n, y + (16 if i % 5 == 0 else 10), INK, 2)
    return b
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int(h // 46)): b += ln(x + 22, y + 36 + k * 46, x + w - 12, y + 36 + k * 46, '#c9d8ee', 1.5)
    return b + ''.join(circ(x + 10, y + 24 + k * 56, 6, LGREY, 2.5) for k in range(int((h - 20) // 56)))
def tablegrid(x, y, colw, rowh, nrows, head_fill='#dfe9f7'):
    w = sum(colw); b = rect(x, y, w, rowh * nrows, W, 4) + rect(x, y, w, rowh, head_fill, 4)
    cx = x; cols = []
    for i, cw in enumerate(colw):
        if i: b += ln(cx, y, cx, y + rowh * nrows, INK, 3)
        cols.append(cx + cw / 2); cx += cw
    for r in range(1, nrows): b += ln(x, y + r * rowh, x + w, y + r * rowh, INK, 3)
    return b, (lambda r, c: (cols[c], y + r * rowh + rowh / 2 + 8))
def sun(x, y, r=36):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+8):.0f}" y1="{y+math.sin(a)*(r+8):.0f}" x2="{x+math.cos(a)*(r+22):.0f}" y2="{y+math.sin(a)*(r+22):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a')

# ---- order and chaos L4: two cups in front of white paper
U = 'sci.order-chaos.order-and-chaos.L4'
body = rect(130, 110, 540, 330, W, 4, 2, 'transform="rotate(-1.2 400 275)"') + table_top(440)
body += cup(280, 440, 130, 96, 170, .72) + cup(520, 440, 130, 96, 170, .72)
body += txt(280, 500, 'cup 1', 24) + txt(520, 500, 'cup 2', 24) + txt(400, 150, 'white paper', 22) + txt(400, 560, 'two clear cups of water in front of the paper', 20)
put(U, 'setup.a2.0', body + title('Cups in front of white paper'))

# pencil on a thread from a ruler between two books
def book_stack(x, y, w, n, cols):
    b = ''
    for i in range(n): b += rect(x, y - (i + 1) * 40, w, 40, cols[i % len(cols)], 4, 3) + ln(x + 10, y - (i + 1) * 40 + 12, x + w - 10, y - (i + 1) * 40 + 12, W, 3)
    return b
body = table_top(480) + book_stack(70, 480, 170, 7, ('#4a6fa5', '#c0584a', '#5aa17f')) + book_stack(560, 480, 170, 7, ('#c0584a', '#4a6fa5', '#e0a93a'))
body += ruler(130, 166, 540, 34, 26)
PL = 110
body += ln(400, 200, 400, 270, INK, 3) + pencil(400, 270 + PL + 16, -90, PL)
body += circ(400, 205, 5, INK, 2) + txt(600, 150, 'ruler', 22) + txt(155, 530, 'books', 22) + txt(645, 530, 'books', 22) + txt(440, 380, 'pencil', 22, a='start') + pointer(436, 372, 414, 360)
body += txt(400, 560, 'the ruler rests on two books; the thread is taped to it', 20)
put(U, 'setup.a3.2', body + title('Pencil hanging from the ruler'))

# ---- inside plants L4: balloon with tape
U = 'sci.plants.inside-plants.L4'
body = table_top(400) + pth('M120,370 q-70,0 -70,-40 q0,-40 70,-40 H680 q70,0 70,40 q0,40 -70,40Z', '#e8798a', 4)
body += pth('M110,310 q60,-14 120,-6', 'none', 5, '#f6b6c1')
body += rect(150, 330, 540, 24, '#f3e2b0', 3, 2, 'fill-opacity=".92"') + ''.join(ln(150 + k * 54, 330, 150 + k * 54, 354, '#d8c488', 2) for k in range(1, 10))
body += txt(190, 250, 'long balloon, lying flat', 22, a='start') + txt(400, 460, 'tape', 24) + pointer(400, 438, 400, 356)
body += txt(190, 530, 'a strip of tape runs along one side', 21, a='start')
put(U, 'setup.a2.0', body + title('Tape along one side'))

# ---- plant senses L4: two strips taped at each end, bowed
U = 'sci.plants.plant-senses.L4'
body = table_top(430)
body += pth('M130,380 Q400,150 670,380', 'none', 22, '#c9a778') + pth('M130,380 Q400,150 670,380', 'none', 14, '#f3d9b0')
body += pth('M130,380 H670', 'none', 22, INK) + pth('M130,380 H670', 'none', 14, '#a8c8ec')
for x in (130, 670): body += rect(x - 22, 346, 44, 62, '#f3e2b0', 3.5, 3, 'fill-opacity=".9"') + ln(x - 22, 377, x + 22, 377, '#d8c488', 2)
body += txt(400, 190, 'upper strip curves up', 22) + txt(400, 484, 'lower strip stays flat', 22, a='middle')
body += txt(150, 330, 'tape', 22, a='middle') + txt(650, 330, 'tape', 22, a='middle')
body += txt(400, 560, 'two strips taped together at each end make a bow', 20)
put(U, 'setup.a2.1', body + title('A bow from two strips'))

# ---- doppler: plane at the tip of a cone, protractor beside
U = 'sci.sound.doppler-and-shock.L5'
def plane(x, y, s=1):  # top view, nose to the right
    return (f'<g transform="translate({x} {y}) scale({s})">' + poly([(80, 0), (56, -11), (-70, -11), (-70, 11), (56, 11)], '#e9edf5', 3.5)
            + poly([(10, -11), (-30, -62), (-48, -62), (-26, -11)], '#c9ced9', 3.5) + poly([(10, 11), (-30, 62), (-48, 62), (-26, 11)], '#c9ced9', 3.5)
            + poly([(-70, -11), (-86, -30), (-96, -30), (-86, -11)], '#c9ced9', 3.5) + poly([(-70, 11), (-86, 30), (-96, 30), (-86, 11)], '#c9ced9', 3.5) + '</g>')
tipx, tipy = 330, 300; ang = 30; L_ = 270
ux, uy = -math.cos(math.radians(ang)), math.sin(math.radians(ang))
body = poly([(tipx, tipy), (tipx + ux * L_, tipy - uy * L_), (tipx + ux * L_, tipy + uy * L_)], '#dfe9f7', 3, 'fill-opacity=".7" stroke-dasharray="10 8"')
body += ln(tipx, tipy, tipx + ux * L_, tipy - uy * L_, BLUE, 6) + ln(tipx, tipy, tipx + ux * L_, tipy + uy * L_, BLUE, 6)
body += plane(tipx - 30, tipy, .75)
a0, r = 0, 70
body += pth(f'M{tipx-r*1.0:.0f},{tipy} A{r},{r} 0 0 1 {tipx-r*math.cos(math.radians(ang)):.0f},{tipy-r*math.sin(math.radians(ang)):.0f}', 'none', 4, RED)
# protractor: half disc, flat edge along the cone's lower line? keep it beside the figure
px, py, pr = 600, 330, 150
body += f'<path d="M{px-pr},{py} A{pr},{pr} 0 0 1 {px+pr},{py} Z" fill="#fdf2c4" fill-opacity=".9" stroke="{INK}" stroke-width="4"/>'
for d in range(0, 181, 10):
    c, s_ = math.cos(math.radians(d)), math.sin(math.radians(d)); l2 = 20 if d % 30 == 0 else 11
    body += ln(px - c * pr, py - s_ * pr, px - c * (pr - l2), py - s_ * (pr - l2), INK, 2)
body += circ(px, py, 6, INK, 2) + ln(px - pr, py, px + pr, py, INK, 4) + ln(px, py, px - math.cos(math.radians(ang)) * (pr + 20), py - math.sin(math.radians(ang)) * (pr + 20), BLUE, 5)
body += pth(f'M{px-60},{py} A60,60 0 0 1 {px-60*math.cos(math.radians(ang)):.0f},{py-60*math.sin(math.radians(ang)):.0f}', 'none', 4, RED)
body += txt(px, py + 40, 'protractor', 22) + txt(tipx - 100, tipy + 130, 'plane', 22) + txt(tipx + 10, tipy + 160, 'cone of sound', 22, a='start') + txt(tipx - 70, tipy - 90, 'angle', 22, col=RED) + txt(400, 560, 'measure the angle between the two lines', 20)
put(U, 'setup.p1.2', body + title('Measure the cone angle'))

# ---- sound moves L2: slack string and string bent round a door frame
U = 'sci.sound.sound-moves.L2'
def cupside(x, y, d):  # open end faces the middle (d=1 means open end to the right)
    return poly([(x, y - 20), (x, y + 20), (x - d * 50, y + 30), (x - d * 50, y - 30)], '#e9edf5', 4) + elp(x - d * 50, y, 9, 30, '#d6dbe8', 4) + circ(x, y, 3, INK, 1)
body = cupside(120, 150, 1) + cupside(680, 150, -1) + pth('M129,150 Q400,250 671,150', 'none', 3.5) + txt(400, 238, 'slack string', 22) 
body += rect(380, 330, 40, 150, '#c9a778', 4, 2) + txt(440, 380, 'door frame', 22, a='start')
body += cupside(120, 400, 1) + cupside(680, 400, -1) + pth('M129,400 L396,490 L671,400', 'none', 3.5)
body += txt(400, 528, 'the string bends round the edge', 22)
put(U, 'setup.a2.2', body + title('Slack string, then bent string'))

# ---- waves L5: harbour from above
U = 'sci.sound.waves.L5'
body = rect(40, 80, 720, 440, '#bfe3f5', 4, 6) + pth('M560,80 H760 V520 H560 Z', '#e8d9b0', 4)
body += pth('M470,100 Q380,300 470,500', 'none', 22, INK) + pth('M470,100 Q380,300 470,500', 'none', 14, '#aab0c0')
for k, y0 in enumerate((130, 210, 290, 370, 450)): body += pth(f'M70,{y0} q20,-14 40,0 t40,0 t40,0 t40,0', 'none', 4, '#5f9fd0')
body += arrow([(110, 270), (230, 270)], INK, 6)
body += '<ellipse cx="520" cy="300" rx="38" ry="150" fill="#e9f6fd" stroke="#5f9fd0" stroke-width="3" stroke-dasharray="8 8"/>'
body += pth('M490,150 q20,10 20,30 M490,450 q20,-10 20,-30', 'none', 3.5, '#5f9fd0')
body += txt(150, 495, 'waves come in', 22) + txt(342, 300, 'wall', 22) + txt(520, 300, 'calm', 20) + txt(520, 324, 'patch', 20) + txt(660, 130, 'land', 22) + txt(400, 560, 'a view from above', 20)
put(U, 'setup.ch1.1', body + title('A harbour with a curved wall'))

# ---- relativity L4: paper strip with 300 m, 3 km, 11 km
U = 'sci.space-time.relativity.L4'
x0, x1 = 50, 750; sc = (x1 - x0) / 11000
body = rect(x0, 270, x1 - x0, 60, '#fffdf5', 4, 3)
for m, lab in ((0, '0'), (300, '300 metres'), (3000, '3 kilometres'), (11000, '11 kilometres')):
    x = x0 + m * sc; body += ln(x, 250, x, 350, RED if m else INK, 5)
body += txt(x0 + 60, 410, '300 metres', 22, a='start') + pointer(x0 + 300 * sc, 372, x0 + 300 * sc, 340) + pointer(x0 + 60, 392, x0 + 300 * sc, 340)
body += txt(x0 + 3000 * sc, 230, '3 kilometres', 22) + txt(x1 - 20, 230, '11 kilometres', 22, a='end')
body += txt(x0, 230, 'start', 22, a='start')
body += rect(x0, 270, 300 * sc, 60, '#f6c744', 3.5) + rect(x0 + 300 * sc, 270, 2700 * sc, 60, '#a8d5ba', 3.5, 0, 'fill-opacity=".8"') + rect(x0 + 3000 * sc, 270, 8000 * sc, 60, '#cfe0f7', 3.5, 0, 'fill-opacity=".8"')
body += txt(400, 480, 'a long paper strip, marked to scale', 22) + txt(400, 520, 'the first mark sits very close to the start', 20)
put(U, 'setup.a3.2', body + title('One strip, three distances'))

# ---- space L4: ball half covered with sticky squares
U = 'sci.space-time.space.L4'
cx, cy, R = 400, 310, 190
body = f'<defs><clipPath id="hf"><rect x="{cx-R-10}" y="{cy-R-10}" width="{R+10}" height="{2*R+20}"/></clipPath><clipPath id="bl"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs>'
body += circ(cx, cy, R, '#e8593b', 4)
body += f'<g clip-path="url(#bl)"><g clip-path="url(#hf)">'
s_, g_ = 52, 6
for i in range(0, 5):
    for j in range(0, 8):
        x, y = cx - R + i * (s_ + g_), cy - R + j * (s_ + g_)
        body += f'<rect x="{x}" y="{y}" width="{s_}" height="{s_}" fill="{YEL}" stroke="#c9a02a" stroke-width="2.5"/>'
body += '</g></g>' + circ(cx, cy, R, 'none', 5)
body += txt(210, 100, 'sticky-note squares', 22) + pointer(250, 112, 280, 190) + txt(600, 200, 'bare ball', 22) + pointer(600, 214, 560, 270)
body += txt(80, 530, 'tiny gaps', 22, a='start') + pointer(160, 508, 266, 400) + txt(400, 570, 'the left half is covered with squares', 20)
put(U, 'setup.ch1.2', body + title('Half-covered ball'))

# ---- expanding when hot L3: cup in freezer, ice tray
U = 'sci.states.expanding-when-hot.L3'
body = rect(60, 80, 680, 450, '#e6f4fb', 5, 14) + rect(90, 110, 620, 390, '#d4ebf7', 3, 8)
body += rect(90, 420, 620, 16, '#bcd0dc', 3.5) + ''.join(pth(f'M{x},{y} l10,10 M{x+14},{y-2} l-8,8', 'none', 2.5, '#fff') for x, y in ((120, 130), (660, 140), (620, 250), (140, 300), (680, 330)))
body += elp(250, 414, 80, 14, '#f4f4f9', 4) + cup(250, 408, 100, 76, 150, .85)
body += poly([(450, 426), (690, 426), (668, 372), (472, 372)], '#9aa0b4', 4) + poly([(472, 372), (668, 372), (660, 388), (480, 388)], '#bfc3d3', 2.5)
for i in range(6): body += rect(484 + i * 30, 354, 24, 24, '#eaf8ff', 3, 4)
body += txt(250, 480, 'cup on its plate', 22) + txt(570, 480, 'ice cubes in a tray', 22) + txt(400, 150, 'inside the freezer', 22) + txt(400, 570, 'the cup stands on a plate', 20)
put(U, 'setup.p1.1', body + title('Cup and ice cubes in the freezer'))

# ---- properties of water L5: celery cut across
U = 'sci.states.properties-of-water.L5'
body = pth('M581,360 A200,200 0 0 0 219,360', 'none', 86, INK) + pth('M581,360 A200,200 0 0 0 219,360', 'none', 78, '#bfe0a0')
random.seed(5)
for k in range(11):
    th = math.radians(25 + k * 13); r_ = 200 + (-8 if k % 2 else 8)
    body += circ(400 + r_ * math.cos(th) * 1.0, 440 - r_ * math.sin(th), 9, '#d7263d', 2.5)
body += txt(400, 430, 'the cut end of the celery', 24) + txt(400, 470, 'a row of coloured dots', 22)
body += txt(400, 540, 'look closely at the dots in the cut end', 20)
put(U, 'setup.p1.2', body + title('Celery cut across'))

# ---- balls and ripples L3: 70 dots in stripes
U = 'sci.the-very-small.balls-and-ripples.L3'
random.seed(7)
body = rect(40, 240, 720, 130, '#fffdf5', 4, 4)
for b in range(7):
    cx_ = 95 + b * 102
    for k in range(10):
        body += circ(cx_ + random.uniform(-20, 20), 305 + random.uniform(-42, 42), 6.5, '#2a6eaf', 1.5)
body += txt(95, 215, 'a stripe of dots', 21, a='start') + pointer(125, 224, 100, 262) + txt(560, 215, 'empty gap', 21) + pointer(560, 224, 546, 280)
body += txt(400, 440, '70 dots on the strip', 24) + txt(400, 480, 'the dots gather in stripes with empty gaps between', 20)
put(U, 'setup.a4.3', body + title('Where the dots land'))

# ---- light as particles L5: HH HT TH TT
U = 'sci.the-very-small.light-as-particles.L5'
body = ''
for i, (c, w, col) in enumerate((('HH', 'alike', '#bfe5c8'), ('HT', 'different', '#fbd9a8'), ('TH', 'different', '#fbd9a8'), ('TT', 'alike', '#bfe5c8'))):
    y = 90 + i * 112
    body += rect(100, y, 190, 84, W, 4, 10) + plain(195, y + 58, c, 48, w=800) + arrow([(300, y + 42), (440, y + 42)], INK, 5) + rect(450, y, 250, 84, col, 4, 10) + plain(575, y + 55, w, 34, w=700)
put(U, 'setup.a1.2', body + title('Alike or different?'))

# ---- light as particles L5: chalk marks and ruler
U = 'sci.the-very-small.light-as-particles.L5'
body = rect(40, 100, 720, 330, '#8d93a8', 4, 6) + ln(110, 100, 110, 430, W, 8) + txt(110, 90, 'start line', 20, a='middle')
for x, y in ((220, 160), (260, 340), (290, 230), (330, 380), (350, 140), (400, 290), (440, 200), (500, 350), (560, 250)):
    body += ln(x, y - 14, x, y + 14, W, 6) + ln(x - 10, y, x + 10, y, W, 6)
body += ruler(110, 450, 600, 38, 30) + txt(110, 520, '0', 20) + txt(400, 560, 'chalk marks show where each marble stopped; the ruler measures how far', 19)
body += txt(620, 140, 'chalk mark', 22) + pointer(600, 150, 570, 238)
put(U, 'setup.a2.2', body + title('Marking where each marble stops'))

# ---- waste L3: bottom of a plastic bottle
U = 'sci.waste.reduce-reuse-recycle.L3'
body = circ(400, 310, 200, '#eaf6fd', 4)
for k in range(5):
    a = math.radians(-90 + k * 72); body += circ(400 + 138 * math.cos(a), 310 + 138 * math.sin(a), 52, '#d3ebf8', 3.5)
body += circ(400, 310, 110, '#f4fbff', 3.5)
tri = [(400 + 80 * math.cos(math.radians(t)), 310 + 80 * math.sin(math.radians(t))) for t in (-90, 30, 150)]
for i in range(3):
    (x0_, y0_), (x1_, y1_) = tri[i], tri[(i + 1) % 3]
    body += arrow([(x0_ + (x1_ - x0_) * .1, y0_ + (y1_ - y0_) * .1), (x0_ + (x1_ - x0_) * .9, y0_ + (y1_ - y0_) * .9)], INK, 5)
body += plain(400, 330, '1', 40, w=800)
body += txt(640, 130, 'small triangle', 22) + pointer(600, 140, 452, 252) + txt(640, 500, 'a number inside', 22) + pointer(590, 488, 424, 336)
body += txt(400, 570, 'the bottom of a plastic bottle, seen from underneath', 20)
put(U, 'spot.8', body + title('Look under the bottle'))

# ---- waste L4: notebook, written front and blank back
U = 'sci.waste.reduce-reuse-recycle.L4'
body = rect(60, 100, 330, 380, PAPER, 4, 8) + rect(410, 100, 330, 380, PAPER, 4, 8)
random.seed(3)
for k in range(8):
    y = 150 + k * 40; x = 95
    ln_w = random.choice((200, 230, 250, 180, 240))
    body += pth(f'M{x},{y} ' + ' '.join(f'q8,-16 16,0' if j % 2 == 0 else 'q8,16 16,0' for j in range(ln_w // 16)), 'none', 3, '#3a5aa5')
for k in range(8): body += ln(440, 160 + k * 40, 710, 160 + k * 40, '#c9d8ee', 1.5)
body += ln(400, 96, 400, 484, INK, 4) + txt(225, 540, 'written on', 22) + txt(575, 540, 'still blank', 22)
body += txt(400, 580, 'the blank pages at the back can be used again', 19)
put(U, 'spot.4', body + title('An old notebook'))

# ---- monsoon L4: table of fifteen rows
U = 'sci.weather.monsoon-and-oceans.L4'
tb, c = tablegrid(130, 66, [90, 160, 160, 160], 29, 16)
body = tb
for i, h in enumerate(('#', 'Rain', 'Wind', 'Cloud')): body += plain(*c(0, i), h, 19, w=800).replace('<text', '<text dy="-2"')
for r in range(1, 16): body += plain(*c(r, 0), r, 17).replace('<text', '<text dy="-2"')
body += pencil(40, 520, -35, 50)
put(U, 'setup.p1.2', body + title('Fifteen rows to fill in'))

# ---- monsoon L5: tray on towel with 2 cm of water and a ruler
U = 'sci.weather.monsoon-and-oceans.L5'
body = rect(70, 440, 660, 40, '#e8798a', 4, 6) + ''.join(ln(70 + k * 66, 440, 70 + k * 66, 480, W, 4) for k in range(1, 10))
body += poly([(110, 440), (110, 280), (150, 280), (150, 400), (650, 400), (650, 280), (690, 280), (690, 440)], '#c0c6d4', 4)
body += rect(150, 340, 500, 60, WATER, 0, 0, 'fill-opacity=".9"') + ln(150, 340, 650, 340, '#5f9fd0', 3)
# ruler standing in the tray, 30 px = 1 cm; 0 at the tray floor (y=400)
body += rect(560, 220, 52, 180, '#f6d98a', 3.5, 3)
for i in range(0, 7):
    y = 400 - i * 30; body += ln(560, y, 580, y, INK, 2.5) + plain(596, y + 6, i, 16, w=700)
body += txt(240, 262, 'tray', 22) + pointer(240, 270, 130, 330) + txt(300, 320, 'water 2 cm deep', 22) + pointer(380, 328, 440, 360) + txt(640, 190, 'ruler', 22) + pointer(630, 198, 612, 240) + txt(400, 520, 'towel', 22) + txt(400, 570, 'a tray on a towel, with 2 centimetres of water', 20)
put(U, 'setup.a1.0', body + title('Water in the tray'))

# ---- monsoon L5: floating lids and sponge strips
U = 'sci.weather.monsoon-and-oceans.L5'
body = rect(80, 140, 640, 300, '#8fb0c9', 5, 12) + rect(100, 160, 600, 260, WATER, 3, 6)
for x, y in ((290, 230), (400, 340), (500, 240), (600, 330)): body += circ(x, y, 34, '#e8593b', 4) + circ(x, y, 22, '#f0765b', 2.5)
for x in (100, 668):
    body += rect(x, 160, 32, 260, '#f3d27a', 4, 3)
    for j in range(7):
        for i in range(2): body += circ(x + 9 + i * 14, 180 + j * 36 + (i * 12), 4, '#d9ad3b', 0)
body += txt(116, 128, 'sponge', 21, a='start') + txt(684, 128, 'sponge', 21, a='end') + txt(400, 480, 'floating lids', 22) + pointer(400, 456, 400, 378) + txt(400, 570, 'a tray from above: lids float on the water, a sponge strip at each end', 19)
put(U, 'setup.ch1.2', body + title('Lids on the water'))

# ---- weather L4: game table
U = 'sci.weather.weather.L4'
body = ''
for i in range(24):
    x, y = 50 + (i % 6) * 66, 110 + (i // 6) * 92
    body += rect(x, y, 56, 80, '#9ec9ea', 3.5, 6) + circ(x + 28, y + 40, 12, '#e7f3fb', 2.5)
for i in range(8): body += rect(50 + i * 52, 100 + 4 * 92 + 40, 44, 66, '#f6b66a', 3.5, 6) + circ(50 + i * 52 + 22, 100 + 4 * 92 + 40 + 33, 9, '#fff0d4', 2.5)
body += notebook(480, 110, 270, 330)
for k in range(5): body += ln(500, 196 + k * 46, 730, 196 + k * 46, INK, 2)
body += txt(190, 98, '24 day cards', 22) + txt(240, 494, '8 weather cards', 22) + txt(615, 480, 'score sheet', 22)
put(U, 'setup.g1.0', body + title('Ready to play'))

# ---- wind and air L3: open shop freezer with mist
U = 'sci.weather.wind-and-air.L3'
body = rect(170, 100, 460, 180, '#f4f7fb', 4, 8) + rect(190, 118, 420, 144, '#e3ebf5', 2.5, 4) + rect(350, 262, 100, 20, '#9aa0b4', 3.5)
body += poly([(150, 400), (650, 400), (650, 500), (150, 500)], '#c9ced9', 4) + poly([(120, 290), (680, 290), (650, 400), (150, 400)], '#f4f7fb', 4)
body += poly([(150, 290), (650, 290), (630, 340), (170, 340)], '#aac9e0', 3) + rect(150, 500, 40, 30, '#7a7f95', 3.5) + rect(610, 500, 40, 30, '#7a7f95', 3.5)
body += pth('M120,290 H680', 'none', 8)
for x0 in (230, 330, 430, 520):
    body += pth(f'M{x0},330 q-20,40 10,70 q30,30 -6,60', 'none', 9, '#cfe6f5') + pth(f'M{x0+30},325 q20,40 -8,72', 'none', 6, '#e6f2fa')
body += txt(400, 80, 'lid lifted up', 22) + txt(650, 200, 'mist slides', 20, a='start') + txt(650, 226, 'over the edge', 20, a='start') + pointer(690, 236, 560, 372) + txt(400, 570, 'a shop freezer with its lid open', 20)
put(U, 'spot.4', body + title('An open freezer'))

# ---- inside a cell L5: curd pot
U = 'sci.what-is-life.inside-a-cell.L5'
body = rect(60, 430, 680, 36, WOOD, 4, 3)
body += pth('M240,400 Q220,300 270,260 Q330,235 400,235 Q470,235 530,260 Q580,300 560,400 Q540,432 400,432 Q260,432 240,400Z', '#c0584a', 4)
body += elp(400, 250, 140, 30, '#a8473b', 4) + elp(400, 252, 124, 22, '#fffdf5', 3.5)
body += pth('M432,252 L520,124', 'none', 16, INK) + pth('M432,252 L520,124', 'none', 9, '#c9ced9') + elp(528, 112, 10, 18, '#c9ced9', 3.5, 28)
body += txt(150, 320, 'clay pot', 22) + pointer(205, 326, 245, 340) + txt(650, 250, 'set curd', 22) + pointer(610, 256, 505, 254) + txt(640, 130, 'spoon', 22) + pointer(610, 140, 540, 150)
body += txt(400, 510, 'kitchen shelf', 20) + txt(400, 570, 'a pot of set curd with a spoon standing in it', 20)
put(U, 'spot.1', body + title('A pot of curd'))

# ---- signs of life L4: diya and katori
U = 'sci.what-is-life.signs-of-life.L4'
body = rect(130, 90, 540, 330, '#bfe3f5', 6, 4) + ln(400, 90, 400, 420, INK, 5) + ln(130, 255, 670, 255, INK, 5) + rect(100, 420, 600, 40, '#c9bfae', 4, 3)
body += '<g transform="translate(320 420) scale(1.5) translate(-320 -420)">' + pth('M250,420 Q255,380 320,378 Q385,380 390,420Z', '#c0584a', 4) + pth('M250,392 q-32,-12 -34,-30 q18,6 48,12', '#c0584a', 4) + elp(320, 380, 56, 7, '#a8473b', 3)
body += pth('M320,376 Q298,340 320,296 Q342,340 320,376Z', '#ffb43c', 3.5) + pth('M320,370 Q310,346 320,326 Q330,346 320,370Z', '#fff2a8', 2.5) + '</g>'
body += '<g transform="translate(548 420) scale(1.5) translate(-548 -420)">' + pth('M520,420 Q510,372 548,372 Q586,372 576,420Z', '#d3d8e4', 4) + elp(548, 372, 38, 8, '#eef0f6', 3.5) + '</g>'
body += txt(320, 500, 'diya', 22) + txt(548, 500, 'katori', 22) + txt(265, 130, 'window', 22) + txt(400, 570, 'a diya burning on the ledge, a small steel katori beside it', 20)
put(U, 'spot.0', body + title('A diya on the window ledge'))

# ---- signs of life L4: geyser
U = 'sci.what-is-life.signs-of-life.L4'
body = ''.join(rect(x, y, 100, 100, '#e8f1f6', 2, 0) for x in range(0, 800, 100) for y in range(60, 560, 100) if y < 500)
body += rect(260, 140, 280, 330, '#f4f7fb', 5, 24) + rect(300, 100, 22, 44, '#c9ced9', 4, 3) + rect(480, 100, 22, 44, '#c9ced9', 4, 3) + rect(370, 468, 22, 50, '#c9ced9', 4, 3)
body += circ(340, 230, 16, RED, 4) + circ(340, 230, 28, 'none', 2.5, 'stroke-opacity=".4"')
body += circ(440, 340, 62, W, 4) + ''.join(ln(440 + 50 * math.cos(math.radians(a)), 340 + 50 * math.sin(math.radians(a)), 440 + 60 * math.cos(math.radians(a)), 340 + 60 * math.sin(math.radians(a)), INK, 3) for a in range(150, 391, 30))
body += ln(440, 340, 440 + 44 * math.cos(math.radians(-60)), 340 + 44 * math.sin(math.radians(-60)), RED, 6) + circ(440, 340, 7, INK, 2)
body += txt(210, 232, 'small red light', 21, a='end') + pointer(216, 232, 322, 230) + txt(640, 340, 'temperature', 21, a='start') + txt(640, 366, 'dial', 21, a='start') + pointer(634, 346, 506, 340) + txt(400, 584, 'a geyser on a bathroom wall', 20)
put(U, 'spot.5', body + title('A geyser'))

# ---- animal communication L5: notebook table
U = 'sci.animal-behaviour.animal-communication.L5'
body = notebook(70, 70, 660, 470)
tb, c = tablegrid(120, 110, [220, 360], 70, 6)
body += tb
for i, h in enumerate(('Call name', 'Short note')): body += plain(*c(0, i), h, 26, w=800).replace('<text', '<text dy="-2"')
body += pencil(620, 520, -30, 60)
put(U, 'setup.a1.1', body + title('A table for the calls'))

# ---- chemical reactions L5: apple pieces, pale to brown
U = 'sci.changes.chemical-reactions.L5'
body = ''
cols = ('#fbf6d8', '#f0e3b0', '#dcc084', '#b98d53', '#7d5230')
for i, col in enumerate(cols):
    x = 110 + i * 145
    body += f'<g transform="translate({x} 250)">' + pth('M-52,-10 A52,52 0 0 0 52,-10 Z', col, 4) + pth('M-52,-10 A52,52 0 0 0 52,-10', 'none', 8, '#c0584a').replace('stroke-width="8"', 'stroke-width="6"') + pth('M-52,-10 H52', 'none', 4) + circ(0, 6, 6, '#6b4a2b', 2) + '</g>'
    body += rect(x - 36, 340, 72, 50, col, 3.5, 6) + plain(x, 430, i + 1, 24, w=700)
body += arrow([(80, 500), (720, 500)], INK, 5) + txt(100, 475, 'just cut', 21, a='start') + txt(700, 475, 'later', 21, a='end')
body += txt(400, 160, 'apple pieces, left in the air', 22) + txt(400, 330, '', 1) + txt(400, 560, 'a colour mark beside each piece records its colour', 19)
put(U, 'setup.ch1.2', body + title('Apple pieces turn brown'))

# ---- reversible and irreversible L5: two bowls
U = 'sci.changes.reversible-and-irreversible.L5'
def bowl(x, y, w=240, h=120):
    return pth(f'M{x-w/2},{y-h*.4} Q{x-w/2},{y+h*.5} {x},{y+h*.5} Q{x+w/2},{y+h*.5} {x+w/2},{y-h*.4}Z', '#e9edf5', 4)
body = ''
for x in (210, 590):
    body += bowl(x, 330) + pth(f'M{x-117},{300} Q{x},{316} {x+117},300 L{x+112},{330} Q{x},{385} {x-112},{330}Z', '#a8d5f0', 0).replace('stroke-width="0"', 'stroke-width="0" opacity=".9"') + elp(x, 292, 120, 14, '#8fc7ec', 3.5) + pth(f'M{x-120},{292} Q{x-120},{390} {x},{390} Q{x+120},{390} {x+120},{292}', 'none', 4)
body += poly([(170, 296), (190, 270), (230, 268), (252, 292), (240, 320), (190, 326)], '#b9885a', 4) + pth('M190,290 l10,8 M222,282 l8,12', 'none', 2.5, '#8a6238')
body += pth('M540,300 Q545,275 590,274 Q635,275 640,300 Q620,320 590,320 Q560,320 540,300Z', '#c0584a', 4) + pth('M542,290 q-18,-6 -20,-18 q14,2 28,8', '#c0584a', 4) + elp(590, 292, 40, 8, '#a8473b', 3)
body += txt(210, 450, 'dry clay lump', 24) + txt(590, 450, 'fired diya', 24) + txt(400, 530, 'each goes into its own bowl of water', 21)
put(U, 'setup.p1.1', body + title('Two bowls of water'))

# ---- chemistry bonds L4: salt dabba with clumped salt
U = 'sci.chemistry.bonds.L4'
body = rect(150, 290, 500, 180, '#d3d8e4', 5, 14) + rect(150, 290, 500, 20, '#c0c6d4', 4, 6) + elp(400, 290, 250, 36, '#eef0f6', 5)
body += elp(400, 292, 232, 28, '#ffffff', 3)
random.seed(11)
for k in range(22):
    x, y = 250 + random.uniform(0, 300), 280 + random.uniform(0, 24); r = random.uniform(8, 16)
    body += poly([(x - r, y), (x - r * .3, y - r * .9), (x + r * .6, y - r * .7), (x + r, y + r * .2), (x, y + r * .6)], '#f4f6fa', 2.5)
body += ln(470, 290, 590, 120, '#c9ced9', 14).replace('stroke-width="14"', 'stroke-width="14"') + pth('M472,288 L586,126', 'none', 16, INK) + pth('M472,288 L586,126', 'none', 9, '#c9ced9') + elp(594, 112, 10, 18, '#c9ced9', 3.5, 30)
body += txt(180, 225, 'lumpy, clumped salt', 22, a='start') + pointer(250, 235, 290, 272) + txt(630, 180, 'spoon', 22, a='start') + txt(400, 520, 'salt dabba', 22) + txt(400, 570, 'a spoon standing in an open dabba of lumpy salt', 19)
put(U, 'spot.4', body + title('A dabba of salt'))

# ---- zero L3: shop shelf with price tags
U = 'sci.nothing-and-forever.zero.L3'
def tag(x, y, label):
    return ln(x, y, x + 6, y + 30, INK, 2.5) + poly([(x - 34, y + 30), (x + 46, y + 30), (x + 46, y + 78), (x - 34, y + 78)], W, 3.5) + circ(x + 6, y + 38, 4, '#e0d9c8', 1.5) + plain(x + 6, y + 66, label, 22, w=800)
body = rect(60, 130, 680, 420, '#e7d3ab', 5, 4) + rect(60, 330, 680, 16, WOOD, 4) + rect(60, 534, 680, 16, WOOD, 4)
# top shelf: small packet; middle: jar; (the bottom shelf holds a big tin)
body += poly([(150, 330), (150, 240), (180, 228), (210, 240), (210, 330)], '#e8593b', 4) + rect(160, 262, 40, 26, '#fff6e0', 2.5, 3)
body += tag(180, 250, '₹10').replace('<polygon', '<polygon', 1)
body += rect(330, 250, 110, 80, '#c0584a', 4, 8) + rect(350, 232, 70, 20, '#7a7f95', 4, 4) + rect(345, 270, 80, 40, '#fff6e0', 2.5, 4) + tag(390, 245, '₹100')
body += rect(540, 400, 140, 134, '#4a6fa5', 4, 8) + rect(535, 386, 150, 20, '#2f4c78', 4, 5) + rect(560, 440, 100, 50, '#fff6e0', 2.5, 4) + tag(610, 420, '₹1,000')
body += txt(400, 100, 'a shop shelf with price tags', 22) + txt(400, 584, 'each item has its price on a paper tag', 19)
put(U, 'spot.5', body + title('Prices on a shelf'))

# ---- maps and directions L3: 2BHK plan
U = 'sci.planet-earth.maps-and-directions.L3'
body = ''
rooms = (('Bedroom 1', '12 × 12 ft', 100, 90, 192, 192), ('Bedroom 2', '11 × 12 ft', 292, 90, 176, 192), ('Bath', '6 × 6 ft', 468, 90, 96, 96), ('Bath', '6 × 6 ft', 468, 186, 96, 96),
         ('Kitchen', '8 × 12 ft', 564, 90, 128, 192), ('Hall', '18 × 11 ft', 100, 282, 288, 176), ('Dining', '13 × 11 ft', 388, 282, 208, 176), ('Balcony', '6 × 11 ft', 596, 282, 96, 176))
for nm, dm, x, y, w, h in rooms:
    body += rect(x, y, w, h, '#fffdf5' if nm != 'Balcony' else '#e3f0df', 5)
    body += plain(x + w / 2, y + h / 2 - 2, nm, 19 if w > 100 else 17, w=800) + plain(x + w / 2, y + h / 2 + 22, dm, 16 if w > 100 else 14, w=500)
body += txt(400, 510, 'room sizes are marked in feet', 21) + txt(400, 560, 'an example plan: 2 bedrooms, a hall and a kitchen', 19)
put(U, 'spot.3', body + title('A 2BHK flat plan'))

# ---- volcanoes L4: wet grinder from above
U = 'sci.planet-earth.volcanoes-and-earthquakes.L4'
random.seed(2)
body = circ(400, 310, 240, '#c9ced9', 5) + circ(400, 310, 210, '#aab0c0', 3) + f'<defs><clipPath id="gr"><circle cx="400" cy="310" r="190"/></clipPath></defs>' + circ(400, 310, 190, '#8d93a2', 4)
body += '<g clip-path="url(#gr)">' + ''.join(circ(400 + random.uniform(-190, 190), 310 + random.uniform(-190, 190), random.uniform(2, 5), random.choice(('#2b2f45', '#d9dce6', '#5b6076', '#f2f2f2')), 0) for _ in range(380)) + '</g>'
body += circ(400, 310, 190, 'none', 4)
body += rect(250, 230, 150, 54, '#7b8196', 4, 14, 'transform="rotate(-18 400 310)"') + rect(400, 340, 150, 54, '#7b8196', 4, 14, 'transform="rotate(-18 400 310)"')
body += circ(400, 310, 20, '#c9ced9', 4)
body += txt(110, 110, 'steel drum', 22) + pointer(150, 120, 210, 200) + txt(650, 110, 'speckled granite', 22) + pointer(660, 122, 560, 330) + txt(110, 540, 'roller stone', 22) + pointer(170, 525, 280, 270) + txt(400, 585, 'a stone wet grinder, seen from above', 19)
put(U, 'spot.1', body + title('A wet grinder'))

# ---- chance L4: window with rain, pencil circling R
U = 'sci.order-chaos.chance.L4'
body = rect(60, 100, 380, 400, '#9aa0b4', 6, 4) + rect(76, 116, 348, 368, '#b8bdca', 3) + ln(250, 116, 250, 484, INK, 6) + ln(76, 300, 424, 300, INK, 6)
random.seed(4)
for _ in range(36):
    x, y = random.uniform(90, 410), random.uniform(126, 460); body += ln(x, y, x - 8, y + 26, '#4f78a8', 3.5)
body += rect(70, 500, 360, 20, WOOD, 4, 2)
body += rect(500, 190, 220, 220, PAPER, 4, 8) + plain(610, 345, 'R', 150, w=800) + elp(610, 300, 70, 82, 'none', 6, 8).replace(f'stroke="{INK}"', f'stroke="{RED}"') + pencil(655, 450, -135, 70)
body += txt(250, 80, 'grey sky, rain falling', 22) + txt(610, 170, 'circle the R', 22) + txt(400, 570, 'look outside, then mark the page', 19)
put(U, 'setup.p1.2', body + title('Rain outside the window'))

# ---- order and chaos L4: bus window, two raindrops
U = 'sci.order-chaos.order-and-chaos.L4'
body = rect(100, 90, 600, 420, '#6b7288', 7, 40) + rect(130, 120, 540, 360, '#aeb6c8', 4, 24)
random.seed(8)
for _ in range(60): body += circ(random.uniform(150, 650), random.uniform(140, 460), random.uniform(2, 4), '#dfe8f4', 0)
def drop(x, y, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">' + pth('M0,-26 C14,-6 18,6 18,14 A18,18 0 0 1 -18,14 C-18,6 -14,-6 0,-26Z', '#e8f3fb', 3.5) + pth('M-8,6 q0,8 6,10', 'none', 3, W) + '</g>'
body += pth('M260,150 C250,230 290,260 270,330 C255,390 300,400 296,430', 'none', 9, '#d1dcea') + drop(296, 440, 8)
body += pth('M520,150 C535,210 500,250 540,300 C575,345 620,350 650,390', 'none', 9, '#d1dcea') + drop(650, 398, -50)
body += txt(215, 440, 'drop 1', 22) + txt(560, 440, 'drop 2', 22)
body += txt(400, 570, 'two raindrops running down the glass', 19)
put(U, 'spot.5', body + title('A bus window in the rain'))

# ---- waves L3: a drop in a steel bucket
U = 'sci.sound.waves.L3'
body = poly([(210, 300), (590, 300), (550, 520), (250, 520)], '#c9ced9', 4) + elp(400, 300, 190, 46, '#8fc7ec', 4) + elp(400, 300, 190, 46, 'none', 5)
for rx, ry in ((30, 7), (70, 16), (112, 26), (154, 36)): body += f'<ellipse cx="400" cy="300" rx="{rx}" ry="{ry}" fill="none" stroke="#fff" stroke-width="3.5"/>'
body += pth('M215,310 Q210,330 250,520', 'none', 0) + ln(238, 330, 262, 500, W, 6).replace('stroke-linecap="round"', 'stroke-linecap="round" opacity=".6"')
body += pth('M400,120 C412,142 416,152 416,160 A16,16 0 0 1 384,160 C384,152 388,142 400,120Z', '#8fc7ec', 3.5) + arrow([(400, 190), (400, 242)], INK, 4)
body += txt(150, 150, 'a drop falls', 22) + pointer(215, 150, 376, 150) + txt(130, 250, 'rings spread out', 22, a='start') + pointer(200, 262, 330, 296) + txt(400, 570, 'a steel bucket of still water', 20)
put(U, 'spot.0', body + title('A drop in a bucket'))

# ---- water cycle L5: cold bottle with drops, misted mirror
U = 'sci.water.water-cycle.L5'
body = rect(60, 470, 680, 24, WOOD, 4, 3)
body += rect(130, 210, 130, 260, '#c9ced9', 5, 18) + rect(160, 150, 70, 64, '#c9ced9', 5, 8) + rect(155, 130, 80, 24, '#7a7f95', 4, 6) + ln(148, 250, 148, 430, W, 7)
random.seed(1)
for _ in range(34): body += circ(random.uniform(148, 242), random.uniform(236, 456), random.uniform(3, 5.5), '#eaf6fd', 1.8)
body += rect(380, 130, 300, 340, '#f4f7fb', 6, 10) + rect(400, 150, 260, 300, '#d9e6ee', 3) + f'<rect x="400" y="150" width="260" height="300" fill="#fff" fill-opacity=".62"/>'
for _ in range(120): body += circ(random.uniform(404, 656), random.uniform(154, 446), random.uniform(1.5, 3), '#fff', 0)
body += txt(195, 520, 'cold steel bottle', 22) + txt(530, 520, 'misted mirror', 22) + txt(400, 570, 'drops on the outside of the bottle; a fog on the mirror', 19)
put(U, 'spot.1', body + title('Drops and mist'))

# ---- water cycle L5: wet cloth and dry cloth on a line
U = 'sci.water.water-cycle.L5'
body = rect(80, 120, 14, 400, '#7a5b3a', 4, 3) + rect(706, 120, 14, 400, '#7a5b3a', 4, 3) + pth('M94,150 Q400,176 706,150', 'none', 4)
# dry cloth: hangs straight
body += poly([(170, 160), (170, 340), (190, 346), (210, 340), (230, 346), (250, 340), (260, 160)], '#f2e6b8', 4)
body += ''.join(rect(x, 148, 10, 28, '#c0584a', 2.5, 2) for x in (178, 244))
# wet cloth: darker, blowing to the right
body += pth('M440,164 L580,160 C612,230 640,300 650,350 C620,356 600,336 570,344 C540,354 520,334 490,344 C470,350 455,340 448,330 C446,260 442,210 440,164Z', '#7fa7d4', 4)
body += ''.join(rect(x, 148, 10, 28, '#c0584a', 2.5, 2) for x in (452, 560))
for x, y in ((470, 360), (520, 372), (590, 368), (630, 380)): body += pth(f'M{x},{y-8} C{x+8},{y} {x+10},{y+4} {x+10},{y+7} A10,10 0 0 1 {x-10},{y+7} C{x-10},{y+4} {x-8},{y} {x},{y-8}Z', '#a8d5f0', 2.5)
for y in (230, 280, 330): body += arrow([(310, y), (400, y)], '#8a95aa', 4)
body += txt(215, 410, 'dry cloth', 22) + txt(535, 440, 'wet cloth', 22) + txt(355, 205, 'wind', 22) + txt(400, 570, 'a dry cloth and a wet cloth on a line, with wind blowing', 19)
put(U, 'spot.4', body + title('Cloths on a line'))

# ---- sun moon stars L4: calendar with dates circled red and blue
U = 'sci.sky.sun-moon-stars.L4'
body = rect(110, 80, 580, 430, PAPER, 5, 10) + rect(110, 80, 580, 70, '#e8798a', 5, 10) + ''.join(circ(190 + k * 140, 76, 9, LGREY, 3) for k in range(4))
body += plain(400, 128, 'Holidays', 32, '#ffffff', w=800)
RINGS = {3: RED, 8: BLUE, 12: RED, 19: BLUE, 24: RED, 26: BLUE}
for d in range(1, 31):
    cx_, cy_ = 160 + ((d - 1) % 7) * 80, 200 + ((d - 1) // 7) * 62
    body += plain(cx_, cy_ + 8, d, 22, w=600)
    if d in RINGS: body += f'<circle cx="{cx_}" cy="{cy_}" r="25" fill="none" stroke="{RINGS[d]}" stroke-width="5"/>'
body += txt(400, 550, 'some dates circled in red, some in blue', 21)
put(U, 'spot.3', body + title('A holiday list'))

# ---- more senses L5: phone screen with a bright purple-white spot
U = 'sci.senses.more-senses.L5'
body = f'<defs><radialGradient id="gl"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#e6ccff"/><stop offset="1" stop-color="#8a4fb3" stop-opacity="0"/></radialGradient></defs>'
body += rect(250, 70, 300, 480, '#2b2f45', 5, 34) + rect(268, 110, 264, 400, '#141829', 3, 8) + circ(400, 90, 6, '#6a6f8a', 1.5)
body += rect(380, 330, 40, 160, '#3b3f55', 3.5, 14) + rect(386, 336, 28, 40, '#2b2f45', 2.5, 8) + circ(400, 380, 36, 'url(#gl)', 0)
body += circ(400, 332, 70, 'url(#gl)', 0) + circ(400, 332, 12, '#ffffff', 0)
body += txt(640, 230, 'bright purple-white', 22) + txt(640, 258, 'spot', 22) + pointer(610, 266, 428, 322) + txt(150, 440, "remote's tip", 22) + pointer(170, 430, 382, 380) + txt(400, 580, "the phone camera is pointed at the remote's tip", 19)
put(U, 'setup.a3.1', body + title('What the phone screen shows'))

# ---- birth of the solar system L5: spoon pouring a mixture onto a tray
U = 'sci.sky.birth-of-solar-system.L5'
body = poly([(110, 470), (690, 470), (650, 540), (150, 540)], '#c9ced9', 5) + rect(130, 440, 540, 40, '#aab0c0', 4, 4)
body += poly([(150, 470), (650, 470), (680, 462), (120, 462)], '#e1e4ec', 3)
random.seed(6)
GR = ('#fffdf5', '#f0c94a', '#e8d6a0')
for _ in range(120):
    x = 292 + random.gauss(0, 60); y = 466 - max(0, 40 * math.exp(-((x - 292) / 60) ** 2)) * random.random()
    body += circ(x, y - random.uniform(0, 6), 3.5, random.choice(GR), 1.2)
for k in range(46):
    t = k / 46; x = 262 + random.uniform(-4, 4) + t * 28; y = 205 + t * 255
    body += circ(x, y, 3.5, random.choice(GR), 1.2)
body += f'<g transform="translate(250 170) rotate(-30)">' + poly([(0, 0), (140, -12), (140, 12)], '#c9ced9', 4) + elp(-8, 0, 44, 32, '#d9dce6', 4) + '</g>'
body += txt(430, 250, 'spoon pouring from the top', 21, a='start') + txt(630, 420, 'tray', 22) + txt(400, 585, 'rice, dal and semolina, mixed, fall onto the tray', 19)
put(U, 'setup.ch1.1', body + title('Pouring the mixture'))

# ---- evaporation L3: steamer lid with drops under it
U = 'sci.states.evaporation-and-condensation.L3'
body = pth('M130,330 Q130,170 400,170 Q670,170 670,330Z', '#d3d8e4', 5) + rect(370, 120, 60, 40, '#7a7f95', 4, 10) + rect(110, 326, 580, 22, '#aab0c0', 4, 6)
random.seed(9)
for x in range(170, 640, 52):
    for _ in range(2):
        xx = x + random.uniform(-14, 14); yy = random.uniform(352, 390); r = random.uniform(7, 10)
        body += pth(f'M{xx},{yy-r*1.6} C{xx+r*.8},{yy-r*.4} {xx+r},{yy-r*.2} {xx+r},{yy} A{r},{r} 0 0 1 {xx-r},{yy} C{xx-r},{yy-r*.2} {xx-r*.8},{yy-r*.4} {xx},{yy-r*1.6}Z', '#a8d5f0', 2.5)
body += txt(400, 120 - 40, 'steamer lid', 22) + txt(400, 450, 'drops of water hanging under the lid', 22) + pointer(400, 424, 400, 404) + txt(400, 570, 'the lid of an idli steamer, with water drops on its underside', 19)
put(U, 'spot.0', body + title('Under the steamer lid'))

# ---- solids liquids gases L5: kettle spout, gap, white cloud
U = 'sci.states.solids-liquids-gases.L5'
body = rect(90, 380, 300, 160, '#c9ced9', 5, 26) + pth('M110,380 Q240,320 370,380', '#d9dce6', 5) + rect(225, 300, 30, 24, '#7a7f95', 4, 8) + pth('M110,430 Q40,430 40,480 Q40,520 100,520', 'none', 12, INK) + pth('M110,430 Q40,430 40,480 Q40,520 100,520', 'none', 5, '#aab0c0')
body += poly([(375, 420), (375, 480), (470, 318), (440, 300)], '#c9ced9', 5)
def cloud(cx, cy, s=1):
    return f'<g transform="translate({cx} {cy}) scale({s})">' + ''.join(circ(x, y, r, '#fbfdff', 4) for x, y, r in ((-70, 20, 40), (-20, -10, 56), (40, -6, 48), (90, 26, 38), (10, 28, 50))) + '</g>'
body += cloud(470, 130, .9)
body += ln(455, 218, 455, 290, '#e8593b', 3, '8 6') + txt(600, 270, 'clear gap', 22) + pointer(560, 262, 466, 258) + txt(650, 130, 'white cloud', 22) + txt(240, 470, 'kettle', 22) + txt(400, 580, 'a clear gap just above the spout, then a white cloud', 19)
put(U, 'spot.4', body + title('Above a kettle spout'))

# ---- stars and galaxies L4: Orion (positions drawn from memory)
U = 'sci.sky.stars-and-galaxies.L4'
body = rect(40, 70, 720, 480, NIGHT := '#1f2a5c', 5, 12)
random.seed(12)
body += ''.join(circ(random.uniform(60, 740), random.uniform(90, 530), random.uniform(.8, 1.8), '#cfd8ff', 0) for _ in range(70))
S = {'Betelgeuse': (310, 160, '#ff7043', 15), 'Bellatrix': (490, 175, '#dfe9ff', 10), 'Alnitak': (350, 310, '#dfe9ff', 9), 'Alnilam': (400, 296, '#dfe9ff', 9), 'Mintaka': (450, 282, '#dfe9ff', 9), 'Saiph': (330, 440, '#dfe9ff', 9), 'Rigel': (510, 450, '#bfe0ff', 15)}
for a, b in (('Betelgeuse', 'Alnitak'), ('Bellatrix', 'Mintaka'), ('Alnitak', 'Saiph'), ('Mintaka', 'Rigel'), ('Betelgeuse', 'Bellatrix'), ('Alnitak', 'Mintaka')):
    body += ln(S[a][0], S[a][1], S[b][0], S[b][1], '#6f7bb0', 2.5)
for k in range(3): body += circ(402 + k * 2, 345 + k * 20, 3.5, '#dfe9ff', 0)
for n, (x, y, col, r) in S.items(): body += f'<circle cx="{x}" cy="{y}" r="{r+7}" fill="{col}" fill-opacity=".25"/>' + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
body += plain(285, 130, 'orange-red star', 22, '#ffb199', a='end') + plain(285, 154, '(Betelgeuse)', 18, '#ffb199', a='end') + plain(545, 478, 'blue-white star', 22, '#bfe0ff', a='start') + plain(545, 502, '(Rigel)', 18, '#bfe0ff', a='start')
put(U, 'spot.1', body + title('Orion: two colours of stars'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

"""Code-drawn diagrams (fair tests L5, gravity, health, habitats, genetics, sleep...), flat style.
python3 app/build/drawings_py/l45_h308.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
PAPER, WET = '#f7efd9', '#8fc9ee'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, r=9, col=INK): return thin(x - r, y - r, x + r, y + r, col, 4) + thin(x - r, y + r, x + r, y - r, col, 4)
def sunb(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))

# ---- fair-test bits ----
def strip(x, y, w, h, wet=0, hang=False):
    """paper strip, top-left x,y; wet = height of wet part from bottom"""
    b = rect(x, y, w, h, PAPER, 3)
    if wet: b += f'<rect x="{x+2}" y="{y+h-wet}" width="{w-4}" height="{wet-2}" fill="{WET}"/>' + thin(x + 2, y + h - wet, x + w - 2, y + h - wet, '#2c6fa0', 3)
    return b
def tumbler(x, y, w=110, h=140, level=0.55, mark=False):
    wy = y + h * (1 - level)
    b = f'<path d="M{x},{wy} L{x+8},{y+h} L{x+w-8},{y+h} L{x+w},{wy}Z" fill="#9bd3f2" opacity=".8"/>'
    b += f'<path class="o n" d="M{x},{y} L{x+10},{y+h} L{x+w-10},{y+h} L{x+w},{y}"/>'
    if mark: b += thin(x - 8, wy, x + w + 8, wy, '#555', 4)
    return b
def axes(x0, y0, x1, y1, xl='', yl='', col=INK, w=5):
    return thin(x0, y0, x1, y0, col, w) + thin(x0, y0, x0, y1, col, w)
def notebook(x, y, w, h):
    b = rect(x, y, w, h, '#fffdf5', 6)
    for yy in range(y + 40, y + h - 10, 34): b += thin(x + 14, yy, x + w - 14, yy, '#cfd8e6', 2)
    return b + thin(x + 44, y + 6, x + 44, y + h - 6, '#e8593b', 2)
def pencil(x, y, ang=0, L=130):
    return f'<g transform="translate({x} {y}) rotate({ang})"><rect class="o" x="0" y="-9" width="{L}" height="18" fill="{YEL}"/><polygon class="o" points="0,-9 -26,0 0,9" fill="#f0d9b0"/><polygon points="-26,0 -17,-3.5 -17,3.5" fill="{INK}"/><rect class="o" x="{L}" y="-9" width="20" height="18" fill="{PINK}"/></g>'
def seed(x, y, r=11, f='#c28a3d'): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{r}" ry="{r*0.7}" fill="{f}" transform="rotate(-20 {x} {y})" style="stroke-width:3"/>'
def plate(cx, cy, rx=320, ry=70): return el(cx, cy, rx, ry, '#fff') + el(cx, cy, rx - 40, ry - 16, '#eef3f8')

U = 'sci.how-we-know.fair-tests.L5'
# term.1 three strips
b = title('Three strips')
for i, (w, h, l) in enumerate(((50, 250, 'A'), (90, 250, 'B'), (50, 170, 'C'))):
    x = 140 + i * 210
    b += strip(x, 480 - h, w, h) + T(x + w // 2, 530, l, 't')
b += thin(60, 480, 740, 480, INK, 4)
put(U, 'term.1', b)
# term.3 ruler beside wet strip
b = strip(340, 130, 80, 360, 190)
b += rect(260, 100, 56, 420, '#ffe08a', 4)
for k in range(0, 21): b += thin(260, 500 - k * 20, 260 + (36 if k % 5 == 0 else 22), 500 - k * 20, INK, 2)
b += pencil(560, 300, 180, 120) + thin(335, 300, 430, 300, '#555', 4)
b += T(520, 215, 'wet edge', 's') + arrow(480, 225, 435, 292)
put(U, 'term.3', b)
# term.4 three tumblers with same water depth
b = title('Same water depth')
for i in range(3): b += tumbler(110 + i * 230, 190, 120, 230, .6, True)
b += ground(420, '#d9c9a0')
put(U, 'term.4', b)
# term.5 notebook page
b = notebook(130, 60, 540, 480) + T(400, 110, 'Question?', 't')
for i, lab in enumerate(('change', 'keep same', 'measure')):
    yy = 190 + i * 110
    b += T(210, yy, lab, 's', 'start')
    for j in range(2): b += thin(210, yy + 18 + j * 24, 560 - j * 80, yy + 18 + j * 24, '#7a86a0', 3)
put(U, 'term.5', b)
# term.7 number line 1..10
b = thin(80, 320, 720, 320, INK, 5)
for k in range(1, 11):
    x = 80 + (k - 1) * 640 / 9; b += thin(x, 304, x, 336, INK, 4) + T(round(x), 372, str(k), 's')
for k in (1, 10):
    x = 80 + (k - 1) * 640 / 9; b += f'<circle cx="{x:.0f}" cy="320" r="30" fill="none" stroke="{RED}" stroke-width="6"/>'
b += T(400, 200, 'low end   to   high end', 't')
put(U, 'term.7', b)
# term.8 number line equal jumps
b = thin(60, 400, 740, 400, INK, 5)
for k in range(8):
    x = 80 + k * 90; b += thin(x, 386, x, 414, INK, 4) + T(x, 450, str(k * 2), 's')
for k in range(7):
    x = 80 + k * 90; b += f'<path class="o n" d="M{x},388 Q{x+45},300 {x+90},388" stroke="{BLUE}" marker-end="url(#a)"/>'
b += T(400, 200, 'equal jumps', 't')
put(U, 'term.8', b)
# term.10 table heading unit circled
b = rect(100, 150, 600, 80, '#fff', 4) + thin(400, 150, 400, 470, INK, 3) + thin(100, 230, 700, 230, INK, 3)
b += T(250, 200, 'Time (min)', 't') + T(550, 200, 'Height (mm)', 't')
b += f'<ellipse cx="610" cy="190" rx="52" ry="28" fill="none" stroke="{RED}" stroke-width="6"/>'
for i in range(3):
    yy = 270 + i * 70; b += thin(100, yy + 25, 700, yy + 25, INK, 3) if i < 2 else ''
b += rect(100, 150, 600, 320, 'none', 4)
put(U, 'term.10', b)
# term.11 three strips with average line
b = ''
for i, wt in enumerate((200, 215, 230)):
    x = 160 + i * 190; b += strip(x, 120, 80, 360, wt)
b += dashed([(110, 480 - 215), (690, 480 - 215)], RED, 5) + T(400, 560, 'line across at the average', 's')
put(U, 'term.11', b)
# term.12 labelled tumbler pencil strip
b = tumbler(260, 270, 200, 250, .6) + rect(380, 230, 50, 220, PAPER, 3) + f'<rect x="382" y="360" width="46" height="88" fill="{WET}"/>'
b += pencil(235, 250, 0, 280)
b += T(560, 120, 'pencil', 's', 'start') + thin(555, 125, 480, 245, INK, 3)
b += T(560, 210, 'strip', 's', 'start') + thin(555, 215, 435, 300, INK, 3)
b += T(560, 400, 'water', 's', 'start') + thin(555, 405, 450, 430, INK, 3)
b += T(130, 560, 'tumbler', 's', 'start') + thin(190, 540, 270, 500, INK, 3)
put(U, 'term.12', b)
# term.13 strip with 3 label lines
b = strip(300, 80, 110, 440, 200)
for i, (yy, lab, tx, ty) in enumerate(((120, 'top', 300, 120), (300, 'wet edge', 360, 380 - 80), (500, 'bottom', 400, 500))):
    pass
b += thin(410, 130, 520, 130, INK, 3) + T(530, 138, 'dry', 's', 'start')
b += thin(410, 320, 520, 320, INK, 3) + T(530, 328, 'wet edge', 's', 'start')
b += thin(410, 440, 520, 440, INK, 3) + T(530, 448, 'wet paper', 's', 'start')
put(U, 'term.13', b)
# term.14 bar chart
b = axes(100, 480, 700, 100)
for i, (h, l) in enumerate(((220, 'A'), (320, 'B'), (150, 'C'))):
    x = 160 + i * 190; b += rect(x, 480 - h, 110, h, (BLUE, GREEN, ORG)[i], 4) + T(x + 55, 530, l, 't')
put(U, 'term.14', b)
# graph helper
def graph(pts, cross_pts=True, curve_col=BLUE):
    b = axes(100, 480, 700, 80)
    if cross_pts:
        for x, y in pts: b += cross(x, y)
    return b
cp = [(150 + i * 70, 460 - 380 * (1 - math.exp(-i / 3.2)) * 0.9) for i in range(0, 8)]
b = graph(cp) + T(400, 548, 'time', 's') + f'<g transform="translate(55 280) rotate(-90)">{T(0, 0, "height", "s")}</g>'
put(U, 'term.15', b)
# term.16 dot stacks with one alone
b = thin(80, 400, 720, 400, INK, 5)
stacks = {1: 1, 2: 3, 3: 5, 4: 4, 5: 2, 6: 1}
for k in range(1, 11):
    x = 80 + (k - 1) * 640 / 9; b += thin(x, 388, x, 412, INK, 3) + T(round(x), 446, str(k), 's')
    n = {2: 1, 3: 3, 4: 5, 5: 4, 6: 2}.get(k, 0)
    for j in range(n): b += circ(round(x), 365 - j * 30, 12, BLUE)
x = 80 + 9 * 640 / 9; b += circ(round(x), 365, 12, RED) + T(round(x) - 20, 300, 'far out', 's')
put(U, 'term.16', b)
# term.17 side line 0,2,4,6
b = thin(200, 100, 200, 500, INK, 5)
for k in range(4):
    y = 500 - k * 120; b += thin(185, y, 215, y, INK, 4) + T(150, y + 8, str(k * 2), 't')
b += T(470, 300, 'equal gaps', 't', 'start')
b += f'<path class="o n" d="M330,500 L330,380" stroke="{GREEN}" marker-end="url(#a)"/><path class="o n" d="M330,380 L330,260" stroke="{GREEN}" marker-end="url(#a)"/>'
put(U, 'term.17', b)
# term.18 axes highlighted
b = thin(100, 480, 700, 480, RED, 10) + thin(100, 480, 100, 80, BLUE, 10)
for x, y in cp: b += cross(x, y)
b += T(400, 540, 'time (min)', 't') + f'<g transform="translate(50 280) rotate(-90)">{T(0, 0, "height (mm)", "t")}</g>'
put(U, 'term.18', b)
# term.19 curve with bending arrow beside
b = axes(100, 480, 700, 80)
b += f'<path class="o n" d="M110,470 C200,200 330,130 650,120" stroke="{BLUE}" style="stroke-width:6"/>'
b += f'<path class="o n" d="M260,420 C390,420 560,380 600,250" stroke="{RED}" marker-end="url(#a)"/>'
b += T(500, 450, 'slowing down', 's')
put(U, 'term.19', b)
# term.20 read-off 5 min
b = axes(100, 480, 700, 80) + f'<path class="o n" d="M110,470 C200,250 300,180 650,130" stroke="{BLUE}" style="stroke-width:6"/>'
b += dashed([(300, 480), (300, 215)], RED) + dashed([(300, 215), (100, 215)], RED)
b += circ(300, 215, 9, RED) + T(300, 530, '5 min', 's') + T(60, 222, '?', 't')
put(U, 'term.20', b)
# term.21 dashed continuation
b = axes(100, 480, 700, 80) + f'<path class="o n" d="M110,470 C200,250 300,200 440,170" stroke="{BLUE}" style="stroke-width:6"/>'
b += '<path d="M440,170 C500,160 560,150 650,135" fill="none" stroke="#1f2440" stroke-width="5" stroke-dasharray="10 9" stroke-linecap="round"/>' + T(675, 125, '?', 't')
put(U, 'term.21', b)
# term.23 two dot plots
b = ''
for yy, xs, lab in ((220, (270, 315, 355, 395, 440), 'close together'), (440, (150, 300, 420, 560, 680), 'far apart')):
    b += thin(80, yy + 40, 720, yy + 40, INK, 4)
    for x in xs: b += circ(x, yy + 10, 14, BLUE if yy < 300 else ORG)
    b += T(400, yy - 50, lab, 's')
put(U, 'term.23', b)
# term.24 two same tumblers
b = ''
for x in (170, 470):
    b += tumbler(x, 220, 160, 250, .6) + rect(x + 55, 170, 44, 230, PAPER, 3) + f'<rect x="{x+57}" y="330" width="40" height="68" fill="{WET}"/>'
b += ground(470, '#d9c9a0') + T(400, 560, 'exactly alike', 't')
put(U, 'term.24', b)
# term.25 different tumblers, crossed equals
b = tumbler(90, 200, 150, 280, .5) + tumbler(500, 270, 200, 210, .7)
b += rect(145, 140, 36, 220, PAPER, 3) + rect(580, 190, 60, 230, PAPER, 3)
b += T(400, 330, '=', 't') + thin(350, 360, 450, 280, RED, 10)
b = b.replace(f'{T(400, 330, "=", "t")}', '<text x="400" y="345" text-anchor="middle" style="font:700 80px sans-serif;fill:#1f2440">=</text>')
put(U, 'term.25', b)
# term.27 ten seeds on a plate
b = plate(400, 330)
for i in range(10): b += seed(150 + i * 55, 330 + (i % 2) * 8, 14)
put(U, 'term.27', b)
# term.28 folded slips and bowl
b = path('M450,300 Q450,470 600,470 Q750,470 750,300Z', '#e8943b') + el(600, 300, 150, 28, '#c9722a')
for i, (x, y, r) in enumerate(((120, 400, -10), (230, 440, 12), (330, 395, 4))):
    b += f'<g transform="translate({x} {y}) rotate({r})">{rect(-45, -40, 90, 80, "#fffdf5", 3)}{thin(-45, -40, 0, 0, INK, 3)}{thin(45, -40, 0, 0, INK, 3)}</g>'
b += ground(480, '#d9c9a0')
put(U, 'term.28', b)
# term.29 hundred square grid 80 coloured
b = ''
for r in range(10):
    for c in range(10):
        k = r * 10 + c
        b += f'<rect x="{220+c*36}" y="{90+r*36}" width="36" height="36" fill="{BLUE if k < 80 else "#fff"}" stroke="{INK}" stroke-width="2"/>'
b += rect(220, 90, 360, 360, 'none', 2) + T(400, 520, '80 of 100', 't')
put(U, 'term.29', b)
# term.30 two trays of seedlings on balcony rail
def tray(x, y, n=4):
    b = rect(x, y, 260, 50, '#a9794a', 5)
    for i in range(n):
        cx = x + 35 + i * 62; b += thin(cx, y, cx, y - 38, '#3b7a2c', 5) + el(cx - 14, y - 40, 14, 8, GREEN, -30) + el(cx + 14, y - 44, 14, 8, GREEN, 30)
    return b
b = rect(40, 400, 720, 26, '#6b4a3a', 4) + thin(80, 426, 80, 560, INK, 6) + thin(720, 426, 720, 560, INK, 6)
b += tray(80, 350) + tray(400, 350)
b += notebook(550, 90, 200, 240) if False else ''
b += rect(300, 120, 200, 120, '#fffdf5', 4) + thin(320, 160, 480, 160, '#7a86a0', 3) + thin(320, 190, 480, 190, '#7a86a0', 3) + thin(320, 220, 430, 220, '#7a86a0', 3)
b += T(210, 280, 'A', 't') + T(530, 280, 'B', 't')
put(U, 'term.30', b)
# term.31 scales tipped before use
b = rect(360, 480, 80, 24, STEEL, 4) + rect(392, 190, 16, 290, STEEL, 2) + circ(400, 180, 14, RED)
b += f'<g transform="rotate(-9 400 180)">' + thin(180, 180, 620, 180, INK, 8) + thin(180, 180, 160, 330, INK, 3) + thin(180, 180, 230, 330, INK, 3) + thin(620, 180, 570, 330, INK, 3) + thin(620, 180, 640, 330, INK, 3) + '</g>'
# pans follow rotation: left up, right down? rotate(-9) => right side up. compute explicitly
b = rect(360, 480, 80, 24, STEEL, 4) + rect(392, 190, 16, 290, STEEL, 2)
lx, ly, rx_, ry_ = 180, 180 + 69, 620, 180 - 69
b += thin(lx, ly, rx_, ry_, INK, 8) + circ(400, 180, 14, RED)
for (px, py) in ((lx, ly), (rx_, ry_)):
    b += thin(px, py, px - 36, py + 120, INK, 3) + thin(px, py, px + 36, py + 120, INK, 3) + el(px, py + 125, 60, 14, STEEL)
b += T(400, 560, 'tips with nothing on it', 's')
put(U, 'term.31', b)
# term.32 three strips ABC and sealed envelope
b = ''
for i, l in enumerate('ABC'):
    b += strip(90 + i * 130, 160, 70, 300) + T(125 + i * 130, 510, l, 't')
b += rect(520, 290, 200, 130, '#fffdf5', 4) + path('M520,290 L620,365 L720,290', 'none') + circ(620, 365, 16, RED) + T(620, 460, 'sealed', 's')
put(U, 'term.32', b)
# term.34 before and after strips
b = strip(180, 120, 90, 380) + strip(500, 120, 90, 380, 120) + f'<rect x="502" y="{500-120-24}" width="86" height="24" fill="#ffe14a"/>' + thin(502, 500 - 120, 588, 500 - 120, '#2c6fa0', 3)
b += T(225, 550, 'before', 's') + T(545, 550, 'after', 's') + arrow(320, 300, 450, 300)
put(U, 'term.34', b)
# term.35 notebook final sentence underlined
b = notebook(130, 60, 540, 480)
for i in range(4): b += thin(200, 130 + i * 40, 600 - (i % 2) * 70, 130 + i * 40, '#7a86a0', 3)
b += T(400, 340, 'The strip rose higher', 's') + T(400, 380, 'in the thinner paper.', 's')
b += thin(210, 392, 590, 392, RED, 6)
put(U, 'term.35', b)
# term.36 table + graph with arrow to claim
b = rect(200, 70, 400, 70, '#ffe9a8', 8) + T(400, 115, 'Claim', 't')
b += arrow(260, 150, 230, 215) + arrow(540, 150, 570, 215)
b += rect(70, 220, 300, 260, '#fff', 4) + thin(70, 280, 370, 280, INK, 3) + thin(220, 220, 220, 480, INK, 3) + thin(70, 360, 370, 360, INK, 2) + thin(70, 420, 370, 420, INK, 2)
b += axes(440, 480, 740, 230) + wl([(450, 465), (520, 380), (600, 320), (700, 290)], BLUE, 6)
for x, y in ((450, 465), (520, 380), (600, 320), (700, 290)): b += cross(x, y, 7)
put(U, 'term.36', b)
# term.38 numbered steps beside set-up
b = ''
for i in range(4):
    y = 130 + i * 100; b += circ(110, y, 22, YEL) + T(110, y + 8, str(i + 1), 's') + thin(160, y, 360, y, '#7a86a0', 4) + thin(160, y + 24, 300, y + 24, '#7a86a0', 3)
b += tumbler(470, 260, 200, 230, .6) + rect(550, 190, 44, 240, PAPER, 3) + f'<rect x="552" y="330" width="40" height="98" fill="{WET}"/>' + pencil(450, 245, 0, 260)
put(U, 'term.38', b)
# term.39 dipped and dry strips
b = tumbler(120, 330, 190, 190, .5) + strip(190, 130, 50, 330, 100) + strip(520, 130, 50, 330) + T(215, 570, 'dipped', 's') + T(545, 570, 'dry', 's')
b = b.replace(strip(190, 130, 50, 330, 100), strip(190, 130, 50, 280, 0) + f'<rect x="192" y="330" width="46" height="130" fill="{WET}"/>')
put(U, 'term.39', b)
# term.40 paper fibres, water creeping
b = rect(0, 0, 800, 600, '#f3ead1', 0)
import random
rnd = random.Random(4)
for i in range(46):
    x = rnd.randint(40, 760); y = rnd.randint(60, 540); a = rnd.randint(-70, 70) + 90
    b += f'<g transform="translate({x} {y}) rotate({a})"><rect x="-70" y="-6" width="140" height="12" rx="6" fill="#fffaf0" stroke="#b9a77c" stroke-width="2"/></g>'
b += f'<path d="M0,600 L0,360 C120,380 200,330 320,350 C450,370 560,320 800,350 L800,600Z" fill="{BLUE}" opacity=".55"/>'
for x in (150, 380, 600): b += arrow(x, 330, x, 240)
b += T(400, 560, 'water creeps up between the fibres', 's')
put(U, 'term.40', b)
# term.41 torn edge with threads
b = rect(0, 0, 800, 600, '#e9dfc6', 0) + '<polygon class="o" points="0,0 800,0 800,250 770,270 730,240 690,275 650,245 610,280 560,250 520,285 470,255 420,290 370,255 320,285 270,250 230,282 180,250 130,280 80,248 40,272 0,250" fill="#fffaf0"/>'
for x in range(40, 780, 54): b += wl([(x, 262), (x + 12, 305), (x - 6, 345)], '#cbb98e', 3)
b += T(400, 470, 'torn edge, with fine threads', 's')
put(U, 'term.41', b)
# term.42 ship with crate of oranges
b = rect(0, 380, 800, 220, '#4aa3df', 0) + wl([(0, 430), (100, 410), (200, 430), (300, 410), (400, 430), (500, 410), (600, 430), (700, 410), (800, 430)], '#2c6fa0', 4)
b += poly([(150, 360), (650, 360), (580, 450), (220, 450)], '#8b5a2b') + rect(380, 100, 10, 260, '#6b4a3a', 2)
b += poly([(395, 110), (395, 300), (540, 280)], '#fff') + poly([(385, 120), (385, 300), (260, 290)], '#fff')
b += rect(440, 300, 100, 60, '#c9a46b', 4) + ''.join(circ(460 + i * 28, 318, 12, ORG) for i in range(3)) + ''.join(circ(474 + i * 28, 342, 12, ORG) for i in range(2))
put(U, 'term.42', b, '#bfe3f5')
# term.43 nail with zoom
b = rect(80, 330, 440, 26, STEEL, 6) + el(70, 343, 14, 24, STEEL) + poly([(520, 330), (580, 343), (520, 356)], STEEL)
b += circ(420, 343, 12, 'none')
b += f'<circle cx="640" cy="170" r="130" fill="#fff" class="o"/>' + ''.join(circ(600 + (i % 3) * 40, 140 + (i // 3) * 40, 14, GREY) for i in range(5))
b += thin(430, 332, 560, 250, INK, 3) + thin(430, 330, 610, 270, INK, 3)
b += T(640, 345, 'zoomed in', 's')
put(U, 'term.43', b)
# term.44 glowing dot with ?
b = ''.join(f'<circle cx="400" cy="300" r="{r}" fill="#ffd84a" opacity="{o}"/>' for r, o in ((130, .12), (90, .22), (55, .4))) + circ(400, 300, 20, '#fff2a8')
b = b.replace('class="t"', 'class="t" style="font-size:90px"') if False else b
b += '<text x="540" y="260" text-anchor="middle" style="font:700 90px sans-serif;fill:#fff6e0">?</text>'
put(U, 'term.44', b, '#1b2250')
# term.45 ball falling
b = ground(470, '#6aa84f') + circ(400, 200, 50, RED) + arrow(400, 270, 400, 440) + thin(100, 470, 700, 470, INK, 4)
b += wl([(380, 170), (420, 160)], '#fff', 5)
put(U, 'term.45', b, '#bfe3f5')
# story.4 two cloth bags hanging from rafter
b = rect(60, 60, 680, 40, '#6b4a3a', 4)
for x, f in ((260, '#e8c36b'), (540, '#d86a4a')):
    b += thin(x, 100, x, 220, INK, 5) + path(f'M{x-80},{300} Q{x-100},{440} {x-60},{500} Q{x},{530} {x+60},{500} Q{x+100},{440} {x+80},{300} Q{x},{240} {x-80},{300}Z', f) + thin(x - 60, 300, x + 60, 300, INK, 5)
    b += circ(x, 220, 12, '#6b4a3a') + ''.join(seed(x - 30 + i * 30, 410 + (i % 2) * 20, 9) for i in range(3))
put(U, 'story.4', b, '#f9d9a0')

# ================= gravity =================
def earth(cx, cy, r):
    b = circ(cx, cy, r, '#4aa3df')
    b += f'<path d="M{cx-r*.5},{cy-r*.6} q{r*.3},-{r*.2} {r*.5},0 q{r*.1},{r*.3} -{r*.2},{r*.5} q-{r*.3},{r*.1} -{r*.3},-{r*.5}z" fill="#7ab648" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="M{cx+r*.1},{cy+r*.1} q{r*.35},-{r*.1} {r*.5},{r*.2} q-{r*.1},{r*.4} -{r*.4},{r*.35} q-{r*.2},-{r*.3} -{r*.1},-{r*.55}z" fill="#7ab648" stroke="{INK}" stroke-width="3"/>'
    return b
def sat(x, y, s=1, rot=0):
    b = rect(-12, -12, 24, 24, '#c9ced8', 3) + rect(-62, -8, 44, 16, '#2a4a8c', 2) + rect(18, -8, 44, 16, '#2a4a8c', 2)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
U = 'sci.gravity.orbits.L5'
# term.1 Saturn
b = stars(30)
b += f'<ellipse cx="400" cy="300" rx="270" ry="60" fill="none" stroke="#d9b36a" stroke-width="26" transform="rotate(-18 400 300)"/><ellipse cx="400" cy="300" rx="215" ry="44" fill="none" stroke="#f0d9a0" stroke-width="14" transform="rotate(-18 400 300)"/>'
b += circ(400, 300, 100, '#e8c27a') + ''.join(f'<path d="M{400-100*math.sqrt(1-(k/100)**2)},{300+k} L{400+100*math.sqrt(1-(k/100)**2)},{300+k}" stroke="#c9985a" stroke-width="6" opacity=".7"/>' for k in (-50, -10, 30, 65))
b += f'<ellipse cx="400" cy="300" rx="270" ry="60" fill="none" stroke="#d9b36a" stroke-width="26" transform="rotate(-18 400 300)" clip-path="inset(300px 0 0 0)"/>'
for x, y, r in ((130, 160, 12), (680, 140, 9), (150, 470, 10), (650, 480, 14), (560, 90, 7)): b += circ(x, y, r, '#c9ced8')
put(U, 'term.1', b, '#1b2250')
# term.2 satellite with solar cells, Earth behind
b = stars(30) + earth(400, 760, 400) + f'<g transform="translate(400 300)">'
b += poly([(-40, -40), (40, -40), (60, 0), (40, 40), (-40, 40), (-60, 0)], '#c9ced8')
for dx in (-1, 1):
    b += ''.join(f'<g transform="translate({dx*(120+k*0)} {0}) "></g>' for k in range(0))
b += '</g>'
def panel(x, y, w, h): 
    r = rect(x, y, w, h, '#1d3f8c', 2)
    for i in range(1, 4): r += thin(x + w * i / 4, y, x + w * i / 4, y + h, '#7aa0e0', 2)
    for j in range(1, 3): r += thin(x, y + h * j / 3, x + w, y + h * j / 3, '#7aa0e0', 2)
    return r
b += thin(400, 270, 400, 190, INK, 5) + panel(250, 120, 300, 80)
b = b.replace(thin(400, 270, 400, 190, INK, 5) + panel(250, 120, 300, 80), '')
b += panel(140, 270, 200, 70) + panel(460, 270, 200, 70) + thin(340, 305, 360, 305, INK, 5) + thin(440, 305, 460, 305, INK, 5)
b += '<g transform="translate(400 300)">' + poly([(-40, -50), (40, -50), (62, 0), (40, 50), (-40, 50), (-62, 0)], '#c9ced8') + '</g>'
b += ''.join(f'<rect x="{385+i*0}" y="{y}" width="30" height="8" fill="#1d3f8c" stroke="{INK}" stroke-width="2"/>' for i, y in enumerate((260, 280, 300, 320, 340)))
put(U, 'term.2', b, '#1b2250')
# term.5 escape path
b = stars(30) + earth(230, 330, 110) + path('M345,300 C420,230 520,150 730,90', 'none', 6, '#fff6e0', 'marker-end="url(#a)"')
b += path('M250,215 C200,100 560,80 760,190', 'none', 4, '#f6c744') if False else ''
b += g(sat(0, 0, .5), 345, 300, 1, -35) + T(560, 210, 'path stays open', 's') + path('M300,215 A140,140 0 1 0 300,445', 'none', 3, '#8aa0d0', 'stroke-dasharray="8 7"')
put(U, 'term.5', b, '#1b2250')
# term.11 polar orbit with ground strips
b = stars(30) + earth(400, 300, 120) + f'<ellipse cx="400" cy="300" rx="60" ry="220" fill="none" stroke="#f6c744" stroke-width="5" stroke-dasharray="10 8"/>' + sat(460, 300 - 120, .6, 0)
b += T(400, 575, 'over both poles', 's')
for k, xx in enumerate((-80, -30, 20, 70)):
    b += f'<path d="M{400+xx},{300-100} Q{400+xx*1.25},{300} {400+xx},{300+100}" fill="none" stroke="#fff6e0" stroke-width="10" opacity=".55"/>'
put(U, 'term.11', b, '#1b2250')
# term.12 geostationary: two panels top-down
def geo(cx, cy, rot, lab):
    b = circ(cx, cy, 80, '#4aa3df') + f'<path d="M{cx},{cy-80} A80,80 0 0 1 {cx},{cy+80}Z" fill="#1b2a6a" opacity=".6"/>' + sunb(cx - 230 if cx < 400 else cx - 230, 40, 0) if False else circ(cx, cy, 80, '#4aa3df') + f'<path d="M{cx},{cy-80} A80,80 0 0 1 {cx},{cy+80}Z" fill="#1b2a6a" opacity=".6"/>'
    sp = pol(cx, cy, 80, rot); sa = pol(cx, cy, 170, rot)
    b += f'<path d="M{cx},{cy} L{cx-80*math.cos(0)},{cy} " stroke="none"/>'
    b += dashed([sa, sp], '#fff6e0', 4) + circ(round(sp[0]), round(sp[1]), 9, RED) + sat(round(sa[0]), round(sa[1]), .5)
    b += f'<circle cx="{cx}" cy="{cy}" r="170" fill="none" stroke="#8aa0d0" stroke-width="2" stroke-dasharray="6 8"/>'
    b += T(cx, cy + 215, lab, 's')
    return b
b = stars(30) + geo(210, 280, 315, 'morning') + geo(590, 280, 225, 'evening') + T(400, 570, 'satellite and spot turn together', 's')
b += T(400, 100, 'seen from above the North Pole', 's') + sunb(40, 280, 18) + T(40, 340, 'Sun', 's')
put(U, 'term.12', b, '#1b2250')
# term.14 debris
b = stars(30) + earth(400, 300, 100)
rr = random.Random(7) if 'random' in globals() else None
import random
rr = random.Random(7)
for i in range(60):
    a = rr.uniform(0, 6.28); d = rr.uniform(130, 250); b += circ(round(400 + d * math.cos(a)), round(300 + d * math.sin(a) * .85), 3, '#fff6e0')
for x, y, rot in ((170, 150, 20), (630, 130, -30), (650, 470, 10)):
    b += f'<g transform="translate({x} {y}) rotate({rot})">' + poly([(-40, -22), (30, -26), (44, 14), (-10, 28), (-30, 10)], '#2a4a8c') + thin(-10, -24, -2, 24, '#7aa0e0', 2) + '</g>'
b += f'<g transform="translate(150 470) rotate(-40)">{rect(-10, -34, 20, 68, "#c9ced8", 3)}{poly([(-10, -34), (0, -56), (10, -34)], "#c9ced8")}</g>'
put(U, 'term.14', b, '#1b2250')
U = 'sci.gravity.weight-and-mass.L5'
# term.8 book on slope
b = ground(500, '#c9b17a') + poly([(120, 500), (680, 500), (680, 240)], '#c9a46b')
ang = math.degrees(math.atan2(240 - 500, 680 - 120))
b += f'<g transform="translate(400 {500-(280*(400-120)/560)}) rotate({ang})"><rect class="o" x="-80" y="-50" width="160" height="50" fill="{RED}"/><rect x="-80" y="-14" width="160" height="14" fill="#fff6e0" stroke="{INK}" stroke-width="3"/></g>'
# arrow perpendicular at centre of contact point
cx, cy = 400, 500 - (260 * (400 - 120) / 560)
nx, ny = math.sin(math.radians(-ang)) * 0 , 0
nrm = (math.sin(math.radians(ang)), -math.cos(math.radians(ang)))
b += arrow(round(cx), round(cy), round(cx + nrm[0] * 150), round(cy + nrm[1] * 150))
b += circ(round(cx + nrm[0] * 0), round(cy), 5, INK)
# square corner mark
b += f'<g transform="translate({cx:.0f} {cy:.0f}) rotate({ang})"><path d="M18,0 L18,-18 L0,-18" fill="none" stroke="{INK}" stroke-width="3"/></g>'
b += T(560, 200, 'push from the board', 's')
put(U, 'term.8', b, '#bfe3f5')
# roots.0 chain of pushes
b = ''
rows = (('books', '#e8593b'), ('table', '#c9a46b'), ('floor', '#c9ced8'), ('pillar', '#a9a9b0'), ('ground', '#8b6b3a'))
for i, (n, f) in enumerate(rows):
    y = 60 + i * 100
    b += rect(60, y, 220, 60, f, 3) + T(170, y + 40, n, 's')
    L = 40 + i * 50
    b += arrow(300, y + 30, 300 + L, y + 30)
b += circ(650, 500, 90, '#4aa3df') + T(650, 600, 'whole Earth', 's') + arrow(300, 530, 480, 530) if False else circ(680, 470, 100, '#4aa3df') + T(680, 590, 'whole Earth', 's')
b += T(540, 70, 'push grows', 's')
put(U, 'roots.0', b)
# ================= genetics =================
U = 'sci.genetics.mutations.L5'
def beads(x0, y0, n, dx, col=BLUE, r=10, dy=0): return ''.join(circ(x0 + i * dx, y0 + i * dy, r, col) for i in range(n))
def dnachain(x0, x1, y, col=BLUE):
    n = int((x1 - x0) / 26); b = thin(x0, y, x1, y, INK, 4)
    return b + ''.join(circ(x0 + i * 26, y, 10, (BLUE, ORG, GREEN, YEL)[i % 4]) for i in range(n + 1))
# term.15 folded shape with pocket cutting chain
b = path('M200,470 C100,360 140,200 280,170 C360,150 400,230 340,280 C300,310 380,330 410,370 C450,430 330,520 200,470Z', '#b57edc') 
b += path('M330,235 C360,240 380,260 360,290 C340,285 330,260 330,235Z', '#fff6e0')
b += dnachain(20, 300, 120, BLUE) + dnachain(430, 780, 120, ORG)
b += T(360, 90, 'pocket cuts the chain', 's') + thin(355, 150, 355, 240, RED, 5)
b = b.replace(dnachain(20, 300, 120, BLUE) + dnachain(430, 780, 120, ORG), dnachain(20, 330, 150, BLUE) + dnachain(400, 780, 150, ORG))
b += thin(366, 120, 366, 180, RED, 6) + thin(352, 120, 352, 180, RED, 6) if False else ''
put(U, 'term.15', b)
# term.16 enzyme joins two pieces
b = dnachain(40, 280, 300, BLUE) + dnachain(520, 760, 300, ORG)
b += el(400, 300, 100, 80, '#b57edc') + el(400, 300, 100, 80, 'none') + f'<path d="M340,300 Q400,350 460,300" fill="none" stroke="{INK}" stroke-width="5"/>'
b += arrow(290, 300, 330, 300) + arrow(510, 300, 470, 300)
b += T(400, 420, 'enzyme joins the pieces', 's')
put(U, 'term.16', b)
# term.32 row of cells, one passes 3 gates
b = ''
for i in range(6): b += circ(80 + i * 120, 440, 40, '#f4a6b8') + circ(80 + i * 120, 440, 10, '#b5527a')
for k in range(3):
    x = 200 + k * 150; b += rect(x, 250, 22, 130, '#8f8f98', 4) + T(x + 11, 230, f'gate {k+1}', 's')
b += circ(120, 330, 40, '#ffd9a0') + circ(120, 330, 10, '#b5527a') + path('M170,330 L700,330', 'none', 4, RED, 'marker-end="url(#a)" stroke-dasharray="10 8"')
b = b.replace(circ(120, 330, 40, '#ffd9a0') + circ(120, 330, 10, '#b5527a'), circ(110, 330, 36, '#ffd9a0') + circ(110, 330, 9, '#b5527a'))
put(U, 'term.32', b)
# term.33 guard-like shape at a gate
b = rect(300, 150, 30, 300, '#8f8f98', 4) + rect(470, 150, 30, 300, '#8f8f98', 4) + rect(300, 140, 200, 30, '#6b6b72', 4)
b += path('M400,230 C360,230 340,270 345,320 C350,380 400,420 400,420 C400,420 450,380 455,320 C460,270 440,230 400,230Z', '#b57edc')
b += dot(380, 290, 7) + dot(420, 290, 7) + f'<path d="M382,330 Q400,345 418,330" fill="none" stroke="{INK}" stroke-width="4"/>'
b += rect(300, 420, 200, 12, '#c9ced8', 3) if False else ''
for i in range(3): b += circ(70 + i * 70, 380, 32, '#f4a6b8') + circ(70 + i * 70, 380, 9, '#b5527a')
b += arrow(250, 380, 295, 380)
b += T(400, 540, 'checks, then lets cells through', 's')
put(U, 'term.33', b)
# term.44 syringe beside virus
b = '<g transform="translate(260 300) rotate(-35)">' + rect(-120, -28, 200, 56, '#e8f0f5', 6) + rect(-110, -18, 110, 36, '#9bd3f2', 3) + thin(80, 0, 150, 0, INK, 8) + rect(150, -26, 12, 52, STEEL, 3) + thin(-120, 0, -170, 0, INK, 5) + thin(-170, -4, -230, 0, INK, 3) + '</g>'
def virus(cx, cy, r):
    b = ''.join(thin(cx + (r) * math.cos(a), cy + r * math.sin(a), cx + (r + 28) * math.cos(a), cy + (r + 28) * math.sin(a), INK, 4) + circ(round(cx + (r + 34) * math.cos(a)), round(cy + (r + 34) * math.sin(a)), 8, RED) for a in [k * math.pi / 6 for k in range(12)])
    return b + circ(cx, cy, r, '#f4a6b8')
b = b.replace('<g transform="translate(260 300) rotate(-35)">', '<g transform="translate(200 360) rotate(-35)">')
b += virus(570, 280, 70)
put(U, 'term.44', b)
# term.53 fossil: stone with shell print
b = path('M110,340 C90,200 230,110 400,120 C570,115 710,200 690,360 C680,480 520,520 400,510 C250,520 120,470 110,340Z', '#a9a9b0')
cx, cy = 400, 320
pts = [(cx + (14 + 11 * t) * math.cos(t * 1.0) * 1.0, cy + (14 + 11 * t) * math.sin(t * 1.0)) for t in [i * 0.12 for i in range(0, 105)]]
b += path('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts) + ' Z', '#cfcfd6')
for t in [i * 0.5 for i in range(6, 25)]:
    r0, r1 = 14 + 11 * t, 14 + 11 * (t + 1.0)
    b += thin(round(cx + r0 * math.cos(t)), round(cy + r0 * math.sin(t)), round(cx + (r0 + 10) * math.cos(t)), round(cy + (r0 + 10) * math.sin(t)), INK, 2)
b += wl(pts[:70], INK, 3)
b += T(400, 570, 'a shell printed in stone', 's')
put(U, 'term.53', b)
# term.54 tiny round shape with spikes
b = virus(400, 300, 100) + T(400, 560, 'tiny and round, with spikes', 's')
put(U, 'term.54', b)
# story.3 field after flood
b = rect(0, 0, 800, 600, '#c9b17a', 0) + rect(0, 0, 800, 220, '#bfe3f5', 0) + '<path d="M0,220 L800,220" stroke="#1f2440" stroke-width="3"/>'
for i in range(70):
    x = (i * 83) % 780 + 10; y = 250 + (i * 47) % 320; a = (i * 37) % 160 - 80
    b += f'<g transform="translate({x} {y}) rotate({a})"><path d="M-36,0 Q0,-9 36,0" fill="none" stroke="#9a8438" stroke-width="5" stroke-linecap="round"/><path d="M-30,3 Q0,-3 30,6" fill="none" stroke="#c4aa4e" stroke-width="3" stroke-linecap="round"/></g>'
for x, y in ((200, 420), (400, 350), (600, 470)):
    for k in range(-2, 3): b += thin(x + k * 7, y + 40, x + k * 12, y - 70, '#3b8a2c', 5)
    b += thin(x - 20, y - 5, x + 20, y - 5, RED, 5) + thin(x - 20, y - 5, x - 28, y + 10, RED, 3)
b += T(400, 62, 'After the flood', 's')
put(U, 'story.3', b)

# ================= sleep =================
U = 'sci.health.sleep.L5'
def moon(x, y, r=40): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff2a8" stroke="{INK}" stroke-width="4"/><circle cx="{x+r*.45}" cy="{y-r*.2}" r="{r*.8}" fill="#1b2250"/>'
def brainb(cx, cy, s=1):
    b = el(0, 0, 150, 105, '#f4b6c6')
    for d in ('M-110,-30 Q-70,-80 -20,-40 Q20,-85 70,-40', 'M-130,10 Q-90,-20 -50,15 Q-10,-15 30,20 Q70,-5 110,25', 'M-100,55 Q-60,30 -20,60 Q20,35 50,65'):
        b += f'<path d="{d}" fill="none" stroke="#c46f8a" stroke-width="4" stroke-linecap="round"/>'
    return sc(b, cx, cy, s)
# term.12 retina cell sun line to brain
b = sunb(120, 120, 34) + arrow(160, 150, 250, 230)
b += path('M240,210 L300,210 L300,250 Q320,255 320,275 L320,330 Q300,345 300,330 L300,320 L240,320 L240,250Z', '#9bd36b') if False else ''
b += el(300, 270, 38, 90, '#9bd36b', -25) + circ(250, 330, 20, '#f4a6b8') + thin(230, 340, 120, 420, '#e8943b', 6) + thin(120, 420, 320, 440, '#e8943b', 6) if False else ''
b += el(290, 260, 34, 75, '#9bd36b', -30) + el(250, 335, 38, 30, '#f4a6b8', -30) + wl([(235, 355), (260, 430), (360, 470), (470, 450)], '#e8943b', 6)
b += brainb(600, 420, .7)
b += T(190, 520, 'light-sensing cell', 's') + T(600, 560, 'brain', 's')
put(U, 'term.12', b)
# term.13 brightness ladder
b = ''
items = []
b += title('Bright to dim')
ys = (130, 250, 370, 490)
def lamp(x, y): return f'<g transform="translate({x} {y})">{poly([(-30, 30), (30, 30), (18, -20), (-18, -20)], "#f6c744")}<rect class="o" x="-14" y="30" width="28" height="22" fill="{GREY}"/></g>'
def candle(x, y): return f'<g transform="translate({x} {y})"><rect class="o" x="-14" y="-5" width="28" height="55" fill="#fffdf5"/><path class="o" d="M0,-45 Q14,-20 0,-8 Q-14,-20 0,-45Z" fill="#f28c28"/></g>'
def cloud(x, y): return f'<g transform="translate({x} {y})"><ellipse class="o" cx="0" cy="0" rx="50" ry="24" fill="#e6ecf2"/><circle class="o" cx="-22" cy="-14" r="20" fill="#e6ecf2"/><circle class="o" cx="14" cy="-20" r="24" fill="#e6ecf2"/><ellipse cx="0" cy="4" rx="46" ry="16" fill="#e6ecf2"/></g>'
b += sunb(130, 130, 28) + cloud(130, 250) + lamp(130, 360) + candle(130, 480)
for i, L in enumerate((520, 340, 190, 60)): b += rect(230, ys[i] - 22, L, 44, [YEL, '#ffe28a', '#fff0b8', '#fff8dd'][i], 6)
b += T(240, 565, 'light that reaches the eye', 's', 'start')
put(U, 'term.13', b)
# term.15 head outline pea
b = el(400, 300, 190, 220, '#f2d5b8') if False else path('M250,300 C240,150 330,70 430,80 C540,90 590,180 580,280 C575,340 540,360 530,400 L530,470 L380,470 L380,420 C330,420 255,380 250,300Z', '#f2d5b8')
b += el(420, 230, 120, 80, '#f4b6c6') + f'<path d="M330,230 Q380,180 440,220 Q480,190 520,240" fill="none" stroke="#c46f8a" stroke-width="4"/>'
b += circ(430, 250, 12, RED) + thin(448, 258, 640, 330, INK, 3) + T(640, 360, 'pineal gland', 's')
b += T(640, 390, '(pea-sized)', 's')
put(U, 'term.15', b)
# term.20 jet lag clocks + suitcase
def clk(x, y, hr, mn, r=80, f='#fff'):
    a = hr % 12 * 30 + mn * .5; m = mn * 6
    px, py = pol(x, y, r * .5, a); qx, qy = pol(x, y, r * .78, m)
    return circ(x, y, r, f) + ''.join(thin(*pol(x, y, r * .88, k * 30), *pol(x, y, r * .98, k * 30), INK, 3) for k in range(12)) + thin(x, y, px, py, INK, 6) + thin(x, y, qx, qy, INK, 4) + dot(x, y, 6)
b = clk(200, 220, 10, 0) + T(200, 350, 'home: 10 at night', 's') if False else ''
b = clk(200, 200, 3, 0, 90, '#fff') + T(200, 330, 'home clock', 's') + clk(600, 200, 10, 30, 90, '#e8f0f5') + T(600, 330, 'clock here', 's')
b += rect(310, 420, 180, 120, '#8b5a2b', 14) + path('M360,420 L360,395 Q360,380 375,380 L425,380 Q440,380 440,395 L440,420', 'none', 6) + thin(310, 480, 490, 480, INK, 4) + circ(400, 480, 10, YEL)
b += '<text x="400" y="230" text-anchor="middle" style="font:700 90px sans-serif;fill:#e8593b">≠</text>'
put(U, 'term.20', b)
# term.25 brain cutaway seahorse
b = el(400, 300, 300, 210, '#f4b6c6') + path('M170,300 Q400,240 640,300', 'none', 5, '#c46f8a') if False else el(400, 300, 300, 210, '#f4b6c6')
for d in ('M150,230 Q250,140 330,220 Q420,130 520,220 Q580,160 640,240', 'M130,330 Q220,270 300,340 Q390,270 470,350 Q560,300 660,350'):
    b += f'<path d="{d}" fill="none" stroke="#c46f8a" stroke-width="5" stroke-linecap="round"/>'
b += path('M300,430 C230,400 260,330 340,330 C420,330 470,380 420,420 C390,440 360,410 390,390', 'none', 18, '#9b6bdc') + path('M300,430 C230,400 260,330 340,330 C420,330 470,380 420,420 C390,440 360,410 390,390', 'none', 6, '#c9a8f0')
b = b.replace('class="o" d="M300,430', 'class="n" d="M300,430')
b += T(560, 480, 'hippocampus', 's') + thin(500, 470, 440, 420, INK, 3)
put(U, 'term.25', b)
# term.26 fragile sketch to firm drawing
b = ''
for x, solid in ((200, False), (600, True)):
    st = f'stroke="{INK}" stroke-width="{6 if solid else 3}" fill="none" ' + ('' if solid else 'stroke-dasharray="6 9" opacity=".6"')
    b += f'<path d="M{x-80},330 L{x},230 L{x+80},330 L{x+80},440 L{x-80},440Z" {st}/><rect x="{x-20}" y="370" width="40" height="70" {st}/><rect x="{x+25}" y="345" width="30" height="30" {st}/>'
    if solid: b += f'<path d="M{x-80},330 L{x},230 L{x+80},330Z" fill="{RED}" stroke="{INK}" stroke-width="6"/>' + rect(x - 20, 370, 40, 70, '#a9794a', 2) + rect(x - 80, 330, 160, 110, 'none', 0) if False else ''
b += arrow(310, 340, 490, 340) + T(200, 500, 'fragile', 's') + T(600, 500, 'firm', 's')
b = b.replace('stroke-width="6" fill="none"', 'stroke-width="6" fill="none"')
put(U, 'term.26', b)
# term.27 dots lighting in order, slow and fast
b = ''
for y, lab, n in ((200, 'once slowly', 8), (400, 'once fast', 8)):
    b += thin(80, y, 720, y, INK, 3) + T(400, y - 60, lab, 's')
    for i in range(n): b += circ(110 + i * 80, y, 24, YEL if (y == 200 and i < 5) or (y == 400) else '#fff')
    b += arrow(90, y + 55, 330 if y == 200 else 700, y + 55)
put(U, 'term.27', b)
# term.28 long slow wave
b = rect(60, 160, 680, 280, '#fffdf5', 4) + wl([(80 + i * 4, 300 + 80 * math.sin(i / 14)) for i in range(0, 163)], BLUE, 6)
b += moon(120, 90, 30) + T(560, 90, 'slow, big waves', 's') + T(400, 500, 'deep sleep', 's')
put(U, 'term.28', b)
# term.30 pond scum under microscope
b = circ(400, 300, 250, '#e9f5d8') + f'<clipPath id="c"><circle cx="400" cy="300" r="246"/></clipPath><g clip-path="url(#c)">'
rr = random.Random(3)
for k in range(9):
    x0 = rr.randint(100, 500); y0 = rr.randint(100, 500); a = rr.uniform(-.6, .6) + (0 if k % 2 else 2.2)
    for j in range(9): b += circ(round(x0 + j * 22 * math.cos(a)), round(y0 + j * 22 * math.sin(a)), 11, '#4f9a3a')
b += '</g>' + circ(400, 300, 250, 'none') + T(400, 580, 'green pond scum, magnified', 's')
put(U, 'term.30', b, '#2a2a3a')
# term.31 plankton rising
b = rect(0, 150, 800, 450, '#2a6fa8', 0) + wl([(i * 20, 150 + 8 * math.sin(i / 2)) for i in range(0, 41)], '#fff6e0', 5) + moon(660, 70, 40)
for i, (x, y) in enumerate(((120, 480), (260, 420), (400, 500), (540, 440), (660, 500), (330, 330), (500, 330), (180, 300))):
    b += circ(x, y, 10, '#b6f08a') + arrow(x, y - 20, x, y - 70) if i < 5 else circ(x, y, 10, '#b6f08a') + arrow(x, y - 20, x, y - 60)
b += T(400, 580, 'tiny drifters rise at night', 's')
put(U, 'term.31', b, '#1b2250')
# term.32 coral fossil
b = path('M80,440 C60,260 200,100 400,90 C600,100 740,260 720,440 C700,540 100,540 80,440Z', '#b8a58a')
cx, cy = 400, 310
b += circ(cx, cy, 130, '#d9c9a8')
for r in (30, 60, 95, 125): b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
for k in range(16): b += thin(round(cx + 20 * math.cos(k * .3927)), round(cy + 20 * math.sin(k * .3927)), round(cx + 130 * math.cos(k * .3927)), round(cy + 130 * math.sin(k * .3927)), INK, 2)
b += T(400, 575, 'fine lines: growth rings in the coral', 's')
put(U, 'term.32', b)
# term.33 beings changing slowly
b = ''
for i in range(5):
    x = 100 + i * 150; t = i / 4
    col = '#%02x%02x%02x' % (int(122 + (232 - 122) * t), int(182 + (89 - 182) * t), int(72 + (59 - 72) * t))
    b += el(x, 300, 50 - 14 * t, 30 + 20 * t, col) + dot(x - 20 + 4 * t, 290, 5) + thin(x + 40 - 14 * t, 300, x + 70 - 18 * t, 280 - 14 * t, INK, 4) if False else el(x, 300, 52 - 10 * t, 30 + 22 * t, col) + dot(x - 20, 292 - 6 * t, 5)
    if i < 4: b += arrow(x + 62, 300, x + 98, 300)
b += T(400, 430, 'small changes over very long time', 's')
put(U, 'term.33', b)
# term.34 cell with fuel arrow
b = el(400, 300, 220, 160, '#f4a6b8') + circ(400, 300, 40, '#b5527a') + el(300, 230, 45, 22, '#e8943b', 20) + el(500, 360, 45, 22, '#e8943b', -20) + el(480, 220, 40, 20, '#e8943b', -30)
b += arrow(40, 300, 170, 300) + circ(60, 300, 14, '#ffd84a') + T(80, 360, 'fuel', 's') + T(400, 520, 'cell', 's')
put(U, 'term.34', b)
# term.38 three ripples and still circle
b = ''
for r, o in ((50, 1), (95, .8), (140, .6)): b += f'<circle cx="250" cy="260" r="{r}" fill="none" stroke="{BLUE}" stroke-width="6" opacity="{o}"/>'
b += circ(250, 260, 10, BLUE) + circ(560, 260, 100, '#bfe3f5') + T(560, 400, 'still', 's') + T(250, 440, 'ripples', 's')
b += T(250, 100, 'on top', 's') + T(560, 100, 'beneath', 's')
put(U, 'term.38', b)
# story.3 hatchlings
b = rect(0, 0, 800, 600, '#1b2250', 0) + stars(30) + moon(640, 80, 40) + rect(0, 190, 800, 410, '#2a6fa8', 0)
b += '<rect x="0" y="360" width="800" height="240" fill="#d9c28a"/><path d="M0,360 Q200,330 400,360 T800,360 L800,380 L0,380Z" fill="#fff6e0" opacity=".6"/>'
b += rect(70, 250, 14, 190, '#6b4a3a', 3) + circ(77, 240, 28, '#ffe28a') + ''.join(f'<path d="M77,240 L{77+90*math.cos(a):.0f},{240+90*math.sin(a):.0f}" stroke="#ffe28a" stroke-width="3" opacity=".5"/>' for a in [k * .5 for k in range(-3, 5)])
def hatch(x, y, rot): return f'<g transform="translate({x} {y}) rotate({rot})">{el(0, 0, 18, 12, "#5b6a3a")}{el(18, 0, 7, 6, "#5b6a3a")}{thin(-4, -10, -12, -20, INK, 4)}{thin(-4, 10, -12, 20, INK, 4)}</g>'
for x, y in ((190, 400), (230, 450), (170, 480), (260, 410), (300, 470), (210, 520), (330, 520)): b += hatch(x, y, 180 if x < 300 else 0) if False else ''
for i, (x, y) in enumerate(((190, 400), (230, 460), (170, 500))): b += hatch(x, y, 180)
for x, y in ((500, 410), (560, 460), (620, 420), (540, 520)): b += hatch(x, y, -90)
b += rect(380, 330, 8, 130, '#6b4a3a', 2) + rect(420, 330, 8, 130, '#6b4a3a', 2) + rect(380, 350, 48, 96, '#4a4a5a', 3) if False else ''
b += T(120, 575, 'lamp', 's') + T(560, 575, 'sea', 's') if False else ''
b += T(120, 575, 'street lamp', 's') + T(580, 575, 'waves', 's')
b += rect(330, 340, 10, 150, '#6b4a3a', 2) + rect(400, 340, 10, 150, '#6b4a3a', 2) + rect(330, 350, 80, 110, '#4a4a5a', 3) + T(370, 330, 'shade', 's')
put(U, 'story.3', b)

# ================= diseases of modern living =================
U = 'sci.health.diseases-of-modern-living.L5'
def lab(x, y, s): return T(x, y, s, 's')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def virusb(cx, cy, r, col='#f4a6b8'):
    b = ''.join(thin(cx + r * math.cos(a), cy + r * math.sin(a), cx + (r + 22) * math.cos(a), cy + (r + 22) * math.sin(a), INK, 4) + circ(round(cx + (r + 28) * math.cos(a)), round(cy + (r + 28) * math.sin(a)), 7, RED) for a in [k * math.pi / 6 for k in range(12)])
    return b + circ(cx, cy, r, col)
def rod(cx, cy, w=130, h=56, col='#9bd36b'): return el(cx, cy, w / 2, h / 2, col) + dot(cx - 20, cy - 4, 5, '#3b7a2c') + dot(cx + 22, cy + 6, 5, '#3b7a2c')
def glucose(x, y, r=11): return circ(x, y, r, '#ffd84a')
def gut(): return tube('M120,200 C300,200 300,330 150,330 C20,330 20,430 200,430 C380,430 480,260 640,300', 46, '#f4b6a8')
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def dna(x, y, L=300, s=1):
    b = ''
    for i in range(0, L, 6):
        yy = y + 40 * math.sin(i / 25 * s)
        b += ''
    p1 = [(x + i, y + 36 * math.sin(i / 26)) for i in range(0, L + 1, 5)]; p2 = [(x + i, y - 36 * math.sin(i / 26)) for i in range(0, L + 1, 5)]
    for i in range(0, L, 20): b += thin(x + i, y + 36 * math.sin(i / 26), x + i, y - 36 * math.sin(i / 26), '#8aa0d0', 3)
    return b + wl(p1, BLUE, 6) + wl(p2, RED, 6)
# term.0 typhoid bacteria germs
b = ''.join(wl(sine, '#3b7a2c', 4) for sine in [[(230 + i, 270 + k * 28 + 8 * math.sin(i / 8 + k)) for i in range(-110, 1, 5)] for k in range(3)]) if False else ''
b += el(400, 300, 150, 66, '#9bd36b') + dot(350, 290, 7, '#3b7a2c') + dot(450, 315, 7, '#3b7a2c')
for k in range(4): b += wl([(250 - i, 260 + k * 26 + 8 * math.sin(i / 8 + k)) for i in range(0, 110, 4)], '#3b7a2c', 4)
b += lab(400, 440, 'typhoid germ (a bacterium)') + lab(400, 180, 'a germ')
put(U, 'term.0', b)
# term.1 cold and malaria
b = virusb(200, 290, 70) + lab(200, 440, 'cold: a virus') + el(600, 290, 100, 70, '#e8593b') + el(600, 290, 50, 32, '#c0392b') if False else ''
b = virusb(200, 290, 70) + lab(200, 440, 'cold: a virus')
b += circ(600, 290, 90, '#e8593b') + circ(600, 290, 30, '#f9c6c0') + f'<path d="M575,255 A40,40 0 0 1 640,300 A32,32 0 0 0 575,255Z" fill="#8e44ad" stroke="{INK}" stroke-width="3"/>' + lab(600, 440, 'malaria: a parasite in blood')
b += T(400, 120, 'both can pass from one person to another', 's') + T(400, 150, '(malaria by a mosquito)', 's')
put(U, 'term.1', b)
# term.3 genes and fat storing
b = dna(60, 280, 300) + arrow(380, 280, 470, 280) + circ(600, 280, 90, '#ffe9a8') + circ(600, 280, 30, '#f6c744') + lab(600, 430, 'how the body stores food') + lab(210, 380, 'genes')
put(U, 'term.3', b)
# term.4 rice roti fruit -> glucose
b = circ(120, 200, 55, '#fff') + ''.join(el(100 + (i % 3) * 20, 190 + (i // 3) * 16, 8, 4, '#f3ead1', 20) for i in range(9)) + lab(120, 290, 'rice')
b += circ(120, 400, 50, '#e8c27a') + lab(120, 490, 'roti') + circ(260, 300, 40, '#e8593b') + lab(260, 370, 'fruit')
b += tube('M340,300 C420,300 420,300 500,300 C580,300 600,360 700,330', 56, '#f4b6a8')
b += ''.join(glucose(450 + i * 30, 300 + (i % 2) * 10 - 4) for i in range(5)) + lab(520, 240, 'gut') + lab(640, 400, 'glucose') + arrow(630, 380, 620, 340)
put(U, 'term.4', b)
# term.6 insulin is a hormone
b = el(220, 270, 110, 55, '#f6b26b', 10) + lab(220, 370, 'pancreas')
b += tube('M330,260 C470,200 560,200 720,260', 24, '#e8593b') + lab(560, 170, 'blood')
b += ''.join(circ(380 + i * 70, 248 - (i % 2) * 8 if False else 236 + i * 4, 10, '#8e44ad') for i in range(4)) + lab(530, 330, 'insulin: a message') + lab(530, 360, 'carried in the blood')
put(U, 'term.6', b)
# term.7 after meal insulin -> muscle takes glucose
b = rect(300, 200, 360, 200, '#e8a0a0', 30) + ''.join(thin(310, 230 + k * 40, 650, 230 + k * 40, '#c46f8a', 3) for k in range(4)) + lab(480, 450, 'muscle')
b += rect(292, 270, 16, 60, '#8e44ad', 3) + ''.join(glucose(130 + i * 34, 280 + (i % 3) * 18) for i in range(4)) + arrow(250, 300, 330, 300) + lab(160, 380, 'glucose') + circ(300, 255, 10, '#8e44ad') + lab(300, 235, 'insulin')
b += lab(400, 100, 'after a meal')
put(U, 'term.7', b)
# term.9 builds over many years
b = poly([(80, 360), (720, 360), (720, 260), (80, 330)], '#f6c744') + thin(80, 420, 720, 420, INK, 4)
for i in range(6): b += thin(80 + i * 128, 410, 80 + i * 128, 430, INK, 3) + lab(80 + i * 128, 465, f'year {i}') if i else thin(80, 410, 80, 430, INK, 3) + lab(80, 465, 'start')
b += lab(400, 160, 'many years, often with no early signs') + lab(400, 220, 'slowly builds')
b = b.replace(poly([(80, 360), (720, 360), (720, 260), (80, 330)], '#f6c744'), poly([(80, 400), (720, 400), (720, 270), (80, 390)], '#f28c28'))
put(U, 'term.9', b)
# term.11 movement and food turn prediabetes back
b = rect(60, 220, 190, 90, '#f6c744', 14) + lab(155, 275, 'normal') + rect(300, 220, 200, 90, '#f28c28', 14) + lab(400, 275, 'prediabetes') + rect(550, 220, 190, 90, RED, 14) + lab(645, 275, 'diabetes')
b += path('M400,330 C400,420 155,420 155,330', 'none', 5, GREEN, 'marker-end="url(#a)"') + lab(280, 470, 'move more, eat better')
put(U, 'term.11', b)
# term.15 sodium holds water
b = tube('M60,300 L740,300', 160, '#e8a0a0') + ''.join(circ(150 + i * 110, 270 + (i % 2) * 60, 20, '#bfbfc6') + T(150 + i * 110, 278 + (i % 2) * 60, 'Na', 's') for i in range(6))
b += ''.join(drop(150 + i * 110 + 40, 300 + (i % 2) * 40 - 20, .8) for i in range(6))
b += lab(400, 170, 'more sodium  =  more water stays in the blood') + lab(400, 460, 'blood vessel')
put(U, 'term.15', b)
# term.20 walk uses meal's energy
b = circ(160, 300, 90, '#fff') + circ(160, 300, 60, '#f3ead1') + circ(130, 290, 15, '#e8c27a') + circ(190, 320, 14, '#e8593b') + circ(150, 340, 12, GREEN) + lab(160, 430, 'your last meal')
b += arrow(280, 300, 450, 300) + lab(365, 270, 'energy')
for i in range(3): b += el(560 + i * 70, 340 - i * 40, 22, 40, '#8b5a2b', -15 + i * 5) + el(590 + i * 70, 260 - i * 40, 22, 40, '#8b5a2b', -15 + i * 5) if False else ''
for i in range(4): b += el(520 + i * 60, 360 - i * 50 + (14 if i % 2 else -14), 16, 28, '#8b5a2b', 15)
b += lab(620, 450, 'a walk')
put(U, 'term.20', b)
# term.24 phone screen time
b = rect(300, 100, 200, 400, '#2a2a3a', 30) + rect(315, 140, 170, 310, '#bfe3f5', 8) + circ(400, 475, 12, '#555')
b += rect(315, 360, 170, 90, '#6aa84f', 0) + circ(400, 270, 22, RED) + thin(380, 250, 420, 290, '#fff6e0', 3) + thin(380, 290, 420, 250, '#fff6e0', 3) if False else ''
b += circ(400, 300, 26, RED) + path('M385,285 Q400,300 385,315', 'none', 3, '#fff6e0') + path('M415,285 Q400,300 415,315', 'none', 3, '#fff6e0') + rect(330, 380, 140, 54, '#6aa84f', 4) + lab(400, 416, 'live match')
b += lab(600, 300, 'screen time') + arrow(590, 310, 510, 330)
put(U, 'term.24', b)
# term.31 small part of iron absorbed
b = ''.join(f'<g transform="translate({90+i*70} {250+(i%2)*40}) rotate({-30+i*10})">{el(0,0,30,14,GREEN)}</g>' for i in range(4)) + lab(210, 360, 'plant foods')
b += ''.join(circ(500 + (i % 5) * 28, 240 + (i // 5) * 28, 11, '#8f8f98') for i in range(10)) + lab(560, 340, 'iron in food') if False else ''
b += ''.join(circ(430 + (i % 5) * 30, 210 + (i // 5) * 30, 12, '#8f8f98') + T(430 + (i % 5) * 30, 215 + (i // 5) * 30, 'Fe', 's') if False else circ(430 + (i % 5) * 30, 210 + (i // 5) * 30, 12, '#8f8f98') for i in range(10))
b += lab(500, 310, 'iron in the food') + rect(600, 380, 150, 100, '#f4b6a8', 20) + circ(650, 420, 12, '#8f8f98') + lab(675, 520, 'absorbed') + arrow(520, 330, 620, 380)
put(U, 'term.31', b)
# term.32 tannin in tea holds iron
b = path('M240,260 L240,400 Q240,470 320,470 L420,470 Q500,470 500,400 L500,260Z', '#c9722a') + path('M500,300 Q570,300 570,350 Q570,400 495,390', 'none', 10) + el(370, 260, 130, 14, '#8b4a1a')
b += ''.join(circ(300 + i * 40, 360 + (i % 2) * 30, 12, '#8f8f98') for i in range(4)) + ''.join(f'<path d="M{300+i*40},{360+(i%2)*30} l20,-14" stroke="#5a2a0a" stroke-width="5"/>' for i in range(3)) if False else ''
for i in range(4): b += circ(310 + i * 40, 350 + (i % 2) * 40, 12, '#8f8f98') + wl([(322 + i * 40, 350 + (i % 2) * 40), (338 + i * 40, 365 + (i % 2) * 40 - 20)], '#5a2a0a', 5)
b += lab(370, 530, 'tea holds the iron') + wl([(330, 215), (330, 185), (350, 160)], '#9aa0b0', 5) + wl([(390, 215), (390, 185), (410, 160)], '#9aa0b0', 5)
put(U, 'term.32', b)
# term.34 soaking and sprouting
b = ''
for i, x in enumerate((140, 400, 660)):
    b += rect(x - 60, 300, 120, 140, '#c9a46b', 30) if False else ''
b += el(140, 380, 40, 26, '#c9a46b') + lab(140, 470, 'dry seed') + el(400, 380, 44, 30, '#d9b87c') + ''.join(drop(380 + k * 30, 330 + (k % 2) * 4, .5) for k in range(3)) + lab(400, 470, 'soaked')
b += el(660, 400, 44, 30, '#d9b87c') + thin(660, 375, 660, 280, '#7ab648', 7) + el(640, 270, 20, 10, GREEN, -30) + el(682, 262, 20, 10, GREEN, 30) + lab(660, 470, 'sprouted')
b += arrow(200, 380, 330, 380) + arrow(470, 380, 590, 380) + lab(400, 150, 'soaking and sprouting break down phytate')
put(U, 'term.34', b)
# term.35 spinach and dal
b = ''.join(el(150 + k * 60, 330 - (k % 2) * 20, 60, 36, GREEN, -20 + k * 20) for k in range(3)) + lab(210, 440, 'spinach')
b += path('M440,320 Q440,460 560,460 Q680,460 680,320Z', '#e8943b') + el(560, 320, 120, 26, '#f6c744') + lab(560, 510, 'dal') + lab(400, 150, 'both hold folate') + arrow(340, 300, 420, 280) if False else ''
b += path('M440,320 Q440,460 560,460 Q680,460 680,320Z', '#e8943b') + el(560, 320, 120, 26, '#f6c744') + lab(560, 510, 'dal') + lab(400, 150, 'both hold folate')
put(U, 'term.35', b)
# term.39 daily walk calendar
b = rect(120, 120, 340, 320, '#fff', 8) + rect(120, 120, 340, 60, RED, 8)
for r in range(4):
    for c in range(5):
        x = 150 + c * 62; y = 210 + r * 56
        b += circ(x + 16, y + 16, 18, '#fff') if False else rect(x, y, 48, 44, '#e9f5d8', 3) + (thin(x + 10, y + 24, x + 20, y + 34, GREEN, 6) + thin(x + 20, y + 34, x + 38, y + 10, GREEN, 6))
b += ''.join(el(580, 460 - i * 80 + (16 if i % 2 else -16), 18, 34, '#8b5a2b', 15) for i in range(4)) + lab(580, 540, 'a walk every day')
put(U, 'term.39', b)
# term.41 long sitting
b = rect(280, 200, 40, 200, '#6b4a3a', 4) + rect(280, 360, 180, 30, '#6b4a3a', 4) + rect(430, 390, 30, 110, '#6b4a3a', 4) + rect(280, 390, 30, 110, '#6b4a3a', 4) + rect(100, 520, 600, 8, INK, 0) if False else ''
b += rect(300, 180, 30, 190, '#8b5a2b', 6) + rect(300, 340, 190, 30, '#8b5a2b', 6) + rect(310, 370, 24, 130, '#8b5a2b', 4) + rect(466, 370, 24, 130, '#8b5a2b', 4) + thin(80, 500, 720, 500, INK, 4)
b += clk(620, 220, 3, 0, 80) + lab(620, 340, 'hours pass') + lab(400, 560, 'long sitting')
put(U, 'term.41', b)
# term.43 531 trial
b = lab(400, 80, 'Chennai trial: 531 grown-ups') + ''
for i in range(60):
    r, c = divmod(i, 12); b += circ(150 + c * 44, 160 + r * 44, 14, (BLUE, ORG)[(i % 12) // 6]) if False else circ(130 + c * 50, 150 + r * 50, 16, BLUE)
b += lab(400, 480, 'followed for years') + arrow(150, 520, 650, 520)
put(U, 'term.43', b)

# ================= how diseases spread (abstract nodes) =================
U = 'sci.health.how-diseases-spread.L5'
def node(x, y, r=30, f='#bfe3f5', face=None):
    b = circ(x, y, r, f)
    if face == 'smile': b += dot(x - r * .3, y - r * .15, 3) + dot(x + r * .3, y - r * .15, 3) + f'<path d="M{x-r*.35},{y+r*.25} Q{x},{y+r*.65} {x+r*.35},{y+r*.25}" fill="none" stroke="{INK}" stroke-width="3"/>'
    if face == 'sick': b += dot(x - r * .3, y - r * .15, 3) + dot(x + r * .3, y - r * .15, 3) + f'<path d="M{x-r*.35},{y+r*.5} Q{x},{y+r*.2} {x+r*.35},{y+r*.5}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return b
def germ(x, y, r=9): return circ(x, y, r, '#8e44ad') + ''.join(thin(x + r * math.cos(a), y + r * math.sin(a), x + (r + 6) * math.cos(a), y + (r + 6) * math.sin(a), '#8e44ad', 3) for a in [k * math.pi / 3 for k in range(6)])
def shield(x, y, s=1): return g(path('M0,-70 L55,-45 Q55,30 0,70 Q-55,30 -55,-45Z', 'none', 8, '#4aa3df'), x, y, s)
b = node(180, 300, 50, '#f4a6b8', 'sick') + node(620, 300, 50, '#bfe3f5', 'smile') + arrow(240, 300, 560, 300) + ''.join(germ(300 + i * 80, 270) for i in range(3)) + lab(400, 450, 'a germ passes across')
put(U, 'term.3', b)
b = node(400, 160, 50, '#f4a6b8', 'sick') + node(180, 430, 46, '#bfe3f5', 'smile') + node(620, 430, 46, '#bfe3f5', 'smile') + arrow(360, 205, 225, 395) + arrow(440, 205, 575, 395) + lab(400, 560, 'one sick, two more at risk')
put(U, 'term.10', b)
b = node(400, 300, 50, '#bfe3f5', 'smile') + shield(400, 300, 1.8) + lab(400, 550, 'protected')
put(U, 'term.11', b)
b = node(520, 300, 50, '#bfe3f5', 'sick') + arrow(120, 300, 450, 300) + ''.join(germ(160 + i * 90, 270) for i in range(3)) + lab(400, 500, 'nothing in the way')
put(U, 'term.12', b)
b = node(400, 280, 70, '#bfe3f5', 'smile') + thin(350, 360, 380, 400, GREEN, 18) + thin(380, 400, 460, 300, GREEN, 18) if False else node(400, 260, 80, '#bfe3f5', 'smile') + thin(340, 400, 380, 440, GREEN, 18) + thin(380, 440, 470, 350, GREEN, 18)
b += lab(400, 540, 'safe')
put(U, 'term.13', b)
b = circ(400, 300, 220, 'none') + f'<circle cx="400" cy="300" r="190" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8"/>' + node(400, 300, 46, '#f4a6b8', 'sick')
for k in range(8): b += node(round(400 + 190 * math.cos(k * math.pi / 4)), round(300 + 190 * math.sin(k * math.pi / 4)), 30, '#bfe3f5')
b = b.replace(circ(400, 300, 220, 'none'), '') + lab(400, 580, 'a ring around one case')
put(U, 'term.16', b)
b = node(260, 280, 50, '#bfe3f5', 'smile') + node(540, 280, 50, '#f4a6b8', 'sick') + f'<line x1="315" y1="280" x2="485" y2="280" stroke="{INK}" stroke-width="5" stroke-dasharray="4 12" stroke-linecap="round"/>' + lab(400, 240, 'close') + lab(400, 450, 'a germ can jump the gap')
put(U, 'term.19', b)
b = ''
names = [(400, 300), (200, 160), (600, 160), (150, 400), (330, 480), (480, 490), (650, 410), (400, 110)]
for i in range(1, len(names)): b += thin(*names[0], *names[i], INK, 3)
b += thin(200, 160, 150, 400, INK, 3) + thin(600, 160, 650, 410, INK, 3)
for i, (x, y) in enumerate(names): b += rect(x - 50, y - 18, 100, 36, '#f4a6b8' if i == 0 else '#fff', 10) + thin(x - 30, y, x + 30, y, INK, 3)
put(U, 'term.20', b)
b = rect(370, 520, 60, 30, STEEL, 4) + rect(392, 220, 16, 300, STEEL, 2) + thin(190, 190, 610, 250, INK, 8) + circ(400, 220, 12, RED)
for x, y, w, c, n in ((190, 190, 60, '#8f8f98', 'small'), (610, 250, 100, '#555', 'large')):
    b += thin(x, y, x - 50, y + 120, INK, 3) + thin(x, y, x + 50, y + 120, INK, 3) + el(x, y + 125, 62, 12, STEEL) + rect(x - w / 2, y + 125 - 50, w, 50, c, 6) + lab(x, y + 190, n)
put(U, 'term.31', b)
b = node(180, 130, 28, '#f4a6b8', 'sick')
tree = [(180, 130), (330, 130), (480, 130), (640, 130)]
b = ''
def edge(a, c): return thin(a[0], a[1], c[0], c[1], INK, 4)
p0 = (400, 90); p1 = [(250, 210), (550, 210)]; p2 = [(170, 340), (330, 340), (470, 340), (630, 340)]
b += ''.join(edge(p0, p) for p in p1) + edge(p1[0], p2[0]) + edge(p1[0], p2[1]) + edge(p1[1], p2[2]) + edge(p1[1], p2[3])
b += node(*p0, 28, '#f4a6b8') + ''.join(node(*p, 26, '#f4a6b8') for p in p1) + ''.join(node(*p, 24, '#f4a6b8') for p in p2[:3]) + node(*p2[3], 24, '#f4a6b8')
b += edge(p2[0], (170, 470)) + node(170, 470, 24, '#f4a6b8')
# end icons: notebook and vaccine box
b += edge(p2[1], (330, 470)) + edge(p2[2], (470, 470)) + edge(p2[3], (630, 470))
b += node(330, 470, 24, '#bfe3f5') + rect(436, 445, 70, 50, '#fffdf5', 4) + thin(448, 460, 494, 460, '#7a86a0', 3) + thin(448, 475, 494, 475, '#7a86a0', 3) + rect(595, 445, 70, 50, '#fff', 4) + thin(630, 450, 630, 490, RED, 6) + thin(610, 470, 650, 470, RED, 6)
b += lab(470, 530, 'notebook') + lab(630, 530, 'vaccine box') + lab(400, 580, 'one, two, four ... until a branch is stopped') if False else lab(470, 535, 'notebook') + lab(630, 535, 'vaccine box')
put(U, 'summary', b)
b = node(400, 280, 70, '#bfe3f5', 'smile') + ''.join(germ(400 + 130 * math.cos(a), 280 + 130 * math.sin(a), 10) for a in (2.5, 3.1, 3.7)) if False else node(480, 300, 70, '#bfe3f5', 'smile') + germ(330, 270) + germ(300, 320) + germ(350, 350) + lab(400, 500, 'a germ lives on, unseen')
put(U, 'term.38', b)

# ================= medicines and poisons =================
U = 'sci.health.medicines-and-poisons.L5'
def bottle(x, y, s=1, f='#9bd3f2'): return g(path('M-22,-60 L22,-60 L22,-40 Q50,-30 50,0 L50,60 Q50,70 40,70 L-40,70 Q-50,70 -50,60 L-50,0 Q-50,-30 -22,-40Z', f) + rect(-26, -78, 52, 20, '#8b5a2b', 4) + rect(-36, 0, 72, 40, '#fff6e0', 3), x, y, s)
def cobra(x, y, s=1):
    b = tube('M-150,150 C-60,150 -120,100 -40,90 C40,80 -10,40 30,10', 40, '#c9a84a')
    b += path('M30,-90 C-30,-100 -50,-10 20,30 C90,-10 100,-100 30,-90Z', '#d9b85a') + el(30, -55, 26, 22, '#c9a84a') + dot(22, -60, 4) + dot(42, -60, 4)
    b += thin(24, -42, 22, -22, '#fff', 3) + thin(38, -42, 40, -22, '#fff', 3) + wl([(30, -38), (30, -26), (22, -16)], RED, 3) if False else ''
    b += thin(24, -40, 22, -20, '#fff6e0', 4) + thin(38, -40, 40, -20, '#fff6e0', 4)
    return g(b, x, y, s)
def periwinkle(x, y, s=1):
    b = thin(0, 0, 0, 90, '#3b7a2c', 7) + el(-26, 60, 24, 11, GREEN, -30) + el(26, 70, 24, 11, GREEN, 30)
    for k in range(5): b += g(el(0, -26, 16, 26, '#f28bb4'), 0, 0, 1, k * 72)
    return g(b + circ(0, 0, 9, '#ffe28a'), x, y, s)
def petri(x, y, s=1):
    b = circ(0, 0, 70, '#e8f0f5') + circ(0, 0, 58, '#e8e0a0')
    for k in range(40): b += dot(round(58 * 0.9 * math.cos(k * 2.4) * ((k % 7) / 7 + .3)), round(58 * 0.9 * math.sin(k * 2.4) * ((k % 7) / 7 + .3)), 3, '#b08a2a')
    return g(circ(0, 0, 70, '#e8f0f5') + circ(0, 0, 58, '#e8e0a0') + circ(0, 0, 24, '#fffbe6') + ''.join(dot(round(46 * math.cos(k * .55)), round(46 * math.sin(k * .55)), 3, '#b08a2a') for k in range(12)), x, y, s)
def factory(x, y, s=1): return g(rect(-60, 0, 120, 70, '#8f8f98', 3) + rect(-50, -70, 26, 70, '#6b6b72', 3) + rect(20, -40, 22, 40, '#6b6b72', 3) + wl([(-37, -85), (-30, -110), (-42, -135)], '#bfbfc6', 6), x, y, s)
b = bottle(400, 300, 1.4) + petri(130, 130, .9) + cobra(150, 460, .7) + periwinkle(650, 150, 1) + factory(650, 470, 1)
b += thin(205, 150, 340, 270, '#8e44ad', 4) + thin(220, 420, 340, 340, '#8e44ad', 4) + thin(600, 190, 460, 270, '#8e44ad', 4) + thin(600, 440, 460, 340, '#8e44ad', 4)
put(U, 'summary', b)
b = cobra(250, 300, 1.1) + ''.join(drop(560 + i * 50, 280 + i * 30, .6, '#e8d85a') for i in range(3))
b += circ(540, 200, 80, 'none') + f'<circle cx="540" cy="200" r="78" fill="#fff" opacity=".35" stroke="{INK}" stroke-width="8"/>' + thin(598, 258, 660, 330, INK, 14) + drop(540, 210, 1, '#e8d85a')
b = cobra(230, 330, 1.2) + f'<circle cx="540" cy="220" r="80" fill="#e8f5ff" stroke="{INK}" stroke-width="8"/>' + thin(598, 278, 670, 350, INK, 16) + drop(540, 235, 1.4, '#e8d85a') + lab(540, 140, 'venom drops') if False else cobra(230, 330, 1.2) + f'<circle cx="540" cy="220" r="80" fill="#e8f5ff" stroke="{INK}" stroke-width="8"/>' + thin(598, 278, 670, 350, INK, 16) + drop(540, 235, 1.4, '#e8d85a') + lab(540, 140, 'venom, close up')
put(U, 'term.6', b)
b = rect(140, 110, 520, 380, '#fffdf5', 8) + rect(160, 130, 480, 340, 'none', 0) + f'<rect x="160" y="130" width="480" height="340" fill="none" stroke="{ORG}" stroke-width="6"/>' + lab(400, 200, 'CERTIFICATE') + ''.join(thin(220, 240 + i * 28, 580, 240 + i * 28, '#7a86a0', 3) for i in range(3))
b += circ(520, 410, 44, RED) + circ(520, 410, 30, 'none') + lab(520, 418, '★') if False else circ(520, 410, 44, RED) + f'<circle cx="520" cy="410" r="30" fill="none" stroke="#fff6e0" stroke-width="3"/>'
b += g(path('M0,0 C30,-10 60,0 70,10 C60,30 20,30 0,20 Q-10,10 0,0Z', '#e8943b') + thin(70, 10, 100, 8, '#c9722a', 6) + thin(10, 6, 40, 22, '#c9722a', 3), 220, 410, 1.3)
b += lab(230, 452, 'turmeric root')
put(U, 'term.11', b)
b = rect(0, 330, 800, 270, '#c9b17a', 0) + rect(0, 0, 800, 330, '#bfe3f5', 0)
for x in (150, 330, 520, 680):
    b += thin(x, 420, x, 500, '#3b7a2c', 5) + el(x - 14, 440, 14, 8, GREEN, -30) + el(x + 14, 450, 14, 8, GREEN, 30)
for x, y in ((90, 400), (240, 470), (430, 420), (600, 480), (740, 430), (50, 530), (400, 540)):
    b += wl([(x - 18, y - 18), (x, y), (x + 18, y - 18)], '#8b6b3a', 4) if False else thin(x, y, x + 6, y - 40, '#9a8438', 5) + thin(x, y, x - 14, y - 32, '#9a8438', 5) + thin(x - 16, y - 20, x + 18, y - 26, RED, 4)
b += lab(400, 80, 'a few weeds survive the spray')
put(U, 'term.18', b)
b = el(400, 300, 220, 170, '#f4a6b8') + circ(400, 300, 40, '#b5527a') + rect(280, 220, 240, 36, '#fff', 4) + ''.join(circ(300 + i * 40, 238, 10, (BLUE, ORG, GREEN, YEL)[i % 4]) for i in range(6)) + lab(400, 350, 'a short strip of code') + lab(400, 420, 'resist') + path('M360,425 L440,425', 'none', 4, RED)
b = el(400, 300, 220, 170, '#f4a6b8') + circ(400, 340, 36, '#b5527a') + rect(280, 190, 240, 40, '#fff', 4) + ''.join(circ(300 + i * 40, 210, 11, (BLUE, ORG, GREEN, YEL)[i % 4]) for i in range(6)) + T(400, 290, 'resist', 't')
put(U, 'term.20', b)
b = rect(160, 220, 300, 180, '#fffdf5', 8) + rect(160, 220, 300, 50, '#4aa3df', 8) + lab(310, 255, 'MEDICINE') + ''.join(thin(190, 300 + i * 28, 430, 300 + i * 28, '#7a86a0', 3) for i in range(3))
b += path('M600,260 Q600,200 640,200 Q680,200 680,260', 'none', 12, '#8f8f98') + rect(570, 255, 140, 110, '#f6c744', 12) + circ(640, 300, 14, INK) + rect(634, 306, 12, 30, INK, 2)
b += circ(640, 470, 34, '#9bd36b') + ''.join(thin(640 + 34 * math.cos(a), 470 + 34 * math.sin(a), 640 + 50 * math.cos(a), 470 + 50 * math.sin(a), '#3b7a2c', 4) for a in [k * math.pi / 4 for k in range(8)])
b += thin(590, 440, 690, 500, RED, 7) if False else ''
b += lab(640, 560, 'lock no longer fits the germ') + path('M600,520 L680,470', 'none', 0)
put(U, 'term.23', b)
b = ''.join(el(300 + k * 0, 0, 0, 0, 'none') for k in range(0)) + el(300, 310, 130, 72, GREEN, -15) + thin(190, 350, 420, 270, '#3b7a2c', 5) + drop(340, 380, 1.2, '#fff') + lab(340, 470, 'white sap')
b += ''.join(circ(560 + i * 34, 300 - (i % 2) * 6, 17, '#9bd36b') for i in range(5)) + circ(730, 296, 19, '#e8743b') + lab(640, 360, 'caterpillar')
put(U, 'term.30', b)
b = g(path('M0,0 C90,-20 220,-10 280,20 C300,40 280,70 230,70 C150,80 60,50 0,30Z', '#c9a46b') + thin(30, 15, 200, 30, '#8b6b3a', 3) + thin(250, 35, 280, 30, '#8b6b3a', 3), 80, 230, 1) + lab(220, 370, 'cassava root')
b += circle if False else ''
b += path('M500,330 L500,470 Q500,520 570,520 L650,520 Q720,520 720,470 L720,330Z', '#8f8f98') + el(610, 330, 110, 16, '#5a5a62') + ''.join(circ(560 + i * 50, 360 + (i % 2) * 20, 10, '#e8f5ff') for i in range(3)) + wl([(560, 290), (570, 260), (555, 230)], '#bfbfc6', 6) + wl([(650, 290), (660, 260), (645, 230)], '#bfbfc6', 6)
b += poly([(180, 110), (230, 200), (130, 200)], YEL) + T(180, 185, '!', 't') + lab(610, 580, 'boiled, water thrown away')
put(U, 'term.31', b)
def hairb(y, w=18): return rect(60, y, 680, w, '#4a3a2a', 9)
# term.37 sunbeam: smoke speck large beside hair
b = f'<polygon points="0,40 800,230 800,370 0,200" fill="#ffe28a" opacity=".5"/>' + hairb(450, 24) + circ(580, 300, 14, '#555') + dot(480, 270, 3, '#555') + dot(380, 230, 3, '#555') + dot(300, 300, 3, '#555')
b += lab(580, 360, 'a speck of smoke') + lab(400, 520, 'a hair, much thicker') + thin(580, 314, 580, 345, INK, 2)
b = f'<polygon points="0,40 800,200 800,330 0,160" fill="#ffe28a" opacity=".55"/>' + circ(590, 250, 12, '#555') + dot(480, 220, 3, '#555') + dot(330, 190, 3, '#555') + dot(250, 250, 3, '#555') + hairb(430, 24) + lab(590, 300, 'a speck of smoke, drawn large') + lab(400, 500, 'a hair, much thicker') + lab(400, 100, 'sunbeam')
put(U, 'term.37', b)
b = hairb(250, 60) + circ(430, 460, 10, '#555') + lab(400, 200, 'a hair: about 70 µm wide') + lab(430, 520, 'dust: 2.5 µm') + thin(750, 250, 750, 310, INK, 3) if False else rect(100, 190, 600, 112, '#4a3a2a', 56) + circ(400, 480, 2, '#555') + lab(400, 160, 'a hair: about 70 micrometres across') + lab(400, 560, 'fine dust: 2.5 micrometres, nearly 30 times thinner')
put(U, 'term.38', b)
# term.39 hair beside ruler, 1 px = 1 micrometre
b = rect(100, 120, 600, 70, '#4a3a2a', 35) + lab(400, 100, 'a hair: about 70 micrometres across') + rect(100, 300, 600, 90, '#ffe08a', 4)
for k in range(0, 61): b += thin(100 + k * 10, 300, 100 + k * 10, 300 + (50 if k % 10 == 0 else 30 if k % 5 == 0 else 18), INK, 2)
b += thin(100, 190, 100, 300, '#999', 2) + thin(170, 190, 170, 300, '#999', 2)
b += lab(135, 285, '70') if False else ''
b += f'<rect x="400" y="395" width="1" height="30" fill="{RED}" stroke="{RED}" stroke-width="3"/>' + arrow(470, 450, 404, 420) + lab(540, 470, 'this tiny tick: 1 micrometre')
b += lab(400, 540, 'each ruler gap: 10 micrometres') + lab(135, 220, 'hair width') if False else lab(400, 540, 'each ruler gap: 10 micrometres')
put(U, 'term.39', b)

# ================= flat-lays =================
def table(body): return rect(-10, -10, 820, 620, '#e9d9b8', 0) + body
def nbk(x, y, w=260, h=340, rot=-4): return f'<g transform="translate({x} {y}) rotate({rot})">{rect(0, 0, w, h, "#fffdf5", 6)}{rect(0, 0, 26, h, "#4aa3df", 4)}' + ''.join(thin(46, 50 + i * 34, w - 16, 50 + i * 34, '#cfd8e6', 2) for i in range((h - 60) // 34)) + '</g>'
def penc(x, y, a=20): return pencil(x, y, a, 160)
def pot(x, y, leaf_col, tall=1):
    b = path('M-40,0 L40,0 L30,70 L-30,70Z', '#c9722a') + thin(0, 0, 0, -70 * tall, '#3b7a2c', 6)
    for sgn in (-1, 1): b += el(sgn * 30, -50 * tall, 34, 14, leaf_col, sgn * 30)
    return g(b, x, y)
def card(x, y, w, h, rot=0, f='#fffdf5'): return f'<g transform="translate({x} {y}) rotate({rot})">{rect(0, 0, w, h, f, 6)}</g>'
def house(x, y, s=1): return g(poly([(-50, 0), (0, -50), (50, 0)], RED) + rect(-40, 0, 80, 60, '#f6c744', 3) + rect(-10, 22, 20, 38, '#8b5a2b', 2), x, y, s)
b = nbk(90, 110) + penc(420, 200, 25) + card(450, 330, 220, 150, 5) + house(560, 400, 1.2)
put('sci.habitats.adaptations.L5', 'flow.a4', table(b))
b = nbk(60, 110, 240, 340, -5) + penc(320, 130, 80) + pot(470, 300, '#7ab648') + pot(640, 300, '#3b8a2c', 1.2) + lab(470, 440, 'native') + lab(640, 440, 'introduced')
put('sci.habitats.where-life-lives.L5', 'flow.a5', table(b))
b = nbk(60, 110, 260, 340, 4) + card(380, 140, 300, 300, -3) + rect(404, 170, 250, 40, '#4aa3df', 4) if False else nbk(60, 110, 260, 340, 4)
b += f'<g transform="translate(400 150) rotate(-3)">{rect(0, 0, 300, 300, "#fffdf5", 6)}{rect(18, 18, 264, 50, "#4aa3df", 4)}{T(150, 52, "MEDICINE", "s")}' + ''.join(thin(24, 100 + i * 34, 276, 100 + i * 34, '#7a86a0', 3) for i in range(5)) + '</g>' + penc(120, 520, 0)
put('sci.health.diseases-and-medicines.L5', 'flow.a2', table(b))
b = rect(60, 80, 520, 440, '#fff', 4) + penc(630, 160, 90) + penc(650, 400, 100) if False else rect(60, 80, 520, 440, '#fff', 4) + penc(640, 160, 90)
put('sci.health.diseases-and-medicines.L5', 'flow.a3', table(b))
def medbox(x, y, rot=-6): return f'<g transform="translate({x} {y}) rotate({rot})">{rect(0, 0, 260, 150, "#fff", 6)}{rect(0, 0, 260, 44, "#2a8a6a", 6)}{T(130, 31, "MEDICINE", "s")}{circ(60, 100, 22, "#e8f5ff")}' + ''.join(thin(110, 84 + i * 22, 230, 84 + i * 22, '#7a86a0', 3) for i in range(3)) + '</g>'
b = nbk(70, 100, 260, 340, 4) + penc(380, 120, 80) + medbox(380, 260)
put('sci.health.medicines-and-poisons.L5', 'flow.p1', table(b))

# ================= diseases and medicines =================
U = 'sci.health.diseases-and-medicines.L5'
b = path('M60,220 L740,220 L740,400 L60,400Z', '#e8a0a0') if False else tube('M40,310 L760,310', 150, '#e8a0a0')
b += ''.join(arrow(150 + i * 130, 300 - 0, 150 + i * 130, 235) + arrow(150 + i * 130, 320, 150 + i * 130, 385) for i in range(5)) if False else ''
b = tube('M40,310 L760,310', 160, '#e8a0a0') + ''.join(arrow(120 + i * 130, 290, 120 + i * 130, 250) + arrow(120 + i * 130, 330, 120 + i * 130, 370) for i in range(5))
b += ''.join(circ(190 + i * 130, 310, 14, RED) for i in range(5)) + lab(400, 150, 'blood pushing on the artery walls') + lab(400, 500, 'artery')
put(U, 'term.7', b)
b = rect(160, 130, 480, 340, '#fffdf5', 6) + '<text x="200" y="230" style="font:700 90px serif;fill:#1f2440">Rx</text>' + ''.join(thin(210, 290 + i * 50, 590 - (i % 2) * 70, 290 + i * 50, '#7a86a0', 4) for i in range(3))
put(U, 'term.14', b)
def strip_tab(x, y, brand, col, generic, rot=0):
    b = rect(0, 0, 300, 90, '#e0e4ea', 6) + ''.join(circ(36 + i * 46, 45, 18, '#fff') for i in range(6))
    return g(b, x, y)
b = rect(80, 90, 300, 110, col if False else '#d9e2f0', 6) if False else ''
b = rect(60, 80, 320, 190, '#e8593b', 8) + lab(220, 130, 'BRAND A') + ''.join(circ(90 + i * 46, 200, 18, '#fff') for i in range(6)) + rect(420, 80, 320, 190, '#4aa3df', 8) + lab(580, 130, 'BRAND B') + ''.join(circ(450 + i * 46, 200, 18, '#fff') for i in range(6))
b += rect(60, 340, 320, 190, '#e0e4ea', 8) + rect(420, 340, 320, 190, '#e0e4ea', 8) + lab(220, 400, 'same name') + lab(580, 400, 'same name') + T(220, 440, 'in small print', 's') + T(580, 440, 'in small print', 's')
b += lab(400, 320, 'front')
b = b.replace(lab(400, 320, 'front'), lab(400, 320, 'front (top)  and  back (below)'))
put(U, 'term.15', b)
b = rect(60, 240, 200, 260, '#fff', 8) + rect(60, 240, 200, 50, '#4aa3df', 8) + lab(160, 275, 'IODISED') + lab(160, 380, 'SALT') + g(path('M0,0 L90,0 L90,70 L0,70Z', '#fff'), 0, 0) if False else ''
b = rect(50, 220, 190, 260, '#fff', 8) + rect(50, 220, 190, 56, '#4aa3df', 8) + T(145, 258, 'IODISED', 's') + T(145, 360, 'SALT', 't') + circ(145, 420, 20, '#fff6e0')
b += ''.join(thin(300 + i * 36, 250, 300 + i * 36, 450, '#8f8f98', 3) for i in range(6)) + ''.join(thin(300, 250 + i * 36, 480, 250 + i * 36, '#8f8f98', 3) for i in range(6)) + path('M295,245 L485,245 L485,455 L295,455Z', 'none', 5) + lab(390, 510, 'mosquito net')
b += rect(540, 250, 220, 160, '#fff', 8) + rect(540, 250, 220, 40, '#2a8a6a', 8) + lab(650, 278, 'VACCINE CARD') if False else rect(540, 250, 220, 160, '#fff', 8) + rect(540, 250, 220, 40, '#2a8a6a', 8) + T(650, 279, 'VACCINE CARD', 's') + ''.join(thin(560, 320 + i * 24, 740 - (i % 2) * 50, 320 + i * 24, '#7a86a0', 3) for i in range(3)) + thin(700, 370, 720, 395, GREEN, 6) if False else ''
b += rect(540, 250, 220, 160, '#fff', 8) + rect(540, 250, 220, 40, '#2a8a6a', 8) + T(650, 278, 'VACCINE CARD', 's') + ''.join(thin(560, 322 + i * 26, 740 - (i % 2) * 50, 322 + i * 26, '#7a86a0', 3) for i in range(3)) + lab(650, 460, 'vaccine card')
put(U, 'term.23', b)

# ================= feelings and wellbeing =================
U = 'sci.health.feelings-and-wellbeing.L5'
b = ''
for x in (230, 570):
    b += el(x, 360, 70, 110, '#a0526a', 15 if x < 400 else -15) + el(x, 255, 44, 28, '#f6c744', 0) + lab(x, 520, 'kidney')
b += lab(230, 190, 'adrenal gland') + lab(570, 190, 'adrenal gland')
b += g(path('M0,-40 C-60,-90 -100,10 0,70 C100,10 60,-90 0,-40Z', '#e8593b'), 400, 120, .9) + lab(400, 240, 'heart')
b += arrow(260, 245, 335, 150) + arrow(540, 245, 465, 150)
put(U, 'term.4', b)
def chappal(x, y, rot=0, col='#c9722a'): return f'<g transform="translate({x} {y}) rotate({rot})">{el(0, 0, 22, 56, col)}{thin(-14, -20, 0, -4, INK, 5)}{thin(14, -20, 0, -4, INK, 5)}</g>'
def shoeb(x, y, rot=0, col='#2a5ea8'): return f'<g transform="translate({x} {y}) rotate({rot})">{path("M-22,50 L22,50 Q30,0 20,-40 Q0,-60 -20,-40 Q-30,0 -22,50Z", col)}{rect(-22, 40, 44, 12, "#fff", 3)}</g>'
b = rect(380, 80, 300, 440, '#8b5a2b', 6) + rect(400, 100, 260, 420, '#e9d9b8', 4) + circ(630, 330, 10, YEL) + rect(0, 440, 380, 160, '#c9b17a', 0)
b += chappal(60, 500, 80) + chappal(140, 520, 85, '#2a8a6a') + chappal(220, 505, 82, '#c9722a') + shoeb(300, 520, 90) + shoeb(330, 560, 95, '#6b4a3a') if False else ''
for i, (x, y) in enumerate(((60, 510), (110, 540), (170, 505), (230, 540), (290, 510))):
    b += chappal(x, y, 90, ('#c9722a', '#2a8a6a', '#e8593b', '#8b5a2b', '#c9722a')[i]) if i % 2 == 0 else shoeb(x, y, 90, ('#2a5ea8', '#6b4a3a')[i // 2 % 2])
b += chappal(420, 520, 20, '#f28bb4') + chappal(470, 530, 18, '#f28bb4') + T(440, 575, 'new pair, taken off', 's') if False else ''
b += lab(190, 420, 'shoes and chappals outside') + lab(530, 60, 'a doorway')
put(U, 'term.5', b)
def X(x, y): return thin(x - 14, y - 14, x + 14, y + 14, RED, 7) + thin(x - 14, y + 14, x + 14, y - 14, RED, 7)
b = ground(500, '#c9b17a') + rect(180, 100, 440, 400, '#e9d9b8', 4) + rect(230, 130, 340, 370, '#2a2a3a', 4) + rect(180, 500, 440, 28, '#a0a0a8', 3)
b += rect(180, 440, 440, 12, '#a0a0a8', 2) if False else ''
b += rect(180, 455, 140, 45, '#a0a0a8', 3) if False else ''
b = rect(0, 480, 800, 120, '#c9b17a', 0) + rect(200, 90, 380, 400, '#8b5a2b', 6) + rect(220, 110, 340, 390, '#fff6e0', 4) + rect(150, 450, 480, 50, '#a0a0a8', 4)
b += X(160, 440) if False else ''
b += X(690, 470) + lab(690, 530, 'high step') if False else ''
b += X(380, 440) + lab(380, 540, 'a step at the door')
b += rect(620, 190, 30, 50, '#f0f0f0', 4) + X(635, 200) + lab(635, 270, 'switch too high')
b += rect(50, 160, 120, 100, '#6aa84f', 4) + thin(70, 190, 150, 190, '#fff6e0', 3) + thin(70, 215, 130, 215, '#fff6e0', 3) + X(110, 150) + lab(110, 300, 'notice board')
b = b.replace(lab(380, 540, 'a step at the door'), lab(400, 560, 'a step at the door') )
put(U, 'term.10', b)
b = rect(0, 0, 800, 600, '#d8d0c0', 0)
for i in range(4):
    y = 470 - i * 120
    b += poly([(80 + i * 0, y + 70), (720, y + 70), (720, y + 120), (80, y + 120)], '#a0a0a8') if False else rect(100 + i * 100, y + 30, 460 - i * 100, 24, '#a0a0a8', 3)
for i in range(5): b += rect(80 + i * 100, 470 - i * 95, 100, 95 if i < 4 else 20, '#bdb8ac', 2) if False else ''
# staircase: steps
steps = ''.join(rect(60 + i * 110, 480 - i * 80, 110, 80 + i * 80 + 10, '#bdb8ac', 2) for i in range(6))
b = steps
# belongings on landings
b += shoeb(110, 450, 0, '#2a5ea8') + shoeb(150, 450, 0, '#2a5ea8')
b += pot(250, 370 + 10, '#7ab648', .8) if False else ''
b += g(el(0, 0, 32, 12, '#6b4a3a') + path('M-36,-34 L36,-34 L26,0 L-26,0Z', '#c9722a'), 480, 335) if False else ''
b += g(path('M-34,-40 L34,-40 L24,0 L-24,0Z', '#c9722a') + thin(0, -40, 0, -80, '#3b7a2c', 6) + el(-18, -80, 20, 9, GREEN, -30) + el(18, -86, 20, 9, GREEN, 30), 260, 395)
b += g(circ(-34, 0, 30, 'none') + circ(34, 0, 30, 'none') + thin(-34, 0, 0, -50, INK, 5) + thin(34, 0, 0, -50, INK, 5) + thin(0, -50, 12, -65, INK, 5), 450, 315, 1)
b += shoeb(620, 230, 0, '#e8593b') + shoeb(660, 230, 0, '#e8593b') + g(path('M-30,-36 L30,-36 L22,0 L-22,0Z', '#e8943b') + thin(0, -36, 0, -70, '#3b7a2c', 6) + el(-16, -72, 18, 8, GREEN, -30) + el(16, -78, 18, 8, GREEN, 30), 120, 450) if False else ''
b += shoeb(520, 250, 0, '#e8593b') + shoeb(558, 250, 0, '#e8593b') + g(path('M-30,-36 L30,-36 L22,0 L-22,0Z', '#e8943b') + thin(0, -36, 0, -70, '#3b7a2c', 6) + el(-16, -72, 18, 8, GREEN, -30) + el(16, -78, 18, 8, GREEN, 30), 660, 170)
b += lab(400, 60, 'many homes share one staircase')
put(U, 'term.17', b)
b = rect(180, 80, 440, 420, '#fffdf5', 6)
b += lab(400, 130, 'Our Rules') + ''.join(circ(235, 190 + i * 50, 8, INK) + thin(260, 190 + i * 50, 520 - (i % 2) * 50, 190 + i * 50, '#7a86a0', 4) for i in range(5))
sigs = ['M230,460 q15,-30 30,0 q15,30 30,0', 'M310,460 q10,-25 30,5 q20,-20 30,5', 'M400,455 q20,-20 30,10 q15,-25 40,0', 'M490,462 q10,-30 25,0 q20,25 30,-10']
b += ''.join(f'<path d="{d}" fill="none" stroke="#2a5ea8" stroke-width="4" stroke-linecap="round"/>' for d in sigs) + thin(220, 475, 590, 475, INK, 3)
b += circ(400, 70, 14, RED) + thin(400, 70, 400, 85, INK, 4)
put(U, 'term.18', b)

# ================= habitats =================
U = 'sci.habitats.lands-and-lives.L5'
def palm(x, y, s=1):
    b = path('M0,0 C8,-60 -6,-120 4,-170', 'none', 10, '#8b5a2b')
    for a in (-160, -120, -75, -30, 15, 200):
        ex, ey = 4 + 90 * math.cos(math.radians(a)), -170 + 70 * math.sin(math.radians(a)) + 20
        b += path(f'M4,-170 Q{(4+ex)/2:.0f},{-190+30*math.sin(math.radians(a)):.0f} {ex:.0f},{ey:.0f}', 'none', 8, '#3b8a2c')
    return g(b + circ(10, -165, 9, '#6b4a3a') + circ(-4, -160, 9, '#6b4a3a'), x, y, s)
def cloudb(x, y, s=1, col='#9aa0b0'): return g(f'<ellipse class="o" cx="0" cy="0" rx="60" ry="26" fill="{col}"/><circle class="o" cx="-26" cy="-16" r="24" fill="{col}"/><circle class="o" cx="16" cy="-24" r="28" fill="{col}"/><ellipse cx="0" cy="6" rx="56" ry="18" fill="{col}"/>', x, y, s)
# term.2 monsoon to west coast
b = rect(0, 0, 800, 600, '#4aa3df', 0) + path('M470,0 L800,0 L800,600 L470,600 C430,480 450,330 430,180 C420,100 450,40 470,0Z', '#d9c28a') if False else rect(0, 0, 800, 600, '#4aa3df', 0)
b += path('M500,0 L800,0 L800,600 L520,600 C470,520 490,400 480,300 C470,200 520,100 500,0Z', '#9fcf7a')
b += poly([(560, 120), (600, 70), (640, 120)], '#6b8a4a') if False else ''
for y in (140, 260, 380, 500): b += g(poly([(-50, 40), (0, -40), (50, 40)], '#6b8a4a'), 560, y, .9)
for y in (150, 280, 400): b += arrow(60, y + 10, 330, y + 10)
for x, y in ((140, 110), (260, 240), (180, 360)): b += cloudb(x, y, 1)
b += lab(150, 560, 'Arabian Sea') + lab(660, 60, 'Western Ghats') + lab(400, 40, 'rain-bearing wind')
put(U, 'term.2', b)
# term.4 slope with height scale
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 500, 220, 100, '#4aa3df', 0) + poly([(150, 500), (750, 120), (800, 120), (800, 500)], '#7ab648') if False else rect(0, 0, 800, 600, '#bfe3f5', 0)
b += rect(0, 500, 800, 100, '#4aa3df', 0) + poly([(180, 500), (620, 160), (800, 140), (800, 500)], '#7ab648') + lab(70, 560, 'sea')
b += g(rect(-12, -12, 24, 24, '#f4a6b8', 2) + poly([(-16, -12), (0, -30), (16, -12)], RED), 650, 160) if False else ''
b += rect(630, 120, 36, 28, '#f4a6b8', 2) + poly([(626, 120), (648, 98), (670, 120)], RED) + rect(676, 130, 30, 22, '#f6c744', 2) + lab(670, 90, 'small town')
b += thin(60, 500, 60, 130, INK, 4)
for h, y in ((0, 500), (1000, 411), (2000, 322), (3000, 233), (3500, 190)):
    b += thin(46, y, 74, y, INK, 3) + T(86, y + 8, f'{h:,} m', 's', 'start')
b += dashed([(60, 190), (630, 190)], RED, 3) if False else ''
put(U, 'term.4', b)
# term.8 mangrove at low tide
b = rect(0, 380, 800, 220, '#7a6a58', 0) + rect(0, 0, 800, 380, '#bfe3f5', 0) + wl([(0, 380), (400, 370), (800, 380)], '#5a4a3a', 4)
for x in range(60, 760, 30):
    if abs(x - 400) > 40 and abs(x - 400) < 300: b += thin(x, 410, x, 380 - (x % 5) * 3 - 20, '#6b4a3a', 6)
for x in range(60, 760, 38): b += thin(x, 440, x + 8, 410, '#6b5a48', 3) if False else ''
b += path('M400,100 L400,310', 'none', 22, '#6b4a3a')
for ex in (-170, -110, -60, 60, 110, 170): b += path(f'M400,300 Q{400+ex*.7:.0f},{310} {400+ex:.0f},{400}', 'none', 8, '#6b4a3a')
b += el(400, 90, 170, 90, '#3b8a2c') + el(300, 120, 90, 50, '#4aa33a') + el(500, 120, 90, 50, '#4aa33a')
for x in (150, 220, 560, 640, 100, 700): b += thin(x, 440, x, 395, '#6b5a48', 6) if False else ''
for x in (180, 250, 330, 470, 550, 620, 120, 680): b += thin(x, 470 + (x % 3) * 10, x + 4, 400, '#5a4a3a', 7)
b += lab(130, 40, 'low tide') + lab(400, 560, 'arching roots and pencil roots') + thin(590, 240, 520, 300, INK, 2) if False else lab(130, 40, 'low tide') + lab(400, 565, 'arching roots, and pencil roots standing up in the mud')
put(U, 'term.8', b)
# term.14 river bank bare vs roots
b = rect(0, 330, 800, 270, '#b8864a', 0) + rect(0, 0, 800, 330, '#bfe3f5', 0)
b += poly([(0, 300), (360, 300), (360, 340), (330, 370), (360, 400), (320, 440), (380, 480), (0, 480)], '#b8864a') if False else ''
b += '<polygon class="o" points="0,200 340,200 350,260 310,300 345,340 300,380 360,420 360,600 0,600" fill="#a9794a"/><polygon class="o" points="800,200 440,200 440,600 800,600" fill="#7ab648"/>'
b += rect(360, 330, 80, 270, '#4a8ad0', 0) if False else ''
b += f'<polygon points="350,260 440,200 440,600 360,600 360,420 300,380 345,340 310,300" fill="#9b7050" opacity="0"/>'
b += rect(360, 260, 80, 340, '#9b6b3a', 0) if False else rect(355, 400, 90, 200, '#8a5a2a', 0) if False else ''
b += rect(0, 440, 800, 160, '#a9794a', 0) if False else ''
b += '<polygon class="o" points="360,420 440,420 440,600 360,600" fill="#8a5a2a" opacity="0"/>'
for k in range(9): b += wl([(440 + k * 30, 200), (430 + k * 30, 260 + (k % 3) * 20), (445 + k * 30, 330 + (k % 4) * 15)], '#6b4a3a', 5) if False else ''
for x in (470, 520, 580, 650, 720): b += path(f'M{x},215 Q{x-20},300 {x-10},370 Q{x+10},430 {x-20},500', 'none', 6, '#6b4a3a')
b += wl([(445, 330), (500, 360), (560, 330), (620, 360), (690, 330), (760, 360)], '#6b4a3a', 5)
b += lab(170, 150, 'bare bank: crumbling') + lab(620, 150, 'roots hold the bank') + ''.join(thin(300 + i * 12, 450 + (i % 2) * 20, 290 + i * 14, 500, '#c9a46b', 6) for i in range(0))
b += rect(360, 300, 80, 300, '#4a8ad0', 0) + wl([(370, 330), (430, 360), (380, 400), (430, 440)], '#8fc9ee', 4)
b += '<polygon class="o" points="440,200 440,600" fill="none"/>'
put(U, 'term.14', b)
# term.15 root bridge
b = rect(0, 0, 800, 600, '#cfe8c0', 0) + rect(0, 440, 800, 160, '#4aa3df', 0) + poly([(0, 300), (160, 300), (160, 600), (0, 600)], '#7a6a58') + poly([(800, 300), (640, 300), (640, 600), (800, 600)], '#7a6a58')
for i in range(5): b += rect(8 + i * 24, 290 - i * 20, 70, 20, '#a0a0a8', 2) if False else ''
for i in range(5): b += rect(160 - i * 24 - 10, 300 + 0, 0, 0, 'none', 0) if False else ''
b += ''.join(path(f'M150,{300+k*6} Q400,{440+k*14} 650,{300+k*6}', 'none', 14 - k * 3, '#6b4a3a') for k in range(3))
b += ''.join(path(f'M150,{285+k*6} Q400,{405+k*14} 650,{285+k*6}', 'none', 8, '#8b6a3a') for k in range(2))
b += ''.join(thin(200 + i * 60, 330 + 60 * math.sin(math.pi * (i * 60) / 450) * 0 + (i - 3.5) ** 2 * -3 + 30, 200 + i * 60, 380, '#6b4a3a', 6) for i in range(0))
for i in range(4): b += rect(8, 300 + i * 0, 0, 0, '#a0a0a8', 0) if False else ''
for k in range(4): b += rect(10 + k * 36, 296 + k * 0 - 0, 40, 18, '#bdb8ac', 2) if False else ''
for k in range(4): b += rect(10 + k * 38, 300 - 0 + (3 - k) * 14 - 40 + 0, 42, 16, '#bdb8ac', 2) if False else ''
# stone steps up on the left
for k in range(4): b += rect(10 + k * 36, 380 - k * 20, 40 + (4 - k) * 0, 20 + k * 20, '#bdb8ac', 2) if False else rect(0 + k * 36, 380 - (3 - k) * 0 - 20 * k - 0, 40, 220, '#bdb8ac', 2) if False else ''
for k in range(4): b += rect(k * 36, 360 - k * 0, 40, 20 + 0, 'none', 0) if False else ''
for k in range(4): b += rect(160 - 40 * k - 40, 340 - 20 * (3 - k), 80, 20, '#bdb8ac', 2) if False else ''
b += ''.join(rect(10 + k * 34, 300 - 20 * (3 - k) - 0 + 20 * 0 - 0, 40, 20, '#bdb8ac', 2) for k in range(0))
b += ''.join(f'<rect class="o" x="{10 + k * 30}" y="{240 + k * 20}" width="{160 - k * 30}" height="20" fill="#bdb8ac"/>' for k in range(4))
for x, y in ((120, 160), (700, 140)): b += palm(x, y + 240, .8) if False else ''
b += ''.join(path(f'M{x},{y} Q{x+10},{y-100} {x-20},{y-220}', 'none', 18, '#6b4a3a') for x, y in ((730, 300), (60, 240)) if False)
b += path('M730,300 Q760,200 700,80', 'none', 22, '#6b4a3a') + el(700, 70, 120, 60, '#3b8a2c') + el(80, 70, 120, 60, '#3b8a2c') + path('M60,240 Q40,160 80,80', 'none', 22, '#6b4a3a')
b += lab(400, 560, 'a bridge of living roots') + lab(400, 40, 'two levels of woven roots')
put(U, 'term.15', b)
# term.16 grassland with shola forest in valleys
b = rect(0, 0, 800, 600, '#bfe3f5', 0)
b += path('M0,320 Q150,180 300,300 Q450,160 600,290 Q720,200 800,260 L800,600 L0,600Z', '#a8d070') + path('M0,430 Q150,320 300,420 Q450,300 600,410 Q720,330 800,380 L800,600 L0,600Z', '#8cc058')
for x, y in ((290, 330), (470, 300), (150, 410), (620, 420), (390, 450), (740, 340)):
    b += g(''.join(circ(dx, dy, r, '#2a6a2a') for dx, dy, r in ((0, 0, 40), (-30, 14, 28), (32, 12, 30), (0, 22, 30))), x, y, .8)
b += sunb(90, 80, 32) + lab(400, 580, 'grass on the hills, dark forest in the folds')
put(U, 'term.16', b)
# term.18 signboard
b = rect(0, 0, 800, 600, '#2a6a2a', 0)
for x in range(0, 800, 70): b += path(f'M{x},400 L{x+35},120 L{x+70},400Z', '#1f5a22') if False else ''
for x, y, r in ((60, 130, 90), (220, 90, 100), (400, 130, 90), (580, 90, 100), (730, 140, 90), (140, 260, 80), (660, 270, 80)): b += circ(x, y, r, '#3b8a2c')
b += rect(0, 470, 800, 130, '#7a5a3a', 0) + rect(180, 300, 14, 220, '#6b4a3a', 2) + rect(606, 300, 14, 220, '#6b4a3a', 2) + rect(120, 190, 560, 170, '#2a8a4a', 14) + f'<rect x="136" y="204" width="528" height="142" rx="8" fill="none" stroke="#fff6e0" stroke-width="4"/>'
b += T(400, 268, 'Silent Valley', 't') .replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"') + T(400, 316, 'National Park', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
put(U, 'term.18', b)
# term.22 rice heaps on banana leaf
b = path('M60,300 Q400,60 740,300 Q400,540 60,300Z', '#5fae4a') + thin(60, 300, 740, 300, '#3b8a2c', 5) + ''.join(thin(140 + i * 80, 300, 200 + i * 80, 120 + (i % 2) * 15 - 0 if i < 4 else 300, '#3b8a2c', 2) for i in range(0))
cols = ((200, 240, '#fff6e0', 'Pokkali'), (330, 380, '#d8b27a', 'Njavara'), (470, 220, '#f0e0c0', 'Basmati'), (600, 370, '#a0522d', 'Red rice'))
for x, y, c, n in cols:
    b += path(f'M{x-85},{y+10} Q{x},{y-110} {x+85},{y+10}Z', c) + ''.join(el(x - 50 + k * 16, y - 8 - (k % 2) * 8, 11, 5, '#fff6e0' if c != '#fff6e0' else '#e8dcc0', 25 * (k % 3 - 1)) for k in range(7))
    b += T(x, y + 50, n, 's')
put(U, 'term.22', b, '#fff6e0')
# story.0 house in backwaters
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 300, 800, 300, '#4aa3df', 0) + rect(250, 330, 300, 90, '#7a6a48', 6) + rect(0, 430, 800, 170, '#6aa84f', 0) if False else rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 330, 800, 270, '#6fb0d8', 0)
b += rect(240, 340, 330, 60, '#8a6a3a', 14) + wl([(0, 400), (140, 395), (240, 400)], '#4a8ad0', 4) + wl([(570, 400), (700, 395), (800, 400)], '#4a8ad0', 4)
b += rect(330, 250, 130, 90, '#f6e0b0', 3) + poly([(310, 250), (395, 190), (480, 250)], '#a0522d') + rect(380, 285, 30, 55, '#8b5a2b', 2) + rect(425, 270, 22, 22, '#bfe3f5', 2)
b += palm(250, 340, .8) + palm(570, 340, .9) + palm(150, 350, .6)
b += rect(640, 380, 12, 90, '#6b4a3a', 2) + rect(700, 380, 12, 90, '#6b4a3a', 2) + rect(650, 420, 52, 40, '#8a6a3a', 2) + lab(676, 500, 'sluice gate')
b += lab(400, 570, 'a mud bank between two flooded fields')
put(U, 'story.0', b)
# story.6 sluice at dusk + notebook
b = rect(0, 0, 800, 600, '#f6a05a', 0) + rect(0, 0, 800, 220, '#2a2a5a', 0) + rect(0, 150, 800, 80, '#f08a5a', 0) + circ(180, 200, 50, '#ffe28a') + rect(0, 300, 800, 300, '#4a8ad0', 0)
b += rect(0, 220, 800, 80, '#6a8a4a', 0) + rect(50, 250, 14, 150, '#6b4a3a', 2) + rect(230, 250, 14, 150, '#6b4a3a', 2) + rect(64, 330, 166, 60, '#8a6a3a', 3) + thin(70, 350, 225, 350, '#5a4a2a', 3) + thin(70, 372, 225, 372, '#5a4a2a', 3)
b += ''.join(thin(66 + i * 12, 392, 66 + i * 12, 450, '#fffdf5', 2) for i in range(14)) + wl([(10, 480), (90, 470), (180, 482), (260, 470)], '#fff6e0', 4)
b += arrow(20, 520, 60, 480)
nb = rect(330, 280, 420, 280, '#fffdf5', 6) + thin(330 + 140, 280, 330 + 140, 560, INK, 3) + thin(330 + 280, 280, 330 + 280, 560, INK, 3) + thin(330, 340, 750, 340, INK, 3)
nb += T(400, 322, 'New rice', 's') + T(540, 322, 'Pokkali', 's') + T(680, 322, 'Where', 's') + ''.join(thin(345, 380 + i * 50, 465, 380 + i * 50, '#cfd8e6', 3) for i in range(3)) + ''.join(thin(485, 380 + i * 50, 605, 380 + i * 50, '#cfd8e6', 3) for i in range(3)) + ''.join(thin(625, 380 + i * 50, 735, 380 + i * 50, '#cfd8e6', 3) for i in range(3))
b += nb
put(U, 'story.6', b)
# ================= where life lives =================
U = 'sci.habitats.where-life-lives.L5'
# term.4 cracked eggshell Earth with India piece
b = circ(400, 300, 230, '#4aa3df') + circ(400, 300, 230, 'none')
cracks = 'M180,230 L300,260 L340,200 L460,230 L520,160 M300,260 L270,380 L360,420 L400,500 M460,230 L500,330 L430,390 L360,420 M500,330 L620,360 L610,440'
b += f'<path d="{cracks}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M460,230 L500,330 L430,390 L360,420 L270,380 L300,260 L340,200Z" fill="#f6c744" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += path('M345,300 L390,280 L420,330 L385,395 L350,350Z', '#7ab648') + lab(385, 435, 'India') if False else ''
b += path('M355,290 L400,275 L425,320 L395,385 L360,340Z', '#7ab648') + T(395, 450, 'plate with India', 's')
put(U, 'term.4', b)
# term.6 Gondwana jigsaw
b = ''
pieces = [
 ('Africa', '#e8943b', [(250, 120), (390, 110), (420, 180), (400, 300), (330, 380), (270, 300), (220, 200)]),
 ('S. America', '#7ab648', [(140, 130), (240, 130), (215, 215), (265, 310), (230, 410), (170, 330), (120, 200)]),
 ('India', '#e8593b', [(425, 200), (480, 185), (500, 250), (450, 300), (415, 260)]),
 ('Australia', '#b57edc', [(510, 300), (610, 290), (640, 360), (590, 420), (505, 395)]),
 ('Antarctica', '#e8f0f5', [(250, 435), (350, 405), (470, 410), (520, 440), (470, 500), (330, 515), (255, 485)]),
]
for n, c, pts in pieces: b += poly(pts, c)
b += T(325, 245, 'Africa', 's') + T(180, 235, 'S. America', 's') + T(462, 252, 'India', 's') + T(565, 360, 'Australia', 's') + T(380, 470, 'Antarctica', 's')
b += lab(400, 570, 'once one land: Gondwana (shapes simplified)')
put(U, 'term.6', b, '#bfe3f5')
# term.10 island frogs and mainland
b = rect(0, 0, 800, 600, '#4aa3df', 0) + rect(560, 0, 240, 600, '#9fcf7a', 0) + wl([(560, 0), (540, 150), (575, 300), (540, 450), (560, 600)], INK, 4) + el(170, 330, 120, 60, '#d9c28a') + el(170, 320, 90, 36, '#9fcf7a')
def frog(x, y, s=1): return g(el(0, 0, 24, 16, '#4aa33a') + circ(-10, -14, 7, '#4aa33a') + circ(10, -14, 7, '#4aa33a') + dot(-10, -15, 2.5) + dot(10, -15, 2.5) + el(-22, 12, 12, 5, '#4aa33a', 30) + el(22, 12, 12, 5, '#4aa33a', -30), x, y, s)
b += ''.join(frog(x, y, 1) for x, y in ((130, 310), (200, 325), (170, 290))) + ''.join(frog(x, y, 1) for x, y in ((620, 120), (690, 200), (640, 300), (730, 340), (620, 450), (700, 500)))
b += lab(170, 420, 'island') + lab(680, 580, 'mainland') + lab(360, 120, 'far across the water') + arrow(280, 140, 520, 140) if False else lab(170, 420, 'island') + lab(680, 580, 'mainland') + lab(360, 140, 'far across the water')
put(U, 'term.10', b)
# term.14 ship at old Indian port unloading sacks
b = rect(0, 0, 800, 600, '#bfe3f5', 0) + rect(0, 380, 800, 220, '#4aa3df', 0) + rect(430, 330, 370, 270, '#c9b17a', 0) + rect(430, 330, 370, 20, '#a9936a', 0)
b += poly([(40, 350), (400, 350), (340, 450), (100, 450)], '#8b5a2b') + rect(210, 100, 10, 250, '#6b4a3a', 2) + poly([(224, 110), (224, 300), (340, 280)], '#fff') + poly([(206, 120), (206, 300), (110, 290)], '#fff')
b += rect(440, 230, 240, 100, '#e8d0a0', 4) + ''.join(rect(450 + i * 60, 250, 50, 80, '#a0522d', 2) for i in range(0)) + poly([(430, 230), (560, 180), (690, 230)], '#a0522d')
b += rect(460, 250, 30, 80, '#8b5a2b', 2) + rect(510, 260, 60, 40, '#fff6e0', 2)
sack = lambda x, y: path(f'M{x-28},{y} Q{x-34},{y-50} {x-12},{y-60} L{x+12},{y-60} Q{x+34},{y-50} {x+28},{y} Z', '#d9b87c')
b += sack(330, 350) + sack(280, 350) + sack(690, 400) + sack(740, 400) + sack(715, 345)
b += ''.join(el(640 + i * 12, 420 - i * 6, 14, 5, RED, 20 + i * 15) for i in range(5)) + path('M640,360 L690,400', 'none', 3, '#8b5a2b') if False else ''
b += sack(570, 400) + ''.join(el(600 + i * 14, 410 + (i % 2) * 8, 16, 5, RED, 15 + i * 25) for i in range(5))
b += arrow(360, 330, 440, 380) + lab(400, 50, 'an old port: sacks coming ashore') + lab(640, 470, 'red chillies')
put(U, 'term.14', b)
# term.16 tiny black weevil on floating fern (magnified) and story.5
def salvinia(): 
    b = ''
    for i, (x, y, r) in enumerate(((330, 320, 150), (520, 360, 130))): b += el(x, y, r, r * .75, '#6aa84f', (i * 20 - 10))
    for i in range(70):
        a = i * 2.4; rr = 30 + (i * 7) % 130; x = 330 + rr * math.cos(a); y = 320 + rr * .75 * math.sin(a)
        b += thin(round(x), round(y), round(x), round(y - 7), '#d4eec0', 2)
    return b
def weevil(x, y, s=1):
    b = el(0, 0, 42, 26, '#2a2a30') + el(-46, -4, 18, 14, '#2a2a30') + thin(-62, -8, -105, -18, '#2a2a30', 7) + dot(-52, -10, 3, '#fff') + ''.join(thin(sx * 14, 20, sx * 24 + sx * 10, 44, '#2a2a30', 4) for sx in (-1, 0, 1)) + thin(-30, -14, -52, -34, '#2a2a30', 3) if False else el(0, 0, 44, 28, '#2a2a30') + circ(-52, -4, 18, '#2a2a30') + path('M-68,-6 Q-110,-14 -128,-2', 'none', 7, '#2a2a30') + dot(-58, -10, 3, '#fff') + ''.join(thin(k * 16 - 8, 20, k * 22 - 16, 44, '#2a2a30', 5) for k in range(3)) + el(8, -6, 24, 14, '#3a3a44')
    return g(b, x, y, s)
b = salvinia() + weevil(420, 300, 1.3) + lab(400, 560, 'a tiny black weevil on a floating fern leaf')
b = b.replace(lab(400, 560, 'a tiny black weevil on a floating fern leaf'), lab(400, 560, 'a tiny black weevil on floating fern'))
put(U, 'term.16', b, '#cfe8f5')
b = salvinia() + weevil(440, 290, 1.1) + ''.join(el(250, 200, 12, 18, '#a0522d', 20) for _ in range(1)) + lab(250, 150, 'brown bud') + thin(250, 160, 252, 188, INK, 2) + lab(440, 400, 'weevil') + lab(400, 565, 'a small floating fern, close up')
put(U, 'story.5', b, '#cfe8f5')
# ================= adaptations =================
b = rect(0, 0, 800, 600, '#e8f0f8', 0) + ''.join(el(100 + i * 120, 520 + (i % 2) * 20, 90, 24, '#fff') for i in range(7))
b += path('M200,500 C150,380 180,230 300,170 C420,110 560,130 620,260 C660,370 640,470 560,520 Z', '#d9d9d9') if False else ''
for k in range(80):
    a = k * 2.399; r = (k * 5) % 190; x = 400 + r * math.cos(a) * .95; y = 330 + r * math.sin(a) * 1.1
    b += thin(round(x), round(y), round(x + 4 * math.cos(a)), round(y + 8), '#a89c88', 2) if False else ''
b += el(400, 400, 190, 130, '#d9d4c8') + ''.join(f'<circle cx="{400+r*math.cos(k)*1.5:.0f}" cy="{400+r*math.sin(k)*.95:.0f}" r="{3+k%3}" fill="#6b5a4a" opacity=".55"/>' for k, r in ((k * 2.4, (k * 7) % 110) for k in range(40)))
for x, y, r in ((210, 290, -30), (320, 210, -10), (460, 205, 10), (580, 280, 30)): b += el(x, y, 62, 78, '#e0dbcf', r) + ''.join(thin(x + dx, y + dy, x + dx * 1.3, y + dy * 1.3, '#a89c88', 3) for dx, dy in ((-30, -50), (0, -66), (30, -50)))
b += el(400, 410, 90, 70, '#cfc8b8') if False else ''
b += lab(400, 40, 'a snow leopard paw on snow')
put('sci.habitats.adaptations.L5', 'term.2', b)

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')

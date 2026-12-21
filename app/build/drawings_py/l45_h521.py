"""Code-drawn diagrams for Science units: zero-sum L4, fractals and spirals L4, symmetry in nature L4, landforms L4,
maps and directions L4, rocks L4, soil and crops L4.
python3 app/build/drawings_py/l45_h521.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys, cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import el, circ, dot, line, poly, text, g, INK, CSS

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
MK = {'a': INK, 'ao': ORG, 'ab': '#2f86c8', 'ar': RED, 'ac': CREAM, 'ag': '#4f9a2e', 'ay': '#e8a400'}
def wrap(body):
    mk = ''.join(f'<marker id="{k}" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="{c}"/></marker>' for k, c in MK.items())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600"><defs>{mk}</defs><style>{CSS}</style>'
            f'<rect width="800" height="600" fill="{CREAM}"/>{body}</svg>')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round" stroke-linejoin="round"/>'
def T(x, y, s, c='s', a='middle', sz=None):
    t = text(x, y, s, c, a)
    return t.replace('<text ', f'<text style="font-size:{sz}px" ', 1) if sz else t
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def arr(x1, y1, x2, y2, col=None, w=5):
    m = {None: 'a', ORG: 'ao', RED: 'ar', BLUE: 'ab', CREAM: 'ac', GREEN: 'ag'}.get(col, 'a')
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col or INK}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#{m})"/>'
def carr(d, col=None, w=5):
    m = {None: 'a', ORG: 'ao', RED: 'ar', BLUE: 'ab', CREAM: 'ac', GREEN: 'ag'}.get(col, 'a')
    return f'<path d="{d}" fill="none" stroke="{col or INK}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#{m})"/>'
def barrow(x1, y1, x2, y2, col, w=20):
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux; hl = min(2 * w, L * .6); hw = 1.4 * w
    sx, sy = x2 - ux * hl, y2 - uy * hl; h = w / 2
    pts = [(x1 + nx * h, y1 + ny * h), (sx + nx * h, sy + ny * h), (sx + nx * hw, sy + ny * hw), (x2, y2), (sx - nx * hw, sy - ny * hw), (sx - nx * h, sy - ny * h), (x1 - nx * h, y1 - ny * h)]
    return poly([(round(a), round(b)) for a, b in pts], col)
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def magn(cx, cy, r, f='#fffdf5', handle=True):
    h = thin(cx + r * .7, cy + r * .7, cx + r * 1.2, cy + r * 1.2, INK, 12) if handle else ''
    return h + circ(cx, cy, r, f)
def capsule(cx, cy, l, w, rot, f, wavy=False): return f'<rect class="o" x="{cx - l / 2}" y="{cy - w / 2}" width="{l}" height="{w}" rx="{w / 2}" fill="{f}" transform="rotate({rot} {cx} {cy})" style="stroke-width:3"/>'
def palm(x, y, s=1, lean=1):
    b = f'<path d="M{x},{y} Q{x + 10 * lean * s},{y - 60 * s} {x + 24 * lean * s},{y - 110 * s}" fill="none" stroke="{INK}" stroke-width="{9 * s + 6}" stroke-linecap="round"/><path d="M{x},{y} Q{x + 10 * lean * s},{y - 60 * s} {x + 24 * lean * s},{y - 110 * s}" fill="none" stroke="#a9794a" stroke-width="{9 * s}" stroke-linecap="round"/>'
    tx, ty = x + 24 * lean * s, y - 110 * s
    for a in (-160, -120, -75, -25, 20, 60):
        b += el(tx + math.cos(math.radians(a)) * 30 * s, ty + math.sin(math.radians(a)) * 14 * s, 36 * s, 8 * s, '#4f9a2e', a * .5)
    return b + circ(tx, ty + 6 * s, 7 * s, '#7a5230')
def cloud(x, y, s=1, f='#fff'): return sc(circ(-30, 0, 28, f) + circ(10, -12, 36, f) + circ(48, 4, 26, f) + rect(-52, 2, 120, 28, f, 14).replace('class="o"', 'class="o" style="stroke:none"'), x, y, s)
def tree(x, y, s=1, f='#4f9a2e'): return sc(rect(-9, -70, 18, 72, '#8b5a2b', 4) + circ(0, -90, 44, f) + circ(-30, -66, 28, f) + circ(30, -66, 28, f), x, y, s)
def soilband(y0, y1, f='#8b5a3a', x0=0, x1=800): return f'<rect class="o" x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{f}"/>'
def jag(seed, n, x0, x1, ybase, amp, rough=.55):
    r = random.Random(seed); pts = [0, 0]; n2 = n
    h = [r.uniform(-1, 1), r.uniform(-1, 1)]
    a = amp
    while len(h) < 2 ** 8 + 1:
        nh = []
        for i in range(len(h) - 1):
            nh += [h[i], (h[i] + h[i + 1]) / 2 + r.uniform(-1, 1) * a]
        nh.append(h[-1]); h = nh; a *= rough
    m = len(h) - 1
    lo, hi = min(h), max(h)
    return [(x0 + (x1 - x0) * i / m, ybase - (h[i] - lo) / (hi - lo) * 110) for i in range(0, m + 1, max(1, m // n))]
def legend(x, y, col, s): return rect(x - 13, y - 13, 26, 26, col, 6) + T(x + 24, y + 8, s, 's', 'start')

# ---------------- sci.order-chaos.zero-sum.L4 ----------------
U = 'sci.order-chaos.zero-sum.L4'
def chana(x, y): return circ(x, y, 21, '#d9a85a') + f'<path d="M{x - 8},{y - 4} Q{x},{y - 11} {x + 8},{y - 4}" fill="none" stroke="#a87a35" stroke-width="3" stroke-linecap="round"/>'
def pile(cx, cy, rows): return ''.join(chana(cx + (i - (n - 1) / 2) * 44, cy + (j - (len(rows) - 1) / 2) * 38) for j, n in enumerate(rows) for i in range(n))
put(U, 'term.3', f'<ellipse class="o" cx="400" cy="200" rx="360" ry="120" fill="#cfe3f0"/><ellipse cx="400" cy="200" rx="300" ry="90" fill="none" stroke="#fff" stroke-width="5"/>'
    + pile(215, 205, [3, 4]) + pile(570, 200, [4, 5, 4]) + T(395, 222, '+', 't', sz=60)
    + f'<path d="M110,330 Q110,355 140,355 L370,355 Q400,355 400,380 Q400,355 430,355 L660,355 Q690,355 690,330" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    + T(400, 470, '= 20', 't', sz=70) + T(400, 540, 'total', 't'))
cx, cy, R = 400, 300, 170
def ptc(d): a = math.radians(d); return (cx + R * math.cos(a), cy + R * math.sin(a))
A, B = ptc(-110), ptc(120)
big = f'M{A[0]:.0f},{A[1]:.0f} A{R},{R} 0 1 1 {B[0]:.0f},{B[1]:.0f} Q{cx - 20},{cy} {A[0]:.0f},{A[1]:.0f}Z'
small = f'M{A[0]:.0f},{A[1]:.0f} A{R},{R} 0 0 0 {B[0]:.0f},{B[1]:.0f} Q{cx - 20},{cy} {A[0]:.0f},{A[1]:.0f}Z'
put(U, 'term.4', circ(cx, cy, 225, '#cfe3f0') + circ(cx, cy, 185, 'none').replace('fill="none"', 'fill="none" stroke="#fff" stroke-width="5"')
    + f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
    + sc(path(small, '#e0a23c'), -26, 0) + path(big, '#eebb55')
    + ''.join(circ(cx + dx, cy + dy, 6, '#c98c2a').replace('class="o"', 'style="stroke:none"') for dx, dy in ((70, -60), (110, 30), (60, 90), (20, -30), (130, -40), (30, 40), (90, 0)))
    + T(150, 120, 'smaller piece', 's') + thin(150, 130, 250, 220, INK, 3) + T(520, 305, 'bigger piece', 't')
    + T(400, 585, 'dotted line: the whole stays the same size', 's'))
# term.8 crossroads
def car(x, y, rot, f):
    return g(rect(-36, -17, 72, 34, f, 10) + rect(-8, -12, 24, 24, '#bfe3f5', 4) + circ(0, 0, 0, 'none') + circ(-20, 0, 9, '#fff') + thin(-20, 0, -20, -5, INK, 2) + thin(-20, 0, -16, 3, INK, 2), x, y, 1, rot)
rd = '#6b6f7a'
put(U, 'term.8', f'<rect width="800" height="600" fill="#a5cf86"/>' + rect(-10, 245, 740, 125, rd, 0) + rect(340, -10, 125, 620, rd, 0) + rect(342, 247, 121, 121, rd, 0).replace('class="o"', 'style="stroke:none"')
    + thin(0, 307, 340, 307, '#fff', 4).replace('stroke-linecap="round"', 'stroke-dasharray="14 12"') + thin(465, 307, 720, 307, '#fff', 4).replace('stroke-linecap="round"', 'stroke-dasharray="14 12"')
    + thin(402, 0, 402, 245, '#fff', 4).replace('stroke-linecap="round"', 'stroke-dasharray="14 12"') + thin(402, 370, 402, 600, '#fff', 4).replace('stroke-linecap="round"', 'stroke-dasharray="14 12"')
    + car(300, 337, 0, '#e8593b') + car(210, 337, 0, '#4aa3df') + car(412, 280, 180, '#f6c744') + car(500, 280, 180, '#7ab648')
    + car(368, 190, 90, '#9b59b6') + car(368, 100, 90, '#f28c28') + car(435, 440, -90, '#4aa3df') + car(435, 530, -90, '#e8593b')
    + barrow(615, 90, 615, 500, RED, 36) + T(600, 560, 'everyone loses', 't'))
# root with fungal threads, a full scene centred at x=400 (term.18, expl.10)
def rootfungus(arrows=True):
    b = rect(-10, 250, 820, 700, '#8b5a3a', 0) + thin(-10, 250, 810, 250, INK, 4)
    b += rect(386, 90, 28, 162, '#8b5a2b', 4) + circ(400, 70, 66, '#4f9a2e') + circ(345, 112, 38, '#4f9a2e') + circ(455, 110, 40, '#4f9a2e')
    tips = ((290, 440), (400, 470), (510, 430), (225, 500), (570, 480))
    for d in ('M400,250 Q390,340 290,440', 'M400,250 Q405,350 400,470', 'M400,250 Q420,340 510,430', 'M290,440 Q260,480 225,500', 'M510,430 Q550,470 570,480'):
        b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#c98a4b" stroke-width="11" stroke-linecap="round"/>'
    rr = random.Random(3)
    for (x, y) in tips + ((340, 345), (460, 340), (400, 400)):
        for k in range(7):
            a = rr.uniform(0, 6.28); l = rr.uniform(26, 44)
            b += f'<path d="M{x},{y} q{l * .5 * math.cos(a) + 8:.0f},{l * .5 * math.sin(a) - 8:.0f} {l * math.cos(a):.0f},{l * math.sin(a):.0f}" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>'
    return b
put(U, 'term.18', f'<rect width="800" height="250" fill="#cfe9f7"/>' + rootfungus() + carr('M440,290 Q500,330 540,410', ORG, 7) + carr('M170,540 Q300,560 365,450', BLUE, 7)
    + T(615, 340, 'sugar', 's', 'start') + T(100, 580, 'water and minerals', 's', 'start') + T(650, 60, 'mutualism', 't'))
# term.19 mushroom with threads
rr = random.Random(9)
th = ''
for k in range(46):
    a = math.radians(rr.uniform(10, 170)); l = rr.uniform(90, 260)
    th += f'<path d="M400,350 Q{400 + l * .5 * math.cos(a) + rr.uniform(-30, 30):.0f},{350 + l * .5 * math.sin(a):.0f} {400 + l * math.cos(a):.0f},{350 + l * math.sin(a):.0f}" fill="none" stroke="#fff" stroke-width="{rr.choice((2.5, 3.5))}" stroke-linecap="round"/>'
put(U, 'term.19', f'<rect width="800" height="300" fill="#cfe9f7"/>' + rect(-10, 300, 820, 320, '#8b5a3a', 0) + th
    + rect(380, 190, 40, 130, '#f4eedd', 8) + f'<path class="o" d="M290,205 Q290,110 400,105 Q510,110 510,205 Z" fill="#c8553d"/>'
    + ''.join(circ(x, y, r, '#fff6e0') for x, y, r in ((350, 160, 14), (420, 140, 16), (465, 180, 11), (390, 190, 9)))
    + thin(-10, 300, 810, 300, INK, 5) + T(660, 285, 'soil level', 's') + T(400, 580, 'fungus', 't'))
# pulse plant with root lumps (term.20, term.21, expl.10, soil)
def lumpy(x, y, lumps=((-60, 60), (50, 90), (-30, 160), (45, 180)), cut=None, leaf=True):
    b = ''
    if leaf:
        b += f'<path d="M{x},{y} L{x},{y - 160}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{x},{y} L{x},{y - 160}" stroke="#4f9a2e" stroke-width="6" stroke-linecap="round"/>'
        for dx, dy, rot in ((-46, -150, -30), (46, -150, 30), (-40, -100, -20), (40, -100, 20)): b += el(x + dx, y + dy, 38, 17, '#5fae4a', rot)
    for d in (f'M{x},{y} Q{x - 10},{y + 90} {x - 20},{y + 200}', f'M{x - 5},{y + 50} Q{x - 40},{y + 60} {x - 90},{y + 85}', f'M{x},{y + 80} Q{x + 40},{y + 85} {x + 85},{y + 110}'):
        b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#c98a4b" stroke-width="6" stroke-linecap="round"/>'
    return b
def lumpdots(x, y, pts, r=14): return ''.join(circ(x + dx, y + dy, r, '#f1e2b8') for dx, dy in pts)
LP = ((-92, 85), (88, 112), (-22, 150), (-18, 195), (-48, 66))
# term.20
BX, BY = 560, 300
caps = ''
rb = random.Random(4)
for k in range(60):
    a = rb.uniform(0, 6.28); r = 95 * math.sqrt(rb.random()); caps += capsule(BX + r * math.cos(a), BY + r * math.sin(a), 26, 12, rb.uniform(0, 180), '#e8788f' if k % 2 else '#c85a74')
put(U, 'term.20', soilband(110, 600) + f'<rect width="800" height="110" fill="#cfe9f7"/>' + thin(0, 110, 800, 110, INK, 4)
    + f'<path d="M-10,250 Q100,280 200,255 Q300,235 370,250" fill="none" stroke="{INK}" stroke-width="28" stroke-linecap="round"/><path d="M-10,250 Q100,280 200,255 Q300,235 370,250" fill="none" stroke="#c98a4b" stroke-width="20" stroke-linecap="round"/>'
    + circ(60, 295, 24, '#f1e2b8') + circ(150, 296, 26, '#f1e2b8') + circ(250, 268, 32, '#f1e2b8') + circ(330, 280, 22, '#f1e2b8')
    + thin(270, 245, 480, 168, INK, 3) + thin(260, 298, 480, 432, INK, 3)
    + circ(BX, BY, 150, '#f1e2b8') + circ(BX, BY, 118, '#fbf3d6') + caps
    + T(150, 385, 'lump', 's') + thin(150, 365, 150, 326, INK, 3) + T(BX, 545, 'rhizobia', 's') + thin(BX, 520, BX + 20, BY + 70, INK, 3))
# term.21
def plant(x, y, s): return g(lumpy(0, 0) + lumpdots(0, 0, LP, 15), x, y, s)
put(U, 'term.21', f'<rect width="800" height="300" fill="#e3f3fb"/>' + soilband(300, 600) + thin(0, 300, 800, 300, INK, 5)
    + plant(560, 300, 1.35) + carr('M70,170 Q150,360 425,425', BLUE, 6) + T(130, 130, 'nitrogen', 't') + T(130, 160, 'from the air', 's')
    + arr(445, 405, 520, 345, GREEN, 5) + arr(650, 445, 590, 350, GREEN, 5) + arr(535, 490, 548, 355, GREEN, 5))
# term.22 lichen
put(U, 'term.22', rect(20, -10, 270, 620, '#7a5230', 0) + ''.join(wl([(40 + k * 45, 0), (50 + k * 45, 200), (36 + k * 45, 420), (48 + k * 45, 600)], '#5a3a1e', 4) for k in range(5))
    + '<path class="o" d="M90,250 Q70,210 120,200 Q150,170 190,200 Q240,190 250,240 Q280,290 230,320 Q210,360 160,340 Q110,360 90,320 Q60,290 90,250Z" fill="#b8c9a0"/>'
    + ''.join(circ(x, y, r, '#cfdcba') for x, y, r in ((130, 250, 14), (190, 240, 12), (170, 295, 16), (115, 300, 10), (225, 285, 10)))
    + T(155, 150, 'lichen', 't') + thin(155, 160, 155, 195, INK, 3)
    + thin(250, 230, 410, 170, INK, 3) + thin(240, 330, 410, 410, INK, 3)
    + circ(550, 290, 170, '#fffdf5')
    + ''.join(f'<path d="M{x},{y} q{dx},{dy} {2 * dx},{0}" fill="none" stroke="#e8e0c8" stroke-width="9" stroke-linecap="round"/><path d="M{x},{y} q{dx},{dy} {2 * dx},{0}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>' for x, y, dx, dy in ((440, 220, 40, -45), (500, 330, 50, 40), (570, 200, 35, 45), (600, 340, 45, -40), (470, 280, 30, 50), (620, 260, 25, -50)))
    + ''.join(circ(x, y, 17, '#5fae4a') + circ(x, y, 6, '#3d8a35') for x, y in ((470, 250), (540, 270), (590, 230), (520, 340), (610, 300), (500, 190), (560, 380), (450, 330)))
    + T(470, 520, 'fungus', 's') + thin(470, 495, 500, 330, INK, 3) + T(640, 545, 'alga', 's') + thin(640, 520, 595, 305, INK, 3))
# term.23 algae drop
al = ''
for x, y in ((330, 260), (450, 200), (500, 330), (390, 390), (300, 340), (540, 250)):
    al += circ(x, y, 18, '#5fd06a') + circ(x - 5, y - 4, 6, '#2e9a3a')
for (x0, y0, ang) in ((360, 300, 20), (440, 440, -30)):
    for k in range(7):
        al += f'<rect class="o" x="{x0 + k * 22 * math.cos(math.radians(ang)) - 11}" y="{y0 + k * 22 * math.sin(math.radians(ang)) - 14}" width="22" height="28" rx="5" fill="#5fd06a" style="stroke-width:3"/>'
put(U, 'term.23', '<circle cx="400" cy="300" r="240" fill="#0f1d3a" class="o"/>' + al
    + '<ellipse class="o" cx="700" cy="95" rx="70" ry="35" fill="#7cc4ee"/>' + circ(700, 95, 5, '#e8593b')
    + thin(695, 98, 600, 170, INK, 2).replace('stroke-width="2"', 'stroke-width="2" stroke-dasharray="5 5"') + T(700, 160, 'the pond', 's') + T(400, 585, 'algae', 't'))
# term.24 mitochondria
def mito(x, y, rot=0, s=1):
    b = el(0, 0, 52, 28, '#f28c28') + el(0, 0, 40, 17, '#f9b25e')
    b += '<path d="M-32,-12 q8,18 16,0 q8,-18 16,0 q8,18 16,0 q8,-18 16,0 M-32,12 q8,-18 16,0 q8,18 16,0 q8,-18 16,0 q8,18 16,0" fill="none" stroke="#c9601a" stroke-width="3" transform="scale(.8)"/>'
    return g(b, x, y, s, rot)
put(U, 'term.24', '<ellipse class="o" cx="400" cy="310" rx="350" ry="240" fill="#fdf0c8" style="stroke-width:8"/>' + el(640, 310, 48, 40, '#a07acb')
    + ''.join(mito(x, y, r) for x, y, r in ((200, 230, 20), (330, 390, -30), (430, 240, -10), (230, 410, 60), (520, 420, 15), (380, 310, 80))) + T(400, 70, 'mitochondria', 't') + thin(400, 80, 430, 205, INK, 3) + T(640, 385, 'nucleus', 's'))
# term.25 curd on a spoon + bacteria
def bact(x, y, rot, f='#e8788f'): return capsule(x, y, 40, 17, rot, f)
put(U, 'term.25', '<rect width="800" height="600" fill="#e6c796"/>' + g(el(0, 0, 70, 46, STEEL) + rect(60, -8, 190, 16, STEEL, 8) + el(-5, -12, 52, 22, '#fffdf5') + el(-20, -26, 22, 14, '#fffdf5'), 140, 250, 1, -15)
    + thin(210, 205, 400, 140, INK, 3) + thin(210, 290, 400, 440, INK, 3)
    + circ(560, 300, 190, '#fff0e8') + ''.join(bact(x, y, r) for x, y, r in ((500, 240, 20), (590, 270, -40), (530, 330, 70), (620, 350, 10), (560, 400, -20), (480, 330, -60), (600, 200, 80))) + T(560, 570, 'bacterium', 't')
    + thin(100, 470, 140, 470, INK, 5) + T(120, 510, '0.002 mm', 's') + T(120, 542, 'too small to see', 's') + capsule(300, 470, 40, 17, 0, '#e8788f'))
# term.30 / term.31 ball falling
def ball(x, y, r=26): return circ(x, y, r, '#e8593b') + el(x - r * .35, y - r * .4, r * .25, r * .15, '#fff', -30).replace('class="o"', 'style="stroke:none"')
BL, OR = '#2f86c8', ORG
def energybars(x, y, h, m, tot=150):
    return (T(x, y, 'height', 's', 'start') + rect(x + 90, y - 20, tot * h, 26, BL, 4) + T(x, y + 44, 'motion', 's', 'start') + rect(x + 90, y + 24, max(tot * m, 3), 26, OR, 4))
put(U, 'term.30', rect(20, 140, 150, 26, '#a9794a', 4) + rect(-10, 560, 820, 50, '#8f8f98', 0) + dashed([(190, 110), (260, 190), (340, 330), (440, 500)], INK, 3)
    + ball(170, 112) + ball(282, 215) + ball(370, 390) + ball(460, 530)
    + ''.join(energybars(x, y, h, 1 - h) for x, y, h in ((300, 120, 1), (380, 240, .65), (440, 360, .35), (500, 480, .0)))
    + legend(40, 570, BL, 'energy of height').replace('fill="#1f2440"', 'fill="#1f2440"') + legend(300, 570, OR, 'energy of motion'))
# term.31
def ebox(y, h, m):
    return rect(330, y, 440, 190, '#fff', 14) + T(350, y + 62, 'height', 's', 'start') + rect(450, y + 40, 290 * h, 30, BL, 4) + T(350, y + 130, 'motion', 's', 'start') + rect(450, y + 108, max(290 * m, 3), 30, OR, 4)
put(U, 'term.31', rect(60, 110, 120, 20, '#a9794a', 4) + rect(-10, 500, 820, 110, '#8f8f98', 0) + dashed([(120, 150), (120, 440)], INK, 3)
    + ball(120, 85, 30) + ball(120, 468, 30) + ebox(30, .95, .05) + ebox(310, .05, .95)
    + T(550, 258, 'same total', 't') + T(550, 290, 'bars swap, total stays', 's').replace('250', '250'))
# expl.10
put(U, 'expl.10', '<rect width="800" height="190" fill="#cfe9f7"/>' + soilband(190, 600) + thin(0, 190, 800, 190, INK, 4)
    + g(rootfungus() + carr('M440,290 Q500,330 540,410', ORG, 8) + carr('M170,540 Q300,560 365,450', BLUE, 8), -70, 40, .62).replace(' rotate(0)', '')
    + thin(440, 150, 440, 600, INK, 3).replace('stroke-linecap="round"', 'stroke-dasharray="8 8"')
    + plant(620, 190, .95) + T(180, 585, 'tree and fungus', 's') + T(620, 585, 'dal and its root lumps', 's')
    + T(290, 250, 'sugar down', 's', 'start') + T(10, 440, 'minerals up', 's', 'start'))
# expl.12
def cell(x, y, rx, ry): return el(x, y, rx, ry, '#fdf0c8').replace('class="o"', 'class="o" style="stroke-width:6"') + el(x + rx * .25, y - ry * .2, rx * .22, ry * .22, '#a07acb')
rodb = capsule(100, 300, 70, 28, 0, '#7ab648')
put(U, 'expl.12', cell(250, 300, 140, 120) + capsule(92, 300, 70, 28, 0, '#7ab648') + path('M122,222 Q40,250 48,300 Q40,350 122,378 L128,362 Q80,345 82,300 Q80,255 128,238Z', '#fdf0c8')
    + carr('M300,150 Q450,70 600,150', INK, 6) + cell(600, 300, 160, 130) + ''.join(mito(x, y, r, .8) for x, y, r in ((520, 330, 20), (610, 380, -30), (690, 300, 60), (570, 250, 10), (650, 230, 80))).replace('<g', '<g', 1)
    + T(220, 480, 'two billion years ago', 's') + T(600, 480, 'now', 't') + T(130, 360, 'bacterium', 's').replace('y="360"', 'y="400"'))
# expl.16
put(U, 'expl.16', sun(90, 85, 36) + barrow(150, 120, 300, 210, '#ffd84a', 26) + barrow(500, 210, 690, 110, ORG, 26)
    + circ(400, 450, 92, '#4aa3df') + f'<path d="M335,410 Q360,380 390,400 Q410,430 380,450 Q340,460 335,410Z M420,470 Q450,440 480,460 Q490,500 450,510Z" fill="#7ab648" stroke="{INK}" stroke-width="3"/>'
    + tree(250, 360, 1.0) + sc(rect(-8, -34, 16, 36, '#f4eedd', 6) + '<path class="o" d="M-40,-30 Q-40,-80 0,-82 Q40,-80 40,-30Z" fill="#c8553d"/>', 540, 360, 1.0)
    + arr(310, 310, 485, 320, INK, 4) + arr(490, 345, 315, 345, INK, 4) + circ(385, 305, 8, '#f6c744') + circ(420, 350, 8, '#f28c28')
    + T(400, 585, 'sunlight in, heat out', 't') + T(150, 170, 'sunlight', 's') + T(690, 60, 'heat', 's'))
# story.2 mango sum
paper = '<path class="o" d="M-150,-90 L-60,-105 L30,-92 L130,-104 L158,-30 L142,40 L160,95 L40,108 L-50,92 L-155,100 L-140,20 L-160,-40Z" fill="#fffdf5"/>' + wl([(-140, -50), (-60, -20), (0, -60), (90, -30), (130, 20)], '#d8d2bd', 2) + wl([(-130, 60), (-40, 40), (60, 70), (120, 55)], '#d8d2bd', 2) + T(0, 25, '40 + 30 = 70', 't', sz=40)
pen = g(rect(-70, -7, 140, 14, '#f6c744', 3) + poly([(70, -7), (95, 0), (70, 7)], '#e9b48e') + rect(-82, -7, 14, 14, '#e8788f', 3), 620, 470, 1, -20)
put(U, 'story.2', '<rect width="800" height="600" fill="#d8b684"/>' + ''.join(thin(0, y, 800, y, '#b88f5a', 4) for y in (150, 300, 450)) + g(paper, 300, 270, 1.35, -6) + pen
    + g(el(0, 0, 70, 90, '#f6a43a', 20) + el(-16, -24, 24, 40, '#d8e86a', 20) + thin(14, -78, 24, -102, '#6b4a3a', 6) + el(56, -92, 36, 14, '#5fae4a', -20), 640, 190, 1))
# flow.ch1 flat-lay
def pencil(x, y, rot): return g(rect(-90, -9, 150, 18, '#f6c744', 3) + poly([(60, -9), (92, 0), (60, 9)], '#e9b48e') + poly([(80, -3), (92, 0), (80, 3)], INK) + rect(-102, -9, 14, 18, '#e8788f', 3), x, y, 1, rot)
def ruler(x, y, w, rot): return g(rect(-w / 2, -24, w, 48, '#7cc4ee', 4) + ''.join(thin(-w / 2 + 14 + k * 18, -24, -w / 2 + 14 + k * 18, -12 - (6 if k % 5 == 0 else 0), INK, 2.5) for k in range(int((w - 20) / 18))), x, y, 1, rot)
def phone(x, y, rot, txt): return g(rect(-70, -120, 140, 240, '#2a2f45', 22) + rect(-58, -100, 116, 200, '#cfe9f7', 6) + circ(0, -10, 38, '#fff') + thin(0, -10, 0, -36, INK, 4) + thin(0, -10, 20, 4, INK, 4) + T(0, 70, txt, 's'), x, y, 1, rot)
put(U, 'flow.ch1', '<rect width="800" height="600" fill="#e6c796"/>' + g(rect(-130, -110, 260, 220, '#fffdf5', 4) + ''.join(thin(-110, -70 + k * 36, 110, -70 + k * 36, '#9ec5e8', 2.5) for k in range(5)), 210, 270, 1, -5)
    + pencil(250, 330, -12) + ruler(500, 120, 380, 4) + phone(620, 380, -6, '30 s') + T(210, 460, 'paper and pencil', 's').replace('y="460"', 'y="520"') + T(500, 180, 'ruler', 's').replace('y="180"', 'y="200"') + T(620, 560, 'timer', 's'))

# ---------------- sci.patterns-symmetry.fractals-and-spirals.L4 ----------------
U = 'sci.patterns-symmetry.fractals-and-spirals.L4'
BLU = '#2f86c8'
def coast(x0, y0, w, amp, detail, seed=2, n=300):
    r = random.Random(seed); ph = [r.uniform(0, 6.28) for _ in range(8)]
    pts = []
    for i in range(n + 1):
        t = i / n; y = 0
        for k in range(detail): y += amp / (1.7 ** k) * math.sin(2 * math.pi * t * (1.5 * 2 ** k) + ph[k])
        pts.append((x0 + w * t, y0 + y))
    return pts
def cube(x, y, s, f='#8fd0f0'):
    return poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], f) + poly([(x, y), (x + s * .5, y - s * .4), (x + s * 1.5, y - s * .4), (x + s, y)], '#c6e8f8') + poly([(x + s, y), (x + s * 1.5, y - s * .4), (x + s * 1.5, y + s * .6), (x + s, y + s)], '#5fb0dc')
foil = poly([(-70, -10), (-50, -60), (-10, -75), (35, -60), (70, -20), (62, 30), (25, 65), (-30, 62), (-65, 30)], '#c9ced8') + ''.join(thin(*l, INK, 2.5) for l in ((-50, -60, -10, -10), (-10, -10, 35, -60), (-10, -10, 25, 65), (-10, -10, -65, 30), (-10, -10, 70, -20), (-10, -10, -30, 62), (62, 30, 20, 20))) + poly([(-10, -10), (35, -60), (70, -20)], '#e6eaf0')
put(U, 'term.1', thin(60, 270, 190, 270, BLU, 10) + rect(250, 210, 120, 120, '#8fd0f0', 4) + cube(440, 230, 100) + T(125, 400, '1', 't') + T(310, 400, '2', 't') + T(495, 400, '3', 't')
    + T(125, 440, 'line', 's') + T(310, 440, 'flat square', 's') + T(495, 440, 'cube', 's')
    + g(foil, 685, 270, 1.0) + T(685, 400, '?', 't', sz=52) + T(685, 440, 'between', 's') + T(685, 468, '2 and 3', 's') + title('dimension')
    + carr('M640,200 Q560,120 420,150', INK, 3))
# term.2 roughness
def axisbox(cx, label): return rect(cx - 115, 120, 230, 190, '#fff', 14)
put(U, 'term.2', title('roughness number') + ''.join(axisbox(cx, '') for cx in (140, 400, 660))
    + wl([(40, 215), (240, 215)], BLU, 8) + wl(coast(290, 215, 220, 14, 1, 2), BLU, 6) + wl(coast(550, 215, 220, 38, 5, 5, 400), BLU, 4)
    + thin(60, 440, 740, 440, INK, 5) + T(60, 485, '1', 't') + T(740, 485, '2', 't') + T(60, 520, 'smooth', 's') + T(690, 520, 'very crinkly', 's')
    + ''.join(circ(x, 440, 11, ORG) + thin(cx, 312, x, 429, GREY, 3) for cx, x in ((140, 60), (400, 270), (660, 600))))
# term.3 box counting
def boxes(x0, y0, n, cell, pts):
    cells = set()
    for (x, y) in pts:
        cells.add((int((x - x0) // cell), int((y - y0) // cell)))
    cells = {c for c in cells if 0 <= c[0] < n and 0 <= c[1] < n}
    b = ''.join(f'<rect x="{x0 + i * cell}" y="{y0 + j * cell}" width="{cell}" height="{cell}" fill="#f6b45a"/>' for i, j in cells)
    b += ''.join(thin(x0 + k * cell, y0, x0 + k * cell, y0 + n * cell, '#9aa0ab', 1.5) + thin(x0, y0 + k * cell, x0 + n * cell, y0 + k * cell, '#9aa0ab', 1.5) for k in range(n + 1))
    return b, len(cells)
cp = []
for i in range(4001):
    t = i / 4000; cp.append((400 * t, 190 + 60 * math.sin(6.5 * t * math.pi) + 22 * math.sin(19 * t * math.pi + 1) + 9 * math.sin(41 * t * math.pi) + 100 * (t - .5)))
b1, c1 = boxes(0, 0, 8, 50, cp); b2, c2 = boxes(0, 0, 16, 25, cp)
put(U, 'term.3', title('box counting') + sc(b1 + rect(0, 0, 400, 400, 'none', 4) + wl(cp[::10], BLU, 6), 30, 100, .9) + sc(b2 + rect(0, 0, 400, 400, 'none', 4) + wl(cp[::10], BLU, 6), 410, 100, .9)
    + T(210, 520, f'{c1} squares touched', 's') + T(590, 520, f'{c2} squares touched', 's') + T(400, 565, 'smaller squares: many more touched', 's'))
# term.4 fold in half
rows = ''
for k in range(4):
    L = 560 / 2 ** k; y = 140 + k * 125; n = 2 ** k
    rows += ''.join(rect(110, y - i * 7, L, 14, '#fff' if i % 2 else '#cfe3f0', 3) for i in range(n - 1, -1, -1))
    rows += T(110 + L + 20, y + 12, f'{n} layer' + ('s' if n > 1 else ''), 's', 'start')
    if k < 3: rows += arr(60, y + 20, 60, y + 95, INK, 4) + T(80, y + 66, f'fold {k + 1}', 's', 'start')
put(U, 'term.4', title('iteration: fold in half, again and again') + rows)
# term.5 Koch
def koch(a, b, n):
    if n == 0: return [a, b]
    (x1, y1), (x2, y2) = a, b; dx, dy = (x2 - x1) / 3, (y2 - y1) / 3
    p1 = (x1 + dx, y1 + dy); p3 = (x1 + 2 * dx, y1 + 2 * dy)
    p2 = (p1[0] + dx * .5 + dy * math.sqrt(3) / 2, p1[1] + dy * .5 - dx * math.sqrt(3) / 2)
    return koch(a, p1, n - 1)[:-1] + koch(p1, p2, n - 1)[:-1] + koch(p2, p3, n - 1)[:-1] + koch(p3, b, n - 1)
kb = ''
for n, y in ((0, 150), (1, 340), (2, 540)):
    kb += wl(koch((140, y), (680, y), n), BLU, 5) + T(30, y - 4, f'step {n}', 's', 'start')
    kb += thin(320, y + 14, 320, y + 28, ORG, 4) + thin(500, y + 14, 500, y + 28, ORG, 4) + thin(320, y + 21, 500, y + 21, ORG, 4)
put(U, 'term.5', kb + T(410, 590, 'orange: the middle third', 's'))
# term.6 ratio 1.5
put(U, 'term.6', title('ratio 1.5') + rect(120, 150, 360, 70, BLU, 8) + T(300, 195, 'shorter: 1', 't') + rect(120, 300, 540, 70, ORG, 8)
    + thin(480, 300, 480, 370, INK, 4).replace('stroke-linecap="round"', 'stroke-dasharray="6 6"') + T(300, 345, 'longer: 1.5', 't') + T(570, 345, '+ half', 's')
    + thin(480, 150, 480, 300, GREY, 3).replace('stroke-linecap="round"', 'stroke-dasharray="6 6"')
    + T(400, 470, 'longer ÷ shorter = 1.5', 't') + T(400, 520, 'every turn is 1.5 times the one before', 's'))
# term.7 rope coil
def spiral(cx, cy, pitch, r0, turns, st=.15):
    return [(cx + (r0 + pitch * t / (2 * math.pi)) * math.cos(t), cy + (r0 + pitch * t / (2 * math.pi)) * math.sin(t)) for t in [i * st for i in range(int(turns * 2 * math.pi / st) + 1)]]
rp = spiral(270, 310, 50, 20, 4)
mp = spiral(640, 310, 30, 14, 3)
rope = wl(rp, INK, 34) + wl(rp, '#d9b26a', 26) + wl(rp[::3], '#b88a45', 2)
coil = wl(mp, INK, 18) + wl(mp, '#6b7a55', 11)
put(U, 'term.7', title('equal gaps') + rope + coil + circ(640, 310, 8, '#e8593b')
    + ''.join(thin(270 + 45 + 50 * k - 5, 310, 270 + 45 + 50 * k + 5, 310, RED, 5) for k in range(4))
    + T(270, 575, 'rope', 's') + T(640, 460, 'mosquito coil', 's'))
# term.10 phyllotaxis
ph = ''
for n in range(8, 0, -1):
    a = math.radians(n * 137.5); r = 30 + 27 * n
    x, y = 400 + r * math.cos(a), 310 + r * math.sin(a)
    ph += el(x, y, 44, 19, '#5fae4a', math.degrees(a)) + T(x, y + 7, str(n), 's')
put(U, 'term.10', title('phyllotaxis') + wl([(400 + (30 + 27 * n) * math.cos(math.radians(n * 137.5)), 310 + (30 + 27 * n) * math.sin(math.radians(n * 137.5))) for n in range(0, 9)], '#8b5a2b', 4) + ph + circ(400, 310, 16, '#8b5a2b'))
# term.11 137.5 degrees
cx, cy, R = 400, 320, 200
sx, sy = pol(cx, cy, R, 137.5)
rest = f'M{cx},{cy} L{sx:.0f},{sy:.0f} A{R},{R} 0 1 1 {cx},{cy - R}Z'
wedge = f'M{cx},{cy} L{cx},{cy - R} A{R},{R} 0 0 1 {sx:.0f},{sy:.0f}Z'
ax, ay = pol(cx, cy, 90, 70)
put(U, 'term.11', circ(cx, cy, R, '#fff') + path(wedge, '#f6c744') + path(rest, '#d9efc8').replace('class="o"', 'class="o" style="stroke:none"')
    + circ(cx, cy, R, 'none') + thin(cx, cy, cx, cy - R, INK, 5) + thin(cx, cy, sx, sy, RED, 6)
    + carr(f'M{cx},{cy - 100} A100,100 0 0 1 {pol(cx, cy, 100, 128)[0]:.0f},{pol(cx, cy, 100, 128)[1]:.0f}', INK, 4)
    + T(ax + 40, ay - 5, '137.5°', 't') + T(cx - 110, cy + 60, 'the rest', 's') + T(cx - 110, cy + 88, '222.5°', 's') + dot(cx, cy, 9) + title('137.5 degrees'))
# term.12 random walk
steps = [(0, -1), (1, 0), (1, 0), (1, 0), (0, 1), (0, 1), (-1, 0), (-1, 0), (0, 1), (1, 0), (1, 0), (1, 0)]
cell = 52; gx0, gy0 = 40, 100
wk = ''; px, py = 3, 4
for k in range(8): wk += thin(gx0, gy0 + k * cell, gx0 + 8 * cell, gy0 + k * cell, '#9aa0ab', 2) + thin(gx0 + k * cell, gy0, gx0 + k * cell, gy0 + 8 * cell, '#9aa0ab', 2)
wk += thin(gx0 + 8 * cell, gy0, gx0 + 8 * cell, gy0 + 8 * cell, '#9aa0ab', 2) + thin(gx0, gy0 + 8 * cell, gx0 + 8 * cell, gy0 + 8 * cell, '#9aa0ab', 2)
wk += rect(gx0, gy0, 8 * cell, 8 * cell, 'none', 4)
c0 = lambda i, j: (gx0 + (i + .5) * cell, gy0 + (j + .5) * cell)
wk += circ(*c0(px, py), 12, GREEN)
for dx, dy in steps:
    a = c0(px, py); px += dx; py += dy; b = c0(px, py)
    wk += arr(a[0] + dx * 12, a[1] + dy * 12, b[0] - dx * 6, b[1] - dy * 6, RED, 2.5)
wk += circ(*c0(px, py), 8, RED)
die = rect(560, 230, 150, 150, '#fff', 24) + ''.join(circ(x, y, 12, INK) for x, y in ((600, 270), (670, 270), (635, 305), (600, 340), (670, 340)))
put(U, 'term.12', title('random walk') + wk + die + T(635, 430, 'roll, then step', 's') + T(635, 458, 'any way the die says', 's') + T(c0(3, 4)[0] - 30, c0(3, 4)[1] + 38, 'start', 's'))
# term.13 cluster (diffusion-limited aggregation)
rd_ = random.Random(21); N = 17; occ = {(8, 8)}
def nb(c): return [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
for _ in range(70):
    side = rd_.choice('NSEW'); k = rd_.randrange(N)
    w = {'N': (k, 0), 'S': (k, N - 1), 'E': (N - 1, k), 'W': (0, k)}[side]
    for _s in range(4000):
        if w in occ: break
        if any(n in occ for n in nb(w)): occ.add(w); break
        n = rd_.choice(nb(w))
        if 0 <= n[0] < N and 0 <= n[1] < N: w = n
cs = 28; ox, oy = 90, 62
gb = ''.join(rect(ox + i * cs, oy + j * cs, cs, cs, '#d9541e' if (i, j) == (8, 8) else '#f6b45a', 2) for i, j in occ)
for k in range(N + 1): gb += thin(ox + k * cs, oy, ox + k * cs, oy + N * cs, '#c9ced8', 1.5) + thin(ox, oy + k * cs, ox + N * cs, oy + k * cs, '#c9ced8', 1.5)
walk = ''.join(circ(ox + (i + .5) * cs, oy + (j + .5) * cs, 8, BLU) + arr(ox + (i + .5) * cs, oy + (j + .5) * cs, ox + (i + .5 + dx * .9) * cs, oy + (j + .5 + dy * .9) * cs, BLU, 3) for i, j, dx, dy in ((1, 1, 1, 1), (15, 2, -1, 0), (2, 14, 0, -1), (15, 15, -1, -1)) if (i, j) not in occ)
put(U, 'term.13', gb + rect(ox, oy, N * cs, N * cs, 'none', 4) + walk + T(640, 200, 'cluster', 't') + T(640, 260, 'dark square: seed', 's') + T(640, 330, 'blue dots: wandering', 's') + T(640, 358, 'walkers that stick', 's'))
# term.17 dragon curve
def dragon(n):
    t = [1]
    for _ in range(n - 1): t = t + [1] + [-x for x in reversed(t)]
    return t
def dpts(n, L, x0, y0):
    x, y, d = x0, y0, (1, 0); pts = [(x, y)]
    x += d[0] * L; y += d[1] * L; pts.append((x, y))
    for turn in dragon(n):
        d = (-d[1] * turn, d[0] * turn) if turn == 1 else (d[1], -d[0])
        x += d[0] * L; y += d[1] * L; pts.append((x, y))
    return pts
dp = dpts(4, 56, 0, 0)
mnx, mxx = min(p[0] for p in dp), max(p[0] for p in dp); mny, mxy = min(p[1] for p in dp), max(p[1] for p in dp)
dp = [(600 + x - (mnx + mxx) / 2, 300 + y - (mny + mxy) / 2) for x, y in dp]
fold = ''
for k in range(4):
    L = 220 / 2 ** k; y = 120 + k * 120; n = 2 ** k; w = 5
    fold += ''.join(rect(40, y - i * w, L, w * 1.6, '#fff' if i % 2 else '#cfe3f0', 2) for i in range(n - 1, -1, -1)) + T(60 + L + 16, y + 8, f'fold {k + 1}' if k else 'strip', 's', 'start')
    if k < 3: fold += arr(24, y + 20, 24, y + 90, INK, 3)
put(U, 'term.17', title('dragon curve') + fold + wl(dp, '#e8593b', 7) + circ(*dp[0], 9, GREEN) + arr(300, 340, 440, 340, INK, 4) + T(370, 320, 'open out', 's') + T(640, 565, 'every corner is a right angle', 's'))
# term.18 ridge self-similar
ridges = ''
for k, (seed, y) in enumerate(((3, 200), (7, 400), (11, 590))):
    rp_ = jag(seed, 120, 40, 760, y, 1.0, .55); ridges += poly(rp_ + [(760, y + 10), (40, y + 10)], ['#9fb5c9', '#8aa3bb', '#7592ad'][k])
put(U, 'term.18', ridges + circ(600, 165, 36, 'none').replace('fill="none"', 'fill="none" stroke="#e8593b" stroke-width="5"') + thin(570, 175, 40, 230, RED, 3) + thin(632, 175, 760, 230, RED, 3)
    + circ(460, 365, 36, 'none').replace('fill="none"', 'fill="none" stroke="#e8593b" stroke-width="5"') + thin(440, 385, 40, 430, RED, 3) + thin(490, 385, 760, 430, RED, 3)
    + T(400, 36, 'self-similar on average', 't') + T(110, 120, 'far', 's') + T(110, 330, 'closer', 's') + T(110, 525, 'closest', 's'))
# story.4 notebook coils + shell in box
def logspiral(cx, cy, a, b, t0, t1, st=.1): return [(cx + a * math.exp(b * t) * math.cos(t), cy + a * math.exp(b * t) * math.sin(t)) for t in [t0 + i * st for i in range(int((t1 - t0) / st) + 1)]]
lsp = logspiral(30, 20, 18, math.log(1.5) / (2 * math.pi), 0, 10 * math.pi)
nb_ = g(rect(-210, -260, 420, 520, '#fffdf5', 6) + ''.join(thin(-200, -210 + k * 36, 200, -210 + k * 36, '#9ec5e8', 2) for k in range(13)) + thin(-120, -260, -120, 260, '#e8788f', 3)
        + wl(lsp, '#2f86c8', 5) + T(0, 232, 'each coil wider', 's') + ''.join(T(-205, -150 + k * 60, w, 's', 'start') for k, w in enumerate(('1', '1.5', '2.3', '3.4', '5.1'))), 250, 290, 1, -3)
shell = ''.join(poly([(-w1 / 2, y0), (w1 / 2, y0), (w2 / 2, y0 + 26), (-w2 / 2, y0 + 26)], f) for w1, w2, y0, f in ((8, 20, -60, '#f1d8b6'), (20, 34, -34, '#e6b98c'), (34, 52, -8, '#f1d8b6'), (52, 74, 18, '#e6b98c'), (74, 100, 44, '#f1d8b6')))
shell += ''.join(thin(-w / 2 + 3, y, w / 2 - 3, y + 8, '#a8743f', 2.5) for w, y in ((28, -45), (44, -19), (62, 7), (86, 33)))
put(U, 'story.4', '<rect width="800" height="600" fill="#e6c796"/>' + nb_ + rect(520, 150, 220, 260, '#e8f4fb', 18) + thin(520, 190, 740, 190, INK, 4) + sc(shell, 630, 290, 1.25) + T(630, 450, 'a small pointed shell', 's') + T(630, 480, 'in a clear box', 's'))

# ---------------- sci.patterns-symmetry.symmetry-in-nature.L4 ----------------
U = 'sci.patterns-symmetry.symmetry-in-nature.L4'
def thali(x, y, r=140):
    b = circ(x, y, r, '#c9ced8') + circ(x, y, r * .82, '#e3e7ee') + circ(x, y, r * .6, 'none').replace('fill="none"', 'fill="none" stroke="#9aa0ab" stroke-width="4"')
    for k in range(6):
        a = math.radians(k * 60 - 90); b += circ(x + r * .38 * math.cos(a), y + r * .38 * math.sin(a), 20, '#f2c14e')
    return b + circ(x, y, 26, '#e8593b')
put(U, 'term.0', thali(200, 300) + thali(600, 300) + carr('M100,150 Q200,60 300,150', INK, 5) + T(200, 100, 'turned', 's')
    + '<path d="M370,300 L395,330 L440,270" fill="none" stroke="#4f9a2e" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>' + T(400, 520, 'symmetry: it looks the same', 't'))
def petals(f='#f6c744'): return ''.join(f'<ellipse class="o" cx="0" cy="-24" rx="12" ry="20" fill="{f}" transform="rotate({k * 72})" style="stroke-width:3"/>' for k in range(5)) + circ(0, 0, 9, '#c8553d')
def cloth(): return rect(20, 170, 760, 260, '#8e1f2b', 6) + thin(20, 195, 780, 195, '#f2c14e', 5) + thin(20, 405, 780, 405, '#f2c14e', 5)
put(U, 'term.3', cloth() + ''.join(g(petals(), 110 + k * 145, 300, 1.7) for k in range(5)) + carr('M110,235 Q175,160 255,235', CREAM, 6) + T(185, 140, 'slide', 't') + T(400, 510, 'a flower slid along onto the next', 's'))
def foot(x, y, left):
    b = el(0, 0, 34, 16, '#5a3a1e').replace('class="o"', 'style="stroke:none"') + circ(-28, 0, 14, '#5a3a1e').replace('class="o"', 'style="stroke:none"')
    b += ''.join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#5a3a1e"/>' for dx, dy, r in ((44, 9, 10), (52, -1, 7.5), (49, -10, 7), (43, -18, 6.5), (36, -24, 6)))
    return f'<g transform="translate({x} {y}) scale(1.3 {1.3 if left else -1.3})">{b}</g>'
put(U, 'term.4', '<rect width="800" height="600" fill="#e8cf9c"/>' + dashed([(20, 300), (780, 300)], '#7a5a2a', 3)
    + ''.join(foot(120 + 120 * k, 235 if k % 2 == 0 else 365, k % 2 == 0) for k in range(6))
    + carr('M125,268 Q150,335 215,345', INK, 5) + T(400, 110, 'flip and slide', 't') + T(400, 520, 'left print flipped over the line, then slid forward', 's'))
Fp = [(0, 0), (100, 0), (100, 34), (40, 34), (40, 62), (80, 62), (80, 94), (40, 94), (40, 160), (0, 160)]
def F(x, y, s=1, f='#4aa3df', mirror=False, rot=0):
    pts = [(x + (-px if mirror else px) * s, y + py * s) for px, py in Fp]
    return f'<g transform="rotate({rot} {x} {y})">{poly(pts, f)}</g>'
def cross(x, y): return thin(x - 24, y - 24, x + 24, y + 24, RED, 9) + thin(x - 24, y + 24, x + 24, y - 24, RED, 9)
put(U, 'term.5', title('identity: change nothing') + F(130, 150, 1.5)
    + poly([(130 + px * 1.5, 150 + py * 1.5) for px, py in Fp], 'none').replace('class="o"', 'style="fill:none;stroke:#1f2440;stroke-width:4;stroke-dasharray:8 7"') + path('M290,230 L310,260 L360,190', 'none', 16, '#4f9a2e') + T(200, 460, 'same place, same way round', 's')
    + F(510, 170, .7, '#c9ced8', True) + cross(560, 280) + T(540, 360, 'flip', 's') + F(640, 150, .7, '#c9ced8', False, 90) + cross(660, 280) + T(660, 360, 'turn', 's') + T(600, 420, 'these move it', 's'))
# term.8 helix
def helix(cx, y0, R, pitch, turns, hand=1, col='#c9ced8', w=16):
    pts = [(cx + hand * R * math.cos(t), y0 - pitch * t / (2 * math.pi) - R * .3 * math.sin(t), math.sin(t)) for t in [i * .12 for i in range(int(turns * 2 * math.pi / .12) + 1)]]
    b = ''
    for front in (False, True):
        seg = []
        for (x, y, d) in pts:
            if (d < 0) == front: seg.append((x, y))
            else:
                if len(seg) > 1: b += wl(seg, INK, w + 6) + wl(seg, col, w)
                seg = []
        if len(seg) > 1: b += wl(seg, INK, w + 6) + wl(seg, col, w)
    return b, [(x, y) for x, y, d in pts]
hb, hp = helix(170, 520, 80, 85, 4.5)
sb, sp_ = helix(650, 520, 40, 50, 3.5, -1, '#e8788f', 10)
jar = rect(380, 230, 90, 120, '#e8f4fb', 6) + ''.join(thin(380, 245 + k * 24, 470, 230 + k * 24, '#8f8f98', 5) for k in range(5)) + rect(370, 190, 110, 44, '#e8593b', 10)
put(U, 'term.8', hb + wl(hp, RED, 4).replace('/>', ' marker-end="url(#ar)"/>') + title('helix') + T(170, 575, 'a spring', 's') + jar + T(425, 390, 'thread on a jar', 's') + sb + T(650, 575, 'winds the other way', 's'))
# term.9 saree border with temples
def temple(): return poly([(-30, 30), (-30, 10), (-22, 10), (-22, -6), (-14, -6), (-14, -20), (-6, -20), (-6, -36), (6, -36), (6, -20), (14, -20), (14, -6), (22, -6), (22, 10), (30, 10), (30, 30)], '#f2c14e')
put(U, 'term.9', title('border pattern') + cloth() + ''.join(g(temple(), 110 + k * 145, 300, 2.0) for k in range(5)) + carr('M110,375 Q175,415 255,375', CREAM, 6) + T(185, 470, 'repeat', 't'))
# term.10 tiling squares and octagons
s_ = 46; p_ = s_ * (1 + math.sqrt(2)); Ro = p_ / 2 / math.cos(math.pi / 8)
til = ''
for i in range(-1, 9):
    for j in range(-1, 7):
        cx_, cy_ = 40 + i * p_, 80 + j * p_
        til += poly([(cx_ + Ro * math.cos(math.radians(22.5 + 45 * k)), cy_ + Ro * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)], '#fff0cf')
        qx, qy = cx_ + p_ / 2, cy_ + p_ / 2; h_ = s_ / math.sqrt(2)
        til += poly([(qx, qy - h_), (qx + h_, qy), (qx, qy + h_), (qx - h_, qy)], '#2f86c8')
hexs = ''.join(poly([(cx_ + 34 * math.cos(math.radians(60 * k)), cy_ + 34 * math.sin(math.radians(60 * k))) for k in range(6)], f) for cx_, cy_, f in ((640, 455, '#f2c14e'), (698, 421, '#f6d57a'), (698, 489, '#f6d57a')))
put(U, 'term.10', f'<svg x="30" y="70" width="740" height="500" viewBox="30 70 740 500" overflow="hidden">{til}</svg>' + rect(30, 70, 740, 500, 'none', 4) + title('tiling')
    + rect(560, 380, 200, 150, '#fff', 14) + hexs + T(660, 515, 'hexagons tile too', 's'))
# term.11 pencil falls one way
def pencil_v(h=260): return rect(-18, -h / 2, 36, h - 40, '#f6c744', 4) + rect(-18, -h / 2 - 22, 36, 24, '#e8788f', 4) + poly([(-18, h / 2 - 40), (18, h / 2 - 40), (0, h / 2)], '#e9b48e') + poly([(-6, h / 2 - 12), (6, h / 2 - 12), (0, h / 2)], INK)
put(U, 'term.11', rect(30, 100, 340, 440, '#fff', 14) + rect(430, 100, 340, 440, '#fff', 14) + thin(60, 500, 340, 500, '#a9794a', 10) + thin(460, 500, 740, 500, '#a9794a', 10)
    + g(pencil_v(), 200, 360, 1, 0) + dashed([(200, 110), (200, 230)], GREY, 3) + g(pencil_v(260), 590, 460, 1, 90) + arr(375, 300, 425, 300, INK, 4)
    + T(200, 140, 'balanced on its tip', 's') + T(590, 140, 'fallen to one side', 's') + T(400, 580, 'it falls one way', 't'))
# term.13 hen's egg with embryo
def embryo(x, y, s=1):
    return g(f'<path d="M-60,-30 Q-90,40 -20,60 Q50,70 60,0" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/><path d="M-60,-30 Q-90,40 -20,60 Q50,70 60,0" fill="none" stroke="#f4a6b8" stroke-width="30" stroke-linecap="round"/>' + circ(58, -22, 34, '#f4a6b8') + circ(68, -30, 8, INK) + thin(-60, -30, -78, -52, '#f4a6b8', 14), x, y, s)
put(U, 'term.13', '<ellipse class="o" cx="240" cy="310" rx="170" ry="230" fill="#fffdf5" style="stroke-width:7"/>' + circ(240, 330, 105, '#f6c744') + embryo(240, 250, .38)
    + thin(262, 235, 410, 160, INK, 3).replace('stroke-linecap="round"', 'stroke-dasharray="6 6"') + thin(262, 262, 410, 450, INK, 3).replace('stroke-linecap="round"', 'stroke-dasharray="6 6"')
    + f'<circle cx="580" cy="300" r="170" fill="#fde9ee" stroke="{INK}" stroke-width="5" stroke-dasharray="10 8"/>' + embryo(580, 300, 1.35) + T(580, 545, 'embryo', 't') + T(240, 575, 'cut-open hen’s egg', 's'))
# term.14 salt crystal
balls = ''.join(circ(538 + i * 46, 198 + j * 46, 13 if (i + j) % 2 else 18, '#4aa3df' if (i + j) % 2 else '#7ab648').replace('class="o"', 'style="stroke:#1f2440;stroke-width:3"') for i in range(5) for j in range(5))
lat = ''.join(thin(538 + i * 46, 198, 538 + i * 46, 198 + 4 * 46, '#9aa0ab', 3) + thin(538, 198 + i * 46, 538 + 4 * 46, 198 + i * 46, '#9aa0ab', 3) for i in range(5))
put(U, 'term.14', cube(80, 250, 80, '#f4f6fa') + T(150, 420, 'a grain of salt', 's') + thin(210, 250, 500, 200, INK, 3) + thin(210, 330, 500, 380, INK, 3)
    + circ(630, 290, 150, '#fff') + lat + balls + T(630, 500, 'crystal', 't') + T(630, 535, 'neat rows, repeated every way', 's'))
# term.15 / expl.9 Penrose tiling
def penrose(n, scale, cx_, cy_, rot=0):
    gr = (1 + math.sqrt(5)) / 2
    tr = []
    for i in range(10):
        B = cmath.rect(1, (2 * i - 1) * math.pi / 10); C = cmath.rect(1, (2 * i + 1) * math.pi / 10)
        if i % 2 == 0: B, C = C, B
        tr.append((0, 0j, B, C))
    for _ in range(n):
        res = []
        for col, A, B, C in tr:
            if col == 0:
                P = A + (B - A) / gr; res += [(0, C, P, B), (1, P, C, A)]
            else:
                Q = B + (A - B) / gr; R = B + (C - B) / gr; res += [(1, R, C, A), (1, Q, R, B), (0, R, Q, A)]
        tr = res
    f = {0: '#f28c28', 1: '#4aa3df'}; body = ''; ed = ''
    rotc = cmath.rect(1, math.radians(rot))
    tf = lambda z: (cx_ + (z * rotc).real * scale, cy_ + (z * rotc).imag * scale)
    for col, A, B, C in tr:
        a, b, c = tf(A), tf(B), tf(C)
        body += f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f}" fill="{f[col]}" stroke="{f[col]}" stroke-width="1"/>'
        ed += f'<polyline points="{c[0]:.1f},{c[1]:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="#1f2440" stroke-width="2" stroke-linejoin="round"/>'
    return body + ed
put(U, 'term.15', '<svg x="40" y="70" width="720" height="480" viewBox="40 70 720 480" overflow="hidden">' + penrose(5, 470, 400, 310) + '</svg>' + rect(40, 70, 720, 480, 'none', 4) + title('quasicrystal pattern') + legend(120, 580, '#f28c28', 'fat tile') + legend(430, 580, '#4aa3df', 'thin tile'))
put(U, 'expl.9', penrose(5, 520, 400, 300) + title('five-fold symmetry') + legend(60, 575, '#f28c28', 'one kind of tile') + legend(430, 575, '#4aa3df', 'the other kind'))
# term.16 swing
def swing(px, ang, L=300):
    sx_, sy_ = px + L * math.sin(math.radians(ang)), 110 + L * math.cos(math.radians(ang))
    return (thin(px - 100, 500, px, 110, '#6b4a3a', 12) + thin(px + 100, 500, px, 110, '#6b4a3a', 12) + thin(px - 120, 110, px + 120, 110, '#6b4a3a', 14)
            + thin(px, 110, sx_, sy_, INK, 4) + g(rect(-36, -7, 72, 14, '#c8553d', 5), sx_, sy_ + 7, 1, ang))
def wavy(x, y, dx, dy):
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    pts = [(x + ux * t + -uy * 8 * math.sin(t / 10), y + uy * t + ux * 8 * math.sin(t / 10)) for t in range(0, int(L) + 1, 4)]
    return f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="none" stroke="{ORG}" stroke-width="5" stroke-linecap="round" marker-end="url(#ao)"/>'
put(U, 'term.16', '<rect width="800" height="600" fill="#e8f4fb"/>' + rect(0, 500, 800, 100, '#8bc34a', 0) + thin(400, 20, 400, 560, GREY, 3).replace('stroke-linecap="round"', 'stroke-dasharray="8 8"')
    + swing(200, 40) + swing(600, 0) + wavy(650, 330, 100, -50) + wavy(660, 400, 90, 0) + wavy(560, 440, -100, 20) + wavy(640, 200, 100, -30) + wavy(545, 260, -100, -40)
    + T(200, 580, 'top of the swing', 's') + T(600, 580, 'at rest: air a little warmer', 's') + T(400, 40, 'energy moves, not lost', 't'))
# term.18 cilia
cil = ''
for k in range(40):
    a = math.radians(k * 9); x0, y0 = 400 + 150 * math.cos(a), 330 + 150 * math.sin(a)
    nx, ny = math.cos(a), math.sin(a); L = 55
    x1, y1 = x0 + nx * L + 22, y0 + ny * L
    cil += f'<path d="M{x0:.0f},{y0:.0f} Q{x0 + nx * L * .6 - 4:.0f},{y0 + ny * L * .6:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="#fff6e0" stroke-width="6" stroke-linecap="round"/>'
put(U, 'term.18', '<rect width="800" height="600" fill="#3aa89a"/>' + cil + circ(400, 330, 150, '#fde9c8') + circ(400, 330, 40, '#a07acb') + arr(250, 70, 560, 70, '#fff6e0', 6) + T(400, 40, 'fluid swept along', 's')
    + T(130, 530, 'cilia', 't') + thin(150, 505, 270, 440, INK, 3))
# expl.6 nodal pit
pitc = 'M170,260 Q170,470 400,470 Q630,470 630,260'
put(U, 'expl.6', '<rect width="800" height="600" fill="#fde9ee"/>' + f'<path class="o" d="{pitc} L700,260 L700,600 L100,600 L100,260Z" fill="#f4a6b8"/>' + f'<path d="{pitc} Z" fill="#d8eef9" stroke="{INK}" stroke-width="5"/>'
    + ''.join(f'<path d="M{x},440 Q{x - 10},400 {x - 34},{385}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{x},440 Q{x - 10},400 {x - 34},385" fill="none" stroke="#f4a6b8" stroke-width="6" stroke-linecap="round"/>' for x in (260, 330, 400, 470, 540))
    + ''.join(circ(x, y, 7, '#4aa3df') for x, y in ((220, 330), (300, 300), (380, 320), (450, 290), (520, 330), (580, 300), (340, 360), (480, 365))) + barrow(560, 200, 200, 200, BLUE, 28) + T(400, 110, 'leftward flow', 't')
    + T(400, 540, 'tiny hairs spin and sweep fluid one way', 's'))
# story.3 paper twin and shears
def scissors(col, back='#e6c796'):
    b1 = poly([(-26, 70), (-6, 62), (60, -120), (48, -122)], col)
    b2 = poly([(26, 70), (6, 62), (-60, -120), (-48, -122)], col)
    rings = ''.join(circ(x, 100, r, col) + circ(x, 100, r - 13, back) for x, r in ((-40, 24), (40, 34)))
    return rings + b2 + b1 + circ(0, 56, 7, INK)
tw = lambda x, y, fl, body: f'<g transform="translate({x} {y}) scale({-1 if fl else 1} 1)">{body}</g>'
put(U, 'story.3', '<rect width="800" height="600" fill="#e6c796"/>'
    + tw(150, 250, False, scissors('#fffdf5')) + tw(330, 250, True, scissors('#fffdf5')) + T(240, 450, 'paper cut-out and its flipped twin', 's')
    + tw(620, 250, False, scissors('#2a2f45')) + T(620, 450, 'real shears', 's')
    + g(rect(-70, -7, 140, 14, '#f6c744', 3) + poly([(70, -7), (95, 0), (70, 7)], '#e9b48e'), 560, 530, 1, -10) + T(240, 520, 'the blades cross the other way round', 's'))
# story.4 jar of shells
def snail(x, y, s=1):
    spi = [(3 * math.exp(.2 * t) * math.cos(t), 3 * math.exp(.2 * t) * math.sin(t)) for t in [i * .15 for i in range(60)]]
    return g(circ(0, 0, 28, '#f1d8b6') + wl(spi, '#a8743f', 3) + el(22, 12, 9, 6, '#a8743f', 40), x, y, s)
put(U, 'story.4', '<rect width="800" height="600" fill="#e6c796"/>' + rect(230, 120, 340, 400, '#e8f4fb', 30) + rect(250, 80, 300, 56, '#e8593b', 14)
    + ''.join(snail(292 + 72 * i, 215 + 90 * j, 1.2) for j in range(3) for i in range(4)) + T(400, 565, 'twelve shells, all coiled the same way', 's'))

# ---------------- sci.planet-earth.landforms.L4 ----------------
U = 'sci.planet-earth.landforms.L4'
SKYB = '#cfe9f7'
def sky(h=600, f=SKYB): return f'<rect width="800" height="{h}" fill="{f}"/>'
def mount(cx, base, w, h, f='#8f8f98', snow=0.0):
    b = poly([(cx - w / 2, base), (cx, base - h), (cx + w / 2, base)], f)
    if snow:
        k = snow
        b += poly([(cx - w / 2 * k, base - h * (1 - k)), (cx, base - h), (cx + w / 2 * k, base - h * (1 - k)), (cx + w / 4 * k, base - h * (1 - k) + 14), (cx, base - h * (1 - k) - 6), (cx - w / 4 * k, base - h * (1 - k) + 14)], '#fff')
    return b
def hill(cx, base, w, h, f='#7ab648'): return f'<path class="o" d="M{cx - w / 2},{base} Q{cx - w / 4},{base - h * 1.3} {cx},{base - h * 1.3} Q{cx + w / 4},{base - h * 1.3} {cx + w / 2},{base}Z" fill="{f}"/>'
def sea(x0, y0, x1, y1, f='#4aa3df'): return f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{f}"/>'
def waves(x0, x1, y, n=1, col='#fff'): return ''.join(wl(sine(x0, y + k * 26, x1 - x0, 5, 44, k, 4), col, 4) for k in range(n))
def house(x, y, s=1, f='#f4eedd', rf='#c8553d'): return sc(rect(-16, -22, 32, 22, f, 2) + poly([(-20, -22), (0, -40), (20, -22)], rf) + rect(-4, -12, 8, 12, '#8b5a2b', 1), x, y, s)
def gopuram(x, y, s=1): return sc(poly([(-30, 0), (-26, -16), (-22, -16), (-20, -30), (-14, -30), (-13, -42), (-8, -42), (-6, -52), (6, -52), (8, -42), (13, -42), (14, -30), (20, -30), (22, -16), (26, -16), (30, 0)], '#e9b48e'), x, y, s)
def flagp(x, y): return thin(x, y, x, y - 46, INK, 4) + poly([(x, y - 46), (x + 30, y - 38), (x, y - 28)], '#e8593b')
put(U, 'term.0', sky() + sun(110, 90, 30) + mount(590, 400, 420, 300, '#8f8f98', .35) + mount(430, 400, 200, 120, '#a0a0aa') + rect(-10, 400, 820, 210, '#7ab648', 0) + tree(180, 470, .7)
    + T(190, 560, 'plain', 't') + T(600, 460, 'mountain', 't'))
put(U, 'term.2', sky(300) + sea(0, 300, 420, 600) + waves(20, 400, 340, 3) + poly([(420, 300), (800, 150), (800, 600), (420, 600)], '#f2d79a') + thin(420, 300, 800, 300, RED, 4).replace('stroke-linecap="round"', 'stroke-dasharray="10 8"')
    + palm(640, 230, .9) + palm(715, 200, .9) + thin(470, 300, 470, 140, INK, 5) + ''.join(thin(470, 300 - k * 50, 490, 300 - k * 50, INK, 4) + T(500, 305 - k * 50, f'{k * 5} m', 's', 'start') for k in range(4))
    + T(180, 270, 'sea level', 't') + T(300, 580, 'zero is at the sea surface', 's'))
slope = 'M0,520 Q300,500 450,300 Q560,150 800,120 L800,600 L0,600Z'
put(U, 'term.3', sky() + path(slope, '#7a9a5a')
    + ''.join(thin(390 + k * 70, 300 - k * 60 + 26, 450 + k * 70, 300 - k * 60 + 26, '#a9794a', 8) + house(410 + k * 70, 300 - k * 60 + 26, .9) + house(440 + k * 70, 300 - k * 60 + 26, .7, '#fff0cf', '#4aa3df') for k in range(4))
    + thin(110, 520, 110, 150, INK, 5) + thin(40, 520, 380, 520, '#2f86c8', 4).replace('stroke-linecap="round"', 'stroke-dasharray="10 8"') + thin(110, 215, 600, 215, RED, 3).replace('stroke-linecap="round"', 'stroke-dasharray="10 8"')
    + T(120, 560, '0 m: sea level', 's', 'start') + T(125, 205, '2000 m', 's', 'start') + T(200, 50, 'altitude', 't'))
put(U, 'term.5', sky() + sun(700, 90, 30) + ''.join(house(30 + k * 55, 560, 1.1, f, '#c8553d') for k, f in enumerate(('#f4eedd', '#fff0cf', '#f6d8a8', '#f4eedd') * 4))
    + hill(400, 530, 700, 250) + gopuram(400, 232, 2.1) + T(150, 130, 'hill', 't') + T(400, 590, 'a gentle slope', 's'))
put(U, 'term.6', sky() + sea(0, 380, 250, 600) + waves(10, 240, 430, 3) + ''.join(mount(300 + k * 95, 440, 190, 200, '#5d86b8') for k in range(5)) + rect(250, 440, 560, 170, '#7ab648', 0) + rect(250, 440, 120, 170, '#f2d79a', 0).replace('class="o"', 'class="o" style="stroke:none"')
    + palm(280, 520, .8) + palm(340, 540, .7) + T(540, 530, 'range', 't') + T(125, 580, 'sea', 's') + dashed([(210, 240), (780, 240)], GREY, 3))
put(U, 'term.7', sky() + mount(400, 540, 300, 440, '#8f8f98', .3) + flagp(400, 100) + dashed([(150, 100), (650, 100)], INK, 3) + rect(-10, 530, 820, 80, '#7ab648', 0) + T(640, 90, 'peak', 't') + thin(560, 100, 430, 130, INK, 2))
put(U, 'term.10', sky(300) + cloud(150, 100, 1) + cloud(560, 70, .8) + rect(-10, 300, 820, 310, '#7ab648', 0) + ''.join(thin(0, 320 + k * 30, 800, 320 + k * 30, '#5fa83a', 3) for k in range(10))
    + wl([(0, 560), (300, 470), (600, 400), (800, 350)], INK, 28) + wl([(0, 560), (300, 470), (600, 400), (800, 350)], '#7cc4ee', 20) + palm(110, 360, .5) + palm(230, 350, .45) + palm(660, 330, .4) + T(400, 590, 'plain', 't'))
put(U, 'term.11', sky(250) + rect(-10, 250, 820, 360, '#7ab648', 0) + ''.join(thin(0, 270 + k * 18, 330, 270 + k * 18, '#5fa83a', 3) for k in range(4)) + path('M-10,400 Q200,380 420,430 Q520,460 520,600 L-10,600Z', '#7a4a28')
    + path('M-10,440 Q200,420 420,470 Q500,495 500,600 L-10,600Z', '#8b5a35') + sea(520, 400, 800, 600) + waves(540, 790, 450, 3) + T(250, 330, 'farmer’s field', 's') + T(250, 540, 'smooth brown silt', 't').replace('class="t"', 'class="s"')
    + circ(640, 190, 120, '#7a4a28') + ''.join(circ(640 + 80 * math.cos(a) * r, 190 + 80 * math.sin(a) * r, 5, '#b08060').replace('class="o"', 'style="stroke:none"') for a in [k * .9 for k in range(40)] for r in (random.Random(int(a * 10)).random(),))
    + thin(470, 470, 540, 260, INK, 3) + T(640, 345, 'silt: very fine grains', 's') + T(400, 40, 'silt', 't'))
# term.12 alluvial plain from above
fields = ''.join(rect(20 + (k % 6) * 125, 80 + (k // 6) * 125, 115, 115, ['#8bc34a', '#a5d66e', '#7ab648', '#c5e08a'][(k * 7 + k // 6) % 4], 4).replace('stroke-width:4', '') for k in range(24))
silt = '<path d="M100,120 Q300,220 400,300 Q520,380 700,470 L760,520 L640,560 Q440,470 280,360 Q150,260 60,180Z" fill="#7a4a28" opacity=".55"/>'
riv = ''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#7cc4ee" stroke-width="{w}" stroke-linecap="round"/>' for d, w in (('M90,40 Q250,150 380,290', 22), ('M380,290 Q480,330 560,400 Q640,450 740,470', 12), ('M380,290 Q440,370 500,450 Q540,500 560,560', 12), ('M380,290 Q340,360 360,440 Q380,500 340,570', 9), ('M560,400 Q640,380 760,360', 8)))
put(U, 'term.12', '<rect width="800" height="600" fill="#e6c796"/>' + fields + silt + riv + title('alluvial plain').replace('y="52"', 'y="45"') + legend(60, 570, '#8a5a32', 'silt laid by the river'))
# term.14 two deserts
camel = g(el(0, 0, 55, 28, '#d9a85a') + el(-12, -30, 16, 20, '#d9a85a') + el(18, -30, 16, 20, '#d9a85a') + poly([(48, -10), (60, -52), (76, -56), (80, -40), (66, -36), (62, -10)], '#d9a85a') + el(82, -48, 17, 10, '#d9a85a', 10) + ''.join(thin(x, 18, x, 62, INK, 7) for x in (-40, -20, 20, 40)), 190, 410)
put(U, 'term.14', rect(0, 0, 400, 600, '#fbe3a6', 0) + rect(400, 0, 400, 600, '#b8d5ea', 0) + sun(90, 110, 34) + path('M-10,480 Q120,330 260,470 Q330,420 410,490 L410,610 L-10,610Z', '#f0c872') + path('M-10,560 Q150,470 300,560 L300,610 L-10,610Z', '#e8b659') + camel
    + mount(520, 540, 360, 240, '#a98467') + mount(700, 540, 300, 330, '#8d6b4f', .3) + mount(610, 560, 260, 150, '#b99a7a') + path('M400,540 L800,540 L800,610 L400,610Z', '#c2a583') + thin(400, 0, 400, 600, INK, 5)
    + T(200, 580, 'Thar: hot sandy desert', 's') + T(600, 580, 'Ladakh: cold desert', 's') + T(200, 50, 'Thar', 't') + T(600, 50, 'Ladakh', 't'))
# term.16 coast
put(U, 'term.16', sky(300) + sun(650, 90, 34) + sea(0, 300, 330, 600) + waves(10, 320, 360, 4) + poly([(330, 300), (800, 300), (800, 600), (260, 600)], '#f2c660') + wl([(330, 300), (300, 380), (270, 600)], '#fff', 6) + palm(440, 330, 1.0) + palm(550, 320, 1.1) + palm(680, 325, 1.0)
    + wl(sine(260, 480, 90, 6, 40, 0, 4), '#fff', 5) + T(120, 570, 'sea', 't') + T(580, 520, 'beach', 's') + T(580, 560, 'coast', 't'))
# term.17 coastal plain cross-section
put(U, 'term.17', sky(330) + sea(0, 250, 230, 600) + waves(10, 220, 300, 2) + path('M230,330 L500,330 L500,420 L230,420Z', '#7ab648') + path('M230,420 L800,420 L800,600 L230,600Z', '#a9794a') + path('M500,420 Q540,300 620,200 Q700,140 800,120 L800,420Z', '#6b8a4a') + thin(230, 330, 230, 600, INK, 3) + thin(230, 330, 500, 330, '#4f9a2e', 6)
    + palm(300, 330, .7) + palm(400, 330, .6) + T(120, 220, 'sea', 't') + T(365, 460, 'coastal plain', 't') + T(650, 300, 'hills', 't'))
# term.19 backwater
bank = lambda side: ''.join(palm(x, 330 + (k % 2) * 12, .8 + (k % 3) * .1, 1 if side else -1) for k, x in enumerate((side and (40, 130, 215, 295) or (760, 680, 600, 520))))
boat = sc(path('M-110,0 L110,0 L85,36 L-85,36Z', '#8b5a2b') + path('M-80,0 Q0,-80 80,0Z', '#e6c27a') + thin(-80, 0, 80, 0, INK, 3), 400, 470, 1.0)
put(U, 'term.19', sky(300) + sea(0, 300, 800, 600, '#7bc8a4') + rect(0, 280, 280, 100, '#4f9a2e', 0) + rect(520, 280, 280, 100, '#4f9a2e', 0) + path('M0,300 L330,300 Q360,330 420,330 Q470,330 470,300 L800,300 L800,600 L0,600Z', '#7bc8a4')
    + path('M0,300 L300,300 L330,340 L0,600Z', '#4f9a2e') + path('M800,300 L500,300 L470,340 L800,600Z', '#4f9a2e') + bank(True) + bank(False)
    + sea(330, 150, 470, 300, '#4aa3df') + path('M300,296 Q400,270 500,296 L500,306 L300,306Z', '#f2d79a') + wl(sine(340, 240, 120, 4, 40, 0, 4), '#fff', 4) + waves(380, 440, 400, 1, '#e6f6ee') + boat + T(400, 580, 'backwater', 't') + T(400, 120, 'sea beyond the sand bar', 's'))
# term.20 island
put(U, 'term.20', sea(0, 0, 800, 600, '#2f7fc1') + waves(30, 250, 90, 2) + waves(560, 780, 520, 2) + waves(40, 220, 480, 1)
    + f'<circle cx="400" cy="300" r="270" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9" opacity=".7"/>'
    + '<ellipse class="o" cx="400" cy="320" rx="190" ry="70" fill="#f2d79a"/><ellipse class="o" cx="400" cy="308" rx="150" ry="50" fill="#7ab648"/>' + palm(350, 320, .8) + palm(420, 318, 1.0) + palm(470, 330, .7) + T(400, 60, 'island', 't') + T(400, 580, 'water on every side', 's'))
# term.21 archipelago from above
isl = ''.join(f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f2d79a" transform="rotate({r} {x} {y})"/><ellipse cx="{x}" cy="{y}" rx="{rx * .7:.0f}" ry="{ry * .7:.0f}" fill="#5fae4a" transform="rotate({r} {x} {y})"/>' for x, y, rx, ry, r in ((90, 450, 40, 26, 30), (190, 400, 30, 18, 10), (290, 350, 48, 24, 40), (400, 300, 36, 20, 20), (520, 240, 70, 34, 50), (620, 190, 34, 20, 30), (720, 120, 40, 22, 40), (280, 470, 24, 14, 0), (580, 330, 26, 16, 20)))
put(U, 'term.21', sea(0, 0, 800, 600, '#3a8fd0') + dashed([(90, 450), (190, 400), (290, 350), (400, 300), (520, 240), (620, 190), (720, 120)], '#fff', 3) + isl + T(400, 570, 'archipelago', 't') + T(400, 40, 'islands in a chain, seen from above', 's'))
# term.23 limestone
rr2 = random.Random(7)
shells = ''
for k in range(55):
    x, y = rr2.uniform(40, 360), rr2.uniform(50, 330)
    shells += g(f'<path d="M-9,5 Q-9,-8 0,-8 Q9,-8 9,2 Q9,8 0,6 Q-4,5 -3,0" fill="none" stroke="#a89878" stroke-width="2.5"/>', x, y, rr2.uniform(.8, 1.4), rr2.uniform(0, 360))
big = ''.join(snail(560 + dx, 300 + dy, 1.5) for dx, dy in ((-70, -70), (30, -85), (90, -10), (-80, 10), (-10, 20), (60, 85), (-50, 90)))
put(U, 'term.23', path('M30,90 L120,50 L370,60 L380,340 L40,350Z', '#ebe4d3') + shells.replace('transform="translate(', 'transform="translate(') + thin(300, 120, 440, 190, INK, 3) + thin(300, 320, 440, 420, INK, 3)
    + circ(580, 300, 150, '#ebe4d3') + big + T(200, 440, 'limestone', 't') + T(580, 500, 'shells packed in the stone', 's'))
# term.25 tsunami
put(U, 'term.25', sky() + sea(0, 380, 800, 600, '#2f7fc1') + poly([(330, 600), (800, 600), (800, 380), (560, 380)], '#f2d79a') + rect(560, 330, 240, 60, '#7ab648', 0)
    + path('M-10,600 L-10,300 Q60,60 220,120 Q330,170 340,300 Q320,330 330,380 L330,600Z', '#2f86c8') + path('M-10,300 Q60,60 220,120 Q300,150 320,210 Q250,150 200,200 Q150,260 100,330 L-10,330Z', '#e6f6fb')
    + ''.join(wl(sine(0, 330 + k * 40, 330, 8, 50, k, 4), '#fff', 4) for k in range(5)) + palm(640, 340, 1.0) + palm(730, 340, .9) + house(580, 345, 1.3) + house(780, 345, 1.1, '#fff0cf')
    + barrow(110, 70, 380, 130, BLUE, 28) + sc(poly([(0, 0), (60, 0), (30, -50)], '#fff') + thin(30, 0, 30, 70, INK, 5), 700, 430, 1.0).replace('#fff', '#2f86c8', 1) + T(400, 580, 'tsunami', 't'))
# term.26 earthquake cracked road
put(U, 'term.26', sky(240) + rect(-10, 240, 820, 370, '#6b6f7a', 0) + thin(0, 420, 800, 420, '#fff', 5).replace('stroke-linecap="round"', 'stroke-dasharray="26 22"')
    + '<path d="M210,600 L260,500 L220,430 L300,350 L270,290 L330,240" fill="none" stroke="#1f2440" stroke-width="16" stroke-linejoin="round"/>' + '<path d="M210,600 L260,500 L220,430 L300,350 L270,290 L330,240" fill="none" stroke="#2a2a30" stroke-width="9" stroke-linejoin="round"/>'
    + g(thin(0, 0, 0, -230, '#4a4f66', 14) + circ(0, -240, 24, '#ffd84a') + thin(0, -240, 30, -250, '#4a4f66', 8), 560, 400, 1, 14) + rect(-10, 240, 820, 20, '#a5cf86', 0)
    + ''.join(wl(sine(0, y, 90, 5, 30, 0, 4), '#e8593b', 5) for y in ()) + wl([(430, 150), (450, 165), (430, 180), (450, 195)], RED, 6) + wl([(690, 130), (710, 145), (690, 160), (710, 175)], RED, 6) + wl([(110, 330), (130, 345), (110, 360)], RED, 6)
    + T(400, 580, 'earthquake', 't'))
# term.28 plates colliding
put(U, 'term.28', sky(300) + rect(0, 300, 800, 300, '#a45a2a', 0) + path('M0,300 L390,300 L395,420 L0,420Z', '#c98a4b') + path('M410,300 L800,300 L800,420 L405,420Z', '#d9a85a')
    + path('M360,300 Q390,170 430,150 Q470,170 520,300Z', '#8f8f98') + poly([(400, 175), (430, 150), (460, 175), (430, 190)], '#fff') + path('M0,420 L395,420 L395,500 L0,500Z', '#e8788f').replace('class="o"', 'class="o" style="stroke-width:4"') + path('M405,420 L800,420 L800,500 L405,500Z', '#e8a0b0')
    + barrow(40, 360, 330, 360, ORG, 34) + barrow(770, 360, 480, 360, ORG, 34) + T(190, 270, 'India', 's').replace('class="s"', 'class="s"') + T(610, 270, 'Asia', 's')
    + T(190, 470, 'plate', 't') + T(610, 470, 'plate', 't') + T(400, 570, 'Himalaya: the crumple where they meet', 's'))
# term.29 fold mountain
bands = ['#e9b48e', '#c98a4b', '#e6c27a', '#a9794a', '#d9a85a']
fb = ''
for k in range(5):
    y = 300 + k * 50
    d = f'M60,{y + 90} Q200,{y + 90} 270,{y + 20} Q400,{y - 110 - (4 - k) * 20} 530,{y + 20} Q600,{y + 90} 740,{y + 90} L740,{y + 140} Q600,{y + 140} 530,{y + 70} Q400,{y - 60 - (4 - k) * 20} 270,{y + 70} Q200,{y + 140} 60,{y + 140}Z'
    fb += f'<path d="{d}" fill="{bands[k]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
put(U, 'term.29', sky() + sun(110, 80, 28) + fb + poly([(345, 252), (400, 212), (455, 252), (428, 264), (400, 252), (372, 266)], '#fff') + barrow(10, 440, 160, 440, ORG, 30) + barrow(790, 440, 640, 440, ORG, 30) + T(400, 585, 'fold mountain', 't'))
# term.32 Western Ghats
put(U, 'term.32', sky() + sea(0, 380, 230, 600) + waves(10, 220, 440, 3) + path('M230,420 Q320,230 420,200 Q500,130 600,170 Q700,110 800,140 L800,600 L260,600Z', '#3f6b3a')
    + ''.join(thin(330 + k * 40, 380 - k * 12 + 60 - 4 * 0, 800, 380 - k * 12 + 60 - 4 * 0, '#5f9a4a', 4) for k in range(0)) + ''.join(path(f'M{x},{y} L{x + 70},{y} L{x + 70},{y - 28}', 'none', 5, '#7ab648') for x, y in ((420, 300), (480, 260), (540, 220), (600, 190), (360, 360), (300, 410)))
    + path('M230,420 L330,420 L330,600 L230,600Z', '#7ab648') + palm(260, 520, .7) + palm(310, 530, .6) + T(120, 580, 'Arabian Sea', 's') + T(600, 330, 'Western Ghats', 't') + T(600, 365, 'hillside steps', 's').replace('hillside steps', 'terraced slopes'))
# term.33 monsoon
put(U, 'term.33', '<rect width="800" height="600" fill="#9db5c4"/>' + sea(0, 420, 300, 600, '#2f7fc1') + waves(10, 290, 470, 3) + rect(300, 420, 500, 180, '#5fa83a', 0)
    + ''.join(cloud(x, y, s, '#6f7f8f') for x, y, s in ((120, 140, 1.4), (300, 100, 1.6), (500, 150, 1.5), (680, 110, 1.3))) + ''.join(thin(380 + k * 38, 230 + (k % 3) * 12, 350 + k * 38, 330 + (k % 3) * 12, '#2f86c8', 4) for k in range(11))
    + palm(450, 440, 1.0) + palm(560, 445, .9) + palm(680, 440, 1.0) + barrow(30, 330, 280, 300, BLUE, 28) + T(150, 380, 'wind from the sea', 's').replace('y="380"', 'y="395"') + T(400, 580, 'monsoon', 't'))
# term.34 rain shadow
put(U, 'term.34', sky() + rect(-10, 500, 410, 110, '#5fa83a', 0) + rect(400, 500, 410, 110, '#c9a06a', 0) + mount(400, 500, 440, 330, '#7a8f6a') + path('M400,170 L620,500 L400,500Z', '#b08a5a')
    + poly([(360, 220), (400, 170), (440, 220), (418, 232), (400, 220), (380, 235)], '#fff') + cloud(120, 200, 1.1, '#fff') + cloud(280, 280, .9, '#d8e4ee') + barrow(30, 120, 250, 150, BLUE, 24)
    + ''.join(thin(80 + k * 36, 260 + (k % 2) * 16, 70 + k * 36, 320 + (k % 2) * 16, '#2f86c8', 4) for k in range(6)) + ''.join(tree(60 + k * 80, 530, .5) for k in range(4)) + T(150, 585, 'rain', 't') + T(620, 585, 'rain shadow', 't') + T(130, 80, 'wind and clouds', 's'))
# term.35 / term.36 Earth wedge
def qsec(cx, cy, r, f, w=4):
    return f'<path d="M{cx},{cy} L{cx},{cy - r} A{r},{r} 0 0 1 {cx + r},{cy}Z" fill="{f}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
def earth_cut(cx, cy, R, crust=16):
    b = circ(cx, cy, R, '#4aa3df') + f'<path d="M{cx - 150},{cy - 80} q30,-40 80,-20 q20,40 -10,70 q-50,10 -70,-50Z M{cx - 120},{cy + 60} q50,-30 90,10 q-10,60 -70,60 q-30,-30 -20,-70Z M{cx + 60},{cy + 90} q50,-20 80,20 q-20,50 -70,40Z" fill="#7ab648" stroke="{INK}" stroke-width="3"/>'
    b += qsec(cx, cy, R + 2, CREAM, 0) + qsec(cx, cy, R, '#8b5a3a') + qsec(cx, cy, R - crust, '#f28c28', 3) + qsec(cx, cy, R * .5, '#ffd84a', 3)
    return b + f'<path d="M{cx},{cy - R} A{R},{R} 0 1 0 {cx + R},{cy}" fill="none" stroke="{INK}" stroke-width="5"/>'
def cut_pt(cx, cy, R, deg): a = math.radians(deg); return cx + R * math.cos(a), cy - R * math.sin(a)
put(U, 'term.35', earth_cut(250, 330, 220, 10) + '<clipPath id="mg"><circle cx="620" cy="220" r="130"/></clipPath>'
    + '<g clip-path="url(#mg)"><rect x="480" y="80" width="280" height="280" fill="#f28c28"/><rect x="480" y="150" width="280" height="30" fill="#8b5a3a"/><rect x="480" y="80" width="280" height="70" fill="#cfe9f7"/></g>' + circ(620, 220, 130, 'none')
    + thin(*cut_pt(250, 330, 220, 45), 560, 100, INK, 3) + thin(*cut_pt(250, 330, 220, 40), 560, 330, INK, 3)
    + T(620, 70, 'crust', 't') + thin(620, 80, 620, 150, INK, 3) + T(620, 380, 'zoomed in: still a thin skin', 's') + T(250, 585, 'crust: thin compared with the whole Earth', 's'))
mantle_arcs = ''.join(carr(f'M{cut_pt(250, 330, r, a0)[0]:.0f},{cut_pt(250, 330, r, a0)[1]:.0f} A{r},{r} 0 0 {sw} {cut_pt(250, 330, r, a1)[0]:.0f},{cut_pt(250, 330, r, a1)[1]:.0f}', INK, 3) for r, a0, a1, sw in ((172, 85, 55, 1), (132, 55, 85, 0), (172, 35, 8, 1), (132, 8, 35, 0)))
put(U, 'term.36', earth_cut(250, 330, 220, 22) + mantle_arcs + T(500, 150, 'crust', 't') + thin(500, 165, *cut_pt(250, 330, 214, 38), INK, 3) + T(560, 300, 'mantle', 't') + thin(555, 280, *cut_pt(250, 330, 160, 30), INK, 3)
    + T(430, 380, 'core', 't') + thin(420, 360, *cut_pt(250, 330, 80, 20), INK, 3) + T(610, 440, 'the mantle flows, very slowly', 's') + T(250, 585, 'cut-away of the Earth', 's'))
# term.37 spoons in a bowl of water
bowl = '<path class="o" d="M110,230 L690,230 Q690,520 400,520 Q110,520 110,230Z" fill="#cfe9f7"/>'
put(U, 'term.37', sky() + bowl + '<path d="M118,260 L682,260 Q678,500 400,512 Q122,500 118,260Z" fill="#7cc4ee" opacity=".85"/>' + wl(sine(118, 260, 564, 5, 50, 0, 4), '#fff', 4)
    + g(el(0, 0, 36, 22, STEEL) + rect(30, -7, 150, 14, STEEL, 7), 340, 470, 1, -4) + g(el(0, 0, 36, 22, '#c9944f') + rect(30, -7, 150, 14, '#c9944f', 7), 470, 262, 1, 4)
    + arr(250, 330, 250, 420, INK, 5) + T(160, 560, 'steel: sinks', 't').replace('x="160"', 'x="230"') + T(580, 560, 'wood: floats', 't').replace('x="580"', 'x="560"') + T(400, 150, 'steel spoon', 's').replace('steel spoon', 'wooden spoon').replace('x="400"', 'x="560"').replace('y="150"', 'y="190"'))
# term.38 two blocks floating
put(U, 'term.38', '<rect width="800" height="600" fill="#e8f4fb"/>' + sea(120, 250, 680, 560, '#7cc4ee') + wl(sine(120, 250, 560, 4, 50, 0, 4), '#fff', 4)
    + rect(240, 130, 110, 330, '#c9944f', 6) + rect(480, 190, 70, 190, '#c9944f', 6) + sea(240, 250, 350, 460, '#7cc4ee').replace('<rect', '<rect opacity=".35"') + sea(480, 250, 550, 380, '#7cc4ee').replace('<rect', '<rect opacity=".35"')
    + '<path class="o" d="M120,240 L120,560 Q120,575 140,575 L660,575 Q680,575 680,560 L680,240" fill="none" stroke-width="6"/>'
    + dashed([(100, 250), (700, 250)], '#2f86c8', 4) + T(615, 235, 'water level', 's') + T(295, 100, 'tall block', 's') + T(515, 165, 'thin block', 's')
    + thin(215, 250, 215, 130, GREEN, 4) + thin(215, 250, 215, 460, RED, 4))
# term.39 weathering: peepal in a wall
stones = ''.join(rect(30 + (k % 5) * 150 - (75 if (k // 5) % 2 else 0), 60 + (k // 5) * 90, 148, 88, ['#b5a58a', '#a89878', '#c4b698'][(k * 5 + k // 5) % 3], 6) for k in range(25))
put(U, 'term.39', '<rect width="800" height="600" fill="#cfe9f7"/>' + sc(stones, 0, 0, 1).replace('', '') + '<clipPath id="wl"><rect x="0" y="40" width="800" height="400"/></clipPath>'
    + path('M390,70 L410,150 L380,230 L410,310 L395,400 L440,400 L450,310 L425,230 L455,150 L430,70Z', '#3a2a1a')
    + f'<path d="M420,70 Q425,150 415,230 Q405,310 420,400" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M420,70 Q425,150 415,230 Q405,310 420,400" fill="none" stroke="#8b5a2b" stroke-width="8" stroke-linecap="round"/>'
    + f'<path d="M420,150 Q380,160 360,200 M420,230 Q460,240 480,280 M418,300 Q380,320 360,360" fill="none" stroke="#8b5a2b" stroke-width="6" stroke-linecap="round"/>'
    + rect(-10, 440, 820, 170, '#7ab648', 0) + ''.join(poly(pts, '#a89878') for pts in (((300, 520), (340, 495), (370, 530), (330, 548)), ((470, 500), (520, 485), (540, 520), (490, 535)), ((560, 560), (600, 540), (630, 570), (590, 585))))
    + g(el(0, 0, 60, 26, '#5fae4a', -20) + el(50, -34, 50, 22, '#5fae4a', 30) + el(-46, -40, 46, 20, '#5fae4a', -50), 420, 135) + T(400, 36, 'weathering: roots slowly widen the crack', 's') + T(130, 580, 'broken pieces', 's'))
# term.40 erosion
put(U, 'term.40', sky() + path('M0,200 Q200,150 400,230 Q600,300 800,420 L800,600 L0,600Z', '#c9a06a') + ''.join(wl([(120 + k * 90, 200 + k * 18 - 20), (140 + k * 90, 300), (110 + k * 90, 400), (150 + k * 90, 520)], '#8a5a32', 14) for k in range(5))
    + path('M0,520 Q300,500 560,560 L800,580 L800,600 L0,600Z', '#7cc4ee') + ''.join(g(thin(0, 0, -14, 28, '#7a5230', 4) + thin(0, 0, 10, 30, '#7a5230', 4) + thin(0, 0, 0, 34, '#7a5230', 4) + ''.join(el(dx, dy, 18, 9, '#5fae4a', r) for dx, dy, r in ((-12, -10, 20), (12, -14, -20), (0, -24, 80))), x, y) for x, y in ((650, 400), (720, 430), (60, 360)))
    + ''.join(arr(180 + k * 70, 330 + k * 12, 200 + k * 70, 380 + k * 12, '#8a5a32', 4) for k in range(0)) + T(400, 580, 'erosion: soil carried downhill', 't').replace('class="t"', 'class="t" style="font-size:22px"'))
# term.41 deposition
put(U, 'term.41', sky(280) + path('M0,160 L260,300 L800,300 L800,600 L0,600Z', '#a9794a') + path('M0,140 L270,285 L800,285 L800,305 L260,305 L0,170Z', '#7cc4ee')
    + wl([(0, 150), (260, 290), (420, 290), (620, 290)], '#7cc4ee', 26) + path('M420,300 Q560,300 740,420 Q760,470 700,520 Q560,540 420,310Z', '#8a5a32') + barrow(40, 90, 200, 180, BLUE, 22) + arr(300, 270, 400, 270, INK, 3) + arr(450, 270, 520, 270, INK, 2)
    + T(110, 70, 'fast and steep', 's') + T(560, 250, 'slowing on flat land', 's') + T(580, 500, 'silt settles', 's') + T(400, 585, 'deposition', 't'))
# term.44 ocean trench
put(U, 'term.44', sky(150) + '<rect y="150" width="800" height="450" fill="#7cc4ee"/>' + '<rect y="250" width="800" height="350" fill="#3a8fd0"/>' + '<rect y="380" width="800" height="220" fill="#1f5a98"/>' + '<rect y="480" width="800" height="120" fill="#10305a"/>'
    + wl(sine(0, 150, 800, 5, 60, 0, 4), '#fff', 4) + path('M0,420 L280,420 L330,430 L370,560 L390,600 L430,600 L450,560 L490,430 L540,420 L800,420 L800,610 L0,610Z', '#8b6b4a')
    + thin(410, 160, 410, 590, '#fff', 3).replace('stroke-linecap="round"', 'stroke-dasharray="3 12"') + T(150, 110, 'surface', 's') + T(150, 300, 'sea', 't') + T(590, 520, 'trench', 't') + thin(560, 500, 480, 540, INK, 3) + T(660, 450, 'sea floor', 's').replace('class="s"', 'class="s"'))
# term.46 surveying instrument on a hill
def theodolite():
    return (thin(-40, 90, 0, 0, '#6b4a3a', 10) + thin(40, 90, 0, 0, '#6b4a3a', 10) + thin(0, 100, 0, 0, '#6b4a3a', 10)
            + rect(-18, -20, 36, 24, '#4a4f66', 4) + rect(-10, -64, 20, 46, '#8f8f98', 3) + g(rect(-40, -8, 80, 16, '#4a4f66', 6) + circ(40, 0, 10, '#c9ced8'), 0, -40, 1, -14))
put(U, 'term.46', sky() + mount(600, 400, 300, 270, '#8f8f98', .3) + mount(480, 400, 220, 120, '#a0a0aa') + path('M0,520 Q200,420 420,470 Q600,500 800,450 L800,600 L0,600Z', '#7ab648') + sc(theodolite(), 220, 430, 1.4)
    + dashed([(255, 355), (590, 190)], RED, 3) + thin(255, 355, 450, 355, INK, 2).replace('stroke-linecap="round"', 'stroke-dasharray="6 6"') + wl([(350, 355), (345, 335), (330, 320)], INK, 3) + T(400, 340, 'angle', 's') + T(160, 580, 'surveying instrument on a tripod', 's', 'start') + T(400, 50, 'survey', 't'))
# term.48 crater from above
put(U, 'term.48', '<rect width="800" height="600" fill="#c9a06a"/>' + circ(400, 310, 270, '#a9794a') + circ(400, 310, 225, '#c9a06a') + circ(400, 310, 170, '#8b6a46') + circ(400, 310, 130, '#7bc8a4')
    + ''.join(g(poly([(-14, 10), (-9, -12), (8, -14), (16, 6), (2, 14)], '#8f8f98'), 400 + 250 * math.cos(math.radians(a)), 310 + 250 * math.sin(math.radians(a)), 1.2, a) for a in range(0, 360, 24))
    + wl(sine(300, 300, 200, 4, 40, 0, 4), '#fff', 4) + wl(sine(310, 330, 180, 4, 40, 1, 4), '#fff', 4) + tree(660, 120, .6) + T(660, 160, 'tree for size', 's') + T(400, 585, 'crater', 't') + T(400, 310, 'lake', 't').replace('<text', '<text opacity="0"'))
# term.51 asteroid
rr3 = random.Random(5)
stars_ = ''.join(circ(rr3.uniform(10, 790), rr3.uniform(10, 590), rr3.choice((2, 3)), '#fff').replace('class="o"', 'style="stroke:none"') for _ in range(60))
ast = '<path class="o" d="M-90,-10 Q-80,-60 -30,-70 Q30,-80 70,-50 Q100,-10 80,35 Q50,70 -10,70 Q-70,65 -90,-10Z" fill="#8f8f98"/>' + ''.join(el(x, y, r, r * .7, '#6b6f7a').replace('class="o"', 'style="stroke:#1f2440;stroke-width:3;fill:#6b6f7a"') for x, y, r in ((-40, -20, 20), (30, -35, 14), (30, 25, 24), (-30, 40, 12), (60, 0, 9)))
put(U, 'term.51', '<rect width="800" height="600" fill="#0b1230"/>' + stars_ + '<circle cx="-40" cy="300" r="140" fill="#ffd84a"/>' + f'<ellipse cx="-40" cy="300" rx="560" ry="260" fill="none" stroke="#fff6e0" stroke-width="3" stroke-dasharray="10 9"/>'
    + sc(ast, 520, 300, 1.2) + T(520, 440, 'asteroid', 't').replace('class="t"', 'class="t"') + T(90, 200, 'Sun', 't') + T(400, 560, 'a dotted orbit round the Sun', 's'))
# term.52 tides, side view
def tidepanel(x0, wy):
    xw = (520 - wy) / .45
    return (f'<g transform="translate({x0} 0)">' + sky(600).replace('width="800"', 'width="400"') + '<path d="M0,520 L400,340 L400,600 L0,600Z" fill="#f2d79a" stroke="#1f2440" stroke-width="4"/>'
            + f'<path d="M0,{wy} L{xw:.0f},{wy} L0,520Z" fill="#4aa3df"/>' + wl(sine(0, wy, xw, 3, 40, 0, 4), '#fff', 3) + palm(330, 368, .8) + palm(375, 355, .7) + rect(28, 250, 22, 255, '#8b5a2b', 3)
            + ''.join(thin(28, y, 50, y, INK, 3) for y in range(280, 500, 40)) + thin(18, wy, 60, wy, RED, 6) + '</g>')
put(U, 'term.52', tidepanel(0, 480) + tidepanel(400, 380) + thin(400, 0, 400, 600, INK, 5) + T(200, 90, 'low tide', 't') + T(600, 90, 'high tide', 't') + T(200, 130, 'sea far off', 's') + T(600, 130, 'water near the palms', 's') + T(110, 300, 'post', 's') + T(510, 300, 'red mark: water level', 's', 'start'))
# ---------------- sci.planet-earth.maps-and-directions.L4 ----------------
U = 'sci.planet-earth.maps-and-directions.L4'
put(U, 'term.8', sky(280) + rect(-10, 280, 820, 330, '#7ab648', 0) + mount(650, 280, 240, 130, '#7a8fb0') + mount(560, 280, 160, 80, '#8aa0c0')
    + thin(190, 540, 520, 540, '#4a4f66', 3) + ''.join(thin(190 + k * 24, 534, 190 + k * 24, 546, INK, 3) for k in range(14)) + rect(517, 520, 6, 40, '#c8553d', 1)
    + sc(theodolite(), 190, 430, 1.3) + dashed([(205, 385), (600, 265)], RED, 3) + dashed([(205, 385), (520, 535)], BLUE, 3)
    + T(350, 585, 'baseline: a measured chain on level ground', 's') + T(560, 235, 'far hill', 's') + T(400, 50, 'baseline', 't'))
# story.0 ferry stuck on a mud bar (no people)
def ferry(x, y, s=1): return sc(path('M-140,0 L140,0 L110,50 L-110,50Z', '#2f86c8') + rect(-100, -50, 200, 50, '#f4eedd', 4) + ''.join(rect(-85 + k * 40, -38, 26, 22, '#bfe3f5', 3) for k in range(5)) + rect(-110, -56, 220, 10, '#e8593b', 3) + thin(0, -56, 0, -90, INK, 5), x, y, s)
put(U, 'story.0', sky(330) + sea(0, 330, 800, 600, '#7bc8a4') + rect(-10, 300, 820, 40, '#5fa83a', 0) + ''.join(tree(40 + k * 130, 320, .45) for k in range(7)) + path('M180,500 Q400,450 640,500 Q700,540 400,560 Q150,560 180,500Z', '#8a5a32') + ferry(400, 470, 1.2) + wl(sine(0, 520, 800, 4, 50, 0, 4), '#e6f6ee', 3)
    + T(400, 585, 'a ferry resting softly on a mud bar', 's') + T(400, 50, 'shallow lake, Kuttanad', 't'))
# story.2 chart on a jetty (no people)
put(U, 'story.2', sky(260) + sea(0, 300, 800, 600, '#7bc8a4') + rect(60, 280, 680, 60, '#a9794a', 4) + ''.join(thin(100 + k * 90, 340, 100 + k * 90, 420, '#6b4a3a', 10) for k in range(8))
    + path('M150,262 L650,262 L690,282 L110,282Z', '#fffdf5') + ''.join(thin(190 + k * 60, 266, 170 + k * 60, 280, '#2f86c8', 2) for k in range(8)) + wl([(200, 270), (320, 276), (450, 268), (600, 274)], '#8a5a32', 3)
    + g(el(0, 0, 22, 14, '#8f8f98'), 150, 268, 1, 0) + g(el(0, 0, 22, 14, '#8f8f98'), 650, 268, 1, 0) + thin(740, 150, 760, 330, '#c9a06a', 8) + T(400, 190, 'a long paper chart held flat by two stones', 's') + T(400, 560, 'jetty over the lake', 's'))
# story.3 weighted rope lowered from a boat (no people)
put(U, 'story.3', sky(240) + sea(0, 240, 800, 600, '#5fb89a') + wl(sine(0, 240, 800, 4, 60, 0, 4), '#fff', 4) + sc(path('M-110,0 L110,0 L80,40 L-80,40Z', '#c9a06a') + thin(-100, 0, 100, 0, INK, 3), 300, 230, 1.3)
    + thin(330, 250, 330, 500, INK, 4) + ''.join(circ(330, 300 + k * 40, 6, '#e8593b') for k in range(5)) + g(el(0, 0, 18, 14, '#8f8f98'), 330, 510) + T(520, 330, 'knots every arm’s length', 's') + T(520, 520, 'smooth stone on the end', 's') + T(400, 585, 'lowering the rope to find the depth', 's'))
# story.4 squared-paper map with numbers and ring
mp_ = rect(60, 60, 480, 480, '#fffdf5', 4) + ''.join(thin(60 + k * 40, 60, 60 + k * 40, 540, '#9ec5e8', 2) + thin(60, 60 + k * 40, 540, 60 + k * 40, '#9ec5e8', 2) for k in range(13))
vals = (6, 5, 3, 2, 2, 2, 2, 4)
nm = ''.join(T(97 + k * 57, 312, str(v), 't') for k, v in enumerate(vals))
lake = path('M80,130 Q200,90 330,130 Q480,160 500,260 Q510,400 380,470 Q220,500 120,420 Q50,300 80,130Z', '#cfe9f7').replace('class="o"', 'class="o" style="stroke-dasharray:8 7;stroke-width:3"')
put(U, 'story.4', '<rect width="800" height="600" fill="#e6c796"/>' + mp_ + lake + nm + f'<rect x="{97 + 3 * 57 - 30}" y="270" width="{3 * 57 + 60}" height="62" rx="30" fill="none" stroke="{RED}" stroke-width="6"/>'
    + sc(path('M-60,0 L60,0 L40,36 L-40,36Z', '#c9a06a') + thin(0, 0, 0, -70, INK, 4) + poly([(0, -70), (34, -50), (0, -36)], '#fff'), 670, 200, 1.2) + T(670, 300, 'a boat on the lake', 's') + T(300, 575, 'ring: the smallest numbers, the shallowest water', 's'))
put(U, 'story.5', sky(300) + sea(0, 300, 800, 600, '#7bc8a4') + path('M180,430 Q400,380 640,430 Q700,480 400,500 Q150,500 180,430Z', '#8a5a32') + wl(sine(0, 330, 800, 4, 60, 0, 4), '#e6f6ee', 3)
    + ''.join(thin(x, y, x, y - 120, '#a9794a', 8) + poly([(x, y - 120), (x + 40, y - 105), (x, y - 88)], '#e8593b') for x, y in ((110, 420), (170, 400), (700, 400), (750, 420), (140, 500), (730, 500)))
    + ferry(430, 330, .8) + T(400, 580, 'red cloths on bamboo poles mark the safe way round', 's') + T(400, 50, 'a safe way round the mud bar', 't'))

# ---------------- sci.planet-earth.rocks.L4 ----------------
U = 'sci.planet-earth.rocks.L4'
def grains(cx, cy, r, seed, pal, size=40, jit=.28, clip='gc'):
    rr_ = random.Random(seed); b = f'<clipPath id="{clip}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#{clip})">'
    for i in range(-int(r / size) - 2, int(r / size) + 3):
        for j in range(-int(r / (size * .85)) - 2, int(r / (size * .85)) + 3):
            x = cx + i * size + (size / 2 if j % 2 else 0); y = cy + j * size * .85; n = rr_.choice((5, 6, 7)); a0 = rr_.uniform(0, 6.28)
            pts = [(x + size * .62 * (1 + rr_.uniform(-jit, jit)) * math.cos(a0 + 6.283 * k / n), y + size * .62 * (1 + rr_.uniform(-jit, jit)) * math.sin(a0 + 6.283 * k / n)) for k in range(n)]
            b += poly(pts, rr_.choice(pal)).replace('class="o"', 'style="stroke:#1f2440;stroke-width:2.5;stroke-linejoin:round"')
    return b + '</g>' + circ(cx, cy, r, 'none').replace('fill="none"', f'fill="none" stroke="{INK}" stroke-width="5"')
def stone(x, y, s, f, spots=()):
    b = path('M-110,20 Q-120,-40 -50,-70 Q30,-90 100,-50 Q130,0 100,50 Q40,80 -50,70 Q-100,60 -110,20Z', f) + ''.join(circ(dx, dy, r, c).replace('class="o"', 'style="stroke:none"') for dx, dy, r, c in spots)
    return sc(b, x, y, s)
GR_SP = [(-60, -30, 6, INK), (-20, 10, 7, '#f4a6b8'), (30, -35, 6, INK), (50, 20, 8, '#f4a6b8'), (-70, 25, 5, '#fff'), (0, -50, 5, '#f4a6b8'), (70, -10, 5, INK), (-30, 45, 6, INK), (20, 50, 5, '#fff'), (-90, -5, 5, '#f4a6b8')]
GRAN = ['#d9dde4', '#f4a6b8', '#2a2f45', '#f1d0d8', '#e8ecf2']
put(U, 'term.0', '<rect width="800" height="600" fill="#e8dcc2"/>' + stone(230, 330, 1.5, '#b6b8c0', GR_SP) + thin(370, 250, 520, 160, INK, 3) + thin(350, 420, 520, 440, INK, 3) + grains(600, 300, 170, 3, GRAN, 46) + T(230, 520, 'granite', 't') + T(600, 520, 'grains', 't') + T(600, 560, 'black, pink and clear crystals', 's'))
put(U, 'term.1', '<rect width="800" height="600" fill="#e8dcc2"/>' + cube(80, 250, 80, '#f4f6fa') + T(150, 420, 'a grain of salt', 's') + thin(210, 250, 500, 200, INK, 3) + thin(210, 330, 500, 380, INK, 3)
    + circ(630, 290, 150, '#fff') + lat + balls + T(630, 500, 'mineral', 't') + T(630, 535, 'neat rows, the same all through', 's'))
put(U, 'term.3', '<rect width="800" height="600" fill="#e8dcc2"/>' + grains(540, 300, 200, 8, ['#d9eaf2', '#d9eaf2', '#f4a6b8', '#f4a6b8', '#2a2f45'], 44, .3, 'g3')
    + legend(40, 220, '#d9eaf2', 'quartz: grey, glassy') + legend(40, 290, '#f4a6b8', 'feldspar: pink') + legend(40, 360, '#2a2f45', 'mica: black flakes') + T(400, 40, 'the grains of granite', 't').replace('y="40"', 'y="45"') + T(400, 560, 'grains', 't'))
# term.5 molten to granite
pk = 'M250,230 Q250,130 150,150 Q60,180 80,260 Q110,330 220,310 Q250,290 250,230Z'
put(U, 'term.5', rect(20, 80, 360, 400, '#8b6b4a', 8) + rect(420, 80, 360, 400, '#8b6b4a', 8) + path('M130,300 Q110,220 170,190 Q260,170 290,250 Q300,340 210,360 Q150,360 130,300Z', '#ff6a3a') + path('M170,300 Q160,250 200,230 Q250,225 260,270 Q250,320 200,330Z', '#ffb347')
    + path('M530,300 Q510,220 570,190 Q660,170 690,250 Q700,340 610,360 Q550,360 530,300Z', '#b6b8c0') + ''.join(circ(x, y, 6, c).replace('class="o"', 'style="stroke:none"') for x, y, c in ((560, 240, INK), (600, 290, '#f4a6b8'), (640, 230, INK), (660, 300, '#f4a6b8'), (580, 330, '#fff'), (620, 260, '#fff'), (545, 290, '#f4a6b8')))
    + barrow(340, 270, 450, 270, ORG, 22) + T(200, 130, 'molten rock', 's') + T(600, 130, 'cooled: speckled grey stone', 's') + T(400, 560, 'igneous rock', 't') + T(200, 520, 'underground, hot', 's') + T(600, 520, 'underground, slowly cooled', 's').replace('slowly cooled', 'cooled'))
# term.6 volcano cross-section
put(U, 'term.6', sky(330) + path('M0,330 L260,330 L340,120 L460,120 L540,330 L800,330 L800,600 L0,600Z', '#8b6b4a') + path('M340,120 L350,95 L450,95 L460,120 L430,135 L370,135Z', '#6b4a3a') + path('M378,135 L422,135 L430,420 L370,420Z', '#ff6a3a') + path('M280,420 Q400,360 520,420 Q560,480 480,540 Q400,580 320,540 Q240,480 280,420Z', '#ff6a3a') + path('M330,450 Q400,420 470,450 Q480,500 400,520 Q340,510 330,450Z', '#ffb347')
    + ''.join(arr(400, y + 40, 400, y, ORG, 6) for y in (180, 260, 340)) + wl([(370, 105), (350, 60), (380, 20)], '#8f8f98', 16) + wl([(430, 105), (460, 60), (440, 20)], '#8f8f98', 16) + T(650, 230, 'magma rises', 's') + thin(560, 240, 430, 280, INK, 2) + T(400, 590, 'magma', 't').replace('<text', '<text fill="#fff"'))
# term.9 basalt Deccan
steps_ = ''.join(rect(60 + k * 8, 330 - k * 54, 680 - k * 16, 54, ['#4a4f66', '#3a3f56'][k % 2], 0) for k in range(4))
put(U, 'term.9', sky(400, '#f6e3b8') + sun(120, 90, 34) + rect(-10, 400, 820, 210, '#c9a06a', 0) + path('M-10,390 L110,330 L690,330 L810,390 L810,410 L-10,410Z', '#4a4f66') + path('M110,330 L190,276 L610,276 L690,330Z', '#3a3f56') + path('M190,276 L260,222 L540,222 L610,276Z', '#4a4f66')
    + ''.join(thin(x0, y, x1, y, '#8f8f98', 2) for x0, x1, y in ((-10, 810, 395), (130, 670, 345), (200, 600, 290), (270, 530, 236))) + circ(620, 440, 105, '#fff') + grains(620, 440, 100, 12, ['#4a4f66', '#2a2f45', '#5a5f76', '#3a3f56'], 18, .25, 'g9')
    + thin(550, 360, 560, 345, INK, 3) + T(240, 480, 'basalt', 't') + T(240, 515, 'flat-topped hills of black stone', 's') + T(620, 575, 'tiny, fine crystals', 's'))
# term.10 river carrying sediment
put(U, 'term.10', sky(250) + rect(0, 250, 800, 350, '#7cc4ee', 0) + path('M-10,250 L330,250 L330,420 L-10,420Z', '#c9a06a') + path('M-10,300 Q200,280 330,330 L330,350 Q200,320 -10,340Z', '#8a6a4a') + sea(330, 250, 800, 600, '#5fb0e0')
    + path('M330,300 Q520,300 700,430 Q760,520 600,560 Q460,570 330,360Z', '#a8845a').replace('class="o"', 'class="o" style="opacity:.8"') + ''.join(circ(x, y, 7, c).replace('class="o"', 'style="stroke:#1f2440;stroke-width:2"') for x, y, c in ((60, 310, '#f2d79a'), (130, 322, '#8a5a32'), (200, 318, '#e6c27a'), (260, 335, '#f2d79a'), (95, 330, '#fff0cf')))
    + ''.join(arr(40 + k * 100, 300 + k * 6, 110 + k * 100, 304 + k * 6, INK, 4) for k in range(3)) + ''.join(arr(480 + k * 70, 400 + k * 40, 500 + k * 70, 440 + k * 40, '#6b4a2a', 3) for k in range(0)) + T(150, 230, 'river', 't').replace('y="230"', 'y="215"') + T(560, 280, 'sea', 't') + T(530, 500, 'sediment settles', 's') + T(150, 460, 'sand, mud, shells', 's') + T(400, 585, 'sediment', 't').replace('class="t"', 'class="t"'))
# term.11 sediment to sedimentary rock
put(U, 'term.11', rect(60, 60, 680, 220, '#f6ecd5', 10) + ''.join(circ(100 + (k * 47) % 600 + (k % 3) * 10, 100 + ((k * 31) % 150), 12, ['#d9a85a', '#c98a4b', '#e6c27a'][k % 3]) for k in range(26)) + ''.join(arr(130 + k * 130, 85, 130 + k * 130, 135, INK, 5) for k in range(5)) + T(400, 40, 'loose grains, pressed from above', 's')
    + barrow(400, 300, 400, 370, ORG, 34) + ''.join(rect(60, 400 + k * 38, 680, 38, ['#e6c27a', '#c98a4b', '#e9b48e', '#a9794a'][k % 4], 0) for k in range(4)) + rect(60, 400, 680, 152, 'none', 6) + T(400, 580, 'sedimentary rock: banded, solid', 't'))
# term.12 road cutting
put(U, 'term.12', sky(120) + rect(-10, 120, 820, 480, '#7ab648', 0) + ''.join(poly([(0, y0), (800, y0 - 10), (800, y0 + h - 10), (0, y0 + h)], c) for y0, h, c in ((200, 70, '#c8553d'), (270, 55, '#f2e6c9'), (325, 80, '#a9794a'), (405, 55, '#e6c27a'), (460, 50, '#c8553d'))) + rect(-10, 510, 820, 100, '#6b6f7a', 0) + thin(0, 560, 800, 560, '#fff', 4).replace('stroke-linecap="round"', 'stroke-dasharray="26 20"')
    + barrow(150, 300, 360, 300, '#fff', 20) + T(500, 305, 'one layer', 't') + T(400, 60, 'road cut through a hill', 's') + T(130, 160, 'layers', 't'))
# term.13 grains and cement
gr_ = ''
rr4 = random.Random(2)
for i in range(5):
    for j in range(4):
        gr_ += circ(130 + i * 120 + (60 if j % 2 else 0) + rr4.uniform(-8, 8), 130 + j * 105 + rr4.uniform(-8, 8), 50 + rr4.uniform(-5, 5), ['#d9a85a', '#c98a4b', '#e6c27a'][(i + j) % 3])
put(U, 'term.13', rect(40, 70, 720, 470, '#f6f0e0', 10) + gr_ + thin(400, 560, 400, 560, INK, 1) + T(620, 580, 'grain', 's') + T(220, 580, 'cement', 's') + arr(560, 560, 530, 430, INK, 3).replace('x1="560"', 'x1="590"') + arr(250, 560, 300, 445, INK, 3) + T(400, 40, 'sand grains glued by fine cement', 's'))
# term.14 sandstone wall (Hawa Mahal-like arch)
put(U, 'term.14', sky() + rect(30, 150, 440, 400, '#d9715a', 6) + ''.join(thin(30, 150 + k * 50, 470, 150 + k * 50, '#a84a38', 3) for k in range(1, 8)) + path('M150,550 L150,330 Q150,220 250,220 Q350,220 350,330 L350,550Z', '#8b3a2a') + path('M170,550 L170,335 Q170,240 250,240 Q330,240 330,335 L330,550Z', '#f2d79a')
    + ''.join(rect(60 + k * 90, 170, 50, 36, '#f4a6b8', 12) for k in range(5) if k != 2) + rect(60, 170, 0, 0, 'none', 0) + circ(640, 250, 130, '#fff') + grains(640, 250, 125, 4, ['#d9715a', '#e8917a', '#c8553d', '#f2b09a'], 24, .25, 'g14') + thin(470, 280, 520, 270, INK, 3) + T(250, 585, 'red sandstone', 't') + T(640, 420, 'sand grains stuck together', 's') + T(640, 395, 'close up', 's'))
# term.15 limestone hill with shells
shl = lambda x, y, s=1, r=0: g('<path d="M-24,12 Q-24,-20 0,-20 Q26,-20 26,0 Q26,18 0,16 Q-12,14 -8,0 Q-6,-8 2,-6" fill="#fffdf5" stroke="#1f2440" stroke-width="3.5" stroke-linecap="round"/>', x, y, s, r)
put(U, 'term.15', sky() + path('M0,520 Q150,200 340,170 Q480,160 560,520Z', '#f2ede0') + ''.join(shl(x, y, .9, r) for x, y, r in ((200, 380, 20), (300, 300, 100), (260, 450, 200), (390, 380, 40), (430, 450, 300), (330, 230, 10), (150, 470, 80), (480, 330, 160))) + rect(-10, 520, 820, 90, '#7ab648', 0)
    + circ(640, 230, 130, '#f2ede0') + shl(640, 230, 4.5, 20) + thin(480, 350, 560, 300, INK, 3) + T(300, 575, 'white limestone hill', 's') + T(640, 395, 'a spiral shell in the stone', 's') + T(400, 50, 'limestone', 't'))
# term.18 trace fossil footprints in mud
put(U, 'term.18', '<rect width="800" height="600" fill="#e8dcc2"/>' + path('M20,150 L780,110 L780,520 L20,540Z', '#8f8f98') + ''.join(g(''.join(circ(dx, dy, 8, '#6b6f7a') for dx, dy in ((-20, -18), (-6, -26), (8, -26), (22, -18))) + el(0, 6, 22, 16, '#6b6f7a'), 120 + k * 120, 330 + (14 if k % 2 else -14) + 0 * k, 1.1, 90) for k in range(6))
    + dashed([(80, 330), (740, 330)], INK, 3) + arr(700, 330, 745, 330, INK, 4) + T(400, 590, 'trace fossil: footprints in hardened mud', 's') + T(400, 60, 'trace fossil', 't') + T(400, 460, 'direction of walking', 's'))
# term.19 mould of a shell
def scallop(f, rf, sw=4):
    b = f'<path d="M0,70 L-85,-10 Q-100,-70 -45,-88 Q0,-100 45,-88 Q100,-70 85,-10Z" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>' + rect(-26, 62, 52, 22, f, 5).replace('class="o"', f'style="stroke:{INK};stroke-width:{sw}"')
    return b + ''.join(f'<path d="M0,66 L{x},{y}" stroke="{rf}" stroke-width="5" stroke-linecap="round"/>' for x, y in ((-70, -8), (-52, -50), (-26, -76), (0, -84), (26, -76), (52, -50), (70, -8)))
put(U, 'term.19', rect(40, 110, 400, 400, '#a89878', 18) + g(scallop('#6e5f46', '#8f7f64'), 240, 310, 1.55) + g(scallop('#fffdf5', '#d8d2bd'), 620, 310, 1.55)
    + T(240, 545, 'mould: a hollow shaped like the shell', 's') + T(620, 545, 'the real shell', 's') + T(400, 60, 'mould', 't'))
# term.21 squeezed and heated
put(U, 'term.21', '<rect width="800" height="600" fill="#ff8a4a"/>' + '<ellipse cx="400" cy="300" rx="330" ry="250" fill="#ffb86a"/>' + ''.join(path(f'M{80},{y} Q{240},{y - 60 + k * 10} {400},{y + 20} T{720},{y - 10}', 'none', 22, c).replace('class="o"', 'class="o n"') for k, (y, c) in enumerate(((190, '#8f8f98'), (250, '#c9ced8'), (310, '#6b6f7a'), (370, '#b8bcc6'), (430, '#8f8f98'))))
    + barrow(20, 300, 150, 300, INK, 30) + barrow(780, 300, 650, 300, INK, 30) + T(400, 560, 'squeezed and heated, but not melted', 't').replace('class="t"', 'class="t"') + T(400, 60, 'deep underground', 's'))
# term.22 marble and the Taj dome
def sparkle(x, y, s=1): return poly([(x, y - 12 * s), (x + 3 * s, y - 3 * s), (x + 12 * s, y), (x + 3 * s, y + 3 * s), (x, y + 12 * s), (x - 3 * s, y + 3 * s), (x - 12 * s, y), (x - 3 * s, y - 3 * s)], '#fff')
put(U, 'term.22', '<rect width="800" height="600" fill="#e8dcc2"/>' + path('M40,430 L60,150 L330,110 L360,390Z', '#f6f4ee') + ''.join(wl([(60 + k * 36, 140 + k * 8), (80 + k * 36, 230), (60 + k * 36, 320), (100 + k * 36, 400)], '#9aa0ab', 3) for k in range(6))
    + sc(path('M-60,90 L-60,30 Q-60,-50 0,-66 Q60,-50 60,30 L60,90Z', '#fffdf5') + thin(0, -66, 0, -98, INK, 4) + circ(0, -102, 5, '#f2c14e') + rect(-84, 90, 168, 24, '#f6f4ee', 4), 580, 190, 1.0)
    + circ(610, 450, 100, '#e8ecf2') + grains(610, 450, 96, 9, ['#f6f4ee', '#e8ecf2', '#dfe6f0', '#fffdf5'], 22, .25, 'g22') + ''.join(sparkle(x, y, s) for x, y, s in ((570, 420, 1.2), (640, 400, 1), (620, 480, 1.3), (580, 490, .9), (660, 450, 1)))
    + thin(300, 330, 520, 420, INK, 3) + T(200, 480, 'marble', 't') + T(200, 515, 'white, with grey veins', 's') + T(580, 70, 'a marble dome', 's') + T(610, 580, 'sparkling crystals', 's'))
# term.23 slate splitting into sheets
def sheets(n, f=('#6b6f7a', '#5a5f76', '#7a7f8a')):
    return ''.join(poly([(-90, -k * 26), (90, -k * 26), (110, -k * 26 - 20), (-70, -k * 26 - 20)], f[k % 3]) for k in range(n))
put(U, 'term.23', sky(300) + rect(-10, 300, 820, 310, '#7ab648', 0) + path('M-10,330 Q200,260 420,330 L420,400 L-10,400Z', '#5fa83a') + sc(rect(-60, -40, 120, 70, '#f4eedd', 3) + poly([(-80, -40), (0, -100), (80, -40)], '#4a4f66') + rect(-12, -10, 24, 40, '#8b5a2b', 2), 150, 330, 1.0)
    + sc(sheets(1), 400, 280, 0) + sc(sheets(6) + poly([(-90, -156), (110, -176), (130, -200), (-70, -180)], '#8f93a0'), 330, 470, 1.0) + sc(poly([(-90, 0), (-30, -12), (-10, -34), (-70, -22)], '#8f93a0') + sheets(3), 600, 470, 1.0)
    + T(150, 240, 'slate roof on a hill house', 's') + T(330, 545, 'a block of slate...', 's') + T(600, 545, '...splits into thin sheets', 's') + T(400, 50, 'slate', 't'))
# term.24 gneiss
bands_g = ['#f4a6b8', '#2a2f45', '#e8ecf2', '#8f8f98', '#f4a6b8', '#2a2f45']
put(U, 'term.24', sky(330) + rect(-10, 330, 820, 280, '#7ab648', 0) + path('M-10,340 Q150,180 320,260 Q420,310 480,340Z', '#a0a0aa') + ''.join(wl([(20 + k * 20, 330 - k * 8), (80 + k * 40, 270 - 10 * k)], '#6b6f7a', 3) for k in range(0))
    + path('M120,500 L200,250 L560,230 L660,470 L560,540 L200,560Z', '#6b6f7a') + ''.join(poly([(130 + k * 8, 480 - k * 40), (560 + k * 12, 520 - k * 40 - 10 * 0), (570 + k * 14, 500 - k * 40 - 30), (150 + k * 12, 470 - k * 40 - 30)], bands_g[k]) for k in range(0))
    + ''.join(f'<path d="M{150 + k * 10},{540 - k * 45} Q{300},{520 - k * 45 - 20 * (k % 2)} {600 - k * 10},{500 - k * 45}" fill="none" stroke="{bands_g[k % 6]}" stroke-width="30" stroke-linecap="butt"/>' for k in range(6))
    + path('M120,500 L200,250 L560,230 L660,470 L560,540 L200,560Z', 'none') + T(400, 590, 'gneiss: pink and black stripes', 't').replace('class="t"', 'class="t" style="font-size:24px"') + T(240, 140, 'the same rock makes smooth round hills', 's'))
# term.25 root splits rock
put(U, 'term.25', sky() + rect(-10, 480, 820, 130, '#7ab648', 0) + path('M200,490 L220,200 L400,150 L580,210 L600,490Z', '#a0a0aa') + poly([(390, 160), (410, 160), (440, 300), (400, 400), (430, 490), (380, 490), (370, 400), (400, 300)], '#2a2f45')
    + f'<path d="M400,160 Q405,300 392,420" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M400,160 Q405,300 392,420" fill="none" stroke="#8b5a2b" stroke-width="8" stroke-linecap="round"/>' + g(el(0, 0, 44, 18, '#5fae4a', -30) + el(46, -30, 40, 16, '#5fae4a', 25) + el(-40, -34, 38, 15, '#5fae4a', -55), 400, 150) + thin(400, 160, 400, 100, '#8b5a2b', 8)
    + ''.join(g(poly([(-12, 8), (-6, -12), (10, -10), (14, 8), (0, 14)], '#8f8f98'), x, y, 1.0, r) for x, y, r in ((300, 515, 20), (500, 520, 200), (560, 505, 60))) + T(400, 580, 'weathering: a root widens the crack', 's') + T(400, 50, 'weathering', 't'))
# term.27 rock cycle
def mini(kind):
    b = path('M-60,20 Q-70,-30 -20,-45 Q40,-55 65,-15 Q75,30 20,45 Q-40,50 -60,20Z', '#a0a0aa')
    if kind == 'ig': b += ''.join(circ(x, y, 5, c).replace('class="o"', 'style="stroke:none"') for x, y, c in ((-30, -10, INK), (10, -20, '#f4a6b8'), (30, 10, INK), (-10, 20, '#fff'), (-40, 15, '#f4a6b8'), (45, -10, '#fff')))
    if kind == 'se': b = path('M-60,20 Q-70,-30 -20,-45 Q40,-55 65,-15 Q75,30 20,45 Q-40,50 -60,20Z', '#e6c27a') + ''.join(wl([(-62 + 4 * k, -25 + 14 * k), (68 - 4 * k, -30 + 14 * k)], c, 5) for k, c in enumerate(('#c98a4b', '#f2e6c9', '#a9794a', '#c98a4b', '#f2e6c9')))
    if kind == 'me': b = path('M-60,20 Q-70,-30 -20,-45 Q40,-55 65,-15 Q75,30 20,45 Q-40,50 -60,20Z', '#8f8f98') + ''.join(wl([(-62, -22 + 15 * k), (-20, -32 + 15 * k + (k % 2) * 8), (20, -12 + 15 * k), (66, -26 + 15 * k)], c, 5) for k, c in enumerate(('#f4a6b8', '#2a2f45', '#e8ecf2', '#f4a6b8')))
    return b
put(U, 'term.27', title('rock cycle') + sc(mini('ig'), 400, 160, 1.4) + T(400, 250, 'igneous rock', 't') + sc(mini('se'), 150, 440, 1.4) + T(150, 530, 'sedimentary rock', 't') + sc(mini('me'), 650, 440, 1.4) + T(650, 530, 'metamorphic rock', 't')
    + carr('M340,250 Q250,330 210,375', INK, 4) + T(190, 310, 'weathered, buried', 's') + carr('M250,450 Q400,500 540,460', INK, 4) + T(400, 500, 'heat and squeeze', 's').replace('y="500"', 'y="515"') + carr('M670,380 Q650,270 480,190', INK, 4) + T(640, 270, 'melts, then cools', 's'))
# term.28 plates
put(U, 'term.28', sky(300) + rect(0, 300, 800, 300, '#a45a2a', 0) + path('M0,300 L390,300 L395,420 L0,420Z', '#c98a4b') + path('M410,300 L800,300 L800,420 L405,420Z', '#d9a85a') + path('M340,300 Q380,150 410,130 Q440,150 480,300Z', '#8f8f98') + poly([(385, 160), (410, 130), (435, 160), (420, 172), (410, 160), (398, 175)], '#fff')
    + path('M0,420 L395,420 L395,520 L0,520Z', '#e8788f') + path('M405,420 L800,420 L800,520 L405,520Z', '#e8a0b0') + barrow(30, 360, 320, 360, ORG, 34) + barrow(770, 360, 490, 360, ORG, 34) + T(200, 475, 'plate', 't') + T(600, 475, 'plate', 't') + T(410, 100, 'Himalaya', 't') + T(200, 270, 'India', 's') + T(620, 270, 'Asia', 's') + T(400, 575, 'two plates push together', 's'))
# term.29 scratch test
def spoon_edge(x, y, rot): return g(el(0, 0, 34, 20, STEEL) + rect(28, -6, 120, 12, STEEL, 6), x, y, 1, rot)
put(U, 'term.29', '<rect width="800" height="600" fill="#e8dcc2"/>' + path('M60,420 Q50,300 140,270 Q250,250 330,320 Q350,420 240,450 Q100,470 60,420Z', '#f6f4ee') + wl([(110, 380), (240, 360), (300, 380)], '#6b6f7a', 5) + spoon_edge(230, 320, 160)
    + path('M470,440 L520,260 L600,230 L680,270 L700,440Z', '#d9eaf2') + poly([(520, 260), (560, 300), (600, 230)], '#fff') + poly([(600, 230), (590, 330), (680, 270)], '#bfe3f5') + spoon_edge(600, 360, 160)
    + T(200, 520, 'marble: scratched', 't') + T(590, 520, 'quartz: no mark', 't') + T(400, 570, 'a harder stone scratches a softer one', 's') + T(400, 50, 'scratch test', 't'))
# term.30 atom, term.31 water molecule
put(U, 'term.30', '<rect width="800" height="600" fill="#e3f0fb"/>' + ''.join(f'<ellipse cx="400" cy="300" rx="{rx}" ry="{ry}" fill="none" stroke="#2f86c8" stroke-width="3" transform="rotate({r} 400 300)"/>' for rx, ry, r in ((190, 70, 0), (190, 70, 60), (190, 70, 120))) + circ(400, 300, 26, '#2f86c8') + ''.join(circ(400 + 190 * math.cos(a), 300 + 70 * math.sin(a), 11, '#7cc4ee') for a in (0.4, 3.5)) + circ(400 + 190 * math.cos(1.0 + 0) * 0, 300, 0, 'none')
    + ''.join((lambda rr_, aa: circ(400 + (190 * math.cos(aa) * math.cos(math.radians(rr_)) - 70 * math.sin(aa) * math.sin(math.radians(rr_))), 300 + (190 * math.cos(aa) * math.sin(math.radians(rr_)) + 70 * math.sin(aa) * math.cos(math.radians(rr_))), 11, '#7cc4ee'))(rr_, aa) for rr_, aa in ((60, 1.8), (60, 5), (120, 2.6), (120, 5.8)))
    + T(400, 570, 'atom', 't') + T(400, 50, 'a big dot, small dots circling it', 's'))
put(U, 'term.31', '<rect width="800" height="600" fill="#e3f0fb"/>' + thin(400, 260, 296, 345, INK, 10) + thin(400, 260, 504, 345, INK, 10) + circ(400, 260, 70, '#e8593b') + circ(296, 355, 40, '#fff') + circ(504, 355, 40, '#fff') + T(400, 270, 'O', 't') + T(296, 363, 'H', 't') + T(504, 363, 'H', 't')
    + '<path class="o" d="M670,200 C700,250 720,290 720,330 A50,50 0 0 1 620,330 C620,290 640,250 670,200Z" fill="#9fd4f2" style="stroke-dasharray:8 6"/>' + T(670, 430, 'a drop of water', 's') + T(670, 460, 'holds a huge number', 's') + T(670, 485, 'of molecules', 's') + T(400, 520, 'molecule', 't') + T(400, 55, 'one water molecule', 's'))
# term.33 meteorite on grass
put(U, 'term.33', sky(380, '#1f2a55') + ''.join(circ(x, y, 2, '#fff').replace('class="o"', 'style="stroke:none"') for x, y in ((60, 40), (200, 90), (330, 30), (480, 70), (620, 40), (720, 100), (130, 150), (560, 140))) + rect(-10, 380, 820, 230, '#5fa83a', 0)
    + path('M650,60 L420,330 L470,345Z', '#ffb347').replace('class="o"', 'class="o" style="opacity:.6;stroke:none"') + dashed([(660, 50), (440, 335)], '#fff', 4) + stone(400, 440, 1.0, '#4a3a3a', ((-40, -10, 8, '#2a2020'), (30, 10, 10, '#2a2020'), (0, -30, 6, '#6b5a4a'), (-60, 20, 7, '#2a2020')))
    + T(400, 560, 'meteorite: a stone from space', 't') + T(560, 190, 'streak of its fall', 's'))
# term.34 iron ore
put(U, 'term.34', sky(300) + rect(-10, 300, 820, 310, '#c9a06a', 0) + ''.join(stone(150 + k * 90, 420 - (k % 2) * 40 - (k == 1) * 40, .6, '#a0522d', ((-30, -10, 7, '#c9ced8'), (20, 10, 8, '#c9ced8'), (0, -30, 6, '#8f8f98'))) for k in range(4))
    + stone(300, 490, 1.0, '#8b4a2a', ((-50, -10, 9, '#dfe3ea'), (30, 20, 10, '#c9ced8'), (0, -30, 8, '#dfe3ea'), (-30, 30, 7, '#c9ced8'), (60, -20, 7, '#dfe3ea'))) + rect(500, 330, 260, 140, '#6b6f7a', 4) + poly([(490, 330), (630, 270), (770, 330)], '#4a4f66') + rect(590, 400, 80, 70, '#2a2f45', 4)
    + circ(130, 150, 100, '#fff') + grains(130, 150, 96, 6, ['#8b4a2a', '#a0522d', '#c9ced8', '#dfe3ea', '#7a3a1a'], 20, .25, 'g34') + T(130, 280, 'metallic grains', 's') + T(630, 500, 'a mine', 's') + T(400, 580, 'iron ore', 't'))
# term.35 three metals
put(U, 'term.35', '<rect width="800" height="600" fill="#e8dcc2"/>' + g(el(0, 0, 40, 26, STEEL) + rect(30, -7, 170, 14, STEEL, 7), 160, 300, 1.0, -60)
    + ''.join(f'<ellipse cx="400" cy="{210 + k * 26}" rx="70" ry="22" fill="none" stroke="{INK}" stroke-width="12"/><ellipse cx="400" cy="{210 + k * 26}" rx="70" ry="22" fill="none" stroke="#c9733a" stroke-width="7"/>' for k in range(7))
    + sc(rect(-70, -50, 140, 100, '#dfe3ea', 14) + rect(-80, -60, 160, 16, '#c9ced8', 8) + rect(-100, -20, 28, 14, '#4a4f66', 6) + rect(72, -20, 28, 14, '#4a4f66', 6) + circ(0, -78, 10, '#4a4f66'), 650, 330, 1.2)
    + ''.join(wavy(x, 190, 0, -60) for x in (140, 170)) + ''.join(wavy(x, 180, 0, -60) for x in (385, 415)) + ''.join(wavy(x, 215, 0, -60) for x in (630, 670))
    + T(160, 540, 'steel spoon', 's') + T(400, 540, 'copper wire', 's') + T(650, 540, 'aluminium cooker', 's') + T(400, 70, 'metals pass on heat and electricity', 's'))
# term.36 open-pit mine
put(U, 'term.36', sky() + path('M0,180 L120,180 L150,230 L230,230 L260,290 L340,290 L370,350 L430,350 L460,410 L540,410 L570,350 L630,350 L660,290 L720,290 L750,230 L800,230 L800,600 L0,600Z', '#c9733a')
    + path('M0,180 L800,180 L800,230 L750,230 L720,290 L660,290 L630,350 L570,350 L540,410 L460,410 L430,350 L370,350 L340,290 L260,290 L230,230 L150,230 L120,180Z', 'none') + ''.join(thin(x0, y, x1, y, '#a8561f', 4) for x0, x1, y in ((20, 100, 200), (170, 220, 250), (280, 330, 310)))
    + sc(rect(-26, -16, 52, 26, '#f6c744', 4) + circ(-14, 12, 9, INK) + circ(14, 12, 9, INK) + rect(-26, -30, 24, 16, '#bfe3f5', 3), 190, 228, .9) + sc(rect(-26, -16, 52, 26, '#f6c744', 4) + circ(-14, 12, 9, INK) + circ(14, 12, 9, INK), 690, 288, .9)
    + sc(rect(-30, -14, 60, 24, '#e8593b', 4) + circ(-18, 12, 9, INK) + circ(18, 12, 9, INK) + thin(10, -14, 40, -50, INK, 6) + thin(40, -50, 60, -30, INK, 6), 500, 408, 1.0) + T(400, 100, 'open-pit mine', 't').replace('open-pit mine', 'mining') + T(400, 520, 'steps cut down into the red ore', 's'))
# term.37 quarry
blocks_ = ''.join(rect(60 + k * 66, 300 + 0, 60, 40, '#f4a6b8', 3) for k in range(0))
put(U, 'term.37', sky() + path('M0,160 L250,160 L250,260 L380,260 L380,360 L520,360 L520,460 L800,460 L800,600 L0,600Z', '#e8917a') + ''.join(thin(0, y, x, y, '#c8553d', 3) for y, x in ((210, 250), (310, 380), (410, 520), (510, 800)))
    + ''.join(rect(60 + k * 62, 120, 56, 40, '#f2b09a', 3) for k in range(3)) + ''.join(rect(265 + k * 54, 220, 50, 40, '#f2b09a', 3) for k in range(2)) + ''.join(rect(400 + k * 56, 320, 52, 40, '#f2b09a', 3) for k in range(2)) + ''.join(rect(540 + k * 58, 420, 54, 40, '#f2b09a', 3) for k in range(3))
    + sc(rect(-40, -26, 80, 40, '#4aa3df', 4) + rect(40, -12, 28, 26, '#4aa3df', 4) + circ(-24, 18, 11, INK) + circ(44, 18, 11, INK), 650, 560, 1.0) + T(400, 80, 'quarry: steps of cut sandstone', 's') + T(200, 560, 'quarry', 't'))
# term.38 oil well
put(U, 'term.38', sky(260) + rect(-10, 260, 820, 350, '#6b4a3a', 0) + rect(-10, 380, 820, 60, '#8f8f98', 0) + rect(-10, 440, 820, 50, '#c9a06a', 0) + path('M150,500 Q300,455 520,470 Q640,480 660,520 Q600,570 400,575 Q200,560 150,500Z', '#1a1a22')
    + poly([(330, 262), (400, 60), (470, 262)], 'none').replace('fill="none"', 'fill="none"') + thin(340, 260, 395, 80, '#c9ced8', 8) + thin(460, 260, 405, 80, '#c9ced8', 8) + thin(360, 200, 440, 200, '#c9ced8', 6) + thin(350, 240, 450, 240, '#c9ced8', 6) + thin(375, 150, 425, 150, '#c9ced8', 6)
    + rect(396, 80, 8, 440, '#4a4f66', 2) + ''.join(arr(400 + dx, 500, 400 + dx, 420, ORG, 5) for dx in (-60, 60)) + T(660, 410, 'solid cap rock', 's') + T(650, 540, 'oil trapped below', 's').replace('y="540"', 'y="560"') + T(150, 170, 'drilling tower', 's') + T(150, 360, 'rock layers', 's') + T(400, 40, 'oil well', 't'))
# term.39 natural gas
put(U, 'term.39', '<rect width="800" height="600" fill="#e8dcc2"/>' + rect(0, 380, 800, 220, '#c9a06a', 0) + rect(250, 300, 360, 90, '#c9ced8', 8) + ''.join(circ(300 + k * 100, 345, 26, '#4a4f66') for k in range(3)) + circ(300, 330, 0, 'none')
    + sc(path('M-14,0 Q0,-60 14,0Z', '#4aa3df') + path('M-6,0 Q0,-30 6,0Z', '#ffd84a') + rect(-34, 0, 68, 10, '#4a4f66', 3), 400, 300, 1.3) + rect(20, 480, 200, 30, '#8f8f98', 6) + thin(30, 495, 250, 495, INK, 0)
    + path('M100,490 L100,430 L500,430 L500,392 L560,392', 'none', 26, '#8f8f98').replace('class="o"', 'class="o n"') + ''.join(arr(110 + k * 90, 460, 190 + k * 90, 460, '#2f86c8', 4) for k in range(0)) + arr(140, 430, 260, 430, '#2f86c8', 5).replace('y1="430"', 'y1="430"')
    + sc(rect(-30, -70, 60, 140, '#4aa3df', 28) + rect(-12, -86, 24, 18, '#4a4f66', 4) + T(0, 6, 'CNG', 's'), 700, 480, 1.1) + T(210, 470, 'gas in the pipe', 's').replace('y="470"', 'y="540"') + T(400, 90, 'natural gas', 't') + T(400, 200, 'blue flame on the cooker', 's'))
# term.40 fossil fuels
put(U, 'term.40', '<rect width="800" height="600" fill="#e8dcc2"/>' + g(path('M-60,20 Q-80,-30 -30,-50 Q30,-60 70,-20 Q80,30 20,50 Q-40,55 -60,20Z', '#2a2a30') + ''.join(poly(p, '#6b6f7a') for p in (((-30, -20), (-10, -30), (0, -10)), ((20, 0), (40, -10), (45, 20)))), 150, 380, 1.3)
    + g('<path class="o" d="M0,-60 C30,-20 40,10 40,30 A40,40 0 0 1 -40,30 C-40,10 -30,-20 0,-60Z" fill="#2a2a30"/>', 400, 380, 1.3) + g(path('M0,-60 Q40,-20 30,20 Q50,0 50,-10 Q70,30 40,60 Q0,80 -40,50 Q-60,10 -20,-20 Q-20,10 0,-10 Q-10,-30 0,-60Z', '#ff9a3a') + path('M0,-10 Q20,20 10,45 Q-20,50 -15,20 Q-10,10 0,-10Z', '#ffd84a'), 650, 390, 1.2)
    + f'<path d="M80,500 L80,520 L720,520 L720,500" fill="none" stroke="{INK}" stroke-width="5"/>' + T(400, 560, 'fossil fuels', 't') + T(150, 480, 'coal', 's') + T(400, 480, 'oil', 's') + T(650, 480, 'gas', 's')
    + tree(180, 170, .6) + g(el(0, 0, 40, 16, '#7bc8a4') + poly([(36, 0), (60, -14), (60, 14)], '#7bc8a4') + circ(-24, -3, 3, INK), 420, 110, 1.0) + T(180, 220, 'ancient plants', 's') + T(420, 160, 'ancient sea animals', 's') + arr(300, 210, 230, 290, INK, 3) + arr(420, 180, 400, 290, INK, 3) + T(400, 50, 'made from living things, long ago', 's'))
# term.44 clock and zircon
put(U, 'term.44', '<rect width="800" height="600" fill="#e8dcc2"/>' + circ(220, 300, 140, '#fff') + ''.join(thin(220 + 120 * math.sin(math.radians(k * 30)), 300 - 120 * math.cos(math.radians(k * 30)), 220 + 134 * math.sin(math.radians(k * 30)), 300 - 134 * math.cos(math.radians(k * 30)), INK, 5) for k in range(12)) + thin(220, 300, 220, 210, INK, 8) + thin(220, 300, 285, 330, INK, 6) + circ(220, 300, 9, INK)
    + poly([(560, 400), (520, 330), (545, 240), (600, 200), (650, 240), (680, 330), (640, 400)], '#d9a05a') + poly([(545, 240), (600, 200), (605, 300), (520, 330)], '#f2c88a') + poly([(600, 200), (650, 240), (680, 330), (605, 300)], '#c98a4b') + wl([(530, 330), (605, 300), (680, 330)], INK, 3)
    + T(220, 500, 'clock: time', 't') + T(600, 500, 'zircon crystal', 't') + T(400, 570, 'a tiny crystal that records old time', 's') + T(400, 50, 'zircon and the clock', 's'))
# term.45 furnace
put(U, 'term.45', '<rect width="800" height="600" fill="#e8dcc2"/>' + path('M220,150 Q220,90 300,90 L500,90 Q580,90 580,150 L580,430 L220,430Z', '#6b6f7a') + path('M260,200 Q260,150 320,150 L480,150 Q540,150 540,200 L540,400 L260,400Z', '#ff6a3a') + path('M300,260 Q300,210 360,210 L440,210 Q500,210 500,260 L500,400 L300,400Z', '#ffb347')
    + g(poly([(-50, 20), (-40, -30), (10, -45), (50, -10), (40, 30)], '#a0522d') + ''.join(circ(dx, dy, 5, '#c9ced8') for dx, dy in ((-20, -5), (15, -15), (20, 10))), 400, 340, 1.0) + rect(380, 430, 40, 20, '#ff6a3a', 3) + wl([(400, 450), (402, 490), (398, 520)], '#ffb347', 14) + g('<ellipse class="o" cx="0" cy="0" rx="40" ry="14" fill="#ff9a3a"/>', 400, 535)
    + ''.join(wavy(x, 440, 0, -90).replace('stroke="#f28c28"', 'stroke="#f28c28"') for x in (130, 170)) + ''.join(arr(x, 380, x + 70, 380, ORG, 6) for x in (80,)) + arr(710, 380, 640, 380, ORG, 6).replace('x1="710"', 'x1="710"')
    + T(400, 50, 'much heat energy', 't') + T(630, 330, 'ore', 's').replace('x="630"', 'x="400"').replace('y="330"', 'y="320"') + T(150, 330, 'heat', 's') + T(600, 535, 'molten metal', 's', 'start'))
# term.46 weight above squeezes grains
gs_ = ''.join(circ(80 + i * 62 + (31 if j % 2 else 0), 260 + j * 46 - (6 * j if j > 2 else 0), 30 - j * 1.5, ['#d9a85a', '#c98a4b', '#e6c27a'][(i + j) % 3]) for j in range(6) for i in range(11 if j % 2 == 0 else 10))
put(U, 'term.46', rect(30, 40, 740, 170, '#8f8f98', 8) + ''.join(thin(40, 80 + k * 40, 760, 80 + k * 40, '#6b6f7a', 2) for k in range(3)) + ''.join(arr(100 + k * 130, 190, 100 + k * 130, 250, INK, 6) for k in range(6)) + '<clipPath id="cl46"><rect x="30" y="230" width="740" height="320"/></clipPath><g clip-path="url(#cl46)">' + gs_ + '</g>' + rect(30, 230, 740, 320, 'none', 5)
    + T(400, 135, 'weight of the rock above', 't') + T(400, 580, 'grains squeezed together at the bottom', 's') + thin(790, 230, 790, 550, INK, 0))
# term.47 meteorite from space
rs = random.Random(17)
put(U, 'term.47', '<rect width="800" height="600" fill="#0b1230"/>' + ''.join(circ(rs.uniform(10, 790), rs.uniform(10, 590), rs.choice((2, 3)), '#fff').replace('class="o"', 'style="stroke:none"') for _ in range(70)) + circ(540, 420, 150, '#4aa3df')
    + '<path d="M450,360 q40,-50 90,-30 q10,50 -30,70 q-50,10 -60,-40Z M560,430 q50,-30 80,10 q-10,50 -60,50 q-30,-20 -20,-60Z" fill="#7ab648" stroke="#1f2440" stroke-width="3"/>' + dashed([(100, 60), (400, 270)], '#ffb347', 4) + path('M60,40 L330,225 L360,250 L330,260 Z', '#ff9a3a').replace('class="o"', 'class="o" style="opacity:.7;stroke:none"') + circ(398, 270, 22, '#ffd84a') + circ(398, 270, 12, '#fff6e0') + T(400, 570, 'from space', 't') + T(220, 130, 'a meteorite falling', 's').replace('x="220"', 'x="230"'))
# story.2 weathered temple by the sea with a net (no people)
put(U, 'story.2', sky(380) + sea(0, 330, 800, 600, '#4aa3df') + waves(10, 790, 400, 3) + rect(-10, 380, 820, 230, '#f2d79a', 0) + sc(path('M-120,0 L-120,-120 L-90,-120 L-90,-170 L-60,-170 L-60,-220 L-30,-220 L-30,-260 L30,-260 L30,-220 L60,-220 L60,-170 L90,-170 L90,-120 L120,-120 L120,0Z', '#b8a58a')
    + ''.join(wl([(x, y), (x + 8, y + 14), (x - 6, y + 28)], '#8a785e', 3) for x, y in ((-90, -100), (-60, -150), (-30, -110), (30, -110), (60, -150), (90, -100), (0, -190))) + rect(-30, -60, 60, 60, '#6b5a44', 4), 330, 470, 1.4)
    + wl([(520, 440), (600, 500), (700, 470)], INK, 4) + ''.join(thin(520 + k * 28, 440 + (k % 3) * 10, 540 + k * 28, 540 + (k % 3) * 10, '#8a5a32', 2) for k in range(8)) + ''.join(thin(520, 450 + k * 16, 700, 460 + k * 16, '#8a5a32', 2) for k in range(5))
    + T(330, 580, 'an old temple, carvings worn smooth', 's') + T(600, 410, 'fishing net', 's') + T(400, 50, 'wind and waves wear stone', 't').replace('t"', 't" style="font-size:24px"'))
# story.3 sand under a lens
put(U, 'story.3', '<rect width="800" height="600" fill="#e6c796"/>' + '<ellipse class="o" cx="300" cy="400" rx="200" ry="70" fill="#fffdf5"/>' + path('M150,400 Q300,300 450,400 Q300,430 150,400Z', '#f2d79a') + ''.join(circ(200 + (k * 37) % 200, 380 + (k * 13) % 30, 4, c).replace('class="o"', 'style="stroke:none"') for k, c in enumerate(('#fff', '#e6c27a', '#c98a4b', '#f4f6fa') * 8))
    + g(circ(0, 0, 110, 'none').replace('fill="none"', 'fill="#e8f4fb" fill-opacity=".5" stroke="#1f2440" stroke-width="10"') + thin(78, 78, 200, 200, '#8b5a2b', 22), 560, 200, 1.0) + grains(560, 200, 100, 14, ['#f4f6fa', '#e6c27a', '#c98a4b', '#d9eaf2', '#fffdf5'], 26, .35, 'g3s') + thin(78 + 560, 78 + 200, 760, 320, '#8b5a2b', 22)
    + T(300, 520, 'a palmful of beach sand', 's') + T(560, 340, 'clear glassy grains', 's') + T(400, 50, 'sand under a hand lens', 't'))
# flat-lay helpers for objects
def lens(x, y, s=1, rot=0): return g(circ(0, 0, 60, '#e8f4fb').replace('class="o"', 'class="o" style="fill-opacity:.7;stroke-width:9"') + thin(42, 42, 120, 120, '#8b5a2b', 18), x, y, s, rot)
put(U, 'flow.a1', '<rect width="800" height="600" fill="#e6c796"/>' + g(rect(-130, -100, 260, 200, '#fffdf5', 4) + ''.join(thin(-110, -60 + k * 32, 110, -60 + k * 32, '#9ec5e8', 2.5) for k in range(5)), 220, 280, 1, -6) + pencil(260, 400, -14) + lens(560, 200, 1.1, 0)
    + g(rect(-60, -110, 120, 220, '#2a2f45', 20) + rect(-50, -96, 100, 192, '#cfe9f7', 6) + circ(0, 80, 8, INK) + circ(-34, -90, 7, INK), 620, 430, 1, 8) + T(220, 515, 'paper and pencil', 's') + T(560, 330, 'hand lens', 's') + T(620, 570, 'or a phone camera with zoom', 's').replace('x="620"', 'x="600"'))
put(U, 'flow.a2',
    '<rect width="800" height="600" fill="#e6c796"/>' + rect(40, 60, 720, 270, '#2a2f45', 14) + ''.join(circ(140 + (k * 29) % 100, 150 + (k * 17) % 50, 3, '#fff').replace('class="o"', 'style="stroke:none"') for k in range(30)) + ''.join(circ(370 + (k * 23) % 100, 150 + (k * 13) % 50, 2, '#fff6e0').replace('class="o"', 'style="stroke:none"') for k in range(60))
    + poly([(600 - 30, 170), (600 - 8, 146), (600 + 24, 158), (600 + 34, 188), (606, 206), (578, 200)], '#fffdf5') + poly([(670 - 20, 232), (670, 218), (692, 232), (688, 254), (656, 254)], '#f2e6c9')
    + T(190, 300, 'table salt', 's') + T(420, 300, 'fine sugar', 's') + T(630, 300, 'mishri', 's') + lens(200, 410, .8) + T(250, 580, 'hand lens or phone zoom', 's') + T(560, 480, 'on a dark plate or paper', 's') + T(400, 40, 'salt, sugar, mishri', 't'))
def card(x, y, rot, txt, f='#fffdf5'): return g(rect(-100, -60, 200, 120, f, 8) + T(0, 8, txt, 't'), x, y, 1, rot)
put(U, 'flow.a7', '<rect width="800" height="600" fill="#e6c796"/>' + card(220, 170, -4, 'who digs') + card(570, 160, 3, 'who pays', '#f6e3b8') + card(230, 380, 2, 'who decides', '#e3f0fb') + card(580, 380, -3, 'who lives near', '#e8f6e0') + pencil(400, 540, -6) + T(400, 40, 'four cards for a family talk', 's'))
trayc = ''.join(circ(190 + i * 120, 300 + j * 120, 46, '#e8dcc2').replace('class="o"', 'class="o" style="stroke-width:4"') for i in range(3) for j in range(2))
put(U, 'flow.a8', '<rect width="800" height="600" fill="#e6c796"/>' + rect(110, 190, 400, 300, '#cdbf9c', 14) + trayc + stone(190, 305, .32, '#b6b8c0', GR_SP[:4]) + stone(310, 300, .28, '#c98a4b') + stone(430, 305, .3, '#8f8f98', GR_SP[4:7])
    + ''.join(g(rect(-40, -16, 80, 32, '#fffdf5', 3) + wl([(-30, 0), (30, 0)], '#9aa0ab', 3), 190 + k * 120, 425, 1, (k - 1) * 4) for k in range(3)) + pencil(330, 540, -4) + lens(640, 220, 1.0) + T(310, 160, 'egg tray with three stones, a paper label each', 's') + T(640, 350, 'hand lens', 's'))

# ---------------- sci.planet-earth.soil-and-crops.L4 ----------------
U = 'sci.planet-earth.soil-and-crops.L4'
def worm(x, y, s=1): return g(wl([(-40, 8), (-20, -6), (0, 8), (20, -6), (40, 4)], '#e8788f', 12) + circ(46, 2, 5, '#e8788f'), x, y, s)
rr5 = random.Random(31)
crumbs = ''.join(poly([(x + dx, y + dy) for dx, dy in ((-10, -6), (-2, -12), (10, -8), (12, 4), (0, 10), (-9, 6))], rr5.choice(('#4a2f1e', '#5a3a26', '#3a2316'))).replace('class="o"', 'style="stroke:none;fill:' + rr5.choice(('#4a2f1e', '#5a3a26', '#3a2316')) + '"') for x, y in [(rr5.uniform(30, 770), rr5.uniform(260, 560)) for _ in range(70)])
gaps_ = ''.join(el(rr5.uniform(40, 760), rr5.uniform(270, 560), rr5.uniform(8, 18), rr5.uniform(5, 10), '#2a1a10', rr5.uniform(0, 180)).replace('class="o"', 'style="stroke:none"') for _ in range(24))
put(U, 'term.1', sky(220) + rect(-10, 230, 820, 380, '#5a3a26', 0) + crumbs + gaps_ + ''.join(wl([(x, 230), (x - 20, 330), (x + 10, 420), (x - 10, 500)], '#e9dcc0', 4) + wl([(x - 20, 330), (x - 50, 370)], '#e9dcc0', 3) for x in (140, 330, 520, 690))
    + worm(430, 470, 1.4) + ''.join(thin(x, 230, x, 190, '#4f9a2e', 6) + el(x - 12, 190, 14, 7, '#5fae4a', -30) + el(x + 12, 190, 14, 7, '#5fae4a', 30) for x in range(80, 780, 90)) + thin(-10, 230, 810, 230, INK, 4)
    + T(130, 590, 'loam', 't').replace('x="130"', 'x="400"') + T(660, 520, 'crumbs and gaps', 's') + T(230, 140, 'seedlings', 's') + T(430, 520, 'earthworm', 's').replace('y="520"', 'y="520"'))
# term.6 evaporation shirt
put(U, 'term.6', sky() + sun(690, 100, 48) + thin(40, 150, 760, 150, '#6b4a3a', 6) + path('M270,150 L330,150 L360,190 L440,190 L470,150 L530,150 L580,230 L520,260 L500,230 L500,480 L300,480 L300,230 L280,260 L220,230Z', '#e8f4fb')
    + path('M300,360 L500,360 L500,480 L300,480Z', '#9ec5e8').replace('class="o"', 'class="o" style="stroke:none;opacity:.8"') + path('M270,150 L330,150 L360,190 L440,190 L470,150 L530,150 L580,230 L520,260 L500,230 L500,480 L300,480 L300,230 L280,260 L220,230Z', 'none')
    + ''.join(wl(sine(330 + k * 70, 330, 0, 0, 1, 0, 6) + [(330 + k * 70, 330), (320 + k * 70, 290), (340 + k * 70, 250), (325 + k * 70, 210)], '#7a9ab0', 4) for k in range(3)) + ''.join(arr(330 + k * 70, 300, 330 + k * 70, 230, '#7a9ab0', 3) for k in range(0))
    + T(400, 560, 'evaporation: water leaves the cloth as vapour', 's') + T(400, 50, 'evaporation', 't') + T(560, 430, 'still wet', 's') + T(560, 200, 'dry', 's'))
# term.7 mulch
put(U, 'term.7', sky(220) + rect(-10, 220, 820, 400, '#8a6a46', 0) + rect(-10, 230, 820, 370, '#6b4a2e', 0).replace('class="o"', 'style="stroke:none"') + rect(500, 230, 310, 370, '#c9a06a', 0)
    + ''.join(rect(60 + k * 150 - 0, 215, 140, 20, '#e6c04a', 6).replace('stroke-width:4', '') for k in range(3)) + ''.join(thin(70 + k * 150 + j * 22, 220, 100 + k * 150 + j * 22, 232, '#a8821c', 3) for k in range(3) for j in range(6))
    + path('M40,230 Q120,200 200,230 L230,330 L40,330Z', '#e6c04a').replace('class="o"', 'class="o" style="display:none"') + ''.join(thin(x, 215, x, 150, '#4f9a2e', 6) + el(x - 14, 150, 16, 8, '#5fae4a', -30) + el(x + 14, 150, 16, 8, '#5fae4a', 30) for x in (30, 200, 350, 540, 640, 740))
    + path('M200,222 Q280,170 360,222 L360,236 L200,236Z', '#e6c04a') + ''.join(thin(210 + j * 20, 225, 230 + j * 20, 210 - (j % 2) * 8, '#a8821c', 3) for j in range(7)) + T(280, 300, 'straw lifted: dark, damp soil', 's') + T(655, 340, 'bare soil: pale and dry', 's') + T(400, 590, 'mulch', 't') + T(120, 140, 'seedling rows', 's'))
# term.8 wilting
def pot(x, y): return rect(x - 60, y, 120, 90, '#c8553d', 10) + rect(x - 70, y - 10, 140, 22, '#d9715a', 8)
def tomato(x, y, droop):
    b = f'<path d="M{x},{y} L{x},{y - 150}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{x},{y} L{x},{y - 150}" stroke="#5fae4a" stroke-width="6" stroke-linecap="round"/>'
    if droop:
        for dx, dy in ((-1, 0), (1, 0), (-1, 1), (1, 1)): b += f'<path d="M{x},{y - 140 + dy * 40} Q{x + dx * 50},{y - 130 + dy * 40} {x + dx * 66},{y - 70 + dy * 40}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M{x},{y - 140 + dy * 40} Q{x + dx * 50},{y - 130 + dy * 40} {x + dx * 66},{y - 70 + dy * 40}" fill="none" stroke="#7a9a4a" stroke-width="10" stroke-linecap="round"/>'
    else:
        for dx, dy, r in ((-60, -150, -25), (60, -150, 25), (-55, -100, -15), (55, -100, 15), (0, -175, 90)): b += el(x + dx, y + dy, 40, 16, '#5fae4a', r)
    return b
put(U, 'term.8', sky() + sun(400, 70, 36) + rect(-10, 440, 820, 170, '#c9a06a', 0) + pot(190, 440) + path('M135,420 L245,420 L245,442 L135,442Z', '#e6d6b0') + pot(610, 440) + path('M555,420 L665,420 L665,442 L555,442Z', '#4a2f1e') + tomato(190, 420, True) + tomato(610, 420, False)
    + arr(300, 330, 480, 330, INK, 5) + T(190, 560, 'dry soil: wilting', 't') + T(610, 560, 'watered: upright', 't') + T(400, 150, 'strong sun', 's').replace('y="150"', 'y="140"'))
# term.12 nodules on a pulled plant
nodl = ((-50, 70), (40, 100), (-30, 150), (60, 170), (-70, 130), (10, 210))
put(U, 'term.12', '<rect width="800" height="600" fill="#e3f3fb"/>' + g(f'<path d="M0,0 L0,-210" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M0,0 L0,-210" stroke="#4f9a2e" stroke-width="8" stroke-linecap="round"/>' + ''.join(el(dx, dy, 44, 18, '#5fae4a', r) for dx, dy, r in ((-52, -190, -25), (52, -190, 25), (-50, -130, -15), (50, -130, 15), (0, -230, 90))), 300, 290)
    + g(''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#c98a4b" stroke-width="6" stroke-linecap="round"/>' for d in ('M0,0 Q-5,100 5,230', 'M0,40 Q-40,50 -80,100', 'M0,100 Q40,110 80,170', 'M0,150 Q-30,170 -70,200')) + ''.join(circ(dx, dy, 14, '#f1e2b8') for dx, dy in ((-80, 100), (80, 170), (-70, 200), (5, 230), (-30, 55), (30, 105), (-8, 150))) + ''.join(circ(dx, dy, 5, '#5a3a26').replace('class="o"', 'style="stroke:none"') for dx, dy in ((-20, 40), (20, 80), (-10, 190), (50, 140), (-50, 150))), 300, 290)
    + thin(335, 400, 520, 330, INK, 3) + circ(610, 290, 110, '#fffdf5') + circ(610, 290, 78, '#f4a6b8') + path('M560,290 Q610,240 660,290', 'none', 5, '#e8788f').replace('class="o"', 'class="o n"') + T(610, 440, 'cut open: pink inside', 's') + T(300, 555, 'root nodules', 't') + T(300, 585, 'like small beads on the roots', 's'))
# term.13 nitrogen fixation
put(U, 'term.13', sky(300, '#e3f3fb') + rect(-10, 300, 820, 310, '#8a6a46', 0) + thin(0, 300, 800, 300, INK, 4) + ''.join(circ(60 + k * 30 + (k % 2) * 8, 100 + (k % 3) * 40, 7, '#2f86c8') + circ(78 + k * 30 + (k % 2) * 8, 100 + (k % 3) * 40, 7, '#2f86c8') + thin(65 + k * 30 + (k % 2) * 8, 100 + (k % 3) * 40, 71 + k * 30 + (k % 2) * 8, 100 + (k % 3) * 40, INK, 3) for k in range(8) if k < 4) + T(150, 235, 'nitrogen gas: pairs', 's')
    + carr('M300,200 Q380,320 450,390', BLUE, 6) + g(f'<path d="M0,0 Q10,60 -20,160" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M0,0 Q10,60 -20,160" fill="none" stroke="#c98a4b" stroke-width="9" stroke-linecap="round"/>' + circ(-24, 50, 24, '#f1e2b8') + circ(14, 100, 18, '#f1e2b8'), 520, 330)
    + g(f'<path d="M0,0 L0,-240" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M0,0 L0,-240" stroke="#4f9a2e" stroke-width="8" stroke-linecap="round"/>' + ''.join(el(dx, dy, 40, 16, '#5fae4a', r) for dx, dy, r in ((-46, -200, -25), (46, -200, 25), (-44, -140, -15), (44, -140, 15))), 520, 330)
    + ''.join(circ(x, y, 6, '#2f86c8') for x, y in ((540, 270), (500, 220), (545, 170), (505, 120), (540, 80))) + T(400, 590, 'nitrogen fixation', 't') + T(690, 200, 'single nitrogen', 's').replace('x="690"', 'x="680"') + T(690, 230, 'rises up the plant', 's') + T(420, 530, 'root nodule', 's'))
# term.14 crop rotation
def fieldsq(x, y, f, crop):
    b = rect(x, y, 170, 120, f, 10)
    if crop == 'rice': b += ''.join(wl([(x + 20 + k * 22, y + 100), (x + 24 + k * 22, y + 50), (x + 30 + k * 22, y + 30)], '#7ab648', 4) for k in range(7))
    if crop == 'gram': b += ''.join(circ(x + 25 + (k % 5) * 30, y + 35 + (k // 5) * 40, 14, '#3f8f3a') for k in range(10))
    if crop == 'wheat': b += ''.join(thin(x + 20 + k * 22, y + 100, x + 20 + k * 22, y + 30, '#d9b24a', 5) + el(x + 20 + k * 22, y + 28, 5, 12, '#e6c04a') for k in range(7))
    if crop == 'maize': b += ''.join(thin(x + 25 + k * 35, y + 100, x + 25 + k * 35, y + 25, '#4f9a2e', 6) + el(x + 25 + k * 35 + 8, y + 55, 6, 16, '#f6c744', 10) for k in range(5))
    return b
put(U, 'term.14', fieldsq(110, 100, '#9ec5e8', 'rice') + fieldsq(510, 100, '#c9a06a', 'gram') + fieldsq(510, 380, '#d9c27a', 'wheat') + fieldsq(110, 380, '#b0c27a', 'maize')
    + carr('M290,130 Q400,60 510,130', INK, 5) + carr('M650,230 Q700,300 650,380', INK, 5) + carr('M510,510 Q400,570 290,510', INK, 5) + carr('M150,380 Q100,300 150,230', INK, 5)
    + T(195, 90, 'year 1: rice', 's') + T(595, 90, 'year 2: black gram', 's') + T(595, 545, 'year 3: wheat', 's') + T(195, 545, 'year 4: maize', 's') + T(400, 320, 'crop rotation', 't'))
# term.16 salinity
put(U, 'term.16', '<rect width="800" height="600" fill="#e8dcc2"/>' + rect(30, 120, 360, 330, '#c9a06a', 10) + ''.join(path(f'M{x},{y} l30,8 l10,30 l-25,20 l-30,-10 l-10,-30Z', '#a9794a').replace('class="o"', 'class="o" style="stroke-width:3"') for x, y in ((60, 160), (180, 150), (110, 280), (240, 270), (300, 190), (70, 380), (210, 380))) + ''.join(el(x, y, 13, 8, '#fffdf5').replace('class="o"', 'style="fill:#fffdf5;stroke:#9aa0ab;stroke-width:2"') for x, y in ((90, 200), (210, 190), (140, 320), (270, 310), (330, 250), (100, 410), (250, 420), (330, 380), (60, 280)))
    + sc(path('M-60,-10 L60,-10 L48,100 L-48,100Z', '#c9ced8') + rect(-66, -22, 132, 16, '#b9bec9', 6) + path('M-56,12 L56,12 L46,98 L-46,98Z', '#7cc4ee').replace('class="o"', 'class="o" style="stroke:none"') + wl(sine(-55, 24, 110, 4, 36, 0, 4), '#fff', 3) + path('M-66,10 Q-90,10 -88,50', 'none', 8, INK).replace('class="o"', 'class="o n"'), 600, 330, 1.5)
    + dashed([(400, 290), (500, 290)], INK, 3) + T(210, 480, 'dry field: white salt crust', 's') + T(600, 480, 'seawater: salty water', 's') + T(210, 90, 'salt left behind', 's') + T(400, 570, 'salinity', 't'))
# term.18 intercropping (top view)
ic = ''
for r in range(6):
    y = 90 + r * 80
    if r % 2 == 0:
        ic += ''.join(el(70 + k * 40, y, 17, 9, '#a0c83a', k * 30) + thin(70 + k * 40 - 10, y + 6, 70 + k * 40 + 10, y - 8, '#c9d86a', 3) for k in range(18))
    else:
        ic += ''.join(circ(70 + k * 70, y, 22, '#3f8f3a') + ''.join(circ(70 + k * 70 + dx, y + dy, 6, '#ffd84a') for dx, dy in ((-10, -8), (8, -10), (4, 10))) for k in range(10))
put(U, 'term.18', rect(20, 40, 760, 500, '#8a6a46', 10) + ic + legend(90, 575, '#a0c83a', 'ragi: low, feathery') + legend(440, 575, '#3f8f3a', 'red gram: taller, yellow flowers') + T(400, 25, 'intercropping', 't'))
# term.19 alluvial soil
put(U, 'term.19', sky(200) + rect(-10, 200, 820, 410, '#9bd06a', 0) + ''.join(thin(0, 240 + k * 22, 800, 240 + k * 22, '#7fb34a', 3) for k in range(16))
    + path('M-10,350 Q150,300 280,370 Q400,440 520,400 Q660,350 810,420 L810,470 Q660,410 520,455 Q400,500 280,425 Q150,360 -10,410Z', '#a8845a') + path('M-10,360 Q150,315 280,382 Q400,448 520,410 Q660,362 810,430 L810,450 Q660,390 520,435 Q400,480 280,405 Q150,350 -10,395Z', '#7cc4ee')
    + path('M80,290 Q250,260 400,350 Q520,330 700,380 Q760,520 560,560 Q360,580 160,500 Q40,420 80,290Z', '#8a5a32').replace('class="o"', 'class="o" style="opacity:.45;stroke:none"') + T(200, 150, 'brown, silty river water', 's') + T(560, 560, 'silt', 't') + T(400, 50, 'alluvial soil', 't'))
# term.20 weeding wheat
wh = ''.join(thin(70 + k * 48, 340, 70 + k * 48, 240, '#7ab648', 6) + el(70 + k * 48 - 12, 260, 20, 6, '#7ab648', -30) + el(70 + k * 48 + 12, 280, 20, 6, '#7ab648', 30) for k in range(14))
wd = ''.join(thin(x, 340, x, 300, '#5a8a3a', 4) + el(x, 290, 18, 14, '#a0c83a') + el(x - 14, 300, 12, 8, '#a0c83a', -30) for x in (96, 240, 432, 624, 720))
put(U, 'term.20', sky(200) + rect(-10, 200, 820, 410, '#4a2f1e', 0) + thin(0, 340, 800, 340, '#3a2316', 3) + wh + wd + g(path('M0,0 Q70,-10 80,50 L55,40 Q40,10 0,12Z', '#9aa0ab') + rect(-70, -8, 80, 18, '#8b5a2b', 8), 420, 470, 1.4, -8)
    + T(420, 420, 'khurpi', 's') + T(240, 400, 'weed', 's') + thin(240, 385, 240, 325, INK, 3) + T(400, 560, 'weeds grow between the wheat rows', 's') + T(400, 50, 'weed', 't'))
# expl.2 three kinds of water in soil
put(U, 'expl.2', rect(10, 80, 255, 440, '#8a6a46', 10) + rect(272, 80, 255, 440, '#8a6a46', 10) + rect(534, 80, 255, 440, '#8a6a46', 10)
    + ''.join(circ(x, y, 22, c) for x, y, c in ((60, 150, '#c9a06a'), (130, 200, '#a9794a'), (200, 170, '#c9a06a'), (70, 400, '#a9794a'), (160, 450, '#c9a06a'), (230, 420, '#a9794a'))) + ''.join(arr(x, 240, x, 360, BLUE, 7) for x in (60, 130, 200)) + ''.join(circ(x, y, 5, '#2f86c8') for x, y in ((90, 280), (160, 300), (210, 260)))
    + ''.join(circ(340 + (k % 3) * 80, 170 + (k // 3) * 110, 40, '#c9a06a') + f'<circle cx="{340 + (k % 3) * 80}" cy="{170 + (k // 3) * 110}" r="46" fill="none" stroke="#7cc4ee" stroke-width="7" opacity=".9"/>' for k in range(6))
    + g(f'<path d="M0,0 Q-30,30 -80,40" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M0,0 Q-30,30 -80,40" fill="none" stroke="#e9dcc0" stroke-width="5" stroke-linecap="round"/>' + ''.join(thin(-60, 38, -75 + k * 4, 22 + k * 8, '#e9dcc0', 3) for k in range(3)), 520, 120)
    + path('M580,250 Q640,225 700,255 L750,330 Q700,400 620,390 Q560,360 580,250Z', '#d9a05a').replace('class="o"', 'class="o" style="stroke-width:3"') + path('M590,260 Q640,240 690,262 L735,335 Q690,385 625,378 Q572,350 590,260Z', 'none', 10, '#f28c28')
    + T(137, 560, 'drains away', 't') + T(400, 560, 'roots can use', 't') + T(662, 560, 'held tight', 't') + T(137, 60, 'big gaps', 's') + T(400, 60, 'thin film on grains', 's') + T(662, 60, 'clay flake', 's'))
# expl.14 factory vs bean field, rice with question
put(U, 'expl.14', sky() + rect(-10, 430, 820, 180, '#8a6a46', 0) + rect(-10, 420, 820, 18, '#7ab648', 0).replace('class="o"', 'class="o" style="stroke-width:3"') + rect(40, 260, 200, 170, '#8f8f98', 6) + rect(60, 150, 36, 110, '#6b6f7a', 4) + rect(120, 100, 36, 160, '#6b6f7a', 4) + wl([(78, 140), (60, 100), (85, 60)], '#c9ced8', 18) + wl([(138, 90), (120, 50), (150, 20)], '#c9ced8', 18)
    + path('M200,430 L200,380 L120,380 L120,430Z', '#4a4f66')
    + g(''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#c98a4b" stroke-width="6" stroke-linecap="round"/>' for d in ('M0,0 Q-4,60 5,120', 'M0,20 Q-30,30 -60,60', 'M0,60 Q30,70 55,100')) + ''.join(circ(dx, dy, 11, '#f1e2b8') for dx, dy in ((-60, 60), (55, 100), (5, 120))) + f'<path d="M0,0 L0,-120" stroke="#4f9a2e" stroke-width="8"/>' + ''.join(el(dx, dy, 32, 13, '#5fae4a', r) for dx, dy, r in ((-34, -100, -25), (34, -100, 25), (0, -128, 90))), 660, 470, .9)
    + g(f'<path d="M0,0 L0,-170" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M0,0 L0,-170" stroke="#9bc83a" stroke-width="6" stroke-linecap="round"/>' + ''.join(wl([(0, -60 - k * 28), (-30 + (k % 2) * 60, -90 - k * 28)], '#9bc83a', 5) for k in range(4)) + wl([(0, 0), (-25, 50)], '#c98a4b', 5) + wl([(0, 0), (22, 55)], '#c98a4b', 5) + wl([(0, 0), (0, 60)], '#c98a4b', 5) + ''.join(circ(x, y, 3, '#2a2f45').replace('class="o"', 'style="stroke:none"') for x, y in ((-35, 30), (-20, 50), (24, 38), (14, 62), (-6, 70))), 400, 460)
    + T(400, 100, '?', 't', sz=72) + T(400, 590, 'can bacteria feed rice like they feed beans?', 's') + T(140, 480, 'fertiliser factory', 's') + T(660, 590, 'bean roots with lumps', 's').replace('y="590"', 'y="560"'))
# story.0 skipped (people); story.2 fertiliser bag on a step
put(U, 'story.2', sky(300) + rect(-10, 300, 820, 310, '#c9a06a', 0) + rect(90, 120, 420, 300, '#f4eedd', 6) + poly([(60, 130), (300, 20), (540, 130)], '#c8553d') + rect(250, 210, 100, 210, '#8b5a2b', 4) + rect(130, 190, 80, 80, '#bfe3f5', 4) + rect(390, 190, 80, 80, '#bfe3f5', 4)
    + rect(210, 420, 180, 30, '#b8a58a', 4) + rect(190, 450, 220, 30, '#a89878', 4) + sc(path('M-60,-80 Q-70,-100 -40,-104 L40,-104 Q70,-100 60,-80 L70,70 Q0,84 -70,70Z', '#fffdf5') + T(0, -10, 'fertiliser', 's') + rect(-40, 10, 80, 30, '#4aa3df', 4) + thin(-60, -80, 60, -80, '#9aa0ab', 4), 300, 380, .9)
    + T(400, 560, 'a white bag on the step of a village house', 's'))
# story.3 ulundu plant with nodules by a channel
put(U, 'story.3', sky(280) + rect(-10, 280, 820, 330, '#8a6a46', 0) + path('M-10,300 Q300,280 520,330 Q700,370 810,350 L810,400 Q700,420 520,380 Q300,330 -10,350Z', '#7cc4ee')
    + g(f'<path d="M0,0 L0,-220" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M0,0 L0,-220" stroke="#4f9a2e" stroke-width="8" stroke-linecap="round"/>' + ''.join(el(dx, dy, 42, 17, '#5fae4a', r) for dx, dy, r in ((-50, -190, -25), (50, -190, 25), (-48, -130, -15), (48, -130, 15), (0, -230, 90))), 400, 330)
    + g(''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#c98a4b" stroke-width="6" stroke-linecap="round"/>' for d in ('M0,0 Q-4,80 5,180', 'M0,30 Q-40,40 -80,80', 'M0,80 Q40,90 80,140', 'M0,130 Q-30,150 -70,175')) + ''.join(circ(dx, dy, 13, '#fffdf5') for dx, dy in ((-80, 80), (80, 140), (-70, 175), (5, 180), (-30, 40), (30, 90), (-5, 130))), 400, 330)
    + T(400, 580, 'ulundu roots with small white round nodules', 's') + T(150, 270, 'water channel', 's') + T(400, 50, 'what is on the roots?', 't'))
# story.4 nodule cut in half
put(U, 'story.4', '<rect width="800" height="600" fill="#e6c796"/>' + rect(60, 120, 520, 360, '#c9944f', 14) + ''.join(thin(70, 150 + k * 60, 570, 150 + k * 60, '#a9743f', 3) for k in range(5))
    + g(circ(0, 0, 70, '#f1e2b8') + circ(0, 0, 46, '#f4a6b8') + path('M-30,0 Q0,-26 30,0', 'none', 4, '#e8788f').replace('class="o"', 'class="o n"'), 210, 300, 1.2) + g(circ(0, 0, 70, '#f1e2b8') + circ(0, 0, 46, '#f4a6b8'), 420, 300, 1.2) + thin(315, 190, 315, 410, INK, 0)
    + g(path('M0,-12 L170,-12 L190,0 L170,12 L0,12Z', '#dfe3ea') + rect(-120, -12, 120, 24, '#4a4f66', 10), 650, 450, 1.0, -70) + T(315, 540, 'cut in half: bright pink inside', 's') + T(400, 60, 'a root nodule, opened', 't'))
# story.5 paddy field darker and paler halves
put(U, 'story.5', sky(180) + rect(-10, 180, 410, 430, '#2f8a3a', 0) + rect(400, 180, 410, 430, '#9bc83a', 0) + ''.join(thin(x, 200, x - 20, 600, '#26722e', 4) for x in range(20, 400, 40)) + ''.join(thin(x, 200, x - 20, 600, '#b8da6a', 4) for x in range(420, 800, 40)) + thin(400, 180, 400, 600, INK, 6)
    + T(200, 240, 'darker green', 't') + T(600, 240, 'paler green', 't') + T(400, 100, 'one field, two colours', 't') + T(400, 580, 'something is different on each side', 's') + ''.join(tree(60 + k * 160, 190, .5) for k in range(5)))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

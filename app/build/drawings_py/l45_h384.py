"""Code-drawn pictures for Science L3/L4 units (set-up scenes and kit flat-lays).
python3 app/build/drawings_py/l45_h384.py <out dir> [briefs file]   writes <unit id>__<slot key>.svg; render with
render_svg.js, then add with add_drawing.py. Kits come from l45_h162; the set-up scenes are drawn here."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK
import l45_h162

STEEL, GLASS, WATER, PAPER, WOOD, RED, BLUE, GREEN, YEL, ORG, GREY, BROWN, PINK = (
    '#c9ced8', '#e4f4fb', '#7cc6ee', '#ffffff', '#e8c99a', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#f28c28', '#8f8f98', '#a9794a', '#f4a6b8')
DIM = '#2b3050'
out = {}

def rect(x, y, w, h, f, r=6, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, w=3, col=INK, extra=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def dash(x1, y1, x2, y2, w=3, col=INK): return thin(x1, y1, x2, y2, w, col, 'stroke-dasharray="8 7"')
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def put(uid, key, body, bg='#fff6e0'): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def table(y=420, f=WOOD): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>'
def beam(pts, col='#fff3a0', op=.55): return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{col}" opacity="{op}"/>'

def tumbler(x, yb, w=110, h=150, f=STEEL, water=None, cl=None):
    b = path(f'M{x-w/2},{yb-h} L{x+w/2},{yb-h} L{x+w*.4},{yb} L{x-w*.4},{yb} Z', f)
    if water is not None:
        yw = yb - h * water; k = (1 - water) * .1
        b += path(f'M{x-w/2+w*k},{yw} L{x+w/2-w*k},{yw} L{x+w*.4},{yb} L{x-w*.4},{yb} Z', cl or WATER)
    return b + el(x, yb - h, w / 2, 9, '#eef2f7' if f == STEEL else '#f4fbff')
def bowl(x, yb, w=150, h=70, f=STEEL, water=None):
    b = path(f'M{x-w/2},{yb-h} Q{x-w/2+8},{yb} {x},{yb} Q{x+w/2-8},{yb} {x+w/2},{yb-h} Z', f)
    if water: b += path(f'M{x-w/2+6},{yb-h*water} L{x+w/2-6},{yb-h*water} Q{x+w/2-12},{yb-4} {x},{yb-2} Q{x-w/2+12},{yb-4} {x-w/2+6},{yb-h*water} Z', WATER)
    return b + el(x, yb - h, w / 2, 11, '#eef2f7')
def plate_(x, y, w=150, h=40): return el(x, y, w / 2, h / 2, STEEL) + el(x, y, w / 2 - 20, h / 2 - 7, '#e7eaf0')
def book(x, y, w, h, f): return rect(x, y, w, h, f, 3) + thin(x + 8, y + h / 2, x + w - 8, y + h / 2, 3, '#fff')
def stack(x, yb, w=110, n=3, cols=(BLUE, RED, GREEN, YEL)):
    return ''.join(book(x - w / 2, yb - (i + 1) * 30, w, 30, cols[i % 4]) for i in range(n))
def sheet(x, y, w, h, rot=0, grid=0, rules=0):
    b = rect(-w / 2, -h / 2, w, h, PAPER, 3)
    if grid:
        for i in range(1, int(w // grid) + 1): b += thin(-w / 2 + i * grid, -h / 2, -w / 2 + i * grid, h / 2, 1.5, '#9bb7d4')
        for i in range(1, int(h // grid) + 1): b += thin(-w / 2, -h / 2 + i * grid, w / 2, -h / 2 + i * grid, 1.5, '#9bb7d4')
    for i in range(rules): b += thin(-w / 2 + 14, -h / 2 + 24 + i * 22, w / 2 - 14, -h / 2 + 24 + i * 22, 2, '#9bb7d4')
    return g(b, x, y, 1, rot)
def pencil(x, y, rot=-20, s=1):
    return g(rect(-60, -9, 100, 18, YEL, 2) + poly([(40, -9), (66, 0), (40, 9)], '#f2d6a8') + poly([(56, -3), (66, 0), (56, 3)], '#333') + rect(-72, -9, 14, 18, PINK, 3), x, y, s, rot)
def pile(x, yb, w, col, dots='#b9a27a'):
    b = path(f'M{x-w/2},{yb} Q{x-w*.4},{yb-w*.5} {x},{yb-w*.55} Q{x+w*.4},{yb-w*.5} {x+w/2},{yb} Z', col) + el(x, yb, w / 2, 9, col)
    return b + ''.join(dot(x + dx * w, yb - dy * w, 2.5, dots) for dx, dy in ((-.2, .1), (0, .2), (.18, .1), (-.05, .35), (.1, .28)))
def clock(x, y, r=45):
    return circ(x, y, r, PAPER) + thin(x, y, x, y - r * .65, 4) + thin(x, y, x + r * .45, y + r * .2, 4) + dot(x, y, 4) + ''.join(dot(*(x + r * .85 * math.sin(a * math.pi / 6), y - r * .85 * math.cos(a * math.pi / 6)), 3) for a in (0, 3, 6, 9))
def eye(x, y, s=1):
    return g(path('M-34,0 Q0,-30 34,0 Q0,30 -34,0 Z', '#fff') + circ(0, 0, 13, '#4a7fb5') + dot(0, 0, 6), x, y, s)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def torch(x, y, rot=0, s=1):
    return g(rect(-70, -18, 90, 36, RED, 8) + poly([(20, -18), (62, -34), (62, 34), (20, 18)], '#555a6b') + poly([(66, -26), (80, -30), (80, 30), (66, 26)], '#fff3b8') + circ(-30, 0, 5, '#fff'), x, y, s, rot)
def phone(x, y, rot=0, s=1):
    return g(rect(-70, -22, 140, 44, '#2a2f45', 10) + rect(-62, -15, 110, 30, '#bfe3f5', 4) + circ(58, 0, 7, YEL), x, y, s, rot)
def gridpaper(pts_poly):
    return poly(pts_poly, PAPER)

# ---------- 3/4 projection helper: (x, y on floor, z up) ----------
def P(x, y, z=0, cx=400, cy=300): return (round(cx + x + y * .5), round(cy + y * .38 - z))

U = 'sci.states.solids-liquids-gases.L4'
b = table(360)
xs = (110, 260, 410, 560)
for x, (c, nm) in zip(xs, ((PAPER, 'rice'), ('#fbfbff', 'sugar'), ('#f1dfae', 'rava'), ('#e3c48f', 'atta'))):
    b += plate_(x, 430, 140, 40) + pile(x, 432, 100, c, '#a99a78') + T(x, 500, nm)
b += rect(60, 530, 220, 26, YEL, 3) + ''.join(thin(70 + i * 10, 530, 70 + i * 10, 542 if i % 5 else 548, 2.5) for i in range(20))
b += plate_(470, 550, 180, 46)
b += tumbler(700, 470, 80, 110, GLASS, .6) + T(700, 515, 'water')
put(U, 'setup.e1.0', b)
b = table(430)
b += g(tumbler(0, 0, 130, 190, GLASS), 190, 400, 1, -8)
b += g(path('M-52,-100 L52,-100 L40,0 L-40,0 Z', '#fffaf0'), 190, 400, 1, -8) if False else ''
# rice half-full, surface leaning
b += book(110, 400, 200, 28, RED)
b = table(430)
b += book(95, 402, 190, 28, RED)
rice = path('M130,300 L252,258 L250,402 L136,402 Z', '#fffaf0')
glass = '<g transform="rotate(-9 200 400)">' + path('M130,210 L270,210 L250,400 L150,400 Z', GLASS) + path('M140,290 L262,262 L250,400 L150,400 Z', '#fffaf0') + ''.join(dot(160 + (k * 23) % 80, 300 + (k * 17) % 90, 3, '#b9a27a') for k in range(9)) + el(200, 210, 70, 9, '#f4fbff') + '</g>'
b += glass
b += dash(105, 258, 300, 238, 3, RED) + T(210, 205, 'top leans', 's')
b += tumbler(560, 430, 140, 190, GLASS, .55) + dash(470, 330, 660, 330, 3, BLUE) + T(560, 480, 'water: level top')
put(U, 'setup.e1.3', b.replace(T(210, 205, 'top leans', 's'), T(190, 150, 'top leans', 's')))

U = 'sci.story-of-universe.big-bang.L4'
b = ''
b += table(470, '#3a3f5a')
b += torch(130, 300, 0, 1.3) + beam([(238, 285), (238, 315), (440, 300 + 80), (440, 220)], '#fff3a0', .18)
b += path('M440,180 L640,180 L610,450 L470,450 Z', '#dfe9ee') + path('M446,230 L634,230 L610,450 L470,450 Z', '#f1f3ea')
b += beam([(440, 280), (440, 320), (630, 345), (630, 255)], '#fff3a0', .85)
b += thin(240, 300, 440, 300, 3, '#f2c744') + T(540, 215, 'milky water', 's') + el(540, 180, 100, 10, '#f4fbff')
b += T(150, 380, 'torch from the side') + T(540, 500, 'beam shows in the water')
put(U, 'setup.e2.1', b, DIM)

U = 'sci.the-very-small.inside-the-atom.L4'
def quad(pts, f): return poly(pts, f)
def box3(x0, y0, x1, y1, z0, z1, top, side):
    # board top at z1, simple slab
    a, b_, c, d = P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)
    a2, b2, c2, d2 = P(x0, y0, z0), P(x1, y0, z0), P(x1, y1, z0), P(x0, y1, z0)
    return quad([d, c, c2, d2], side) + quad([b_, c, c2, b2], side) + quad([a, b_, c, d], top)
def paper_floor(): return quad([P(-300, -170), P(300, -170), P(300, 170), P(-300, 170)], PAPER)
b = rect(0, 0, 800, 600, '#d7c2a0', 0) + paper_floor()
bx0, by0, bx1, by1 = -130, -70, 130, 70
b += poly([P(bx0, by0), P(bx1, by0), P(bx1, by1), P(bx0, by1)], 'none').replace('class="o"', 'class="o" style="stroke:#555;stroke-width:3;stroke-dasharray:8 6"')
def mini_book(x, y, f): return box3(x - 30, y - 20, x + 30, y + 20, 0, 60, f, '#9a8670')
for (x, y) in ((bx0 + 24, by0 + 18), (bx1 - 24, by0 + 18), (bx0 + 24, by1 - 18), (bx1 - 24, by1 - 18)):
    pass
for (x, y, f) in ((bx0 + 30, by0 + 22, GREEN), (bx1 - 30, by0 + 22, RED), (bx0 + 30, by1 - 22, BLUE), (bx1 - 30, by1 - 22, YEL)):
    b += mini_book(x, y, f)
b += box3(bx0, by0, bx1, by1, 60, 74, '#c8935a', '#a7743f')
b += T(400, 520, 'board on four books') + T(100, 560, 'dashed line: pencil outline', 's', 'start')
b += arrow_ if False else ''
put(U, 'setup.e1.0', b)
b = rect(0, 0, 800, 600, '#d7c2a0', 0) + rect(60, 60, 680, 480, PAPER, 6) + rect(300, 220, 200, 160, '#c8935a', 4)
for i in range(10):
    x = 300 + 10 + i * 20.5
    b += dot(round(x), 170, 6, RED) + dot(round(x), 430, 6, RED)
    y = 220 + 8 + i * 16.8
    b += dot(240, round(y), 6, RED) + dot(560, round(y), 6, RED)
b += T(400, 308, 'board') + T(400, 150, '10 marks', 's') + T(660, 308, '10', 's') + T(140, 308, '10', 's') + T(400, 475, '10 marks')
put(U, 'setup.e1.1', b)

U = 'sci.the-very-small.light-wave-or-packet.L4'
b = ''
b += g(rect(-80, -140, 160, 280, '#2a2f45', 22) + rect(-66, -124, 132, 248, '#3b4163', 14) + rect(-60, -118, 70, 70, '#1b1f33', 14) + circ(-25, -83, 22, '#555a6b'), 330, 300, 1.3)
b += rect(228, 148, 130, 100, '#e1e5ec', 4, 'transform="rotate(-4 293 198)"') + rect(215, 140, 36, 22, '#f6e9a8', 2, 'opacity=".9"') + rect(340, 232, 40, 20, '#f6e9a8', 2, 'opacity=".9"')
b += dot(297, 198, 3.5, '#fff3a0') + circ(297, 198, 3.5, '#fff3a0') + beam([(297, 198), (500, 160), (500, 250)], '#fff3a0', .45)
b += thin(297, 198, 297, 198, 1) + thin(500, 130, 440, 160, 3) 
b += T(590, 110, 'pin hole', 's') + thin(560, 118, 305, 192, 3) + T(185, 120, 'foil') + T(210, 470, 'phone torch')
put(U, 'setup.e1.0', b.replace(thin(500, 130, 440, 160, 3), ''), DIM)
b = ''
for i, (x, nm) in enumerate(((140, 'cloth 1'), (400, 'cloth 2'), (660, 'cloth 3'))):
    b += rect(x - 100, 130, 200, 260, PAPER, 4)
    b += dot(x, 260, 7, INK)
    for k, (dx, dy) in enumerate(((-60, -70), (50, -60), (-40, 60), (60, 70), (-70, 10), (66, 0), (0, -90), (10, 100))[:3 + i * 2]):
        b += circ(x + dx, 260 + dy, 4, '#6a6f7e')
    b += T(x, 435, nm)
b += pencil(120, 520, -8)
put(U, 'setup.e1.3', b)

U = 'sci.waste.reduce-reuse-recycle.L4'
b = table(440)
b += bowl(400, 420, 340, 170, '#8fb7e8', None) + path('M236,320 L564,320 Q560,410 400,414 Q240,410 236,320 Z', WATER)
for (x, y, w, h, r, f) in ((300, 322, 40, 14, -10, PAPER), (350, 330, 30, 12, 15, '#e6e0d0'), (410, 320, 44, 14, 5, PAPER), (470, 330, 34, 12, -20, '#e6e0d0'), (380, 345, 30, 11, 30, PAPER), (440, 350, 36, 12, -8, '#f3ead6'), (520, 324, 34, 12, 12, PAPER), (330, 360, 32, 11, -25, '#f3ead6')):
    b += g(rect(-w / 2, -h / 2, w, h, f, 3), x, y, 1, r)
b += T(400, 510, 'torn paper in water')
put(U, 'setup.e1.0', b)
b = table(380, '#d9c9a3')
b += quad([P(-210, 40, 0), P(210, 40, 0), P(210, 200, 0), P(-210, 200, 0)], '#5f8fc4') if False else ''
b += poly([P(-220, 30), P(220, 30), P(220, 190), P(-220, 190)], '#9ad0ee')
b += poly([P(-150, 70), P(150, 70), P(150, 150), P(-150, 150)], '#b7ae92')
b += poly([P(-150, -150, 70), P(150, -150, 70), P(150, -70, 70), P(-150, -70, 70)], '#6cb3e8')
b += poly([P(-220, -170, 120), P(40, -170, 120), P(40, -50, 120), P(-220, -50, 120)], 'none') if False else ''
b += thin(400, 130, 400, 220, 6, RED) + poly([(380, 215), (420, 215), (400, 245)], RED)
b += T(400, 100, 'press') + T(400, 560, 'pulp between two cloths')
put(U, 'setup.e1.2', b)
b = rect(0, 0, 800, 600, '#d9c9a3', 0)
b += g(rect(-260, -50, 520, 100, '#b3b0ab', 4) + thin(-60, -50, -60, 50, 3), 400, 190, 1, -2) + g(rect(-260, -35, 520, 70, '#ffffff', 4) + thin(0, -35, 0, 35, 3), 400, 400, 1, 2)
b += dash(340, 140, 340, 240, 4, RED) + dash(400, 365, 400, 435, 4, RED)
b += T(130, 130, 'thick, grey', 's') + T(130, 340, 'white') + T(340, 270, 'crease') + T(400, 478, 'crease')
put(U, 'setup.e1.3', b.replace(g(rect(-260, -50, 520, 100, '#b3b0ab', 4) + thin(-60, -50, -60, 50, 3), 400, 190, 1, -2), g(rect(-260, -50, 520, 100, '#b3b0ab', 4), 400, 190, 1, -2)).replace(g(rect(-260, -35, 520, 70, '#ffffff', 4) + thin(0, -35, 0, 35, 3), 400, 400, 1, 2), g(rect(-260, -35, 520, 70, '#ffffff', 4), 400, 400, 1, 2)))

U = 'sci.weather.climate-change.L4'
def cone(x, y, w, ytop, ybot): return beam([(x - 14, ytop), (x + 14, ytop), (x + w, ybot), (x - w, ybot)], '#fff3a0', .6)
b = table(470, '#35406a')
b += stack(250, 380, 110, 3) + stack(550, 380, 110, 3)
b += phone(400, 330, 0, 1.1)
b += beam([(380, 355), (420, 355), (470, 470), (330, 470)], '#fff3a0', .6)
b += rect(280, 468, 240, 26, PAPER, 2) + ''.join(thin(280 + i * 24, 468, 280 + i * 24, 494, 1.5, '#9bb7d4') for i in range(1, 10))
b += T(400, 560, 'torch pointing straight down', 's')
put(U, 'setup.e1.0', b, DIM)
b = rect(0, 0, 800, 600, WOOD, 0)
b += g(rect(-300, -230, 600, 460, PAPER, 3) + ''.join(thin(-300 + i * 30, -230, -300 + i * 30, 230, 1.5, '#9bb7d4') for i in range(1, 20)) + ''.join(thin(-300, -230 + i * 30, 300, -230 + i * 30, 1.5, '#9bb7d4') for i in range(1, 15)), 400, 300, 1, 0)
b += circ(380, 290, 120, '#fff6b0') + '<circle cx="380" cy="290" r="120" fill="none" stroke="#555" stroke-width="3"/>'
for i in range(8): b += rect(280 + i * 30 if i < 4 else 280 + (i - 4) * 30, 250 + (i // 4) * 30, 30, 30, '#f2a516', 0, 'opacity=".55"')
b += pencil(640, 480, -35) + T(380, 450, 'count the squares')
put(U, 'setup.e1.1', b)
b = table(470, '#35406a')
b += stack(240, 420, 130, 4) + g(rect(-170, -8, 340, 16, PAPER, 2), 440, 405, 1, -16) 
b += phone(310, 170, 0, 1.0) if False else ''
b += g(phone(0, 0, 0, 1), 360, 150, 1, 0)
b += beam([(345, 172), (375, 172), (580, 430), (270, 330)], '#fff3a0', .45)
b += g(el(0, 0, 90, 28, '#fff3a0') + el(0, 0, 90, 28, 'none'), 450, 378, 1, -16)
b += T(400, 560, 'page propped up: a longer patch')
put(U, 'setup.e1.2', b, DIM)

U = 'sci.weather.monsoon-and-oceans.L4'
b = table(330, '#d9c9a3') + rect(0, 0, 800, 60, '#bdb6a6', 0, 'opacity=".5"') + T(120, 55, 'shade of the room')
b += bowl(160, 420, 150, 80, STEEL, .6) + bowl(330, 420, 150, 80, STEEL, .4)
b += rect(480, 340, 270, 200, PAPER, 4) + ''.join(thin(480, 340 + i * 40, 750, 340 + i * 40, 2, '#9bb7d4') for i in range(1, 5)) + thin(615, 340, 615, 540, 2, '#9bb7d4') + thin(547, 340, 547, 540, 2, '#9bb7d4') + thin(682, 340, 682, 540, 2, '#9bb7d4')
b += pencil(600, 570, 0, .8) if False else pencil(560, 580, -5, .7)
b += T(245, 500, 'two bowls')
put(U, 'setup.e1.3', b)
b = table(300)
b += plate_(180, 420, 220, 90) + el(180, 420, 70, 26, '#bfe3f5') + plate_(620, 420, 220, 90) + el(620, 420, 70, 26, '#bfe3f5')
b += thin(180, 520, 620, 520, 4) + thin(180, 508, 180, 532, 4) + thin(620, 508, 620, 532, 4) + T(400, 565, '1 metre apart')
b += T(180, 345, 'wet patch') + T(620, 345, 'wet patch')
put(U, 'setup.e2.0', b)
b = table(300)
b += plate_(150, 410, 200, 82) + el(150, 410, 8, 5, '#bfe3f5') + plate_(450, 410, 200, 82) + el(450, 410, 36, 14, '#bfe3f5')
b += T(150, 480, 'fanned: nearly gone') + T(450, 480, 'still: half size')
b += clock(670, 410, 55)
put(U, 'setup.e2.2', b)

U = 'sci.weather.natural-events.L4'
b = table(470)
b += stack(150, 470, 120, 2)
b += g(rect(-220, -12, 440, 24, STEEL, 12), 360, 420, 1, 9)
sp = ''
for i in range(4):
    sp += g(rect(-34, -22, 68, 34, YEL, 8) + ''.join(dot(-22 + (k * 11) % 44, -10 + (k * 7) % 14, 2.5, '#c99a1a') for k in range(5)), 205 + i * 84, 388 + i * 13, 1, 9)
b += sp
b += g(path('M-30,-40 L50,-40 L50,30 L-30,30 Z', '#6cb3e8') + path('M50,-30 Q80,-30 78,0 Q74,24 50,22', 'none'), 170, 250, 1, -50)
b += f'<path d="M122 282 Q125 330 140 380" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>'
b += T(500, 300, 'four sponges on a tilted plate')
put(U, 'setup.e1.2', b)
def heap(x, yb, w, h): return path(f'M{x-w/2},{yb} Q{x-w*.28},{yb-h} {x},{yb-h} Q{x+w*.28},{yb-h} {x+w/2},{yb} Z', '#7a5230')
b = table(470, '#d9c9a3') + heap(400, 470, 420, 230)
b += ''.join(dot(300 + (k * 41) % 200, 300 + (k * 29) % 140, 4, '#4a3018') for k in range(10))
b += path('M400,240 L392,270 L404,292 L394,322', 'none', 'style="stroke-width:4"')
b += g(el(40, 0, 36, 14, STEEL) + rect(-60, -4, 90, 8, STEEL, 4), 370, 150, 1, 25) + f'<path d="M424 175 Q440 195 410 238" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>' + drop(450, 215, .5)
b += T(400, 540, 'water at the top: a crack starts')
put(U, 'setup.e2.1', b)
b = table(470, '#d9c9a3') + heap(400, 470, 420, 230)
b += ''.join(dot(300 + (k * 41) % 200, 300 + (k * 29) % 140, 4, '#4a3018') for k in range(10))
for (x, y, rot) in ((340, 300, -30), (400, 250, 5), (455, 296, 28), (300, 380, -50), (500, 385, 50), (400, 330, 0)):
    b += g(line([(0, 0), (-5, -40)], 5, 'stroke="#6b9c2f"') + line([(0, 0), (5, -48)], 5, 'stroke="#6b9c2f"') + line([(0, 0), (14, -36)], 5, 'stroke="#6b9c2f"'), x, y, 1, rot)
b += T(400, 540, 'dry grass pushed in like roots')
put(U, 'setup.e2.2', b)

U = 'sci.weather.weather.L4'
def cloth_sq(x, y, rot=0): return g(rect(-46, -36, 92, 72, '#9ccbf0', 4) + ''.join(thin(-46 + i * 23, -36, -46 + i * 23, 36, 2, '#fff') for i in range(1, 4)) + ''.join(thin(-46, -36 + i * 24, 46, -36 + i * 24, 2, '#fff') for i in range(1, 3)), x, y, 1, rot)
def pot_inv(x, yb, w=170): return path(f'M{x-w/2},{yb} L{x-w/2+10},{yb-130} L{x+w/2-10},{yb-130} L{x+w/2},{yb} Z', STEEL) + el(x, yb, w / 2, 14, '#aab2c2') + rect(x - 28, yb - 150, 56, 20, '#4a4f5e', 6)
b = table(300)
for x in (110, 370, 630): b += plate_(x, 400, 170, 64) + cloth_sq(x, 396)
b += pot_inv(540, 420, 120).replace('', '') if False else ''
b += g(pot_inv(0, 0, 110), 500, 480, .75)
b += thin(110, 530, 630, 530, 3) + thin(110, 518, 110, 542, 3) + thin(370, 518, 370, 542, 3) + thin(630, 518, 630, 542, 3)
b += T(240, 570, 'about 1 m') + T(500, 570, 'about 1 m')
b += T(110, 350, '1') + T(370, 350, '2') + T(630, 350, '3')
put(U, 'setup.e1.0', b)
b = table(440)
b += plate_(400, 520, 330, 100) + cloth_sq(400, 512, 0).replace('<g transform="translate(400 512)', '<g transform="translate(400 512) scale(1.6)')
b += g(el(40, 0, 20, 10, STEEL) + rect(-70, -3, 90, 6, STEEL, 3), 340, 270, 1, 30)
b += drop(366, 330, .7) + drop(400, 400, .6)
b += T(150, 150, '2 teaspoons') + dot(130, 190, 10, BLUE) + dot(170, 190, 10, BLUE)
put(U, 'setup.e1.1', b)
b = table(380, '#d9c9a3')
b += rect(560, 60, 200, 230, '#bfe3f5', 4) + thin(660, 60, 660, 290, 5) + thin(560, 175, 760, 175, 5) + sun if False else ''
b += rect(560, 60, 200, 230, '#bfe3f5', 4) + thin(660, 60, 660, 290, 5) + thin(560, 175, 760, 175, 5) + circ(710, 110, 22, YEL) + T(660, 322, 'open window')
b += plate_(130, 470, 200, 70) + g(pot_inv(0, 0, 130), 130, 470, 1) + plate_(380, 470, 200, 70) + cloth_sq(380, 466) + plate_(650, 470, 200, 70) + cloth_sq(650, 466)
b += T(130, 545, 'covered') + T(380, 545, 'open') + T(650, 545, 'by the window')
put(U, 'setup.e1.2', b.replace(g(pot_inv(0, 0, 130), 130, 470, 1), g(pot_inv(0, 0, 130), 130, 480, 1)))
b = table(520, '#d9c9a3')
b += path('M250,80 L550,80 L520,500 L280,500 Z', STEEL) + el(400, 80, 150, 20, '#e7eaf0')
b += path('M262,80 L538,80 L534,250 L266,250 Z', '#e9eef4', 'opacity=".7"')
import random
rnd = random.Random(4)
for k in range(110): b += circ(round(rnd.uniform(285, 515)), round(rnd.uniform(110, 260)), 1.8, '#9fb4cf').replace(f'fill="#9fb4cf"', 'fill="#fff"').replace('class="o"', 'style="stroke:#8fa4c4;stroke-width:1"')
for (x, y) in ((330, 300), (440, 340), (370, 400), (480, 280)): b += drop(x, y, .6)
b += T(640, 170, 'thin mist') + T(630, 350, 'tiny drops')
put(U, 'setup.e2.2', b)

U = 'sci.what-is-real.other-minds.L4'
b = table(330)
b += tumbler(340, 420, 100, 200, STEEL) + tumbler(470, 420, 100, 200, STEEL)
b += rect(260, 270, 270, 160, '#4a8cc4', 6) + rect(272, 282, 246, 136, '#6fb0e0', 4) + T(395, 360, 'book')
b += el(640, 500, 36, 28, YEL, -14) + circ(700, 540, 26, '#e1b84a') + T(640, 555, 'lemon') + T(700, 590, 'coin')
b += circ(150, 490, 24, '#9aa0ab') + circ(150, 490, 8, RED) + T(150, 545, 'dot underneath') 
put(U, 'setup.e1.0', b)
b = rect(120, 40, 560, 520, PAPER, 6)
b += T(260, 90, 'round 1', 't') + T(540, 90, 'round 2', 't') + thin(400, 60, 400, 540, 3)
for i in range(10):
    y = 135 + i * 41
    b += thin(140, y + 16, 660, y + 16, 1.5, '#9bb7d4')
    for col, base in ((0, 200), (1, 480)):
        ok = (i * 7 + col * 3) % 3 != 0
        b += T(base, y + 10, '&#10003;' if ok else '&#10007;', 't').replace('class="t"', 'class="t" style="fill:' + ('#3a9a3a' if ok else RED) + '"')
put(U, 'setup.e1.3', b)
b = rect(0, 0, 800, 600, '#d7e8f2', 0) + rect(60, 40, 680, 120, '#bfe3f5', 4) + thin(400, 40, 400, 160, 6) + thin(60, 100, 740, 100, 6) + sun if False else ''
b = rect(0, 0, 800, 600, '#fff6e0', 0) + rect(60, 40, 680, 120, '#bfe3f5', 4) + thin(400, 40, 400, 160, 6) + circ(600, 90, 26, YEL) + T(230, 110, 'window')
b += rect(0, 170, 800, 60, '#c8935a', 0) + T(120, 212, 'sill') 
def plant_top(cx, cy, tip=0):
    s = circ(cx, cy, 60, '#b5632f') + circ(cx, cy, 48, '#7a5230')
    for ang in (-70, -35, 0, 35, 70):
        s += g(el(0, -62, 20, 46, GREEN, 0), cx, cy, 1, ang * .55 + (0 if ang else 0))
    s += g(el(0, -90, 18, 38, '#5fae4a', 0), cx, cy, 1, 0)
    return s
b += plant_top(400, 420) + g('', 0, 0)
b += thin(400, 330, 400, 250, 5, '#f2a516') + poly([(384, 258), (416, 258), (400, 236)], '#f2a516') + T(400, 560, 'leaves face the window')
put(U, 'setup.e2.0', b)
b = ''
for i, (x, tipd) in enumerate(((140, 0), (400, 12), (660, 28))):
    b += rect(x - 120, 120, 240, 360, PAPER, 6) + rect(x - 120, 120, 240, 28, '#bfe3f5', 6) + T(x, 275 - 140 + 4 + 8, 'window') .replace('s', 's', 1)
    b += circ(x, 400, 46, '#b5632f') + circ(x, 400, 35, '#7a5230')
    for ang in (-60, -20, 20, 60): b += g(el(0, -50, 14, 34, GREEN), x, 400, 1, ang)
    b += g(el(0, -52, 12, 32, '#5fae4a'), x, 400, 1, 180 - tipd * 5 if False else 0)
    b += g(path(f'M0,0 Q{tipd},-40 {tipd*0.6},-{70 + tipd}', 'none', 'style="stroke:#3f7a2a;stroke-width:6"') + g(el(0, 0, 8, 18, '#8fd14f'), tipd * .6, -(76 + tipd), 1, 0), x, 400, 1, 0)
    b += T(x, 520, f'day {i + 1}')
put(U, 'setup.e2.2', b)

U = 'sci.what-is-real.perception-and-reality.L4'
def shadow_scene(rot, shape):
    b = rect(0, 0, 800, 600, '#e9eef4', 0)
    b += T(250, 60, 'from above', 's') + T(620, 60, 'on the front of the cloth', 's')
    b += torch(70, 300, 0, .9) + beam([(150, 282), (150, 318), (440, 300 + 90), (440, 210)], '#fff3a0', .5)
    if shape == 'round':
        tum = path('M0,-50 L0,50 L110,34 L110,-34 Z', STEEL)
        tum = g(tum, 0, 0, 1, 0)
        b += g(path('M-55,-40 L-55,40 L55,28 L55,-28 Z', STEEL) + el(-55, 0, 8, 40, '#e7eaf0'), 300, 300, 1, 0)
    else:
        b += g(path('M-40,-40 L-40,40 L40,28 L40,-28 Z', STEEL) , 290, 300, 1, 90)
    b += rect(430, 180, 14, 240, '#6cb3e8', 3) + el(437, 120, 0, 0, 'none')
    b += rect(520, 130, 200, 340, '#9ccbf0', 6)
    if shape == 'round': b += circ(620, 300, 55, '#3a3f55')
    else: b += rect(582, 230, 76, 140, '#3a3f55', 4)
    b += T(437, 450, 'cloth', 's')
    return b
put(U, 'setup.e1.1', shadow_scene(0, 'round').replace('class="s" x="437" y="450"', 'class="s" x="437" y="460"') + T(300, 400, 'tumbler end-on') if False else shadow_scene(0, 'round') + T(280, 400, 'tumbler end-on'))
put(U, 'setup.e1.2', shadow_scene(0, 'rect') + T(280, 400, 'a quarter turn'))
b = rect(120, 40, 560, 520, PAPER, 6)
b += T(400, 85, 'tumbler shadow', 't')
b += T(300, 128, 'guess', 's') + T(400, 128, 'guess', 's') + T(500, 128, 'ticks', 's') + T(600, 128, 'ticks', 's') if False else ''
b += T(220, 125, 'guess 1') + T(340, 125, 'guess 2') + T(470, 125, 'tick 1') + T(580, 125, 'tick 2')
for i in range(10):
    y = 150 + i * 39
    b += thin(140, y, 660, y, 2, '#9bb7d4')
    for x in (180, 300, 430, 540): b += rect(x, y + 6, 70, 26, 'none', 4, 'style="stroke-width:2"')
put(U, 'setup.e1.3', b)
b = table(330, '#bfe3f5') if False else rect(0, 0, 800, 600, '#fff6e0', 0)
b += rect(200, 300, 400, 20, WATER, 0, 'opacity=".0"')
b += path('M170,320 L630,320 Q620,520 400,525 Q180,520 170,320 Z', '#cfe9f6') + path('M180,350 L620,350 Q612,515 400,520 Q188,515 180,350 Z', WATER)
b += el(400, 320, 230, 20, '#eef9ff') + el(400, 350, 220, 12, '#9ad0ee')
b += circ(345, 490, 24, '#e1b84a')
b += thin(345, 490, 405, 352, 4, INK) + thin(405, 352, 517, 172, 4, INK)
b += dash(405, 352, 405, 230, 3, GREY) + dash(405, 352, 345, 449, 3, GREY) + circ(345, 449, 24, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:6 5;opacity:.6"')
b += eye(540, 140, 1.1) + T(245, 445, 'looks higher') + T(345, 548, 'coin') + T(620, 150, 'eye') + T(160, 300, 'air') + T(160, 400, 'water') + T(392, 250, 'normal', 's', 'end')
put(U, 'setup.e2.3', b)

U = 'sci.electricity.switches.L3'
def lit_circuit(x, lit, obj):
    b = rect(x - 130, 330, 260, 18, '#d9d9e0', 4, 'style="stroke-width:0"') if False else ''
    b += rect(x - 120, 300, 240, 140, 'none', 6, 'style="stroke:#2a2f45;stroke-width:0"')
    b += f'<path d="M{x-120} 440 L{x-120} 300 L{x-40} 300 M{x+40} 300 L{x+120} 300 L{x+120} 440" fill="none" stroke="#1f2440" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<path d="M{x-120} 440 L{x-120} 300 L{x-40} 300 M{x+40} 300 L{x+120} 300 L{x+120} 440" fill="none" stroke="#e1e5ec" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    b += rect(x - 150, 420, 70, 90, '#4aa356', 6) + T(x - 115, 480, '+', 't') + rect(x - 134, 408, 28, 14, '#b9b9c0', 3)
    b += f'<path d="M{x-80} 470 L{x+120} 470 L{x+120} 440" fill="none" stroke="#1f2440" stroke-width="16" stroke-linecap="round"/><path d="M{x-80} 470 L{x+120} 470 L{x+120} 440" fill="none" stroke="#e1e5ec" stroke-width="9" stroke-linecap="round"/>'
    glow = ''.join(thin(x + math.cos(a) * 52, 220 + math.sin(a) * 52, x + math.cos(a) * 74, 220 + math.sin(a) * 74, 5, '#f2a516') for a in [k * math.pi / 4 for k in range(8)]) if lit else ''
    b += glow + path('M-24,0 Q-52,-32 -30,-62 Q0,-90 30,-62 Q52,-32 24,0 Z', '#fff3a0' if lit else '#d8dde6').replace('<path', f'<path transform="translate({x} 268)"') + rect(x - 22, 268, 44, 30, GREY, 4)
    return b + obj
spoon = g(rect(-4, -5, 150, 10, STEEL, 4) + el(-24, 0, 30, 18, STEEL), 0, 0, 1, 0)
b = lit_circuit(200, True, g(rect(-4, -5, 110, 10, STEEL, 4) + el(-28, 0, 26, 15, STEEL), 160, 286, 1, 0))
b += lit_circuit(600, False, rect(555, 276, 100, 20, '#e8593b', 3) + ''.join(thin(565 + i * 10, 276, 565 + i * 10, 284 if i % 5 else 290, 2) for i in range(9)))
b += T(200, 560, 'steel spoon') + T(600, 560, 'plastic ruler')
put(U, 'setup.e2.1', b)

U = 'sci.energy.using-the-sun.L3'
def blk_tumbler(x, yb, w=96, h=130):
    return path(f'M{x-w/2},{yb-h} L{x+w/2},{yb-h} L{x+w*.4},{yb} L{x-w*.4},{yb} Z', '#2a2f3d') + el(x, yb - h, w / 2, 8, '#3a3f4e') + rect(x + 6, yb - h - 78, 10, 100, PAPER, 5) + rect(x + 8, yb - h - 30, 6, 50, RED, 0)
def sunbox(x, yb, w=250, h=190):
    return rect(x - w / 2, yb - h, w, h, '#c8935a', 4) + rect(x - w / 2 + 16, yb - h + 16, w - 32, h - 32, '#a7743f', 3)
b = table(420, '#d9c9a3')
b += blk_tumbler(160, 470) + T(160, 520, 'on the table') + sunbox(520, 500) + blk_tumbler(520, 480) + T(520, 545, 'inside the box')
put(U, 'setup.e1.1', b)
b = rect(0, 0, 800, 600, '#e6dcc4', 0)
b += poly([(260, 190), (780, 150), (780, 280), (260, 250)], '#b7ad96') if False else ''
b += poly([(300, 200), (800, 190), (800, 330), (300, 320)], '#b9b098', ) 
b += rect(180, 180, 140, 150, '#c8935a', 4) + rect(176, 190, 12, 130, '#2a2f3d', 2) + T(250, 260, 'box') 
b += poly([(188, 190), (188, 320), (150, 360), (150, 150)], '#f2a516', ) if False else ''
for k in range(5): b += thin(30, 150 + k * 50, 160, 150 + k * 50 + 0, 4, '#f2a516') + poly([(160, 142 + k * 50), (176, 150 + k * 50), (160, 158 + k * 50)], '#f2a516')
b += sun_ if False else ''
b += circ(60, 90, 30, '#ffd84a') + T(60, 50, 'Sun')
b += T(550, 270, 'shadow')
b += rect(330, 450, 120, 46, '#efe9dd', 3, 'transform="rotate(-6 390 473)"') + tumbler(390, 450, 60, 90, STEEL) + T(390, 540, 'on folded newspaper')
put(U, 'setup.e1.2', b)

U = 'sci.body.how-we-breathe.L3'
b = rect(0, 0, 800, 600, '#fff6e0', 0)
b += path('M330,170 L470,170 L470,200 Q520,250 520,300 L520,470 L280,470 L280,300 Q280,250 330,200 Z', GLASS) + rect(322, 130, 156, 44, '#bcd0dc', 6) + rect(310, 118, 180, 20, '#5a7fb0', 6)
b += path('M370,174 Q300,230 340,320 Q400,400 460,320 Q500,230 430,174 Z', '#f08aa8') + el(400, 140, 56, 10, '#f08aa8')
b += path('M270,470 Q400,540 530,470 Q400,500 270,470 Z', '#d9a3b8') + rect(268, 458, 264, 14, '#555a6b', 6)
b += T(400, 75, 'balloon inside', 's') + T(620, 440, 'stretched sheet') + T(150, 440, 'rubber band') + dash(190, 450, 262, 466, 3) + dash(600, 450, 540, 480, 3)
put(U, 'setup.e1.0', b)

# ---------- kits (flat-lays) from l45_h162 ----------
def main():
    os.makedirs(sys.argv[1], exist_ok=True)
    res = dict(out)
    res.update(l45_h162.build(sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/s/794424003747/scratchpad/h/h384.txt'))
    for k, v in res.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(res), 'drawn')

if __name__ == '__main__': main()

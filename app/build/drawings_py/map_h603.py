"""Code-drawn set-up and 'spot it' pictures (batch h603) for Science units. Flat diagrams of everyday things, no people.
python3 app/build/drawings_py/map_h603.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js, then add with add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK
OCEAN, LAND, COAST, NIGHT = '#bfe3f5', '#9ad07a', '#3d6b3a', '#1f2a5c'
RED, ORG, YEL, PURPLE, BLUE = '#e8593b', '#f28c28', '#f6c744', '#8a4fb3', '#4aa3df'
GREEN, TAN, SAND, BROWN, W = '#5fae4a', '#e3d3a0', '#ece3c8', '#a0693a', '#ffffff'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def thickline(ps, col, w=4, dash=None, extra=''):
    return (f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + f' {extra}/>')
def arrowl(ps, col=INK, w=4, dash=None):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); L = 11 + w * 2
    head = [(x1, y1), (x1 - L * math.cos(a - .45), y1 - L * math.sin(a - .45)), (x1 - L * math.cos(a + .45), y1 - L * math.sin(a + .45))]
    return thickline(ps[:-1] + [(x1 - L * .6 * math.cos(a), y1 - L * .6 * math.sin(a))], col, w, dash) + f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, WATER, GREY, LGREY, PAPER, SKIN = '#fff6e0', '#7fb7e6', '#9aa0b4', '#d9dce6', '#fffdf5', '#e9b48a'
TICK, CROSS, WARN = '#2a9d5c', '#d7263d', '#e08a1e'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s): return T(400, 40, s, 't')
def txt(x, y, s, size=21, col=INK, a='middle', w=600, extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:{5 if size < 40 else 0}px;stroke-linejoin:round" {extra}>{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600, extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}" {extra}>{s}</text>'
def tick(x, y, s=1): return pth(f'M{x-14*s},{y} L{x-4*s},{y+11*s} L{x+16*s},{y-14*s}', 'none', 7 * s, f'style="stroke:{TICK}"').replace(f'stroke="{INK}"', f'stroke="{TICK}"')
def cross(x, y, s=1): return ln(x - 12 * s, y - 12 * s, x + 12 * s, y + 12 * s, CROSS, 7 * s) + ln(x + 12 * s, y - 12 * s, x - 12 * s, y + 12 * s, CROSS, 7 * s)
def tilde(x, y): return pth(f'M{x-16},{y} q8,-12 16,0 t16,0', 'none', 6).replace(f'stroke="{INK}"', f'stroke="{WARN}"')
def sun(x, y, r=36):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+8):.0f}" y1="{y+math.sin(a)*(r+8):.0f}" x2="{x+math.cos(a)*(r+24):.0f}" y2="{y+math.sin(a)*(r+24):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a')
def stopwatch(x, y, r, label=None, sweep=None):
    b = rect(x - 9, y - r - 20, 18, 12, '#c9ced9', 3) + circ(x, y, r, W) + ''.join(ln(x + math.sin(k * math.pi / 6) * r * .78, y - math.cos(k * math.pi / 6) * r * .78, x + math.sin(k * math.pi / 6) * r * .92, y - math.cos(k * math.pi / 6) * r * .92, INK, 2.5) for k in range(12))
    if sweep is not None:
        a = math.radians(sweep); b += f'<path d="M{x},{y} L{x},{y-r*.8} A{r*.8},{r*.8} 0 {1 if sweep>180 else 0} 1 {x+math.sin(a)*r*.8:.1f},{y-math.cos(a)*r*.8:.1f}Z" fill="#f6c744" fill-opacity=".75"/>' + ln(x, y, x + math.sin(a) * r * .8, y - math.cos(a) * r * .8, RED, 4) + circ(x, y, 4, INK, 1)
    return b
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int(h // 46)): b += ln(x + 10, y + 36 + k * 46, x + w - 10, y + 36 + k * 46, '#c9d8ee', 1.5)
    b += ''.join(circ(x + 10, y + 24 + k * 56, 6, '#d9dce6', 2.5) for k in range(int((h - 20) // 56)))
    return b
def pencil(x, y, ang=0, L_=110):
    return (f'<g transform="translate({x} {y}) rotate({ang})">' + rect(0, -9, L_, 18, '#f6c744', 3.5) + poly([(0, -9), (-28, 0), (0, 9)], '#f3d9b0', 3.5)
            + poly([(-28, 0), (-17, -4), (-17, 4)], INK, 1) + rect(L_, -9, 16, 18, '#e8798a', 3.5) + '</g>')
def table(x, y, colw, rowh, nrows, heads, fill='#ffffff', head_fill='#dfe9f7', size=21, first_left=True):
    """grid; returns svg and a function giving the centre of cell (r, c) (r=0 header)"""
    w = sum(colw); b = rect(x, y, w, rowh * nrows, fill, 4)
    b += rect(x, y, w, rowh[0] if isinstance(rowh, list) else rowh, head_fill, 4)
    cx = x
    for i, cw in enumerate(colw):
        if i: b += ln(cx, y, cx, y + rowh * nrows, INK, 3)
        cx += cw
    for r in range(1, nrows): b += ln(x, y + r * rowh, x + w, y + r * rowh, INK, 3)
    cols = []; cx = x
    for cw in colw: cols.append(cx + cw / 2); cx += cw
    return b, (lambda r, c: (cols[c], y + r * rowh + rowh / 2))
def cube(x, y, s, col='#d5eefb'):
    return rect(x - s / 2, y - s / 2, s, s, col, 3, 3) + ln(x - s / 2 + 5, y - s / 2 + 8, x - s / 2 + 5, y, W, 3)
def hand(x, y, s=1, rot=0):
    """a plain hand (back), fingers up, wrist at the bottom: simple shapes"""
    b = rect(-22, -4, 44, 56, SKIN, 3.5, 12)
    for i, (fx, fh) in enumerate(((-17, 40), (-6, 48), (5, 46), (16, 38))): b += rect(fx - 5, -fh, 10, fh + 6, SKIN, 3.5, 5)
    b += poly([(-22, 22), (-40, 6), (-33, -4), (-18, 8)], SKIN, 3.5)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def finger(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-11, 0, 22, 90, SKIN, 3.5, 11) + f'<path d="M-6,22 q6,-8 12,0" fill="none" stroke="{INK}" stroke-width="2"/></g>'
def person(x, y, s=1, col='#4a6fa5'):
    """simple pictogram: round head, rounded body, no face"""
    return f'<g transform="translate({x} {y}) scale({s})">' + circ(0, -46, 11, col, 3) + rect(-13, -32, 26, 38, col, 3, 10) + rect(-12, 4, 10, 24, col, 3, 4) + rect(2, 4, 10, 24, col, 3, 4) + '</g>'
def phone(x, y, w, h, screen='#e8f1ff'):
    return rect(x, y, w, h, '#2b2f45', 4, 18) + rect(x + 9, y + 24, w - 18, h - 48, screen, 2.5, 4) + circ(x + w / 2, y + h - 12, 5, '#6a6f8a', 1.5)
def fish(x, y, s=1, parts=('stripes', 'eye', 'fin', 'tail'), col='#f2a53c'):
    b = ''
    if 'tail' in parts: b += poly([(46, 0), (86, -28), (86, 28)], col, 3.5)
    b += elp(0, 0, 54, 32, col, 3.5)
    if 'fin' in parts: b += poly([(-6, -30), (12, -56), (28, -28)], '#e8793b', 3.5)
    if 'stripes' in parts: b += ''.join(pth(f'M{sx},-26 q-8,26 0,52', 'none', 5, 'style="stroke:#1f2440"') for sx in (-14, 8, 30))
    if 'eye' in parts: b += circ(-32, -6, 6, W, 2.5) + circ(-31, -6, 2.5, INK, 1)
    if 'spots' in parts: b += ''.join(circ(sx, sy, 5, '#7a2f8a', 1.5) for sx, sy in ((-12, 8), (12, -8), (22, 12)))
    if 'fin2' in parts: b += poly([(-10, 28), (4, 52), (22, 28)], '#e8793b', 3.5)
    if 'bump' in parts: b += circ(-4, -36, 10, '#7a2f8a', 3)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def alpha(col, a): return col
def table_top(y=470, h=24): return rect(20, y, 760, h, '#c9a778', 4) + rect(20, y + h, 760, 100, '#a98456', 4)
def tumbler(x, y, w, h, fill=None, level=1.0, wall='#cfd6e4', steel=False):
    """x,y = top-centre; slightly tapered"""
    top, bot = w / 2, w / 2 * .78
    b = ''
    if fill: 
        ly = y + h * (1 - level)
        tl = top - (top - bot) * (1 - level) * 0 
        wl = bot + (top - bot) * (level)
        b += poly([(x - wl, ly), (x + wl, ly), (x + bot, y + h), (x - bot, y + h)], fill, 0)
    body_col = '#c4cad6' if steel else 'none'
    b += f'<path d="M{x-top},{y} L{x-bot},{y+h} L{x+bot},{y+h} L{x+top},{y}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>'
    return b
def steel_tumbler(x, y, w, h):
    top, bot = w / 2, w / 2 * .8
    return (poly([(x - top, y), (x + top, y), (x + bot, y + h), (x - bot, y + h)], '#c4cad6', 4.5)
            + poly([(x - top + 10, y + 8), (x - top + 22, y + 8), (x - bot + 20, y + h - 8), (x - bot + 10, y + h - 8)], '#eef1f7', 0) + elp(x, y, top, 8, '#aeb5c4', 3.5))
def drops(x, y, n=1, s=1): return ''.join(f'<path d="M{x+i*0},{y} q-{6*s},{10*s} 0,{14*s} q{6*s},-{4*s} 0,-{14*s}z" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>' for i in range(n))
def drop(x, y, s=1): return f'<path d="M{x},{y-12*s} q-{9*s},{14*s} 0,{20*s} q{9*s},-{6*s} 0,-{20*s}z" fill="#8fc8f0" stroke="{INK}" stroke-width="2.5"/>'

def clip(x, y, rot=0, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + pth('M0,0 h40 a12,12 0 0 1 0,24 h-52 a8,8 0 0 1 0,-16 h36', 'none', 4) + '</g>'
def shift(b, dy): return f'<g transform="translate(0 {dy})">{b}</g>'
def label(x, y, s, size=22): return txt(x, y, s, size)
def lead(x1, y1, x2, y2): return arrowl([(x1, y1), (x2, y2)], INK, 3.5)
def banner(s): return title(s)

# ---------- magnets ----------
U = 'sci.magnets.magnets-and-materials.L4'
b = rect(60, 90, 330, 430, '#eef1f7', 5, 10) + rect(100, 150, 26, 130, '#c4cad6', 4, 10)
b += rect(390, 90, 30, 430, '#3b3f55', 5) + rect(420, 90, 90, 430, '#b9c0d0', 5)
b += label(225, 340, 'fridge door', 26) + label(225, 372, '(its edge, seen from the front)', 18)
b += label(630, 150, 'thin rubber seal', 24) + label(630, 180, 'with a magnetic strip inside', 18) + lead(560, 190, 428, 240)
b += label(630, 400, 'paper clip', 24) + lead(580, 400, 482, 418)
b += clip(432, 410, 0, 1.0)
b += label(465, 560, 'steel fridge body', 18)
put(U, 'spot.0', b + banner('A paper clip clings to the seal'))

U = 'sci.magnets.magnets-and-materials.L4'
# loudspeaker from the side, cut open: box, cone widening to the front, round magnet at the back
b = rect(70, 150, 420, 300, '#6b4a33', 5, 12)
b += poly([(250, 270), (250, 330), (470, 440), (470, 160)], '#e9dcc0', 5)   # paper cone
b += rect(190, 250, 60, 100, '#2b2f45', 5, 6) + rect(150, 270, 40, 60, '#8c93a6', 4, 4)   # magnet block + back plate
b += rect(110, 280, 40, 40, '#c9a778', 3) 
b += label(400, 500, 'speaker box, cut open (side view)', 20)
b += label(620, 190, 'paper cone', 24) + lead(580, 200, 440, 215)
b += label(650, 360, 'black round magnet', 24) + label(650, 390, 'behind the cone', 20) + lead(570, 370, 258, 310)
b += label(300, 120, 'sound comes out this way', 18).replace('x="300"', 'x="520"') + arrowl([(500, 130), (620, 130)], INK, 4)
put(U, 'spot.2', b + banner('Inside an old loudspeaker'))

# ---------- lattice tower ----------
U = 'sci.making-things.houses-and-shelter.L3'
b = rect(120, 440, 560, 130, '#c9ced9', 5) + ''.join(rect(150 + i * 90, 470, 40, 55, '#e8f1ff', 3) for i in range(6)) + rect(120, 430, 560, 14, '#9aa0b4', 4)
def tower(x0, y0, wb, wt, h, n):
    ys = [y0 - h * i / n for i in range(n + 1)]; ws = [wb + (wt - wb) * i / n for i in range(n + 1)]
    s = ''
    for i in range(n):
        xl0, xr0, xl1, xr1 = x0 - ws[i] / 2, x0 + ws[i] / 2, x0 - ws[i + 1] / 2, x0 + ws[i + 1] / 2
        s += ln(xl0, ys[i], xr1, ys[i + 1], INK, 4) + ln(xr0, ys[i], xl1, ys[i + 1], INK, 4)
    for i in range(n + 1): s += ln(x0 - ws[i] / 2, ys[i], x0 + ws[i] / 2, ys[i], INK, 4)
    s += ln(x0 - ws[0] / 2, ys[0], x0 - ws[-1] / 2, ys[-1], INK, 6) + ln(x0 + ws[0] / 2, ys[0], x0 + ws[-1] / 2, ys[-1], INK, 6)
    return s
b += tower(400, 430, 190, 40, 330, 6) + ln(400, 100, 400, 70, INK, 5) + circ(400, 66, 6, RED, 3)
b += label(620, 250, 'steel lattice tower', 24) + label(620, 280, 'crossed diagonals', 20) + lead(540, 290, 452, 340)
put(U, 'spot.0', b + banner('A lattice tower on a rooftop'))

# ---------- viruses: five sheets, each a slightly different copy ----------
U = 'sci.microorganisms.viruses.L4'
b = ''
random.seed(3)
base = [(0, 1), (1, 1), (2, 0), (0, 2), (1, 0), (2, 2)]
cols = ['#e8593b', '#4aa3df', '#f6c744', '#5fae4a', '#8a4fb3', '#f28c28']
order = [(0, 1, 2), (1, 0, 2), (2, 1, 0)]
for i in range(5):
    x = 40 + i * 148
    b += rect(x, 170, 126, 220, PAPER, 4, 6)
    for r in range(4):
        for c in range(3):
            k = r * 3 + c
            col = '#c9d8ee'
            b += rect(x + 14 + c * 32, 190 + r * 44, 24, 30, col, 2.5, 3)
    # copy errors: from sheet 2 on, each sheet changes one more mark than the one before
    for j in range(i):
        k = (j * 5 + 2) % 12; r, c = divmod(k, 3)
        b += rect(x + 14 + c * 32, 190 + r * 44, 24, 30, '#f6c744', 2.5, 3)
    b += txt(x + 63, 420, f'sheet {i + 1}', 21)
    if i: b += arrowl([(x - 18, 280), (x - 2, 280)], INK, 4)
b += txt(400, 100, 'Each sheet is copied from the one before.', 22)
b += txt(400, 480, 'Yellow marks: changes from sheet 1.', 22) + txt(400, 515, 'Small changes pile up along the row.', 22)
put(U, 'setup.a2.1', b + title('Five sheets, copy after copy'))

# ---------- ball with marks, gaps getting smaller ----------
U = 'sci.motion.describing-motion.L4'
b = rect(40, 400, 720, 18, '#c9a778', 4)
xs = [90]; gap = 130
while len(xs) < 9: xs.append(xs[-1] + gap); gap *= .72
for x in xs: b += ln(x, 372, x, 396, INK, 4)
for x0, x1 in zip(xs, xs[1:]): b += arrowl([(x0 + 10, 350), (x1 - 10, 350)], '#4aa3df', 3.5) if x1 - x0 > 40 else ''
b += circ(xs[-1], 368, 26, '#e8593b', 4) + pth(f'M{xs[-1]-18},{368-10} q18,-14 36,0', 'none', 3)
b += txt(400, 480, 'ball rolling slowly to a stop', 22) + txt(400, 515, 'the marks come closer and closer', 22)
put(U, 'spot.4', shift(b, -130) + title('A row of marks: gaps get smaller'))

# ---------- momentum: book slope, marble, ruler on smooth floor ----------
U = 'sci.motion.momentum.L4'
b = rect(20, 420, 760, 24, '#c9a778', 4) + rect(20, 444, 760, 100, '#a98456', 4)
for i in range(3): b += rect(60, 420 - 28 * (i + 1), 150, 28, ['#4aa3df', '#e8593b', '#5fae4a'][i], 4)
b += poly([(70, 336), (330, 420), (330, 408), (70, 322)], '#f3d9b0', 4)
b += circ(96, 316, 14, '#8a4fb3', 3.5)
b += rect(330, 380, 440, 30, '#f6c744', 4) + ''.join(ln(350 + k * 20, 380, 350 + k * 20, 380 + (16 if k % 5 == 0 else 9), INK, 2.5) for k in range(22))
b += txt(190, 180, 'book slope', 22) + lead(190, 192, 170, 345) + txt(94, 275, 'marble', 20) 
b += txt(550, 345, 'ruler along the smooth floor', 22) + arrowl([(360, 460), (700, 460)], INK, 4)
b += txt(530, 500, 'marble rolls this way', 20)
put(U, 'setup.a3.0', shift(b, -60) + title('Marble down the slope, along the ruler'))

# ---------- newton: tray floating in tub of water, card paddle ----------
U = 'sci.motion.newtons-laws.L5'
b = rect(110, 330, 480, 190, '#f6f8fc', 5, 14) + poly([(122, 380), (578, 380), (570, 508), (130, 508)], '#8fc8f0', 0)
b += pth('M122,380 q28,-10 57,0 t57,0 t57,0 t57,0 t57,0 t57,0 t57,0 t57,0', 'none', 3.5)
b += rect(110, 330, 480, 190, 'none', 5, 14)
b += rect(230, 350, 240, 26, '#f3d9b0', 4, 6) + rect(230, 330, 8, 26, '#f3d9b0', 3) + rect(462, 330, 8, 26, '#f3d9b0', 3)
b += txt(350, 300, 'plastic tray floating', 21) 
b += rect(620, 380, 130, 50, '#f6c744', 4, 3) + txt(685, 460, 'card paddle', 20)
b += txt(350, 560, 'tub of water', 22)
put(U, 'setup.a2.0', shift(b, -120) + title('A tray afloat and a card for a paddle'))

# ---------- speed: slips C, H, T at different distances from the chappal ----------
U = 'sci.motion.speed.L2'
b = rect(30, 330, 740, 160, '#e9dcc0', 4, 6)
# chappal (slipper) top view
b += elp(110, 400, 75, 32, '#e8793b', 4, -8) + poly([(70, 395), (125, 400), (150, 372), (100, 378)], '#c0584a', 3) + pth('M96,380 L132,404 M140,372 L132,404', 'none', 6)
b += txt(115, 460, 'chappal', 22)
for lab, x in (('C', 330), ('H', 480), ('T', 700)):
    b += rect(x - 30, 380, 60, 50, W, 4, 4) + plain(x, 418, lab, 34, w=800)
b += arrowl([(170, 405), (295, 405)], INK, 3, ) if False else ''
b += ln(160, 360, 700, 360, INK, 2.5, '8 8') + txt(430, 318, 'different distances from the chappal', 20)
b += txt(400, 540, 'three paper slips, laid out in a line', 21)
put(U, 'setup.a1.2', shift(b, -90) + title('Slips C, H and T at different distances'))

# ---------- rocks: dry sponge and tile on a tray, coloured water poured ----------
U = 'sci.planet-earth.rocks.L4'
b = poly([(60, 430), (740, 430), (710, 520), (90, 520)], '#c9ced9', 5)
b += rect(110, 350, 220, 80, '#f6c744', 4, 10) + ''.join(circ(130 + (i * 37) % 180, 372 + (i * 23) % 42, 7, '#d9a916', 2) for i in range(9))
b += rect(430, 396, 230, 34, '#e0d6c6', 4, 3) + ln(440, 404, 650, 404, W, 3)
b += txt(220, 335, 'dry sponge', 22) + txt(615, 380, 'tile', 22)
b += poly([(250, 140), (330, 140), (320, 215), (260, 215)], '#8fc8f0', 4) + pth('M260,215 q-10,30 -4,58 M300,215 q4,30 -2,60', 'none', 4, f'style="stroke:{BLUE}"').replace(f'stroke="{INK}"', f'stroke="{BLUE}"')
b += txt(290, 120, 'coloured water poured on', 20) + circ(256, 292, 6, BLUE, 2)
b += rect(110, 100, 0, 0, 'none', 0)
b += poly([(470, 150), (550, 150), (540, 225), (480, 225)], '#8fc8f0', 4) + pth('M490,225 q-8,40 -4,160 M530,225 q6,40 2,155', 'none', 4).replace(f'stroke="{INK}"', f'stroke="{BLUE}"')
b += txt(510, 130, 'same on the tile', 20)
put(U, 'setup.a6.0', b + title('A dry sponge and a tile, water poured on'))

# ---------- bhindi cut across ----------
U = 'sci.plants.flower-parts-and-sexes.L5'
b = rect(60, 380, 680, 150, '#f4f1ea', 5, 60) if False else circ(400, 320, 210, '#f4f1ea', 5)
cx, cy = 400, 320
ptsl = [(cx + 120 * math.sin(math.radians(a)), cy - 120 * math.cos(math.radians(a))) for a in range(0, 360, 72)]
b += poly([(cx + 130 * math.sin(math.radians(a)), cy - 130 * math.cos(math.radians(a))) for a in (0, 72, 144, 216, 288)], '#9fcf7a', 5)
b += ''.join(ln(cx, cy, *[(cx + 130 * math.sin(math.radians(a)), cy - 130 * math.cos(math.radians(a)))][0], '#5fae4a', 3) for a in range(0, 360, 72)) if False else ''
for a in range(0, 360, 72):
    am = math.radians(a + 36)
    x0, y0 = cx + 62 * math.sin(am), cy - 62 * math.cos(am)
    b += circ(x0, y0, 44, '#e3f1c8', 3.5)
    for k in range(4):
        t = math.radians(a + 36); px, py = x0 + (-math.cos(t)) * 0, y0
        sx = x0 + 22 * math.sin(t) * (k - 1.5) / 1.5 * -1 + 0
        b += circ(x0 + 18 * math.cos(t) * (k - 1.5) * .8 + 6 * math.sin(t) * (k % 2 - .5), y0 + 18 * math.sin(t) * (k - 1.5) * .8 - 6 * math.cos(t) * (k % 2 - .5), 6.5, '#7a8f3a', 2.5)
b += circ(cx, cy, 7, '#5fae4a', 2.5)
b += txt(680, 130, 'five chambers', 24) + lead(620, 140, 500, 220) 
b += txt(150, 540, 'seeds in rows', 24) + lead(230, 520, 340, 425)
b += txt(400, 580, 'a bhindi cut across, on a plate', 19)
put(U, 'setup.a1.0', b.replace('<circle cx="400" cy="320" r="210"', '<circle cx="400" cy="310" r="215"') + title('Cut a bhindi across'))

# ---------- four cuttings in four cups ----------
U = 'sci.plants.new-plants-without-seeds.L5'
b = table_top(430)
for i, lab in enumerate(('B1', 'B2', 'D1', 'D2')):
    x = 130 + i * 180
    b += poly([(x - 55, 330), (x + 55, 330), (x + 46, 430), (x - 46, 430)], '#e8f1ff', 4) + poly([(x - 52, 360), (x + 52, 360), (x + 46, 430), (x - 46, 430)], '#8fc8f0', 0)
    b += pth(f'M{x-52},360 L{x-46},430 L{x+46},430 L{x+52},360', 'none', 4)
    b += ln(x, 380, x, 190, '#5a8f3a', 7) + poly([(x, 240), (x - 40, 210), (x - 6, 262)], GREEN, 3.5) + poly([(x, 215), (x + 40, 190), (x + 8, 240)], GREEN, 3.5)
    b += rect(x - 30, 455, 60, 36, W, 3, 4) + plain(x, 482, lab, 24, w=800)
b += txt(400, 120, 'four cuttings, each in its own clear cup', 22)
put(U, 'setup.p1.0', b + title('Four cups, four labels'))

# ---------- pollination notebook: five days and foods ----------
U = 'sci.seeds-and-life-cycles.pollination.L4'
b = notebook(100, 80, 600, 460)
for i in range(5):
    y = 130 + i * 76
    b += plain(150, y + 10, f'Day {i + 1}', 26, a='start', w=800) + ln(280, y + 14, 660, y + 14, '#9aa0b4', 2.5)
b += txt(470, 112, 'foods eaten', 20) + pencil(650, 520, -35, 70)
put(U, 'setup.p1.1', b + title('A notebook page: five days of foods'))

# ---------- two boxes with rice ----------
U = 'sci.senses.perception.L5'
def box(x, y, w, h, fill, grains):
    s = rect(x, y, w, h, '#d9a066', 5, 4) + rect(x + 8, y + 8, w - 16, h - 16, '#f6ecd0', 3)
    return s
b = rect(20, 470, 760, 24, '#c9a778', 4)
b += rect(110, 360, 150, 110, '#d9a066', 5, 4) + rect(122, 372, 126, 90, '#f6ecd0', 3)
b += ''.join(elp(132 + (i * 17) % 104, 440 + (i * 7) % 18, 6, 2.5, W, 1.5, (i * 40) % 90) for i in range(14))
b += rect(380, 230, 350, 240, '#d9a066', 5, 4) + rect(392, 242, 326, 220, '#f6ecd0', 3)
b += ''.join(elp(405 + (i * 29) % 300, 255 + (i * 41) % 195, 7, 3, W, 1.5, (i * 40) % 90) for i in range(90))
b += txt(185, 340, 'small box', 24) + txt(555, 210, 'large box', 24) + txt(185, 530, 'a little rice', 21) + txt(555, 530, 'much more rice', 21)
put(U, 'setup.ch1.0', b + title('Two boxes, different amounts of rice'))

# ---------- dish antenna on a roof ----------
U = 'sci.sky.exploring-space.L4'
b = rect(60, 470, 680, 100, '#c9ced9', 5) + rect(60, 458, 680, 14, '#9aa0b4', 4)
b += poly([(340, 458), (440, 458), (415, 400), (365, 400)], '#9aa0b4', 4)
b += f'<path d="M180,150 Q250,420 400,400 Q560,380 600,180 Q430,330 180,150z" fill="#eef1f7" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += pth('M180,150 Q430,330 600,180', 'none', 5) + ln(390, 400, 390, 318, INK, 6)
b += ln(390, 280, 390, 240, INK, 5) if False else ''
b += ln(390, 318, 390, 300, INK, 5)
b += thickline([(395, 300), (460, 236), (480, 150)], INK, 6) + rect(466, 106, 28, 44, '#4aa3df', 4, 6) 
b += txt(230, 108, 'large curved dish', 24) + lead(250, 120, 290, 200)
b += txt(630, 90, 'small receiver on', 22) + txt(630, 116, 'an arm in front', 22) + lead(590, 126, 500, 140)
b += txt(400, 590, 'dish on a roof', 19) if False else ''
put(U, 'spot.6', b + title('A dish on a roof, a receiver in front'))

# ---------- Volcano / Impact sheets ----------
U = 'sci.sky.moons-asteroids-comets.L5'
b = ''
for x, lab, col in ((70, 'Volcano', '#f2b9a0'), (430, 'Impact', '#c9d8ee')):
    b += rect(x, 110, 300, 420, PAPER, 4, 8) + rect(x, 110, 300, 60, col, 4, 8) + plain(x + 150, 152, lab, 32, w=800)
    for k in range(5): b += rect(x + 30, 200 + k * 62, 240, 44, '#fff3c4', 3, 4) + ln(x + 44, 222 + k * 62, x + 240, 222 + k * 62, '#9aa0b4', 2.5) + ln(x + 44, 234 + k * 62, x + 190, 234 + k * 62, '#9aa0b4', 2.5) if k < 3 else ''
b += txt(400, 570, 'clue cards sorted onto the sheet they fit', 20)
put(U, 'setup.a3.1', b + title('Two sheets: Volcano and Impact'))

# ---------- ball covered with long pointed strips ----------
U = 'sci.space-time.space.L4'
cx, cy, R = 400, 320, 170
b = ''
n = 8
for i in range(n):
    a0 = math.pi * 2 * i / n
    ps = []
    for t in [k / 14 for k in range(15)]:
        lat = -math.pi / 2 + math.pi * t
        w = math.cos(lat) * (math.pi / n)
        ps.append((cx + R * math.cos(lat) * math.sin(a0 + w * 0 - 0.0) * 0, cy))
    break
b += circ(cx, cy, R, '#e8f1ff', 5)
for i in range(7):
    k = (i - 3) / 3.5
    xl = R * math.sin(k * 1.35)
    b += f'<path d="M{cx},{cy-R} Q{cx+xl*1.45:.1f},{cy} {cx},{cy+R}" fill="none" stroke="{INK}" stroke-width="3.5"/>'
strips = [(-2.6, '#f6c744'), (-1.7, '#f6c744')]
for k0, k1, col in ((-.55, -.1, '#f28c28'), (-.1, .35, '#f6c744')):
    d = f'M{cx},{cy-R+2} Q{cx+R*math.sin(k0*1.35)*1.45:.1f},{cy} {cx},{cy+R-2} Q{cx+R*math.sin(k1*1.35)*1.45:.1f},{cy} {cx},{cy-R+2}z'
    b += f'<path d="{d}" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
b += txt(640, 200, 'long pointed strips,', 22) + txt(640, 228, 'like orange segments', 22) + lead(600, 240, 470, 290)
b += txt(400, 560, 'a ball half-covered by the strips', 21)
put(U, 'setup.ch1.1', b + title('Strips from pole to pole'))

# ---------- ice cube floating ----------
U = 'sci.states.expanding-when-hot.L3'
b = poly([(230, 190), (570, 190), (540, 500), (260, 500)], '#e8f1ff', 0) + poly([(236, 240), (564, 240), (540, 500), (260, 500)], '#8fc8f0', 0)
b += f'<path d="M230,190 L260,500 L540,500 L570,190" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += ln(236, 240, 564, 240, INK, 3, '10 7')
b += f'<rect x="320" y="232" width="120" height="80" rx="10" fill="#dff4ff" stroke="{INK}" stroke-width="4" fill-opacity=".95"/>'
b += txt(650, 190, 'small part above', 22) + txt(650, 216, 'the water line', 22) + lead(560, 225, 446, 236)
b += txt(150, 330, 'most of the ice', 22) + txt(150, 356, 'is under water', 22) + lead(215, 366, 318, 290)
put(U, 'spot.4', b + title('An ice cube afloat in a glass'))

# ---------- pond: leaf floats, wood floats, stone sinks ----------
U = 'sci.states.floating-and-sinking.L5'
b = rect(60, 200, 680, 340, '#8fc8f0', 5, 10) + rect(60, 200, 680, 340, 'none', 5, 10)
b += rect(60, 500, 680, 40, '#a98456', 5, 6) + circ(560, 486, 30, '#8c93a6', 4) + ln(545, 470, 560, 466, '#c4cad6', 4)
b += pth('M60,200 q30,-8 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0', 'none', 3.5)
b += elp(200, 196, 70, 10, '#5fae4a', 4) + ln(140, 196, 260, 196, '#3d7d2e', 2.5)
b += rect(380, 176, 120, 36, '#c9915a', 4, 6) + ln(392, 190, 490, 190, '#a0693a', 2) + ln(392, 200, 480, 200, '#a0693a', 2)
b += txt(200, 150, 'leaf: floats', 22) + txt(440, 150, 'wood: floats', 22) + txt(560, 440, 'stone: sinks to the bottom', 22)
put(U, 'spot.1', b + title('Floating and sinking in a pond'))

# ---------- foil boat with coins ----------
U = 'sci.states.floating-and-sinking.L5'
b = f'<path d="M110,250 L130,500 Q400,540 670,500 L690,250z" fill="#e8f1ff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += poly([(122, 270), (678, 270), (660, 497), (140, 497)], '#8fc8f0', 0) + f'<path d="M110,250 L130,500 Q400,540 670,500 L690,250" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += pth('M126,270 q20,-8 40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0', 'none', 3, f'style="stroke:{BLUE}"')
b += ln(110, 250, 110, 250)
b += poly([(280, 250), (520, 250), (500, 310), (300, 310)], '#c4cad6', 4)
b += ''.join(rect(330 + i * 44, 220, 36, 30, '#e3dcc0', 3, 4) if i != 2 else rect(374, 190, 36, 30, '#e3dcc0', 3, 4) for i in range(4))
b += ''.join(circ(0, 0, 0, 'none', 0) for _ in range(0))
b += txt(650, 215, 'water close to the rim', 20, a='end') + lead(560, 225, 620, 262) if False else txt(400, 150, 'water close to the rim', 21) + lead(300, 158, 160, 262)
b += txt(400, 400, 'foil boat with coins inside', 22)
put(U, 'setup.p1.2', b + title('A foil boat loaded with coins'))

# ---------- soap bubble at a window ----------
U = 'sci.states.properties-of-water.L5'
b = rect(110, 90, 580, 440, '#d4ecfa', 6, 6) + rect(130, 110, 260, 400, '#e8f6ff', 3) + rect(410, 110, 260, 400, '#e8f6ff', 3)
cx, cy, R = 400, 320, 150
b += circ(cx, cy, R, 'none', 5)
cols = ['#e8593b', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3', '#f28c28']
for i, c in enumerate(cols):
    a0 = i * 60 + 10
    x0, y0 = cx + (R - 12) * math.cos(math.radians(a0)), cy + (R - 12) * math.sin(math.radians(a0))
    x1, y1 = cx + (R - 12) * math.cos(math.radians(a0 + 45)), cy + (R - 12) * math.sin(math.radians(a0 + 45))
    b += f'<path d="M{x0:.1f},{y0:.1f} A{R-12},{R-12} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round" opacity=".8"/>'
b += pth(f'M{cx-90},{cy-70} q30,-50 80,-60', 'none', 6, 'style="stroke:#fff"').replace(f'stroke="{INK}"', 'stroke="#ffffff"')
b += txt(400, 560, 'swirling colours on the thin wall of the bubble', 21)
put(U, 'spot.4', b + title('A soap bubble at the window'))

# ---------- 100-square grid, 62 and 38 ----------
U = 'sci.story-of-universe.big-bang.L4'
b = ''
x0, y0, s = 150, 90, 38
for i in range(100):
    r, c = divmod(i, 10)
    b += rect(x0 + c * s, y0 + r * s, s, s, '#f28c28' if i < 62 else '#4aa3df', 2, 0)
b += rect(x0, y0, 10 * s, 10 * s, 'none', 5)
b += rect(560, 150, 40, 40, '#f28c28', 3) + txt(620, 180, '62 squares', 24, a='start')
b += rect(560, 230, 40, 40, '#4aa3df', 3) + txt(620, 260, '38 squares', 24, a='start')
b += txt(260, 520, '10 rows of 10 = 100 small squares', 22) if False else txt(340, 520, '10 rows of 10 = 100 small squares', 22)
put(U, 'setup.a1.2', b + title('100 squares: 62 and 38'))

# ---------- water bottle on a page ----------
U = 'sci.story-of-universe.dark-matter-and-energy.L5'
b = rect(60, 270, 680, 260, PAPER, 4, 4)
word = 'abcdefghij'
b += f'<text x="80" y="340" style="font:700 44px sans-serif;fill:{INK};letter-spacing:14px">{word}</text>'
b += '<clipPath id="bt"><rect x="180" y="290" width="440" height="80" rx="40"/></clipPath>'
b += rect(180, 290, 440, 80, '#cfe9fa', 0, 40)
b += f'<g clip-path="url(#bt)"><g transform="translate(400 0) scale(2.2 1) translate(-400 0)"><text x="80" y="340" style="font:700 44px sans-serif;fill:{INK};letter-spacing:14px">{word}</text></g></g>'
b += rect(180, 290, 440, 80, 'none', 5, 40) + rect(620, 308, 56, 44, '#4aa3df', 4, 6)
b += txt(400, 220, 'a water bottle lying on a page', 22) + txt(400, 440, 'letters seen through the bottle look stretched', 21) + txt(400, 470, 'letters beside it look normal', 21)
put(U, 'spot.3', b + title('A bottle on a page stretches the letters'))

# ---------- newspaper sheet with bottle caps ----------
U = 'sci.story-of-universe.fate-of-universe.L5'
b = poly([(120, 120), (700, 100), (720, 520), (100, 540)], '#f0ead6', 4)
for k in range(9): b += ln(150, 160 + k * 40, 680, 150 + k * 40, '#c9c3ae', 3)
random.seed(5)
for i in range(16):
    x, y = random.randint(170, 640), random.randint(170, 490)
    b += circ(x, y, 19, ['#c0584a', '#4aa3df', '#f6c744', '#5fae4a'][i % 4], 3.5) + circ(x, y, 11, 'none', 2)
b += txt(400, 580, 'one newspaper sheet on the floor, bottle caps scattered over it', 20)
put(U, 'setup.a3.0', b + title('Bottle caps over a newspaper sheet'))

# ---------- shop sign Galaxy and a glass of milk ----------
U = 'sci.story-of-universe.galaxies.L3'
b = rect(60, 460, 680, 100, '#c9a778', 4) + rect(70, 110, 400, 150, '#2b2f45', 6, 14) + plain(270, 205, 'Galaxy', 70, '#fff6e0', w=800)
b += ln(160, 260, 160, 460, INK, 6) + ln(380, 260, 380, 460, INK, 6)
b += poly([(540, 330), (660, 330), (648, 460), (552, 460)], '#fffdf5', 0) + poly([(540, 330), (660, 330), (648, 460), (552, 460)], 'none', 5)
b += poly([(541, 345), (659, 345), (648, 460), (552, 460)], '#fffdf5', 0) + f'<path d="M540,330 L552,460 L648,460 L660,330" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += txt(600, 305, 'a glass of milk', 22) + txt(270, 90, 'a shop sign', 22)
put(U, 'spot.4', b + title('A shop sign and a glass of milk'))

# ---------- six stickers glowing ----------
U = 'sci.the-very-small.light-as-particles.L5'
b = rect(0, 100, 800, 500, '#1f2a5c', 0) + rect(20, 360, 760, 160, '#2b2f45', 4, 6)
for i, (r_, op) in enumerate(((22, .15), (28, .3), (34, .5), (40, .7), (46, .85), (52, 1))):
    x = 90 + i * 124
    b += circ(x, 330, r_ + 14, '#e6ff7a', 0, f'opacity="{op*.35}"') + circ(x, 330, r_, '#e6ff7a', 4, f'opacity="{.35+op*.65}"')
    b += plain(x, 450, f'{i + 1}', 30, W, w=800)
b += plain(400, 180, 'six glow-in-the-dark stickers in a row', 26, W) + plain(400, 220, 'each glows at its own brightness', 22, '#cfd6ff') + plain(400, 560, 'sticker number', 20, '#cfd6ff')
put(U, 'setup.ch1.3', b + title('Six stickers on a dark table').replace('class="t"', 'class="t" style="fill:#fff6e0"'))

# ---------- CD / old disc with rainbow band ----------
def disc(cx, cy, R, rot=0):
    b = circ(cx, cy, R, '#d9dce6', 5)
    for i, c in enumerate(('#e8593b', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3')):
        a0 = rot + i * 16; a1 = a0 + 16
        r_in, r_out = R * .38, R * .94
        p = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p(r_out, a0), p(r_out, a1), p(r_in, a1), p(r_in, a0)
        b += f'<path d="M{x0:.1f},{y0:.1f} A{r_out},{r_out} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r_in},{r_in} 0 0 0 {x3:.1f},{y3:.1f}z" fill="{c}" opacity=".85"/>'
    b += circ(cx, cy, R * .38, 'none', 3) + circ(cx, cy, R * .12, '#fff6e0', 4)
    return b
U = 'sci.light.lasers.L4'
b = sun(110, 110, 34) + arrowl([(150, 150), (260, 230)], '#f2a516', 6)
b += disc(430, 340, 190, -60)
b += txt(430, 575, 'a rainbow band across the shiny side', 22) + txt(640, 120, 'old disc held in daylight', 22)
put(U, 'spot.2', b + title('An old disc in daylight'))
U = 'sci.the-very-small.light-wave-or-packet.L4'
b = sun(110, 110, 34) + arrowl([(150, 150), (270, 250)], '#f2a516', 6)
b += f'<g transform="translate(430 340) scale(1 .5) translate(-430 -340)">{disc(430, 340, 230, 190)}</g>'
b += txt(430, 520, 'a CD tilted in the light: bands of rainbow colour', 22)
put(U, 'spot.5', b + title('A tilted CD shows rainbow bands'))

# ---------- quantum: three piles of cards A B C ----------
U = 'sci.the-very-small.quantum.L5'
b = ''
for i, lab in enumerate('ABC'):
    x = 110 + i * 240
    for k in range(5): b += rect(x + k * 3, 260 - k * 3, 130, 100, '#e8f1ff', 3.5, 6)
    b += plain(x + 70, 322, lab, 46, w=800) + rect(x - 10, 400, 156, 110, '#fff3c4', 3, 6) + ln(x + 8, 430, x + 128, 430, '#9aa0b4', 3) + ln(x + 8, 455, x + 110, 455, '#9aa0b4', 3)
    b += txt(x + 68, 395, 'claim cards', 17) if False else ''
b += txt(400, 560, 'three piles of cards, with claim cards laid under each', 21)
put(U, 'setup.p1.2', b + title('Piles A, B and C and their claim cards'))

# ---------- rainwater: two tumblers brown and clear ----------
U = 'sci.water.rainwater-harvesting.L3'
b = rect(30, 470, 740, 24, '#c9a778', 4) 
for x, col, lab in ((230, '#a56f3a', 'first tumbler'), (570, '#e8f6ff', 'second tumbler')):
    b += poly([(x - 90, 250), (x + 90, 250), (x + 72, 470), (x - 72, 470)], col, 0) + poly([(x - 90, 250), (x - 72, 470), (x + 72, 470), (x + 90, 250)], 'none', 5)
    b += txt(x, 530, lab, 22)
b += txt(230, 220, 'brown water', 24) + txt(570, 220, 'nearly clear water', 24)
b += poly([(480, 262), (660, 262), (643, 470), (497, 470)], '#e8f6ff', 0) if False else ''
put(U, 'setup.a3.1', b + title('Two tumblers side by side'))

# ---------- puddle and sandy patch ----------
U = 'sci.water.water-cycle.L5'
b = rect(0, 340, 800, 260, '#b98a5a', 0)
b += pth('M60,380 q100,-40 250,-10 q120,20 40,70 q-120,50 -250,10 q-100,-20 -40,-70z', '#9a6b43', 4) + pth('M120,395 q100,-25 180,-5 q70,10 20,40 q-100,30 -170,5z', '#8fa3b0', 3)
b += rect(430, 330, 370, 270, '#ecd9a3', 0) + ln(430, 330, 430, 600, INK, 4, '10 8')
b += ''.join(circ(450 + (i * 53) % 330, 360 + (i * 37) % 220, 3, '#c9b77a', 0) for i in range(40))
b += arrowl([(560, 400), (560, 500)], BLUE, 5) + arrowl([(640, 400), (640, 500)], BLUE, 5) + txt(215, 520, 'muddy puddle: water stays', 21) + txt(615, 570, 'sandy patch: water sinks in', 21)
put(U, 'spot.0', b + title('A puddle and a sandy patch'))

# ---------- steel tumbler on a tissue on a plate ----------
def plate(x, y, w): return elp(x, y, w, w * .18, '#f4f1ea', 4.5) + elp(x, y, w * .7, w * .11, '#e8e4da', 3)
U = 'sci.weather.clouds-and-rain.L4'
b = rect(20, 480, 760, 24, '#c9a778', 4) + plate(400, 470, 250) + rect(300, 452, 200, 12, W, 3, 3)
b += steel_tumbler(400, 220, 150, 235) + ln(400, 214, 400, 214)
b += txt(400, 200, 'steel tumbler of ice water', 22) if False else ''
b += ''.join(circ(340 + (i * 31) % 120, 310 + (i * 19) % 90, 0, 'none', 0) for i in range(0))
b += rect(325, 300, 150, 80, '#bfe3f5', 0, 0) if False else ''
b += txt(660, 300, 'plain steel tumbler', 22) + txt(660, 328, 'with ice water', 22) + lead(600, 340, 490, 350)
b += txt(150, 410, 'dry tissue', 22) + lead(190, 420, 300, 454) + txt(150, 520, 'plate', 22).replace('y="520"', 'y="545"')
put(U, 'setup.ch1.0', shift(b, 0) + title('Ice water in a steel tumbler on tissue'))

# ---------- steel tumbler with drops running down ----------
U = 'sci.weather.monsoon-and-oceans.L4'
b = rect(20, 480, 760, 24, '#c9a778', 4) + rect(20, 504, 760, 90, '#a98456', 4)
b += steel_tumbler(400, 220, 190, 260)
for x, y in ((345, 290), (385, 340), (440, 300), (470, 380), (360, 400), (420, 420)): b += drop(x, y, 1.0)
b += pth('M320,260 q-6,30 -2,70', 'none', 0)
b += txt(640, 330, 'drops running down', 22) + txt(640, 358, 'the outside', 22) + lead(580, 340, 482, 340)
b += txt(160, 360, 'steel tumbler', 22) + txt(160, 388, 'on a kitchen table', 22) + lead(210, 398, 310, 440)
put(U, 'spot.2', b + title('Drops on the outside of a cold tumbler'))

# ---------- windsock ----------
U = 'sci.weather.weather.L3'
b = rect(120, 120, 14, 440, '#8c93a6', 4) + rect(100, 540, 54, 30, '#8c93a6', 4) + circ(127, 128, 18, '#c4cad6', 4)
n = 5; segs = []
x0, y0, h0 = 140, 128, 70
for i in range(n):
    xa = x0 + i * 100; xb = xa + 100
    ha, hb = 80 - i * 13, 80 - (i + 1) * 13
    segs.append((xa, xb, ha, hb))
b = ''.join(poly([(xa, 128 - ha / 2), (xb, 128 - hb / 2), (xb, 128 + hb / 2), (xa, 128 + ha / 2)], '#f28c28' if i % 2 == 0 else W, 4) for i, (xa, xb, ha, hb) in enumerate(segs)) + b
b += arrowl([(300, 270), (560, 270)], BLUE, 6) + arrowl([(300, 320), (560, 320)], BLUE, 6) + txt(430, 380, 'wind', 24)
b += txt(430, 470, 'blown straight out: the wind is steady and strong', 21)
put(U, 'spot.1', b + title('An orange and white windsock'))

# ---------- pencil in clay with straw balanced ----------
U = 'sci.weather.wind-and-air.L5'
b = rect(20, 470, 760, 24, '#c9a778', 4)
b += poly([(290, 470), (510, 470), (480, 410), (320, 410)], '#c0584a', 4)
b += rect(390, 220, 20, 200, '#f6c744', 3.5) + poly([(390, 220), (410, 220), (400, 196)], '#f3d9b0', 3.5)
b += f'<g transform="rotate(-6 400 210)">' + rect(190, 202, 420, 12, '#4aa3df', 3.5, 6) + '</g>'
b += txt(150, 150, 'drinking straw', 22) + lead(200, 165, 240, 202) + txt(660, 300, 'pencil standing', 22) + txt(660, 328, 'in a lump of clay', 22) + lead(600, 340, 413, 400)
b += txt(400, 520, 'the straw balances on the pencil tip', 21) if False else txt(400, 540, 'the straw is balanced on the tip', 21)
put(U, 'setup.a1.1', b + title('Balance a straw on a pencil tip'))

# ---------- two cups, thermometer each, clock ----------
U = 'sci.weather.wind-and-air.L5'
def thermo(x, y):
    return rect(x - 8, y, 16, 190, W, 3, 8) + circ(x, y + 200, 16, RED, 3) + rect(x - 4, y + 90, 8, 100, RED, 0) + ''.join(ln(x + 8, y + 20 + k * 20, x + 18, y + 20 + k * 20, INK, 2) for k in range(7))
b = rect(20, 490, 760, 24, '#c9a778', 4)
for x in (190, 450):
    b += poly([(x - 70, 330), (x + 70, 330), (x + 56, 490), (x - 56, 490)], '#e8f1ff', 4) + poly([(x - 66, 370), (x + 66, 370), (x + 56, 490), (x - 56, 490)], '#8fc8f0', 0) + f'<path d="M{x-70},330 L{x-56},490 L{x+56},490 L{x+70},330" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    b += rect(x - 6, 200, 12, 250, W, 3, 6) + circ(x, 440, 14, RED, 3) + rect(x - 3, 330, 6, 110, RED, 0)
b += txt(190, 545, 'cup 1', 22) + txt(450, 545, 'cup 2', 22)
b += stopwatch(660, 330, 70) + txt(660, 440, 'clock', 22)
b += txt(320, 160, 'a thermometer in each cup', 22)
put(U, 'setup.a4.1', b + title('Two cups, two thermometers, a clock'))

# ---------- salt crust on a steel plate ----------
U = 'sci.what-is-life.signs-of-life.L4'
b = elp(400, 320, 290, 190, '#c4cad6', 5) + elp(400, 320, 220, 130, '#aeb5c4', 3.5)
random.seed(8)
for i in range(110):
    a = random.random() * math.tau; r_ = random.uniform(222, 270)
    x, y = 400 + r_ * math.cos(a) * 1.0, 320 + r_ * math.sin(a) * .66 * 1.0
    b += rect(x - 4, y - 4, 8, 8, W, 1.5, 1)
b += txt(400, 330, 'bare steel in the middle', 22) + txt(400, 530, 'a thin white crust of salt crystals round the edge', 22) + lead(640, 470, 600, 400) if False else txt(400, 330, 'bare steel in the middle', 22) + txt(400, 560, 'a thin white crust of salt crystals round the edge', 22)
put(U, 'spot.1', b + title('Salt crystals on a steel plate'))

# ---------- hot road mirage (two slots) ----------
def road_scene(truck, shimmer_label, shiny):
    b = poly([(0, 330), (800, 330), (800, 600), (0, 600)], '#aeb5c4', 0)
    b += poly([(0, 330), (800, 330), (800, 380), (0, 380)], '#e3d3a0', 0) if False else ''
    b += poly([(330, 330), (470, 330), (800, 600), (0, 600)], '#6a6f8a', 0) if False else ''
    b += poly([(380, 330), (420, 330), (700, 600), (100, 600)], '#4a4f6b', 4) + ln(400, 340, 400, 600, '#f6c744', 4, '30 24')
    b += rect(0, 300, 800, 30, '#cfe9c0', 0) + rect(0, 140, 800, 160, '#bfe3f5', 0) + sun(680, 200, 36)
    if shiny: b += elp(400, 345, 70, 8, '#e8f6ff', 0)
    for k in range(5): b += pth(f'M{250+k*14},{352+k*5} q30,-8 60,0 t60,0 t60,0 t60,0', 'none', 3, 'style="stroke:#e8f6ff;opacity:.9"').replace(f'stroke="{INK}"', 'stroke="#ffffff"')
    if truck: b += f'<g transform="translate(400 330) scale(1.6) translate(-400 -330)">' + rect(396, 308, 22, 20, '#e8593b', 2.5) + rect(381, 312, 16, 16, '#c0584a', 2.5) + circ(386, 330, 3, INK, 1) + circ(410, 330, 3, INK, 1) + '</g>'
    return b
U = 'sci.light.refraction.L3'
put(U, 'spot.6', road_scene(True, '', False) + txt(400, 230, 'wavy, shimmering air above the hot road', 22) + title('Shimmering air over a hot road'))
U = 'sci.what-is-real.perception-and-reality.L4'
put(U, 'spot.0', road_scene(False, '', True) + txt(400, 230, 'far ahead a shiny patch looks like water', 22) + txt(400, 262, 'but the road is dry', 22) + title('A shiny patch on a hot straight road'))

# ---------- bus with windows open, air arrows ----------
U = 'sci.air.fresh-air-in-the-house.L5'
b = rect(60, 220, 680, 230, '#f6c744', 5, 24) + rect(60, 380, 680, 18, '#e8793b', 0)
for i in range(6): b += rect(100 + i * 105, 250, 80, 70, '#bfe3f5', 3.5, 4)
b += circ(190, 460, 38, '#2b2f45', 5) + circ(590, 460, 38, '#2b2f45', 5) + circ(190, 460, 14, '#9aa0b4', 3) + circ(590, 460, 14, '#9aa0b4', 3)
for i in (0, 2, 4): b += rect(100 + i * 105, 250, 80, 30, '#fff6e0', 0)
b += arrowl([(20, 150), (140, 205), (300, 290)], BLUE, 5) if False else ''
b += arrowl([(30, 285), (150, 285)], BLUE, 6) + arrowl([(250, 285), (400, 285)], BLUE, 6) + arrowl([(500, 285), (770, 285)], BLUE, 6)
b += txt(400, 180, 'windows open on both sides', 24) + txt(400, 540, 'air comes in at one window and goes out at the other', 21)
put(U, 'spot.3', b + title('Air passing through a bus'))

# ---------- phone on window ledge playing sound, notebook ----------
U = 'sci.animal-behaviour.animal-communication.L5'
b = rect(40, 120, 720, 300, '#d4ecfa', 6, 6) + rect(60, 140, 330, 260, '#e8f6ff', 3) + rect(410, 140, 330, 260, '#e8f6ff', 3)
b += rect(30, 420, 740, 26, '#c9a778', 5)
b += f'<g transform="translate(120 260) rotate(-8)">' + phone(0, 0, 80, 150, '#d7ecff') + '</g>'
for i, r_ in enumerate((40, 65, 90)): b += f'<path d="M{225+r_*0:.0f},{300-r_} q{r_*.5:.0f},{r_} 0,{r_*2}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>'.replace(f'M{225},{300-r_}', f'M{200+i*28},{300-r_*.8}')
b += notebook(480, 330, 240, 100) if False else notebook(450, 190, 250, 230)
b += pencil(690, 400, -35, 50)
b += txt(190, 480, 'phone playing a sound', 21) + txt(575, 480, 'notebook beside it', 21)
put(U, 'setup.p1.1', b + title('A phone on the ledge, a notebook open'))

# ---------- baking paper strip with five dark lines ----------
U = 'sci.light.light-fingerprints.L5'
b = rect(60, 150, 680, 60, '#f4f1ea', 4) + txt(400, 135, 'baking-paper strip with five dark lines', 22)
for x in (150, 260, 330, 520, 640): b += rect(x - 3, 150, 7, 60, '#2b2f45', 0)
b += rect(60, 270, 680, 40, '#fff3c4', 4) + rect(60, 340, 680, 40, '#e8f1ff', 4) + rect(60, 410, 680, 40, '#e0f2d8', 4)
b += txt(400, 255, 'element strips', 21) if False else ''
for k, y in enumerate((300, 370, 440)): b += plain(40, y + 5, '', 10)
b += txt(400, 500, 'the strip is laid over each element strip to compare the lines', 20)
put(U, 'setup.a1.1', b + title('Match the five lines'))

# ---------- tally sheet ----------
U = 'sci.what-is-real.perception-and-reality.L4'
b = notebook(130, 70, 540, 480)
tb, c = table(170, 110, [90, 190, 110], 36, 11, None); b += tb + ''.join(plain(*c(r_, 0), str(r_), 20).replace('<text', '<text dy="7"') for r_ in range(1, 11))
for i in range(10): pass
b += plain(215, 98, 'Try', 22, w=800) if False else ''
b += plain(400, 580, '', 10)
b += plain(560, 553, '', 10)
put(U, 'setup.ch1.2', b + txt(400, 540, 'right guesses: ______', 22) + title('Ten guesses and a tally'))

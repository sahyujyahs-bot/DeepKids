"""Code-drawn diagrams, set-up cards and maps (batch h480) for Science units. Real places come from Natural Earth (public domain;
India and its neighbours from India's own point of view). Everything else is a flat diagram or a made-up schematic (not a real place).
python3 app/build/drawings_py/map_h480.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import (Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT)
from map_h443 import GREEN, TAN, SAND, BROWN, W, Fmap, centred, india, region, pathd, clock, smooth, path_ll, ell
from insects_l3 import wrap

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

# ============ set-up cards: tables and kit ============
U = 'sci.animals.animal-life-cycles.L5'
body = notebook(90, 60, 620, 480)
tb, c = table(130, 100, [160, 150, 150], 66, 6, None)
body += tb
for i, h in enumerate(('Crowd size', 'Eaten', 'Left')): body += plain(*c(0, i), h, 24, a='middle').replace('<text', '<text dy="8"')
for r, n in enumerate((5, 10, 20, 40, 80), 1): body += plain(*c(r, 0), n, 28).replace('<text', '<text dy="10"')
body += pencil(640, 470, -35, 90)
put(U, 'setup.e1.3', body + title('Write each number in your notebook'))

U = 'sci.animals.insects.L3'
TY = 440
def cap(x, y, w=84, h=54): return f'<path d="M{x-w/2},{y} l12,-{h} h{w-24} l12,{h}z" fill="#c0584a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + ln(x - w / 2 + 16, y - h + 12, x + w / 2 - 16, y - h + 12, '#e89a8e', 3)
def coins(x, y, n=2): return ''.join(rect(x - 36, y - 15 * (k + 1), 72, 15, '#e3dcc0', 3.5, 4) for k in range(n))
def card_scene(tilt=True, tap=False):
    xl, xr, hc = 190, 610, 54
    yl = TY - hc - 10; yr = TY - hc - 10 - (30 if tilt else 0)
    b = rect(40, TY, 720, 22, '#c9a778', 4) + cap(xl, TY) + (coins(xr, TY) + cap(xr, TY - 30) if tilt else cap(xr, TY))
    b += f'<polygon points="90,{yl+4} 710,{yr+4} 710,{yr+24} 90,{yl+24}" fill="#7fb7e6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    return b, yl, yr
b, yl, yr = card_scene(True)
body = b + txt(130, 262, 'card', 23, a='middle') + ln(130, 272, 130, yl - 4, INK, 2.5) + txt(190, 500, 'bottle cap', 21) + txt(610, 500, 'cap on two coins', 21)
# a plain hand lying on the table, pushing the coins in from the right
hx, hy = 690, TY - 22
body += rect(hx - 10, hy - 36, 110, 36, SKIN, 3.5, 16) + rect(hx - 70, hy - 36, 80, 15, SKIN, 3.5, 7) + rect(hx - 66, hy - 21, 76, 15, SKIN, 3.5, 7) + arrowl([(690, 330), (660, 380)], INK, 5)
body = f'<g transform="translate(0 -90)">{body}</g>'
put(U, 'setup.e2.1', body + title('Lift one cap with two coins'))
b, yl, yr = card_scene(True)
mx = 400; my = (yl + yr) / 2 + 14
body = b + finger(mx, my - 150, 1.0, 0) + f'<g stroke="{INK}" stroke-width="4.5" stroke-linecap="round" fill="none"><path d="M{mx-54},{my-34} q-16,6 -10,26"/><path d="M{mx+54},{my-34} q16,6 10,26"/></g>'
body += txt(mx + 30, my - 170, 'tap', 24, a='start') + txt(80, 330, 'click!', 24, a='start') + txt(700, 330, 'click!', 24, a='end') + txt(400, 520, 'the card rocks between the caps', 21)
body = f'<g transform="translate(0 -90)">{body}</g>'
put(U, 'setup.e2.2', body + title('Tap the middle 5 times'))

U = 'sci.body.organs-inside.L4'
body = poly([(60, 330), (60, 250), (470, 230), (470, 330)], SKIN, 4) + pth('M60,250 Q10,290 60,330', SKIN, 4)
body += rect(470, 232, 28, 98, '#d9a07a', 3.5, 6) + poly([(498, 236), (610, 225), (610, 335), (498, 326)], SKIN, 4)   # wrist and palm
body += ''.join(rect(610, 236 + k * 22, 112, 20, SKIN, 3.5, 9) for k in range(0))
body += finger(440, 200, 1.0, 20) + finger(470, 200, 1.0, 20)
body += f'<path d="M470,176 q16,-6 26,6 M482,158 q22,-10 36,10" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
body += txt(560, 190, 'tap, tap, tap', 22, a='start') + txt(150, 380, 'two fingers on the wrist', 22) + txt(150, 410, '(not the thumb)', 20)
body += stopwatch(160, 130, 62, sweep=90) + txt(160, 232, '15 seconds', 21)
body += rect(120, 450, 560, 90, W, 4, 14) + plain(400, 508, '21 × 4 = 84', 46, a='middle', w=700) + txt(400, 570, '21 taps in 15 seconds is 84 beats in a minute', 20)
put(U, 'expl.0', body + title('Counting the pulse'))

U = 'sci.body.skeleton.L4'
tb, c = table(20, 100, [140, 150, 150, 150, 150], 100, 4, None)
tb = tb.replace('height="400"', 'height="400"')
body = tb
heads = (('Grows with', 'the body'), ('Protects', 'the outside'), ('Can be very', 'large'), ('Can squeeze', 'through gaps'))
for i, (a, b2) in enumerate(heads, 1):
    x, y = c(0, i); body += plain(x, y - 6, a, 20, w=700) + plain(x, y + 20, b2, 20, w=700)
rows = (('Inside', 'skeleton', 'bone, e.g. elephant', (1, 0, 1, 0)), ('Outside', 'skeleton', 'shell, e.g. crab', (0, 1, 0, 0)), ('No hard', 'skeleton', 'e.g. earthworm', (1, 0, 2, 1)))
for r, (a, b2, e, vals) in enumerate(rows, 1):
    x, y = c(r, 0); body += plain(x, y - 14, a, 20, w=700) + plain(x, y + 8, b2, 20, w=700) + plain(x, y + 30, e, 15, w=500)
    for i, v in enumerate(vals, 1):
        x, y = c(r, i); body += tick(x, y) if v == 1 else cross(x, y) if v == 0 else tilde(x, y)
body += tick(60, 540) + txt(86, 548, 'yes', 21, a='start') + cross(190, 540) + txt(214, 548, 'no', 21, a='start') + tilde(310, 540) + txt(344, 548, 'sometimes', 21, a='start')
put(U, 'expl.8', body + title('Each kind of skeleton: gains and costs'))

# ============ growing old: an island test ============
U = 'sci.body.growing-old.L5'
def owl(x, y): return elp(x, y, 15, 19, '#a0693a', 3.5) + circ(x - 6, y - 6, 5, W, 2.5) + circ(x + 6, y - 6, 5, W, 2.5) + circ(x - 6, y - 6, 2, INK, 0) + circ(x + 6, y - 6, 2, INK, 0) + poly([(x - 3, y), (x + 3, y), (x, y + 6)], '#f2a516', 2)
def fox(x, y): return poly([(x - 18, y + 14), (x, y - 14), (x + 18, y + 14)], '#e8793b', 3.5) + poly([(x - 18, y + 14), (x - 20, y - 6), (x - 8, y)], '#e8793b', 3) + poly([(x + 18, y + 14), (x + 20, y - 6), (x + 8, y)], '#e8793b', 3) + circ(x, y + 14, 3, INK, 0)
def opossum(x, y): return elp(x, y, 24, 14, '#b9bdc9', 3.5) + poly([(x + 20, y - 6), (x + 44, y + 2), (x + 20, y + 8)], '#d9dce6', 3.5) + circ(x + 22, y - 8, 5, '#b9bdc9', 2.5) + pth(f'M{x-22},{y} q-24,0 -34,18 q-6,10 6,12', 'none', 4)
body = rect(30, 80, 360, 400, '#e8f1d2', 4, 10) + rect(410, 80, 360, 400, '#e8f1d2', 4, 10)
body += txt(210, 114, 'mainland', 24) + owl(110, 200) + txt(110, 238, 'owl', 18) + fox(300, 200) + txt(300, 238, 'fox', 18) + opossum(190, 330) + txt(210, 380, 'opossum', 18)
body += f'<path d="M470,260 Q480,180 580,170 Q690,170 710,260 Q720,350 620,380 Q500,390 470,260Z" fill="#f2e6a8" stroke="{INK}" stroke-width="4"/>' + '<path d="M440,290 Q440,420 600,440 Q740,430 750,300" fill="none" stroke="#7fb7e6" stroke-width="8" opacity=".6"/>'
body += txt(590, 114, 'island', 24) + opossum(560, 290) + txt(590, 332, 'opossum', 18) + txt(590, 440, 'no hunters here', 20)
body += txt(210, 150, 'hunters live here', 20)
body += txt(210, 520, 'life of an opossum', 21) + rect(60, 540, 150, 20, '#e8593b', 3.5, 6) + txt(600, 520, 'life of an opossum', 21) + rect(440, 540, 260, 20, '#2a9d5c', 3.5, 6) + txt(135, 585, 'shorter', 19) + txt(570, 585, 'longer', 19)
put(U, 'expl.11', body + title('A test on an island') + '')

# ============ kitchen: the tongue map was wrong ============
U = 'sci.changes.kitchen-science.L5'
def tongue(cx, cy, w=170, h=250):
    return pth(f'M{cx-w/2},{cy-h/2+40} Q{cx-w/2},{cy-h/2} {cx},{cy-h/2} Q{cx+w/2},{cy-h/2} {cx+w/2},{cy-h/2+40} L{cx+w/2-20},{cy+h/2-60} Q{cx+w/2-30},{cy+h/2} {cx},{cy+h/2} Q{cx-w/2+30},{cy+h/2} {cx-w/2+20},{cy+h/2-60}Z', '#f0a0a8', 4)
body = tongue(190, 240) + tongue(600, 240)
body += ln(90, 110, 290, 370, CROSS, 9) + ln(290, 110, 90, 370, CROSS, 9)
def zone(x, y, rx, ry, col, name): return elp(x, y, rx, ry, col, 2.5) + plain(x, y + 6, name, 17, w=700)
body += zone(190, 140, 50, 24, '#ffe38a', 'sweet') + zone(128, 190, 40, 22, '#ffb38a', 'salty') + zone(252, 190, 40, 22, '#ffb38a', 'salty') + zone(122, 262, 36, 34, '#bfe3a8', 'sour') + zone(258, 262, 36, 34, '#bfe3a8', 'sour') + zone(190, 318, 52, 24, '#d9c2f0', 'bitter')
rnd = random.Random(7)
for i in range(110):
    x = 600 + rnd.uniform(-80, 80); y = 240 + rnd.uniform(-125, 125)
    if (x - 600) ** 2 / 72 ** 2 + (y - 240) ** 2 / 118 ** 2 < 1: body += circ(x, y, 5, '#c0586a', 1.8)
body += txt(190, 402, 'old map: WRONG', 23) + txt(600, 402, 'taste buds all over:', 23) + txt(600, 430, 'every taste, everywhere', 20)
def pic_sugar(x, y): return ''.join(rect(x + dx, y + dy, 26, 26, W, 3, 3) for dx, dy in ((-30, 0), (0, 0), (-15, -24)))
def pic_lemon(x, y): return elp(x, y, 34, 24, '#f6d84a', 4, -15) + poly([(x + 31, y - 14), (x + 42, y - 22), (x + 36, y - 8)], '#f6d84a', 3)
def pic_salt(x, y): return rect(x - 18, y - 22, 36, 46, '#e9eef8', 3.5, 8) + poly([(x - 18, y - 22), (x, y - 38), (x + 18, y - 22)], '#c9ced9', 3.5) + ''.join(circ(x + dx, y - 26, 2, INK, 1) for dx in (-6, 0, 6))
def pic_gourd(x, y): return elp(x, y, 40, 17, '#4f9a3c', 4, -10) + ''.join(circ(x - 24 + 12 * k, y - 3 + (k % 2) * 6, 3, '#8fcf6a', 1.5) for k in range(5))
def pic_tomato(x, y): return circ(x, y, 24, '#e8392b', 4) + poly([(x - 10, y - 22), (x, y - 14), (x + 10, y - 22), (x + 3, y - 30)], '#4f9a3c', 3)
for (x, fn, nm) in ((90, pic_sugar, 'sweet'), (245, pic_lemon, 'sour'), (400, pic_salt, 'salty'), (555, pic_gourd, 'bitter'), (710, pic_tomato, 'umami')):
    body += rect(x - 62, 462, 124, 112, W, 3, 12) + fn(x, 512) + plain(x, 560, nm, 21, w=700)
put(U, 'expl.5', body + title('The tongue tastes all five tastes, all over'))

# ============ fridge door, Chennai-style flat ============
U = 'sci.chemistry-detectives.finding-out-whats-inside.L3'
body = rect(150, 20, 500, 570, '#e9eef5', 5, 26) + ln(150, 205, 650, 205, INK, 4) + rect(172, 70, 16, 90, '#9aa0b4', 3, 6) + rect(172, 250, 16, 150, '#9aa0b4', 3, 6)
body += rect(240, 60, 330, 500, '#ffffff', 4, 4) + rect(240, 60, 330, 56, '#d94f4f', 4, 4)
items = ('rice', 'toor dal', 'tomatoes', 'curry leaves', 'one coconut', 'soap')
for i, it in enumerate(items): body += ln(260, 168 + i * 46, 550, 168 + i * 46, '#c9d8ee', 1.5) + plain(268, 158 + i * 46, it, 26, '#3b4a7a', a='start', w=500).replace('font:500', 'font:italic 500')
body += plain(405, 458, 'TWO BIG PACKETS', 31, '#0d0f1a', w=900) + plain(405, 500, 'OF MURUKKU', 38, '#0d0f1a', w=900)
mx, my = 405, 62
body += poly([(mx - 4, my - 22), (mx + 12, my - 36), (mx + 6, my - 20)], '#4f9a3c', 2.5) + elp(mx, my, 24, 30, '#f2a516', 3.5, 20) + elp(mx - 7, my - 8, 6, 11, '#fbd66b', 0, 20)
put(U, 'story.0', body)

# ============ bonds: a child's drawing ============
U = 'sci.chemistry.bonds.L3'
body = rect(40, 30, 720, 550, '#fffdf2', 3, 6)
body += f'<path d="M270,230 L300,410 Q302,432 330,432 L470,432 Q498,432 500,410 L530,230" fill="#cfeaf8" stroke="#2f7fc1" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
body += f'<path d="M281,290 L519,290 L511,410 Q509,422 490,422 L310,422 Q291,422 289,410Z" fill="#8fcdf0" opacity=".8"/>'
body += ln(200, 218, 600, 218, '#a0693a', 9) + ln(340, 130, 346, 380, '#e8a020', 10) + ln(450, 130, 444, 380, '#e8a020', 10) + ln(338, 130, 338, 98, INK, 5) + ln(452, 130, 452, 98, '#d7263d', 5)
for (x, y, r) in ((335, 360, 9), (352, 330, 7), (338, 300, 6), (440, 368, 8), (456, 340, 10), (447, 310, 7), (462, 302, 6), (432, 330, 5), (350, 280, 5), (332, 250, 5)): body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#2f7fc1" stroke-width="3.5"/>'
body += plain(400, 500, 'WATER CAN BE BROKEN.', 40, '#2b3a8a', w=800) + plain(400, 550, 'BUT NOT BY BOILING.', 40, '#2b3a8a', w=800)
put(U, 'story.4', body)

# ============ names and formulas: a pencilled long name on the back of a bill ============
U = 'sci.chemistry.names-and-formulas.L5'
body = '<g transform="rotate(-3 400 300)">' + rect(70, 100, 660, 340, '#f5f1e4', 4, 4)
for k in range(7): body += ln(100, 140 + k * 40, 700, 140 + k * 40, '#d9d3bf', 1.5)
body += plain(400, 250, 'para-acetyl-amino-phenol', 50, '#5a5d66', w=500).replace('font:500', 'font:italic 500') + '</g>'
body += finger(210, 285, 1.0, 0) + txt(400, 500, 'one long name, with every piece in it', 24) + txt(400, 540, 'paracetamol and acetaminophen are both cut from it', 21)
put(U, 'story.2', body)

# ============ electrochemistry: old batteries and a mine ============
U = 'sci.chemistry.electrochemistry.L5'
f = Flat(30, 330, 560, 240, -170, 190, -60, 80)
body = f.base()
kx, ky = f.P(25.5, -10.7); px, py = 690, 470
body += f.end(thickline([(kx, ky), (kx + 80, ky - 70), (590, 400)], '#d7263d', 5, '10 8') + pin(kx, ky, '#7a4a1a', 10))
body += thickline([(590, 400), (650, 440)], '#d7263d', 5, '10 8') + arrowl([(640, 432), (660, 448)], '#d7263d', 5)
body += txt(kx - 14, ky + 44, 'mine in central Africa', 19, a='middle') + phone(px - 28, py - 40, 56, 96) + txt(px, 590, 'your phone', 20)
bx, by = 120, 110
body += f'<path d="M{bx-80},{by} Q{bx},{by-70} {bx+80},{by} Q{bx+110},{by+50} {bx+80},{by+100} Q{bx},{by+160} {bx-80},{by+100} Q{bx-110},{by+50} {bx-80},{by}Z" fill="#cfd6e6" stroke="{INK}" stroke-width="4.5"/>' + rect(bx - 22, by - 52, 44, 14, '#e8c34a', 3, 3)
body += plain(bx, by + 58, 'Li-ion', 26, w=700) + txt(bx, by + 190, 'swollen battery', 22)
cx_, cy_ = 330, 120
body += rect(cx_ - 20, cy_ - 8, 40, 50, '#e8e2c8', 4, 6) + ln(cx_ - 8, cy_ - 8, cx_ - 8, cy_ - 30, INK, 5) + ln(cx_ + 8, cy_ - 8, cx_ + 8, cy_ - 30, INK, 5) + pth(f'M{cx_},{cy_+42} q0,40 -30,40', 'none', 5) + ln(cx_ - 44, cy_ - 44, cx_ + 44, cy_ + 64, CROSS, 9) + ln(cx_ + 44, cy_ - 44, cx_ - 44, cy_ + 64, CROSS, 9) + txt(cx_, by + 190, 'never charge it', 22)
bin_x, bin_y = 620, 150
body += poly([(bin_x - 56, bin_y - 60), (bin_x + 56, bin_y - 60), (bin_x + 46, bin_y + 76), (bin_x - 46, bin_y + 76)], '#3f9a5a', 4) + rect(bin_x - 64, bin_y - 80, 128, 20, '#2f7a45', 4, 6)
body += pth(f'M{bin_x-16},{bin_y-16} l16,-22 l16,22 M{bin_x+22},{bin_y+12} l-16,22 h-22 M{bin_x-26},{bin_y+22} l-12,-20', 'none', 5).replace(f'stroke="{INK}"', 'stroke="#ffffff"')
body += txt(bin_x, by + 190, 'e-waste collection bin', 20) + arrowl([(410, 150), (500, 150)], INK, 5)
put(U, 'expl.7', body + title('Old batteries go to an e-waste bin'))

# ============ industry: medicines from India ============
U = 'sci.chemistry.chemistry-in-industry.L5'
f = Flat(20, 70, 760, 330, -120, 160, -45, 65)
inr = [r for r in M.IND_RINGS]
body = f.base() + f'<g fill="{ORG}" stroke="{INK}" stroke-width="1.5" fill-rule="evenodd">{pathd(f, inr)}</g>'
def med(x, y): return rect(x - 15, y - 12, 30, 24, W, 3, 3) + ln(x, y - 6, x, y + 6, TICK, 5) + ln(x - 6, y, x + 6, y, TICK, 5)
ix, iy = f.P(78.5, 21)
arrs = ''
for lon, lat, dx in ((38, -2, 0), (112, 8, 0), (-58, -12, 0)):
    tx, ty = f.P(lon, lat)
    if lon < 0:
        mx_, my_ = f.P(-10, 35); arrs += arrowl([(ix - 10, iy - 10), (mx_ - 60, my_ - 30), (tx, ty)], '#d7263d', 6) 
    else: arrs += arrowl([(ix, iy), ((ix + tx) / 2, (iy + ty) / 2 - 24), (tx, ty)], '#d7263d', 6)
    arrs += med(tx - (6 if lon < 0 else 0), ty - 22 if lon < 0 else ty - 26)
body += arrs + txt(f.P(-8, 6)[0], f.P(-8, 6)[1], 'Africa', 20) + txt(*f.P(-62, -22), 'South America', 20) + txt(*f.P(112, 38), 'Asia', 20)
body += f.end()
by_ = 470
body += ln(400, by_ - 40, 400, by_ + 60, INK, 6) + poly([(380, by_ + 60), (420, by_ + 60), (400, by_ + 30)], INK, 3) + ln(250, by_ - 24, 550, by_ - 24, INK, 7)
body += ln(250, by_ - 24, 220, by_ + 20, INK, 3) + ln(250, by_ - 24, 290, by_ + 20, INK, 3) + pth(f'M205,{by_+20} h100 q-10,26 -50,26 q-40,0 -50,-26', '#d9dce6', 4)
body += ln(550, by_ - 24, 520, by_ + 20, INK, 3) + ln(550, by_ - 24, 580, by_ + 20, INK, 3) + pth(f'M495,{by_+20} h110 q-10,26 -55,26 q-45,0 -55,-26', '#d9dce6', 4)
body += rect(215, by_ - 40, 80, 60, W, 3, 2) + plain(255, by_ - 12, 'PATENT', 17, w=800) + ln(226, by_ - 2, 284, by_ - 2, GREY, 3) + ln(226, by_ + 8, 270, by_ + 8, GREY, 3)
for k in range(5): body += circ(515 + k * 19, by_ + 2, 7, '#4a6fa5', 2.5) + rect(509 + k * 19, by_ + 10, 12, 9, '#4a6fa5', 2, 3)
body += txt(240, by_ + 84, 'a patent paper', 20) + txt(580, by_ + 84, 'people who need medicine', 20) + plain(400, by_ - 56, '?', 40, w=800)
put(U, 'expl.14', body + title('India\'s generic medicines go out to the world'))

# ============ microcontrollers: many programs against one ============
U = 'sci.electricity.microcontrollers.L5'
body = rect(30, 70, 360, 500, '#fff', 4, 16) + rect(410, 70, 360, 500, '#fff', 4, 16)
body += txt(210, 112, 'A phone', 28) + txt(590, 112, 'A rice cooker', 28)
body += phone(160, 140, 100, 180)
def app(x, y, col, kind):
    b = rect(x - 28, y - 28, 56, 56, col, 4, 12)
    if kind == 'game': b += rect(x - 17, y - 8, 34, 18, W, 3, 8) + ln(x - 9, y - 4, x - 9, y + 6, INK, 3) + ln(x - 14, y + 1, x - 4, y + 1, INK, 3) + circ(x + 8, y + 1, 3.5, RED, 1) + circ(x + 15, y - 3, 3.5, BLUE, 1)
    if kind == 'map': b += poly([(x - 16, y - 12), (x - 5, y - 18), (x + 6, y - 12), (x + 17, y - 18), (x + 17, y + 14), (x + 6, y + 20), (x - 5, y + 14), (x - 16, y + 20)], W, 2.5) + pin(x + 2, y, RED, 5)
    if kind == 'cam': b += rect(x - 18, y - 11, 36, 24, W, 3, 5) + circ(x, y + 1, 8, '#7fb7e6', 3) + rect(x - 8, y - 17, 14, 7, W, 2.5, 2)
    return b
body += app(110, 390, '#ffd84a', 'game') + app(210, 390, '#8fd16a', 'map') + app(310, 390, '#f2a0a8', 'cam')
body += txt(110, 450, 'game', 20) + txt(210, 450, 'map', 20) + txt(310, 450, 'camera', 20) + txt(210, 500, 'you choose which one', 22) + txt(210, 536, 'to run', 22)
body += rect(500, 150, 180, 120, '#e8e2c8', 4, 24) + rect(522, 130, 136, 28, '#c9ced9', 4, 10) + circ(590, 210, 26, W, 4) + circ(590, 210, 6, INK, 1) + rect(520, 270, 140, 14, '#9aa0b4', 3, 5)
body += rect(570, 330, 40, 40, '#2b2f45', 4, 4) + ''.join(ln(558 + 8 * k, 330, 558 + 8 * k, 322, INK, 3) + ln(558 + 8 * k, 370, 558 + 8 * k, 378, INK, 3) for k in range(0)) + txt(590, 404, 'one small chip', 20)
body += arrowl([(590, 424), (590, 462)], INK, 5) + txt(590, 500, 'its one program', 24) + txt(590, 534, 'starts when power arrives', 20)
put(U, 'expl.2', body + title('Many programs, or one'))

# ============ heat: marking the melting ice ============
U = 'sci.energy.heat.L5'
body = rect(40, 80, 720, 230, W, 4, 10)
body += txt(400, 120, 'Mark for the ice left', 24)
for k, (m, s) in enumerate(((4, 78), (3, 62), (2, 46), (1, 30), (0, 0))):
    x = 110 + k * 145
    body += (cube(x, 205, s) if s else f'<ellipse cx="{x}" cy="215" rx="30" ry="9" fill="#bfe3f5" stroke="{INK}" stroke-width="3"/>') + plain(x, 292, f'{m}', 34, w=800)
body += txt(110, 156, 'whole cube', 19) + txt(110 + 4 * 145, 156, 'all melted', 19)
tb, c = table(40, 350, [150, 140, 140, 140, 150], 52, 4, None)
body += tb
for i, h in enumerate(('Surface', '5 min', '10 min', '15 min', '20 min')): body += plain(*c(0, i), h, 20, w=700).replace('<text', '<text dy="7"')
for r, nme in enumerate(('Steel', 'Wood', 'Cloth'), 1): body += plain(*c(r, 0), nme, 20, w=700).replace('<text', '<text dy="7"')
body += pencil(690, 560, -30, 70) if False else ''
put(U, 'setup.e1.2', body + title('Mark each cube from 4 to 0'))

# ============ stored energy: joules by height ============
U = 'sci.energy.stored-energy.L5'
body = ''
cols = (130, 400, 670)
for x in cols: body += rect(x - 120, 70, 240, 480, '#fff', 3, 14)
# 1: bag on a shelf 2 m up
body += rect(70, 460, 180, 10, '#c9a778', 3) + rect(90, 330, 140, 10, '#c9a778', 3) + ln(90, 340, 90, 460, '#a0693a', 6) + ln(230, 340, 230, 460, '#a0693a', 6)
body += poly([(130, 330), (122, 296), (138, 282), (180, 282), (196, 296), (190, 330)], '#e8d9a8', 4) + plain(160, 316, '5 kg', 17, w=700)
body += ln(62, 460, 62, 330, INK, 3) + poly([(62, 330), (56, 342), (68, 342)], INK, 2) + poly([(62, 460), (56, 448), (68, 448)], INK, 2) + txt(54, 400, '2 m', 18, a='end')
body += txt(130, 105, '5 kg bag', 22) + plain(130, 512, '100 joules', 26, w=800)
# 2: child on stairs
for k in range(5): body += rect(300 + k * 26, 460 - (k + 1) * 26, 130 - k * 26 + 20, 26 * (k + 1), '#d8c9a4', 3, 0)
body += person(380, 330 + 0, 1.1) if False else person(412, 302, 1.1)
body += ln(296, 460, 296, 330, INK, 3) + poly([(296, 330), (290, 342), (302, 342)], INK, 2) + poly([(296, 460), (290, 448), (302, 448)], INK, 2) + txt(290, 400, '3 m', 18, a='end')
body += txt(400, 105, 'child of 50 kg', 22) + plain(400, 512, '1,500 joules', 26, w=800)
# 3: tank on tower 100 m
body += poly([(640, 440), (700, 440), (690, 170), (650, 170)], '#9aa0b4', 4) + ''.join(ln(646 + k, 440 - 0, 696 - k, 170, INK, 0) for k in range(0))
body += ''.join(ln(645 + (k % 2) * 4, 170 + k * 30, 695 - (k % 2) * 4, 170 + (k + 1) * 30, INK, 2) for k in range(9))
body += rect(630, 110, 80, 60, '#4aa3df', 4, 8) + plain(670, 150, '1,000 kg', 17, W, w=700) + rect(560, 440, 220, 12, '#c9a778', 3)
body += ln(580, 440, 580, 170, INK, 3) + poly([(580, 170), (574, 182), (586, 182)], INK, 2) + poly([(580, 440), (574, 428), (586, 428)], INK, 2) + txt(574, 320, '100 m', 18, a='end')
body += txt(670, 105, 'roof tank of water', 20) + plain(670, 500, '1,000,000', 26, w=800) + plain(670, 530, 'joules', 26, w=800)
body += txt(400, 574, '10 × kilograms × metres = joules', 24)
put(U, 'expl.3', body + title('The higher, the more energy stored'))

# ============ gene editing: rules, dice and copying ============
U = 'sci.frontiers.gene-editing.L4'
body = rect(40, 380, 720, 190, '#c9a778', 4, 6) + rect(40, 540, 720, 40, '#a0693a', 4)
body += rect(70, 110, 260, 250, W, 4, 8) + plain(200, 146, 'RULE BOOK', 24, w=800) + ln(70, 160, 330, 160, INK, 3)
for k, nm in enumerate(('new DNA added?', 'size of the change', 'safe to eat?')):
    body += rect(90, 180 + k * 52, 26, 26, W, 3, 3) + (tick(103, 193, .8) if k == 0 else '') + plain(130, 200 + k * 52, nm, 20, a='start', w=600)
body += rect(380, 300, 80, 36, '#c0584a', 4, 8) + rect(404, 240, 32, 62, '#a0693a', 4, 12) + rect(396, 232, 48, 14, '#a0693a', 4, 6)
body += rect(380, 336, 140, 14, '#fff', 3, 3) + txt(450, 370, 'rubber stamp', 18) if False else ''
body += rect(570, 230, 150, 70, '#7fb7e6', 3, 6) + plain(645, 274, 'APPROVED', 22, w=800) + f'<polygon points="400,330 470,330 470,342 400,342" fill="#c0584a" stroke="{INK}" stroke-width="3"/>'
body += rect(90, 410, 140, 100, '#e8c88a', 4, 6) + plain(160, 468, 'edited crop', 22, w=700) + ln(90, 436, 230, 436, '#a0693a', 3)
body += rect(570, 410, 150, 100, '#e8c88a', 4, 6) + plain(645, 460, 'gene-altered', 21, w=700) + plain(645, 484, 'crop', 21, w=700) + ln(570, 436, 720, 436, '#a0693a', 3)
body += plain(400, 480, '?', 90, '#d7263d', w=900)
put(U, 'term.42', body + title('Which rule? A desk, a stamp, a question'))

body = rect(40, 100, 320, 400, W, 4, 10) + txt(200, 140, 'Roll a die for each square', 22)
body += rect(110, 170, 90, 90, W, 4, 14) + ''.join(circ(*p, 9, INK, 1) for p in ((135, 195), (175, 195), (135, 235), (175, 235)))
body += txt(200, 350, 'roll again for a 5 or a 6', 20)
body += rect(430, 100, 330, 400, '#fff', 4, 10) + txt(595, 140, 'Key', 28)
for k, (n, l, col) in enumerate(((1, 'A', '#e8593b'), (2, 'T', '#4aa3df'), (3, 'G', '#f6c744'), (4, 'C', '#5fae4a'))):
    y = 190 + k * 70
    body += rect(470, y - 26, 52, 52, W, 3.5, 10) + ''.join(circ(470 + 26 + dx, y + dy, 5, INK, 1) for dx, dy in {1: [(0, 0)], 2: [(-10, -10), (10, 10)], 3: [(-12, -12), (0, 0), (12, 12)], 4: [(-10, -10), (10, -10), (-10, 10), (10, 10)]}[n]) + plain(560, y + 4, '=', 30, w=800) + rect(600, y - 26, 52, 52, col, 3.5, 10) + plain(626, y + 12, l, 34, W, w=800)
body += rect(120, 530, 560, 50, W, 3, 8) + txt(400, 564, 'A is for adenine, T thymine, G guanine, C cytosine', 19) if False else ''
put(U, 'setup.e1.1', body + title('A die gives each letter'))

rnd = random.Random(3)
def letters(n): return ''.join(rnd.choice('ATGC') for _ in range(n))
body = rect(40, 90, 330, 330, W, 4, 8) + txt(205, 126, 'original strip', 22)
for r in range(5): body += plain(205, 172 + r * 52, ' '.join(letters(8)), 24, a='middle', w=700)
body += rect(430, 90, 330, 330, W, 4, 8) + txt(595, 126, 'your copy', 22)
for r in range(3): body += plain(595, 172 + r * 52, ' '.join(letters(8)), 24, a='middle', w=700)
body += ln(470, 280, 720, 280, '#c9d8ee', 2) + ln(470, 332, 720, 332, '#c9d8ee', 2) + ln(470, 384, 720, 384, '#c9d8ee', 2)
body += pencil(690, 400, -35, 50)
body += stopwatch(200, 510, 52, sweep=180) + txt(300, 505, '30 seconds', 26, a='start') + txt(300, 540, 'for each row', 22, a='start')
put(U, 'setup.e2.1', body + title('Copy one row every 30 seconds'))

# ============ story of life ============
U = 'sci.evolution.story-of-life.L4'
X0, X1 = 760, 40       # cm 0 at right
px = lambda cm: X0 - cm * 18
body = rect(40, 380, 720, 30, '#e8c88a', 4, 6)
for cm in range(0, 41):
    x = px(cm); body += ln(x, 380, x, 380 + (20 if cm % 5 == 0 else 10), INK, 2.5 if cm % 5 == 0 else 1.5)
    if cm % 5 == 0: body += plain(x, 440, cm, 20, w=700)
body += txt(400, 480, 'centimetres from the end of the rope (1 cm = 1 crore years)', 21) + txt(px(0) - 4, 520, 'today', 21, a='end')
# seed at 36
x = px(36); body += ln(x, 300, x, 380, INK, 3) + elp(x, 280, 18, 24, '#a0693a', 4, 20) + txt(x, 238, 'seed', 24)
# dinosaur among ferns at 23
x = px(23); body += ln(x, 300, x, 380, INK, 3)
dino = elp(0, 0, 44, 24, '#7aa36b', 4) + pth('M30,-8 C50,-20 54,-60 70,-84', 'none', 14).replace(f'stroke="{INK}"', 'stroke="#7aa36b"') + circ(74, -88, 11, '#7aa36b', 3.5) + rect(-30, 14, 14, 34, '#7aa36b', 3.5, 4) + rect(10, 14, 14, 34, '#7aa36b', 3.5, 4) + pth('M-44,0 q-30,6 -50,28', 'none', 12).replace(f'stroke="{INK}"', 'stroke="#7aa36b"')
body += f'<g transform="translate({x-10} 256) scale(.75)">{dino}</g>'
body += pth(f'M{x-90},300 q10,-40 30,-50 q-6,30 -4,50', '#5fae4a', 3) + pth(f'M{x+84},300 q8,-34 -2,-70 q18,30 12,70', '#5fae4a', 3) + txt(x - 20, 196, 'dinosaur', 24)
# flower at 13
x = px(13); body += ln(x, 300, x, 380, INK, 3) + ln(x, 300, x, 240, '#4f9a3c', 6)
body += ''.join(elp(x + 20 * math.cos(a), 232 + 20 * math.sin(a), 11, 11, '#f28cb0', 3) for a in [k * math.pi / 3 for k in range(6)]) + circ(x, 232, 9, '#ffd84a', 3) + txt(x, 178, 'flower', 24)
put(U, 'expl.14', body + title('The last 40 centimetres of the rope'))

body = rect(250, 90, 300, 220, W, 4, 6) + fish(380, 200, 1.35) + rect(70, 380, 120, 150, '#fff', 3.5, 4) + ln(90, 420, 170, 420, '#c9d8ee', 2) + ln(90, 460, 170, 460, '#c9d8ee', 2) + pencil(200, 500, -20, 60) + txt(130, 560, 'blank slip', 20)
body += stopwatch(660, 200, 64, sweep=60) + txt(660, 306, '10 seconds', 22) + txt(400, 340, 'looking at the drawing', 22)
body += ln(520, 160, 560, 175, INK, 0) if False else ''
put(U, 'setup.e1.1', body + title('Look for 10 seconds, then draw'))

body = rect(60, 100, 300, 300, W, 4, 6) + txt(210, 136, 'slip 1', 24) + fish(190, 260, 1.3, ('stripes', 'eye', 'fin', 'tail'))
body += rect(440, 100, 300, 300, W, 4, 6) + txt(590, 136, 'slip 8', 24) + fish(570, 260, 1.3, ('eye', 'fin2', 'spots', 'tail', 'bump'))
body += f'<ellipse cx="190" cy="262" rx="62" ry="50" fill="none" stroke="#2f6fd0" stroke-width="5" stroke-dasharray="1 0"/>' + f'<ellipse cx="560" cy="318" rx="48" ry="40" fill="none" stroke="#d7263d" stroke-width="5"/>' + f'<circle cx="566" cy="224" r="26" fill="none" stroke="#d7263d" stroke-width="5"/>'
body += f'<ellipse cx="150" cy="470" rx="24" ry="16" fill="none" stroke="#2f6fd0" stroke-width="5"/>' + txt(190, 478, 'lost parts', 22, a='start') + f'<ellipse cx="450" cy="470" rx="24" ry="16" fill="none" stroke="#d7263d" stroke-width="5"/>' + txt(490, 478, 'new parts', 22, a='start')
put(U, 'setup.e1.3', body + title('Circle what is new and what is lost'))

# ============ balanced forces: a rough cardboard shape ============
U = 'sci.forces.balanced-forces.L5'
shape = [(150, 150), (300, 90), (400, 130), (520, 80), (650, 170), (610, 290), (660, 400), (520, 480), (420, 430), (300, 520), (170, 450), (190, 330), (120, 250)]
body = poly(shape, '#d9b77e', 4.5) + pth('M200,200 q60,-30 100,0 M260,400 q50,20 90,-10 M470,330 q40,-20 70,10', 'none', 2.5, 'style="opacity:.35"')
for n, (x, y) in enumerate(((185, 195), (595, 215), (320, 470)), 1): body += circ(x, y, 12, '#fff6e0', 3.5) + plain(x + 20, y - 18, n, 24, w=800)
body += txt(400, 560, 'three small holes near the edge', 22)
put(U, 'setup.e2.0', body + title('Cut an uneven shape'))

# ============ population change: the island table ============
U = 'sci.evolution.population-change.L5'
body = notebook(70, 70, 660, 460)
tb, c = table(110, 110, [110, 130, 130, 130, 130], 62, 5, None)
body += tb
for i, h in enumerate(('Round', 'Island A', 'Island B', 'Island C', 'Island D')): body += plain(*c(0, i), h, 19, w=700).replace('<text', '<text dy="7"')
for r, v in enumerate(('Start', '1', '2', '3'), 1): body += plain(*c(r, 0), v, 22, w=700).replace('<text', '<text dy="8"')
for i in range(1, 5): body += plain(*c(1, i), 4, 24, col=GREY, w=700).replace('<text', '<text dy="8"')
x, y = c(2, 1); body += plain(x, y, 6, 34, '#2b3a8a', w=800).replace('<text', '<text dy="11"') + pencil(x + 70, y + 40, -30, 70)
body += txt(400, 575, 'dark beans out of 8 on each island', 21)
put(U, 'setup.e1.4', body + title('Write the number of dark beans'))

# ============ seasons: day length sum ============
U = 'sci.day-night-seasons.seasons.L5'
body = notebook(60, 70, 680, 480)
tb, c = table(100, 110, [150, 130, 130, 160], 56, 4, None)
body += tb
for i, h in enumerate(('City', 'Sunrise', 'Sunset', 'Day length')): body += plain(*c(0, i), h, 20, w=700).replace('<text', '<text dy="7"')
for r, nm in enumerate(('Kanyakumari', 'Chennai', 'Delhi'), 1): body += plain(*c(r, 0), nm, 18, w=700).replace('<text', '<text dy="6"')
body += rect(110, 360, 560, 150, '#fffbe6', 3, 10) + txt(390, 392, 'one day length, worked out (made-up numbers)', 19)
body += plain(390, 450, 'sunset − sunrise = day length', 24, w=700) + plain(390, 488, '18:40 − 05:30 = 13 h 10 min', 28, '#2b3a8a', w=800)
body += pencil(690, 330, -30, 70)
put(U, 'setup.e3.1', body + title('Take sunrise away from sunset'))

# ============ time zones: phone with a table ============
U = 'sci.day-night-seasons.time-zones.L5'
body = phone(250, 60, 300, 520)
body += rect(270, 100, 260, 440, '#fff', 0, 0)
body += rect(270, 100, 260, 40, '#dfe9f7', 2.5, 0) + plain(280, 127, 'City', 15, a='start', w=700) + plain(380, 127, 'Sunrise', 15, a='start', w=700) + plain(459, 127, 'Sunset', 15, a='start', w=700)
for k, nm in enumerate(('Chennai', 'Delhi', 'Mumbai', 'Kolkata', 'Guwahati')):
    y = 180 + k * 62
    body += ln(270, y - 24, 530, y - 24, '#c9d8ee', 2) + plain(278, y + 4, nm, 17, a='start', w=600) + rect(402, y - 10, 46, 14, '#c9d8ee', 0, 5) + rect(478, y - 10, 46, 14, '#c9d8ee', 0, 5)
body += txt(600, 300, 'one date,', 22, a='start') + txt(600, 330, 'five cities', 22, a='start') + arrowl([(595, 300), (545, 300)], INK, 5)
put(U, 'setup.e1.0', body + title('Look up sunrise and sunset'))

# ============ animal learning: a map kept in the head ============
U = 'sci.animal-behaviour.animal-learning.L5'
head = ('M300,520 L300,440 Q170,420 160,290 Q150,130 300,90 Q470,60 540,190 L575,262 Q580,276 560,280 L545,282 Q548,320 530,340 Q520,380 470,400 L440,440 L440,520Z')
body = f'<path d="{head}" fill="#f4dcc2" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
body += rect(220, 150, 270, 200, '#e8f1d2', 3.5, 14)
body += ''.join(rect(x, y, w_, h_, c_, 3, 4) for x, y, w_, h_, c_ in ((240, 170, 60, 40, '#e8a07a'), (330, 168, 70, 36, '#f2c46a'), (415, 172, 56, 50, '#9ac0e0'), (245, 280, 70, 48, '#c9a0dc'), (420, 270, 52, 56, '#e8a07a')))
body += thickline([(210, 250), (350, 250), (350, 340)], '#ffffff', 14) + thickline([(210, 250), (480, 250)], '#ffffff', 14)
body += thickline([(225, 250), (350, 250), (350, 320), (440, 330)], '#d7263d', 5, '10 8') + pin(225, 250, '#2a9d8f', 9) + pin(440, 330, RED, 9)
body += txt(230, 232 + 0, 'home', 18, a='middle') + txt(440, 360, 'new shop', 18, a='middle')
body += txt(400, 560, 'a map kept in the mind, built by walking about', 22) + arrowl([(620, 150), (560, 190)], INK, 4) + txt(640, 135, 'your head', 20, a='middle')
put(U, 'term.18', body + title('A cognitive map'))

# ============ animal societies: a honeybee's life ============
U = 'sci.animal-behaviour.animal-societies.L4'
X = lambda d: 60 + (d - 1) * 17.5      # day 1 .. 40
body = ''
stages = ((1, 3, 'clean cells', '#f2c46a'), (3, 10, 'nurse', '#f2a0a8'), (10, 21, 'build wax, pack food, guard', '#bfe3a8'), (21, 40, 'forage', '#9ac0e0'))
for a, b, nm, col in stages:
    body += rect(X(a), 330, X(b) - X(a), 44, col, 3.5, 6)
for d in (1, 5, 10, 15, 20, 25, 30, 35, 40): body += ln(X(d), 374, X(d), 386, INK, 3) + plain(X(d), 414, d, 20, w=700)
body += txt(400, 450, 'day of her life', 21)
def hexcell(x, y, r, col='#f2c46a'):
    return poly([(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], col, 3.5)
# icons
body += hexcell(X(2), 190, 34, '#fff3c4') + pth(f'M{X(2)+20},160 l6,-12 l6,12 l-6,12z', '#ffd84a', 2.5) + pth(f'M{X(2)-34},150 l5,-10 l5,10 l-5,10z', '#ffd84a', 2.5) + txt(X(2) + 8, 262, 'clean', 19, a='middle')
x = X(6.5); body += hexcell(x, 190, 34, '#fff3c4') + elp(x, 196, 15, 9, '#fffaf0', 3) + txt(x, 262, 'nurse', 19, a='middle')
x = X(12.5); body += hexcell(x - 22, 200, 24, '#f2c46a') + hexcell(x + 22, 200, 24, '#f2c46a') + hexcell(x, 160, 24, '#f2c46a') + txt(x, 262, 'wax', 19, a='middle')
x = X(17.5); body += pth(f'M{x-28},240 L{x-28},170 Q{x},130 {x+28},170 L{x+28},240Z', '#a0693a', 4) + rect(x - 8, 196, 16, 44, '#2b2f45', 3, 3) + txt(x, 262, 'guard', 19, a='middle')
x = X(30); body += ln(x, 240, x, 170, '#4f9a3c', 7) + ''.join(elp(x + 24 * math.cos(a), 150 + 24 * math.sin(a), 13, 13, '#f28cb0', 3) for a in [k * math.pi / 3 for k in range(6)]) + circ(x, 150, 11, '#ffd84a', 3) + txt(x, 262, 'fly out for nectar: forager', 19, a='middle')
body += txt(400, 500, "The ages are only a rough guide: the hive's needs can change them", 21)
put(U, 'expl.2', body + title('A worker honeybee changes jobs as she ages'))

# ============ map helpers ============
CT = {}
for _f in L.FEATS: CT[_f['properties']['ADMIN']] = rings_of(_f['geometry'])
CT['India'] = M.IND_RINGS
def worldc(f, fills=None, land='#e9e3c8', sea=OCEAN, bsw=.8):
    """world map from Natural Earth countries; India from India's own outline; fills {country: colour}"""
    fills = fills or {}
    b = (f'<defs><clipPath id="{f.id}"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath></defs>'
         f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="{sea}"/><g clip-path="url(#{f.id})">')
    for n, rs in CT.items():
        b += f'<g fill="{fills.get(n, land)}" stroke="#a89f7c" stroke-width="{bsw}" stroke-linejoin="round" fill-rule="evenodd">{pathd(f, rs)}</g>'
    return b
def ctr(f, name):
    r = max(CT[name], key=lambda r: len(r)); xs = [p[0] for p in r]; ys = [p[1] for p in r]
    return f.P((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
def paw(x, y, s=1, col='#3b2a1a'):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}"><ellipse cx="0" cy="5" rx="9" ry="7.5"/><ellipse cx="-11" cy="-5" rx="4" ry="5.5"/><ellipse cx="-4" cy="-12" rx="4" ry="5.5"/>'
            f'<ellipse cx="5" cy="-12" rx="4" ry="5.5"/><ellipse cx="12" cy="-5" rx="4" ry="5.5"/></g>')
def clockface(x, y, r, h, m): return clock(x, y, r, h, m)

# ============ air: weather map with a pressure number ============
U = 'sci.air.air-around-us.L5'
f = Fmap(250, 70, 480, 66, 100, 5.5, 37.5)
body = india(f) + ''.join(thickline(pl, '#2a6eaf', 3.5) for pl in [])
cxl, cyl = f.P(80, 22)
for k, (r, v) in enumerate(((150, 1010), (105, 1006), (62, 1002))):
    body += f'<ellipse cx="{cxl}" cy="{cyl}" rx="{r*.85}" ry="{r*.7}" fill="none" stroke="#c0584a" stroke-width="4"/>' + plain(cxl + r * .85 * .7, cyl - r * .7 * .72, v, 17, '#8a2a1a', w=800)
body += plain(cxl, cyl + 18, 'L', 52, '#c0584a', w=900)
body += f.end()
body += rect(20, 150, 215, 220, W, 3.5, 12) + txt(127, 184, 'pressure in', 20) + txt(127, 208, 'hectopascals', 20) + plain(127, 270, '1002', 48, '#8a2a1a', w=900) + txt(127, 304, 'hPa', 24) + txt(127, 340, '= 100,200 pascals', 18)
body += txt(400, 592, 'a made-up example, not today\'s weather', 19)
put(U, 'term.19', body + title('A weather map and its pressure number'))

# ============ animal societies: home range and territory ============
U = 'sci.animal-behaviour.animal-societies.L5'
body = rect(40, 70, 720, 480, '#d7ebb8', 4, 12) + ''.join(ell_ for ell_ in [elp(150, 460, 90, 38, '#9ac0e0', 3) + elp(650, 140, 70, 34, '#9ac0e0', 3)])
herd = [(110, 440), (190, 360), (130, 260), (230, 200), (350, 270), (330, 400), (460, 480), (560, 400), (640, 320), (560, 230), (470, 140), (360, 130)]
body += arrowl(path_ll(Flat(0, 0, 1, 1, 0, 1, 0, 1), []) or [(0, 0), (1, 1)], INK, 0) if False else ''
sm = smooth(herd, 8); body += thickline(sm, '#a0693a', 6) + arrowl(sm[-2:], '#a0693a', 6)
body += txt(430, 528, 'home range of a herd: other herds may come too', 21)
body += f'<circle cx="610" cy="200" r="52" fill="#ffffff" fill-opacity=".5" stroke="{INK}" stroke-width="4.5" stroke-dasharray="3 9" stroke-linecap="round"/>' + circ(610, 200, 8, '#e8593b', 3)
body += txt(610, 278, 'territory of one bird', 22) + txt(610, 302, 'she keeps others out', 19) + txt(200, 140, 'wandering line:', 21, a='middle') + txt(200, 166, 'where the herd walks in a year', 19)
put(U, 'term.5', body + title('Home range and territory'))

# ============ baboon troop: GPS tracks ============
U = 'sci.animal-behaviour.animal-societies.L5'
body = rect(40, 70, 720, 480, '#e8dcaa', 4, 12)
rnd = random.Random(11)
for k in range(6):
    y0 = 220 + k * 34; pts_ = [(90, y0 + rnd.uniform(-6, 6))] + [(90 + 90 * j, y0 + rnd.uniform(-18, 18)) for j in range(1, 7)]
    body += arrowl([(x, y) for x, y in pts_], GREY, 4, '2 9')
big = [(560, 300), (470, 290), (400, 320), (360, 380), (390, 340), (450, 290), (520, 260), (620, 250), (700, 255)]
big = [(540, 380), (460, 395), (400, 370), (380, 330), (420, 300), (520, 285), (620, 280), (700, 280)]
body += arrowl(smooth(big, 6), '#d7263d', 7) + circ(540, 380, 10, '#d7263d', 3)
body += txt(400, 120, 'GPS tracks of the troop, seen from above', 22) + txt(250, 490, 'most of the troop goes right', 22) + txt(560, 440, 'a big male sets off left,', 21) + txt(560, 466, 'then bends to join them', 21)
body += ln(60, 520, 60, 520, INK, 0) + txt(400, 575, 'a schematic picture, not real data', 19)
put(U, 'expl.3', body + title('Rank is not the same as leading'))

# ============ migration: a chain of lakes ============
U = 'sci.animal-behaviour.migration.L4'
f = Fmap(250, 70, 500, 55, 120, 5, 78)
body = region(f)
chain = [(82, 71), (77, 62), (73, 52), (73, 44), (74, 36), (77, 28), (79, 21)]
body += f.end(thickline([f.P(*p) for p in chain[:3]], '#2a6eaf', 5, '4 10') + thickline([f.P(*p) for p in chain[4:]], '#2a6eaf', 5, '4 10')
              + ''.join(circ(*f.P(*p), 11, '#4aa3df', 3.5) for i, p in enumerate(chain) if i != 3))
bx, by = f.P(*chain[3]); body += circ(bx, by, 11, '#e0e0e0', 3.5) + cross(bx, by, .9)
body += txt(600, f.P(82, 71)[1] + 6, 'breeding ground', 21, a='start') + ln(f.P(82, 71)[0] + 16, f.P(82, 71)[1], 592, f.P(82, 71)[1], INK, 2.5)
body += txt(600, f.P(79, 21)[1] + 6, 'winter in India', 21, a='start') + ln(f.P(79, 21)[0] + 16, f.P(79, 21)[1], 592, f.P(79, 21)[1], INK, 2.5)
body += txt(600, f.P(*chain[2])[1] + 6, 'stopover lakes', 21, a='start') + ln(f.P(*chain[2])[0] + 16, f.P(*chain[2])[1], 592, f.P(*chain[2])[1], INK, 2.5)
body += txt(600, by - 6, 'one link lost:', 21, a='start') + txt(600, by + 20, 'a drained lake', 21, a='start') + ln(bx + 16, by, 592, by, INK, 2.5)
fx, fy = bx - 60, by - 60
for dx, dy in ((0, 0), (22, 10), (-20, 12), (44, 20)): body += pth(f'M{fx+dx-12},{fy+dy-6} q12,10 12,10 q0,0 12,-10', 'none', 4)
body += arrowl([(fx + 10, fy + 40), (fx - 20, fy + 80), (fx - 30, fy + 110)], INK, 4, '3 8') + circ(fx - 32, fy + 124, 11, '#4aa3df', 3.5, 'stroke-dasharray="4 4"') + txt(240, fy + 90, 'a flock looks', 20, a='end') + txt(240, fy + 114, 'for another lake', 20, a='end')
put(U, 'expl.3', body + title('A flyway is a chain of places'))

# ============ migration: turtle tank and the Atlantic ring ============
U = 'sci.animal-behaviour.migration.L5'
f = Flat(330, 90, 440, 400, -100, 20, -8, 62)
land = f.base()
ring = [(-79, 27), (-72, 35), (-58, 39), (-40, 41), (-20, 40), (-12, 33), (-18, 24), (-30, 17), (-45, 16), (-62, 19), (-75, 22)]
sm = smooth(ring + [ring[0]], 6)
body = land + f.end(thickline([f.P(*p) for p in sm[:-1]], '#d7263d', 6) + arrowl([f.P(*p) for p in sm[-3:]], '#d7263d', 6))
spots = ((-15, 39, '1'), (-23, 17, '2'), (-56, 20, '3'))
for lo, la, n in spots: x, y = f.P(lo, la); body += circ(x, y, 15, '#fff', 3.5) + plain(x, y + 7, n, 20, w=800)
body += pin(*f.P(-80.5, 27.5), '#f2a516', 8) + txt(*(lambda p: (p[0] + 8, p[1] + 36))(f.P(-80.5, 27.5)), 'Florida', 19, a='start') + txt(*f.P(-12, 50), 'Portugal side', 18, a='end') if False else ''
body += pin(*f.P(-80.5, 27.5), '#f2a516', 8) + txt(f.P(-80.5, 27.5)[0] + 6, f.P(-80.5, 27.5)[1] + 36, 'Florida', 19, a='start')
body += txt(550, 75, 'the ring of currents', 21) + txt(550, 520, '1, 2 and 3: places whose field was copied', 19)
# tank with coils
tx, ty = 150, 300
body += circ(tx, ty, 90, '#bfe3f5', 4.5) + ''.join(f'<ellipse cx="{tx}" cy="{ty}" rx="{112+8*k}" ry="{112+8*k}" fill="none" stroke="#c0584a" stroke-width="5"/>' for k in range(2))
body += elp(tx, ty, 26, 18, '#7aa36b', 4) + circ(tx + 28, ty - 4, 8, '#7aa36b', 3.5) + elp(tx - 12, ty - 20, 14, 7, '#7aa36b', 3, -30) + elp(tx - 12, ty + 20, 14, 7, '#7aa36b', 3, 30) + elp(tx + 12, ty - 20, 14, 7, '#7aa36b', 3, 30) + elp(tx + 12, ty + 20, 14, 7, '#7aa36b', 3, -30)
body += arrowl([(tx, ty - 50), (tx + 40, ty - 62)], INK, 4) if False else ''
body += txt(tx, ty + 170, 'a hatchling swims', 19) + txt(tx, ty + 194, 'in a round tank', 19) + txt(tx, ty - 150, 'coils copy the field', 19) + txt(tx, ty - 126, 'of one place on the ring', 19)
body += ln(tx + 20, ty - 122, 380, 150, INK, 0)
put(U, 'expl.14', body + title('Each place has a magnetic address'))

# ============ migration: pigeon track ============
U = 'sci.animal-behaviour.migration.L5'
body = rect(40, 70, 720, 480, '#d7ebb8', 4, 10)
rnd = random.Random(5)
for k in range(14):
    x = 60 + (k % 5) * 140 + rnd.randint(-10, 10); y = 90 + (k // 5) * 150 + rnd.randint(-8, 8)
    body += rect(x, y, rnd.randint(70, 110), rnd.randint(60, 100), rnd.choice(['#e8dcaa', '#bfe3a8', '#c9d99a', '#f2e6a8']), 2.5, 4)
road = '#ffffff'
body += thickline([(40, 450), (200, 450), (330, 330), (330, 200), (330, 100), (330, 70)], '#8c93a8', 22) + thickline([(330, 330), (560, 330), (760, 330)], '#8c93a8', 22)
body += thickline([(40, 450), (200, 450), (330, 330), (330, 70)], road, 4, '14 10') + thickline([(330, 330), (760, 330)], road, 4, '14 10')
body += ln(110, 450, 700, 160, INK, 4, '4 12')
body += thickline([(110, 450), (205, 446), (325, 326), (328, 250), (332, 160), (700, 160)][:5] + [(330, 330), (330, 200)], 'none', 0) if False else ''
tr = [(110, 446), (200, 444), (322, 336), (338, 326), (338, 250), (336, 170), (420, 160), (560, 158), (700, 160)]
body += arrowl(tr, '#d7263d', 6)
body += circ(110, 450, 12, '#f2a516', 3.5) + txt(110, 490, 'loft', 21) + circ(700, 160, 12, '#2a9d8f', 3.5) + txt(700, 128, 'release', 21) if False else ''
body += circ(700, 160, 12, '#2a9d8f', 3.5) + txt(700, 128, 'start', 21) + circ(110, 450, 12, '#f2a516', 3.5) + txt(110, 490, 'home', 21)
body += rect(380, 182, 190, 38, W, 3, 8) + txt(475, 209, 'shortest way', 21) + rect(380, 366, 330, 38, W, 3, 8) + txt(545, 393, 'the bird follows the road', 21)
body += circ(330, 330, 20, 'none', 3) if False else ''
put(U, 'expl.16', body + title('Near home, pigeons follow roads they know'))

# ============ swachh bharat: four places ============
U = 'sci.environment.swachh-bharat.L3'
f = Fmap(190, 65, 480, 67, 99, 6, 37.5)
body = india(f)
places = (('Indore', 75.86, 22.72), ('Ambikapur', 83.2, 23.12), ('Alappuzha', 76.33, 9.49), ('Mawlynnong', 91.92, 25.2))
body += f.end()
for nm, lo, la in places: body += pin(*f.P(lo, la), RED, 9)
def box(x, y, w, h, nm, inner, px_, py_):
    return rect(x, y, w, h, W, 3.5, 10) + inner + plain(x + w / 2, y + h - 10, nm, 19, w=800) + ln(x + (w if x < 400 else 0), y + h / 2, px_, py_, INK, 2.5)
def truck(x, y):
    return rect(x - 50, y - 24, 62, 40, '#e8e2c8', 3.5, 3) + rect(x + 12, y - 12, 30, 28, '#4aa3df', 3.5, 3) + ''.join(rect(x - 46 + 19 * k, y - 20, 16, 30, c, 2, 2) for k, c in enumerate(('#5fae4a', '#4aa3df', '#e8593b'))) + circ(x - 28, y + 18, 9, INK, 2) + circ(x + 28, y + 18, 9, INK, 2)
def shed(x, y): return poly([(x - 56, y - 6), (x, y - 40), (x + 56, y - 6)], '#c0584a', 3.5) + rect(x - 48, y - 6, 96, 40, '#e8dcaa', 3.5, 0) + ''.join(poly([(x - 34 + 30 * k, y + 34), (x - 20 + 30 * k, y + 10), (x - 6 + 30 * k, y + 34)], c, 2.5) for k, c in enumerate(('#4aa3df', '#f6c744', '#5fae4a')))
def bins(x, y): return ''.join(rect(x - 54 + 38 * k, y - 20, 32, 44, '#8a5a2a', 3.5, 4) + ln(x - 50 + 38 * k, y - 8, x - 26 + 38 * k, y - 8, '#c9a778', 2.5) + pth(f'M{x-48+38*k},{y-20} q10,-12 20,0', '#5fae4a', 3) for k in range(3))
def bamboo(x, y): return poly([(x - 30, y - 34), (x + 30, y - 34), (x + 8, y + 30), (x - 8, y + 30)], '#d9c27a', 3.5) + ''.join(ln(x - 26 + 11 * k, y - 28, x - 7 + 3.5 * k, y + 26, '#a08a3a', 2) for k in range(5))
body += box(15, 70, 165, 135, 'Indore', truck(97, 125), *f.P(75.86, 22.72))
body += box(620, 380, 165, 135, 'Ambikapur', shed(702, 440), *f.P(83.2, 23.12))
body += box(15, 420, 165, 135, 'Alappuzha', bins(97, 480), *f.P(76.33, 9.49))
body += box(620, 70, 165, 135, 'Mawlynnong', bamboo(702, 125), *f.P(91.92, 25.2))
put(U, 'expl.15', body + title('Four ways to keep a place clean'))

# ============ rhythms: time zone stripes ============
U = 'sci.day-night-seasons.rhythms-of-nature.L5'
f = Flat(20, 110, 760, 380, -180, 180, -60, 80)
cols = ('#ffd9a0', '#bfe3f5')
body = worldc(f, None, '#f4f1e4', OCEAN)
body += ''.join(f'<rect x="{f.P(-180 + 15 * k, 0)[0]:.1f}" y="{f.y}" width="{f.w/24:.1f}" height="{f.h}" fill="{["#f6c744", "#4aa3df"][k % 2]}" fill-opacity=".3"/>' for k in range(24))
body += f.end()
for i, hh in enumerate((10, 11, 12, 1, 2)):
    x = 260 + 70 * i; body += clockface(x, 534, 26, hh, 0)
body += txt(400, 592, 'each band is 15 degrees wide: neighbouring bands are one hour apart', 19)
put(U, 'term.24', body + title('A time zone is a band with one clock time'))

# ============ time zones: lat and long, GPS, India sunrise ============
U = 'sci.day-night-seasons.time-zones.L5'
f = Fmap(260, 60, 500, 67, 99, 5.5, 37.5)
body = india(f); cx_, cy_ = f.P(80.27, 13.08)
body += ln(f.x, cy_, cx_, cy_, '#d7263d', 3, '8 6') + ln(cx_, f.y + f.h, cx_, cy_, '#2a6eaf', 3, '8 6') + f.end() + pin(cx_, cy_, RED, 10) + txt(cx_ + 14, cy_ - 12, 'Chennai', 20, a='start')
body += rect(20, 150, 215, 130, W, 3.5, 12) + plain(127, 198, '13° N', 40, '#d7263d', w=900) + txt(127, 226, 'how far north', 19) + txt(127, 262, 'of the Equator', 19)
body += rect(20, 320, 215, 130, W, 3.5, 12) + plain(127, 368, '80° E', 40, '#2a6eaf', w=900) + txt(127, 396, 'how far east of', 19) + txt(127, 422, 'the Greenwich line', 19)
put(U, 'term.25', body + title('A place has two numbers'))

U = 'sci.day-night-seasons.time-zones.L5'
body = phone(330, 270, 140, 270, '#cfeaf8')
fp = (370, 330, 90, 150)
body += thickline([(345, 440), (400, 380), (455, 395)], '#ffffff', 10) + thickline([(400, 300), (410, 380), (400, 500)], '#ffffff', 10)
body += circ(405, 400, 14, RED, 3.5) + '<circle cx="405" cy="400" r="30" fill="none" stroke="#e8593b" stroke-width="3" stroke-dasharray="3 5"/>'
for sx, sy in ((150, 120), (400, 90), (650, 120)):
    body += M.sat(sx, sy, 1.8) + thickline([(sx, sy + 30), (405, 392)], '#f2a516', 3.5, '8 8')
body += txt(150, 190, 'satellite', 21) + txt(400, 160, 'satellite', 21) + txt(650, 190, 'satellite', 21) + txt(400, 575, 'the phone works out where it is from the signals', 21)
put(U, 'term.40', body + title('A phone finds its dot from satellites'))

U = 'sci.day-night-seasons.time-zones.L5'
f = Fmap(260, 60, 500, 67, 99, 5.5, 37.5)
body = india(f); dx, dy = f.P(94.91, 27.48); mx, my = f.P(78.12, 9.92)
body += f.end() + pin(dx, dy, '#f2a516', 9) + pin(mx, my, '#4a3aa0', 9)
body += rect(40, 90, 190, 190, '#ffd9a0', 4, 10) + sun(135, 160, 28) + poly([(40, 280), (90, 220), (140, 255), (190, 215), (230, 280)], '#5fae4a', 4) + clockface(135, 225, 0.1, 6, 0) if False else ''
body += rect(20, 70, 200, 190, '#ffe6b0', 4, 10) + poly([(20, 260), (70, 205), (120, 235), (170, 200), (220, 260)], '#5fae4a', 3.5) + sun(130, 170, 28) + clockface(62, 126, 30, 6, 0)
body += rect(580, 400, 200, 190, '#1f2a5c', 4, 10) + circ(700, 450, 22, '#fff6e0', 3) + circ(712, 444, 18, '#1f2a5c', 0) + ''.join(circ(600 + 28 * k + (k % 2) * 12, 440 + (k % 3) * 22, 3, W, 0) for k in range(6)) + clockface(640, 520, 32, 6, 0)
body += ln(220, 160, dx - 10, dy, INK, 2.5) + ln(580, 500, mx + 10, my, INK, 2.5) + txt(120, 290, 'Dibrugarh: sunlit', 20) + txt(680, 573, '', 1) + txt(680, 392, 'Madurai: dark', 20)
put(U, 'story.3', body + title('The same clock, 6.00, two different skies'))

# ============ biodiversity: megadiverse countries and tiger populations ============
U = 'sci.ecology.biodiversity.L4'
MEGA = ('Australia', 'Brazil', 'China', 'Colombia', 'Democratic Republic of the Congo', 'Ecuador', 'India', 'Indonesia', 'Madagascar', 'Malaysia', 'Mexico', 'Papua New Guinea', 'Peru', 'Philippines', 'South Africa', 'United States of America', 'Venezuela')
f = Flat(20, 90, 760, 400, -170, 180, -58, 78)
body = worldc(f, {n: '#5fae4a' for n in MEGA}, '#ece3c8')
body += f.end()
for n in MEGA:
    x, y = ctr(f, n)
    if n == 'United States of America': x, y = f.P(-100, 39)
    if n == 'Australia': x, y = f.P(134, -25)
    if n == 'Indonesia': x, y = f.P(114, -2)
    body += paw(x, y, .55, '#fff') if False else circ(x, y, 7, '#fff', 2.5) + circ(x, y, 2.5, '#2e7d32', 0)
body += rect(20, 505, 760, 70, W, 3, 10) + rect(40, 523, 36, 24, '#5fae4a', 3, 3) + txt(88, 543, 'megadiverse: a very large share of the world\'s species', 20, a='start') + txt(400, 568, 'India is one of them', 19)
put(U, 'term.9', body + title('Megadiverse countries'))

def forest(cx, cy, n, seed, ptsn=40):
    rnd = random.Random(seed); ps = []
    for k in range(ptsn):
        a = 2 * math.pi * k / ptsn; r = 1 + .13 * math.sin(3 * a + seed) + .09 * math.sin(5 * a + 1)
        ps.append((cx + 250 * r * math.cos(a), cy + 170 * r * math.sin(a)))
    b = f'<polygon points="{pts(ps)}" fill="#6dbb5a" stroke="#2e7d32" stroke-width="5" stroke-linejoin="round"/>'
    pw = [(cx + dx, cy + dy) for dx, dy in rnd_pts(n, seed)]
    for k in range(34):
        x = cx + rnd.uniform(-220, 220); y = cy + rnd.uniform(-150, 150)
        if ((x - cx) / 215) ** 2 + ((y - cy) / 145) ** 2 < 1 and all((x - a) ** 2 + (y - b) ** 2 > 2600 for a, b in pw): b += tri(x, y + 10, 24, 30, '#2e8b3a', 2.5) if False else poly([(x - 12, y + 12), (x, y - 16), (x + 12, y + 12)], '#2e8b3a', 2.5)
    pw = [(cx + dx, cy + dy) for dx, dy in rnd_pts(n, seed)]
    for i, (x, y) in enumerate(pw): b += paw(x, y, 1.15, '#d86a10')
    return b
def rnd_pts(n, seed):
    r = random.Random(seed * 7); out_ = []
    while len(out_) < n:
        x, y = r.uniform(-190, 190), r.uniform(-120, 120)
        if all((x - a) ** 2 + (y - b) ** 2 > 3000 for a, b in out_) and (x / 200) ** 2 + (y / 130) ** 2 < 1: out_.append((x, y))
    return out_
U = 'sci.ecology.biodiversity.L4'
body = rect(30, 70, 740, 500, '#efe6c4', 4, 12) + pth('M30,500 Q200,440 330,520 T770,470', 'none', 14, 'style="opacity:.0"')
body += forest(400, 300, 7, 3) + rect(250, 508, 300, 46, W, 3, 10) + plain(400, 542, 'ONE POPULATION', 32, '#3a2a14', w=900)
body += txt(400, 100, 'one forest, one kind of tiger (each paw print is one tiger)', 21)
put(U, 'term.42', body + title('A population'))

U = 'sci.evolution.population-change.L5'
body = rect(30, 70, 740, 500, '#efe6c4', 4, 12)
body += forest(400, 300, 8, 5) + txt(400, 100, 'one forest: all its tigers are one population', 21) + txt(400, 545, 'each paw print is one tiger', 21)
put(U, 'term.0', body + title('One forest, one population'))

# ============ population change: a hybrid zone of crows ============
U = 'sci.evolution.population-change.L5'
f = Fmap(40, 70, 480, -12, 46, 34, 66)
body = region(f)
rnd = random.Random(2)
def onland(lo, la):
    for r in L.LAND_RINGS:
        xs = [p[0] for p in r]; ys = [p[1] for p in r]
        if min(xs) <= lo <= max(xs) and min(ys) <= la <= max(ys) and len(r) > 40:
            c = False; j = len(r) - 1
            for i in range(len(r)):
                if (r[i][1] > la) != (r[j][1] > la) and lo < (r[j][0] - r[i][0]) * (la - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]: c = not c
                j = i
            if c: return True
    return False
def landpt(lo0, lo1, la0, la1):
    while True:
        lo, la = rnd.uniform(lo0, lo1), rnd.uniform(la0, la1)
        if onland(lo, la): return f.P(lo, la)
def dots(lo0, lo1, la0, la1, n, col, sw=1):
    o = ''
    for _ in range(n):
        x, y = landpt(lo0, lo1, la0, la1); o += circ(x, y, 6.5, col, 2.5)
    return o
land_ok = lambda lo, la: True
for lo0, lo1, la0, la1, n, col in ((-3, 7, 44, 54, 13, '#1f2440'), (1, 8, 47, 52, 6, '#1f2440')):
    body += dots(lo0, lo1, la0, la1, n, col)
for lo0, lo1, la0, la1, n in ((16, 28, 48, 58, 12), (22, 36, 47, 52, 8)):
    for _ in range(n):
        x, y = landpt(lo0, lo1, la0, la1); body += circ(x, y, 6.5, '#b9bdc9', 2.5) + elp(x, y + 2, 6, 3, '#1f2440', 0)
for la in (46, 48.5, 51, 53.5):
    x, y = f.P(11.5 + (la - 46) * -.2, la); body += circ(x - 6, y, 6.5, '#1f2440', 2.5) + circ(x + 8, y, 6.5, '#b9bdc9', 2.5) + elp(x + 8, y + 2, 6, 3, '#1f2440', 0)
x0, y0 = f.P(9, 56); x1, y1 = f.P(14, 44)
body += f.end(f'<path d="M{x0},{y0} Q{f.P(10.5,50)[0]},{f.P(10.5,50)[1]} {x1},{y1}" stroke="#d7263d" stroke-width="22" stroke-opacity=".28" fill="none" stroke-linecap="round"/>')
body += rect(560, 100, 225, 76, W, 3, 8) + circ(580, 128, 8, '#1f2440', 2.5) + txt(596, 134, 'black crows', 19, a='start') + circ(580, 158, 8, '#b9bdc9', 2.5) + txt(596, 164, 'grey and black crows', 19, a='start')
body += txt(570, 300, 'thin band where', 21, a='start') + txt(570, 326, 'they meet: hybrid', 21, a='start') + txt(570, 352, 'young', 21, a='start') + ln(560, 310, f.P(12, 50)[0] + 14, f.P(12, 50)[1], INK, 2.5)
body += txt(400, 590, 'positions are approximate', 19)
put(U, 'expl.11', body + title('Crows meet in a narrow band'))

# ============ human origins ============
U = 'sci.evolution.human-origins.L4'
body = rect(30, 70, 740, 500, '#bfe3f5', 4, 10)
land = 'M30,330 L110,300 Q190,330 250,290 Q320,250 400,300 Q470,340 540,310 Q620,280 690,330 L770,320 L770,570 L30,570Z'
old = 'M30,230 L90,215 Q160,250 220,200 Q300,170 400,215 Q500,270 560,235 Q640,200 700,245 L770,235 L770,570 L30,570Z'
body += f'<path d="{old}" fill="#e3d6a8" stroke="none"/>' + pth(old.split(' L770,570')[0], 'none', 5, 'stroke-dasharray="14 10"').replace(f'stroke="{INK}"', 'stroke="#d7263d"')
body += f'<path d="{land}" fill="#9ad07a" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
ice = 'M30,70 L770,70 L770,150 Q700,180 640,150 Q560,190 480,160 Q400,200 330,160 Q240,200 160,160 Q90,180 30,150Z'
body += f'<path d="{ice}" fill="#ffffff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + plain(400, 124, 'ICE', 36, '#5a6d99', w=900)
body += txt(110, 280, 'OLD SEA LINE', 21, '#b01a2e', a='middle') if False else ''
body += rect(500, 480, 250, 70, W, 3, 8) + ln(520, 505, 570, 505, '#d7263d', 5, '14 10') + txt(585, 512, 'OLD SEA LINE', 21, a='start') + ln(520, 535, 570, 535, INK, 5) + txt(585, 542, 'coast today', 21, a='start')
body += txt(400, 250, 'old sea level: about 120 metres lower', 20) + txt(400, 440, 'land that is sea today', 21, '#6b5a22') if False else txt(400, 238, '', 1)
body += txt(400, 300, 'dry land then (sea today)', 22) + txt(400, 400, 'land today', 24) + txt(120, 190, 'sea', 24) + txt(160, 540, 'a made-up coast, not a real place', 18, a='start')
put(U, 'term.30', body + title('When the sea stood lower'))

U = 'sci.evolution.human-origins.L4'
def axe(x, y, s=1, side=False):
    if not side: return f'<g transform="translate({x} {y}) scale({s})"><path d="M0,-110 Q42,-40 44,30 Q40,90 0,100 Q-40,90 -44,30 Q-42,-40 0,-110Z" fill="#b9b0a0" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + pth('M0,-90 Q30,-30 32,30 M0,-90 Q-30,-30 -32,30', 'none', 2.5, 'style="opacity:.5"') + '</g>'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0,-110 Q14,-40 15,30 Q12,90 0,100 Q-12,90 -15,30 Q-14,-40 0,-110Z" fill="#b9b0a0" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>'
body = axe(110, 220, 1.2) + txt(110, 400, 'front', 22) + axe(230, 220, 1.2, True) + txt(230, 400, 'side', 22) + txt(170, 440, 'a handaxe: a planned teardrop', 20) + txt(170, 466, 'with an edge all round', 20)
f = Fmap(380, 100, 400, 75, 83, 8, 16)
body += region(f)
at = f.P(79.9, 13.22); ch = f.P(80.27, 13.08)
body += f.end(pin(*at, '#7a4a1a', 10) + pin(*ch, RED, 9))
body += txt(at[0] - 18, at[1] - 14, 'Attirampakkam', 20, a='end') + txt(ch[0] + 14, ch[1] + 26, 'Chennai', 20, a='start')
body += txt(400, 585, 'handaxes about 1.5 million years old were found at Attirampakkam', 19)
put(U, 'expl.7', body + title('A handaxe and where it was found'))

# ============ gene editing: one rice grain, three border posts ============
U = 'sci.frontiers.gene-editing.L5'
f = Flat(20, 80, 760, 380, -30, 180, -10, 62)
body = worldc(f, {'India': '#f6c744'}, '#ece3c8') + f.end()
route = [f.P(78, 21), f.P(60, 30), f.P(45, 40), f.P(20, 47)]
route = [f.P(78, 22), f.P(97, 22), f.P(108, 30), f.P(122, 34), f.P(138, 36)]
body += thickline(route, INK, 5, '4 12')
for (px_, py_), mk in zip((f.P(90, 24), f.P(104, 28), f.P(124, 33)), ('tick', 'cross', 'q')):
    body += rect(px_ - 5, py_ - 62, 10, 62, '#a0693a', 3, 2) + rect(px_ - 32, py_ - 98, 64, 44, W, 3.5, 8)
    body += tick(px_, py_ - 76, .8) if mk == 'tick' else cross(px_, py_ - 76, .7) if mk == 'cross' else plain(px_, py_ - 62, '?', 40, '#e08a1e', w=900)
gx, gy = route[0]
body += f'<g transform="translate({gx} {gy})">' + elp(0, 0, 14, 8, '#fff8d8', 3.5, -20) + '</g>'
body += rect(40, 480, 720, 90, W, 3.5, 10) + txt(400, 520, 'One rice grain, three borders, three rules', 23) + txt(400, 552, 'the grain stays the same; the answer changes at each border', 20)
put(U, 'expl.6', body + title('A seed meets different rules'))

# ============ reading genomes: three roots blending ============
U = 'sci.genetics.reading-genomes.L5'
f = Fmap(310, 70, 440, 50, 100, 4, 46)
body = india(f, {'_all': '#c9a5dc'})
body += f.end()
def arr(p, col): return arrowl([f.P(*q) for q in p], col, 11)
body += thickline([f.P(*q) for q in ((52, 32), (62, 30), (72, 26))], '#ffffff', 0)
body += arr(((51, 31), (62, 30), (74, 26)), '#2a6eaf') + arr(((60, 45), (66, 38), (74, 31)), '#2e9d5c') + arr(((77.5, 11), (78, 16), (79, 22)), '#e8793b')
body += rect(10, 90, 270, 80, W, 3, 8) + circ(30, 112, 9, '#2a6eaf', 2.5) + txt(46, 118, 'farmers related to', 19, a='start') + txt(46, 142, 'early farmers of Iran', 19, a='start')
body += rect(10, 210, 270, 80, W, 3, 8) + circ(30, 232, 9, '#2e9d5c', 2.5) + txt(46, 238, 'herders from the', 19, a='start') + txt(46, 262, 'northern grasslands', 19, a='start')
body += rect(10, 330, 270, 80, W, 3, 8) + circ(30, 352, 9, '#e8793b', 2.5) + txt(46, 358, 'people who lived in', 19, a='start') + txt(46, 382, 'South Asia long before', 19, a='start')
body += rect(560, 300, 220, 64, W, 3, 8) + circ(580, 324, 9, '#9a6fb0', 2.5) + txt(596, 330, 'a blend of roots,', 19, a='start') + txt(596, 354, 'in every community', 19, a='start') if False else ''
body += txt(700, 575, '', 1) + rect(10, 450, 270, 80, W, 3, 8) + circ(30, 472, 9, '#c9a5dc', 2.5) + txt(46, 478, 'blended: a mixture', 19, a='start') + txt(46, 502, 'of these older roots', 19, a='start')
put(U, 'expl.15', body + title('Many roots flowed together'))

# ============ kitchen: do spices keep food safe? ============
U = 'sci.changes.kitchen-science.L5'
f = Flat(20, 66, 760, 300, -170, 180, -50, 75)
HOT = ('India', 'Thailand', 'Ethiopia', 'Mexico', 'Kenya', 'Indonesia'); COLD = ('Norway', 'Sweden', 'Finland')
body = worldc(f, None, '#ece3c8')
def bowl(x, y, s, col):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22,-8 Q-22,18 0,18 Q22,18 22,-8Z" fill="#c0584a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M-18,-8 Q0,-30 18,-8Z" fill="{col}" stroke="{INK}" stroke-width="3"/></g>'
for lo, la in ((78, 21), (101, 16), (115, -3), (40, 8), (-102, 23)): body += bowl(*f.P(lo, la), 1.15, '#e8793b')
for lo, la in ((9, 62), (25, 64)): body += bowl(*f.P(lo, la), .6, '#e8793b')
body += f.end()
body += txt(400, 392, 'big bowl: lots of spice in the recipes.   small bowl: very little.', 19)
def nb(x, yr, head, line1, line2):
    return notebook(x, 410, 360, 170) + plain(x + 190, 445, head, 22, w=800) + txt(x + 190, 490, line1, 20) + txt(x + 190, 520, line2, 20)
body += nb(30, 0, '1998: Billing and Sherman', 'hotter countries, more spice;', '4,578 meat recipes from 36 countries') if False else ''
body += notebook(30, 405, 360, 175) + plain(215, 445, '1998 notebook', 22, w=800) + txt(215, 485, 'hotter countries use more spice', 20) + txt(215, 515, '(4,578 recipes, 36 countries)', 18) + tick(215, 552, .9)
body += notebook(410, 405, 360, 175) + plain(595, 445, '2021 notebook', 22, w=800) + txt(595, 485, 'spice use does not follow heat', 20) + txt(595, 515, '(33,750 recipes, 70 cuisines)', 18) + cross(595, 552, .9)
put(U, 'expl.15', body + title('Two notebooks, two answers'))
#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

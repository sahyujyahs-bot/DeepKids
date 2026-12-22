"""Code-drawn everyday things, tools and set-ups (batch h610) for Science units: 'Spot it around you' and set-up pictures.
Flat diagrams of simple objects; nothing here is a real place or a measurement unless the label says so.
python3 app/build/drawings_py/map_h610.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK, text as T

out = {}
W, CREAM, PAPER, GREY, LGREY, STEEL, WATER = '#ffffff', '#fff6e0', '#fffdf5', '#9aa0b4', '#d9dce6', '#c9ced9', '#7fb7e6'
GREEN, DKGREEN, BROWN, TAN, RED, ORG, YEL, BLUE, SKY, WALL = '#5fae4a', '#3f8a3a', '#a0693a', '#e3d3a0', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#cfeaf7', '#efe3c6'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s): return T(400, 40, s, 't')
def lab(x, y, s, a='middle'): return T(x, y, s, 's', a)
def txt(x, y, s, size=21, col=INK, a='middle', w=600): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 14 + w
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def drop(x, y, s=1, col=WATER): return pth(f'M{x},{y-14*s} C{x+14*s},{y+2*s} {x+10*s},{y+14*s} {x},{y+14*s} C{x-10*s},{y+14*s} {x-14*s},{y+2*s} {x},{y-14*s}Z', col, 3)
def ground(y, col='#cdb98a'): return f'<rect x="0" y="{y}" width="800" height="{600-y}" fill="{col}"/>' + ln(0, y, 800, y, INK, 4)
def tumbler(x, y, w=90, h=130, fill=None, level=None, col=WATER):
    """steel-glass style tumbler: top width w, bottom narrower; x,y = top centre"""
    b = w * .78; body = ''
    if level is not None:
        ly = y + h * (1 - level); wl = b + (w - b) * (1 - (1 - level) * 0 ) * 0
        body += f'<path d="M{x-w/2+(w-b)/2*(ly-y)/h*2*0:.1f},{ly} L{x+w/2-(w-b)/2*(ly-y)/h*2*0:.1f},{ly} L{x+b/2},{y+h} L{x-b/2},{y+h}Z" fill="{col}" stroke="none"/>'
    body += pth(f'M{x-w/2},{y} L{x-b/2},{y+h} L{x+b/2},{y+h} L{x+w/2},{y}', 'none' if (level is not None or fill is None) else fill, 5)
    return body
def bulb(x, y, on=True, s=1):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if on: g += ''.join(ln(math.cos(a) * 40, math.sin(a) * 40 - 12, math.cos(a) * 54, math.sin(a) * 54 - 12, '#f2a516', 5) for a in [k * math.pi / 5 + math.pi for k in range(6)])
    g += circ(0, -12, 30, '#ffe680' if on else '#e9eef5', 4) + pth('M-9,16 L-9,2 L-4,-6 L0,2 L4,-6 L9,2 L9,16', 'none', 3)
    g += rect(-13, 18, 26, 18, STEEL, 3.5, 3) + ln(-13, 26, 13, 26, INK, 2.5) + '</g>'
    return g
def cell(x, y, vert=True):
    return rect(x - 28, y - 14, 46, 28, '#d9c27a', 4, 3) + rect(x + 18, y - 7, 9, 14, STEEL, 3, 2) + txt(x - 6, y + 7, '+', 22, w=800)
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int((h - 36) // 40)): b += ln(x + 24, y + 56 + k * 40, x + w - 12, y + 56 + k * 40, '#c9d8ee', 1.5)
    return b + ''.join(circ(x + 10, y + 26 + k * 50, 6, LGREY, 2.5) for k in range(int((h - 20) // 50)))
def table(x, y, colw, rowh, nrows, heads=None, head_fill='#dfe9f7'):
    w = sum(colw); b = rect(x, y, w, rowh * nrows, W, 4) + rect(x, y, w, rowh, head_fill, 4)
    cx = x; cols = []
    for i, cw in enumerate(colw):
        if i: b += ln(cx, y, cx, y + rowh * nrows, INK, 3)
        cols.append(cx + cw / 2); cx += cw
    for r in range(1, nrows): b += ln(x, y + r * rowh, x + w, y + r * rowh, INK, 3)
    return b, (lambda r, c: (cols[c], y + r * rowh + rowh / 2))
def tuft(x, y, s=1, col=GREEN):
    return ''.join(pth(f'M{x+dx*s},{y} Q{x+dx*s*1.4},{y-18*s} {x+dx*s*1.8},{y-26*s*h}', 'none', 4, f'style="stroke:{DKGREEN}"').replace(f'stroke="{INK}"', f'stroke="{DKGREEN}"') for dx, h in ((-6, .8), (0, 1.1), (6, .9)))
def sun(x, y, r=34):
    rays = ''.join(ln(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 22), y + math.sin(a) * (r + 22), '#f2a516', 6) for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a')
def cloud(x, y, s=1, col=W):
    return f'<g transform="translate({x} {y}) scale({s})">' + pth('M-70,20 C-95,20 -95,-14 -64,-14 C-62,-48 -14,-52 -4,-26 C14,-48 62,-38 56,-8 C86,-8 88,20 62,20Z', col, 4) + '</g>'
def bin_(x, y, col, w=100, h=130, label=None):
    b = rect(x - w / 2, y - h, w, h, col, 4, 6) + rect(x - w / 2 - 6, y - h - 14, w + 12, 18, col, 4, 5) + ln(x - 8, y - h - 20, x + 8, y - h - 20, INK, 4)
    b += ''.join(ln(x - w / 2 + 14 + 18 * k, y - h + 22, x - w / 2 + 14 + 18 * k, y - 14, INK, 2, None) for k in range(0))
    b += circ(x - w / 2 + 12, y + 8, 8, '#4a4f66', 3) + circ(x + w / 2 - 12, y + 8, 8, '#4a4f66', 3)
    return b

# ============ waste: two bins on a platform ============
U = 'sci.waste.sorting-waste.L3'
b = rect(0, 70, 800, 250, '#e8dcc0', 0) + ''.join(ln(x, 70, x, 320, '#cdbf9c', 2) for x in range(0, 800, 100))
b += rect(0, 320, 800, 150, '#bdb8aa', 0) + ln(0, 320, 800, 320, INK, 4) + rect(0, 440, 800, 14, YEL, 0) + ln(0, 440, 800, 440, INK, 3) + ln(0, 454, 800, 454, INK, 3)
b += rect(0, 454, 800, 146, '#8e8b84', 0) + ln(0, 520, 800, 520, '#4a4f66', 10) + ln(0, 565, 800, 565, '#4a4f66', 10) + ''.join(rect(x, 505, 22, 74, '#a0693a', 3) for x in range(10, 800, 70))
for x, col in ((290, '#4aa04a'), (510, '#3f86d6')):
    b += bin_(x, 410, col, 120, 170) + rect(x - 40, 285, 80, 16, '#2d3550', 3, 4)
put(U, 'spot.0', b + title('Two bins on a railway platform'))

# ============ waste: shell and tyre holding rainwater ============
U = 'sci.waste.sorting-waste.L3'
b = rect(0, 70, 800, 270, '#dcd2b8', 0) + ''.join(ln(0, y, 800, y, '#c3b794', 2) for y in (130, 190, 250, 310)) + ln(0, 340, 800, 340, INK, 5)
b += rect(0, 340, 800, 260, '#b79a6a', 0)
# tyre
b += elp(560, 470, 150, 62, '#3b3f4d', 5) + elp(560, 462, 98, 36, '#5a8fb8', 4) + elp(560, 457, 70, 22, '#9fd0ec', 0) + pth('M475,462 Q560,500 645,462', 'none', 3, 'opacity=".0"')
b += ''.join(pth(f'M{560+dx},{470+dy} l{dx*.12:.1f},{dy*.3:.1f}', 'none', 3, 'style="stroke:#6a6f80"') for dx, dy in ((-120, 28), (-70, 46), (0, 52), (70, 46), (120, 28)))
b += ''.join(circ(480 + 30 * k, 450 + (k % 2) * 8, 3, W, 0) for k in range(0))
# coconut half-shell
b += f'<path d="M140,430 C140,520 300,520 300,430Z" fill="#7a4a24" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(220, 430, 80, 22, '#5a8fb8', 5) + elp(220, 428, 56, 11, '#9fd0ec', 0)
b += ''.join(ln(160 + 12 * k, 470 + (k % 3) * 8, 164 + 12 * k, 484 + (k % 3) * 8, '#4a2c12', 2.5) for k in range(10))
b += ''.join(drop(x, y, .6) for x, y in ((380, 380), (420, 410), (330, 400))) + ln(330, 120, 345, 150, WATER, 0)
b += lab(220, 560, 'Coconut shell') + lab(560, 570, 'Old tyre') + lab(220, 396, 'rainwater', 'middle').replace('class="s"', 'class="s"')
put(U, 'spot.6', b + title('Rain collects in forgotten things'))

# ============ rivers: two drains joining ============
U = 'sci.water.rivers.L5'
b = rect(0, 70, 800, 530, '#d7cdb2', 0)
# plan view: blocks of buildings + street
for x, y, w, h in ((20, 90, 190, 120), (230, 90, 110, 120), (20, 400, 150, 150), (190, 400, 190, 150), (560, 90, 220, 120), (600, 420, 180, 130)): b += rect(x, y, w, h, '#e8a07a', 4, 4)
b += rect(0, 245, 800, 90, '#8e8b84', 0) + ln(0, 290, 800, 290, W, 4, '24 16')
def drain(pts_, col, w=36): return f'<polyline points="{pts(pts_)}" fill="none" stroke="{INK}" stroke-width="{w+10}" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{pts(pts_)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
b += drain([(90, 100), (90, 180), (260, 235), (400, 250), (420, 360)], '#8a6a3a', 30) + drain([(740, 120), (700, 215), (500, 350), (420, 360)], '#6e9bb0', 30) + drain([(420, 350), (400, 440), (400, 560)], '#79836a', 50)
b += arr(90, 130, 90, 175, INK, 4).replace(INK, INK) + arr(700, 160, 690, 215, INK, 4) + arr(400, 470, 400, 540, INK, 5)
b += lab(215, 170, 'brown drain') + lab(640, 262, 'blue-grey drain') + lab(560, 480, 'one wider drain, mixed colour', 'middle')
put(U, 'spot.3', b + title('Two drains meet and become one'))

# ============ water cycle: net, drops, tray ============
U = 'sci.water.water-cycle.L3'
b = ground(470, '#d8c9a0') + rect(0, 70, 800, 400, '#e9f4fa', 0) + ln(0, 470, 800, 470, INK, 4)
b += rect(110, 110, 12, 360, '#a0693a', 3) + rect(678, 110, 12, 360, '#a0693a', 3) + rect(110, 100, 580, 14, '#a0693a', 3)
for k in range(9): b += ln(190 + 52 * k, 114, 190 + 52 * k + (k - 4) * 2, 330, '#8d93a8', 3)
for yy in (170, 230, 290): b += ln(150, yy, 650, yy, '#b8bdd0', 2.5)
b += pth('M150,114 L650,114 L650,340 L150,340Z', 'none', 3, 'opacity=".5"')
for k in range(5): b += drop(240 + 80 * k, 260 + (k % 2) * 30, 1.1)
for k in range(5): b += drop(280 + 80 * k, 392 + (k % 2) * 20, .9)
b += poly([(150, 480), (650, 480), (630, 540), (170, 540)], '#c9ced9', 5) + elp(400, 487, 240, 12, WATER, 3)
b += lab(400, 580, 'tray catches the drips') + lab(700, 235, 'net', 'start') + lab(400, 100, '')
put(U, 'setup.c2.2', b + title('Drops run down the net into the tray'))

# ============ forecasting: cloud tower over a city ============
U = 'sci.weather.forecasting.L3'
b = rect(0, 70, 800, 530, '#bfe3f5', 0)
tower = 'M250,420 C230,380 250,340 270,330 C250,300 270,260 300,250 C290,200 340,170 380,185 C390,130 460,120 480,170 C530,160 560,200 540,240 C580,250 590,300 560,330 C590,350 580,390 560,420Z'
b += pth(tower, W, 5) + pth('M430,300 C470,310 500,300 520,280 M300,345 C340,355 380,350 400,330', 'none', 3, 'style="stroke:#c9d2e0"').replace(f'stroke="{INK}"', 'stroke="#c9d2e0"')
b += poly([(250, 420), (560, 420), (590, 440), (220, 440)], '#9aa6bd', 4) + cloud(100, 190, .7, '#eef3f8') + cloud(700, 160, .6, '#eef3f8')
b += sun(90, 120, 30)
bl = [(20, 470, 70, 150, '#8d93a8'), (95, 440, 60, 180, '#a9a3bf'), (170, 490, 90, 130, '#8d93a8'), (270, 460, 55, 160, '#9aa0b4'), (340, 500, 100, 120, '#8d93a8'), (460, 450, 60, 170, '#a9a3bf'), (535, 480, 80, 140, '#8d93a8'), (630, 440, 70, 180, '#9aa0b4'), (715, 475, 70, 145, '#8d93a8')]
for x, y, w, h, c in bl:
    b += rect(x, y, w, h, c, 4)
    for wx in range(x + 10, x + w - 14, 22):
        for wy in range(y + 14, y + 100, 28): b += rect(wx, wy, 11, 14, '#e6eef8', 2)
b += rect(0, 590, 800, 10, '#6e6a60', 0)
put(U, 'spot.4', b + title('A tall white cloud tower above the city') + lab(400, 585, ''))

# ============ monsoon: grain sacks on shelves ============
U = 'sci.weather.monsoon-and-oceans.L4'
b = rect(0, 70, 800, 530, '#e8dcc0', 0)
for yy in (240, 400, 560): b += rect(40, yy, 720, 16, '#8a5a2a', 4)
b += rect(40, 90, 14, 480, '#8a5a2a', 3) + rect(746, 90, 14, 480, '#8a5a2a', 3)
sacks = [('Rice', '#f1e6c6'), ('Ragi', '#b98a64'), ('Bajra', '#cfc3a0'), ('Jowar', '#e8d8a0')]
def sack(x, y, col, name):
    s = pth(f'M{x-45},{y} C{x-52},{y-60} {x-40},{y-100} {x-30},{y-110} L{x+30},{y-110} C{x+40},{y-100} {x+52},{y-60} {x+45},{y}Z', col, 4)
    s += pth(f'M{x-32},{y-108} L{x+32},{y-108}', 'none', 5) + ln(x - 24, y - 118, x + 24, y - 118, INK, 5)
    s += rect(x - 30, y - 80, 60, 32, W, 3, 3) + txt(x, y - 57, name, 19, w=700)
    return s
for row, yy in enumerate((240, 400, 560)):
    for k, (n, c) in enumerate(sacks):
        b += sack(160 + 160 * k, yy, c, n)
put(U, 'spot.4', b + title('Grain sacks and their labels'))

# ============ cells: a blood test report ============
U = 'sci.what-is-life.cells.L5'
b = rect(0, 70, 800, 530, '#c9b48a', 0) + rect(190, 80, 420, 505, PAPER, 5, 6) + rect(190, 80, 420, 60, '#dfe9f7', 5, 6)
b += txt(400, 120, 'Blood test report', 26, w=800)
rows = [('Haemoglobin', None), ('RBC count', '4.8'), ('WBC count', None), ('Platelets', None), ('Sugar', None)]
for i, (n, v) in enumerate(rows):
    y = 195 + i * 62
    if v: b += rect(205, y - 30, 390, 50, '#fff1b8', 3, 6) + txt(225, y + 3, n, 24, a='start', w=800) + txt(560, y + 3, v, 26, a='end', w=800)
    else: b += rect(225, y - 8, 150, 14, LGREY, 0, 5) + rect(480, y - 8, 80, 14, LGREY, 0, 5)
    if not v and i: b += ''
b += ln(205, 175 + 5 * 62 - 8, 595, 175 + 5 * 62 - 8, '#c9d8ee', 2) + txt(400, 572, 'an example report', 18, '#5a6078')
put(U, 'spot.1', b + title('A line on a blood test report'))

# ============ edge of life: newspaper with a virus diagram ============
U = 'sci.what-is-life.edge-of-life.L5'
b = rect(0, 70, 800, 530, '#8a6a4a', 0) + rect(0, 70, 800, 40, '#7a5a3a', 0)
b += poly([(110, 560), (150, 120), (700, 100), (690, 570)], '#f3efe2', 5)
b += txt(420, 170, 'THE DAILY NEWS', 34, w=800) + ln(170, 190, 670, 186, INK, 4)
b += rect(195, 215, 230, 22, '#3a3f55', 0, 3) + rect(195, 245, 160, 22, '#3a3f55', 0, 3)
# diagram
cx, cy = 530, 300
for k in range(14):
    a = k * 2 * math.pi / 14; b += ln(cx + math.cos(a) * 40, cy + math.sin(a) * 40, cx + math.cos(a) * 62, cy + math.sin(a) * 62, INK, 4) + circ(cx + math.cos(a) * 66, cy + math.sin(a) * 66, 7, '#e8593b', 3)
b += circ(cx, cy, 42, '#cfd8f0', 4) + circ(cx, cy, 14, '#8a4fb3', 3)
b += rect(450, 385, 210, 10, LGREY, 0, 4) + rect(450, 405, 160, 10, LGREY, 0, 4)
for k in range(6): b += rect(195, 300 + k * 30, 215, 11, '#b9b6a8', 0, 4)
for k in range(5): b += rect(195, 500 - 0 + k * 0, 0, 0, W, 0)
b += rect(195, 485, 215, 11, '#b9b6a8', 0, 4) + rect(450, 440, 210, 11, '#b9b6a8', 0, 4) + rect(450, 465, 210, 11, '#b9b6a8', 0, 4) + rect(450, 490, 130, 11, '#b9b6a8', 0, 4)
put(U, 'spot.5', b + title('A virus diagram beside a headline'))

# ============ air: cold tumbler with drops, and a clock ============
U = 'sci.air.air-around-us.L5'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + ground(460, '#c9a778')

b += poly([(205, 230), (395, 230), (372, 460), (228, 460)], STEEL, 5) + elp(300, 230, 95, 14, '#e6eaf2', 5) + ln(228, 262, 238, 420, W, 6)
b += elp(300, 230, 80, 9, WATER, 0)
for x, y in ((215, 290), (250, 330), (330, 300), (360, 370), (270, 405), (345, 425), (232, 365), (305, 350)): b += drop(x, y, .55)
b += elp(300, 462, 100, 10, '#a98f66', 0)
b += pth('M560,260 L560,420', 'none', 0)
b += clock(600, 300, 90, 10, 10).replace('<line', '<line') if False else ''
import math as _m
def clk(x, y, r, h, mi):
    a, c = _m.radians((h % 12 + mi / 60) * 30), _m.radians(mi * 6)
    t = ''.join(ln(x + _m.sin(k * _m.pi / 6) * r * .82, y - _m.cos(k * _m.pi / 6) * r * .82, x + _m.sin(k * _m.pi / 6) * r * .93, y - _m.cos(k * _m.pi / 6) * r * .93, INK, 3) for k in range(12))
    return circ(x, y, r, W, 5) + t + ln(x, y, x + _m.sin(a) * r * .5, y - _m.cos(a) * r * .5, INK, 6) + ln(x, y, x + _m.sin(c) * r * .78, y - _m.cos(c) * r * .78, INK, 4) + circ(x, y, 5, INK, 0)
b += clk(600, 300, 85, 3, 0) + rect(570, 400, 60, 14, '#c0584a', 3, 4) if False else clk(610, 300, 85, 3, 0)
b += lab(300, 500, 'steel tumbler of cold water') + lab(610, 420, 'clock: watch the minutes') + lab(150, 330, 'drops', 'middle')
put(U, 'setup.p1.1', b + title('Do drops form on the outside?'))

# ============ ants on a kitchen wall ============
U = 'sci.animals.invertebrates.L3'
def ant(x, y, rot=0, s=1):
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    for dx in (-8, 0, 8): g += ln(dx, 0, dx - 6, -13, INK, 2.5) + ln(dx, 0, dx - 6, 13, INK, 2.5)
    g += ln(14, 0, 22, -8, INK, 2.5) + ln(14, 0, 22, 8, INK, 2.5)
    g += elp(-14, 0, 11, 7, '#3a2a22', 3) + elp(0, 0, 7, 5.5, '#3a2a22', 3) + circ(13, 0, 6, '#3a2a22', 3) + '</g>'
    return g
b = rect(0, 70, 800, 400, WALL, 0)
for x in range(0, 800, 100):
    for y in range(70, 470, 100): b += rect(x, y, 100, 100, '#f4ecd4', 2.5)
b += rect(0, 470, 800, 130, '#8a7a62', 0) + ln(0, 470, 800, 470, INK, 5)
pathp = [(90, 100), (150, 160), (160, 230), (230, 290), (290, 330), (350, 380), (410, 420), (470, 455)]
import random as _r
rr = _r.Random(2)
for i in range(11):
    t = i / 10; k = t * (len(pathp) - 1); j = min(int(k), len(pathp) - 2); f = k - j
    x = pathp[j][0] + (pathp[j + 1][0] - pathp[j][0]) * f; y = pathp[j][1] + (pathp[j + 1][1] - pathp[j][1]) * f
    ang = math.degrees(math.atan2(pathp[j + 1][1] - pathp[j][1], pathp[j + 1][0] - pathp[j][0]))
    b += ant(x + rr.uniform(-4, 4), y + rr.uniform(-4, 4), ang, 1.0)
b += ''.join(rect(480 + dx, 500 + dy, 9, 9, W, 2.5, 1, f'transform="rotate({dx*3} {480+dx} {500+dy})"') for dx, dy in ((0, 0), (14, 6), (28, -2), (8, 16), (22, 14), (40, 8), (-12, 8), (36, 22), (52, 16)))
b += lab(250, 540, 'a line of ants') + lab(560, 560, 'spilled sugar')
put(U, 'spot.0', b + title('Ants find a spilled grain of sugar'))

# ============ woodlice under a flowerpot ============
U = 'sci.animals.invertebrates.L3'
b = rect(0, 70, 800, 530, '#dfd2b0', 0) + rect(0, 300, 800, 300, '#7a5a3a', 0) + ln(0, 300, 800, 300, INK, 5)
b += ''.join(elp(60 + 90 * k, 330 + (k * 53 % 40), 6, 4, '#5a3d24', 0) for k in range(9))
b += ''.join(elp(100 + 130 * k, 570 - (k % 2) * 20, 22, 8, '#6a4a2c', 0) for k in range(6))
b += rect(135, 400, 520, 150, '#9a7550', 0) + ''.join(circ(150 + 45 * k, 420 + 38 * (k % 3), 5, '#6e5030', 0) for k in range(12))
def pot(): return poly([(0, 0), (150, 0), (128, 130), (22, 130)], '#d9774a', 5) + rect(-10, -30, 170, 34, '#c9673a', 5, 4) + ln(0, 30, 145, 30, '#b9582d', 3)
b += f'<g transform="translate(420 235) rotate(-38) translate(-150 -130)">' + pot() + '</g>'
def ball(x, y, r=17): return circ(x, y, r, '#8d93a2', 3.5) + ''.join(pth(f'M{x-r*.9*math.cos(a)},{y-r*.9*math.sin(a)*0-r*.5*k} Q{x},{y-r*.5*k+4} {x+r*.9*math.cos(a)},{y-r*.5*k}', 'none', 2.5, 'style="stroke:#5a6070"').replace(f'stroke="{INK}"', 'stroke="#5a6070"') for a in (0,) for k in (-1, 0, 1))
for x, y in ((270, 440), (330, 480), (400, 450), (470, 500), (520, 440), (220, 505), (590, 500)): b += ball(x, y)
b += elp(340, 535, 36, 15, '#8d93a2', 3.5) + ''.join(ln(322 + 12 * k, 521, 322 + 12 * k, 549, '#5a6070', 2.5) for k in range(5))
b += lab(150, 565, 'woodlice rolled into balls', 'start') if False else lab(400, 585, 'woodlice rolled into balls, and one unrolled')
put(U, 'spot.5', b + title('Under a lifted flowerpot'))

# ============ fire engine ============
U = 'sci.changes.fire.L3'
b = rect(0, 70, 800, 400, '#cfeaf7', 0) + ground(470, '#9a9a96') + ln(0, 520, 800, 520, W, 5, '40 30')
b += rect(60, 270, 480, 150, RED, 5, 8) + poly([(540, 420), (540, 300), (600, 300), (680, 350), (720, 360), (720, 420)], RED, 5)
b += poly([(595, 312), (595, 350), (676, 350)], '#bfe3f5', 4) + rect(555, 312, 32, 38, '#bfe3f5', 3.5, 3)
b += rect(100, 255, 420, 16, '#8d93a8', 4, 3)
b += poly([(100, 270), (510, 214), (516, 224), (104, 280)], '#c9ced9', 4) if False else ''
for off in (0, 16): b += ln(120, 262 - off, 500, 190 - off, STEEL, 9) + ln(120, 262 - off, 500, 190 - off, INK, 2)
b += ''.join(ln(120 + 31.7 * k, 262 - 6 * k, 120 + 31.7 * k, 246 - 6 * k, INK, 3) for k in range(13))
b += rect(300, 306, 100, 56, '#fff6e0', 4, 8) + txt(350, 349, '101', 42, w=900) + rect(110, 300, 120, 20, YEL, 0, 3) + rect(110, 340, 150, 30, '#c9ced9', 4, 4) + rect(540, 275, 28, 14, '#4aa3df', 3, 4) + rect(555, 285, 14, 14, '#f2a516', 3, 3)
b += pth('M705,400 L725,400', 'none', 6)
for x in (160, 520, 640): b += circ(x, 430, 40, '#2d3550', 5) + circ(x, 430, 18, STEEL, 4)
put(U, 'spot.3', b + title('A fire engine with its ladder and 101') + lab(400, 575, 'red engine, ladder on top, 101 painted on the side'))

# ============ kitchen science: two shaken jars ============
U = 'sci.changes.kitchen-science.L5'
def jar(x, y, w=170, h=250): return rect(x - w / 2, y, w, h, '#eaf6fb', 5, 18) + rect(x - w / 2 + 10, y - 26, w - 20, 30, '#c0584a', 5, 6)
b = rect(0, 70, 800, 530, '#f6ecd0', 0) + ground(450, '#c9a778')
b += rect(135, 255, 170, 120, WATER, 0, 0) if False else ''
b += f'<g clip-path="url(#j1)"><rect x="115" y="320" width="170" height="130" fill="{WATER}"/><rect x="115" y="250" width="170" height="70" fill="#f6d84a"/></g>'
b += f'<g clip-path="url(#j2)"><rect x="515" y="250" width="170" height="200" fill="#f2e8c2"/></g>'
b = b.replace('<g clip-path="url(#j1)">', '<defs><clipPath id="j1"><rect x="115" y="220" width="170" height="230" rx="18"/></clipPath><clipPath id="j2"><rect x="515" y="220" width="170" height="230" rx="18"/></clipPath></defs><g clip-path="url(#j1)">', 1)
b += rect(115, 220, 170, 230, 'none', 5, 18) + rect(125, 194, 150, 30, '#c0584a', 5, 6) + rect(515, 220, 170, 230, 'none', 5, 18) + rect(525, 194, 150, 30, '#c0584a', 5, 6)
b += ln(115, 320, 285, 320, INK, 3, '10 8')
b += ''.join(circ(540 + (k * 37) % 120, 270 + (k * 53) % 160, 5 + k % 3, '#fff9e3', 0, 'fill-opacity=".8"') for k in range(18))
b += lab(200, 490, 'separates in layers') + lab(600, 490, 'cloudy and mixed') + lab(200, 560, 'after shaking', 'middle') if False else lab(200, 495, 'two layers') + lab(600, 495, 'cloudy, mixed')
b += lab(400, 555, 'both jars after the same shaking')
put(U, 'setup.a2.2', b + title('Two jars after shaking'))

# ============ equilibrium: jar of salt with a hard clump ============
U = 'sci.chemistry.equilibrium.L5'
b = rect(0, 70, 800, 530, '#e9dcc0', 0) + rect(0, 440, 800, 160, '#b79a6a', 0) + ln(0, 440, 800, 440, INK, 5)
b += f'<defs><clipPath id="sj"><rect x="170" y="190" width="240" height="290" rx="22"/></clipPath></defs><g clip-path="url(#sj)"><rect x="170" y="260" width="240" height="220" fill="#f4f6fb"/>'
b += pth('M170,260 Q210,248 250,262 T330,258 T410,262', '#f4f6fb', 0)
b += ''.join(circ(185 + (k * 41) % 210, 275 + (k * 29) % 85, 2, '#c9d0e0', 0) for k in range(40))
b += pth('M190,480 C185,420 200,395 235,390 C260,375 300,385 320,395 C360,395 395,420 392,480Z', '#cfd4e2', 5) + ''.join(ln(215 + 22 * k, 430 + (k % 2) * 14, 225 + 22 * k, 440 + (k % 2) * 14, '#9aa0b4', 2.5) for k in range(7)) + '</g>'
b += rect(170, 190, 240, 290, 'none', 5, 22) + rect(160, 160, 260, 36, '#3f86d6', 5, 8)
b += ln(190, 220, 200, 400, W, 6)
b += pth('M560,520 C600,470 640,430 690,400', 'none', 10) + elp(700, 392, 30, 20, STEEL, 5, -35) + ln(600, 470, 600, 470)
b += lab(290, 525, 'hard clump at the bottom') + lab(600, 570, 'spoon') if False else lab(290, 530, 'salt, with a hard clump at the bottom') + lab(620, 570, 'spoon')
b = b.replace(f'<path d="M560,520 C600,470 640,430 690,400"', f'<path d="M520,540 C580,500 640,440 700,400"')
put(U, 'spot.0', b + title('Salt that has set hard'))

# ============ metals and colours: a kitchen shelf ============
U = 'sci.chemistry.metals-and-colours.L5'
b = rect(0, 70, 800, 530, '#efe3c6', 0)
for y in (330, 560): b += rect(40, y, 720, 20, '#8a5a2a', 5)
# brass lota
b += pth('M130,330 C100,300 90,250 125,225 L125,200 L205,200 L205,225 C240,250 230,300 200,330Z', '#d8a928', 5) + rect(118, 188, 94, 16, '#c8981c', 4, 4) + ln(135, 240, 130, 300, '#f6e08a', 6) + ln(125, 262, 205, 262, '#b8880f', 3)
# bunch of greens
b += ''.join(pth(f'M{350+dx},330 C{350+dx*2.2},{270} {350+dx*2.8},{240-h} {350+dx*2},{200-h}  C{350+dx*.5},{240} {350+dx*.4},{290} {350+dx},330Z', '#5fae4a', 4) for dx, h in ((-40, 0), (-14, 25), (14, 25), (40, 0))) + rect(325, 300, 50, 26, '#c0584a', 4, 3)
# spice jars
for i, (c, n) in enumerate(((RED, 'chilli'), (YEL, 'turmeric'), ('#8a5a2a', 'cumin'), ('#4f9a3c', 'cardamom'))):
    x = 470 + i * 70
    b += rect(x, 250, 58, 80, '#eaf6fb', 4, 8) + rect(x + 4, 275, 50, 52, c, 0, 4) + rect(x - 2, 232, 62, 20, '#6e5030', 4, 4)
# lower shelf: steel plate stack and copper pot
b += rect(120, 480, 140, 80, STEEL, 5, 6) + ln(120, 500, 260, 500, INK, 3) + rect(300, 470, 110, 90, '#d98a5a', 5, 10) + rect(290, 462, 130, 14, '#c0733f', 4, 4)
b += circ(560, 520, 38, STEEL, 5) + circ(560, 520, 24, '#e6eaf2', 3)
b += lab(165, 365, 'brass') + lab(350, 365, 'greens') + lab(590, 365, 'jars of spices')
put(U, 'setup.a3.1', b + title('A kitchen shelf to look at'))

# ============ rust on an iron gate ============
U = 'sci.chemistry.reaction-energy.L5'
b = rect(0, 70, 800, 530, '#e3d9bd', 0) + rect(0, 470, 800, 130, '#b79a6a', 0) + ln(0, 470, 800, 470, INK, 5)
b += rect(70, 130, 40, 350, '#8d93a8', 5) + rect(690, 130, 40, 350, '#8d93a8', 5) + rect(60, 110, 60, 26, '#8d93a8', 5, 4) + rect(680, 110, 60, 26, '#8d93a8', 5, 4)
b += rect(110, 190, 580, 16, '#2d3550', 3) + rect(110, 420, 580, 16, '#2d3550', 3)
for k in range(13): b += rect(135 + 42 * k, 190, 14, 246, '#2d3550', 3)
blobs = [(142, 410, 22, 40), (184, 405, 18, 50), (225, 420, 20, 28), (268, 380, 14, 56), (310, 410, 24, 36), (352, 395, 18, 40), (396, 415, 16, 26), (436, 385, 20, 52), (478, 410, 18, 36), (520, 400, 16, 40), (562, 418, 22, 22), (604, 390, 14, 46), (646, 412, 20, 30)]
for x, y, w, h in blobs: b += elp(x + 7, y + 20, w * .55, h * .5, '#b5532a', 0) + elp(x + 7, y + 30, w * .35, h * .3, '#e08a3a', 0)
b += ''.join(elp(x + 7, 428, 20, 8, '#c0602e', 0) for x, y, w, h in blobs)
b += rect(110, 420, 580, 16, '#a24a22', 3) + ''.join(rect(135 + 42 * k, 420, 14, 16, '#a24a22', 3) for k in range(13))
b += lab(400, 520, 'orange-brown rust at the bottom of the bars')
put(U, 'spot.2', b + title('An old iron gate'))

# ============ reaction energy: tumbler in a bowl of fizzing powder ============
U = 'sci.chemistry.reaction-energy.L5'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 470, 800, 130, '#c9a778', 0) + ln(0, 470, 800, 470, INK, 4)
b += f'<path d="M100,330 C100,470 700,470 700,330Z" fill="#eef1f8" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(400, 330, 300, 34, '#fffdf5', 5) + elp(400, 338, 280, 26, '#dfe6f4', 0)
b += poly([(345, 215), (455, 215), (440, 345), (360, 345)], '#eaf6fb', 5) + elp(400, 215, 55, 8, '#cfe9f5', 4) + f'<path d="M358,300 L442,300 L438,340 L362,340Z" fill="{WATER}"/>'
b += ''.join(circ(x, y, r, W, 3) for x, y, r in ((190, 335, 10), (230, 345, 7), (270, 332, 12), (520, 340, 9), (570, 336, 12), (620, 345, 7), (480, 350, 6), (320, 350, 8)))
b += ''.join(ln(x, y, x + dx, y - 22, INK, 2.5) for x, y, dx in ((200, 310, -6), (250, 305, 5), (560, 308, -4), (610, 312, 6)))
b += pth('M640,150 L520,330', 'none', 10) + elp(630, 168, 28, 16, STEEL, 5, -55) if False else pth('M650,140 L560,334', 'none', 9) + elp(660, 124, 18, 28, STEEL, 5, 25) + arr(500, 280, 450, 320, INK, 0) if False else pth('M650,140 L560,334', 'none', 9) + elp(660, 124, 18, 28, STEEL, 5, 25)
b += lab(400, 175, 'tumbler') + lab(110, 290, 'fizzing powder in the bowl', 'start') + lab(690, 230, 'spoon', 'middle') + lab(400, 540, 'the tumbler stands inside the big bowl')
put(U, 'setup.ch1.2', b + title('Stir the powder in the bowl'))

# ============ keys: sheet with holes over a tray ============
U = 'sci.classification.keys-and-kingdoms.L4'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 480, 800, 120, '#c9a778', 0) + ln(0, 480, 800, 480, INK, 4)
b += poly([(120, 470), (680, 470), (700, 540), (100, 540)], '#c9ced9', 5) + elp(400, 470, 280, 12, '#dfe3ee', 4)
b += ''.join(circ(250 + 40 * k, 505, 6, '#a0693a', 0) for k in range(7))
sheet = [(130, 300), (640, 180), (700, 300), (200, 430)]
b += poly(sheet, '#d9b27a', 5)
def P(u, v):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = sheet
    xa, ya = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; xb, yb = x3 + (x2 - x3) * u, y3 + (y2 - y3) * u
    return xa + (xb - xa) * v, ya + (yb - ya) * v
for (u, v, r) in ((.15, .3, 14), (.15, .7, 14), (.4, .5, 24), (.65, .3, 34), (.65, .72, 34), (.9, .5, 14), (.4, .15, 14)):
    x, y = P(u, v); b += elp(x, y, r * 1.3, r * .75, '#2d3550', 4, -10)
b += ''.join(circ(x, y, 6, '#f4f6fb', 2.5) for x, y in ((470, 380), (500, 410), (440, 420)))
b += lab(230, 230, 'cardboard sheet, holes of three sizes') + lab(400, 580, 'tray underneath')
put(U, 'setup.ch1.1', b + title('A tilted sheet over a tray'))

# ============ flower stall ============
U = 'sci.classification.sorting-living-things.L1'
b = rect(0, 70, 800, 530, '#f6ecd0', 0)
b += poly([(60, 70), (740, 70), (770, 190), (30, 190)], '#e8593b', 5) + ''.join(poly([(60 + 100 * k, 70), (110 + 100 * k, 70), (100 + 112 * k - 8, 190), (30 + 112 * k, 190)], W, 0, 'opacity=".85"') for k in range(0, 6, 2)) if False else ''
b += poly([(50, 80), (750, 80), (780, 200), (20, 200)], '#e8593b', 5) + ''.join(poly([(50 + 117 * k, 80), (167 + 117 * k, 80), (167 + 117 * k + 22, 200), (50 + 117 * k - 5 * 0 + 3 * 0 + 0, 200)], '#fff6e0', 4) for k in (1, 3, 5) if 167 + 117 * k < 760)
b += rect(60, 200, 12, 240, '#8a5a2a', 4) + rect(728, 200, 12, 240, '#8a5a2a', 4) + rect(40, 400, 720, 36, '#8a5a2a', 5) + rect(60, 436, 680, 160, '#c0584a', 5)
import random as _r2
def heap(x, col, edge, n=70, seed=1):
    rr = _r2.Random(seed); s = pth(f'M{x-110},400 Q{x},270 {x+110},400Z', col, 5)
    for _ in range(n):
        px = x + rr.uniform(-85, 85); top = 400 - (1 - (abs(px - x) / 110) ** 1.3) * 118
        py = rr.uniform(top + 12, 392); s += circ(px, py, 9, col, 2.5) + circ(px, py, 3, edge, 0)
    return s
b += heap(190, W, YEL, 70, 3) + heap(400, '#f28c28', '#c8681a', 70, 5) + heap(610, '#d7263d', '#8a1020', 60, 7)
b += rect(110, 400, 160, 10, '#6e5030', 3) if False else ''
b += lab(190, 480, 'jasmine') + lab(400, 480, 'marigold') + lab(610, 480, 'roses')
put(U, 'spot.3', b + title('A flower stall: three heaps'))

# ============ phones: a chit with Fine. and three question marks ============
U = 'sci.community.phones-and-internet.L2'
b = rect(0, 70, 800, 530, '#c9b48a', 0)
b += poly([(210, 250), (590, 235), (600, 420), (200, 430)], PAPER, 5) + txt(398, 360, 'Fine.', 70, w=800)
for x, y, r in ((300, 160, -12), (400, 140, 4), (500, 160, 14)): b += f'<text x="{x}" y="{y}" text-anchor="middle" transform="rotate({r} {x} {y})" style="font:900 90px sans-serif;fill:#e08a1e;stroke:{INK};stroke-width:4px;paint-order:stroke">?</text>'
b += lab(400, 520, 'one chit: no voice, no face, no clue how it was meant')
put(U, 'setup.ch2.0', b + title('Just the words on a chit'))

# ============ ecosystems: the same patch, four times ============
U = 'sci.ecology.how-ecosystems-change.L4'
b = ''
def patch(x, y, n, seed):
    rr = _r2.Random(seed); s = rect(x, y, 160, 150, '#e9f4fa', 4) + rect(x, y + 95, 160, 55, '#8a6a42', 4)
    for _ in range(n):
        px = x + rr.uniform(14, 146); py = y + 100 + rr.uniform(0, 8); h = rr.uniform(16, 34) if n < 9 else rr.uniform(26, 56)
        s += ln(px, py, px - 4, py - h, DKGREEN, 4) + ln(px, py, px + 6, py - h * .8, '#5fae4a', 4) + ln(px, py, px + 1, py - h * 1.1, DKGREEN, 3)
    return s
for i, n in enumerate((0, 4, 9, 16)):
    x = 30 + 195 * i; b += patch(x, 220, n, 4 + i) + txt(x + 80, 410, str(i + 1), 34, w=800)
    if i < 3: b += arr(x + 166, 295, x + 190, 295, INK, 3)
b += lab(400, 480, 'the same patch, drawn again and again') + lab(400, 525, 'as more plants come back', 'middle')
put(U, 'setup.p1.2', b + title('Four drawings of one patch'))

# ============ interdependence: lichen tally table ============
U = 'sci.ecology.interdependence.L5'
b = notebook(40, 80, 720, 500)
t, c = table(90, 140, [250, 190, 190], 100, 4, None)
b += t
b += txt(*c(0, 0), 'lichen shape', 22, w=800) + txt(*c(0, 1), 'Place A', 22, w=800) + txt(*c(0, 2), 'Place B', 22, w=800)
def lich(kind, x, y):
    if kind == 0: return elp(x, y, 36, 22, '#a9b89a', 3.5) + ''.join(circ(x - 20 + 14 * k, y - 4 + (k % 2) * 8, 4, '#d3dcc3', 2) for k in range(4))
    if kind == 1: return ''.join(elp(x + 22 * math.cos(a), y + 14 * math.sin(a), 15, 10, '#b9d09a', 3, math.degrees(a)) for a in [k * math.pi / 3 for k in range(6)]) + circ(x, y, 7, '#97b070', 2.5)
    return ''.join(pth(f'M{x},{y+24} Q{x+dx*.3},{y} {x+dx},{y-22}', 'none', 3.5) + circ(x + dx, y - 22, 3, '#c9a24a', 2) for dx in (-26, -10, 10, 26))
for r, (k, nm) in enumerate(((0, 'crust'), (1, 'leafy'), (2, 'bushy')), 1):
    x, y = c(r, 0); b += lich(k, x - 55, y) + txt(x + 55, y + 7, nm, 21, w=700)
put(U, 'setup.a3.2', b + title('A tally table for two places'))

# ============ circuits ============
def wire(ps, col=INK, w=6): return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def cellside(x, y): return rect(x - 30, y - 16, 60, 32, '#d9c27a', 4, 4) + rect(x + 30, y - 8, 10, 16, STEEL, 3, 2) + txt(x - 12, y + 8, '+', 22, w=800)
def holder(x, y, on=False): return bulb(x, y - 30, on, 1)
U = 'sci.electricity.current-and-resistance.L5'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 470, 800, 130, '#c9a778', 0)
b += wire([(130, 200), (130, 380), (670, 380), (670, 200)]) + wire([(130, 200), (180, 200)]) + wire([(450, 200), (670, 200)]) if False else ''
b += wire([(120, 400), (120, 160), (400, 160)]) + wire([(520, 160), (680, 160), (680, 400), (590, 400)]) + wire([(120, 400), (210, 400)]) + wire([(380, 400), (490, 400)])
b += cellside(190, 160) + cellside(300, 160) + circ(120, 160, 0, W, 0)
b += bulb(600, 250, True, 1.0).replace('<g', '<g', 1) if False else ''
b += wire([(400, 160), (400, 160)]) 
b += bulb(560, 340, False, 1.0) if False else ''
# bulb in holder on right branch
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 470, 800, 130, '#c9a778', 0)
b += wire([(110, 170), (110, 420), (250, 420)]) + wire([(110, 170), (160, 170)]) + wire([(390, 170), (680, 170), (680, 300)]) + wire([(680, 400), (680, 420), (610, 420)]) + wire([(250, 420), (250, 420)]) + wire([(520, 420), (400, 420)])
b += cellside(190, 170) + cellside(300, 170) + wire([(220, 170), (270, 170)]) + wire([(330, 170), (390, 170)])
b += bulb(680, 270, True, .8) + rect(655, 320, 50, 40, '#a0693a', 4, 5) + wire([(680, 360), (680, 400)])
b += rect(250, 405, 270, 30, '#3a3f55', 4, 14) + ln(262, 420, 508, 420, '#6a7080', 3) + circ(250, 420, 9, STEEL, 3.5) + circ(520, 420, 9, STEEL, 3.5)
b += lab(250, 120, 'cells in a loop') + lab(400, 480, 'pencil lead') + lab(560, 330, 'bulb in its holder', 'end') + lab(400, 540, 'joined in this order: cells, bulb, pencil lead')
put(U, 'setup.a3.1', b + title('Cells, bulb and pencil lead'))

# three branches, one bulb unscrewed
b = rect(0, 70, 800, 530, '#e9f4fa', 0)
b += wire([(110, 130), (110, 540)]) + wire([(690, 130), (690, 540)]) + wire([(110, 130), (690, 130)]) + wire([(110, 540), (690, 540)])
for i, x in enumerate((250, 400, 550)):
    b += wire([(x, 130), (x, 340)]) + wire([(x, 410), (x, 540)])
    b += rect(x - 26, 400 - 0, 52, 0, W, 0)
    on = i != 1
    if on: b += bulb(x, 300, True, .8)
    else: b += bulb(x + 62, 250, False, .8)
    b += rect(x - 24, 330, 48, 56, '#a0693a', 4, 5) + ln(x, 386, x, 410, INK, 6)
b += rect(60, 270, 100, 50, '#d9c27a', 4, 4) + txt(110, 303, 'cells', 22, w=800)
b += lab(462, 195, 'lifted out') + lab(400, 580, 'one bulb unscrewed: the other two still glow')
put(U, 'setup.ch1.2', b + title('Three branches, one bulb out'))

# ============ electric pole with cup insulators ============
U = 'sci.electricity.simple-circuits.L3'
b = rect(0, 70, 800, 400, '#cfeaf7', 0) + ground(470, '#b79a6a')
b += rect(375, 120, 50, 350, '#8d8a84', 5) + rect(180, 170, 440, 22, '#8a5a2a', 5, 3)
for x in (210, 300, 500, 590):
    b += pth(f'M{x-16},{170} L{x-12},{140} Q{x},{128} {x+12},{140} L{x+16},{170}Z', '#e9eef5', 4) + pth(f'M{x-10},{140} L{x-8},{110} L{x+8},{110} L{x+10},{140}', '#d9dce6', 4) + ln(x, 190, x, 192, INK, 0)
for x in (210, 300, 500, 590): b += pth(f'M0,{128+(x-400)**2/1100:.0f}', 'none', 0)
b += pth('M0,150 Q105,200 210,110 Q250,100 300,110 Q350,170 400,170', 'none', 0) if False else ''
for x in (210, 300, 500, 590):
    b += ln(x, 108, x, 108, INK, 0)
b += ''.join(pth(f'M-20,{y0} Q{(x0)/2},{y0+60} {x0},108', 'none', 4) for x0, y0 in ((210, 150),)) + pth('M210,108 Q300,160 500,108 M300,108 Q380,150 590,108 M590,108 Q700,150 820,120 M-20,120 Q100,170 210,108', 'none', 4)
b += lab(400, 520, 'cup-shaped insulators hold the wires') + lab(400, 560, 'the wires never touch the wooden arm', 'middle') if False else lab(400, 520, 'each wire rests on a cup-shaped insulator')
put(U, 'spot.3', b + title('An electric pole in the street'))

# ============ switches: card arm over a tub with foil ============
U = 'sci.electricity.switches.L4'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 460, 800, 140, '#c9a778', 0) + ln(0, 460, 800, 460, INK, 4)
b += rect(180, 340, 440, 120, '#eef1f8', 5, 6) + rect(180, 340, 440, 22, '#dfe6f4', 5, 4)
b += rect(230, 328, 130, 14, STEEL, 4, 2) + rect(440, 328, 130, 14, STEEL, 4, 2) + lab(295, 318, 'foil') + lab(505, 318, 'foil') + lab(400, 355, '')
b += ln(361, 372, 439, 372, INK, 3, '5 6') + lab(400, 396, 'small gap')
b += circ(240, 190, 12, STEEL, 4) + poly([(240, 176), (590, 238), (586, 262), (236, 204)], '#d9b27a', 5) + rect(500, 236, 70, 12, STEEL, 3, 2) if False else ''
b += f'<g transform="translate(250 232) rotate(8)">' + rect(0, -12, 340, 24, '#d9b27a', 5, 2) + rect(80, 12, 170, 10, STEEL, 3, 2) + '</g>' + circ(250, 230, 13, '#8d93a8', 4)
b += lab(300, 190, 'card arm', 'middle') + lab(250, 270, 'pin', 'middle') if False else lab(350, 180, 'card arm') + lab(190, 275, 'pin')
b += arr(400, 190, 400, 190, INK, 0) if False else ''
b += wire([(260, 340), (260, 300), (150, 300), (150, 420)], INK, 5) if False else ''
b += lab(400, 520, 'foil under the arm bridges the gap when it is pushed down')
put(U, 'setup.ch1.1', b + title('A card-arm switch'))

# ============ dam ============
U = 'sci.energy.energy-around-us.L3'
b = rect(0, 70, 800, 530, '#cfeaf7', 0)
b += poly([(0, 280), (140, 210), (260, 150), (300, 170), (300, 600), (0, 600)], '#5fae4a', 5) + poly([(800, 270), (660, 200), (560, 160), (520, 180), (520, 600), (800, 600)], '#4f9a3c', 5)
b += f'<path d="M290,175 L530,175 L505,430 Q410,470 315,430Z" fill="#b8b4aa" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M300,185 Q410,215 520,185" fill="none" stroke="{INK}" stroke-width="3"/>' + ''.join(ln(305 + 5 * k * 0 + 24 * k, 200 + 18 * (k % 2), 312 + 22 * k, 300 + 18 * (k % 2), '#9a968c', 3) for k in range(9))
b += rect(0, 175, 310, 425, '#7fb7e6', 0) if False else ''
b += f'<path d="M0,420 L0,190 L292,175 L318,430 Q300,470 270,430 Z" fill="#7fb7e6" opacity="0"/>'
b += poly([(0, 330), (150, 255), (290, 190), (300, 600), (0, 600)], WATER, 0) + pth('M0,330 L150,255 L290,190', 'none', 4)
b += ''.join(pth(f'M{x},{y} q12,-8 24,0 t24,0', 'none', 3, 'style="stroke:#fff"').replace(f'stroke="{INK}"', 'stroke="#fff"') for x, y in ((40, 380), (150, 430), (80, 500), (220, 480)))
b += poly([(310, 440), (500, 440), (520, 470), (330, 470)], '#9a968c', 4) if False else ''
b += f'<path d="M320,440 Q410,420 500,440 L560,560 L260,560Z" fill="{WATER}" stroke="{INK}" stroke-width="4"/>' + ''.join(circ(300 + 35 * k, 520 + (k % 2) * 16, 11, W, 3) for k in range(6))
b += pth('M270,590 Q410,500 560,590', 'none', 0)
b += lab(110, 300, 'water held back', 'middle') + lab(410, 590, 'water rushing out at the foot') + lab(410, 120, 'dam wall', 'middle') if False else lab(115, 300, 'water held back') + lab(410, 590, 'water rushing out at the foot')
put(U, 'spot.3', b + title('A tall curved dam'))

# ============ wind turbines ============
U = 'sci.energy.energy-around-us.L5'
b = rect(0, 70, 800, 350, '#cfeaf7', 0) + rect(0, 380, 800, 220, '#7fb7e6', 0) + poly([(0, 360), (160, 300), (330, 330), (480, 380), (800, 400), (800, 600), (0, 600)], '#5fae4a', 5)
b += rect(0, 500, 800, 100, '#7fb7e6', 0) + ln(0, 500, 800, 500, INK, 4) + ''.join(pth(f'M{x},{y} q15,-8 30,0 t30,0', 'none', 3, 'style="stroke:#fff"').replace(f'stroke="{INK}"', 'stroke="#fff"') for x, y in ((80, 540), (300, 560), (520, 535), (680, 575)))
def turbine(x, y, h, ang):
    s = poly([(x - 6, y), (x + 6, y), (x + 3, y - h), (x - 3, y - h)], W, 4) + circ(x, y - h, 8, '#c9ced9', 4)
    for k in range(3):
        a = math.radians(ang + 120 * k); L = h * .55
        s += poly([(x + 5 * math.cos(a + 1.57), y - h + 5 * math.sin(a + 1.57)), (x + L * math.cos(a) + 3 * math.cos(a + 1.57), y - h + L * math.sin(a) + 3 * math.sin(a + 1.57)), (x + L * math.cos(a), y - h + L * math.sin(a)), (x + 5 * math.cos(a - 1.57), y - h + 5 * math.sin(a - 1.57))], W, 3.5)
    return s
b += turbine(190, 318, 160, 20) + turbine(360, 345, 190, 75) + turbine(560, 395, 150, 40)
b += pth('M60,200 q18,-10 36,0 M110,170 q18,-10 36,0', 'none', 3, 'opacity="0"') + cloud(660, 150, .7, W) + cloud(110, 150, .6, W)
b += lab(400, 580, 'tall white wind turbines on a hill by the sea')
put(U, 'spot.4', b + title('Wind turbines with their blades turning'))

# ============ energy in living things: potted plant, one leaf tagged ============
U = 'sci.energy.energy-in-living-things.L4'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 500, 800, 100, '#c9a778', 0) + ln(0, 500, 800, 500, INK, 4)
b += poly([(300, 420), (500, 420), (480, 500), (320, 500)], '#d9774a', 5) + rect(290, 400, 220, 28, '#c9673a', 5, 4)
b += pth('M400,400 C395,330 405,270 400,190', 'none', 7, f'style="stroke:{DKGREEN}"').replace(f'stroke="{INK}"', f'stroke="{DKGREEN}"')
def leaf(x, y, ang, L=130, W_=44): return f'<g transform="translate({x} {y}) rotate({ang})">' + pth(f'M0,0 C{L*.3},{-W_} {L*.8},{-W_*.8} {L},0 C{L*.8},{W_*.8} {L*.3},{W_} 0,0Z', '#5fae4a', 4) + ln(4, 0, L * .9, 0, DKGREEN, 3) + '</g>'
b += leaf(400, 330, 200) + leaf(400, 310, -20) + leaf(400, 260, 235, 120) + leaf(400, 230, -55, 120) + leaf(400, 195, -100, 100)
b += ln(520, 205, 512, 215, INK, 3) + rect(515, 215, 60, 34, '#fff6e0', 3.5, 3) + circ(521, 223, 3, INK, 1.5) + pth('M522,225 Q490,260 470,285', 'none', 2.5)
b += txt(547, 238, 'A', 20, w=800) + lab(650, 290, 'tagged leaf, label A') + lab(400, 560, 'two similar leaves on one potted plant')
put(U, 'setup.p1.0', b + title('Two leaves, one with a tag'))

# ============ courtyard house beside a glass tower ============
U = 'sci.energy.sources-and-saving.L5'
b = rect(0, 70, 800, 530, '#cfeaf7', 0) + ground(520, '#c9b48a')
# courtyard house, left
b += rect(40, 330, 300, 190, '#e8c8a0', 5) + rect(40, 310, 300, 26, '#c0584a', 5, 3) + rect(130, 405, 120, 115, '#4a3a2a', 4, 4)
for x in (60, 90, 260, 290):
    pass
for k, x in enumerate((60, 100, 262, 302)):
    b += rect(x, 360, 30, 44, '#f4ecd4', 4, 3) + ''.join(ln(x + 5 + 7 * j, 366, x + 5 + 7 * j, 398, INK, 2.5) for j in range(3)) + ln(x + 3, 382, x + 27, 382, INK, 2.5)
b += rect(145, 340, 90, 50, '#f4ecd4', 4, 3) + ''.join(circ(165 + 25 * k, 365, 8, 'none', 3) for k in range(3))
b += pth('M90,310 L190,270 L290,310', '#c0584a', 4) if False else ''
# glass tower, right
b += rect(470, 130, 230, 390, '#8fc7e8', 5) 
for r in range(11): b += ln(470, 130 + 35.4 * (r + 1) - 0, 700, 130 + 35.4 * (r + 1), '#cfeaf7', 2.5) if r < 10 else ''
for k in range(1, 6): b += ln(470 + 38.3 * k, 130, 470 + 38.3 * k, 520, '#cfeaf7', 2.5)
b += poly([(480, 140), (540, 140), (480, 220)], W, 0, 'opacity=".5"') + rect(560, 460, 70, 60, '#2d3550', 4, 3)
b += lab(190, 570, 'house with carved screens') + lab(585, 570, 'glass tower')
put(U, 'spot.5', b + title('An old courtyard house and a glass tower'))

# ============ transfers: coins in a row ============
U = 'sci.energy.transfers.L4'
b = rect(0, 70, 800, 530, '#c9b48a', 0) + rect(0, 300, 800, 14, '#8a5a2a', 0)
def coin(x, y, col='#e3dcc0'): return circ(x, y, 34, col, 4) + circ(x, y, 24, 'none', 2, 'stroke-opacity=".5"')
b += ''.join(coin(250 + 70 * k, 266) for k in range(5)) + coin(50, 266, '#f6d9a0') + coin(120, 266, '#f6d9a0') + coin(640, 266, '#f6d9a0') + coin(710, 266, '#f6d9a0')
b += arr(40, 350, 190, 350, INK, 5) + arr(620, 350, 770, 350, INK, 5)
b += lab(115, 405, 'two coins slide in') + lab(695, 405, 'two coins leave') + lab(390, 405, 'a row of coins, touching')
put(U, 'setup.a3.2', b + title('A tally table for two places'))

# ============ circuits ============
def wire(ps, col=INK, w=6): return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def cellside(x, y): return rect(x - 30, y - 16, 60, 32, '#d9c27a', 4, 4) + rect(x + 30, y - 8, 10, 16, STEEL, 3, 2) + txt(x - 12, y + 8, '+', 22, w=800)
def holder(x, y, on=False): return bulb(x, y - 30, on, 1)
U = 'sci.electricity.current-and-resistance.L5'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 470, 800, 130, '#c9a778', 0)
b += wire([(130, 200), (130, 380), (670, 380), (670, 200)]) + wire([(130, 200), (180, 200)]) + wire([(450, 200), (670, 200)]) if False else ''
b += wire([(120, 400), (120, 160), (400, 160)]) + wire([(520, 160), (680, 160), (680, 400), (590, 400)]) + wire([(120, 400), (210, 400)]) + wire([(380, 400), (490, 400)])
b += cellside(190, 160) + cellside(300, 160) + circ(120, 160, 0, W, 0)
b += bulb(600, 250, True, 1.0).replace('<g', '<g', 1) if False else ''
b += wire([(400, 160), (400, 160)]) 
b += bulb(560, 340, False, 1.0) if False else ''
# bulb in holder on right branch
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 470, 800, 130, '#c9a778', 0)
b += wire([(110, 170), (110, 420), (250, 420)]) + wire([(110, 170), (160, 170)]) + wire([(390, 170), (680, 170), (680, 300)]) + wire([(680, 400), (680, 420), (610, 420)]) + wire([(250, 420), (250, 420)]) + wire([(520, 420), (400, 420)])
b += cellside(190, 170) + cellside(300, 170) + wire([(220, 170), (270, 170)]) + wire([(330, 170), (390, 170)])
b += bulb(680, 270, True, .8) + rect(655, 320, 50, 40, '#a0693a', 4, 5) + wire([(680, 360), (680, 400)])
b += rect(250, 405, 270, 30, '#3a3f55', 4, 14) + ln(262, 420, 508, 420, '#6a7080', 3) + circ(250, 420, 9, STEEL, 3.5) + circ(520, 420, 9, STEEL, 3.5)
b += lab(250, 120, 'cells in a loop') + lab(400, 480, 'pencil lead') + lab(560, 330, 'bulb in its holder', 'end') + lab(400, 540, 'joined in this order: cells, bulb, pencil lead')
put(U, 'setup.a3.1', b + title('Cells, bulb and pencil lead'))

# three branches, one bulb unscrewed
b = rect(0, 70, 800, 530, '#e9f4fa', 0)
b += wire([(110, 130), (110, 540)]) + wire([(690, 130), (690, 540)]) + wire([(110, 130), (690, 130)]) + wire([(110, 540), (690, 540)])
for i, x in enumerate((250, 400, 550)):
    b += wire([(x, 130), (x, 340)]) + wire([(x, 410), (x, 540)])
    b += rect(x - 26, 400 - 0, 52, 0, W, 0)
    on = i != 1
    if on: b += bulb(x, 300, True, .8)
    else: b += bulb(x + 62, 250, False, .8)
    b += rect(x - 24, 330, 48, 56, '#a0693a', 4, 5) + ln(x, 386, x, 410, INK, 6)
b += rect(60, 270, 100, 50, '#d9c27a', 4, 4) + txt(110, 303, 'cells', 22, w=800)
b += lab(462, 195, 'lifted out') + lab(400, 580, 'one bulb unscrewed: the other two still glow')
put(U, 'setup.ch1.2', b + title('Three branches, one bulb out'))

# ============ electric pole with cup insulators ============
U = 'sci.electricity.simple-circuits.L3'
b = rect(0, 70, 800, 400, '#cfeaf7', 0) + ground(470, '#b79a6a')
b += rect(375, 120, 50, 350, '#8d8a84', 5) + rect(180, 170, 440, 22, '#8a5a2a', 5, 3)
for x in (210, 300, 500, 590):
    b += pth(f'M{x-16},{170} L{x-12},{140} Q{x},{128} {x+12},{140} L{x+16},{170}Z', '#e9eef5', 4) + pth(f'M{x-10},{140} L{x-8},{110} L{x+8},{110} L{x+10},{140}', '#d9dce6', 4) + ln(x, 190, x, 192, INK, 0)
for x in (210, 300, 500, 590): b += pth(f'M0,{128+(x-400)**2/1100:.0f}', 'none', 0)
b += pth('M0,150 Q105,200 210,110 Q250,100 300,110 Q350,170 400,170', 'none', 0) if False else ''
for x in (210, 300, 500, 590):
    b += ln(x, 108, x, 108, INK, 0)
b += ''.join(pth(f'M-20,{y0} Q{(x0)/2},{y0+60} {x0},108', 'none', 4) for x0, y0 in ((210, 150),)) + pth('M210,108 Q300,160 500,108 M300,108 Q380,150 590,108 M590,108 Q700,150 820,120 M-20,120 Q100,170 210,108', 'none', 4)
b += lab(400, 520, 'cup-shaped insulators hold the wires') + lab(400, 560, 'the wires never touch the wooden arm', 'middle') if False else lab(400, 520, 'each wire rests on a cup-shaped insulator')
put(U, 'spot.3', b + title('An electric pole in the street'))

# ============ switches: card arm over a tub with foil ============
U = 'sci.electricity.switches.L4'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 460, 800, 140, '#c9a778', 0) + ln(0, 460, 800, 460, INK, 4)
b += rect(180, 340, 440, 120, '#eef1f8', 5, 6) + rect(180, 340, 440, 22, '#dfe6f4', 5, 4)
b += rect(230, 328, 130, 14, STEEL, 4, 2) + rect(440, 328, 130, 14, STEEL, 4, 2) + lab(295, 318, 'foil') + lab(505, 318, 'foil') + lab(400, 355, '')
b += ln(361, 372, 439, 372, INK, 3, '5 6') + lab(400, 396, 'small gap')
b += circ(240, 190, 12, STEEL, 4) + poly([(240, 176), (590, 238), (586, 262), (236, 204)], '#d9b27a', 5) + rect(500, 236, 70, 12, STEEL, 3, 2) if False else ''
b += f'<g transform="translate(250 232) rotate(8)">' + rect(0, -12, 340, 24, '#d9b27a', 5, 2) + rect(80, 12, 170, 10, STEEL, 3, 2) + '</g>' + circ(250, 230, 13, '#8d93a8', 4)
b += lab(300, 190, 'card arm', 'middle') + lab(250, 270, 'pin', 'middle') if False else lab(350, 180, 'card arm') + lab(190, 275, 'pin')
b += arr(400, 190, 400, 190, INK, 0) if False else ''
b += wire([(260, 340), (260, 300), (150, 300), (150, 420)], INK, 5) if False else ''
b += lab(400, 520, 'foil under the arm bridges the gap when it is pushed down')
put(U, 'setup.ch1.1', b + title('A card-arm switch'))

# ============ dam ============
U = 'sci.energy.energy-around-us.L3'
b = rect(0, 70, 800, 530, '#cfeaf7', 0)
b += poly([(0, 280), (140, 210), (260, 150), (300, 170), (300, 600), (0, 600)], '#5fae4a', 5) + poly([(800, 270), (660, 200), (560, 160), (520, 180), (520, 600), (800, 600)], '#4f9a3c', 5)
b += f'<path d="M290,175 L530,175 L505,430 Q410,470 315,430Z" fill="#b8b4aa" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M300,185 Q410,215 520,185" fill="none" stroke="{INK}" stroke-width="3"/>' + ''.join(ln(305 + 5 * k * 0 + 24 * k, 200 + 18 * (k % 2), 312 + 22 * k, 300 + 18 * (k % 2), '#9a968c', 3) for k in range(9))
b += rect(0, 175, 310, 425, '#7fb7e6', 0) if False else ''
b += f'<path d="M0,420 L0,190 L292,175 L318,430 Q300,470 270,430 Z" fill="#7fb7e6" opacity="0"/>'
b += poly([(0, 330), (150, 255), (290, 190), (300, 600), (0, 600)], WATER, 0) + pth('M0,330 L150,255 L290,190', 'none', 4)
b += ''.join(pth(f'M{x},{y} q12,-8 24,0 t24,0', 'none', 3, 'style="stroke:#fff"').replace(f'stroke="{INK}"', 'stroke="#fff"') for x, y in ((40, 380), (150, 430), (80, 500), (220, 480)))
b += poly([(310, 440), (500, 440), (520, 470), (330, 470)], '#9a968c', 4) if False else ''
b += f'<path d="M320,440 Q410,420 500,440 L560,560 L260,560Z" fill="{WATER}" stroke="{INK}" stroke-width="4"/>' + ''.join(circ(300 + 35 * k, 520 + (k % 2) * 16, 11, W, 3) for k in range(6))
b += pth('M270,590 Q410,500 560,590', 'none', 0)
b += lab(110, 300, 'water held back', 'middle') + lab(410, 590, 'water rushing out at the foot') + lab(410, 120, 'dam wall', 'middle') if False else lab(115, 300, 'water held back') + lab(410, 590, 'water rushing out at the foot')
put(U, 'spot.3', b + title('A tall curved dam'))

# ============ wind turbines ============
U = 'sci.energy.energy-around-us.L5'
b = rect(0, 70, 800, 350, '#cfeaf7', 0) + rect(0, 380, 800, 220, '#7fb7e6', 0) + poly([(0, 360), (160, 300), (330, 330), (480, 380), (800, 400), (800, 600), (0, 600)], '#5fae4a', 5)
b += rect(0, 500, 800, 100, '#7fb7e6', 0) + ln(0, 500, 800, 500, INK, 4) + ''.join(pth(f'M{x},{y} q15,-8 30,0 t30,0', 'none', 3, 'style="stroke:#fff"').replace(f'stroke="{INK}"', 'stroke="#fff"') for x, y in ((80, 540), (300, 560), (520, 535), (680, 575)))
def turbine(x, y, h, ang):
    s = poly([(x - 6, y), (x + 6, y), (x + 3, y - h), (x - 3, y - h)], W, 4) + circ(x, y - h, 8, '#c9ced9', 4)
    for k in range(3):
        a = math.radians(ang + 120 * k); L = h * .55
        s += poly([(x + 5 * math.cos(a + 1.57), y - h + 5 * math.sin(a + 1.57)), (x + L * math.cos(a) + 3 * math.cos(a + 1.57), y - h + L * math.sin(a) + 3 * math.sin(a + 1.57)), (x + L * math.cos(a), y - h + L * math.sin(a)), (x + 5 * math.cos(a - 1.57), y - h + 5 * math.sin(a - 1.57))], W, 3.5)
    return s
b += turbine(190, 318, 160, 20) + turbine(360, 345, 190, 75) + turbine(560, 395, 150, 40)
b += pth('M60,200 q18,-10 36,0 M110,170 q18,-10 36,0', 'none', 3, 'opacity="0"') + cloud(660, 150, .7, W) + cloud(110, 150, .6, W)
b += lab(400, 580, 'tall white wind turbines on a hill by the sea')
put(U, 'spot.4', b + title('Wind turbines with their blades turning'))

# ============ energy in living things: potted plant, one leaf tagged ============
U = 'sci.energy.energy-in-living-things.L4'
b = rect(0, 70, 800, 530, '#e9f4fa', 0) + rect(0, 500, 800, 100, '#c9a778', 0) + ln(0, 500, 800, 500, INK, 4)
b += poly([(300, 420), (500, 420), (480, 500), (320, 500)], '#d9774a', 5) + rect(290, 400, 220, 28, '#c9673a', 5, 4)
b += pth('M400,400 C395,330 405,270 400,190', 'none', 7, f'style="stroke:{DKGREEN}"').replace(f'stroke="{INK}"', f'stroke="{DKGREEN}"')
def leaf(x, y, ang, L=130, W_=44): return f'<g transform="translate({x} {y}) rotate({ang})">' + pth(f'M0,0 C{L*.3},{-W_} {L*.8},{-W_*.8} {L},0 C{L*.8},{W_*.8} {L*.3},{W_} 0,0Z', '#5fae4a', 4) + ln(4, 0, L * .9, 0, DKGREEN, 3) + '</g>'
b += leaf(400, 330, 200) + leaf(400, 310, -20) + leaf(400, 260, 235, 120) + leaf(400, 230, -55, 120) + leaf(400, 195, -100, 100)
b += ln(520, 205, 512, 215, INK, 3) + rect(515, 215, 60, 34, '#fff6e0', 3.5, 3) + circ(521, 223, 3, INK, 1.5) + pth('M522,225 Q490,260 470,285', 'none', 2.5)
b += txt(547, 238, 'A', 20, w=800) + lab(650, 290, 'tagged leaf, label A') + lab(400, 560, 'two similar leaves on one potted plant')
put(U, 'setup.p1.0', b + title('Two leaves, one with a tag'))

# ============ courtyard house beside a glass tower ============
U = 'sci.energy.sources-and-saving.L5'
b = rect(0, 70, 800, 530, '#cfeaf7', 0) + ground(520, '#c9b48a')
# courtyard house, left
b += rect(40, 330, 300, 190, '#e8c8a0', 5) + rect(40, 310, 300, 26, '#c0584a', 5, 3) + rect(130, 405, 120, 115, '#4a3a2a', 4, 4)
for x in (60, 90, 260, 290):
    pass
for k, x in enumerate((60, 100, 262, 302)):
    b += rect(x, 360, 30, 44, '#f4ecd4', 4, 3) + ''.join(ln(x + 5 + 7 * j, 366, x + 5 + 7 * j, 398, INK, 2.5) for j in range(3)) + ln(x + 3, 382, x + 27, 382, INK, 2.5)
b += rect(145, 340, 90, 50, '#f4ecd4', 4, 3) + ''.join(circ(165 + 25 * k, 365, 8, 'none', 3) for k in range(3))
b += pth('M90,310 L190,270 L290,310', '#c0584a', 4) if False else ''
# glass tower, right
b += rect(470, 130, 230, 390, '#8fc7e8', 5) 
for r in range(11): b += ln(470, 130 + 35.4 * (r + 1) - 0, 700, 130 + 35.4 * (r + 1), '#cfeaf7', 2.5) if r < 10 else ''
for k in range(1, 6): b += ln(470 + 38.3 * k, 130, 470 + 38.3 * k, 520, '#cfeaf7', 2.5)
b += poly([(480, 140), (540, 140), (480, 220)], W, 0, 'opacity=".5"') + rect(560, 460, 70, 60, '#2d3550', 4, 3)
b += lab(190, 570, 'house with carved screens') + lab(585, 570, 'glass tower')
put(U, 'spot.5', b + title('An old courtyard house and a glass tower'))

# ============ transfers: coins in a row ============
U = 'sci.energy.transfers.L4'
b = rect(0, 70, 800, 530, '#c9b48a', 0) + rect(0, 300, 800, 14, '#8a5a2a', 0)
def coin(x, y, col='#e3dcc0'): return circ(x, y, 34, col, 4) + circ(x, y, 24, 'none', 2, f'stroke-opacity=".5"')
b += ''.join(coin(290 + 70 * k, 270) for k in range(5)) + coin(60, 270, '#f6d9a0') + coin(130, 270, '#f6d9a0') + coin(730, 270, '#f6d9a0') + coin(660, 270, '#f6d9a0')
b = b.replace(coin(660, 270, '#f6d9a0'), '', 1)
b = b.replace(coin(730, 270, '#f6d9a0'), '', 1)
b += coin(655, 270, '#f6d9a0') if False else ''
b += arr(40, 340, 220, 340, INK, 5) if False else arr(60, 345, 200, 345, INK, 5)
b += arr(600, 345, 740, 345, INK, 5)
b += coin(690, 270, '#f6d9a0') + coin(760, 270, '#f6d9a0')
b += lab(130, 400, 'two coins slide in') + lab(670, 400, 'two coins leave') + lab(400, 345, 'row of coins, touching')
put(U, 'setup.a3.2', b + title('Slide two coins into the row'))

# ============ using the sun: pocket calculator by a window ============
U = 'sci.energy.using-the-sun.L3'
b = rect(0, 70, 800, 530, '#efe3c6', 0)
b += rect(380, 100, 380, 330, '#cfeaf7', 6) + ln(570, 100, 570, 430, INK, 6) + ln(380, 265, 760, 265, INK, 6) + rect(360, 430, 420, 26, '#8a5a2a', 5, 3)
b += sun(660, 170, 30) if False else ''
b += ''.join(ln(400 + 30 * k, 130, 330 + 20 * k, 300 + 20 * k, '#f2a516', 5, '14 12') for k in range(0)) + sun(470, 170, 32)
b += ''.join(arr(480 + 20 * k, 215 + 8 * k, 400 + 20 * k, 330 + 8 * k, '#f2a516', 4) for k in range(0))
b += f'<g transform="translate(350 395) rotate(-8)">' + rect(-100, -190, 200, 190, '#c9ced9', 5, 14) + rect(-80, -172, 160, 20, '#3a2a22', 3, 3) + rect(-80, -140, 160, 40, '#c9e3b8', 3, 4) + txt(70, -108, '0.', 30, a='end', w=800)
b += ''.join(rect(-82 + 42 * c, -86 + 28 * r, 34, 20, '#f4f6fb', 3, 4) for r in range(3) for c in range(4)) + '</g>'
b += lab(230, 150, 'dark strip above the screen') + lab(300, 500, 'calculator held near a window') + arr(260, 165, 290, 222, INK, 4)
put(U, 'setup.a4.0', b + title('A calculator by a sunny window'))

# ============ work and power: chain and cogs ============
U = 'sci.energy.work-and-power.L5'
b = rect(0, 70, 800, 530, '#e9f4fa', 0)
def cog(x, y, r, n, col): 
    s = ''
    for k in range(n):
        a = k * 2 * math.pi / n; s += poly([(x + (r - 2) * math.cos(a - .12), y + (r - 2) * math.sin(a - .12)), (x + (r + 14) * math.cos(a - .06), y + (r + 14) * math.sin(a - .06)), (x + (r + 14) * math.cos(a + .06), y + (r + 14) * math.sin(a + .06)), (x + (r - 2) * math.cos(a + .12), y + (r - 2) * math.sin(a + .12))], col, 3)
    return s + circ(x, y, r, col, 5) + circ(x, y, r * .35, '#e9f4fa', 4)
cx1, cy1, r1, cx2, cy2, r2 = 250, 330, 100, 590, 330, 40
b += ln(cx1, cy1 - r1 - 16, cx2, cy2 - r2 - 16, '#4a4f66', 8) + ln(cx1, cy1 + r1 + 16, cx2, cy2 + r2 + 16, '#4a4f66', 8)
b += ''.join(ln(cx1 + 60 * k, cy1 - r1 - 22 + (22 - (r2 + 16 + r1 + 16 - 2 * 0) * 0) * 0 + 6 * k * 0, cx1 + 60 * k, cy1 - r1 - 10, '#4a4f66', 0) for k in range(0))
b += cog(cx1, cy1, r1, 22, STEEL) + cog(cx2, cy2, r2, 10, STEEL)
b += ln(cx1, cy1, cx1 - 70, cy1 + 120, INK, 12) + rect(cx1 - 100, cy1 + 112, 60, 20, '#4a4f66', 4, 4)
b += circ(cx2, cy2, 150, 'none', 6, 'stroke-dasharray="14 10"') + arr(cx1 - 160, cy1 + 70, cx1 - 90, cy1 + 130, RED, 6) + arr(cx2 + 160, cy2 - 40, cx2 + 140, cy2 + 30, BLUE, 6) if False else ''
b += arr(90, 415, 130, 490, RED, 6) + arr(700, 270, 730, 330, BLUE, 6)
b += lab(250, 520, 'large cog, with the pedals') + lab(580, 420, 'small cog, on the wheel') + lab(80, 395, 'legs push') + lab(700, 250, 'wheel turns') + lab(410, 235, 'chain') 
put(U, 'spot.2', b + title('A cycle chain joins pedals to wheel'))

# ============ conservation: harbour signboard ============
U = 'sci.environment.conservation.L4'
b = rect(0, 70, 800, 270, '#cfeaf7', 0) + rect(0, 330, 800, 270, '#7fb7e6', 0) + rect(0, 440, 800, 160, '#b79a6a', 0) + ln(0, 440, 800, 440, INK, 5)
b += poly([(0, 440), (800, 440), (800, 470), (0, 470)], '#8d8a84', 5)
b += rect(230, 150, 340, 230, '#f6c744', 6, 8) + rect(250, 380, 12, 90, '#8a5a2a', 3) + rect(538, 380, 12, 90, '#8a5a2a', 3) + rect(240, 160, 320, 210, '#fff6e0', 3, 4)
b += txt(400, 215, 'FISHING', 44, w=900) + txt(400, 262, 'BANNED', 44, w=900, col='#d7263d') + ln(270, 282, 530, 282, INK, 3) + txt(400, 330, 'April to June', 34, w=800)
b += poly([(60, 375), (170, 375), (150, 405), (80, 405)], '#c0584a', 4) + ln(115, 375, 115, 330, INK, 4) + poly([(115, 330), (150, 372), (115, 372)], W, 3) + poly([(640, 400), (760, 400), (735, 430), (665, 430)], '#4aa3df', 4) + ln(700, 400, 700, 355, INK, 4) + poly([(700, 355), (735, 397), (700, 397)], W, 3)
b += circ(330, 480, 9, '#4a4f66', 3) if False else ''
b += lab(400, 530, 'a signboard at the harbour') + lab(400, 565, 'boats stay in while the fish breed', 'middle') if False else lab(400, 535, 'a signboard at the harbour')
put(U, 'spot.1', b + title('Fishing banned from April to June'))

# ============ swachh: cloth bag, bottle, tiffin by a door ============
U = 'sci.environment.swachh-bharat.L3'
b = rect(0, 70, 800, 530, '#efe3c6', 0) + rect(0, 500, 800, 100, '#b79a6a', 0) + ln(0, 500, 800, 500, INK, 5)
b += rect(60, 130, 250, 370, '#a0693a', 6, 4) + rect(80, 150, 210, 160, '#8a5a2a', 3, 3) + rect(80, 330, 210, 150, '#8a5a2a', 3, 3) + circ(265, 330, 9, '#d8a928', 3)
b += ln(380, 190, 380, 205, INK, 0) + circ(380, 200, 7, STEEL, 4) + pth('M380,200 q-6,12 4,16', 'none', 4)
b += pth('M345,215 C340,170 420,170 415,215', 'none', 6, 'style="stroke:#c0584a"').replace(f'stroke="{INK}"', 'stroke="#c0584a"') + pth('M330,215 L430,215 L440,360 L320,360Z', '#4aa3df', 5) + ''.join(ln(332 + 4 * k, 235, 326 + 4 * k, 345, '#2f7fb8', 2) for k in range(3)) + rect(350, 260, 60, 40, '#fff6e0', 3, 4) + circ(380, 280, 10, '#5fae4a', 3)
b += rect(480, 340, 66, 160, STEEL, 5, 14) + rect(493, 318, 40, 26, '#4a4f66', 5, 4) + ln(490, 370, 494, 470, W, 5)
for k in range(3): b += rect(600, 500 - 44 * (k + 1), 110, 40, STEEL, 5, 6) + ln(600, 470 - 44 * k, 710, 470 - 44 * k, INK, 2)
b += pth('M588,300 L588,480', 'none', 0) + pth('M610,500 L610,360 Q655,330 700,360 L700,500', 'none', 0)
b += lab(380, 400, 'cloth bag on a hook') + lab(513, 535, 'steel bottle') + lab(655, 535, 'tiffin') if False else lab(380, 400, 'cloth bag on a hook') + lab(513, 540, 'steel bottle') + lab(655, 540, 'tiffin')
put(U, 'setup.p2.1', b + title('Ready by the door'))

# ============ human origins: a scraper on dough ============
U = 'sci.evolution.human-origins.L4'
b = rect(0, 70, 800, 530, '#c9b48a', 0) + elp(400, 400, 330, 130, '#f4f6fb', 6) + elp(400, 400, 270, 98, '#e6eaf2', 3)
b += pth('M250,420 C240,360 290,320 360,318 C440,300 520,320 550,370 C575,420 520,470 430,470 C340,478 262,470 250,420Z', '#f1e2b8', 5)
b += pth('M300,360 Q400,352 500,370', 'none', 5, 'style="stroke:#c9a778"').replace(f'stroke="{INK}"', 'stroke="#c9a778"')
b += f'<g transform="translate(520 335) rotate(-35)">' + rect(0, -9, 190, 18, '#a0693a', 4, 8) + poly([(0, -14), (-34, 0), (0, 14)], '#8d93a8', 4) + ln(10, 0, 40, 0, '#d9b27a', 6) + '</g>'
b += lab(590, 235, 'handle') + lab(430, 270, 'stone scraper') + lab(300, 490, 'a line scraped across the dough', 'middle') if False else lab(610, 235, 'handle') + lab(420, 280, 'scraper') + lab(400, 555, 'drag the scraper in a line across the dough')
put(U, 'setup.ch1.1', b + title('A scraper on a lump of dough'))

# ============ inheritance: 6 x 6 grid with a few boxes coloured ============
U = 'sci.evolution.inheritance.L4'
b = rect(0, 70, 800, 530, '#c9b48a', 0) + rect(150, 90, 500, 500, PAPER, 5, 4)
g0x, g0y, cs = 200, 130, 66
fills = {(0, 2): RED, (1, 4): BLUE, (2, 1): YEL, (3, 3): RED, (3, 5): YEL, (4, 0): BLUE, (5, 2): RED, (1, 1): YEL, (4, 4): BLUE}
for r in range(6):
    for c in range(6): b += rect(g0x + cs * c, g0y + cs * r, cs, cs, fills.get((r, c), W), 2.5)
b += rect(g0x, g0y, cs * 6, cs * 6, 'none', 5) + txt(400, 575, 'squared paper: 6 by 6 boxes', 21)
put(U, 'setup.ch1.0', b + title('A grid with three colours'))

# ============ population change: notebook with three columns ============
U = 'sci.evolution.population-change.L5'
b = notebook(40, 80, 720, 500)
t, c = table(90, 150, [200, 200, 200], 90, 4, None)
b += t
for i, h in enumerate(('Selection', 'Chance', 'Gene flow')): b += txt(*c(0, i), h, 26, w=800)
b += txt(400, 125, 'Three ways a population can change', 24, w=800) if False else ''
b += lab(400, 545, 'one column for each way; fill in the rows')
put(U, 'setup.a3.1', b + title('A page with three columns'))

# ============ salt packet marked iodised (two units) ============
def saltpacket():
    b = rect(0, 70, 800, 530, '#efe3c6', 0) + rect(60, 420, 680, 22, '#8a5a2a', 5) + rect(60, 442, 680, 158, '#d9c8a0', 0)
    b += poly([(280, 420), (520, 420), (540, 150), (260, 150)], '#fff6e0', 5) + rect(260, 130, 280, 24, '#e6eaf2', 5, 3) + ''.join(ln(272 + 14 * k, 134, 272 + 14 * k, 150, INK, 2) for k in range(18))
    b += rect(285, 190, 230, 80, '#4aa3df', 4, 6) + txt(400, 240, 'SALT', 52, '#ffffff', w=900) + txt(400, 330, 'iodised', 56, '#d7263d', w=900) + ln(300, 350, 500, 350, INK, 3)
    b += ''.join(circ(330 + 28 * k, 392, 4, '#c9d0e0', 1.5) for k in range(6))
    b += rect(80, 300, 100, 120, '#eaf6fb', 4, 10) + rect(86, 280, 88, 24, '#c0584a', 4, 4) + rect(620, 330, 90, 90, '#f6c744', 4, 6) + rect(632, 350, 66, 12, W, 2, 2)
    return b + lab(400, 530, 'a salt packet on the kitchen shelf')
put('sci.food.balanced-diet.L3', 'spot.5', saltpacket() + title('Look for the word on the packet'))
put('sci.food.balanced-diet.L5', 'spot.0', saltpacket() + title('Look for the word on the packet'))

# ============ food safety: crates of milk pouches by a shutter ============
U = 'sci.food.food-safety.L5'
b = rect(0, 70, 800, 530, '#9aa0b4', 0) + ''.join(ln(0, y, 800, y, '#7f869c', 5) for y in range(95, 470, 24)) + rect(0, 470, 800, 130, '#8e8b84', 0) + ln(0, 470, 800, 470, INK, 5)
b += rect(0, 90, 800, 20, '#5a6078', 4) if False else ''
def crate(x, y):
    s = rect(x, y, 200, 100, '#2f7fb8', 5, 6) + ''.join(rect(x + 14 + 36 * k, y - 28, 30, 48, W, 3, 6) + rect(x + 14 + 36 * k, y - 28, 30, 12, '#e8f2fa', 2.5, 4) for k in range(5))
    return s + rect(x + 20, y + 30, 160, 40, '#2a6c9e', 0, 4) + ln(x + 30, y + 50, x + 170, y + 50, '#7fb7e6', 3)
b += crate(120, 410) + crate(420, 410) + crate(120, 312) + crate(420, 312) + crate(270, 214)
b += lab(400, 535, 'blue crates of milk pouches beside a shop shutter') if False else lab(400, 540, 'blue crates of milk pouches by a shutter')
put(U, 'spot.2', b + title('Milk crates by a shop shutter') + '')

# ============ food through life: an elder's plate ============
U = 'sci.food.food-through-life.L1'
b = rect(0, 70, 800, 530, '#c9a778', 0) + circ(400, 330, 205, STEEL, 6) + circ(400, 330, 170, '#dfe3ee', 4)
b += elp(320, 340, 100, 70, W, 4) + ''.join(circ(290 + 16 * k, 320 + (k * 7) % 40, 6, '#fffdf5', 2) for k in range(9)) + elp(320, 300, 70, 18, '#fffdf5', 2) if False else ''
b += pth('M240,360 C230,300 290,260 360,280 C420,290 440,360 400,400 C350,430 250,420 240,360Z', W, 4) + ''.join(circ(275 + 20 * k, 320 + (k * 17) % 60, 5, '#f4f0e0', 2) for k in range(7))
b += pth('M440,380 C440,330 520,310 560,340 C590,380 540,430 490,420 C460,415 440,400 440,380Z', '#8fbf6a', 4) + ''.join(ln(465 + 17 * k, 345 + (k % 2) * 18, 480 + 17 * k, 372 + (k % 2) * 12, '#5f8f40', 3) for k in range(5))
b += circ(450, 250, 16, '#8a5a2a', 3.5) + circ(450, 250, 7, '#5a3a1a', 0)
b += lab(300, 460, 'curd rice') + lab(500, 470, 'soft vegetable') + lab(450, 215, 'tiny pickle') + lab(400, 575, "an elder's steel plate")
put(U, 'spot.3', b + title('A plate made soft and simple'))

# ============ where food comes from: leftovers after a meal ============
U = 'sci.food.where-food-comes-from.L4'
b = rect(0, 70, 800, 530, '#c9a778', 0) + rect(40, 150, 720, 400, '#e8d8b0', 5, 8) 
b += circ(250, 340, 130, STEEL, 6) + circ(250, 340, 100, '#dfe3ee', 4) + ''.join(circ(215 + 16 * k, 340 + (k * 11) % 30, 5, W, 2) for k in range(6))
b += circ(520, 330, 70, STEEL, 6) + circ(520, 330, 52, '#e8b05a', 3) + pth('M480,330 Q520,310 560,332', 'none', 3, 'style="stroke:#c9801a"').replace(f'stroke="{INK}"', 'stroke="#c9801a"')
b += ''.join(pth(f'M{x},{y} l34,-10 M{x+22},{y+8} q12,10 22,4', 'none', 0) for x, y in ((600, 230),))
b += pth('M650,240 L700,420', 'none', 8, f'style="stroke:{STEEL}"').replace(f'stroke="{INK}"', f'stroke="{STEEL}"') + elp(646, 228, 14, 22, STEEL, 4, -10) + pth('M610,250 L650,440', 'none', 8).replace(f'stroke="{INK}"', f'stroke="{STEEL}"') + elp(606, 238, 14, 22, STEEL, 4, -10)
b += lab(250, 520, 'a few spoons of rice') + lab(520, 440, 'katori of curry') + lab(640, 500, 'spoons')
put(U, 'spot.2', b + title('After the meal'))

# ============ where food comes from: a plate-paper with a circle ============
U = 'sci.food.where-food-comes-from.L4'
b = rect(0, 70, 800, 530, '#c9b48a', 0) + rect(120, 85, 560, 500, PAPER, 5, 4) + circ(400, 335, 170, W, 5)
for k in range(3):
    a = math.radians(-90 + 120 * k); b += ln(400, 335, 400 + 170 * math.cos(a), 335 + 170 * math.sin(a), INK, 4)
b += txt(490, 295, 'rice', 30, w=800) + txt(400, 450, 'dal', 30, w=800) + txt(308, 295, 'vegetable', 25, w=800)
b += lab(400, 548, 'one circle, three parts')
put(U, 'setup.a2.0', b + title('A paper with a circle'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

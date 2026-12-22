"""Code-drawn set-up cards and 'spot it' pictures (batch h510) for Science units: single objects, simple everyday things and plans,
flat and made up (no real places, no people, no animals). Numbers on tables and tallies are examples only.
python3 app/build/drawings_py/map_h510.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text as T, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, WATER, GREY, LGREY, PAPER, SKIN, W = '#fff6e0', '#7fb7e6', '#9aa0b4', '#d9dce6', '#fffdf5', '#e9b48a', '#ffffff'
RED, ORG, YEL, BLUE, GREEN, BROWN, TAN = '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a', '#8a5a3a', '#e3c590'
STEEL, BRASS, NIGHT = '#c9ced9', '#d9a93a', '#1f2a5c'
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def pth(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def title(s): return T(400, 40, s, 't')
def txt(x, y, s, size=21, col=INK, a='middle', w=600, halo=CREAM):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:{halo};stroke-width:5px;stroke-linejoin:round">{s}</text>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); h = 16
    p1 = (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)); p2 = (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))
    return ln(x1, y1, x2 - 6 * math.cos(a), y2 - 6 * math.sin(a), col, w) + f'<polygon points="{pts([(x2, y2), p1, p2])}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def callout(x1, y1, x2, y2): return ln(x1, y1, x2, y2, INK, 2.5)
def wavy(x, y, h, col='#e8593b', w=5):
    return pth(f'M{x},{y} q-10,{-h/4} 0,{-h/2} t0,{-h/2}', 'none', w).replace(f'stroke="{INK}"', f'stroke="{col}"')
def ground(y, col='#c9a778'): return rect(0, y, 800, 600 - y + 4, col, 4)
def sky(col, h=600): return f'<rect width="800" height="{h}" fill="{col}"/>'
def star(cx, cy, r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff6c0"/>'
def table_grid(x, y, colw, rowh, nrows, head_fill='#dfe9f7', fill=W):
    w = sum(colw); b = rect(x, y, w, rowh * nrows, fill, 4) + rect(x, y, w, rowh, head_fill, 4)
    cx = x
    for cw in colw[:-1]:
        cx += cw; b += ln(cx, y, cx, y + rowh * nrows, INK, 3)
    for r in range(2, nrows): b += ln(x, y + r * rowh, x + w, y + r * rowh, INK, 3)
    cs = []; cx = x
    for cw in colw: cs.append(cx + cw / 2); cx += cw
    return b, cs
def dish(x, y, s=1, rot=-30):
    """a small satellite dish on a short mast; the feed arm points the way the dish faces"""
    return (f'<g transform="translate({x} {y}) scale({s})">' + rect(-6, 0, 12, 80, '#9aa0b4', 4)
            + f'<g transform="rotate({rot})">' + ln(0, 0, 0, -70, INK, 4) + rect(-7, -86, 14, 18, '#2b2f45', 3, 3) + elp(0, 0, 70, 54, '#e6e9f0', 5, 0) + elp(0, 0, 54, 40, '#c9ced9', 3, 0) + '</g></g>')
def pencil(x, y, ang=0, L_=110):
    return (f'<g transform="translate({x} {y}) rotate({ang})">' + rect(0, -9, L_, 18, YEL, 3.5) + poly([(0, -9), (-28, 0), (0, 9)], '#f3d9b0', 3.5)
            + poly([(-28, 0), (-17, -4), (-17, 4)], INK, 1) + rect(L_, -9, 16, 18, '#e8798a', 3.5) + '</g>')
def notebook(x, y, w, h, fill=PAPER):
    b = rect(x, y, w, h, fill, 4, 8)
    for k in range(int(h // 46)): b += ln(x + 10, y + 36 + k * 46, x + w - 10, y + 36 + k * 46, '#c9d8ee', 1.5)
    return b
def bean(x, y, rot=0): return elp(x, y, 14, 9, '#b9784a', 3, rot) + pth(f'M{x-7},{y} q7,-3 14,0', 'none', 1.8, 'style="stroke:#7a4a2a"')
def wheel(x, y, r, tyre='#2b2f45'): return circ(x, y, r, tyre, 4) + circ(x, y, r * .5, LGREY, 3) + circ(x, y, r * .15, INK, 1)
def cell(x, y, w, h, vertical=False):
    """a round AA cell lying on its side (horizontal): zinc body, label band, plus cap on the right"""
    return rect(x, y, w, h, '#3a6fc4', 4, 6) + rect(x + w * .18, y, w * .5, h, '#f2d24a', 0) + rect(x, y, w, h, 'none', 4, 6) + rect(x + w, y + h * .3, 9, h * .4, STEEL, 3, 2)

# ---------------------------------------------------------------- set-up cards
U = 'sci.electricity.switches.L4'
b = rect(110, 190, 580, 240, '#d8b27c', 5, 8) + rect(128, 208, 544, 204, '#e8cfa0', 3, 4)
b += rect(520, 208, 46, 204, STEEL, 3) + rect(590, 208, 46, 204, STEEL, 3)
b += circ(220, 310, 42, '#e9ecf2', 4) + pth('M190,290 q18,-18 40,-6', 'none', 3, 'style="stroke:#9aa0b4"') + pth('M200,330 q22,12 42,-10', 'none', 3, 'style="stroke:#9aa0b4"')
b += txt(220, 400, 'foil ball', 23) + txt(220, 170, 'empty end', 22) + txt(578, 170, 'two foil strips', 22) + arr(578, 180, 578, 200, INK, 3)
put(U, 'setup.a2.1', b + txt(400, 500, 'The ball rests away from the strips.', 22) + title('Put the foil ball in the box'))

U = 'sci.energy.heat-moves.L5'
b = sky('#cfe9fb')
b += ''.join(ln(670 + math.cos(a) * 62, 110 + math.sin(a) * 62, 670 + math.cos(a) * 88, 110 + math.sin(a) * 88, '#f2a516', 7) for a in [k * math.pi / 4 for k in range(8)]) + circ(670, 110, 46, '#ffd84a')
b += ground(500, '#bdb6a8')
b += poly([(90, 440), (90, 360), (210, 340), (270, 270), (500, 270), (580, 345), (700, 365), (710, 440)], '#d7263d', 5)
b += poly([(280, 285), (490, 285), (556, 345), (222, 345)], '#d9f0ff', 4)
b += ln(380, 285, 380, 345, INK, 4) + rect(300, 330, 60, 14, '#4a3a6a', 3, 4) + poly([(300, 330), (292, 300), (318, 300), (330, 330)], '#6a5a9a', 4)
b += rect(420, 330, 60, 14, '#4a3a6a', 3, 4) + poly([(420, 330), (412, 300), (438, 300), (450, 330)], '#6a5a9a', 4)
b += wheel(210, 450, 44) + wheel(590, 450, 44)
b += ''.join(wavy(x, 262, 80) for x in (330, 450)) + ''.join(wavy(x, 250, 70) for x in (390,))
b += arr(560, 170, 500, 230, '#f2a516', 5) + arr(620, 190, 560, 250, '#f2a516', 5)
put(U, 'spot.3', b + txt(400, 560, 'wavy lines: hot air rising from the car', 22) + title('A car parked in the sun'))

U = 'sci.energy.transfers.L5'
b = ''
for i, s in enumerate(('B  A  C', 'C  B  A', 'A  C  B', 'B  C  A')):
    y = 90 + i * 100
    b += rect(150, y, 500, 74, PAPER, 4, 4) + ''.join(txt(250 + k * 150, y + 52, ch, 40, w=800, halo=PAPER) for k, ch in enumerate(s.split('  ')))
b += txt(250, 520, 'best', 22) + txt(550, 520, 'worst', 22) + arr(300, 508, 500, 508, INK, 4)
put(U, 'setup.g1.1', b + title('Each player writes a ranking'))

U = 'sci.forces.flight.L5'
def tilt_card(cx, cy, ang, lab):
    b = f'<g transform="translate({cx} {cy}) rotate({-ang})">' + rect(-90, -5, 180, 10, '#fffdf5', 4, 2) + '</g>'
    b += arr(cx - 150, cy + 60, cx - 90, cy + 60, BLUE, 4)
    b += f'<path d="M{cx-90},{cy+5} L{cx+90},{cy+5}" stroke="#9aa0b4" stroke-width="2" stroke-dasharray="6 6"/>'
    b += txt(cx, cy + 140, lab, 24)
    return b
b = tilt_card(145, 280, 8, 'a little') + tilt_card(400, 280, 28, 'more') + tilt_card(655, 280, 58, 'a lot')
b += txt(400, 480, 'blue arrow: the way you walk', 21, col='#2a6fb3') + txt(400, 520, 'dotted line: the card level', 21, col='#6a6f8a')
put(U, 'setup.a1.1', b + title('Tilt the front edge up'))

U = 'sci.forces.measuring-forces.L3'
b = sky('#fff1d0') + rect(0, 470, 800, 140, '#c9a778', 4)
ang = math.radians(4); ex, ey = 250 * math.cos(ang), 250 * math.sin(ang)
lx, ly, rx_, ry_ = 400 - ex, 129 - ey, 400 + ex, 129 + ey
b += rect(280, 440, 240, 30, BRASS, 4, 8) + rect(385, 140, 30, 300, BRASS, 4, 6)
b += poly([(lx, ly - 9), (rx_, ry_ - 9), (rx_, ry_ + 9), (lx, ly + 9)], BRASS, 4) + circ(400, 129, 24, BRASS, 4) + circ(400, 129, 8, INK, 1)
for px, py in ((lx, ly), (rx_, ry_)):
    b += ln(px, py, px - 50, py + 232, INK, 2.5) + ln(px, py, px + 50, py + 232, INK, 2.5) + pth(f'M{px-70},{py+232} q70,60 140,0 z', BRASS, 4)
b += ''.join(circ(rx_ - 20 + k * 22, ry_ + 218, 8, '#e9c050', 3) for k in range(3))
b += rect(560, 480, 28, 16, '#e9c050', 3, 3) + rect(594, 480, 22, 12, '#e9c050', 3, 3) + circ(636, 487, 8, '#e9c050', 3)
b += txt(lx, ly + 300, 'empty pan', 21) + txt(rx_, ry_ + 300, 'pan with weights', 21) + txt(600, 535, 'spare tiny weights', 20, halo='#c9a778')
put(U, 'spot.6', b + title('A small brass balance'))

U = 'sci.frontiers.gene-editing.L4'
b = ''
for r in range(2):
    for c in range(5):
        x = 60 + c * 140; y = 130 + r * 150
        rot = (-4, 3, -2, 5, -3)[c] * (1 if r == 0 else -1)
        b += f'<g transform="rotate({rot} {x+55} {y+40})">' + rect(x, y, 110, 80, PAPER, 4, 3) + ''.join(pth(f'M{x+14},{y+22+k*18} q10,-8 20,0 t20,0 t20,0 t{10 - 4 * k},0', 'none', 2.6, 'style="stroke:#4a5a8a"') for k in range(3)) + '</g>'
b += pencil(560, 500, -20, 100)
put(U, 'setup.a1.0', b + txt(250, 520, 'ten small slips', 24) + title('Write the ten slips'))

U = 'sci.genetics.reading-genomes.L4'
fing = rect(-40, 0, 80, 300, SKIN, 4, 40)
b = f'<g transform="translate(330 250)">' + fing + circ(0, 40, 24, '#8a7a72', 0, 'opacity=".55"') + pth('M-14,40 q14,-14 28,0 M-18,52 q18,-20 36,0 M-8,34 q8,-8 16,0', 'none', 2, 'style="stroke:#5a4a44"') + '</g>'
b += poly([(285, 200), (385, 200), (385, 330), (285, 330)], 'rgba(200,230,255,.55)', 3, 'opacity=".9"')
b += pth('M385,215 q60,-60 130,-70 q40,-6 40,20 q0,26 -50,40 q-60,18 -120,6', 'rgba(200,230,255,.6)', 4)
b += txt(590, 185, 'clear tape', 23, a='start') + callout(580, 190, 520, 170) + txt(215, 210, 'fingertip', 23, a='end') + callout(222, 205, 290, 240)
b += arr(470, 330, 540, 380, INK, 4) + txt(560, 410, 'peel slowly', 22, a='start')
put(U, 'setup.a2.1', b + title('Peel the tape off gently'))
U = 'sci.light.refraction.L3'
b = sky('#f7b36a', 330) + '<rect y="120" width="800" height="210" fill="#f9c98a"/><rect y="220" width="800" height="110" fill="#fbd9a8"/>'
b += '<defs><clipPath id="up"><rect x="0" y="0" width="800" height="330"/></clipPath></defs>'
b += '<g clip-path="url(#up)">' + elp(400, 330, 118, 78, '#f26a1b', 4) + '</g>'
b += '<rect y="330" width="800" height="270" fill="#4a86b8"/>' + ''.join(ln(400 - w, y, 400 + w, y, '#f7a55a', 6) for y, w in ((345, 90), (365, 70), (390, 52), (420, 36), (455, 24)))
b += ln(0, 330, 800, 330, INK, 4) + txt(400, 520, 'near the sea line the Sun looks flattened', 22, halo='#4a86b8', col='#fff') + txt(670, 300, 'sea line', 21, halo='#fbd9a8')
put(U, 'spot.7', b + title('The Sun touching the sea'))

U = 'sci.mind.brain-habits.L5'
b = notebook(90, 70, 620, 450)
t, cs = table_grid(120, 150, [190, 190, 190], 70, 4, head_fill='#dfe9f7')
b += txt(400, 125, 'Habit: which shoe goes on first', 24, w=800, halo=PAPER) + t
for i, h in enumerate(('Cue', 'Action', 'Reward')): b += txt(cs[i], 195, h, 24, w=800, halo='#dfe9f7')
b += txt(cs[0], 270, 'sit on the step', 20, halo=W) + txt(cs[1], 270, 'left shoe first', 20, halo=W) + txt(cs[2], 270, 'ready to go', 20, halo=W)
b += pencil(600, 500, -25, 90)
put(U, 'setup.p1.1', b + title('A page for one habit'))

U = 'sci.motion.newtons-laws.L5'
b = sky('#1f2a5c') + ''.join(star(x, y, r) for x, y, r in ((90, 90, 3), (200, 160, 2), (330, 70, 3), (640, 90, 3), (720, 200, 2), (560, 160, 2), (120, 300, 2), (700, 330, 3)))
b += rect(0, 540, 800, 70, '#6a5a4a', 4)
b += pth('M372,400 q-30,60 -10,110 q18,40 38,60 q20,-20 38,-60 q20,-50 -10,-110 z', '#ffc23a', 4) + pth('M385,400 q-12,50 15,100 q27,-50 15,-100 z', '#fff0a0', 0)
b += poly([(400, 80), (440, 150), (440, 380), (360, 380), (360, 150)], '#f4f4f8', 4) + circ(400, 220, 20, BLUE, 4)
b += poly([(360, 300), (310, 400), (360, 380)], RED, 4) + poly([(440, 300), (490, 400), (440, 380)], RED, 4) + poly([(380, 380), (420, 380), (428, 400), (372, 400)], STEEL, 4)
b += arr(250, 470, 250, 535, '#ffffff', 6) + txt(250, 450, 'gas pushed down', 22, col='#fff', halo='#1f2a5c') + arr(580, 360, 580, 280, '#ffffff', 6) + txt(580, 395, 'rocket pushed up', 22, col='#fff', halo='#1f2a5c')
put(U, 'spot.5', b + txt(400, 40, 'A rocket lifting off', 30, col='#fff', halo='#1f2a5c', w=800))

U = 'sci.order-chaos.zero-sum.L4'
b = notebook(80, 90, 640, 400)
t, cs = table_grid(110, 130, [160, 150, 150, 120], 70, 4, head_fill='#dfe9f7')
b += t + ''.join(txt(cs[i], 175, h, 21, w=800, halo='#dfe9f7') for i, h in enumerate(('Plan', 'Turns', 'Minutes', 'Total')))
b += txt(cs[0], 245, 'Plan A', 22, halo=W) + txt(cs[0], 315, 'Plan B', 22, halo=W) + ''.join(txt(cs[3], y, '...', 28, halo=W) for y in (245, 315))
b += pencil(620, 520, -30, 80)
put(U, 'setup.ch1.2', b + txt(400, 555, 'fill in each plan, then compare the totals', 20) + title('Compare two plans'))

U = 'sci.seeds-and-life-cycles.pollination.L4'
b = rect(100, 90, 600, 400, W, 4, 6) + ln(160, 130, 160, 440, INK, 4) + ln(160, 440, 660, 440, INK, 4)
for i, (h, col) in enumerate(((280, '#e8b030'), (170, '#6aa84f'), (100, '#d96aa0'), (50, '#9aa0b4'))):
    x = 200 + i * 112; b += rect(x, 440 - h, 80, h, col, 4) + txt(x + 40, 478, 'AWP?'[i], 30, w=800, halo=W)
b += txt(130, 280, 'foods', 22).replace('<text', '<text transform="rotate(-90 130 280)"') + txt(400, 120, 'one bar for each group of foods', 20, halo=W)
put(U, 'setup.p1.2', b + title('Draw a bar for each group'))

U = 'sci.sky.moon-phases.L3'
b = sky(NIGHT) + ''.join(star(x, y, r) for x, y, r in ((80, 70, 3), (190, 140, 2), (300, 90, 3), (420, 120, 2), (520, 90, 3), (640, 150, 2), (720, 100, 3), (150, 250, 2), (610, 270, 2), (350, 230, 3), (470, 250, 2), (260, 190, 2)))
b += rect(0, 400, 800, 200, '#3a3f66', 4) + rect(0, 380, 800, 24, '#5a5f8a', 4)
for x in range(30, 800, 70): b += rect(x, 404, 14, 130, '#5a5f8a', 4)
for i, x in enumerate((140, 400, 660)):
    b += f'<radialGradient id="g{i}"><stop offset="0" stop-color="#ffb830" stop-opacity=".55"/><stop offset="1" stop-color="#ffb830" stop-opacity="0"/></radialGradient>' + circ(x, 335, 70, f'url(#g{i})', 0)
    b += pth(f'M{x-42},372 q42,34 84,0 z', '#c0584a', 4) + pth(f'M{x},352 q-20,-18 0,-54 q20,36 0,54', '#ffb830', 3)
put(U, 'spot.2', b + txt(400, 40, 'Diyas on a rail, no Moon in the sky', 28, col='#fff', halo=NIGHT, w=800))

U = 'sci.sky.sun-moon-stars.L4'
b = sky('#bfdcf2') + rect(0, 330, 800, 270, '#d8cdb0', 4)
b += '<path d="M520,72 A58,58 0 0 0 520,188Z" fill="#fffdf2" stroke="#1f2440" stroke-width="3" stroke-linejoin="round"/><path d="M520,72 A58,58 0 0 1 520,188" fill="none" stroke="#9aa0b4" stroke-width="2" stroke-dasharray="4 5"/>'
b += rect(150, 230, 70, 270, '#c0584a', 4) + rect(580, 230, 70, 270, '#c0584a', 4) + rect(135, 215, 100, 24, '#a04438', 4) + rect(565, 215, 100, 24, '#a04438', 4)
b += rect(220, 300, 360, 14, STEEL, 4) + rect(220, 460, 360, 14, STEEL, 4) + ''.join(ln(x, 314, x, 460, INK, 5) for x in range(240, 580, 40))
b += rect(0, 500, 800, 100, '#c9a778', 4)
put(U, 'spot.2', b + txt(400, 560, 'a pale half Moon above the school gate', 22, halo='#c9a778') + title('A morning Moon'))

U = 'sci.sound.sources-of-sound.L3'
b = rect(60, 380, 680, 34, '#b8bdc8', 4, 17) + circ(60, 397, 17, '#9aa0b4', 4)
b += pth('M270,380 q0,-130 130,-130 q130,0 130,130z', '#c9ced9', 5) + pth('M300,360 q10,-80 80,-92', 'none', 4, 'style="stroke:#fff"') + ln(255, 380, 545, 380, INK, 5)
b += rect(380, 232, 40, 20, STEEL, 4, 4)
b += poly([(520, 380), (610, 330), (630, 346), (545, 392)], '#6a6f8a', 4) + circ(612, 336, 10, '#6a6f8a', 4)
b += '<g transform="translate(650 270) rotate(25)">' + rect(-22, -4, 44, 110, SKIN, 3.5, 22) + pth('M-12,10 q10,-10 24,0', 'none', 2) + '</g>'
b += pth('M240,250 q-26,-14 -20,-44', 'none', 5, 'style="stroke:#4aa3df"') + pth('M215,265 q-44,-24 -34,-74', 'none', 5, 'style="stroke:#4aa3df"') + pth('M560,250 q26,-14 20,-44', 'none', 5, 'style="stroke:#4aa3df"') + pth('M585,265 q44,-24 34,-74', 'none', 5, 'style="stroke:#4aa3df"')
b += txt(400, 215, 'bell', 22) + txt(160, 450, 'handlebar', 21) + txt(690, 450, 'thumb flicks the lever', 21, a='end') + txt(400, 520, 'blue curves: the humming bell', 21, col='#2a6fb3')
put(U, 'spot.5', b + title('A cycle bell, close up'))


U = 'sci.weather.ice-ages.L5'
b = sky('#cfe9fb') + rect(0, 330, 800, 270, '#9a9486', 4)
layers = (('#3f2a1a', 60), ('#8a5a3a', 46), ('#c9a06a', 40), ('#a8a090', 36), ('#d8c08a', 44), ('#7a4a2a', 36))
y = 150
b += f'<path d="M180,{y} L620,{y} L700,330 L100,330Z" fill="#6aa84f" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' if False else ''
b += rect(120, 130, 560, 380, '#8a5a3a', 5)
yy = 150
b += rect(120, 130, 560, 20, '#6aa84f', 5)
for i, (col, h) in enumerate(layers):
    b += f'<path d="M122,{yy} q140,{(-1)**i*14} 276,0 t276,0 v{h} q-140,{(-1)**i*-10} -276,0 t-276,0z" fill="{col}" stroke="{INK}" stroke-width="3"/>'; yy += h
b += rect(120, 440, 560, 70, '#d8c08a', 5)
b += rect(0, 510, 800, 90, '#6a6f7a', 4) + ''.join(rect(x, 548, 70, 10, W, 0) for x in range(30, 800, 140))
b += txt(400, 585, 'road', 20, col='#fff', halo='#6a6f7a') + txt(12, 250, 'layers', 21, a='start') + txt(12, 276, 'of soil', 21, a='start') + arr(80, 292, 150, 320, INK, 3)
put(U, 'spot.1', b + title('A roadside cutting: layers of soil'))

U = 'sci.changes.kitchen-science.L5'
b = sky('#ead7b5') + circ(400, 320, 230, '#4a4a55', 5) + circ(400, 320, 214, '#6a6a78', 0)
b += f'<defs><radialGradient id="d"><stop offset="0" stop-color="#f4e0a8"/><stop offset=".62" stop-color="#ecc77a"/><stop offset=".9" stop-color="#c8823a"/><stop offset="1" stop-color="#9a5a22"/></radialGradient></defs>' + circ(400, 320, 190, 'url(#d)', 4)
for a, r in ((20, 140), (70, 120), (130, 150), (200, 135), (250, 150), (310, 125), (340, 150)):
    b += circ(400 + r * math.cos(math.radians(a)), 320 + r * math.sin(math.radians(a)), 9, '#c8823a', 0, 'opacity=".55"')
b += txt(400, 585, 'golden-brown edges, paler middle', 22, halo='#ead7b5') + txt(400, 322, 'pale centre', 21, halo='#f4e0a8')
put(U, 'spot.4', b + title('A dosa on the tava'))

U = 'sci.chemistry.reaction-energy.L4'
b = rect(0, 440, 800, 160, '#c9a778', 4)
b += poly([(280, 300), (520, 300), (500, 440), (300, 440)], STEEL, 5) + elp(400, 300, 120, 20, '#e6e9f0', 5) + elp(400, 303, 108, 14, '#8a92a8', 2)
b += poly([(358, 250), (442, 250), (448, 330), (352, 330)], '#d8f0fb', 4) + '<rect x="364" y="256" width="14" height="60" fill="#fff" opacity=".7"/>'
b += pth('M300,360 l200,0', 'none', 3, 'style="stroke:#fff;opacity:.7"')
b += txt(400, 500, 'one plain ice cube in an open steel cup', 22, halo='#c9a778') + txt(400, 540, 'no wrapper: this is the comparison', 21, halo='#c9a778')
put(U, 'setup.ch1.0', b + title('The plain ice cube'))

def bottles(n, y0, col='#7a4a1a', labels=True):
    b = ''
    for i in range(n):
        x = 90 + i * (620 / (n - 1)) if n > 1 else 400
        b += rect(x - 30, y0 - 100, 60, 100, col, 4, 8) + rect(x - 14, y0 - 130, 28, 30, col, 4, 3) + rect(x - 18, y0 - 144, 36, 16, '#f4f4f8', 4, 4)
        b += rect(x - 24, y0 - 78, 48, 40, '#fffdf5', 3, 2) + ln(x - 16, y0 - 64, x + 16, y0 - 64, '#9aa0b4', 2.5) + ln(x - 16, y0 - 52, x + 10, y0 - 52, '#9aa0b4', 2.5) + ln(x - 20, y0 - 90, x - 20, y0 - 20, '#fff', 3).replace('stroke-linecap="round"', 'opacity=".4"')
    return b
U = 'sci.chemistry.reaction-speed.L5'
b = sky('#f2e6cf') + rect(40, 410, 720, 20, '#a8793a', 5) + rect(40, 250, 720, 20, '#a8793a', 5) + bottles(6, 250, '#8a4f1c') + bottles(6, 410, '#8a4f1c')
put(U, 'spot.5', b + txt(400, 490, 'small brown bottles in a row on a shelf', 22) + title('A shelf of medicine bottles'))

U = 'sci.light.transparent-opaque.L3'
b = sky('#f2e6cf') + rect(60, 360, 680, 22, '#a8793a', 5) + bottles(5, 360, '#8a4f1c')
b += f'<g opacity=".75">' + ''.join(rect(90 + i * 155 - 22, 400 - 40 - 0, 0, 0, 'none', 0) for i in range(0)) + '</g>'
b += txt(400, 450, 'brown glass lets some light through, not a clear view', 21) + txt(400, 485, 'you cannot see what is inside', 21)
put(U, 'spot.3', b + title('Brown glass bottles on a shelf'))

U = 'sci.day-night-seasons.time-zones.L5'
b = rect(130, 70, 540, 440, PAPER, 5, 6)
rows = (('Ujjain', 4, 4), ('Greenwich', 3, 6), ('Paris', 2, 3), ('Our town', 1, 1))
b += txt(400, 118, 'Our vote', 28, w=800, halo=PAPER) + ln(160, 135, 640, 135, INK, 3)
for i, (n, c, _) in enumerate(rows):
    y = 190 + i * 88
    b += txt(170, y + 10, n, 25, a='start', halo=PAPER)
    x0 = 360
    for k in range(c):
        if k == 4: break
        b += ln(x0 + k * 28, y - 22, x0 + k * 28, y + 22, '#2a4a9a', 6)
    if c >= 5: b += ln(x0 - 10, y + 18, x0 + 100, y - 18, '#2a4a9a', 6)
b += txt(400, 555, 'one mark for each vote (example)', 21)
put(U, 'setup.a4.2', b + title('Vote and count'))

U = 'sci.electricity.current-and-resistance.L5'
b = rect(110, 180, 580, 230, '#2b2f45', 5, 14) + rect(130, 200, 540, 190, '#3a3f58', 3, 8)
for i in range(3):
    x = 160 + i * 170
    b += rect(x, 245, 120, 100, '#3a6fc4', 4, 14) + rect(x + 30, 245, 60, 100, '#f2d24a', 0) + rect(x, 245, 120, 100, 'none', 4, 14) + rect(x + 120, 280, 14, 30, STEEL, 3, 3)
    b += txt(x + 105, 232, '+', 30, col='#fff', w=800, halo='#3a3f58') + txt(x + 15, 232, '-', 36, col='#fff', w=800, halo='#3a3f58')
b += txt(400, 140, '3 cells in a row, all facing the same way', 22) + txt(400, 470, 'a battery box inside a toy', 22) + txt(400, 505, 'plus end of one cell touches the minus end of the next', 20)
put(U, 'setup.a2.2', b + title('Count the cells'))

U = 'sci.electricity.storing-charge.L5'
b = sky('#141a3a') + '<radialGradient id="gl"><stop offset="0" stop-color="#ff6a5a" stop-opacity=".85"/><stop offset="1" stop-color="#ff6a5a" stop-opacity="0"/></radialGradient>' + circ(250, 300, 190, 'url(#gl)', 0)
b += rect(0, 470, 800, 130, '#2a2f55', 4)
b += rect(222, 350, 56, 120, '#e8e8f0', 0) if False else ''
b += pth('M225,430 v-110 a25,25 0 0 1 50,0 v110z', '#ff5a4a', 4) + rect(215, 430, 70, 12, '#e8c0b8', 4, 3) + ln(240, 442, 240, 500, STEEL, 5) + ln(260, 442, 260, 500, STEEL, 5)
b += ''.join(ln(250 + math.cos(a) * 60, 310 + math.sin(a) * 60, 250 + math.cos(a) * 85, 310 + math.sin(a) * 85, '#ffb0a0', 5) for a in [k * math.pi / 5 + math.pi for k in range(6)])
b += txt(250, 540, 'LED glowing', 23, col='#fff', halo='#2a2f55')
b += '<g transform="translate(560 0)">' + rect(-9, 250, 18, 14, STEEL, 3) + circ(0, 340, 80, W, 4) + ''.join(ln(math.sin(k * math.pi / 6) * 62, 340 - math.cos(k * math.pi / 6) * 62, math.sin(k * math.pi / 6) * 72, 340 - math.cos(k * math.pi / 6) * 72, INK, 3) for k in range(12)) + ln(0, 340, 36, 306, RED, 5) + circ(0, 340, 6, INK, 1) + '</g>'
b += txt(560, 460, 'stopwatch', 23, col='#fff', halo='#2a2f55')
put(U, 'setup.p1.1', b + txt(400, 40, 'Time the glow in a dim room', 30, col='#fff', halo='#141a3a', w=800))

U = 'sci.evolution.inheritance.L5'
b = ground(430, '#e6e9f0') + circ(400, 470, 230, '#c9ced9', 5) if False else ''
b = sky('#efe6d2') + elp(400, 410, 330, 100, STEEL, 5) + elp(400, 400, 290, 78, '#e6e9f0', 3)
for i, (x, y, r) in enumerate(((250, 380, -20), (330, 360, -8), (420, 360, 5), (500, 375, 15), (570, 395, 25), (300, 415, 10), (440, 410, -12))):
    b += f'<g transform="translate({x} {y}) rotate({r})">' + pth('M0,-40 q26,10 24,46 q-2,18 -24,22 q-22,-4 -24,-22 q-2,-36 24,-46z', '#f6efe0', 4) + pth('M-2,-30 q-10,28 -4,50', 'none', 2, 'style="stroke:#d8c8a8"') + pth('M0,-40 q2,-12 -2,-18', 'none', 4) + '</g>'
b += elp(390, 200, 70, 58, '#f6efe0', 4) + pth('M390,142 q-6,-34 8,-50', 'none', 5) + ''.join(pth(f'M{390+dx},148 q{dx*.5},60 0,110', 'none', 2.5, 'style="stroke:#d8c8a8"') for dx in (-34, -12, 12, 34))
b += txt(400, 565, 'a garlic bulb split into cloves', 23) + txt(400, 592, 'on a steel plate', 23) + txt(490, 215, 'whole bulb', 21, a='start') + txt(250, 292, 'cloves', 21)
put(U, 'spot.1', b + title('Garlic: bulb and cloves'))

U = 'sci.food.healthy-food.L2'
b = sky('#f4ead4') + elp(400, 400, 290, 100, '#e8e2d4', 5) + elp(400, 380, 270, 86, '#6a9a3a', 4) + elp(400, 376, 250, 74, '#7bb04a', 2)
b += ''.join(circ(x, y, 7, '#4f8a2a', 0, 'opacity=".5"') for x, y in ((250, 380), (310, 410), (480, 405), (540, 375), (340, 350), (460, 350)))
b += circ(400, 315, 92, '#7a5a42', 5) + circ(400, 313, 82, '#8a6a52', 0) + pth('M345,290 q25,-24 60,-18', 'none', 4, 'style="stroke:#b09478"')
b += txt(400, 190, 'ragi ball', 26) + arr(400, 200, 400, 235, INK, 3) + txt(400, 545, 'a round ragi ball in a bowl of green curry', 22)
put(U, 'spot.2', b + title('Ragi mudde with curry'))

U = 'sci.forces.changing-motion.L3'
b = sky('#f4ead4') + elp(400, 400, 330, 120, '#c9a778', 5) + elp(400, 390, 300, 102, '#d8b888', 2)
b += elp(400, 392, 210, 66, '#f2deb0', 4) + pth('M260,392 q140,-30 280,0', 'none', 2, 'style="stroke:#d8c08a"')
b += rect(250, 336, 300, 34, '#a8793a', 4, 17) + rect(220, 344, 40, 18, '#8a5a3a', 4, 6) + rect(540, 344, 40, 18, '#8a5a3a', 4, 6)
b += arr(250, 250, 380, 250, INK, 5) + txt(400, 210, 'roll it forward', 24)
b += txt(400, 540, 'the pin rolls, the dough is flattened', 22) if False else txt(400, 545, 'a rolling pin and a round chapati on a board', 22)
put(U, 'spot.0', b + title('Rolling a chapati'))

U = 'sci.forces.direction-and-size.L5'
b = ''
for x, lab in ((220, 'Arrow'), (580, 'Plain number')):
    for k in range(5): b += rect(x - 80, 420 - k * 12, 160, 100, W, 4, 6) if False else ''
    for k in range(5): b += rect(x - 80 + (k % 2) * 4, 430 - k * 14, 160, 96, PAPER, 4, 6)
    b += txt(x, 565, lab, 26, w=800)
    b += poly([(x - 20, 300), (x + 60, 296), (x + 64, 360), (x - 14, 366)], '#ffe066', 3) + txt(x + 22, 346, '?', 40, w=800, halo='#ffe066')
b += txt(220, 270, 'tricky card', 21) + txt(580, 270, 'tricky card', 21)
put(U, 'setup.a4.2', b + txt(400, 150, 'one card you are not sure about, in each pile', 22) + title('One tricky card from each pile'))

U = 'sci.forces.flight.L3'
b = sky('#cfe9fb') + rect(0, 440, 800, 160, '#b8b3a8', 4) + ''.join(ln(x, 440, x, 600, '#8a867c', 3) for x in (200, 400, 600)) + ln(0, 520, 800, 520, '#8a867c', 3)
b += '<g transform="translate(400 240) rotate(-20)">' + pth('M0,0 q50,-40 130,-34 q30,8 20,40 q-60,40 -150,0 q-2,-4 0,-6z', '#c9a06a', 4) + pth('M-8,2 q70,-18 140,-18', 'none', 2, 'style="stroke:#8a5a3a"') + circ(-14, 4, 15, '#8a5a3a', 4) + '</g>'
b += pth('M270,200 q-80,60 -10,120', 'none', 5, 'style="stroke:#4aa3df"') + arr(262, 316, 280, 330, '#4aa3df', 4) if False else ''
b += pth('M250,170 q-60,70 20,150', 'none', 5, 'style="stroke:#4aa3df"') + pth('M570,170 q60,70 -20,150', 'none', 5, 'style="stroke:#4aa3df"')
b += txt(400, 390, 'one wing, one heavy end: it spins as it falls', 22) + txt(400, 540, 'pavement', 22, halo='#b8b3a8')
put(U, 'spot.2', b + title('A mahogany seed, spinning down'))

U = 'sci.forces.stretching-springs.L5'
b = rect(150, 90, 500, 24, '#a8793a', 4, 8) + rect(120, 60, 30, 80, '#8a5a3a', 4, 6) + rect(650, 60, 30, 80, '#8a5a3a', 4, 6)
for x in (250, 330, 410, 490, 570)[:4]:
    xx = x + 20
    b += pth(f'M{xx-14},114 q-10,90 0,170 M{xx+14},114 q10,90 0,170', 'none', 5, 'style="stroke:#d7263d"')
b += pth('M240,290 L560,290', 'none', 0)
b += rect(250, 284, 300, 8, '#8a5a3a', 3) if False else ''
b += pth('M255,282 L545,282 L520,420 Q400,440 280,420 Z', '#e6e9f0', 4) + elp(400, 282, 145, 14, '#d8dbe6', 4)
b += pth('M280,300 q120,-20 240,0 q-20,40 -120,44 q-100,-4 -120,-44z', '#d98a3a', 0) + ''.join(elp(x, y, 8, 5, '#c8602a', 1.5, r) for x, y, r in ((300, 296, 20), (340, 302, 100), (380, 294, 60), (420, 300, 10), (460, 296, 120), (500, 300, 40), (360, 316, 80), (440, 318, 30), (320, 322, 150), (480, 320, 70)))
b += txt(400, 480, 'four bands side by side, holding a cup of lentils', 22) + txt(400, 515, 'the cup hangs over a soft place', 21)
put(U, 'setup.ch1.1', b + title('Test a bundle of bands'))

U = 'sci.frontiers.medicine-of-tomorrow.L4'
cols = ('#d7263d', '#2a6fd0', '#2a9d5c', '#f6c744')
seq = (0, 1, 2, 3, 3, 2, 1, 0, 1, 1, 2, 0, 2, 3, 0, 1, 2, 2, 3, 1, 0, 0, 3, 2, 1, 3, 1, 0, 2, 2, 0, 3, 3, 0, 1, 2)
b = ''
for i in range(12):
    x = 70 + (i % 4) * 170; y = 90 + (i // 4) * 150
    b += rect(x, y, 140, 110, PAPER, 4, 6) + ''.join(circ(x + 30 + k * 40, y + 55, 14, cols[seq[i * 3 + k]], 3) for k in range(3))
put(U, 'setup.a1.0', b + txt(400, 570, 'twelve cards, three coloured dots on each', 22) + title('Make 12 cards'))

U = 'sci.genetics.reading-genomes.L4'
b = rect(130, 230, 540, 220, '#ffd84a', 5, 16) + rect(130, 230, 540, 40, '#1f2440', 0) if False else ''
b = rect(120, 220, 560, 230, '#f4c430', 5, 16) + rect(150, 250, 500, 170, '#e0a820', 0, 8)
b += rect(190, 262, 420, 120, '#fffdf5', 4, 6) + txt(400, 345, 'AB 12 CD 3456', 56, w=800, halo='#fffdf5') + circ(160, 340, 9, STEEL, 3) + circ(640, 340, 9, STEEL, 3)
b += txt(400, 160, 'letters and digits in a fixed pattern', 24) + txt(400, 505, 'made-up number, not a real plate', 20) + txt(400, 540, 'two plates are never meant to match', 21) if False else txt(400, 160, 'letters and digits in a fixed pattern', 24) + txt(400, 510, 'a made-up number for this picture', 21)
put(U, 'spot.2', b + title("A scooter's number plate"))

b = rect(250, 70, 300, 480, W, 4, 8)
for i, n in enumerate(('1', '2', '4', '8', '16', '32', '64', '128', '256', '512', '1,024')):
    y = 108 + i * 40
    b += txt(450, y + 10, n, 26, a='end', halo=W, w=700 if i < 10 else 800)
    if i < 10: b += txt(300, y + 10, f'{i}', 18, col='#9aa0b4', halo=W)
b += f'<ellipse cx="420" cy="{108 + 10 * 40 + 2}" rx="90" ry="28" fill="none" stroke="{RED}" stroke-width="5"/>' + arr(650, 500, 560, 542, INK, 4) + txt(650, 490, 'round 10', 22) + txt(300, 530, '10', 18, col='#9aa0b4', halo=W)
put(U, 'setup.a3.1', b + title('Doubling ten times'))

U = 'sci.genetics.reading-genomes.L4'
b = rect(140, 220, 520, 130, PAPER, 5, 4) + ''.join(rect(225 + i * 130, 245, 90, 80, c, 5, 4) for i, c in enumerate(('#d7263d', '#f6c744', '#2a6fd0')))
b += txt(400, 190, 'a paper strip with three boxes', 22) + txt(400, 410, 'each box takes one of 5 colours', 22) + pencil(360, 500, -15, 100)
put(U, 'setup.ch1.0', b + title('One tag: three boxes in a row'))

U = 'sci.water.saving-water.L5'
b = elp(400, 330, 280, 160, '#f4f4f8', 5) + elp(400, 330, 220, 118, '#e6e9f0', 3)
import random
for i in range(10):
    b += bean(260 + (i % 5) * 70 + (14 if (i // 5) else -6), 290 + (i // 5) * 80 + (-9, 7, -4, 10, 2)[i % 5], (20, 100, 160, 60, 130)[i % 5])
b += txt(400, 540, 'ten beans on a plate: ten buckets of water for the day', 22)
put(U, 'setup.a4.1', b + title('Ten beans on the plate'))

b = ''
for i, lab in enumerate('ABCD'):
    x = 70 + i * 170
    b += rect(x, 220, 150, 180, '#bfe3f5', 4, 10) + txt(x + 75, 262, f'Tank {lab}', 26, w=800, halo='#bfe3f5') + bean(x + 50, 340, 20) + bean(x + 100, 330, 100)
b += txt(400, 160, 'four paper mats, from the top of the slope', 22) + txt(400, 450, 'two beans on each', 22) + arr(130, 480, 650, 480, INK, 4) + txt(400, 520, 'overflow runs on to the next tank', 21)
put(U, 'setup.g1.0', b + title('Lay out the tank mats'))


U = 'sci.light.what-is-light.L3'
b = sky(NIGHT) + ''.join(star(x, y, r) for x, y, r in ((90, 70, 3), (200, 130, 2), (330, 60, 3), (700, 80, 2), (640, 170, 3), (120, 220, 2), (500, 90, 2)))
b += rect(0, 470, 800, 130, '#2a4a8a', 4) + ''.join(ln(x, y, x + w, y, '#4a6aaa', 4) for x, y, w in ((60, 500, 120), (300, 520, 140), (560, 495, 130), (200, 560, 100), (480, 570, 140)))
b += rect(0, 440, 280, 40, '#3a3f56', 5)
b += poly([(120, 440), (140, 220), (200, 220), (220, 440)], '#f4f4f8', 5) + poly([(128, 380), (212, 380), (216, 410), (124, 410)], '#d7263d', 0) + poly([(133, 300), (207, 300), (211, 330), (129, 330)], '#d7263d', 0)
b += poly([(120, 440), (140, 220), (200, 220), (220, 440)], 'none', 5) + rect(130, 180, 80, 40, '#2b2f45', 4) + rect(143, 140, 54, 42, '#fff2a0', 4) + poly([(133, 140), (207, 140), (170, 106)], '#d7263d', 5)
b += '<defs><linearGradient id="bm" x1="0" x2="1"><stop offset="0" stop-color="#fff2a0" stop-opacity=".85"/><stop offset="1" stop-color="#fff2a0" stop-opacity="0"/></linearGradient></defs>' + '<polygon points="200,160 780,100 780,260" fill="url(#bm)"/>'
put(U, 'spot.5', b + txt(400, 40, 'A lighthouse beam over the sea at night', 28, col='#fff', halo=NIGHT, w=800))

U = 'sci.health.how-diseases-spread.L5'
b = sky('#cfe9fb') + rect(0, 440, 800, 160, '#b8aa8a', 5)
b += elp(260, 470, 190, 52, '#2b2f45', 5) + elp(260, 462, 120, 28, '#7fb7e6', 4) + pth('M70,470 v-36 q0,-20 40,-30 q150,-40 300,0 q40,10 40,30 v36', '#2b2f45', 5)
b += elp(260, 428, 120, 26, '#7fb7e6', 4) + elp(260, 400, 170, 40, '#2b2f45', 4, 0, 'opacity="0"')
b += f'<g transform="translate(580 420) rotate(-70)">' + poly([(-60, 0), (60, 0), (50, 130), (-50, 130)], '#d7263d', 5).replace('rotate', '') + elp(0, 0, 60, 14, '#f0d0c8', 4) + elp(0, 0, 50, 9, '#7fb7e6', 2) + '</g>'
b += pth('M630,370 q-18,12 -12,38', 'none', 5, 'style="stroke:#7fb7e6"')
b += txt(260, 330, 'an old tyre holding water', 22, halo='#cfe9fb') + txt(640, 560, 'a tilted bucket', 22, halo='#b8aa8a')
put(U, 'spot.1', b + title('Water standing in an old tyre'))


U = 'sci.light.invisible-light.L5'
b = sky('#cfe9fb') + rect(100, 440, 600, 160, '#d8cdb0', 5) + poly([(80, 440), (720, 440), (680, 390), (120, 390)], '#c0584a', 5)
b += ''.join(ln(x, 390, x + 8, 440, '#a04438', 3) for x in range(160, 680, 60))
b += rect(240, 510, 90, 90, '#8a5a3a', 4) + rect(450, 480, 120, 60, '#bfe3f5', 4) + dish(500, 270, 1.5, -40)
b += txt(250, 240, 'dish on the roof,', 22) + txt(250, 268, 'facing the sky', 22) + txt(610, 585, 'roof of a house', 21, halo='#d8cdb0')
put(U, 'spot.0', b + title('A satellite dish on a roof'))

U = 'sci.light.what-is-light.L3'
b = sky('#cfe9fb') + rect(120, 60, 560, 520, '#e8c9a0', 5)
for r in range(4):
    for c in range(3):
        x = 150 + c * 180; y = 90 + r * 125
        b += rect(x, y, 150, 55, '#bfe3f5', 4) + rect(x - 8, y + 55, 166, 40, '#b8aa90', 4) + ''.join(ln(x - 8 + k * 24, y + 55, x - 8 + k * 24, y + 95, INK, 3) for k in range(1, 7))
b += dish(230, 151, .42, -40) + dish(590, 276, .42, -40) + dish(410, 526, .42, -40)
put(U, 'spot.3', b + txt(400, 40, 'Dish antennas on balconies', 30, w=800, halo='#cfe9fb'))

U = 'sci.body.growing-old.L3'
b = sky('#cfe9fb') + rect(0, 470, 800, 130, '#c9a778', 4)
for i in range(4): b += rect(40 + i * 70, 470 - (i + 1) * 45, 300 - i * 70 + 70, 45, '#d8d2c4', 4)
b += rect(320, 290, 140, 180, '#d8d2c4', 4) + poly([(460, 290), (460, 470), (740, 470)], '#e0dccf', 5)
b += ln(470, 245, 735, 405, INK, 11) + ln(470, 245, 735, 405, STEEL, 6) + ''.join(ln(x, 245 + (x - 470) * 160 / 265, x, 470 - (740 - x) * 180 / 280 * 0.0 + (470 - 245 - (x - 470) * 160 / 265) * 0 + 440 if False else 245 + (x - 470) * 160 / 265 + 0, INK, 0) for x in ())
for x in (480, 560, 640, 720):
    ys = 245 + (x - 470) * 160 / 265; yg = 470 - (740 - x) * 180 / 270 * 0
    b += ln(x, ys + 4, x, 290 + (x - 460) * 180 / 280, STEEL, 6)
b += txt(190, 545, 'steps', 24, halo='#c9a778') + txt(600, 545, 'ramp with a steel handrail', 22, halo='#c9a778')
put(U, 'spot.3', b + title('Steps and a ramp with a handrail'))


U = 'sci.plants.plant-parts.L3'
b = sky('#cfe9fb') + rect(0, 380, 800, 220, '#8a5a3a', 5) + rect(0, 380, 800, 14, '#6aa84f', 4)
b += ''.join(circ(x, y, 5, '#6a4224', 0) for x, y in ((90, 450), (200, 520), (310, 470), (500, 530), (610, 460), (700, 520), (150, 570), (650, 575)))
b += rect(385, 90, 30, 300, '#7bb04a', 5, 6) + ''.join(ln(385, y, 415, y, '#4f8a2a', 4) for y in (150, 220, 290, 350))
for (y, d) in ((120, -1), (200, 1), (275, -1)):
    b += pth(f'M{400+d*14},{y} q{d*110},-60 {d*200},{y*0+40} q{-d*80},-10 {-d*186},{-40+40}', '#6aae3a', 4) if False else ''
b += pth('M385,160 q-110,-70 -230,0 q110,-8 230,10z', '#6aae3a', 4) + pth('M415,230 q110,-70 230,0 q-110,-8 -230,10z', '#6aae3a', 4) + pth('M385,300 q-100,-60 -210,-4 q100,-6 210,10z', '#6aae3a', 4)
b += pth('M388,330 q-70,20 -110,100 q-10,26 -12,50', 'none', 12, '') + pth('M412,330 q70,20 110,100 q10,26 12,50', 'none', 12, '') + pth('M392,345 q-30,40 -50,100', 'none', 12, '') + pth('M408,345 q30,40 50,100', 'none', 12, '')
b += pth('M388,330 q-70,20 -110,100 q-10,26 -12,50', 'none', 6, 'style="stroke:#d8c08a"') + pth('M412,330 q70,20 110,100 q10,26 12,50', 'none', 6, 'style="stroke:#d8c08a"') + pth('M392,345 q-30,40 -50,100', 'none', 6, 'style="stroke:#d8c08a"') + pth('M408,345 q30,40 50,100', 'none', 6, 'style="stroke:#d8c08a"')
b += txt(210, 340, 'prop roots', 22, a='middle', halo='#cfe9fb') + arr(250, 350, 310, 395, INK, 3) + txt(580, 340, 'prop roots', 22, halo='#cfe9fb') + arr(560, 352, 500, 400, INK, 3)
b += txt(610, 540, 'soil', 22, col='#fff', halo='#8a5a3a') + txt(400, 60, '', 1)
put(U, 'spot.6', b + title('The base of a maize plant'))

U = 'sci.making-things.paper.L4'
b = rect(180, 60, 440, 490, '#c9ced9', 6, 24) + rect(205, 85, 390, 440, '#dde1ea', 3, 14)
b += circ(400, 200, 60, '#9aa0b4', 6) + circ(400, 200, 44, '#f2f2f6', 4) + poly([(386, 215), (386, 190), (400, 178), (414, 190), (414, 215)], '#2b2f45', 0).replace('fill="#2b2f45"', 'fill="#2b2f45" opacity=".0"')
b += pth('M400,176 l-18,30 h36z', '#d7263d', 0)
for cx, cy in ((300, 380), (400, 380)):
    pass
dots = ((285, 340), (285, 372), (285, 404), (313, 340), (313, 372), (313, 404))
b += ''.join(circ(x + (0 if i < 6 else 0), y, 7, '#b8bdc8', 3) for i, (x, y) in enumerate(dots))
b += ''.join(circ(x + 110, y, 7, '#b8bdc8', 3) for x, y in ((285, 340), (313, 372), (313, 404), (285, 404)))
b += ''.join(circ(x + 220, y, 7, '#b8bdc8', 3) for x, y in ((285, 340), (313, 340), (285, 372)))
b += txt(400, 470, 'raised dots', 24, halo='#dde1ea') + txt(400, 585, 'a lift button and raised dots beside it', 22)
put(U, 'spot.4', b + title('Raised dots by a lift button'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

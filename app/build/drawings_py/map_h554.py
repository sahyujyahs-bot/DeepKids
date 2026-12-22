"""Code-drawn set-up and spot pictures (batch h554): single objects, simple tools, set-ups, charts.
python3 app/build/drawings_py/map_h554.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

W, CREAM, PAPER = '#ffffff', '#fff6e0', '#fffdf5'
GREEN, DKGREEN, BROWN, TAN, RED, ORG, YEL, BLUE, PURPLE = '#5fae4a', '#3f8a3a', '#a0693a', '#e3d3a0', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#8a4fb3'
STEEL, STEEL2, WATER, SKY = '#c9ced9', '#e4e8f0', '#bfe3f5', '#cfeaf7'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def pth(d, fill='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def txt(x, y, s, size=21, col=INK, a='middle', w=600, rot=0):
    r = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x}" y="{y}" text-anchor="{a}"{r} style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def plain(x, y, s, size=21, col=INK, a='middle', w=600): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}">{s}</text>'
def title(s): return txt(400, 44, s, 28, w=700)
def arrow(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 12 + w * 1.5
    h = [(x2, y2), (x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)), (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))]
    return ln(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def sun(x, y, r=36):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+8):.0f}" y1="{y+math.sin(a)*(r+8):.0f}" x2="{x+math.cos(a)*(r+24):.0f}" y2="{y+math.sin(a)*(r+24):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a')
def tick(x, y, s=1, col='#2a9d5c'): return pth(f'M{x-14*s},{y} L{x-4*s},{y+11*s} L{x+16*s},{y-14*s}', 'none', 7 * s, col)
def bean(x, y, rot=0, col='#8a4b2a'):
    return elp(x, y, 11, 7, col, 2.5, rot) + elp(x - 2, y - 2, 4, 2, '#c58a5e', 0, rot)
def katori(x, y, w=150, h=50, fill=STEEL):
    return (poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2 - 20, y + h / 2), (x - w / 2 + 20, y + h / 2)], fill, 4)
            + ln(x - w / 2 + 12, y - h / 2 + 10, x - w / 2 + 26, y + h / 2 - 12, W, 4))
def table_top(y, h=600): return rect(0, y, 800, h - y, '#e9d3a8', 0) + ln(0, y, 800, y, INK, 4)
def phone(x, y, w, h, screen='#222a44'):
    return rect(x, y, w, h, '#3a3f5c', 4, 22) + rect(x + 10, y + 26, w - 20, h - 52, screen, 3, 6) + circ(x + w / 2, y + h - 13, 5, '#8a90a8', 1.5)
def leaf(x, y, rx, ry, rot=0, col=GREEN):
    return elp(x, y, rx, ry, col, 3.5, rot) + f'<line x1="{x-rx*math.cos(math.radians(rot))}" y1="{y-rx*math.sin(math.radians(rot))}" x2="{x+rx*math.cos(math.radians(rot))}" y2="{y+rx*math.sin(math.radians(rot))}" stroke="{INK}" stroke-width="2"/>'
def hibiscus(x, y, r=60, col='#e8394b', stamen=True, rot=0):
    s = ''
    for k in range(5):
        a = rot + k * 72 - 90
        s += elp(x + math.cos(math.radians(a)) * r * .55, y + math.sin(math.radians(a)) * r * .55, r * .55, r * .42, col, 3.5, a)
    s += circ(x, y, r * .16, '#8e1c2a', 2.5)
    if stamen:
        s += pth(f'M{x},{y} Q{x+r*.3},{y-r*.5} {x+r*.65},{y-r*.8}', 'none', 4) + circ(x + r * .65, y - r * .8, r * .09, YEL, 2.5)
    return s
def clip(i, d): return f'<clipPath id="k{i}">{d}</clipPath>'

# ---------- exercise and rest: the last square ----------
U = 'sci.health.exercise-and-rest.L3'
b = '<rect x="0" y="0" width="800" height="600" fill="#ffe3b8"/><rect x="0" y="200" width="800" height="130" fill="#ffd0a0"/>' + sun(400, 270, 70)
b += rect(0, 330, 800, 270, '#9ad07a', 0) + ln(0, 330, 800, 330, INK, 4)
for k in range(5):
    x = 60 + k * 125
    b += rect(x, 380, 115, 115, '#fff1a8' if k == 4 else W, 4, 10) + plain(x + 14, 410, str(k + 1), 20, w=700)
for i, c in enumerate([RED, BLUE, GREEN, YEL, PURPLE, ORG]):
    b += circ(587 + (i % 3) * 30, 450 + (i // 3) * 34, 14, c, 3)
b += txt(617, 520, 'Last', 20, w=700) + txt(400, 570, 'All the counters on the last square: morning', 24)
put(U, 'setup.g1.2', b + title('The last square'))

# ---------- diseases: boxes ----------
U = 'sci.health.how-diseases-spread.L5'
PAT = [RED, BLUE, GREEN, YEL]
b = ''
for k in range(12):
    b += rect(30 + k * 61, 250, 54, 70, PAT[k % 4], 4, 6) + plain(57 + k * 61, 350, str(k + 1), 19, w=700)
put(U, 'setup.a3.0', b + title('A row of 12 boxes') + txt(400, 420, 'red, blue, green, yellow, then again', 24))
b = txt(400, 130, 'First row', 21)
for k in range(12): b += rect(30 + k * 61, 150, 54, 70, PAT[k % 4], 4, 6) + plain(57 + k * 61, 248, str(k + 1), 17, w=700)
b += txt(400, 320, 'Second row: one box circled', 21)
for k in range(12): b += rect(30 + k * 61, 345, 54, 70, '#ebebf2', 4, 6) + plain(57 + k * 61, 445, str(k + 1), 17, w=700)
b += f'<ellipse cx="{30+6*61+27}" cy="380" rx="42" ry="48" fill="none" stroke="#d7263d" stroke-width="7"/>'
b += rect(40, 480, 80, 80, W, 5, 14) + ''.join(circ(80 + dx, 520 + dy, 7, INK, 0) for dx, dy in ((-21, -21), (21, -21), (0, 0), (-21, 21), (21, 21)))
b += txt(150, 513, 'Roll the die', 22, a='start') + txt(150, 549, 'Count along the row', 22, a='start')
put(U, 'setup.a3.1', b + title('Rows of boxes and a die'))

# ---------- safe at home: the box tips over ----------
U = 'sci.health.safe-at-home.L2'
b = rect(0, 480, 800, 120, '#e9d3a8', 0) + ln(0, 480, 800, 480, INK, 4)
b += f'<g transform="rotate(22 520 480)">' + rect(340, 230, 180, 250, '#d9a766', 5, 4) + ln(340, 270, 520, 270, '#a8773a', 3)
b += rect(372, 280, 116, 66, '#7bb7e6', 4, 18) + pth('M405,282 Q430,246 455,282', 'none', 6) + plain(430, 322, 'bag', 22, w=700) + '</g>'
b += pth('M560,250 Q650,260 690,340', 'none', 6, RED) + arrow(683, 318, 692, 350, RED, 6)
b += txt(640, 230, 'tips over', 26, RED, w=700) + txt(400, 550, 'The heavy bag is high up, so the box falls', 24) + txt(240, 200, 'bag at the top, inside', 20)
put(U, 'setup.a5.2', b + title('The box leans and falls'))

# ---------- fair tests: cardboard and egg tray ----------
U = 'sci.how-we-know.fair-tests.L4'
b = rect(0, 480, 800, 120, '#e9d3a8', 0) + ln(0, 480, 800, 480, INK, 4)
x0 = 50
w = f'M{x0},400 '
for k in range(6): xa = x0 + k * 60; w += f'C{xa+15},400 {xa+14},336 {xa+30},336 C{xa+46},336 {xa+45},400 {xa+60},400 '
b += rect(x0, 318, 360, 18, '#d9a766', 4) + rect(x0, 400, 360, 18, '#d9a766', 4) + pth(w, 'none', 5, '#a8773a')
b += txt(230, 290, 'Cut edge of a cardboard box', 21) + txt(230, 460, 'a wavy sheet between flat sheets', 19)
b += poly([(470, 470), (750, 470), (735, 400), (485, 400)], '#cfc7b5', 4)
for k in range(3):
    for r in range(2):
        cx, cy = 545 + k * 85 + r * 20, 425 + r * 28
        b += elp(cx, cy, 32, 14 + r * 2, '#a89f8a', 3.5) + elp(cx, cy - 3, 25, 9 + r * 2, '#ddd5c0', 2.5)
b += txt(610, 375, 'Egg tray', 21) + txt(610, 510, 'cups of pressed paper', 19)
put(U, 'spot.3', b + title('Pleats and cups that cushion'))

# ---------- fair tests: hospital chart ----------
b = rect(120, 90, 440, 460, '#f4f4f4', 5, 10) + rect(300, 70, 80, 36, STEEL, 4, 8) + circ(340, 88, 8, W, 3)
b += rect(150, 130, 380, 380, W, 3)
for k in range(1, 8): b += ln(150, 130 + k * 47.5, 530, 130 + k * 47.5, '#c9d8ee', 2)
for k in range(1, 7): b += ln(150 + k * 54, 130, 150 + k * 54, 510, '#c9d8ee', 2)
b += ln(150, 130, 150, 510, INK, 4) + ln(150, 510, 530, 510, INK, 4)
data = [(0, 330), (1, 300), (2, 250), (3, 200), (4, 250), (5, 190), (6, 170)]
pp = [(150 + k * 54 + 27 * 0, y + 0) for k, y in data]
pp = [(150 + 54 * k, y) for k, y in data]
b += pth('M' + ' L'.join(f'{x},{y}' for x, y in pp), 'none', 5, RED) + ''.join(circ(x, y, 7, W, 3.5) for x, y in pp)
for k, t in enumerate(['6', '8', '10', '12', '14', '16', '18']): b += plain(150 + 54 * k, 538, t, 17, w=700)
b += plain(340, 580, 'time (hours)', 18) + plain(135, 120, 'temperature', 18, a='end') if False else plain(340, 582, 'time of day', 18) + plain(150, 122, 'temperature', 18, a='start')
b += f'<g transform="translate(650 400) rotate(-35)">' + rect(0, -10, 120, 20, YEL, 4) + poly([(0, -10), (-30, 0), (0, 10)], '#f3d9b0', 4) + poly([(-30, 0), (-19, -4), (-19, 4)], INK, 1) + rect(120, -10, 18, 20, '#e8798a', 4) + '</g>'
b += txt(240, 70, 'Temperature chart', 22) if False else ''
put(U, 'spot.5', b + title('A chart of temperature through the day'))

# ---------- enzymes: ragi in a steel bowl with water ----------
U = 'sci.life-chemistry.enzymes.L4'
b = rect(0, 450, 800, 150, '#e9d3a8', 0) + ln(0, 450, 800, 450, INK, 4)
b += pth('M170,290 L630,290 Q620,420 520,450 L280,450 Q180,420 170,290Z', STEEL, 5) + ln(215, 320, 250, 410, W, 6)
b += pth('M185,305 L615,305 L610,340 Q600,420 515,440 L285,440 Q200,420 188,340Z', '#cfe9f7', 3) if False else ''
b += f'<defs><clipPath id="bowl"><path d="M174,310 L626,310 Q616,420 520,446 L280,446 Q184,420 174,310Z"/></clipPath></defs>'
b += f'<g clip-path="url(#bowl)"><rect x="170" y="318" width="460" height="140" fill="{WATER}" fill-opacity=".85"/>'
rn = random.Random(3)
for _ in range(150):
    x, y = rn.uniform(215, 590), rn.uniform(340, 436); b += elp(x, y, 7, 4.5, '#6b3a2a', 1.8, rn.uniform(0, 180))
b += '</g>' + ln(172, 318, 628, 318, INK, 4) + pth('M170,290 L630,290', 'none', 6)
b += txt(400, 250, 'Ragi grains, covered with water', 24) + txt(400, 510, 'a steel bowl on the kitchen counter', 20)
put(U, 'setup.p1.0', b + title('Soaking ragi'))

# ---------- molecules: tangled beads in a zip bag ----------
U = 'sci.life-chemistry.molecules-of-life.L4'
b = rect(0, 500, 800, 100, '#e9d3a8', 0) + ln(0, 500, 800, 500, INK, 4)
b += poly([(200, 130), (600, 130), (620, 490), (180, 490)], '#eaf4fb', 5, 'fill-opacity=".7"') + rect(200, 130, 400, 30, '#cfe3f0', 4) + ln(215, 145, 585, 145, '#6aa0c0', 4)
rn = random.Random(8); cols = [RED, BLUE, GREEN, YEL, PURPLE, ORG]
x, y = 300, 300; ps = []
for k in range(90):
    t = k / 90
    ps.append((400 + 130 * math.sin(t * 17) * math.cos(t * 3) + 20 * math.sin(t * 40), 330 + 120 * math.cos(t * 13) * math.sin(t * 5 + 1)))
b += pth('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in ps), 'none', 4, '#8a8aa0')
for k, (x, y) in enumerate(ps): b += circ(x, y, 12, cols[(k * 7 + k // 5) % 6], 3)
b += txt(400, 560, 'Beads on a thread, shaken up inside a zip bag', 22) + txt(400, 112, 'zip bag', 20)
put(U, 'setup.a1.2', b + title('After shaking'))

# ---------- molecules: magnifier over root nodules ----------
def rootbit(sc, ox=0, oy=0):
    g = f'<g transform="translate({ox} {oy}) scale({sc})">' + pth('M-200,0 C-100,-20 0,20 100,0 S250,-10 300,10', 'none', 18, INK) + pth('M-200,0 C-100,-20 0,20 100,0 S250,-10 300,10', 'none', 12, '#d8b98a')
    for x, y in ((-120, -14), (-40, 4), (60, 10), (150, -4), (230, 0)): g += circ(x, y - 12, 14, '#f4e3bf', 4)
    return g + '</g>'
ROOT = rootbit(1, 330, 400).replace('stroke-width="18"', 'stroke-width="10"').replace('stroke-width="12"', 'stroke-width="6"').replace('r="14"', 'r="9"')
b = rect(0, 500, 800, 100, '#e9d3a8', 0) + ln(0, 500, 800, 500, INK, 4) + ROOT
b += '<defs><clipPath id="lens"><circle cx="400" cy="395" r="115"/></clipPath></defs>'
b += circ(400, 395, 115, '#f4f9ee', 0) + '<g clip-path="url(#lens)"><g transform="translate(400 395) scale(2.2) translate(-400 -400)">' + ROOT + '</g></g>'
b += circ(400, 395, 115, 'none', 8)
b += pth('M482,477 L560,545', 'none', 26, '#8a5a2a') + pth('M482,477 L560,545', 'none', 4, INK)
b += txt(400, 570, 'Look closely at the small round lumps along the root', 21) + txt(120, 360, 'root', 20) + txt(400, 250, 'lens: the lumps look bigger', 20)
put(U, 'setup.a3.2', b + title('A lens over a root'))

# ---------- molecules p1.3: curd in cloth bag over bowl ----------
U = 'sci.life-chemistry.molecules-of-life.L5'
b = rect(0, 480, 800, 120, '#e9d3a8', 0) + ln(0, 480, 800, 480, INK, 4)
b += ln(400, 60, 400, 130, INK, 5) + circ(400, 62, 8, INK, 2)
b += pth('M310,150 Q300,270 360,330 Q400,350 440,330 Q500,270 490,150Z', '#f7f2e6', 5) + pth('M300,150 Q400,120 500,150', 'none', 6) + ln(340, 190, 355, 300, '#d8d0bb', 3) + ln(400, 185, 400, 320, '#d8d0bb', 3) + ln(460, 190, 445, 300, '#d8d0bb', 3)
b += circ(400, 365, 4, W, 0) + ''.join(circ(400 + dx, 362 + dy, 5, W, 2) for dx, dy in ((0, 0), (0, 40), (2, 80))) if False else ''
for dy in (355, 395, 430): b += pth(f'M400,{dy} q-3,12 0,18', 'none', 5, '#d8e6f0') if False else ''
b += elp(400, 362, 4, 8, W, 2) + elp(398, 405, 4, 8, W, 2)
b += pth('M270,420 L530,420 Q525,470 480,478 L320,478 Q275,470 270,420Z', '#cfe3f0', 5) + ln(270, 420, 530, 420, INK, 5)
b += f'<g transform="translate(650 425)">' + pth('M-35,-60 L35,-60 L28,50 L-28,50Z', '#e9f3fa', 4) + ''.join(ln(-33 + k * 2, -60 + k * 22, -22, -60 + k * 22, INK, 3) for k in range(1, 4)) + pth('M35,-45 q30,5 20,45 q-5,15 -25,10', 'none', 5) + '</g>'
b += txt(400, 40, 'Curd, hanging in a cloth bag', 22) if False else ''
b += txt(400, 540, 'A cloth bag of curd drips over a bowl', 22) + txt(650, 510, 'measuring cup', 20) + txt(400, 110, 'tied up', 20, a='middle') if False else ''
b += txt(400, 565, 'A cloth bag of curd drips into a bowl', 22) + txt(650, 512, 'measuring cup', 20) + txt(225, 250, 'cloth bag', 20) + txt(400, 512, 'bowl', 20)
put(U, 'setup.p1.3', b + title('Draining curd'))

# ---------- how we see: tree trunk with a long shadow ----------
U = 'sci.light.how-we-see.L4'
b = '<rect x="0" y="0" width="800" height="300" fill="#cfeaf7"/>' + sun(110, 120, 40)
b += rect(0, 300, 800, 300, '#e6d7b5', 0) + ln(0, 300, 800, 300, INK, 4)
for k in range(1, 8): b += ln(k * 114, 300, k * 114 - 60 - k * 14, 600, '#c9b88f', 2)
for k in range(1, 5): b += ln(0, 300 + k * k * 18, 800, 300 + k * k * 18, '#c9b88f', 2)
b += poly([(335, 470), (415, 470), (795, 500), (795, 545)], '#8d8aa0', 0, 'fill-opacity=".8"')
b += poly([(335, 470), (345, 250), (400, 250), (415, 470)], '#9a6e3a', 5) + elp(372, 235, 95, 55, '#5fae4a', 5) + ln(360, 280, 365, 450, '#6b4a22', 3) + ln(390, 290, 395, 440, '#6b4a22', 3)
b += txt(130, 215, 'Sun low in the sky', 20) + txt(372, 330, 'trunk', 20, W) if False else txt(260, 400, 'tree trunk', 20) + txt(600, 560, 'long shadow, sharp edges', 21)
put(U, 'spot.1', b + title('A long, sharp shadow'))

# ---------- lasers: two plates ----------
U = 'sci.light.lasers.L5'
b = rect(0, 400, 800, 200, '#e9d3a8', 0) + ln(0, 400, 800, 400, INK, 4)
def plate(x, y, lab):
    return elp(x, y, 150, 38, '#f1f3f8', 5) + elp(x, y - 3, 110, 24, '#dfe4ef', 3) + txt(x, y + 78, lab, 26, w=700)
b += plate(210, 480, 'Bottom') + plate(590, 480, 'Top')
rn = random.Random(5)
for k, (dx, dy) in enumerate(((-60, -4), (-25, -10), (15, -6), (55, -2), (-45, 12), (-5, 9), (35, 12), (-75, 10), (70, 8), (0, -2))): b += bean(210 + dx, 470 + dy + 2, rn.uniform(-30, 30))
b += txt(210, 320, '10 beans', 24) + arrow(210, 335, 210, 435, INK, 4) 
b += txt(590, 320, 'no beans yet', 24)
put(U, 'setup.a1.0', b + title('Two plates, ten beans'))

# ---------- light carries messages: phone camera sees the glow ----------
U = 'sci.light.light-carries-messages.L4'
b = rect(0, 535, 800, 65, '#e9d3a8', 0) + ln(0, 535, 800, 535, INK, 4)
b += phone(240, 70, 320, 450, '#1a1a2e')
b += f'<g transform="translate(400 300) rotate(-35)">' + rect(-34, -150, 68, 300, '#3a3f5c', 4, 14) + ''.join(circ(-16 + (k % 2) * 32, -60 + (k // 2) * 40, 9, [RED, '#8f95b0', '#8f95b0', YEL, '#8f95b0', '#8f95b0'][k], 2.5) for k in range(6)) + '</g>'
tx, ty = 400 - 150 * math.sin(math.radians(35)), 300 - 150 * math.cos(math.radians(35))
b += f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="44" fill="#c9a0ff" fill-opacity=".35"/><circle cx="{tx:.0f}" cy="{ty:.0f}" r="28" fill="#c9a0ff" fill-opacity=".65"/><circle cx="{tx:.0f}" cy="{ty:.0f}" r="12" fill="#f3e8ff"/>'
b += txt(400, 575, 'On the phone screen, the remote tip glows pale purple', 22) + txt(130, 190, 'phone screen', 20) + arrow(190, 200, 262, 230, INK, 3) + txt(675, 160, 'glow at', 20) + txt(675, 185, 'the tip', 20) + arrow(630, 190, 385 - 0, 150, INK, 3) if False else txt(400, 575, 'On the phone screen, the remote tip glows pale purple', 22) + txt(130, 190, 'phone screen', 20) + arrow(190, 200, 262, 230, INK, 3) + txt(675, 160, 'glow at', 20) + txt(675, 185, 'the tip', 20) + arrow(630, 190, tx + 50, ty + 5, INK, 3)
put(U, 'spot.0', b + title('The camera sees what eyes cannot'))

# ---------- reflection: pond at sunrise ----------
U = 'sci.light.reflection.L4'
b = '<rect x="0" y="0" width="800" height="270" fill="#ffd9a8"/><rect x="0" y="150" width="800" height="120" fill="#ffc78c"/>' + circ(400, 270, 60, '#ffe27a', 0)
b += elp(160, 90, 90, 28, W, 0, 0, 'fill-opacity=".8"') + elp(620, 120, 110, 30, W, 0, 0, 'fill-opacity=".8"') + elp(560, 100, 70, 24, W, 0, 0, 'fill-opacity=".8"')
def tree(x, y, h, mirror=False):
    s = -1 if mirror else 1
    return (f'<g transform="translate({x} {y}) scale(1 {s})">' + rect(-7, -h * .35, 14, h * .35, '#7a5230', 4) + elp(0, -h * .62, h * .24, h * .38, '#4a9a3c', 4) + '</g>')
trees = [(80, 90), (170, 120), (250, 80), (560, 100), (650, 130), (730, 85)]
b += '<defs><clipPath id="up"><rect x="0" y="0" width="800" height="270"/></clipPath><clipPath id="dn"><rect x="0" y="270" width="800" height="330"/></clipPath></defs>'
b += '<rect x="0" y="270" width="800" height="330" fill="#9fcfe0"/>'
b += '<g clip-path="url(#dn)" opacity=".75">' + ''.join(tree(x, 270, h, True) for x, h in trees) + elp(400, 270, 70, 40, '#ffe27a', 0) + elp(160, 450, 90, 28, W, 0, 0) + elp(620, 480, 110, 30, W, 0, 0) + '</g>'
b += '<g clip-path="url(#up)">' + ''.join(tree(x, 270, h) for x, h in trees) + '</g>'
b += ln(0, 270, 800, 270, INK, 4)
b += txt(400, 585, 'The still water shows trees and clouds upside down', 21)
put(U, 'spot.3', b + title('A pond at sunrise'))

# ---------- reflection: car side mirror with writing ----------
b = '<rect x="0" y="0" width="800" height="600" fill="#e8ecf5"/>' + rect(0, 520, 800, 80, '#b9bccb', 0)
b += pth('M300,100 L560,70 Q650,300 570,500 L300,500 Q250,300 300,100Z', '#3a3f5c', 6) + pth('M320,125 L545,98 Q625,300 552,478 L322,478 Q285,300 320,125Z', '#cfe7f5', 5)
b += pth('M340,150 L520,126 Q580,260 530,330 L340,350Z', W, 0, INK, 'fill-opacity=".45" stroke-opacity="0"')
b += ln(322, 432, 552, 432, '#9ab0c4', 2) + f'<text x="437" y="452" text-anchor="middle" style="font:600 12px sans-serif;fill:{INK}">OBJECTS IN MIRROR ARE</text><text x="437" y="468" text-anchor="middle" style="font:600 12px sans-serif;fill:{INK}">CLOSER THAN THEY APPEAR</text>'
b += txt(400, 560, 'A car side mirror, with a small line of writing at the bottom edge', 20) + txt(690, 400, 'small writing', 20) + arrow(650, 415, 560, 452, INK, 3)
put(U, 'spot.5', b + title('A side mirror'))

# ---------- refraction: drops on a leaf ----------
U = 'sci.light.refraction.L3'
b = '<rect x="0" y="0" width="800" height="600" fill="#d7e8c8"/>' + elp(400, 320, 330, 200, '#5fae4a', 6, -12)
b += pth('M90,400 L710,230', 'none', 5, '#2f7a30') + ''.join(pth(f'M{x},{400-(x-90)*.274} L{x+60},{400-(x-90)*.274-90+(k%2)*20}', 'none', 3, '#3f8a3a') + pth(f'M{x},{400-(x-90)*.274} L{x+60},{400-(x-90)*.274+100-(k%2)*10}', 'none', 3, '#3f8a3a') for k, x in enumerate(range(170, 640, 100)))
for cx, cy, r in ((250, 330, 54), (440, 270, 44), (560, 330, 50), (360, 400, 36)):
    b += f'<defs><clipPath id="d{cx}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>' + circ(cx, cy, r, '#b9e6c0', 0) + f'<g clip-path="url(#d{cx})"><g transform="translate({cx} {cy}) scale(1.8) translate({-cx} {-cy})">' + pth('M90,400 L710,230', 'none', 5, '#2f7a30') + ''.join(pth(f'M{x},{400-(x-90)*.274} L{x+60},{400-(x-90)*.274-90+(k%2)*20}', 'none', 3, '#3f8a3a') + pth(f'M{x},{400-(x-90)*.274} L{x+60},{400-(x-90)*.274+100-(k%2)*10}', 'none', 3, '#3f8a3a') for k, x in enumerate(range(170, 640, 100))) + '</g></g>'
    b += circ(cx, cy, r, 'none', 3.5) + elp(cx - r * .4, cy - r * .45, r * .2, r * .1, W, 0, -35, 'fill-opacity=".9"')
b += txt(400, 560, 'Round drops on a leaf make the veins look bigger', 22)
put(U, 'spot.3', b + title('Drops like tiny lenses'))

# ---------- shadows: window with a shade and a slanting line of sunlight ----------
U = 'sci.light.shadows.L5'
b = rect(0, 0, 800, 600, '#f0e6d0', 0) + rect(0, 500, 800, 100, '#c9a778', 0) + ln(0, 500, 800, 500, INK, 4) + '<g transform="translate(0 22)">'
b += rect(230, 70, 340, 380, '#7a5230', 6) + rect(250, 90, 300, 340, '#cfeaf7', 4) + ln(400, 90, 400, 430, '#7a5230', 6) + ln(250, 260, 550, 260, '#7a5230', 6)
b += rect(215, 50, 370, 60, '#d9a766', 5, 8) + ''.join(ln(232 + k * 23, 56, 232 + k * 23, 104, '#a8773a', 2) for k in range(16)) + txt(400, 36, 'long shade above the window', 20) if False else ''
b += rect(215, 52, 370, 52, '#d9a766', 5, 8) + ''.join(ln(232 + k * 23, 58, 232 + k * 23, 98, '#a8773a', 2) for k in range(16))
b += poly([(250, 190), (550, 190), (550, 260), (250, 260)], '#cfeaf7', 0) if False else ''
b += poly([(250, 104), (550, 104), (550, 128), (250, 128)], '#9fb0c4', 0, 'fill-opacity=".6"')
# sunlight slanting in through the window onto the floor
b += poly([(260, 150), (540, 120), (700, 560), (420, 600)], '#fff0a0', 0, 'fill-opacity=".55"') if False else ''
b += poly([(250, 280), (550, 140), (790, 540), (500, 540)], '#ffe97a', 0, 'fill-opacity=".45"')
b += ln(250, 280, 500, 540, '#f2b516', 5, '12 8') + ln(550, 140, 790, 540, '#f2b516', 5, '12 8')
b += sun(110, 150, 36) + arrow(165, 170, 235, 215, '#f2a516', 5)
b += txt(110, 230, 'Sun', 22) + txt(640, 590, 'a slanting band of sunlight on the floor', 20) + txt(400, 480, 'window', 20, W) if False else txt(110, 230, 'Sun', 22) + txt(560, 585, 'a slanting band of sunlight on the floor', 20) + txt(120, 330, 'shade', 20) + arrow(160, 318, 212, 82, INK, 3) if False else txt(110, 230, 'Sun', 22) + txt(560, 563, 'a slanting band of sunlight on the floor', 20) + txt(120, 80, 'shade', 22) + arrow(165, 80, 212, 78, INK, 3)
put(U, 'spot.1', b + '</g>' + title('Sunlight through a window'))

# ---------- transparent/opaque: veshti on a clothesline ----------
U = 'sci.light.transparent-opaque.L3'
b = '<rect x="0" y="0" width="800" height="600" fill="#cfeaf7"/>' + sun(700, 90, 44) + rect(0, 500, 800, 100, '#9ad07a', 0) + ln(0, 500, 800, 500, INK, 4)
b += ln(40, 130, 760, 150, '#6b4a22', 5)
b += f'<defs><radialGradient id="glow" cx="75%" cy="10%" r="90%"><stop offset="0" stop-color="#fff9d0"/><stop offset="1" stop-color="#f6f2e8"/></radialGradient></defs>'
b += poly([(180, 135), (620, 148), (620, 430), (180, 430)], 'url(#glow)', 5)
b += rect(180, 400, 440, 30, '#f6f2e8', 0) if False else ''
b += poly([(180, 400), (620, 400), (620, 430), (180, 430)], '#e9b84a', 4) + ln(180, 412, 620, 415, '#c23b2a', 4)
for k in range(1, 14): b += ln(180 + k * 31, 140 + k * .6, 180 + k * 31, 395, '#e6e0d0', 1.5)
for k in range(1, 9): b += ln(185, 135 + k * 29, 615, 148 + k * 29, '#e6e0d0', 1.5)
for x in (230, 400, 570): b += rect(x - 9, 118 + (x - 180) * .045, 18, 36, '#e8793b', 3.5, 4)
b += ln(130, 130, 130, 500, '#6b4a22', 6) if False else ''
b += txt(400, 560, 'Sunlight glows through the thin white cloth', 22) + txt(400, 85, 'white cotton veshti on a clothesline', 21)
put(U, 'spot.4', b + title('Light through cloth'))

# ---------- compass: phone compass beside steel almirah ----------
U = 'sci.magnets.compass-and-earth.L4'
b = rect(0, 0, 800, 600, '#f0e6d0', 0) + rect(0, 500, 800, 100, '#c9a778', 0) + ln(0, 500, 800, 500, INK, 4)
b += rect(450, 80, 300, 420, STEEL, 6, 6) + ln(600, 80, 600, 500, INK, 5) + ''.join(rect(x, 110, 130, 360, STEEL2, 3, 4) for x in (465, 615)) if False else ''
b += rect(440, 70, 310, 430, STEEL, 6, 4) + ln(595, 70, 595, 500, INK, 5) + rect(455, 90, 125, 380, STEEL2, 3, 4) + rect(610, 90, 125, 380, STEEL2, 3, 4) + circ(580, 290, 7, '#8f95b0', 3) + circ(610, 290, 7, '#8f95b0', 3) + rect(440, 500, 310, 18, '#8f95b0', 4)
b += txt(595, 545, 'steel almirah', 21)
b += phone(110, 190, 230, 380, '#10162e') if False else ''
b += phone(120, 150, 240, 400, '#10162e')
cx, cy = 240, 335
b += circ(cx, cy, 80, '#1b2548', 3)
for a, lab in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'W')): b += f'<text x="{cx+66*math.sin(math.radians(a)):.0f}" y="{cy-66*math.cos(math.radians(a))+7:.0f}" text-anchor="middle" style="font:700 18px sans-serif;fill:#fff">{lab}</text>'
b += poly([(cx - 8, cy), (cx + 8, cy), (cx + 2, cy - 52)], RED, 2) + poly([(cx - 8, cy), (cx + 8, cy), (cx - 2, cy + 52)], '#e8e8f0', 2) + circ(cx, cy, 4, '#10162e', 0)
b += txt(240, 120, 'phone compass app', 21) + txt(400, 585, 'A phone compass held right beside a steel almirah', 21)
b += arrow(380, 300, 430, 300, INK, 4) if False else ''
put(U, 'spot.0', b + title('A compass near steel'))

# ---------- compass: card with line labelled ridge ----------
b = rect(0, 480, 800, 120, '#e9d3a8', 0) + ln(0, 480, 800, 480, INK, 4)
b += poly([(120, 480), (680, 480), (640, 180), (160, 180)], '#fffdf5', 5) if False else ''
b += rect(150, 130, 500, 350, '#fff8e6', 5, 6) + ln(400, 130, 400, 480, INK, 6) + txt(400, 120, 'ridge', 26, w=700)
b += txt(275, 320, 'left half', 22) + txt(525, 320, 'right half', 22) + txt(400, 540, 'A sheet of card with a line down the middle', 22)
put(U, 'setup.a2.0', b + title('The card'))

# ---------- magnets and materials: SS 304 stamp on a steel plate ----------
U = 'sci.magnets.magnets-and-materials.L5'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
b += elp(400, 320, 300, 200, STEEL, 6) + elp(400, 320, 250, 160, '#dfe3ec', 3) + elp(400, 320, 300, 200, 'none', 0)
b += f'<text x="400" y="338" text-anchor="middle" style="font:700 40px monospace;fill:#7b8196;letter-spacing:4px">SS 304</text>'
b += f'<ellipse cx="400" cy="320" rx="105" ry="38" fill="none" stroke="#7b8196" stroke-width="3"/>'
b += txt(400, 545, 'The underside of a steel plate, with a small stamp', 22) + txt(400, 90, 'underside of the plate', 21)
b += arrow(640, 120, 520, 290, INK, 3) + txt(660, 105, 'stamp', 22)
put(U, 'spot.1', b + title('Look underneath'))

# ---------- poles: old loudspeaker, cone removed, magnet ring ----------
U = 'sci.magnets.poles.L5'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
b += rect(110, 60, 580, 470, '#5a4636', 6, 14) + circ(400, 295, 195, '#3b2e24', 5)
b += circ(400, 295, 170, '#7a6a58', 4) + circ(400, 295, 135, '#2a2a34', 5) + circ(400, 295, 100, '#1b1b24', 4) + circ(400, 295, 56, '#8f95b0', 4) + circ(400, 295, 30, '#6b7088', 3)
for a in range(0, 360, 45): b += circ(400 + 152 * math.cos(math.radians(a)), 295 + 152 * math.sin(math.radians(a)), 6, '#cfc8bc', 2.5)
b += txt(400, 575, 'An old loudspeaker with the cone taken off', 22) + txt(130, 55, 'dark ring', 21, a='start') + arrow(235, 62, 340, 160, INK, 3) if False else ''
b += txt(400, 578, 'An old loudspeaker with its cone taken off', 22) + txt(610, 130, 'dark ring', 22) + arrow(600, 142, 480, 215, INK, 3)
put(U, 'spot.3', b + title('Inside a loudspeaker'))

# ---------- paper: toothpaste carton cut open ----------
U = 'sci.making-things.paper.L4'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
# cut-open carton: flat net, inside (grey) on the left, outside (white, printed) on the right
def net(x, y, fill):
    r = ''.join(rect(x + k * 80, y, 80, 190, fill, 4) for k in range(4))
    r += poly([(x, y), (x + 15, y - 28), (x + 65, y - 28), (x + 80, y)], fill, 4) + poly([(x + 160, y), (x + 175, y - 28), (x + 225, y - 28), (x + 240, y)], fill, 4)
    r += poly([(x, y + 190), (x + 15, y + 218), (x + 65, y + 218), (x + 80, y + 190)], fill, 4) + poly([(x + 160, y + 190), (x + 175, y + 218), (x + 225, y + 218), (x + 240, y + 190)], fill, 4)
    return r
b += net(70, 190, '#b9bccb') + net(460, 190, W)
b += rect(540, 225, 80, 120, '#7bb7e6', 3) + plain(580, 292, 'print', 20, INK, w=700) + rect(620, 215, 80, 40, '#f6c744', 3)
b += txt(190, 480, 'Inside: grey', 24) + txt(580, 480, 'Outside: white, printed', 24) + txt(400, 565, 'A toothpaste carton cut open and laid flat', 22)
put(U, 'spot.1', b + title('Two sides of one carton'))

# ---------- paper: strip bent into a curve ----------
b = rect(0, 0, 800, 600, '#e9d3a8', 0) + rect(0, 380, 800, 220, '#c9a778', 0) + ln(0, 380, 800, 380, INK, 4)
b += rect(80, 280, 130, 100, STEEL, 5, 6) + txt(145, 260, 'support', 20)
b += pth('M200,300 C330,298 450,320 560,420', 'none', 16, INK) + pth('M200,300 C330,298 450,320 560,420', 'none', 10, '#fffdf5')
b += pth('M200,300 L600,300', 'none', 3, INK, 'stroke-dasharray="10 10"') + arrow(520, 300, 520, 382, '#2a9d5c', 4) if False else pth('M200,300 L620,300', 'none', 3, INK, 'stroke-dasharray="10 10"')
b += txt(640, 306, 'start', 20, a='start') + txt(430, 460, 'After a minute, the strip bends into a curve', 22) + txt(600, 500, 'the strip, seen from the side', 20)
b += arrow(580, 306, 580, 400, INK, 3)
put(U, 'setup.a5.1', b + title('The strip, from the side'))

# ---------- materials: bangle shop wall ----------
U = 'sci.materials.sorting-materials.L1'
b = rect(0, 0, 800, 600, '#f4e0b8', 0) + rect(60, 70, 680, 460, '#8a5a2a', 6, 8)
cols = ['#e8393b', '#4aa3df', '#5fae4a', '#f6c744', '#8a4fb3', '#f28c28', '#e86aa8']
for r, c in enumerate(cols[:6]):
    y = 118 + r * 72
    b += rect(80, y + 22, 640, 8, '#6b4220', 2)
    for k in range(10):
        x = 120 + k * 62
        b += elp(x, y, 11, 28, 'none', 0) if False else f'<ellipse cx="{x}" cy="{y}" rx="12" ry="28" fill="none" stroke="{INK}" stroke-width="14"/><ellipse cx="{x}" cy="{y}" rx="12" ry="28" fill="none" stroke="{c}" stroke-width="8"/>'
b += txt(400, 560, 'Rows of bangles, each row a different colour', 22)
put(U, 'spot.2', b + title('A bangle shop wall'))

# ---------- microbes: bread with mould in a sealed bag ----------
U = 'sci.microorganisms.helpful-microbes.L4'
b = rect(0, 480, 800, 120, '#e9d3a8', 0) + ln(0, 480, 800, 480, INK, 4)
b += pth('M170,140 Q400,110 630,140 L650,470 L150,470Z', '#eaf4fb', 5, INK, 'fill-opacity=".6"') + ln(170, 175, 630, 175, '#6aa0c0', 4)
b += poly([(260, 420), (260, 270), (300, 220), (340, 235), (400, 215), (460, 235), (500, 220), (540, 270), (540, 420)], '#e8c48a', 5) if False else ''
b += pth('M270,430 L270,290 Q250,230 310,230 Q340,200 400,210 Q460,200 490,230 Q550,230 530,290 L530,430Z', '#f0d9a8', 5) + pth('M290,430 L290,300 Q275,250 320,248 Q400,225 480,248 Q525,250 510,300 L510,430Z', '#f8ecd0', 2)
for x, y, r, c in ((330, 290, 24, '#f4f4f0'), (440, 270, 20, '#7aa84a'), (380, 360, 28, '#f4f4f0'), (470, 380, 22, '#7aa84a'), (320, 400, 16, '#7aa84a'), (430, 330, 14, '#f4f4f0')):
    b += elp(x, y, r, r * .8, c, 3) + ''.join(circ(x + dx * r * .4, y + dy * r * .35, 3, '#d8dcd0', 0) for dx, dy in ((-1, -1), (1, 0), (0, 1)))
b += txt(400, 530, 'A slice of bread sealed in a bag, with mould patches', 22) + txt(400, 120, 'sealed bag', 20) 
put(U, 'spot.7', b + title('Mould on bread'))

# ---------- microbes: risen batter in a steel vessel ----------
U = 'sci.microorganisms.microbes-everywhere.L4'
b = rect(0, 450, 800, 150, '#e9d3a8', 0) + ln(0, 450, 800, 450, INK, 4)
b += pth('M170,230 L630,230 Q620,420 560,450 L240,450 Q180,420 170,230Z', STEEL, 5) + ln(210, 270, 230, 410, W, 6)
b += pth('M175,235 Q185,170 260,150 Q330,115 400,130 Q470,110 540,150 Q620,170 625,235Z', '#f6efdc', 5)
rn = random.Random(11)
for _ in range(28):
    x, y, r = rn.uniform(215, 590), rn.uniform(165, 222), rn.uniform(4, 9); b += circ(x, y, r, '#fffaf0', 2.2)
b += ln(170, 230, 630, 230, INK, 5)
for x, y in ((330, 120), (420, 108), (500, 130)): b += pth(f'M{x-8},{y} q8,-12 16,0', 'none', 3)
b += txt(400, 95, 'bubbles at the top', 21) + txt(400, 510, 'A steel vessel of risen batter', 22) + txt(400, 548, 'bubbles break at the surface', 22)
put(U, 'spot.1', b + title('Risen batter'))

# ---------- parasites: tray with wrigglers ----------
U = 'sci.microorganisms.parasites.L4'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
b += elp(400, 320, 330, 150, '#c0584a', 6) + elp(400, 300, 290, 120, '#9fcfe0', 4) + elp(400, 296, 290, 118, '#a9d8ea', 0)
b += pth('M110,300 Q250,250 400,262 Q550,250 690,300', 'none', 3, W, 'stroke-opacity=".7"')
def wriggler(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})">' + pth('M0,0 Q10,22 2,40 Q-4,52 4,62', 'none', 5, '#4a3a2e') + circ(0, -2, 8, '#4a3a2e', 3)
            + ln(-6, -2, -16, -8, '#4a3a2e', 3) + ln(6, -2, 14, -10, '#4a3a2e', 3) + '</g>')
for x, y, r in ((280, 270, 8), (390, 285, -10), (470, 268, 14), (330, 305, -5), (545, 292, 6)): b += wriggler(x, y, r)
b += txt(400, 505, 'A flowerpot tray of standing water', 22) + txt(400, 545, 'dark wrigglers hang from the water surface', 22)
b += txt(400, 130, 'water surface', 20) + arrow(400, 145, 400, 250, INK, 3) if False else txt(400, 130, 'a few dark wrigglers', 21) + arrow(400, 142, 400, 250, INK, 3)
put(U, 'spot.6', b + title('Wrigglers in a tray'))

# ---------- viruses: paper strips wound round a straw ----------
U = 'sci.microorganisms.viruses.L4'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
b += rect(100, 285, 600, 30, '#f5f0d8', 4, 15) + ln(115, 292, 685, 292, W, 4)
cols = ['#e8793b', '#4aa3df', '#f6c744', '#5fae4a', '#e86aa8']
k = 0
for x in range(135, 680, 30):
    b += poly([(x, 276), (x + 22, 276), (x + 38, 324), (x + 16, 324)], cols[k % 5], 3.5); k += 1
b += txt(400, 235, 'a straw about 30 cm long', 22) + arrow(150, 245, 110, 275, INK, 3) if False else txt(400, 235, 'a straw, about 30 cm long', 22)
b += ln(100, 355, 700, 355, INK, 3) + ln(100, 345, 100, 365, INK, 3) + ln(700, 345, 700, 365, INK, 3) + txt(400, 392, '30 cm', 21)
b += txt(400, 480, 'Paper strips wound round the straw, side by side', 22) + txt(400, 520, 'one after another, to make a rod', 22)
put(U, 'setup.p1.2', b + title('A rod of paper strips'))

# ---------- brain habits: line graph over ten days ----------
U = 'sci.mind.brain-habits.L4'
def graph(lines, xs, xlab, ylab, ymax=None, ptitle=None):
    g = rect(110, 90, 580, 380, W, 4)
    for k in range(1, 6): g += ln(110, 90 + k * 63.3, 690, 90 + k * 63.3, '#dfe6f2', 2)
    for k in range(len(xs)): g += ln(110 + 580 / (len(xs) - 1) * k if False else 110 + 580 * (k + .5) / len(xs), 90, 110 + 580 * (k + .5) / len(xs), 470, '#eef2f9', 2) + plain(110 + 580 * (k + .5) / len(xs), 500, xs[k], 19, w=700)
    g += ln(110, 90, 110, 470, INK, 4) + ln(110, 470, 690, 470, INK, 4) + plain(400, 545, xlab, 21) + plain(110, 76, ylab, 21, a='start')
    for col, vals in lines:
        p = [(110 + 580 * (k + .5) / len(xs), 470 - v * 380) for k, v in enumerate(vals)]
        g += pth('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in p), 'none', 6, col) + ''.join(circ(x, y, 8, W, 3.5) for x, y in p)
    return g
b = graph([(BLUE, [.12, .2, .26, .3, .2, .36, .5, .6, .7, .8])], [str(k) for k in range(1, 11)], 'day', 'measure')
put(U, 'setup.p1.3', b + title('Ten days on a graph'))

# ---------- thinking without brains: two lines ----------
U = 'sci.mind.thinking-without-brains.L5'
b = graph([(BLUE, [.1, .22, .34, .46, .58, .7, .82]), (RED, [.18, .6, .25, .7, .2, .55, .3])], [str(k) for k in range(1, 8)], 'time', 'measure')
b += rect(490, 395, 185, 62, '#fffdf5', 3, 6) + ln(505, 415, 545, 415, BLUE, 6) + plain(555, 421, 'steady line', 18, a='start', w=700) + ln(505, 442, 545, 442, RED, 6) + plain(555, 448, 'zigzag line', 18, a='start', w=700)
put(U, 'setup.p1.2', b + title('Two lines on one graph'))

# ---------- sense of self: filter with sand and clear water ----------
U = 'sci.mind.sense-of-self.L4'
b = rect(0, 480, 800, 120, '#e9d3a8', 0) + ln(0, 480, 800, 480, INK, 4)
b += poly([(230, 470), (260, 470), (258, 250), (232, 250)], W, 0) if False else ''
# tumbler
b += pth('M270,330 L530,330 L515,470 L285,470Z', '#eaf6fc', 5, INK, 'fill-opacity=".7"') + pth('M281,380 L519,380 L515,470 L285,470Z', '#cfeaf7', 0, INK, 'stroke-opacity="0"')
# funnel with paper filter
b += poly([(250, 140), (550, 140), (430, 270), (370, 270)], '#e9eef8', 5, 'fill-opacity=".8"') + rect(375, 268, 50, 60, '#e9eef8', 4)
b += poly([(280, 150), (520, 150), (420, 262), (380, 262)], '#fffdf5', 3) + poly([(330, 205), (470, 205), (420, 262), (380, 262)], '#d9b87a', 3)
for x, y in ((360, 225), (400, 235), (440, 222), (385, 250), (420, 250)): b += circ(x, y, 4, '#b8964f', 0)
for y in (345, 375): b += ln(400, y, 400, y + 14, '#7fb7e6', 4)
b += txt(640, 200, 'sand stays on the', 21, a='middle') + txt(640, 225, 'filter paper', 21) + arrow(580, 215, 450, 235, INK, 3)
b += txt(640, 400, 'clear water in', 21) + txt(640, 425, 'the tumbler', 21) + arrow(585, 410, 520, 420, INK, 3) + txt(400, 550, 'Sand and water poured through a filter paper', 22)
put(U, 'setup.a2.2', b + title('A filter'))

# ---------- momentum: balloon taped on a toy car ----------
U = 'sci.motion.momentum.L4'
b = rect(0, 400, 800, 200, '#e9d3a8', 0) + ln(0, 400, 800, 400, INK, 4)
b += rect(260, 330, 280, 50, '#4aa3df', 5, 10) + rect(330, 292, 130, 42, '#4aa3df', 5, 10) + rect(345, 300, 45, 28, '#cfeaf7', 3) + rect(398, 300, 50, 28, '#cfeaf7', 3)
b += circ(320, 385, 28, '#3a3f5c', 5) + circ(320, 385, 10, '#8f95b0', 2.5) + circ(480, 385, 28, '#3a3f5c', 5) + circ(480, 385, 10, '#8f95b0', 2.5)
# balloon on roof, neck pointing back (left)
b += pth('M320,296 L300,282 L296,300 L320,300Z', RED, 3) if False else ''
b += elp(415, 235, 80, 55, '#e8393b', 5, -8) + elp(390, 215, 18, 10, W, 0, -30, 'fill-opacity=".6"')
b += poly([(340, 245), (310, 240), (310, 262), (342, 262)], '#e8393b', 5) + rect(296, 238, 18, 28, '#c92d2e', 4, 4)
b += rect(340, 286, 150, 12, '#f6e6a8', 3, 3) if False else ''
b += ln(385, 285, 440, 288, '#f6e6a8', 8) + ln(385, 285, 440, 288, INK, 2) 
b += arrow(285, 255, 195, 255, INK, 5) + txt(160, 215, 'air rushes out', 21) + arrow(540, 355, 650, 355, '#2a9d5c', 6) + txt(655, 330, 'car moves', 21, a='middle')
b += txt(400, 500, 'A balloon taped to the top of a toy car,', 22) + txt(400, 535, 'its neck pointing back', 22)
put(U, 'setup.ch1.1', b + title('A balloon-powered car'))

# ---------- newton: rocket with thrust and weight ----------
U = 'sci.motion.newtons-laws.L5'
b = '<rect x="0" y="0" width="800" height="600" fill="#cfeaf7"/>' + rect(0, 500, 800, 100, '#9ad07a', 0) + ln(0, 500, 800, 500, INK, 4)
b += rect(300, 470, 200, 30, '#8f95b0', 5) + ln(330, 500, 320, 500, INK, 1)
b += poly([(370, 470), (430, 470), (430, 190), (400, 120), (370, 190)], '#f4f4f8', 5) + poly([(370, 190), (400, 120), (430, 190)], '#e8393b', 5) + circ(400, 260, 20, '#7bb7e6', 4)
b += poly([(370, 420), (330, 480), (370, 470)], '#e8393b', 4) + poly([(430, 420), (470, 480), (430, 470)], '#e8393b', 4)
b += poly([(380, 470), (420, 470), (400, 520)], '#f28c28', 0) if False else ''
b += arrow(555, 380, 555, 200, '#2a9d5c', 8) + txt(555, 185, 'thrust', 24, '#1f7a44', w=700) + txt(555, 410, 'pushes up', 20)
b += arrow(245, 300, 245, 460, RED, 8) + txt(245, 285, 'weight', 24, '#b32424', w=700) + txt(245, 490, 'pulls down', 20) if False else arrow(245, 300, 245, 430, RED, 8) + txt(245, 275, 'weight', 24, '#b32424', w=700) + txt(245, 462, 'pulls down', 20)
b += txt(400, 555, 'A rocket on its launch pad', 22)
put(U, 'setup.a3.0', b + title('Two forces on a rocket'))

# ---------- physics of sport: top view of a ball's path ----------
U = 'sci.motion.physics-of-sport.L3'
b = '<rect x="0" y="0" width="800" height="600" fill="#bfe3a0"/>' + elp(400, 320, 360, 225, '#a8d68a', 5) + elp(400, 330, 360, 250, 'none', 0)
b += rect(375, 280, 50, 100, '#e3d3a0', 3) + ln(375, 295, 425, 295, INK, 3) + ln(375, 365, 425, 365, INK, 3)
b += circ(400, 372, 12, '#3b2a1a', 3) + circ(655, 150, 12, '#e8393b', 3) + circ(400, 395, 7, W, 3) if False else ''
b += pth('M640,172 C590,150 480,230 408,368', 'none', 5, '#e8793b', 'stroke-dasharray="14 10"') + arrow(445, 305, 411, 362, '#e8793b', 5)
b += circ(655, 170, 14, '#4a6fa5', 4) + txt(655, 140, 'fielder at the boundary', 20) if False else circ(655, 170, 14, '#4a6fa5', 4) + txt(640, 135, 'fielder at', 20) + txt(640, 160, 'the boundary', 20) if False else circ(650, 176, 14, '#4a6fa5', 4) + txt(650, 222, 'fielder at', 20) + txt(650, 245, 'the boundary', 20)
b += circ(400, 395, 14, '#c0584a', 4) + txt(400, 445, "keeper's gloves", 20) if False else circ(400, 388, 14, '#c0584a', 4) + txt(400, 430, "keeper's gloves", 20)
b += txt(400, 330, 'pitch', 18) if False else ''
b += txt(210, 250, 'path of the throw', 21) + arrow(300, 260, 470, 260, INK, 3) if False else txt(560, 300, 'path of the throw', 21)
b += txt(400, 565, 'The ball curves from the boundary to the keeper', 22) + txt(400, 585, 'seen from above', 18) if False else txt(400, 575, 'Seen from above: a curved throw to the keeper', 21)
put(U, 'spot.3', b + title('A curve from the boundary'))

# ---------- infinity: phone calculator error ----------
U = 'sci.nothing-and-forever.infinity.L5'
b = rect(0, 480, 800, 120, '#e9d3a8', 0) + ln(0, 480, 800, 480, INK, 4)
b += rect(240, 60, 320, 480, '#3a3f5c', 5, 28) + rect(258, 100, 284, 400, '#1b1f33', 3, 8)
b += rect(274, 120, 252, 90, '#0f1224', 3, 6) + f'<text x="510" y="190" text-anchor="end" style="font:600 46px monospace;fill:#fff">Error</text>' + f'<text x="510" y="145" text-anchor="end" style="font:500 20px monospace;fill:#8f95b0">5 ÷ 0</text>'
for r in range(4):
    for c in range(4):
        col = '#f28c28' if c == 3 else '#4a4f6e'
        b += rect(274 + c * 65, 232 + r * 62, 56, 50, col, 2.5, 25)
b += txt(400, 585, 'A phone calculator shows an error after a division', 21)
put(U, 'spot.0', b + title('Divide by zero'))

# ---------- infinity: tiled verandah floor ----------
U = 'sci.nothing-and-forever.infinity.L5'
b = rect(0, 0, 800, 600, '#e3d3a0', 0)
def tile(x, y, s, a, c1, c2):
    return rect(x, y, s, s, c1, 2.5) + poly([(x + s / 2, y + 6), (x + s - 6, y + s / 2), (x + s / 2, y + s - 6), (x + 6, y + s / 2)], c2, 2) + circ(x + s / 2, y + s / 2, s * .1, c1, 2)
for r in range(6):
    for c in range(8):
        b += tile(40 + c * 90, 80 + r * 80, 80, 0, '#f4e8c8' if (r + c) % 2 == 0 else '#c0584a', '#c0584a' if (r + c) % 2 == 0 else '#f4e8c8') if False else ''
S = 80
for r in range(6):
    for c in range(10):
        x, y = c * S + 40 - 40, 80 + r * S
        b += tile(x, y, S, 0, '#f4e8c8', '#c0584a') if (r + c) % 2 == 0 else tile(x, y, S, 0, '#e2b57a', '#3b6fa5')
b += rect(0, 0, 800, 70, '#e9d3a8', 0) + ln(0, 70, 800, 70, INK, 4) + rect(0, 560, 800, 40, '#e9d3a8', 0) + ln(0, 560, 800, 560, INK, 4)
b += txt(400, 588, 'A tiled floor: the same pattern goes on to the edge', 21)
put(U, 'spot.2', b + title('A verandah floor'))

# ---------- cause and effect: page with problem and "why" ----------
U = 'sci.order-chaos.cause-and-effect.L4'
b = rect(0, 0, 800, 600, '#e9d3a8', 0) + notebook_ if False else rect(0, 0, 800, 600, '#e9d3a8', 0)
b += rect(110, 60, 580, 480, PAPER, 5, 10)
for k in range(9): b += ln(130, 150 + k * 44, 670, 150 + k * 44, '#c9d8ee', 2)
b += ln(165, 60, 165, 540, '#e8a0a0', 3)
b += plain(190, 115, 'The problem:', 24, a='start', w=700) + ln(340, 118, 640, 118, INK, 2)
b += pth('M360,106 q18,-8 36,0 t36,0 t36,0 t36,0 t36,0', 'none', 3, '#3a4a7a')
b += plain(560, 230, 'why?', 56, '#d7372b', w=700) + arrow(500, 215, 430, 190, '#d7372b', 4) if False else ''
b += rect(190, 190, 150, 90, '#fff1a8', 3, 6) + plain(265, 244, 'WHY?', 40, '#d7372b', w=700)
b += txt(400, 575, 'A page with the problem written at the top and the word why beside it', 20)
put(U, 'setup.a3.0', b + title('Asking why'))

# ---------- chance: snakes and ladders ----------
U = 'sci.order-chaos.chance.L4'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
N, X0, Y0, S = 8, 60, 85, 54
cols_ = ['#fff1a8', '#d9f0c4', '#cfeaf7', '#fcd6d6']
for r in range(N):
    for c in range(N):
        n = r * N + (c if r % 2 == 0 else N - 1 - c) + 1
        b += rect(X0 + c * S, Y0 + (N - 1 - r) * S, S, S, cols_[(r + c) % 4], 2) + plain(X0 + c * S + 4, Y0 + (N - 1 - r) * S + 16, str(n), 12, '#444', a='start', w=600)
def px(n): r, c = divmod(n - 1, N); c = c if r % 2 == 0 else N - 1 - c; return X0 + c * S + S / 2, Y0 + (N - 1 - r) * S + S / 2
def ladder(a, b2):
    (x1, y1), (x2, y2) = px(a), px(b2); dx, dy = 7 * (y2 - y1) / math.hypot(x2 - x1, y2 - y1), -7 * (x2 - x1) / math.hypot(x2 - x1, y2 - y1)
    s = ln(x1 + dx, y1 + dy, x2 + dx, y2 + dy, '#8a5a2a', 5) + ln(x1 - dx, y1 - dy, x2 - dx, y2 - dy, '#8a5a2a', 5)
    for k in range(1, 5): t = k / 5; s += ln(x1 + (x2 - x1) * t + dx, y1 + (y2 - y1) * t + dy, x1 + (x2 - x1) * t - dx, y1 + (y2 - y1) * t - dy, '#8a5a2a', 4)
    return s
def snake(a, b2, col):
    (x1, y1), (x2, y2) = px(a), px(b2); mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return pth(f'M{x1},{y1} C{x1+50},{my-10} {x2-50},{my+10} {x2},{y2}', 'none', 11, col) + circ(x1, y1, 11, col, 3) + circ(x1 - 3, y1 - 3, 2.5, W, 0) + circ(x1 + 4, y1 - 3, 2.5, W, 0)
b += ladder(6, 27) + ladder(31, 52) + snake(48, 11, '#d7372b') + snake(62, 38, '#7a4fb3')
b += rect(X0, Y0, N * S, N * S, 'none', 5)
# die and tally
b += rect(560, 150, 90, 90, W, 5, 16) + ''.join(circ(605 + dx, 195 + dy, 8, INK, 0) for dx, dy in ((-22, -22), (22, -22), (0, 0), (-22, 22), (22, 22)))
b += txt(605, 270, 'die', 22)
b += rect(560, 320, 200, 130, PAPER, 4, 8) + txt(660, 350, 'tally', 22)
for k in range(6): b += ln(580 + k * 16, 370, 580 + k * 16, 410, INK, 4)
b += ln(574, 405, 665, 375, INK, 4) + txt(660, 440, 'one stroke per roll', 17) if False else ln(574, 405, 665, 375, INK, 4)
for k in range(2): b += ln(680 + k * 16, 370, 680 + k * 16, 410, INK, 4)
b += txt(400, 575, 'A snakes-and-ladders board with a die and a tally', 22)
put(U, 'spot.3', b + title('Snakes and ladders'))

# ---------- symmetry: pookalam ----------
U = 'sci.patterns-symmetry.symmetry-in-nature.L3'
b = rect(0, 0, 800, 600, '#e9d3a8', 0) + '<defs></defs>' + circ(400, 322, 255, '#d9c8a0', 0)
def petal(cx, cy, r0, r1, wd, ang, fill):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); px_, py_ = -uy, ux
    x0, y0 = cx + ux * r0, cy + uy * r0; x1, y1 = cx + ux * r1, cy + uy * r1
    mx, my = cx + ux * (r0 + r1) / 2, cy + uy * (r0 + r1) / 2
    return pth(f'M{x0:.1f},{y0:.1f} Q{mx+px_*wd:.1f},{my+py_*wd:.1f} {x1:.1f},{y1:.1f} Q{mx-px_*wd:.1f},{my-py_*wd:.1f} {x0:.1f},{y0:.1f}Z', fill, 3)
rings = [(215, 245, 22, 24, '#f28c28'), (180, 215, 18, 24, '#ffe14a'), (145, 180, 16, 24, '#e8393b'), (110, 145, 14, 16, '#f6c744'), (75, 110, 12, 16, '#f28c28'), (40, 75, 10, 12, '#e8393b')]
for r0, r1, wd, n, col in rings:
    for k in range(n): b += petal(400, 322, r0, r1, wd, k * 360 / n + (180 / n if rings.index((r0, r1, wd, n, col)) % 2 else 0), col)
b += circ(400, 322, 40, '#ffe14a', 3)
for k in range(8): b += petal(400, 322, 0, 38, 8, k * 45, '#f28c28')
b += circ(400, 322, 12, '#7a2a1a', 2.5) + txt(400, 592, 'A pookalam of flower petals in rings, laid on the floor', 22)
put(U, 'spot.0', b + title('A pookalam'))

# ---------- landforms: groove with clay lining and card cover ----------
U = 'sci.planet-earth.landforms.L5'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
b += poly([(120, 300), (680, 300), (740, 480), (60, 480)], '#a8814f', 5)
b += poly([(120, 300), (680, 300), (690, 330), (110, 330)], '#c19a64', 0) if False else ''
# groove running down the slope
b += poly([(370, 305), (430, 305), (470, 475), (330, 475)], '#7a5a34', 4) + poly([(380, 305), (420, 305), (452, 472), (348, 472)], '#c0584a', 3) + poly([(392, 305), (408, 305), (428, 470), (372, 470)], '#9a4538', 0)
b += poly([(345, 310), (455, 310), (480, 390), (320, 390)], '#fffdf5', 4, 'fill-opacity=".95"')
b += rect(315, 385, 170, 12, '#d9c8a0', 0) if False else ''
b += txt(400, 285, 'groove, lined with packed clay', 21) + txt(560, 350, 'card cover', 22) + arrow(540, 355, 485, 355, INK, 3)
b += txt(160, 420, 'sloping soil', 21) + txt(400, 545, 'The card covers only part of the groove', 22)
put(U, 'setup.ch1.2', b + title('A lined groove'))

# ---------- colours of fruit and flowers: five paper strips with stripes ----------
U = 'sci.plants.colours-of-fruit-and-flowers.L4'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
stripes = [('#8e2a5a', 'purple'), ('#e8393b', 'red'), ('#f28c28', 'orange'), ('#f6c744', 'yellow'), ('#5fae4a', 'green')]
for k, (c, nm) in enumerate(stripes):
    x = 70 + k * 135
    b += rect(x, 110, 100, 370, W, 4, 4) + rect(x + 8, 250, 84, 70, c, 2.5)
    b += txt(x + 50, 512, nm, 20)
b += txt(400, 575, 'Five paper strips, each with a stripe of one plant colour', 21)
put(U, 'setup.p2.0', b + title('Colour strips'))

# ---------- colours of fruit: card with three ticks and a score ----------
b = rect(0, 0, 800, 600, '#e9d3a8', 0) + rect(190, 90, 420, 400, PAPER, 5, 12)
b += plain(400, 140, 'Is this fruit ripe?', 26, w=700) + ln(215, 160, 585, 160, INK, 2)
for k, lab in enumerate(('sign 1', 'sign 2', 'sign 3')):
    y = 220 + k * 70
    b += rect(235, y - 24, 48, 48, W, 4, 6) + tick(259, y + 2, 1.1) + plain(310, y + 9, lab, 26, a='start')
b += ln(215, 410, 585, 410, INK, 2) + plain(235, 458, 'Score:', 28, a='start', w=700) + rect(360, 425, 80, 48, W, 4, 6) + plain(400, 460, '3', 32, w=700) + plain(480, 458, 'of 3', 26, a='start')
b += txt(400, 560, 'A card with three ticks and a score', 22)
put(U, 'setup.ch2.2', b + title('A ripeness card'))

# ---------- flower parts: notebook open, Day 1, hibiscus ----------
U = 'sci.plants.flower-parts-and-sexes.L5'
b = rect(0, 0, 800, 600, '#e9d3a8', 0) + rect(80, 80, 640, 430, PAPER, 5, 10) + ln(400, 80, 400, 510, INK, 4)
for k in range(8): b += ln(100, 150 + k * 44, 380, 150 + k * 44, '#c9d8ee', 2) + ln(420, 150 + k * 44, 700, 150 + k * 44, '#c9d8ee', 2)
b += plain(110, 125, 'Day 1', 28, a='start', w=700) + hibiscus(560, 290, 80)
b += txt(400, 560, 'A notebook open to a page headed Day 1, with a hibiscus drawn on it', 21)
put(U, 'setup.p1.0', b + title('Day 1 in the notebook'))

# ---------- inside plants: raw carrot snaps, boiled bends ----------
U = 'sci.plants.inside-plants.L4'
b = rect(0, 0, 800, 600, '#f4e0b8', 0)
def carrot(x, y, rot, col='#f28c28', l=240):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + poly([(-l / 2, -26), (l / 2, -8), (l / 2, 8), (-l / 2, 26)], col, 4) + ''.join(ln(-l / 2 + 40 + k * 45, -18 + k * 2, -l / 2 + 40 + k * 45, 14 - k * 2, '#c9670d', 2) for k in range(4)) + '</g>'
# raw carrot snapped in two
b += f'<g transform="translate(0 0)">' + carrot(150, 270, -8, l=190) + carrot(350, 300, 12, l=190) + '</g>'
b += pth('M240,255 l12,18 l-8,10 l14,16', 'none', 3, '#fffdf5')
b += txt(250, 215, 'raw carrot snaps in two', 22) + txt(250, 360, 'a clean break', 20)
# plate with bent boiled carrot
b += elp(590, 410, 170, 60, W, 5) + elp(590, 405, 130, 40, '#f4f4f8', 3)
b += pth('M480,410 C520,350 640,350 700,405', 'none', 52, INK) + pth('M480,410 C520,350 640,350 700,405', 'none', 44, '#f2a24a')
b += txt(590, 300, 'boiled carrot bends', 22) + txt(400, 560, 'Raw carrot breaks with a snap; boiled carrot bends', 22)
put(U, 'spot.2', b + title('Snap or bend'))

# ---------- inside plants: mat with beans in three zones ----------
U = 'sci.plants.inside-plants.L5'
b = rect(0, 0, 800, 600, '#e9d3a8', 0) + rect(60, 100, 680, 380, '#fffdf5', 5, 10)
for k, nm in enumerate(('Growing tip', 'Fruit', 'Root')):
    x = 80 + k * 220
    b += rect(x, 120, 200, 340, ['#d9f0c4', '#fcd6d6', '#f1e1c0'][k], 3.5, 8) + plain(x + 100, 160, nm, 26, w=700)
    for j in range(3): b += bean(x + 100 + (j - 1) * 46, 300 + (j % 2) * 30, 25 * j - 20)
b += txt(400, 540, 'A finished mat: three beans on each part', 22)
put(U, 'setup.g1.2', b + title('The finished mat'))

# ---------- new plants without seeds: cups bright vs dim ----------
U = 'sci.plants.new-plants-without-seeds.L5'
b = rect(0, 0, 800, 600, '#f0e6d0', 0)
b += rect(60, 70, 330, 260, '#cfeaf7', 5) + sun(130, 140, 30) + rect(40, 330, 370, 22, '#a8773a', 5) + txt(225, 105, 'bright windowsill', 22) + txt(225, 395, 'bright windowsill', 22) if False else ''
b += rect(50, 90, 340, 250, '#cfeaf7', 6) + ln(220, 90, 220, 340, INK, 4) + rect(30, 340, 380, 24, '#a8773a', 5) + sun(330, 150, 26)
def cup(x, y): return poly([(x - 36, y - 56), (x + 36, y - 56), (x + 28, y), (x - 28, y)], W, 4) + ln(x - 30, y - 36, x + 30, y - 36, '#7fb7e6', 3) + pth(f'M{x},{y-56} l0,-30 M{x},{y-80} q-20,-14 -26,-2 M{x},{y-80} q20,-14 26,-2', 'none', 4, '#3f8a3a')
b += cup(120, 340) + cup(260, 340)
b += txt(225, 395, 'bright windowsill: 2 cups', 22)
b += rect(470, 90, 290, 250, '#d9d4cc', 6) + rect(450, 340, 330, 24, '#a8773a', 5) if False else ''
b += rect(460, 270, 300, 94, '#d8d0c4', 0) + rect(460, 340, 300, 24, '#8a6a3a', 5) + poly([(460, 270), (760, 270), (760, 90), (460, 90)], '#b8b2b8', 0, 'fill-opacity=".55"') + rect(460, 90, 300, 274, 'none', 6)
b += cup(560, 340) + cup(670, 340) + txt(610, 395, 'dim corner: 2 cups', 22)
b += txt(400, 560, 'Two cups in the light, two in a dim corner of the room', 21)
put(U, 'setup.p1.1', b + title('Light and shade'))

# ---------- plant senses: tendril coiled round a bamboo ----------
U = 'sci.plants.plant-senses.L4'
b = rect(0, 0, 800, 600, '#d7e8c8', 0)
b += rect(330, 40, 46, 490, '#d9c27a', 5) + ''.join(ln(330, y, 376, y, '#a08a3a', 4) for y in (150, 330, 500))
# vine stem along the pole and tendril spring
b += pth('M120,520 C180,470 160,380 250,330 S330,300 340,285', 'none', 10, '#3f8a3a')
b += leaf(150, 430, 55, 30, -50) + leaf(210, 360, 50, 28, 40) + leaf(120, 340, 45, 26, -110)
coil = 'M340,285 ' + ' '.join(f'C{340+8},{285+k*34} {376+8},{285+k*34+8} {376+4},{285+k*34+17} C{376+2},{285+k*34+26} {330-6},{285+k*34+26} {340},{285+(k+1)*34}' for k in range(0, 6))
b += pth(coil, 'none', 8, '#3f8a3a') + pth(coil, 'none', 4, '#7fcf6a')
b += txt(560, 240, 'tendril', 24) + arrow(520, 250, 392, 330, INK, 3) + txt(560, 275, 'coiled like a spring', 20)
b += txt(560, 470, 'bitter gourd vine', 21) if False else txt(560, 120, 'bamboo pole', 22) + arrow(520, 130, 385, 150, INK, 3)
b += txt(400, 580, 'A bitter gourd tendril wound round a bamboo', 22)
put(U, 'spot.3', b + title('A coiling tendril'))

# ---------- plant senses: table of six questions, three plant columns ----------
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
colw = [300, 130, 130, 130]; x0, y0, rh = 55, 90, 66
b += rect(x0, y0, sum(colw), rh * 7, W, 4)
b += rect(x0, y0, sum(colw), rh, '#dfe9f7', 4)
cx = x0
for i, cw in enumerate(colw):
    if i: b += ln(cx, y0, cx, y0 + rh * 7, INK, 3)
    cx += cw
for r in range(1, 7): b += ln(x0, y0 + r * rh, x0 + sum(colw), y0 + r * rh, INK, 3)
heads = ['Questions', 'Plant 1', 'Plant 2', 'Plant 3']; cx = x0
for i, cw in enumerate(colw): b += plain(cx + cw / 2, y0 + 42, heads[i], 22, w=700); cx += cw
for r in range(1, 7): b += plain(x0 + 20, y0 + r * rh + 42, f'Question {r}', 22, a='start')
b += txt(400, 585, 'Six rows of questions, three columns for the plants', 21)
put(U, 'setup.a3.1', b + title('The record table'))

# ---------- plant senses: dodder tangle on a hedge ----------
U = 'sci.plants.plant-senses.L5'
b = rect(0, 0, 800, 600, '#d7e8c8', 0) + rect(0, 500, 800, 100, '#9ad07a', 0) + ln(0, 500, 800, 500, INK, 4)
b += pth('M70,500 L70,250 Q70,140 200,130 Q400,110 600,130 Q730,140 730,250 L730,500Z', '#4a9a3c', 6)
rn = random.Random(4)
for _ in range(60):
    x, y = rn.uniform(100, 700), rn.uniform(160, 480); b += leaf(x, y, 24, 12, rn.uniform(0, 180), rn.choice(['#3f8a3a', '#5fae4a', '#4a9a3c']))
for k in range(10):
    ps = [(rn.uniform(110, 690), rn.uniform(150, 440)) for _ in range(6)]
    d = f'M{ps[0][0]:.0f},{ps[0][1]:.0f} ' + ' '.join(f'Q{ps[i][0]+rn.uniform(-60,60):.0f},{ps[i][1]+rn.uniform(-60,60):.0f} {ps[i][0]:.0f},{ps[i][1]:.0f}' for i in range(1, 6))
    b += pth(d, 'none', 7, INK) + pth(d, 'none', 4, '#f4c430')
b += txt(400, 80, 'thin yellow threads, with no leaves, tangled over a green hedge', 21)
b += txt(400, 560, 'Dodder on a hedge', 22) if False else txt(400, 555, 'A green hedge covered with a tangle of thin yellow threads', 21)
put(U, 'spot.1', b + title('Yellow threads on a hedge'))

# ---------- plant senses: two katoris with curry leaves ----------
b = rect(0, 0, 800, 600, '#e9d3a8', 0) + rect(0, 380, 800, 220, '#c9a778', 0) + ln(0, 380, 800, 380, INK, 4)
def currylf(x, y, rot): return f'<g transform="translate({x} {y}) rotate({rot}) scale(1.8)">' + pth('M0,0 C10,-10 28,-14 44,0 C28,14 10,10 0,0Z', '#3f8a3a', 3.5) + ln(2, 0, 40, 0, '#2a6a2a', 2) + '</g>'
for x in (220, 580):
    b += katori(x, 400, 220, 90, STEEL) + elp(x, 360, 100, 14, STEEL2, 3)
    for j, (dx, dy, r) in enumerate(((-45, -4, -20), (-5, 4, 15), (35, -6, 170))): b += currylf(x + dx - 20, 358 + dy, r)
b += txt(220, 475, 'Katori 1', 22) + txt(580, 475, 'Katori 2', 22) + txt(220, 290, '3 whole curry leaves', 21) + txt(580, 290, '3 whole curry leaves', 21)
b += txt(400, 555, 'Two steel katoris on a table, each with three whole curry leaves', 21)
put(U, 'setup.a1.0', b + title('Two katoris'))

# ---------- what plants need: roadside nursery under shade net ----------
U = 'sci.plants.what-plants-need.L3'
b = rect(0, 0, 800, 600, '#cfeaf7', 0) + rect(0, 400, 800, 200, '#d9c9a0', 0) + ln(0, 400, 800, 400, INK, 4)
b += ''.join(ln(x, 150, x, 400, '#7a5230', 7) for x in (90, 710)) + ln(90, 150, 710, 150, '#7a5230', 7)
b += poly([(70, 150), (730, 150), (730, 205), (70, 205)], '#2f6a3a', 4, 'fill-opacity=".8"') + ''.join(ln(70, 150 + k * 11, 730, 150 + k * 11, '#1c4a26', 1.5) + ln(70 + k * 66, 150, 70 + k * 66, 205, '#1c4a26', 1.5) for k in range(1, 5)) if False else ''
b += rect(70, 150, 660, 55, '#2f6a3a', 4, 0, 'fill-opacity=".85"') + ''.join(ln(70 + k * 33, 150, 70 + k * 33, 205, '#1c4a26', 1.5) for k in range(1, 20)) + ''.join(ln(70, 150 + k * 11, 730, 150 + k * 11, '#1c4a26', 1.5) for k in range(1, 5))
def pot(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + poly([(-20, -34), (20, -34), (15, 0), (-15, 0)], '#c0584a', 3.5) + ln(0, -34, 0, -60, '#3f8a3a', 4) + leaf(-12, -66, 14, 7, -30) + leaf(12, -66, 14, 7, 30) + leaf(0, -78, 11, 7, 90) + '</g>'
for r, (y, s) in enumerate(((290, .85), (350, 1.0), (410, 1.15))):
    b += rect(110, y, 580, 7, '#a8773a', 3) if r < 2 else ''
    for k in range(10): b += pot(140 + k * 58, y, s) if r < 2 else ''
for k in range(9): b += pot(150 + k * 62, 470, 1.3)
b += txt(400, 120, 'green shade net', 22) + arrow(400, 128, 400, 168, INK, 3) + txt(400, 570, 'A roadside nursery: rows of potted saplings under a shade net', 21)
put(U, 'spot.2', b + title('A nursery'))

# ---------- plant life cycle: card turned over, point token ----------
U = 'sci.seeds-and-life-cycles.plant-life-cycle.L4'
b = rect(0, 0, 800, 600, '#e9d3a8', 0)
b += rect(110, 120, 340, 340, '#fff1a8', 5, 14) + plain(280, 180, 'Answer', 34, w=700) + ln(160, 205, 400, 205, INK, 3)
b += plain(280, 310, '?', 120, '#d7372b', w=700) if False else ''
for k in range(3): b += ln(160, 250 + k * 40, 400, 250 + k * 40, '#c9b070', 2)
b += txt(280, 500, 'the card, turned over', 22)
b += circ(600, 300, 60, YEL, 5) + circ(600, 300, 44, 'none', 3) + plain(600, 316, '1', 52, w=700) + txt(600, 410, 'point token', 24)
b += txt(400, 570, 'Turn the card over to see the answer, and take a point', 21)
put(U, 'setup.g2.2', b + title('Check the answer'))

# ---------- pollination: hibiscus on white paper, petals pulled aside ----------
U = 'sci.seeds-and-life-cycles.pollination.L4'
b = rect(0, 0, 800, 600, '#e9d3a8', 0) + rect(80, 70, 640, 460, W, 4, 6)
b += pth('M400,330 L400,500', 'none', 10, '#3f8a3a')
for ang in (180, 215, 35, 0, -40):
    a = math.radians(ang); b += elp(400 + math.cos(a) * 190, 310 + math.sin(a) * 90 + 25, 100, 52, '#e8394b', 4, ang)
b += circ(400, 310, 22, '#8e1c2a', 3) + pth('M400,310 Q410,230 440,165', 'none', 12, '#f7d88a') + pth('M400,310 Q410,230 440,165', 'none', 5, INK) 
for k in range(7): b += circ(412 + k * 4 - 12, 250 - k * 10, 6, '#f6c744', 2) if False else ''
for dx, dy in ((-18, -5), (-8, -2), (8, -4), (-2, 8), (14, 6)): b += circ(440 + dx, 165 + dy, 7, '#f6c744', 2.5)
b += txt(400, 585, 'A hibiscus on white paper, its petals pulled to the side', 21)
b += txt(630, 190, 'stamens and', 20) + txt(630, 214, 'pollen', 20) + arrow(590, 200, 480, 175, INK, 3)
put(U, 'setup.a2.0', b + title('Flower laid open'))

# ---------- seeds: nursery bed next to flooded paddy ----------
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L3'
b = rect(0, 0, 800, 600, '#cfeaf7', 0) + rect(0, 250, 800, 350, '#9a6e3a', 0) + ln(0, 250, 800, 250, INK, 4)
b += rect(40, 290, 310, 220, '#b88a58', 4, 6) + rect(52, 302, 286, 196, '#8a6a3a', 0)
for r in range(5):
    for k in range(15): b += ln(66 + k * 19 + (r % 2) * 9, 300 + r * 42 + 38, 68 + k * 19 + (r % 2) * 9, 300 + r * 42 + 6, '#7fcf4a', 5)
b += rect(380, 290, 380, 220, '#b99a6a', 4, 6) + ''.join(ln(400, 320 + k * 40, 740, 320 + k * 40, '#e6d3a8', 2) for k in range(5))
for k in range(5): b += pth(f'M{405 + k * 70},{340} q10,-6 20,0', 'none', 2.5, '#e6d3a8')
b += txt(195, 260, 'nursery bed', 24) + txt(570, 260, 'flooded paddy field', 24) + txt(400, 560, 'Small bright green seedlings, next to a flooded brown field', 21)
b = b.replace(txt(195, 260, 'nursery bed', 24), txt(195, 275, 'nursery bed', 24)).replace(txt(570, 260, 'flooded paddy field', 24), txt(570, 275, 'flooded paddy field', 24))
put(U, 'spot.2', b + title('Nursery and paddy'))
#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

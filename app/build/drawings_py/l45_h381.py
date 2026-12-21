"""Code-drawn set-up pictures for Science level-5 units (forces, sound, light, states, small things, water...).
python3 app/build/drawings_py/l45_h381.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import rect, path, thin, dashed, T, sc, wl, drop, pol, arc, ground, clock

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WOOD, FLOOR, WATER, PAPER = '#d9a76a', '#e7d3a8', '#a9d8f0', '#ffffff'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def xs(x, y, s, a='middle', col=INK, size=17):
    st = 'stroke:#1d2140;' if col == '#fff6e0' else ''
    return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" style="font-size:{size}px;fill:{col};{st}">{s}</text>'
def table(x, y, cw, rows, rh=40, head=True, size=18, hf='#ffe9a8'):
    b = ''; yy = y
    for r, row in enumerate(rows):
        xx = x
        for c, cell in enumerate(row):
            b += rect(xx, yy, cw[c], rh, hf if (head and r == 0) else '#fff', 2) + xs(xx + cw[c] / 2, yy + rh / 2 + 6, cell, size=size)
            xx += cw[c]
        yy += rh
    return b
def ruler(x, y, w, n=10, h=36, lab=None, every=1, f=YEL):
    b = rect(x, y, w, h, f, 3)
    for i in range(n + 1):
        L = h * (.55 if i % every == 0 else .3)
        b += thin(x + i * w / n, y, x + i * w / n, y + L, INK, 2)
        if lab and i % every == 0: b += xs(x + i * w / n, y + h - 5, lab(i), size=13)
    return b
def vruler(x, y, h, n=10, w=36, lab=None):
    b = rect(x, y, w, h, YEL, 3)
    for i in range(n + 1):
        b += thin(x, y + h - i * h / n, x + w * .55, y + h - i * h / n, INK, 2)
        if lab: b += xs(x + w - 3, y + h - i * h / n + 5, lab(i), 'end', size=13)
    return b
def tumbler(x, y, w, h, level=.5, col=WATER, extra=''):
    wy = y + h * (1 - level); k = w * .08
    return (f'<path d="M{x+k*(1-level):.0f},{wy:.0f} L{x+k:.0f},{y+h} L{x+w-k:.0f},{y+h} L{x+w-k*(1-level):.0f},{wy:.0f}Z" fill="{col}" stroke="none"/>' + extra
            + f'<path class="o n" d="M{x},{y} L{x+k:.0f},{y+h} L{x+w-k:.0f},{y+h} L{x+w},{y}"/>')
def bowl(cx, cy, rx, ry, f=STEEL, inner='#e4e8ee'): return el(cx, cy, rx, ry, f) + el(cx, cy, rx * .82, ry * .78, inner)
def pouch(cx, cy, r, f='#f3e9d2', rice=True):
    b = circ(cx, cy, r, f) + f'<path class="o" d="M{cx-r*.35},{cy-r*.8} L{cx},{cy-r*1.3} L{cx+r*.35},{cy-r*.8}" fill="{f}"/>'
    if rice: b += ''.join(dot(cx + dx * r, cy + dy * r, 2.5, '#caa86a') for dx, dy in ((-.3, .1), (.2, .3), (0, -.1), (.35, -.2), (-.2, .45)))
    return b
def books(x, y, w, n, h=34):
    cols = ['#d9534f', '#4a7fb5', '#5aa469', '#e0a030', '#8a5fb0']
    return ''.join(rect(x + (k % 2) * 6, y - (k + 1) * h, w, h, cols[k % 5], 3) + thin(x + 18, y - k * h - h / 2, x + w - 12, y - k * h - h / 2, '#fff6e0', 2) for k in range(n))
def packet(x, y, w=110, h=70, f='#e8d9a8'):
    return (f'<path class="o" d="M{x},{y+8} Q{x+w/2},{y-8} {x+w},{y+8} L{x+w},{y+h-8} Q{x+w/2},{y+h+8} {x},{y+h-8}Z" fill="{f}"/>'
            + ''.join(thin(x + 6, y + 14 + i * 5, x + 6, y + 8 + i * 5 + 4, INK, 2) for i in range(0)) + xs(x + w / 2, y + h / 2 + 6, 'packet', size=16))
def torch(x, y, s=1, rot=0, on=False):
    b = rect(-60, -16, 90, 32, '#d9534f', 6) + rect(30, -24, 38, 48, '#4a4f66', 6) + el(68, 0, 6, 20, '#fff3b8' if on else '#dde3ea') + rect(-30, -22, 20, 6, YEL, 2).replace('stroke-width', 'stroke-width')
    return g(b, x, y, s, rot)
def room_dark(): return rect(-10, -10, 820, 620, '#1d2140', 0).replace('class="o"', '')
def phone(x, y, w=150, h=290, scr='#1f2440'): return rect(x, y, w, h, '#33384f', 22) + rect(x + 12, y + 28, w - 24, h - 56, scr, 8)
def arr(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#a)"/>'
def steam(x, y, n=3, col='#c4ccd8'): return ''.join(wl([(x + k * 26 + 6 * math.sin(i / 8), y - i) for i in range(0, 60, 4)], col, 5) for k in range(n))
def cup(x, y, w=90, h=80, f=STEEL, fill=None, fcol='#fffaf0'):
    b = f'<path class="o" d="M{x},{y} L{x+10},{y+h} L{x+w-10},{y+h} L{x+w},{y}Z" fill="{f}"/>'
    if fill: b += f'<path d="M{x+3},{y+18} L{x+12},{y+h-4} L{x+w-12},{y+h-4} L{x+w-3},{y+18}Z" fill="{fcol}" stroke="none"/>'
    return b + el(x + w / 2, y, w / 2, 9, '#e4e8ee' if not fill else fcol)
def spoon(x, y, rot=-30, col='#fff3b8'): return g(rect(-4, 0, 8, 90, STEEL, 3) + el(0, -8, 18, 14, STEEL) + el(0, -8, 12, 8, col), x, y, 1, rot)
def notebook(x, y, w, h, lines=0):
    b = rect(x, y, w, h, '#fff', 6) + thin(x + 38, y, x + 38, y + h, '#e8593b', 2)
    for i in range(lines): b += thin(x + 12, y + 50 + i * 34, x + w - 12, y + 50 + i * 34, '#bfe3f5', 2)
    return b

U = 'sci.forces.balanced-forces.L5'
# finger under cardboard at crossing
put(U, 'setup.e2.3', ground(470, '#c9b17a') + poly([(230, 270), (420, 170), (610, 235), (550, 345), (300, 350)], '#e6c48a')
    + thin(230, 270, 550, 345, INK, 3) + thin(420, 170, 300, 350, INK, 3) + dot(402, 298, 8, RED)
    + rect(378, 306, 54, 250, '#f1b9a0', 26) + dashed([(150, 298), (680, 298)], GREEN, 3)
    + xs(155, 276, 'level', 'start', size=20) + xs(405, 150, 'cardboard shape', size=20) + xs(560, 420, 'lines cross here', 'start', size=19) + arr(555, 410, 418, 310, RED, 3))

U = 'sci.forces.direction-and-size.L5'
TRI = [(400, 110), (190, 480), (610, 480)]; CTR = (400, 357)
def floor_tri():
    return rect(-10, -10, 820, 620, '#e7d3a8', 0).replace('class="o"', '') + poly(TRI, '#fffdf5') + ''.join(circ(x, y, 12, RED) for x, y in TRI) + dot(*CTR, 7)
put(U, 'setup.e2.0', floor_tri() + xs(400, 80, 'three equal sides', size=22) + xs(400, 400, 'dot', size=20) + xs(130, 508, 'corner mark', size=19) + xs(670, 508, 'corner mark', size=19))
def chair(x, y, rot):
    return g(rect(-34, -30, 68, 60, '#8a5a2b', 6) + rect(-38, 18, 76, 14, '#5e3b17', 4) + ''.join(rect(sx * 30 - 4, sy * 24 - 4, 9, 9, '#3b2410', 2) for sx in (-1, 1) for sy in (-1, 1)), x, y, 1, rot)
def bands(L=0):
    return ''.join(f'<line x1="{x}" y1="{y}" x2="{CTR[0]}" y2="{CTR[1]}" stroke="#e8593b" stroke-width="7" stroke-linecap="round"/>' for x, y in TRI)
put(U, 'setup.e2.1', rect(-10, -10, 820, 620, '#e7d3a8', 0).replace('class="o"', '') + poly(TRI, '#fffdf5') + bands() + circ(*CTR, 16, '#fff') + circ(*CTR, 9, '#fffdf5')
    + chair(400, 82, 180) + chair(165, 500, 40) + chair(635, 500, -40) + xs(400, 330 - 44, 'ring', size=20) + xs(655, 130, 'band', 'start', size=20) + arr(650, 130, 520, 230, INK, 3))
def measure(x1, y1, x2, y2, lab, off=22):
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L * off, dx / L * off
    mx, my = (x1 + x2) / 2 + nx * 1.9, (y1 + y2) / 2 + ny * 1.9
    return thin(x1 + nx, y1 + ny, x2 + nx, y2 + ny, GREEN, 3) + thin(x1 + nx * .6, y1 + ny * .6, x1 + nx * 1.4, y1 + ny * 1.4, GREEN, 3) + thin(x2 + nx * .6, y2 + ny * .6, x2 + nx * 1.4, y2 + ny * 1.4, GREEN, 3) + xs(mx, my + 6, lab, size=20)
put(U, 'setup.e2.2', rect(-10, -10, 820, 620, '#e7d3a8', 0).replace('class="o"', '') + poly(TRI, '#fffdf5') + bands() + circ(*CTR, 16, '#fff') + dot(*CTR, 6)
    + chair(400, 82, 180) + chair(165, 500, 40) + chair(635, 500, -40) + measure(400, 357, 400, 150, '6 cm', -34).replace('6 cm', '6 cm')
    + measure(400, 357, 205, 465, '6 cm', 30) + measure(400, 357, 595, 465, '6 cm', -30) + xs(400, 545, 'ring stays on the dot', size=19))

U = 'sci.forces.flight.L5'
marks = lambda pts, col: ''.join(thin(x - 9, y - 9, x + 9, y + 9, col, 5) + thin(x - 9, y + 9, x + 9, y - 9, col, 5) for x, y in pts)
put(U, 'setup.e1.2', rect(-10, -10, 820, 330, '#e7d3a8', 0).replace('class="o"', '') + thin(90, 40, 90, 300, INK, 6) + xs(90, 330, 'start', size=19)
    + xs(100, 90, 'gentle', 'start', size=19, col=BLUE) + marks([(200, 100), (235, 115), (260, 105), (215, 125), (250, 130)], BLUE) + dashed([(120, 140), (700, 140)], GREY, 2)
    + xs(100, 205, 'firm', 'start', size=19, col=RED) + marks([(360, 230), (440, 245), (400, 260), (490, 235), (420, 285)], RED)
    + table(240, 350, (150, 150), [['gentle', 'firm']] + [['', '']] * 5, 40)
    + xs(150, 395, 'distance', size=19) + xs(150, 435, 'in each', size=19) + xs(150, 475, 'throw', size=19))
put(U, 'setup.e2.2', ground(520, '#d9c08a') + rect(40, 460, 170, 60, '#8a5a2b', 4)
    + circ(150, 300, 24, '#f6c744') + circ(150, 300, 9, '#d9a02b') + '<path class="o n" d="M150,276 C190,250 225,290 190,325 C160,355 120,335 130,305 C140,285 165,290 160,305" style="stroke:#e8593b;stroke-width:7"/>'
    + xs(150, 220, 'pencil', size=20) + xs(240, 400, 'strip curled round it', 'start', size=19) + arr(238, 392, 190, 340, INK, 3) + xs(150, 560, 'curl the strip', size=19)
    + rect(420, 400, 120, 60, '#8a5a2b', 4) + '<path class="o n" d="M440,398 C560,390 640,370 690,300" style="stroke:#e8593b;stroke-width:7"/>'
    + ''.join(arr(430, 330 + i * 26, 560, 330 + i * 26 - 6, BLUE, 2.5) for i in range(3)) + xs(630, 440, 'held at one end', size=19) + xs(520, 290, 'blow across', size=20, col=BLUE) + xs(520, 560, 'then blow', size=19))

U = 'sci.forces.normal-force.L5'
def tray_flat(x, y, w):  # side view of a steel tray: low box
    return f'<path class="o" d="M{x},{y} L{x+14},{y+26} L{x+w-14},{y+26} L{x+w},{y}Z" fill="{STEEL}"/>' + rect(x + 8, y - 6, w - 16, 8, '#e4e8ee', 3)
def scale_box(x, y, w=190, h=70, reading='500 g'):
    return rect(x, y, w, h, '#f4f6f8', 10) + rect(x + w / 2 - 44, y + 14, 88, 34, '#cfe9c8', 4) + xs(x + w / 2, y + 40, reading, size=20)
towel = lambda x, y, w, h: rect(x, y, w, h, '#4aa3df', 8) + ''.join(thin(x + 12, y + 14 + k * 18, x + w - 12, y + 14 + k * 18, '#fff6e0', 3) for k in range((h - 20) // 18))
put(U, 'setup.e1.0', ground(480, '#c9b17a') + towel(100, 430, 600, 50) + tray_flat(130, 404, 540) + rect(190, 392, 420, 12, '#3b3f55', 3)
    + scale_box(305, 322, 190, 72, '500 g') + packet(345, 258, 110, 66) + xs(400, 70, 'check: the reading is steady', size=22)
    + xs(150, 560, 'towel', 'start', size=20) + xs(330, 560, 'tray, mat', 'start', size=20) + xs(540, 560, 'scale, packet', 'start', size=20))
# tilted tray on books
put(U, 'setup.e1.1', ground(500, '#c9b17a') + books(540, 500, 120, 5, 34)
    + g(rect(0, -20, 520, 20, STEEL, 4) + rect(30, -30, 440, 10, '#3b3f55', 3) + rect(170, -110, 110, 80, '#f4f6f8', 8) + rect(180, -98, 90, 26, '#cfe9c8', 4) + rect(195, -158, 80, 48, '#e8d9a8', 6), 110, 500, 1, -19)
    + vruler(700, 330, 170, 10) + xs(718, 316, 'cm', size=18) + dashed([(70, 330), (540, 330)], GREY, 2)
    + arr(80, 500, 80, 335, GREEN, 3) + xs(100, 380, 'straight up', 'start', size=20) + xs(100, 405, 'from the table', 'start', size=20) + xs(400, 560, 'one end up on a stack of books', size=21))
put(U, 'setup.e1.3', rect(60, 30, 680, 540, '#fffdf5', 16) + dashed([(130, 470), (670, 360)], GREY, 3)
    + g(rect(-70, -45, 140, 90, '#e8d9a8', 8) + xs(0, 8, 'packet', size=20), 400, 300, 1, -11)
    + arr(400, 300, 400, 465, RED, 4) + xs(400, 500, 'pull of the Earth', size=21)
    + arr(400, 300, 400 + 150 * math.sin(math.radians(11)), 300 - 150 * math.cos(math.radians(11)), BLUE, 4) + xs(460, 120, 'normal force', size=21) + xs(460, 146, 'of the scale', size=18)
    + arr(400, 300, 400 + 190 * math.cos(math.radians(11)), 300 - 190 * math.sin(math.radians(11)), GREEN, 4) + xs(640, 245, 'friction', size=21) + xs(640, 270, 'along the tray', size=18))
put(U, 'setup.e2.0', ground(480, '#c9b17a') + scale_box(230, 390, 340, 90, '500 g').replace('88', '88') + packet(300, 310, 200, 90) + xs(400, 70, 'the reading is the starting point', size=22) + xs(400, 560, 'steady: 500 g', size=22))

U = 'sci.gravity.orbits.L5'
def thread(pts, col='#a0522d'): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
put(U, 'setup.e1.0', ground(440, '#d9c08a') + thread([(150, 230), (150, 330)]) + pouch(150, 330, 28) + xs(150, 400, 'satellite', size=20) + xs(150, 425, '2 spoons', size=17)
    + ''.join(pouch(330 + k * 100, 340, 40) + thread([(330 + k * 100, 300), (330 + k * 100, 250)]) for k in range(4)) + xs(430, 415, 'four loads, 4 spoons each', size=20)
    + spoon(150, 470, 70) + xs(640, 530, 'tablespoon', 'end', size=19) + g(rect(-4, 0, 8, 90, STEEL, 3) + el(0, -8, 22, 15, STEEL), 620, 470, 1, 80) + xs(420, 480, '', size=10))
put(U, 'setup.e1.1', ground(520, '#d9c08a') + rect(360, 170, 80, 240, '#4aa3df', 14) + rect(372, 170, 56, 240, '#e8f4fb', 0).replace('class="o"', '') + thin(372, 170, 372, 410, INK, 3) + thin(428, 170, 428, 410, INK, 3) + el(400, 170, 28, 8, '#e8f4fb')
    + thread([(400, 170), (400, 450)]) + thread([(400, 170), (480, 120), (560, 150)]) + pouch(570, 165, 26) + '<path class="o n" d="M400,450 q-18,10 -12,26 q8,12 24,0 q12,-14 -4,-24" style="stroke:#7b7f92;stroke-width:4"/>'
    + xs(570, 215, 'small pouch', size=20) + xs(180, 300, 'pen barrel', size=22) + arr(250, 295, 355, 295, INK, 3) + xs(540, 490, 'paper-clip hook', size=20) + arr(520, 480, 440, 468, INK, 3))
put(U, 'setup.e1.3', rect(250, 60, 130, 120, '#4aa3df', 14) + thin(260, 180, 260, 140, INK, 2).replace('stroke-width="2"', 'stroke-width="0"') + thread([(315, 180), (315, 520)])
    + '<path class="o n" d="M295,300 q-8,-20 20,-20 q28,0 20,20 q-6,14 -20,14" style="stroke:#7b7f92;stroke-width:5"/>' + xs(150, 100, 'barrel', size=22) + xs(150, 130, 'bottom', size=22)
    + vruler(430, 180, 140, 4, 30) + xs(470, 140, '2 cm', 'start', size=22) + arr(420, 180, 420, 288, GREEN, 3) + xs(270, 470, 'marker clip', 'end', size=20)
    + phone(560, 220, 190, 330, '#dff0e0') + xs(655, 400, '0:00.0', size=34) + xs(655, 450, 'stopwatch', size=19) + xs(655, 200, 'phone', size=20))
put(U, 'setup.e2.0', rect(60, 330, 680, 50, '#f4e7b8', 3) + ''.join(thin(80 + k * (640 / 8), 330, 80 + k * (640 / 8), 330 + (30 if k % 2 == 0 else 18), INK, 2) for k in range(9))
    + ''.join(xs(80 + k * 80, 410, str(k * 10), size=16) for k in range(9)) + xs(400, 450, 'centimetres', size=18)
    + thread([(80, 300), (720, 300)]) + pouch(80, 268, 26) + xs(80, 215, 'satellite pouch', 'start', size=20)
    + thin(80 + 35 * 8, 280, 80 + 35 * 8, 320, RED, 6) + thin(80 + 70 * 8 * 1, 280, 80 + 70 * 8, 320, RED, 6)
    + xs(80 + 35 * 8, 262, '35 cm', size=21, col=RED) + xs(80 + 70 * 8, 262, '70 cm', size=21, col=RED))

U = 'sci.habitats.water-habitats.L5'
def bucket(cx, top, bot, h, level_col, cap=True, cloudy=False, wat_top=None):
    wt = wat_top or top + 30
    b = f'<path class="o" d="M{cx-top},{h[0]} L{cx-bot},{h[1]} L{cx+bot},{h[1]} L{cx+top},{h[0]}Z" fill="#e8593b"/>'
    wlft = cx - top + (top - bot) * (wt - h[0]) / (h[1] - h[0]); wrgt = cx + top - (top - bot) * (wt - h[0]) / (h[1] - h[0])
    b += f'<path d="M{wlft+10:.0f},{wt} L{cx-bot+10},{h[1]-10} L{cx+bot-10},{h[1]-10} L{wrgt-10:.0f},{wt}Z" fill="{level_col}" stroke="none"/>'
    return b
put(U, 'setup.e1.1', rect(40, 60, 160, 200, '#bfe3f5', 4) + thin(120, 60, 120, 260, INK, 4) + thin(40, 160, 200, 160, INK, 4)
    + bucket(480, 190, 150, (170, 520), '#d4ecf8') + el(480, 495, 62, 16, '#fff') + el(480, 170, 190, 22, '#d4ecf8') + xs(480, 140, 'bucket full of clear water', size=22)
    + xs(250, 540, 'white cap on the bottom', 'end', size=20) + arr(255, 530, 420, 505, INK, 3) + xs(120, 290, 'window light', size=20))
put(U, 'setup.e1.2', bucket(480, 190, 150, (170, 520), '#efe9d9') + el(480, 170, 190, 22, '#efe9d9') + el(480, 498, 56, 14, '#fff').replace('fill="#fff"', 'fill="#fff" opacity=".35"')
    + spoon(240, 130, 120, '#fffaf0') + '<path d="M236,140 C240,170 238,200 240,236" fill="none" stroke="#9a917a" stroke-width="10" stroke-linecap="round"/><path d="M236,140 C240,170 238,200 240,236" fill="none" stroke="#fffaf0" stroke-width="6" stroke-linecap="round"/>' + xs(190, 70, '1 teaspoon of milk', size=21) + rect(520, 60, 14, 190, STEEL, 5) + el(527, 280, 44, 24, STEEL) + wl([(440 + i, 330 + 6 * math.sin(i / 6)) for i in range(0, 200, 6)], '#c9c1a8', 4) + arc(480, 380, 70, 20, 200)
    + xs(210, 420, 'stir 10 times', size=20) + xs(480, 560, 'water turns pale and cloudy', size=21), '#fff6e0')
put(U, 'setup.e2.0', rect(120, 90, 560, 330, '#ffffff', 3) + ground(420, '#d9c08a') + ''.join(tumbler(150 + k * 190, 270, 140, 200, .5, '#d8eef8') for k in range(3)) + xs(400, 70, 'three glasses, half full', size=24) + xs(400, 560, 'tap water at room temperature', size=21)
    + ''.join(thin(158 + k * 190, 370, 282 + k * 190, 370, '#7bbbdc', 2) for k in range(3)), '#fff6e0')
put(U, 'setup.e2.3', tumbler(230, 130, 340, 400, .78, '#d8eef8') + ''.join(rect(260 + k * 95, 148, 80, 70, '#e8f6fd', 12, 'opacity=".9"') for k in range(3))
    + ''.join(wl([(300 + k * 95 + 10 * math.sin(i / 14 + k), 220 + i) for i in range(0, 270, 6)], '#8a5a2b', 7) for k in range(3))
    + xs(400, 90, 'ice cubes on top, thin brown streams', size=21) + xs(620, 400, 'down!', 'start', size=26) + arr(615, 370, 615, 450, INK, 3))

U = 'sci.habitats.where-life-lives.L5'
sheetD = lambda x, y, L: rect(x, y, 160, 260, '#fffdf5', 4) + thin(x + 15, y + 50, x + 145, y + 50, INK, 5) + xs(x + 80, y + 140, L, size=60)
put(U, 'setup.e1.0', ''.join(sheetD(30 + k * 190, 60, 'ABCD'[k]) for k in range(4)) + ruler(130, 400, 540, 20, 40, lambda i: str(i * 5) if i % 2 == 0 else '', every=1) + xs(400, 480, 'ruler: 100 millimetres', size=22) + xs(400, 530, 'each line as long as the ruler shows', size=19))
put(U, 'setup.e1.4', rect(60, 90, 340, 230, '#fffdf5', 4) + thin(90, 150, 330, 150, INK, 5) + ruler(88, 160, 244, 20, 40, lambda i: str(i * 5) if i % 4 == 0 else '', every=2).replace('', '') + xs(230, 120, 'pencil line', size=21)
    + table(450, 100, (80, 100, 100), [['sheet', 'mm', 'gap']] + [[c, '', ''] for c in 'ABCD'], 52) + xs(230, 380, 'lay the ruler along the line', size=21) + xs(600, 400, '', size=10))
BOWLS = [(400, 300)]
put(U, 'setup.e2.0', rect(60, 40, 680, 520, '#bfe3f5', 10) + bowl(400, 280, 70, 70, '#9aa3b4', '#aab3c2') + xs(400, 280, 'upside', size=18) + xs(400, 302, 'down', size=18)
    + dashed([(400, 280), (160, 160)], GREY, 3) + dashed([(400, 280), (660, 220)], GREY, 3) + dashed([(400, 280), (330, 490)], GREY, 3)
    + ''.join(circ(x, y, 34, '#e4e8ee') + circ(x, y, 24, '#ffe9a8') for x, y in ((160, 160), (660, 220), (330, 490))) + xs(160, 215, 'lined bowl', size=19) + xs(660, 275, 'lined bowl', size=19) + xs(330, 545, 'lined bowl', size=19)
    + xs(130, 70, 'bedsheet on the floor', 'start', size=22))

U = 'sci.health.sleep.L5'
def axes(x0, y0, w, h): return thin(x0, y0, x0, y0 - h, INK, 4) + thin(x0, y0, x0 + w, y0, INK, 4)
put(U, 'setup.e1.3', rect(60, 70, 680, 470, '#fffdf5', 8) + axes(130, 470, 560, 330) + ''.join(thin(130 + 70 + k * 140, 470, 130 + 70 + k * 140, 478, INK, 3) + xs(200 + k * 140, 505, str(k + 1), size=22) for k in range(4)) + xs(410, 535, 'the four times', size=20)
    + wl([(200 + k * 140, y) for k, y in enumerate((170, 210, 320, 390))], BLUE, 6) + wl([(200 + k * 140, y) for k, y in enumerate((400, 350, 250, 160))], RED, 6) + ''.join(circ(200 + k * 140, y, 9, BLUE) + circ(200 + k * 140, y2, 9, RED) for k, (y, y2) in enumerate(zip((170, 210, 320, 390), (400, 350, 250, 160))))
    + xs(300, 120, 'dots', 'start', size=22, col=BLUE) + xs(420, 120, 'sleepiness', 'start', size=22, col=RED) + xs(710, 530, 'made-up shapes', 'end', size=17, col=GREY))

U = 'sci.how-we-know.fair-tests.L5'
put(U, 'setup.e1.0', notebook(40, 30, 720, 540) + xs(70, 80, 'Question:', 'start', size=24) + thin(190, 86, 720, 86, GREY, 2)
    + ''.join(rect(70 + k * 230, 110, 210, 150, '#fffdf5', 6) + xs(175 + k * 230, 140, h, size=21) + ''.join(thin(85 + k * 230, 175 + j * 28, 255 + k * 230, 175 + j * 28, '#bfe3f5', 2) for j in range(3)) for k, h in enumerate(('change', 'measure', 'keep the same')))
    + table(70, 310, (110,) * 6, [['', '', '', '', '', '']] * 5, 46) + xs(400, 285, 'table: six columns', size=19))
put(U, 'setup.e1.1', tumbler(300, 200, 200, 330, .06, '#a9d8f0') + rect(250, 170, 300, 22, '#f6c744', 4) + rect(380, 180, 40, 6, '#e8593b', 2).replace('class="o"', '') + rect(390, 192, 22, 335, '#fffdf5', 2)
    + vruler(560, 380, 150, 10) + xs(520, 370, 'ruler', size=20) + xs(300, 150, 'pencil across the top', size=21) + xs(130, 350, 'paper strip', size=21) + xs(130, 375, 'taped on', size=21) + arr(200, 350, 385, 350, INK, 3)
    + xs(650, 560, '1 cm of water', size=21) + arr(640, 545, 505, 520, INK, 3))
env = lambda x, y: rect(x, y, 220, 140, '#f4ecd0', 8) + f'<path class="o n" d="M{x},{y} L{x+110},{y+80} L{x+220},{y}"/>' + circ(x + 110, y + 80, 18, RED) + xs(x + 110, y + 87, 'key', size=15, col='#fff')
put(U, 'setup.e1.3', ''.join(rect(60 + k * 80, 90, 56, 290, '#fffdf5', 4) + xs(88 + k * 80, 230, 'ABC'[k], size=40) for k in range(3)) + env(460, 150) + xs(570, 330, 'sealed envelope', size=22) + xs(570, 358, 'with the key inside', size=19) + xs(180, 440, 'three kinds of paper', size=22) + xs(400, 70, 'the helper keeps the key', size=22))
put(U, 'setup.e2.0', ground(450, '#e7d3a8') + books(80, 450, 130, 3, 34) + g(rect(0, -14, 430, 14, '#8a5a2b', 3), 100, 348, 1, 13)
    + dashed([(150, 349), (150, 349)], INK, 1) + circ(163, 328, 14, '#4aa3df') + thin(136, 340, 190, 355, RED, 4) + xs(250, 300, 'pencil line', size=20) + arr(240, 308, 190, 338, INK, 3)
    + xs(300, 220, 'book as ramp', size=22) + xs(620, 430, 'tiled floor', size=22) + xs(130, 560, '5 to 8 cm high', size=20) + arr(60, 450, 60, 350, GREEN, 3).replace('<line', '<line') + xs(320, 520, 'marble let go from the line', size=21))
put(U, 'setup.e2.1', ''.join(rect(40, 60 + k * 175, 120, 130, '#8a5a2b', 4).replace('<rect', '<rect') + xs(100, 130 + k * 175, 'ramp', size=22) for k in range(3))
    + rect(160, 60, 600, 130, '#dfe6f0', 4) + ''.join(thin(160 + j * 60, 60, 160 + j * 60, 190, '#aab3c2', 2) for j in range(1, 10)) + thin(160, 125, 760, 125, '#aab3c2', 2) + xs(460, 215, 'tiled floor', size=20)
    + rect(160, 235, 600, 130, '#a9794a', 4) + ''.join(thin(165 + j * 12, 245, 165 + j * 12, 355, '#7b5a35', 2) for j in range(49)) + xs(460, 390, 'doormat', size=20)
    + rect(160, 410, 600, 130, '#f4e6d0', 4) + ''.join(wl([(165 + i, 430 + 22 * k + 4 * math.sin(i / 9)) for i in range(0, 590, 10)], '#d9b98a', 5) for k in range(5)) + xs(460, 565, 'folded towel', size=20)
    + ''.join(circ(190, 90 + k * 175 + 60 * 0, 12, '#4aa3df') for k in range(1)) + ''.join(arr(180, 125 + k * 175, 300, 125 + k * 175, BLUE, 2.5) for k in range(3)))
numline = lambda y: thin(80, y, 720, y, INK, 4) + ''.join(thin(80 + k * 80, y - 8, 80 + k * 80, y + 8, INK, 3) + xs(80 + k * 80, y + 32, str(k), size=18) for k in range(9))
dots = lambda xs_, y: ''.join(circ(80 + x * 80, y - 14 - 24 * h, 11, BLUE) for x, h in xs_)
put(U, 'setup.e2.3', numline(270) + numline(520) + dots([(3.4, 0), (3.5, 1), (3.5, 2), (3.6, 0), (3.6, 1), (3.7, 0), (3.7, 1), (3.8, 0)], 270) + dots([(1, 0), (2.2, 0), (3, 0), (4.4, 0), (5.3, 0), (6.1, 0), (7.4, 0), (4.6, 1)], 520)
    + xs(60, 70, 'surface 1: dots close together', 'start', size=22) + xs(60, 330, 'surface 2: dots spread out', 'start', size=22) + xs(60, 390, '', size=10) + circ(7 * 80 + 80, 256, 11, BLUE) + arr(690, 190, 696, 235, INK, 2.5).replace('<line', '<line') + xs(660, 180, 'one dot alone', size=19))

U = 'sci.india.national-identity.L5'
put(U, 'setup.e1.0', ground(500, '#d9c08a') + rect(120, 170, 520, 250, '#b07a4a', 10) + rect(140, 190, 480, 210, '#c18f5e', 6) + xs(200, 280, '10', size=64, col='#6b4a2e') + rect(400, 240, 190, 110, '#e8d4b0', 4)
    + ''.join(thin(412, 262 + k * 20, 578, 262 + k * 20, '#6b4a2e', 3) for k in range(4)) + xs(380, 460, 'language panel', size=21) + arr(430, 440, 480, 360, INK, 3)
    + circ(520, 220, 62, 'rgba(255,255,255,.35)') + thin(565, 265, 640, 340, '#5e3b17', 14) + xs(400, 90, 'ten-rupee note, flat, in good light', size=23) + xs(640, 190, 'magnifier', size=20))
U = 'sci.life-chemistry.enzymes.L5'
put(U, 'setup.e1.2', ground(520, '#d9c08a') + rect(40, 90, 280, 430, '#f4f6f8', 14) + rect(60, 110, 240, 390, '#dff0f8', 8) + thin(60, 300, 300, 300, INK, 3) + rect(280, 250, 10, 70, STEEL, 4)
    + el(180, 292, 70, 12, '#fff') + el(180, 286, 44, 22, '#f2c44a') + xs(180, 270, 'D', size=26) + xs(180, 70, 'fridge', size=24)
    + tumbler(470, 250, 190, 250, .8, '#d9eef8') + steam(500, 240, 4) + spoon(560, 330, 40, '#f2c44a').replace('<g', '<g') + el(560, 330, 38, 13, '#f2c44a', 40) + xs(625, 300, 'E', 'start', size=30) + xs(570, 545, 'just-boiled water', size=21) + xs(570, 70, 'slice E on a spoon', size=22))
U = 'sci.life-chemistry.molecules-of-life.L5'
names = ['rice', 'oil', 'egg', 'dal', 'milk', 'ghee', 'aloo', 'sugar']
sq = lambda x, y, lab='', s=76: rect(x, y, s, s, '#fffdf5', 4) + (xs(x + s / 2, y + s / 2 + 5, lab, size=17) if lab else '')
put(U, 'setup.e1.0', rect(10, 120, 780, 320, '#d9c08a', 10) + ''.join(sq(40 + c * 90, 150 + r * 130, names[c]) for r in range(2) for c in range(8))
    + xs(400, 80, '16 squares: each food written on two', size=23) + xs(400, 500, 'pencil names', size=20))
put(U, 'setup.e1.2', rect(10, 200, 780, 200, '#d9c08a', 10) + ''.join(sq(40 + c * 90, 262, '') for c in range(8)) + clock(400, 120, 50, .33) + xs(400, 460, 'wait 20 minutes while the squares dry', size=22))
def pan(x, y, rot=0, milk=True):
    return g(rect(-70, -40, 140, 70, '#7b7f92', 8) + rect(70, -24, 90, 14, '#3b3f55', 4) + (rect(-60, -34, 120, 10, '#fffaf0', 3) if milk else ''), x, y, 1, rot)
put(U, 'setup.e2.0', ground(500, '#d9c08a') + steam(390, 190, 3) + pan(400, 250, -14) + '<path d="M334,272 C330,330 342,380 348,418" fill="none" stroke="#9a917a" stroke-width="12" stroke-linecap="round"/><path d="M334,272 C330,330 342,380 348,418" fill="none" stroke="#fffaf0" stroke-width="8" stroke-linecap="round"/>'
    + ''.join(cup(300 + k * 140, 420, 100, 80) for k in range(3)) + xs(560, 190, 'pan of hot milk', size=21) + xs(500, 560, 'stove switched off first', size=21))
put(U, 'setup.e2.1', ground(480, '#d9c08a') + ''.join(cup(90 + k * 230, 330, 130, 110, STEEL, True) + xs(155 + k * 230, 530, 'ABC'[k], size=34) for k in range(3))
    + g(rect(-4, 0, 8, 90, STEEL, 3) + el(0, -8, 20, 14, STEEL) + el(0, -8, 14, 9, '#ffe14a'), 190, 160, 1, 25) + xs(190, 100, 'lemon juice', size=21)
    + g(rect(-4, 0, 8, 90, STEEL, 3) + el(0, -8, 20, 14, STEEL) + el(0, -8, 14, 9, '#e8dcc8'), 430, 160, 1, 25) + xs(430, 100, 'vinegar', size=21) + xs(655, 100, 'nothing', size=21))
lumps = lambda x, y: ''.join(circ(x + dx, y + dy, 9, '#fffdf5') for dx, dy in ((-20, 0), (6, 10), (22, -4), (-4, -12), (28, 14)))
put(U, 'setup.e2.2', ground(480, '#d9c08a') + ''.join(cup(90 + k * 230, 300, 130, 110, STEEL, True, '#f6f0df') + xs(155 + k * 230, 530, 'ABC'[k], size=34) for k in range(3))
    + lumps(155, 380) + lumps(385, 380) + clock(400, 140, 46, .4) + xs(400, 70, 'watch for 10 minutes', size=22))
put(U, 'setup.e2.3', ground(500, '#d9c08a') + bowl(400, 440, 150, 50, STEEL, '#fff3b8') + '<path class="o" d="M270,300 Q400,500 530,300Z" fill="#f4ecd8"/>' + lumps(400, 350)
    + ''.join(thin(380 + k * 20, 400, 380 + k * 20, 430, '#e2cf6a', 4) for k in range(3)) + xs(400, 90, 'cloth holds the white lumps', size=22) + xs(400, 560, 'clear yellowish liquid below', size=22) + arr(560, 150, 480, 330, INK, 3) + xs(600, 140, 'lumps', size=20))

U = 'sci.light.light-fingerprints.L5'
put(U, 'setup.e1.0', ground(500, '#d9c08a') + rect(200, 100, 340, 340, '#1f2440', 6) + rect(366, 170, 8, 200, '#fff6e0', 0).replace('class="o"', '')
    + vruler(610, 150, 200, 10) + xs(645, 140, 'cm', size=18) + xs(400, 70, 'black card with one thin slit', size=22) + xs(300, 480, 'about 1 mm wide, 3 cm long', size=20) + arr(335, 470, 368, 400, INK, 3)
    + g(rect(0, -8, 110, 16, '#e8593b', 5) + rect(100, -6, 60, 12, STEEL, 3), 560, 540, 1, -15) + xs(680, 570, 'craft knife', size=19))
put(U, 'setup.e2.0', rect(150, 150, 220, 300, '#1f2440', 4) + rect(430, 150, 220, 300, '#1f2440', 4) + rect(370, 150, 60, 300, '#fffdf5', 0).replace('class="o"', '')
    + ruler(330, 480, 140, 14, 30, None) + xs(400, 100, 'gap of 5 millimetres', size=24) + xs(400, 560, 'ruler beside the gap', size=20)
    + thin(370, 130, 370, 150, INK, 3) + thin(430, 130, 430, 150, INK, 3) + xs(260, 310, 'black strip', size=20, col='#fff6e0') + xs(540, 310, 'black strip', size=20, col='#fff6e0'))
put(U, 'setup.e2.1', rect(-10, -10, 820, 620, '#1d2140', 0).replace('class="o"', '') + torch(120, 300, 1.2, 0, True) + '<polygon points="215,290 330,270 330,330 215,310" fill="#fff3b8" opacity=".5"/>'
    + rect(330, 190, 22, 100, '#1a1a2a', 2) + rect(330, 310, 22, 100, '#1a1a2a', 2) + '<polygon points="352,290 520,270 520,330 352,310" fill="#fff3b8" opacity=".35"/>'
    + circ(570, 300, 85, '#3b3f55') + circ(570, 300, 14, '#1d2140') + ''.join(f'<path d="M{570+30*math.cos(a):.0f},{300+30*math.sin(a):.0f} L{570+78*math.cos(a):.0f},{300+78*math.sin(a):.0f}" stroke="{c}" stroke-width="9" opacity=".85"/>' for a, c in ((-.5, '#e8593b'), (-.3, '#f6c744'), (-.1, '#7ab648'), (.1, '#4aa3df'), (.3, '#8a5fb0'))) + xs(570, 420, 'disc', size=21, col='#fff6e0') + xs(340, 170, 'gap', size=21, col='#fff6e0') + xs(120, 400, 'torch', size=21, col='#fff6e0') + xs(570, 190, 'colours', size=21, col='#fff6e0'))

U = 'sci.light.what-is-light.L5'
put(U, 'setup.e1.0', rect(-10, -10, 820, 620, '#1d2140', 0).replace('class="o"', '') + rect(60, 330, 680, 60, '#8a5a2b', 4) + torch(300, 305, 1.4, 0, False)
    + el(392, 305, 18, 34, '#d8dde6') + circ(404, 305, 3, '#fff3b8') + xs(417, 230, 'tiny hole in the foil', size=21, col='#fff6e0') + arr(417, 240, 417, 295, '#fff6e0', 3)
    + xs(300, 450, 'torch lamp wrapped in kitchen foil', size=22, col='#fff6e0') + xs(400, 520, 'dark room, torch on a table at the far end', size=21, col='#fff6e0'))
put(U, 'setup.e1.2', rect(-10, -10, 820, 620, '#1d2140', 0).replace('class="o"', '') + circ(400, 300, 26, '#fff8d0').replace('class="o"', 'class="o" style="stroke:none"')
    + ''.join(circ(400 + dx * k * 70, 300 + dy * k * 58, 13 - 2 * k, '#fff3b8').replace('class="o"', 'class="o" style="stroke:none"') for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) for k in (1, 2, 3, 4)).replace('', '')
    + xs(400, 585, 'one bright dot, a cross of smaller spots', size=22, col='#fff6e0'))

U = 'sci.magnets.electricity-from-magnets.L5'
def motor(x, y, s=1, rot=0):
    return g(rect(-60, -34, 120, 68, '#8f98a8', 10) + rect(60, -8, 50, 16, STEEL, 3) + rect(-80, -26, 20, 14, '#d9a02b', 2) + rect(-80, 12, 20, 14, '#d9a02b', 2), x, y, s, rot)
put(U, 'setup.e1.2', ground(470, '#d9c08a') + motor(190, 380, 1) + wl([(110, 354), (60, 330), (90, 300), (130, 330), (95, 360), (110, 396)], RED, 6) + xs(200, 160, 'case 2: wires twisted together', size=21)
    + motor(590, 380, 1) + wl([(510, 354), (470, 300), (420, 300)], RED, 6) + wl([(510, 396), (470, 440), (420, 440)], '#3b3f55', 6)
    + circ(420, 370, 34, '#ffe14a') + '<path class="o n" d="M420,336 L420,300 M420,404 L420,440"/>' + xs(420, 375, 'LED', size=19) + xs(590, 160, 'case 3: LED on the wires', size=21), '#fff6e0')
flag = lambda x, y, col: thin(x, y, x, y - 70, INK, 4) + poly([(x, y - 70), (x + 50, y - 55), (x, y - 40)], col)
put(U, 'setup.e2.0', rect(0, 400, 800, 200, '#d9a76a', 0).replace('class="o"', '')
    + motor(300, 330, 1) + motor(300, 480, 1)
    + wl([(220, 316), (180, 316), (180, 466), (220, 466)], RED, 6) + wl([(220, 344), (160, 344), (160, 494), (220, 494)], '#3b3f55', 6)
    + flag(410, 330, RED) + flag(410, 480, BLUE) + xs(560, 330, 'paper flag', size=20) + xs(560, 480, 'paper flag', size=20)
    + xs(400, 70, 'two motors taped down, shafts off the table edge', size=21) + xs(400, 560, 'two wires join the terminals', size=21))

U = 'sci.sound.doppler-and-shock.L5'
def trayTop(x, y, w, h, water=True): return rect(x, y, w, h, STEEL, 24) + (rect(x + 18, y + 18, w - 36, h - 36, '#b9e2f5', 14) if water else '')
put(U, 'setup.e1.0', rect(110, 130, 580, 380, '#4aa3df', 12) + ''.join(thin(125, 150 + k * 22, 675, 150 + k * 22, '#fff6e0', 3) for k in range(16)) + trayTop(170, 170, 460, 300)
    + xs(400, 100, 'wide steel tray on a folded towel', size=23) + xs(400, 330, 'still water, about 1 cm deep', size=22) + xs(400, 560, 'wait until the water is still', size=21))
put(U, 'setup.e1.1', ground(60, '#e7d3a8').replace('class="o"', 'class="o" style="stroke:none"') + rect(-10, -10, 820, 620, '#e7d3a8', 0).replace('class="o"', '') + trayTop(230, 170, 400, 280)
    + torch(110, 310, 1, 0, True) + '<polygon points="180,300 230,290 630,285 630,335 230,328 180,318" fill="#fff3b8" opacity=".5"/>'
    + ruler(230, 490, 400, 20, 36, None) + xs(430, 560, 'ruler beside the tray', size=21) + xs(110, 250, 'torch lying low', size=21) + xs(430, 130, 'light skims across the water', size=22))
put(U, 'setup.e1.2', rect(-10, -10, 820, 620, '#e7d3a8', 0).replace('class="o"', '') + trayTop(120, 100, 560, 400) + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#4aa3df" stroke-width="4"/>' for r in (30, 65, 100, 135, 170))
    + rect(385, 300, 32, 220, '#f1b9a0', 16).replace('<rect', '<rect') + xs(400, 560, 'tap the same place, about three times a second', size=21) + xs(690, 330, 'rings', 'start', size=20) + xs(60, 330, 'finger', 'start', size=20))
put(U, 'setup.e2.0', rect(-10, -10, 820, 620, '#e7d3a8', 0).replace('class="o"', '') + trayTop(130, 160, 540, 300) + ruler(110, 290, 580, 29, 40, None)
    + rect(180, 150, 14, 24, RED, 2) + rect(606, 150, 14, 24, GREEN, 2) + xs(187, 135, 'start', size=20) + xs(613, 135, 'finish', size=20) + xs(400, 520, 'width: rim to rim', size=22) + arr(150, 500, 130, 500, INK, 0.1) * 0)

U = 'sci.sound.noise-and-ears.L5'
put(U, 'setup.e1.1', notebook(60, 30, 680, 540) + xs(400, 80, 'Noise table', size=26) + table(110, 110, (60, 260, 140, 140), [['#', 'place', 'my guess', 'measured']] + [[str(k + 1), '', str(g_), ''] for k, g_ in enumerate((40, 70, 55, 85, 60, 45, 75, 65))], 46, size=19)
    + xs(400, 560, 'guess first, in pencil', size=20))
spk = lambda x, y, s=1: g(rect(0, 0, 90, 140, '#3b3f55', 10) + circ(45, 45, 24, '#8f98a8') + circ(45, 100, 14, '#8f98a8'), x, y, s)
phn = lambda x, y, s=1: g(rect(0, 0, 70, 130, '#33384f', 12) + rect(8, 14, 54, 100, '#cfe9c8', 4), x, y, s)
put(U, 'setup.e2.1', ground(300, '#e7d3a8') + spk(40, 130) + phn(480, 135) + ruler(40, 290, 520, 26, 36, None) + arr(130, 255, 478, 255, GREEN, 3) + arr(478, 255, 130, 255, GREEN, 3) + xs(305, 240, '100 cm', size=24)
    + xs(150, 365, 'phone moved to 100 cm', 'start', size=20) + xs(190, 410, 'then back, speaker volume three clicks lower', 'start', size=21)
    + ''.join(rect(180 + k * 44, 430, 34, 100, BLUE if k < 7 else '#fffdf5', 4) for k in range(10)) + xs(180 + 8.5 * 44, 560, '3 clicks lower', size=21) + arr(480 + 150 - 120, 420, 600 - 130 + 40, 420, RED, 0.1) * 0)
bar3 = lambda y, label, barr: spk(40, y) + phn(600, y + 5) + barr + xs(400, y + 175, label, size=22)
put(U, 'setup.e2.2', ground(600, '#e7d3a8').replace('class="o"', 'class="o" style="stroke:none"')
    + spk(30, 30, .8) + phn(650, 40, .8) + rect(160, 55, 8, 110, '#fffdf5', 1).replace('width="8"', 'width="10"') + xs(400, 210, 'standing sheet of paper', size=20)
    + spk(30, 230, .8) + phn(650, 240, .8) + ''.join(rect(150 + (k % 2) * 6, 240 + k * 26, 100, 26, ['#d9534f', '#4a7fb5', '#5aa469', '#e0a030'][k], 3) for k in range(4)) + xs(400, 410, 'wall of books', size=20)
    + spk(30, 430, .8) + phn(650, 440, .8) + g(rect(0, 0, 80, 100, '#8a5fb0', 14) + ''.join(thin(8, 20 + k * 18, 72, 20 + k * 18, '#c9aee0', 3) for k in range(4)), 160, 450) + xs(400, 590, 'folded blanket, close to the speaker', size=20))
put(U, 'setup.e2.3', notebook(30, 40, 740, 510) + table(70, 100, (130, 120, 120, 110), [['barrier', 'no barrier', 'barrier on', 'drop'], ['paper', '', '', ''], ['books', '', '', ''], ['blanket', '', '', '']], 50, size=17)
    + ''.join(rect(570 + k * 55, 410 - h, 40, h, c, 3) + xs(590 + k * 55, 440, n, size=15) for k, (h, c, n) in enumerate(((50, BLUE, 'paper'), (110, GREEN, 'books'), (190, ORG, 'blanket'))))
    + thin(560, 410, 740, 410, INK, 3) + xs(650, 100 + 0, '', size=10) + xs(650, 490, 'one bar for each change', size=17) + xs(400, 520, 'made-up bars: the biggest drop has the longest bar', size=18, col=GREY))

U = 'sci.sound.sound-moves.L5'
put(U, 'setup.e2.2', rect(0, 0, 800, 480, '#fff6e0', 0).replace('class="o"', '') + rect(0, 460, 800, 140, '#d9a76a', 0).replace('class="o"', '') + thin(0, 460, 800, 460, INK, 4)
    + g(rect(0, 0, 110, 14, '#8a5a2b', 3) + rect(6, 14, 10, 90, '#8a5a2b', 2) + rect(94, 14, 10, 90, '#8a5a2b', 2) + rect(-4, -110, 14, 110, '#8a5a2b', 3), 160, 350)
    + '<path class="o" d="M130,330 Q200,250 290,330 L300,455 L130,455 Z" fill="#8a5fb0"/>' + ''.join(thin(150 + k * 30, 330 + (k % 2) * 20, 150 + k * 30, 450, '#c9aee0', 3) for k in range(5)) + xs(210, 235, 'quilt over a chair', size=21)
    + ''.join(el(520 + dx, 430 - dy, 70, 26, c) for dx, dy, c in ((0, 0, '#e8593b'), (110, 0, '#4aa3df'), (50, 40, '#f6c744'), (-60, 40, '#7ab648'))) + xs(560, 330, 'cushions piled on the floor', size=21)
    + xs(400, 70, 'the same room, with soft things added', size=24) + xs(400, 560, 'strike again and listen', size=21))
U = 'sci.sound.waves.L5'
put(U, 'setup.e1.2', ground(480, '#d9c08a') + phone(60, 110, 230, 360, '#dff0e0') + xs(175, 300, '524', size=70) + xs(175, 350, 'Hz', size=34) + xs(175, 190, 'tuner', size=22) + xs(175, 90, 'phone', size=22)
    + rect(380, 330, 330, 120, '#c9a46a', 6) + el(710, 390, 22, 60, '#b08850') + el(710, 390, 12, 40, '#6b4a2e') + xs(545, 300, 'tube', size=22) + xs(400, 560, 'the phone reads the pitch of the pop', size=22)
    + ''.join(f'<path d="M{330+k*18},{340+0} Q{340+k*18},{390} {330+k*18},{440}" fill="none" stroke="{GREY}" stroke-width="3"/>' for k in range(0)))

U = 'sci.states.crystals.L5'
put(U, 'setup.e2.0', rect(-10, -10, 820, 620, '#1d2140', 0).replace('class="o"', '') + books(80, 500, 220, 5, 34) + torch(190, 300, 1, 0, True) + rect(255, 255, 14, 90, '#e8d9a8', 2) + rect(263, 292, 4, 16, '#1d2140', 0).replace('class="o"', '')
    + '<polygon points="269,295 700,260 700,340 269,305" fill="#fff3b8" opacity=".25"/>' + xs(440, 220, 'card with one small hole', size=21, col='#fff6e0') + xs(200, 560, 'torch on books at eye height', size=20, col='#fff6e0') + xs(500, 440, 'dark room', size=22, col='#fff6e0'))
def panel(x, body): return rect(x, 130, 230, 300, '#1d2140', 8) + body
put(U, 'setup.e2.2', panel(20, ''.join(circ(135 + dx * 44 * k, 280 + dy * 44 * k, 8 - k, '#fff3b8').replace('class="o"', 'class="o" style="stroke:none"') for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) for k in (1, 2)) + circ(135, 280, 14, '#fff8d0').replace('class="o"', 'class="o" style="stroke:none"'))
    + panel(285, ''.join(circ(400 + (c - 3 + (r % 2) * .5) * 30, 190 + r * 30, 7, '#fff3b8').replace('class="o"', 'class="o" style="stroke:none"') for r in range(7) for c in range(6)))
    + panel(550, f'<defs><radialGradient id="gl"><stop offset="0" stop-color="#fff8d0"/><stop offset="1" stop-color="#1d2140"/></radialGradient></defs><circle cx="665" cy="280" r="95" fill="url(#gl)"/>')
    + xs(135, 470, 'a cross of spots', size=21) + xs(400, 470, 'a pattern of close spots', size=21) + xs(665, 470, 'a plain glow', size=21) + xs(400, 80, 'what you see for each cloth', size=24))

U = 'sci.states.gas-laws.L5'
def syringe(x, y, L=480):
    return rect(x, y, L, 60, '#e8f4fb', 6) + rect(x - 90, y + 22, 90, 16, STEEL, 3) + rect(x - 110, y + 6, 20, 48, STEEL, 4) + rect(x + L, y + 22, 40, 16, '#e8f4fb', 3)
put(U, 'setup.e1.1', syringe(190, 250) + ''.join(thin(190 + k * 48, 250, 190 + k * 48, 250 + (30 if k % 5 == 0 else 18), INK, 2) for k in range(11)) + ''.join(xs(190 + k * 48, 340, str(k), size=18) for k in range(0, 11, 2))
    + xs(430, 375, 'millilitres', size=19) + ruler(190, 440, 480, 24, 40, None) + dashed([(190, 310), (190, 440)], GREY, 2) + dashed([(670, 310), (670, 440)], GREY, 2) + xs(430, 520, 'length from 0 to 10 mL, in cm', size=22) + xs(400, 130, 'syringe barrel', size=24))
put(U, 'setup.e1.2', notebook(60, 40, 680, 500) + xs(400, 90, 'my recording sheet', size=26) + table(130, 120, (190, 130, 130, 130), [['plunger (mL)', 'reading 1', 'reading 2', 'reading 3']] + [[str(v), '', '', ''] for v in (10, 8, 6, 5, 4)], 58, size=19))
put(U, 'setup.e2.0', ground(500, '#d9c08a') + rect(170, 300, 120, 200, '#bfe3f5', 20) + rect(205, 240, 50, 70, '#bfe3f5', 6) + wl([(230, 235), (230, 330)], '#e8593b', 9) + '<path class="o n" d="M230,235 Q230,200 270,200 L560,200" style="stroke:#e8593b;stroke-width:9"/>'.replace('stroke:#e8593b;stroke-width:9', 'stroke:#1f2440;stroke-width:14') + '<path d="M230,235 Q230,200 270,200 L560,200" fill="none" stroke="#e8593b" stroke-width="8" stroke-linecap="round"/>'
    + rect(200, 232, 60, 22, '#a9794a', 8) + ruler(260, 215, 400, 20, 36, None).replace('', '') + xs(180, 150, 'thick ring of clay', size=21) + arr(200, 160, 226, 228, INK, 3) + xs(540, 170, 'straw lies along the ruler', size=21) + xs(230, 555, 'small plastic bottle', size=20))

U = 'sci.states.liquids-up-close.L5'
put(U, 'setup.e2.1', ground(520, '#e7d3a8').replace('class="o"', 'class="o" style="stroke:none"') + rect(-10, -10, 820, 620, '#e7d3a8', 0).replace('class="o"', '') + bowl(400, 320, 280, 200, STEEL, '#b9e2f5') + circ(400, 320, 5, '#fff') + g(rect(0, 0, 8, 220, '#e0b96a', 3), 520, 130, 1, 35)
    + xs(400, 80, 'a rice-grain crumb on the middle of the water', size=22) + xs(620, 230, 'toothpick', size=20) + xs(400, 580, 'bowl of water, from above', size=20) + arr(330, 400, 396, 328, INK, 3) + xs(300, 420, 'crumb', size=20))

U = 'sci.story-of-universe.dark-matter-and-energy.L5'
coin = lambda x, y, c='#d9a02b': el(x, y, 28, 9, c)
put(U, 'setup.e1.3', ground(500, '#d9c08a') + f'<polygon class="o" points="380,500 420,500 400,470" fill="#e8c44a"/>' + g(rect(-300, -16, 600, 16, YEL, 3) + ''.join(thin(-300 + k * 60, -16, -300 + k * 60, -6, INK, 2) for k in range(11)), 400, 470, 1, 0)
    + ''.join(coin(140, 450 - k * 10) for k in range(4)) + ''.join(coin(630, 450 - k * 10) for k in range(2)) + xs(140, 380, 'more coins', size=20) + xs(630, 400, 'two coins', size=20) + xs(400, 530, 'pencil', size=20)
    + dashed([(400, 440), (400, 300)], GREY, 2) + dashed([(630, 440), (630, 300)], GREY, 2) + arr(400, 320, 625, 320, GREEN, 3) + xs(515, 305, 'measure this', size=21) + xs(400, 90, 'move the two-coin stack until it balances', size=23))

U = 'sci.story-of-universe.fate-of-universe.L5'
TA = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]; TB = [10, 11, 12.2, 13.6, 15.5, 18, 22, 28, 38, 55]; TC = [10, 10.9, 11.6, 12.1, 12.2, 11.8, 10.5, 8, 4, 0]
tb = lambda y, name, vals: xs(40, y + 30, 'Table ' + name, 'start', size=22) + table(40, y + 44, [64] + [66] * 10, [['time'] + [str(k) for k in range(10)], ['gap'] + [str(v) for v in vals]], 44, size=17)
put(U, 'setup.e1.0', notebook(15, 15, 770, 570) + tb(40, 'A', TA) + tb(220, 'B', TB) + tb(400, 'C', TC))
def gridsheet(x):
    b = rect(x, 100, 240, 400, '#fffdf5', 4)
    for k in range(1, 12): b += thin(x + k * 20, 100, x + k * 20, 500, '#c8e0ec', 1.5)
    for k in range(1, 20): b += thin(x, 100 + k * 20, x + 240, 100 + k * 20, '#c8e0ec', 1.5)
    b += thin(x + 30, 450, x + 30, 135, '#5a5a66', 4) + thin(x + 30, 450, x + 220, 450, '#5a5a66', 4)
    return b + xs(x + 125, 480, 'time', size=19) + xs(x + 36, 125, 'gap', 'start', size=19)
put(U, 'setup.e1.1', ''.join(gridsheet(25 + k * 260) for k in range(3)) + xs(400, 70, 'the same axes on three sheets', size=24) + xs(400, 560, 'time across, gap up', size=22))

U = 'sci.the-very-small.particle-zoo.L5'
qcard = lambda x, y, kind: rect(x, y, 100, 140, '#ffe9a8' if kind == 'up' else '#cfe3f5', 8) + xs(x + 50, y + 50, kind, size=28) + xs(x + 50, y + 100, '+2/3' if kind == 'up' else '\u22121/3', size=30, col=RED if kind == 'up' else BLUE)
put(U, 'setup.e1.0', ground(500, '#d9c08a').replace('class="o"', 'class="o" style="stroke:none"') + ''.join(qcard(70 + k * 220, 90, 'up') for k in range(0)) + ''.join(qcard(40 + k * 125, 120, 'up') for k in range(3)) + ''.join(qcard(425 + k * 125, 120, 'down') for k in range(3))
    + xs(215, 330, '3 up cards', size=26) + xs(600, 330, '3 down cards', size=26) + xs(400, 420, 'write the charge on every card', size=22) + xs(400, 70, 'six paper cards', size=24))
put(U, 'setup.e1.1', ''.join(qcard(70 + k * 140, 120, 'down' if k == 2 else 'up') for k in range(3)) + xs(400, 460, '+2/3 + 2/3 \u2212 1/3 = +1', size=36) + xs(400, 70, 'a group of three: up, up, down', size=24))
put(U, 'setup.e1.2', notebook(80, 30, 640, 540) + xs(400, 80, 'groups of quarks', size=26) + table(150, 110, (240, 240), [['group', 'charge']] + [[a, b] for a, b in (('up up down', '+1'), ('up down down', '0'), ('up up up', '+2'), ('down down down', '\u22121'), ('up down', '+1/3'), ('up up down down', '+2/3'))], 56, size=21)
    + xs(400, 545, 'groups of three, two and four', size=19, col=GREY))
put(U, 'setup.e1.3', ground(520, '#d9c08a').replace('class="o"', 'class="o" style="stroke:none"') + rect(170, 120, 120, 400, '#e8593b', 3) + rect(450, 514, 120, 6, '#4a7fb5', 1) + xs(230, 100, '938', size=40) + xs(510, 480, '9', size=40) + xs(230, 560, 'a proton', size=22) + xs(510, 560, 'up + up + down quarks', size=21)
    + xs(560, 280, 'both in MeV/c\u00b2', size=19, col=GREY) + xs(400, 50, 'quark masses added vs a proton', size=22))

U = 'sci.the-very-small.molecules.L5'
put(U, 'setup.e1.0', ground(440, '#d9c08a') + circ(200, 300, 110, '#fffdf5') + ''.join(f'<path d="M{200+a},{300+b} q20,-30 40,0" fill="none" stroke="#c8c1ac" stroke-width="3"/>' for a, b in ((-70, -60), (-30, 20), (20, -30), (-60, 40), (30, 50))) + '<ellipse cx="200" cy="300" rx="110" ry="22" fill="none" stroke="#a0522d" stroke-width="7"/>' + circ(310, 300, 7, INK)
    + xs(200, 130, 'paper ball, string once round the middle', size=20) + xs(310, 340, 'pen mark', size=19) + ruler(70, 480, 640, 32, 40, None) + wl([(70, 460), (700, 460)], '#a0522d', 6) + circ(700, 460, 7, INK) + xs(400, 560, 'the string, straightened along a ruler', size=22))
U = 'sci.the-very-small.unfinished-theories.L5'
put(U, 'setup.e1.2', ground(480, '#d9c08a') + rect(70, 330, 660, 50, '#f6c744', 6) + ''.join(thin(90 + k * 20, 330, 90 + k * 20, 330 + (28 if k % 5 == 0 else 16), INK, 2) for k in range(32))
    + wl([(90, 300), (150, 292), (300, 304), (450, 294), (610, 300)], '#a0522d', 6) + circ(90, 300, 7, INK) + circ(610, 300, 7, INK) + xs(90, 260, 'eye end', size=21) + xs(610, 260, 'picture end', size=21)
    + rect(470, 420, 220, 100, '#fffdf5', 4) + xs(580, 465, 'string length:', size=20) + xs(580, 500, '____ cm', size=24) + xs(250, 420, 'string held against the measuring tape', size=21) + xs(400, 90, 'eye to picture, along the string', size=23))
put(U, 'setup.e1.3', rect(40, 60, 330, 480, '#33384f', 24) + rect(55, 100, 300, 400, '#1f2440', 8) + ''.join(rect(75 + c * 22, 140 + r * 28, 6, 18, col, 1).replace('class="o"', '') for r in range(11) for c in range(12) for col in ('#e8593b',))
    + ''.join(rect(83 + c * 22, 140 + r * 28, 6, 18, '#7ab648', 1).replace('class="o"', '') + rect(91 + c * 22, 140 + r * 28, 6, 18, '#4aa3df', 1).replace('class="o"', '') for r in range(11) for c in range(12))
    + '<circle cx="205" cy="300" r="52" fill="#a9d8f0" fill-opacity=".45" stroke="#4aa3df" stroke-width="4"/>' + xs(205, 380, 'one tiny drop', size=19)
    + circ(580, 300, 160, '#1f2440').replace('class="o"', 'class="o" style="stroke:#4aa3df;stroke-width:6"') + ''.join(rect(470 + c * 52, 220 + r * 70, 14, 50, col, 2).replace('class="o"', 'class="o" style="stroke-width:1.5"') for r in range(3) for c in range(4) for col in ('#e8593b',)) + ''.join(rect(486 + c * 52, 220 + r * 70, 14, 50, '#7ab648', 2).replace('class="o"', 'class="o" style="stroke-width:1.5"') + rect(502 + c * 52, 220 + r * 70, 14, 50, '#4aa3df', 2).replace('class="o"', 'class="o" style="stroke-width:1.5"') for r in range(3) for c in range(4))
    + xs(580, 520, 'seen through the drop', size=21) + xs(205, 40, 'phone screen', size=22) + thin(250, 280, 440, 220, GREY, 2) + thin(250, 320, 440, 380, GREY, 2))
U = 'sci.the-very-small.quantum.L5'
put(U, 'setup.e1.0', rect(-10, -10, 820, 620, '#d9c08a', 0).replace('class="o"', '') + rect(385, 60, 30, 480, '#4a7fb5', 4) + xs(400, 560, 'a book standing between', size=21)
    + ''.join(circ(150 + dx, 150 + dy, 34, '#e0b24a') + g('<rect class="o" x="-7" y="-60" width="14" height="120" fill="#e8593b"/>', 160, 360, 1, 20 * dx) if False else '' for dx, dy in ((0, 0),))
    + circ(140, 180, 36, '#e0b24a') + circ(660, 180, 36, '#e0b24a') + rect(70, 270, 120, 160, '#fffdf5', 3) + rect(610, 270, 120, 160, '#fffdf5', 3)
    + g(rect(-6, -60, 12, 120, '#e8593b', 3), 250, 350, 1, 25) + g(rect(-6, -60, 12, 120, '#e8593b', 3), 550, 350, 1, -25)
    + xs(140, 120, 'coin', size=21) + xs(660, 120, 'coin', size=21) + xs(130, 460, 'paper, pencil', size=20) + xs(670, 460, 'paper, pencil', size=20) + xs(140, 70, 'player 1', size=24) + xs(660, 70, 'player 2', size=24))
U = 'sci.the-very-small.waves-of-matter.L5'
put(U, 'setup.e1.0', rect(-10, -10, 820, 620, '#1d2140', 0).replace('class="o"', '') + '<polygon points="0,0 280,200 520,200 800,0" fill="#262b52"/><polygon points="0,600 280,380 520,380 800,600" fill="#33384f"/>' + rect(280, 200, 240, 180, '#10132a', 0).replace('class="o"', '')
    + rect(300, 340, 200, 24, '#8a5a2b', 3) + g(rect(0, 0, 54, 100, '#8f98a8', 8) + rect(6, 10, 42, 80, '#d8dde6', 2), 410, 262, .8, 0) + circ(437, 300, 3, '#fff8d0') + '<circle cx="437" cy="300" r="14" fill="#fff3b8" opacity=".25"/>'
    + xs(400, 120, 'far end of a dark corridor', size=24, col='#fff6e0') + xs(400, 450, 'phone torch, foil with a tiny hole, on a shelf', size=21, col='#fff6e0') + arr(560, 300, 470, 300, '#fff6e0', 3) + xs(640, 300, 'tiny hole', size=19, col='#fff6e0'))

U = 'sci.water.rivers.L5'

def tubin(): return rect(80, 330, 640, 190, '#7ab5d6', 14) + rect(94, 346, 612, 160, '#e9f4fa', 6)
STACK = ''.join(rect(560 + (k % 2) * 5, 494 - (k + 1) * 13, 100, 13, '#efe9d6', 2) for k in range(3))
def trayg(extra=''): return g(rect(0, -14, 520, 14, STEEL, 3) + extra, 140, 494, 1, -4.7)
put(U, 'setup.e1.0', ground(520, '#d9c08a').replace('class="o"', 'class="o" style="stroke:none"') + tubin() + STACK + trayg() + vruler(740, 330, 190, 10) + xs(758, 316, 'cm', size=17)
    + xs(400, 100, 'baking tray in a tub, one end propped up', size=23) + xs(610, 570, 'newspapers 2 cm thick', size=20) + xs(200, 570, 'plastic tub', size=20) + arr(610, 548, 610, 500, INK, 3) + arr(200, 548, 200, 515, INK, 3))
SAND = ''.join(circ(190 + k * 23, -29 + (k % 3) * 4, 2.4, '#b99458').replace('class="o"', 'class="o" style="stroke:none"') for k in range(14))
put(U, 'setup.e1.1', ground(520, '#d9c08a').replace('class="o"', 'class="o" style="stroke:none"') + tubin() + STACK + trayg(rect(173, -44, 347, 30, '#e6c48a', 2) + SAND)
    + xs(420, 300, 'damp sand, 2 cm deep, over the top two thirds', size=21) + xs(190, 440, 'bare strip', size=21) + arr(190, 448, 190, 478, INK, 3) + xs(400, 100, 'sand on the tray', size=23) + xs(400, 570, 'low end left bare', size=20))
put(U, 'setup.e1.3', rect(-10, -10, 820, 620, '#d9c08a', 0).replace('class="o"', '') + rect(150, 60, 500, 480, STEEL, 14) + rect(170, 80, 460, 440, '#fffdf5', 8) + rect(170, 80, 460, 230, '#e6c48a', 0).replace('class="o"', '')
    + '<path class="o" d="M290,310 Q400,330 510,310 Q560,400 600,500 L200,500 Q240,400 290,310Z" fill="#e6c48a"/>' + wl([(400, 100), (400, 300)], '#4aa3df', 12) + ruler(180, 520, 440, 22, 36, None)
    + dashed([(200, 470), (600, 470)], RED, 3) + thin(200, 455, 200, 485, RED, 4) + thin(600, 455, 600, 485, RED, 4) + xs(400, 450, 'width at the widest part', size=21, col=RED)
    + xs(400, 40, 'fan of sand at the bottom end', size=22))

U = 'sci.motion.speed.L5'
put(U, 'setup.e1.3', rect(-10, -10, 820, 620, '#e7d3a8', 0).replace('class="o"', '') + rect(60, 130, 680, 110, '#fffdf5', 4) + rect(60, 330, 680, 110, '#fffdf5', 4) + thin(60, 285, 740, 285, '#e8593b', 5) + xs(400, 272, 'tape along the middle', size=19)
    + circ(110, 185, 24, BLUE) + xs(110, 192, 'A', size=24) + circ(690, 385, 24, ORG) + xs(690, 392, 'B', size=24)
    + arr(145, 185, 330, 185, BLUE, 4) + arr(655, 385, 470, 385, ORG, 4) + xs(110, 115, 'start A', size=21) + xs(690, 465, 'start B', size=21)
    + thin(400, 130, 400, 440, GREEN, 3) + ''.join(thin(388 + k * 24, 280, 388 + k * 24, 290, GREEN, 0) for k in range(0)) + rect(386, 276, 28, 18, GREEN, 3) + xs(400, 520, 'the watcher marks where they pass', size=22) + xs(400, 70, 'both start together from opposite ends', size=22))
U = 'sci.sky.other-worlds.L5'
put(U, 'setup.e1.1', ground(500, '#d9c08a') + bowl(340, 430, 210, 60, STEEL, '#e4e8ee') + circ(340, 330, 110, '#dff1fb') + '<path d="M270,270 q30,-40 80,-30" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
    + ''.join(f'<path class="o" d="M{x},{y} q30,-30 60,0 q-10,30 -40,25 q-10,-10 -20,-25Z" fill="#e8593b"/>' for x, y in ((560, 400), (600, 450), (620, 380))) + xs(340, 180, 'round lump of ice', size=23) + xs(600, 340, 'balloon skin', size=21) + xs(340, 560, 'over a bowl', size=20) + xs(400, 70, 'day 2: the balloons come off', size=23))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

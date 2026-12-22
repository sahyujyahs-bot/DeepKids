"""Code-drawn single objects, simple tools and set-up pictures (batch h503) for Science units.
python3 app/build/drawings_py/map_h503.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h320 import T, pts, thickline, arrowl, INK, RED, ORG, YEL, BLUE
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
W, GREY, LGREY, CLAY, WOOD, STEEL, PAPER = '#ffffff', '#9aa0b4', '#d9dce6', '#c0693a', '#b98550', '#c9d1dc', '#fffdf5'
def _st(extra): return '' if 'stroke="' in extra else f'stroke="{INK}"'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" {_st(extra)} stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {_st(extra)} stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, fill, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {_st(extra)} stroke-width="{sw}" {extra}/>'
def elp(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, fill='none', sw=4, extra=''): return f'<path d="{d}" fill="{fill}" {_st(extra)} stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def txt(x, y, s, size=22, col=INK, a='middle', w=600):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:{'#1f2440' if col == '#ffffff' else '#fff6e0'};stroke-width:5px;stroke-linejoin:round">{s}</text>'
def cap(s): return txt(400, 575, s, 22)
def bg(col, y=0, h=600): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="{col}"/>'
def flame(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + pth('M0,-70 C-30,-30 -26,0 0,6 C26,0 30,-30 0,-70Z', ORG, 4)
            + pth('M0,-36 C-14,-14 -12,0 0,3 C12,0 14,-14 0,-36Z', YEL, 3) + '</g>')

# ---------- diya on a doorstep ----------
body = bg('#f3e4c4') + rect(120, 60, 560, 380, '#a9754a', 5) + rect(160, 90, 220, 330, '#c28d5c', 4) + rect(420, 90, 220, 330, '#c28d5c', 4)
body += circ(398, 270, 10, '#e8c95a', 3) + circ(422, 270, 10, '#e8c95a', 3)
body += rect(60, 440, 680, 40, '#d8d2c4', 5) + rect(40, 480, 720, 70, '#bdb6a6', 5)
body += f'<ellipse cx="400" cy="405" rx="150" ry="34" fill="{YEL}" fill-opacity=".35"/>'
body += pth('M330,395 C330,445 470,445 470,395Z', CLAY, 5) + elp(400, 395, 70, 14, '#d98a5a', 4) + pth('M338,408 C360,432 440,432 462,408', 'none', 3, 'stroke="#8a4a24"')
body += elp(400, 394, 20, 5, '#4a3a2a', 2) + flame(400, 392, 1.1)
put('sci.what-is-life.edge-of-life.L3', 'spot.3', body + cap('A clay diya on a doorstep'))

# ---------- robot vacuum on tiles (from above) ----------
body = ''
for i in range(0, 8):
    for j in range(0, 6):
        body += rect(i * 100, j * 100, 100, 100, '#efe6d2' if (i + j) % 2 == 0 else '#e2d6bc', 2)
body += pth('M170,480 C230,420 330,470 400,400', 'none', 5, 'stroke-dasharray="4 12" stroke="#5a6a8a"')
body += circ(470, 330, 120, '#3d4560', 6) + circ(470, 330, 100, '#5a6590', 3) + circ(470, 330, 40, '#9aa0b4', 4) + circ(470, 330, 14, '#e8593b', 3)
body += pth('M385,260 A110,110 0 0 1 560,250', 'none', 6, 'stroke="#8a95c0"') + circ(548, 410, 8, '#9ad07a', 2.5)
body += elp(390, 418, 16, 8, '#2a3050', 3)
put('sci.what-is-life.edge-of-life.L3', 'spot.7', body + cap('A round robot vacuum cleaner on a tiled floor, from above'))

# ---------- wall switch with sound lines ----------
body = bg('#efe4c8') + rect(250, 130, 200, 330, '#f7f2e6', 6, 22) + rect(300, 190, 100, 210, '#e5dfd0', 4, 12) + poly([(310, 200), (390, 200), (390, 290), (310, 300)], '#fffdf5', 4)
body += circ(268, 150, 7, GREY, 3) + circ(268, 440, 7, GREY, 3) + circ(432, 150, 7, GREY, 3) + circ(432, 440, 7, GREY, 3)
for k, r in enumerate((60, 100, 140)):
    body += pth(f'M{470 + r * .2},{300 - r * .75} A{r},{r} 0 0 1 {470 + r * .2},{300 + r * .75}', 'none', 6 - k, 'stroke="#e8593b"')
body += pth('M180,260 l-30,-30 M170,300 l-45,0 M180,340 l-30,30', 'none', 6, 'stroke="#e8593b"')
put('sci.electricity.switches.L3', 'spot.3', body + cap('A wall switch, with lines for its small sound'))

# ---------- door closer on a glass door (from above) ----------
body = bg('#e9efe4') + rect(40, 250, 280, 44, '#b7ad98', 5) + rect(480, 250, 280, 44, '#b7ad98', 5)
body += f'<polygon points="320,250 480,250 480,294 320,294" fill="#e5efe4" opacity=".0"/>'
hx, hy = 340, 272
a = math.radians(-50); L = 190
ex, ey = hx + L * math.cos(a), hy + L * math.sin(a)
nx, ny = -math.sin(a), math.cos(a)
body += poly([(hx + nx * 7, hy + ny * 7), (ex + nx * 7, ey + ny * 7), (ex - nx * 7, ey - ny * 7), (hx - nx * 7, hy - ny * 7)], '#bfe3f0', 5)
body += circ(hx, hy, 9, GREY, 4)
bx, by = hx + 60 * math.cos(a) + nx * -22, hy + 60 * math.sin(a) + ny * -22
body += poly([(hx + 25 * math.cos(a) - nx * 8, hy + 25 * math.sin(a) - ny * 8), (hx + 105 * math.cos(a) - nx * 8, hy + 105 * math.sin(a) - ny * 8), (hx + 105 * math.cos(a) - nx * 30, hy + 105 * math.sin(a) - ny * 30), (hx + 25 * math.cos(a) - nx * 30, hy + 25 * math.sin(a) - ny * 30)], '#7a8398', 4)
jx, jy = hx + 150, hy - 130
body += thickline([(hx + 105 * math.cos(a) - nx * 20, hy + 105 * math.sin(a) - ny * 20), (jx, jy)], '#5a6070', 8) + circ(jx, jy, 8, YEL, 3)
body += thickline([(jx, jy), (hx + 140, hy - 6)], '#5a6070', 8) + circ(hx + 140, hy - 6, 6, GREY, 3)
body += txt(180, 330, 'wall', 20) + txt(620, 330, 'wall', 20) + txt(ex, ey - 24, 'glass door', 20) + txt(640, 150, 'closer arm', 20) + ln(560, 146, jx + 14, jy, INK, 3)
put('sci.energy.stored-energy.L4', 'spot.1', body + cap('A door closer arm on a glass door, partly open (from above)'))

# ---------- marble at the bottom of a steel bowl ----------
body = bg('#eef3f7') + rect(0, 470, 800, 130, '#c9a87a', 0) + ln(0, 470, 800, 470, INK, 4)
body += pth('M120,260 L680,260 C680,430 540,470 400,470 C260,470 120,430 120,260Z', STEEL, 6) + elp(400, 260, 280, 22, '#e4e9f0', 5)
body += f'<ellipse cx="400" cy="262" rx="262" ry="14" fill="#9aa5b4"/>' + pth('M170,330 C180,390 230,430 300,447', 'none', 6, 'stroke="#f4f7fa"')
body += elp(400, 463, 34, 6, '#6a6a60', 0) + circ(400, 438, 24, '#4aa3df', 4) + circ(392, 430, 7, W, 0)
body += txt(400, 570, 'The marble rests at the bottom of the bowl', 24)
put('sci.energy.stored-energy.L5', 'setup.a2.0', body)

# ---------- coin above four shelf positions ----------
body = bg('#f0ead8')
for i in range(4):
    x = 90 + i * 160
    body += rect(x, 380, 130, 120, '#d9b27a', 5) + rect(x + 10, 392, 110, 98, '#f4e4c0', 3) + txt(x + 65, 460, str(i + 1), 48, w=800)
body += rect(70, 500, 600, 18, '#a77d44', 5)
body += pth('M120,200 C230,40 420,40 520,215', 'none', 5, 'stroke-dasharray="4 12"') + arrowl([(500, 170), (527, 232)], INK, 5)
body += elp(150, 205, 40, 30, '#e8c95a', 5, -18) + elp(150, 205, 26, 19, '#f2dc82', 3, -18)
body += txt(400, 575, 'A coin tossed above four shelf positions', 22)
put('sci.environment.pollution.L5', 'setup.p1.2', body)

# ---------- weight / area on paper ----------
body = bg('#e8dfc8') + poly([(150, 70), (650, 60), (660, 530), (140, 540)], PAPER, 5)
for y in (110, 150): body += ln(190, y, 610, y - 2, '#c9d6ea', 3)
body += txt(400, 230, 'weight', 52, w=700) + ln(280, 262, 520, 262, INK, 6) + txt(400, 330, 'area', 52, w=700)
body += txt(400, 440, '= ?', 64, w=700) + pth('M180,490 L420,492', 'none', 4, 'stroke="#c9d6ea"')
body += poly([(630, 520), (700, 440), (720, 455), (650, 535)], '#f2c744', 3) + poly([(630, 520), (650, 535), (622, 542)], '#e5b98a', 3)
put('sci.forces.normal-force.L5', 'setup.a3.2', body)

# ---------- Y catapult ----------
body = bg('#e9f0dc') + rect(0, 520, 800, 80, '#c9a87a', 0) + ln(0, 520, 800, 520, INK, 4)
wood = '#9a6a3a'
body += thickline([(330, 500), (360, 330)], wood, 34) + thickline([(360, 330), (300, 140)], wood, 28) + thickline([(360, 330), (470, 150)], wood, 28)
for pt in ((330, 500), (360, 330)): pass
body += f'<polyline points="330,500 360,330" fill="none" stroke="{INK}" stroke-width="3" opacity=".25"/>'
body += circ(300, 140, 15, '#b07a45', 4) + circ(470, 150, 15, '#b07a45', 4)
body += pth('M300,150 C330,200 440,205 470,160', 'none', 12, 'stroke="#e8593b"') + pth('M300,150 C330,200 440,205 470,160', 'none', 4, 'stroke="#f4a898"')
body += pth('M255,135 L255,160', 'none', 0)
body += txt(160, 140, 'two arms', 22) + txt(580, 140, 'rubber strip', 22) + ln(230, 150, 285, 150, INK, 3) + ln(500, 170, 520, 160, INK, 3)
body += txt(520, 440, 'handle', 22) + ln(450, 430, 372, 440, INK, 3)
put('sci.forces.stretching-springs.L3', 'spot.4', body + cap('A wooden Y-shaped catapult with a rubber strip'))

# ---------- string of ten identical beads ----------
body = bg('#f3ecd8') + pth('M70,150 C180,470 620,470 730,150', 'none', 5, 'stroke="#6a4a3a"')
for i in range(10):
    t = i / 9
    x = (1 - t) ** 3 * 70 + 3 * (1 - t) ** 2 * t * 180 + 3 * (1 - t) * t ** 2 * 620 + t ** 3 * 730
    y = (1 - t) ** 3 * 150 + 3 * (1 - t) ** 2 * t * 470 + 3 * (1 - t) * t ** 2 * 470 + t ** 3 * 150
    body += circ(round(x), round(y), 30, '#4aa3df', 4) + circ(round(x) - 9, round(y) - 10, 8, '#bfe3f5', 0)
    body += txt(round(x), round(y) + 62, str(i + 1), 20, '#5a5a5a')
put('sci.life-chemistry.molecules-of-life.L5', 'setup.a1.0', body + cap('A string of ten identical beads, like a garland'))

# ---------- steel tumbler with magnet on rim ----------
body = bg('#eef0f4') + rect(0, 500, 800, 100, '#c9a87a', 0) + ln(0, 500, 800, 500, INK, 4)
body += poly([(250, 140), (470, 140), (440, 500), (280, 500)], STEEL, 6) + elp(360, 140, 110, 16, '#e4e9f0', 5) + elp(360, 142, 94, 9, '#8a95a5', 0)
body += pth('M280,170 L300,480', 'none', 8, 'stroke="#f4f7fa"') + ln(262, 250, 458, 250, '#9aa5b4', 3) + ln(270, 400, 452, 400, '#9aa5b4', 3)
body += poly([(452, 118), (500, 128), (500, 158), (452, 150)], '#6a7088', 4) + poly([(452, 118), (476, 123), (476, 154), (452, 150)], RED, 4) + txt(540, 135, 'small magnet', 20, a='start')
put('sci.materials.magnetic-materials.L4', 'spot.3', body + cap('A steel tumbler with a small magnet on its rim'))

# ---------- cold steel bottle with drops ----------
body = bg('#eaf1f6') + rect(0, 520, 800, 80, '#c9a87a', 0) + ln(0, 520, 800, 520, INK, 4)
body += pth('M320,520 L320,250 C320,190 350,180 350,130 L350,100 L450,100 L450,130 C450,180 480,190 480,250 L480,520Z', STEEL, 6) + rect(342, 70, 116, 34, '#7a8398', 5, 6)
body += pth('M345,500 L345,260', 'none', 9, 'stroke="#f4f7fa"')
rr = random.Random(4)
for _ in range(34):
    x, y = rr.randint(335, 465), rr.randint(230, 500)
    s = rr.choice((6, 8, 10))
    body += pth(f'M{x},{y - s * 1.4} C{x - s},{y} {x - s},{y + s} {x},{y + s} C{x + s},{y + s} {x + s},{y} {x},{y - s * 1.4}Z', '#7fb7e6', 2.5)
body += pth('M430,330 L430,470', 'none', 0)
body += elp(400, 528, 100, 10, '#7fb7e6', 0)
put('sci.water.water-sources-and-uses.L3', 'spot.8', body + cap('A cold steel bottle with drops on the outside'))

# ---------- matka on stand with tumbler ----------
body = bg('#efe6d0') + rect(0, 540, 800, 60, '#c9a87a', 0) + ln(0, 540, 800, 540, INK, 4)
body += thickline([(260, 540), (300, 410)], '#9aa5b4', 12) + thickline([(540, 540), (500, 410)], '#9aa5b4', 12) + thickline([(400, 540), (400, 410)], '#9aa5b4', 12)
body += rect(270, 395, 260, 22, STEEL, 5, 10) + elp(400, 395, 130, 12, '#e4e9f0', 4)
body += pth('M290,390 C250,330 270,215 340,210 L460,210 C530,215 550,330 510,390 C480,410 320,410 290,390Z', CLAY, 6)
body += elp(400, 208, 62, 11, '#a2512a', 5) + pth('M300,300 C340,320 460,320 500,300', 'none', 3, 'stroke="#8a4a24"') + pth('M310,260 C330,285 330,320 322,345', 'none', 6, 'stroke="#e08a5a"')
body += poly([(358, 130), (442, 130), (432, 205), (368, 205)], STEEL, 5) + elp(400, 130, 42, 7, '#e4e9f0', 4)
put('sci.water.water-sources-and-uses.L3', 'spot.1', body + cap('A matka on a steel stand, with a tumbler on top'))

# ---------- gold and silver bangles ----------
def bangle(x, y, col, hi, dark):
    return (elp(x, y, 130, 150, dark, 6) + elp(x, y, 104, 124, '#fff6e0', 5) + pth(f'M{x - 118},{y - 40} C{x - 112},{y - 100} {x - 70},{y - 134} {x - 20},{y - 142}', 'none', 8, f'stroke="{hi}"')
            + elp(x, y, 117, 137, 'none', 0, 0).replace('stroke="#1f2440"', f'stroke="{col}"').replace('stroke-width="0"', 'stroke-width="22" stroke-opacity=".0"'))
body = bg('#f0e8d6')
for x, base, hi, dark, nm in ((230, '#e8b830', '#fff1a8', '#c9921a', 'gold'), (570, '#c9d1dc', '#ffffff', '#8a95a5', 'silver')):
    body += elp(x, 300, 130, 150, base, 6) + elp(x, 300, 98, 118, '#f0e8d6', 5) + pth(f'M{x - 118},260 C{x - 112},190 {x - 70},160 {x - 20},152', 'none', 9, f'stroke="{hi}"')
    body += pth(f'M{x + 112},340 C{x + 100},400 {x + 60},435 {x + 10},446', 'none', 7, f'stroke="{dark}"') + txt(x, 500, nm, 28)
put('sci.space-time.relativity.L4', 'spot.3', body + cap('A gold bangle and a silver bangle side by side'))

# ---------- soap bubble ----------
body = bg('#dcebf5')
body += circ(400, 300, 220, '#ffffff', 5, 'fill-opacity=".28"')
bands = ['#e87ab0', '#f6d84a', '#6ad0a8', '#4aa3df', '#a07ad0']
for i, c in enumerate(bands):
    r = 215 - i * 10
    body += f'<path d="M{400 - r * .86},{300 - r * .5} A{r},{r} 0 0 1 {400 + r * .5},{300 - r * .86}" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round" opacity=".75"/>'
for i, c in enumerate(reversed(bands)):
    r = 215 - i * 10
    body += f'<path d="M{400 + r * .86},{300 + r * .5} A{r},{r} 0 0 1 {400 - r * .5},{300 + r * .86}" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round" opacity=".75"/>'
body += elp(310, 190, 38, 22, W, 0, -35).replace('<ellipse', '<ellipse fill-opacity=".85"')
put('sci.states.liquids-up-close.L5', 'spot.2', body + cap('A soap bubble, with bands of colour on its skin'))

# ---------- barfi with silver vark ----------
body = bg('#f3e6cc')
top = [(200, 270), (400, 190), (610, 270), (410, 360)]
body += poly([(200, 270), (410, 360), (410, 430), (200, 340)], '#e6d3a0', 5) + poly([(410, 360), (610, 270), (610, 340), (410, 430)], '#d4bd84', 5)
body += poly(top, '#f1e5c0', 5)
rr = random.Random(7)
body += poly([(225, 272), (400, 205), (580, 272), (410, 345)], '#dfe4ec', 0, 'opacity=".95"')
for _ in range(14):
    cx, cy = rr.randint(260, 540), rr.randint(250, 310); s = rr.randint(12, 26)
    body += poly([(cx - s, cy), (cx - s * .3, cy - s * .5), (cx + s, cy - s * .2), (cx + s * .5, cy + s * .5)], rr.choice(('#f4f7fa', '#c9d1dc', '#e4e9f0')), 1.5, 'opacity=".9"')
body += pth('M300,300 L360,275', 'none', 4, 'stroke="#ffffff"')
body += poly([(200, 270), (400, 190), (610, 270), (410, 360)], 'none', 5)
body += txt(400, 500, 'thin silver leaf (vark) on top', 22)
put('sci.the-very-small.atoms.L3', 'spot.1', body + cap('A piece of barfi with shiny silver vark on top'))

# ---------- flat balloon with five dots ----------
body = bg('#f0e8d6') + rect(0, 430, 800, 170, '#d8b98a', 0) + ln(0, 430, 800, 430, INK, 4)
body += pth('M120,330 C120,250 260,240 420,250 C560,258 660,270 660,330 C660,400 560,410 420,408 C260,410 120,410 120,330Z', '#e8593b', 6)
body += pth('M660,320 L720,310 C740,309 740,350 720,350 L660,340Z', '#c9402a', 5) + pth('M150,300 C250,275 380,270 500,278', 'none', 8, 'stroke="#f4a898"')
for i in range(5): body += circ(190 + i * 100, 330, 11, INK, 0)
body += ln(190, 380, 590, 380, '#5a6a8a', 3, '4 8') + txt(400, 490, 'five marker dots in a line', 22) + txt(400, 575, 'A flat balloon, not yet blown up', 22)
put('sci.sound.doppler-and-shock.L5', 'setup.a3.0', body)

# ---------- paper boat on steel bowl of water ----------
body = bg('#eaf1f6') + rect(0, 480, 800, 120, '#c9a87a', 0) + ln(0, 480, 800, 480, INK, 4)
body += pth('M110,300 L690,300 C690,420 560,480 400,480 C240,480 110,420 110,300Z', STEEL, 6) + elp(400, 300, 290, 26, '#e4e9f0', 5)
body += elp(400, 303, 272, 17, '#7fb7e6', 0) + pth('M130,350 C140,410 190,450 260,466', 'none', 7, 'stroke="#f4f7fa"')
body += poly([(300, 240), (500, 240), (460, 296), (340, 296)], W, 5) + poly([(400, 160), (400, 240), (340, 240)], '#f4f1e6', 4) + poly([(400, 160), (400, 240), (470, 240)], W, 4)
body += pth('M320,305 C350,312 450,312 480,305', 'none', 3, 'stroke="#4a8abf"')
put('sci.waste.reduce-reuse-recycle.L4', 'setup.a2.1', body + cap('A paper boat floating in a steel bowl of water'))

# ---------- die, domino and card ----------
def pips(cx, cy, s, n, r=7, col=INK):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}[n]
    return ''.join(circ(cx + dx * s, cy + dy * s, r, col, 0) for dx, dy in P)
def heart(x, y, s=1): return f'<path transform="translate({x} {y}) scale({s})" d="M0,10 C-22,-6 -14,-22 0,-10 C14,-22 22,-6 0,10Z" fill="#d7263d" stroke="{INK}" stroke-width="2"/>'
body = bg('#2f6b4a')
body += rect(70, 230, 170, 170, W, 6, 26) + pips(155, 315, 42, 5, 13)
body += rect(310, 200, 200, 230, '#f4efe0', 6, 12) + ln(310, 315, 510, 315, INK, 4) + pips(410, 257, 30, 2, 12).replace(f'cx="{410 - 30}" cy="{257 - 30}"', 'cx="380" cy="227"') + pips(410, 372, 30, 3, 12)
body = bg('#2f6b4a')
body += rect(70, 230, 170, 170, W, 6, 26) + pips(155, 315, 42, 5, 13)
body += rect(290, 215, 240, 130, '#f4efe0', 6, 12) + ln(410, 215, 410, 345, INK, 4) + pips(350, 280, 30, 2, 11) + pips(470, 280, 30, 3, 11)
body += rect(580, 160, 150, 240, W, 6, 12)
for dx, dy in ((-32, -70), (32, -70), (0, 0), (-32, 70), (32, 70)): body += heart(655 + dx, 280 + dy, 1.3)
put('sci.animals.animal-minds.L4', 'spot.4', body + txt(400, 520, 'A die, a domino and a playing card side by side', 22, W))

# ---------- shuffled cards spread ----------
rr = random.Random(11)
body = bg('#2f6b4a')
def cardback(x, y, rot, face=None):
    g = f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-55, -80, 110, 160, W, 5, 10)
    if face is None: g += rect(-44, -69, 88, 138, '#3a56a0', 2, 6) + ''.join(poly([(0, -50 + 100 * 0), (0, 0), (0, 0)], 'none', 0) for _ in range(0)) + f'<path d="M0,-50 L28,0 L0,50 L-28,0Z" fill="none" stroke="{W}" stroke-width="3"/>'
    else: g += heart(0, 0, 2.2) if face == 'h' else f'<path d="M0,-24 C-34,0 -28,26 -6,16 L-10,34 L10,34 L6,16 C28,26 34,0 0,-24Z" fill="{INK}"/>'
    return g + '</g>'
spots = [(130, 200), (260, 170), (390, 210), (520, 175), (650, 215), (170, 360), (300, 330), (430, 380), (560, 340), (680, 380), (230, 480), (380, 500), (530, 490)]
faces = {2: 'h', 6: 's', 9: 'h', 11: 's'}
for i, (x, y) in enumerate(spots): body += cardback(x, round(105 + (y - 170) * .78), rr.randint(-60, 60), faces.get(i))
put('sci.order-chaos.entropy.L4', 'spot.2', body + txt(400, 570, 'A shuffled pack of cards spread out on a table', 22, W))

# ---------- diya drying on a sunny windowsill ----------
body = bg('#cfe6f5') + rect(70, 30, 660, 430, '#bfe3f0', 6) + ln(400, 30, 400, 460, INK, 7) + ln(70, 245, 730, 245, INK, 7)
body += rect(40, 460, 720, 40, '#d8d2c4', 6) + rect(40, 500, 720, 100, '#bdb6a6', 5)
body += f'<circle cx="640" cy="110" r="46" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + ''.join(ln(640 + 62 * math.cos(math.radians(a)), 110 + 62 * math.sin(math.radians(a)), 640 + 82 * math.cos(math.radians(a)), 110 + 82 * math.sin(math.radians(a)), ORG, 5) for a in range(0, 360, 45))
body += pth('M300,455 C300,400 440,400 440,455Z', '#d98a5a', 5) + elp(370, 439, 60, 12, '#e8a97a', 4) + elp(370, 440, 38, 6, '#a2512a', 3)
body += pth('M500,458 C500,418 560,418 560,458Z', '#d98a5a', 4) + elp(530, 445, 30, 7, '#e8a97a', 3)
put('sci.planet-earth.soil-and-crops.L3', 'setup.a6.2', body + cap('Clay diyas drying on a sunny windowsill'))

# ---------- medicine strip with storage label circled ----------
body = bg('#f0eadb') + poly([(100, 150), (700, 130), (710, 440), (110, 460)], '#cfd5de', 6)
for r in range(2):
    for c in range(5): body += circ(170 + c * 115, 215 + r * 105, 36, '#eef2f7', 4) + circ(170 + c * 115, 215 + r * 105, 20, '#f6f0c8', 3)
body += rect(120, 395, 560, 50, '#f4f7fa', 3, 4)
body += txt(130, 428, 'Store in a cool, dry place', 22, a='start', w=700)
body += elp(300, 421, 205, 42, 'none', 7, -1).replace(f'stroke="{INK}"', 'stroke="#d7263d"')
put('sci.chemistry.reaction-speed.L3', 'spot.4', body + cap('A medicine strip, with its storage label circled'))

# ---------- rusty iron gate ----------
body = bg('#e4e9ee') + rect(100, 90, 600, 18, '#4a4f60', 4) + rect(100, 470, 600, 18, '#4a4f60', 4) + rect(100, 280, 600, 14, '#4a4f60', 4)
for i in range(9):
    x = 125 + i * 68
    body += rect(x, 70, 14, 440, '#4a4f60', 4) + poly([(x - 8, 70), (x + 7, 40), (x + 22, 70)], '#4a4f60', 4)
rr = random.Random(2)
for _ in range(16):
    x, y = rr.randint(110, 690), rr.choice((rr.randint(95, 105), rr.randint(100, 480), rr.randint(275, 290)))
    body += elp(x, y, rr.randint(9, 20), rr.randint(7, 15), rr.choice(('#c46a2a', '#a8521e', '#d98a3a')), 0, rr.randint(0, 90))
body += rect(60, 40, 40, 500, '#6a6f80', 4) + rect(700, 40, 40, 500, '#6a6f80', 4)
put('sci.changes.fire.L4', 'spot.3', body + cap('An old iron gate, with orange-brown rust patches'))

# ---------- steel bowl of set curd with spoon ----------
body = bg('#eee6d2') + elp(400, 330, 280, 150, STEEL, 6) + elp(400, 322, 258, 130, '#e4e9f0', 5) + elp(400, 330, 238, 112, '#fbfaf3', 4)
body += pth('M260,300 C320,270 420,270 470,310', 'none', 4, 'stroke="#e8e4d4"') + pth('M300,370 C380,395 470,385 530,350', 'none', 4, 'stroke="#e8e4d4"')
body += pth('M510,230 C560,180 640,120 700,100', 'none', 0)
body += thickline([(560, 330), (700, 150)], STEEL, 18) + thickline([(560, 330), (700, 150)], INK, 2) + elp(540, 345, 50, 30, STEEL, 5, -40) + elp(540, 345, 34, 20, '#fbfaf3', 3, -40)
body += pth('M120,330 C130,440 220,470 300,480', 'none', 6, 'stroke="#f4f7fa"')
put('sci.chemistry.acids-and-bases.L5', 'spot.1', body + cap('A steel bowl of set curd, with a spoon'))

# ---------- salt grains seen large through a water drop ----------
body = bg('#2f3447')
rr = random.Random(3)
for _ in range(90):
    x, y = rr.randint(10, 790), rr.randint(10, 560)
    if (x - 400) ** 2 + (y - 290) ** 2 > 205 ** 2: body += rect(x, y, 4, 4, '#e8eaf2', 0)
body += circ(400, 290, 200, '#3a4560', 5)
body += f'<clipPath id="dr"><circle cx="400" cy="290" r="196"/></clipPath><g clip-path="url(#dr)"><rect x="200" y="90" width="400" height="400" fill="#434d6a"/>'
for x, y, s, r in ((330, 220, 62, 12), (440, 250, 74, -16), (380, 340, 58, 24), (490, 360, 50, 8), (300, 330, 40, -10)):
    body += f'<g transform="translate({x} {y}) rotate({r})"><rect x="{-s / 2}" y="{-s / 2}" width="{s}" height="{s}" fill="#f4f6fb" stroke="{INK}" stroke-width="4"/><path d="M{-s / 2},{-s / 2} l{s * .25},-{s * .22} h{s} l-{s * .25},{s * .22}" fill="#dfe4ee" stroke="{INK}" stroke-width="3"/><path d="M{s / 2},{-s / 2} l{s * .25},-{s * .22} v{s} l-{s * .25},{s * .22}" fill="#c9d1e0" stroke="{INK}" stroke-width="3"/></g>'
body += '</g>' + circ(400, 290, 200, 'none', 6, 'stroke="#bfe3f5"') + elp(320, 160, 50, 22, W, 0, -30).replace('<ellipse', '<ellipse fill-opacity=".5"')
body += txt(400, 575, 'Salt grains seen large through a water drop', 22, W)
put('sci.light.refraction.L5', 'spot.4', body)

# ---------- tree stump with rings ----------
body = bg('#e4efd8') + rect(0, 470, 800, 130, '#b9c88a', 0) + ln(0, 470, 800, 470, INK, 4)
body += pth('M240,300 C240,420 230,470 200,500 L600,500 C570,470 560,420 560,300Z', '#8a5a34', 6) + pth('M300,320 L290,480 M400,330 L400,490 M500,320 L510,480', 'none', 4, 'stroke="#6a4224"')
body += elp(400, 300, 170, 70, '#e8c58a', 6)
for k, r in enumerate((150, 125, 100, 78, 56, 36, 18)): body += f'<ellipse cx="400" cy="300" rx="{r}" ry="{r * .41:.0f}" fill="none" stroke="#a2703a" stroke-width="{3 if k % 2 else 4}"/>'
body += circ(400, 300, 4, '#7a4a24', 0)
put('sci.plants.inside-plants.L5', 'spot.5', body + cap('A fresh tree stump, with clear rings'))

# ---------- square board with bean in the middle ----------
body = bg('#efe6d0') + rect(190, 70, 420, 420, '#d9b27a', 6, 14)
for i in range(3):
    for j in range(3): body += rect(205 + i * 134, 85 + j * 134, 130, 130, '#f4e4c0', 4, 6)
body += elp(400, 280, 34, 24, '#9a6a3a', 4, -25) + pth('M386,274 C400,265 414,270 420,278', 'none', 3, 'stroke="#d9b27a"')
put('sci.animal-behaviour.animal-learning.L5', 'setup.g1.0', body + cap('A square board with a bean in the middle square'))

# ---------- incense stick and ash ----------
body = bg('#efe6d8') + rect(0, 470, 800, 130, '#c9a87a', 0) + ln(0, 470, 800, 470, INK, 4)
body += poly([(210, 470), (250, 430), (330, 430), (370, 470)], '#9a6a3a', 5) + thickline([(290, 430), (320, 120)], '#8a6a4a', 8) + circ(321, 114, 7, '#e8593b', 3)
body += pth('M321,100 C300,60 345,40 322,0', 'none', 4, 'stroke="#c9c9d6" opacity=".7"')
body += elp(560, 470, 90, 12, '#d9d2c4', 4) + pth('M492,466 C500,420 540,400 560,415 C590,395 625,425 630,466Z', '#b9b6b4', 5)
body += ''.join(circ(x, y, 3, '#8a8a8a', 0) for x, y in ((520, 450), (570, 440), (600, 452), (545, 460), (585, 462)))
body += txt(560, 520, 'a tiny heap of ash', 22) + txt(290, 520, 'incense stick', 22)
put('sci.changes.reversible-and-irreversible.L5', 'spot.2', body)

# ---------- mud tunnels on a trunk ----------
body = bg('#dfe9d0') + rect(190, 0, 420, 600, '#6a4a30', 0) + ln(190, 0, 190, 600, INK, 6) + ln(610, 0, 610, 600, INK, 6)
for x in (240, 330, 440, 540): body += pth(f'M{x},0 C{x + 14},150 {x - 12},300 {x + 6},600', 'none', 4, 'stroke="#4a3220"')
rr = random.Random(9)
for x0 in (270, 380, 490):
    d = f'M{x0},560'; x = x0
    for k in range(6):
        x2 = x + rr.randint(-22, 22); d += f' C{x - 18},{540 - k * 90} {x2 + 18},{500 - k * 90} {x2},{470 - k * 90}'; x = x2
    body += pth(d, 'none', 22, 'stroke="#a07a52"') + pth(d, 'none', 10, 'stroke="#c4a07a"')
body += txt(176, 300, 'thin brown', 22, a='end') + txt(176, 328, 'mud tunnels', 22, a='end')
put('sci.ecology.cycles-and-decomposers.L3', 'spot.4', body)

# ---------- tractor on soft field ----------
body = bg('#dcebf5') + rect(0, 400, 800, 200, '#8a5a34', 0) + ln(0, 400, 800, 400, INK, 5)
for x in range(30, 800, 90): body += pth(f'M{x},470 q30,-14 60,0', 'none', 4, 'stroke="#6a4224"') + pth(f'M{x + 40},540 q30,-14 60,0', 'none', 4, 'stroke="#6a4224"')
body += rect(400, 200, 220, 130, '#3f9a4a', 5, 10) + poly([(220, 270), (400, 270), (400, 330), (220, 330)], '#3f9a4a', 5) + poly([(235, 270), (270, 225), (390, 225), (400, 270)], '#3f9a4a', 5)
body += rect(430, 120, 130, 100, '#bfe3f0', 5, 8) + rect(420, 108, 150, 14, '#2e6a36', 4, 4) + rect(260, 195, 16, 75, '#4a4f60', 3)
body += rect(400, 320, 150, 24, '#4a4f60', 4, 4)
body += circ(500, 340, 98, '#2a2d38', 6) + circ(500, 340, 52, '#e8c95a', 4) + circ(500, 340, 10, GREY, 3)
for a in range(0, 360, 20): body += ln(500 + 98 * math.cos(math.radians(a)), 340 + 98 * math.sin(math.radians(a)), 500 + 82 * math.cos(math.radians(a)), 340 + 82 * math.sin(math.radians(a)), '#555a6a', 6)
body += circ(300, 365, 55, '#2a2d38', 6) + circ(300, 365, 28, '#e8c95a', 4) + circ(300, 365, 6, GREY, 3)
put('sci.animals.animal-bodies.L4', 'spot.5', body + txt(400, 575, 'A tractor with wide tyres crossing a soft field', 22, W))

# ---------- red chillies on a mat in the sun ----------
body = bg('#cfe6f5') + f'<circle cx="680" cy="90" r="50" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + ''.join(ln(680 + 66 * math.cos(math.radians(a)), 90 + 66 * math.sin(math.radians(a)), 680 + 88 * math.cos(math.radians(a)), 90 + 88 * math.sin(math.radians(a)), ORG, 5) for a in range(0, 360, 45))
body += rect(0, 380, 800, 220, '#d8d2c4', 0) + ln(0, 380, 800, 380, INK, 5)
body += poly([(110, 520), (210, 330), (700, 330), (730, 520)], '#e3cf8a', 6)
for k in range(1, 6): body += ln(110 + (730 - 110) * 0 + k * 0, 520, 110, 520, INK, 0)
for k in range(6): body += ln(135 + k * 120, 505, 225 + k * 100, 345, '#c9b05a', 3)
rr = random.Random(5)
for _ in range(28):
    x, y, r = rr.randint(220, 640), rr.randint(365, 490), rr.randint(-70, 70)
    body += f'<g transform="translate({x} {y}) rotate({r})">' + pth('M-34,0 C-10,-10 20,-8 36,4 C20,10 -10,10 -34,0Z', '#d7263d', 3) + rect(-40, -3, 8, 6, '#3f8a3a', 2, 2) + '</g>'
put('sci.changes.kitchen-science.L5', 'spot.0', body + cap('Red chillies spread on a mat in the Sun'))

# ---------- mustard seeds popping in hot oil ----------
body = bg('#efe6d0') + circ(380, 320, 210, '#3a3d4a', 6) + circ(380, 320, 170, '#1f2230', 5) + circ(380, 320, 150, '#e8b830', 4, 'fill-opacity=".8"')
body += thickline([(560, 250), (780, 170)], '#3a3d4a', 22) + thickline([(560, 250), (780, 170)], INK, 2)
rr = random.Random(8)
for _ in range(34):
    a, r = rr.random() * 6.28, rr.random() ** .5 * 130
    body += circ(round(380 + r * math.cos(a)), round(320 + r * math.sin(a)), 7, '#3a2a1a', 2)
for x, y in ((330, 200), (440, 190), (390, 140)):
    body += circ(x, y, 7, '#3a2a1a', 2) + ln(x - 14, y + 14, x - 24, y + 28, INK, 3) + ln(x + 14, y + 14, x + 24, y + 28, INK, 3)
body += pth('M300,260 q10,-20 20,0 M450,380 q10,-20 20,0', 'none', 3, 'stroke="#fff6e0"')
put('sci.changes.kitchen-science.L5', 'spot.3', body + cap('Mustard seeds popping in hot oil in a small pan, from above'))

# ---------- old torch with dim orange beam on a wall ----------
body = bg('#2b2f3e') + rect(0, 0, 800, 0, '#000', 0)
body += f'<polygon points="260,300 760,70 760,530" fill="#e08a3a" fill-opacity=".22"/><polygon points="260,300 760,170 760,430" fill="#e8a050" fill-opacity=".25"/>'
body += elp(700, 300, 80, 150, '#d8924a', 0).replace('<ellipse', '<ellipse fill-opacity=".6"')
body += poly([(200, 270), (260, 255), (260, 345), (200, 330)], '#c9d1dc', 5) + rect(60, 275, 150, 50, '#3f6bb0', 5, 8) + rect(40, 285, 28, 30, '#6a7088', 4, 6) + circ(130, 300, 8, '#e8c95a', 2)
body += txt(160, 390, 'old torch', 22, W) + txt(700, 520, 'dim orange beam', 22, W)
put('sci.electricity.circuits.L4', 'spot.5', body)

# ---------- sunbeam through a window with floating specks ----------
body = bg('#2b2f3e') + rect(60, 60, 260, 360, '#bfe3f0', 6) + ln(190, 60, 190, 420, INK, 6) + ln(60, 240, 320, 240, INK, 6)
body += poly([(60, 60), (320, 60), (700, 520), (330, 520)], '#fff1a8', 0, 'fill-opacity=".38"').replace('stroke-width="0"', 'stroke-width="0"')
body += poly([(60, 420), (320, 420), (760, 560), (330, 560)], '#fff1a8', 0, 'opacity="0"')
rr = random.Random(6)
for _ in range(34):
    t = rr.random(); x = 120 + t * 460 + rr.randint(-30, 30); y = 120 + t * 360 + rr.randint(-40, 40)
    body += circ(round(x), round(y), rr.choice((2, 3, 4)), W, 0)
body += rect(0, 540, 800, 60, '#5a4a3a', 0) + txt(400, 575, 'A sunbeam through a window, with floating specks', 22, W)
put('sci.air.air-around-us.L5', 'spot.4', body)

# ---------- hot-oil / drain: blocked drain with plastic ----------
body = bg('#cfd3d8') + rect(0, 0, 800, 330, '#b9bfc8', 0) + rect(0, 330, 800, 270, '#8d939c', 0) + ln(0, 330, 800, 330, INK, 6)
body += rect(0, 360, 800, 160, '#7a7f88', 0) + rect(0, 370, 800, 130, '#6a8aa5', 0) + ln(0, 370, 800, 370, INK, 4) + ln(0, 500, 800, 500, INK, 4)
body += rect(280, 350, 18, 170, '#4a4f60', 3) + rect(520, 350, 18, 170, '#4a4f60', 3)
rr = random.Random(12)
for _ in range(7):
    x, y = rr.randint(60, 700), rr.randint(380, 470)
    body += poly([(x, y), (x + 50, y - 12), (x + 70, y + 20), (x + 22, y + 34)], rr.choice(('#f4f1e6', '#e8593b', '#4aa3df', '#f6c744')), 3, 'fill-opacity=".85"')
body += rect(330, 400, 36, 80, '#bfe3f0', 4, 8) + rect(340, 388, 16, 14, '#4aa3df', 3) + rect(560, 410, 34, 74, '#d7e8d0', 4, 8) + rect(568, 398, 18, 14, '#e8593b', 3)
body += txt(400, 575, 'A drain blocked with plastic bags and bottles', 22)
put('sci.waste.reduce-reuse-recycle.L3', 'spot.5', body)

# ---------- ring of mushrooms ----------
def mush(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})">' + rect(-9, -4, 18, 40, '#f4f1e6', 4, 6) + pth('M-36,0 C-36,-40 36,-40 36,0Z', '#e8dcc0', 4) + '</g>')
body = bg('#cfe0bf') + rect(0, 420, 800, 180, '#7a5a34', 0) + ln(0, 420, 800, 420, INK, 4)
body += rect(330, 20, 140, 400, '#6a4a30', 5) + ''.join(pth(f'M{x},20 L{x + 6},420', 'none', 3, 'stroke="#4a3220"') for x in (360, 400, 440))
for k in range(9):
    a = math.radians(k * 40 + 10); x = 400 + 310 * math.cos(a); y = 495 + 45 * math.sin(a)
    body += mush(round(x), round(y) - 20, 1 + .25 * math.sin(a))
put('sci.plants.what-plants-need.L4', 'spot.6', body + txt(400, 590, 'A ring of mushrooms under a tree', 22))

# ---------- deliberately skipped: see report ----------
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

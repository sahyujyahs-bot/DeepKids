"""Code-drawn spot-it and set-up pictures (batch h526) for Science units: single objects, simple tools and plans.
python3 app/build/drawings_py/map_h526.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from map_h480 import (poly, rect, circ, elp, pth, ln, txt, plain, title, sun, stopwatch, pencil, table, phone, notebook, tick, cross,
                      WATER, GREY, LGREY, PAPER, CREAM, WARN, TICK, CROSS, INK, RED, ORG, YEL, BLUE, NIGHT, GREEN, TAN, BROWN, W, arrowl, wrap, pts)

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
STEEL, WALL, FLOOR, WOOD = '#c9ced9', '#f1dcb8', '#e8d3a8', '#c9a778'

# ---- kitchen scale showing 0 with empty steel bowl
b = rect(120, 400, 560, 40, '#a9b0c4', 4, 10)
b += poly([(180, 400), (220, 250), (580, 250), (620, 400)], '#d9dce6', 4)
b += rect(210, 280, 380, 40, '#2b2f45', 4, 6) + plain(400, 313, '0', 44, '#7de3a0', 'middle', 800)
b += pth('M240,190 Q400,150 560,190 L520,250 L280,250Z', STEEL, 4) + pth('M240,190 Q400,215 560,190', '#e9ecf3', 4)
b += txt(400, 480, 'empty steel bowl, scale reads 0', 22)
put('sci.nothing-and-forever.zero.L3', 'spot.4', b + title('Scale at zero'))

# ---- fridge with small circle of arrows
b = rect(200, 90, 320, 440, '#dfe9f7', 4, 18) + ln(200, 250, 520, 250, INK, 4)
b += rect(222, 150, 14, 70, GREY, 3, 6) + rect(222, 280, 14, 100, GREY, 3, 6)
cx, cy, r = 390, 370, 50
for k in range(3):
    a0 = math.radians(k * 120 + 15); a1 = math.radians(k * 120 + 105)
    p0 = (cx + r * math.cos(a0), cy + r * math.sin(a0)); p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
    b += arrowl([p0, (cx + r * math.cos((a0 + a1) / 2) * 1.08, cy + r * math.sin((a0 + a1) / 2) * 1.08), p1], RED, 5)
b += arrowl([(620, 300), (450, 350)], INK, 4) + txt(650, 270, 'a small circle', 21, a='middle') + txt(650, 296, 'of arrows', 21, a='middle') + txt(400, 570, 'on a fridge door', 22)
put('sci.order-chaos.cause-and-effect.L4', 'spot.3', b + title('Look at the fridge door'))

# ---- glass on its side with puddle
b = poly([(40, 330), (760, 330), (790, 560), (10, 560)], WOOD, 4)
b += elp(430, 450, 190, 52, '#9fd0f0', 3) + pth('M330,440 q30,-14 70,-6', 'none', 3, 'style="stroke:#e8f4fb"')
b += poly([(140, 400), (140, 340), (400, 330), (400, 410)], '#e8f4fb', 4) + elp(140, 370, 22, 38, '#cfe6f5', 4) + elp(400, 370, 22, 40, '#f6fbff', 4)
b += txt(400, 585, 'a glass on its side, with a small puddle', 22)
put('sci.order-chaos.cause-and-effect.L4', 'setup.a1.0', b + title('Glass on its side'))

# ---- column of five answers with arrows
b = ''
for i in range(5):
    y = 80 + i * 100
    b += rect(250, y, 300, 60, '#ffffff', 4, 14) + plain(400, y + 40, f'answer {i + 1}', 26, a='middle')
    if i < 4: b += arrowl([(400, y + 62), (400, y + 98)], RED, 5)
put('sci.order-chaos.cause-and-effect.L4', 'setup.a3.1', b + title('Each answer leads to the next'))

# ---- three labels on the table: A, B, Equally likely
b = rect(40, 330, 720, 36, WOOD, 4, 6) + rect(40, 366, 720, 170, '#b98f56', 4)
for x, w, s in ((60, 200, 'A'), (300, 200, 'B'), (540, 220, 'Equally likely')):
    b += rect(x, 232, w, 100, '#ffffff', 4, 10) + plain(x + w / 2, 297, s, 34 if len(s) < 3 else 28, a='middle', w=700)
b += txt(400, 580, 'three labels on the table', 22)
put('sci.order-chaos.entropy.L4', 'setup.g1.1', b + title('Three labels'))

# ---- snail shell on wall
b = rect(100, 80, 600, 470, '#e9c9a4', 4, 10)
for k in range(5): b += ln(100, 150 + k * 90, 700, 150 + k * 90, '#caa57e', 2)
sp = []
for i in range(0, 241):
    t = i / 240 * 4.6 * math.pi
    rr = 7 * math.exp(0.19 * t)
    sp.append((400 + rr * math.cos(t - math.pi / 2), 340 + rr * math.sin(t - math.pi / 2), 3 + rr * 0.30))
b += ''.join(circ(f'{x:.1f}', f'{y:.1f}', f'{r+3:.1f}', INK, 0) for x, y, r in sp)
b += ''.join(circ(f'{x:.1f}', f'{y:.1f}', f'{r:.1f}', '#f2d9b0', 0) for k, (x, y, r) in enumerate(sp))
b += circ(400, 340, 4, INK, 1) + txt(400, 120, 'tip pointing up', 22) + arrowl([(400, 135), (400, 328)], RED, 4)
b += txt(400, 585, 'the spiral coils out from the tip', 22)
put('sci.patterns-symmetry.symmetry-in-nature.L4', 'spot.5', b + title('A shell on a wall'))

# ---- road cutting
b = rect(0, 60, 800, 430, '#bfe3f5', 0)
cols = ['#c9784a', '#e3b46a', '#a9573a', '#ead7a0', '#8c6a4a', '#d99a5a', '#b9a07a']
b += poly([(0, 190), (300, 160), (560, 190), (800, 240), (800, 500), (0, 500)], '#d9a56a', 4)
for i, c in enumerate(cols):
    y = 190 + i * 48
    b += f'<clipPath id="c{i}"><polygon points="0,190 300,160 560,190 800,240 800,500 0,500"/></clipPath><polygon clip-path="url(#c{i})" points="0,{y+8*(i%2)} 300,{y-10} 560,{y+16} 800,{y+40} 800,{y+40+48} 560,{y+16+48} 300,{y-10+48} 0,{y+48+8*(i%2)}" fill="{c}"/>'
b += poly([(0, 190), (300, 160), (560, 190), (800, 240), (800, 500), (0, 500)], 'none', 4)
b += rect(0, 490, 800, 60, '#6b6f7e', 4) + ln(40, 520, 760, 520, '#f6e9a8', 5, '30 24')+txt(400,120,'a road cut through a hill',22)
b += txt(400, 585, 'stripes of different colours in the cut hillside', 22)
put('sci.planet-earth.rocks.L4', 'spot.1', b + title('A road cutting'))

# ---- sixteen cards and a tall chart of five coloured steps
b = ''
for i in range(16):
    r, c = divmod(i, 4)
    b += rect(60 + c * 100, 90 + r * 110, 80, 96, '#ffffff', 4, 8) + plain(100 + c * 100, 150 + r * 110, '?', 34, GREY, 'middle', 800)
steps = ['#c0392b', '#ef8a3c', '#f6c744', '#9ad07a', '#4aa3df']
for i, c in enumerate(steps): b += rect(530, 90 + i * 87, 200, 87, c, 4, 0)
b += txt(630, 570, 'a tall chart of five coloured steps', 20) + txt(230, 570, '16 cards', 21)
put('sci.planet-earth.volcanoes-and-earthquakes.L5', 'setup.g1.0', b + title('Cards and the chart'))

# ---- sugarcane cut end
b = rect(100, 280, 600, 90, '#a07a4a', 4, 20) + ln(260, 280, 260, 370, INK, 3) + ln(500, 280, 500, 370, INK, 3)
b += elp(690, 325, 30, 45, '#e9e3c0', 4) + f'<ellipse cx="690" cy="325" rx="30" ry="45" fill="none"/>'
b = rect(0, 70, 800, 520, '#fff6e0', 0) + b
# big cut end drawn large
b += circ(400, 200, 0, 'none', 0)
b = rect(0, 0, 0, 0, 'none', 0)
b += circ(400, 300, 190, '#efe6b8', 5) + circ(400, 300, 168, '#f6efcc', 3)
import random
rnd = random.Random(5)
dots = []
for _ in range(400):
    a = rnd.uniform(0, 2 * math.pi); rr = 165 * math.sqrt(rnd.uniform(0, 1))
    x, y = 400 + rr * math.cos(a), 300 + rr * math.sin(a)
    if all((x - p) ** 2 + (y - q) ** 2 > 22 ** 2 for p, q in dots): dots.append((x, y))
for x, y in dots: b += circ(f'{x:.0f}', f'{y:.0f}', 4.5, '#8a5a34', 1.5)
b += txt(400, 540, 'cut end of a sugarcane stick: many small dots', 22) + arrowl([(640, 150), (dots[0][0] + 8, dots[0][1] - 6)], INK, 4) + txt(660, 135, 'one dot', 21, a='middle')
put('sci.plants.inside-plants.L5', 'spot.3', b + title('The cut end'))

# ---- cut bottle with hole and soil
b = rect(0, 0, 0, 0, 'none', 0)
b += poly([(270, 150), (530, 150), (550, 480), (250, 480)], '#dff0fa', 4) + poly([(270, 150), (530, 150), (550, 480), (250, 480)], 'none', 4)
b += poly([(264, 230), (536, 230), (550, 480), (250, 480)], '#8a5a34', 0)
b += poly([(264, 230), (536, 230), (550, 480), (250, 480)], 'none', 0)
for x, y in ((300, 300), (380, 340), (470, 280), (430, 400), (330, 420), (500, 440), (360, 260)): b += circ(x, y, 5, '#6a4224', 1)
b += poly([(270, 150), (530, 150), (550, 480), (250, 480)], 'none', 4)
b += rect(380, 478, 40, 8, W, 0) + circ(400, 482, 12, '#fff6e0', 4)
b += ln(262, 150, 538, 150, INK, 4) + txt(160, 230, 'soil', 22) + arrowl([(200, 235), (290, 290)], INK, 4)
b += txt(660, 520, 'hole in the bottom', 20) + arrowl([(640, 500), (418, 486)], INK, 4)
b += txt(400, 560, 'a cut bottle, filled with soil', 22)
put('sci.seeds-and-life-cycles.seed-dispersal.L3', 'setup.a4.0', b + title('The soil bottle'))
# ---- very bright dot low over city rooftops at dusk
def dusk_sky():
    stops = ['#2b2f6b', '#6a4a8f', '#d9806a', '#f4b46a']
    return ''.join(rect(0, i * 150, 800, 151, c, 0) for i, c in enumerate(stops))
def star_dot(x, y):
    return circ(x, y, 22, '#fff6c8', 0, 'fill-opacity=".35"') + circ(x, y, 12, '#ffffff', 0) + ''.join(ln(x + math.cos(a) * 16, y + math.sin(a) * 16, x + math.cos(a) * 30, y + math.sin(a) * 30, '#fff6c8', 3) for a in [k * math.pi / 2 for k in range(4)])
def white_title(s): return title(s).replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
def night_txt(x, y, s, size=22): return txt(x, y, s, size, W).replace('stroke:#fff6e0', 'stroke:#2b2f6b')
b = dusk_sky()
b += star_dot(300, 330)
roofs = [(0, 440, 120, 160), (110, 410, 100, 190), (200, 450, 140, 150), (330, 400, 90, 200), (410, 440, 130, 160), (530, 420, 110, 180), (630, 450, 170, 150)]
for x, y, w, h in roofs: b += rect(x, y, w, h, '#2a2440', 3)
for x, y, w, h in roofs:
    for wx in range(x + 14, x + w - 20, 28):
        for wy in range(y + 24, 580, 40):
            if (wx * 7 + wy * 3) % 5 < 2: b += rect(wx, wy, 10, 14, '#ffd86a', 0)
b += rect(450, 405, 8, 36, '#2a2440', 2) + rect(600, 395, 6, 26, '#2a2440', 2)
b += night_txt(300, 285, 'very bright dot')
put('sci.sky.solar-system.L3', 'spot.0', b + white_title('Dusk over the rooftops'))

# ---- bright steady dot over palm trees at dusk
b = dusk_sky() + star_dot(490, 320)
b += rect(0, 540, 800, 60, '#1e1a30', 0)
def palm(x, base, h, sc=1):
    g = poly([(x - 6, base), (x + 6, base), (x + 3, base - h), (x - 3, base - h)], '#1e1a30', 0)
    for a in (-160, -125, -90, -55, -20, 15, 195):
        r = math.radians(a); ex, ey = x + math.cos(r) * 90 * sc, base - h + math.sin(r) * 55 * sc + 30 * sc * abs(math.cos(r))
        g += pth(f'M{x},{base-h} Q{x+math.cos(r)*50*sc},{base-h+math.sin(r)*70*sc-20} {ex:.0f},{ey:.0f}', 'none', 7, 'style="stroke:#1e1a30"')
    return g
for x, h, sc in ((60, 300, 1), (200, 340, 1.1), (340, 270, .9), (700, 330, 1.1), (780, 280, .8)): b += palm(x, 560, h, sc)
b += night_txt(490, 270, 'bright, steady dot')
put('sci.sky.sun-moon-stars.L3', 'spot.0', b + white_title('Dusk behind the palms'))

# ---- ring of eight moon shapes joined by arrows
DARK, LIT = '#3a3f66', '#f6efc4'
def moon(x, y, r, k):
    """k 0..7: new, waxing crescent, first quarter, waxing gibbous, full, waning gibbous, last quarter, waning crescent"""
    if k == 0: return circ(x, y, r, DARK, 3.5)
    if k == 4: return circ(x, y, r, LIT, 3.5)
    right = k < 4; sw = 1 if right else 0
    b = circ(x, y, r, DARK, 0) + f'<path d="M{x},{y-r} A{r},{r} 0 0 {sw} {x},{y+r}Z" fill="{LIT}"/>'
    if k in (1, 7): b += f'<ellipse cx="{x}" cy="{y}" rx="{r*.55:.1f}" ry="{r}" fill="{DARK}"/>'
    if k in (3, 5): b += f'<ellipse cx="{x}" cy="{y}" rx="{r*.55:.1f}" ry="{r}" fill="{LIT}"/>'
    return b + circ(x, y, r, 'none', 3.5)
b = ''
cx, cy, R = 400, 330, 205
ang = lambda k: -math.pi / 2 + k * math.pi / 4
for k in range(8):
    a0, a1 = ang(k) + .30, ang(k + 1) - .30
    p0 = (cx + R * math.cos(a0), cy + R * math.sin(a0)); p1 = (cx + R * math.cos(a1), cy + R * math.sin(a1))
    am = (a0 + a1) / 2; pm = (cx + R * 1.0 * math.cos(am), cy + R * math.sin(am))
    b += arrowl([p0, pm, p1], RED, 5)
for k in range(8): b += moon(cx + R * math.cos(ang(k)), cy + R * math.sin(ang(k)), 36, k)
b += plain(400, 325, 'one page', 26, a='middle') + plain(400, 355, 'eight Moons', 26, a='middle')
put('sci.sky.sun-moon-stars.L2', 'setup.a1.2', b + title('Eight Moons in a ring'))

# ---- phone showing a ladder of lines for a sung 'aa'
b = phone(250, 70, 300, 480, '#10172e')
for i in range(9):
    y = 150 + i * 42
    b += ln(280, y, 520, y, '#5d6a9a', 2)
pitch = [(285, 400), (315, 400), (330, 360), (360, 358), (375, 316), (420, 316), (435, 276), (470, 274), (490, 276)]
b += f'<polyline points="{pts(pitch)}" fill="none" stroke="#7de3a0" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
b += txt(400, 585, 'the phone shows a ladder of lines for a sung "aa"', 21)
put('sci.sound.music.L4', 'setup.a3.1', b + title('The same phone, a sung "aa"'))

# ---- temple bell swinging with faint vibration lines
b = rect(160, 80, 480, 30, '#8a5a34', 4, 6)
b += f'<g transform="rotate(14 400 110)">' + ln(400, 110, 400, 190, INK, 5) + ln(400, 190, 400, 242, INK, 5) + rect(388, 180, 24, 24, '#b9852a', 3.5, 6)
b += pth('M345,430 Q345,280 400,238 Q455,280 455,430 Q470,445 480,462 L320,462 Q330,445 345,430Z', '#e0a73a', 4.5) + ln(352, 360, 448, 360, '#a77a1f', 4) + ln(344, 400, 456, 400, '#a77a1f', 4)
b += pth('M340,462 Q400,478 460,462', 'none', 3.5) + circ(400, 487, 14, '#8a5a34', 3.5) + '</g>'
for k in range(3):
    b += f'<path d="M{560+k*45},350 q18,40 0,80" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round" opacity="{1-k*.3}"/>'
    b += f'<path d="M{240-k*45},350 q-18,40 0,80" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round" opacity="{1-k*.3}"/>'
b += txt(400, 560, 'a brass bell, swinging', 22)
put('sci.sound.sources-of-sound.L3', 'spot.0', b + title('A swinging bell'))

# ---- table of tries with sketches of calm and rough patches
b = rect(60, 100, 680, 420, W, 4, 6) + rect(60, 100, 680, 60, '#dfe9f7', 4)
b += ln(300, 100, 300, 520, INK, 3) + ln(520, 100, 520, 520, INK, 3)
for i in range(1, 4): b += ln(60, 160 + i * 90, 740, 160 + i * 90, INK, 3)
b += plain(180, 140, 'try', 26) + plain(410, 140, 'calm patch', 26) + plain(630, 140, 'rough patch', 26)
for i in range(4):
    y = 205 + i * 90
    b += plain(180, y + 14, str(i + 1), 34, w=700)
    b += pth(f'M330,{y} q20,0 40,0 t40,0 t40,0 t40,0', 'none', 4, f'style="stroke:{BLUE}"').replace(f'stroke="{INK}"', f'stroke="{BLUE}"')
    b += pth(f'M550,{y+8} l16,-26 l14,34 l16,-34 l14,30 l16,-32 l14,28 l16,-24', 'none', 4).replace(f'stroke="{INK}"', f'stroke="{RED}"')
put('sci.sound.waves.L5', 'setup.ch1.2', b + title('Table of tries'))

# ---- torch shining on a ball, round shadow on wall
b = rect(0, 70, 800, 340, '#efe3c8', 0) + rect(0, 410, 800, 190, '#c9a778', 0) + ln(0, 410, 800, 410, INK, 4)
b += rect(600, 70, 200, 340, '#e6d6ae', 0) + ln(600, 70, 600, 410, INK, 4)
b += poly([(180, 285), (600, 130), (600, 350), (180, 325)], '#ffe28a', 0, 'fill-opacity=".45"')
b += elp(670, 240, 70, 100, '#fff2b8', 0) + elp(670, 240, 36, 40, '#3a3f66', 0).replace('rx="36" ry="40"', 'rx="40" ry="46"')
b += poly([(100, 285), (180, 265), (180, 345), (100, 325)], '#e8793b', 4) + rect(40, 287, 62, 36, '#2b2f45', 4, 8)
b += circ(400, 305, 42, '#4aa3df', 4) + ln(376, 285, 390, 274, W, 5)
b += txt(80, 400 + 60, 'torch', 22) + txt(400, 460, 'ball', 22) + txt(680, 460, 'round shadow', 21)
b += txt(400, 540, 'the shadow of a ball is round', 22)
put('sci.space-time.dimensions.L4', 'setup.a2.0', b + title('Torch, ball and wall'))

# ---- pencil standing on paper with long shadow
b = poly([(70, 440), (730, 440), (770, 560), (30, 560)], W, 4)
b += poly([(385, 480), (415, 480), (700, 500), (700, 524)], '#b9bfce', 0)
b += rect(380, 200, 40, 285, '#f6c744', 4, 0) + poly([(380, 200), (420, 200), (400, 140)], '#f3d9b0', 4) + poly([(392, 168), (408, 168), (400, 140)], INK, 2)
b += txt(400, 120, 'a pencil standing up', 22) + txt(580, 475, 'a long shadow', 22)
b += sun(110, 150, 34)
put('sci.space-time.time.L4', 'spot.6', b + title('Pencil and shadow'))

# ---- sink full of soap bubbles, greasy plate, sponge
b = rect(60, 340, 680, 220, '#c9ced9', 4, 20) + rect(90, 370, 620, 170, '#e8f1fa', 3, 14)
b += rect(90, 390, 620, 150, '#bfe3f5', 0, 14)
for x, y, r in ((130, 400, 38), (200, 380, 46), (290, 395, 36), (370, 372, 50), (460, 392, 40), (540, 378, 46), (620, 398, 36), (680, 410, 24), (250, 430, 30), (420, 430, 28), (580, 430, 30)):
    b += circ(x, y, r, '#f4fbff', 3, 'fill-opacity=".9"') + circ(x - r * .35, y - r * .35, r * .18, W, 0)
b += pth('M120,330 L120,250 Q120,215 170,215 L220,215', 'none', 12, 'style="stroke:#9aa0b4"') + rect(210, 205, 20, 40, '#9aa0b4', 3, 4)
b += elp(540, 300, 110, 32, '#ffffff', 4) + elp(540, 296, 80, 20, '#f2ede0', 2) + circ(520, 296, 10, '#e2b24a', 0, 'fill-opacity=".7"') + circ(560, 300, 8, '#e2b24a', 0, 'fill-opacity=".7"')
b += rect(300, 280, 90, 50, '#f6c744', 4, 10) + rect(300, 318, 90, 14, '#4aa86a', 4, 6)
b += txt(540, 262, 'greasy plate', 21) + txt(345, 262, 'sponge', 21) + txt(400, 592, 'a sink full of soap bubbles', 22)
put('sci.states.dissolving.L4', 'spot.6', b + title('Washing up'))

# ---- colander with rice over a pan, cloudy water
b = rect(190, 400, 420, 120, '#c9ced9', 4, 14) + rect(190, 400, 420, 26, '#9aa0b4', 3, 8) + elp(400, 410, 210, 18, '#e9eef0', 3)
b += rect(600, 440, 120, 22, '#9aa0b4', 3, 10)
b += pth('M250,170 L550,170 L520,300 Q400,350 280,300Z', '#dfe3ec', 4.5) + rect(235, 162, 330, 16, '#c9ced9', 4, 8)
for x in range(300, 510, 36):
    for y in (210, 245, 280):
        b += circ(x + (y % 2) * 18, y, 3.5, INK, 0)
b += ''.join(elp(300 + (i * 37) % 200, 190 + (i * 53) % 28, 11, 5, '#fffdf5', 1.5, (i * 31) % 90) for i in range(14))
for x in (320, 390, 440, 480):
    b += pth(f'M{x},315 q-6,30 0,60', 'none', 8).replace(f'stroke="{INK}"', 'stroke="#cfd8dc"')
b += txt(640, 215, 'colander of rice', 21, a='middle') + txt(400, 570, 'cloudy water falls into the pan', 22)
put('sci.states.dissolving.L5', 'spot.4', b + title('Washing rice'))

# ---- steel bowl floating in a bucket, and the same bowl sunk
def bucket(x, y, level, sunk):
    b = f'<path d="M{x-90},{y-200} L{x-70},{y} L{x+70},{y} L{x+90},{y-200}Z" fill="{WATER}" fill-opacity=".55" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    wl = y - level
    b += f'<clipPath id="k{x}"><polygon points="{x-90},{y-200} {x-70},{y} {x+70},{y} {x+90},{y-200}"/></clipPath><rect clip-path="url(#k{x})" x="{x-100}" y="{wl}" width="200" height="{y-wl}" fill="{BLUE}" fill-opacity=".55"/>'
    r = wl - 26 if not sunk else y - 60
    b += pth(f'M{x-56},{r} Q{x},{r+88} {x+56},{r}Z', '#c9ced9', 4)
    b += ln(x - 90, wl, x + 90, wl, '#2f7fc1', 3)
    b += pth(f'M{x-90},{y-200} L{x-70},{y} L{x+70},{y} L{x+90},{y-200}', 'none', 4.5)
    return b
b = bucket(210, 450, 170, False) + bucket(590, 450, 170, True)
b += txt(210, 500, 'bowl floats', 24) + txt(590, 500, 'same bowl, sunk', 24) + txt(400, 570, 'steel bowl in a bucket of water', 22)
put('sci.states.floating-and-sinking.L5', 'spot.0', b + title('Floating and sinking'))

# ---- spoon dripping golden rope of honey onto a dosa
b = elp(400, 470, 330, 80, '#e0b060', 4) + elp(400, 462, 300, 66, '#eac47a', 2)
for x, y in ((280, 460), (360, 480), (470, 450), (520, 485), (330, 430), (440, 500)): b += circ(x, y, 5, '#c98a3c', 0)
b += pth('M400,120 Q390,230 400,300 Q408,360 400,430', 'none', 14).replace(f'stroke="{INK}"', 'stroke="#e29a1c"')
b += elp(400, 460, 70, 18, '#e29a1c', 3)
b += pth('M230,110 L360,150', 'none', 14) + pth('M360,150 Q410,120 440,160 Q440,205 395,205 Q350,190 360,150Z', '#c9ced9', 4)
b += pth('M388,200 Q400,225 400,252', 'none', 0)
b += txt(640, 330, 'a slow golden rope', 22, a='middle') + txt(400, 540, 'dosa', 22) + txt(400, 585, 'honey pours slowly onto a dosa', 22)
put('sci.states.liquids-up-close.L3', 'spot.0', b + title('Honey on a dosa'))

# ---- tube light flickering on, faint glow at each end
b = rect(0, 0, 800, 600, '#2b2f45', 0)
b += rect(70, 260, 20, 80, '#c9ced9', 3.5, 4) + rect(710, 260, 20, 80, '#c9ced9', 3.5, 4) + rect(90, 270, 620, 60, '#eef1f5', 4, 30)
b += elp(115, 300, 70, 70, '#ffd86a', 0).replace('<ellipse', '<ellipse opacity=".3"') + elp(685, 300, 70, 70, '#ffd86a', 0).replace('<ellipse', '<ellipse opacity=".3"')
b += rect(90, 270, 90, 60, '#fff2b8', 0, 30) + rect(620, 270, 90, 60, '#fff2b8', 0, 30) + rect(90, 270, 620, 60, 'none', 4, 30)
b += ln(400, 200, 400, 245, W, 0)
b += txt(400, 420, 'glows first at the two ends, then flickers on', 22, W).replace('stroke:#fff6e0', 'stroke:#2b2f45') + txt(400, 470, 'a tube light', 22, W).replace('stroke:#fff6e0', 'stroke:#2b2f45')
put('sci.states.plasma.L4', 'spot.0', b + white_title('A tube light switching on'))

# ---- two lists on paper headed same and different
b = notebook(80, 90, 640, 440)
b += ln(400, 110, 400, 520, INK, 3)
b += plain(240, 150, 'Same', 34, w=700) + plain(560, 150, 'Different', 34, w=700) + ln(130, 168, 350, 168, INK, 3) + ln(450, 168, 670, 168, INK, 3)
for i in range(4): b += circ(130, 220 + i * 60, 5, GREY, 0) + circ(450, 220 + i * 60, 5, GREY, 0)
b += pencil(640, 495, -30, 90)
put('sci.the-very-small.antimatter.L5', 'setup.a1.2', b + title('Two lists'))

# ---- table with area, time and number of muons in four rows
tb, c = table(90, 110, [170, 170, 280], 90, 5, None)
b = tb
for i, h in enumerate(('area', 'time', 'number of muons')): b += plain(*c(0, i), h, 24, a='middle').replace('<text', '<text dy="9"')
b += txt(400, 590, 'four rows to fill in', 22)
put('sci.the-very-small.particle-zoo.L5', 'setup.a2.2', b + title('Muon table'))

# ---- deep tub with five blocks stacked in steps on one side
b = rect(100, 160, 600, 380, '#dfe9f7', 4, 14) + rect(100, 160, 600, 16, '#c9d6ea', 3, 8)
# steps: left side, bottom block longest
for i in range(5):
    w = 60 * (5 - i)
    b += rect(116, 502 - (i + 1) * 40, w, 40, ['#e8793b', '#f2a53c', '#f6c744', '#9ad07a', '#4aa3df'][i], 3.5, 3)
b += txt(400, 590, 'a deep tub with five blocks stacked in steps on one side', 21)
put('sci.water.rainwater-harvesting.L3', 'setup.a4.0', b + title('Tub and blocks'))

# ---- tumbler wrapped in a woollen sock standing on a tissue
b = rect(60, 470, 680, 40, WOOD, 4, 6) + rect(60, 510, 680, 70, '#b98f56', 4)
b += poly([(180, 462), (620, 462), (640, 486), (160, 486)], '#fffdf5', 3.5)
b += poly([(300, 190), (500, 190), (485, 465), (315, 465)], '#e8f4fb', 4)
b += poly([(300, 250), (500, 250), (490, 465), (310, 465)], '#d9534f', 4)
for k in range(11): b += ln(306 + k * 0.0, 262 + k * 18, 494, 262 + k * 18, '#a63a37', 2.5)
b += poly([(300, 250), (500, 250), (502, 224), (298, 224)], '#e8786f', 3.5)
b += txt(640, 330, 'tumbler in a woollen sock', 21, a='middle') + txt(200, 440, 'tissue', 21, a='middle') + arrowl([(220, 445), (260, 470)], INK, 3)
b += txt(400, 585, 'stands on a tissue', 22)
b = f'<g transform="translate(0 -30)">{b}</g>'
put('sci.weather.clouds-and-rain.L4', 'setup.ch1.1', b + title('Tumbler in a sock'))

# ---- bright clothes on a line across a balcony
b = rect(30, 470, 740, 24, '#a9b0c4', 4, 4) + rect(30, 494, 740, 70, '#dfe3ec', 4)
for x in range(60, 770, 50): b += rect(x, 440, 8, 30, '#a9b0c4', 3, 2)
b += ln(30, 440, 770, 440, '#a9b0c4', 5)
b += rect(50, 100, 14, 340, '#8a8fa6', 3, 3) + rect(736, 100, 14, 340, '#8a8fa6', 3, 3) + ln(57, 130, 743, 130, INK, 4)
def shirt(x, c, tilt):
    y = 132
    return (f'<g transform="rotate({tilt} {x} {y})">' + poly([(x - 22, y), (x - 58, y + 30), (x - 42, y + 54), (x - 26, y + 42), (x - 26, y + 140), (x + 26, y + 140), (x + 26, y + 42), (x + 42, y + 54), (x + 58, y + 30), (x + 22, y)], c, 4)
            + rect(x - 6, y - 10, 12, 20, '#e9ecf3', 2.5, 2) + '</g>')
def cloth(x, w, h, c, tilt):
    y = 132
    return f'<g transform="rotate({tilt} {x} {y})">' + rect(x - w / 2, y, w, h, c, 4, 3) + rect(x - 6, y - 10, 12, 20, '#e9ecf3', 2.5, 2) + '</g>'
b += shirt(150, '#e8593b', -14) + cloth(270, 70, 160, '#4aa3df', -10) + shirt(390, '#f6c744', -14) + cloth(510, 90, 110, '#8a4fb3', -12) + shirt(640, '#4aa86a', -14)
for y in (260, 320, 380): b += pth(f'M90,{y} q40,-14 80,0', 'none', 3.5, 'style="stroke:#7a90c0"').replace(f'stroke="{INK}"', 'stroke="#7a90c0"')
b += txt(400, 541, 'clothes flapping on a line across a flat balcony', 20) + txt(130, 240, 'wind', 21)
put('sci.air.air-around-us.L1', 'spot.1', b + title('Washing in the wind'))

# ---- two strips of newspaper being pulled, one wet and one dry
def strip(x, y, w, wet):
    b = rect(x, y, w, 56, '#e9e6dc' if not wet else '#c9c6b8', 3.5, 2)
    for k in range(3): b += ln(x + 8, y + 14 + k * 14, x + w - 8, y + 14 + k * 14, '#9aa0b4' if not wet else '#7f8190', 3)
    if wet: b += ''.join(circ(x + 30 + k * 55, y + 40, 4, '#4aa3df', 0) for k in range(int(w / 55)))
    return b
b = ''
for y, wet, lab in ((130, False, 'dry strip'), (340, True, 'wet strip')):
    b += strip(190, y, 420, wet) + arrowl([(180, y + 28), (90, y + 28)], RED, 6) + arrowl([(620, y + 28), (710, y + 28)], RED, 6)
    b += txt(400, y + 100, lab, 24)
b += txt(400, 575, 'pull both strips the same way', 22)
put('sci.chemistry.bonds.L5', 'spot.6', b + title('Pulling newspaper strips'))

# ---- notice board with pinned papers
b = rect(100, 100, 600, 400, '#c9a778', 6, 8) + rect(118, 118, 564, 364, '#d9a15a', 3, 4)
for x, y, w, h, c, t in ((150, 150, 130, 160, '#ffffff', -3), (310, 140, 160, 120, '#fff6a8', 2), (500, 150, 150, 170, '#ffd0d8', -2), (170, 340, 150, 120, '#c8e8ff', 3), (360, 300, 130, 160, '#ffffff', -2), (530, 350, 130, 110, '#d8f2c4', 3)):
    cxm = x + w / 2
    b += f'<g transform="rotate({t} {cxm} {y+h/2})">' + rect(x, y, w, h, c, 3.5, 2) + ''.join(ln(x + 14, y + 36 + k * 20, x + w - 14, y + 36 + k * 20, '#aab0c4', 3) for k in range(int((h - 50) // 20) + 1)) + circ(cxm, y + 14, 7, RED, 2.5) + '</g>'
b += txt(400, 550, 'paper notices pinned to a board', 22) + txt(400, 580, 'in a building lobby', 22)
put('sci.community.community-and-helpers.L3', 'spot.3', b + title('The notice board'))

# ---- back of a cycle at night with glowing red reflector
b = rect(0, 0, 800, 600, '#1f2440', 0) + rect(0, 480, 800, 120, '#2e3350', 0)
b += rect(386, 215, 28, 275, '#3a4166', 0, 14) + rect(396, 215, 8, 275, '#4a5280', 0)
b += rect(396, 170, 8, 60, '#4a5280', 0) + pth('M340,165 Q400,150 460,165 Q400,190 340,165Z', '#5a628c', 0)
b += elp(400, 300, 60, 70, '#e8593b', 0).replace('<ellipse', '<ellipse opacity=".25"') + rect(378, 268, 44, 64, '#c0392b', 4, 8) + rect(385, 275, 30, 50, '#ff5a4a', 0, 5)
b += pth('M390,284 l9,-8', 'none', 4).replace(f'stroke="{INK}"', 'stroke="#ffd0c8"')
b += txt(400, 540, 'a glowing red reflector at the back of a cycle', 21, W).replace('stroke:#fff6e0', 'stroke:#1f2440') + txt(400, 570, 'seen at night', 21, W).replace('stroke:#fff6e0', 'stroke:#1f2440')
put('sci.community.transport-and-communication.L3', 'spot.0', b + white_title('A cycle in the dark'))

# ---- cup draining over a sink and a stopwatch on the counter
b = rect(40, 400, 720, 40, '#c9a778', 4, 6) + rect(40, 440, 720, 140, '#b98f56', 4)
b += rect(110, 360, 320, 40, '#c9ced9', 4, 8) + rect(130, 372, 280, 20, '#8f96ad', 2, 4)
b += rect(170, 290, 30, 70, '#8a5a34', 3.5, 3) + rect(250, 290, 30, 70, '#8a5a34', 3.5, 3)
b += poly([(180, 180), (270, 180), (260, 290), (190, 290)], '#e8f4fb', 4) + poly([(185, 220), (265, 220), (260, 290), (190, 290)], BLUE, 3).replace('fill="#4aa3df"', 'fill="#4aa3df" fill-opacity=".6"')
b += circ(225, 300, 7, BLUE, 0) + ln(225, 310, 225, 360, BLUE, 6)
b += circ(200, 275, 4, W, 0)
b += stopwatch(590, 320, 62, sweep=120) + rect(530, 385, 120, 15, '#e0d6bc', 0)
b += txt(225, 150, 'cup with a small hole', 21) + txt(590, 205, 'stopwatch', 22) + txt(400, 520, 'time how long the cup takes to drain', 22)
put('sci.electricity.current-and-resistance.L5', 'setup.a1.2', b + title('Cup, sink and stopwatch'))

# ---- rooftop with solar panel and water tank in full sun
b = rect(0, 70, 800, 530, '#bfe3f5', 0) + sun(690, 150, 40)
b += rect(60, 470, 680, 100, '#c9ced9', 4, 4) + rect(40, 456, 720, 20, '#a9b0c4', 4, 4)
b += poly([(120, 456), (310, 456), (350, 350), (160, 350)], '#2b4f9a', 4) + ''.join(ln(120 + k * 63 + (k) * 0, 456, 160 + k * 63, 350, '#7fa3e0', 2) for k in range(4)) + ln(140, 403, 330, 403, '#7fa3e0', 2)
b += ln(225, 456, 225, 470, INK, 4)
b += rect(480, 330, 130, 126, '#2f5f9a', 4, 10) + elp(545, 330, 65, 18, '#3f78bd', 4) + rect(500, 336, 6, 120, '#8fb6e8', 0) + rect(535, 300, 20, 12, '#2f5f9a', 4, 3)
for x in (500, 590): b += rect(x - 4, 450, 8, 14, '#6a6f7e', 2.5)
b += txt(250, 320, 'solar panel', 22) + txt(545, 285, 'water tank', 22) + txt(400, 530, 'a rooftop in full sun', 22)
put('sci.energy.sources-and-saving.L4', 'spot.5', b + title('On the rooftop'))

# ---- ball bounces as shrinking arcs on tiled floor
b = poly([(0, 400), (800, 400), (800, 600), (0, 600)], '#e8d9b8', 0)
for k in range(0, 9): b += ln(k * 100 - 40, 600, 100 + k * 56, 400, '#c9b88f', 2)
for y in (440, 490, 550): b += ln(0, y, 800, y, '#c9b88f', 2)
b += ln(0, 400, 800, 400, INK, 4)
xs = [80, 300, 470, 580, 640]; hs = [270, 150, 80, 38]
for i in range(4):
    x0, x1, h = xs[i], xs[i + 1], hs[i]
    b += f'<path d="M{x0},400 Q{(x0+x1)/2},{400-2*h} {x1},400" fill="none" stroke="{RED}" stroke-width="4.5" stroke-dasharray="10 8" stroke-linecap="round"/>'
for x in xs[1:-1]: b += elp(x, 404, 14, 5, '#c9b88f', 0)
b += circ(80, 130, 26, '#4aa3df', 4) + ln(64, 116, 76, 108, W, 4) + arrowl([(110, 150), (150, 205)], INK, 4)
b += txt(400, 580, 'each bounce is lower than the one before', 22) + txt(200, 100, 'dropped from here', 21)
put('sci.energy.transfers.L5', 'spot.2', b + title('A bouncing ball'))

# ---- drainpipe ending in a round covered pit
b = rect(0, 70, 800, 340, '#bfe3f5', 0) + rect(0, 410, 800, 190, '#b98f56', 0) + ln(0, 410, 800, 410, INK, 4)
b += rect(60, 90, 170, 320, '#e9d8b4', 4) + rect(60, 340, 170, 6, '#c9b88f', 0) + ln(60, 220, 230, 220, '#c9b88f', 2)
b += rect(240, 130, 24, 260, '#9aa0b4', 4, 4) + pth('M252,390 Q252,430 300,432 L430,432', 'none', 24).replace(f'stroke="{INK}"', 'stroke="#9aa0b4"')
b += pth('M252,390 Q252,430 300,432 L430,432', 'none', 3).replace(f'stroke="{INK}"', 'stroke="#6a6f7e"')
b += elp(520, 432, 90, 24, '#6a6f7e', 4) + elp(520, 426, 84, 18, '#8f96ad', 2) + circ(520, 426, 6, '#6a6f7e', 2)
b += txt(150, 450, 'building', 22) + txt(340, 385, 'drainpipe', 22) + txt(560, 500, 'round covered pit', 22) + txt(400, 580, 'the rainwater pipe leads into a pit', 21)
put('sci.environment.conservation.L3', 'spot.2', b + title('Pipe and pit'))

# ---- steel tumbler of fizzing soda water
b = rect(0, 450, 800, 150, '#c9a778', 0) + ln(0, 450, 800, 450, INK, 4)
b += poly([(280, 160), (520, 160), (500, 450), (300, 450)], '#c9ced9', 4.5) + rect(268, 150, 264, 16, '#a9b0c4', 4, 8)
b += poly([(290, 205), (510, 205), (500, 450), (300, 450)], '#bfe3f5', 0, 'fill-opacity=".5"')
b += ln(310, 180, 322, 400, W, 6)
for x, y, r in ((340, 400, 9), (380, 360, 6), (420, 330, 10), (460, 280, 7), (360, 270, 8), (440, 400, 7), (400, 440, 6), (480, 360, 8), (350, 330, 5), (410, 240, 6)):
    b += circ(x, y, r, '#f4fbff', 2.5)
b += txt(400, 530, 'a steel tumbler of soda water', 22) + txt(640, 250, 'bubbles rise', 22) + arrowl([(640, 340), (640, 270)], INK, 4)
put('sci.evolution.fossils-and-extinction.L5', 'spot.7', b + title('Fizzing soda water'))

# ---- covered steel dabba on a shelf beside a stack of plates
b = rect(40, 380, 720, 26, WOOD, 4, 4) + rect(40, 406, 720, 14, '#a9825a', 3)
b += rect(110, 240, 200, 140, STEEL, 4.5, 14) + rect(104, 226, 212, 22, '#dde1ea', 4.5, 10) + rect(190, 208, 40, 18, '#a9b0c4', 4, 6)
b += ln(130, 300, 290, 300, '#a9b0c4', 3)
for k in range(6): b += elp(540, 366 - k * 14, 108, 18, '#ffffff', 3.5)
b += txt(210, 450, 'covered dabba', 22) + txt(540, 450, 'stack of plates', 22) + txt(400, 540, 'a covered steel dabba on a shelf', 22)
put('sci.food.caring-for-food.L1', 'spot.0', b + title('On the kitchen shelf'))

# ---- page with a table of five rows and two question columns
b = notebook(60, 70, 680, 480)
tb, c = table(90, 110, [100, 260, 260], 74, 6, None)
b += tb
for i, h in enumerate(('', 'Question 1', 'Question 2')): b += plain(*c(0, i), h, 25).replace('<text', '<text dy="9"') if h else ''
for r in range(1, 6): b += plain(*c(r, 0), str(r), 30, GREY, w=700).replace('<text', '<text dy="10"')
b += pencil(700, 515, -35, 80)
put('sci.body.how-we-breathe.L3', 'setup.a5.0', b + title('Table: five rows, two questions'))

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

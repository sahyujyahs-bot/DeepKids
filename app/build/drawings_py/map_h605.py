"""Code-drawn setup and 'spot it' pictures (batch h605): single objects, simple tools and set-ups.
python3 app/build/drawings_py/map_h605.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK
from l45_h320 import T, pts, thickline, arrowl

W, CREAM, RED, ORG, YEL, BLUE, GREEN = '#ffffff', '#fff6e0', '#e8593b', '#f28c28', '#f6c744', '#4aa3df', '#5fae4a'
WOOD, GREY, STEEL, BRASS, NIGHT, PAPER = '#c9a36a', '#c9d2dc', '#aab4c0', '#d9a93a', '#1f2a5c', '#fffdf5'
out = {}
def put(uid, key, body, title=None): out[f'{uid}__{key}'] = wrap((T(400, 42, title, 't') if title else '') + body)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, rot=0, sw=4): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def D(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}"' + ('' if 'stroke="' in extra else f' stroke="{INK}"') + f' stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def table(y=470): return R(0, y, 800, 600 - y, '#e3c48f', 0) + D(f'M0,{y} L800,{y}', sw=5)
def floor(y): return R(-10, y, 820, 620 - y, '#e3c48f', 0)
def tumbler(x, y, w, h, fill, level=.7):
    top = y + h * (1 - level)
    return (f'<path d="M{x},{top} L{x + w},{top} L{x + w - 8},{y + h} L{x + 8},{y + h}Z" fill="{fill}" stroke="none"/>'
            + D(f'M{x - 4},{y} L{x + 8},{y + h} L{x + w - 8},{y + h} L{x + w + 4},{y}') )
def label(x, y, s): return T(x, y, s, 's')

# --- enzymes L4 spot.1: apple halves and lemon
def apple_half(x, y, brown):
    s = D(f'M{x},{y - 70} C{x - 30},{y - 90} {x - 85},{y - 60} {x - 80},{y + 5} C{x - 76},{y + 62} {x - 35},{y + 90} {x},{y + 78} C{x + 35},{y + 90} {x + 76},{y + 62} {x + 80},{y + 5} C{x + 85},{y - 60} {x + 30},{y - 90} {x},{y - 70}Z', '#fdf3d0')
    if brown: s += D(f'M{x - 74},{y - 5} C{x - 70},{y + 50} {x - 35},{y + 82} {x},{y + 72} C{x + 35},{y + 82} {x + 70},{y + 50} {x + 74},{y - 5}', 'none', 16, 'stroke="#b87a3c" opacity=".75"') + D(f'M{x - 52},{y - 60} C{x - 30},{y - 82} {x + 30},{y - 82} {x + 52},{y - 60}', 'none', 14, 'stroke="#b87a3c" opacity=".7"')
    s += D(f'M{x},{y - 70} C{x - 30},{y - 90} {x - 85},{y - 60} {x - 80},{y + 5} C{x - 76},{y + 62} {x - 35},{y + 90} {x},{y + 78} C{x + 35},{y + 90} {x + 76},{y + 62} {x + 80},{y + 5} C{x + 85},{y - 60} {x + 30},{y - 90} {x},{y - 70}Z')
    s += E(x, y - 4, 18, 30, '#e8d9a0' if not brown else '#9a6a30', 0, 3) + E(x - 4, y - 6, 3, 5, '#5b3a1e', 0, 2) + E(x + 5, y + 2, 3, 5, '#5b3a1e', 0, 2)
    s += D(f'M{x},{y - 70} L{x + 6},{y - 100}', sw=5)
    return s
body = table(440) + apple_half(190, 330, True) + apple_half(400, 330, False)
body += E(615, 380, 66, 50, '#f6e24a') + E(615, 380, 48, 34, '#fdf3a0', 0, 3)
for k in range(6): body += thickline([(615, 380), (615 + 46 * math.cos(k * math.pi / 3), 380 + 32 * math.sin(k * math.pi / 3))], '#e8c53a', 3)
body += label(190, 520, 'Left to stand') + label(400, 520, 'Lemon juice on top') + label(615, 520, 'Squeezed lemon')
put('sci.life-chemistry.enzymes.L4', 'spot.1', body, 'Cut apple turns brown')

# --- enzymes L4 spot.2: batter vessel with rubber band
body = table(500)
body += P([(250, 190), (550, 190), (520, 480), (280, 480)], STEEL) + E(400, 190, 150, 24, '#d6dde5') + E(400, 480, 120, 20, STEEL, 0, 0)
body += D('M280,480 C300,505 500,505 520,480', 'none', 4)
body += P([(250, 190), (550, 190), (520, 480), (280, 480)], 'none') 
# batter, risen
body += f'<path d="M272,300 L528,300 L520,480 C500,505 300,505 280,480Z" fill="#f4ead0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += f'<path d="M264,240 C290,215 340,262 400,236 C460,212 500,262 538,238 L528,300 L272,300Z" fill="#f4ead0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
for x, y, r in ((300, 262, 8), (345, 255, 6), (392, 250, 9), (440, 258, 7), (480, 262, 8), (510, 260, 5), (365, 275, 5), (420, 278, 6), (468, 282, 5)): body += C(x, y, r, W, 2.5)
body += E(400, 190, 150, 24, '#d6dde5', 0, 4) 
body += f'<path d="M250,190 C250,170 550,170 550,190" fill="none" stroke="{INK}" stroke-width="0"/>'
body += R(268, 300, 264, 12, RED, 6, 3)
body += arrowl([(590, 306), (536, 306)], INK, 4) + label(670, 290, 'Rubber band') + label(670, 318, 'marks the start')
body += arrowl([(640, 190), (540, 245)], INK, 4) + label(660, 165, 'Bubbles on top')
body += label(150, 330, 'Steel vessel')
out['x'] = ''; del out['x']
put('sci.life-chemistry.enzymes.L4', 'spot.2', body, 'Batter after a night')

# --- lasers L5 a2.1: 4x3 grid bright/dark
words = ['bright', 'dark', 'bright', 'dark', 'dark', 'bright', 'dark', 'bright', 'bright', 'dark', 'bright', 'dark']
body = ''
for r in range(4):
    for c in range(3):
        x, y = 140 + c * 190, 100 + r * 110
        b = (r + c) % 2 == 0
        body += R(x, y, 180, 100, '#fff0a0' if b else '#46506f', 8) + T(x + 90, y + 60, 'bright' if b else 'dark', 't') .replace('class="t"', 'class="t" style="fill:%s;stroke:%s"' % (INK if b else W, '#fff0a0' if b else '#46506f'))
body += label(400, 585, 'Fill each box: bright or dark')
put('sci.light.lasers.L5', 'setup.a2.1', body)

# --- living-light L5 spot.0: highlighter line on a page
body = R(140, 80, 520, 440, PAPER, 6)
for i in range(9):
    y = 140 + i * 42
    if i != 3: body += thickline([(190, y), (610, y)], '#9aa3b8', 6)
body += R(184, 232, 430, 40, '#fff04a', 4, 0, 'fill-opacity=".85"') 
body += thickline([(190, 252), (610, 252)], '#7a8398', 6)
body += R(670, 300, 40, 150, '#f4a6d0', 10) + P([(670, 300), (710, 300), (700, 270), (680, 270)], '#f7e84a') 
body += label(400, 570, 'The highlighted line looks bright beside the white page')
put('sci.light.living-light.L5', 'spot.0', body)

# --- what-is-light L3 spot.7: moon, village, clock 1 second
def house(x, y, w, h, col):
    return R(x, y - h, w, h, col, 0, 3) + P([(x - 6, y - h), (x + w / 2, y - h - 26), (x + w + 6, y - h)], '#9a4a3a', 3)
body = R(0, 0, 800, 600, NIGHT, 0, 0) + R(0, 450, 800, 150, '#2a3a2a', 0, 0)
for x, y in ((90, 80), (200, 150), (300, 60), (620, 70), (700, 160), (520, 140), (60, 230), (740, 260)): body += C(x, y, 3, W, 0)
body += C(560, 180, 70, '#f6f0cf', 4) + C(540, 160, 12, '#e3dcb0', 0) + C(585, 205, 9, '#e3dcb0', 0) + C(575, 150, 6, '#e3dcb0', 0)
for x, y, w, h, c in ((70, 520, 80, 55, '#e8c29a'), (190, 530, 70, 45, '#d9a07a'), (300, 515, 90, 60, '#e8c29a'), (430, 530, 70, 45, '#d9a07a'), (540, 520, 80, 55, '#e8c29a')): body += house(x, y, w, h, c) + R(x + w / 2 - 8, y - 26, 16, 26, '#f6d56a', 0, 2)
body += C(180, 230, 62, W) + ''.join(f'<line x1="{180 + math.sin(k * math.pi / 6) * 50:.1f}" y1="{230 - math.cos(k * math.pi / 6) * 50:.1f}" x2="{180 + math.sin(k * math.pi / 6) * 56:.1f}" y2="{230 - math.cos(k * math.pi / 6) * 56:.1f}" stroke="{INK}" stroke-width="3"/>' for k in range(12))
body += thickline([(180, 230), (180 + 46 * math.sin(math.radians(6)), 230 - 46 * math.cos(math.radians(6)))], RED, 5) + C(180, 230, 5, INK, 0)
body += T(180, 320, '1 second', 't') .replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2a5c"')
body += T(400, 590, 'The Moon at night, a tiny clock beside it', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2a5c"') if False else ''
put('sci.light.what-is-light.L3', 'spot.7', body)

# --- magnets L5 spot.2: pencil box with a magnet in the lid
body = table(430)
body += P([(120, 300), (680, 300), (700, 440), (100, 440)], '#7fb7e6') + R(100, 440, 600, 30, '#5a97c8', 0)
body += P([(120, 300), (680, 300), (640, 200), (160, 200)], '#9bc8ee')
body += C(400, 250, 22, '#8c93a6') + C(400, 250, 10, '#c0c6d4', 3)
body += label(400, 150, 'Small round magnet in the lid') + arrowl([(400, 165), (400, 222)], INK, 4)
body += P([(100, 440), (700, 440), (700, 470), (100, 470)], '#5a97c8', 4)
body += label(400, 540, 'It holds the lid shut')
put('sci.magnets.magnets-and-materials.L5', 'spot.2', body)

# --- magnets L5 spot.6: two lamps
def lamp(x, col, hi):
    s = P([(x - 90, 190), (x + 90, 190), (x + 55, 300), (x - 55, 300)], col) + R(x - 14, 300, 28, 140, col, 3) + E(x, 450, 70, 16, col)
    s += thickline([(x - 55, 200), (x - 35, 285)], hi, 8) + R(x - 10, 160, 20, 30, STEEL, 3)
    return s
body = R(60, 450, 680, 36, '#a77d44', 4) + R(110, 486, 30, 90, '#8a5f2e', 3) + R(660, 486, 30, 90, '#8a5f2e', 3)
body += lamp(220, '#d9a93a', '#f6e08a') + lamp(560, '#a9b2bd', '#e6ebf0')
body += label(220, 120, 'Golden-yellow brass') + label(560, 120, 'Silver-grey steel')
body = body.replace('<rect x="60" y="450"', '<rect x="60" y="442"')
put('sci.magnets.magnets-and-materials.L5', 'spot.6', body)

# --- houses L3 spot.4: train on triangle truss bridge
STL = '#6b7480'
body = R(0, 420, 800, 180, '#9fd0ee', 0, 0) + R(0, 330, 90, 270, '#a8946a', 0) + R(710, 330, 90, 270, '#a8946a', 0)
n = 8; step = 620 / n; xs = [90 + i * step for i in range(n + 1)]
body += R(90, 330, 620, 16, STL, 0)
h = step / 2
body += thickline([(90 + k * h, 330 if k % 2 == 0 else 150) for k in range(2 * n + 1)], STL, 8)
body += thickline([(90, 150), (710, 150)], STL, 12) + thickline([(90, 150), (90, 330)], STL, 8) + thickline([(710, 150), (710, 330)], STL, 8)
body += thickline([(0, 330), (800, 330)], INK, 4)
for i, x in enumerate((220, 340, 460)):
    body += R(x, 290, 108, 36, '#5a97c8' if i else '#e8593b', 5) + R(x + 12, 298, 18, 14, W, 2, 2.5) + R(x + 42, 298, 18, 14, W, 2, 2.5) + R(x + 72, 298, 18, 14, W, 2, 2.5) + C(x + 18, 330, 6, INK, 0) + C(x + 90, 330, 6, INK, 0)
body += label(400, 105, 'Steel bridge: the sides are a row of triangles') + label(400, 520, 'River below')
put('sci.making-things.houses-and-shelter.L3', 'spot.4', body)

# --- magnetic-materials L4 a1.2: vessels sorted into three boxes
def vessel(x, y, kind):
    if kind == 'pot': return P([(x - 30, y - 22), (x + 30, y - 22), (x + 24, y + 22), (x - 24, y + 22)], STEEL) + E(x, y - 22, 30, 7, '#d6dde5')
    if kind == 'tumbler': return P([(x - 22, y - 26), (x + 22, y - 26), (x + 16, y + 26), (x - 16, y + 26)], '#c8ced6') + E(x, y - 26, 22, 6, '#e3e7ec')
    return P([(x - 36, y - 6), (x + 36, y - 6), (x + 26, y + 22), (x - 26, y + 22)], BRASS) + E(x, y - 6, 36, 8, '#f0cf70')
cols = [('Held firmly', '#9ad07a'), ('Held a little', '#f6c744'), ('Did not hold', '#f0a090')]
body = ''
for i, (nm, col) in enumerate(cols):
    x = 60 + i * 235
    body += P([(x, 300), (x + 210, 300), (x + 190, 460), (x + 20, 460)], col) + T(x + 105, 510, nm, 's')
body += vessel(165, 360, 'pot') + vessel(110, 400, 'tumbler') + vessel(205, 405, 'tumbler')
body += vessel(400, 370, 'pot') + vessel(440, 410, 'tumbler')
body += vessel(635, 375, 'bowl') + vessel(690, 415, 'bowl')
body += arrowl([(165, 120), (165, 250)], INK, 4) + arrowl([(400, 120), (400, 250)], INK, 4) + arrowl([(635, 120), (635, 250)], INK, 4)
body += label(400, 100, 'Sort each vessel by how firmly the magnet held it')
put('sci.materials.magnetic-materials.L4', 'setup.a1.2', body)

# --- separating-mixtures L4 spot.5: inside of kettle with chalky ring
body = P([(150, 120), (650, 120), (590, 520), (210, 520)], '#e3e7ec')
body += P([(172, 260), (628, 260), (590, 500), (210, 500)], '#bfe3f5') 
body += f'<path d="M168,230 L632,230" stroke="none"/>'
body += E(400, 120, 250, 28, '#f4f6f8') + E(400, 520, 190, 24, '#d0d6dd', 0, 0)
body += P([(172, 260), (628, 260), (624, 285), (176, 285)], '#fff', 0, 'fill-opacity=".92"') + E(400, 270, 228, 14, '#ffffff', 0, 0)
body += D('M150,120 L210,520') + D('M650,120 L590,520') + D('M210,520 C250,545 550,545 590,520') + E(400, 120, 250, 28, 'none')
body += P([(172, 260), (628, 260), (590, 500), (210, 500)], 'none', 0)
body += D('M172,260 L628,260', sw=3, extra='stroke-dasharray="3 9"')
body += label(130, 285, 'Chalky ring') if False else ''
body += arrowl([(690, 330), (630, 280)], INK, 4) + label(695, 362, 'White chalky ring') + label(695, 390, 'at the water line')
body += label(400, 400, 'Water') 
put('sci.materials.separating-mixtures.L4', 'spot.5', body, 'Inside a steel kettle')

# --- germs L5 spot.5: two salt packets
def packet(x, y, tag):
    s = R(x, y, 200, 250, '#f4f4f0', 6) + thickline([(x, y + 14), (x + 200, y + 14)], '#c9ced6', 6) + thickline([(x, y + 236), (x + 200, y + 236)], '#c9ced6', 6)
    s += R(x + 14, y + 40, 172, 28, '#e8593b', 4) + thickline([(x + 30, y + 54), (x + 170, y + 54)], W, 5)
    for i in range(3): s += thickline([(x + 34, y + 190 + i * 16), (x + 166, y + 190 + i * 16)], '#aab4c0', 4)
    if tag: s += C(x + 100, y + 125, 40, BLUE) + T(x + 100, y + 135, 'iodised', 's').replace('class="s"', 'class="s" style="font-size:17px;fill:#fff;stroke:#2d6ea4"')
    return s
body = R(60, 460, 680, 34, '#a77d44', 4) + packet(150, 190, False) + packet(450, 190, True)
body += label(250, 160, 'Plain salt') + label(550, 160, 'Iodised salt')
put('sci.microorganisms.germs.L5', 'spot.5', body)

# --- brain-habits L4 p1.1: sticky note beside bag hook with bottle
body = R(0, 0, 800, 600, '#d8e8d0', 0, 0) + R(0, 480, 800, 120, '#c9a36a', 0, 0)
body += R(130, 60, 80, 480, '#a77d44', 4) if False else ''
# school bag on hook
body += R(380, 70, 12, 60, '#8c93a6', 3) + D('M386,70 C386,52 410,52 410,70', sw=5) + D('M386,120 C386,145 430,145 430,120', 'none', 6, 'stroke="#8c93a6"')
body += R(300, 150, 200, 280, '#4a78b8', 22) + R(330, 270, 140, 110, '#3a6098', 12) + thickline([(330, 300), (470, 300)], INK, 4)
body += thickline([(400, 140), (400, 150)], INK, 5)
# sticky note
body += P([(560, 140), (700, 140), (700, 262), (680, 280), (560, 280)], '#fff08a') + P([(680, 280), (700, 262), (680, 262)], '#e8d75a', 3)
# bottle drawing on note
body += R(612, 188, 36, 74, BLUE, 8, 3) + R(622, 168, 16, 22, '#2d6ea4', 3, 3) + thickline([(622, 212), (638, 212)], W, 3)
body += label(630, 310, 'Sticky note') + label(400, 520, 'School bag on its hook') + label(630, 336, 'with a small bottle')
put('sci.mind.brain-habits.L4', 'setup.p1.1', body)

# --- kinds-of-motion L2 spot.0: train on straight track, straight arrow
def coach(x, y, col):
    s = R(x, y, 200, 70, col, 8) + R(x, y + 52, 200, 8, '#6b7480', 0, 3)
    for i in range(4): s += R(x + 14 + i * 46, y + 12, 32, 26, '#e8f4fb', 4, 3)
    s += C(x + 30, y + 78, 10, INK, 0) + C(x + 170, y + 78, 10, INK, 0)
    return s
body = floor(0) if False else ''
body += R(0, 400, 800, 200, '#d9d2c0', 0, 0) + thickline([(0, 396), (800, 396)], INK, 6) + thickline([(0, 420), (800, 420)], INK, 4)
for x in range(0, 800, 40): body += R(x, 396, 14, 30, '#8a6a42', 0, 2)
body += coach(30, 310, '#e8c24a') + coach(240, 310, '#e8c24a') + coach(450, 310, '#e8c24a')
body += P([(660, 320), (760, 320), (760, 396), (660, 396)], '#e8593b') if False else ''
body += R(660, 310, 110, 70, '#e8593b', 8) + R(740, 322, 24, 24, '#e8f4fb', 4, 3) + C(690, 388, 10, INK, 0) + C(745, 388, 10, INK, 0)
body += arrowl([(100, 210), (700, 210)], RED, 8) + label(400, 170, 'Straight line motion') + label(400, 520, 'A train on straight tracks')
put('sci.motion.kinds-of-motion.L2', 'spot.0', body)

# --- speed L4 spot.4: phone with route
body = R(250, 50, 300, 520, '#2b3350', 34) + R(268, 90, 264, 440, '#eef3e8', 6, 3)
body += R(268, 90, 264, 440, '#e5eedf', 4, 0) + thickline([(268, 350), (532, 280)], '#cfd7c8', 18) + thickline([(330, 90), (360, 530)], '#cfd7c8', 18)
body += D('M310,470 C320,420 380,430 380,370 C380,310 330,300 360,250 C390,200 460,230 490,150', 'none', 9, 'stroke="#4a78d8"')
body += C(310, 470, 13, GREEN) + C(490, 150, 13, RED)
body += R(268, 110, 264, 56, W, 6, 0) + R(268, 440, 264, 90, W, 6, 0) if False else ''
body += R(280, 440, 240, 80, W, 12, 3) + T(340, 488, '12 km', 't') + T(450, 488, '45 min', 't')
body += R(375, 62, 50, 10, INK, 5, 0)
body += label(660, 260, 'Route line') + arrowl([(620, 250), (520, 230)], INK, 4)
put('sci.motion.speed.L4', 'spot.4', body)

# --- cause-and-effect L2 p1.1: ten swollen chana along a ruler
def ruler(x, y, w, cm_px, n):
    s = R(x, y, w, 56, '#f2d27a', 4)
    for i in range(n + 1):
        h = 22 if i % 5 == 0 else 14
        s += thickline([(x + i * cm_px, y), (x + i * cm_px, y + h)], INK, 3)
        if i % 5 == 0 and i: s += T(x + i * cm_px, y + 50, str(i), 's').replace('class="s"', 'class="s" style="font-size:17px"')
    return s
body = ruler(50, 330, 696, 29, 24)
for i in range(10): body += E(70 + i * 56 + 6, 300, 26, 19, '#d9a05a', -8 + (i % 3) * 8) + D(f'M{70 + i * 56 - 8},{296} q8,-6 16,0', sw=2.5)
body += label(400, 440, 'Ten swollen chana in a line along the same ruler')
put('sci.order-chaos.cause-and-effect.L2', 'setup.p1.1', body)

# --- order-and-chaos L4 a3.1: pencil falling over, arrow
def pencil_down():
    return R(-14, -190, 28, 150, '#f6c744', 0) + R(-14, -210, 28, 20, '#f4a6d0', 3) + R(-14, -194, 28, 8, '#aab4c0', 0, 2) + P([(-14, -40), (14, -40), (0, 0)], '#f0c9a0', 3) + P([(-4, -12), (4, -12), (0, 0)], INK, 1)
body = R(60, 440, 680, 30, '#f7f2e0', 4)
body += f'<g transform="translate(400 440)" opacity=".3">' + pencil_down() + '</g>'
body += f'<g transform="translate(400 440) rotate(14)">' + pencil_down() + '</g>'
body += D('M420,200 C500,190 560,240 590,320', 'none', 6, f'stroke="{RED}"') + P([(600, 345), (572, 322), (606, 312)], RED, 3)
body += label(640, 270, 'it falls') + label(400, 520, 'Stand the pencil on its point, then let go')
put('sci.order-chaos.order-and-chaos.L4', 'setup.a3.1', body)

# ======== batch 2 ========
import random
rn = random.Random(4)
def lt(s, col='#fff6e0', st='#1f2a5c'): return s.replace('class="s"', f'class="s" style="fill:{col};stroke:{st}"')

# --- landforms L4 spot.2: muddy water down a lane, fan of mud
body = P([(0, 160), (80, 150), (520, 400), (800, 420), (800, 600), (0, 600)], '#c9b48a') + D('M0,160 L80,150 L520,400 L800,420', sw=5)
body += D('M120,170 C200,215 220,245 300,275 C380,300 430,350 500,392', 'none', 22, 'stroke="#9a6a3a"')
body += D('M120,170 C200,215 220,245 300,275 C380,300 430,350 500,392', 'none', 8, 'stroke="#b88a52"')
body += P([(500, 392), (700, 360), (780, 420), (740, 470), (540, 450)], '#9a6a3a')
for x, y in ((600, 410), (660, 420), (700, 400), (580, 430)): body += E(x, y, 14, 6, '#b88a52', 0, 0)
body += arrowl([(200, 130), (260, 180)], INK, 4) + label(170, 100, 'Muddy water runs downhill')
body += label(640, 530, 'A fan of mud at the low end') + arrowl([(640, 505), (640, 475)], INK, 4)
put('sci.planet-earth.landforms.L4', 'spot.2', body, 'A sloping lane after rain')

# --- landforms L5 spot.2: glass of muddy water with silt layer
body = table(470)
body += '<path d="M270,150 L530,150 L510,460 L290,460Z" fill="#c9a06a" fill-opacity=".55" stroke="none"/>'
body += '<path d="M286,400 L514,400 L510,460 L290,460Z" fill="#8a5f2e" stroke="none"/>'
for x, y in ((320, 430), (380, 440), (440, 425), (480, 445), (350, 415), (420, 450)): body += C(x, y, 4, '#6b4520', 0)
body += D('M262,140 L290,462 L510,462 L538,140') + E(400, 140, 138, 14, 'none', 0, 3)
body += label(650, 200, 'Muddy water') + arrowl([(600, 210), (540, 250)], INK, 4)
body += label(660, 410, 'Silt settled') + label(660, 438, 'at the bottom') + arrowl([(590, 425), (516, 430)], INK, 4)
put('sci.planet-earth.landforms.L5', 'spot.2', body, 'After the glass stands still')

# --- rocks L4 a1.1: three circles with grains
def lens(cx, cy, kind):
    s = C(cx, cy, 110, '#f4ece0', 5)
    cl = f'<clipPath id="lc{cx}"><circle cx="{cx}" cy="{cy}" r="106"/></clipPath><g clip-path="url(#lc{cx})">'
    if kind == 0:
        for i in range(14):
            x, y = cx + rn.uniform(-90, 90), cy + rn.uniform(-90, 90)
            cl += E(round(x), round(y), rn.randint(22, 34), rn.randint(16, 26), rn.choice(['#e8b4a0', '#c9c2b4', '#f0e0c0', '#a89a88']), rn.randint(0, 150), 3)
    elif kind == 1:
        cl += f'<rect x="{cx - 110}" y="{cy - 110}" width="220" height="220" fill="#a0a0a8"/>'
        for i in range(70): cl += C(round(cx + rn.uniform(-100, 100)), round(cy + rn.uniform(-100, 100)), rn.randint(2, 5), rn.choice(['#2b2f3a', '#e8e8ee', '#6b7080']), 0)
    else:
        for i in range(16):
            x, y = cx + rn.uniform(-85, 85), cy + rn.uniform(-85, 85)
            cl += P([(x, y - 22), (x + 18, y - 8), (x + 14, y + 16), (x - 14, y + 16), (x - 18, y - 8)], rn.choice(['#dfeaf5', '#f5dfe0', '#e8f0d0']), 3)
    return s + cl + '</g>' + C(cx, cy, 110, 'none', 5)
body = lens(160, 270, 0) + lens(400, 270, 1) + lens(640, 270, 2)
body += label(160, 430, 'Rock 1') + label(400, 430, 'Rock 2') + label(640, 430, 'Rock 3') + label(400, 520, 'Draw the grains and specks you see in each circle')
put('sci.planet-earth.rocks.L4', 'setup.a1.1', body, 'What each rock looks like close up')

# --- plant-senses L4 spot.5: sprouts bent to the window
body = R(0, 0, 800, 600, '#f3e8d0', 0, 0) + R(30, 60, 190, 360, '#bfe3f5', 4) + thickline([(125, 60), (125, 420)], INK, 5) + thickline([(30, 240), (220, 240)], INK, 5)
body += C(125, 150, 26, YEL, 3)
body += R(0, 420, 800, 30, '#a77d44', 4) + R(0, 450, 800, 150, '#c9a36a', 0, 0)
body += f'<path d="M340,350 L630,350 C630,420 590,420 560,420 L410,420 C380,420 340,420 340,350Z" fill="#d9a05a" stroke="{INK}" stroke-width="4"/>'
body += E(485, 350, 145, 14, '#8a5f2e', 0, 4)
for i in range(9):
    x = 375 + i * 30; h = 70 + (i % 3) * 25
    pth = f'M{x},350 C{x},{350 - h * .6} {x - 20},{350 - h} {x - 55 - i % 2 * 10},{350 - h - 12}'
    body += D(pth, 'none', 8, 'stroke="#1f2440"') + D(pth, 'none', 4, 'stroke="#8fcf6a"') + E(x - 58 - i % 2 * 10, 350 - h - 12, 11, 6, '#5fae4a', -20, 2.5)
body += label(485, 500, 'A bowl of sprouts on the sill') + label(125, 490, 'Window') + arrowl([(300, 290), (240, 290)], RED, 5)
put('sci.plants.plant-senses.L4', 'spot.5', body)

# --- plant-variety L4 spot.1: neem flowers and jaggery on banana leaf
body = R(0, 450, 800, 150, '#d8b98a', 0, 0)
body += P([(60, 300), (260, 150), (560, 130), (740, 270), (700, 420), (440, 480), (180, 460)], '#4f9a3a')
body += thickline([(90, 320), (400, 320), (720, 300)], '#3f8a3a', 5)
for i in range(8): body += thickline([(150 + i * 70, 320), (190 + i * 70, 220 - i % 2 * 10)], '#7fc062', 3) + thickline([(150 + i * 70, 320), (190 + i * 70, 420 + i % 2 * 5)], '#7fc062', 3)
for x, y in ((250, 345), (300, 375), (335, 335), (370, 380)): body += P([(x - 25, y - 12), (x + 5, y - 22), (x + 26, y - 4), (x + 18, y + 18), (x - 14, y + 20)], '#8a5420', 3.5)
for i in range(60):
    x, y = 480 + rn.uniform(-75, 75), 345 + rn.uniform(-50, 50)
    if ((x - 480) / 78) ** 2 + ((y - 345) / 52) ** 2 < 1:
        body += ''.join(E(round(x + 6 * math.cos(k * 1.2566)), round(y + 6 * math.sin(k * 1.2566)), 4.5, 3, W, math.degrees(k * 1.2566), 1.5) for k in range(5)) + C(round(x), round(y), 2, YEL, 0)
body += label(300, 520, 'Jaggery') + label(480, 520, 'Neem flowers') + label(400, 570, 'on a banana leaf')
put('sci.plants.plant-variety.L4', 'spot.1', body)

# --- what-plants-need L4 a6.2: bubbles from the cut stem end
body = table(500)
body += '<path d="M180,260 L620,260 L590,470 C580,500 220,500 210,470Z" fill="#cfe9f6" fill-opacity=".8" stroke="none"/>'
body += D('M170,230 L210,470 C220,500 580,500 590,470 L630,230') + E(400, 230, 230, 22, 'none', 0, 3)
body += D('M560,90 C540,200 500,330 440,440', 'none', 9, 'stroke="#5fae4a"')
body += E(520, 150, 40, 18, '#5fae4a', 25) + E(600, 120, 38, 17, '#5fae4a', -20) + E(545, 220, 36, 16, '#5fae4a', 30)
body += C(440, 440, 5, '#e3e7a0', 0)
for x, y, r in ((438, 410, 6), (446, 375, 8), (432, 345, 7), (440, 312, 9), (452, 290, 6), (430, 275, 7)): body += C(x, y, r, '#eaf6ff', 2.5)
body += label(250, 350, 'Silver bubbles') + arrowl([(330, 345), (415, 345)], INK, 4) + label(260, 450, 'Cut end') + arrowl([(310, 442), (425, 442)], INK, 4)
put('sci.plants.what-plants-need.L4', 'setup.a6.2', body)

# --- seed-dispersal L4 a2.2: curled strip beside flat dry strip
body = table(430)
pth = 'M120,380 C260,380 380,330 400,230 C405,190 380,160 345,160'
body += D(pth, 'none', 22) + D(pth, 'none', 15, 'stroke="#e8c070"')
body += R(450, 360, 280, 18, '#e8c070', 3)
body += label(300, 490, 'Curled strip') + label(590, 490, 'Dry strip stays flat') + label(400, 560, 'Two strips side by side')
put('sci.seeds-and-life-cycles.seed-dispersal.L4', 'setup.a2.2', body)

# --- seed-dispersal L4 ch1.2: seed stuck on woollen sock, paperclip falling
body = table(500)
body += D('M200,150 L350,150 L350,300 C470,330 560,380 560,430 C560,480 490,490 440,470 C380,450 330,420 260,420 C210,420 200,380 200,330Z', '#e8a0b0')
body += R(200, 150, 150, 40, '#c97a90', 4)
for i in range(70):
    x, y = rn.uniform(225, 535), rn.uniform(210, 460)
    body += f'<path d="M{x:.0f},{y:.0f} q3,-5 6,0" fill="none" stroke="#c97a90" stroke-width="2"/>'
body += P([(268, 360), (292, 372), (310, 360), (286, 346)], '#8a5420', 3)
body += arrowl([(220, 300), (272, 346)], INK, 4) + label(130, 270, 'Model seed') + label(130, 298, 'stuck on wool')
clip = D('M630,150 L630,230 C630,250 660,250 660,230 L660,170 C660,155 645,155 645,170 L645,220', 'none', 6, 'stroke="#8c93a6"')
body += f'<g transform="rotate(25 645 200)">{clip}</g>' + arrowl([(700, 250), (720, 360)], INK, 5) + label(690, 100, 'Bare paperclip') + label(690, 128, 'falls off')
put('sci.seeds-and-life-cycles.seed-dispersal.L4', 'setup.ch1.2', body)

# --- perception L3 spot.4: bulb arrow on a shop sign
body = R(0, 0, 800, 600, NIGHT, 0, 0) + R(120, 120, 560, 260, '#3a2a4a', 14)
shaft = [(190 + i * 46, 250) for i in range(6)]
heads = [(474, 250), (510, 214), (510, 286), (546, 178), (546, 322), (546, 250), (582, 250)]
for i, (x, y) in enumerate(shaft + heads): body += C(x, y, 13, YEL if i % 3 != 2 else '#6b6580', 3)
body += R(380, 380, 40, 110, '#6b7480', 0) + R(0, 490, 800, 110, '#2a3a2a', 0, 0)
body += lt(label(400, 550, 'Some bulbs lit, some dark: the arrow seems to move'))
put('sci.senses.perception.L3', 'spot.4', body)

# --- history-astronomy L3 spot.4: clay lamps on a doorstep, full moon
body = R(0, 0, 800, 600, NIGHT, 0, 0)
for x, y in ((90, 90), (220, 160), (330, 70), (520, 60), (680, 180), (730, 90), (140, 240), (450, 190)): body += C(x, y, 3, W, 0)
body += C(560, 130, 62, '#f6f0cf', 4) + C(542, 112, 11, '#e3dcb0', 0) + C(585, 150, 8, '#e3dcb0', 0)
body += R(0, 300, 800, 70, '#8a7a62', 0) + R(0, 370, 800, 230, '#a89a82', 0) + thickline([(0, 370), (800, 370)], INK, 4)
def diya(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + P([(-26, -4), (26, -4), (18, 14), (-18, 14)], '#c9733a') + E(0, -4, 26, 6, '#e08a50', 0, 3)
            + f'<path d="M0,-12 C-9,-26 -3,-34 0,-44 C4,-34 9,-26 0,-12Z" fill="#ffd34a" stroke="{INK}" stroke-width="2.5"/></g>')
for y, n, s in ((410, 9, .9), (480, 8, 1.1), (555, 7, 1.3)):
    for i in range(n): body += diya(80 + i * (640 / (n - 1)), y, s)
put('sci.sky.history-of-astronomy.L3', 'spot.4', body)

# --- moon-phases L4 spot.0: crescent above palm silhouettes at sunset
body = ''.join(f'<rect x="0" y="{i * 60}" width="800" height="61" fill="{c}"/>' for i, c in enumerate(['#6a5aa8', '#a85a98', '#e8688a', '#f28c28', '#f6c744', '#fbe08a', '#fbe08a', '#fbe08a', '#fbe08a', '#fbe08a']))
body += R(0, 520, 800, 90, '#2a3a2a', 0, 0)
body += f'<path d="M520,70 A50,50 0 1 1 520,170 A38,50 0 1 0 520,70Z" fill="#fffbe0" stroke="{INK}" stroke-width="3.5"/>'
def palm(x, base, h, lean):
    s = D(f'M{x},{base} C{x + lean * .3},{base - h * .5} {x + lean * .8},{base - h * .8} {x + lean},{base - h}', 'none', 10, 'stroke="#1f2a24"')
    tx, ty = x + lean, base - h
    for a in (-160, -125, -90, -55, -20, 15, 200):
        ang = math.radians(a); s += D(f'M{tx},{ty} q{40 * math.cos(ang):.0f},{40 * math.sin(ang) - 10:.0f} {70 * math.cos(ang):.0f},{70 * math.sin(ang) + 18:.0f}', 'none', 6, 'stroke="#1f2a24"')
    return s
for x, b, h, l in ((120, 540, 250, 30), (260, 545, 200, -30), (560, 545, 220, 35), (700, 540, 260, -30)): body += palm(x, b, h, l)
put('sci.sky.moon-phases.L4', 'spot.0', body)

# --- other-worlds L4 ch1.2: day side to night side
body = R(0, 0, 800, 600, '#243060', 0, 0)
body += C(400, 320, 150, '#4a5a98', 5)
body += f'<path d="M400,170 A150,150 0 0 0 400,470 Z" fill="#f2c27a" stroke="{INK}" stroke-width="5"/>' + C(400, 320, 150, 'none', 5)
for a in range(-60, 61, 30): body += thickline([(90, 320 + a * 1.6), (200, 320 + a * 1.6)], '#ffd34a', 6)
body += C(50, 320, 34, '#ffd34a', 4)
body += D('M350,215 C400,175 470,175 520,215', 'none', 8, f'stroke="{W}"') + P([(530, 222), (496, 218), (516, 192)], W, 3)
body += D('M350,425 C400,465 470,465 520,425', 'none', 8, f'stroke="{W}"') + P([(530, 418), (496, 422), (516, 448)], W, 3)
body += arrowl([(330, 320), (470, 320)], W, 8)
body += lt(label(290, 520, 'Day side')) + lt(label(520, 520, 'Night side')) + lt(label(400, 95, 'Wind and heat move from day to night'))
put('sci.sky.other-worlds.L4', 'setup.ch1.2', body)

# --- other-worlds L5 a3.0: bar magnet on paper with compass
body = table(0)
body += P([(100, 70), (700, 70), (730, 540), (70, 540)], PAPER, 5)
body += R(210, 270, 180, 60, RED, 0) + R(390, 270, 180, 60, BLUE, 0)
body += T(300, 312, 'N', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#a03a28"') + T(480, 312, 'S', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#2d6ea4"')
body += R(210, 270, 360, 60, 'none', 0, 5)
body += C(640, 440, 62, '#f4f1e6', 5) + C(640, 440, 50, W, 3) + P([(640, 400), (630, 440), (650, 440)], RED, 2.5) + P([(640, 480), (630, 440), (650, 440)], '#8c93a6', 2.5) + C(640, 440, 4, INK, 0)
body += label(390, 400, 'Bar magnet') + label(640, 530, 'Compass') + label(400, 140, 'Bar magnet in the middle of the sheet')
put('sci.sky.other-worlds.L5', 'setup.a3.0', body)

# --- stars L5 ch1.1: card above torch glowing with leaked light
body = R(0, 0, 800, 600, '#243060', 0, 0) + R(0, 440, 800, 160, '#3a4a6a', 0, 0)
body += P([(340, 400), (800, 330), (800, 470), (340, 420)], '#ffe98a', 0, 'fill-opacity=".35"')
body += R(120, 380, 200, 50, '#3a7ad0', 10) + R(300, 372, 40, 66, '#2a5aa0', 6) + R(335, 380, 14, 50, '#ffe98a', 3)
for a in (-70, -50, -30): body += thickline([(230 + 20 * math.cos(math.radians(a)), 378 + 20 * math.sin(math.radians(a))), (230 + 70 * math.cos(math.radians(a)), 378 + 70 * math.sin(math.radians(a)))], '#ffe98a', 5)
body += '<g transform="rotate(-8 240 250)">' + R(170, 180, 150, 110, '#fffdd8', 6) + '</g>'
body += lt(label(240, 150, 'White card glows')) + lt(label(230, 490, 'Torch')) + lt(label(580, 290, 'Light leaks out of the sides'))
put('sci.sky.stars-and-galaxies.L5', 'setup.ch1.1', body)

# --- sound-moves L2 a1.2: plucked rubber band + rice on steel plate
body = table(470)
body += R(60, 280, 20, 190, '#8a6a42', 3) + R(320, 280, 20, 190, '#8a6a42', 3)
for dy, o in ((-24, .25), (24, .25), (-12, .5), (12, .5), (0, 1)): body += D(f'M80,330 C150,{330 + dy} 250,{330 + dy} 320,330', 'none', 7 if o == 1 else 5, f'stroke="{RED}" stroke-opacity="{o}"')
body += label(200, 250, 'Plucked rubber band') + label(200, 520, 'blurred as it shakes')
body += R(440, 380, 320, 18, STEEL, 4) + R(480, 398, 24, 72, '#8c93a6', 3) + R(700, 398, 24, 72, '#8c93a6', 3)
for x, y in ((470, 360), (520, 330), (560, 365), (610, 310), (650, 350), (690, 320), (730, 362), (590, 345)): body += E(x, y, 9, 4, '#f4ecd0', rn.randint(-30, 30), 2.5)
for x, y in ((520, 330), (610, 310), (690, 320)): body += thickline([(x - 12, y + 8), (x - 12, y + 22)], INK, 2.5) + thickline([(x + 12, y + 8), (x + 12, y + 22)], INK, 2.5)
body += label(600, 270, 'Rice grains jump on a steel plate')
put('sci.sound.sound-moves.L2', 'setup.a1.2', body)

# --- sound-moves L2 a2.0: two cups with thread knotted inside
body = table(470)
body += P([(110, 280), (230, 295), (230, 365), (110, 380)], '#f4f4f0') + E(110, 330, 14, 50, '#d9dee5', 0, 4)
body += P([(690, 280), (570, 295), (570, 365), (690, 380)], '#f4f4f0') + E(690, 330, 14, 50, '#d9dee5', 0, 4)
body += thickline([(220, 330), (580, 330)], INK, 3) + C(220, 330, 8, '#b08040', 3) + C(580, 330, 8, '#b08040', 3)
body += label(160, 430, 'Knot inside') + arrowl([(180, 405), (214, 340)], INK, 4) + label(640, 430, 'Knot inside') + arrowl([(620, 405), (586, 340)], INK, 4)
body += label(400, 300, 'Thread pulled tight')
put('sci.sound.sound-moves.L2', 'setup.a2.0', body)

# --- sound-moves L2 ch1.1: shoebox with cloth and ticking timer
body = table(500)
body += R(120, 170, 560, 320, '#b88a52', 6) + R(150, 200, 500, 260, '#e3c8e8', 4)
for i in range(1, 10): body += D(f'M{150 + i * 50},200 C{140 + i * 50},260 {160 + i * 50},330 {150 + i * 50},460', 'none', 3, 'stroke="#b890c0"')
body += C(400, 330, 52, '#f4f1e6', 5) + C(400, 330, 40, W, 3) + thickline([(400, 330), (400, 300)], INK, 4) + thickline([(400, 330), (420, 340)], INK, 4) + C(400, 330, 4, INK, 0)
body += R(366, 266, 22, 10, RED, 3, 3) + R(412, 266, 22, 10, RED, 3, 3)
body += D('M338,300 q-10,10 0,22', 'none', 3) + D('M462,300 q10,10 0,22', 'none', 3) + D('M326,290 q-16,20 0,44', 'none', 3) + D('M474,290 q16,20 0,44', 'none', 3)
body += label(400, 140, 'Shoebox lined with folded cloth') + label(400, 555, 'A ticking timer in the middle')
put('sci.sound.sound-moves.L2', 'setup.ch1.1', body)

# --- volume-pitch L5 spot.5: cinema seats and curtains
body = R(0, 0, 800, 600, '#4a2a3a', 0, 0) + R(0, 470, 800, 130, '#6a3a4a', 0, 0)
def seat(x, y, s):
    return (R(x, y, 70 * s, 80 * s, '#c0394a', 12 * s) + R(x - 8 * s, y + 55 * s, 86 * s, 40 * s, '#d9505e', 10 * s) + R(x - 14 * s, y + 40 * s, 14 * s, 55 * s, '#a02a3a', 6 * s) + R(x + 70 * s, y + 40 * s, 14 * s, 55 * s, '#a02a3a', 6 * s))
for i in range(6): body += seat(190 + i * 78, 230, .9)
for i in range(6): body += seat(175 + i * 82, 360, 1.0)
for x0 in (0, 700):
    body += R(x0, 0, 100, 600, '#7a1a2a', 0, 4)
    for k in range(1, 5): body += D(f'M{x0 + k * 20},0 C{x0 + k * 20 + 8},200 {x0 + k * 20 - 8},400 {x0 + k * 20},600', 'none', 3, 'stroke="#4a0a1a"')
body += lt(label(400, 560, 'Cushioned seats and thick side curtains'), '#fff6e0', '#4a2a3a')
put('sci.sound.volume-and-pitch.L5', 'spot.5', body)

# --- waves L5 a1.0: tape marks 30 cm apart on corridor floor
body = R(0, 240, 800, 160, '#d9c8a0', 0, 0) + thickline([(0, 240), (800, 240)], INK, 5) + thickline([(0, 400), (800, 400)], INK, 5)
for i in range(5):
    x = 100 + i * 150
    body += R(x - 7, 250, 14, 140, '#f6c744', 0, 3) + T(x, 440, f'{i * 30} cm', 's')
body += arrowl([(103, 210), (247, 210)], INK, 4) + arrowl([(247, 210), (103, 210)], INK, 4) + label(175, 180, '30 cm')
body += label(400, 510, 'Paper tape marks on the corridor floor, seen from above')
put('sci.sound.waves.L5', 'setup.a1.0', body)

# --- relativity L4 a1.0: squared sheet with vertical line 10 squares tall
body = R(40, 60, 720, 480, PAPER, 4)
for i in range(1, 18): body += thickline([(40 + i * 40, 60), (40 + i * 40, 540)], '#bcd0e8', 2)
for j in range(1, 12): body += thickline([(40, 60 + j * 40), (760, 60 + j * 40)], '#bcd0e8', 2)
body += thickline([(240, 500), (240, 100)], RED, 8) + C(240, 500, 8, RED, 3) + C(240, 100, 8, RED, 3)
body += label(340, 305, 'the Earth') + D('M200,100 L180,100 L180,500 L200,500', 'none', 3) + label(140, 305, '10')
put('sci.space-time.relativity.L4', 'setup.a1.0', body)

# --- time L4 spot.2: key swinging on a thread
body = R(0, 0, 800, 600, CREAM, 0, 0) + R(250, 30, 300, 18, '#a77d44', 4)
body += thickline([(400, 48), (400, 360)], INK, 3)
def key(x, y, rot): return f'<g transform="translate({x} {y}) rotate({rot})">' + C(0, 0, 18, '#d9a93a', 4) + C(0, 0, 7, CREAM, 3) + R(-6, 16, 12, 70, '#d9a93a', 3) + R(6, 56, 18, 8, '#d9a93a', 2, 3) + R(6, 72, 14, 8, '#d9a93a', 2, 3) + '</g>'
body += key(400, 378, 0)
for ex in (-1, 1):
    a = math.radians(ex * 28); kx, ky = 400 + 320 * math.sin(a), 48 + 320 * math.cos(a)
    body += f'<line x1="400" y1="48" x2="{kx:.0f}" y2="{ky:.0f}" stroke="{INK}" stroke-width="2.5" opacity=".3"/><g opacity=".3">{key(round(kx), round(ky + 18), -ex * 28)}</g>'
body += label(400, 560, 'Number of swings: ________')
put('sci.space-time.time.L4', 'spot.2', body)

# --- dissolving L3 spot.3: sambar from above with tadka oil circles
body = R(0, 0, 800, 600, '#e3c48f', 0, 0) + C(400, 285, 245, '#f4f4f0', 6) + C(400, 285, 218, '#c9d2dc', 4) + C(400, 285, 198, '#c9602a', 4)
for x, y, r in ((375, 205, 34), (505, 260, 26), (300, 320, 30), (445, 385, 38), (545, 375, 20), (350, 455, 24), (270, 240, 22), (460, 305, 16), (400, 290, 12)): body += C(x, y - 15, r, '#e8a030', 3, 'fill-opacity=".8"') + C(x - r * .3, y - 15 - r * .3, r * .22, '#fff1a0', 0)
for x, y in ((420, 235), (330, 260), (520, 330), (390, 350), (480, 440), (310, 390)): body += C(x, y - 15, 5, '#3a2a1a', 0)
body += label(400, 585, 'Sambar from above: round circles of oil on top')
put('sci.states.dissolving.L3', 'spot.3', body)

# --- evaporation L4 spot.1: open freezer with fog on the floor
body = R(0, 0, 800, 600, '#e8efe8', 0, 0) + R(0, 500, 800, 100, '#c9b48a', 0, 0) + thickline([(0, 500), (800, 500)], INK, 4)
body += R(250, 60, 260, 440, '#dfe6ee', 8) + thickline([(250, 220), (510, 220)], INK, 4)
body += P([(250, 70), (150, 100), (150, 210), (250, 215)], '#cfd8e2') + R(255, 70, 250, 146, '#eaf6ff', 0, 3)
for x in range(280, 500, 40): body += C(x, 150, 14, W, 2.5)
body += R(470, 280, 12, 80, '#8c93a6', 4, 3)
FOG = [(300, 235, 50), (370, 250, 58), (440, 245, 52), (330, 300, 56), (410, 310, 60), (360, 370, 62), (300, 420, 58), (400, 440, 66), (480, 450, 60), (250, 470, 56), (560, 472, 60), (200, 480, 50), (640, 480, 52)]
body += ''.join(C(x, y, r + 1, W, 7) for x, y, r in FOG) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fdfdff"/>' for x, y, r in FOG)
body += label(660, 200, 'White fog pours') + label(660, 228, 'down to the floor') + arrowl([(630, 248), (560, 330)], INK, 4)
body += label(130, 250, 'Open freezer')
put('sci.states.evaporation-and-condensation.L4', 'spot.1', body)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

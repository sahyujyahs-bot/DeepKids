"""Code-drawn pictures (batch h626) for Science units: single everyday objects, set-ups and plans in the flat house look.
python3 app/build/drawings_py/map_h626.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py. Schematics, not real places."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, INK

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
W, PAPER, STEEL, WOOD, WATER, RED, BLU, YEL, GRN, GREY = '#ffffff', '#fffdf5', '#c9ced9', '#c9a778', '#7fb7e6', '#d94f4f', '#3d6fd1', '#f6c744', '#5fae4a', '#9aa0b4'
def poly(ps, f, sw=4): return f'<polygon points="{" ".join(f"{x},{y}" for x, y in ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def rect(x, y, w, h, f, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def circ(x, y, r, f, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}"/>'
def elp(x, y, rx, ry, f, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def pth(d, f='none', sw=4, col=INK, extra=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ln(x1, y1, x2, y2, col=INK, w=3, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def txt(x, y, s, size=22, a='middle', w=600, col=INK): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col};paint-order:stroke;stroke:#fff6e0;stroke-width:5px;stroke-linejoin:round">{s}</text>'
def title(s): return f'<text class="t" x="400" y="44" text-anchor="middle">{s}</text>'
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 16 * math.cos(a), y2 - 16 * math.sin(a)
    return ln(x1, y1, hx, hy, col, w) + poly([(x2, y2), (hx + 9 * math.sin(a), hy - 9 * math.cos(a)), (hx - 9 * math.sin(a), hy + 9 * math.cos(a))], col, 1)
def table_top(y=470): return rect(0, y, 800, 130, WOOD, 4)
def cup(x, y, w, h, level, liq, f='#e6eef7'):
    """steel-free plain glass cup, base at (x,y) centre; level = height of liquid from base"""
    b = f'<path d="M{x-w/2},{y-h} L{x-w/2+10},{y} h{w-20} L{x+w/2},{y-h}Z" fill="{f}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    k = (level / h)
    lx = w / 2 - 10 * k * 0 - (10 * (1 - k)) * 0
    top = y - level; half = (w / 2) - 10 * (1 - level / h)
    liqp = f'<path d="M{x-w/2+10-0*1},{y} L{x-half},{top} H{x+half} L{x+w/2-10},{y}Z" fill="{liq}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    return b.replace('fill="%s"' % f, 'fill="%s"' % f) + liqp
def ballb(x, y, r, f): return circ(x, y, r, f, 3.5) + f'<ellipse cx="{x-r*.35}" cy="{y-r*.4}" rx="{r*.22}" ry="{r*.14}" fill="#fff" fill-opacity=".6"/>'

# ---- expanding-when-hot L3 spot.5: two cups, hot drink a little higher
U = 'sci.states.expanding-when-hot.L3'
b = table_top(430)
for x, lvl, col, lab, steam in ((230, 134, '#b9814a', 'hot', True), (570, 120, '#b9814a', 'cold', False)):
    b += cup(x, 430, 150, 190, lvl, col)
    b += ln(x - 76 + 0, 430 - 190, x - 76, 430 - 190, INK, 1)
    b += txt(x, 520, lab + ' drink', 26)
    if steam: b += ''.join(pth(f'M{x+dx},{430-lvl-14} q-10,-20 0,-38 t0,-38', 'none', 5, '#b9c3d6') for dx in (-30, 0, 30))
# marks showing both levels
b += ln(120, 430 - 120, 680, 430 - 120, RED, 3, '10 8') + ln(120, 430 - 134, 680, 430 - 134, '#2a9d5c', 3, '10 8')
b += txt(110, 430 - 106, 'cold level', 20, 'end', col=RED) + txt(110, 430 - 140, 'hot level', 20, 'end', col='#2a9d5c')
put(U, 'spot.5', b + title('The hot drink stands a little higher'))

# ---- expanding-when-hot L5 setup.a1.0: cucumber halves on two plates
U = 'sci.states.expanding-when-hot.L5'
def plate(x, y): return elp(x, y, 160, 54, '#f4f1ea', 4) + elp(x, y - 4, 118, 36, '#fffdf5', 3)
def cuke(x, y):
    return elp(x, y, 84, 30, '#cfe7a8', 3.5) + elp(x, y, 70, 22, '#e8f4cc', 2.5) + ''.join(circ(x + dx, y + dy, 3, '#9fc46b', 1) for dx, dy in ((-30, -4), (-12, 6), (6, -6), (24, 4), (40, -3), (-46, 6)))
b = table_top(330)
for x, lab in ((210, 'freezer'), (590, 'fridge')):
    b += plate(x, 410) + cuke(x, 400) + txt(x, 505, lab, 30, w=800)
b += rect(150, 200, 120, 46, PAPER, 3, 6) + txt(210, 232, 'freezer', 24) if False else ''
put(U, 'setup.a1.0', f'<g transform="translate(0 -90)">{b}</g>' + title('Two half slices, two plates') + txt(400, 570, 'Same cucumber, same size. Only the place differs.', 22))

# ---- phase-maps L5 spot.4: pressure cooker on gas stove
U = 'sci.states.phase-maps.L5'
b = table_top(500)
b += rect(180, 440, 440, 60, '#6b7280', 4, 8) + ''.join(circ(x, 470, 8, '#2b2f45', 3) for x in (240, 560))
b += ''.join(poly([(x - 60, 440), (x + 60, 440), (x + 40, 420), (x - 40, 420)], '#3b4050', 3) for x in (400,))
b += ''.join(pth(f'M{x},420 q-6,-14 0,-24 q6,10 0,24', '#ff9a2e', 2.5) for x in (350, 380, 410, 440))
b += rect(250, 280, 300, 140, STEEL, 4, 14) + rect(236, 262, 328, 26, '#b6bccb', 4, 10) + pth('M550,330 h46 v22 h-46', 'none', 9) + pth('M250,330 h-46 v22 h46', 'none', 9)
b += rect(380, 232, 40, 34, '#8a90a3', 3.5, 4) + rect(390, 204, 20, 30, '#2b2f45', 3.5, 3)
b += ''.join(pth(f'M{x},196 q-12,-24 0,-46 t0,-46', 'none', 6, '#aeb9cf') for x in (330, 480)) + arr(400, 196, 400, 140, '#aeb9cf', 5).replace('<polygon', '<polygon style="display:none"')
b += txt(560, 214, 'weight', 24, 'start') + ln(552, 208, 424, 214, INK, 2.5) + txt(190, 150, 'steam hisses out', 22, 'middle') + txt(400, 570, 'gas stove', 22) if False else ''
b += txt(595, 218, 'weight', 24, 'start') + ln(588, 212, 424, 218, INK, 2.5) + txt(250, 170, 'steam', 24) + txt(400, 400, 'pressure cooker', 22) + txt(400, 545, 'gas stove', 24)
put(U, 'spot.4', b + title('Steam pushes the weight up'))

# ---- phase-maps L5 setup.a2.1: pencil dividing height by 300
b = rect(100, 90, 600, 420, PAPER, 4, 10) + ''.join(ln(120, 150 + k * 52, 680, 150 + k * 52, '#c9d8ee', 1.5) for k in range(7))
b += txt(140, 170, 'height in metres  ÷ 300  =  ?', 28, 'start', 700) + txt(140, 262, '100  −  ?  =  boiling point, about (°C)', 28, 'start', 700)
b += txt(140, 360, 'e.g. a height of 3 000 m:', 22, 'start') + txt(140, 410, '3 000 ÷ 300 = 10', 26, 'start', 700) + txt(140, 456, '100 − 10 = 90', 26, 'start', 700)
b += f'<g transform="translate(620 480) rotate(-30)">' + rect(0, -9, 120, 18, YEL, 3.5) + poly([(0, -9), (-28, 0), (0, 9)], '#f3d9b0', 3.5) + poly([(-28, 0), (-17, -4), (-17, 4)], INK, 1) + rect(120, -9, 16, 18, '#e8798a', 3.5) + '</g>'
put('sci.states.phase-maps.L5', 'setup.a2.1', b + title('Divide, then take away'))

# ---- properties-of-water L5 setup.ch1.1: string around bottle then along ruler
U = 'sci.states.properties-of-water.L5'
b = table_top(500)
b += rect(110, 200, 130, 300, '#cfe6f6', 4, 26) + rect(150, 150, 50, 56, '#cfe6f6', 4, 8) + rect(144, 130, 62, 24, '#e0603a', 4, 6)
b += rect(114, 330, 122, 164, WATER, 0, 14, 'fill-opacity=".7"')
b += ''.join(pth(f'M110,{y} q65,22 130,0', 'none', 5, '#8b5a2b') for y in (268, 282, 296)) + f'<path d="M110,296 q65,22 130,0" fill="none"/>'
b += pth('M240,282 C320,282 330,400 400,420', 'none', 5, '#8b5a2b')
b += txt(175, 570, 'wind the string once round', 22, 'middle')
b += rect(300, 420, 430, 62, '#f3d9a0', 4, 4) + ''.join(ln(310 + k * 20, 420, 310 + k * 20, 420 + (30 if k % 5 == 0 else 18), INK, 2.5) for k in range(0, 21))
b += ''.join(txt(310 + k * 100, 468 + 0, str(k * 5), 16, w=700) for k in range(0, 5)) if False else ''
b += pth('M400,420 C440,424 520,416 640,420', 'none', 5, '#8b5a2b') if False else pth('M400,420 L400,404 L640,404 L640,420', 'none', 0, '#8b5a2b') if False else ''
b += pth('M240,282 C300,282 330,380 330,405 L630,405', 'none', 5, '#8b5a2b')
b += txt(520, 385, 'lay it along the ruler', 22) + txt(520, 515, 'ruler', 22)
put(U, 'setup.ch1.1', b + title('Measure round the bottle with string'))

# ---- properties-of-water L5 ch1.2: four bottles in the freezer, one bulging
b = rect(40, 80, 720, 480, '#e6f3fb', 5, 18) + rect(60, 100, 680, 440, '#f6fbff', 3, 10)
b += rect(60, 330, 680, 14, '#b9d7ea', 3) + rect(60, 100 + 0, 680, 0, 'none', 0)
for i, x in enumerate((170, 330, 490, 650)):
    bulge = i == 2
    w = 86
    body = pth(f'M{x-w/2},330 V220 q0,-24 20,-34 v-20 h{w-40} v20 q20,10 20,34 V330 Z', '#cfe6f6', 4) if not bulge else pth(f'M{x-w/2},330 C{x-w/2-24},300 {x-w/2-22},250 {x-w/2+2},224 q10,-14 18,-20 v-38 h{w-40} v38 q8,6 18,20 C{x+w/2+22},250 {x+w/2+24},300 {x+w/2},330 Z', '#cfe6f6', 4)
    b += body + rect(x - 24, 176, 48, 20, '#e0603a', 3.5, 5)
    b += rect(x - w / 2 + 4, 270, w - 8, 56, '#bfe2f7', 0) if not bulge else ''
    b += f'<path d="M{x-w/2+3},330 V262 h{w-6} V330Z" fill="#dff1fb" opacity=".8"/>' if not bulge else f'<path d="M{x-w/2-6},330 C{x-w/2-20},300 {x-w/2-18},262 {x-w/2-2},250 H{x+w/2+2} C{x+w/2+18},262 {x+w/2+20},300 {x+w/2+6},330Z" fill="#dff1fb" opacity=".8"/>'
    b += txt(x, 380, str(i + 1), 26, w=800)
b += txt(490, 135, 'this one bulges', 24) + arr(520, 145, 505, 200, INK, 4)
b += txt(400, 440, 'four bottles, standing upright', 24) + txt(400, 480, 'on one freezer shelf', 24)
put(U, 'setup.ch1.2', b + title('Look for the bottle that bulges'))

# ---- dark-matter L5 spot.4: street lamps getting fainter
U = 'sci.story-of-universe.dark-matter-and-energy.L5'
b = rect(0, 0, 800, 600, '#14183a', 0) + rect(0, 380, 800, 220, '#2a2e45', 0) + poly([(330, 380), (470, 380), (800, 600), (0, 600)], '#3a3f5c', 0)
b += ln(400, 400, 400, 410, '#f6c744', 4) + ''.join(ln(400 + d * (y - 380) * 0.17, y, 400 + d * (y - 380) * 0.17, y + 14, '#d8d8e0', 3) for d in (0,) for y in (400, 440, 500, 570))
b += ''.join(circ(x, y, r, '#fff', 0) for x, y, r in ((60, 60, 2), (200, 120, 2), (330, 50, 2), (540, 90, 2), (700, 60, 2), (640, 170, 2), (120, 200, 2), (460, 160, 2)))
lamps = [(130, 560, 1.0, 1.0), (235, 420 + 0, .66, .8), (300, 325, .44, .6), (350, 280, .3, .42), (390, 255, .2, .26)]
lamps = [(80, 1.0, 1.0), (215, .68, .8), (305, .46, .6), (365, .3, .42), (405, .2, .26)]
base = [560, 470, 405, 363, 340]
for (x, s, glow), by in zip(lamps, base):
    h = 230 * s
    b += f'<circle cx="{x+30*s}" cy="{by-h}" r="{70*s}" fill="#ffe27a" fill-opacity="{glow*.35:.2f}"/>'
    b += f'<g transform="translate({x} {by}) scale({s})">' + rect(-5, -230, 10, 230, '#b6bccb', 3.5) + pth('M0,-230 h50', 'none', 7, '#b6bccb') + elp(52, -222, 20, 10, '#ffe27a', 3) + '</g>'
b += txt(150, 250, 'near: bright', 24, col='#fff') .replace('stroke:#fff6e0', 'stroke:#14183a') + txt(600, 330, 'far: faint', 24, col='#fff').replace('stroke:#fff6e0', 'stroke:#14183a')
put(U, 'spot.4', b + '<text x="400" y="44" text-anchor="middle" style="font:700 26px sans-serif;fill:#fff">Same lamps. Farther means fainter.</text>')

# ---- balls-and-ripples L3 setup.a3.1: doorway top-down with rings spreading
U = 'sci.the-very-small.balls-and-ripples.L3'
b = rect(30, 90, 740, 460, '#f1ede2', 4, 6)
b += rect(380, 90, 40, 150, '#9a8f7a', 4) + rect(380, 400, 40, 150, '#9a8f7a', 4) + txt(400, 330, 'doorway', 22) + txt(400, 372, '(gap)', 20, w=500)
b += rect(100, 300, 40, 40, '#d6a8f0', 3, 20) if False else circ(120, 320, 14, '#e8798a', 3.5) + txt(120, 370, 'sound', 22)
for r in (40, 80, 120, 160, 200):
    b += pth(f'M{120+r*math.cos(-.9):.0f},{320+r*math.sin(-.9):.0f} A{r},{r} 0 0 1 {120+r*math.cos(.9):.0f},{320+r*math.sin(.9):.0f}', 'none', 3, '#6a8fd0') if r < 140 else ''
for r in (50, 90, 130):
    b += pth(f'M{400+r*math.cos(-1.1):.0f},{320+r*math.sin(-1.1):.0f} A{r},{r} 0 0 1 {400+r*math.cos(1.1):.0f},{320+r*math.sin(1.1):.0f}', 'none', 3.5, '#d94f4f')
b += txt(640, 250, 'rings spread', 22) + txt(640, 280, 'out past the door', 22) + txt(250, 140, 'the room', 22) + txt(600, 140, 'the far side', 22)
put(U, 'setup.a3.1', b + title('Sound rings leave the doorway (seen from above)'))

# ---- nucleus L4 setup.a1.0: plate with 6 red + 6 blue balls
U = 'sci.the-very-small.nucleus.L4'
b = table_top(500) + elp(400, 330, 280, 150, '#f4f1ea', 4) + elp(400, 326, 230, 118, '#fffdf5', 3)
pos = [(370, 290), (430, 290), (340, 330), (400, 328), (460, 330), (370, 368), (430, 368), (310, 290), (490, 290), (340, 262), (400, 262), (460, 262)]
pos = [(340, 300), (400, 300), (460, 300), (370, 336), (430, 336), (310, 336), (490, 336), (340, 372), (400, 372), (460, 372), (370, 268), (430, 268)]
for i, (x, y) in enumerate(pos): b += ballb(x, y, 24, RED if i % 2 == 0 else BLU)
b += txt(400, 555, 'carbon-12', 34, w=800) + txt(200, 150, '6 red', 26, col=RED, w=800) + txt(600, 150, '6 blue', 26, col=BLU, w=800)
b += arr(240, 165, 330, 262, RED, 4) + arr(560, 165, 470, 262, BLU, 4)
put(U, 'setup.a1.0', b + title('Twelve balls pressed together on a plate'))

# ---- waves-of-matter L5 setup.a1.0: strip, die, coin
U = 'sci.the-very-small.waves-of-matter.L5'
b = table_top(380)
b += rect(60, 200, 680, 90, PAPER, 4, 4) + ''.join(ln(60 + k * 680 / 9, 200, 60 + k * 680 / 9, 290, INK, 3) for k in range(1, 9))
b += ''.join(txt(60 + (k - .5) * 680 / 9, 262, str(k), 36, w=800) for k in range(1, 10))
b += rect(160, 430, 80, 80, W, 4, 14) + ''.join(circ(x, y, 7, INK, 1) for x, y in ((182, 452), (218, 452), (182, 488), (218, 488), (200, 470)))
b += txt(200, 548, 'die', 24) + circ(560, 470, 42, '#e3c15a', 4) + circ(560, 470, 32, 'none', 2) + txt(560, 548, 'coin', 24)
put(U, 'setup.a1.0', b + title('A strip of nine columns, a die and a coin'))

# ---- weather L4 setup.a2.0: tumbler filled to the brim, card on top, over a sink
U = 'sci.weather.weather.L4'
b = rect(60, 420, 680, 40, '#dfe5ee', 4, 8) + poly([(140, 460), (660, 460), (630, 580), (170, 580)], '#c9ced9', 4) + elp(400, 530, 90, 28, '#8a90a3', 4) + txt(220, 540, 'sink', 22)
b += f'<path d="M300,200 L316,410 h168 L500,200Z" fill="#cfe6f6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M304,204 L318,406 h164 L496,204Z" fill="{WATER}" fill-opacity=".8"/>'
b += rect(270, 180, 260, 14, '#f6c744', 4, 3) + txt(570, 190, 'flat card', 24, 'start') + ln(566, 186, 536, 188, INK, 2.5) + txt(550, 300, 'tumbler full to', 24, 'start') + txt(550, 330, 'the brim', 24, 'start') + ln(546, 296, 495, 300, INK, 2.5)
put(U, 'setup.a2.0', b + title('Brim full, card laid flat on top'))

# ---- air-around-us L5 ch1.0: plunger pressed flat on a hardback book
U = 'sci.air.air-around-us.L5'
b = table_top(460) + rect(150, 380, 500, 62, '#3d5fa8', 4, 4) + rect(158, 394, 484, 28, '#f6f1e2', 2, 2) + rect(150, 436, 500, 14, '#2e4a86', 3, 3) + txt(180, 470 + 56, 'hardback book', 22, 'start')
b += f'<path d="M280,380 Q280,330 400,330 Q520,330 520,380Z" fill="#d94f4f" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + rect(388, 130, 24, 206, WOOD, 4, 6) + rect(380, 150, 40, 12, '#b08a56', 3, 3)
b += txt(560, 340, 'rubber plunger', 24, 'start') + ln(552, 336, 500, 350, INK, 2.5) + txt(480, 140, 'handle', 24, 'start')
b += ''.join(arr(x, 270, x, 322, GREY, 4) for x in (310, 490)) if False else ''
put(U, 'setup.ch1.0', b + title('Press the plunger flat on the cover'))

# ---- acids-and-bases L5 setup.a1.0: sponge on plate, teaspoon of water
U = 'sci.chemistry.acids-and-bases.L5'
b = table_top(430) + elp(400, 400, 250, 70, '#f4f1ea', 4) + elp(400, 394, 200, 48, '#fffdf5', 3)
b += rect(340, 340, 120, 56, '#f2d34a', 4, 6) + rect(340, 340, 120, 14, '#4aa86a', 4, 4) + ''.join(circ(x, y, 3, '#c7a52a', 1) for x, y in ((360, 372), (385, 380), (410, 368), (432, 380), (450, 366), (372, 388)))
b += f'<g transform="translate(520 200) rotate(-40)">' + rect(0, -7, 150, 14, STEEL, 3.5, 6) + elp(-12, 0, 28, 20, STEEL, 3.5) + elp(-12, 0, 20, 12, WATER, 2) + '</g>'
b += circ(446, 306, 8, WATER, 3) .replace('r="8"', 'r="6"') + ln(446, 316, 440, 336, WATER, 4) if False else ''
b += f'<path d="M432,288 q-8,16 0,22 q8,-6 0,-22Z" fill="{WATER}" stroke="{INK}" stroke-width="2.5"/>'
b += txt(190, 330, 'kitchen sponge', 24, 'end') + ln(196, 326, 336, 360, INK, 2.5) + txt(590, 300, 'teaspoon of water', 24, 'start') if False else txt(160, 300, 'small piece of', 22, 'middle') + txt(160, 328, 'kitchen sponge', 22) + ln(210, 336, 338, 366, INK, 2.5) + txt(620, 170, 'one teaspoon', 22) + txt(620, 198, 'of water', 22)
put(U, 'setup.a1.0', b + title('Add a teaspoon of water to the sponge'))

# ---- bonds L5 spot.0: two steel plates each with a drop
U = 'sci.chemistry.bonds.L5'
b = table_top(430)
for x, flat in ((220, True), (580, False)):
    b += elp(x, 400, 160, 36, STEEL, 4) + elp(x, 394, 130, 24, '#dfe3ec', 2.5)
    if flat: b += elp(x, 392, 70, 10, WATER, 3) .replace('fill="%s"' % WATER, 'fill="%s" fill-opacity=".8"' % WATER)
    else: b += f'<path d="M{x-34},394 a34,34 0 0 1 68,0Z" fill="{WATER}" fill-opacity=".85" stroke="{INK}" stroke-width="3"/><ellipse cx="{x-10}" cy="368" rx="8" ry="5" fill="#fff" opacity=".7"/>'
b += txt(220, 490, 'drop spreads flat', 24) + txt(580, 490, 'drop sits round', 24) + txt(220, 530, 'plate 1', 22, w=500) + txt(580, 530, 'plate 2', 22, w=500)
put(U, 'spot.0', b + title('One drop on each steel plate'))

# ---- circuits L4 spot.2: torch bulb 2.5 V and AA cell 1.5 V
U = 'sci.electricity.circuits.L4'
b = table_top(470)
b += f'<path d="M180,440 V330 a50,60 0 1 1 100,0 V440Z" fill="#fff6c0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + pth('M205,330 q25,-50 50,0', 'none', 3) + ln(205, 330, 205, 400, INK, 2.5) + ln(255, 330, 255, 400, INK, 2.5)
b += rect(170, 400, 120, 52, '#b6bccb', 4, 6) + ''.join(ln(172, y, 288, y, INK, 2) for y in (414, 428, 442)) + rect(214, 452, 32, 14, '#8a90a3', 3, 3)
b += txt(230, 436, '2.5 V', 22, w=800).replace('fill:#1f2440', 'fill:#1f2440') + txt(230, 520, 'torch bulb', 24)
b += rect(500, 250, 120, 200, '#d9a21e', 4, 10) + rect(500, 250, 120, 50, '#2b2f45', 4, 10) + rect(540, 226, 40, 28, '#b6bccb', 4, 4) + rect(500, 400, 120, 50, '#2b2f45', 4, 10)
b += txt(560, 350, '1.5 V', 30, col='#2b2f45', w=800).replace('paint-order:stroke;stroke:#fff6e0;stroke-width:5px', 'paint-order:stroke;stroke:#fff6e0;stroke-width:5px') + txt(560, 285, 'AA', 22, col='#fff', w=800) .replace('stroke:#fff6e0', 'stroke:#2b2f45') + txt(560, 520, 'AA cell', 24)
b += txt(560, 214, '+', 28, w=800)
put(U, 'spot.2', b + title('Read the number stamped on each'))

# ---- electrical-safety L4 setup.a3.1: two sockets, 6 A and 16 A
U = 'sci.electricity.electrical-safety.L4'
b = rect(60, 120, 680, 400, PAPER, 4, 10)
def sock(x, y, s, label):
    r = rect(x - 70 * s, y - 70 * s, 140 * s, 140 * s, '#f1ede2', 4, 14) + circ(x, y - 22 * s, 7 * s, INK, 1) + circ(x - 26 * s, y + 24 * s, 7 * s, INK, 1) + circ(x + 26 * s, y + 24 * s, 7 * s, INK, 1)
    return r + txt(x, y + 70 * s + 52, label, 26, w=800)
b += sock(220, 280, 1.0, 'small socket') .replace('small socket', 'small socket') + txt(220, 330 + 52 - 2, '6 A', 40, w=800) .replace('y="380"', 'y="380"') if False else sock(220, 290, 1.0, '') + txt(220, 450, '6 A', 44, w=800) + txt(220, 490, 'small socket', 22, w=500)
b += sock(570, 290, 1.5, '') + txt(570, 450, '', 1)
b += txt(570, 465, '16 A', 44, w=800) + txt(570, 500, 'large socket', 22, w=500)
b = b.replace('x="570" y="475"', 'x="570" y="480"')
put(U, 'setup.a3.1', b + title('Two sockets, two numbers'))

# ---- evolution population-change L5 setup.a2.0: five heaps of seeds
U = 'sci.evolution.population-change.L5'
b = rect(40, 100, 720, 450, '#e9e2cc', 4, 4) + ''.join(ln(60 + k * 36, 108, 60 + k * 36, 540, '#d8d0b4', 2) for k in range(0, 20)) + txt(400, 150, 'newspaper', 22, w=500)
import random
rnd = random.Random(7)
heaps = [(16, 'lentil', '#c9722a', 140), (10, 'moong', '#5fae4a', 270), (8, 'rajma', '#9b2f3a', 400), (4, 'peas', '#9fc46b', 530), (2, 'chana', '#d9b24a', 660)]
for n, nm, col, x in heaps:
    for i in range(n):
        ang = rnd.random() * 6.28; rr = 8 + 9 * math.sqrt(i + 1) * (0.6 + rnd.random() * 0.4)
        b += elp(x + rr * math.cos(ang), 350 + rr * math.sin(ang) * .7, 8, 6, col, 2, rnd.randint(0, 180))
    b += txt(x, 480, str(n), 40, w=800)
put(U, 'setup.a2.0', b + title('Five heaps: 16, 10, 8, 4 and 2 seeds'))

# ---- keys-and-kingdoms L4 setup.ch1.0: four kinds of seeds, cardboard, pencil
U = 'sci.classification.keys-and-kingdoms.L4'
b = table_top(470) + rect(60, 150, 680, 300, '#c89c64', 4, 6) + txt(400, 196, 'sheet of cardboard', 22, w=500)
for (x, y, col, rx, ry, nm) in ((180, 330, '#7a4a2a', 9, 6, 'A'), (340, 330, '#e8d9a8', 8, 5, 'B'), (500, 330, '#2b2f45', 7, 7, 'C'), (660, 330, '#c9722a', 11, 4, 'D')):
    b += ''.join(elp(x + rnd.randint(-34, 34), y + rnd.randint(-26, 26), rx, ry, col, 2, rnd.randint(0, 180)) for _ in range(14)) + txt(x, y + 90, nm, 30, w=800)
b += f'<g transform="translate(250 530) rotate(-8)">' + rect(0, -9, 150, 18, YEL, 3.5) + poly([(0, -9), (-28, 0), (0, 9)], '#f3d9b0', 3.5) + poly([(-28, 0), (-17, -4), (-17, 4)], INK, 1) + rect(150, -9, 16, 18, '#e8798a', 3.5) + '</g>'
put(U, 'setup.ch1.0', b + title('Four piles of seeds, cardboard and a pencil'))

# ---- heat-moves L4 spot.3: tar road with wavy lines of hot air
U = 'sci.energy.heat-moves.L4'
b = rect(0, 0, 800, 300, '#bfe3f7', 0) + poly([(0, 300), (800, 300), (800, 600), (0, 600)], '#8f8a7a', 0) + poly([(360, 300), (440, 300), (800, 600), (0, 600)], '#3b3f4d', 0)
b += ''.join(poly([(398 - k * 3 * 0 - 2 - k * 4, y), (402 + 2 + k * 4, y), (402 + 6 + k * 8, y + 24 + k * 6), (398 - 6 - k * 8, y + 24 + k * 6)], '#f2e6a0', 0) for k, y in ((1, 320), (3, 380), (6, 460)))
b += sun(130, 110) if False else f'<circle cx="130" cy="110" r="44" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>' + ''.join(ln(130 + math.cos(a) * 58, 110 + math.sin(a) * 58, 130 + math.cos(a) * 76, 110 + math.sin(a) * 76, '#f2a516', 6) for a in [k * math.pi / 4 for k in range(8)])
for x0 in (300, 390, 480):
    b += pth(f'M{x0},330 q-14,-14 0,-28 t0,-28 t0,-28', 'none', 5, '#ffffff', 'opacity=".9"')
for x0 in (250, 340, 430, 520, 330):
    b += pth(f'M{x0},400 q-16,-16 0,-32 t0,-32 t0,-32', 'none', 5, '#ffffff', 'opacity=".85"')
b += txt(600, 250, 'wobbly lines: hot air rising', 22) + ln(600, 262, 540, 318, INK, 2.5) + txt(400, 585, 'long straight tar road, afternoon', 22)
put(U, 'spot.3', b + title('Heat shimmer over the road'))

# ---- classification spot.7: lemon with round blue-green mould patch
U = 'sci.classification.keys-and-kingdoms.L5'
b = table_top(470) + elp(400, 330, 230, 130, '#e8c24a', 4) + poly([(166, 330), (136, 322), (166, 316)], '#e8c24a', 4) + poly([(634, 330), (664, 322), (634, 338)], '#e8c24a', 4)
b += f'<circle cx="440" cy="310" r="78" fill="#fff" stroke="none"/><circle cx="440" cy="310" r="62" fill="#5fa8a0" stroke="{INK}" stroke-width="3"/>' + ''.join(circ(440 + dx, 310 + dy, 5, '#3f8a84', 1) for dx, dy in ((-20, -10), (10, 12), (24, -24), (-8, 26), (30, 8), (-34, 14), (0, -30)))
b += txt(640, 200, 'white edge', 24, 'start') + ln(636, 204, 500, 250, INK, 2.5) + txt(640, 160, 'blue-green patch', 24, 'start') + ln(636, 164, 482, 270, INK, 2.5) if False else txt(560, 130, 'white edge', 24, 'start') + ln(556, 136, 500, 250, INK, 2.5) + txt(500, 90, 'blue-green mould', 24, 'start') + ln(496, 96, 470, 270, INK, 2.5)
b += txt(400, 530, 'a lemon', 24)
put(U, 'spot.7', b + title('Mould makes a round patch'))

# ---- water-sources-and-uses L1 spot.1 skip (tree); evolution story-of-life spot.1: bucket with scum, soap bar on rim
U = 'sci.evolution.story-of-life.L5'
b = table_top(500) + f'<path d="M230,260 L260,490 h280 L570,260Z" fill="#dfe3ec" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M234,296 L262,486 h276 L566,296Z" fill="{WATER}" fill-opacity=".75"/>'
b += elp(400, 262, 170, 24, '#c9ced9', 4) + elp(400, 296, 166, 22, '#e8f2f8', 3) + ''.join(elp(x, 296 + dy, 22, 6, '#ffffff', 0) for x, dy in ((340, -2), (400, 4), (460, -4), (380, 10), (430, 10)))
b += pth('M230,262 C150,200 230,150 400,150 C570,150 650,200 570,262', 'none', 5, '#8a90a3') if False else pth('M235,264 Q400,100 565,264', 'none', 6, '#8a90a3')
b += rect(510, 236, 90, 28, '#f1ede2', 4, 8) + txt(555, 256, 'soap', 18, w=700) + txt(690, 330, 'thin white', 24, 'middle') + txt(690, 360, 'scum on top', 24) + ln(640, 340, 520, 300, INK, 2.5) + txt(400, 545, 'steel bucket of water', 24)
put(U, 'spot.1', b + title('A white scum floats on the water'))

# ---- energy transfers L4 spot.3: cycle wheel with dynamo against tyre
U = 'sci.energy.transfers.L4'
b = circ(400, 330, 200, 'none', 14).replace('fill="none"', 'fill="#eef1f7"') + circ(400, 330, 184, 'none', 3) + ''.join(ln(400, 330, 400 + 184 * math.cos(a), 330 + 184 * math.sin(a), GREY, 2) for a in [k * math.pi / 12 for k in range(24)]) + circ(400, 330, 22, STEEL, 4)
b += rect(380, 140, 40, 20, '#2b2f45', 0) if False else ''
b += pth('M400,330 L400,130', 'none', 0)
b += rect(396, 330, 8, 0, 'none', 0)
b += rect(380, 110, 40, 76, STEEL, 4, 6) + circ(400, 180, 10, '#2b2f45', 3) + rect(376, 94, 48, 24, '#8a90a3', 4, 6)
b += pth('M424,106 C520,90 540,110 590,100', 'none', 4)
b += f'<path d="M590,100 L650,70 L650,130Z" fill="#fff4b0" stroke="{INK}" stroke-width="4"/>' + rect(590, 80, 30, 40, '#2b2f45', 4, 4) + ''.join(ln(662, y, 720, y2, '#f2c516', 5) for y, y2 in ((84, 64), (100, 100), (116, 136)))
b += txt(230, 120, 'dynamo', 24) + ln(268, 124, 378, 140, INK, 2.5) + txt(640, 160, 'lamp', 24) + txt(150, 330, 'wheel', 24) + ln(184, 330, 205, 330, INK, 2.5) + txt(400, 580, 'the dynamo touches the tyre', 22)
put(U, 'spot.3', b + title('Wheel turns, dynamo spins, lamp lights'))

# ---- swachh-bharat L3 ch1.0: kitchen floor square taped, 40 cm sides
U = 'sci.environment.swachh-bharat.L3'
b = rect(40, 80, 720, 480, '#e6dcc4', 4, 4) + ''.join(ln(40 + k * 90, 80, 40 + k * 90, 560, '#d3c7a8', 2) for k in range(1, 8)) + ''.join(ln(40, 80 + k * 80, 760, 80 + k * 80, '#d3c7a8', 2) for k in range(1, 6))
b += rect(250, 170, 300, 300, 'none', 10, 0, 'stroke-dasharray="22 8" style="stroke:#e8793b"').replace(f'stroke="{INK}"', 'stroke="#e8793b"')
b += txt(400, 160, '40 cm', 28, w=800) + arr(260, 148, 250, 148, INK, 1) if False else txt(400, 148, '40 cm', 28, w=800) + ln(250, 156, 550, 156, INK, 3) + ln(250, 148, 250, 164, INK, 3) + ln(550, 148, 550, 164, INK, 3)
b += txt(205, 330, '40 cm', 28, w=800).replace('<text', '<text transform="rotate(-90 205 330)"') + ln(236, 170, 236, 470, INK, 3) + ln(228, 170, 244, 170, INK, 3) + ln(228, 470, 244, 470, INK, 3)
b += txt(400, 330, 'tape square', 26) + txt(400, 525, 'kitchen floor, seen from above', 22)
put(U, 'setup.ch1.0', b + title('Mark a square on the floor with tape'))

# ---- closest-cousins L5 a5.2: plate with whole groundnuts one side, crushed other
U = 'sci.evolution.closest-cousins.L5'
b = table_top(470) + elp(400, 330, 320, 150, STEEL, 4) + elp(400, 326, 270, 120, '#e4e8f0', 3) + ln(400, 220, 400, 430, GREY, 3, '8 8')
for (x, y) in ((250, 290), (310, 330), (230, 360), (330, 270), (290, 380), (200, 310)):
    b += elp(x, y, 24, 14, '#d9a566', 3.5, rnd.randint(-30, 30)) + ln(x - 4, y - 8, x - 4, y + 8, '#b07a3a', 2)
for _ in range(34):
    b += elp(rnd.randint(450, 590), rnd.randint(270, 390), rnd.randint(4, 8), rnd.randint(3, 5), '#e8c590', 1.5, rnd.randint(0, 180))
b += txt(270, 228, 'whole', 26, w=800) + txt(520, 228, 'crushed', 26, w=800) + txt(400, 540, 'steel plate', 22, w=500)
put(U, 'setup.a5.2', b + title('Whole groundnuts and crushed pieces'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

"""Code-drawn everyday objects, set-ups and tables (batch h600): 'Spot it around you' and set-up step pictures.
python3 app/build/drawings_py/map_h600.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h320 import T, pin, arrowl, thickline, pts, INK, OCEAN, RED, ORG, YEL, PURPLE, BLUE
from insects_l3 import wrap

GREEN, TAN, BROWN, W, CREAM = '#5fae4a', '#e3d3a0', '#a0693a', '#ffffff', '#fff6e0'
GREY, STEEL, DKG = '#b9b4a6', '#c9d2dc', '#3f8a3a'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def S(sw=4): return f'stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {S(sw)} {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {S(sw)} {extra}/>'
def E(x, y, rx, ry, f, sw=4, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {S(sw)} {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{f}" {S(sw)} {extra}/>'
def D(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" {S(sw)} {extra}/>'
def L(ps, col=INK, w=4, dash=None): return thickline(ps, col, w, dash)
def title(s): return T(400, 44, s, 't')
def table(x, y, cols, rows, rh=56, head=None, fill='#fffdf5'):
    """cols = list of (width, heading); blank cells"""
    w = sum(c[0] for c in cols); s = R(x, y, w, rh * (rows + 1), fill, 6)
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" fill="#f6e3a8" {S()}/>'
    cx = x
    for i, (cw, h) in enumerate(cols):
        s += T(cx + cw / 2, y + rh / 2 + 8, h, 's')
        if i: s += L([(cx, y), (cx, y + rh * (rows + 1))])
        cx += cw
    for r in range(1, rows + 1): s += L([(x, y + rh * r), (x + w, y + rh * r)])
    return s
def steam(x, y, n=3, s=1):
    b = ''
    for i in range(n): b += E(x + (i - (n - 1) / 2) * 26 * s + (8 if i % 2 else -8), y - i * 22 * s, 22 * s, 15 * s, W, 3.5)
    return b
def grass(y=520): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="#bfe0a0"/>' + L([(0, y), (800, y)])

# ---- solar garden light
U = 'sci.electricity.circuits.L4'
b = grass(500) + R(388, 330, 24, 170, STEEL, 4) + P([(388, 500), (412, 500), (400, 530)], STEEL, 3)
b += R(350, 300, 100, 40, '#e8e4d0', 6) + D('M360,300 C360,230 440,230 440,300Z', '#fff2a8', 4)
# panel on top, tilted
panel = [(300, 215), (500, 215), (520, 170), (320, 170)]
b += R(394, 215, 12, 30, STEEL, 3) + P(panel, '#2b3f7a', 4)
for i in range(1, 6): b += L([(300 + i * 200 / 6, 215), (320 + i * 200 / 6, 170)], '#8fb0e8', 2.5)
b += L([(310, 192.5), (510, 192.5)], '#8fb0e8', 2.5)
b += T(560, 170, 'Solar panel: a row', 's', 'start') + T(560, 198, 'of tiny squares', 's', 'start') + L([(555, 185), (512, 190)], INK, 3)
b += T(235, 300, 'Lamp', 's') + L([(268, 292), (352, 285)], INK, 3) + T(480, 440, 'Stake in the ground', 's', 'start')
put(U, 'spot.1', b + title('A solar garden light'))

# ---- circuits table
put(U, 'setup.a3.1', table(50, 110, [(250, 'Machine'), (260, 'Number of cells'), (190, 'Volts')], 5, 66) + T(400, 560, 'Fill in each row as you look', 's') + title('Cells and volts table'))

# ---- phone charger
U = 'sci.electricity.simple-circuits.L4'
b = R(0, 0, 800, 600, '#efe6cf', 0, 0) + R(430, 90, 300, 300, '#f7f1e1', 16) + R(520, 170, 120, 140, '#e9e2cf', 10)
b += R(540, 200, 26, 8, INK, 2, 0) + R(594, 200, 26, 8, INK, 2, 0) + C(580, 275, 12, '#cfc8b4', 3)
# charger block
b += R(330, 205, 170, 70, W, 12) + R(495, 218, 36, 12, '#c9c2ae', 3) + R(495, 250, 36, 12, '#c9c2ae', 3)
b += f'<circle cx="390" cy="240" r="30" fill="#ff6a5a" opacity=".35"/>' + C(390, 240, 9, '#e8231a', 3)
b += D('M330,240 C250,240 240,330 220,380 C200,430 140,470 120,520', 'none', 6)
b += R(80, 500, 80, 50, W, 10, 4)
b += T(390, 168, 'Tiny red LED', 's') + L([(390, 176), (390, 208)], INK, 3) + T(415, 305, 'Charger', 's') + T(580, 345, 'Wall socket', 's')
b += T(250, 540, 'To the phone', 's')
put(U, 'spot.4', b + title('A phone charger'))

# ---- storing charge
U = 'sci.electricity.storing-charge.L5'
b = R(100, 160, 70, 300, '#c9d2dc', 8) + R(630, 160, 70, 300, '#c9d2dc', 8)
for i in range(5):
    b += C(150, 205 + i * 55, 17, 'none', 3, 'stroke-dasharray="5 6" opacity=".6"')
    b += C(680, 205 + i * 55, 17, YEL, 4)
b += arrowl([(215, 310), (580, 310)], RED, 9)
b += T(135, 500, 'Left plate') + T(665, 500, 'Right plate') + T(400, 285, '5 beads moved', 't')
b += T(400, 560, 'Dotted rings: where the beads were', 's')
put(U, 'setup.a3.1', b + title('Moving beads between plates'))

# ---- fridge door frame
U = 'sci.electricity.switches.L3'
b = R(150, 80, 330, 470, '#dfe8ee', 14, 6) + R(180, 110, 270, 410, '#fbf6dc', 6)
b += L([(180, 220), (450, 220)], GREY, 4) + L([(180, 340), (450, 340)], GREY, 4) + L([(180, 440), (450, 440)], GREY, 4)
b += f'<circle cx="315" cy="140" r="70" fill="#fff2a8" opacity=".5"/>' + D('M298,150 C282,130 296,108 315,108 C334,108 348,130 332,150Z', YEL, 4) + R(303, 148, 24, 14, GREY, 3)
b += T(70, 150, 'Light', 's') + L([(110, 146), (270, 135)], INK, 3)
b += R(450, 110, 36, 410, '#c9d2dc', 4) + C(468, 400, 11, '#e8593b', 3.5)
b += P([(486, 110), (700, 150), (700, 560), (486, 520)], '#e7eef3', 6)
b += R(640, 250, 18, 150, '#8c93a6', 8, 3)
b += T(590, 300, 'Push switch', 's') + L([(548, 310), (476, 392)], INK, 3) + T(580, 585, 'Door open', 's')
put(U, 'spot.1', b + title('A fridge light switch'))

# ---- pressure cooker steam
U = 'sci.energy.energy-around-us.L3'
b = R(0, 440, 800, 160, '#8c93a6', 0, 0) + L([(0, 440), (800, 440)])
b += R(190, 440, 420, 34, '#3a3d4f', 8) + R(260, 405, 280, 36, '#2b2d3a', 6)
for x in (320, 400, 480): b += D(f'M{x},{404} C{x - 12},{385} {x + 2},{375} {x},{358}', 'none', 3, 'style="stroke:#f28c28"')
b += D('M280,300 L520,300 L535,400 L265,400Z', STEEL, 5)
b += D('M270,300 C270,235 530,235 530,300Z', '#dfe5ec', 5)
b += R(520, 318, 100, 24, '#3a3d4f', 8) + R(180, 318, 100, 24, '#3a3d4f', 8)
b += R(388, 205, 24, 36, '#8c93a6', 4) + R(376, 168, 48, 28, '#6d7388', 6) + L([(376, 196), (424, 196)], INK, 3)
b += steam(400, 135, 3, 1.1) + steam(335, 175, 2, .8) + steam(470, 175, 2, .8)
b += T(640, 170, 'Whistle', 's', 'start') + L([(634, 175), (432, 180)], INK, 3) + T(400, 530, 'Cooker on a stove burner', 's')
b = b.replace('', '')
put(U, 'spot.2', b + title('A pressure cooker whistling'))

# ---- two bottles in the shade
U = 'sci.energy.engines-and-fridges.L4'
def bottle(x, y, f, cloth=False):
    s = D(f'M{x-30},{y+170} L{x-30},{y+40} C{x-30},{y+10} {x-14},{y+10} {x-14},{y-10} L{x-14},{y-40} L{x+14},{y-40} L{x+14},{y-10} C{x+14},{y+10} {x+30},{y+10} {x+30},{y+40} L{x+30},{y+170}Z', f, 4)
    s += R(x - 26, y + 70, 52, 96, '#8fd0f2', 0, 0) + R(x - 17, y - 56, 34, 16, '#e8593b', 3)
    if cloth:
        s += R(x - 34, y + 30, 68, 140, '#cfe6f6', 6, 4, 'fill-opacity=".85"')
        for dx in (-22, 0, 22): s += D(f'M{x+dx},{y+60} L{x+dx},{y+150}', 'none', 2, 'style="stroke:#4aa3df"')
        s += D(f'M{x+20},{y+176} C{x+14},{y+190} {x+26},{y+190} {x+20},{y+176}Z', '#4aa3df', 3)
    return s
b = R(70, 370, 660, 24, '#a77d44', 4) + R(110, 394, 24, 160, '#a77d44', 4) + R(666, 394, 24, 160, '#a77d44', 4)
b += R(0, 80, 800, 40, 'none', 0, 0)
b += bottle(250, 205, '#d8eef9') + bottle(550, 205, '#d8eef9', True)
b += T(250, 440, 'Bare bottle') + T(550, 440, 'Bottle in a wet cloth') + T(400, 500, 'Same water, same shady shelf', 's')
put(U, 'setup.ch1.0', b + title('Two bottles in the shade'))

# ---- steam locomotive
U = 'sci.energy.engines-and-fridges.L5'
b = P([(0, 600), (0, 398), (800, 496), (800, 600)], '#bfe0a0', 5)
g = ''
g += R(40, 292, 120, 14, '#6d7388', 3) + R(100, 214, 230, 84, '#2f6fb8', 18)
g += R(300, 218, 22, 70, '#2f6fb8', 4) + R(325, 190, 26, 62, '#26364f', 4) + R(188, 188, 34, 28, '#26364f', 4)
g += R(20, 186, 94, 112, '#2f6fb8', 6) + R(30, 150, 112, 36, '#2b2d3a', 6) + R(46, 206, 36, 40, '#e8f2fb', 4)
g += P([(318, 298), (390, 298), (400, 316), (318, 316)], '#8c93a6', 4)
for x, r in ((70, 40), (168, 34), (246, 34)): g += C(x, 306, r, '#d9d4c0', 5) + C(x, 306, 8, INK, 2)
g += L([(70, 306), (246, 306)], INK, 5) + C(330, 322, 18, '#d9d4c0', 4)
b += f'<g transform="translate(300 215) rotate(6) scale(.85)">' + '' + f'</g>'
b += f'<g transform="translate(250 100) rotate(7) scale(.9)">{g}</g>'
b += steam(520, 262, 2, 1.5) + steam(440, 205, 3, 1.7) + steam(330, 150, 2, 1.5)
b += L([(0, 383), (800, 481)], INK, 5)
for x in range(20, 800, 60): b += L([(x, 386 + x * .123), (x - 10, 410 + x * .123)], INK, 5)
b = b.replace('', '')
put(U, 'spot.2', b + title('A steam locomotive'))

# ---- two cups and two katoris
U = 'sci.energy.heat.L5'
def cup(x, y, lvl):
    s = P([(x - 60, y), (x + 60, y), (x + 48, y + 120), (x - 48, y + 120)], '#f5f1e6', 4)
    top = y + 120 - lvl; k = 60 - 12 * (120 - lvl) / 120 * 1.0
    wl = 48 + 12 * lvl / 120
    s += P([(x - wl, top), (x + wl, top), (x + 48, y + 120), (x - 48, y + 120)], '#8fd0f2', 3) + L([(x - wl, top), (x + wl, top)], '#4aa3df', 3)
    s += P([(x - 60, y), (x + 60, y), (x + 48, y + 120), (x - 48, y + 120)], 'none', 4) + D(f'M{x+58},{y+25} C{x+100},{y+25} {x+100},{y+90} {x+50},{y+90}', 'none', 5)
    return s
def katori(x, y):
    return D(f'M{x-55},{y} L{x+55},{y} C{x+50},{y+55} {x+25},{y+62} {x},{y+62} C{x-25},{y+62} {x-50},{y+55} {x-55},{y}Z', STEEL, 4) + E(x, y, 55, 11, '#e6ebf0', 4)
b = R(40, 400, 720, 26, '#a77d44', 4) + R(80, 426, 24, 150, '#a77d44', 4) + R(696, 426, 24, 150, '#a77d44', 4)
b += cup(150, 280, 95) + cup(380, 280, 45) + katori(570, 338) + katori(690, 338)
b += T(150, 460, 'Cup 1', 's') + T(380, 460, 'Cup 2', 's') + T(630, 460, 'Two katoris', 's')
b += T(265, 540, 'Different water levels', 's')
put(U, 'setup.ch1.2', b + title('Two cups and two katoris'))

# ---- LED bulb and old bulb
U = 'sci.energy.sources-and-saving.L4'
def bulb(x, y, led):
    s = D(f'M{x-55},{y+60} C{x-85},{y+10} {x-70},{y-80} {x},{y-80} C{x+70},{y-80} {x+85},{y+10} {x+55},{y+60}Z', '#fff2a8' if not led else '#fffbe0', 4)
    if led: s += L([(x - 36, y + 20), (x - 20, y - 20), (x, y), (x + 20, y - 20), (x + 36, y + 20)], GREY, 4)
    else: s += L([(x - 20, y + 60), (x - 20, y - 5)], GREY, 3) + L([(x + 20, y + 60), (x + 20, y - 5)], GREY, 3) + D(f'M{x-20},{y-5} C{x-10},{y-35} {x-5},{y+5} {x},{y-25} C{x+5},{y+5} {x+10},{y-35} {x+20},{y-5}', 'none', 3, 'style="stroke:#e8593b"')
    s += R(x - 38, y + 60, 76, 30, '#c9d2dc', 5) + L([(x - 38, y + 70), (x + 38, y + 70)], INK, 3) + L([(x - 38, y + 80), (x + 38, y + 80)], INK, 3) + R(x - 16, y + 90, 32, 18, '#8c93a6', 5)
    return s
b = bulb(220, 270, True) + bulb(580, 270, False)
b += R(150, 440, 140, 56, W, 8) + R(510, 440, 140, 56, W, 8) + T(220, 480, '9 W', 't') + T(580, 480, '60 W', 't')
b += T(220, 540, 'LED bulb', 's') + T(580, 540, 'Old bulb', 's')
put(U, 'spot.1', b + title('Two bulbs, two labels'))

# ---- ramp and stairs
U = 'sci.energy.work-and-power.L5'
b = R(0, 480, 800, 120, '#d9d4c0', 0, 0) + L([(0, 480), (800, 480)])
b += R(440, 312, 80, 168, '#e8dfc6', 4)
b += P([(10, 480), (440, 312), (440, 480)], '#e8c9a0', 4)
b += P([(520, 480), (520, 312), (570, 312), (570, 354), (620, 354), (620, 396), (670, 396), (670, 438), (720, 438), (720, 480)], '#e8c9a0', 4)
b += arrowl([(480, 225), (480, 290)], RED, 5)
b += T(480, 195, 'Top: the same height', 's') + T(200, 540, 'Long, gentle ramp', 's') + T(620, 540, 'Flight of steps', 's')
put(U, 'spot.3', b + title('A ramp beside a flight of steps'))

# ---- notebook page with columns
def notebook(heads, rows=5, x=120, w=560, y=90, rh=62, fills=None):
    h = rh * (rows + 1) + 40
    s = R(x, y, w, h, '#fffdf5', 10) + R(x - 22, y, 28, h, '#8a4fb3', 10)
    for i in range(rows + 1): s += L([(x + 30, y + 20 + rh * (i + 1)), (x + w - 12, y + 20 + rh * (i + 1))], '#b9c9e8', 3)
    for i in range(0, rows + 1, 1): pass
    n = len(heads); cw = (w - 42) / n
    for i, hd in enumerate(heads):
        s += T(x + 30 + cw * (i + .5), y + 20 + rh * .62, hd, 's')
        if i: s += L([(x + 30 + cw * i, y + 12), (x + 30 + cw * i, y + h - 14)], '#e8a0a0', 3)
    return s
U = 'sci.energy.work-and-power.L5'
put(U, 'setup.p1.0', notebook(['Appliance', 'Watts', 'Hours', 'Units']) + T(400, 560, 'One row for each appliance', 's') + title('A page for the home energy bill'))

# ---- pond edge with foam and green film
U = 'sci.environment.pollution.L5'
b = R(0, 90, 800, 510, '#9fc4cf', 0, 0) + D('M0,455 C120,430 220,470 340,445 C470,420 600,465 800,440 L800,600 L0,600Z', '#c9a36a', 4)
for x, y, rx, ry in ((130, 200, 110, 34), (330, 280, 150, 40), (560, 180, 120, 30), (640, 330, 90, 28), (90, 340, 70, 22), (470, 380, 80, 20)):
    b += E(x, y, rx, ry, '#6dbb45', 3, 'fill-opacity=".85"')
for x, y in ((220, 415), (270, 430), (420, 408), (470, 420), (520, 412), (690, 410), (730, 420)):
    for dx, dy, r in ((0, 0, 20), (22, -10, 14), (-20, -6, 12), (12, 14, 11)): b += C(x + dx, y + dy, r, W, 3)
b += T(130, 130, 'Green film on the water', 's', 'start') + T(470, 520, 'Foam at the edge', 's') + T(400, 575, 'The path where you stand', 's')
put(U, 'spot.2', b + title('A pond edge seen from the path'))

# ---- road cutting with soil layers
U = 'sci.evolution.fossils-and-extinction.L4'
b = R(0, 480, 800, 120, '#6d7388', 0, 0) + L([(0, 480), (800, 480)]) + L([(40, 545), (150, 545)], W, 6, '30 20') + L([(250, 545), (360, 545)], W, 6, '30 20') + L([(460, 545), (570, 545)], W, 6, '30 20') + L([(660, 545), (760, 545)], W, 6, '30 20')
b += D('M0,110 C200,95 400,125 800,100 L800,480 L0,480Z', '#bfa07a', 4)
bands = [('#c0553a', 'M0,150 C200,170 420,135 800,160 L800,230 C420,205 200,240 0,225Z'), ('#a9a69c', 'M0,225 C200,240 420,205 800,230 L800,300 C420,285 200,310 0,295Z'),
         ('#8a6a4a', 'M0,295 C200,310 420,285 800,300 L800,380 C420,365 200,395 0,375Z'), ('#d98a5a', 'M0,375 C200,395 420,365 800,380 L800,480 L0,480Z')]
for col, d in bands: b += D(d, col, 3)
b += D('M0,110 C200,95 400,125 800,100 L800,160 C420,135 200,170 0,150Z', GREEN, 4)
b += T(400, 95, 'Hilltop', 's') + T(400, 440, 'Stripes of red, grey and brown soil', 's', 'middle') + T(400, 520, 'Road', 's')
put(U, 'spot.3', b + title('A cut hillside by the road'))

# ---- rice grain and ruler
U = 'sci.evolution.inheritance.L4'
b = R(60, 330, 680, 90, '#f6e3a8', 6)
for i in range(0, 68): b += L([(100 + i * 9, 330), (100 + i * 9, 330 + (34 if i % 10 == 0 else 22 if i % 5 == 0 else 14))], INK, 2.5)
for i in range(0, 7): b += T(100 + i * 90, 392, str(i), 's')
b += D('M100,298 C115,282 148,282 163,298 C148,314 115,314 100,298Z', '#fbf4e0', 4)
b += L([(100, 250), (100, 330)], RED, 3, '6 6') + L([(163, 250), (163, 330)], RED, 3, '6 6')
b += f'<g transform="translate(163 326) rotate(-40)">' + P([(0, 0), (40, -10), (40, 10)], '#f6d9a8', 3) + P([(0, 0), (12, -3), (12, 3)], INK, 2) + R(40, -10, 170, 20, '#f2c744', 3) + R(210, -10, 22, 20, '#e8a0a0', 3) + '</g>'
b += T(130, 215, 'Rice grain', 's') + T(400, 470, 'Ruler: line the grain up with the start', 's') + T(520, 215, 'Pencil marks the end', 's', 'start') + L([(515, 212), (290, 228)], INK, 3)
put(U, 'setup.a3.1', b + title('Measuring a grain of rice'))

# ---- bowl of fifty beans
U = 'sci.evolution.population-change.L5'
cells = sorted(((i * 52 + (26 if j % 2 else 0), j * 45) for j in range(-6, 7) for i in range(-6, 7)), key=lambda p: p[0] ** 2 + p[1] ** 2)[:50]
b = C(400, 320, 245, '#c9d2dc', 5) + C(400, 320, 215, '#e6ebf0', 4)
import random
rn = random.Random(4)
spk = {9, 31}
for k, (dx, dy) in enumerate(cells):
    x, y = 400 + dx * .96 + rn.uniform(-4, 4), 320 + dy * 1.1 + rn.uniform(-4, 4); rot = rn.uniform(0, 180)
    b += E(x, y, 20, 13, '#f1e4c4' if k not in spk else '#e8d6a8', 3, f'transform="rotate({rot:.0f} {x:.1f} {y:.1f})"')
    if k in spk:
        for a in range(6): b += f'<circle cx="{x + 9 * math.cos(a * 1.1 + rot):.1f}" cy="{y + 5 * math.sin(a * 1.9):.1f}" r="2.6" fill="#7b4a2a"/>'
b += T(400, 590, 'Fifty beans: two are speckled', 's')
put(U, 'setup.a5.0', b + title('A bowl of pale beans'))

# ---- string between two chairs with a straw
U = 'sci.forces.normal-force.L4'
def chair(x, y, flip=1):
    s = R(x - 60, y, 120, 16, '#c9a36a', 4) + R(x - 54 * flip - 5 * flip * 0 + (0 if flip > 0 else 0), y, 0, 0, 'none', 0, 0)
    bx = x - 60 if flip > 0 else x + 44
    s += R(bx, y - 110, 16, 126, '#c9a36a', 4) + R(x - 54, y + 16, 14, 150, '#a77d44', 3) + R(x + 40, y + 16, 14, 150, '#a77d44', 3)
    return s
b = R(0, 520, 800, 80, '#d9d4c0', 0, 0) + L([(0, 520), (800, 520)])
b += chair(150, 360, 1) + chair(650, 360, -1)
b += L([(166, 300), (634, 300)], '#e8593b', 4)
b += R(360, 292, 90, 16, '#4aa3df', 8, 3)
b += T(405, 270, 'Straw on the string', 's') + T(400, 580, 'String pulled tight between two chairs', 's')
put(U, 'setup.a3.0', b + title('A straw threaded on a string'))

# ---- foot on squared paper
U = 'sci.forces.normal-force.L5'
foot = [(300, 130), (322, 118), (344, 120), (356, 138), (360, 160), (372, 150), (390, 152), (398, 170), (394, 188), (410, 184), (424, 194), (424, 214), (412, 230), (422, 236), (434, 252),
        (436, 290), (424, 334), (408, 390), (396, 440), (382, 480), (348, 502), (310, 500), (282, 478), (272, 440), (268, 390), (258, 340), (246, 300), (240, 262), (244, 226), (254, 190), (272, 154), (284, 136)]
def inside(x, y, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
g0x, g0y, N = 100, 80, 28
b = R(g0x - 20, g0y - 20, 640, 540, W, 4)
for i in range(-8, 40):
    pass
sq = 30
b = R(40, 70, 720, 510, W, 4)
for x in range(60, 761, sq): b += L([(x, 70), (x, 580)], '#a9c4e8', 1.5)
for y in range(70, 581, sq): b += L([(40, y), (760, y)], '#a9c4e8', 1.5)
shift = 90
fp = [(x + shift, y + 20) for x, y in foot]
b += P(fp, '#fbe3d0', 4, 'fill-opacity=".55"')
mk = ''
for x in range(60, 760 - sq, sq):
    for y in range(70, 580 - sq, sq):
        if all(inside(x + a * sq, y + c * sq, fp) for a in (0, 1) for c in (0, 1)):
            mk += L([(x + 9, y + 9), (x + 21, y + 21)], RED, 3) + L([(x + 21, y + 9), (x + 9, y + 21)], RED, 3)
b += mk + T(640, 200, 'Whole squares', 's') + T(640, 228, 'get a cross', 's')
put(U, 'setup.a3.1', b + title('A foot traced on squared paper'))

# ---- slope table
put(U, 'setup.p1.3', table(50, 110, [(240, 'Slope'), (240, 'Angle'), (230, 'Parts in 100')], 5, 66) + T(400, 560, 'Three columns, one row for each slope', 's') + title('Slopes, angles and parts in 100'))

# ---- handcart with tiffin boxes
U = 'sci.forces.push-and-pull.L3'
def tiffin(x, y, n=3, w=70):
    s = ''
    for i in range(n): s += R(x - w / 2, y - 26 * (i + 1), w, 26, STEEL, 5, 3.5) + L([(x - w / 2 + 6, y - 26 * i - 13), (x + w / 2 - 6, y - 26 * i - 13)], '#8c93a6', 2)
    top = y - 26 * n
    s += L([(x - w / 2 + 6, top), (x - w / 2 + 6, top - 18), (x + w / 2 - 6, top - 18), (x + w / 2 - 6, top)], INK, 4) + R(x - 6, top - 26, 12, 10, '#8c93a6', 3)
    return s
b = R(0, 470, 800, 130, '#d9d4c0', 0, 0) + L([(0, 470), (800, 470)])
b += R(230, 340, 380, 22, '#a77d44', 5) + L([(230, 351), (110, 300)], '#a77d44', 12) + L([(230, 351), (110, 300)], INK, 3)
b += R(280, 362, 14, 50, '#a77d44', 3) + R(550, 362, 14, 50, '#a77d44', 3)
b += tiffin(290, 340, 3) + tiffin(390, 340, 4) + tiffin(490, 340, 3) + tiffin(570, 340, 2, 60)
b += C(380, 430, 40, '#3a3d4f', 5) + C(380, 430, 12, STEEL, 3)
b += arrowl([(640, 250), (740, 250)], RED, 9) + T(690, 220, 'Push', 't')
b += T(400, 540, 'A handcart of tiffin boxes', 's')
put(U, 'spot.0', b + title('Pushing a loaded handcart'))

# ---- rolling pin on a chakla and a rickshaw wheel
U = 'sci.forces.simple-machines.L3'
b = R(0, 500, 800, 100, '#d9d4c0', 0, 0) + L([(0, 500), (800, 500)])
b += E(250, 400, 190, 62, '#c9a36a', 5) + E(250, 388, 190, 58, '#dcb98a', 4) + E(250, 388, 125, 36, '#f4e6c4', 3.5)
b += R(110, 300, 270, 40, '#e0a66a', 20, 4) + R(60, 310, 55, 20, '#c9843a', 10, 4) + R(375, 310, 55, 20, '#c9843a', 10, 4)
b += L([(130, 313), (360, 313)], '#fff2d0', 3)
b += C(600, 380, 105, '#2b2d3a', 5) + C(600, 380, 66, '#e6ebf0', 4)
for a in range(0, 360, 30): b += L([(600, 380), (600 + 66 * math.cos(math.radians(a)), 380 + 66 * math.sin(math.radians(a)))], '#8c93a6', 3)
b += C(600, 380, 22, '#8c93a6', 4) + C(600, 380, 7, INK, 2)
b += T(250, 220, 'Rolling pin on dough', 's') + T(600, 235, 'Wheel', 's') + T(400, 560, 'Both turn around the middle', 's')
put(U, 'spot.8', b + title('A rolling pin and a wheel'))

# ---- three sheets
U = 'sci.genetics.dna-and-rna.L4'
b = ''
for i, name in enumerate(('Mostly DNA', 'Surroundings and learning', 'Both')):
    x = 50 + i * 250
    b += P([(x, 150), (x + 220, 130), (x + 230, 440), (x + 10, 455)], W, 4) + L([(x + 30, 250), (x + 195, 240)], '#b9c9e8', 3) + L([(x + 30, 320), (x + 200, 310)], '#b9c9e8', 3) + L([(x + 30, 390), (x + 205, 380)], '#b9c9e8', 3)
    ln = name.split(' and ') if len(name) > 14 else [name]
    for k, t in enumerate(ln if len(ln) == 1 else ['Surroundings', 'and learning']): b += T(x + 115, 185 + k * 30, t, 's')
b += T(400, 520, 'Three sheets, for the cards to be sorted onto', 's')
put(U, 'setup.a3.1', b + title('Three sheets to sort onto'))

# ---- tilted plate with bowl
U = 'sci.habitats.city-nature.L4'
b = R(0, 480, 800, 120, '#d9d4c0', 0, 0) + L([(0, 480), (800, 480)])
b += R(575, 318, 90, 162, '#a77d44', 4) + L([(575, 360), (665, 360)], INK, 3) + L([(575, 420), (665, 420)], INK, 3)
b += f'<g transform="rotate(-12 400 380)">' + R(150, 330, 500, 22, '#e6ebf0', 8) + '</g>'
b += D('M105,420 L135,470 L235,470 L265,420Z', '#c9d2dc', 4) + E(185, 420, 80, 12, '#e6ebf0', 4)
b += T(185, 520, 'Bowl at the low edge', 's') + T(400, 250, 'Plate tilted, with nothing on it', 's')
put(U, 'setup.ch1.0', b + title('A bare tilted plate'))

# ---- graph with two falling lines
U = 'sci.habitats.habitats.L4'
b = L([(130, 120), (130, 480), (700, 480)], INK, 5)
for i in range(1, 6): b += L([(130, 480 - i * 60), (700, 480 - i * 60)], '#e8dcc0', 2)
b += D('M130,150 C180,330 250,420 330,445 C420,465 560,472 680,475', 'none', 6, 'style="stroke:#e8593b"')
b += D('M130,150 C250,200 450,300 680,400', 'none', 6, 'style="stroke:#4aa3df"')
b += T(415, 530, 'Time', 's') + f'<text class="s" transform="translate(70 300) rotate(-90)" text-anchor="middle">Amount left</text>'
b += T(260, 410, 'Falls fast', 's') + T(520, 300, 'Falls slowly', 's')
put(U, 'setup.p1.3', b + title('Two lines: one falls fast, one slowly'))

# ---- foil tablet strip, back
U = 'sci.health.diseases-and-medicines.L5'
b = R(150, 130, 500, 340, '#d9dde3', 12) + R(150, 130, 500, 340, 'none', 12, 4)
for r in range(2):
    for c in range(5): b += C(262 + c * 84, 210 + r * 150, 30, '#eceff3', 3, '')
b += R(150, 130, 36, 340, '#e8593b', 0, 3)
b += T(400, 520, 'The back of a foil strip', 's') + T(168, 105, 'Red line', 's', 'start') + T(520, 105, 'Foil', 's')
put(U, 'spot.0', b + title('A foil tablet strip'))

# ---- brinjal pieces in a steel bowl of water
U = 'sci.how-we-know.asking-questions.L3'
b = R(0, 460, 800, 140, '#d9d4c0', 0, 0) + L([(0, 460), (800, 460)])
b += D('M170,300 L630,300 C610,400 560,460 480,460 L320,460 C240,460 190,400 170,300Z', STEEL, 5) + E(400, 300, 230, 34, '#bfe3f5', 5)
for x, y, a in ((300, 292, -10), (400, 300, 14), (500, 294, 8), (350, 314, 30)):
    b += f'<g transform="translate({x} {y}) rotate({a})">' + R(-34, -14, 68, 28, '#7a4f9a', 8, 3.5) + R(-26, -8, 52, 16, '#efe3b8', 4, 2.5) + '</g>'
b += T(400, 220, 'Brinjal pieces in water', 's') + T(400, 520, 'Steel bowl on the counter', 's')
put(U, 'spot.1', b + title('Brinjal in a bowl of water'))

# ---- two covered bowls and curd
U = 'sci.life-chemistry.molecules-of-life.L5'
def bowl(x, y, cover):
    s = D(f'M{x-110},{y} L{x+110},{y} C{x+100},{y+90} {x+55},{y+110} {x},{y+110} C{x-55},{y+110} {x-100},{y+90} {x-110},{y}Z', '#e6ebf0', 5)
    s += D(f'M{x-100},{y-6} C{x-60},{y-70} {x+60},{y-70} {x+100},{y-6}Z', '#dfe8d2', 4) + C(x, y - 62, 8, '#8c93a6', 3) if cover else ''
    return s
b = R(0, 470, 800, 130, '#d9d4c0', 0, 0) + L([(0, 470), (800, 470)])
b += bowl(190, 360, True) + bowl(500, 360, True)
b += L([(640, 462), (740, 440)], '#8c93a6', 9) + E(756, 436, 26, 14, '#fff6e8', 4, 'transform="rotate(-12 756 436)"')
b += T(190, 530, 'Bowl A, covered', 's') + T(500, 530, 'Bowl B, covered', 's') + T(680, 565, 'A teaspoon of curd', 's')
put(U, 'setup.p1.1', b + title('Two covered bowls and a spoon of curd'))

# ---- open book with pencil underlining
U = 'sci.light.light-carries-messages.L4'
b = D('M400,150 C320,120 200,120 110,150 L110,470 C200,440 320,440 400,470Z', W, 5) + D('M400,150 C480,120 600,120 690,150 L690,470 C600,440 480,440 400,470Z', W, 5)
for i in range(9):
    y = 195 + i * 28
    b += L([(140, y - 6), (370, y + 6)], '#cfc9b6', 5) + L([(430, y + 6), (660, y - 6)], '#cfc9b6', 5)
b += L([(140, 194), (370, 206)], RED, 5)
b += f'<g transform="translate(372 207) rotate(-35)">' + P([(0, 0), (38, -9), (38, 9)], '#f6d9a8', 3) + P([(0, 0), (11, -3), (11, 3)], INK, 2) + R(38, -9, 110, 18, '#f2c744', 3) + R(148, -9, 20, 18, '#e8a0a0', 3) + '</g>'
b += T(250, 112, 'The first 100 letters of a page', 's') + T(400, 540, 'Underline them with a pencil', 's')
put(U, 'setup.a3.0', b + title('A book, a pencil, 100 letters'))

# ---- lamp with a hood over the top
U = 'sci.light.light-in-space.L4'
b = R(0, 520, 800, 80, '#d9d4c0', 0, 0) + L([(0, 520), (800, 520)])
b += R(392, 210, 16, 310, '#6d7388', 4) + R(350, 508, 100, 14, '#6d7388', 5)
b += D('M330,200 L470,200 L470,260 L330,260Z', 'none', 0)
b += P([(400, 250), (330, 330), (470, 330)], 'none', 0)
b += P([(330, 230), (400, 140), (470, 230)], '#3a3d4f', 5) + E(400, 255, 18, 22, '#fff2a8', 4) + R(380, 232, 40, 12, '#8c93a6', 3)
b += f'<polygon points="{pts([(382, 270), (418, 270), (560, 520), (240, 520)])}" fill="#fff2a8" fill-opacity=".55" stroke="none"/>'
b += L([(382, 270), (240, 520)], '#f2c744', 3, '10 8') + L([(418, 270), (560, 520)], '#f2c744', 3, '10 8')
b += T(400, 108, 'Hood: no light goes up', 's') + T(400, 580, 'Light shines down only', 's')
put(U, 'setup.a3.2', b + title('A lamp with a hood'))

# ---- tunnel of mirror copies
U = 'sci.light.reflection.L3'
b = ''
cols = ['#f4f6f8', '#dfe9e2', '#c4dcc9', '#a3c9a6', '#7fb08a', '#5a9570', '#3d7a58']
for i, c in enumerate(cols):
    k = i * 48
    b += R(80 + k, 90 + k * .75, 640 - 2 * k, 440 - 1.5 * k, c, 6 if i else 8, 4)
b += T(400, 570, 'Each copy is a little darker and a little greener', 's')
put(U, 'setup.a7.1', b + title('Looking down the tunnel'))

# ---- ceiling fan from below
U = 'sci.magnets.electromagnets.L5'
b = R(0, 0, 800, 600, '#efe6cf', 0, 0)
for a in (20, 140, 260):
    b += f'<g transform="translate(400 320) rotate({a})">' + D('M60,-30 C200,-44 270,-34 276,0 C270,34 200,44 60,30Z', '#c9a36a', 4) + '</g>'
b += C(400, 320, 78, '#c9d2dc', 5) + C(400, 320, 56, '#e6ebf0', 4) + C(400, 320, 14, '#8c93a6', 3)
b += T(400, 548, 'Seen from below', 's') + T(560, 240, 'Round motor case', 's') + L([(555, 250), (430, 295)], INK, 3)
put(U, 'spot.0', b + title('A ceiling fan'))

# ---- loudspeaker cutaway
U = 'sci.magnets.electromagnets.L5'
b = R(150, 120, 500, 410, '#3a3d4f', 16) + R(180, 150, 440, 350, '#2b2d3a', 10)
b += R(310, 440, 180, 40, '#8c93a6', 5) + R(310, 360, 50, 80, '#6d7388', 4) + R(440, 360, 50, 80, '#6d7388', 4) + R(380, 350, 40, 90, '#c9d2dc', 4)
b += R(364, 300, 72, 110, '#f2c744', 4)
for i in range(6): b += L([(364, 312 + i * 17), (436, 312 + i * 17)], '#a0693a', 3)
b += P([(190, 170), (210, 160), (372, 298), (428, 298), (590, 160), (610, 170), (440, 330), (360, 330)], '#e6ebf0', 4)
b += T(660, 215, 'Cone', 's', 'start') + L([(655, 215), (580, 190)], INK, 3)
b += T(660, 320, 'Coil of wire', 's', 'start') + L([(655, 320), (440, 330)], INK, 3)
b += T(660, 420, 'Magnet ring', 's', 'start') + L([(655, 420), (495, 410)], INK, 3)
b += T(400, 570, 'A cut-away view from the side', 's')
put(U, 'spot.2', b + title('Inside a loudspeaker'))

# ---- steel tumbler and pressure cooker on a shelf
U = 'sci.making-things.design-and-build.L3'
b = R(40, 440, 720, 26, '#a77d44', 4) + R(80, 466, 24, 110, '#a77d44', 4) + R(696, 466, 24, 110, '#a77d44', 4)
b += P([(130, 440), (250, 440), (236, 290), (144, 290)], STEEL, 5) + E(190, 290, 46, 8, '#e6ebf0', 4) + L([(138, 420), (242, 420)], '#8c93a6', 2)
b += P([(400, 440), (700, 440), (690, 360), (410, 360)], STEEL, 5) + D('M412,360 C412,310 688,310 688,360Z', '#dfe5ec', 5)
b += R(700, 380, 70, 20, '#3a3d4f', 8) + R(340, 380, 70, 20, '#3a3d4f', 8) + R(540, 288, 20, 28, '#8c93a6', 4) + R(528, 262, 44, 24, '#6d7388', 6)
b += T(190, 500, 'Steel tumbler', 's') + T(550, 500, 'Pressure cooker', 's')
put(U, 'spot.2', b + title('A tumbler and a pressure cooker'))

# ---- five kinds of paper with torn corners
U = 'sci.making-things.paper.L4'
def sheet(x, y, col, lines=None, dots=False):
    s = P([(x, y), (x + 100, y), (x + 120, y + 26), (x + 106, y + 44), (x + 124, y + 70), (x + 124, y + 220), (x, y + 220)], col, 4)
    if lines: s += ''.join(L([(x + 12, y + 50 + i * 24), (x + 100, y + 50 + i * 24)], lines, 3) for i in range(6))
    if dots: s += ''.join(C(x + 20 + (i % 4) * 28, y + 70 + (i // 4) * 40, 3, '#a0693a', 1) for i in range(12))
    return s
b = R(0, 430, 800, 170, '#c9a36a', 0, 0) + L([(0, 430), (800, 430)])
for i, (col, ln, dt) in enumerate((('#ffffff', None, False), ('#d9d6cc', '#a9a69c', False), ('#c9955a', None, True), ('#f4cbd6', None, False), ('#fbf2cf', '#e8c978', False))):
    b += sheet(34 + i * 148, 190, col, ln, dt)
b += T(400, 520, 'Five kinds of paper, each with a torn corner', 's')
put(U, 'setup.a1.0', b + title('Five papers on a table'))

# ---- masala dabba
U = 'sci.materials.sorting-materials.L4'
b = C(400, 315, 225, '#c9d2dc', 6) + C(400, 315, 207, '#e6ebf0', 4)
spice = ['#d1382a', '#f2b21c', '#8a5a2b', '#6b8e3a', '#e8782a', '#c9a35a']
for i in range(6):
    a = math.radians(i * 60 - 90); x, y = 400 + 125 * math.cos(a), 315 + 125 * math.sin(a)
    b += C(x, y, 60, '#b9c2cc', 4) + C(x, y, 49, spice[i], 3)
b += C(400, 315, 50, '#b9c2cc', 4) + C(400, 315, 40, '#d8a23a', 3)
b += D('M640,500 C690,480 720,510 700,540', 'none', 0)
b += T(400, 585, 'Seven small bowls of spices in a steel dabba', 's')
put(U, 'spot.8', b + title('A masala dabba from above'))

# ---- steel bars on a column
U = 'sci.materials.using-materials.L4'
b = R(0, 500, 800, 100, '#d9d4c0', 0, 0) + L([(0, 500), (800, 500)])
b += R(250, 400, 300, 100, '#b9b4a6', 5) + R(310, 270, 180, 130, '#c4bfb0', 5)
for x in (330, 370, 430, 470): b += L([(x, 450), (x, 130)], '#8c6a4a', 7) + L([(x, 450), (x, 130)], '#c9895a', 3)
for y in (160, 205, 250, 295): b += L([(322, y), (478, y)], '#6d7388', 5)
for y in (160, 205, 250): b += P([(322, y), (478, y), (478, y + 1), (322, y + 1)], 'none', 0)
b += T(620, 170, 'Steel bars', 's', 'start') + L([(615, 170), (480, 175)], INK, 3) + T(620, 330, 'Concrete column', 's', 'start') + L([(615, 330), (492, 340)], INK, 3)
b += T(400, 560, 'Bars standing up from the column', 's')
put(U, 'spot.1', b + title('A cage of steel bars'))

# ---- shuffled pile of cards
U = 'sci.motion.newtons-laws.L5'
import random as _r
rn = _r.Random(9)
b = ''
for i in range(20):
    x, y, a = 400 + rn.uniform(-80, 80), 310 + rn.uniform(-50, 50), rn.uniform(-35, 35)
    top = i == 19
    b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">' + R(-110, -75, 220, 150, '#fffdf5' if i % 2 else '#f6efd8', 10, 4)
    b += (L([(-80, -35), (80, -35)], '#b9c9e8', 4) + L([(-80, -5), (80, -5)], '#b9c9e8', 4) + L([(-80, 25), (30, 25)], '#b9c9e8', 4) + T(0, -50, 'Problem', 's')) if top else ''
    b += '</g>'
b += T(400, 540, 'Twenty cards, shuffled, problem side up', 's')
put(U, 'setup.g1.0', b + title('A pile of twenty cards'))

# ---- chair-swing ride
U = 'sci.motion.swings-and-pendulums.L4'
b = R(0, 500, 800, 100, '#d9d4c0', 0, 0) + L([(0, 500), (800, 500)])
b += R(380, 110, 40, 390, '#c9d2dc', 5) + R(340, 480, 120, 22, '#8c93a6', 5)
b += P([(220, 140), (580, 140), (520, 100), (280, 100)], '#e8593b', 5) + E(400, 140, 180, 22, '#f6c744', 5) + R(380, 78, 40, 24, '#8a4fb3', 4)
def swing(x0, x1, y1, col):
    return L([(x0, 150), (x1 - 20, y1 - 30)], INK, 3.5) + R(x1 - 24, y1, 48, 12, col, 3) + R(x1 - 24, y1 - 30, 8, 32, col, 3)
for xs, xe, ye, col in ((230, 120, 360, '#4aa3df'), (570, 680, 360, '#4aa3df'), (300, 235, 410, '#f6c744'), (500, 565, 410, '#f6c744')):
    b += swing(xs, xe, ye, col)
b += T(400, 560, 'Chairs on long chains swing out as the ride turns', 's')
put(U, 'spot.5', b + title('A chair-swing ride'))

# ---- air quality board
U = 'sci.health.exercise-and-rest.L4'
b = R(0, 520, 800, 80, '#d9d4c0', 0, 0) + L([(0, 520), (800, 520)])
b += R(150, 300, 18, 220, '#8c93a6', 4) + R(632, 300, 18, 220, '#8c93a6', 4) + R(90, 90, 620, 250, '#2b2d3a', 14)
b += T(250, 150, 'Air Quality Index', 't') + R(500, 108, 170, 66, '#1f2230', 8, 3) + T(585, 152, 'AQI', 't')
cols = [('#2f8f3a', 'Good'), ('#8cc63f', 'Satisfactory'), ('#f6e03a', 'Moderate'), ('#f28c28', 'Poor'), ('#e03a2a', 'Very poor'), ('#8a1a22', 'Severe')]
for i, (c, n) in enumerate(cols): b += R(120 + i * 93, 200, 93, 60, c, 0, 3)
for i, (c, n) in enumerate(cols): b += f'<text class="s" x="{120 + i * 93 + 46}" y="305" text-anchor="middle" style="font-size:15px;fill:#fff6e0;stroke:#2b2d3a;stroke-width:4px">{n}</text>'
b += T(400, 575, 'A roadside board with a number and a coloured band', 's')
put(U, 'spot.4', b + title('A roadside air quality board'))

# ---- ice cream cart
U = 'sci.food.food-safety.L3'
b = R(0, 500, 800, 100, '#d9d4c0', 0, 0) + L([(0, 500), (800, 500)])
b += L([(400, 330), (400, 130)], '#8c93a6', 8)
b += D('M180,150 C230,60 570,60 620,150Z', '#e8593b', 5)
b += R(215, 330, 370, 130, '#c9d2dc', 10) + R(205, 318, 390, 24, '#e6ebf0', 8) + L([(215, 390), (585, 390)], '#8c93a6', 3)
b += L([(585, 380), (680, 330)], '#a77d44', 8)
b += C(300, 470, 34, '#3a3d4f', 5) + C(300, 470, 10, STEEL, 3) + C(500, 470, 34, '#3a3d4f', 5) + C(500, 470, 10, STEEL, 3)
b += T(400, 365, 'Insulated box', 's') + T(400, 560, 'A small ice cream cart', 's')
put(U, 'spot.5', b + title('An ice cream cart'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

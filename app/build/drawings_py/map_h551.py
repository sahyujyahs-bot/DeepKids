"""Code-drawn 'Spot it around you' pictures and activity/project/challenge/game step pictures (batch h551), Science.
Everyday single objects, tools, set-ups, tables and plans in the flat house look. Example numbers and names on the
pictures are made up to show a layout (never real data).
python3 app/build/drawings_py/map_h551.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

W, CREAM, RED, ORG, YEL, GRN, BLU, PUR = '#ffffff', '#fff6e0', '#e8593b', '#f28c28', '#f6c744', '#5fae4a', '#4aa3df', '#8a4fb3'
STEEL, STEEL2, WOOD, WOOD2, PAPER, SKY = '#c9d1d8', '#e4e9ed', '#c99a62', '#a67a45', '#fffdf4', '#bfe3f5'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" style="stroke-width:{sw}" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="{f}" style="stroke-width:{sw}" {extra}/>'
def E(x, y, rx, ry, f, rot=0, sw=4, extra=''): return f'<ellipse class="o" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {x} {y})" style="stroke-width:{sw}" {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon class="o" points="{pts(ps)}" fill="{f}" style="stroke-width:{sw}" {extra}/>'
def PA(d, f='none', sw=4, extra=''): return f'<path class="o" d="{d}" fill="{f}" style="stroke-width:{sw}" {extra}/>'
def L(x1, y1, x2, y2, sw=4, col=INK, extra=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'
def AR(x1, y1, x2, y2, col=INK, sw=5):
    a = math.atan2(y2 - y1, x2 - x1); n = 15
    h = [(x2, y2), (x2 - n * math.cos(a - .5), y2 - n * math.sin(a - .5)), (x2 - n * math.cos(a + .5), y2 - n * math.sin(a + .5))]
    return L(x1, y1, x2 - n * .6 * math.cos(a), y2 - n * .6 * math.sin(a), sw, col) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return T(400, 42, s, 't')
def star(x, y, r1, r2, n, f):
    return P([(x + (r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / n - math.pi / 2), y + (r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / n - math.pi / 2)) for i in range(2 * n)], f)
def pent(x, y, r, f, rot=-90):
    return P([(x + r * math.cos(math.radians(rot + 72 * i)), y + r * math.sin(math.radians(rot + 72 * i))) for i in range(5)], f)

# ---------- acids-and-bases spot.5: bottle with a pH label ----------
b = R(40, 440, 720, 22, WOOD, 4) + R(40, 462, 720, 90, WOOD2, 0) + L(40, 462, 760, 462, 4)
body = 'M330,430 L330,200 C330,170 345,160 350,140 L350,100 L450,100 L450,140 C455,160 470,170 470,200 L470,430 Z'
b += PA(body, '#d7eefb') + PA('M332,430 L332,320 L468,320 L468,430 Z', '#9fd4f0', 0) + PA(body)
b += R(342, 60, 116, 44, BLU, 8) + L(354, 82, 446, 82, 3, '#2f7fb8')
b += R(335, 220, 130, 140, W, 6) + T(400, 270, 'pH', 't') + '<text class="t" x="400" y="330" text-anchor="middle" style="font-size:52px">7.4</text>'
b += T(400, 585, 'a pH number printed on the label (an example)', 's')
put('sci.chemistry.acids-and-bases.L4', 'spot.5', b + title('Water on a shop shelf'))

# ---------- reaction-energy a3.2: two magnets click ----------
def magnet(x, y, w, left_col, right_col, l1, l2):
    return R(x, y, w / 2, 70, left_col, 4) + R(x + w / 2, y, w / 2, 70, right_col, 4) + T(x + w / 4, y + 46, l1, 't') + T(x + 3 * w / 4, y + 46, l2, 't')
# right magnet drawn with S facing left so unlike poles meet
b = magnet(100, 265, 240, RED, BLU, 'N', 'S') + magnet(460, 265, 240, BLU, RED, 'S', 'N')
b += star(400, 300, 52, 26, 10, YEL) + T(400, 308, 'click', 't') + AR(60, 210, 120, 250, ORG) + AR(740, 210, 680, 250, ORG)
b += T(400, 470, 'unlike ends leap together', 's') + T(400, 510, 'N: north end   S: south end', 's')
put('sci.chemistry.reaction-energy.L5', 'setup.a3.2', b + title('Two magnets: click'))

# ---------- metals-and-colours a2.0: eight pentagons in two groups ----------
b = ''
for gx, name in ((210, 'group 1'), (590, 'group 2')):
    b += R(gx - 150, 160, 300, 300, '#fbf1d6', 14, 4, 'stroke-dasharray="12 8"')
    for i in range(4):
        px, py = gx - 65 + (i % 2) * 130, 245 + (i // 2) * 130
        b += pent(px, py, 52, PAPER, -90 + (i * 18))
    b += T(gx, 490, name, 's')
put('sci.chemistry.metals-and-colours.L5', 'setup.a2.0', b + title('Eight paper pentagons, two groups of four'))

# ---------- neighbourhood-and-help a2.0: address card ----------
b = R(100, 100, 600, 400, PAPER, 18, 5)
for i, lab in enumerate(['Door number', 'Street', 'Area', 'Town']):
    y = 170 + i * 62
    b += T(130, y - 6, lab, 's', 'start') + L(130, y + 8, 670, y + 8, 3)
b += T(130, 410, 'PIN code', 's', 'start')
for i in range(6): b += R(130 + i * 56, 425, 46, 52, W, 4, 3)
put('sci.community.neighbourhood-and-help.L2', 'setup.a2.0', b + title('My address card'))

# ---------- interdependence a5.2: plate with foods faded ----------
b = ''
_p0 = len(b)
b += C(400, 320, 235, STEEL2, 6) + C(400, 320, 190, STEEL, 3)
# rice mound
b += E(310, 400, 100, 70, W, 0) + ''.join(L(250 + 12 * i, 380 + (i * 7) % 40, 262 + 12 * i, 390 + (i * 7) % 40, 3, '#cfc9b6') for i in range(9))
# papad
b += C(500, 420, 64, '#efd9a0') + ''.join(C(480 + 16 * (i % 3), 405 + 16 * (i // 3), 3, '#c9a35c', 1.5) for i in range(7))
# curd bowl
b += C(470, 215, 58, STEEL2) + C(470, 215, 44, W) + T(470, 224, 'curd', 's')
# sambar bowl with drumstick
b += C(290, 220, 70, STEEL2) + C(290, 220, 54, '#e29a3c') + L(250, 250, 350, 190, 8, '#8a7a3a')
# faded: pumpkin cubes in sambar, mango slice, mustard seeds
fade = 'opacity=".28"'
b += f'<g {fade}>' + ''.join(R(262 + 24 * i, 200 + 14 * (i % 2), 20, 20, ORG, 3, 3) for i in range(3)) + '</g>'
b += f'<g {fade}>' + PA('M540,250 C590,230 640,270 610,320 C580,350 530,330 540,250Z', YEL) + '</g>'
b += f'<g {fade}>' + ''.join(C(350 + 16 * (i % 4), 150 + 12 * (i // 4), 5, '#3a2f2a', 2) for i in range(8)) + '</g>'
b = '<g transform="translate(150 25) scale(.92)">' + b + '</g>'
b += T(30, 130, 'Faded out:', 's', 'start') + T(30, 160, 'pumpkin, mango,', 's', 'start') + T(30, 190, 'mustard seeds', 's', 'start')
b += T(400, 580, 'what is left on the plate?', 's')
put('sci.ecology.interdependence.L5', 'setup.a5.2', b)

# ---------- populations a2.2: notebook rows ----------
b = R(70, 80, 660, 480, PAPER, 10, 5)
b += ''.join(C(70, 120 + i * 60, 9, CREAM, 3) for i in range(8))
rows = [('Rabbits', 'up', 'Bilbies', 'down'), ('Vultures', 'down', 'Street dogs', 'up')]
for i in range(6):
    y = 160 + i * 66
    b += L(110, y + 28, 700, y + 28, 2, '#b9c4d6')
    if i < len(rows):
        n1, d1, n2, d2 = rows[i]
        b += T(120, y + 14, n1, 's', 'start')
        b += AR(300, y + 22, 300, y - 10, GRN, 6) if d1 == 'up' else AR(300, y - 10, 300, y + 22, RED, 6)
        b += T(360, y + 14, n2, 's', 'start')
        b += AR(560, y + 22, 560, y - 10, GRN, 6) if d2 == 'up' else AR(560, y - 10, 560, y + 22, RED, 6)
    else:
        b += R(280, y - 16, 40, 42, 'none', 6, 2, 'stroke-dasharray="6 5"') + R(540, y - 16, 40, 42, 'none', 6, 2, 'stroke-dasharray="6 5"')
b += T(190, 126, 'one population', 's') + T(470, 126, 'the other population', 's')
put('sci.ecology.populations.L4', 'setup.a2.2', b + title('Six rows: two names, two arrows'))

# ---------- circuits spot.3: wall regulator and ceiling fan ----------
b = R(0, 0, 800, 70, '#e9e3d3', 0, 0) + L(0, 70, 800, 70, 4)
b += L(260, 70, 260, 170, 10, '#6b6f7c') + R(225, 164, 70, 40, '#9aa3b2', 12)
for s_ in (-1, 1):
    b += P([(260 + s_ * 36, 215), (260 + s_ * 215, 200), (260 + s_ * 215, 230), (260 + s_ * 36, 232)], '#d9c08f')
b += R(560, 230, 170, 270, '#ece4cf', 10) + R(590, 280, 110, 110, W, 14)
b += C(645, 335, 38, '#7f8794') + L(645, 335, 645, 305, 8, W)
for a in (-130, -90, -50, -10, 30):
    b += C(645 + 56 * math.cos(math.radians(a)), 335 + 56 * math.sin(math.radians(a)), 4, INK, 1)
b += T(645, 450, 'regulator knob', 's') + T(260, 290, 'ceiling fan, seen from the side', 's')
put('sci.electricity.circuits.L4', 'spot.3', b + title('A fan and its knob'))

# ---------- circuits ch1.2: plan with a dim and a bright loop ----------
def cell(x, y):
    return R(x - 22, y - 16, 44, 32, '#d9b84a', 4, 3) + R(x + 22, y - 8, 8, 16, STEEL, 2, 3)
def bulb(x, y, glow, rays):
    o = ''
    if rays:
        for k in range(10):
            a = k * math.pi / 5
            o += L(x + 28 * math.cos(a), y + 28 * math.sin(a), x + (28 + rays) * math.cos(a), y + (28 + rays) * math.sin(a), 4, ORG)
    return o + C(x, y, 24, glow, 4) + R(x - 12, y + 22, 24, 14, STEEL, 2, 3)
def loop(x0, y0, dim):
    w, h = 300, 150
    o = R(x0, y0, w, h, 'none', 10, 5, 'stroke-dasharray="0"')
    o = L(x0, y0, x0 + w, y0, 5) + L(x0, y0, x0, y0 + h, 5) + L(x0, y0 + h, x0 + w, y0 + h, 5) + L(x0 + w, y0, x0 + w, y0 + h, 5)
    o += cell(x0 + 70, y0) + cell(x0 + 150, y0)
    if dim:
        o += bulb(x0 + 80, y0 + h - 40, '#f0b56a', 8) + bulb(x0 + 220, y0 + h - 40, '#f0b56a', 8)
    else:
        o += bulb(x0 + 80, y0 + h - 40, '#fff08a', 24) + bulb(x0 + 220, y0 + h - 40, '#ece6d0', 0)
        o += L(x0 + 205, y0 + h - 14, x0 + 238, y0 + h - 14, 8, '#aab4be')
    return o
b = R(40, 80, 720, 480, PAPER, 10, 5) + loop(90, 150, True) + loop(90, 380, False).replace('', '')
b = R(40, 80, 720, 480, PAPER, 10, 5) + loop(250, 150, True) + loop(250, 390, False)
b += T(140, 230, 'dim', 't') + T(140, 470, 'bright', 't') + T(650, 470, 'foil flap', 's') + AR(615, 452, 540, 440, INK, 4)
put('sci.electricity.circuits.L4', 'setup.ch1.2', b + title('A plan: dim and bright'))

# ---------- current-and-resistance spot.5: two pencil lines ----------
b = R(60, 90, 680, 440, PAPER, 8, 5)
b += L(130, 240, 330, 240, 34, '#4a4a52') + L(130, 240, 330, 240, 26, '#6d6d78') + L(130, 440, 660, 440, 8, '#4a4a52') + L(130, 440, 660, 440, 4, '#6d6d78')
b += T(230, 300, 'short and thick', 's') + T(395, 490, 'long and thin', 's')
put('sci.electricity.current-and-resistance.L5', 'spot.5', b + title('Two lines drawn with a pencil'))

# ---------- static-and-charge ch1.1: comb 10 cm from detector ----------
b = L(40, 400, 760, 400, 5) + R(95, 270, 70, 130, STEEL2, 12, 4) + R(335, 270, 70, 130, STEEL2, 12, 4) + R(75, 244, 350, 26, '#e6c88a', 3, 4)
b += P([(250, 270), (264, 270), (276, 352), (262, 352)], '#d4dbe0', 3)
b += R(610, 300, 130, 24, '#2f6f9a', 4, 4) + ''.join(L(616 + k * 9, 324, 616 + k * 9, 350, 4, '#2f6f9a') for k in range(13))
b += L(262, 450, 610, 450, 4) + L(262, 436, 262, 464, 4) + L(610, 436, 610, 464, 4) + T(436, 440, '10 centimetres', 's')
b += T(250, 215, 'ruler across two tumblers', 's') + T(380, 500, 'the strip leans a little towards the comb', 's') + T(675, 285, 'rubbed comb', 's')
put('sci.electricity.static-and-charge.L5', 'setup.ch1.1', b + title('Comb 10 cm from the detector'))

# ---------- switches a2.0: box with two foil strips (seen from above) ----------
b = R(120, 140, 560, 330, '#c9a56c', 10, 5) + R(150, 170, 500, 270, '#f1e6c9', 6, 4)
for x in (480, 560):
    b += R(x, 110, 34, 390, '#eef2f5', 3, 4)
b += T(300, 310, 'empty end', 's') + T(520, 90, 'two foil strips, about 1 cm apart', 's') + T(400, 540, 'the strip ends stick out over the edge', 's')
put('sci.electricity.switches.L4', 'setup.a2.0', b)

# ---------- engines-and-fridges p1.0: table of ice times ----------
def table(x, y, w, heads, nrows, rh=56, first=None, hh=70, fs='s'):
    cw = w / len(heads); o = ''
    o += R(x, y, w, hh + rh * nrows, PAPER, 6, 5)
    o += R(x, y, w, hh, '#f6e3a6', 6, 5)
    for i, hd in enumerate(heads):
        for j, ln in enumerate(hd.split('|')): o += T(x + cw * (i + .5), y + hh / 2 + 7 - (len(hd.split('|')) - 1) * 12 + j * 24, ln, fs)
        if i: o += L(x + cw * i, y, x + cw * i, y + hh + rh * nrows, 3)
    for r in range(nrows):
        o += L(x, y + hh + rh * r, x + w, y + hh + rh * r, 3)
        if first: o += T(x + cw / 2, y + hh + rh * r + rh / 2 + 8, first[r], 's')
    return o
b = table(60, 90, 680, ['Ice time|(minutes)', 'Whole round|(minutes)', 'Lift', 'Lift for|each minute'], 6, 62, ['1', '2', '3', '4', '5', '6'])
put('sci.energy.engines-and-fridges.L5', 'setup.p1.0', b)

# ---------- habitats a1.1: five-row table ----------
b = table(50, 100, 700, ['Spot', 'Warm?', 'Bright?', 'Damp?', 'Who|is there?'], 5, 70, ['1', '2', '3', '4', '5'], 80)
b += T(400, 580, 'warm, cool or cold   |   bright, dim or dark   |   dry, damp or wet', 's')
put('sci.habitats.habitats.L4', 'setup.a1.1', b + title('A paper table for five small places'))

# ---------- heat spot.7: clinical thermometer and hot water bottle ----------
b = R(40, 130, 720, 370, '#c9d1d8', 24, 5) + R(70, 160, 660, 310, STEEL2, 18, 3)
b += R(100, 220, 330, 34, '#e8f3fa', 17, 4) + R(150, 232, 240, 10, '#d9e4ea', 4, 2) + R(150, 232, 110, 10, '#7f8794', 4, 0) + C(112, 237, 17, '#b9bec7', 4)
b += ''.join(L(200 + k * 16, 254, 200 + k * 16, 254 + (16 if k % 5 == 0 else 9), 3) for k in range(13))
bot = PA('M470,420 C440,360 460,290 510,280 L640,270 C700,270 720,330 700,400 C690,440 660,445 620,445 L510,445 C485,445 475,435 470,420Z', '#e8725f')
for k in range(5): bot += PA(f'M{505 + k * 36},{285 - k} C{490 + k * 36},{340} {490 + k * 36},{390} {505 + k * 36},{443}', 'none', 3, 'stroke-opacity=".5"')
bot += R(435, 320, 36, 40, '#f2b84a', 6, 4) + R(415, 330, 24, 20, '#f2b84a', 4, 4)
b += bot + T(265, 310, 'clinical thermometer', 's') + T(580, 540, 'rubber hot water bottle', 's')
put('sci.energy.heat.L4', 'spot.7', b + title('Two things on a tray'))

# ---------- laws-of-energy a1.1: a drop of dark colour into still water ----------
b = PA('M270,200 L300,520 C302,535 315,540 330,540 L470,540 C485,540 498,535 500,520 L530,200', 'none', 5)
b = PA('M285,260 L300,520 C302,535 315,540 330,540 L470,540 C485,540 498,535 500,520 L515,260 Z', '#d7eefb', 0) + PA('M270,200 L300,520 C302,535 315,540 330,540 L470,540 C485,540 498,535 500,520 L530,200', 'none', 5)
b += E(400, 260, 115, 14, '#c3e4f6', 0, 3) + PA('M385,130 C385,150 372,160 372,172 C372,186 384,194 400,194 C416,194 428,186 428,172 C428,160 415,150 415,130 Z', '#3b2a5a', 4).replace('M385,130 C385,150 372,160 372,172 C372,186 384,194 400,194 C416,194 428,186 428,172 C428,160 415,150 415,130 Z', 'M400,100 C400,130 378,150 378,172 C378,188 388,198 400,198 C412,198 422,188 422,172 C422,150 400,130 400,100 Z')
b += T(400, 580, 'a tumbler of still water', 's') + T(560, 160, 'a drop of dark colour', 's', 'start')
put('sci.energy.laws-of-energy.L5', 'setup.a1.1', b + title('One drop, still water'))

# ---------- sources-and-saving spot.0: TV on standby in a dark room ----------
b = R(0, 0, 800, 600, '#232a4a', 0, 0) + R(0, 430, 800, 170, '#2f3760', 0, 0) + L(0, 430, 800, 430, 4)
b += R(180, 150, 440, 250, '#10131f', 12, 5) + R(190, 160, 420, 230, '#171b2c', 6, 2) + R(340, 400, 120, 20, '#10131f', 4, 4)
b += f'<circle cx="585" cy="378" r="22" fill="{RED}" fill-opacity=".25"/>' + C(585, 378, 7, RED, 2)
b += '<text x="585" y="450" text-anchor="middle" style="font:600 21px sans-serif;fill:#fff6e0">standby light</text>'
put('sci.energy.sources-and-saving.L4', 'spot.0', b)

# ---------- sources-and-saving a2.1: stored and flowing piles ----------
b = ''
for cx, name, cols in ((200, 'stored', 0), (600, 'flowing', 1)):
    for i in range(7):
        b += R(cx - 70 + (i * 13) % 26 - 10, 400 - i * 24, 140, 30, PAPER, 4, 3) + L(cx - 55 + (i * 13) % 26 - 10, 415 - i * 24, cx + 30 + (i * 13) % 26 - 10, 415 - i * 24, 2, '#b9c4d6')
    b += T(cx, 470, name, 't')
b += AR(80, 140, 150, 220, ORG, 6) + R(40, 100, 90, 36, PAPER, 4, 3, 'transform="rotate(-8 85 118)"') + AR(720, 140, 650, 220, ORG, 6) + R(680, 100, 90, 36, PAPER, 4, 3, 'transform="rotate(8 725 118)"')
b += T(400, 560, 'each slip is one energy source', 's')
put('sci.energy.sources-and-saving.L5', 'setup.a2.1', b + title('Two piles of slips'))

# ---------- transfers c1.1: top on a steel plate beside a phone stopwatch ----------
b = E(280, 470, 200, 34, STEEL, 0, 4) + R(80, 440, 400, 30, STEEL2, 6, 4) + E(280, 440, 200, 34, STEEL2, 0, 4)
b += L(280, 438, 280, 330, 6, '#c99a62') + E(280, 400, 90, 18, '#e8c88f', 0, 4) + L(280, 400, 280, 440, 6, '#c99a62')
b += PA('M170,380 C140,360 150,330 190,320', 'none', 4) + PA('M390,380 C420,360 410,330 370,320', 'none', 4) + T(280, 310, 'top spinning', 's')
b += R(540, 140, 190, 340, '#2f3442', 26, 5) + R(556, 175, 158, 270, W, 8, 3) + C(635, 300, 62, PAPER, 4)
b += ''.join(L(635 + 54 * math.cos(math.radians(a)), 300 + 54 * math.sin(math.radians(a)), 635 + 62 * math.cos(math.radians(a)), 300 + 62 * math.sin(math.radians(a)), 3) for a in range(0, 360, 30))
b += L(635, 300, 635, 255, 4) + L(635, 300, 665, 315, 4) + C(635, 300, 5, INK, 1) + T(635, 218, 'stopwatch', 's') + T(635, 425, 'start / stop', 's')
b += T(280, 540, 'steel plate', 's')
put('sci.energy.transfers.L4', 'setup.c1.1', b + title('Time the spin'))

# ---------- using-the-sun p1.1: box B cover off, box A cover on ----------
def sunbox(x, covered, name):
    o = P([(x, 300), (x + 300, 300), (x + 300, 440), (x, 440)], '#c99a62') + P([(x, 300), (x + 300, 300), (x + 330, 250), (x + 30, 250)], '#222233', 4)
    o += P([(x + 300, 300), (x + 330, 250), (x + 330, 390), (x + 300, 440)], '#a67a45')
    o += E(x + 150, 275, 40, 12, '#555570', 0, 3)
    o += P([(x + 260, 255), (x + 330, 140), (x + 330, 250)], '#e4e9ed', 4)
    if covered: o += P([(x + 6, 296), (x + 294, 296), (x + 324, 252), (x + 36, 252)], '#bfe3f5', 4, 'fill-opacity=".6"') + L(x + 60, 290, x + 100, 258, 4, W)
    return o + T(x + 150, 490, name, 't')
b = sunbox(30, True, 'box A: cover on') + sunbox(440, False, 'box B: cover off')
b = b.replace('', '')
put('sci.energy.using-the-sun.L3', 'setup.p1.1', b + title('Box A and box B'))

# ---------- work-and-power a2.0: ruler against one step ----------
b = P([(40, 560), (40, 500), (230, 500), (230, 400), (430, 400), (430, 300), (760, 300), (760, 560)], '#d9d2c0', 5)
b += L(230, 500, 230, 400, 5) + L(430, 400, 430, 300, 5)
b += R(262, 340, 44, 160, '#f6e3a6', 3, 4) + ''.join(L(262, 342 + k * 10, 262 + (26 if k % 5 == 0 else 15), 342 + k * 10, 2.5) for k in range(0, 16))
b += L(370, 400, 370, 500, 3) + L(358, 400, 382, 400, 3) + L(358, 500, 382, 500, 3)
b += T(540, 200, 'height of one step', 's') + AR(500, 220, 390, 440, INK, 4)
put('sci.energy.work-and-power.L5', 'setup.a2.0', b + title('Measure one step'))

# ---------- fans: from below (flight L3 spot.4) and from the side (how-toys-work L4 spot.0) ----------
b = ''
for k in range(3):
    a = k * 120 - 90
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    nx, ny = -sa, ca
    pts_ = [(400 + 50 * ca + 30 * nx, 310 + 50 * sa + 30 * ny), (400 + 230 * ca + 40 * nx, 310 + 230 * sa + 40 * ny), (400 + 230 * ca - 40 * nx, 310 + 230 * sa - 40 * ny), (400 + 50 * ca - 30 * nx, 310 + 50 * sa - 30 * ny)]
    b += P(pts_, '#d9c08f') + P([pts_[0], pts_[1], (400 + 230 * ca + 40 * nx * -0.0 + 0, 310 + 230 * sa), (400 + 50 * ca, 310 + 50 * sa)], '#b89a62', 3)
b += C(400, 310, 52, '#9aa3b2', 5) + C(400, 310, 18, '#6b6f7c', 3)
b += PA('M610,220 C650,270 650,350 610,400', 'none', 5) + P([(610, 410), (596, 380), (632, 384)], INK, 3)
b += T(400, 570, 'one half of each blade is shaded: the blade is tilted', 's')
put('sci.forces.flight.L3', 'spot.4', b + title('Looking up at a fan'))

b = R(0, 0, 800, 80, '#e9e3d3', 0, 0) + L(0, 80, 800, 80, 4) + L(400, 80, 400, 200, 12, '#6b6f7c') + R(360, 195, 80, 50, '#9aa3b2', 14)
b += P([(445, 240), (700, 196), (700, 226), (445, 264)], '#d9c08f') + P([(355, 240), (100, 284), (100, 314), (355, 264)], '#d9c08f')
# tilt: angle marker between the blade and the flat dotted line
b += L(445, 252, 740, 252, 3, INK, 'stroke-dasharray="10 8"')
b += T(700, 310, 'the tilt', 's') + AR(690, 292, 660, 226, INK, 4) + T(400, 400, 'The blade is tilted a little, like a slanting plank.', 's') + T(400, 440, 'Turning, it pushes air down.', 's')
put('sci.forces.how-toys-work.L4', 'spot.0', b + title('A ceiling fan from the side'))

# ---------- balanced-forces spot.4: tent ----------
b = R(0, 470, 800, 130, '#bfd99a', 0, 0) + L(0, 470, 800, 470, 4)
b += P([(400, 150), (190, 470), (610, 470)], '#e8b45a', 5) + L(400, 150, 400, 470, 8, '#8a5a2b')
b += L(400, 150, 90, 470, 4) + L(400, 150, 710, 470, 4)
b += P([(80, 470), (100, 470), (110, 500), (90, 520)], '#8a8f98', 3) + P([(700, 470), (720, 470), (710, 520), (690, 500)], '#8a8f98', 3)
b += AR(262, 295, 150, 420, RED, 7) + AR(538, 295, 650, 420, RED, 7) + T(125, 330, 'rope pulls', 's') + T(675, 330, 'rope pulls', 's')
b += AR(400, 330, 400, 230, BLU, 8) + T(400, 115, 'pole pushes up on the cloth', 's')
put('sci.forces.balanced-forces.L5', 'spot.4', b + title('A tent held by pulls and a push'))

# ---------- friction spot.0: old stone steps with a worn dip ----------
b = ''
for k in range(3):
    x, y = 90 + k * 200, 200 + k * 110
    b += P([(x, y), (x + 200, y), (x + 200, y + 110), (x, y + 110)], '#cfc7b6', 4)
    b += PA(f'M{x},{y} C{x + 50},{y} {x + 70},{y + 20} {x + 100},{y + 20} C{x + 130},{y + 20} {x + 150},{y} {x + 200},{y}', 'none', 5)
    b += PA(f'M{x + 40},{y + 6} C{x + 70},{y + 20} {x + 130},{y + 20} {x + 160},{y + 6} L{x + 160},{y - 2} L{x + 40},{y - 2} Z', '#e3dccb', 0)
b = R(0, 0, 0, 0, 'none', 0, 0)
x0 = 60
for k in range(3):
    x, y = x0 + k * 210, 220 + k * 100
    b += P([(x, y), (x + 220, y), (x + 220, 580), (x, 580)], '#cfc7b6', 4)
    b += PA(f'M{x},{y} L{x + 40},{y} C{x + 80},{y + 6} {x + 90},{y + 24} {x + 110},{y + 24} C{x + 130},{y + 24} {x + 140},{y + 6} {x + 180},{y} L{x + 220},{y}', 'none', 5)
    b += PA(f'M{x + 40},{y} C{x + 80},{y + 6} {x + 90},{y + 24} {x + 110},{y + 24} C{x + 130},{y + 24} {x + 140},{y + 6} {x + 180},{y} Z', '#ece6d6', 0)
b += T(280, 150, 'the middle of each step is worn down smooth', 's') + AR(280, 170, 170, 240, INK, 4)
put('sci.forces.friction.L5', 'spot.0', b + title('Old stone steps, side view'))

# ---------- simple-machines ch2.1: cardboard handle taped round a lid ----------
b = R(250, 380, 300, 170, '#d7eefb', 18, 5) + R(240, 330, 320, 60, STEEL, 10, 5) + R(180, 305, 440, 36, '#c99a62', 4, 5)
b += R(300, 318, 30, 54, '#e8e2d0', 3, 3) + R(470, 318, 30, 54, '#e8e2d0', 3, 3) + T(400, 280, 'cardboard strip, long handle', 's') + T(400, 590, 'tape holds it round the lid', 's')
b += T(180, 470, 'jar', 's')
put('sci.forces.simple-machines.L5', 'setup.ch2.1', b + title('A long handle on a lid'))

# ---------- medicine-of-tomorrow a3.0: fast ... slow strip ----------
b = R(40, 230, 720, 140, PAPER, 8, 5) + T(110, 320, 'fast', 't') + T(690, 320, 'slow', 't') + AR(190, 300, 600, 300, INK, 6)
b += T(400, 460, 'a paper strip about 60 cm long', 's') + T(400, 200, 'how quickly a part of the body is replaced', 's')
put('sci.frontiers.medicine-of-tomorrow.L4', 'setup.a3.0', b + title('The strip'))

# ---------- dna-and-rna spot.4: two-lane road ----------
b = R(0, 150, 800, 300, '#6b6f7c', 0, 0) + L(0, 150, 800, 150, 5) + L(0, 450, 800, 450, 5) + L(0, 300, 800, 300, 6, YEL, 'stroke-dasharray="40 26"')
b += AR(120, 225, 650, 225, W, 10) + AR(680, 375, 150, 375, W, 10) + T(250, 110, 'one lane: traffic goes this way', 's') + T(560, 510, 'the other lane: the other way', 's')
put('sci.genetics.dna-and-rna.L5', 'spot.4', b)

# ---------- reading-genomes spot.0 / spot.1 ----------
b = R(250, 60, 300, 490, '#2f3442', 36, 5) + R(270, 110, 260, 390, '#1d2230', 10, 3)
for (x, y, r) in ((360, 220, 38), (440, 330, 30), (340, 400, 26)):
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r - k * 6}" ry="{(r - k * 6) * 1.25:.0f}" fill="none" stroke="#8d96ad" stroke-width="2.5" stroke-opacity=".55" transform="rotate(-20 {x} {y})"/>' for k in range(5))
b += P([(280, 120), (420, 120), (330, 490), (280, 490)], '#fff6e0', 0, 'fill-opacity=".12"')
b += T(400, 585, 'smudged fingerprints show in the light', 's') + R(370, 72, 60, 8, '#555a6b', 4, 2)
put('sci.genetics.reading-genomes.L4', 'spot.0', b)

b = R(110, 150, 400, 360, '#f2b84a', 14, 5) + R(130, 170, 360, 320, '#f8d27a', 8, 3)
b += R(200, 290, 220, 120, W, 6, 3)
x = 215; k = 0
while x < 405:
    wd = (3, 6, 4, 8, 3, 5)[k % 6]; b += f'<rect x="{x}" y="305" width="{wd}" height="90" fill="{INK}"/>'; x += wd + 5; k += 1
b += P([(110, 150), (210, 110), (410, 110), (510, 150)], '#e7a53a', 4)
b += f'<circle class="o" cx="580" cy="300" r="82" fill="#d7eefb" fill-opacity=".45" style="stroke-width:14;stroke:#8a8f98"/>' + L(640, 360, 730, 450, 22, '#6b4a2b')
b += T(310, 570, 'the back of a packet, with a barcode', 's')
put('sci.genetics.reading-genomes.L4', 'spot.1', b + title('A barcode under a lens'))

# ---------- weight-and-mass g2.2: three cards turned over, and a score sheet ----------
b = ''
for i, (nm, v) in enumerate((('Moon', '1.6'), ('Mars', '3.7'), ('Venus', '8.9'))):
    x = 25 + i * 148; y = 130 + i * 14
    b += R(x, y, 135, 190, '#f6e3a6', 10, 4) + T(x + 67, y + 60, v, 't') + T(x + 67, y + 95, 'newtons', 's') + T(x + 67, y + 120, 'for each kg', 's') + T(x + 67, y + 165, nm, 's')
b += table(470, 110, 290, ['Round', 'My order', 'Points'], 4, 64, ['1', '2', '3', '4'], 56, 's').replace('', '')
b += T(240, 400, 'cards turned over: the numbers show', 's') + T(240, 440, 'which world pulls hardest', 's') + T(615, 470, 'score sheet', 's')
put('sci.gravity.weight-and-mass.L5', 'setup.g2.2', b + title('Turn the cards over'))

# ---------- gene-editing g1.2: guide slid along a row ----------
row = 'GCATCGGCAG'
b = ''
for i, ch in enumerate(row):
    hit = i in (2, 3)
    b += R(60 + i * 68, 200, 62, 62, '#f2b8b0' if hit else PAPER, 6, 4) + T(91 + i * 68, 244, ch, 't')
    if hit: b += L(66 + i * 68, 206, 116 + i * 68, 256, 4, RED, 'stroke-opacity=".55"') + L(116 + i * 68, 206, 66 + i * 68, 256, 4, RED, 'stroke-opacity=".55"')
b += R(60 + 2 * 68, 310, 130, 62, '#bfe3f5', 6, 4) + T(91 + 2 * 68, 354, 'A', 't') + T(159 + 2 * 68, 354, 'T', 't')

b += L(578, 338, 594, 356, 8, '#3f8a3a') + L(594, 356, 626, 318, 8, '#3f8a3a') + AR(192, 300, 192, 275, INK, 5).replace('', '') + T(630, 352, 'guide: A T', 's', 'start')
b += T(400, 460, 'the guide matches exactly one place, so those', 's') + T(400, 495, 'two squares are crossed out', 's')
put('sci.frontiers.gene-editing.L4', 'setup.g1.2', b + title('Slide the guide along the row'))

# ---------- molecules-of-life a1.3: DNA strip and a new chain of four ----------
cols = [RED, BLU, GRN, YEL]; seq = [0, 1, 2, 3, 3, 2, 1, 0, 2, 2, 0, 1]
b = ''
for i, c in enumerate(seq): b += C(100 + i * 54, 200, 22, cols[c], 4)
for g in range(4):
    x0, x1 = 100 + g * 162 - 24, 100 + g * 162 + 108 + 24
    b += PA(f'M{x0},235 L{x0},248 L{x1},248 L{x1},235', 'none', 4)
    b += AR((x0 + x1) / 2, 252, (x0 + x1) / 2, 320, INK, 4)
newc = ['#8a4fb3', '#f28c28', '#2fb5a8', '#e86a9a']
for g in range(4): b += C(100 + g * 162 + 54, 350, 26, newc[g], 4)
b += L(150, 350, 600, 350, 3, INK, 'stroke-opacity=".0"')
b += T(400, 145, 'DNA strip: 12 beads', 's') + T(400, 440, 'new chain: one bead for each group of three', 's')
put('sci.life-chemistry.molecules-of-life.L5', 'setup.a1.3', b + title('Read three at a time'))

# ---------- diseases-of-modern-living a3.2: clock and a sticky note ----------
b = C(260, 320, 190, PAPER, 5)
cols = [('#5b6bc4', 0, 8), ('#f6c744', 8, 15), ('#5fae4a', 15, 20), ('#e8593b', 20, 24)]
for c, a0, a1 in cols:
    t0, t1 = math.radians(a0 * 15 - 90), math.radians(a1 * 15 - 90)
    b += PA(f'M260,320 L{260 + 190 * math.cos(t0):.1f},{320 + 190 * math.sin(t0):.1f} A190,190 0 0 1 {260 + 190 * math.cos(t1):.1f},{320 + 190 * math.sin(t1):.1f} Z', c, 3, 'fill-opacity=".7"')
b += C(260, 320, 190, 'none', 5)
for h in range(24): b += L(260 + 190 * math.cos(math.radians(h * 15 - 90)), 320 + 190 * math.sin(math.radians(h * 15 - 90)), 260 + 168 * math.cos(math.radians(h * 15 - 90)), 320 + 168 * math.sin(math.radians(h * 15 - 90)), 3)
b += T(260, 120, '12', 't')
b += P([(500, 200), (720, 190), (730, 380), (510, 390)], '#fff08a', 4) + T(615, 250, 'One change:', 's') + T(615, 290, 'walk after', 's') + T(615, 320, 'dinner', 's')
b += T(615, 430, 'a sticky note', 's') + T(260, 560, 'a 24-hour clock in four colours', 's')
put('sci.health.diseases-of-modern-living.L5', 'setup.a3.2', b + title('One small change'))

# ---------- how-diseases-spread a3.2: five rows of boxes ----------
import random
rn = random.Random(11); pal = [RED, BLU, GRN, YEL]
rows = [[rn.choice(pal) for _ in range(12)]]
for n in (1, 2, 3, 4):
    r = list(rows[-1]); idx = [i for i in range(12) if r[i] == rows[0][i]]
    for k in rn.sample(idx, 1): r[k] = rn.choice([c for c in pal if c != r[k]])
    rows.append(r)
b = ''
for j, r in enumerate(rows):
    y = 110 + j * 80
    b += T(70, y + 36, f'{j}', 's')
    for i, c in enumerate(r):
        b += R(100 + i * 54, y, 48, 48, c, 4, 3)
        if c != rows[0][i]: b += C(124 + i * 54, y + 24, 30, 'none', 4, 'stroke="#1f2440"')
b += T(400, 540, 'row 0 is the original; a circle marks a box that is different from it', 's') + T(400, 575, 'each copy keeps the earlier changes and adds more', 's')
put('sci.health.how-diseases-spread.L5', 'setup.a3.2', b + title('Copy of a copy'))

# ---------- how-diseases-spread spot.2: room with two open windows ----------
b = R(120, 120, 560, 360, '#f3ebd6', 6, 8)
b += R(114, 200, 14, 120, SKY, 0, 4) + R(672, 280, 14, 120, SKY, 0, 4) + R(114, 200, 14, 120, SKY, 0, 4)
b = R(120, 130, 560, 340, '#f3ebd6', 0, 8) + R(112, 200, 16, 130, SKY, 0, 4) + R(672, 270, 16, 130, SKY, 0, 4)
b += AR(40, 265, 200, 265, BLU, 7) + AR(240, 265, 560, 335, BLU, 7) + AR(560, 335, 760, 335, BLU, 7)
b += T(220, 190, 'open window', 's') + T(580, 440, 'open window', 's') + T(400, 540, 'fresh air comes in at one window and leaves by the other', 's')
b += R(300, 150, 120, 70, '#c99a62', 6, 4) + T(360, 195, 'table', 's')
put('sci.health.how-diseases-spread.L2', 'spot.2', b + title('Room seen from above'))

# ---------- safe-touch spot.3: poster 1098 on a platform wall ----------
b = R(0, 0, 800, 520, '#d98c7a', 0, 0) + ''.join(L(0, y, 800, y, 2, '#b5604f') for y in range(40, 520, 40))
b += ''.join(L(x + (0 if (y // 40) % 2 == 0 else 40), y, x + (0 if (y // 40) % 2 == 0 else 40), y + 40, 2, '#b5604f') for y in range(0, 520, 40) for x in range(0, 800, 80))
b += R(0, 520, 800, 80, '#8a8f98', 0, 0) + L(0, 520, 800, 520, 5) + R(0, 560, 800, 14, YEL, 0, 0)
b += R(230, 90, 340, 380, '#fff6e0', 8, 5) + R(230, 90, 340, 80, '#4aa3df', 8, 5) + T(400, 145, 'CHILDLINE', 't')
b += '<text class="t" x="400" y="320" text-anchor="middle" style="font-size:120px;stroke-width:12px">1098</text>' + T(400, 395, 'free call', 't') + T(400, 585, 'a poster on a railway platform wall', 's')
put('sci.health.safe-touch.L1', 'spot.3', b)

# ---------- noodle packet back ----------
b = P([(170, 100), (630, 100), (650, 160), (630, 520), (170, 520), (150, 160)], '#f2b84a', 5) + R(200, 200, 400, 290, PAPER, 8, 4)
b += T(400, 170, 'How to cook', 't')
for i, tx in enumerate(['Boil water in a pan.', 'Put the noodles in.', 'Cook for 2 minutes.', 'Stir in the masala.']):
    b += C(236, 258 + i * 62, 18, ORG, 3) + T(236, 266 + i * 62, str(i + 1), 's') + T(270, 266 + i * 62, tx, 's', 'start')
b += T(400, 570, 'numbered steps on the back of a packet', 's')
put('sci.how-we-know.stories-of-discovery.L4', 'spot.3', b)

# ---------- masala dabba, seen from above ----------
b = C(400, 320, 250, STEEL, 6) + C(400, 320, 228, STEEL2, 3)
sp = ['#d94a2b', '#f2b84a', '#8a5a2b', '#5fae4a', '#e8a53a', '#a63b2a', '#3a2f2a']
pos = [(400, 320)] + [(400 + 148 * math.cos(math.radians(a)), 320 + 148 * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
for (x, y), c in zip(pos, sp):
    b += C(x, y, 62, STEEL, 4) + C(x, y, 50, c, 3) + E(x - 14, y - 16, 16, 8, W, -30, 0, 'fill-opacity=".3"')
b += T(400, 585, 'a round steel box with seven small bowls of spices', 's')
put('sci.food.where-food-comes-from.L3', 'spot.0', b)

# ---------- lotus stem slices on a plate ----------
b = C(400, 310, 250, STEEL2, 6) + C(400, 310, 210, W, 3)
for (x, y) in ((310, 230), (490, 230), (400, 330), (300, 410), (500, 410)):
    b += C(x, y, 62, '#e8b866', 4)
    b += C(x, y, 15, '#7a4a1c', 2) + ''.join(C(x + 36 * math.cos(math.radians(a)), y + 36 * math.sin(math.radians(a)), 9, '#7a4a1c', 2) for a in range(0, 360, 45))
b += T(400, 585, 'fried lotus stem: each slice has a ring of holes', 's')
put('sci.habitats.water-habitats.L3', 'spot.1', b)

# ---------- natural-selection: graph (p1.2) and paper moth (ch1.0) ----------
b = L(120, 120, 120, 470, 5) + L(120, 470, 700, 470, 5)
for k, (nm, c, v) in enumerate((('grey', '#8a93a6', 14), ('checker', '#5a6478', 9), ('dark', '#2f3442', 5), ('red-brown', '#b4573a', 3), ('white', '#f1f1f1', 6))):
    h = v * 22; x = 150 + k * 110
    b += R(x, 470 - h, 80, h, c, 3, 4) + T(x + 40, 505, nm, 's')
b += T(60, 300, 'how many', 's', 'middle').replace('<text', '<text transform="rotate(-90 60 300)"') + T(410, 555, 'colour of pigeon', 's') + T(560, 140, 'an example', 's')
put('sci.evolution.natural-selection.L4', 'setup.p1.2', b + title('A bar graph of pigeon colours'))

b = R(40, 80, 720, 480, '#e8a07a', 0, 0)
for gx in range(0, 8):
    for gy in range(0, 5):
        x, y = 80 + gx * 90, 120 + gy * 90
        b += C(x, y, 22, '#3f8a8a', 3) + C(x, y, 9, '#f2c96a', 2) + E(x + 45, y + 45, 12, 22, '#b4573a', 30, 3)
moth = P([(400, 290), (330, 220), (270, 260), (300, 330)], W, 4) + P([(400, 290), (470, 220), (530, 260), (500, 330)], W, 4) + P([(400, 300), (350, 400), (400, 380)], W, 4) + P([(400, 300), (450, 400), (400, 380)], W, 4) + E(400, 320, 14, 60, W, 0, 4) + L(395, 262, 360, 210, 4) + L(405, 262, 440, 210, 4)
b += moth + T(400, 590, 'a plain white paper moth on printed cloth', 's')
put('sci.evolution.natural-selection.L4', 'setup.ch1.0', b)

# ---------- light.how-we-see spot.7: orange Moon over the sea ----------
b = R(0, 0, 800, 600, '#3a3f6e', 0, 0) + R(0, 330, 800, 270, '#2a3560', 0, 0)
b += C(400, 330, 150, '#f28c28', 5) + R(0, 330, 800, 270, '#2a3560', 0, 0) + L(0, 330, 800, 330, 4)
b += ''.join(L(400 - 90 + k * 12, 345 + k * 22, 400 + 90 - k * 12, 345 + k * 22, 6, '#f2a23a') for k in range(0, 9))
def boat(x, y, sc=1):
    return f'<g transform="translate({x} {y}) scale({sc})">' + P([(-60, 0), (60, 0), (40, 24), (-40, 24)], '#171b2c', 4) + L(0, 0, 0, -70, 5, '#171b2c') + P([(4, -66), (4, -10), (46, -10)], '#171b2c', 3) + '</g>'
b += boat(210, 420, 1.1) + boat(590, 400, .9) + boat(470, 470, .8)
put('sci.light.how-we-see.L4', 'spot.7', b)

# ---------- fair-tests spot.2: winged fruit spinning down ----------
b = R(0, 0, 800, 600, SKY, 0, 0) + P([(0, 40), (330, 40), (400, 110), (0, 90)], '#7a5a3a', 4) if False else R(0, 0, 800, 600, SKY, 0, 0)
b += PA('M0,70 L360,70 C380,70 390,86 380,100 L0,110 Z', '#7a5a3a', 4) + L(300, 100, 330, 130, 5, '#7a5a3a')
def samara(x, y, rot, sc=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">' + E(0, 0, 16, 18, '#a67a45', 0, 4) + PA('M8,-10 C60,-60 150,-50 170,-20 C150,10 60,20 12,8 Z', '#d9c08f', 4) + L(30, -6, 130, -22, 2, '#a67a45') + '</g>'
b += samara(330, 150, 20, .7) + samara(500, 330, 200, 1.4)
b += PA('M560,230 C640,260 660,340 600,400', 'none', 5, 'stroke-dasharray="10 8"') + T(600, 470, 'spinning as it falls', 's') + T(330, 60, 'a branch', 's')
put('sci.how-we-know.fair-tests.L4', 'spot.2', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

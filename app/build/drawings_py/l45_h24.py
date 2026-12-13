"""Code-drawn diagrams for Science units: teeth L4, circuits L4, human origins L4, forces and fields L4.
python3 app/build/drawings_py/l45_h24.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
TOOTH = '#fffdf2'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sc(body, x, y, s=1, rot=0): return g(body, x, y, s, rot)
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def hand(x, y, s=1, rot=0):
    return g(path('M-30,-20 L30,-20 Q40,-20 40,-8 L40,30 Q40,60 0,64 Q-40,60 -40,30 L-40,-8 Q-40,-20 -30,-20Z', '#f0b896') + path('M-30,-20 L-30,-52 Q-30,-62 -20,-62 Q-10,-62 -10,-52 L-10,-20 M-10,-20 L-10,-60 Q-10,-70 0,-70 Q10,-70 10,-60 L10,-20 M10,-20 L10,-56 Q10,-66 20,-66 Q30,-66 30,-56 L30,-20', '#f0b896'), x, y, s, rot)
def label(x, y, s, tx, ty, anchor='middle'): return T(tx, ty, s, 's', anchor) + thin(tx, ty + 8 if ty < y else ty - 24, x, y)
def bulb(x, y, s=1, lit=True, dim=False):
    col = '#ffe066' if lit and not dim else '#fff0b0' if dim else '#d6dbe3'
    rays = ''
    if lit:
        n = 8 if not dim else 4
        rays = ''.join(thin(x + math.cos(a) * 52 * s, y - 20 * s + math.sin(a) * 52 * s, x + math.cos(a) * 70 * s, y - 20 * s + math.sin(a) * 70 * s, '#f2a516', 4) for a in [k * 2 * math.pi / n for k in range(n)])
    return rays + sc(path('M-14,24 Q-44,-4 -40,-24 A40,40 0 1 1 40,-24 Q44,-4 14,24Z', col) + rect(-16, 24, 32, 22, '#9aa0ab', 4) + path('M-10,24 L-10,-6 Q0,-16 10,-6 L10,24', 'none', 3), x, y, s)
def cell(x, y, s=1, rot=0, plus=True):
    return sc(rect(-60, -26, 120, 52, '#f6c744', 6) + rect(60, -12, 14, 24, '#c9ced8', 3) + rect(-60, -26, 36, 52, '#8f8f98', 6) + (T(-42, 8, '–', 't') if True else '') + T(44, 8, '+', 't'), x, y, s, rot)
def batt(x, y, s=1): return cell(x, y, s)
def wire(pts, col='#c8623b', w=7): return tube(' '.join(('M' if i == 0 else 'L') + f'{x},{y}' for i, (x, y) in enumerate(pts)), w, col)
def sw(x, y, on=True):
    return dot(x - 40, y, 7, '#555') + dot(x + 40, y, 7, '#555') + (thin(x - 40, y, x + 36, y - 4, INK, 8) if on else thin(x - 40, y, x + 30, y - 40, INK, 8))
def bgbox(x, y, w, h, f='#fff', r=14): return rect(x, y, w, h, f, r)

U2 = 'sci.electricity.circuits.L4'
def torch_body():
    return path('M-30,-150 L30,-150 L44,-90 L-44,-90Z', '#8f8f98') + rect(-34, -90, 68, 200, '#e8593b', 10) + rect(-34, 110, 68, 22, '#555', 6)
def torch(on):
    b = ''
    if on: b += poly([(-34, -150), (34, -150), (110, -290), (-110, -290)], '#ffe066').replace('class="o"', 'style="stroke:none;fill-opacity:.7"')
    return b + torch_body() + rect(-9, -40, 18, 40, '#c9ced8', 4) + (rect(-9, -36, 18, 16, '#4aa3df', 3) if False else '')
put(U2, 'term.7', title('Torch: off and on') + sc(torch(False), 200, 400) + sc(torch(True), 600, 400) + T(200, 570, 'switch off: dark', 's') + T(600, 570, 'switch on: light', 's')
    + T(200, 480, 'OFF', 't') + T(600, 480, 'ON', 't'))
put(U2, 'term.8', title('One electron in a wire') + rect(60, 240, 680, 120, '#e8a07a', 60) + circ(400, 300, 30, BLUE) + T(400, 312, '–', 't') + arrow(460, 300, 580, 300) + T(400, 430, 'an electron: tiny, minus charge', 's') + T(400, 470, 'it drifts along the wire', 's'))
put(U2, 'term.9', title('Charges push and pull')
    + circ(130, 190, 30, RED) + T(130, 202, '+', 't') + circ(290, 190, 30, RED) + T(290, 202, '+', 't') + arrow(95, 190, 40, 190) + arrow(325, 190, 380, 190) + T(210, 270, 'same: push apart', 's')
    + circ(500, 190, 30, RED) + T(500, 202, '+', 't') + circ(700, 190, 30, BLUE) + T(700, 202, '–', 't') + arrow(545, 190, 575, 190) + arrow(655, 190, 625, 190) + T(600, 270, 'opposite: pull together', 's')
    + circ(130, 410, 30, BLUE) + T(130, 422, '–', 't') + circ(290, 410, 30, BLUE) + T(290, 422, '–', 't') + arrow(95, 410, 40, 410) + arrow(325, 410, 380, 410) + T(210, 490, 'same: push apart', 's'))
def dial(x, y, r, labels, ang, unit):
    b = circ(x, y, r, '#fff')
    for k, s in enumerate(labels):
        a = math.pi * (1 - k / (len(labels) - 1))
        b += thin(x + math.cos(a) * (r - 14), y - math.sin(a) * (r - 14), x + math.cos(a) * (r - 30), y - math.sin(a) * (r - 30), INK, 3) + f'<text x="{x + math.cos(a) * (r - 52)}" y="{y - math.sin(a) * (r - 52) + 6}" text-anchor="middle" class="s" style="font-size:18px">{s}</text>'
    a = math.radians(ang)
    return b + thin(x, y, x + math.cos(a) * (r - 40), y - math.sin(a) * (r - 40), RED, 5) + dot(x, y, 9) + T(x, y + 55, unit, 't')
put(U2, 'term.14', title('An ammeter measures current') + rect(220, 100, 360, 400, '#555', 24) + dial(400, 300, 150, ['0', '0.5', '1', '1.5', '2'], 62, 'A') + circ(310, 540, 14, BLUE) + circ(490, 540, 14, RED) + T(310, 585, '–', 't') + T(490, 585, '+', 't') + T(650, 300, 'A = amperes', 's').replace('x="650"', 'x="690"'))
put(U2, 'term.16', title('A resistor') + thin(60, 300, 200, 300, '#c8623b', 8) + thin(600, 300, 740, 300, '#c8623b', 8) + rect(200, 250, 400, 100, '#e8c88a', 40) + ''.join(rect(x, 253, 26, 94, c, 0, 'style="stroke:none"') for x, c in ((270, '#8b5a2b'), (330, '#222'), (390, '#e8593b'), (500, '#f6c744'))) + T(400, 440, '220 Ω', 't') + T(400, 490, 'its value is measured in ohms', 's'))
put(U2, 'term.17', title('Atoms in a metal wire') + rect(40, 240, 720, 170, '#e8a07a', 85) + ''.join(circ(100 + i * 120, 325, 36, '#d6b7f0') + T(100 + i * 120, 336, '+', 't') for i in range(6)) + ''.join(circ(160 + i * 120, 325 + (-1) ** i * 58, 12, BLUE) + f'<text x="{160 + i * 120}" y="{325 + (-1) ** i * 58 + 6}" text-anchor="middle" style="font:700 20px sans-serif;fill:#fff">–</text>' for i in range(5)) + T(400, 490, 'atoms stay in place', 's') + T(400, 530, 'electrons are free to move between them', 's'))
put(U2, 'term.19', title('Two bulbs on separate branches') + wire([(120, 130), (120, 460), (680, 460), (680, 130), (120, 130)]) + wire([(400, 130), (400, 460)]) + cell(120, 295, .7, 90) + bulb(400, 295, .75) + bulb(680, 295, .75) + T(260, 540, 'one branch', 's') + T(540, 540, 'another branch', 's'))
put(U2, 'term.21', title('A broken filament') + sc(path('M-14,24 Q-44,-4 -40,-24 A40,40 0 1 1 40,-24 Q44,-4 14,24Z', '#e8f4fa') + rect(-16, 24, 32, 22, '#9aa0ab', 4) + path('M-10,24 L-10,-6 M10,24 L10,-6', 'none', 3) + path('M-10,-6 L-10,-18 L-3,-18 M10,-6 L10,-18 L3,-18', 'none', 3, RED), 400, 320, 3.4) + T(400, 560, 'snapped: no path, no light', 's'))
put(U2, 'term.23', title('A coil of metal wire') + path('M90,300 L170,300', 'none', 7, '#8f8f98') + ''.join(el(210 + i * 40, 300, 26, 90, 'none', 0, 'style="stroke-width:10;fill:none"') for i in range(9)) + ''.join(el(210 + i * 40, 300, 26, 90, 'none', 0, 'style="stroke-width:5;stroke:#c9ced8;fill:none"') for i in range(9)) + T(400, 460, 'thin grey metal wire, wound round', 's'))
put(U2, 'term.24', title('Inside a pencil') + path('M120,260 L520,260 L520,340 L120,340Z', '#f6c744') + path('M520,260 L640,300 L520,340Z', '#f0c89a') + path('M600,288 L640,300 L600,312Z', '#555') + rect(80, 260, 40, 80, '#e8a0b0', 6) + '<rect x="120" y="290" width="520" height="20" fill="#444" class="o" style="stroke-width:3" rx="6"/>' + T(400, 430, 'the dark lead is carbon', 's') + T(400, 470, 'carbon lets electrons pass', 's') + thin(300, 405, 300, 315))
put(U2, 'term.30', title('An LED lamp') + path('M310,360 L310,270 Q310,160 400,160 Q490,160 490,270 L490,360Z', '#f08aa0') + rect(290, 360, 220, 24, '#f08aa0', 4) + thin(360, 384, 360, 520, '#8f8f98', 8) + thin(440, 384, 440, 480, '#8f8f98', 8) + T(360, 560, 'long leg: +', 's') + T(440, 520, 'short leg: –', 's') + ''.join(thin(400 + math.cos(a) * 125, 270 + math.sin(a) * 125, 400 + math.cos(a) * 155, 270 + math.sin(a) * 155, '#f2a516', 5) for a in [math.radians(k) for k in (-160, -125, -90, -55, -20)]) + T(620, 250, 'coloured dome', 's'))
put(U2, 'term.31', title('A buzzer') + circ(400, 280, 130, '#444') + circ(400, 280, 36, '#222') + circ(400, 280, 8, '#777') + thin(340, 405, 340, 520, '#c8623b', 7) + thin(460, 405, 460, 520, '#c8623b', 7) + ''.join(path(f'M{560 + 40 * k},{210} Q{590 + 40 * k},{280} {560 + 40 * k},{350}', 'none', 4) for k in range(0, 3)) + T(400, 575, 'two wires · it makes a sound', 's'))
put(U2, 'term.32', title('A small toy motor') + rect(300, 220, 220, 150, '#8f8f98', 30) + rect(520, 280, 120, 30, '#c9ced8', 6) + path('M640,295 L700,230 L720,250 L660,310Z', '#e8593b') + path('M640,295 L700,360 L720,340 L660,280Z', '#e8593b') + thin(300, 260, 220, 260, '#c8623b', 7) + thin(300, 340, 220, 340, '#c8623b', 7) + T(160, 300, 'two wires', 's').replace('x="160"', 'x="150"') + T(420, 440, 'spinning shaft', 's') + thin(580, 420, 580, 315) + T(400, 560, 'electricity makes the shaft turn', 's'))
put(U2, 'term.39', title('An atom') + ''.join(el(400, 300, 220, 80, 'none', r, 'style="fill:none;stroke-width:3;stroke:#8f8f98"') for r in (0, 60, 120)) + circ(400, 300, 52, '#fff') + ''.join(circ(400 + dx, 300 + dy, 20, RED) + T(400 + dx, 300 + dy + 8, '+', 's') for dx, dy in ((-16, -14), (18, 12), (-8, 24))) + ''.join(circ(*p, 14, BLUE) for p in ((400 + 220, 300), (400 - 110, 300 + 69), (400 - 110, 300 - 69))) + T(400, 530, 'protons + at the centre', 's') + T(400, 570, 'electrons – move around them', 's'))
put(U2, 'term.45', title('Inside a cell') + rect(250, 130, 300, 360, '#c9ced8', 20) + rect(280, 160, 240, 300, '#e8d9a8', 12) + rect(380, 100, 40, 30, '#c9ced8', 4) + T(400, 330, 'paste', 's') + T(400, 565, 'metal case and paste', 's') + thin(250, 400, 180, 400) + T(170, 395, 'case', 's', 'end'))
put(U2, 'term.47', title('Wire with its coating peeled') + path('M60,300 L430,300', 'none', 30, '#e8593b').replace('class="o"', 'class="o" stroke-linecap="butt"') + path('M430,300 L640,300', 'none', 14, '#c8623b') + T(250, 380, 'plastic coating', 's') + T(560, 380, 'bare copper', 's') + thin(250, 350, 250, 325) + thin(540, 350, 540, 315))

def cellv(x, y, s=1, level=1.0, liquid='#8bd16a'):
    """see-through upright cell, origin at the top-left of the body; level is the fraction filled."""
    h = 200
    return g(rect(0, 0, 90, h, '#e8f4fa', 10) + path(f'M2,{h * (1 - level) + 2} L88,{h * (1 - level) + 2} L88,{h - 8} Q88,{h - 2} 80,{h - 2} L10,{h - 2} Q2,{h - 2} 2,{h - 8}Z', liquid, 0).replace('class="o"', 'style="stroke:none"') + rect(0, 0, 90, h, 'none', 10) + rect(30, -16, 30, 16, '#c9ced8', 3), x, y, s)
def sarrow(x1, y1, x2, y2, col=INK):
    return thin(x1, y1, x2, y2, col, 4) + poly([(x2 + 8, y2), (x2 - 2, y2 - 6), (x2 - 2, y2 + 6)], col)
def eel(cut=False):
    b = path('M80,300 Q80,255 160,255 L600,250 Q700,255 735,300 Q700,345 600,350 L160,345 Q80,345 80,300Z', '#3c4a5a')
    b += circ(690, 286, 7, '#fff6e0') + dot(692, 286, 3)
    if cut: b += rect(150, 292, 470, 52, '#fff6e0', 6) + ''.join(rect(160 + i * 26, 298, 14, 40, '#f6c744', 3) for i in range(17))
    else: b += ''.join(rect(160 + i * 26, 305, 14, 34, '#f6c744', 3) for i in range(17))
    return b
put(U2, 'term.34', title('An electric eel: a row of flat cells') + eel() + T(400, 440, 'flat cells all along the body', 's') + thin(400, 415, 400, 345))
put(U2, 'expl.17', title('Cells stacked inside an eel') + sc(eel(True), 0, -90, 1) + circ(400, 440, 110, '#fff6e0') + ''.join(rect(310 + i * 46, 400, 28, 80, '#f6c744', 4) + T(324 + i * 46, 430, '+', 's') + T(324 + i * 46, 466, '–', 's') for i in range(4)) + thin(350, 255, 325, 340) + thin(450, 255, 475, 340) + T(620, 440, 'zoom in:', 's') + T(620, 470, 'each flat cell has', 's') + T(620, 498, '+ and – sides', 's'))
put(U2, 'expl.16', title('Cells joined together') + rect(60, 150, 170, 280, '#4a6fa5', 10) + ''.join(rect(75, 175 + i * 40, 140, 30, '#f6c744', 4) for i in range(6)) + rect(100, 120, 40, 30, '#c9ced8', 4) + rect(160, 120, 40, 30, '#c9ced8', 4) + T(145, 480, '9 volt battery:', 's') + T(145, 508, 'six small cells', 's')
    + rect(300, 220, 230, 140, '#1f3a6b', 6).replace('1f3a6b', '2a4a8a') + ''.join(rect(310 + c * 54, 230 + r * 62, 48, 56, '#3f6bbf', 3) + path(f'M{310 + c * 54},{230 + r * 62 + 28} L{358 + c * 54},{230 + r * 62 + 28}', 'none', 2) for c in range(4) for r in range(2)) + T(415, 420, 'solar panel:', 's') + T(415, 448, 'a grid of cells', 's')
    + rect(590, 220, 190, 140, '#3c4a5a', 10) + ''.join(rect(600 + i * 29, 240, 25, 100, '#f6c744', 3) for i in range(6)) + rect(610, 200, 36, 20, '#c9ced8', 3) + rect(720, 200, 36, 20, '#c9ced8', 3) + T(685, 420, 'car battery:', 's') + T(685, 448, 'six chambers', 's'))
put(U2, 'expl.4', title('Current: how many dots pass a point') + rect(40, 260, 90, 80, '#f6c744', 10) + T(85, 310, 'cell', 's') + wire([(130, 300), (170, 300)]) + rect(170, 230, 560, 140, '#e8a07a', 50) + ''.join(circ(215 + i * 44, y, 9, BLUE) for i in range(12) for y in (262, 290, 318)) + ''.join(sarrow(205 + i * 44, 348, 225 + i * 44, 348, RED) for i in range(12)) + '<line x1="470" y1="205" x2="470" y2="395" stroke="#c9442b" stroke-width="5" stroke-dasharray="9 7"/>' + T(470, 440, 'count the dots passing here', 's') + T(400, 500, 'every dot moves one step, so the whole wire drifts together', 's'))
put(U2, 'term.3', title('A block battery, cut open') + rect(150, 190, 500, 230, '#4a6fa5', 12) + rect(280, 150, 40, 40, '#c9ced8', 6) + rect(480, 150, 40, 40, '#c9ced8', 6) + ''.join(rect(175 + i * 78, 215, 66, 180, '#fff', 8) + rect(185 + i * 78, 235, 46, 140, '#f6c744', 4) for i in range(6)) + ''.join(thin(241 + i * 78, 305, 253 + i * 78, 305, '#c8623b', 6) for i in range(5)) + T(400, 490, 'six small cells in a row', 's') + T(300, 130, '–', 't') + T(500, 130, '+', 't'))
put(U2, 'term.25', title('A dimmer knob and a lamp') + circ(200, 320, 90, '#8f8f98') + circ(200, 320, 60, '#c9ced8') + thin(200, 320, 150, 260, INK, 10) + path('M110,260 A110,110 0 0 1 290,260', 'none', 5) + T(95, 400, 'dim', 's') + T(305, 400, 'bright', 's') + bulb(600, 330, 1.2, True, True) + T(600, 500, 'dim lamp', 's'))
put(U2, 'term.27', title('Two bulbs, different watts') + bulb(210, 300, 1.4, True, True) + bulb(590, 300, 1.4, True, False) + T(210, 480, '25 W', 't') + T(590, 480, '100 W', 't') + T(210, 525, 'less energy each second', 's') + T(590, 525, 'more energy each second', 's'))
put(U2, 'term.28', title('Watts are printed on the lamp') + bulb(400, 300, 3.0, False) + '<text x="400" y="225" text-anchor="middle" style="font:700 44px sans-serif;fill:#1f2440">60 W</text>' + T(400, 570, 'the watt number says how much energy it uses each second', 's').replace('', ''))

put(U2, 'term.35', title('A nerve cell passes a signal') + path('M250,300 Q300,230 360,260 Q420,250 410,310 Q430,370 360,360 Q300,380 250,300Z', '#f4a6b8') + circ(345, 308, 22, '#c9446b') + ''.join(path(d, 'none', 7, '#f4a6b8') for d in ('M270,260 L220,210 L190,215 M220,210 L225,170', 'M290,350 L230,400 L200,395 M230,400 L240,440', 'M330,255 L320,200 L300,180', 'M390,260 L400,215')) + path('M410,310 C500,300 560,330 640,310 L740,310', 'none', 8, '#f4a6b8') + arrow(450, 262, 700, 262) + T(575, 235, 'signal travels along', 's') + T(300, 500, 'branches', 's') + T(300, 150, 'branches', 's').replace('', '') * 0 + T(640, 360, 'long thread', 's'))
put(U2, 'term.36', title('A voltmeter on a cell') + rect(260, 90, 280, 240, '#555', 20) + dial(400, 260, 110, ['0', '1', '2', '3'], 60, 'V') + cell(400, 480, .9) + wire([(310, 330), (310, 400), (210, 400), (210, 480), (342, 480)]) .replace('', '') + wire([(490, 330), (490, 400), (590, 400), (590, 480), (468, 480)]) + T(400, 570, 'the meter reads the push of the cell', 's'))
put(U2, 'term.37', title('A circuit and a water pump') + wire([(70, 170), (70, 440), (360, 440), (360, 170), (70, 170)]) + cell(70, 300, .7, 90) + bulb(215, 440, .6).replace('', '') + T(215, 520, 'wires, a cell, a bulb', 's')
    + tube('M450,170 L730,170 L730,440 L450,440 Z', 30, '#4aa3df') + circ(590, 170, 36, '#e8593b') + arrow(570, 170, 612, 170) + T(590, 120, 'pump', 's') + T(590, 520, 'pipes and a pump', 's'))

U1 = 'sci.body.inside-a-tooth.L4'
GUM, ENAM = '#f09aa8', '#fffdf2'
KIND = {'i': ('#4aa3df', 38, 118), 'c': ('#e8593b', 38, 138), 'p': ('#f6c744', 42, 104), 'm': ('#7ab648', 56, 90)}
def crown(k, x, y, f):
    """crown of kind k hanging from the gum at (x, y)."""
    _, w, h = KIND[k]; a = w / 2
    if k == 'i': d = f'M{x-a},{y} L{x+a},{y} L{x+a-2},{y+h-10} Q{x+a-2},{y+h} {x+a-12},{y+h} L{x-a+12},{y+h} Q{x-a+2},{y+h} {x-a+2},{y+h-10}Z'
    elif k == 'c': d = f'M{x-a},{y} L{x+a},{y} L{x+a-3},{y+h-50} L{x},{y+h} L{x-a+3},{y+h-50}Z'
    elif k == 'p': d = f'M{x-a},{y} L{x+a},{y} L{x+a-2},{y+h-18} L{x+8},{y+h} L{x},{y+h-14} L{x-8},{y+h} L{x-a+2},{y+h-18}Z'
    else: d = f'M{x-a},{y} L{x+a},{y} L{x+a},{y+h-14} L{x+a-14},{y+h} L{x+a-28},{y+h-12} L{x+a-42},{y+h} L{x-a+14},{y+h} L{x-a},{y+h-14}Z'
    return path(d, f)
ORDER = 'mmppcii' + 'iicppmm'
def teeth_hanging(y, colour=False, scale=1.0, only=''):
    tot = sum(KIND[k][1] + 4 for k in ORDER) * scale; x = 400 - tot / 2; b = ''
    for k in ORDER:
        w = (KIND[k][1] + 4) * scale
        b += g(crown(k, 0, 0, KIND[k][0] if colour or k in only else ENAM), x + w / 2, y, scale)
        x += w
    return b
def tooth_up(x, y, s=1, f=ENAM, gum=False):
    """side view, crown up, roots down; origin at the middle of the crown."""
    return g(path('M-40,-50 Q-48,-92 -18,-94 Q0,-82 18,-94 Q48,-92 40,-50 Q40,-10 30,50 Q24,95 12,50 Q0,22 -12,50 Q-24,95 -30,50 Q-40,-10 -40,-50Z', f), x, y, s)
def top_molar(x, y, s=1, f=ENAM):
    return g(path('M-170,-150 Q0,-190 170,-150 Q220,0 170,150 Q0,190 -170,150 Q-220,0 -170,-150Z', f) + path('M0,-150 Q-10,0 0,155 M-185,0 Q0,-20 185,0 M-100,-100 Q-70,-50 -100,100 M100,-100 Q70,-50 100,100', 'none', 8, '#8a7a5a'), x, y, s)

def lip_pt(t): return (60 * (1 - t) ** 2 + 800 * t * (1 - t) + 740 * t * t, 190 * (1 - t) ** 2 + 220 * t * (1 - t) * 2 + 190 * t * t)
put(U1, 'term.0', title('Crowns: the part you can see') + path('M60,190 Q400,560 740,190 Q400,250 60,190Z', '#b5483a') + ''.join(
    g(rect(-24, 0, 48, 44, ENAM, 12), lip_pt(t)[0], lip_pt(t)[1] - 2, 1, 0) for t in [.1 + k * .8 / 9 for k in range(10)]) + path('M60,190 Q400,560 740,190', 'none', 6) + T(400, 560, 'crown: the white top you see when you smile', 's'))
put(U1, 'term.3', title('Gum round the neck of each tooth') + ''.join(rect(100 + i * 75 + 5, 190, 65, 230, ENAM, 18) for i in range(8)) + path('M80,120 L80,250 ' + ''.join(f'L{100 + i * 75 + 3},250 Q{100 + i * 75 + 37},300 {100 + (i + 1) * 75 - 3},250 ' for i in range(8)) + 'L720,250 L720,120Z', GUM) + T(400, 500, 'gum', 't') + thin(400, 465, 400, 395) + T(400, 550, 'the gum hugs the neck of every tooth', 's'))
put(U1, 'term.5', title('Canines: the pointed teeth') + rect(60, 120, 680, 110, GUM, 10) + teeth_hanging(230, False, 1.1, 'c') + T(400, 500, 'canines: the red points', 't'))
put(U1, 'term.7', title('A molar seen from above') + top_molar(400, 300, 1.2) + T(400, 565, 'deep grooves in the biting top', 's'))
put(U1, 'term.9', title('An adult tooth waits below a milk tooth') + rect(60, 380, 680, 200, '#e8d9a8', 6) + rect(60, 300, 680, 90, GUM, 6) + tooth_up(340, 215, 1.0) + g(path('M-42,-30 Q-50,-70 -22,-72 Q0,-62 22,-72 Q50,-70 42,-30 Q40,20 30,80 Q24,110 12,70 Q0,40 -12,70 Q-24,110 -30,80 Q-40,20 -42,-30Z', '#ffe9a8'), 340, 470, 1) + arrow(440, 450, 440, 380) + T(600, 215, 'milk tooth', 's') + thin(540, 215, 390, 215) + T(590, 520, 'adult tooth,', 's') + T(590, 548, 'in the jawbone', 's') + thin(520, 510, 395, 480) + T(120, 345, 'gum', 's') + T(120, 480, 'bone', 's'))
put(U1, 'term.13', title('A grain of salt, enlarged') + poly([(400, 140), (570, 225), (400, 310), (230, 225)], '#f4f7fb') + poly([(230, 225), (400, 310), (400, 500), (230, 415)], '#d9e2ec') + poly([(400, 310), (570, 225), (570, 415), (400, 500)], '#b9c6d6') + thin(270, 215, 330, 188, '#fff', 9) + thin(430, 350, 430, 420, '#fff', 9) + T(400, 565, 'flat, shiny faces: a crystal', 's'))
put(U1, 'term.17', title('A tooth is wired to the brain') + path('M520,70 Q470,70 480,120 Q440,140 470,180 Q450,225 520,220 Q580,250 620,210 Q690,220 680,160 Q720,120 670,90 Q640,50 590,80 Q560,50 520,70Z', '#f4a6b8') + path('M520,120 Q540,150 570,130 M600,100 Q610,150 640,160 M560,190 Q590,170 620,195', 'none', 3) + tooth_up(250, 470, 1.1) + path('M250,480 C250,400 340,380 370,310 S520,280 570,225', 'none', 6, '#f6c744') + T(700, 270, 'brain', 's') + T(440, 400, 'nerve', 's') + thin(430, 375, 400, 335) + T(250, 575, 'tooth', 's'))
random.seed(5)
def bacteria(x0, y0, x1, y1, n, extra=()):
    b = ''; cols = ['#7a4fb0', '#e8743b', '#3aa56a', '#c9446b']
    for i in range(n):
        x, y = random.uniform(x0, x1), random.uniform(y0, y1); c = random.choice(cols)
        if i % 2: b += circ(x, y, random.uniform(7, 11), c)
        else: b += el(x, y, 15, 7, c, random.uniform(0, 180))
    return b
put(U1, 'term.18', title('Bacteria on a tooth surface') + path('M0,430 Q400,360 800,430 L800,600 L0,600Z', ENAM) + bacteria(40, 300, 760, 440, 70).replace('', '') + T(400, 540, 'tiny living bacteria, all over the surface', 's').replace('', ''))
put(U1, 'term.19', title('A pale coat at the gum line') + ''.join(tooth_up(160 + i * 160, 250, 1.35) for i in range(4)) + rect(60, 330, 680, 250, GUM, 10) + ''.join(el(160 + i * 160 + dx, 322 + dy, r, r * .7, '#e6e0a8', 0, 'style="stroke-width:3"') for i in range(4) for dx, dy, r in ((-30, 0, 18), (-8, 5, 20), (16, 0, 19), (36, 5, 16))) + T(400, 480, 'the pale, fuzzy coat sits along the gum line', 's'))
put(U1, 'term.22', title('Acids: sour and fizzy')
    + el(150, 320, 90, 70, '#ffe14d') + path('M135,255 L128,232 L158,248Z', '#5fae4a') + path('M100,320 Q150,290 200,320', 'none', 3) + T(150, 440, 'lemon', 's')
    + path('M360,210 L400,210 L400,240 Q440,270 440,310 L440,470 L320,470 L320,310 Q320,270 360,240Z', '#e8c87a') + rect(335, 340, 90, 80, '#fff', 6) + T(380, 388, 'vinegar', 's').replace('class="s"', 'class="s" style="font-size:16px"') + rect(352, 180, 56, 30, '#8f8f98', 5) + T(380, 520, 'vinegar', 's')
    + path('M540,430 L740,430 L720,500 L560,500Z', '#e8d9a8') + g(rect(-60, -18, 120, 36, '#fffdf2', 10), 640, 450, 1, -12) + ''.join(circ(x, y, r, '#fff') for x, y, r in ((590, 410, 8), (620, 385, 6), (660, 400, 9), (700, 380, 6), (640, 350, 7), (680, 340, 5))) + T(640, 570, 'chalk fizzes in vinegar', 's'))
put(U1, 'term.24', title('Sugar dissolves in water') + path('M300,260 L500,260 L485,520 Q483,540 463,540 L337,540 Q317,540 315,520Z', '#d8eef7') + path('M308,320 L492,320 L485,520 Q483,535 463,535 L337,535 Q317,535 315,520Z', '#bfe3f5') + ''.join(circ(x, y, 3, '#fff') for x, y in ((350, 430), (400, 400), (440, 470), (380, 500), (430, 380), (340, 360), (460, 420), (400, 460), (360, 480))).replace('fill="#fff"', 'fill="#fff" style="opacity:.8"') + g(path('M-60,0 Q-60,34 0,34 Q60,34 60,0Z', '#c9ced8') + rect(60, -6, 150, 12, '#c9ced8', 6) + path('M-48,0 Q0,-44 48,0Z', '#fffdf2'), 330, 150, 1, 18) + ''.join(circ(x, y, 3, '#fffdf2') for x, y in ((368, 215), (380, 240), (372, 275), (392, 300))) + T(400, 590, 'the sugar spreads out, too small to see', 's').replace('y="590"', 'y="580"'))
put(U1, 'term.30', title('A pea-sized blob of paste') + path('M120,330 Q120,300 160,300 L560,300 Q600,300 600,330 L600,350 Q600,380 560,380 L160,380 Q120,380 120,350Z', '#4aa3df').replace('', '') + path('M560,320 L740,330 L740,350 L560,360Z', '#e8d0a8') + rect(165, 255, 400, 45, '#fff', 4).replace('', '') + ''.join(thin(175 + i * 24, 300, 175 + i * 24, 262, '#6fb7e8', 11) for i in range(16)) + circ(330, 238, 24, '#7fd1c4') + T(400, 460, 'only a pea-sized blob', 's') + T(400, 500, '', 's'))
put(U1, 'term.34', title('A grey patch in a groove') + top_molar(400, 300, 1.2) + path('M360,250 Q390,230 420,255 Q430,300 410,340 Q380,350 365,310Z', '#8f8f98') + T(400, 565, 'a grey patch where a groove is', 's'))
put(U1, 'term.35', title('A shiny coat over the grooves') + top_molar(400, 300, 1.2) + '<g transform="translate(400 300) scale(1.2)"><path d="M0,-150 Q-10,0 0,155 M-185,0 Q0,-20 185,0 M-100,-100 Q-70,-50 -100,100 M100,-100 Q70,-50 100,100" fill="none" stroke="#7fb8e6" stroke-width="22" stroke-linecap="round" opacity=".6"/></g>' + thin(300, 190, 340, 170, '#fff', 8) + thin(470, 410, 500, 380, '#fff', 8) + T(400, 565, 'a thin coat filling the grooves', 's'))
put(U1, 'term.40', title('A shark tooth in the rock') + path('M120,500 Q80,330 190,230 Q330,120 520,160 Q690,210 700,370 Q690,520 520,540 Q300,560 120,500Z', '#a8a39a') + '<path d="M300,260 L520,260 L430,450Z" fill="#c9c4ba" stroke="#6b665e" stroke-width="5" stroke-dasharray="10 8" stroke-linejoin="round"/>' + T(400, 575, 'fossil shark tooth, its outline in the rock', 's'))

def swatch_row(x, y, items):
    return ''.join(circ(x + (i % 2) * 350 + 20, y + (i // 2) * 46, 14, c) + T(x + (i % 2) * 350 + 46, y + (i // 2) * 46 + 7, t, 's', 'start') for i, (c, t) in enumerate(items))
def knife(x, y, s=1): return g(path('M-8,-50 L8,-50 L8,20 Q0,30 -8,20Z', '#c9ced8') + rect(-6, 20, 12, 36, '#8b5a2b', 3), x, y, s)
def fork(x, y, s=1): return g(path('M-14,-50 L-14,-10 Q-14,5 -4,5 L-4,56 L4,56 L4,5 Q14,5 14,-10 L14,-50 M0,-50 L0,5', 'none', 5, '#555'), x, y, s)
def grindstone(x, y, s=1): return g(el(0, 0, 36, 22, '#a8a39a') + el(0, -10, 28, 12, '#c9c4ba'), x, y, s)
def arc_pos(i_cum, tot, R=240, cx=400, cy=400):
    a = math.pi * (1 - i_cum / tot); return cx + R * math.cos(a), cy - R * math.sin(a), math.degrees(a) - 90
def arch():
    b = ''; tot = sum(KIND[k][1] + 4 for k in ORDER); cum = 0
    for k in ORDER:
        w = KIND[k][1] + 4; x, y, rot = arc_pos(cum + w / 2, tot); cum += w
        dep = {'i': 26, 'c': 34, 'p': 36, 'm': 54}[k]
        b += g(rect(-(KIND[k][1] - 4) / 2, -dep / 2, KIND[k][1] - 4, dep, KIND[k][0], 8 if k != 'c' else 14), x, y, 1, rot)
    return b
put(U1, 'expl.1', title('Four kinds of teeth, from below') + arch() + knife(400, 360, .9) + fork(260, 380, .7) + fork(540, 380, .7) + grindstone(190, 440, .8) + grindstone(610, 440, .8)
    + swatch_row(40, 540, [('#4aa3df', 'incisors: cut'), ('#e8593b', 'canines: tear'), ('#f6c744', 'premolars: crush'), ('#7ab648', 'molars: grind')]))

def xray_tooth(x, y, s, root=40, f='#e9f2fb'):
    return g(path(f'M-24,-30 Q-26,-56 -8,-58 Q0,-50 8,-58 Q26,-56 24,-30 Q22,0 {root // 2},{root} Q8,{root + 8} 0,{root - 10} Q-8,{root + 8} -{root // 2},{root} Q-22,0 -24,-30Z', f, 3, '#9fc2e6'), x, y, s)
def wtext(x, y, t, size=21, w=600): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:{w} {size}px sans-serif;fill:#fff6e0">{t}</text>'
put(U1, 'expl.2', wtext(400, 52, 'A seven-year-old jaw, X-ray style', 26, 700) + path('M60,300 L740,300 L740,540 L60,540Z', '#35577c', 3, '#9fc2e6') + ''.join(xray_tooth(120 + i * 140, 205, 1.0, 26) for i in range(5)) + ''.join(xray_tooth(120 + i * 140, 400, 1.45, 60, '#ffffff') for i in range(5))
    + wtext(400, 108, 'milk teeth: short roots', 21) + wtext(400, 585, 'adult teeth waiting in the bone', 21), '#1f3552')
put(U1, 'expl.7', title('Bone repairs itself. Enamel cannot.')
    + rect(30, 150, 360, 380, '#fff', 14) + rect(410, 150, 360, 380, '#fff', 14)
    + rect(50, 250, 140, 80, '#f0e3c0', 30) + rect(210, 250, 140, 80, '#f0e3c0', 30) + path('M190,255 L210,255 L206,290 L214,330 L190,330Z', '#fff', 0).replace('class="o"', 'style="stroke:none"') + ''.join(circ(200, y, 9, '#7a4fb0') for y in (270, 290, 312)) + thin(70, 276, 330, 276, RED, 4) + thin(70, 306, 330, 306, RED, 4) + T(200, 235, 'cells · blood tubes', 's').replace('class="s"', 'class="s" style="font-size:18px"') + T(210, 420, 'cracked bone:', 's') + T(210, 448, 'living cells and', 's') + T(210, 476, 'blood tubes mend it', 's')
    + g(path('M-60,-100 Q-70,-140 -30,-140 Q0,-125 30,-140 Q70,-140 60,-100 Q60,-40 40,20 Q30,70 14,10 Q0,-10 -14,10 Q-30,70 -40,20 Q-60,-40 -60,-100Z', ENAM) + path('M-48,-98 Q-52,-128 -28,-128 Q0,-114 28,-128 Q52,-128 48,-98', 'none', 8, '#9fc2e6') + path('M44,-110 L60,-96 L44,-86Z', CREAM, 3), 590, 300, 1) + T(590, 420, 'chipped tooth:', 's') + T(590, 448, 'enamel has no cells', 's') + T(590, 476, 'so it cannot regrow', 's'))
def dips(n, w=330):
    pts = [(0, 0)]; seg = w / (n + 1)
    for k in range(n): pts += [(seg * (k + .5) - 18, 0), (seg * (k + .5), 70), (seg * (k + .5) + 18, 0)] if False else [(seg * (k + 1) - 38, 0), (seg * (k + 1) - 12, 80), (seg * (k + 1) + 25, 80), (seg * (k + 1) + 55, 0)]
    pts.append((w, 0)); return pts
def timeline(x, y, n, label):
    b = rect(x, y + 35, 330, 100, '#f9c9c0', 0).replace('class="o"', 'style="stroke:none"') + thin(x, y + 35, x + 330, y + 35, '#c9442b', 3) + thin(x, y, x, y + 160, INK, 4) + thin(x, y + 160, x + 340, y + 160, INK, 4)
    pts = [(x + px, y + 10 + (py if py else 0)) for px, py in dips(n)]
    b += f'<polyline points="{" ".join(f"{a},{c + 30 if c > y + 20 else c}" for a, c in pts)}" fill="none" stroke="#1f2440" stroke-width="5" stroke-linejoin="round"/>'
    return b + T(x + 165, y + 200, label, 's')
put(U1, 'expl.10', title('One afternoon in the mouth') + T(200, 120, 'one snack', 't') + T(600, 120, 'five snacks', 't') + timeline(40, 150, 1, '3 pm → 6 pm') + timeline(430, 150, 5, '3 pm → 6 pm') + T(120, 262, 'acid zone', 's').replace('class="s"', 'class="s" style="fill:#c9442b"') + T(400, 500, 'each dip lasts about half an hour', 's') + T(400, 545, 'more dips, more time with enamel losing minerals', 's'))
def carrow(x1, y1, x2, y2, col):
    a = math.atan2(y2 - y1, x2 - x1); L = math.hypot(x2 - x1, y2 - y1); hl = min(24, L * .45); hw = hl * .65; hx, hy = x2 - math.cos(a) * hl, y2 - math.sin(a) * hl
    return thin(x1, y1, hx, hy, col, min(8, hl * .45)) + poly([(x2, y2), (hx - math.sin(a) * hw, hy + math.cos(a) * hw), (hx + math.sin(a) * hw, hy - math.cos(a) * hw)], col)
def crystal(x, y, s=1, rot=0, f='#bfe3f5'): return g(path('M0,-14 L10,0 L0,14 L-10,0Z', f), x, y, s, rot)
put(U1, 'expl.11', title('Minerals leave and return') + path('M0,430 Q100,410 200,430 Q300,450 400,430 Q500,410 600,430 Q700,450 800,430 L800,600 L0,600Z', ENAM) + ''.join(crystal(x, 465 + (k % 2) * 30, 1.1) for k, x in enumerate(range(60, 760, 70)))
    + ''.join(carrow(x, 400, x + 40, 290, RED) for x in (130, 270)) + ''.join(crystal(x + 50, 270, 1.2) for x in (130, 270)) + T(210, 220, 'during a meal: minerals carried away', 's')
    + ''.join(f'<path d="M{x},120 C{x+16},144 {x+22},160 {x},166 C{x-22},160 {x-16},144 {x},120Z" fill="#4aa3df" class="o"/>' for x in (520, 620, 720)) + ''.join(carrow(x, 175, x, 395, BLUE) for x in (520, 620, 720)) + ''.join(crystal(x, 280, 1.2) for x in (520, 620, 720)) + T(620, 100, 'saliva brings them back', 's'))
TOOTH_D = 'M-40,-50 Q-48,-92 -18,-94 Q0,-82 18,-94 Q48,-92 40,-50 Q40,-10 30,50 Q24,95 12,50 Q0,22 -12,50 Q-24,95 -30,50 Q-40,-10 -40,-50Z'
put(U1, 'expl.21', title('A slice of tooth under the microscope') + '<circle cx="400" cy="320" r="230" fill="#fff" class="o"/>' + ''.join(f'<g transform="translate(400 335) scale({2.2 - k * .16})"><path d="{TOOTH_D}" fill="none" stroke="{"#6b4a1f" if k == 5 else "#c9a06a"}" stroke-width="{7 if k == 5 else 2.5}" vector-effect="non-scaling-stroke"/></g>' for k in range(0, 10)).replace('stroke-width="7"', 'stroke-width="7"') + T(400, 580, 'fine curved lines, like tree rings', 's') + T(655, 130, 'darker line:', 's', 'start') + T(655, 158, 'day of birth', 's', 'start') + thin(650, 170, 464, 330))

def premolar(x, y, s=1):
    return g(path('M-40,-60 Q-44,-96 -22,-98 Q-12,-88 0,-86 Q12,-88 22,-98 Q44,-96 40,-60 Q38,0 26,50 Q22,92 10,50 Q0,26 -10,50 Q-22,92 -26,50 Q-38,0 -40,-60Z', ENAM), x, y, s)
def peanut(x, y, s=1, rot=0):
    return g(el(-34, 0, 40, 30, '#d9b57a') + el(34, 0, 40, 30, '#d9b57a') + ''.join(dot(-50 + k * 14, -6 + (k % 2) * 12, 2.5, '#a9794a') for k in range(8)), x, y, s, rot)
put(U1, 'term.6', title('Premolars: bumpy, for crushing') + premolar(210, 300, 1.7) + premolar(420, 300, 1.7) + peanut(640, 420, 1.1, -8) + T(315, 540, 'two premolars', 's') + T(640, 540, 'a peanut', 's'))
put(U1, 'term.43', title('A stone in the rice can chip a tooth') + el(300, 400, 230, 90, '#e8f4fa') + el(300, 395, 200, 70, '#f0f0f0') + ''.join(el(150 + (k * 47) % 300, 370 + (k * 31) % 60, 14, 6, '#fffdf2', (k * 37) % 180) for k in range(30)) + path('M330,380 L370,362 L395,385 L375,412 L335,408Z', '#6f6f78') + g(path('M-40,-50 Q-48,-92 -18,-94 Q0,-82 18,-94 Q48,-92 40,-50 Q40,-10 30,50 Q24,95 12,50 Q0,22 -12,50 Q-24,95 -30,50 Q-40,-10 -40,-50Z', ENAM) + path('M22,-98 L44,-96 L40,-72 L28,-80Z', CREAM, 3), 620, 300, 1.8) + T(300, 540, 'rice with a hidden stone', 's') + T(620, 540, 'chipped tooth', 's'))
put(U1, 'term.46', title('Pressure inside a hard tooth') + g(path('M-40,-50 Q-48,-92 -18,-94 Q0,-82 18,-94 Q48,-92 40,-50 Q40,-10 30,50 Q24,95 12,50 Q0,22 -12,50 Q-24,95 -30,50 Q-40,-10 -40,-50Z', ENAM) + path('M-24,-52 Q-26,-76 -10,-76 Q0,-66 10,-76 Q26,-76 24,-52 Q22,-10 14,40 Q8,72 4,40 Q0,20 -4,40 Q-8,72 -14,40 Q-22,-10 -24,-52Z', '#e8593b'), 400, 330, 2.6) + ''.join(carrow(*a, BLUE) for a in ((230, 240, 310, 255), (570, 240, 490, 255), (230, 360, 310, 355), (570, 360, 490, 355), (290, 130, 345, 180), (510, 130, 455, 180))) + T(400, 580, 'red, swollen centre pressed by the hard case', 's'))
put(U1, 'term.36', title('An X-ray shows a hidden hole') + rect(0, 0, 800, 600, '#2a2f38', 0, 'style="stroke:none"') + ''.join(xray_tooth(150 + i * 125, 300, 2.4, 40, '#cfd3da').replace('#9fc2e6', '#8f949c') for i in range(5)) + el(337, 285, 20, 30, '#2a2f38') + wtext(400, 52, 'An X-ray shows a hidden hole', 26, 700) + wtext(400, 560, 'a dark patch between two teeth', 21), '#2a2f38')
put(U1, 'expl.6', title('Fibres hold the root like a hammock') + path('M60,100 L260,100 Q300,300 260,520 L60,520Z', ENAM) + path('M540,100 L740,100 L740,520 L540,520 Q500,300 540,100Z', '#e8d9a8') + ''.join(path(f'M272,{140 + k * 36} Q400,{140 + k * 36 + 50} 528,{140 + k * 36}', 'none', 5, '#c9446b') for k in range(10)) + T(150, 300, 'root', 't') + T(650, 300, 'jawbone', 't') + T(400, 575, 'short fibres stretch across the gap', 's'))
random.seed(11)
put(U1, 'expl.8', title('Bacteria packed in a pale slime') + path('M0,430 Q400,380 800,430 L800,600 L0,600Z', ENAM) + path('M30,420 Q200,200 400,230 Q600,200 770,420Z', '#f4efc0') + bacteria(80, 270, 720, 400, 90) + T(400, 530, 'many kinds, crowded together', 's'))
put(U1, 'expl.12', title('Skin can rebuild. Enamel cannot.') + rect(30, 150, 360, 380, '#fff', 14) + rect(410, 150, 360, 380, '#fff', 14) + path('M70,260 L190,260 L210,340 L240,260 L350,260 L350,380 L70,380Z', '#f4a6a0') + ''.join(carrow(x, 300, x + dx, 300, BLUE) for x, dx in ((90, 40), (360, -40))) + ''.join(circ(x, y, 9, '#c9446b') for x, y in ((190, 290), (225, 290), (210, 320))) + T(210, 440, 'a cut: new skin cells', 's') + T(210, 470, 'move in and close it', 's')
    + g(path('M-60,-100 Q-70,-140 -30,-140 Q0,-125 30,-140 Q70,-140 60,-100 Q60,-40 40,20 Q30,70 14,10 Q0,-10 -14,10 Q-30,70 -40,20 Q-60,-40 -60,-100Z', ENAM) + el(0, -90, 18, 22, CREAM) + '<text x="0" y="-80" text-anchor="middle" style="font:700 28px sans-serif;fill:#e8593b">?</text>', 590, 300, 1) + T(590, 440, 'a hole: no builder cells', 's') + T(590, 470, 'to fill it?', 's'))

U4 = 'sci.forces.fields.L4'
def magnet(x, y, w=240, h=70, nlab=True):
    """bar magnet centred at (x, y): N red on the left, S blue on the right."""
    b = rect(x - w / 2, y - h / 2, w / 2, h, RED, 6) + rect(x, y - h / 2, w / 2, h, BLUE, 6)
    if nlab: b += T(x - w / 4, y + 10, 'N', 't') + T(x + w / 4, y + 10, 'S', 't')
    return b
def clip(x, y, s=1, rot=0):
    return g('<path d="M-14,-26 L-14,20 Q-14,32 0,32 Q14,32 14,20 L14,-18 Q14,-28 6,-28 Q-2,-28 -2,-18 L-2,14" fill="none" stroke="#1f2440" stroke-width="8" stroke-linecap="round"/><path d="M-14,-26 L-14,20 Q-14,32 0,32 Q14,32 14,20 L14,-18 Q14,-28 6,-28 Q-2,-28 -2,-18 L-2,14" fill="none" stroke="#c9ced8" stroke-width="3.5" stroke-linecap="round"/>', x, y, s, rot)
def earth(x, y, r):
    return circ(x, y, r, '#4aa3df') + g(path('M-.5,-.8 Q-.2,-1 .2,-.8 Q.5,-.5 .3,-.2 Q.6,.1 .3,.4 Q0,.2 -.3,.1 Q-.6,-.3 -.5,-.8Z', '#7ab648', 3 / r) + path('M.5,.5 Q.8,.4 .85,.7 Q.6,.9 .4,.8Z', '#7ab648', 3 / r), x, y, r)
def dipole_arcs(cx, cy, Ls, hw, hh, vertical=False, rmask=0, xs=1):
    """streamlines of a dipole with the axis horizontal (or vertical). returns list of (point list) arcs, outside the magnet box."""
    arcs = []
    for L in Ls:
        for sgn in (1, -1):
            pts = []
            for i in range(1, 80):
                th = math.pi * i / 80; r = L * math.sin(th) ** 2
                x, y = r * math.cos(th) * xs, sgn * r * math.sin(th)
                if vertical: x, y = y, x
                if abs(x) < hw and abs(y) < hh or math.hypot(x, y) < rmask: continue
                pts.append((cx + x, cy - y if not vertical else cy - y))
            arcs.append(pts)
    return arcs
def field_lines(cx, cy, Ls, hw, hh, vertical=False, col='#8f8f98', w=3, arrows=True, rmask=0):
    b = ''
    for pts in dipole_arcs(cx, cy, Ls, hw, hh, vertical, rmask):
        if len(pts) < 3: continue
        b += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'
        if arrows:
            k = len(pts) // 2; (x2, y2), (x1, y1) = pts[k - 1], pts[k + 1]
            a = math.atan2(y2 - y1, x2 - x1); px, py = pts[k]
            b += poly([(px + math.cos(a) * 9, py + math.sin(a) * 9), (px - math.cos(a) * 7 - math.sin(a) * 7, py - math.sin(a) * 7 + math.cos(a) * 7), (px - math.cos(a) * 7 + math.sin(a) * 7, py - math.sin(a) * 7 - math.cos(a) * 7)], col)
    return b
def bfield(dx, dy):
    """screen direction of the field of a magnet with N on the left (moment points left)."""
    px, py = dx, -dy; r = math.hypot(px, py); ux, uy = px / r, py / r
    mx, my = -1, 0; d = ux * mx + uy * my
    bx, by = 3 * d * ux - mx, 3 * d * uy - my
    n = math.hypot(bx, by); return bx / n, -by / n, n / (r / 100) ** 3 * 1.0 / 1.0
def compass(x, y, r, dx, dy):
    a = math.atan2(dy, dx)
    nx, ny = math.cos(a), math.sin(a)
    return circ(x, y, r, '#fff') + poly([(x + nx * r * .8, y + ny * r * .8), (x - ny * r * .22, y + nx * r * .22), (x + ny * r * .22, y - nx * r * .22)], RED) + poly([(x - nx * r * .8, y - ny * r * .8), (x - ny * r * .22, y + nx * r * .22), (x + ny * r * .22, y - nx * r * .22)], '#8f8f98') + dot(x, y, 3)

put(U4, 'term.2', title('A magnet pulls a clip across a gap') + magnet(400, 160, 260, 80) + clip(400, 500, 1.6) + '<line x1="560" y1="200" x2="560" y2="470" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 7"/>' + T(640, 340, 'air gap', 's') + thin(520, 200, 600, 200, INK, 2) + thin(520, 470, 600, 470, INK, 2))
put(U4, 'term.4', title('Two magnets push each other away') + rect(40, 400, 720, 40, '#a9794a', 4) + magnet(210, 360, 220, 70) + rect(480, 325, 110, 70, BLUE, 6) + rect(590, 325, 110, 70, RED, 6) + T(535, 372, 'S', 't') + T(645, 372, 'N', 't') + sarrow(640, 270, 740, 270, ORG) + T(640, 240, 'slides away', 's') + T(345, 300, 'S faces S', 's'))
put(U4, 'term.5', title('A fridge magnet holds a paper') + rect(200, 90, 400, 480, '#c9ced8', 14) + rect(540, 300, 20, 100, '#8f8f98', 8) + rect(260, 170, 220, 280, '#fff', 4) + ''.join(thin(285, 215 + i * 32, 455, 215 + i * 32, '#8f8f98', 3) for i in range(6)) + circ(370, 190, 28, RED) + circ(370, 190, 10, '#c9442b') + T(680, 280, 'steel door', 's').replace('x="680"', 'x="700"') + thin(640, 290, 590, 290) + T(370, 120, 'magnet', 's').replace('y="120"', 'y="128"'))
put(U4, 'term.6', title('Clips cling to the ends') + magnet(400, 220, 360, 80) + ''.join(clip(250 + (k % 2) * 6, 290 + k * 46 if False else 292 + k * 50, 1.1, 0) for k in range(3)) + ''.join(clip(550 + (k % 2) * 6, 292 + k * 50, 1.1, 0) for k in range(3)) + T(400, 440, 'strongest at the poles', 's') + T(400, 480, 'almost none in the middle', 's'))
put(U4, 'term.7', title('A lodestone holds iron filings') + path('M200,430 Q170,300 260,230 Q360,170 480,200 Q620,230 620,350 Q600,450 480,470 Q320,490 200,430Z', '#4a4a52') + ''.join(thin(x + math.cos(a) * 8, y + math.sin(a) * 8, x - math.cos(a) * 8, y - math.sin(a) * 8, '#c9ced8', 3) for x, y, a in [(240 + 22 * k % 60 + 10 * (k % 3), 250 + 28 * (k % 5) + k, k * 0.9) for k in range(0)] ) + ''.join(thin(px + 20 * math.cos(a), py + 20 * math.sin(a), px + 8 * math.cos(a), py + 8 * math.sin(a), '#8f8f98', 3) for px, py, a in [(210 + dx, 350 + dy, math.atan2(dy, dx - 10)) for dx, dy in ((-30, -40), (-45, -10), (-40, 25), (-25, 55), (-10, 75), (-55, 15), (-5, -60), (-20, -70), (-50, -30))] + [(620 + dx, 330 + dy, math.atan2(dy, dx)) for dx, dy in ((30, -20), (45, 5), (30, 30), (15, 50), (25, -50), (50, -15), (40, 25))]) + T(400, 560, 'tiny pieces of iron cling to the ends', 's'))
def scale(x, y, reading, full):
    b = rect(x - 130, y + 160, 260, 70, '#8f8f98', 12) + rect(x - 100, y + 172, 100, 40, '#d6f0c8', 4) + f'<text x="{x - 50}" y="{y + 202}" text-anchor="middle" style="font:700 22px sans-serif;fill:#1f2440">{reading}</text>' + rect(x - 70, y + 148, 140, 14, '#c9ced8', 4)
    b += path(f'M{x-25},{y+148} L{x-25},{y+90} Q{x-25},{y+70} {x-33},{y+55} L{x-33},{y+20} L{x+33},{y+20} L{x+33},{y+55} Q{x+25},{y+70} {x+25},{y+90} L{x+25},{y+148}Z', '#e8f4fa')
    if full: b += path(f'M{x-25},{y+148} L{x-25},{y+90} Q{x-25},{y+70} {x-33},{y+55} L{x-33},{y+45} L{x+33},{y+45} L{x+33},{y+55} Q{x+25},{y+70} {x+25},{y+90} L{x+25},{y+148}Z', '#4aa3df')
    return b + rect(x - 14, y, 28, 20, '#8f8f98', 3)
put(U4, 'term.8', title('A full bottle weighs more') + scale(200, 190, '1030 g', True) + scale(600, 190, '30 g', False) + T(200, 480, 'full', 't') + T(600, 480, 'empty', 't') + T(400, 560, 'the pull of the Earth is bigger on more stuff', 's'))
def spoon(x, y, rot=0, s=1): return g(rect(-6, -30, 12, 100, '#c9ced8', 6) + el(0, -62, 24, 36, '#c9ced8') + el(0, -62, 15, 24, '#e8ecf2'), x, y, s, rot)
def tiles(y0): return ''.join(rect(-10 + i * 110, y0, 110, 120, '#f0e4c8' if (i + j) % 2 else '#e3d3b0', 0) for i in range(8) for j in range(1))
put(U4, 'term.9', title('A spoon falls to the floor') + ''.join(thin(300 + k * 10, 120 + k * 4, 300 + k * 10, 160 + k * 4, '#8f8f98', 3) for k in range(0)) + spoon(400, 250, 12, 1.3) + carrow(400, 350, 400, 455, RED) + rect(-10, 470, 820, 150, '#e3d3b0', 0) + ''.join(thin(i * 110, 470, i * 110 - 30, 620, '#b79f6a', 3) for i in range(9)) + thin(-10, 540, 820, 540, '#b79f6a', 3) + T(450, 410, 'pulled down by the Earth', 's', 'start'))
put(U4, 'intro', title('Why does it fall?') + spoon(400, 240, 12, 1.3) + '<line x1="400" y1="340" x2="400" y2="460" stroke="#1f2440" stroke-width="4" stroke-dasharray="8 7"/>' + '<text x="450" y="390" style="font:700 64px sans-serif;fill:#e8593b">?</text>' + rect(-10, 470, 820, 150, '#e3d3b0', 0) + ''.join(thin(i * 110, 470, i * 110 - 30, 620, '#b79f6a', 3) for i in range(9)) + thin(-10, 540, 820, 540, '#b79f6a', 3))
put(U4, 'term.11', title('A comb lifts paper scraps') + g(rect(0, -20, 300, 34, '#e8593b', 6) + ''.join(rect(8 + i * 28, 14, 10, 44, '#e8593b', 2) for i in range(10)), 250, 170, 1, 0) + ''.join(g(rect(0, 0, 24, 16, '#fff', 2), x, y, 1, r) for x, y, r in ((300, 290, 12), (390, 320, -18), (470, 290, 8), (360, 395, 25), (520, 400, 0))) + ''.join(carrow(x, y, x, y - 70, BLUE) for x, y in ((312, 270), (402, 290), (482, 270))) + T(400, 520, 'a rubbed plastic comb pulls light scraps up', 's'))
put(U4, 'term.13',    title('The pull is strongest near the magnet') + magnet(400, 300, 200, 60)
    + ''.join(carrow(400 + math.cos(a) * r0, 300 + math.sin(a) * r0 * .8, 400 + math.cos(a) * (r0 - ln), 300 + math.sin(a) * (r0 - ln) * .8, RED) for r0, ln, angs in ((110, 55, (-90, 90, -50, 50, -130, 130)), (210, 36, (-70, 70, -110, 110, -35, 35, -145, 145)), (300, 20, (-80, 80, -100, 100, -55, 55, -125, 125))) for a in [math.radians(k) for k in angs]) + T(400, 575, 'long arrows near · short arrows far', 's'))
put(U4, 'term.14', title('Compass needles follow the field') + field_lines(400, 300, (90, 150, 220), 100, 30, arrows=False, col='#c9ced8') + magnet(400, 300, 200, 60)
    + ''.join(compass(400 + dx, 300 + dy, 28, *bfield(dx, dy)[:2]) for dx, dy in ((-190, -90), (0, -120), (190, -90), (-250, 0), (250, 0), (-190, 90), (0, 120), (190, 90))) + T(400, 560, 'each needle lines up with the field where it sits', 's'))
put(U4, 'term.15', title('Gravity pulls towards the centre') + earth(400, 300, 100) + ''.join(carrow(400 + math.cos(a) * 190, 300 + math.sin(a) * 190, 400 + math.cos(a) * 125, 300 + math.sin(a) * 125, RED) for a in [math.radians(k) for k in range(0, 360, 45)]) + ''.join(carrow(400 + math.cos(a) * 285, 300 + math.sin(a) * 255, 400 + math.cos(a) * 250, 300 + math.sin(a) * 224, RED) for a in [math.radians(k) for k in (0, 45, 135, 180, 225, 315)]) + T(400, 585, 'arrows get shorter further out', 's'))
put(U4, 'term.16', title('Field lines run from end to end') + field_lines(400, 300, (70, 120, 170, 220), 120, 35) + magnet(400, 300, 240, 70))
put(U4, 'term.17', title('A compass points north') + circ(400, 310, 190, '#f2d9a6') + circ(400, 310, 160, '#fff') + ''.join(T(400 + dx, 310 + dy + 9, l, 't') for l, dx, dy in (('N', 0, -125), ('E', 125, 0), ('S', 0, 125), ('W', -125, 0))) + poly([(400, 200), (385, 310), (415, 310)], RED) + poly([(400, 420), (385, 310), (415, 310)], '#8f8f98') + dot(400, 310, 8) + T(400, 560, 'the red end points to the north', 's'))
put(U4, 'term.18', title('Inside the Earth') + circ(280, 320, 230, '#7a4a2b') + circ(280, 320, 215, '#d9822b') + circ(280, 320, 140, '#f6c744') + circ(280, 320, 66, '#fff0b8') + path('M200,260 Q240,230 280,262 Q320,290 360,255 M190,360 Q240,330 290,368 Q330,392 370,350', 'none', 3, '#d9822b') + T(555, 130, 'thin crust', 's', 'start') + thin(550, 126, 478, 140) + T(555, 250, 'mantle', 's', 'start') + thin(550, 246, 420, 246) + T(555, 370, 'liquid outer layer', 's', 'start') + thin(550, 366, 380, 350) + T(555, 480, 'glowing solid ball', 's', 'start') + thin(550, 476, 316, 346))
def stream(pts):
    return '<polyline points="' + ' '.join(f'{x},{y}' for x, y in pts) + '" fill="none" stroke="#e8593b" stroke-width="6" stroke-dasharray="1 13" stroke-linecap="round"/>'
put(U4, 'term.19', title('The Sun sends a stream of charged dots') + ''.join(thin(70 + math.cos(a) * 62, 300 + math.sin(a) * 62, 70 + math.cos(a) * 88, 300 + math.sin(a) * 88, '#f2a516', 6) for a in [k * math.pi / 8 for k in range(16)]) + circ(70, 300, 58, '#ffd84a')
    + '<path d="M530,300 Q530,170 640,170 Q750,190 750,300 Q750,410 640,430 Q530,430 530,300Z" fill="none" stroke="#4aa3df" stroke-width="4" stroke-dasharray="10 8"/>' + earth(640, 300, 52)
    + stream([(150, 220), (350, 220), (480, 205), (560, 160), (640, 135), (730, 145), (790, 190)]) + stream([(150, 260), (350, 260), (470, 240), (540, 190), (630, 160), (720, 170), (790, 215)]) + stream([(150, 340), (350, 340), (470, 360), (540, 410), (630, 440), (720, 430), (790, 385)]) + stream([(150, 380), (350, 380), (480, 395), (560, 440), (640, 465), (730, 455), (790, 410)])
    + T(400, 570, 'the Earth is wrapped in a magnetic field that bends the stream', 's'))
put(U4, 'term.24', title('A coil of wire turns a nail into a magnet') + rect(150, 270, 440, 36, '#c9ced8', 8) + ''.join(f'<path d="M{190 + k * 28},256 Q{200 + k * 28},288 {216 + k * 28},320" fill="none" stroke="#c8623b" stroke-width="9" stroke-linecap="round"/>' for k in range(10)) + wire([(190, 262), (190, 160), (260, 160)]) + wire([(470, 316), (470, 420), (330, 420)]) + cell(295, 160, .7) + ''.join(clip(612 + (k % 2) * 4, 330 + k * 30, .7, 0) for k in range(2)) + T(400, 520, 'current in the coil makes the nail a magnet', 's'))

put(U4, 'term.25', title('Current in a wire makes a field around it') + ''.join(f'<path d="M{310},{y} A90,26 0 0 1 490,{y}" fill="none" stroke="#4aa3df" stroke-width="6"/>' for y in (200, 320, 440)) + rect(386, 110, 28, 420, '#d9822b', 8) + ''.join(f'<path d="M310,{y} A90,26 0 0 0 490,{y}" fill="none" stroke="#4aa3df" stroke-width="6"/>' + poly([(412, y + 26), (394, y + 17), (394, y + 35)], '#4aa3df') for y in (200, 320, 440)) + carrow(560, 470, 560, 170, RED) + T(640, 320, 'current up', 's') + T(160, 320, 'field circles', 's') + T(160, 350, 'round the wire', 's'))
def clock(x, y, r=55): return circ(x, y, r, '#fff') + ''.join(thin(x + math.cos(a) * (r - 6), y + math.sin(a) * (r - 6), x + math.cos(a) * (r - 14), y + math.sin(a) * (r - 14), INK, 3) for a in [k * math.pi / 6 for k in range(12)]) + thin(x, y, x, y - r * .62, INK, 5) + thin(x, y, x + r * .4, y + r * .1, RED, 4) + dot(x, y, 5)
put(U4, 'term.28', title('Sunlight takes time to reach us') + ''.join(thin(110 + math.cos(a) * 66, 320 + math.sin(a) * 66, 110 + math.cos(a) * 92, 320 + math.sin(a) * 92, '#f2a516', 6) for a in [k * math.pi / 8 for k in range(16)]) + circ(110, 320, 60, '#ffd84a') + earth(700, 320, 40) + '<line x1="200" y1="320" x2="640" y2="320" stroke="#f2a516" stroke-width="8" stroke-dasharray="2 14" stroke-linecap="round"/>' + poly([(655, 320), (630, 308), (630, 332)], '#f2a516') + clock(400, 190, 62) + T(400, 400, 'about 8 minutes 20 seconds', 't') + T(400, 440, 'for light to cross the gap', 's'))
def gridsag(D=70, cx=400, cy=300, sig=120, x0=60, x1=740, y0=100, y1=500, step=40):
    def sag(x, y): return D * math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * sig * sig))
    b = ''
    for y in range(y0, y1 + 1, step): b += '<polyline points="' + ' '.join(f'{x},{y + sag(x, y):.1f}' for x in range(x0, x1 + 1, 10)) + '" fill="none" stroke="#4a6fa5" stroke-width="3"/>'
    for x in range(x0, x1 + 1, step): b += '<polyline points="' + ' '.join(f'{x},{y + sag(x, y):.1f}' for y in range(y0, y1 + 1, 10)) + '" fill="none" stroke="#4a6fa5" stroke-width="3"/>'
    return b, sag
gb, gsag = gridsag()
put(U4, 'term.32', title('A heavy ball bends the sheet') + gb + circ(400, 300 + gsag(400, 300) - 10, 42, '#555') + T(400, 570, 'the flat grid sags where the heavy ball sits', 's'))
gb2, gsag2 = gridsag(90, 400, 300, 130)
put(U4, 'expl.16', title('A grid in space bends round the Sun') + gb2 + circ(400, 300 + gsag2(400, 300) - 14, 46, '#ffd84a') + '<ellipse cx="400" cy="395" rx="230" ry="60" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="8 7"/>' + circ(630, 395, 16, '#4aa3df') + T(400, 570, 'the Earth follows a curved line of the grid', 's'))
def train(x, y, s=1):
    return g(path('M-230,0 L-230,-70 Q-230,-96 -200,-96 L140,-96 Q220,-96 250,-20 Q256,0 240,0Z', '#fffdf2') + rect(-200, -80, 330, 30, '#4aa3df', 8) + ''.join(rect(-190 + i * 62, -74, 44, 18, '#e8f4fa', 4) for i in range(5)) + path('M-230,-20 L240,-20', 'none', 3, '#e8593b'), x, y, s)
put(U4, 'term.35', title('A maglev train hovers above its track') + train(400, 350, 1.2) + rect(60, 395, 680, 40, '#8f8f98', 6) + rect(300, 435, 200, 80, '#8f8f98', 6) + '<line x1="640" y1="350" x2="640" y2="395" stroke="#e8593b" stroke-width="3"/>' + thin(626, 350, 654, 350, RED, 3) + thin(626, 395, 654, 395, RED, 3) + T(640, 490, 'a finger-width gap', 's') + thin(640, 470, 640, 440) + T(400, 570, 'magnets lift it: no wheels touch the track', 's'))
put(U4, 'expl.19', title('Magnets hold the train up') + train(400, 330, 1.2) + rect(60, 400, 680, 40, '#8f8f98', 6) + rect(300, 440, 200, 80, '#8f8f98', 6) + ''.join(carrow(x, 396, x, 336, BLUE) for x in (190, 290, 400, 510, 610)) + T(400, 575, 'field arrows in the gap push the train up', 's'))
moon = lambda x, y, r: circ(x, y, r, '#c9ced8') + circ(x - r * .3, y - r * .2, r * .2, '#a8adb8') + circ(x + r * .25, y + r * .3, r * .15, '#a8adb8')
put(U4, 'term.37', title('The Moon circles the Earth') + '<ellipse cx="400" cy="320" rx="270" ry="170" fill="none" stroke="#1f2440" stroke-width="3" stroke-dasharray="9 8"/>' + earth(400, 320, 62) + moon(640, 215, 30) + carrow(610, 232, 500, 290, RED) + T(570, 300, 'pull', 's').replace('x="570"', 'x="590"') + T(400, 560, 'the pull of the Earth keeps bending its path round the Earth', 's'))
rays = ''.join(thin(400 + math.cos(a) * (95 + 8 * (k % 3)), 300 + math.sin(a) * (95 + 8 * (k % 3)), 400 + math.cos(a) * (140 + 22 * ((k * 7) % 4)), 300 + math.sin(a) * (140 + 22 * ((k * 7) % 4)), '#fff6e0', 5) for k, a in enumerate([j * math.pi / 14 for j in range(28)]))
put(U4, 'term.38', rays + circ(400, 300, 112, '#fff6e0', ) .replace('fill="#fff6e0"', 'fill="#fff6e0" stroke="none" opacity=".45"') + circ(400, 300, 92, '#0e1230') + wtext(400, 52, 'The Moon covers the Sun', 26, 700) + wtext(400, 570, 'only a glowing ring of light is left', 21), '#1f2a52')
def garrow(x, y1, y2, w, col, op=1):
    hl = w * 2.4; d = -1 if y2 < y1 else 1
    return f'<g opacity="{op}">' + thin(x, y1, x, y2 - d * hl, col, w) + poly([(x, y2), (x - w * 1.4, y2 - d * hl), (x + w * 1.4, y2 - d * hl)], col) + '</g>'
def bucket(x, y, s=1): return g(path('M-36,0 L36,0 L28,60 L-28,60Z', '#8b5a2b') + path('M-36,0 Q0,-50 36,0', 'none', 4), x, y, s)
put(U4, 'term.0', title('Pushes and pulls are forces') + rect(60, 130, 200, 360, '#a9794a', 6) + rect(80, 150, 160, 150, '#b98a5a', 4) + rect(80, 320, 160, 150, '#b98a5a', 4) + circ(222, 320, 10, '#f6c744') + carrow(10, 320, 75, 320, RED) + T(160, 540, 'push the door', 's')
    + rect(430, 110, 260, 22, '#8f8f98', 6) + thin(560, 132, 560, 360, '#8b5a2b', 6) + bucket(560, 360, 1.1) + carrow(600, 340, 600, 220, RED) + T(560, 540, 'pull the rope', 's'))
def spring_scale(x, y, ex):
    return g(thin(0, -90, 0, -50, INK, 5) + circ(0, -96, 10, 'none') + rect(-24, -50, 48, 160, '#e8f4fa', 10) + ''.join(thin(-24, -30 + k * 20, -10, -30 + k * 20, INK, 3) for k in range(6)) + rect(-6, 20 + ex, 12, 40, '#c9442b', 2) + thin(0, 110, 0, 150, INK, 5), x, y)
sack = lambda x, y: path(f'M{x-60},{y} Q{x-80},{y+80} {x-50},{y+130} L{x+50},{y+130} Q{x+80},{y+80} {x+60},{y} Q{x},{y-20} {x-60},{y}Z', '#fffdf2') + rect(x - 36, y + 50, 72, 40, '#e8593b', 4) + f'<text x="{x}" y="{y+80}" text-anchor="middle" style="font:700 18px sans-serif;fill:#fff">SUGAR</text>'
put(U4, 'term.10', title('Weighing a bag of sugar') + rect(300, 90, 200, 14, '#8f8f98', 4) + spring_scale(400, 170, 40) + thin(400, 320, 400, 345, INK, 4) + sack(400, 340) + carrow(520, 380, 520, 500, RED) + T(640, 440, 'weight: the pull', 's') + T(640, 470, 'of the Earth', 's') + T(180, 300, 'spring stretches', 's') + thin(235, 296, 372, 250, INK, 2))
put(U4, 'expl.2', title('The pull gets weaker with distance') + ''.join(magnet(x, my, 170, 60, False) + clip(x, 478, 1.5) for x, my in ((140, 350), (400, 230), (660, 110))) + garrow(140, 440, 392, 16, RED) + garrow(400, 440, 270, 8, RED) + T(140, 560, 'near: strong pull', 's') + T(400, 560, 'higher: weaker', 's') + T(660, 560, 'far: faint', 's') + garrow(660, 440, 150, 4, RED, .45))
put(U4, 'expl.3', title('What lies between the magnet and the clip?') + magnet(200, 120, 190, 60, False) + rect(100, 222, 200, 10, '#fff', 2) + clip(200, 340, 1.4) + carrow(200, 400, 200, 250, BLUE) + T(200, 480, 'paper: the clip is held', 's') + magnet(600, 120, 190, 60, False) + rect(510, 222, 180, 14, '#8f8f98', 3) + clip(630, 520, 1.4, 70) + rect(420, 545, 360, 8, '#a9794a', 2) + T(600, 590, 'steel lid: the clip falls', 's'))
put(U4, 'expl.6', title('How does the Sun pull the Earth?') + ''.join(thin(110 + math.cos(a) * 80, 320 + math.sin(a) * 80, 110 + math.cos(a) * 108, 320 + math.sin(a) * 108, '#f2a516', 6) for a in [k * math.pi / 8 for k in range(16)]) + circ(110, 320, 74, '#ffd84a') + earth(690, 320, 40) + carrow(650, 400, 210, 400, RED) + '<text x="440" y="285" text-anchor="middle" style="font:700 120px sans-serif;fill:#e8593b">?</text>' + T(430, 470, 'a pull across empty space', 's'))
put(U4, 'expl.7', title('The field is strongest near the magnet') + magnet(400, 300, 200, 60) + ''.join(
    carrow(400 + dx - ux * ln / 2, 300 + dy - uy * ln / 2, 400 + dx + ux * ln / 2, 300 + dy + uy * ln / 2, '#4a6fa5')
    for r0 in (105, 165, 225) for ang in range(0, 360, 30) for dx, dy in [(r0 * math.cos(math.radians(ang)) * 1.15, r0 * math.sin(math.radians(ang)))]
    for ux, uy, _ in [bfield(dx, dy)] for ln in [{105: 62, 165: 38, 225: 24}[r0]] if not (abs(dx) < 140 and abs(dy) < 60)))
put(U4, 'expl.9', title('The Earth as a magnet') + field_lines(400, 310, (150, 215, 280), 0, 0, True, rmask=125, col=BLUE, w=4) + circ(400, 310, 125, '#7a4a2b') + circ(400, 310, 112, '#d9822b') + circ(400, 310, 72, '#f6c744') + circ(400, 310, 34, '#fff0b8') + path('M345,290 Q375,270 400,292 Q430,312 458,285 M340,340 Q375,320 405,345 Q430,360 462,335', 'none', 3, '#d9822b') + T(640, 300, 'liquid outer core', 's') + thin(600, 296, 465, 300, INK, 2) + T(640, 120, 'lines run out', 's') + T(640, 148, 'near the south pole', 's') + T(640, 520, 'and back in near', 's') + T(640, 548, 'the north pole', 's'))

put(U2, 'expl.7', title('Thick wire, thin filament') + rect(60, 100, 680, 130, '#e8a07a', 50) + ''.join(circ(100 + i * 52, y, 9, BLUE) for i in range(13) for y in (130, 165, 200)) + ''.join(sarrow(95 + i * 104, 118, 125 + i * 104, 118, RED) for i in range(6)) + T(400, 265, 'thick copper wire: the dots flow easily', 's')
    + '<path d="M80,420 ' + ' '.join(f'Q{80 + k * 40 + 20},{360 if k % 2 == 0 else 480} {80 + k * 40 + 40},420' for k in range(16)) + '" fill="none" stroke="#ffe066" stroke-width="40" stroke-opacity=".55" stroke-linecap="round"/>' + '<path d="M80,420 ' + ' '.join(f'Q{80 + k * 40 + 20},{385 if k % 2 == 0 else 455} {80 + k * 40 + 40},420' for k in range(16)) + '" fill="none" stroke="#1f2440" stroke-width="13" stroke-linecap="round"/><path d="M80,420 ' + ' '.join(f'Q{80 + k * 40 + 20},{385 if k % 2 == 0 else 455} {80 + k * 40 + 40},420' for k in range(16)) + '" fill="none" stroke="#ffb020" stroke-width="7" stroke-linecap="round"/>'
    + ''.join(circ(x, y, 8, BLUE) for x, y in ((120, 410), (135, 428), (150, 415), (260, 395), (272, 415), (290, 430), (420, 440), (430, 420), (445, 405), (560, 410), (575, 430), (590, 415))) + T(400, 530, 'thin coiled filament: dots crowd and bump, and it glows', 's'))
def mini_loop(x, y, cells, glow, label):
    b = wire([(x, y), (x + 460, y), (x + 460, y + 150), (x, y + 150), (x, y)])
    b += ''.join(cell(x + 80 + c * 90, y, .5) for c in range(cells))
    b += ''.join(bulb(x + 160 + k * 100, y + 150, .5, True, glow) for k in range(3))
    return b + circ(x, y + 75, 26, '#fff') + T(x, y + 84, 'A', 's') + T(x + 230, y + 220, label, 's')
put(U2, 'expl.11', title('More cells, brighter bulbs') + mini_loop(80, 110, 1, True, 'one cell: three dim bulbs, small reading') + mini_loop(80, 360, 3, False, 'three cells: three bright bulbs'))
put(U2, 'expl.14', title('Same push, used up at different rates') + cellv(100, 120, 1, .35) + cellv(480, 120, 1, .92) + wire([(190, 140), (300, 140), (300, 410)]) + bulb(300, 460, .8) + wire([(570, 140), (650, 140), (650, 400)]) + circ(650, 450, 55, '#fff') + thin(650, 450, 650, 415, INK, 5) + thin(650, 450, 675, 460, INK, 5) + T(145, 360, 'level falls fast', 's') + T(525, 360, 'level barely moves', 's') + T(300, 570, 'bright bulb', 's') + T(650, 540, 'small clock', 's'))
put(U2, 'expl.12', title('A longer stretch of lead, a dimmer bulb') + ''.join(
    rect(80, y - 18, 300, 36, '#444', 18) + wire([(80, y), (60, y), (60, y + 55), (640, y + 55), (640, y + 30)]) + cell(350, y + 55, .4) + circ(cx, y, 12, '#c9ced8') + wire([(cx, y - 12), (cx, y - 36), (640, y - 36), (640, y - 26)]) + bulb(640, y + 8, .45, True, d) + T(110, y + 100, lab, 's', 'start')
    for y, cx, d, lab in ((130, 130, False, 'short stretch of lead: bright'), (310, 230, True, 'longer stretch: dimmer'), (490, 340, True, 'longest stretch: dimmest'))))

import random as _r
def stars(n, seed, y1=420):
    r = _r.Random(seed); return ''.join(f'<circle cx="{r.uniform(10, 790):.0f}" cy="{r.uniform(70, y1):.0f}" r="{r.choice([1.5, 2, 2.5, 3]):.1f}" fill="#fff6e0"/>' for _ in range(n))
put(U4, 'term.20', wtext(400, 52, 'A red glow high in the night sky', 26, 700) + stars(60, 3, 380)
    + '<ellipse cx="400" cy="250" rx="320" ry="90" fill="#e8593b" fill-opacity=".28"/><ellipse cx="400" cy="260" rx="220" ry="55" fill="#e8593b" fill-opacity=".35"/>' + '<path d="M0,600 L0,470 L120,380 L220,460 L330,360 L470,470 L590,400 L700,470 L800,420 L800,600Z" fill="#111633" stroke="#fff6e0" stroke-width="2"/>'
    + '<path d="M330,360 L330,330 A40,40 0 0 1 410,330 L410,360Z" fill="#c9ced8" stroke="#1f2440" stroke-width="4"/>' + '<path d="M365,292 L375,292 L375,330 L365,330Z" fill="#111633"/>' + wtext(400, 570, 'a telescope dome on a dark mountain', 21), '#1f2a52')
put(U4, 'term.23', title('Charge flows round a loop') + wire([(150, 150), (650, 150), (650, 430), (150, 430), (150, 150)]) + cell(150, 290, .8, 90) + bulb(650, 290, 1) + ''.join(circ(x, 150, 9, BLUE) for x in range(220, 600, 70)) + ''.join(circ(x, 430, 9, BLUE) for x in range(220, 600, 70)) + ''.join(carrow(x, 120, x + 40, 120, RED) for x in (260, 400, 540)) + T(400, 520, 'the dots go all the way round, and the bulb glows', 's'))
put(U4, 'term.30', title('Ripples spreading from two heavy dots') + ''.join(circ(0, 0, 34 + k * 31, 'none').replace('class="o" fill="none"', 'fill="none" stroke="#4a6fa5" stroke-width="3" opacity="%.2f"' % (1 - k * .13)).replace('<circle ', '<circle transform="translate(400 300)" ') for k in range(1, 7)) + circ(360, 300, 20, '#1f2440') + circ(440, 300, 20, '#1f2440') + T(400, 575, 'two very heavy things circling shake space into ripples', 's'))
put(U4, 'term.42', title('Three balls joined in a bent shape') + thin(400, 250, 270, 380, '#8f8f98', 14) + thin(400, 250, 530, 380, '#8f8f98', 14) + circ(400, 250, 70, RED) + circ(270, 390, 40, '#fffdf2') + circ(530, 390, 40, '#fffdf2') + T(400, 260, 'O', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + T(270, 400, 'H', 't') + T(530, 400, 'H', 't') + T(400, 530, 'a water molecule: one oxygen, two hydrogens', 's'))
put(U4, 'term.29', wtext(400, 52, 'A ray of light crossing space', 26, 700) + stars(70, 8, 540) + '<line x1="40" y1="300" x2="740" y2="300" stroke="#ffe066" stroke-width="10" stroke-linecap="round" stroke-dasharray="1 0"/><line x1="40" y1="300" x2="740" y2="300" stroke="#fffdf2" stroke-width="3"/>' + poly([(780, 300), (735, 275), (735, 325)], '#ffe066') + wtext(400, 570, 'light keeps going, for years and years', 21), '#1f2a52')
put(U4, 'term.43', wtext(400, 52, 'A satellite in a stream of radiation', 26, 700) + stars(50, 9, 540) + g(rect(-50, -40, 100, 80, '#c9ced8', 8) + rect(-210, -26, 140, 52, '#4a6fa5', 4) + rect(70, -26, 140, 52, '#4a6fa5', 4) + thin(-70, 0, -50, 0, '#c9ced8', 6) + thin(50, 0, 70, 0, '#c9ced8', 6) + circ(0, -50, 12, '#f6c744') + thin(0, -40, 0, -50), 480, 310, 1) + ''.join(carrow(x, y, x + 90, y + 20, '#f6c744') for x, y in ((40, 150), (60, 260), (40, 370), (110, 450))) + wtext(150, 110, 'radiation', 21) + wtext(400, 570, 'electronics can be hurt by fast-moving charged dots', 21), '#1f2a52')
put(U4, 'expl.1', title('Three pulls, none by touching') + rect(10, 90, 250, 420, '#fff', 14) + rect(275, 90, 250, 420, '#fff', 14) + rect(540, 90, 250, 420, '#fff', 14)
    + magnet(135, 170, 150, 50, False) + clip(135, 310, 1.2) + carrow(135, 345, 135, 215, BLUE) + T(135, 480, 'magnet lifts clip', 's')
    + g(rect(0, -14, 150, 26, '#e8593b', 5) + ''.join(rect(6 + i * 15, 12, 7, 24, '#e8593b', 1) for i in range(9)), 325, 150) + ''.join(g(rect(0, 0, 18, 12, '#fff', 2), x, y, 1, r) for x, y, r in ((345, 330, 12), (400, 300, -10), (440, 350, 20))) + ''.join(carrow(x, y, x, y - 90, BLUE) for x, y in ((354, 320), (409, 290), (449, 340))) + T(400, 480, 'comb lifts scraps', 's')
    + circ(665, 160, 40, '#7ab648') + path('M650,125 Q665,110 680,125', 'none', 4, '#4f8a2e') + carrow(665, 220, 665, 400, RED) + T(665, 480, 'Earth pulls a lime', 's'))
put(U4, 'expl.12', title('A current turns a compass needle') + ''.join(rect(x - 140, 190, 280, 18, '#d9822b', 8) for x in (210, 590)) + circ(210, 360, 90, '#fff') + circ(590, 360, 90, '#fff') + ''.join(T(x, y, l, 's') for x in (210, 590) for l, y in (('N', 285), ('S', 450))) + compass(210, 360, 62, 0, -1) + compass(590, 360, 62, math.sin(math.radians(60)), -math.cos(math.radians(60))) + T(210, 130, 'wire: no current', 's') + T(590, 130, 'current on', 's') + carrow(520, 160, 660, 160, RED) + T(210, 520, 'needle points north', 's') + T(590, 520, 'needle turns across the wire', 's').replace('x="590"', 'x="590"'))

U3 = 'sci.evolution.human-origins.L4'
def strata(x, y, w, h, cols, wob=8):
    n = len(cols); lh = h / n; b = ''
    for i, c in enumerate(cols):
        y0, y1 = y + i * lh, y + (i + 1) * lh
        top = ' '.join(f'{x + k * w / 20:.0f},{y0 + wob * math.sin(k * .7 + i):.0f}' for k in range(21))
        bot = ' '.join(f'{x + k * w / 20:.0f},{y1 + wob * math.sin(k * .7 + i + 1):.0f}' for k in range(20, -1, -1))
        b += f'<polygon points="{top} {bot}" fill="{c}" stroke="#1f2440" stroke-width="3"/>'
    return b
BONE = '#f3ead2'
def bone(x, y, s=1, rot=0):
    return g(path('M-70,-8 Q-86,-26 -70,-34 Q-54,-38 -48,-22 L48,-22 Q54,-38 70,-34 Q86,-26 70,-8 Q86,10 70,16 Q54,20 48,4 L-48,4 Q-54,20 -70,16 Q-86,10 -70,-8Z', BONE), x, y, s, rot)
def tree(x0, y0, pts):
    """branch list: (x1,y1,x2,y2,colour)"""
    return ''.join(thin(a, b, c, d, col, 7) for a, b, c, d, col in pts)
put(U3, 'term.2', title('One twig of the tree of life') + ''.join(thin(*seg, '#7a5a2b', w) for seg, w in (
    ((400, 540, 400, 400), 16), ((400, 400, 260, 300), 12), ((400, 400, 540, 290), 12), ((260, 300, 170, 190), 8), ((260, 300, 320, 180), 8), ((540, 290, 480, 170), 8), ((540, 290, 620, 180), 8), ((170, 190, 120, 130), 5), ((170, 190, 215, 125), 5), ((620, 180, 580, 120), 5), ((620, 180, 680, 125), 5), ((320, 180, 330, 110), 5), ((480, 170, 470, 105), 5)))
    + ''.join(circ(x, y, 11, '#7ab648') for x, y in ((120, 130), (215, 125), (330, 110), (470, 105), (580, 120), (680, 125))) + '<circle cx="680" cy="125" r="30" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="9 7"/>' + T(680, 190, 'hominin', 't') + T(400, 585, 'each twig is one kind of living being, past or present', 's'))
put(U3, 'term.4', title('A bone in the rock') + path('M60,430 Q40,300 160,240 Q300,170 460,200 Q620,230 700,330 Q720,440 600,490 Q400,540 200,500 Q80,480 60,430Z', '#a8a39a') + path('M200,320 Q260,260 330,300 Q400,340 450,300', 'none', 0, '#a8a39a') + bone(350, 340, 1.1, -12) + '<polygon points="372,280 360,305 380,325 362,345 384,365 366,395 380,420 520,420 520,280" fill="#a8a39a"/>' + g(rect(0, -9, 120, 18, '#a9794a', 8) + path('M120,-14 L170,-12 L170,12 L120,14Z', '#e8c070') + thin(130, -6, 170, -6, '#c99a40', 2) + thin(130, 6, 170, 6, '#c99a40', 2), 540, 470, 1, -20) + T(330, 580, 'bone, brushed free of the rock', 's'))
put(U3, 'term.7', title('Layers of earth, oldest at the bottom') + strata(150, 110, 500, 360, ['#c9a06a', '#b5773f', '#d8c08a', '#8a5a34', '#a8a39a'], 10) + T(400, 550, 'five layers laid down one after another', 's') + carrow(100, 440, 100, 140, INK) + T(75, 120, 'newer', 's') + T(75, 470, 'older', 's'))
put(U3, 'term.8', title('Volcanic ash leaves a stripe') + path('M60,520 L200,220 L240,220 L380,520Z', '#7a5a4a') + path('M190,230 Q130,150 200,110 Q240,60 300,110 Q360,90 340,160 Q380,200 300,220 Q250,240 190,230Z', '#a8a39a') + ''.join(circ(x, y, 7, '#8f8f98') for x, y in ((110, 90), (300, 60), (360, 110), (150, 60))) + strata(470, 150, 270, 340, ['#c9a06a', '#b5773f', '#d8c08a', '#8a5a34'], 6) + '<polygon points="470,300 740,296 740,318 470,322" fill="#cfcfd6" stroke="#1f2440" stroke-width="3"/>' + T(600, 540, 'thin grey ash layer in a cliff', 's') + T(210, 560, 'volcano', 's'))
def dot_clock(x, y, r):
    return circ(x, y, r, '#fff') + ''.join(dot(x + math.cos(math.radians(k * 30 - 90)) * (r - 14), y + math.sin(math.radians(k * 30 - 90)) * (r - 14), 6) for k in range(12)) + thin(x, y, x, y - r * .5, INK, 5) + thin(x, y, x + r * .35, y + r * .1, RED, 4) + dot(x, y, 5)
put(U3, 'term.9', title('Charcoal can tell its age') + path('M120,420 Q100,340 170,320 Q200,270 260,300 Q330,290 340,350 Q370,420 300,440 Q220,470 120,420Z', '#2a2a30') + ''.join(thin(x, y, x + 24, y + 12, '#555', 4) for x, y in ((160, 360), (230, 340), (270, 390))) + dot_clock(580, 330, 120) + T(230, 500, 'charcoal', 's') + T(580, 500, 'its atoms tick like a clock', 's'))
put(U3, 'term.10', title('A single footprint') + rect(40, 300, 720, 240, '#c9a06a', 0) + g(path('M0,-60 Q40,-60 38,-10 Q36,40 20,70 Q0,85 -22,70 Q-34,30 -30,-20 Q-26,-60 0,-60Z', '#a9794a') + ''.join(el(x, y, r, r * 1.2, '#a9794a') for x, y, r in ((-24, -82, 10), (-4, -88, 9), (14, -84, 8), (30, -72, 7), (-40, -66, 8))), 380, 425, 1.2) + g('<circle r="135" fill="#e8f4fa" fill-opacity=".45" class="o"/>' + thin(95, 95, 150, 150, '#8b5a2b', 22), 380, 410, 1) + T(400, 580, 'a magnifying glass over one print in the ground', 's'))
put(U3, 'term.14', title('A teardrop-shaped handaxe') + path('M200,100 Q290,230 330,370 Q300,490 200,490 Q100,490 70,370 Q110,230 200,100Z', '#a8a39a') + path('M200,150 Q260,260 285,375 M200,150 Q140,260 115,375', 'none', 3, '#7a756c') + path('M590,110 Q640,250 650,400 Q620,490 590,490 Q560,490 530,400 Q540,250 590,110Z', '#a8a39a') + T(200, 545, 'front', 't') + T(590, 545, 'side: thin', 't'))
put(U3, 'term.17', title('Ash and burnt stones in the earth') + strata(60, 120, 680, 400, ['#c9a06a', '#b5773f', '#8a5a34'], 6) + el(400, 330, 210, 36, '#cfcfd6') + ''.join(g(poly([(-16, 4), (-8, -14), (12, -12), (18, 6), (2, 14)], '#5a3a34'), x, y, 1, r) for x, y, r in ((320, 332, 10), (370, 322, 40), (430, 338, 70), (480, 326, 20))) + T(400, 565, 'an ash lens with burnt stones in it', 's'))
STONE = 'M200,230 Q250,140 400,150 Q560,150 600,260 Q620,380 500,430 Q360,470 250,420 Q170,370 200,230Z'
put(U3, 'term.18', title('A stone with cut lines') + f'<defs><clipPath id="cps"><path d="{STONE}"/></clipPath></defs>' + path(STONE, '#b5483a') + '<g clip-path="url(#cps)">' + ''.join(thin(240 + k * 40, 150, 300 + k * 40, 450, '#6a241c', 5) for k in range(-1, 8)) + ''.join(thin(580, 170 + k * 40, 220, 240 + k * 40, '#6a241c', 5) for k in range(-1, 8)) + '</g>' + path(STONE, 'none') + T(400, 540, 'red ochre with lines cut into it', 's'))
put(U3, 'term.19', title('Three heaps of ground colour') + ''.join(path(f'M{x-110},470 Q{x-60},470 {x-40},400 Q{x},250 {x+40},400 Q{x+60},470 {x+110},470Z', c) for x, c in ((160, '#b5483a'), (400, '#e0b040'), (640, '#8a5a34'))) + T(160, 530, 'red', 's') + T(400, 530, 'yellow', 's') + T(640, 530, 'brown', 's') + T(400, 580, 'ochre earth, ground into powder', 's'))

put(U3, 'term.22', title('A string of tiny sea shells') + '<path d="M60,220 Q400,520 740,220" fill="none" stroke="#8b5a2b" stroke-width="5"/>' + ''.join(g(el(0, 0, 22, 15, '#f4d9c4') + thin(-14, 0, 14, 0, '#c99a7a', 3) + el(0, 0, 4, 3, '#8b5a2b'), 90 + k * 56, 0, 1, 0).replace('translate(' + str(90 + k * 56) + ' 0)', 'translate(' + f'{90 + k * 56} {220 + 300 * (1 - ((90 + k * 56 - 400) / 340) ** 2) * 0.5 + 8:.0f})') for k in range(12)) + T(400, 540, 'sea shells with holes, threaded together', 's'))
put(U3, 'term.23', title('Skin in cross-section') + path('M60,180 Q230,150 400,180 Q570,210 740,180 L740,230 Q570,260 400,230 Q230,200 60,230Z', '#e8b887') + ''.join(circ(100 + k * 58, 190 + 14 * math.sin(k * .8), 7, '#4a2a1a') for k in range(12)) + path('M60,230 Q230,200 400,230 Q570,260 740,230 L740,480 L60,480Z', '#f4a6a0') + ''.join(path(f'M{150 + k * 180},300 Q{170 + k * 180},360 {150 + k * 180},430', 'none', 5, '#c9442b') for k in range(4)) + T(400, 110, 'top layer: dark dots', 's') + T(400, 150, 'melanin, a dark pigment', 's') + T(400, 530, 'skin below', 's'))
put(U3, 'term.27', title('Seeds: lots of kinds, or only two') + ''.join(path(f'M{x-150},330 L{x+150},330 Q{x+130},510 {x},510 Q{x-130},510 {x-150},330Z', '#e9b872') for x in (210, 590)) + ''.join(circ(100 + (k * 37) % 220, 360 + (k * 23) % 90, 11, c) for k, c in enumerate(['#e8593b', '#f6c744', '#4aa3df', '#7ab648', '#8a5a34', '#f4a6b8', '#7a4fb0', '#ff9a3c'] * 4)) + ''.join(circ(480 + (k * 37) % 220, 360 + (k * 23) % 90, 11, ['#e8593b', '#f6c744'][k % 2]) for k in range(32)) + T(210, 570, 'many kinds', 't') + T(590, 570, 'only two kinds', 't'))
put(U3, 'term.31', title('The sea was once much higher') + rect(0, 80, 480, 440, '#b5a58a', 0) + strata(0, 80, 480, 440, ['#c9a06a', '#b5a58a', '#a8a39a'], 8) + '<rect x="480" y="400" width="320" height="200" fill="#4aa3df" stroke="#1f2440" stroke-width="3"/>' + '<path d="M480,400 q40,-14 80,0 t80,0 t80,0 t80,0" fill="none" stroke="#fff" stroke-width="5"/>' + '<line x1="0" y1="220" x2="480" y2="220" stroke="#2a78b8" stroke-width="6" stroke-dasharray="3 12" stroke-linecap="round"/>' + T(240, 190, 'faint old sea line, high on the cliff', 's') + T(640, 470, 'sea now', 's') + T(240, 570, 'ground rises and sea levels change over time', 's'))
put(U3, 'term.36', title('Shiny rocks and a lump of ochre') + ''.join(path(f'M{x},{y} L{x+30},{y-24} L{x+66},{y-14} L{x+74},{y+22} L{x+30},{y+34}Z', c) for x, y, c in ((120, 420, '#4aa3df'), (190, 430, '#7a4fb0'), (260, 420, '#2a2a30'), (150, 380, '#f6c744'), (220, 385, '#7ab648'), (180, 340, '#f4a6b8'), (115, 360, '#c9ced8'))) + path('M470,420 Q450,320 540,300 Q640,290 660,380 Q650,450 560,460 Q480,460 470,420Z', '#b5483a') + T(210, 510, 'shiny rocks', 's') + T(560, 510, 'ochre', 's'))
def bead_curve(x0, x1, ytop, sag, n, cols):
    b = f'<path d="M{x0},{ytop} Q{(x0 + x1) / 2},{ytop + 2 * sag} {x1},{ytop}" fill="none" stroke="#8b5a2b" stroke-width="5"/>'
    for k in range(n):
        t = (k + .5) / n; x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * (x0 + x1) / 2 + t * t * x1; y = (1 - t) ** 2 * ytop + 2 * t * (1 - t) * (ytop + 2 * sag) + t * t * ytop
        b += circ(x, y, 14, cols[k % len(cols)])
    return b
put(U3, 'term.20', title('A string of beads, a pattern') + bead_curve(50, 360, 170, 130, 11, ['#e8593b', '#f6c744', '#4aa3df', '#fffdf2']) + rect(430, 150, 300, 300, '#fff', 8) + ''.join(circ(470 + (k % 6) * 46, 195 + (k // 6) * 70, 15, ['#e8593b', '#f6c744', '#4aa3df', '#fffdf2'][(k % 6) % 4]) for k in range(24)) + T(205, 500, 'beads on a string', 's') + T(580, 500, 'the same pattern repeats', 's'))
def helix(x0, x1, y, amp=26, n=14, col1='#4aa3df', col2='#e8593b'):
    pts1, pts2 = [], []
    for k in range(0, 121):
        x = x0 + (x1 - x0) * k / 120; a = 2 * math.pi * n * k / 120
        pts1.append((x, y + amp * math.sin(a))); pts2.append((x, y - amp * math.sin(a)))
    b = ''
    for k in range(0, 121, 4):
        b += thin(pts1[k][0], pts1[k][1], pts2[k][0], pts2[k][1], '#8f8f98', 3)
    pl = lambda pts, c: f'<polyline points="{" ".join(f"{x:.1f},{yy:.1f}" for x, yy in pts)}" fill="none" stroke="{c}" stroke-width="6"/>'
    return b + pl(pts1, col1) + pl(pts2, col2)
put(U3, 'term.34', title('A short stretch of a long DNA thread') + helix(40, 760, 300, 30, 18) + '<rect x="330" y="240" width="150" height="120" rx="14" fill="#ffd84a" fill-opacity=".45" stroke="#f2a516" stroke-width="5"/>' + T(405, 215, 'a short bright stretch', 's') + T(400, 440, 'DNA runs on and on, far past the edges of the picture', 's'))
def branch(x, y, ang, ln, depth, cols):
    if depth == 0: return ''
    x2, y2 = x + math.cos(ang) * ln, y + math.sin(ang) * ln
    col = cols[min(len(cols) - 1, int((1 - depth / 5) * len(cols)))]
    b = thin(x, y, x2, y2, col, 3 + depth * 2.2)
    return b + branch(x2, y2, ang - .45, ln * .78, depth - 1, cols) + branch(x2, y2, ang + .4, ln * .78, depth - 1, cols)
put(U3, 'term.38', title('Change builds up along the branches') + branch(60, 300, 0, 130, 5, ['#8f8f98', '#a8a39a', '#e0b040', '#e8843b', '#e8593b']) + T(400, 560, 'the colour shifts a little along every branch', 's'))
put(U3, 'expl.0', title('Our nearest relatives on the tree') + ''.join(thin(*sg, '#7a5a2b', 7) for sg in (
    (50, 193, 130, 193), (130, 110, 130, 277), (130, 110, 560, 110), (130, 277, 230, 277), (230, 200, 230, 355), (230, 200, 560, 200), (230, 355, 330, 355),
    (330, 290, 330, 420), (330, 290, 560, 290), (330, 420, 440, 420), (440, 380, 440, 460), (440, 380, 560, 380), (440, 460, 560, 460)))
    + ''.join(circ(560, y, 11, '#7ab648') for y in (110, 200, 290, 380, 460))
    + T(585, 116, 'orangutan', 's', 'start') + T(585, 206, 'gorilla', 's', 'start') + T(585, 296, 'human', 's', 'start') + T(585, 386, 'chimpanzee', 's', 'start') + T(585, 466, 'bonobo', 's', 'start')
    + '<text x="385" y="352" text-anchor="middle" style="font:700 56px sans-serif;fill:#e8593b">?</text>' + T(400, 545, 'where did the human branch part from', 's') + T(400, 575, 'the chimpanzee and bonobo branches?', 's'))
put(U3, 'expl.1', title('A bone between two ash layers') + strata(100, 110, 500, 360, ['#c9a06a', '#cfcfd6', '#b5773f', '#d8c08a', '#cfcfd6', '#8a5a34'], 6) + bone(350, 300, .9, -8) + T(620, 205, 'younger ash', 's', 'start') + T(620, 385, 'older ash', 's', 'start') + thin(610, 200, 560, 200, INK, 2) + thin(610, 380, 560, 380, INK, 2) + T(620, 300, 'bone', 's', 'start') + thin(610, 296, 450, 300, INK, 2) + T(400, 560, 'the bone is older than the top ash and younger than the bottom ash', 's'))
def skull(x, y, s=1): return g(el(0, 0, 13, 12, '#f3ead2') + rect(-8, 8, 16, 9, '#f3ead2', 3) + circ(-5, -1, 3, '#1f2440').replace('class="o"', '') + circ(5, -1, 3, '#1f2440').replace('class="o"', ''), x, y, s)
tips1 = [(100, 300), (160, 285), (230, 280), (300, 300), (360, 295), (430, 285), (500, 300), (600, 290), (670, 300)]
put(U3, 'expl.5', title('A bushy tree, not a ladder') + ''.join(thin(*sg, '#7a5a2b', w) for sg, w in (((400, 570, 400, 470), 14), ((400, 470, 240, 390), 9), ((400, 470, 420, 400), 9), ((400, 470, 560, 380), 9), ((240, 390, 100, 300), 5), ((240, 390, 160, 285), 5), ((240, 390, 230, 280), 5), ((240, 390, 300, 300), 5), ((420, 400, 360, 295), 5), ((420, 400, 430, 285), 5), ((420, 400, 500, 300), 5), ((560, 380, 600, 290), 5), ((560, 380, 670, 300), 5), ((560, 380, 590, 250), 7), ((590, 250, 620, 120), 6)))
    + ''.join(skull(x, y - 12) for x, y in tips1) + skull(620, 108, 1.2) + T(330, 215, 'many kinds lived side by side', 's') + T(620, 80, 'the one line still living', 's'))
put(U3, 'expl.16', title('Jwalapuram: a dig wall') + strata(100, 100, 600, 400, ['#c9a06a', '#b5773f', '#eeeeee', '#d8c08a', '#8a5a34'], 6) + ''.join(g(poly([(-9, 7), (0, -9), (10, 7)], '#6f6f78'), x, y, 1, r) for x, y, r in ((200, 170, 10), (330, 190, 40), (470, 160, -20), (590, 185, 15), (240, 380, 5), (380, 360, 30), (520, 395, -30), (630, 370, 20), (300, 450, 0), (560, 455, 20), (180, 440, 40))) + T(400, 295, 'pale band of volcanic ash', 's') + T(400, 555, 'stone tools sit both below and above the ash', 's'))
put(U3, 'expl.9', title('Ash deep in a cave') + path('M0,370 L0,600 L300,600 L300,370Z', '#7ab648') + ''.join(path(f'M{x},370 Q{x+8},{330 + (k % 3) * 10} {x+16},370', 'none', 4, '#4f8a2e') for k, x in enumerate(range(10, 280, 16))) + path('M110,370 C110,330 140,320 130,280 C170,310 190,330 175,370Z', '#f08a3c') + path('M130,370 C130,345 150,340 145,315 C165,335 170,350 160,370Z', '#ffd84a') + poly([(240, 90), (200, 190), (232, 190), (205, 280), (270, 160), (236, 160)], '#ffe066')
    + '<path d="M300,200 Q500,150 760,220 L760,600 L300,600Z" fill="#a8a39a" stroke="#1f2440" stroke-width="4"/>' + '<path d="M300,420 Q400,380 460,340 Q560,300 640,340 Q700,380 700,470 Q700,560 600,560 L300,560Z" fill="#3a3340" stroke="#1f2440" stroke-width="4"/>' + el(610, 520, 70, 16, '#cfcfd6') + ''.join(g(rect(-8, -3, 16, 6, '#5a3a34', 3), x, y, 1, r) for x, y, r in ((585, 505, 20), (625, 508, -15), (650, 512, 40))) + T(520, 140, 'cave in the rock', 's') + T(520, 596, 'a small ash lens, with burnt bone', 's').replace('y="596"', 'y="590"') + T(140, 440, 'lightning grass fire', 's').replace('x="140"', 'x="150"') + T(150, 465, 'outside', 's'))

put(U3, 'term.12', title('A trail of footprints in ash') + rect(0, 300, 800, 300, '#cfcfd6', 0) + path('M560,300 L640,170 L700,170 L780,300Z', '#7a5a4a') + path('M650,175 Q620,130 660,110 Q700,90 720,120 Q730,160 700,175Z', '#a8a39a') + ''.join(g(path('M0,-26 Q16,-26 14,-4 Q12,16 6,28 Q0,34 -8,28 Q-14,12 -12,-8 Q-10,-26 0,-26Z', '#8f8f98') + ''.join(circ(x, -34, 4, '#8f8f98') for x in (-8, 0, 8)), 80 + k * 70, 560 - k * 38 + (k % 2) * 16, 1.2, 15) for k in range(8)) + T(540, 580, 'a line of prints across soft ash', 's'))
put(U3, 'term.13', title('Striking a stone to make a sharp flake') + path('M200,420 Q180,340 260,320 Q380,300 440,340 Q480,400 400,450 Q290,470 200,420Z', '#a8a39a') + g(path('M-60,-14 Q-60,-50 0,-52 Q60,-48 56,-6 Q40,26 -20,24 Q-60,20 -60,-14Z', '#6f6f78'), 360, 190, 1, 25) + carrow(460, 90, 400, 250, RED) + poly([(500, 330), (560, 360), (520, 400), (480, 380)], '#c9c4ba') + carrow(450, 330, 500, 310, ORG) + T(260, 520, 'the big stone', 's') + T(360, 90, 'strike', 's') + T(560, 440, 'a sharp flake flies off', 's'))
put(U3, 'term.32', title('A skull and a jaw, found apart') + path('M100,330 Q90,170 240,150 Q390,140 410,260 Q412,320 360,350 L330,420 L200,420 L170,370 Q110,360 100,330Z', '#f3ead2') + circ(190, 270, 26, '#1f2440') + circ(300, 270, 26, '#1f2440') + path('M235,320 L250,300 L262,320Z', '#1f2440') + path('M520,330 Q520,430 620,440 Q720,430 720,330 L690,330 Q690,400 620,410 Q550,400 550,330Z', '#f3ead2') + ''.join(rect(558 + k * 22, 322, 12, 14, '#fffdf2', 2) for k in range(7)) + '<path d="M410,300 C450,280 480,300 520,330" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="3 10" stroke-linecap="round"/>' + T(250, 480, 'skull', 's') + T(620, 480, 'jaw', 's') + T(400, 560, 'a thread joins them: did they belong together?', 's'))

def mini_bulb(x, y, level):
    """level 0 dull, 1 normal, 2 bright"""
    return bulb(x, y, .42, True, level == 0) if level != 2 else bulb(x, y, .5, True, False)
def grid_circuits():
    b = ''
    for r in range(3):
        for c in range(3):
            x0, y0 = 170 + c * 190, 140 + r * 130
            b += rect(x0, y0, 170, 115, '#fff', 10)
            lv = 1 if r == c else (2 if r > c else 0)
            for k in range(c + 1): b += mini_bulb(x0 + 85 + (k - c / 2) * 44, y0 + 58, lv)
    b += ''.join(T(110, 205 + r * 130, f'{r + 1} cell' + ('s' if r else ''), 's') for r in range(3)) + ''.join(T(255 + c * 190, 115, f'{c + 1} bulb' + ('s' if c else ''), 's') for c in range(3))
    return b
put(U2, 'expl.10', title('Cells and bulbs: how bright?') + grid_circuits() + T(400, 570, 'same number of each: always the same brightness', 's'))
put(U2, 'term.26', title('A rotary knob with a track inside') + circ(400, 300, 190, '#8f8f98') + circ(400, 300, 140, '#c9ced8') + '<path d="M400,300 m0,-110 a110,110 0 1 1 -77,31" fill="none" stroke="#444" stroke-width="12" stroke-linecap="round"/>' + circ(400, 300, 16, '#555') + thin(400, 300, 400, 190, RED, 10) + T(400, 560, 'turning the knob moves along a thin track', 's'))
put(U4, 'term.40', title('A magnet holds a paper on a door') + rect(200, 90, 400, 480, '#c9ced8', 14) + rect(540, 300, 20, 100, '#8f8f98', 8) + rect(260, 170, 220, 280, '#fff', 4) + ''.join(thin(285, 215 + i * 32, 455, 215 + i * 32, '#8f8f98', 3) for i in range(6)) + circ(370, 190, 28, RED) + circ(370, 190, 10, '#c9442b') + T(680, 280, 'steel door', 's'))
put(U4, 'expl.5', title('An old palm-leaf page') + path('M40,170 L760,170 L760,430 L40,430Z', '#e8d29a') + ''.join(thin(40, 190 + k * 26, 760, 190 + k * 26, '#c9a54a', 2) for k in range(9)) + ''.join(circ(x, 300, 14, '#fff6e0') for x in (110, 690)) + earth(400, 300, 70) + ''.join(carrow(400 + math.cos(a) * 160, 300 + math.sin(a) * 120, 400 + math.cos(a) * 100, 300 + math.sin(a) * 76, RED) for a in [math.radians(k) for k in range(0, 360, 45)]) + T(400, 490, 'a drawing: a round Earth, with pulls pointing in', 's'))
put(U3, 'term.24', title('Sunlight on skin') + ''.join(thin(130 + math.cos(a) * 62, 130 + math.sin(a) * 62, 130 + math.cos(a) * 88, 130 + math.sin(a) * 88, '#f2a516', 6) for a in [k * math.pi / 8 for k in range(16)]) + circ(130, 130, 56, '#ffd84a') + path('M60,360 Q230,330 400,360 Q570,390 740,360 L740,410 Q570,440 400,410 Q230,380 60,410Z', '#e8b887') + path('M60,410 Q230,380 400,410 Q570,440 740,410 L740,540 L60,540Z', '#f4a6a0') + carrow(300, 220, 400, 400, '#f2a516') + carrow(420, 220, 520, 400, '#f2a516') + T(500, 300, 'sunlight goes into the skin', 's') + T(400, 580, 'and the body uses a little of it', 's'))
put(U3, 'term.26', title('A small finger bone, found in a cave') + path('M0,420 L130,250 L230,340 L360,180 L490,330 L600,250 L800,420Z', '#8f8f98') + '<path d="M430,420 Q430,340 500,340 Q570,340 570,420Z" fill="#2a2f38" stroke="#1f2440" stroke-width="4"/>' + path('M0,420 L800,420 L800,600 L0,600Z', '#a9794a') + bone(250, 500, .5, -15) + T(250, 560, 'one small bone', 's') + T(500, 470, 'cave', 's') + thin(500, 455, 500, 420, INK, 2))
def shark():
    return path('M60,300 Q200,210 420,250 Q560,270 600,300 Q560,330 420,350 Q200,390 60,300Z', '#8f9aa8') + path('M330,230 L380,150 L420,248Z', '#8f9aa8') + path('M60,300 L10,230 L50,300 L10,370Z', '#8f9aa8') + dot(530, 292, 5)
put(U1, 'expl.19', title('Shark skin and shark teeth: the same kind of thing') + sc(shark(), 40, -20, .6) + circ(220, 400, 120, '#fff') + ''.join(g(poly([(0, -22), (13, 10), (-13, 10)], '#8f9aa8'), 140 + (k % 4) * 40 + (k // 4 % 2) * 20, 350 + (k // 4) * 32, 1) for k in range(12)) + T(220, 560, 'skin: tiny tooth-shaped scales', 's')
    + g(path('M0,-130 L70,60 L-70,60Z', '#fffdf2') + path('M0,-90 L44,40 L-44,40Z', '#e8c87a') + path('M0,-50 L18,24 L-18,24Z', '#e8593b'), 580, 410, 1) + T(580, 560, 'a tooth, cut in half', 's') + T(580, 230, 'three layers in each', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
import sys, glob, os
from PIL import Image, ImageDraw
fs = sorted(glob.glob('/tmp/h24/*.png'))
names = sys.argv[1:] 
if names: fs = [f for f in fs if any(n in os.path.basename(f) for n in names)]
for i in range(0, len(fs), 9):
    sh = Image.new('RGB', (1200, 900), 'white')
    for j, f in enumerate(fs[i:i+9]):
        im = Image.open(f).convert('RGB').resize((400, 300)); sh.paste(im, ((j % 3) * 400, (j // 3) * 300))
        ImageDraw.Draw(sh).text(((j % 3) * 400 + 4, (j // 3) * 300 + 4), os.path.basename(f)[:-4].split('__')[1], fill='red')
    sh.save(f'/tmp/h24/sheet{i//9}.jpg')
print(len(fs))

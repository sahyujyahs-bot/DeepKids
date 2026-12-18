"""Code-drawn diagrams for Science L5: electrochemistry, elements, acids and bases, bonds, equilibrium and a few more.
python3 app/build/drawings_py/l45_h310.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, PURP = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#9b59b6'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def bolt(x, y, s=1, f=YEL): return g(poly([(10, -40), (-14, 4), (0, 4), (-10, 40), (16, -8), (2, -8)], f), x, y, s)
def battery(x, y, w, h, level=1.0, f=GREEN):
    b = rect(x, y, w, h, '#fff', 10) + rect(x + w, y + h * .3, 14, h * .4, INK, 3)
    return b + rect(x + 8, y + 8, (w - 16) * level, h - 16, f, 5)
def phone(x, y, w=150, h=280, f='#2a2f45'):
    return rect(x, y, w, h, f, 22) + rect(x + 12, y + 28, w - 24, h - 56, '#dff3ff', 6)
def wire(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def ion(x, y, r, f, lab, lc=INK, fs=None):
    fs = fs or int(r * .9)
    return circ(x, y, r, f) + f'<text x="{x}" y="{y + fs * .35:.0f}" text-anchor="middle" style="font:700 {fs}px sans-serif;fill:{lc}">{lab}</text>'
def lbl(x1, y1, x2, y2, s, tx=None, ty=None, a='middle'):
    return thin(x1, y1, x2, y2, INK, 2.5) + T(tx if tx is not None else x1, ty if ty is not None else y1, s, 's', a)

E = 'sci.chemistry.electrochemistry.L5'
# term.14 reduction on iron
put(E, 'term.14', title('Oxygen takes electrons at the drop')
    + rect(60, 400, 680, 120, STEEL, 6) + T(150, 470, 'iron', 't')
    + path('M260,400 Q400,200 540,400Z', '#bfe3f5') + T(400, 345, 'water drop', 's')
    + ''.join(ion(300 + i * 70, 440, 14, '#ffe27a', 'e−') for i in range(4))
    + arrow(560, 440, 535, 408)
    + ion(610, 200, 26, '#9fd3ff', 'O2') + curve('M585,222 Q540,300 530,385') + T(660, 270, 'from air', 's', 'start')
    + T(400, 570, 'electrons come up to the edge of the drop', 's'))
# term.18 primary cell in a wall clock
put(E, 'term.18', title('A primary cell is used once')
    + circ(230, 300, 130, '#fff') + ''.join(thin(230 + 108 * math.sin(math.radians(a)), 300 - 108 * math.cos(math.radians(a)), 230 + 120 * math.sin(math.radians(a)), 300 - 120 * math.cos(math.radians(a)), INK, 4) for a in range(0, 360, 30))
    + thin(230, 300, 230, 220, INK, 7) + thin(230, 300, 290, 330, INK, 5) + dot(230, 300, 8)
    + T(230, 480, 'wall clock', 's')
    + rect(520, 200, 120, 220, '#f6c744', 16) + rect(560, 176, 40, 26, STEEL, 5) + rect(520, 270, 120, 60, '#2a2f45', 0) + T(580, 312, 'AA', 't').replace('fill:#1f2440', '')
    + T(580, 470, 'alkaline cell', 's') + T(580, 505, 'runs down, then thrown', 's'))
# term.21 rechargeable phone battery
put(E, 'term.21', title('A rechargeable cell can be refilled')
    + phone(110, 130, 170, 320) + battery(135, 250, 110, 60, .35, RED) + T(195, 400, 'phone', 's')
    + path('M330,260 Q420,190 500,260', 'none', 5, extra='marker-end="url(#a)"') + T(415, 190, 'charge', 's')
    + path('M500,320 Q420,390 330,320', 'none', 5, extra='marker-end="url(#a)"') + T(415, 400, 'use', 's')
    + battery(540, 250, 160, 80, 1, GREEN) + T(620, 380, 'full again', 's') + T(400, 540, 'use it, charge it, use it again', 's'))
# term.22 charger
put(E, 'term.22', title('The charger pushes electrons in')
    + rect(40, 200, 110, 150, '#fff', 12) + rect(70, 245, 14, 34, INK, 2) + rect(106, 245, 14, 34, INK, 2) + T(95, 390, 'socket', 's')
    + wire([(150, 275), (230, 275)]) + rect(230, 235, 110, 80, '#ddd', 14) + T(285, 285, 'charger', 's').replace('x="285"', 'x="285"')
    + wire([(340, 275), (430, 275)]) + phone(430, 130, 150, 290) + battery(445, 245, 100, 52, .6, GREEN)
    + ''.join(ion(160 + i * 55, 190, 16, '#ffe27a', 'e−') for i in range(0, 5)) + arrow(200, 160, 520, 160).replace('<line', '<line style="opacity:.0"')
    + T(500, 470, 'phone', 's') + T(690, 250, 'electrons', 's') + T(690, 280, 'go into the', 's') + T(690, 310, 'battery', 's'))
# term.23 inverter
put(E, 'term.23', title('An inverter battery keeps lights on')
    + rect(70, 300, 270, 200, '#4a5a7a', 14) + rect(100, 330, 210, 100, '#fff', 8) + battery(120, 345, 150, 70, .9, GREEN) + T(205, 480, 'inverter', 's').replace('fill', 'fill')
    + wire([(340, 380), (470, 380), (470, 230)]) + circ(470, 170, 55, '#ffe27a') + rect(450, 220, 40, 30, STEEL, 4)
    + ''.join(thin(470 + 80 * math.cos(math.radians(a)), 170 + 80 * math.sin(math.radians(a)), 470 + 100 * math.cos(math.radians(a)), 170 + 100 * math.sin(math.radians(a)), '#f6a800', 5) for a in range(-150, 1, 30))
    + T(205, 545, 'power cut: the battery gives power', 's').replace('x="205"', 'x="400"') + T(585, 195, 'light stays on', 's', 'start'))
# term.24 lithium in Reasi
put(E, 'term.24', title('Lithium found in Reasi, J&amp;K')
    + path('M0,470 L120,260 L200,350 L330,150 L450,330 L540,250 L680,430 L800,300 L800,600 L0,600Z', '#9aa3b2')
    + path('M330,150 L300,200 L335,190 L360,215 L380,190 L400,230 L330,150Z', '#fff')
    + path('M0,560 Q200,500 400,540 T800,520 L800,600 L0,600Z', '#7ab648')
    + g(path('M0,0 C-30,-45 30,-75 0,-100 C-60,-100 -50,0 0,0Z', RED).replace('d="M0,0 C-30,-45 30,-75 0,-100 C-60,-100 -50,0 0,0Z"', 'd="M0,0 L-24,-48 A28,28 0 1 1 24,-48Z"') + circ(0, -64, 10, '#fff'), 450, 470, 1.2)
    + T(450, 500, 'Reasi', 't').replace('y="500"', 'y="530"') + T(400, 100, 'a grey metal in the rock, reported in 2023', 's'))
# term.25 lithium-ion cell
put(E, 'term.25', title('Phones and scooters run on lithium-ion cells')
    + rect(70, 220, 90, 230, '#4aa3df', 16) + rect(95, 196, 40, 28, STEEL, 5) + T(115, 345, '+', 't') + T(115, 440, '', 's') + T(115, 500, 'Li-ion cell', 's')
    + phone(280, 160, 130, 260) + T(345, 460, 'phone', 's')
    + circ(520, 450, 40, '#444').replace('#444', '#2a2f45') + circ(700, 450, 40, '#2a2f45') + path('M520,450 L560,360 L610,360 L650,450 L700,450', 'none', 8)
    + rect(560, 380, 100, 40, GREEN, 8) + thin(600, 360, 640, 300, INK, 7) + thin(620, 300, 665, 300, INK, 7) + T(610, 540, 'electric scooter', 's'))
# term.26 graphite layers and lithium ions
put(E, 'term.26', title('Lithium ions slip between graphite layers')
    + ''.join(rect(130, 150 + k * 110, 540, 34, '#6b6f7a', 6) for k in range(4))
    + ''.join(ion(210 + i * 120, 220 + (i % 2) * 0, 17, '#f4a6b8', 'Li+') for i in range(0, 4)).replace('y="226"', 'y="226"')
    + ion(250, 330, 17, '#f4a6b8', 'Li+') + ion(450, 440, 17, '#f4a6b8', 'Li+') + ion(560, 330, 17, '#f4a6b8', 'Li+')
    + arrow(300, 330, 380, 330) + T(130, 128, 'graphite layers', 's', 'start') + T(400, 575, 'a layer, a gap, a layer, a gap', 's'))
# term.27 capacity falls
put(E, 'term.27', title('Capacity falls slowly with use')
    + battery(70, 200, 270, 130, 1, GREEN) + T(205, 380, 'new battery', 's') + T(205, 420, 'holds a lot', 's')
    + battery(450, 200, 270, 130, .65, YEL) + T(585, 380, 'after many charges', 's') + T(585, 420, 'holds a bit less', 's')
    + arrow(345, 265, 440, 265))
# term.28 e-waste collection
put(E, 'term.28', title('Take worn batteries to e-waste points')
    + path('M300,230 L520,230 L500,500 L320,500Z', '#4aa36b') + rect(280, 195, 260, 36, '#2f7d4f', 8) + T(410, 335, 'E-WASTE', 't') + T(410, 380, 'collection point', 's')
    + rect(70, 380, 60, 100, '#f6c744', 10) + rect(86, 366, 28, 16, STEEL, 3) + T(100, 520, 'old cell', 's') + arrow(150, 420, 270, 330)
    + phone(620, 330, 90, 160) + T(665, 530, 'old phone', 's') + arrow(615, 400, 550, 360) + T(400, 570, 'not in the dustbin', 's'))
# term.31 aluminium
put(E, 'term.31', title('Aluminium foil and pots')
    + path('M80,330 L80,430 Q180,470 280,430 L280,330Z', '#dfe3ea') + el(180, 330, 100, 28, '#eef0f4') + el(180, 330, 40, 10, '#fff') 
    + T(190, 505, 'aluminium foil', 's')
    + rect(430, 280, 250, 150, '#dfe3ea', 16) + el(555, 280, 125, 22, '#eef0f4') + rect(395, 310, 40, 18, '#dfe3ea', 6) + rect(675, 310, 40, 18, '#dfe3ea', 6)
    + T(555, 505, 'aluminium pot', 's'))
# term.32 Faraday
def pile(x, y, n, f='#e7e9ee'): return ''.join(rect(x, y - 90 * (i + 1), 150, 86, f, 6) for i in range(n))
put(E, 'term.32', title('Double the current, double the metal')
    + T(210, 110, 'current 1 for one hour', 's') + pile(135, 480, 1) + T(210, 530, 'some metal', 's')
    + T(590, 110, 'current 2 for one hour', 's') + pile(515, 480, 2) + T(590, 530, 'double the metal', 's')
    + thin(60, 480, 740, 480, INK, 5))
# term.33 charge: comb and paper
put(E, 'term.33', title('A rubbed comb picks up paper')
    + rect(220, 130, 360, 50, '#4aa3df', 8) + ''.join(rect(235 + i * 28, 180, 14, 36, '#4aa3df', 3) for i in range(12))
    + ''.join(T(262 + i * 70, 170, '−', 't') for i in range(5))
    + ''.join(rect(x, y, 44, 28, '#fff', 3) for x, y in ((262, 224), (372, 228), (482, 222), (300, 456), (520, 456), (400, 456)))
    + rect(100, 484, 600, 30, BROWN, 4) + T(400, 565, 'tiny scraps jump to the comb', 's'))
# term.34 electroplating spoon
put(E, 'term.34', title('Plating a steel spoon with silver')
    + rect(200, 280, 400, 250, '#dff3ff', 10) + T(400, 575, 'silver salt in water', 's')
    + rect(250, 150, 22, 270, '#e7e9ee', 4) + T(261, 130, 'silver', 's') + T(222, 200, '+', 't') + T(568, 200, '−', 't') + rect(520, 150, 22, 150, STEEL, 4) + el(531, 345, 36, 56, STEEL) + T(531, 130, 'spoon', 's')
    + wire([(261, 150), (261, 90), (330, 90)]) + wire([(531, 150), (531, 90), (470, 90)]) + battery(330, 70, 140, 40, 1, GREEN).replace('<rect class="o" x="478"', '<rect class="o" x="478"')
    + ion(390, 440, 16, '#e7e9ee', 'Ag+') + ion(330, 380, 16, '#e7e9ee', 'Ag+') + arrow(360, 420, 480, 380) + arrow(350, 360, 480, 340))
# term.35 chrome on brass tap
put(E, 'term.35', title('A brass tap with a chromium skin')
    + path('M150,300 L150,230 Q150,170 230,170 L520,170 L520,230 L330,230 L330,300Z', '#cdd2da') + path('M250,170 L250,120 L330,120 L330,170Z', '#cdd2da')
    + path('M170,300 L170,235 Q170,190 230,190 L500,190', 'none', 4, '#fff')
    + circ(580, 420, 130, '#fff') + rect(470, 400, 220, 90, YEL, 0) + rect(470, 380, 220, 20, '#dfe8ee', 0) + T(580, 450, 'brass', 's') + T(580, 365, 'chromium', 's')
    + thin(330, 200, 480, 290, INK, 2) + T(250, 480, 'zoom into the skin', 's'))
# term.38 paint barrier
put(E, 'term.38', title('Paint keeps air and water away from iron')
    + rect(120, 380, 560, 130, STEEL, 4) + T(400, 460, 'iron', 't') + rect(120, 350, 560, 32, '#e8593b', 4) + T(400, 340, 'paint', 's').replace('y="340"', 'y="335"').replace('x="400"', 'x="720"')
    + ''.join(path(f'M{x},150 Q{x - 24},215 {x},235 Q{x + 24},215 {x},150Z', '#bfe3f5') for x in (200, 400, 600))
    + ''.join(arrow(x, 245, x, 340) for x in (200, 400, 600)) + T(400, 120, 'water and air', 's') + T(400, 570, 'they cannot get through the paint', 's'))
# term.39 galvanised bucket
put(E, 'term.39', title('A galvanised bucket has a zinc coat')
    + path('M90,230 L330,230 L300,470 L120,470Z', '#a9b0bc') + el(210, 230, 120, 20, '#cdd3dc') + path('M100,235 Q210,60 320,235', 'none', 5)
    + T(210, 520, 'GI bucket', 's')
    + rect(440, 250, 300, 40, '#cdd3dc', 0) + rect(440, 290, 300, 120, '#8f8f98', 0) + T(590, 360, 'iron', 't') + T(590, 235, 'zinc coat', 's') + thin(400, 300, 440, 270, INK, 2))
# term.41 alloy lattice
def lattice(mix):
    b = ''
    for r in range(5):
        for c in range(7):
            x, y = 130 + c * 90, 180 + r * 80
            b += circ(x, y, 32, GREEN if (r * 7 + c) in mix else '#aab0bb')
    return b
put(E, 'term.41', title('Stainless steel: iron with chromium') + lattice({3, 10, 15, 20, 27, 31, 12}) + circ(180, 565, 14, '#aab0bb') + T(205, 573, 'iron', 's', 'start') + circ(380, 565, 14, GREEN) + T(405, 573, 'chromium', 's', 'start'))
# term.42 steel vessels
put(E, 'term.42', title('Indian kitchens use stainless steel')
    + path('M80,330 L260,330 L250,470 L90,470Z', '#d5dae2') + rect(70, 300, 200, 34, '#e7ebf0', 8) + circ(170, 285, 14, '#d5dae2') + T(170, 520, 'pot', 's')
    + path('M330,360 L470,360 Q470,450 400,460 Q330,450 330,360Z', '#d5dae2') + T(400, 520, 'katori', 's')
    + path('M560,300 L670,300 L650,470 L580,470Z', '#d5dae2') + T(615, 520, 'tumbler', 's'))
# term.43 nerve membrane
put(E, 'term.43', title('A nerve cell membrane holds a small voltage')
    + path('M80,350 Q80,250 200,250 Q300,250 300,330 L720,340 L720,380 L300,380 Q300,470 200,470 Q80,450 80,350Z', '#f4c7a0')
    + path('M80,350 Q80,250 200,250 Q300,250 300,330 L720,340', 'none', 8, '#4aa3df') + dot(190, 360, 28, '#e8593b')
    + ''.join(T(330 + i * 90, 315, '+ +', 's') for i in range(4)) + ''.join(T(340 + i * 90, 405, '− −', 's') for i in range(4))
    + T(520, 270, 'outside', 's') + T(520, 445, 'inside', 's') + T(150, 200, 'nerve cell', 's') + T(400, 560, 'charge sits either side of the membrane', 's'))
# term.45 electric eel
put(E, 'term.45', title('An electric eel gives a shock for an instant')
    + '<path d="M60,380 Q160,300 260,380 T460,380 T700,350" fill="none" stroke="#1f2440" stroke-width="64" stroke-linecap="round"/>'
    + '<path d="M60,380 Q160,300 260,380 T460,380 T700,350" fill="none" stroke="#7a8f4b" stroke-width="50" stroke-linecap="round"/>'
    + dot(690, 340, 6) + bolt(300, 230, 1.5) + bolt(480, 250, 1.3) + T(400, 520, 'a large one: more than 600 volts', 's'))
# term.46 fuel cell
def fuelcell(hl=None):
    b = rect(280, 150, 240, 300, '#e9edf2', 12) + rect(280, 150, 40, 300, ORG if hl else '#f6c744', 4) + rect(480, 150, 40, 300, BLUE, 4) + T(300, 135, 'anode', 's') + T(500, 135, 'cathode', 's')
    b += ion(120, 250, 36, '#9fd3ff', 'H2') + arrow(160, 250, 275, 250) + ion(680, 250, 36, '#ffd0d0', 'O2') + arrow(640, 250, 525, 250)
    return b
put(E, 'term.46', title('A fuel cell gives out only water')
    + fuelcell() + arrow(400, 455, 400, 495) + path('M400,500 Q375,540 400,560 Q425,540 400,500Z', '#4aa3df') + T(400, 590, 'water and a little heat', 's'))
put(E, 'term.47', title('Hydrogen goes to the anode')
    + fuelcell(True) + T(120, 330, 'hydrogen in', 's') + T(400, 520, 'the anode side', 's'))
# term.49 energy stored
put(E, 'term.49', title('A cell stores energy in its substances')
    + rect(160, 180, 280, 260, '#fff', 14) + circ(230, 260, 26, YEL) + circ(300, 330, 26, RED) + circ(370, 260, 26, YEL) + circ(240, 390, 26, RED) + circ(360, 390, 26, YEL)
    + T(300, 475, 'substances that react', 's') + rect(440, 285, 40, 26, INK, 3) + wire([(480, 298), (560, 298)]) + circ(630, 298, 55, '#ffe27a')
    + ''.join(thin(630 + 70 * math.cos(math.radians(a)), 298 + 70 * math.sin(math.radians(a)), 630 + 90 * math.cos(math.radians(a)), 298 + 90 * math.sin(math.radians(a)), '#f6a800', 5) for a in range(-150, 1, 30))
    + T(630, 400, 'energy out', 's'))

def beaker(x, y, w, h, f=SKY, lvl=.7):
    return path(f'M{x},{y} L{x},{y+h} Q{x},{y+h+12} {x+12},{y+h+12} L{x+w-12},{y+h+12} Q{x+w},{y+h+12} {x+w},{y+h} L{x+w},{y}', 'none') .replace('fill="none"', 'fill="none"') if False else (
        f'<path d="M{x+3},{y+h*(1-lvl)} L{x+3},{y+h} Q{x+3},{y+h+9} {x+12},{y+h+9} L{x+w-12},{y+h+9} Q{x+w-3},{y+h+9} {x+w-3},{y+h} L{x+w-3},{y+h*(1-lvl)}Z" fill="{f}"/>'
        + path(f'M{x},{y} L{x},{y+h} Q{x},{y+h+12} {x+12},{y+h+12} L{x+w-12},{y+h+12} Q{x+w},{y+h+12} {x+w},{y+h} L{x+w},{y}', 'none'))
def bubbles(pts, r=8): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' for x, y in pts)
def shells(cx, cy, rs, ecounts, col='#4aa3df', hl=None, er=8):
    b = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="3" opacity=".55"/>' for r in rs)
    for r, n, off in zip(rs, ecounts, (20, 0, 10, 5)):
        for k in range(n):
            a = math.radians(off + 360 * k / n)
            f = RED if (hl and r == rs[-1] and k == 0) else col
            b += f'<circle class="o" cx="{cx + r * math.sin(a):.0f}" cy="{cy - r * math.cos(a):.0f}" r="{er}" fill="{f}" style="stroke-width:2.5"/>'
    return b + circ(cx, cy, 28, '#f4a6b8')
def tile(x, y, w, h, f, top, mid, bot=None):
    b = rect(x, y, w, h, f, 8) + f'<text x="{x+8}" y="{y+22}" style="font:700 17px sans-serif;fill:{INK}">{top}</text>' + f'<text x="{x+w/2}" y="{y+h/2+14}" text-anchor="middle" style="font:700 {int(h*.36)}px sans-serif;fill:{INK}">{mid}</text>'
    if bot: b += f'<text x="{x+w/2}" y="{y+h-10}" text-anchor="middle" style="font:600 17px sans-serif;fill:{INK}">{bot}</text>'
    return b
def germ(x, y, s=1, f='#8bc34a'):
    return g(''.join(thin(0, 0, 26 * math.cos(math.radians(a)), 26 * math.sin(math.radians(a)), INK, 3) for a in range(0, 360, 45)) + circ(0, 0, 17, f) + dot(-5, -3, 3) + dot(5, -3, 3), x, y, s)
def mol(x, y, r, f, lab='', lc=INK): return ion(x, y, r, f, lab, lc)

P = 'sci.chemistry.elements.L5'
# summary periodic table board
cells = ''.join(rect(110 + c * 66, 130 + r * 56, 60, 50, '#fff6e0' if (r, c) in ((1, 2), (2, 3), (3, 1)) else '#cfe3d2', 4, 'style="stroke-width:2"') for r in range(5) for c in range(9))
put(P, 'summary', rect(70, 80, 660, 340, '#3b6b4f', 14) + cells + ''.join(rect(110 + c * 66 - 3, 130 + r * 56 - 3, 66, 56, 'none', 6, f'style="stroke:{RED};stroke-width:5;stroke-dasharray:9 6"') for r, c in ((1, 2), (2, 3), (3, 1)))
    + rect(70, 420, 660, 18, BROWN, 4) + ''.join(el(190 + i * 210, 475, 46, 26, c) for i, c in enumerate(('#c9ced8', '#e0b36a', '#9aa3b2'))) + T(400, 575, 'empty boxes, and samples to match', 's') + T(400, 52, 'Gaps in the table', 't'))
# term.2 sodium loses an electron
put(P, 'term.2', title('A sodium atom lets go of one electron')
    + shells(280, 310, (50, 95, 140), (2, 8, 1), BLUE, True, 9).replace('r="140" fill="none"', 'r="140" fill="none" stroke-dasharray="3 8"') + T(280, 322, 'Na', 's').replace('class="s"', 'class="s"')
    + arrow(440, 235, 590, 190) + T(600, 170, 'one electron', 's', 'start') + T(600, 200, 'leaves easily', 's', 'start') + T(280, 530, 'sodium: 11 electrons in three shells', 's'))
# term.12 outer electrons
cols = (('Li', (30, 60), (2, 1), 150), ('Na', (30, 60, 90), (2, 8, 1), 400), ('K', (28, 52, 76, 100), (2, 8, 8, 1), 650))
put(P, 'term.12', title('One column: the same outer electrons')
    + ''.join(shells(cx, 280, rs, ec, BLUE, True, 6 if len(rs) > 2 else 8) + T(cx, 440, nm, 't') for nm, rs, ec, cx in cols) + T(400, 520, 'each has 1 outer electron (red)', 's'))
# term.17 alkali metal in water
put(P, 'term.17', title('An alkali metal and water make an alkali')
    + beaker(120, 200, 230, 240, SKY, .6) + el(235, 285, 28, 16, '#c9ced8') + bubbles(((200, 330), (240, 350), (270, 320), (215, 380), (255, 395))) + T(235, 500, 'metal + water', 's')
    + arrow(370, 320, 450, 320) + rect(480, 150, 40, 270, '#fff', 4) + rect(480, 270, 40, 150, BLUE, 4) + T(500, 460, 'test paper', 's') + T(500, 500, 'turns blue: alkali', 's') + T(500, 130, 'litmus', 's'))
# term.18 reactive
put(P, 'term.18', title('Potassium is more reactive than lithium')
    + beaker(70, 200, 240, 240, SKY, .6) + el(190, 290, 24, 14, '#c9ced8') + bubbles(((170, 330), (215, 370))) + T(190, 500, 'lithium: gentle fizz', 's')
    + beaker(490, 200, 240, 240, SKY, .6) + el(610, 290, 24, 14, '#c9ced8') + bubbles(((560, 330), (600, 360), (650, 330), (580, 400), (630, 395), (680, 380), (540, 380), (610, 320), (660, 420)), 9) + bolt(610, 230, .9, '#f4a6f8') + T(610, 500, 'potassium: fierce fizz', 's'))
# term.19 chlorine kills germs
put(P, 'term.19', title('Chlorine kills germs in drinking water')
    + beaker(250, 150, 300, 300, SKY, .8) + germ(340, 300, 1) + germ(470, 360, 1) + thin(318, 278, 362, 322, RED, 6) + thin(362, 278, 318, 322, RED, 6) + thin(448, 338, 492, 382, RED, 6) + thin(492, 338, 448, 382, RED, 6)
    + ion(410, 250, 30, '#c9e86a', 'Cl') + T(400, 510, 'a little chlorine in the water', 's') + T(400, 550, 'germs are killed', 's'))
# term.21 noble gases
put(P, 'term.21', title('Neon glows red-orange, helium floats')
    + rect(50, 130, 340, 270, '#2a2f45', 14) + '<path d="M100,300 Q130,170 180,300 T270,300 T360,200" fill="none" stroke="#ff7a3a" stroke-width="14" stroke-linecap="round"/>' + '<path d="M100,300 Q130,170 180,300 T270,300 T360,200" fill="none" stroke="#ffd0a8" stroke-width="5" stroke-linecap="round"/>' + T(220, 450, 'neon sign tube', 's')
    + ''.join(circ(480 + i * 90, 230 - (i % 2) * 40, 45, c) + thin(480 + i * 90, 275 - (i % 2) * 40, 505 + i * 60, 400, INK, 2.5) for i, c in enumerate(('#e8593b', '#4aa3df', '#f6c744'))) + T(600, 450, 'helium balloons', 's'))
# term.26 atomic weight tile
put(P, 'term.26', title('Chlorine on the table') + tile(250, 130, 300, 300, '#d6f0a0', '17', 'Cl', 'chlorine').replace('font:700 108px', 'font:700 120px') + T(400, 480, '35.45', 't') + T(400, 520, 'atomic weight: an average', 's'))
# term.28 mass spectrometer
put(P, 'term.28', title('Chlorine has two main kinds of atom')
    + thin(120, 450, 700, 450, INK, 5) + thin(120, 450, 120, 130, INK, 5)
    + rect(250, 150, 70, 300, BLUE, 4) + rect(480, 360, 70, 90, ORG, 4) + T(285, 485, '35', 's') + T(515, 485, '37', 's') + T(400, 540, 'mass of the atom', 's') + T(285, 135, 'about 3 parts', 's') + T(515, 345, 'about 1 part', 's'))
# term.29 prediction
put(P, 'term.29', title("Mendeleev's gap and his note")
    + tile(150, 120, 170, 110, '#e0e6ee', '14', 'Si') + rect(150, 250, 170, 110, '#fff', 8, f'style="stroke-dasharray:9 7"') + T(235, 330, '?', 't').replace('class="t"', 'class="t" style="font-size:70px"') + tile(150, 380, 170, 110, '#e0e6ee', '50', 'Sn')
    + rect(420, 200, 290, 190, '#fff', 8) + T(565, 250, 'a note: how heavy,', 's') + T(565, 282, 'what colour, how it', 's') + T(565, 314, 'reacts, before anyone', 's') + T(565, 346, 'had found it', 's') + arrow(405, 305, 330, 305))
# term.31 density germanium
put(P, 'term.31', title('Germanium: dense for its size')
    + poly([(230, 250), (400, 250), (400, 420), (230, 420)], '#c9ced8') + poly([(230, 250), (290, 200), (460, 200), (400, 250)], '#e4e8ee') + poly([(400, 250), (460, 200), (460, 370), (400, 420)], '#a9b0bc')
    + T(315, 345, 'Ge', 't') + T(315, 455, '1 cm', 's') + T(515, 330, '1 cm', 's').replace('x="515"', 'x="500"') + T(400, 520, '5.32 g for each cubic centimetre', 's'))
# term.33 mineral
put(P, 'term.33', title('A mineral is a rock with the element inside')
    + path('M150,440 L200,300 L300,230 L450,250 L580,320 L620,440Z', '#9a8f84') + ''.join(poly([(x, y), (x + 22, y - 30), (x + 44, y), (x + 22, y + 20)], '#e9edf2') for x, y in ((260, 330), (380, 300), (480, 380), (320, 400), (540, 340))) + T(400, 500, 'silvery grains hold germanium', 's') + T(400, 545, 'found by Winkler in 1886', 's'))
# term.34 iron ore furnace
put(P, 'term.34', title('Iron comes from ore with charcoal and heat')
    + path('M260,500 L300,160 L500,160 L540,500Z', '#c98f5a') + rect(300, 220, 200, 70, '#a0522d', 0) + rect(300, 290, 200, 70, '#2a2f45', 0) + rect(300, 360, 200, 70, '#a0522d', 0)
    + path('M340,500 Q360,440 380,470 Q400,400 420,470 Q440,430 460,500Z', '#f28c28') + T(160, 255, 'iron ore', 's').replace('x="160"', 'x="200"') + T(200, 325, 'charcoal', 's') + T(200, 395, 'iron ore', 's') + T(610, 470, 'fire', 's') + T(400, 560, 'hot charcoal takes oxygen from the ore', 's'))
# term.37 wootz crucible
put(P, 'term.37', title('Wootz: steel made in a crucible')
    + path('M190,300 L250,460 L370,460 L430,300Z', '#b98a5a') + el(310, 300, 120, 18, '#d9b78a') + ''.join(el(250 + i * 30, 292, 22, 9, STEEL) for i in range(4)) + T(310, 510, 'closed clay crucible', 's')
    + arrow(450, 380, 540, 380) + ''.join(poly([(560, 360), (740, 360), (710, 420), (590, 420)], '#aab2bf') for _ in (0,)) + T(650, 470, 'steel cake', 's'))
# term.38 radioactive
def trefoil(x, y, s=1):
    b = circ(0, 0, 70, YEL)
    for a in (0, 120, 240):
        t = math.radians(a)
        b += f'<path d="M0,0 L{70*math.sin(t-math.pi/6)*.97:.0f},{-70*math.cos(t-math.pi/6)*.97:.0f} A70,70 0 0 1 {70*math.sin(t+math.pi/6)*.97:.0f},{-70*math.cos(t+math.pi/6)*.97:.0f}Z" fill="{INK}" transform="scale(.65)"/>'
    return g(b + circ(0, 0, 10, INK), x, y, s)
put(P, 'term.38', title('Francium and technetium are radioactive')
    + tile(80, 150, 200, 220, '#f4d9ff', '87', 'Fr', 'francium') + tile(520, 150, 200, 220, '#f4d9ff', '43', 'Tc', 'technetium') + trefoil(400, 260, 1.4) + T(400, 400, 'their atoms break up', 's') + T(400, 440, 'and send out rays', 's'))
# term.39 relativity gold
put(P, 'term.39', title('Fast inner electrons give gold its colour')
    + path('M90,460 L130,340 L240,300 L340,330 L370,430 L300,490 L170,495Z', '#f2c230') + T(235, 560, 'gold', 's')
    + shells(580, 300, (45, 95, 145), (2, 8, 12), '#e8b82a', False, 8).replace('stroke-width="3"', 'stroke-width="3"') + T(580, 308, 'Au', 's') + curve('M650,150 Q700,180 690,230') + T(690, 120, 'inner electrons', 's').replace('x="690"', 'x="560"').replace('y="120"', 'y="100"') + T(580, 500, 'move very fast', 's'))
# term.41 goitre iodine
put(P, 'term.41', title('Iodine keeps the thyroid healthy')
    + rect(360, 100, 80, 420, '#f7d6c2', 30) + path('M400,260 C300,200 270,300 340,340 C380,360 400,320 400,300 C400,320 420,360 460,340 C530,300 500,200 400,260Z', '#e8836b') + T(400, 410, 'thyroid', 's') + T(400, 135, 'windpipe', 's')
    + ''.join(ion(130 + i * 40, 290 + (i % 2) * 40, 18, '#b07fd6', 'I') for i in range(3)) + arrow(250, 310, 305, 300)
    + rect(580, 220, 150, 190, '#fff', 8) + T(655, 300, 'iodised', 's') + T(655, 332, 'salt', 's') + T(655, 440, 'in the diet', 's'))
# term.42 neutron
put(P, 'term.42', title('A neutron has no charge')
    + ''.join(ion(x, y, 46, c, l) for x, y, c, l in ((320, 280, '#e8593b', '+'), (440, 280, '#e8593b', '+'), (380, 370, '#c9ced8', '0'))) + ion(500, 380, 46, '#c9ced8', '0') + T(380, 480, 'proton +', 's', 'middle').replace('x="380"', 'x="320"') + T(470, 480, 'neutron 0', 's') + T(400, 150, 'inside a nucleus', 's'))
# term.43 energy pulls electron off
put(P, 'term.43', title('It takes energy to pull an electron off')
    + shells(270, 310, (55, 100, 145), (2, 8, 1), BLUE, True, 9) + bolt(570, 200, 1.6) + T(570, 290, 'energy in', 's') + arrow(430, 215, 560, 140).replace('class="o"', 'class="o" style="opacity:0"') + curve('M420,250 Q490,200 520,120') + T(270, 520, 'electron pulled away', 's').replace('x="270"', 'x="400"'))
# story.3 francium in laser trap
put(P, 'story.3', title('A few thousand francium atoms')
    + circ(400, 310, 220, '#1f2440') + ''.join(thin(400, 310, 400 + 300 * math.cos(math.radians(a)), 310 + 300 * math.sin(math.radians(a)), '#ff4d4d', 3).replace('stroke-linecap', 'opacity=".6" stroke-linecap') for a in (30, 90, 150, 210, 270, 330) if False)
    + ''.join(thin(400 + 210 * math.cos(math.radians(a)), 310 + 210 * math.sin(math.radians(a)), 400 + 22 * math.cos(math.radians(a)), 310 + 22 * math.sin(math.radians(a)), '#ff5a5a', 4) for a in (0, 60, 120, 180, 240, 300))
    + circ(400, 310, 16, '#fff3b8') + circ(400, 310, 26, '#ffd84a').replace('class="o"', 'class="o" opacity=".35"') + T(400, 580, 'laser light holds the glowing dot in place', 's').replace('y="580"', 'y="570"'))

A = 'sci.chemistry.acids-and-bases.L5'
put(A, 'term.4', title('Papad khar: kitchen salt from plant ash')
    + path('M80,420 Q200,230 320,420Z', '#8f8f98') + rect(60, 420, 280, 18, '#c9b17a', 4) + T(200, 480, 'plant ash', 's') + arrow(350, 340, 450, 340)
    + rect(480, 260, 170, 190, '#e7f3ff', 14) + rect(500, 232, 130, 34, '#c9ced8', 6) + ''.join(poly([(515 + (i % 4) * 28, 360 + (i // 4) * 28), (530 + (i % 4) * 28, 345 + (i // 4) * 28), (543 + (i % 4) * 28, 360 + (i // 4) * 28)], '#fff') for i in range(8)) + T(565, 495, 'papad khar', 's'))
put(A, 'term.11', title('Bicarbonate keeps blood pH steady')
    + rect(40, 200, 720, 220, '#f6a1a1', 40) + ''.join(el(120 + i * 140, 310 + (i % 2) * 20, 38, 22, RED) for i in range(5)) + ''.join(ion(190 + i * 140, 250 + (i % 2) * 100, 30, '#bfe3f5', 'HCO3−', INK, 15) for i in range(4))
    + T(400, 160, 'blood in a vessel', 's') + circ(150, 505, 18, '#bfe3f5') + T(180, 513, 'bicarbonate', 's', 'start') + circ(380, 505, 18, RED) + T(410, 513, 'red blood cell', 's', 'start'))
put(A, 'term.18', title('Vinegar: a fairly concentrated weak acid')
    + path('M130,260 L130,200 L190,200 L190,260 L230,300 L230,480 L90,480 L90,300Z', '#e9d9a0') + rect(120, 170, 80, 30, INK, 5) + T(160, 400, 'vinegar', 's')
    + circ(560, 310, 190, '#fff') + ''.join(mol(430 + (i % 4) * 75, 220 + (i // 4) * 70, 24, '#f4a6b8', 'HA') for i in range(11) if i not in (4, 5, 6, 7)) + mol(520, 290, 24, YEL, 'H+') + mol(610, 290, 24, '#9fd3ff', 'A−') + thin(300, 330, 380, 330) + T(560, 555, 'most molecules stay whole', 's'))
put(A, 'term.20', title("Acetate is vinegar's partner base")
    + ion(170, 270, 70, '#f4a6b8', 'CH3COOH', INK, 20) + T(170, 400, 'vinegar acid', 's') + arrow(260, 245, 340, 245) + arrow(340, 295, 260, 295)
    + mol(480, 230, 28, YEL, 'H+') + ion(600, 280, 62, '#9fd3ff', 'acetate', INK, 20) + T(600, 380, 'partner base', 's') + T(400, 520, 'they swap back and forth', 's'))
put(A, 'term.33', title('Glutamic acid gives a savoury taste')
    + path('M170,360 L630,360 Q620,500 400,510 Q180,500 170,360Z', '#d9d9e0') + el(400, 360, 230, 40, '#e8a33d') + ''.join(f'<path d="M{x},330 q-20,-40 0,-80 q20,-40 0,-80" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" opacity=".5"/>' for x in (300, 400, 500))
    + rect(560, 100, 200, 60, '#fff', 10) + T(660, 138, 'glutamic acid', 's') + T(400, 570, 'a savoury taste in dal and soup', 's'))
put(A, 'term.36', title('Amla pickle is sour partly from ascorbic acid')
    + ''.join(circ(150 + i * 100, 230 + (i % 2) * 40, 48, '#b9d66b') + thin(150 + i * 100, 185 + (i % 2) * 40, 150 + i * 100, 275 + (i % 2) * 40, '#8aa84a', 2) for i in range(3))
    + path('M500,280 L700,280 L690,480 L510,480Z', '#e7f3ff') + rect(490, 250, 220, 34, '#c9ced8', 8) + ''.join(circ(560 + i * 45, 400 + (i % 2) * 30, 20, '#b9d66b') for i in range(3)) + T(600, 530, 'amla pickle', 's') + T(260, 400, 'amla', 's'))
put(A, 'term.37', title('Superacids are not for home or school')
    + path('M330,260 L330,200 L470,200 L470,260 L540,340 L540,480 L260,480 L260,340Z', '#d9c1ff') + rect(350, 170, 100, 36, INK, 6) + T(400, 520, 'superacid', 's')
    + circ(400, 330, 140, 'none').replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:14"') + thin(300, 230, 500, 430, RED, 14) + T(400, 570, 'only special labs use them', 's'))
put(A, 'term.43', title('Working muscle uses energy and makes acid')
    + '<path d="M120,330 C220,180 520,180 620,330 C520,440 220,440 120,330Z" fill="#e8593b" stroke="#1f2440" stroke-width="5"/>' + ''.join(f'<path d="M{200 + i * 60},{250 + abs(i - 3) * -4 + 20} Q{240 + i * 60},330 {200 + i * 60},400" fill="none" stroke="#a83a24" stroke-width="3"/>' for i in range(0, 7))
    + bolt(700, 230, 1.2) + T(700, 300, 'energy used', 's') + path('M370,460 Q345,505 370,525 Q395,505 370,460Z', '#f6c744') + T(370, 570, 'acid made', 's'))

B = 'sci.chemistry.bonds.L5'
def wax(x, y, rot=0): return g('<path d="M-70,0 q18,-26 35,0 t35,0 t35,0 t35,0" fill="none" stroke="#1f2440" stroke-width="5" stroke-linecap="round"/>', x, y, 1, rot)
put(B, 'term.27', title('Dispersion forces hold wax molecules together')
    + rect(90, 260, 80, 220, '#fff3c4', 10) + thin(130, 260, 130, 220, INK, 4) + path('M130,215 Q112,190 130,165 Q148,190 130,215Z', '#f6a800') + T(130, 530, 'candle', 's')
    + circ(500, 300, 200, '#fff') + ''.join(wax(430 + (i % 2) * 130, 190 + i * 45) for i in range(6)).replace('fill="none"', 'fill="none"')
    + ''.join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+14}" stroke="{RED}" stroke-width="4" stroke-dasharray="3 5"/>' for x in (440, 500, 560, 620) for y in (222, 312, 402) if True).replace('stroke-width="4"', 'stroke-width="6"') + T(500, 555, 'weak pulls between neighbours', 's'))
put(B, 'term.30', title('Pond skaters stand on water')
    + rect(0, 350, 800, 250, '#7fc6ef', 0) + '<path d="M0,350 L330,350 Q360,375 390,350 Q420,375 450,350 L800,350" fill="none" stroke="#1f2440" stroke-width="5"/>'
    + g(el(0, 0, 70, 16, '#4a5a3a') + ''.join(thin(dx, 0, dx * 2.1, 34, INK, 4) for dx in (-45, -15, 25, 55)) + thin(-38, 0, -105, 34, INK, 4) + thin(38, 0, 105, 34, INK, 4) + dot(62, -4, 4), 400, 290, 2) + ''.join(path(f'M{x-24},350 Q{x},378 {x+24},350', 'none') for x in (190, 610))
    + T(400, 450, 'pond skater', 's') + T(400, 500, 'tiny dimples hold it up', 's'))
put(B, 'term.35', title('Proteins are in egg white, hair and blood')
    + el(160, 300, 90, 120, '#fff') + el(160, 330, 42, 42, '#f6c744') + T(160, 480, 'egg white', 's')
    + '<path d="M400,140 C340,200 460,240 400,300 C340,360 460,400 400,460" fill="none" stroke="#6b4a3a" stroke-width="14" stroke-linecap="round"/>' + T(400, 520, 'hair', 's')
    + path('M640,180 C610,260 560,310 640,390 C720,310 670,260 640,180Z', RED) + T(640, 440, 'blood', 's').replace('y="440"', 'y="450"') + T(400, 570, 'all made of protein chains', 's'))
put(B, 'term.39', title('Paramanu join first into a pair')
    + ''.join(circ(150 + i * 70, 300 + (i % 2) * 70, 22, c) for i, c in enumerate(('#f6c744', '#f4a6b8', '#4aa3df', '#7ab648'))) + T(255, 220, 'paramanu: single', 's')
    + arrow(450, 330, 520, 330) + circ(590, 300, 40, '#f6c744') + circ(646, 300, 40, '#f4a6b8') + T(618, 400, 'a pair', 't').replace('class="t"', 'class="t"') + T(400, 510, 'the Vaisheshika school: pairs first, then bigger things', 's'))

Q = 'sci.chemistry.equilibrium.L5'
put(Q, 'term.1', title('Burning methane: the products')
    + ion(90, 260, 44, '#9a9aa5', 'CH4', INK, 20) + T(90, 340, 'methane', 's') + T(170, 270, '+', 't') + ion(250, 260, 44, '#9fd3ff', 'O2', INK, 24) + ion(340, 260, 44, '#9fd3ff', 'O2', INK, 24) + T(295, 340, 'oxygen', 's')
    + arrow(400, 260, 460, 260) + ion(540, 260, 44, '#d9d9e0', 'CO2', INK, 22) + T(540, 340, 'carbon dioxide', 's') + T(610, 270, '+', 't') + ion(680, 260, 40, '#bfe3f5', 'H2O', INK, 20) + ion(760, 260, 0, '#fff', '') + T(700, 340, 'water', 's')
    + rect(440, 190, 340, 190, 'none', 12, f'style="stroke:{GREEN};stroke-width:5;stroke-dasharray:10 8"') + T(610, 430, 'products', 't') + T(400, 520, 'what the reaction makes', 's'))
pts = [(80 + i * 190, 480 - i * 110) for i in range(4)]
put(Q, 'term.4', title('Two grams a minute')
    + thin(80, 500, 740, 500, INK, 5) + thin(80, 500, 80, 120, INK, 5) + '<polyline points="' + ' '.join(f'{x},{y}' for x, y in [(80, 480), (270, 370), (460, 260), (650, 150)]) + f'" fill="none" stroke="{BLUE}" stroke-width="7"/>'
    + ''.join(circ(x, y, 10, BLUE) for x, y in [(80, 480), (270, 370), (460, 260), (650, 150)]) + ''.join(T(x, 535, str(i) , 's') for i, x in enumerate((80, 270, 460, 650))) + T(400, 575, 'minutes', 's') + ''.join(T(60, y + 6, str(v), 's', 'end') for v, y in ((0, 480), (2, 370), (4, 260), (6, 150))) + T(60, 110, 'grams changed', 's', 'start'))
def tube(x, frac, lab, cap):
    return rect(x, 130, 110, 330, '#fff', 20) + rect(x + 4, 130 + 330 * (1 - frac), 102, 330 * frac - 4, ORG, 16) + rect(x + 4, 454 - 0, 102, 0, '#fff', 0) + T(x + 55, 500, lab, 's') + T(x + 55, 535, cap, 's')
put(Q, 'term.6', title('Reactions settle in different places')
    + rect(150, 130, 110, 330, BLUE, 20) + rect(150, 130, 110, 40, '#fff', 20) + rect(150, 130, 110, 290, ORG, 20).replace('class="o"', 'class="o" style="opacity:1"') + rect(150, 130, 110, 330, 'none', 20)
    + T(205, 500, 'mostly product', 's') + rect(540, 130, 110, 330, ORG, 20) + rect(540, 130, 110, 270, BLUE, 20) + rect(540, 130, 110, 330, 'none', 20) + T(595, 500, 'hardly any product', 's')
    + circ(300, 190, 14, BLUE) + T(325, 197, 'starting stuff', 's', 'start') + circ(300, 240, 14, ORG) + T(325, 247, 'product', 's', 'start'))
put(Q, 'term.8', title('Marked atoms turn up on both sides')
    + rect(70, 160, 270, 250, '#fff', 14) + rect(460, 160, 270, 250, '#fff', 14) + ''.join(circ(110 + (i % 3) * 80, 215 + (i // 3) * 80, 24, '#9fd3ff') for i in range(6)) + ''.join(circ(500 + (i % 3) * 80, 215 + (i // 3) * 80, 24, '#f4a6b8') for i in range(6))
    + circ(110, 215, 24, RED) + circ(270, 295, 24, RED) + circ(580, 215, 24, RED) + circ(660, 295, 24, RED) + arrow(355, 260, 445, 260) + arrow(445, 310, 355, 310)
    + T(205, 450, 'starting side', 's') + T(595, 450, 'product side', 's') + T(400, 520, 'marked atoms (red) swap sides both ways', 's'))
put(Q, 'term.16', title('Iron helps make ammonia in a factory')
    + rect(280, 150, 240, 330, '#d9dde4', 30) + ''.join(el(330 + (i % 4) * 46, 250 + (i // 4) * 50, 18, 12, '#8f6a4a') for i in range(12)) + T(400, 525, 'iron catalyst', 's')
    + ion(130, 250, 40, '#9fd3ff', 'N2', INK, 22) + ion(130, 350, 40, '#d6f0a0', 'H2', INK, 22) + arrow(180, 300, 270, 300) + arrow(530, 300, 620, 300) + ion(690, 300, 50, '#f4a6b8', 'NH3', INK, 24) + T(690, 380, 'ammonia', 's'))
put(Q, 'term.17', title('Saliva enzyme breaks starch down')
    + ''.join(circ(80 + i * 55, 220, 22, '#f6c744') for i in range(6)) + T(240, 160, 'starch: a long chain', 's')
    + path('M300,290 L340,360 L300,420 L360,400 L400,440 L390,370 L430,330 L370,320Z', '#9b59b6') + T(400, 480, 'enzyme', 's')
    + ''.join(circ(480 + (i % 3) * 80, 380 + (i // 3) * 70, 22, '#f6c744') for i in range(3)) + T(600, 330, 'small sugar pieces', 's') + arrow(440, 300, 480, 340).replace('class="o"', 'class="o" style="opacity:0"'))
put(Q, 'term.19', title('Urea feeds rice and wheat fields')
    + rect(0, 250, 800, 350, '#9ad06c', 0) + ''.join(f'<path d="M{x},{y} l-14,-60 M{x},{y} l0,-70 M{x},{y} l14,-60" stroke="#3b7a2a" stroke-width="6" stroke-linecap="round" fill="none"/>' for y in (340, 420, 500) for x in range(60 + (y // 40 % 2) * 40, 780, 90))
    + path('M60,70 L200,70 L215,225 L45,225Z', '#fff') + T(130, 160, 'UREA', 's') + rect(60, 230, 140, 0, '#fff', 0) + T(400, 570, 'a fertiliser made from ammonia', 's').replace('y="570"', 'y="585"').replace('class="s"', 'class="s"'))
put(Q, 'term.20', title('Rainwater slowly dissolves limestone')
    + rect(0, 80, 800, 520, '#c9bda8', 0) + path('M120,500 Q130,270 400,250 Q670,270 680,500Z', '#2a2f45') + ''.join(poly([(x, 262 + abs(x - 400) * -.05), (x + 22, 262), (x + 11, 262 + h)], '#e8dcc0') for x, h in ((260, 90), (330, 60), (400, 110), (470, 70), (540, 95)))
    + ''.join(path(f'M{x},120 Q{x-10},150 {x},165 Q{x+10},150 {x},120Z', '#4aa3df') for x in (200, 400, 600)) + T(400, 110, 'rain with carbon dioxide', 's') + T(400, 570, 'hollows out caves', 's').replace('y="570"', 'y="540"'))
put(Q, 'term.21', title('A stalactite grows very slowly')
    + rect(0, 80, 800, 70, '#c9bda8', 0) + poly([(280, 150), (520, 150), (400, 470)], '#e8dcc0') + path('M400,490 Q388,515 400,530 Q412,515 400,490Z', '#4aa3df')
    + thin(580, 150, 580, 470, INK, 3) + T(600, 320, 'many years', 's', 'start') + T(600, 355, 'less than 1 mm', 's', 'start') + T(600, 385, 'in a year', 's', 'start') + T(400, 580, 'one drop at a time', 's'))
put(Q, 'term.23', title('Haemoglobin picks up and gives up oxygen')
    + ion(190, 300, 90, RED, 'Hb', INK, 40) + ''.join(ion(190 + dx, 300 + dy, 22, '#9fd3ff', 'O2', INK, 15) for dx, dy in ((-120, -50), (-120, 50), (120, -50), (120, 50))) + T(190, 450, 'lungs: oxygen on', 's')
    + ion(610, 300, 90, '#c0392b', 'Hb', INK, 40) + ion(610 + 120, 300 - 50, 22, '#9fd3ff', 'O2', INK, 15) + T(610, 450, 'working muscle: oxygen off', 's') + arrow(350, 255, 450, 255) + arrow(450, 345, 350, 345))
put(Q, 'term.24', title('Acids we use in food')
    + circ(190, 300, 100, '#f6e04a') + circ(190, 300, 74, '#fff3a8') + ''.join(thin(190, 300, 190 + 74 * math.cos(math.radians(a)), 300 + 74 * math.sin(math.radians(a)), '#e9c92a', 4) for a in range(0, 360, 45)) + T(190, 450, 'lemon juice', 's')
    + path('M560,260 L560,200 L620,200 L620,260 L660,300 L660,470 L520,470 L520,300Z', '#e9d9a0') + rect(550, 170, 80, 30, INK, 5) + T(590, 520, 'vinegar', 's') + T(400, 570, 'both are acids', 's'))
def phx(v): return 80 + (v - 6) / 3 * 640
put(Q, 'term.25', title('The sea has slid about 0.1 towards acid')
    + ''.join(rect(80 + i * 128, 300, 128, 60, c, 0) for i, c in enumerate(('#e8593b', '#f6c744', '#7ab648', '#4aa3df', '#5b4ab8'))) + rect(80, 300, 640, 60, 'none', 8)
    + ''.join(T(phx(v), 395, str(v), 's') for v in (6, 7, 8, 9)) + T(80, 450, 'acid', 's', 'start') + T(720, 450, 'alkaline', 's', 'end')
    + thin(phx(8.2), 290, phx(8.2), 220, INK, 3) + T(phx(8.2) + 40, 205, 'before: 8.2', 's') + thin(phx(8.1), 290, phx(8.1), 160, INK, 3) + T(phx(8.1) - 20, 145, 'now: 8.1', 's')
    + poly([(phx(8.2) - 10, 288), (phx(8.2) + 10, 288), (phx(8.2), 304)], INK) + poly([(phx(8.1) - 10, 288), (phx(8.1) + 10, 288), (phx(8.1), 304)], RED)
    + T(400, 525, 'sea surface, on the pH scale', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

"""Code-drawn diagrams, batch h701 (redraws of dropped pictures).
python3 app/build/drawings_py/l45_h701.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, BROWN, STEEL = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#a9794a', '#c9ced8'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def ptsd(pts, col=INK, w=3, dash=''): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {dash}/>'
def wavy(x, y, h, col=BLUE):
    return ptsd([(x, y), (x + 10, y - h * .25), (x - 10, y - h * .5), (x + 10, y - h * .75), (x, y - h)], col, 4) 

# ---- Swachh Bharat expl.17
U = 'sci.environment.swachh-bharat.L3'
b = rect(20, 20, 370, 560, '#e9f6df', 14) + rect(410, 20, 370, 560, '#f3e3e3', 14)
b += T(205, 70, 'Use again', 't') + T(595, 70, 'Throw away', 't')
# banana leaf with meal
b += el(150, 215, 130, 80, '#5fae4a', -8) + thin(30, 235, 270, 195, '#3d7f31', 3)
b += circ(110, 205, 34, '#fff') + dot(100, 198, 5, '#e8c36a') + dot(118, 208, 5, '#e8c36a') + dot(108, 214, 4, '#e8c36a')
b += circ(185, 200, 18, '#e8593b') + circ(205, 225, 14, '#f6c744') + circ(160, 235, 12, '#7ab648')
# kulhad
b += path('M60,330 L140,330 L128,430 Q100,442 72,430 Z', '#c4673a') + thin(62, 342, 138, 342, '#8e4624', 4)
# tiffin
b += rect(180, 300, 100, 38, STEEL, 6) + rect(180, 340, 100, 38, STEEL, 6) + rect(180, 380, 100, 38, STEEL, 6)
b += rect(184, 288, 92, 14, '#aab0bd', 6) + thin(285, 305, 285, 405, INK, 4) + thin(175, 305, 175, 405, INK, 4) + thin(175, 292, 285, 292, INK, 5)
# cloth bag
b += rect(130, 450, 120, 110, '#f6c744', 10) + f'<path class="o n" d="M160,450 Q160,415 190,415 Q220,415 220,450"/>' + thin(135, 480, 245, 480, '#c99a1d', 4)
# plastic
for k in range(4): b += el(520, 330 - k * 14, 95, 28, '#f4f4f4' if k % 2 else '#e6edf2')
b += el(520, 262, 95, 28, '#f4f4f4') + el(520, 262, 62, 16, '#e2e9ee')
b += path('M630,150 L720,150 L708,280 L642,280 Z', '#cdeaf7') + thin(636, 185, 714, 185, INK, 3)
b += thin(470, 400, 545, 475, '#e8593b', 9) + el(460, 392, 22, 14, '#e8593b', 40)
b += path('M560,420 Q560,390 600,390 L700,390 Q740,390 740,420 L750,550 Q650,575 550,550 Z', '#f9c3c8') + f'<path class="o n" d="M600,395 Q600,345 650,345 Q700,345 700,395"/>'
b += T(650, 120, 'cup', 's') if False else ''
put(U, 'expl.17', b)

# ---- soil jar flow.a6 (top view)
U = 'sci.planet-earth.soil-and-crops.L3'
b = rect(0, 0, 800, 600, '#d9b27c', 0, 'style="stroke:none"') + rect(30, 30, 740, 540, '#e6c392', 20)
def cup(x, y):
    return circ(x, y, 70, '#fff') + circ(x, y, 52, '#6b4a2b') + dot(x - 15, y - 10, 5, '#8a6a46') + dot(x + 20, y + 14, 6, '#4a3119') + dot(x + 5, y - 25, 4, '#8a6a46')
b += cup(160, 160) + cup(330, 160) + T(245, 270, 'soil', 't')
# sieve
b += circ(160, 420, 90, '#aab0bd') + circ(160, 420, 72, '#fff')
for k in range(-60, 61, 20):
    b += thin(160 + k, 420 - 68, 160 + k, 420 + 68, '#9aa', 2) + thin(160 - 68, 420 + k, 160 + 68, 420 + k, '#9aa', 2)
b += rect(240, 405, 90, 28, '#aab0bd', 12) + T(160, 540, 'sieve', 't')
# jar
b += circ(560, 160, 100, '#bfe3f5') + circ(560, 160, 80, '#eaf6fb') + T(560, 290, 'jar', 't')
# bowl
b += circ(430, 420, 80, '#e8593b') + circ(430, 420, 58, '#f9c9bd') + T(430, 540, 'bowl', 't')
# jug
b += circ(650, 420, 62, '#4aa3df') + circ(650, 420, 46, '#a7d8f5') + path('M590,395 L560,375 L585,420 Z', '#4aa3df') + rect(700, 395, 50, 28, '#4aa3df', 12) + T(660, 540, 'jug', 't')
put(U, 'flow.a6', b)

# ---- turgor
U = 'sci.plants.inside-plants.L4'
b = ''
b += rect(190, 110, 420, 360, '#6aa84f', 60) + rect(215, 135, 370, 310, '#9fd7f5', 45)
for k in range(8):
    a = k * math.pi / 4
    c, s_ = math.cos(a), math.sin(a)
    rx, ry = 150, 118
    x0, y0 = 400 + c * 45, 290 + s_ * 35
    x1, y1 = 400 + c * rx + c * 20, 290 + s_ * ry + s_ * 20
    b += arrow(round(x0), round(y0), round(x1), round(y1))
for (x, y, dx, dy) in ((180, 290, 1, 0), (620, 290, -1, 0)):
    b += arrow(x - dx * 40, y - dy * 40, x, y).replace(f'x1="{x - dx*40}"', f'x1="{x - dx*40}"')
b += T(400, 540, 'turgor', 't') + T(400, 580, 'sap pushes on the wall', 's')

put(U, 'term.12', b)

# ---- evaporate
b = sun(700, 110) if False else ''
b += ''.join(thin(700 + math.cos(a) * 52, 110 + math.sin(a) * 52, 700 + math.cos(a) * 72, 110 + math.sin(a) * 72, '#f2a516', 6) for a in [k * math.pi / 5 for k in range(10)]) + circ(700, 110, 42, '#ffd84a')
b += thin(60, 130, 520, 130, INK, 5) + rect(55, 100, 14, 360, '#a9794a', 4) + rect(515, 100, 14, 360, '#a9794a', 4)
b += path('M150,134 L430,134 L430,430 Q390,450 350,430 Q310,450 270,430 Q230,450 190,430 L150,430 Z', '#7cc4ee')
b += path('M150,134 L430,134 L430,205 Q290,235 150,205 Z', '#f1ead0')
b += T(290, 360, 'wet', 't') + T(290, 190, 'drying', 's')
for x in (190, 290, 390): b += wavy(x, 115, 80, BLUE)
for x in (190, 290, 390): b += arrow(x, 85, x, 55) if False else ''
b += T(290, 540, 'evaporate', 't')
put(U, 'term.25', b)

# ---- sap
b = ground = ''
b = rect(0, 480, 800, 120, '#8a6a46', 0, 'style="stroke:none"') + thin(0, 480, 800, 480, INK, 4)
b += path('M110,480 L130,170 L270,170 L290,480 Z', '#d9e6a8') + el(200, 170, 70, 18, '#f3f9d8')
for x in (160, 200, 240): b += thin(x, 200, x - 2, 470, '#b9c97e', 2)
b += path('M200,172 Q222,205 200,225 Q178,205 200,172 Z', '#a7e0f5')
b += thin(215, 170, 450, 128, INK, 3) + thin(215, 190, 480, 360, INK, 3)
b += circ(560, 250, 160, '#fff') + circ(560, 250, 160, 'none')
b += f'<clipPath id="mc"><circle cx="560" cy="250" r="156"/></clipPath><g clip-path="url(#mc)">'
for x in (450, 520, 590, 660): b += rect(x, 80, 50, 360, '#a7e0f5', 18)
b += '</g>' + circ(560, 250, 160, 'none')
b += T(560, 440, 'tubes full of sap', 's') if False else ''
b += T(560, 540, 'sap', 't') + T(200, 540, 'banana stump', 's') 
put(U, 'term.29', b)

# ---- balloon / cell
b = rect(40, 120, 330, 330, '#d9b27c', 6)
b += el(205, 285, 163, 163, '#f4a6b8')
b += f'<path class="o n" d="M205,430 Q205,470 190,480" style="stroke-width:3"/>'
for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
    b += arrow(205 + dx * 40, 285 + dy * 40, 205 + dx * 118, 285 + dy * 118) if False else ''
b += T(205, 530, 'balloon in a box', 's')
b += rect(430, 120, 330, 330, '#6aa84f', 40) + rect(452, 142, 286, 286, '#a7d8f5', 26)
b += T(595, 295, 'sap', 's')
b += thin(595, 80, 595, 125, INK, 3) + T(595, 70, 'wall', 't')
b += f'<path d="M452,142 L738,142 L738,428 L452,428Z" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="3 5" rx="26"/>'
b += thin(595, 455, 595, 428, INK, 3) + T(595, 490, 'membrane', 't')
b += T(595, 540, 'a plant cell', 's')
b += T(205, 80, 'box', 't') + thin(205, 90, 205, 118, INK, 3)
put(U, 'term.7', b)

# ---- flood seed
U = 'sci.seeds-and-life-cycles.seed-dispersal.L4'
b = path('M0,260 Q90,170 220,300 L300,420 L0,420 Z', '#8fbf6a') + rect(-10, 380, 820, 220, '#7cc4ee', 0, 'style="stroke:none"')
b += path('M520,330 Q640,260 820,300 L820,420 L520,420 Z', '#7ab648')
b += path('M0,400 Q200,370 400,410 T800,400 L800,600 L0,600 Z', '#4aa3df')
b += ptsd([(60, 440), (80, 430), (100, 440)], '#fff', 3) + ptsd([(500, 480), (520, 470), (540, 480)], '#fff', 3)
b += el(250, 390, 70, 12, '#8a5a2b') + thin(215, 385, 190, 360, '#5b3a1b', 5) + thin(280, 385, 305, 365, '#5b3a1b', 5)
b += el(250, 366, 20, 28, '#f6c744')
b += ptsd([(250, 340), (320, 250), (450, 230), (580, 270), (650, 330)], INK, 4, 'stroke-dasharray="3 12"') + arrow(640, 322, 665, 345)
b += T(250, 460, 'one seed', 't') + T(670, 270, 'far valley', 't') + T(100, 200, 'hill', 's')
put(U, 'term.41', b)

# ---- ice stupa through window
U = 'sci.sky.other-worlds.L5'
b = rect(0, 0, 800, 600, '#8b5a2b', 0, 'style="stroke:none"')
b += rect(80, 60, 640, 400, '#bfe3f5', 4)
b += rect(80, 330, 640, 130, '#c9a56b', 0)
b += path('M80,330 L220,150 L300,240 L430,110 L560,230 L640,170 L720,230 L720,330 Z', '#9aa7b8')
b += path('M430,110 L385,170 L420,190 L445,165 L480,185 L560,230 L520,170Z', '#fff')
b += path('M320,330 L415,140 L510,330 Z', '#d6f0fb') + thin(415, 160, 400, 320, '#7fb8d6', 3) + thin(365, 270, 375, 320, '#7fb8d6', 3)
b += thin(600, 60, 600, 460, INK, 6) + thin(80, 260, 720, 260, INK, 6) if False else thin(250, 60, 250, 460, INK, 6)
b += rect(60, 450, 680, 30, '#a9794a', 4)
b += rect(140, 405, 80, 45, STEEL, 6) + rect(250, 392, 70, 58, STEEL, 6) + thin(145, 418, 215, 418, INK, 3)
b += rect(560, 450, 70, 20, '#c4673a', 4) if False else ''
b += rect(590, 495, 90, 15, '#d4a35e', 4) + thin(595, 510, 590, 590, INK, 5) + thin(675, 510, 680, 590, INK, 5)
b += T(410, 120, 'ice cone', 't') if False else ''
b += T(520, 405, 'ice cone', 't') if False else ''
put(U, 'story.3', b)

# ---- electron
b = circ(210, 300, 150, '#e6d9fb') + circ(210, 300, 105, '#d3c2f5') + circ(210, 300, 9, '#e8593b')

b += f'<ellipse cx="210" cy="300" rx="85" ry="85" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 6"/>'
b += circ(278, 250, 15, '#4aa3df') + T(210, 505, 'atom', 's')
b += thin(400, 300, 640, 300, INK, 5) + arrow(500, 300, 640, 300)
for (x, y) in ((470, 250), (540, 345), (600, 255), (660, 340)): b += circ(x, y, 12, '#4aa3df')
b += T(540, 405, 'solar wind', 's') + T(278, 215, 'electron', 't') if False else T(540, 405, 'solar wind', 's')
b += thin(285, 238, 330, 150, INK, 3) + T(340, 125, 'electron', 't')
put(U, 'term.63', b)

# ---- load line
U = 'sci.states.floating-and-sinking.L4'
b = rect(0, 0, 800, 600, '#bfe3f5', 0, 'style="stroke:none"')
b += rect(40, 30, 720, 520, '#2f5d9e', 10) + rect(40, 30, 720, 50, '#e8593b', 0)
b += '<rect x="0" y="300" width="800" height="300" fill="#4aa3df" opacity=".45"/>' + thin(0, 300, 800, 300, INK, 4)
b += circ(300, 330, 62, '#fff') + thin(225, 330, 375, 330, INK, 7)
b += thin(430, 300, 520, 300, '#fff', 10) + thin(430, 330, 520, 330, '#fff', 10) + thin(430, 360, 520, 360, '#fff', 10)

b += ptsd([(80, 400), (120, 390), (160, 400)], '#fff', 3) + ptsd([(620, 440), (660, 430), (700, 440)], '#fff', 3)
b += T(400, 520, 'load line', 't')
put(U, 'term.12', b)

# ---- isomers
U = 'sci.the-very-small.molecules.L4'
def ball(x, y, k):
    f, r = {'C': ('#33363f', 24), 'H': ('#ffffff', 16), 'O': (RED, 24)}[k]
    return circ(x, y, r, f)
def bond(p, q): return thin(p[0], p[1], q[0], q[1], '#6b4a2b', 8)
def mol(ox, oy, atoms, bonds):
    pts = {n: (ox + x, oy + y) for n, (k, x, y) in atoms.items()}
    b = ''.join(bond(pts[a], pts[c]) for a, c in bonds)
    return b + ''.join(ball(*pts[n], atoms[n][0]) for n in atoms)
# ethanol CH3-CH2-OH
eth = {'C1': ('C', -80, 0), 'C2': ('C', 0, 0), 'O': ('O', 80, 0), 'H1': ('H', -80, -65), 'H2': ('H', -80, 65), 'H3': ('H', -145, 0),
       'H4': ('H', 0, -65), 'H5': ('H', 0, 65), 'H6': ('H', 135, 0)}
eb = [('C1', 'C2'), ('C2', 'O'), ('C1', 'H1'), ('C1', 'H2'), ('C1', 'H3'), ('C2', 'H4'), ('C2', 'H5'), ('O', 'H6')]
dme = {'C1': ('C', -80, 0), 'O': ('O', 0, 0), 'C2': ('C', 80, 0), 'H1': ('H', -80, -65), 'H2': ('H', -80, 65), 'H3': ('H', -145, 0),
       'H4': ('H', 80, -65), 'H5': ('H', 80, 65), 'H6': ('H', 145, 0)}
db = [('C1', 'O'), ('O', 'C2'), ('C1', 'H1'), ('C1', 'H2'), ('C1', 'H3'), ('C2', 'H4'), ('C2', 'H5'), ('C2', 'H6')]
b = rect(0, 400, 800, 200, '#d9b27c', 0, 'style="stroke:none"') + thin(0, 400, 800, 400, INK, 4)
b += g(mol(0, 0, eth, eb), 205, 290, 1.2) + g(mol(0, 0, dme, db), 600, 290, 1.2)
b += T(215, 470, 'ethanol', 't') + T(595, 470, 'dimethyl ether', 't')
b += T(400, 555, 'isomers', 't')
put(U, 'term.23', b)

# ---- seesaw
U = 'sci.weather.monsoon-and-oceans.L5'
b = rect(0, 380, 800, 220, '#4aa3df', 0, 'style="stroke:none"') + thin(0, 380, 800, 380, INK, 4)
b += poly([(400, 380), (340, 470), (460, 470)], '#a9794a') if False else ''
b += poly([(400, 300), (360, 385), (440, 385)], '#a9794a')
b += g(rect(-300, -9, 600, 18, '#f6c744', 6), 400, 285, 1, 11)
# right end (Tahiti, east) is up? pivot rotate 11 deg: right end goes down. use -11 for right end up
out_prev = b
b = rect(0, 380, 800, 220, '#4aa3df', 0, 'style="stroke:none"') + thin(0, 380, 800, 380, INK, 4)
b += poly([(400, 300), (360, 385), (440, 385)], '#a9794a')
b += g(rect(-300, -9, 600, 18, '#f6c744', 6), 400, 300, 1, -10)
# plank ends: right (700,248) up, left (100,352) down
b += circ(700, 232, 22, '#7ab648') + circ(100, 336, 22, '#7ab648')
b += T(655, 135, 'Tahiti: high', 't') + T(125, 285, 'Darwin: low', 't')
b += T(700, 150, 'high', 's') if False else ''
b += arrow(560, 245, 560, 185) + arrow(250, 255, 250, 300)
b += T(400, 520, 'high one end, low the other', 't')
b += T(700, 130, 'HIGH', 's') if False else ''
put(U, 'term.15', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')

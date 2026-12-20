"""Code-drawn diagrams: weather wind-and-air L5, what-is-life (cells-divide, cells, edge-of-life, inside-a-cell) L5,
air-around-us L4, animal-behaviour L4. python3 app/build/drawings_py/l45_h511.py <out dir>."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, dashed, T, title,
                    ground, sc, pol, arc, sine, wl, tube, sun, drop)

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
W5, C5, E5, I5, A4, B4 = ('sci.weather.wind-and-air.L5', 'sci.what-is-life.cells.L5', 'sci.what-is-life.edge-of-life.L5',
                          'sci.what-is-life.inside-a-cell.L5', 'sci.air.air-around-us.L4', 'sci.animal-behaviour.migration.L4')
CD5 = 'sci.what-is-life.cells-divide.L5'
def cloud(x, y, s=1): return sc(el(0, 0, 50, 24, '#fff') + el(-30, 6, 30, 18, '#fff') + el(32, 8, 32, 18, '#fff'), x, y, s)
def palm(x, y, s=1, lean=0):
    return sc(path('M0,0 Q%d,-60 %d,-120' % (lean, lean * 1.5), 'none', 9, '#8a5a2b') + ''.join(el(dx, -120 + dy, 40, 9, '#4f9a3a', a) for dx, dy, a in ((-30, 6, 25), (30, 6, -25), (-24, -8, 60), (24, -8, -60), (0, -10, 0))).replace('<ellipse', '<ellipse', 1), x + 0, y, s)
def turbine(x, y, s, rot=0):
    b = poly([(-5, 0), (5, 0), (2, -150), (-2, -150)], '#fff') + circ(0, -150, 8, '#fff')
    for k in range(3):
        a = math.radians(rot + k * 120); b += poly([(0, -150), (math.sin(a - .08) * 70, -150 - math.cos(a - .08) * 70), (math.sin(a) * 85, -150 - math.cos(a) * 85)], '#fff')
    return sc(b, x, y, s)
def house(x, y, w, h, f, roof='#c4562a'): return rect(x, y, w, h, f, 4) + poly([(x - 8, y), (x + w / 2, y - h * .6), (x + w + 8, y)], roof)

# ---- wind-and-air L5 ----
b = rect(-10, -10, 820, 520, '#dff1fb', 0)
for i in range(8): b += f'<rect x="230" y="{70 + i * 46}" width="340" height="46" fill="#8fc7e8" opacity="{.12 + i * .05:.2f}"/>'
b += title('The air above pushes down')
b += '<path class="o" d="M-10,470 Q150,380 300,450 Q500,520 810,430 L810,610 L-10,610Z" fill="#8fbf5e"/>' + house(90, 440, 50, 34, '#f6e3b0') + house(160, 430, 44, 30, '#f4b6c6')
for x in (260, 330, 400, 470, 540): b += arrow(x, 110, x, 440 if x != 260 else 440)
b = b.replace('y2="440" marker', 'y2="425" marker')
b += rect(350, 500, 120, 60, '#fff', 6) + ''.join(arrow(*a) for a in ((330, 530, 345, 530), (490, 530, 475, 530), (410, 470, 410, 495), (410, 590, 410, 565)))
b += T(560, 330, 'air pushes down', 's', 'start')
put(W5, 'term.4', b)

b = f'<rect x="0" y="0" width="800" height="600" fill="#a9d8f2"/>' + title('A kite rides a thermal')
b += '<rect class="o" x="-10" y="520" width="820" height="100" fill="#4a4a52"/>' + thin(0, 570, 800, 570, '#f6e2a0', 6)
for x in range(60, 760, 70): b += wl(sine(x, 500, 0, 0, 1) + [(x, 505), (x + 8, 485), (x - 8, 470), (x, 450)], '#ffd9a8', 3)
b += '<ellipse cx="400" cy="320" rx="130" ry="200" fill="#ffd9a8" opacity=".7"/>'
b += path('M350,470 C250,400 450,360 400,300 C350,240 440,210 410,160', 'none', 6, '#f28c28', 'marker-end="url(#a)" stroke-dasharray="10 8"')
k = el(0, 0, 55, 10, '#2b2b33', 0) + poly([(-12, -4), (-120, -30), (-80, 10), (-12, 12)], '#2b2b33') + poly([(12, -4), (120, -30), (80, 10), (12, 12)], '#2b2b33') + poly([(-8, 8), (-26, 52), (0, 40), (26, 52), (8, 8)], '#2b2b33') + circ(0, -8, 11, '#2b2b33')
b += sc(k, 400, 150, .9) + sc(k, 330, 310, .55, ) + T(580, 300, 'thermal', 't') + T(580, 335, 'warm air rising', 's')
b += palm(90, 520, .9, 10) + palm(720, 520, .8, -10)
put(W5, 'term.10', b)

b = title('Delhi is at 29 degrees north')
cx, cy, R = 300, 340, 220
b += circ(cx, cy, R, '#8fd0f0') + path(f'M{cx-60},{cy-150} q40,-30 80,0 q10,40 -20,60 q-40,10 -60,-60Z', '#7ab648') + path(f'M{cx+20},{cy+40} q50,-20 70,30 q-20,60 -60,40 q-30,-30 -10,-70Z', '#7ab648')
b += thin(cx - R - 30, cy, cx + R + 30, cy, RED, 5) + T(cx + R + 40, cy + 6, 'Equator', 's', 'start')
px, py = pol(cx, cy, R, 61)  # 29 deg above horizontal = 61 deg from vertical
b += thin(cx, cy, px, py, INK, 5) + dot(px, py, 10, RED) + T(px + 16, py - 12, 'Delhi', 't', 'start') + dot(cx, cy, 7)
b += arc(cx, cy, 90, 90, 61, False) + T(cx + 130, cy - 38, '29 degrees', 's', 'start')
b += T(cx, 90, 'north', 's') + thin(cx, 100, cx, 112, INK, 3)
put(W5, 'term.18', b.replace('x="%d" y="%d"' % (cx + 130, cy - 38), 'x="%d" y="%d"' % (cx + 105, cy + 40)))

b = '<rect x="0" y="0" width="800" height="600" fill="#bfe3f5"/>' + '<rect class="o" x="-10" y="300" width="820" height="320" fill="#3b8fcf"/>' + title('Trade winds')
for y in (330, 400, 470, 540): b += wl(sine(0, y, 800, 6, 90, y / 50), '#2f78b3', 4)
b += dashed([(700, 350), (560, 380), (420, 350), (280, 370), (150, 350)], INK, 4)
ship = '<path class="o" d="M-80,0 L80,0 L55,36 L-60,36Z" fill="#8a5a2b"/>' + thin(0, 0, 0, -150, INK, 6) + poly([(-60, -135), (60, -135), (50, -70), (-50, -70)], '#fff') + poly([(-66, -60), (66, -60), (58, -8), (-58, -8)], '#fff') + poly([(0, -150), (-40, -140), (0, -134)], RED)
b += sc(ship, 400, 330, 1.1)
for i, (x, y) in enumerate(((560, 120), (610, 200), (500, 190))): b += arrow(x + 120, y - 20, x, y + 50)
b += T(570, 100, 'trade winds', 's')
put(W5, 'term.21', b)

b = '<rect x="0" y="0" width="800" height="600" fill="#cdeaf7"/>' + sun(110, 100, 45) + title('Sea water becomes vapour')
b += '<rect class="o" x="-10" y="380" width="520" height="240" fill="#3b8fcf"/>' + ''.join(wl(sine(10, 400 + i * 45, 480, 6, 80, i), '#2f78b3', 4) for i in range(3))
for x in (60, 150, 240, 330, 420): b += wl(sine(x, 370, 0, 0, 1) + [(x, 372), (x + 12, 340), (x - 10, 305), (x + 6, 265)], '#fff', 5)
b += arrow(150, 215, 450, 215).replace('class="o"', 'class="o" style="stroke-width:6"')
b += '<path class="o" d="M510,390 L800,380 L800,610 L510,610Z" fill="#e6d29a"/>' + palm(580, 395, .8, 14) + palm(700, 395, .9, -10)
b += rect(570, 130, 100, 90, '#e8f6fc', 10) + '<rect x="574" y="170" width="92" height="46" rx="6" fill="#8fd0f0"/>'
for x, y in ((600, 100), (640, 85), (620, 115)): b += dot(x, y, 4, '#8fb4c8')
b += T(260, 130, 'water vapour', 's') + T(620, 245, 'a glass', 's')
put(W5, 'term.26', b)

b = '<rect x="0" y="0" width="800" height="600" fill="#cdeaf7"/>' + title('Tibetan Plateau')
b += '<path class="o" d="M-10,520 L-10,480 Q120,470 200,470 L260,330 L300,250 L340,310 L380,130 L420,300 L470,230 L520,330 L540,330 L560,260 L800,260 L810,520Z" fill="#fff"/>'
b += '<path class="o" d="M-10,520 L-10,470 Q120,462 200,470 L255,360 Q300,420 330,500 L330,520Z" fill="#7ab648"/>'
b += '<path class="o" d="M540,330 L560,260 L810,260 L810,520 L540,520Z" fill="#d9c58f"/>'
b += dashed([(530, 260), (790, 260)], RED, 4) + ''.join(f'<ellipse class="o" cx="{x}" cy="{y}" rx="26" ry="9" fill="#8fd0f0"/>' for x, y in ((620, 330), (740, 360)))
for x, y in ((600, 295), (690, 300), (700, 400)):
    b += sc(el(0, 0, 24, 14, '#4a3a2a') + el(24, -8, 10, 9, '#4a3a2a') + ''.join(thin(i, 8, i, 24, '#4a3a2a', 4) for i in (-16, -6, 8, 18)), x, y, 1)
b += T(660, 235, 'high flat plateau', 's') + T(130, 440, 'plains', 's') + T(380, 105, 'Himalaya', 's') + T(400, 560, 'side view, heights not to scale', 's')
put(W5, 'term.27', b)

b = '<rect x="0" y="0" width="800" height="600" fill="#a9d8f2"/>' + cloud(150, 130, 1.2) + cloud(620, 90, 1) + title('Wind farm at Muppandal')
b += '<path class="o" d="M-10,470 Q200,420 400,460 Q600,420 810,450 L810,610 L-10,610Z" fill="#d4b16a"/>' + '<path d="M-10,560 Q300,510 810,545" fill="none" stroke="#8f8f98" stroke-width="18"/>'
for x, y, s, r in ((160, 470, .8, 10), (330, 450, 1.1, 50), (520, 460, .95, 30), (690, 450, 1.2, 80)): b += turbine(x, y, s, r)
b += palm(60, 520, .8, 12) + palm(750, 540, .8, -10)
for y in (180, 260, 330): b += arrow(20, y, 130, y)
b += T(400, 590, 'Muppandal, Tamil Nadu', 's')
put(W5, 'term.30', b)

b = '<rect x="0" y="0" width="800" height="600" fill="#cdeaf7"/>' + '<rect class="o" x="-10" y="320" width="820" height="300" fill="#3b8fcf"/>' + title('A dhow crosses the sea')
b += '<path class="o" d="M-10,320 L-10,260 Q60,250 120,320Z" fill="#d9c58f"/>' + '<path class="o" d="M810,320 L810,260 Q740,250 680,320Z" fill="#d9c58f"/>' + T(70, 235, 'Gujarat', 's') + T(730, 235, 'East Africa', 's')
b += dashed([(130, 470), (300, 500), (500, 480), (670, 470)], INK, 4)
dh = '<path class="o" d="M-110,0 L110,0 L90,40 L-80,40 L-100,20Z" fill="#8a5a2b"/>' + thin(0, 0, 0, -190, INK, 6) + '<path class="o" d="M0,-185 L-100,-25 L6,-25Z" fill="#fff"/>' + '<path class="o" d="M10,-120 L90,-14 L10,-14Z" fill="#fff"/>' + ''.join(rect(-90 + i * 36, -22, 28, 22, '#c9a15a', 3) for i in range(4)) + rect(60, -26, 22, 26, '#e8c98a', 3)
b += sc(dh, 400, 420, 1.0)
put(W5, 'term.34', b)

b = '<rect x="0" y="0" width="800" height="600" fill="#cdeaf7"/>' + title('Turbulence')
for y in (180, 250, 320, 390): b += arrow(30, y, 160, y).replace('class="o"', 'class="o" style="stroke-width:3"')
import random; rnd = random.Random(5)
for cx_, cy_, r in ((420, 200, 30), (520, 300, 42), (460, 400, 26), (620, 200, 22), (660, 340, 34), (560, 130, 18), (400, 310, 18), (730, 250, 18)):
    b += f'<path d="M{cx_-r},{cy_} a{r},{r} 0 1 1 {r},{r} a{r*.6},{r*.6} 0 1 1 {-r*.6},{-r*.6}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>'
pl = el(0, 0, 90, 20, '#fff') + poly([(-20, 0), (-60, -60), (-40, -60), (20, 0)], STEEL) + poly([(-20, 0), (-60, 60), (-40, 60), (20, 0)], STEEL) + poly([(-80, -6), (-100, -40), (-86, -40), (-62, -6)], STEEL) + '<path d="M40,-6 L60,-6 M10,-6 L24,-6" stroke="#1f2440" stroke-width="3"/>'
b += sc(pl, 330, 280, 1.0).replace('translate(330 280)', 'translate(290 285) rotate(-10)')
b += T(560, 520, 'turbulence', 't') + T(150, 520, 'smooth', 's')
put(W5, 'term.37', b)

b = '<rect x="0" y="0" width="800" height="600" fill="#3b8fcf"/>'
b += '<path class="o" d="M-10,0 L230,0 Q250,150 200,260 Q170,380 250,470 Q270,540 240,610 L-10,610Z" fill="#8fbf5e"/>'
b += house(40, 330, 40, 30, '#f6e3b0') + house(100, 345, 36, 28, '#f4b6c6') + house(60, 395, 44, 30, '#f6e3b0')
b += palm(40, 300, .6, 14) + palm(160, 330, .6, 16) + palm(120, 450, .6, 14)
for x, y in ((30, 90), (80, 130), (140, 90), (60, 200), (130, 190), (30, 520), (110, 540)): b += thin(x, y, x - 10, y + 30, '#1f2440', 4)
pts = []
for i in range(0, 540, 6):
    a = i / 60 * 1.0; r = 8 + i * .36; pts.append((540 + r * math.cos(a), 300 + r * math.sin(a)))
b += wl(pts, '#fff', 34).replace('stroke-linejoin="round"', 'stroke-linejoin="round" opacity=".9"') + circ(540, 300, 12, '#3b8fcf')
b += title('Cyclone over the Bay of Bengal').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#1f2440"') + T(600, 560, 'cyclone', 't') + T(100, 575, 'east coast', 's')
put(W5, 'term.39', b)

b = title('Three minerals') + rect(40, 430, 720, 40, '#a9794a', 8)
b += poly([(100, 430), (150, 340), (210, 330), (260, 430)], '#fff').replace('class="o"', 'class="o"')
for x, y in ((130, 380), (170, 370), (210, 395), (150, 410), (190, 345)): b += rect(x, y, 22, 22, '#f4fbff', 3, f'transform="rotate(12 {x} {y})"')
b += T(180, 505, 'salt', 't')
b += poly([(340, 430), (340, 270), (400, 220), (460, 270), (460, 430)], '#e6f4fa') + poly([(400, 220), (400, 430)], 'none') + thin(400, 220, 400, 430, '#8fb4c8', 3) + thin(340, 270, 400, 300, '#8fb4c8', 3) + thin(460, 270, 400, 300, '#8fb4c8', 3)
b += T(400, 505, 'quartz', 't')
b += '<path class="o" d="M540,430 Q520,380 560,350 Q590,310 640,330 Q690,320 710,370 Q740,410 715,430Z" fill="#cfcfc4"/>' + ''.join(dot(x, y, 4, '#8f8f98') for x, y in ((580, 390), (620, 360), (660, 400), (690, 380), (600, 415)))
b += T(630, 505, 'limestone', 't')
put(W5, 'term.43', b)


b = title('Wind on other planets (not to scale)')
def planet(cx, cy, col, extra, name):
    return circ(cx, cy, 70, col) + extra + T(cx, cy + 115, name, 't')
b += planet(110, 250, '#d9674a', wl([(70, 240), (80, 230), (70, 215), (85, 200), (75, 185)], '#fff6e0', 4) + wl([(60, 270), (100, 262), (140, 275)], '#f2b8a0', 5), 'Mars')
b += planet(310, 250, '#f1d27a', wl([(250, 230), (310, 215), (370, 230)], '#fff', 8) + wl([(245, 265), (310, 250), (375, 265)], '#fff', 8), 'Venus')
b += planet(510, 250, '#e7c9a0', ''.join(wl([(445, y), (510, y - 8), (575, y)], c, 8) for y, c in ((215, '#c4562a'), (250, '#fff6e0'), (285, '#c4562a'))) + el(540, 270, 24, 13, RED), 'Jupiter')
b += planet(710, 250, '#3b6fcf', ''.join(wl([(650, y), (710, y + 6), (770, y - 4)], '#a9d3f5', 5) for y in (215, 245, 280)), 'Neptune')
b = b.replace('<circle class="o" cx="110"', '<circle class="o" cx="110"')
b += T(400, 480, 'Each planet has its own winds', 's')
put(W5, 'expl.20', b)

# ---- shared bits for cells ----
def cell(cx, cy, rx, ry, f='#fbd3dd', nuc=True):
    return el(cx, cy, rx, ry, f) + (circ(cx, cy, min(rx, ry) * .38, '#b68ad4') + dot(cx - 4, cy - 4, min(rx, ry) * .1, '#7a4fa0') if nuc else '')
def rod(cx, cy, L, w, f='#7ab648', rot=0): return f'<rect class="o" x="{cx-L/2}" y="{cy-w/2}" width="{L}" height="{w}" rx="{w/2}" fill="{f}" transform="rotate({rot} {cx} {cy})"/>'
def rbc(cx, cy, r, rot=0): return el(cx, cy, r, r * .8, '#d6322e', rot) + el(cx, cy, r * .45, r * .32, '#a82320', rot)
def bg(c): return f'<rect x="0" y="0" width="800" height="600" fill="{c}"/>'

b = title('An animal cell and a bacterium')
b += cell(300, 320, 200, 170) + '<circle cx="300" cy="320" r="2" fill="none"/>' + rod(640, 320, 70, 34) + T(300, 540, 'animal cell', 's') + T(640, 540, 'bacterium', 's') + T(300, 130, 'nucleus', 's').replace('300', '300')
b += thin(300, 140, 300, 255, INK, 3)
put(C5, 'term.0', b)

b = title('Sample and whole') + rect(100, 400, 250, 25, STEEL, 12) + '<path class="o" d="M130,400 Q225,300 320,400Z" fill="#e8c98a"/>'
for x, y in ((190, 380), (225, 355), (260, 378), (215, 390), (290, 390), (160, 392)): b += el(x, y, 11, 9, '#f2d9a0', 20)
b += '<path class="o" d="M500,200 L690,200 L670,520 L520,520Z" fill="#c9ced8"/>' + ''.join(el(520 + (k * 37) % 150 + 20, 230 + (k * 53) % 260, 11, 9, '#f2d9a0', 20) for k in range(40)).replace('class="o"', 'class="o" style="stroke-width:2"')
b += T(225, 470, 'sample', 't') + T(595, 570, 'whole', 't')
put(C5, 'term.3', b)

b = bg('#dff1fb') + title('Red blood cells in a vessel')
b += tube('M20,230 L780,230', 120, '#f4b6c6') + ''.join(rbc(80 + i * 110, 230, 34, 0) for i in range(7)) + arrow(80, 330, 380, 330) 
b += circ(190, 470, 80, '#fff6e0') + el(190, 470, 62, 48, '#d6322e') + el(190, 470, 28, 20, '#a82320') + T(190, 580, 'red blood cell', 's') + T(500, 345, 'flow', 's', 'start')
b += T(520, 470, 'no nucleus', 's', 'start') + thin(430, 470, 480, 470, INK, 3)
put(C5, 'term.4', b.replace(T(500, 345, 'flow', 's', 'start'), '').replace(T(520, 470, 'no nucleus', 's', 'start'), T(520, 470, 'dimpled disc,', 's', 'start') + T(520, 500, 'no nucleus', 's', 'start')).replace(thin(430, 470, 480, 470, INK, 3), ''))

b = bg('#fbe3e8') + title('Capillary') + tube('M-20,300 L820,300', 56, '#f4a6b8')
for i in range(6): b += rbc(60 + i * 130, 300, 24, 0)
for x in range(30, 780, 80):
    b += cell(x, 170, 36, 40, '#f4b6c6') + cell(x + 40, 440, 36, 40, '#f4b6c6')
b += arrow(300, 270, 300, 210).replace('class="o"', 'class="o" style="stroke-width:3"') + arrow(380, 330, 380, 390).replace('class="o"', 'class="o" style="stroke-width:3"') + T(410, 130, 'oxygen and food', 's', 'start') + T(170, 570, 'capillary', 't')
put(C5, 'term.8', b)

b = bg('#cdeaf7') + title('Life in one drop')
b += circ(400, 330, 210, '#e8f6fc')
for x, y, r in ((300, 250, 20), (500, 260, -30), (330, 400, 40)): b += rod(x, y, 60, 22, '#7ab648', r)
for x, y in ((470, 380), (420, 230), (290, 330)): b += circ(x, y, 22, '#e8793b')
b += el(420, 340, 40, 28, '#f6d17a', 20) + circ(448, 316, 12, '#f6d17a')
b += T(270, 220, 'rod', 's') + T(520, 420, 'ball', 's') + T(420, 395, 'yeast', 's')
put(C5, 'term.9', b)

b = title('Bacteria are tiny next to a cheek cell')
b += el(500, 300, 250, 200, '#fbd3dd') + circ(500, 300, 70, '#b68ad4')
for x, y, r in ((130, 160, 20), (190, 210, 70), (120, 260, 120), (180, 150, 45)): b += rod(x, y, 40, 16, '#7ab648', r)
for x, y in ((150, 340), (200, 380), (110, 400)): b += circ(x, y, 14, '#e8793b')
b += thin(250, 520, 750, 520, INK, 4) + thin(250, 505, 250, 535, INK, 4) + thin(750, 505, 750, 535, INK, 4)
for k in range(1, 10): b += thin(250 + k * 50, 512, 250 + k * 50, 528, INK, 3)
b += T(500, 570, '10 bacteria across one cell', 's') + T(500, 490, 'cheek cell', 's') + T(150, 450, 'bacteria', 's')
put(C5, 'term.10', b)

b = bg('#f6e3b0') + title('Fibre-rich foods')
b += '<path class="o" d="M100,200 Q400,120 700,200 L700,500 Q400,580 100,500Z" fill="#7ab648"/>' + '<path d="M130,230 Q400,160 670,230 L670,470 Q400,540 130,470Z" fill="#a9d36a"/>'
b += el(300, 330, 90, 60, '#8a5a3a') + el(300, 320, 70, 40, '#a6724a') + T(300, 440, 'ragi', 's')
b += '<path class="o" d="M470,260 Q540,220 610,280 Q620,350 540,370 Q470,350 470,260Z" fill="#f2b84a"/>' + T(540, 410, 'dal', 's')
b += circ(470, 440, 50, '#e8e08a') + circ(470, 440, 28, '#f4a6b8') + ''.join(dot(470 + dx, 440 + dy, 3, '#6b4a2a') for dx, dy in ((-8, -6), (6, 8), (0, 0), (-6, 10), (9, -8))) + T(470, 520, 'guava', 's')
for k in range(6): b += el(610 + k * 4, 420 + k * 10, 26, 8, '#4f9a3a', -20 + k * 6)
b += T(610, 505, 'beans', 's')
put(C5, 'term.13', b.replace('fibre-rich', 'fibre-rich'))

# ---- cells-divide ----
b = bg('#fbe3e8') + title('Necrosis')
for x, y in ((120, 230), (200, 380), (640, 230), (590, 400), (120, 450)): b += cell(x, y, 62, 50, '#f9c4cf') + f'<circle cx="{x}" cy="{y}" r="62" fill="none"/>'
b += '<circle cx="400" cy="320" r="130" fill="#f2b8a0" opacity=".55"/>' + circ(400, 320, 100, '#ffe9ee') + '<path d="M300,300 L330,320 L310,340" fill="none" stroke="#d6322e" stroke-width="6" stroke-linecap="round"/>'
b += circ(400, 320, 40, '#b68ad4')
for dx, dy in ((-130, 20), (120, -30), (60, 120), (-60, -110), (140, 80), (-110, 100)): b += dot(400 + dx, 320 + dy, 9, '#d6322e')
b += T(400, 520, 'cell bursts, area swells', 's')
put(CD5, 'term.14', b)

b = title('One pair goes to the same end')
b += el(400, 310, 330, 190, '#e8f6fc') + circ(100, 310, 14, '#8f8f98') + circ(700, 310, 14, '#8f8f98')
cols = [RED, BLUE, GREEN, YEL]
for k, c in enumerate(cols):
    y = 210 + k * 65
    for x in ((250, 550) if k < 3 else (250, 300)):
        b += thin(104, 310, x - 14, y, GREY, 2) if x < 400 else thin(696, 310, x + 14, y, GREY, 2)
        b += rod(x, y, 40, 16, c, 0)
b += thin(550, 210, 550, 210, GREY, 1) + T(400, 560, 'both go to one side', 's') + T(100, 350, 'pole', 's') + T(700, 350, 'pole', 's')
put(CD5, 'expl.4', b)

# ---- flat-lay objects (each drawn at x, y; label under) ----
def lab(x, y, s): return T(x, y, s, 's')
def o_coin(x, y, r=34, f='#d9b44a', mark='1'): return circ(x, y, r, f) + circ(x, y, r - 8, 'none') + T(x, y + 8, mark, 's')
def o_tumbler(x, y, w=90, h=110, f=STEEL):
    return f'<path class="o" d="M{x-w/2},{y-h/2} L{x+w/2},{y-h/2} L{x+w/2-10},{y+h/2} L{x-w/2+10},{y+h/2}Z" fill="{f}"/>' + thin(x - w / 2 + 12, y - h / 2 + 14, x - w / 2 + 18, y + h / 2 - 14, '#fff', 5)
def o_towel(x, y): return rect(x - 70, y - 40, 140, 80, '#6fb7d9', 6) + ''.join(thin(x - 60, y - 24 + k * 16, x + 60, y - 24 + k * 16, '#fff', 3) for k in range(4))
def o_paper(x, y, w=110, h=140, lines=4): return rect(x - w / 2, y - h / 2, w, h, '#fff', 3) + ''.join(thin(x - w / 2 + 14, y - h / 2 + 24 + k * 20, x + w / 2 - 14, y - h / 2 + 24 + k * 20, '#9bb', 2) for k in range(lines))
def o_pencil(x, y, rot=-20, L=150): return f'<g transform="rotate({rot} {x} {y})"><rect class="o" x="{x-L/2}" y="{y-9}" width="{L-24}" height="18" fill="#f6c744"/><polygon class="o" points="{x+L/2-24},{y-9} {x+L/2},{y} {x+L/2-24},{y+9}" fill="#f0d0a0"/><rect class="o" x="{x-L/2-10}" y="{y-9}" width="14" height="18" fill="#f4a6b8"/></g>'
def o_notebook(x, y, w=130, h=170): return rect(x - w / 2, y - h / 2, w, h, '#4aa3df', 6) + rect(x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 28, '#fff', 3) + ''.join(thin(x - w / 2 + 26, y - h / 2 + 40 + k * 20, x + w / 2 - 26, y - h / 2 + 40 + k * 20, '#9bb', 2) for k in range(5))
def o_phone(x, y): return rect(x - 40, y - 75, 80, 150, '#2a2f45', 14) + rect(x - 32, y - 58, 64, 110, '#8fd0f0', 4) + circ(x, y + 64, 6, '#8f8f98')
def o_clock(x, y, r=55): return circ(x, y, r, '#fff') + ''.join(thin(*pol(x, y, r - 10, d), *pol(x, y, r - 2, d), INK, 3) for d in range(0, 360, 30)) + thin(x, y, *pol(x, y, r - 18, 40), INK, 5) + thin(x, y, *pol(x, y, r - 8, 200), RED, 3)
def o_dough(x, y, f='#f1dcae'): return el(x, y, 46, 40, f) + el(x - 12, y - 12, 14, 9, '#fff6e0')
def o_plate(x, y, r=80): return circ(x, y, r, STEEL) + circ(x, y, r - 18, '#dfe3ea')
def o_stick(x, y, rot=-10): return f'<rect class="o" x="{x-60}" y="{y-9}" width="120" height="18" rx="9" fill="#e8c98a" transform="rotate({rot} {x} {y})"/>'
def o_glass(x, y, h=100, fill=None):
    return f'<path class="o" d="M{x-35},{y-h/2} L{x+35},{y-h/2} L{x+28},{y+h/2} L{x-28},{y+h/2}Z" fill="#e8f6fc"/>' + (f'<path d="M{x-32},{y} L{x+32},{y} L{x+28},{y+h/2-2} L{x-28},{y+h/2-2}Z" fill="{fill}"/>' if fill else '')
def o_ruler(x, y, L=220): return rect(x - L / 2, y - 18, L, 36, '#f6d17a', 3) + ''.join(thin(x - L / 2 + 10 + k * 10, y - 18, x - L / 2 + 10 + k * 10, y - (4 if k % 5 else 10), INK, 2) for k in range((L - 20) // 10 + 1))
def o_string(x, y): return path(f'M{x-70},{y} C{x-30},{y-40} {x+10},{y+40} {x+70},{y-10}', 'none', 5, '#c4562a')
def o_potato(x, y): return el(x, y, 60, 42, '#c9a15a', -15) + dot(x - 15, y - 8, 3, '#8a6a30') + dot(x + 20, y + 8, 3, '#8a6a30')
def o_card(x, y, c='#fff', rot=0): return f'<rect class="o" x="{x-45}" y="{y-60}" width="90" height="120" rx="6" fill="{c}" transform="rotate({rot} {x} {y})"/>'
def o_bowl(x, y, f='#f6f1e0'): return f'<path class="o" d="M{x-70},{y-30} L{x+70},{y-30} Q{x+60},{y+40} {x},{y+40} Q{x-60},{y+40} {x-70},{y-30}Z" fill="{f}"/>'
def o_ice(x, y): return rect(x - 80, y - 45, 160, 90, '#8fd0f0', 6) + ''.join(rect(x - 68 + c * 40, y - 32 + r * 40, 30, 30, '#e8f6fc', 4) for r in range(2) for c in range(4))
def o_nut(x, y): return el(x, y, 20, 13, '#c9a15a', 20) + thin(x - 6, y - 4, x + 6, y + 4, '#8a6a30', 2)
def o_peg(x, y, rot=0): return f'<g transform="rotate({rot} {x} {y})"><rect class="o" x="{x-8}" y="{y-35}" width="16" height="70" rx="4" fill="#e8c98a"/><line x1="{x}" y1="{y-30}" x2="{x}" y2="{y+10}" stroke="#1f2440" stroke-width="3"/></g>'
def o_sock(x, y): return '<path class="o" d="M%d,%d L%d,%d L%d,%d Q%d,%d %d,%d L%d,%d Z" fill="#f4a6b8"/>' % (x - 20, y - 60, x + 20, y - 60, x + 20, y + 10, x + 70, y + 20, x + 60, y + 60, x - 10, y + 60) + rect(x - 20, y - 60, 40, 16, '#fff', 2)
def o_button(x, y, c): return circ(x, y, 14, c) + dot(x - 4, y - 3, 2.5) + dot(x + 4, y + 3, 2.5)
def o_pen(x, y, rot=-20): return o_pencil(x, y, rot, 130).replace('#f6c744', '#2a2f45')
def o_cloth(x, y, c=RED): return path(f'M{x-60},{y-40} Q{x},{y-60} {x+60},{y-40} L{x+50},{y+40} Q{x},{y+60} {x-50},{y+40}Z', c)
def o_bottle(x, y): return rect(x - 22, y - 20, 44, 80, '#fff', 8) + rect(x - 10, y - 50, 20, 34, '#fff', 4) + rect(x - 22, y + 4, 44, 30, '#d9c85a', 2)
def o_pot(x, y): return rect(x - 55, y - 10, 110, 60, '#6b6b75', 8) + thin(x - 75, y + 4, x - 55, y + 4, INK, 6) + thin(x + 55, y + 4, x + 75, y + 4, INK, 6)
def o_grater(x, y): return '<path class="o" d="M%d,%d L%d,%d L%d,%d L%d,%d Z" fill="%s"/>' % (x - 30, y + 60, x - 20, y - 60, x + 20, y - 60, x + 30, y + 60, STEEL) + ''.join(dot(x - 12 + (k % 3) * 12, y - 36 + (k // 3) * 24, 3) for k in range(9))
def flat(uid, key, ttl, items): put(uid, key, title(ttl) + ''.join(items))

flat(CD5, 'flow.e2', 'The Shuffle Test', [o_coin(120, 240, 40, '#d9b44a', '1'), o_coin(230, 240, 40, '#d9b44a', '1'), o_coin(340, 240, 40, '#d9b44a', '1'), o_coin(470, 240, 40, '#c9ced8', '5'), lab(230, 320, 'three of one kind'), lab(455, 320, 'a fourth, different'),
    o_tumbler(660, 250), lab(660, 340, 'steel tumbler'), o_towel(150, 460), lab(150, 530, 'folded towel'), o_paper(390, 470, 110, 130), o_pencil(500, 470, -30), lab(430, 560, 'paper and pencil')])
flat(CD5, 'flow.a1', 'Paddle to Hand', [o_dough(160, 250), o_dough(280, 250, '#f4d99a'), lab(220, 330, 'two balls of dough'), o_stick(520, 250, -12), lab(520, 300, 'blunt stick or butter knife'), o_plate(400, 450, 90), lab(400, 575, 'steel plate')])
flat(E5, 'flow.p1', 'The Family Verdict', [o_notebook(160, 290), o_pen(300, 330, -50), lab(190, 430, 'notebook and pen'), o_phone(450, 290), lab(450, 400, 'phone'), o_paper(650, 290, 140, 190, 5), lab(650, 410, 'chart paper')])
flat(E5, 'flow.c2', 'The Mistake-Proof Message', [rect(60, 150, 400, 70, '#fff', 4) + T(260, 197, 'AUGGCAUUCGAAGCUUACGGAUCC', 's'), lab(260, 250, 'the message to copy'), ''.join(rect(90 + k * 110, 300, 90, 50, '#fff', 3) for k in range(4)), lab(260, 380, 'paper slips'), o_pencil(150, 450, -15), o_clock(430, 470, 70), lab(430, 560, 'clock with seconds hand'), o_notebook(650, 330, 120, 150), lab(650, 440, 'book or card')])
flat(I5, 'flow.e2', 'The Fizzing Potato', [o_bottle(100, 220), lab(100, 300, 'peroxide'), o_potato(230, 230), lab(230, 300, 'raw potato'), ''.join(o_glass(370 + k * 80, 230, 90) for k in range(3)), lab(450, 300, 'three same glasses'), o_pot(710, 230), lab(710, 300, 'small pan'),
    o_grater(100, 440), lab(100, 530, 'grater'), o_ruler(300, 430, 240), lab(300, 480, 'ruler in millimetres'), o_clock(560, 440, 60), lab(560, 530, 'clock with seconds hand')])
flat('sci.animal-behaviour.animal-communication.L4', 'flow.a2', 'Three Strings', [o_string(150, 200), o_string(150, 300), o_string(150, 400), lab(150, 480, 'thin string'), o_pencil(350, 300, -20), lab(350, 350, 'pencil'),
    ''.join(rect(480 + k * 120, 230, 70, 20, '#c9a15a', 3) + rect(486 + k * 120, 250, 8, 70, '#c9a15a', 2) + rect(536 + k * 120, 250, 8, 70, '#c9a15a', 2) + rect(480 + k * 120, 200, 8, 50, '#c9a15a', 2) for k in range(2)), lab(600, 370, 'chairs')])
flat('sci.animal-behaviour.animal-communication.L4', 'flow.p1', 'Our Family Signal Code', [o_notebook(180, 300), lab(180, 420, 'notebook page'), o_cloth(420, 280, YEL), lab(420, 370, 'bright cloth'), o_pencil(620, 300, -30), lab(620, 350, 'pencil')])
BIRD = 'sci.animal-behaviour.born-knowing.L4'
flat(BIRD, 'flow.e1', 'The Cold Face Test', [o_bowl(140, 240), lab(140, 310, 'wide bowl'), o_ice(330, 240), lab(330, 310, 'tray of ice cubes'), o_towel(560, 240), lab(560, 310, 'towel'),
    o_clock(140, 450, 55), lab(140, 540, 'timer with seconds'), o_paper(330, 450, 110, 130), o_pencil(430, 470, -30), lab(350, 550, 'notebook page, pencil')])
flat(BIRD, 'flow.e2', 'The Big Eyes Test', [''.join(o_card(110 + k * 90, 230, ['#fff', '#fff6e0', '#e8f6fc'][k]).replace('x="%d"' % (110 + k * 90 - 45), 'x="%d"' % (110 + k * 90 - 45)) for k in range(3)), lab(200, 320, 'cards, same size'),
    o_tumbler(500, 230, 100, 110), lab(500, 320, 'tumbler, 7 cm across'), o_coin(680, 230, 40, '#c9ced8', '1'), lab(680, 300, '1-rupee coin'), o_ruler(260, 460, 300), lab(260, 510, 'ruler'), o_pencil(560, 450, -20), lab(560, 500, 'pencil')])
flat(BIRD, 'flow.p1', 'The Yawn Spread', [o_notebook(200, 290), lab(200, 410, 'notebook page'), o_clock(450, 290, 65), lab(450, 380, 'clock or phone timer'), ])
flat('sci.animal-behaviour.migration.L4', 'flow.c1', 'Save the Stopover', [o_paper(160, 280, 140, 190, 5), lab(160, 400, 'paper'), o_pencil(330, 240, -30), o_pen(330, 320, -30), lab(330, 380, 'pencils or pens'), o_ruler(540, 220, 260), lab(540, 265, 'ruler'),
    o_button(450, 380, RED), o_button(510, 400, BLUE), o_button(570, 370, GREEN), o_button(630, 400, YEL), lab(540, 450, 'a few buttons')])
flat(BIRD, 'flow.c1', 'The Crane Puppet', [o_sock(110, 230), lab(110, 330, 'long sock'), rect(230, 190, 100, 80, '#e8c98a', 4), lab(280, 300, 'stiff paper'), o_peg(400, 230), o_peg(450, 230, 20), lab(425, 300, 'two pegs'),
    o_cloth(600, 230, '#e8e0f0'), lab(600, 300, 'bedsheet or dupatta'), ''.join(o_nut(130 + k * 36, 440) for k in range(5)) + ''.join(o_nut(130 + k * 36, 470) for k in range(5)), lab(220, 515, '10 groundnuts'),
    thin(400, 440, 470, 430, '#c4562a', 8), lab(430, 480, 'rubber band, tape'), thin(580, 460, 650, 430, RED, 8), lab(620, 500, 'red pen or cloth')])

# ---- edge of life ----
def hexa(cx, cy, r, f, rot=0): return poly([(cx + r * math.cos(math.radians(rot + 60 * k)), cy + r * math.sin(math.radians(rot + 60 * k))) for k in range(6)], f)
def capsid(cx, cy, r, f='#8fd0f0', blocks=True):
    b = hexa(cx, cy, r, f, 30)
    if blocks:
        for k in range(6):
            a = math.radians(30 + 60 * k); b += thin(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a), INK, 2)
        for k in range(6):
            a = math.radians(60 * k); b += thin(cx + r * .5 * math.cos(math.radians(30 + 60 * k)) , cy + r * .5 * math.sin(math.radians(30 + 60 * k)), cx + r * .5 * math.cos(math.radians(30 + 60 * (k + 1))), cy + r * .5 * math.sin(math.radians(30 + 60 * (k + 1))), INK, 2)
    return b
def coil(cx, cy, r, col=RED, w=6):
    pts = [(cx + (r * (1 - t / 100)) * math.cos(t / 6), cy + (r * (1 - t / 100)) * math.sin(t / 6)) for t in range(0, 90, 2)]
    return wl(pts, col, w)

b = title('A virus particle') + capsid(400, 300, 190) + circ(400, 300, 120, '#fff6e0') + coil(400, 300, 100)
b += T(400, 560, 'protein coat: many identical pieces', 's') + T(400, 305, 'genome', 's') + thin(560, 160, 520, 190, INK, 3) + T(590, 150, 'protein coat', 's', 'start')
put(E5, 'term.0', b.replace(T(400, 560, 'protein coat: many identical pieces', 's'), ''))

b = bg('#e8f6fc') + title('A virion in a water drop') + circ(400, 310, 190, 'none') + f'<circle cx="400" cy="310" r="190" fill="#bfe3f5" stroke="#1f2440" stroke-width="5" opacity=".9"/>'
b += capsid(400, 310, 44, '#f4a6b8') + coil(400, 310, 22, RED, 4) + ''.join(dot(x, y, 5, '#8fb4c8') for x, y in ((640, 230), (670, 260), (655, 300), (690, 215), (700, 320)))
b += T(400, 400, 'virion', 's') + T(400, 565, 'drop of water', 's') + T(670, 190, 'cough spray', 's')
put(E5, 'term.1', b)

b = title('DNA and RNA')
b += wl([(210 + 60 * math.sin(y / 38), y) for y in range(130, 480, 4)], INK, 6) + wl([(210 - 60 * math.sin(y / 38), y) for y in range(130, 480, 4)], INK, 6)
for k, y in enumerate(range(140, 480, 26)):
    x1, x2 = 210 + 60 * math.sin(y / 38), 210 - 60 * math.sin(y / 38); c = [RED, BLUE, GREEN, YEL][k % 4]
    b += thin(x1, y, x2, y, c, 8)
b += T(210, 540, 'DNA', 't')
b += wl([(560 + 40 * math.sin(y / 30), y) for y in range(130, 480, 4)], GREY, 5)
for k, y in enumerate(range(140, 480, 30)): b += circ(560 + 40 * math.sin(y / 30), y, 13, [RED, BLUE, GREEN, YEL][(k * 3 + 1) % 4])
b += T(560, 540, 'RNA', 't')
put(E5, 'term.3', b)

b = title('A chain folds into a protein')
cols = [RED, BLUE, GREEN, YEL, ORG, '#b68ad4']
b += wl([(60 + i * 38, 200) for i in range(9)], INK, 3)
for i in range(9): b += circ(60 + i * 38, 200, 14, cols[i % 6])
pts2 = [(120, 340), (170, 310), (230, 340), (280, 310), (330, 340), (380, 310), (430, 340), (470, 310)]
b += wl(pts2, INK, 3) + ''.join(circ(x, y, 14, cols[i % 6]) for i, (x, y) in enumerate(pts2))
fold = [(560, 420), (610, 400), (650, 430), (620, 470), (570, 480), (540, 450), (580, 440), (610, 440)]
b += wl(fold, INK, 3) + ''.join(circ(x, y, 22, cols[i % 6]) for i, (x, y) in enumerate(fold))
b += arrow(480, 380, 520, 420)
b += T(150, 140, 'chain of amino acids', 's', 'start') + T(300, 395, 'folding', 's') + T(580, 540, 'protein', 't')
put(E5, 'term.4', b)

b = bg('#e8f6fc') + title('An enveloped virus')
b += circ(400, 310, 200, '#f4a6b8').replace('class="o"', 'class="o" opacity=".95"') + circ(400, 310, 160, '#fff6e0')
b += f'<path d="M400,310 L{400+200},{310}" stroke="none"/>'
b += capsid(400, 310, 110, '#8fd0f0') + coil(400, 310, 55, RED, 4)
for d in range(0, 360, 20):
    x1, y1 = pol(400, 310, 200, d); x2, y2 = pol(400, 310, 238, d)
    b += thin(x1, y1, x2, y2, INK, 4) + f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="8" fill="#e8593b" stroke="#1f2440" stroke-width="3"/>'
b += T(130, 560, 'envelope', 's') + T(670, 560, 'spike', 's') + thin(170, 545, 240, 470, INK, 2) + thin(640, 545, 612, 490, INK, 2)
put(E5, 'term.6', b.replace(circ(400, 310, 200, '#f4a6b8').replace('class="o"', 'class="o" opacity=".95"'), circ(400, 310, 195, '#f4a6b8')))

b = title('One letter changed')
L1 = 'AUGGCAUUCGAAGC'; L2 = 'AUGGCAUACGAAGC'
for row, (txt, y) in enumerate(((L1, 230), (L2, 380))):
    for k, ch in enumerate(txt):
        x = 90 + k * 46; c = {'A': RED, 'U': BLUE, 'G': GREEN, 'C': YEL}[ch]
        b += rect(x - 19, y - 24, 38, 48, c, 6) + T(x, y + 8, ch, 't')
x7 = 90 + 7 * 46
b += f'<rect x="{x7-25}" y="{205}" width="50" height="{380-205+49}" rx="12" fill="none" stroke="#1f2440" stroke-width="5" stroke-dasharray="9 7"/>' + arrow(x7, 540, x7, 480) + T(x7, 575, 'one letter changed', 's')
put(E5, 'term.10', b)

b = title('A change becomes common')
for r in range(5):
    n = [1, 3, 6, 9, 11][r]
    for k in range(12): b += circ(110 + k * 52, 130 + r * 85, 20, RED if k < n else '#8fd0f0')
b += T(400, 570, 'becomes common', 's')
put(E5, 'term.11', b)

b = title('A phage on a bacterium')
b += rod(400, 470, 560, 150, '#7ab648') + ''.join(dot(180 + k * 120, 480 + (k % 2) * 20, 5, '#4f7a2a') for k in range(5))
b += poly([(350, 250), (450, 250), (475, 300), (450, 350), (350, 350), (325, 300)], '#8fd0f0') + rect(385, 350, 30, 70, '#c9ced8', 2)
b += ''.join(thin(400, 412, 400 + dx, 398 + 12 * abs(dx) // 10, INK, 4) for dx in (-50, -30, 30, 50))
b += coil(400, 300, 28, RED, 4)
b += T(190, 300, 'phage', 't') + thin(250, 300, 322, 300, INK, 2) + T(400, 580, 'bacterium', 't')
put(E5, 'term.14', b)

b = title('Giant virus, flu virus, bacterium')
b += hexa(210, 310, 130, '#f6d17a', 30) + ''.join(thin(210 + 130 * math.cos(math.radians(a)), 310 + 130 * math.sin(math.radians(a)), 210 + 160 * math.cos(math.radians(a)), 310 + 160 * math.sin(math.radians(a)), INK, 2) for a in range(0, 360, 15))
b += circ(430, 330, 36, '#8fd0f0') + rod(640, 330, 250, 110, '#7ab648', 0)
b += T(210, 520, 'giant virus', 's') + T(430, 520, 'flu virus', 's') + T(640, 520, 'bacterium', 's') + T(400, 575, 'a giant virus is as big as a small bacterium', 's')
put(E5, 'term.15', b)

b = title('A viroid beside a virus')
b += capsid(520, 320, 170, '#8fd0f0') + circ(520, 320, 100, '#fff6e0') + coil(520, 320, 75, RED, 5)
b += '<ellipse class="o n" cx="150" cy="320" rx="34" ry="26" style="stroke:#e8593b;stroke-width:7"/>'
b += T(150, 400, 'viroid', 't') + T(520, 560, 'virus', 't') + T(150, 270, 'no coat', 's')
put(E5, 'term.16', b)

b = title('Virus particle, three views')
for x, txt in ((150, 'a chemical'), (400, 'alive in a cell'), (650, 'no sharp edge')):
    b += f'<path class="o" d="M{x-100},110 h200 a20,20 0 0 1 20,20 v70 a20,20 0 0 1 -20,20 h-90 l-30,35 l-10,-35 h-70 a20,20 0 0 1 -20,-20 v-70 a20,20 0 0 1 20,-20z" fill="#fff"/>' + T(x, 168, txt, 's')
b += capsid(400, 400, 110, '#8fd0f0') + coil(400, 400, 50, RED, 4)
put(E5, 'expl.5', b)

# ---- inside a cell ----
b = title('A bacterium has no nucleus')
b += rod(400, 310, 600, 280, '#c9e8a8') + rod(400, 310, 560, 240, '#fbe9b8')
b += wl([(300 + 90 * math.cos(t / 20) * (1 + .15 * math.sin(t / 3)), 310 + 60 * math.sin(t / 20) * (1 + .15 * math.sin(t / 3))) for t in range(0, 129, 2)], RED, 6)
for x, y in ((180, 230), (200, 380), (520, 250), (560, 350), (490, 400), (230, 290), (640, 300), (430, 240)): b += dot(x, y, 7, '#6b4a2a')
b += T(300, 470, 'DNA loop', 's') + T(560, 160, 'cell wall', 's') + T(400, 575, 'no nucleus', 't') + T(560, 440, 'ribosomes', 's')
put(I5, 'term.2', b)

b = bg('#e8f6fc') + title('Diffusion')
for x, st in ((60, 0), (300, 1), (540, 2)):
    b += f'<path class="o" d="M{x},170 L{x+190},170 L{x+170},450 L{x+20},450Z" fill="#dff1fb"/>'
    if st == 0: b += circ(x + 95, 330, 14, '#6b2a8a')
    if st == 1:
        for dx, dy in ((0, 0), (-25, 30), (30, 20), (-12, -35), (22, -28), (-40, -5), (45, 40), (5, 50)): b += dot(x + 95 + dx, 340 + dy, 8, '#8a4fb0')
    if st == 2:
        for k in range(24): b += dot(x + 40 + (k * 37) % 110, 220 + (k * 61) % 210, 7, '#b68ad4')
b += T(155, 500, 'drop', 's') + T(395, 500, 'spreading', 's') + T(635, 500, 'even', 's') + arrow(250, 300, 290, 300) + arrow(490, 300, 530, 300)
put(I5, 'term.1', b)

b = title('Rough ER and smooth ER')
b += circ(190, 300, 90, '#b68ad4') + T(190, 306, 'nucleus', 's')
for k in range(5):
    y = 200 + k * 40
for k in range(4):
    y = 190 + k * 50; b += f'<path d="M270,{y} Q330,{y-30} 400,{y} T 480,{y}" fill="none" stroke="#1f2440" stroke-width="28" stroke-linecap="round"/><path d="M270,{y} Q330,{y-30} 400,{y} T 480,{y}" fill="none" stroke="#f4b6c6" stroke-width="20" stroke-linecap="round"/>'
    for x in range(285, 470, 28): b += dot(x, y - 18 + 12 * math.sin(x / 40), 4, '#6b2a8a')
for k in range(3):
    y = 230 + k * 70; b += f'<path d="M520,{y} Q600,{y-40} 680,{y} T 760,{y}" fill="none" stroke="#1f2440" stroke-width="22" stroke-linecap="round"/><path d="M520,{y} Q600,{y-40} 680,{y} T 760,{y}" fill="none" stroke="#fbd3dd" stroke-width="14" stroke-linecap="round"/>'
b += T(375, 440, 'rough ER', 's') + T(375, 465, '(dotted)', 's') + T(640, 440, 'smooth ER', 's')
put(I5, 'term.4', b)

b = title('Golgi body')
for k in range(5):
    y = 200 + k * 50
    b += f'<path class="o" d="M230,{y} Q400,{y-50} 570,{y} Q400,{y-20} 230,{y}Z" fill="#f6c744"/>'
for x, y in ((150, 330), (170, 290), (130, 260)): b += circ(x, y, 14, '#f4b6c6')
for x, y in ((650, 200), (670, 250), (640, 290)): b += circ(x, y, 14, '#f4b6c6')
b += arrow(100, 430, 190, 380).replace('class="o"', 'class="o" style="stroke-width:3"') + arrow(610, 330, 660, 400).replace('class="o"', 'class="o" style="stroke-width:3"') + T(130, 470, 'bubbles in', 's') + T(670, 450, 'bubbles out', 's') + T(400, 540, 'Golgi body', 't')
put(I5, 'term.5', b)

b = title('A vesicle empties outside the cell')
for k, (x, nm) in enumerate(((140, 'approach'), (400, 'join'), (660, 'empty'))):
    b += rect(x - 110, 340, 220, 120, '#fbd3dd', 14).replace('class="o"', 'class="o" style="stroke-width:5"') + rect(x - 110, 300, 220, 50, '#e8f6fc', 0).replace('class="o"', 'class="o" style="stroke:none"') + thin(x - 110, 340, x + 110, 340, INK, 5)
    if k == 0: b += circ(x, 395, 36, '#f6d17a') + ''.join(dot(x - 14 + i * 14, 392 + (i % 2) * 8, 5, '#c4562a') for i in range(3))
    if k == 1: b += circ(x, 360, 34, '#f6d17a') + ''.join(dot(x - 14 + i * 14, 360, 5, '#c4562a') for i in range(3))
    if k == 2: b += f'<path d="M{x-30},340 A30,30 0 0 0 {x+30},340" fill="#f6d17a" stroke="#1f2440" stroke-width="4"/>' + ''.join(dot(x - 24 + i * 24, 280 - (i % 2) * 28, 6, '#c4562a') for i in range(3)) 
    b += T(x, 510, nm, 's')
b += T(400, 150, 'outside the cell', 's') + T(140, 440, 'inside', 's')
put(I5, 'term.8', b)

b = title('Fibres and tubes inside a cell')
b += el(400, 320, 330, 220, '#fbd3dd') + circ(400, 320, 70, '#b68ad4')
for k in range(14):
    x, y = pol(400, 320, 75, k * 26); x2, y2 = pol(400, 320, 205, k * 26 + 10)
    b += thin(x, y, x2 * .98 + 8, y2 * .98 + 6, '#4a6fa5', 9)
for k in range(30):
    a = k * 12; x, y = pol(400, 320, 140, a); x2, y2 = pol(400, 320, 140 + 50 * ((k * 7) % 3 + 1) / 3, a + 40); b += thin(x, y, x2, y2, '#7ab648', 2)
b += T(120, 560, 'fibres', 's') + T(680, 560, 'tubes', 's') + T(400, 330, 'nucleus', 's')
put(I5, 'term.13', b)

def motor(x, y, s=1, rot=0):
    leg = lambda dx: thin(dx, 0, dx * 1.6, 40, INK, 6)
    return sc(leg(-14) + leg(14) + circ(0, -12, 18, ORG) + circ(0, -34, 10, YEL), x, y, s)
def walker(title_s, lab1, lab2):
    b = '<g transform="translate(0 60)">' + '<rect class="o" x="20" y="340" width="760" height="30" rx="15" fill="#8fd0f0"/>' + ''.join(circ(40 + k * 30, 355, 9, '#bfe3f5') for k in range(25))
    b += motor(300, 240, 1.4).replace('<g ', '<g ', 1) + circ(300, 110, 70, '#f6d17a') + ''.join(dot(300 + dx, 110 + dy, 5, '#c4562a') for dx, dy in ((-20, -10), (10, -20), (22, 14), (-10, 20)))
    b += arrow(400, 250, 560, 250) + '<path class="o" d="M700,200 Q740,330 700,470" fill="none" style="stroke-width:7"/>' + T(450, 230, 'direction', 's', 'start') + T(215, 262, lab1, 's', 'end') + T(385, 115, lab2, 's', 'start')
    b += T(710, 150, 'cell edge', 's', 'middle')
    return title(title_s) + b + '</g>'
put(I5, 'term.16', walker('A motor protein carries a bubble', 'motor protein', 'vesicle'))
put(I5, 'expl.6', walker('Kinesin walks along a tube', 'kinesin', 'vesicle'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

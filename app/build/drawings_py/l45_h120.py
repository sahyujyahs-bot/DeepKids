"""Code-drawn diagrams for Science units: infinity L5, landforms L5, structure of the Earth L5, volcanoes and earthquakes L5,
inside plants L5.
python3 app/build/drawings_py/l45_h120.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, arrow, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, dashed, T, title,
                    sc, pol, sine, wl, drop, sun)

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def tilt(body, x, y, deg): return f'<g transform="translate({x} {y}) rotate({deg})">{body}</g>'
def bean(x, y, r=0): return el(x, y, 11, 7, '#b5651d', r)
DARK, SAND, LEAF, WOOD, PALE = '#3b2a1a', '#e6c98a', '#5fae4a', '#c68a4e', '#f6e7c1'

# ---------------- infinity ----------------
U = 'sci.nothing-and-forever.infinity.L5'
put(U, 'term.0', title('Counting the rice') + path('M250,230 Q150,300 180,470 Q260,540 380,500 Q410,330 330,230Z', '#e8d4a6') + path('M240,235 Q290,200 340,235 Q290,260 240,235Z', '#c9a96a')
    + T(285, 400, 'rice', 't') + ''.join(el(470 + 55 * k, 340, 20, 11, '#fffdf5', 20) + T(470 + 55 * k, 395, str(k + 1), 's') for k in range(5)) + T(590, 450, 'stop: there are 5', 's'))
put(U, 'term.1', title('Beads that never run out') + thin(0, 300, 800, 300, INK, 5) + ''.join(circ(60 + 95 * k, 300, 32, c) + T(60 + 95 * k, 310, str(k + 1), 's') for k, c in enumerate((RED, ORG, YEL, GREEN, SKY, '#c6a8e8', PINK, RED)))
    + T(700, 420, '...', 't') + T(400, 520, 'no last bead', 's'))
put(U, 'term.2', title('A set') + circ(300, 260, 34, RED) + rect(380, 230, 56, 56, YEL, 6) + poly([(300, 340), (270, 400), (330, 400)], GREEN) + el(430, 370, 36, 22, '#bfa6e8') + '<ellipse cx="365" cy="320" rx="190" ry="130" fill="none" stroke="#1f2440" stroke-width="5" stroke-dasharray="12 9"/>' + T(365, 500, 'four things, one loop', 's'))
put(U, 'term.6', title('A number that never stops') + T(400, 280, '0.3333...', 't').replace('class="t"', 'class="t" style="font-size:110px"') + arrow(520, 340, 740, 340) + T(630, 385, 'never ends', 's'))
grid = ('13729', '40583', '97316', '25849', '66012')
put(U, 'term.7', title('The slanting line') + ''.join(rect(180 + 90 * c, 90 + 90 * r, 90, 90, ORG if r == c else '#fff', 4) + T(225 + 90 * c, 150 + 90 * r, ch, 't') for r, row in enumerate(grid) for c, ch in enumerate(row))
    + T(400, 570, 'the shaded digits run down the diagonal', 's'))
put(U, 'term.10', title('Cutting a strip again and again') + ''.join(rect(60 + k * 680 / n, 120 + 150 * i, 680 / n, 110, c, 3) for i, (n, c) in enumerate(((2, SKY), (4, GREEN), (8, YEL))) for k in range(n))
    + T(400, 108, 'halves', 's') + T(400, 258, 'quarters', 's') + T(400, 408, 'eighths', 's'))
put(U, 'term.12', title('Narrower and narrower') + poly([(120, 120), (680, 120), (420, 440), (380, 440)], '#cfe3f0') + poly([(150, 120), (650, 120), (590, 170), (210, 170)], '#9fc7e0') + T(400, 520, '?', 't').replace('class="t"', 'class="t" style="font-size:90px"')
    + T(400, 245, 'the question gets sharper', 's'))
put(U, 'term.13', title('Dark centre, bright ring') + circ(400, 310, 150, '#ffd84a') + circ(400, 310, 120, '#f28c28') + circ(400, 310, 85, '#111') + T(400, 316, 'dark', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(400, 520, 'a bright ring of light around it', 's'))
put(U, 'term.15', title('Picking some from the whole') + path('M200,430 Q400,560 600,430Z', BROWN) + circ(310, 410, 38, RED) + circ(400, 400, 38, YEL) + circ(490, 410, 38, GREEN)
    + circ(300, 190, 38, RED) + circ(500, 190, 38, GREEN) + arrow(310, 360, 302, 235) + arrow(490, 360, 498, 235) + T(400, 190, 'picked out', 's') + T(400, 580, 'a few from the bowl', 's'))
put(U, 'term.17', title('Two sizes of infinity') + ''.join(circ(x, y, r, '#e8f0f5') for x, y, r in ((130, 300, 40), (180, 285, 50), (235, 305, 40), (500, 290, 70), (580, 260, 85), (660, 300, 70), (570, 330, 70)))
    + T(180, 400, 'small infinity', 's') + T(580, 440, 'bigger infinity', 's') + T(380, 300, '?', 't') + T(380, 540, 'is anything in the gap?', 's'))
put(U, 'term.18', title('Dividing by zero') + rect(250, 80, 300, 460, '#2f3548', 24) + rect(280, 110, 240, 90, '#cfe8cf', 8) + T(400, 165, 'Error', 't') + ''.join(circ(310 + 90 * c, 270 + 70 * r, 26, '#e8e8ee') + T(310 + 90 * c, 280 + 70 * r, '0123456789'[(r * 3 + c + 1) % 10], 's') for r in range(3) for c in range(3)))
put(U, 'expl.1', title('Infinity is not a point on the line') + thin(60, 350, 700, 350, INK, 5) + poly([(740, 350), (695, 325), (695, 375)], INK) + ''.join(thin(100 + k * 100, 335, 100 + k * 100, 365) + T(100 + k * 100, 400, str(k + 1), 's') for k in range(6))
    + T(660, 220, '8', 't').replace('class="t"', 'class="t" transform="rotate(90 660 210)" style="font-size:70px"') + thin(620, 160, 700, 270, RED, 8) + thin(700, 160, 620, 270, RED, 8) + T(400, 520, 'it never lands on the line', 's'))
put(U, 'expl.5', title('Pairing up two rows') + ''.join(circ(150 + 100 * k, 150, 30, SKY) + T(150 + 100 * k, 160, str(k + 1), 's') + circ(150 + 100 * k, 420, 30, YEL) + T(150 + 100 * k, 430, str(2 * k + 2), 's') + thin(150 + 100 * k, 182, 150 + 100 * k, 388, INK, 3) for k in range(5))
    + T(720, 160, '...', 't') + T(720, 430, '...', 't') + T(400, 560, 'every number has a partner', 's'))
put(U, 'expl.6', title('One extra bead, still level') + thin(400, 250, 400, 500, INK, 8) + rect(300, 500, 200, 28, BROWN, 6) + thin(150, 250, 650, 250, INK, 8) + circ(400, 250, 14, RED)
    + thin(150, 250, 150, 320, INK, 3) + thin(650, 250, 650, 320, INK, 3) + rect(60, 320, 180, 20, STEEL, 6) + rect(560, 320, 180, 20, STEEL, 6)
    + ''.join(circ(80 + 28 * k, 296, 12, RED) for k in range(6)) + ''.join(circ(580 + 28 * k, 296, 12, RED) for k in range(6)) + circ(748, 296, 12, YEL) + T(150, 120, '...', 't') + T(650, 120, '...', 't') + T(400, 580, 'both rows never end', 's'))
put(U, 'expl.8', title('Endless decimals between 0 and 1') + rect(60, 250, 680, 60, '#fff', 4) + ''.join(thin(60 + 68 * k, 250, 60 + 68 * k, 290 if k % 5 else 310) for k in range(11)) + T(60, 345, '0', 's') + T(740, 345, '1', 's')
    + ''.join(circ(x, 250, 12, c) + thin(x, 238, x, ye, INK, 2) + T(x, ye - 8, lab, 's') for x, ye, c, lab in ((228, 190, RED, '0.333...'), (400, 130, GREEN, '0.5000...'), (590, 190, BLUE, '0.707...'))))
put(U, 'expl.12', title('Is anything between the shelves?') + rect(120, 130, 560, 20, BROWN, 4) + rect(120, 380, 560, 20, BROWN, 4) + ''.join(rect(160 + 60 * k, 70, 40, 60, c, 4) for k, c in enumerate((RED, ORG, YEL, GREEN, SKY, PINK, '#c6a8e8')))
    + T(400, 210, 'decimals', 't') + ''.join(circ(160 + 40 * k, 345, 16, c) + T(160 + 40 * k, 352, str(k + 1), 's') for k, c in enumerate((RED, ORG, YEL, GREEN, SKY, PINK, '#c6a8e8', RED, ORG, YEL))) + T(400, 440, 'counting numbers', 't') + T(400, 300, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"'))
put(U, 'expl.15', title('Theory and measurement') + thin(100, 520, 100, 100, INK, 4) + thin(100, 520, 720, 520, INK, 4) + wl([(110 + i, 520 - 3 * math.exp(i / 70) * 7) for i in range(0, 300, 8)] + [(405, 90)], RED, 6)
    + T(130, 140, 'old theory', 's', 'start') + wl([(110 + i, 420 - 60 * math.sin(i / 90)) for i in range(0, 600, 8)], GREEN, 6) + T(560, 330, 'measured', 's'))
put(U, 'expl.17', title('The part we can see') + rect(40, 90, 720, 460, '#e6d9ff', 4, 'stroke-dasharray="14 10"') + circ(400, 320, 120, '#fff') + dot(400, 320, 4) + T(400, 330, 'the part we can see', 's') + T(400, 520, 'the whole sheet goes on past the edges', 's'))
lab5 = (('always', 'one more'), ('finished', 'sets'), ('only what', 'you can build'), ('the', 'whole'), ('set the', 'question aside'))
put(U, 'expl.18', title('Five ways to answer') + ''.join(thin(400, 490, 100 + 150 * k, 190, '#a9794a', 12) + rect(30 + 150 * k, 100, 140, 64, YEL, 6) + thin(100 + 150 * k, 164, 100 + 150 * k, 190, INK, 4) for k in range(5)) + ''.join(T(100 + 150 * k, 128, a, 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(100 + 150 * k, 152, b, 's').replace('class="s"', 'class="s" style="font-size:17px"') for k, (a, b) in enumerate(lab5))
    + rect(340, 490, 120, 80, '#c68a4e', 4) + poly([(330, 490), (400, 440), (470, 490)], RED) + rect(385, 520, 30, 50, '#5a3a1a', 3) + T(400, 595, 'the lodge', 's'))
put(U, 'story.0', title('NO ROOMS') + rect(80, 350, 640, 220, '#a9794a', 8) + rect(80, 330, 640, 30, '#8a5d2e', 6) + circ(260, 310, 26, '#e0b030') + rect(250, 330, 20, 8, INK, 2) + rect(420, 285, 190, 45, '#fff', 4) + thin(430, 300, 600, 300, GREY, 2) + thin(430, 315, 600, 315, GREY, 2)
    + rect(250, 130, 300, 100, '#fffdf5', 10) + T(400, 195, 'NO ROOMS', 't') + thin(330, 230, 330, 330, INK, 4) + thin(470, 230, 470, 330, INK, 4))
put(U, 'setup.e1.0', title('Two bowls of different widths') + rect(60, 400, 680, 40, STEEL, 8) + path('M110,250 L370,250 Q350,400 240,400 Q130,400 110,250Z', '#d8dde6') + path('M470,200 L610,200 Q600,400 540,400 Q480,400 470,200Z', '#d8dde6')
    + ''.join(bean(150 + 40 * (k % 5) + (k // 5) * 10, 240 - 14 * (k // 5), k * 30) for k in range(15)) + ''.join(bean(495 + 22 * (k % 4), 190 - 14 * (k // 4), k * 40) for k in range(8)) + T(240, 480, 'wide bowl', 's') + T(540, 480, 'narrow bowl', 's'))
put(U, 'setup.e1.1', title('One from each, until one is empty') + rect(40, 150, 720, 400, '#e9e3d0', 6) + ''.join(bean(100 + 62 * k, 260, 20) + bean(100 + 62 * k, 320, -20) + thin(100 + 62 * k, 272, 100 + 62 * k, 308, INK, 2) for k in range(9))
    + path('M560,440 Q580,380 690,390 Q700,470 600,480Z', '#d8dde6') + el(640, 435, 38, 26, '#f0f2f6') + T(640, 520, 'empty bowl', 's') + T(300, 440, 'pairs on newspaper', 's'))

# ---------------- landforms ----------------
U = 'sci.planet-earth.landforms.L5'
SEA, SNOW, ROCK, BLACK, RED_SOIL = '#7cc4ee', '#fdfdff', '#9a8f84', '#2c2622', '#b5532e'
def mtn(x, y, w, h, snow=True, f=ROCK):
    b = poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)], f)
    return b + (poly([(x - w * .14, y - h * .72), (x, y - h), (x + w * .14, y - h * .72), (x, y - h * .62)], SNOW) if snow else '')
def sky_sea(y): return rect(-10, y, 820, 620 - y, SEA, 0)
def palm(x, y, s=1):
    b = line([(x, y), (x + 8 * s, y - 40 * s), (x + 4 * s, y - 80 * s)], 6)
    return b + ''.join(path(f'M{x + 4 * s},{y - 80 * s} q{dx * s},{dy * s} {2 * dx * s},{20 * s}', 'none', 4, '#3b7a2c') for dx, dy in ((-40, -30), (40, -30), (-30, -10), (30, -10)))
put(U, 'intro', title('Where does the water go?') + rect(50, 330, 300, 120, SAND, 8) + rect(450, 330, 300, 120, '#8a5d3a', 8) + T(200, 490, 'sand', 's') + T(600, 490, 'packed soil', 's')
    + ''.join(drop(120 + 55 * k, 200, .8) + arrow(120 + 55 * k, 232, 120 + 55 * k, 400) for k in range(4)) + ''.join(drop(480 + 30 * k, 215 + 6 * k, .7) for k in range(3))
    + path('M450,330 Q600,350 750,345 L750,360 Q600,365 450,342Z', BLUE) + arrow(500, 300, 700, 300) + T(600, 270, 'runs along the top', 's') + T(200, 150, 'sinks in', 's'))
pts = [(0, 440), (0, 360), (50, 250), (110, 150), (170, 260), (230, 330), (260, 370), (380, 380), (400, 320), (500, 310), (520, 380), (545, 345), (575, 380), (605, 345), (635, 385), (680, 400), (715, 420), (715, 440)]
put(U, 'expl.0', title('One land, many shapes') + sky_sea(400) + poly(pts, '#d9b66b') + poly([(110, 150), (84, 215), (100, 200), (115, 220), (132, 205), (150, 218), (140, 195)], SNOW) + poly([(0, 440), (800, 440), (800, 600), (0, 600)], '#d9b66b')
    + wl([(262 + i, 376 + 5 * math.sin(i / 14)) for i in range(0, 118, 6)], BLUE, 7) + el(765, 402, 28, 12, '#d9b66b') + poly([(0, 440), (0, 600), (800, 600), (800, 440)], '#f0e0b0')
    + ''.join(T(x, y, lab, 's').replace('class="s"', 'class="s" style="font-size:17px"') for x, y, lab in ((100, 485, 'snow mountain'), (210, 540, 'hills'), (325, 485, 'plain + river'), (445, 540, 'plateau'), (565, 485, 'desert dunes'), (665, 540, 'coast'), (745, 485, 'island'))))
rk = lambda x, y, s=1: sc(poly([(-60, 0), (-45, -50), (0, -70), (50, -50), (65, 0)], '#a39a90'), x, y, s)
put(U, 'expl.1', title('A rock breaks slowly') + rk(130, 380, 1.1) + arrow(240, 340, 290, 340) + rk(400, 380, 1.1) + path('M400,320 L396,350 L404,365 L398,380', 'none', 4)
    + line([(398, 335), (398, 295)], 6) + circ(398, 280, 20, LEAF) + circ(380, 292, 14, LEAF) + arrow(510, 340, 560, 340)
    + sc(poly([(-40, 0), (-35, -35), (0, -45), (30, -30), (35, 0)], '#a39a90'), 620, 380, .9) + sc(poly([(-30, 0), (-25, -25), (10, -30), (25, 0)], '#b3aaa0'), 700, 380, .8) + ''.join(circ(560 + 14 * k, 392 + (k % 2) * 8, 6, '#b3aaa0') for k in range(10)) + rect(530, 410, 240, 20, '#e6c98a', 4)
    + T(130, 480, 'whole', 's') + T(400, 480, 'cracked', 's') + T(650, 480, 'boulders, gravel, sand', 's'))
put(U, 'expl.8', title('Passes: gaps in the range') + poly([(0, 440), (0, 330), (70, 200), (140, 330), (200, 300), (230, 360), (290, 200), (370, 310), (400, 350), (450, 330), (520, 170), (590, 320), (630, 360), (700, 330), (760, 220), (800, 300), (800, 440)], ROCK)
    + poly([(70, 200), (40, 260), (100, 260)], SNOW) + poly([(290, 200), (255, 270), (325, 270)], SNOW) + poly([(520, 170), (480, 250), (560, 250)], SNOW) + poly([(760, 220), (730, 270), (790, 270)], SNOW)
    + rect(-10, 440, 820, 170, '#b9d98a', 0) + path('M230,440 Q180,420 240,400 Q290,385 235,368', 'none', 9, '#c9a96a')
    + ''.join(T(x, y, lab, 's') for x, y, lab in ((232, 480, 'pass with a road'), (630, 480, 'pass closed by snow'))) + poly([(600, 352), (630, 345), (660, 352), (650, 362), (610, 362)], SNOW) + T(400, 560, 'low points where people cross', 's'))
steps = ''.join(rect(90 + 60 * k, 520 - 70 * (k + 1), 560 - 60 * k, 70, '#3b3f4a' if k % 2 else '#4a4e5a', 0, 'stroke-width="3"') for k in range(5))
put(U, 'expl.13', title('Lava flows pile into steps') + steps + rect(40, 520, 720, 80, '#8a6a4a', 0) + path('M690,520 L700,420 L720,380 L730,520Z', '#f28c28') + path('M700,520 L706,440 L716,410 L722,520Z', '#ffd84a')
    + T(330, 565, 'each step is one lava flow', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + T(720, 330, 'lava from', 's') + T(720, 355, 'a crack', 's'), SKY)
crk = lambda x0: ''.join(f'<path d="M{x0 + a},{y0} l{b},30 l-{b // 2},35 l{b},40" fill="none" stroke="#a9794a" stroke-width="4"/>' for a, y0, b in ((50, 320, 14), (130, 330, -12), (210, 320, 16)))
plant = lambda x, y: thin(x, y, x, y - 70, '#3b7a2c', 6) + ''.join(el(x + dx, y - 50 + dy, 16, 8, LEAF, r) for dx, dy, r in ((-16, 0, -20), (16, -12, 20))) + ''.join(circ(x + dx, y - 80, 9, '#fff') for dx in (-8, 8))
put(U, 'expl.14', title('Black soil: dry and wet') + rect(30, 300, 340, 220, BLACK, 4) + crk(30) + rect(430, 300, 340, 220, BLACK, 4) + ''.join(plant(470 + 70 * k, 300) for k in range(5)) + ''.join(drop(480 + 90 * k, 110 + 15 * (k % 2), .7) for k in range(4))
    + sun(200, 170, 40) + T(200, 570, 'summer: deep cracks', 's') + T(600, 570, 'rains: cotton grows', 's'), SKY)
put(U, 'story.3', title('A page of notes') + rect(120, 70, 560, 490, '#fffdf5', 10) + ''.join(thin(150, 130 + 40 * k, 650, 130 + 40 * k, '#cfe3f0', 2) for k in range(11))
    + rect(160, 110, 90, 60, RED_SOIL, 6) + T(205, 195, 'red soil', 's') + rect(290, 110, 90, 60, BLACK, 6) + T(335, 195, 'black soil', 's') + arrow(430, 145, 620, 145) + T(525, 190, 'Narmada', 's')
    + ''.join(thin(190 + 22 * k, 330, 190 + 22 * k, 250, '#c9a02a', 4) + el(190 + 22 * k, 245, 6, 14, '#e8c24a') for k in range(5)) + T(240, 365, 'wheat', 's') + mtn(500, 350, 130, 100) + T(500, 380, 'snow peak', 's') + path('M160,450 q60,-30 120,0 t120,0 t120,0', 'none', 4, BLUE) + T(400, 510, 'rivers join them all', 's'))
put(U, 'setup.e1.3', title('Soaked sand, same groove') + rect(100, 200, 600, 300, '#b78a4a', 10) + path('M120,300 Q300,330 480,300 T680,310 L680,330 Q500,345 300,350 T120,325Z', '#8a5d2a') + ''.join(el(150 + 70 * k, 240 + 60 * (k % 3), 14, 6, '#e8c58a') for k in range(8))
    + ''.join(el(130 + 60 * k, 400 + 40 * (k % 2), 22, 6, 'rgba(255,255,255,.55)') for k in range(9)) + T(400, 150, 'wet sand shines', 's') + T(400, 560, 'groove drawn again', 's'))
put(U, 'term.7', title('Latitude from the Equator') + circ(400, 310, 200, SEA) + ''.join(f'<ellipse cx="400" cy="{310 + dy}" rx="{math.sqrt(200 ** 2 - dy ** 2):.0f}" ry="{(30 if dy == 0 else 20 * (1 - abs(dy) / 220)):.0f}" fill="none" stroke="#1f2440" stroke-width="{6 if dy == 0 else 3}"/>' for dy in (-130, -70, 0, 70, 130))
    + T(690, 320, 'Equator = 0', 's') + arrow(120, 310, 120, 190) + T(110, 170, 'north', 's') + arrow(120, 310, 120, 430) + T(110, 460, 'south', 's'))
put(U, 'term.28', title('Rain on one side of the Ghats') + rect(-10, 480, 820, 130, SEA, 0) + poly([(110, 480), (280, 300), (400, 270), (540, 480)], '#6fa860') + poly([(540, 480), (400, 270), (800, 440), (800, 480)], '#d9b66b')
    + ''.join(circ(150 + 50 * k, 150 + (k % 2) * 30, 38, '#b8c8d8') for k in range(3)) + ''.join(drop(160 + 45 * k, 250 + 12 * k, .6) for k in range(4)) + T(60, 410, 'Mumbai:', 's') + T(60, 435, 'heavy rain', 's') + T(600, 410, 'Pune: less rain', 's') + T(400, 255, 'Ghats', 's') + arrow(60, 140, 120, 150) + T(340, 570, 'Arabian Sea', 's'), SKY)
put(U, 'term.34', title('An atoll') + rect(-10, 0, 820, 620, SEA, 0) + el(400, 320, 250, 150, '#e6c98a') + el(400, 320, 200, 105, '#9fe0e8') + ''.join(palm(x, y, .7) for x, y in ((200, 300), (260, 235), (560, 235), (610, 320), (470, 450))) + T(400, 330, 'lagoon', 't') + T(400, 540, 'a ring of coral island', 's'))
put(U, 'term.36', title('Mangroves') + rect(-10, 330, 820, 270, '#8a6a4a', 0) + rect(-10, 330, 820, 140, SEA, 0) + ''.join(thin(x, 330, x + dx, 460, '#5a3a1a', 7) for x in (150, 300, 450, 600) for dx in (-40, -15, 15, 40)) + ''.join(line([(x, 330), (x, 190)], 12) + circ(x, 160, 55, LEAF) + circ(x - 40, 190, 38, '#4a9a3a') + circ(x + 40, 190, 38, '#4a9a3a') for x in (150, 300, 450, 600)) + T(400, 550, 'roots stand in the salty water', 's'), SKY)

# ---------------- structure of the Earth ----------------
U = 'sci.planet-earth.structure-of-earth.L5'
def earth(cx, cy, r):
    return circ(cx, cy, r, BROWN) + circ(cx, cy, r * .97, ORG) + circ(cx, cy, r * .55, YEL) + circ(cx, cy, r * .2, RED)
def at(cx, cy, r, deg): x, y = pol(cx, cy, r, deg); return f'{x:.0f},{y:.0f}'
def station(cx, cy, r, deg):
    x, y = pol(cx, cy, r + 10, deg)
    return rect(x - 11, y - 11, 22, 22, '#fff', 3)
def quake(x, y): return poly([(x + 24 * math.sin(a * math.pi / 5), y - 24 * math.cos(a * math.pi / 5)) if a % 2 == 0 else (x + 11 * math.sin(a * math.pi / 5), y - 11 * math.cos(a * math.pi / 5)) for a in range(10)], YEL)
put(U, 'expl.1', title('Waves bend through the layers') + earth(400, 340, 215) + quake(400, 112)
    + ''.join(f'<path class="o n" d="M400,125 Q{qx},{qy} {at(400, 340, 215, d)}" style="stroke-width:4;stroke:#1f2440"/>' for qx, qy, d in ((450, 250, 70), (490, 360, 120), (440, 450, 160), (400, 330, 180))) + ''.join(station(400, 340, 215, d) for d in (70, 120, 160, 180))
    + T(130, 120, 'earthquake', 's') + arrow(190, 118, 350, 112) + T(690, 560, 'seismographs', 's') + T(400, 345, 'core', 's'))
put(U, 'expl.2', title('S waves stop at the liquid core') + earth(400, 340, 215) + quake(400, 112)
    + line([(400 + (14 if k % 2 else -14), 130 + k * 10) for k in range(8)], 4) + thin(386, 205, 414, 225, RED, 8) + thin(414, 205, 386, 225, RED, 8) + T(250, 210, 'S wave stops', 's')
    + dashed([(400, 225), (400, 555)], INK, 4) + T(250, 470, 'P wave goes on', 's')
    + station(400, 340, 215, 180))
put(U, 'term.0', title('Thin crust under the sea, thick under mountains') + rect(-10, 380, 820, 220, ORG, 0) + poly([(0, 380), (0, 340), (200, 340), (320, 340), (400, 150), (490, 340), (800, 340), (800, 380), (620, 380), (480, 520), (320, 520), (210, 380)], BROWN)
    + rect(-10, 320, 250, 40, SEA, 0) + rect(560, 320, 250, 40, SEA, 0) + poly([(400, 150), (370, 215), (400, 200), (430, 215)], SNOW) + T(110, 460, 'thin crust', 's') + thin(110, 440, 110, 386, INK, 3) + T(400, 580, 'thick crust: mountain roots', 's') + T(690, 460, 'mantle', 's'))
put(U, 'term.13', title('The Atlantic grows wider') + rect(-10, 120, 820, 140, SEA, 0) + poly([(0, 260), (0, 300), (330, 300), (400, 230), (470, 300), (800, 300), (800, 260)], '#6e6a8a') + rect(-10, 300, 820, 300, ORG, 0) + poly([(380, 300), (400, 230), (420, 300)], RED)
    + arrow(330, 250, 220, 250) + arrow(470, 250, 580, 250) + T(400, 200, 'ridge', 's') + T(400, 400, 'new sea floor forms here', 's') + T(400, 520, 'about 2 to 3 centimetres a year', 's') + arrow(400, 440, 400, 305))
put(U, 'term.24', title('An ammonite fossil') + rect(80, 90, 640, 90, '#c9a96a', 4) + rect(80, 180, 640, 90, '#b99a6a', 4) + rect(80, 270, 640, 90, '#a9895a', 4) + rect(80, 360, 640, 90, '#9a7a4a', 4)
    + f'<path class="o n" d="M400,260 m0,0 c20,-30 70,-20 70,25 c0,50 -85,60 -100,5 c-10,-45 40,-75 80,-60" style="stroke-width:12;stroke:#fff6e0"/>' + f'<path class="o n" d="M400,265 c15,-15 38,-8 38,12 c0,24 -50,28 -60,-4 c-6,-28 20,-45 45,-35" style="stroke-width:5"/>'
    + T(400, 500, 'a spiral shell left in the rock', 's') + T(400, 540, 'found high up in the Himalaya rocks', 's'))
put(U, 'term.31', title('A chain of islands') + rect(-10, 200, 820, 120, SEA, 0) + rect(-10, 320, 820, 280, ORG, 0) + path('M230,600 Q250,440 200,350 L270,350 Q280,440 310,600Z', RED)
    + ''.join(poly([(x - r * 1.2, 205), (x, 205 - r), (x + r * 1.2, 205)], '#6e6a8a') for x, r in ((250, 80), (420, 52), (560, 32), (680, 18))) + arrow(300, 130, 640, 130) + T(470, 105, 'plate moves this way', 's') + T(130, 470, 'hot rock', 's') + T(520, 570, 'hot spot stays; islands drift away', 's'))
put(U, 'term.39', title('Barren Island, a volcano in the sea') + rect(-10, 380, 820, 220, SEA, 0) + poly([(220, 380), (370, 170), (430, 170), (580, 380)], '#6e6a8a') + poly([(370, 170), (385, 195), (415, 195), (430, 170), (400, 150)], RED)
    + ''.join(circ(400 + dx, 120 - dy, r, '#b8c8d8') for dx, dy, r in ((0, 0, 26), (-24, 30, 20), (28, 40, 16))) + T(400, 460, 'Andaman Sea', 's'))
put(U, 'intro', title('Two dough strips') + path('M80,330 l60,-80 l60,80 l60,-80 l60,80 l-10,50 l-50,-60 l-60,70 l-60,-70 l-60,70z', '#f4d7a0') + T(210, 450, 'folded and thick', 's')
    + rect(430, 290, 300, 36, '#f4d7a0', 6) + rect(430, 340, 140, 36, '#f4d7a0', 6) + rect(590, 340, 140, 36, '#f4d7a0', 6) + thin(530, 280, 530, 400, INK, 3) + T(580, 450, 'thin and split', 's'))
bnd = (0, 40, 100, 150, 220, 280)
put(U, 'expl.8', title('Stripes mirror each other') + rect(-10, 380, 820, 220, ORG, 0) + ''.join(rect(x0, 300, x1 - x0, 80, '#222' if k % 2 == 0 else '#fff', 0) for k, (x0, x1) in enumerate(zip(bnd, bnd[1:])) for x0, x1 in ((400 + x0, 400 + x1), (400 - x1, 400 - x0)))
    + poly([(380, 380), (400, 270), (420, 380)], RED) + T(400, 190, 'hot ridge: new sea floor', 's') + arrow(400, 260, 400, 205) + arrow(440, 420, 600, 420) + arrow(360, 420, 200, 420) + T(400, 480, 'new stripes join on both sides', 's'))

put(U, 'setup.e1.0', title('Three lots of dough') + rect(60, 420, 680, 40, '#c68a4e', 8) + circ(200, 380, 70, '#f4e3c0') + circ(400, 380, 70, '#f2c230') + circ(600, 380, 70, '#e88fa8')
    + path('M130,330 Q200,250 270,330 Q340,240 400,300 Q460,230 530,330 Q600,250 670,330 L670,400 L130,400Z', '#cfe3f0') + ''.join(thin(130 + 50 * k, 330, 130 + 50 * k, 400, '#8fb8d8', 2) for k in range(1, 11)) + T(400, 500, 'plain, turmeric, beetroot: resting', 's'))
put(U, 'setup.e1.1', title('Thin sheets, stacked and cut') + rect(130, 330, 540, 40, '#e88fa8', 6) + rect(130, 290, 540, 40, '#f2c230', 6) + rect(130, 250, 540, 40, '#f4e3c0', 6) + ''.join(thin(130 + 90 * k, 250, 130 + 90 * k, 370, INK, 3) for k in range(1, 6))
    + ''.join(dot(150 + 37 * k, 240 + (k % 3) * 4, 3, '#fff') for k in range(15)) + T(400, 430, '6 strips from the stack', 's') + T(400, 470, 'dry flour between the sheets', 's'))


# ---------------- volcanoes and earthquakes ----------------
U = 'sci.planet-earth.volcanoes-and-earthquakes.L5'
def seis(pts, y=300, w=5): return thin(40, y, 760, y, GREY, 2) + wl([(40 + i * 8, y - v) for i, v in enumerate(pts)], RED, w)
house = lambda x, y, w, h, f=YEL: rect(x, y - h, w, h, f, 3) + poly([(x - 10, y - h), (x + w / 2, y - h - 40), (x + w + 10, y - h)], RED) + rect(x + w / 2 - 12, y - 36, 24, 36, '#a9794a', 2)
put(U, 'term.9', title('Five sizes of earthquake') + ''.join(circ(80 + 150 * k, 300, r, c) + T(80 + 150 * k, 460, str(m), 't') for k, (r, c, m) in enumerate(((10, YEL, 4), (20, ORG, 5), (35, '#e8743b', 6), (55, RED, 7), (80, '#a8321a', 8)))) + T(400, 540, 'each step is far bigger than the last', 's'))
put(U, 'term.10', title('A big quake, then smaller ones') + seis([0] * 8 + [130 * math.exp(-max(i - 8, 0) / 5) * math.sin(i * 2.1) * (1 if i < 12 else 1) for i in range(8, 40)] + [14 * math.sin(i * 2.7) * (1 if i % 5 == 0 else 0) for i in range(40, 90)], 300) + T(160, 450, 'main shock', 's') + arrow(160, 420, 125, 330) + T(560, 450, 'aftershocks, fewer and fewer', 's'))
put(U, 'term.25', title('Shaking all the time') + seis([22 * math.sin(i * 2.3) + 16 * math.sin(i * 5.1) for i in range(90)], 300, 4) + T(400, 450, 'many small spikes close together', 's'))
put(U, 'term.12', title('Wet sand turns to liquid') + rect(60, 400, 680, 140, '#8a6a3a', 10) + path('M60,400 q40,-14 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', '#6aa8d8', 4) + tilt(house(0, 0, 110, 90), 340, 420, 18)
    + T(400, 580, 'the ground stops holding the house up', 's') + T(400, 120, 'shaking', 's') + arrow(300, 150, 500, 150))
put(U, 'term.14', title('Tall sways slowly, small sways quickly') + rect(-10, 500, 820, 100, '#b9d98a', 0) + rect(120, 160, 120, 340, '#c9ced8', 4) + ''.join(rect(140 + 50 * c, 180 + 45 * r, 24, 30, SKY, 2) for r in range(7) for c in range(2)) + house(470, 500, 130, 100) + path('M115,135 q60,-30 130,0', 'none', 5) + T(180, 110, 'slow sway', 's') + path('M470,300 q50,-30 110,0', 'none', 5) + T(530, 280, 'quick sway', 's'))
put(U, 'term.15', title('A block of flats, floor by floor') + rect(250, 80, 300, 460, '#e8c8a0', 6) + ''.join(rect(290 + 120 * c, 100 + 52 * (7 - r), 70, 38, SKY, 3) + T(325 + 120 * c, 128 + 52 * (7 - r), str(r + 1), 's') for r in range(8) for c in range(2)) + rect(370, 500, 60, 40, '#a9794a', 3)
    + arrow(180, 520, 180, 100) + T(180, 560, 'floors count up', 's'))
put(U, 'term.20', title('A long wave rolls to the coast') + rect(-10, 380, 820, 220, SEA, 0) + wl([(i, 360 - 70 * math.exp(-((i - 300) / 140) ** 2)) for i in range(0, 481, 6)], BLUE, 8) + poly([(480, 380), (800, 220), (800, 600), (480, 600)], '#d9b66b') + rect(650, 200, 36, 30, '#f0d8a8', 3) + poly([(640, 200), (668, 170), (696, 200)], RED) + rect(710, 180, 30, 26, '#f0d8a8', 3) + poly([(700, 180), (725, 156), (750, 180)], RED)
    + arrow(100, 300, 330, 300) + T(200, 270, 'wave moves in', 's') + T(670, 130, 'village on a hill', 's'))
def dam(cracks=False):
    b = poly([(-10, 330), (100, 200), (250, 330)], '#6fa860') + poly([(540, 330), (660, 220), (810, 330)], '#6fa860') + rect(-10, 330, 820, 270, '#6fa860', 0)
    b += poly([(90, 330), (470, 330), (470, 540), (250, 540), (90, 400)], SEA) + rect(90, 540, 380, 60, '#9a8f84', 0) + poly([(470, 300), (545, 300), (590, 560), (470, 560)], '#b9bcc4')
    b += ''.join(thin(480, 330 + 40 * k, 560 + 6 * k, 330 + 40 * k, '#8f929a', 2) for k in range(5)) + T(510, 280, 'dam', 's')
    if cracks: b += ''.join(wl([(x, 545), (x + 14, 565), (x - 6, 580), (x + 10, 598)], '#3b2a1a', 3) for x in (160, 250, 340, 420))
    return b
put(U, 'term.26', title('A lake behind a dam') + dam() + T(260, 440, 'lake', 't'))
put(U, 'expl.14', title('Cracks in the rock under the lake') + dam(True) + T(260, 440, 'lake', 't'))
def section():
    b = rect(-10, 200, 820, 400, '#a9794a', 0) + rect(-10, 180, 820, 30, '#6fa860', 0) + quake(400, 480) + dashed([(400, 456), (400, 210)], INK, 4) + circ(400, 195, 12, RED)
    return b + T(560, 490, 'focus: where it slips', 's') + T(600, 170, 'epicentre: straight above', 's') + arrow(400, 340, 400, 270)
put(U, 'term.4', title('Focus and epicentre') + section())
put(U, 'term.3', title('The focus can lie deep down') + section())
put(U, 'term.8', title('A simple seismograph') + thin(150, 100, 450, 100, INK, 8) + thin(150, 100, 150, 500, INK, 8) + thin(300, 100, 300, 270, INK, 3) + rect(270, 270, 60, 50, STEEL, 4) + thin(300, 320, 300, 345, INK, 4) + rect(100, 500, 350, 30, '#a9794a', 4) + rect(100, 350, 440, 20, '#fffdf5', 2)
    + wl([(120 + i * 6, 360 + (0 if i < 30 else 18 * math.sin(i * 1.3) * math.exp(-(i - 30) / 18))) for i in range(70)], RED, 4) + T(560, 250, 'hanging pen', 's') + T(560, 400, 'paper strip slides', 's') + arrow(480, 330, 540, 330))
put(U, 'term.28', title('Melted rock deep below') + rect(-10, 380, 820, 220, '#a9794a', 0) + poly([(150, 380), (300, 180), (360, 180), (520, 380)], '#6e6a8a') + path('M330,540 L330,200', 'none', 22, RED) + el(330, 520, 190, 55, RED) + el(330, 520, 130, 30, YEL) + T(330, 530, 'magma', 's') + T(620, 330, 'rock', 's') + T(330, 140, 'volcano', 's'))
put(U, 'term.30', title('Alert levels') + ''.join(rect(80 + 120 * k, 470 - 90 * k, 110, 90 * k + 60, c, 4) for k, c in enumerate(('#7ab648', '#d6d33c', YEL, ORG, RED))) + arrow(100, 120, 500, 120) + T(300, 98, 'more danger', 's'))
fl = lambda x, y, s: poly([(x, y), (x - 14 * s, y - 14 * s), (x - 6 * s, y - 30 * s), (x - 12 * s, y - 52 * s), (x + 8 * s, y - 36 * s), (x + 16 * s, y - 16 * s)], RED)
put(U, 'expl.3', title('Each step: much more energy') + ''.join(rect(90 + 150 * k, 480 - h, 130, h, '#c9b17a', 3) + T(155 + 150 * k, 530, str(5 + k), 't') + sc(fl(0, 0, z), 155 + 150 * k, 474 - h) for k, (h, z) in enumerate(((30, .5), (90, .9), (160, 1.4), (240, 2)))))
put(U, 'expl.6', title('Soft clay shakes more') + rect(-10, 330, 820, 270, '#b0a89a', 0) + path('M160,330 Q400,560 640,330Z', '#c68a4e') + ''.join(house(x, 330, 46, 50) for x in (280, 360, 440, 520)) + poly([(0, 330), (100, 250), (200, 330)], '#6fa860') + poly([(600, 330), (700, 250), (800, 330)], '#6fa860')
    + wl(sine(240, 430, 320, 30, 40), RED, 5) + wl(sine(30, 440, 100, 5, 20), RED, 3) + wl(sine(680, 440, 100, 5, 20), RED, 3) + T(400, 520, 'big shaking in the clay', 's') + T(90, 480, 'small', 's') + T(710, 480, 'small', 's'))
put(U, 'expl.7', title('Wet ground tilts the flats') + rect(-10, 420, 820, 180, '#8a6a3a', 0) + rect(560, 420, 250, 40, SEA, 0) + ''.join(tilt(rect(-35, -150, 70, 150, c, 3) + ''.join(rect(-25 + 30 * cc, -130 + 40 * r, 18, 22, SKY, 2) for r in range(3) for cc in range(2)), x, 430, a) for x, a, c in ((90, 0, '#e8c8a0'), (240, 8, '#e8c8a0'), (390, 22, '#e8c8a0'), (540, 80, '#e8c8a0'))) + T(400, 520, 'the ground gave way under them', 's') + T(690, 450, 'river', 's'))
put(U, 'expl.8', title('Middle heights sway most') + rect(-10, 520, 820, 80, '#6fa860', 0) + ''.join(rect(40 + 110 * k, 520 - h, 80, h, c, 3) + (path(f'M{40 + 110 * k},{515 - h} q40,-26 80,0', 'none', 5) if k in (2, 3) else '') for k, (h, c) in enumerate(((50, '#e8c8a0'), (100, '#e8c8a0'), (200, YEL), (260, YEL), (340, '#e8c8a0'), (400, '#e8c8a0')))) + T(400, 570, 'middle heights swing wildly', 's') + T(400, 130, 'short and very tall: little sway', 's'))
put(U, 'expl.11', title('A sea-floor jump, a growing wave') + rect(-10, 280, 820, 320, SEA, 0) + poly([(0, 540), (0, 600), (800, 600), (800, 330), (640, 330), (560, 440), (300, 440), (300, 500), (0, 540)], '#8a6a4a')
    + wl([(80 + i, 290 - 14 * math.sin(i / 28)) for i in range(0, 260, 6)], '#fff', 4) + wl([(500 + i, 290 - 40 * (i / 140) - 6 * math.sin(i / 10)) for i in range(0, 141, 6)], '#fff', 4) + arrow(250, 500, 250, 380) + T(250, 560, 'sea floor jumps up', 's') + T(300, 240, 'long, low waves in deep water', 's') + T(620, 240, 'taller near the beach', 's'))
put(U, 'setup.e1.0', title('Dry sand, bottle standing') + rect(160, 250, 480, 260, '#e8f0f5', 10) + rect(164, 360, 472, 146, '#ecd59a', 6) + rect(375, 270, 50, 150, '#5aa86a', 8) + rect(385, 250, 30, 24, '#fff', 4) + T(400, 560, 'clear box, dry sand', 's'))
put(U, 'setup.e1.2', title('Dry, damp, soaked') + ''.join(rect(30 + 250 * k, 290, 220, 200, '#e8f0f5', 8) + rect(34 + 250 * k, 360, 212, 126, c, 4) + T(140 + 250 * k, 540, lab, 's') for k, (c, lab) in enumerate((('#ecd59a', 'dry'), ('#c9a96a', 'damp'), ('#a9855a', 'soaked'))))
    + rect(115, 290, 40, 110, '#5aa86a', 6) + rect(365, 290, 40, 110, '#5aa86a', 6) + tilt(rect(-20, -60, 40, 120, '#5aa86a', 6), 640, 400, 40) + rect(534, 360, 212, 12, SEA, 2))


# ---------------- inside plants ----------------
U = 'sci.plants.inside-plants.L5'
GOLD, CELL, PITH = '#e0a82e', '#bfe3a0', '#f3ecd0'
def cells(x0, y0, cols, rows, w, h):
    return ''.join(rect(x0 + c * w, y0 + r * h, w, h, CELL, 3, 'stroke-width="5"') + circ(x0 + c * w + w / 2, y0 + r * h + h / 2, 9, '#7fb866') for r in range(rows) for c in range(cols))
def stem(cx, cy, r):
    b = circ(cx, cy, r, '#7ab648') + circ(cx, cy, r * .92, PITH)
    for k in range(10):
        x, y = pol(cx, cy, r * .62, k * 36)
        b += circ(x, y, r * .1, GOLD) + circ(*pol(cx, cy, r * .5, k * 36), r * .09, BLUE)
    return b
put(U, 'term.0', title('Plant cells: boxes with walls') + cells(130, 110, 7, 5, 78, 66) + T(400, 520, 'each box has a stiff wall', 's'))
put(U, 'term.1', title('Many alike cells make a tissue') + cells(100, 130, 6, 5, 80, 66) + path('M610,130 q30,0 30,30 v90 q0,20 20,20 q-20,0 -20,20 v90 q0,30 -30,30', 'none', 5) + T(700, 300, 'tissue', 't'))
put(U, 'term.2', title('The skin of a leaf') + rect(80, 220, 640, 40, '#f4a6b8', 4) + rect(80, 260, 640, 120, '#7ab648', 4) + ''.join(circ(110 + 60 * k, 320, 24, '#5fae4a') for k in range(11)) + rect(80, 380, 640, 40, '#e8d4a6', 4)
    + ''.join(rect(80 + 64 * k, 220, 64, 40, '#f4a6b8', 4) for k in range(10)) + T(400, 190, 'top row of cells: the skin', 's') + T(400, 470, 'cut leaf, seen from the side', 's'))
put(U, 'term.3', title('The filling inside a stem') + stem(400, 310, 220) + T(400, 570, 'pale filling between skin and pipes', 's'))
put(U, 'expl.0', title('A stem cut across') + stem(400, 310, 220) + T(110, 110, 'skin', 's') + arrow(150, 120, 230, 190) + T(670, 150, 'ring of pipe bundles', 's') + arrow(620, 170, 540, 240) + T(660, 520, 'filling', 's') + arrow(620, 500, 500, 400))
put(U, 'expl.1', title('One bundle: two kinds of pipe') + sc(rect(-200, -140, 400, 280, '#fffdf5', 60), 400, 300) + ''.join(circ(250 + 20 * (k % 2), 220 + 90 * k, 52, BLUE) for k in range(3)) + ''.join(circ(520 + 28 * (k % 2), 210 + 56 * k, 24, GOLD) for k in range(4))
    + T(250, 480, 'xylem (wide, blue)', 's') + T(560, 480, 'phloem (small, gold)', 's') + T(260, 125, 'towards the centre', 's') + T(560, 125, 'towards the skin', 's'))
put(U, 'term.7', title('A long hollow tube, spiral wall') + rect(300, 90, 200, 420, '#d6ebf8', 8, 'stroke-width="6"') + ''.join(thin(300, 130 + 40 * k, 500, 100 + 40 * k, '#8a5d2e', 8) for k in range(10)) + T(660, 300, 'spiral thickening', 's') + arrow(580, 300, 510, 300) + T(400, 560, 'built of short sections, joined end to end', 's'))
put(U, 'term.9', title('Living cells with sieve ends') + ''.join(rect(330, 90 + 140 * k, 140, 140, '#fbeec2', 0) + thin(330, 90 + 140 * k, 330, 230 + 140 * k, INK, 6) + thin(470, 90 + 140 * k, 470, 230 + 140 * k, INK, 6) for k in range(3)) + ''.join(thin(330, 90 + 140 * k, 470, 90 + 140 * k, INK, 6) + ''.join(dot(345 + 24 * j, 90 + 140 * k, 4, '#fff') for j in range(6)) for k in range(4))
    + arrow(370, 400, 370, 130).replace('class="o"', 'class="o" style="stroke:#e0a82e"') + arrow(430, 130, 430, 400).replace('class="o"', 'class="o" style="stroke:#e0a82e"') + T(620, 280, 'sap can move', 's') + T(620, 310, 'both ways', 's'))
put(U, 'term.10', title('A sieve plate') + rect(60, 220, 280, 160, '#fbeec2', 12) + rect(460, 220, 280, 160, '#fbeec2', 12) + rect(340, 200, 120, 200, '#e8c8a0', 4) + ''.join(circ(400, 232 + 22 * k, 7, '#fffdf5') for k in range(8)) + ''.join(thin(300, 300 + 20 * dy, 500, 300 + 20 * dy, GOLD, 5) for dy in (-2, 0, 2)) + T(400, 450, 'round plate full of holes', 's') + T(200, 180, 'cell', 's') + T(600, 180, 'cell', 's'))
put(U, 'term.11', title('A sieve cell and its helper') + rect(80, 150, 460, 230, '#fbeec2', 40) + rect(570, 190, 150, 150, '#d6ebd0', 30) + circ(645, 265, 36, '#5aa86a') + ''.join(thin(540, 240 + 22 * k, 570, 240 + 22 * k, GOLD, 6) for k in range(3)) + T(300, 275, 'wide sieve tube cell', 's') + T(645, 420, 'small companion cell', 's') + T(645, 150, 'nucleus', 's') + arrow(645, 160, 645, 228))
put(U, 'term.12', title('Two saps') + drop(250, 300, 4, '#d6ebf8') + drop(550, 300, 4, GOLD) + T(250, 480, 'xylem sap', 't') + T(550, 480, 'phloem sap', 't') + T(250, 520, 'mostly water', 's') + T(550, 520, 'sugary', 's'))
leafy = lambda x, y, s=1, r=0: tilt(el(0, 0, 90 * s, 45 * s, '#5fae4a') + thin(-80 * s, 0, 80 * s, 0, '#2f7a2c', 4), x, y, r)
put(U, 'term.13', title('Sugar leaves the leaf') + sun(130, 130, 50) + tilt(el(0, 0, 160, 80, '#5fae4a') + thin(-150, 0, 150, 0, '#2f7a2c', 5), 420, 250, -15) + thin(290, 290, 220, 440, '#3b7a2c', 12) + ''.join(circ(270 - 14 * k, 330 + 28 * k, 10, GOLD) for k in range(4)) + T(540, 450, 'sugar made in the leaf', 's') + T(540, 485, 'travels out along the stalk', 's'))
put(U, 'term.14', title('Sugar arrives where growth is') + rect(-10, 350, 820, 250, '#8a6a4a', 0) + path('M400,350 q-30,60 0,140 q30,-80 0,-140', '#f7e8c8', 4) + circ(180, 220, 80, RED) + thin(180, 140, 180, 110, '#3b7a2c', 8) + ''.join(circ(160 + 30 * k, 200 + 20 * (k % 2), 10, GOLD) for k in range(3)) + ''.join(circ(400 + 8 * (k % 2) * 3, 395 + 30 * k, 9, GOLD) for k in range(3)) + T(180, 340, 'growing fruit', 's') + T(560, 440, 'root tip', 's'))
def log(cx, cy, r, shade=None):
    b = circ(cx, cy, r, '#7a4f2a') + circ(cx, cy, r * .93, '#d9b878') + circ(cx, cy, r * .86, '#7ab648') + circ(cx, cy, r * .83, '#f1d9a0') + circ(cx, cy, r * .5, '#b0804c')
    if shade: b += circ(cx, cy, r * .83, shade)
    return b + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r * f}" fill="none" stroke="#8a5d2e" stroke-width="2" opacity=".6"/>' for f in (.2, .3, .4, .6, .7))
put(U, 'term.18', title('Wood is xylem') + log(400, 310, 230, 'rgba(74,163,223,.45)') + T(400, 320, 'wood = xylem', 't') + T(400, 580, 'everything inside the bark', 's'))
put(U, 'term.20', title('Rings of a tree stump') + circ(400, 300, 240, '#7a4f2a') + ''.join(circ(400, 300, r, '#d9b878' if k % 2 else '#b0804c') for k, r in enumerate(range(220, 10, -22))) + T(400, 570, 'a light and a dark ring for each year', 's'))
put(U, 'term.21', title('Young wood and old wood') + log(400, 300, 220) + T(400, 300, 'dark centre', 's') + T(400, 440, 'pale outer band', 's') + T(400, 570, 'old wood in the middle, young wood outside', 's'))
put(U, 'term.22', title('A ring of bark taken off') + rect(-10, 520, 820, 80, '#6fa860', 0) + path('M330,520 L335,420 Q340,380 320,300 L320,100 L480,100 L480,300 Q460,380 465,420 L470,520Z', '#7a4f2a') + rect(340, 370, 120, 30, '#f1d9a0', 3) + T(680, 380, 'bark ring', 's') + T(680, 405, 'missing', 's') + arrow(560, 380, 470, 385) + T(640, 200, 'swollen above', 's') + T(640, 470, 'thin below', 's'))

ringrow = lambda x0, y0: ''.join(rect(x0 + sum(ws[:i]), y0 + 55 * r, ws[i], 55, c, 2) for r in range(4) for i, c in enumerate(('#f6e7c1', '#e4c88f', '#c9a066', '#a9794a', '#7a4f2a')))
ws = (62, 50, 38, 28, 20)
put(U, 'expl.9', title('Three rings, close up') + ''.join(ringrow(70 + 200 * k, 150) + thin(70 + 200 * k + sum(ws), 140, 70 + 200 * k + sum(ws), 380, RED, 6) for k in range(3)) + T(130, 125, 'wide pale cells', 's') + T(240, 420, 'small dark cells', 's') + T(400, 480, 'a sharp line, then the next ring starts', 's') + T(400, 540, 'growth in the wet season, then the dry season', 's'))
put(U, 'expl.7', title('A nail stays at the same height') + rect(-10, 520, 820, 80, '#6fa860', 0) + dashed([(60, 400), (740, 400)], GREY, 3)
    + rect(185, 440, 30, 80, '#7a4f2a', 3) + circ(200, 420, 60, LEAF) + circ(200, 360, 14, '#fff2a8') + rect(205, 395, 24, 8, STEEL, 2)
    + rect(570, 240, 36, 280, '#7a4f2a', 3) + circ(588, 200, 90, LEAF) + circ(588, 120, 14, '#fff2a8') + rect(606, 395, 26, 8, STEEL, 2) + T(200, 570, 'small tree', 's') + T(588, 570, 'years later', 's') + T(400, 380, 'nail: same height', 's') + T(400, 90, 'it grows taller at the tips', 's'))
glass = lambda x, c='#1d4a8a': path(f'M{x - 55},300 L{x + 55},300 L{x + 45},470 L{x - 45},470Z', c + '55') + path(f'M{x - 52},340 L{x + 52},340 L{x + 45},470 L{x - 45},470Z', c)
put(U, 'setup.e1.0', title('Three plants in coloured water') + rect(30, 470, 740, 30, '#a9794a', 6) + rect(0, 0, 800, 470, '#bfe3f5', 0).replace('class="o"', 'class="o" style="stroke:none"')
    + glass(160) + glass(400) + glass(640) + path('M160,400 L135,200 Q160,180 185,200Z', ORG) + path('M135,200 l-6,-30 M160,195 l0,-35 M185,200 l6,-30', 'none', 4, '#3b7a2c')
    + ''.join(thin(380 + 20 * k, 380, 375 + 28 * k, 250, '#3b7a2c', 5) + el(375 + 28 * k, 235, 14, 22, LEAF, k * 10 - 10) for k in range(3)) + thin(640, 380, 640, 260, '#c9e8a0', 14) + path('M640,300 Q570,230 600,180 Q650,170 700,200 Q710,250 640,300Z', '#8fc86a')
    + T(160, 540, 'carrot', 's') + T(400, 540, 'coriander stems', 's') + T(640, 540, 'cauliflower leaf stalk', 's'))
put(U, 'setup.e2.0', title('A woody twig in coloured water') + rect(30, 470, 740, 30, '#a9794a', 6) + glass(400) + thin(400, 420, 400, 130, '#7a4f2a', 9) + ''.join(leafy(400 + dx, y, .6, r) for dx, y, r in ((-55, 200, -30), (55, 170, 30), (-55, 290, -20), (55, 270, 20))) + T(400, 540, 'fresh twig, one day', 's'))
put(U, 'setup.e2.2', title('Cut across') + circ(400, 300, 220, '#4f8a3a') + circ(400, 300, 190, BLUE) + circ(400, 300, 140, '#fffdf5') + T(660, 120, 'green bark', 's') + arrow(620, 130, 560, 170) + T(680, 290, 'blue ring', 's') + T(680, 315, 'in the wood', 's') + arrow(540, 290, 490, 290) + T(400, 560, 'white centre', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

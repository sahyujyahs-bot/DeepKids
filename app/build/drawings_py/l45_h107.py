"""Code-drawn diagrams for Science units: heat moves L5, heat L5, sources and saving L5, transfers L5.
python3 app/build/drawings_py/l45_h107.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, arrow, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, STEEL, BROWN, rect, path, thin, T, title, ground,
                    sc, sine, wl, sun, drop, water, barrow)

out = {}
A, B, C, D = 'sci.energy.heat-moves.L5', 'sci.energy.heat.L5', 'sci.energy.sources-and-saving.L5', 'sci.energy.transfers.L5'
WOOD, GOLD, DARK, ICE, COOL = '#b9854f', '#e8b84a', '#4a4a55', '#d8f1fb', '#2f7fc1'
def scat(n, x0, x1, y0, y1): return [(x0 + (k * 0.6180339 % 1) * (x1 - x0), y0 + (k * 0.7548777 % 1) * (y1 - y0)) for k in range(n)]
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)

def wavy(x1, y1, x2, y2, col=RED, amp=7, wlen=28):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy, ux; e = L - 16
    pts = [(x1 + ux * s + nx * amp * math.sin(s / wlen * 2 * math.pi), y1 + uy * s + ny * amp * math.sin(s / wlen * 2 * math.pi)) for s in range(0, int(e) + 1, 4)]
    hx, hy = x1 + ux * e, y1 + uy * e
    head = [(x2, y2), (hx + nx * 11, hy + ny * 11), (hx - nx * 11, hy - ny * 11)]
    return wl(pts, col, 5) + poly([(round(a), round(b)) for a, b in head], col)
def flame(x, y, s=1):
    return g('<path class="o" d="M0,-60 C25,-30 34,-10 34,8 A34,34 0 0 1 -34,8 C-34,-8 -22,-20 -14,-34 C-10,-20 -4,-30 0,-60Z" fill="#f2761e"/>'
             '<path d="M0,-22 C14,-8 18,2 18,10 A18,18 0 0 1 -18,10 C-18,2 -10,-8 0,-22Z" fill="#ffd84a"/>', x, y, s)
def cup(cx, by, w=130, h=120, liq=None, body='#e9edf3', handle=True):
    b = ''
    if handle: b += f'<path class="o n" d="M{cx+w/2-4},{by-h*.7} q50,0 44,{h*.35} q-6,{h*.3} -{w*.3},{h*.15}" style="stroke-width:9"/>'
    b += poly([(cx - w / 2, by - h), (cx + w / 2, by - h), (cx + w / 2 - 14, by), (cx - w / 2 + 14, by)], body)
    if liq: b += poly([(cx - w / 2 + 3, by - h + 16), (cx + w / 2 - 3, by - h + 16), (cx + w / 2 - 15, by - 3), (cx - w / 2 + 15, by - 3)], liq)
    return b
def pot(cx, by, w=200, h=130, f=STEEL, liq=None):
    b = rect(cx - w / 2, by - h, w, h, f, 14) + rect(cx - w / 2 - 22, by - h + 14, 28, 14, f, 6) + rect(cx + w / 2 - 6, by - h + 14, 28, 14, f, 6)
    if liq: b += f'<rect x="{cx-w/2+8}" y="{by-h+22}" width="{w-16}" height="{h-36}" rx="8" fill="{liq}"/>'
    return b
def tawa(cx, y, w=300, f=DARK):
    return el(cx, y, w / 2, 26, f) + rect(cx + w / 2 - 10, y - 9, 120, 18, WOOD, 8)
def stove(cx, y, w=300):
    return rect(cx - w / 2, y, w, 60, '#8f8f98', 10) + ''.join(flame(cx + k * w / 6, y - 2, .45) for k in (-1, 0, 1))
def therm(x, y, h, lvl, col=RED):
    return rect(x - 10, y, 20, h, '#ffffff', 10) + rect(x - 5, y + h - lvl, 10, lvl, col, 3) + circ(x, y + h + 10, 17, col)
def spoon(x1, y1, x2, y2, col=STEEL, w=14, bowl=True):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    b = f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke-width:{w+8}"/><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return b + (el(x2, y2, 30, 20, col, a) if bowl else '')
def ball(cx, cy, r=15, f='#8ea0b8'): return circ(cx, cy, r, f)
def lattice(x0, y0, nx, ny, d=50, f='#8ea0b8', r=15):
    return ''.join(ball(x0 + i * d, y0 + j * d, r, f) for i in range(nx) for j in range(ny))
def bowl(cx, by, w=200, h=70, liq=None, f='#f5f0e6'):
    b = f'<path class="o" d="M{cx-w/2},{by-h} Q{cx-w/2+10},{by} {cx},{by} Q{cx+w/2-10},{by} {cx+w/2},{by-h} Z" fill="{f}"/>'
    if liq: b += f'<path d="M{cx-w/2+6},{by-h+16} L{cx+w/2-6},{by-h+16} Q{cx+w/2-18},{by-4} {cx},{by-4} Q{cx-w/2+18},{by-4} {cx-w/2+6},{by-h+16}Z" fill="{liq}"/>'
    return b
def cube(x, y, s=44, f=ICE): return rect(x - s / 2, y - s / 2, s, s, f, 8) + thin(x - s * .25, y - s * .2, x - s * .05, y - s * .2, '#fff', 4)
def table(y=420): return rect(40, y, 720, 26, BROWN, 6) + rect(90, y + 26, 20, 120, BROWN, 4) + rect(690, y + 26, 20, 120, BROWN, 4)
def lamp(cx, cy, r=36, on=True):
    return (circ(cx, cy, r + 22, '#fff0a8') if on else '') + circ(cx, cy, r, '#ffe16a' if on else '#e8e8e8') + rect(cx - 16, cy + r - 4, 32, 26, STEEL, 4)
def earth(x, y, r=60): return circ(x, y, r, '#4aa3df') + path(f'M{x-30},{y-30} q20,-12 34,4 q-6,24 -28,20Z M{x+10},{y+10} q24,-6 30,16 q-20,18 -34,-4Z', '#7ab648')
def lbl(x, y, s, c='s'): return T(x, y, s, c)
def roof_house(x, y, roof, w=220):
    return rect(x - w / 2, y, w, 130, '#f3e3c0', 6) + poly([(x - w / 2 - 14, y), (x, y - 70), (x + w / 2 + 14, y)], roof) + rect(x - 22, y + 56, 44, 74, BROWN, 4)

# ---------------- heat moves L5
put(A, 'term.0', title('Heat goes from tawa to batter') + stove(400, 480) + tawa(400, 400, 360) + el(380, 384, 110, 16, '#f6e3a8')
    + ''.join(wavy(250 + k * 70, 380, 250 + k * 70, 300, RED, 6) for k in range(0, 4)) + lbl(400, 570, 'Hot tawa  →  dosa batter'))
put(A, 'term.5', title('The tawa passes its energy on') + stove(300, 470) + tawa(300, 390, 330) + el(300, 374, 100, 14, '#f6e3a8')
    + wavy(420, 370, 620, 300, RED) + lbl(660, 280, 'energy', 't') + lbl(300, 570, 'Hot tawa  →  dosa'))
put(A, 'term.1', title('Hot tea, cold water') + cup(220, 440, 150, 150, '#c9803a') + cup(580, 440, 150, 150, '#9ad4ee')
    + ''.join(dot(x, y, 8, '#7a2a10') + thin(x, y, x + 34, y - 20, RED, 4) for x, y in scat(4, 170, 230, 320, 400))
    + ''.join(dot(x, y, 8, '#1d5d8f') + thin(x, y, x + 8, y - 4, COOL, 3) for x, y in scat(4, 530, 600, 320, 400))
    + lbl(220, 500, 'Hot tea', 't') + lbl(220, 535, 'particles move fast') + lbl(580, 500, 'Cold water', 't') + lbl(580, 535, 'particles move slowly'))
put(A, 'term.7', title('Hot air rises') + stove(400, 480) + tawa(400, 410, 320) + ''.join(wavy(300 + k * 100, 370, 300 + k * 100, 180, RED, 8) for k in range(3)) + lbl(400, 575, 'Warm air carries heat up'))
put(A, 'term.8', title('Warm air rises from tea') + table(430) + cup(400, 430, 170, 150, '#c9803a') + ''.join(wavy(350 + k * 50, 260, 350 + k * 50, 120, RED, 9, 34) for k in range(3)) + lbl(400, 580, 'Warm air goes up'))
put(A, 'term.9', title('Stirring makes the liquid move') + pot(400, 440, 320, 170, STEEL, '#e9b04a') + spoon(430, 250, 480, 400, WOOD, 12, False)
    + path('M290,300 q110,-40 220,0', 'none', 3, RED, 'marker-end="url(#a)"') + path('M510,350 q-110,40 -220,0', 'none', 3, RED, 'marker-end="url(#a)"') + lbl(400, 540, 'Pushed round: forced convection'))
put(A, 'term.11', title('Sunlight comes as rays') + sun(130, 130, 55) + ''.join(thin(190, 150 + k * 10, 640, 330 + k * 60, '#f2a516', 5) for k in range(0, 4)) + earth(670, 420, 80) + lbl(400, 560, 'Rays of the Sun reach the Earth'))
put(A, 'term.12', title('Ripples spread out') + rect(40, 100, 720, 420, '#7cc4ee', 40) + ''.join(f'<circle cx="400" cy="320" r="{r}" fill="none" stroke="#fff" stroke-width="6"/>' for r in (30, 90, 150, 210)) + dot(400, 320, 8, INK) + lbl(400, 570, 'Waves travel outwards'))
put(A, 'term.13', title('Light travels as waves') + sun(110, 300, 55) + wl(sine(190, 300, 360, 30, 60), YEL, 6) + wl(sine(190, 300, 360, 30, 60), '#f2a516', 3) + earth(670, 300, 75) + lbl(400, 480, 'Electromagnetic waves') + lbl(400, 520, 'Sun  →  Earth'))
put(A, 'term.14', title('A remote sends infrared') + rect(60, 200, 130, 240, '#3a3f55', 20) + ''.join(circ(125, 240 + k * 50, 14, c) for k, c in enumerate((RED, YEL, GREEN, BLUE)))
    + rect(520, 190, 230, 170, '#2a2f45', 10) + rect(534, 204, 202, 142, '#9ad4ee', 6) + rect(600, 360, 70, 22, STEEL, 4)
    + ''.join(f'<path d="M{225+k*30},{330-k*0} q-20,-30 0,-60 M0,0" fill="none"/>' for k in ()) + ''.join(wl([(215 + i, 320 - 0.0 * i + 22 * math.sin(i / 14 + k)) for i in range(0, 270, 5)], RED, 4) for k in (0, 2.5))
    + lbl(125, 480, 'Remote') + lbl(635, 420, 'Television') + lbl(400, 560, 'Infrared flashes, which we cannot see'))
put(A, 'term.15', title('A prism splits sunlight') + poly([(300, 400), (400, 190), (500, 400)], '#cfeaf5') + thin(60, 260, 345, 320, '#fff', 14) + thin(60, 260, 345, 320, '#f2a516', 5)
    + ''.join(thin(455, 330, 740, 270 + k * 34, c, 12) for k, c in enumerate((RED, ORG, YEL, GREEN, BLUE, '#7a4fc1'))) + lbl(130, 230, 'Sunlight') + lbl(400, 540, 'A rainbow of colours'))
put(A, 'term.16', title('A rainbow is the spectrum') + ''.join(f'<path d="M{100+k*20},470 A{300-k*20},{300-k*20} 0 0 1 {700-k*20},470" fill="none" stroke="{c}" stroke-width="22"/>' for k, c in enumerate((RED, ORG, YEL, GREEN, BLUE, '#7a4fc1'))) + ground(470, '#9bd06b') + lbl(400, 560, 'Red outside, violet inside'))
put(A, 'term.17', title('Red waves are longer than blue') + wl(sine(60, 200, 680, 50, 240), RED, 8) + wl(sine(60, 400, 680, 50, 80), BLUE, 8)
    + lbl(120, 130, 'Red: long', 't') + lbl(120, 330, 'Blue: short', 't') + lbl(400, 560, 'Same height, different length'))
put(A, 'term.18', title('Steel spoon: heat travels fast') + pot(400, 470, 340, 170, '#8f8f98', '#e9b04a') + spoon(480, 120, 340, 440, STEEL, 16)
    + ''.join(wavy(310 + k * 36, 370 - k * 70, 460 + k * 8 - 20, 330 - k * 66, RED, 4, 20) for k in range(0)) + wavy(360, 400, 450, 190, RED, 5, 22) + circ(490, 110, 36, '#f27a5a') + lbl(600, 130, 'hot handle') + lbl(400, 570, 'Steel is a good conductor'))
put(A, 'term.19', title('Wooden spoon: handle stays cool') + pot(400, 470, 340, 170, '#8f8f98', '#e9b04a') + spoon(480, 120, 340, 440, WOOD, 16)
    + wavy(360, 420, 385, 340, RED, 4, 20) + circ(490, 110, 36, '#9ad4ee') + lbl(620, 130, 'cool handle') + lbl(400, 570, 'Wood is an insulator'))
put(A, 'term.6', title('A steel spoon in hot dal') + pot(400, 470, 340, 170, '#8f8f98', '#e0a030') + spoon(480, 120, 340, 440, STEEL, 16) + circ(490, 110, 36, '#f27a5a') + wavy(360, 400, 450, 190, RED, 5, 22) + lbl(400, 570, 'Soon the handle feels hot'))
put(A, 'term.20', title('Almost nothing between') + sun(90, 300, 55) + earth(710, 300, 62) + rect(170, 200, 460, 200, '#2a2f45', 10) + ''.join(dot(200 + k * 60, 220 + (k * 37) % 160, 3, '#fff') for k in range(8))
    + wl(sine(200, 300, 400, 20, 70), YEL, 5) + lbl(400, 440, 'Space is almost empty (a vacuum)') + lbl(400, 480, 'yet the Sun’s heat still arrives'))
put(A, 'term.21', title('Flask keeps tea hot') + path('M290,110 L510,110 L510,500 Q510,540 470,540 L330,540 Q290,540 290,500Z', STEEL) + path('M314,130 L486,130 L486,490 Q486,516 460,516 L340,516 Q314,516 314,490Z', '#ffffff')
    + rect(322, 260, 156, 250, '#c9803a', 8) + rect(300, 80, 200, 34, RED, 8) + wavy(400, 250, 400, 150, RED, 6) + lbl(400, 580, 'Gap between two walls: no easy path for heat') + lbl(640, 210, 'empty gap') + thin(570, 205, 492, 205, INK, 3))
put(A, 'term.22', title('Shiny foil bounces heat back') + sun(110, 130, 50) + thin(170, 160, 400, 380, '#f2a516', 6) + thin(400, 380, 660, 170, '#f2a516', 6) + poly([(250, 400), (560, 400), (590, 430), (220, 430)], '#e8ecf2') + lbl(400, 480, 'Foil') + lbl(400, 540, 'Rays reflect off the shiny side'))
put(A, 'term.28', title('Drops on a cold tumbler') + cup(400, 480, 190, 300, '#bfe3f5', None, False)
    + ''.join(drop(x, y, .5) for x, y in scat(9, 330, 470, 250, 430)) + lbl(400, 540, 'Vapour in the air condenses on the cold steel'))
put(A, 'term.29', title('Steam is drops, the gap is vapour') + table(450) + cup(400, 450, 170, 150, '#c9803a')
    + ''.join(circ(x, y, 10, '#ffffff') for x, y in scat(8, 340, 470, 110, 200)) + lbl(640, 300, 'clear gap: vapour') + thin(535, 290, 480, 290, INK, 3)
    + lbl(640, 170, 'white cloud: drops') + thin(535, 160, 480, 160, INK, 3) + lbl(400, 580, 'Vapour cools and turns to drops'))
put(A, 'term.30', title('Dew on the grass') + rect(0, 380, 800, 220, '#9bd06b', 0) + ''.join(thin(30 + k * 38, 560, 40 + k * 38, 420 - (k * 17) % 50, '#5fae4a', 7) + circ(40 + k * 38, 420 - (k * 17) % 50, 7, '#bfe3f5') for k in range(20)) + sun(660, 160, 40) + lbl(300, 180, 'A clear morning', 't') + lbl(400, 585, 'Cool grass: water drops form'))
put(A, 'term.31', title('Frost coats a leaf') + el(400, 320, 230, 120, '#8fcf7a', -15) + thin(190, 395, 610, 245, INK, 4) + ''.join(thin(x, y, x + 14, y - 30, '#fff', 5) + thin(x, y, x - 12, y + 26, '#fff', 5) for x, y in scat(14, 270, 540, 250, 380)) + lbl(400, 540, 'Ice crystals on a cold night'))
put(A, 'term.32', title('Fizz: gas leaves the drink') + cup(400, 500, 200, 340, '#bfe3f5', '#f0b04a', False) + ''.join(circ(x, y, 7 + k % 3 * 3, '#fff') for k, (x, y) in enumerate(scat(14, 330, 470, 210, 470))) + lbl(400, 560, 'Carbon dioxide bubbles up and out'))
put(A, 'term.25', title('9 watts = 9 joules a second') + lamp(300, 250, 70) + lbl(300, 400, '9 W', 't') + lbl(560, 260, '9 joules', 't') + lbl(560, 300, 'every second') + lbl(400, 520, 'Electrical energy used each second'))
put(A, 'expl.0', title('Three ways heat leaves a hot tumbler') + table(450) + cup(400, 450, 170, 200, '#c9ced8', '#c9803a', False)
    + ''.join(arrow(340 + k * 60, 454, 340 + k * 60, 490) for k in range(3)) + wavy(360, 235, 360, 100, RED, 8, 34) + wavy(440, 235, 440, 100, RED, 8, 34)
    + wavy(300, 340, 140, 340, RED) + wavy(500, 340, 660, 340, RED) + lbl(130, 300, 'all round') + lbl(670, 300, 'all round') + lbl(400, 565, 'Into the table, rising up, and all round'))
put(A, 'expl.3', title('Two kinds of convection') + pot(210, 450, 260, 200, STEEL, '#e9b04a') + pot(590, 450, 260, 200, STEEL, '#e9b04a')
    + path('M130,330 q80,-50 160,0', 'none', 3, RED, 'marker-end="url(#a)"') + path('M290,380 q-80,40 -160,0', 'none', 3, BLUE, 'marker-end="url(#a)"')
    + spoon(650, 150, 600, 380, WOOD, 12, False) + path('M500,330 q90,-50 180,0', 'none', 3, RED, 'marker-end="url(#a)"') + path('M680,390 q-90,50 -180,0', 'none', 3, RED, 'marker-end="url(#a)"')
    + lbl(210, 520, 'natural: slow loops', 't') + lbl(590, 520, 'forced: stirred', 't'))
put(A, 'expl.9', title('Heat crosses empty space') + sun(90, 270, 55) + earth(700, 270, 60) + rect(170, 190, 460, 160, '#2a2f45', 10)
    + wavy(190, 270, 600, 270, YEL, 14, 60) + lbl(400, 400, '15 crore km, about 8 minutes') + path('M650,420 L760,420 L750,470 L660,470Z', DARK) + lbl(705, 510, 'dark pot') + lbl(400, 560, 'The arrows end in a dark pot on Earth'))
put(A, 'expl.11', title('Some heat is turned back down') + rect(0, 480, 800, 120, '#4aa3df', 0) + rect(0, 120, 800, 90, '#e4f4fb', 0) + lbl(70, 175, 'air') + lbl(700, 545, 'Earth')
    + ''.join(thin(160 + k * 160, 90, 190 + k * 160, 470, '#f2a516', 6) for k in range(3)) + wavy(300, 470, 300, 260, RED, 7) + wavy(560, 470, 560, 230, RED, 7) + wavy(430, 230, 430, 400, RED, 7)
    + ''.join(circ(250 + k * 150, 170, 12, '#8f8f98') for k in range(4)) + lbl(400, 560, 'Yellow in, red out, some sent back'))
put(A, 'expl.12', title('Clear night, cloudy night') + rect(0, 70, 400, 530, '#1f2a55', 0) + rect(400, 70, 400, 530, '#3a4a70', 0) + ground(480, '#7ab6a0') + ''.join(circ(60 + k * 110, 120 + (k * 41) % 60, 4, '#fff') for k in range(4))
    + ''.join(thin(40 + k * 20, 480, 40 + k * 20, 465, '#fff', 4) for k in range(18)) + ''.join(wavy(70 + k * 100, 470, 70 + k * 100, 190, RED, 6) for k in range(4))
    + el(600, 190, 150, 55, '#d8dde8') + el(500, 215, 80, 40, '#d8dde8') + ''.join(wavy(480 + k * 80, 470, 480 + k * 80, 270, RED, 6) for k in range(3)) + ''.join(wavy(520 + k * 80, 250, 520 + k * 80, 340, RED, 6) for k in range(0))
    + lbl(200, 560, 'Clear: heat escapes, frost') + lbl(600, 560, 'Cloudy: heat held, no frost'))
put(A, 'story.2', title('Which saucer dries last?') + ground(430, '#9bd06b') + ''.join(el(150 + k * 250, 420, 80, 20, STEEL) + el(150 + k * 250, 414, 66, 12, '#7cc4ee') for k in range(3))
    + sun(120, 130, 38) + rect(280, 280, 20, 150, BROWN, 3) + el(340, 240, 130, 60, '#5fae4a') + poly([(555, 280), (715, 280), (730, 300), (540, 300)], '#fff') + thin(560, 300, 550, 410, BROWN, 6) + thin(710, 300, 720, 410, BROWN, 6)
    + lbl(150, 500, 'open') + lbl(400, 500, 'under a tree') + lbl(640, 500, 'under newspaper'))
put(A, 'setup.e1.0', title('Two bowls and a lid') + table(420) + bowl(190, 420, 200, 80, '#7cc4ee') + bowl(430, 420, 200, 80, '#7cc4ee') + el(660, 412, 70, 12, '#d9d9e0') + lbl(190, 480, 'still') + lbl(430, 480, 'stirred') + lbl(660, 480, 'air') + lbl(400, 570, 'Same amount of room water'))
put(A, 'setup.e2.0', title('Three boxes, one cube each') + table(430) + ''.join(rect(90 + k * 230, 340, 170, 90, '#e9edf3', 10) + cube(175 + k * 230, 385) for k in range(3)) + lbl(400, 560, 'Put one ice cube in each box'))
put(A, 'setup.e2.1', title('Cloth, foil, bare') + table(430) + rect(80, 330, 190, 100, '#d9826a', 12) + rect(305, 330, 190, 100, '#e8ecf2', 12) + rect(530, 330, 190, 100, '#e9edf3', 10)
    + ''.join(thin(95 + k * 28, 340, 95 + k * 28, 425, '#b05a45', 3) for k in range(6)) + lbl(175, 300, 'thick cloth') + lbl(400, 300, 'foil') + lbl(625, 300, 'bare') + lbl(400, 565, 'Wrap two, leave one bare'))
put(A, 'term.3', title('Iron atoms in rows') + spoon(60, 520, 300, 320, STEEL, 16) + circ(560, 300, 190, '#fff6e0') + lattice(450, 190, 5, 5, 55, '#8ea0b8', 18) + thin(300, 320, 420, 300, INK, 3) + lbl(400, 570, 'Zoom in: atoms packed in rows'))
put(A, 'term.4', title('Loose electrons carry heat') + rect(60, 200, 680, 200, '#e9edf3', 14) + lattice(110, 240, 8, 3, 80, '#8ea0b8', 22) + ''.join(dot(130 + (k * 97) % 560, 220 + (k * 53) % 160, 7, '#f2a516') for k in range(14)) + wavy(100, 450, 700, 450, RED, 6) + lbl(400, 520, 'Free electrons zip along with the heat'))

# ---------------- heat L5
def flask(): 
    return (path('M290,110 L510,110 L510,500 Q510,540 470,540 L330,540 Q290,540 290,500Z', STEEL) + path('M314,130 L486,130 L486,490 Q486,516 460,516 L340,516 Q314,516 314,490Z', '#ffffff')
            + rect(322, 260, 156, 250, '#c9803a', 8) + rect(300, 80, 200, 34, RED, 8))
def spoon_pot(handle, knob, arrows):
    return pot(400, 470, 340, 170, '#8f8f98', '#e9b04a') + spoon(480, 120, 340, 440, handle, 16) + circ(490, 110, 36, knob) + (wavy(360, 400, 450, 190, RED, 5, 22) if arrows else '')
def thermo_cup(tag, lvl):
    return cup(330, 470, 220, 260, '#bfe3f5', '#7cc4ee', False) + therm(360, 140, 260, lvl) + rect(520, 200, 130, 70, '#fff', 10) + lbl(585, 248, tag, 't') + thin(520, 235, 450, 235, INK, 3)
put(B, 'term.1', title('A thermometer in a cup') + thermo_cup('28 °C', 110) + lbl(400, 570, 'The number tells how hot'))
put(B, 'term.2', title('A thin glass thermometer') + thermo_cup('30 °C', 130) + lbl(400, 570, 'It sits in the water'))
put(B, 'term.3', title('Heat moves up the handle') + spoon_pot(STEEL, '#f27a5a', True) + lbl(400, 570, 'A spoon in a hot pot'))
put(B, 'term.4', title('Heat goes through a steel pan') + stove(400, 500, 380) + rect(190, 400, 420, 40, STEEL) + rect(190, 330, 14, 70, STEEL, 3) + rect(596, 330, 14, 70, STEEL, 3) + rect(204, 380, 392, 20, '#e9b04a', 3)
    + ''.join(wavy(240 + k * 80, 485, 240 + k * 80, 445, RED, 4, 14) for k in range(5)) + lbl(400, 300, 'quick through the base') + lbl(400, 585, 'Steel: heat gets through fast'))
put(B, 'term.5', title('A wooden handle blocks heat') + stove(300, 500, 340) + rect(130, 400, 340, 36, STEEL) + rect(470, 410, 230, 22, WOOD, 8) + wavy(340, 396, 460, 396, RED, 5, 18) + thin(474, 370, 474, 425, RED, 8) + lbl(580, 480, 'wood') + lbl(400, 585, 'Heat stops in the handle'))
put(B, 'term.6', title('Steel, wood, plastic') + ''.join(rect(150 + k * 220, 180, 28, 300, c, 12) + el(164 + k * 220, 160, 44, 56, c) for k, c in enumerate((STEEL, WOOD, '#e86a8a'))) + lbl(164, 540, 'steel') + lbl(384, 540, 'wood') + lbl(604, 540, 'plastic'))
put(B, 'term.12', title('Free electrons between atoms') + lattice(150, 230, 6, 3, 100, '#8ea0b8', 26) + ''.join(dot(x, y, 8, '#f2a516') for x, y in scat(18, 150, 650, 205, 430)) + lbl(400, 540, 'Atoms stay; loose electrons move'))
put(B, 'term.13', title('Copper and wood') + rect(120, 280, 560, 90, '#d9824a', 10) + rect(120, 450, 560, 90, WOOD, 10) + ''.join(barrow(130, 325, 300, 325, RED, 26) for _ in (0,)) + barrow(130, 495, 190, 495, RED, 10)
    + lbl(400, 260, 'copper: big arrow, heat flows well', 's') + lbl(400, 440, 'wood: small arrow', 's'))
put(B, 'term.15', title('Wool traps air') + rect(100, 120, 600, 380, '#f3e3c0', 30) + ''.join(path(f'M{130+r*70},{150+q*60} q30,40 60,0 q30,-40 60,0', 'none', 12, '#e8e0d0') + path(f'M{130+r*70},{150+q*60} q30,40 60,0 q30,-40 60,0', 'none', 4, '#c9b8a0') for r in range(0, 8, 2) for q in range(6)) + ''.join(circ(x, y, 13, '#bfe3f5') for x, y in scat(8, 150, 650, 190, 440)) + lbl(400, 560, 'Blue: tiny pockets of still air'))
put(B, 'term.16', title('Thermocol box for ice cream') + table(450) + rect(130, 290, 300, 160, '#ffffff', 10) + rect(120, 260, 320, 36, '#f4f4f4', 8) + rect(500, 340, 150, 110, '#f4a6b8', 10) + rect(490, 320, 170, 28, '#ffffff', 8)
    + lbl(280, 240, 'thermocol box') + lbl(575, 300, 'ice cream') + lbl(400, 580, 'Thermocol is a poor conductor'))
put(B, 'term.20', title('A flask cut open') + flask() + lbl(640, 210, 'empty gap') + thin(570, 205, 492, 205, INK, 3) + lbl(400, 580, 'Nothing between the walls'))
put(B, 'term.21', title('Inside a steel flask') + flask() + lbl(640, 210, 'double wall') + thin(570, 205, 492, 205, INK, 3) + lbl(400, 580, 'Two walls with a gap between'))
put(B, 'term.22', title('Foil bounces rays back') + sun(110, 130, 50) + thin(170, 160, 400, 380, '#f2a516', 6) + thin(400, 380, 660, 170, '#f2a516', 6) + poly([(250, 400), (560, 400), (590, 430), (220, 430)], '#e8ecf2') + lbl(400, 480, 'Foil') + lbl(400, 540, 'Rays bounce off the shiny side'))
put(B, 'term.29', title('A wall with a hollow gap') + ''.join(rect(120 + k * 90, 150 + j * 80, 80, 70, '#d9826a', 4) for k in range(7) for j in (0, 3)) + rect(120, 230, 620, 150, '#fff6e0', 0) + thin(120, 230, 740, 230, INK, 4) + thin(120, 380, 740, 380, INK, 4)
    + ''.join(rect(120 + k * 40, 230, 4, 150, '#d9826a', 0) for k in range(0)) + lbl(430, 310, 'hollow gap of air') + lbl(400, 560, 'Bricks on edge'))
put(B, 'term.30', title('Two panes with a gap') + rect(280, 100, 20, 400, '#bfe3f5', 4) + rect(500, 100, 20, 400, '#bfe3f5', 4) + rect(300, 100, 200, 400, '#fff6e0', 0) + lbl(400, 300, 'air gap', 't') + wavy(120, 300, 270, 300, RED) + lbl(150, 250, 'hot') + lbl(650, 250, 'cool') + wavy(530, 300, 680, 300, '#e9a090', 3, 20) + lbl(400, 570, 'Double glazing slows the heat'))
put(B, 'term.31', title('A vial in a cool box') + rect(130, 200, 540, 320, '#2f7fc1', 24) + rect(160, 230, 480, 260, '#e7f2fa', 14) + rect(180, 260, 80, 170, ICE, 8) + rect(540, 260, 80, 170, ICE, 8) + rect(370, 300, 60, 130, '#ffffff', 10) + rect(372, 340, 56, 88, '#e8593b', 6) + rect(366, 290, 68, 18, GOLD, 4)
    + lbl(220, 458, 'ice pack') + lbl(580, 458, 'ice pack') + lbl(400, 570, 'The vaccine stays cold'))
put(B, 'term.35', title('Energy leaves the cup') + cup(300, 440, 200, 190, '#e9edf3', '#c9803a') + wavy(400, 310, 640, 230, RED) + lbl(600, 200, 'energy', 't') + lbl(400, 540, 'Hot cup, cooler room'))
put(B, 'term.37', title('Particles jiggle') + spoon(60, 480, 700, 280, STEEL, 20, False) + ''.join(circ(150 + k * 90, 430 - k * 28 - 40, 22, '#8ea0b8') + thin(150 + k * 90 - 38, 420 - k * 28, 150 + k * 90 - 28, 420 - k * 28 - 6, INK, 3) + thin(150 + k * 90 + 38, 420 - k * 28 - 70, 150 + k * 90 + 28, 420 - k * 28 - 66, INK, 3) for k in range(6)) + lbl(400, 560, 'Tiny balls shaking in place'))
put(B, 'term.38', title('A layer on the roof') + roof_house(400, 330, '#e8593b') + poly([(275, 330), (400, 255), (525, 330), (525, 350), (275, 350)], '#fff') + lbl(400, 230, 'white reflective layer') + lbl(400, 560, 'It sends sunlight back'))
put(B, 'term.40', title('Equal angles') + poly([(130, 400), (680, 400), (710, 440), (100, 440)], '#e8ecf2') + thin(400, 150, 400, 400, GREY, 3) + thin(160, 130, 400, 400, '#f2a516', 6) + thin(400, 400, 640, 130, '#f2a516', 6) + lbl(150, 110, 'ray in') + lbl(650, 110, 'ray out') + lbl(400, 500, 'Same angle in and out'))
put(B, 'term.41', title('Steam pushes outwards') + rect(240, 280, 320, 190, STEEL, 20) + rect(230, 260, 340, 40, '#8f8f98', 10) + circ(400, 240, 22, DARK) + rect(190, 330, 50, 20, DARK, 6)
    + ''.join(arrow(400, 380, 400 + dx, 380 + dy) for dx, dy in ((-100, 0), (100, 0), (0, -60), (0, 60))) + lbl(400, 540, 'Pressure cooker: steam pushes on every side'))
put(B, 'term.18', title('Hot water rises, cool sinks') + pot(400, 470, 340, 280, STEEL, '#9ad4ee') + stove(400, 480, 340) + path('M400,400 L400,260 q0,-30 -80,-30', 'none', 3, RED, 'marker-end="url(#a)"') + path('M400,260 q60,-30 80,0 L480,400', 'none', 3, BLUE, 'marker-end="url(#a)"') + lbl(400, 570, 'Curling round and round'))
put(B, 'expl.4', title('Heat passing along a metal rod') + rect(60, 220, 680, 200, '#e9edf3', 14) + rect(60, 220, 120, 200, '#f6c4b8', 14) + rect(620, 220, 120, 200, '#bfe3f5', 14) + lattice(110, 260, 8, 3, 85, '#8ea0b8', 22)
    + ''.join(dot(x, y, 7, '#f2a516') for x, y in scat(14, 100, 700, 240, 400)) + wavy(100, 470, 700, 470, RED, 6) + lbl(120, 190, 'hot end') + lbl(680, 190, 'cold end') + lbl(400, 540, 'Loose electrons stream towards the cold end'))
put(B, 'expl.11', title('White roof, dark roof') + sun(400, 110, 40) + roof_house(210, 330, '#f4f4f4') + roof_house(590, 330, '#4a4a55') + rect(250, 380, 16, 60, '#fff') + rect(550, 380, 16, 60, '#fff')
    + thin(300, 150, 225, 262, '#f2a516', 5) + thin(225, 262, 140, 200, '#f2a516', 5) + thin(500, 150, 585, 262, '#f2a516', 5) + lbl(210, 520, 'bounces off', 't') + lbl(590, 520, 'soaks in', 't') + lbl(210, 560, 'cooler inside') + lbl(590, 560, 'hotter inside'))
put(B, 'story.2', title('Ice in a gunny sack') + rect(120, 300, 560, 30, BROWN, 6) + circ(200, 350, 28, DARK) + circ(600, 350, 28, DARK) + rect(150, 250, 220, 50, '#c9ced8', 6) + el(260, 235, 90, 28, ICE) + rect(420, 230, 220, 70, '#c9a46a', 14) + el(470, 220, 60, 30, ICE) + lbl(260, 180, 'bare ice', 's') + lbl(530, 180, 'in gunny sack') + lbl(400, 560, 'Which stays solid longer?'))
put(B, 'setup.e1.1', title('Three cubes, three surfaces') + table(430) + rect(80, 400, 200, 30, STEEL, 4) + rect(300, 400, 200, 30, WOOD, 4) + rect(520, 400, 200, 30, '#e86a8a', 4) + cube(180, 370) + cube(400, 370) + cube(620, 370) + rect(330, 160, 140, 90, '#2a2f45', 14) + lbl(400, 218, '0:00', 't') + lbl(180, 480, 'steel') + lbl(400, 480, 'wood') + lbl(620, 480, 'plastic'))
put(B, 'setup.e2.0', title('Three bowls of water') + table(430) + bowl(160, 430, 200, 80, '#9ad4ee') + bowl(400, 430, 200, 80, '#7cc4ee') + bowl(640, 430, 200, 80, '#f0b090') + rect(300, 540, 200, 30, '#fff', 6) + lbl(160, 500, 'cold') + lbl(400, 500, 'room') + lbl(640, 500, 'warm') + lbl(400, 562, 'towel', 's'))

# ---------------- sources and saving L5
def panel(cx, cy, w=200, h=110, rot=0):
    b = poly([(-w / 2 + 20, -h / 2), (w / 2 + 20, -h / 2), (w / 2 - 20, h / 2), (-w / 2 - 20, h / 2)], '#2f6fb5')
    b += ''.join(thin(-w / 2 + 20 + k * w / 4 - k * 10, -h / 2, -w / 2 - 20 + k * w / 4 + k * 10 - 10 + 10, h / 2, '#bfe3f5', 2) for k in range(1, 4)) + thin(-w / 2, 0, w / 2, 0, '#bfe3f5', 2)
    return g(b, cx, cy, 1, rot)
def turbine(cx, by, h=220, rot=0):
    b = poly([(cx - 8, by), (cx + 8, by), (cx + 3, by - h), (cx - 3, by - h)], '#f4f4f4')
    for k in range(3):
        a = math.radians(rot + k * 120); b += f'<line class="o" x1="{cx}" y1="{by-h}" x2="{cx + math.sin(a) * h * .55}" y2="{by - h - math.cos(a) * h * .55}" style="stroke-width:7"/>'
    return b + circ(cx, by - h, 9, '#f4f4f4')
def fan(cx, cy, r=70):
    return ''.join(el(cx + math.cos(math.radians(a)) * r * .5, cy + math.sin(math.radians(a)) * r * .5, r * .5, r * .2, '#d9826a', a) for a in (0, 120, 240)) + circ(cx, cy, r * .18, STEEL)
def cyl(x, by, f=RED):
    return rect(x - 40, by - 140, 80, 140, f, 22) + rect(x - 14, by - 164, 28, 26, STEEL, 4) + rect(x - 24, by - 176, 48, 14, STEEL, 4)
def station(x, by, s=1):
    b = rect(-120, -90, 240, 90, '#c9ced8', 4)
    for cx in (-70, -10): b += rect(cx - 12, -230, 24, 140, '#8f8f98', 3)
    b += poly([(30, 0), (50, -130), (110, -130), (130, 0)], '#f4f4f4') + poly([(30, 0), (130, 0), (126, -20), (34, -20)], '#e0e0e8')
    return g(b, x, by, s)
def bulb(cx, cy, kind='fil'):
    b = circ(cx, cy, 52, '#fff3b0') if kind != 'led' else el(cx, cy, 52, 46, '#fff3b0')
    if kind == 'fil': b += path(f'M{cx-18},{cy+40} L{cx-18},{cy-4} q9,-26 18,0 q9,-26 18,0 L{cx+18},{cy+40}', 'none', 3, '#e8761e')
    if kind == 'cfl': b = path(f'M{cx-34},{cy+50} L{cx-34},{cy-20} q0,-40 34,-40 q34,0 34,40 L{cx+34},{cy+50}Z', '#f4f4f4') + ''.join(thin(cx - 34, cy - 30 + k * 18, cx + 34, cy - 22 + k * 18, '#c9ced8', 5) for k in range(5))
    if kind == 'led': b += ''.join(circ(cx - 20 + k * 20, cy - 4, 5, '#f2c500') for k in range(3))
    return b + rect(cx - 30, cy + 48, 60, 40, '#c9ced8', 6) + (rect(cx - 30, cy + 48, 60, 22, '#e8ecf2', 6) if kind == 'led' else '')
def hill(): return poly([(0, 470), (160, 330), (360, 430), (520, 300), (800, 470), (800, 600), (0, 600)], '#7ab648')
def coal(cx, cy, s=1): return g(poly([(-70, 30), (-50, -30), (0, -50), (60, -30), (80, 30), (20, 50)], '#2f2f38'), cx, cy, s)
put(C, 'term.2', title('Gas, wood, rice') + ground(470, '#c9b17a') + cyl(160, 470) + rect(300, 350, 160, 120, '#c9a46a', 16) + ''.join(thin(330 + k * 30, 300 + (k % 2) * 10, 350 + k * 30, 360, BROWN, 9) for k in range(4)) + bowl(620, 470, 200, 80, '#fff') + lbl(160, 530, 'gas cylinder') + lbl(380, 530, 'firewood') + lbl(620, 530, 'rice'))
put(C, 'term.5', title('A panel and the sunrise') + circ(400, 420, 130, '#ffd84a') + hill() + rect(240, 400, 320, 140, '#f3e3c0', 6) + poly([(220, 400), (400, 330), (580, 400)], '#d9826a') + panel(300, 360, 100, 36, -21) + lbl(400, 575, 'Rooftop solar panel'))
put(C, 'term.6', title('Coal burns to ash') + coal(210, 330, 1.7) + lbl(210, 470, 'coal') + arrow(340, 330, 450, 330) + path('M470,380 q80,-50 160,0 l20,0 q10,30 -20,30 l-160,0 q-30,0 -10,-30Z', '#b8b8c0') + lbl(570, 470, 'grey ash') + lbl(400, 560, 'Burning leaves ash behind'))
put(C, 'term.7', title('A fern printed in coal') + poly([(150, 450), (170, 150), (400, 90), (650, 160), (640, 440), (400, 520)], '#2f2f38') + thin(400, 440, 400, 180, '#8f8f98', 5) + ''.join(thin(400, 200 + k * 36, 400 - 70 + k * 6 - 0, 200 + k * 36 + 30, '#8f8f98', 4) + thin(400, 200 + k * 36, 470 - k * 6, 200 + k * 36 + 30, '#8f8f98', 4) for k in range(7)) + lbl(400, 570, 'Plants that lived long ago'))
put(C, 'term.8', title('A goods train of coal') + ground(440, '#c9b17a') + thin(0, 450, 800, 450, INK, 6) + ''.join(rect(40 + k * 250, 340, 230, 80, '#6b4a3a', 6) + poly([(60 + k * 250, 340), (90 + k * 250, 290), (150 + k * 250, 270), (200 + k * 250, 295), (230 + k * 250, 340)], '#2f2f38') + circ(80 + k * 250, 432, 18, DARK) + circ(230 + k * 250, 432, 18, DARK) for k in range(3)) + lbl(400, 540, 'Coal wagons rolling to the power station'))
put(C, 'term.9', title('An oil rig in the sea') + rect(0, 380, 800, 220, '#4aa3df', 0) + rect(240, 250, 320, 40, '#8f8f98', 4) + ''.join(rect(260 + k * 80, 290, 14, 190, STEEL, 2) for k in range(4)) + rect(360, 150, 80, 100, '#d9826a', 4) + poly([(380, 150), (400, 60), (420, 150)], '#c9ced8') + flame(520, 250, .5) + lbl(400, 560, 'Oil comes from below the sea bed'))
put(C, 'term.10', title('A small glass lamp') + circ(400, 380, 120, '#e9f3f8') + rect(350, 230, 100, 60, '#d9e3ea', 8) + thin(400, 230, 400, 200, INK, 5) + flame(400, 190, .6) + el(400, 400, 70, 30, '#f2c500') + lbl(400, 560, 'A steady yellow flame'))
put(C, 'term.11', title('Cylinder and a stove') + ground(470, '#c9b17a') + cyl(160, 470) + rect(300, 400, 360, 70, '#8f8f98', 10) + ''.join(circ(390 + k * 190, 405, 38, DARK) + flame(390 + k * 190, 405, .5) for k in range(2)) + thin(200, 440, 300, 440, INK, 6) + lbl(160, 530, 'cooking gas') + lbl(480, 530, 'two-burner stove'))
put(C, 'term.14', title('A power station') + ground(500, '#c9b17a') + station(260, 500, 1.3) + wavy(190, 190, 190, 110, '#8f8f98', 5, 20) + wavy(290, 190, 290, 110, '#8f8f98', 5, 20) + lbl(400, 570, 'Chimneys and cooling towers'))
put(C, 'term.15', title('Water turns a wheel') + path('M60,260 L740,260 L740,420 L60,420Z', '#7cc4ee') + rect(60, 250, 680, 14, STEEL, 3) + rect(60, 416, 680, 14, STEEL, 3) + ''.join(f'<line class="o" x1="400" y1="340" x2="{400+math.cos(math.radians(a))*70}" y2="{340+math.sin(math.radians(a))*70}" style="stroke-width:12"/>' for a in range(0, 360, 45)) + circ(400, 340, 22, STEEL) + wavy(90, 300, 300, 300, '#fff', 4, 20) + wavy(500, 380, 710, 380, '#fff', 4, 20) + lbl(400, 520, 'Rushing water spins the blades'))
put(C, 'term.25', title('Panels on a school roof') + hill() + rect(180, 340, 440, 160, '#f3e3c0', 6) + poly([(150, 340), (400, 250), (650, 340)], '#d9826a') + panel(290, 305, 100, 34, -22) + panel(510, 305, 100, 34, 22) + rect(375, 420, 50, 80, BROWN, 4) + lbl(400, 570, 'The school makes its own power'))
put(C, 'term.26', title('Wind turbines on a hill') + hill() + ''.join(turbine(x, y + 8, h, r) for x, y, h, r in ((60, 398, 120, 10), (160, 330, 150, 40), (520, 300, 150, 70), (690, 400, 120, 100))) + lbl(400, 575, 'A row of wind turbines'))
put(C, 'term.27', title('A dam and its pipes') + rect(0, 150, 300, 340, '#7cc4ee', 0) + poly([(300, 120), (380, 120), (470, 490), (300, 490)], '#c9ced8') + rect(370, 420, 150, 30, STEEL, 4) + wavy(520, 435, 700, 470, '#4aa3df', 6, 20) + ground(490, '#9bd06b') + lbl(150, 330, 'lake', 't') + lbl(400, 560, 'Water falls through pipes at the foot'))
put(C, 'term.28', title('A field of solar panels') + ground(380, '#9bd06b') + ''.join(panel(130 + c * 180, 440 + r * 70, 130, 44, 0) for r in range(2) for c in range(4)) + lbl(400, 200, '2,000 panels', 't') + lbl(400, 585, 'A solar farm'))
put(C, 'term.31', title('A clay chulha') + ground(480, '#c9b17a') + path('M270,480 L300,330 L500,330 L530,480Z', '#d9826a') + el(400, 330, 100, 20, '#4a4a55') + flame(400, 420, .8) + path('M400,300 q-60,-50 0,-100 q60,-50 0,-100', 'none', 16, '#b8b8c0') + lbl(400, 540, 'Smoke curls up under the roof'))
put(C, 'term.34', title('Bubbles from pond mud') + rect(0, 150, 800, 450, '#7cc4ee', 0) + rect(0, 460, 800, 140, '#7a5a3a', 0) + ''.join(circ(150 + k * 90, 440 - (k * 61) % 220, 9 + k % 3 * 3, '#fff') for k in range(8)) + lbl(400, 130, 'A quiet pond', 't') + lbl(400, 560, 'Gas bubbles rise from the mud', 's'))
put(C, 'term.36', title('Inside an atom') + circ(400, 300, 190, '#fff6e0') + circ(400, 300, 100, '#e9edf3') + dot(400, 300, 12, '#e8593b') + lbl(400, 550, 'A tiny ball with a smaller dot at its centre'))
put(C, 'term.40', title('A fan and a charger') + fan(220, 270, 110) + lbl(220, 430, 'fan: 75 W', 't') + rect(520, 220, 140, 100, '#4a4a55', 14) + rect(660, 262, 40, 14, STEEL, 4) + rect(480, 255, 40, 14, STEEL, 4) + lbl(590, 380, 'charger: 10 W', 't'))
put(C, 'term.41', title('A fan, 13 hours') + fan(260, 300, 120) + circ(580, 300, 100, '#fff') + thin(580, 300, 580, 230, INK, 6) + thin(580, 300, 620, 320, INK, 6) + lbl(580, 450, '13 hours', 't') + lbl(260, 450, 'fan'))
put(C, 'term.42', title('Heat or light?') + bulb(210, 280, 'fil') + wavy(280, 250, 330, 200, RED, 3, 14) + wavy(280, 290, 350, 290, RED, 3, 14) + lbl(210, 440, 'much of it heat') + bulb(590, 280, 'led') + ''.join(thin(590 + math.sin(math.radians(a)) * 75, 280 + math.cos(math.radians(a)) * 75, 590 + math.sin(math.radians(a)) * 150, 280 + math.cos(math.radians(a)) * 150, '#f2c500', 8) for a in (-70, -35, 0, 35, 70)) + lbl(590, 540, 'mostly light'))
put(C, 'term.43', title('A glowing filament') + bulb(400, 270, 'fil') + lbl(400, 480, 'bright thin wire inside the glass'))
put(C, 'term.44', title('A spiral tube lamp') + bulb(400, 280, 'cfl') + lbl(400, 480, 'CFL'))
put(C, 'term.45', title('A small LED bulb') + bulb(400, 280, 'led') + lbl(400, 480, 'LED: stays cool'))
put(C, 'term.47', title('A pressure cooker') + rect(240, 280, 320, 190, STEEL, 20) + rect(230, 260, 340, 40, '#8f8f98', 10) + rect(380, 200, 40, 60, DARK, 4) + el(400, 190, 30, 14, DARK) + rect(180, 340, 60, 20, DARK, 6) + rect(560, 340, 60, 20, DARK, 6) + lbl(400, 540, 'The weight sits on top'))
put(C, 'term.48', title('A carved stone window') + rect(180, 100, 440, 420, '#d9a066', 8) + ''.join(circ(230 + c * 70, 150 + r * 70, 22, CREAM) for c in range(6) for r in range(5)) + wavy(100, 300, 170, 300, BLUE, 4, 18) + wavy(630, 300, 700, 300, BLUE, 4, 18) + lbl(400, 570, 'A cool breeze passes through the holes'))
put(C, 'term.51', title('A high lake and a low lake') + poly([(0, 470), (0, 160), (300, 220), (330, 300), (460, 380), (800, 380), (800, 600), (0, 600)], '#7ab648') + el(140, 190, 130, 34, '#7cc4ee') + el(630, 400, 150, 30, '#7cc4ee') + thin(210, 215, 400, 340, STEEL, 14) + thin(400, 340, 520, 390, STEEL, 14) + lbl(140, 140, 'high lake') + lbl(630, 460, 'low lake') + lbl(400, 570, 'Joined by a pipe'))
put(C, 'term.52', title('Inside the Sun') + circ(400, 310, 230, '#ffd84a') + ''.join(circ(x, y, 12, '#f2a516') for x, y in ((350, 270), (370, 300), (430, 330), (440, 280))) + circ(395, 305, 26, '#e8761e') + lbl(400, 580, 'Tiny dots join into bigger dots'))
put(C, 'term.58', title('A simple solar cooker') + sun(130, 120, 46) + rect(280, 360, 280, 150, '#c9a46a', 10) + poly([(280, 360), (560, 360), (640, 230), (360, 230)], '#e8ecf2') + pot(420, 470, 120, 70, DARK) + thin(180, 150, 400, 290, '#f2a516', 6) + lbl(400, 575, 'Foil lid tilted to the Sun'))
def marble(x, y, r=16, f='#4aa3df'): return circ(x, y, r, f) + thin(x - r * .4, y - r * .4, x - r * .1, y - r * .5, '#fff', 3)
def box(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 10)
def icon_row(items, y):
    return ''.join(g(ic, 80 + k * 128, y) + lbl(80 + k * 128, y + 90, name) + (arrow(80 + k * 128 + 45, y, 80 + k * 128 + 83, y) if k < len(items) - 1 else '') for k, (name, ic) in enumerate(items))
def pylon(x, by): return thin(x, by, x, by - 120, INK, 6) + thin(x - 30, by - 90, x + 30, by - 90, INK, 6) + thin(x - 20, by - 60, x + 20, by - 60, INK, 6) + thin(x - 30, by, x, by - 120, INK, 3) + thin(x + 30, by, x, by - 120, INK, 3)
put(C, 'expl.3', title('The Sun drives three things') + sun(400, 120, 50) + ''.join(barrow(400 + k * 80, 190, 400 + k * 230, 300, '#f2a516', 14) for k in (-1, 0, 1))
    + ground(500, '#9bd06b') + turbine(150, 500, 130, 20) + lbl(150, 560, 'wind') + el(400, 340, 90, 36, '#d8dde8') + rect(300, 440, 200, 60, '#7cc4ee', 6) + lbl(400, 560, 'water to clouds') + ''.join(thin(640 + k * 30, 500, 640 + k * 30, 420 - k % 2 * 20, '#5fae4a', 8) for k in range(-1, 3)) + lbl(670, 560, 'green plants'))
put(C, 'expl.4', title('From coal to a fan') + icon_row([('coal', coal(0, 0, .55)), ('boiler', rect(-35, -40, 70, 80, STEEL, 8) + flame(0, 36, .5)), ('turbine', ''.join(f'<line class="o" x1="0" y1="0" x2="{math.cos(math.radians(a)) * 38}" y2="{math.sin(math.radians(a)) * 38}" style="stroke-width:8"/>' for a in range(0, 360, 60)) + circ(0, 0, 10, STEEL)),
    ('generator', circ(0, 0, 38, '#e9b04a') + path('M-8,-20 L8,-2 L-6,0 L8,20', 'none', 4, INK)), ('wires', g(pylon(0, 40), 0, 0, .7)), ('fan', fan(0, 0, 40))], 300)
    + lbl(400, 480, 'Each step passes the energy on'))
put(C, 'expl.12', title('Fan and air conditioner') + fan(210, 250, 100) + lbl(210, 400, '75 W', 't') + lbl(210, 445, 'one unit: about 13 hours') + rect(450, 170, 300, 130, '#eef0f4', 14) + ''.join(thin(480, 250 + k * 14, 720, 250 + k * 14, STEEL, 4) for k in range(3)) + lbl(600, 400, '1,500 W', 't') + lbl(600, 445, 'one unit: about 40 minutes') + lbl(400, 560, 'Bigger watts use units faster'))
put(C, 'expl.10', title('A biogas tank') + ground(260, '#9bd06b') + rect(0, 260, 800, 340, '#9a7a5a', 0) + path('M230,260 L230,500 L570,500 L570,260', '#d9c9a3') + path('M260,300 Q400,170 540,300 L540,300Z', '#bfe3f5') + rect(260, 300, 280, 190, '#b58a4a', 6)
    + ''.join(circ(330 + k * 55, 290 - (k % 2) * 16, 9, '#fff') for k in range(4)) + thin(400, 205, 400, 140, INK, 7) + thin(400, 140, 640, 140, INK, 7) + flame(660, 140, .4) + thin(570, 450, 700, 450, '#b58a4a', 20) + el(740, 440, 40, 20, '#5fae4a')
    + wavy(70, 330, 225, 380, '#7a5a3a', 4, 14) + lbl(120, 300, 'dung + water') + lbl(400, 540, 'gas collects under the dome') + lbl(650, 100, 'to the kitchen') + lbl(660, 500, 'slurry to field'))
put(C, 'expl.19', title('Store by day, use at night') + rect(0, 70, 400, 530, '#fff6e0', 0) + rect(400, 70, 400, 530, '#2a2f55', 0) + sun(70, 130, 36) + circ(730, 130, 38, '#f4f0d8') + el(110, 300, 90, 26, '#7cc4ee') + el(300, 470, 90, 26, '#7cc4ee') + thin(150, 320, 260, 450, STEEL, 12) + barrow(100, 400, 100, 340, '#f2a516', 16)
    + el(510, 300, 90, 26, '#7cc4ee') + el(690, 470, 90, 26, '#7cc4ee') + thin(540, 320, 650, 450, STEEL, 12) + barrow(600, 340, 640, 400, '#4aa3df', 16) + rect(560, 500, 60, 50, '#f3e3c0', 4) + poly([(552, 500), (590, 470), (628, 500)], '#d9826a') + rect(580, 515, 14, 20, '#ffe16a', 2) + lbl(200, 560, 'day: pump water up') + lbl(600, 580, 'night: water runs down', 's'))
put(C, 'story.2', title('Red lamps on the dark hills') + rect(0, 70, 800, 530, '#1f2a55', 0) + ''.join(dot(40 + k * 53, 110 + (k * 43) % 130, 3, '#fff') for k in range(15)) + poly([(0, 430), (200, 300), (420, 400), (620, 290), (800, 380), (800, 600), (0, 600)], '#2f4a3a')
    + ''.join(turbine(x, y, 150, r) + circ(x, y - 150, 6, RED) for x, y, r in ((200, 300, 15), (620, 290, 60), (410, 395, 100))) + ''.join(rect(60 + k * 36, 500, 24, 26, '#f3e3c0', 3) + rect(68 + k * 36, 508, 8, 10, '#ffe16a', 0) for k in range(5)) + lbl(400, 580, 'Blinking red lamps warn the aircraft'))
put(C, 'setup.e1.0', title('Five katoris, two cubes each') + table(430) + ''.join(bowl(150 + k * 125, 430, 100, 60, '#c9ced8') + cube(133 + k * 125, 396, 24) + cube(167 + k * 125, 396, 24) + lbl(150 + k * 125, 500, n, 's') for k, n in enumerate(('bare', 'cloth', 'paper', 'towel', 'dabba'))))
put(C, 'setup.e1.1', title('Wrap four, leave one bare') + table(430) + ''.join(bowl(150 + k * 125, 430, 100, 60, c) for k, c in enumerate(('#c9ced8', '#d9826a', '#f0ecdc', '#7aa8d0'))) + rect(600, 370, 100, 60, STEEL, 12) + ''.join(lbl(150 + k * 125, 500, n) for k, n in enumerate(('bare', 'cloth', 'paper', 'towel'))) + lbl(650, 500, 'dabba') + lbl(400, 565, 'A shady corner, timer started'))
put(C, 'setup.e2.0', title('Two paper pinwheels') + ''.join(rect(cx - s / 2, 300 - s / 2, s, s, '#f2c500', 4) + thin(cx - s / 2, 300 - s / 2, cx, 300, INK, 3) + thin(cx + s / 2, 300 - s / 2, cx, 300, INK, 3) + thin(cx - s / 2, 300 + s / 2, cx, 300, INK, 3) + thin(cx + s / 2, 300 + s / 2, cx, 300, INK, 3) for cx, s in ((220, 140), (560, 240))) + lbl(220, 440, 'small') + lbl(560, 470, 'big'))
def pinwheel(cx, s):
    return sc(poly([(-24, 0), (0, 0), (-24, -24)], RED) + poly([(0, 0), (0, -38), (28, 0)], '#7cc4ee') + poly([(0, 0), (24, 36), (0, 36)], '#7ab648') + poly([(-30, 36), (0, 0), (0, 36)], '#f4a6b8') + circ(0, 0, 8, STEEL), cx, 260, s)
put(C, 'setup.e2.1', title('Pin each to a pencil') + ''.join(thin(cx, 300, cx, 560, '#f2c500', 14) + pinwheel(cx, s) for cx, s in ((250, 1.8), (550, 3))) + lbl(250, 590, 'small') + lbl(550, 590, 'big') + lbl(400, 130, 'one sail marked red', 's'))

# ---------------- transfers L5
def track(y=420): return rect(40, y, 720, 22, '#e8d9a8', 6)
put(D, 'term.0', title('A rolling marble can push') + track() + marble(160, 400, 20) + barrow(210, 400, 330, 400, '#f2a516', 16) + marble(500, 400, 20, '#e8593b') + marble(640, 400, 20, '#e8593b') + lbl(400, 520, 'It can move another marble'))
put(D, 'term.1', title('Energy passes on') + track() + marble(180, 400, 20) + marble(420, 400, 20, '#e8593b') + wavy(210, 340, 390, 340, '#f2a516', 5, 20) + lbl(300, 300, 'energy') + barrow(470, 400, 580, 400, RED, 14) + lbl(400, 520, 'The hit marble rolls on'))
put(D, 'term.13', title('Click and part') + track() + marble(330, 400, 20) + marble(370, 400, 20, '#e8593b') + ''.join(thin(350 + dx, 360, 350 + dx * 2, 335, INK, 4) for dx in (-26, 0, 26)) + barrow(300, 450, 180, 450, '#4aa3df', 12) + barrow(400, 450, 520, 450, '#e8593b', 12) + lbl(400, 520, 'They hit, click, and part'))
put(D, 'term.14', title('Friction slows the marble') + rect(60, 380, 680, 40, '#c9a46a', 8) + marble(120, 350, 20) + barrow(150, 350, 260, 350, RED, 14) + marble(380, 350, 20) + barrow(410, 350, 490, 350, RED, 10) + marble(620, 350, 20) + barrow(650, 350, 695, 350, RED, 6) + lbl(400, 500, 'Rubbing against the card: slower and slower'))
put(D, 'term.15', title('The click is sound') + track() + marble(350, 400, 20) + marble(390, 400, 20, '#e8593b') + ''.join(f'<path d="M{370 + k * 0},{380} m{-30 - k * 26},-20 a{50 + k * 26},{50 + k * 26} 0 0 1 {60 + k * 52},0" fill="none" stroke="#4aa3df" stroke-width="6" stroke-linecap="round"/>' for k in range(3)) + lbl(400, 540, 'Click: energy as sound'))
put(D, 'term.3', title('One tomato, one joule') + ground(500, '#c9b17a') + rect(480, 330, 220, 20, BROWN, 4) + rect(500, 350, 16, 150, BROWN, 3) + rect(670, 350, 16, 150, BROWN, 3) + circ(240, 470, 28, RED) + circ(590, 300, 28, RED) + barrow(330, 440, 450, 330, '#f2a516', 14) + lbl(250, 540, 'floor') + lbl(590, 400, '1 J', 't') + lbl(400, 580, 'Lifting a tomato to a table'))
put(D, 'term.4', title('A 75 watt fan') + fan(300, 280, 130) + lbl(300, 470, '75 W', 't') + lbl(580, 250, '75 joules') + lbl(580, 290, 'every second') + lbl(400, 560, 'Electrical energy used'))
put(D, 'term.7', title('80 out of 100') + box(60, 200, 200, 150, '#e9edf3') + lbl(160, 290, 'motor', 't') + barrow(60, 160, 200, 160, '#f2a516', 24) + lbl(100, 120, '100 J in') + barrow(260, 275, 420, 275, '#4aa3df', 20) + lbl(520, 225, '80 J of movement') + wavy(180, 355, 180, 470, RED, 5, 20) + lbl(260, 510, '20 J lost as heat') + lbl(400, 580, 'Efficiency 80 per cent'))
put(D, 'term.8', title('50 per cent is a half') + ''.join(rect(100 + k * 60, 220, 56, 120, '#4aa3df' if k < 5 else '#fff', 6) for k in range(10)) + lbl(400, 400, '50 out of 100 = one half', 't') + lbl(400, 480, 'a half of the squares are filled', 's'))
put(D, 'term.10', title('Heat in a phone’s back') + rect(280, 90, 240, 420, '#2a2f45', 40) + rect(300, 130, 200, 340, '#4a4f70', 14) + ''.join(wavy(330 + k * 70, 450, 330 + k * 70, 340, RED, 6, 22) for k in range(3)) + lbl(400, 570, 'Wasted energy: heat'))
put(D, 'term.11', title('Stove heat passes into the pot') + stove(400, 480, 340) + pot(400, 430, 220, 110, STEEL, '#9ad4ee') + ''.join(wavy(310 + k * 90, 470, 310 + k * 90, 400, RED, 5, 16) for k in range(3)) + lbl(400, 575, 'Flame  →  pot  →  water'))
put(D, 'term.16', title('A cell holds chemical energy') + rect(300, 160, 200, 300, '#c9a46a', 18) + rect(360, 120, 80, 40, STEEL, 6) + lbl(400, 330, 'chemical', 't') + lbl(400, 365, 'energy') + lbl(400, 540, 'A torch cell'))
put(D, 'term.17', title('Electrical energy to the home') + ground(500, '#9bd06b') + pylon(160, 500) + pylon(400, 500) + thin(160, 410, 400, 410, INK, 4) + thin(400, 410, 600, 440, INK, 4) + rect(560, 380, 180, 120, '#f3e3c0', 6) + poly([(540, 380), (650, 310), (760, 380)], '#d9826a') + lamp(650, 440, 16) + lbl(400, 570, 'A wire from the power station'))
put(D, 'term.18', title('A machine passes energy on') + box(250, 200, 200, 170, '#e9edf3') + lbl(350, 295, 'machine', 't') + barrow(60, 285, 250, 285, '#f2a516', 56) + barrow(450, 240, 700, 240, '#f2a516', 24) + barrow(450, 300, 640, 300, RED, 16) + barrow(450, 350, 600, 350, '#4aa3df', 10) + lbl(600, 200, 'movement') + lbl(690, 290, 'heat', 's') + lbl(650, 390, 'sound'))
put(D, 'term.21', title('Same light, less electricity') + bulb(210, 280, 'fil') + lbl(210, 440, 'old bulb: 60 W', 't') + bulb(590, 280, 'led') + lbl(590, 440, 'LED: 9 W', 't') + lbl(400, 560, 'Both give the same light'))
put(D, 'term.35', title('A roof panel charges a battery') + roof_house(260, 380, '#d9826a') + panel(200, 345, 90, 30, -29) + thin(370, 420, 520, 420, INK, 5) + rect(520, 380, 120, 80, '#4aa3df', 10) + rect(640, 405, 20, 30, STEEL, 3) + lbl(580, 360, 'battery') + sun(130, 110, 40))
put(D, 'term.36', title('Wind turns a generator') + ground(500, '#9bd06b') + turbine(300, 500, 260, 20) + wavy(60, 200, 160, 200, '#4aa3df', 5, 20) + wavy(60, 280, 160, 280, '#4aa3df', 5, 20) + rect(450, 430, 130, 70, '#e9b04a', 10) + lbl(515, 475, 'generator', 's') + thin(300, 470, 450, 470, INK, 5))
put(D, 'term.38', title('Air pushes outwards') + circ(400, 300, 170, '#4a4a55') + circ(400, 300, 130, '#fff6e0') + ''.join(arrow(400, 300, 400 + math.cos(math.radians(a)) * 108, 300 + math.sin(math.radians(a)) * 108) for a in range(0, 360, 45)) + lbl(400, 560, 'Tyre: air pressure pushes on the rubber'))
put(D, 'term.39', title('A microwave oven') + rect(120, 160, 560, 320, '#c9ced8', 20) + rect(150, 190, 340, 260, '#2a2f45', 10) + el(320, 400, 70, 16, '#f4f4f4') + el(320, 380, 50, 20, '#e8b84a') + wl(sine(180, 300, 280, 18, 50), '#f2a516', 5) + circ(580, 250, 30, STEEL) + circ(580, 340, 30, STEEL) + lbl(400, 560, 'Microwaves heat the food'))
put(D, 'term.41', title('A plucked string vibrates') + rect(80, 250, 20, 100, WOOD, 4) + rect(700, 250, 20, 100, WOOD, 4) + wl([(100, 300), (400, 300), (700, 300)], '#bfc3cf', 4) + wl([(100 + i, 300 + 40 * math.sin(math.pi * i / 600)) for i in range(0, 601, 10)], GREY, 6) + wl([(100 + i, 300 - 40 * math.sin(math.pi * i / 600)) for i in range(0, 601, 10)], GREY, 6) + lbl(400, 440, 'It shakes back and forth'))
put(D, 'term.42', title('Iron atoms in rows') + marble(180, 300, 90, '#9aa5b5') + circ(600, 300, 180, '#fff6e0') + lattice(500, 200, 5, 5, 50, '#8ea0b8', 17) + thin(250, 290, 420, 290, INK, 3) + lbl(180, 440, 'steel marble') + lbl(400, 570, 'Zoom in: atoms packed in rows'))
put(D, 'expl.0', title('Energy leaves, none is lost') + rect(60, 280, 260, 70, '#4a4a55', 30) + rect(40, 300, 40, 30, STEEL, 4) + circ(320, 315, 32, '#ffe16a') + barrow(350, 300, 500, 220, '#ffe16a', 22) + barrow(350, 330, 500, 330, RED, 22) + wavy(350, 360, 470, 430, '#4aa3df', 3, 14) + lbl(580, 215, 'light') + lbl(580, 335, 'heat') + lbl(540, 440, 'a little sound') + box(80, 440, 280, 80, '#fff') + lbl(220, 490, 'total: the same as before', 's'))
put(D, 'expl.2', title('A marble chain on a V channel') + path('M60,220 Q400,560 740,220', 'none', 14, '#c9a46a') + marble(130, 270, 17) + thin(100, 255, 100, 240, INK, 3) + ''.join(marble(370 + k * 36, 439, 17, '#e8593b') for k in range(3)) + marble(660, 300, 17, '#4aa3df') + lbl(130, 220, 'release') + lbl(670, 250, 'lower mark') + lbl(400, 560, 'Energy passes along the row'))
put(D, 'expl.5', title('Coal’s energy, step by step') + barrow(30, 230, 300, 230, '#2f2f38', 60) + lbl(160, 150, '100 J coal') + ''.join(barrow(x, 260, x, 470, RED, 26) + lbl(x, 520, n) for x, n in ((330, 'station'), (430, 'lines'), (530, 'lamp'))) + barrow(300, 230, 700, 230, '#ffe16a', 14) + lbl(630, 190, '10 J light') + lbl(430, 580, 'Heat lost at each step'))
put(D, 'expl.10', title('Three stoves, one pot') + ''.join(pot(130 + k * 270, 300, 150, 90, STEEL) + rect(60 + k * 270, 330, 140, 40, '#8f8f98', 8) + ''.join(rect(40 + k * 270 + i * 9, 420, 9, 40, '#4aa3df' if i < n else '#fff', 2) for i in range(20)) + lbl(130 + k * 270, 410, nm, 's') + lbl(130 + k * 270, 495, pct, 's') for k, (nm, n, pct) in enumerate((('mud chulha', 3, '10 to 15 of 100'), ('gas stove', 10, '50 of 100'), ('induction', 17, '85 of 100')))))
put(D, 'expl.14', title('Each lamp uses less, but more are lit') + poly([(360, 440), (440, 440), (400, 380)], '#8f8f98') + thin(150, 380, 650, 380, WOOD, 16) + bulb(200, 290, 'led') + lbl(200, 480, 'each lamp uses less') + ''.join(rect(480 + (k % 3) * 55, 250 + (k // 3) * 50, 40, 36, '#ffe16a', 3) for k in range(9)) + lbl(580, 480, 'more lamps are lit'))
put(D, 'story.0', title('A sugar mill at the roadside') + ground(470, '#c9b17a') + rect(0, 420, 800, 50, '#6b6b75', 0) + rect(260, 300, 280, 170, '#d9826a', 4) + rect(500, 140, 50, 330, '#8f8f98', 4) + circ(560, 130, 26, '#f4f4f4') + circ(605, 105, 32, '#f4f4f4') + circ(660, 90, 38, '#f4f4f4') + ''.join(thin(30 + k * 28, 420, 30 + k * 28 + 6, 330, '#5fae4a', 7) for k in range(8)) + rect(60, 436, 190, 48, '#f2c500', 8) + ''.join(rect(76 + k * 40, 446, 28, 18, '#bfe3f5', 3) for k in range(4)) + circ(100, 490, 14, DARK) + circ(210, 490, 14, DARK) + lbl(400, 570, 'Smoke leans away in the wind'))
put(D, 'setup.e1.0', title('A V-shaped card channel') + path('M120,330 Q400,520 680,330', 'none', 14, '#c9a46a') + ''.join(rect(80 + k * 580, 340 - i * 28, 80, 28, c, 3) for k in range(2) for i, c in enumerate(('#c0504d', '#4f81bd', '#9bbb59'))) + lbl(400, 570, 'The middle sags'))
put(D, 'setup.e1.1', title('Marks every centimetre') + path('M60,220 Q400,560 740,220', 'none', 14, '#c9a46a') + ''.join(thin(x, y - 14, x + dx, y - 34, INK, 4) for x, y, dx in ((440, 436, 8), (480, 430, 10), (520, 420, 12), (560, 405, 14), (600, 385, 15), (640, 360, 15), (680, 330, 14))) + lbl(400, 470, '0 at the bottom', 's') + lbl(400, 560, 'Marks up both slopes'))
put(D, 'setup.e1.2', title('Marble into the row') + path('M60,220 Q400,560 740,220', 'none', 14, '#c9a46a') + marble(150, 275, 17) + barrow(190, 300, 260, 330, '#f2a516', 12) + ''.join(marble(370 + k * 36, 438, 17, '#e8593b') for k in range(3)) + marble(690, 300, 17, '#e8593b') + lbl(150, 240, '20 cm') + lbl(400, 560, 'The last marble climbs the other slope'))
put(D, 'setup.e2.0', title('A paper strip on the wall') + rect(0, 0, 800, 600, '#f0ecdc', 0) + rect(0, 520, 800, 80, '#c9b17a', 0) + rect(300, 90, 70, 410, '#fff', 4) + ''.join(thin(300, 100 + k * 40, 330 if k % 2 else 345, 100 + k * 40, INK, 3) for k in range(11)) + lbl(420, 112, '100') + lbl(420, 492, '0') + lbl(600, 300, 'table-top height') + thin(500, 300, 372, 150, INK, 2) + lbl(400, 575, 'Marked in centimetres'))
put(D, 'setup.e2.1', title('Drop from the 100 mark') + rect(0, 520, 800, 80, '#c9b17a', 0) + rect(240, 90, 70, 430, '#fff', 4) + marble(400, 130, 28, '#e8593b') + barrow(400, 170, 400, 440, '#f2a516', 14) + thin(320, 410, 460, 410, INK, 3) + lbl(520, 415, 'first bounce') + lbl(400, 575, 'Drop it, with no push'))
put(D, 'setup.e2.2', title('Now on a folded towel') + rect(0, 520, 800, 80, '#c9b17a', 0) + rect(240, 90, 70, 430, '#fff', 4) + rect(300, 470, 240, 50, '#7aa8d0', 12) + ''.join(thin(300, 480 + k * 12, 540, 480 + k * 12, '#fff', 3) for k in range(3)) + marble(420, 130, 28, '#e8593b') + barrow(420, 170, 420, 440, '#f2a516', 14) + lbl(620, 470, 'towel') + lbl(400, 575, 'Same place, same drop'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

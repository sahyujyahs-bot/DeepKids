"""Code-drawn diagrams for Science units: using the sun L3, switches L3, renewable and not L3, how we breathe L3,
community and transport L3, insects L3, inside a cell L5.
python3 app/build/drawings_py/l45_h132.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, arrow, INK
from l45_h4 import CREAM, RED, BLUE, GREEN, YEL, ORG, STEEL, BROWN, rect, path, thin, T, title, sc, sun, tumbler, pol, bucket

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
SUN, SW, BR, BRE, TR, INS, CELL, COMM = ('sci.energy.using-the-sun.L3', 'sci.electricity.switches.L3', 'sci.energy.renewable-and-not.L3', 'sci.body.how-we-breathe.L3',
    'sci.community.transport-and-communication.L3', 'sci.animals.insects.L3', 'sci.what-is-life.inside-a-cell.L5', 'sci.community.community-and-helpers.L3')
FOIL, CARD = '#dfe3ea', '#e7c98f'

def steam(xs, y, col='#9fb4c9', h=60):
    return ''.join(f'<path d="M{x},{y} q-22,{-h / 2} 0,{-h} q22,{-h / 2} 0,{-h}" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round"/>' for x in xs)
def rays(xs, y0, y1):
    return ''.join(arrow(x, y0, x, y1) for x in xs)
def wire(x0, y0, x1, y1, w=8): return f'<polyline points="{x0},{y0} {x1},{y0} {x1},{y1} {x0},{y1} {x0},{y0}" fill="none" stroke="#6b7385" stroke-width="{w}" stroke-linejoin="round"/>'
def bulb(x, y, on, s=1):
    glow = ''.join(thin(x + math.cos(a) * 52 * s, y - 20 * s + math.sin(a) * 52 * s, x + math.cos(a) * 72 * s, y - 20 * s + math.sin(a) * 72 * s, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)])
    return (glow if on else '') + circ(x, y - 20 * s, 38 * s, '#ffe066' if on else '#e8e8ee') + rect(x - 20 * s, y + 14 * s, 40 * s, 26 * s, '#9aa1ad', 4)
def aacell(x, y, s=1): return sc(rect(-22, -40, 44, 80, '#5b6b8a', 6) + rect(-10, -52, 20, 12, STEEL, 3), x, y, s)
def beads(pts, col=YEL, r=9): return ''.join(circ(x, y, r, col) for x, y in pts)
def tbl(): return rect(-10, 500, 820, 110, '#c9a06a', 0)
def pin(x, y): return circ(x, y, 14, '#d6a23a') + circ(x, y, 5, '#a37a1f')
def card(x, y, w=380, h=260): return rect(x, y, w, h, CARD, 8)
def watts(x, y, s): return rect(x, y, 140, 50, '#fff', 12) + T(x + 70, y + 35, s, 't')

# ---------- using the sun ----------
put(SUN, 'term.4', title('One square metre') + ''.join(rect(220 + 160 * i, 130 + 160 * j, 160, 160, ('#d9c7a3', '#c9b48a')[(i + j) % 2], 0) for i in range(2) for j in range(2))
    + thin(200, 120, 200, 450, RED, 8) + thin(210, 480, 540, 480, RED, 8) + T(150, 300, '1 m', 't') + T(380, 535, '1 m', 't') + T(400, 580, 'four tiles make a square 1 m by 1 m', 's'))
put(SUN, 'term.6', title('Dark tar, white paint') + rect(40, 330, 720, 150, '#3a3a42', 0) + rect(430, 330, 330, 150, '#fff', 0) + rays((110, 190, 270), 120, 320)
    + ''.join(arrow(520 + 80 * k, 120, 520 + 80 * k, 320) for k in range(2)) + ''.join(arrow(560 + 80 * k, 320, 600 + 80 * k, 200) for k in range(1)) + steam((130, 210, 290), 320, '#e8593b', 35)
    + T(190, 525, 'tar takes in sunlight', 's') + T(595, 525, 'white paint sends it back', 's') + sun(700, 70, 30))
put(SUN, 'term.8', title('Cool, warm, hot') + ''.join(tumbler(x, 190, 140, 220, STEEL) + f'<path d="M{x + 12},{250 + k} L{x + 128},{250 + k} L{x + 118},{408} L{x + 22},{408}Z" fill="{c}"/>' + T(x + 70, 460, lab, 't') + T(x + 70, 510, f'{n} °C', 't')
    for x, c, lab, n, k in ((70, '#9fd4f2', 'cool', 20, 0), (330, '#f6d57a', 'warm', 40, 0), (590, '#f28c28', 'hot', 70, 0))) + steam((630, 660), 170, '#e8593b', 30))
put(SUN, 'term.11', title('A cloth keeps heat in') + rect(250, 240, 300, 220, STEEL, 24) + rect(235, 220, 330, 150, '#e86a5e', 30) + ''.join(thin(240 + 36 * k, 225, 238 + 36 * k, 360, '#fff', 4) for k in range(1, 9))
    + rect(345, 185, 110, 38, STEEL, 10) + arrow(235, 300, 160, 300) + arrow(565, 300, 640, 300) + T(110, 270, 'heat leaves', 's') + T(110, 296, 'slowly', 's') + T(690, 270, 'heat leaves', 's') + T(690, 296, 'slowly', 's') + T(400, 540, 'thick cloth slows the heat going out', 's'))
put(SUN, 'term.12', title('A bowl mirror gathers sunlight') + ''.join(f'<polyline points="{x},90 {x},{y} 400,300" fill="none" stroke="#f2a516" stroke-width="5" stroke-linejoin="round"/>' for x, y in ((230, 440), (320, 488), (480, 488), (570, 440)))
    + path('M170,420 Q400,600 630,420 L612,405 Q400,520 188,405Z', '#cfd6e4') + circ(400, 300, 13, RED) + T(400, 262, 'hot spot', 's') + T(400, 580, 'rays bounce and meet at one point', 's'))
put(SUN, 'term.13', title('A parabola sends rays to one point')
    + ''.join(thin(0, y, 800, y, '#e3d7b8', 2) for y in range(80, 600, 40)) + ''.join(thin(x, 60, x, 600, '#e3d7b8', 2) for x in range(0, 800, 40))
    + ''.join(f'<polyline points="{400 + d},110 {400 + d},{520 - d * d / 400:.0f} 400,420" fill="none" stroke="#f2a516" stroke-width="4" stroke-linejoin="round"/>' for d in (-200, -100, 100, 200))
    + path(' '.join(('M' if i == 0 else 'L') + f'{400 + d},{520 - d * d / 400:.0f}' for i, d in enumerate(range(-240, 241, 20))), 'none', 7, BLUE) + circ(400, 420, 12, RED) + T(430, 415, 'focus', 's', 'start') + T(400, 580, 'every parallel ray goes to the focus', 's'))
put(SUN, 'term.14', title('An idli steamer') + rect(230, 340, 340, 130, '#c9ced8', 14) + rect(210, 270, 380, 72, STEEL, 14) + rect(380, 242, 40, 30, '#7b8697', 8) + rect(180, 300, 36, 20, '#7b8697', 6) + rect(584, 300, 36, 20, '#7b8697', 6)
    + steam((300, 400, 500), 240, '#9fb4c9', 55) + T(400, 530, 'steam rises from under the lid', 's'))
put(SUN, 'term.16', title('Dots flow round a loop') + wire(160, 180, 640, 440) + rect(120, 270, 80, 100, '#fff6e0', 0).replace('class="o"', 'class="o" style="stroke:none"') + aacell(160, 310) + bulb(640, 300, True, .9)
    + beads([(230, 180), (330, 180), (430, 180), (530, 180), (230, 440), (330, 440), (430, 440), (530, 440), (160, 400)]) + arrow(270, 140, 380, 140) + T(400, 540, 'tiny dots move all round the wire', 's'))
put(SUN, 'term.17', title('Sand, magnified again and again') + ''.join(circ(x, 300, 0, '#fff') for x in ()) + ''.join(el(130 + i * 6, 300 + (i % 3) * 8, 8, 6, '#d9b878', i * 30) for i in range(5))
    + arrow(190, 300, 250, 300) + circ(400, 300, 100, '#e8c98b') + ''.join(dot(370 + (i % 4) * 30, 270 + (i // 4) * 30, 7, '#b99250') for i in range(8)) + arrow(520, 300, 560, 300)
    + circ(690, 300, 60, '#8f9bb5') + ''.join(circ(690 + 100 * math.cos(a), 300 + 100 * math.sin(a), 8, YEL) for a in [k * math.pi / 3 for k in range(6)]) + T(130, 380, 'a grain', 's') + T(400, 440, 'much bigger', 's') + T(690, 440, 'a tiny ball with', 's') + T(690, 466, 'dots buzzing round', 's'))
put(SUN, 'term.18', title('An atom gives up a dot') + circ(250, 300, 70, '#8f9bb5') + ''.join(circ(250 + 130 * math.cos(a), 300 + 130 * math.sin(a), 11, YEL) for a in [k * 2 * math.pi / 5 for k in range(5)])
    + arrow(390, 300, 520, 300) + thin(520, 300, 740, 300, '#6b7385', 14) + circ(590, 300, 11, YEL) + T(250, 500, 'atom', 't') + T(630, 360, 'wire', 't') + T(450, 260, 'one dot pulled out', 's'))
put(SUN, 'term.21', title('A rooftop solar panel') + path('M150,470 L650,470 L610,200 L190,200Z', '#2c4a8a') + ''.join(thin(190 + 21 * k, 200, 150 + 25 * k, 470, '#8fb0e0', 2) for k in range(1, 20)) + ''.join(thin(190 - 8 * k, 200 + 45 * k, 610 + 8 * k, 200 + 45 * k, '#8fb0e0', 2) for k in range(1, 6))
    + path('M150,470 L650,470 L610,200 L190,200Z', 'none', 6) + T(400, 540, 'rows of small dark squares under glass', 's'))
put(SUN, 'term.22', title('A torch beam is a stream of dots') + rect(60, 250, 150, 100, '#7b8697', 20) + path('M210,235 L300,190 L300,410 L210,365Z', '#c9ced8')
    + path('M300,190 L720,60 L720,540 L300,410Z', '#fff2a8') + ''.join(circ(340 + 36 * i, 300 + f * (110 + 130 * (40 + 36 * i) / 420), 5 + i * .3, '#f2a516') for i in range(10) for f in (-.8, -.4, 0, .4, .8)) + T(400, 585, 'light comes as a stream of tiny dots', 's'))
put(SUN, 'term.23', title('Dots move along a wire') + thin(60, 300, 740, 300, '#6b7385', 70) + thin(60, 300, 740, 300, '#b97a45', 60) + beads([(110 + 80 * i, 300) for i in range(9)], YEL, 15) + arrow(250, 400, 560, 400) + T(400, 460, 'all the dots drift the same way', 's'))
put(SUN, 'term.24', title('A solar lantern') + path('M270,110 L530,110 L560,170 L240,170Z', '#2c4a8a') + ''.join(thin(300 + 50 * k, 112, 285 + 58 * k, 168, '#8fb0e0', 2) for k in range(4)) + rect(240, 170, 320, 330, '#cfe9f7', 30)
    + rect(330, 380, 140, 90, '#5b6b8a', 8) + T(400, 438, 'battery', 's').replace('class="s"', 'class="s" fill="#fff"') + circ(400, 285, 55, '#ffe066') + rect(380, 500, 40, 18, '#7b8697', 4) + sun(110, 90, 30) + T(400, 560, 'sun charges it by day, it lights by night', 's'))
put(SUN, 'term.28', title('A water molecule') + circ(400, 280, 100, RED) + circ(270, 420, 52, '#eef2f8') + circ(530, 420, 52, '#eef2f8') + T(400, 292, 'O', 't') + T(270, 432, 'H', 't') + T(530, 432, 'H', 't') + T(400, 560, 'one large ball and two small balls', 's'))
put(SUN, 'term.36', title('A leaf and its light') + path('M250,420 Q220,220 440,130 Q640,230 560,400 Q420,520 250,420Z', '#4f9a3c') + thin(250, 420, 520, 230, '#2f6e24', 5)
    + ''.join(arrow(60 + 0 * k, 150 + 40 * k, 215, 205 + 60 * k).replace('<line class="o"', '<line stroke="#e8593b" class="o"').replace('class="o"', 'class="o" style="stroke:#e8593b"') for k in range(2)) + ''.join(arrow(60, 260 + 40 * k, 230, 300 + 40 * k).replace('class="o"', 'class="o" style="stroke:#4aa3df"') for k in range(2))
    + ''.join(arrow(600, 130 + 40 * k, 740, 60 + 40 * k).replace('class="o"', 'class="o" style="stroke:#3bbf4a"') for k in range(2)) + T(130, 100, 'red and blue go in', 's') + T(690, 240, 'green bounces out', 's') + T(400, 570, 'the leaf looks green', 's'))
put(SUN, 'setup.e1.0', title('The box') + rect(190, 290, 420, 180, '#6b5a4a', 6) + rect(210, 310, 380, 150, '#2b2b33', 4) + path('M190,290 L610,290 L650,250 L230,250Z', '#d8eaf5') + rect(190, 160, 420, 90, FOIL, 4) + path('M190,250 L610,250 L610,160 L190,160Z', 'none', 3)
    + T(400, 215, 'foil flap', 's') + rect(320, 360, 160, 44, CREAM, 10) + T(400, 390, 'black inside', 's') + T(660, 270, 'clear cover', 's', 'start') + T(400, 540, 'shoebox, black inside, clear cover, foil flap at the back', 's'))
put(SUN, 'setup.e1.3', title('How much each tumbler rose') + thin(160, 480, 640, 480, INK, 5) + rect(240, 400, 100, 80, '#f6d57a', 4) + rect(460, 250, 100, 230, '#f28c28', 4) + T(290, 535, 'open', 't') + T(510, 535, 'box', 't') + T(400, 120, 'a taller bar means more warming', 's'))
put(SUN, 'setup.e2.1', title('Pour down the back of a spoon') + tumbler(300, 260, 200, 260, '#e7f3fa') + path('M312,380 L488,380 L477,516 L322,516Z', '#9fd4f2') + path('M420,200 L520,330 L490,350 L390,230Z', '#cfd6e4') + path('M410,215 Q470,340 480,378', 'none', 12, '#e8593b')
    + T(400, 570, 'slowly, so the water settles gently', 's'))
put(SUN, 'setup.e2.2', title('Where does each colour go?') + tbl() + tumbler(110, 160, 220, 330, '#e7f3fa') + tumbler(470, 160, 220, 330, '#e7f3fa') + path('M122,300 L318,300 L307,486 L132,486Z', '#9fd4f2') + path('M130,300 L310,300 L315,240 L125,240Z', '#e8593b').replace('M130,300 L310,300 L315,240 L125,240Z', 'M123,300 L317,300 L313,250 L127,250Z')
    + path('M482,300 L678,300 L667,486 L492,486Z', '#9fd4f2') + path('M495,440 L665,440 L667,486 L492,486Z', '#4a6fd8') + T(220, 130, 'red floats on top', 's') + T(580, 130, 'blue sinks to the bottom', 's'), '#fff6e0')

# ---------- switches ----------
def torch(x, y, on):
    beam = ''.join(thin(x + 225, y + 28 * (k - 1), x + 280, y + 70 * (k - 1), '#f2a516', 5) for k in range(3)) if on else ''
    return beam + rect(x, y - 35, 170, 70, '#5b6b8a', 14) + path(f'M{x + 170},{y - 50} L{x + 215},{y - 62} L{x + 215},{y + 62} L{x + 170},{y + 50}Z', '#ffe066' if on else '#cfd6e4') + rect(x + 60, y - 48, 36, 14, '#d6a23a' if on else '#9aa1ad', 4)
put(SW, 'term.0', title('Button pressed, button free') + torch(60, 190, True) + torch(60, 420, False) + T(420, 200, 'button pressed: bulb lit', 's', 'start') + T(420, 430, 'button free: bulb dark', 's', 'start'))
put(SW, 'term.27', title('A spark at the gap') + rect(60, 280, 270, 40, '#b97a45', 6) + rect(470, 280, 270, 40, '#b97a45', 6) + path('M330,290 L330,310 L360,310 L360,290Z', '#d6a23a') + path('M440,290 L440,310 L470,310 L470,290Z', '#d6a23a')
    + path('M360,300 L385,270 L395,310 L415,275 L440,300', 'none', 6, '#f2a516') + T(400, 400, 'a flash jumps across', 's') + T(400, 430, 'as the contacts part', 's'))
put(SW, 'term.31', title('A street light with an eye') + rect(300, 520, 200, 40, '#6b7385', 0) + rect(385, 150, 30, 380, '#6b7385', 0) + path('M400,150 Q400,90 520,90', 'none', 14, '#6b7385') + path('M470,85 L590,85 L570,125 L490,125Z', '#4a5568')
    + path('M490,130 L570,130 L600,290 L460,290Z', '#ffe06688', 0).replace('class="o"', 'class="o" style="stroke:none"') + el(400, 215, 24, 15, '#fff') + circ(400, 215, 8, INK) + T(350, 225, 'sensor', 's', 'end') + T(400, 590, 'it lights when it gets dark', 's'))
put(SW, 'term.48', title('A balloon stuck to a wall') + rect(430, 70, 370, 530, '#e9d7b8', 0) + circ(380, 300, 140, '#f06a8a') + path('M370,440 Q350,500 380,540', 'none', 5) + ''.join(T(x, y, '\u2212', 't') for x, y in ((490, 240), (505, 300), (490, 360), (330, 250), (350, 340), (300, 300)))
    + ''.join(T(x, y, '+', 't') for x, y in ((570, 240), (585, 300), (570, 360))) + T(660, 160, 'wall', 's') + T(380, 140, 'balloon', 's') + T(400, 580, 'unlike signs pull together', 's'))
put(SW, 'setup.e1.0', title('The paper clip switch') + card(180, 160, 440, 260) + pin(280, 290) + pin(520, 290) + thin(280, 290, 520, 290, '#7b8697', 12) + pin(280, 290) + pin(520, 290)
    + T(280, 250, 'pin', 's') + T(520, 250, 'pin', 's') + T(400, 345, '3 cm', 's') + thin(280, 320, 520, 320, INK, 3) + T(400, 480, 'the clip hooks round one pin', 's') + T(400, 520, 'and rests on the other', 's'))
put(SW, 'setup.e1.1', title('Cell, switch and bulb in one loop') + wire(160, 210, 640, 430) + rect(345, 190, 110, 40, CARD, 6) + pin(370, 210) + pin(430, 210) + thin(370, 210, 430, 210, '#7b8697', 8) + aacell(160, 320) + bulb(640, 330, True, .9) + T(400, 150, 'switch', 's') + T(160, 400, 'cell', 's') + T(400, 500, 'foil strips join them in one loop', 's'))
put(SW, 'setup.e1.2', title('Switch on the other side') + wire(160, 210, 640, 430) + rect(345, 410, 110, 40, CARD, 6) + pin(370, 430) + pin(430, 430) + thin(370, 430, 430, 430, '#7b8697', 8) + aacell(160, 320) + bulb(640, 330, True, .9) + T(400, 520, 'test it again', 's'))
def strip(x0, y0, x1, y1): return thin(x0, y0, x1, y1, '#6b7385', 7)
put(SW, 'setup.e1.3', title('In a row, then side by side') + strip(120, 117, 560, 117) + ''.join(rect(x, 100, 90, 34, CARD, 6) for x in (230, 380)) + strip(560, 117, 600, 117) + aacell(100, 117, .6) + bulb(660, 130, True, .5) + T(400, 190, 'in a row', 's')
    + strip(120, 380, 230, 380) + strip(230, 340, 230, 440) + strip(560, 340, 560, 440) + strip(560, 380, 600, 380) + strip(230, 340, 560, 340) + strip(230, 440, 560, 440) + rect(310, 323, 170, 34, CARD, 6) + rect(310, 423, 170, 34, CARD, 6) + aacell(100, 380, .6) + bulb(660, 393, True, .5) + T(400, 510, 'side by side', 's'))
# ---------- renewable and not ----------
put(BR, 'term.17', title('Watts written on each') + bulb(220, 290, True, 1.3) + watts(150, 400, '10 W') + ''.join(el(580 + 70 * math.cos(a), 250 + 70 * math.sin(a), 22, 55, '#6fb8e8', math.degrees(a) + 90) for a in [k * 2 * math.pi / 3 for k in range(3)]).replace('class="o"', 'class="o"') + circ(580, 250, 22, '#6b7385')
    + rect(560, 330, 40, 90, '#6b7385', 8) + watts(510, 460, '75 W'))
put(BR, 'term.18', title('A 9 watt bulb for one hour') + bulb(220, 270, True, 1.3) + watts(150, 400, '9 W') + circ(560, 270, 110, '#fff') + ''.join(thin(*pol(560, 270, 92, 30 * k), *pol(560, 270, 104, 30 * k), INK, 4) for k in range(12))
    + thin(560, 270, 560, 190, INK, 6) + thin(560, 270, *pol(560, 270, 55, 30), INK, 8) + T(560, 440, '1 hour', 't') + T(400, 560, 'it uses 9 watt-hours', 's'))
put(BR, 'term.22', title('A roof of solar panels') + path('M80,300 L400,130 L720,300 L720,480 L80,480Z', '#d9a066') + ''.join(path(f'M{150 + 75 * i},{310 - 0 * i} l70,0 l0,60 l-70,0Z', '#2c4a8a') for i in range(0)) + ''.join(rect(130 + 105 * i, 330 + 70 * j, 95, 60, '#2c4a8a', 4) + thin(130 + 105 * i + 47, 330 + 70 * j, 130 + 105 * i + 47, 390 + 70 * j, '#8fb0e0', 2) for i in range(6) for j in range(2) if True) + sun(690, 90, 36) + T(400, 560, 'rows of blue-black panels', 's'))
put(BR, 'term.49', title('1 and then nine zeros') + ''.join(rect(40 + 72 * i, 250, 64, 100, '#fff' if i else '#ffe066', 10) + T(72 + 72 * i, 320, '1' if i == 0 else '0', 't') for i in range(10)) + T(400, 450, '1,000,000,000', 't') + T(400, 500, 'one thousand million', 's'))
put(BR, 'term.4', title('An empty coal pit') + rect(-10, 120, 820, 40, '#6fa860', 0) + path('M-10,160 L120,160 L200,520 L600,520 L680,160 L810,160 L810,610 L-10,610Z', '#7b5a3a') + path('M240,220 L560,220 L580,520 L220,520Z', '#4a3a2c', 0) + rect(370, 200, 14, 320, BROWN, 2) + rect(420, 200, 14, 320, BROWN, 2) + ''.join(rect(370, 230 + 50 * k, 64, 8, BROWN, 2) for k in range(6)) + T(400, 580, 'a ladder going down into the empty pit', 's'))
put(BR, 'term.8', title('A fern printed in rock') + path('M120,150 L650,120 L690,430 L170,490Z', '#b9ad98') + path('M400,430 Q390,300 420,170', 'none', 7, '#6f6455') + ''.join(path(f'M{400 - 6 * (k / 2) + 0},{400 - 40 * k} l-{70 - 5 * k},-{25 - 1 * k}', 'none', 5, '#6f6455') + path(f'M{410 + 0},{390 - 40 * k} l{70 - 5 * k},-{25 - 1 * k}', 'none', 5, '#6f6455') for k in range(6)) + T(400, 560, 'the shape of a leaf kept in stone', 's'))
put(BR, 'term.41', title('From power station to home') + rect(30, 370, 160, 130, '#aab3c2', 6) + rect(60, 250, 30, 120, '#8f8f98', 4) + rect(120, 280, 30, 90, '#8f8f98', 4) + steam((75, 135), 250, '#9fb4c9', 40)
    + thin(190, 360, 300, 300, '#6b7385', 5) + thin(300, 300, 400, 340, '#6b7385', 5) + rect(290, 300, 14, 220, BROWN, 2) + rect(390, 340, 14, 180, BROWN, 2) + thin(400, 340, 520, 380, '#6b7385', 5)
    + path('M520,520 L520,400 L610,340 L700,400 L700,520Z', '#e7c98f') + rect(590, 440, 36, 80, '#a37a1f', 3) + T(610, 580, 'power station, wires, home', 's'))
def beanbowl(x, w, n, cols):
    return path(f'M{x},390 Q{x + w / 2},560 {x + w},390Z', '#d9dde5') + ''.join(el(x + 24 + (k % cols) * (w - 48) / (cols - 1), 392 + (k // cols) * 22, 9, 6, '#f1e4c4', k * 25) for k in range(n))
put(BR, 'setup.e1.0', title('Three bowls of beans') + tbl() + beanbowl(40, 190, 20, 5) + beanbowl(260, 190, 20, 5) + beanbowl(490, 270, 36, 9) + T(135, 560, 'Bowl A', 't') + T(355, 560, 'Bowl B', 't') + T(625, 560, 'sky bowl', 't') + T(400, 300, '20 beans in each of A and B', 's') + T(400, 340, 'the rest wait in the sky bowl', 's'))
put(BR, 'setup.e1.3', title('Write the count after each round') + rect(120, 110, 560, 330, '#fff', 8) + ''.join(thin(120, 190 + 80 * k, 680, 190 + 80 * k, INK, 3) for k in range(3)) + thin(300, 110, 300, 440, INK, 3) + thin(490, 110, 490, 440, INK, 3)
    + T(210, 160, 'speed', 's') + T(395, 160, 'round 1', 's') + T(585, 160, 'round 2', 's') + ''.join(T(210, 245 + 80 * k, w, 's') for k, w in enumerate(('slow', 'medium', 'fast'))) + path('M690,520 L760,450 L775,465 L705,535Z', YEL) + path('M690,520 L685,545 L705,535Z', INK))
put(BR, 'setup.e2.0', title('Black paper and shiny foil') + tbl() + tumbler(150, 280, 190, 220, '#3a3a42') + tumbler(460, 280, 190, 220, '#eef1f6') + ''.join(thin(480 + 30 * k, 300, 470 + 30 * k, 490, '#c9ced8', 4) for k in range(5)) + T(245, 550, 'black paper', 's') + T(555, 550, 'shiny foil', 's'))
put(BR, 'setup.e2.1', title('The same water in each') + tbl() + tumbler(150, 330, 160, 170, '#3a3a42') + tumbler(490, 330, 160, 170, '#eef1f6') + path('M340,170 L460,170 L440,260 Q400,300 360,260Z', '#cfe9f7') + path('M400,300 L400,330 M390,320 L400,332 L410,320', 'none', 5) + T(400, 150, '150 ml from one jug', 's') + T(400, 560, 'same amount in both', 's'))
put(BR, 'setup.e2.2', title('Side by side in the sun') + rect(-10, 450, 820, 160, '#c9a06a', 0) + rect(60, 60, 680, 380, '#bfe3f5', 6) + thin(400, 60, 400, 440, INK, 6) + tumbler(160, 300, 140, 150, '#3a3a42') + tumbler(500, 300, 140, 150, '#eef1f6') + sun(120, 150, 36) + circ(660, 160, 50, '#fff') + thin(660, 160, 660, 125, INK, 5) + thin(660, 160, 685, 175, INK, 5) + T(660, 250, '30 min', 's') + T(400, 540, 'tumblers on a sunny window sill', 's'))

# ---------- how we breathe ----------
def mangrove(x):
    roots = ''.join(path(f'M{x},330 Q{x + d * .6},270 {x + d},440', 'none', 8, BROWN) for d in (-110, -60, 60, 110))
    return roots + rect(x - 14, 190, 28, 150, BROWN, 4) + circ(x, 170, 70, '#3b7a2c') + circ(x - 50, 210, 45, '#4f9a3c') + circ(x + 50, 210, 45, '#4f9a3c')
put(BRE, 'term.37', title('Mangroves at low tide') + rect(-10, 90, 820, 350, '#bfe3f5', 0) + rect(-10, 430, 820, 180, '#7b5a3a', 0) + ''.join(mangrove(x) for x in (170, 400, 630)) + T(400, 560, 'roots stand up out of the mud to breathe', 's'))
def upbottle(level):
    return path('M300,70 L500,70 L500,300 Q500,360 425,385 L425,450 L375,450 L375,385 Q300,360 300,300Z', '#e7f3fa') + path(f'M{300 + max(0, level - 300) * 0},{level} L500,{level} L500,300 Q500,360 425,385 L425,450 L375,450 L375,385 Q300,360 300,300Z', '#9fd4f2')
STRAW = path('M400,150 L400,480 L660,480 L700,400', 'none', 9, '#e8593b')
put(BRE, 'setup.e3.0', title('Bottle upside down in a bucket') + bucket(200, 330, 400, 200, 400) + upbottle(70) + STRAW + T(400, 570, 'a straw goes up into the full bottle', 's'))
put(BRE, 'setup.e3.1', title('Air pushes the water out') + bucket(200, 330, 400, 200, 400) + upbottle(240) + ''.join(circ(x, y, r, '#fff') for x, y, r in ((340, 130, 14), (420, 170, 20), (460, 110, 12), (380, 90, 9))) + STRAW + T(400, 570, 'the air takes the water\u2019s place', 's'))

# ---------- community and transport ----------
put(COMM, 'expl.8', title('Emergency numbers by the door') + rect(160, 90, 480, 440, '#fff', 20) + circ(400, 120, 12, RED) + ''.join(T(220, 210 + 60 * k, n, 't', 'start') + T(340, 210 + 60 * k, w, 's', 'start') for k, (n, w) in enumerate((('112', 'any emergency'), ('108', 'ambulance'), ('101', 'fire'), ('1098', 'child help'))))
    + T(400, 470, 'Home address:', 's') + thin(220, 500, 580, 500, INK, 3))
put(TR, 'term.19', title('A PIN code on an envelope') + rect(120, 120, 560, 380, '#fff', 10) + path('M120,120 L400,330 L680,120', 'none', 4) + rect(500, 140, 150, 100, '#f6d57a', 6) + T(575, 200, 'stamp', 's') + ''.join(T(220, 380 + 34 * k, t, 's', 'start') for k, t in enumerate(('Name', 'Street, town'))) + ''.join(rect(390 + 46 * k, 430, 40, 50, '#fff', 4) for k in range(6)) + T(525, 420, 'PIN', 's'))
put(TR, 'term.22', title('A flyover above a crossing') + rect(-10, 440, 820, 170, '#6b7385', 0) + thin(0, 520, 800, 520, '#fff', 4) + rect(-10, 250, 820, 40, '#8f8f98', 0) + ''.join(rect(x, 290, 36, 150, '#aab3c2', 2) for x in (150, 400, 650)) + rect(130, 195, 70, 55, '#4aa3df', 8) + rect(400, 205, 80, 45, YEL, 8) + circ(150, 252, 10, '#3a3a42') + circ(185, 252, 10, '#3a3a42') + circ(415, 252, 10, '#3a3a42') + circ(465, 252, 10, '#3a3a42')
    + rect(110, 420, 90, 40, RED, 8) + rect(260, 400, 90, 40, GREEN, 8) + T(400, 150, 'the road goes up and over', 's') + T(400, 570, 'the crossing stays below', 's'))
put(TR, 'term.23', title('A long line of vehicles') + rect(-10, 380, 820, 220, '#6b7385', 0) + ''.join(rect(40 + 145 * k, 330, 105, 50, ('#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#f28c28')[k % 5], 8) + circ(65 + 145 * k, 385, 12, '#3a3a42') + circ(125 + 145 * k, 385, 12, '#3a3a42') + rect(60 + 145 * k, 310, 55, 30, '#cfe9f7', 5) for k in range(5)) + thin(0, 500, 800, 500, '#fff', 4) + T(400, 150, 'all stopped, nose to tail', 's') + T(400, 570, 'a traffic jam', 't'))
# ---------- insects ----------
def tissue(x, y, lab): return rect(x, y, 70, 70, '#fff', 6) + T(x + 35, y + 100, lab, 't')
put(INS, 'setup.e1.1', title('Four foods on tissue squares') + card(140, 150, 520, 230) + ''.join(tissue(190 + 110 * k, 190, 'ABCD'[k]) for k in range(4)) + path('M140,520 Q145,570 200,570 Q255,570 260,520Z', '#c9ced8') + path('M300,520 Q305,570 360,570 Q415,570 420,520Z', '#c9ced8') + T(400, 465, 'in a row on the card', 's') + T(560, 560, 'two katoris', 's', 'start'))
put(INS, 'setup.e1.2', title('The card taped beside the trail') + rect(-10, 380, 820, 230, '#c9a06a', 0) + path('M30,470 L770,470', 'none', 20, '#6b4a3a') + ''.join(dot(60 + 90 * k, 470, 9, '#2b1d14') for k in range(8)) + card(200, 300, 300, 80) + ''.join(rect(215 + 70 * k, 315, 50, 50, '#fff', 4) for k in range(4)) + thin(200, 340, 160, 340, '#e8c14a', 10) + thin(500, 340, 540, 340, '#e8c14a', 10) + rect(600, 250, 100, 70, '#2b2b33', 12) + T(650, 300, '60 s', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"') + T(400, 560, 'every square the same distance from the trail', 's'))
put(INS, 'setup.e2.0', title('A card on four bottle caps') + rect(-10, 450, 820, 160, '#c9a06a', 0) + ''.join(rect(x, 400, 60, 50, '#4aa3df', 6) for x in (150, 590)) + path('M120,380 L680,380 L640,330 L160,330Z', CARD) + ''.join(rect(x, 420, 60, 30, '#e8593b', 6) for x in (250, 490)) + T(400, 540, 'one cap under each corner', 's') + T(400, 150, 'the card rests flat on all four', 's'))
put(INS, 'term.12', title('A caterpillar and her breathing dots') + rect(-10, 380, 820, 220, '#7ab648', 0) + ''.join(circ(150 + 60 * k, 340, 48, '#6fbf4a') + dot(150 + 60 * k, 340, 7, '#3b7a2c') for k in range(8)) + circ(660, 330, 50, ORG) + dot(680, 318, 7) + thin(640, 285, 625, 240, INK, 5) + T(400, 520, 'a row of small dots along her body', 's') + T(400, 560, 'she breathes through them', 's'))
# ---------- inside a cell ----------
put(CELL, 'setup.e1.0', title('Three equal potato blocks') + tbl() + ''.join(rect(120 + 190 * k, 320, 130, 130, '#f3e6b0', 8) + T(185 + 190 * k, 400, '3 cm', 's') for k in range(3)) + rect(120, 480, 560, 40, '#f6d57a', 4) + ''.join(thin(120 + 56 * k, 480, 120 + 56 * k, 500 if k % 5 else 515, INK, 3) for k in range(11)) + T(400, 250, 'each block about 3 cm on every side', 's'))
put(CELL, 'setup.e1.1', title('Blocks under dark red water') + tumbler(250, 200, 300, 280, STEEL) + path('M262,260 L538,260 L520,478 L280,478Z', '#8c1c2e') + ''.join(rect(290 + 70 * k, 400, 60, 60, '#f3e6b0', 6).replace('fill="#f3e6b0"', 'fill="#d8a0a8"') for k in range(3)) + circ(660, 280, 70, '#fff') + thin(660, 280, 660, 225, INK, 5) + thin(660, 280, 695, 295, INK, 5) + T(400, 540, 'cover all three blocks, then note the time', 's'))
put(CELL, 'expl.0', title('How deep the colour went') + ''.join(rect(90 + 220 * k, 170, 180, 180, '#8c1c2e', 8) + rect(90 + 220 * k + rim, 170 + rim, 180 - 2 * rim, 180 - 2 * rim, '#f3e6b0', 4) + T(180 + 220 * k, 420, f'{h} hour' + ('s' if k else ''), 't') + T(180 + 220 * k, 460, f'rim {mm} mm', 's') for k, (rim, h, mm) in enumerate(((16, 1, 2), (32, 4, 4), (64, 16, 8)))) + T(400, 540, 'the colour creeps in more slowly each time', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

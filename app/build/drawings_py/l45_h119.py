"""Code-drawn diagrams for Science units: speed L5, spinning L5, swings and pendulums L5.
python3 app/build/drawings_py/l45_h119.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, arrow, INK, g
from l45_h4 import rect, path, thin, dashed, T, title, ground, sc, pol, wl, sine, sun, clock, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, CREAM

SP, SN, PE = 'sci.motion.speed.L5', 'sci.motion.spinning.L5', 'sci.motion.swings-and-pendulums.L5'
WATER, WOOD, BOARD = '#7cc4ee', '#c98f4e', '#e7d3a3'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)

# ---------- shared pieces ----------
def waves(y0, y1, col=WATER):
    b = rect(-10, y0, 820, y1 - y0, col, 0)
    for k in range(3): b += wl(sine(20, y0 + 30 + k * 40, 760, 7, 90, k), '#fff', 4)
    return b
def ferry(cx, cy, s=1, flip=False):
    b = poly([(-110, 0), (110, 0), (85, 40), (-85, 40)], '#8a5a2b') + rect(-70, -48, 140, 48, '#f4e9c8', 6) + poly([(-82, -48), (82, -48), (60, -78), (-60, -78)], '#3b8fc4')
    b += ''.join(rect(-50 + k * 40, -34, 26, 22, SKY, 4) for k in range(3))
    return f'<g transform="translate({cx} {cy}) scale({-s if flip else s} {s})">{b}</g>'
def boat(cx, cy, s=1):
    b = poly([(-100, 0), (100, 0), (70, 40), (-70, 40)], '#c0392b') + thin(0, 0, 0, -140, INK, 6) + poly([(8, -135), (8, -15), (80, -15)], '#fff') + poly([(-8, -125), (-8, -15), (-60, -15)], '#ffd84a')
    return sc(b, cx, cy, s)
def bus(cx, cy, s=1, f='#f2b01e'):
    b = rect(-110, -60, 220, 90, f, 14) + ''.join(rect(-92 + k * 52, -44, 40, 34, SKY, 4) for k in range(4)) + rect(-110, -2, 220, 8, INK, 0)
    b += circ(-62, 32, 22, '#3a3a45') + circ(62, 32, 22, '#3a3a45') + circ(-62, 32, 8, '#ccc') + circ(62, 32, 8, '#ccc')
    return sc(b, cx, cy, s)
def planet(cx, cy, r): return circ(cx, cy, r, '#4aa3df') + path(f'M{cx-r*.5},{cy-r*.6} q{r*.5},{r*.2} {r*.3},{r*.7} q-{r*.5},0 -{r*.3},-{r*.7}', GREEN, 3) + path(f'M{cx+r*.2},{cy+r*.2} q{r*.5},-{r*.1} {r*.55},{r*.35} q-{r*.4},{r*.3} -{r*.55},-{r*.35}', GREEN, 3)
def satellite(cx, cy, s=1, rot=0):
    b = rect(-22, -22, 44, 44, '#d9dde6', 6) + rect(-100, -12, 70, 24, '#2f5fae', 2) + rect(30, -12, 70, 24, '#2f5fae', 2) + thin(-22, 0, -30, 0) + thin(22, 0, 30, 0) + circ(0, 0, 8, YEL)
    return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">{b}</g>'
def gear(cx, cy, r, n, f, rot=0):
    pts, d = [], math.pi / n
    for i in range(n):
        a = 2 * i * d + rot
        for da, rr in ((-.5, .8), (-.25, 1), (.25, 1), (.5, .8)): pts.append((cx + r * rr * math.sin(a + da * d), cy - r * rr * math.cos(a + da * d)))
    return poly([(round(x), round(y)) for x, y in pts], f)
def stopwatch(cx, cy, r, label):
    return circ(cx, cy, r, '#fff') + rect(cx - 8, cy - r - 18, 16, 18, GREY, 3) + thin(cx, cy, cx + r * .5, cy - r * .5, RED, 5) + dot(cx, cy, 5) + T(cx, cy + r + 30, label, 's')
def ball(cx, cy, r, f='#b5822e'): return circ(cx, cy, r, f) + el(cx - r * .3, cy - r * .35, r * .22, r * .14, '#fff', -30, 'opacity=".5" stroke="none"')
def pend(px, py, bx, by, r, f=ORG, w=3):
    return thin(px, py, bx, by, INK, w) + circ(px, py, 7, GREY) + ball(bx, by, r, f)
def bar_top(x0, x1, y=70): return rect(x0, y - 18, x1 - x0, 18, WOOD, 4)
def table_edge(x=-10, y=380): return rect(x, y, 440, 40, WOOD, 4) + rect(x + 40, y + 40, 24, 180, '#a9794a', 2) + rect(x + 340, y + 40, 24, 180, '#a9794a', 2)
def eraser(cx, cy, s=1, rot=0): return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">' + rect(-34, -20, 68, 40, PINK, 6) + rect(-34, -20, 22, 40, BLUE, 6) + '</g>'
def swingarc(px, py, L, a0, a1, mk=True):
    x0, y0 = px + L * math.sin(math.radians(a0)), py + L * math.cos(math.radians(a0)); x1, y1 = px + L * math.sin(math.radians(a1)), py + L * math.cos(math.radians(a1))
    return f'<path d="M{x0:.0f},{y0:.0f} A{L},{L} 0 0 {1 if a1 > a0 else 0} {x1:.0f},{y1:.0f}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"' + (' marker-end="url(#a)"' if mk else '') + '/>'
def hang(px, py, L, ang): return px + L * math.sin(math.radians(ang)), py + L * math.cos(math.radians(ang))
def molecule():
    b = thin(0, 0, -90, 70, INK, 6) + thin(0, 0, 90, 70, INK, 6) + circ(0, 0, 55, RED) + circ(-90, 70, 32, BLUE) + circ(90, 70, 32, BLUE)
    return b + T(0, 12, 'O', 't') + T(-90, 82, 'H', 's') + T(90, 82, 'H', 's')
def grid(x, y, cw, rh, heads, rows):
    b = ''.join(rect(x + i * cw, y, cw, rh, '#ffe9a8', 0) + T(x + i * cw + cw / 2, y + rh * .65, h, 's') for i, h in enumerate(heads))
    return b + ''.join(rect(x + i * cw, y + (j + 1) * rh, cw, rh, '#fff', 0) for j in range(rows) for i in range(len(heads)))
def tape(x, y, w, h=26, rot=0): return f'<g transform="rotate({rot} {x} {y})">' + rect(x - w / 2, y - h / 2, w, h, '#f6c744', 3, 'opacity=".9"') + '</g>'
def door_view(): return rect(250, 100, 300, 400, '#c98f4e', 6) + rect(272, 130, 256, 150, '#b27a3c', 4) + rect(272, 310, 256, 150, '#b27a3c', 4)

# ================= SPEED =================
put(SP, 'term.1', title('Distance') + rect(0, 250, 800, 130, '#6a6f7d', 0) + ''.join(rect(40 + k * 110, 312, 60, 8, '#fff6e0', 2) for k in range(7))
    + thin(150, 190, 150, 250, INK, 6) + poly([(150, 190), (210, 208), (150, 226)], RED) + thin(650, 190, 650, 250, INK, 6) + poly([(650, 190), (710, 208), (650, 226)], BLUE)
    + T(150, 170, 'start', 't') + T(650, 170, 'end', 't') + rect(150, 440, 500, 36, YEL, 6) + ''.join(thin(150 + k * 50, 440, 150 + k * 50, 440 + (22 if k % 2 == 0 else 14), INK, 3) for k in range(11)) + T(400, 520, 'tape measure: the distance', 's'))
put(SP, 'term.2', title('Time') + clock(400, 300, 170, .25) + T(400, 530, '15 minutes', 't'))
put(SP, 'term.4', title('Speed on a road sign') + rect(150, 420, 500, 100, '#6a6f7d', 0) + thin(250, 200, 250, 330, GREY, 12) + circ(250, 170, 78, '#fff') + circ(250, 170, 78, 'none').replace('fill="none"', f'fill="none" stroke="{RED}" style="stroke-width:12"')
    + T(250, 186, '60', 't').replace('class="t"', 'class="t" style="font-size:52px"') + T(250, 290, 'km/h', 's') + bus(540, 430, .9) + T(540, 340, 'bus', 's'))
put(SP, 'term.5', title('A knot is a boat speed') + waves(360, 600) + boat(400, 330, 1.5) + T(400, 560, '5 knots', 't'))
put(SP, 'term.16', title('The river carries things') + rect(-10, 120, 820, 360, '#c9a46a', 0).replace('class="o"', 'class="o" style="stroke:none"') + waves(180, 440, '#8fc5de')
    + ''.join(arrow(100 + k * 20, 220 + k * 70, 260 + k * 20, 220 + k * 70) for k in range(3)) + ball(500, 310, 42, '#8a5a2b') + dot(487, 300, 5, '#e8d7b8') + dot(505, 296, 5, '#e8d7b8') + dot(497, 322, 5, '#e8d7b8') + arrow(560, 310, 700, 310) + T(400, 540, 'the coconut moves at the river’s speed', 's'))
put(SP, 'term.17', title('Going against the current') + waves(300, 540) + ferry(400, 280, 1.2, True) + arrow(560, 170, 400, 170) + arrow(150, 400, 360, 400) + arrow(150, 470, 360, 470) + T(400, 580, 'slow past the bank', 't'))
put(SP, 'term.18', title('Going with the current') + waves(300, 540) + ferry(400, 280, 1.2, False) + arrow(260, 170, 700, 170) + arrow(150, 400, 360, 400) + arrow(150, 470, 360, 470) + T(400, 580, 'fast past the bank', 't'))
put(SP, 'term.20', title('A satellite circling') + planet(400, 340, 110) + f'<circle cx="400" cy="340" r="220" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>' + satellite(400, 120, .7) + arrow(520, 118, 640, 150) + T(400, 590, 'it keeps moving round', 's'))
put(SP, 'term.35', title('A train that floats') + rect(60, 400, 680, 40, '#8f8f98', 4) + rect(60, 440, 680, 30, '#6a6f7d', 0) + rect(190, 308, 420, 64, '#e8593b', 28) + ''.join(rect(230 + k * 80, 322, 56, 26, SKY, 4) for k in range(4)) + ''.join(wl(sine(200 + k * 140, 388, 80, 4, 40, 0), YEL, 4) for k in range(3)) + T(400, 520, 'a gap between train and track', 's') + arrow(400, 485, 400, 440).replace('y1="485" x2="400" y2="440"', 'y1="485" x2="400" y2="445"'))
put(SP, 'term.36', title('A rocket pushes gas down') + ground(500) + poly([(340, 330), (460, 330), (400, 440)], '#ffa21f') + poly([(365, 330), (435, 330), (400, 400)], '#ffe27a') + rect(360, 130, 80, 210, '#f4f4f8', 30) + poly([(360, 160), (440, 160), (400, 70)], RED) + circ(400, 220, 20, SKY) + poly([(360, 300), (320, 350), (360, 340)], RED) + poly([(440, 300), (480, 350), (440, 340)], RED)
    + ''.join(circ(x, 480, r, '#e9e9ee') for x, r in ((300, 40), (360, 34), (440, 34), (500, 40))) + arrow(560, 320, 560, 180) + T(560, 350, 'rocket goes up', 's') + arrow(160, 340, 160, 470) + T(160, 320, 'gas goes down', 's'))
put(SP, 'term.31', title('A bow stores a push') + path('M440,100 Q590,300 440,500', 'none', 14, '#8a5a2b') + thin(440, 100, 250, 300, INK, 3) + thin(440, 500, 250, 300, INK, 3) + arrow(250, 300, 690, 300) + poly([(660, 285), (700, 300), (660, 315)], '#c9ced8') + T(330, 160, 'string pulled back', 's') + T(560, 560, 'the bent bow wants to spring back', 's'))
put(SP, 'term.54', title('A water molecule') + g(molecule(), 400, 280, 1.6) + T(400, 560, 'three joined balls', 's'))
put(SP, 'term.42', title('A shock wave cone') + ''.join(f'<circle cx="{x}" cy="300" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/>' for x, r in ((250, 160), (350, 107), (450, 53))) + thin(550, 300, 130, 130, INK, 4) + thin(550, 300, 130, 470, INK, 4)
    + g(poly([(-90, 0), (40, -16), (110, 0), (40, 16)], '#c9ced8') + poly([(-20, 0), (-70, -50), (-50, 0)], '#8f8f98') + poly([(-20, 0), (-70, 50), (-50, 0)], '#8f8f98') + poly([(-90, 0), (-110, -30), (-90, -4)], RED), 550, 300, .9) + arrow(620, 300, 740, 300) + T(260, 560, 'sound waves pile up into a cone', 's'))
put(SP, 'term.41', title('Outrunning its own sound') + '<circle cx="230" cy="320" r="120" fill="none" stroke="' + BLUE + '" stroke-width="4"/><circle cx="230" cy="320" r="70" fill="none" stroke="' + BLUE + '" stroke-width="4"/>'
    + g(poly([(-90, 0), (40, -16), (110, 0), (40, 16)], '#c9ced8') + poly([(-20, 0), (-70, -50), (-50, 0)], '#8f8f98') + poly([(-20, 0), (-70, 50), (-50, 0)], '#8f8f98') + poly([(-90, 0), (-110, -30), (-90, -4)], RED), 600, 320, .9) + arrow(670, 320, 760, 320) + T(230, 480, 'sound', 's') + T(600, 400, 'jet', 's') + T(400, 560, 'the jet is far ahead of its sound', 's'))
put(SP, 'term.46', title('A satellite to your phone') + satellite(400, 140, .8) + thin(400, 190, 400, 350, INK, 4).replace('stroke-width="4"', 'stroke-width="4" stroke-dasharray="10 9"') + rect(340, 360, 120, 200, '#2a2f45', 16) + rect(352, 385, 96, 140, '#9fd3f2', 4) + circ(400, 545, 6, '#8f8f98') + T(560, 280, 'signal', 's'))
put(SP, 'term.44', title('A cycle’s speed dial') + circ(400, 320, 190, '#fff') + ''.join(thin(*pol(400, 320, 170, a), *pol(400, 320, 150, a), INK, 5) for a in range(-120, 121, 30)) + thin(400, 320, *pol(400, 320, 140, 50), RED, 9) + circ(400, 320, 16, INK) + T(400, 440, 'km/h', 't'))
put(SP, 'expl.6', title('A river adds or takes away') + waves(230, 600) + ferry(200, 210, .7, False) + arrow(60, 120, 340, 120) + T(200, 95, 'with the river: long', 's') + arrow(130, 330, 280, 330) + T(200, 365, 'river', 's')
    + ferry(600, 210, .7, True) + arrow(740, 120, 640, 120) + T(600, 95, 'against: short', 's') + arrow(480, 430, 630, 430) + T(560, 465, 'river', 's') + T(400, 560, 'same ferry, same engine', 's'))
put(SP, 'expl.8', title('Fast, yet nearly still together') + planet(400, 840, 520).replace('#4aa3df', '#4aa3df') + satellite(330, 200, .4) + satellite(470, 200, .4) + arrow(150, 130, 340, 130) + arrow(460, 130, 650, 130) + T(245, 100, '28,000 km/h', 's') + T(555, 100, '28,000 km/h', 's') + arrow(375, 250, 425, 250) + T(400, 290, '1 cm per second', 's'))
put(SP, 'story.0', title('Pointed upstream, going across') + rect(-10, 100, 820, 400, '#b98c56', 0) + ''.join(arrow(110 + k * 190, 130, 110 + k * 190, 250) for k in range(4)).replace('class="o"', 'class="o" style="stroke:#fff"') + dashed([(400, 460), (400, 140)], INK, 4)
    + g(poly([(-26, 90), (26, 90), (30, -40), (0, -85), (-30, -40)], '#8a5a2b') + rect(-22, -10, 44, 70, '#f4e9c8', 4) + poly([(-24, -10), (24, -10), (22, 20), (-22, 20)], '#3b8fc4'), 400, 330, 1.2, -18) + T(400, 560, 'bow points up the river; the path goes straight across', 's') + T(140, 290, 'current', 's'))
put(SP, 'story.2', title('A coconut drifts by') + rect(-10, 330, 820, 270, '#8fc5de', 0) + ''.join(wl(sine(0, 380 + k * 55, 800, 6, 100, k), '#fff', 4) for k in range(3)) + rect(600, 250, 30, 100, '#7a5230', 4) + ''.join(circ(x, y, r, '#5fae4a') for x, y, r in ((560, 190, 70), (640, 160, 80), (700, 220, 65), (610, 230, 60)))
    + ''.join(circ(x, 420, 22, '#fff') for x in (220, 255, 300, 345, 190)) + ball(280, 410, 36, '#8a5a2b') + ''.join(el(x, 400 + k * 6, 24, 9, GREEN, 15 * k - 10) for k, x in enumerate((205, 340, 245))) + arrow(430, 440, 560, 440) + T(400, 570, 'carried by the water', 's'))
put(SP, 'setup.e1.0', title('Mark the two ends') + rect(60, 220, 680, 190, '#e4cf9d', 0) + tape(100, 315, 22, 170, 0) + tape(700, 315, 22, 170, 0) + rect(100, 450, 600, 34, YEL, 6) + ''.join(thin(100 + k * 40, 450, 100 + k * 40, 450 + (24 if k % 5 == 0 else 14), INK, 3) for k in range(16)) + T(100, 200, 'start', 's') + T(700, 200, 'start', 's') + T(400, 540, 'write the length', 's'))
put(SP, 'setup.e2.0', title('Three lines, 2 metres apart') + rect(60, 200, 680, 200, '#e4cf9d', 0) + ''.join(tape(x, 300, 20, 180) for x in (160, 400, 640)) + T(160, 180, 'start', 's') + T(400, 180, 'middle', 's') + T(640, 180, 'end', 's') + arrow(170, 450, 390, 450) + arrow(410, 450, 630, 450) + T(280, 490, '2 m', 's') + T(520, 490, '2 m', 's'))

# ================= SPINNING =================
put(SN, 'term.1', title('The turning line') + door_view() + ''.join(rect(238, y, 20, 40, GREY, 3) for y in (150, 420)) + dashed([(248, 80), (248, 530)], RED, 5) + T(150, 300, 'hinge line', 's') + T(400, 560, 'the door turns about this line', 's') + thin(520, 300, 520, 300, INK, 2) + circ(515, 300, 14, YEL))
put(SN, 'term.2', title('A door hinge') + rect(250, 130, 120, 340, '#c9ced8', 4) + rect(430, 130, 120, 340, '#c9ced8', 4) + ''.join(rect(350, y, 100, 60, '#9aa1ae', 14) for y in (130, 220, 310, 410)).replace('height="60"', 'height="60"') + rect(386, 120, 28, 360, '#6a6f7d', 4) + ''.join(circ(x, y, 6, INK) for x in (290, 330, 470, 510) for y in (180, 420)) + T(400, 550, 'a pin to turn on', 's'))
put(SN, 'term.3', title('A long spanner') + rect(220, 306, 460, 48, '#c9ced8', 20) + poly([(150, 330), (185, 292), (255, 292), (290, 330), (255, 368), (185, 368)], '#c9ced8') + poly([(185, 305), (255, 305), (270, 330), (255, 355), (185, 355), (170, 330)], '#6a6f7d') + circ(220, 330, 8, INK) + T(480, 420, 'long handle', 's') + T(220, 270, 'nut', 's'))
put(SN, 'term.9', title('Level') + poly([(400, 340), (330, 480), (470, 480)], '#8a5a2b') + rect(120, 320, 560, 24, WOOD, 4) + rect(150, 250, 90, 70, STEEL, 4) + rect(560, 250, 90, 70, STEEL, 4) + circ(400, 332, 10, INK) + T(400, 530, 'equal weights, equal distances', 's') + T(400, 210, 'balanced', 't'))
put(SN, 'term.10', title('Clockwise') + circ(400, 300, 170, '#fff') + ''.join(thin(*pol(400, 300, 158, a), *pol(400, 300, 140, a), INK, 4) for a in range(0, 360, 30)) + thin(400, 300, 400, 190, INK, 7) + thin(400, 300, 480, 300, INK, 7) + circ(400, 300, 9, INK) + f'<path class="o n" d="M260,150 A190,190 0 0 1 540,150" marker-end="url(#a)" style="stroke:{RED}"/>' + T(400, 560, 'the way a clock turns', 's'))
put(SN, 'term.11', title('Anticlockwise') + circ(400, 300, 170, '#fff') + ''.join(thin(*pol(400, 300, 158, a), *pol(400, 300, 140, a), INK, 4) for a in range(0, 360, 30)) + thin(400, 300, 400, 190, INK, 7) + thin(400, 300, 480, 300, INK, 7) + circ(400, 300, 9, INK) + f'<path class="o n" d="M540,150 A190,190 0 0 0 260,150" marker-end="url(#a)" style="stroke:{BLUE}"/>' + T(400, 560, 'the other way round', 's'))
put(SN, 'term.12', title('A bar lifts a stone') + poly([(330, 420), (270, 520), (390, 520)], '#8a5a2b') + g(rect(-260, -12, 520, 24, WOOD, 4), 330, 408, 1, -14) + circ(330, 410, 9, INK) + el(150, 418, 52, 38, '#9aa1ae', -14) + ground(520) + arrow(560, 230, 560, 320) + T(560, 200, 'push down', 's'))
put(SN, 'term.16', title('Gears pass the turn') + gear(300, 300, 130, 12, '#e8593b') + gear(520, 300, 90, 8, BLUE, math.pi / 8) + circ(300, 300, 28, '#fff6e0') + circ(520, 300, 20, '#fff6e0') + f'<path class="o n" d="M300,130 A170,170 0 0 1 440,200" marker-end="url(#a)" style="stroke-width:3"/>' + T(300, 500, 'big wheel turns slowly', 's') + T(520, 540, 'small one turns fast', 's'))
put(SN, 'term.20', title('The centre of the weight') + rect(220, 170, 360, 300, '#d9a95b', 8) + thin(220, 170, 580, 470, '#b27a3c', 2) + thin(580, 170, 220, 470, '#b27a3c', 2) + circ(400, 320, 16, RED) + T(400, 540, 'the balance point', 't'))
put(SN, 'term.21', title('A leaning tower of books') + ground(500) + ''.join(rect(x, 500 - 50 * (i + 1), 280, 50, c, 4) for i, (x, c) in enumerate(((260, RED), (290, BLUE), (330, GREEN), (370, YEL)))) + dashed([(445, 130), (445, 500)], RED, 4) + circ(445, 330, 8, RED) + T(445, 110, 'weight line', 's') + T(445, 560, 'falls when it leaves the base', 's'))
put(SN, 'term.33', title('Radius') + circ(400, 320, 200, '#ffe9a8') + thin(400, 320, 600, 320, RED, 8) + circ(400, 320, 8, INK) + T(500, 300, 'radius', 't') + T(400, 570, 'centre to edge', 's'))
put(SN, 'term.34', title('Not quite round') + f'<circle cx="400" cy="320" r="210" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>' + el(400, 320, 210, 185, '#4aa3df') + path('M300,230 q60,-20 90,30 q-30,50 -90,-30', GREEN, 3) + path('M450,300 q60,-10 80,40 q-40,40 -80,-40', GREEN, 3) + T(400, 575, 'flatter at top and bottom', 's'))
put(SN, 'term.51', title('A bent molecule') + g(molecule(), 400, 270, 1.7) + T(400, 560, 'three balls joined at an angle', 's'))
put(SN, 'term.54', title('The Moon in front of the Sun') + sun(300, 300, 120) + circ(400, 300, 105, '#3a3d52') + T(300, 520, 'Sun', 't') + T(520, 520, 'Moon', 't'))
put(SN, 'expl.0', title('Which push turns the door?') + rect(80, 270, 620, 40, '#8a5a2b', 2).replace('x="80"', 'x="80"') + rect(80, 280, 40, 20, '#6a6f7d', 2) + circ(100, 290, 12, INK) + T(100, 250, 'hinge', 's')
    + arrow(100, 440, 100, 330).replace('y2="330"', 'y2="332"') + T(100, 480, 'at the hinge', 's') + T(100, 505, 'no turn', 's') + arrow(560, 290, 340, 290) + T(450, 250, 'along the door', 's') + T(450, 345, 'no turn', 's') + circ(640, 290, 8, YEL) + arrow(640, 470, 640, 330) + T(640, 510, 'across, at the handle', 's') + T(640, 540, 'turns', 't'))
put(SN, 'setup.e1.0', title('A hanger on a door handle') + rect(300, 75, 200, 22, '#c9ced8', 10) + thin(400, 97, 400, 150, GREY, 8) + thin(400, 150, 120, 235, INK, 5) + thin(400, 150, 680, 235, INK, 5) + rect(120, 235, 560, 20, '#6ab04c', 4) + ''.join(thin(400 + k * 35, 255, 400 + k * 35, 273 + (14 if k % 4 == 0 else 0), INK, 3) for k in range(-8, 9)) + T(120, 320, '16', 's') + T(680, 320, '16', 's') + T(400, 325, '0', 's') + T(400, 470, 'a mark every 2 cm', 's'))
put(SN, 'setup.e1.1', '<rect width="800" height="600" fill="#f2e6c4"/>' + title('A level line on the wall') + rect(40, 290, 720, 22, YEL, 3) + rect(140, 300, 520, 20, '#6ab04c', 4) + thin(400, 150, 400, 300, GREY, 8) + circ(400, 140, 14, INK) + T(400, 400, 'bar level with the tape', 's') + T(120, 270, 'tape', 's'))
put(SN, 'setup.e1.2', title('Pegs to level the bar') + thin(400, 90, 400, 280, GREY, 8) + rect(130, 280, 540, 20, '#6ab04c', 4) + rect(122, 300, 24, 70, RED, 4) + rect(538, 300, 20, 60, BLUE, 4) + rect(562, 300, 20, 60, BLUE, 4) + T(134, 420, '1 peg', 's') + T(134, 450, 'far out', 's') + T(550, 420, '2 pegs', 's') + T(550, 450, 'close in', 's') + thin(130, 140, 130, 140, INK, 1) + T(400, 530, 'level', 't'))
put(SN, 'setup.e1.3', title('Fill in the table') + grid(110, 120, 190, 62, ['pegs', 'distance', 'product'], 5) + T(400, 520, 'one row for each try', 's'))

# ================= PENDULUMS =================
put(PE, 'term.0', bar_top(250, 550) + swingarc(400, 70, 330, -25, 25) + thin(400, 70, 400, 330, INK, 3) + circ(400, 70, 7, GREY) + circ(400, 355, 26, '#e8c14a') + circ(400, 355, 12, CREAM) + rect(392, 380, 16, 120, '#e8c14a', 3) + rect(408, 450, 24, 14, '#e8c14a', 2) + rect(408, 475, 18, 14, '#e8c14a', 2))
put(PE, 'term.1', bar_top(250, 550) + thin(400, 70, 400, 330, INK, 3) + eraser(400, 365, 1.3, 0) + dot(400, 335, 6) + T(400, 520, 'thread tied round the eraser', 's'))
put(PE, 'term.2', title('A thread from the table edge') + table_edge(-10, 250) + thin(430, 290, 430, 500, INK, 3) + T(560, 400, 'hangs straight down', 's'))
put(PE, 'term.3', title('Tape holds the thread') + table_edge(-10, 250) + tape(420, 240, 70, 30, 0) + thin(430, 290, 430, 480, INK, 3) + eraser(430, 510, .9) + T(430, 190, 'tape', 's') + thin(430, 215, 430, 230, INK, 2))
put(PE, 'term.4', bar_top(250, 550) + thin(400, 70, 400, 280, INK, 3) + ball(400, 300, 28, ORG) + arrow(500, 420, 300, 420) + arrow(300, 470, 500, 470) + arrow(500, 520, 300, 520) + T(560, 428, 'left', 's') + T(240, 478, 'right', 's') + T(560, 528, 'left', 's'))
put(PE, 'term.5', bar_top(100, 400) + pend(250, 70, 250, 410, 28) + swingarc(250, 70, 340, -20, 20) + stopwatch(580, 270, 80, '2 seconds'))
put(PE, 'term.8', bar_top(100, 500) + pend(250, 70, 250, 400, 36) + dot(250, 400, 5) + thin(310, 70, 310, 400, RED, 4) + thin(300, 70, 320, 70, RED, 4) + thin(300, 400, 320, 400, RED, 4) + T(380, 240, 'length', 't') + rect(600, 70, 40, 360, '#f6c744', 4) + ''.join(thin(600, 70 + k * 20, 600 + (28 if k % 5 == 0 else 16), 70 + k * 20, INK, 3) for k in range(19)) + T(620, 470, 'ruler', 's'))
put(PE, 'term.9', title('Length times length') + ''.join(rect(220 + i * 120, 120 + j * 120, 120, 120, '#ffe9a8' if (i + j) % 2 else '#f6c744', 0) for i in range(3) for j in range(3)) + T(400, 100, '3', 't') + T(190, 250, '3', 't').replace('x="190"', 'x="190"') + T(400, 570, '3 × 3 = 9 squares', 't'))
put(PE, 'term.14', bar_top(250, 550) + pend(400, 70, 400, 310, 40) + arrow(400, 360, 400, 500) + T(400, 540, 'pull towards the Earth', 's'))
put(PE, 'term.20', title('The anchor rocks') + gear(400, 400, 130, 14, '#d9a95b') + circ(400, 400, 22, INK) + path('M270,330 Q280,190 400,190 Q520,190 530,330 L500,330 Q490,230 400,230 Q310,230 300,330Z', '#8f8f98', 3) + poly([(262, 320), (310, 320), (300, 372)], '#6a6f7d') + poly([(490, 320), (538, 320), (500, 372)], '#6a6f7d') + circ(400, 200, 12, INK) + arrow(330, 140, 470, 140) + T(400, 120, 'rocks', 's') + T(400, 580, 'lets one tooth through at a time', 's'))
put(PE, 'term.22', title('A wheel with teeth') + gear(400, 320, 200, 16, '#d9a95b') + circ(400, 320, 40, '#fff6e0') + circ(400, 320, 10, INK) + T(400, 580, 'teeth', 't'))
put(PE, 'term.24', bar_top(250, 550) + dashed([(400, 70), (400, 480)], GREY, 3) + thin(400, 70, *hang(400, 70, 400, 50), INK, 3) + ball(*hang(400, 70, 400, 50), 36, ORG) + swingarc(400, 70, 200, 0, 50, False).replace('stroke="#1f2440"', 'stroke="#e8593b"') + T(470, 330, '50°', 's') + T(400, 570, 'a big swing', 't'))
put(PE, 'term.33', title('Height of a wave') + wl(sine(60, 300, 700, 110, 280), BLUE, 7) + thin(60, 300, 760, 300, GREY, 2) + thin(270, 190, 270, 300, RED, 6) + thin(258, 190, 282, 190, RED, 4) + T(350, 260, 'height', 't') + T(400, 520, 'from the middle to the top', 's'))
put(PE, 'term.34', title('One line is four times as long') + rect(120, 200, 100, 30, STEEL, 4) + T(170, 270, '1', 't') + rect(120, 340, 400, 30, YEL, 4) + T(320, 410, '4', 't') + ''.join(thin(120 + k * 100, 340, 120 + k * 100, 380, INK, 3) for k in range(5)))
put(PE, 'term.36', bar_top(100, 700) + pend(300, 70, *hang(300, 70, 330, 20), 32, RED) + pend(500, 70, *hang(500, 70, 330, 20), 32, BLUE) + swingarc(300, 70, 330, -25, 25, False) + swingarc(500, 70, 330, -25, 25, False) + arrow(300, 520, 360, 520) + arrow(500, 520, 560, 520) + T(400, 575, 'same swing, same time', 's'))
put(PE, 'term.39', title('A heavy ball on a long wire') + rect(300, 70, 200, 22, WOOD, 4) + thin(400, 92, 400, 380, INK, 3) + ball(400, 430, 50, '#c9a43a') + el(400, 510, 300, 55, '#e4cf9d') + ''.join(rect(400 + 220 * math.cos(a) - 7, 510 + 42 * math.sin(a) - 22, 14, 34, '#8a5a2b', 3) for a in [k * math.pi / 6 for k in range(12)]) + T(400, 590, 'ring of pegs on the floor', 's'))
put(PE, 'term.43', bar_top(300, 500) + thin(400, 70, 330, 250, INK, 4) + circ(330, 250, 12, GREY) + thin(330, 250, 480, 410, INK, 4) + ball(330, 250, 20, RED) + ball(480, 410, 34, BLUE) + circ(400, 70, 7, GREY))
put(PE, 'term.48', title('The Moon goes round the Earth') + planet(400, 310, 110) + f'<circle cx="400" cy="310" r="230" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 8"/>' + circ(630, 310, 40, '#c9ced8') + circ(618, 300, 8, '#aab4c4') + circ(640, 325, 6, '#aab4c4') + T(400, 580, 'a circle of its own', 's'))
put(PE, 'expl.4', rect(-10, 540, 410, 70, '#6ab04c', 0) + '<rect x="400" y="540" width="420" height="70" fill="#b8bcc6" stroke="#1f2440" stroke-width="4"/>' + bar_top(40, 360) + pend(200, 70, *hang(200, 70, 260, 18), 30, ORG) + stopwatch(80, 440, 50, '2 s') + T(200, 590, 'Earth', 's') + bar_top(440, 760) + pend(600, 70, *hang(600, 70, 260, 18), 30, ORG) + stopwatch(480, 440, 50, 'about 5 s') + T(600, 590, 'Moon', 's'))
put(PE, 'expl.17', bar_top(60, 180) + thin(120, 70, 90, 170, INK, 3) + thin(90, 170, 160, 260, INK, 3) + circ(120, 70, 7, GREY) + ball(90, 170, 14, GREY) + ball(160, 260, 22, RED)
    + wl([(460 + 220 * math.sin(1.1 * t) * math.cos(.3 * t), 320 + 170 * math.sin(1.7 * t + .5)) for t in [k * .05 for k in range(0, 200)]], RED, 4) + wl([(460 + 220 * math.sin(1.1 * t + .012 * t * t) * math.cos(.3 * t), 320 + 170 * math.sin(1.7 * t + .5 + .05 * t * t)) for t in [k * .05 for k in range(0, 200)]], BLUE, 4)
    + T(120, 330, 'two starts,', 's') + T(120, 358, 'almost the same', 's') + T(560, 580, 'then they go different ways', 's'))
put(PE, 'setup.e1.0', table_edge(-10, 130) + tape(430, 130, 70, 30) + thin(440, 156, 440, 400, INK, 3) + eraser(440, 430, 1) + rect(580, 140, 40, 400, '#f6c744', 4) + ''.join(thin(580, 140 + k * 20, 580 + (28 if k % 5 == 0 else 16), 140 + k * 20, INK, 3) for k in range(21)) + thin(470, 156, 570, 156, RED, 3) + thin(470, 430, 570, 430, RED, 3) + thin(520, 156, 520, 430, RED, 4) + T(690, 300, 'tape to the', 's') + T(690, 330, 'middle of', 's') + T(690, 360, 'the bob', 's'))
put(PE, 'setup.e1.3', title('Four lengths, four times') + grid(150, 130, 250, 66, ['length', 'time'], 4))
put(PE, 'setup.e2.0', bar_top(100, 700) + thin(250, 70, 250, 350, INK, 3) + eraser(250, 380, 1) + thin(550, 70, 550, 330, INK, 3) + circ(550, 380, 56, '#a9794a') + T(250, 520, 'light', 't') + T(550, 520, 'heavy', 't'))
put(PE, 'setup.e2.1', bar_top(100, 700) + thin(250, 70, 250, 380, GREY, 2) + dashed([(250, 70), (250, 380)], GREY, 2) + thin(250, 70, *hang(250, 70, 320, 8), INK, 3) + ball(*hang(250, 70, 320, 8), 30, ORG) + dashed([(480, 70), (480, 390)], GREY, 2) + thin(480, 70, *hang(480, 70, 320, 45), INK, 3) + ball(*hang(480, 70, 320, 45), 30, ORG) + T(250, 540, 'small swing', 't') + T(480, 540, 'wide swing', 't'))
put(PE, 'setup.e2.2', title('Times for each case') + grid(150, 130, 250, 66, ['light, small', 'time'], 4))
put(PE, 'story.0', path('M80,560 L80,260 Q400,-60 720,260 L720,560Z', '#efe3c5', 4) + thin(400, 100, 400, 380, INK, 3) + ball(400, 410, 46, '#d9a232') + el(400, 520, 300, 60, '#d9c9a3') + ''.join(rect(400 + 220 * math.cos(a) - 7, 520 + 42 * math.sin(a) - 22, 14, 34, '#8a5a2b', 3) for a in [k * math.pi / 6 for k in range(2, 12)]) + ''.join(rect(400 + 220 * math.cos(a) - 17, 520 + 42 * math.sin(a) - 4, 34, 10, '#8a5a2b', 2) for a in (0, math.pi / 6)))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

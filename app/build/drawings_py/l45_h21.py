"""Code-drawn diagrams for older Science units (courtship, biodiversity, conservation, balanced forces L4).
python3 app/build/drawings_py/l45_h21.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def A(x1, y1, x2, y2, col=RED, w=8):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; h = 24
    bx, by = x2 - ux * h, y2 - uy * h
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{INK}" stroke-width="{w+5}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {bx - uy * 17:.1f},{by + ux * 17:.1f} {bx + uy * 17:.1f},{by - ux * 17:.1f}" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def mango(x, y, s=1, rot=0):
    b = el(0, 0, 52, 62, '#f2a516', -20) + el(12, -10, 22, 30, '#f6c744', -20) + path('M-2,-60 Q10,-95 40,-92 Q30,-66 -2,-60Z', GREEN) + thin(-2, -60, -4, -48, INK, 5)
    return sc(b, x, y, s, rot)
def earth(x, y, r):
    return circ(x, y, r, BLUE) + path(f'M{x-r*.5},{y-r*.5} Q{x-r*.1},{y-r*.8} {x+r*.2},{y-r*.5} Q{x+r*.1},{y-r*.1} {x-r*.3},{y-r*.1}Z', GREEN) + path(f'M{x+r*.3},{y+r*.2} Q{x+r*.7},{y} {x+r*.6},{y+r*.55} Q{x+r*.4},{y+r*.7} {x+r*.3},{y+r*.2}Z', GREEN)
def lemon(x, y, s=1, rot=0):
    return sc(el(0, 0, 44, 30, '#ffe14a') + path('M-44,0 L-54,-4 L-44,-8Z', '#ffe14a') + path('M44,0 L54,4 L44,8Z', '#ffe14a') + thin(-20, -10, -8, -16, '#fff6b0', 5), x, y, s, rot)
def coconut(x, y, s=1):
    return sc(circ(0, 0, 36, BROWN) + dot(-10, -8, 5) + dot(8, -10, 5) + dot(-1, 4, 5), x, y, s)
def tree_top(x, y, s=1):
    return sc(rect(-8, 0, 16, 170, BROWN, 4) + ''.join(el(dx, -10 + dy, 80, 16, GREEN, r) for dx, dy, r in ((-60, 10, -30), (60, 10, 30), (0, -25, 0), (-40, -10, -60), (40, -10, 60))), x, y, s)

def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def bridge_deck(y=400): return rect(60, y, 680, 36, '#a8a8b0', 6)
def spring_balance(x, y, reading_y, label):
    return rect(x - 50, y, 100, 260, '#eef4f7', 10) + ''.join(thin(x - 50, y + 40 + k * 45, x - 28, y + 40 + k * 45, INK, 3) + T(x - 18, y + 47 + k * 45, str(k), 's', 'start') for k in range(5)) + rect(x + 8, reading_y, 54, 8, RED, 3)

def pan_balance():
    return (rect(380, 140, 40, 340, '#8f6a3a', 4) + rect(300, 480, 200, 24, BROWN, 6) + rect(110, 130, 580, 16, BROWN, 6) + circ(400, 138, 14, YEL)
        + thin(160, 146, 130, 310, INK, 3) + thin(160, 146, 230, 310, INK, 3) + thin(640, 146, 570, 310, INK, 3) + thin(640, 146, 710, 310, INK, 3)
        + path('M110,310 L250,310 Q230,360 180,360 Q130,360 110,310Z', STEEL) + path('M550,310 L730,310 Q700,360 640,360 Q580,360 550,310Z', STEEL)
        + el(150, 290, 28, 20, '#7a3b8c') + el(205, 290, 24, 18, '#b04ad1') + el(178, 268, 22, 18, '#7a3b8c') + rect(595, 262, 45, 48, GREY, 4) + rect(655, 275, 35, 35, GREY, 4))

U = 'sci.forces.balanced-forces.L4'
put(U, 'term.3', title('Lemon on a spring balance') + rect(300, 80, 200, 36, STEEL, 8) + thin(400, 116, 400, 140, INK, 5) + spring_balance(400, 140, 220, '')
    + thin(400, 400, 400, 435, INK, 5) + lemon(400, 470, 1.3, 90) + thin(462, 224, 520, 224, INK, 3) + T(570, 234, '1 N', 't') + T(400, 570, 'the spring pulls up as hard as Earth pulls down', 's'))
put(U, 'term.4', title('Mango on a stalk') + rect(220, 70, 360, 30, BROWN, 10) + thin(400, 100, 400, 190, '#3b7a2c', 8) + mango(400, 270, 1.3)
    + A(330, 340, 330, 520, RED) + T(330, 565, 'Earth pulls down', 's') + A(520, 340, 520, 160, BLUE) + T(660, 240, 'stalk pulls up', 's') + T(660, 270, 'same size', 's'))
put(U, 'term.5', title('Net force on a cart') + ground(430) + rect(250, 330, 260, 60, '#d9a04e', 6) + circ(300, 400, 28, '#555') + circ(460, 400, 28, '#555') + dot(300, 400, 8, STEEL) + dot(460, 400, 8, STEEL)
    + A(250, 360, 160, 360, GREY, 8) + T(150, 320, 'rubbing 20 N', 's') + A(510, 360, 620, 360, BLUE, 8) + T(650, 320, 'push 60 N', 's')
    + A(250, 200, 640, 200, GREEN, 12) + T(445, 165, 'net force 40 N, forward', 's') + T(400, 535, 'bigger push minus smaller rub', 's'))
put(U, 'term.6', title('A balanced pair') + rect(200, 70, 400, 26, BROWN, 10) + thin(400, 96, 400, 170, '#3b7a2c', 8) + mango(400, 250, 1.2)
    + A(270, 300, 270, 140, BLUE) + A(530, 190, 530, 350, RED) + T(270, 350, 'up', 's') + T(530, 395, 'down', 's')
    + T(400, 500, 'up  =  down', 't') + T(400, 550, 'net force zero', 's'))
put(U, 'term.7', title('A ball falling fast') + circ(400, 190, 48, RED) + path('M366,190 Q400,160 434,190', 'none', 3, '#fff') + A(400, 260, 400, 520, GREEN, 12) + T(560, 400, 'Earth pulls: long', 's')
    + A(260, 230, 260, 130, BLUE, 7) + T(180, 280, 'air: short', 's') + T(400, 575, 'down is bigger, so it still speeds up', 's'))
dial = circ(640, 140, 90, '#fff') + ''.join(thin(640 + 70 * math.cos(math.radians(a)), 140 + 70 * math.sin(math.radians(a)), 640 + 82 * math.cos(math.radians(a)), 140 + 82 * math.sin(math.radians(a)), INK, 3) for a in range(150, 391, 30)) \
    + f'<line class="o" x1="640" y1="140" x2="{640+55*math.cos(math.radians(300)):.0f}" y2="{140+55*math.sin(math.radians(300)):.0f}" style="stroke-width:6"/>' + circ(640, 140, 9, RED)
put(U, 'term.8', title('A train at steady speed') + ground(440) + thin(0, 460, 800, 460, INK, 6)
    + rect(60, 320, 120, 110, '#2a6fb0', 10) + ''.join(rect(190 + k * 170, 340, 160, 90, RED, 8) for k in range(3)) + ''.join(rect(x, 355, 40, 32, SKY, 4) for x in (205, 255, 305, 375, 425, 475, 545, 595, 645))
    + ''.join(circ(x, 440, 18, '#444') for x in (100, 150, 230, 320, 400, 490, 570, 660)) + dial + T(640, 265, 'needle steady', 's') + T(240, 220, 'same speed, straight line', 's'))
put(U, 'term.9', title('A shoe gripping the ground') + ground(380, '#b8a070') + path('M200,200 Q200,150 250,150 L320,160 Q340,250 480,270 Q560,280 570,330 L570,350 L200,350Z', RED) + rect(190, 346, 390, 34, '#fff', 8)
    + ''.join(thin(x, 380, x + 8, 394, INK, 4) for x in range(200, 580, 22)) + A(540, 450, 330, 450, GREEN, 8) + T(430, 505, 'grip of the ground', 's') + T(400, 570, 'rough sole and rough floor catch each other', 's'))
put(U, 'term.13', title('A pillar holding up a roof') + rect(240, 130, 320, 50, '#a8a8b0', 6) + rect(330, 180, 140, 290, '#d9d2c4', 4) + ''.join(thin(330 + k * 35, 190, 330 + k * 35, 460, '#b3ab9a', 3) for k in (1, 2, 3))
    + rect(240, 470, 320, 40, '#a8a8b0', 6) + A(400, 70, 400, 125, RED) + T(440, 90, 'roof pushes down', 's', 'start') + A(400, 590, 400, 515, BLUE, 7) + T(440, 580, 'ground pushes up', 's', 'start') + T(150, 330, 'equal and', 's') + T(150, 358, 'opposite', 's'))
put(U, 'term.15', title('Grip on a tile floor') + rect(30, 200, 340, 22, '#7a5aa0', 4) + ''.join(thin(x, 200, x, 212, '#fff', 2) for x in range(40, 370, 12)) + rect(430, 200, 340, 22, '#fff', 4) + thin(430, 200, 770, 200, '#e0a0a0', 5)
    + rect(10, 222, 380, 90, '#eef4f7', 2) + rect(410, 222, 380, 90, '#eef4f7', 2) + T(200, 350, 'rubber mat', 's') + T(600, 350, 'wet towel', 's')
    + A(350, 420, 70, 420, GREEN, 14) + A(740, 420, 640, 420, GREEN, 6) + T(210, 485, 'big grip', 't') + T(600, 485, 'small grip', 't') + T(400, 565, 'the mat resists sliding more', 's'))
put(U, 'term.16', title('Coconut and Earth pull each other') + earth(400, 690, 230) + coconut(400, 130, 1.4) + A(360, 190, 360, 380, RED) + A(440, 440, 440, 195, BLUE)
    + T(250, 270, 'Earth pulls', 's', 'end') + T(250, 298, 'coconut', 's', 'end') + T(550, 300, 'coconut pulls', 's', 'start') + T(550, 328, 'Earth', 's', 'start') + T(130, 470, 'two pulls,', 's', 'start') + T(130, 498, 'same size', 's', 'start'))
put(U, 'term.18', title('Balancing vegetables') + pan_balance() + T(400, 560, 'level beam: weights = vegetables', 's'))
put(U, 'term.19', title('A marble in a bowl') + path('M150,260 L650,260 Q650,520 400,520 Q150,520 150,260Z', '#d9a04e') + circ(400, 490, 26, BLUE) + thin(390, 482, 396, 476, '#fff', 4)
    + circ(250, 330, 26, BLUE) + dashed([(280, 350), (330, 450), (380, 485)], INK, 3) + A(300, 300, 360, 380, GREEN, 8) + T(400, 215, 'let go: it rolls back to the middle', 's') + T(400, 580, 'the bowl pushes it back', 's'))
put(U, 'term.20', title('A pencil on its point') + ground(500) + sc(rect(-12, -260, 24, 260, YEL, 3) + poly([(-12, 0), (12, 0), (0, 36)], '#e8c9a0') + poly([(-5, 24), (5, 24), (0, 36)], INK) + rect(-12, -290, 24, 30, PINK, 3), 400, 470, 1, 10)
    + A(470, 200, 590, 230, RED, 8) + T(600, 275, 'tip over', 's') + T(400, 580, 'a small tilt and it keeps falling', 's'))
put(U, 'term.21', title('A bridge cable') + bridge_deck(420) + rect(110, 140, 40, 290, '#d9d2c4', 4) + rect(650, 140, 40, 290, '#d9d2c4', 4)
    + path('M130,150 Q400,400 670,150', 'none', 5) + thin(400, 275, 400, 420, INK, 3) + A(400, 330, 400, 410, RED, 8) + T(430, 360, 'load', 's', 'start')
    + A(330, 268, 185, 198, BLUE, 14) + T(250, 110, 'cable can pull: much more', 's', 'start') + T(400, 590, 'strength is bigger than the load', 's'))
put(U, 'term.23', title('A mango falling') + ''.join(thin(330, y, 350, y, GREY, 4) for y in (170, 200, 230)) + mango(400, 270, 1.1, 15) + A(400, 360, 400, 520, RED, 10) + ground(540) + T(560, 450, 'Earth pulls it down', 's', 'start'))
put(U, 'term.25', title('Dust pushed by tiny particles') + ''.join(dot(x, y, 5, BLUE) + thin(x, y, x + (400 - x) * .15, y + (300 - y) * .15, BLUE, 2) for x, y in ((150, 120), (250, 80), (400, 110), (560, 90), (680, 150), (120, 300), (690, 310), (160, 480), (280, 520), (420, 500), (560, 515), (660, 450), (210, 210), (600, 210), (230, 400), (590, 400)))
    + circ(400, 300, 40, BROWN) + T(400, 590, 'tiny hits from all sides', 's'))
put(U, 'term.27', title('A bridge: cables and pillars') + ground(480, '#7cc4ee') + bridge_deck(380) + rect(180, 140, 36, 250, '#d9d2c4', 4) + rect(584, 140, 36, 250, '#d9d2c4', 4)
    + path('M70,380 Q200,260 198,150', 'none', 4) + path('M730,380 Q600,260 602,150', 'none', 4) + path('M198,150 Q400,330 602,150', 'none', 4) + ''.join(thin(x, 220 + 180 * ((x - 400) / 202) ** 2 - 0, x, 380, INK, 2) for x in (260, 330, 470, 540))
    + A(140, 300, 192, 190, BLUE, 7) + T(95, 230, 'cables pull', 's') + A(400, 590, 400, 500, BLUE, 7) + T(440, 560, 'pillars push up', 's', 'start') + A(400, 200, 400, 290, RED, 7) + T(420, 250, 'load', 's', 'start'))
put(U, 'term.28', title('A rubber band in a rope') + thin(60, 280, 250, 280, '#a9794a', 12) + thin(60, 280, 250, 280, '#d9a04e', 6) + thin(550, 280, 740, 280, '#a9794a', 12) + thin(550, 280, 740, 280, '#d9a04e', 6)
    + wl([(250 + i, 280 + 18 * math.sin(i / 12)) for i in range(0, 301, 5)]) + rect(250, 400, 300, 30, '#f6c744', 4) + ''.join(thin(250 + k * 30, 400, 250 + k * 30, 420 if k % 5 else 430, INK, 3) for k in range(11)) + thin(250, 280, 250, 400, GREY, 2) + thin(550, 280, 550, 400, GREY, 2) + T(400, 460, 'length', 's') + T(400, 560, 'longer band = bigger pull', 's'))
put(U, 'term.29', title('Equal and opposite') + A(90, 280, 380, 280, RED, 12) + A(710, 280, 420, 280, BLUE, 12) + T(235, 340, 'same length', 's') + T(565, 340, 'opposite way', 's') + T(400, 520, 'they cancel out', 't'))


def panel(x, y, w, h, f='#fffdf5'): return rect(x, y, w, h, f, 14)
def ball(x, y, r=26, f=RED): return circ(x, y, r, f) + path(f'M{x-r*.6},{y-r*.1} Q{x},{y-r*.6} {x+r*.6},{y-r*.1}', 'none', 3, '#fff')
def bus(x, y, f, flip=1):
    b = rect(0, 0, 220, 90, f, 14) + ''.join(rect(18 + k * 48, 14, 36, 34, SKY, 4) for k in range(4)) + circ(50, 92, 20, '#444') + circ(170, 92, 20, '#444')
    return f'<g transform="translate({x} {y}) scale({flip} 1)">{b}</g>'
def orbit(cx, cy, rx, ry): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
put(U, 'term.30', title('The Moon circles the Earth') + orbit(400, 320, 260, 190) + earth(400, 320, 62) + circ(660, 320, 26, '#d8d8d8') + dot(650, 312, 6, '#b0b0b0') + dot(668, 330, 5, '#b0b0b0')
    + A(625, 320, 490, 320, RED, 8) + T(660, 380, 'Moon', 's') + T(400, 575, 'Earth pulls the Moon inward all the time', 's'))
spiral = ''
for arm in range(2):
    for t in range(0, 40):
        a = arm * math.pi + t * .22; r = 18 + t * 6.5
        spiral += dot(round(400 + r * math.cos(a) * 1.0), round(310 + r * math.sin(a) * .55), 3 + (t % 3), '#fff6e0' if t % 2 else '#ffd84a')
def TW(x, y, t, a='middle'): return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" style="fill:#fff6e0;stroke:#1f2440">{t}</text>'
put(U, 'term.31', '<rect width="800" height="600" fill="#1f2440"/>' + spiral + circ(400, 310, 26, '#ffd84a') + circ(400, 310, 10, '#fff6e0')
    + dot(598, 386, 8, ORG) + thin(598, 386, 640, 440, '#fff6e0', 3) + TW(655, 470, 'Sun') + TW(400, 575, 'our galaxy seen from above') + TW(400, 52, 'A spiral of stars').replace('class="s"', 'class="t"'))
put(U, 'term.33', title('Two buses, opposite ways') + ground(380, '#8f8f98') + thin(0, 500, 800, 500, '#fff6e0', 5) + bus(70, 300, RED) + bus(730, 410, BLUE, -1)
    + A(80, 230, 290, 230, RED, 10) + A(720, 570, 510, 570, BLUE, 10) + T(185, 195, 'this way', 's') + T(615, 540, 'the other way', 's'))
put(U, 'term.35', title('A heavy ball bends the sheet') + path('M40,260 Q200,270 300,380 Q400,520 500,380 Q600,270 760,260', 'none', 5)
    + path('M40,310 Q200,320 300,430 Q400,570 500,430 Q600,320 760,310', 'none', 3) + circ(400, 420, 56, '#555') + circ(270, 330, 18, ORG) + dashed([(230, 290), (275, 320), (320, 400), (345, 440)], INK, 3)
    + T(400, 340, 'heavy ball', 's') + T(170, 390, 'small ball', 's') + T(400, 580, 'the bent sheet is a picture of bent space', 's'))
put(U, 'term.36', title('Light as small packets') + rect(60, 250, 110, 100, '#555', 10) + poly([(170, 265), (260, 220), (260, 380), (170, 335)], YEL) + ''.join(circ(310 + k * 55, 300, 12, '#ffd84a') for k in range(8))
    + T(400, 450, 'a beam: many tiny separate packets', 's') + T(115, 400, 'torch', 's'))
put(U, 'expl.0', title('Two pulls on one mango') + rect(250, 70, 300, 28, BROWN, 10) + thin(400, 98, 400, 190, '#3b7a2c', 8) + mango(400, 270, 1.4)
    + A(250, 330, 250, 500, RED) + T(250, 545, 'Earth pulls', 's') + A(550, 400, 550, 230, BLUE) + T(550, 440, 'stalk pulls', 's') + T(400, 590, 'equal pulls, opposite ways', 's'))
def mini(x, y, ttl, inner): return panel(x, y, 360, 240) + T(x + 180, y + 34, ttl, 's') + inner
put(U, 'expl.4', title('What the net force does') + mini(30, 80, 'starts from rest', ball(150, 210, 30) + A(185, 210, 320, 210, GREEN, 8))
    + mini(410, 80, 'speeds up', ball(520, 210, 30) + A(555, 210, 740, 210, GREEN, 12) + ''.join(thin(470 - k * 22, 195 + k * 15, 490 - k * 22, 195 + k * 15, GREY, 3) for k in range(3)))
    + mini(30, 340, 'slows down', ball(300, 470, 30) + A(265, 470, 120, 470, GREEN, 10) + ''.join(thin(345 + k * 14, 458 + k * 12, 362 + k * 14, 458 + k * 12, GREY, 3) for k in range(2)))
    + mini(410, 340, 'curves', ball(600, 540, 26) + dashed([(450, 440), (510, 450), (560, 480), (600, 540)], INK, 3) + A(600, 515, 700, 470, GREEN, 8)))
def S(x, y, t, a='middle'): return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" style="font-size:18px">{t}</text>'
def doll(rot=0):
    b = circ(0, 0, 62, '#c0392b') + rect(-48, -150, 96, 110, RED, 40) + circ(0, -170, 30, '#e8c9a0') + poly([(-26, -190), (0, -225), (26, -190)], YEL) + thin(-30, -90, 30, -90, YEL, 6)
    return sc(b, 0, 0, 1, rot)
put(U, 'expl.11', title('Which pairs are which?') + panel(30, 90, 360, 450) + panel(410, 90, 360, 450) + T(210, 130, 'balanced pair', 's') + T(590, 130, "Newton's pair", 's')
    + coconut(210, 290, 1.5) + A(165, 290, 165, 440, RED, 8) + A(255, 290, 255, 180, BLUE, 8) + S(210, 510, 'both arrows on the coconut')
    + coconut(590, 235, 1.2) + A(560, 280, 560, 370, RED, 8) + earth(590, 445, 55) + A(625, 392, 625, 310, BLUE, 8) + S(590, 168, 'one on the coconut') + S(590, 525, 'one on Earth'))
put(U, 'expl.12', title('Level beam, doubling weights') + sc(pan_balance(), 150, 50, .68) + T(400, 470, 'beam level: brinjals = weights', 's')
    + ''.join(rect(60 + k * 100, 575 - round(16 * 1.26 ** k), round(16 * 1.26 ** k), round(16 * 1.26 ** k), GREY, 3) for k in range(7)))
put(U, 'expl.13', title('Round bottom, back upright') + ground(520) + sc(doll(-30), 150, 458) + sc(doll(), 400, 458) + A(225, 360, 255, 270, RED, 7)
    + T(150, 585, 'tilted', 's') + T(400, 585, 'rocks back up', 's')
    + sc(rect(-12, -260, 24, 260, YEL, 3) + poly([(-12, 0), (12, 0), (0, 36)], '#e8c9a0') + poly([(-5, 24), (5, 24), (0, 36)], INK) + rect(-12, -290, 24, 30, PINK, 3), 650, 520, 1, 25) + T(650, 585, 'pencil: tips over', 's'))
put(U, 'expl.14', title('A cable-stayed bridge') + ground(500, '#7cc4ee') + bridge_deck(420) + rect(75, 420, 40, 80, '#d9d2c4', 4) + rect(685, 420, 40, 80, '#d9d2c4', 4) + rect(380, 120, 40, 302, '#d9d2c4', 4)
    + ''.join(thin(400, 150 + k * 25, 400 - 70 * (k + 1), 420, INK, 3) + thin(400, 150 + k * 25, 400 + 70 * (k + 1), 420, INK, 3) for k in range(5))
    + A(288, 371, 344, 273, BLUE, 7) + T(175, 200, 'cables pull', 's') + T(175, 228, 'up and inward', 's')
    + A(640, 340, 640, 413, RED, 8) + T(640, 300, 'load pushes down', 's') + T(400, 585, 'tower: one tall pillar holds all the cables', 's'))
def hit(x, y, cx=400, cy=300):
    d = math.hypot(cx - x, cy - y); ux, uy = (cx - x) / d, (cy - y) / d
    return dot(x, y, 7, BLUE) + A(round(x + ux * 14), round(y + uy * 14), round(cx - ux * 80), round(cy - uy * 80), BLUE, 4)
left = ((150, 150), (180, 260), (140, 340), (200, 420), (270, 520), (250, 190), (110, 230), (300, 120), (230, 330))
right = ((560, 190), (660, 280), (500, 120), (640, 400))
put(U, 'expl.17', title('A speck jostled by tiny particles') + ''.join(hit(x, y) for x, y in left + right) + circ(400, 300, 54, BROWN)
    + dashed([(740, 540), (660, 500), (680, 450), (610, 430), (620, 380), (530, 385), (535, 330), (460, 320)], INK, 3) + T(120, 560, 'more hits from the left', 's', 'start') + T(600, 585, 'where the speck has wandered', 's'))
def wedge(cx, cy, ang, r0, r1, col):
    return A(round(cx + r0 * math.cos(math.radians(ang))), round(cy + r0 * math.sin(math.radians(ang))), round(cx + r1 * math.cos(math.radians(ang))), round(cy + r1 * math.sin(math.radians(ang))), col, 9)
put(U, 'expl.18', title('Why the Sun does not collapse') + circ(270, 330, 170, '#f28c28') + circ(270, 330, 120, '#f6c744') + circ(270, 330, 62, '#fff0a0')
    + ''.join(wedge(270, 330, a, 250, 180, RED) for a in (45, 135, 225, 315)) + ''.join(wedge(270, 330, a, 25, 105, BLUE) for a in (0, 90, 180, 270))
    + A(540, 170, 610, 170, RED, 8) + T(630, 165, 'gravity', 's', 'start') + T(630, 192, 'pulls in', 's', 'start') + A(540, 250, 610, 250, BLUE, 8) + T(630, 245, 'hot matter', 's', 'start') + T(630, 272, 'pushes out', 's', 'start')
    + rect(520, 490, 270, 90, '#7cc4ee', 10) + path('M580,480 L720,480 L695,455 L605,455Z', RED) + thin(650, 455, 650, 390, INK, 4) + poly([(650, 392), (650, 450), (700, 450)], '#fff') + T(655, 535, 'a ship floats', 's') + T(655, 560, 'the same way', 's'))

def warp(x, y):
    gx = math.exp(-((x - 590) / 80) ** 2); gy = math.exp(-((y - 400) / 110) ** 2)
    return (x - (x - 590) * .2 * gy, y + 55 * gx * (1 - abs(y - 400) / 200))
def curved_grid():
    b = ''
    for y in range(300, 461, 32): b += wl([warp(x, y) for x in range(430, 751, 8)], '#4a7fa0', 3)
    for x in range(430, 751, 40): b += wl([warp(x, y) for y in range(300, 461, 8)], '#4a7fa0', 3)
    return b
put(U, 'expl.19', title('Two ways to see the pull') + panel(30, 90, 360, 450) + panel(410, 90, 360, 450) + T(210, 130, 'Newton', 't') + T(590, 130, 'Einstein', 't')
    + rect(120, 150, 180, 24, BROWN, 10) + thin(210, 174, 210, 220, '#3b7a2c', 8) + mango(210, 300, 1.0) + A(290, 330, 290, 230, BLUE, 8) + A(130, 260, 130, 380, RED, 8) + S(210, 510, 'two arrows, up and down')
    + curved_grid() + mango(590, 345, .6) + A(660, 350, 660, 220, BLUE, 8) + S(590, 515, 'one arrow, bent space'))

def fish(x, y, s=1, col=ORG, flip=1, tag=False):
    b = el(0, 0, 30, 16, col) + poly([(-26, 0), (-46, -14), (-46, 14)], col) + dot(15, -4, 3) + thin(-4, -10, -4, 10, INK, 2)
    if tag: b += circ(-10, 12, 5, RED)
    return f'<g transform="translate({x} {y}) scale({flip * s} {s})">{b}</g>'
def palm(x, y, s=1, nuts=True):
    b = path('M0,0 Q-25,-120 10,-250', 'none', 18, BROWN) + ''.join(thin(-8 + k * 2, -k * 40, 14 - k * 2, -k * 40, '#7a5a30', 3) for k in range(1, 6))
    for ang in (-160, -120, -75, -40, 0, -200):
        b += f'<g transform="translate(10 -250) rotate({ang})">' + el(55, 0, 60, 12, GREEN) + '</g>'
    if nuts: b += circ(0, -245, 14, BROWN) + circ(22, -240, 14, BROWN) + circ(10, -228, 14, BROWN)
    return sc(b, x, y, s)
def rock(x, y, r, f='#9a9aa5'): return el(x, y, r, r * .7, f)
def underground(top=150):
    return (rect(-10, top, 820, 120, '#a9794a', 2) + rect(-10, top + 120, 820, 190, '#e9d49a', 2) + rect(-10, top + 310, 820, 100, '#8f8f98', 2) + rect(-10, top - 20, 820, 28, '#7ab648', 2)
            + ''.join(circ(30 + (k * 97) % 760, top + 140 + (k * 53) % 160, 6, '#c9b17a') for k in range(30)))
C = 'sci.environment.conservation.L4'
put(C, 'term.0', title('A palm and her young palm') + ground(520, '#e9d49a') + palm(260, 520, 1.1) + palm(560, 520, .45, False) + T(260, 580, 'full-grown palm with nuts', 's') + T(560, 580, 'young palm', 's'))
put(C, 'term.1', title('Coal took millions of years') + rect(60, 400, 420, 24, BROWN, 4) + rect(100, 424, 20, 130, BROWN, 4) + rect(420, 424, 20, 130, BROWN, 4)
    + poly([(150, 400), (175, 340), (225, 320), (270, 350), (300, 400)], '#2b2b33') + poly([(190, 400), (215, 360), (255, 355), (280, 400)], '#444455')
    + rect(520, 150, 220, 290, '#fff', 10) + rect(520, 150, 220, 56, RED, 10) + T(630, 188, 'calendar', 's') + T(630, 285, 'millions', 't') + T(630, 325, 'of years', 't') + T(630, 380, '...', 't') + T(270, 470, 'a lump of coal', 's'))
put(C, 'term.2', title('A full net, and fish still below') + rect(0, 300, 800, 300, '#7cc4ee', 0) + thin(0, 300, 800, 300, INK, 4)
    + path('M200,300 L600,300 L550,350 L250,350Z', BROWN) + thin(400, 300, 400, 190, INK, 5) + poly([(400, 190), (400, 290), (520, 290)], '#fff') + thin(560, 300, 600, 270, INK, 4)
    + ''.join(fish(150 + (k * 131) % 520, 400 + (k * 53) % 150, .8, [ORG, YEL, '#9ac6e8'][k % 3], 1 if k % 2 else -1) for k in range(8)) + path('M600,330 Q640,420 700,380 Q710,340 650,320Z', '#d9c27a') + T(400, 580, 'some are taken; many are left', 's'))
put(C, 'term.4', title('The stock: 24 fish') + rect(100, 120, 600, 380, '#7cc4ee', 40) + ''.join(fish(190 + c * 100, 200 + r * 85, .8, [ORG, YEL][(r + c) % 2], 1 if r % 2 else -1) for r in range(4) for c in range(6)) + T(400, 560, 'stock = how many fish are in the pond now', 's'))
put(C, 'term.5', title('A big net, almost empty') + rect(0, 380, 800, 220, '#7cc4ee', 0) + thin(0, 380, 800, 380, INK, 4) + thin(250, 120, 550, 120, INK, 8)
    + path('M250,120 Q400,420 550,120Z', '#fff6e0', 3) + ''.join(thin(250 + k * 30, 120, 400 + (k - 5) * 8, 300, '#8f6a3a', 2) for k in range(11)) + ''.join(thin(300 + k * 8, 120 + k * 3, 500 - k * 8, 120 + k * 3, '#8f6a3a', 2) for k in range(0))
    + fish(360, 280, .5) + fish(430, 260, .5, YEL, -1) + fish(405, 320, .5, '#9ac6e8') + T(400, 570, 'only a few small fish', 's'))
put(C, 'term.6', title('A small cup from a big jar') + rect(80, 150, 300, 380, '#eef4f7', 30) + ''.join(el(110 + (k * 37) % 240, 230 + (k * 61) % 280, 11, 7, ['#c0392b', '#b5651d', '#f0e0c0'][k % 3], (k * 40) % 180) for k in range(70))
    + path('M520,360 L640,360 L625,450 L535,450Z', '#d9d2c4') + ''.join(el(540 + (k * 17) % 90, 372 + (k * 9) % 14, 9, 6, ['#c0392b', '#b5651d', '#f0e0c0'][k % 3], k * 30) for k in range(6)) + A(400, 260, 520, 340, GREEN, 8) + T(580, 490, 'small scoop', 's') + T(230, 575, 'many beans', 's'))
put(C, 'term.7', title('Tag some fish, then catch again') + panel(30, 90, 360, 430) + panel(410, 90, 360, 430) + T(210, 130, 'tag and let go', 's') + T(590, 130, 'catch again', 's')
    + fish(210, 280, 2.2, ORG, 1, True) + S(210, 440, 'a tiny tag on each fish') + ''.join(fish(480 + c * 70, 220 + r * 70, .6, ORG if (r + c) % 3 == 0 else '#9ac6e8', 1, (r + c) % 3 == 0) for r in range(4) for c in range(4)) + S(590, 500, 'some tagged, some not'))
put(C, 'term.16', title('Three rice grains, three colours') + ''.join(path(f'M{x-100},320 Q{x-100},480 {x},480 Q{x+100},480 {x+100},320Z', '#d9a04e') + ''.join(el(x - 70 + (k * 29) % 140, 300 + (k * 17) % 22, 11, 5, col, (k * 50) % 180) for k in range(18)) for x, col in ((150, RED), (400, '#fffdf5'), (650, '#2b2b33'))) + T(150, 530, 'red', 's') + T(400, 530, 'white', 's') + T(650, 530, 'black', 's'))

def seed_jar(x, y, col):
    b = rect(x, y - 90, 72, 90, '#fffdf5', 12) + rect(x + 4, y - 104, 64, 18, '#8f8f98', 4) + rect(x + 14, y - 62, 44, 26, '#fff', 3)
    for k in range(6): b += el(x + 16 + (k * 23) % 40, y - 20 - (k * 7) % 14, 7, 4, col, k * 40)
    return b
def jar_shelves():
    b = rect(60, 100, 680, 460, '#e8f4fa', 14)
    for r, y in enumerate((230, 380, 530)):
        b += rect(90, y, 620, 14, BROWN, 3)
        for k in range(6): b += seed_jar(110 + k * 100, y, ['#c0392b', '#b5651d', '#f6c744', GREEN][(k + r) % 4])
    return b
put(C, 'term.17', title('Seeds kept cool in jars') + jar_shelves() + T(400, 585, 'a cool room with labelled seed jars', 's'))
put(C, 'term.18', title('Groundwater in an aquifer') + underground() + rect(300, 140, 24, 290, '#555', 3) + rect(306, 155, 12, 270, '#222', 2) + T(120, 230, 'soil', 's') + T(210, 340, 'aquifer: sand and gravel', 's') + T(210, 368, 'full of water', 's') + T(345, 230, 'borewell', 's', 'start') + '<rect x="-10" y="270" width="820" height="190" fill="#4aa3df" opacity=".3"/>' + T(120, 500, 'hard rock', 's', 'start')
    + ''.join(circ(380 + (k * 41) % 360, 290 + (k * 29) % 110, 7, '#4aa3df') for k in range(14)))
put(C, 'term.19', title('The water table') + underground() + rect(300, 140, 90, 250, '#eef4f7', 4) + rect(306, 322, 78, 68, '#4aa3df', 2) + '<rect x="-10" y="320" width="820" height="140" fill="#4aa3df" opacity=".3"/>' + dashed([(0, 320), (800, 320)], BLUE, 5) + T(120, 305, 'water table', 's') + T(640, 220, 'soil', 's') + T(640, 440, 'water below the line', 's'))

put(C, 'term.20', title('Rain from a terrace to the aquifer') + underground(300) + rect(40, 120, 220, 140, '#d9c27a', 4) + poly([(20, 120), (150, 60), (280, 120)], RED) + rect(120, 170, 60, 90, '#7a5a30', 3)
    + rect(270, 120, 14, 190, '#8f8f98', 3) + rect(230, 330, 110, 100, '#9a9aa5', 6) + ''.join(circ(245 + (k * 23) % 80, 345 + (k * 17) % 70, 9, ['#c9ced8', '#e9d49a', '#8f8f98'][k % 3]) for k in range(14))
    + A(150, 40, 150, 90, BLUE, 6) + A(285, 200, 285, 270, BLUE, 6) + A(285, 440, 285, 510, BLUE, 8) + T(480, 380, 'pit of stones and sand', 's') + T(480, 560, 'rain soaks down to the aquifer', 's'))

put(C, 'term.22', title('Measuring growth from zero') + rect(60, 440, 680, 60, YEL, 4) + ''.join(thin(100 + k * 60, 440, 100 + k * 60, 470 if k % 2 else 480, INK, 3) + T(100 + k * 60, 530, str(k * 2), 's') for k in range(11))
    + dashed([(100, 110), (100, 440)], RED, 4) + ''.join(fish(100 + 46 * s, y, s, col) for s, y, col in ((.8, 160, '#9ac6e8'), (1.4, 260, YEL), (2.2, 370, ORG))) + T(100, 90, 'start at zero', 's'))
put(C, 'expl.0', title('How long to renew?') + thin(60, 430, 740, 430, INK, 5) + ''.join(thin(x, 420, x, 440, INK, 4) for x in (150, 400, 650))
    + palm(150, 430, .55) + T(150, 480, 'coconut palm', 's') + T(150, 510, 'about a year for nuts', 's')
    + rect(375, 190, 50, 240, BROWN, 6) + circ(400, 160, 70, GREEN) + circ(350, 200, 50, GREEN) + circ(450, 200, 50, GREEN) + T(400, 480, 'teak tree', 's') + T(400, 510, 'about forty years', 's')
    + poly([(570, 430), (600, 370), (650, 350), (700, 385), (730, 430)], '#2b2b33') + poly([(615, 430), (640, 390), (680, 385), (705, 430)], '#444455') + T(650, 480, 'coal', 's') + T(650, 510, 'millions of years', 's'))
put(C, 'expl.1', title('Births in, catch out') + rect(40, 250, 300, 180, '#eef4f7', 30) + rect(50, 320, 280, 100, '#7cc4ee', 20) + thin(100, 330, 280, 330, INK, 3)
    + rect(60, 150, 40, 70, STEEL, 6) + rect(60, 150, 130, 26, STEEL, 6) + path('M175,176 L175,206', 'none', 8, STEEL) + A(175, 215, 175, 300, BLUE, 6) + T(200, 130, 'tap: births', 's')
    + path('M190,430 L190,470 L330,470', 'none', 12, STEEL) + A(250, 482, 330, 482, RED, 6) + T(250, 520, 'drain: catch', 's')
    + panel(430, 160, 330, 300) + ''.join(fish(500 + c * 90, 240 + r * 80, .7, [ORG, YEL][(r + c) % 2], 1 if r % 2 else -1) for r in range(3) for c in range(3)) + T(595, 500, 'the pond', 's'))

put(C, 'expl.2', title('A full pond and a thin pond') + panel(30, 110, 360, 330) + panel(410, 110, 360, 330)
    + ''.join(fish(90 + c * 85, 190 + r * 70, .6, [ORG, YEL][(r + c) % 2], 1 if r % 2 else -1) + circ(115 + c * 85, 220 + r * 70, 4, '#fff') for r in range(3) for c in range(4))
    + fish(480, 240, .6) + fish(700, 340, .6, YEL, -1) + T(210, 480, 'many fish, many eggs', 's') + T(590, 480, 'two far apart, no eggs', 's'))
put(C, 'expl.3', title('New fish and fish left') + thin(120, 480, 700, 480, INK, 5) + thin(120, 480, 120, 110, INK, 5) + path('M120,480 Q410,-100 700,480', 'none', 8, GREEN)
    + circ(410, 190, 12, RED) + T(410, 150, 'most new fish in the middle', 's') + T(410, 545, 'fish left in the pond', 's') + T(130, 515, 'few', 's', 'start') + T(700, 515, 'many', 's', 'end')
    + f'<text class="s" transform="translate(70 300) rotate(-90)" text-anchor="middle">new fish born</text>')
put(C, 'expl.4', title('Mark and recapture') + panel(20, 90, 330, 260) + f'<ellipse class="o" cx="185" cy="220" rx="130" ry="90" fill="#7cc4ee"/>'
    + ''.join(fish(100 + c * 60, 175 + r * 55, .5, ORG, 1 if r % 2 else -1, (r + c) % 3 == 0) for r in range(3) for c in range(3)) + S(185, 335, 'marked 40, let go')
    + panel(370, 90, 410, 260) + ''.join(fish(402 + c * 47, 140 + r * 40, .4, ORG if r == 0 else '#9ac6e8', 1, r == 0) for r in range(5) for c in range(8)) + S(575, 335, 'second catch: 40 fish, 8 marked')
    + T(400, 420, '8 out of 40 marked = 1 in 5', 't') + T(400, 480, 'the 40 marked are 1 in 5 of the lake', 's') + T(400, 540, '5 x 40 = about 200 fish', 't'))
put(C, 'expl.5', title('Three generations, one lake') + ''.join(panel(15 + k * 260, 110, 250, 330) for k in range(3))
    + ''.join(fish(70 + (j % 2) * 120, 190 + (j // 2) * 100, .95, ORG, 1 if j % 2 else -1) for j in range(6))
    + ''.join(fish(330 + (j % 2) * 100, 200 + (j // 2) * 100, .55, YEL, 1 if j % 2 else -1) for j in range(6))
    + ''.join(fish(560 + j * 110, 250 + j * 70, .3, '#9ac6e8') for j in range(2))
    + T(140, 480, 'big fish', 's') + T(400, 480, 'smaller fish', 's') + T(660, 480, 'almost none', 's') + T(400, 560, 'each lake is the same lake, years apart', 's'))
def basket(x, y, col):
    return path(f'M{x-60},{y} L{x+60},{y} L{x+45},{y+70} L{x-45},{y+70}Z', '#d9a04e') + path(f'M{x-58},{y} Q{x},{y-50} {x+58},{y}Z', col)
put(C, 'expl.8', title('Five kinds of rice, one blight') + ''.join(basket(100 + k * 150, 380, col) for k, col in enumerate((RED, '#fffdf5', '#2b2b33', '#d9c27a', '#b04ad1')))
    + circ(400, 150, 50, '#9a9aa5') + circ(450, 130, 40, '#9a9aa5') + circ(350, 135, 40, '#9a9aa5') + circ(400, 120, 35, '#9a9aa5') + A(400, 200, 400, 310, GREY, 6) + T(400, 560, 'blight hits one kind; the others stand', 's') + T(400, 520, 'one blight cloud over one basket', 's'))

put(C, 'expl.9', title('The water table falls') + underground(200) + rect(0, 440, 800, 70, '#4aa3df', 0) + dashed([(0, 370), (800, 370)], BLUE, 4) + dashed([(0, 440), (800, 440)], '#2a6fb0', 5)
    + T(200, 360, 'water table before', 's') + T(200, 432, 'water table now', 's')
    + rect(488, 190, 24, 270, '#555', 3) + rect(494, 205, 12, 250, '#222', 2) + A(500, 180, 500, 100, RED, 8) + T(540, 130, 'pumped out', 's', 'start')
    + A(180, 100, 180, 185, BLUE, 8) + T(180, 85, 'rain soaks in', 's')
    + rect(690, 200, 36, 310, '#fffdf5', 4) + ''.join(thin(690, 200 + k * 40, 708, 200 + k * 40, INK, 3) for k in range(8)) + poly([(740, 440), (770, 428), (770, 452)], RED) + T(690, 560, 'measuring stick', 's'))
def clam(x, y, s):
    return el(x, y, 36 * s, 28 * s, '#e9d9c3') + ''.join(path(f'M{x-30*s},{y+k*6*s} Q{x},{y-26*s+k*8*s} {x+30*s},{y+k*6*s}', 'none', 2) for k in (0, 1, 2))
put(C, 'story.2', title('Ammamma\'s shelf of shells') + rect(0, 0, 800, 600, '#f3e2c0', 0) + rect(250, 450, 300, 130, SKY, 6) + thin(400, 450, 400, 580, INK, 4) + thin(250, 515, 550, 515, INK, 4)
    + rect(40, 330, 720, 22, BROWN, 4) + ''.join(clam(95 + k * 87, 300 - 0, 1.0 - k * .08) + T(95 + k * 87, 385, str(n), 's') for k, n in enumerate((1, 2, 3, 4, 5, 6, 7, 8))) + T(400, 415, 'one shell kept each year', 's'))

E = 'sci.ecology.biodiversity.L4'
def leaf_cap(x, y, s=1): return path(f'M{x-14*s},{y} Q{x},{y-22*s} {x+14*s},{y} Q{x},{y+10*s} {x-14*s},{y}Z', GREEN)
def mango_var(x, y, rx, ry, col, blush, rot=0):
    return el(x, y, rx, ry, col, rot) + el(x + rx * .45, y - ry * .35, rx * .4, ry * .3, blush, rot) + leaf_cap(x, y - ry - 2)
def brinjal(x, y, kind, s=1):
    if kind == 'long': b = path('M-20,-90 Q40,-60 30,40 Q20,95 -25,90 Q-45,40 -30,-40Z', '#5b2a86') + path('M-34,-95 Q-5,-125 28,-95 Q-5,-75 -34,-95Z', GREEN)
    elif kind == 'round': b = circ(0, 0, 58, '#d8e8c0') + path('M-40,-30 Q0,10 40,-30', 'none', 5, '#7ab648') + path('M-30,-55 Q0,-90 30,-55 Q0,-40 -30,-55Z', GREEN)
    else: b = el(0, 0, 45, 62, '#b04ad1') + el(10, -10, 16, 28, '#e3b5f0') + path('M-26,-58 Q0,-88 26,-58 Q0,-44 -26,-58Z', GREEN)
    return sc(b, x, y, s)
put(E, 'term.2', title('Two mangoes on one plate') + el(400, 380, 300, 110, '#fff') + el(400, 370, 240, 78, '#f4efe0') + mango_var(310, 330, 62, 70, '#e8c43a', RED) + mango_var(500, 340, 100, 48, '#8fc24a', '#d8dc5a', -12) + T(400, 560, 'one fruit, two colours and two shapes', 's'))
put(E, 'term.4', title('Three kinds of brinjal') + brinjal(260, 340, 'long', 1) + brinjal(400, 380, 'round', 1.0) + brinjal(540, 370, 'fat', 1.0)
    + path('M170,410 L630,410 L590,560 L210,560Z', '#d9a04e') + ''.join(thin(190 + k * 27, 412, 220 + k * 22, 556, '#a9794a', 3) for k in range(0, 17)) + T(400, 592, 'same plant, different shape and colour', 's'))
def pot_plant(x, y, kind):
    b = path(f'M{x-45},{y} L{x+45},{y} L{x+35},{y+70} L{x-35},{y+70}Z', '#c0603a') + rect(x - 50, y - 8, 100, 16, '#d9784a', 4)
    if kind == 'tulsi': b += ''.join(el(x + dx, y - 40 - dy, 16, 10, GREEN, r) for dx, dy, r in ((-22, 0, -30), (22, 0, 30), (-12, 30, -20), (12, 30, 20), (0, 55, 0))) + thin(x, y, x, y - 70, '#3b7a2c', 5)
    if kind == 'chilli': b += thin(x, y, x, y - 90, '#3b7a2c', 5) + ''.join(el(x + dx, y - dy, 12, 8, GREEN, r) for dx, dy, r in ((-18, 40, -20), (18, 60, 20), (-16, 80, -10))) + ''.join(el(x + dx, y - dy, 6, 18, RED, 10) for dx, dy in ((-24, 20), (22, 30)))
    if kind == 'aloe': b += ''.join(f'<path class="o" d="M{x},{y} L{x+dx},{y-95} L{x+dx+14},{y-92}Z" fill="#7ab69a"/>' for dx in (-50, -25, 0, 25, 48))
    if kind == 'money': b += path(f'M{x-20},{y} Q{x-60},{y-60} {x-80},{y-30}', 'none', 5, '#3b7a2c') + ''.join(circ(x - 20 * k, y - 20 - 9 * k, 17, GREEN) for k in range(1, 4)) + ''.join(circ(x + 18 * k - 10, y - 25 - 14 * k, 17, '#8fc24a') for k in range(0, 4))
    return b
put(E, 'term.6', title('Four pots on a balcony') + ''.join(thin(40 + k * 40, 150, 40 + k * 40, 480, STEEL, 6) for k in range(19)) + rect(20, 140, 760, 16, STEEL, 4) + rect(20, 480, 760, 22, '#a9794a', 4)
    + ''.join(pot_plant(130 + k * 180, 400, kind) + T(130 + k * 180, 560, name, 's') for k, (kind, name) in enumerate((('tulsi', 'tulsi'), ('chilli', 'chilli'), ('aloe', 'aloe'), ('money', 'money plant')))))
def flower(x, y, col):
    return thin(x, y, x, y + 240, '#3b7a2c', 8) + ''.join(el(x + 36 * math.cos(math.radians(a)), y + 36 * math.sin(math.radians(a)), 28, 18, col, a) for a in range(0, 360, 60)) + circ(x, y, 20, YEL) + el(x - 30, y + 150, 38, 14, GREEN, -30)
def bee(x, y):
    b = el(-30, -50, 36, 20, SKY, -40) + el(10, -55, 36, 20, SKY, 30) + el(0, 0, 62, 40, YEL) + ''.join(path(f'M{k},-36 Q{k+10},0 {k},36', 'none', 12, INK) for k in (-20, 10)) + circ(66, -6, 24, INK) + dot(74, -12, 4, '#fff6e0') + poly([(-62, 0), (-92, -6), (-92, 6)], INK)
    b += ''.join(thin(x0, 34, x0 - 6, 70, INK, 4) for x0 in (-30, 0, 30)) + ''.join(circ(x0 - 6, 74, 10, ORG) for x0 in (-30, 0, 30))
    return sc(b, x, y)
put(E, 'term.16', title('A bee carries pollen') + flower(130, 220, PINK) + flower(670, 220, '#b04ad1') + dashed([(190, 250), (300, 190), (500, 190), (610, 250)], INK, 3) + bee(400, 260) + T(400, 450, 'pollen grains on her legs', 's') + T(400, 560, 'from one flower to the next', 's'))
def crops(x0, x1, y, col, wilt):
    b = ''
    for k in range(x0, x1, 28):
        if wilt: b += path(f'M{k},{y} Q{k},{y-60} {k+34},{y-70}', 'none', 6, col)
        else: b += thin(k, y, k, y - 80, col, 7) + el(k - 10, y - 50, 14, 7, col, -30) + el(k + 10, y - 62, 14, 7, col, 30)
    return b
put(E, 'term.17', title('Two fields') + ground(430, '#a9794a') + crops(60, 360, 430, '#a8794a', True) + crops(450, 750, 430, '#5fae4a', False) + thin(400, 150, 400, 560, GREY, 3) + T(210, 500, 'brown, wilted', 's') + T(590, 500, 'green, healthy', 's'))
def field_with_heap(x0, y, heap):
    b = rect(x0, y - 20, 300, 130, '#d9b45a', 6) + ''.join(thin(x0 + 20 + k * 30, y - 10, x0 + 20 + k * 30, y + 100, '#a98a2a', 3) for k in range(9))
    return b + path(f'M{x0+90},{y+170} Q{x0+150},{y+170-heap} {x0+210},{y+170}Z', '#e8c43a')
put(E, 'term.18', title('Two fields, two heaps') + field_with_heap(50, 150, 70) + field_with_heap(450, 150, 170) + T(200, 400, 'smaller heap', 's') + T(600, 400, 'taller heap', 's') + T(400, 560, 'the same land can give more or less grain', 's'))
put(E, 'term.20', title('An empty frame') + rect(210, 120, 380, 360, '#8b5a2b', 10) + rect(240, 150, 320, 300, '#f4efe0', 4) + path('M260,170 L540,430', 'none', 3, '#d8cfb8') + thin(400, 120, 400, 90, INK, 4) + circ(400, 86, 8, STEEL) + T(400, 540, 'where an animal used to be', 's'))
STEPS = (('Least concern', '#4aa84a'), ('Near threatened', '#b5d33d'), ('Vulnerable', YEL), ('Endangered', ORG), ('Critically endangered', RED), ('Extinct in the wild', '#7a1020'), ('Extinct', '#1a1a1a'))
put(E, 'term.21', title('Seven steps of risk') + ''.join(rect(60 + k * 40, 90 + k * 68, 300 + k * 20, 56, col, 8) + TW(80 + k * 40, 126 + k * 68, name, 'start') for k, (name, col) in enumerate(STEPS)))

def tree(x, y, s=1, col=GREEN):
    return sc(rect(-8, 0, 16, 60, BROWN, 3) + circ(0, -20, 50, col) + circ(-30, 0, 34, col) + circ(30, 0, 34, col), x, y, s)
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def drop(x, y, s=1, f=BLUE): return sc(path('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', f), x, y, s)
def calendar(x, y, w=110, h=90, head=RED):
    return rect(x, y, w, h, '#fff', 6) + rect(x, y, w, 24, head, 6) + ''.join(thin(x + 12, y + 36 + r * 16, x + w - 12, y + 36 + r * 16, GREY, 2) for r in range(3))
def crop_rows(x, y, w, h):
    return rect(x, y, w, h, '#d9b45a', 6) + ''.join(thin(x + 20 + k, y + 10, x + 20 + k, y + h - 10, '#7ab648', 8) for k in range(0, int(w) - 30, 26))
put(E, 'term.3', title('A cell with a strand inside') + circ(400, 310, 220, '#c8e6b0') + circ(400, 310, 110, '#9bd36b') + wl([(330 + i, 310 + 34 * math.sin(i / 14)) for i in range(0, 141, 3)], RED, 8)
    + wl([(330 + i, 310 + 34 * math.sin(i / 14 + math.pi)) for i in range(0, 141, 3)], BLUE, 8) + ''.join(thin(330 + i, 310 + 34 * math.sin(i / 14), 330 + i, 310 + 34 * math.sin(i / 14 + math.pi), YEL, 4) for i in range(10, 140, 14))
    + T(400, 140, 'cell', 's') + T(400, 465, 'nucleus', 's') + T(400, 575, 'a coloured strand inside: DNA', 's'))
MISSING = ((1, 0), (2, 1), (0, 2), (3, 1), (2, 2))
put(E, 'term.24', title('A forest as a jigsaw') + ''.join((rect(110 + c * 145, 110 + r * 135, 140, 130, '#5fae4a', 10) + tree(180 + c * 145, 150 + r * 135, .45)) if (c, r) not in MISSING
    else f'<rect x="{110+c*145}" y="{110+r*135}" width="140" height="130" rx="10" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/>' for c in range(4) for r in range(3)) + T(400, 575, 'missing pieces leave holes in the forest', 's'))
put(E, 'term.26', title('A river with a grey stain') + path('M-10,300 Q200,200 400,330 Q600,450 810,350 L810,500 Q600,560 400,450 Q200,340 -10,420Z', '#7cc4ee')
    + path('M290,285 Q440,350 560,440 Q700,480 810,420 L810,500 Q620,540 480,480 Q380,440 310,340Z', '#9a9aa5') + rect(280, 160, 40, 140, STEEL, 4) + rect(240, 140, 120, 34, '#8f8f98', 6) + T(300, 120, 'pipe', 's') + T(640, 400, 'grey stain', 's') + T(400, 575, 'it spreads downstream', 's'))
put(E, 'term.27', title('Dry season, rainy season') + panel(30, 90, 360, 440, '#f6e3b0') + panel(410, 90, 360, 440, '#cfe3ee') + calendar(55, 115, 100, 80) + calendar(435, 115, 100, 80, BLUE) + sun(300, 200, 40)
    + rect(50, 400, 320, 110, '#c9a46a', 6) + ''.join(thin(70 + k * 50, 410 + (k % 2) * 30, 90 + k * 50, 440 + (k % 2) * 30, '#8b5a2b', 3) for k in range(6))
    + path('M590,240 Q570,240 565,220 Q560,190 595,185 Q610,155 650,170 Q690,170 695,205 Q725,210 715,240Z', '#9a9aa5') + ''.join(drop(560 + k * 45, 300 + (k % 2) * 40, .6) for k in range(5))
    + rect(430, 400, 320, 110, '#7ab648', 6) + ''.join(thin(450 + k * 20, 400, 450 + k * 20, 380 - (k % 3) * 8, '#3b7a2c', 4) for k in range(15)) + T(210, 560, 'dry', 's') + T(590, 560, 'rainy', 's'))
def fossil(x, y, op=1):
    return f'<g opacity="{op}">' + circ(x, y, 50, '#d9c8a0') + wl([(x + (4 + t * 0.7) * math.cos(t * .5), y + (4 + t * 0.7) * math.sin(t * .5)) for t in range(0, 60)], INK, 4) + '</g>'
put(E, 'term.28', title('Fossils fade away') + ''.join(rect(40 + k * 148, 190, 130, 200, '#f4efe0', 6) for k in range(5)) + ''.join(fossil(105 + k * 148, 290, op) for k, op in enumerate((1, .7, .4, .15)))
    + ''.join(f'<rect x="{40+k*148}" y="190" width="130" height="200" rx="6" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/>' for k in (3, 4)) + T(400, 460, 'each blank frame: a kind that is gone', 's'))
put(E, 'term.29', title('A paw print in the mud') + rect(60, 150, 520, 380, '#7a5a30', 40) + el(320, 370, 100, 80, '#5a3f20') + ''.join(el(320 + dx, 370 + dy, 36, 46, '#5a3f20', r) for dx, dy, r in ((-110, -90, -20), (-40, -140, 0), (40, -140, 0), (110, -90, 20)))
    + rect(620, 150, 60, 380, YEL, 4) + ''.join(thin(620, 150 + k * 38, 650 if k % 5 else 670, 150 + k * 38, INK, 3) for k in range(10)) + T(650, 575, 'ruler', 's') + T(320, 575, 'pug mark', 's'))
put(E, 'term.31', title('A small grove of old trees') + rect(0, 380, 800, 220, '#d9b45a', 0) + ''.join(thin(0, 400 + k * 30, 800, 400 + k * 30, '#a98a2a', 3) for k in range(7)) + ''.join(tree(180 + (k % 4) * 70, 300 + (k // 4) * 40 - (k % 2) * 25, 1.0, '#3b7a2c') for k in range(8))
    + rect(470, 350, 70, 55, '#c9ced8', 4) + poly([(460, 350), (505, 310), (550, 350)], '#9a9aa5') + el(505, 385, 14, 18, '#2b2b33') + T(250, 540, 'old trees', 's') + T(540, 440, 'stone shrine', 's') + T(400, 580, 'open farmland all around', 's'))
put(E, 'term.33', title('A forest gate') + ground(470, '#a9794a') + ''.join(tree(60 + k * 80, 380, .8, '#3b7a2c') for k in range(10)) + rect(220, 200, 24, 280, BROWN, 3) + rect(556, 200, 24, 280, BROWN, 3) + rect(244, 330, 312, 18, BROWN, 3)
    + rect(270, 120, 260, 110, '#fff', 8) + rect(278, 128, 244, 94, '#2a6fb0', 6) + TW(400, 185, 'FOREST') + dashed([(0, 530), (800, 530)], RED, 5) + T(400, 580, 'boundary line', 's'))

def scene_block():
    return rect(0, 0, 360, 360, '#d9b45a', 10) + ''.join(thin(20 + k * 26, 14, 20 + k * 26, 346, '#7ab648', 9) for k in range(13)) + rect(400, 0, 360, 360, '#2f6a2a', 10) + ''.join(tree(450 + (k % 3) * 100, 90 + (k // 3) * 110, .7, '#5fae4a') for k in range(9))
def scene_patch():
    b = rect(0, 0, 760, 360, '#a8c86a', 10)
    for x, y, w, h, col in ((20, 20, 200, 120, '#d9b45a'), (240, 20, 150, 120, '#7ab648'), (410, 20, 160, 110, '#e8c43a'), (590, 20, 150, 120, '#c9a46a'), (20, 200, 170, 140, '#7ab648'), (210, 200, 180, 140, '#d9b45a'), (410, 190, 130, 150, '#e8c43a'), (560, 200, 180, 140, '#7ab648')):
        b += rect(x, y, w, h, col, 4)
    return b + ''.join(thin(0, y, 760, y, '#2f6a2a', 14) for y in (160, 180)) + '<ellipse class="o" cx="620" cy="260" rx="60" ry="36" fill="#7cc4ee"/>' + ''.join(tree(60 + k * 110, 175, .3, '#3b7a2c') for k in range(7))
put(E, 'term.37', title('One crop beside untouched forest') + sc(scene_block(), 20, 120) + T(200, 530, 'one crop', 's') + T(600, 530, 'untouched forest', 's'))
put(E, 'term.38', title('A patchwork of small fields') + sc(scene_patch(), 20, 120) + T(400, 530, 'small fields, hedges, trees and a pond', 's'))
def packet(x, y, col):
    return rect(x, y - 84, 60, 84, '#fffdf5', 5) + rect(x + 8, y - 70, 44, 20, col, 3) + ''.join(el(x + 18 + (k % 3) * 12, y - 30 + (k // 3) * 14, 5, 3, col, k * 50) for k in range(6))
put(E, 'term.39', title('A cold room of seed packets') + rect(60, 100, 680, 460, '#e8f4fa', 14) + ''.join(rect(90, y, 620, 14, BROWN, 3) + ''.join(packet(110 + k * 78, y, ['#c0392b', '#b5651d', YEL, GREEN, '#b04ad1', ORG][(k + r) % 6]) for k in range(8)) for r, y in enumerate((230, 380, 530)))
    + ''.join(thin(690, 130, 690 + 22 * math.cos(math.radians(a)), 130 + 22 * math.sin(math.radians(a)), BLUE, 4) for a in (0, 60, 120, 180, 240, 300)) + T(400, 585, 'cold and dry keeps seeds alive', 's'))
put(E, 'term.40', title('A flooded rice field') + rect(0, 300, 800, 300, '#cfe3ee', 0) + rect(40, 330, 720, 210, '#7cc4ee', 10) + ''.join(thin(70 + k * 24, 400, 70 + k * 24, 330 - (k % 3) * 6, '#5fae4a', 5) for k in range(28))
    + path('M0,400 L30,350 L90,350 L120,400 L120,560 L0,560Z', '#a9794a') + path('M680,400 L710,350 L770,350 L800,400 L800,560 L680,560Z', '#a9794a') + T(60, 470, 'bund', 's') + T(740, 470, 'bund', 's') + T(400, 585, 'a raised edge of earth holds the water in', 's'))
put(E, 'term.41', title('Curd, and what is in it') + path('M80,320 L360,320 Q340,500 220,500 Q100,500 80,320Z', '#fff') + el(220, 322, 140, 32, '#fffdf0') + thin(330, 300, 480, 240, INK, 4) + circ(580, 250, 150, '#fffdf0')
    + ''.join(el(520 + (k * 53) % 120, 190 + (k * 37) % 110, 26, 11, '#9bd36b', (k * 40) % 180) for k in range(9)) + thin(690, 360, 740, 440, BROWN, 12) + T(220, 560, 'a bowl of curd', 's') + T(580, 450, 'tiny living cells', 's'))
put(E, 'term.44', title('Rock salt and table salt') + poly([(80, 420), (110, 300), (190, 250), (280, 280), (330, 360), (300, 430)], '#f4b6c6') + poly([(190, 250), (215, 340), (330, 360)], '#fad3de') + poly([(110, 300), (215, 340), (80, 420)], '#e89aae')
    + path('M470,430 Q580,300 690,430Z', '#fff') + ''.join(dot(490 + (k * 29) % 180, 410 - (k * 17) % 60, 3, GREY) for k in range(24)) + T(200, 500, 'rock salt', 's') + T(580, 500, 'table salt', 's'))
put(E, 'term.46', title('Pressure on a forest') + ''.join(tree(300 + (k % 4) * 70, 290 + (k // 4) * 70 - (k % 2) * 20, 1.0, '#3b7a2c') for k in range(8)) + rect(60, 70, 680, 50, '#8f8f98', 4) + dashed([(70, 95), (730, 95)], '#fff6e0', 4)
    + rect(30, 250, 180, 150, '#d9b45a', 6) + ''.join(thin(50 + k * 26, 262, 50 + k * 26, 388, '#7ab648', 8) for k in range(6)) + poly([(600, 300), (740, 330), (740, 350), (600, 360)], '#c9ced8') + ''.join(poly([(600 + k * 28, 360 - k * 2), (614 + k * 28, 372), (628 + k * 28, 358 - k * 2)], '#c9ced8') for k in range(5)) + rect(580, 290, 24, 80, BROWN, 4)
    + A(400, 130, 400, 220, RED, 10) + A(220, 330, 290, 330, RED, 10) + A(590, 330, 520, 330, RED, 10) + T(420, 175, 'road', 's', 'start') + T(120, 440, 'field', 's') + T(670, 400, 'saw', 's'))
def tree_kind(kind, x, y):
    if kind == 'round': return tree(x, y - 20, .6, GREEN)
    if kind == 'tall': return rect(x - 6, y - 20, 12, 60, BROWN, 3) + el(x, y - 50, 26, 55, '#3b7a2c')
    if kind == 'banyan': return rect(x - 10, y - 10, 20, 50, BROWN, 3) + el(x, y - 30, 62, 32, '#3b7a2c') + ''.join(thin(x - 40 + k * 20, y - 6, x - 40 + k * 20, y + 40, BROWN, 3) for k in range(5))
    if kind == 'palm': return palm(x, y + 40, .3, False)
    return rect(x - 5, y + 10, 10, 30, BROWN, 3) + poly([(x - 36, y + 12), (x, y - 70), (x + 36, y + 12)], '#2f6a2a')
def mini_land(x, y, kind):
    b = rect(x, y, 140, 120, '#cfe3ee', 6)
    if kind == 'desert': b = rect(x, y, 140, 120, '#f3d98a', 6) + circ(x + 105, y + 30, 14, '#ffd84a') + rect(x + 40, y + 50, 16, 60, '#5fae4a', 6) + rect(x + 26, y + 66, 14, 8, '#5fae4a', 3)
    if kind == 'forest': b = rect(x, y, 140, 120, '#a8c86a', 6) + ''.join(tree(x + 30 + k * 40, y + 60 + (k % 2) * 8, .4, '#2f6a2a') for k in range(3))
    if kind == 'grass': b = rect(x, y, 140, 120, '#c9dd7a', 6) + ''.join(thin(x + 14 + k * 16, y + 110, x + 14 + k * 16, y + 80 - (k % 3) * 10, '#5fae4a', 4) for k in range(8))
    if kind == 'hill': b = rect(x, y, 140, 120, SKY, 6) + poly([(x + 10, y + 110), (x + 60, y + 30), (x + 110, y + 110)], '#8f8f98') + poly([(x + 44, y + 52), (x + 60, y + 30), (x + 76, y + 52)], '#fff') + poly([(x + 70, y + 110), (x + 105, y + 55), (x + 135, y + 110)], '#a8a8b0')
    if kind == 'reef': b = rect(x, y, 140, 120, '#4aa3df', 6) + ''.join(path(f'M{x+20+k*30},{y+112} L{x+20+k*30},{y+80-(k%2)*14} L{x+8+k*30},{y+64-(k%2)*14} M{x+20+k*30},{y+80-(k%2)*14} L{x+34+k*30},{y+66-(k%2)*14}', 'none', 5, [PINK, ORG, '#b04ad1', RED][k % 4]) for k in range(4))
    return b
put(E, 'expl.1', title('Many kinds at three levels') + T(40, 100, 'kinds of mango', 's', 'start') + ''.join(mango_var(100 + k * 150, 175, rx, ry, col, bl, rot) for k, (rx, ry, col, bl, rot) in enumerate(((46, 52, '#e8c43a', RED, 0), (62, 40, '#8fc24a', '#d8dc5a', -12), (40, 56, '#f2a516', '#e8593b', 5), (54, 46, '#c8dc4a', '#e8c43a', 15), (50, 50, '#d9702a', '#7a3b1a', -8))))
    + T(40, 245, 'kinds of tree', 's', 'start') + ''.join(tree_kind(kind, 100 + k * 150, 330) for k, kind in enumerate(('round', 'tall', 'banyan', 'palm', 'cone')))
    + T(40, 425, 'kinds of place', 's', 'start') + ''.join(mini_land(40 + k * 148, 445, kind) for k, kind in enumerate(('desert', 'forest', 'grass', 'hill', 'reef'))))
def balcony(x0, plants):
    b = panel(x0, 100, 360, 370)
    for r in range(4):
        for c in range(5):
            px, py = x0 + 55 + c * 64, 200 + r * 80
            b += path(f'M{px-22},{py} L{px+22},{py} L{px+16},{py+36} L{px-16},{py+36}Z', '#c0603a') + circ(px, py - 14, 20, plants[r * 5 + c])
    return b
put(E, 'expl.2', title('Twenty pots, two balconies') + balcony(30, [GREEN] * 5 + [YEL] * 5 + [RED] * 5 + ['#b04ad1'] * 5) + balcony(410, [GREEN] * 19 + [YEL]) + T(210, 520, 'four kinds, in equal blocks', 's') + T(590, 520, 'nearly all money plant', 's'))
put(E, 'expl.10', title('One support or many?') + thin(30, 450, 770, 450, INK, 5) + poly([(170, 450), (230, 450), (200, 370)], BROWN) + rect(60, 350, 280, 20, '#d9a04e', 4)
    + ''.join(rect(x, 370, w, 80, col, 3) for x, w, col in ((470, 40, RED), (512, 28, BLUE), (542, 50, YEL), (594, 32, GREEN), (628, 44, '#b04ad1'), (674, 36, ORG))) + rect(450, 350, 280, 20, '#d9a04e', 4)
    + T(200, 280, '?', 't') + T(590, 280, '?', 't') + T(200, 510, 'one support', 's') + T(590, 510, 'many supports', 's'))
put(E, 'expl.19', title('Two ways to use land') + panel(15, 120, 380, 240) + panel(405, 120, 380, 240) + sc(scene_block(), 24, 150, .48) + sc(scene_patch(), 414, 150, .48) + T(205, 410, 'a block of crop, a block of forest', 's') + T(595, 410, 'small fields, trees, hedges, ponds', 's'))

def frog(x, y, s=1):
    return sc(el(0, 0, 40, 28, '#8e44ad') + circ(-18, -26, 12, '#8e44ad') + circ(18, -26, 12, '#8e44ad') + dot(-18, -28, 5, '#fff') + dot(18, -28, 5, '#fff') + dot(-18, -28, 2.5) + dot(18, -28, 2.5) + el(-34, 22, 18, 8, '#8e44ad', -20) + el(34, 22, 18, 8, '#8e44ad', 20), x, y, s)
def glass(x, y):
    return path(f'M{x-22},{y-50} L{x+22},{y-50} L{x+16},{y} L{x-16},{y}Z', '#e8f4fa') + path(f'M{x-20},{y-28} L{x+20},{y-28} L{x+16},{y} L{x-16},{y}Z', BLUE)
put(E, 'expl.20', title('Not yet settled') + rect(385, 220, 30, 320, BROWN, 4) + rect(300, 540, 200, 24, BROWN, 6) + circ(400, 220, 16, YEL)
    + f'<g transform="rotate(-5 400 220)">' + rect(150, 210, 500, 20, BROWN, 6) + '</g>'
    + thin(180, 235, 130, 360, INK, 3) + thin(180, 235, 230, 360, INK, 3) + thin(620, 195, 570, 320, INK, 3) + thin(620, 195, 670, 320, INK, 3)
    + path('M100,360 L260,360 Q240,410 180,410 Q120,410 100,360Z', STEEL) + path('M540,320 L700,320 Q680,370 620,370 Q560,370 540,320Z', STEEL)
    + ''.join(circ(125 + k * 14, 340 - (k % 2) * 12, 13, '#ffd84a') for k in range(4)) + mango_var(190, 330, 24, 28, '#e8c43a', RED) + glass(235, 360)
    + frog(620, 292, .9) + T(400, 130, '?', 't') + T(400, 588, 'coins, fruit, water  or  one small frog', 's'))
put(E, 'expl.9', title('Tall rice stands above the flood') + rect(0, 480, 800, 120, '#a9794a', 0) + ''.join(''.join(thin(30 + s0 * 150 + k * 22, 480, 30 + s0 * 150 + k * 22, 480 - h, '#5fae4a', 6) + el(30 + s0 * 150 + k * 22, 480 - h, 5, 14, '#e8c43a') for k in range(6)) for s0, h in enumerate((70, 90, 240, 100, 80)))
    + '<rect x="-10" y="340" width="820" height="150" fill="#4aa3df" opacity=".55"/>' + thin(0, 340, 800, 340, '#2a6fb0', 4) + T(120, 300, 'short rice: under water', 's') + T(480, 180, 'tall rice: heads above', 's') + T(400, 560, 'flood water covers the short strips', 's'))
def seed_bag(x, y, col, seed):
    return path(f'M{x-34},{y} L{x+34},{y} L{x+42},{y+90} L{x-42},{y+90}Z', col) + path(f'M{x-14},{y} L{x-10},{y-18} L{x+10},{y-18} L{x+14},{y}Z', col) + thin(x - 12, y - 6, x + 12, y - 6, INK, 5) + ''.join(el(x - 10 + (k % 3) * 10, y - 26 - (k // 3) * 4, 6, 4, seed, k * 40) for k in range(5))
put(E, 'story.2', title('Six bags of seed') + rect(30, 430, 600, 30, '#c0603a', 4) + ''.join(thin(30 + k * 40, 430, 30 + k * 40, 460, '#e8a050', 4) for k in range(16)) + ''.join(seed_bag(95 + k * 100, 330, col, sd) for k, (col, sd) in enumerate((('#c0392b', '#e8c43a'), ('#2a6fb0', '#8e1b1b'), ('#d9a04e', '#fffdf5'), ('#4a9a4a', '#2b2b33'), ('#b04ad1', '#c0603a'), ('#e8c43a', '#7ab648'))))
    + '<circle cx="700" cy="380" r="80" fill="#ffe8a0" opacity=".5"/>' + path('M660,440 Q700,490 740,440Z', '#c0603a') + path('M700,380 Q680,410 700,432 Q720,410 700,380Z', '#ffa11a') + T(700, 520, 'lamp', 's') + T(330, 520, 'a different grain in every bag', 's'))
put(E, 'story.3', title('After the flood') + rect(0, 330, 400, 270, '#a9794a', 0) + rect(0, 380, 400, 220, '#8b6a3a', 0) + ''.join(thin(30 + k * 40, 480, 30 + k * 40, 190, '#5fae4a', 6) + el(30 + k * 40, 190, 7, 22, '#e8c43a') for k in range(9))
    + rect(400, 330, 400, 270, '#a8a8b0', 0) + ''.join(thin(420 + k * 38, 460 - (k % 3) * 20, 480 + k * 38, 490 - (k % 3) * 20, '#8f8f98', 6) for k in range(10)) + ''.join(thin(430 + k * 38, 500 - (k % 2) * 15, 495 + k * 38, 530 - (k % 2) * 15, '#7a7a82', 6) for k in range(9))
    + thin(400, 100, 400, 600, INK, 4) + T(200, 140, 'tall rice, brown flood water', 's') + T(600, 140, 'flattened and grey', 's'))

def globe_dots():
    import random
    rng = random.Random(7); cols = [GREEN, ORG, RED, '#b04ad1', YEL, BLUE]; b = ''
    for k in range(150):
        lat = math.radians(rng.uniform(-24, 24)) if k < 144 else math.radians(rng.choice((-1, 1)) * rng.uniform(40, 80))
        lon = math.radians(rng.uniform(-80, 80))
        b += circ(round(300 + 190 * math.cos(lat) * math.sin(lon)), round(300 - 190 * math.sin(lat)), 7, cols[k % 6])
    return b
put(E, 'expl.5', title('Life is crowded near the equator') + circ(300, 300, 200, '#cfe8f5') + ''.join(f'<ellipse cx="300" cy="{300 - 190 * math.sin(math.radians(a))}" rx="{200 * math.cos(math.radians(a))}" ry="{20 * math.cos(math.radians(a))}" fill="none" stroke="#4a7fa0" stroke-width="2"/>' for a in (-60, -30, 30, 60)) + thin(100, 300, 500, 300, '#4a7fa0', 3)
    + globe_dots() + T(620, 300, 'equator', 's', 'start') + T(620, 150, 'few kinds', 's', 'start') + T(620, 470, 'few kinds', 's', 'start') + T(700, 250, '?', 't') + T(650, 360, '?', 't') + T(720, 330, '?', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

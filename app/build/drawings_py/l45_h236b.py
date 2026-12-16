"""Code-drawn diagrams for Science L5 units (seasons, rhythms, ecology, electricity, energy, environment, evolution, food).
python3 app/build/drawings_py/l45_h236b.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, GREY, ORG, BROWN, rect, path, thin, dashed, T, title, ground, sc,
                    pol, arc, wl, sun)

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def earth(x, y, r):
    return sc(circ(0, 0, r, '#4aa3df') + el(-r * .25, -r * .2, r * .38, r * .3, GREEN, -20) + el(r * .3, r * .35, r * .3, r * .22, GREEN, 30), x, y)
def axis(x, y, r, tilt, col=INK):
    a = math.radians(tilt); L = r + 26
    return thin(x - L * math.sin(a), y + L * math.cos(a), x + L * math.sin(a), y - L * math.cos(a), col, 4)
def fat(x1, y1, x2, y2, col, w=10):
    a = math.atan2(y2 - y1, x2 - x1); h = min(w * 2.2, 44); bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a); nx, ny = -math.sin(a) * h * .7, math.cos(a) * h * .7
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2},{y2} {bx+nx:.0f},{by+ny:.0f} {bx-nx:.0f},{by-ny:.0f}" fill="{col}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
def axes(x0, y0, x1, y1):
    return thin(x0, y0, x0, y1, INK, 4) + thin(x0, y0, x1, y0, INK, 4)
def tree(x, y, s=1, f='#4f9a3e'):
    return sc(rect(-8, -10, 16, 60, BROWN, 3) + circ(0, -40, 42, f) + circ(-28, -18, 28, f) + circ(28, -18, 28, f), x, y, s)
def deer(x, y, s=1):
    b = ''.join(thin(x_, 22, x_, 58, INK, 5) for x_ in (-26, -14, 18, 30))
    b += el(0, 8, 42, 20, '#b9814a') + el(48, -22, 12, 16, '#b9814a', 20) + line([(36, -2), (46, -24)], 12, 'stroke="#b9814a"') + el(54, -30, 13, 10, '#b9814a', 20)
    b += line([(52, -42), (50, -62), (60, -72)], 3) + line([(50, -62), (42, -72)], 3)
    return sc(b, x, y, s)

# ---------- seasons ----------
SE = 'sci.day-night-seasons.seasons.L5'
put(SE, 'expl.0', title('Two journeys at once')
    + f'<circle cx="400" cy="330" r="190" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>'
    + sun(400, 330, 50) + earth(400, 140, 34) + arc(400, 140, 56, -150, 100)
    + T(490, 135, 'turns once in 24 hours', 's', 'start') + T(400, 345, 'Sun', 's') + T(400, 560, 'once round the Sun: 1 year', 't'))
def beam(x, w, ang, gy, fill):
    a = math.radians(ang); dx, dy = math.sin(a), math.cos(a); px, py = dy, -dx; top = 190
    t = (gy - top) / dy
    p1 = (x, top); p2 = (x + w * px, top + w * py); p3 = (p2[0] + dx * (gy - p2[1]) / dy, gy); p4 = (x + dx * t, gy)
    return poly([p1, p2, p3, p4], fill), (min(p3[0], p4[0]), max(p3[0], p4[0]))
b1, s1 = beam(90, 90, 0, 470, '#ffe27a'); b2, s2 = beam(300, 90, 45, 470, '#ffeeb0')
put(SE, 'expl.2', title('The same sunlight, spread thin') + b1 + b2 + ground(470, '#b99262')
    + thin(s1[0], 470, s1[1], 470, '#ffd84a', 12) + thin(s2[0], 470, s2[1], 470, '#f6dc8a', 12)
    + T(190, 540, 'straight: small, bright patch', 's') + T(560, 540, 'slanted: long, pale patch', 's') + sun(135, 120, 30) + sun(282, 108, 30))
dirs = ((400, 130), (660, 320), (400, 510), (140, 320))
put(SE, 'expl.3', title('The lean stays the same all year')
    + f'<ellipse cx="400" cy="320" rx="260" ry="190" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>'
    + sun(400, 320, 44) + ''.join(axis(x, y, 30, -23) + earth(x, y, 30) for x, y in dirs)
    + T(400, 580, 'axis points the same way (right) at every point', 's'))
put(SE, 'expl.1', title('Not far, not near: a nearly round orbit')
    + f'<circle cx="400" cy="320" r="200" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>'
    + sun(424, 320, 38) + earth(600, 320, 22) + earth(200, 320, 22)
    + T(600, 380, 'January: nearest', 's') + T(200, 380, 'July: farthest', 's') + T(400, 570, 'Sun drawn off-centre by a lot more than in real life', 's'))
def curvewl(f, col): return wl([(120 + m * 48.3, 450 - f(m) * 260) for m in [k / 4 for k in range(0, 49)]], col, 6)
put(SE, 'expl.7', title('Daylight first, warmth a little later') + axes(120, 450, 700, 140)
    + curvewl(lambda m: 0.5 + 0.5 * math.cos(2 * math.pi * (m - 5.7) / 12), '#f2a516')
    + curvewl(lambda m: 0.5 + 0.5 * math.cos(2 * math.pi * (m - 7.0) / 12), RED)
    + T(120, 490, 'Jan', 's') + T(395, 490, 'Jun', 's') + T(700, 490, 'Dec', 's')
    + T(330, 175, 'daylight hours', 's', 'end') + T(640, 215, 'temperature', 's') + T(400, 560, 'June 21 to peak heat: a few weeks', 's'))
def planet(x, y, r, tilt, f, name, deg, stripes=False):
    b = circ(x, y, r, f)
    if stripes: b += ''.join(thin(x - r * .85, y + k * 24, x + r * .85, y + k * 24, '#b5703a', 6) for k in (-2, -1, 0, 1, 2))
    return b + axis(x, y, r, tilt) + T(x, 450, name, 't') + T(x, 484, deg, 's')
put(SE, 'expl.12', title('How far do planets lean?') + planet(105, 300, 48, 23, '#4aa3df', 'Earth', '23 degrees')
    + planet(285, 300, 38, 25, '#d9704a', 'Mars', '25 degrees') + planet(480, 300, 60, 98, '#9fe0e8', 'Uranus', '98 degrees')
    + planet(690, 300, 80, 3, '#e2b27a', 'Jupiter', '3 degrees', True) + T(400, 560, 'Lean from straight up', 's'))
# ---------- rhythms ----------
RH = 'sci.day-night-seasons.rhythms-of-nature.L5'
put(RH, 'expl.3', title('Sleep in a room with no windows')
    + ''.join(thin(150 + k * 98, 90, 150 + k * 98, 500, GREY, 2) + T(150 + k * 98, 530, h, 's') for k, h in enumerate(('8 pm', '12 am', '4 am', '8 am', '12 pm', '4 pm', '8 pm')))
    + ''.join(rect(150 + (3 + 0.9 * d) * 24.5, 110 + d * 56, 8 * 24.5, 38, '#4b5aa8', 8) + T(100, 138 + d * 56, f'Day {d + 1}', 's') for d in range(7))
    + dashed([(150 + 3 * 24.5, 100), (150 + 9.3 * 24.5, 480)], RED, 3) + T(560, 580, 'each night starts a little later', 's'))
def icon_cloud(x, y):
    return (circ(x - 20, y, 22, '#c9d6e6') + circ(x + 12, y - 8, 28, '#c9d6e6') + circ(x + 40, y + 2, 20, '#c9d6e6') + rect(x - 40, y, 100, 22, '#c9d6e6', 8)
            + ''.join(thin(x - 20 + k * 25, y + 40, x - 28 + k * 25, y + 62, BLUE, 5) for k in range(3)))
def icon_mist(x, y):
    return (sun(x, y - 10, 18) + ''.join(wl([(x - 50 + i, y + 30 + k * 18 + 4 * math.sin(i / 10)) for i in range(0, 101, 5)], '#8aa6c0', 4) for k in range(3)))
def icon_sheaf(x, y):
    return ''.join(thin(x, y + 40, x + k * 14, y - 30, '#c9962a', 5) + el(x + k * 16, y - 36, 6, 14, '#f2c14e', k * 8) for k in range(-2, 3))
def icon_bare(x, y):
    return line([(x, y + 45), (x, y - 5)], 7) + line([(x, y + 15), (x - 28, y - 25)], 5) + line([(x, y + 5), (x + 30, y - 32)], 5) + line([(x - 14, y - 5), (x - 22, y - 40)], 4)
def icon_spring(x, y):
    return line([(x, y + 45), (x, y - 5)], 5) + el(x - 20, y - 8, 18, 9, GREEN, -30) + el(x + 20, y - 8, 18, 9, GREEN, 30) + circ(x, y - 22, 14, '#f4a6b8') + dot(x, y - 22, 5, '#f6c744')
wedges = ((icon_cloud, 'rains', '#d9e8f5'), (icon_mist, 'cool mist', '#e3eef0'), (icon_sheaf, 'harvest', '#f8e7b0'),
          (icon_bare, 'bare branches', '#e9e1d6'), (icon_spring, 'new leaves', '#e2f2cf'), (lambda x, y: sun(x, y - 10, 30), 'hot sun', '#fbd4a0'))
def wheel_body():
    b = ''
    for k, (fn, lab, col) in enumerate(wedges):
        a0, a1 = k * 60 - 30, k * 60 + 30
        (x0, y0), (x1, y1) = pol(400, 335, 245, a0), pol(400, 335, 245, a1)
        b += f'<path class="o" d="M400,335 L{x0:.0f},{y0:.0f} A245,245 0 0 1 {x1:.0f},{y1:.0f}Z" fill="{col}"/>'
    for k, (fn, lab, col) in enumerate(wedges):
        x, y = pol(400, 335, 150, k * 60); b += fn(round(x), round(y) - 14) + T(round(x), round(y) + 56, lab, 's')
    return b
put(RH, 'expl.15', title('Six seasons in the year') + wheel_body())
# ---------- populations / levels of life ----------
PO = 'sci.ecology.populations.L5'
put(PO, 'expl.8', title('Rats rise first, snakes follow') + axes(100, 110, 720, 480)
    + wl([(100 + i, 300 - 110 * math.sin(i / 52)) for i in range(0, 600, 6)], ORG, 6)
    + wl([(100 + i, 380 - 55 * math.sin((i - 65) / 52)) for i in range(0, 600, 6)], '#5a8f3a', 6)
    + T(170, 190, 'rats', 't') + T(300, 450, 'snakes', 't') + T(410, 530, 'time', 's'))
def pyramid(labels):
    b = ''.join(poly(pts, f) for pts, f in (([(120, 470), (680, 470), (600, 360), (200, 360)], '#8fcf5a'), ([(200, 360), (600, 360), (520, 250), (280, 250)], '#d9a76a'), ([(280, 250), (520, 250), (400, 140)], '#f2a43a')))
    return b + T(400, 425, labels[0], 's') + T(400, 315, labels[1], 's') + T(400, 228, labels[2], 's')
put(PO, 'expl.13', title('Each step holds less') + pyramid(('grass: a wide band', 'deer: narrower', 'tiger')) + sun(110, 110, 34)
    + fat(140, 150, 185, 345, '#f2a516', 10) + T(400, 540, 'sunlight lands on grass; less and less is passed up', 's'))
def hill_panel(y, sky, grass, leaves, herd, label):
    b = rect(40, y, 720, 210, sky, 10) + path(f'M40,{y+210} L40,{y+120} Q220,{y+40} 400,{y+110} Q580,{y+30} 760,{y+100} L760,{y+210}Z', grass)
    b += tree(130, y + 100, .6, leaves) + tree(640, y + 90, .6, leaves)
    b += ''.join(deer(x, y + 150, .55) for x in herd) + T(400, y + 30, label, 't')
    return b
put(PO, 'expl.7', title('One hillside, two seasons')
    + hill_panel(80, '#cfe8f7', '#5fae4a', '#3f8f3a', (200, 290, 380, 470, 560), 'monsoon: green, many deer')
    + hill_panel(330, '#f7e3c4', '#c9a56a', '#8a7a4a', (380,), 'dry season: brown, few deer'))
LI = 'sci.ecology.levels-of-life.L5'
def ring_loop(cx, cy, r, n, col):
    return ''.join(arc(cx, cy, r, k * 360 / n + 15, (k + 1) * 360 / n - 15) for k in range(n)).replace('class="o n"', f'class="o n" style="stroke:{col}"')
put(LI, 'expl.4', title('Light in, heat out, matter goes round') + circ(400, 330, 120, '#4aa3df') + el(360, 290, 40, 28, GREEN, -20) + el(450, 370, 36, 24, GREEN, 30)
    + fat(60, 150, 270, 260, '#f2a516', 14) + T(120, 120, 'sunlight in', 's')
    + ''.join(fat(520 + k * 10, 230 + k * 60, 730 + k * 10, 170 + k * 70, RED, 6) for k in range(3)) + T(660, 120, 'heat out', 's')
    + ring_loop(400, 330, 148, 3, '#2f8f3a') + T(400, 540, 'the same matter is used again and again', 's'))
put(LI, 'expl.7', title('Two kinds of loop')
    + ring_loop(210, 300, 150, 3, '#2f8f3a') + path('M175,360 L245,360 L210,305Z', '#8f8f98') + thin(110, 300, 310, 300, INK, 8) + circ(125, 278, 18, ORG) + circ(295, 278, 18, ORG)
    + T(210, 520, 'settles level', 't') + T(210, 555, 'too much, then less', 's')
    + ring_loop(590, 300, 150, 3, RED) + thin(480, 250, 700, 380, INK, 8) + circ(520, 235, 14, '#e8e8f0') + circ(590, 272, 26, '#e8e8f0') + circ(660, 330, 44, '#e8e8f0')
    + T(590, 520, 'grows and grows', 't') + T(590, 555, 'more makes more', 's'))
def bee(x, y, s=1):
    return sc(el(-6, -14, 14, 9, '#dff1fa', -30) + el(10, -14, 14, 9, '#dff1fa', 30) + el(0, 0, 22, 14, '#f6c744') + thin(-6, -12, -6, 12, INK, 4) + thin(6, -12, 6, 12, INK, 4) + dot(-18, -2, 3), x, y, s)
def hexcell(x, y, r): return poly([(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], '#f2d27a')
put(LI, 'expl.2', title('Together, bees keep the nest warm') + rect(40, 100, 520, 400, '#fff0c9', 12)
    + ''.join(hexcell(110 + c * 60 + (r % 2) * 30, 160 + r * 52, 30) for r in range(6) for c in range(7))
    + ''.join(bee(130 + (k * 97) % 400, 170 + (k * 61) % 300, 1.1) for k in range(14))
    + rect(590, 150, 26, 260, '#fff', 12) + circ(603, 430, 30, RED) + rect(597, 300, 14, 130, RED, 3) + T(603, 120, '35 degrees C', 's')
    + el(700, 300, 70, 28, '#6fbf4a', -10) + bee(700, 272, 1.3) + T(700, 370, 'one bee alone', 's'))
def face(x, y, r):
    return circ(x - r * 1.0, y, r * .3, '#8a5a3a') + circ(x + r * 1.0, y, r * .3, '#8a5a3a') + circ(x, y, r, '#8a5a3a') + el(x, y + r * .25, r * .62, r * .55, '#f0c9a0') + dot(x - r * .25, y - r * .1, r * .09) + dot(x + r * .25, y - r * .1, r * .09)
rings = ((385, 250, '#cfe8f7', 'the whole Earth'), (315, 205, '#dff1d0', 'forest, stream and rain'), (245, 160, '#c3e3a8', 'a forest of many beings'), (170, 115, '#f6e3b0', 'a troop'))
put(LI, 'expl.0', title('From one monkey to the whole Earth') + ''.join(f'<ellipse class="o" cx="400" cy="335" rx="{rx}" ry="{ry}" fill="{f}"/>' + T(400, 335 - ry + 32, lab, 's') for rx, ry, f, lab in rings)
    + '<ellipse class="o" cx="400" cy="335" rx="90" ry="60" fill="#fff6e0"/>' + face(400, 335, 30))
IN = 'sci.ecology.interdependence.L5'
def rockpanel(x, stage):
    b = rect(x, 140, 170, 320, '#d9ecf7', 10) + poly([(x + 10, 440), (x + 30, 340), (x + 85, 300), (x + 145, 340), (x + 160, 440)], '#8f8f98')
    if stage >= 1: b += ''.join(el(x + 60 + k * 30, 330 + (k % 2) * 25, 16, 9, '#e0c34a', k * 20) for k in range(3))
    if stage >= 2: b += path(f'M{x+20},440 Q{x+85},380 {x+150},440Z', '#6b4a2a') + ''.join(circ(x + 50 + k * 28, 400, 12, '#5aa84a') for k in range(4))
    if stage >= 3: b += ''.join(tree(x + 55 + k * 60, 400, .35) for k in range(2)) + ''.join(leaf_tuft(x + 40 + k * 45, 440) for k in range(3))
    return b
def leaf_tuft(x, y): return thin(x, y, x - 8, y - 24, '#3f8f3a', 4) + thin(x, y, x + 8, y - 22, '#3f8f3a', 4)
put(IN, 'expl.11', title('Slowly, bare rock becomes a home')
    + ''.join(rockpanel(40 + k * 190, k) + T(125 + k * 190, 500, lab, 's') for k, lab in enumerate(('bare rock', 'lichen crusts', 'moss and soil', 'small plants')))
    + ''.join(fat(212 + k * 190, 300, 232 + k * 190, 300, INK, 4) for k in range(3)))
CU = 'sci.electricity.current-and-resistance.L5'
def bird(x, y):
    return (line([(x - 10, y + 22), (x - 10, y + 44)], 4) + line([(x + 14, y + 22), (x + 14, y + 44)], 4) + poly([(x - 40, y), (x - 90, y - 14), (x - 88, y + 18)], '#4a6fa5')
            + el(x, y, 42, 26, '#6b8fc5') + circ(x + 44, y - 22, 17, '#6b8fc5') + poly([(x + 60, y - 24), (x + 78, y - 18), (x + 60, y - 14)], ORG) + dot(x + 48, y - 26, 3))
put(CU, 'expl.1', title('Why a bird on one wire is safe')
    + thin(40, 330, 380, 330, INK, 8) + bird(210, 285)
    + T(210, 430, 'both feet: same level', 's') + T(210, 460, 'no difference', 't')
    + rect(430, 250, 300, 90, '#c9ced8', 14) + rect(730, 275, 22, 40, '#c9ced8', 4)
    + ''.join(dot(445 + (k % 5) * 14, 262 + (k // 5) * 20, 5, BLUE) for k in range(15)) + ''.join(dot(560 + k * 48, 270 + (k * 37) % 50, 5, BLUE) for k in range(4))
    + T(490, 240, 'crowded (-)', 's') + T(690, 240, 'thinned (+)', 's') + thin(445, 380, 730, 380, INK, 3) + T(590, 420, '1.5 volts between the ends', 't'))
SC = 'sci.electricity.storing-charge.L5'
def dots_in(x, y, w, h, n, col=BLUE): return ''.join(dot(x + 14 + (k * 29) % (w - 28), y + 14 + (k * 17 + (k // 3) * 11) % (h - 28), 6, col) for k in range(n))
def plate_pair(x, y, n1, n2):
    return rect(x, y, 150, 90, '#c9ced8', 6) + dots_in(x, y, 150, 90, n1) + rect(x + 190, y, 150, 90, '#c9ced8', 6) + dots_in(x + 190, y, 150, 90, n2)
put(SC, 'expl.3', title('Charge moves; the total stays')
    + T(215, 110, 'before', 't') + plate_pair(45, 130, 8, 8) + T(215, 280, '8 + 8 = 16', 't')
    + T(215, 350, 'after', 't') + plate_pair(45, 370, 13, 3) + T(215, 520, '13 + 3 = 16', 't')
    + T(620, 330, 'each dot is an', 's') + T(620, 358, 'extra electron', 's'))
def pair(x, w, gap, n):
    xs = [x + 20 + k * (w - 40) / (n - 1) for k in range(n)]
    return (rect(x, 330 - gap / 2 - 14, w, 14, '#c9ced8', 3) + rect(x, 330 + gap / 2, w, 14, '#c9ced8', 3)
            + ''.join(T(sx, 330 - gap / 2 - 24, '+', 't') + T(sx, 330 + gap / 2 + 44, '-', 't') for sx in xs))
put(SC, 'expl.5', title('Bigger or closer plates hold more')
    + pair(60, 140, 90, 2) + T(130, 480, 'small pair', 's') + pair(310, 190, 90, 4) + T(405, 480, 'bigger plates', 's') + pair(590, 140, 40, 4) + T(660, 480, 'closer plates', 's'))
put(SC, 'expl.12', title('A thundercloud stores charge')
    + ground(480, '#7a9a5a') + ''.join(T(150 + k * 70, 515, '+', 't') for k in range(8))
    + sc(path('M120,160 Q130,90 220,100 Q270,50 350,90 Q430,40 500,100 Q600,80 650,150 Q700,200 620,230 L160,230 Q80,220 120,160Z', '#6b7280')
         + ''.join(T(170 + k * 55, 262, '-', 't') for k in range(9)) + wl([(380, 232), (350, 290), (400, 310), (340, 380), (380, 390), (330, 443)], '#ffd84a', 8), 0, 35)
    + T(560, 370, 'air: an insulator', 's') + T(400, 570, 'until one stroke jumps the gap', 's'))

# ---------- energy ----------
HM = 'sci.energy.heat-moves.L5'
def therm(x, y, h, lvl, lab=''):
    return rect(x - 10, y, 20, h, '#fff', 10) + circ(x, y + h + 8, 17, RED) + rect(x - 5, y + h * (1 - lvl), 10, h * lvl + 4, RED, 3) + (T(x, y - 12, lab, 's') if lab else '')
def bowl(x, y, w, water):
    return (path(f'M{x-w},{y} Q{x},{y+w*1.1} {x+w},{y}Z', '#e8e8f0') + (path(f'M{x-w+10},{y+14} Q{x},{y+w} {x+w-10},{y+14}Z', '#8fcdf0') if water else ''))
def cube(x, y, s): return rect(x - s / 2, y - s / 2, s, s, '#dff3ff', s / 6)
put(HM, 'expl.5', title('Same temperature, different pull')
    + bowl(200, 330, 130, False) + cube(200, 318, 74) + therm(80, 160, 130, .5, '28') + T(200, 450, 'air at 28 degrees', 's')
    + bowl(600, 330, 130, True) + cube(600, 330, 24) + therm(720, 160, 130, .5, '28') + T(600, 450, 'water at 28 degrees', 's')
    + T(200, 500, 'big cube, slow melt', 's') + T(600, 500, 'small cube, quick melt', 's') + T(400, 570, 'water gives heat to ice much faster', 't'))
bands = ('#8f4ad9', '#4a6fd9', '#4ab5d9', '#5fae4a', '#f2d23a', '#f28c28', '#e8402b')
put(HM, 'expl.6', title('Heat hides beyond the red')
    + poly([(60, 250), (160, 190), (160, 310)], '#dff3ff') + thin(10, 250, 110, 250, '#ffffff', 10) + thin(10, 250, 110, 250, '#f2a516', 4)
    + ''.join(thin(160, 250, 300 + k * 50, 400, c, 10) for k, c in enumerate(bands))
    + ''.join(rect(300 + k * 50 - 25, 400, 50, 40, c, 0) for k, c in enumerate(bands)) + rect(625, 400, 110, 40, '#3a3a48', 0)
    + ''.join(therm(300 + k * 50, 410 - 90, 90, [.2, .22, .24, .27, .32, .4, .5][k]) for k in range(7)) + therm(680, 320, 90, .85)
    + T(325, 490, 'violet', 's') + T(625, 490, 'red', 's') + T(680, 520, 'beyond red,', 's') + T(680, 546, 'in the dark', 's'))
def star(x, y, r, col): return poly([(x + (r if k % 2 == 0 else r * .5) * math.sin(math.radians(k * 36)), y - (r if k % 2 == 0 else r * .5) * math.cos(math.radians(k * 36))) for k in range(10)], col)
iron = (('#8f8f98', 'room'), ('#a5342a', 'about 700 C'), ('#f28c28', 'about 1000 C'), ('#fff3d0', 'about 1300 C'))
put(HM, 'expl.8', title('Colour tells temperature')
    + ''.join(rect(40 + k * 190, 400, 160, 50, c, 10) + T(120 + k * 190, 490, t, 's') for k, (c, t) in enumerate(iron))
    + star(200, 190, 60, '#e8402b') + T(200, 270, 'cooler star', 's') + star(400, 190, 60, '#ffe9a0') + T(400, 270, 'like the Sun', 's') + star(600, 190, 60, '#a8c8ff') + T(600, 270, 'hotter star', 's')
    + T(400, 560, 'redder is cooler, whiter is hotter, bluer is hottest', 's'))
LW = 'sci.energy.laws-of-energy.L5'
def wavy(x1, y1, x2, y2, col=RED, w=4):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; n = int(L // 6)
    pts = [(x1 + ux * i * 6 - uy * 7 * math.sin(i / 2.2), y1 + uy * i * 6 + ux * 7 * math.sin(i / 2.2)) for i in range(n)]
    return wl(pts, col, w) + fat(pts[-1][0], pts[-1][1], x2, y2, col, 2)
put(LW, 'expl.14', title('A neem tree takes sunlight, gives out heat')
    + tree(400, 330, 3, '#3f8f3a') + fat(60, 100, 300, 230, '#f2a516', 26) + T(130, 90, 'sunlight in', 's')
    + wavy(560, 300, 700, 200) + wavy(590, 350, 730, 280) + wavy(540, 250, 640, 140) + T(670, 130, 'heat and vapour out', 's'))
def earth_big(): return circ(400, 330, 90, '#4aa3df') + el(370, 310, 34, 24, GREEN, -20) + el(430, 360, 26, 18, GREEN, 30)
def heat_out(x, n=6):
    return ''.join(fat(x, 330 + (k - (n - 1) / 2) * 30, x + 130, 330 + (k - (n - 1) / 2) * 55, RED, 4) for k in range(n))
put(LW, 'expl.15', title('Earth: in equals out') + earth_big() + fat(60, 330, 300, 330, '#f2a516', 56)
    + heat_out(500) + T(180, 280, 'sunlight in', 's') + T(620, 120, 'heat out', 's') + T(400, 540, 'one broad arrow in, many thin arrows out: the same total', 's'))
put(LW, 'expl.16', title('Earth keeps its balance') + sun(70, 330, 44) + earth_big()
    + ''.join(fat(130, 250 + k * 40, 290, 275 + k * 28, '#f2a516', 20) for k in range(3)) + heat_out(500, 8)
    + T(220, 200, 'few thick arrows in', 's') + T(620, 120, 'many thin arrows out', 's') + T(400, 540, 'on average, energy in equals energy out', 's'))
temps = ((100, 373, 'boiling water'), (25, 298, 'a room'), (0, 273, 'melting ice'), (-89, 184, 'Antarctica record'), (-273, 0, 'the very bottom'))
def ty(k): return 520 - k * 1.072
put(LW, 'expl.17', title('Celsius and kelvin side by side') + rect(385, 100, 30, 440, '#fff', 15)
    + ''.join(thin(375, ty(k), 425, ty(k), INK, 3) + T(365, ty(k) + 7, f'{c} C', 's', 'end') + T(435, ty(k) + 7, f'{k} K', 's', 'start') + T(610, ty(k) + 7, lab, 's', 'start') for c, k, lab in temps)
    + T(300, 90, 'Celsius', 't', 'end') + T(440, 90, 'kelvin', 't', 'start'))
heights = (210, 105, 52, 26, 13)
put(LW, 'expl.18', title('Half the way, then half again')
    + ''.join(rect(60 + k * 130, 500 - h, 130, h, '#c9ced8', 0) for k, h in enumerate(heights)) + rect(60, 500, 660, 40, '#8f8f98', 0)
    + T(390, 530, '0 kelvin', 't') + ''.join(dot(700 + (k * 7) % 20, 480 - (k * 5) % 14, 4, BLUE) for k in range(5))
    + T(400, 580, 'every step halves the distance, but the floor is never reached', 's'))

SS = 'sci.energy.sources-and-saving.L5'
def panel3(x, body, lab): return rect(x, 110, 240, 380, '#e3f1fa', 12) + body + T(x + 120, 530, lab, 's')
put(SS, 'expl.7', title('Three ways to make electricity')
    + panel3(30, poly([(60, 330), (240, 330), (260, 400), (40, 400)], '#2c4a8a') + ''.join(thin(60 + k * 45, 332, 52 + k * 55, 398, '#9fb8e8', 3) for k in range(4)) + thin(150, 400, 150, 440, INK, 8) + sun(120, 190, 34)
             + ''.join(fat(120 + k * 30, 235, 110 + k * 36, 318, '#f2a516', 8) for k in range(3)) + thin(150, 440, 150, 470, INK, 4) + thin(150, 470, 260, 470, INK, 4), 'solar panel')
    + panel3(280, thin(400, 340, 400, 450, INK, 12) + ''.join(el(400 + 60 * math.sin(math.radians(a)), 280 - 60 * math.cos(math.radians(a)), 14, 48, '#fff', a) for a in (0, 120, 240)) + circ(400, 280, 12, INK)
             + ''.join(fat(300, 240 + k * 50, 355, 240 + k * 50, '#8fcdf0', 8) for k in range(2)) + thin(400, 450, 400, 470, INK, 4) + thin(400, 470, 500, 470, INK, 4), 'wind turbine')
    + panel3(530, rect(630, 250, 40, 180, '#a8a8b2', 0) + rect(670, 270, 90, 160, '#8fcdf0', 0) + rect(545, 400, 85, 30, '#8fcdf0', 0)
             + fat(740, 395, 685, 395, '#3f7fb0', 8) + fat(625, 395, 560, 395, '#3f7fb0', 8) + circ(650, 395, 20, '#f2a516') + thin(650, 415, 650, 470, INK, 4) + thin(650, 470, 750, 470, INK, 4), 'dam and turbine'))
put(SS, 'expl.2', title('How coal is made')
    + rect(60, 120, 460, 70, '#7a9a5a', 0) + rect(60, 190, 460, 70, '#c9a06a', 0) + rect(60, 260, 460, 70, '#8a8a92', 0) + rect(60, 330, 460, 55, '#23232b', 0)
    + rect(60, 385, 460, 100, '#5a8f3a', 0) + ''.join(tree(100 + k * 85, 450, .35, '#3f8f3a') for k in range(5)) + rect(60, 460, 460, 25, '#6a8fb0', 0)
    + sc(rect(-30, -50, 60, 50, '#8a6a42', 4) + poly([(-40, -50), (0, -85), (40, -50)], '#a5342a'), 150, 120) + thin(220, 75, 220, 120, INK, 4)
    + T(540, 160, 'ground and mine', 's', 'start') + T(540, 225, 'mud and sand', 's', 'start') + T(540, 295, 'rock', 's', 'start') + T(540, 365, 'coal seam', 's', 'start') + T(540, 440, 'ancient swamp forest', 's', 'start'))

SD = 'sci.energy.stored-energy.L5'
put(SD, 'expl.12', title('A pinch of sugar outweighs a tank of water')
    + thin(400, 250, 400, 440, INK, 10) + poly([(340, 480), (460, 480), (400, 430)], '#8f8f98')
    + thin(180, 330, 620, 270, INK, 10)
    + thin(180, 330, 130, 400, INK, 3) + thin(180, 330, 250, 400, INK, 3) + path('M120,400 L260,400 Q190,440 120,400Z', '#c9ced8') + path('M170,400 Q190,370 210,400Z', '#fff')
    + thin(620, 270, 560, 360, INK, 3) + thin(620, 270, 690, 360, INK, 3) + path('M540,360 L710,360 Q620,400 540,360Z', '#c9ced8')
    + path('M555,358 L580,332 L660,332 L690,358Z', '#7a9a5a') + rect(580, 270, 80, 62, '#8fcdf0', 8) + T(620, 308, 'water', 's')
    + T(190, 480, 'sugar', 's') + T(400, 570, 'a pinch of sugar vs a tank of water on a hill', 's'))
def mini(x, y, body, lab): return rect(x, y, 330, 210, '#eef6fb', 12) + body + T(x + 165, y + 226, lab, 's')
put(SD, 'expl.14', title('Four ways to rest')
    + mini(40, 90, path('M70,150 Q205,330 340,150', '#e8e8f0') + circ(205, 258, 18, RED), 'stable: rolls back')
    + mini(430, 90, poly([(595, 290), (577, 170), (613, 170)], '#f2c14e') + circ(595, 160, 4, INK), 'unstable: falls at a touch')
    + mini(40, 360, rect(70, 470, 270, 20, '#c9a06a', 2) + circ(205, 450, 18, RED), 'neutral: stays anywhere')
    + mini(430, 360, path('M440,450 L520,450 Q540,474 560,450 L600,450 L700,530 L760,530 L760,570 L440,570Z', '#8f8f98') + circ(540, 440, 16, RED), 'stuck for now'))
put(SD, 'expl.19', title('ATP: the cell\'s rechargeable battery')
    + el(100, 300, 44, 36, '#9fd0f0') + T(100, 308, 'A', 't')
    + ''.join(circ(190 + k * 50, 300, 22, '#f2a516') + T(190 + k * 50, 308, 'P', 's') for k in range(3)) + T(150, 380, 'ATP', 't')
    + fat(350, 300, 430, 300, INK, 6)
    + el(500, 300, 44, 36, '#9fd0f0') + T(500, 308, 'A', 't') + ''.join(circ(590 + k * 50, 300, 22, '#f2a516') + T(590 + k * 50, 308, 'P', 's') for k in range(2))
    + star(700, 200, 36, '#ffd84a') + circ(700, 200, 22, '#f2a516') + T(700, 208, 'P', 's') + T(700, 140, 'energy released', 's') + T(570, 380, 'ADP', 't')
    + path('M600,440 Q400,520 200,440', 'none', 4).replace('class="o"', 'class="o" marker-end="url(#a)"') + T(400, 540, 'recharge', 't'))
TR = 'sci.energy.transfers.L5'
put(TR, 'expl.12', title('Energy leaves at every step') + pyramid(('grass: 10,000 J', 'deer: 1,000 J', 'tiger: 100 J'))
    + wavy(660, 430, 740, 380) + wavy(590, 320, 700, 270) + wavy(520, 220, 650, 170) + T(725, 470, 'heat', 's') + T(400, 540, 'most energy leaves as heat', 's'))
PL = 'sci.environment.pollution.L5'
def fish_(x, y, s=1, col='#e0a64a', d=1, rot=0):
    return g(poly([(-30 * d, 0), (-52 * d, -16), (-52 * d, 16)], col) + el(0, 0, 32, 18, col) + dot(14 * d, -5, 3), x, y, s, rot)
def pond(x, clean):
    b = f'<ellipse class="o" cx="{x}" cy="380" rx="170" ry="120" fill="{"#8fcdf0" if clean else "#8a9a6a"}"/>'
    if clean:
        b += ''.join(el(x - 90 + k * 60, 330 + (k % 2) * 40, 26, 10, '#5fae4a', k * 15) for k in range(4)) + fish_(x - 40, 400, 1) + fish_(x + 50, 440, .9, '#f08a4a', -1)
    else:
        b += poly([(x - 60, 440), (x - 20, 330), (x + 30, 350), (x + 70, 440)], '#7a6a5a') + circ(x - 20, 380, 14, '#e8e8f0') + circ(x + 20, 400, 12, '#4aa3df') + rect(x - 10, 360, 24, 34, '#c9ced8', 4)
        b += fish_(x + 90, 345, .9, '#b09060', 1, -75) + fish_(x - 100, 350, .9, '#b09060', -1, 75)
        b += ''.join(circ(x + 105 + k * 8, 320 - k * 14, 4, '#fff') for k in range(2))
    return b
put(PL, 'expl.0', title('Two ponds') + pond(210, True) + pond(590, False) + T(210, 540, 'clean: fish swim freely', 's') + T(590, 540, 'waste: fish gasp at the surface', 's'))
put(PL, 'expl.8', title('Too many nutrients: a lake chokes')
    + rect(100, 110, 600, 420, '#6aa3c8', 10) + rect(100, 110, 600, 70, '#5fae4a', 10) + rect(100, 180, 600, 160, '#3f6e96', 0) + rect(100, 340, 600, 190, '#2a3f5a', 10)
    + ''.join(wl([(130 + k * 70, 520), (125 + k * 70, 490), (140 + k * 70, 470)], '#8a6a42', 5) for k in range(8))
    + ''.join(f'<ellipse cx="{150 + k * 58}" cy="{135 + (k % 2) * 14}" rx="22" ry="9" fill="#8fd35a"/>' for k in range(10)) + fish_(400, 203, 1, '#e0a64a')
    + T(400, 150, 'thick green layer of algae', 's') + T(400, 280, 'dim water: little light, little oxygen', 's') + T(400, 450, 'dead plants rot', 's') + T(400, 570, 'rotting uses up the oxygen', 's'))
FO = 'sci.evolution.fossils-and-extinction.L5'
dips = ((445, .55), (372, .6), (252, .3), (201, .55), (66, .85))
def div(t): return .15 + .85 * (540 - t) / 540 * 0.75 + (.1 if t < 250 else 0)
pts = [(100 + (540 - t) / 540 * 620, 470 - 300 * (div(t) - sum(d * math.exp(-((t - dt) / 9) ** 2) for dt, d in dips if abs(t - dt) < 60 or True) * .6)) for t in range(540, -1, -4)]
put(FO, 'expl.1', title('Sea animals: rising, with five sharp falls') + axes(100, 120, 740, 470) + wl(pts, BLUE, 6)
    + ''.join(fat(100 + (540 - t) / 540 * 620, 150, 100 + (540 - t) / 540 * 620, 215, RED, 6) + T(100 + (540 - t) / 540 * 620, 245, str(t), 's') for t, _ in dips)
    + T(100, 500, '540', 's') + T(720, 500, 'now', 's') + T(400, 550, 'millions of years ago', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

"""Code-drawn diagrams for Science L5 units (seasons, rhythms, ecology, electricity, energy, environment, evolution, food).
python3 app/build/drawings_py/l45_h236.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, arrow, curve, INK
from l45_h4 import (CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, BROWN, rect, path, thin, dashed, T, title, ground, sc,
                    pol, arc, wl, sun, drop)

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def earth(x, y, r):
    return sc(circ(0, 0, r, '#4aa3df') + el(-r * .25, -r * .2, r * .38, r * .3, GREEN, -20) + el(r * .3, r * .35, r * .3, r * .22, GREEN, 30), x, y)
def axis(x, y, r, tilt, col=INK):
    a = math.radians(tilt); L = r + 26
    return thin(x - L * math.sin(a), y + L * math.cos(a), x + L * math.sin(a), y - L * math.cos(a), col, 4)
def fat(x1, y1, x2, y2, col, w=10):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.2; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a); nx, ny = -math.sin(a) * h * .7, math.cos(a) * h * .7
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
    + T(470, 130, 'turns once in 24 hours', 's', 'start') + T(400, 345, 'Sun', 's') + T(400, 560, 'once round the Sun: 1 year', 't'))
def beam(x, w, ang, gy, fill):
    a = math.radians(ang); dx, dy = math.sin(a), math.cos(a); px, py = dy, -dx; top = 190
    t = (gy - top) / dy
    p1 = (x, top); p2 = (x + w * px, top + w * py); p3 = (p2[0] + dx * (gy - p2[1]) / dy, gy); p4 = (x + dx * t, gy)
    return poly([p1, p2, p3, p4], fill), (min(p3[0], p4[0]), max(p3[0], p4[0]))
b1, s1 = beam(90, 90, 0, 470, '#ffe27a'); b2, s2 = beam(300, 90, 45, 470, '#ffeeb0')
put(SE, 'expl.2', title('The same sunlight, spread thin') + b1 + b2 + ground(470, '#b99262')
    + thin(s1[0], 470, s1[1], 470, '#ffd84a', 12) + thin(s2[0], 470, s2[1], 470, '#f6dc8a', 12)
    + T(150, 540, 'straight: small, bright patch', 's') + T(560, 540, 'slanted: long, pale patch', 's') + sun(135, 120, 30) + sun(282, 108, 30))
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
        (x0, y0), (x1, y1) = pol(400, 320, 240, a0), pol(400, 320, 240, a1)
        b += f'<path class="o" d="M400,320 L{x0:.0f},{y0:.0f} A240,240 0 0 1 {x1:.0f},{y1:.0f}Z" fill="{col}"/>'
    for k, (fn, lab, col) in enumerate(wedges):
        x, y = pol(400, 320, 140, k * 60); b += fn(round(x), round(y) - 8) + T(round(x), round(y) + 76 if k not in (3,) else round(y) + 76, lab, 's')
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
    + rect(600, 130, 26, 280, '#fff', 12) + circ(613, 430, 30, RED) + rect(607, 300, 14, 130, RED, 3) + T(613, 120, '35', 't') + T(613, 500, 'degrees C', 's')
    + el(715, 400, 70, 28, '#6fbf4a', -10) + bee(715, 372, 1.3) + T(715, 470, 'one bee alone', 's'))
def face(x, y, r):
    return circ(x - r * 1.0, y, r * .3, '#8a5a3a') + circ(x + r * 1.0, y, r * .3, '#8a5a3a') + circ(x, y, r, '#8a5a3a') + el(x, y + r * .25, r * .62, r * .55, '#f0c9a0') + dot(x - r * .25, y - r * .1, r * .09) + dot(x + r * .25, y - r * .1, r * .09)
rings = ((370, 240, '#cfe8f7', 'the whole Earth'), (300, 195, '#dff1d0', 'forest, stream and rain'), (230, 150, '#c3e3a8', 'a forest of many beings'), (160, 105, '#f6e3b0', 'a troop'))
put(LI, 'expl.0', ''.join(f'<ellipse class="o" cx="400" cy="330" rx="{rx}" ry="{ry}" fill="{f}"/>' + T(400, 330 - ry + 32, lab, 's') for rx, ry, f, lab in rings)
    + '<ellipse class="o" cx="400" cy="330" rx="90" ry="60" fill="#fff6e0"/>' + face(400, 330, 30) + T(400, 590, 'from one monkey to the whole Earth', 's'))
IN = 'sci.ecology.interdependence.L5'
put(IN, 'expl.8', title('Where on the line does a partnership sit?') + fat(400, 230, 100, 230, INK, 5) + fat(400, 230, 700, 230, INK, 5)
    + T(110, 190, 'mutualism', 't', 'start') + T(690, 190, 'parasitism', 't', 'end')
    + circ(300, 300, 34, '#6fbf4a') + ''.join(wl([(300 + 34 * math.cos(a), 300 + 34 * math.sin(a)), (300 + 58 * math.cos(a), 300 + 58 * math.sin(a) + 8)], '#c9a06a', 3) for a in (0.6, 1.5, 2.4, 3.3, 4.2)) + fat(350, 300, 520, 300, ORG, 8)
    + rect(560, 270, 90, 70, '#e8e0d0', 6) + T(605, 312, 'fertiliser', 's') + ground(450, '#8a6a42')
    + ''.join(circ(580 + k * 20, 380 + (k % 2) * 24, 5, '#f2a516') for k in range(4)) + T(400, 560, 'plenty of fertiliser: the partnership can slide towards parasitism', 's'))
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
    + thin(40, 330, 380, 330, INK, 8) + bird(210, 285) + thin(196, 355, 196, 400, GREY, 2) + thin(224, 355, 224, 400, GREY, 2) + thin(196, 395, 224, 395, INK, 3)
    + T(210, 430, 'both feet: same level', 's') + T(210, 460, 'no difference', 't')
    + rect(430, 250, 300, 90, '#c9ced8', 14) + rect(730, 275, 22, 40, '#c9ced8', 4)
    + ''.join(dot(445 + (k * 37) % 120 * 0.6 + (k % 4) * 8, 262 + (k * 23) % 60, 5, BLUE) for k in range(14)) + ''.join(dot(600 + k * 36, 270 + (k * 41) % 55, 5, BLUE) for k in range(4))
    + T(490, 240, 'crowded (-)', 's') + T(690, 240, 'thinned (+)', 's') + thin(445, 380, 730, 380, INK, 3) + T(590, 420, '1.5 volts between the ends', 't'))

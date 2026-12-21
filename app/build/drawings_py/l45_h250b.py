"""Code-drawn diagrams for explanation cards across many Science L4 units (batch h250).
python3 app/build/drawings_py/l45_h250b.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, arrow, curve, butterfly, INK
from l45_h4 import (CREAM, RED, BLUE, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, rect, path, thin, T, title,
                    ground, sc, wl, sine, sun, stars)

out = {}
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def note(x, y, s, a='middle'): return T(x, y, s, 's', a if a in ('start', 'end') else 'middle')
def fish(x, y, s=1, f='#6fb7e0', flip=1):
    b = el(0, 0, 60, 30, f) + poly([(-52, 0), (-90, -26), (-90, 26)], f) + poly([(-5, -28), (20, -50), (25, -26)], f) + dot(35, -6, 5)
    return g(b, x, y, s * flip if flip == 1 else s) if flip == 1 else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def bird(x, y, s=1, f='#e8743b', flip=1):
    b = el(0, 0, 50, 32, f) + circ(46, -26, 20, f) + poly([(64, -28), (88, -22), (64, -16)], '#f6c744') + dot(52, -30, 4) + poly([(-44, -4), (-95, -22), (-90, 14)], f) + line([(-8, 30), (-8, 60)]) + line([(12, 30), (12, 60)]) + el(-4, 4, 28, 14, '#fff6e0', -15)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def quad(x, y, s=1, f='#c98a4b', flip=1, head=44):
    b = ''.join(line([(lx, 20), (lx, 75)], 9) for lx in (-50, -30, 35, 55)) + el(0, 0, 75, 36, f) + circ(88, -22, head / 2 + 6, f) + dot(97, -28, 4) + line([(-72, -10), (-100, 20)], 7)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def person(x, y, s=1, col='#e8593b', skin='#c68a5e'):
    b = line([(-14, 40), (-18, 110)], 10) + line([(14, 40), (18, 110)], 10) + rect(-26, -40, 52, 90, col, 18) + circ(0, -62, 22, skin)
    return g(b, x, y, s)
def tree(x, y, s=1, f='#5fae4a'):
    return g(rect(-12, 0, 24, 90, BROWN, 4) + circ(0, -30, 60, f) + circ(-40, 0, 40, f) + circ(40, 0, 40, f), x, y, s)
def flower(x, y, s=1, petal=PINK, cen=YEL):
    b = line([(0, 0), (0, 110)], 6) + ''.join(el(34 * math.cos(math.radians(a)), 34 * math.sin(math.radians(a)), 20, 12, petal, a) for a in range(0, 360, 60)) + circ(0, 0, 14, cen)
    return g(b, x, y, s)
def bowl(x, y, w=110, f='#f6c744'):
    return f'<path class="o" d="M{x-w/2},{y} L{x+w/2},{y} Q{x+w/2-10},{y+w*.45} {x},{y+w*.45} Q{x-w/2+10},{y+w*.45} {x-w/2},{y}Z" fill="{f}"/>'

# ---- sci.animals.invertebrates.L4
U = 'sci.animals.invertebrates.L4'
COLS = ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#8b6ad6']
def scatter(cx, cy, r, n=18):
    return ''.join(circ(round(cx + r * math.sqrt((k + .5) / n) * math.cos(k * 2.4)), round(cy + r * math.sqrt((k + .5) / n) * math.sin(k * 2.4)), 9, COLS[k % 6]) for k in range(n))
put(U, 'expl.0', title('Dots spread out as time goes on') + note(190, 120, 'start') + scatter(190, 230, 40) + note(570, 120, 'later') + scatter(570, 260, 140, 30)
    + thin(190, 330, 230, 330, INK, 5) + note(210, 370, 'distance 1') + thin(570, 430, 710, 430, INK, 5) + note(640, 470, 'distance 4') + arrow(250, 230, 420, 230))

# ---- sci.animals.birds.L4
U = 'sci.animals.birds.L4'
def toes(cx, cy, angs, ln=55, w=9, col='#e8a23b'):
    return ''.join(f'<path d="M{cx},{cy} l{ln*math.sin(math.radians(a)):.0f},{ln*math.cos(math.radians(a)):.0f}" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round"/><path d="M{cx},{cy} l{ln*math.sin(math.radians(a)):.0f},{ln*math.cos(math.radians(a)):.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for a in angs)
def legfoot(cx, kind):
    b = rect(cx - 7, 130, 14, 130, '#e8a23b', 5)
    if kind == 'perch': b += toes(cx, 270, (-70, -35, 35), 45) + toes(cx, 270, (170,), 40) + rect(cx - 70, 292, 140, 18, BROWN, 8)
    if kind == 'climb': b += rect(cx - 55, 230, 110, 150, '#8c6a3f', 0) + toes(cx, 270, (-130, -150), 45) + toes(cx, 270, (130, 150), 45) + poly([(cx - 14, 285), (cx, 340), (cx + 14, 285)], '#4b3620')
    if kind == 'web': b += poly([(cx, 262), (cx - 60, 330), (cx, 345), (cx + 60, 330)], '#f6c744') + toes(cx, 262, (-30, 0, 30), 80, 8)
    if kind == 'wade': b += f'<ellipse class="o" cx="{cx}" cy="345" rx="62" ry="12" fill="#5fae4a"/>' + toes(cx, 270, (-60, -25, 5, 40), 74, 6)
    if kind == 'talon': b += toes(cx, 270, (-50, -15, 20), 50, 11) + ''.join(poly([(cx + dx - 6, 270 - dy), (cx + dx + 14, 270 - dy + 18), (cx + dx + 4, 270 - dy - 10)], INK) for dx, dy in ()) + ''.join(f'<circle cx="{cx + 46 * math.sin(math.radians(a)):.0f}" cy="{270 + 46 * math.cos(math.radians(a)) + 4:.0f}" r="7" fill="{INK}"/>' for a in (-50, -15, 20))
    return b
put(U, 'expl.2', title('Same bones, five tools') + ''.join(legfoot(80 + i * 160, k) + note(80 + i * 160, y, lab) for i, (k, lab, y) in enumerate((('perch', 'perching', 440), ('climb', 'climbing', 440), ('web', 'webbed', 440), ('wade', 'wading', 440), ('talon', 'talons', 440)))))
put(U, 'expl.8', title('Small, fuzzy, two legs') + ground(470, '#d9c98f') + g(el(0, 0, 90, 45, '#c8573b') + circ(105, -45, 30, '#c8573b') + poly([(128, -48), (170, -38), (128, -30)], '#e8a23b') + dot(112, -52, 4) + f'<path d="M-80,0 Q-200,10 -300,60" fill="none" stroke="#c8573b" stroke-width="26" stroke-linecap="round"/>' + ''.join(thin(-90 - k * 35, 6 + k * 5, -90 - k * 35, 28 + k * 5, INK, 6) for k in range(1, 5)) + line([(10, 40), (30, 110)], 12) + line([(-20, 40), (-30, 110)], 12), 330, 360, 1)
    + bird(650, 405, .75, '#b8763a') + note(650, 540, 'hen, for size') + note(330, 540, 'feathered dinosaur') )

# ---- sci.body.organs-inside.L4
U = 'sci.body.organs-inside.L4'
def heart(x, y, s=1, f='#e8593b'):
    return g(f'<path class="o" d="M0,40 C-70,-5 -40,-55 0,-20 C40,-55 70,-5 0,40Z" fill="{f}"/>', x, y, s)
beats_in = [90, 135, 178, 218, 256, 292]
beats_out = [340, 420, 505]
put(U, 'expl.8', title('Heartbeat speeds up when you breathe in') + note(400, 100, 'each tick is one heartbeat') + ''.join(thin(x, 140, x, 200, RED, 7) for x in beats_in + beats_out)
    + wl(sine(60, 400, 680, 70, 220, -math.pi / 2, 4), BLUE, 7) + note(170, 520, 'breathe in (rising)') + note(390, 520, 'breathe out') + note(610, 520, 'in again')
    + note(60, 590, 'ticks closer together = faster', 'start') + thin(282, 120, 282, 480, GREY, 2))
put(U, 'expl.10', title('Smaller animal, faster heart') + ''.join(circ(x, 300, 0, '#fff') for x in ()) + heart(150, 140, 1.1) + note(150, 215, '28 beats a minute')
    + heart(400, 140, .7) + note(400, 215, '500 a minute') + heart(650, 140, .35) + note(650, 215, '1,200 a minute')
    + quad(150, 400, 1.35, '#9aa0ac', 1, 44) + g(el(0, 0, 40, 24, '#a9794a') + circ(40, -14, 14, '#a9794a') + line([(-38, 0), (-80, 14)], 4) + line([(10, 24), (10, 50)], 5), 400, 430, 1.2) + g(bird(0, 0, .5, '#2faf8a'), 650, 430, 1) + note(150, 540, 'elephant') + note(400, 540, 'mouse') + note(650, 540, 'hummingbird'))
put('sci.energy.energy-around-us.L4', 'expl.4', title('Same energy, very different time') + rect(60, 150, 320, 330, '#fff', 14) + rect(420, 150, 320, 330, '#fff', 14)
    + circ(220, 250, 50, SKY) + ''.join(el(220 + 28 * math.cos(math.radians(a)), 250 + 28 * math.sin(math.radians(a)), 30, 11, '#4aa3df', a) for a in (0, 120, 240)) + rect(212, 300, 16, 60, GREY, 4)
    + note(220, 185, 'a fan') + rect(80, 390, 280, 26, '#f6c744', 6) + note(220, 445, '10 hours at low power')
    + rect(520, 220, 120, 80, '#c9ced8', 14) + path('M640,240 q40,0 40,30 q0,20 -40,20', 'none', 8) + path('M545,215 q10,-14 -4,-28 M585,215 q10,-14 -4,-28 M625,215 q10,-14 -4,-28', 'none', 4, '#7a7f93') + note(580, 175, 'a kettle')
    + rect(440, 390, 22, 26, '#e8593b', 4) + note(580, 445, '4 minutes at high power') + note(400, 540, 'both boxes hold the same energy', 's') + T(400, 280, '=', 't'))
# water particles
def boom(x, y, s=1, rot=0, f='#4aa3df'):
    return g(f'<path class="o" d="M-24,-6 Q0,26 24,-6 Q0,6 -24,-6Z" fill="{f}"/><circle cx="-24" cy="-6" r="7" fill="{f}" stroke="{INK}" stroke-width="3"/><circle cx="24" cy="-6" r="7" fill="{f}" stroke="{INK}" stroke-width="3"/>', x, y, s, rot)
put('sci.energy.heat.L4', 'expl.3', title('Particles of water: three ways to hold energy') + rect(60, 100, 440, 430, '#d6edf8', 20)
    + ''.join(boom(x, y, 1.1, r) for x, y, r in ((150, 190, 0), (270, 230, 40), (390, 190, 150), (180, 330, 200), (310, 360, 100), (420, 330, 20), (140, 450, 60), (290, 470, 170), (420, 450, 300)))
    + arrow(120, 160, 170, 160) + curve('M330,265 q30,-22 52,0') + curve('M380,170 q-20,-24 -46,-8').replace('stroke-width', 'stroke-width') + wl(sine(255, 520, 40, 6, 20, 0, 4), RED, 3)
    + note(100, 125, 'moving', 'start') + note(300, 300, 'spinning', 'start') + note(280, 500, 'wobbling', 'start')
    + rect(580, 160, 36, 280, '#fff', 18) + circ(598, 450, 34, RED) + rect(590, 280, 16, 170, RED, 2) + ''.join(thin(618, y, 640, y, INK, 3) for y in (200, 240, 280, 320, 360, 400)) + note(598, 130, 'hotter') + arrow(700, 400, 700, 200) + note(690, 480, 'more energy'))

# ---- sci.ecology.food-chains.L4
put('sci.ecology.food-chains.L4', 'expl.4', title('Where does the food energy go?') + rect(30, 90, 360, 440, '#fff', 14) + rect(410, 90, 360, 440, '#fff', 14)
    + bird(180, 300, .85, '#c9783b', 1) + bowl(110, 200, 100) + arrow(150, 200, 190, 230).replace('<line class="o"', '<line class="o" style="stroke-width:3"') + el(290, 460, 20, 28, '#fff1c9') + arrow(230, 360, 280, 430) + note(290, 505, 'a little goes to egg')
    + ''.join(wl(sine(320, 150 + k * 34, 50, 7, 25, 0, 4), RED, 5) for k in range(3)) + note(330, 125, 'most is heat', 'start') + note(210, 560, 'hen', 's')
    + fish(590, 330, 1.2) + bowl(530, 190, 100) + arrow(560, 215, 590, 280) + el(600, 460, 80, 44, '#6fb7e0') + arrow(600, 380, 600, 420) + note(600, 520, 'a lot goes to growth')
    + ''.join(wl(sine(700, 170 + k * 30, 40, 6, 20, 0, 4), RED, 3) for k in range(2)) + note(580, 560, 'fish', 's'))

# ---- tables, forces, waves
def tick(x, y): return path(f'M{x-14},{y} l10,12 l20,-26', 'none', 7, '#3a9b3a').replace('class="o"', 'class="o n"')
def cross(x, y): return thin(x - 12, y - 12, x + 12, y + 12, RED, 7) + thin(x + 12, y - 12, x - 12, y + 12, RED, 7)
cols = ['ate, ill', 'ate, well', 'did not eat, ill', 'did not eat, well']
put('sci.food.food-safety.L4', 'expl.8', title('Count all four boxes') + ''.join(rect(220 + i * 140, 90, 130, 80, '#fde3b4', 8) + T(285 + i * 140, 125, c.split(', ')[0], 's') + T(285 + i * 140, 152, c.split(', ')[1], 's') for i, c in enumerate(cols))
    + ''.join(rect(40, 180 + r * 95, 170, 85, '#e4f3d4', 8) + T(125, 232 + r * 95, f, 's') for r, f in enumerate(('chutney', 'curd rice', 'fried snack', 'sweet')))
    + ''.join(rect(220 + c * 140, 180 + r * 95, 130, 85, '#fff', 8) + (tick if v else lambda *a: '')(285 + c * 140, 225 + r * 95) for r, row in enumerate(((1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 0, 1), (0, 1, 1, 1))) for c, v in enumerate(row))
    + note(400, 585, 'a tick is a person counted: look at all the boxes, not one'))
# skydiver
def parachute(x, y, s=1):
    return g(f'<path class="o" d="M-90,0 Q0,-110 90,0 Q45,-14 0,0 Q-45,-14 -90,0Z" fill="#e8593b"/>' + thin(-90, 0, 0, 90, INK, 3) + thin(90, 0, 0, 90, INK, 3) + thin(0, 0, 0, 90, INK, 3), x, y, s)
def faller(x, y, spread=True, s=1):
    b = line([(0, 0), (-40, 30), (-55, 10)], 9) + line([(0, 0), (40, 30), (55, 10)], 9) + line([(0, 30), (-30, 65)], 9) + line([(0, 30), (30, 65)], 9) + rect(-14, -20, 28, 55, '#2a7fbf', 10) + circ(0, -34, 14, '#c68a5e')
    return g(b, x, y, s)
put('sci.forces.air-water-resistance.L4', 'expl.4', title('More air to push through, slower fall') + rect(30, 90, 340, 430, '#cfe9f7', 14) + rect(430, 90, 340, 430, '#cfe9f7', 14)
    + faller(200, 270, True, 1.5) + arrow(200, 400, 200, 480) + arrow(110, 340, 110, 250).replace('marker-end', 'marker-end') + arrow(290, 340, 290, 250) + note(200, 135, '200 km per hour') + note(200, 515, 'weight pulls down')
    + parachute(600, 250, 1.1) + person(600, 390, .6, '#2a7fbf') + arrow(660, 400, 660, 470) + ''.join(arrow(x, 300, x, 250) for x in (500, 700)) + note(600, 135, '20 km per hour') + note(600, 520, 'big air push up')
    + note(400, 575, 'more air pushing up means a slower fall', 's'))
def coin(x, y, c): return circ(x, y, 22, c)
# entropy film strip
frames = (((30, 130), 'far apart'), ((55, 105), 'closer'), ((68, 92), 'touch'), ((35, 125), 'apart'))
def strip(y, order):
    return ''.join(rect(40 + k * 180, y, 160, 90, '#fff', 8) + coin(40 + k * 180 + frames[i][0][0] + 0, y + 45, '#e8593b') + coin(40 + k * 180 + frames[i][0][1], y + 45, '#f6c744') for k, i in enumerate(order))
put('sci.order-chaos.entropy.L4', 'expl.1', title('Two carrom coins meet and part') + note(400, 110, 'film played forward') + strip(130, (0, 1, 2, 3)) + arrow(60, 255, 740, 255) + tick(400, 305) + note(400, 345, 'looks right', 's')
    + note(400, 385, 'film played backward') + strip(405, (3, 2, 1, 0)) + arrow(740, 530, 60, 530) + tick(400, 560) + note(560, 566, 'looks right too', 's'))

# ---- sound, symmetry, classification
U = 'sci.sound.doppler-and-shock.L4'
def rings(cx, cy, n, gap, col=BLUE, shift=0):
    return ''.join(f'<circle cx="{cx + shift * k:.0f}" cy="{cy}" r="{gap * k}" fill="none" stroke="{col}" stroke-width="4"/>' for k in range(1, n + 1))
put(U, 'expl.9', title('Waves meet a moving ear faster, then slower') + rect(0, 430, 800, 60, '#8f8f98', 0) + thin(0, 460, 800, 460, '#fff6e0', 4) + rect(250, 200, 14, 230, STEEL, 3) + circ(257, 200, 20, '#f6c744')
    + rings(257, 200, 5, 30, ORG) + g(rect(-70, -40, 140, 60, '#4aa3df', 8) + ''.join(rect(-55 + k * 40, -28, 28, 24, '#fff', 4) for k in range(3)) + circ(-40, 30, 10, GREY) + circ(40, 30, 10, GREY), 120, 400, 1)
    + arrow(40, 520, 190, 520) + note(115, 555, 'train coming') + g(person(0, 0, .6), 700, 375, 1) + note(700, 515, 'listener') + g(rect(-70, -40, 140, 60, '#e8a23b', 8) + circ(-40, 30, 10, GREY) + circ(40, 30, 10, GREY), 520, 400, 1)
    + arrow(430, 520, 580, 520) + note(505, 555, 'train going away') + note(560, 90, 'rings leave the bell evenly spaced'))
put(U, 'expl.13', title('A probe listens to moving blood') + rect(60, 330, 680, 200, '#f4b6c6', 40) + rect(60, 350, 680, 160, '#e8593b', 30)
    + ''.join(el(150 + 130 * k, 430 + (k % 2) * 30 - 15, 28, 14, '#b53a2a') for k in range(5)) + arrow(280, 470, 420, 470).replace('<line class="o"', '<line class="o" style="stroke:#fff6e0"') + note(400, 560, 'blood cells coming toward the probe')
    + g(rect(-24, -40, 48, 80, '#4aa3df', 10) + rect(-8, -90, 16, 50, INK, 4), 150, 200, 1, 40) + thin(180, 235, 260, 330, ORG, 5) + wl(sine(520, 200, 200, 14, 30, 0, 4), ORG, 5) + wl(sine(520, 260, 200, 14, 14, 0, 4), '#2a7fbf', 5)
    + note(150, 120, 'probe') + note(620, 170, 'waves sent') + note(620, 320, 'waves back: closer together'))
# symmetry pencil
def pencil(x, y, rot=0):
    return g(poly([(-14, -100), (14, -100), (14, 90), (0, 120), (-14, 90)], '#f6c744') + poly([(-6, 106), (6, 106), (0, 120)], INK) + rect(-14, -120, 28, 24, '#f4a6b8', 4), x, y, 1, rot)
put('sci.patterns-symmetry.symmetry-in-nature.L4', 'expl.5', title('Standing on its tip, then falling') + pencil(200, 240) + note(200, 420, 'from above: all ways equal') + ''.join(arrow(*[round(v) for v in (200 + 28 * math.cos(a), 505 + 28 * math.sin(a), 200 + 62 * math.cos(a), 505 + 62 * math.sin(a))]) for a in [k * math.pi / 4 for k in range(8)]) + circ(200, 505, 10, '#f6c744')
    + pencil(570, 300, 90) + arrow(660, 300, 740, 300) + note(590, 420, 'it falls, and now it points one way') + thin(400, 100, 400, 580, GREY, 2))

# ---- classification
U = 'sci.classification.sorting-living-things.L4'
def beetle(x, y, s=1): return g(el(0, 0, 18, 12, '#3a3f5a') + line([(-8, 12), (-12, 22)], 2) + line([(8, 12), (12, 22)], 2) + circ(18, 0, 6, '#3a3f5a'), x, y, s)
def snail(x, y, s=1): return g(el(0, 8, 24, 8, '#c9a56e') + circ(-4, -6, 14, '#e8a23b') + line([(20, 4), (28, -12)], 2), x, y, s)
def ant_s(x, y, s=1): return g(circ(-14, 0, 5, '#5a3a2a') + circ(0, 0, 4, '#5a3a2a') + circ(12, 0, 7, '#5a3a2a') + line([(-4, 3), (-8, 12)], 2) + line([(4, 3), (8, 12)], 2), x, y, s)
put(U, 'expl.1', title('Most animals have no backbone') + rect(40, 90, 450, 400, '#e4f3d4', 20) + ''.join((beetle, snail, ant_s)[(i + i // 6) % 3](85 + (i % 6) * 68, 150 + (i // 6) * 62, 1.3) for i in range(36))
    + rect(540, 250, 220, 160, '#fde3b4', 20) + fish(600, 300, .45) + quad(700, 320, .35, '#c98a4b', 1) + bird(620, 380, .3, '#444') + el(700, 385, 22, 8, '#7ab648') + note(265, 530, 'a big heap: animals without a backbone') + note(650, 450, 'a tiny heap: with a backbone') + note(650, 240, 'fish, frog, lizard, crow, cow', 's'))
put(U, 'expl.10', title('Six animals, six questions') + ''.join(
    g(body, 130 + (i % 3) * 270, 200 + (i // 3) * 230, 1.6) + T(130 + (i % 3) * 270, 275 + (i // 3) * 230, name, 's') + T(130 + (i % 3) * 270 + 62, 140 + (i // 3) * 230, '?', 't') for i, (body, name) in enumerate((
    (ant_s(0, 0, 2), 'ant'), (snail(0, 0, 2), 'snail'),
    (''.join(circ(-30 + k * 12, 0, 8, '#e8a2a2') for k in range(6)) + dot(-34, -2, 2), 'earthworm'),
    (el(0, -10, 30, 22, '#d9b4e8') + ''.join(line([(-20 + k * 10, 10), (-20 + k * 10 + 3, 40)], 3) for k in range(5)), 'jellyfish'),
    (poly([(0, -30), (8, -8), (30, -8), (12, 6), (20, 28), (0, 14), (-20, 28), (-12, 6), (-30, -8), (-8, -8)], '#e8743b'), 'starfish'),
    (el(0, 0, 22, 28, '#e8c84a') + el(-10, -14, 6, 10, '#e8c84a') + el(8, -20, 6, 10, '#e8c84a'), 'sponge')))))

# ---- plants
put('sci.plants.colours-of-fruit-and-flowers.L4', 'expl.11', title('Lantana: yellow centre, pink rim') + ''.join(g(''.join(el(14 * math.cos(math.radians(a)), 14 * math.sin(math.radians(a)), 9, 6, col, a) for a in range(0, 360, 90)) + circ(0, 0, 4, '#f6a21d'), 400 + r * math.cos(t) * 1.0, 300 + r * math.sin(t) * 0.9, 2.3)
    for r, t, col in [(0, 0, YEL)] + [(85, k * math.pi / 3, '#ffb347') for k in range(6)] + [(170, k * math.pi / 6 + .2, PINK) for k in range(12)])
    + butterfly(690, 150, .9) + thin(660, 175, 450, 280, INK, 4) + note(690, 90, 'a butterfly feeds')
    + note(60, 530, 'new flowers: yellow', 'start') + note(500, 530, 'older flowers: pink', 'start') + note(400, 570, 'colour tells insects where food is left'))

# ---- electricity, food, seeds
put('sci.electricity.electrical-safety.L4', 'expl.1', title('Touching one wire is safe; touching two is not') + rect(20, 90, 370, 430, '#cfe9f7', 14) + rect(410, 90, 370, 430, '#cfe9f7', 14)
    + thin(20, 250, 390, 250, INK, 7) + bird(180, 196, .9, '#7a4a2a') + tick(205, 430) + note(205, 330, 'both feet on one wire') + note(205, 365, 'no path through her body')
    + thin(410, 190, 780, 190, INK, 7) + thin(410, 350, 780, 350, INK, 7) + g(el(0, 0, 30, 52, '#4a3a4a') + circ(0, 44, 20, '#4a3a4a') + poly([(-30, -20), (-100, 70), (-40, 30)], '#6a5a6a') + poly([(30, -20), (80, 40), (36, 40)], '#6a5a6a') + line([(0, -52), (0, -88)], 5), 600, 280, 1)
    + poly([(490, 340), (500, 372), (512, 340)], YEL) + poly([(500, 330), (520, 352), (478, 352)], YEL) + cross(595, 400) + note(595, 450, 'a wing joins two wires') + note(595, 485, 'a spark: very dangerous'))
put('sci.food.food-safety.L4', 'expl.1', title('Looks fine, smells fine, may not be safe') + ''.join(circ(280 + 120 * math.cos(a) * 1.3, 290 + 100 * math.sin(a), 6, '#8bbf4a') for a in [k * .9 for k in range(7)]) + circ(280, 340, 135, '#fff') + circ(280, 340, 100, '#fde3b4') + circ(250, 330, 30, '#ffffff') + circ(310, 350, 24, '#e8a23b') + circ(290, 310, 18, '#7ab648')
    + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9bd36b" stroke="#3b7a2c" stroke-width="2" opacity=".85"/>' for x, y, r in ((150, 150, 12), (230, 120, 9), (330, 140, 14), (410, 190, 10), (130, 260, 8), (420, 300, 12), (190, 210, 7), (370, 220, 9)))
    + el(640, 330, 55, 80, '#f2c6a0') + poly([(595, 380), (570, 400), (600, 420)], '#f2c6a0') + T(640, 350, '?', 't') + note(640, 470, 'the nose cannot tell') + note(280, 520, 'tiny living microbes, too small to see'))
# ants carry castor seed
def castor(x, y, s=1):
    return g(el(0, 0, 40, 26, '#7a5a3a') + ''.join(el(-14 + k * 14, -6 + (k % 2) * 10, 6, 5, '#e6d0b0', 20 * k) for k in range(3)) + el(36, 0, 9, 11, '#fff6e0'), x, y, s)
def ant_big(x, y, s=1, flip=1):
    b = circ(-48, 0, 13, '#3a2a1a') + el(-10, 0, 20, 14, '#3a2a1a') + el(36, 0, 24, 18, '#3a2a1a') + ''.join(line([(-14 + k * 14, 8), (-26 + k * 18, 40)], 5) for k in range(3)) + ''.join(line([(-14 + k * 14, -8), (-24 + k * 18, -40)], 5) for k in range(3)) + line([(-58, -6), (-80, -26)], 4)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
put('sci.seeds-and-life-cycles.seed-dispersal.L4', 'expl.12', title('Ants carry the seed for its pale lump') + ground(430, '#c9a56e') + rect(590, 400, 130, 60, '#6b4a2a', 30) + el(655, 430, 30, 22, '#2a1a0a')
    + castor(330, 385, 1.7) + ant_big(180, 392, 1.1, 1) + ant_big(500, 392, 1.1, -1) + arrow(480, 300, 580, 330) + note(655, 500, 'nest hole') + note(330, 300, 'pale lump (food for ants)') + thin(385, 310, 395, 360, INK, 2))
# simple machines
def lever(): return poly([(-10, 0), (10, 0), (0, 40)], GREY) + g(rect(-80, -20, 160, 14, '#a9794a', 3), 0, 0, 1, -12) + circ(-72, -22, 12, RED) + circ(78, -4, 6, '#fff')
def pulleyw(): return rect(-40, -60, 80, 10, GREY, 2) + circ(0, -20, 26, '#c9ced8') + dot(0, -20, 4) + thin(-26, -20, -26, 50, INK, 4) + thin(26, -20, 26, 20, INK, 4) + rect(-40, 50, 28, 24, '#a9794a', 3)
def wheelaxle(): return circ(0, 0, 38, '#c9ced8') + circ(0, 0, 14, '#a9794a') + ''.join(thin(0, 0, 38 * math.cos(a), 38 * math.sin(a), INK, 3) for a in [k * math.pi / 3 for k in range(6)])
def ramp(): return poly([(-60, 40), (60, 40), (60, -30)], '#e6c98a') + circ(-20, 8, 12, '#a9794a')
def wedge(): return poly([(0, -50), (28, 40), (-28, 40)], '#c9ced8') + rect(-60, 40, 120, 14, '#a9794a', 3)
def screw(): return rect(-5, -50, 10, 100, '#c9ced8', 2) + ''.join(thin(-20, -40 + k * 18, 20, -30 + k * 18, INK, 5) for k in range(5)) + rect(-24, -58, 48, 12, '#c9ced8', 4)
mach = ((lever, 'lever'), (pulleyw, 'pulley'), (wheelaxle, 'wheel and axle'), (ramp, 'ramp'), (wedge, 'wedge'), (screw, 'screw'))
put('sci.forces.simple-machines.L4', 'expl.7', title('Six simple machines, two ideas') + rect(40, 80, 330, 480, '#fde3b4', 16) + rect(430, 80, 330, 480, '#d6edf8', 16) + note(205, 118, 'turning around a point') + note(595, 118, 'sloping surfaces')
    + ''.join(sc(f(), 205, 195 + i * 140, .78) + note(205, 268 + i * 140, n) for i, (f, n) in enumerate(mach[:3])) + ''.join(sc(f(), 595, 195 + i * 140, .78) + note(595, 268 + i * 140, n) for i, (f, n) in enumerate(mach[3:])))

# ---- motion, earth, space, ecology
put('sci.motion.momentum.L4', 'expl.15', title('The ball stops, but its push goes on') + rect(0, 300, 800, 180, '#d9c98f', 0) + thin(0, 300, 800, 300, INK, 4) + circ(250, 266, 34, '#e8593b') + arrow(180, 266, 110, 266) + note(200, 350, 'ball slows on the floor')
    + ''.join(arrow(430 + k * 90, 330, 430 + k * 90, 460) for k in range(4)) + '<circle cx="400" cy="1080" r="600" fill="#4aa3df" stroke="#1f2440" stroke-width="4"/>' + note(400, 540, 'the Earth takes the push') + note(400, 580, 'it spreads out and fades away'))
mtn = lambda k: (90 + k * 155, 190 - 100 * (1 - ((90 + k * 155 - 400) / 310) ** 2))
put('sci.motion.describing-motion.L4', 'expl.18', title('Where is it, and how fast?') + ''.join(g(poly([(-45, -4), (30, -4), (30, -12), (52, 0), (30, 12), (30, 4), (-45, 4)], '#a9794a'), mtn(k)[0], mtn(k)[1] + 30, 1, math.degrees(math.atan(200 * (mtn(k)[0] - 400) / 310 ** 2 * 100 / 100 * 1.0))) for k in (0, 1, 3, 4))
    + T(mtn(2)[0], mtn(2)[1] + 60, '?', 't') + note(400, 260, 'a sharp picture at each moment, but what happens between?') + thin(40, 300, 760, 300, GREY, 3)
    + ''.join(f'<circle cx="{400 + r * math.cos(a):.0f}" cy="{430 + r * math.sin(a):.0f}" r="{4 + k % 3}" fill="#8b6ad6" opacity=".45"/>' for k, (r, a) in enumerate((r, a) for r in (25, 50, 80, 105) for a in [j * .9 + r for j in range(8)])) + circ(400, 430, 14, '#8b6ad6') + note(400, 575, 'an atom: a fuzzy cloud, "where and how fast?"'))
put('sci.chemistry.electrochemistry.L4', 'expl.9', title('Iron: from hill to gate to Mars') + ground(450, '#d9c98f') + poly([(30, 450), (170, 210), (310, 450)], '#b5483a') + note(170, 500, 'iron ore hill')
    + ''.join(rect(380 + k * 38, 300, 20, 150, '#8c6a3f', 2) for k in range(3)) + thin(370, 340, 500, 340, '#8c6a3f', 8) + thin(370, 410, 500, 410, '#8c6a3f', 8) + ''.join(circ(392 + k * 38, 320 + (k * 31) % 90, 5, '#e8743b') for k in range(3)) + note(440, 500, 'rusty gate')
    + circ(650, 280, 100, '#d9603b') + circ(620, 250, 16, '#b5483a') + circ(690, 300, 22, '#b5483a') + circ(640, 330, 12, '#b5483a') + note(650, 415, 'Mars: red rust dust')
    + ''.join(thin(x1, y1, x2, y2, '#f28c28', 4) for x1, y1, x2, y2 in ((190, 330, 365, 350), (500, 350, 545, 310))))
def planet(cx, cy, r, f, extra=''): return circ(cx, cy, r, f) + extra
put('sci.chemistry.chemistry-of-earth-and-space.L4', 'expl.10', rect(0, 0, 800, 600, '#1f2440', 0) + T(400, 52, 'Four worlds with air or spray', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
    + stars(30) + planet(130, 290, 90, '#e8c84a', ''.join(wl(sine(70, 250 + k * 28, 120, 8, 40, k), '#fff6e0', 4) for k in range(3))) + planet(330, 290, 90, '#4aa3df', el(310, 260, 40, 24, '#7ab648') + el(360, 330, 30, 18, '#7ab648'))
    + planet(530, 290, 90, '#c8573b', circ(530, 290, 90, '#f2a06b').replace('fill="#f2a06b"', 'fill="#f2a06b" opacity=".35"')) + planet(700, 290, 70, '#e8f0f5') + ''.join(thin(700 + k * 8, 220, 690 + k * 18, 120, '#9fd6f2', 5) for k in (-2, -1, 0, 1, 2))
    + ''.join(T(x, 440, n, 's').replace('class="s"', 'class="s" fill="#fff6e0"') for x, n in ((130, 'Venus'), (330, 'Earth'), (530, 'Mars'), (700, 'Enceladus'))) + ''.join(T(x, 480, n, 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') for x, n in ((130, 'thick yellow clouds'), (330, 'blue sea'), (530, 'thin haze'), (700, 'icy jets'))))

# ---- ecology, energy, food, evolution
put('sci.energy.sources-and-saving.L4', 'expl.9', title('Hydro power: sun, rain, dam, turbine') + sun(90, 110, 30) + rect(0, 460, 300, 140, '#4aa3df', 0) + note(150, 540, 'sea') + note(215, 360, 'vapour rises', 'start') + ''.join(wl(sine(40 + k * 70, 190, 40, 8, 40, 0, 4), '#9fd6f2', 4) for k in range(3)) + arrow(150, 440, 200, 250).replace('class="o"', 'class="o"')
    + poly([(300, 460), (420, 220), (560, 200), (640, 300), (640, 460)], '#7ab648') + circ(330, 190, 50, '#dfe7ee') + circ(380, 170, 40, '#dfe7ee') + circ(300, 175, 36, '#dfe7ee') + ''.join(thin(310 + k * 22, 250, 300 + k * 22, 290, '#4aa3df', 4) for k in range(5)) + note(440, 120, 'rain falls on the hills')
    + rect(410, 230, 90, 80, '#4aa3df', 8) + poly([(500, 230), (520, 230), (520, 330), (500, 330)], '#9a9aa8') + note(455, 275, 'lake') + path('M505,300 L560,430', 'none', 14, '#c9ced8').replace('class="o"', 'class="o n"') + rect(540, 410, 70, 50, '#e8a23b', 6) + circ(575, 435, 14, '#c9ced8')
    + g(''.join(rect(k * 22, 0, 16, 20, '#a9794a', 2) for k in range(3)) + poly([(-6, 0), (28, -26), (62, 0)], '#c8573b'), 660, 420, 1) + note(690, 500, 'village') + note(575, 500, 'turbine house') + note(520, 395, 'steep pipe', 'start'))
def tallies(n):
    b = ''
    for gi in range((n + 4) // 5):
        m = min(5, n - gi * 5); x0 = 345 + gi * 45
        b += ''.join(thin(x0 + k * 8, 540, x0 + k * 8, 574, INK, 4) for k in range(min(m, 4)))
        if m == 5: b += thin(x0 - 6, 570, x0 + 32, 544, INK, 4)
    return b
put('sci.ecology.populations.L4', 'expl.0', title('Count every crow: 14') + rect(0, 380, 800, 120, '#8f8f98', 0) + thin(0, 440, 800, 440, '#fff6e0', 5) + ''.join(rect(x, 140, 110, 240, c, 4) for x, c in ((20, '#e8c8a0'), (160, '#f4a6b8'), (560, '#bfe3f5'), (690, '#e8c8a0'))) + rect(320, 190, 200, 190, '#d9c98f', 4)
    + ''.join(f'<circle cx="{x}" cy="{y}" r="36" fill="none" stroke="#e8593b" stroke-width="4"/>' + g(el(0, 0, 20, 12, '#2a2a3a') + circ(18, -9, 8, '#2a2a3a') + poly([(25, -9), (36, -6), (25, -3)], INK), x, y, 1) for x, y in ((70, 120), (210, 100), (350, 150), (460, 110), (600, 120), (730, 150), (130, 270), (290, 310), (440, 270), (610, 300), (60, 420), (240, 460), (520, 480), (730, 440)))
    + rect(320, 530, 170, 50, '#fff', 8) + tallies(14) + note(400, 522, 'tally: each crow counted once'))
put('sci.ecology.interdependence.L4', 'expl.0', title('One tree, many ways to help others') + tree(400, 300, 1.7) + ''.join(arrow(*a) for a in ((340, 250, 150, 170), (450, 230, 640, 150), (480, 330, 650, 330), (330, 360, 150, 380), (400, 440, 400, 500), (360, 190, 300, 110)))
    + bird(110, 190, .45, '#e8743b') + note(130, 120, 'food: fruit') + g(el(0, 0, 18, 10, '#f6c744') + el(-10, -12, 14, 8, '#fff', 20) + el(10, -12, 14, 8, '#fff', -20), 690, 150, 1.2) + note(690, 100, 'pollen and nectar') + g(el(0, 0, 22, 14, '#a9794a') + circ(22, -8, 8, '#a9794a') + line([(-22, 0), (-44, -18)], 5), 690, 330, 1) + note(690, 380, 'shelter: a home')
    + g(person(0, 0, .5), 110, 420, 1) + note(110, 500, 'shade for people') + ''.join(el(380 + k * 20, 540, 7, 5, '#7a5a3a') for k in range(3)) + note(400, 580, 'seeds sprout where fruit drops') + note(320, 100, 'air: oxygen', 'start'))

# ---- plants and evolution
def sunbird(x, y, s=1): return g(el(0, 0, 30, 14, '#2a8f6a') + circ(28, -8, 11, '#2a8f6a') + path('M38,-8 Q58,-4 64,10', 'none', 4).replace('class="o"', 'class="o n"') + poly([(-28, 0), (-70, -10), (-64, 10)], '#2a8f6a'), x, y, s)
def moth(x, y, s=1): return g(poly([(0, 0), (-40, -26), (-34, 20)], '#d9cbb0') + poly([(0, 0), (40, -26), (34, 20)], '#d9cbb0') + el(0, 0, 8, 22, '#8b7a5a') + line([(0, -20), (-10, -36)], 3) + line([(0, -20), (10, -36)], 3), x, y, s)
def moon(x, y, r=34): return circ(x, y, r, '#fff6c8') + circ(x + 14, y - 6, r * .85, '#1f2440')
put('sci.plants.colours-of-fruit-and-flowers.L4', 'expl.10', title('Red for the day shift, white for the night shift') + rect(20, 90, 370, 440, '#cfe9f7', 14) + rect(410, 90, 370, 440, '#1f2440', 14)
    + g(''.join(el(34 * math.cos(math.radians(a)), 34 * math.sin(math.radians(a)), 26, 16, '#d9202a', a) for a in range(0, 360, 72)) + circ(0, 0, 12, '#f6c744'), 210, 380, 1.6) + line([(210, 440), (210, 520)], 8) + sunbird(160, 230, 1.5) + sun(320, 170, 28) + note(205, 140, 'by day: red silk cotton')
    + g(''.join(el(30 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a)), 24, 14, '#fffdf5', a) for a in range(0, 360, 60)) + circ(0, 0, 10, '#f6c744'), 600, 380, 1.6) + moth(560, 230, 1.6) + moon(735, 230, 28) + T(600, 140, 'by night: white flower', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"') + stars(10))
put('sci.plants.colours-of-fruit-and-flowers.L4', 'expl.14', title('Two fruits, two kinds of eaters') + rect(20, 90, 370, 440, '#cfe9f7', 14) + rect(410, 90, 370, 440, '#1f2440', 14)
    + g(circ(0, 0, 100, '#5fae4a') + ''.join(circ(-50 + k * 50, 20 + (k % 2) * 20, 14, '#e8593b') for k in range(3)), 200, 400, 1) + g(el(0, 0, 28, 16, '#8b5a3b') + circ(26, -8, 11, '#8b5a3b') + poly([(-26, 0), (-64, 4), (-30, 12)], '#8b5a3b'), 140, 220, 1.4) + note(205, 140, 'by day: a bulbul, red berries')
    + circ(600, 420, 70, '#7b9a5a') + ''.join(wl(sine(520 + k * 40, 460 - 0, 60, 6, 30, k), '#cfe8a8', 3).replace('460', '300') for k in range(0)) + ''.join(wl([(560 + k * 40 + 5 * math.sin(j / 5), 350 - j) for j in range(0, 70, 4)], '#cfe8a8', 3) for k in range(3))
    + g(el(0, 0, 24, 36, '#5a4a5a') + circ(0, 40, 16, '#5a4a5a') + poly([(-24, -10), (-90, 40), (-36, 20)], '#6a5a6a') + poly([(24, -10), (90, 40), (36, 20)], '#6a5a6a') + line([(0, -36), (0, -64)], 5), 600, 210, 1.3) + stars(10) + T(600, 140, 'by night: a fruit bat, scent', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

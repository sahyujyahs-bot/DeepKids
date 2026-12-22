"""Code-drawn set-up and 'spot it' pictures (batch h533): single objects, simple tools and set-ups, plans.
python3 app/build/drawings_py/map_h533.py <out dir>   writes <unit id>__<key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

ORG, YEL, RED, BLUE, GRN = '#f28c28', '#f6c744', '#e8593b', '#4aa3df', '#8fcf6a'
W, CREAM, WOOD, DWOOD, STEEL, SOIL, SKY, WATER = '#ffffff', '#fff6e0', '#d9a867', '#a0693a', '#c9d2da', '#7a5236', '#bfe3f5', '#8fd0f0'
out = {}
def fix(s):
    i = s.find(' stroke="'); j = s.find(' stroke="', i + 1)
    return s if j < 0 else s[:i] + s[i:].replace(s[i:s.find('"', i + 10) + 1], '', 1)
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def rect(x, y, w, h, fill, rx=0, sw=4, extra=''): return fix(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>')
def circ(x, y, r, fill, sw=4, extra=''): return fix(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>')
def ell(x, y, rx, ry, fill, sw=4, extra=''): return fix(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>')
def poly(ps, fill, sw=4, extra=''): return fix(f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>')
def path(d, fill='none', sw=4, col=INK, extra=''): return fix(f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def line(ps, sw=4, col=INK, dash=None): return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arrow(ps, col=INK, w=5, dash=None):
    (x0, y0), (x1, y1) = ps[-2], ps[-1]; a = math.atan2(y1 - y0, x1 - x0); L = 12 + w * 2
    head = [(x1, y1), (x1 - L * math.cos(a - .45), y1 - L * math.sin(a - .45)), (x1 - L * math.cos(a + .45), y1 - L * math.sin(a + .45))]
    return line(ps[:-1] + [(x1 - L * .6 * math.cos(a), y1 - L * .6 * math.sin(a))], w, col, dash) + f'<polygon points="{pts(head)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def title(s): return T(400, 40, s, 't')
def star(x, y, r, fill=YEL, sw=3):
    ps = [(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return poly(ps, fill, sw)
def table(y=470): return rect(0, y, 800, 600 - y, '#e8c58f', 0, 4)
def label(x, y, s, w=None): return T(x, y, s, 's')

# ---- coir rope, boat, post
U = 'sci.materials.testing-materials.L2'
b = rect(0, 380, 800, 220, WATER, 0, 0) + path('M0,380 C100,365 200,395 300,380 S500,365 600,380 S720,392 800,380', 'none', 4)
b += rect(610, 220, 36, 200, DWOOD, 6) + rect(600, 205, 56, 22, '#b9854a', 6) + path('M620,250 L636,250 M620,290 L636,290 M620,330 L636,330', 'none', 3, '#7a4f26')
b += poly([(120, 330), (440, 330), (400, 400), (170, 400)], '#e8593b', 5) + rect(130, 312, 300, 20, '#f6c744', 5, 4) + path('M0,380 C100,365 200,395 300,380 S500,365 600,380 S720,392 800,380 L800,600 L0,600Z', WATER, 4, INK, 'fill-opacity=".55"')
b += path('M428,318 C500,290 530,340 590,300 C600,290 630,250 628,232', 'none', 16, INK) + path('M428,318 C500,290 530,340 590,300 C600,290 630,250 628,232', 'none', 10, '#c19a5b')
for t in range(0, 20): 
    x = 440 + t * 8.5; b += path(f'M{x},{308 + (t % 3)} l6,-10', 'none', 3, '#8a6a36')
b += ''.join(path(f'M{610 + k * 0},{244 + k * 14} q10,-8 38,-10', 'none', 11, INK) + path(f'M{610},{244 + k * 14} q10,-8 38,-10', 'none', 6, '#c19a5b') for k in range(3))
b += T(400, 510, 'A thick brown coir rope holds the boat', 's') + T(400, 545, 'coir: fibre from the husk of the coconut', 's')
put(U, 'spot.3', b + title('Rope, boat and post'))

# ---- twenty cards, situation side up
U = 'sci.microorganisms.microbes-everywhere.L5'
b = rect(30, 80, 740, 440, '#e8c58f', 14)
rn = random.Random(4)
cols = [W, '#fdf0c8', '#e9f5ff']
for i in range(20):
    c, r = i % 5, i // 5
    x, y = 70 + c * 140 + rn.randint(-8, 8), 105 + r * 105 + rn.randint(-6, 6)
    rot = rn.randint(-9, 9)
    b += f'<g transform="rotate({rot} {x + 55} {y + 38})">' + rect(x, y, 110, 78, rn.choice(cols), 6, 3.5) + ''.join(line([(x + 14, y + 20 + k * 16), (x + 96 - rn.randint(0, 30), y + 20 + k * 16)], 4, '#9aa3b8') for k in range(3)) + '</g>'
b += T(400, 560, '20 cards, spread out, situation side up', 's')
put(U, 'setup.g2.0', b + title('The card table'))

# ---- egg on towel with ruler
U = 'sci.mind.brain-and-nerves.L5'
b = rect(120, 150, 560, 280, '#6fa8dc', 18)
for k in range(1, 6): b += line([(120 + k * 93, 154), (120 + k * 93, 426)], 3, '#4f86bd')
b += path('M120,290 L680,290', 'none', 4, '#4f86bd') + rect(120, 150, 560, 280, 'none', 18)
b += ell(400, 255, 54, 70, '#fdf1dc', 5, '')
b += rect(190, 450, 420, 54, '#f6c744', 6)
for k in range(0, 21):
    x = 200 + k * 20; h = 28 if k % 5 == 0 else 16 if k % 1 == 0 else 10
    b += line([(x, 450), (x, 450 + (28 if k % 5 == 0 else 15))], 3)
for k in range(0, 5): b += T(200 + k * 100, 540, str(k * 5), 's')
b += T(400, 580, 'One cooked egg on a folded towel, ruler beside', 's')
put(U, 'setup.ch1.0', b + title('Egg, towel and ruler'))

# ---- three sheets with changed details
U = 'sci.mind.thinking-and-memory.L5'
def sheet(x, v):
    s = rect(x, 120, 220, 300, W, 6)
    s += circ(x + 170, 170, 20, YEL, 3)
    s += rect(x + 60, 300, 100, 80, '#e8a07a', 4) + poly([(x + 50, 300), (x + 110, 250), (x + 170, 300)], '#c0553b', 4)
    s += rect(x + (88 if v != 1 else 88), 335, 28, 45, '#7a4f26' if v != 1 else '#4aa3df', 3)
    if v != 2: s += rect(x + 15, 290, 12, 90, DWOOD, 3) + circ(x + 21, 275, 24, GRN, 3)
    return s
b = sheet(40, 0) + sheet(290, 1) + sheet(540, 2)
b += circ(290 + 102, 358, 36, 'none', 5, f'stroke="{RED}"') + circ(540 + 36, 330, 34, 'none', 5, f'stroke="{RED}" stroke-dasharray="9 7"')
b += T(150, 465, 'Sheet 1') + T(400, 465, 'Sheet 2') + T(650, 465, 'Sheet 3') + T(400, 520, 'Red circles: what changed', 's')
put(U, 'setup.a2.2', b + title('Spot what changed'))

# ---- momentum: bouncing ball and mud
U = 'sci.motion.momentum.L4'
b = rect(0, 440, 800, 160, '#b9854a', 0, 0) + line([(0, 440), (800, 440)], 5)
b += path('M70,440 C100,250 150,150 200,130', 'none', 4, INK, 'stroke-dasharray="10 9"') + path('M200,130 C240,160 270,330 290,440', 'none', 4, INK, 'stroke-dasharray="10 9"') + path('M290,440 C305,360 320,320 340,300', 'none', 4, INK, 'stroke-dasharray="10 9"')
b += circ(200, 112, 36, RED, 5) + path('M172,100 q28,-22 56,0', 'none', 3, W)
b += path('M520,440 C520,395 560,380 600,385 C650,380 690,400 690,440Z', '#5b3f2a', 5) + path('M500,440 L520,432 M700,440 L685,430 M610,440 L620,455', 'none', 4)
b += arrow([(600, 150), (600, 320)], INK, 5) + circ(600, 110, 32, '#6b4a30', 5, '') + T(600, 70, 'mud ball', 's')
b += T(200, 500, 'Ball: bounces back', 's') + T(600, 500, 'Mud: stays flat', 's')
b += T(400, 560, 'both hit the same ground', 's')
put(U, 'spot.2', b + title('Bounce or stay'))

# ---- tray pulled, marble stays
U = 'sci.motion.newtons-laws.L5'
b = rect(60, 380, 680, 40, '#b9854a', 6) + rect(90, 420, 30, 130, '#a0693a', 4) + rect(680, 420, 30, 130, '#a0693a', 4)
b += f'<rect x="190" y="340" width="220" height="30" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7" opacity=".5"/>'
b += rect(310, 340, 220, 30, '#9fb8d0', 5) + rect(310, 310, 14, 32, '#9fb8d0', 4) + rect(516, 310, 14, 32, '#9fb8d0', 4)
b += circ(360, 328, 14, RED, 4) + T(360, 292, 'marble', 's')
b += arrow([(470, 270), (640, 270)], INK, 6) + T(555, 240, 'pull', 's')
b += T(300, 400 + 0, '', 's') + T(260, 460, 'dashed: where the tray started', 's')
b += T(400, 520, 'The tray moves forward, side view.', 's') + T(400, 555, 'The marble is left behind, near the back edge.', 's')
put(U, 'setup.a4.1', b + title('Pull the tray'))

# ---- card turned over
U = 'sci.motion.newtons-laws.L5'
b = rect(60, 130, 280, 340, '#e9f5ff', 14, 5) + T(200, 200, 'Question', 't') + ''.join(line([(100, 250 + k * 38), (300 - (k % 2) * 40, 250 + k * 38)], 5, '#9aa3b8') for k in range(4))
b += arrow([(360, 300), (430, 300)], INK, 5)
b += rect(450, 130, 280, 340, '#fdf0c8', 14, 5) + T(590, 200, 'Answer', 't') + ''.join(line([(490, 250 + k * 38), (690 - (k % 2) * 60, 250 + k * 38)], 5, '#c9a45a') for k in range(4))
for i, (x, y, r) in enumerate([(120, 520, -4), (330, 530, 3), (520, 520, -2), (690, 530, 5)]):
    b += f'<g transform="rotate({r} {x} {y})">' + rect(x - 60, y - 20, 120, 40, W, 6, 3.5) + line([(x - 40, y), (x + 40, y)], 4, '#9aa3b8') + '</g>'
b += T(400, 586, 'Turn the card over. Slips lie beside it.', 's')
put(U, 'setup.g1.2', b + title('Card and slips'))

# ---- door, tap, cupboard with handles and pivots
U = 'sci.motion.spinning.L5'
b = rect(60, 110, 190, 340, '#c98d4e', 6) + rect(90, 150, 130, 110, '#b57b3e', 4) + rect(90, 290, 130, 110, '#b57b3e', 4)
b += circ(65, 160, 10, RED, 3) + circ(65, 400, 10, RED, 3) + rect(210, 270, 36, 12, STEEL, 5, 3.5)
b += T(155, 500, 'Door', 't')
# tap
b += rect(330, 140, 30, 280, '#d9cfc0', 4) + rect(360, 210, 110, 44, STEEL, 8) + rect(436, 254, 34, 46, STEEL, 6) + rect(380, 190, 24, 22, STEEL, 4, 3.5)
b += rect(352, 168, 80, 22, STEEL, 8) + circ(392, 200, 9, RED, 3) + T(400, 500, 'Tap', 't')
# cupboard
b += rect(560, 120, 200, 320, '#e8d5a8', 8) + line([(660, 120), (660, 440)], 4)
for x in (560, 760): b += circ(x, 170, 9, RED, 3) + circ(x, 390, 9, RED, 3)
b += circ(645, 280, 11, STEEL, 4) + circ(675, 280, 11, STEEL, 4) + T(660, 500, 'Cupboard', 't')
b += circ(60, 560, 10, RED, 3) + T(250, 565, 'red dot: where it turns (pivot)', 's')
put(U, 'spot.0', b + title('Handles and pivots'))

# ---- page with box and five arrows in
U = 'sci.order-chaos.cause-and-effect.L4'
b = rect(120, 70, 560, 480, W, 10)
b += rect(300, 270, 200, 80, '#fdf0c8', 8) + T(400, 320, 'Event', 't')
for (x, y) in [(190, 130), (400, 120), (610, 140), (180, 470), (620, 470)]:
    b += arrow([(x, y + (30 if y < 300 else -30)), (400 + (x - 400) * .55, 270 if y < 300 else 350)], RED, 6) if False else ''
tips = [((200, 130), (330, 262)), ((400, 120), (400, 260)), ((600, 130), (470, 262)), ((200, 480), (330, 358)), ((600, 480), (470, 358))]
for (x, y), (tx, ty) in tips:
    b += rect(x - 55, y - 28, 110, 56, '#e9f5ff', 8, 3.5) + line([(x - 32, y - 6), (x + 32, y - 6)], 4, '#9aa3b8') + line([(x - 32, y + 12), (x + 20, y + 12)], 4, '#9aa3b8')
    dx, dy = tx - x, ty - y; L = math.hypot(dx, dy)
    b += arrow([(x + dx / L * 48, y + dy / L * 36 if abs(dy) > 0 else y), (tx, ty)], RED, 6)
b += T(400, 585, 'Many causes point to one event', 's')
put(U, 'setup.a1.1', b + title('Five arrows in'))

# ---- tricky pile, kept pile, score sheet
U = 'sci.order-chaos.cause-and-effect.L4'
def pile(x, y, n, col, lab):
    s = ''
    for i in range(n): s += f'<g transform="rotate({(i * 7) % 15 - 7} {x} {y})">' + rect(x - 60, y - 40 - i * 9, 120, 80, col, 6, 3.5) + '</g>'
    return s + T(x, y + 80, lab, 't')
b = pile(150, 280, 6, '#fdf0c8', 'Tricky') + pile(400, 280, 4, '#e9f5ff', 'Kept')
b += rect(560, 130, 200, 330, W, 8) + T(660, 170, 'Score', 't') + ''.join(line([(580, 215 + k * 40), (740, 215 + k * 40)], 3, '#9aa3b8') for k in range(6))
b += ''.join(line([(590 + k * 10, 195), (590 + k * 10, 208)], 4) for k in range(3))
b += T(400, 560, 'Two piles of cards beside a score sheet', 's')
put(U, 'setup.g1.2', b + title('Piles and score'))

# ---- entropy: 16 rows into 5 piles 1,4,6,4,1
U = 'sci.order-chaos.entropy.L4'
cnt = [1, 4, 6, 4, 1]; cols = ['#f6c744', '#f28c28', '#e8593b', '#8a4fb3', '#4aa3df']
b = line([(80, 470), (720, 470)], 5)
for i, n in enumerate(cnt):
    cx = 160 + i * 120
    for k in range(n): b += rect(cx - 45, 440 - k * 40, 90, 32, cols[i], 6, 3.5) + line([(cx - 28, 456 - k * 40), (cx + 28, 456 - k * 40)], 3, W)
    b += T(cx, 510, str(n), 't')
b += T(400, 570, '16 rows, sorted into 5 piles', 's')
put(U, 'setup.a2.1', b + title('Piles of 1, 4, 6, 4 and 1'))

# ---- ants along a wall to a sugar cube
def ant(x, y, s=1, carry=None, flip=1):
    g = f'<g transform="translate({x} {y}) scale({s * flip} {s})">'
    g += ''.join(line([(k, 2), (k - 6, 18)], 3) for k in (-22, -8, 6)) + ell(-24, 0, 14, 9, '#3a2a1a', 3) + ell(-2, 0, 10, 8, '#3a2a1a', 3) + circ(14, -2, 9, '#3a2a1a', 3)
    g += line([(20, -8), (30, -20)], 2.5)
    if carry == 'crumb': g += poly([(10, -30), (24, -26), (26, -14), (12, -12), (6, -20)], '#e3b66d', 2.5)
    if carry == 'sugar': g += rect(8, -28, 14, 14, W, 2, 2.5) + rect(10, -34, 10, 10, '#f4f4f4', 2, 2)
    return g + '</g>'
def ants_wall(U, key, carry, ttl, cap):
    b = rect(0, 150, 800, 300, '#e8c9a0', 0, 0)
    for r in range(5):
        for c in range(-1, 8):
            x = c * 120 + (60 if r % 2 else 0); b += rect(x, 150 + r * 60, 120, 60, '#d9a87a', 0, 3)
    b += rect(0, 450, 800, 150, '#c8c2b4', 0, 0) + line([(0, 450), (800, 450)], 5)
    b += rect(630, 365, 85, 85, W, 8, 5) + line([(630, 385), (715, 385)], 3, '#c8d0dc') + line([(672, 365), (672, 450)], 3, '#c8d0dc')
    for i, x in enumerate((90, 220, 350, 480, 600)):
        b += ant(x, 425, 1.35, carry if i < 4 else None, 1)
    b += arrow([(60, 345), (590, 345)], '#7a5236', 4, '10 8')
    return b + T(400, 510, cap, 's') + title(ttl)
put('sci.order-chaos.order-and-chaos.L4', 'spot.3', ants_wall('', '', 'crumb', 'Ants along a wall', 'A line of ants carries crumbs to a sugar cube'))
put('sci.what-is-life.signs-of-life.L3', 'spot.7', ants_wall('', '', 'sugar', 'Ants on the kitchen wall', 'A line of ants carries sugar crystals along the wall'))

# ---- kolam border on a doorstep
U = 'sci.patterns-symmetry.symmetry-in-nature.L4'
b = rect(60, 150, 680, 300, '#6e6a66', 10)
b += rect(100, 190, 600, 220, '#5b5753', 6, 3)
def kolam_row(y, flip):
    s = ''
    for i in range(10):
        x = 130 + i * 60
        s += path(f'M{x - 27},{y} C{x - 27},{y - 36 * flip} {x + 27},{y - 36 * flip} {x + 27},{y} C{x + 27},{y + 36 * flip} {x - 27},{y + 36 * flip} {x - 27},{y}Z', 'none', 5, W)
        s += f'<circle cx="{x}" cy="{y}" r="5" fill="{W}"/>'
    return s
b += kolam_row(235, 1) + kolam_row(365, 1)
for i in range(10):
    x = 130 + i * 60
    b += path(f'M{x},{275} q-26,25 0,50 q26,-25 0,-50', 'none', 5, W) + (f'<circle cx="{x + 30}" cy="300" r="4" fill="{W}"/>' if i < 9 else '')
b += T(400, 500, 'White rice-flour kolam: loops and dots that repeat', 's') + T(400, 540, 'A made-up border, drawn from above', 's')
put(U, 'spot.4', b + title('A kolam border'))

# ---- paper circle with twelve month slices
U = 'sci.planet-earth.soil-and-crops.L5'
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
cx, cy, R = 400, 310, 220
cl = ['#fdf0c8', '#e9f5ff']
b = ''
for i, m in enumerate(months):
    a0, a1 = math.radians(i * 30 - 90), math.radians(i * 30 - 60)
    b += f'<path d="M{cx},{cy} L{cx + R * math.cos(a0):.1f},{cy + R * math.sin(a0):.1f} A{R},{R} 0 0 1 {cx + R * math.cos(a1):.1f},{cy + R * math.sin(a1):.1f}Z" fill="{cl[i % 2]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
for i, m in enumerate(months):
    am = math.radians(i * 30 - 75); x, y = cx + 160 * math.cos(am), cy + 160 * math.sin(am)
    b += T(x, y + 8, m, 's')
b += circ(cx, cy, 8, INK, 3) + T(400, 570, 'A paper circle cut into twelve slices, one for each month', 's')
put(U, 'setup.a3.0', b + title('The year circle'))

# ---- rug pushed against a wall, folds rising
U = 'sci.planet-earth.structure-of-earth.L5'
b = rect(0, 400, 800, 200, '#c9a36a', 0, 0) + line([(0, 400), (800, 400)], 5) + rect(690, 120, 110, 280, '#e8dcc4', 0, 4)
b += path('M60,400 L60,390 C150,390 190,388 230,380 C260,300 300,300 330,380 C350,330 380,320 400,380 C420,350 450,350 470,380 L690,380 L690,400Z', '#d96a4a', 5)
for x in (140, 300, 420, 560): b += path(f'M{x},{392}l30,0', 'none', 3, '#f6c744')
b += arrow([(70, 330), (200, 330)], INK, 6) + T(130, 300, 'push', 's')
b += T(400, 470, 'A rug pushed against a wall', 's') + T(400, 510, 'It bunches into folds that rise in the middle', 's') + T(400, 550, 'side view', 's')
put(U, 'spot.1', b + title('A rug with folds'))

# ---- limestone tile with spiral shells
U = 'sci.planet-earth.structure-of-earth.L5'
b = rect(150, 90, 500, 440, '#e6dcc4', 10)
rn = random.Random(11)
for k in range(80): b += f'<circle cx="{rn.randint(165, 635)}" cy="{rn.randint(105, 515)}" r="{rn.choice((1.5, 2, 2.5))}" fill="#c7b995"/>'
def spiral(x, y, s, rot):
    d = ''; 
    for i in range(0, 61):
        t = i / 60 * 3.5 * math.pi; r = s * (.12 + .88 * t / (3.5 * math.pi))
        d += ('M' if i == 0 else 'L') + f'{x + r * math.cos(t + rot):.1f},{y + r * math.sin(t + rot):.1f} '
    return f'<circle cx="{x}" cy="{y}" r="{s * 1.05:.0f}" fill="#d8cbab" stroke="none"/>' + path(d, 'none', 4, '#7a6a48')
b += spiral(280, 220, 50, 0) + spiral(470, 190, 34, 2) + spiral(540, 360, 56, 4) + spiral(300, 400, 38, 1) + spiral(410, 320, 24, 3)
b += T(400, 570, 'A cut limestone floor tile with small spiral shell shapes', 's')
put(U, 'spot.4', b + title('A tile with spirals'))

# ---- steel bowl with moong covered with water
U = 'sci.planet-earth.structure-of-earth.L5'
b = table(468) + path('M180,300 L620,300 C610,430 520,470 400,470 C280,470 190,430 180,300Z', STEEL, 5) + rect(170, 290, 460, 18, '#dfe6ec', 8)
b += path('M200,310 L600,310 C592,410 510,450 400,450 C290,450 208,410 200,310Z', WATER, 3) + path('M200,310 L600,310', 'none', 4, INK)
rn = random.Random(2)
for i in range(70):
    x = rn.randint(250, 550); y = rn.randint(395, 440)
    if abs(x - 400) < 150 + (y - 395) * -2 + 60: b += ell(x, y, 9, 6, '#6fa83a', 2.5, f'transform="rotate({rn.randint(0, 180)} {x} {y})"')
b += T(400, 530, '2 tablespoons of whole moong, covered with water', 's') + T(400, 570, 'in a steel bowl', 's')
put(U, 'setup.p1.0', b + title('Moong soaking'))

# ---- mango sapling in a pot with a bandaged graft
U = 'sci.plants.new-plants-without-seeds.L5'
def leaf(x, y, rot, s=1, col='#4f9a3a'): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path('M0,0 C12,-12 40,-12 56,0 C40,12 12,12 0,0Z', col, 3.5) + line([(4, 0), (50, 0)], 2.5, '#2f6a28') + '</g>'
b = rect(0, 500, 800, 100, '#c9a36a', 0, 0) + line([(0, 500), (800, 500)], 4)
b += path('M290,360 L510,360 L480,500 L320,500Z', '#c0553b', 5) + rect(280, 340, 240, 34, '#d06a4a', 8) + ell(400, 346, 100, 8, SOIL, 3)
b += path('M400,340 C400,300 396,250 400,170', 'none', 14, INK) + path('M400,340 C400,300 396,250 400,170', 'none', 8, '#8a6a3a')
b += path('M400,320 C400,260 410,230 400,170 C380,150 360,110 350,60', 'none', 0, INK) if False else ''
b += path('M400,170 C400,130 420,100 440,80', 'none', 12, INK) + path('M400,170 C400,130 420,100 440,80', 'none', 6, '#6a9a3a')
for x, y, r, sc in [(440, 80, -60, 1.2), (440, 80, 10, 1.2), (418, 120, 30, 1.0), (418, 120, -150, 1.0), (404, 160, 160, .9), (404, 150, 40, .9)]: b += leaf(x, y, r, sc)
for k in range(5): b += rect(378, 262 + k * 13, 46, 9, '#f2e8d0', 4, 3, f'transform="rotate({-6 + k * 3} 400 {267 + k * 13})"')
b += f'<g>{T(560, 262, "bandage", "s")}</g>' + arrow([(520, 270), (432, 285)], INK, 4) + arrow([(250, 270), (370, 330)], INK, 4) + T(240, 250, 'where it joins', 's')
b += T(400, 560, 'A young mango plant in a pot, join wrapped with a bandage', 's')
put(U, 'spot.5', f'<g transform="translate(0 28)">{b}</g>' + title('A grafted mango'))

# ---- silver bubbles rising from dry soil as water soaks in
U = 'sci.plants.what-plants-need.L4'
b = path('M230,130 L230,470 C230,490 250,500 270,500 L530,500 C550,500 570,490 570,470 L570,130', '#eaf6fc', 5)
b += path('M233,280 L567,280 L567,470 C567,488 550,497 530,497 L270,497 C250,497 233,488 233,470Z', WATER, 0)
b += path('M236,370 L564,370 L564,470 C564,486 548,494 530,494 L270,494 C252,494 236,486 236,470Z', SOIL, 0) + path('M236,370 C300,356 360,382 420,368 S520,360 564,372', SOIL, 0)
rn = random.Random(7)
for i in range(30): b += f'<circle cx="{rn.randint(250, 550)}" cy="{rn.randint(385, 480)}" r="{rn.randint(2, 4)}" fill="#a07852"/>'
for i in range(16):
    x = rn.randint(255, 545); y = rn.randint(300, 365); r = rn.randint(5, 12)
    b += circ(x, y, r, 'rgba(255,255,255,.7)', 3)
for x, y in ((300, 372), (360, 376), (430, 372), (500, 374), (322, 330), (330, 300), (410, 320), (420, 292), (480, 335), (492, 305)):
    b += circ(x, y, 7, W, 3)
b += line([(230, 280), (570, 280)], 3, '#2a7ab0', '9 7') + arrow([(130, 230), (205, 285)], INK, 4) + T(120, 210, 'water level', 's')
b += T(400, 540, 'Dry soil in a glass: water soaks in,', 's') + T(400, 575, 'silver bubbles rise from the soil', 's')
put(U, 'spot.1', b + title('Bubbles from soil'))

# ---- worm hole and heaps of dark soil on a damp path
U = 'sci.plants.what-plants-need.L4'
b = rect(0, 220, 800, 380, '#9c7a52', 0, 0) + line([(0, 220), (800, 220)], 5)
rn = random.Random(3)
for i in range(120): b += f'<circle cx="{rn.randint(5, 795)}" cy="{rn.randint(235, 590)}" r="{rn.choice((2, 3, 3, 4))}" fill="#7e6040"/>'
b += rect(0, 150, 800, 70, '#b8d9a0', 0, 0) + line([(0, 220), (800, 220)], 5)
for x, w, h in ((160, 120, 70), (300, 90, 55), (560, 130, 75)):
    b += path(f'M{x - w // 2},300 C{x - w // 3},{300 - h} {x + w // 3},{300 - h} {x + w // 2},300Z', '#3f2c1c', 5)
    for k in range(5): b += f'<circle cx="{x - w // 3 + k * w // 6}" cy="{300 - h // 3 - (k % 2) * 10}" r="5" fill="#5a4230"/>'
b += ell(430, 305, 36, 14, '#2a1a10', 5) + ell(430, 303, 20, 6, '#120a05', 0)
b += arrow([(430, 420), (430, 336)], INK, 5) + T(430, 460, 'worm hole', 's') + T(230, 460, 'little heaps of dark soil', 's')
b += T(400, 530, 'A damp path after rain, seen from the side', 's')
put(U, 'spot.2', b + title('Heaps beside a hole'))

# ---- three slips with stars: ginger, sugarcane, onion
U = 'sci.seeds-and-life-cycles.plant-life-cycle.L5'
b = ''
for i, n in enumerate(('Ginger', 'Sugarcane', 'Onion')):
    x = 60 + i * 240
    b += f'<g transform="rotate({(-3, 2, -2)[i]} {x + 100} 300)">' + rect(x, 150, 200, 300, W, 10) + T(x + 100, 260, n, 't') + star(x + 50, 360, 28) + star(x + 100, 360, 28) + star(x + 150, 360, 28) + '</g>'
b += T(400, 520, 'Three slips, each with stars on it', 's')
put(U, 'setup.a2.2', b + title('Slips with stars'))

# ---- bean pod with a narrow place between two fat seeds
U = 'sci.seeds-and-life-cycles.pollination.L5'
def hw(x):
    return 14 + 46 * math.exp(-((x - 270) / 85) ** 2) + 46 * math.exp(-((x - 510) / 85) ** 2) if 90 < x < 700 else 0
xs = list(range(90, 701, 10)); cy0 = 300
top = [(x, cy0 - hw(x) * (1 - max(0, (x - 640) / 60) ** 1.2)) for x in xs]; bot = [(x, cy0 + hw(x) * (1 - max(0, (x - 640) / 60) ** 1.2)) for x in xs[::-1]]
b = poly(top + bot, '#6fb23a', 5) + line([(100, cy0 - 4), (690, cy0 - 4)], 3, '#3f7a28')
b += ell(270, 300, 58, 44, '#f0e2b0', 4) + ell(510, 300, 58, 44, '#f0e2b0', 4) + path('M700,290 C720,270 735,250 745,230', 'none', 8, '#4f8a2a')
b += arrow([(390, 440), (390, 336)], INK, 5) + T(390, 480, 'narrow place between two seeds', 's')
b += T(400, 560, 'A long bean pod, drawn with its front cut away to show the seeds', 's')
put(U, 'spot.6', b + title('A bean pod'))

# ---- cloth bundle of sprouts hanging in a window
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L3'
b = rect(120, 60, 560, 440, '#bfe3f5', 8) + line([(400, 60), (400, 500)], 6) + line([(120, 280), (680, 280)], 6) + rect(100, 500, 600, 28, '#d9a867', 6)
b += line([(400, 60), (400, 140)], 3) + path('M400,60 L400,150', 'none', 4, '#8a6a3a')
b += path('M330,230 C310,300 330,380 400,400 C470,380 490,300 470,230 C440,215 360,215 330,230Z', '#f4efe2', 5) + path('M340,238 C380,262 420,262 460,238', 'none', 4)
b += rect(385, 150, 30, 70, '#f4efe2', 8, 4) + path('M396,160 L396,215 M404,160 L404,215', 'none', 2.5, '#d9d2c0')
for x, y in ((345, 250), (370, 300), (430, 330), (455, 270)): b += path(f'M{x},{y} c4,6 8,2 10,10', 'none', 3, '#d9d2c0')
b += circ(400, 412, 5, WATER, 2.5) + circ(400, 440, 4, WATER, 2.5)
b += T(400, 570, 'Sprouts tied up in a white cloth, hanging in a window', 's')
put(U, 'spot.0', b + title('A sprout bundle'))

# ---- sky scenes
def stars_bg(seed, n=50, y1=420):
    rn = random.Random(seed); return ''.join(f'<circle cx="{rn.randint(10, 790)}" cy="{rn.randint(60, y1)}" r="{rn.choice((1.5, 2, 2.5))}" fill="#fff6e0"/>' for _ in range(n))
def moon(x, y, r, lit, dark='#8a93ad', col='#f4f1e4'):
    # right side lit: lit 0.5 is a half, above 0.5 gibbous
    k = r * abs(2 * lit - 1)
    d = f'M{x},{y - r} A{r},{r} 0 0 1 {x},{y + r} A{k:.1f},{r} 0 0 {1 if lit > .5 else 0} {x},{y - r}Z'
    return circ(x, y, r, dark, 3) + f'<path d="{d}" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' + circ(x, y, r, 'none', 4)

# gibbous Moon above a school bus
U = 'sci.sky.moon-phases.L3'
b = rect(0, 0, 800, 470, '#a9d6f0', 0, 0) + rect(0, 470, 800, 130, '#7d8088', 0, 0) + line([(0, 470), (800, 470)], 4) + line([(40, 505), (760, 505)], 5, '#fff6e0', '30 24')
b += moon(580, 150, 80, .8, '#b4d6ec')
b += rect(100, 330, 420, 130, '#f6c744', 14) + rect(100, 330, 420, 24, '#e0a920', 10, 3)
for i in range(6): b += rect(125 + i * 56, 368, 44, 40, '#cfe8f7', 6, 3.5)
b += rect(458, 368, 50, 70, '#cfe8f7', 6, 3.5) + circ(190, 465, 30, '#2e3347', 5) + circ(190, 465, 10, STEEL, 3) + circ(430, 465, 30, '#2e3347', 5) + circ(430, 465, 10, STEEL, 3)
b += T(400, 570, 'A pale, almost-full Moon in the morning sky above a school bus', 's')
put(U, 'spot.4', b + title('Moon in the morning'))

# steady and twinkling in same sky
U = 'sci.sky.stars-and-galaxies.L4'
b = rect(0, 0, 800, 600, '#1f2a5c', 0, 0) + stars_bg(5, 45, 480)
b += circ(250, 270, 22, '#fff6e0', 3) + circ(250, 270, 36, 'none', 3, 'stroke="#fff6e0" opacity=".5"')
sp = ''.join(line([(560 + 40 * math.cos(a), 270 + 40 * math.sin(a)), (560 + 74 * math.cos(a), 270 + 74 * math.sin(a))], 4, '#fff6e0') for a in [k * math.pi / 4 + .2 for k in range(8)])
b += sp + circ(560, 270, 14, '#fff6e0', 3)
b += path('M520,330 q10,10 0,20 t0,20', 'none', 3, '#fff6e0', 'opacity=".6"') + path('M600,330 q-10,10 0,20 t0,20', 'none', 3, '#fff6e0', 'opacity=".6"')
b += f'<text class="t" x="250" y="410" text-anchor="middle" style="fill:#fff6e0;stroke:#1f2a5c">Steady</text><text class="t" x="560" y="410" text-anchor="middle" style="fill:#fff6e0;stroke:#1f2a5c">Flickering</text>'
b += f'<text class="s" x="400" y="560" text-anchor="middle" style="fill:#fff6e0;stroke:#1f2a5c">Two bright points in the same night sky</text><text class="t" x="400" y="40" text-anchor="middle" style="fill:#fff6e0;stroke:#1f2a5c">Steady or flickering?</text>'
put(U, 'spot.2', b)

# half moon above coconut trees
def palm(x, y0, h, lean, s=1):
    tx, ty = x + lean, y0 - h
    t = path(f'M{x},{y0} C{x + lean * .2},{y0 - h * .5} {tx - lean * .3},{ty + h * .3} {tx},{ty}', 'none', 16 * s, INK) + path(f'M{x},{y0} C{x + lean * .2},{y0 - h * .5} {tx - lean * .3},{ty + h * .3} {tx},{ty}', 'none', 10 * s, '#a0693a')
    for a in (-170, -140, -105, -75, -40, -10):
        r = math.radians(a); ex, ey = tx + 95 * s * math.cos(r), ty + 55 * s * math.sin(r) + (60 * s if abs(math.cos(r)) > .8 else 30 * s) * abs(math.cos(r))
        mx, my = tx + 55 * s * math.cos(r), ty + 55 * s * math.sin(r) - 20 * s
        t += path(f'M{tx},{ty} Q{mx},{my} {ex},{ey}', 'none', 8, INK) + path(f'M{tx},{ty} Q{mx},{my} {ex},{ey}', 'none', 4, '#4f9a3a')
    return t + circ(tx - 4, ty + 10, 8, '#7a5a2a', 3) + circ(tx + 8, ty + 12, 8, '#7a5a2a', 3)
U = 'sci.sky.sun-moon-stars.L2'
b = rect(0, 0, 800, 600, '#8fd0f0', 0, 0) + moon(300, 120, 60, .5, '#a9dbf3') + '<path d="M170,0 q40,30 80,0" fill="none"/>'
b += path('M60,100 q30,-24 70,-6 q30,-20 70,6 q-20,16 -140,0Z', W, 4) + path('M520,160 q30,-24 70,-6 q30,-20 70,6 q-20,16 -140,0Z', W, 4)
b += rect(0, 470, 800, 130, '#e8d5a8', 0, 0) + line([(0, 470), (800, 470)], 4)
b += palm(160, 500, 280, -30) + palm(400, 500, 330, 25, 1.1) + palm(640, 500, 250, -20, .9)
b += T(400, 570, 'A pale half Moon in the blue day sky, above coconut trees', 's')
put(U, 'spot.1', b + title('Moon by day'))

# diyas on a doorstep
U = 'sci.sky.sun-moon-stars.L3'
b = rect(0, 0, 800, 600, '#14204a', 0, 0) + stars_bg(9, 70, 330)
b += rect(0, 400, 800, 200, '#6e6a66', 0, 0) + line([(0, 400), (800, 400)], 4) + rect(60, 400, 680, 70, '#8a857f', 6)
def diya(x, y):
    return (path(f'M{x - 36},{y} C{x - 30},{y + 28} {x + 30},{y + 28} {x + 36},{y} Z', '#c0553b', 4) + ell(x, y, 36, 9, '#e8a07a', 3.5) + ell(x, y - 2, 24, 5, '#f6c744', 0)
            + path(f'M{x},{y - 4} C{x - 14},{y - 28} {x - 4},{y - 40} {x},{y - 56} C{x + 4},{y - 40} {x + 14},{y - 28} {x},{y - 4}Z', '#f28c28', 3) + path(f'M{x},{y - 6} C{x - 6},{y - 20} {x},{y - 28} {x},{y - 34} C{x + 2},{y - 26} {x + 6},{y - 18} {x},{y - 6}Z', '#ffe38a', 0))
for x in (160, 280, 400, 520, 640): b += f'<circle cx="{x}" cy="{440}" r="60" fill="#f6c744" opacity=".18"/>' + diya(x, 440)
b += f'<text class="s" x="400" y="560" text-anchor="middle" style="fill:#fff6e0;stroke:#14204a">Diyas on the doorstep, a dark moonless sky full of stars</text><text class="t" x="400" y="40" text-anchor="middle" style="fill:#fff6e0;stroke:#14204a">New Moon night</text>'
put(U, 'spot.5', b)

# ---- tape measure between two walls, 2 metres
U = 'sci.sound.adding-waves.L5'
b = rect(60, 100, 40, 380, '#c9b79a', 4) + rect(700, 100, 40, 380, '#c9b79a', 4) + rect(0, 480, 800, 120, '#d9c8a8', 0, 4)
b += rect(100, 270, 600, 44, '#f6c744', 4)
for k in range(0, 61):
    x = 100 + k * 10; h = 26 if k % 10 == 0 else 14 if k % 5 == 0 else 8
    b += line([(x, 270), (x, 270 + h)], 2.5)
b += rect(60, 262, 40, 60, '#e8593b', 6) + circ(80, 292, 8, W, 3)
b += arrow([(130, 400), (670, 400)], RED, 5) + arrow([(670, 400), (130, 400)], RED, 5) + T(400, 440, '2 metres', 't')
b += T(400, 555, 'A tape measure stretched from one wall to the other', 's')
put(U, 'setup.a3.1', b + title('Measure the distance'))

# ---- notebook with three columns: coming, passing, going
def notebook(cols, rows, ttl, cap, uid, key, rowlab=True, w=640):
    x0 = (800 - w) // 2; n = len(cols) + (1 if rowlab else 0); cw = w / n
    b = rect(x0 - 20, 70, w + 40, 470, '#fdf0c8', 12) + ''.join(circ(x0 - 20, 110 + k * 70, 7, INK, 2) for k in range(6))
    top, rh = 110, 80
    b += rect(x0, top, w, rh * (len(rows) + 1), W, 0, 4)
    nr = len(rows)
    for i in range(1, n): b += line([(x0 + i * cw, top), (x0 + i * cw, top + rh * (nr + 1))], 3)
    for j in range(1, nr + 1): b += line([(x0, top + j * rh), (x0 + w, top + j * rh)], 3)
    for i, c in enumerate(cols): b += T(x0 + (i + (1 if rowlab else 0)) * cw + cw / 2, top + 50, c, 't')
    for j, r in enumerate(rows): b += T(x0 + cw / 2, top + (j + 1) * rh + 50, r, 't') if rowlab else ''
    put(uid, key, b + T(400, 580, cap, 's') + title(ttl))
b3 = None
notebook(['Coming', 'Passing', 'Going'], ['', '', '', ''], 'Three columns', 'A notebook page with three columns to fill in', 'sci.sound.doppler-and-shock.L4', 'setup.p1.1', False)
notebook(['Day 1', 'Day 2', 'Day 3'], ['A', 'B', 'C', 'D'], 'Breathing log', 'Three day columns and four moments down the side', 'sci.body.how-we-breathe.L3', 'setup.p2.0')

# ---- pile of twenty cards, one sound named on top
U = 'sci.sound.sound-moves.L2'
b = ''
for i in range(5): b += rect(235 + i * 12, 200 + i * 14, 300, 200, '#f5ecd4', 12, 3.5)
b += rect(235 + 60, 200 + 70, 300, 200, '#fdf0c8', 12, 5) + T(445, 340, 'Bell', 't') + path('M395,390 q12,-14 24,0 t24,0 t24,0 t24,0', 'none', 4, '#c0553b')
b += T(400, 110, '20 cards in a pile', 't') + T(400, 150, 'The top card names one sound', 's')
put(U, 'setup.g1.0', b + title('The card pile'))

# ---- salt grains on a dark plate with a lens
U = 'sci.states.crystals.L5'
b = ell(400, 400, 300, 90, '#2f3347', 6) + ell(400, 385, 250, 62, '#3a3f56', 3)
rn = random.Random(5)
for i in range(8):
    x, y = 330 + rn.randint(-70, 70), 385 + rn.randint(-22, 22); a = rn.randint(0, 80)
    b += rect(x, y, 20, 20, W, 2, 2.5, f'transform="rotate({a} {x + 7} {y + 7})"')
b += circ(400, 220, 85, 'rgba(210,235,250,.55)', 8) + circ(400, 220, 70, 'none', 2, 'stroke="#fff" opacity=".8"') + path('M460,282 L560,400', 'none', 18, INK) + path('M460,282 L560,400', 'none', 10, '#a0693a')
b += rect(375, 202, 22, 22, W, 3, 3, 'transform="rotate(12 386 213)"') + rect(410, 215, 22, 22, W, 3, 3, 'transform="rotate(-9 421 226)"')
b += T(400, 540, 'A few grains of salt on a dark plate, a lens held above', 's')
put(U, 'spot.0', b + title('Salt under a lens'))

# ---- four tumblers of muddy water, one labelled control
U = 'sci.states.dissolving.L5'
def tumbler(x, y, w, h, fill, lab):
    s = path(f'M{x - w // 2},{y} L{x - w // 2 + 8},{y + h} L{x + w // 2 - 8},{y + h} L{x + w // 2},{y}', 'none', 5)
    s = path(f'M{x - w // 2 + 3},{y + 30} L{x - w // 2 + 9},{y + h - 3} L{x + w // 2 - 9},{y + h - 3} L{x + w // 2 - 3},{y + 30}Z', fill, 0) + s + line([(x - w // 2 + 4, y + 30), (x + w // 2 - 4, y + 30)], 3)
    return s + T(x, y + h + 40, lab, 's')
b = rect(0, 430, 800, 170, '#e8c58f', 0, 0) + line([(0, 430), (800, 430)], 4)
for i, (lab, col) in enumerate((('Control', '#a07a4a'), ('Tumbler 2', '#a07a4a'), ('Tumbler 3', '#a07a4a'), ('Tumbler 4', '#a07a4a'))):
    b += tumbler(130 + i * 180, 290, 110, 170, col, lab)
b += T(400, 575, 'Four tumblers of muddy water in a row', 's')
put(U, 'setup.ch1.0', b + title('Muddy water, four ways'))

# ---- column of cards, water card in the middle
U = 'sci.states.floating-and-sinking.L5'
names = ['Cork', 'Dry wood', 'WATER', 'Pebble', 'Iron nail']
b = ''
for i, n in enumerate(names):
    y = 75 + i * 88; mid = n == 'WATER'
    b += rect(270, y, 260, 70, '#8fd0f0' if mid else '#fdf0c8', 10, 5 if mid else 3.5) + T(400, y + 45, n, 't')
b += arrow([(650, 250), (650, 120)], INK, 5) + T(650, 270, 'floats', 's') + T(650, 100, 'above', 's') + arrow([(650, 340), (650, 470)], INK, 5) + T(650, 325, 'sinks', 's') + T(650, 500, 'below', 's')
b += T(400, 575, 'Cards in a column: the water card sits in the middle', 's')
put(U, 'setup.g1.1', b)

# ---- camphor tablets in an open box on a shelf
U = 'sci.states.particles.L3'
b = rect(0, 400, 800, 40, '#c9935a', 0, 5) + rect(0, 440, 800, 160, '#e8d5b8', 0, 0) + line([(0, 440), (800, 440)], 4)
b += path('M190,400 L190,290 L610,290 L610,400Z', '#e9f5ff', 5) + path('M190,290 L230,240 L570,240 L610,290Z', '#bcd8ea', 5) + rect(230, 300, 340, 6, '#bcd8ea', 0, 0)
rn = random.Random(8)
for i in range(11):
    x = 230 + (i % 6) * 55 + rn.randint(-6, 6); y = 372 - (i // 6) * 26
    b += ell(x, y, 22, 14, W, 3.5)
b += T(400, 500, 'A small open box of white camphor tablets', 's') + T(400, 540, 'on a wooden shelf', 's')
put(U, 'spot.3', b + title('Camphor in a box'))

# ---- tumbler of tea with steam
U = 'sci.story-of-universe.fate-of-universe.L5'
b = rect(0, 430, 800, 170, '#c9935a', 0, 0) + line([(0, 430), (800, 430)], 5)
b += path('M290,250 L305,430 L495,430 L510,250Z', '#e8f0f6', 5) + path('M297,300 L307,426 L493,426 L503,300Z', '#b8642a', 0) + line([(297, 300), (503, 300)], 3)
b += line([(290, 250), (510, 250)], 5) + ell(400, 300, 103, 8, '#c9762f', 0)
for dx in (-45, 0, 45): b += path(f'M{400 + dx},215 q-16,-22 0,-44 t0,-44 t0,-44', 'none', 7, W) + path(f'M{400 + dx},215 q-16,-22 0,-44 t0,-44 t0,-44', 'none', 3.5, '#9fb3c4')
b += T(400, 520, 'A glass tumbler of hot tea, steam rising', 's') + T(400, 560, 'Over time, a cup of tea cools to the room', 's')
put(U, 'spot.2', b + title('Steam from tea'))

# ---- bowl of cloudy rinse water poured into a flower pot
U = 'sci.water.saving-water.L5'
b = rect(0, 480, 800, 120, '#c9a36a', 0, 0) + line([(0, 480), (800, 480)], 5)
b += path('M470,250 L750,250 L720,480 L500,480Z', '#c0553b', 5) + rect(455, 225, 310, 40, '#d06a4a', 10) + ell(610, 245, 140, 10, SOIL, 3)
b += path('M590,245 C590,200 600,170 610,120 M610,190 C640,170 660,150 665,120 M600,200 C570,185 560,160 560,130', 'none', 6, '#4f9a3a')
b += '<g transform="rotate(28 330 190)">' + path('M205,150 L455,150 C455,230 400,260 330,260 C260,260 205,230 205,150Z', '#dfe6ec', 5) + rect(195, 138, 270, 18, '#eef2f5', 8) + '</g>'
b += path('M478,240 C500,250 520,260 548,246', 'none', 9, WATER) + path('M478,240 C500,250 520,260 548,246', 'none', 3, INK, 'stroke-dasharray="0 0" opacity=".0"')
b += circ(500, 262, 5, WATER, 2.5) + circ(525, 270, 5, WATER, 2.5)
b += T(300, 380, 'bowl of cloudy rinse water', 's') + T(610, 530, 'flower pot', 's')
b += T(400, 570, 'Rinse water from washing rice or dal is poured on a plant', 's')
put(U, 'spot.4', b + title('Water used twice'))

# ---- village pond at dawn with mist
U = 'sci.water.water-cycle.L3'
b = rect(0, 0, 800, 340, '#f6d9a0', 0, 0) + rect(0, 0, 800, 150, '#f3b98a', 0, 0) + rect(0, 80, 800, 120, '#f8c898', 0, 0)
b += f'<circle cx="400" cy="300" r="70" fill="#ffd84a" stroke="{INK}" stroke-width="4"/>'
b += rect(0, 330, 800, 270, '#9ad07a', 0, 0) + ell(400, 450, 340, 105, '#8ec8e0', 5)
for x in (110, 140, 690, 660):
    b += path(f'M{x},{400}l0,-70', 'none', 5, '#4f7a2a') + ell(x, 322, 7, 18, '#8a5a2a', 3)
for y, x, w in ((335, 200, 180), (360, 420, 260), (385, 600, 200), (410, 300, 160)):
    b += path(f'M{x - w // 2},{y} q{w // 8},-22 {w // 4},0 t{w // 4},0 t{w // 4},0 t{w // 4},0', 'none', 12, W, 'opacity=".85"')
b += T(400, 580, 'A village pond at dawn, thin mist floating just above the water', 's')
put(U, 'spot.7', b + title('Mist over the pond'))

# ---- brown river in flood beside a green bank
U = 'sci.water.water-cycle.L5'
b = rect(0, 0, 800, 600, '#bfe3f5', 0, 0) + rect(0, 250, 800, 350, '#9ad07a', 0, 0)
b += path('M0,330 C150,310 300,350 450,330 S700,320 800,340 L800,600 L0,600Z', '#a9763f', 5)
for y in (380, 440, 500): b += path(f'M{60 + y % 80},{y} q20,-12 40,0 t40,0 t40,0', 'none', 5, '#c99860') + path(f'M{480 + y % 60},{y + 20} q20,-12 40,0 t40,0 t40,0', 'none', 5, '#c99860')
b += arrow([(100, 540), (360, 540)], INK, 5)
def tree(x, y, s=1): return rect(x - 8 * s, y, 16 * s, 70 * s, '#8a5a2a', 3) + circ(x, y - 10 * s, 46 * s, '#4f9a3a', 4) + circ(x - 30 * s, y + 6 * s, 30 * s, '#5faa4a', 4) + circ(x + 30 * s, y + 6 * s, 30 * s, '#5faa4a', 4)
b = b.replace('<rect', '<rect', 1)
b = b.replace(f'<path d="M0,330', f'{tree(150, 190)}{tree(300, 205, .85)}{tree(60, 215, .8)}<path d="M0,330', 1)
b += T(400, 585, 'A brown river in flood beside a green bank with a few trees', 's')
put(U, 'spot.2', b + title('River in flood'))

# ---- bushy tulsi in a pot with cut tips
U = 'sci.what-is-life.cells-divide.L4'
b = rect(0, 500, 800, 100, '#c9a36a', 0, 0) + line([(0, 500), (800, 500)], 5)
b += path('M290,400 L510,400 L480,500 L320,500Z', '#c0553b', 5) + rect(280, 380, 240, 34, '#d06a4a', 8) + ell(400, 386, 100, 8, SOIL, 3)
def twig(x, y, ang, ln, depth):
    r = math.radians(ang); x2, y2 = x + ln * math.cos(r), y - ln * math.sin(r)
    s = path(f'M{x},{y} L{x2:.1f},{y2:.1f}', 'none', 8 if depth > 1 else 6, INK) + path(f'M{x},{y} L{x2:.1f},{y2:.1f}', 'none', 4, '#7a9a3a')
    if depth == 0:
        return s + leaf(x2, y2, -ang, .7, '#3f8a3a') + leaf(x2, y2, -ang + 60, .5, '#4f9a3a') + leaf(x2, y2, -ang - 60, .5, '#4f9a3a')
    for da, f in ((-38, .75), (38, .75)): s += twig(x2, y2, ang + da, ln * f, depth - 1)
    return s
b += twig(400, 380, 90, 80, 3)
b += circ(330, 160, 6, '#d9a867', 3) + circ(470, 175, 6, '#d9a867', 3)
b += T(400, 560, 'A bushy tulsi in a pot: many side branches grow where tips were pinched off', 's') if False else T(400, 560, 'A bushy tulsi plant in a pot, with many side branches', 's')
put(U, 'spot.3', b + title('A bushy tulsi'))

# ---- bowl, needle and paper circle
U = 'sci.animal-behaviour.migration.L5'
b = rect(0, 440, 800, 160, '#e8c58f', 0, 0) + line([(0, 440), (800, 440)], 5)
b += path('M110,300 L470,300 C460,420 400,445 290,445 C180,445 120,420 110,300Z', '#dfe6ec', 5) + rect(100, 290, 380, 20, '#eef2f5', 8) + path('M125,320 L455,320 C447,410 395,430 290,430 C185,430 133,410 125,320Z', WATER, 0)
b += circ(640, 400, 70, W, 5) + ell(640, 400, 70, 70, 'none', 0) + line([(640, 340), (640, 460)], 2, '#c8d0dc') if False else circ(640, 400, 60, W, 5)
b += line([(560, 540), (720, 540)], 7, '#8a93a0') + poly([(720, 535), (735, 540), (720, 545)], '#8a93a0', 2)
b += T(290, 490, 'Bowl of water', 's') + T(640, 485, 'Paper circle', 's') + T(640, 575, 'Needle', 's')
b += T(400, 100, 'Three things for the set-up', 's') if False else ''
put(U, 'setup.p1.1', b + title('Bowl, needle, paper circle'))

# ---- model beach with card hoods over lamps and a dark road
U = 'sci.animal-behaviour.migration.L5'
b = rect(0, 0, 800, 600, '#1f2a5c', 0, 0) + stars_bg(2, 28, 150)
b += rect(0, 360, 800, 240, '#e6d29a', 0, 0) + rect(0, 250, 800, 110, '#8ec8e0', 0, 0) + line([(0, 250), (800, 250)], 4) + path('M0,360 C200,350 400,375 800,358', 'none', 4)
b += rect(0, 470, 800, 60, '#3a3d48', 0, 0) + line([(0, 500), (800, 500)], 4, '#fff6e0', '30 20')
def lamp(x, hood):
    s = rect(x - 5, 390, 10, 80, '#8a93a0', 3)
    if hood: s += path(f'M{x - 34},{370} L{x + 34},{370} L{x + 14},{340} L{x - 14},{340}Z', '#f4efe2', 4) + f'<polygon points="{x - 18},370 {x + 18},370 {x + 30},470 {x - 30},470" fill="#f6c744" opacity=".0"/>'
    else: s += circ(x, 378, 16, '#ffe38a', 4) + f'<polygon points="{x - 12},386 {x + 12},386 {x + 70},470 {x - 70},470" fill="#ffe38a" opacity=".35"/>'
    return s
for i, x in enumerate((110, 250, 390)): b += lamp(x, False)
for i, x in enumerate((530, 670)): b += lamp(x, True) + circ(x, 380, 10, '#ffe38a', 3)
b += f'<text class="s" x="400" y="570" text-anchor="middle" style="fill:#fff6e0;stroke:#1f2a5c">A model beach: card hoods over some lamps, dark road beside</text><text class="t" x="400" y="40" text-anchor="middle" style="fill:#fff6e0;stroke:#1f2a5c">Model beach lamps</text>'
put(U, 'setup.c1.1', b)

# ---- jelly eggs clump in puddle
U = 'sci.animals.vertebrate-groups.L3'
b = rect(0, 0, 800, 600, '#d9c8a8', 0, 0) + ell(400, 320, 330, 200, '#a9d3e8', 6) + ell(400, 320, 280, 160, '#9ac8e0', 0)
b += path('M240,320 C230,260 320,230 400,250 C470,240 560,270 560,330 C570,390 480,420 400,410 C320,420 250,390 240,320Z', '#d6ecf0', 4, INK, 'fill-opacity=".85"')
rn = random.Random(12)
for i in range(60):
    a = rn.random() * 6.28; r = rn.random() ** .5 * 130
    x, y = 400 + r * math.cos(a) * 1.15, 330 + r * math.sin(a) * .7
    b += circ(round(x), round(y), 12, '#c9e4ea', 2.5) + circ(round(x), round(y), 5, '#1f2440', 0)
b += T(400, 560, 'A clump of black-dotted jelly eggs floating in a rain puddle', 's')
put(U, 'spot.4', b + title('Eggs in a puddle'))

# ---- barnacles on wet rock at low tide
U = 'sci.animals.invertebrates.L5'
b = rect(0, 0, 800, 600, '#bfe3f5', 0, 0) + rect(0, 230, 800, 370, '#6f757d', 0, 0) + path('M0,230 C150,215 300,250 450,225 S700,215 800,235', 'none', 5)
rn = random.Random(21)
for i in range(70):
    x, y = rn.randint(20, 780), rn.randint(260, 540); w = rn.randint(16, 28); h = int(w * 1.1)
    b += poly([(x - w, y), (x - w * .6, y - h), (x + w * .6, y - h), (x + w, y)], '#c8c9c4', 3) + ell(x, y - h, w * .55, 4, '#6a6e72', 2.5)
b += rect(0, 100, 800, 60, 'none', 0, 0)
b += T(400, 580, 'Grey cone-shaped barnacles crowded on a wet rock', 's') + f'<rect x="0" y="0" width="0" height="0"/>'
put(U, 'spot.5', b + title('Barnacles on a rock'))

# ---- fingerprint patterns
U = 'sci.body.body-parts.L3'
def fp_frame(x, lab): return rect(x - 110, 120, 220, 300, '#fdf0c8', 40, 5) + T(x, 470, lab, 't')
b = fp_frame(140, 'Loop') + fp_frame(400, 'Whorl') + fp_frame(660, 'Arch')
for k in range(6): b += path(f'M{100 + k * 8},{390 - k * 0} L{100 + k * 8},{250 - k * 18} C{100 + k * 8},{170 - k * 8} {180 - k * 8},{170 - k * 8} {180 - k * 8},{250 - k * 12} C{180 - k * 8},{320} {160 - k * 8},{360}  {172 - k * 10},{395}', 'none', 5, '#8a5a3a') if False else ''
for k in range(6):
    r = 78 - k * 12
    b += path(f'M{80 + k * 12},395 L{80 + k * 12},{235 + k * 8} C{80 + k * 12},{140 + k * 10} {200 - k * 12},{140 + k * 10} {200 - k * 12},{240} L{200 - k * 12},{300}', 'none', 5, '#8a5a3a')
for k in range(5): b += ell(400, 270, 80 - k * 15, 110 - k * 20, 'none', 5, 'stroke="#8a5a3a"')
b += circ(400, 270, 4, '#8a5a3a', 0)
for k in range(7): b += path(f'M{565},{390 - k * 22} C{600},{330 - k * 24 - 20} {720},{330 - k * 24 - 20} {755},{390 - k * 22}', 'none', 5, '#8a5a3a')
b += T(400, 560, 'Three kinds of fingertip ridge patterns', 's')
put(U, 'setup.a2.3', b + title('Loop, whorl and arch'))

# ---- open medicine box with thermometer and plasters
U = 'sci.body.immune-system.L3'
b = rect(0, 460, 800, 140, '#e8c58f', 0, 0) + line([(0, 460), (800, 460)], 5)
b += rect(120, 250, 560, 200, '#e9f5ff', 14) + rect(120, 215, 560, 50, '#cfe8f7', 12) + rect(380, 195, 40, 40, W, 6, 4) + line([(400, 205), (400, 225)], 5, RED) + line([(390, 215), (410, 215)], 5, RED)
b += rect(150, 290, 150, 130, '#fdf0c8', 8, 3.5) + rect(330, 290, 130, 130, '#fdf0c8', 8, 3.5) + rect(490, 290, 160, 130, '#fdf0c8', 8, 3.5)
b += rect(180, 335, 90, 18, '#e8c58f', 9, 3.5) + rect(180, 365, 90, 18, '#e8c58f', 9, 3.5) + line([(200, 344), (250, 344)], 2.5, '#c49a5a') + line([(200, 374), (250, 374)], 2.5, '#c49a5a')
b += rect(515, 335, 100, 14, '#dfe6ec', 7, 3.5) + circ(625, 342, 12, RED, 3.5) + line([(540, 342), (580, 342)], 3, RED)
b += rect(350, 320, 90, 55, W, 6, 3.5) + line([(365, 337), (420, 337)], 3, '#9aa3b8') + line([(365, 352), (410, 352)], 3, '#9aa3b8')
b += T(225, 270, 'plasters', 's') + T(570, 270, 'thermometer', 's') if False else ''
b += T(225, 500, 'plasters', 's') + T(570, 500, 'thermometer', 's') + T(395, 540, 'An open plastic box of simple medicines', 's')
put(U, 'spot.2', b + title('The medicine box'))

# ---- steel lid with water drops underneath
U = 'sci.chemistry.bonds.L3'
b = rect(0, 0, 800, 600, '#fff6e0', 0, 0)
b += ell(400, 200, 260, 40, STEEL, 5) + path('M140,200 C140,260 260,290 400,290 C540,290 660,260 660,200', '#aeb8c2', 5)
b += rect(375, 100, 50, 25, '#2e3347', 6, 4) + path('M400,125 L400,160', 'none', 6, INK)
for x, y, r in ((200, 270, 14), (270, 285, 12), (340, 292, 16), (410, 295, 13), (480, 292, 15), (550, 282, 12), (610, 268, 13)):
    b += path(f'M{x},{y} C{x - r * .3},{y + r} {x - r},{y + r * 1.5} {x - r},{y + r * 2} C{x - r},{y + r * 3} {x + r},{y + r * 3} {x + r},{y + r * 2} C{x + r},{y + r * 1.5} {x + r * .3},{y + r} {x},{y}Z', WATER, 3.5)
b += T(400, 450, 'A steel lid held up: drops hang on its underside', 's')
put(U, 'spot.0', b + title('Drops under a lid'))

# ---- saucepan turned over: copper base
U = 'sci.chemistry.bonds.L4'
b = rect(0, 450, 800, 150, '#e8c58f', 0, 0) + line([(0, 450), (800, 450)], 5)
b += path('M190,450 L190,290 L610,290 L610,450Z', '#c9d2da', 5) + ell(400, 290, 210, 50, '#aeb8c2', 5) + ell(400, 290, 210, 50, 'none', 0)
b += ell(400, 290, 150, 30, '#c87a4a', 4) + ell(400, 290, 110, 20, '#d98d5a', 2.5)
b += path('M610,370 L700,370 C720,370 720,395 700,395 L610,395', '#2e3347', 5)
b += T(400, 520, 'A steel saucepan turned over: its base is reddish copper', 's')
put(U, 'spot.3', b + title('Copper under steel'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

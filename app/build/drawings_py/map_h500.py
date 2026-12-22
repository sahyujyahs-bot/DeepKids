"""Code-drawn single objects, set-ups and diagrams (batch h500): 'Spot it around you' and step pictures.
Made-up illustrations in the flat house look (bold ink outline, flat colour); no people, no lifelike animals.
python3 app/build/drawings_py/map_h500.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

W, CREAM, ORG, RED, YEL, BLUE, GREEN = '#ffffff', '#fff6e0', '#f28c28', '#e8593b', '#f6c744', '#4aa3df', '#5fae4a'
STEEL, WOOD, BROWN, SKY, NIGHT = '#c9ced6', '#c9955a', '#a0693a', '#bfe3f5', '#1f2a5c'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 40, s, 't')
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def C(x, y, r, f, sw=4, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {extra}/>'
def E(x, y, rx, ry, f, sw=4, rot=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})" {extra}/>'
def P(ps, f, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def D(d, f='none', sw=4, extra=''): return f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def Stk(d, col, w): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def Ln(ps, col=INK, w=4, dash=None): return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arrow(x1, y1, x2, y2, col=INK, w=4):
    a = math.atan2(y2 - y1, x2 - x1); L = 16
    h = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return Ln([(x1, y1), (x2 - 8 * math.cos(a), y2 - 8 * math.sin(a))], col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def sparkle(x, y, s=14, col=YEL): return P([(x, y - s), (x + s * .28, y - s * .28), (x + s, y), (x + s * .28, y + s * .28), (x, y + s), (x - s * .28, y + s * .28), (x - s, y), (x - s * .28, y - s * .28)], col, 3)

# ---------- ISI mark on a pressure cooker ----------
body = R(0, 500, 800, 100, '#e9d9b0', 0, 0) + E(400, 500, 250, 22, '#d9c79a', 0)
body += R(150, 305, 70, 36, '#6b4a3a', 10) + R(580, 305, 70, 36, '#6b4a3a', 10)
body += R(230, 250, 340, 245, STEEL, 20)
body += D('M215,255 Q215,195 300,185 L500,185 Q585,195 585,255 Z', '#dfe3e9')
body += R(215, 245, 370, 20, '#aab1bd', 8)
body += R(385, 150, 30, 36, '#444b5c', 6) + R(370, 132, 60, 22, '#6b7488', 8)
body += R(330, 164, 24, 24, '#e8593b', 5, 3.5)
body += Ln([(250, 280), (250, 460)], W, 6) if False else ''
body += E(400, 375, 82, 46, W, 5) + E(400, 375, 70, 36, 'none', 2.5)
body += f'<text x="400" y="391" text-anchor="middle" style="font:800 46px sans-serif;fill:{INK}">ISI</text>'
body += arrow(180, 160, 335, 335, RED, 5) + T(160, 130, 'The ISI mark', 't')
body += T(400, 560, 'A steel pressure cooker, seen from the front', 's')
put('sci.materials.testing-materials.L3', 'spot.3', body + title('Look for the mark'))

# ---------- kabadiwala shop ----------
def newspapers(x, y):
    b = ''
    for i, (dx, w) in enumerate(((0, 120), (6, 112), (-4, 124), (4, 116), (-2, 120))):
        b += R(x + dx, y - 26 * (i + 1), w, 26, '#f2eddc', 3, 3.5) + Ln([(x + dx + 12, y - 26 * (i + 1) + 9), (x + dx + w - 12, y - 26 * (i + 1) + 9)], '#a8a39a', 2.5) + Ln([(x + dx + 12, y - 26 * (i + 1) + 17), (x + dx + w - 30, y - 26 * (i + 1) + 17)], '#a8a39a', 2.5)
    return b + Ln([(x + 36, y - 130), (x + 36, y)], '#a0693a', 4) + Ln([(x + 84, y - 130), (x + 84, y)], '#a0693a', 4)
def bottle(x, y, f, h=90, w=26, cap='#444b5c'):
    return R(x - w / 2, y - h, w, h, f, 8, 3.5) + R(x - 7, y - h - 24, 14, 26, f, 4, 3.5) + R(x - 9, y - h - 30, 18, 9, cap, 3, 3) + Ln([(x - w / 2 + 6, y - h + 14), (x - w / 2 + 6, y - 14)], W, 3)
def can(x, y, w=44, h=54, f=STEEL):
    return R(x - w / 2, y - h, w, h, f, 6, 3.5) + Ln([(x - w / 2, y - h + 12), (x + w / 2, y - h + 12)], INK, 2.5) + Ln([(x - w / 2, y - 12), (x + w / 2, y - 12)], INK, 2.5)
def pot(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + R(-70, -20, 140, 14, '#8a8f9a', 5, 3.5) + R(-48, -92, 96, 78, '#aab1bd', 14) + R(-60, -100, 120, 14, STEEL, 6) + R(-86, -70, 22, 12, '#8a8f9a', 4, 3.5) + R(64, -70, 22, 12, '#8a8f9a', 4, 3.5) + '</g>')
body = R(0, 0, 800, 430, '#e8c9a0', 0, 0) + R(0, 430, 800, 170, '#b8a88a', 0, 0)
for x in range(0, 800, 100): body += Ln([(x, 0), (x, 430)], '#d8b88a', 2.5)
body += Ln([(0, 430), (800, 430)], INK, 4)
# hanging scale (beam)
body += Ln([(400, 70), (400, 120)], INK, 4) + C(400, 62, 8, YEL, 3.5) + R(300, 120, 200, 10, '#6b7488', 5, 3.5) + C(400, 125, 7, STEEL, 3)
body += Ln([(310, 130), (290, 215)], INK, 3) + Ln([(310, 130), (340, 215)], INK, 3) + D('M280,215 Q315,255 350,215 Z', STEEL, 4)
body += Ln([(490, 130), (470, 215)], INK, 3) + Ln([(490, 130), (520, 215)], INK, 3) + D('M460,215 Q495,255 530,215 Z', STEEL, 4)
body += newspapers(60, 500) + T(120, 545, 'Paper', 's')
body += ''.join(bottle(x, 500, c, h) for x, c, h in ((250, '#7bbf6a', 84), (285, '#a8794a', 92), (320, '#7bbf6a', 80), (355, '#e9edf2', 90))) + T(305, 545, 'Glass', 's')
body += can(480, 500) + can(530, 500, 44, 54, '#d9c79a') + can(505, 446)  + T(505, 545, 'Tin', 's')
body += pot(630, 500, .8) + T(630, 545, 'Pot', 's')
body += ''.join(bottle(x, 500, c, h, 28, '#e8593b') for x, c, h in ((715, '#bfe3f5', 74), (758, '#9ad9e8', 84))) + T(737, 545, 'Plastic', 's')
body += T(400, 285, 'A weighing scale and sorted piles', 's')
put('sci.materials.sorting-materials.L3', 'spot.0', body + title('A kabadiwala shop'))

# ---------- railway track with a magnet ----------
body = R(0, 70, 800, 530, '#b9b4a6', 0, 0)
rnd = random.Random(2)
for _ in range(220): body += f'<circle cx="{rnd.randint(8, 792)}" cy="{rnd.randint(78, 592)}" r="{rnd.randint(3, 6)}" fill="{rnd.choice(["#d4cfc2", "#9a9588", "#c8c2b3"])}"/>'
for x in range(40, 800, 80): body += R(x, 90, 46, 260, '#8a6a4a', 4)
body += R(0, 140, 800, 26, '#8c93a3', 5) + R(0, 140, 800, 8, '#c5cad6', 0, 0) + R(0, 270, 800, 26, '#8c93a3', 5) + R(0, 270, 800, 8, '#c5cad6', 0, 0)
body += T(120, 125, 'steel rail', 't')
# horseshoe magnet pointing up toward the rail
mx, my = 400, 500
mg = f'M{mx-70},{my-60} L{mx-70},{my} A70,70 0 0 0 {mx+70},{my} L{mx+70},{my-60}'
body += Stk(mg, INK, 44) + Stk(mg, RED, 30)
body += R(mx - 92, my - 100, 44, 40, STEEL, 4) + R(mx + 48, my - 100, 44, 40, STEEL, 4)
body += arrow(mx, my - 115, mx, 305, BLUE, 5) + T(mx + 20, my - 195, 'pulls on the rail', 's', 'start')
body += T(mx + 112, my + 10, 'magnet', 's', 'start')
put('sci.materials.magnetic-materials.L3', 'spot.4', body + title('A magnet at the edge of a railway track') + T(400, 588, 'Seen from above (made-up picture)', 's'))

# ---------- kolam on a doorstep ----------
body = R(0, 70, 800, 530, '#7a6a5a', 0, 0) + R(0, 70, 800, 90, '#a0693a', 0, 0) + R(0, 150, 800, 14, '#8a5a30', 0, 0) + Ln([(0, 160), (800, 160)], INK, 4)
rnd = random.Random(4)
for _ in range(160): body += f'<circle cx="{rnd.randint(8, 792)}" cy="{rnd.randint(172, 592)}" r="{rnd.randint(2, 4)}" fill="#8f7f6e"/>'
kc, ky = 400, 355
ring = lambda n, r, a0=0: [(kc + r * math.cos(a0 + 2 * math.pi * i / n), ky + r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]
kol = ''
for i in range(8):
    a = 2 * math.pi * i / 8
    kol += f'<ellipse cx="{kc + 70 * math.cos(a):.1f}" cy="{ky + 70 * math.sin(a):.1f}" rx="42" ry="19" transform="rotate({math.degrees(a):.1f} {kc + 70 * math.cos(a):.1f} {ky + 70 * math.sin(a):.1f})" fill="none" stroke="{W}" stroke-width="6"/>'
kol += f'<circle cx="{kc}" cy="{ky}" r="22" fill="none" stroke="{W}" stroke-width="6"/><circle cx="{kc}" cy="{ky}" r="8" fill="{W}"/>'
for r, n, a0, dr in ((122, 16, 0, 6), (148, 32, 0, 5)):
    for x, y in ring(n, r, a0): kol += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{dr}" fill="{W}"/>'
kol += f'<circle cx="{kc}" cy="{ky}" r="135" fill="none" stroke="{W}" stroke-width="5"/>'
body += kol + T(400, 125, 'The doorstep', 's') + T(400, 592, 'A kolam: white lines and dots, seen from above', 's')
put('sci.mind.thinking-and-memory.L3', 'spot.4', body + title('A kolam at dawn'))

# ---------- bathroom shelf: four materials ----------
body = R(0, 70, 800, 530, '#cfe8f0', 0, 0)
for x in range(0, 800, 80): body += Ln([(x, 70), (x, 600)], '#a9cfdc', 3)
for y in range(70, 600, 80): body += Ln([(0, y), (800, y)], '#a9cfdc', 3)
body += R(30, 430, 740, 34, WOOD, 6) + R(60, 464, 24, 50, '#8a6a4a', 3) + R(716, 464, 24, 50, '#8a6a4a', 3)
# towel (cotton): folded
body += R(60, 345, 160, 85, '#f4d9e0', 12) + ''.join(Ln([(60, y), (220, y)], '#e89ab0', 4) for y in (368, 392)) + Ln([(70, 354), (70, 424)], '#f0c4d0', 3) + Ln([(60, 408), (220, 408)], '#d98aa0', 2.5) if False else ''
body += R(60, 340, 160, 90, '#f4d9e0', 12) + Ln([(60, 372), (220, 372)], '#e89ab0', 5) + Ln([(60, 398), (220, 398)], '#e89ab0', 5)
# chappal (rubber) side view: sole, strap
body += D('M262,430 L262,412 Q270,400 330,400 L410,404 Q432,410 436,430 Z', '#3b6ea8', 4) + Ln([(270, 422), (428, 424)], '#8fb4e0', 3)
body += Stk('M310,404 Q340,365 365,404', INK, 14) + Stk('M310,404 Q340,365 365,404', YEL, 7)
# steel tumbler
body += D('M470,430 L480,345 L560,345 L570,430 Z', STEEL, 4) + R(474, 345, 92, 10, '#aab1bd', 4) + Ln([(490, 360), (496, 420)], W, 4)
# plastic bucket with handle
body += D('M610,432 L622,330 L742,330 L752,432 Z', '#4aa3df', 4) + R(618, 322, 130, 14, '#3a8ec8', 5, 4) + Stk('M626,326 Q680,250 738,326', INK, 5) + Ln([(640, 345), (646, 415)], W, 4)
for x, s in ((140, 'cotton towel'), (350, 'rubber chappal'), (520, 'steel tumbler'), (682, 'plastic bucket')): body += T(x, 500 if False else 545, s, 's')
body += T(400, 105, 'Four materials on one shelf', 's')
put('sci.materials.properties.L3', 'spot.8', body + title('A bathroom shelf'))

# ---------- zero on a ten rupee note ----------
body = R(110, 160, 580, 290, '#c9a27a', 18, 5) + R(130, 180, 540, 250, 'none', 12, 3.5)
body += E(555, 305, 80, 80, '#e0bf9a', 3.5) + E(555, 305, 56, 56, 'none', 2.5)
body += f'<text x="215" y="355" text-anchor="middle" style="font:800 150px sans-serif;fill:{INK};paint-order:stroke;stroke:#e8cfae;stroke-width:6px">1</text>'
body += f'<text x="345" y="355" text-anchor="middle" style="font:800 150px sans-serif;fill:{INK};paint-order:stroke;stroke:#e8cfae;stroke-width:6px">0</text>'
body += f'<ellipse cx="345" cy="310" rx="66" ry="86" fill="none" stroke="{RED}" stroke-width="7"/>' + arrow(345, 130, 345, 205, RED, 5)
body += T(345, 118, 'This is the zero', 't') + T(215, 405, 'ten rupees', 's') + T(555, 420, 'a made-up note', 's')
put('sci.nothing-and-forever.zero.L5', 'spot.0', body + title('Zero in your pocket'))

# ---------- nose ring close-up ----------
body = R(0, 70, 800, 530, '#3a2f4a', 0, 0)
body += Stk('M210,330 A190,190 0 1 0 590,330 A190,190 0 1 0 210,330', INK, 58) + Stk('M210,330 A190,190 0 1 0 590,330 A190,190 0 1 0 210,330', '#f1b92f', 44)
body += Stk('M260,210 A190,190 0 0 1 380,150', '#fff3b0', 12)
body += C(400, 140, 44, '#e8593b', 5) + C(400, 140, 26, '#f58a73', 3) + Ln([(380, 125), (396, 115)], W, 5)
for x, y, s in ((560, 200, 30), (250, 440, 22), (590, 440, 18), (210, 220, 16), (640, 330, 14)): body += sparkle(x, y, s, '#fff3b0')
body += T(400, 594, 'A gold nose ring, much bigger than life', 's')
put('sci.chemistry.bonds.L3', 'spot.2', body + title('Something that sparkles'))

# ---------- small white mushrooms in wet grass ----------
def mush(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})">' + D('M-12,0 L-9,-50 L9,-50 L12,0 Z', '#f6efe0', 4) + D('M-52,-48 Q-52,-110 0,-110 Q52,-110 52,-48 Q0,-38 -52,-48 Z', W, 4) + Ln([(-30, -92), (-14, -102)], '#e5dccb', 4) + '</g>')
body = R(0, 70, 800, 530, '#cfe3b4', 0, 0) + R(0, 330, 800, 270, '#7bbf55', 0, 0) + Ln([(0, 330), (800, 330)], INK, 0)
rnd = random.Random(8)
for _ in range(90):
    x, y = rnd.randint(0, 800), rnd.randint(335, 595); h = rnd.randint(30, 70)
    body += Ln([(x, y), (x + rnd.randint(-10, 10), y - h)], rnd.choice(['#3f8a3a', '#5fae4a', '#4a9a40']), 5)
for x, y, s in ((160, 480, .9), (330, 520, 1.3), (480, 450, .7), (610, 510, 1.1), (730, 440, .6), (90, 560, .6)): body += mush(x, y, s)
for x, y in ((250, 400), (560, 390), (410, 560), (690, 580)): body += E(x, y, 6, 9, '#bfe3f5', 3)
body += T(400, 140, 'Small white mushrooms in wet grass', 's')
put('sci.what-is-life.cells.L3', 'spot.7', body + title('After the rain'))


def leafp(x, y, rot, s=1, f=GREEN):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + D('M0,0 C-28,-4 -34,-34 -14,-52 C-8,-58 -2,-62 0,-80 C2,-62 8,-58 14,-52 C34,-34 28,-4 0,0Z', f, 3.5) + Ln([(0, -4), (0, -50)], '#3f8a3a', 2.5) + '</g>'
def heart(x, y, rot, s=1, f=GREEN):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + D('M0,0 C-30,-20 -32,-52 -14,-56 C-6,-58 0,-52 0,-46 C0,-52 6,-58 14,-56 C32,-52 30,-20 0,0Z', f, 3.5) + '</g>'
def worm(d, col='#d98a8a'):
    return Stk(d, INK, 30) + Stk(d, col, 22) + f'<path d="{d}" fill="none" stroke="#a85a5a" stroke-width="22" stroke-dasharray="3 11" opacity=".7"/>'

# ---------- peepal sapling in a brick wall ----------
body = R(0, 70, 800, 530, '#c9684a', 0, 0)
for r, y in enumerate(range(70, 600, 53)):
    body += Ln([(0, y), (800, y)], '#7a3a2a', 4)
    for x in range((r % 2) * 60 - 120, 800, 120): body += Ln([(x, y), (x, y + 53)], '#7a3a2a', 4)
body += Ln([(300, 600), (322, 540), (296, 500), (330, 440), (312, 400), (340, 360)], INK, 13) + Ln([(300, 600), (322, 540), (296, 500), (330, 440), (312, 400), (340, 360)], '#3b2a2a', 7)
body += Stk('M340,362 C335,300 360,260 400,230', INK, 12) + Stk('M340,362 C335,300 360,260 400,230', '#7a9a4a', 6)
body += Stk('M352,312 C390,320 420,300 450,290', INK, 8) + Stk('M352,312 C390,320 420,300 450,290', '#7a9a4a', 4)
body += leafp(400, 230, 5, 1.3) + leafp(450, 290, 70, 1.1) + leafp(350, 300, -65, 1.0) + leafp(336, 372, -30, .6, '#7bbf55')
body += arrow(600, 200, 380, 330, INK, 4) + T(640, 170, 'A crack, and a', 's') + T(640, 195, 'young peepal tree', 's')
put('sci.forces.push-and-pull.L3', 'spot.6', body + title('A plant that pushes') + T(400, 592, 'Seen close up on an old brick wall', 's'))

# ---------- tulsi in a clay pot on a balcony ----------
body = R(0, 70, 800, 530, SKY, 0, 0) + R(0, 440, 800, 160, '#d9d2c0', 0, 0) + Ln([(0, 440), (800, 440)], INK, 4)
body += R(0, 320, 800, 14, '#8c93a3', 4) + ''.join(R(x, 334, 12, 106, '#8c93a3', 3) for x in range(10, 800, 70)) + R(0, 300, 800, 20, '#6b7488', 5)
stems = [(400, 360), (370, 380), (430, 380)]
for sx, sy in ((400, 420), (385, 420), (415, 420), (400, 420)):
    pass
body += Stk('M400,430 L400,215', INK, 14) + Stk('M400,430 L400,215', '#5a8a3a', 8)
for a in (-1, 1):
    body += Stk(f'M400,380 L{400 + a * 70},300', INK, 10) + Stk(f'M400,380 L{400 + a * 70},300', '#5a8a3a', 5)
    body += Stk(f'M400,330 L{400 + a * 40},240', INK, 10) + Stk(f'M400,330 L{400 + a * 40},240', '#5a8a3a', 5)
for x, y, rot in ((400, 205, 0), (366, 232, -40), (434, 232, 40), (370, 300, -55), (430, 300, 55), (330, 290, -65), (470, 290, 65), (440, 350, 70), (360, 350, -70), (395, 270, -25), (405, 280, 25), (340, 330, -70), (462, 340, 75)):
    body += E(x, y, 15, 22, '#6fbf4a', 3.5, rot)
for x, y in ((400, 190), (362, 208), (440, 208)): body += E(x, y - 8, 5, 18, '#8a4fb3', 3)
body += D('M310,430 L320,540 Q400,570 480,540 L490,430 Z', '#c8683a', 4.5) + R(300, 418, 200, 26, '#d9784a', 6, 4.5) + Ln([(335, 470), (340, 520)], '#e89a6a', 5)
body += T(620, 380, 'tulsi', 't') + arrow(600, 385, 495, 405, INK, 4)
put('sci.classification.sorting-living-things.L3', 'spot.2', body + title('Tulsi in a clay pot') + T(400, 592, 'on a balcony', 's'))

# ---------- mangrove roots in mud ----------
body = R(0, 70, 800, 300, SKY, 0, 0) + R(0, 360, 800, 240, '#8a6a4a', 0, 0) + Ln([(0, 360), (800, 360)], INK, 4)
body += D('M0,420 Q200,400 400,430 Q600,455 800,420 L800,470 Q600,500 400,475 Q200,450 0,470 Z', '#7fb8c8', 3)
rnd = random.Random(3)
trunks = ((250, 300), (560, 315))
for tx, ty in trunks:
    body += D(f'M{tx-20},{ty} L{tx-16},{ty-80} L{tx+16},{ty-80} L{tx+20},{ty} Z', '#6b4a3a', 4.5)
    for dx in (-110, -60, 0, 55, 105):
        x2 = tx + dx
        body += Stk(f'M{tx + dx * .12},{ty - 20} Q{tx + dx * .6},{ty - 30} {x2},475', INK, 13) + Stk(f'M{tx + dx * .12},{ty - 20} Q{tx + dx * .6},{ty - 30} {x2},475', '#8a5a3a', 7)
    for cx, cy, r in ((tx - 70, ty - 125, 52), (tx, ty - 150, 62), (tx + 70, ty - 125, 52), (tx - 25, ty - 100, 40), (tx + 30, ty - 100, 40)): body += C(cx, cy, r, '#4f9a45', 4)
for x in (80, 150, 330, 420, 480, 680, 740, 380, 600): body += R(x, 490 + rnd.randint(-20, 30), 10, 60, '#6b4a3a', 3, 3.5) if False else R(x, 505 + (x % 40) - 20, 9, 44, '#6b4a3a', 3, 3)
body += T(30, 330, 'stilt roots', 't', 'start')
body += arrow(90, 345, 175, 400, INK, 3.5) + T(400, 570, 'thin roots poking up out of the mud', 's') + arrow(400, 548, 380, 530, INK, 3.5)
put('sci.habitats.habitats.L3', 'spot.4', body + title('Mangrove roots in mud'))

# ---------- open cotton boll ----------
body = R(0, 70, 800, 530, '#cfe3f5', 0, 0)
body += Stk('M400,600 C400,500 395,420 400,330', INK, 20) + Stk('M400,600 C400,500 395,420 400,330', '#5a8a3a', 12)
def cleaf(x, y, rot, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + D('M0,0 L-30,-10 L-46,-34 L-24,-34 L-30,-62 L-8,-52 L0,-84 L8,-52 L30,-62 L24,-34 L46,-34 L30,-10 Z', '#5fae4a', 4) + '</g>'
body += Stk('M398,520 L300,470', INK, 12) + Stk('M398,520 L300,470', '#5a8a3a', 6) + cleaf(300, 470, -80, 1.3)
body += Stk('M400,460 L510,410', INK, 12) + Stk('M400,460 L510,410', '#5a8a3a', 6) + cleaf(510, 410, 80, 1.3)
# boll: brown husk with four lobes and white fluff
body += D('M345,340 L330,290 L372,310 L400,262 L428,310 L470,290 L455,340 Z', '#7a5a3a', 4.5)
for x, y, r in ((372, 258, 36), (430, 258, 36), (400, 222, 38), (350, 296, 32), (450, 296, 32), (400, 285, 36)): body += C(x, y, r, W, 4)
body += D('M355,350 Q400,375 445,350 L455,332 L345,332 Z', '#8a6a4a', 4.5)
for x, y in ((372, 250), (425, 245), (400, 285), (360, 292)): body += Stk(f'M{x-12},{y} Q{x},{y-10} {x+12},{y}', '#d9d2c0', 3)
body += T(600, 220, 'soft white fibres', 's') + arrow(560, 230, 470, 250, INK, 3.5) + T(200, 330, 'dry brown husk', 's') + arrow(250, 340, 340, 335, INK, 3.5)
put('sci.what-is-life.cells.L3', 'spot.6', body + title('An open cotton boll'))

# ---------- money plant on a window grill ----------
body = R(0, 70, 800, 530, '#e5d8c0', 0, 0) + '<g transform="translate(0 -45)">' + R(130, 120, 540, 400, '#9ad2e6', 6, 5) + R(130, 120, 540, 400, 'none', 6, 8)
for x in range(180, 670, 70): body += R(x - 7, 120, 14, 400, '#4a5060', 3, 3.5)
for y in (230, 340, 450): body += R(130, y - 6, 540, 12, '#4a5060', 3, 3.5)
body += R(110, 520, 580, 24, '#b9ad94', 4)
body += D('M330,540 L340,600 L460,600 L470,540 Z', '#6aa0c8', 4) + R(322, 524, 156, 22, '#7ab0d8', 5, 4)
vine = 'M400,526 C380,480 440,470 430,430 C420,390 340,380 350,340 C360,300 440,300 430,250 C420,200 360,190 380,150'
body += Stk(vine, INK, 9) + Stk(vine, '#5a8a3a', 4.5)
for x, y, r, s in ((395, 480, -50, .9), (440, 450, 60, .9), (372, 395, -60, .9), (345, 350, -80, .8), (420, 310, 50, .9), (366, 275, -60, .9), (432, 240, 60, .9), (390, 200, -45, .8), (382, 150, 10, .8)):
    body += heart(x, y, r, s, '#6fbf4a') + f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-4,-14 C-14,-22 -14,-38 -8,-44 C-2,-30 4,-26 6,-20Z" fill="#f2e68a" opacity=".85"/></g>'
body += '</g>' + T(620, 560, 'money plant', 't', 'middle')
put('sci.plants.plant-variety.L3', 'spot.1', body + title('A climber on a window grill'))

# ---------- dewy web between hibiscus flowers ----------
def hibiscus(x, y, rot=0, s=1):
    b = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    for i in range(5):
        b += E(0, -42, 30, 44, RED, 4, 72 * i if False else 0, f'transform="rotate({72 * i})"') if False else f'<g transform="rotate({72 * i})">' + E(0, -42, 30, 44, RED, 4) + '</g>'
    b += C(0, 0, 10, '#a82a1a', 3) + Stk('M0,0 L40,-34', INK, 7) + Stk('M0,0 L40,-34', YEL, 3.5) + C(40, -34, 6, YEL, 2.5)
    return b + '</g>'
body = R(0, 70, 800, 530, '#d9ecc8', 0, 0)
for x, y, r in ((60, 160, -30), (90, 520, 40), (740, 170, 20), (730, 490, -20)): body += leafp(x, y, r, 1.7, '#4f9a45') if False else E(x, y, 60, 28, '#4f9a45', 4, r)
body += hibiscus(110, 300, -20, 1.5) + hibiscus(695, 330, 15, 1.4)
cx, cy = 400, 340
for i in range(14):
    a = math.pi * 2 * i / 14
    body += Ln([(cx, cy), (cx + 215 * math.cos(a), cy + 215 * math.sin(a))], '#6b7488', 3)
for k in range(1, 9):
    r = 24 * k; pp = [(cx + r * math.cos(math.pi * 2 * i / 14 + .0), cy + r * math.sin(math.pi * 2 * i / 14)) for i in range(14)]
    body += Ln(pp + [pp[0]], '#6b7488', 2.5)
rnd = random.Random(6)
for k in range(1, 9):
    for i in range(14):
        if rnd.random() < .55:
            a = math.pi * 2 * (i + .5) / 14; r = 24 * k * .98
            body += C(cx + r * math.cos(a), cy + r * math.sin(a), 4.5, '#e6f6ff', 2)
body += Ln([(110, 300), (cx - 215, cy)], '#6b7488', 3) if False else ''
body += T(400, 592, 'Tiny drops of dew on a spider web', 's')
put('sci.animals.invertebrates.L3', 'spot.3', body + title('A web between hibiscus flowers'))

# ---------- cloth label inside a shirt collar ----------
body = R(0, 70, 800, 530, '#e5d8c0', 0, 0)
body += D('M60,210 L250,130 L550,130 L740,210 L700,440 L100,440 Z', '#4a7ec8', 5)
body += E(400, 215, 165, 62, '#e5d8c0', 5) + Stk('M240,250 Q400,330 560,250', INK, 62) + Stk('M240,250 Q400,330 560,250', '#35629f', 52)
body += R(305, 262, 190, 104, W, 6, 4)
body += T(400, 296, 'MADE IN INDIA', 's') + T(400, 322, '100% cotton', 's') + T(400, 348, 'Size  M', 's')
body += T(400, 520, 'the label sewn inside the back of the collar', 's') + T(400, 105, 'A small cloth label', 's')
put('sci.india.government-and-rights.L3', 'spot.3', body + title('Where was it made?'))

# ---------- fireflies blinking in dark bushes ----------
body = R(0, 70, 800, 530, '#141a3a', 0, 0)
rnd = random.Random(9)
for _ in range(40): body += f'<circle cx="{rnd.randint(10, 790)}" cy="{rnd.randint(80, 250)}" r="{rnd.choice([1.5, 2, 2.5])}" fill="#dfe6ff"/>'
for x, y, r in ((60, 470, 90), (170, 500, 100), (300, 490, 80), (440, 510, 110), (580, 480, 90), (700, 500, 100), (240, 420, 70), (520, 420, 70), (400, 430, 60), (120, 420, 60), (650, 420, 60)):
    body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{rnd.choice(["#1f3a2a", "#244a32", "#1a3326"])}" stroke="{INK}" stroke-width="4"/>'
for x, y in ((130, 380), (250, 330), (330, 400), (440, 350), (520, 300), (600, 380), (700, 340), (200, 450), (380, 300), (560, 440), (110, 300), (460, 470), (650, 460), (290, 470)):
    body += f'<circle cx="{x}" cy="{y}" r="20" fill="#d8ff6a" opacity=".25"/><circle cx="{x}" cy="{y}" r="11" fill="#d8ff6a" opacity=".5"/><circle cx="{x}" cy="{y}" r="5" fill="#f4ffb0"/>'
body += T(400, 592, 'Tiny green lights blinking in the dark', 's')
put('sci.animals.invertebrates.L3', 'spot.8', body + title('Fireflies at night'))

# ---------- earthworms ----------
def pavers(col='#b9b4a6', gap='#8a8576'):
    b = R(0, 70, 800, 530, gap, 0, 0)
    for j, y in enumerate(range(80, 600, 130)):
        for i, x in enumerate(range(-60 + (j % 2) * 90, 800, 180)): b += R(x + 5, y, 170, 120, col, 10, 3.5)
    return b
def puddle(x, y, rx, ry): return E(x, y, rx, ry, '#7fb8d8', 3.5) + Stk(f'M{x-rx*.5},{y-ry*.2} Q{x},{y-ry*.5} {x+rx*.3},{y-ry*.35}', '#d9f0fa', 4)
body = pavers('#a9a69b', '#6f6b5e') + puddle(190, 190, 90, 36) + puddle(620, 470, 100, 40)
body += worm('M90,330 C170,280 230,380 330,330 C400,300 430,360 470,330') + worm('M440,150 C520,110 560,200 650,150 C700,125 730,170 760,150', '#c9807f') + worm('M180,520 C240,470 300,560 380,500 C420,470 450,520 500,510')
put('sci.animals.animal-bodies.L3', 'spot.2', body + title('Earthworms on a wet path') + T(400, 592, 'paving stones after rain', 's'))
body = R(0, 70, 800, 530, '#8a8576', 0, 0) + R(0, 120, 800, 360, '#b9b4a6', 0, 0) + Ln([(0, 120), (800, 120)], INK, 4) + Ln([(0, 480), (800, 480)], INK, 4)
for x in range(0, 800, 200): body += Ln([(x, 120), (x, 480)], '#8a8576', 4)
body += puddle(170, 400, 100, 40) + puddle(560, 220, 90, 34) + puddle(690, 420, 70, 28)
body += worm('M60,250 C140,200 200,290 300,240 C360,215 380,260 420,250') + worm('M420,340 C500,300 540,380 620,330 C660,305 700,340 740,320', '#c9807f') + worm('M250,170 C300,150 330,190 380,170', '#d98a8a')
put('sci.animals.invertebrates.L3', 'spot.2', body + title('Earthworms on a wet footpath') + T(400, 540, 'a footpath with puddles', 's'))
body = R(0, 70, 800, 530, '#9a9486', 0, 0)
rnd = random.Random(11)
for _ in range(200): body += f'<circle cx="{rnd.randint(5, 795)}" cy="{rnd.randint(75, 595)}" r="{rnd.randint(2, 5)}" fill="{rnd.choice(["#b9b4a6", "#7f7a6c"])}"/>'
body += puddle(620, 480, 110, 40) + D('M120,420 C180,330 330,300 470,360 C340,400 230,440 120,420 Z', '#5fae4a', 4.5) + Stk('M130,415 C230,385 340,355 460,360', '#3f8a3a', 4)
body += worm('M250,200 C330,160 380,250 470,200 C540,165 590,230 660,190')
body += T(400, 592, 'a wet path, a fallen leaf and a worm', 's')
put('sci.body.how-we-breathe.L3', 'spot.5', body + title('An earthworm on a wet path'))

# ---------- helpers: ants (seen from above), stars ----------
def ant_top(x, y, rot=0, s=1, col='#6b3a2a'):
    b = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    for sg in (-1, 1):
        for lx, dx in ((-6, -14), (2, 0), (10, 14)):
            b += Ln([(lx, 0), (lx + dx * .4, sg * 20), (lx + dx, sg * 34)], INK, 3.5)
        b += Ln([(26, sg * 4), (40, sg * 14), (52, sg * 10)], INK, 3)
    b += E(-34, 0, 24, 15, col, 3.5) + E(-2, 0, 14, 10, col, 3.5) + E(22, 0, 11, 10, col, 3.5)
    return b + '</g>'
def stars(n, seed, y0=75, y1=300, col='#dfe6ff'):
    rnd = random.Random(seed)
    return ''.join(f'<circle cx="{rnd.randint(10, 790)}" cy="{rnd.randint(y0, y1)}" r="{rnd.choice([1.5, 2, 2.5])}" fill="{col}"/>' for _ in range(n))

# ---------- ants carrying a dead beetle ----------
body = R(0, 70, 800, 530, '#c9a876', 0, 0)
rnd = random.Random(12)
for _ in range(170): body += f'<circle cx="{rnd.randint(5, 795)}" cy="{rnd.randint(75, 595)}" r="{rnd.randint(2, 5)}" fill="{rnd.choice(["#b8935f", "#d9bb8a", "#a98450"])}"/>'
bx, by = 400, 330
for sg in (-1, 1):
    for dx in (-48, 0, 48): body += Ln([(bx + dx, by), (bx + dx + 14, by + sg * 62), (bx + dx - 6, by + sg * 92)], INK, 6)
body += E(bx, by, 100, 64, '#2f4a6a', 5) + Ln([(bx - 100, by), (bx + 100, by)], INK, 4) + E(bx + 104, by, 34, 30, '#2f4a6a', 5) + E(bx - 40, by - 20, 30, 14, '#6a8ab0', 0, -10)
body += Ln([(bx + 126, by - 12), (bx + 160, by - 40)], INK, 4) + Ln([(bx + 126, by + 12), (bx + 160, by + 40)], INK, 4)
for ax, ay, ar in ((bx - 140, by - 30, 10), (bx - 135, by + 38, -20), (bx + 20, by - 105, 85), (bx + 120, by + 100, -110), (bx - 30, by + 112, -80)):
    body += ant_top(ax, ay, ar, 1.1)
body += ant_top(120, 520, 0, .9) + ant_top(230, 500, 15, .9)
body += T(400, 592, 'Ants carrying a dead beetle', 's')
put('sci.ecology.food-chains.L3', 'spot.3', body + title('Ants and a beetle, from above'))

# ---------- ant line on kitchen tile wall ----------
body = R(0, 70, 800, 530, W, 0, 0)
for x in range(0, 800, 100): body += Ln([(x, 70), (x, 600)], '#a9cfdc', 5)
for y in range(70, 600, 100): body += Ln([(0, y), (800, y)], '#a9cfdc', 5)
path = lambda t: (60 + 640 * t, 500 - 360 * t + 40 * math.sin(t * 9))
for i in range(15):
    t = i / 14; x, y = path(t); x2, y2 = path(t + .01)
    body += ant_top(x, y, math.degrees(math.atan2(y2 - y, x2 - x)) + 180, .38)
x, y = path(1.0); body += E(x + 20, y - 6, 12, 9, '#e8b45a', 3.5) + E(x + 40, y + 6, 8, 6, '#e8b45a', 3)
body += T(400, 592, 'Ants in a neat line on a kitchen wall', 's')
put('sci.animals.animals-around-us.L3', 'spot.6', body + title('One behind another'))

# ---------- turtles crawling up a beach at night ----------
def turtle(x, y, rot=0, s=1):
    b = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    for fx, fy, a in ((-34, -34, -35), (34, -34, 35), (-34, 34, 215), (34, 34, 145)):
        b += E(fx * 1.5, fy * 1.5, 38, 14, '#7a8a5a', 4, a if False else (-40 if fx * fy > 0 else 40))
    b += E(0, -66, 20, 22, '#7a8a5a', 4) + E(0, 0, 52, 64, '#6a7a4a', 4.5) + Ln([(-34, -24), (34, -24)], INK, 3) + Ln([(-38, 6), (38, 6)], INK, 3) + Ln([(-30, 36), (30, 36)], INK, 3) + Ln([(0, -50), (0, 56)], INK, 3)
    return b + '</g>'
body = R(0, 70, 800, 530, '#1f2a5c', 0, 0) + stars(30, 5, 75, 200) + C(660, 125, 32, '#fff3b0', 4)
body += D('M0,240 Q100,215 200,240 T400,240 T600,240 T800,240 L800,70 L0,70 Z', '#2a4a8a', 4) + Stk('M0,255 Q100,230 200,255 T400,255 T600,255 T800,255', '#9ad0f0', 3)
body += R(0, 262, 800, 340, '#5a5a6a', 0, 0) + Ln([(0, 262), (800, 262)], INK, 0)
for x, tr in ((190, 330), (400, 370), (610, 320)):
    body += Stk(f'M{x-24},{tr} L{x-24},262', '#4a4a58', 8) + Stk(f'M{x+24},{tr} L{x+24},262', '#4a4a58', 8)
body += turtle(190, 410, 180, .95) + turtle(400, 450, 180, 1.0) + turtle(610, 390, 180, .9)
body += T(400, 592, 'Turtle tracks lead up from the sea', 's')
put('sci.habitats.habitats.L3', 'spot.5', body + title('Turtles on a beach at night'))

# ---------- bats around a street light ----------
def bat(x, y, s=1, flip=1):
    return (f'<g transform="translate({x} {y}) scale({s * flip} {s})">' + D('M0,0 C14,-24 44,-26 66,-6 Q56,-10 50,0 Q42,-8 34,4 Q24,-4 12,10 Z', '#2a2a3a', 3.5) + D('M0,0 C-14,-24 -44,-26 -66,-6 Q-56,-10 -50,0 Q-42,-8 -34,4 Q-24,-4 -12,10 Z', '#2a2a3a', 3.5)
            + E(0, 4, 10, 15, '#2a2a3a', 3.5) + P([(-8, -10), (-6, -24), (-1, -12)], '#2a2a3a', 3) + P([(8, -10), (6, -24), (1, -12)], '#2a2a3a', 3) + '</g>')
body = R(0, 70, 800, 530, '#e8a07a', 0, 0) + R(0, 70, 800, 200, '#5a4a8a', 0, 0) + R(0, 270, 800, 130, '#c9788a', 0, 0) + R(0, 70, 800, 340, '#3b3a6a', 0, 0, 'fill-opacity=".55"')
body += R(0, 520, 800, 80, '#4a4a58', 0, 0)
body += R(190, 190, 20, 340, '#4a4a58', 4) + D('M200,190 Q200,125 270,118', 'none', 12, 'stroke-linecap="round"') if False else ''
body += Stk('M200,525 L200,170 Q200,130 270,125', INK, 16) + Stk('M200,525 L200,170 Q200,130 270,125', '#6b7488', 9)
body += D('M250,122 L300,122 L292,142 L258,142 Z', '#4a4a58', 4) + f'<polygon points="262,142 288,142 360,260 190,260" fill="#fff3b0" opacity=".28"/>' + E(275, 146, 14, 8, '#fff3b0', 3)
rnd = random.Random(14)
for _ in range(24): body += f'<circle cx="{rnd.randint(215, 340)}" cy="{rnd.randint(150, 250)}" r="2.5" fill="#fff3b0"/>'
for x, y, s, fl in ((330, 180, .8, 1), (230, 215, .9, -1), (400, 260, .7, 1), (170, 160, .75, -1), (300, 300, .8, -1), (470, 210, .6, 1)): body += bat(x, y, s, fl)
body += T(560, 150, 'Bats flying round', 's') + T(560, 178, 'a street light', 's') + T(400, 592, 'at dusk, where insects gather', 's')
put('sci.animals.animal-bodies.L3', 'spot.6', body + title('Bats at dusk'))

# ---------- glowing mushrooms on bamboo ----------
body = R(0, 70, 800, 530, '#0f1a1f', 0, 0)
for x, w in ((170, 70), (400, 80), (640, 70)):
    body += R(x - w / 2, 70, w, 530, '#2f5a3a', 0, 4)
    for y in (160, 300, 440, 580): body += R(x - w / 2 - 4, y, w + 8, 14, '#3f7a4a', 5, 3.5)
    body += Ln([(x - w / 4, 80), (x - w / 4, 590)], '#4a8a5a', 4)
def gmush(x, y, s=1):
    return (f'<circle cx="{x}" cy="{y - 14 * s}" r="{34 * s}" fill="#9aff8a" opacity=".22"/><circle cx="{x}" cy="{y - 14 * s}" r="{20 * s}" fill="#9aff8a" opacity=".35"/>'
            + f'<g transform="translate({x} {y}) scale({s})">' + R(-3, -26, 6, 28, '#d8ffc8', 2, 3) + D('M-12,-24 Q-12,-40 0,-40 Q12,-40 12,-24 Q0,-20 -12,-24 Z', '#c8ffb0', 3) + '</g>')
for x, y, s in ((150, 450, 1.4), (190, 470, 1.0), (230, 420, 1.2), (380, 350, 1.5), (420, 372, 1.0), (455, 330, 1.2), (630, 250, 1.4), (665, 275, 1.0), (610, 285, 1.0), (170, 210, 1.1), (420, 160, 1.0)): body += gmush(x, y, s)
body += T(400, 592, 'Tiny mushrooms glowing green on bamboo, in the dark', 's')
put('sci.light.living-light.L3', 'spot.2', body + title('Light from a fungus'))

# ---------- blue glowing foam on a dark beach ----------
body = R(0, 70, 800, 530, '#0c1633', 0, 0) + stars(60, 7, 75, 260) + R(0, 270, 800, 160, '#12224a', 0, 0) + R(0, 430, 800, 170, '#2a2a3a', 0, 0)
for k, (y, op) in enumerate(((290, .45), (330, .6), (375, .8))):
    d = f'M0,{y} Q100,{y-24} 200,{y} T400,{y} T600,{y} T800,{y}'
    body += Stk(d, '#4ad0ff', 14).replace('/>', f' opacity="{op * .35}"/>') + Stk(d, '#9ae8ff', 5).replace('/>', f' opacity="{op}"/>')
d = 'M0,430 Q100,405 200,430 T400,430 T600,430 T800,430'
body += Stk(d, '#4ad0ff', 26).replace('/>', ' opacity=".3"/>') + Stk(d, '#8fe6ff', 12).replace('/>', ' opacity=".8"/>') + Stk(d, '#e6fbff', 4)
rnd = random.Random(15)
for _ in range(45):
    x, y = rnd.randint(10, 790), rnd.randint(285, 425); body += f'<circle cx="{x}" cy="{y}" r="{rnd.choice([3, 4, 5])}" fill="#bff3ff" opacity=".85"/>'
body += T(400, 520, 'Blue light in the foam where waves break', 's') + T(400, 560, 'dark sand', 's')
put('sci.light.living-light.L3', 'spot.4', body + title('A glowing sea') + '')

# ---------- two notes passed after an 8-second wait ----------
def note(x, y, lines=3):
    b = R(x, y, 170, 200, '#fffbe8', 6, 4) + P([(x + 170, y), (x + 170, y + 36), (x + 134, y)], '#e8dcb0', 3)
    for i in range(lines): b += Stk(f'M{x+22},{y+60+i*42} Q{x+60},{y+48+i*42} {x+95},{y+60+i*42} T{x+148},{y+60+i*42}', '#6b7488', 4)
    return b
body = note(70, 220, 3) + note(560, 220, 2)
body += C(400, 320, 80, W, 5) + Stk('M400,320 L400,268', INK, 6) + Stk('M400,320 L440,340', INK, 6) + C(400, 320, 7, INK, 0) + R(385, 226, 30, 14, INK, 3, 3)
body += T(400, 440, 'wait 8 seconds', 't') + arrow(250, 300, 308, 300, INK, 5) + arrow(492, 300, 550, 300, INK, 5)
body += T(155, 450, 'three questions', 's') + T(645, 450, 'the answer', 's')
put('sci.sky.exploring-space.L5', 'setup.a2.3', body + title('Pass the note, then wait'))

# ---------- banana cut in two beside the table ----------
def banana_half(x, y, rot):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + D('M-90,-10 Q-30,40 70,-20 L78,-6 Q-20,64 -96,6 Z', '#f6d44a', 4.5) + E(72, -14, 8, 8, '#6b4a3a', 3) + '</g>'
body = banana_half(170, 300, -12) + banana_half(180, 420, 10) + T(170, 250, 'one banana,', 's') + T(170, 520, 'cut in two', 's')
body += R(340, 200, 410, 240, W, 8, 4) + Ln([(340, 280), (750, 280)], INK, 4) + Ln([(340, 360), (750, 360)], INK, 4) + Ln([(470, 200), (470, 440)], INK, 4) + Ln([(610, 200), (610, 440)], INK, 4)
for x, s in ((540, 'me'), (680, 'friend')): body += T(x, 252, s, 't')
for y, s in ((330, 'before'), (410, 'after')): body += T(405, y, s, 's')
for x, y, s in ((540, 330, '1'), (680, 330, '0'), (540, 410, '½'), (680, 410, '½')): body += T(x, y, s, 't')
body += T(545, 480, 'bananas each person has', 's')
put('sci.order-chaos.zero-sum.L4', 'setup.a2.2', body + title('Share a banana'))

# ---------- line graph with five points ----------
body = R(110, 110, 600, 430, W, 8, 4)
for i in range(1, 5): body += Ln([(110, 110 + i * 76), (710, 110 + i * 76)], '#a9cfdc', 3)
body += Ln([(150, 110), (150, 460), (690, 460)], INK, 5)
ptsg = [(210 + i * 112, y) for i, y in enumerate((395, 340, 300, 230, 180))]
body += Ln(ptsg, RED, 5) + ''.join(C(x, y, 11, YEL, 4) for x, y in ptsg)
for i, (x, y) in enumerate(ptsg): body += T(x, 492, f'Day {i + 1}', 's') + Ln([(x, 456), (x, 464)], INK, 3)
body += T(130, 140, 'easy', 's', 'end') + T(130, 456, 'hard', 's', 'end') + T(400, 575, 'How easy the kind act felt (an example)', 's')
put('sci.order-chaos.cause-and-effect.L4', 'setup.p1.2', body + title('Five days on a graph'))

# ---------- page with two sentences ----------
body = R(150, 90, 500, 480, '#fffbe8', 8, 4) + Ln([(190, 90), (190, 570)], RED, 4)
for y in range(150, 560, 38): body += Ln([(150, y), (650, y)], '#bcd3e6', 2.5)
body += T(225, 138, 'Their best reason:', 't', 'start') + T(225, 340, 'What would change my mind:', 't', 'start')
for y in (200, 238): body += Stk(f'M225,{y-4} Q290,{y-16} 350,{y-4} T470,{y-4} T590,{y-4}', INK, 3.5)
body += Stk('M225,264 Q280,252 340,264 T420,264', INK, 3.5)
for y in (392, 430): body += Stk(f'M225,{y-4} Q290,{y-16} 350,{y-4} T470,{y-4} T590,{y-4}', INK, 3.5)
body += Stk('M225,456 Q280,444 340,456 T440,456', INK, 3.5)
body += f'<g transform="translate(560 520) rotate(-35)">' + R(-70, -7, 120, 14, YEL, 3, 3.5) + P([(-70, -7), (-92, 0), (-70, 7)], '#e8c9a0', 3) + '</g>'
put('sci.how-we-know.science-and-right-wrong.L4', 'setup.a3.2', body + title('Two sentences on a page'))

# ---------- tick and cross beside pairs ----------
def tick(x, y): return Stk(f'M{x-18},{y} L{x-4},{y+16} L{x+22},{y-18}', GREEN, 9)
def cross(x, y): return Stk(f'M{x-16},{y-16} L{x+16},{y+16}', RED, 9) + Stk(f'M{x+16},{y-16} L{x-16},{y+16}', RED, 9)
body = R(40, 90, 720, 430, '#fffbe8', 8, 4)
rows = (('I push the wall', 'The wall pushes me', 1), ('My hand pushes the book', 'The book pushes my hand', 1), ('Gravity pulls the book down', 'The table pushes the book up', 0))
for i, (a, b2, ok) in enumerate(rows):
    y = 150 + i * 135
    body += R(60, y - 30, 580, 100, W, 8, 3.5) + T(90, y + 6, a, 's', 'start') + T(90, y + 46, b2, 's', 'start') + (tick(700, y + 24) if ok else cross(700, y + 24))
body += T(400, 590, 'a tick if the two forces are a pair, a cross if not', 's')
put('sci.motion.newtons-laws.L5', 'setup.a1.2', body + title('Tick or cross?'))

# ---------- four labels with kept cards under each ----------
body = ''
cols = (('Copenhagen', 2), ('Many', 1), ('Pilot', 3), ('Objective', 2))
for i, (lab, n) in enumerate(zip(('Copenhagen', 'Many worlds', 'Pilot wave', 'Objective collapse'), (2, 1, 3, 2))):
    x = 110 + i * 193
    parts = lab.split(' ', 1) if i == 3 else [lab]
    body += R(x - 80, 90, 160, 80, '#f6efe0', 8, 4)
    if len(parts) == 2: body += T(x, 124, parts[0], 's') + T(x, 152, parts[1], 's')
    else: body += T(x, 138, lab, 's')
    for j in range(n):
        cy = 210 + j * 95
        body += R(x - 70, cy, 140, 82, '#fffbe8', 8, 4) + Stk(f'M{x-48},{cy+26} L{x+48},{cy+26}', '#6b7488', 4) + Stk(f'M{x-48},{cy+48} L{x+30},{cy+48}', '#6b7488', 4)
body += T(400, 570, 'Kept cards under the label they belong to', 's')
put('sci.the-very-small.waves-of-matter.L5', 'setup.g1.3', body + title('Cards under four labels'))

# ---------- dough brain ----------
cer = [(250, 210), (330, 200), (410, 200), (490, 215), (210, 280), (290, 275), (370, 275), (450, 280), (530, 285), (250, 345), (330, 345), (410, 345), (490, 350), (300, 410), (380, 410), (460, 410), (170, 330)]
body = ''.join(C(x, y, 44, '#f0c27b', 4) for x, y in cer)
body += C(548, 428, 32, '#9ad07a', 4) + C(594, 452, 32, '#9ad07a', 4)
body += E(465, 492, 26, 50, '#e8a0a0', 4, -15)
body += R(655, 150, 120, 44, W, 4, 3.5) + T(715, 180, 'cerebrum', 's') + arrow(655, 172, 500, 230, INK, 3.5) if False else ''
body += T(660, 160, 'cerebrum', 's', 'start') + arrow(650, 155, 545, 215, INK, 3.5)
body += T(660, 380, 'cerebellum', 's', 'start') + arrow(650, 385, 625, 435, INK, 3.5)
body += T(290, 570, 'brain stem', 's', 'start') + arrow(380, 560, 450, 535, INK, 3.5)
body += T(60, 520, '17 balls + 2 balls + 1 ball', 's', 'start')
put('sci.mind.brain-and-nerves.L5', 'setup.a2.2', body + title('A dough brain in three parts'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

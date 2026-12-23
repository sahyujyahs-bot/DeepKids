"""Code-drawn set-up and spot pictures (batch h614): simple objects, tools, tables and plans.
python3 app/build/drawings_py/map_h614.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, text, INK

RED, ORG, YEL, PURPLE, BLUE, GREEN = '#e8593b', '#f28c28', '#f6c744', '#8a4fb3', '#4aa3df', '#5fae4a'
W, CREAM, GREY, WOOD, TAN = '#ffffff', '#fff6e0', '#c9d1d9', '#c9a36a', '#e3d3a0'
WATER, STEEL, NIGHT = '#bfe3f5', '#b9c2cc', '#1f2a5c'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
def R(x, y, w, h, f, rx=0, sw=4, ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {ex}/>'
def C(x, y, r, f, sw=4, ex=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {ex}/>'
def E(x, y, rx, ry, f, sw=4, ex=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="{sw}" {ex}/>'
def P(ps, f, sw=4, ex=''): return f'<polygon points="{pts(ps)}" fill="{f}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {ex}/>'
def L(ps, col=INK, w=4, dash=None): return f'<polyline points="{pts(ps)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def PA(d, f='none', sw=4, col=INK, ex=''): return f'<path d="{d}" fill="{f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
def TX(x, y, s, size=22, col=INK, w=700, a='middle', ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:{w} {size}px sans-serif;fill:{col}" {ex}>{s}</text>'
def title(s): return T(400, 40, s, 't')
def arrow(x0, y0, x1, y1, col=INK, w=4):
    a = math.atan2(y1 - y0, x1 - x0); l = 16
    h = [(x1, y1), (x1 - l * math.cos(a - .45), y1 - l * math.sin(a - .45)), (x1 - l * math.cos(a + .45), y1 - l * math.sin(a + .45))]
    return L([(x0, y0), (x1 - 8 * math.cos(a), y1 - 8 * math.sin(a))], col, w) + f'<polygon points="{pts(h)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
def table(x, y, w=700, h=60): return R(x - w // 2, y, w, h, WOOD, 6)
def star(x, y, r, f=YEL, sw=3):
    ps = [(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return P(ps, f, sw)
def steam(x, y, h=60, n=3, col='#9aa3b2', sp=22):
    s = ''
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * sp
        s += PA(f'M{xx},{y} c-12,-{h*.25:.0f} 12,-{h*.5:.0f} 0,-{h*.75:.0f} s-4,-{h*.2:.0f} 0,-{h*.25:.0f}', sw=4, col=col)
    return s
def glass(x, y, w, h, fill, level, tilt=8):
    """tall glass, bottom centre (x, y); water to `level` px up"""
    top, bot = w / 2, w / 2 - tilt
    body = PA(f'M{x-top},{y-h} L{x-bot},{y} L{x+bot},{y} L{x+top},{y-h}', sw=4)
    f = P([(x - top + (top - bot) * level / h, y - level), (x - bot, y), (x + bot, y), (x + top - (top - bot) * level / h, y - level)], fill, 0)
    return f + body

# ---------- light: coloured squares and newspaper ----------
U = 'sci.light.invisible-light.L4'
b = table(400, 440, 740, 100)
cols = [RED, ORG, YEL, GREEN, BLUE, PURPLE]
for i, c in enumerate(cols): b += R(50 + i * 70, 355, 60, 60, c, 4)
b += T(240, 320, 'Six coloured squares')
for i in range(2):
    x = 500 + i * 130; b += R(x, 280, 110, 140, '#f3efe6', 3)
    for k in range(7): b += L([(x + 12, 302 + k * 16), (x + 98, 302 + k * 16)], '#8d8a80', 4)
    b += R(x + 12, 286, 86, 8, '#8d8a80', 0, 0) if False else ''
b += T(620, 262, 'Two pieces of newspaper')
put(U, 'setup.p1.0', b + title('Squares and newspaper on the table'))

# ---------- lasers: torch with red wrapper over a green leaf ----------
U = 'sci.light.lasers.L5'
b = table(400, 470, 740, 80)
b += '<g transform="translate(250 100) rotate(-35)">' + P([(-16, 130), (16, 130), (80, 380), (-80, 380)], RED, 0, 'fill-opacity=".3"') + R(-25, 0, 50, 90, '#5b6a8a', 6) + R(-30, 90, 60, 26, RED, 4) + R(-20, 116, 40, 14, '#f4d58a', 3) + R(-18, -28, 36, 30, '#f4d58a', 4) + '</g>'
b += PA('M340,470 C340,400 400,370 470,380 C520,390 560,430 580,445 C540,460 490,468 440,468Z', GREEN, 4) + L([(350, 465), (520, 415)], '#3f8a3a', 4)
b += T(400, 575, 'A leaf on the table', 's') + T(470, 150, 'Torch covered', 's', 'start') + T(470, 178, 'with a red wrapper', 's', 'start')
put(U, 'setup.a2.0', b + title('Red light on a green leaf'))

# ---------- light-fingerprints: three bowls of beans ----------
U = 'sci.light.light-fingerprints.L5'
b = table(400, 480, 760, 70)
import random
rn = random.Random(4); bc = ['#c0392b', '#f3ead2', '#3b2a22']
for i, name in enumerate(('Cool', 'Warm', 'Hot')):
    cx = 140 + i * 260
    b += PA(f'M{cx-100},330 C{cx-100},430 {cx-50},470 {cx},470 C{cx+50},470 {cx+100},430 {cx+100},330Z', '#d9c9a8', 4)
    for k in range(20):
        a = rn.random() * 6.28; r = rn.random() ** .5 * 70
        x, y = cx + r * math.cos(a), 380 + r * math.sin(a) * .35 + 10
        b += E(f'{x:.0f}', f'{y:.0f}', 11, 7, bc[k % 3], 2.5, f'transform="rotate({rn.randint(0,180)} {x:.0f} {y:.0f})"')
    b += E(cx, 330, 100, 22, 'none', 4) + T(cx, 535, name, 't')
put(U, 'setup.a2.0', b + title('Three bowls, 20 beans in each'))

# ---------- compass-and-earth: bottle with cork and needle ----------
U = 'sci.magnets.compass-and-earth.L4'
b = ''
b += R(350, 120, 100, 50, '#a77d44', 6) + R(365, 170, 70, 30, '#d9eef8', 4)
b += PA('M365,200 C300,230 250,260 250,320 L250,500 C250,520 270,530 290,530 L510,530 C530,530 550,520 550,500 L550,320 C550,260 500,230 435,200', '#eaf6fb', 4)
b += PA('M252,350 L252,500 C252,520 270,530 290,530 L510,530 C530,530 548,520 548,500 L548,350Z', WATER, 0)
b += L([(252, 350), (548, 350)], '#4a8fb8', 4)
b += R(375, 322, 50, 28, '#d9a066', 5) + L([(330, 320), (470, 320)], '#8c93a6', 6) + P([(470, 314), (488, 320), (470, 326)], RED, 2)
b += T(640, 322, 'Needle', 's', 'start') + T(640, 358, 'Cork', 's', 'start') + T(640, 430, 'Water', 's', 'start')
b += L([(620, 320), (480, 320)], INK, 2.5) + L([(620, 356), (428, 340)], INK, 2.5) + L([(620, 428), (520, 428)], INK, 2.5)
put(U, 'setup.ch1.0', b + title('A needle floating on a cork'))

# ---------- runway ----------
U = 'sci.magnets.compass-and-earth.L5'
b = R(0, 0, 800, 600, '#cfe5b0', 0, 0) + R(40, 215, 720, 170, '#8f939c', 6)
b += L([(210, 300), (590, 300)], W, 8, '34 26')
for x in (62, 738):
    for k in range(5): b += L([(x, 232 + k * 34), (x + (24 if x < 400 else -24), 232 + k * 34)], W, 7) if False else ''
b += f'<g transform="translate(112 300) rotate(90)">{TX(0, 0, "09", 56, W)}</g><g transform="translate(688 300) rotate(-90)">{TX(0, 0, "27", 56, W)}</g>'
b += R(60, 230, 6, 140, W, 0, 0) + R(734, 230, 6, 140, W, 0, 0)
b += T(400, 470, 'A runway, from above', 's') + L([(715, 90), (715, 140)], INK, 5) + P([(715, 76), (704, 100), (726, 100)], INK, 2) + T(715, 168, 'N', 't')
put(U, 'spot.2', b + title('09 at one end, 27 at the other'))

# ---------- speaker back ----------
U = 'sci.magnets.electromagnets.L4'
b = C(300, 340, 170, '#aab3bd', 5)
for a in range(0, 360, 60): b += C(300 + 148 * math.cos(math.radians(a + 30)), 340 + 148 * math.sin(math.radians(a + 30)), 7, '#7d8794', 3)
b += C(300, 340, 102, '#2a2d33', 6) + C(300, 340, 52, '#aab3bd', 5) + C(300, 340, 19, '#6c7480', 4)
b += R(170, 215, 50, 28, '#8c93a6', 3) + C(185, 229, 6, YEL, 2) + C(205, 229, 6, RED, 2)
b += T(300, 570, 'Back of an old speaker', 's')
b += T(210, 256, 'Ring magnet', 's', 'end') if False else ''
# coil inset
b += R(540, 190, 190, 200, W, 14, 4) + R(580, 225, 110, 100, '#c26b2b', 8, 4)
for k in range(8): b += L([(580, 237 + k * 12), (690, 237 + k * 12)], '#7b3f12', 3)
b += L([(580, 325), (560, 355), (590, 365)], '#c26b2b', 5) + L([(690, 325), (710, 350)], '#c26b2b', 5)
b += T(635, 420, 'Coil of fine wire', 's') + T(300, 135, 'Dark ring magnet', 's') + arrow(300, 148, 300, 250, INK, 3)
put(U, 'spot.4', b + title('Inside a speaker: a magnet and a coil'))

# ---------- compass with 5 turns ----------
U = 'sci.magnets.electromagnets.L5'
b = C(400, 320, 140, '#fff6e0', 5) + C(400, 320, 122, W, 2.5)
for a in range(0, 360, 30): b += L([(400 + 120 * math.sin(math.radians(a)), 320 - 120 * math.cos(math.radians(a))), (400 + 130 * math.sin(math.radians(a)), 320 - 130 * math.cos(math.radians(a)))], INK, 2.5)
b += TX(400, 215, 'N', 24)
for i in range(5): b += L([(352 + i * 24, 120), (352 + i * 24, 520)], '#c26b2b', 7)
b += PA('M352,120 C352,70 300,70 300,110', sw=0) if False else ''
b += L([(352, 120), (330, 100), (230, 100)], '#c26b2b', 7) + L([(448, 520), (470, 540), (570, 540)], '#c26b2b', 7)
b += f'<g transform="rotate(65 400 320)">' + P([(400, 215), (386, 320), (414, 320)], RED, 3) + P([(400, 425), (386, 320), (414, 320)], W, 3) + '</g>' + C(400, 320, 7, INK, 2)
b += f'<g opacity=".4" transform="rotate(30 400 320)">' + P([(400, 215), (386, 320), (414, 320)], RED, 3) + '</g>'
b += T(150, 100, 'to battery', 's') + T(650, 545, 'to battery', 's') + T(570, 300, 'Wire wound 5 times', 's', 'start') + T(570, 335, 'Needle swings farther', 's', 'start')
put(U, 'setup.a1.2', b + title('Five turns of wire round a compass'))

# ---------- foil strip beside a ruler ----------
U = 'sci.magnets.electromagnets.L5'
b = R(250, 90, 300, 18, '#8c93a6', 4) + R(385, 108, 30, 28, '#6c7480', 3)
b += P([(385, 136), (415, 136), (418, 380), (382, 380)], '#d6dbe0', 4) + P([(385, 136), (400, 136), (400, 380), (382, 380)], '#eef1f4', 0)
b += f'<g opacity=".4">{P([(430, 136), (460, 136), (468, 378), (432, 378)], "#d6dbe0", 4)}</g>' if False else ''
b += PA('M400,395 A260,260 0 0 1 470,380', sw=3, ex='stroke-dasharray="8 8"') if False else ''
b += R(150, 430, 500, 56, '#f1d98c', 4)
for k in range(0, 21):
    x = 170 + k * 23.5; b += L([(x, 430), (x, 448 if k % 5 else 462)], INK, 3)
b += TX(170, 480, '0', 17, INK, 700) + TX(170 + 10 * 23.5, 480, '10', 17) + TX(170 + 20 * 23.5, 480, '20', 17)
b += PA('M402,392 Q440,392 470,380', sw=3, ex='stroke-dasharray="8 8"') + arrow(440, 372, 478, 372, RED, 5)
b += T(640, 250, 'Foil strip', 's') + T(640, 380, 'swings a short way', 's') + T(400, 540, 'First test', 't') + T(640, 280, 'hung from a rod', 's')
put(U, 'setup.ch1.0', b + title('Measure how far the foil swings'))

# ---------- fridge door ajar ----------
U = 'sci.magnets.poles.L3'
b = R(230, 70, 340, 470, '#e4e9ee', 14) + R(250, 90, 300, 430, '#2a2d33', 6)
b += P([(250, 92), (500, 66), (500, 546), (250, 518)], '#f3f5f7', 4) + R(262, 300, 12, 80, '#8c93a6', 5)
b += P([(500, 66), (518, 70), (518, 542), (500, 546)], '#15161a', 3)
b += T(560, 160, 'Black rubber seal', 's', 'start') + L([(556, 168), (516, 230)], INK, 2.5) + C(516, 230, 6, INK, 0)
b += T(400, 585, 'A fridge door, slightly open', 's')
put(U, 'spot.0', b + title('The seal round a fridge door'))

# ---------- magnet above steel plate, clip falling ----------
U = 'sci.magnets.poles.L5'
b = R(130, 270, 540, 18, '#aab3bd', 4) + R(300, 130, 200, 70, W, 0, 0)
b += R(300, 140, 100, 80, RED, 4) + R(400, 140, 100, 80, BLUE, 4) + TX(350, 192, 'N', 40, W) + TX(450, 192, 'S', 40, W)
def clip(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + R(-14, -34, 28, 68, 'none', 14, 5).replace('fill="none"', 'fill="none"') + R(-6, -22, 12, 44, 'none', 6, 5) + '</g>'
b += R(300, 220, 200, 50, '#f3f5f7', 0, 0) if False else ''
b += f'<g opacity=".4">{clip(400, 318)}</g>' + clip(400, 470) + arrow(470, 360, 470, 440, INK, 5)
b += T(130, 255, 'Steel plate', 's', 'start') + T(520, 405, 'Clip falls', 's', 'start') + T(520, 185, 'Magnet above the plate', 's', 'start')
put(U, 'setup.a1.2', b + title('Does the clip hang on under the plate?'))

# ---------- woven mat under a tumbler ----------
U = 'sci.making-things.cloth.L5'
b = table(400, 520, 760, 40)
b += R(190, 330, 420, 190, '#d9d2c0', 0, 0)
for i in range(11): b += R(200 + i * 36, 340, 24, 170, '#e8593b' if i % 2 == 0 else '#f6c744', 3)
for j in range(5):
    for i in range(11):
        if (i + j) % 2 == 0: b += R(200 + i * 36, 352 + j * 34, 24, 14, '#4aa3df', 2)
for j in range(6):
    y = 345 + j * 30
    b += L([(190, y), (162, y + 6)], '#a77d44', 4) + L([(610, y), (638, y + 6)], '#a77d44', 4) + C(160, y + 6, 6, '#a77d44', 3) + C(640, y + 6, 6, '#a77d44', 3)
b += P([(340, 160), (460, 160), (450, 345), (350, 345)], '#d6dbe0', 4) + L([(360, 180), (365, 330)], W, 6) + E(400, 160, 60, 12, '#eef1f4', 4)
b += T(400, 585, 'Woven mat with knotted ends, a steel tumbler on top', 's')
put(U, 'setup.p1.3', b + title('The finished mat'))

# ---------- thermometer and first-aid box ----------
U = 'sci.microorganisms.germs.L4'
b = R(50, 200, 700, 330, W, 14, 4)
for i in range(7): b += L([(70, 230 + i * 42), (730, 230 + i * 42)], '#cfd6dd', 3)
b += R(100, 290, 330, 56, '#8fd0c9', 14) + R(120, 300, 92, 36, '#e6f4d8', 4) + TX(166, 328, '36.6', 20) + C(380, 318, 14, '#f3f5f7', 3) + P([(430, 290), (500, 318), (430, 346)], '#8fd0c9', 4)
b += R(500, 260, 200, 150, W, 14) + R(500, 260, 200, 44, GREEN, 14) + R(588, 318, 24, 70, GREEN, 3) + R(565, 341, 70, 24, GREEN, 3)
b += T(265, 400, 'Digital thermometer', 's') + T(600, 450, 'First-aid box', 's')
put(U, 'spot.6', b + title('Ready for a fever'))

# ---------- cards ----------
def card(lines, size=40, sub=''):
    b = R(140, 130, 520, 340, '#fdf0c9', 24) + R(160, 150, 480, 300, 'none', 16, 2.5)
    n = len(lines); y0 = 300 - (n - 1) * (size + 12) / 2 + size / 3
    for i, s in enumerate(lines): b += TX(400, y0 + i * (size + 12), s, size)
    return b + (T(400, 520, sub, 's') if sub else '')
put('sci.microorganisms.germs.L5', 'setup.g2.2', card(['FRESH AIR', 'AND A COVERED', 'COUGH'], 46, 'The card turned over') + title('The back of the card'))
put('sci.microorganisms.helpful-microbes.L5', 'setup.g1.2', card(['SUGAR'], 78, 'The Honey card turned over') + title('The back of the Honey card'))

# ---------- sense of self table ----------
U = 'sci.mind.sense-of-self.L5'
b = R(60, 110, 680, 360, W, 10)
b += R(60, 110, 680, 60, '#f6e3a0', 10)
labs = ['First memory', 'Age guessed', 'What they felt']
for i in range(3):
    y = 170 + i * 100
    b += L([(60, y + 0), (740, y)], INK, 3) + TX(80, y + 60, labs[i], 24, INK, 700, 'start') if i < 3 else ''
for x in (290, 430, 570): b += L([(x, 110), (x, 470)], INK, 3)
for i, n in enumerate(('1', '2', '3', '4')) if False else []: pass
for i, x in enumerate((360, 500, 640)): b += TX(x, 150, f'Person {i + 1}', 22)
b += TX(175, 150, ' ', 22)
put(U, 'setup.a2.1', b + title('A table to fill in') + T(400, 530, 'one row for each question, a column for each person', 's'))

# ---------- pill box ----------
U = 'sci.mind.thinking-and-memory.L3'
b = R(60, 230, 680, 150, '#e8f1f6', 18)
days = 'SMTWTFS'; cols7 = [RED, ORG, YEL, GREEN, BLUE, PURPLE, '#e9b58f']
for i in range(7):
    x = 78 + i * 95
    b += R(x, 245, 85, 120, '#cfe5ef', 10) + R(x + 6, 252, 73, 40, cols7[i], 8) + TX(x + 42, 345, days[i], 38)
b += T(400, 440, 'A pill box with a lid for each day', 's')
put(U, 'spot.6', b + title('Seven lids, seven days'))

# ---------- seed packet and tray ----------
U = 'sci.order-chaos.chance.L4'
b = P([(60, 120), (330, 120), (340, 480), (50, 480)], '#f6e3a0', 4) + L([(60, 140), (330, 140)], INK, 3, '8 6') if False else ''
b = R(60, 110, 270, 380, '#f6e3a0', 6) + P([(60, 110), (330, 110), (330, 140), (60, 140)], '#e8a07a', 4)
b += PA('M160,330 c-20,-40 10,-80 40,-70 c10,40 -10,70 -40,70z', GREEN, 4) + PA('M210,330 c20,-40 -10,-80 -40,-70 c-10,40 10,70 40,70z', '#7fcf6a', 4) + L([(185, 330), (185, 380)], '#3f8a3a', 5)
b += TX(195, 205, 'SEEDS', 36) + TX(195, 440, 'sprouting 80%', 26)
b += R(380, 300, 360, 190, '#8a5a34', 8)
for i in range(10):
    x = 410 + (i % 5) * 66; y = 340 + (i // 5) * 76
    b += R(x - 26, y - 22, 52, 56, '#5b3a22', 6)
    if i < 8: b += PA(f'M{x},{y+16} L{x},{y-8}', sw=4, col='#3f8a3a') + E(x - 10, y - 10, 11, 6, '#7fcf6a', 3, f'transform="rotate(-25 {x-10} {y-10})"') + E(x + 10, y - 10, 11, 6, '#7fcf6a', 3, f'transform="rotate(25 {x+10} {y-10})"')
    else: b += E(x, y + 16, 5, 3, '#c9a36a', 2)
b += T(560, 265, 'A tray of 10 seeds: 8 sprouted', 's')
put(U, 'spot.5', b + title('What 80% looks like'))

# ---------- chance a2.2: row of numbers ----------
U = 'sci.order-chaos.chance.L4'
nums = [4, 2, 6, 1, 4, 3, 5]
b = ''
for i, n in enumerate(nums): b += R(55 + i * 98, 250, 84, 100, W, 10) + TX(97 + i * 98, 322, str(n), 56)
for i in (0, 4): b += R(49 + i * 98, 244, 96, 112, 'none', 16, 5).replace(INK, RED)
b += PA('M97,372 C97,440 545,440 545,372', sw=4, col=RED) + T(321, 475, 'match', 't')
put(U, 'setup.a2.2', b + title('Seven numbers in a row') + T(400, 555, 'two of them are the same', 's'))

# ---------- tea steaming vs cold ----------
U = 'sci.order-chaos.entropy.L4'
def cup(x, y):
    return (PA(f'M{x-80},{y-70} L{x-62},{y+10} Q{x},{y+50} {x+62},{y+10} L{x+80},{y-70}Z', W, 4) + PA(f'M{x-80},{y-70} L{x-76},{y-52} Q{x},{y-38} {x+76},{y-52} L{x+80},{y-70}Z', '#c9783a', 3)
            + E(x, y - 70, 80, 14, '#d9894a', 4) + PA(f'M{x+76},{y-40} c42,-6 42,46 -10,48', sw=6) + E(x, y + 66, 90, 14, '#e4e9ee', 4, 'opacity="0"'))
b = cup(200, 320) + steam(200, 220, 80) + cup(600, 320) + arrow(320, 300, 480, 300, INK, 5)
b += T(200, 430, 'Hot tea, steam rising', 's') + T(600, 430, 'Half an hour later', 's') + T(600, 462, 'no steam', 's')
put(U, 'spot.1', b + title('The same cup of tea'))

# ---------- calendar with Tuesday circled and Mars ----------
U = 'sci.sky.solar-system.L3'
b = R(90, 90, 460, 440, W, 12) + R(90, 90, 460, 60, RED, 12) + C(170, 90, 10, W, 3) + C(470, 90, 10, W, 3)
dn = ['M', 'T', 'W', 'T', 'F', 'S', 'S']
for i, d in enumerate(dn): b += TX(130 + i * 62, 188, d, 22)
for k in range(28):
    i, j = k % 7, k // 7
    b += TX(130 + i * 62, 244 + j * 62, str(k + 1) if False else '', 20)
for j in range(4):
    for i in range(7): b += R(104 + i * 62, 205 + j * 62, 52, 52, 'none', 4, 2).replace(INK, '#cfd6dd')
b += E(192, 231, 30, 30, 'none', 5).replace(INK, RED)
b += TX(192, 188, 'T', 22, RED)
b += C(660, 300, 50, '#d9603a', 4) + E(645, 285, 14, 9, '#b8452a', 2) + E(675, 320, 10, 7, '#b8452a', 2) + E(668, 278, 7, 5, '#f3a07a', 2)
b += T(660, 380, 'Mars', 't') + arrow(600, 290, 560, 270, INK, 4) if False else T(660, 380, 'Mars', 't')
b += T(320, 570, 'Tuesday is circled', 's')
put(U, 'spot.4', b + title('A date to remember'))

# ---------- tally ----------
U = 'sci.sky.solar-system.L3'
b = R(130, 90, 540, 420, W, 10)
for i in range(4): b += L([(250 + i * 70, 190), (250 + i * 70, 320)], INK, 8)
b += L([(220, 200), (500, 330)], INK, 0) if False else ''
b += TX(400, 160, 'Tally', 34) + L([(160, 365), (640, 365)], '#cfd6dd', 3) + TX(400, 440, 'Saturn!', 54, RED)
put(U, 'setup.g2.1', b + title('Four ticks on the sheet'))

# ---------- crescent moon and a bright dot over a street ----------
U = 'sci.sky.solar-system.L5'
b = R(0, 0, 800, 600, NIGHT, 0, 0)
import random as _r; r2 = _r.Random(3)
for _ in range(45): b += f'<circle cx="{r2.randint(10,790)}" cy="{r2.randint(60,330)}" r="{r2.choice([1.5,2,2,3])}" fill="#fff6e0"/>'
b += f'<g><circle cx="300" cy="170" r="55" fill="#fff2b8"/><circle cx="324" cy="158" r="52" fill="{NIGHT}"/></g>'
b += C(430, 190, 12, W, 0, 'fill-opacity=".95"') + f'<circle cx="430" cy="190" r="22" fill="#fff6e0" fill-opacity=".25"/>'
b += R(0, 440, 800, 160, '#2d3144', 0, 0)
for i, (x, h) in enumerate([(30, 150), (160, 110), (290, 170), (520, 130), (640, 160)]):
    b += R(x, 440 - h, 120, h, '#3a3f58', 3, 3)
    for k in range(3):
        for m in range(max(1, h // 50 - 1)): b += R(x + 14 + k * 34, 440 - h + 14 + m * 40, 20, 24, '#f6c744' if (k + m + i) % 3 == 0 else '#222639', 2, 2)
b += R(447, 360, 6, 85, '#8c93a6', 0, 2) + C(450, 356, 11, '#fff2b8', 3)
b += TX(400, 540, 'A quiet street at dusk', 24, W)
b += TX(150, 110, 'Thin Moon', 22, '#fff6e0') + TX(470, 150, 'Bright dot', 22, '#fff6e0')
put(U, 'spot.4', b)

# ---------- full moon and a small tight group of stars ----------
U = 'sci.sky.stargazing.L4'
b = R(0, 0, 800, 600, NIGHT, 0, 0)
for _ in range(60): b += f'<circle cx="{r2.randint(10,790)}" cy="{r2.randint(20,580)}" r="{r2.choice([1,1.5,2])}" fill="#fff6e0" fill-opacity=".8"/>'
b += C(240, 300, 90, '#fff2b8', 4).replace(INK, '#e8d98a') + C(215, 275, 18, '#e9dc9d', 0) + C(270, 330, 24, '#e9dc9d', 0) + C(250, 255, 10, '#e9dc9d', 0) + C(205, 340, 12, '#e9dc9d', 0)
for x, y, r in [(590, 262, 8), (625, 280, 9), (648, 252, 7), (610, 306, 8), (660, 310, 6), (580, 300, 5), (632, 228, 5)]:
    b += f'<circle cx="{x}" cy="{y}" r="{r*1.8}" fill="#cfe5ff" fill-opacity=".25"/><circle cx="{x}" cy="{y}" r="{r*.7}" fill="#fff"/>'
b += TX(240, 440, 'Full Moon', 24, W) + TX(620, 380, 'A small tight group of stars', 22, W) + TX(400, 560, 'A clear November night', 22, '#cfd6e8')
put(U, 'spot.6', b)

# ---------- sun record table ----------
U = 'sci.sky.the-sun.L5'
b = R(60, 110, 680, 330, W, 10) + R(60, 110, 680, 56, '#f6e3a0', 10)
rows = ['Groups', 'Spots', 'Wolf number']
for i in range(5): b += TX(272 + i * 104, 148, f'Day {i + 1}', 20)
for i, rw in enumerate(rows):
    y = 166 + i * 90; b += L([(60, y), (740, y)], INK, 3) + TX(76, y + 52, rw, 22, INK, 700, 'start')
for x in [220 + i * 104 for i in range(5)]: b += L([(x, 110), (x, 440)], INK, 3)
put(U, 'setup.a1.2', b + title('Sunspot record, five days') + T(400, 500, 'fill in a column each day', 's'))

# ---------- pressure cooker ----------
U = 'sci.sound.music.L5'
b = R(100, 440, 600, 70, '#2a2d33', 8) + R(130, 420, 540, 24, '#6c7480', 4)
b += P([(300, 420), (330, 408), (350, 420)], ORG, 3) + PA('M300,420 q15,-40 30,0', ORG, 4) + PA('M345,420 q10,-30 20,0', YEL, 4) + PA('M370,420 q10,-26 20,0', ORG, 4) if False else ''
b += R(260, 270, 280, 160, '#c8cfd8', 14) + R(250, 245, 300, 40, '#aab3bd', 14) + R(205, 330, 56, 22, '#2a2d33', 8) + R(540, 330, 56, 22, '#2a2d33', 8)
b += R(386, 215, 28, 32, '#8c93a6', 3) + R(380, 192, 40, 26, '#4a4f5c', 5)
b += PA('M440,170 q40,-20 70,-60', sw=5, col='#6c7480') + PA('M450,190 q60,-14 100,-40', sw=5, col='#6c7480') + PA('M360,170 q-40,-20 -70,-60', sw=5, col='#6c7480') + PA('M350,190 q-60,-14 -100,-40', sw=5, col='#6c7480')
b += L([(300, 440), (300, 440)], INK, 1)
b += T(400, 570, 'Cooker on the stove, with its whistle', 's')
put(U, 'spot.4', b + title('A pressure cooker sings'))

# ---------- pooja box and camphor ----------
U = 'sci.states.evaporation-and-condensation.L4'
b = R(250, 360, 300, 110, '#d9a53a', 14) + PA('M250,360 L260,300 Q400,270 540,300 L550,360Z', '#e8bb4e', 4) if False else ''
b = R(230, 360, 340, 120, '#d9a53a', 14) + R(230, 360, 340, 34, '#e8bb4e', 12) + L([(260, 430), (540, 430)], '#a8781e', 4)
b += f'<g transform="rotate(-18 300 340)">' + R(220, 310, 340, 40, '#e8bb4e', 12) + '</g>'
b += R(375, 318, 50, 40, '#f4f1ea', 5) if False else ''
b += PA('M300,330 q-8,-40 20,-60 q16,-18 -4,-60', sw=4, col='#9aa3b2') + PA('M390,330 q-12,-44 14,-70 q18,-24 -6,-80', sw=4, col='#9aa3b2') + PA('M470,330 q-6,-34 16,-54 q14,-20 -2,-50', sw=4, col='#9aa3b2')
b += E(400, 350, 46, 14, '#f7f4ee', 4)
b += T(400, 530, 'Camphor tablet in a small brass box', 's') + T(400, 565, 'faint smell lines rising', 's')
put(U, 'spot.7', b + title('Camphor in the air'))

# ---------- honey in glass and spoon ----------
U = 'sci.states.floating-and-sinking.L5'
b = glass(400, 520, 190, 380, 'none', 0)
b += P([(318, 520 - 90 + 6), (482, 520 - 90 + 6), (480, 520), (320, 520)], '#e0a030', 0) if False else ''
b += PA('M315,440 L322,515 L478,515 L485,440Z', '#e0a030', 0) + L([(315, 440), (485, 440)], '#a8781e', 3) + glass(400, 520, 190, 380, 'none', 0)
b += R(530, 95, 20, 130, '#aab3bd', 6, 4).replace('x="530" y="95"', 'x="525" y="60"') if False else ''
b += f'<g transform="rotate(15 600 150)">' + R(592, 150, 16, 190, '#aab3bd', 6) + E(600, 138, 34, 26, '#d6dbe0', 4) + '</g>'
b += T(150, 485, 'Honey', 's') + L([(210, 485), (330, 480)], INK, 2.5) + T(640, 400, 'Spoon above', 's')
put(U, 'setup.a2.0', b + title('Honey at the bottom of a tall glass'))

# ---------- sachet floating with bubble ----------
U = 'sci.states.floating-and-sinking.L5'
b = glass(400, 540, 300, 440, WATER, 330)
b += f'<g transform="rotate(8 400 215)">' + P([(340, 180), (460, 180), (456, 280), (344, 280)], '#e8593b', 4) + L([(340, 190), (460, 190)], INK, 3, '5 5') + L([(344, 270), (456, 270)], INK, 3, '5 5') + C(404, 205, 13, '#e8f6ff', 3) + C(399, 200, 3, W, 0) + '</g>'
b += C(412, 182, 12, '#e8f6ff', 3) if False else ''
b += E(405, 193, 14, 10, '#e8f6ff', 3) + L([(250, 210), (550, 210)], '#4a8fb8', 3, '10 8') if False else ''
b += T(630, 190, 'Sauce sachet', 's', 'start') + T(630, 222, 'with a bubble', 's', 'start') + T(630, 254, 'at the top', 's', 'start') + L([(625, 205), (475, 205)], INK, 2.5)
b += T(150, 400, 'Water', 's')
put(U, 'setup.ch1.0', b + title('A sachet that floats'))

# ---------- suction hook ----------
U = 'sci.states.gas-laws.L5'
b = R(150, 80, 500, 470, '#f1f4f7', 4)
for i in range(1, 5): b += L([(150 + i * 100, 80), (150 + i * 100, 550)], '#cfd6dd', 4) + L([(150, 80 + i * 94), (650, 80 + i * 94)], '#cfd6dd', 4)
b += E(400, 215, 50, 50, '#a8d8c8', 4, 'fill-opacity=".8"') + C(400, 215, 22, '#d5efe6', 3) + R(388, 215, 24, 40, '#7fb8a6', 4)
b += PA('M400,255 L400,280 Q400,305 425,305', sw=8, col=INK) + PA('M400,255 L400,280 Q400,305 425,305', sw=3, col='#7fb8a6')
b += R(405, 300, 150, 190, '#f2a3a3', 8) + L([(415, 330), (545, 330)], W, 5) + L([(415, 360), (545, 360)], W, 5) + L([(415, 390), (545, 390)], W, 5)
b += T(250, 180, 'Rubber suction hook', 's') if False else T(260, 160, 'Suction hook', 's') + L([(325, 175), (360, 200)], INK, 2.5)
b += T(400, 580, 'On a smooth bathroom tile, with a small towel', 's')
put(U, 'spot.1', b + title('A hook held by air'))

# ---------- honey race ----------
U = 'sci.states.liquids-up-close.L5'
b = C(300, 300, 200, W, 5) + C(300, 300, 160, '#f1f4f7', 3)
b += L([(190, 220), (190, 380)], GREEN, 6) + L([(410, 220), (410, 380)], RED, 6) + T(190, 205, 'Start', 's') + T(410, 205, 'Finish', 's')
b += PA('M200,300 C230,296 260,306 330,300', sw=14, col='#e0a030') + E(345, 300, 22, 16, '#e0a030', 4) + arrow(250, 350, 340, 350, INK, 4)
b += C(650, 320, 70, W, 5) + R(634, 225, 32, 28, '#8c93a6', 4) + L([(650, 320), (650, 270)], RED, 5) + C(650, 320, 6, INK, 0) + C(715, 270, 0, INK, 0)
for a in range(0, 360, 30): b += L([(650 + 58 * math.sin(math.radians(a)), 320 - 58 * math.cos(math.radians(a))), (650 + 64 * math.sin(math.radians(a)), 320 - 64 * math.cos(math.radians(a)))], INK, 3)
b += T(650, 430, 'Stopwatch', 's') + T(300, 540, 'Plate seen from above', 's')
put(U, 'setup.a2.2', b + title('Time the honey'))

# ---------- goldsmith tongs, crucible, flame ----------
U = 'sci.states.melting-and-solidifying.L2'
b = PA('M300,540 C250,500 270,430 320,400 C320,440 350,440 360,410 C380,440 440,440 460,400 C510,430 540,500 500,540Z', ORG, 4) + PA('M340,540 C320,500 350,470 400,440 C440,470 470,500 450,540Z', YEL, 3)
b += P([(335, 330), (465, 330), (450, 400), (350, 400)], '#6c7480', 4) + E(400, 330, 65, 14, '#8c93a6', 4) + E(400, 334, 52, 9, '#ffd45c', 3)
b += E(400, 334, 52, 9, '#ffe98a', 0)
b += L([(330, 345), (150, 250)], '#4a4f5c', 12) + L([(470, 345), (650, 250)], '#4a4f5c', 12) + L([(150, 250), (60, 205)], '#4a4f5c', 12) if False else ''
b += L([(338, 345), (560, 230), (700, 130)], INK, 12) + L([(462, 345), (560, 230), (730, 215)], INK, 12)
b += L([(338, 345), (560, 230), (700, 130)], '#8c93a6', 6) + L([(462, 345), (560, 230), (730, 215)], '#8c93a6', 6)
b += C(400, 200, 0, INK, 0) + T(250, 250, 'Melted gold', 's') + T(400, 575, 'Tongs hold a tiny cup over the flame', 's') + L([(300, 262), (350, 322)], INK, 2.5)
put(U, 'spot.1', b + title('Gold melts in the flame'))

# ---------- coffee jar ----------
U = 'sci.states.phase-maps.L5'
b = R(260, 110, 280, 70, '#2a2d33', 12) + R(275, 170, 250, 370, '#7a4a2a', 20, 4, 'fill-opacity=".9"') + R(275, 170, 250, 90, '#e8d6b8', 12, 4, 'fill-opacity=".5"')
b += R(285, 280, 230, 190, '#f7f2e6', 8) + TX(400, 340, 'INSTANT', 30) + TX(400, 380, 'COFFEE', 30) + L([(305, 400), (495, 400)], INK, 3) + TX(400, 440, 'freeze-dried', 26, '#2a6f8a')
rn2 = _r.Random(8)
for _ in range(14): b += E(rn2.randint(300, 500), rn2.randint(218, 255), 7, 5, '#5b3a22', 2)
b += T(400, 575, 'A jar of instant coffee granules', 's')
put(U, 'spot.5', b + title('Freeze-dried coffee'))

# ---------- board in quarters with six beans ----------
U = 'sci.states.solids-liquids-gases.L5'
b = R(180, 80, 440, 440, '#f1d98c', 8) + L([(400, 80), (400, 520)], INK, 5) + L([(180, 300), (620, 300)], INK, 5)
for x, y in [(250, 160), (330, 230), (540, 150), (500, 280), (230, 440), (570, 450)]: b += E(x, y, 16, 10, '#c0392b', 3, f'transform="rotate({(x*7)%180} {x} {y})"')
b += T(400, 565, 'Six beans scattered, at least one in every quarter', 's')
put(U, 'setup.g2.2', b + title('The board with its four quarters'))

# ---------- squared paper with two axes ----------
U = 'sci.story-of-universe.dark-matter-and-energy.L5'
b = R(80, 70, 640, 420, W, 0, 3)
for i in range(1, 16): b += L([(80 + i * 40, 70), (80 + i * 40, 490)], '#d6dbe0', 2)
for j in range(1, 10): b += L([(80, 70 + j * 40), (720, 70 + j * 40)], '#d6dbe0', 2)
b += arrow(120, 450, 700, 450, INK, 5) + arrow(120, 450, 120, 90, INK, 5)
b += T(410, 545, 'Distance from the centre  (across)', 's') + f'<g transform="translate(48 270) rotate(-90)">{T(0, 0, "Speed  (up)", "s")}</g>'
put(U, 'setup.a1.0', b + title('Squared paper with two axes'))

# ---------- coffee tumbler spiral ----------
U = 'sci.story-of-universe.galaxies-and-big-bang.L3'
b = C(400, 310, 250, '#aab3bd', 5) + C(400, 310, 222, '#d6dbe0', 3) + C(400, 310, 205, '#7a4a2a', 4)
pth = ''
for t in range(0, 900, 9):
    a = math.radians(t); r = 8 + t * .2
    pth += ('M' if t == 0 else 'L') + f'{400 + r * math.cos(a):.1f},{310 + r * math.sin(a):.1f} '
b += PA(pth, sw=26, col='#e8d6b8') + PA(pth, sw=10, col='#f7f2e6')
pth2 = ''
for t in range(0, 900, 9):
    a = math.radians(t + 180); r = 8 + t * .2
    pth2 += ('M' if t == 0 else 'L') + f'{400 + r * math.cos(a):.1f},{310 + r * math.sin(a):.1f} '
b += PA(pth2, sw=18, col='#e8d6b8', ex='opacity=".8"')
b += C(400, 310, 205, 'none', 4) + T(400, 590, 'A steel tumbler of coffee, from above', 's')
put(U, 'spot.2', b + title('Milk swirls into a spiral'))

# ---------- star cards and small card of squares ----------
U = 'sci.sky.stars-and-galaxies.L4'
b = table(400, 490, 760, 80)
for i in range(8): b += R(110 + (i % 4) * 8, 330 - i * 5, 130, 160, W if i < 7 else '#fdf0c9', 10, 3)
b += star(175, 400, 38) + T(175, 262, 'Star cards', 's')
b += R(430, 330, 230, 150, W, 8) + T(545, 300, 'A small card of squares', 's')
for i in range(6):
    for j in range(4): b += R(445 + i * 34, 343 + j * 32, 30, 28, '#fdf6dd', 0, 2)
put(U, 'setup.g1.0', b + title('Cards on the table'))

# ---------- bingo cards ----------
U = 'sci.mind.brain-and-nerves.L5'
b = ''
for k in range(4):
    x = 30 + (k % 2) * 235; y = 80 + (k // 2) * 235
    b += R(x, y, 215, 215, W, 8)
    for i in range(3):
        for j in range(3): b += R(x + 10 + i * 65, y + 10 + j * 65, 59, 59, '#fdf6dd', 4, 2.5)
for i in range(5): b += R(520 + i * 6, 190 - i * 4, 190, 130, '#fdf0c9' if i < 4 else '#f6e3a0', 10, 3)
b += TX(625, 275, '?', 54) + T(615, 150, '16 clue cards', 's') + T(255, 575, 'Four bingo cards, nine words each', 's')
put(U, 'setup.g1.0', b + title('Bingo cards and a pile of clues'))

# ---------- biscuit on a tile floor ----------
U = 'sci.sky.birth-of-solar-system.L4'
b = R(0, 380, 800, 220, '#e4e9ee', 0, 0)
for i in range(9): b += L([(i * 100, 380), (i * 100 - 60, 600)], '#b9c2cc', 3)
for j in range(3): b += L([(0, 420 + j * 60), (800, 420 + j * 60)], '#b9c2cc', 3)
b += R(0, 378, 800, 8, '#8c93a6', 0, 0)
for x, y, r in [(280, 480, 12), (330, 520, 20), (400, 470, 16), (470, 515, 14), (520, 470, 24), (440, 555, 10), (360, 445, 9)]:
    b += P([(x - r, y), (x - r * .3, y - r * .8), (x + r, y - r * .3), (x + r * .6, y + r * .6), (x - r * .4, y + r * .7)], '#d9a066', 3)
b += R(120, 90, 90, 90, '#d9a066', 8) + [C(138 + (i % 2) * 34, 108 + (i // 2) * 34, 4, '#a8742e', 0) for i in range(4)][0] if False else ''
b += R(120, 90, 90, 60, '#d9a066', 8)
b += L([(100, 100), (100, 380)], INK, 3) + L([(92, 100), (108, 100)], INK, 3) + L([(92, 380), (108, 380)], INK, 3)
b += T(50, 245, '1 m', 't') + arrow(165, 160, 165, 330, INK, 4) + T(250, 245, 'dropped', 's') + T(560, 360, 'broken into pieces', 's')
put(U, 'setup.ch1.0', b + title('Drop the biscuit from 1 metre'))

# ---------- paper strip on floor with ruler ----------
U = 'sci.sky.other-worlds.L4'
b = R(0, 150, 800, 450, '#e4e9ee', 0, 0) + R(30, 230, 740, 70, W, 0, 4)
for k in range(0, 31):
    x = 40 + k * 24.3; b += L([(x, 230), (x, 248 if k % 5 else 262)], INK, 2.5)
b += R(30, 340, 740, 54, '#f1d98c', 4)
for k in range(0, 31):
    x = 40 + k * 24.3; b += L([(x, 340), (x, 356 if k % 5 else 368)], INK, 3)
b += TX(40, 388, '0', 15) + TX(40 + 10 * 24.3, 388, '10', 15) + TX(40 + 20 * 24.3, 388, '20', 15) + TX(40 + 30 * 24.3, 388, '30', 15)
b += T(400, 205, 'A long paper strip on the floor', 's') + T(400, 440, 'A ruler beside it, a tick mark every centimetre', 's')
put(U, 'setup.a1.0', b + title('Mark the strip'))

# ---------- observatory dome ----------
U = 'sci.sky.moon-phases.L5'
b = R(0, 0, 800, 600, '#bfe3f5', 0, 0) + PA('M0,420 C150,340 300,330 420,370 C560,410 700,330 800,360 L800,600 L0,600Z', '#cfd9ea', 0)
b += PA('M0,470 C120,400 260,380 400,400 C560,420 700,390 800,430 L800,600 L0,600Z', '#8fc46a', 4)
b += R(300, 330, 200, 90, W, 0, 4) + PA('M300,330 A100,100 0 0 1 500,330Z', W, 4) + PA('M385,240 L415,240 L420,331 L380,331Z', '#2a2d33', 3)
b += E(150, 470, 170, 28, W, 0, 'fill-opacity=".7"') + E(640, 455, 190, 26, W, 0, 'fill-opacity=".7"') + E(420, 500, 230, 24, W, 0, 'fill-opacity=".6"')
b += T(400, 570, 'A white dome with a slit, on a hilltop, mist in the valley', 's')
put(U, 'spot.7', b + title('A dome for watching the sky'))

# ---------- two tumblers plain and salty ----------
U = 'sci.plants.inside-plants.L4'
b = table(400, 500, 760, 70)
for cx, nm in ((230, 'Plain'), (570, 'Salty')):
    b += glass(cx, 500, 190, 280, WATER if nm == 'Plain' else '#d9eef2', 200)
    for dx in (-26, 26): b += R(cx + dx - 11, 330, 22, 140, '#e9d79a', 4)
    b += T(cx, 545, nm, 't') if False else ''
    b += T(cx, 590, nm + ' water', 't')
    b += T(cx + (130 if cx < 400 else -130), 340, '2 strips', 's') if False else ''
put(U, 'setup.a1.1', b + title('Two tumblers, two strips in each'))

# ---------- paper-mat? none. save ----------
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')

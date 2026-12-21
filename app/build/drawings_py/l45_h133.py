"""Code-drawn diagrams for Science L3 units (swachh bharat, city nature, models and diagrams, houses, materials, plants,
seed dispersal, expanding when hot, balls and ripples, rainwater harvesting).
python3 app/build/drawings_py/l45_h133.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, leaf, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#c9ced8'
CREAM, WOOD, SAND, WHITE, DGREEN = '#fff6e0', '#d9a56b', '#e9d29a', '#ffffff', '#3f8f3a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def ground(y, f=SAND): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>'
def table(y=430, f=WOOD): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def jar(x, y, w, h, fill=None, level=1.0, f='#e8f6fb'):
    b = rect(x, y, w, h, f, 10)
    if fill: b += rect(x + 3, y + h * (1 - level), w - 6, h * level - 3, fill, 8, 'opacity=".85" style="stroke-width:0"')
    return b
def bottle(x, y, s=1, fill=SKY, cap=RED):
    return g(path('M-22,-60 L-22,-100 L22,-100 L22,-60 Q50,-50 50,-10 L50,90 Q50,110 30,110 L-30,110 Q-50,110 -50,90 L-50,-10 Q-50,-50 -22,-60Z', fill) + rect(-24, -118, 48, 22, cap, 5), x, y, s)
def peel(x, y, s=1, f='#f2d33d'): return g(path('M-40,0 Q-10,-30 40,-10 Q10,10 -40,0Z', f) + path('M-40,0 Q-70,20 -60,40 Q-30,30 -10,10Z', f), x, y, s)
def seedling(x, y, s=1): return g(thin(0, 0, 0, -50, DGREEN, 6) + el(-18, -52, 20, 10, GREEN, -25) + el(18, -52, 20, 10, GREEN, 25), x, y, s)
def pot(x, y, s=1, f='#c8693a'): return g(path('M-45,-60 L45,-60 L35,50 L-35,50Z', f) + rect(-52, -75, 104, 22, f, 6), x, y, s)
def cross(x, y, r=20): return thin(x - r, y - r, x + r, y + r, RED, 8) + thin(x - r, y + r, x + r, y - r, RED, 8)
def zoom(cx, cy, r, inner): return f'<clipPath id="z{cx}{cy}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#z{cx}{cy})"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>{inner}</g><circle class="o n" cx="{cx}" cy="{cy}" r="{r}"/>'

# ================= swachh bharat =================
U = 'sci.environment.swachh-bharat.L3'
put(U, 'term.1', ground(430, '#e9d29a') + rect(60, 330, 680, 26, WOOD, 4)
    + ''.join(bottle(120 + i * 110, 256, .62, SKY if i % 2 else '#cfe8f5') for i in range(6))
    + ''.join(f'<ellipse cx="{x}" cy="{343}" rx="{r}" ry="4" fill="#bfae8c" opacity=".8"/>' for x, r in ((610, 40), (700, 24), (90, 18)))
    + T(400, 410, 'all lined up exactly', 's') + T(655, 322, 'dust', 's'))


put(U, 'term.14', ground(500, '#eadfc2')
    + bottle(130, 330, .9, '#d7ecf7') + arrow(215, 340, 275, 340)
    + ''.join(poly([(300 + (i * 37) % 90, 300 + (i * 53) % 90), (330 + (i * 37) % 90, 310 + (i * 53) % 90), (320 + (i * 37) % 90, 335 + (i * 53) % 90)], '#d7ecf7') for i in range(7))
    + arrow(410, 340, 470, 340)
    + ''.join(wl([(500, 300 + k * 18), (540, 292 + k * 18), (580, 300 + k * 18)], '#7fb7d9', 8) for k in range(5))
    + arrow(600, 340, 640, 340)
    + poly([(650, 300), (690, 290), (730, 300), (750, 340), (725, 350), (715, 335), (715, 420), (665, 420), (665, 335), (655, 350), (630, 340)], '#4aa3df')
    + T(130, 480, 'bottle', 's') + T(345, 480, 'flakes', 's') + T(540, 480, 'thread', 's') + T(690, 480, 'shirt', 's'))

put(U, 'term.34', ground(420, '#c9d98a') + ''.join(g(rect(-34, -60, 68, 100, SKY) + rect(-14, -20, 28, 60, WHITE, 3) + poly([(-40, -60), (0, -90), (40, -60)], '#c8693a'), 100 + i * 125, 450, 1) for i in range(6))
    + rect(300, 70, 200, 100, '#fff', 10, 'stroke-width="5"') + T(400, 138, 'ODF', 't') + thin(340, 170, 340, 330, INK, 8) + thin(460, 170, 460, 330, INK, 8)
   )


put(U, 'term.40', ground(470, '#c9d98a') + path('M60,470 L60,350 L190,350 L190,470Z', '#c8a870') + T(125, 410, 'compost', 's') + T(125, 520, 'yard', 's')
    + ''.join(circ(100 + i * 25, 440, 11, '#6b4a3a') for i in range(3))
    + path('M260,470 L260,300 Q330,250 400,300 L400,470Z', '#e0e0e8') + T(330, 400, 'gas plant', 's') + thin(330, 250, 330, 200, INK, 6) + circ(330, 190, 14, '#f6c744')
    + rect(460, 380, 150, 90, '#d9a56b') + poly([(450, 380), (535, 330), (620, 380)], RED) + T(535, 435, 'scrap shop', 's')
    + ''.join(rect(640 + i * 30, 400 - (i % 2) * 30, 24, 70 + (i % 2) * 30, SKY, 3) for i in range(4)) + T(110, 70, 'no dump hill', 't', 'start')
    + circ(700, 90, 36, '#ffd84a'))
put(U, 'term.49', path('M80,300 Q200,230 320,300 Q200,340 80,300Z', '#f2d33d') + circ(560, 150, 100, '#fff')
    + ''.join(circ(525 + (i % 3) * 32, 120 + (i // 3) * 32, 10, GREEN) + (thin(535 + (i % 3) * 32, 120 + (i // 3) * 32, 547 + (i % 3) * 32, 120 + (i // 3) * 32, INK, 3) if i % 3 < 2 else '') for i in range(6))
    + arrow(230, 280, 480, 190) + path('M470,480 Q560,430 650,480 L650,540 L470,540Z', '#6b4a3a')
    + ''.join(circ(525 + (i % 3) * 32, 500 + (i // 3) * 26 - 0, 8, GREEN) for i in range(3))
    + arrow(560, 255, 560, 430) + T(200, 380, 'banana peel', 's') + T(560, 580, 'a pinch of soil', 's') + T(560, 36, 'the same small balls', 's'))
put(U, 'expl.2', ground(440, '#eadfc2') + ''.join(g(path('M-55,-90 L55,-90 L45,60 L-45,60Z', c) + rect(-62, -108, 124, 24, d, 6), x, 380, 1) for x, c, d in ((110, GREEN, DGREEN), (260, BLUE, '#2f78ad'), (410, RED, '#b53a22')))
    + peel(110, 330, .6) + g(bottle(0, 0, .35, '#d7ecf7'), 260, 330) + rect(235, 345, 50, 14, WHITE, 2) + g(rect(-18, -18, 36, 36, '#fff') + cross(0, 0, 10), 410, 335, 1)
    + T(110, 500, 'green', 's') + T(260, 500, 'blue', 's') + T(410, 500, 'red', 's')
    + g(path('M-55,-90 L55,-90 L45,60 L-45,60Z', '#8f8f98') + rect(-62, -108, 124, 24, '#6b6b75', 6) + peel(0, -20, .5) + bottle(0, 10, .3) + ''.join(drop(-30 + i * 30, 90 + i * 10, .4, '#6b4a3a') for i in range(3)), 640, 380) + T(640, 500, 'all mixed', 's') + cross(640, 560, 14))


put(U, 'setup.e1.1', ground(430, WOOD) + rect(0, 90, 800, 340, '#fff0c9', 0, 'style="stroke-width:0"') + rect(60, 420, 680, 20, '#b98a4e', 0)
    + g(path('M-70,-110 L70,-110 L55,80 L-55,80Z', '#8f8f98') + el(0, -110, 70, 14, '#6b6b75') + peel(-10, -128, .7) + poly([(10, -135), (40, -160), (50, -125)], RED), 300, 330, 1.1)
    + g(rect(-50, -40, 100, 80, '#fff', 6) + T(0, 8, 'Harmful', 's'), 560, 390, 1) + T(300, 540, 'covered bucket', 's') + T(560, 540, 'small bag', 's'))

put(U, 'setup.e1.3', ''.join(g(path('M-55,40 Q-70,-30 0,-40 Q70,-30 55,40Z', c), x, 150, 1) for x, c in ((140, '#c8a870'), (400, '#9ec98a'), (660, '#9bb4d4')))
    + ''.join(T(x, 230, '|||| ||', 't') for x in (140, 400, 660))
    + arrow(140, 250, 140, 340) + arrow(400, 250, 400, 340) + arrow(660, 250, 660, 340)
    + path('M60,430 L220,430 L200,520 L80,520Z', '#6b4a3a') + T(140, 560, 'compost pit', 's')
    + circ(400, 400, 22, '#eee') + rect(375, 425, 50, 70, '#4aa3df', 8) + T(400, 560, 'waste picker', 's')
    + rect(600, 410, 120, 80, WHITE, 8) + circ(625, 505, 14, '#444') + circ(695, 505, 14, '#444') + T(660, 560, 'sealed van', 's'))

# ================= expanding when hot =================
U = 'sci.states.expanding-when-hot.L3'
def bowl(x, y, w, water, steam=False, ice=False):
    b = path(f'M{x - w},{y} L{x + w},{y} Q{x + w - 20},{y + 110} {x},{y + 110} Q{x - w + 20},{y + 110} {x - w},{y}Z', STEEL)
    b += f'<path d="M{x - w + 8},{y + 14} L{x + w - 8},{y + 14} Q{x + w - 26},{y + 98} {x},{y + 98} Q{x - w + 26},{y + 98} {x - w + 8},{y + 14}Z" fill="{water}" opacity=".9"/>'
    if steam: b += ''.join(wl([(x - 60 + k * 60, y - 10), (x - 70 + k * 60, y - 40), (x - 50 + k * 60, y - 70)], '#9aa', 5) for k in range(3))
    if ice: b += ''.join(rect(x - 50 + k * 45, y + 4 + (k % 2) * 8, 34, 30, '#eaf8ff', 5) for k in range(3))
    return b
put(U, 'term.5', rect(60, 330, 520, 60, '#f2d27a', 4) + ''.join(thin(80 + i * 20, 330, 80 + i * 20, 360 if i % 5 else 375, INK, 3) for i in range(25))
    + zoom(600, 190, 120, rect(520, 130, 110, 120, '#f2d27a', 0) + rect(630, 130, 40, 120, '#ffb0a0', 0) + thin(630, 130, 630, 250, INK, 4))
    + thin(560, 330, 590, 300, INK, 3) + T(320, 450, 'a metre ruler', 's') + T(600, 350, 'very thin extra sliver', 's'))
put(U, 'term.14', ground(330, '#8f8f98') + rect(0, 300, 340, 40, '#555a66', 0) + rect(460, 300, 340, 40, '#555a66', 0)
    + path('M340,300 L340,340 L360,340 L360,300 L380,300 L380,340 L400,340 L400,300 L420,300 L420,340 L440,340 L440,300 L460,300', CREAM, 'style="stroke-width:5"')
    + arrow(290, 250, 335, 250) + arrow(510, 250, 465, 250) + T(400, 200, 'toothed gap', 's') + T(400, 450, 'the two halves push towards each other', 's')
    + rect(120, 340, 40, 200, '#aaa', 0) + rect(640, 340, 40, 200, '#aaa', 0))
put(U, 'term.15', ground(440, '#9b8a6a') + ''.join(rect(40 + i * 115, 440, 70, 24, '#8a5a3a', 3) for i in range(7))
    + rect(0, 405, 800, 24, STEEL, 3) + rect(0, 395, 800, 12, '#9aa0ad', 0) + T(400, 360, 'steel rail', 's') + T(400, 530, 'wooden sleepers', 's') + T(400, 70, 'a railway track from the side', 't'))
put(U, 'term.16', ground(440, '#9b8a6a') + rect(40, 330, 300, 70, STEEL, 4) + rect(420, 330, 340, 70, STEEL, 4) + thin(380, 330, 380, 400, INK, 4)
    + rect(290, 300, 190, 30, '#8f95a3', 5) + rect(290, 400, 190, 30, '#8f95a3', 5) + rect(290, 345, 190, 40, '#8f95a3', 5)
    + ''.join(circ(x, 365, 10, '#555a66') + circ(x, 365, 4, STEEL) for x in (315, 350, 410, 445))
    + T(400, 490, 'a flat steel bar joins the rail ends', 's') + T(400, 250, 'a small gap stays', 's') + thin(380, 270, 380, 325, INK, 3) + T(400, 70, 'four bolts hold it', 't'))
put(U, 'term.20', ''.join(rect(x, 190, 28, 390, '#8a5a3a', 3) for x in (60, 712)) + path('M88,215 Q400,440 712,215', 'none', 'style="stroke-width:6"')
    + path('M88,215 Q400,330 712,215', 'none', f'style="stroke-width:6;stroke:{BLUE}"') + T(400, 470, 'summer: deeper curve', 's') + T(400, 240, 'winter: shallower curve', 's') + sun(400, 90, 28))
put(U, 'setup.e1.1', table(460) + bowl(200, 340, 130, '#ffb27a', True) + bowl(590, 340, 130, '#bfe3f5', False, True) + T(200, 530, 'hot water', 's') + T(590, 530, 'cold water and ice', 's'))

def straw_bottle(x, y, level):
    return bottle(x, y, 1, '#fbb36a', '#c8693a') + rect(x - 10, y - 280, 14, 190, '#eaf6fb', 3) + f'<rect x="{x - 8}" y="{level}" width="10" height="{y - 100 - level}" fill="#f28c28"/>'
put(U, 'setup.e2.0', table(480) + straw_bottle(400, 380, 260) + T(400, 560, 'full to the brim, clay seals the neck', 's') + T(470, 230, 'water a little way up', 's', 'start') + T(470, 258, 'the straw', 's', 'start'))
put(U, 'setup.e2.1', table(480) + straw_bottle(300, 380, 260) + rect(288, 258, 30, 10, '#f6c744', 2) + T(430, 275, 'tape mark', 's', 'start')
    + rect(560, 220, 40, 280, WOOD, 3) + ''.join(thin(560, 240 + i * 25, 580 if i % 2 else 590, 240 + i * 25, INK, 3) for i in range(11)) + T(580, 540, 'ruler', 's'))
put(U, 'setup.e2.2', table(500) + bowl(400, 400, 190, '#ffb27a', True) + straw_bottle(400, 350, 140) + rect(388, 195, 30, 10, '#f6c744', 2)
    + T(500, 120, 'above the first mark', 's', 'start') + arrow(520, 135, 425, 165))
put(U, 'setup.e2.3', table(500) + bowl(400, 400, 190, '#bfe3f5', False, True) + straw_bottle(400, 350, 235) + rect(388, 195, 30, 10, '#f6c744', 2)
    + T(500, 280, 'below the first mark', 's', 'start') + arrow(520, 255, 425, 225))

# ================= balls and ripples =================
U = 'sci.the-very-small.balls-and-ripples.L3'
def tray(water='#bfe3f5'): return path('M80,260 L720,260 L680,520 L120,520Z', '#c9ced8') + path('M100,285 L700,285 L664,500 L136,500Z', water)
put(U, 'term.1', tray() + ''.join(f'<ellipse cx="400" cy="400" rx="{r * 1.5}" ry="{r * .6}" fill="none" stroke="#2f78ad" stroke-width="4"/>' for r in (30, 70, 110, 150))
    + g(path('M-14,0 L14,0 L10,-120 L-10,-120Z', '#f5c9a0'), 400, 392, 1) + T(400, 575, 'a fingertip touches still water', 's') + T(400, 70, 'rings spread out', 't'))
def rope_bump(x, y, w, h, sign, col=INK): return wl([(x + i, y - sign * h * math.exp(-((i - w) / (w * .45)) ** 2)) for i in range(0, int(w * 2) + 1, 4)], col, 6)
put(U, 'term.5', wl([(40, 360), (300, 360)], GREY, 4) + rope_bump(100, 360, 80, 70, 1, ORG) + wl([(500, 360), (760, 360)], GREY, 4) + rope_bump(540, 360, 80, 70, -1, BLUE)
    + arrow(120, 250, 220, 250) + arrow(760, 470, 660, 470) + T(200, 200, 'bump up', 's') + T(620, 520, 'bump down', 's') + T(400, 70, 'two opposite bumps travel towards each other', 's') + T(400, 580, 'where they meet, the rope looks straight', 's'))
put(U, 'term.6', rope_bump(120, 440, 70, 70, 1, ORG) + rope_bump(480, 440, 70, 70, 1, BLUE) + wl([(40, 440), (120, 440)], GREY, 4) + wl([(260, 440), (480, 440)], GREY, 4) + wl([(620, 440), (760, 440)], GREY, 4)
    + arrow(180, 330, 270, 330) + arrow(700, 330, 610, 330) + T(400, 55, 'two bumps meeting', 't')
    + wl([(240, 230), (330, 230)], GREY, 4) + wl([(330 + i, 230 - 110 * math.exp(-((i - 70) / 32) ** 2)) for i in range(0, 141, 4)], RED, 6) + wl([(470, 230), (560, 230)], GREY, 4) + T(400, 275, 'taller bump while they overlap', 's') + T(400, 560, 'then each bump carries on', 's'))
put(U, 'term.10', rect(200, 80, 400, 440, '#f2d27a', 10) + rect(280, 150, 8, 270, '#1f2440', 4) + rect(360, 150, 8, 270, '#1f2440', 4) + T(324, 480, 'two thin slits', 's') + T(400, 560, 'cut in a card', 's'))
put(U, 'term.15', thin(260, 400, 400, 270, INK, 8) + thin(540, 400, 400, 270, INK, 8) + circ(400, 270, 50, RED) + circ(260, 400, 38, '#fff') + circ(540, 400, 38, '#fff')
    + T(400, 280, 'O', 't') + T(260, 410, 'H', 't') + T(540, 410, 'H', 't') + T(400, 520, 'three small circles joined in a V', 's') + T(400, 70, 'one water molecule', 't'))
put(U, 'term.16', ''.join(circ(160 + c * 80, 150 + r * 80, 28, '#f6f6f6' if (r + c) % 2 else '#8fb8ee') for r in range(5) for c in range(6)) + T(360, 80, 'a grain of salt: atoms in neat rows', 's') + T(360, 560, 'blue and white alternate', 's'))

put(U, 'setup.e1.0', ground(300, '#d8d2c0') + ''.join(f'<line x1="{x}" y1="300" x2="{x}" y2="620" stroke="#b6af99" stroke-width="2"/>' for x in range(0, 801, 100))
    + circ(160, 440, 36, '#4aa3df') + circ(640, 440, 36, RED) + arrow(210, 440, 330, 440) + arrow(590, 440, 470, 440) + T(400, 560, 'about 40 centimetres apart', 's') + thin(160, 500, 640, 500, GREY, 3))
put(U, 'setup.e1.3', rect(120, 120, 560, 340, WHITE, 6) + ''.join(thin(120, 120 + r * 68, 680, 120 + r * 68, INK, 3) for r in range(1, 5)) + ''.join(thin(120 + c * 140, 120, 120 + c * 140, 460, INK, 3) for c in range(1, 4))
    + g(rect(-8, -90, 16, 160, '#f6c744', 3) + poly([(-8, 70), (8, 70), (0, 90)], '#f2d27a'), 720, 500, 1, 50) + T(400, 560, 'four rows, four columns', 's'))

# ================= rainwater harvesting =================
U = 'sci.water.rainwater-harvesting.L3'
def sprinkler(x, y):
    """Bottle held upside down: cap (with holes) at y, flat base 190 above."""
    body = path('M-45,-190 L45,-190 L45,-100 Q45,-60 20,-40 L20,-22 L-20,-22 L-20,-40 Q-45,-60 -45,-100Z', '#d7ecf7') + rect(-26, -22, 52, 22, RED, 4)
    return g(body, x, y) + ''.join(thin(x - 18 + i * 12, y + 20, x - 22 + i * 12, y + 90, BLUE, 4) for i in range(4))
put(U, 'setup.e1.1', table(500) + g(path('M-130,0 L130,0 L110,40 L-110,40Z', WHITE), 400, 470) + sprinkler(400, 260) + T(400, 570, 'poke about eight holes in the cap', 's'))
def funnel(x, y, fill, label):
    return (path(f'M{x - 70},{y - 90} L{x + 70},{y - 90} L{x + 25},{y} L{x - 25},{y}Z', '#d7ecf7') + rect(x - 62, y - 82, 124, 14, fill, 3) + path(f'M{x - 40},{y + 30} L{x + 40},{y + 30} L{x + 34},{y + 150} L{x - 34},{y + 150}Z', '#eaf6fb') + T(x, y + 190, label, 's'))
put(U, 'setup.e1.2', table(470) + funnel(160, 250, '#e9d29a', 'sand') + funnel(400, 250, '#6b4a3a', 'soil') + funnel(640, 250, '#e8d5b0', 'flat dough') + T(400, 560, 'a cloth over each mouth', 's'))
def tray_flat(x, y, soil='#8a6a4a', leaves=False):
    b = path(f'M{x - 160},{y} L{x + 160},{y} L{x + 140},{y + 50} L{x - 140},{y + 50}Z', STEEL) + path(f'M{x - 150},{y - 14} L{x + 150},{y - 14} L{x + 140},{y + 8} L{x - 140},{y + 8}Z', soil)
    if leaves: b += ''.join(leaf(x - 120 + i * 50, y - 16 + (i % 2) * 8, 22, 9, (i * 37) % 80 - 40, '#9a7a3a') for i in range(6))
    return b
put(U, 'setup.e2.0', table(450) + tray_flat(210, 360) + tray_flat(590, 360, leaves=True) + T(210, 520, 'bare soil', 's') + T(590, 520, 'soil with dry leaves', 's') + T(400, 70, 'one centimetre of damp soil, pressed flat', 's'))
def gutter_set(book=True):
    b = rect(100, 340, 150, 160, '#7a5a8a', 4) + g(path('M-170,0 L170,0 L170,22 L-170,22Z', STEEL) + rect(-170, -16, 340, 16, '#8a6a4a', 3), 330, 330, 1, 12)
    return b + path('M470,360 Q520,390 560,360 L560,400 L470,400Z', '#eaf6fb') + rect(480, 400, 70, 110, '#eaf6fb', 8) + T(510, 540, 'tumbler', 's') + T(175, 540, 'book', 's')
put(U, 'setup.e2.1', table(500) + gutter_set() + T(330, 250, 'tray on a slope', 's') + T(420, 420, 'gutter', 's'))
put(U, 'setup.e2.2', table(500) + gutter_set() + sprinkler(240, 220) + ''.join(drop(480 + k * 8, 430 + k * 14, .4, '#a9794a') for k in range(2)) + T(240, 580, 'sprinkle across the top, slowly', 's'))
put(U, 'setup.e3.0', table(520) + jar(240, 120, 320, 400, '#e9d29a', .7) + rect(243, 346, 314, 171, '#b99a64', 8, 'opacity=".9" style="stroke-width:0"') + thin(560, 346, 600, 346, INK, 3) + T(660, 352, 'wet', 's') + T(660, 440, '4 cm', 's') + thin(600, 346, 600, 517, INK, 3)
    + T(400, 570, 'water soaks up from the bottom', 's') + thin(560, 290, 600, 290, INK, 3) + T(680, 296, 'dry sand', 's'))
put(U, 'setup.e3.1', table(520) + jar(240, 120, 320, 400, '#e9d29a', .7) + rect(243, 346, 314, 171, '#b99a64', 8, 'opacity=".9" style="stroke-width:0"')
    + rect(262, 290, 26, 150, '#f6c744', 4) + path('M262,370 Q250,430 290,440 L290,370Z', '#6aa9d3', 'opacity=".7"') + T(400, 570, 'a small well fills with seeping water', 's') + T(130, 300, 'spoon handle', 's'))

# ================= models and diagrams =================
U = 'sci.how-we-know.models-and-diagrams.L3'
def orange(x, y, r, lit=None):
    b = circ(x, y, r, '#f28c28')
    if lit: b += f'<path d="M{x},{y - r} A{r},{r} 0 0 {lit} {x},{y + r}Z" fill="#2a2f45" opacity=".55"/>'
    return b
put(U, 'term.30', circ(270, 330, 70, '#fff') + ''.join(rect(x, y, 22, 22, '#f4f4f4', 3, 'transform="rotate(%d %d %d)"' % (r, x + 11, y + 11)) for x, y, r in ((220, 300, 10), (250, 285, 25), (280, 305, 5), (240, 330, 40), (275, 340, 15), (300, 320, 30)))
    + rect(520, 300, 60, 60, '#fff', 6, 'transform="rotate(12 550 330)"') + arrow(380, 300, 500, 310) + T(270, 450, 'a pinch of salt', 's') + T(550, 450, 'one grain, pulled out', 's') + T(400, 70, 'a very small piece of a big pile', 't'))
put(U, 'term.18', path('M120,100 Q120,70 150,70 L650,70 Q680,70 680,100 L680,200 Q680,230 650,230 L330,230 L260,290 L270,230 L150,230 Q120,230 120,200Z', WHITE)
    + T(400, 160, 'I think it will stop', 't') + rect(280, 380, 240, 150, '#c8a870', 8) + thin(280, 420, 520, 420, INK, 3) + T(400, 590, 'a guess made before the test', 's'))
put(U, 'setup.e2.0', rect(100, 140, 600, 330, WHITE, 6) + thin(180, 290, 240, 350, INK, 8) + thin(240, 290, 180, 350, INK, 8) + circ(560, 305, 24, INK)
    + rect(150, 505, 500, 40, '#f6c744', 4) + ''.join(thin(150 + i * 50, 505, 150 + i * 50, 525 if i % 5 else 535, INK, 3) for i in range(11)) + T(400, 585, 'ruler: 10 centimetres', 's'))
put(U, 'setup.e3.0', thin(400, 40, 400, 560, '#8a5a3a', 12) + orange(400, 300, 190) + f'<circle cx="400" cy="118" r="20" fill="none" stroke="{INK}" stroke-width="5"/>' + dot(400, 300, 8, '#1f2440')
    + T(590, 130, 'ring round the top', 's', 'start') + thin(408, 300, 610, 300, INK, 3) + T(620, 306, 'dot in the middle', 's', 'start') + T(400, 590, 'a pencil pushed through', 's'))
put(U, 'setup.e3.1', rect(0, 480, 800, 140, '#2a2f45', 0) + rect(40, 400, 110, 90, '#c8693a', 4) + rect(60, 330, 80, 70, '#4a4f6a', 6) + path('M150,350 L420,230 L420,400Z', '#ffe9a0', 'opacity=".55" style="stroke-width:0"') + circ(150, 370, 16, '#ffe9a0')
    + orange(560, 315, 110, 1) + T(130, 540, 'torch on books', 's') + T(560, 540, 'orange, half lit', 's') + thin(160, 580, 560, 580, '#fff6e0', 4) + T(360, 570, '50 cm', 's'))
# ================= houses and shelter =================
U = 'sci.making-things.houses-and-shelter.L3'
put(U, 'term.13', ground(440, WOOD) + g(path('M-90,0 Q-70,60 0,60 Q70,60 90,0 Q40,-24 0,-10 Q-40,-24 -90,0Z', '#b5603a') + path('M-90,0 Q-120,-10 -110,-24 Q-70,-10 -50,-6Z', '#b5603a') + path('M0,-10 Q-10,-50 0,-70 Q10,-50 0,-10Z', '#f6c744'), 230, 340, 1.5)
    + pot(580, 370, 1.5, '#b5603a') + seedling(580, 268, 1.5) + T(230, 530, 'diya', 's') + T(580, 530, 'flower pot', 's') + T(400, 70, 'both are baked clay', 't'))


put(U, 'setup.old1.0', table(480) + jar(290, 190, 220, 290, '#bfd8e6', .66) + rect(270, 160, 260, 12, '#e8e8f0', 4) + rect(293, 440, 214, 36, '#8a6a4a', 6) + drop(520, 210, .8) + T(400, 560, 'three spoons of soil, water two thirds up', 's'))
put(U, 'setup.old1.2', table(480) + jar(290, 140, 220, 340, '#dce6ee') + rect(293, 380, 214, 97, '#d9c07a', 6) + rect(293, 340, 214, 40, '#b99a64', 0) + rect(293, 322, 214, 18, '#8a6a4a', 0) + T(580, 450, 'gritty sand', 's', 'start') + T(580, 360, 'silt', 's', 'start') + T(580, 330, 'clay', 's', 'start') + thin(510, 440, 570, 440, INK, 3) + thin(510, 360, 570, 360, INK, 3) + thin(510, 331, 570, 331, INK, 3)
    + T(400, 570, 'cloudy water above the layers', 's'))

# ================= materials =================
U = 'sci.materials.testing-materials.L3'
put(U, 'term.26', ground(430, WOOD) + rect(180, 340, 400, 90, WHITE, 10) + thin(200, 380, 480, 380, '#f1f1f1', 10) + g(rect(-70, -14, 150, 28, '#aab0bd', 14) + circ(-70, 0, 34, '#aab0bd') + circ(-70, 0, 14, CREAM) + poly([(80, -14), (110, -14), (110, 0), (95, 0), (95, 14), (80, 14)], '#8f95a3'), 560, 330, 1, 20)
    + T(380, 480, 'a steel key scratches a stick of chalk', 's') + T(380, 70, 'the key is harder than chalk', 't'))
put(U, 'term.29', path('M260,120 L540,120 L560,470 L240,470Z', '#e8f4fb') + path('M260,120 L540,120 L538,160 L262,160Z', '#4aa3df') + rect(320, 230, 160, 130, '#4aa3df', 6) + T(400, 305, 'MILK', 't')
    + path('M360,120 L380,140 L400,120', 'none') + thin(540, 160, 500, 160, RED, 6) + thin(500, 160, 470, 120, RED, 6) + T(640, 190, 'small notch', 's') + T(400, 540, 'a tear starts at the notch', 's'))

put(U, 'expl.10', ''.join(rect(320, 100 + i * 42, 160, 32, '#e9d29a' if i else '#e8e8f0', 4) + T(400, 124 + i * 42, f'{10 - i}', 's') for i in range(10))
    + T(560, 124, 'diamond', 's', 'start') + T(560, 478, 'talc', 's', 'start') + T(60, 441, 'fingernail', 's', 'start') + T(60, 341, 'key', 's', 'start') + T(60, 299, 'glass bangle', 's', 'start') + thin(190, 434, 316, 434, INK, 3) + thin(190, 334, 316, 334, INK, 3) + thin(210, 292, 316, 292, INK, 3)
    + T(400, 580, 'harder things scratch softer ones', 's'))

U = 'sci.materials.using-materials.L3'
put(U, 'term.19', el(130, 190, 70, 100, STEEL) + rect(110, 280, 40, 230, STEEL, 18)
    + zoom(560, 300, 180, ''.join(circ(430 + c * 52 + (r % 2) * 26, 170 + r * 46, 24, '#aab0bd') for r in range(6) for c in range(5))) + arrow(215, 300, 370, 300) + T(130, 560, 'steel spoon', 's') + T(560, 560, 'tiny packed balls', 's'))

# ================= plants =================
U = 'sci.plants.plant-variety.L3'
put(U, 'term.18', path('M80,300 Q400,160 720,300 Q400,380 80,300Z', GREEN) + path('M80,300 Q400,240 720,300 Q400,330 80,300Z', '#e9f2c9') + ''.join(circ(190 + i * 84, 290, 30, '#9a7a3a') for i in range(6)) + T(400, 460, 'an open pod with round seeds', 's'))
def spice_bowl(x, label, inner):
    return path(f'M{x - 80},360 Q{x - 80},450 {x},450 Q{x + 80},450 {x + 80},360Z', '#f4efe6') + inner + T(x, 505, label, 's')
put(U, 'term.19', table(330) + spice_bowl(120, 'cumin', ''.join(el(90 + (i % 4) * 20, 350 + (i // 4) * 12, 11, 4, '#8a6a3a', 15 * i) for i in range(8)))
    + spice_bowl(300, 'cinnamon', rect(235, 335, 130, 24, '#a4582d', 12, 'transform="rotate(-8 300 347)"') + rect(250, 355, 100, 20, '#b86a3a', 10, 'transform="rotate(6 300 365)"'))
    + spice_bowl(500, 'cloves', ''.join(thin(460 + i * 16, 372, 464 + i * 16, 340, '#4a2a1a', 6) + circ(464 + i * 16, 338, 6, '#4a2a1a') for i in range(6)))
    + spice_bowl(690, 'ginger', path('M635,365 Q650,330 680,350 Q700,320 730,350 Q750,375 715,385 Q680,395 635,385Z', '#e0c58a')))
# ================= seed dispersal =================
U = 'sci.seeds-and-life-cycles.seed-dispersal.L3'
put(U, 'term.4', ground(400, '#8a6a4a') + thin(400, 400, 400, 270, DGREEN, 12) + el(340, 260, 60, 28, GREEN, -25) + el(460, 260, 60, 28, GREEN, 25) + el(400, 405, 28, 18, '#e9d29a') + T(400, 500, 'two first leaves, a stem and soil', 's') + T(400, 70, 'a tiny seedling', 't'))
put(U, 'term.5', rect(560, 100, 200, 300, SKY, 8) + thin(660, 100, 660, 400, INK, 5) + thin(560, 250, 760, 250, INK, 5) + ground(440, '#8a6a4a')
    + ''.join(wl([(80 + i * 85, 440), (95 + i * 85, 380), (130 + i * 85, 330)], DGREEN, 8) + el(130 + i * 85, 325, 24, 11, GREEN, 30) for i in range(5)) + arrow(520, 250, 440, 270)
    + T(300, 520, 'the seedlings lean towards the window', 's') + T(660, 70, 'window', 's'))
put(U, 'term.8', path('M60,200 Q220,130 380,200 Q220,260 60,200Z', GREEN) + ''.join(circ(110 + i * 55, 200, 18, '#9ec03a') for i in range(5)) + T(220, 280, 'pea pod, split open', 's')
    + path('M100,380 L560,350 L565,368 L105,400Z', '#7a6a3a') + T(330, 440, 'drumstick pod', 's') + circ(680, 330, 70, '#e8593b') + path('M650,270 L680,250 L710,270 L690,285Z', DGREEN) + T(680, 440, 'tomato', 's') + T(400, 560, 'three fruits, three shapes', 's'))
put(U, 'term.20', circ(250, 300, 100, '#8a3a1a') + circ(550, 300, 100, GREEN) + thin(250, 200, 250, 170, '#6b4a2a', 8) + thin(550, 200, 550, 170, '#6b4a2a', 8) + T(250, 460, 'ripe ber', 's') + T(550, 460, 'unripe ber', 's'))
put(U, 'term.32', circ(210, 300, 70, '#8a5a3a') + ''.join(thin(210 + 70 * math.cos(a), 300 + 70 * math.sin(a), 210 + 105 * math.cos(a), 300 + 105 * math.sin(a), '#8a5a3a', 5) + circ(210 + 105 * math.cos(a), 300 + 105 * math.sin(a), 4, INK) for a in [k * math.pi / 6 for k in range(12)])
    + rect(430, 200, 300, 40, '#4a4f6a', 6) + ''.join(thin(445 + i * 20, 240, 445 + i * 20, 258, '#4a4f6a', 4) for i in range(14)) + rect(430, 290, 300, 40, '#c9ced8', 6) + T(210, 460, 'burr with tiny hooks', 's') + T(580, 400, 'hook-and-loop strip', 's'))
put(U, 'setup.e1.0', ''.join(f'<g>' + ''.join(circ(x + (i % 5) * 26 - 52 + (j % 2) * 8, 150 + (i // 5) * 22 + j * 0, 10, c) for i in range(20)) + T(x, 300, n, 's') + '</g>' for j, (x, c, n) in enumerate(((140, RED, 'red'), (310, YEL, 'yellow'), (480, GREEN, 'green'), (650, '#8a5a3a', 'brown'))))
    + T(400, 450, '20 paper dots of each colour', 's'))
put(U, 'setup.e2.0', jar(280, 180, 240, 300, '#bfe3f5', .8) + ''.join(el(340 + i * 22, 222 + (i % 2) * 6, 9, 6, '#d9a56b', 20 * i) for i in range(10)) + table(480) + T(400, 560, 'ten coriander seeds float on the water', 's'))

put('sci.environment.swachh-bharat.L3', 'term.33', circ(255, 300, 110, '#eaf6fb') + circ(545, 300, 110, '#eaf6fb') + path('M365,285 Q400,250 435,285', 'none')
    + thin(145, 300, 70, 270, INK, 8) + thin(655, 300, 730, 270, INK, 8)
    + T(255, 308, 'Swachh', 't') + T(545, 308, 'Bharat', 't') + T(400, 520, 'one pair of spectacles, one clear view', 's'))
put('sci.states.expanding-when-hot.L3', 'term.21', T(200, 70, 'cold', 't') + T(580, 70, 'hot', 't') + rect(60, 180, 280, 24, RED, 0) + rect(60, 204, 280, 24, BLUE, 0)
    + path('M440,300 Q560,120 700,260 L690,285 Q570,160 450,330Z', BLUE) + path('M440,300 Q560,120 700,260 L720,240 Q570,70 425,270Z', RED)
    + T(200, 170, 'brass', 's') + T(200, 260, 'steel', 's') + T(400, 460, 'two metals joined face to face', 's') + T(400, 520, 'one grows more, so the strip bends', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

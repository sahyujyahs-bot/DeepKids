"""Code-drawn diagrams for Science units: germs L4, helpful microbes L4, microbes everywhere L4, parasites L4, viruses L4,
brain and nerves L4, brain habits L4, sense of self L4, describing motion L4, momentum L4.
python3 app/build/drawings_py/l45_h149.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None, extra=''): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, r=40): return thin(x - r, y - r, x + r, y + r, RED, 10) + thin(x - r, y + r, x + r, y - r, RED, 10)
def wiggle(x0, y0, L, amp, wl, col=INK, w=5): return f'<polyline points="{" ".join(f"{x0 + i},{y0 + amp * math.sin(2 * math.pi * i / wl):.0f}" for i in range(0, int(L) + 1, 6))}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def bubbles(pts, r=9): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r - (k % 3) * 2}" fill="#fff" stroke="{INK}" stroke-width="3" opacity=".9"/>' for k, (x, y) in enumerate(pts))
def virus(x, y, r=40, f='#c47ad9', sp=RED):
    b = ''.join(thin(x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 16), y + math.sin(a) * (r + 16), INK, 4) + dot(x + math.cos(a) * (r + 18), y + math.sin(a) * (r + 18), 5, sp) for a in [k * math.pi / 5 for k in range(10)])
    return b + circ(x, y, r, f)
def rod(x, y, w=110, h=44, f='#9bd36b', rot=0): return el(x, y, w / 2, h / 2, f, rot) + dot(x - w / 5, y, 5, '#3b7a2c')
def yeast(x, y, r=40, f='#f1d98a'): return circ(x, y, r, f) + circ(x - r * .25, y + r * .1, r * .25, '#d9b95a')
def bottle(x, y, f, fill=.6, h=190):
    b = f'<path class="o" d="M{x-34},{y} L{x-34},{y-h+60} Q{x-34},{y-h+90} {x-14},{y-h+70} L{x-14},{y-h} L{x+14},{y-h} L{x+14},{y-h+70} Q{x+34},{y-h+90} {x+34},{y-h+60} L{x+34},{y}Z" fill="#eef7fb"/>'
    return b + f'<path d="M{x-31},{y-3} L{x-31},{y-h*fill} L{x+31},{y-h*fill} L{x+31},{y-3}Z" fill="{f}" stroke="none"/>'
def glass(x, y, w=130, h=190, f='#f3d98b', fill=.7):
    return f'<path d="M{x-w/2+6},{y-h*fill} L{x+w/2-6},{y-h*fill} L{x+w/2-12},{y-4} L{x-w/2+12},{y-4}Z" fill="{f}"/>' + f'<path class="o n" d="M{x-w/2},{y-h} L{x-w/2+12},{y} L{x+w/2-12},{y} L{x+w/2},{y-h}"/>'
def house(x, y, f, s=1): return sc(f'<polygon class="o" points="-26,22 -26,-6 0,-30 26,-6 26,22" fill="{f}"/><rect x="-6" y="4" width="12" height="18" fill="{INK}"/>', x, y, s)
def phage(x, y, s=1):
    b = ''.join(thin(0, 50, k * 26, 85, INK, 4) for k in (-1, 0, 1)) + f'<rect class="o" x="-9" y="10" width="18" height="44" fill="#ffd84a"/><polygon class="o" points="-26,-30 0,-48 26,-30 26,0 0,14 -26,0" fill="#6fcf97"/>'
    return sc(b, x, y, s)
def pot(x, y, w=240, h=150, milk='#fffdf5'):
    return rect(x - w / 2, y, w, h, STEEL, 14) + el(x, y + 4, w / 2 - 6, 22, milk) + rect(x + w / 2, y + 30, 36, 14, STEEL, 6) + rect(x - w / 2 - 36, y + 30, 36, 14, STEEL, 6)
def spoon(x, y, curd=True): return rect(x - 6, y - 150, 12, 150, STEEL, 5) + el(x, y, 30, 22, STEEL) + (el(x, y - 4, 24, 13, '#fffdf5') if curd else '')
def ruler(x, y, w, n, lab=None):
    b = rect(x, y, w, 46, YEL, 4)
    for k in range(n + 1): b += thin(x + k * w / n, y, x + k * w / n, y + (28 if k % 5 == 0 else 16), INK, 3)
    return b
def arrow_t(x1, y1, x2, y2, s=None):
    return arrow(x1, y1, x2, y2) + (T((x1 + x2) / 2, (y1 + y2) / 2 - 12, s) if s else '')

def amoeba(x, y, s=1, f='#cfe8f5'):
    return sc(path('M-70,0 Q-60,-50 -20,-55 Q10,-85 40,-50 Q85,-40 70,0 Q85,40 30,52 Q0,80 -30,50 Q-85,45 -70,0Z', f) + circ(-5, 0, 20, '#8fb7d6'), x, y, s)
def cyst(x, y, r=45): return circ(x, y, r, '#d9c79a') + circ(x, y, r - 14, '#f0e6c8') + circ(x, y, 12, '#a88f4e')
def mesh(x, y, w, gap, f='#fff'):
    b = rect(x, y, w, w, f, 4)
    for k in range(1, int(w / gap)): b += thin(x + k * gap, y, x + k * gap, y + w, INK, 3) + thin(x, y + k * gap, x + w, y + k * gap, INK, 3)
    return b
def branch(x, y, ang, L, depth):
    x2, y2 = x + math.cos(ang) * L, y + math.sin(ang) * L
    b = thin(x, y, x2, y2, '#fffdf5', 7 - depth)
    return b + (branch(x2, y2, ang - .5, L * .72, depth + 1) + branch(x2, y2, ang + .45, L * .75, depth + 1) if depth < 4 else '')
def icosa(cx, cy, R):
    A = [(cx + R * math.sin(math.radians(72 * k)), cy - R * math.cos(math.radians(72 * k))) for k in range(5)]
    B = [(cx + R * math.sin(math.radians(72 * k + 36)), cy - R * math.cos(math.radians(72 * k + 36))) for k in range(5)]
    b = ''
    for k in range(5):
        b += poly([(cx, cy), A[k], A[(k + 1) % 5]], '#f6d56a' if k % 2 else '#f0c24a') + poly([A[k], B[k], A[(k + 1) % 5]], '#c47ad9' if k % 2 else '#b45fcf')
    return b

G = 'sci.microorganisms.germs.L4'
def germ_ab(cx, cy, r, ang, ab=True):
    a = math.radians(ang)
    b = f'<polygon class="o" points="-12,4 12,4 0,-24" fill="{RED}"/>'
    if ab: b += tube('M0,-100 L0,-62', 10, BLUE) + tube('M0,-62 L-26,-30', 10, BLUE) + tube('M0,-62 L26,-30', 10, BLUE)
    return f'<g transform="translate({cx + math.sin(a) * (r - 4):.0f} {cy - math.cos(a) * (r - 4):.0f}) rotate({ang})">{b}</g>'
put(G, 'term.4', title('Antibodies fit like keys') + circ(400, 330, 105, '#9bd36b') + dot(370, 340, 6, '#3b7a2c') + dot(430, 360, 6, '#3b7a2c')
    + germ_ab(400, 330, 105, 0) + germ_ab(400, 330, 105, 65) + germ_ab(400, 330, 105, -65) + germ_ab(400, 330, 105, 150, False) + germ_ab(400, 330, 105, -150, False)
    + T(560, 170, 'antibody', 's', 'start') + arrow(555, 175, 440, 205) + T(600, 450, 'knob on the germ', 's', 'start') + arrow(595, 440, 540, 395))
put(G, 'term.5', title('A tablet for bacteria only') + rect(50, 230, 210, 90, '#e4e7ee', 10) + ''.join(el(90 + k * 48, 275, 20, 13, [PINK, '#fff', PINK, '#fff'][k]) for k in range(4)) + T(155, 355, 'antibiotic tablets', 's')
    + arrow(275, 275, 335, 275) + rod(440, 275, 130, 56) + cross(440, 275, 50) + T(440, 375, 'bacterium', 's') + virus(655, 275, 42) + T(655, 375, 'virus: left alone', 's') + T(400, 470, 'no tablet for a cold or flu', 's'))
put(G, 'term.6', title('Block the copying machine') + el(400, 320, 320, 190, '#cfeaf5') + wiggle(140, 320, 100, 16, 40, '#c47ad9', 7) + T(190, 380, 'virus gene', 's')
    + rect(310, 255, 34, 130, RED, 6) + T(327, 420, 'blocker', 's') + rect(470, 270, 180, 100, '#f6c744', 14) + circ(520, 320, 26, '#fff') + circ(600, 320, 26, '#fff') + T(560, 410, 'copying machine', 's')
    + arrow(250, 320, 300, 320) + T(560, 255, 'no copies made', 's') + cross(560, 320, 0))
put(G, 'term.16', title('A second dose lifts protection') + thin(100, 500, 720, 500, INK, 4) + thin(100, 500, 100, 120, INK, 4) + T(100, 110, 'protection', 's')
    + f'<polyline points="100,490 190,300 300,400 400,440 460,460 520,200 640,260 720,330" fill="none" stroke="{GREEN}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
    + arrow(190, 560, 190, 510) + T(190, 585, 'dose 1', 's') + arrow(520, 560, 520, 510) + T(520, 585, 'dose 2', 's') + thin(200, 530, 510, 530, GREY, 3) + T(355, 524, 'gap', 's') + T(320, 360, 'falls', 's') + T(650, 230, 'higher, lasts', 's'))
put(G, 'expl.4', title('Why a tablet bursts only bacteria') + rect(70, 85, 90, 40, '#e4e7ee', 8) + el(95, 105, 14, 9, PINK) + el(135, 105, 14, 9, '#fff') + thin(115, 125, 200, 220, INK, 4)
    + el(190, 330, 105, 85, '#9bd36b') + '<ellipse cx="190" cy="330" rx="118" ry="98" fill="none" stroke="#3b7a2c" stroke-width="14"/>' + ''.join(thin(190 + math.cos(a) * 118, 330 + math.sin(a) * 98, 190 + math.cos(a) * 150, 330 + math.sin(a) * 125, RED, 6) for a in [k * math.pi / 4 + .3 for k in range(8)]) + T(190, 495, 'bacterium:', 's') + T(190, 525, 'wall bursts', 's')
    + circ(400, 330, 82, '#f4c7b6') + circ(400, 330, 26, '#c47a7a') + T(400, 495, 'human cell:', 's') + T(400, 525, 'no wall', 's') + virus(635, 330, 52) + T(635, 495, 'virus:', 's') + T(635, 525, 'no wall', 's') + T(95, 215, 'thick wall', 's') + T(400, 575, 'the tablet attacks the wall', 's'))
put(G, 'expl.9', title('Four ways to make a vaccine') + rect(340, 410, 120, 150, '#e4e7ee', 14) + rect(360, 370, 80, 44, '#c8a165', 6) + rect(348, 440, 104, 70, '#f9d3da', 4) + T(400, 482, 'vaccine', 's')
    + circ(160, 190, 62, '#c9ced8') + thin(130, 160, 190, 220, RED, 7) + thin(130, 220, 190, 160, RED, 7) + T(160, 290, 'killed germ', 's')
    + circ(330, 190, 62, '#d9efc5') + el(330, 190, 30, 16, '#fff', 10) + T(325, 290, 'weak germ', 's')
    + circ(500, 190, 62, '#e6d7f2') + ''.join(poly([(500 + dx, 150 + dy), (520 + dx, 190 + dy), (480 + dx, 190 + dy)], '#c47ad9') for dx, dy in [(0, 0)]) + T(500, 290, 'piece of coat', 's')
    + circ(670, 190, 62, '#fbe7b0') + poly([(670, 142), (684, 176), (720, 176), (692, 198), (702, 232), (670, 212), (638, 232), (648, 198), (620, 176), (656, 176)], '#f6c744') + T(670, 290, 'harmless poison', 's')
    + arrow(370, 365, 200, 305) + arrow(390, 365, 330, 305) + arrow(410, 365, 480, 305) + arrow(430, 365, 640, 305))
put(G, 'expl.10', title('Many vaccinated houses protect the rest') + ''.join(house(110 + c * 100, 150 + r * 105, RED if (r, c) == (1, 3) else '#fff' if (r, c) in ((0, 1), (2, 5), (3, 2)) else '#7ec97e', 1.3) for r in range(4) for c in range(7))
    + arrow(436, 258, 456, 258) + thin(466, 238, 466, 278, RED, 8)
    + circ(130, 575, 12, '#7ec97e') + T(150, 582, 'vaccinated', 's', 'start') + circ(330, 575, 12, '#fff') + T(350, 582, 'not vaccinated', 's', 'start') + circ(560, 575, 12, RED) + T(580, 582, 'ill', 's', 'start'))
put(G, 'expl.12', title('Boosters, and a changed lock') + thin(60, 470, 400, 470, INK, 4) + thin(60, 470, 60, 120, INK, 4) + T(60, 105, 'protection', 's', 'start')
    + f'<polyline points="60,170 150,330 170,330 170,200 260,360 290,360 290,170 395,330" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linejoin="round"/>' + arrow(170, 440, 170, 340) + arrow(290, 440, 290, 340) + T(170, 500, 'booster', 's') + T(290, 500, 'booster', 's')
    + rect(500, 330, 200, 130, '#c9ced8', 14) + path('M550,330 L550,300 A50,45 0 0 1 650,300 L650,330', 'none', 14) + poly([(600, 365), (610, 388), (632, 388), (614, 402), (621, 424), (600, 411), (579, 424), (586, 402), (568, 388), (590, 388)], INK)
    + circ(600, 130, 22, ORG) + rect(594, 150, 12, 90, ORG, 3) + rect(606, 200, 20, 11, ORG, 2) + rect(606, 222, 14, 11, ORG, 2) + cross(600, 385, 22) + T(600, 495, 'virus changed its lock', 's') + T(600, 525, 'old key does not fit', 's'))
def bact_in_panel(cx, cy): return rect(cx - 110, cy - 55, 220, 110, '#9bd36b', 50)
put(G, 'expl.14', title('A phage uses a bacterium') + bact_in_panel(130, 380) + phage(130, 270, .9) + T(130, 520, '1 lands, sends', 's') + T(130, 550, 'its gene in', 's')
    + bact_in_panel(400, 380) + ''.join(phage(335 + k * 65, 380 + (k % 2) * 8, .4) for k in range(3)) + T(400, 520, '2 new phages', 's') + T(400, 550, 'built inside', 's')
    + ''.join(thin(670 + math.cos(a) * 80, 380 + math.sin(a) * 52, 670 + math.cos(a) * 125, 380 + math.sin(a) * 88, RED, 6) for a in [k * math.pi / 3 + .4 for k in range(6)]) + path('M575,380 Q600,330 640,345 Q670,320 700,345 Q745,340 760,385 Q740,430 700,420 Q670,445 640,425 Q600,440 575,380Z', '#c8e6a8')
    + phage(610, 270, .4) + phage(720, 270, .4) + phage(670, 480, .4) + T(670, 560, '3 bursts open', 's'))



H = 'sci.microorganisms.helpful-microbes.L4'
SUG = '#f7a8c4'
put(H, 'term.1', title('Bacteria are very tiny') + rod(230, 270, 260, 100) + dot(180, 262, 8, '#3b7a2c') + circ(570, 270, 60, '#9bd36b') + dot(560, 262, 8, '#3b7a2c')
    + T(230, 360, 'rod-shaped', 's') + T(570, 360, 'round', 's') + thin(100, 440, 360, 440, INK, 5) + thin(100, 425, 100, 455, INK, 5) + thin(360, 425, 360, 455, INK, 5) + T(230, 485, '0.002 mm long', 't') + T(230, 525, 'a few thousandths of a millimetre', 's') + T(400, 150, 'drawn very big', 's'))
put(H, 'term.2', title('Fungi: three kinds') + path('M130,380 Q130,230 240,230 Q350,230 350,380Z', '#d9a066') + rect(215, 380, 50, 110, '#f3e6cc', 8) + ''.join(dot(x, y, 9, '#f3e6cc') for x, y in ((190, 300), (250, 280), (290, 340)))
    + T(240, 540, 'mushroom', 's') + rect(430, 280, 190, 190, '#ecc77f', 40) + el(520, 340, 50, 34, '#5f9d4a') + el(560, 420, 30, 22, '#5f9d4a') + T(525, 540, 'mould on bread', 's')
    + yeast(710, 380, 45) + T(710, 540, 'yeast', 's') + T(400, 150, 'all are fungi', 's'))
put(H, 'term.3', title('A yeast cell buds') + yeast(340, 320, 110) + yeast(470, 250, 45) + arrow(560, 200, 495, 232) + T(620, 190, 'new bud', 's') + T(340, 480, 'parent cell', 's') + T(400, 560, 'the bud grows, then breaks off', 's'))
put(H, 'term.4', title('Microbes eat sugar, make gas') + path('M150,330 L650,330 Q630,520 400,540 Q170,520 150,330Z', '#fff1c9') + path('M150,330 L650,330 Q630,520 400,540 Q170,520 150,330Z', 'none') + el(400, 330, 250, 28, '#fffaf0')
    + ''.join(el(x, y, 20, 11, '#9bd36b', r) for x, y, r in ((270, 420, 20), (400, 460, -10), (520, 410, 30))) + ''.join(dot(x, y, 7, SUG) for x, y in ((240, 400), (330, 440), (470, 440), (560, 430)))
    + bubbles([(280, 300), (350, 250), (430, 190), (500, 270), (560, 200), (380, 130)], 18) + T(670, 120, 'gas bubbles', 's') + T(130, 470, 'microbe', 's') + T(130, 500, 'eats sugar', 's', 'middle'))
put(H, 'term.5', title('Yeast and sugar: bubbles!') + glass(400, 520, 220, 330, '#f3d98b', .78) + ''.join(dot(x, y, 5, '#fff') for x, y in ((360, 470), (420, 490), (450, 440), (380, 410), (410, 360))) + bubbles([(340, 330), (400, 290), (450, 330), (380, 240), (430, 200), (360, 140)], 16) + T(660, 260, 'bubbles', 's') + T(660, 290, 'of gas', 's') + arrow(600, 270, 470, 280) + T(140, 480, 'yeast + sugar', 's') + T(140, 510, 'in water', 's'))
put(H, 'term.6', title('Sour curd: sugar to acid') + rect(80, 280, 140, 130, '#eef3f7', 60) + el(150, 290, 70, 14, '#fffdf5') + T(150, 450, 'curd tastes sour', 's')
    + ''.join(circ(430 + math.cos(a) * 44, 290 + math.sin(a) * 44, 15, SUG) for a in [k * math.pi / 3 for k in range(6)]) + T(430, 380, 'milk sugar', 's') + rod(580, 180, 90, 36) + T(580, 140, 'bacteria', 's') + arrow(500, 290, 630, 290) + circ(690, 290, 36, '#f6c744') + T(690, 390, 'sour acid', 's') + arrow(255, 340, 340, 290))
put(H, 'term.7', title('A spoon of curd as starter') + pot(400, 330, 280, 170, '#fffdf5')
    + spoon(400, 310) + T(630, 330, 'warm milk', 's') + T(260, 170, 'a spoon of', 's') + T(260, 200, 'starter curd', 's') + T(400, 570, 'a little curd turns the whole pot', 's'))
put(H, 'term.8', title('Dough holds the gas') + path('M120,330 Q180,170 400,200 Q640,170 690,330 Q650,470 400,460 Q170,470 120,330Z', '#f1d9a8') + ''.join(circ(x, y, r, '#fff6e0') for x, y, r in ((280, 320, 22), (400, 280, 16), (500, 350, 26), (360, 390, 14), (580, 290, 12))) + T(400, 540, 'stretchy dough net holds gas bubbles', 's') + T(400, 130, 'pulled thin, it does not tear', 's'))
put(H, 'term.13', title('A leaf becomes soil') + ''.join(rect(40 + k * 250, 150, 220, 300, '#e9dcc1', 14) for k in range(3)) + sc(path('M0,0 Q40,-60 100,-80 Q110,-20 40,20Z', '#5fae4a'), 100, 290) + sc(path('M0,0 Q40,-60 100,-80 Q110,-20 40,20Z', '#b0883a'), 380, 290) + dot(450, 250, 9, '#6b4a3a') + dot(420, 280, 8, '#6b4a3a')
    + rect(540, 380, 200, 60, '#5b3d2a', 6) + path('M590,380 Q590,320 640,320 Q690,320 690,380Z', '#e8c9a0') + rect(630, 380, 20, 30, '#f3e6cc', 4) + ''.join(dot(x, 405, 5, '#c8a77a') for x in (565, 720, 700)) + T(150, 480, 'fresh leaf', 's') + T(400, 480, 'rotting', 's') + T(640, 480, 'dark soil', 's')
    + arrow(265, 300, 285, 300) + arrow(515, 300, 535, 300) + T(400, 120, 'microbes and mushrooms do the work', 's'))
put(H, 'term.14', title('A fair test needs a control') + ''.join(bottle(150 + k * 165, 400, '#f3d98b') for k in range(4)) + ''.join(bubbles([(150 + k * 165 - 12, 350 - j * 28) for j in range(3 - (k % 2))], 8 + j) for k, j in ((1, 0), (2, 1), (3, 0)))
    + ''.join(T(150 + k * 165, 440, 'yeast', 's') for k in (1, 2, 3)) + T(150, 440, 'no yeast', 's') + T(150, 480, 'the control', 't') + arrow(150, 150, 150, 215) + T(150, 135, 'no bubbles', 's'))
put(H, 'expl.0', title('Sugar in, three things out') + circ(260, 320, 110, '#9bd36b') + dot(235, 310, 7, '#3b7a2c') + dot(290, 345, 7, '#3b7a2c') + T(260, 475, 'microbe', 's') + ''.join(circ(60 + k * 12, 250 + k * 60, 14, SUG) for k in range(3)) + T(80, 200, 'sugar', 's') + arrow(125, 320, 148, 320)
    + arrow(375, 250, 520, 190) + arrow(375, 320, 520, 320) + arrow(375, 390, 520, 450) + bubbles([(600, 175), (650, 200), (630, 150)], 16) + T(720, 230, 'gas', 's') + circ(620, 320, 28, '#f6c744') + T(720, 330, 'acid', 's') + path('M600,420 L640,420 L640,480 L600,480Z', '#e8d8f2') + T(720, 460, 'alcohol', 's') + T(400, 560, 'which one depends on the microbe', 's'))
put(H, 'expl.1', title('How yeast makes a new cell') + yeast(160, 300, 80) + yeast(400, 310, 80) + yeast(450, 235, 34) + yeast(630, 330, 80) + yeast(745, 270, 40) + arrow(255, 300, 300, 300) + arrow(500, 300, 540, 300)
    + T(160, 440, 'resting cell', 's') + T(430, 440, 'a bud starts', 's') + T(660, 440, 'bud breaks off', 's') + T(400, 520, 'one cell becomes two', 's'))
put(H, 'expl.4', title('Microbes like it warm') + rect(330, 110, 60, 380, '#eef7fb', 30) + circ(360, 490, 52, RED) + rect(346, 260, 28, 230, RED, 6)
    + rect(60, 400, 220, 90, '#bfe3f5', 10) + T(170, 385, 'fridge: slow', 's') + rod(170, 445, 80, 34, '#9bd36b') + rect(60, 230, 220, 120, '#cfe8a8', 10) + T(170, 215, 'warm: busy', 's') + rod(170, 290, 90, 38, '#9bd36b') + bubbles([(130, 260), (215, 255)], 9)
    + rect(460, 110, 250, 100, '#f9c1b3', 10) + T(585, 100, 'hot: too much', 's') + rod(585, 165, 90, 38, '#c9ced8') + cross(585, 165, 26) + thin(280, 445, 330, 445, INK, 3) + thin(280, 290, 330, 290, INK, 3) + thin(390, 160, 460, 160, INK, 3))
put(H, 'expl.5', title('Dough and a balloon stretch alike') + path('M60,250 Q90,160 230,170 Q380,160 400,260 Q380,370 230,360 Q90,370 60,250Z', '#f1d9a8') + ''.join(circ(x, y, r, '#fff6e0') for x, y, r in ((150, 250, 24), (240, 230, 18), (300, 290, 26), (200, 310, 14))) + T(230, 430, 'dough net holds gas', 's')
    + el(520, 290, 42, 56, '#e8593b') + thin(520, 346, 520, 380, INK, 4) + T(520, 430, 'small', 's') + el(660, 260, 62, 82, '#e8593b') + thin(660, 342, 660, 380, INK, 4) + T(660, 430, 'filled with gas', 's') + T(400, 520, 'the skin stretches and keeps the gas in', 's'))
put(H, 'expl.10', title('Making curd in three steps') + ''.join(rect(50 + k * 255, 140, 230, 290, '#f5ecd5', 14) for k in range(3))
    + pot(165, 280, 150, 90) + path('M110,400 Q125,365 140,395 Q155,355 175,400Z', ORG) + T(165, 450, '1 heat the milk', 's')
    + pot(420, 280, 150, 90) + thin(445, 190, 445, 270, INK, 5) + circ(445, 280, 10, RED) + T(420, 450, '2 cool till warm', 's')
    + pot(675, 280, 150, 90) + spoon(675, 310) + T(675, 450, '3 stir in curd', 's') + T(400, 540, 'then leave it warm and still', 's'))



E = 'sci.microorganisms.microbes-everywhere.L4'
put(E, 'term.0', title('Smaller than a hair or a grain of rice') + el(200, 300, 130, 55, '#f3ead0') + T(200, 400, 'rice grain', 's') + thin(430, 170, 430, 430, '#3a2a22', 12) + T(430, 470, 'hair', 's') 
    + circ(640, 300, 8, '#9bd36b') + T(640, 400, 'microbe: a speck', 's') + T(640, 430, 'you cannot see', 's') + T(400, 540, 'three sizes, from big to tiny', 's'))
put(E, 'term.8', title('DNA: a twisted ladder inside a cell') + el(400, 320, 330, 210, '#cfeaf5')
    + wiggle(150, 320, 500, 70, 250, BLUE, 8) + wiggle(150, 320, 500, -70, 250, RED, 8) + ''.join(thin(150 + i, 320 + 70 * math.sin(2 * math.pi * i / 250), 150 + i, 320 - 70 * math.sin(2 * math.pi * i / 250), GREY, 5) for i in range(20, 500, 25)) + T(400, 575, 'two strands joined by rungs', 's'))
put(E, 'term.9', title('A bacterium beside a yeast cell') + yeast(520, 300, 130) + rod(190, 300, 100, 42) + T(190, 360, 'bacterium', 's') + T(520, 470, 'yeast cell', 's') + T(400, 540, 'bacterium is a few times smaller', 's'))
put(E, 'term.11', title('Spores drift down onto bread') + rect(230, 400, 340, 130, '#e8c377', 40) + rect(250, 390, 300, 60, '#f1d9a8', 30) + ''.join(dot(250 + (k * 71) % 300, 80 + (k * 53) % 240, 5 + k % 3, '#7b8f3a') for k in range(26)) + arrow(650, 180, 650, 330) + T(650, 150, 'spores', 's') + T(400, 570, 'some land and start to grow', 's'))
put(E, 'term.17', title('Mould threads (hyphae)') + rect(60, 90, 680, 440, '#5b3d2a', 20) + branch(400, 540, -math.pi / 2, 150, 0) + branch(250, 540, -math.pi / 2 - .3, 100, 1) + branch(560, 540, -math.pi / 2 + .3, 100, 1) + T(400, 585, 'thin white threads branch and spread', 's'))
def stromatolite(t): return title(t) + path('M110,470 Q110,130 400,130 Q690,130 690,470Z', '#c9a77a') + ''.join(path(f'M{110 + k * 38},470 Q{110 + k * 38},{170 + k * 32} 400,{170 + k * 32} Q{690 - k * 38},{170 + k * 32} {690 - k * 38},470', 'none', 4, f'stroke="{["#8d6a3e", "#e1c79d"][k % 2]}"') for k in range(1, 6)) + rect(60, 470, 680, 36, '#8a8a92', 4) + T(400, 560, 'layers built up by bacteria over long ages', 's')
put(E, 'term.31', stromatolite('A stromatolite, cut in half'))
put(E, 'term.44', stromatolite('Layered dome of stone'))
put(E, 'expl.4', title('Five kinds of microbe') + ''.join(circ(100 + k * 150, 280, 68, '#eef7fb') for k in range(5)) + rod(100, 280, 90, 38) + circ(250, 290, 28, '#e8a0c8') + wiggle(226, 232, 48, 6, 24, '#8fc4e8', 5) + wiggle(226, 214, 48, 6, 24, '#8fc4e8', 5)
    + sc(branch(0, 60, -math.pi / 2, 50, 2).replace('#fffdf5', '#7a7a70'), 400, 280) + amoeba(550, 280, .6) + virus(700, 280, 28) + ''.join(T(100 + k * 150, 400, n, 's') for k, n in enumerate(('bacterium', 'archaeon', 'mould', 'amoeba', 'virus'))) + T(250, 440, 'hot spring', 's') + T(400, 540, 'all too small to see alone', 's'))
put(E, 'expl.5', title('One cell becomes sixteen') + ''.join(rod(400 + (i - (n - 1) / 2) * 42, 110 + r * 100, 34, 22) for r, n in enumerate((1, 2, 4, 8, 16)) for i in range(n))
    + ''.join(T(40, 118 + r * 100, str(n), 't') for r, n in enumerate((1, 2, 4, 8, 16))) + circ(690, 220, 55, '#fff') + thin(690, 220, 690, 180, INK, 5) + thin(690, 220, 718, 234, INK, 5) + T(690, 310, 'every 20', 's') + T(690, 338, 'minutes', 's') + T(690, 380, 'doubles', 's'))
put(E, 'expl.0', title('The limit of the eye') + rect(100, 440, 600, 46, YEL, 4) + ''.join(thin(100 + k * 60, 440, 100 + k * 60, 440 + (30 if k % 5 == 0 else 18), INK, 3) for k in range(11)) + T(100, 520, '0', 's') + T(700, 520, '1 mm', 's')
    + rect(100, 260, 42, 180, '#3a2a22', 0) + T(121, 235, 'hair', 's') + rect(250, 260, 180, 180, '#f3f3f3', 6) + T(340, 235, 'salt grain', 's') + circ(560, 410, 30, '#f3ead0') + T(520, 345, 'limit of the eye', 's')
    + ''.join(dot(665 + (k * 37) % 70, 395 + (k * 23) % 40, 1.5 + k % 2, '#7aa65a') for k in range(18)) + T(700, 365, 'much smaller', 's'))



P = 'sci.microorganisms.parasites.L4'
def mosq(x, y, s=1):
    b = ''.join(thin(k * 14 - 20, 8, k * 20 - 30, 50, INK, 3) for k in range(3)) + thin(-48, 0, -95, 10, INK, 4) + el(-20, -16, 34, 12, '#dfeaf2', -30) + el(10, 0, 44, 16, '#6b6b78') + circ(-52, 0, 11, '#6b6b78')
    return sc(b, x, y, s)
def squares(x, y, gap): return mesh(x, y, 160, gap)
put(P, 'term.0', title('A mosquito grows in water') + rect(60, 240, 680, 120, '#bfe3f5', 6) + ''.join(el(120 + k * 18, 262, 6, 10, '#4a4a55') for k in range(5)) + T(160, 220, 'eggs', 's')
    + path('M280,300 Q300,270 320,300 Q340,320 320,340', 'none', 12, 'stroke="#6b6b78"') + circ(278, 298, 13, '#6b6b78') + T(310, 220, 'wriggler', 's') + path('M470,280 Q510,270 500,320 Q490,345 465,330 Q450,300 470,280Z', '#8b6b4a') + T(490, 220, 'pupa', 's')
    + mosq(650, 160, 1.1) + T(650, 220, 'adult', 's') + arrow(200, 280, 255, 300) + arrow(350, 300, 440, 300) + arrow(540, 295, 600, 200) + T(400, 440, 'the first three stages live in still water', 's') + T(400, 480, 'only the adult flies', 's'))
put(P, 'term.3', title('Cyst and amoeba') + cyst(220, 300, 90) + T(220, 440, 'cyst: thick coat', 's') + amoeba(580, 300, 1.4) + T(580, 440, 'amoeba: soft, no coat', 's'))
put(P, 'term.13', title('A fever that goes and comes back') + thin(80, 480, 740, 480, INK, 4) + thin(80, 480, 80, 120, INK, 4) + T(80, 105, 'temperature', 's', 'start') + T(740, 520, 'days', 's', 'end')
    + f'<polyline points="80,330 130,330 170,200 220,170 270,280 320,400 370,400 640,400 690,300 720,180" fill="none" stroke="{RED}" stroke-width="8" stroke-linejoin="round"/>' + thin(80, 400, 740, 400, GREY, 2) + T(120, 395, 'normal', 's') + T(220, 150, 'fever', 's') + T(500, 380, 'normal for weeks', 's') + T(700, 150, 'fever again', 's'))
put(P, 'term.14', title('Gaps in cloth') + mesh(90, 170, 260, 52) + T(220, 470, 'wide gaps', 's') + mesh(450, 170, 260, 13) + T(580, 470, 'tiny gaps', 's'))
put(P, 'term.15', title('A strainer catches the big bits') + path('M290,260 L510,260 Q500,400 400,420 Q300,400 290,260Z', '#e4e7ee') + ''.join(thin(300 + k * 20, 275, 330 + k * 14 - 14, 330 + (k % 3) * 18, '#b0b3bd', 2) for k in range(9)) + ''.join(el(330 + (k * 37) % 120, 285 + (k * 17) % 40, 11, 6, '#4f7a3a', k * 30) for k in range(8)) + rect(520, 240, 150, 16, STEEL, 6)
    + rect(320, 440, 160, 120, '#fff', 14) + rect(324, 480, 152, 76, '#c98a4b', 8) + T(570, 330, 'leaves stay', 's') + T(570, 360, 'on the mesh', 's') + T(250, 460, 'tea', 's') + T(250, 488, 'passes', 's'))
put(P, 'expl.2', title('Three meshes') + mesh(40, 170, 220, 110) + circ(150, 120, 30, '#8bb86a') + T(150, 440, 'wide: passes', 's') + mesh(290, 170, 220, 55) + circ(400, 205, 22, '#8bb86a').replace('cy="205"', 'cy="215"') + T(400, 440, 'medium: speck caught', 's')
    + mesh(540, 170, 220, 14) + circ(650, 170, 8, '#8bb86a') + circ(705, 130, 12, BLUE) + T(650, 440, 'tiny: speck caught,', 's') + T(650, 470, 'water drips slowly', 's'))
put(P, 'expl.3', title('Each gate lets fewer through') + path('M150,110 L650,110 L460,430 L460,520 L340,520 L340,430Z', '#e8f3f8') + ''.join(dot(180 + (k * 47) % 440, 125 + (k * 29) % 28, 3, '#6a6a75') for k in range(70)) + T(710, 150, '10,000', 't')
    + thin(270, 200, 530, 200, INK, 6) + thin(290, 245, 510, 245, INK, 6) + T(150, 235, '2 gates', 's') + T(710, 300, '100', 't') + ''.join(dot(375 + (k * 23) % 50, 285 + (k * 11) % 12, 3, '#6a6a75') for k in range(10))
    + thin(325, 340, 475, 340, INK, 6) + thin(345, 400, 455, 400, INK, 6) + T(150, 395, '4 gates', 's') + dot(400, 480, 6, '#6a6a75') + T(560, 485, '1', 't') + T(400, 575, 'filters in a row, one after another', 's'))
put(P, 'expl.5', title('Fever every second day') + thin(60, 470, 740, 470, INK, 4) + thin(60, 470, 60, 130, INK, 4) + T(60, 115, 'temperature', 's', 'start') + f'<polyline points="60,430 160,430 200,200 240,430 330,430 370,200 410,430 500,430 540,200 580,430 670,430 710,200 740,430" fill="none" stroke="{RED}" stroke-width="8" stroke-linejoin="round"/>'
    + ''.join(circ(x, 330, 18, '#e8593b') + ''.join(thin(x + math.cos(a) * 22, 330 + math.sin(a) * 22, x + math.cos(a) * 34, 330 + math.sin(a) * 34, RED, 4) for a in [k * math.pi / 3 for k in range(6)]) for x in (200, 370, 540)) + T(300, 530, 'blood cells burst under each peak', 's').replace('300', '400'))
put(P, 'expl.9', title('Amoeba and its cyst') + rect(60, 150, 300, 300, '#f4b6c6', 60) + T(210, 130, 'in the gut', 's') + amoeba(210, 300, 1.2) + glass(560, 450, 220, 300, '#a5d5ec', .75) + cyst(560, 420, 34) + T(560, 130, 'in a glass of water', 's') + T(210, 490, 'soft, active', 's') + T(560, 490, 'hard coat: can wait', 's'))
V = 'sci.microorganisms.viruses.L4'
put(V, 'term.8', title('A ball made of triangles') + icosa(400, 320, 210) + T(400, 570, 'the virus coat is built of repeating pieces', 's'))
put(V, 'term.28', title('Twenty triangle faces') + icosa(400, 320, 210) + T(400, 570, '10 faces show, 10 are at the back', 's'))
put(V, 'term.55', title('Flu spikes change a little each time') + ''.join(virus(110 + k * 145, 300, 38, '#c47ad9', c) for k, c in enumerate((RED, '#e8803b', '#e8b53b', '#7ab648', BLUE))) + arrow(110, 430, 690, 430) + T(400, 480, 'year after year', 's') + T(400, 540, 'the old key fits less well', 's'))
put(V, 'expl.10', title('A tablet can reach bacteria, not a virus') + rect(60, 110, 90, 40, '#e4e7ee', 8) + el(85, 130, 14, 9, PINK) + el(125, 130, 14, 9, '#fff')
    + el(200, 340, 100, 80, '#9bd36b') + '<ellipse cx="200" cy="340" rx="112" ry="92" fill="none" stroke="#3b7a2c" stroke-width="14"/>' + ''.join(arrow(x, 190, x, 238) for x in (140, 200, 260))
    + T(200, 490, 'bacterium: hit', 's') + circ(560, 340, 130, '#f4c7b6') + circ(560, 340, 28, '#c47a7a') + virus(630, 380, 24) + ''.join(arrow(x, 190, x, 500) for x in (410, 710)) + T(560, 520, 'virus inside a cell:', 's') + T(560, 550, 'tablet passes by', 's') + T(400, 585, 'a tablet works on bacteria, not viruses', 's'))
put(V, 'expl.13', title('A teaspoon of seawater') + path('M60,260 Q60,200 120,200 L280,200 Q330,200 330,260 Q330,330 250,340 L190,340 Q60,330 60,260Z', '#9ed3ef') + rect(310, 235, 180, 18, STEEL, 8) + T(190, 390, 'one teaspoon', 's')
    + circ(580, 280, 165, '#d5ecf7') + ''.join(rod(545 + dx, 250 + dy, 50, 22, '#9bd36b', rot) for dx, dy, rot in ((0, 0, 10), (50, 60, -20), (-40, 70, 30), (20, 110, 0))) + ''.join(circ(580 + math.sqrt(k / 40) * 140 * math.cos(k * 2.4), 280 + math.sqrt(k / 40) * 140 * math.sin(k * 2.4), 5, '#c47ad9') for k in range(40)) + thin(330, 200, 450, 150, GREY, 2) + thin(330, 340, 480, 400, GREY, 2) + T(580, 490, 'few bacteria,', 's') + T(580, 520, 'many viruses', 's'))




def car(x, y, s=1, f=BLUE):
    return sc(rect(-70, -30, 140, 34, f, 10) + poly([(-40, -30), (-26, -58), (30, -58), (48, -30)], '#dff1fb') + circ(-40, 6, 15, '#444') + circ(40, 6, 15, '#444'), x, y, s)
def cycle(x, y, s=1):
    b = circ(-55, 0, 32, '#fff6e0') + circ(55, 0, 32, '#fff6e0') + thin(-55, 0, -10, -55, INK, 6) + thin(-10, -55, 40, -55, INK, 6) + thin(40, -55, 55, 0, INK, 6) + thin(-10, -55, 10, 0, INK, 6) + thin(10, 0, -55, 0, INK, 6) + thin(40, -55, 36, -78, INK, 6) + thin(-18, -62, -4, -62, INK, 8)
    return sc(b, x, y, s)
def lorry(x, y, s=1):
    return sc(rect(-110, -80, 150, 80, '#e8b53b', 6) + rect(40, -56, 60, 56, ORG, 6) + poly([(52, -50), (88, -50), (88, -20), (52, -20)], '#dff1fb') + circ(-70, 6, 16, '#444') + circ(-20, 6, 16, '#444') + circ(70, 6, 16, '#444'), x, y, s)
def blocks(x, y, n, f=YEL): return ''.join(rect(x + (k % 2) * 28, y - (k // 2) * 28 - 28, 26, 26, f, 3) for k in range(n))
def coin(x, y, r=22): return circ(x, y, r, '#d9b95a') + circ(x, y, r - 7, '#e8cf7a')
def cradle(x, y, lift):
    b = rect(-130, -150, 260, 14, GREY, 4)
    for k in range(5):
        bx = -80 + k * 40
        if lift and k == 0: b += thin(bx, -140, bx - 55, -25, INK, 3) + circ(bx - 55, -5, 19, STEEL)
        elif lift == 2 and k == 4: b += thin(bx, -140, bx + 55, -25, INK, 3) + circ(bx + 55, -5, 19, STEEL)
        else: b += thin(bx, -140, bx, -5, INK, 3) + circ(bx, 20 if False else 15, 19, STEEL)
    return sc(b, x, y)
def rocket(x, y, s=1, flame=1):
    b = path('M0,-120 Q32,-70 28,30 L-28,30 Q-32,-70 0,-120Z', '#fff') + circ(0, -50, 12, SKY) + poly([(-28, 0), (-56, 50), (-28, 30)], RED) + poly([(28, 0), (56, 50), (28, 30)], RED)
    if flame: b += path('M-20,30 Q0,150 20,30Z', ORG) + path('M-10,30 Q0,100 10,30Z', YEL)
    return sc(b, x, y, s)
def scalepan(x, y): return rect(x - 110, y, 220, 40, STEEL, 8) + rect(x - 40, y - 10, 80, 12, GREY, 4)

M = 'sci.motion.momentum.L4'
def trolley(x, y, f): return rect(x, y, 110, 50, f, 8) + circ(x + 22, y + 56, 12, '#444') + circ(x + 88, y + 56, 12, '#444')
def LT(x, y, s, a='middle'): return T(x, y, s, 's', a).replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
def space(): return '<rect width="800" height="600" fill="#1f2440"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(40))
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def cup(x, y, f): return poly([(x - 36, y - 60), (x + 36, y - 60), (x + 28, y), (x - 28, y)], f)
put(M, 'term.0', title('Same size, different mass') + rect(388, 290, 24, 230, GREY, 6) + rect(300, 510, 200, 30, GREY, 6) + thin(220, 320, 580, 260, INK, 8) + circ(400, 290, 11, YEL)
    + thin(220, 320, 190, 400, INK, 3) + thin(220, 320, 250, 400, INK, 3) + rect(170, 400, 100, 10, STEEL, 3) + cup(220, 400, '#c9ced8') + T(220, 440, 'steel', 's')
    + thin(580, 260, 550, 340, INK, 3) + thin(580, 260, 610, 340, INK, 3) + rect(530, 340, 100, 10, STEEL, 3) + cup(580, 340, '#f4a6b8') + T(580, 380, 'plastic', 's') + T(400, 150, 'the steel side sinks: more mass', 's'))
put(M, 'term.1', title('Mass: how much stuff') + scalepan(400, 440) + rect(260, 480, 280, 90, GREY, 12) + circ(400, 525, 0, GREY) + path('M330,440 Q320,330 400,310 Q480,330 470,440Z', '#f3ead0') + T(400, 390, 'rice', 't') + circ(400, 230, 70, '#fff') + thin(400, 230, 430, 190, RED, 6) + T(400, 250, '5 kg', 't') + T(400, 595, 'the mass of the rice', 's'))
put(M, 'term.2', title('A loaded lorry has a large mass') + lorry(400, 400, 2) + thin(80, 490, 740, 490, INK, 5) + T(400, 560, 'mass: about 20 tonnes', 't') + T(400, 150, 'hard to start, hard to stop', 's'))
put(M, 'term.5', title('Opposite directions') + rect(190, 90, 420, 440, '#8d8d96', 10) + thin(400, 100, 400, 520, '#fff6e0', 4) + rect(260, 330, 60, 110, BLUE, 10) + arrow(290, 310, 290, 150) + T(200, 240, 'north', 's') + rect(480, 170, 60, 110, ORG, 10) + arrow(510, 300, 510, 460) + T(600, 400, 'south', 's').replace('x="600"', 'x="650"') + T(400, 575, 'same speed, opposite arrows', 's'))
put(M, 'term.7', title('Momentum = mass x speed') + cycle(400, 330, 1.7) + T(400, 150, 'cycle + rider: mass 50 kg', 's') + T(400, 190, 'speed 4 m/s', 's') + arrow(550, 330, 680, 330) + T(400, 500, '50 x 4 = 200', 't') + T(400, 545, 'momentum', 's'))
put(M, 'term.8', title('A force at the moment of contact') + f'<g transform="rotate(-20 300 330)">{rect(150, 310, 300, 40, "#d6a45a", 20)}</g>' + circ(470, 290, 34, RED) + arrow(300, 215, 400, 260).replace('x2="400"', 'x2="425"') + T(300, 195, 'force from the bat', 's') + T(400, 520, 'only while they touch', 's'))
put(M, 'term.10', title('Same area, same push') + thin(60, 500, 740, 500, INK, 4) + thin(60, 500, 60, 120, INK, 4) + T(60, 105, 'force', 's', 'start') + rect(120, 200, 80, 300, '#7ab648', 0) + T(160, 175, 'big force', 's') + rect(340, 380, 360, 120, '#7ab648', 0) + T(520, 355, 'small force, long time', 's') + T(160, 530, 'short time', 's') + T(520, 530, 'long time', 's') + T(400, 590, 'both bars have the same area = same change of momentum', 's').replace('590', '580'))
put(M, 'term.12', title('Total before = total after') + rect(40, 130, 290, 260, '#f5ecd5', 12) + T(185, 175, 'before', 's') + circ(110, 290, 45, BLUE) + T(110, 300, '2', 't') + circ(250, 290, 55, ORG) + T(250, 300, '3', 't') + T(400, 280, '=', 't').replace('class="t"', 'class="t" style="font-size:80px"') + rect(470, 130, 290, 260, '#f5ecd5', 12) + T(615, 175, 'after', 's') + circ(540, 290, 30, GREEN) + T(540, 300, '1', 't') + circ(670, 290, 62, YEL) + T(670, 300, '4', 't') + T(400, 470, 'the pieces change; the total stays 5', 's'))
put(M, 'term.15', title('A rocket pushes gas down') + rocket(400, 270, 1.5) + arrow(400, 510, 400, 570) + T(560, 545, 'gas goes down', 's') + arrow(640, 300, 640, 180) + T(640, 330, 'rocket goes up', 's'))
put(M, 'term.16', title('The exhaust flame') + rocket(400, 270, 1.5) + T(580, 430, 'exhaust gas', 's') + arrow(570, 440, 440, 460) + T(400, 580, 'hot gas rushing out of the back', 's'))
put(M, 'term.17', title('The same push, different floors') + rect(40, 300, 330, 60, '#b84b4b', 6) + rect(430, 300, 330, 60, '#d9d3c0', 6) + T(205, 400, 'rug: stops soon', 's') + T(595, 400, 'tile: rolls far', 's') + circ(70, 270, 22, BLUE) + arrow(110, 270, 160, 270) + circ(290, 270, 22, BLUE) + circ(460, 270, 22, BLUE) + arrow(500, 270, 560, 270) + circ(730, 270, 22, BLUE) + ''.join(thin(540 + k * 40, 330, 560 + k * 40, 330, GREY, 3) for k in range(5)).replace('GREY', 'GREY'))

def swingpic(x, y, hi, bars):
    b = thin(-90, -190, -40, 0, INK, 5) + thin(90, -190, 40, 0, INK, 5) + thin(-110, -190, 110, -190, INK, 7)
    px = -110 if hi else 0
    pyy = -130 if hi else -20
    b += thin(0, -190, px, pyy, INK, 3) + circ(px, pyy, 24, ORG)
    return sc(b, x, y)
def ebars(x, y, h, m):
    return rect(x, y - h - 4, 36, h + 4, BLUE, 3) + rect(x + 50, y - m - 4, 36, m + 4, RED, 3) + T(x + 18, y + 26, 'height', 's') + T(x + 68, y + 52, 'motion', 's')
put(M, 'term.18', title('A swing trades height for speed') + swingpic(150, 380, True, 0) + ebars(290, 480, 90, 6) + T(150, 130, 'top of the arc', 's') + swingpic(550, 380, False, 0) + ebars(690, 480, 6, 90) + T(550, 130, 'bottom of the arc', 's'))
put(M, 'term.19', title('Twice the speed, four times the energy') + car(190, 380, 1.3) + blocks(130, 520, 1) + T(190, 560, 'slow: 1 block', 's') + arrow(280, 360, 330, 360) + car(580, 380, 1.3, RED) + arrow(400, 360, 480, 360) + blocks(520, 520, 4) + T(590, 585, 'twice as fast: 4 blocks', 's').replace('590', '595'))
put(M, 'term.24', title('Inside a helmet') + path('M140,420 Q140,130 400,130 Q660,130 660,420Z', '#e8593b') + path('M185,420 Q185,175 400,175 Q615,175 615,420Z', '#f6e3a8') + path('M235,420 Q235,225 400,225 Q565,225 565,420Z', '#fff6e0') + T(400, 330, 'your head fits here', 's') + T(150, 90, 'hard shell', 's', 'start') + arrow(240, 100, 250, 150) + T(660, 90, 'soft foam', 's', 'end') + arrow(560, 100, 540, 195) + thin(120, 420, 680, 420, INK, 5) + T(400, 500, 'the foam squashes slowly and softens the knock', 's'))
put(M, 'term.25', title('A car that crumples') + rect(330, 270, 240, 100, BLUE, 10) + poly([(350, 270), (380, 220), (500, 220), (545, 270)], '#dff1fb') + ''.join(thin(340, 270 + k * 20, 340, 290 + k * 20, INK, 0) for k in range(0)) + path('M330,270 L290,290 L325,310 L285,330 L330,370', ORG) + circ(380, 385, 24, '#444') + circ(520, 385, 24, '#444') + T(300, 440, 'front folds', 's') + T(470, 195, 'strong cabin', 's') + arrow(210, 320, 270, 320) + T(400, 540, 'the fold takes the crash slowly', 's'))
put(M, 'term.34', title("A desk Newton's cradle") + cradle(400, 400, 1) + T(400, 520, 'left ball raised', 's') + T(400, 130, 'swing it down, and one ball leaves the other side', 's'))
put(M, 'term.35', title('A solar sail') + sun(110, 300, 55) + ''.join(thin(190, 240 + k * 30, 440, 240 + k * 30, YEL, 4) for k in range(5)) + poly([(470, 170), (500, 190), (500, 430), (470, 450)], '#dfe8f2') + rect(500, 290, 70, 40, STEEL, 6) + arrow(590, 310, 700, 310) + T(640, 280, 'pushed along', 's') + T(300, 480, 'sunlight pushes a little', 's'))
put(M, 'term.36', title('Striker and coin') + rect(120, 100, 560, 400, '#e8c98a', 12) + rect(150, 130, 500, 340, '#f6e3b8', 6) + circ(400, 300, 70, 'none') + circ(250, 400, 30, '#fff6e0') + coin(450, 270, 24).replace('#d9b95a', '#2a2f45').replace('#e8cf7a', '#3b4268') + arrow(285, 385, 420, 285) + T(250, 450, 'striker', 's') + T(520, 240, 'coin', 's', 'start'))


put(M, 'expl.1', title('Momentum: mass times speed') + cycle(190, 330, 1.2) + arrow(300, 330, 360, 330) + T(190, 440, '50 kg, 4 m/s', 's') + T(190, 480, 'momentum 200', 't') + lorry(580, 330, 1.2) + arrow(715, 330, 780, 330) + T(580, 440, '20,000 kg, 10 m/s', 's') + T(580, 480, 'momentum 2,00,000', 't'))
put(M, 'expl.2', title('Equal and opposite: total zero') + trolley(90, 150, BLUE) + arrow(210, 175, 290, 175) + T(250, 150, '+2', 't') + trolley(480, 150, ORG) + arrow(470, 175, 390, 175) + T(430, 150, '-2', 't') + T(335, 270, 'before: they move toward each other', 's')
    + trolley(300, 380, BLUE) + trolley(410, 380, ORG) + T(400, 350, 'after: stuck together and still', 's') + T(400, 520, 'total 0', 't') + T(400, 555, '+2 and -2 cancel', 's'))
put(M, 'expl.3', title('Zero, and tiny but not zero') + lorry(220, 380, 1.1) + T(220, 450, 'parked truck', 's') + T(220, 490, 'momentum 0', 't') + el(580, 270, 30, 12, '#6b6b78') + circ(548, 270, 9, '#6b6b78') + el(575, 245, 24, 9, '#dfeaf2', -25) + arrow(620, 270, 700, 270) + T(580, 400, 'mosquito in flight', 's') + T(580, 440, 'momentum: tiny,', 's') + T(580, 470, 'but more than 0', 's'))
put(M, 'expl.7', title('One coin passes it all on') + circ(120, 200, 28, '#d9b95a') + arrow(40, 200, 85, 200) + circ(220, 200, 28, '#d9b95a') + T(170, 130, 'before the hit', 's') + circ(120, 380, 28, '#d9b95a') + circ(220, 380, 28, '#d9b95a') + arrow(250, 380, 295, 380) + T(170, 310, 'after the hit', 's') + T(400, 290, '=', 't').replace('class="t"', 'class="t" style="font-size:80px"').replace('x="400"', 'x="480"') + T(480, 450, 'same arrow, same momentum', 's'))
put(M, 'expl.9', space() + LT(400, 50, 'A rocket pushes on its own gas') + rocket(430, 200, 1.2, 1) + thin(430, 410, 430, 510, '#fff6e0', 12) + poly([(408, 510), (452, 510), (430, 555)], '#fff6e0') + LT(300, 480, 'gas goes back', 'end') + thin(620, 280, 620, 130, YEL, 12) + poly([(598, 140), (642, 140), (620, 95)], YEL) + LT(660, 200, 'rocket goes', 'start') + LT(660, 230, 'forward', 'start') + LT(400, 585, 'equal arrows, nothing else needed'))
put(M, 'expl.12', title('Double the speed: energy x 4') + car(190, 330, 1.2) + arrow(290, 330, 340, 330) + T(190, 235, 'short arrow:', 's') + T(190, 265, 'some momentum', 's') + blocks(140, 520, 1) + T(190, 565, 'energy: 1 block', 's') + car(590, 330, 1.2, RED) + arrow(690, 330, 780, 330) + T(590, 235, 'arrow twice as long:', 's') + T(590, 265, 'double momentum', 's') + blocks(520, 520, 4) + T(590, 565, 'energy: 4 blocks', 's').replace('590', '600'))
put(M, 'expl.13', title("Newton's cradle keeps both totals") + cradle(200, 380, 1) + T(200, 480, 'one ball in', 's') + cradle(600, 380, 2) + T(600, 480, 'one ball out', 's') + T(400, 150, 'momentum: same before and after', 's') + T(400, 190, 'energy: same before and after', 's') + T(400, 560, 'the middle balls stay still', 's'))
put(M, 'expl.18', space() + LT(400, 50, 'Light pushes a shiny sail') + sun(100, 300, 50) + ''.join(thin(170, 200 + k * 50, 400, 200 + k * 50, YEL, 5) for k in range(5)) + poly([(430, 150), (470, 170), (470, 430), (430, 450)], '#dfe8f2') + thin(480, 300, 640, 300, YEL, 12) + poly([(640, 278), (640, 322), (690, 300)], YEL) + LT(590, 270, 'sail pushed away') + LT(400, 560, 'from the Sun'))
def chair(x, y): return rect(x, y - 90, 14, 90, BROWN, 3) + rect(x, y - 10, 80, 14, BROWN, 3) + rect(x + 66, y, 12, 80, BROWN, 3) + rect(x, y, 12, 80, BROWN, 3)
put(M, 'setup.e1.0', title('1. Five coins in a line, one apart') + rect(60, 340, 640, 40, YEL, 4) + ''.join(thin(60 + k * 32, 340, 60 + k * 32, 340 + (24 if k % 5 == 0 else 14), INK, 2) for k in range(21)) + ''.join(coin(150 + k * 44, 290) for k in range(5)) + coin(560, 290) + thin(370, 420, 560, 420, INK, 4) + thin(370, 405, 370, 435, INK, 4) + thin(560, 405, 560, 435, INK, 4) + T(465, 465, '10 cm', 's') + T(260, 235, 'five coins touching', 's') + T(560, 235, 'sixth coin', 's') + T(100, 520, 'ruler along the edge', 's', 'start'))
put(M, 'setup.e1.2', title('3. Count the coins that leave') + rect(60, 340, 640, 40, YEL, 4) + coin(130, 290) + ''.join(coin(176 + k * 44, 290) for k in range(4)) + coin(520, 290) + arrow(560, 290, 640, 290) + T(150, 235, 'flicked coin', 's') + T(150, 465, 'stays still', 's') + T(300, 235, 'row of four', 's') + T(520, 235, '1 coin leaves', 's') + T(400, 540, 'after the hit', 's'))
put(M, 'setup.e2.0', title('1. Straw on the string, string between chairs') + chair(60, 400) + chair(680, 400).replace('class="o"', 'class="o"') + thin(74, 340, 686, 340, INK, 4) + rect(110, 330, 60, 18, '#7ab648', 8) + T(140, 310, 'straw', 's') + thin(74, 480, 74, 480, INK, 1) + thin(74, 520, 686, 520, INK, 4) + thin(74, 505, 74, 535, INK, 4) + thin(686, 505, 686, 535, INK, 4) + T(380, 565, 'about 3 metres', 's') + T(380, 305, 'string, tight and level', 's'))
put(M, 'setup.e2.2', title('3. Let go: measure how far it goes') + thin(60, 250, 740, 250, INK, 4) + el(520, 250, 60, 40, RED) + poly([(462, 245), (440, 232), (440, 268), (462, 255)], RED) + ''.join(wiggle(340, 232 + k * 18, 90, 5, 24, '#8fc4e8', 5) for k in range(3)) + T(380, 205, 'air out of the neck', 's') + arrow(600, 200, 700, 200) + T(650, 170, 'balloon goes', 's')
    + rect(60, 360, 680, 36, YEL, 4) + ''.join(thin(60 + k * 34, 360, 60 + k * 34, 360 + (26 if k % 5 == 0 else 14), INK, 2) for k in range(21)) + thin(100, 440, 520, 440, INK, 4) + thin(100, 425, 100, 455, INK, 4) + thin(520, 425, 520, 455, INK, 4) + T(310, 485, 'tape measure: how far?', 's'))


D = 'sci.motion.describing-motion.L4'
def road(y): return rect(30, y, 740, 40, '#8d8d96', 4)
def pol(cx, cy, r, t): a = math.radians(t); return (cx + r * math.cos(a), cy - r * math.sin(a))
put(D, 'term.10', title('Distance and time') + road(400) + ''.join(thin(80 + k * 130, 440, 80 + k * 130, 465, INK, 4) + T(80 + k * 130, 495, f'{k * 10} m', 's') for k in range(6)) + cycle(250, 395, 1.1) + circ(640, 190, 70, '#fff') + thin(640, 190, 640, 140, INK, 5) + thin(640, 190, 675, 205, INK, 5) + T(640, 290, 'time', 's') + arrow(320, 300, 450, 300) + T(385, 270, 'distance', 's'))
put(D, 'term.14', title('Speeding up: faster each second') + road(380) + ''.join(cycle(100 + [0, 70, 230, 480][k] * 1.05 + k * 40, 375, .55) + T(100 + [0, 70, 230, 480][k] * 1.05 + k * 40, 300, f'{k} s', 's') + T(100 + [0, 70, 230, 480][k] * 1.05 + k * 40, 470, f'speed {k * 2}', 's') for k in range(4)) + T(400, 540, 'the gaps grow: speed rises by 2 each second', 's'))
put(D, 'term.15', title('Backward is the other way') + road(380) + cycle(400, 395, 1.4) + arrow(560, 240, 250, 240) + T(400, 205, 'moving backward', 's') + arrow(250, 500, 560, 500).replace('x1="250"', 'x1="250"') + T(400, 545, 'forward is the other arrow', 's'))
put(D, 'term.31', title('Same bag, different mass') + scalepan(200, 420) + rect(100, 470, 200, 70, GREY, 10) + path('M120,420 Q110,290 200,270 Q290,290 280,420Z', '#e8c9a0') + T(200, 360, 'full', 's') + T(200, 580, 'more mass', 's') + scalepan(600, 420) + rect(500, 470, 200, 70, GREY, 10) + path('M520,420 Q540,395 600,400 Q660,395 680,420Z', '#e8c9a0') + T(600, 380, 'empty', 's') + T(600, 580, 'less mass', 's'))
b = ''
for t in (150, 90, 30):
    x, y = pol(400, 520, 270, t); vx, vy = math.sin(math.radians(t)), math.cos(math.radians(t)); ix, iy = -math.cos(math.radians(t)), math.sin(math.radians(t))
    b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({math.degrees(math.atan2(vy, vx)):.0f})">{rect(-30, -14, 60, 28, ORG, 6)}</g>' + arrow(round(x), round(y - 0), round(x + vx * 100), round(y + vy * 100)) + thin(x, y, x + ix * 50, y + iy * 50, RED, 6) + poly([(x + ix * 75, y + iy * 75), (x + ix * 50 - iy * 12, y + iy * 50 + ix * 12), (x + ix * 50 + iy * 12, y + iy * 50 - ix * 12)], RED)
put(D, 'expl.10', title('A bend changes velocity') + f'<path d="M{pol(400, 520, 270, 165)[0]:.0f},{pol(400, 520, 270, 165)[1]:.0f} A270,270 0 0 1 {pol(400, 520, 270, 15)[0]:.0f},{pol(400, 520, 270, 15)[1]:.0f}" fill="none" stroke="#8d8d96" stroke-width="44"/>' + b + T(400, 560, 'same speed, new direction each time', 's') + T(400, 585, 'red: the small push toward the inside of the bend', 's').replace('585', '590'))
put(D, 'expl.14', title('Equal steps: constant speed') + rect(30, 90, 740, 250, '#bfe3f5', 10) + path('M30,300 Q120,260 120,220 L120,340 L30,340Z', '#d9c79a') + T(75, 320, 'harbour', 's') + ''.join(circ(190 + k * 150, 230, 16, RED) + T(190 + k * 150, 290, f'{k} h', 's') for k in range(4)) + arrow(190, 180, 640, 180) + T(400, 150, 'east', 's')
    + ''.join(sc(rocket(0, 0, .35, 0), 190 + k * 150, 470) + T(190 + k * 150, 560, f'{k} s', 's') for k in range(4)) + T(400, 395, 'a rocket at steady speed also covers equal steps', 's'))
put(D, 'setup.e2.1', title('2. Walk steadily, drop a scrap at each tick') + thin(70, 330, 730, 330, GREY, 2) + ''.join(thin(70 + k * 88, 316, 70 + k * 88, 344, INK, 4) + rect(70 + k * 88 - 9, 292, 18, 18, '#fff', 2) for k in range(8)) + arrow(70, 450, 340, 450) + T(210, 490, 'walk this way, same pace', 's') + T(400, 200, 'equal gaps between the scraps', 's'))
put(D, 'setup.e2.2', title('3. Compare the three rows') + ''.join(T(60, 170 + k * 140, lab, 's', 'start') + ''.join(circ(x, 200 + k * 140 - 10, 12, '#fff') for x in xs) for k, (lab, xs) in enumerate((('equal gaps: steady', [200, 300, 400, 500, 600, 700]), ('growing gaps: speeding up', [150, 200, 270, 360, 470, 600]), ('shrinking gaps: slowing down', [150, 290, 400, 480, 540, 580])))))
def tumbler(x, y, tilt):
    h = 130; top = 70 + tilt
    return f'<path d="M{x-45},{y-h} L{x+45},{y-h} L{x+38},{y} L{x-38},{y}Z" fill="#eef7fb" stroke="none"/>' + f'<path d="M{x-43},{y-top-tilt} L{x+42},{y-top+tilt} L{x+38},{y-2} L{x-38},{y-2}Z" fill="#7cc4ee"/>' + f'<path class="o n" d="M{x-45},{y-h} L{x-38},{y} L{x+38},{y} L{x+45},{y-h}"/>'
put(D, 'setup.e1.2', title('3. Stop quickly: the surface tilts') + rect(80, 420, 260, 30, '#c0392b', 6) + rect(150, 290, 90, 130, '#eef7fb', 0) + tumbler(195, 420, 0).replace('fill="#7cc4ee"', 'fill="#7cc4ee"') + arrow(60, 480, 140, 480) + T(200, 520, 'towel stops', 's') + tumbler(570, 420, -22) + T(570, 520, 'water leans forward', 's') + arrow(650, 300, 730, 300) + T(690, 270, 'it was moving', 's'))
put(D, 'setup.e1.3', title('4. Round a curve: water leans outward') + f'<path d="M100,260 A220,220 0 0 1 480,260" fill="none" stroke="#8d8d96" stroke-width="40"/>' + rect(270, 94, 80, 40, '#c0392b', 6) + arrow(210, 130, 260, 112) + T(290, 85, 'towel pulled round', 's') + circ(290, 371, 6, INK) + T(290, 410, 'centre of the curve', 's') + tumbler(640, 330, -20) + T(640, 400, 'surface leans', 's') + T(640, 430, 'to the outside', 's'))



N = 'sci.mind.brain-and-nerves.L4'
put(N, 'expl.7', title('Catching a dropped ruler') + rect(330, 90, 90, 460, YEL, 4) + ''.join(thin(330, 90 + k * 12, 330 + (36 if k % 5 == 0 else 20), 90 + k * 12, INK, 3) for k in range(39)) + ''.join(T(310, 98 + k * 60, str(k * 5), 's', 'end') for k in range(0, 8) if k in (0, 1, 4, 6)).replace('x="310"', 'x="310"')
    + ''.join(thin(430, 90 + cm * 12 / 1, 570, 90 + cm * 12 / 1, INK, 3) + T(590, 98 + cm * 12, f'{cm} cm', 's', 'start') + T(740, 98 + cm * 12, t, 's', 'end') for cm, t in ((5, '0.10 s'), (20, '0.20 s'), (30, '0.25 s'))) + T(200, 300, 'where it is caught', 's').replace('200', '170') + T(175, 330, 'further down =', 's') + T(175, 360, 'slower reaction', 's'))
H4 = 'sci.mind.brain-habits.L4'
put(H4, 'setup.e1.3', title('4. Practise sheet B for five days') + thin(100, 480, 700, 480, INK, 4) + ''.join(rect(130 + k * 110, 480 - h, 70, h, BLUE, 4) + T(165 + k * 110, 515, f'day {k + 1}', 's') for k, h in enumerate((300, 270, 245, 225, 210))) + T(100, 130, 'time taken', 's', 'start') + arrow(300, 150, 600, 205).replace('y2="205"', 'y2="215"') + T(400, 570, 'a little quicker each day', 's'))
put(H4, 'setup.e2.1', title('2. Numbered envelopes: the big star in 6') + ''.join(rect(40 + k * 100, 250, 85, 130, '#fff', 6) + poly([(40 + k * 100, 250), (82 + k * 100, 305), (125 + k * 100, 250)], '#e9dcc1') + T(82 + k * 100, 360, str(k + 1), 't') for k in range(7)) + poly([(582, 200), (592, 222), (616, 222), (597, 236), (604, 260), (582, 246), (560, 260), (567, 236), (548, 222), (572, 222)], YEL) + T(582, 430, 'envelope 6 is thicker:', 's') + T(582, 460, 'the big star is inside', 's') + T(400, 150, 'seven envelopes in a row', 's'))
put(H4, 'expl.17', title('A deep rut, and a new faint one') + rect(0, 120, 800, 400, '#b5573b', 0) + path('M-20,200 Q250,230 420,300 T820,420', 'none', 40, 'stroke="#7d3a28"') + path('M-20,260 Q220,290 380,350 T820,470', 'none', 12, 'stroke="#c46a4c" stroke-dasharray="4 14"') + T(180, 170, 'old, deep rut', 's') + T(560, 500, 'new, faint track', 's') + T(400, 570, 'the more it is used, the deeper it gets', 's'))
S = 'sci.mind.sense-of-self.L4'
put(S, 'setup.e1.1', title('2. A corner guide made of tape') + rect(80, 120, 640, 400, '#d6a45a', 10) + rect(300, 330, 170, 140, '#fff', 0) + rect(280, 310, 12, 170, '#7ab648', 2) + rect(280, 470, 200, 12, '#7ab648', 2) + T(400, 400, 'sheet', 's') + T(240, 300, 'tape strip', 's', 'end') + rect(80, 495, 640, 20, YEL, 2) + T(400, 570, 'ruler along the front edge', 's') + T(400, 100, 'table top, seen from above', 's').replace('100', '90'))
put(S, 'setup.e1.3', title('4. True spot and the misses') + ''.join(circ(250 + c * 120, 190 + r * 110, 11, '#fff') + T(250 + c * 120, 160 + r * 110, 'ABC'[r] + str(c + 1), 's') for r in range(3) for c in range(3)) + circ(370, 300, 11, RED) + thin(358, 288, 382, 312, RED, 6) + thin(358, 312, 382, 288, RED, 6) + T(370, 342, 'true spot', 's') + rect(520, 440, 200, 30, YEL, 3) + T(620, 500, 'ruler: measure each miss', 's'))
put(S, 'setup.e2.0', title('1. Two slices, salt on one') + ''.join(rect(110 + k * 380, 440, 180, 40, '#fff', 4) + circ(200 + k * 380, 380, 80, '#e3efc8') + circ(200 + k * 380, 380, 56, '#f1f8e0') for k in range(2)) + ''.join(circ(560 + (j * 29) % 40, 150 + (j * 17) % 30, 4, '#fff') for j in range(9)) + arrow(580, 200, 580, 300) + T(580, 130, 'a pinch of salt', 's') + T(200, 545, 'plain', 's') + T(580, 545, 'salted', 's'))
put(S, 'setup.e2.1', title('2. Draw round the wet patch') + rect(140, 170, 330, 300, '#fff', 6) + el(305, 320, 110, 80, '#c9dff0') + '<ellipse cx="305" cy="320" rx="122" ry="92" fill="none" stroke="#555" stroke-width="4" stroke-dasharray="10 6"/>' + circ(640, 280, 80, '#e3efc8') + circ(640, 280, 56, '#f1f8e0') + arrow(580, 330, 520, 380).replace('x1="580"', 'x1="580"') + T(640, 400, 'slice lifted off', 's') + T(305, 520, 'pencil line round the damp tissue', 's'))
put(S, 'setup.e2.2', title('3. Measure the width of the patch') + el(400, 250, 130, 90, '#c9dff0') + rect(250, 380, 300, 44, YEL, 4) + ''.join(thin(250 + k * 15, 380, 250 + k * 15, 380 + (28 if k % 5 == 0 else 16), INK, 3) for k in range(21)) + thin(270, 250, 530, 250, RED, 6) + T(400, 480, 'width in centimetres', 's'))


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

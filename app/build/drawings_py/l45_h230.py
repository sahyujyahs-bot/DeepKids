"""Code-drawn diagrams for Science L4 units (chemistry, ecology, forces, energy, food and more).
python3 app/build/drawings_py/l45_h230.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, BROWN, WHITE, PURPLE = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#a9794a', '#ffffff', '#9b59b6'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def sarrow(x1, x2, y): return thin(x1, y, x2, y, INK, 4) + f'<polygon points="{x2},{y} {x2 - 12 * (1 if x2 > x1 else -1)},{y - 7} {x2 - 12 * (1 if x2 > x1 else -1)},{y + 7}" fill="{INK}"/>'
def beads(pts, r, cols): return ''.join(circ(x, y, r, cols[i % len(cols)]) for i, (x, y) in enumerate(pts))
def hexa(x, y, r, f=SKY): return poly([(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], f)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def glass(x, y, w, h, level, f=SKY): return f'<path d="M{x},{y + h * (1 - level)} L{x + w},{y + h * (1 - level)} L{x + w - 8},{y + h} L{x + 8},{y + h}Z" fill="{f}"/>' + f'<path class="o n" d="M{x},{y} L{x + 8},{y + h} L{x + w - 8},{y + h} L{x + w},{y}"/>'
def cloud(x, y, s=1, f='#e4edf5'): return g(el(0, 0, 70, 30, f) + el(-40, 8, 40, 24, f) + el(42, 8, 40, 24, f) + el(0, -22, 40, 28, f), x, y, s)
def bike(x, y, s=1): return g(circ(-70, 0, 38, WHITE) + circ(70, 0, 38, WHITE) + wl([(-70, 0), (-20, -60), (50, -60), (70, 0)], RED, 7) + wl([(-20, -60), (10, 0), (-70, 0)], RED, 7) + thin(50, -60, 40, -85, INK, 6) + thin(30, -88, 60, -88, INK, 6) + thin(-30, -62, -22, -82, INK, 6) + thin(-40, -84, -8, -84, INK, 6) + circ(10, 0, 8, GREY), x, y, s)

# ---------- digestion: cutting chains ----------
U = 'sci.body.digestion.L4'
put(U, 'expl.0', title('Cut big pieces into single beads') + thin(55, 250, 300, 250, INK, 5) + beads([(70 + 30 * k, 250) for k in range(8)], 15, (RED, ORG, YEL, GREEN)) + T(180, 210, 'long chain', 's')
    + path('M345,225 L395,270 M395,225 L345,270', 'none', 6) + circ(340, 280, 12, GREY) + circ(400, 280, 12, GREY) + T(370, 350, 'enzyme scissors', 's')
    + beads([(445, 235), (470, 280), (440, 310)], 15, (RED, ORG, YEL)) + rect(535, 130, 60, 340, '#f4b6c6', 10) + ''.join(f'<ellipse cx="565" cy="{y}" rx="12" ry="18" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>' for y in (200, 300, 400))
    + circ(565, 300, 15, ORG) + beads([(655, 215), (690, 300), (660, 390)], 15, (GREEN, YEL, RED)) + T(565, 520, 'gut wall: only small pieces pass', 's') + T(690, 170, 'into blood', 's') + T(400, 520, '', 's'))
# ---------- bladders ----------
U = 'sci.body.gut-and-bladder-health.L4'
def bladder(x, r, folds=False):
    b = f'<path class="o" d="M{x - r * .3},{330 - r * 1.1} Q{x - r},{330 - r * 1.1} {x - r},{330 - r * .2} Q{x - r},{330 + r * .8} {x},{330 + r * .8} Q{x + r},{330 + r * .8} {x + r},{330 - r * .2} Q{x + r},{330 - r * 1.1} {x + r * .3},{330 - r * 1.1}Z" fill="#f7d77a"/>'
    b += rect(x - 8, 330 + r * .8, 16, 46, '#f4b6c6', 6)
    if folds: b += ''.join(f'<path d="M{x - 25},{330 + d} Q{x},{340 + d} {x + 25},{330 + d}" fill="none" stroke="{INK}" stroke-width="3"/>' for d in (-12, 6, 24))
    return b
put(U, 'expl.12', title('How full is the bladder?') + bladder(140, 42, True) + T(140, 480, 'nearly empty', 's') + T(140, 508, 'folded', 's')
    + bladder(400, 68) + arrow(400, 175, 400, 120) + T(400, 100, 'small signal to brain', 's') + T(400, 480, 'half full', 's')
    + bladder(660, 92) + circ(660, 428, 14, ORG) + T(660, 480, 'full and round', 's') + T(660, 508, 'ring of muscle holds on', 's'))
# ---------- kitchen: brinjal ----------
U = 'sci.changes.kitchen-science.L4'
def slices(pts, f): return ''.join(el(x, y, 34, 18, f, r) for x, y, r in pts)
put(U, 'expl.2', title('Cut brinjal in water and in air') + '<path class="o" d="M70,300 L330,300 Q320,440 200,440 Q80,440 70,300Z" fill="#cfe9f7"/>' + slices(((140, 345, -10), (220, 365, 12), (170, 395, 5)), '#f1e7b4')
    + T(200, 490, 'in water: stays pale', 's') + el(560, 400, 170, 40, '#e9e3d6') + slices(((480, 385, -8), (560, 395, 6), (630, 380, 14), (540, 360, 0)), '#a9794a') + T(560, 490, 'in air: turns brown', 's')
    + T(400, 150, 'Air (oxygen) meets the cut surface', 's') + T(400, 180, 'and a browning change begins', 's'))
# ---------- acids and bases ----------
U = 'sci.chemistry.acids-and-bases.L4'
put(U, 'expl.3', title('Two ways to read pH') + glass(70, 200, 150, 190, .7, '#f7e08a') + rect(138, 130, 14, 160, '#f4f0e0', 2) + rect(138, 250, 14, 40, ORG, 2) + T(145, 440, 'strip: a colour', 's')
    + ''.join(rect(40 + k * 48, 480, 48, 40, c, 2) for k, c in enumerate(('#e8423b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#6a5acd'))) + T(40, 550, 'acid', 's', 'start') + T(328, 550, 'base', 's', 'end') + T(184, 550, 'pH', 's')
    + glass(500, 250, 150, 190, .7, '#cfe9f7') + rect(640, 120, 100, 150, '#c9ced8', 12) + rect(655, 140, 70, 40, '#d8f0c8', 4) + T(690, 170, '6.8', 's') + wl([(640, 230), (590, 230), (575, 340)], INK, 5) + rect(568, 300, 14, 120, '#e8f0f5', 6) + T(580, 490, 'meter: a number', 's'))
put(U, 'expl.5', title('Layers of the stomach wall') + rect(120, 100, 560, 110, '#f9c7bc', 4) + ''.join(dot(160 + k * 70, 150 + (k % 2) * 20, 9, RED) for k in range(8)) + T(400, 130, 'acid  pH 2', 's')
    + rect(120, 210, 560, 120, '#f7e08a', 4) + ''.join(circ(150 + k * 75, 270 + (k % 2) * 25, 14, '#fffbe0') for k in range(7)) + T(400, 245, 'mucus with bicarbonate bubbles', 's')
    + rect(120, 330, 560, 120, '#f4b6c6', 4) + ''.join(el(150 + k * 70, 400, 30, 36, '#e48aa3') for k in range(8)) + T(400, 352, 'wall  pH 7', 's') + arrow(740, 130, 740, 440) + T(740, 480, 'safe', 's'))
# ---------- bonds ----------
U = 'sci.chemistry.bonds.L4'
def plate(cx, cy, w): return f'<ellipse class="o" cx="{cx}" cy="{cy}" rx="{w}" ry="{w * .25}" fill="#e8f0f5"/>'
put(U, 'expl.5', title('Salt: dry and in water') + plate(200, 420, 150) + poly([(110, 420), (200, 290), (290, 420)], WHITE) + wl([(150, 130), (150, 385)], INK, 6) + wl([(250, 130), (250, 385)], INK, 6) + T(200, 480, 'dry salt: ions stay put', 's') + T(200, 110, 'wires', 's')
    + plate(600, 420, 150) + path('M470,400 Q600,330 730,400 Q640,455 600,455 Q520,450 470,400Z', '#cfe9f7') + wl([(550, 130), (550, 400)], INK, 6) + wl([(650, 130), (650, 400)], INK, 6) + T(550, 112, '−', 't') + T(650, 112, '+', 't')
    + ''.join(circ(x, y, 11, RED) + T(x, y + 7, '+', 's') for x, y in ((590, 405), (620, 420), (570, 430))) + ''.join(circ(x, y, 11, BLUE) + T(x, y + 7, '−', 's') for x, y in ((600, 380), (630, 395), (660, 425)))
    + sarrow(595, 560, 300) + sarrow(605, 640, 300) + T(600, 500, 'salty water: ions drift', 's'))
put(U, 'expl.8', title('Most things are a mix') + poly([(400, 100), (110, 500), (690, 500)], '#fff') + T(400, 88, 'ionic', 't') + T(95, 540, 'covalent', 't') + T(705, 540, 'metallic', 't')
    + dot(400, 160, 10, RED) + T(400, 192, 'salt', 's') + dot(250, 360, 10, BLUE) + T(330, 370, 'water', 's') + dot(130, 478, 10, GREEN) + T(200, 465, 'oxygen gas', 's', 'start') + dot(660, 478, 10, ORG) + T(640, 465, 'copper', 's', 'end') + dot(420, 478, 10, PURPLE) + T(420, 450, 'graphite', 's'))
# ---------- carbon chemistry ----------
U = 'sci.chemistry.carbon-chemistry.L4'
def tangle(cx, cy, r):
    b = ''
    for k, ang in enumerate((0, 45, 90, 135)):
        c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        pts = [(cx + x * c - y * sn, cy + x * sn + y * c) for x, y in sine(-r, 0, 2 * r, 14, 80, k)]
        b += wl(pts, GREY, 3) + beads(pts[::3], 6, ('#2b2b33',))
    return b
put(U, 'expl.6', title('Long chains or short chains') + rect(60, 150, 170, 250, '#e8f2ff', 10) + T(145, 290, 'MILK', 't') + T(145, 430, 'plastic packet', 's') + thin(230, 270, 300, 270, INK, 3) + circ(400, 270, 105, WHITE) + tangle(400, 270, 75)
    + T(400, 430, 'very long chains', 's') + rect(560, 260, 50, 170, '#fff1c9', 6) + thin(585, 260, 585, 238, INK, 4) + el(585, 222, 10, 18, ORG) + T(585, 470, 'wax candle', 's')
    + thin(610, 270, 650, 220, INK, 3) + circ(700, 170, 70, WHITE) + ''.join(beads([(672 + 14 * k, 140 + 22 * j) for k in range(4)], 7, ('#2b2b33',)) for j in range(3)) + T(700, 270, 'short chains', 's'))
put(U, 'expl.5', title('Same small unit, different chains') + hexa(110, 250, 36) + T(110, 330, 'glucose', 's')
    + f'<circle cx="400" cy="250" r="78" fill="none" stroke="{INK}" stroke-width="4"/>' + ''.join(hexa(*pol(400, 250, 78, 40 * k), 20, '#f7e08a') for k in range(9)) + T(400, 375, 'starch: a coil', 's')
    + ''.join(hexa(570 + 42 * k, 195 + 48 * j, 20, '#b6e08a') for j in range(4) for k in range(4)) + T(650, 430, 'cellulose: straight chains', 's') + T(650, 465, 'side by side', 's'))
# ---------- chemistry of earth and space ----------
U = 'sci.chemistry.chemistry-of-earth-and-space.L4'
put(U, 'expl.2', title('Salt in sea water') + '<path class="o" d="M110,200 L110,420 Q110,460 150,460 L250,460 Q290,460 290,420 L290,200 L260,160 L260,120 L140,120 L140,160Z" fill="#a7d8f0"/>' + T(200, 300, '1 litre', 't') + T(200, 340, 'sea water', 's') + T(200, 520, '1 litre bottle', 's')
    + rect(430, 400, 280, 60, '#c9ced8', 8) + rect(500, 415, 140, 30, '#d8f0c8', 4) + T(570, 438, '35 g', 's') + poly([(520, 400), (570, 330), (620, 400)], WHITE) + T(570, 305, 'salt in the litre', 's') + T(570, 520, 'about 35 grams', 's'))
put(U, 'expl.6', title('Smoke travels, rain falls far away') + rect(70, 250, 60, 190, '#c9ced8', 4) + wl([(100, 240), (110, 200), (150, 170)], '#9a9aa6', 14) + thin(300, 100, 300, 500, GREY, 4) + T(300, 80, 'border', 's')
    + arrow(170, 150, 470, 150) + T(320, 135, 'wind', 's') + cloud(560, 190, 1.2, '#b9bdc7') + ''.join(thin(500 + 22 * k, 250, 490 + 22 * k, 290, BLUE, 4) for k in range(6)) + rect(450, 470, 280, 60, '#7cc4ee', 20)
    + ''.join(circ(470 + 40 * k, 440 - (k % 2) * 8, 22, GREEN) for k in range(7)) + T(590, 520, 'forest lake', 's'))
put(U, 'expl.11', title('The young Earth') + circ(400, 330, 140, '#e8593b') + ''.join(wl(sine(280, 270 + 40 * k, 240, 10, 80, k), ORG, 5) for k in range(3))
    + poly([(120, 90), (190, 70), (225, 120), (180, 160), (125, 140)], '#8f8f98') + arrow(220, 140, 290, 200) + T(160, 200, 'rocky asteroid', 's') + circ(590, 150, 28, '#e8f6ff') + poly([(610, 130), (740, 90), (640, 180)], '#cfe9f7') + arrow(580, 185, 520, 240) + T(660, 215, 'icy comet', 's') + T(400, 520, 'red hot, hit again and again', 's'))
# ---------- electrochemistry ----------
U = 'sci.chemistry.electrochemistry.L4'
put(U, 'expl.5', title('Splitting water with electricity') + glass(220, 250, 360, 250, .8, '#cfe9f7') + rect(300, 140, 22, 280, '#4b4b55', 4) + rect(480, 140, 22, 280, '#4b4b55', 4)
    + wl([(311, 140), (311, 110), (350, 110)], INK, 5) + wl([(491, 140), (491, 110), (450, 110)], INK, 5) + rect(350, 92, 100, 36, '#c9ced8', 6) + T(370, 118, '−', 's') + T(430, 118, '+', 's')
    + ''.join(circ(300 + (k % 2) * 40 - 15 * (k % 3), 400 - k * 22, 7, WHITE) for k in range(8)) + ''.join(circ(485 + (k % 2) * 25, 400 - k * 38, 8, WHITE) for k in range(4))
    + T(230, 560, 'minus lead: hydrogen, many bubbles', 's', 'start') + T(570, 585, 'plus lead: oxygen, half as many', 's', 'end'))
put(U, 'expl.2', title('A ladder of metals') + rect(260, 90, 60, 450, '#e4cfa0', 4) + rect(480, 90, 60, 450, '#e4cfa0', 4)
    + ''.join(thin(320, 130 + 50 * k, 480, 130 + 50 * k, '#a9794a', 8) + T(400, 122 + 50 * k, nm, 's') for k, nm in enumerate(('potassium', 'sodium', 'calcium', 'magnesium', 'aluminium', 'zinc', 'iron', 'copper')))
    + arrow(180, 140, 180, 480) + T(190, 515, 'electrons go', 's') + T(190, 543, 'this way', 's') + T(100, 130, 'gives away', 's') + T(100, 160, 'easily', 's')
    + thin(560, 380, 660, 380, '#c9ced8', 10) + circ(560, 380, 14, '#c9ced8') + T(620, 350, 'zinc nail', 's') + wl(sine(560, 480, 110, 9, 36), ORG, 7) + T(620, 450, 'copper wire', 's'))
# ---------- elements ----------
U = 'sci.chemistry.elements.L4'
cards = (('H', 'hydrogen'), ('C', 'carbon'), ('O', 'oxygen'), ('Na', 'sodium'), ('K', 'potassium'), ('Fe', 'iron'))
put(U, 'expl.2', title('Six element cards') + ''.join(rect(90 + 220 * (k % 3), 90 + 230 * (k // 3), 200, 200, WHITE, 14) + T(190 + 220 * (k % 3), 210 + 230 * (k // 3), sy, 't') + T(190 + 220 * (k % 3), 260 + 230 * (k // 3), nm, 's') for k, (sy, nm) in enumerate(cards)))
put(U, 'expl.8', title('What is left after heating?') + rect(40, 330, 720, 120, '#d5d8df', 6)
    + ''.join(poly([(x - 40, 400), (x, 340), (x + 40, 400)], '#2b2b33' if nm != 'salt' else WHITE) + T(x, 490, nm, 's') for x, nm in zip(range(100, 720, 110), ('sugar', 'rice', 'bread', 'cotton', 'paper', 'salt')))
    + T(300, 200, 'five turn black (carbon)', 's') + T(620, 200, 'salt stays white', 's') + thin(300, 215, 300, 300, INK, 3) + thin(620, 215, 620, 300, INK, 3))
U = 'sci.chemistry.kinds-of-reactions.L4'
put(U, 'expl.6', title('Whey plus lemon, whey plus milk') + glass(110, 230, 170, 230, .6, '#f3ecb8') + drop(190, 150) + T(190, 510, 'lemon: stays clear', 's')
    + glass(500, 230, 170, 230, .6, '#f3ecb8') + ''.join(el(520 + 22 * (k % 6), 390 + 20 * (k // 6), 7, 5, WHITE) for k in range(12)) + path('M560,140 L620,140 L610,175 L570,175Z', WHITE) + T(585, 125, 'milk', 's') + T(585, 510, 'milk: white flecks', 's'))
U = 'sci.chemistry.names-and-formulas.L4'
put(U, 'expl.1', title('Reading H₂O') + T(400, 190, 'H₂O', 't') + arrow(350, 215, 270, 340) + arrow(450, 215, 540, 340)
    + circ(190, 400, 28, WHITE) + circ(270, 400, 28, WHITE) + T(230, 480, '2 hydrogen atoms', 's') + circ(570, 400, 42, RED) + T(570, 480, '1 oxygen atom', 's') + T(300, 270, 'H and 2', 's', 'end') + T(500, 270, 'O', 's', 'start'))
put(U, 'expl.5', title('Same water, twice the lemon') + glass(110, 280, 190, 220, .7, '#f7ee9a') + ''.join(drop(150 + 40 * (k % 4), 130 + 40 * (k // 4), .7, '#f6c744') for k in range(8)) + T(205, 550, '8 drops', 's')
    + glass(500, 280, 190, 220, .7, '#f3d94a') + ''.join(drop(530 + 30 * (k % 6), 90 + 38 * (k // 6) , .6, '#f6c744') for k in range(16)) + T(595, 550, '16 drops', 's'))
put(U, 'expl.6', title('Three names, one thing') + rect(80, 150, 240, 300, '#fff', 12) + T(200, 270, 'BAKING', 't') + T(200, 310, 'SODA', 't') + T(200, 500, 'a packet', 's')
    + ''.join(thin(320, 300, 440, y, INK, 3) + T(450, y + 8, tx, 's', 'start') for y, tx in ((190, 'everyday: meetha soda'), (300, 'chemical: sodium bicarbonate'), (410, 'formula: NaHCO₃'))))
# ---------- polymers ----------
U = 'sci.chemistry.polymers.L4'
put(U, 'expl.2', title('Pull along the fibres or across') + rect(60, 130, 300, 250, '#f1e7c8', 6) + ''.join(thin(70, 150 + 28 * k, 350, 150 + 28 * k, '#a9794a', 4) for k in range(9)) + arrow(370, 255, 440, 255) + T(210, 430, 'pull along: strong', 's')
    + rect(440, 130, 300, 250, '#f1e7c8', 6) + ''.join(thin(450, 150 + 28 * k, 730, 150 + 28 * k, '#a9794a', 4) for k in range(9)) + arrow(590, 120, 590, 70) + arrow(590, 390, 590, 440) + T(590, 500, 'pull across: weak', 's'))
put(U, 'expl.5', title('Slide or stay tied') + ''.join(wl(sine(60, 160 + 40 * k, 280, 10, 70, k), PURPLE, 6) for k in range(5)) + arrow(120, 120, 300, 120) + T(200, 100, 'chains slide', 's') + T(200, 400, 'softens in heat', 's')
    + ''.join(wl(sine(440, 160 + 40 * k, 280, 10, 70, k), '#2e8b57', 6) for k in range(5)) + ''.join(dot(450 + 70 * k + (j % 2) * 30, 180 + 40 * j, 9, RED) for j in range(4) for k in range(4)) + T(580, 400, 'tied in a net: stays firm', 's')
    + el(200, 480, 22, 36, ORG) + el(580, 480, 22, 36, ORG))
# ---------- day and night ----------
U = 'sci.day-night-seasons.day-and-night.L4'
cities = (('Kohima', 11, 14), ('Kolkata', 11, 36), ('Delhi', 12, 21), ('Ahmedabad', 12, 40), ('Dwarka', 12, 54))
def clockface(x, y, r, h, m):
    ah, am = math.radians((h % 12 + m / 60) * 30), math.radians(m * 6)
    return circ(x, y, r, WHITE) + thin(x, y, x + .55 * r * math.sin(ah), y - .55 * r * math.cos(ah), INK, 5) + thin(x, y, x + .85 * r * math.sin(am), y - .85 * r * math.cos(am), INK, 3)
put(U, 'expl.1', title('Sun at its highest, east to west') + ''.join(clockface(90 + 155 * k, 200, 55, h, m) + T(90 + 155 * k, 330, nm, 's') for k, (nm, h, m) in enumerate(cities))
    + ''.join(T(167 + 155 * k, 150 - (k % 2) * 0, tx, 's') for k, tx in enumerate(('+22 min', '+45 min', '+19 min', '+14 min'))) + arrow(100, 420, 700, 420) + T(100, 460, 'east', 's') + T(700, 460, 'west', 's') + T(400, 520, 'the Sun reaches the top later as you go west', 's'))
# ---------- food chains ----------
U = 'sci.ecology.food-chains.L4'
put(U, 'expl.2', title('Where a grasshopper’s food goes') + g(el(0, 0, 60, 24, GREEN) + el(-55, -10, 22, 18, GREEN) + thin(-20, 20, -50, 70, INK, 5) + thin(20, 20, 50, 70, INK, 5) + thin(0, -15, 60, -60, INK, 5) + dot(-62, -14, 4), 400, 290)
    + arrow(340, 330, 190, 450) + ''.join(circ(150 + 25 * k, 480 - (k % 2) * 14, 11, BROWN) for k in range(3)) + T(190, 540, 'waste', 's') + arrow(400, 340, 420, 440) + ''.join(wl([(x + 8 * math.sin(k), 520 - k * 12) for k in range(8)], RED, 4) for x in (390, 430)) + T(410, 560, 'heat', 's')
    + arrow(460, 300, 600, 380) + el(640, 410, 22, 15, '#fff1c9') + T(640, 460, 'growth, a little', 's'))
put(U, 'expl.7', title('A crow sits in the middle') + el(400, 330, 70, 50, '#2b2b33') + circ(470, 290, 30, '#2b2b33') + poly([(497, 285), (535, 295), (497, 305)], ORG) + dot(478, 282, 4, WHITE) + thin(380, 375, 380, 410, ORG, 6) + thin(420, 375, 420, 410, ORG, 6) + T(400, 150, '2.5', 't') + T(400, 185, 'level in the chain', 's')
    + ''.join(thin(x, 440, x + 6, 400, YEL, 3) for x in range(80, 150, 12)) + arrow(170, 380, 320, 340) + T(130, 480, 'grain', 's') + circ(400, 520, 24, RED) + arrow(400, 485, 400, 400) + T(400, 575, 'fruit', 's')
    + el(650, 400, 28, 16, '#6b4a3a') + thin(630, 390, 610, 370, INK, 3) + thin(670, 390, 690, 370, INK, 3) + arrow(610, 400, 480, 350) + T(650, 450, 'insects', 's'))
U = 'sci.forces.balanced-forces.L4'
put(U, 'expl.3', title('Squeezed from both sides') + rect(150, 230, 90, 150, '#c9ced8', 8) + rect(560, 230, 90, 150, '#c9ced8', 8) + el(400, 305, 78, 62, '#f6e03a') + arrow(250, 305, 315, 305) + arrow(550, 305, 485, 305) + T(400, 460, 'equal pushes: net force zero', 's') + T(400, 490, 'the lemon only flattens a little', 's'))
def cyclist_forces(u, key, fw, bk, ttl, sub):
    put(u, key, title(ttl) + bike(400, 330, 1.1) + thin(40, 420, 760, 420, INK, 5) + arrow(500, 250, 700, 250) + T(600, 225, fw, 's') + arrow(300, 250, 100, 250) + T(200, 225, bk, 's')
        + circ(120, 505, 45, WHITE) + thin(120, 505, 120, 470, RED, 5) + T(120, 575, sub, 's'))
cyclist_forces(U, 'expl.5', '30 N forward', '30 N back: air, rubbing', 'Steady speed on a flat road', 'speed 15, steady')
U = 'sci.forces.everyday-forces.L4'
cyclist_forces(U, 'expl.5', 'push from road', 'air and road push back', 'Equal forces, steady speed', 'needle steady')
put(U, 'expl.2', title('Falling and missing the ground') + circ(400, 540, 230, '#7cc4ee') + el(520, 440, 70, 40, GREEN) + el(320, 470, 90, 28, GREEN) + f'<path d="M180,250 A290,290 0 0 1 620,250" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 8"/>'
    + f'<line x1="400" y1="130" x2="640" y2="130" stroke="{INK}" stroke-width="3" stroke-dasharray="3 8"/>' + g(rect(-20, -9, 40, 18, '#c9ced8', 3) + rect(-60, -5, 34, 10, BLUE, 2) + rect(26, -5, 34, 10, BLUE, 2), 400, 130)
    + arrow(400, 150, 400, 215) + T(520, 105, 'straight line', 's', 'start') + T(430, 250, 'falls, but the', 's', 'start') + T(430, 278, 'ground curves away', 's', 'start'))
# ---------- elements: things from the cupboard ----------
U = 'sci.chemistry.elements.L4'
put(U, 'expl.4', title('Elements around the house') + el(130, 270, 60, 80, '#e8593b') + thin(130, 350, 130, 400, INK, 3) + T(130, 450, 'balloon: helium', 's')
    + poly([(260, 340), (300, 250), (350, 270), (390, 340), (330, 360)], '#2b2b33') + T(325, 450, 'charcoal: carbon', 's')
    + poly([(450, 350), (490, 270), (540, 300), (560, 350), (500, 365)], '#f2e03a') + T(505, 450, 'sulfur', 's')
    + rect(620, 290, 130, 80, '#e8c46a', 6) + rect(620, 290, 130, 22, '#b83b2b', 4) + T(685, 420, 'match strip:', 's') + T(685, 450, 'phosphorus', 's'))
# ---------- heat: matka ----------
U = 'sci.energy.heat.L4'
put(U, 'expl.9', title('A clay pot cools its water') + '<path class="o" d="M250,180 Q150,300 250,470 Q400,540 550,470 Q650,300 550,180 Z" fill="#c9784a"/>' + '<path d="M270,230 Q190,310 265,440 Q400,500 535,440 Q610,310 530,230Z" fill="#9fd4f0"/>'
    + ''.join(drop(x, y, .5) for x, y in ((228, 330), (212, 400), (588, 330), (578, 420), (330, 520))) + ''.join(wl([(x + 8 * math.sin(k), y - k * 14) for k in range(6)], GREY, 4) for x, y in ((130, 380), (150, 300), (660, 380), (640, 300)))
    + T(130, 220, 'vapour leaves', 's') + T(400, 330, 'cool water', 's') + T(400, 570, 'water seeps out, dries, and takes heat with it', 's'))
# ---------- energy transfers: cup on table ----------
U = 'sci.energy.transfers.L4'
put(U, 'expl.6', title('Even a still cup is busy') + rect(40, 400, 390, 60, '#c9a36a', 4) + poly([(120, 400), (150, 290), (310, 290), (340, 400)], WHITE) + T(230, 350, 'cup', 's') + circ(560, 270, 130, WHITE) + thin(330, 400, 460, 340, INK, 3)
    + rect(470, 320, 180, 22, '#c9a36a', 2) + wl(sine(450, 300, 220, 4, 36), '#b9a27a', 5) + wl(sine(450, 316, 220, 4, 36, 2), '#b9a27a', 5) + ''.join(thin(480 + 30 * k, 300, 480 + 30 * k, 285, INK, 3) + thin(490 + 30 * k, 345, 490 + 30 * k, 365, INK, 3) for k in range(0, 5, 2))
    + T(560, 440, 'zoom: fibres jiggle', 's') + T(560, 468, 'and rub together', 's'))
# ---------- static: rod and ball ----------
U = 'sci.electricity.static-and-charge.L4'
put(U, 'expl.9', title('Sharp tip or round ball') + poly([(150, 480), (182, 280), (200, 200), (218, 280), (250, 480)], '#b8bcc8') + ''.join(circ(200 + 40 * math.cos(a), 190 - 40 * math.sin(a), 5, SKY) for a in (0.6, 1.1, 1.6, 2.1, 2.6)) + ''.join(circ(200 + 85 * math.cos(a), 185 - 85 * math.sin(a), 4, SKY) for a in (.8, 1.3, 1.9, 2.4))
    + T(200, 540, 'pointed rod: charge leaks off fast', 's') + thin(580, 400, 580, 490, '#b8bcc8', 12) + circ(580, 300, 90, '#b8bcc8') + circ(480, 240, 5, SKY) + circ(675, 330, 5, SKY) + T(580, 540, 'round ball: holds its charge', 's'))
# ---------- food ----------
U = 'sci.food.nutrients.L4'
put(U, 'expl.6', title('Same rice, same energy') + poly([(90, 420), (200, 290), (310, 420)], '#fffbe8') + ''.join(dot(130 + 28 * k + 10 * (j % 2), 400 - 30 * j, 3, '#c9a36a') for j in range(2) for k in range(6 - 2 * j)) + T(200, 470, 'raw rice, one scoop', 's') + T(400, 330, '=', 't') + T(400, 365, 'same energy', 's')
    + rect(470, 360, 260, 120, '#8f8f98', 20) + path('M480,365 Q600,230 720,365Z', '#fffbe8') + T(600, 530, 'cooked rice: soaked up water', 's') + T(400, 580, 'water adds weight, not energy', 's'))
put(U, 'expl.8', title('Sugar hides in a small carton') + rect(580, 190, 140, 230, '#f4a6b8', 8) + poly([(580, 190), (650, 140), (720, 190)], '#f4a6b8') + T(650, 310, 'JUICE', 't') + T(650, 460, 'small carton', 's')
    + ''.join(thin(40, 170 + 60 * k, 200, 170 + 60 * k, '#c9ced8', 8) + el(235, 170 + 60 * k, 36, 20, '#c9ced8') + el(235, 164 + 60 * k, 26, 12, WHITE) for k in range(5)) + T(140, 120, '5 teaspoons of sugar', 's')
    + rect(320, 140, 200, 220, WHITE, 8) + T(420, 180, 'also called:', 's') + ''.join(T(420, 220 + 34 * k, nm, 's') for k, nm in enumerate(('sucrose', 'dextrose', 'fructose', 'glucose syrup'))))
U = 'sci.food.balanced-diet.L4'
def stalk(x, head): return thin(x, 480, x, 260, '#6b8e3a', 8) + ''.join(el(x + (-50 if k % 2 else 50) * (k + 1) / 3, 460 - 45 * k, 55, 8, '#8fb04a', -25 if k % 2 else 25) for k in range(3)) + head
put(U, 'expl.7', title('Millets for dry fields') + rect(0, 480, 800, 120, '#d9b77a', 0) + stalk(140, ''.join(f'<path d="M{140 + dx},260 Q{140 + dx * 2},210 {140 + dx * 3},170" fill="none" stroke="#a9794a" stroke-width="12" stroke-linecap="round"/>' for dx in (-14, -5, 5, 14)))
    + T(140, 560, 'ragi', 's') + stalk(400, circ(400, 215, 40, '#e8a33a') + circ(385, 200, 5, '#f6c744') + circ(415, 225, 5, '#f6c744')) + T(400, 560, 'jowar', 's')
    + stalk(660, el(660, 200, 22, 70, '#8a6a3a')) + T(660, 560, 'bajra', 's') + cloud(270, 100, .7) + ''.join(thin(235 + 18 * k, 140, 229 + 18 * k, 165, BLUE, 3) for k in range(5)) + T(270, 200, 'rain, far off', 's'))
# ---------- natural selection: giraffe ----------
U = 'sci.evolution.natural-selection.L4'
giraffe = poly([(-80, 40), (-60, 100), (90, 100), (95, 30), (60, -10), (-60, -10)], '#f2c14e') + ''.join(thin(x, 100, x - 4, 210, '#c9a03a', 14) for x in (-60, -30, 60, 85)) + poly([(60, -5), (110, -15), (180, -200), (150, -215), (85, -50)], '#f2c14e') + el(172, -225, 45, 24, '#f2c14e', -20) + thin(185, -245, 190, -275, INK, 5) + dot(190, -230, 4)
spots = ''.join(circ(x, y, 9, '#b5651d') for x, y in ((-40, 30), (0, 60), (40, 30), (-10, 5), (130, -90), (150, -140), (115, -40)))
nerve = f'<path d="M165,-205 L112,-40 Q104,20 90,40 Q84,20 100,-45 L148,-175" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
put(U, 'expl.18', title('A nerve that takes the long way') + g(giraffe + spots + nerve, 280, 350, .85) + T(600, 230, 'nerve goes down', 's') + T(600, 260, 'to the chest, turns,', 's') + T(600, 290, 'and comes back up', 's') + T(600, 320, 'to the throat', 's') + thin(520, 300, 380, 360, INK, 2))
# ---------- circuits: loops ----------
U = 'sci.electricity.circuits.L4'
def loop(x, y, cells, part, state, lit=False):
    b = f'<rect x="{x}" y="{y}" width="190" height="110" rx="8" fill="none" stroke="{INK}" stroke-width="4"/>'
    for k in range(cells): b += thin(x + 40 + 22 * k, y - 18, x + 40 + 22 * k, y + 18, INK, 5) + thin(x + 51 + 22 * k, y - 10, x + 51 + 22 * k, y + 10, INK, 9)
    b += circ(x + 100, y + 110, 30, '#ffd84a' if lit else WHITE)
    b += T(x + 100, y + 119, part, 's') + T(x + 95, y + 170, state, 's')
    return b
body = ''
for j, cells in enumerate((1, 2)):
    for i, (part, states) in enumerate((('B', ('quiet', 'loud')), ('M', ('slow', 'fast')), ('LED', ('dark', 'lit')))):
        body += loop(50 + 250 * i, 130 + 230 * j, cells, part, states[j], part == 'LED' and j == 1)
put(U, 'expl.15', title('One cell or two') + body + T(160, 105, 'buzzer', 's') + T(410, 105, 'motor', 's') + T(660, 105, 'LED', 's'))
# ---------- migration: geese over a ridge ----------
U = 'sci.animal-behaviour.migration.L4'
def goose(x, y, s=1): return g(wl([(-30, -12), (0, 0), (30, -12)], INK, 6) + dot(0, 3, 4), x, y, s)
put(U, 'expl.6', title('Geese over the high ridge') + poly([(0, 520), (0, 380), (150, 230), (250, 330), (400, 150), (520, 300), (650, 200), (800, 380), (800, 520)], '#c9d6e6') + poly([(150, 230), (110, 290), (190, 290)], WHITE) + poly([(400, 150), (340, 240), (460, 240)], WHITE) + poly([(650, 200), (600, 270), (700, 270)], WHITE)
    + f'<path d="M60,300 Q150,160 250,270 Q330,90 400,80 Q520,200 570,160 Q640,120 740,270" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 8"/>' + ''.join(goose(x, y, s) for x, y, s in ((140, 200, 1), (190, 215, 1), (240, 195, 1), (330, 120, .9), (380, 100, .9), (590, 170, .9)))
    + arrow(40, 110, 200, 110) + T(120, 90, 'wind', 's') + T(400, 570, 'they follow the slopes up and down', 's'))
# ---------- energy spread thin ----------
U = 'sci.energy.sources-and-saving.L4'
put(U, 'expl.1', title('The same energy, packed or spread') + rect(90, 190, 130, 260, '#c9ced8', 30) + rect(110, 220, 90, 200, '#ffd84a', 18) + T(155, 500, 'gas cylinder:', 's') + T(155, 528, 'tight and bright', 's')
    + rect(380, 190, 360, 260, '#fffbe8', 8) + ''.join(circ(400 + 38 * (k % 9), 215 + 50 * (k // 9) + 8 * (k % 3), 5, '#fde9a0') for k in range(45)) + T(560, 500, 'kitchen: the same amount,', 's') + T(560, 528, 'spread thin', 's') + arrow(250, 320, 360, 320))
# ---------- decomposers: leaf ----------
U = 'sci.ecology.cycles-and-decomposers.L4'
def leafshape(x, y, w=110, f='#7ab648'): return el(x, y, w, w * .4, f, -20) + thin(x - w * .85, y + w * .3, x + w * .85, y - w * .3, INK, 3)
put(U, 'expl.0', title('A dead leaf, step by step') + leafshape(130, 300) + ''.join(circ(80 + 18 * k, 380 + 3 * (k % 2), 14, '#8a5a3a') for k in range(6)) + T(130, 470, 'millipede chews it', 's') + arrow(250, 300, 290, 300)
    + el(430, 300, 90, 38, '#a9794a', -20) + ''.join(wl(sine(350, 260 + 18 * k, 160, 5, 30, k), WHITE, 3) for k in range(6)) + T(430, 470, 'fungus threads grow in', 's') + arrow(540, 300, 580, 300)
    + rect(580, 250, 190, 190, '#4a3326', 10) + ''.join(circ(610 + 38 * (k % 4), 280 + 40 * (k // 4), 7, '#6b4a3a') for k in range(12)) + T(675, 470, 'dark soil', 's'))
# ---------- populations: fence ----------
U = 'sci.ecology.populations.L4'
def rabbit(x, y, s=1): return g(el(0, 0, 40, 26, '#b8a58c') + circ(38, -14, 17, '#b8a58c') + el(34, -42, 6, 22, '#b8a58c', -10) + el(46, -42, 6, 22, '#b8a58c', 10) + dot(44, -17, 3) + circ(-42, -2, 9, WHITE), x, y, s)
put(U, 'expl.8', title('A fence across the red earth') + poly([(0, 280), (800, 280), (800, 600), (0, 600)], '#c9593a') + rect(0, 0, 800, 280, '#bfe3f5', 0) + ''.join(thin(x, y1, x, y2, '#5a3b25', 8) for x, y1, y2 in ((60, 520, 330), (200, 450, 330), (320, 400, 320), (420, 370, 315), (500, 350, 312), (560, 336, 310)))
    + thin(60, 360, 560, 312, '#444', 3) + thin(60, 410, 560, 316, '#444', 3) + thin(60, 460, 560, 322, '#444', 3) + rabbit(180, 560, 1.1) + rabbit(480, 500, .8) + rabbit(650, 470, .9) + rabbit(300, 380, .5) + T(400, 150, 'rabbits on both sides', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

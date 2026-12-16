"""Code-drawn diagrams for Science L5 units (life cycles, blood, body plans, bones, kitchen, change, bonds, acids, electrochemistry).
python3 app/build/drawings_py/l45_h235.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, arrow
from l45_h4 import STEEL, RED, BLUE, YEL, rect, path, T, title, tube

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def mol(x, y, rot=0):
    h = ''.join(circ(x + 21 * math.sin(math.radians(a + rot)), y - 21 * math.cos(math.radians(a + rot)), 9, '#fff') for a in (-52, 52))
    return h + circ(x, y, 15, RED)

# --- animal life cycles: dough eggs
put('sci.animals.animal-life-cycles.L5', 'expl.10',
    title('Same dough, two ways to use it') + el(130, 330, 85, 70, '#e8cf9a') + T(130, 450, 'one ball of dough')
    + arrow(225, 330, 290, 250) + arrow(225, 340, 290, 430)
    + el(500, 230, 170, 80, '#fff') + ''.join(circ(x, 230, 34, '#e8cf9a') for x in (410, 480, 550, 620)) + T(500, 345, '4 large eggs')
    + el(500, 440, 170, 80, '#fff')
    + ''.join(circ(380 + (i % 10) * 27 + (i // 10) % 2 * 13, 405 + (i // 10) * 17, 7, '#e8cf9a') for i in range(50)) + T(500, 555, 'about 50 tiny eggs'))

# --- heart, blood, breath
U = 'sci.body.heart-blood-breath.L5'
cut = lambda x, y, plaque: (rect(x, y, 300, 70, '#e8a0a0') + rect(x, y + 190, 300, 70, '#e8a0a0') + rect(x + 6, y + 70, 288, 120, '#f6d3d3', 0)
       + (path(f'M{x+60},{y+70} Q{x+110},{y+120} {x+170},{y+70}Z', YEL) + path(f'M{x+50},{y+190} Q{x+110},{y+140} {x+190},{y+190}Z', YEL)
          + circ(x + 120, y + 130, 22, '#a8211a') + circ(x + 150, y + 125, 16, '#a8211a') if plaque else
          arrow(x + 40, y + 130, x + 250, y + 130)))
put(U, 'expl.6', title('Two arteries, cut open') + cut(60, 150, False) + cut(440, 150, True)
    + T(210, 450, 'clear: blood flows') + T(590, 450, 'narrowed + clot') + T(590, 485, 'yellow fatty lining', 's'))

put(U, 'expl.4', title('Blood in and out of the heart')
    + tube('M430,250 C430,150 560,120 560,230 L560,380', 40, RED) + tube('M290,100 L350,240', 28, BLUE) + tube('M350,450 L350,545', 28, BLUE)
    + path('M400,240 C330,200 270,260 300,340 C320,400 380,450 410,470 C450,440 520,380 510,310 C500,240 450,200 400,240Z', '#d9534f')
    + arrow(300, 140, 335, 205) + arrow(350, 520, 350, 470) + arrow(510, 160, 560, 205) + T(630, 150, 'aorta') + T(190, 90, 'venae cavae') + T(190, 120, '(two blue tubes)', 's')
    + T(400, 345, 'heart'))

# --- bones and joints: a plate of calcium and protein foods
def tag(x, y, name, what, f): return T(x, y, name, 's') + T(x, y + 26, what, 's').replace('class="s"', f'class="s" style="fill:{f}"')
put('sci.body.bones-and-joints.L5', 'expl.14', title('A plate that feeds bones')
    + circ(400, 320, 245, '#c9ced8') + circ(400, 320, 205, '#e4e7ee')
    + el(250, 230, 52, 40, '#7a4a2b') + tag(250, 298, 'ragi mudde', 'calcium', '#b3541e')
    + path('M490,190 Q490,260 550,260 Q610,260 610,190Z', '#f6c744') + el(550, 190, 60, 14, '#f9dd7a') + tag(550, 298, 'dal', 'protein', '#2a6fa8')
    + ''.join(el(250 + dx, 400 + dy, 22, 12, '#4f9a3a', r) for dx, dy, r in ((0, 0, 20), (30, -12, -20), (14, -22, 60), (-18, -10, 10))) + tag(250, 448, 'drumstick leaves', 'calcium', '#b3541e')
    + path('M490,370 L500,420 Q550,440 600,420 L610,370Z', '#fff') + tag(550, 462, 'curd', 'calcium + protein', '#2a6fa8')
    + circ(400, 330, 38, '#d9a066') + ''.join(dot(400 + dx, 330 + dy, 3, '#fff6e0') for dx, dy in ((-14, -8), (8, -14), (14, 6), (-6, 14), (0, 0), (-20, 8))) + T(400, 385, 'sesame sweet', 's') + T(400, 410, 'calcium', 's').replace('class="s"', 'class="s" style="fill:#b3541e"'))

# --- kitchen science: turmeric in water and in oil
def bowl(x, f): return path(f'M{x-130},330 L{x+130},330 Q{x+110},470 {x},470 Q{x-110},470 {x-130},330Z', f)
put('sci.changes.kitchen-science.L5', 'expl.7', title('Turmeric in water and in oil')
    + bowl(210, '#cfe9f7') + ''.join(dot(150 + k * 22, 455 - (k % 2) * 4, 5, '#e0a800') for k in range(6)) + T(210, 520, 'water: specks sink') + T(210, 548, 'stays clear', 's')
    + bowl(590, '#f7e27a') + T(590, 520, 'oil: turns yellow') + T(590, 548, 'turmeric dissolves', 's')
    + path('M360,120 L440,120 L440,160 Q400,190 360,160Z', STEEL) + line([(440, 130), (520, 100)], 8) + ''.join(circ(380 + 22 * (k % 3), 110 - 14 * (k // 3), 8, '#6b4a2a') for k in range(5)) + T(400, 230, 'tempering: seeds pop', 's'))


# --- reversible and irreversible change
U = 'sci.changes.reversible-and-irreversible.L5'
def pan(x, y): return line([(x - 70, y + 70), (x, y), (x + 70, y + 70)], 3) + path(f'M{x-85},{y+70} L{x+85},{y+70} Q{x+60},{y+95} {x},{y+95} Q{x-60},{y+95} {x-85},{y+70}Z', '#c9ced8')
def nail(x, y, f): return rect(x - 55, y - 7, 110, 14, f, 4) + rect(x - 68, y - 13, 14, 26, f, 4)
put(U, 'expl.3', title('Rust is heavier than the iron it came from')
    + line([(110, 200), (690, 310)], 12) + poly([(400, 255), (350, 480), (450, 480)], '#8f8f98') + rect(290, 480, 220, 22, '#8f8f98')
    + pan(110, 200) + nail(110, 262, '#8f8f98') + pan(690, 310) + nail(690, 372, '#b5532a')
    + ''.join(circ(590 + 40 * k, 255 - 22 * (k % 2), 13, '#4aa3df') + T(590 + 40 * k, 261 - 22 * (k % 2), 'O', 's') for k in range(3))
    + T(110, 330, 'clean nail') + T(690, 440, 'rusted nail: heavier') + T(640, 205, 'oxygen joins', 's') + T(110, 360, 'lighter', 's'))

def bottle(x, sealed):
    b = path(f'M{x-70},230 L{x-70},520 Q{x-70},545 {x-45},545 L{x+45},545 Q{x+70},545 {x+70},520 L{x+70},230 Q{x+70},190 {x+30},170 L{x+30},110 L{x-30},110 L{x-30},170 Q{x-70},190 {x-70},230Z', '#e9f3d0')
    b += path(f'M{x-70},300 L{x-70},520 Q{x-70},545 {x-45},545 L{x+45},545 Q{x+70},545 {x+70},520 L{x+70},300Z', '#c44a2a')
    return b + (rect(x - 38, 92, 76, 26, '#4aa3df') if sealed else '')
put(U, 'expl.10', title('Fizz in a bottle')
    + bottle(220, True) + arrow(190, 330, 190, 255) + arrow(250, 255, 250, 330) + T(220, 600 - 15, 'sealed: both ways, balanced', 's')
    + bottle(580, False) + arrow(580, 290, 580, 60) + arrow(550, 290, 550, 150) + arrow(610, 290, 610, 150) + T(580, 585, 'open: gas only leaves', 's')
    + T(220, 215, 'gas', 's') + T(220, 410, 'drink', 's'))

def coin(x, y, face): return circ(x, y, 24, '#f6c744') + T(x, y + 8, face, 's')
put(U, 'expl.12', title('Ordered or mixed?')
    + ''.join(coin(75 + 72 * k, 140, 'H') for k in range(10)) + T(400, 215, 'all heads: 1 way', 't')
    + ''.join(coin(75 + 72 * k, 300, 'HT'[k % 2]) for k in range(10)) + T(400, 375, 'five heads, five tails: 252 ways', 't')
    + path('M80,440 L110,570 L270,570 L300,440Z', STEEL) + el(190, 440, 110, 16, '#cfe9f7') + el(190, 462, 70, 18, '#4a3a8c')
    + el(190, 478, 40, 12, '#4a3a8c') + T(520, 500, 'a drop of ink spreads', 't') + T(520, 540, 'out; it never gathers back', 's'))

# --- bonds
U = 'sci.chemistry.bonds.L5'
mm = lambda x, y, lab, f='#ffe3ee': circ(x, y, 34, f) + T(x, y + 8, lab, 's')
put(U, 'expl.2', title('Methane: four bonds, as far apart as they can be')
    + ''.join(line([(400, 330), p], 8, 'stroke="#d9b36b"') for p in ((400, 150), (211, 397), (589, 397), (430, 500)))
    + mm(400, 150, 'H') + mm(211, 397, 'H') + mm(589, 397, 'H') + mm(430, 500, 'H') + circ(400, 330, 44, '#4a4a58') + T(400, 340, 'C', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none"')
    + '<path d="M400,262 A68,68 0 0 1 462,358" fill="none" stroke="#e8593b" stroke-width="5"/>' + T(520, 270, '109.5°', 't') + T(690, 200, 'toothpicks = bonds', 's'))

put(U, 'expl.4', title('Water: the shared pair sits closer to oxygen')
    + circ(270, 300, 100, RED) + T(270, 315, 'O', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:none;font-size:48px"')
    + circ(560, 300, 50, '#fff') + T(560, 315, 'H', 't') + dot(405, 285, 10) + dot(405, 315, 10) + arrow(470, 410, 412, 330) + T(470, 445, 'two shared electrons', 's')
    + T(270, 440, 'slightly minus', 's') + T(560, 400, 'slightly plus', 's'))

def hexpts(cx, cy, r): return [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
hexes = [hexpts(585 + dx, 300, 78) for dx in (-67.5, 67.5)]
ice_pts = list(dict.fromkeys((round(x), round(y)) for h in hexes for x, y in h))
water_pts = [(140 + 55 * (k % 4) + (k // 4) * 14, 250 + 50 * (k // 4)) for k in range(10)]
put(U, 'expl.10', title('Liquid water and ice, 10 molecules each')
    + rect(90, 190, 280, 230, '#cfe9f7') + ''.join(mol(x + 20, y + 20, 37 * k) for k, (x, y) in enumerate(water_pts)) + T(230, 470, 'liquid: crowded close') + T(230, 500, 'less space', 's')
    + rect(420, 150, 330, 310, '#e9f6fb')
    + ''.join(f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in h)}" fill="none" stroke="#4aa3df" stroke-width="3" stroke-dasharray="6 5"/>' for h in hexes)
    + ''.join(mol(x, y, 40 * k) for k, (x, y) in enumerate(ice_pts))
    + T(585, 510, 'ice: open six-sided rings') + T(585, 540, 'more space', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, svg in out.items(): open(os.path.join(sys.argv[1], name + '.svg'), 'w').write(svg)

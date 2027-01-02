"""Pictures for sci.food.food-through-life.L1: python3 rw_food_through_life_l1.py <out>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly
from l45_h4 import rect, path, dashed, thin, drop, el, arrow
from l5_two_strands import big, TEAL
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CREAM, TABLE, STEEL, WATER, FAT, RED, SKIN, HAIR, WOOD = '#fff6e0', '#e8b468', '#cfd6e2', '#8fc9ee', '#f6c744', '#d8402f', '#b97a4f', '#2b2340', '#e0a24a'
WHITE, DAL, RICE, GREEN, PINK, BROWN, ORANGE = '#ffffff', '#f2c14b', '#fffdf2', '#5fae4a', '#f2a3a8', '#7a4a35', '#f08a2c'
def put(key, body, bg=CREAM): open(f'{OUT}/{key}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def head(s): return big(400, 58, s, 32)
def table(y=400): return rect(-10, y, 820, 620 - y, TABLE, 0)
def grp(b, x, y, s=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{b}</g>'
# ---- things, drawn round 0,0 at about 120 across
def bowl(f=None, bits=None):
    b = path('M-65,0 C-62,55 -35,62 0,62 C35,62 62,55 65,0 Z', STEEL) + el(0, 0, 65, 17, '#aeb7c6')
    if f: b += el(0, 2, 56, 12, f)
    if bits: b += ''.join(dot(-40 + k * 13, 2 + (k * 7 % 9) - 4, 3, bits) for k in range(7))
    return b
def spoon(f=STEEL): return thin(0, 0, 0, 75, INK, 13) + thin(0, 0, 0, 74, STEEL, 7) + el(0, -22, 20, 28, f)
def tumbler(f=WATER): return path('M-38,-60 L38,-60 L30,60 L-30,60 Z', '#eef4f8') + path('M-34,-20 L34,-20 L30,60 L-30,60 Z', f)
def steel_tumbler(): return path('M-38,-60 L38,-60 L30,60 L-30,60 Z', STEEL) + el(0, -60, 38, 9, '#aeb7c6')
def marble(r=24): return circ(0, 0, r, '#4aa3df') + path(f'M{-r*.6},{r*.2} Q0,{-r*.6} {r*.6},{-r*.1}', w=4, col='#fff')
def egg(): return path('M0,-48 C26,-48 42,-4 42,16 C42,40 22,50 0,50 C-22,50 -42,40 -42,16 C-42,-4 -26,-48 0,-48Z', '#f7e6d4')
def banana(): return path('M-60,-25 C-45,35 25,50 62,-10 L54,-20 C25,12 -20,5 -48,-32 Z', '#f6d33c') + line([(-60, -25), (-52, -35)], 7)
def slice_(f='#fff3b8', e='#f0dc8a', r=30): return circ(0, 0, r, f) + circ(0, 0, r * .55, e) + ''.join(dot(r * .28 * math.cos(a), r * .28 * math.sin(a), 2.5) for a in (0, 2.1, 4.2))
def carrot(): return path('M-62,-14 C-30,-28 20,-12 64,6 C20,20 -30,22 -62,14 Z', ORANGE) + path('M-62,0 L-88,-18 M-62,0 L-92,0 M-62,0 L-88,18', w=7, col=GREEN) + thin(-35, -14, -28, -2) + thin(0, 10, 5, 0)
def cslice(f=ORANGE, r=26): return circ(0, 0, r, f) + circ(0, 0, r * .45, '#f7b063')
def idli(): return path('M-58,8 C-45,-32 45,-32 58,8 C40,28 -40,28 -58,8Z', WHITE) + path('M-45,8 Q0,18 45,8', w=2)
def biscuit(r=36): return circ(0, 0, r, '#d9a05b') + ''.join(dot(r * .55 * math.cos(k * 1.05), r * .55 * math.sin(k * 1.05), 3) for k in range(6)) + dot(0, 0, 3)
def ricep(): return path('M-50,18 Q-35,-26 0,-28 Q35,-26 50,18Z', RICE) + ''.join(thin(-28 + k * 11, 6 - (k * 5 % 17), -22 + k * 11, 3 - (k * 5 % 17), INK, 2) for k in range(6))
def paper(): return rect(-45, -60, 90, 120, WHITE, 4)
def pencil(): return grp(rect(-8, -60, 16, 100, '#f6c22c', 2) + poly([(-8, 40), (8, 40), (0, 62)], '#f3d9b0') + rect(-8, -72, 16, 14, PINK, 2), 0, 0, 1, 25)
def crayons(): return ''.join(rect(-42 + k * 22, -40, 18, 70, c, 2) + poly([(-42 + k * 22, -40), (-24 + k * 22, -40), (-33 + k * 22, -60)], c) for k, c in enumerate((RED, '#4aa3df', GREEN, FAT))) + rect(-52, 0, 104, 58, '#e8593b', 5)
def phone(): return rect(-30, -60, 60, 120, INK, 10) + rect(-24, -46, 48, 88, '#cfe8fa', 3)
def book(): return rect(-60, -40, 120, 80, '#3f7fc4', 5) + rect(-60, 28, 120, 12, WHITE, 2)
def tape(): return circ(0, 0, 42, '#ecd28a') + circ(0, 0, 20, CREAM) + rect(30, 24, 42, 18, '#ecd28a', 1)
def string(): return path('M-50,10 C-60,-40 30,-50 35,-5 C38,40 -35,35 -25,0 C-15,-25 20,-15 10,8 C0,25 40,45 60,25', w=7, col=RED)
def mirror(): return thin(0, 30, 0, 75, INK, 20) + thin(0, 32, 0, 74, '#e57fa3', 13) + circ(0, -12, 46, '#e57fa3') + circ(0, -12, 36, '#dff0fa')
def pot(f=None): return rect(-70, -25, 140, 85, STEEL, 12) + el(0, -25, 70, 18, '#aeb7c6') + (el(0, -23, 60, 13, f) if f else '') + line([(-70, 5), (-88, 5)], 9) + line([(70, 5), (88, 5)], 9)
def lidpot(): return pot() + path('M-72,-25 Q0,-62 72,-25 Z', '#dfe5ee') + circ(0, -50, 9, INK)
def jug(f=WATER): return path('M-50,-60 L50,-60 L58,70 L-58,70 Z', '#eef4f8') + path('M-52,-32 L52,-32 L58,70 L-58,70Z', f) + path('M54,-35 C100,-35 100,40 57,40', w=9)
def fork(): return thin(0, -5, 0, 70, INK, 11) + thin(0, -5, 0, 69, STEEL, 6) + ''.join(thin(x, -50, x, -18, INK, 5) for x in (-15, -5, 5, 15)) + path('M-15,-18 Q-15,-2 0,-2 Q15,-2 15,-18Z', STEEL)
def tissue(): return poly([(-48, 35), (-30, -35), (48, -28), (36, 40)], WHITE) + thin(-12, -33, -6, 37, '#b9c2cf', 2)
def nut(): return path('M-52,0 C-52,-32 -18,-30 0,-16 C18,-30 52,-32 52,0 C52,32 18,30 0,16 C-18,30 -52,32 -52,0Z', '#d9a869') + ''.join(dot(x, y, 3) for x, y in ((-32, -6), (-22, 9), (22, -8), (33, 7)))
def grape(): return el(0, 0, 32, 40, '#7d4a9c') + line([(0, -40), (6, -56)], 6) + path('M-14,-18 Q-20,0 -14,14', w=4, col='#c9a8dd')
def popcorn(): return circ(-18, 4, 22, WHITE) + circ(16, -8, 24, WHITE) + circ(8, 18, 20, '#fff3cf') + dot(2, 4, 6, '#d9a02c')
def murukku(): return ''.join(f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>' for r in (38, 20) for c, w in ((INK, 17), ('#d99a3e', 11)))
def xx(r=62): return thin(-r, -r, r, r, RED, 10) + thin(r, -r, -r, r, RED, 10)
def grid(items, y0=150, cols=None):
    n = len(items); cols = cols or (4 if n > 6 else 3 if n > 4 else n if n < 4 else 2); rows = -(-n // cols); out = ''
    dx, dy = 800 / cols, (560 - 20) / rows
    for k, (b, name) in enumerate(items):
        x, y = dx * (k % cols) + dx / 2, 20 + dy * (k // cols) + dy / 2 - 18
        out += grp(b, x, y, .82 if rows > 2 else 1.02) + big(x, y + (84 if rows > 2 else 108), name, 24)
    return out
# ---- people
def face(kind='child', r=50, mouth='smile'):
    b = {'baby': '', 'child': circ(r * .75, -r * .8, r * .32, HAIR), 'elder': circ(0, -r * 1.12, r * .3, '#e8e6e6'), 'adult': ''}[kind]
    hair = '#e8e6e6' if kind == 'elder' else HAIR
    b += circ(0, 0, r, SKIN)
    b += path(f'M{-r*.3},{-r*.95} Q0,{-r*1.25} {r*.25},{-r*.97} Q0,{-r*.8} {-r*.3},{-r*.95}Z', HAIR) if kind == 'baby' else path(f'M{-r},{-r*.05} A{r},{r} 0 0 1 {r},{-r*.05} Q{r*.5},{-r*.5} 0,{-r*.5} Q{-r*.5},{-r*.5} {-r},{-r*.05}Z', hair)
    b += dot(-r * .35, 0, r * .09) + dot(r * .35, 0, r * .09)
    if kind == 'elder': b += f'<circle class="o" cx="{-r*.35}" cy="0" r="{r*.24}" fill="none"/><circle class="o" cx="{r*.35}" cy="0" r="{r*.24}" fill="none"/>'
    b += path(f'M{-r*.25},{r*.42} Q0,{r*.65} {r*.25},{r*.42}', w=4) if mouth == 'smile' else path(f'M{-r*.2},{r*.5} L{r*.2},{r*.5}', w=4) if mouth == 'flat' else el(0, r * .5, r * .14, r * .16, '#7a1f2a')
    return b
def bust(kind, col, r=50, mouth='smile', arms=None):  # sitting: head at 0,0 and folded legs below
    b = el(0, r * 3.35, r * 1.9, r * .48, '#5d5a8c') if arms is not None else ''
    b += path(f'M{-r*.75},{r*3.3} C{-r*.95},{r*1.3} {-r*.5},{r*1.05} 0,{r*1.05} C{r*.5},{r*1.05} {r*.95},{r*1.3} {r*.75},{r*3.3} Z', col) + face(kind, r, mouth)
    for s, (hx, hy) in zip((-1, 1), arms or []):
        d = f'M{s*r*.6},{r*1.45} Q{s*r*1.15},{r*2.2} {hx},{hy}'
        b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{r*.44}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{r*.32}" stroke-linecap="round"/>' + circ(hx, hy, r * .2, SKIN)
    return b
def mouth(teeth, r=70, mark=None):
    b = el(0, 0, r, r * .62, '#7a1f2a') + el(0, r * .3, r * .5, r * .22, '#e77f86') + f'<ellipse cx="0" cy="0" rx="{r}" ry="{r*.62}" fill="none" stroke="#d98379" stroke-width="9"/>'
    for (a, up) in teeth:
        x = a * r; y = math.sqrt(max(0, 1 - a * a)) * r * .62 - 9
        b += rect(x - r * .075, -y if up else y - r * .2, r * .15, r * .2, WHITE, 3)
    return b
ROW = [-.68, -.5, -.3, -.1, .1, .3, .5, .68]
# ================= top, intro
put('summary', table(330) + head('Three bowls in one home') + grp(bowl(RICE), 150, 330, 1.45) + grp(spoon(), 205, 285, .8, 35) + el(400, 375, 125, 42, STEEL) + el(400, 370, 95, 28, '#e9edf4') + grp(idli(), 365, 362, .85) + ''.join(grp(rect(-38, -7, 76, 14, ORANGE, 4), 435, 358 + k * 16, 1, -8) for k in (0, 1)) + grp(bowl(RICE, '#d8cfae'), 650, 330, 1.45)
    + big(150, 480, 'the baby') + big(150, 515, 'smooth porridge', 24) + big(400, 480, 'the child') + big(400, 515, 'idli, raw carrot', 24) + big(650, 480, 'the elder') + big(650, 515, 'soft kanji', 24))
put('hook', table(360) + head('One kitchen. Who eats what?') + ''.join(grp(face(k, 52), x, 175) for k, x in (('baby', 140), ('child', 400), ('elder', 660))) + grp(path('M-28,-55 L28,-55 L34,60 L-34,60Z', WHITE) + rect(-32, -72, 64, 20, '#4aa3df', 4) + path('M-14,-72 Q0,-104 14,-72Z', '#f3d2b0'), 140, 350, 1)
    + grp(carrot(), 410, 375, 1.2) + grp(bowl(RICE, '#d8cfae'), 660, 345, 1.3) + big(140, 480, 'new baby') + big(140, 516, 'only milk', 25) + big(400, 480, 'child of six') + big(400, 516, 'raw carrot', 25) + big(660, 480, 'great-grandmother', 27) + big(660, 516, 'soft kanji', 25))
# ================= cards
put('expl.1', table(360) + head('How much milk does a baby drink at one time?') + grp(marble(30), 210, 345) + arrow(290, 340, 440, 340) + grp(egg(), 560, 300, 1.55) + big(210, 430, 'first day') + big(210, 466, 'about 1 teaspoon', 27) + big(210, 500, 'like a large marble', 25) + big(560, 430, 'about ten days old') + big(560, 466, 'about 10 teaspoons', 27) + big(560, 500, 'like a hen\'s egg', 25))
b = head('When does a new baby drink?') + f'<circle cx="400" cy="330" r="185" fill="none" stroke="#dcd3bd" stroke-width="44"/><path d="M400,145 A185,185 0 0 1 400,515" fill="none" stroke="#ffe08a" stroke-width="44"/><path d="M400,515 A185,185 0 0 1 400,145" fill="none" stroke="#6b78b4" stroke-width="44"/>'
for k in range(10):
    a = math.radians(18 + 36 * k); b += grp(drop(0, 0, 1, WHITE), 400 + 185 * math.sin(a), 330 - 185 * math.cos(a), 1.1)
b += big(700, 330, 'day') + big(100, 330, 'night') + big(400, 320, '10 times', 36) + big(400, 360, 'in one day and night', 24)
put('expl.1.0', b)
b = head('How the milk is made')
for k, (x, n1, n2) in enumerate(((105, 'her food', ''), (300, 'her stomach', 'and gut'), (500, 'her blood', ''), (695, 'her breast', 'makes milk'))):
    b += circ(x, 290, 76, WHITE) + big(x, 415, n1, 26) + (big(x, 448, n2, 26) if n2 else '')
    if k < 3: b += poly([(x + 86, 278), (x + 112, 290), (x + 86, 302)], INK)
b += el(105, 300, 62, 26, STEEL) + grp(ricep(), 90, 290, .7) + el(138, 296, 20, 12, DAL) + el(105, 312, 18, 8, GREEN)
b += path('M285,235 L285,258 C262,262 258,300 285,312 C318,322 335,290 318,266 C310,254 303,262 300,235Z', PINK) + path('M285,312 C262,330 340,326 332,340 C322,352 282,340 280,352', w=9, col='#d9727c')
b += f'<path d="M428,310 C460,250 530,340 574,275" fill="none" stroke="{RED}" stroke-width="34"/>' + ''.join(dot(x, y, 7, '#8d1420') for x, y in ((450, 288), (482, 293), (515, 306), (548, 296)))
b += ''.join(circ(695 + 42 * math.cos(k * .785), 280 + 42 * math.sin(k * .785), 15, PINK) + dot(695 + 42 * math.cos(k * .785), 280 + 42 * math.sin(k * .785), 4) for k in range(8)) + drop(695, 284, .9, WHITE)
b += big(695, 490, '(the pink rounds are cells)', 23, '#6b4a5a').replace('x="695"', 'x="630"')
put('expl.2.0', b)
b = head('Ten spoons of mother\'s milk')
for k in range(10):
    x, y = 100 + 150 * (k % 5), 190 + 190 * (k // 5)
    f = '#4aa3df' if k < 8 else FAT
    b += grp(spoon(f), x, y, 1.15)
    if k == 8: b += path(f'M{x-23},{y-25} A23,32 0 0 0 {x+23},{y-25} L{x+14},{y-46} L{x-14},{y-46}Z'.replace(f'L{x+14},{y-46} L{x-14},{y-46}', f'L{x+20},{y-38} L{x-20},{y-38}'), '#4aa3df', w=2)
b += dot(150, 535, 14, '#4aa3df') + big(175, 544, 'water', 27, a='start') + dot(330, 535, 14, FAT) + big(355, 544, 'sugar, fat and protein', 27, a='start')
put('expl.2.1', b)
def Y(x, y, s=1, r=0): return grp(path('M0,26 L0,0 L-18,-20 M0,0 L18,-20', w=13, col=INK) + path('M0,26 L0,0 L-18,-20 M0,0 L18,-20', w=7, col='#3f7fd0'), x, y, s, r)
def germ(x, y): return ''.join(thin(x, y, x + 32 * math.cos(k), y + 32 * math.sin(k), INK, 4) for k in range(7)) + circ(x, y, 22, '#7dbb42')
b = head('How the baby gets germ-fighters')
b += grp(bust('adult', '#d6568c', 44), 140, 200) + Y(112, 285, .8) + Y(165, 295, .8, 20) + Y(140, 325, .8, -15) + arrow(215, 270, 275, 270)
b += path('M360,155 C410,225 428,262 428,300 A68,68 0 0 1 292,300 C292,262 310,225 360,155Z', WHITE) + Y(345, 262, .8) + Y(378, 275, .8, 25) + Y(355, 306, .7, -10) + arrow(440, 270, 500, 270)
b += path('M520,190 C600,165 700,215 790,190 L790,360 C700,385 600,335 520,360Z', '#f7c6c9') + germ(640, 275) + Y(598, 275, 1, 90) + Y(682, 275, 1, -90) + Y(560, 225, .8, 30) + Y(745, 325, .8, -30)
b += big(140, 430, 'the mother') + big(140, 464, 'makes them', 26) + big(360, 430, 'some go into') + big(360, 464, 'her milk', 26) + big(650, 430, 'in the baby\'s gut') + big(650, 464, 'they hold a germ', 26) + Y(270, 535, .8) + big(300, 545, 'antibody', 25, a='start') + germ(480, 535) + big(525, 545, 'germ', 25, a='start')
put('expl.4.0', b)
b = head('How much of the milk is fat?')
for x, n, p in ((110, 'human', .04), (300, 'cow', .04), (490, 'blue whale', .4), (690, 'hooded seal', .6)):
    h = 300; b += rect(x - 55, 130, 110, h, WHITE, 6) + rect(x - 55, 130 + h * (1 - p), 110, h * p, FAT, 3) + big(x, 475, n, 27)
b += dot(190, 535, 13, FAT) + big(212, 544, 'fat', 26, a='start') + circ(330, 535, 12, WHITE) + big(352, 544, 'everything else, mostly water', 26, a='start')
put('expl.5', b)
b = head('What has changed at six months?')
for x in (145, 400, 655): b += rect(x - 118, 95, 236, 320, WHITE, 14)
b += grp(bust('baby', FAT, 40, 'smile', [(-45, 120), (45, 120)]), 145, 210) + big(145, 455, 'The baby can sit', 25) + big(145, 487, 'with a little help.', 25)
b += f'<path d="M30,380 C52,372 66,345 84,325" fill="none" stroke="{INK}" stroke-width="28" stroke-linecap="round"/><path d="M30,380 C52,372 66,345 84,325" fill="none" stroke="#d6568c" stroke-width="21" stroke-linecap="round"/>' + circ(88, 320, 14, SKIN)
b += circ(400, 250, 88, SKIN) + dot(368, 225, 7) + dot(432, 225, 7) + el(400, 285, 36, 22, '#7a1f2a') + el(400, 305, 22, 25, '#e77f86') + big(400, 455, 'The tongue stops', 25) + big(400, 487, 'pushing food out.', 25)
for x, p, n in ((598, .9, 'birth'), (712, .15, '6 months')): b += rect(x - 38, 160, 76, 170, '#f4f7fb', 10) + rect(x - 38, 160 + 170 * (1 - p), 76, 170 * p, '#a3503a', 6) + big(x, 368, n, 23)
b += big(655, 455, 'The iron saved up', 25) + big(655, 487, 'is running low.', 25)
put('expl.7.0', b)
b = ''
for (x, y, f, bt, n, p) in ((210, 130, '#8a5a44', None, 'ragi porridge', 'Karnataka, Tamil Nadu'), (590, 130, '#f0d58a', None, 'banana porridge', 'Kerala'), (210, 390, DAL, '#b07a1a', 'khichdi', 'Gujarat to Bengal'), (590, 390, RICE, DAL, 'soft rice, dal and ghee', 'many homes')):
    b += grp(bowl(f, bt), x, y, 1.6) + big(x, y + 140, n, 28) + big(x, y + 172, p, 24, '#6b4a5a')
put('expl.8', b)
b = head('Never for a baby')
for (x, y, t, n) in ((210, 180, grp(nut(), 0, 0, 1.2), 'whole groundnuts'), (590, 180, grape(), 'whole grapes'), (210, 420, popcorn(), 'popcorn'), (590, 420, carrot(), 'hard raw pieces')): b += grp(t + xx(), x, y, 1.1) + big(x, y + 112, n, 27)
put('expl.9.0', b)
b = head('More teeth, harder food')
M = [('new baby', 'no teeth', 'milk', []), ('1 year', 'a few teeth', 'soft lumps', [(-.1, 1), (.1, 1), (-.1, 0), (.1, 0), (.3, 1), (-.3, 1)]), ('3 years', '20 milk teeth', 'soft pieces', [(a, u) for a in (-.76, -.6, -.44, -.27, -.09, .09, .27, .44, .6, .76) for u in (0, 1)]), ('6 years', 'maybe a gap', 'crunchy food', [(a, u) for a in (-.76, -.6, -.44, -.27, -.09, .09, .27, .44, .6, .76) for u in (0, 1) if not (u and a == .09)])]
for k, (a, t, f, te) in enumerate(M): x = 105 + 197 * k; b += big(x, 140, a, 28) + grp(mouth(te, 78), x, 240) + big(x, 345, t, 23) + grp([path('M-24,-45 L24,-45 L28,45 L-28,45Z', WHITE), bowl(RICE, '#c9a860'), grp(slice_(), -25, 0) + grp(slice_(), 30, 5), carrot()][k], x + (12 if k == 3 else 0), 430, .85) + big(x, 525, f, 24)
put('expl.11', b)
b = head('Which teeth do what?') + el(400, 310, 250, 185, '#7a1f2a') + el(400, 400, 110, 62, '#e77f86') + '<ellipse cx="400" cy="310" rx="250" ry="185" fill="none" stroke="#d98379" stroke-width="22"/>'
for up in (1, 0):
    for k, a in enumerate((-.78, -.6, -.28, -.1, .1, .28, .6, .78)):
        fr = abs(a) < .4; w = 40 if fr else 52; h = 52 if fr else 38; x = 400 + a * 250; y = math.sqrt(1 - a * a) * 185
        b += rect(x - w / 2, 310 - y + 8 if up else 310 + y - 8 - h, w, h, '#f2938c' if fr else '#7db4e6', 9 if fr else 12)
b += big(400, 245, 'front teeth cut', 30, '#fff') + big(400, 300, 'back teeth grind', 30, '#bfe0ff') + big(400, 555, 'The front ones are thin and sharp, the back ones wide and bumpy.', 23)
put('expl.11.0', b)
def kid(h, col):  # whole child, feet at 0,0, height h
    s = h / 300; return grp(rect(-32, -110, 27, 105, '#6c5a9c', 8) + rect(5, -110, 27, 105, '#6c5a9c', 8) + el(-22, -3, 24, 9, HAIR) + el(22, -3, 24, 9, HAIR) + rect(-60, -198, 18, 90, SKIN, 9) + rect(42, -198, 18, 90, SKIN, 9) + rect(-46, -205, 92, 105, col, 20) + grp(face('child', 46), 0, -248), 0, 0, s)
b = table(480) + big(250, 80, 'last year', 30) + big(550, 80, 'this year', 30) + grp(kid(300, '#f29a38'), 250, 490) + grp(kid(325, '#f29a38'), 550, 490) + dashed([(130, 190), (680, 190)], RED, 4) + big(400, 550, 'A little taller, all of it made from food', 27)
put('expl.12', b)
def chappal(L, x0, y):
    return path(f'M{x0},{y} C{x0},{y-62} {x0+L*.3},{y-52} {x0+L*.5},{y-50} C{x0+L*.75},{y-78} {x0+L},{y-62} {x0+L},{y} C{x0+L},{y+62} {x0+L*.75},{y+70} {x0+L*.5},{y+46} C{x0+L*.3},{y+52} {x0},{y+62} {x0},{y}Z', '#5aa6a0') + line([(x0 + L * .45, y - 48), (x0 + L * .8, y), (x0 + L * .45, y + 44)], 14)
b = head('Last year\'s chappal is too short now') + big(60, 205, 'last year', 27, a='start') + big(60, 395, 'this year', 27, a='start')
b += chappal(400, 240, 195) + chappal(430, 240, 385) + rect(640, 300, 30, 170, ORANGE, 3, 'fill-opacity=".8"') + dashed([(640, 110), (640, 480)], INK, 3)
b += big(520, 530, 'this much more foot, made from food', 27, '#a8480a')
put('expl.12.0', b)
b = rect(150, -10, 90, 640, WOOD, 0) + head('').replace('400', '400') + big(520, 70, 'A child of six', 32) + rect(165, 180, 60, 330, '#fff3cf', 3) + rect(165, 255, 60, 70, ORANGE, 0, 'fill-opacity=".7"') + line([(165, 255), (250, 255)], 7) + line([(165, 325), (250, 325)], 7) + big(262, 264, 'this year', 27, a='start') + big(262, 336, 'last year', 27, a='start')
b += big(590, 262, '5 or 6 centimetres', 27, '#a8480a') + big(590, 296, 'taller', 27, '#a8480a') + ''.join(grp(t, x, 430, .75) + big(x, 515, n, 24) for t, x, n in ((bowl(DAL), 330, 'dal'), (egg(), 450, 'egg'), (bowl(WHITE), 570, 'curd'), (bowl(GREEN), 690, 'greens'))) + big(510, 565, 'the food it was made from', 25)
put('expl.12.1', b)
b = head('New parts in a grown-up') + f'<g fill="#e9c3a0" stroke="{INK}" stroke-width="4"><path d="M165,205 C165,165 335,165 335,205 L345,390 L315,390 L305,250 L300,560 L258,560 L250,410 L242,560 L200,560 L195,250 L185,390 L155,390Z"/><circle cx="250" cy="125" r="48"/></g>' + path('M222,270 C280,262 285,292 225,294 C215,318 285,308 280,328 C270,346 222,330 228,350', w=13, col='#d9727c') + path('M268,215 L275,255 M268,215 L232,250', w=6, col=RED)
for y, (x1, y1), a, c in ((180, (330, 200), 'skin', 'new in about a month'), (315, (285, 310), 'inside of the gut', 'new in a few days'), (450, (274, 250), 'red blood cells', 'new in about four months')): b += line([(x1, y1), (425, y - 5)], 3) + big(440, y, a, 30, TEAL, 'start') + big(440, y + 36, c, 26, a='start')
put('expl.13', b)
def bead(x, y, c='#fff'): return circ(x, y, 24, c)
b = thin(400, 90, 400, 520, '#c9bd9a', 4) + big(200, 70, 'with the helper', 30) + big(600, 70, 'without the helper', 30)
b += bead(85, 190) + bead(133, 190) + big(110, 250, 'milk sugar', 24) + arrow(165, 190, 220, 190) + path('M240,160 L300,215 M240,215 L300,160', w=9, col='#5b6b86') + circ(234, 152, 13, CREAM) + circ(234, 223, 13, CREAM) + big(290, 272, 'helper cuts', 24) + arrow(200, 290, 200, 345) + bead(150, 380) + bead(250, 380) + big(200, 455, 'two small pieces,', 25) + big(200, 488, 'the body can use them', 25)
b += bead(480, 190) + bead(528, 190) + big(505, 250, 'milk sugar', 24) + arrow(560, 190, 620, 190) + ''.join(rect(640 + k * 42, 170 + k * 14, 60, 26, FAT, 13) for k in (0, 1)) + big(690, 250, 'bacteria eat it', 24) + arrow(600, 270, 600, 318) + ''.join(f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#e9f6ef"/>' for x, y, r in ((545, 385, 20), (600, 370, 28), (655, 390, 18), (625, 418, 13))) + big(600, 488, 'gas in the tummy', 25)
put('expl.14.0', b)
b = head('What changes for many old people')
for x in (145, 400, 655): b += rect(x - 118, 95, 236, 300, WHITE, 14)
b += grp(mouth([(-.5, 1), (.3, 1), (-.1, 0), (.5, 0)], 92), 145, 240) + big(145, 440, 'fewer teeth')
b += grp(mouth([(a, 1) for a in ROW], 92), 400, 240) + drop(400, 262, 1) + big(400, 440, 'less saliva') + big(400, 474, 'in the mouth', 25)
b += grp(tumbler(), 595, 290, 1.1) + grp(face('elder', 42, 'flat'), 700, 205) + big(655, 440, 'less thirst') + big(655, 474, 'the glass stays full', 25)
put('expl.15.0', b)
b = head('Two bowls of kanji, seen from the side')
for x, rich in ((210, 0), (590, 1)):
    b += path(f'M{x-145},200 C{x-140},400 {x-70},420 {x},420 C{x+70},420 {x+140},400 {x+145},200Z', '#f6f1dd') + ''.join(el(x - 85 + (k * 47 % 175), 340 + (k * 23 % 60), 9, 4, WHITE, k * 40) for k in range(9))
    if rich: b += path(f'M{x-118},330 C{x-95},410 {x-60},418 {x},418 C{x+60},418 {x+95},410 {x+118},330Z', DAL) + ''.join(el(x - 90 + k * 36, 232 + (k * 29 % 44), 19, 8, GREEN, 20) for k in range(6)) + path(f'M{x-70},202 Q{x},140 {x+70},202Z', WHITE)
b += big(210, 475, 'only rice and water', 28) + big(590, 475, 'curd, greens and dal too', 28) + big(590, 158, 'curd', 24) + big(590, 385, 'dal', 24) + big(690, 268, '', 24) + big(590, 326, 'greens', 24)
put('expl.16', b)
b = head('How to mix ORS') + grp(jug(), 95, 250, 1.1) + big(105, 395, '1 litre of', 28) + big(105, 430, 'clean water', 28) + big(225, 265, '+', 50)
def level(f, half=0): return thin(0, 0, 70, 0, INK, 11) + thin(0, 0, 69, 0, STEEL, 6) + path('M-52,-6 L0,-6 C0,26 -52,26 -52,-6Z', STEEL) + (rect(-52, -12, 52, 8, f, 1) if not half else rect(-52, -12, 26, 8, f, 1))
b += ''.join(grp(level(WHITE), 325 + 150 * (k % 2), 165 + 75 * (k // 2)) for k in range(6)) + big(390, 395, '6 level teaspoons', 28) + big(390, 430, 'of sugar', 28) + big(590, 265, '+', 50) + grp(level('#9aa3b2', 1), 680, 240, 1.1) + big(690, 395, 'half a level', 28) + big(690, 430, 'teaspoon', 28) + big(690, 465, 'of salt', 28)
b += big(400, 515, 'Level means flat on top, with no heap.', 27, TEAL)
put('expl.19', b)
b = head('In the wall of the gut') + rect(60, 110, 680, 120, '#eaf6fd', 0) + rect(60, 360, 680, 130, '#f9d7d3', 0) + big(80, 145, 'inside the gut', 25, a='start') + big(80, 475, 'in the body', 25, a='start')
for x in (60, 270, 500): b += rect(x, 230, {60: 120, 270: 140, 500: 240}[x], 130, '#e58d8d', 4)
b += rect(180, 230, 90, 130, '#fff6e0', 0) + rect(410, 230, 90, 130, '#fff6e0', 0)
b += big(620, 302, 'wall of the gut', 25, '#fff') + big(225, 222, 'door', 24) + big(455, 222, 'door', 24)
for x in (225, 455): b += circ(x - 19, 262, 14, WHITE) + circ(x + 19, 262, 14, '#9aa3b2') + ''.join(drop(x + dx, y, .62) for dx, y in ((-18, 312), (18, 312))) + arrow(x, 335, x, 400)
b = b.replace('big', 'big') + circ(160, 540, 13, WHITE) + big(182, 549, 'sugar', 26, a='start') + circ(345, 540, 13, '#9aa3b2') + big(367, 549, 'salt', 26, a='start') + drop(515, 538, .7) + big(540, 549, 'water', 26, a='start')
put('expl.19.0', b)
b = head('How long do they live?')
for y, n, v, t in ((140, 'mouse', 2, 'about 2 years'), (230, 'elephant', 60, 'about 60 years'), (320, 'Greenland shark', 350, 'perhaps 300 to 400 years'), (440, 'hydra', 0, '')):
    b += big(40, y + 10, n, 27, a='start')
    if v: b += rect(290, y - 20, max(4, v * .9 + 1), 40, '#6fb7b0', 3)
    if v and v < 100: b += big(300 + v * .9, y + 10, t, 26, a='start')
b += big(290, 372, 'perhaps 300 to 400 years', 26, a='start') + big(300, 455, '?', 52, RED, 'start') + big(350, 440, 'seems not to grow old,', 26, a='start') + big(350, 472, 'and nobody knows how long', 26, a='start') + big(400, 555, 'A longer bar means a longer life.', 25, TEAL)
put('expl.20', b)
# ================= things needed
CK = grp(cslice('#f6a04d'), -32, 4) + grp(cslice('#f6a04d'), 2, -18) + grp(cslice('#f6a04d'), 32, 8)
put('flow.e1', grid([(slice_(), 'banana slice'), (ricep(), 'cooked rice'), (idli(), 'plain idli'), (bowl(WATER) + grp(idli(), 0, -4, .55), 'soaked idli'), (biscuit(), 'biscuit'), (cslice(), 'raw carrot slice'), (CK, 'cooked carrot'), (bowl(WATER), 'warm water'), (el(0, 0, 75, 36, STEEL) + el(0, -3, 54, 23, '#e9edf4'), 'steel plate'), (tumbler(), 'water to sip'), (tissue(), 'tissue'), (spoon(), 'spoon')]))
put('flow.a2', grid([(rect(-85, -60, 170, 120, WHITE, 4) + dashed([(0, -58), (0, 58)], INK, 3), 'folded paper'), (crayons(), 'crayons'), (face('elder', 55), 'an older person'), (phone(), 'or a phone to call them')], cols=2))
put('flow.a3', grid([(spoon(), 'teaspoon'), (bowl(), 'small katori'), (tumbler(), 'water'), (marble(), 'marble'), (egg(), 'hen\'s egg'), (grp(bowl(), 0, -6, 1.25), 'big bowl')]))
put('flow.a4', grid([(grp(ricep(), 0, 0), 'quarter cup of rice'), (jug(), '5 cups of water'), (bowl(DAL), '3 spoons of dal'), (bowl(WHITE), 'pinch of salt'), (grp(spoon('#ffd84a'), 0, -20), 'spoon of ghee'), (lidpot(), 'big pot with a lid'), (grp(bowl(), -45, 0, .7) + grp(bowl(), 50, 0, .7), 'two katoris')], cols=3))
put('flow.a5', grid([(mirror(), 'mirror'), (idli(), 'plain idli'), (tumbler(), 'water'), (paper(), 'paper'), (pencil(), 'pencil')]))
put('flow.c1', grid([(pot(DAL), 'pot of khichdi'), (''.join(grp(bowl(), x, 0, .5) for x in (-70, 0, 70)), 'three katoris'), (fork(), 'fork'), (spoon(), 'spoon'), (bowl(WHITE), 'curd'), (bowl('#ffd84a'), 'ghee'), (tumbler(), 'warm water'), (grp(bowl(WHITE), 0, 0, .7), 'pinch of salt'), (bowl(ORANGE), 'soft vegetables'), (paper(), 'paper'), (pencil(), 'pencil')]))
put('flow.c2', grid([(steel_tumbler(), 'steel tumbler'), (string(), 'coloured string'), (paper(), 'paper'), (pencil(), 'pencil'), (tape(), 'tape')]))
put('flow.p1', grid([(tape(), 'paper tape'), (book(), 'flat hard-cover book'), (pencil(), 'pencil'), (face('adult', 55), 'a grown-up to help')], cols=2))
# ================= steps
def tooth(x, y, s=1, cut=0): return grp(path('M-30,-35 C-15,-48 -5,-32 0,-32 C5,-32 15,-48 30,-35 C42,-15 28,10 24,42 C12,48 10,15 0,15 C-10,15 -12,48 -24,42 C-28,10 -42,-15 -30,-35Z', WHITE) + (thin(-48, 46, 48, -46, RED, 9) if cut else ''), x, y, s)
F6 = [(slice_(), 'banana'), (ricep(), 'rice'), (idli(), 'idli'), (bowl(WATER) + grp(idli(), 0, -4, .55), 'soaked idli'), (biscuit(), 'biscuit'), (cslice(), 'raw carrot')]
b = tooth(190, 100) + big(190, 185, 'needs teeth', 28) + tooth(590, 100, 1, 1) + big(590, 185, 'no teeth needed', 28)
for k, (t, n) in enumerate(F6): x = 70 + 132 * k; b += grp(t, x, 290, .8) + big(x, 375, n, 23) + rect(x - 45, 400, 90, 90, WHITE, 6)
put('setup.e1.1', b + big(400, 545, 'draw your guess in each box', 26))
put('setup.e1.4', table(330) + grp(bowl(WATER) + grp(biscuit(), 0, 0, .62), 220, 320, 1.9) + big(220, 515, 'biscuit in warm water', 27) + el(590, 370, 140, 48, STEEL) + el(590, 364, 110, 34, '#e9edf4') + grp(CK, 590, 360, 1) + big(590, 515, 'cooked carrot', 27) + big(220, 250, 'count to 60', 30) + big(590, 265, 'cool enough to touch', 26))
def sheet(names, cols): return ''
b = rect(90, 60, 470, 490, WHITE, 6) + big(385, 105, 'squash', 25) + big(490, 105, 'tongue', 25)
for k, (t, n) in enumerate(F6): y = 150 + 68 * k; b += big(115, y + 10, n, 25, a='start') + rect(355, y - 24, 56, 50, CREAM, 4) + rect(462, y - 24, 56, 50, CREAM, 4)
put('setup.e1.5', b + big(675, 330, '?', 170, TEAL) + big(675, 420, 'Who could', 27) + big(675, 454, 'eat these?', 27))
put('setup.a2.1', table(0) + rect(110, 90, 580, 370, WHITE, 6) + dashed([(400, 92), (400, 458)], INK, 4) + big(255, 145, 'first food', 32) + big(545, 145, 'food now', 32) + grp(crayons(), 400, 525, .8), TABLE)
def frame(x, w=130): return rect(x, -10, w, 640, WOOD, 0) + rect(x + 22, 80, w - 44, 440, '#fff3cf', 3)
put('setup.p1.1', frame(180) + line([(202, 330), (288, 330)], 7) + big(330, 340, 'day 1', 29, a='start') + big(330, 90, 'day 45: where is the new line?', 29, a='start') + grp(book(), 420, 460, 1.1) + grp(pencil(), 610, 455, 1.1))
put('setup.p1.2', frame(130) + frame(540) + big(400, 190, '?', 150, TEAL) + big(400, 300, 'Compare', 28) + big(400, 335, 'the lines.', 28) + big(195, 560, 'me', 32) + big(605, 560, 'grown-up', 26))
def nb(t1, t2='', half=None):
    b = rect(50, 70, 640, 470, '#4f9c7a', 12) + rect(75, 90, 290, 430, WHITE, 3) + rect(375, 90, 290, 430, WHITE, 3) if half else rect(140, 50, 520, 510, '#4f9c7a', 12) + rect(170, 70, 470, 470, WHITE, 3)
    return b + (big(220, 140, half[0], 27) + big(520, 140, half[1], 27) if half else big(405, 125, t1, 32) + big(405, 165, t2, 27) + rect(205, 195, 400, 310, CREAM, 6)) + grp(pencil(), 755 if half else 715, 470 if half else 440, 1)
put('setup.p2.2', nb('Day 3', 'who did they see?'), TABLE)
put('setup.p2.3', nb('Day 4', 'a baby drinking milk'), TABLE)
put('setup.p2.4', big(400, 48, 'Day 5: what does each one eat?', 30) + nb('', '', ('the baby', 'the mother')), TABLE)
put('setup.p2.5', nb('Day 6', 'a father feeds his baby'), TABLE)
put('setup.p2.6', rect(60, 120, 400, 330, '#4f9c7a', 12) + rect(80, 138, 175, 294, WHITE, 3) + rect(265, 138, 175, 294, WHITE, 3) + big(167, 300, 'page 1', 28) + big(352, 300, 'page 2', 28) + circ(540, 215, 22, RED) + big(580, 225, 'drinks milk', 29, a='start') + circ(540, 345, 22, GREEN) + big(580, 355, 'other food', 29, a='start'), TABLE)
MATS = [('baby', 'baby', FAT), ('child', 'child', '#f29a38'), ('elder', 'elder', TEAL)]
def mats(y, h=230, body=''): return ''.join(rect(40 + 250 * k, y, 220, h, WHITE, 5) + grp(face(kd, 34), 90 + 250 * k, y + 62) + big(185 + 250 * k, y + 72, n, 28) for k, (kd, n, c) in enumerate(MATS)) + body
put('setup.g1.1', rect(300, 30, 200, 200, WHITE, 12) + big(400, 150, '?', 90, TEAL) + big(400, 205, 'food card', 25) + mats(290, 240) + line([(70, 420), (70, 470)], 6) + line([(570, 420), (570, 470)], 6) + line([(320, 420), (320, 470)], 6) + line([(342, 420), (342, 470)], 6) + big(200, 560, 'one line for each food', 25) + grp(pencil(), 660, 215, .9), '#efd9a8')
put('setup.g1.2', mats(90, 300) + ''.join(big(150 + 250 * k, 330, '?', 90, TEAL) for k in range(3)) + grp(paper(), 330, 490, .9) + grp(pencil(), 440, 490, .9) + big(400, 50, 'How many lines on each mat?', 30), '#efd9a8')
def pile(x, y): return ''.join(rect(x - 48, y - k * 7, 96, 64, '#2c8a80', 6) for k in range(6)) + circ(x, y - 4, 12, FAT)
MAT = poly([(60, 340), (740, 340), (790, 590), (10, 590)], '#e9a94c')
put('setup.g2.0', MAT + grp(bust('child', '#f29a38', 50, 'smile', [(-60, 150), (80, 145)]), 200, 220) + grp(bust('adult', '#d6568c', 56, 'smile', [(-85, 150), (70, 165)]), 600, 190) + pile(400, 440) + big(400, 535, '12 clue cards, face down', 26))
put('setup.g2.1', MAT + grp(bust('child', '#f29a38', 50, 'open', [(-60, 150), (95, -20)]), 200, 230) + grp(bust('adult', '#d6568c', 56, 'smile', [(-82, 120), (55, 120)]), 590, 190) + rect(465, 265, 185, 130, WHITE, 8) + big(557, 355, '?', 90, TEAL) + circ(508, 318, 13, SKIN) + circ(645, 318, 13, SKIN) + pile(390, 490) + big(300, 110, 'Who is it?', 32))
def three(y, f=None, q=0): return ''.join(grp(bowl(f, '#b07a1a' if f else None), x, y, 1.3) + big(x, y + 128, n, 29) + (big(x, y - 50, '?', 60, TEAL) if q else '') for x, n in ((150, 'baby'), (400, 'child'), (650, 'elder')))
put('setup.c1.0', table(250) + grp(pot(DAL), 400, 165, 1.7) + three(400))
put('setup.c1.1', table(150) + three(200, DAL, 1) + grp(fork(), 130, 470) + big(130, 575, 'fork', 25) + grp(tumbler(), 310, 480, .85) + big(310, 575, 'warm water', 25) + grp(bowl(WHITE), 490, 470, .9) + big(490, 575, 'curd', 25) + grp(bowl(DAL), 665, 470, .9) + big(665, 575, 'mashed dal', 25))
put('setup.c1.2', rect(60, 90, 680, 380, WHITE, 6) + ''.join(circ(x, 290, 85, CREAM) + big(x, 160, n, 30) for x, n in ((175, 'baby'), (400, 'child'), (625, 'elder'))) + grp(pencil(), 640, 520, .9), TABLE)
b = rect(-10, 500, 820, 110, '#dcc08a', 0) + rect(85, 190, 190, 250, '#c98a3c', 12) + rect(85, 425, 190, 30, WOOD, 4) + line([(98, 455), (98, 530)], 13) + line([(262, 455), (262, 530)], 13)
b += rect(132, 400, 42, 125, '#5d5a8c', 10) + rect(186, 400, 42, 125, '#5d5a8c', 10) + grp(bust('elder', '#2f9c8c', 48, 'flat'), 180, 250)
b += f'<ellipse class="o" cx="360" cy="130" rx="105" ry="65" fill="#fff"/>' + circ(262, 195, 11, WHITE) + big(360, 150, 'thirsty?', 30) + rect(560, 395, 190, 18, WOOD, 4) + line([(580, 413), (580, 530)], 11) + line([(730, 413), (730, 530)], 11) + grp(jug(), 650, 325, .95) + big(470, 480, 'far away', 27)
put('setup.c2.0', b)
put('setup.c2.1', rect(70, 60, 430, 470, WHITE, 6) + big(285, 120, 'my reminder', 34) + big(285, 340, '?', 130, '#d8cdb4') + grp(pencil(), 570, 170, 1) + grp(steel_tumbler(), 690, 180, 1) + grp(string(), 590, 390, 1) + grp(tape(), 710, 400, 1), TABLE)
# ================= flashcards
put('term.3', table(430) + grp(spoon(), 260, 340, 1.1) + grp(steel_tumbler(), 540, 335, 1.7) + big(260, 500, 'teaspoon', 30) + big(540, 500, 'tumbler', 30))
put('term.6', table(330) + grp(bowl() + el(0, 5, 24, 7, '#f2c52e'), 400, 300, 2.3) + big(400, 530, 'thick, yellow, and only a little', 29))
put('term.7', path('M285,90 L515,90 L490,490 L310,490Z', '#eef4f8') + path('M291,180 L509,180 L490,490 L310,490Z', WHITE) + ''.join(bead(x, y, '#ffe6a8') + bead(x + 42, y, '#ffe6a8') for x, y in ((340, 260), (420, 340), (345, 420))) + big(600, 300, 'lactose', 30, a='start') + line([(595, 292), (490, 335)], 3) + big(400, 560, 'the sugar in milk (made very big)', 27))
put('term.8', table(300) + el(400, 380, 290, 95, STEEL) + el(400, 365, 225, 62, '#dba04e') + ''.join(f'<ellipse cx="400" cy="365" rx="{r}" ry="{r*.27}" fill="none" stroke="#b8772a" stroke-width="3"/>' for r in (80, 130, 180)) + path('M330,352 C350,322 430,318 462,348 C520,372 440,392 400,384 C350,396 300,374 330,352Z', '#ffe25e') + big(400, 530, 'ghee melting on a hot dosa', 29))
put('term.10', el(400, 300, 350, 190, STEEL) + el(400, 292, 300, 150, '#e9edf4') + grp(bowl(DAL), 230, 250, 1) + big(230, 350, 'dal', 27) + grp(bowl(WHITE), 560, 250, 1) + big(560, 350, 'curd', 27) + grp(egg(), 395, 200, .8) + big(395, 270, 'egg', 27) + ''.join(poly([(345 + k * 48, 340), (385 + k * 48, 332), (388 + k * 48, 368), (348 + k * 48, 376)], '#fffbe8') for k in (0, 1)) + big(395, 412, 'paneer', 27) + big(400, 555, 'foods with a lot of protein', 29))
def pigeon(s=1): return grp(path('M-130,10 L-195,0 L-190,35 L-110,45Z', '#5f6b80') + el(-40, 20, 105, 55, '#8794aa', -8) + path('M-110,0 C-60,-20 20,0 10,40 C-40,60 -100,50 -110,0Z', '#a9b4c6') + thin(-95, 22, -10, 40, INK, 6) + thin(-90, 5, 0, 22, INK, 6) + path('M25,10 C20,-50 40,-90 75,-90 C110,-90 112,-50 95,-35 C85,0 80,50 40,50Z', '#5f8f8a') + circ(80, -75, 32, '#7c8aa2') + circ(88, -80, 8, '#f08a2c') + dot(88, -80, 4) + poly([(108, -82), (140, -68), (108, -62)], INK) + line([(-45, 72), (-45, 105)], 6) + line([(-10, 70), (-10, 105)], 6), 0, 0, s)
put('term.17', rect(-10, 430, 820, 180, '#c9b38f', 0) + grp(pigeon(1.15), 300, 305) + el(585, 370, 82, 62, '#8d8577') + ''.join(thin(530 + k * 15, 350 + (k * 17 % 50), 538 + k * 15, 362 + (k * 17 % 50), '#e8d488', 5) for k in range(8)) + circ(545, 290, 36, '#8d8577') + poly([(518, 272), (455, 232), (512, 300)], '#4a4038') + dot(545, 284, 6) + big(260, 500, 'father or mother pigeon', 27) + big(620, 500, 'chick', 27) + big(400, 560, 'the chick reaches up for crop milk', 26))
put('term.19', table(400) + rect(110, 200, 150, 200, '#3f7fc4', 10) + rect(104, 185, 162, 28, '#dfe5ee', 6) + rect(125, 260, 120, 70, WHITE, 6) + big(185, 292, 'baby', 24) + big(185, 318, 'formula', 24) + path('M350,230 L450,230 L458,400 L342,400Z', '#eef7fd') + rect(346, 205, 108, 28, '#4aa3df', 5) + path('M378,205 Q400,140 422,205Z', '#f3d2b0') + path('M540,260 L680,260 L705,400 L515,400Z', STEEL) + el(610, 258, 70, 15, '#aeb7c6') + path('M548,250 Q610,160 672,250', w=10) + line([(700, 340), (745, 285)], 16) + big(185, 470, 'milk powder') + big(400, 470, 'clean bottle') + big(620, 470, 'boiled water'))
put('term.25', table(330) + grp(bowl('#8a5a44'), 400, 290, 2.6) + grp(spoon(), 530, 205, 1.2, 35) + big(400, 530, 'ragi porridge, soft and thick', 29))
put('term.26', table(330) + grp(bowl(RICE, '#d8cfae'), 400, 290, 2.6) + grp(spoon(), 530, 205, 1.2, 35) + ''.join(el(315 + k * 26, 296 + (k * 11 % 20) - 10, 9, 4, WHITE, k * 30) for k in range(8)) + big(400, 530, 'kanji: soft rice in a lot of water', 29))
put('term.27', table(200) + el(400, 360, 290, 135, STEEL) + el(400, 350, 235, 100, '#e9edf4') + path('M215,370 C235,265 330,235 400,235 C480,235 570,270 588,370 C520,420 280,420 215,370Z', DAL) + ''.join(el(260 + (k * 67 % 290), 300 + (k * 37 % 90), 10, 5, RICE, k * 40) for k in range(22)) + path('M360,262 C385,240 430,245 440,268 C425,290 375,288 360,262Z', '#ffec8a') + big(400, 555, 'khichdi with ghee on top', 29))
# ================= spotted, story, worksheets
put('spot.2', rect(260, -10, 130, 640, WOOD, 0) + rect(390, -10, 420, 640, '#b98d5c', 0) + ''.join(line([(275, y), (375, y)], 6) + big(235, y + 10, n, 27, a='end') for y, n in ((120, 'June 2026'), (225, 'June 2025'), (335, 'June 2024'), (455, 'June 2023'))) + big(600, 300, 'a door frame', 30))
put('spot.6', table(430) + rect(180, 385, 300, 45, '#5b6577', 8) + ''.join(path(f'M{x},385 q-9,-16 0,-30 q9,14 0,30Z', '#4aa3df', w=2) for x in range(260, 410, 30)) + grp(pot(RICE), 330, 255, 1.6) + ''.join(path(f'M{x},185 q-14,-25 0,-48 q14,-22 0,-45', w=5, col='#b9c2cf') for x in (290, 335, 380)) + grp(tumbler('#eaf3ee'), 630, 365, 1.1) + big(330, 490, 'kanji for someone with fever', 27) + big(630, 530, 'tender coconut water', 26))
b = '<rect width="800" height="600" fill="#f0dfbd"/>' + rect(-10, 360, 820, 250, '#b8452f', 0)
b += path('M60,300 C60,430 235,430 235,300 L235,250 L60,250Z', '#d3a260') + grp(face('baby', 46), 148, 205) + path('M105,262 C110,240 186,240 192,262 L192,300 L105,300Z', FAT) + ''.join(thin(75 + k * 24, 305, 82 + k * 22, 385, '#8a6230', 4) for k in range(7)) + rect(55, 285, 185, 24, '#c08d48', 8)
b += path('M300,470 C295,300 330,255 400,255 C470,255 505,300 500,470Z', '#cfe0f2') + grp(face('child', 50, 'flat'), 400, 205) + path('M330,300 Q400,350 470,300', w=4)
b += rect(590, 420, 150, 22, WOOD, 4) + line([(605, 442), (600, 490)], 11) + line([(725, 442), (730, 490)], 11) + grp(bust('elder', '#2f7f8c', 48), 665, 262) + path('M612,400 L718,400 L735,485 L596,485Z', '#2f7f8c')
b += ''.join(grp(bowl(RICE, '#d8cfae'), x, 515, .95) for x in (148, 400, 665))
put('story.0', b)
def row(items, lab=0):
    b = ''; n = len(items); dx = 800 / n
    for k, (t, nm) in enumerate(items): x = dx * k + dx / 2; b += grp(t, x, 220, .85 if n > 4 else 1.15) + big(x, 330, nm, 23 if n > 4 else 27) + rect(x - 45, 370, 90, 90, WHITE, 6)
    return b
put('ws.ws-core.9', row(F6))
put('ws.ws-challenge.10', row([(bowl('#f2c52e'), 'colostrum'), (path('M-30,-50 L30,-50 L34,55 L-34,55Z', WHITE), "mother's milk"), (bowl(RICE, '#d8cfae'), 'kanji'), (bowl(DAL, '#b07a1a'), 'khichdi')]))

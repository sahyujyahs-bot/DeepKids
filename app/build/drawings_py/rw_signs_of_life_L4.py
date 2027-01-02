"""The pictures of sci.what-is-life.signs-of-life.L4: the cards, the steps, the flashcards, the story.
python3 app/build/drawings_py/rw_signs_of_life_L4.py <out dir>   writes <key>.svg; render with render_svg.js and add with add_drawing.py.
Everywhere: dark red dot = beetroot colour, blue dot = potassium, purple thread = instructions."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed, sun, drop
from people_scene import person as figure
from l5_two_strands import big
O = sys.argv[1]
CREAM, WHITE, SKIN, HAIR, RED, GRN, BLU, YEL, ORG, PUR, GREY, STEEL, WOOD, BEET, PINK, WATER, DGRN, WAX, SOIL = '#fff6e0', '#ffffff', '#c98a5b', '#2b1d18', '#d23c2a', '#4fa84a', '#3b82c4', '#f6c744', '#f28c28', '#7c5cc0', '#b9bfcb', '#d5dae3', '#d9a566', '#8e1f4f', '#f4c3d0', '#bfe3f5', '#2f7a3a', '#fbeec2', '#a9794a'
def save(key, *b, bg=None): open(f'{O}/{key}.svg', 'w').write(wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + ''.join(b)))
def t(x, y, s, z=26, c=INK, a='middle'): return big(x, y, s, z, c, a)
def tt(x, y, rows, z=26, c=INK, a='middle', gap=1.2): return ''.join(t(x, y + k * z * gap, s, z, c, a) for k, s in enumerate(rows))
def head(s): return t(400, 48, s, 33 if len(s) < 42 else 28)
def ar(x1, y1, x2, y2, c=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{c}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def lead(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 6)
def no(x, y, r=14, w=7): return line([(x - r, y - r), (x + r, y + r)], w, f'stroke="{RED}"') + line([(x - r, y + r), (x + r, y - r)], w, f'stroke="{RED}"')
def yes(x, y, c=GRN): return line([(x - 14, y), (x - 3, y + 12), (x + 17, y - 14)], 7, f'stroke="{c}"')
def half(x, y, r=14): return circ(x, y, r, WHITE) + path(f'M{x},{y - r} A{r},{r} 0 0 0 {x},{y + r} Z', ORG)
def box(x, y, w, h, f=WHITE, r=14): return rect(x, y, w, h, f, r)
def tag(x, y, s, z=25, f=WHITE, w=None):
    w = w or len(s) * z * .56 + 26
    return rect(x - w / 2, y - z * .95, w, z * 1.5, f, 10) + t(x, y + z * .17, s, z)
def q(x, y, z=60, c=RED): return t(x, y, '?', z, c)
# ---- things; each is drawn around (0, 0) and placed with g(body, x, y, scale)
def flame(s=1): return g(path('M0,-62 C26,-26 30,-4 20,14 A24,24 0 0 1 -20,14 C-30,-4 -18,-22 0,-62Z', ORG) + path('M0,-26 C12,-8 12,4 8,12 A10,10 0 0 1 -8,12 C-12,4 -8,-10 0,-26Z', YEL, 2), 0, 0, s)
def candle(h=130, lit=True):   # the top of the wax is at y = 0
    return rect(-30, 0, 60, h, WAX, 6) + line([(0, 0), (0, -16)], 5) + (g(flame(), 0, -34, .95) if lit else '')
def cube(s=46, c='#eaf3fa'):
    k = s * .42
    return poly([(-s / 2, -s / 2), (s / 2, -s / 2), (s / 2, s / 2), (-s / 2, s / 2)], c) + poly([(-s / 2, -s / 2), (-s / 2 + k, -s / 2 - k), (s / 2 + k, -s / 2 - k), (s / 2, -s / 2)], WHITE) + poly([(s / 2, -s / 2), (s / 2 + k, -s / 2 - k), (s / 2 + k, s / 2 - k), (s / 2, s / 2)], '#c6d7e6')
def seed(s=1, root=0):
    b = path(f'M26,8 q{root * .4},{root * .2} {root * .5},{root}', w=15, col=INK) + path(f'M26,8 q{root * .4},{root * .2} {root * .5},{root}', w=8, col=WHITE) if root else ''
    return g(b + el(0, 0, 36, 27, '#7fa63a') + el(12, -9, 11, 4, WHITE, 15).replace('class="o"', 'stroke="#1f2440" stroke-width="2"'), 0, 0, s)
def leafp(x, y, r=0, s=1, c=GRN): return g(path('M0,0 C18,-34 62,-36 84,-10 C62,14 22,18 0,0Z', c) + line([(6, -2), (66, -9)], 2.5), x, y, s, r)
def plant(s=1): return g(line([(0, 0), (0, -120)], 8, f'stroke="{DGRN}"') + leafp(0, -110, -25) + g(leafp(0, 0, -25), 0, -110, 1).replace('translate(0 -110) rotate(0) scale(1)', 'translate(0 -110) scale(-1 1)') + leafp(0, -60, -10, .8) + g(leafp(0, 0, -10, .8), 0, -60, 1).replace('translate(0 -60) rotate(0) scale(1)', 'translate(0 -60) scale(-1 1)') + ''.join(line([(0, 0), (d, 26), (d * 1.6, 56)], 5, 'stroke="#c9a26a"') for d in (-22, 0, 22)), 0, 0, s)
def virus(s=1, open_=False, c='#e8a9c0'):
    b = ''.join(line([(40 * math.cos(a), 40 * math.sin(a)), (56 * math.cos(a), 56 * math.sin(a))], 4) + circ(round(60 * math.cos(a), 1), round(60 * math.sin(a), 1), 6, c) for a in [k * math.pi / 5 for k in range(10)])
    b += circ(0, 0, 42, c) + (circ(0, 0, 29, CREAM) if open_ else '')
    return g(b + path('M-16,-8 q8,-14 16,0 t16,0 M-16,8 q8,-14 16,0 t16,0', w=5, col=PUR), 0, 0, s)
def bact(c='#9ccc7a', s=1): return g(path('M-62,4 q-18,-20 -34,0 t-34,0', w=5) + rect(-62, -30, 124, 60, c, 30) + path('M-30,-4 q10,-14 20,0 t20,0 t20,0', w=5, col=PUR), 0, 0, s)
def mule(s=1, c='#8a6a50'):
    b = ''.join(line([(x, 30), (x, 100)], 15) + line([(x, 30), (x, 96)], 8, f'stroke="{c}"') for x in (-62, -42, 42, 62))
    b += path('M-84,-10 q-26,30 -16,62', w=7) + el(0, 6, 88, 40, c) + poly([(58, -6), (96, -84), (126, -64), (88, 26)], c)
    b += el(132, -62, 38, 20, c, 28) + el(152, -48, 14, 13, '#d8c3ae', 28) + el(98, -108, 9, 32, c, -12) + el(116, -108, 9, 32, c, 10)
    return g(b + line([(64, -16), (96, -84)], 9) + dot(126, -70, 5), 0, 0, s)
def crow(s=1):
    b = line([(-6, 26), (-8, 56)], 5) + line([(10, 26), (10, 56)], 5) + poly([(-44, 0), (-98, 20), (-88, -2)], '#3a4058') + el(0, 4, 56, 30, '#3a4058', -8) + circ(48, -24, 22, '#565d78')
    return g(b + poly([(66, -30), (100, -20), (66, -14)], '#23283c') + dot(54, -28, 5, WHITE), 0, 0, s)
def bee(s=1):
    b = el(-6, -34, 30, 15, '#e6f3fa', -30) + el(18, -36, 26, 13, '#e6f3fa', 20) + el(0, 0, 52, 27, YEL)
    b += line([(-22, -23), (-22, 23)], 9) + line([(2, -26), (2, 26)], 9) + line([(24, -22), (24, 22)], 9)
    return g(b + circ(58, -2, 18, '#4a3520') + line([(66, -16), (80, -34)], 4) + poly([(-52, -5), (-68, 0), (-52, 5)], INK), 0, 0, s)
def vac(s=1): return g(el(0, 14, 78, 30, '#8f98ab') + el(0, 0, 78, 30, GREY) + el(0, -4, 26, 9, '#70788c') + dot(54, 2, 6, GRN), 0, 0, s)
def face(x, y, r=40, shut=False, girl=False, smile=True):
    b = (path(f'M{x - r - 7},{y + r * 1.1} Q{x - r * 1.35},{y - r * 1.3} {x},{y - r - 9} Q{x + r * 1.35},{y - r * 1.3} {x + r + 7},{y + r * 1.1} Z', HAIR) if girl else '') + circ(x, y, r, SKIN)
    b += path(f'M{x - r},{y - 4} Q{x - r},{y - r - 10} {x},{y - r - 8} Q{x + r},{y - r - 10} {x + r},{y - 4} Q{x + r * .5},{y - r * .6} {x},{y - r * .55} Q{x - r * .5},{y - r * .6} {x - r},{y - 4}Z', HAIR)
    for dx in (-.36, .36): b += path(f'M{x + dx * r - 7},{y + 4} q7,7 14,0', w=3) if shut else dot(x + dx * r, y + 4, 4.5)
    return b + path(f'M{x - r * .3},{y + r * .42} q{r * .3},{r * .25 if smile else 0} {r * .6},0', w=3.5)
def child(c=GRN, girl=False, shut=False, arms='down', s=1):   # the top of the head is near -150, the feet at 150
    b = line([(-18, 70), (-20, 142)], 26) + line([(18, 70), (20, 142)], 26) + line([(-18, 70), (-20, 138)], 18, 'stroke="#44608e"') + line([(18, 70), (20, 138)], 18, 'stroke="#44608e"')
    b += rect(-42, -56, 84, 134, c, 24)
    A = {'down': [[(-40, -34), (-62, 40)], [(40, -34), (62, 40)]], 'up': [[(-40, -34), (-62, 40)], [(40, -34), (84, -74)]], 'hold': [[(-40, -34), (-70, 10), (-14, 20)], [(40, -34), (70, 10), (14, 20)]], 'arm': [[(-40, -34), (-62, 30), (-20, 34)], [(40, -34), (58, 44)]]}[arms]
    for p in A: b += line(p, 24) + line(p, 16, f'stroke="{c}"') + circ(*p[-1], 11, SKIN)
    return g(b + face(0, -100, 42, shut, girl), 0, 0, s)
def dthermo(s=1, n='', rot=0): return g(path('M-70,-7 L-26,-14 L60,-14 Q72,-14 72,0 Q72,14 60,14 L-26,14 L-70,7 Z', WHITE) + rect(-16, -10, 54, 20, '#cfe3c8', 4) + (t(11, 7, n, 18) if n else '') + rect(-84, -6, 16, 12, GREY, 5), 0, 0, s, rot)
def tumbler(fill=.8, c=WATER, w=90, h=120, f=STEEL, sock=False):   # open front so the water shows
    b = poly([(-w / 2, 0), (w / 2, 0), (w / 2 - 10, h), (-w / 2 + 10, h)], f)
    return b + (poly([(-w / 2 - 6, 14), (w / 2 + 6, 14), (w / 2 - 2, h + 6), (-w / 2 + 2, h + 6)], ORG) + line([(-w / 2 - 3, 44), (w / 2 + 3, 44)], 7, f'stroke="{RED}"') + line([(-w / 2, 74), (w / 2, 74)], 7, f'stroke="{RED}"') if sock else '') + el(0, 0, w / 2, 9, c)
def cup(c=WATER, s=1, cubes=0, steam=False):   # seen from the front and a little from above
    b = path('M56,20 q44,0 34,34 q-10,26 -48,22', w=9) + path('M-60,0 L-46,76 Q0,96 46,76 L60,0 Z', WHITE) + el(0, 0, 60, 20, WHITE) + el(0, 4, 50, 14, c)
    b += ''.join(rect(-26 + 30 * k, -4, 20, 14, BEET, 3) for k in range(cubes)) + (''.join(path(f'M{x},-26 q-12,-14 0,-28 t0,-28', w=4, col='#9aa3b5') for x in (-20, 14)) if steam else '')
    return g(b, 0, 0, s)
def beet(s=1): return g(line([(0, -44), (-16, -92)], 7, f'stroke="{BEET}"') + line([(0, -44), (14, -96)], 7, f'stroke="{BEET}"') + leafp(-16, -88, -80, .8) + leafp(12, -90, -50, .8) + path('M0,-50 C60,-52 64,10 30,36 Q10,52 0,78 Q-10,52 -30,36 C-64,10 -60,-52 0,-50Z', '#9c2a5c'), 0, 0, s)
def knife(s=1): return g(poly([(-20, -10), (86, -10), (100, 4), (-20, 14)], STEEL) + rect(-86, -11, 68, 24, '#6b4630', 8), 0, 0, s)
def spoon(s=1): return g(rect(-4, -4, 100, 9, STEEL, 4) + el(-24, 0, 28, 17, STEEL), 0, 0, s)
def sieve(s=1): return g(path('M-56,0 A56,50 0 0 0 56,0 Z', STEEL) + ''.join(dot(x, y, 3) for x, y in ((-30, 14), (-10, 14), (10, 14), (30, 14), (-20, 28), (0, 30), (20, 28))) + line([(56, 0), (120, -10)], 10), 0, 0, s)
def kettle(s=1): return g(path('M-44,50 L-36,-36 L36,-36 L44,50 Z', STEEL) + path('M36,-26 q44,10 20,62', w=10) + poly([(-38, -20), (-70, -34), (-42, 4)], STEEL) + circ(0, -44, 8, INK) + rect(-50, 50, 100, 12, '#70788c', 4), 0, 0, s)
def jug(s=1, c=WATER): return g(path('M-36,-46 L-46,50 L46,50 L36,-46 Z', '#eef6fa') + poly([(-40, 0), (40, 0), (45, 48), (-45, 48)], c) + path('M38,-30 q40,20 6,58', w=8), 0, 0, s)
def clock(x, y, r=40, m=0):
    a = math.radians(m * 6 - 90); return circ(x, y, r, WHITE) + ''.join(dot(x + (r - 9) * math.cos(k * math.pi / 6), y + (r - 9) * math.sin(k * math.pi / 6), 2.5) for k in range(12)) + line([(x, y), (x, y - r * .45)], 5) + line([(x, y), (x + r * .72 * math.cos(a), y + r * .72 * math.sin(a))], 4, f'stroke="{RED}"')
def paper(w=110, h=140, n=4): return rect(-w / 2, -h / 2, w, h, WHITE, 5) + ''.join(line([(-w / 2 + 14, -h / 2 + 30 + k * 26), (w / 2 - 14, -h / 2 + 30 + k * 26)], 3, 'stroke="#aab3c4"') for k in range(n))
def pencil(s=1, rot=0, c=YEL): return g(rect(-60, -8, 104, 16, c, 3) + poly([(44, -8), (70, 0), (44, 8)], '#f1d3a5') + poly([(61, -3), (70, 0), (61, 3)], INK) + rect(-72, -8, 14, 16, '#f0a0a8', 3), 0, 0, s, rot)
def fridge(s=1): return g(rect(-62, -130, 124, 260, '#e6eef5', 12) + line([(-62, -40), (62, -40)], 4) + line([(42, -100), (42, -62)], 8) + line([(42, -18), (42, 40)], 8), 0, 0, s)
def iron(s=1): return g(path('M-80,40 L84,40 Q74,-14 10,-16 L-64,-16 Z', '#7fb3dc') + path('M-58,-16 Q-50,-60 20,-50 L44,-12', w=13) + rect(-82, 40, 168, 12, STEEL, 4) + dot(-30, 12, 8, RED), 0, 0, s)
def geyser(s=1): return g(rect(-48, -84, 96, 150, WHITE, 24) + circ(0, 24, 17, '#e6eef5') + line([(0, 24), (9, 14)], 4) + dot(0, -20, 7, RED) + line([(-20, 66), (-20, 92)], 8) + line([(20, 66), (20, 92)], 8), 0, 0, s)
def acu(s=1): return g(rect(-90, -34, 180, 66, WHITE, 12) + line([(-74, 14), (74, 14)], 5) + ''.join(path(f'M{x},44 q-8,12 0,22 t0,20', w=4, col=BLU) for x in (-44, 0, 44)), 0, 0, s)
def plate(s=1, n=0, root=0, tissue=True):
    b = el(0, 0, 130, 46, WHITE) + (el(0, -2, 100, 32, '#e7eef6') if tissue else el(0, 0, 92, 28, '#f3f3f3'))
    P = [(-66, -6), (-40, -16), (-40, 8), (-12, -18), (-12, 2), (16, -14), (16, 10), (44, -14), (44, 6), (70, -4)]
    return g(b + ''.join(g(seed(1, 50 if k < root else 0), x, y, .3) for k, (x, y) in enumerate(P[:n])), 0, 0, s)
def packet(c, lab='', s=1): return g(poly([(-42, -58), (42, -58), (48, 60), (-48, 60)], c) + rect(-34, -14, 68, 40, WHITE, 5) + t(0, 15, lab, 24), 0, 0, s)
def jar(s=1, n=6, lab=''): return g(rect(-46, -50, 92, 112, '#eaf5fb', 14) + rect(-50, -70, 100, 24, RED, 6) + ''.join(g(seed(), x, y, .34) for x, y in [(-26, 46), (0, 48), (26, 46), (-14, 30), (14, 30), (0, 14)][:n]) + (rect(-34, -36, 68, 36, WHITE, 5) + t(0, -10, lab, 24) if lab else ''), 0, 0, s)
def potato(s=1, sprout=True, eye=True):
    return g((path('M-20,-34 q-14,-26 2,-54', w=16) + path('M-20,-34 q-14,-26 2,-52', w=9, col='#f4f0cf') if sprout else '') + el(0, 0, 72, 42, '#c79a5e', -6) + (dot(-20, -28, 7, '#7a5426') if eye else '') + ''.join(dot(x, y, 3, '#9a7138') for x, y in ((20, -10), (36, 10), (-36, 8), (0, 16))), 0, 0, s)
def potcut(s=1, eye=True):   # a cut piece: brown skin behind, the pale cut side in front
    return g(path('M-64,16 C-72,-40 -24,-62 20,-52 C62,-44 74,-10 66,16Z', '#c79a5e') + (el(-16, -36, 9, 6, '#7a5426') if eye else '') + dot(26, -30, 3, '#9a7138') + dot(44, -12, 3, '#9a7138') + path('M-64,16 C-50,-4 48,-4 66,16 C56,40 -50,42 -64,16Z', '#f7eccb'), 0, 0, s)
def stem(s=1, roots=False):
    b = line([(0, 90), (0, -90)], 11, f'stroke="{DGRN}"') + leafp(0, -84, -40, 1) + g(leafp(0, 0, -20), 0, 0, 1).replace('translate(0 0) rotate(0) scale(1)', 'translate(0 -34) scale(-1 1)') + leafp(0, 10, -15, .9) + circ(0, 56, 10, '#6fae58')
    return g(b + (''.join(line([(0, 58), (d, 82), (d * 1.3, 108)], 5, 'stroke="#f6f1dd"') for d in (-24, -8, 10, 26)) if roots else ''), 0, 0, s)
def glass(w=120, h=150, lev=.6): return rect(-w / 2 + 3, h * (1 - lev), w - 6, h * lev, WATER, 6).replace('class="o"', '') + path(f'M{-w / 2},0 L{-w / 2 + 6},{h} L{w / 2 - 6},{h} L{w / 2},0', w=5)
def dabba(s=1): return g(rect(-120, 0, 240, 80, STEEL, 12) + el(0, 4, 116, 26, '#e7eef6'), 0, 0, s)
def lens(s=1): return g(line([(30, 30), (76, 76)], 15) + circ(0, 0, 44, '#e3f2fa'), 0, 0, s)
def bcell(x, y, w=230, h=200, ok=True, bag=True, s=1, seedn=3):   # one beetroot cell: outer skin, jelly, bag of red
    R = random.Random(seedn); b = rect(-w / 2, -h / 2, w, h, '#fbe3c8', 40, 'style="stroke:#e08a1e;stroke-width:9"' + ('' if ok else ' stroke-dasharray="46 20"'))
    b += el(0, 0, w * .33, h * .32, '#f0a9bf').replace('/>', f' style="stroke:{PUR};stroke-width:7"' + ('' if ok else ' stroke-dasharray="36 18"') + '/>')
    for _ in range(26 if ok else 10):
        a, r = R.uniform(0, 6.28), math.sqrt(R.random()); b += dot(round(r * w * .27 * math.cos(a), 1), round(r * h * .25 * math.sin(a), 1), 6, BEET)
    return g(b, x, y, s)
def table(x, y, cols, rows, widths, rh=46, z=24, hc=YEL):
    b, X = '', x
    for c, w in zip(cols, widths): b += rect(X, y, w, rh, hc, 2) + t(X + w / 2, y + rh * .66, c, z); X += w
    for i, r in enumerate(rows):
        X = x
        for j, w in enumerate(widths):
            yy = y + (i + 1) * rh; b += rect(X, yy, w, rh, WHITE, 2); v = r[j] if j < len(r) else ''
            b += {'Y': yes(X + w / 2, yy + rh / 2), 'N': no(X + w / 2, yy + rh / 2, 11), 'H': half(X + w / 2, yy + rh / 2)}.get(v) or t(X + (14 if j == 0 else w / 2), yy + rh * .66, v, z, INK, 'start' if j == 0 else 'middle'); X += w
    return b
desk = f'<rect class="o" x="-10" y="470" width="820" height="160" fill="{WOOD}"/>'
food = el(0, 0, 90, 26, STEEL) + path('M-60,-4 Q-34,-54 -4,-6 Z', WHITE) + path('M0,-4 Q34,-40 62,-4 Z', YEL)
SIGNS = [('feeds', 'plate'), ('breathes', 'air'), ('grows', 'grow'), ('moves', 'move'), ('senses', 'eye'), ('gets rid of waste', 'waste'), ('has young', 'young')]
def sign(k):
    return {'plate': g(food, 0, 14, .7), 'air': face(-14, 4, 30) + ar(66, 20, 26, 20, BLU), 'grow': g(plant(.3), -46, 26) + g(plant(.52), 26, 26), 'move': g(crow(.58), 16, 0) + ''.join(line([(-78, d), (-54, d)], 4) for d in (-16, 2)), 'eye': path('M-46,4 Q0,-44 46,4 Q0,46 -46,4Z', WHITE) + circ(0, 4, 17, '#7a5426') + dot(0, 4, 8),
            'waste': g(crow(.62), -6, -18) + el(-44, 34, 10, 6, WHITE) + ar(-46, 6, -46, 24, INK, 4), 'young': g(crow(.5), -30, -12) + g(crow(.26), 26, 26) + g(crow(.26), 58, 26)}[k]
def signs(title):
    b = head(title)
    for i, (n, k) in enumerate(SIGNS):
        x, y = (110 + (i % 4) * 193, 90) if i < 4 else (207 + (i - 4) * 193, 335)
        b += box(x - 88, y, 176, 214) + g(sign(k), x, y + 90, 1) + (t(x, y + 192, n, 26) if len(n) < 12 else tt(x, y + 172, ['gets rid', 'of waste'], 25, gap=1.1))
    return b
# ================= opening
save('hook', box(30, 80, 350, 480), box(420, 80, 350, 480), head('Which one is alive?'), g(candle(150), 205, 220), tt(205, 420, ['uses up wax, needs air,', 'gets bigger and smaller,', 'lights other candles'], 27), g(jar(1.7), 595, 260), tt(595, 440, ['hasn\'t moved, eaten', 'or grown for months'], 27))
save('intro.0', *[box(20 + 258 * k, 90, 244, 400) for k in range(3)], head('They all move, and they can all get bigger'),
     path('M40,180 Q90,200 110,270 T230,420 L120,430 Q70,330 34,300 Z', BLU), path('M66,230 q40,30 60,80', w=4, col=WHITE), t(142, 465, 'a river', 29),
     ''.join(g(line([(0, 40), (0, 100)], 14, f'stroke="{SOIL}"') + flame(1.5), x, y, 1) for x, y in ((345, 290), (400, 260), (455, 300))), t(400, 465, 'a forest fire', 29), g(crow(1.05), 655, 290), t(658, 465, 'a crow', 29), *[q(142 + 258 * k, 556, 56) for k in range(3)])
save('summary', rect(210, 90, 380, 430, WHITE, 12), ''.join(circ(232, 130 + k * 50, 8, CREAM) for k in range(8)), tt(410, 210, ['Alive', 'means...'], 52), q(410, 410, 120),
     g(candle(110), 100, 180), g(cube(70), 92, 460), g(mule(.72), 670, 160), g(jar(.95), 690, 400), g(virus(.8), 400, 560, .55))
# ================= cards
save('expl.0.0', signs('The seven signs of life'))
def rule(x, y, rows, w=250): return rect(x - w / 2, y, w, 130, WHITE, 8) + t(x, y + 34, 'Alive if...', 24, PUR) + tt(x, y + 76, rows, 29)
save('expl.0.1', head('A hard case breaks the rule, so we mend it'), rule(160, 90, ['it moves']), ar(295, 155, 345, 155), box(360, 80, 240, 170), path('M380,110 Q430,130 450,170 T580,235 L470,240 Q410,190 372,180 Z', BLU), no(570, 110, 18), tt(700, 140, ['a river moves,', 'not alive'], 25, RED),
     ar(160, 240, 160, 320, INK), t(184, 292, 'mend it', 27, DGRN, 'start'), rule(160, 340, ['it moves', 'by itself']), ar(295, 405, 345, 405), box(360, 330, 240, 170), g(vac(1.15), 480, 410), q(700, 440, 90), t(480, 545, 'a robot moves by itself', 27))
def flamebig(title):
    return head(title) + g(rect(-60, 0, 120, 170, WAX, 8) + el(0, 2, 52, 13, '#f6dc8e') + line([(0, 4), (0, -30)], 9) + g(flame(), 0, -72, 2.4), 400, 400) + ar(210, 440, 325, 408, '#c98a1e') + tt(122, 430, ['wax melts,', 'climbs the wick', 'and turns to gas'], 25) \
        + ar(200, 290, 330, 320, BLU) + ar(600, 290, 470, 320, BLU) + tt(105, 260, ['oxygen', 'from the air'], 26, BLU) + tt(695, 260, ['oxygen', 'from the air'], 26, BLU) + ar(360, 180, 320, 120, RED) + ar(440, 180, 466, 124, RED) + t(225, 125, 'heat and light', 27, RED) + tt(634, 104, ['carbon dioxide', 'and water, as gases'], 25)
save('expl.1.0', flamebig('What goes into a flame, and what comes out'))
DNA = path('M0,0 q14,-22 28,0 t28,0 t28,0', w=7, col=PUR)
def cat(s, c='#d98b45'): return g(el(0, 20, 62, 36, c) + path('M-56,20 q-44,-10 -36,-58', w=12) + circ(58, -18, 32, c) + poly([(36, -40), (38, -70), (58, -48)], c) + poly([(62, -48), (82, -70), (84, -36)], c) + dot(50, -20, 4) + dot(70, -20, 4) + ''.join(line([(x, 46), (x, 78)], 9) for x in (-38, -16, 20, 40)), 0, 0, s)
save('expl.1.1', head('What gets passed on?'), box(40, 80, 720, 235), g(candle(110), 170, 190), ar(270, 170, 510, 170, RED), t(390, 145, 'only heat', 30, RED), g(candle(110), 610, 190), box(40, 335, 720, 235), g(cat(1.2), 170, 440), ar(280, 470, 510, 470, PUR), t(465, 388, 'instructions for a cat', 27, PUR), g(DNA, 380, 438), g(cat(.7), 610, 470))
def crystal(x, y, n, s=34):
    return ''.join(rect(x + i * s, y + j * s, s, s, '#eaf3fa', 2) for i in range(n) for j in range(n))
def salt():
    R = random.Random(5); P = []
    while len(P) < 24:
        p = (R.randint(70, 700), R.randint(120, 500))
        if not (270 < p[0] < 540 and 200 < p[1] < 470) and all(math.dist(p, k) > 62 for k in P): P.append(p)
    return rect(30, 80, 740, 460, WATER, 20) + ''.join(rect(x, y, 26, 26, WHITE, 2) for x, y in P) + crystal(315, 240, 5) + rect(485, 308, 34, 34, YEL, 2) + rect(485, 342, 34, 34, YEL, 2) + rect(349, 206, 34, 34, YEL, 2) + ar(590, 250, 532, 312, RED) + ar(390, 130, 370, 192, RED)
save('expl.2.0', salt(), head('How a grain of salt gets bigger'), rect(322, 420, 156, 40, WHITE, 8), t(400, 448, 'salt grain', 26), t(400, 575, 'white: salt in the water, yellow: just settled', 27))
def bits(x, y, n=14, sd=1):
    R = random.Random(sd); return ''.join(circ(round(x + R.uniform(-52, 52)), round(y + R.uniform(-44, 44)), 9, R.choice([WHITE, YEL, '#f3b27a', '#cfe3c8'])) for _ in range(n))
def rice(title): return head(title) + g(food, 140, 320, 1.25) + t(140, 400, 'rice and dal', 27) + ar(262, 310, 330, 310) + bits(400, 310, 20) + t(400, 235, 'very small pieces', 27) + ar(470, 270, 575, 200, RED) + ar(470, 350, 575, 420, DGRN) + g(child(ORG, arms='up'), 660, 190, .66) + t(500, 185, 'energy', 29, RED) + t(470, 430, 'building', 29, DGRN) + g(path('M-70,40 Q-60,-20 -10,-24 Q30,-60 60,-20 L74,-70 L104,-62 L96,20 Q60,70 -66,74 Z', SKIN), 660, 430, .95) + t(660, 540, 'muscle, skin, blood', 27)
save('expl.3.0', rice('Where the rice goes'))
save('expl.3.1', f'<rect class="o" x="-10" y="420" width="820" height="200" fill="{SOIL}"/>', head('A plant makes leaves out of things that aren\'t leaves'), sun(110, 140, 38), g(plant(2.2), 400, 410), t(110, 225, 'sunlight', 27), ar(170, 170, 270, 205, YEL), ar(620, 130, 560, 165, BLU), t(690, 120, 'air', 29, BLU), ar(180, 510, 320, 480, BLU), rect(40, 480, 130, 44, WHITE, 8), t(105, 511, 'water', 28, BLU), ar(620, 540, 470, 510, '#5b3a1c'), rect(540, 548, 220, 42, WHITE, 8), t(650, 577, 'a little from the soil', 23),
     lead(600, 300, 500, 282), t(610, 308, 'a new leaf', 28, INK, 'start'), lead(600, 370, 404, 370), t(610, 378, 'the stem', 28, INK, 'start'), lead(600, 455, 452, 482), rect(604, 434, 110, 42, WHITE, 8), t(659, 463, 'roots', 27))
save('expl.4.0', head('A tiny piece of beetroot, seen very big'), g(beet(1.35), 150, 310), rect(150, 300, 16, 16, WHITE, 2), line([(166, 300), (330, 100)], 3), line([(166, 316), (330, 540)], 3), rect(330, 100, 430, 440, '#fbe3c8', 8),
     *[bcell(330 + 72 + 143 * i, 100 + 74 + 146 * j, 138, 140, seedn=i * 3 + j) for i in range(3) for j in range(3)], lead(300, 575, 380, 520), t(290, 584, 'one cell', 29, INK, 'end'))
def onecell(title, ok=True): return head(title) + bcell(400, 320, 420, 380, ok) + lead(150, 190, 192, 215) + tt(95, 150, ['the skin', 'of the cell'], 27, '#b86a0c') + lead(680, 200, 560, 230) + tt(705, 165, ['jelly'], 27) + lead(150, 440, 272, 345) + tt(95, 470, ['the bag has', 'a skin too'], 27, PUR) + lead(670, 430, 460, 350) + tt(705, 465, ['the red', 'colour'], 27, BEET)
save('expl.4.1', onecell('One beetroot cell, cut open'))
R = random.Random(9)
leak = ''.join(dot(round(600 + r * math.cos(a)), round(300 + r * .95 * math.sin(a)), 7, BEET) for a, r in [(R.uniform(0, 6.28), R.uniform(135, 172)) for _ in range(34)])
save('expl.4.2', rect(20, 80, 370, 440, '#dff1fa', 16), rect(410, 80, 370, 440, '#f6c9d4', 16), head('Cold water and very hot water'), bcell(205, 300), bcell(595, 300, ok=False), leak, t(205, 120, 'cold: skins whole', 27), t(595, 120, 'very hot: holes in the skins', 26), t(205, 565, 'the red stays in', 28), t(595, 565, 'the red gets out', 28, BEET))
def graph(x, y, w, h, xl, yl): return line([(x, y), (x, y + h), (x + w, y + h)], 5) + t(x + w / 2, y + h + 66, xl, 27) + g(t(0, 0, yl, 27), x - 74, y + h / 2, 1, -90)
tea = [(130 + k * 5.6, 490 - (22 + 38 * math.exp(-k / 26)) * 5.6) for k in range(0, 104, 2)]
save('expl.5.0', head('One hour in the same room'), graph(130, 90, 600, 400, 'time', 'temperature'), dashed([(130, 367), (715, 367)], GREY, 4), t(640, 400, 'the room', 26, '#6b7385'), line([(round(a), round(b)) for a, b in tea], 8, f'stroke="{ORG}"'), t(300, 180, 'the tea', 29, ORG), line([(130, 283), (715, 283)], 8, f'stroke="{GRN}"'), t(590, 265, 'you: near 37 degrees', 28, DGRN))
def warmcold(title): return f'<rect x="0" y="0" width="400" height="600" fill="#d6e9f5"/><rect x="400" y="0" width="400" height="600" fill="#fde0b8"/>' + head(title) + g(child(BLU, arms='hold'), 200, 320, 1.1) + ''.join(path(f'M{x},{y} q10,12 0,24 t0,24', w=4, col=BLU) for x, y in ((100, 250), (116, 320), (284, 250), (300, 320))) + g(child(YEL), 600, 320, 1.1) + ''.join(g(drop(0, 0), x, y, .55) for x, y in ((546, 190), (654, 190), (538, 230), (662, 232))) + sun(720, 120, 30) + tag(200, 515, 'inside: near 37', 28) + tag(600, 515, 'inside: near 37', 28) + t(200, 575, 'cold room: you shiver', 28) + t(600, 575, 'hot room: you sweat', 28)
save('expl.5.1', warmcold('Cold or hot outside, and the same inside'))
def kcell(x, y, nin, nout, pumps=True, r=128, sd=4, skin='#e08a1e'):
    R = random.Random(sd); b = circ(x, y, r, '#fdeccd').replace('/>', f' style="stroke:{skin};stroke-width:10"/>'); P = []
    while len(P) < nin:
        a, d = R.uniform(0, 6.28), (r - 26) * math.sqrt(R.random()); p = (x + d * math.cos(a), y + d * math.sin(a))
        if all(math.dist(p, k) > 17 for k in P): P.append(p)
    k = 0
    while k < nout:
        p = (R.uniform(x - 175, x + 175), R.uniform(y - 170, y + 170))
        if math.dist(p, (x, y)) > r + 20 and all(math.dist(p, j) > 17 for j in P): P.append(p); k += 1
    b += ''.join(dot(round(a), round(c), 7, BLU) for a, c in P)
    return b + (''.join(g(rect(-20, -14, 40, 28, GRN, 8), x + s * r, y, 1) + ar(x + s * (r + 52), y, x + s * (r - 34), y, DGRN, 5) for s in (-1, 1)) if pumps else '')
save('expl.6.1', head('The gecko\'s cells keep their potassium in'), kcell(400, 310, 40, 4, r=165), lead(170, 170, 276, 190), tt(100, 130, ['the skin', 'of the cell'], 27), lead(150, 430, 226, 326), tt(112, 465, ['a pump (protein)', 'in the skin'], 26, DGRN), lead(680, 180, 480, 250), tt(705, 130, ['blue dots:', 'potassium'], 27, BLU), t(400, 560, 'the pumps bring back what leaks out', 29))
save('expl.6.2', head('What happens when the pumps stop'), rect(20, 80, 370, 440, '#eaf5fb', 16), rect(410, 80, 370, 440, '#eaf5fb', 16), kcell(205, 300, 36, 3), kcell(595, 300, 19, 22, False, skin=GREY), t(205, 562, 'living: most are inside', 28), t(595, 562, 'dead: the same everywhere', 28))
def chrom(x, y, n, c): return ''.join(rect(x + k * 20.5, y, 12, 64, c, 6) for k in range(n))
save('expl.7.1', head('The packets of instructions in a mule'), t(60, 130, 'from her mother, the horse: 32', 29, '#a8551f', 'start'), chrom(66, 150, 32, '#e08a4a'), t(60, 330, 'from her father, the donkey: 31', 29, '#476a9c', 'start'), chrom(66, 350, 31, '#8fb0d8'), ar(707, 300, 707, 232, RED), t(690, 292, 'this one has no partner', 27, RED, 'end'), t(400, 500, 'The others don\'t match well either,', 28), t(400, 540, 'so she can almost never make an egg.', 28))
def openseed(x, y, s):
    return g(path('M0,-130 C120,-130 150,-30 120,70 C90,140 20,150 0,140 Z', '#f2e6b0') + path('M0,-130 C-120,-130 -150,-30 -120,70 C-90,140 -20,150 0,140 Z', '#7fa63a') + path('M4,-120 C110,-120 136,-30 108,64 C82,126 24,136 4,128 Z', '#f2e6b0') + path('M30,-30 Q10,20 34,90', w=18) + path('M30,-30 Q10,20 34,90', w=11, col=WHITE) + leafp(30, -30, -60, .75, '#b9d98a') + leafp(28, -26, -10, .7, '#b9d98a'), x, y, s)
save('expl.8.0', head('Inside a soaked moong seed'), openseed(390, 320, 1.45), lead(150, 250, 240, 260), tt(95, 215, ['the green', 'coat'], 28), lead(650, 170, 468, 246), tt(700, 130, ['two folded', 'leaves'], 28), lead(660, 440, 444, 430), tt(705, 475, ['the first', 'root'], 28), lead(670, 310, 525, 320), tt(725, 290, ['food for', 'the start'], 28))
def row(y, things, col): return ''.join(things) + ''.join(ar(x, y, x + 60, y, col) for x in (225, 480))
save('expl.8.2', head('One builds something new, and one only gets used up'), box(30, 80, 740, 230), box(30, 335, 740, 230), g(seed(1.3), 130, 190), g(drop(0, 0), 130, 120, .9), g(seed(1.3, 60), 370, 170), g(plant(.68), 650, 212), t(650, 285, 'a plant', 26), row(190, [], DGRN), t(130, 285, 'she gets wet', 26), t(370, 285, 'a root', 26),
     g(candle(95), 130, 445), g(candle(45), 370, 495), g(rect(-34, 0, 68, 8, WAX, 4), 650, 522), row(450, [], RED), t(650, 490, 'finished', 27))
W = 680 / 32000
save('expl.9.0', head('How long they waited'), *[rect(60, y, max(n * W, 3), 56, c, 2) + t(60, y - 14, s, 28, INK, 'start') for y, n, c, s in ((130, 1300, PINK, 'sacred lotus seed: about 1,300 years'), (250, 2000, ORG, 'date seed: about 2,000 years'), (370, 32000, BLU, 'frozen fruit of a flower: about 32,000 years'), (490, 30, PUR, 'frozen tardigrade: 30 years (a very thin line here)'))])
save('expl.10.0', head('A virus, cut open'), g(virus(3, True), 400, 310), lead(170, 200, 290, 250), tt(105, 160, ['the coat', '(protein)'], 28), lead(650, 400, 448, 330), tt(690, 440, ['the thread of', 'instructions'], 28, PUR), t(400, 570, 'Real ones are far too small to see.', 27))
def ncell(x, y, r=90, n=0): return circ(x, y, r, '#fdeccd').replace('/>', ' style="stroke:#e08a1e;stroke-width:8"/>') + (circ(x, y, 24, '#e9c48d') if not n else '') + ''.join(g(virus(.3), x + dx, y + dy, 1) for dx, dy in [(-40, -34), (4, -48), (46, -28), (-52, 14), (-8, -2), (38, 18), (-22, 46), (22, 54)][:n])
save('expl.10.1', head('How a virus is copied'), box(20, 75, 375, 240), box(405, 75, 375, 240), box(20, 330, 375, 250), box(405, 330, 375, 250), ncell(260, 180, 80), g(virus(.5), 110, 160), ar(145, 168, 178, 174), t(207, 302, '1. a virus meets a cell', 25), ncell(600, 180, 80), g(DNA, 560, 232, .8), ar(520, 110, 566, 150, PUR), t(592, 302, '2. the instructions go in', 25),
     ncell(207, 432, 88, 8), t(207, 566, '3. the cell builds copies', 25), path('M540,352 A84,84 0 1 0 640,392', '#f1e3c8'), *[g(virus(.3), x, y, 1) for x, y in ((590, 400), (640, 372), (690, 420), (700, 364), (746, 400), (690, 480), (740, 462))], t(592, 566, '4. the copies leave', 25))
save('expl.11.0', head('Four tests on a virus'), g(virus(.95), 690, 120), table(40, 180, ['the test', 'a virus'], [['uses food or energy', 'N'], ['builds their own body', 'N'], ['makes copies', 'H'], ['instructions that can change', 'Y']], [500, 220], 72, 29), t(400, 575, 'orange half: only inside a living cell', 28))
TLEAF = lambda sick: g(path('M0,90 C-90,40 -80,-70 0,-120 C80,-70 90,40 0,90Z', '#8cbf5e' if not sick else '#b9c46a') + line([(0, 100), (0, -96)], 5) + (''.join(el(x, y, 15, 10, '#eef0b8', 20) for x, y in ((-36, -20), (30, -40), (-26, 30), (34, 20), (-10, -66))) if sick else ''), 0, 0, 1)
bottle = rect(-44, -40, 88, 120, '#eaf5fb', 12) + rect(-24, -66, 48, 28, '#c79a5e', 5) + ''.join(poly([(x, y), (x + 5, y - 24), (x + 10, y)], WHITE) for x, y in ((-34, 72), (-22, 74), (-10, 72), (2, 74), (14, 72), (24, 74), (-28, 54), (-14, 54), (0, 54), (14, 54)))
save('expl.11.1', head('What Wendell Stanley did in 1935'), *[box(18 + 258 * k, 90, 248, 440) for k in range(3)], g(TLEAF(True), 142, 260), tt(142, 420, ['juice from', 'sick tobacco', 'leaves'], 27), ar(252, 250, 292, 250), g(bottle, 400, 250, 1.3), tt(400, 420, ['cleaned until', 'only crystals of', 'virus are left'], 27), ar(510, 250, 550, 250), g(TLEAF(True), 658, 260), tt(658, 420, ['rubbed on a', 'healthy leaf: it', 'gets sick'], 27))
def card3(rows, title, top=90, h=145):
    b = head(title)
    for k, (a, c, col) in enumerate(rows): b += box(40, top + k * (h + 15), 720, h) + rect(40, top + k * (h + 15), 300, h, col, 14) + tt(190, top + k * (h + 15) + h / 2 - (len(a) - 1) * 16 + 9, a, 27) + tt(360, top + k * (h + 15) + h / 2 - (len(c) - 1) * 17 + 9, c, 26, a='start')
    return b
save('expl.12.0', card3([(['a chemical system'], ['It\'s made of real stuff', 'that changes and joins.'], '#cfe3f5'), (['self-sustaining'], ['It keeps itself going,', 'as long as there\'s food.'], '#d9ecc8'), (['capable of', 'Darwinian evolution'], ['Its instructions are passed on,', 'and its kind can slowly change.'], '#e3d8f5')], 'Life is...'))
DK, LT = '#5b6ea8', '#b9dc9a'
def evo(title): return head(title) + ''.join(g(bact(DK if k in (3, 7) else LT, .42), 92 + (k % 10) * 70, 150, 1) for k in range(10)) + t(400, 215, 'Two of these ten are a little different.', 27) + ar(400, 235, 400, 280) + t(425, 268, 'a medicine kills the others', 26, RED, 'start') + ''.join(g(bact(DK, .42), x, 325, 1) for x in (302, 582)) + t(400, 385, 'Only those two are left.', 27) + ar(400, 400, 400, 445) + t(425, 432, 'they divide and divide', 26, DGRN, 'start') + ''.join(g(bact(DK, .42), 92 + k * 70, 490, 1) for k in range(10)) + t(400, 560, 'Now all of them can survive it.', 27)
save('expl.12.1', evo('How a kind of bacteria can change'))
ROBO = rect(-30, -80, 60, 46, GREY, 8) + dot(-12, -58, 6) + dot(12, -58, 6) + line([(0, -80), (0, -98)], 4) + circ(0, -102, 6, RED) + rect(-42, -30, 84, 80, GREY, 10) + line([(-42, -16), (-70, 20)], 10) + line([(42, -16), (70, 20)], 10) + line([(-20, 50), (-20, 88)], 14) + line([(20, 50), (20, 88)], 14)
PILL = [('instructions', g(DNA, -40, 6, .95)), ('they can change', g(DNA, -44, -14, .6) + ar(0, 2, 0, 22, INK, 4) + g(DNA.replace(PUR, RED), -28, 46, .6)), ('a skin', circ(0, 4, 30, '#fdeccd').replace('/>', ' style="stroke:#e08a1e;stroke-width:8"/>')), ('energy', g(food, 0, 14, .5)), ('mends itself', g(line([(-44, 0), (44, 0)], 24) + line([(-44, 0), (44, 0)], 16, f'stroke="{SKIN}"') + rect(-16, -14, 32, 28, '#f6dcc0', 5), 0, 6)), ('answers quickly', g(flame(.6), 22, 18) + circ(-30, 6, 13, SKIN) + ar(-2, -22, -40, -22, RED, 4)), ('keeps things apart', circ(0, 4, 38, '#fdeccd') + circ(-15, -6, 11, PINK) + circ(15, 0, 11, WATER) + circ(-2, 22, 10, '#cfe3c8'))]
NAMES = ['program', 'improvisation', 'compartments', 'energy', 'regeneration', 'adaptability', 'seclusion']
save('expl.13.0', head('Koshland\'s seven pillars'), poly([(20, 170), (400, 74), (780, 170)], '#e9c48d'), rect(20, 548, 760, 34, '#e9c48d', 4), t(400, 146, 'life', 36), *[rect(28 + 107.5 * k, 176, 99, 368, WHITE, 6) + g(PILL[k][1], 77 + 107.5 * k, 226, .95) + g(t(0, 9, NAMES[k], 31), 78 + 107.5 * k, 410, 1, -90) for k in range(7)])
save('expl.14.0', '<rect width="800" height="600" fill="#e9a94e"/>', el(600, 130, 70, 70, '#f6d79a').replace('/>', ' opacity=".7"/>'), el(600, 130, 130, 22, 'none', -14).replace('/>', ' opacity=".7"/>'), f'<path class="o" d="M-10,330 L120,270 L260,330 L420,280 L560,340 L820,290 L820,620 L-10,620 Z" fill="#9a5f2a"/>', el(400, 470, 330, 90, '#3a2a30'), q(400, 500, 90, WHITE), t(210, 60, 'on Titan, a moon', 32), t(600, 225, 'Saturn', 27), t(400, 592, 'a lake of liquid gas, 180 degrees below zero', 28, WHITE))
save('expl.15.0', head('New instructions in a cell'), *[box(18 + 258 * k, 90, 248, 440) for k in range(3)], g(rect(-50, -60, 100, 140, '#eaf5fb', 12) + rect(-26, -88, 52, 28, '#c79a5e', 5) + g(DNA, -40, 20, .95), 142, 250), tt(142, 420, ['instructions', 'built in a', 'laboratory'], 27), ar(250, 250, 292, 250), g(rect(-85, -55, 170, 110, '#9ccc7a', 50) + g(DNA, -42, 4), 400, 250, 1), ar(400, 120, 400, 190, PUR), tt(400, 420, ['put into a', 'living cell, in', 'place of her own'], 27), ar(510, 250, 552, 250), g(rect(-60, -38, 120, 76, '#9ccc7a', 36) + g(DNA, -32, 4, .75), 658, 205, 1), g(rect(-60, -38, 120, 76, '#9ccc7a', 36) + g(DNA, -32, 4, .75), 658, 295, 1), tt(658, 420, ['the cell follows', 'them, and', 'divides'], 27))
def glider():
    L, b = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}, ''
    for s in range(5):
        x0, y0 = [(40, 100), (290, 100), (540, 100), (165, 350), (415, 350)][s]
        b += ''.join(rect(x0 + i * 36, y0 + j * 36, 36, 36, YEL if (i, j) in L else '#2c3350', 1) for i in range(6) for j in range(5)) + t(x0 + 108, y0 + 214, ['at the start', 'after 1 step', 'after 2 steps', 'after 3 steps', 'after 4 steps'][s], 26)
        N = {}
        for i, j in L:
            for a in (-1, 0, 1):
                for c in (-1, 0, 1):
                    if a or c: N[(i + a, j + c)] = N.get((i + a, j + c), 0) + 1
        L = {p for p, n in N.items() if n == 3 or n == 2 and p in L}
    return b
save('expl.15.1', head('A glider walking across its grid'), glider())
save('expl.16.0', head('Four questions, eight cases'), table(20, 74, ['', 'uses', 'makes', 'instructions', 'builds'], [], [180, 120, 120, 180, 160], 38, 23), table(20, 112, ['', 'energy', 'copies', 'can change', 'own body'], [['rock', 'N', 'N', 'N', 'N'], ['salt crystal', 'N', 'H', 'N', 'N'], ['flame', 'Y', 'H', 'N', 'N'], ['virus', 'N', 'H', 'Y', 'N'], ['dry seed', 'H', 'H', 'Y', 'H'], ['bacterium', 'Y', 'Y', 'Y', 'Y'], ['ant', 'Y', 'H', 'Y', 'Y'], ['person', 'Y', 'H', 'Y', 'Y']], [180, 120, 120, 180, 160], 47, 24), t(400, 580, 'orange half: partly, or only sometimes', 26))
# ================= flashcards
ruleA = lambda x, s: t(x, 300, s, 25)
save('term.2', head('Living things have young. Do they all?'), box(30, 90, 230, 210), box(285, 90, 230, 210), box(540, 90, 230, 210), g(crow(.8), 120, 180), g(crow(.4), 210, 205), t(145, 282, 'crows do', 27), g(cat(.75), 370, 180), g(cat(.38), 470, 208), t(400, 282, 'cats do', 27), g(plant(.56), 620, 208), g(plant(.32), 712, 218), t(655, 282, 'plants do', 27), circ(400, 445, 128, WHITE).replace('/>', f' style="stroke:{RED};stroke-width:10"/>'), g(mule(.85), 385, 440), tt(646, 412, ['mules almost', 'never do:', 'an exception'], 29, RED))
save('term.3', rice('Food becomes energy and you'))
save('term.4', warmcold('The inside stays steady'))
save('term.5', onecell('The cell membrane is the outer skin'))
scoot = circ(-70, 60, 30, '#565d78') + circ(80, 60, 30, '#565d78') + dot(-70, 60, 9, WHITE) + dot(80, 60, 9, WHITE) + path('M-104,40 Q-90,-14 -20,-10 L20,-10 L24,34 L60,34 L76,-64 L96,-64', w=14) + path('M-104,40 Q-90,-14 -20,-10 L20,-10 L24,34 L-30,40 Z', RED) + rect(-82, -32, 88, 20, '#4a3520', 8)
pet = rect(-40, -50, 80, 100, RED, 10) + rect(-10, -70, 36, 22, INK, 5) + rect(-28, -24, 56, 36, WHITE, 5) + t(0, 2, 'petrol', 18)
save('term.6', head('You need energy to move, and so does a scooter'), box(30, 80, 740, 235), box(30, 335, 740, 235), g(food, 160, 200, 1.05), t(160, 285, 'food', 28), ar(290, 190, 440, 190, RED), t(365, 165, 'energy', 29, RED), g(child(ORG, arms='up'), 590, 195, .68), ''.join(line([(480, y), (520, y)], 5) for y in (170, 200, 230)), g(pet, 160, 440, 1.1), t(160, 548, 'petrol', 28), ar(290, 450, 440, 450, RED), t(365, 425, 'energy', 29, RED), g(scoot, 610, 440, .95), ''.join(line([(450, y), (486, y)], 5) for y in (410, 440, 470)))
save('term.7', head('Wax is the fuel of a candle'), desk, *[g(candle(h), x, 470 - h) + t(x, 530, s, 27) for x, h, s in ((150, 230, 'at first'), (400, 140, 'after an hour'), (650, 50, 'nearly used up'))])
save('term.9', head('Dormant: alive but resting'), box(30, 90, 350, 440), box(420, 90, 350, 440), g(seed(2), 205, 270), t(205, 400, 'a dry seed rests', 29), t(205, 440, 'for months or years', 27), g(seed(2, 75), 580, 250), g(drop(0, 0), 595, 140, 1.2), t(595, 480, 'water wakes her', 29))
save('term.10', head('What the thermostat does in a fridge'), g(fridge(1.05), 400, 320), *[box(x, y, 210, 110, c) + tt(x + 105, y + 46, r, 26) for x, y, r, c in ((20, 120, ['it gets a bit', 'too warm'], '#fbd9c8'), (570, 120, ['cooling', 'switched on'], '#d6e9f5'), (570, 400, ['now it\'s cold', 'enough'], '#d6e9f5'), (20, 400, ['cooling', 'switched off'], '#eee6d2'))], path('M240,150 Q400,80 556,150', w=6), ar(546, 144, 562, 154), ar(675, 240, 675, 388), path('M560,500 Q400,590 246,500', w=6), ar(256, 508, 240, 496), ar(125, 390, 125, 242))
save('term.11', head('A virus is far smaller than a cell'), circ(470, 330, 225, '#fdeccd').replace('/>', ' style="stroke:#e08a1e;stroke-width:10"/>'), circ(470, 330, 62, '#e9c48d'), t(470, 490, 'a cell of your nose', 28), g(virus(1.1, True), 130, 200), t(130, 310, 'a virus', 28), tt(130, 345, ['(drawn much', 'too big here)'], 25), dot(190, 470, 3, RED), ar(140, 500, 180, 476, RED, 4), tt(125, 530, ['about the right', 'size: this dot'], 25, RED))
save('term.12', evo('Darwinian evolution: a kind slowly changes'))
milk = path('M-26,-30 L-20,40 L20,40 L26,-30 Z', WHITE)
save('term.13', head('Who keeps themselves going?'), box(30, 85, 350, 460), box(420, 85, 350, 460), g(bact(s=1.3), 220, 240), *[dot(x, y, 7, ORG) for x, y in ((320, 200), (340, 236), (318, 276), (346, 300))], ar(345, 170, 320, 186, ORG, 4), t(205, 375, 'a bacterium in curd', 28), tt(205, 420, ['feeds on milk sugar', 'and builds herself'], 27), g(ROBO, 510, 250, 1), g(child(BLU, arms='up'), 680, 250, .8).replace('scale(0.8)', 'scale(-0.8 0.8)'), t(595, 415, 'a robot', 28), tt(595, 455, ['somebody has to', 'build and mend it'], 27))
save('term.16', flamebig('Combustion: the wax gas joins with oxygen'))
save('term.17', head('Cells in a piece of beetroot'), rect(70, 90, 660, 450, '#fbe3c8', 8), *[bcell(70 + 82 + 165 * i, 90 + 112 + 225 * j, 160, 218, seedn=i * 3 + j) for i in range(4) for j in range(2)], t(400, 582, 'each room is one cell', 29))
save('term.18', head('Proteins at work in a cell\'s skin'), rect(-10, 250, 820, 110, '#f6c98a', 0), *[path(f'M{x - 52},235 Q{x},205 {x + 52},235 L{x + 40},375 Q{x},400 {x - 40},375 Z', GRN) + path(f'M{x},392 L{x},215', w=18, col='#dff1d8') for x in (260, 560)], ar(560, 450, 560, 150, DGRN), *[dot(x, y, 9, BLU) for x, y in ((560, 480), (540, 510), (590, 500), (640, 490), (220, 460), (330, 500), (420, 470), (90, 480), (560, 120), (480, 150))], lead(140, 170, 232, 232), t(130, 155, 'a protein', 28, DGRN), t(690, 315, 'the skin', 28), t(120, 440, 'inside', 28), t(700, 150, 'outside', 28), t(400, 570, 'blue dots: salt, pumped out through the protein', 27))
# ================= spotted, roots, story
save('spot.0', desk, path('M260,440 Q400,520 540,440 L520,490 Q400,540 280,490 Z', '#c4642f'), el(400, 440, 140, 24, '#e8c15a'), g(flame(1.9), 400, 380), line([(400, 440), (400, 404)], 6), g(path('M-70,0 A70,60 0 0 0 70,0 Z', STEEL) + el(0, 0, 70, 14, '#eef1f6'), 680, 480), t(400, 570, 'a diya', 29), t(680, 585, 'a steel bowl', 26))
save('spot.1', el(400, 300, 340, 210, STEEL), el(400, 300, 270, 158, '#e9edf3'), *[rect(round(400 + r * math.cos(a)), round(300 + r * .6 * math.sin(a)), s, s, WHITE, 1) for a, r, s in [(R.uniform(0, 6.28), R.uniform(225, 300), R.choice((12, 16, 20))) for _ in range(110)]], t(400, 300, 'salt left behind', 30), t(400, 560, 'a plate after the salty water has dried up', 28))
save('spot.4', desk, *[path(f'M{x},150 q-14,-18 0,-36 t0,-34', w=6, col='#9aa3b5') for x in (330, 400, 470)], rect(220, 200, 360, 250, STEEL, 24), line([(220, 260), (170, 260)], 16), line([(580, 260), (630, 260)], 16), el(400, 204, 180, 46, STEEL), el(400, 208, 158, 34, '#b3265c'), *[circ(x, y, 20, BEET) for x, y in ((320, 204), (400, 216), (470, 202))], lead(650, 120, 530, 206), t(660, 105, 'red water', 29), t(400, 530, 'beetroot boiling in a pot', 30))
save('spot.5', box(30, 90, 350, 470), box(420, 90, 350, 470), head('The thermostat at work'), g(fridge(1.15), 170, 300), *[path(f'M{265 + k * 22},{270 - k * 8} q12,{24 + k * 8} 0,{48 + k * 16}', w=5) for k in range(3)], tt(205, 500, ['a fridge hums,', 'then it\'s quiet'], 27), g(iron(1.35), 595, 300), lead(520, 410, 555, 322), tt(595, 445, ['the small light on', 'an iron goes on', 'and off'], 27))
save('spot.7', f'<rect width="800" height="600" fill="#dff1e2"/>', rect(320, -20, 160, 650, SOIL, 10), path('M480,230 L600,170 L622,214 L480,310 Z', SOIL), el(611, 192, 15, 28, '#eed3a3', -24), *[leafp(x, y, r, 1) for x, y, r in ((500, 200, -80), (530, 190, -60), (556, 180, -95), (590, 228, 20), (560, 250, 40))], lead(690, 300, 622, 204), t(680, 330, 'the cut', 29), lead(640, 90, 545, 130), t(700, 80, 'new shoots', 29))
save('roots.0', '<rect width="800" height="600" fill="#fdeccd"/>', el(400, 590, 260, 120, GRN), face(400, 220, 115, True, True), rect(290, 350, 220, 260, GRN, 60), line([(300, 400), (210, 480), (366, 440)], 46), line([(300, 400), (210, 480), (366, 440)], 36, f'stroke="{GRN}"'), circ(384, 434, 27, SKIN), line([(500, 400), (590, 430), (530, 330)], 46), line([(500, 400), (590, 430), (530, 330)], 36, f'stroke="{GRN}"'), el(506, 306, 20, 34, SKIN, -30), *[path(f'M{x},{y} q-10,-14 0,-26 t0,-24', w=5, col=RED) for x, y in ((456, 300), (474, 288))])
salts = ''.join(poly([(x, 480), (x + 70, 400), (x + 140, 480)], WHITE) for x in (560, 660))
def lady(x, y, s, c, rake=False, girl=False):
    b = poly([(-34, -60), (34, -60), (58, 120), (-58, 120)], c) + line([(-20, 120), (-20, 140)], 10) + line([(20, 120), (20, 140)], 10) + line([(30, -44), (62, -10)], 15, f'stroke="{SKIN}"') + circ(0, -96, 32, SKIN) + path('M-32,-92 Q-34,-136 0,-134 Q34,-136 32,-92 Q10,-118 -32,-92Z', HAIR) + circ(-32, -106, 13, HAIR) + dot(14, -96, 4)
    return g(b + (line([(40, 60), (84, -150)], 8, 'stroke="#8a5a30"') + line([(56, -158), (114, -146)], 11, 'stroke="#8a5a30"') if rake else ''), x, y, s)
RS = random.Random(2)
save('story.0', '<rect width="800" height="600" fill="#1d2550"/>', *[dot(RS.randint(0, 800), RS.randint(10, 210), RS.choice((2, 3)), WHITE) for _ in range(60)], '<rect y="240" width="800" height="360" fill="#3a4a7c"/>', *[line([(0, y), (800, y)], 12, 'stroke="#6b5a4a"') for y in (246, 330, 560)], *[line([(x, 246), (x - 90, 560)], 12, 'stroke="#6b5a4a"') for x in (140, 420, 760)], *[dot(RS.randint(0, 800), RS.randint(260, 540), 2.5, '#dfe6ff') for _ in range(40)], lady(560, 400, 1.15, '#c4475a'), lady(300, 445, .8, '#3f8f7a', True))
save('story.2', '<rect width="800" height="600" fill="#cfe6f2"/>', sun(110, 90, 42), '<rect y="230" width="800" height="380" fill="#a8cfe0"/>', *[path(f'M{x - w},236 Q{x},{236 - h} {x + w},236Z', WHITE) for x, w, h in ((520, 70, 90), (670, 90, 120))], *[line([(0, y), (800, y)], 12, 'stroke="#a98a68"') for y in (236, 330)], *[line([(x, 236), (x - 60, 330)], 12, 'stroke="#a98a68"') for x in (200, 430, 690)], '<rect y="480" width="800" height="130" fill="#c9a98a"/>', line([(0, 480), (800, 480)], 5),
     rect(520, 395, 150, 100, '#d9a95e', 10), *[line([(524, y), (666, y)], 4) for y in (425, 455)], figure(600, 300, 1.45, '#b9483a', ((-40, 74), (34, 78)), 'grey', -1, True, skirt='#3f8f5a'), figure(230, 290, 1.5, '#39508a', ((34, 66), (78, 10)), 'bun', skirt='#39508a'), el(330, 400, 84, 20, STEEL), el(330, 396, 66, 13, '#bfe3f5'), rect(341, 336, 11, 11, WHITE, 2), line([(346, 354), (346, 378)], 3, 'stroke-dasharray="5 6"'))
# ================= what you need
def need(key, things):
    n = len(things); C = 4 if n > 6 else 3 if n > 4 else n if n < 4 else 2; rows = math.ceil(n / C); w, h = 760 / C, 520 / rows; b = head('What you need')
    for i, (lab, body, s) in enumerate(things):
        k = n - (rows - 1) * C if i // C == rows - 1 else C; x = 400 - (k - 1) * w / 2 + (i % C) * w; y = 76 + (i // C) * h
        b += box(x - w / 2 + 6, y, w - 12, h - 10) + g(body, x, y + (h - (34 * len(lab))) / 2 - 4, s) + tt(x, y + h - 22 - 28 * (len(lab) - 1), lab, 25 if C < 4 else 23, gap=1.12)
    save(key, b)
PP = (['paper'], paper(), 1); PC = (['pencil'], pencil(), 1.1)
TUMB = tumbler(); SOCK = g(path('M-26,-60 L26,-60 L26,10 L64,30 Q70,60 40,60 L-20,50 Q-30,40 -26,-60Z', ORG) + line([(-24, -40), (24, -40)], 7, f'stroke="{RED}"') + el(-60, 30, 26, 16, 'none'), 0, 0)
need('flow.a1', [PP, PC]); need('flow.a2', [PP, (['ruler'], rect(-110, -20, 220, 40, YEL, 4) + ''.join(line([(-100 + k * 20, -20), (-100 + k * 20, -4)], 3) for k in range(11)), 1), PC])
need('flow.a3', [PP, PC, (['fridge'], fridge(), .72), (['iron'], iron(), .9), (['geyser'], geyser(), .85), (['AC'], acu(), .9)])
need('flow.c1', [PP, (['coloured pencils'], g(pencil(1, 0, RED), 0, -34) + pencil(1, 0, GRN) + g(pencil(1, 0, BLU), 0, 34), 1), (['cardboard, foil,', 'tape, scissors'], rect(-90, -50, 100, 90, SOIL, 4) + rect(20, -50, 70, 50, STEEL, 4) + circ(50, 36, 24, YEL) + circ(50, 36, 10, WHITE) + line([(-50, 64), (-4, 14)], 6) + line([(-4, 64), (-50, 14)], 6) + circ(-54, 70, 10, 'none') + circ(0, 70, 10, 'none'), .85)])
need('flow.e1', [(['raw beetroot'], g(beet(), 0, 16), .55), (['knife, board', '(grown-up)'], rect(-86, -4, 172, 40, WOOD, 8) + g(knife(.8), 0, -24), .9), (['4 tea cups'], ''.join(g(cup(WHITE, .5), x, y) for x, y in ((-44, -40), (36, -40), (-44, 20), (36, 20))), .95), (['tablespoon'], spoon(), .9), (['kettle with', 'hot water'], kettle(), .75), (['jug of', 'tap water'], jug(), .8), (['cold water', 'from the fridge'], rect(-28, -50, 56, 110, '#a9d3ec', 12) + rect(-16, -72, 32, 22, BLU, 4), .55), (['sieve'], sieve(), .8), (['clock'], clock(0, 0, 50, 20), 1), (['paper, pencil'], g(paper(), -24, 0, .8) + pencil(.7, -60), .9)])
need('flow.e2', [(['fever', 'thermometer'], dthermo(1, '36.7'), 1), (['2 steel', 'tumblers'], g(TUMB, -50, -50, .8) + g(TUMB, 46, -50, .8), .9), (['thick sock and', 'rubber band'], SOCK, .9), (['saucer'], el(0, 0, 76, 26, WHITE) + el(0, -2, 40, 12, '#eee'), 1), (['jug of', 'warm water'], jug(1, '#f9d9b0'), .9), (['cling film'], rect(-70, -20, 120, 40, '#e9f4fa', 18) + el(50, 0, 12, 20, WHITE) + path('M-60,20 L-60,56 L30,56', w=4), 1), (['clock'], clock(0, 0, 50, 30), 1), (['paper, pencil'], g(paper(), -24, 0, .8) + pencil(.7, -60), .9)])
AGES = [(GRN, 'new'), (YEL, '1 yr'), (ORG, '2 yrs'), ('#c79a5e', '3 yrs')]
need('flow.e3', [(['whole seeds of', 'different ages'], ''.join(g(packet(c, ''), -66 + 44 * k, 0, .42) for k, (c, l) in enumerate(AGES)), 1), (['4 plates, and', '4 to cover'], g(plate(.6, tissue=False), 0, 20) + g(plate(.6, tissue=False), 0, 0) + g(plate(.6, tissue=False), 0, -20), 1), (['kitchen tissue'], rect(-50, -50, 100, 100, WHITE, 8) + el(0, -50, 50, 15, WHITE) + el(0, -50, 16, 6, SOIL), .9), (['water'], tumbler(f='#eaf5fb'), .8), (['marker, paper', 'for labels'], g(pencil(1, 0, BLU), 0, -20) + g(rect(-40, -20, 80, 40, WHITE, 4), 0, 26), .9), (['magnifying', 'glass'], lens(), .9), (['paper, pencil'], g(paper(), -24, 0, .8) + pencil(.7, -60), .9)])
need('flow.p1', [(['money plant', 'stem'], stem(), .6), (['one leaf'], leafp(-60, 20, 0, 1.4) + line([(-60, 20), (-90, 44)], 7, f'stroke="{DGRN}"'), .9), (['sprouting', 'potato'], potato(), .9), (['2 glasses', 'of water'], g(glass(70, 90), -46, -45) + g(glass(70, 90), 46, -45), 1), (['tissue, box', 'with a lid'], dabba(.6) + g(rect(-76, -14, 152, 18, GREY, 6), 0, -34), 1), (['knife, board', '(grown-up)'], rect(-86, -4, 172, 40, WOOD, 8) + g(knife(.8), 0, -24), .9), (['ruler, paper,', 'pencil'], g(paper(), -30, 0, .75) + g(rect(-60, -9, 120, 18, YEL, 3), 36, 0, 1, -75) + pencil(.6, -60), .9), (['magnifying', 'glass'], lens(), .9)])
# ================= steps
CASES = [('candle flame', g(candle(50), 0, 8, .8)), ('salt crystal', cube(56)), ('mule', mule(.5)), ('dry seed', seed(1.1)), ('worker bee', bee(.85)), ('robot cleaner', vac(.85)), ('cold virus', virus(.72)), ('sleeping person', rect(-70, 6, 140, 34, BLU, 14) + circ(-62, 0, 20, SKIN) + path('M-82,0 Q-84,-24 -60,-22 Q-46,-20 -44,-8 Z', HAIR) + t(0, -18, 'z z z', 24))]
def sheet(title, body): return head(title) + rect(70, 75, 660, 500, WHITE, 10) + body
ln = lambda x1, x2, *ys: ''.join(line([(x1, y), (x2, y)], 3, 'stroke="#aab3c4"') for y in ys)
save('setup.a1.0', sheet('Write your rule', t(400, 170, 'Something is alive if it...', 40) + ln(120, 680, 260, 330, 400) + g(pencil(1.5, 130), 560, 480)))
save('setup.a1.1', head('The eight cases'), *[box(20 + 193 * (i % 4), 80 + 250 * (i // 4), 181, 236) + g(b, 110 + 193 * (i % 4), 180 + 250 * (i // 4), 1.05) + t(110 + 193 * (i % 4), 292 + 250 * (i // 4), n, 22) for i, (n, b) in enumerate(CASES)])
save('setup.a1.2', head('Your table'), table(40, 80, ['case', 'my rule says', 'scientists say', 'same?'], [[n] for n, _ in CASES], [220, 190, 200, 110], 54, 25))
save('setup.a1.3', sheet('Mend your rule', t(400, 145, 'Something is alive if it...', 32) + ln(140, 660, 200, 245) + line([(130, 255), (670, 130)], 9, f'stroke="{RED}"') + t(400, 340, 'Better: something is alive if it...', 32, DGRN) + ln(140, 660, 410, 470, 530)))
save('setup.a1.4', head('How many did each rule get right?'), *[rect(x, 90, 340, 300, WHITE, 10) + t(x + 170, 140, s, 31) + ln(x + 30, x + 310, 200, 250, 300) + rect(x + 70, 420, 200, 110, CREAM, 10) + t(x + 200, 490, 'of 8', 33) + line([(x + 90, 498), (x + 145, 498)], 4) for x, s in ((40, 'my first rule'), (420, 'my better rule'))])
E8 = ['flame', 'salt crystal', 'dry seed', 'mule', 'virus', 'curd bacterium', 'robot', 'forest fire']
T8 = lambda: table(40, 80, ['case', 'seven signs', 'NASA', 'seven pillars'], [[n] for n in E8], [210, 170, 150, 190], 54, 25)
save('setup.a2.0', head('Three tests, eight cases'), T8())
save('setup.a2.1', signs('Test 1: does it do all seven?'))
save('setup.a2.2', card3([(['1. real stuff?'], ['Is it made of chemicals', 'that change and join?'], '#cfe3f5'), (['2. by itself?'], ['Does it keep going, and', 'nobody builds or mends it?'], '#d9ecc8'), (['3. a family?'], ['Does its family pass on', 'instructions that can change?'], '#e3d8f5')], 'Test 2: NASA\'s three questions'))
save('setup.a2.3', head('Test 3: the seven pillars'), *[box(*((20 + 193 * i, 80) if i < 4 else (116 + 193 * (i - 4), 330)), 181, 236) + g(b, *((110 + 193 * i, 175) if i < 4 else (206 + 193 * (i - 4), 425)), 1.3) + tt(*((110 + 193 * i, 280) if i < 4 else (206 + 193 * (i - 4), 520)), (n.rsplit(' ', 1) if len(n) > 13 else [n]), 24, gap=1.1) + t(*((40 + 193 * i, 112) if i < 4 else (136 + 193 * (i - 4), 362)), str(i + 1), 26, RED) for i, (n, b) in enumerate(PILL)])
save('setup.a2.4', head('Where do the tests disagree?'), T8(), g(pencil(1.2, 150, RED), 690, 560))
save('setup.a3.0', head('Machines that keep a temperature steady'), *[box(20 + 193 * k, 110, 181, 400) + g(b, 110 + 193 * k, 280, s) + t(110 + 193 * k, 480, n, 29) for k, (n, b, s) in enumerate([('fridge', fridge(), .9), ('geyser', geyser(), 1.1), ('iron', iron(), .9), ('AC', acu(), .85)])])
save('setup.a3.1', head('Your table'), table(20, 110, ['machine', 'stays steady', 'notices', 'switches', 'energy from'], [[]] * 4, [150, 170, 130, 150, 160], 88, 25))
save('setup.a3.2', head('The same four questions about you'), g(fridge(1.35), 130, 320), g(child(YEL), 670, 330, 1.25), *[box(250, 110 + 112 * k, 300, 92) + t(400, 166 + 112 * k, s, 27) for k, s in enumerate(['What stays steady?', 'What notices it?', 'What gets switched?', 'Energy from where?'])])
def cups(y=330, cs=(WATER,) * 4, cubes=0, labs=('cold', 'tap', 'warm', 'very hot'), steam=True): return ''.join(g(cup(c, 1.25, cubes, steam and k == 3), 92 + 190 * k, y) + tag(92 + 190 * k, y + 145, f'{"ABCD"[k]}: {labs[k]}' if labs else 'ABCD'[k], 26) for k, c in enumerate(cs))
save('setup.e1.0', desk, head('Which one will be the reddest?'), g(beet(.85), 400, 200), cups(330))
save('setup.e1.1', head('Eight cubes, cut and rinsed'), box(20, 80, 375, 490), box(405, 80, 375, 490), g(beet(.7), 100, 190), g(knife(1.1), 265, 190, 1, -20), rect(50, 300, 315, 26, WOOD, 8), *[rect(66 + 37 * k, 274, 28, 28, BEET, 3) for k in range(8)], t(207, 375, '1 centimetre wide', 28), tt(207, 480, ['the grown-up cuts'], 29, RED),
     path('M470,130 L600,130 L600,180', w=34), path('M470,130 L600,130 L600,178', w=24, col=STEEL), rect(588, 190, 22, 90, BLU, 4), g(sieve(1.5), 595, 290), *[rect(540 + 27 * k, 268 + 22 * (j % 2), 24, 20, BEET, 3) for j in range(2) for k in range(4)], *[g(drop(0, 0, 1, '#e88aa6'), x, 410, .7) for x in (560, 600, 640)], t(592, 480, 'rinse for a minute', 29))
save('setup.e1.2', desk, head('Eight spoons of water in each cup'), cups(330), *[tt(92 + 190 * k, 120, r, 25) for k, r in enumerate((['8 spoons', 'from the', 'fridge'], ['8 spoons', 'from the', 'tap'], ['6 spoons tap', '+ 2 spoons', 'hot'], ['8 spoons', 'just boiled', '(grown-up)']))], t(400, 575, 'Fill D last. It burns, so don\'t touch.', 29, RED))
save('setup.e1.3', desk, head('Two cubes into every cup at once'), cups(350), *[rect(66 + 190 * k + d, 230 + d, 24, 24, BEET, 3) for k in range(4) for d in (0, 30)], *[ar(92 + 190 * k, 290, 92 + 190 * k, 326, RED) for k in range(4)], clock(290, 140, 48, 5), t(352, 130, 'look after 5', 27, INK, 'start'), t(352, 164, 'and 20 minutes', 27, INK, 'start'))
SC = ['#eaf6fb', '#f9dde4', '#efa3b8', '#d0456f', '#8e1f4f']
save('setup.e1.4', head('Your table and your colour numbers'), table(60, 90, ['cup', 'after 5 minutes', 'after 20 minutes'], [['A'], ['B'], ['C'], ['D']], [120, 270, 290], 58, 27), *[circ(120 + 140 * k, 460, 48, c) + t(120 + 140 * k, 545, str(k), 32) for k, c in enumerate(SC)], tt(120, 575, ['clear'], 24), tt(680, 575, ['deep red'], 24))
OPEN = tumbler(c='#f9d9b0'); WRAP = tumbler(c='#f9d9b0', sock=True) + el(0, -4, 62, 13, WHITE)
save('setup.e2.0', desk, head('Who will cool down the most?'), g(OPEN, 150, 350, 1.25), g(WRAP, 380, 350, 1.25), g(child(YEL), 640, 300, 1.15), t(150, 560, 'open', 29), t(380, 560, 'wrapped', 29), t(640, 560, 'you', 29))
def sit(x, y, s=1): return g(rect(-70, 60, 140, 20, WOOD, 6) + line([(-56, 80), (-56, 170)], 11) + line([(56, 80), (56, 170)], 11) + child(YEL, arms='arm') + g(dthermo(.62), -6, -18, 1, 172) + line([(40, -34), (58, 44)], 24) + line([(40, -34), (58, 44)], 16, f'stroke="{YEL}"') + circ(58, 44, 11, SKIN), x, y, s)
save('setup.e2.1', head('The tip goes high up under your arm'), sit(400, 310, 1.35), lead(640, 230, 466, 290), tt(690, 180, ['press your', 'arm down'], 28), tt(130, 220, ['sit still', 'and wait', 'for the beep'], 28))
save('setup.e2.2', desk, head('The same warm water for both'), g(jug(1.3, '#f9d9b0'), 400, 170), ar(340, 240, 230, 320, ORG), ar(460, 240, 540, 320, ORG), g(OPEN, 190, 345, 1.2), g(tumbler(c='#f9d9b0', sock=True), 580, 345, 1.2), el(710, 480, 66, 18, WHITE), t(190, 560, 'open', 29), t(590, 560, 'sock, then the saucer on top', 27))
save('setup.e2.3', desk, head('Every 5 minutes: switch off, on, and measure'), g(OPEN, 180, 345, 1.25), g(WRAP, 620, 345, 1.25), g(dthermo(1.25), 196, 270, 1, 110).replace('rotate(110)', 'rotate(-72)'), *[clock(310 + 90 * k, 160, 38, m) + t(310 + 90 * k, 228, str(m), 27) for k, m in enumerate((5, 10, 15))], t(400, 560, 'after 15 minutes, you too', 29))
save('setup.e2.4', desk, head('The last time'), *[clock(310 + 90 * k, 150, 38, m) + t(310 + 90 * k, 218, str(m), 27) for k, m in enumerate((20, 25, 30))], g(OPEN, 130, 345, 1.1), g(WRAP, 330, 345, 1.1), sit(620, 360, .95), t(620, 590, 'after 30 minutes, you too', 27))
save('setup.e2.5', head('Draw your three lines'), graph(150, 80, 590, 390, 'minutes', 'degrees Celsius'), *[t(150 + k * 90, 502, str(k * 5), 25) + line([(150 + k * 90, 470), (150 + k * 90, 460)], 4) for k in range(7)], *[t(136, 478 - k * 62, str(30 + 2 * k), 25, INK, 'end') + line([(150, 470 - k * 62), (162, 470 - k * 62)], 4) for k in range(7)], box(470, 100, 260, 150), *[line([(490, y), (530, y)], 8, f'stroke="{c}"') + t(545, y + 9, s, 25, INK, 'start') for y, c, s in ((130, RED, 'open tumbler'), (175, BLU, 'wrapped'), (220, GRN, 'me'))], g(pencil(1.2, 150), 330, 350))
save('setup.e3.0', desk, head('The same seeds, bought at different times'), *[g(packet(c, l), 110 + 193 * k, 360, 1.45) for k, (c, l) in enumerate(AGES)], t(400, 550, 'write the month and the year on each label', 28), g(seed(1), 400, 150), t(400, 220, 'whole moong, not split dal', 28))
save('setup.e3.1', desk, head('Ten seeds on damp tissue'), g(plate(2.4, 10), 400, 330), rect(560, 480, 200, 70, WHITE, 6), t(660, 524, 'label: age', 27), g(drop(0, 0), 110, 160, 1.3), t(210, 170, 'damp, not swimming', 27, INK, 'start'))
save('setup.e3.2', desk, head('Day 3: count the white roots'), *[g(plate(.68, 10), 104 + 197 * k, 420) + tag(104 + 197 * k, 510, l, 25) for k, (c, l) in enumerate(AGES)], box(150, 90, 500, 220), g(seed(1.5), 270, 175), t(270, 280, 'not yet', 27), g(seed(1.5, 62), 500, 160), t(500, 280, 'sprouted', 27))
save('setup.e3.3', head('Day 4: one bar for each group'), graph(150, 80, 590, 390, 'youngest on the left, oldest on the right', 'sprouted, out of 10'), *[t(136, 478 - k * 74, str(2 * k), 25, INK, 'end') + line([(150, 470 - k * 74), (162, 470 - k * 74)], 4) for k in range(6)], *[dashed([(190 + k * 135, 468), (190 + k * 135, 100), (280 + k * 135, 100), (280 + k * 135, 468)], GREY, 3) + t(235 + k * 135, 502, l, 25) for k, (c, l) in enumerate(AGES)])
save('setup.e3.4', head('What do your plates show?'), *[box(20 + 193 * k, 150, 181, 250, c) + t(110 + 193 * k, 220, l, 31) + t(110 + 193 * k, 340, '__ of 10', 29) for k, (c, l) in enumerate(AGES)], ar(120, 460, 680, 460), t(400, 510, 'older and older', 29), q(400, 590, 66))
def token(x, y, s, c): return rect(x - 62, y - 28, 124, 56, c, 26) + t(x, y + 10, s, 27)
pile = ''.join(rect(-62 + 5 * k, -86 - 4 * k, 130, 176, '#8fd0c6', 10) for k in range(4)) + t(20, 0, '24 cards', 26)
save('setup.g1.0', '<rect width="800" height="600" fill="#e6c795"/>', head('The cards and the tokens'), g(pile, 390, 320), *[token(x, y, 'Passes', '#bfe3b0') + token(x + 138, y, 'Fails', '#f6b9ae') for x, y in ((330, 120), (330, 540), (80, 330), (586, 330))])
save('setup.g1.1', desk, head('The reader reads only the front'), g(child(BLU, arms='up'), 150, 290, 1.1), g(rect(-85, -60, 170, 120, WHITE, 10) + tt(0, -14, ['A river. Test:', 'does it move?'], 22), 310, 190), g(child(ORG), 500, 290, 1), g(child(GRN, girl=True), 690, 290, 1), *[rect(x - 55, 500, 110, 50, '#8a93ab', 24) for x in (500, 690)], t(590, 588, 'tokens face down', 27), t(150, 540, 'the reader', 27))
save('setup.g1.2', head('Your score sheet'), table(60, 90, ['card', 'Asha', 'Ravi', 'fooled or fair'], [['1'], ['2'], ['3'], ['4'], ['5']], [110, 170, 170, 230], 62, 27), no(160, 530, 16), t(190, 540, 'the test was fooled', 28, INK, 'start'), yes(520, 530), t(550, 540, 'it was fair', 28, INK, 'start'))
save('setup.g1.3', head('Count the crosses'), box(60, 90, 680, 330), no(200, 190, 30, 10), t(290, 205, 'the test was fooled:', 34, INK, 'start'), q(680, 214, 64), yes(200, 320), t(290, 335, 'the test was fair:', 34, INK, 'start'), q(680, 344, 64), t(400, 500, 'Which things fooled the tests', 30), t(400, 540, 'most often?', 30))
LEAF = leafp(-60, 20, 0, 1.5) + line([(-60, 20), (-60, 90)], 8, f'stroke="{DGRN}"')
P4 = [(['stem with', 'a node'], stem(), 1), (['a leaf', 'alone'], LEAF, .95), (['cut piece', 'with an eye'], potcut(), 1.1), (['cut piece', 'with no eye'], potcut(1, False), 1.1)]
save('setup.p1.0', head('Which ones will start again?'), *[box(20 + 193 * k, 90, 181, 440) + g(b, 110 + 193 * k, 260, s) + tt(110 + 193 * k, 470, n, 25) for k, (n, b, s) in enumerate(P4)], lead(60, 400, 104, 324), t(62, 430, 'node', 25), lead(470, 360, 479, 226), t(470, 388, 'eye', 25))
save('setup.p1.1', desk, head('Water for two, a damp box for two'), g(glass(150, 190, .6), 130, 280), g(stem(1), 130, 330), g(glass(150, 190, .6), 320, 280), g(LEAF, 340, 300, .9), g(dabba(1.15), 600, 390), g(potcut(), 540, 388, .85), g(potcut(1, False), 665, 388, .85), g(rect(-140, -14, 280, 26, GREY, 8), 610, 320, 1, -8), t(130, 560, 'stem', 28), t(320, 560, 'leaf', 28), t(600, 560, 'lid a little open, in a cupboard', 26))
save('setup.p1.2', head('Your table'), table(30, 100, ['piece', 'day 1', 'day 3', 'day 6', 'day 10'], [['stem with node'], ['leaf alone'], ['potato with eye'], ['potato, no eye']], [240, 125, 125, 125, 125], 92, 27))
save('setup.p1.3', desk, head('Day 6: look closely and measure'), g(glass(190, 230, .6), 250, 240), g(stem(1.15), 250, 310), rect(390, 210, 46, 270, YEL, 4), *[line([(390, 480 - k * 24), (412 if k % 5 == 0 else 402, 480 - k * 24)], 3) for k in range(11)], g(lens(1.9), 590, 260), t(600, 540, 'magnifying glass', 27), t(412, 540, 'ruler', 27))
save('setup.p1.4', head('Day 10: two groups'), box(30, 100, 360, 300), box(410, 100, 360, 300), t(210, 150, 'started again', 31, DGRN), t(590, 150, 'didn\'t start again', 31, RED), q(210, 300, 90, GREY), q(590, 300, 90, GREY), *[tag(x, y, s, 26) for x, y, s in ((170, 460, 'stem with node'), (430, 460, 'leaf alone'), (260, 530, 'potato with eye'), (560, 530, 'potato, no eye'))])
S7 = [n for n, _ in SIGNS]
save('setup.c1.0', sheet('The seven signs and your ideas', ''.join(t(110, 140 + 60 * k, f'{k + 1}. {n}', 29, INK, 'start') for k, n in enumerate(S7)) + line([(400, 90), (400, 560)], 3) + t(565, 140, 'my ideas', 30, PUR) + ln(430, 700, 230, 320, 410, 500)))
save('setup.c1.1', head('Your faker'), dashed([(270, 120), (530, 120), (530, 520), (270, 520), (270, 120)], INK, 4), tt(400, 320, ['draw it', 'here'], 32, '#8f98ab'), *[box(*p, 190, 70) + line([(p[0] + (190 if p[0] < 300 else 0), p[1] + 35), (p[0] + (222 if p[0] < 300 else -32), p[1] + 35)], 4) for p in ((40, 110), (40, 220), (40, 330), (40, 440), (570, 140), (570, 270), (570, 400))], t(400, 570, 'one label for each sign it passes', 28))
save('setup.c1.2', head('Your sleeper'), dashed([(50, 110), (390, 110), (390, 540), (50, 540), (50, 110)], INK, 4), tt(220, 320, ['somebody real', 'who does', 'almost nothing'], 29, '#8f98ab'), *[rect(430, 108 + 62 * k, 40, 40, WHITE, 5) + t(490, 138 + 62 * k, n, 28, INK, 'start') for k, n in enumerate(S7)])
save('setup.c1.3', head('A test that catches the faker'), dashed([(90, 110), (330, 110), (330, 500), (90, 500), (90, 110)], INK, 4), tt(210, 290, ['the faker', 'you made'], 31, '#8f98ab'), g(lens(2.2), 560, 270), q(560, 300, 90), t(210, 560, 'your faker should fail', 27), t(590, 560, 'your sleeper should pass', 27))
need('flow.g1', [(['24 cards'], pile, .7), (['8 tokens'], token(0, -34, 'Passes', '#bfe3b0') + token(0, 34, 'Fails', '#f6b9ae'), 1), PP, PC])
# ================= game cards: card.g1.<item>; put on the cards with app/build/card_drawing.py (the same picture for the same being)
def cardpic(k, *b, bg=CREAM): save(f'card.g1.{k}', *b, bg=bg)
def gecko(x, y, s=1, rot=0): return g(path('M-60,0 C-130,10 -150,60 -210,40', w=30) + path('M-60,0 C-130,10 -150,60 -206,40', w=21, col='#c9ad84') + ''.join(line([(a, b), (a + c, b + d), (a + c + 20, b + d + e)], 22) + line([(a, b), (a + c, b + d), (a + c + 20, b + d + e)], 14, 'stroke="#c9ad84"') + ''.join(circ(a + c + 20 + u, b + d + e + v, 7, '#c9ad84') for u, v in ((16, 0), (10, e * .7), (-6, e * .9))) for a, b, c, d, e in ((40, -20, 20, -46, -14), (40, 20, 20, 46, 14), (-50, -16, -24, -46, -14), (-50, 16, -24, 46, 14))) + el(0, 0, 78, 30, '#c9ad84') + el(104, 0, 40, 28, '#c9ad84') + dot(118, -16, 7) + dot(118, 16, 7) + ''.join(dot(a, b, 6, '#8f7048') for a, b in ((-40, -6), (-10, 10), (20, -10), (44, 8))), x, y, s, rot)
def neem(x, y): return rect(x - 24, y, 48, 190, '#8a5a34', 4) + path(f'M{x},{y + 90} L{x + 130},{y + 30}', w=34) + path(f'M{x},{y + 90} L{x + 128},{y + 31}', w=26, col='#8a5a34') + el(x + 132, y + 29, 9, 18, '#f0d9a8', -25) + ''.join(circ(x + a, y + b, r, '#4f9a44') for a, b, r in ((-90, -20, 76), (70, -60, 78), (-20, -110, 90), (-10, -20, 70)))
cardpic(0, desk, g(candle(190, False), 400, 290, 1), g(flame(2.2), 400, 200))
cardpic(3, desk, g(glass(460, 320, .7), 400, 150), g(cube(110), 385, 400))
cardpic(4, desk, *[g(poly([(-60, -60), (40, -60), (20, -20), (44, 14), (20, 60), (-60, 60)], '#eaf3fa') + poly([(-60, -60), (-30, -90), (70, -90), (40, -60)], WHITE), 280, 340, 1.5), g(poly([(60, -60), (-28, -60), (-48, -20), (-24, 14), (-48, 60), (60, 60)], '#eaf3fa') + poly([(60, -60), (90, -90), (90, 30), (60, 60)], '#c6d7e6') + poly([(60, -60), (90, -90), (2, -90), (-28, -60)], WHITE), 510, 340, 1.5)])
cardpic(5, '<rect y="470" width="800" height="140" fill="#a9c77a"/>', g(mule(2.1), 365, 322), bg='#dff0fa')
cardpic(6, g(path('M0,0 C-60,-60 -70,-130 0,-150 C70,-130 60,-60 0,0Z', '#f4a6c0'), 600, 560, 1.3), g(path('M0,0 C-60,-60 -70,-130 0,-150 C70,-130 60,-60 0,0Z', '#f4a6c0'), 600, 560, 1.3, -50), g(path('M0,0 C-60,-60 -70,-130 0,-150 C70,-130 60,-60 0,0Z', '#f4a6c0'), 600, 560, 1.3, 50), circ(600, 545, 46, YEL), g(bee(3.3), 340, 270), bg='#dff0e4')
cardpic(7, desk, g(jar(3, 6), 400, 330))
cardpic(9, g(path('M0,-170 C60,-150 74,-40 60,60 C50,140 20,176 0,176 C-20,176 -50,140 -60,60 C-74,-40 -60,-150 0,-170Z', '#9a6b3e') + path('M0,-150 C-12,-60 -12,80 0,160', w=12, col='#5f3d1f') + path('M-40,-60 Q-46,20 -34,90 M40,-60 Q46,20 34,90', w=5, col='#7a5230'), 400, 300, 1.25, 62), '<ellipse cx="400" cy="450" rx="250" ry="24" fill="#e6d7b8"/>')
cardpic(10, '<rect y="390" width="800" height="220" fill="#d9b98a"/>', rect(620, -10, 200, 400, '#c9dbe6', 0), g(vac(2.9), 320, 430), *[path(f'M{x},400 q-16,30 0,60', w=7, col='#8f98ab') for x in (60, 30)])
cardpic(12, desk, g(fridge(1.9), 400, 300))
cardpic(13, '<rect y="480" width="800" height="130" fill="#d9a566"/>', rect(540, 70, 190, 240, '#bfe3f5', 4), line([(635, 70), (635, 310)], 6), line([(540, 190), (730, 190)], 6), g(child(BLU), 320, 300, 1.7), bg='#e3eef4')
cardpic(14, *[line([(0, y), (800, y)], 4, 'stroke="#cbbfa6"') for y in (110, 250, 390, 530)], *[line([(x + (70 if k % 2 else 0), 110 + 140 * k - 140), (x + (70 if k % 2 else 0), 110 + 140 * k)], 4, 'stroke="#cbbfa6"') for k in range(5) for x in range(60, 800, 180)], gecko(420, 310, 1.6, -24), bg='#eadfc8')
cardpic(15, desk, g(tumbler(.8, '#f9d9b0'), 400, 300, 1.9), *[path(f'M{x},230 q-16,-22 0,-44 t0,-44', w=7, col='#9aa3b5') for x in (360, 400, 440)])
cardpic(16, desk, g(glass(330, 320, .75), 400, 150), g(cube(100, BEET), 390, 405).replace('fill="#ffffff"', 'fill="#b04a78"').replace('fill="#c6d7e6"', 'fill="#6e1740"'), *[g(cube(40, '#eef8fd'), x, 250) for x in (320, 470)])
cardpic(17, desk, g(path('M-150,-60 L150,-60 L136,90 L-136,90Z', STEEL) + rect(146, -46, 150, 22, '#4a4f60', 10) + el(0, -60, 150, 34, '#dfeaf2'), 300, 400), *[path(f'M{x},310 q-16,-24 0,-48 t0,-48', w=7, col='#9aa3b5') for x in (230, 300, 370)], g(cube(90, BEET), 640, 420).replace('fill="#ffffff"', 'fill="#b04a78"').replace('fill="#c6d7e6"', 'fill="#6e1740"'))
cardpic(18, g(virus(3.6), 400, 300))
cardpic(19, '<rect width="800" height="600" fill="#fffdf5"/>', g(bact(s=3.3), 440, 300))
cardpic(20, '<rect y="470" width="800" height="140" fill="#6b4630"/>', *[rect(x - 12, 250, 24, 230, '#4a2f1e', 3) + poly([(x - 80, 340), (x, 90), (x + 80, 340)], c) for x, c in ((90, '#2f6a3a'), (250, '#2f6a3a'), (420, '#54603a'), (590, '#54452e'), (730, '#54452e'))], *[g(flame(s), x, y) for x, y, s in ((380, 440, 2.6), (480, 420, 3.2), (590, 430, 3.6), (700, 430, 3.2), (770, 450, 2.6), (640, 250, 2), (730, 230, 1.8))], *[circ(x, y, r, '#8f8a88') for x, y, r in ((560, 60, 46), (640, 40, 60), (730, 70, 50))], bg='#f4d3a8')
cardpic(22, '<rect width="800" height="600" fill="#e3ecd2"/>', *[line([(x, 600), (x + d, 470)], 12, f'stroke="{DGRN}"') + leafp(x + d, 480, -60, .7) + leafp(x + d, 510, 200, .6) for x, d in ((60, 20), (160, -10), (270, 16), (560, -14), (660, 20), (750, -10))], g(path('M-120,60 C-150,-60 -60,-110 20,-100 C120,-90 160,-20 130,60 C60,96 -60,96 -120,60Z', '#c9a777') + ''.join(path(f'M{a},-{84 - abs(k - 1.5) * 10:.0f} Q{a + 16},0 {a},80', w=6, col='#8f6f44') for k, a in enumerate((-66, -14, 38, 88))) + path('M-96,20 q20,14 40,0 M-40,40 q20,14 40,0 M30,40 q20,14 40,0', w=6, col='#8f6f44'), 400, 280, 1.3))
cardpic(23, '<rect y="500" width="800" height="110" fill="#c9a97a"/>', neem(360, 320), bg='#dff0fa')

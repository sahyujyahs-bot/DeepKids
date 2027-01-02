"""The pictures of sci.what-is-life.signs-of-life.L2: opening, cards, steps, flashcards, game cards, worksheets and story.
python3 app/build/drawings_py/rw_signs_of_life_L2.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: pale blue water = clear chuna water, white water = milky, purple cloud = carbon dioxide."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, sun
from l5_two_strands import big
from people_scene import person as figure
O = sys.argv[1]
SKIN, HAIR, GRN, DGRN, STEEL, WOOD, CLOTH, CLEAR, MILK, RED, CO, OX, BRN = '#a86f48', '#2a2330', '#6fae4a', '#3f7d3a', '#c9ced8', '#dcb27e', '#8fb8e0', '#cfeaf7', '#ffffff', '#d23c2a', '#8a5bb8', '#2f8fd0', '#8a5a35'
def save(k, *b, title=None, bg=None): open(f'{O}/{k}.svg', 'w').write(wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + ''.join(b) + (t(400, 50, title, 34 if len(title) < 38 else 29) if title else '')))
def t(x, y, s, z=28, c=INK, a='middle'): return big(x, y, s, z, c, a)
def st(d, w=5, c=INK, f='none'): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ar(x1, y1, x2, y2, c=RED, w=7, h=20):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: f'{x2 - h * math.cos(a + d):.0f},{y2 - h * math.sin(a + d):.0f}'
    return st(f'M{x1},{y1} L{x2},{y2} M{p(.6)} L{x2},{y2} L{p(-.6)}', w, c)
def table(y=450, f=WOOD): return f'<rect x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>' + st(f'M0,{y} L800,{y}', 4)
def name(x, y, s, x2, y2, z=27): return st(f'M{x},{y + (10 if y2 > y else -28)} L{x2},{y2}', 3) + t(x, y, s, z)
# ---------- people
def person(x, y, shirt='#e8743b', hair='short', s=1, mouth='smile', shut=False, skin=SKIN):  # middle of the head at x, y
    b = (el(-46, 44, 13, 44, HAIR) + el(46, 44, 13, 44, HAIR) if hair == 'plait' else circ(36, -40, 20, '#d5d5dc') if hair == 'grey' else '')
    b += path('M-66,160 Q-66,64 0,64 Q66,64 66,160 Z', shirt) + rect(-14, 34, 28, 34, skin, 6) + circ(0, 0, 48, skin)
    b += path('M-48,-2 Q-50,-56 0,-56 Q50,-56 48,-2 Q30,-30 0,-30 Q-30,-30 -48,-2 Z', '#d5d5dc' if hair == 'grey' else HAIR)
    b += (st('M-22,4 Q-16,9 -10,4 M10,4 Q16,9 22,4', 4) if shut else dot(-16, 2, 5) + dot(16, 2, 5))
    b += st('M-14,20 Q0,32 14,20', 4) if mouth == 'smile' else circ(0, 24, 8, '#7a2f2a')
    return g(b, x, y, s)
def hand(x, y, rot=0, s=1): return g(rect(-26, 40, 52, 120, SKIN, 20) + el(0, 22, 36, 34, SKIN) + rect(-36, -36, 20, 56, SKIN, 10) + rect(16, -36, 20, 56, SKIN, 10), x, y, s, rot)
def puff(x, y, s=1, c=CO): return g(f'<path d="M-50,10 C-70,-20 -30,-44 -10,-28 C10,-52 54,-36 46,-8 C70,10 40,36 14,24 C-8,42 -46,34 -50,10Z" fill="{c}" opacity=".35"/>' + ''.join(dot(a, b, 6, c) for a, b in ((-26, -6), (4, -16), (26, 4), (-4, 12))), x, y, s)
# ---------- things of the chuna water test
def glass(x, y, look='clear', s=1, straw=False, fill=.62):  # bottom middle at x, y; 100 wide, 130 high
    c = {'clear': CLEAR, 'milk': MILK}.get(look); h = 126 * fill; w = 34 + 13 * fill
    b = path('M-50,-130 L-36,0 L36,0 L50,-130', '#f4fbff')
    if c: b += path(f'M{-w:.0f},{-h:.0f} L-35,-3 L35,-3 L{w:.0f},{-h:.0f} Z', c, 3)
    if look == 'milk': b += st(f'M{-w + 3:.0f},{-h:.0f} L{w - 3:.0f},{-h:.0f}', 7, '#d9d9d2') + ''.join(dot(a, d, 2.5, '#b9b9b0') for a, d in ((-18, -20), (8, -34), (20, -14), (-6, -54), (-24, -48), (24, -52)))
    if look == '?': b += t(0, -42, '?', 64, RED)
    if straw: b += st('M6,-16 L46,-190', 13) + st('M6,-16 L46,-190', 7, RED)
    return g(b, x, y, s)
def moong(x, y, s=1, tail=False, f='#7fa23a', rot=0): return g((st('M14,6 C34,10 30,30 48,30', 11) + st('M14,6 C34,10 30,30 48,30', 6, '#fffdf2') if tail else '') + el(0, 0, 19, 14, f) + st('M-6,-3 L5,-3', 4, '#fffdf2'), x, y, s, rot)
def heap(x, y, w, n, seed=1, s=.8, rows=2, tail=False):
    R = random.Random(seed); return ''.join(moong(x - w / 2 + w * (k + .5) / n + R.uniform(-3, 3), y - r * 18 + R.uniform(-3, 3), s, tail and k % 3 == 1, rot=R.uniform(-30, 30)) for r in range(rows) for k in range(n))
def dabba(x, y, moongs=False, look='clear', lid=True, s=1, glassy=True, cloth=True):  # cut open so that the inside shows; bottom middle at x, y; 280 wide
    b = rect(-140, -190, 280, 190, '#f2f4f8', 10)
    if cloth: b += path('M-134,-24 Q-100,-34 -66,-24 T2,-24 T70,-24 T134,-24 L134,-5 L-134,-5 Z', CLOTH, 3)
    if moongs: b += heap(-88, -36, 84, 4, 3) + heap(88, -36, 84, 4, 5)
    if glassy: b += glass(0, -26, look, .92)
    b += st('M-140,-190 L-140,-6 Q-140,0 -130,0 L130,0 Q140,0 140,-6 L140,-190', 12) + st('M-140,-188 L-140,-6 Q-140,0 -130,0 L130,0 Q140,0 140,-6 L140,-188', 5, STEEL)
    if lid: b += rect(-152, -216, 304, 34, STEEL, 8) + rect(-26, -232, 52, 18, STEEL, 6)
    return g(b, x, y, s)
def shut(x, y, s=1): return g(rect(-120, -150, 240, 150, STEEL, 12) + st('M-84,-120 L-84,-30', 8, '#eef1f6') + rect(-132, -176, 264, 34, STEEL, 8) + rect(-24, -192, 48, 18, STEEL, 6), x, y, s)
def bowl(x, y, f, s=1, body=STEEL): return g(path('M-100,-60 Q-94,30 -40,34 L40,34 Q94,30 100,-60Z', body) + el(0, -60, 100, 24, f), x, y, s)
def jug(x, y, s=1, chuna=True, plate=True):
    return g(path('M-76,-230 L-70,0 L70,0 L76,-230', '#f4fbff') + path('M-74,-190 L-68,-4 L68,-4 L74,-190 Z', CLEAR, 3) + (path('M-69,-30 Q-30,-42 0,-32 T69,-30 L68,-4 L-68,-4 Z', '#ffffff', 3) if chuna else '') + st('M76,-190 C130,-190 126,-70 72,-70', 9) + (el(0, -234, 104, 14, STEEL) if plate else ''), x, y, s)
def clock(x, y, r, words): return circ(x, y, r, '#fff') + st(f'M{x},{y} L{x},{y - r * .7} M{x},{y} L{x + r * .5},{y}', 7) + dot(x, y, 7) + ''.join(dot(x + r * .84 * math.cos(k * math.pi / 6), y + r * .84 * math.sin(k * math.pi / 6), 4) for k in range(12)) + t(x, y + r + 38, words, 28)
def cloth(x, y, c=CLOTH, s=1): return g(path('M-80,-40 Q-20,-54 76,-42 Q84,0 78,42 Q0,54 -80,42 Q-88,0 -80,-40Z', c) + st('M-60,-20 Q0,-30 58,-20 M-60,20 Q0,10 58,20', 3, '#ffffff'), x, y, s)
def straw(x, y, rot=0): return g(rect(-90, -7, 180, 14, RED, 4) + ''.join(rect(-70 + 40 * k, -7, 14, 14, '#fff', 0) for k in range(4)), x, y, 1, rot)
def paper(x, y, w, h, body='', rot=0): return g(rect(-w / 2, -h / 2, w, h, '#fff', 4) + body, x, y, 1, rot)
def pencil(x, y, rot=0, s=1): return g(rect(-80, -9, 130, 18, '#f2c14e', 2) + poly([(50, -9), (82, 0), (50, 9)], '#f6dfb8') + poly([(72, -3), (82, 0), (72, 3)], INK) + rect(-94, -9, 16, 18, '#e98a9a', 3), x, y, s, rot)
def phone(x, y, s=1, body=''): return g(rect(-46, -84, 92, 168, '#3a3f52', 14) + rect(-37, -66, 74, 126, '#bfe3f5', 4) + body, x, y, s)
def things(k, items):  # the things-needed picture: (drawing at 0,0, name)
    n = len(items); cols = 4 if n > 6 else 3; rows = math.ceil(n / cols); W, H = 800 / cols, 560 / rows; b = ''
    for j, (d, nm) in enumerate(items):
        inrow = min(cols, n - j // cols * cols); x = 400 + (j % cols - (inrow - 1) / 2) * W; y = 20 + (j // cols) * H + H * .43
        b += g(d, x, y, min(1, H / 250)) + ''.join(t(x, y + H * .42 + 27 * q, s, 25 if cols < 4 else 23) for q, s in enumerate(nm.split('|')))
    save(k, b)
# ---------- plants and animals
def lf(x, y, s=1, rot=0, f=GRN): return g(path('M0,0 C18,-34 62,-40 96,-4 C62,30 20,30 0,0Z', f) + st('M6,-2 L78,-4', 3, DGRN), x, y, s, rot)
def potplant(x, y, side=1, s=1):  # money plant; all leaves face side (1 right, -1 left)
    b = st('M0,0 C-6,-60 8,-120 0,-200', 9, DGRN) + ''.join(lf(0, yy, sc, rr) for yy, sc, rr in ((-40, .9, -8), (-84, 1, -20), (-128, 1, -6), (-168, .9, -26), (-200, .8, -40)))
    return g(f'<g transform="scale({side} 1)">{b}</g>' + path('M-62,0 L62,0 L48,90 L-48,90Z', '#c9653d') + rect(-70, -12, 140, 24, '#d97a4e', 5), x, y, s)
def potato(x, y, s=1, shoots=(), old=False):  # shoots: paths starting on the potato
    b = ''.join(st(p, 20) + st(p, 12, '#fbf6dc') for p in shoots) + path('M-90,10 C-100,-50 -30,-66 20,-58 C80,-54 104,-14 92,24 C80,66 -70,70 -90,10Z', '#c49a62')
    b += ''.join(el(a, d, 7, 4, '#7d5a34') for a, d in ((-50, -10), (0, -30), (44, 4), (-14, 30), (58, -28))) + (st('M-70,16 Q-50,26 -34,14 M10,10 Q30,20 44,40 M-20,-46 Q0,-40 16,-46', 3, '#7d5a34') if old else '')
    return g(b, x, y, s)
def ant(x, y, s=1, rot=0, grain=False): return g(st('M-10,0 L-26,-30 M0,0 L0,-32 M10,0 L28,-28 M-10,0 L-26,30 M0,0 L0,32 M10,0 L28,28 M44,-6 L64,-24 M44,6 L64,22', 4) + el(-34, 0, 24, 15, '#4a3029') + el(0, 0, 14, 10, '#4a3029') + circ(34, 0, 14, '#4a3029') + (rect(60, -9, 18, 18, '#fff', 3) if grain else ''), x, y, s, rot)
def goat(x, y, s=1): return g(''.join(rect(a, 20, 12, 52, '#f2e8d8', 4) for a in (-44, -26, 18, 36)) + el(0, 0, 62, 34, '#f2e8d8') + path('M40,-10 L62,-52 L92,-44 L104,-16 L72,-12 L58,12Z', '#f2e8d8') + st('M66,-50 Q56,-80 38,-78', 7, BRN) + el(58, -42, 16, 7, '#d9c3a0', 30) + dot(80, -34, 4) + st('M-60,-8 L-76,-22', 7), x, y, s)
def hen(x, y, s=1): return g(path('M-76,-52 C-60,-10 -30,-20 0,-22 C20,-26 26,-66 50,-66 C74,-66 76,-36 62,-20 C66,30 30,50 -10,48 C-56,46 -78,0 -76,-52Z', '#b8653a') + poly([(70, -50), (90, -42), (68, -36)], '#f2b63c') + path('M40,-66 Q42,-84 52,-74 Q60,-88 66,-64Z', RED, 3) + dot(58, -50, 4) + st('M-6,48 L-6,72 M14,46 L14,72', 5, '#d98a2a') + st('M-30,2 Q-4,24 24,2', 4, '#7d3f22'), x, y, s)
def chick(x, y, s=1): return g(circ(0, 0, 17, '#f7d34a') + circ(14, -18, 11, '#f7d34a') + poly([(24, -20), (34, -16), (24, -13)], '#e8743b') + dot(16, -20, 2.5) + st('M-4,16 L-4,28 M6,16 L6,28', 3, '#e8743b'), x, y, s)
def crow(x, y, s=1): return g(path('M-10,-6 C-30,-70 -70,-86 -96,-80 C-90,-40 -60,0 -14,10Z', '#3a3f4f') + path('M6,-8 C20,-72 56,-92 88,-88 C84,-46 50,0 14,10Z', '#3a3f4f') + el(4, 6, 56, 19, '#23242f', -6) + circ(58, -6, 17, '#23242f') + poly([(72, -12), (98, -4), (72, 2)], '#4b5162') + dot(62, -10, 3.5, '#fff') + poly([(-46, 4), (-88, 4), (-84, 24), (-48, 18)], '#23242f'), x, y, s)
def catface(x, y, s=1): return g(poly([(-46, -20), (-42, -72), (-8, -44)], '#b9a58a') + poly([(46, -20), (42, -72), (8, -44)], '#b9a58a') + circ(0, 0, 50, '#b9a58a') + el(-18, -4, 7, 9, '#3f7d3a') + el(18, -4, 7, 9, '#3f7d3a') + poly([(-6, 12), (6, 12), (0, 20)], '#e98a9a') + st('M0,20 Q-8,30 -16,24 M0,20 Q8,30 16,24 M-30,14 L-64,8 M-30,20 L-64,24 M30,14 L64,8 M30,20 L64,24', 3), x, y, s)
def bell(x, y): return path(f'M{x - 30},{y + 24} Q{x - 24},{y - 34} {x},{y - 36} Q{x + 24},{y - 34} {x + 30},{y + 24}Z', '#f2c14e') + circ(x, y + 30, 8, '#c98a2a')
def sprout(x, y, h, leaves=2): return st(f'M{x},{y} L{x},{y - h}', 7, DGRN) + ''.join(lf(x, y - h * (1 - .35 * k), .42, r) for k in range(leaves) for r in (-30, 210)) 
def car(x, y, s=1): return g(path('M-120,20 L-120,-16 Q-118,-28 -100,-30 L-66,-34 L-36,-72 L40,-72 L72,-34 L108,-26 Q122,-22 122,0 L122,20Z', '#e0503a') + path('M-52,-36 L-28,-62 L-2,-62 L-2,-36Z', '#bfe3f5', 3) + path('M8,-36 L8,-62 L34,-62 L56,-36Z', '#bfe3f5', 3) + circ(-64, 24, 26, '#3a3f52') + circ(66, 24, 26, '#3a3f52') + circ(-64, 24, 10, STEEL) + circ(66, 24, 10, STEEL), x, y, s)
def cloud(x, y, s=1): return g(path('M-90,40 C-130,40 -130,-14 -86,-14 C-84,-62 -14,-74 4,-36 C34,-62 86,-40 78,-6 C120,-4 116,40 84,40Z', '#eef4fa'), x, y, s)
def fan(x, y, s=1): return g(st('M0,-60 L0,-16', 9) + el(-76, 0, 70, 12, '#c9a06a', 4) + el(76, 0, 70, 12, '#c9a06a', -4) + el(0, 0, 26, 18, STEEL), x, y, s)
def seven(k, title='The seven signs of life'):
    b = ''; cell = [('eat', goat(-14, 6, .9) + st('M62,64 L62,34 M74,64 L78,30 M86,64 L96,36', 6, GRN)), ('breathe', person(-30, 6, s=.72, mouth='o') + puff(52, 20, .6)),
        ('grow', sprout(-56, 62, 34, 1) + sprout(0, 62, 74) + sprout(58, 62, 118)), ('move', crow(0, 20, .9)), ('sense', catface(-34, 16, .84) + bell(58, 0) + st('M22,-14 Q12,2 22,18', 4, RED)),
        ('get rid of waste', person(0, 6, s=.72, shirt='#3f8fb0') + ''.join(path(f'M{a},{d} q-9,16 0,18 q9,-2 0,-18Z', '#7cc4ee', 3) for a, d in ((-46, -34), (46, -38), (-52, 6), (52, 4)))), ('have young', hen(-34, -4, .72) + chick(34, 36, .8) + chick(70, 40, .8))]
    for j, (n, d) in enumerate(cell):
        x = (106 + 196 * j) if j < 4 else (155 + 245 * (j - 4)); y = 190 if j < 4 else 446
        b += rect(x - 92, y - 104, 184, 226, '#ffffff', 14) + f'<svg x="{x - 90}" y="{y - 100}" width="180" height="180" viewBox="-100 -100 200 200">{d}</svg>' + t(x, y + 108, n, 27 if len(n) < 11 else 22)
    save(k, b, title=title)
# ========== opening
save('hook', table(400), bowl(180, 420, '#7fa23a', 1.2), heap(180, 346, 180, 7, 2, .9, 2, True), car(590, 410, 1.15), st('M370,380 L430,380 M356,410 L430,410 M370,440 L430,440', 7, '#9aa3b5'), ar(706, 340, 776, 340), t(195, 540, 'moong sprouts, lying still', 28), t(590, 540, 'a toy car, pushed', 29))
# ========== cards
seven('expl.0.0')
save('expl.1.0', person(400, 200, '#3f8fb0', s=1.9, mouth='o'), ar(130, 200, 290, 216, OX), t(130, 150, 'air goes in,', 29, OX), t(130, 184, 'with oxygen', 29, OX), ar(500, 250, 610, 280, CO), puff(690, 290, 1.1), t(660, 190, 'carbon dioxide', 29, CO), t(660, 224, 'comes out', 29, CO), circ(400, 440, 56, '#fff'), t(400, 434, 'food', 27), t(400, 462, 'you ate', 23), ar(250, 520, 180, 520, GRN), ar(550, 520, 596, 520, GRN), t(110, 500, 'running,', 27), t(110, 532, 'growing', 27), t(700, 500, 'thinking,', 26), t(700, 532, 'keeping warm', 26), title='Oxygen gets the energy out of your food')
def two(k, a, b, na, nb, s=2.1, straw2=False, title=None, dark=False): save(k, rect(60, 90, 680, 360, '#2c3050', 8) if dark else '', table(440), glass(240, 470, a, s), glass(560, 470, b, s, straw2), t(240, 530, na, 30), t(560, 530, nb, 30), title=title)
two('expl.1.1', 'clear', 'milk', 'before: clear', 'after: milky', title='Chuna water, when you blow into it', dark=True)
def leafcut(k, extra=''): save(k, sun(110, 120, 46), path('M220,330 C280,150 560,130 700,280 C590,450 330,470 220,330Z', GRN), st('M130,420 C170,380 200,350 232,330 L660,288 M360,316 L400,230 M470,306 L516,222 M380,314 L440,388 M500,304 L560,366', 7, DGRN), ar(170, 170, 300, 240, '#f2a516', 9), t(110, 222, 'sunlight', 29), ar(90, 520, 170, 424, OX, 9), t(150, 558, 'water from the roots', 29, OX, 'middle'), ar(620, 120, 560, 196, CO, 9), t(600, 102, 'carbon dioxide from the air', 28, CO), rect(390, 270, 150, 52, '#fff3b0', 20), t(465, 306, 'food', 32), ar(640, 370, 700, 440, '#3aa08f', 9), t(620, 478, 'oxygen, left over', 29, '#2b7d70'), title='A green leaf makes food')
leafcut('expl.2.0')
def win(x, w=130): return rect(x, 110, w, 300, '#cfeaf7', 4) + st(f'M{x + w / 2},110 L{x + w / 2},410 M{x},260 L{x + w},260', 6, '#fff') + rect(x - 8, 404, w + 16, 18, BRN, 4)
save('expl.3.0', table(480), win(20), win(426), potplant(270, 390, 1), potplant(674, 390, -1), t(200, 550, 'the day you turn the pot', 27), t(600, 550, 'some days later', 27), st('M404,90 L404,580', 3, '#b9c3d3'), title='The leaves turn back to the window')
def ticks(k):
    rows = ['eats', 'breathes', 'grows', 'moves', 'senses', 'gets rid of waste', 'has young']; yes = [(3,), (2, 3), (4,), tuple(range(7))]; X = [330, 455, 580, 705]; b = rect(20, 70, 760, 515, '#fff', 8)
    b += g(car(0, 0, .42), 330, 115) + g(cloud(0, 0, .46), 455, 112) + phone(580, 116, .46) + crow(700, 122, .5) + ''.join(t(x, 180, n, 25) for x, n in zip(X, ('toy car', 'cloud', 'phone', 'crow')))
    for r, n in enumerate(rows):
        y = 222 + r * 53; b += st(f'M20,{y - 28} L780,{y - 28}', 2, '#b9c3d3') + t(40, y + 9, n, 26, a='start') + ''.join((st(f'M{x - 15},{y} l11,13 l21,-27', 7, '#2c8a3c') if r in yes[c] else st(f'M{x - 10},{y} L{x + 10},{y}', 5, '#c3c9d4')) for c, x in enumerate(X))
    save(k, b, title='Which signs does each one show?')
ticks('expl.4.0')
save('expl.5.0', path('M150,330 C140,180 300,120 390,170 C400,260 400,380 380,470 C280,510 160,470 150,330Z', '#f5e9b8'), path('M650,330 C660,180 500,120 410,170 C400,260 400,380 420,470 C520,510 640,470 650,330Z', '#f5e9b8'), st('M150,330 C140,180 300,120 390,170 M380,470 C280,510 160,470 150,330 M650,330 C660,180 500,120 410,170 M420,470 C520,510 640,470 650,330', 16, '#7fa23a'), path('M392,250 C372,214 350,206 330,214 C336,240 360,262 390,266Z', '#dff0b0'), path('M396,250 C392,210 404,190 424,186 C428,214 420,240 404,258Z', '#dff0b0'), st('M396,262 C400,300 396,330 410,360', 17), st('M396,262 C400,300 396,330 410,360', 10, '#fffdf2'), name(250, 102, 'tiny leaves', 350, 226), name(560, 102, 'tiny root', 412, 340), t(262, 380, 'packed', 29), t(262, 414, 'food', 29), t(535, 380, 'packed', 29), t(535, 414, 'food', 29), name(660, 556, 'thin coat', 636, 420), t(300, 556, 'drawn very big', 25), title='A moong seed, opened into its two halves')
save('expl.5.1', table(430), el(150, 400, 52, 38, '#7fa23a'), st('M136,390 L162,390', 7, '#fffdf2'), el(400, 380, 76, 56, '#93b54a'), st('M380,366 L416,366', 9, '#fffdf2'), st('M690,390 C740,400 720,440 766,420', 22), st('M690,390 C740,400 720,440 766,420', 14, '#fffdf2'), el(640, 380, 78, 58, '#93b54a'), st('M620,366 L656,366', 9, '#fffdf2'), ar(226, 372, 296, 372), ar(494, 372, 548, 372), t(150, 490, 'dry', 30), t(400, 490, 'after a night', 30), t(400, 524, 'in water: fat', 30), t(655, 490, 'a day later:', 30), t(655, 524, 'a white root', 30), title='Water wakes the seed up')
def boll(x, y, s=1): return g(st('M0,120 C-6,60 4,30 0,10', 9, BRN) + lf(0, 90, .8, -24) + lf(0, 70, .8, 200) + circ(-26, -14, 30, '#fff') + circ(26, -14, 30, '#fff') + circ(0, -40, 30, '#fff') + circ(0, 2, 28, '#fff') + st('M-40,22 L-20,8 M40,22 L20,8 M0,38 L0,20', 7, BRN), x, y, s)
def shirt(x, y, s=1): return g(path('M-40,-90 Q0,-66 40,-90 L110,-54 L86,0 L60,-14 L60,100 L-60,100 L-60,-14 L-86,0 L-110,-54Z', '#8fc4e8') + st('M0,-74 L0,98', 3) + ''.join(dot(0, a, 5) for a in (-40, 0, 40, 76)), x, y, s)
def thread(x, y, s=1): return g(rect(-46, -62, 92, 18, WOOD, 4) + rect(-36, -44, 72, 88, '#fff', 4) + ''.join(st(f'M-34,{-34 + 14 * k} L34,{-28 + 14 * k}', 2, '#9aa3b5') for k in range(6)) + rect(-46, 44, 92, 18, WOOD, 4) + st('M34,36 C70,50 60,90 96,84', 4), x, y, s)
save('expl.6.0', boll(140, 270, 1.3), ar(240, 280, 300, 280), thread(390, 280, 1.1), ar(486, 280, 546, 280), shirt(670, 280, 1), t(140, 500, 'cotton plant:', 29), t(140, 534, 'alive', 29, DGRN), t(390, 500, 'thread: not', 29), t(390, 534, 'alive now', 29), t(670, 500, 'shirt: not', 29), t(670, 534, 'alive now', 29), title='Once alive')
def chair(x, y, s=1): return g(st('M-50,-120 L-50,100 M50,0 L50,100 M-50,-120 L-50,0', 15, BRN) + rect(-58, -12, 116, 22, '#b57a45', 4) + rect(-58, -120, 18, 120, '#b57a45', 3), x, y, s)
def stone(x, y, s=1): return g(path('M-76,40 C-96,0 -50,-50 0,-46 C50,-52 92,-10 76,40Z', '#9aa3b5') + st('M-30,-14 Q-10,-24 10,-14', 4), x, y, s)
save('expl.6.1', *[rect(20 + 258 * k, 90, 244, 470, c, 14) for k, c in enumerate(('#e4f3d8', '#f6ead0', '#e6eaf2'))], potplant(142, 380, 1, .9), chair(400, 370, 1.2), stone(658, 410, 1.1), *[t(142 + 258 * k, 138, n, 31) for k, n in enumerate(('alive', 'once alive', 'never alive'))], *[t(142 + 258 * k, 530, n, 26) for k, n in enumerate(('a money plant', 'a wooden chair', 'a stone'))], title='Three groups, not two')
def bact(x, y, s=1, rot=0): return g(rect(-34, -13, 68, 26, '#c98ab8', 13), x, y, s, rot)
save('expl.7.0', table(470), bowl(190, 420, '#fffdf5', 1.3), circ(560, 290, 200, '#fffdf5'), dashed([(250, 336), (372, 216)]), dashed([(250, 350), (420, 430)]), *[bact(a, b, .9, r) for a, b, r in ((470, 200, 20), (532, 222, 20), (620, 170, -40), (650, 300, 70), (560, 320, -10), (460, 340, 50), (596, 400, 10), (662, 420, 10), (500, 430, -30))], t(190, 540, 'a katori of curd', 29), t(560, 540, 'a speck of it, made very big', 29), name(180, 190, 'bacteria', 440, 192), title='Who lives in curd?')
save('expl.7.1', bact(90, 300, 1.3), ar(160, 300, 208, 300), rect(224, 283, 118, 34, '#c98ab8', 17), st('M283,284 L283,316', 5), ar(374, 300, 422, 300), bact(490, 250, 1.3), bact(490, 350, 1.3), ar(560, 300, 608, 300), *[bact(686, 170 + 86 * k, 1.3) for k in range(4)], t(90, 400, 'one', 30), t(283, 400, 'splitting', 30), t(490, 430, 'two', 30), t(686, 500, 'four', 30), title='One becomes two, and two become four')
def tendril(x, kind):
    b = st(f'M{x - 80},520 C{x - 84},400 {x - 70},260 {x - 76},130', 10, DGRN) + lf(x - 78, 430, .9, 200) + lf(x - 74, 230, .9, 190); s = st(f'M{x + 50},110 L{x + 50},520', 6, '#c98a2a')
    d = {'near': f'M{x - 74},330 C{x - 40},300 {x - 20},300 {x + 14},310', 'touch': f'M{x - 74},330 C{x - 40},290 {x},290 {x + 50},306', 'coil': f'M{x - 74},330 C{x - 40},290 {x},280 {x + 30},300 C{x + 70},316 {x + 70},330 {x + 30},330 C{x + 26},346 {x + 70},340 {x + 70},356 C{x + 66},366 {x + 30},360 {x + 32},374 C{x + 40},386 {x + 66},378 {x + 68},388'}[kind]
    return b + s + st(d, 6, GRN)
save('expl.8.0', tendril(150, 'near'), tendril(410, 'touch'), tendril(670, 'coil'), t(150, 568, 'no touch yet', 27), t(410, 568, 'it touches', 27), t(670, 568, 'it curls round', 27), name(240, 92, 'string', 202, 130, 26), title='A karela tendril meets a string')
# ========== flashcards
save('term.2', person(230, 260, '#e8743b', 'plait', 1.9, 'o'), ar(340, 306, 440, 320, CO), puff(580, 320, 2), t(580, 190, 'carbon dioxide', 32, CO), t(580, 470, 'You can\'t see it.', 29), t(580, 506, 'The dots only show where it is.', 24))
save('term.4', person(190, 250, '#3f8fb0', s=1.5), *[path(f'M{a},{b} q-12,22 0,25 q12,-3 0,-25Z', '#7cc4ee', 3) for a, b in ((110, 190), (266, 186), (100, 250), (276, 250))], t(190, 540, 'sweat', 30), potplant(570, 400, 1, 1.05), sun(740, 110, 36), *[circ(a, b, 12, '#d8f2ec') for a, b in ((700, 250), (724, 200), (696, 150), (640, 130))], name(520, 120, 'oxygen, left over', 628, 132, 27), t(570, 540, 'a leaf in sunlight', 30))
two('term.6', 'clear', 'milk', 'before blowing', 'after blowing', dark=True)
def pair(k, looks=('clear', 'clear'), lid=True, title=None, m=(True, False), nm=('with sprouts', 'with only the cloth'), extra='', s=1.15): save(k, table(440), dabba(210, 460, m[0], looks[0], lid, s), dabba(590, 460, m[1], looks[1], lid, s), t(210, 520, nm[0], 30), t(590, 520, nm[1], 30), extra, title=title)
pair('term.7', title='Only one thing is different')
save('term.8', circ(400, 300, 230, '#fffdf5'), *[bact(a, b, 1.5, r) for a, b, r in ((320, 200, 20), (470, 180, -30), (300, 330, 60), (430, 300, -10), (540, 340, 50), (380, 440, 10))], t(400, 570, 'bacteria, made very big', 29))
# ========== experiment 1
def night(k, cup): save(k, table(450), bowl(210, 440, '#cfeaf7', 1.3), heap(210, 372, 150, 6, 4, .8, 1), jug(560, 490, 1.25), t(210, 540, cup, 29), t(210, 572, 'under water', 29), name(700, 130, 'plate', 640, 190), t(560, 540, 'chuna in water: the white', 27), t(560, 572, 'part sinks in the night', 27), title='In the evening')
night('setup.e1.0', 'half a cup of moong')
save('setup.e1.1', table(430), el(330, 420, 250, 70, STEEL), el(330, 412, 210, 52, '#eef1f6'), *[moong(a, b, 1.5, False, rot=r) for a, b, r in ((220, 400, 10), (280, 430, -20), (330, 392, 30), (380, 430, 0), (440, 402, -10), (300, 376, 0), (410, 378, 20))], hand(560, 330, -70, 1.2), t(400, 560, 'moong, after a night in water', 30), title='Look closely, and touch')
save('setup.e1.2', table(470), person(190, 250, '#e8743b', s=1.5, mouth='o'), glass(520, 500, 'clear', 1.7, fill=.3), st('M206,288 L446,256 L516,460', 15), st('M206,288 L446,256 L516,460', 9, RED), *[circ(a, b, 6, '#fff') for a, b in ((506, 470), (524, 480), (534, 466))], name(340, 190, 'pinhole', 306, 272, 28), t(700, 400, 'only a little', 27), t(700, 434, 'chuna water', 27), ar(320, 326, 410, 314, CO), t(400, 560, 'Blow out. Never suck in.', 31), title='Blow gently')
pair('setup.e1.3', ('?', '?'), title='Which one will turn milky?')
def layers(x, m, nm): return rect(x - 120, 92, 240, 28, STEEL, 8) + glass(x, 246, 'clear', .8) + (heap(x, 302, 170, 7, 6, .8, 2) if m else t(x, 300, 'no sprouts', 27)) + cloth(x, 378, s=.95) + path(f'M{x - 110},440 L{x - 110},560 L{x + 110},560 L{x + 110},440', STEEL)
save('setup.e1.4', layers(170, True, ''), layers(630, False, ''), *[t(400, y, n, 29) for y, n in ((116, 'lid, last'), (200, 'chuna water'), (300, 'sprouts'), (388, 'wet cloth, first'), (510, 'dabba'))], title='Pack them in this order')
save('setup.e1.5', rect(40, 430, 720, 26, BRN, 4), shut(190, 430), shut(460, 430), clock(694, 230, 64, '3 hours'), t(200, 500, 'sprouts inside', 28), t(470, 500, 'only a cloth inside', 28), t(340, 560, 'Keep the lids shut.', 30), title='Side by side, out of the sun')
def cover(k, a, b, ttl='What do you see?'): two(k, '?', '?', a, b, title=ttl, dark=True)
cover('setup.e1.6', 'from the sprouts', 'from the cloth only')
def speak(k): save(k, person(150, 330, '#e8743b', 'plait', 1.5), *[poly([(310, 130 + 150 * j), (310, 166 + 150 * j), (262 - 10 * (j == 2), 260 + 20 * j)], '#fff') + rect(300, 90 + 150 * j, 450, 116, '#fff', 24) + t(525, 158 + 150 * j, s, 32) for j, s in enumerate(('I thought …', 'I saw …', 'I think it\'s because …'))], title='Say three things')
speak('setup.e1.7')
T_moong, T_chuna, T_jug = g(bowl(0, 20, '#7fa23a', .75) + heap(0, -26, 110, 5, 1, .7, 1), 0, 0), rect(-40, -34, 80, 84, '#fff', 6) + rect(-48, -50, 96, 22, RED, 6) + t(0, 18, 'chuna', 23), jug(0, 78, .68, False)
T_dab = shut(-26, 50, .42) + shut(28, 70, .42); T_dark = cloth(0, 0, '#2c3050', .8); T_gl = lambda n: ''.join(glass(-62 + 62 * k + (31 if n == 2 else 0), 50, '', .56) for k in range(n))
things('flow.e1', [(T_moong, 'green moong'), (T_chuna, 'chuna'), (T_jug, 'jug of water,|and a plate'), (T_dab, '2 steel dabbas'), (T_gl(3), '3 small glasses'), (cloth(-10, -14, s=.75) + cloth(12, 14, s=.75), '2 thin cloths'), (straw(0, 0, -30) + st('M50,40 L84,-10', 4) + circ(86, -14, 7, RED), 'straw and a pin'), (T_dark, 'dark cloth'), (g(rect(-6, -76, 12, 100, STEEL, 5) + el(0, 44, 22, 30, STEEL), 0, 0), 'clean spoon')])
# ========== experiment 2
night('setup.e2.0', '1 cup of moong')
def fridge(x, y, inside=''): return rect(x, y, 230, 400, '#eef1f6', 10) + rect(x + 18, y + 18, 194, 364, '#dff0fa', 6) + st(f'M{x + 18},{y + 150} L{x + 212},{y + 150} M{x + 18},{y + 270} L{x + 212},{y + 270}', 5) + path(f'M{x},{y} L{x - 64},{y + 26} L{x - 64},{y + 426} L{x},{y + 400}Z', '#dfe3ec') + inside
def places(k, q): save(k, rect(40, 430, 320, 24, BRN, 4), shut(200, 430, .95), fridge(520, 110), shut(636, 378, .68), t(200, 500, 'on the shelf', 30), t(620, 566, 'in the fridge', 30), q, title='The same sprouts, in two places')
places('setup.e2.1', t(200, 200, '?', 90, RED))
ICE = ''.join(g(rect(-13, -13, 26, 26, '#ffffff', 5), a, b, 1, r) for a, b, r in ((-112, -52, 10), (-84, -62, -14), (88, -60, 12), (114, -50, -10)))
def iced(x, y, s=1, d=None): return g(el(0, -52, 130, 24, '#bfe3f5') + (d or shut(0, -14, .78)) + ICE + path('M-136,-52 Q-120,10 -60,16 L60,16 Q120,10 136,-52 Q0,-14 -136,-52Z', STEEL), x, y, s)
save('setup.e2.2', rect(40, 430, 320, 24, BRN, 4), shut(200, 430, .95), fridge(520, 110), iced(636, 372, .68), t(200, 500, 'on the shelf', 30), t(610, 566, 'in iced water, in the fridge', 25), title='First, one dabba gets really cold')
pair('setup.e2.3', lid=True, m=(True, True), nm=('for the shelf', 'for the fridge'), title='The same glass of chuna water in both')
cover('setup.e2.4', 'from the shelf', 'from the fridge'); speak('setup.e2.5')
things('flow.e2', [(T_moong, '1 cup of moong'), (T_jug, 'chuna water'), (T_dab, '2 steel dabbas'), (iced(0, 24, .6, ' '), 'bowl of|iced water'), (T_gl(2), '2 small glasses'), (cloth(-10, -14, s=.75) + cloth(12, 14, s=.75), '2 wet cloths'), (T_dark, 'dark cloth'), (g(rect(-6, -76, 12, 100, STEEL, 5) + el(0, 44, 22, 30, STEEL), 0, 0), 'clean spoon')])
# ========== activity 1
def plate(x, y, s=1): return g(el(0, 0, 100, 36, STEEL) + el(0, -4, 76, 24, '#eef1f6'), x, y, s)
def label(x, y, s, w=190): return rect(x - w / 2, y - 30, w, 46, '#fff', 4) + t(x, y + 3, s, 24)
def plates(on=''): return table(300) + plate(140, 400, 1.15) + plate(400, 400, 1.15) + plate(660, 400, 1.15) + label(140, 330, 'ALIVE') + label(400, 330, 'ONCE ALIVE') + label(660, 330, 'NEVER ALIVE') + bowl(400, 540, '#eef1f6', .9) + label(590, 540, 'NOT SURE', 170) + on
save('setup.a1.0', plates(), t(400, 170, 'Three plates, and a bowl for the ones', 29), t(400, 206, 'you can\'t decide about', 29))
save('setup.a1.1', plates(), g(potato(0, 0, .8) , 400, 150), hand(520, 170, -90, 1), *[t(x, 250, '?', 50, RED) for x in (140, 400, 660)], title='Where does this one go?')
save('setup.a1.2', table(470), bowl(130, 440, '#eef1f6', 1), t(130, 392, '?', 50, RED), person(700, 260, '#3aa08f', 'plait', 1.2), paper(430, 290, 330, 330, t(0, -110, 'My test', 34) + t(-140, -50, 'Which thing?', 27, a='start') + t(-140, 20, 'Which sign?', 27, a='start') + t(-140, 90, 'What will we do?', 27, a='start') + ''.join(st(f'M-140,{y} L140,{y}', 2, '#9aa3b5') for y in (-20, 50, 126))), pencil(560, 500, -12), title='Plan a test')
T_rice = el(0, 0, 40, 15, '#fff', -20); T_coco = path('M-60,-10 Q-56,50 0,52 Q56,50 60,-10 Q0,20 -60,-10Z', BRN)
T_cat = rect(-60, -50, 120, 96, '#bfe3f5', 4) + cloud(0, 0, .5); T_spoon = rect(-6, -76, 12, 100, STEEL, 5) + el(0, 44, 22, 30, STEEL)
things('flow.a1', [(plate(-20, -34, .6) + plate(0, 0, .6) + plate(20, 34, .6), '3 plates'), (bowl(0, 20, '#eef1f6', .62), 'a bowl'), (moong(0, 0, 1.5), 'dry moong'), (moong(-10, 0, 1.5, True), 'moong sprout'), (bowl(0, 20, '#fffdf5', .6), 'curd'), (potato(0, 0, .7), 'potato'), (thread(0, 0, .8), 'cotton thread'), (T_rice, 'cooked rice'), (phone(0, 0, .75), 'phone'), (T_spoon, 'steel spoon'), (T_coco, 'dry coconut shell'), (T_cat, 'cloud picture')])
# ========== activity 2
S7 = ['eat', 'breathe', 'grow', 'move', 'sense', 'get rid of waste', 'have young']
def sheet7(x, y, s=1): return g(paper(0, 0, 330, 440, ''.join(t(-145, -170 + 58 * k, n, 27, a='start') + rect(108, -194 + 58 * k, 36, 36, '#fff', 4) + st(f'M-145,{-154 + 58 * k} L90,{-154 + 58 * k}', 2, '#b9c3d3') for k, n in enumerate(S7))), x, y, s)
save('setup.a2.0', sheet7(190, 320, .95), rect(385, 200, 385, 120, '#c9ced8', 10), *[ant(442 + 88 * k, 260, .58, 0) for k in range(4)], paper(580, 440, 190, 130, ''.join(rect(a, b, 11, 11, '#dfe5ea', 2) for a, b in ((-30, -10), (0, 8), (24, -18), (10, -30), (-14, 20))), -4), t(590, 180, 'ants', 30), t(580, 550, 'a little sugar on paper', 29), title='Make a list, and put out some sugar')
save('setup.a2.1', person(130, 250, '#e8743b', s=1.3), paper(500, 400, 330, 210, ''.join(rect(a, b, 15, 15, '#dfe5ea', 2) for a, b in ((-60, -30), (20, 30), (70, -40), (-20, 50), (40, -5)))), ant(330, 300, 1), ant(640, 250, .9, 150), clock(690, 130, 60, ''), t(540, 140, '5 minutes', 29), t(480, 560, 'Watch, and don\'t touch them.', 29), title='What do the ants do?')
save('setup.a2.2', sheet7(250, 325, 1), pencil(470, 420, 200), t(610, 220, 'How many ticks?', 31), t(610, 300, 'Which signs could', 31), t(610, 338, 'you not see?', 31), title='Count')
things('flow.a2', [(g(''.join(rect(a, b, 15, 15, '#dfe5ea', 2) for a, b in ((-30, -10), (0, 8), (24, -18), (10, -30), (-14, 20))), 0, 0), 'a pinch of sugar'), (paper(0, 0, 100, 70), 'small paper'), (sheet7(0, -8, .36), 'list of 7 signs'), (pencil(0, 0, -30), 'pencil')])
# ========== activity 3, 4
def sitting(x, y): return g(el(0, 190, 200, 30, '#c9653d') + path('M-130,180 Q-120,120 0,120 Q120,120 130,180 Q60,205 0,190 Q-60,205 -130,180Z', '#3d4a6b') + person(0, 0, '#f2a53c', s=1, shut=True) + el(-96, 150, 20, 16, SKIN) + el(96, 150, 20, 16, SKIN), x, y, 1.35)
save('setup.a3.0', sitting(300, 200), clock(640, 250, 84, '1 minute'), title='Sit as still as a seed')
save('setup.a3.1', person(300, 220, '#f2a53c', s=1.9), st('M396,390 L440,500 L330,450', 46), st('M396,390 L440,500 L330,450', 38, '#f2a53c'), el(312, 442, 32, 22, SKIN, 20), *[t(x, y, '?', 54, RED) for x, y in ((520, 200), (560, 330), (110, 330))], t(630, 560, 'What kept going?', 31), title='Put your hand on your chest')
things('flow.a3', [(clock(0, 0, 80, ''), 'a clock or a phone timer')])
save('setup.a4.1', rect(-10, 430, 820, 200, '#3d4257', 0), rect(300, 260, 34, 190, '#4a3a2c', 3), path('M90,250 C80,150 200,90 320,96 C460,84 570,150 556,250 C440,280 200,284 90,250Z', '#2f5a35'), g(poly([(0, -18), (0, 18), (200, 84), (200, -84)], '#fff0a8').replace('class="o"', 'opacity=".55"') + rect(-90, -18, 90, 36, '#e0503a', 6), 600, 420, 1, 215), person(710, 380, '#e8743b', 'plait', 1.05), st('M650,500 L622,440', 30), st('M650,500 L622,440', 22, SKIN), circ(700, 90, 34, '#f4ecd0'), t(300, 550, 'The same branch, after sunset', 30, '#fff'), bg='#26305a')
def raintree(x, y, s=1): return g(rect(-12, 0, 24, 80, BRN, 3) + path('M-100,6 C-106,-50 -50,-80 0,-78 C60,-82 106,-46 100,6 C50,20 -50,20 -100,6Z', GRN), x, y, s)
things('flow.a4', [(raintree(0, 10), 'a rain tree'), (g(rect(-70, -18, 90, 36, '#e0503a', 6) + poly([(20, -18), (50, -32), (50, 32), (20, 18)], STEEL), 0, 0), 'a torch'), (phone(0, 0, .9, circ(0, -6, 17, '#3a3f52')), 'a phone camera'), (paper(-20, 0, 90, 120) + pencil(40, 10, -60), 'or paper and pencil')])
# ========== games
def card(x, y, s, w=190, h=250, z=29, f='#fff', rot=0): return g(rect(-w / 2, -h / 2, w, h, f, 12) + ''.join(t(0, 10 + (k - (len(s) - 1) / 2) * 34, a, z) for k, a in enumerate(s)), x, y, 1, rot)
def tally(x, y): return paper(x, y, 230, 250, t(0, -84, 'points', 27) + st('M-90,-64 L90,-64', 2, '#9aa3b5') + t(-60, -24, 'Asha', 25) + t(54, -24, 'Dev', 25))
save('setup.g1.0', *[card(270 - 5 * k, 320 - 5 * k, [], 210, 280) for k in range(4, 0, -1)], card(270, 320, ['A cloud'], 210, 280, 36), tally(590, 320), pencil(620, 500, -14), t(270, 520, '12 cards in a pile', 29), title='Front side up')
save('setup.g1.1', card(400, 250, ['A ceiling', 'fan'], 220, 270, 34), person(130, 210, '#e8743b', 'plait', 1.1), person(670, 210, '#3f8fb0', s=1.1), t(400, 450, '1. one sign it seems to show', 29), t(400, 490, '2. one sign that is missing', 29), t(400, 530, '3. alive, once alive, or never alive', 29), title='Say three things, then turn it over')
save('setup.g1.2', tally(250, 330), pencil(330, 520, -14), card(560, 320, ['Which card', 'surprised', 'you?'], 240, 260, 31), title='Count the points')
BACK = lambda x, y: rect(x - 42, y - 58, 84, 116, '#7a8fd0', 8) + circ(x, y, 18, '#fff')
save('setup.g2.0', *[BACK(94 + 102 * (k % 7), 220 + 160 * (k // 7)) for k in range(14)], t(400, 520, 'two rows of seven, all face down', 30), title='14 cards')
save('setup.g2.1', *[BACK(94 + 102 * k, 134) for k in range(7)], *[BACK(94 + 102 * k, 264) for k in (0, 2, 3, 5, 6)], card(250, 465, ['Sign:', 'Has young'], 210, 210, 31), card(550, 465, ['Plant: a tulsi', 'letting out', 'oxygen'], 240, 210, 29), t(400, 462, '?', 54, RED), title='Turn two. Do they belong together?')
save('setup.g2.2', *[card(150 + 14 * k, 300 - 8 * k, [], 150, 200) for k in range(4)], *[card(520 + 14 * k, 300 - 8 * k, [], 150, 200) for k in range(3)], person(180, 480, '#e8743b', 'plait', .7), person(560, 480, '#3f8fb0', s=.7), title='Count your pairs')
save('g1c6', potato(400, 380, 2.2, ['M-40,-46 C-46,-76 -30,-96 -38,-130', 'M10,-52 C6,-86 24,-110 14,-150', 'M56,-44 C64,-70 56,-84 68,-106'], True))
save('g1c9', path('M150,330 C170,180 320,110 430,120 C560,130 660,220 670,330 C650,450 540,500 420,496 C280,500 170,440 150,330Z', '#b98a52'), st('M190,320 C300,220 480,200 640,300 M190,350 C320,300 500,290 640,340 M210,400 C330,390 480,390 620,390 M280,450 C360,452 460,452 540,444', 5, '#8a5a35'), path('M150,330 C120,300 120,360 150,344Z M140,300 L176,290 L186,366 L142,362Z', '#7d5a34'))
# ========== project and challenge
def box(pot='', lid=False, hole=True): return rect(110, 140, 580, 340, '#c9a06a', 8) + rect(128, 158, 544, 304, '#efd9b0', 4) + rect(290, 158, 16, 205, '#fff', 0) + rect(480, 257, 16, 205, '#fff', 0) + (rect(104, 200, 30, 44, '#cfeaf7', 4) if hole else '') + pot
POT = el(590, 320, 72, 44, BRN) + potato(590, 300, .55, ['M-40,-46 C-46,-60 -40,-66 -44,-76'])
save('setup.p1.0', box(POT), name(120, 104, 'hole', 118, 196), name(320, 104, 'card wall', 300, 200), name(560, 104, 'card wall', 490, 262), t(590, 420, 'potato on', 27), t(590, 450, 'damp soil', 27), t(400, 540, 'The shoebox from above, with the lid off', 29), title='A maze')
def shutbox(k, day, last=False): save(k, table(430), win(40, 170), ar(250, 280, 320, 310, '#f2a516', 9), rect(340, 250, 380, 180, '#c9a06a', 6), rect(328, 228, 404, 46, '#b98a52', 6), rect(332, 320, 22, 42, '#2c3050', 4), t(530, 360, day, 34), name(440, 196, 'hole, towards the light', 346, 322, 28), t(400, 530, 'Lift the lid, look quickly, and close it again.' if not last else 'Follow the longest shoot with your finger.', 29), title='Look inside')
shutbox('setup.p1.1', 'day 7'); shutbox('setup.p1.2', 'day 14'); shutbox('setup.p1.3', 'day 21', True)
T_sb = rect(-90, -56, 180, 112, '#c9a06a', 6) + rect(-80, -46, 160, 92, '#efd9b0', 3); T_sc = st('M-36,-60 L16,24 M36,-60 L-16,24', 12) + st('M-36,-60 L16,24 M36,-60 L-16,24', 6, STEEL) + circ(-26, 42, 20, 'none') + circ(26, 42, 20, 'none')
things('flow.p1', [(potato(0, 10, .8, ['M-40,-46 C-46,-60 -40,-66 -44,-76', 'M20,-50 C20,-64 26,-70 22,-80']), 'sprouting potato'), (T_sb, 'shoebox with a lid'), (rect(-60, -50, 50, 100, '#fff', 2) + rect(10, -50, 50, 100, '#fff', 2), '2 pieces of card'), (circ(0, 0, 48, '#f0d79a') + circ(0, 0, 25, '#fff6e0'), 'tape'), (T_sc, 'scissors'), (bowl(0, 20, BRN, .65), 'damp soil')])
save('setup.c1.0', table(480), potplant(240, 390, 1, 1.1), person(560, 260, '#e8743b', 'plait', 1.4), t(420, 200, '?', 90, RED), title='How could you catch a plant moving?')
save('setup.c1.1', table(450), potplant(400, 360, 1, .9), phone(110, 380, .9), paper(230, 510, 120, 80), pencil(400, 520, 10), straw(590, 510, -8), g(st('M0,-70 L0,70', 8, BRN), 680, 380, 1, 14), t(400, 580, 'Your things. The idea is yours.', 28), title='Set it up today')
save('setup.c1.2', st('M400,90 L400,540', 3, '#b9c3d3'), rect(60, 110, 290, 340, '#fff', 8), rect(450, 110, 290, 340, '#fff', 8), potplant(205, 340, 1, .85), t(595, 310, '?', 120, RED), t(205, 510, 'today', 32), t(595, 510, 'tomorrow', 32), title='Did it move?')
things('flow.c1', [(potplant(0, 26, 1, .6), 'a potted plant'), (paper(0, 0, 90, 120), 'paper'), (pencil(0, 0, -30), 'pencil'), (circ(0, 0, 48, '#f0d79a') + circ(0, 0, 25, '#fff6e0'), 'tape'), (phone(0, 0, .8, circ(0, -6, 17, '#3a3f52')), 'phone camera'), (g(st('M0,-70 L0,70', 8, BRN), -50, 0, 1, 14) + straw(30, 0, -65), 'thin stick or a straw')])
# ========== worksheets
def blank(x, y, x2, y2): return rect(x - 100, y - 30, 200, 52, '#fff', 4) + st(f'M{x + (100 if x2 > x else -100)},{y - 4} L{x2},{y2}', 3)
save('ws.ws-core', path('M300,420 L500,420 L470,580 L330,580Z', '#8a5a35'), st('M400,420 L400,150', 11, DGRN), st('M400,425 C396,470 370,490 350,550 M400,430 C404,480 420,500 400,560 M402,430 C420,460 450,490 452,540', 7, '#f5ecd0'), lf(400, 340, 1.3, -14), lf(400, 300, 1.3, 196), st('M400,250 C440,230 470,210 484,190', 8, DGRN), ''.join(el(484 + 24 * math.cos(a), 176 + 24 * math.sin(a), 18, 18, '#f2c14e') for a in [k * 1.257 for k in range(5)]), circ(484, 176, 13, '#e8743b'), lf(400, 160, .5, -60), lf(400, 160, .5, 230), blank(140, 120, 396, 122), blank(670, 130, 512, 168), blank(140, 330, 320, 300), blank(660, 510, 452, 510), bg='#f3faf0')
save('ws.ws-challenge', dabba(400, 520, True, 'clear', True, 1.6), blank(110, 130, 160, 196) , blank(110, 330, 372, 380), blank(690, 390, 520, 452), blank(690, 560, 590, 500))
save('ws.ws-stretch', table(430), moong(120, 400, 2.2), phone(310, 350, .9), cloud(510, 230, .9), g(T_spoon, 690, 340, 1.2).replace(STEEL, '#c98f55'), t(120, 500, 'dry seed', 29), t(310, 500, 'phone', 29), t(510, 340, 'cloud', 29), t(690, 500, 'wooden spoon', 29), title='Alive, once alive or never alive?')
# ========== story
def shoots4(tip=1): return ['M-60,-36 C-80,-110 -130,-130 -210,-150', 'M-20,-50 C-40,-130 -110,-170 -200,-200', 'M20,-54 C10,-150 -80,-210 -190,-246', 'M-84,0 C-130,-30 -160,-60 -220,-90']
def tips(x, y, s): return ''.join(el(x + a * s, y + b * s, 9, 6, '#8a5b9a', 20) for a, b in ((-212, -151), (-202, -201), (-192, -247), (-222, -91)))
def cupb(light): return rect(330, 40, 480, 530, '#4a3222', 0) + rect(300, 30, 36, 550, '#a9743f', 4) + rect(330, 20, 480, 26, '#a9743f', 4) + rect(330, 548, 480, 30, '#a9743f', 4) + light
def shelfpot(): return potato(650, 480, 1, shoots4(), True) + tips(650, 480, 1)
save('story.0', rect(-10, 560, 820, 50, '#d9a77a', 0), cupb(f'<polygon points="336,120 336,420 800,540 800,300" fill="#fff0a8" opacity=".28"/>'), shelfpot(), person(160, 300, '#e8743b', 'plait', 1.5), g(st('M0,0 L90,-36', 34) + st('M0,0 L90,-36', 26, SKIN) + circ(98, -40, 20, SKIN), 200, 460), bg='#f6ead0')
# the cupboard seen from above: the doorway is on the left, and the door is almost shut
save('story.3', rect(250, 90, 500, 430, '#4a3222', 0), '<polygon points="250,92 250,150 745,430 745,210" fill="#fff0a8" opacity=".5"/>', g(potato(0, 0, 1, shoots4(), True) + tips(0, 0, 1), 620, 380, 1, 0), st('M244,90 L750,90 L750,520 L244,520', 30), st('M244,90 L750,90 L750,520 L244,520', 22, '#a9743f'), g(rect(-11, -366, 22, 366, '#b98a52', 4) + circ(-20, -330, 10, '#7d5a34'), 244, 516, 1, -5), ar(40, 60, 196, 112, '#f2a516', 10, 26), t(104, 36, 'light', 30), name(112, 330, 'the door,', 222, 300), t(112, 362, 'almost shut', 27), t(470, 578, 'the cupboard, seen from above', 29), bg='#f6ead0')
# planting: the old potato with white shoots goes into the bucket
save('story.4', rect(-10, 500, 820, 110, '#d9a77a', 0), *[rect(x, 210, 110, 190, c, 2) + ''.join(rect(x + a, 232 + 46 * k, 22, 26, '#eaf5fb', 2) for a in (18, 68) for k in range(3)) for x, c in ((20, '#e9d3b0'), (150, '#dfc3a8'), (560, '#e9d3b0'), (680, '#dfc3a8'))], st('M0,330 L800,330', 9, BRN), ''.join(st(f'M{x},330 L{x},500', 5, BRN) for x in range(20, 800, 52)),
     figure(215, 215, 1.55, '#d9587a', ((40, 46), (96, 46)), 'plait', skirt='#e8b23c'), figure(600, 270, 1.3, '#f0e2c0', ((-92, 62), (-52, 58))), el(400, 372, 112, 30, '#5a3a24'), g(potato(0, 0, .72, ['M-50,-36 C-54,-60 -44,-80 -50,-106', 'M-10,-52 C-12,-80 2,-100 -6,-134', 'M36,-46 C42,-70 34,-90 44,-116'], True), 400, 350), path('M290,372 Q400,424 510,372 L486,540 L314,540Z', '#9fb0c4'), st('M302,440 Q400,474 498,440', 4), bg='#dff0f7')

# ========== game cards: card.<game>.<item>; put on the cards with app/build/card_drawing.py
SKY = '#dff0fa'
def tablet(*b, bg='#fff6e0'): return dict(b=b, bg=bg)
def tulsi(x, y, s=1): return g(st('M0,0 L0,-240 M0,-60 L-70,-130 M0,-60 L70,-130 M0,-130 L-54,-196 M0,-130 L54,-196', 9, DGRN) + ''.join(lf(a, b, .62, r) for a, b, r in ((0, -40, -20), (0, -40, 200), (-70, -130, 200), (-70, -130, 250), (70, -130, -20), (70, -130, -70), (-54, -196, 215), (54, -196, -35), (0, -236, -60), (0, -236, 240), (-36, -96, 160), (36, -96, 20), (0, -170, 10), (0, -170, 170))) + ''.join(el(0, -250 - 14 * k, 9 - k, 7, '#a884c9') for k in range(5)), x, y, s)
def palmtree(x, y): return st(f'M{x},{y} C{x - 30},{y - 130} {x + 30},{y - 220} {x},{y - 330}', 34) + st(f'M{x},{y} C{x - 30},{y - 130} {x + 30},{y - 220} {x},{y - 330}', 26, '#b98a52') + ''.join(g(path('M0,0 C40,-50 130,-50 180,30 C130,0 60,6 0,0Z', GRN) + st('M10,-4 C60,-26 120,-20 160,14', 3, DGRN), x, y - 330, 1, r) for r in (10, -22, 48)) + ''.join(g(g(path('M0,0 C40,-50 130,-50 180,30 C130,0 60,6 0,0Z', GRN) + st('M10,-4 C60,-26 120,-20 160,14', 3, DGRN), 0, 0, 1, r), x, y - 330, 1).replace(f'translate({x} {y - 330}) rotate(0) scale(1)', f'translate({x} {y - 330}) scale(-1 1)') for r in (10, -22, 48)) + ''.join(circ(x + a, y - 312 + b, 19, '#8fa23a') for a, b in ((-24, 8), (22, 10), (0, 24))) + path(f'M{x - 9},{y - 340} Q{x - 4},{y - 440} {x + 6},{y - 470} Q{x + 12},{y - 400} {x + 9},{y - 340}Z', '#c9e07a')
def mangocut(x, y, s=1): return g(path('M-70,-30 C-60,-110 60,-110 78,-16 C84,70 -10,110 -56,70 C-84,44 -80,2 -70,-30Z', '#e88a1e') + path('M-56,-24 C-46,-90 50,-92 62,-14 C68,56 -6,90 -46,58 C-68,38 -64,2 -56,-24Z', '#ffc94a', 3) + path('M-30,-16 C-22,-54 24,-54 32,-8 C36,30 -6,50 -26,32 C-38,18 -36,2 -30,-16Z', '#e9d3a0', 4), x, y, s)
def mangotree(x, y, s=1): return g(rect(-20, 0, 40, 130, BRN, 4) + path('M-150,10 C-176,-70 -110,-130 -60,-126 C-20,-176 70,-166 84,-122 C150,-120 172,-40 146,10 C80,36 -80,36 -150,10Z', DGRN) + ''.join(st(f'M{a},{b - 30} L{a},{b - 14}', 4) + el(a, b, 15, 19, '#f2a53c', 10) for a, b in ((-104, -20), (-46, -60), (20, -14), (66, -70), (110, -18), (-40, 6))), x, y, s)
C = {('g2', 0): tablet(goat(370, 300, 3), st('M640,500 L640,410 M680,500 L690,390 M720,500 L744,410 M600,500 L590,430', 11, GRN), st('M60,510 L760,510', 5)),
 ('g2', 2): tablet(person(300, 290, '#3f8fb0', s=2.4, mouth='o'), puff(590, 360, 2.2)),
 ('g2', 4): tablet(st('M60,540 L740,540', 6), rect(70, 60, 50, 480, '#f6d57a', 3), *[st(f'M70,{k} L{100 if k % 80 else 112},{k}', 4) for k in range(100, 540, 40)], figure(270, 400, .85, '#f2a53c'), figure(440, 320, 1.35, '#f2a53c'), figure(630, 230, 1.9, '#f2a53c')),
 ('g2', 6): tablet(crow(400, 320, 3), st('M90,250 L190,250 M60,330 L170,330 M90,410 L190,410', 9, '#9fb3c6'), bg=SKY),
 ('g2', 8): tablet(catface(270, 330, 2.6), g(bell(0, 0), 600, 270, 2), st('M470,230 Q440,280 470,330 M510,246 Q490,280 510,314', 8, RED)),
 ('g2', 10): tablet(person(400, 290, '#3f8fb0', s=2.4), *[path(f'M{a},{d} q-24,44 0,50 q24,-6 0,-50Z', '#7cc4ee', 4) for a, d in ((240, 130), (250, 270), (556, 130), (546, 270), (220, 400), (580, 400))]),
 ('g2', 12): tablet(hen(300, 320, 2.6), chick(560, 440, 2.4), chick(690, 450, 2.2), st('M40,520 L760,520', 5)),
 ('g2', 1): tablet(sun(130, 120, 60), *[ar(200, 170 + 30 * k, 290, 210 + 36 * k, '#f2a516', 9) for k in (0, 1)], path('M200,470 C250,300 430,190 690,210 C640,400 440,520 200,470Z', GRN), st('M110,520 C250,450 440,330 680,214 M330,404 L330,300 M440,344 L450,240 M360,392 L470,420 M470,328 L590,340', 7, DGRN)),
 ('g2', 3): tablet(table(470), dabba(400, 500, True, 'clear', True, 1.9, glassy=False), g(heap(0, 0, 400, 9, 7, 1.5, 2, True), 400, 450), puff(330, 290, 1.5), puff(520, 320, 1.2), puff(430, 250, .8)),
 ('g2', 5): tablet(rect(-10, 540, 820, 80, '#cfa56a', 0), palmtree(400, 550), ar(560, 90, 436, 106, RED, 9), bg=SKY),
 ('g2', 7): tablet(table(520), rect(500, 60, 240, 380, '#cfeaf7', 4), st('M620,60 L620,440 M500,250 L740,250', 7, '#fff'), rect(486, 432, 268, 20, BRN, 4), potplant(330, 410, 1, 1.5)),
 ('g2', 9): tablet(g(tendril(0, 'coil'), 410, -130, 1.35)),
 ('g2', 11): tablet(tulsi(360, 475, 1.28), path('M260,470 L460,470 L436,580 L284,580Z', '#c9653d'), *[circ(a, b, r, '#cfe8fb') for a, b, r in ((560, 300, 18), (610, 230, 24), (570, 150, 16), (660, 150, 20), (640, 330, 14))], ar(530, 430, 640, 400, OX, 7)),
 ('g2', 13): tablet(rect(-10, 530, 820, 80, '#a9c77a', 0), mangotree(280, 390, 1.45), mangocut(630, 400, 1.25)),
 ('g1', 11): tablet(g(path('M-60,0 L-48,150 Q0,172 48,150 L60,0Z', '#fbf4e6') + path('M-170,10 C-176,-110 -90,-170 0,-170 C90,-170 176,-110 170,10 Q0,60 -170,10Z', '#fdf8ee') + path('M-166,16 Q0,64 166,16 Q0,30 -166,16Z', '#d9c0a4', 4) + st('M-96,-84 Q-60,-122 -14,-130', 5, '#e5dac6'), 290, 290, 1.1), g(path('M-60,0 L-48,150 Q0,172 48,150 L60,0Z', '#fbf4e6') + path('M-170,10 C-176,-110 -90,-170 0,-170 C90,-170 176,-110 170,10 Q0,60 -170,10Z', '#fdf8ee') + path('M-166,16 Q0,64 166,16 Q0,30 -166,16Z', '#d9c0a4', 4), 610, 370, .7, 24))}
for (gm, k), c in C.items(): save(f'card.{gm}.{k}', *c['b'], bg=c['bg'])
save('spot.2', rect(-10, 380, 820, 30, BRN, 0), circ(690, 90, 44, '#f4ecd0'), g(path('M-90,-70 L-84,30 L84,30 L90,-70Z', STEEL) + el(0, -70, 90, 24, '#fffdf5') + st('M90,-50 L150,-62', 14), 210, 350), g(rect(0, -7, 130, 14, STEEL, 6) + el(-14, 0, 32, 18, STEEL) + el(-14, -5, 26, 13, '#fffdf5'), 226, 196, 1, -22), ar(210, 226, 210, 262, '#f2c14e', 7), ar(360, 320, 440, 320, '#f2c14e', 9), g(path('M-90,-70 L-84,30 L84,30 L90,-70Z', STEEL) + rect(-104, -92, 208, 24, '#e3e7ee', 8) + circ(0, -102, 12, STEEL) + st('M90,-46 L150,-58', 14), 590, 350), *[t(x, y, s, 28, '#fff') for x, y, s in ((210, 460, 'a spoon of curd'), (210, 496, 'goes into the milk'), (590, 460, 'covered for the night'))], bg='#2f3566')
def askbox(x, y, x1, y1, x2, y2, w=180, h=52): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 6) + rect(x, y, w, h, '#ffffff', 8)  # an empty box for a name, with a line to the part
save('ws.ws-core.9', path('M270,370 L530,370 L500,570 L300,570Z', '#8a5a36'), *[st(p, 11, INK) + st(p, 6, '#f6ead0') for p in ('M400,380 L400,540', 'M400,410 Q350,430 335,500', 'M400,410 Q450,430 465,500', 'M400,455 Q370,480 362,540', 'M400,455 Q430,480 440,540')],
     st('M400,385 L400,90', 13, DGRN), st('M400,250 Q460,240 500,190', 10, DGRN), lf(400, 300, 1.2, 200), lf(400, 340, 1.1, -12), lf(400, 190, .9, 205), lf(400, 110, .45, -60), lf(400, 110, .45, 240),
     *[g(el(0, -30, 17, 26, '#e8588a'), 505, 180, 1, k * 72) for k in range(5)], circ(505, 180, 15, '#f4c542'), askbox(180, 40, 360, 66, 394, 84), askbox(600, 110, 600, 136, 545, 170), askbox(40, 270, 220, 296, 310, 276), askbox(600, 480, 600, 506, 468, 496))
save('ws.ws-challenge.9', dabba(400, 480, s=1.45), *[heap(x, 428, 118, 4, 3, 1.15, 2, True) for x in (272, 528)], askbox(640, 110, 690, 162, 606, 200, 150), askbox(10, 250, 160, 276, 392, 385, 150), askbox(640, 330, 640, 356, 548, 412, 150), askbox(10, 470, 160, 496, 232, 464, 150))

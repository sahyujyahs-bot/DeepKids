"""The pictures of sci.what-is-life.edge-of-life.L3: the cards, the flashcards, every step, the things needed and the story.
python3 app/build/drawings_py/rw_edge_of_life_L3.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. All through: the red thread is a virus's instructions, green beans are moong seeds."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, line, poly, g
from l45_h4 import rect, path, wl, dashed, thin, drop
from l5_two_strands import big
O = sys.argv[1]
RED, BLUE, PAPER, SKIN, PALE, STEEL, WOOD, SKY, CELL, NUC, LEAF, YEL, AMB, TEAL, GREY = '#d23c2a', '#2f78c4', '#ffffff', '#c98d62', '#f2cfae', '#c9ced8', '#c9a06a', '#cfe9f7', '#fde3c4', '#dcc8ee', '#5fae4a', '#f6c744', '#f2a516', '#8fd0c6', '#9aa3b5'

# ---------- lines and words
def save(keys, body):
    for k in keys.split(): open(f'{O}/{k}.svg', 'w').write(wrap(body))
def ar(x1, y1, x2, y2, col=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 22 * math.cos(a), y2 - 22 * math.sin(a); px, py = 13 * math.sin(a), -13 * math.cos(a)
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx + px:.0f},{by + py:.0f} {bx - px:.0f},{by - py:.0f}" fill="{col}"/>'
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 6)
def head(s, size=32): return big(400, 56, s, size)
def foot(s, size=27): return big(400, 574, s, size)
def q(x, y, s=70): return big(x, y, '?', s, RED)
def tick(x, y, r=17): return line([(x - r * .7, y), (x - r * .1, y + r * .6), (x + r, y - r * .8)], 7, 'stroke="#2f8f4a"')
def cross(x, y, r=12): return thin(x - r, y - r, x + r, y + r, RED, 6) + thin(x - r, y + r, x + r, y - r, RED, 6)
def tag(x, y, s, w=None, fs=24, f=PAPER): w = w or len(s) * fs * .6 + 24; return rect(x - w / 2, y - 21, w, 42, f, 6) + big(x, y + fs * .36, s, fs)
def table(y=430, f='#e9c48f'): return f'<rect x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>' + thin(0, y, 800, y, INK, 4)
def num(x, y, n): return circ(x, y, 22, YEL) + big(x, y + 10, str(n), 27)
def bub(x, y, w, h, s, fs=28): return path(f'M{x - w / 2 + 40},{y + h / 2 - 4} L{x - w / 2 + 20},{y + h / 2 + 46} L{x - w / 2 + 90},{y + h / 2 - 4}', PAPER) + rect(x - w / 2, y - h / 2, w, h, PAPER, 22) + f'<rect x="{x - w / 2 + 43}" y="{y + h / 2 - 7}" width="44" height="10" fill="#fff"/>' + big(x, y + fs * .36, s, fs)

# ---------- living beings
def moong(x, y, s=1, rot=0): return g(el(0, 0, 26, 19, '#6f9c3a') + thin(-7, -6, 8, -6, '#f4f4e0', 5), x, y, s, rot)
def pebble(x, y, s=1): return g(path('M-24,8 Q-26,-16 -4,-18 Q22,-20 25,2 Q24,18 0,18 Q-18,18 -24,8Z', '#a3a6ad'), x, y, s)
def root(pts, w=9): return wl(pts, INK, w + 6) + wl(pts, '#fbf7ea', w)
def lf(rx, ry, rot, x, y, f=LEAF): return g(el(rx, 0, rx, ry, f) + thin(4, 0, rx * 1.6, 0, '#3f7f33', 3), x, y, 1, rot)
def seedling(x, y, s=1, h=120): return g(root([(0, 0), (6, 40), (-8, 76), (4, 110)], 8) + thin(0, 0, 0, -h, INK, 17) + thin(0, 0, 0, -h, '#dfeec0', 11) + lf(38, 14, -40, 0, -h) + lf(38, 14, -140, 0, -h), x, y, s)
def goat(x, y, s=1, f='#f2e6d4', horns=True, beard=True):
    b = ''.join(rect(k, 30, 16, 74, f, 4) for k in (-74, -50, 36, 60)) + el(0, 0, 96, 50, f) + path('M-92,-14 Q-124,-34 -112,-52 Q-96,-44 -84,-30Z', f) + path('M62,-22 L92,-84 L124,-70 L96,10Z', f)
    b += (path('M100,-98 Q92,-142 62,-142 Q84,-126 88,-94Z', '#8b7a66') if horns else '') + path('M96,-92 L72,-74 L98,-76Z', '#d9b99a') + path('M88,-100 Q116,-116 136,-94 L160,-68 Q160,-54 142,-54 L104,-62Z', f) + dot(122, -84, 5) + thin(150, -62, 138, -62, INK, 3)
    return g(b + (path('M132,-54 L136,-28 L122,-54Z', '#b9a58c') if beard else ''), x, y, s)
def mule(x, y, s=1): return g(goat(0, 0, 1, '#9a7b5c', False, False) + path('M98,-96 L90,-142 L114,-104Z M114,-102 L118,-144 L130,-98Z', '#9a7b5c') + path('M66,-34 L90,-96 L100,-96 L80,-26Z', '#4a382a'), x, y, s)
def puppy(x, y, s=1): return g(''.join(rect(k, 24, 18, 46, '#d99a4e', 6) for k in (-54, -30, 20, 42)) + path('M-62,-8 Q-96,-30 -88,-56', 'none', 12, '#d99a4e') + el(0, 4, 72, 36, '#d99a4e') + circ(70, -38, 36, '#d99a4e') + path('M50,-64 Q30,-60 36,-22 Q54,-22 58,-50Z', '#8f5a2a') + el(98, -28, 20, 14, '#f0cf9e') + dot(112, -34, 6) + dot(78, -46, 5), x, y, s)
def robot(x, y, s=1, f='#aeb9cc'): return g(thin(0, -104, 0, -124, INK, 5) + circ(0, -128, 8, RED) + rect(-38, -104, 76, 58, f, 8) + circ(-16, -78, 9, SKY) + circ(16, -78, 9, SKY) + thin(-14, -58, 14, -58, INK, 4) + rect(-46, -42, 92, 84, f, 8) + rect(-20, -24, 40, 26, TEAL, 4) + rect(-70, -34, 20, 62, f, 8) + rect(50, -34, 20, 62, f, 8) + rect(-34, 44, 24, 40, f, 4) + rect(10, 44, 24, 40, f, 4), x, y, s)
def wbear(x, y, s=1, legs=34): # a water bear from the side, facing right
    return g(''.join(path(f'M{k - 14},26 Q{k - 16},{26 + legs} {k},{28 + legs} Q{k + 16},{26 + legs} {k + 14},26Z', '#c9a77a') for k in (-82, -30, 22, 70)) + path('M-116,10 Q-120,-44 -50,-52 Q40,-64 96,-36 Q132,-16 124,8 Q112,38 40,42 Q-60,50 -116,10Z', '#d9bb8f') + ''.join(path(f'M{k},-50 Q{k + 12},-4 {k},42', w=3) for k in (-56, -4, 48)) + dot(104, -12, 5), x, y, s)
def tun(x, y, s=1): return g(el(0, 0, 58, 42, '#a98a5e') + ''.join(path(f'M{k},-36 Q{k + 8},0 {k},36', w=3) for k in (-30, -8, 14, 34)), x, y, s)
def cell(x, y, r, f=CELL, n=True): return circ(x, y, r, f) + (circ(x - r * .12, y - r * .05, r * .34, NUC) if n else '')
def squig(x, y, s=1, col=RED, w=5): return g(wl([(k * 5 - 20, 9 * math.sin(k * 1.55)) for k in range(9)], col, w), x, y, s)
def virus(x, y, s=1): return g(''.join(thin(30 * math.cos(a), 30 * math.sin(a), 44 * math.cos(a), 44 * math.sin(a), INK, 5) + dot(46 * math.cos(a), 46 * math.sin(a), 6, '#7a4fb0') for a in [k * math.pi / 5 for k in range(10)]) + circ(0, 0, 32, '#cdb8ea') + squig(0, 0, .95), x, y, s)
def bact(x, y, s=1, f='#9ccf8f'): return g(rect(-70, -32, 140, 64, f, 32), x, y, s)
def fly(x, y, s=1, rot=0): return g(el(-6, -16, 24, 9, '#e6f1f7', 24) + el(0, 0, 22, 13, '#3c4258') + circ(24, -2, 10, RED) + ''.join(thin(k, 10, k + 4, 24, INK, 3) for k in (-10, 0, 10)), x, y, s, rot)
def maggot(x, y, s=1, rot=0): return g(el(0, 0, 18, 8, '#fdf6e0') + thin(-5, -6, -5, 6, INK, 2) + thin(5, -6, 5, 6, INK, 2), x, y, s, rot)
def plantpot(x, y, s=1): return g(path('M-46,0 L46,0 L34,70 L-34,70Z', '#c96a3c') + rect(-52, -12, 104, 18, '#d97c4c', 4) + thin(0, -12, 0, -90, '#3f7f33', 7) + ''.join(lf(28, 13, a, 0, y_) for a, y_ in ((-25, -34), (-155, -34), (-30, -62), (-150, -62), (-60, -86), (-120, -86))), x, y, s)
def tree(x, y, s=1): return g(rect(-14, 0, 28, 100, '#8a5a34', 3) + circ(-44, -12, 42, LEAF) + circ(44, -12, 42, LEAF) + circ(0, -46, 60, LEAF), x, y, s)
def kid(x, y, s=1, c='#f2913a', arms=((-70, 90), (70, 90)), long_=False, hair='#2a2230', skin=SKIN, sit=False, cap=False, grey=False):
    hr = '#b9bcc6' if grey else hair
    b = (rect(-46, -98, 92, 108, hr, 36) if long_ else '') + ('' if sit else rect(-28, 110, 24, 92, '#39456b', 6) + rect(4, 110, 24, 92, '#39456b', 6))
    b += (path('M-40,116 Q-96,120 -92,148 Q-40,166 0,150 Q40,166 92,148 Q96,120 40,116Z', '#39456b') if sit else '') + rect(-42, -14, 84, 138, c, 18) + circ(0, -62, 42, skin) + path('M-44,-60 Q-50,-112 0,-112 Q50,-112 44,-60 Q20,-90 -44,-60Z', hr)
    b += ''.join(line([(-32 if a < 0 else 32, 10), (a, d)], 28) + line([(-32 if a < 0 else 32, 10), (a, d)], 20, f'stroke="{skin}"') + circ(a, d, 13, skin) for a, d in arms)
    if cap: b += path('M-48,-82 Q-44,-132 0,-136 Q44,-132 48,-82Z', '#cdb8ea') + ''.join(circ(k, y_, 7, '#7a4fb0') for k, y_ in ((-34, -122), (0, -142), (34, -122)))
    return g(b + dot(-15, -58, 5) + dot(15, -58, 5) + path('M-11,-40 Q0,-30 11,-40', w=4), x, y, s)
def hand(x, y, s=1, rot=0, sleeve='#4c9a8f', skin=SKIN): # a fist at x, y; the arm goes off to the right
    return g(rect(40, -24, 90, 48, skin, 16) + rect(104, -34, 320, 68, sleeve, 10) + rect(-30, -34, 82, 68, skin, 24) + ''.join(thin(-28, k, 2, k, INK, 3) for k in (-14, 2, 18)), x, y, s, rot)
def palm(x, y, s=1): return g(path('M-190,30 Q-120,70 0,66 Q90,62 130,34 L420,90 L420,-10 L140,-34 Q60,-56 -40,-30 L-180,-28 Q-206,-22 -200,-8 L-150,2 L-206,4 Q-222,14 -190,30Z', SKIN), x, y, s)

# ---------- things
def flame(x, y, s=1): return g(path('M0,-120 Q44,-50 30,-16 Q20,8 0,8 Q-20,8 -30,-16 Q-44,-50 0,-120Z', '#f8a93a') + '<path d="M0,-72 Q18,-34 12,-14 Q8,0 0,0 Q-8,0 -12,-14 Q-18,-34 0,-72Z" fill="#fff0a8"/>', x, y, s)
def candle(x, y, h=150, s=1, lit=True, pl=True): return g((el(0, 2, 84, 17, STEEL) if pl else '') + rect(-24, -h, 48, h, '#fdf6dc', 5) + thin(0, -h, 0, -h - 20, INK, 5) + (flame(0, -h - 14, .8) if lit else ''), x, y, s)
def plate(x, y, rx=110, ry=42, cot=True): return el(x, y, rx, ry, STEEL) + (''.join(f'<ellipse cx="{x + rx * .6 * math.cos(a):.0f}" cy="{y - 6 + ry * .5 * math.sin(a):.0f}" rx="{rx * .3:.0f}" ry="{ry * .36:.0f}" fill="{cot if cot is not True else "#fff"}"/>' for a in [k * math.pi / 4 for k in range(8)]) + f'<ellipse cx="{x}" cy="{y - 6}" rx="{rx * .68:.0f}" ry="{ry * .6:.0f}" fill="{cot if cot is not True else "#fff"}"/>' if cot else el(x, y - 4, rx * .8, ry * .66, '#e4e8ef'))
WET = '#cfe9f7'
def six(x, y, f, s=.62, dx=34, dy=20): return ''.join(f(x + (i % 3 - 1) * dx, y + (i // 3 - .5) * dy, s) for i in range(6))
def spoon(x, y, rot=-35, s=1, full=False): return g(rect(26, -7, 170, 14, STEEL, 7) + el(0, 0, 36, 22, STEEL) + (el(0, 0, 25, 13, '#8fd0f0') if full else ''), x, y, s, rot)
def lens(x, y, r=46, rot=45): return g(rect(r, -10, 84, 20, WOOD, 8), x, y, 1, rot) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff1fb" fill-opacity=".55" stroke="{INK}" stroke-width="9"/>'
def ruler(x, y, n=8, u=24): return rect(x, y, n * u + 16, 44, '#f6d57a', 3) + ''.join(thin(x + 8 + k * u, y, x + 8 + k * u, y + 18, INK, 3) for k in range(n + 1))
def pencil(x, y, rot=0, s=1, f=AMB): return g(rect(0, -9, 100, 18, f, 2) + poly([(0, -9), (-26, 0), (0, 9)], '#f4dcb0') + dot(-22, 0, 4), x, y, s, rot)
def sheet(x, y, w, h, n=0): return rect(x, y, w, h, PAPER, 4) + ''.join(thin(x + 16, y + 30 + k * 26, x + w - 16 - (k % 3) * 14, y + 30 + k * 26, GREY, 4) for k in range(n))
def bottle(x, y, lab, fill='#cfe9f7', yeast=False, ball=True, cold=False, s=1): # y: its foot
    b = path('M-18,-190 L18,-190 L18,-160 Q48,-146 48,-116 L48,0 L-48,0 L-48,-116 Q-48,-146 -18,-160Z', '#eef6fa') + f'<path d="M-46,-84 L46,-84 L46,-2 L-46,-2Z" fill="{fill}"/>' + (''.join(dot(k, -10 - (k % 3) * 4, 5, '#a8733a') for k in range(-38, 42, 8)) if yeast else '')
    if ball: b += path('M-20,-196 L-20,-178 L20,-178 L20,-196 Q34,-206 50,-196 Q74,-176 66,-142 Q58,-122 48,-138 Q48,-166 34,-172Z', '#ef7f9a')
    return g(b + (rect(-22, -66, 44, 40, PAPER, 5) + big(0, -36, str(lab), 28) if lab else ''), x, y, s)
def jar(x, y, salt=False, thread=True, s=1, water='#cfe9f7', lid=False): # y: its foot
    b = rect(-62, -170, 124, 170, '#f1f8fb', 12) + f'<rect x="-59" y="-136" width="118" height="133" fill="{water}"/>' + (path('M-58,-3 Q-30,-28 0,-24 Q34,-28 58,-3Z', PAPER, 3) if salt else '')
    if thread: b += thin(0, -178, 0, -48, '#8a5fb0', 4) + circ(0, -40, 13, YEL) + dot(-4, -40, 2.5) + dot(4, -40, 2.5) + g(rect(-80, -8, 150, 16, AMB, 2) + poly([(-80, -8), (-102, 0), (-80, 8)], '#f4dcb0'), 0, -178)
    return g(b + (rect(-66, -192, 132, 26, '#b9784f', 5) if lid else ''), x, y, s)
def bowl(x, y, s=1, fill='#cfe9f7'): return g(path('M-80,-20 Q-70,60 0,60 Q70,60 80,-20Z', STEEL) + el(0, -20, 80, 24, fill), x, y, s)
def cup(x, y, s=1, f='#cfe9f7'): return g(path('M-34,-44 L34,-44 L27,46 L-27,46Z', STEEL) + el(0, -44, 34, 10, f), x, y, s)
def glass(x, y, s=1): return g('<path class="o" d="M-62,-190 L62,-190 L54,0 L-54,0Z" fill="#dff1fb" fill-opacity=".5"/>' + thin(-44, -170, -40, -40, PAPER, 6), x, y, s)
def balloon(x, y, s=1, rot=0, f='#ef7f9a'): return g(el(0, 0, 40, 48, f) + poly([(0, 46), (-9, 60), (9, 60)], f), x, y, s, rot)
def limp(x, y, s=1): return g(path('M-54,-14 Q-20,-26 6,-10 L50,-10 L50,10 L6,10 Q-20,26 -54,14 Q-66,0 -54,-14Z', '#ef7f9a'), x, y, s)
def cotton(x, y, s=1): return g(''.join(circ(a, b, r, PAPER) for a, b, r in ((-34, 8, 26), (34, 8, 26), (-12, -16, 28), (16, -14, 26))) + '<ellipse cx="0" cy="8" rx="44" ry="22" fill="#fff"/>', x, y, s)
def heap(x, y, s=1, f=PAPER): return g(path('M-60,26 Q-40,-34 0,-38 Q40,-34 60,26Z', f), x, y, s)
def car(x, y, s=1): return g(path('M-64,16 L-64,-10 L-36,-14 L-20,-40 L28,-40 L44,-12 L66,-8 L66,16Z', RED) + rect(-12, -32, 34, 20, SKY, 3) + circ(-36, 18, 15, INK) + circ(38, 18, 15, INK), x, y, s)
def feather(x, y, s=1): return g(path('M-60,20 Q-20,-50 64,-34 Q50,20 -60,20Z', '#dfe6ef') + thin(-82, 32, 52, -28, INK, 4), x, y, s)
def bread(x, y, s=1): return g(path('M-44,40 L-44,-10 Q-66,-44 -20,-46 L20,-46 Q66,-44 44,-10 L44,40Z', '#f3d9a4') + ''.join(dot(a, b, 4, '#c9a06a') for a, b in ((-20, -20), (10, -6), (-6, 18), (24, 20), (22, -28))), x, y, s)
def crystal(x, y, s=1): return g(poly([(-40, -20), (0, -40), (40, -20), (0, 0)], '#f4fbff') + poly([(-40, -20), (0, 0), (0, 46), (-40, 24)], '#d6ebf5') + poly([(40, -20), (0, 0), (0, 46), (40, 24)], '#bcdcec'), x, y, s)
def cloud(x, y, s=1, f=PAPER): return g(path('M-60,26 a28,28 0 0 1 2,-54 a40,40 0 0 1 74,-12 a32,32 0 0 1 46,38 a22,22 0 0 1 -6,28Z', f), x, y, s)
def moss(x, y, s=1, f='#7a9a3c'): return g(''.join(circ(a, b, r, f) for a, b, r in ((-34, 8, 24), (34, 8, 24), (-10, -12, 28), (16, -6, 26), (0, 14, 24))) + ''.join(thin(a, b, a, b - 12, '#4f6e22', 3) for a, b in ((-34, 6), (-12, -10), (8, 6), (26, 0), (36, 14), (-20, 20))), x, y, s)
def box(x, y, s=1, blocks=True): # the cell: a cardboard box with a door; y: its foot
    return g(rect(-120, -220, 240, 220, '#d9a566', 4) + rect(-46, -120, 92, 120, '#6b4428', 2) + tag(0, -180, 'CELL', 110, 28) + (''.join(rect(-44 + (k % 3) * 30, -30 - (k // 3) * 30, 28, 28, (RED, BLUE, YEL, LEAF, '#8a5fb0', AMB)[k], 2) for k in range(6)) if blocks else ''), x, y, s)
def note(x, y, s=1, rot=0): return g(rect(-64, -36, 128, 72, PAPER, 4) + big(0, -4, 'Make more', 22) + big(0, 22, 'of me', 22), x, y, s, rot)
def vshape(x, y, s=1): return g(rect(-20, -20, 40, 24, '#8a5fb0', 3) + rect(-12, -38, 24, 18, YEL, 3), x, y, s)
def shoebot(x, y, s=1, tags=0): return g(rect(-110, -60, 220, 90, '#c9a06a', 6) + rect(-50, -110, 100, 50, '#d9dfe8', 6) + circ(-20, -86, 10, SKY) + circ(20, -86, 10, SKY) + ''.join(circ(k, 36, 26, INK) + circ(k, 36, 9, STEEL) for k in (-70, 70)) + path('M110,-30 L180,-60 L210,10', w=12) + el(214, 22, 26, 13, STEEL) + ''.join(rect(-100 + k * 70, -46, 60, 50, PAPER, 4) for k in range(tags)), x, y, s)
def need(key, things):
    """The things needed: each one drawn and named, in a grid."""
    n = len(things); c = n if n < 4 else (3 if n < 7 or n == 9 else 4); r = -(-n // c); W, H = 760 / c, 560 / r; b = ''
    for k, (f, *t) in enumerate(things):
        x, y = 20 + W * (k % c + .5), 20 + H * (k // c) + H * (.46 if r == 1 else .36); s = min(1.4, W / 190, H / 190)
        b += g(f, x, y, s) + ''.join(big(x, 20 + H * (k // c) + H * (.72 if r == 1 else .78) + j * 27, w, 23) for j, w in enumerate(t))
    save(key, b)
NINE = ('moves', 'takes in food', 'gets energy from food', 'senses', 'grows', 'gets rid of waste', 'makes young', 'made of cells', 'passes on instructions')
NS = ('moves', 'food', 'energy', 'senses', 'grows', 'waste', 'young', 'cells', 'instructions')
def grid(x, y, cols, rows, w0=250, w=130, h=44, fs=25, marks=None, hh=44): # a table with the names on the left
    n = len(cols); b = rect(x, y, w0 + w * n, hh + h * len(rows), PAPER, 4) + thin(x, y + hh, x + w0 + w * n, y + hh, INK, 4) + ''.join(thin(x + w0 + w * k, y, x + w0 + w * k, y + hh + h * len(rows), INK, 3) for k in range(n))
    b += ''.join(big(x + w0 + w * (k + .5), y + hh * .68, c, fs) for k, c in enumerate(cols) if c)
    for i, r in enumerate(rows):
        yy = y + hh + h * i; b += (thin(x, yy, x + w0 + w * n, yy, GREY, 2) if i else '') + big(x + 14, yy + h * .68, r, fs, a='start')
        if marks: b += ''.join((tick if marks[k][i] else cross)(x + w0 + w * (k + .5), yy + h * .5) for k in range(n) if marks[k] is not None)
    return b

# ---------- opening
save('hook', table(470) + candle(190, 470, 170, 1.25) + palm(480, 380, 1.1) + moong(480, 350, 1.5) + q(330, 130, 80) + big(190, 556, 'a candle flame', 28) + big(560, 556, 'a dry moong seed', 28))
CASES = ((flame(0, 50, 1), 'a flame'), (crystal(0, 0, 1.25), 'a salt crystal'), (moong(0, 0, 2.2), 'a dry seed'), (robot(0, 24, .72), 'a robot'), (wbear(0, 0, .72), 'a water bear'), (virus(0, 0, 1.25), 'a virus'))
save('intro', head('Who of them is alive?') + ''.join(g(f, 140 + (k % 3) * 260, 180 + (k // 3) * 240) + big(140 + (k % 3) * 260, 300 + (k // 3) * 240, n, 27) for k, (f, n) in enumerate(CASES)))
save('summary', table(420) + candle(90, 470, 120, .9) + crystal(210, 440) + moong(300, 460, 1.3) + robot(400, 420, .75) + cloud(520, 130, 1.1) + wbear(290, 540, .5) + virus(520, 440, .9) + kid(680, 330, 1.05, arms=((-82, 88), (70, 110)), long_=True) + lens(540, 300, 40, 60) + q(260, 200, 110))

# ---------- signs, cells
b = head('How do we see that she is alive?') + goat(385, 330, 1.35)
for x, y, s, t in ((110, 170, 'moves', 'she walks'), (330, 130, 'senses', 'she hears you'), (660, 150, 'takes in food', 'leaves'), (115, 300, 'grows', 'a year ago: small'), (690, 330, 'gets energy', 'so she can run'), (170, 510, 'gets rid of waste', 'dung'), (620, 510, 'makes young', 'a kid')): b += big(x, y, s, 27, RED) + big(x, y + 30, t, 24)
save('expl.0.0 term.3', b)
M = [(1, 0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 1, 0, 0), (1, 1, 1, 1, 1, 1, 0), (1,) * 7]
save('expl.0.1', grid(60, 120, ('bus', 'cloud', 'mule', 'goat'), NINE[:7], 300, 95, 56, 26, M) + ''.join(g(f, x, 76, s) for f, x, s in ((rect(-60, -36, 120, 62, YEL, 8) + ''.join(rect(k, -26, 26, 22, SKY, 3) for k in (-50, -14, 22)) + circ(-32, 28, 13, INK) + circ(32, 28, 13, INK), 407, .62), (cloud(0, 0), 502, .58), (mule(0, 0), 592, .36), (goat(0, 0), 688, .36))))
def strand(x, y, c1, c2, L=150, w=12):
    f = lambda a, b: wl([(x + L * (a + (b - a) * k / 20), y + 12 * math.sin((a + (b - a) * k / 20) * 14)) for k in range(21)], c1 if a < .5 else c2, w)
    return wl([(x + L * k / 40, y + 12 * math.sin(k / 40 * 14)) for k in range(41)], INK, w + 6) + f(0, .5) + f(.5, 1)
save('expl.1.1 term.5', head('The kid gets half from each parent') + goat(170, 220, .95) + goat(590, 220, .95, '#b98a5e') + big(190, 350, 'mother', 27) + big(610, 350, 'father', 27) + strand(110, 385, RED, RED) + strand(530, 385, BLUE, BLUE) + ar(275, 400, 330, 430, INK, 5) + ar(520, 400, 470, 430, INK, 5) + goat(385, 470, .6, '#dcb893', False, False) + strand(310, 560, RED, BLUE, 160) + big(540, 566, 'their kid', 27))

# ---------- fire and cells
b = candle(400, 560, 190, 1.35)
for a, c in (((400, 540, 400, 350), BLUE), ((180, 300, 330, 262), BLUE), ((620, 300, 470, 262), BLUE), ((455, 190, 590, 130), RED), ((345, 190, 210, 130), RED), ((400, 128, 400, 74), RED)): b += ar(*a, c, 8)
save('expl.2.0', b + big(520, 480, 'wax goes up', 27, BLUE, 'start') + big(110, 320, 'oxygen', 28, BLUE) + big(690, 320, 'oxygen', 28, BLUE) + big(680, 110, 'heat and light', 28, RED) + big(120, 84, 'water and', 28, RED) + big(120, 118, 'carbon dioxide', 28, RED) + big(400, 54, 'smoke with soot', 28, RED))
match_ = thin(0, 0, 130, 60, INK, 15) + thin(0, 0, 130, 60, '#e8c88f', 9) + circ(0, 0, 11, '#5a2a20')
diya = path('M-60,-14 Q-50,34 0,34 Q50,34 60,-14 Q20,2 -60,-14Z', '#b9633a') + flame(54, -14, .45)
save('expl.2.1', head('Which flame came from the matchstick?') + candle(250, 480, 190, 1.25) + candle(550, 480, 190, 1.25) + g(match_, 60, 530) + g(diya, 700, 530) + q(400, 330, 90))
def three(x, y, d=52): return ''.join(ar(x, y + k * d, x + 70, y + k * d) + big(x + 84, y + k * d + 9, t, 26, a='start') for k, t in enumerate(('energy', 'carbon dioxide', 'water')))
save('expl.3.0 term.6', head('The same three things come out') + thin(30, 322, 770, 322, GREY, 3) + flame(330, 250, 1.3) + ar(190, 150, 275, 180, BLUE) + ar(190, 240, 275, 220, BLUE) + big(110, 156, 'wax', 28, BLUE) + big(110, 250, 'oxygen', 28, BLUE) + three(420, 140) + big(330, 300, 'a flame', 27) + cell(330, 430, 80) + ar(170, 390, 240, 410, BLUE) + ar(170, 480, 240, 460, BLUE) + big(96, 396, 'food', 28, BLUE) + big(90, 490, 'oxygen', 28, BLUE) + three(440, 385) + big(330, 548, 'a cell', 27))
b = head('Two ways to get the energy out') + rect(60, 130, 150, 24, AMB, 2) + big(135, 112, 'wax', 27) + ar(135, 160, 135, 470, RED, 16) + flame(260, 330, 1) + rect(40, 478, 300, 20, WOOD, 2) + big(180, 540, 'a flame: one big drop', 27)
S = [(430 + k * 34, 142 + k * 34) for k in range(10)]; pts = []
for x, y in S: pts += [(x, y), (x + 34, y)]
save('expl.3.1', b + line(pts + [(770, 478)], 7) + ''.join(dot(x + 17, y - 12, 7, RED) for x, y in S) + big(450, 112, 'food', 27) + big(590, 540, 'a cell: many small steps', 27) + big(480, 400, 'at each step a', 24) + big(480, 430, 'little energy', 24) + dot(480, 458, 7, RED))

# ---------- crystals
R = random.Random(4)
save('expl.4.0', f'<rect width="800" height="600" fill="#2b3350"/>' + ''.join(crystal(x, y, s) for x, y, s in ((170, 150, 1.5), (420, 120, 1.1), (640, 180, 1.9), (290, 330, 2.3), (560, 390, 1.6), (110, 440, 1.3), (440, 520, 1), (700, 500, 1.2), (250, 530, .9))))
u = 46; b = head('New pieces settle on the outside')
for i in range(6):
    for j in range(6): b += rect(262 + i * u, 170 + j * u, u, u, '#bcdcec', 3)
for i, j in ((6, 1), (6, 2), (6, 3), (2, -1), (3, -1), (-1, 4)): b += rect(262 + i * u, 170 + j * u, u, u, AMB, 3)
for x, y, a, c in ((110, 170, 200, 210), (100, 400, 190, 394), (690, 190, 605, 210), (700, 400, 610, 374), (560, 96, 470, 130)): b += g(rect(-20, -20, 40, 40, AMB, 3), x, y, .8, 15) + ar(x + (30 if x < 400 else -30), y + 4, a, c, INK, 5)
save('expl.4.1 term.11', b + big(120, 530, 'salty water', 27, BLUE) + big(400, 530, 'the crystal', 27))
b = head('New cells are made inside')
for k, (x, n) in enumerate(((110, 1), (330, 2), (590, 4))):
    o = {1: [(0, 0)], 2: [(-46, 0), (46, 0)], 4: [(-46, -44), (46, -44), (-46, 46), (46, 46)]}[n]; b += ''.join(cell(x + a, 190 + c, 50 if n > 1 else 58) for a, c in o)
b += ar(190, 190, 222, 190) + ar(440, 190, 476, 190) + thin(30, 312, 770, 312, GREY, 3)
def grow(x, h, extra): return g(thin(0, 0, 0, -h, INK, 17) + thin(0, 0, 0, -h, '#dfeec0', 11) + lf(36, 14, -30, 0, -h + 6) + lf(36, 14, -150, 0, -h + 6) + (lf(24, 9, -70, 0, -h) + lf(24, 9, -110, 0, -h) if extra else ''), x, 540)
save('expl.4.2', b + f'<rect x="120" y="540" width="560" height="70" fill="#8a5a3a"/>' + thin(120, 540, 680, 540, INK, 4) + grow(250, 90, 0) + ar(350, 460, 430, 460) + grow(540, 130, 1) + ptr(690, 380, 556, 388) + big(700, 364, 'a new leaf', 25))

# ---------- seeds
b = head('A moong seed, opened') + path('M210,160 Q60,180 66,330 Q80,480 220,470 Q330,450 330,310 Q320,160 210,160Z', '#f4efcf') + path('M590,160 Q740,180 734,330 Q720,480 580,470 Q470,450 470,310 Q480,160 590,160Z', '#f4efcf') + path('M210,160 Q60,180 66,330 Q80,480 220,470', 'none', 14, '#6f9c3a')
b += root([(300, 300), (318, 260), (312, 215)], 14) + lf(30, 11, 118, 296, 300, '#dfe8a8') + lf(30, 11, 78, 302, 300, '#dfe8a8')
save('expl.5.0', b + ptr(400, 130, 314, 226) + big(400, 118, 'the baby plant', 27) + big(190, 345, 'food', 30) + big(610, 345, 'food', 30) + ptr(90, 530, 84, 410) + big(120, 556, 'the green coat', 27) + big(420, 405, 'two', 25) + big(420, 433, 'halves', 25))
b = head('One seed on wet cotton')
for k, t in enumerate(('dry', 'swollen', 'a root', 'a root and a shoot')):
    x = 110 + k * 190; b += f'<rect x="{x - 84}" y="400" width="168" height="70" rx="26" fill="{WET}" stroke="{INK}" stroke-width="4"/>' + big(x - (10 if k == 3 else 0), 520, t, 26 if k < 3 else 24)
    if k > 1: b += root([(x + 20, 385), (x + 46, 410), (x + 38, 446)], 10)
    if k > 2: b += thin(x - 6, 370, x - 20, 260, INK, 17) + thin(x - 6, 370, x - 20, 260, '#dfeec0', 11) + lf(30, 12, -40, x - 20, 262) + lf(30, 12, -140, x - 20, 262)
    b += moong(x, 380, 1.1 if k == 0 else 1.6) + (ar(x + 78, 340, x + 112, 340, INK, 5) if k < 3 else '')
save('expl.5.1', b)

# ---------- viruses
b = head('All three drawn to the same scale') + circ(270, 330, 210, CELL) + circ(240, 320, 74, NUC) + bact(610, 330, .28) + f'<circle cx="610" cy="470" r="1.6" fill="{RED}"/>' + ar(690, 470, 622, 470, RED, 5)
save('expl.6.0 term.12', b + big(270, 576, 'a cell from your nose', 27) + big(640, 296, 'a bacterium', 27) + big(690, 445, 'a cold virus:', 26) + big(690, 510, 'the red dot', 26, RED))
def box4(k, body, t): x, y = (20, 20) if k == 0 else (405, 20) if k == 1 else (20, 305) if k == 2 else (405, 305); return rect(x, y, 375, 275, '#fffaf0', 10) + g(body, x + 187, y + 120) + num(x + 30, y + 32, k + 1) + big(x + 187, y + 258, t, 25)
C0 = circ(20, 10, 92, CELL) + circ(-6, 30, 30, NUC)
save('expl.6.1', box4(0, C0 + virus(-96, -46, .62), 'a virus touches a cell') + box4(1, C0 + squig(40, -24, 1.1), 'the instructions are inside') + box4(2, C0 + squig(70, 40, 1) + ''.join(virus(x, y, .36) for x, y in ((30, -40), (62, -14), (-24, -32))), 'the cell builds viruses') + box4(3, g(C0, 0, 0) + ''.join(virus(x, y, .36) for x, y in ((20, -20), (60, 10), (130, -40), (150, 20), (110, 84), (-100, -50), (-110, 20), (60, -100))), 'the new viruses come out'))
save('term.13', circ(400, 290, 200, CELL) + circ(340, 320, 62, NUC) + ''.join(virus(x, y, .5) for x, y in ((420, 170), (480, 230), (440, 300), (520, 320), (460, 390), (370, 420))) + big(400, 556, 'the host cell builds new viruses', 28) + ptr(180, 90, 400, 158) + big(150, 72, 'a new virus', 26))

# ---------- robots, lines
M = [(1, 0, 0, 1, 0, 0, 0, 0, 0), (1,) * 9]
save('expl.7.0', grid(50, 20, ('', ''), NINE, 320, 190, 46, 25, M, 136) + robot(465, 100, .55) + puppy(645, 98, .8))
b = head('Three sentences, three troublemakers')
for y, t, t2, f in ((90, 'Living beings', 'can have young.', mule(0, 10, .55)), (250, 'What takes in fuel, grows and', 'makes waste is alive.', flame(0, 50, .9)), (410, 'Living beings are', 'busy using energy.', moong(0, 0, 1.9))): b += rect(30, y, 480, 130, PAPER, 10) + big(270, y + 56, t, 28) + big(270, y + 94, t2, 28) + ar(524, y + 65, 580, y + 65) + g(f, 690, y + 62)
save('expl.8.0', b)
mix = lambda k: f'rgb({225 + int(21 * k)},{int(45 + 165 * k)},{int(40 + 10 * k)})'
save('expl.8.1', ''.join(f'<rect x="{40 + i * 6}" y="240" width="7" height="170" fill="{mix(i / 119)}"/>' for i in range(120)) + rect(40, 240, 720, 170, 'none', 4) + big(100, 460, 'red', 30) + big(700, 460, 'yellow', 30) + ''.join(ar(x, 160, x, 226, INK, 6) for x in (250, 400, 550)) + big(400, 130, 'Does orange begin here, or here, or here?', 30))

# ---------- how life began
def mjar(x, closed): return rect(x - 110, 230, 220, 260, '#eef6fa', 16) + path(f'M{x - 80},470 Q{x - 84},400 {x - 10},396 Q{x + 80},390 {x + 82},470Z', '#c9523d') + el(x + 20, 434, 20, 13, '#f2cfae') + (path(f'M{x - 126},270 Q{x - 120},212 {x},212 Q{x + 120},212 {x + 126},270 Q{x + 100},250 {x},250 Q{x - 100},250 {x - 126},270Z', PAPER) + thin(x - 116, 262, x + 116, 262, '#b9784f', 6) if closed else '')
save('expl.9.0', head("Redi's two jars with meat") + mjar(210, 0) + mjar(590, 1) + fly(150, 170) + fly(270, 300, .9, 20) + fly(560, 196) + fly(690, 150, .9, -10) + ''.join(maggot(x, y, 1, r) for x, y, r in ((160, 440, 10), (190, 412, -20), (240, 410, 15), (272, 446, -10), (210, 458, 0))) + big(210, 540, 'open: maggots', 28) + big(590, 540, 'under cloth: none', 28))
b = head('From the beginning of the Earth until today') + f'<rect x="60" y="300" width="680" height="30" fill="#dfe6ee"/><rect x="60" y="300" width="151" height="30" fill="{RED}"/>' + rect(60, 300, 680, 30, 'none', 3) + circ(60, 210, 46, '#c9523d') + ptr(60, 258, 60, 300)
save('expl.9.1', b + thin(211, 300, 211, 380, INK, 3) + thin(740, 300, 740, 250, INK, 3) + big(190, 190, '450 crore', 26, a='start') + big(190, 220, 'years ago:', 26, a='start') + big(190, 250, 'the Earth forms', 26, a='start') + big(211, 412, 'about 350 crore years ago:', 26) + big(211, 444, 'the oldest signs of life', 26) + kid(690, 150, .55, long_=True) + big(600, 180, 'you', 27) + big(600, 210, 'today', 27) + big(400, 530, 'How did it begin, in the red part?', 28, RED))
save('expl.9.2', circ(400, 330, 200, '#e9f4fa') + f'<path d="M207,385 A200,200 0 0 0 593,385Z" fill="#8fc7e8"/>' + thin(207, 385, 593, 385, INK, 4) + f'<circle cx="400" cy="330" r="200" fill="none" stroke="{INK}" stroke-width="5"/>' + thin(330, 90, 370, 262, '#7a8296', 10) + thin(470, 90, 430, 262, '#7a8296', 10) + line([(372, 262), (386, 250), (396, 274), (410, 250), (428, 264)], 7, f'stroke="{AMB}"') + big(400, 320, 'a spark', 27) + big(290, 250, 'gases', 27) + big(400, 460, 'water', 30) + big(190, 120, 'two wires', 27) + ptr(260, 112, 334, 110))

# ---------- the optional cards
b = head('What a water bear does when the moss dries') + wbear(190, 190, .85) + big(190, 290, 'walking in wet moss', 25) + wbear(610, 190, .68, 10) + big(610, 290, 'the legs are pulled in', 25) + tun(610, 430, 1.1) + big(610, 520, 'a dry tun, waiting', 25) + f'<ellipse cx="190" cy="425" rx="150" ry="66" fill="#bfe3f5"/>' + wbear(190, 420, .8) + big(190, 520, 'awake in a drop of rain', 25)
save('expl.10.0', b + ar(345, 190, 455, 190) + ar(610, 306, 610, 370) + ar(520, 430, 370, 430) + ar(190, 345, 190, 306))
def bring(x, y, s=1): return g(rect(-150, -84, 300, 168, '#e4f2d8', 80) + f'<ellipse cx="0" cy="0" rx="92" ry="44" fill="none" stroke="{INK}" stroke-width="18"/><ellipse cx="0" cy="0" rx="92" ry="44" fill="none" stroke="#4f9a5a" stroke-width="11"/><path d="M42,-39 Q76,-30 88,-12" fill="none" stroke="{RED}" stroke-width="12"/>', x, y, s)
save('expl.11.0', head("The virus's instructions are copied too") + bring(400, 190) + ptr(640, 110, 476, 164) + big(690, 92, 'hidden', 26, RED) + ptr(216, 166, 314, 184) + big(110, 150, "the bacterium's", 25) + big(110, 180, 'own instructions', 25) + ar(340, 290, 250, 370) + ar(460, 290, 550, 370) + bring(210, 460, .9) + bring(590, 460, .9) + foot('two new bacteria, each with both'))
AT = {'O': '#e8705a', 'C': '#4d5468', 'H': '#f4f4f4', 'N': '#6fa8e0', '': '#d9c27a'}
def atom(x, y, l, r=24): return circ(x, y, r, AT[l]) + (big(x, y + r * .36, l, r, PAPER if l == 'C' else INK) if l else '')
b = head('The atoms in 100 grams of you')
for x, l, n, h in ((120, 'O', 'oxygen', 260), (270, 'C', 'carbon', 72), (420, 'H', 'hydrogen', 40), (570, 'N', 'nitrogen', 12), (700, '', 'others', 16)): b += rect(x - 45, 360 - h, 90, h, AT[l], 3) + big(x, 392, n, 24) + big(x, 348 - h, {'O': '65 g', 'C': '18 g', 'H': '10 g', 'N': '3 g', '': '4 g'}[l], 25)
save('expl.12.0', b + atom(90, 475, 'O', 30) + atom(66, 510, 'H', 19) + atom(116, 510, 'H', 19) + big(90, 566, 'in water', 25) + atom(290, 480, 'N', 27) + atom(334, 480, 'N', 27) + atom(300, 524, 'O', 22) + atom(338, 524, 'O', 22) + big(312, 570, 'in air', 25) + ''.join(atom(520 + k * 36 + (r_ % 2) * 18, 470 + r_ * 30, 'C', 18) for r_ in range(3) for k in range(4)) + big(590, 570, 'in coal', 25))
save('expl.13.0', head('New stuff goes in, old stuff goes out') + kid(400, 240, 1.35, long_=True) + ''.join(ar(200, y, 300, y + 20, BLUE) + big(110, y + 8, t, 28, BLUE) for y, t in ((170, 'food'), (280, 'water'), (390, 'oxygen'))) + ''.join(ar(500, y + 20, 600, y) + big(700, y + 8, t, 27, RED) for y, t in ((170, 'heat'), (280, 'waste'))) + ar(500, 410, 590, 390) + big(695, 386, 'carbon', 27, RED) + big(695, 418, 'dioxide', 27, RED) + foot('and you are still you'))
sp = ' '.join(f'{"M" if k == 0 else "L"}{220 + (150 - k * 1.9) * math.cos(k * .2):.0f},{300 + (90 - k * 1.14) * math.sin(k * .2):.0f}' for k in range(76))
save('expl.13.1', head('The shape stays, the stuff changes') + el(220, 300, 170, 104, '#a9d8ef') + path(sp, w=6, col=BLUE) + ar(30, 210, 110, 250, BLUE) + big(74, 180, 'water in', 26, BLUE) + ar(220, 410, 220, 480) + big(220, 515, 'water out below', 26, RED) + candle(590, 470, 130, 1.3, pl=False) + ar(440, 330, 535, 300, BLUE) + big(470, 370, 'air in', 26, BLUE) + big(700, 440, 'wax in', 26, BLUE) + ar(700, 410, 620, 340, BLUE) + ar(640, 200, 720, 150) + big(690, 120, 'hot gas out', 26, RED))
b = table(500) + plantpot(200, 430, 1.2) + ''.join(lf(13, 6, a, 200 + k * 16, 250 - abs(k) * 3, '#7cc46a') for k in range(-3, 4) for a in (-60, -120)) + thin(140, 268, 260, 268, '#3f7f33', 5)
b += path('M200,390 Q330,420 400,330', w=5, col=RED) + rect(400, 270, 130, 130, '#b08d57', 8) + circ(465, 335, 34, PAPER) + thin(465, 335, 484, 310, INK, 5) + line([(530, 335), (590, 300)], 6) + rect(580, 130, 190, 330, PAPER, 4) + wl([(600, 300), (640, 300), (655, 220), (675, 330), (692, 300), (750, 300)], RED, 6) + hand(112, 210, .62, 205)
save('expl.14.0', b + big(465, 438, 'instrument', 25) + big(675, 490, "the plant's answer", 25) + big(120, 120, 'a touch', 27))
save('expl.15.0', rect(30, 30, 350, 230, PAPER, 12) + big(205, 90, 'Is it alive?', 34) + big(205, 150, 'Look for cells', 27) + big(205, 186, 'and instructions.', 27) + lens(205, 222, 18, 20).replace('width="84"', 'width="40"') + rect(420, 30, 350, 230, PAPER, 12) + big(595, 90, 'Is it aware?', 34) + big(595, 150, 'Nobody has', 27) + big(595, 186, 'a test for that yet.', 27) + q(595, 250, 44) + table(540) + candle(150, 540, 110, .95) + tree(400, 440, 1) + kid(640, 380, .8, long_=True))

# ---------- steps: seeds
save('setup.e1.0', palm(400, 380, 1.5) + moong(310, 340, 1.7) + pebble(470, 340, 1.5) + big(300, 250, 'a moong seed', 28) + big(510, 250, 'a pebble', 28) + head('Which one is alive?', 34))
def three_plates(r=True, wet=(1, 1, 0), fill=True, y=300): return ''.join(plate(140 + k * 260, y, 118, 62, WET if wet[k] else True) + (six(140 + k * 260, y - 6, (moong, pebble, moong)[k], .72, 42, 30) if fill else '') + num(140 + k * 260, y + 100, k + 1) for k in range(3))
save('setup.e1.1', head('What will happen on each plate?') + ''.join(plate(140 + k * 260, 300, 118, 62, False) + num(140 + k * 260, 400, k + 1) + q(140 + k * 260, 200, 60) + big(140 + k * 260, 460, a, 26) + big(140 + k * 260, 492, c, 26) for k, (a, c) in enumerate((('seeds on', 'wet cotton'), ('pebbles on', 'wet cotton'), ('seeds on', 'dry cotton')))))
save('setup.e1.2', three_plates() + big(140, 470, 'wet, 6 seeds', 26) + big(400, 470, 'wet, 6 pebbles', 26) + big(660, 470, 'dry, 6 seeds', 26) + drop(140, 180, 1.3) + drop(400, 180, 1.3))
save('setup.e1.3', head('Once a day, for four days') + ''.join(plate(140 + k * 260, 330, 118, 62, WET if k < 2 else True) + num(140 + k * 260, 430, k + 1) for k in range(3)) + q(140, 350, 50) + q(400, 350, 50) + q(660, 350, 50) + spoon(100, 190, -25, .8, True) + drop(110, 240, .9) + drop(400, 220, 1.3) + drop(660, 220, 1.3) + thin(620, 180, 700, 262, RED, 8) + ruler(290, 500, 9, 22))
save('setup.e1.4', head('Day 5: water for plate 3') + ''.join(num(140 + k * 200, 500, k + 1) for k in range(2)) + plate(140, 430, 84, 42, WET) + plate(340, 430, 84, 42, WET) + q(140, 446, 38) + q(340, 446, 38) + plate(620, 400, 150, 76) + six(620, 394, moong, .9, 52, 36) + num(620, 520, 3) + spoon(560, 200, -25, 1, True) + drop(570, 256, 1.1) + drop(600, 300, .9))
SAY = bub(230, 110, 360, 110, 'What I think') + bub(560, 250, 360, 110, 'What I saw') + bub(270, 400, 300, 110, 'Why') + kid(650, 480, .8, long_=True)
save('setup.e1.5 setup.e2.4 setup.e3.4', SAY)
# ---------- steps: yeast
yg = lambda x, y, n, sx, sy, seed=2: ''.join(el(round(x + random.Random(seed * 99 + k).uniform(-sx, sx)), round(y + random.Random(seed * 77 + k).uniform(-sy, sy)), 7, 5, '#b98a4e') for k in range(n))
save('setup.e2.0', palm(400, 420, 1.5) + yg(390, 380, 44, 100, 24) + lens(390, 300, 90, -40) + ''.join(el(390 + a, 300 + c, 19, 13, '#b98a4e', r_) for a, c, r_ in ((-40, -20, 20), (14, -36, -10), (-8, 20, 40), (40, 16, 5), (-50, 34, -30))) + head('Grains of dried yeast'))
def bots(ball=True): return bottle(140, 400, 1, '#f6cdb4', True, ball) + bottle(400, 400, 2, '#b9dcf2', True, ball) + bottle(660, 400, 3, '#f6cdb4', False, ball)
save('setup.e2.1', head('2 teaspoons of sugar in each bottle') + bots() + ''.join(big(x, 448, a, 26) + big(x, 482, c, 26) for x, a, c in ((140, 'warm water', 'and yeast'), (400, 'cold water', 'and yeast'), (660, 'warm water,', 'no yeast'))) + foot('½ cup of water in each, 1 teaspoon of yeast in 1 and 2', 25))
ck = lambda x, y, r=74: circ(x, y, r, PAPER) + f'<path d="M{x},{y} L{x},{y - r + 4} A{r - 4},{r - 4} 0 0 1 {x},{y + r - 4}Z" fill="#f9d9a0"/>' + ''.join(thin(x + (r - 14) * math.cos(a), y + (r - 14) * math.sin(a), x + (r - 4) * math.cos(a), y + (r - 4) * math.sin(a), INK, 4) for a in [k * math.pi / 6 for k in range(12)]) + thin(x, y, x, y - r + 20, INK, 6) + dot(x, y, 7)
save('setup.e2.2', bots(False) + ''.join(q(x, 190, 64) for x in (140, 400, 660)) + ck(250, 510, 62) + big(540, 500, 'look after 10 minutes', 27) + big(540, 540, 'and after 30 minutes', 27))
save('setup.e2.3', balloon(210, 220, 2.9) + f'<ellipse cx="210" cy="225" rx="117" ry="24" fill="none" stroke="{BLUE}" stroke-width="8"/>' + big(210, 440, 'once around', 27) + ar(350, 240, 430, 240) + thin(450, 236, 744, 236, BLUE, 8) + ruler(442, 250, 12, 24) + big(600, 350, 'then straight', 27) + big(600, 384, 'on the ruler', 27))
# ---------- steps: salt
save('setup.e3.0', el(400, 430, 290, 96, '#3a4258') + heap(400, 410, 1.9) + lens(400, 250, 110, 35) + q(400, 290, 110))
save('setup.e3.1', table(410) + jar(160, 450, True, s=1.25) + jar(420, 450, s=1.25) + el(660, 450, 110, 38, '#3a4258') + ''.join(el(x, y, 13, 8, '#cfe9f7') for x, y in ((620, 444), (660, 460), (700, 440), (652, 430))) + big(160, 510, 'very salty', 26) + big(160, 540, 'water', 26) + big(420, 510, 'plain', 26) + big(420, 540, 'water', 26) + big(660, 520, 'salty drops', 26))
save('setup.e3.2', table(330) + jar(130, 360, True, False, 1.1) + jar(300, 360, False, False, 1.1) + q(130, 290, 60) + q(300, 290, 60) + rect(440, 60, 330, 470, PAPER, 6) + ''.join(big(510, 110 + k * 150 + 50, f'day {d_}', 27) + rect(590, 84 + k * 150, 150, 120, '#fffaf0', 4) for k, d_ in enumerate((3, 5, 7))) + lens(200, 470, 38, 20) + pencil(430, 560, -30))
save('setup.e3.3', grid(70, 30, ('salt thread', 'seedling'), NINE, 330, 165, 50, 26, None, 60) + pencil(700, 540, -50))

# ---------- steps: tray, candle
TEN = ((pebble(0, 0, 1.3), 'pebble'), (moong(0, 0, 1.2), 'moong seed'), (candle(0, 34, 62, 1, False, False), 'candle'), (lf(40, 20, -20, -38, 12), 'fresh leaf'), (lf(40, 20, 15, -38, -6, '#b98a4e'), 'dry leaf'), (heap(0, 10, .7), 'salt'), (car(0, 4, .8), 'toy car'), (wl([(-40, 0), (-20, -18), (0, 8), (20, -14), (40, 6)], '#8a5fb0', 5), 'thread'), (feather(0, 0, .75), 'feather'), (bread(0, 0, .8), 'bread'))
save('setup.a1.0', rect(16, 60, 768, 470, STEEL, 34) + rect(40, 84, 720, 422, '#e9edf3', 22) + ''.join(g(f, 112 + (k % 5) * 144, 190 + (k // 5) * 205, 1.15) + big(112 + (k % 5) * 144, 262 + (k // 5) * 205, t, 23) for k, (f, t) in enumerate(TEN)))
SIGN = ''.join(tag(140 + k * 260, 540, t, 220, 27) for k, t in enumerate(('alive', 'not alive', 'once alive')))
save('setup.a1.1', kid(400, 200, 1.3, arms=((-90, 110), (96, 90)), long_=True) + lens(540, 300, 44, 130) + moong(540, 300, .9) + SIGN)
save('setup.a1.2', ''.join(g(f, 90 + (k % 5) * 155, 90 + (k // 5) * 130, .85) for k, (f, t) in enumerate(TEN)) + ''.join(ar(x, 290, x, 490, INK, 5) for x in (140, 400, 660)) + ''.join(rect(x - 34, 350, 68, 68, YEL, 6) + q(x, 402, 50) for x in (140, 400, 660)) + SIGN)
def adult(x, y, s=1, arms=((-70, 90), (70, 90)), c='#3a86b8', **k): return kid(x, y, s, c, arms, True, **k)
save('setup.a2.0', table(470) + adult(560, 250, 1.25, ((-90, 90), (60, 110))) + table(470) + candle(330, 490, 100, 1.1) + g(thin(0, 0, 100, -10, '#e8c88f', 8), 345, 345) + cup(700, 470, 1) + big(700, 556, 'water', 26) + kid(90, 340, .85, arms=((-40, 100), (40, 100)), sit=False) + table(540, '#e9c48f') + ''.join((thin(140, 556, 300, 556, INK, 4), big(220, 590, "an arm's length", 25))))
save('setup.a2.1', table(490) + candle(300, 500, 120, 1.15) + spoon(300, 180, -12, 1.2) + hand(520, 130, .9, -12) + thin(200, 200, 200, 262, INK, 4) + thin(188, 200, 212, 200, INK, 4) + thin(188, 262, 212, 262, INK, 4) + big(110, 226, 'three', 25) + big(110, 254, 'fingers', 25) + spoon(560, 530, 0, .8) + big(620, 480, 'the other cold spoon', 25) + big(600, 260, "a grown-up's hand", 25))
save('setup.a2.2', table(490) + candle(360, 500, 80, 1, True) + g(glass(0, 0, 1.25), 360, 340) + hand(450, 190, .95, -18) + ar(210, 200, 210, 330) + big(600, 420, 'What will happen?', 28))
save('setup.a2.3', table(490) + candle(290, 500, 130, 1.2) + g(rect(-24, 0, 48, 150, '#cfe3f2', 5) + thin(0, 0, 0, -20, INK, 5), 480, 240, 1, -38) + hand(570, 350, .95, 10) + big(600, 470, 'the second candle', 26))
save('setup.a2.4', rect(90, 50, 620, 440, PAPER, 6) + thin(400, 50, 400, 490, INK, 4) + thin(90, 120, 710, 120, INK, 4) + big(245, 96, 'signs we saw', 29) + big(555, 96, "signs we didn't see", 29) + pencil(640, 470, -50, 1.2) + big(400, 556, 'So: is the flame alive?', 30))
# ---------- steps: virus, robot, string
F = table(470, '#e3d2b4')
save('setup.a4.0', F + box(210, 500, 1.15) + kid(560, 290, 1.1, arms=((-80, 110), (90, 60)), cap=True) + note(680, 340) + big(210, 548, 'the cell', 27) + big(560, 556, 'the virus', 27))
save('setup.a4.1', F + box(230, 500, 1.15, False) + kid(560, 290, 1.1, arms=((-150, 110), (70, 110)), cap=True) + note(350, 420, .9, -8) + ar(300, 424, 250, 428))
save('setup.a4.2', F + box(170, 500, 1.05, False) + adult(420, 340, 1.05, ((-70, 110), (70, 110)), sit=True) + note(420, 510, .8) + ''.join(vshape(x, 540) for x in (270, 320, 560)) + ''.join(rect(520 + k * 32, 500, 28, 28, (RED, BLUE, LEAF)[k], 2) for k in range(3)) + kid(680, 320, .95, cap=True))
save('setup.a4.3', F + adult(240, 360, 1.15, sit=True) + kid(560, 380, 1.05, sit=True) + q(400, 260, 120) + big(400, 100, 'Is a virus alive?', 32))
save('setup.a5.0', table(330) + robot(120, 270, 1) + plantpot(290, 320, 1) + grid(400, 30, ('toy', 'plant'), NS, 190, 90, 50, 25) + big(120, 400, 'the toy', 27) + big(290, 420, 'the plant', 27))
save('setup.a5.1', grid(230, 20, ('toy', 'plant'), NS, 200, 110, 50, 26) + hand(600, 440, .9, 20) + big(440, 560, 'How many ticks in each column?', 29))
save('setup.a5.2', rect(110, 30, 580, 500, PAPER, 6) + robot(400, 290, 1.7, '#f4f4f8') + ''.join(thin(x1, y1, x2, y2, INK, 3) + q(x2 + d_, y2 + 16, 48) for x1, y1, x2, y2, d_ in ((330, 160, 220, 120, -24), (480, 160, 570, 120, 26), (300, 330, 210, 370, -24), (500, 330, 590, 370, 26))) + pencil(700, 520, -45, 1.2))
ROPE = path('M60,300 Q220,260 400,300 T740,290', w=12) + path('M60,300 Q220,260 400,300 T740,290', w=6, col=RED)
ENDS = tag(130, 220, 'surely alive', 200, 26) + tag(640, 220, 'surely not alive', 230, 26)
save('setup.a6.0', ROPE + ENDS + ''.join(g(rect(-54, -34, 108, 68, PAPER, 6) + big(0, 8, t, 22), 86 + (k % 6) * 126, 430 + (k // 6) * 92) for k, t in enumerate(('stone', 'crystal', 'fire', 'robot', 'cloud', 'virus', 'dry seed', 'bacterium', 'mule', 'tree', 'you', ''))) + big(716, 516, 'water', 21) + big(716, 540, 'bear', 21))
save('setup.a6.1', F.replace('470', '400') + adult(150, 250, .85, sit=True) + kid(400, 240, .85, arms=((-60, 90), (70, -60)), sit=True) + kid(650, 250, .85, '#7ab648', sit=True) + g(ROPE, 0, 140) + rect(440, 120, 90, 70, PAPER, 6) + q(485, 176, 50))
save('setup.a6.2', ROPE + ENDS + pencil(400, 330, -90, 1.4).replace('translate(400 330)', 'translate(400 232)').replace('rotate(-90)', 'rotate(90)') + q(400, 190, 80) + kid(400, 470, .7, arms=((-60, 80), (20, -60))))
# ---------- steps: challenges, games, museum
save('setup.c1.2', shoebot(360, 330, 1.5, 3) + big(400, 90, 'One tag for each test', 32) + foot('What will it compare with?', 30))
save('setup.c2.0', plate(210, 340, 150, 70, WET) + moong(210, 325, 1.7) + jar(590, 440, False, False, 1.4, '#f1f8fb', True) + moong(570, 420, 1.1) + moong(614, 424, 1.1) + big(210, 480, 'on wet cotton', 28) + big(590, 500, 'in a dry jar', 28) + head('What wakes a seed up?', 34))
save('setup.c2.1', ''.join(moong(x, y, .8, r_) for x, y, r_ in ((330, 110, 20), (372, 150, -10), (350, 190, 40))) + jar(360, 480, False, False, 1.5, '#f1f8fb') + ''.join(moong(300 + (k % 4) * 38, 464 - (k // 4) * 24, .75) for k in range(8)) + rect(300, 330, 120, 54, PAPER, 4) + big(360, 366, 'date', 26) + rect(560, 400, 180, 34, '#b9784f', 6) + big(650, 470, 'the lid', 27) + ar(360, 50, 360, 90))
save('setup.c2.2', jar(150, 440, False, False, 1.2, '#f1f8fb', True) + six(150, 400, moong, .7, 36, 26) + ar(240, 330, 300, 330) + plate(400, 360, 100, 52, WET) + six(400, 352, moong, .7, 38, 26) + sheet(540, 90, 220, 400) + ''.join(big(650, 140 + k * 62, f'month {k + 1}: __', 26) for k in range(5)) + foot('6 seeds each month', 29))
MAT = lambda y=300, h=190: ''.join(rect(30 + k * 255, y, 230, h, f, 10) + big(145 + k * 255, y + 46, t, 28) for k, (t, f) in enumerate((('alive', '#cfe8a8'), ('not alive', '#f5b8a8'), ('argue it', '#f9dc8c'))))
SC = ''.join(rect(22 + k * 85, 60, 78, 100, '#dff0c8', 6) + big(61 + k * 85, 118, t, 21 if len(t) < 7 else 18) for k, t in enumerate(('move', 'food', 'energy', 'sense', 'grow', 'waste', 'young', 'cells', 'pass on')))
save('setup.g1.0', SC + big(400, 42, '9 sign cards', 26) + MAT(230, 170) + ''.join(rect(220 + k * 4, 440 - k * 4, 90, 120, '#8fb6e0', 6) for k in range(4)) + big(140, 510, 'mystery', 25) + big(140, 540, 'cards', 25) + bowl(560, 500, .9, YEL) + big(690, 520, 'tokens', 25))
save('setup.g1.1', SC + kid(290, 330, 1.05, arms=((-70, 100), (96, 60)), long_=True) + rect(390, 250, 250, 220, PAPER, 10) + flame(515, 370, .9) + big(515, 440, 'a candle flame', 27))
save('setup.g1.2', SC + MAT(310, 220) + rect(330, 180, 120, 110, PAPER, 8) + q(390, 260, 64) + hand(480, 250, .7, 10) + ar(390, 296, 390, 344, INK, 5))
save('setup.g1.3', rect(60, 90, 310, 360, PAPER, 14) + rect(430, 90, 310, 360, PAPER, 14) + moong(215, 240, 3).replace('#6f9c3a', '#d9bb8f') + tun(585, 240, 1.7) + big(215, 380, 'a dry', 28) + big(215, 416, 'karamani seed', 28) + big(585, 380, 'a dried-up', 28) + big(585, 416, 'water bear', 28) + big(400, 530, 'Which signs could you see today?', 30))
save('setup.g1.4', ''.join(circ(90 + (k % 4) * 54, 460 - (k // 4) * 54, 24, YEL) for k in range(10)) + big(170, 540, 'your tokens', 28) + rect(380, 90, 390, 400, '#f9dc8c', 14) + big(575, 145, 'argue it', 32) + ''.join(g(rect(-54, -70, 108, 140, PAPER, 8) + q(0, 22, 60), 450 + k * 125, 300, 1, (k - 1) * 6) for k in range(3)))
def nsheet(x, t): return rect(x, 90, 230, 400, PAPER, 8) + big(x + 115, 130, t, 26) + ''.join(rect(x + 16, 150 + k * 37, 28, 28, '#fffaf0', 3) + big(x + 54, 173 + k * 37, n, 22, a='start') for k, n in enumerate(NS)) + f'<rect x="{x + 6}" y="402" width="218" height="80" rx="16" fill="none" stroke="{RED}" stroke-width="6"/>'
save('setup.g2.2', nsheet(25, 'flame') + nsheet(285, 'dry seed') + nsheet(545, 'robot') + foot('Who has a tick in the red ring?', 30))

def brickw(x, y, w, h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c0694a"/>' + ''.join(thin(x, y + k * 40, x + w, y + k * 40, '#e0b49c', 3) + ''.join(thin(x + j * 84 + (k % 2) * 42, y + k * 40, x + j * 84 + (k % 2) * 42, y + k * 40 + 40, '#e0b49c', 3) for j in range(int(w // 84) + 1)) for k in range(h // 40))
# Water Bear Hunt: one picture for each step
b = brickw(0, 0, 395, 480) + '<rect y="480" width="395" height="120" fill="#cdb48a"/>' + ''.join(moss(x, y, .42) for x, y in ((196, 130), (232, 205), (176, 222))) + adult(85, 300, .95, ((-50, 100), (88, -60))) + kid(300, 345, .85, arms=((-82, -140), (56, 100)))
b += '<rect x="395" width="405" height="600" fill="#f3ead2"/>' + thin(395, 0, 395, 600, INK, 5) + rect(450, 60, 300, 270, '#27305c', 6) + thin(600, 60, 600, 330, INK, 5) + '<path d="M690,110 a42,42 0 1 0 22,66 a34,34 0 0 1 -22,-66Z" fill="#fdf0b8"/>' + rect(425, 330, 350, 26, '#d9c09a', 4) + bowl(600, 300, 1.15) + moss(600, 268, .8)
save('setup.a3.0', b + tag(197, 540, '1. one clump', fs=30) + tag(600, 410, '2. into the bowl', fs=30) + big(600, 480, 'Leave the moss in the', 28) + big(600, 516, 'water overnight.', 28))
b = table(400) + el(270, 470, 220, 66, '#3a4258') + ''.join(el(x, y, 17, 9, '#8fd0f0') for x, y in ((140, 462), (200, 490), (215, 448), (290, 476), (350, 452), (390, 480))) + moss(230, 190, .95) + hand(258, 168, .9, -38) + ''.join(drop(x, y, .7) for x, y in ((214, 270), (242, 320), (222, 372)))
b += g(rect(-62, -120, 124, 240, '#2b3046', 14) + rect(-50, -100, 100, 190, SKY, 4) + circ(-30, 128, 22, GREY), 650, 290, 1, 24) + ar(560, 420, 412, 468)
save('setup.a3.1', b + tag(120, 90, 'squeeze', fs=30) + tag(300, 568, 'many drops on a dark plate', fs=28) + tag(640, 120, 'phone microscope', fs=28))
b = '<rect y="400" width="800" height="200" fill="#cdb48a"/>' + kid(130, 300, 1.05) + adult(670, 280, 1.1) + rect(235, 70, 155, 190, PAPER, 12) + rect(410, 70, 155, 190, PAPER, 12) + moss(312, 130, .75, '#b3a06a') + bowl(488, 150, .7) + moss(488, 126, .5) + big(312, 210, 'yesterday', 26) + big(312, 242, 'dry', 26) + big(488, 222, 'today', 26) + big(488, 250, 'wet', 26)
save('setup.a3.2', b + q(400, 370, 90) + big(400, 440, 'Where were the', 30) + big(400, 476, 'tiny animals', 30) + big(400, 512, 'yesterday?', 30))
b = '<rect width="800" height="600" fill="#d98a5e"/><rect y="400" width="800" height="200" fill="#b8633d"/>' + thin(0, 400, 800, 400, INK, 5) + g(robot(0, 0, 1.5) + line([(60, -20), (130, 0), (168, 62)], 12), 190, 300) + circ(130, 392, 20, INK) + circ(250, 392, 20, INK) + path('M334,372 L384,372 Q378,408 356,408 Q338,406 334,372Z', STEEL) + heap(359, 366, .36, '#7a3a22')
save('setup.c1.0', b + rect(470, 70, 290, 290, PAPER, 8) + big(615, 130, '9 signs of life', 34) + ''.join(big(500 + (k // 5) * 130, 178 + (k % 5) * 40, str(k + 1) + '.', 28, a='start') + thin(536 + (k // 5) * 130, 176 + (k % 5) * 40, 610 + (k // 5) * 130, 176 + (k % 5) * 40, GREY, 4) for k in range(9)) + tag(360, 470, 'one spoon of Mars soil', fs=34) + big(400, 560, 'Which signs could the robot test?', 36, PAPER))
save('setup.c1.1', table(430) + bottle(250, 460, '', '#a9805c', False, s=1.5).replace('#eef6fa', '#eef6fa') + bottle(550, 460, '', '#a9805c', False, s=1.5) + ''.join(path(f'M{x - 68},456 L{x - 68},410 Q{x},396 {x + 68},410 L{x + 68},456Z', c_) for x, c_ in ((250, '#5a3a26'), (550, '#8a6a50'))) + big(250, 510, 'pot soil', 28) + big(550, 510, 'heated soil', 28) + big(400, 44, 'In each: 3 big spoons of soil, 2 teaspoons', 27) + big(400, 78, 'of sugar and half a cup of warm water', 27) + big(400, 568, 'In which one will there be more gas?', 28))
SIX = (wl([(0, -60), (4, -20), (0, 20)], '#8a5fb0', 5) + crystal(0, 30, .5) + crystal(-10, 2, .4) + crystal(10, -18, .35), 'salt thread'), (''.join(seedling(k, 10, .4) for k in (-36, 0, 36)), 'sprouts'), (candle(0, 50, 84, 1, False, False), 'candle'), (robot(0, 14, .6), 'toy robot'), (rect(-64, -50, 128, 104, PAPER, 3) + virus(0, 0, .85), 'virus'), (rect(-64, -50, 128, 104, PAPER, 3) + wbear(-2, 0, .45), 'water bear')
TAB = lambda y: ''.join(g(f, 140 + (k % 3) * 260, y + (k // 3) * 265) + rect(60 + (k % 3) * 260, y + 72 + (k // 3) * 265, 160, 66, PAPER, 4) + big(140 + (k % 3) * 260, y + 98 + (k // 3) * 265, t, 22) + ''.join(thin(76 + (k % 3) * 260, y + 112 + j * 14 + (k // 3) * 265, 204 + (k % 3) * 260, y + 112 + j * 14 + (k // 3) * 265, GREY, 3) for j in (0, 1)) for k, (f, t) in enumerate(SIX))
save('setup.p1.0', '<rect width="800" height="600" fill="#e9c48f"/>' + TAB(104))
save('setup.p1.1', kid(160, 220, 1.1, arms=((-70, 110), (130, 40)), long_=True) + rect(142, 226, 44, 26, YEL, 4) + big(164, 246, 'guide', 15) + adult(500, 200, 1.1, c='#8a5fb0') + kid(660, 240, .95, '#7ab648') + q(580, 80, 60) + table(430) + ''.join(g(f, 90 + k * 125, 490, .8) + rect(50 + k * 125, 546, 80, 40, PAPER, 4) for k, (f, t) in enumerate(SIX)))
# ---------- things needed
PP = sheet(-62, -48, 110, 96, 2) + pencil(14, 40, -50, .8)
LENS = (lens(-16, -16, 34), 'a magnifying glass,', 'or a phone camera')
need('flow.a1', [(f, t) for f, t in TEN] + [(el(0, 0, 76, 40, STEEL), 'a tray'), (''.join(rect(-60, -46 + k * 34, 120, 28, PAPER, 3) for k in range(3)), '3 paper signs')])
need('flow.a2', [(candle(0, 46, 50, .85, False), 'a short candle', 'on a steel plate'), (rect(-40, -24, 80, 48, '#c9523d', 4) + thin(-40, 10, 40, 10, INK, 4), 'a matchbox'), (glass(0, 60, .65), 'a clear glass'), (spoon(-50, -16, 0, .6) + spoon(-50, 24, 0, .6), '2 cold spoons'), (candle(0, 50, 90, 1, False, False), 'a second candle'), (sheet(-48, -60, 96, 120, 4), 'the nine', 'questions'), (cup(0, 0), 'a cup of water', 'for safety')])
need('flow.a3', [(moss(0, 0), 'a clump of', 'dry moss'), (bowl(0, 0, .8), 'a bowl of', 'rainwater'), (el(0, 0, 78, 34, '#3a4258'), 'a dark plate'), (g(rect(-9, -50, 18, 80, '#dff1fb', 4) + poly([(-9, 30), (9, 30), (0, 54)], '#dff1fb') + el(0, -58, 15, 18, RED), 0, 0), 'a dropper', 'or a straw'), (rect(-36, -60, 72, 120, INK, 10) + rect(-28, -48, 56, 92, SKY, 3) + circ(22, -44, 16, STEEL), 'a phone microscope', 'or a magnifying glass')])
need('flow.a4', [(box(0, 54, .5, False), 'a box with', 'a door'), (''.join(rect(-44 + (k % 3) * 30, 14 - (k // 3) * 30, 28, 28, (RED, BLUE, YEL, LEAF, '#8a5fb0', AMB)[k], 2) for k in range(6)), 'about 20', 'building blocks'), (note(0, 0), 'a folded note'), (path('M-54,20 Q-50,-40 0,-44 Q50,-40 54,20Z', '#cdb8ea'), 'a paper cap', 'or a bowl')])
need('flow.a5', [(robot(0, 10, .7), 'a toy that moves'), (plantpot(0, 0, .85), 'a plant', 'or a pet'), (PP, 'paper and', 'a pencil')])
need('flow.a6', [(wl([(-70, 10), (-40, -20), (-10, 14), (20, -16), (50, 12), (74, -8)], RED, 9), 'a string,', '2 metres'), (rect(-64, -50, 128, 40, PAPER, 4) + rect(-64, 8, 128, 40, PAPER, 4) + big(0, -22, 'alive', 22) + big(0, 36, 'not alive', 22), '2 paper signs'), (''.join(rect(-50 + k * 14, -40 + k * 10, 64, 46, PAPER, 4) for k in range(4)), '12 small cards')])
need('flow.e1', [(''.join(moong(-50 + (k % 4) * 33, -26 + (k // 4) * 27, .6) for k in range(12)), '12 moong seeds'), (six(0, 0, pebble, .75, 44, 40), '6 small pebbles'), (''.join(el(0, 24 - k * 20, 66, 24, STEEL) for k in range(3)), '3 small plates'), (cotton(0, 0), 'cotton wool'), (cup(0, 0), 'a cup of water'), (ruler(-62, -20, 8, 13), 'a ruler'), LENS])
need('flow.e2', [(rect(-36, -48, 72, 96, '#f4d9a0', 4) + big(0, 8, 'yeast', 24), '1 packet of', 'dried yeast'), (heap(0, 10, .9), '6 teaspoons', 'of sugar'), (''.join(bottle(k, 66, '', ball=False, s=.62) for k in (-62, 0, 62)).replace('#cfe9f7', '#eef6fa'), '3 small bottles'), (''.join(limp(0, k, .9) for k in (-40, 0, 40)), '3 balloons'), (cup(-44, 0, .9, '#f6cdb4') + cup(44, 0, .9, '#b9dcf2'), 'warm water and', 'cold water'), (poly([(-46, -50), (46, -50), (0, 54)], PAPER), 'a funnel or', 'a paper cone'), (wl([(-60, -30), (-30, -46), (0, -26), (30, -44), (60, -30)], BLUE, 6) + ruler(-62, 0, 8, 13), 'string and', 'a ruler'), LENS])
need('flow.e3', [(heap(0, 10), 'salt'), (jar(-40, 66, thread=False, s=.62) + jar(44, 66, thread=False, s=.62), '2 glass jars'), (cup(-40, 0, .85) + cup(40, 0, .85), '2 cups of water'), (wl([(-60, -40), (-20, -56), (20, -36), (60, -50)], '#8a5fb0', 5) + pencil(-40, -6) + pencil(-40, 20) + circ(-24, 50, 11, YEL) + circ(24, 50, 11, YEL), 'thread, 2 pencils', 'and 2 buttons'), (el(0, 0, 78, 34, '#3a4258'), 'a dark plate'), (ruler(-62, -20, 8, 13), 'a ruler'), LENS])
need('flow.c1', [(PP, 'paper and', 'pencils'), (rect(-64, -30, 128, 70, '#c9a06a', 4) + rect(-70, -48, 140, 24, '#b98b52', 4), 'a shoebox'), (path('M-60,36 Q-36,-40 0,-44 Q40,-40 60,36Z', '#7a5236'), 'soil from', 'a flower pot'), (path('M-70,0 L50,0 Q46,36 20,36 L-40,36 Q-66,36 -70,0Z', INK) + thin(50, 4, 100, -14, INK, 12), 'a pan, for', 'a grown-up'), (bottle(-36, 66, '', ball=False, s=.62).replace('#cfe9f7', '#eef6fa') + bottle(36, 66, '', ball=False, s=.62).replace('#cfe9f7', '#eef6fa'), '2 small bottles'), (limp(0, -22) + limp(0, 22), '2 balloons'), (heap(0, 10, .8), 'sugar'), (cup(0, 0, 1, '#f6cdb4'), 'warm water')])
need('flow.c2', [(bowl(0, 0, .8, '#8fb357'), 'moong or', 'wheat seeds'), (jar(0, 66, thread=False, s=.7, lid=True, water='#f1f8fb'), 'a small glass jar', 'with a lid'), (rect(-60, -40, 120, 80, '#f4e3c8', 6) + dashed([(-50, -30), (50, -30), (50, 30), (-50, 30), (-50, -30)], GREY), 'cloth and paper'), (''.join(lf(26, 9, a, 0, y_, '#8a9a4a') for a, y_ in ((-20, -20), (-160, -20), (-15, 6), (-165, 6), (-10, 30), (-170, 30))) + thin(0, -40, 0, 54, '#5d6a2e', 5), 'dried neem leaves,', 'if you like')])
need('flow.p1', [(crystal(-30, 0, .8) + seedling(40, 12, .36), 'six tricky', 'cases'), (sheet(-60, -46, 120, 92), 'chart paper'), (''.join(rect(-50 + k * 14, -40 + k * 10, 70, 46, PAPER, 4) for k in range(3)), 'small cards'), (pencil(-40, -26) + pencil(-40, 4, f=BLUE) + pencil(-40, 34, f=RED), 'colour pencils')])

# ---------- the story: a brick house in Delft in 1701, Maria in a white cap, her father with a long wig
def dutch(x, y, s=1, c='#4f6d8f', arms=((-70, 90), (70, 90))): # Maria: a white cap, a long dress and an apron
    a = ''.join(line([(-32 if p < 0 else 32, 10), (p, d)], 30) + line([(-32 if p < 0 else 32, 10), (p, d)], 22, f'stroke="{c}"') + circ(p, d, 12, PALE) for p, d in arms)
    return g(path('M-34,-10 L34,-10 L44,80 L84,230 L-84,230 L-44,80Z', c) + path('M-26,70 L26,70 L48,214 L-48,214Z', PAPER) + path('M-36,-12 L36,-12 L0,40Z', PAPER) + circ(0, -62, 40, PALE) + path('M-46,-50 Q-58,-116 0,-118 Q58,-116 46,-50 Q34,-84 0,-86 Q-34,-84 -46,-50Z', PAPER) + dot(-14, -60, 5) + dot(14, -60, 5) + path('M-10,-42 Q0,-36 10,-42', w=4) + a, x, y, s)
def bricks(x, y, w, h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b5583a"/>' + ''.join(thin(x, y + k * 22, x + w, y + k * 22, '#d9a184', 2) + ''.join(thin(x + j * 46 + (k % 2) * 23, y + k * 22, x + j * 46 + (k % 2) * 23, y + k * 22 + 22, '#d9a184', 2) for j in range(int(w // 46) + 1)) for k in range(int(h // 22)))
def win(x, y): return rect(x, y, 100, 140, PAPER, 2) + ''.join(rect(x + 10 + i * 42, y + 10 + j * 42, 38, 36, SKY, 1) for i in range(2) for j in range(3))
ROOF = poly([(-10, 40), (470, 40), (520, 190), (-10, 190)], '#a8432e') + ''.join(thin(0, 40 + k * 30, 480 + k * 10, 40 + k * 30, '#7a2e20', 3) for k in range(1, 5))
save('story.0', f'<rect width="800" height="600" fill="#dcecf3"/>' + circ(720, 80, 40, '#ffe08a') + bricks(0, 190, 460, 420) + win(60, 270) + win(250, 270) + ROOF + rect(-10, 182, 540, 30, '#8f98a8', 10) + ''.join(el(x, 183, 24, 8, '#a5512f') for x in range(300, 510, 36)) + thin(520, 600, 520, 210, '#8a5a34', 14) + thin(640, 600, 590, 210, '#8a5a34', 14) + ''.join(thin(522, y, 592 + (y - 210) * .13, y, '#8a5a34', 11) for y in range(250, 600, 54)) + dutch(570, 260, .95, arms=((-80, -50), (60, 70))) + bowl(640, 340, .5, '#a5512f') + f'<rect y="586" width="800" height="20" fill="#9a8f7a"/>')
def father(x, y, s=1): return g(path('M-58,-60 Q-74,40 -62,70 L62,70 Q74,40 58,-60 Q50,-116 0,-116 Q-50,-116 -58,-60Z', '#9a9088') + path('M-130,230 Q-130,40 -40,24 L40,24 Q130,40 130,230Z', '#6b4a7a') + path('M-26,22 L26,22 L14,90 L-14,90Z', PAPER) + circ(0, -46, 46, PALE) + path('M-50,-50 Q-54,-106 0,-108 Q54,-106 50,-50 Q30,-88 0,-84 Q-30,-88 -50,-50Z', '#9a9088') + dot(-17, -44, 5) + path('M12,-44 L26,-44', w=4) + path('M-12,-20 Q0,-14 12,-20', w=4) + path('M-26,-58 L-8,-60', w=3), x, y, s)
b = f'<rect width="800" height="600" fill="#f0e2c4"/>' + rect(40, 50, 170, 230, PAPER, 2) + ''.join(rect(52 + i * 76, 62 + j * 72, 70, 64, SKY, 1) for i in range(2) for j in range(3)) + father(330, 270, 1.35) + dutch(610, 300, 1.2, arms=((-70, 110), (60, 110)))
save('story.2', b + line([(470, 450), (430, 330), (376, 232)], 40) + line([(470, 450), (430, 330), (376, 232)], 32, 'stroke="#6b4a7a"') + circ(380, 222, 16, PALE) + rect(356, 176, 26, 64, '#c9a13a', 4) + circ(369, 206, 6, SKY) + bowl(606, 436, .75, '#a5512f') + table(540, '#a97844'))
def rot(x, y, s=1, rt=0): # a rotifer: a see-through body, a foot and two rings of hairs
    b = path('M-20,-60 Q-52,0 -22,70 L-8,128 L8,128 L22,70 Q52,0 20,-60Z', '#dff1ee') + el(0, 10, 16, 34, '#b9d98f') + thin(-8, 128, -16, 146, INK, 4) + thin(8, 128, 16, 146, INK, 4)
    for c_ in (-24, 24): b += el(c_, -72, 26, 13, '#f4fbfa') + ''.join(thin(c_ + 24 * math.cos(a), -76 + 10 * math.sin(a), c_ + 36 * math.cos(a), -82 + 26 * math.sin(a), INK, 3) for a in [-math.pi * k / 6 for k in range(7)])
    return g(b + dot(-5, -46, 4, RED) + dot(5, -46, 4, RED), x, y, s, rt)
lump = lambda x, y, s=1: g(path('M-40,20 Q-52,-22 -12,-34 Q30,-44 44,-6 Q48,32 6,36 Q-26,40 -40,20Z', '#a9744a') + path('M-20,-10 Q0,-18 18,-6 M-14,12 Q6,4 24,16', w=3), x, y, s)
save('story.3', f'<rect width="800" height="600" fill="#5a4632"/>' + circ(400, 300, 276, '#e3f2f7') + rot(430, 290, 1.35, 14) + lump(230, 230, 1.1) + lump(250, 410, 1) + lump(600, 430, 1.2) + lump(360, 500, .8) + lump(590, 190, .8))
b = '<rect width="800" height="600" fill="#26304f"/>' + poly([(-10, 120), (560, 120), (640, 330), (-10, 330)], '#5a2a24') + ''.join(thin(0, 120 + k * 42, 560 + k * 16, 120 + k * 42, '#3e1c18', 4) for k in range(1, 5)) + rect(-10, 322, 670, 44, '#7d879a', 12) + f'<rect x="0" y="328" width="646" height="12" fill="#8fc7e8"/>' + bricks(0, 366, 620, 240).replace('#b5583a', '#6b3526').replace('#d9a184', '#8a5040')
b += ''.join(thin(x, y, x - 10, y + 34, '#9fc4e6', 3) for x, y in [(random.Random(k).randint(0, 800), random.Random(k + 90).randint(0, 560)) for k in range(70)])
save('story.5', b + thin(480, 340, 560, 400, PAPER, 4) + circ(630, 440, 140, '#dff1f7') + rot(590, 430, .62, -10) + rot(680, 440, .6, 20) + lump(640, 540, .5) + lump(560, 510, .4))
save('spot.6', kid(260, 300, 1.5, arms=((-90, 110),), long_=True) + g(line([(36, 16), (8, -36), (88, -66)], 30) + line([(36, 16), (8, -36), (88, -66)], 22, f'stroke="{SKIN}"') + circ(92, -68, 13, SKIN), 260, 300, 1.5) + ''.join(dot(430 + 26 * k + (k % 2) * 8, 225 + ((k * 37) % 60) - 30, 6, BLUE) for k in range(6)) + thin(590, 240, 620, 270, INK, 3) + circ(640, 380, 120, SKY) + virus(600, 350, .7) + virus(690, 390, .7) + virus(620, 440, .6) + big(640, 540, 'viruses in a drop', 27))

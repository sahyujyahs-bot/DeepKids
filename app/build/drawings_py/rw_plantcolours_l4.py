"""Pictures for the lesson on the colours of fruit and flowers (sci.plants.colours-of-fruit-and-flowers.L4).
python3 app/build/drawings_py/rw_plantcolours_l4.py <out dir>   writes <slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, g, INK
from l45_h4 import rect, path, thin, dashed, sun, drop, clock, wl, sine, stars
from l5_two_strands import big

out = {}
CREAM, TABLE, CARO, ANTH, BETA, CHL = '#fff6e0', '#d9a566', '#f28c28', '#7b3fa8', '#c81e6e', '#4a9e3c'
PINK, BLUEG, TURM, SKIN, NIGHT, UV = '#f06a9b', '#2fa3a0', '#f6c02c', '#a8683f', '#1f2748', '#8a5cf0'
def put(key, body, bg=CREAM): out[key] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def tab(y=440): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620 - y}" fill="{TABLE}"/>'
def B(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)
def arr(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a)
    p = [(x2, y2), (x2 - 24 * c + 13 * s, y2 - 24 * s - 13 * c), (x2 - 24 * c - 13 * s, y2 - 24 * s + 13 * c)]
    return thin(x1, y1, x2 - 18 * c, y2 - 18 * s, col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'

# ---------- things, each drawn around 0,0 and about 120 wide ----------
def I(f, x, y, s=1, rot=0): return g(f, x, y, s, rot)
def leaf(f=CHL, v='#2f6f28'): return path('M-60,0 Q-20,-44 60,0 Q-20,44 -60,0Z', f) + thin(-76, 0, 44, 0, v, 4) + thin(-20, 0, 0, -16, v, 3) + thin(-20, 0, 0, 16, v, 3) + thin(8, 0, 26, -10, v, 3) + thin(8, 0, 26, 10, v, 3)
def carrot(): return path('M-50,-22 Q0,-34 66,0 Q0,34 -50,22Z', CARO) + ''.join(thin(-52, 0, -82, k, CHL, 7) for k in (-22, 0, 22)) + thin(-20, -18, -14, -6) + thin(14, 16, 18, 6)
def tomato(f='#e0402c'): return circ(0, 6, 48, f) + poly([(0, -48), (-30, -34), (-10, -34), (0, -18), (10, -34), (30, -34)], CHL)
def banana(f='#f6c744', spots=False): return path('M-62,-30 Q-40,46 52,34 L64,22 Q-6,12 -40,-40Z', f) + poly([(-62, -30), (-40, -40), (-50, -56), (-64, -48)], '#6b4a2b') + (dot(-28, 0, 4, '#6b4a2b') + dot(-6, 22, 5, '#6b4a2b') + dot(18, 26, 4, '#6b4a2b') if spots else '')
def mango(f='#f6b52c'): return path('M-6,-54 Q52,-50 48,8 Q40,60 -8,54 Q-54,40 -44,-8 Q-36,-48 -6,-54Z', f) + thin(-6, -54, -2, -76, '#6b4a2b', 6)
def guava(f='#a9cf5a'): return circ(0, 4, 48, f) + poly([(-10, 46), (0, 62), (10, 46)], '#7d9a3c') + thin(0, -44, 4, -66, '#6b4a2b', 6)
def brinjal(f='#5a2d86'): return path('M0,-44 Q34,-30 40,20 Q36,64 0,64 Q-36,64 -40,20 Q-34,-30 0,-44Z', f) + poly([(-26, -34), (0, -52), (26, -34), (10, -22), (0, -34), (-10, -22)], CHL) + thin(0, -50, 6, -72, CHL, 8)
def jamun(): return ''.join(el(x, y, 19, 27, '#33205e') + el(x - 6, y - 10, 4, 7, '#8f7cc4') for x, y in ((-34, 10), (4, 20), (38, 4), (-8, -26)))
def cabbage(): return circ(0, 0, 54, ANTH) + ''.join(path(d, 'none', 4, '#d9c1ee') for d in ('M-44,10 Q-10,-40 40,-26', 'M-36,34 Q0,-6 48,8', 'M0,52 Q4,0 -20,-46'))
def beet(f=BETA): return path('M0,-34 Q46,-30 44,8 Q36,40 6,48 Q2,70 0,84 Q-2,70 -6,48 Q-36,40 -44,8 Q-46,-30 0,-34Z', '#9c1450') + ''.join(thin(0, -34, k, -78, f, 7) for k in (-18, 0, 18))
def lemon(): return el(0, 0, 48, 34, '#ffe04a') + el(50, 0, 9, 9, '#ffe04a')
def amar(): return ''.join(g(leaf('#b01a55', '#f2a0c0'), 0, k * 22 - 20, .55, r) for k, r in ((0, -60), (1, -20), (2, 20))) + thin(0, 60, 0, 0, '#c81e6e', 7)
def flower(f, n=5, c='#f6c744', r=30): return ''.join(f'<g transform="rotate({k * 360 / n})">{el(0, -r, r * .62, r, f)}</g>' for k in range(n)) + circ(0, 0, r * .42, c)
def hib(f='#d9263a'): return flower(f, 5, '#8c1022', 34) + thin(0, 0, 40, -48, '#f6c744', 8) + dot(42, -50, 8, '#f6c744')
def marigold(): return flower('#f28c28', 12, '#f6a82c', 30)
def jasmine(): return flower('#ffffff', 6, '#f3edc8', 26)
def boug(): return path('M0,0 Q-50,-20 -30,-62 Q10,-50 0,0Z', '#d8307f') + path('M0,0 Q50,-20 34,-58 Q-4,-50 0,0Z', '#e24a92') + path('M0,0 Q-30,44 6,58 Q36,40 0,0Z', '#d8307f') + circ(0, -4, 9, '#fff')
def dragon(): return el(0, 0, 46, 54, '#dd2f80') + ''.join(poly([(x, y), (x + 14, y - 22), (x + 22, y + 2)], '#8fbf4a') for x, y in ((-40, -10), (-14, -24), (14, -6), (-26, 24), (6, 32)))
def sunfl(mid='#7a4b1c', tip='#ffd23c', inner=None): return ''.join(f'<g transform="rotate({k * 30})">' + el(0, -62, 15, 32, tip) + (el(0, -46, 12, 17, inner) if inner else '') + '</g>' for k in range(12)) + circ(0, 0, 34, mid)
def lantana():
    o = ''.join(I(flower('#f07fae', 4, '#c43b72', 11), 60 * math.cos(k * math.pi / 5), 60 * math.sin(k * math.pi / 5)) for k in range(10))
    return o + ''.join(I(flower('#ffd23c', 4, '#f28c28', 11), x, y) for x, y in ((-22, -14), (22, -14), (0, 20), (-26, 22), (26, 22), (0, -32))) + circ(0, -4, 8, '#9cc46a')

def cup(f, lvl=.6, w=90, h=100):
    t = h * (1 - lvl); k = 10 * t / h
    return (f'<path d="M{-w/2 + k},{-h/2 + t} L{w/2 - k},{-h/2 + t} L{w/2 - 10},{h/2} L{-w/2 + 10},{h/2}Z" fill="{f}"/>' if lvl else '') + f'<path class="o" d="M{-w/2},{-h/2} L{-w/2 + 10},{h/2} L{w/2 - 10},{h/2} L{w/2},{-h/2}Z" fill="#dff1fa" fill-opacity=".25"/>'
def bowl(f='#dfe4ea', fill=None): return path('M-90,-20 Q-80,56 0,58 Q80,56 90,-20Z', f) + el(0, -20, 90, 18, fill or '#eef2f5')
def spoon(f='#e9edf2'): return rect(-6, -90, 12, 110, '#c9ced8', 6) + el(0, 32, 20, 28, f)
def hand(): return rect(20, -26, 100, 62, SKIN, 24) + rect(-44, -22, 90, 24, SKIN, 12) + rect(104, -34, 60, 78, '#4aa3df', 8)
def sheet(w=150, h=190, lines=0): return rect(-w / 2, -h / 2, w, h, '#fff', 4) + ''.join(thin(-w / 2 + 18, -h / 2 + 34 + k * 26, w / 2 - 18, -h / 2 + 34 + k * 26, '#c9ced8', 3) for k in range(lines))
def pencil(f='#f6c744'): return rect(-60, -9, 100, 18, f, 2) + poly([(40, -9), (40, 9), (66, 0)], '#f3dcb5') + poly([(57, -4), (57, 4), (66, 0)], INK)
def pencils(): return ''.join(I(pencil(c), 0, k * 30 - 30) for k, c in enumerate(('#e8593b', '#4a9e3c', '#4aa3df')))
def soap(): return rect(-56, -28, 112, 56, '#f7b6c8', 20) + rect(-34, -12, 68, 24, '#fbd6e0', 10)
def heap(f): return path('M-60,30 Q-30,-34 0,-36 Q30,-34 60,30Z', f) + el(0, 32, 74, 10, '#dfe4ea')
def bag(front=None, w=150, h=180):
    b = path(f'M{-w/2},{-h/2} L{w/2},{-h/2} L{w/2},{h/2} L{-w/2},{h/2}Z', '#c9a06a')
    if front is not None: b += rect(-w / 2 + 14, -h / 2 + 44, w - 28, h - 58, '#fdf3dc', 10) + front
    return b + rect(-w / 2, -h / 2 - 4, w, 28, '#b0834c', 2)
def bottle(f='#cfe9f7'): return rect(-28, -30, 56, 90, f, 10) + rect(-14, -56, 28, 28, '#4aa3df', 4)
def jar(): return path('M-44,-60 L44,-60 L38,60 L-38,60Z', '#e8f5fb')
def tissue(w=180, h=150): return rect(-w / 2, -h / 2, w, h, '#fffdf7', 6)
def phone(body=''): return rect(-62, -110, 124, 220, '#2a2f45', 16) + rect(-50, -90, 100, 176, '#fff', 4) + body
def grater(): return path('M-34,-50 L34,-50 L44,56 L-44,56Z', '#c9ced8') + ''.join(dot(x, y, 4) for x in (-18, 0, 18) for y in (-26, -4, 18, 38))
def knife(): return path('M-70,-8 L20,-8 L20,12 L-40,12 Q-62,8 -70,-8Z', '#e3e8ee') + rect(20, -10, 54, 22, '#6b4a2b', 6)
def scissors(): return thin(-20, -56, 18, 20, '#9aa0ab', 10) + thin(20, -56, -18, 20, '#9aa0ab', 10) + ''.join(f'<circle cx="{x}" cy="40" r="20" fill="none" stroke="#e8593b" stroke-width="9"/>' for x in (-26, 26))
def glue(): return rect(-20, -36, 40, 90, '#fff', 8) + rect(-20, -4, 40, 30, '#4aa3df', 0) + poly([(-12, -36), (12, -36), (4, -62), (-4, -62)], '#e8593b')
def scale_(): return rect(-64, 0, 128, 44, '#dfe4ea', 8) + rect(-54, -16, 108, 16, '#9aa0ab', 4) + rect(-24, 12, 48, 20, '#d7efcf', 3)
def ruler(): return rect(-76, -14, 152, 28, '#f6d98a', 3) + ''.join(thin(-64 + k * 16, -14, -64 + k * 16, -2, INK, 3) for k in range(9))
def coin(): return circ(0, 0, 26, '#d8b24a') + circ(0, 0, 17, '#eccb6c')
def buds(): return ''.join(I(thin(-50, 0, 50, 0, '#4aa3df', 6) + el(-54, 0, 13, 9, '#fff') + el(54, 0, 13, 9, '#fff'), 0, k, 1, -20) for k in (-16, 18))
def lens(): return thin(22, 22, 54, 54, '#6b4a2b', 14) + circ(0, 0, 34, '#dff1fa')
def strips(n=2, f='#fff'): return ''.join(rect(-16 + (k - (n - 1) / 2) * 40, -62, 32, 124, f, 2) for k in range(n))
def tape(): return circ(0, 0, 36, '#f6d98a') + circ(0, 0, 17, CREAM)
def card(w, h, s, size=23, f='#fff'):
    L = s.split('|'); return rect(-w / 2, -h / 2, w, h, f, 10) + ''.join(B(0, 8 + (k - (len(L) - 1) / 2) * (size + 6), t, size) for k, t in enumerate(L))
def plate(): return el(0, 0, 90, 26, '#eef2f5') + el(0, -3, 62, 15, '#fff')

def bee(): return el(-4, -34, 30, 16, '#dff1fa', 20) + el(22, -36, 30, 16, '#dff1fa', -20) + el(0, 0, 44, 26, '#f2b52c') + ''.join(thin(x, -22, x, 22, '#4a3016', 9) for x in (-16, 4, 24)) + circ(-44, -2, 18, '#4a3016') + dot(-50, -6, 4, '#fff') + thin(-54, -16, -70, -32) + thin(-46, -20, -56, -38)
def bflyw(f='#f28c28'): return el(-36, -22, 36, 26, f, 28) + el(36, -22, 36, 26, f, -28) + el(-28, 20, 26, 20, f, -28) + el(28, 20, 26, 20, f, 28) + el(0, 0, 8, 36, '#4a3016') + thin(-3, -34, -16, -54) + thin(3, -34, 16, -54)
def moth(): return bflyw('#cdbf9e')
def bulbul(): return path('M40,8 L104,34 L96,48 L30,30Z', '#5a4636') + el(0, 12, 54, 32, '#8a6a50', 10) + el(-12, 26, 36, 18, '#efe5d6', 10) + el(36, 32, 14, 9, '#d9263a', 20) + circ(-48, -18, 26, '#241c1a') + poly([(-52, -42), (-40, -40), (-34, -64)], '#241c1a') + poly([(-72, -22), (-98, -14), (-72, -8)], '#241c1a') + dot(-54, -22, 5, '#fff') + dot(-54, -22, 2.5)
def sunb(): return path('M38,6 L92,22 L88,36 L30,26Z', '#26305e') + el(0, 10, 46, 27, '#4b3a9c', 8) + el(-6, 22, 28, 13, '#d9a53c', 8) + circ(-42, -12, 21, '#1f8a78') + path('M-60,-14 Q-90,-12 -102,8', 'none', 6) + dot(-46, -16, 5, '#fff') + dot(-46, -16, 2.5)
def bat():
    w = 'M0,-10 Q-40,-50 -96,-28 Q-86,0 -92,26 Q-66,14 -50,34 Q-30,20 0,40Z'
    return path(w, '#4a3540') + f'<g transform="scale(-1 1)">{path(w, "#4a3540")}</g>' + el(0, 12, 24, 38, '#9a5a30') + circ(0, -32, 20, '#8a4f2c') + poly([(-18, -42), (-16, -64), (-4, -50)], '#8a4f2c') + poly([(18, -42), (16, -64), (4, -50)], '#8a4f2c') + dot(-7, -34, 4, '#fff') + dot(7, -34, 4, '#fff')
def hbat(): return path('M0,-70 Q-44,-50 -36,20 Q-20,44 0,46 Q20,44 36,20 Q44,-50 0,-70Z', '#4a3540') + el(0, 4, 20, 44, '#9a5a30') + circ(0, 56, 20, '#8a4f2c') + poly([(-16, 64), (-16, 86), (-3, 74)], '#8a4f2c') + poly([(16, 64), (16, 86), (3, 74)], '#8a4f2c') + dot(-7, 56, 4, '#fff') + dot(7, 56, 4, '#fff') + thin(-6, -70, -8, -88) + thin(6, -70, 8, -88)
def dog(): return circ(0, 0, 40, '#c98d52') + el(-36, -12, 14, 30, '#8a5a2b', 14) + el(36, -12, 14, 30, '#8a5a2b', -14) + el(0, 14, 20, 15, '#f2dfc4') + dot(0, 8, 7) + dot(-14, -10, 5) + dot(14, -10, 5)
def face(closed=False): return circ(0, 0, 42, SKIN) + path('M-42,-4 Q-44,-50 0,-50 Q44,-50 42,-4 Q20,-26 -42,-4Z', '#241c1a') + (''.join(path(f'M{x-9},4 Q{x},12 {x+9},4', 'none', 4) for x in (-16, 16)) if closed else dot(-16, 4, 5) + dot(16, 4, 5)) + path('M-12,22 Q0,32 12,22', 'none', 4)
def scent(x, y, col='#9cc46a', n=3): return ''.join(f'<path d="M{x + k * 24},{y} q-12,-16 0,-32 q12,-16 0,-32" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>' for k in range(n))
def moon(x, y): return dot(x, y, 34, '#fdf0c0') + dot(x + 15, y - 9, 29, NIGHT)
def eye(x, y, s=1): return g(path('M-50,0 Q0,-44 50,0 Q0,44 -50,0Z', '#fff') + circ(0, 0, 18, '#6b4a2b') + dot(0, 0, 8), x, y, s)
def quart(x, y, w, h, f): return rect(x, y, w, h, f, 16)
def q(x, y, s=70): return B(x, y, '?', s, '#8f8f98')
def wl_(x1, x2, y, col): return wl([(x, y + 9 * math.sin((x - x1) / 9)) for x in range(x1, x2, 3)], col, 6)
def pig(col, shape, s=1):
    d = {'n': 'M-50,0 L-25,-42 L25,-42 L50,0 L25,42 L-25,42Z', 'a': 'M-60,10 L-30,-36 L20,-46 L50,-8 L34,38 L-26,44Z', 'b': 'M-44,-20 L-10,-46 L40,-34 L60,6 L16,44 L-38,34Z'}[shape]
    return g(path(d, col), 0, 0, s)

# ---------- opening ----------
def branch(f, x):
    b = path(f'M{x - 190},150 Q{x - 40},100 {x + 170},140', 'none', 14, '#7a5230')
    b += ''.join(I(leaf(), x + dx, dy, .9, r) for dx, dy, r in ((-150, 110, -40), (-90, 190, 60), (10, 80, -60), (80, 190, 50), (140, 100, -20), (-30, 180, 110)))
    return b + ''.join(path(f'M{x + dx},130 L{x + dx - 2},{y - 76}', 'none', 5, '#7a5230') + I(mango(f), x + dx, y, 1.1) for dx, y in ((-120, 320), (0, 360), (115, 310)))
put('hook', rect(20, 30, 370, 470, '#e3f1d8', 18) + rect(410, 30, 370, 470, '#fdf0c8', 18) + branch('#5aa845', 205) + branch('#f6b52c', 595) + B(205, 545, 'for weeks: green', 30) + B(595, 545, 'a few days later: yellow', 30))
def glory(f): return ''.join(f'<g transform="rotate({k * 72})">' + path('M0,0 Q-62,-60 -40,-112 Q0,-132 40,-112 Q62,-60 0,0Z', f) + '</g>' for k in range(5)) + ''.join(f'<g transform="rotate({k * 72})">' + thin(0, -20, 0, -108, '#fff', 6) + '</g>' for k in range(5)) + circ(0, 0, 24, '#fff7d0')
put('intro', path('M170,600 Q120,420 190,320 Q260,240 540,250', 'none', 10, CHL) + I(path('M0,90 Q-44,20 -16,-70 Q0,-110 16,-70 Q44,20 0,90Z', '#8c3a86') + path('M-8,60 Q20,0 0,-84', 'none', 4, '#c98ac4') + poly([(-20, 78), (0, 50), (20, 78), (0, 112)], CHL), 190, 220, 1.2) + I(glory('#3f6fd8'), 550, 260, 1.35) + B(300, 440, 'the bud,', 27) + B(300, 474, 'before sunrise', 27) + B(560, 500, 'a few hours later', 27) + I(leaf(), 320, 330, 1, 30))

# ---------- cards ----------
put('expl.0.0', sun(80, 90, 44) + B(210, 60, 'white sunlight: all', 25, INK, 'start') + B(210, 92, 'the colours mixed', 25, INK, 'start') + arr(140, 130, 300, 300, '#f2a516', 14) + I(leaf(), 400, 370, 2.6) + arr(330, 240, 400, 350, '#d9263a', 8) + arr(390, 220, 440, 345, '#2f62d8', 8) + B(470, 205, 'red and blue go in', 25, INK, 'start') + B(470, 237, 'and stay in the leaf', 25, INK, 'start') + arr(540, 400, 660, 480, CHL, 10) + eye(715, 515) + B(560, 560, 'green comes back to your eye', 25, CHL, 'end'))
b = ''
for (x, y), n, c, bg, f, l in zip(((20, 20), (410, 20), (20, 310), (410, 310)), ('chlorophylls', 'carotenoids', 'anthocyanins', 'betalains'), ('green', 'yellow, orange, red', 'red, purple, blue', 'magenta, yellow'), ('#dcf0d0', '#fde3c0', '#e8d9f5', '#fbd5e5'), ((leaf(), 1.2, banana('#7ab648'), 1), (carrot(), 1, tomato(), 1), (jamun(), 1, cabbage(), .95), (beet(), .75, boug(), 1)), (('palak', 'raw banana'), ('carrot', 'tomato'), ('jamun', 'purple cabbage'), ('beetroot', 'bougainvillea'))):
    b += quart(x, y, 370, 270, bg) + B(x + 185, y + 40, n, 32) + B(x + 185, y + 72, c, 24) + I(f[0], x + 95, y + 155, f[1]) + I(f[2], x + 275, y + 155, f[3]) + B(x + 95, y + 250, l[0], 24) + B(x + 270, y + 250, l[1], 24)
put('expl.0.1', b)
def lcell(x, green):
    b = rect(x, 90, 340, 330, '#eef6e0', 40)
    for k in range(12):
        a = k * math.pi / 6; cx, cy = x + 170 + 128 * math.cos(a), 255 + 118 * math.sin(a)
        b += el(round(cx), round(cy), 30, 19, CHL if green else '#f6c744', round(math.degrees(a)) + 90) + ('' if green else ''.join(dot(cx + d, cy, 4, CARO) for d in (-10, 2, 12)))
    return b
put('expl.1.0', lcell(30, True) + lcell(430, False) + B(200, 262, 'chloroplasts', 26) + B(600, 246, 'yellow and', 25) + B(600, 278, 'orange show', 25) + arr(378, 255, 424, 255) + B(200, 470, 'a cell of a green leaf', 27) + B(600, 470, 'the same cell later,', 27) + B(600, 504, 'chlorophyll taken apart', 27) + B(400, 570, 'a real cell is far too small to see', 24))
put('expl.2.0', tab(430) + I(bowl('#4a4f66', '#f0722c'), 210, 370, 1.7) + ''.join(I(path('M-26,14 A28,28 0 0 1 26,14Z', '#e0402c'), x, y, .9) for x, y in ((140, 340), (205, 352), (270, 336))) + I(bowl('#dfe4ea', '#e3f4fc'), 590, 370, 1.7) + ''.join(I(path('M-26,14 A28,28 0 0 1 26,14Z', '#e0402c'), x, y, .9) for x, y in ((520, 340), (585, 352), (650, 336))) + B(210, 200, 'tomato in hot oil', 30) + B(210, 236, 'the oil turns orange-red', 26) + B(590, 200, 'tomato in water', 30) + B(590, 236, 'the water stays nearly clear', 26))
pc = rect(150, 70, 500, 400, '#dff0cc', 30) + rect(205, 120, 390, 300, '#8a4fc0', 60)
pc += ''.join(el(x, y, 24, 14, CHL, r) for x, y, r in ((260, 95, 0), (400, 95, 0), (540, 95, 0), (178, 200, 90), (178, 330, 90), (622, 200, 90), (622, 330, 90), (280, 445, 0), (420, 445, 0)))
put('expl.3.0', pc + B(400, 255, 'vacuole', 36, '#fff') + B(400, 295, 'a bag of watery sap with', 26, '#fff') + B(400, 328, 'purple anthocyanin in it', 26, '#fff') + thin(540, 445, 600, 510) + B(560, 540, 'green parcels: chloroplasts', 25) + el(560, 445, 24, 14, CHL) + B(210, 540, 'one plant cell', 27))
t = path('M400,590 L400,480', 'none', 16, '#7a5230') + path('M400,490 Q220,470 170,330', 'none', 14, BETA) + path('M400,490 Q580,470 630,330', 'none', 14, ANTH)
for x, f, l, s in ((60, beet(), 'beetroot', .8), (160, amar(), 'red amaranth', 1), (255, boug(), 'bougainvillea', .8), (340, dragon(), 'dragon fruit', .8)):
    t += path(f'M170,335 Q{x},310 {x},{235}', 'none', 8, BETA) + I(f, x, 165 if x != 160 else 170, s)
for x, f, s in ((500, jamun(), .8), (630, brinjal(), .85), (735, hib(), .85)): t += path(f'M630,335 Q{x},310 {x},235', 'none', 8, ANTH) + I(f, x, 165, s)
t += B(62, 82, 'beetroot', 23) + B(160, 50, 'red amaranth', 23) + B(255, 82, 'bougainvillea', 23) + B(345, 50, 'dragon fruit', 23) + B(500, 82, 'jamun', 23) + B(630, 50, 'brinjal', 23) + B(730, 82, 'hibiscus', 23)
put('expl.4.0', t + B(20, 460, 'betalains', 30, BETA, 'start') + B(780, 460, 'anthocyanins', 30, ANTH, 'end') + B(440, 560, 'an ancestor of all of them', 25, INK, 'start'))
put('expl.5.0', tab(430) + I(cup(PINK, .7, 150, 190), 140, 335) + I(cup(ANTH, .7, 150, 190), 400, 335) + I(cup(BLUEG, .7, 150, 190), 660, 335) + I(lemon(), 140, 110) + drop(140, 185, .8, '#ffe04a') + I(spoon('#fff'), 690, 120, 1.1, 50) + ''.join(dot(x, y, 4, '#8f8f98') for x, y in ((640, 190), (652, 206), (664, 192), (648, 222))) + B(400, 160, 'nothing added', 26) + B(140, 490, 'lemon juice', 29) + B(400, 490, 'plain', 29) + B(660, 490, 'baking soda', 29) + B(140, 526, 'pink', 27) + B(400, 526, 'purple', 27) + B(660, 526, 'blue-green', 27))
s_ = ''
for x, sh, c, l, m in ((140, 'a', PINK, 'in an acid', 'pink'), (400, 'n', ANTH, 'in plain water', 'purple'), (660, 'b', BLUEG, 'in a base', 'blue-green')):
    s_ += I(pig('#d8d3e8', sh), x, 290, 1.35) + arr(x - 90, 90, x - 30, 215, '#f2a516', 10) + arr(x + 30, 215, x + 90, 90, c, 10) + B(x, 410, l, 29) + B(x, 446, 'sends back ' + m, 24)
put('expl.5.1', s_ + B(400, 40, 'white light goes in, and a colour comes back', 27) + B(400, 540, 'grey shape: one pigment molecule', 27))
ph = ''; cols = ['#e8345c', '#ec4673', PINK, '#d85aa6', '#b457b4', '#9a4fb4', '#8747ae', ANTH, '#4a62c8', '#2f8fc0', '#3da878', '#57b45a', '#86bc4a', '#b8c444', '#d8cc44']
for k in range(15): ph += rect(25 + k * 50, 250, 50, 90, cols[k], 0) + B(50 + k * 50, 306, str(k), 26, '#fff' if k < 12 else INK)
for k, l, y in ((2, 'lemon juice', 150), (4, 'curd', 205), (7, 'pure water', 150), (10, 'soapy water', 150)): ph += thin(50 + k * 50, y + 12, 50 + k * 50, 246, INK, 4) + B(50 + k * 50, y, l, 25)
ph += thin(450, 344, 450, 362, INK, 4) + B(450, 388, 'baking soda', 25)
put('expl.6.0', ph + arr(330, 435, 40, 435, PINK, 10) + arr(470, 435, 760, 435, '#3da878', 10) + B(180, 482, 'more acid', 30) + B(610, 482, 'more basic', 30) + B(400, 540, 'each step to the left is ten times more acid', 27))
rose = circ(0, 0, 70, '#d9263a') + ''.join(path(d, 'none', 5, '#8c1022') for d in ('M-40,0 Q-20,-50 30,-36', 'M-26,26 Q-30,-20 14,-18 Q36,0 10,20', 'M-10,48 Q50,40 46,-10', 'M-6,2 Q6,-8 10,6')) + thin(0, 70, 0, 125, CHL, 10)
corn = ''.join(f'<g transform="rotate({k * 40})">' + path('M0,-10 L-20,-76 L-8,-64 L0,-84 L8,-64 L20,-76Z', '#3b66d8') + '</g>' for k in range(9)) + circ(0, 0, 20, '#2a2f78') + thin(0, 78, 0, 120, CHL, 10)
bun = circ(0, 0, 118, '#f4efe0') + ''.join(el(round(82 * math.cos(k * math.pi / 3)), round(82 * math.sin(k * math.pi / 3)), 24, 15, '#7c62d8', k * 60 + 90) + el(round(82 * math.cos(k * math.pi / 3 + .52)), round(82 * math.sin(k * math.pi / 3 + .52)), 20, 9, '#e8e2c8', k * 60 + 120) for k in range(6)) + ''.join(circ(x, y, 14, f) for x, y, f in ((-20, 0, '#d8782c'), (20, 0, '#9aa0ab'), (0, -32, '#9aa0ab'), (0, 32, '#9aa0ab')))
put('expl.7.0', I(rose, 130, 130) + I(corn, 130, 420) + arr(215, 150, 320, 150) + I(el(0, 0, 40, 24, '#7c62d8'), 380, 150) + B(440, 158, 'the pigment on its own', 27, INK, 'start') + arr(225, 410, 300, 410) + I(bun, 430, 410) + B(130, 292, 'red rose', 26) + B(135, 580, 'blue cornflower', 24) + el(600, 330, 24, 15, '#7c62d8') + B(636, 338, '6 pigment', 24, INK, 'start') + el(600, 384, 20, 9, '#e8e2c8') + B(636, 392, '6 helpers', 24, INK, 'start') + circ(600, 440, 14, '#9aa0ab') + B(636, 448, '3 other metal', 23, INK, 'start') + circ(600, 494, 14, '#d8782c') + B(636, 502, '1 iron', 24, INK, 'start'))
gn = ''
for r, (y, col, l, third) in enumerate(((110, '#5a2d86', 'purple', 3), (290, '#c9a6dc', 'pale', 1), (470, '#f6f2e0', 'white', 0))):
    cs = ['#f0ead8', '#e6dccb', '#d9c3d8', '#8a4fc0'] if r == 0 else ['#f0ead8', '#e6dccb', '#e3d3e3', '#c9a6dc'] if r == 1 else ['#f0ead8', '#e6dccb', '#fff6e0', '#fff6e0']
    for k in range(4):
        x = 80 + k * 135
        if k == 2 and r == 2: gn += f'<circle cx="{x}" cy="{y}" r="38" fill="none" stroke="#8f8f98" stroke-width="4" stroke-dasharray="8 8"/>' + B(x, y + 9, 'no 3', 26, '#b0303a')
        else: gn += circ(x, y, 38, '#9fd0e8' if not (r == 2 and k == 3) else '#dfe4ea') + B(x, y + 10, str(k + 1), 28)
        if k < 3: gn += arr(x + 44, y, x + 92, y, INK if not (r == 2 and k >= 2) else '#c9ced8', 5) if not (r == 2 and k >= 1) else ''
    if r < 2: gn += arr(530, y, 592, y, INK, 5)
    gn += I(brinjal(col), 660, y, .95) + B(745, y + 10, l, 25)
put('expl.8.0', gn + B(350, 196, 'all four workers are there', 25) + B(350, 376, 'only a few of worker 3, so the work is slow', 25) + B(350, 556, 'the chain stops after step 2', 25))
rows = ((face(), 'person', ('#e0402c', CHL, '#2f62d8', None)), (bee(), 'honeybee', (None, CHL, '#2f62d8', UV)), (bulbul(), 'most birds', ('#e0402c', CHL, '#2f62d8', UV)), (dog(), 'dog', (None, CHL, '#2f62d8', None)))
def sens(heads=True):
    b = ''.join(B(390 + k * 110, 50, h, 25) for k, h in enumerate(('red', 'green', 'blue', 'ultraviolet')))
    for r, (f, n, cs) in enumerate(rows):
        y = 130 + r * 125; b += I(f, 80, y, .85 if r != 2 else .7) + B(150, y + 9, n, 27, INK, 'start')
        for k, c in enumerate(cs): b += circ(390 + k * 110, y, 30, c) if c else f'<circle cx="{390 + k * 110}" cy="{y}" r="30" fill="none" stroke="#c9ced8" stroke-width="3" stroke-dasharray="7 7"/>'
        if r < 3: b += thin(30, y + 62, 770, y + 62, '#e0d4b4', 3)
    return b
put('expl.10.0', sens())
put('term.24', sens())
uvp = rect(20, 40, 370, 430, '#e3f1fb', 18) + rect(410, 40, 370, 430, '#e9e0fb', 18) + I(sunfl('#a8742c'), 205, 255, 1.7) + I(sunfl('#2b1d52', '#f4edff', '#4a3390'), 595, 255, 1.7)
put('expl.10.1', uvp + B(205, 520, 'what a person sees', 29) + B(595, 520, 'in ultraviolet', 29) + B(595, 554, '(a bee can see this)', 25))
put('term.22', uvp + B(205, 520, 'as we see it', 29) + B(595, 520, 'in ultraviolet', 29))
put('term.23', I(sunfl('#2b1d52', '#f4edff', '#4a3390'), 500, 300, 2.3) + I(f'<g transform="scale(-1 1)">{bee()}</g>', 120, 180, 1.1) + arr(190, 200, 410, 270, INK, 6) + B(150, 470, 'the dark middle', 27) + B(150, 506, 'shows the bee', 27) + B(150, 542, 'where nectar is', 27), '#efe8fc')
dn = f'<rect x="400" width="400" height="600" fill="{NIGHT}"/><rect width="400" height="600" fill="#d6edf9"/>'
put('expl.11.1', dn + sun(70, 80, 32) + path('M200,600 L200,330', 'none', 12, '#7a5230') + I(path('M0,40 Q-50,0 -30,-70 Q0,-50 0,40Z', '#d9263a') + path('M0,40 Q50,0 34,-70 Q0,-50 0,40Z', '#e8452c') + path('M0,40 Q-24,-20 0,-84 Q24,-20 0,40Z', '#d9263a'), 200, 300, 1.3) + I(sunb(), 312, 215, .75) + B(90, 560, 'by day', 29) + moon(730, 80) + path('M590,600 L590,370', 'none', 10, CHL) + I(jasmine(), 590, 340, 1.7) + I(moth(), 700, 230, .9) + scent(520, 270, '#cfe6b0') + B(700, 560, 'at night', 29, '#fff'))
r_ = ''; wid = ((110, 78, 42, 12), (18, 44, 82, 110), (110, 76, 40, 10), (14, 42, 80, 110))
for k, f in enumerate(('#4a9e3c', '#a3c544', '#eec03a', '#f6a52c')):
    r_ += I(mango(f), 260 + k * 145, 110, 1.05)
    for j, c in enumerate((CHL, CARO, '#9aa0ab', '#e86aa0')): r_ += rect(205 + k * 145, 235 + j * 72, wid[j][k], 36, c, 6)
put('expl.13.0', r_ + ''.join(B(20, 262 + j * 72, n, 25, INK, 'start') for j, n in enumerate(('chlorophyll', 'carotenoids', 'starch', 'sugar'))) + arr(210, 550, 770, 550) + B(260, 590, 'raw', 26) + B(700, 590, 'ripe', 26))
ch = ''.join((thin(70 + k * 32, 360 + 22 * math.sin(k * .9), 70 + (k + 1) * 32, 360 + 22 * math.sin((k + 1) * .9), INK, 5) if k < 8 else '') for k in range(9)) + ''.join(circ(70 + k * 32, round(360 + 22 * math.sin(k * .9)), 15, '#f2d28a') for k in range(9))
put('expl.13.1', I(banana('#7ab648'), 200, 150, 1.6) + I(banana('#f6c744', True), 600, 150, 1.6) + ch + arr(365, 360, 445, 360) + ''.join(circ(x, y, 15, '#f2d28a') for x, y in ((490, 330), (540, 390), (580, 320), (620, 400), (655, 340), (700, 390), (735, 325), (510, 420), (690, 300))) + B(200, 270, 'raw', 29) + B(600, 270, 'ripe', 29) + B(200, 470, 'starch: one long chain', 27) + B(600, 480, 'small sugars', 27) + B(400, 560, 'each circle is one piece of sugar', 25))
bgf = I(banana('#f6c744', True), -95, 50, .95) + ''.join(I(mango('#5aa845'), x, y, .75) for x, y in ((40, 66), (110, 58), (76, -2))) + ''.join(dot(x, y, 6, '#6a5ad0') for x, y in ((-120, -40), (-80, -14), (-60, -66), (-30, -24), (0, -60), (10, 0), (36, -84), (70, -66), (110, -84), (140, -30), (-140, 10), (-20, 24)))
put('expl.14.0', tab(480) + I(bag(bgf, 420, 330), 400, 320) + B(190, 90, 'dots: ethylene gas', 28, '#6a5ad0') + B(200, 545, 'ripe banana', 27) + B(560, 545, 'green mangoes', 27) + thin(230, 520, 300, 400, INK, 4) + thin(540, 520, 480, 420, INK, 4))
bush = ''.join(I(leaf(), x, y, 1, r) for x, y, r in ((60, 470, -30), (120, 420, 20), (190, 470, -20), (260, 430, 30), (330, 470, -30), (90, 520, 10), (230, 520, -10), (320, 530, 20)))
put('expl.15.0', dn + sun(60, 110, 30) + bush + ''.join(circ(x, y, 14, '#d9263a') for x, y in ((150, 380), (210, 410), (280, 385), (110, 470), (300, 490))) + I(f'<g transform="scale(-1 1)">{bulbul()}</g>', 130, 250, 1) + circ(238, 236, 12, '#d9263a') + B(200, 40, 'by day: colour', 28) + path('M400,90 Q600,60 800,100', 'none', 14, '#7a5230') + I(hbat(), 530, 190, 1.25) + I(guava(), 690, 210, 1.1) + I(leaf('#3a7a34'), 620, 110, .8, 20) + I(leaf('#3a7a34'), 760, 130, .8, 70) + scent(665, 350, '#cfe6b0') + scent(590, 360, '#cfe6b0', 2) + B(600, 560, 'at night: scent', 28, '#fff') + moon(450, 460))
def half(o, i, s): return circ(0, 0, 62, o) + circ(0, 0, 50, i) + s
ora = half('#6fa83c', '#f8a73a', ''.join(thin(0, 0, 44 * math.cos(k * math.pi / 5), 44 * math.sin(k * math.pi / 5), '#fde0a8', 4) for k in range(10)))
gua = half('#a9cf5a', '#f48aa0', ''.join(dot(24 * math.cos(k * .9), 24 * math.sin(k * .9), 5, '#fbe6c0') for k in range(7)))
mgc = g(mango('#6aa845').split('<line')[0], 0, 0, 1.25) + g(path('M-6,-54 Q52,-50 48,8 Q40,60 -8,54 Q-54,40 -44,-8 Q-36,-48 -6,-54Z', '#f9b93a'), 0, 0, 1.02) + el(2, 4, 20, 34, '#e8cf94', 10)
put('expl.16.0', tab(460) + ''.join(I(a, x, 165, 1.15) + I(c, x, 385, 1.1) + B(x, 515, n, 29) for x, a, c, n in ((140, circ(0, 0, 58, '#6fa83c') + dot(0, -50, 6), ora, 'orange'), (400, mango('#6aa845'), mgc, 'Langra mango'), (660, guava(), gua, 'guava'))) + B(400, 50, 'green outside', 30) + B(400, 285, 'ripe inside', 30))
def br(c1, c2, x): return path(f'M{x - 150},400 Q{x},300 {x + 150},140', 'none', 12, '#7a5230') + ''.join(I(leaf(c1, c1), x + dx, y, .85, r) for dx, y, r in ((-120, 320, -70), (-50, 400, 40), (0, 250, -80), (60, 320, 50), (70, 160, -80), (130, 240, 60))) + ''.join(circ(x + dx, y, 22, c2) for dx, y in ((-80, 395), (-30, 270), (30, 340), (90, 250), (130, 160)))
put('expl.18.0', rect(20, 70, 370, 390, '#fff', 18) + rect(410, 70, 370, 390, '#fff', 18) + br(CHL, '#e0402c', 205) + br('#a3954a', '#8f7f3a', 595) + B(205, 510, 'three kinds of sensor', 28) + B(595, 510, 'two kinds of sensor', 28))
gr = thin(0, 0, 0, -150) + thin(0, 0, 190, 0) + wl([(4, -14), (40, -12), (70, -20), (95, -70), (120, -128), (150, -134), (184, -130)], '#d9622b', 7)
put('expl.19.0', I(sunfl('#a8742c'), 400, 130, 1.1) + rect(20, 270, 240, 240, '#fff', 16) + rect(280, 270, 240, 240, '#efe8fc', 16) + rect(540, 270, 240, 240, '#fff', 16) + I(sunfl('#a8742c'), 140, 390, .95) + I(sunfl('#2b1d52', '#ffe98a', '#4a3390'), 400, 390, .95) + I(gr, 570, 470, .95) + B(645, 500, 'kind of light', 23) + B(140, 550, 'a child', 29) + B(400, 550, 'a bee', 29) + B(660, 550, 'a machine', 29) + arr(310, 180, 200, 256) + arr(400, 236, 400, 264) + arr(490, 180, 600, 256))
pan = ''.join(el(x, y, 34, 30, '#4a4fc8') for x, y in ((-26, -34), (26, -34), (-38, 10), (38, 10))) + el(0, 36, 40, 32, '#5a5fd8') + circ(0, 4, 12, '#f6c744')
def rs(f, d): return rose.replace('#d9263a', f).replace('#8c1022', d)
put('expl.21.0', I(pan, 130, 200, 1.2) + thin(130, 270, 130, 360, CHL, 9) + arr(215, 200, 320, 200) + rect(222, 130, 90, 40, '#4a4fc8', 10) + B(267, 158, 'gene', 24, '#fff') + I(rose, 410, 200) + arr(500, 200, 590, 200) + I(rs('#b79ad0', '#7a5a9c'), 680, 200) + B(130, 410, 'pansy', 29) + B(410, 410, 'red rose', 29) + B(672, 410, 'the new rose:', 26) + B(672, 444, 'mauve, not blue', 26) + B(400, 540, 'one gene moves from the pansy to the rose', 27))
fish = path('M-90,0 Q-30,-46 50,0 L90,-32 L90,32 L50,0 Q-30,46 -90,0Z', '#a9b8c6') + dot(-60, -8, 6)
def pack(x, lab, l): return rect(x - 160, 120, 320, 300, '#e6f2f8', 14) + I(fish, x, 325, 1.25) + circ(x, 195, 46, lab) + B(x, 475, l, 29)
put('expl.22.0', pack(200, ANTH, 'fresh fish') + pack(600, BLUEG, 'spoiled fish') + B(400, 60, 'the round patch is the label', 27) + B(200, 512, 'label: purple', 26) + B(600, 512, 'label: blue-green', 26))

# ---------- flashcards ----------
put('term.11', tab(430) + I(lemon(), 140, 380, 1.3) + I(bottle('#f4e3c0'), 400, 340, 1.6) + I(path('M-90,0 Q-60,-40 -20,-14 Q20,-50 50,-10 Q90,-20 94,20 Q60,50 20,26 Q-20,50 -50,26 Q-90,40 -90,0Z', '#9a6a3c'), 660, 380) + B(140, 500, 'lemon', 29) + B(400, 500, 'vinegar', 29) + B(660, 500, 'tamarind', 29) + B(400, 130, 'sour things are acids', 34))
put('term.12', tab(430) + I(soap(), 220, 385, 1.6) + I(cup('#e3f4fc', .7, 130, 160), 560, 350) + I(spoon('#fff'), 610, 180, 1.1, 50) + B(220, 500, 'soap', 29) + B(560, 500, 'baking soda in water', 29) + B(400, 90, 'these are bases', 34))
lit = lambda x, c: I(cup('#eef4d8' if c == 'r' else '#e3f4fc', .6, 150, 180), x, 350) + rect(x - 18, 160, 36, 150, '#c9b6dc', 2) + rect(x - 18, 310, 36, 60, '#e8405c' if c == 'r' else '#3b66d8', 2)
put('term.14', tab(430) + lit(210, 'r') + lit(590, 'b') + B(210, 490, 'in lemon juice', 29) + B(210, 526, 'an acid: red', 27) + B(590, 490, 'in soapy water', 29) + B(590, 526, 'a base: blue', 27) + B(400, 110, 'strips of litmus paper', 32))
pr = ''
for k, c in enumerate(('#f0ead8', '#f3d3c8', '#ee9a9a', '#d9263a')): pr += circ(70 + k * 220, 300, 26, c)
for k in range(3): pr += path(f'M{180 + k * 220 - 52},350 Q{180 + k * 220 - 60},240 {180 + k * 220},236 Q{180 + k * 220 + 60},240 {180 + k * 220 + 52},350 L{180 + k * 220 + 22},350 Q{180 + k * 220},300 {180 + k * 220 - 22},350Z', ('#9fd0e8', '#b7dca0', '#f6d98a')[k]) + B(180 + k * 220, 215, f'protein {k + 1}', 26)
put('term.17', pr + ''.join(arr(102 + k * 220, 420, 258 + k * 220, 420, INK, 5) for k in range(3)) + B(70, 490, 'no colour', 25) + B(715, 490, 'red pigment', 25) + B(400, 560, 'each protein does one step', 29) + B(400, 110, 'three workers inside a petal cell', 30))
b = ''
for (x, y), f, a, l, bg in zip(((20, 20), (410, 20), (20, 310), (410, 310)), (hib('#f6c02c'), flower('#e86aa0', 6, '#f6c744', 34), hib(), jasmine()), (bee(), bflyw(), sunb(), bat()), ('honeybee', 'butterfly', 'sunbird', 'fruit bat'), ('#fdf3d0', '#fbe3ec', '#dff1fa', '#39426e')): b += quart(x, y, 370, 270, bg) + I(f, x + 100, y + 130, 1.25) + I(a, x + 255, y + 120, .95) + B(x + 185, y + 248, l, 28, '#fff' if bg == '#39426e' else INK)
put('term.21', b)
def potp(x): return path(f'M{x - 60},340 L{x + 60},340 L{x + 46},430 L{x - 46},430Z', '#c8643c') + thin(x, 340, x, 250, CHL, 8) + I(leaf(), x + 42, 270, .7, -25) + I(leaf(), x - 42, 290, .7, 205)
put('term.28', tab(430) + potp(210) + potp(590) + I(cup('#a8683f', .6, 80, 80), 100, 190, 1, 40) + I(cup('#bfe3f5', .6, 80, 80), 480, 190, 1, 40) + B(210, 490, 'gets tea', 29) + B(590, 490, 'gets plain water', 29) + B(590, 526, 'this one is the control', 27))

# ---------- things needed ----------
def tray(key, things):
    n = len(things); c = 3 if n <= 6 else 4; rw = math.ceil(n / c); w = 740 / c; h = 540 / rw if rw > 1 else 330; y0 = 30 if rw > 1 else 130; b = rect(20, 20, 760, 560, '#f2dbaa', 24)
    for k, (f, l, s) in enumerate(things):
        last = n - (rw - 1) * c; cx = 30 + w * (k % c + .5) if k < (rw - 1) * c else 400 + w * (k % c - (last - 1) / 2); cy = y0 + h * (k // c) + h * .42
        L = l.split('|'); b += I(f, round(cx), round(cy), s * (1 if rw < 3 else .8)) + ''.join(B(round(cx), round(y0 + h * (k // c) + h - 30 + j * 25 - (len(L) - 1) * 12), t, 23) for j, t in enumerate(L))
    put(key, b)
cups9 = ''.join(I(cup('#fff', 0, 40, 44), (k % 3 - 1) * 48, (k // 3 - 1) * 48) for k in range(9))
cups3 = ''.join(I(cup('#fff', 0, 60, 70), (k - 1) * 64, 0) for k in range(3))
pap = I(sheet(90, 112, 3), 0, 0); pp = I(sheet(80, 104, 3), -24, 0) + I(pencil(), 40, 10, .7, -60)
bowls = I(bowl(), 0, 0, .7)
water = I(cup('#bfe3f5', .7), 0, 0)
tray('flow.e1', ((cabbage(), 'purple cabbage', .9), (heap('#f0b32c'), 'turmeric', .9), (beet(), 'beetroot', .8), (lemon(), 'lemon', 1), (heap('#fff'), 'baking soda', .9), (cups9, '9 clear cups', .9), (I(soap(), 0, 0, .9), 'bar of soap', 1), (I(tissue(100, 80), -10, 0) + I(pencil(), 40, 30, .6, -40), 'paper, tissue,|pen', 1), (I(bowl(), -10, -20, .55) + I(bowl(), 20, 24, .55), '2 bowls', 1), (I(grater(), -30, 0, .8) + I(knife(), 40, 0, .7, 80), 'grater, knife|(grown-up)', 1), (''.join(I(spoon(), k * 24 - 24, 0, .6) for k in range(3)), 'spoons', 1.1), (water, 'warm water', .9)))
tray('flow.e2', ((''.join(I(tomato('#a9cf5a'), (k % 3 - 1) * 56, (k // 3) * 56 - 28, .55) for k in range(6)), '6 green tomatoes', 1.1), (banana('#f6c744', True), '1 very ripe banana', 1.2), (I(bag(None, 90, 110), -40, 0) + I(bag(None, 90, 110), 50, 10), '2 paper bags', 1), (plate(), 'plate', 1.1), (''.join(rect(-40, k * 32 - 46, 80, 24, '#fff', 3) for k in range(3)) + I(pencil('#2f62d8'), 50, 20, .6, -60), 'pen and 3 labels', 1), (pencils(), 'coloured pencils', 1)))
tray('flow.e3', ((''.join(I(leaf(), 0, k * 34 - 34, .9, k * 12 - 12) for k in range(3)), 'spinach or|coriander leaves', 1), (strips(), '2 strips of|filter paper', 1), (bottle('#dff1fa'), 'surgical spirit|(grown-up)', 1), (jar(), 'tall clear cup', 1), (I(pencil(), 0, -24) + I(pencil(), 0, 4) + I(tape(), 0, 48, .7), '2 pencils, tape', 1), (coin(), 'coin', 1.3)))
food = I(leaf(), -70, -34, .5) + I(carrot(), 0, -34, .5) + I(tomato(), 66, -34, .5) + I(jamun(), -70, 34, .6) + I(beet(), 0, 30, .5) + I(marigold(), 66, 34, .6)
tray('flow.a1', ((food, '8 to 10 coloured|things', 1.1), (tissue(130, 100), 'white tissue', 1), (I(bowl('#dfe4ea', '#f2cf3c'), 0, 0, .75), 'cooking oil', 1), (I(bowl('#dfe4ea', '#bfe3f5'), 0, 0, .75), 'water', 1), (pp, 'pencil and paper', 1.1)))
tray('flow.a2', ((cabbage(), 'quarter of a|purple cabbage', 1), (plate(), 'plate with a rim', 1.1), (I(tissue(100, 90), -12, -8) + I(tissue(100, 90), 12, 12), '2 kitchen towels', 1), (I(lemon(), -44, 0, .8) + I(heap('#fff'), 46, 0, .7), 'lemon,|baking soda', 1), (buds(), 'cotton buds', 1.1), (pencil('#2f62d8'), 'pen', 1)))
fb = I(tomato(), -44, -30, .8) + I(guava(), 44, -32, .8) + I(banana(), 0, -50, .9) + I(circ(0, 0, 40, '#c8202c') + thin(0, -36, 4, -54), 0, -18, .75) + I(leaf(), -78, -30, .6, -50) + I(leaf(), 78, -30, .6, 230)
fbowl = fb + I(path('M-90,-20 Q-80,56 0,58 Q80,56 90,-20Z', '#dfe4ea'), 0, 10)
tray('flow.a3', ((fbowl, 'bowl of 4 fruits|and green leaves', 1.3), (I(phone(), 0, 0, .8), 'phone with a black-|and-white setting', 1)))
three = I(marigold(), -60, 10, .8) + I(jasmine(), 4, -30, .8) + I(hib(), 56, 24, .8)
tray('flow.a4', ((three, '3 different flowers', 1.1), (pp, 'paper and pencil', 1.1), (lens(), 'magnifying glass|(if you have one)', 1)))
tray('flow.a5', ((pap, 'paper', 1), (pencils(), 'coloured pencils', 1), (I(scissors(), -40, 0, .9) + I(glue(), 44, 0, .9), 'scissors and glue|(if you like)', 1)))
tray('flow.a6', ((lantana(), 'lantana or madhumalti,|or a photo of one', 1), (pp, 'paper and pencil', 1.1)))
tray('flow.p1', ((banana('#7ab648'), 'green banana', 1.1), (tomato('#cfd98a'), 'hard, pale tomato', 1), (guava('#7fb548'), 'raw guava', 1), (plate(), 'plate', 1), (pencils(), 'coloured pencils', .9), (pap, 'notebook', 1), (I(rect(-20, -26, 40, 70, '#8a3a1c', 6) + rect(-12, -46, 24, 20, '#2a2f45', 3), 0, 0), 'iodine (if you like,|grown-up)', 1)))
tray('flow.p2', ((''.join(I(cup(c, .6, 56, 60), (k % 3 - (1 if k < 3 else .5)) * 60, (k // 3) * 66 - 32) for k, c in enumerate((TURM, BETA, ANTH, CHL, '#d9263a'))), '5 plant colours', 1), (strips(5), '5 strips of|thick paper', .75), (I(buds(), 0, 0), 'brush or|cotton buds', 1), (rect(-60, -44, 120, 88, '#3a3f58', 4), 'dark card or foil', 1), (tape(), 'tape or clips', 1.1), (rect(-60, -60, 120, 110, '#bfe3f5', 4) + sun(20, -20, 16) + rect(-72, 50, 144, 14, '#fff', 3), 'sunny window sill', 1)))
tray('flow.ch1', ((cup(ANTH, .7, 100, 120), 'cabbage water', 1), (''.join(I(bottle(c), (k % 3 - 1) * 58, (k // 3) * 74 - 36, .55) for k, c in enumerate(('#fdf0a0', '#f4e3c0', '#b98a54', '#dff1fa', '#fff', '#fbd6e0'))), '6 kitchen liquids', 1.1), (cups3, 'clear cups', 1), (I(spoon(), -40, 0, .8) + I(sheet(70, 90), 40, 0), 'teaspoon, paper', 1), (pencils(), 'coloured pencils', 1)))
tray('flow.ch2', ((I(tomato(), -60, 0, .8) + I(guava(), 10, 4, .8) + I(banana('#7ab648'), 78, 0, .7), '3 or 4 fruits,|raw and ripe', .9), (pp, 'paper and pencil', 1.1), (scale_(), 'small kitchen scale|(if you have one)', 1), (ruler(), 'ruler', 1)))

# ---------- steps ----------
def step(k, body, y=440): put(f'setup.{k}', tab(y) + body)
shred = ''.join(path(f'M{x},{y} q20,-16 44,2', 'none', 9, '#5d2b86') for x, y in ((250, 262), (310, 284), (380, 258), (440, 282), (500, 262), (350, 300), (430, 306)))
step('e1.0', I(bowl('#dfe4ea', '#b79ad8'), 400, 330, 2.1) + shred + I(spoon(), 480, 170, 1.6, 15) + B(400, 510, 'chopped cabbage in 2 cups of warm water', 28) + B(400, 548, 'press with a spoon, wait 10 minutes', 27))
step('e1.1', I(cup(TURM, .75, 150, 180), 180, 345) + I(spoon('#f0b32c'), 220, 180, 1.2, 20) + I(cup(BETA, .75, 150, 180), 430, 345) + I(grater(), 620, 370, 1.2) + I(beet(), 720, 375, .7) + B(180, 495, '1 teaspoon turmeric', 25) + B(180, 528, 'in 1 cup of water', 25) + B(540, 495, 'grated beetroot', 25) + B(540, 528, 'in 1 cup of water', 25))
def grid(b='', e1=None):
    s = rect(185, 75, 590, 480, '#fff', 8) + ''.join(B(x, 55, t, 27) for x, t in ((290, 'lemon'), (480, 'plain'), (670, 'baking soda')))
    for r, (n, c) in enumerate((('cabbage', ANTH), ('turmeric', TURM), ('beetroot', BETA))): s += B(95, 165 + r * 155, n, 28) + ''.join(I(cup(c, .5, 100, 110), x, 155 + r * 155) for x in (290, 480, 670))
    return s + b
put('setup.e1.2', grid(), '#ecd3a4')
def rec(f=None, n=0):
    b = I(sheet(560, 480), 360, 300) + ''.join(B(x, 110, t, 24) for x, t in ((300, 'lemon'), (420, 'plain'), (550, 'baking soda')))
    for r, c in enumerate((ANTH, TURM, BETA)): b += B(165, 190 + r * 130, ('cabbage', 'turmeric', 'beetroot')[r], 24) + ''.join(circ(x, 182 + r * 130, 44, c if (k == 1 and n > r) else '#fff') for k, x in enumerate((300, 420, 550)))
    return b
put('setup.e1.3', rec() + I(pencil(), 710, 300, 1.4, -60), '#ecd3a4')
def three_(c, hand_): return ''.join(I(cup(c, .6, 130, 160), x, 360) + B(x, 490, t, 27) for x, t in ((160, 'left: lemon'), (400, 'middle: plain'), (640, 'right: baking soda'))) + hand_
step('e1.4', three_(ANTH, I(spoon('#ffe98a'), 200, 170, 1.1, 65) + drop(160, 235, .7, '#ffe04a') + I(lemon(), 330, 110)) + B(595, 115, '1 teaspoon of lemon juice', 27) + B(400, 545, 'do the same in all three rows', 26))
step('e1.5', three_(ANTH, I(spoon('#fff'), 690, 170, 1.1, 65) + ''.join(dot(x, y, 4, '#8f8f98') for x, y in ((640, 215), (652, 232), (632, 245)))) + B(300, 110, 'half a teaspoon of baking soda', 27) + B(400, 545, 'do the same in all three rows', 26))
step('e1.6', I(tissue(420, 260), 330, 300) + el(330, 300, 130, 80, TURM) + I(soap(), 560, 180, 1.5, -25) + drop(470, 250, .5) + arr(590, 260, 440, 300) + B(330, 490, 'turmeric stain on white tissue', 27) + B(620, 100, 'wet bar of soap', 27) + B(400, 540, 'rub half of the stain', 27))
put('setup.e1.7', rec(n=3) + I(pencils(), 710, 300, 1, -70), '#ecd3a4')
tg = '#a9cf5a'
def pair(x, y, s=.8, c=tg): return I(tomato(c), x - 40, y, s) + I(tomato(c), x + 40, y, s)
step('e2.0', pair(120, 390) + pair(310, 390) + pair(500, 390) + I(banana('#f6c744', True), 690, 380, 1.1) + ''.join(B(x, 500, t, 26) for x, t in ((120, 'pair 1'), (310, 'pair 2'), (500, 'pair 3'), (690, 'ripe banana'))))
b1 = pair(0, 40, .62) + I(banana('#f6c744', True), 0, -24, .8)
step('e2.1', I(bag(b1, 200, 250), 140, 315) + I(bag(pair(0, 40, .62), 200, 250), 390, 315) + I(plate(), 655, 430, 1.2) + pair(655, 380) + B(140, 490, 'banana bag', 28) + B(390, 490, 'tomato bag', 28) + B(655, 490, 'plate', 28))
put('setup.e2.2', rect(30, 400, 740, 26, '#a9743c', 4) + rect(70, 426, 24, 180, '#a9743c', 2) + rect(706, 426, 24, 180, '#a9743c', 2) + I(bag(None, 160, 200), 150, 300) + I(bag(None, 160, 200), 390, 300) + I(plate(), 630, 384, 1.1) + pair(630, 340) + B(150, 320, 'banana bag', 24) + B(390, 320, 'tomato bag', 24) + B(630, 260, 'plate', 26) + B(400, 110, 'the same shelf, out of the sun', 30))
step('e2.3', I(bag(None, 190, 230), 130, 325) + I(tomato('#b9c95a'), 370, 380, 1.1) + I(hand(), 460, 330, 1, -20) + I(sheet(150, 190, 5), 690, 330) + I(pencil(), 700, 440, .9, -20) + B(130, 500, 'out for one minute', 24) + B(400, 500, 'press gently', 27) + B(680, 500, 'write the scores', 25))
step('e2.4', ''.join(rect(x - 105, 300, 210, 160, '#fff', 8) + I(circ(0, 6, 48, '#dfe0e4') + q(0, 26, 50), x - 46, 370, .9) + I(circ(0, 6, 48, '#dfe0e4') + q(0, 26, 50), x + 46, 370, .9) + B(x, 447, t, 24) for x, t in ((140, 'banana bag'), (400, 'tomato bag'), (660, 'plate'))) + B(400, 150, 'day 4: which pair is the reddest?', 31) + B(400, 540, 'write the last scores', 27), 490)
step('e3.0', rect(230, 90, 130, 420, '#fff', 4) + thin(230, 420, 360, 420, '#8f8f98', 3) + I(leaf(), 300, 418, 1.3) + I(coin(), 400, 350, 1.4) + arr(330, 365, 260, 395, INK, 5) + thin(190, 420, 190, 510) + thin(180, 420, 200, 420) + thin(180, 510, 200, 510) + B(110, 475, '2 cm', 29) + B(600, 300, 'rub the leaf with a', 27) + B(600, 334, 'coin along the line,', 27) + B(600, 368, '6 to 8 times', 27), 540)
def hang(wet): return path('M260,200 L540,200 L520,500 L280,500Z', '#eef8fd') + f'<rect x="283" y="455" width="234" height="43" fill="#bfe3f5"/>' + rect(370, 160, 60, 310, '#fff', 2) + (f'<rect x="372" y="{wet}" width="56" height="{468 - wet}" fill="#d9ecf5"/>' if wet else '') + rect(372, 410, 56, 12, CHL, 0) + I(pencil(), 400, 160, 2.6)
step('e3.1', hang(0) + thin(430, 416, 560, 400, INK, 3) + B(570, 408, 'green stripe,', 25, INK, 'start') + B(570, 438, 'above the liquid', 25, INK, 'start') + thin(300, 480, 230, 480, INK, 3) + B(222, 470, 'spirit,', 25, INK, 'end') + B(222, 500, '1 cm deep', 25, INK, 'end') + B(400, 90, 'strip taped to a pencil', 29), 510)
step('e3.2', hang(215) + rect(360, 225, 80, 178, '#fff', 8) + q(400, 340) + clock(660, 200, 60, .46) + B(660, 305, '25 to 30 minutes', 26) + arr(215, 430, 215, 240, '#4aa3df', 8) + B(115, 320, 'the liquid', 26) + B(115, 352, 'climbs up', 26) + B(400, 90, 'wait until the wet part is nearly at the top', 27), 510)
put('setup.e3.3', I(sheet(620, 500, 0), 400, 300) + ''.join(rect(x, 110, 70, 340, '#fbf6e6', 2) + rect(x + 6, 120, 58, 280, '#fff', 4) + q(x + 35, 285) + rect(x + 2, 410, 66, 12, CHL, 0) + ''.join(thin(x + 90, y, x + 220, y, '#c9ced8', 3) for y in (160, 220, 280, 340, 400)) + B(x + 90, 495, t, 27) for x, t in ((140, 'spinach'), (440, 'coriander'))), '#ecd3a4')
foods = ((leaf(), .55), (carrot(), .5), (tomato(), .7), (brinjal(), .65), (jamun(), .8), (beet(), .6), (marigold(), .75), (cabbage(), .65))
step('a1.0', ''.join(I(f, 60 + k * 97, 350, s) + rect(25 + k * 97, 440, 72, 40, '#fff', 3) + B(61 + k * 97, 469, '?', 26, '#8f8f98') for k, (f, s) in enumerate(foods)) + B(400, 180, 'which family is each one?', 32) + B(400, 540, 'a paper strip with your guess in front of each', 27), 410)
step('a1.1', I(tissue(480, 300), 400, 290) + el(400, 300, 90, 60, CARO) + drop(275, 190, 1.1, '#9fd3f2') + drop(525, 190, 1.1, '#f2cf3c') + arr(275, 225, 315, 280) + arr(525, 225, 485, 280) + B(230, 110, 'a drop of water', 28) + B(570, 110, 'a drop of oil', 28) + B(400, 500, 'a coloured stain on white tissue', 28), 460)
put('setup.a1.2', ''.join(circ(x, 175, 92, '#fff') + B(x, 305, n, 25) for x, n in ((100, 'chlorophyll'), (300, 'carotenoid'), (500, 'anthocyanin'), (700, 'betalain'))) + ''.join(I(f, 60 + k * 97, 440, s) for k, (f, s) in enumerate(foods)) + B(400, 560, 'which circle does each one go in?', 29), '#ecd3a4')
step('a2.0', I(el(0, 0, 90, 26, '#eef2f5') + el(0, -3, 70, 17, '#9a6ac8'), 400, 400, 3) + I(tissue(300, 130), 400, 230, 1, -4) + arr(400, 305, 400, 365, INK, 7) + B(400, 110, 'white kitchen towel', 29) + B(400, 530, 'purple cabbage water on a plate, 30 seconds', 28), 470)
step('a2.1', rect(260, 190, 290, 210, '#a77ccf', 6) + B(405, 300, 'damp purple paper', 27, '#fff') + I(cup('#fdf3a8', .6), 120, 380) + I(cup('#f4f8fa', .6), 690, 380) + I(thin(0, -70, 0, 50, '#4aa3df', 7) + el(0, 56, 10, 15, '#fff'), 135, 315, 1, 12) + I(thin(0, -70, 0, 50, '#4aa3df', 7) + el(0, 56, 10, 15, '#fff'), 675, 315, 1, -12) + B(120, 490, 'lemon juice', 27) + B(690, 490, 'baking soda', 27) + B(690, 522, 'in water', 27) + B(400, 100, 'one cotton bud for each', 30), 430)
step('a2.2', rect(250, 90, 300, 190, '#a77ccf', 6) + q(400, 210, 70).replace('#8f8f98', '#ffffff') + ''.join(I(cup(c, .6, 100, 110), x, 385) + B(x, 490, t, 26) + B(x, 520, u, 26) for x, c, t, u in ((110, '#f6ead0', 'vinegar', ''), (300, '#b98a54', 'tamarind', 'water'), (500, '#f3dfe8', 'soapy', 'water'), (690, '#dff1fa', 'plain', 'water'))), 430)
step('a3.0', I(fbowl, 320, 400, 1.9) + I(phone(I(fbowl, 0, 10, .48)), 650, 230, 1, 0) + B(320, 560, 'the same bowl, two photos', 28) + B(650, 400, 'first in colour,', 24) + B(650, 430, 'then black and white', 24), 490)
put('setup.a3.1', rect(40, 90, 340, 360, '#fff', 8) + I(fbowl, 210, 300, 1.55) + rect(420, 90, 340, 360, '#dcdcdf', 8) + q(590, 300, 110) + B(210, 505, 'photo in colour', 29) + B(590, 505, 'photo in black and white', 27) + B(400, 50, 'which fruit is hard to find now?', 29))
step('a3.2', I(face(True), 260, 240, 2) + path('M170,440 Q180,330 260,328 Q340,330 350,440Z', '#e8593b') + I(guava(), 385, 290, .9) + I(hand(), 440, 340, .8, 20) + I(banana(), 560, 400, .9) + I(tomato(), 680, 395, .9) + B(400, 510, 'eyes closed: smell, and press gently', 29))
def tb(heads, col): return ''.join(thin(x, 250, x, 560, '#8f8f98', 3) for x in col) + ''.join(thin(60, y, 740, y, '#8f8f98', 3) for y in (250, 310, 394, 478, 560)) + ''.join(B(x, 290, h, 25) for x, h in heads)
put('setup.a4.0', I(marigold(), 160, 110, 1.1) + I(jasmine(), 400, 110, 1.2) + I(hib(), 640, 115, 1.1) + B(160, 215, 'marigold', 26) + B(400, 215, 'jasmine', 26) + B(640, 215, 'hibiscus', 26) + rect(60, 250, 680, 310, '#fff', 2) + tb(((145, 'flower'), (315, 'colour'), (485, 'scent'), (655, 'shape')), (230, 400, 570)) + B(145, 360, 'marigold', 24) + B(145, 444, 'jasmine', 24) + B(145, 528, 'hibiscus', 24))
def vis(y=450, s=.85): return ''.join(rect(x - 88, y - 80, 176, 160, '#fff', 12) + I(f, x, y - 14, s * m) + B(x, y + 64, n, 25) for x, f, n, m in ((105, bee(), 'honeybee', 1), (302, sunb(), 'sunbird', .8), (498, moth(), 'moth', .9), (695, bflyw(), 'butterfly', .9)))
put('setup.a4.1', vis() + ''.join(I(f, x, 150, 1.3) + B(x, 275, 'visitor: ?', 27) for x, f in ((160, marigold()), (400, jasmine()), (640, hib()))) + B(400, 340, 'who visits each flower?', 29))
put('setup.a4.2', f'<rect class="o" x="-10" y="440" width="820" height="200" fill="#b9d98a"/>' + I(face(), 180, 240, 1.3) + path('M110,450 Q110,310 180,300 Q250,310 260,450Z', '#4aa3df') + I(sheet(90, 70, 2), 250, 390, 1, -8) + ''.join(I(leaf(), x, y, 1.1, r) for x, y, r in ((560, 400, -40), (640, 350, 30), (700, 410, -20), (610, 430, 10), (690, 300, -60))) + ''.join(I(hib(), x, y, .7) for x, y in ((570, 320), (650, 260), (720, 350))) + dashed([(290, 500), (530, 500)]) + B(410, 540, 'a little away', 27) + clock(410, 110, 50, .167) + B(410, 200, '10 minutes', 27), '#d6edf9')
def four(x, y, f, n, bg): return quart(x, y, 370, 250, bg) + I(f, x + 185, y + 105, 1.25) + B(x + 185, y + 225, n, 29, '#fff' if bg != '#dff1fa' else INK)
put('setup.a5.0', four(20, 60, bee(), 'honeybee, by day', '#dff1fa') + four(410, 60, sunb(), 'sunbird, by day', '#dff1fa') + four(20, 330, moth(), 'moth, at night', '#39426e') + four(410, 330, bat(), 'fruit bat, at night', '#39426e') + B(400, 42, 'choose one visitor', 29))
outl = flower('#ffffff', 5, '#fff', 60)
put('setup.a5.1', I(sheet(640, 500), 370, 300) + I(outl, 210, 250, 1.1) + thin(210, 370, 210, 510, INK, 4) + ''.join(B(370, 170 + k * 90, t, 27, INK, 'start') + thin(370, 205 + k * 90, 660, 205 + k * 90, '#c9ced8', 3) for k, t in enumerate(('colour:', 'scent:', 'shape:', 'opens at:'))) + I(pencils(), 735, 400, .8, -70), '#ecd3a4')
step('a5.2', I(face(), 170, 220, 1.5) + path('M70,440 Q80,300 170,290 Q260,300 270,440Z', '#7ab648') + rect(290, 130, 230, 300, '#fff', 4) + I(flower('#ffffff', 5, '#fff', 42), 405, 250) + thin(405, 330, 405, 410, INK, 4) + I(rect(0, -14, 80, 28, SKIN, 14), 230, 330, 1, -30) + I(face(), 650, 210, 1.5) + path('M550,440 Q560,290 650,280 Q740,290 750,440Z', '#c8643c') + B(400, 510, 'explain each part of your flower', 29))
def lant(x, y, s): return I(path('M0,60 L0,150', 'none', 9, CHL) + lantana(), x, y, s)
put('setup.a6.0', lant(300, 240, 1.9) + I(leaf(), 190, 500, 1.4, 20) + I(leaf(), 410, 500, 1.4, 160) + I(sheet(130, 170, 4), 660, 260) + I(pencil(), 680, 380, 1, -50) + B(662, 480, 'count each colour', 25) + B(652, 560, 'look, but never taste', 25, '#b0303a'), '#e9f3da')
put('setup.a6.1', I(sheet(480, 480), 300, 300) + f'<circle cx="300" cy="290" r="190" fill="none" stroke="#8f8f98" stroke-width="4"/>' + ''.join(circ(round(300 + r * math.cos(k * 2 * math.pi / n)), round(290 + r * math.sin(k * 2 * math.pi / n)), 26, '#fff') for r, n in ((60, 5), (145, 10)) for k in range(n)) + I(pencil('#ffd23c'), 670, 230, 1.4, -30) + I(pencil('#f07fae'), 670, 320, 1.4, -30) + B(660, 440, 'colour them like', 26) + B(660, 472, 'your bunch', 26), '#ecd3a4')
put('setup.a6.2', lant(400, 330, 1.35) + rect(30, 60, 320, 130, '#fff', 20) + poly([(270, 190), (310, 190), (330, 240)], '#fff') + rect(450, 60, 320, 130, '#fff', 20) + poly([(490, 190), (530, 190), (470, 240)], '#fff') + B(190, 115, 'Yes, cheating is good', 25) + B(190, 148, 'for her, because ...', 25) + B(610, 115, 'No, it is bad for', 25) + B(610, 148, 'her, because ...', 25), '#e9f3da')
fr3 = lambda b, t, gv: I(plate(), 400, 400, 3.2) + I(banana(b), 250, 350, 1.3) + I(tomato(t), 420, 350, 1.1) + I(guava(gv), 560, 355, 1.1)
step('p1.0', fr3('#7ab648', '#cfd98a', '#7fb548') + B(250, 225, 'green banana', 26) + B(420, 190, 'hard tomato', 26) + B(590, 225, 'raw guava', 26) + B(400, 540, 'one plate, away from the sun and the stove', 28), 400)
step('p1.1', I(guava('#8fbb4c'), 320, 350, 1.8) + I(hand(), 470, 300, 1.3, -14) + B(400, 510, 'press gently with one finger', 29) + B(160, 130, 'day 2', 34), 450)
step('p1.2', I(face(), 300, 220, 1.9) + I(banana('#c9c94a'), 470, 300, 1.3) + path('M190,450 Q200,320 300,310 Q400,320 410,450Z', '#4aa3df') + B(400, 510, 'sniff near the stalk', 29) + B(660, 130, 'day 3', 34), 450)
step('p1.3', rect(190, 380, 420, 30, '#b0834c', 8) + I(gua, 320, 320) + I(guava('#a9cf5a'), 470, 325, 1) + I(knife(), 560, 230, 1.3, 30) + B(400, 510, 'a grown-up washes and cuts it', 28) + B(160, 130, 'day 4', 34), 410)
def tbl7(n, y0=100):
    b = rect(90, 60, 620, 480, '#fff', 4) + ''.join(B(x, 100, t, 25) for x, t in ((170, 'day'), (320, 'banana'), (480, 'tomato'), (630, 'guava'))) + ''.join(thin(x, 60, x, 540, '#8f8f98', 3) for x in (240, 400, 560))
    for k in range(7): b += thin(90, 120 + k * 60, 710, 120 + k * 60, '#8f8f98', 3) + B(170, 160 + k * 60, str(k + 1), 27) + (''.join(wl([(x - 40 + j * 10, 152 + k * 60 + (4 if j % 2 else -4)) for j in range(9)], '#8f8f98', 4) for x in (320, 480, 630)) if k < n else '')
    return b
put('setup.p1.4', tbl7(4) + I(pencil(), 680, 440, 1.3, -140), '#ecd3a4')
step('p1.5', fr3('#f0cc44', '#e0783c', '#a9cf5a') + B(400, 130, 'day 6: look for mould first', 31) + B(400, 540, 'fuzzy or dark wet spots: throw the fruit away', 27), 400)
put('setup.p1.6', rect(20, 30, 760, 545, '#fff', 6) + ''.join(thin(140 + k * 90, 90, 140 + k * 90, 470, '#dfe4ea', 3) + B(140 + k * 90, 505, str(k + 1), 27) for k in range(7)) + ''.join(thin(140, 470 - k * 76, 680, 470 - k * 76, '#dfe4ea', 3) + B(112, 479 - k * 76, str(k + 1), 27) for k in range(5)) + thin(140, 90, 140, 470) + thin(140, 470, 690, 470) + B(410, 548, 'day', 28) + B(150, 76, 'softness: 1 is hard, 5 is very soft', 27, INK, 'start') + I(pencils(), 725, 280, .55, -80), '#ecd3a4')
PC = (('turmeric', TURM), ('beetroot', BETA), ('cabbage', ANTH), ('spinach', CHL), ('hibiscus', '#d9263a'))
def strip(x, y, c, cov=True, w=124, h=54, qm=False): return rect(x, y, w * 2, h, '#fff', 3) + f'<rect x="{x + 8}" y="{y + 14}" width="{w * 2 - 16}" height="{h - 28}" fill="{c}"/>' + (rect(x, y - 5, w, h + 10, '#3a3f58', 3) if cov else '') + (rect(x + w, y, w, h, '#fff', 3) + B(x + w * 1.5, y + 38, '?', 32, '#8f8f98') if qm else '')
put('setup.p2.0', ''.join(B(30, 128 + k * 92, n, 28, INK, 'start') + strip(200, 92 + k * 92, c, True, 190) for k, (n, c) in enumerate(PC)) + B(295, 60, 'dark card', 27) + B(485, 60, 'open half', 27) + B(690, 300, '15 cm long', 25) + B(690, 332, '4 cm wide', 25), '#ecd3a4')
win = f'<rect width="800" height="400" fill="#bfe3f5"/>' + sun(660, 100, 46) + thin(400, 0, 400, 400, '#fff', 14) + thin(0, 190, 800, 190, '#fff', 14) + rect(-10, 390, 820, 50, '#fff', 0)
def sill(cov=True): return ''.join(g(rect(-40, -120, 80, 170, '#fff', 3) + f'<rect x="-30" y="-108" width="60" height="146" fill="{c}"/>' + (rect(-44, -124, 42, 178, '#3a3f58', 3) if cov else ''), 90 + k * 155, 350) + B(90 + k * 155, 475, n, 25) for k, (n, c) in enumerate(PC))
put('setup.p2.1', win + sill() + B(400, 545, 'day 2: side by side on a sunny window sill', 28), '#f0dfb8')
put('setup.p2.2', rect(120, 240, 480, 110, '#fff', 4) + f'<rect x="136" y="265" width="448" height="60" fill="{ANTH}"/>' + rect(360, 246, 232, 98, '#fff', 3) + q(476, 322, 60) + I(rect(-120, -60, 240, 120, '#3a3f58', 4), 240, 140, 1, -10) + arr(190, 235, 190, 190, INK, 7) + I(hand(), 395, 130, .9, 10) + B(240, 420, 'the covered half', 27) + B(476, 420, 'the open half', 27) + B(400, 510, 'day 3: lift the card, compare, put it back', 28), '#ecd3a4')
def ptab(): return rect(60, 90, 680, 400, '#fff', 4) + ''.join(B(x, 130, t, 24) for x, t in ((140, 'colour'), (290, 'day 2'), (410, 'day 3'), (530, 'day 4'), (650, 'day 5'))) + ''.join(thin(x, 90, x, 490, '#8f8f98', 3) for x in (225, 350, 470, 590)) + ''.join(thin(60, 150 + k * 68, 740, 150 + k * 68, '#8f8f98', 3) + B(140, 194 + k * 68, n, 24) for k, (n, c) in enumerate(PC))
put('setup.p2.3', ptab() + I(pencil(), 560, 460, 1.3, -140) + B(400, 50, 'write: same, paler or much paler', 29), '#ecd3a4')
put('setup.p2.4', win + sill() + rect(20, 20, 180, 110, '#fff', 8) + rect(20, 20, 180, 34, '#e8593b', 8) + B(110, 105, 'day 5', 32) + B(400, 545, 'keep them in the same place all week', 28), '#f0dfb8')
put('setup.p2.5', ''.join(strip(60, 60 + k * 68, c, False, 120, 52, True) + B(320, 97 + k * 68, n, 25, INK, 'start') for k, (n, c) in enumerate(PC)) + ''.join(rect(560, 60 + k * 68, 200, 52, '#fff', 6) + B(590, 96 + k * 68, str(k + 1), 28) for k in range(5)) + arr(450, 220, 540, 220) + B(660, 435, 'from most faded', 25) + B(660, 467, 'to least faded', 25) + B(400, 550, 'day 6: all the cards come off', 29), '#ecd3a4')
LQ = (('lemon', '#fdf0a0'), ('vinegar', '#f6ead0'), ('tamarind', '#b98a54'), ('water', '#dff1fa'), ('soda', '#f4f8fa'), ('soap', '#f3dfe8'))
step('ch1.0', ''.join(I(cup(c, .6, 74, 70), 75 + k * 130, 190) + B(75 + k * 130, 130, n, 25) + arr(75 + k * 130, 235, 75 + k * 130, 285, INK, 5) + I(cup(ANTH, .55, 100, 120), 75 + k * 130, 360) for k, (n, c) in enumerate(LQ)) + B(400, 490, '3 tablespoons of cabbage water in each cup,', 27) + B(400, 524, 'and 1 teaspoon of one liquid', 27) + B(400, 70, 'soda: baking soda in water. soap: soap in water', 23), 430)
put('setup.ch1.1', ''.join(I(cup('#e6e0ee', .55, 96, 120), 75 + k * 130, 200) + B(75 + k * 130, 225, '?', 40, '#8f8f98') for k in range(6)) + arr(330, 310, 60, 310) + arr(470, 310, 740, 310) + B(190, 350, 'the pinkest', 27) + B(610, 350, 'the greenest', 27) + rect(40, 400, 720, 90, '#fff', 4) + ''.join(thin(160 + k * 120, 400, 160 + k * 120, 490, '#c9ced8', 3) for k in range(5)) + B(100, 455, 'acid', 28) + B(700, 455, 'base', 28) + B(400, 545, 'your colour chart', 29), '#ecd3a4')
put('setup.ch1.2', I(cup(ANTH, .55, 170, 200), 220, 240) + I(spoon('#f4f8fa'), 290, 90, 1, 50) + B(220, 385, 'cabbage water and', 26) + B(220, 417, 'the mystery liquid', 26) + B(560, 250, '?', 130, '#8f8f98') + rect(40, 460, 720, 80, '#fff', 4) + B(100, 512, 'acid', 28) + B(700, 512, 'base', 28) + B(400, 512, 'where does it go?', 28) + arr(560, 290, 560, 445), '#ecd3a4')
step('ch2.0', I(tomato('#a9cf5a'), 90, 370, .9) + I(tomato(), 200, 370, .9) + I(guava('#7fb548'), 340, 370, .9) + I(guava('#b9d96a'), 450, 370, .9) + I(banana('#7ab648'), 590, 370, .9) + I(banana('#f6c744', True), 710, 370, .9) + B(145, 490, 'tomatoes', 27) + B(395, 490, 'guavas', 27) + B(650, 490, 'bananas', 27) + B(400, 130, 'press gently, smell, and lift', 32) + B(400, 540, 'one raw and one ripe of each', 26))
def chk(x, w, rows_): return rect(x, 80, w, 360, '#fff', 10) + B(x + w / 2, 125, 'Is this fruit ripe?', 27) + ''.join(B(x + 24, 200 + k * 76, r, 26, INK, 'start') + rect(x + w - 86, 168 + k * 76, 62, 48, '#fff', 6) for k, r in enumerate(rows_))
put('setup.ch2.1', chk(150, 500, ('sign 1: ...............', 'sign 2: ...............', 'sign 3: ...............')) + B(400, 490, 'a score from 0 (raw) to 3 (very ripe) in each box', 26) + B(400, 540, 'ripe if it gets ... points', 28) + I(pencil(), 700, 300, 1.2, -60), '#ecd3a4')
put('setup.ch2.2', chk(20, 340, ('sign 1', 'sign 2')) + chk(440, 340, ('sign 1', 'sign 2', 'sign 3')) + I(guava(), 400, 500, .9) + B(190, 490, 'one card', 28) + B(610, 490, 'another card', 28) + B(400, 50, 'try both on the same guava', 29), '#ecd3a4')
def pile(x, y, s, size=25): return ''.join(rect(x - 95 + k * 5, y - 65 - k * 5, 190, 130, '#fff', 10) for k in range(4)) + ''.join(B(x + 15, y - 10 + k * 30, t, size) for k, t in enumerate(s.split('|')))
SG = (('chlorophyll', '#dcf0d0'), ('carotenoid', '#fde3c0'), ('anthocyanin', '#e8d9f5'), ('betalain', '#fbd5e5'))
signs = lambda y, S: ''.join(I(card(182, 90, n, 24, c), 103 + k * 198, y) for k, (n, c) in enumerate(S))
put('setup.g1.0', pile(400, 220, '26 cards,|fronts up') + signs(430, SG) + B(400, 540, '4 family signs', 29), '#ecd3a4')
put('setup.g1.1', I(rect(-120, -85, 240, 170, '#fff', 12) + el(0, -18, 72, 40, CARO) + el(0, -18, 46, 20, '#4a3016') + B(0, 62, 'papaya', 26), 250, 180) + signs(430, SG) + I(hand(), 620, 190, 1.1, -75) + B(485, 110, 'which family?', 27) + B(485, 146, 'say why', 27), '#ecd3a4')
put('setup.g1.2', pile(150, 220, 'kept|by Asha') + pile(400, 220, 'kept|by Zoya') + pile(650, 220, 'tricky') + I(sheet(260, 180, 0), 400, 440) + B(400, 400, 'points', 27) + B(340, 445, 'Asha', 25) + B(460, 445, 'Zoya', 25) + thin(400, 415, 400, 520, '#8f8f98', 3), '#ecd3a4')
VG = (('bee or|butterfly', '#fdf3d0'), ('bird', '#f9d6cf'), ('moth or|bat', '#d9dbef'), ('wind', '#e4efe4'))
put('setup.g2.0', pile(400, 220, '14 cards,|fronts up') + signs(430, VG) + B(400, 540, '4 visitor signs', 29), '#ecd3a4')
put('setup.g2.1', I(card(330, 180, 'Big yellow pumpkin|flower that opens early|in the morning', 24), 220, 170) + signs(430, VG) + circ(570, 200, 26, '#4aa3df') + dot(562, 200, 4) + dot(578, 200, 4) + I(hand(), 650, 180, 1, -10) + B(590, 100, 'where does your counter go?', 24) + dashed([(570, 240), (570, 350)]) + B(620, 320, '?', 40, '#8f8f98'), '#ecd3a4')
put('setup.g2.2', pile(200, 260, '14 cards,|all played') + I(sheet(320, 340), 560, 290) + B(560, 170, 'points', 29) + B(480, 220, 'Asha', 27) + B(640, 220, 'Zoya', 27) + thin(560, 190, 560, 440, '#8f8f98', 3) + thin(420, 236, 700, 236, '#8f8f98', 3) + I(pencil(), 690, 480, 1.1, -140), '#ecd3a4')
# ---------- spotted ----------
put('spot.5', stars(30) + moon(690, 90) + ''.join(I(leaf('#3a7a34'), x, y, 1.1, r) for x, y, r in ((160, 440, -30), (260, 380, 20), (360, 460, -10), (460, 390, 40), (560, 460, -30), (300, 520, 10), (480, 530, -10))) + ''.join(I(jasmine(), x, y, .9) for x, y in ((180, 350), (300, 310), (410, 370), (530, 330), (380, 480), (600, 410))) + I(moth(), 640, 250, .8) + scent(230, 250, '#cfe6b0') + scent(420, 260, '#cfe6b0') + B(400, 90, 'jasmine after dark', 31, '#fff'), NIGHT)
b = rect(60, 210, 680, 250, '#b0834c', 10) + circ(190, 510, 46, '#dfe4ea') + circ(610, 510, 46, '#dfe4ea')
for k, (f, n) in enumerate(((leaf(), 'palak'), (carrot(), 'carrot'), (brinjal(), 'brinjal'), (beet(), 'beetroot'))): b += rect(80 + k * 164, 230, 150, 210, '#fff6e0', 8) + I(f, 155 + k * 164, 320, .85) + B(155 + k * 164, 425, n, 26)
put('spot.6', b + B(400, 120, 'one from each family', 31), '#dff1fa')

def mol(x, y, s=1):  # two kinds of ball, joined by sticks
    A = ((0, 0), (95, -50), (95, 60), (-95, -50), (-95, 60)); Z = ((0, -95), (175, -95), (175, 100), (-175, -95), (-175, 100), (0, 100))
    st = ''.join(thin(*A[i], *q, INK, 12) for i, q in ((0, A[1]), (0, A[2]), (0, A[3]), (0, A[4]), (0, Z[0]), (0, Z[5]), (1, Z[1]), (2, Z[2]), (3, Z[3]), (4, Z[4])))
    return I(st + ''.join(circ(*p, 32, '#3f8fd6') for p in A) + ''.join(circ(*p, 21, '#f6c744') for p in Z), x, y, s)
b = path('M40,300 C90,190 190,190 250,300 C190,410 90,410 40,300Z', CHL) + thin(20, 300, 232, 300, '#2f6f28', 5) + circ(165, 262, 12, '#fff') + thin(172, 252, 420, 130) + thin(172, 272, 420, 455) + circ(530, 292, 218, '#fffdf4') + mol(530, 292, .92)
put('term.37', b + B(400, 48, 'One pigment molecule', 31) + B(145, 440, 'leaf', 28) + B(145, 474, 'billions of them', 25) + B(530, 560, 'two kinds of atoms, joined together', 27))
put('term.8', B(400, 56, 'A plant cell, cut open', 31) + rect(110, 100, 580, 380, '#8fc46a', 34) + rect(130, 120, 540, 340, '#e3f3d0', 26) + rect(172, 158, 456, 264, ANTH, 60) + B(400, 285, 'vacuole', 38, '#fff').replace('stroke-width:0', 'stroke-width:0;stroke:none') + B(400, 325, 'a big bag of purple sap', 26, '#fff') + B(400, 540, 'The rest of the cell is a thin layer round it.', 27))
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out))

"""Code-drawn pictures for Healthy food L2 (sci.food.healthy-food.L2).
python3 app/build/drawings_py/rw_healthy_food_l2.py <out dir>   writes <key>.svg files."""
import math, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import rect, path, dashed
from l5_two_strands import big

out = {}
RED, YEL, GRN, PINK = '#e8593b', '#f6c744', '#6fae45', '#f29bb5'
LRED, LYEL, LGRN, LPINK = '#f9cfc4', '#fdeeb4', '#d3ebc0', '#fbdbe5'
STEEL, SKIN, WOOD, CREAM, WHITE = '#c9ced8', '#a9714b', '#e2bd85', '#fff6e0', '#fffdf7'
SPIT = '#cfe6ef'


def put(key, body, bg=CREAM): out[key] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def n(body, x, y, s=1, rot=0): return g(body, x, y, s, rot)
def table(y=430): return f'<rect x="-10" y="{y}" width="820" height="{620 - y}" fill="{WOOD}"/>' + line([(-10, y), (810, y)], 4)
def arr(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 16 * math.cos(a), y2 - 16 * math.sin(a)
    t = [(x2, y2)] + [(bx + k * 12 * math.sin(a), by - k * 12 * math.cos(a)) for k in (1, -1)]
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx}" y2="{by}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in t)}" fill="{col}"/>')
def label(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)


# ---- foods, each drawn around 0,0 and about 120 wide
def katori(f, top=''):
    return path('M-62,-18 Q-54,44 -28,46 L28,46 Q54,44 62,-18 Z', STEEL) + el(0, -18, 62, 17, '#e6e9ef') + el(0, -17, 52, 12, f) + top
def rice(): return path('M-64,34 Q-50,-36 0,-38 Q50,-36 64,34 Z', WHITE) + ''.join(el(x, y, 9, 3.6, '#fff', r).replace('class="o"', f'stroke="{INK}" stroke-width="1.6"') for x, y, r in ((-34, 12, 20), (-14, -12, -30), (10, 8, 15), (30, 18, -25), (16, -22, 30), (-8, 22, 0), (-42, 26, -20), (42, 2, 40)))
def chapati(): return el(0, 0, 66, 30, '#ecc98d') + ''.join(el(x, y, 9, 4, '#b98443').replace('class="o"', '') for x, y in ((-30, -6), (4, 10), (28, -8), (-4, -14), (38, 8)))
def potato(): return path('M-54,4 Q-50,-36 -6,-34 Q50,-36 54,2 Q50,38 4,34 Q-46,38 -54,4Z', '#c89a5b') + ''.join(dot(x, y, 3.5, '#7d5a2c') for x, y in ((-26, -8), (4, 12), (26, -12), (-8, -20), (30, 12)))
def egg(): return path('M0,-46 C30,-46 40,8 36,18 C30,44 -30,44 -36,18 C-40,8 -30,-46 0,-46Z', '#fdf3e4')
def milk(f='#fffefa'): return path('M-34,-52 L34,-52 L27,50 L-27,50 Z', '#e6eef4') + path('M-31,-32 L31,-32 L26,47 L-26,47 Z', f)
def dal(): return katori('#eab23c')
def curd(): return katori(WHITE)
def fish(): return path('M-62,0 Q-20,-38 34,-4 L62,-24 L58,0 L62,26 L34,6 Q-20,38 -62,0Z', '#8fb0c4') + dot(-40, -5, 4.5) + path('M-26,-14 Q-18,0 -26,14', w=3) + path('M-4,-10 Q4,0 -4,10', w=2.5) + path('M12,-8 Q19,0 12,8', w=2.5)
def nuts():
    o = lambda x, y, r: n(path('M-26,0 C-26,-17 -8,-17 0,-9 C8,-17 26,-17 26,0 C26,17 8,17 0,9 C-8,17 -26,17 -26,0Z', '#d9a866') + line([(-16, -5), (-10, 5)], 2) + line([(10, -5), (16, 5)], 2), x, y, 1, r)
    return o(-28, 8, -15) + o(28, 10, 20) + o(2, -16, 5)
def lf(x, y, r, s=1): return n(path('M0,40 C-34,26 -28,-20 0,-46 C28,-20 34,26 0,40Z', '#4f9a3f') + line([(0, 62), (0, -30)], 3) + line([(0, 8), (-13, -4)], 2) + line([(0, 8), (13, -4)], 2), x, y, s, r)
def spinach(): return lf(-28, 2, -28, .85) + lf(28, 2, 28, .85) + lf(0, -4, 0)
def carrot(): return path('M-50,-16 Q-58,0 -50,16 Q10,20 62,0 Q10,-20 -50,-16Z', '#f08a2c') + line([(-20, -12), (-20, 0)], 2.5) + line([(8, 12), (8, 2)], 2.5) + ''.join(path(f'M-52,0 Q-70,{a} -88,{a * 1.6}', col='#4f9a3f', w=7) for a in (-16, 0, 16))
def guava(): return circ(0, 0, 38, '#b7d36a') + path('M-10,-37 L-6,-48 L0,-40 L6,-48 L10,-37', '#6b7a35', w=3)
def amla(): return circ(0, 0, 26, '#cfe08a') + path('M0,-26 Q-10,0 0,26', w=2) + path('M0,-26 Q12,0 0,26', w=2)
def tomato(): return el(0, 0, 40, 35, '#e04a32') + poly([(0, -38), (6, -28), (20, -30), (9, -20), (0, -16), (-9, -20), (-20, -30), (-6, -28)], '#4f9a3f').replace('class="o"', f'stroke="{INK}" stroke-width="2.5"')
def papaya(): return path('M-60,-14 Q0,52 60,-14 Q0,10 -60,-14Z', '#f39a3e') + path('M-60,-14 Q0,52 60,-14', col='#5f9a3f', w=7) + ''.join(dot(x, y, 4) for x, y in ((-18, 1), (-4, 5), (10, 4), (24, -1)))
def banana(): return path('M-56,-22 Q-34,36 36,20 Q54,14 58,0 Q16,10 -12,-4 Q-34,-14 -44,-34 Z', '#f7d44a') + poly([(-56, -22), (-44, -34), (-50, -42), (-62, -32)], '#8a6a2f')
def lemon(): return circ(0, 0, 34, '#f4dc4c') + circ(0, 0, 25, '#fbf0a0') + ''.join(line([(0, 0), (23 * math.cos(a), 23 * math.sin(a))], 2) for a in [k * math.pi / 3 for k in range(6)])
def wholelemon(): return path('M-46,0 Q-30,-32 4,-30 Q34,-28 46,0 Q34,28 4,30 Q-30,32 -46,0Z', '#f4dc4c')
def idli(): return el(0, 10, 50, 20, '#f1ede2') + path('M-50,8 Q-36,-20 0,-20 Q36,-20 50,8 Q0,30 -50,8Z', WHITE)
def peas(): return ''.join(circ(x, y, 12, '#7cc04f') for x, y in ((-24, 10), (0, 12), (24, 10), (-12, -8), (12, -8)))
def onion(): return path('M0,-44 Q6,-28 28,-20 Q52,0 30,26 Q0,40 -30,26 Q-52,0 -28,-20 Q-6,-28 0,-44Z', '#c46a8c') + path('M0,-26 Q-22,0 -6,32', w=2.5) + path('M0,-26 Q22,0 6,32', w=2.5)
def coriander(): return ''.join(path(f'M0,44 Q{x / 2},10 {x},{y}', col='#4f9a3f', w=4) + ''.join(circ(x + a, y + b, 9, '#6fb84e') for a, b in ((-9, 0), (9, 0), (0, -10))) for x, y in ((-34, -8), (0, -26), (34, -8)))
def laddu(): return circ(0, 0, 32, '#f0a830') + ''.join(dot(x, y, 4, '#c97a1c') for x, y in ((-12, -10), (10, -14), (0, 6), (-16, 12), (16, 10)))
def jalebi(): return ''.join(path(f'M0,0 m-{r},0 a{r},{r * .7} 0 1 0 {2 * r},0 a{r},{r * .7} 0 1 0 -{2 * r},0', col=c, w=w) for r in (38, 20) for c, w in ((INK, 15), ('#f08a1c', 9))) + line([(20, 0), (38, 0)], 9, 'stroke="#f08a1c"')
def rasgulla(): return circ(-22, 8, 21, WHITE) + circ(22, 8, 21, WHITE) + circ(0, -14, 21, WHITE)
def chips(): return ''.join(el(x, y, 24, 13, '#f3cf5c', r) for x, y, r in ((-24, 8, 20), (20, 10, -20), (0, -10, 5)))
def chippack(): return path('M-34,-50 L34,-50 L30,50 L-30,50 Z', '#d8432f') + line([(-34, -40), (34, -40)], 3) + line([(-30, 40), (30, 40)], 3) + el(0, 2, 20, 13, '#f3cf5c', -15)
def fizzy(): return milk('#8a4b22') + ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>' for x, y in ((-12, -10), (8, 4), (-4, 24), (12, -22)))
def veg(): return katori('#5fa845', ''.join(circ(x, y, 7, c) for x, y, c in ((-26, -18, '#f08a2c'), (-6, -14, '#8cc95a'), (16, -20, '#f08a2c'), (32, -15, '#8cc95a'))))
def payasam(): return katori('#f3dca4')
def ragi(): return circ(0, 0, 42, '#7a5140') + path('M-22,-20 Q-8,-32 8,-30', col='#a57a66', w=5)


# ---- other things
def thali(rx=250, ry=None): ry = ry or rx; return el(0, 0, rx, ry, STEEL) + el(0, 0, rx - 22, ry - 22 * ry / rx, '#eef0f4')
def spoon(f=None, rot=0, L=110):  # bowl of the spoon at 0,0, handle to the right
    return n(rect(20, -5, L, 10, STEEL, 5) + el(0, 0, 30, 17, '#e6e9ef') + (el(0, 0, 23, 11, f) if f else ''), 0, 0, 1, rot)
def sheet(w, h, f, s='', col=INK, size=34): return rect(-w / 2, -h / 2, w, h, f, 6) + (big(0, -h / 2 + 48, s, size, col) if s else '')
def qm(x, y, size=80, col=RED): return big(x, y, '?', size, col)
def crayon(f): return rect(-50, -11, 84, 22, f, 3) + poly([(34, -11), (34, 11), (56, 0)], f)
def hand(x, y, x0, y0, sleeve='#3f7fb5', s=1):  # an arm from x0,y0 (at the frame's edge) to a closed hand at x,y
    mx, my = x0 + (x - x0) * .45, y0 + (y - y0) * .45
    def tube(a, b, c, d, w, f): return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{INK}" stroke-width="{w + 8}" stroke-linecap="round"/><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{f}" stroke-width="{w}" stroke-linecap="round"/>'
    ang = math.degrees(math.atan2(y - y0, x - x0))
    return tube(mx, my, x, y, 34 * s, SKIN) + tube(x0, y0, mx, my, 48 * s, sleeve) + n(el(8, 0, 30, 25, SKIN) + ''.join(line([(20, k), (36, k)], 3) for k in (-9, 2, 12)), x, y, s, ang)
def child(shirt='#f0a030', hair='short', s=1, eyes=True):  # head and shoulders, standing on y=0
    b = path('M-78,0 Q-78,-74 -28,-82 L28,-82 Q78,-74 78,0Z', shirt) + rect(-15, -104, 30, 30, SKIN, 8)
    if hair == 'plaits': b += ''.join(path(f'M{k * 46},-150 Q{k * 78},-120 {k * 62},-74', col=INK, w=17) for k in (-1, 1))
    b += el(0, -146, 48, 52, SKIN) + path('M-50,-148 Q-52,-206 0,-206 Q52,-206 50,-148 Q34,-178 0,-178 Q-34,-178 -50,-148Z', '#2a2030')
    return n(b + dot(-17, -142, 5) + dot(17, -142, 5) + path('M-13,-120 Q0,-110 13,-120', w=3.5), 0, 0, s)
def elder(s=1):
    b = path('M-84,0 Q-84,-76 -28,-84 L28,-84 Q84,-76 84,0Z', '#7d5aa6') + path('M-50,-82 Q10,-40 60,0', col='#f6c744', w=12) + rect(-15, -104, 30, 30, SKIN, 8)
    b += circ(44, -196, 20, '#d9d9de') + el(0, -146, 48, 52, SKIN) + path('M-50,-148 Q-52,-206 0,-206 Q52,-206 50,-148 Q34,-178 0,-182 Q-34,-178 -50,-148Z', '#d9d9de')
    return n(b + ''.join(circ(k, -142, 13, 'none') + dot(k, -142, 4) for k in (-18, 18)) + line([(-5, -142), (5, -142)], 3) + path('M-13,-117 Q0,-107 13,-117', w=3.5), 0, 0, s)
def clock(t=10): return circ(0, 0, 62, WHITE) + path('M0,0 L0,-50 A50,50 0 0 1 43.3,25 Z', LYEL, w=2) + ''.join(line([(52 * math.sin(a), -52 * math.cos(a)), (58 * math.sin(a), -58 * math.cos(a))], 3) for a in [k * math.pi / 6 for k in range(12)]) + dot(0, 0, 5)
def beads(pts, r=15, chain=True): return (line(pts, 4) if chain else '') + ''.join(circ(x, y, r, '#f6c744') for x, y in pts)
def outline(s=1):  # a child's body, standing, feet at 0
    return n(path('M-26,-300 Q-70,-296 -76,-250 L-96,-150 Q-98,-132 -82,-130 Q-70,-130 -66,-148 L-50,-220 L-48,-120 L-44,-14 Q-44,0 -28,0 Q-8,0 -8,-14 L0,-110 L8,-14 Q8,0 28,0 Q44,0 44,-14 L48,-120 L50,-220 L66,-148 Q70,-130 82,-130 Q98,-132 96,-150 L76,-250 Q70,-296 26,-300 L18,-312 L-18,-312 Z', '#d9a47c') + el(0, -354, 46, 50, '#d9a47c'), 0, 0, s)
def tooth(extra=''): return path('M-60,-50 Q-62,-92 -24,-84 Q0,-76 24,-84 Q62,-92 60,-50 Q60,0 42,70 Q32,96 20,60 Q10,20 0,20 Q-10,20 -20,60 Q-32,96 -42,70 Q-60,0 -60,-50Z', '#fffef8') + extra
def bact(x, y, r=0): return n(rect(-15, -8, 30, 16, '#9a6fc0', 8).replace('class="o"', f'stroke="{INK}" stroke-width="2.5"') + dot(-5, 0, 2.2) + dot(5, 0, 2.2), x, y, 1, r)
def jobs3(y=70, w=240, h=480, names=('Grow', 'Go', 'Protect')):
    return ''.join(rect(25 + i * 255, y, w, h, c, 14) + big(145 + i * 255, y + 48, nm, 36) for i, (nm, c) in enumerate(zip(names, (LRED, LYEL, LGRN))))
def named(items): return ''.join(n(f, x, y, s) + label(x, y + dy, t, 25) for f, x, y, s, t, dy in items)
def star(f=PINK, r=40): return poly([(round(q * math.sin(k * math.pi / 5), 1), round(-q * math.cos(k * math.pi / 5), 1)) for k in range(10) for q in [r if k % 2 == 0 else r * .45]], f)
def leafplate(): return path('M-330,0 Q-300,-150 0,-150 Q300,-150 340,0 Q300,150 0,150 Q-300,150 -330,0Z', '#63ad4b') + line([(-330, 0), (340, 0)], 3, 'stroke="#3f7f33"') + ''.join(line([(x, 0), (x + 40, k * 130)], 2, 'stroke="#3f7f33"') for x in (-220, -110, 0, 110) for k in (1, -1))
def page(w=300, h=400, lines=6, head=''): return rect(-w / 2, -h / 2, w, h, WHITE, 4) + (big(0, -h / 2 + 46, head, 30) if head else '') + ''.join(line([(-w / 2 + 60, y), (w / 2 - 24, y)], 2.5, 'stroke="#9aa3b5"') for y in [-h / 2 + 100 + k * (h - 130) / max(lines - 1, 1) for k in range(lines)])
def card(nm='', w=120, h=150, f=WHITE, size=26): return rect(-w / 2, -h / 2, w, h, f, 10) + (big(0, 9, nm, size) if nm else '')


# ---- opening
put('hook', n(thali(330, 235), 400, 320) + named([(rice(), 250, 290, 1.5, 'rice', 85), (dal(), 430, 190, 1.2, 'dal', 88), (veg(), 575, 300, 1.2, 'vegetable', 88), (curd(), 420, 400, 1.2, 'curd', 88)]) + label(400, 48, 'Four foods on one plate', 34))
put('summary', table(390) + n(katori(WHITE), 180, 400, 1.6) + n(katori(WHITE), 400, 400, 1.6) + n(katori('#f5edda'), 620, 400, 1.6) + label(180, 525, 'rice paste') + label(400, 525, 'rice paste') + label(620, 525, 'curd') + n(spoon(SPIT), 400, 250, 1.3) + hand(560, 250, 820, 150) + label(330, 215, 'spit', 30) + arr(400, 285, 400, 345) + qm(180, 290) + qm(620, 340, 60))

# ---- cards
pie = lambda d0, d1, f: path(f'M0,0 L{230 * math.sin(math.radians(d0)):.1f},{-230 * math.cos(math.radians(d0)):.1f} A230,230 0 0 1 {230 * math.sin(math.radians(d1)):.1f},{-230 * math.cos(math.radians(d1)):.1f} Z', f)
put('expl.0', n(circ(0, 0, 255, STEEL) + pie(-60, 60, LRED) + pie(60, 180, LYEL) + pie(180, 300, LGRN), 400, 310) + big(400, 130, 'Grow', 36) + n(dal(), 345, 200) + n(milk(), 460, 205) + big(535, 335, 'Go', 36) + n(rice(), 540, 390, .9) + n(chapati(), 480, 465, .9) + big(268, 335, 'Protect', 36) + n(spinach(), 250, 400, .9) + n(carrot(), 335, 470, .8))
put('expl.0.0', jobs3() + named([(dal(), 145, 190, 1, 'dal', 76), (milk(), 145, 335, .95, 'milk', 78), (egg(), 145, 475, .85, 'egg', 62), (rice(), 400, 200, 1, 'rice', 66), (chapati(), 400, 335, 1, 'chapati', 62), (potato(), 400, 470, .9, 'potato', 64), (spinach(), 655, 195, .8, 'spinach', 74), (carrot(), 668, 335, .85, 'carrot', 54), (guava(), 655, 470, .9, 'guava', 66)]))
put('expl.1', table(470) + named([(dal(), 120, 400, 1.3, 'dal', 110), (milk(), 290, 380, 1.4, 'milk', 130), (egg(), 440, 395, 1.3, 'egg', 115), (fish(), 620, 300, 1.7, 'fish', -65), (nuts(), 630, 440, 1.4, 'groundnuts', 75)]) + label(400, 90, 'Foods with a lot of protein', 36))
cols = ['#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#b07cc6', '#f28c28']
def blocks(order, x, y, gap=0, sq=54): return ''.join(rect(x + i * (sq + gap), y, sq, sq, cols[k], 6) for i, k in enumerate(order))
put('expl.1.0', n(dal(), 110, 120, 1.1) + label(430, 75, 'protein in the dal', 29) + blocks([0, 1, 2, 3, 4, 5], 268, 95) + arr(430, 165, 430, 222) + label(455, 204, 'taken apart', 26, a='start') + ''.join(rect(x, y, 54, 54, cols[k], 6) for k, (x, y) in enumerate(((235, 250), (315, 285), (400, 240), (480, 290), (565, 248), (645, 288)))) + arr(430, 365, 430, 422) + label(455, 404, 'joined in a new order', 26, a='start') + blocks([3, 0, 5, 2, 1, 4], 268, 440) + label(430, 540, 'protein of your own', 29) + n(child(s=.75), 110, 550))
def knee(mark): return rect(-85, -190, 170, 380, SKIN, 30) + path('M-50,-30 Q0,-62 50,-30', w=3) + mark
put('expl.1.1', ''.join(n(knee(m), 145 + i * 255, 290) + label(145 + i * 255, 528, t, 27) + (label(145 + i * 255, 562, t2, 25) if t2 else '') for i, (m, t, t2) in enumerate(((el(0, 15, 36, 24, '#d8432f'), 'a scrape', ''), (el(0, 20, 48, 32, '#f2b6a0') + el(0, 14, 34, 21, '#6d3a24'), 'a scab on top,', 'new skin under it'), ('', 'healed', '')))) + arr(245, 290, 298, 290) + arr(500, 290, 553, 290) + label(400, 62, 'The same knee', 34))
put('expl.2', table(480) + named([(spinach(), 130, 220, 1.5, 'spinach', 125), (carrot(), 400, 200, 1.5, 'carrot', 75), (tomato(), 650, 200, 1.5, 'tomato', 95), (guava(), 150, 470, 1.5, 'guava', 95), (amla(), 360, 480, 1.3, '', 0), (amla(), 435, 485, 1.3, 'two amla', 80), (papaya(), 650, 470, 1.5, 'papaya', 95)]))
row = lambda y, foods, t, t2, pic: rect(20, y, 760, 168, WHITE, 14) + foods + arr(470, y + 92, 550, y + 92) + label(300, y + 36, t, 27) + pic + label(675, y + 152, t2, 24)
cut = lambda x, y: n(rect(-70, -34, 140, 68, SKIN, 20) + path('M-34,0 Q-12,-10 8,0', col='#d8432f', w=6) + line([(18, 0), (40, 0)], 3) + ''.join(line([(k, -6), (k, 6)], 2.5) for k in (20, 29, 38)), x, y)
eye = lambda x, y: n(path('M-62,0 Q0,-52 62,0 Q0,52 -62,0Z', '#fff') + circ(0, 0, 24, '#7a4a28') + dot(0, 0, 11), x, y)
blood = lambda x, y: n(path('M0,-44 C24,-10 32,4 32,16 A32,32 0 0 1 -32,16 C-32,4 -24,-10 0,-44Z', '#d8432f'), x, y)
put('expl.2.0', row(20, n(guava(), 100, 120, .9) + n(amla(), 210, 122) + n(lemon(), 320, 118), 'Vitamin C', 'helps a cut close', cut(675, 92)) + row(212, n(carrot(), 125, 312, .85) + n(papaya(), 265, 312, .85) + n(spinach(), 400, 312, .7), 'Vitamin A', 'for your eyes', eye(675, 290)) + row(404, n(spinach(), 125, 502, .75) + n(dal(), 290, 500), 'Iron', 'for your blood', blood(675, 482).replace('scale(1)', 'scale(.95)')))
def plant(): 
    b = path('M0,0 Q10,-150 40,-250 Q70,-310 130,-300', col='#6a9a3a', w=9) + ''.join(path(f'M4,{-20 - k * 50} Q{d * 70},{-110 - k * 50} {d * 120},{-60 - k * 50}', col='#6a9a3a', w=12) for k, d in ((0, -1), (1, 1), (2, -1)))
    return b + ''.join(el(x, y, 15, 8, '#e0b95a', r) for x, y, r in ((62, -272, 110), (82, -282, 100), (102, -276, 95), (122, -270, 90), (142, -262, 85), (74, -298, 30), (98, -310, 10), (124, -312, 20), (148, -296, 50)))
put('expl.3', f'<rect x="-10" y="520" width="400" height="90" fill="#a9794a"/>' + n(plant(), 150, 520) + dashed([(296, 250), (440, 110)]) + dashed([(296, 268), (420, 440)]) + circ(570, 290, 195, WHITE) + beads([(440 + i * 28, 210 + 16 * math.sin(i * .9)) for i in range(10)], 13) + beads([(430 + i * 30, 290 + 16 * math.sin(i + 2)) for i in range(10)], 13) + beads([(446 + i * 27, 370 + 14 * math.sin(i * 1.1 + 1)) for i in range(10)], 13) + label(170, 572, 'rice plant', 28) + label(570, 535, 'inside one grain:', 28) + label(570, 570, 'chains of starch', 28))
ch = [(85 + i * 70, 300 + 22 * math.sin(i * .9)) for i in range(10)]
put('expl.3.0', beads(ch, 28) + label(400, 120, 'the whole chain is starch', 34) + path('M60,190 L60,165 L740,165 L740,190') + arr(85, 450, 85, 342) + label(50, 490, 'one bead = one tiny piece of sugar', 30, a='start') + label(50, 550, 'A real chain is much longer than this.', 26, a='start'))
pairs = lambda y: ''.join(beads([(110 + i * 145 - 0, y), (165 + i * 145, y)], 22) for i in range(5))
put('expl.4', label(400, 75, 'starch: one long chain', 32) + beads([(85 + i * 70, 150) for i in range(10)], 24) + arr(400, 210, 400, 365, RED, 9) + label(430, 285, 'amylase in spit', 30, RED, 'start') + label(430, 322, 'cuts the chain', 30, RED, 'start') + pairs(430) + label(400, 515, 'small pieces of sugar', 32))
def tangle(seed):
    r = random.Random(seed); o = ''
    for k in range(4):
        a = k * 1.57 + .5; x, y = (-85, -20, 70, 10)[k], (-60, -95, 20, 90)[k]; p = []
        for i in range(13): a += r.uniform(-.25, .75); x += 24 * math.cos(a); y += 24 * math.sin(a); q = math.hypot(x, y); (x, y, a) = (x * 115 / q, y * 115 / q, a + 2) if q > 115 else (x, y, a); p.append((round(x, 1), round(y, 1)))
        o += beads(p, 9)
    return o
bits = ''.join(n(beads([(-12, 0), (12, 0)], 9), x, y, 1, r) for x, y, r in ((-90, -50, 20), (-40, -95, 70), (20, -60, -30), (70, -85, 15), (100, -25, 80), (40, -10, 0), (-20, -25, 100), (-75, 10, -40), (-110, 45, 60), (-45, 60, 10), (10, 40, 50), (70, 40, -20), (100, 70, 30), (30, 100, 0), (-30, 110, 75), (-85, 95, -15)))
put('expl.4.0', circ(190, 270, 155, '#eef6fa') + n(tangle(7), 190, 270) + circ(610, 270, 155, '#eef6fa') + n(bits, 610, 270, 1.05) + label(190, 75, 'before', 32) + label(610, 75, 'after ten minutes', 32) + arr(358, 290, 442, 290, RED, 9) + label(400, 215, 'amylase', 25, RED) + label(400, 245, 'cuts', 25, RED) + label(190, 480, 'long tangled chains', 28) + label(190, 518, 'thick paste', 28) + label(610, 480, 'small pieces', 28) + label(610, 518, 'runny paste', 28))
def gutfig():
    b = path('M0,-318 L0,-232', col='#c8543f', w=12) + path('M0,-236 Q34,-236 32,-206 Q26,-180 -4,-188', '#e58b73') + path('M-4,-188 Q-36,-180 -26,-166 L26,-166 Q36,-154 26,-148 L-26,-148 Q-36,-138 -26,-132 L26,-132', col='#c8543f', w=10) + el(0, -330, 15, 7, '#8f2f22')
    return b
put('expl.4.1', n(outline() + gutfig(), 260, 560, 1.28) + line([(285, 138), (440, 110)], 3) + label(450, 105, 'mouth: spit starts', 27, a='start') + label(450, 138, 'cutting the starch', 27, a='start') + line([(304, 293), (440, 245)], 3) + label(450, 252, 'stomach', 27, a='start') + line([(300, 370), (440, 360)], 3) + label(450, 345, 'gut: the rest is cut,', 27, a='start') + label(450, 378, 'and the sugar goes', 27, a='start') + label(450, 411, 'into your blood', 27, a='start') + arr(560, 430, 560, 485, RED, 7) + label(450, 520, 'The blood takes the sugar', 27, a='start') + label(450, 553, 'to every part of you.', 27, a='start'))
put('expl.5', table(400) + n(katori(WHITE), 210, 410, 1.9) + n(katori(WHITE), 590, 410, 1.9) + n(spoon('#9fd3ee', -25), 210, 230, 1.2) + n(spoon(SPIT, -25), 590, 230, 1.2) + hand(325, 176, 420, -40) + hand(705, 176, 830, -20) + arr(210, 262, 210, 340) + arr(590, 262, 590, 340) + label(110, 210, 'water', 32) + label(500, 210, 'spit', 32) + label(210, 560, 'rice paste', 30) + label(590, 560, 'rice paste', 30))
put('expl.5.0', rect(30, 30, 740, 350, WHITE, 14) + label(400, 78, 'The same for both bowls', 32) + n(katori(WHITE), 130, 210, 1.2) + n(katori(WHITE), 670, 210, 1.2) + ''.join(label(400, 132 + k * 52, t, 28) for k, t in enumerate(('paste from one pot', '2 tablespoons of paste', 'stirred ten times', 'half a teaspoon stirred in', 'ten minutes of waiting'))) + rect(30, 400, 740, 175, LRED, 14) + label(400, 446, 'Only one thing is different', 32) + n(spoon('#9fd3ee'), 130, 520) + label(330, 530, 'water', 32) + n(spoon(SPIT), 490, 520) + label(675, 530, 'spit', 32))
put('expl.6', n(leafplate(), 395, 300, 1.08) + named([(rice(), 190, 270, 1.3, 'rice', 82), (dal(), 365, 205, 1.1, 'dal', 80), (spinach(), 525, 192, .9, 'greens', 82), (carrot(), 400, 390, 1, 'carrot', 52), (payasam(), 605, 345, .85, 'payasam', 66)]))
stom = lambda inner: path('M-20,-190 L-20,-120 Q-130,-110 -130,20 Q-120,150 20,140 Q150,120 130,-30 Q110,-130 26,-122 L26,-190', '#f7c9b8') + inner
put('expl.6.0', n(stom(n(chips(), -50, -50, 1.1) + n(chips(), 50, -40, 1.1) + n(chips(), -45, 20, 1.1) + n(chips(), 55, 30, 1.1) + n(chips(), 0, 85, 1.1)), 210, 255) + n(stom(n(rice(), -45, -30, .9) + n(dal(), 60, -25, .85) + n(veg(), -30, 70, .9) + n(laddu(), 62, 75, .75)), 600, 255) + label(210, 440, 'full of chips', 28) + n(dal(), 130, 500, .9) + n(veg(), 280, 500, .9) + label(205, 580, 'no room for these', 26) + label(600, 440, 'rice, dal, vegetables', 28) + label(600, 476, 'and a small laddu', 28) + label(400, 42, 'Two stomachs after food', 32))
put('expl.7', n(milk(), 400, 420, 2.6) + label(400, 590, 'milk', 30) + arr(340, 270, 205, 190, RED, 8) + arr(400, 262, 400, 180, RED, 8) + arr(460, 270, 595, 190, RED, 8) + label(150, 130, 'Grow', 36) + label(150, 168, 'protein', 27) + label(400, 90, 'Go', 36) + label(400, 128, 'fat and sugar', 27) + label(650, 130, 'Protect', 36) + label(650, 168, 'calcium', 27))
tick = lambda x, y, s=1: n(path('M-24,0 L-6,20 L28,-24', col='#3f8f3a', w=11), x, y, s)
rows = [(milk(), 'milk', (1, 1, 1)), (dal(), 'dal', (1, 1, .5)), (nuts(), 'groundnuts', (1, 1, .5)), (rice(), 'rice', (.5, 1, 0))]
put('expl.7.0', rect(20, 20, 760, 560, WHITE, 12) + ''.join(big(x, 72, t, 32) for x, t in ((430, 'Grow'), (560, 'Go'), (695, 'Protect'))) + ''.join(line([(20, 95 + k * 121), (780, 95 + k * 121)], 3) + n(f, 90, 156 + k * 121, .8) + label(165, 166 + k * 121, t, 29, a='start') + ''.join(tick(x, 156 + k * 121, v) for x, v in zip((430, 560, 695), m) if v) for k, (f, t, m) in enumerate(rows)) + line([(350, 20), (350, 580)], 3))
grains = lambda f, rr, k=14: ''.join(el(-40 + (i * 27) % 84, -22 + (i * 17) % 14 - (4 if i % 2 else 0), rr[0], rr[1], f, (i * 47) % 180).replace('class="o"', f'stroke="{INK}" stroke-width="2"') for i in range(k))
bowlof = lambda f, rr, k=14: katori(f) + grains(f, rr, k)
put('expl.8', rect(20, 70, 760, 245, LYEL, 14) + rect(20, 330, 760, 245, LRED, 14) + label(50, 205, 'cereals', 34, a='start') + label(50, 465, 'pulses', 34, a='start') + n(bowlof('#fbf7ea', (11, 4)), 340, 185, 1.4) + n(bowlof('#d9a05a', (10, 5.5)), 610, 185, 1.4) + label(340, 292, 'rice') + label(610, 292, 'wheat') + n(bowlof('#7ba14a', (7, 5), 18), 340, 440, 1.4) + n(bowlof('#a9713c', (9, 8)), 610, 440, 1.4) + label(340, 550, 'whole moong') + label(610, 550, 'chana') + label(400, 48, 'Two food families', 34))
ear = path('M0,230 Q6,60 0,-20', col='#b98a3a', w=8) + ''.join(el(d * 20, 20 - k * 32, 20, 11, '#e0b04c', -58 * d) + line([(d * 30, 6 - k * 32), (d * 62, -42 - k * 32)], 2.5) for k in range(6) for d in (1, -1)) + el(0, -188, 11, 20, '#e0b04c')
pod = path('M-150,0 Q-60,-62 90,-44 Q140,-34 165,-6 Q120,48 0,52 Q-90,50 -150,0Z', '#8fbf57') + path('M-118,0 Q-50,-36 84,-24 Q114,-18 130,-4 Q90,26 0,30 Q-76,28 -118,0Z', '#d6e8b4') + ''.join(circ(-70 + k * 48, 0, 20, '#8fae4e') for k in range(4))
put('expl.8.0', line([(400, 90), (400, 560)], 3) + n(ear, 180, 290) + label(200, 60, 'cereal: wheat', 32) + line([(215, 255), (275, 255)], 3) + label(284, 264, 'grain', 27, a='start') + n(pod, 600, 290, 1.05) + label(600, 60, 'pulse: peas', 32) + line([(575, 295), (575, 400)], 3) + label(575, 432, 'seed', 27) + line([(690, 325), (700, 400)], 3) + label(700, 432, 'pod', 27) + label(200, 565, 'grows on a grass plant', 27) + label(600, 565, 'grows in a pod', 27))
put('expl.9', table(440) + n(path('M-52,-170 L52,-170 L52,-120 Q150,-100 150,20 Q140,130 0,130 Q-140,130 -150,20 Q-150,-100 -52,-120 Z', '#c77746') + el(0, -170, 60, 15, '#8d4b28'), 270, 380, 1.15) + n(path('M-44,-70 L44,-70 L36,66 L-36,66 Z', STEEL) + el(0, -70, 44, 11, '#9fd3ee'), 560, 420, 1.3) + label(270, 572, 'a matka of water', 30) + label(560, 572, 'a tumbler', 30))
put('expl.9.0', n(outline(), 400, 565, 1.3) + n(milk('#9fd3ee'), 95, 130, 1.1) + arr(150, 130, 335, 125, '#2f7fb5', 8) + label(95, 222, 'you drink', 28) + arr(440, 128, 525, 112, '#2f7fb5', 8) + label(538, 108, 'breath', 30, a='start') + label(538, 142, '(water you', 23, a='start') + label(538, 170, 'cannot see)', 23, a='start') + arr(500, 275, 590, 262, '#2f7fb5', 8) + label(605, 272, 'sweat', 30, a='start') + arr(430, 395, 590, 410, '#2f7fb5', 8) + label(605, 420, 'pee', 30, a='start') + path('M400,175 L400,390', col='#d8432f', w=7) + path('M400,230 L318,300 M400,230 L482,300 M400,385 L370,520 M400,385 L430,520', col='#d8432f', w=5) + label(30, 450, 'Water in your blood', 26, a='start') + label(30, 482, 'goes all around you.', 26, a='start') + line([(290, 440), (388, 350)], 3))
sug = ''.join(rect(x, y, 15, 15, WHITE, 2) for x, y in ((-44, -98), (-22, -94), (4, -92), (26, -98), (-10, -110)))
put('expl.11', n(tooth(sug), 300, 330, 2.1) + line([(345, 125), (500, 110)], 3) + label(510, 118, 'sugar', 30, a='start') + n(bact(0, 0), 205, 190, 1.4, 20) + n(bact(0, 0), 405, 200, 1.4, -20) + n(bact(0, 0), 320, 200, 1.4) + line([(440, 205), (500, 220)], 3) + label(510, 228, 'bacteria', 30, a='start') + label(510, 262, '(drawn far too big)', 25, a='start') + label(300, 580, 'a tooth', 30))
acid = ''.join(n(path('M0,-12 C7,-2 9,3 9,6 A9,9 0 0 1 -9,6 C-9,3 -7,-2 0,-12Z', '#c8d845'), x, y) for x, y in ((-46, -62), (48, -58), (4, -56)))
put('expl.11.0', ''.join(n(tooth(m), 140 + i * 260, 270, 1.35) + label(140 + i * 260, 470, a, 27) + label(140 + i * 260, 506, b, 27) for i, (m, a, b) in enumerate(((sug, 'Sugar stays', 'on the tooth.'), (sug + bact(-36, -74) + bact(6, -72) + bact(42, -78) + acid, 'Bacteria eat it', 'and make acid.'), (path('M-16,-86 Q-10,-50 8,-50 Q24,-56 22,-88 Q4,-76 -16,-86Z', '#5b3a24'), 'After many months:', 'a small hole.')))) + arr(238, 290, 290, 290) + arr(498, 290, 550, 290) + label(400, 62, 'What sugar can do to a tooth', 32))

# ---- flashcards and places
put('term.5', table(470) + ''.join(n(bowlof(f, rr, k), x, 380, 1.3) + label(x, 530, t, 29) for f, rr, k, x, t in (('#fbf7ea', (11, 4), 14, 110, 'rice'), ('#d9a05a', (10, 5.5), 14, 305, 'wheat'), ('#8e4a35', (4, 4), 22, 500, 'ragi'), ('#a9a98c', (6, 5), 18, 695, 'bajra'))) + label(400, 150, 'Cereals: grains we eat', 36))
put('term.6', table(470) + ''.join(n(bowlof(f, rr, k), x, 380, 1.3) + label(x, 530, t, 29) for f, rr, k, x, t in (('#7ba14a', (7, 5), 18, 110, 'moong'), ('#e0753f', (7, 5), 18, 305, 'masoor'), ('#a9713c', (9, 8), 14, 500, 'chana'), ('#8c2f2b', (13, 7), 12, 695, 'rajma'))) + label(400, 150, 'Pulses: dried seeds from pods', 36))
heap = lambda f: path('M-44,20 Q-34,-22 0,-24 Q34,-22 44,20Z', f)
put('spot.0', n(leafplate(), 395, 310, 1.12) + n(rice(), 400, 350, 1.9) + ''.join(n(heap(f), x, 232, .9) for f, x in (('#7fb04b', 200), ('#f2e3b0', 300), ('#d98a3a', 400), ('#c9473a', 500), ('#8c5a34', 590))) + n(katori('#c9702c'), 620, 350, .95) + n(payasam(), 215, 360, .8) + label(620, 425, 'sambar', 26) + label(215, 430, 'payasam', 26) + label(400, 450, 'rice', 26) + label(400, 90, 'A meal on a banana leaf', 34))
put('spot.1', table(430) + n(child('#8ab4dc', s=1.05), 130, 440) + n(child('#8ab4dc', 'plaits', 1.05), 345, 440) + ''.join(n(thali(80, 34) + n(rice(), -28, -14, .55) + n(dal(), 32, -12, .5), x, 490, 1.15) for x in (130, 345)) + n(path('M-110,-60 L110,-60 L100,110 L-100,110Z', STEEL) + el(0, -60, 110, 26, '#e6e9ef') + el(0, -58, 92, 18, '#eab23c'), 640, 400) + label(640, 560, 'dal in a big vessel', 28) + label(400, 70, 'The midday meal at school', 34))
put('spot.3', table(470) + ''.join(el(x, 370, 120, 42, STEEL) for x in (140, 400, 660)) + ''.join(n(laddu(), x, y, .95) for x, y in ((75, 350), (130, 355), (185, 352), (102, 302), (158, 302), (130, 255))) + ''.join(n(jalebi(), x, y, .95) for x, y in ((345, 352), (440, 352), (392, 300))) + ''.join(circ(x, y, 27, WHITE) for x, y in ((595, 350), (650, 355), (705, 352), (622, 305), (678, 305))) + label(140, 450, 'laddus', 29) + label(400, 450, 'jalebis', 29) + label(660, 450, 'rasgullas', 29) + label(400, 120, 'Trays in a sweet shop', 36))
put('spot.4', f'<rect x="-10" y="510" width="820" height="100" fill="#d9c7a0"/>' + rect(90, 350, 620, 40, '#a9794a', 4) + line([(710, 368), (785, 330)], 10) + ''.join(circ(x, 450, 60, '#8f8f98') + circ(x, 450, 14, INK) for x in (220, 580)) + ''.join(n(guava(), x, y, .8) for x, y in ((135, 320), (197, 320), (259, 320), (166, 268), (228, 268))) + ''.join(n(path('M-52,0 Q-40,-32 10,-30 Q50,-26 54,2 Q44,32 4,32 Q-40,30 -52,0Z', c), x, y, .85) for x, y, c in ((350, 322, '#f0a03c'), (446, 322, '#d9b23c'), (398, 270, '#f0a03c'))) + ''.join(n(banana(), x, y, .95, r) for x, y, r in ((570, 318, 0), (590, 292, 0), (610, 266, 0), (650, 322, 0))) + label(197, 215, 'guavas', 28) + label(398, 215, 'papayas', 28) + label(600, 215, 'bananas', 28) + label(400, 90, 'A fruit cart', 36))

# ---- activities, games, tests: only the things and the question
threes = lambda y=40, h=230: ''.join(n(sheet(230, h, c, t), 145 + i * 255, y + h / 2) for i, (t, c) in enumerate((('Grow', LRED), ('Go', LYEL), ('Protect', LGRN))))
put('flow.a1', threes(30, 220) + n(thali(330, 130), 400, 440) + n(rice(), 185, 420, .9) + n(dal(), 305, 390, .9) + n(carrot(), 460, 385, .9) + n(egg(), 560, 400, .8) + n(banana(), 300, 500, .9) + n(tomato(), 420, 490, .8) + n(curd(), 545, 500, .8) + qm(700, 330, 80))
laid = [(rect(-70, -22, 140, 62, '#f2ead6', 10) + ''.join(el(-52 + (i * 31) % 106, -8 + (i * 19) % 40, 11, 5, '#fffdf2', (i * 53) % 180).replace('class="o"', f'stroke="{INK}" stroke-width="2"') for i in range(16)), 'dry poha'), (nuts(), 'groundnuts'), (peas(), 'peas'), (onion(), 'onion'), (lemon(), 'half a lemon'), (coriander(), 'coriander')]
put('flow.a2', f'<rect x="0" y="100" width="800" height="500" fill="{WOOD}"/>' + label(400, 62, 'What goes into poha', 36) + ''.join(n(f, 140 + (i % 3) * 260, 220 + (i // 3) * 240, 1.15) + label(140 + (i % 3) * 260, 322 + (i // 3) * 240, t, 28) for i, (f, t) in enumerate(laid)))
spots4 = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a8d68f" stroke="{INK}" stroke-width="4" stroke-dasharray="10 9"/>' for x, y, r in ((-190, 0, 66), (-25, -60, 62), (130, 20, 62)))
put('flow.c1', f'<rect width="800" height="600" fill="{WOOD}"/>' + rect(50, 90, 620, 440, WHITE, 6) + n(leafplate(), 358, 320, .84) + qm(358, 350, 90, '#fff') + ''.join(n(crayon(c), 730, 180 + k * 70, .95) for k, c in enumerate((RED, YEL, GRN, PINK))) + label(358, 145, 'My festival plate', 34) + label(400, 60, 'What will go on it?', 34))
three = lambda y, names=True, s=1.6: n(katori(WHITE), 150, y, s) + n(katori(WHITE), 400, y, s) + n(katori('#f5edda'), 650, y, s)
put('flow.e1', table(370) + three(400) + ''.join(label(x, 515, a, 27) + label(x, 550, b, 27) for x, a, b in ((150, 'rice paste', '+ water'), (400, 'rice paste', '+ spit'), (650, 'curd', '+ spit'))) + label(400, 110, 'Which ones will go runny?', 38) + ''.join(qm(x, 300, 80) for x in (150, 400, 650)))
four = lambda s=1: n(sheet(210, 190, LRED, 'Grow'), 130, 125) + n(sheet(210, 190, LYEL, 'Go'), 360, 125) + n(sheet(210, 190, LGRN, 'Protect'), 130, 335) + n(sheet(150, 140, LPINK, 'Treat', size=32), 330, 310)
deck = lambda x, y, nm='Dal', s=1: n(''.join(n(card(), 10 - k * 3, 10 - k * 3) for k in range(4)) + card(nm, size=32), x, y, s)
put('flow.g1', four() + deck(620, 200, 'Jalebi', 1.5) + label(620, 380, '20 food cards', 30) + label(400, 520, 'Which sheet does each food go on?', 36))
def mythali(fill=None):
    b = thali(250)
    for x, y, t, c in ((-105, -75, 'Grow', LRED), (105, -75, 'Go', LYEL), (-25, 110, 'Protect', LGRN)): b += circ(x, y, 84, c) + big(x, y - 46 if fill else y + 10, t, 27) + (n(card(fill, 76, 66, size=40), x, y + 18) if fill else '')
    return b + n(star(r=42), 135, 65) + big(135, 132, 'Treat', 26)
put('flow.g2', n(mythali(), 290, 310, 1.08) + deck(680, 250, 'Dosa', 1.2) + label(680, 395, '24 cards', 28) + label(680, 430, 'in a pile', 28))
pages7 = lambda y, s=1, first=0: ''.join(n(rect(-46, -65, 92, 130, WHITE, 4) + big(0, -22, str(k + 1), 32) + (''.join(line([(-30, 2 + j * 18), (30, 2 + j * 18)], 4, 'stroke="#9aa3b5"') for j in range(3)) if k < first else ''), 70 + k * 110, y, s) for k in range(7))
put('flow.p1', label(400, 90, 'A page for every day of the week', 34) + pages7(220, 1.1) + ''.join(n(crayon(c), 120 + k * 185, 410, 1.2) + label(120 + k * 185, 470, t, 30) for k, (c, t) in enumerate(((RED, 'grow'), (YEL, 'go'), (GRN, 'protect'), (PINK, 'treat')))) + label(400, 550, 'What does your week look like?', 32))

put('setup.a1.0', f'<rect width="800" height="600" fill="{WOOD}"/>' + ''.join(n(sheet(230, 330, WHITE, t, c, 46), 145 + i * 255, 250) for i, (t, c) in enumerate((('Grow', '#cf4327'), ('Go', '#c98f00'), ('Protect', '#3f8f3a')))) + ''.join(n(crayon(c), 145 + i * 255, 500, 1.2) for i, c in enumerate((RED, YEL, GRN))))
put('setup.a1.1', f'<rect width="800" height="600" fill="{WOOD}"/>' + n(threes(330, 240), 0, 0) + hand(465, 190, 830, 40) + n(curd(), 400, 180, 1.4) + label(290, 120, 'curd', 30) + qm(400, 318, 70) + ''.join(arr(*p) for p in ((340, 265, 200, 318), (470, 265, 600, 318))))
put('setup.a1.2', f'<rect width="800" height="600" fill="{WOOD}"/>' + n(sheet(320, 400, LRED, 'Grow', size=40), 220, 300) + n(sheet(320, 400, LYEL, 'Go', size=40), 580, 300) + f'<circle cx="400" cy="330" r="100" fill="{WHITE}" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>' + big(400, 322, 'a food with', 27) + big(400, 356, 'two jobs?', 27))
sieve = path('M-130,-20 Q-110,90 0,92 Q110,90 130,-20 Z', STEEL) + ''.join(dot(x, y, 4) for x, y in ((-80, 30), (-45, 30), (-10, 30), (25, 30), (60, 30), (-60, 55), (-25, 58), (10, 58), (45, 55))) + el(0, -20, 130, 30, '#e6e9ef') + ''.join(el(-85 + (i * 37) % 170, -28 + (i * 11) % 18, 15, 6, WHITE, (i * 41) % 60 - 30).replace('class="o"', f'stroke="{INK}" stroke-width="2"') for i in range(16))
put('setup.a2.0', rect(330, -10, 90, 70, STEEL, 6) + rect(300, 60, 60, 60, STEEL, 6) + ''.join(line([(x, 124), (x, 262)], 6, 'stroke="#4aa3df"') for x in (314, 330, 346)) + rect(440, 275, 130, 20, STEEL, 8) + n(sieve, 330, 300, 1.05) + hand(570, 285, 830, 400) + ''.join(line([(x, 405), (x, 470)], 5, 'stroke="#4aa3df"') for x in (290, 330, 370)) + label(330, 530, 'Rinse for about 10 seconds', 30) + label(330, 570, 'and leave it for 5 minutes.', 30) + label(140, 290, 'poha', 28))
pan = path('M-150,0 Q-140,60 -90,62 L90,62 Q140,60 150,0 Z', '#4a4a55') + el(0, 0, 150, 30, '#6a6a76') + el(0, 2, 128, 21, '#e9c04a')
put('setup.a2.1', label(400, 46, 'What goes in, one after the other', 31) + ''.join(n(f, 75 + k * 130, 125, s) + label(75 + k * 130, 200, t, 23) + label(75 + k * 130, 228, t2, 23) + (label(75 + k * 130, 262, str(k + 1), 30, RED)) for k, (f, s, t, t2) in enumerate(((n(path('M-22,-40 L-22,40 L22,40 L22,-40 L10,-52 L-10,-52Z', '#f2d35a'), 0, 0), .9, 'oil', ''), (nuts(), .8, 'ground-', 'nuts'), (''.join(dot(x, y, 6, '#3a2a22') for x, y in ((-20, 0), (-4, -8), (12, 2), (-10, 14), (6, 16))) + n(lf(0, 0, 40, .55), 32, -12), 1, 'mustard,', 'curry leaves'), (onion(), .8, 'onion', ''), (peas(), .85, 'peas,', 'turmeric'), (laid[0][0], .75, 'poha, salt', '')))) + rect(170, 490, 300, 60, '#555a68', 6) + ''.join(path(f'M{x},488 q-10,-16 0,-30 q10,14 0,30', '#f28c28', w=2) for x in (250, 320, 390)) + n(pan, 320, 400) + line([(470, 405), (590, 385)], 14) + line([(330, 385), (560, 320)], 9, 'stroke="#a9794a"') + hand(560, 320, 830, 430, '#4f8f5f') + label(600, 575, 'a grown-up cooks', 28) + label(85, 420, 'hot!', 32, RED))
pohaplate = lambda s=1: n(el(0, 0, 230, 90, STEEL) + el(0, -4, 200, 72, '#eef0f4') + path('M-160,8 Q-130,-76 0,-80 Q130,-76 160,8 Q0,62 -160,8Z', '#f2cf52') + ''.join(el(-120 + (i * 53) % 240, -36 + (i * 23) % 52, 15, 6, '#fbe489', (i * 47) % 70 - 35).replace('class="o"', f'stroke="{INK}" stroke-width="1.6"') for i in range(22)) + ''.join(circ(x, y, 9, '#7cc04f') for x, y in ((-90, -14), (-40, 12), (10, -40), (60, 4), (100, -16), (-20, -52))) + ''.join(el(x, y, 13, 8, '#c98a4e', r) for x, y, r in ((-60, -36, 20), (-10, -8, -20), (44, -36, 30), (90, 14, 0), (-110, 12, 10))), 0, 0, s)
put('setup.a2.2', table(380) + n(pohaplate(), 330, 440, 1.15) + hand(400, 130, 830, 60, '#e07a9a') + n(path('M-48,-6 Q0,-58 48,-6 Z', '#f4dc4c') + el(0, -4, 48, 12, '#fbf0a0'), 335, 170, 1.15) + ''.join(n(path('M0,-14 C8,-2 11,4 11,8 A11,11 0 0 1 -11,8 C-11,4 -8,-2 0,-14Z', '#f6e98a'), x, y) for x, y in ((335, 210), (335, 250), (335, 290))) + n(coriander(), 690, 430, 1.2) + label(690, 525, 'coriander', 28) + label(200, 150, 'half a lemon', 28))
put('setup.a2.3', n(pohaplate(), 400, 420, 1.35) + ''.join(label(x, 105, t, 36) + qm(x, 200, 80) for x, t in ((150, 'Go?'), (400, 'Grow?'), (650, 'Protect?'))) + ''.join(arr(*p) for p in ((180, 225, 270, 310), (400, 225, 400, 300), (620, 225, 530, 310))))
tumb = lambda t, f='#d9ecf3': path('M-62,-95 L62,-95 L48,95 L-48,95 Z', STEEL) + el(0, -95, 62, 15, '#eef6fa') + el(0, -93, 52, 10, f) + (big(0, 25, t, 56) if t else '')
put('setup.a3.0', table(440) + n(tumb('A'), 210, 360) + n(tumb('B'), 560, 360) + n(lemon(), 210, 90, 1.2) + n(lemon(), 560, 90, 1.2) + label(320, 100, 'half', 28) + label(670, 100, 'half', 28) + arr(210, 145, 210, 235) + arr(560, 145, 560, 235) + n(spoon(WHITE), 180, 520, 1) + ''.join(n(spoon(WHITE, L=52), x, y) for x, y in ((450, 495), (590, 495), (450, 540), (590, 540))) + label(210, 582, '1 spoon of sugar', 27) + label(560, 588, '4 spoons of sugar', 27))
put('setup.a3.1', table(440) + n(child('#7ab648', 'plaits', 1.5), 250, 470) + hand(300, 325, 420, 470, '#7ab648', .8) + n(tumb('A'), 262, 318, .55, -12) + n(tumb('B'), 620, 400, 1) + label(620, 540, 'Try B after A.', 30) + label(590, 130, 'Only a small sip!', 32))
put('setup.a3.2', table(330) + n(el(0, 0, 170, 62, WHITE) + el(0, -2, 130, 44, '#f4f4f0'), 230, 420) + label(230, 520, 'an empty plate', 28) + n(katori(WHITE), 480, 400, 1.1) + label(480, 490, 'sugar', 28) + n(spoon(), 420, 560, .9) + n(fizzy(), 670, 370, 2) + label(670, 510, 'fizzy drink', 28) + label(670, 545, '200 ml', 28) + label(400, 120, 'How many spoons of sugar', 34) + label(400, 165, 'are in one glass?', 34) + qm(670, 240, 70))
put('setup.p1.0', n(page(400, 520, 6, 'Day 1: my plate'), 250, 300) + ''.join(f'<circle cx="82" cy="{y}" r="13" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="5 5"/>' for y in (140 + k * 78 for k in range(6))) + label(620, 100, 'Choose the dot', 30) + ''.join(n(crayon(c), 560, 180 + k * 90, 1.1) + label(635, 190 + k * 90, t, 30, a='start') for k, (c, t) in enumerate(((RED, 'grow'), (YEL, 'go'), (GRN, 'protect'), (PINK, 'treat')))))
put('setup.p1.1', label(400, 110, 'A new page each day', 36) + pages7(280, 1.15, 1) + arr(70, 410, 730, 410, RED, 8) + label(400, 470, 'seven days', 32))
put('setup.p1.2', pages7(130, 1.1, 7) + arr(400, 225, 400, 285, RED, 8) + ''.join(rect(40 + k * 185, 310, 165, 190, WHITE, 10) + n(circ(0, 0, 24, c), 122 + k * 185, 350) + label(122 + k * 185, 410, t, 29) + rect(82 + k * 185, 430, 80, 54, '#fff', 4) for k, (c, t) in enumerate(((RED, 'grow'), (YEL, 'go'), (GRN, 'protect'), (PINK, 'treat')))) + label(400, 560, 'How many dots of each colour?', 32))
bubble = lambda x, y, w, h: rect(x, y, w, h, WHITE, 20)
put('setup.c1.0', table(480) + bubble(40, 60, 400, 90) + poly([(160, 148), (200, 148), (180, 195)], WHITE) + line([(163, 149), (197, 149)], 6, 'stroke="#fffdf7"') + label(240, 116, 'What do we cook for it?', 29) + n(child(s=1.25), 170, 490) + n(elder(1.25), 420, 490) + n(page(210, 290, 5, 'Dishes'), 660, 330) + label(660, 540, 'your list', 28))
put('setup.c1.1', n(leafplate(), 395, 310, 1.1) + n(spots4, 400, 310, 1.15) + ''.join(big(x, y, t, 29) for x, y, t in ((181, 320, 'grow'), (371, 250, 'go'), (550, 343, 'protect'))) + n(star(r=44), 680, 300) + label(680, 372, 'treat', 27) + label(400, 90, 'Choose one food for each place', 34))
put('setup.c1.2', table(490) + n(child('#4aa3df', 'plaits', 1.35), 210, 500) + n(rect(-110, -75, 220, 150, '#f0ead9', 4), 225, 420) + hand(120, 430, 60, 500, '#4aa3df', .75) + hand(330, 430, 385, 500, '#4aa3df', .75) + n(elder(1.2), 620, 500) + bubble(330, 50, 440, 90) + poly([(590, 138), (630, 138), (612, 185)], WHITE) + line([(593, 139), (627, 139)], 6, 'stroke="#fffdf7"') + label(550, 106, 'Why did you choose those?', 28) + label(225, 430, 'my plate', 26))
put('setup.g1.0', four() + deck(600, 200, 'Food', 1.4) + label(600, 350, 'food names up,', 28) + label(600, 384, 'backs hidden', 28) + n(rect(-110, -50, 220, 100, WHITE, 4) + big(0, -8, 'My ticks:', 28), 600, 500) + label(230, 480, 'four sheets on the floor', 28))
put('setup.g1.1', table(400) + n(child('#f0a030', s=1.3), 200, 410) + hand(330, 215, 290, 385, '#f0a030', .8) + n(card('Guava', 150, 180, size=34), 400, 165, 1.05) + ''.join(n(sheet(170, 120, c, t, size=30), 120 + k * 190, 500) for k, (t, c) in enumerate((('Grow', LRED), ('Go', LYEL), ('Protect', LGRN), ('Treat', LPINK)))) + qm(600, 200, 110) + arr(520, 290, 520, 400))
put('setup.g1.2', n(sheet(330, 380, LYEL, 'Go', size=40), 220, 320) + n(card('Front', 130, 160, size=28), 220, 330) + arr(330, 330, 440, 330, RED, 8) + label(385, 300, 'turn', 28, RED) + n(rect(-120, -140, 240, 280, WHITE, 12) + big(0, -90, 'Back', 32) + ''.join(line([(-90, -50 + k * 38), (90 - (k == 3) * 80, -50 + k * 38)], 4, 'stroke="#9aa3b5"') for k in range(4)), 590, 310) + label(590, 500, 'one job or two?', 32) + label(400, 70, 'Read the backs again', 34))
put('setup.g2.0', n(mythali(), 285, 310, 1.05) + ''.join(n(card(t, 130, 130, size=25), 680, 130 + k * 150) for k, t in enumerate(('food', 'food', 'food'))) + label(680, 550, '3 cards to hold', 27))
put('setup.g2.1', table(400) + n(child('#f0a030', s=1.3), 400, 410) + ''.join(n(card('', 76, 110, '#8fb6dd'), 400 + (k - 1.5) * 44, 345 + abs(k - 1.5) * 8, 1, (k - 1.5) * 12) for k in range(4)) + hand(345, 405, 290, 470, '#f0a030', .7) + hand(455, 405, 510, 470, '#f0a030', .7) + deck(110, 450, 'food', .9) + label(110, 560, 'the pile', 28) + n(card('food', size=32), 690, 450, .9) + label(690, 560, 'discard pile', 28) + arr(190, 380, 290, 330) + arr(510, 330, 610, 380) + label(150, 340, 'take 1', 28) + label(660, 340, 'or put 1 away', 27) + label(400, 75, '4 cards: which one helps your thali?', 32))
put('setup.g2.2', n(mythali('?'), 290, 310, 1.08) + label(675, 260, 'Which food', 30) + label(675, 300, 'does which', 30) + label(675, 340, 'job?', 30))
stove = lambda x, y: n(rect(-130, 0, 260, 55, '#555a68', 6) + ''.join(path(f'M{k},-2 q-10,-16 0,-30 q10,14 0,30', '#4aa3df', w=2) for k in (-60, 0, 60)), x, y)
wpan = path('M-120,-40 L-105,40 L105,40 L120,-40 Z', '#8f95a5') + el(0, -40, 120, 24, '#b9bfcc') + el(0, -38, 100, 17, WHITE)
put('setup.e1.0', table(490) + stove(200, 435) + n(wpan, 200, 360) + line([(318, 345), (420, 325)], 14) + line([(200, 325), (250, 185)], 10, 'stroke="#a9794a"') + hand(255, 185, 460, -30, '#4f8f5f') + label(150, 250, 'cook', 32) + label(200, 560, 'low heat, keep stirring', 28) + arr(450, 400, 530, 400, RED, 8) + n(el(0, 0, 120, 38, STEEL) + el(0, -3, 92, 25, WHITE), 660, 440) + label(660, 380, 'let it cool', 32) + label(660, 560, 'on a wide plate', 28))
put('setup.e1.1', table(370) + three(400) + ''.join(label(x, 285, str(k + 1), 56, RED) + label(x, 520, t, 29) + label(x, 556, '2 tablespoons', 25) for k, (x, t) in enumerate(((150, 'rice paste'), (400, 'rice paste'), (650, 'curd')))) + label(400, 110, 'Three bowls', 38))
put('setup.e1.2', table(430) + n(katori(WHITE), 330, 440, 2) + n(spoon(None, -38, 130), 330, 250, 1.3) + path('M296,262 Q292,300 312,312 Q334,318 342,290 Q352,268 356,246 Q324,232 296,262Z', WHITE) + hand(478, 138, 830, 60) + label(130, 250, 'tip the spoon', 29) + big(620, 300, '1, 2, 3 …', 48, RED) + label(620, 350, 'Count until the first', 27) + label(620, 384, 'bit falls off.', 27) + label(330, 580, 'the same for each bowl', 28))
put('setup.e1.3', table(400) + n(wholelemon(), 130, 130, 1.4) + label(130, 220, 'look at the lemon', 27) + n(spoon(SPIT), 400, 140, 1.5) + label(430, 215, 'half a spoon of spit', 27) + label(430, 245, '(fill it twice)', 25) + n(spoon('#9fd3ee'), 660, 140, 1) + label(690, 200, 'half a spoon', 25) + label(690, 230, 'of water', 25) + three(430, s=1.35) + ''.join(label(x, 540, a, 30) + label(x, 578, b, 27) for x, a, b in ((150, 'bowl 1', 'gets water'), (400, 'bowl 2', 'gets spit'), (650, 'bowl 3', 'gets spit'))))
put('setup.e1.4', table(390) + three(430, s=1.45) + n(clock(), 400, 190, 1.9) + label(660, 180, '10 minutes', 36) + label(660, 222, 'no stirring', 30) + ''.join(label(x, 560, str(k + 1), 40, RED) for k, x in enumerate((150, 400, 650))))
cells = [('1 paste + water', '8'), ('2 paste + spit', '8'), ('3 curd + spit', '6')]
put('setup.e1.5', rect(20, 90, 760, 420, WHITE, 8) + line([(20, 210), (780, 210)], 4) + line([(20, 310), (780, 310)], 3) + line([(20, 410), (780, 410)], 3) + line([(310, 90), (310, 510)], 3) + line([(540, 90), (540, 510)], 3) + big(165, 160, 'Bowl', 30) + big(425, 142, 'Count at', 27) + big(425, 176, 'the start', 27) + big(660, 142, 'Count after', 27) + big(660, 176, '10 minutes', 27) + ''.join(big(40, 270 + k * 100, a, 27, a='start') + big(425, 272 + k * 100, b, 36) + qm(660, 278 + k * 100, 50) for k, (a, b) in enumerate(cells)) + label(400, 55, 'Tip and count, the same way as before', 31) + label(400, 560, '(made-up numbers)', 26))
put('setup.e1.6', table(400) + n(child('#7ab648', 'plaits', 1.3), 400, 410) + n(katori(WHITE), 160, 460, 1.1) + n(katori(WHITE), 400, 460, 1.1) + n(katori('#f5edda'), 640, 460, 1.1) + ''.join(label(x, 560, t, 27) for x, t in ((160, 'paste + water'), (400, 'paste + spit'), (640, 'curd + spit'))) + bubble(470, 40, 310, 90) + poly([(500, 128), (535, 128), (480, 175)], WHITE) + line([(503, 129), (532, 129)], 6, 'stroke="#fffdf7"') + label(625, 96, 'What did spit do?', 30) + n(rect(-55, -28, 110, 56, '#f29bb5', 16), 130, 300) + label(130, 365, 'soap for after', 26))

# ---- worksheets: outlines to colour and label
def plain(s): return re.sub(r'(#4f9a3f|#a57a66)', INK, re.sub(r'fill="(?!none)[^"]*"', 'fill="#ffffff"', s))
six = [(dal(), 'dal'), (rice(), 'rice'), (carrot(), 'carrot'), (egg(), 'egg'), (ragi(), 'ragi mudde'), (guava(), 'guava')]
put('ws.ws-core.0', ''.join(n(plain(f), 140 + (i % 3) * 260 + 22 * (t == 'carrot'), 150 + (i // 3) * 280, 1.25 if t == 'carrot' else 1.55) + label(140 + (i % 3) * 260, 272 + (i // 3) * 280, t, 30) for i, (f, t) in enumerate(six)), '#ffffff')
put('ws.ws-core.6', n(thali(350, 240), 400, 310) + n(idli(), 195, 250, 1.15) + n(idli(), 250, 300, 1.15) + n(katori('#c9702c'), 400, 165, 1.3) + n(banana(), 605, 290, 1.4) + ''.join(rect(x, y, 170, 62, '#fff', 4) + label(x + 85, y - 10, t, 26) for x, y, t in ((135, 385, 'idlis'), (315, 275, 'sambar'), (515, 385, 'banana'))))
put('ws.ws-stretch.2', n(thali(370, 285), 400, 300) + ''.join(circ(x, y, r, '#fff') + label(x, y + r + 30, t, 28) for x, y, r, t in ((270, 165, 88, 'grow'), (530, 165, 88, 'go'), (270, 405, 88, 'protect'), (530, 395, 58, 'treat'))), '#ffffff')

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items():
        p = os.path.join(d, k + '.svg')
        if not os.path.exists(p) or open(p).read() != v: open(p, 'w').write(v)
    print(len(out), 'drawings')

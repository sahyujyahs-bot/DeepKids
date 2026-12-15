"""Code-drawn opening pictures (a neat kit on a table) for the experiment, activity, project and challenge cards of
many Science L5 units, plus a few step pictures.
python3 app/build/drawings_py/l45_h168.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, arrow, INK
from l45_h4 import rect, path, thin, wl, T, drop, sun, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, STEEL, BROWN

WOOD, PAPER, DARK, LEAF, PURPLE = '#e9d3a6', '#fffdf5', '#2a2f45', '#5fae4a', '#9b59b6'
OBJ = {}


def obj(fn):
    OBJ[fn.__name__.rstrip('_')] = fn
    return fn


def rot(body, deg, x=0, y=0): return f'<g transform="rotate({deg} {x} {y})">{body}</g>'
def lines(x, y, w, n, gap=16, col='#b9b4a4'): return ''.join(thin(x, y + i * gap, x + w, y + i * gap, col, 3) for i in range(n))
def at(body, x, y, s=1): return g(body, x, y, s)


# ---------- paper things ----------
@obj
def paper(): return rect(-52, -68, 104, 136, PAPER, 3) + lines(-36, -40, 72, 6)
@obj
def squared():
    b = rect(-60, -66, 120, 132, PAPER, 3)
    for i in range(-48, 60, 16): b += thin(i, -62, i, 62, '#9cc7e8', 2)
    for j in range(-50, 62, 16): b += thin(-56, j, 56, j, '#9cc7e8', 2)
    return b
@obj
def notebook(): return rect(-52, -68, 104, 136, '#6aa6d8', 5) + rect(-34, -46, 68, 36, PAPER, 3) + ''.join(dot(-52, y, 4, PAPER) for y in range(-52, 60, 22))
@obj
def papers(): return at(paper(), 14, 8) + rot(paper(), -8, -14, 0) + lines(-28, -10, 56, 3)
@obj
def strip(): return rect(-66, -14, 132, 28, PAPER, 2) + thin(-50, 0, 50, 0, '#b9b4a4', 3)
@obj
def three_boxes(): return rect(-66, -20, 132, 40, PAPER, 2) + thin(-22, -20, -22, 20, INK, 3) + thin(22, -20, 22, 20, INK, 3)
@obj
def strips(): return at(strip(), 0, -22) + at(strip(), 0, 18)
@obj
def chart(): return rect(-70, -52, 140, 104, PAPER, 3) + thin(-50, 24, 50, 24, RED, 4) + thin(-50, -10, 30, -10, BLUE, 4)
@obj
def table(): return rect(-60, -50, 120, 100, PAPER, 3) + ''.join(thin(-60, y, 60, y, INK, 2) for y in (-17, 17)) + thin(0, -50, 0, 50, INK, 2)
@obj
def cards():
    return ''.join(rot(rect(-30, -42, 60, 84, c, 5), a, 0, 40) for c, a in (('#fff', -24), ('#ffe08a', -8), ('#bfe3f5', 8), ('#f4a6b8', 24))) + T(0, 6, '?', 't')
@obj
def slips(): return rot(rect(-34, -16, 68, 32, '#fff3b0', 2), -10) + at(rot(rect(-34, -16, 68, 32, '#ffd1dc', 2), 8), 10, 34) + at(rot(rect(-34, -16, 68, 32, '#cfe8ff', 2), 4), -6, -36)
@obj
def calendar(): return rect(-52, -60, 104, 120, '#fff', 4) + rect(-52, -60, 104, 26, RED, 4) + ''.join(dot(-36 + c * 24, -4 + r * 24, 5, GREY) for r in range(3) for c in range(4))
@obj
def envelope(): return rect(-52, -34, 104, 68, '#fff', 4) + line([(-52, -34), (0, 6), (52, -34)])
@obj
def dots(): return ''.join(circ(x, y, 9, c) for x, y, c in ((-30, -10, RED), (0, 14, YEL), (28, -8, BLUE), (-4, -32, GREEN)))

# ---------- writing and measuring ----------
@obj
def pencil():
    return rot(rect(-9, -64, 18, 100, YEL, 2) + poly([(-9, 36), (9, 36), (0, 62)], '#f0d2a0') + poly([(-3, 52), (3, 52), (0, 62)], DARK) + rect(-9, -76, 18, 14, PINK, 3), 35)
@obj
def pencils(): return ''.join(rot(rect(-7, -60, 14, 100, c, 2) + poly([(-7, 40), (7, 40), (0, 60)], '#f0d2a0'), a, 0, 60) for c, a in ((RED, -22), (BLUE, 0), (GREEN, 22)))
@obj
def pen(): return rot(rect(-7, -64, 14, 120, DARK, 5) + rect(-7, -64, 14, 28, BLUE, 5) + poly([(-7, 56), (7, 56), (0, 72)], GREY), 35)
@obj
def marker(): return rot(rect(-11, -50, 22, 100, '#4a4f66', 6) + rect(-11, -50, 22, 30, ORG, 6), 35)
@obj
def ruler():
    b = rect(-72, -16, 144, 32, '#f6e08a', 3)
    for i in range(-64, 70, 8): b += thin(i, -16, i, -16 + (14 if i % 16 == 0 else 8), INK, 2)
    return b
@obj
def tape():
    return circ(0, 0, 40, YEL) + circ(0, 0, 16, CREAM) + rect(-6, 36, 80, 14, YEL, 2) + thin(20, 36, 20, 50, INK, 2) + thin(40, 36, 40, 50, INK, 2) + thin(60, 36, 60, 50, INK, 2)
@obj
def masktape(): return circ(0, 0, 40, '#e9d9a8') + circ(0, 0, 16, CREAM)
@obj
def tape_roll(): return circ(0, 0, 40, '#cfe8ff') + circ(0, 0, 16, CREAM) + rect(-6, 36, 40, 12, '#cfe8ff', 2)
@obj
def scissors(): return rot(el(-14, 28, 14, 20, RED, 0) + el(14, 28, 14, 20, RED, 0) + poly([(-6, 14), (-18, -62), (-8, -62), (6, 14)], STEEL) + poly([(6, 14), (18, -62), (8, -62), (-6, 14)], '#b6bcc8'), 0)
@obj
def knife(): return rot(poly([(-8, -64), (8, -64), (8, 6), (-8, 6)], STEEL) + rect(-10, 6, 20, 60, BROWN, 5), 30)
@obj
def calc():
    return rect(-40, -60, 80, 120, '#4a4f66', 8) + rect(-30, -50, 60, 24, '#cfe8c8', 3) + ''.join(rect(-30 + c * 22, -16 + r * 22, 16, 16, '#cfd3dc', 3) for r in range(4) for c in range(3))
@obj
def protractor(): return path('M-62,30 A62,62 0 0 1 62,30 Z', '#e6f3fb') + thin(-62, 30, 62, 30) + ''.join(thin(*[round(v) for v in (62 * math.cos(math.radians(a)) * .8, 30 - 62 * math.sin(math.radians(a)) * .8, 62 * math.cos(math.radians(a)), 30 - 62 * math.sin(math.radians(a)))], INK, 2) for a in range(20, 170, 20))
@obj
def magnifier(): return rot(circ(0, -22, 34, '#dff2fb') + rect(-6, 12, 12, 54, BROWN, 4), 30, 0, 0)
@obj
def compass(): return circ(0, 0, 50, '#fff') + poly([(0, -40), (9, 0), (-9, 0)], RED) + poly([(0, 40), (9, 0), (-9, 0)], BLUE) + dot(0, 0, 4)
@obj
def clock_():
    return circ(0, 0, 50, '#fff') + thin(0, 0, 0, -32, INK, 4) + thin(0, 0, 24, 8, INK, 4) + dot(0, 0, 5) + ''.join(thin(40 * math.sin(a * math.pi / 6), -40 * math.cos(a * math.pi / 6), 46 * math.sin(a * math.pi / 6), -46 * math.cos(a * math.pi / 6), INK, 3) for a in range(12))
@obj
def stopwatch(): return circ(0, 6, 46, '#fff') + rect(-8, -52, 16, 12, GREY, 3) + thin(0, 6, 0, -26, RED, 4) + thin(0, 6, 18, 14, INK, 3) + dot(0, 6, 4)
@obj
def phone(): return rect(-30, -58, 60, 116, DARK, 10) + rect(-24, -46, 48, 84, '#bfe3f5', 3) + dot(0, 48, 4, '#9aa0ab')
@obj
def phones(): return at(rot(phone(), -8), -42, 0, .85) + at(rot(phone(), 8), 42, 0, .85)
@obj
def torch(): return rot(rect(-50, -16, 76, 32, '#4a4f66', 5) + poly([(26, -24), (50, -30), (50, 30), (26, 24)], YEL) + thin(-20, -16, -20, 16, '#9aa0ab', 3), -20)
@obj
def thread(): return circ(0, 0, 30, RED) + circ(0, 0, 12, CREAM) + wl([(24, 12), (50, 30), (70, 26)], RED, 4)
@obj
def string_(): return wl([(-70, 20), (-40, -20), (-10, 20), (20, -20), (50, 20), (70, -10)], '#c79a4b', 5)
@obj
def clip(): return path('M-14,-30 L-14,26 A14,14 0 0 0 14,26 L14,-18 A8,8 0 0 0 -2,-18 L-2,20', 'none', 4, '#8f95a3')
@obj
def band(): return '<ellipse cx="0" cy="0" rx="48" ry="24" fill="none" stroke="#d2691e" stroke-width="9"/>'
@obj
def pins(): return thin(-8, -12, 8, 20, GREY, 4) + circ(-10, -16, 7, RED)

# ---------- kitchen vessels ----------
@obj
def plate(): return circ(0, 0, 62, '#fff') + circ(0, 0, 40, '#f1ede0')
@obj
def steel_plate(): return circ(0, 0, 62, STEEL) + circ(0, 0, 40, '#dfe3ea')
@obj
def katori(): return path('M-56,-14 L56,-14 Q50,44 0,46 Q-50,44 -56,-14Z', STEEL) + thin(-44, -4, 44, -4, '#fff', 3)
@obj
def bowl(): return path('M-64,-18 L64,-18 Q58,50 0,52 Q-58,50 -64,-18Z', '#f4c9a8')
@obj
def bowls(): return at(bowl(), -40, 14, .6) + at(katori(), 40, -6, .65)
@obj
def tumbler(): return path('M-34,-52 L34,-52 L28,52 L-28,52Z', STEEL) + thin(-20, -40, -17, 40, '#fff', 4)
@obj
def tumblers(): return at(tumbler(), -40, 6, .8) + at(tumbler(), 42, 6, .8)
@obj
def glass(): return path('M-30,-52 L30,-52 L24,52 L-24,52Z', '#e3f3fb')
@obj
def glass_water(): return glass() + path('M-27,-8 L27,-8 L24,52 L-24,52Z', '#7cc4ee')
@obj
def glass_low(): return glass() + path('M-26,34 L26,34 L24,52 L-24,52Z', '#7cc4ee')
@obj
def potato_cut(): return el(0, 6, 48, 34, '#c49a5c', -10) + el(-4, 4, 38, 25, '#f6ecc0', -10)
@obj
def glasses(): return at(glass_water(), -30, 6, .85) + at(glass(), 32, 6, .85)
@obj
def cup(): return path('M-34,-44 L34,-44 L26,46 L-26,46Z', '#fff') + thin(-30, -24, 30, -24, RED, 6)
@obj
def cups(): return at(cup(), -34, 6, .85) + at(cup(), 36, 6, .85)
@obj
def cups_clear(): return at(glass_water(), -34, 6, .85) + at(glass_water(), 36, 6, .85)
@obj
def jar(): return rect(-34, -42, 68, 94, '#e3f3fb', 14) + rect(-38, -56, 76, 18, '#c0392b', 5)
@obj
def jars(): return at(jar(), -36, 4, .85) + at(jar(), 38, 4, .85)
@obj
def bottle(): return path('M-14,-62 L14,-62 L14,-38 Q36,-26 36,-4 L36,48 Q36,58 26,58 L-26,58 Q-36,58 -36,48 L-36,-4 Q-36,-26 -14,-38Z', '#dff2fb') + rect(-16, -74, 32, 14, BLUE, 3)
@obj
def bottles(): return at(bottle(), -34, 6, .85) + at(rot(bottle(), 0), 36, 14, .7)
@obj
def box(): return rect(-60, -24, 120, 70, '#d9a05b', 4) + poly([(-60, -24), (-44, -48), (76, -48), (60, -24)], '#e8b977')
@obj
def box_clear(): return rect(-60, -34, 120, 74, '#e3f3fb', 6) + rect(-64, -44, 128, 14, '#cfe8ff', 4)
@obj
def dabba(): return rect(-46, -32, 92, 70, STEEL, 8) + rect(-50, -46, 100, 18, '#b6bcc8', 6) + thin(-30, -20, -30, 30, '#fff', 3)
@obj
def jug(): return path('M-34,-46 L34,-46 L30,50 L-30,50Z', '#e3f3fb') + path('M-31,-6 L31,-6 L30,50 L-30,50Z', '#7cc4ee') + path('M34,-30 Q64,-26 52,10 L32,14', 'none', 6, INK)
@obj
def bucket(): return path('M-52,-40 L52,-40 L40,56 L-40,56Z', '#e8593b') + path('M-52,-40 Q0,-82 52,-40', 'none', 4, INK)
@obj
def tray(): return path('M-72,-30 L72,-30 L60,34 L-60,34Z', STEEL) + thin(-56, -18, 56, -18, '#fff', 3)
@obj
def pan(): return el(-10, 0, 46, 18, '#6b6b78') + rect(30, -7, 40, 14, BROWN, 5)
@obj
def pot():
    return rect(-34, 4, 68, 50, '#c97b4a', 6) + rect(-40, -6, 80, 16, '#d68a58', 5) + thin(0, -6, 0, -40, '#3b7a2c', 5) + el(-20, -38, 22, 11, LEAF, -30) + el(20, -50, 22, 11, LEAF, 30) + el(0, -62, 12, 18, LEAF, 0)
@obj
def pots(): return at(pot(), -34, 10, .75) + at(pot(), 38, 10, .75)
@obj
def trough(): return path('M-80,-6 L80,-6 L66,36 L-66,36Z', '#c9ced8') + path('M-76,-2 L76,-2 L66,10 L-66,10Z', '#e8cf9a')
@obj
def bag(): return rect(-44, -52, 88, 104, '#eaf6fb', 10) + rect(-44, -52, 88, 14, '#bfe3f5', 5)
@obj
def clothbag(): return path('M-44,-30 L44,-30 L52,52 L-52,52Z', '#e8a93b') + path('M-44,-30 L-34,-58 L34,-58 L44,-30', '#f0c06a')
@obj
def spoon(): return rot(el(0, -34, 18, 26, STEEL) + rect(-5, -12, 10, 76, STEEL, 4), 30)
@obj
def strainer(): return rot(circ(0, -22, 34, '#e3f3fb') + rect(-5, 12, 10, 56, STEEL, 4) + thin(-28, -22, 28, -22, GREY, 2) + thin(0, -50, 0, 6, GREY, 2), 30)
@obj
def dropper(): return rot(rect(-8, -48, 16, 66, '#e3f3fb', 6) + circ(0, -56, 12, RED) + poly([(-6, 18), (6, 18), (0, 36)], '#e3f3fb'), 25)
@obj
def spray(): return rect(-22, -20, 44, 66, '#bfe3f5', 8) + rect(-14, -42, 36, 22, '#4a4f66', 5) + thin(22, -34, 40, -34, INK, 4)
@obj
def iodine(): return rect(-24, -36, 48, 70, '#6b3b1e', 8) + rect(-14, -52, 28, 18, BLUE, 4) + rect(-14, -8, 28, 28, PAPER, 3)
@obj
def spirit(): return rect(-24, -36, 48, 70, '#dff2fb', 8) + rect(-14, -52, 28, 18, '#4a4f66', 4)
@obj
def scale(): return rect(-60, 4, 120, 40, '#4a4f66', 8) + rect(-40, -34, 80, 40, '#cfe8c8', 5) + thin(-24, -14, 24, -14, GREY, 4)
@obj
def foil(): return poly([(-60, -30), (50, -42), (66, 28), (-48, 40)], '#dfe3ea') + thin(-30, -20, -10, 24, '#fff', 3) + thin(10, -30, 30, 14, '#fff', 3)
@obj
def wax(): return rot(rect(-9, -50, 18, 96, '#5fae4a', 3) + poly([(-9, 46), (9, 46), (0, 62)], '#2f7a2f'), 35)

# ---------- food, seeds, plants ----------
def scatter(f, pts, rx=11, ry=8):
    return ''.join(el(x, y, rx, ry, f, a) for x, y, a in pts)
P7 = ((-30, -20, 20), (4, -26, -30), (32, -10, 40), (-16, 6, -20), (14, 12, 15), (-40, 24, 40), (34, 30, -25), (-4, 38, 10))
@obj
def rajma(): return scatter('#9c3d2e', P7, 12, 8) + ''.join(dot(x + 3, y, 2, '#fff') for x, y, a in P7)
@obj
def chana(): return scatter('#d8b36a', P7, 10, 9)
@obj
def chana_white(): return scatter('#f3e6c0', P7, 10, 9)
@obj
def moong(): return scatter('#6aa84f', P7, 8, 6)
@obj
def rice(): return scatter('#fffaf0', P7 + ((-24, -40, 0), (24, -40, 30), (0, 0, 70)), 8, 3)
@obj
def seeds_small(): return ''.join(dot(x, y, 4, '#6b4a2f') for x, y, a in P7)
@obj
def grains(): return scatter('#e6c46a', P7, 9, 4)
@obj
def sprouts(): return scatter('#cfe8a8', P7, 9, 5) + ''.join(wl([(x, y), (x + 14, y + 10)], '#fffaf0', 4) for x, y, a in P7[:5])
@obj
def flour(): return path('M-58,30 Q-40,-30 0,-34 Q40,-30 58,30Z', '#f6ecd0')
@obj
def turmeric(): return path('M-58,30 Q-40,-30 0,-34 Q40,-30 58,30Z', '#f2b01e')
@obj
def flour_dust(): return path('M-58,30 Q-40,-30 0,-34 Q40,-30 58,30Z', '#f2d36a')
@obj
def dough(): return el(0, 4, 50, 34, '#efd9a8') + el(-14, -6, 18, 10, '#f7e8c4')
@obj
def clay(): return el(0, 4, 46, 32, '#c0573d') + el(-14, -6, 16, 9, '#d97a5c')
@obj
def sand(): return path('M-62,30 Q-30,-14 0,-18 Q30,-14 62,30Z', '#e6cf93') + ''.join(dot(x, y, 2, '#b99a55') for x, y in ((-20, 12), (10, 4), (28, 18), (-4, 22)))
@obj
def soil(): return path('M-58,30 Q-40,-20 0,-24 Q40,-20 58,30Z', '#7a5230') + ''.join(dot(x, y, 3, '#4e321c') for x, y in ((-20, 12), (10, 2), (28, 18), (-4, 22)))
@obj
def rice_pile(): return path('M-58,30 Q-40,-30 0,-34 Q40,-30 58,30Z', '#fffaf0')
def banana_shape(f): return path('M-56,-26 Q-8,74 58,-34 Q58,0 -4,38 Q-40,40 -56,-26Z', f) + dot(-54, -26, 4, DARK) + dot(57, -33, 4, DARK)
@obj
def banana(): return banana_shape('#f6d43a')
@obj
def bananas_ripe(): return at(banana_shape('#f6d43a'), 0, -22, .8) + at(banana_shape('#c9a03a'), 0, 24, .8) + ''.join(dot(x, y, 3, '#6b4a2f') for x, y in ((-14, 28), (6, 34), (22, 26), (-4, -4)))
@obj
def bananas3(): return at(banana_shape('#8cc63f'), -50, -8, .75) + at(banana_shape('#f6d43a'), 0, 8, .75) + at(banana_shape('#9a6a2f'), 50, -8, .75)
@obj
def orange(): return circ(0, 4, 40, ORG) + el(8, -38, 12, 6, LEAF, -20)
@obj
def tomato(): return circ(0, 6, 40, '#e03a2f') + poly([(-20, -26), (0, -18), (20, -26), (6, -34), (0, -46), (-6, -34)], '#3b7a2c')
@obj
def apple(): return circ(0, 6, 40, '#d6342a') + thin(0, -36, 4, -52, BROWN, 5) + el(14, -48, 12, 6, LEAF, -20)
@obj
def peeled_potato(): return el(0, 6, 44, 32, '#f6ecc0', -10)
@obj
def egg(): return el(0, 4, 32, 42, '#fff6e6')
@obj
def eggshell(): return path('M-34,0 Q-30,-40 0,-44 Q30,-40 34,0 L22,-6 L12,6 L0,-6 L-12,6 L-22,-6Z', '#fff6e6') + path('M-34,0 Q-30,34 0,40 Q30,34 34,0', 'none', 4, INK)
@obj
def carrot(): return rot(poly([(-8, -56), (8, -56), (0, 56)], ORG) + el(0, -62, 8, 16, LEAF, 0) + el(-12, -60, 6, 14, LEAF, -20), 40)
@obj
def bhindi(): return rot(poly([(-10, -58), (10, -58), (4, 52), (-4, 52)], '#5fae4a') + thin(0, -58, 0, 50, '#3b7a2c', 2), 25)
@obj
def chilli(): return rot(path('M-10,-50 Q16,-20 6,50 Q-8,30 -14,-14Z', '#3b9a3b'), 20)
@obj
def chilli_red(): return rot(path('M-10,-50 Q16,-20 6,50 Q-8,30 -14,-14Z', '#c0392b'), 20)
@obj
def capsicum(): return path('M-34,-24 Q-40,50 -14,50 Q0,42 14,50 Q40,50 34,-24 Q0,-36 -34,-24Z', '#4aa84a') + rect(-4, -42, 8, 16, '#2f7a2f', 2)
@obj
def cucumber(): return rot(rect(-22, -56, 44, 112, '#4a9a3a', 22), 30)
@obj
def papaya(): return path('M-56,-10 Q0,60 56,-10Z', ORG) + path('M-56,-10 Q0,-30 56,-10', 'none', 4, INK) + ''.join(dot(x, 6, 4, DARK) for x in (-24, -8, 8, 24))
@obj
def maize(): return rot(el(0, 0, 24, 56, '#f6c744') + ''.join(dot(x, y, 3, '#d9a21c') for x in (-10, 0, 10) for y in (-30, -14, 2, 18, 34)) + path('M-24,10 Q-30,50 0,60 Q30,50 24,10Z', '#7ab648'), 20)
@obj
def sugarcane(): return rot(rect(-9, -64, 18, 128, '#7a4a8a', 4) + thin(-9, -20, 9, -20, INK, 3) + thin(-9, 20, 9, 20, INK, 3), 25)
@obj
def coriander(): return thin(0, 50, 0, -10, '#3b7a2c', 5) + ''.join(el(x, y, 16, 10, LEAF, a) for x, y, a in ((-22, -20, -30), (22, -22, 30), (0, -40, 0), (-26, 8, -20), (26, 6, 20)))
@obj
def mint(): return thin(0, 50, 0, -40, '#3b7a2c', 5) + ''.join(el(x, y, 14, 9, '#4aa84a', a) for x, y, a in ((-18, -30, -30), (18, -30, 30), (-18, -6, -30), (18, -6, 30), (-16, 20, -30), (16, 20, 30)))
@obj
def leaf(): return el(0, 0, 54, 32, LEAF, -25) + rot(thin(-44, 0, 44, 0, '#3b7a2c', 3), -25)
@obj
def leaves(): return at(leaf(), -22, 10, .7) + at(rot(leaf(), 40), 24, -14, .7) + at(rot(leaf(), -80), 20, 30, .7)
@obj
def leaf_white(): return el(0, 0, 54, 32, LEAF, -25) + el(6, -6, 24, 12, '#f1f6e0', -25)
@obj
def leaf_red(): return el(0, 0, 54, 32, '#a8283f', -25) + rot(thin(-44, 0, 44, 0, '#5a1424', 3), -25)
@obj
def leaf_pale(): return el(0, 0, 54, 32, '#e3ecb2', -25) + rot(thin(-44, 0, 44, 0, '#b9c274', 3), -25)
@obj
def leaf_dry(): return el(0, 0, 54, 32, '#b3793c', -25) + rot(thin(-44, 0, 44, 0, '#6b4a2f', 3), -25)
@obj
def leaves_dry(): return at(leaf_dry(), -20, 12, .7) + at(rot(leaf_dry(), 40), 24, -14, .7)
@obj
def leaf_stalk(): return rect(-10, -56, 20, 112, '#eef2d0', 8) + thin(0, -50, 0, 50, '#cfd9a0', 3)
@obj
def twig(): return thin(-60, 40, 50, -30, BROWN, 6) + ''.join(el(x, y, 16, 9, LEAF, a) for x, y, a in ((-30, 0, -40), (-10, -24, 30), (14, -2, -40), (30, -40, 30), (-34, 40, 20)))
@obj
def vine(): return wl([(-50, 50), (-30, 10), (-40, -20), (-10, -40)], '#3b7a2c', 5) + ''.join(el(x, y, 18, 14, LEAF, a) for x, y, a in ((-26, 6, 40), (-52, -22, -30), (-6, -42, 20), (-36, 38, -40)))
@obj
def flower(): return thin(0, 14, 0, 62, '#3b7a2c', 5) + ''.join(el(30 * math.cos(a * math.pi / 3), -14 + 30 * math.sin(a * math.pi / 3), 16, 11, PINK, a * 60) for a in range(6)) + circ(0, -14, 12, YEL)
@obj
def flowers3(): return at(flower(), -48, 0, .6) + at(flower(), 0, 0, .6) + at(flower(), 48, 0, .6)
@obj
def tendril(): return wl([(-60, 50), (-40, 20), (-30, -6)] + [(round(-6 + (4 + t * 3) * math.cos(t * .6 + 3.2)), round(-6 + (4 + t * 3) * math.sin(t * .6 + 3.2))) for t in range(0, 24)], '#3b7a2c', 5)
@obj
def pea_pod(): return rot(el(0, 0, 54, 16, '#6aa84f') + ''.join(dot(x, 0, 6, '#3b7a2c') for x in (-28, -10, 8, 26)), -20)
@obj
def sticks(): return ''.join(rot(rect(-6, -50, 12, 100, '#e0b87a', 5), a) for a in (-20, 0, 20))
@obj
def board(): return rect(-70, -40, 140, 80, '#c8975a', 10) + thin(-50, -10, 40, -10, '#a8773a', 3) + thin(-40, 12, 56, 12, '#a8773a', 3)
@obj
def board_rough(): return rect(-70, -40, 140, 80, '#c8975a', 10) + ''.join(dot(x, y, 2, '#6b4a2f') for x in range(-56, 60, 14) for y in (-20, 0, 20))
@obj
def fungus_chapati(): return circ(0, 0, 52, '#e8c98a') + circ(-14, -8, 12, '#9aa08a') + circ(16, 14, 10, '#7aa8a0')
@obj
def newspaper(): return rect(-60, -50, 120, 100, '#e8e4d8', 3) + lines(-50, -32, 100, 6, 14, '#8a8a8a') + rect(-50, -40, 40, 6, INK, 1)
@obj
def newspaper_ball(): return circ(0, 0, 40, '#e8e4d8') + thin(-28, -10, 24, -20, GREY, 3) + thin(-30, 12, 28, 6, GREY, 3) + thin(-12, 30, 10, -34, GREY, 3)
@obj
def sock_ball(): return circ(0, 0, 36, '#f4a6b8') + wl([(-30, -8), (-10, 6), (14, -8), (32, 8)], '#fff', 4)
@obj
def sock(): return path('M-24,-52 L16,-52 L16,10 Q50,20 46,44 Q40,58 8,52 L-24,34Z', '#e8593b') + rect(-24, -60, 40, 14, '#fff', 3)
@obj
def cloth(): return path('M-62,-34 Q-30,-50 0,-34 Q30,-18 62,-34 L62,34 Q30,50 0,34 Q-30,18 -62,34Z', '#6aa6d8') + thin(-40, -30, -40, 28, '#fff', 3) + thin(40, -30, 40, 28, '#fff', 3)
@obj
def cloth_dark(): return path('M-62,-34 Q-30,-50 0,-34 Q30,-18 62,-34 L62,34 Q30,50 0,34 Q-30,18 -62,34Z', '#34384f')
@obj
def cloth_damp(): return path('M-62,-34 Q-30,-50 0,-34 Q30,-18 62,-34 L62,34 Q30,50 0,34 Q-30,18 -62,34Z', '#bfe3f5') + drop(0, 0, .8)
@obj
def dark_paper(): return rect(-52, -68, 104, 136, '#34384f', 3)
@obj
def dark_card(): return rect(-60, -46, 120, 92, '#34384f', 4)
@obj
def card_stiff(): return rect(-60, -46, 120, 92, '#d9a05b', 4)
@obj
def card_sole(): return rect(-58, -22, 116, 44, '#d9a05b', 6)
@obj
def black_card(): return rect(-52, -68, 104, 136, '#141829', 3)
@obj
def tissue(): return path('M-50,-40 Q-20,-56 10,-40 Q40,-28 50,-44 L46,40 Q16,56 -14,40 Q-40,28 -54,44Z', '#fff') + thin(-20, -30, -20, 30, '#e8e8f0', 2)
@obj
def chair(): return rect(-30, -60, 60, 50, '#8a5a2b', 6) + rect(-34, -12, 68, 14, '#a8773a', 4) + rect(-30, 2, 10, 52, '#6b4a2f', 2) + rect(20, 2, 10, 52, '#6b4a2f', 2)
@obj
def chairs(): return at(chair(), -40, 6, .8) + at(chair(), 44, 6, .8)
@obj
def book(): return rect(-52, -40, 104, 80, '#8e6bbf', 5) + rect(-52, 26, 104, 14, '#fff', 3) + rect(-34, -22, 56, 8, '#ffe08a', 2)
@obj
def books(): return at(book(), 0, 22, .9) + at(rect(-48, -4, 96, 26, '#e8593b', 4), 4, -10, .9)
@obj
def die(): return rect(-30, -30, 60, 60, '#fff', 10) + ''.join(dot(x, y, 5) for x, y in ((-16, -16), (16, -16), (0, 0), (-16, 16), (16, 16)))
@obj
def two_dice(): return at(die(), -34, 4, .8) + at(rot(die(), 14), 36, -4, .8)
@obj
def coin(): return circ(0, 0, 30, '#e8c35a') + circ(0, 0, 21, 'none').replace('class="o"', 'class="o" style="stroke-width:2"')
@obj
def coins2(): return at(coin(), -22, 10, 1.1) + at(coin(), 30, -8, .8)
@obj
def marble(): return circ(0, 0, 26, '#4aa3df') + el(-8, -8, 7, 4, '#dff2fb', -30)
@obj
def ball_pale(): return circ(0, 0, 40, '#f4efe0')
def balloon_shape(f): return el(0, -10, 36, 44, f) + poly([(-6, 32), (6, 32), (0, 42)], f)
@obj
def balloons3(): return at(balloon_shape(RED), -52, 14, .45) + at(balloon_shape(BLUE), -4, 6, .7) + at(balloon_shape(YEL), 50, -2, 1)
@obj
def balloon(): return balloon_shape(RED) + wl([(0, 42), (4, 56), (-4, 66)], INK, 3)
@obj
def dominoes(): return ''.join(at(rect(-4, -26, 8, 52, '#fff', 2) + thin(-4, 0, 4, 0, INK, 2), -66 + i * 12, 0) for i in range(12))
@obj
def comb(): return rect(-52, -12, 104, 20, '#e8593b', 4) + ''.join(thin(-48 + i * 8, 8, -48 + i * 8, 28, '#e8593b', 4) for i in range(13))
@obj
def bits(): return ''.join(rot(rect(x - 5, y - 4, 10, 8, '#fff', 1), a, x, y) for x, y, a in ((-20, 0, 20), (6, -10, -10), (24, 8, 30), (-6, 14, 5)))
@obj
def mirror(): return rect(-44, -56, 88, 112, '#bfe3f5', 10) + thin(-26, -32, 6, -4, '#fff', 4)
def star_pts(r): return [(round(r * (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5), 1), round(-r * (1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5), 1)) for i in range(10)]
@obj
def star_cards():
    card = rect(-40, -40, 80, 80, '#fff', 4) + poly(star_pts(30), 'none') + poly(star_pts(18), '#ffe08a')
    return at(rot(card, 10), 8, 6, .85) + at(card, -8, -6, .85)
@obj
def fan(): return circ(0, -14, 46, '#dff2fb') + ''.join(el(24 * math.cos(a * 2 * math.pi / 3), -14 + 24 * math.sin(a * 2 * math.pi / 3), 20, 9, BLUE, a * 120) for a in range(3)) + circ(0, -14, 8, DARK) + rect(-6, 28, 12, 28, GREY, 2) + rect(-30, 52, 60, 10, GREY, 3)
@obj
def tv(): return rect(-60, -44, 120, 80, DARK, 8) + rect(-52, -36, 104, 62, '#7fb2d8', 4) + rect(-20, 36, 40, 10, GREY, 3)
@obj
def bulb(): return circ(0, -12, 34, '#fff3b0') + rect(-14, 18, 28, 26, GREY, 4) + path('M-10,0 Q0,-26 10,0', 'none', 3, ORG)
@obj
def straws(): return ''.join(at(rect(-5, -56, 10, 112, c, 3), x, 0) for x, c in zip(range(-36, 37, 18), (RED, '#fff', BLUE, YEL, GREEN)))
@obj
def straws_bendy():
    one = rect(-5, -50, 10, 44, '#fff', 3) + rect(-6, -8, 12, 14, GREY, 2) + rot(rect(-5, 4, 10, 40, '#fff', 3), 40, 0, 4)
    return at(one, -22, 0) + at(one, 22, 0)
@obj
def tube_card(): return rect(-26, -50, 52, 100, '#d9a05b', 12) + el(0, -50, 26, 9, '#8a5a2b')
@obj
def ice(): return ''.join(at(rot(rect(-14, -14, 28, 28, '#dff2fb', 5), a), x, y) for x, y, a in ((-28, -8, 10), (14, -18, -12), (6, 22, 20)))
@obj
def ice_lumps(): return at(circ(0, 0, 36, '#dff2fb'), -34, 0, .8) + at(circ(0, 0, 26, '#dff2fb'), 36, 6, .8)
@obj
def milk(): return glass() + path('M-27,-18 L27,-18 L24,52 L-24,52Z', '#fff')
@obj
def lemon_cut(): return circ(0, 0, 38, '#f6e33a') + circ(0, 0, 28, '#fff3a8') + ''.join(thin(0, 0, 28 * math.cos(a * math.pi / 4), 28 * math.sin(a * math.pi / 4), '#f6e33a', 3) for a in range(8))
@obj
def vinegar(): return rect(-24, -36, 48, 74, '#cfd9b0', 8) + rect(-14, -54, 28, 18, '#4a4f66', 4)
@obj
def lunch(): return at(plate(), 0, 0, .9) + at(rice_pile(), -10, 0, .45) + at(circ(0, 0, 14, ORG), 24, -8) + at(circ(0, 0, 12, GREEN), 20, 20)
@obj
def grass(): return ''.join(wl([(x, 40), (x + d, -10), (x + 2 * d, -40)], '#3b9a3b', 5) for x, d in ((-40, -6), (-20, 4), (0, -2), (20, 6), (40, -4)))
@obj
def steel_box(): return dabba()
@obj
def tongs(): return poly([(-8, -50), (-2, -50), (30, 50), (22, 50)], STEEL) + poly([(8, -50), (2, -50), (-30, 50), (-22, 50)], STEEL)
@obj
def moon_ball(): return circ(0, 0, 44, '#f4efe0') + path('M10,-43 A44,44 0 0 1 10,43 A24,44 0 0 0 10,-43Z', '#34384f')
@obj
def door(): return rect(-40, -64, 80, 128, '#c8975a', 5) + circ(26, 4, 6, '#e8c35a')
@obj
def bangle(): return circ(0, 0, 40, 'none').replace('fill="none"', 'fill="none" style="stroke:#e8593b;stroke-width:12"')
@obj
def hanger(): return path('M0,-40 L0,-20 L-56,20 L56,20 L0,-20', 'none', 5, GREY) + circ(0, -48, 8, 'none')
@obj
def beet(): return circ(0, 6, 34, '#8e1f4a') + thin(0, -26, 0, -52, '#3b7a2c', 6)
@obj
def red_leaves(): return at(leaf_red(), -18, 12, .7) + at(rot(leaf_red(), 40), 24, -14, .7)
@obj
def pump(): return at(rect(-12, -64, 24, 100, '#4a4f66', 6) + rect(-44, -70, 88, 10, '#2a2f45', 4) + rect(-30, 36, 60, 12, GREY, 3) + wl([(12, 20), (48, 40), (60, 56)], INK, 4), 0, 12)
@obj
def tyre(): return circ(0, 0, 50, 'none').replace('fill="none"', 'fill="none" style="stroke:#2a2f45;stroke-width:16"') + circ(0, 0, 8, GREY)
@obj
def beads(): return ''.join(circ(x, y, 9, c) for x, y, c in ((-30, 10, RED), (-8, -12, BLUE), (16, 12, GREEN), (38, -10, YEL)))
def key_one(): return circ(0, -34, 15, '#e8c35a') + circ(0, -34, 6, WOOD) + rect(-4, -20, 8, 62, '#e8c35a', 2) + rect(4, 24, 14, 7, '#e8c35a', 1) + rect(4, 36, 10, 6, '#e8c35a', 1)
@obj
def keys(): return at(rot(key_one(), -35), -14, 8, .85) + at(key_one(), 0, 0, .85) + at(rot(key_one(), 35), 14, 8, .85)
@obj
def spirit_tumbler(): return tumbler() + path('M-30,-14 L30,-14 L28,50 L-28,50Z', '#7ab648')


@obj
def chappal(): return path('M-20,-62 Q20,-66 24,-30 L22,44 Q0,66 -22,44Z', '#3a8fd0') + path('M-14,-18 Q0,-34 14,-18 L8,2 L-8,2Z', '#1f6aa8')
@obj
def eraser(): return rect(-30, -16, 60, 32, '#f4a6b8', 6) + rect(-30, -16, 20, 32, BLUE, 6)
@obj
def dough_g(): return el(0, 4, 50, 34, '#7ab648') + el(-14, -6, 18, 10, '#9ccf6a')
@obj
def dough_b(): return el(0, 4, 50, 34, '#6aa6d8') + el(-14, -6, 18, 10, '#9ccaec')
@obj
def button(): return circ(0, 0, 28, '#e8593b') + dot(-8, -6, 4, '#fff') + dot(8, -6, 4, '#fff') + dot(-8, 8, 4, '#fff') + dot(8, 8, 4, '#fff')
@obj
def chalk(): return rot(rect(-9, -44, 18, 88, '#fff', 4), 35)
@obj
def drops(): return drop(-24, 6, 1.1) + drop(26, -10, .9) + drop(8, 30, .7)
@obj
def salt(): return path('M-50,30 Q-34,-20 0,-24 Q34,-20 50,30Z', '#fff') + ''.join(dot(x, y, 2, '#c9ced8') for x, y in ((-16, 8), (10, 0), (22, 18), (-4, 20)))
@obj
def groundnut(): return el(0, 0, 44, 22, '#d9b27a', -15) + thin(-4, -12, 4, 12, '#b78a4a', 3)
@obj
def rolling_pin(): return rot(rect(-56, -12, 112, 24, '#c8975a', 10) + rect(-72, -5, 24, 10, '#a8773a', 3) + rect(48, -5, 24, 10, '#a8773a', 3), -20)
@obj
def pink_paper(): return rect(-52, -68, 104, 136, '#ff4fa3', 3)


@obj
def cardamom(): return el(0, 0, 22, 12, '#9ccf6a', -20) + thin(-16, 4, 16, -4, '#5a8a3a', 2)
@obj
def potato(): return el(0, 6, 48, 34, '#c49a5c', -10) + dot(-16, 0, 3, '#7a5230') + dot(14, 12, 3, '#7a5230')
@obj
def ginger(): return ''.join(el(x, y, 26, 14, '#d9b27a', a) for x, y, a in ((0, 0, 0), (-30, -18, -40), (28, -20, 40), (36, 14, 20)))
@obj
def onion(): return circ(0, 6, 38, '#b5651d') + poly([(-6, -28), (6, -28), (0, -50)], '#b5651d')
@obj
def garlic(): return path('M-34,10 Q-34,-26 0,-40 Q34,-26 34,10 Q34,40 0,40 Q-34,40 -34,10Z', '#fff') + thin(0, -38, 0, 36, '#d6d0c0', 3) + thin(-18, -22, -18, 34, '#d6d0c0', 3) + thin(18, -22, 18, 34, '#d6d0c0', 3)
@obj
def sweet_potato(): return el(0, 4, 52, 26, '#a8437a', -12)
@obj
def carrot_top(): return el(0, 14, 34, 14, ORG) + ''.join(thin(x, 8, x + d, -34, LEAF, 5) for x, d in ((-14, -8), (0, 0), (14, 8)))
@obj
def car(): return rect(-52, -14, 104, 34, '#e8593b', 10) + rect(-28, -36, 56, 26, '#e8593b', 8) + rect(-20, -32, 18, 18, '#bfe3f5', 3) + rect(2, -32, 18, 18, '#bfe3f5', 3) + circ(-30, 22, 13, DARK) + circ(30, 22, 13, DARK)


# ---------- layout ----------
def kit(items):
    """items: names from OBJ, optionally 'name:Label'. Laid out neatly in a grid; labels are short."""
    n = len(items)
    cols = n if n <= 3 else (3 if n <= 6 and n != 4 else 4 if n != 9 else 3)
    cols = 2 if n == 4 else cols
    rows = math.ceil(n / cols)
    cw, ch = 720 / cols, 520 / rows
    s = min(min(cw, ch) / 165, 1.7)
    b = rect(30, 40, 740, 530, WOOD, 26)
    for i, it in enumerate(items):
        name, _, lab = it.partition(':')
        r, c = divmod(i, cols)
        inrow = cols if r < rows - 1 else n - cols * (rows - 1)
        x = 400 + (c - (inrow - 1) / 2) * cw
        y = 40 + 20 + (r + .5) * ch - (14 if lab else 0)
        b += at(OBJ[name](), x, y, s)
        if lab: b += T(x, y + 84 * s, lab.replace('_', ' '), 's')
    return b


def scene(*bits): return rect(30, 40, 740, 530, WOOD, 26) + ''.join(bits)
def ob(name, x, y, s=1, deg=0): return at(rot(OBJ[name](), deg), x, y, s)


out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def flow(uid, key, items): put(uid, f'flow.{key}', kit(items.split()))


# ---------- the kits: unit id -> card key -> things on the table ----------
KITS = {
    'sci.microorganisms.parasites.L5': {
        'e1': 'rajma chana moong die tumbler plate paper', 'e2': 'dark_paper cloth_dark newspaper leaves_dry cup',
        'a1': 'notebook pencil', 'a2': 'squared pencils', 'p1': 'papers pencil pencils cards', 'c1': 'squared pencils die pencil',
        'c2': 'paper pencil notebook'},
    'sci.microorganisms.viruses.L5': {
        'e1': 'chana_white marker tumbler bowl paper pencil', 'e2': 'milk lemon_cut tumblers strainer spoon pan',
        'a3': 'bananas_ripe knife turmeric plate', 'a4': 'strips pencil', 'p1': 'grains notebook pencil squared',
        'c1': 'paper pencil ruler pencils', 'c2': 'tissue pen bowl jar wax bag foil'},
    'sci.mind.brain-and-nerves.L5': {
        'e1': 'mirror star_cards books pencil notebook stopwatch ruler', 'a1': 'dominoes stopwatch',
        'a2': 'dough dough_g dough_b scale paper', 'a3': 'pencil paper notebook',
        'ch1': 'egg box_clear bag tissue glass_water masktape band cloth'},
    'sci.mind.brain-habits.L5': {
        'e1': 'paper pencil clock table', 'a1': 'slips pencil stopwatch table', 'a2': 'paper pencils',
        'a3': 'cup book paper pencil stopwatch', 'p1': 'notebook pencil'},
    'sci.mind.brains-and-computers.L5': {
        'e1': 'cards rajma katori katori paper pencil', 'e2': 'paper pencil pen stopwatch',
        'a1': 'cards pencils pencil paper dots', 'c1': 'paper ruler pencil pen stopwatch'},
    'sci.mind.sense-of-self.L5': {'a2': 'paper pencil', 'a3': 'paper pencil', 'p1': 'notebook pencil pencils', 'ch1': 'phone'},
    'sci.mind.thinking-and-memory.L5': {
        'e1': 'cards paper stopwatch', 'a1': 'pencil paper clock', 'a3': 'paper pencil', 'p1': 'pencil paper coin',
        'ch1': 'clothbag keys paper string beads'},
    'sci.motion.physics-of-sport.L5': {
        'e1': 'newspaper tape protractor masktape paper pencil', 'e2': 'chappal board cloth flour ruler newspaper',
        'a1': 'cups band masktape', 'a2': 'squared ruler pencil pencils', 'a3': 'slips pencil',
        'p1': 'newspaper_ball sock_ball tape protractor masktape paper pencil',
        'ch1': 'tray card_sole band cloth eraser masktape ruler'},
    'sci.motion.speed.L5': {
        'e1': 'tape masktape stopwatch pencil paper', 'e2': 'tape masktape stopwatch paper pencil',
        'a1': 'tape string stopwatch paper pencil', 'a2': 'strip pencil ruler', 'a3': 'tape stopwatch',
        'ch1': 'masktape tape pencil paper'},
    'sci.motion.swings-and-pendulums.L5': {
        'e1': 'thread masktape ruler stopwatch paper pencil', 'e2': 'thread clay coins2 stopwatch ruler paper pencil',
        'a1': 'katori bucket pins stopwatch cloth', 'a2': 'thread masktape tape stopwatch door',
        'a3': 'stopwatch tape paper pencil', 'p1': 'thread tape stopwatch squared ruler calc',
        'ch1': 'thread masktape tape stopwatch paper pencil'},
    'sci.nothing-and-forever.infinity.L5': {
        'e1': 'rajma bowls newspaper paper pen', 'e2': 'squared pencil eraser ruler', 'a1': 'chairs cards pen masktape',
        'a2': 'squared pencil ruler pencils', 'a3': 'calc paper pen', 'p1': 'rajma bowls squared calc paper',
        'c1': 'paper pencils rajma cards'},
    'sci.planet-earth.landforms.L5': {
        'e1': 'trough sand soil glass_water books newspaper', 'ch1': 'trough bag clay glass_water'},
    'sci.planet-earth.soil-and-crops.L5': {
        'e1': 'soil bottles cups_clear leaves_dry books tumbler', 'e2': 'soil steel_plate spoon cup tissue notebook pencil',
        'a3': 'paper pencils plate calendar', 'a4': 'paper pencils', 'p1': 'bottles soil seeds_small spray ruler notebook',
        'ch1': 'bottles soil card_stiff grass tumbler notebook'},
    'sci.planet-earth.structure-of-earth.L5': {
        'e1': 'dough turmeric beet rolling_pin card_stiff book plate', 'a1': 'strips card_stiff marker', 'p1': 'moong ruler',
        'ch1': 'card_stiff straws straws_bendy clay tissue'},
    'sci.planet-earth.volcanoes-and-earthquakes.L5': {
        'e1': 'box_clear sand jug bottle coins2 spoon stopwatch', 'e2': 'ruler thread keys tape_roll stopwatch',
        'a1': 'phone squared pencil pencils', 'a2': 'box balloon straws tape_roll sand sticks ruler',
        'p1': 'bottle thread marker tape_roll squared strips'},
    'sci.plants.flower-parts-and-sexes.L5': {
        'e2': 'flour_dust plate tissue spoon pencil tape_roll paper', 'a1': 'bhindi tomato cucumber chilli papaya knife plate',
        'a2': 'flower notebook pencil stopwatch', 'a3': 'thread chana paper ruler tape',
        'ch2': 'strainer spoon flour_dust dark_card tape_roll newspaper'},
    'sci.plants.inside-plants.L5': {
        'e2': 'twig tumbler dropper knife ruler magnifier', 'a1': 'banana orange leaf_stalk',
        'a2': 'carrot knife board plate:A plate:B glass_water paper pencil', 'a3': 'sugarcane coriander glasses knife dropper',
        'a4': 'paper strip', 'a5': 'board sticks magnifier', 'a6': 'papers tape_roll scissors pencil thread rice plate',
        'p1': 'twig knife soil bag thread notebook', 'c1': 'paper bottle tape_roll ruler pencil pen',
        'c2': 'tissue paper straws thread tape_roll scissors glass_water coin'},
    'sci.plants.new-plants-without-seeds.L5': {
        'a1': 'leaf leaf soil box_clear spray ruler notebook', 'a3': 'notebook pencil',
        'p1': 'vine cups_clear thread ruler notebook pencil', 'ch1': 'vine cups_clear soil jug ruler notebook'},
    'sci.plants.photosynthesis.L5': {
        'e1': 'pot spirit iodine tumbler plate', 'e2': 'leaf_white leaf_red spirit iodine tumbler plate',
        'a1': 'lunch paper', 'a2': 'bananas3 iodine plate', 'a3': 'leaves spirit torch glasses',
        'a4': 'red_leaves tumbler plate', 'a5': 'pot squared pencil ruler', 'a6': 'paper',
        'p1': 'leaves papers spoon black_card', 'c1': 'sticks dough paper phone'},
    'sci.plants.plant-senses.L5': {
        'e1': 'moong cups soil plate card_stiff ruler spoon', 'e2': 'pot cloth ruler thread stopwatch notebook pencil',
        'a1': 'leaves katori tumbler ruler notebook pencil', 'a2': 'fungus_chapati bag tape_roll marker magnifier ruler notebook',
        'a3': 'ruler stopwatch coin notebook pencil', 'a4': 'tendril sticks drops stopwatch', 'a5': 'paper pencil',
        'a6': 'chairs slips pencil', 'p1': 'moong cups bucket phone ruler',
        'c1': 'cup torch paper tape_roll ruler straws pins books', 'c2': 'paper pencils cups'},
    'sci.plants.plant-variety.L5': {
        'e1': 'fan turmeric seeds_small rajma papers tape', 'a1': 'chana seeds_small plate knife', 'a2': 'cards paper pencil',
        'a7': 'papers pencil', 'p1': 'jars soil bowl jug plate', 'c1': 'chana paper thread tape_roll tissue',
        'c2': 'paper pencils cards'},
    'sci.seeds-and-life-cycles.plant-life-cycle.L5': {
        'e1': 'die button three_boxes notebook pencil', 'e2': 'pot thread slips notebook pencil', 'a1': 'pencil calc',
        'a2': 'slips pencil', 'a3': 'pencil paper pencils', 'a4': 'paper pencil clock',
        'p1': 'seeds_small pots soil slips ruler cup notebook', 'c1': 'two_dice button notebook pencil three_boxes',
        'c2': 'squared pencils ruler'},
    'sci.seeds-and-life-cycles.pollination.L5': {
        'e2': 'moong katori bowl cloth ruler', 'a2': 'bhindi tomato cucumber banana lemon_cut capsicum knife board',
        'a3': 'papers pencil pencils ruler', 'a4': 'table notebook pencil grass', 'a5': 'maize plate notebook pencil',
        'p1': 'pot bag thread notebook pencil', 'c1': 'paper tape_roll scissors katori', 'c2': 'paper pencil pencils table'},
    'sci.seeds-and-life-cycles.seed-dispersal.L5': {
        'e1': 'paper clip scissors fan tape stopwatch masktape', 'e2': 'paper clip fan tape masktape notebook pencil',
        'e3': 'moong tumblers salt cloth slips groundnut', 'a2': 'strips plate pea_pod',
        'p1': 'tomato chilli_red seeds_small strainer cloth plate envelope jar', 'c1': 'paper clip tape_roll thread scissors stopwatch',
        'c2': 'rajma sock paper tape_roll sticks thread scissors'},
    'sci.seeds-and-life-cycles.seeds-and-germination.L5': {
        'e1': 'moong katori katori steel_plate cloth cup', 'e2': 'moong bowl steel_plate cloth ruler', 'a1': 'notebook pencil',
        'a2': 'moong cloth thread ruler', 'a3': 'chana bowl ruler', 'p1': 'moong cloth spoon steel_plate marker squared',
        'c1': 'ice katori spoon newspaper dabba tissue clock'},
    'sci.senses.more-senses.L5': {
        'e2': 'compass pencil paper', 'a1': 'sock marker book', 'a2': 'comb bits cloth strip', 'a3': 'tv phone',
        'ch1': 'torch tube_card dark_paper tape_roll coin ruler'},
    'sci.senses.perception.L5': {
        'a1': 'paper pencil phone', 'a3': 'paper pink_paper pencil', 'a4': 'apple peeled_potato plate cloth',
        'p1': 'notebook pencil cloth torch'},
    'sci.sky.birth-of-solar-system.L5': {
        'e1': 'ruler bowl ice books masktape cloth', 'e2': 'chair bottle bottle stopwatch paper pencil',
        'a1': 'slips pencil ruler paper', 'p1': 'strip ruler pencils slips', 'ch1': 'tray books rice card_stiff chart spoon'},
    'sci.sky.exploring-space.L5': {
        'e1': 'dabba dabba dabba masktape jug spoon scale cup paper pencil', 'e2': 'pen string clothbag rice masktape stopwatch',
        'a1': 'squared thread pencil pencil', 'p1': 'chart thread pencil ruler pencils paper', 'ch1': 'squared button pencil paper'},
    'sci.sky.moon-phases.L5': {
        'e1': 'ball_pale sock band thread ruler tumbler phone', 'e2': 'bulb seeds_small button sticks dough paper book ruler',
        'e3': 'black_card strip newspaper torch tube_card thread tape_roll', 'a1': 'steel_plate coin ruler tape',
        'a2': 'papers bangle ruler pencil', 'a3': 'calendar paper pencil pencils',
        'a4': 'protractor thread ruler tape chalk paper', 'a5': 'moon_ball paper pencils', 'p1': 'notebook pencil squared calendar',
        'c1': 'card_stiff sticks tape_roll paper', 'c2': 'sticks dough pins ruler'},
    'sci.sky.moons-asteroids-comets.L5': {
        'e1': 'tray flour turmeric marble tape ruler dough', 'e2': 'pencil tumbler strip tape ruler paper',
        'a1': 'papers scissors ruler pencil pins thread marker', 'a2': 'clip clock', 'a3': 'slips pencil papers',
        'p1': 'papers ruler pencil marker pencils tape_roll', 'ch1': 'marble cup book tape masktape pencil'},
    'sci.sky.other-worlds.L5': {
        'e1': 'balloons3 spoon plate bucket stopwatch scissors', 'e2': 'eggshell vinegar cups_clear bottle balloon paper',
        'a1': 'papers pencil ruler pins thread pencils', 'a2': 'squared compass ruler pencil',
        'p1': 'steel_plate katori tumbler spoon pencil paper', 'ch1': 'ice_lumps foil stopwatch plate pencil paper'},
    'sci.sky.solar-system.L5': {
        'e1': 'dough pencil ruler knife thread pen', 'e2': 'dough ruler knife books paper pencil',
        'e3': 'pencil cup cup cup ruler chair', 'a1': 'marble seeds_small ruler slips pencil', 'a2': 'cloth coin ruler',
        'a3': 'rice steel_plate katori paper pencil', 'a4': 'slips pencil paper', 'a5': 'paper ruler pencil',
        'c1': 'paper tape_roll ruler pencil table pencils', 'c2': 'dough sticks thread tape_roll scale'},
    'sci.sky.stars-and-galaxies.L5': {
        'e1': 'squared dots ruler pencils slips bowl', 'e2': 'pump tyre clock pencil paper', 'a1': 'tape masktape slips pencil',
        'a3': 'bottle milk spoon torch paper pencil', 'p1': 'chart thread pencil pencils ruler slips'},
    'sci.sky.the-sun.L5': {
        'e1': 'squared coins2 button pencils paper ruler', 'e2': 'tumbler tumbler tumbler spoon jug cloth paper pencil',
        'a1': 'papers pencil pencils ruler', 'a2': 'pencil clay paper masktape pen clock',
        'p1': 'chart thread pencil pencils ruler paper', 'ch1': 'band sticks spoon box masktape newspaper tape'},
    'sci.sound.adding-waves.L5': {
        'e1': 'phones stopwatch paper pencil', 'e2': 'string stopwatch', 'a1': 'paper compass pencils ruler',
        'a2': 'squared pencils ruler', 'a3': 'tape phone paper pencil', 'a4': 'phone paper pencil pencils',
        'p1': 'phone notebook pencil tumbler spoon', 'ch1': 'phones masktape tape ruler'},
}
for _uid, _cards in KITS.items():
    for _k, _items in _cards.items(): flow(_uid, _k, _items)



# ---------- step pictures ----------
def step(uid, key, *bits): put(uid, f'setup.{key}', scene(*bits))
def lab(x, y, t): return T(x, y, t, 's')
def sprout(x, y, root=40): return el(x, y, 11, 16, '#8cc63f') + thin(x, y + 14, x, y + 14 + root, '#fffaf0', 5)
def box_roots(x, y, roots): return rect(x - 150, y - 150, 300, 300, '#e3f3fb', 14) + roots
def big(x, y, t): return f'<text class="t" x="{x}" y="{y}" text-anchor="middle" style="font-size:110px">{t}</text>'
def phone_screen(x, y, hz): return at(phone(), x, y, 2.2) + T(x, y - 6, hz, 't') + T(x, y + 26, 'hertz', 's')
def thread_line(y): return thin(110, y, 690, y, INK, 3)

U = 'sci.mind.brain-and-nerves.L5'
step(U, 'e1.3', rect(110, 90, 580, 400, PAPER, 8), thin(170, 130, 170, 440, INK, 4), thin(170, 440, 650, 440, INK, 4),
     wl([(200, 170), (290, 230), (380, 290), (470, 340), (570, 380)], RED, 6),
     *[dot(x, y, 7, RED) for x, y in ((200, 170), (290, 230), (380, 290), (470, 340), (570, 380))], T(410, 480, 'rounds', 's'), T(72, 290, 'time', 's'))
U = 'sci.mind.thinking-without-brains.L5'
step(U, 'e1.0', ob('katori', 330, 330, 3), ob('sprouts', 330, 300, 1.6), ob('cloth_damp', 600, 400, 1.4, -8))
step(U, 'e1.1', box_roots(400, 310, rect(254, 190, 26, 220, '#fff', 4) + ''.join(sprout(x, 230, 70) for x in (305, 335, 365)) + rect(380, 220, 70, 170, '#f1f1f8', 12)), lab(400, 530, 'wet tissue'))
step(U, 'e1.3', box_roots(240, 310, ''.join(sprout(x, 230, 120) for x in (200, 240, 280))),
     box_roots(560, 310, wl([(580, 244), (580, 330), (640, 336)], '#fffaf0', 5) + el(580, 230, 11, 16, '#8cc63f')), lab(240, 520, 'A'), lab(560, 520, 'B'))
U = 'sci.motion.momentum.L5'
step(U, 'e2.2', ob('coin', 150, 300, 1.8), ob('coin', 400, 300, 1.1), thin(190, 300, 360, 300, GREY, 4), thin(420, 296, 640, 200, BLUE, 4), thin(420, 306, 640, 420, RED, 4), lab(600, 160, 'wide gap'))
U = 'sci.motion.newtons-laws.L5'
step(U, 'e1.0', ob('chair', 140, 390, 1.6), ob('chair', 660, 390, 1.6), thread_line(300), ob('straws', 360, 300, .6, 90), rect(470, 262, 46, 34, YEL, 3), thin(470, 262, 470, 300, INK, 2))
step(U, 'e1.2', thread_line(300), at(rot(balloon_shape(RED), 90), 470, 300, 1.4), wl([(380, 292), (330, 270), (280, 300), (230, 276)], BLUE, 7), arrow(520, 400, 680, 400))
step(U, 'e2.0', ob('car', 220, 330, 1.5), ob('car', 580, 330, 1.5), wl([(270, 330), (310, 312), (350, 348), (390, 312), (430, 348), (470, 312), (530, 330)], ORG, 7), ob('ruler', 400, 470, 2), lab(400, 530, '30 cm'))
step(U, 'e2.1', ob('car', 250, 350, 1.5), ob('car', 560, 350, 1.5), ob('clay', 560, 270, .8), wl([(300, 350), (350, 332), (400, 368), (450, 332), (510, 350)], ORG, 7))
step(U, 'e2.2', ob('car', 330, 350, 1.4), ob('car', 480, 350, 1.4), ob('clay', 480, 276, .7), thin(100, 450, 700, 450, INK, 3), thin(100, 438, 100, 462), thin(405, 438, 405, 462), thin(700, 438, 700, 462), lab(250, 495, 'distance'), lab(550, 495, 'distance'))
U = 'sci.motion.physics-of-sport.L5'
step(U, 'e2.1', ob('board_rough', 230, 300, 1.7), at(rot(rect(-84, -52, 168, 104, '#e8e4d8', 3), 0), 580, 300), at(rot(OBJ['board'](), 0), 580, 300, 1.1), ''.join(dot(560 + (i * 37) % 80, 270 + (i * 53) % 60, 4, '#fff') for i in range(14)), lab(230, 410, 'rough liner'), lab(580, 410, 'flour'))
U = 'sci.planet-earth.soil-and-crops.L5'
step(U, 'e1.0', ob('bottle', 400, 310, 3.2, 90), rect(310, 250, 170, 60, '#7a5230', 6), thin(310, 250, 480, 250, '#e9d9a8', 6), thin(310, 310, 480, 310, '#e9d9a8', 6), lab(400, 500, 'window cut in the side'))
step(U, 'e1.1', ob('books', 400, 420, 2.0), ob('bottle', 255, 290, 2.0, -110), ob('bottle', 545, 290, 2.0, 110), ob('cup', 110, 460, 1.2), ob('cup', 690, 460, 1.2))
step(U, 'e1.2', ob('tray', 230, 330, 1.7), ob('tray', 570, 330, 1.7), el(230, 322, 110, 20, '#7a5230'), el(570, 322, 110, 20, '#7a5230'), ob('leaves_dry', 570, 322, 1.6), lab(230, 450, 'bare'), lab(570, 450, 'leaves on top'))
step(U, 'e2.3', rect(140, 110, 520, 380, PAPER, 8), *[thin(140, y, 660, y, INK, 3) for y in (237, 363)], thin(300, 110, 300, 490, INK, 3), *[lines(320, y, 320, 3, 20, '#b9b4a4') for y in (140, 266, 392)], *[ob('soil', 220, y, .5) for y in (175, 300, 426)])
U = 'sci.plants.flower-parts-and-sexes.L5'
step(U, 'e1.3', ob('flowers3', 400, 230, 2.4), ob('table', 400, 460, 1.4))
step(U, 'e2.0', ob('plate', 220, 300, 2.2), el(220, 300, 110, 90, '#f2d36a'), ob('tissue', 480, 220, 1.1), ob('spoon', 650, 300, 1.7), ob('strip', 520, 430, 1.4), lab(480, 290, 'cotton'), lab(520, 480, 'paper'))
step(U, 'e2.1', rect(110, 90, 580, 400, PAPER, 8), *[rect(150 + c * 170, 150 + r * 110, 130, 26, '#bfe3f5', 3) for r in range(3) for c in range(3)], T(90, 168, 'C', 't'), T(90, 278, 'S', 't'), T(90, 388, 'P', 't'))
U = 'sci.plants.new-plants-without-seeds.L5'
piece = lambda x, y, node: rect(x - 8, y - 30, 16, 60, '#4aa84a', 3) + (circ(x, y, 8, '#2f7a2f') if node else '')
step(U, 'e1.0', ob('mint', 140, 200, 1.3), ob('board', 400, 150, 1.0), ob('knife', 640, 150, 1.1), *[piece(200 + i * 62, 360, True) for i in range(5)], *[piece(200 + i * 62, 480, False) for i in range(5)], lab(110, 366, 'Node'), lab(110, 486, 'No node'))
step(U, 'e1.1', ob('glass_low', 280, 340, 2.8), ob('glass_low', 520, 340, 2.8), *[piece(235 + i * 22, 330, False) for i in range(5)], *[piece(475 + i * 22, 330, False) for i in range(5)], lab(280, 510, 'Node'), lab(520, 510, 'No node'))
step(U, 'e1.2', rect(60, 380, 680, 30, '#c8975a', 6), rect(100, 90, 600, 290, '#bfe3f5', 10), ob('glass_low', 270, 300, 1.4), ob('glass_low', 360, 300, 1.4), ob('notebook', 520, 300, 1.2), ob('ruler', 640, 330, .7, 90))
step(U, 'e2.0', ob('board', 400, 330, 2.6), ob('potato_cut', 300, 330, 1.2), ob('potato_cut', 500, 330, 1.2), dot(280, 322, 6, '#4e321c'), lab(300, 470, 'with an eye'), lab(500, 470, 'no eye'))
step(U, 'e2.1', *[ob('plate', 170 + (i % 3) * 230, 190 + (i // 3) * 210, 1.0) for i in range(6)], *[ob(n, 170 + (i % 3) * 230, 190 + (i // 3) * 210, .7) for i, n in enumerate(('potato', 'ginger', 'onion', 'garlic', 'carrot_top', 'sweet_potato'))])
U = 'sci.plants.photosynthesis.L5'
step(U, 'e1.1', ob('pan', 330, 340, 2.2), ob('leaves', 330, 330, 1.2), ob('tongs', 330, 250, 1.3, 20), ob('steel_box', 640, 400, 1.5), *[wl([(250 + i * 50, 240), (260 + i * 50, 200), (240 + i * 50, 160)], '#bfe3f5', 5) for i in range(3)], lab(640, 500, 'steel box'))
step(U, 'e1.3', ob('bowl', 400, 360, 3.0), ob('spirit_tumbler', 400, 290, 2.2), ob('leaves', 400, 270, 1.2), *[wl([(250 + i * 150, 230), (260 + i * 150, 190), (240 + i * 150, 150)], '#bfe3f5', 5) for i in range(2)])
step(U, 'e1.4', ob('plate', 330, 330, 3.2), ob('leaf_pale', 270, 270, 1.4), ob('leaf_pale', 400, 270, 1.4), ob('leaf_pale', 270, 390, 1.4), ob('leaf_pale', 400, 390, 1.4), circ(235, 290, 12, '#b9a23a'), circ(440, 250, 12, '#b9a23a'), circ(300, 380, 12, '#2a2f6a'), circ(435, 400, 12, '#2a2f6a'), ob('dropper', 650, 330, 1.8), lab(650, 450, 'iodine'))
U = 'sci.plants.plant-senses.L5'
step(U, 'e1.0', rect(90, 80, 620, 300, '#bfe3f5', 10), rect(60, 380, 680, 24, '#c8975a', 6), ob('plate', 300, 450, 1.7), ob('cup', 230, 375, 1.5), ob('cup', 380, 375, 1.5), lab(230, 300, 'S'), lab(380, 300, 'U'), ob('moong', 600, 480, 1.1), sun(640, 150, 40))
step(U, 'e1.3', ob('cup', 250, 330, 2.8), el(250, 212, 72, 12, '#7a5230'), *[thin(250 + dx, 212, 250 + dx, 212 - h, '#3b7a2c', 5) + el(250 + dx, 208 - h, 8, 12, LEAF) for dx, h in ((-24, 40), (0, 70), (24, 50))], ob('ruler', 400, 420, 1.6, 90), ob('cup', 540, 330, 2.8), el(540, 212, 72, 12, '#7a5230'), *[thin(540 + dx, 212, 540 + dx, 212 - h, '#3b7a2c', 5) + el(540 + dx, 208 - h, 8, 12, LEAF) for dx, h in ((-24, 30), (0, 60), (24, 40))], ob('table', 670, 470, .9))
step(U, 'e2.0', ob('pot', 280, 320, 2.6), *[wl([(250 + 30 * i, 230 + 20 * i), (250 + 30 * i, 262 + 20 * i)], c, 6) for i, c in enumerate((RED, BLUE, YEL))], ob('cloth', 600, 400, 1.8), lab(600, 500, 'towel folded in four'))
U = 'sci.seeds-and-life-cycles.seed-dispersal.L5'
wing = lambda L: rect(-6, -26, 12, 52, '#fff', 3) + at(poly([(0, -20), (L, -34), (L, 14), (0, 20)], '#fff'), 0, 0) + at(poly([(0, -20), (-L, -34), (-L, 14), (0, 20)], '#fff'), 0, 0) + ob('clip', 0, 34, .6)
step(U, 'e1.0', at(wing(80), 190, 290, 1.3), at(wing(40), 400, 290, 1.3), at(rect(-24, -24, 48, 60, '#fff', 5) + ob('clip', 0, 30, .7), 610, 290, 1.3), lab(190, 470, 'long wings'), lab(400, 470, 'short wings'), lab(610, 470, 'packet'))
step(U, 'e2.0', ob('fan', 150, 300, 1.4, 90), *[thin(260 + i * 90, 100, 260 + i * 90, 500, INK, 5) for i in range(5)], thin(190, 300, 700, 300, GREY, 3), thin(220, 100, 220, 500, RED, 5), lab(220, 540, 'start'), lab(440, 80, 'every 50 cm'))
step(U, 'e3.0', ob('tumbler', 230, 330, 2.6), ob('tumbler', 520, 330, 2.6), rect(170, 230, 120, 50, '#fff', 3), rect(460, 230, 120, 50, '#fff', 3), T(230, 266, 'SALT', 's'), T(520, 266, 'PLAIN', 's'), ob('moong', 380, 470, 1.2), ob('salt', 100, 470, 1.0))
step(U, 'e3.1', ob('glass_water', 400, 320, 4.2), ob('groundnut', 400, 280, 1.0), ob('chilli_red', 330, 280, .8, 70), ob('cardamom', 470, 280, 1.0), ob('rajma', 400, 480, .55))
step(U, 'e3.2', ob('plate', 230, 330, 2.6), ob('plate', 570, 330, 2.6), ob('cloth_damp', 230, 330, 1.2), ob('cloth_damp', 570, 330, 1.2), ob('moong', 230, 330, .8), ob('moong', 570, 330, .8), lab(230, 545, 'SALT'), lab(570, 545, 'PLAIN'))
U = 'sci.senses.more-senses.L5'
step(U, 'e1.1', at(rot(rect(-70, -100, 140, 200, '#fff', 12), -6), 250, 310), at(rot(rect(-70, -100, 140, 200, '#fff', 12), 6), 560, 310), big(250, 360, 'A'), big(560, 360, 'B'))
U = 'sci.senses.perception.L5'
step(U, 'e1.0', ob('scale', 400, 440, 2.4), ob('dabba', 290, 300, 1.2), ob('box_clear', 520, 290, 1.4), T(400, 428, '400 g', 't'))
step(U, 'e1.1', ob('door', 400, 200, 1.2), thin(400, 170, 400, 250, GREY, 5), ob('hanger', 400, 250, 2.2), ob('dabba', 277, 440, 1.0), ob('box_clear', 523, 440, 1.2), thin(277, 296, 277, 405, INK, 3), thin(523, 296, 523, 400, INK, 3))
step(U, 'e1.2', ob('clothbag', 270, 330, 2.6), ob('clothbag', 540, 330, 2.6), ob('dabba', 270, 330, .8), ob('box_clear', 540, 320, 1.0), lab(270, 490, 'small box'), lab(540, 490, 'big box'))
step(U, 'e2.0', rect(120, 90, 560, 400, PAPER, 8), *[circ(230 + c * 170, 200 + r * 160, 52, '#fff') for r in range(2) for c in range(3)], ob('coin', 700, 490, 1.2))
step(U, 'e2.1', rect(120, 90, 560, 400, PAPER, 8), *[circ(230 + c * 170, 200 + r * 160, 52, '#fff') for r in range(2) for c in range(3)],
     *[path(f'M{178 + c * 170},200 A52,52 0 0 1 {282 + c * 170},200 Z', '#34384f') for c in range(3)], *[path(f'M{178 + c * 170},360 A52,52 0 0 0 {282 + c * 170},360 Z', '#34384f') for c in range(3)])
U = 'sci.sky.birth-of-solar-system.L5'
step(U, 'e1.3', ob('bowl', 330, 360, 3.4), el(330, 332, 170, 20, '#7cc4ee'), ob('ice', 330, 340, 1.4), ob('ruler', 330, 300, 2.6, 90), ob('masktape', 620, 250, 1.4), rect(480, 380, 220, 40, '#e9d9a8', 4), dot(590, 400, 8, RED), arrow(590, 440, 650, 440))
step(U, 'e2.3', rect(140, 110, 520, 380, PAPER, 8), *[thin(140, y, 660, y, INK, 3) for y in (190, 290, 390)], thin(350, 110, 350, 490, INK, 3), T(245, 160, 'try', 's'), T(500, 160, 'times faster', 's'), *[T(245, y, str(i + 1), 't') for i, y in enumerate((252, 352, 452))])
U = 'sci.sky.exploring-space.L5'
step(U, 'e2.1', ob('clothbag', 200, 380, 1.6), wl([(260, 350), (440, 330), (560, 300)], '#c79a4b', 4), rect(395, 316, 24, 28, '#e9d9a8', 3), ob('pen', 600, 290, 1.5), thin(200, 480, 410, 480, INK, 3), lab(310, 520, '40 cm'))
step(U, 'e2.3', *[at(clothbag(), x, 300, s) for x, s in ((190, 1.0), (400, 1.5), (610, 2.0))], lab(190, 460, '100 g'), lab(400, 460, '200 g'), lab(610, 460, '400 g'))
U = 'sci.sky.moons-asteroids-comets.L5'
step(U, 'e1.3', at(rot(rect(-110, -16, 220, 32, '#8e6bbf', 5), 25), 280, 330), ob('marble', 420, 420, 1.0), ob('clay', 620, 410, 1.4), lab(620, 490, 'clay ball'), lab(250, 250, '50 cm'))
U = 'sci.sky.other-worlds.L5'
step(U, 'e1.0', ob('plate', 300, 320, 2.6), ob('balloons3', 300, 305, 1.5), ob('spoon', 610, 280, 1.5), ob('cup', 620, 450, 1.4), lab(300, 535, '15 ml, 60 ml, 240 ml'))
step(U, 'e2.1', ob('glass_water', 400, 320, 4.4), ob('eggshell', 400, 440, 1.2), *[circ(340 + (i * 29) % 120, 440 - (i * 47) % 200, 6 + i % 3 * 3, '#fff') for i in range(10)])
U = 'sci.sound.adding-waves.L5'
step(U, 'e1.1', phone_screen(250, 310, '600'), phone_screen(550, 310, '604'))
step(U, 'e1.3', rect(110, 90, 580, 400, PAPER, 8), *[thin(110, y, 690, y, INK, 3) for y in (170, 250, 330, 410)], thin(400, 90, 400, 490, INK, 3), T(255, 140, 'pair of notes', 's'), T(545, 140, 'what I heard', 's'))
step(U, 'e2.1', rect(90, 130, 30, 340, GREY, 4), rect(680, 130, 30, 340, GREY, 4), path('M120,300 Q400,60 680,300', 'none', 7, '#c79a4b'), path('M120,300 Q400,540 680,300', 'none', 7, '#c79a4b'), lab(400, 530, 'one big loop'))
step(U, 'e2.2', rect(90, 130, 30, 340, GREY, 4), rect(680, 130, 30, 340, GREY, 4), path('M120,300 Q260,100 400,300 Q540,500 680,300', 'none', 7, '#c79a4b'), path('M120,300 Q260,500 400,300 Q540,100 680,300', 'none', 7, '#c79a4b'), circ(400, 300, 10, RED), lab(400, 530, 'two loops, a still point'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

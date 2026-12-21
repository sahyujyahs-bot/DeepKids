"""Code-drawn flat-lay set-up pictures (objects only, each labelled) for kitchen science, rhythms, heat, forces,
synthetic life, mutations, thinking without brains, spinning, expanding when hot, plasma, light, ice ages.
python3 app/build/drawings_py/l45_h711.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, INK

STEEL, WOOD, GLASS, WATER, PAPER, RED, GRN, YEL, ORG, BLU, BRN = '#c9d3dc', '#c58a52', '#e6f5fb', '#8fd0ee', '#ffffff', '#e8593b', '#5fae4a', '#f6c744', '#f28c28', '#4aa3df', '#8a5a34'
def R(x, y, w, h, f, r=5): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def P(d, f='none'): return f'<path class="o" d="{d}" fill="{f}"/>'
def th(pts, w=2.5, col=INK): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def rot(b, a, x=0, y=0): return f'<g transform="rotate({a} {x} {y})">{b}</g>'

# ---- containers
def bowl(f=STEEL, c=None, r=50, h=34):
    b = P(f'M{-r},-8 L{r},-8 Q{r-4},{h} 0,{h+2} Q{-r+4},{h} {-r},-8Z', f) + el(0, -8, r, 12, f)
    return b + (el(0, -8, r - 7, 8, c) if c else el(0, -6, r - 7, 7, '#9aa8b4'))
def katori(f=STEEL, c=None): return g(bowl(f, c, 36, 24), 0, 4)
def cup(f=STEEL, c=None, lid=False, h=60):
    b = line([(32, -h/2+10), (52, -h/2+14), (52, h/2-14), (30, h/2-10)], 5) + poly([(-32, -h/2), (32, -h/2), (26, h/2), (-26, h/2)], f)
    if c: b += el(0, -h/2, 32, 8, c)
    else: b += el(0, -h/2, 32, 8, '#9aa8b4')
    if lid: b += el(0, -h/2-2, 36, 9, '#a9b4be') + R(-8, -h/2-16, 16, 8, '#a9b4be', 3)
    return b
def glass(c=None, lv=.6, w=48, h=70):
    b = poly([(-w/2, -h/2), (w/2, -h/2), (w/2-8, h/2), (-w/2+8, h/2)], GLASS)
    if c:
        y = h/2 - h*lv
        b += poly([(-w/2+(w/2-8+w/2)*0+ (y+h/2)/h*8 - 0, y), (w/2-(y+h/2)/h*8, y), (w/2-8, h/2), (-w/2+8, h/2)], c)
    b += poly([(-w/2, -h/2), (w/2, -h/2), (w/2-8, h/2), (-w/2+8, h/2)], 'none')
    return b + th([(-w/2+7, -h/2+8), (-w/2+11, h/2-12)], 4, '#fff')
def bottle(f=GLASS, cap=RED, liq=None, h=88, w=36):
    b = R(-w/2, -h/2+16, w, h-16, f, 8) + R(-9, -h/2+2, 18, 18, f, 3) + R(-11, -h/2-6, 22, 10, cap, 3)
    if liq: b += R(-w/2+3, 0, w-6, h/2-4, liq, 6)
    return b + th([(-w/2+7, -h/2+26), (-w/2+7, h/2-14)], 3.5, '#fff')
def jug(c=WATER):
    b = line([(30, -20), (52, -14), (52, 18), (30, 26)], 5) + P('M-34,-40 L32,-40 L28,40 L-30,40Z', GLASS)
    b += P('M-32,-12 L30,-12 L28,40 L-30,40Z', c) + th([(-34, -40), (-44, -46)], 4)
    return b
def jar(c=None, lid=RED):
    b = R(-26, -34, 52, 66, GLASS, 8) + R(-28, -44, 56, 14, lid, 4)
    if c: b += R(-23, -4, 46, 33, c, 6)
    return b + th([(-17, -22), (-17, 20)], 3.5, '#fff')
def plbox(f=GLASS, lid=None, w=110, h=60):
    return R(-w/2, -h/2, w, h, f, 8) + (R(-w/2-3, -h/2-8, w+6, 12, lid, 4) if lid else R(-w/2+8, -h/2+8, w-16, h-16, '#f3fbfe', 5))
def tray(f=STEEL, w=120, h=76): return R(-w/2, -h/2, w, h, f, 8) + R(-w/2+8, -h/2+8, w-16, h-16, '#dde4ea', 5)
def plate(f=STEEL, c=None): return circ(0, 0, 44, f) + circ(0, 0, 30, '#dde4ea') + (el(0, 0, 22, 14, c) if c else '')
def tumbler(c=None): return glass(c, .55, 56, 88)
def dabba(): return R(-44, -26, 88, 52, STEEL, 8) + R(-48, -34, 96, 14, '#a9b4be', 5) + R(-10, -42, 20, 10, '#a9b4be', 3)

# ---- piles, food
def pile(c, w=44, dots=None):
    b = P(f'M{-w},22 Q{-w*.4},-34 0,-30 Q{w*.4},-34 {w},22Z', c)
    return b + ''.join(dot(x, y, 2.6, dots) for x, y in ((-12, 6), (10, 0), (0, 14), (18, 14), (-22, 16))) if dots else b
def seeds(c, n=14, spread=46):
    b = ''
    for i in range(n):
        a = i * 2.4; r = spread * (i / n) ** .5
        b += el(round(math.cos(a) * r), round(math.sin(a) * r * .65), 7, 5, c, i * 40)
    return b
def chapati(): return circ(0, 0, 42, '#e8c07a') + ''.join(circ(x, y, 6, '#b8763a') for x, y in ((-14, -12), (12, -18), (18, 8), (-8, 14), (-26, 6), (4, 0)))
def lemon(): return el(0, 0, 36, 26, YEL, -15) + el(-36, -9, 6, 4, YEL, -15)
def mint(): return leaf_(-12, 0, -30) + leaf_(12, 0, 30) + leaf_(0, -16, 0) + line([(0, 30), (0, -8)], 3)
def leaf_(x, y, a): return rot(el(x, y - 18, 16, 28, GRN) + th([(x, y - 44), (x, y + 6)], 2), a, 0, 30)
def currylf(): return mint()
def sweets(): return ''.join(circ(x, y, 12, '#d6f0e2') + th([(x-6, y-4), (x+6, y+4)], 2, '#7ab9a0') for x, y in ((-24, 8), (6, -10), (26, 12)))
def apple_bowl(): return bowl('#e8f0f5', '#f3e3a5', 40, 28)
def tomato(): return circ(0, 0, 28, RED) + P('M-10,-26 L0,-18 L10,-26 L4,-30 L0,-24 L-4,-30Z', GRN)
def tomatoes(): return g(tomato(), -22, 8, .8) + g(tomato(), 24, 4, .8)
def lemons(): return g(lemon(), -4, 0, .8) + g(lemon(), 8, 22, .6)
def moong(): return seeds('#6fae45', 18, 44)
def dough(c='#e9cf9c'): return P('M-44,16 Q-52,-18 -14,-24 Q20,-34 42,-12 Q56,16 20,24 Q-20,32 -44,16Z', c)
def flourbag(): return R(-34, -42, 68, 84, '#f6f1e4', 6) + R(-34, -42, 68, 14, '#d9cfb3', 3) + el(0, 4, 20, 16, '#e8c07a')
def curd_bowl(c='#fffdf2'): return bowl('#cfd8e0', c, 42, 28)
def milk(): return cup('#e9edf0', '#fffdf2', False, 56)
def bowl_water(): return bowl('#dfeef5', WATER, 46, 30)
def saltb(): return bowl('#e8f0f5', '#fff', 30, 20) + dot(-6, -10, 2) + dot(8, -8, 2)

# ---- paper / stationery
def sheet(f=PAPER, lines=True, grid=False, w=84, h=100):
    b = R(-w/2, -h/2, w, h, f, 3)
    if grid:
        for i in range(1, 6): b += th([(-w/2+4, -h/2+i*h/6), (w/2-4, -h/2+i*h/6)], 1.2, '#9bc2dc') + th([(-w/2+i*w/6, -h/2+4), (-w/2+i*w/6, h/2-4)], 1.2, '#9bc2dc')
    elif lines:
        for i in range(1, 6): b += th([(-w/2+10, -h/2+i*h/6), (w/2-10, -h/2+i*h/6)], 2, '#9aa8b4')
    return b
def paper(): return rot(sheet(), -6)
def gpaper(): return rot(sheet(grid=True), 5)
def blackpaper(): return rot(sheet('#2b2f45', False), 4)
def slips(): return rot(R(-30, -20, 44, 24, PAPER, 2), -12) + rot(R(-10, -4, 44, 24, '#ffeaa8', 2), 8) + rot(R(-26, 12, 44, 22, '#cfeccf', 2), 3)
def notebook(c=BLU): return R(-38, -48, 76, 96, c, 5) + R(-30, -34, 60, 14, '#fff6e0', 2) + ''.join(circ(-38, y, 4, '#fff6e0') for y in range(-36, 42, 14))
def pencil(c=YEL, l=62): return poly([(-l, -5), (l-14, -5), (l, 0), (l-14, 5), (-l, 5)], c) + poly([(l-14, -5), (l, 0), (l-14, 5)], '#f2d9b0') + poly([(l-6, -2), (l, 0), (l-6, 2)], INK) + R(-l-6, -5, 8, 10, '#f4a6b8', 2)
def cpencils(): return rot(pencil(RED, 50), -20, 0, 0) + rot(pencil(BLU, 50), 0, 0, 14) + rot(pencil(GRN, 50), 20, 0, 28)
def pen(c=BLU): return pencil(c, 54)
def marker(): return R(-42, -9, 84, 18, '#2b2f45', 6) + R(-42, -9, 28, 18, ORG, 5)
def cpens(): return marker() and (rot(R(-40, -7, 80, 14, RED, 5), -14) + rot(R(-40, -7, 80, 14, BLU, 5), 0, 0, 0) + rot(R(-40, -7, 80, 14, GRN, 5), 14))
def ruler(l=62):
    b = R(-l, -12, 2*l, 24, '#f6d97a', 3)
    for i in range(-l+8, l-4, 8): b += th([(i, -12), (i, -5 if (i+l) % 16 else 0)], 1.8)
    return b
def eraser(): return R(-20, -11, 40, 22, '#f4a6b8', 4) + R(-20, -11, 14, 22, BLU, 4)
def tape(): return circ(0, 0, 30, '#e9d9a8') + circ(0, 0, 14, '#fff6e0')
def scissors(): return line([(-42, -12), (26, 16)], 9) + line([(-42, 12), (26, -16)], 9) + line([(-42, -12), (26, 16)], 5, 'stroke="#c9d3dc"') + line([(-42, 12), (26, -16)], 5, 'stroke="#c9d3dc"') + circ(34, -20, 11, 'none') + circ(34, 20, 11, 'none') + dot(0, 0, 4)
def glue(): return R(-14, -30, 28, 60, '#fff', 6) + R(-10, -42, 20, 14, ORG, 3)
def string(): return circ(0, 0, 28, 'none') + th([(-28, 0), (28, 0)], 0) + P('M-26,6 Q-10,-30 8,-10 Q30,10 -4,20 Q-30,26 -14,-14', 'none')
def thread(): return R(-14, -26, 28, 52, '#e8593b', 4) + R(-18, -30, 36, 8, '#e9d9a8', 2) + R(-18, 22, 36, 8, '#e9d9a8', 2)
def clock():
    return circ(0, 0, 38, '#fff6e0') + ''.join(th([(math.sin(a*math.pi/6)*30, -math.cos(a*math.pi/6)*30), (math.sin(a*math.pi/6)*34, -math.cos(a*math.pi/6)*34)], 2.5) for a in range(12)) + th([(0, 0), (0, -24)], 4) + th([(0, 0), (16, 8)], 4) + dot(0, 0, 3)
def alarm(): return circ(-22, -34, 10, RED) + circ(22, -34, 10, RED) + clock() + th([(-20, 40), (-28, 50)], 4) + th([(20, 40), (28, 50)], 4)
def phone(torch=False):
    b = R(-26, -46, 52, 92, '#2b2f45', 10) + R(-21, -36, 42, 68, '#9ad4f0' if not torch else '#fff6c0', 4) + circ(0, 40, 3, '#fff6e0')
    return b
def phonetimer(): return phone() + th([(0, -10), (0, 2), (8, 8)], 3) + circ(0, 0, 14, 'none')
def torch(): return R(-42, -14, 60, 28, '#e8593b', 8) + poly([(18, -18), (38, -26), (38, 26), (18, 18)], '#f6c744') + el(38, 0, 6, 26, '#fff6c0')
def stopwatch(): return circ(0, 4, 32, '#fff6e0') + R(-6, -42, 12, 10, STEEL, 2) + th([(0, 4), (0, -18)], 3.5) + th([(0, 4), (12, 10)], 3.5)
def calc(): return R(-28, -40, 56, 80, '#4b5368', 6) + R(-21, -32, 42, 16, '#bfe3c5', 2) + ''.join(R(-21+i*15, -8+j*16, 12, 11, '#d9dfe8', 2) for i in range(3) for j in range(4))
def thermo(): return R(-58, -7, 110, 14, '#f3fbfe', 7) + circ(-58, 0, 12, RED) + th([(-56, 0), (24, 0)], 5, RED) + R(34, -5, 14, 10, '#4b5368', 3)
def tapem(): return R(-44, -26, 88, 52, '#f6d97a', 10) + circ(0, 0, 14, '#fff6e0') + th([(30, 26), (30, 16)], 2.5)
def magnifier(): return circ(-10, -10, 26, '#e6f5fb') + line([(8, 8), (40, 40)], 8)
def book(c='#7b5ea7'): return R(-42, -32, 84, 64, c, 4) + R(-36, -26, 72, 52, '#fff6e0', 2) + th([(-36, 0), (36, 0)], 1.5)
def books(): return g(book('#4aa3df'), 0, 14, .9) + g(book('#e8593b'), 4, -14, .9)
def newspaper(): return rot(R(-52, -40, 104, 80, '#e9e4d6', 2) + ''.join(th([(-44, -22+i*12), (-8, -22+i*12)], 2, '#7a7a7a') + th([(0, -22+i*12), (44, -22+i*12)], 2, '#7a7a7a') for i in range(5)) + R(-44, -34, 40, 8, '#4b5368', 1), -4)
def cloth(c='#f4a6b8'): return P('M-46,-26 Q0,-40 46,-26 L40,26 Q0,40 -40,26Z', c) + th([(-30, -6), (30, -6)], 2, '#fff') + th([(-30, 10), (30, 10)], 2, '#fff')
def towel(): return cloth('#bfe3f5')
def foil(): return P('M-44,10 L-28,-28 L-6,-14 L16,-34 L40,-8 L46,20 L10,32 L-24,28Z', '#e4e8ec') + th([(-18, 4), (10, -6), (24, 14)], 2, '#a9b4be')
def bubblewrap(): return R(-46, -32, 92, 64, '#e6f5fb', 6) + ''.join(circ(-34+i*17, -20+j*20, 7, '#f3fbfe') for i in range(5) for j in range(3))
def thermocol(): return R(-44, -30, 88, 60, '#f3f3f0', 4) + ''.join(dot(-32+i*16, -16+j*16, 2.2, '#c7c7c0') for i in range(5) for j in range(3))
def sweater(): return P('M-30,-36 L30,-36 L52,-8 L38,6 L30,-4 L30,38 L-30,38 L-30,-4 L-38,6 L-52,-8Z', '#d96b5b') + th([(-30, 30), (30, 30)], 3, '#a84a3d') + th([(-12, -36), (0, -26), (12, -36)], 3)
def quilt(): return R(-46, -34, 92, 68, '#9ad4f0', 6) + ''.join(R(-46+i*23, -34+j*22.7, 23, 22.7, ['#f6c744', '#f4a6b8', '#9ad4f0'][(i+j) % 3], 0) for i in range(4) for j in range(3))
def steelplate(): return plate()
def woodboard(): return R(-50, -32, 100, 64, WOOD, 6) + th([(-40, -10), (30, -14)], 2, BRN) + th([(-30, 10), (40, 8)], 2, BRN)
def ice(n=3): return ''.join(rot(R(-17+i*0, -17, 34, 34, '#d6f0fb', 6) + th([(-10, -8), (-4, -12)], 3, '#fff'), r) if False else '' for i in range(0)) 
def icecubes(n=3):
    pos = [(-26, 8), (22, -4), (4, 24), (-4, -22)][:n]
    return ''.join(g(R(-17, -17, 34, 34, '#d6f0fb', 6) + th([(-10, -8), (-4, -12)], 3, '#fff'), x, y, 1, a) for (x, y), a in zip(pos, (-10, 12, 4, -6)))
def spoon(c=STEEL, l=46): return el(-l+10, 0, 16, 11, c) + R(-l+22, -4, 2*l-34, 8, c, 4)
def woodspoon(): return spoon(WOOD)
def tspoon(): return spoon(STEEL, 34)
def lid(): return circ(0, 0, 34, '#e8593b') + circ(0, 0, 24, '#f2897a')
def tile(): return R(-36, -36, 72, 72, '#e8e0d0', 3) + th([(-36, 0), (36, 0)], 1.5, '#b7ad98') + th([(0, -36), (0, 36)], 1.5, '#b7ad98')
def hanger(): return P('M-60,34 L0,-6 L60,34Z', 'none') + th([(0, -6), (0, -20), (8, -30), (0, -38), (-8, -30)], 4)
def peg(): return R(-6, -26, 12, 52, WOOD, 3) + th([(0, -26), (0, 6)], 2)
def pegs(): return rot(peg(), -20, 0, 0) + g(peg(), 22, 4, 1, 10)
def coins(n=4): return ''.join(coin_at(x, y) for x, y in ((-26, -8), (-6, 12), (14, -10), (30, 10), (-10, -18), (4, 24), (36, -14), (-34, 14), (20, 22), (-18, 28))[:n])
def coin_at(x, y): return g(circ(0, 0, 14, '#d9b24a') + circ(0, 0, 8, 'none'), x, y)
def coins4(): return coins(4)
def coins10(): return coins(10)
def sockball(): return circ(0, 0, 26, '#f4a6b8') + th([(-18, -10), (16, -14)], 3, '#fff') + th([(-22, 4), (22, 0)], 3, '#fff')
def bottlewater(): return bottle(GLASS, BLU, WATER, 90, 34)
def scale(): return R(-46, -8, 92, 36, '#4b5368', 8) + R(-34, -34, 68, 26, STEEL, 6) + R(-14, 4, 28, 12, '#bfe3c5', 2)
def tubeclear(): return line([(-50, 10), (-10, -24), (40, -10), (52, 20)], 14) + line([(-50, 10), (-10, -24), (40, -10), (52, 20)], 8, 'stroke="#e6f5fb"')
def straw(c='#e8593b'): return R(-50, -4, 100, 8, c, 3)
def straws(): return rot(straw(), -8) + rot(straw(BLU), 8, 0, 12)
def foodcolour(): return R(-12, -26, 24, 40, '#fff', 5) + R(-14, -34, 28, 10, RED, 3) + el(0, 2, 8, 10, RED)
def cd(): return circ(0, 0, 42, '#d9dfe8') + circ(0, 0, 38, 'none') + circ(0, 0, 12, '#fff6e0') + th([(-22, -26), (4, -34)], 5, '#bfe3f5') + th([(14, 20), (30, 4)], 5, '#f4a6b8')
def bulb(coil=False):
    b = circ(0, -8, 28, '#fff6c0') + R(-14, 16, 28, 26, '#a9b4be', 4) + th([(-14, 26), (14, 26)], 2) + th([(-14, 34), (14, 34)], 2)
    return b + (th([(-12, 18), (-10, -2), (-4, 8), (0, -6), (6, 8), (10, -2), (12, 18)], 3, '#e8593b') if coil else '')
def cfl(): return R(-14, 22, 28, 20, '#a9b4be', 4) + ''.join(P(f'M{x},24 L{x},-26 Q{x},-40 {x+10},-26 L{x+10},24Z', '#f4f1d8') for x in (-22, 0)) + R(-24, 20, 48, 8, '#a9b4be', 2)
def ledb(): return circ(0, -10, 26, '#fffdf2') + R(-14, 14, 28, 26, '#d9dfe8', 4) + th([(-12, -10), (0, 2), (12, -10)], 3, '#e8c13a')
def comb(): return R(-46, -14, 92, 16, '#e8593b', 3) + ''.join(R(-44+i*7, 2, 4, 20, '#e8593b', 1) for i in range(13))
def balloon(): return el(0, -8, 28, 34, '#e8593b') + P('M-5,26 L5,26 L0,34Z', '#e8593b') + th([(0, 34), (6, 48), (-4, 58)], 2.5)
def woolcloth(): return cloth('#c9a0dc')
def bits(): return ''.join(R(x, y, 9, 7, '#fff', 1) for x, y in ((-30, -8), (-8, 10), (14, -12), (28, 8), (-14, -20), (4, 0)))
def clay(c='#c9a0dc'): return P('M-36,20 Q-44,-14 -8,-24 Q30,-34 40,-4 Q50,24 10,28Z', c)
def beads(): return ''.join(circ(x, y, 7, c) for (x, y), c in zip(((-24, -6), (-6, 8), (14, -10), (30, 6), (-14, -20), (6, 22)), (RED, BLU, YEL, GRN, '#f4a6b8', ORG)))
def toothpicks(): return rot(R(-40, -2, 80, 4, '#e3c58a', 2), -10) + rot(R(-40, -2, 80, 4, '#e3c58a', 2), 10) + rot(R(-40, -2, 80, 4, '#e3c58a', 2), 30)
def flags(): return ''.join(th([(x, 30), (x, -20)], 3) + poly([(x, -20), (x+22, -12), (x, -4)], c) for x, c in ((-28, RED), (0, YEL), (28, GRN)))
def shoebox(): return poly([(-50, -14), (0, -34), (52, -14), (0, 6)], '#c58a52') + poly([(-50, -14), (0, 6), (0, 40), (-50, 20)], '#a9794a') + poly([(0, 6), (52, -14), (52, 20), (0, 40)], '#b78454')
def tissuerol(): return R(-24, -36, 48, 72, '#c58a52', 6) + el(0, -36, 24, 8, '#a9794a') + el(0, -36, 14, 4, '#fff6e0')
def clearsheet(): return rot(R(-46, -30, 92, 60, '#e6f5fb', 3), -5) + th([(-34, -16), (-10, -22)], 4, '#fff')
def net(): return R(-44, -32, 88, 64, '#f3fbfe', 3) + ''.join(th([(-44, -32+i*10.6), (44, -32+i*10.6)], 1.3, '#7e8a96') for i in range(1, 6)) + ''.join(th([(-44+i*11, -32), (-44+i*11, 32)], 1.3, '#7e8a96') for i in range(1, 8))
def strainer(): return circ(0, -6, 30, '#f3fbfe') + ''.join(th([(-26, -6+i*8), (26, -6+i*8)], 1.3, '#7e8a96') for i in range(-2, 3)) + R(-5, 24, 10, 28, STEEL, 3)
def feather(): return P('M-44,24 Q-34,-40 38,-34 Q30,26 -44,24Z', '#d9c8f0') + th([(-44, 24), (30, -26)], 3)
def cardframe(): return R(-46, -34, 92, 68, '#fff6e0', 3) + R(-26, -16, 52, 32, '#d9dfe8', 2)
def bangle(c=YEL): return circ(0, 0, 32, c) + circ(0, 0, 22, '#fff6e0')
def hairclip(): return R(-36, -8, 72, 16, '#e8593b', 8) + th([(-30, 0), (30, 0)], 2.5, '#fff')
def watchstrap(): return R(-50, -12, 100, 24, '#4b5368', 6) + circ(30, 0, 5, '#fff6e0') + circ(10, 0, 5, '#fff6e0')
def plant():
    return P('M-24,8 L24,8 L18,44 L-18,44Z', '#d6784a') + R(-28, 0, 56, 12, '#e08a5a', 3) + th([(0, 0), (0, -30)], 4, GRN) + el(-16, -24, 16, 8, GRN, -30) + el(16, -34, 16, 8, GRN, 30) + el(0, -48, 8, 14, GRN, 0)
def veg(): return P('M-34,0 Q0,-22 34,-4 Q16,20 -34,0Z', '#e8593b') + P('M-40,-6 L-30,-14 L-26,-2Z', GRN)
def cards(n=6): return ''.join(g(R(-20, -28, 40, 56, '#fff', 4) + th([(-12, -14), (12, -14)], 2, '#9aa8b4') + th([(-12, 0), (12, 0)], 2, '#9aa8b4'), -50 + i*20 if n > 1 else 0, (i % 2) * 8 - 4, 1, (-8 + i * 4)) for i in range(n))
def cards6(): return cards(5)
def cards12(): return cards(5)
def sgn(c, s): return R(-22, -28, 44, 36, c, 4) + th([(0, 8), (0, 38)], 4)
def signs(): return g(sgn(GRN, ''), -34, 0) + g(sgn(YEL, ''), 0, 0) + g(sgn(RED, ''), 34, 0)
def numcards(): return ''.join(g(R(-14, -20, 28, 40, '#fff', 3) + th([(-6, -8), (6, -8), (-6, 8), (6, 8)], 0), -34 + i*34, 0, 1, (-6, 4, -2)[i]) + g(circ(0, 0, 4, INK), -34 + i*34, 0) for i in range(3))
def strips(n=8): return ''.join(R(-50+(i % 2)*10, -34+i*(68//max(n-1, 1)), 70, 7, ['#ffeaa8', '#cfeccf', '#d4e6ff', '#fcd5e0'][i % 4], 1) for i in range(n))
def strips14(): return strips(8)
def dnastrip(): return R(-50, -10, 100, 22, '#fff', 2) + ''.join(th([(-38+i*19, -10), (-38+i*19, 12)], 1.5) for i in range(5)) + text(-44, 7, 'A  C  G  T  A', 's', 'start').replace('class="s"', 'style="font:700 14px sans-serif;fill:#1f2440"')
def codetable(): return R(-40, -40, 80, 80, '#fff', 3) + ''.join(th([(-32, -24+i*12), (32, -24+i*12)], 2, '#9aa8b4') for i in range(6)) + th([(0, -34), (0, 34)], 2, '#9aa8b4')
def urad(): return seeds('#2b2f45', 14, 40)
def rice(): return pile('#fffdf2', 40, '#cfc7b0')
def lakedraw(): return R(-46, -34, 92, 68, '#fff', 3) + el(0, 6, 30, 16, BLU) + th([(-36, -22), (-20, -26), (-6, -20)], 2.5, GRN)
def worldmap(): return R(-50, -36, 100, 72, '#bfe3f5', 3) + P('M-34,-16 Q-24,-26 -10,-18 Q-14,0 -24,8 Q-34,-2 -34,-16Z', '#8ac775') + P('M6,-22 Q30,-26 40,-8 Q26,4 12,-4Z', '#8ac775') + P('M10,10 Q22,8 24,22 Q14,28 10,10Z', '#8ac775')
def atlas(): return book('#2f8f9d') + circ(0, 0, 14, '#8ac775')
def protractor(): return P('M-48,22 A48,48 0 0 1 48,22 Z', '#e6f5fb') + ''.join(th([(math.cos(a)*40-0, 22-math.sin(a)*40), (math.cos(a)*48, 22-math.sin(a)*48)], 1.8) for a in [i*math.pi/12 for i in range(1, 12)])
def setsq(): return poly([(-40, 30), (40, 30), (-40, -30)], '#f6c1d0') + poly([(-28, 20), (16, 20), (-28, -8)], '#fff6e0')
def band(c='#e8593b'): return circ(0, 0, 26, 'none') + P('M-36,0 Q-36,-18 0,-18 Q36,-18 36,0 Q36,18 0,18 Q-36,18 -36,0Z', 'none').replace('class="o"', f'class="o" style="stroke:{c};stroke-width:7"')
def bands(): return g(band('#e8593b'), -4, -16) + g(band('#4aa3df'), 6, 2) + g(band('#f6c744'), -2, 20)
def ring(): return circ(0, 0, 24, YEL) + circ(0, 0, 14, '#fff6e0')
def loop(): return P('M-40,0 Q-40,-24 0,-24 Q40,-24 40,0 Q40,24 0,24 Q-40,24 -40,0Z', 'none')
def chalk(): return rot(R(-30, -7, 60, 14, '#fff', 3), -20)
def paperctr(): return circ(0, 0, 44, '#fff') + th([(0, -44), (0, 44)], 1.5, '#cfd6dc') + th([(-44, 0), (44, 0)], 1.5, '#cfd6dc')
def plateb(): return circ(0, 0, 46, '#fff6e0') + circ(0, 0, 32, '#f3e3a5')
def spinner(): return P('M-26,-12 L26,-12 L0,34Z', '#e8593b') + R(-4, -42, 8, 30, '#8a5a34', 2) + th([(-26, -12), (26, -12)], 4)
def lattu(): return el(0, 4, 30, 22, '#e8593b') + R(-5, -34, 10, 20, '#f6c744', 3) + th([(-26, 4), (26, 4)], 3) + th([(0, 26), (0, 38)], 4)
def flagtooth(): return th([(0, 30), (0, -30)], 4) + poly([(0, -30), (28, -22), (0, -14)], RED)
def widestraw(): return straw('#bfe3f5') + straw('#bfe3f5')
def penbarrel(): return R(-36, -6, 72, 12, '#4b5368', 4) + R(-36, -6, 12, 12, '#d9dfe8', 2)
def pepper(): return seeds('#2b2f45', 20, 30).replace('rx="7"', 'rx="3"')
def pepperp(): return pile('#3a3a3a', 34)
def ravaP(): return pile('#f0d28a', 40)
def turmeric(): return pile(YEL, 40)
def tealeavesP(): return pile('#7b4f2c', 36)
def funnel(): return poly([(-30, -30), (30, -30), (6, 8), (-6, 8)], '#e6f5fb') + R(-6, 8, 12, 24, '#e6f5fb', 2)
def mustard(): return pile('#d9a838', 38)
def zipbag(): return R(-30, -40, 60, 80, '#eaf6fb', 6) + th([(-30, -26), (30, -26)], 3, BLU)
def zipbags(): return g(zipbag(), -12, 0, 1, -6) + g(zipbag(), 6, 4, 1, 3) + g(zipbag(), 20, -2, 1, 10)
def masking(): return tape()
def glowsticker(): return poly([(0, -30), (9, -9), (30, -9), (13, 5), (19, 28), (0, 14), (-19, 28), (-13, 5), (-30, -9), (-9, -9)], '#d4f5a8')
def soapbowl(): return bowl('#e8f0f5', '#cfeaf5', 40, 28) + circ(-14, -12, 6, '#fff') + circ(8, -14, 5, '#fff')
def dishliq(): return bottle(GLASS, GRN, '#7ed0a0', 80, 30)
def bigbox(): return plbox('#f2e3c6', '#e9d9a8', 120, 70)
def pinp(): return th([(0, 20), (0, -14)], 3) + circ(0, -20, 8, RED)

# ---- the sets: (unit, slot) -> [(object function, label)]
S = {}
def sset(u, k, *items): S[f'{u}__{k}'] = items
K = 'sci.changes.kitchen-science.L5'
sset(K, 'flow.e1', (chapati, 'chapati'), (zipbags, '5 zip bags'), (saltb, 'salt'), (bowl_water, 'water'), (lambda: bottle(GLASS, '#e8c13a', '#e8c9a0'), 'vinegar'), (lemon, 'lemon'), (spoon, 'spoon'), (marker, 'marker'), (pencil, 'pencil'), (tray, 'tray'))
sset(K, 'flow.e2', (apple_bowl, 'grated apple'), (lambda: bowl('#e8f0f5', '#f3ecc8', 40, 28), 'mashed potato'), (lambda: bowl('#e8f0f5', '#fffdf2', 40, 28) + dot(-10, -10, 2.5, '#6b4a2a') + dot(6, -7, 2.5, '#6b4a2a') + dot(16, -11, 2.5, '#6b4a2a'), 'curd and jeera'), (katori, '3 katoris', 3), (tspoon, '3 spoons', 3), (cloth, 'cloth'), (lambda: glass(WATER), 'water'), (pencil, 'pencil'))
sset(K, 'flow.a1', (turmeric, 'turmeric'), (lambda: glass(None), '2 glasses', 2), (lambda: bottle(GLASS, '#e8c13a', '#f0d060', 90), 'oil'), (jug, 'water jug'), (tspoon, '2 spoons', 2), (paper, 'white paper'), (pencil, 'pencil'))
sset(K, 'flow.a2', (lambda: jar(None), '2 jars', 2), (jug, 'water'), (lambda: bottle(GLASS, '#e8c13a', '#f0d060', 90), 'oil'), (curd_bowl, 'curd'), (spoon, 'spoon'), (phonetimer, 'phone timer'))
sset(K, 'flow.a3', (mint, 'mint leaves'), (sweets, 'mint sweets'), (lambda: cup(WATER, None, False), 'water'), (pencil, 'pencil'), (paper, 'paper'))
sset(K, 'flow.p1', (milk, 'milk'), (curd_bowl, 'curd'), (lambda: cup(STEEL, None, True), '2 cups, lids', 2), (bowl_water, 'water'), (spoon, 'spoon'), (pencil, 'pencil'), (paper, 'paper'))
sset(K, 'flow.ch1', (currylf, 'curry leaves'), (shoebox, 'shoe box'), (blackpaper, 'black paper'), (clearsheet, 'clear sheet'), (plate, '3 plates', 3), (tape, 'tape'), (ruler, 'ruler'), (pencil, 'pencil'), (paper, 'paper'))

D = 'sci.day-night-seasons.rhythms-of-nature.L5'
sset(D, 'flow.e1', (thermo, 'thermometer'), (ruler, 'ruler'), (notebook, 'notebook'), (pencil, 'pencil'), (clock, 'clock'), (gpaper, 'graph paper'))
sset(D, 'flow.a1', (clock, 'clock'), (pencil, 'pencil'), (notebook, 'notebook'), (lambda: rot(R(-60, -14, 120, 28, '#fff', 2) + th([(-50, 0), (50, 0)], 2, '#9aa8b4'), 0), 'paper strip'))
sset(D, 'flow.a2', (paperctr, 'paper circle'), (plateb, 'plate'), (cpencils, 'colours'), (notebook, 'notebook'))
sset(D, 'flow.a3', (pencil, 'pencil'), (paper, 'paper'), (worldmap, 'world map'), (atlas, 'atlas'))
sset(D, 'flow.p1', (notebook, 'notebook'), (pencil, 'pencil'), (cpencils, 'colours'), (ruler, 'ruler'), (plant, 'plant'))
sset(D, 'flow.ch1', (lambda: bottle(GLASS, None, None, 100, 44), 'bottle'), (pinp, 'pin'), (lambda: tray(), 'tray'), (jug, 'water jug'), (marker, 'marker'), (tape, 'tape'), (clock, 'clock'))

H = 'sci.energy.heat.L5'
sset(H, 'flow.e1', (steelplate, 'steel plate'), (woodboard, 'wooden board'), (towel, 'towel'), (lambda: icecubes(3), '3 ice cubes'), (plate, 'plate'), (clock, 'clock'), (slips, 'paper slips'), (pencil, 'pencil'))
sset(H, 'flow.e2', (bowl_water, '3 bowls', 3), (icecubes, 'ice'), (jug, 'water jug'), (towel, 'towel'), (clock, 'clock'))
sset(H, 'flow.a1', (lambda: spoon(STEEL), 'steel spoon'), (woodspoon, 'wooden spoon'), (lid, 'plastic lid'), (lambda: glass(None), 'glass tumbler'), (tile, 'tile'), (foil, 'foil'), (cloth, 'cloth'), (thermocol, 'thermocol'), (slips, 'paper slips'), (pencil, 'pencil'))
sset(H, 'flow.a2', (sweater, 'woollen sweater'), (quilt, 'quilt'), (bubblewrap, 'bubble wrap'), (thermocol, 'thermocol'), (ruler, 'ruler'), (book, 'heavy book'))
sset(H, 'flow.p1', (paper, 'paper'), (pencil, 'pencil'), (ruler, 'ruler'), (tapem, 'tape measure'), (phone, 'phone'))
sset(H, 'flow.ch1', (icecubes, '2 ice cubes'), (katori, 'steel katori'), (plate, 'plate'), (dabba, 'steel dabba'), (plbox, 'plastic box'), (bigbox, 'box with lid'), (newspaper, 'newspaper'), (cloth, 'cloth'), (foil, 'foil'), (bubblewrap, 'bubble wrap'), (thermocol, 'thermocol'), (clock, 'clock'))

R5 = 'sci.forces.direction-and-size.L5'
sset(R5, 'flow.e1', (bands, '3 rubber bands'), (ring, 'ring'), (tape, 'paper tape'), (pen, 'pen'), (ruler, 'ruler'), (loop, 'thread loop'), (protractor, 'protractor'), (setsq, 'set square'), (paper, 'paper'))
sset(R5, 'flow.e2', (bands, '3 rubber bands'), (ring, 'ring'), (lambda: poly([(-40, 30), (40, 30), (0, -36)], '#fff'), 'paper triangle'), (tape, 'paper tape'), (pen, 'pen'), (ruler, 'ruler'), (protractor, 'protractor'), (setsq, 'set square'))
sset(R5, 'flow.a1', (tile, 'floor tile'), (tapem, 'tape measure'), (chalk, 'chalk'), (tape, 'paper tape'), (string, 'string'), (paper, 'paper'), (pencil, 'pencil'))
sset(R5, 'flow.a2', (gpaper, 'squared paper'), (ruler, 'ruler'), (protractor, 'protractor'), (setsq, 'set square'), (pencil, 'pencil'))
sset(R5, 'flow.a3', (gpaper, 'squared paper'), (ruler, 'ruler'), (protractor, 'protractor'), (setsq, 'set square'), (pencil, 'pencil'))
sset(R5, 'flow.a4', (cards12, '12 paper cards'), (pencil, 'pencil'))
sset(R5, 'flow.p1', (gpaper, 'squared paper'), (ruler, 'ruler'), (pencil, 'pencil'), (phone, 'phone compass'), (tapem, 'tape measure'))
sset(R5, 'flow.ch1', (thread, 'thread'), (lambda: cup('#e6f5fb', None, False, 56), 'plastic cup'), (lambda: glass(None, .5, 40, 60), 'measuring cup'), (band, 'rubber band'), (ruler, 'ruler'), (pen, 'pen'), (paper, 'paper'))

F = 'sci.frontiers.synthetic-life.L5'
sset(F, 'flow.e1', (flourbag, 'wheat flour'), (jug, 'water'), (saltb, 'salt'), (lambda: bottle(GLASS, '#e8c13a', '#f0d060', 90), 'oil'), (lambda: R(-46, -12, 92, 24, WOOD, 12), 'rolling pin'), (woodboard, 'board'), (lambda: katori(), 'small bowls', 2), (phonetimer, 'phone timer'))
sset(F, 'flow.e2', (paper, '2 printed pages', 2), (scissors, 'scissors'), (pen, 'pen'), (stopwatch, 'stopwatch'))
sset(F, 'flow.a1', (cards6, '6 paper cards'), (paper, 'paper'), (pen, 'pen'), (signs, '3 signs'))
sset(F, 'flow.a2', (paper, 'ruled paper'), (pen, 'pen'), (numcards, 'number cards'))
sset(F, 'flow.p1', (newspaper, 'newspaper'), (notebook, 'notebook'), (cpens, 'coloured pens'), (ruler, 'ruler'))
sset(F, 'flow.c1', (paper, 'paper'), (pencil, 'pencils'), (cpens, 'coloured pens'), (lakedraw, 'drawing of lake'))

M = 'sci.genetics.mutations.L5'
sset(M, 'flow.e1', (strips14, '14 paper strips'), (pencil, 'pencil'), (eraser, 'eraser'), (phonetimer, 'phone timer'), (paper, 'paper'))
sset(M, 'flow.a1', (rice, 'white rice'), (lambda: pile('#2b2f45', 40), 'black urad dal'), (lambda: cloth('#fff'), 'white cloth'), (lambda: cloth('#2b2f45'), 'black cloth'), (phonetimer, 'timer'), (bowl, 'bowl'), (pencil, 'pencil'), (paper, 'paper'))
sset(M, 'flow.a2', (gpaper, 'squared paper'), (bowl, '2 bowls', 2), (slips, 'paper slips'), (lambda: pencil(RED), 'red pencil'), (pencil, 'pencil'))
sset(M, 'flow.a3', (dnastrip, 'letter strip'), (codetable, 'code table'), (pencil, 'pencil'), (eraser, 'eraser'))
sset(M, 'flow.p1', (moong, 'moong seeds'), (plate, 'steel plate'), (paper, 'kitchen tissue'), (ruler, 'ruler'), (pencil, 'pencil'), (paper, 'paper'))
sset(M, 'flow.ch1', (strips14, 'paper strips'), (pencil, 'pencil'), (phonetimer, 'phone timer'), (paper, 'paper'))

N = 'sci.mind.thinking-without-brains.L5'
sset(N, 'flow.e1', (moong, 'green moong'), (plbox, '2 plastic boxes', 2), (paper, 'tissue paper'), (pen, 'pen'), (cloth, 'cloth'), (bowl, 'steel bowl'), (plate, 'plate'), (ruler, 'ruler'), (pencil, 'pencil'), (tape, 'tape'), (books, 'books'))
sset(N, 'flow.a1', (notebook, 'notebook'), (pencil, 'pencil'), (plant, 'potted plant'), (veg, 'vegetable'), (phone, 'phone'))
sset(N, 'flow.a2', (paper, 'A4 paper'), (pencil, 'pencil'), (thread, 'sewing thread'), (ruler, 'ruler'), (lambda: g(circ(-30, 0, 12, RED) + circ(0, 0, 12, BLU) + circ(30, 0, 12, GRN), 0, 0), '3 buttons'), (eraser, 'eraser'))
sset(N, 'flow.a3', (bangle, 'bangle'), (hairclip, 'hair clip'), (watchstrap, 'watch strap'), (alarm, 'alarm clock'), (pencil, 'pencil'), (paper, 'paper'))
sset(N, 'flow.p1', (mustard, 'mustard seeds'), (lambda: plbox(GLASS, None, 90, 30), '2 shallow lids', 2), (paper, 'kitchen tissue'), (ruler, 'ruler'), (pencil, 'pencil'), (paper, 'paper'), (cardframe, 'plain card'))
sset(N, 'flow.ch1', (paper, 'A4 paper'), (string, 'string'), (ruler, 'ruler'), (tape, 'tape'), (scissors, 'scissors'), (lambda: g(circ(-34, -10, 11, RED) + circ(0, -10, 11, BLU) + circ(34, -10, 11, GRN) + circ(-34, 20, 11, YEL) + circ(0, 20, 11, ORG) + circ(34, 20, 11, '#c9a0dc'), 0, 0), '6 buttons'), (pencil, 'pencil'))

Sp = 'sci.motion.spinning.L5'
sset(Sp, 'flow.e1', (hanger, 'clothes hanger'), (pegs, 'clothes pegs'), (ruler, 'ruler'), (marker, 'marker'), (tape, 'masking tape'), (paper, 'paper'), (pencil, 'pencil'))
sset(Sp, 'flow.a1', (ruler, 'ruler'), (coins4, '4 coins'), (tape, 'tape'), (clock, 'clock'))
sset(Sp, 'flow.a2', (bottlewater, '2 water bottles', 2), (notebook, 'notebook'), (pencil, 'pencil'))
sset(Sp, 'flow.a3', (sockball, 'sock ball'), (string, 'string'), (penbarrel, 'pen barrel'), (notebook, 'notebook'), (pencil, 'pencil'))
sset(Sp, 'flow.p1', (notebook, 'notebook'), (ruler, 'ruler'), (pencil, 'pencil'))
sset(Sp, 'flow.ch1', (ruler, 'ruler'), (pencil, 'pencil'), (coins10, '10 coins'), (tape, 'tape'), (lambda: cup('#fff', None, False, 44), 'paper cup'), (thread, 'thread'), (tomatoes, '2 tomatoes'), (lemons, '2 lemons'), (scale, 'kitchen scale'))

E = 'sci.states.expanding-when-hot.L4'
sset(E, 'flow.e1', (lambda: bottle(GLASS, None, WATER, 90, 40), '2 plastic bottles', 2), (straws, '2 straws'), (dough, 'atta dough'), (foodcolour, 'food colour'), (tray, '2 trays', 2), (jug, 'jug'), (cloth, 'cloth'), (marker, 'marker'), (ruler, 'ruler'), (tape, 'paper tape'), (clock, 'clock'), (icecubes, 'ice cubes'))
sset(E, 'flow.e2', (moong, '30 moong seeds'), (bowl, '3 steel bowls', 3), (lambda: plate(), 'lid'), (ruler, 'ruler'), (tray, 'flat tray'), (jug, 'jug of water'), (paper, 'paper'), (pencil, 'pencil'))
sset(E, 'flow.a1', (plate, 'steel plate'), (moong, 'moong seeds'), (ruler, 'ruler'), (paper, 'paper'), (pencil, 'pencil'))
sset(E, 'flow.a2', (notebook, 'notebook'), (pencil, 'pencil'), (tapem, 'measuring tape'), (ruler, 'ruler'))
sset(E, 'flow.a3', (paper, 'plain paper'), (newspaper, 'newspaper'), (ruler, 'ruler'), (scissors, 'scissors'), (pencil, 'pencil'), (glue, 'glue'), (tape, 'tape'))
sset(E, 'flow.p1', (lambda: bottle(GLASS, None, WATER, 90, 40), 'plastic bottle'), (straw, 'straw'), (dough, 'atta dough'), (tape, 'paper tape'), (marker, 'marker'), (gpaper, 'squared paper'), (ruler, 'ruler'), (clock, 'clock'))
sset(E, 'flow.ch1', (lambda: bottle(GLASS, None, WATER, 70, 34), '2 small bottles', 2), (straws, 'thin straws'), (dough, 'atta dough'), (foodcolour, 'food colour'), (tape, 'paper tape'), (ruler, 'ruler'), (tubeclear, 'clear tube'), (books, 'books'))

Pl = 'sci.states.plasma.L4'
sset(Pl, 'flow.e1', (cd, 'old CD'), (torch, 'torch'), (cfl, 'CFL bulb'), (ledb, 'LED bulb'), (pencil, 'pencil'), (cpencils, 'colours'), (paper, 'paper'))
sset(Pl, 'flow.e2', (comb, 'plastic comb'), (ruler, 'ruler'), (pen, 'pen'), (woolcloth, 'woollen cloth'), (bits, 'paper bits'), (plate, 'plate'), (cloth, 'dry cloth'), (balloon, 'balloon'))
sset(Pl, 'flow.a1', (clay, 'clay'), (beads, 'beads'), (toothpicks, 'toothpicks'), (straws, 'straws'), (thread, 'thread'), (flags, 'paper flags'), (paper, 'paper'), (pencil, 'pencil'))
sset(Pl, 'flow.a2', (notebook, 'notebook'), (pencil, 'pencil'), (torch, 'torch'))
sset(Pl, 'flow.a3', (cpencils, 'colours'), (ruler, 'ruler'), (paper, 'paper'))
sset(Pl, 'flow.p1', (cd, 'old CD'), (notebook, 'notebook'), (cpencils, 'colours'), (gpaper, 'squared paper'), (ruler, 'ruler'))
sset(Pl, 'flow.ch1', (shoebox, 'shoe box'), (tissuerol, 'tissue roll'), (cd, 'old CD'), (tape, 'tape'), (scissors, 'scissors'), (blackpaper, 'black paper'), (marker, 'black marker'), (cpencils, 'colours'))

L = 'sci.the-very-small.light-wave-or-packet.L4'
sset(L, 'flow.e1', (phone, 'phone torch'), (foil, 'kitchen foil'), (pinp, 'pin'), (tape, 'sticky tape'), (cloth, '3 thin cloths', 3), (ruler, 'ruler'), (pencil, 'pencil'), (paper, 'paper'))
sset(L, 'flow.a1', (paper, 'paper'), (pencil, 'pencil'), (cardframe, 'white card'))
sset(L, 'flow.a2', (bangle, 'steel bangle'), (plate, 'rimmed plate'), (jug, 'water jug'), (dishliq, 'dish liquid'), (torch, 'torch'), (cd, 'old CD'))
sset(L, 'flow.a3', (gpaper, 'gridded paper'), (tray, 'rimmed tray'), (lambda: bowl('#e8f0f5', '#fffdf2', 40, 28), 'rice'), (pencil, 'pencil'), (paper, 'paper'))
sset(L, 'flow.p1', (notebook, 'notebook'), (pencil, 'pencil'), (cloth, '3 thin cloths', 3), (phone, 'phone torch'), (bangle, 'bangle'), (soapbowl, 'soapy water'), (glowsticker, 'glow sticker'), (calc, 'calculator'))
sset(L, 'flow.ch1', (phone, 'phone torch'), (foil, 'foil'), (pinp, 'pin'), (cloth, 'thin cloths'), (net, 'fine net'), (strainer, 'tea strainer'), (feather, 'feather'), (cardframe, 'card frame'), (scissors, 'scissors'), (tape, 'tape'), (paper, 'paper'), (pencil, 'pencil'))

I = 'sci.weather.ice-ages.L5'
sset(I, 'flow.e1', (tumbler, 'tall tumbler'), (ruler, 'ruler'), (mustard, 'mustard seeds'), (tealeavesP, 'tea leaves'), (pepperp, 'black pepper'), (jug, 'jug of water'), (spoon, 'steel spoon'), (paper, 'paper'), (pencil, 'pencil'))
sset(I, 'flow.a1', (lambda: bottle(GLASS, None, None, 100, 44), 'plastic bottle'), (ravaP, 'rava'), (lambda: pile('#e9d9a8', 40), 'atta'), (tealeavesP, 'tea leaves'), (turmeric, 'turmeric'), (funnel, 'paper funnel'), (ruler, 'ruler'), (tspoon, 'teaspoon'))
sset(I, 'flow.a2', (paper, 'paper'), (pencil, 'pencil'), (calc, 'calculator'))
sset(I, 'flow.a3', (spinner, 'spinning top'), (thread, 'string'), (lattu, 'lattu'), (flagtooth, 'paper flag'), (tray, 'steel tray'), (phone, 'phone'))
sset(I, 'flow.a4', (tray, 'shallow tray'), (lambda: clay('#9a6b4a'), 'clay'), (dough, 'atta dough'), (ruler, 'ruler'), (cup, 'cup'), (spoon, 'spoon'), (jug, 'jug of water'))
sset(I, 'flow.p1', (lambda: R(-30, -38, 60, 76, '#fff', 3), '4 white cards', 4), (tape, 'clear tape'), (magnifier, 'magnifier'), (marker, 'marker'))
sset(I, 'flow.ch1', (lambda: g(dough('#e8593b'), -26, 14, .55) + g(dough('#f6c744'), 26, 14, .55) + g(dough('#5fae4a'), 0, -16, .55), '3 coloured doughs'), (plbox, 'container'), (widestraw, 'wide straws'), (penbarrel, 'pen barrel'), (pencil, 'pencil'), (ruler, 'ruler'))

def layout(items):
    n = len(items); cols = 3 if n <= 3 else 4 if n <= 8 else 4
    if n in (5, 6): cols = 3
    rows = math.ceil(n / cols); cw, ch = 800 / cols, 560 / rows
    sc = min(cw / 170, (ch - 40) / 105, 1.8)
    b = ''
    for i, it in enumerate(items):
        fn, lab = it[0], it[1]; cnt = it[2] if len(it) > 2 else 1
        r, c = divmod(i, cols)
        inrow = min(cols, n - r * cols)
        x = (800 - inrow * cw) / 2 + (c + .5) * cw; y = 20 + (r + .5) * ch - 14
        s = sc * (0.72 if cnt > 1 else 1)
        body = ''.join(g(fn(), (k - (cnt - 1) / 2) * 44 if cnt > 1 else 0, (k % 2) * 8 if cnt > 1 else 0) for k in range(cnt))
        b += g(body, x, y, s) + text(x, y + 62 * sc + 10, lab, 's')
    return b

def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    for k, items in S.items():
        open(os.path.join(outdir, k + '.svg'), 'w').write(wrap(layout(items)))
    print(len(S), 'svgs')

if __name__ == '__main__': build(sys.argv[1])

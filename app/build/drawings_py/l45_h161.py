"""Code-drawn kits for the opening picture of experiments, activities, projects and challenges (Science units, Level 4):
each is a flat-lay of the things the activity needs, laid out on a table. Run: python3 app/build/drawings_py/l45_h161.py <out dir>
writes <unit id>__flow.<id>.svg; render with render_svg.js, then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, g, INK

STEEL, RED, BLUE, GREEN, YEL, ORG, BROWN, WHITE, GREY = '#c9ced8', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#f28c28', '#a9794a', '#ffffff', '#8f8f98'
def rect(x, y, w, h, f, r=6, rot=0, extra=''):
    t = f' transform="rotate({rot} {x + w / 2} {y + h / 2})"' if rot else ''
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"{t} {extra}/>'
def path(d, f='none', w=None):
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, w=2.5, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def spread(n, one, dx=22, dy=0):
    k = min(1, 3 / n)
    return ''.join(g(one(i), (i - (n - 1) / 2) * dx * k, (i - (n - 1) / 2) * dy * k, k) for i in range(n))

def paper(n=1):
    b = ''
    for i, (dx, rot) in enumerate(((-6, -7), (6, 5))[:2 if n != 1 else 2]):
        b += g(rect(-45, -52, 90, 104, WHITE, 3) + ''.join(thin(-33, y, 33, y, 1.8, '#9bb7d4') for y in range(-34, 40, 14)), dx, 0, 1, rot)
    return b
def notebook(n=1):
    return rect(-48, -52, 96, 104, BLUE) + rect(-36, -44, 80, 88, WHITE, 3) + ''.join(thin(-28, y, 36, y, 1.8, '#9bb7d4') for y in range(-26, 40, 14)) + ''.join(dot(-48, y, 4, INK) for y in range(-40, 50, 16))
def pencil(n=2):
    def one(i):
        c = (YEL, ORG, GREEN, BLUE)[i % 4]
        return g(rect(-62, -7, 100, 14, c, 2) + poly([(38, -7), (60, 0), (38, 7)], '#f2d3a0') + poly([(54, -2.5), (60, 0), (54, 2.5)], INK) + rect(-62, -7, 14, 14, '#e9a0b0', 2), 0, 0, 1, -18)
    return spread(max(1, n), one, 0, 22)
def cpencil(n=3):
    cols = (RED, BLUE, GREEN, YEL)
    return ''.join(g(rect(-60, -6, 96, 12, cols[i], 2) + poly([(36, -6), (56, 0), (36, 6)], '#f2d3a0') + poly([(50, -2), (56, 0), (50, 2)], cols[i]), 0, (i - 1.5) * 22, 1, -12) for i in range(4))
def pen(n=1):
    return g(rect(-55, -9, 85, 18, INK, 5) + rect(30, -7, 28, 14, '#2d7be5', 4) + poly([(58, -4), (68, 0), (58, 4)], '#2d7be5'), 0, 0, 1, -20)
def ruler(n=1):
    b = rect(-56, -15, 112, 30, '#f3dc86', 3)
    for i in range(12): b += thin(-50 + i * 9, -15, -50 + i * 9, -15 + (13 if i % 5 == 0 else 8), 2)
    return g(b, 0, 0, 1, -8)
def tapemeasure(n=1):
    return circ(-8, 0, 34, '#f6c744') + circ(-8, 0, 12, '#fff6e0') + rect(14, 16, 50, 14, '#f6c744', 2, 0) + ''.join(thin(20 + i * 8, 16, 20 + i * 8, 22, 1.8) for i in range(5))
def tape(n=1):
    return circ(0, 0, 40, '#f4d58a') + circ(0, 0, 18, '#fff6e0') + path('M30,28 L62,40 L58,26 Z', '#f4d58a')
def scissors(n=1):
    return g(el(-30, -22, 18, 12, RED, 0) + el(-30, 22, 18, 12, RED, 0) + poly([(-14, -16), (62, 10), (58, 18), (-14, 4)], STEEL) + poly([(-14, 16), (62, -10), (58, -18), (-14, -4)], '#e2e5ec') + dot(-8, 0, 4), 0, 0, 1, -10)
def string(n=1):
    b = circ(-12, 0, 36, '#e0c08a')
    for r in (10, 20, 28): b += f'<ellipse cx="-12" cy="0" rx="{r + 6}" ry="{r}" fill="none" stroke="{INK}" stroke-width="2" opacity=".5"/>'
    return b + path('M22,16 Q50,24 66,44', 'none', 3)
def rband(n=1):
    return ''.join(f'<ellipse class="o" cx="0" cy="{(i - (n - 1) / 2) * 16}" rx="50" ry="22" fill="none" style="stroke:{ORG};stroke-width:7"/>' for i in range(max(1, min(n, 3))))
def notes(n=3):
    cols = ('#ffd95a', '#ff9bb0', '#8fd3f4', '#b7e08a')
    return ''.join(rect(-40 + (i % 2) * 36 - 6, -42 + (i // 2) * 40 + 4, 48, 40, cols[i % 4], 2, (-5, 4, 3, -4)[i % 4]) for i in range(4))
def phone(n=1):
    return rect(-32, -54, 64, 108, INK, 12) + rect(-26, -42, 52, 80, '#cfe8f8', 4) + circ(0, -4, 18, WHITE) + thin(0, -4, 0, -16, 3) + thin(0, -4, 9, 2, 3) + dot(0, 46, 4, '#8f8f98')
def clock(n=1):
    return circ(0, 0, 44, WHITE) + ''.join(thin(40 * math.sin(math.radians(a)), -40 * math.cos(math.radians(a)), 33 * math.sin(math.radians(a)), -33 * math.cos(math.radians(a)), 3) for a in range(0, 360, 90)) + thin(0, 0, 0, -28, 4) + thin(0, 0, 18, 8, 4) + dot(0, 0, 4)
def thermo(n=1):
    def one(i):
        return g(rect(-5, -52, 10, 80, WHITE, 5) + rect(-2.5, -20, 5, 48, RED, 2) + circ(0, 34, 12, RED) + ''.join(thin(5, y, 11, y, 2) for y in range(-44, 20, 12)), 0, 0)
    return spread(max(1, min(n, 5)), one, 34)
def calc(n=1):
    b = rect(-34, -50, 68, 100, '#4b5563', 8) + rect(-26, -42, 52, 20, '#cfe8c8', 3)
    for r in range(4):
        for c in range(3): b += rect(-26 + c * 19, -14 + r * 15, 14, 10, '#e5e7eb' if c < 2 else ORG, 2, 0, 'style="stroke-width:2"')
    return b
def lens(n=1):
    return g(circ(0, 0, 32, '#d9f0fb') + f'<circle cx="0" cy="0" r="32" fill="none" stroke="#7a5a2a" stroke-width="8"/>' + rect(26, -6, 46, 12, '#7a5a2a', 5, 0), -10, 0, 1, 42)
def scale(n=1):
    return path('M-62,50 L62,50 L54,0 L-54,0 Z', '#6fb4e8') + rect(-48, -18, 96, 18, STEEL, 4) + circ(0, 24, 14, WHITE) + thin(0, 24, 6, 17, 2.5)
def ice(n=3):
    return ''.join(rect(-50 + (i % 3) * 36, -30 + (i // 3) * 36 + (i % 2) * 6, 34, 34, '#d6f0fb', 6, (-6, 5, -3, 4, -5, 3)[i]) + thin(-42 + (i % 3) * 36, -22 + (i // 3) * 36, -36 + (i % 3) * 36, -26 + (i // 3) * 36, 2.5, WHITE) for i in range(max(2, min(n, 6))))
def balloon(n=1):
    return el(0, -10, 36, 44, '#e8593b') + poly([(-5, 32), (5, 32), (0, 40)], '#e8593b') + path('M0,40 Q-10,50 4,58 Q12,64 0,72', 'none', 2.5)
def marble(n=1):
    return circ(0, 0, 26, '#8fd3f4') + path('M-12,-6 Q0,-18 12,-6', 'none', 3) + dot(-8, -10, 5, WHITE)
def ball(n=1):
    return circ(0, 0, 44, '#e8593b') + path('M-44,0 Q0,24 44,0', 'none', 3.5) + path('M0,-44 Q-24,0 0,44', 'none', 3.5)
def dough(n=1):
    return path('M-52,24 Q-62,-20 -20,-34 Q10,-52 40,-30 Q66,-10 52,26 Q0,44 -52,24 Z', '#fff0c8')
def heap(col, specks):
    def f(n=1):
        b = path('M-62,36 Q-40,36 -26,-8 Q0,-48 26,-8 Q40,36 62,36 Z', col)
        for i, (x, y) in enumerate(((-20, 22), (0, 8), (18, 24), (-6, 28), (30, 30), (-34, 31), (6, -12))): b += dot(x, y, 3.2, specks)
        return b
    return f
def seeds(n=1):
    b = path('M-62,36 Q-40,36 -26,-8 Q0,-48 26,-8 Q40,36 62,36 Z', '#9bbf5a')
    for x, y in ((-20, 22), (0, 8), (18, 24), (-6, 28), (30, 30), (-34, 31), (6, -12), (-14, 6), (12, 16)): b += el(x, y, 6, 4, '#5a7d2a', x * 3)
    return b
def soil(n=1): return heap('#6b4a30', '#4a321f')(1)
def plant(n=1):
    return path('M-30,10 L30,10 L22,52 L-22,52 Z', '#d9805a') + rect(-34, 0, 68, 14, '#c26f4a', 3) + thin(0, 2, 0, -30, 5, '#4f8a2e') + el(-22, -30, 24, 12, '#5fae4a', -30) + el(22, -38, 24, 12, '#5fae4a', 30) + el(0, -52, 12, 20, '#7bc24f', 0)
def potato(n=1):
    return el(0, 0, 46, 32, '#b98a58', -12) + ''.join(dot(x, y, 3, '#6b4a30') for x, y in ((-18, -6), (10, 8), (24, -8), (-4, 14)))
def fruit(n=1):
    return circ(-24, 0, 30, '#f6c744') + path('M-24,-30 Q-18,-40 -10,-36', 'none', 3) + circ(32, 10, 24, ORG) + circ(32, 10, 24, 'none') + thin(32, -14, 36, -22, 4, '#4f8a2e')
def magnet(n=1):
    return path('M-40,50 L-40,-4 A40,40 0 0 1 40,-4 L40,50 L16,50 L16,-4 A16,16 0 0 0 -16,-4 L-16,50 Z', RED) + rect(-40, 34, 24, 16, WHITE, 0) + rect(16, 34, 24, 16, WHITE, 0)
def torch(n=1):
    return g(rect(-56, -14, 74, 28, '#4b5563', 6) + poly([(18, -14), (50, -26), (50, 26), (18, 14)], '#6b7280') + poly([(50, -22), (50, 22), (66, 30), (66, -30)], '#ffe28a') + rect(-30, -14, 10, 28, YEL, 0), 0, 0, 1, -8)
def cells(n=2):
    return rect(-62, -22, 124, 44, '#4b5563', 6) + circ(-34, 0, 14, '#e8c15a') + circ(34, 0, 14, '#e8c15a') + thin(-34, -5, -34, 5, 3) + thin(-39, 0, -29, 0, 3) + thin(30, 0, 38, 0, 3) + path('M-62,-8 L-76,-8 M62,8 L76,8', 'none', 3)
def bulb(n=1):
    return path('M-20,18 Q-40,-8 -22,-30 Q0,-52 22,-30 Q40,-8 20,18 Z', '#fff2a8') + rect(-16, 16, 32, 20, STEEL, 3) + thin(-8, 20, -6, -10, 2) + thin(8, 20, 6, -10, 2) + thin(-6, -10, 6, -10, 2.5)
def wire(n=1):
    return f'<path class="o n" d="M-62,20 Q-30,-40 0,10 T62,-20" style="stroke:{RED};stroke-width:6"/>' + dot(-62, 20, 6) + dot(62, -20, 6)
def croc(n=1):
    return g(poly([(-40, -14), (30, -22), (30, 22), (-40, 14)], GREY) + poly([(30, -22), (56, -8), (56, 8), (30, 22)], STEEL) + path('M-40,0 Q-64,10 -70,34', 'none', 5), 0, 0)
def switch(n=1):
    return rect(-50, 8, 100, 30, '#b9a47a', 4) + circ(-30, 8, 8, STEEL) + circ(30, 8, 8, STEEL) + thin(-30, 8, 20, -32, 7, STEEL)
def foil(n=1):
    return path('M-60,30 L-48,-36 L-20,-44 L10,-34 L40,-46 L62,-30 L56,34 L20,42 L-18,34 Z', '#e4e8ee') + path('M-30,-10 L-10,-24 L8,-4 L30,-20', 'none', 2) + path('M-20,14 L4,6 L24,24', 'none', 2)
def bowl(n=1):
    def one(i):
        return path('M-52,-8 L52,-8 Q48,40 0,40 Q-48,40 -52,-8 Z', STEEL) + el(0, -8, 52, 10, '#e2e5ec')
    return spread(max(1, min(n, 5)), one, 24, 4) if n > 1 else one(0)
def plate(n=1):
    def one(i): return el(0, 0, 64, 34, STEEL) + el(0, 0, 44, 20, '#e2e5ec')
    return spread(max(1, min(n, 5)), one, 8, 16) if n > 1 else one(0)
def cup(n=1):
    def one(i): return path('M-28,-36 L28,-36 L22,40 L-22,40 Z', '#bfe3f5') + path('M-27,-8 L27,-8 L22,40 L-22,40 Z', '#8fd3f4') + el(0, -36, 28, 6, '#e6f6fc')
    return spread(max(1, min(n, 5)), one, 54) if n > 1 else one(0)
def bottle(n=1):
    def one(i): return path('M-22,-10 Q-22,-26 -9,-32 L-9,-52 L9,-52 L9,-32 Q22,-26 22,-10 L22,48 L-22,48 Z', '#bfe3f5') + rect(-11, -62, 22, 12, BLUE, 2) + rect(-22, 8, 44, 40, '#8fd3f4', 0)
    return spread(max(1, min(n, 5)), one, 48) if n > 1 else one(0)
def jug(n=1):
    return path('M-30,-40 L30,-40 L36,40 L-36,40 Z', '#cfe8f8') + path('M30,-26 Q62,-26 56,4 Q50,26 34,22', 'none', 6) + rect(-34, -4, 68, 44, '#8fd3f4', 0) + el(0, -40, 30, 6, '#e6f6fc')
def spoon(n=1):
    return g(el(48, 0, 22, 14, STEEL) + rect(-62, -4, 90, 8, STEEL, 4), 0, 0, 1, -20)
def coin(n=3):
    def one(i): return circ(0, 0, 24, '#e8c15a') + circ(0, 0, 17, 'none') + thin(-6, -2, 0, -9, 3) + thin(0, -9, 0, 9, 3)
    return ''.join(g(one(i), (-30, 20, -6, 34)[i % 4], (-14, -16, 20, 14)[i % 4]) for i in range(max(2, min(n, 4))))
def cloth(n=1):
    return path('M-60,-30 Q-30,-44 0,-30 T60,-30 L56,26 Q28,42 0,26 T-56,26 Z', '#d96f9c') + path('M-40,-20 Q-30,-10 -40,0 M-10,-20 Q0,-8 -8,6', 'none', 2)
def lid(n=1):
    return el(0, 0, 50, 24, '#4aa3df') + el(0, -4, 42, 16, '#79bdeb')
def box(n=1):
    return poly([(-56, -20), (56, -20), (70, -40), (-42, -40)], '#d9b27a') + rect(-56, -20, 112, 62, '#c99a5b', 2)
def bag(n=1):
    return path('M-34,-44 L34,-44 L44,44 L-44,44 Z', '#e6f6fc') + path('M-22,-44 Q0,-70 22,-44', 'none', 4) + path('M-22,-8 L22,-8', 'none', 2)
def books(n=3):
    b = ''
    for i, (c, w) in enumerate(((BLUE, 100), (RED, 88), (GREEN, 96))): b += rect(-w / 2, 22 - i * 24, w, 22, c, 3) + thin(-w / 2 + 8, 33 - i * 24, w / 2 - 8, 33 - i * 24, 2, WHITE)
    return b
def die(n=1):
    b = rect(-30, -30, 60, 60, WHITE, 8)
    for x, y in ((-14, -14), (14, -14), (0, 0), (-14, 14), (14, 14)): b += dot(x, y, 5)
    return b
def beads(n=1):
    cols = (RED, BLUE, YEL, GREEN)
    return ''.join(circ(-40 + (i % 4) * 26, -22 + (i // 4) * 26, 11, cols[i % 4]) for i in range(8))
def soap(n=1): return rect(-46, -24, 92, 48, '#ffd0e0', 14) + el(0, -8, 24, 6, '#ffeef5')
def sponge(n=1):
    b = rect(-48, -30, 96, 60, YEL, 10)
    for x, y in ((-26, -10), (-2, 6), (20, -8), (32, 12), (-24, 14)): b += el(x, y, 6, 5, '#b8860b')
    return b
def comb(n=1):
    return rect(-56, -14, 112, 18, '#5a6b8c', 3) + ''.join(thin(-52 + i * 8, 4, -52 + i * 8, 28, 3.5, '#5a6b8c') for i in range(14))
def sieve(n=1):
    return path('M-44,-8 L44,-8 Q40,38 0,38 Q-40,38 -44,-8 Z', '#e2e5ec') + el(0, -8, 44, 8, '#f1f3f6') + rect(40, -10, 44, 8, STEEL, 3) + ''.join(dot(-24 + c * 12, 8 + r * 10, 2) for r in range(2) for c in range(5))
def hook(n=1):
    return path('M-6,-50 L-6,10 Q-6,40 -30,34 Q-44,28 -34,14', 'none', 8)
def toy(n=1):
    return circ(0, 14, 34, '#c28a5c') + circ(0, -34, 24, '#c28a5c') + circ(-18, -54, 10, '#c28a5c') + circ(18, -54, 10, '#c28a5c') + circ(-9, -36, 3, INK) + circ(9, -36, 3, INK) + circ(-44, 6, 12, '#c28a5c') + circ(44, 6, 12, '#c28a5c')
def pin(n=1):
    return ''.join(g(el(0, -12, 18, 7, RED) + poly([(-5, -8), (5, -8), (1, 28), (-1, 28)], STEEL), (i - (max(1, min(n, 3)) - 1) / 2) * 44, 0) for i in range(max(1, min(n, 3))))
def clip(n=1):
    return ''.join(g(path('M-26,8 L-26,-24 Q-26,-34 -16,-34 Q-6,-34 -6,-24 L-6,26 Q-6,36 4,36 Q14,36 14,26 L14,-12', 'none', 6), (i - (max(1, min(n, 3)) - 1) / 2) * 52, 0, 1, 0) for i in range(max(1, min(n, 3))))
def liquid(n=1):
    return path('M-30,-40 L30,-40 L26,44 L-26,44 Z', '#e6f6fc') + path('M-28,-4 L28,-4 L26,44 L-26,44 Z', '#fffdf5') + el(0, -40, 30, 6, WHITE)

DRAW = dict(
    bag=bag, ball=ball, balloon=balloon, beads=beads, books=books, bottle=bottle, bowl=bowl, box=box, bulb=bulb, calc=calc, cells=cells, clip=clip, clock=clock, cloth=cloth, coin=coin, comb=comb, cpencil=cpencil, croc=croc, cup=cup, die=die, dough=dough, foil=foil, fruit=fruit, hook=hook, ice=ice, jug=jug, lens=lens, lid=lid, liquid=liquid, magnet=magnet, marble=marble, notebook=notebook, notes=notes, paper=paper, pen=pen, pencil=pencil, phone=phone, pin=pin, plant=plant, plate=plate, potato=potato, rband=rband, ruler=ruler, scale=scale, scissors=scissors, seeds=seeds, sieve=sieve, soap=soap, soil=soil, sponge=sponge, spoon=spoon, string=string, switch=switch, tape=tape, tapemeasure=tapemeasure, thermo=thermo, torch=torch, toy=toy, wire=wire,
    salt=heap('#fafafa', '#c9ced8'), whiteheap=heap('#f1ead6', '#c8b98e'),
)


def kit(spec):
    items = [(k, int(n) if n else 0) for k, _, n in (tok.partition(':') for tok in spec.split())]
    cols = len(items) if len(items) <= 2 else 3 if len(items) <= 6 else 4
    rows = -(-len(items) // cols)
    cw, ch = 740 / cols, 520 / rows
    s = min(cw / 140, ch / 125, 1.8)
    body = '<rect x="30" y="40" width="740" height="520" rx="26" fill="#f1d9a8" stroke="#1f2440" stroke-width="4"/>'
    for i, (k, n) in enumerate(items):
        r, c = divmod(i, cols)
        x = 400 - len(items[r * cols:(r + 1) * cols]) * cw / 2 + cw * (c + .5)
        body += g(DRAW[k](n) if n else DRAW[k](), x, 40 + ch * (r + .5), s)
    return wrap(body)

KITS = {
    'sci.electricity.electrical-safety.L4__flow.e1': 'pencil:2 foil bulb plate lid cup tape salt',
    'sci.electricity.electrical-safety.L4__flow.a1': 'paper',
    'sci.electricity.electrical-safety.L4__flow.a3': 'paper',
    'sci.electricity.electrical-safety.L4__flow.a4': 'toy pencil paper',
    'sci.electricity.electrical-safety.L4__flow.ch1': 'box paper notes torch',
    'sci.electricity.simple-circuits.L4__flow.c1': 'cells bulb wire switch paper pencil',
    'sci.electricity.static-and-charge.L4__flow.c1': 'cloth foil clock',
    'sci.electricity.switches.L4__flow.e1': 'cells wire bulb croc pin clip foil',
    'sci.electricity.switches.L4__flow.a1': 'foil tape cells',
    'sci.electricity.switches.L4__flow.a2': 'box lid foil tape wire croc cells bulb',
    'sci.electricity.switches.L4__flow.a3': 'cup:5 bowl pencil paper',
    'sci.electricity.switches.L4__flow.p1': 'paper pencil cpencil torch toy cells',
    'sci.electricity.switches.L4__flow.ch1': 'bowl cup bottle lid foil tape jug plate cloth',
    'sci.energy.energy-around-us.L4__flow.c1': 'paper cpencil calc',
    'sci.energy.energy-in-living-things.L4__flow.e1': 'seeds plate:3 box paper ruler lid spoon pen',
    'sci.energy.energy-in-living-things.L4__flow.e2': 'clock paper pencil',
    'sci.energy.energy-in-living-things.L4__flow.e3': 'bottle balloon:3 spoon whiteheap string ruler pen',
    'sci.energy.energy-in-living-things.L4__flow.a1': 'paper pencil cpencil',
    'sci.energy.energy-in-living-things.L4__flow.a2': 'bag:3 paper pencil',
    'sci.energy.energy-in-living-things.L4__flow.a3': 'seeds plate bowl:3 paper',
    'sci.energy.energy-in-living-things.L4__flow.p1': 'plant paper clip:2 pencil notebook',
    'sci.energy.energy-in-living-things.L4__flow.ch1': 'box paper cloth torch cells plate seeds scissors',
    'sci.energy.heat-moves.L4__flow.c1': 'lid paper tape scissors thermo pencil',
    'sci.energy.heat-moves.L4__flow.c2': 'jug:2 cup ice:4 bag:2 spoon coin thermo clock pencil paper',
    'sci.energy.heat.L4__flow.e1': 'thermo:2 cup:2 liquid bowl spoon plate',
    'sci.energy.heat.L4__flow.e2': 'bowl ice:5 plate thermo spoon',
    'sci.energy.heat.L4__flow.e3': 'thermo cup ice:4 bowl spoon',
    'sci.energy.heat.L4__flow.a1': 'balloon string tapemeasure thermo',
    'sci.energy.heat.L4__flow.a3': 'thermo:2 cloth rband:2 bottle clock',
    'sci.energy.heat.L4__flow.a4': 'seeds pin bowl spoon cloth thermo scale',
    'sci.energy.heat.L4__flow.p1': 'plate box:2 whiteheap soil thermo:2 notebook',
    'sci.energy.heat.L4__flow.c1': 'box lid thermo wire cloth clock',
    'sci.energy.stored-energy.L4__flow.c1': 'ball tapemeasure ruler tape paper pencil',
    'sci.energy.transfers.L4__flow.e1': 'cup marble books ruler scissors',
    'sci.energy.transfers.L4__flow.e2': 'string tape paper',
    'sci.energy.transfers.L4__flow.a1': 'coin torch ball dough fruit',
    'sci.energy.transfers.L4__flow.a2': 'cup:2 paper cpencil:2 ruler',
    'sci.energy.transfers.L4__flow.a3': 'coin ruler',
    'sci.energy.transfers.L4__flow.p1': 'paper pencil cpencil',
    'sci.energy.transfers.L4__flow.c1': 'box coin bottle lid marble plate scissors',
    'sci.environment.caring.L4__flow.e1': 'plant cup plate bowl cloth paper pen clock phone',
    'sci.environment.caring.L4__flow.a1': 'paper pencil',
    'sci.environment.caring.L4__flow.a2': 'paper pencil',
    'sci.environment.caring.L4__flow.a3': 'paper pencil',
    'sci.environment.caring.L4__flow.a4': 'paper pencil clock phone',
    'sci.environment.caring.L4__flow.p1': 'cup soil seeds plant paper pencil',
    'sci.environment.caring.L4__flow.ch1': 'cup:2 soil cloth plant paper bag pencil:2',
    'sci.environment.conservation.L4__flow.e1': 'cup bowl pen spoon plate paper seeds',
    'sci.environment.conservation.L4__flow.e2': 'bowl:4 cup paper cloth seeds salt',
    'sci.environment.conservation.L4__flow.e3': 'bottle:4 cup:4 cloth soil whiteheap',
    'sci.environment.conservation.L4__flow.a1': 'paper phone',
    'sci.environment.conservation.L4__flow.a2': 'box jug pen ruler plate',
    'sci.environment.conservation.L4__flow.a3': 'seeds fruit sieve paper cloth pencil lid',
    'sci.environment.conservation.L4__flow.a5': 'plant clock phone paper pencil',
    'sci.environment.conservation.L4__flow.p1': 'seeds plate:5 bowl pen notes:5',
    'sci.environment.conservation.L4__flow.c1': 'box bottle paper cup plate',
    'sci.environment.pollution.L4__flow.a3': 'paper pencil',
    'sci.environment.pollution.L4__flow.c1': 'plate spoon liquid box foil scissors clock',
    'sci.evolution.family-tree-of-life.L4__flow.a2': 'box paper pencil scissors notes:4',
    'sci.evolution.family-tree-of-life.L4__flow.a3': 'paper pencil phone calc',
    'sci.evolution.family-tree-of-life.L4__flow.ch1': 'paper pencil cpencil ruler string',
    'sci.evolution.fossils-and-extinction.L4__flow.e1': 'sponge scissors cup salt spoon plate',
    'sci.evolution.fossils-and-extinction.L4__flow.a1': 'whiteheap salt plate',
    'sci.evolution.fossils-and-extinction.L4__flow.a2': 'cup seeds notes paper spoon',
    'sci.evolution.fossils-and-extinction.L4__flow.a3': 'paper pencil lens',
    'sci.evolution.fossils-and-extinction.L4__flow.a4': 'paper pencil cpencil',
    'sci.evolution.fossils-and-extinction.L4__flow.a5': 'ball string tapemeasure ruler notes:5 paper pen',
    'sci.evolution.fossils-and-extinction.L4__flow.p1': 'bowl lid soil plant paper bag spoon',
    'sci.evolution.fossils-and-extinction.L4__flow.ch1': 'paper cloth spoon whiteheap box',
    'sci.evolution.human-origins.L4__flow.e1': 'seeds bowl:2 plate cloth paper pencil',
    'sci.evolution.human-origins.L4__flow.a1': 'cup seeds whiteheap beads paper spoon notes:2',
    'sci.evolution.human-origins.L4__flow.a2': 'plate cup:2 whiteheap ruler tapemeasure paper pencil cloth',
    'sci.evolution.human-origins.L4__flow.a3': 'soap spoon pencil paper',
    'sci.evolution.human-origins.L4__flow.a5': 'notes paper',
    'sci.evolution.human-origins.L4__flow.ch1': 'spoon lid string dough plate bag seeds scissors',
    'sci.evolution.inheritance.L4__flow.e1': 'seeds bag ruler notebook pencil coin plate',
    'sci.evolution.inheritance.L4__flow.e2': 'coin plate notebook pencil seeds',
    'sci.evolution.inheritance.L4__flow.a2': 'notes cup:2 bowl:2 pencil paper',
    'sci.evolution.inheritance.L4__flow.a3': 'seeds ruler plate pencil paper',
    'sci.evolution.inheritance.L4__flow.a4': 'cpencil pen paper ruler',
    'sci.evolution.inheritance.L4__flow.p1': 'seeds plate:2 lid paper cloth box ruler',
    'sci.evolution.inheritance.L4__flow.ch1': 'notebook cpencil:3 pencil',
    'sci.evolution.natural-selection.L4__flow.e1': 'paper cloth scissors pencil cup phone clock',
    'sci.evolution.natural-selection.L4__flow.a1': 'calc notebook paper pencil ruler',
    'sci.evolution.natural-selection.L4__flow.a3': 'beads die bowl paper pencil',
    'sci.evolution.natural-selection.L4__flow.p1': 'notebook pencil cpencil ruler',
    'sci.evolution.story-of-life.L4__flow.e1': 'notes:5 paper pencil:2 pen phone',
    'sci.evolution.story-of-life.L4__flow.a1': 'string notes paper tape tapemeasure ruler pen pencil',
    'sci.evolution.story-of-life.L4__flow.a2': 'spoon cup paper pencil',
    'sci.evolution.story-of-life.L4__flow.a3': 'paper pencil cpencil notes',
    'sci.evolution.story-of-life.L4__flow.p1': 'liquid spoon cup bowl cloth lid pen paper notes notebook pencil',
    'sci.evolution.story-of-life.L4__flow.ch1': 'paper clip:2 tapemeasure pencil notebook',
    'sci.food.balanced-diet.L4__flow.c1': 'paper pencil cloth plate notes',
    'sci.food.food-safety.L4__flow.e1': 'cup:4 bag whiteheap spoon jug bowl rband:4 tape',
    'sci.food.food-safety.L4__flow.e2': 'potato bag:4 lid spoon tape',
    'sci.food.food-safety.L4__flow.e3': 'fruit plate:3 spoon salt whiteheap cloth books clock',
    'sci.food.food-safety.L4__flow.a1': 'bag:5 cup paper pencil lens calc',
    'sci.food.food-safety.L4__flow.a2': 'bowl:3 plate spoon liquid whiteheap potato',
    'sci.food.food-safety.L4__flow.a3': 'paper cpencil notes:5',
    'sci.food.food-safety.L4__flow.a4': 'paper tape pencil notes beads thermo',
    'sci.food.food-safety.L4__flow.p1': 'liquid bowl cup spoon pen notes',
    'sci.food.food-safety.L4__flow.c1': 'bowl box lid foil cup spoon ice plate',
    'sci.food.food-safety.L4__flow.c2': 'paper pencil notes',
    'sci.food.nutrients.L4__flow.c1': 'scale bag notes calc',
    'sci.forces.air-water-resistance.L4__flow.e1': 'bottle whiteheap rband:2 string jug:2 salt ruler',
    'sci.forces.air-water-resistance.L4__flow.e2': 'bag string tape dough ruler scissors phone',
    'sci.forces.air-water-resistance.L4__flow.a1': 'paper',
    'sci.forces.air-water-resistance.L4__flow.a3': 'cup fruit salt spoon cloth',
    'sci.forces.air-water-resistance.L4__flow.a4': 'dough scale phone plate cloth',
    'sci.forces.air-water-resistance.L4__flow.p1': 'bowl cup spoon notebook ruler foil',
    'sci.forces.air-water-resistance.L4__flow.ch1': 'paper foil bowl cloth pencil',
    'sci.forces.balanced-forces.L4__flow.e2': 'rband bottle:3 string hook ruler',
    'sci.forces.balanced-forces.L4__flow.a1': 'paper bag',
    'sci.forces.balanced-forces.L4__flow.a2': 'fruit clock phone',
    'sci.forces.balanced-forces.L4__flow.a3': 'paper phone tape',
    'sci.forces.balanced-forces.L4__flow.a4': 'pencil clock phone cloth',
    'sci.forces.balanced-forces.L4__flow.a5': 'paper cup string tape hook potato',
    'sci.forces.balanced-forces.L4__flow.p1': 'soil spoon seeds ruler paper notebook pencil',
    'sci.forces.balanced-forces.L4__flow.ch1': 'paper tape books:2 cloth bag cup ruler scissors',
    'sci.forces.direction-and-size.L4__flow.e1': 'rband:3 clip string ruler books paper',
    'sci.forces.direction-and-size.L4__flow.e2': 'bag books string rband:2 ruler tapemeasure paper pencil',
    'sci.forces.direction-and-size.L4__flow.a1': 'tape pen books',
    'sci.forces.direction-and-size.L4__flow.a2': 'box ruler',
    'sci.forces.direction-and-size.L4__flow.a3': 'bowl lid string cloth',
    'sci.forces.direction-and-size.L4__flow.a4': 'paper scissors ruler books pencil',
    'sci.forces.direction-and-size.L4__flow.p1': 'spoon seeds paper cloth plate books pencil ruler',
    'sci.forces.direction-and-size.L4__flow.ch1': 'bowl lid tape cloth paper pencil',
    'sci.forces.everyday-forces.L4__flow.e1': 'paper notebook lid bowl scissors tape phone tapemeasure ruler',
    'sci.forces.everyday-forces.L4__flow.e2': 'scale books:3 paper pencil',
    'sci.forces.everyday-forces.L4__flow.e3': 'magnet clip box scissors ruler paper pencil',
    'sci.forces.everyday-forces.L4__flow.a1': 'paper pencil bag ruler',
    'sci.forces.everyday-forces.L4__flow.a2': 'string pencil bottle:2 books:2',
    'sci.forces.everyday-forces.L4__flow.a3': 'bowl plate cloth bottle lid coin:5 paper pencil',
    'sci.forces.everyday-forces.L4__flow.a4': 'ruler pencil coin:5 paper',
    'sci.forces.everyday-forces.L4__flow.a5': 'ruler tapemeasure bottle paper pencil',
    'sci.forces.everyday-forces.L4__flow.a6': 'books plate paper tape ruler pencil',
    'sci.forces.everyday-forces.L4__flow.a7': 'balloon cloth paper comb ruler',
    'sci.forces.everyday-forces.L4__flow.p1': 'notebook paper pencil ruler phone',
    'sci.forces.everyday-forces.L4__flow.p2': 'spoon seeds cup paper cloth pen ruler plate pencil',
    'sci.forces.everyday-forces.L4__flow.ch1': 'paper tape books:2 cup bowl ruler pencil',
    'sci.forces.everyday-forces.L4__flow.ch2': 'bag cloth string scissors tape coin phone tapemeasure paper pencil',
    'sci.forces.everyday-forces.L4__flow.ch3': 'foil bowl coin cloth paper pencil',
    'sci.forces.fields.L4__flow.e1': 'clip magnet string tape ruler paper lid spoon',
    'sci.forces.fields.L4__flow.a1': 'phone paper pencil',
    'sci.forces.fields.L4__flow.a2': 'box:5 phone',
    'sci.forces.fields.L4__flow.a3': 'torch phone notebook ruler',
    'sci.forces.fields.L4__flow.p1': 'phone cloth paper pencil',
    'sci.forces.flight.L4__flow.a7': 'paper pencil',
    'sci.forces.flight.L4__flow.c1': 'paper bag string coin:2 tape scissors ruler phone',
    'sci.forces.flight.L4__flow.c2': 'paper clip:2 tape tapemeasure',
    'sci.forces.four-forces.L4__flow.e1': 'comb paper magnet clip ruler pencil',
    'sci.forces.four-forces.L4__flow.e2': 'rband hook bag seeds ruler paper pencil',
    'sci.forces.four-forces.L4__flow.a1': 'notes paper pencil',
    'sci.forces.four-forces.L4__flow.a3': 'tapemeasure string paper tape pen pencil comb',
    'sci.forces.four-forces.L4__flow.a4': 'string tapemeasure ruler pencil paper',
    'sci.forces.four-forces.L4__flow.p1': 'notebook pencil cpencil paper',
    'sci.forces.four-forces.L4__flow.ch1': 'magnet clip string tape books ruler',
    'sci.forces.how-toys-work.L4__flow.e1': 'bottle lid whiteheap books ruler phone',
    'sci.forces.how-toys-work.L4__flow.e2': 'box pencil dough ruler',
    'sci.forces.how-toys-work.L4__flow.a1': 'beads string',
    'sci.forces.how-toys-work.L4__flow.a3': 'paper pencil',
    'sci.forces.how-toys-work.L4__flow.p1': 'spoon dough coin paper pencil',
    'sci.forces.how-toys-work.L4__flow.ch1': 'paper',
    'sci.forces.measuring-forces.L4__flow.e1': 'rband bag whiteheap bottle lid string ruler',
    'sci.forces.measuring-forces.L4__flow.e2': 'coin ruler string cup bottle lid dough seeds bowl:2 plate soap',
    'sci.forces.measuring-forces.L4__flow.a1': 'bag whiteheap seeds notebook',
    'sci.forces.measuring-forces.L4__flow.a3': 'rband bottle lid string pencil cloth ruler',
    'sci.forces.measuring-forces.L4__flow.a4': 'clip magnet scale paper pencil',
    'sci.forces.measuring-forces.L4__flow.a5': 'scale bag books paper pencil',
    'sci.forces.measuring-forces.L4__flow.p1': 'ruler books bag cup string tape',
    'sci.forces.measuring-forces.L4__flow.c1': 'bottle lid rband notebook string books cloth',
    'sci.forces.normal-force.L4__flow.e1': 'beads cloth bag books box tapemeasure paper',
    'sci.forces.normal-force.L4__flow.e2': 'books:2 box bottle:4 ruler pencil paper',
    'sci.forces.normal-force.L4__flow.a1': 'rband:2 ruler',
    'sci.forces.normal-force.L4__flow.a3': 'balloon:2 string tape',
    'sci.forces.normal-force.L4__flow.a4': 'ball dough fruit cup pencil ruler',
    'sci.forces.normal-force.L4__flow.p1': 'notebook pencil',
    'sci.forces.normal-force.L4__flow.ch1': 'paper tape books:2 pencil',
    'sci.forces.simple-machines.L4__flow.c1': 'bottle string rband ruler paper',
    'sci.forces.stretching-springs.L4__flow.e1': 'rband:2 cloth bag phone clock paper pencil',
    'sci.forces.stretching-springs.L4__flow.e2': 'rband:2 bag seeds ruler phone cloth',
    'sci.forces.stretching-springs.L4__flow.a1': 'rband bag seeds hook notebook',
    'sci.forces.stretching-springs.L4__flow.a2': 'rband:4 clock',
    'sci.forces.stretching-springs.L4__flow.a3': 'clip:5 plate paper pencil',
    'sci.forces.stretching-springs.L4__flow.a4': 'tapemeasure paper pencil',
    'sci.forces.stretching-springs.L4__flow.a5': 'seeds bag scale phone clock cloth',
    'sci.forces.stretching-springs.L4__flow.p1': 'ruler books dough scale phone clock',
    'sci.forces.stretching-springs.L4__flow.c1': 'box lid coin rband tape scissors ruler',
    'sci.frontiers.gene-editing.L4__flow.a1': 'notes paper pencil',
    'sci.frontiers.gene-editing.L4__flow.a3': 'paper scissors tape pencil',
    'sci.frontiers.gene-editing.L4__flow.a4': 'paper cpencil',
    'sci.frontiers.gene-editing.L4__flow.p1': 'notebook pencil',
    'sci.frontiers.medicine-of-tomorrow.L4__flow.e1': 'plate:4 bowl ruler paper notes pen',
    'sci.frontiers.medicine-of-tomorrow.L4__flow.e2': 'paper cpencil:2 pencil',
    'sci.frontiers.medicine-of-tomorrow.L4__flow.a1': 'paper notes:5 cpencil:4 die',
    'sci.frontiers.medicine-of-tomorrow.L4__flow.a2': 'notebook paper cpencil:2',
    'sci.frontiers.medicine-of-tomorrow.L4__flow.a3': 'paper ruler cpencil',
    'sci.genetics.dna-and-rna.L4__flow.e2': 'seeds spoon cup clock phone paper pencil',
    'sci.genetics.dna-and-rna.L4__flow.a1': 'cpencil:4 paper pencil',
    'sci.genetics.dna-and-rna.L4__flow.a2': 'paper clip string pencil',
    'sci.genetics.dna-and-rna.L4__flow.a3': 'notes paper pencil',
    'sci.genetics.dna-and-rna.L4__flow.a4': 'torch cells wire pencil paper',
    'sci.genetics.dna-and-rna.L4__flow.p1': 'plant cup:2 bottle ruler notebook pencil',
    'sci.genetics.reading-genomes.L4__flow.a1': 'paper ruler pencil scissors',
    'sci.genetics.reading-genomes.L4__flow.a2': 'pencil paper tape lens',
    'sci.genetics.reading-genomes.L4__flow.a3': 'phone calc paper pencil notebook',
    'sci.genetics.reading-genomes.L4__flow.p1': 'notebook pencil phone lens',
    'sci.genetics.reading-genomes.L4__flow.ch1': 'cpencil paper notes pencil calc',
    'sci.gravity.falling.L4__flow.c1': 'marble ball ruler books:4 cup bowl tape',
    'sci.gravity.orbits.L4__flow.e1': 'coin:2 ruler beads tapemeasure paper notes',
    'sci.gravity.orbits.L4__flow.e2': 'rband cloth bag coin:5 ruler phone',
    'sci.gravity.orbits.L4__flow.a1': 'fruit potato pen paper notes',
    'sci.gravity.orbits.L4__flow.a2': 'calc paper pencil coin:5 ruler',
    'sci.gravity.orbits.L4__flow.a3': 'box pin:2 string pencil paper',
    'sci.gravity.orbits.L4__flow.p1': 'spoon seeds cup:2 paper plate lid pen ruler',
    'sci.gravity.orbits.L4__flow.c1': 'ruler coin tape bowl tapemeasure',
    'sci.gravity.weight-and-mass.L4__flow.e1': 'hook bowl ruler jug plate',
    'sci.gravity.weight-and-mass.L4__flow.e2': 'box scissors pin string pencil tape',
    'sci.gravity.weight-and-mass.L4__flow.e3': 'scale cup:2 spoon whiteheap bag bottle',
    'sci.gravity.weight-and-mass.L4__flow.a1': 'ruler cup:2 bowl hook jug fruit notebook pencil',
    'sci.gravity.weight-and-mass.L4__flow.a2': 'bottle bag cup notebook pencil',
    'sci.gravity.weight-and-mass.L4__flow.a3': 'tapemeasure calc ball',
    'sci.gravity.weight-and-mass.L4__flow.a4': 'bottle lid seeds scale notebook pencil',
    'sci.gravity.weight-and-mass.L4__flow.p1': 'soil cup:2 seeds scale',
    'sci.gravity.weight-and-mass.L4__flow.c1': 'box:5 notebook pencil',
    'sci.habitats.city-nature.L4__flow.e1': 'plate books bowl sieve cup cloth',
    'sci.habitats.city-nature.L4__flow.e2': 'ice:4 plate paper soil clock phone',
    'sci.habitats.city-nature.L4__flow.a1': 'cells torch box paper tape scissors',
    'sci.habitats.city-nature.L4__flow.a2': 'jug paper pencil plate cloth',
    'sci.habitats.city-nature.L4__flow.ch1': 'plate sponge jug ruler tape',
    'sci.habitats.habitats.L4__flow.e1': 'ice:4 plate paper spoon bowl pencil',
    'sci.habitats.habitats.L4__flow.e2': 'seeds bowl:3 lid paper cloth ruler',
    'sci.habitats.habitats.L4__flow.a1': 'paper pencil notebook books lens cloth',
    'sci.habitats.habitats.L4__flow.a2': 'paper cpencil notes:5 pencil',
    'sci.habitats.habitats.L4__flow.a3': 'paper pencil ruler',
    'sci.habitats.habitats.L4__flow.p1': 'plate:2 cup:2 soil cloth spoon paper pencil',
    'sci.habitats.habitats.L4__flow.ch1': 'ice:5 plate:2 box clock phone paper pencil',
    'sci.habitats.lands-and-lives.L4__flow.e1': 'plate cloth rband:2 books spoon cup',
    'sci.habitats.lands-and-lives.L4__flow.a1': 'paper cpencil plate',
    'sci.habitats.lands-and-lives.L4__flow.a2': 'paper notes:5 pencil',
    'sci.habitats.lands-and-lives.L4__flow.a3': 'paper ruler',
    'sci.habitats.lands-and-lives.L4__flow.a4': 'paper ruler cpencil',
    'sci.habitats.lands-and-lives.L4__flow.a5': 'paper cpencil ruler',
    'sci.habitats.lands-and-lives.L4__flow.a6': 'paper plate bowl cpencil',
    'sci.habitats.lands-and-lives.L4__flow.a7': 'paper pencil',
    'sci.habitats.lands-and-lives.L4__flow.a8': 'plate cup:2 soil whiteheap books:2 spoon jug',
    'sci.habitats.lands-and-lives.L4__flow.ch1': 'plate paper cup books',
    'sci.habitats.where-life-lives.L4__flow.e1': 'seeds books paper',
    'sci.habitats.where-life-lives.L4__flow.e2': 'cup spoon salt seeds plant',
    'sci.habitats.where-life-lives.L4__flow.a2': 'paper pencil notebook',
    'sci.habitats.where-life-lives.L4__flow.a3': 'string paper pencil tapemeasure ruler',
    'sci.habitats.where-life-lives.L4__flow.p1': 'cup soil bag cloth jug lens notebook pencil',
    'sci.habitats.where-life-lives.L4__flow.ch1': 'bowl seeds paper pencil',
    'sci.health.diseases-and-medicines.L4__flow.e1': 'paper spoon whiteheap cup ball box lid',
    'sci.health.diseases-and-medicines.L4__flow.e2': 'jug spoon cup plate cloth pencil paper',
    'sci.health.diseases-and-medicines.L4__flow.a1': 'paper pencil box',
    'sci.health.diseases-and-medicines.L4__flow.a2': 'cup bottle plate paper tape cloth',
    'sci.health.diseases-and-medicines.L4__flow.a3': 'paper pencil cpencil:2 ruler',
    'sci.health.diseases-and-medicines.L4__flow.a4': 'notes:5 beads paper pencil',
    'sci.health.diseases-and-medicines.L4__flow.p1': 'plant plate:2 pencil paper',
    'sci.health.diseases-and-medicines.L4__flow.ch1': 'ice cup:4 cloth clock phone plate paper pencil',
}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, spec in KITS.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(kit(spec))
    print(len(KITS), 'drawn')

"""Code-drawn pictures for h506 slots (Light, Magnets, Making things, Microorganisms, Mind, Motion units, level 4-5).
python3 app/build/drawings_py/l45_h506.py <out dir>   writes <unit id>__<slot key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

def rect(x, y, w, h, f, r=6, extra=''):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def thin(pts, w=2.5): return line(pts, w)

# ---- flat-lay objects, each drawn inside about -60..60 ----
def pencil(): return g(rect(-60, -9, 100, 18, '#f4c542', 3) + poly([(40, -9), (62, 0), (40, 9)], '#f2d6a0') + poly([(55, -3), (62, 0), (55, 3)], INK) + rect(-68, -9, 10, 18, '#e8593b', 3), 0, 0, 1, -30)
def pen(c='#2a5db0'): return g(rect(-60, -8, 110, 16, c, 6) + poly([(50, -6), (64, 0), (50, 6)], INK), 0, 0, 1, 25)
def notebook(grid=False):
    b = rect(-48, -58, 96, 116, '#ffffff', 5)
    for i in range(5): b += thin([(-34, -34 + i * 20), (34, -34 + i * 20)], 2)
    if grid:
        b = rect(-48, -58, 96, 116, '#ffffff', 5)
        for i in range(6):
            for j in range(5): b += f'<rect x="{-36 + j * 15}" y="{-48 + i * 17}" width="13" height="14" fill="none" stroke="{INK}" stroke-width="2"/>'
    return b + ''.join(circ(-48, -42 + i * 28, 5, '#d7372b') for i in range(4))
def paper(lines=3): return g(rect(-45, -58, 90, 116, '#ffffff', 3) + ''.join(thin([(-30, -35 + i * 18), (30, -35 + i * 18)], 2) for i in range(lines + 3)), 0, 0, 1, -6)
def sheets(): return g(rect(-40, -52, 84, 108, '#ffffff', 3), -8, 4, 1, -8) + g(rect(-40, -52, 84, 108, '#fdf3d0', 3) + ''.join(thin([(-26, -34 + i * 18), (26, -34 + i * 18)], 2) for i in range(5)), 8, -2, 1, 6)
def stopwatch():
    b = rect(-8, -62, 16, 12, '#9aa3b5', 2) + circ(0, 0, 46, '#ffffff') + circ(0, 0, 36, '#e9f2ff')
    for k in range(12):
        a = math.radians(30 * k); b += thin([(36 * math.sin(a) * .85, -36 * math.cos(a) * .85), (36 * math.sin(a), -36 * math.cos(a))], 2)
    return b + thin([(0, 0), (0, -28)], 4) + thin([(0, 0), (18, 8)], 4) + dot(0, 0, 4)
def clock():
    b = circ(0, 0, 50, '#ffffff')
    for k in range(12):
        a = math.radians(30 * k); b += thin([(40 * math.sin(a), -40 * math.cos(a)), (46 * math.sin(a), -46 * math.cos(a))], 3)
    return b + thin([(0, 0), (0, -32)], 4) + thin([(0, 0), (24, 12)], 5) + dot(0, 0, 4)
def ruler(): return g(rect(-62, -14, 124, 28, '#f4c542', 3) + ''.join(thin([(-54 + i * 11, -14), (-54 + i * 11, -4 if i % 2 else 4)], 2) for i in range(11)), 0, 0, 1, -15)
def soap(): return rect(-46, -26, 92, 52, '#f4a5c0', 14) + circ(-30, -42, 9, '#e9f6ff') + circ(-8, -52, 12, '#e9f6ff') + circ(26, -44, 8, '#e9f6ff')
def bowl(f, label_f=None):
    return f'<path class="o" d="M-52,-6 Q-48,44 0,44 Q48,44 52,-6 Z" fill="#d98b4a"/>' + f'<path class="o" d="M-44,-6 Q0,-48 44,-6 Z" fill="{f}"/>'
def flour(): return bowl('#fffaf0')
def cloth(c='#8fc7e8'): return rect(-50, -38, 100, 76, c, 6) + thin([(-50, -10), (50, -10)], 2) + thin([(-50, 14), (50, 14)], 2) + thin([(-18, -38), (-18, 38)], 2)
def tap(): return rect(-44, -10, 78, 22, '#aab4c4', 8) + rect(14, -34, 20, 28, '#aab4c4', 4) + rect(-8, -46, 58, 12, '#d7372b', 5) + f'<path d="M-32,16 L-32,50" stroke="#6bb6e8" stroke-width="7" stroke-linecap="round"/>'
def coins(n=8):
    b = ''
    for i in range(n): b += circ(-36 + (i % 4) * 24, -14 + (i // 4) * 28, 12, '#e7b43a') + dot(-36 + (i % 4) * 24, -14 + (i // 4) * 28, 3, '#b8851a')
    return b
def squared():
    b = rect(-50, -50, 100, 100, '#ffffff', 2)
    for i in range(1, 6): b += thin([(-50 + i * 16.6, -50), (-50 + i * 16.6, 50)], 1.5) + thin([(-50, -50 + i * 16.6), (50, -50 + i * 16.6)], 1.5)
    return b
def tissue(): return ''.join(g(rect(-50, -8, 100, 16, c, 2), 0, -34 + i * 22, 1, (-4, 3, -2)[i]) for i, c in enumerate(('#f4a5c0', '#a8d8f0', '#c9e8a0')))
def fan():
    b = rect(-30, 44, 60, 12, '#aab4c4', 4) + rect(-5, 14, 10, 34, '#aab4c4', 2) + circ(0, -10, 44, '#e9f2ff')
    for k in range(3):
        b += el(0, -10 - 20, 12, 22, '#6bb6e8', 0).replace(f'cx="0" cy="-30"', f'cx="0" cy="-30" transform="rotate({k*120} 0 -10)"') if False else f'<ellipse class="o" cx="0" cy="-30" rx="12" ry="22" fill="#6bb6e8" transform="rotate({k*120} 0 -10)"/>'
    return b + circ(0, -10, 8, '#7a8499')
def string():
    return f'<path class="o n" d="M-60,10 Q-40,-40 -20,10 T20,10 T60,-6" style="stroke-width:5"/>'
def beads(): return ''.join(circ(-52 + i * 21, math.sin(i * .9) * 10, 10, ('#e8593b', '#f4c542', '#4a9fd6', '#5fae4a', '#9b5de5')[i % 5]) for i in range(6)) + thin([(-62, 0), (62, 0)], 1)
def cards(n=3): return ''.join(g(rect(-28, -38, 56, 76, ('#fffdf5', '#ffe9a8', '#cfe8f5')[i], 4), -20 + i * 20, 0, 1, -12 + i * 12) for i in range(n))
def mirror(): return circ(0, -12, 38, '#bfe3f2') + rect(-8, 24, 16, 38, '#a0724a', 4) + thin([(-18, -26), (-4, -34)], 4)
def torch(led=True): return rect(-56, -16, 70, 32, '#2a5db0', 6) + poly([(14, -16), (48, -28), (48, 28), (14, 16)], '#aab4c4') + circ(46, 0, 10, '#ffe27a') + rect(-30, -22, 14, 8, '#d7372b', 2)
def led(): return '<path class="o" d="M-20,10 L-20,-24 A20,20 0 0 1 20,-24 L20,10 Z" fill="#ff6b6b"/>' + thin([(-8, 10), (-8, 44)], 4) + thin([(8, 10), (8, 36)], 4)
def motor():
    return rect(-36, -24, 66, 48, '#8c96aa', 8) + rect(30, -6, 20, 12, '#cfd5e0', 2) + thin([(-36, -8), (-60, -26), (-60, -44)], 3) + thin([(-36, 8), (-60, 26), (-60, 44)], 3)
def cd(): return circ(0, 0, 50, '#dfe8f5') + circ(0, 0, 12, '#fff6e0') + f'<path d="M-30,-30 A42,42 0 0 1 30,-30" fill="none" stroke="#a78bfa" stroke-width="5"/>'
def band(): return '<ellipse class="o n" cx="0" cy="0" rx="46" ry="26" style="stroke:#e8593b;stroke-width:7"/>'
def box(): return rect(-50, -34, 100, 68, '#c9a06a', 4) + thin([(-50, -14), (50, -14)], 2.5) + rect(-14, -14, 28, 10, '#a67c45', 2)
def cardboard(): return g(rect(-50, -34, 100, 68, '#c9a06a', 3), 0, 0, 1, -4)
def tape(): return circ(0, 0, 36, '#7fd0c4') + circ(0, 0, 16, '#fff6e0') + poly([(30, 22), (58, 34), (40, 46)], '#7fd0c4')
def jar(c='#f2b01e'): return rect(-30, -28, 60, 66, '#e9f6ff', 10) + rect(-22, 0, 44, 36, c, 6) + rect(-26, -40, 52, 14, '#d7372b', 4)
def sock(c='#e8593b'): return f'<path class="o" d="M-18,-48 L18,-48 L18,6 L46,22 Q52,40 32,42 L-18,30 Z" fill="{c}"/>' + rect(-18, -48, 36, 12, '#fff6e0', 2)
def shoe(): return f'<path class="o" d="M-52,24 L-52,-10 Q-20,-14 -6,-34 L14,-26 Q20,2 54,12 Q58,30 50,30 L-52,30 Z" fill="#6b4a3a"/>' + rect(-52, 26, 106, 10, '#f4efe0', 3)
def shirt(): return poly([(-22, -46), (-50, -30), (-40, -8), (-26, -14), (-26, 46), (26, 46), (26, -14), (40, -8), (50, -30), (22, -46), (8, -34), (-8, -34)], '#4a9fd6')
def rope(): return '<ellipse class="o n" cx="0" cy="6" rx="44" ry="30" style="stroke:#e8593b;stroke-width:8"/><ellipse class="o n" cx="0" cy="6" rx="26" ry="16" style="stroke:#e8593b;stroke-width:8"/>' + g(rect(-9, -4, 18, 46, '#4a9fd6', 6), 52, -6, 1, 30) + g(rect(-9, -4, 18, 46, '#4a9fd6', 6), -52, -6, 1, -30)
def speech(): return '<path class="o" d="M-50,-34 H50 Q56,-34 56,-28 V12 Q56,18 50,18 H0 L-26,42 L-22,18 H-50 Q-56,18 -56,12 V-28 Q-56,-34 -50,-34Z" fill="#ffffff"/>' + thin([(-36, -16), (36, -16)], 2) + thin([(-36, 0), (20, 0)], 2)
def spoon(): return circ(0, 14, 36, '#ffffff') + circ(0, 14, 22, '#f4f0e6') + g(rect(-6, -46, 12, 36, '#c9d1de', 5) + el(0, -52, 14, 18, '#c9d1de'), 44, 0, 1, 40)
def map_(): return rect(-52, -40, 104, 80, '#fdf3d0', 3) + '<path class="o" d="M-12,-26 Q14,-30 20,-8 Q10,8 2,34 Q-10,6 -22,-8 Z" fill="#9fd3a0"/>'
def listing(): return rect(-40, -52, 80, 104, '#ffffff', 3) + ''.join(thin([(-26, -34 + i * 16), (-14, -34 + i * 16)], 3) + thin([(-6, -34 + i * 16), (28, -34 + i * 16)], 2) for i in range(6))
def squares(): return ''.join(g(rect(-18, -18, 36, 36, ('#f4c542', '#e8593b', '#4a9fd6')[(i + i // 3) % 3], 3), -40 + (i % 3) * 40, -22 + (i // 3) * 44, 1, (-5, 4, -3, 6, -4, 3)[i]) for i in range(6))
def slip(): return g(rect(-36, -24, 72, 48, '#ffffff', 3) + thin([(-22, -6), (22, -6)], 2) + thin([(-22, 8), (10, 8)], 2), 0, 0, 1, -8)
def slips(): return slip() + g(slip(), 10, 10) 
def newspaper(): return rect(-48, -52, 96, 104, '#e7e1d0', 3) + rect(-38, -42, 76, 14, INK, 2) + ''.join(thin([(-38, -18 + i * 14), (38, -18 + i * 14)], 2) for i in range(5))
def stickers(): return ''.join(circ(-36 + i * 24, (-12, 10)[i % 2], 10, ('#e8593b', '#f4c542', '#4a9fd6', '#5fae4a')[i % 4]) for i in range(4))
def glue(): return rect(-22, -20, 44, 66, '#ffffff', 6) + rect(-14, -48, 28, 30, '#4a9fd6', 4) + rect(-22, 0, 44, 18, '#f4c542', 2)
def scissors():
    b = thin([(-6, 6), (40, -44)], 7) + thin([(6, 6), (-40, -44)], 7)
    return b + circ(-14, 30, 14, '#e8593b').replace('fill="#e8593b"', 'fill="#e8593b"') + circ(14, 30, 14, '#e8593b')
def plate_spoons(): return circ(-12, 4, 38, '#ffffff') + circ(-12, 4, 24, '#f4f0e6') + g(rect(-5, -30, 10, 60, '#c9d1de', 5), 36, 0, 1, 10) + g(rect(-5, -30, 10, 60, '#c9d1de', 5), 52, 0, 1, 10)
def stand_mirror(): return rect(-40, -50, 80, 100, '#bfe3f2', 8) + thin([(-26, -34), (-10, -44)], 4) + rect(-30, 50, 60, 8, '#a0724a', 3)

def flat(items, cols=None):
    n = len(items); cols = cols or (n if n <= 3 else math.ceil(n / 2) if n <= 8 else 4)
    cols = min(cols, 4); rows = math.ceil(n / cols)
    cw, ch = 800 / cols, 540 / rows; s = min(1.45, ch / 190, cw / 145)
    b = rect(20, 20, 760, 560, '#f4e1c0', 24, 'style="stroke-width:3"')
    for i, (obj, lab) in enumerate(items):
        r, c = divmod(i, cols); cx = cw * c + cw / 2; cy = 30 + ch * r + ch / 2 - 18
        b += g(obj, cx, cy, s) + text(cx, cy + 62 * s + 26, lab, 's')
    return wrap(b)

out = {}
def add(u, k, svg): out[f'{u}__{k}'] = svg
EL, EM, MM = 'sci.magnets.electricity-from-magnets.L5', 'sci.magnets.electromagnets.L5', 'sci.making-things.cloth.L5'
add(EL, 'flow.a1', flat([(torch(), 'Hand-crank torch'), (pencil(), 'Pencil'), (paper(), 'Results page')]))
add(EL, 'flow.ch1', flat([(motor(), 'Toy motor'), (led(), 'LED'), (cd(), 'CD or big lid'), (band(), 'Rubber band'), (pencil(), 'Pencil'), (box(), 'Cardboard box')]))
add(EM, 'flow.a2', flat([(pencil(), 'Pencil'), (paper(), 'Paper'), (pen(), 'Pen')]))
add(EM, 'flow.a3', flat([(cardboard(), 'Thin cardboard'), (pencil(), 'Pencil'), (pen('#d7372b') + g(pen('#2a5db0'), 0, 26), 'Two coloured pens'), (paper(), 'Paper'), (tape(), 'Tape')]))
add(MM, 'flow.c2', flat([(cloth('#e8593b'), 'Folded dupatta'), (mirror(), 'Hand mirror'), (rect(-44, -44, 88, 88, '#fff6e0', 2) + rect(-44, -44, 88, 88, 'none', 2, 'style="stroke:#7fd0c4;stroke-width:7"'), 'Square of tape')]))
G = 'sci.microorganisms.germs.L5'
add(G, 'flow.a1', flat([(notebook(), 'Notebook page'), (pencil(), 'Pencil')]))
add(G, 'flow.a5', flat([(notebook(), 'Notebook page'), (pencil(), 'Pencil'), (paper(), 'Sheet of facts'), (speech(), 'Speech card')]))
add(G, 'flow.a6', flat([(soap(), 'Soap'), (flour(), 'Spoon of atta'), (clock(), 'Clock'), (cloth('#a8d8f0'), 'Clean cloth'), (tap(), 'Tap')]))
add(G, 'flow.c1', flat([(paper(), 'Paper'), (pencil(), 'Pencil'), (squared(), 'Squared paper'), (tissue(), 'Tissue strips'), (coins(), '8 coins'), (fan(), 'Fan')]))
H = 'sci.microorganisms.helpful-microbes.L5'
add(H, 'flow.a4', flat([(paper(), 'Large paper'), (pencil() + g(pen('#d7372b'), 0, 24), 'Pencils, crayons'), (map_(), 'Map of India'), (listing(), 'List of 12 foods')]))
add(H, 'flow.a5', flat([(notebook(True), '30 empty boxes'), (pencil(), 'Pencil'), (bowl('#c9a06a'), 'Lentils'), (bowl('#5fae4a'), 'Spinach'), (bowl('#f4d03f'), 'Banana'), (bowl('#d9a066'), 'Nuts, seeds')]))
ME = 'sci.microorganisms.microbes-everywhere.L5'
add(ME, 'flow.a2', flat([(g(rect(-60, -22, 120, 44, '#ffffff', 3), 0, 0, 1, 0) + ''.join(thin([(-60 + i * 30, -22), (-60 + i * 30, 22)], 2) for i in range(1, 4)), 'Long paper strip'), (pencil(), 'Pencil'), (pen('#e8593b') + g(pen('#5fae4a'), 0, 24), 'Colour pencils')]))
add(ME, 'flow.a5', flat([(rope(), 'Skipping rope'), (sock(), 'Worn socks'), (shoe(), 'Worn shoes'), (shirt(), 'Folded shirt')]))
P = 'sci.microorganisms.parasites.L5'
add(P, 'flow.a3', flat([(notebook(), 'Notebook'), (pencil(), 'Pencil'), (stopwatch(), 'Seconds timer')]))
add(P, 'flow.a4', flat([(soap(), 'Soap'), (stopwatch(), 'Timer'), (cards(1), 'Card')]))
V = 'sci.microorganisms.viruses.L5'
add(V, 'flow.a1', flat([(slip(), 'Slip of paper'), (pen(), 'Pen')]))
add(V, 'flow.a2', flat([(squares(), '6 paper squares'), (pencil(), 'Pencil'), (ruler(), 'Ruler')]))
add(V, 'flow.a5', flat([(notebook(), 'Notebook'), (pencil(), 'Pencil')]))
B = 'sci.mind.brain-and-nerves.L5'
add(B, 'flow.p1', flat([(pencil(), 'Pencil'), (notebook(), 'Plain notebook'), (stopwatch(), 'Phone stopwatch'), (ruler(), 'Ruler')]))
BH = 'sci.mind.brain-habits.L5'
add(BH, 'flow.ch1', flat([(string(), 'String, 30 cm'), (beads(), 'Beads'), (paper() + '', 'Paper'), (pencil(), 'Pencil'), (stopwatch(), 'Timer')]))
BC = 'sci.mind.brains-and-computers.L5'
add(BC, 'flow.a2', flat([(sheets(), '2 sheets of sums'), (pencil(), 'Pencils'), (stopwatch(), 'Phone stopwatch')]))
add(BC, 'flow.p1', flat([(cards(3), 'Index cards'), (newspaper(), 'Old newspapers'), (stickers(), 'Round stickers'), (notebook(), 'Ruled notebook'), (ruler(), 'Ruler'), (glue(), 'Glue'), (scissors(), 'Round scissors')]))
SS = 'sci.mind.sense-of-self.L5'
add(SS, 'flow.e1', flat([(cards(3), '24 paper slips'), (pen(), 'Pen'), (stopwatch(), 'Stopwatch'), (sheets(), '2 sheets'), (plate_spoons(), 'Spoons, plate'), (pencil(), 'Pencil')]))
add(SS, 'flow.a1', flat([(stand_mirror(), 'Mirror'), (clock(), 'Clock with seconds')]))
TM = 'sci.mind.thinking-and-memory.L5'
add(TM, 'flow.a2', flat([(paper(), 'Paper'), (pencil(), 'Pencil')]))

# ---- diagrams ----
def tube(x, y, f='#b8e0f2'): return ''
# balloon helper
def balloon(cx, cy, r, f='#e8403b'): return el(cx, cy, r, r * 1.15, f) + poly([(cx - 8, cy + r * 1.1), (cx + 8, cy + r * 1.1), (cx, cy + r * 1.1 + 14)], f)
# newtons term.6 balance: the 60 kg side is lower
NL = 'sci.motion.newtons-laws.L5'
def pan(x, y): return thin([(x, y), (x - 55, y + 70)], 3) + thin([(x, y), (x + 55, y + 70)], 3) + el(x, y + 76, 66, 12, '#cfd5e0')
add(NL, 'term.6', wrap(
    rect(180, 520, 440, 24, '#c9a06a', 6) + rect(385, 200, 30, 320, '#8c96aa', 4) + poly([(350, 520), (450, 520), (400, 480)], '#8c96aa')
    + line([(150, 200), (400, 225), (650, 280)], 8) + dot(400, 225, 12, '#d7372b')
    + pan(150, 200) + pan(650, 280)
    + el(150, 262, 32, 26, '#c9a06a') + el(650, 330, 48, 38, '#a0724a')
    + text(150, 375, '40 kg', 't') + text(650, 445, '60 kg', 't')
    + text(400, 80, 'More mass is pulled down harder', 't')))


W = '#ffffff'
def pathd(d, st='', f='none'): return f'<path class="o" d="{d}" fill="{f}" style="{st}"/>'
def lbl(x, y, s_, c='s'): return text(x, y, s_, c)

# ---- magnets: magnetic equator near the southern tip of India ----
MC = 'sci.magnets.compass-and-earth.L5'
add(MC, 'term.31', wrap(
    rect(0, 0, 800, 600, '#bfe3f2', 0, 'style="stroke:none"')
    + pathd('M80,0 L560,0 Q600,120 560,230 Q500,330 430,420 Q400,470 380,520 Q360,470 330,420 Q250,330 150,240 Q100,130 80,0 Z', 'stroke-width:4', '#9fd3a0')
    + '<path d="M0,430 Q200,400 400,438 T800,440" fill="none" stroke="#d7372b" stroke-width="6" stroke-dasharray="16 10" stroke-linecap="round"/>'
    + lbl(560, 420, 'magnetic equator', 't') + lbl(400, 575, 'southern tip', 't')
    + arrow(400, 560, 385, 528).replace('class="o"', 'class="o" style="stroke-width:3"')
    + circ(160, 330, 52, W) + thin([(120, 330), (200, 330)], 3) + poly([(200, 330), (176, 320), (176, 340)], '#d7372b') + poly([(120, 330), (144, 320), (144, 340)], '#2a5db0')
    + dot(160, 330, 5)))

# ---- rocket from Thumba, electrojet far above ----
add(MC, 'term.32', wrap(
    rect(0, 470, 800, 130, '#f2dca0', 0, 'style="stroke:none"') + rect(0, 520, 800, 80, '#6bb6e8', 0, 'style="stroke:none"')
    + rect(330, 456, 140, 18, '#8c96aa', 3) + rect(380, 440, 40, 18, '#aab4c4', 3)
    + el(400, 120, 340, 38, 'none').replace('fill="none"', 'fill="#ffe27a" fill-opacity=".55"').replace('class="o"', 'class="o" stroke-dasharray="14 8"')
    + el(400, 120, 340, 38, 'none').replace('fill="none"', 'fill="none"').replace('class="o"', 'class="o" style="stroke-width:0"')
    + poly([(372, 400), (372, 250), (400, 190), (428, 250), (428, 400)], '#f4f0e6') + poly([(372, 400), (350, 440), (372, 430)], '#d7372b') + poly([(428, 400), (450, 440), (428, 430)], '#d7372b')
    + circ(400, 270, 12, '#6bb6e8') + poly([(385, 400), (415, 400), (400, 450)], '#ffb23a')
    + lbl(690, 280, 'rocket', 't').replace('x="690"', 'x="600"') + arrow(540, 295, 440, 300)
    + lbl(400, 40, 'electrojet', 't') + arrow(400, 52, 400, 90)
    + lbl(160, 330, 'about 100 km up', 't') + '<line x1="150" y1="345" x2="150" y2="460" class="o" stroke-dasharray="8 8" marker-end="url(#a)"/>'.replace('x1="150"', 'x1="150"')))

# ---- olive ridley hatchlings on a moonlit beach ----
def hatch(x, y, r=0):
    b = el(-14, -18, 9, 14, '#6b7a4a', -30) + el(14, -18, 9, 14, '#6b7a4a', 30) + el(-14, 18, 8, 12, '#6b7a4a', 30) + el(14, 18, 8, 12, '#6b7a4a', -30)
    b += el(0, 0, 18, 26, '#7d8f58') + circ(0, -32, 9, '#6b7a4a')
    return g(b, x, y, 1, r)
add('sci.magnets.compass-and-earth.L5', 'term.41', wrap(
    rect(0, 0, 800, 330, '#1f2a5a', 0, 'style="stroke:none"') + rect(0, 330, 800, 60, '#2a5db0', 0, 'style="stroke:none"') + rect(0, 390, 800, 210, '#cdb98a', 0, 'style="stroke:none"')
    + circ(640, 90, 42, '#fff6c0') + circ(656, 80, 36, '#1f2a5a').replace('class="o"', 'style="stroke:none"') .replace('fill="#1f2a5a"', 'fill="#1f2a5a"')
    + ''.join(dot(x, y, 3, '#fff6c0') for x, y in ((100, 60), (220, 140), (330, 50), (450, 120), (520, 40), (730, 190), (60, 200)))
    + el(120, 560, 60, 20, '#8a7040') + ''.join(hatch(150 + i * 80, 540 - i * 22, 70) for i in range(6))
    + lbl(400, 585, 'olive ridley', 't') + el(640, 345, 120, 8, '#9fd3f2')))

# ---- electromagnets term.25 : loop between two magnets ----
add(EM, 'term.25', wrap(
    rect(40, 200, 160, 200, '#d7372b', 6) + text(120, 320, 'N', 't') + rect(600, 200, 160, 200, '#2a5db0', 6) + text(680, 320, 'S', 't')
    + poly([(300, 220), (500, 200), (500, 400), (300, 420)], 'none') + poly([(300, 220), (500, 200), (500, 400), (300, 420)], 'rgba(244,197,66,.35)')
    + arrow(500, 380, 500, 230) + arrow(300, 240, 300, 390)
    + curve('M380 150 Q440 100 520 130') + curve('M420 470 Q360 520 280 490')
    + lbl(400, 80, 'turning effect', 't')))

# ---- biomimicry term.17 : vortex street behind a post ----
def swirl(cx, cy, d):
    return f'<path class="o n" d="M{cx},{cy} m-4,0 a10,10 0 1,{d} 16,6 a22,22 0 1,{d} -38,-12 a34,34 0 1,{d} 62,-14" style="stroke:#2a5db0;stroke-width:4"/>'
vx = ''
for i in range(4):
    vx += swirl(360 + i * 100, 270 + (-50 if i % 2 == 0 else 50), 0 if i % 2 == 0 else 1)
add('sci.making-things.biomimicry.L5', 'term.17', wrap(
    rect(0, 120, 800, 360, '#cfe8f5', 0, 'style="stroke:none"')
    + ''.join(arrow(40, y, 150, y) for y in (180, 300, 420)) + circ(260, 300, 44, '#8c96aa')
    + vx + lbl(260, 380, 'post', 't') + lbl(120, 150, 'water flow', 't') + lbl(560, 400, 'vortex', 't') + arrow(560, 365, 560, 330).replace('x2="560" y2="330"', 'x2="540" y2="320"')))

# ---- biomimicry term.40 : balloon pressed by a thumb ----
add('sci.making-things.biomimicry.L5', 'term.40', wrap(
    balloon(220, 260, 140, '#e8403b') + g(el(0, 0, 40, 70, '#f2c59a') + el(-6, -48, 14, 6, '#fde0c0', 0), 330, 230, 1, 80).replace('class="o"', 'class="o"')
    + circ(590, 300, 160, '#fdecc8') + pathd('M440,340 Q520,300 590,300 Q660,300 740,340', 'stroke-width:8;stroke:#e8403b')
    + pathd('M440,340 Q520,360 590,380 Q660,360 740,340', 'stroke-width:6;stroke:#e8403b;stroke-dasharray:2 0') + ''.join(arrow(x, 210, x, 275) for x in (520, 590, 660))
    + el(590, 190, 70, 38, '#f2c59a') + lbl(590, 460, 'more pressure under the thumb', 's') + thin([(300, 250), (470, 220)], 2)))

# ---- mind term.27 : paths ----
MP = 'sci.mind.brain-and-nerves.L5'
def pathpanel(x, wide):
    b = rect(x, 100, 340, 340, '#9fd3a0', 10)
    for i in range(16): b += poly([(x + 20 + (i * 53) % 300, 130 + (i * 71) % 290), (x + 26 + (i * 53) % 300, 108 + (i * 71) % 290), (x + 32 + (i * 53) % 300, 130 + (i * 71) % 290)], '#5fae4a')
    if wide: b += f'<path d="M{x+90},440 Q{x+130},300 {x+170},100 L{x+250},100 Q{x+210},300 {x+250},440 Z" fill="#d8b98a" stroke="{INK}" stroke-width="4"/>'
    else: b += f'<path d="M{x+160},440 Q{x+150},300 {x+175},100" fill="none" stroke="#d8b98a" stroke-width="12" stroke-linecap="round"/>'
    for k in range(6 if wide else 1): b += el(x + (150 if wide else 165) + (k % 2) * 40 - 20, 400 - k * 50, 9, 16, '#8a6a3a') if wide else el(x + 163, 400, 6, 11, '#8a6a3a')
    return b
add(MP, 'term.27', wrap(pathpanel(40, False) + pathpanel(420, True) + arrow(388, 270, 412, 270) + lbl(210, 490, 'few trips', 't') + lbl(590, 490, 'many trips', 't')))

# ---- mind term.25 : brain areas ----
add(MP, 'term.25', wrap(
    pathd('M150,300 Q130,150 280,110 Q430,60 560,120 Q700,170 680,300 Q670,380 590,400 L420,400 Q380,470 330,450 L300,390 Q160,400 150,300 Z', 'stroke-width:5', '#f4b6c2')
    + pathd('M440,400 Q520,450 590,430 Q640,420 620,390', 'stroke-width:4', '#e8a0b0')
    + el(240, 270, 64, 48, '#f4c542', -10, 'stroke-dasharray="1 0"') + circ(240, 270, 78, 'none').replace('class="o"', 'class="o" style="stroke:#d7372b;stroke-width:5"').replace('fill="none"', 'fill="none"')
    + el(620, 230, 44, 60, '#5fae4a', 10) + el(470, 330, 62, 36, '#4a9fd6', -5)
    + lbl(240, 160, 'Broca', 't') + lbl(640, 130, 'sight', 't') + lbl(470, 460, 'hearing', 't') + text(120, 80, 'front', 's') + text(700, 80, 'back', 's')))

# ---- mind term.32 : two sprouts in boxes ----
def sbox(x, lab, turn):
    b = rect(x, 220, 260, 260, '#fffdf5', 6) + el(x + 130, 420, 52, 18, '#a9794a') + rect(x + 90, 410, 80, 66, '#c9703c', 8) + line([(x + 130, 410), (x + 130, 330)], 8, 'stroke="#5fae4a"')
    b += leaf(x + 100, 330, 30, 14, -30) + leaf(x + 160, 330, 30, 14, 30) + lbl(x + 130, 200, lab, 't')
    return b
add('sci.mind.thinking-without-brains.L5', 'term.32', wrap(sbox(80, 'A', 0) + sbox(460, 'B', 1) + curve('M520 150 Q600 80 690 150') + lbl(605, 90, 'turned', 's') + lbl(400, 560, 'only the turning differs', 's')))

# ---- motion ----
def balloon_s(cx, cy, r, f='#e8403b'): return balloon(cx, cy, r, f)
add(NL, 'term.13', wrap(
    el(260, 290, 120, 140, '#e8403b') + poly([(366, 275), (410, 262), (410, 318), (366, 305)], '#e8403b')
    + ''.join(arrow(430, y, 520, y + dy) for y, dy in ((285, -4), (292, 0), (300, 6)))
    + g(pathd('M0,0 Q40,-12 80,0 T160,2 T230,-4', 'stroke:#f4a5c0;stroke-width:12;fill:none'), 430, 330, 1, 14)
    + lbl(530, 400, 'streamer', 't') + lbl(260, 480, 'air leaves to the right', 's')))

add('sci.motion.speed.L5', 'term.50', wrap(
    rect(0, 440, 800, 160, '#d9d2c0', 0, 'style="stroke:none"') + thin([(0, 440), (800, 440)], 5)
    + rect(60, 400, 60, 40, '#ffffff', 4) + thin([(60, 414), (120, 414)], 2) + lbl(90, 495, '1 kilogram', 't')
    + rect(250, 240, 330, 150, '#4a9fd6', 8) + rect(580, 290, 140, 100, '#e8593b', 10) + rect(600, 305, 60, 40, '#bfe3f2', 4)
    + ''.join(circ(x, 410, 36, '#2a2f45') + circ(x, 410, 14, '#cfd5e0') for x in (330, 420, 520, 660))
    + lbl(470, 495, 'many tonnes', 't')))

add('sci.motion.speed.L5', 'term.47', wrap(
    rect(110, 200, 200, 280, '#e9f6ff', 22) + rect(130, 150, 160, 54, '#8c96aa', 8) + el(210, 410, 70, 40, '#d9c48a') + el(210, 395, 62, 14, '#e8d8a0')
    + lbl(210, 300, 'caesium', 't') + lbl(210, 540, 'metal in a jar', 's')
    + thin([(310, 340), (440, 300)], 4) + circ(580, 300, 140, '#ffffff') + ''.join(thin([(580 + 118 * math.sin(math.radians(a)), 300 - 118 * math.cos(math.radians(a))), (580 + 132 * math.sin(math.radians(a)), 300 - 132 * math.cos(math.radians(a)))], 3) for a in range(0, 360, 10))
    + thin([(580, 300), (580, 210)], 6) + thin([(580, 300), (640, 330)], 6) + dot(580, 300, 7) + lbl(580, 510, 'a clock', 't')))

add('sci.motion.spinning.L5', 'term.41', wrap(
    ''.join(rect(40 + i * 58, 520 - h, 46, h, c, 2) for i, (h, c) in enumerate(((120, '#8c96aa'), (220, '#aab4c4'), (160, '#8c96aa'), (300, '#aab4c4'), (190, '#8c96aa'), (250, '#aab4c4'), (130, '#8c96aa'), (200, '#aab4c4'), (150, '#8c96aa'), (260, '#aab4c4'), (110, '#8c96aa'), (180, '#aab4c4'))))
    + rect(0, 520, 800, 80, '#d9d2c0', 0, 'style="stroke:none"') + thin([(40, 560), (730, 560)], 4) + thin([(40, 548), (40, 572)], 4) + thin([(730, 548), (730, 572)], 4) + lbl(385, 592, 'about 20 km across', 't')
    + circ(400, 150, 26, '#2a2f45') + '<path class="o n" d="M355,150 a45,45 0 1,1 90,0" marker-end="url(#a)"/>' + lbl(400, 60, 'neutron star', 't')))

# ---- arm diagrams ----
def arm(bend, big=False, show_muscle=True):
    b = el(0, 56, 26, 66, '#f2c59a') + g(el(0, 50, 22, 56, '#f2c59a') + circ(0, 118, 20, '#f2c59a'), 0, 110, 1, bend)
    if show_muscle:
        mus = (26, 38) if bend > -60 else (28, 26)
        b += el(20, 56, mus[0] * .62, mus[1], '#d7372b')
    return b + circ(0, 0, 10, '#8c96aa') + circ(0, 110, 8, '#fff6e0')
def noshoulder(bend): return arm(bend)
add('sci.motion.spinning.L5', 'term.18', wrap(g(arm(-120), 330, 130, 1.5) + arrow(470, 220, 450, 270).replace('class="o"', 'class="o" style="stroke:#d7372b"') + lbl(540, 235, 'muscle', 't') + lbl(540, 285, 'shortens', 't')))
add('sci.motion.spinning.L5', 'term.19', wrap(g(arm(0, show_muscle=False), 140, 130, 1) + g(arm(-70, show_muscle=False), 400, 130, 1) + g(arm(-140, show_muscle=False), 650, 130, 1)
    + ''.join(circ(x, 240, 26, 'none').replace('class="o"', 'class="o" style="stroke:#d7372b;stroke-width:5"') for x in (140, 400, 650)) + lbl(400, 560, 'elbow joint', 't') + arrow(400, 535, 400, 482)))
add('sci.motion.spinning.L5', 'term.26', wrap(
    rect(40, 330, 220, 40, '#f4b6c2', 0, 'style="stroke:none"').replace('class="o"', 'class="o" style="display:none"')
    + circ(130, 350, 80, '#ffffff') + circ(130, 350, 50, '#f4f0e6') + ''.join(circ(130 + dx, 350 + dy, 14, c) for dx, dy, c in ((-26, -10, '#e8a33b'), (24, -14, '#5fae4a'), (4, 24, '#e8593b')))
    + lbl(130, 480, 'food', 't') + arrow(230, 330, 420, 300) + lbl(320, 260, 'energy', 't')
    + g(arm(-100), 620, 160, 1.3) + lbl(620, 520, 'muscle', 't')))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

"""Pictures for sci.animals.body-plans.L5 (comparing animals' bodies).
python3 app/build/drawings_py/rw_body_plans_l5.py <out dir>   writes <key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, arrow, curve, INK
from l45_h4 import rect, path, dashed, thin, tube, tumbler
from l5_two_strands import big, TEAL

P = {}
SKIN, HAIR, RED, BLUE, YEL, GREEN, PURP, ORG, PINK, GREY = '#b97a4f', '#2a1c18', '#e8593b', '#4aa3df', '#f6c744', '#7ab648', '#a77bd1', '#f28c28', '#f4a6b8', '#8f95a3'
WOOD, PAPER, BONE, JELLY = '#d9b07a', '#ffffff', '#f4ecd8', '#cdeef2'

def sc(b, x, y, s=1, rot=0, flip=False): return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'
def lines(x, y, rows, size=25, col=INK, a='middle', gap=32): return ''.join(big(x, y + i * gap, r, size, col, a) for i, r in enumerate(rows))
def lab(x, y, s, x1, y1, x2, y2, size=25, a='middle', col=INK):
    return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 5) + lines(x, y, s if isinstance(s, list) else [s], size, col, a)
def head(s): return big(400, 48, s, 32)
def table(y=430): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{WOOD}"/>' + thin(0, y, 800, y)
def sheet(x, y, w, h): return rect(x, y, w, h, PAPER, 4)
def pencil(x, y, L=150, rot=0, f=YEL): return sc(rect(0, -10, L, 20, f, 3) + poly([(L, -10), (L + 28, 0), (L, 10)], '#f4dcb4') + dot(L + 24, 0, 4), x, y, 1, rot)
def q(x, y, size=70): return big(x, y, '?', size, TEAL)

# bones: one colour for each kind, the same in every picture
C1, C2, C3, C4, C5 = RED, BLUE, YEL, GREEN, PURP
def bone(x1, y1, x2, y2, w, f):
    return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{INK}" stroke-width="{w + 5}" stroke-linecap="round"/><line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{f}" stroke-width="{w}" stroke-linecap="round"/>'
def limb(up, fore, fingers, w=18, gap=15, cl=8, clr=8, bend=0):
    """starts at 0,0 and runs to the right; fingers: (angle, start y, [palm bone, finger bones...], width)"""
    b = bone(0, 0, up, 0, w, C1)
    f = bone(up + 24, -gap, up + 24 + fore, -gap * .8, w * .62, C2) + bone(up + 24, gap, up + 24 + fore, gap * .8, w * .62, C2)
    x = up + 24 + fore + 20
    f += ''.join(circ(x + (i // 4) * clr * 2, (i % 4 - 1.5) * clr * 2, clr, C3) for i in range(cl))
    x += clr * 2 * ((cl - 1) // 4) + clr + 12
    for a, y0, ls, fw in fingers:
        px, py = x, y0
        for i, L in enumerate(ls):
            nx, ny = px + L * math.cos(math.radians(a)), py + L * math.sin(math.radians(a))
            f += bone(px, py, nx, ny, fw, C4 if i == 0 else C5)
            px, py = nx + (fw + 5) * math.cos(math.radians(a)), ny + (fw + 5) * math.sin(math.radians(a))
    return b + f
HAND = [(-38, -30, [38, 26, 20], 9), (-10, -20, [58, 32, 22, 16], 9), (-2, -7, [60, 36, 24, 17], 9), (6, 7, [56, 32, 22, 16], 9), (15, 20, [50, 24, 16, 13], 9)]
ARM = limb(150, 130, HAND)
FLIP = limb(44, 46, [(-16, -24, [26, 18, 14], 11), (-7, -14, [34, 26, 24, 22, 18, 14], 11), (0, 0, [34, 26, 24, 22, 18], 11), (8, 14, [32, 22, 18, 14], 11), (20, 24, [26, 16], 11)], 30, 18, 6, 9)
MOLE = limb(40, 50, [(-34, -30, [14, 14, 16], 12), (-14, -18, [16, 14, 12, 18], 13), (0, 0, [16, 14, 12, 20], 13), (14, 18, [16, 14, 12, 18], 13), (32, 30, [14, 12, 10, 14], 12)], 34, 16, 6, 9)
def batwing():
    f = limb(70, 120, [(-60, -14, [12, 16, 12], 6), (-12, -6, [90, 70, 60], 6), (8, 0, [110, 80, 60], 6), (34, 6, [105, 65, 50], 6), (62, 10, [100, 55, 45], 6)], 12, 8, 4, 6)
    skin = f'<path d="M0,0 L214,-10 L470,-60 Q470,0 500,40 Q420,80 410,150 Q350,140 330,215 Q200,120 0,110Z" fill="#8b6f63" opacity=".45"/>'
    return skin + f
def keyrow(y, names=('upper bone', 'two lower bones', 'small bones', 'palm bones', 'finger bones'), xs=(30, 185, 380, 530, 680), size=23):
    return ''.join(circ(x, y, 10, c) + big(x + 18, y + 8, n, size if size >= 23 else 23, INK, 'start') for x, c, n in zip(xs, (C1, C2, C3, C4, C5), names))
def key2(y=520, last='finger bones', palm='palm bones'):
    it = [(60, y, C1, 'one upper bone'), (300, y, C2, 'two lower bones'), (560, y, C3, 'small bones'), (110, y + 42, C4, palm), (430, y + 42, C5, last)]
    return ''.join(circ(x, yy, 11, c) + big(x + 20, yy + 8, n, 25, INK, 'start') for x, yy, c, n in it)

# animals, each about 200 wide round 0,0
def crow(bones=False):
    b = poly([(70, 10), (150, 40), (140, 62), (60, 40)], '#23252e') + el(10, 10, 85, 46, '#2b2d38', 12) + circ(-78, -42, 32, '#8a8d96') + path('M-100,-62 Q-80,-84 -54,-64 Q-60,-44 -106,-46Z', '#23252e')
    b += poly([(-106, -50), (-152, -36), (-106, -30)], '#3b3d48') + dot(-88, -46, 5, '#fff') + dot(-88, -46, 3) + path('M-30,-10 Q40,-30 100,40 Q30,50 -30,-10Z', '#3a3d4b')
    b += path('M0,54 L-4,96 M30,54 L28,96 M-18,98 L8,96 M14,98 L42,96', w=5)
    if bones: b += path('M-66,-30 Q-20,-20 84,28', w=9, col=BONE) + path('M-22,-8 L30,10 L-2,22 L60,36', w=7, col=BONE) + path('M10,40 L0,60 M34,42 L30,60', w=7, col=BONE)
    return b
def frog(bones=False):
    b = el(70, 50, 62, 22, '#6aa84f', -14) + path('M-60,40 Q-50,-40 20,-44 Q100,-20 96,50 Q20,70 -60,40Z', '#7fbf5a') + el(-50, -14, 50, 32, '#7fbf5a', -8) + circ(-56, -46, 14, '#7fbf5a') + dot(-58, -47, 7)
    b += path('M-96,-6 Q-70,8 -34,0', w=4) + tube('M-30,40 L-44,74 L-66,76', 9, '#7fbf5a') + tube('M70,58 L20,74 L90,80', 11, '#6aa84f')
    if bones: b += path('M-40,-26 Q10,-34 84,30', w=9, col=BONE) + path('M-28,34 L-42,68', w=6, col=BONE) + path('M76,50 L30,68 L80,76', w=6, col=BONE)
    return b
def ant():
    b = ''.join(path(f'M{x0},8 L{x1},{-16 if 0 else 34} L{x2},78', w=6) for x0, x1, x2 in ((-16, -46, -58), (0, -4, -10), (16, 44, 60)))
    return b + el(74, -2, 52, 32, '#7a4632') + el(0, 0, 34, 20, '#8b5238') + circ(-58, -8, 28, '#7a4632') + dot(-68, -14, 5, '#fff') + dot(-68, -14, 3) + path('M-72,-30 L-94,-62 L-124,-54 M-60,-34 L-72,-70 L-100,-78', w=5) + path('M-84,0 L-98,10', w=5)
def fish(f='#e0a64a'): return poly([(80, 0), (150, -46), (138, 0), (150, 46)], f) + el(0, 0, 105, 50, f) + path('M-20,-46 Q20,-86 50,-40', f) + path('M-52,-36 Q-34,0 -52,36', w=4) + dot(-78, -10, 7, '#fff') + dot(-78, -10, 4) + path('M-104,10 L-86,14', w=4)
def prawn(f='#f0a58a'):
    b = path('M-120,-6 Q-90,-44 -20,-44 Q80,-44 110,30 Q116,70 96,96 L60,86 Q70,56 50,38 Q10,16 -40,18 L-110,10Z', f) + path('M-20,-44 Q-34,-14 -36,18 M16,-42 Q4,-8 6,22 M48,-32 Q32,-2 34,28 M78,-14 Q56,10 54,42 M100,12 Q76,32 66,62', w=4)
    b += poly([(96, 96), (124, 128), (84, 132), (52, 120), (60, 86)], f) + dot(-96, -18, 7) + path('M-116,-4 Q-170,-40 -190,10 M-116,0 Q-170,0 -180,50', w=3) + path('M-124,-10 L-156,-26 L-116,-20', f)
    return b + ''.join(path(f'M{x},18 L{x - 12},44 L{x - 26},62', w=4) for x in (-92, -76, -60, -46)) + ''.join(path(f'M{x},{y} L{x - 12},{y + 20}', w=6) for x, y in ((-20, 20), (4, 24), (26, 30), (42, 44)))
def snail(): return path('M-110,50 Q-90,20 -60,18 L60,20 Q110,40 120,56 L-100,58Z', '#d8b48a') + path('M-96,34 L-116,-4 M-82,28 L-88,-10', w=5) + dot(-116, -6, 6) + dot(-88, -12, 6) + circ(20, -18, 52, '#b5764a') + path('M20,-18 m0,0 q16,-14 24,4 q2,26 -24,26 q-34,-2 -32,-34 q6,-36 42,-34', w=4)
def star(r=70): return f'<path class="o" d="M' + ' L'.join(f'{(r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5):.0f},{-(r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5):.0f}' for i in range(10)) + 'Z" fill="#ef8f4a"/>'
def jelly(): return ''.join(path(f'M{x},10 q-10,24 0,44 q10,20 0,40', w=4, col='#c77fb0') for x in (-44, -22, 0, 22, 44)) + path('M-70,12 Q-70,-64 0,-66 Q70,-64 70,12 Q50,0 35,12 Q18,0 0,12 Q-18,0 -35,12 Q-50,0 -70,12Z', '#efb9dc')
def sponge(): return path('M-46,70 Q-60,-30 -40,-60 L40,-60 Q60,-30 46,70Z', YEL) + el(0, -60, 40, 12, '#8a6a20') + ''.join(circ(x, y, 5, '#8a6a20') for x, y in ((-26, -24), (4, -34), (28, -10), (-8, 0), (-30, 22), (20, 26), (-4, 44), (32, 50)))
def flatworm(): return path('M-100,0 Q-94,-34 -60,-26 Q40,-40 104,2 Q40,38 -60,26 Q-94,32 -100,0Z', '#b98b5a') + dot(-74, -8, 5) + dot(-74, 8, 5) + path('M-20,0 L60,0', w=4)
def roundworm(): return tube('M-90,10 Q-60,-40 -25,0 T40,0 T100,-10', 9, '#e6d7b8')
def earthworm(): return tube('M-96,16 Q-50,-34 0,4 T100,0', 24, '#d98a84') + ''.join(path(f'M{x},{y - 12} l3,24', w=3) for x, y in ((-64, -6), (-46, -12), (-28, -8), (-10, 0), (10, 9), (30, 14), (50, 14), (70, 8), (86, 2)))
def dolphin(f='#8fa3b5'): return path('M30,-58 Q50,-104 92,-106 Q72,-78 92,-46Z', f) + path('M186,-4 Q226,-40 258,-34 Q236,-6 256,26 Q222,30 186,8Z', f) + path('M-200,0 Q-172,-16 -146,-24 Q-112,-66 -20,-66 Q90,-64 200,0 Q90,40 -30,44 Q-120,42 -150,14 L-198,10Z', f) + path('M-70,34 Q-40,92 0,96 Q-14,60 -16,38Z', f) + path('M-196,4 L-142,4', w=4) + dot(-122, -14, 7)
def shark(f='#9aa4ad'): return path('M20,-58 Q40,-112 74,-114 Q66,-76 84,-44Z', f) + path('M180,-6 L250,-92 Q226,-20 244,50 L180,10Z', f) + path('M-204,-4 Q-130,-64 -20,-62 Q90,-58 200,0 Q90,36 -30,44 Q-140,40 -204,-4Z', f) + path('M-70,34 Q-46,100 -6,106 Q-20,64 -16,38Z', f) + path('M-168,18 Q-146,22 -132,10', w=4) + dot(-142, -16, 7) + ''.join(path(f'M{x},-22 q-8,18 0,36', w=4) for x in (-102, -90, -78, -66, -54))
def embryo(f='#f0c6a4', cords=False, eye=True, bud=False):
    b = path('M0,-118 C120,-118 142,20 98,92 C66,146 0,156 -44,128 C-58,116 -50,100 -34,104 C4,112 34,88 42,48 C50,10 38,-18 6,-26Z', f) + el(-16, -76, 66, 52, f) + (circ(-40, -80, 11, '#3a3f58') if eye else '')
    b += ''.join(path(f'M{2 + i * 11},{-34 + i * 9} q-20,4 -24,16', w=5) for i in range(4))
    if bud: b += el(44, 74, 13, 9, '#c98d68', -50)
    b += el(58, -2, 14, 9, '#e0ab85', 20)
    if cords: b += path('M30,-112 C118,-106 130,16 88,86 C60,130 4,142 -38,122', w=9, col=BLUE) + path('M44,-88 C100,-76 110,14 72,76 C50,108 10,124 -18,116', w=8, col=ORG)
    return b

# people, kept simple
def face(x, y, s=1, hair='short', skin=SKIN):
    b = circ(-62, 6, 15, skin) + circ(62, 6, 15, skin)
    if hair == 'long': b += ''.join(path(f'M{k * 50},-50 Q{k * 92},0 {k * 84},120 Q{k * 66},134 {k * 52},118 L{k * 50},30Z', HAIR) for k in (-1, 1))
    b += el(0, 0, 62, 70, skin) + path('M-64,-6 Q-66,-82 0,-84 Q66,-82 64,-6 Q44,-44 0,-44 Q-44,-44 -64,-6Z', HAIR)
    if hair == 'long': b += circ(-62, 10, 13, skin) + circ(62, 10, 13, skin)
    return sc(b + el(-24, 2, 10, 8, '#fff') + el(24, 2, 10, 8, '#fff') + dot(-24, 2, 5) + dot(24, 2, 5) + path('M-3,14 q3,10 8,8', w=3) + path('M-18,38 Q0,50 18,38', w=4), x, y, s)
def bust(x, y, shirt, hair='short', s=1): return sc(rect(-24, 56, 48, 60, SKIN, 10) + path('M-120,250 L-110,140 Q-90,100 -30,98 Q0,120 30,98 Q90,100 110,140 L120,250Z', shirt) + face(0, 0, 1, hair), x, y, s)
def handpalm(touch=True, cord=False, mark=False, flat=True):
    f = ''.join(tube(d, 25, SKIN) for d in ('M120,-46 L268,-64', 'M130,-16 L296,-22', 'M126,14 L278,20'))
    if not touch: f += tube('M116,42 L236,62', 21, SKIN) + tube('M40,-50 L120,-116', 26, SKIN)
    f += path('M-360,-62 L-20,-44 Q20,-44 50,-62 Q90,-78 128,-62 Q148,0 134,56 Q90,80 40,62 Q10,46 -20,44 L-360,62Z', SKIN)
    if touch: f += tube('M118,52 Q196,70 190,34 Q180,8 148,22', 21, SKIN) + tube('M46,-46 Q104,-40 130,8', 26, SKIN)
    f += path('M-6,-36 Q2,0 -6,36', w=3)
    if cord: f += path('M-230,0 L-10,0', w=15, col='#8d5636') + path('M-230,-3 L-10,-3', w=7, col='#e2ab80')
    if mark: f += f'<circle cx="-50" cy="0" r="62" fill="none" stroke="{TEAL}" stroke-width="6" stroke-dasharray="12 9"/>'
    return f
def hand(x, y, s=1, rot=0, flip=False): return sc(''.join(tube(d, 20, SKIN) for d in ('M40,-26 L104,-32', 'M44,-6 L116,-8', 'M42,14 L108,18', 'M36,30 L88,42')) + tube('M-4,-28 L30,-66', 21, SKIN) + path('M-170,-30 L-30,-28 Q10,-46 46,-38 Q62,0 44,42 Q0,46 -30,30 L-170,32Z', SKIN), x, y, s, rot, flip)
def mirror(x, y, s=1, rot=0): return sc(rect(-10, 62, 20, 90, '#a9794a', 8) + circ(0, 0, 66, '#a9794a') + circ(0, 0, 54, '#dff1fa') + path('M-26,-18 L-4,-40 M-20,10 L24,-34', w=4, col='#fff'), x, y, s, rot)
def phone(x, y, w=150, h=270, inner=''): return rect(x, y, w, h, '#2a2f45', 18) + rect(x + 10, y + 16, w - 20, h - 42, '#eaf5fb', 6) + inner + circ(x + w / 2, y + h - 13, 6, '#8f95a3')
def ball(x, y, n, r=28): return circ(x, y, r, '#f3ead2') + path(f'M{x - r * .6},{y - r * .5} l{r * .5},{r * .3} M{x + r * .2},{y + r * .7} l{r * .4},-{r * .3}', w=2) + (big(x, y + 9, str(n), 25) if n else '')
def sock(f='#7cc4a8', x=0, y=0, op=1): return f'<path class="o" d="M{x - 60},{y - 170} L{x + 60},{y - 170} L{x + 60},{y + 60} Q{x + 70},{y + 90} {x + 150},{y + 96} Q{x + 190},{y + 130} {x + 150},{y + 170} L{x - 10},{y + 170} Q{x - 60},{y + 150} {x - 60},{y + 80}Z" fill="{f}" fill-opacity="{op}"/>' + rect(x - 66, y - 186, 132, 32, '#5aa88b', 8)
def eyecorner(x, y, s=1):
    b = path('M-170,20 Q-40,-110 150,10 Q20,90 -130,48 Q-160,44 -170,20Z', '#fff') + circ(10, -4, 52, '#6b4028') + circ(10, -4, 24, INK) + dot(24, -20, 8, '#fff')
    b += path('M-132,-8 Q-104,18 -124,49 Q-148,46 -166,24 Q-150,2 -132,-8Z', '#f08fa4') + el(-152, 24, 13, 10, '#d9607a') + path('M-180,18 Q-40,-130 164,8', w=8) + path('M-150,-70 Q0,-170 150,-60', w=16, col=HAIR)
    return sc(b, x, y, s)
def croweye(x, y, s=1): return sc(circ(0, 0, 150, '#3a3d4b') + circ(0, 0, 84, '#3b2a20') + circ(0, 0, 44, INK) + dot(22, -22, 10, '#fff') + f'<path class="o" d="M-50,-68 A84,84 0 0 0 -50,68 Q34,30 20,-82 Q-20,-88 -50,-68Z" fill="#dfe9ee" opacity=".92"/>' + f'<circle class="o n" cx="0" cy="0" r="84"/>', x, y, s)
def giraffe():
    b = ''.join(tube(f'M{x},400 L{x},560', 18, '#e9c46a') for x in (150, 190, 340, 378)) + path('M120,350 Q130,290 260,290 L330,280 L560,70 L612,112 L420,340 Q420,420 380,424 L170,420 Q120,410 120,350Z', '#f0cf7c')
    b += ''.join(el(x, y, 17, 13, '#b98b3f') for x, y in ((180, 340), (230, 380), (240, 325), (300, 390), (290, 330), (560, 145), (395, 250))) + path('M556,74 Q570,30 620,40 L700,74 Q712,96 690,104 L612,112Z', '#f0cf7c') + dot(630, 64, 7) + path('M588,38 L584,10 M606,36 L606,8', w=7) + path('M120,350 L100,420', w=6)
    return b
def dna(x, y, n=6, s=1):
    b = ''.join(thin(-34 * math.cos(i * .8), i * 26, 34 * math.cos(i * .8), i * 26, (RED, BLUE, GREEN, YEL)[i % 4], 9) for i in range(n))
    a = [(34 * math.cos(i * .2), i * 6.5) for i in range(n * 4 - 2)]
    f = lambda k: '<polyline points="' + ' '.join(f'{k * p:.0f},{r:.0f}' for p, r in a) + f'" fill="none" stroke="{INK}" stroke-width="7"/>'
    return sc(b + f(1) + f(-1), x, y, s)
def mango(x, y, s=1, stalk=True, f='#d9a63a'): return sc(path('M0,46 Q-44,30 -36,-10 Q-26,-44 8,-40 Q30,-36 26,-14 Q34,20 0,46Z', f) + (path('M8,-40 Q14,-64 36,-62', w=6, col=f) if stalk else ''), x, y, s)
def arrowc(d, col=TEAL, w=7): return path(d, w=w, col=col, extra=f'marker-end="url(#{"r" if col == RED else "t"})"')
DEF = f'<defs><marker id="t" markerWidth="8" markerHeight="8" refX="4" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7z" fill="{TEAL}"/></marker><marker id="r" markerWidth="8" markerHeight="8" refX="4" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7z" fill="{RED}"/></marker></defs>'

# ---- opening
P['hook'] = sc(handpalm(cord=True), 410, 180, 1) + sc(handpalm(), 410, 430, 1) + big(190, 280, 'a cord in the middle', 28) + big(190, 530, 'no cord', 28) + path('M210,252 L290,196', w=4, extra='marker-end="url(#a)"')
fore = lambda: sc(handpalm(touch=False), 430, 300, 1.1) + path('M70,300 Q130,262 230,290 L236,306 Q130,338 70,300Z', '#d9534a') + path('M232,298 L470,300', w=10, col='#f7ecd0') + path('M470,300 L530,270 M470,300 L540,296 M470,300 L534,324', w=5, col='#f7ecd0')
P['intro'] = P['expl.14.1'] = fore() + lab(150, 170, 'muscle', 150, 182, 150, 290) + lab(360, 170, 'tendon', 360, 182, 360, 297) + lab(400, 480, 'wrist', 412, 450, 412, 352) + big(590, 480, 'palm', 25) + head('The palmaris longus muscle')

# ---- cards
def kid(bones=True):
    b = face(0, -170, .8) + path('M-52,-104 L52,-104 L46,40 L-46,40Z', BLUE) + tube('M-50,-92 L-84,30', 20, SKIN) + tube('M50,-92 L84,30', 20, SKIN) + tube('M-24,42 L-28,170', 26, '#5b6690') + tube('M24,42 L28,170', 26, '#5b6690')
    if bones: b += path('M0,-108 L0,40', w=10, col=BONE) + ''.join(path(d, w=7, col=BONE) for d in ('M-50,-90 L-66,-32', 'M-68,-26 L-84,26', 'M50,-90 L66,-32', 'M68,-26 L84,26', 'M-22,48 L-25,104', 'M-26,112 L-28,166', 'M22,48 L25,104', 'M26,112 L28,166'))
    return b
trio = lambda: sc(crow(True), 155, 210, .95) + sc(frog(True), 160, 440, 1) + sc(kid(), 400, 335, 1)
P['expl.0'] = P['term.0'] = trio() + big(155, 345, 'crow', 26) + big(160, 555, 'frog', 26) + big(400, 555, 'you', 26) + thin(520, 90, 520, 560) + sc(ant(), 665, 330, 1.05) + big(665, 460, 'ant', 26) + big(265, 50, 'backbone and four limbs', 28) + lines(662, 120, ['no backbone,', 'hard coat outside'], 27)
def qrow(y, n, s, pic): return circ(60, y, 24, YEL) + big(60, y + 10, str(n), 28) + big(100, y + 9, s, 27, INK, 'start') + pic
P['expl.0.0'] = (qrow(70, 1, 'How many layers of cells?', circ(680, 70, 42, BLUE) + circ(680, 70, 30, RED) + circ(680, 70, 17, YEL)) + qrow(185, 2, 'One gut opening, or two?', rect(590, 155, 60, 62, YEL, 20) + f'<rect x="594" y="146" width="52" height="24" fill="#fff6e0"/>' + rect(690, 168, 84, 32, YEL, 2))
    + qrow(300, 3, 'A liquid space around the gut?', circ(680, 300, 44, PINK) + circ(680, 300, 33, '#bfe3f5') + circ(680, 300, 14, YEL)) + qrow(415, 4, 'Where does the nerve cord run?', el(680, 415, 62, 30, PINK) + path('M626,404 Q680,384 734,404', w=7, col=BLUE)) + qrow(530, 5, 'Hard parts inside or outside?', rect(600, 505, 70, 50, PINK, 18) + bone(618, 530, 652, 530, 9, BONE) + rect(700, 505, 70, 50, '#7a4632', 18) + rect(712, 516, 46, 28, PINK, 10)))
P['expl.1'] = head('When is each part made?') + path('M60,300 L740,300', w=8, extra='marker-end="url(#a)"') + big(110, 350, 'first days', 26) + big(700, 372, 'birth', 26) + circ(130, 300, 14, RED) + circ(390, 300, 14, YEL) + circ(620, 300, 14, GREEN) + lines(150, 160, ['the layout:', 'head end, back,', 'left and right'], 26) + lines(390, 160, ['muscles,', 'nerves, bones'], 26) + lines(630, 160, ['colour of fur', 'or feathers'], 26) + ''.join(thin(x, 240, x, 282) for x in (130, 390, 620)) + lines(150, 430, ['everything later', 'depends on it'], 27, TEAL) + big(600, 430, 'hardly anything', 27, TEAL) + big(600, 464, 'depends on it', 27, TEAL)
def layers(x, mid): return circ(x, 280, 130, BLUE) + circ(x, 280, 108, RED if mid else JELLY) + circ(x, 280, 62, YEL) + circ(x, 280, 40, '#fff6e0')
P['expl.2'] = head('Two embryos, cut open') + layers(155, 0) + layers(645, 1) + lines(200, 480, ['jellyfish', 'two layers, with jelly between'], 26) + lines(645, 480, ['frog', 'three layers'], 26) + lab(400, 150, 'outer layer', 322, 150, 244, 194) + thin(478, 150, 556, 194) + dot(556, 194, 5) + lab(400, 240, 'jelly', 362, 234, 240, 258) + lab(400, 312, 'middle layer', 486, 304, 560, 290) + lab(400, 400, 'inner layer', 326, 392, 199, 306) + thin(474, 392, 601, 306) + dot(601, 306, 5)
P['expl.2.0'] = P['term.3'] = head('What each layer builds in you') + ''.join(rect(50, y, 300, 110, c, 20) + big(200, y + 64, n, 29) + path(f'M362,{y + 55} L420,{y + 55}', w=6, extra='marker-end="url(#a)"') + lines(440, y + 46, t, 28, INK, 'start', 36) for y, c, n, t in ((90, BLUE, 'outer layer', ['skin, brain', 'and nerves']), (250, RED, 'middle layer', ['muscles, bones, blood,', 'heart and kidneys']), (410, YEL, 'inner layer', ['lining of the gut', 'and the lungs'])))
def anemone(): return ''.join(tube(f'M{x},-90 Q{x * 1.6},-150 {x * 2.3},-{h}', 13, '#ef8f7a') for x, h in ((-62, 130), (-36, 180), (36, 180), (62, 130))) + rect(-80, -100, 160, 260, '#ef8f7a', 26) + path('M-26,-102 L-26,-60 Q-52,-50 -52,0 L-52,90 Q-50,124 0,124 Q50,124 52,90 L52,0 Q52,-50 26,-60 L26,-102', YEL) + rect(-110, 156, 220, 30, '#9a8a78', 10)
P['expl.3'] = sc(anemone(), 200, 310) + big(200, 390, 'gut', 26) + arrowc('M150,90 Q176,120 188,190') + arrowc('M214,190 Q226,120 262,84', RED) + big(96, 84, 'food in', 25) + big(345, 62, 'waste out', 25) + big(200, 545, 'sea anemone: one opening', 26) + rect(480, 270, 250, 80, '#d98a84', 38) + rect(472, 296, 266, 28, YEL, 3) + big(605, 318, 'gut', 24) + arrowc('M428,310 L462,310') + arrowc('M746,310 L776,310', RED) + big(450, 250, 'food in', 25) + big(725, 250, 'waste out', 25) + big(484, 390, 'mouth', 25) + big(728, 390, 'anus', 25) + big(605, 545, 'earthworm: two openings', 26) + DEF
P['expl.3.0'] = head('Your gut, drawn straight') + ''.join(rect(x, 220, 158, 120, c, 4) + lines(x + 79, 162, n, 25, gap=30) + lines(x + 79, 395, t, 25) for x, c, n, t in ((70, '#f7d6a0', ['', 'mouth'], ['grinds']), (236, ORG, ['', 'stomach'], ['breaks down']), (402, YEL, ['small', 'intestine'], ['breaks down', 'more, takes', 'food into', 'the blood']), (568, GREEN, ['large', 'intestine'], ['takes back', 'water']))) + arrowc('M20,280 L54,280') + arrowc('M740,280 L772,280', RED) + DEF
P['expl.4'] = head('Cut across, like a cucumber slice') + circ(210, 290, 160, PINK) + circ(210, 290, 122, '#bfe3f5') + circ(210, 290, 52, YEL) + big(210, 299, 'gut', 26) + lines(210, 510, ['earthworm'], 28) + el(630, 290, 140, 42, PINK) + ''.join(circ(x, y, 8, '#f7cdd6') for x, y in ((530, 290), (560, 272), (565, 308), (690, 272), (700, 306), (735, 290), (595, 265), (660, 318), (600, 318))) + el(630, 290, 30, 13, YEL) + big(630, 510, 'flatworm', 28) + lab(420, 120, 'body wall', 352, 120, 300, 155) + lab(430, 205, ['liquid'], 394, 200, 310, 250) + lab(640, 190, ['cells all the way'], 640, 200, 570, 288 - 10) + lab(560, 400, 'gut', 566, 376, 624, 294)
P['expl.5'] = sc(fish('#f0c98a'), 400, 160, 1.5) + path('M262,126 Q400,96 520,140', w=10, col=BLUE) + sc(prawn(), 400, 420, 1.15) + path('M282,434 L352,436 Q440,436 462,466 Q474,490 480,520', w=10, col=BLUE) + big(110, 170, 'fish', 30) + big(110, 430, 'prawn', 30) + lab(700, 40, 'nerve cord', 626, 42, 500, 126) + lab(660, 470, 'nerve cord', 592, 462, 476, 490) + big(700, 72, 'along the back', 25) + big(662, 502, 'along the belly', 25)
P['expl.5.0'] = head('Cut open to see the hard part') + rect(40, 170, 320, 130, SKIN, 60) + rect(70, 196, 250, 78, '#e58a80', 36) + bone(100, 235, 200, 235, 24, BONE) + bone(228, 235, 290, 235, 22, BONE) + big(200, 420, 'your finger', 28) + lab(110, 120, 'bone', 120, 130, 150, 230) + lab(270, 120, 'soft parts', 270, 130, 262, 205) + big(200, 460, 'hard part inside', 26, TEAL) + rect(440, 170, 320, 130, '#c8553d', 50) + rect(466, 196, 268, 78, '#f6c9b8', 32) + path('M600,172 L600,298', w=8, col='#8d3525') + big(600, 420, "crab's leg", 28) + lab(510, 120, 'hard coat', 510, 130, 520, 182) + lab(680, 120, 'muscle', 680, 130, 676, 232) + big(600, 460, 'hard part outside', 26, TEAL)
def cellring(cx, cy, gap=()):
    return ''.join(circ(cx + 82 * math.sin(a), cy - 82 * math.cos(a), 12, BLUE) for i in range(20) for a in [i * math.pi / 10] if i not in gap)
P['expl.6'] = head("How a sea urchin's embryo makes the gut") + cellring(140, 240) + cellring(400, 240, (9, 10, 11)) + ''.join(circ(400 + dx, y, 11, YEL) for y in (312, 288, 264, 240) for dx in (-27, 27)) + circ(388, 218, 11, YEL) + circ(412, 218, 11, YEL) + cellring(660, 240, (9, 10, 11, 19, 0, 1)) + ''.join(circ(660 + dx, y, 11, YEL) for y in (312, 288, 264, 240, 216, 192, 168) for dx in (-27, 27)) + lines(140, 470, ['1. a hollow', 'ball of cells'], 26) + lines(400, 470, ['2. a dent', 'pushes in'], 26) + lines(660, 470, ['3. a second', 'opening forms'], 26) + arrowc('M244,240 L286,240') + arrowc('M504,240 L546,240') + lab(530, 395, 'first opening: becomes the anus', 430, 368, 400, 336) + thin(620, 368, 658, 336) + dot(660, 336, 5) + lab(600, 110, 'second opening: the mouth', 660, 120, 660, 152) + DEF
P['expl.6.0'] = el(400, 310, 150, 215, '#f0c6a4') + path('M400,350 L400,505', w=14, col='#a5532f') + lab(150, 120, 'head end', 210, 120, 372, 130) + lab(640, 470, ['cells move in', 'along this line'], 548, 462, 408, 440) + lab(150, 500, 'tail end', 206, 498, 366, 510)
nine = [('sponge', 'sponges', sponge(), .72), ('jellyfish', 'cnidarians', jelly(), .58), ('flatworm', 'flatworms', flatworm(), .85), ('roundworm', 'roundworms', roundworm(), .9), ('earthworm', 'annelids', earthworm(), .9), ('snail', 'molluscs', snail(), .8), ('ant', 'arthropods', ant(), .68), ('starfish', 'echinoderms', star(), .78), ('crow', 'chordates', crow(), .52)]
P['expl.7'] = ''.join(rect(14 + 262 * (i % 3), 12 + 196 * (i // 3), 248, 184, PAPER, 14) + sc(b, 138 + 262 * (i % 3), 76 + 196 * (i // 3), s) + big(138 + 262 * (i % 3), 184 + 196 * (i // 3), n, 27, TEAL) + big(138 + 262 * (i % 3), 154 + 196 * (i // 3), a, 23) for i, (a, n, b, s) in enumerate(nine))
P['expl.7.0'] = ''.join(rect(60 + 42 * (i % 10), 90 + 42 * (i // 10), 36, 36, ORG if i < 80 else BLUE, 4) for i in range(100)) + lines(650, 220, ['about 80:', 'arthropods'], 29) + rect(520, 196, 30, 30, ORG, 4) + lines(650, 440, ['about 20:', 'all the others'], 29) + rect(520, 416, 30, 30, BLUE, 4) + big(400, 560, 'Each square stands for 1 in every 100 kinds', 27)
P['expl.8'] = sc(embryo(cords=True), 390, 310, 1.7) + lab(660, 120, 'nerve cord', 580, 124, 555, 180) + lab(680, 400, 'notochord', 620, 380, 555, 330) + big(680, 432, '(the firm rod)', 25) + lab(130, 360, 'throat folds', 200, 340, 372, 276) + lab(120, 540, 'tail', 160, 532, 322, 520)
P['expl.8.0'] = path('M60,300 Q200,200 420,210 Q620,220 750,300 Q620,380 420,386 Q200,390 60,300Z', '#f3dcc6') + path('M90,284 Q240,232 420,236 Q600,244 716,294', w=9, col=BLUE) + path('M84,300 Q240,262 420,266 Q600,272 730,300', w=10, col=ORG) + ''.join(path(f'M{x},300 l-14,48', w=6) for x in range(160, 380, 24)) + lab(400, 130, 'nerve cord', 400, 142, 400, 232) + lab(650, 130, 'notochord', 640, 142, 560, 268) + lab(230, 470, 'slits in the throat', 250, 440, 260, 340) + lab(520, 470, 'anus', 530, 440, 560, 366) + lab(690, 470, 'tail', 690, 440, 680, 316) + head('A lancelet, seen from the side')
side = path('M250,140 Q250,50 350,46 Q450,46 462,140 Q466,200 430,230 L440,290 Q500,320 500,400 L496,570 L300,570 L300,400 Q290,330 322,290 L324,250 Q280,262 262,236 L264,206 L240,196 L254,166Z', SKIN)
P['expl.9'] = side + path('M290,130 Q290,76 356,74 Q432,76 430,140 Q420,176 380,170 Q310,170 290,130Z', '#bcdcf2') + path('M400,160 Q404,220 424,300 Q456,380 450,540', w=13, col=BLUE) + ''.join(rect(418 + min(i * 6, 24), 268 + i * 31, 38, 19, BONE, 5) + rect(420 + min(i * 6, 24), 287 + i * 31, 34, 9, ORG, 3) for i in range(8)) + path('M462,520 q8,22 -4,40', w=14, col=BONE) + el(378, 176, 12, 18, '#a8683f') + path('M272,228 L350,214 L372,186', w=9, col=BONE) + lab(620, 90, 'brain', 578, 84, 412, 110) + lab(640, 220, ['spinal cord'], 560, 214, 414, 226) + lab(640, 350, ['soft discs', 'between bones'], 560, 356, 466, 354) + lab(640, 540, 'tailbone', 574, 534, 470, 540) + lab(110, 150, ['tiny bones', 'in the ear'], 186, 160, 368, 176) + lab(110, 300, 'jaw', 142, 288, 296, 226)
P['expl.10'] = P['term.18'] = sc(dolphin(), 380, 170, 1.35) + sc(shark(), 380, 440, 1.35) + big(150, 290, 'dolphin', 30) + big(150, 550, 'shark', 30) + big(660, 60, 'fin on the back', 25) + thin(556, 56, 502, 62)
def sharkfin(): return path('M0,-44 Q150,-60 250,50 Q120,60 0,50Z', '#c9d2d8') + ''.join(bone(0, y, 30, y, 17, '#dfe7ea') for y in (-26, 0, 26)) + ''.join(bone(50, -34 + i * 15, 90 + 20 * (3 - abs(i - 2)) + i * 8, -28 + i * 16, 7, '#dfe7ea') for i in range(5))
COW = limb(90, 100, [(-5, -7, [90, 22, 16, 14], 12), (5, 7, [90, 22, 16, 14], 12)], 26, 8, 6, 8)
P['expl.10.0'] = path('M30,66 Q260,-10 430,60 Q500,100 440,140 Q280,210 30,152Z', '#a9bccb') + sc(FLIP, 70, 108, 1) + big(650, 110, "dolphin's flipper", 27) + sc(COW, 60, 260, 1) + big(640, 265, "cow's front leg", 27) + sc(sharkfin(), 70, 390) + lines(620, 385, ["shark's front fin:", 'rods of cartilage,', 'no bones'], 27) + key2(512, 'finger or toe bones', 'long bones')
P['expl.11'] = P['term.11'] = sc(ARM, 20, 120, .68) + big(190, 215, 'your arm', 27) + sc(batwing(), 415, 66, .71) + big(600, 260, "bat's wing", 27) + path('M14,332 Q220,262 350,322 Q412,362 366,404 Q240,462 14,416Z', '#a9bccb') + sc(FLIP, 40, 372, .9) + big(190, 470, "whale's flipper", 27) + sc(MOLE, 470, 365, 1.05) + big(600, 470, "mole's hand", 27) + key2(520)
P['term.10'] = sc(ARM, 40, 120, .95) + big(660, 120, 'your arm', 28) + sc(batwing(), 40, 260, 1.05) + big(670, 340, "bat's wing", 28) + key2(520)
P['expl.11.0'] = path('M60,330 Q40,140 180,100 Q330,90 340,200 Q300,340 110,370Z', '#f2a04a') + ''.join(path(d, w=4) for d in ('M80,350 Q120,200 240,106', 'M84,350 Q180,240 330,160', 'M88,354 Q200,300 322,250', 'M84,346 Q80,220 130,120', 'M180,240 L230,180')) + lines(200, 440, ["butterfly's wing:", 'thin sheet, no bones'], 27) + ''.join(path(f'M{x},{y} Q{x + 30},{y + 90} {x + 60 + i * 5},{380 + i * -18} Q{x + 50},{y + 60} {x + 24},{y}Z', '#3a3d4b') for i, (x, y) in enumerate([(470, 230), (500, 226), (530, 218), (560, 204), (590, 188), (616, 174), (642, 168), (664, 164)])) + path('M440,210 Q460,250 560,236 Q640,210 700,170 L690,140 Q600,150 530,190Z', '#5a5d6b') + bone(452, 214, 510, 190, 15, C1) + bone(528, 200, 612, 168, 8, C2) + bone(524, 216, 614, 184, 8, C2) + circ(630, 172, 8, C3) + bone(648, 166, 676, 156, 9, C4) + bone(688, 152, 704, 146, 7, C5) + lines(590, 440, ["crow's wing:", 'arm bones and feathers'], 27)
def backfin(f): return path('M60,300 Q100,120 240,90 Q210,200 290,300Z', f) + path('M10,300 Q170,280 340,300 L340,350 L10,350Z', f)
P['expl.11.1'] = backfin('#8fa3b5') + sc(backfin('#b9c2c9') + ''.join(bone(96 + i * 30, 290, 130 + i * 18, 150 + (i == 0) * 50 + (i > 3) * 50 + (i > 4) * 30, 8, '#eef3f5') for i in range(6)), 430, 0) + lines(180, 410, ["dolphin's back fin:", 'nothing stiff inside'], 27) + lines(610, 410, ["shark's back fin:", 'rods inside'], 27)
tick = lambda x, y: path(f'M{x - 16},{y} L{x - 4},{y + 14} L{x + 20},{y - 18}', w=8, col='#3b8f3a')
cross = lambda x, y: path(f'M{x - 14},{y - 14} L{x + 14},{y + 14} M{x + 14},{y - 14} L{x - 14},{y + 14}', w=8, col=RED)
P['expl.12'] = big(400, 44, 'Is it the same part as your arm?', 30) + lines(470, 100, ["bat's", 'wing'], 27) + lines(680, 100, ["butterfly's", 'wing'], 27) + ''.join(rect(30, y, 740, 110, PAPER, 12) + lines(50, y + 48, t, 26, INK, 'start') + tick(470, y + 55) + cross(680, y + 55) for y, t in ((150, ['Does it sit in', 'the same place?']), (275, ['Is it made of the', 'same pieces?']), (400, ['Does it grow in', 'the same way?']))) + tick(260, 560) + big(290, 568, 'yes', 26, INK, 'start') + cross(450, 560) + big(480, 568, 'no', 26, INK, 'start')
LEG = limb(170, 150, [(-16, -24, [56, 24, 16], 13), (-7, -11, [60, 20, 12, 10], 9), (0, 1, [58, 18, 11, 9], 9), (7, 13, [54, 16, 10, 8], 9), (14, 25, [50, 14, 8, 7], 9)], 22, 15, 7, 11)
P['expl.13'] = sc(ARM, 60, 190, 1.15) + big(110, 110, 'arm', 30) + sc(LEG, 60, 380, 1.15) + big(110, 310, 'leg', 30) + key2(510, 'finger or toe bones', 'palm or sole bones') + head('The same order, drawn straight')
P['expl.14'] = P['term.13'] = eyecorner(210, 250, 1) + big(210, 60, 'your eye', 28) + lab(120, 500, ['a small pink fold'], 90, 470, 86, 280) + croweye(600, 250, 1) + big(600, 60, "a crow's eye", 28) + lab(590, 540, 'third eyelid, half across', 560, 512, 560, 270)
def hair(x, up): return f'<path d="M{x - 150},250 ' + (f'Q{x - 50},250 {x - 20},222 Q{x},206 {x + 20},222 Q{x + 50},250' if up else f'L{x},250 L') + f' {x + 150},250 L{x + 150},480 L{x - 150},480Z" fill="#e0ab85" stroke="{INK}" stroke-width="4"/>' + (path(f'M{x - 6},400 L{x},110', w=8, col=HAIR) + path(f'M{x - 70},262 L{x - 10},340', w=20, col='#d9534a') if up else path(f'M{x - 6},400 Q{x},250 {x + 120},170', w=8, col=HAIR) + path(f'M{x - 96},262 L{x - 8},370', w=12, col='#d9534a'))
P['expl.14.0'] = head('A hair in the skin, cut open') + hair(210, False) + hair(590, True) + big(210, 530, 'muscle resting', 27) + big(590, 530, 'muscle pulled short', 27) + lab(70, 200, 'muscle', 90, 210, 130, 284) + lab(690, 150, 'hair', 660, 145, 596, 150) + lab(700, 210, 'bump', 690, 218, 616, 224)
P['expl.14.1'] = P['intro']
P['expl.15'] = ''.join(rect(14 + 262 * i, 80, 248, 470, PAPER, 14) + sc(embryo(f), 134 + 262 * i, 270, .95) + big(138 + 262 * i, 525, n, 30) + lab(58 + 262 * i, 340, 'folds', 66 + 262 * i, 314, 124 + 262 * i, 262) + lab(54 + 262 * i, 450, 'tail', 60 + 262 * i, 424, 94 + 262 * i, 386) for i, (f, n) in enumerate((('#cfd9a8', 'fish'), ('#f5dd90', 'chick'), ('#f0c6a4', 'human')))) + head('Three embryos at an early stage')
P['expl.15.0'] = sc(embryo('#c3cfd8', bud=True), 380, 300, 1.7) + lab(650, 510, ['bud of a', 'hind leg'], 590, 496, 462, 432) + lab(680, 220, ['bud of', 'a flipper'], 620, 226, 492, 292) + lab(130, 540, 'tail', 166, 530, 312, 510)
P['expl.16'] = (lambda rows: ''.join(big(110, y + 12, n, 29) + ''.join(rect(215 + i * 54, y - 26, 48, 52, '#fff' if s == rows[0][1][i] else YEL, 6) + big(239 + i * 54, y + 11, s, 29) for i, s in enumerate(t)) for y, (n, t) in zip((150, 260, 370), rows)))([('whale', 'ATCGGATCAT'), ('hippo', 'ATCGCATCAT'), ('horse', 'TTCGCATGAA')]) + rect(150, 470, 36, 36, YEL, 6) + big(200, 498, "a letter that differs from the whale's", 27, INK, 'start') + big(400, 560, 'letters made up, to show the idea', 25, TEAL) + head('Comparing a stretch of DNA')
def astr(two): return rect(-50, -90, 100, 180, BONE, 20) + el(-32, -92, 32, 36, BONE) + el(32, -92, 32, 36, BONE) + path('M0,-108 L0,-66', w=5) + ((el(-32, 92, 32, 34, BONE) + el(32, 92, 32, 34, BONE) + path('M0,68 L0,110', w=5)) if two else rect(-56, 66, 112, 34, BONE, 4))
P['expl.16.0'] = head('One ankle bone, seen from the front') + sc(astr(1), 140, 270) + sc(astr(1), 390, 270) + sc(astr(0), 650, 270) + big(140, 460, 'early whale', 27) + big(390, 460, 'deer', 27) + big(650, 460, 'horse', 27) + lines(265, 510, ['rounded like a pulley', 'at both ends'], 26, TEAL) + lines(650, 510, ['flat at', 'one end'], 26, TEAL) + thin(530, 110, 530, 560)
fly = ''.join(path(d, w=7) for d in ('M330,330 L290,420 L250,480', 'M380,340 L380,430 L370,500', 'M430,330 L470,420 L510,480')) + el(520, 290, 130, 62, '#b98b5a') + ''.join(path(f'M{x},236 Q{x + 14},290 {x},344', w=5) for x in (480, 530, 580)) + el(370, 290, 76, 62, '#a9794a') + circ(260, 290, 52, '#b98b5a') + el(236, 274, 28, 36, RED) + path('M214,312 L186,330 M216,300 L180,296', w=5) + f'<path class="o" d="M380,240 Q520,80 680,130 Q660,220 420,262Z" fill="#dff1fa" fill-opacity=".85"/>' + path('M400,246 Q540,150 660,140', w=3) + circ(560, 150, 20, RED) + circ(470, 420, 17, RED)
P['expl.17'] = fly + lab(110, 180, ['normal eye'], 130, 192, 218, 262) + lab(660, 60, ['extra eye on a wing'], 610, 70, 566, 136) + lab(640, 460, ['extra eye', 'on a leg'], 570, 448, 492, 424)
def stripes(a, body, y): return body + ''.join(path(f'M{x0},{y + dy} L{x1},{y + dy}', w=13, col=c) for c, dy, x0, x1 in a)
def planbox(x, order, name): 
    cols = {'nerve cord': BLUE, 'gut': YEL, 'heart': RED}
    return rect(x, 120, 330, 300, PAPER, 20) + ''.join(rect(x + 30, 150 + i * 84, 270, 62, cols[o], 30) + big(x + 165, 190 + i * 84, o, 27) for i, o in enumerate(order)) + big(x + 165, 470, name, 29)
P['expl.18'] = planbox(40, ['heart', 'gut', 'nerve cord'], 'prawn') + planbox(430, ['nerve cord', 'gut', 'heart'], 'fish') + big(400, 82, 'back', 29, TEAL) + big(400, 548, 'belly', 29, TEAL) + sc(prawn(), 206, 530, .42) + sc(fish(), 596, 532, .5)
P['expl.19'] = giraffe() + path('M610,62 Q560,90 520,140 L380,290 Q350,330 372,346 Q398,352 400,322 L545,160 L580,118 L622,90', w=7, col='#d1243a') + circ(374, 326, 15, BLUE) + lab(560, 420, ['blood vessel', 'near the heart'], 490, 404, 384, 336) + lab(260, 110, ['the nerve goes', 'down the neck', 'and back up'], 352, 130, 470, 190) + lab(690, 190, ['voice box'], 680, 166, 626, 94) + lab(450, 40, 'brain', 490, 34, 604, 56)
P['expl.19.0'] = sc(fish('#f0c98a'), 400, 300, 3) + el(215, 225, 38, 18, '#bcdcf2') + circ(262, 395, 24, '#d9534a') + path('M262,372 Q268,330 300,306', w=10, col=BLUE) + path('M240,238 Q300,250 306,292 Q304,330 282,342', w=7, col='#d1243a') + lab(130, 130, 'brain', 150, 142, 206, 216) + lab(480, 250, 'the nerve', 420, 244, 306, 276) + ''.join(path(f'M{246 + i * 9},{318 + i * 3} q-10,16 -2,34', w=5, col='#c0455a') for i in range(3)) + lab(160, 520, 'heart', 176, 496, 250, 404) + lab(500, 340, ['blood vessel'], 418, 334, 288, 316) + lab(430, 420, 'gill', 400, 410, 264, 346)
P['expl.20'] = ''.join(rect(40 + 250 * i, 90, 220, 260, PAPER, 16) for i in range(3)) + bone(105, 270, 195, 160, 26, BONE) + big(150, 400, 'the bones?', 27) + dna(400, 140, 7, 1) + big(400, 400, 'the genes?', 27) + sc(embryo(), 640, 215, .7) + big(650, 400, 'how it grows?', 27) + q(400, 530, 100) + big(400, 60, "What makes two parts 'the same'?", 30)
P['term.1'] = rect(60, 90, 680, 400, '#e6f2fb', 24) + big(400, 70, 'arthropods', 32) + sc(ant(), 190, 290, .95) + big(190, 440, 'ant', 27) + ''.join(path(f'M{400 + k * 40},{290 + i * 8} L{400 + k * (86 + i * 6)},{268 + i * 30} L{400 + k * (92 + i * 10)},{310 + i * 24}', w=7) for k in (-1, 1) for i in range(4)) + ''.join(path(f'M{400 + k * 34},262 L{400 + k * 70},220', w=10) + path(f'M{400 + k * 70},226 q{k * 34},-16 {k * 10},-46 q{-k * 30},8 {-k * 10},46Z', RED) for k in (-1, 1)) + el(400, 290, 62, 42, RED) + dot(384, 268, 6) + dot(416, 268, 6) + big(400, 440, 'crab', 27) + ''.join(path(f'M{620 + k * 12},{258 + i * 9} L{620 + k * 58},{218 + i * 30} L{620 + k * 84},{262 + i * 36}', w=6) for k in (-1, 1) for i in range(4)) + el(620, 326, 42, 50, '#6b4a8c') + circ(620, 264, 28, '#8160a5') + dot(610, 254, 4, '#fff') + dot(630, 254, 4, '#fff') + big(620, 440, 'spider', 27)
P['term.9'] = sc(crow(), 150, 210, .9) + path('M92,184 Q140,192 224,234', w=8, col=ORG) + big(150, 345, 'crow', 26) + sc(shark(), 420, 190, .72) + path('M330,164 Q430,150 556,190', w=8, col=ORG) + big(420, 345, 'shark', 26) + sc(kid(False), 680, 250, .78) + path('M680,172 L680,282', w=8, col=ORG) + big(680, 420, 'you', 26) + thin(40, 450, 760, 450) + lines(250, 500, ['chordates: a rod along the', 'back at some time of life'], 25) + el(620, 520, 48, 30, RED) + ''.join(path(f'M{620 + k * 40},{520 + i * 8} l{k * 30},{-10 + i * 14} l{k * 8},22', w=5) for k in (-1, 1) for i in range(3)) + dot(606, 504, 5) + dot(634, 504, 5) + big(740, 500, 'crab:', 24) + big(742, 530, 'none', 24)

# ---- things needed
P['flow.e1'] = table(330) + sheet(330, 360, 190, 200) + ''.join(thin(330, 400 + i * 40, 520, 400 + i * 40) for i in range(4)) + ''.join(thin(368 + i * 38, 360, 368 + i * 38, 560) for i in range(4)) + pencil(560, 540, 130, -20) + phone(80, 360, 90, 170) + mirror(250, 420, .7) + sc(face(0, 0), 200, 180, .8) + sc(face(0, 0, 1, 'long'), 400, 170, .8) + sc(face(0, 0), 600, 180, .8) + big(400, 48, 'people to test, a table and good light', 27)
P['flow.e2'] = table(0) + sc(sock(), 110, 240, .8) + big(130, 430, 'sock', 26) + sheet(270, 90, 190, 240) + ''.join(thin(290, 125 + i * 28, 440, 125 + i * 28, GREY, 4) for i in range(7)) + big(365, 370, 'newspaper', 26) + circ(560, 150, 48, YEL) + circ(560, 150, 24, WOOD) + big(560, 236, 'tape', 26) + phone(660, 70, 100, 180, big(710, 165, '0:00', 27)) + big(710, 290, 'timer', 26) + ''.join(ball(300 + (i % 6) * 58, 430 + (i // 6) * 58, 0, 25) for i in range(12)) + big(445, 550, '12 balls of scrap paper', 26) + pencil(650, 400, 90, -30, BLUE) + big(710, 440, 'pen', 26) + rect(40, 490, 200, 34, '#f0d27a', 3) + ''.join(thin(56 + i * 20, 490, 56 + i * 20, 504) for i in range(9)) + big(140, 560, 'ruler', 26)
P['flow.a3'] = table(0) + sheet(70, 130, 180, 240) + sheet(110, 160, 180, 240) + big(190, 450, 'two sheets of paper', 26) + pencil(360, 180, 130) + big(560, 190, 'pencil', 26, INK, 'start') + ''.join(pencil(360, 270 + i * 60, 130, 0, c) + big(560, 280 + i * 60, n, 26, INK, 'start') for i, (c, n) in enumerate(((BLUE, 'blue'), (YEL, 'yellow'), (RED, 'red'))))
jar = rect(-70, -130, 140, 200, '#eaf5fb', 16) + rect(-66, -60, 132, 126, '#a9d8ea', 12) + el(-20, 50, 24, 12, GREY) + path('M26,62 Q10,10 30,-40 M30,62 Q46,20 40,-20', w=6, col=GREEN) + rect(-78, -142, 156, 20, '#c9d4da', 6)
mag = rect(44, 44, 130, 24, '#a9794a', 10).replace('<rect', '<rect transform="rotate(45 44 44)"') + circ(0, 0, 66, '#8f95a3') + circ(0, 0, 54, '#eaf5fb')
P['flow.a6'] = table(0) + sc(jar, 140, 290) + lines(140, 420, ['pond water,', 'stone and weed'], 26) + rect(280, 220, 240, 140, '#fff', 24) + rect(300, 240, 200, 100, '#f4f6f8', 16) + big(400, 420, 'white tray', 26) + sc(mag, 620, 250) + big(660, 420, 'magnifying glass', 26)
P['flow.p1'] = table(0) + sheet(50, 110, 260, 340) + big(180, 500, 'large sheet', 27) + pencil(370, 180, 140) + big(460, 230, 'pencil', 26) + pencil(370, 300, 140, 0, RED) + pencil(370, 350, 140, 0, BLUE) + big(460, 410, 'two colour pencils', 26) + phone(620, 130, 120, 240) + big(680, 420, 'phone', 27)
P['flow.g1'] = table(0) + ''.join(rect(130 + i * 7, 170 - i * 7, 250, 170, PAPER, 10) for i in range(4)) + lines(276, 205, ['Dolphin', 'Shark', 'Cow'], 29, gap=38) + sheet(470, 100, 250, 320) + big(595, 150, 'score sheet', 27) + ''.join(thin(490, 190 + i * 44, 700, 190 + i * 44) for i in range(5)) + pencil(500, 480, 150) + big(276, 410, '12 cards', 27)

# ---- steps: e1
P['setup.e1.0'] = table(0) + sheet(50, 110, 700, 340) + ''.join(thin(50, y, 750, y) for y in (200, 260, 320, 380)) + ''.join(thin(x, 110, x, 450) for x in (190, 320, 450, 610)) + lines(120, 165, ['person'], 25) + lines(255, 148, ['left', 'wrist'], 25) + lines(385, 148, ['right', 'wrist'], 25) + lines(530, 148, ['both', 'agree?'], 25) + lines(680, 148, ['moves', 'ears?'], 25) + big(160, 80, 'My guess: ______', 27) + pencil(560, 520, 150)
P['setup.e1.1'] = table(0) + sc(handpalm(mark=True), 420, 300, 1.05) + arrowc('M620,210 Q600,110 500,110') + big(330, 90, 'bend a little', 28) + big(370, 450, 'look here', 28, TEAL) + lab(620, 470, ['thumb tip touches', 'little finger tip'], 620, 440, 572, 322) + DEF
P['setup.e1.3'] = phone(250, 40, 300, 510, sc(face(0, 0, 1, 'long'), 400, 170, .9) + path('M300,360 Q320,260 380,262 L420,262 Q480,260 500,360Z', '#2f8f83') + sc(handpalm(), 410, 410, .32) + rect(252, 42, 8, 490, '#2a2f45', 2) + rect(540, 42, 8, 490, '#2a2f45', 2)) + lines(120, 280, ['wrist close', 'to the', 'camera'], 27) + path('M190,330 L280,400', w=5, extra='marker-end="url(#a)"')
P['setup.e1.4'] = bust(400, 250, GREEN, s=1.35) + arrowc('M250,250 Q226,200 270,170') + arrowc('M550,250 Q574,200 530,170') + big(130, 250, 'only the ear', 27) + big(130, 284, 'counts', 27) + big(670, 250, 'no hands', 27) + DEF
P['setup.e1.5'] = table(0) + sheet(110, 80, 560, 420) + ''.join(big(150, 175 + i * 110, n, 31, INK, 'start') + rect(420, 130 + i * 110, 200, 70, '#fff6e0', 8) for i, n in enumerate(('cord', 'no cord', 'not sure'))) + pencil(560, 540, 140)
# e2
def tubeg(x, y, w, h=70, f='#eee6d2'): return rect(x, y, w, h, f, 2) + ''.join(thin(x + 24, y + 16 + i * 18, x + w - 30, y + 16 + i * 18, '#c9bfa6', 3) for i in range(3)) + el(x, y + h / 2, 14, h / 2, '#cbbf9f') + el(x + w, y + h / 2, 14, h / 2, '#cbbf9f')
P['setup.e2.0'] = sc(sock(), 170, 310, 1) + arrowc('M120,40 L150,108') + arrowc('M196,108 L226,40', RED) + big(60, 40, 'in', 27) + big(280, 40, 'out', 27) + big(190, 545, 'one opening', 28) + tubeg(460, 260, 230, 90) + arrowc('M400,305 L436,305') + arrowc('M712,305 L752,305', RED) + big(410, 270, 'in', 27) + big(746, 270, 'out', 27) + big(575, 545, 'two openings', 28) + DEF
P['setup.e2.1'] = table(0) + tubeg(160, 110, 340, 86) + ''.join(ball(194 + i * 68, 260, i + 1, 32) for i in range(5)) + big(330, 335, 'as long as five balls', 28) + ''.join(ball(140 + i * 74, 430, i + 6, 32) for i in range(7)) + circ(650, 180, 48, YEL) + circ(650, 180, 24, WOOD)
P['setup.e2.3'] = sock('#7cc4a8', 260, 300, .35) + ball(255, 420, 1, 36) + arrowc('M210,40 L240,96') + arrowc('M280,96 L310,40', RED) + ''.join(ball(520 + (i % 3) * 90, 400 + (i // 3) * 84, i + 2, 36) for i in range(6)) + big(610, 220, 'a faster plan?', 32, TEAL) + DEF
P['setup.e2.4'] = table(0) + rect(230, 220, 400, 92, '#f5eeda', 4) + el(630, 266, 15, 46, '#cbbf9f') + ball(290, 266, 3, 38) + ball(368, 266, 2, 38) + ball(446, 266, 1, 38) + ball(188, 266, 4, 38) + hand(60, 300, .7, -10) + arrowc('M200,180 L300,180') + big(250, 150, 'push', 28) + big(600, 380, 'far end', 28) + big(240, 380, 'mouth end', 28) + big(400, 500, 'one ball on every second count', 29) + DEF
P['setup.e2.5'] = table(0) + rect(90, 110, 210, 90, PINK, 2) + rect(300, 110, 210, 90, YEL, 2) + rect(510, 110, 210, 90, GREEN, 2) + big(195, 165, 'grind', 27) + big(405, 165, 'break down', 27) + big(615, 165, 'take in', 27) + sheet(150, 270, 500, 270) + ''.join(big(175, 330 + i * 80, n, 27, INK, 'start') + rect(440, 295 + i * 80, 180, 54, '#fff6e0', 6) + big(600, 332 + i * 80, 's', 25) for i, n in enumerate(('sock', 'sock, new plan', 'tube')))
# a1
P['setup.a1.0'] = bust(260, 250, RED, 'long', 1.3) + mirror(560, 230, 1.35) + tube('M390,500 Q520,540 556,440', 34, SKIN) + circ(560, 420, 26, SKIN) + dashed([(302, 252), (480, 236)], TEAL, 5) + big(620, 570, 'look, don\'t touch', 27)
# a child from the side, so that the back of the neck can be seen
side = path('M196,470 L204,372 Q214,322 282,312 L338,312 Q392,330 398,380 L404,470Z', BLUE) + path('M268,330 L272,262 L340,262 L344,322 Q306,340 268,330Z', SKIN)
side += path('M248,200 C244,120 300,92 350,104 C392,114 402,150 400,178 L420,214 Q420,224 404,224 L404,240 Q402,246 396,248 Q398,276 366,278 L330,276 L292,262 Q256,244 248,200Z', SKIN)
side += path('M396,142 C392,100 350,84 310,88 C256,94 228,140 238,196 C242,228 262,252 284,262 Q300,240 300,214 L326,206 Q322,166 340,150 Q370,152 396,142Z', HAIR) + el(316, 212, 15, 21, SKIN) + path('M312,202 Q322,210 314,222', w=3) + el(378, 190, 7, 9, '#fff') + dot(381, 194, 5) + path('M364,172 Q378,164 390,170', w=4) + path('M402,248 Q390,256 378,250', w=3)
P['setup.a1.1'] = side + tube('M352,372 Q420,470 660,392', 38, SKIN) + ''.join(thin(500 + i * 26, 408 - i * 3, 497 + i * 26, 390 - i * 3, HAIR, 3) for i in range(6)) + tube('M244,366 Q96,420 128,330 Q150,290 214,292', 36, SKIN) + rect(226, 262, 44, 44, '#dff1fa', 7) + tube('M206,280 L238,276', 13, SKIN) + tube('M206,298 L240,298', 13, SKIN) + lab(112, 130, ['ice on the', 'back of the neck'], 140, 174, 242, 274, 26) + lab(610, 250, 'watch this arm', 610, 266, 568, 388, 28)
P['setup.a1.2'] = bust(270, 250, GREEN, 's', 1.3) + rect(520, 90, 220, 330, '#a9794a', 12) + rect(538, 108, 184, 294, '#dff1fa', 6) + face(630, 250, .85) + arrowc('M120,270 Q96,220 140,190') + big(630, 470, 'mirror', 27) + DEF
# a2
names = ('sponge', 'jellyfish', 'flatworm', 'roundworm', 'earthworm', 'snail', 'ant', 'starfish', 'crow')
def slips(x, y, w=180, gap=(210, 90), cols=3): return ''.join(rect(x + gap[0] * (i % cols), y + gap[1] * (i // cols), w, 62, PAPER, 4) + big(x + w / 2 + gap[0] * (i % cols), y + 41 + gap[1] * (i // cols), n, 26) for i, n in enumerate(names))
P['setup.a2.0'] = table(0) + slips(95, 150, 180, (215, 110)) + pencil(300, 520, 150)
P['setup.a2.1'] = table(0) + sheet(30, 50, 480, 500) + rect(60, 100, 420, 420, 'none', 10) + big(260, 88, 'box 1', 27) + slips(550, 30, 180, (0, 61), 1).replace('height="62"', 'height="52"') + pencil(330, 480, 120, -30)
P['setup.a2.2'] = table(0) + sheet(50, 90, 320, 420) + big(210, 145, 'by looks', 30) + ''.join(rect(80, 180 + i * 104, 260, 84, '#fff6e0', 12) for i in range(3)) + sheet(430, 90, 320, 420) + big(590, 145, 'by the inside', 30) + q(590, 360, 120)
# a3
def fishmap(x, y, s=1): return sc(el(0, 0, 210, 100, '#fff') + poly([(190, 0), (290, -80), (270, 0), (290, 80)], '#fff') + dot(-160, -26, 9) + path('M-204,20 L-172,26', w=4) + path('M-120,-54 L170,-38', w=20, col=BLUE) + path('M-196,10 L170,4', w=20, col=YEL) + path('M-120,56 L130,48', w=20, col=RED), x, y, s)
P['setup.a3.0'] = sheet(30, 90, 740, 400) + fishmap(300, 290) + big(290, 150, 'back', 28, TEAL) + big(290, 460, 'belly', 28, TEAL) + lab(680, 160, 'nerve cord', 620, 170, 474, 250) + lab(690, 230, 'gut', 664, 226, 482, 290) + lab(680, 440, 'heart', 644, 430, 440, 340) + pencil(300, 545, 150)
def row3(x, y, cols, L=180): return ''.join(pencil(x, y + i * 56, L, 0, c) for i, c in enumerate(cols))
P['setup.a3.1'] = sheet(20, 110, 440, 320) + fishmap(210, 270, .68) + big(230, 490, 'your fish', 28) + row3(530, 214, (RED, YEL, BLUE)) + big(630, 170, 'back', 27, TEAL) + big(630, 386, 'belly', 27, TEAL) + big(630, 490, 'the prawn', 28)
P['setup.a3.2'] = row3(300, 230, (RED, YEL, BLUE), 200) + arrowc('M250,210 Q150,286 246,372') + arrowc('M556,372 Q656,286 560,210') + big(400, 470, 'top pencil to the bottom,', 28) + big(400, 506, 'bottom pencil to the top', 28) + DEF
# a4
P['setup.a4.0'] = table(0) + sc(handpalm(touch=False), 440, 260, 1.05) + tube('M150,560 L230,330', 60, '#c98d62') + ''.join(tube(f'M{212 + i * 27},340 L{206 + i * 27},212', 22, '#c98d62') for i in range(4)) + arrowc('M560,420 Q700,420 740,310') + big(520, 480, 'turn your palm', 28) + DEF
foot = path('M210,40 L340,40 L330,330 Q420,380 560,420 Q600,440 590,480 L230,484 Q190,470 200,400 Q215,320 210,40Z', SKIN) + ''.join(el(x, 470, 20 - i * 1.5, 16, SKIN) for i, x in enumerate((578, 0, 0, 0, 0)) if x) + path('M566,452 q16,0 20,12', '#f0d2bc', 3) + el(252, 372, 17, 20, '#c98d62')
P['setup.a4.1'] = foot + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="none" stroke="{TEAL}" stroke-width="6" stroke-dasharray="12 9"/>' for x, y, a, b in ((326, 190, 34, 70), (252, 372, 40, 42), (560, 462, 52, 42))) + big(440, 195, 'shin', 28) + big(130, 380, 'ankle', 28) + big(680, 440, 'big toe', 28)
P['setup.a4.2'] = table(0) + sheet(60, 60, 680, 470) + thin(320, 60, 320, 530) + thin(530, 60, 530, 530) + thin(60, 130, 740, 130) + big(425, 108, 'arm', 29) + big(635, 108, 'leg', 29) + ''.join(big(80, 185 + i * 80, n, 25, INK, 'start') + thin(60, 210 + i * 80, 740, 210 + i * 80) for i, n in enumerate(('above the joint', 'below the joint', 'wrist or ankle', 'palm or sole'))) + big(80, 505, 'finger, toe', 25, INK, 'start')
# a5
WB = '#d08a45'
P['setup.a5.0'] = table(0) + el(260, 330, 220, 170, '#fff') + el(260, 330, 170, 126, '#f4f6f8') + tube('M150,300 L270,380', 66, WB) + tube('M270,380 L330,270', 48, WB) + tube('M330,270 L400,330', 28, WB) + tube('M530,330 L640,420', 52, SKIN) + tube('M640,420 L690,270', 42, SKIN) + tube('M690,270 L744,310', 30, SKIN) + big(260, 130, 'wing', 29) + big(660, 130, 'your arm', 29)
P['setup.a5.1'] = table(0) + el(280, 320, 230, 170, '#fff') + tube('M180,330 L250,330', 62, WB) + tube('M330,322 L410,318', 46, WB) + hand(90, 330, .9) + hand(500, 318, .9, 0, True) + sheet(600, 90, 170, 260) + big(685, 400, 'empty sheet', 26) + big(280, 545, 'a grown-up does this', 28)
P['setup.a5.2'] = table(0) + sc(handpalm(touch=False), 430, 330, 1) + bone(130, 230, 300, 230, 18, BONE) + circ(126, 222, 13, BONE) + circ(126, 240, 13, BONE) + circ(304, 222, 12, BONE) + circ(304, 240, 12, BONE) + big(215, 180, 'wing bone', 28) + big(200, 450, 'your arm', 28)
# a6
P['setup.a6.0'] = table(0) + sc(jar, 190, 300, 1.3) + rect(380, 240, 360, 190, '#fff', 30) + rect(404, 262, 312, 146, '#cfe9f3', 20) + el(470, 350, 22, 12, GREY) + sc(snail(), 570, 330, .42) + path('M650,380 q-10,-30 6,-60', w=6, col=GREEN) + big(560, 480, 'white tray', 28)
P['setup.a6.1'] = table(0) + rect(90, 150, 620, 320, '#fff', 30) + rect(116, 176, 568, 268, '#cfe9f3', 20) + sc(mag, 380, 290, 2) + sc(snail(), 378, 300, .8)
# p1
def fam(x, y, w=110, star_=False): return rect(x - w / 2, y - 30, w, 60, '#fff6e0', 8) + (sc(star(), x + w / 2 - 4, y - 30, .26) if star_ else '')
tree = lambda: sheet(30, 40, 740, 520) + path('M200,130 L330,130 M265,130 L265,210 M150,210 L380,210 M150,210 L150,270 M380,210 L380,270 M380,300 L510,300 M445,300 L445,390 M330,390 L560,390 M330,390 L330,450 M445,390 L445,450 M560,390 L560,450 M560,130 L690,130 M625,130 L625,270', w=4) + ''.join(fam(x, y) for x, y in ((200, 130), (330, 130), (560, 130), (690, 130), (150, 300), (380, 300), (330, 480), (445, 480), (560, 480))) + path('M510,300 L625,300', w=4) + fam(625, 300) + big(120, 84, 'grandparents', 24) + fam(700, 470, 90, True) + big(120, 484, 'children', 24)
P['setup.p1.0'] = tree()
P['setup.p1.1'] = table(0) + rect(80, 130, 640, 340, PAPER, 16) + big(400, 190, 'name', 30) + thin(300, 205, 500, 205) + ''.join(rect(120 + i * 200, 250, 160, 100, '#fff6e0', 10) + lines(200 + i * 200, 395, t, 26) for i, t in enumerate((['wrists', '0, 1 or 2'], ['ears', 'E or empty'], ['wisdom teeth', '0 to 4'])))
P['setup.p1.2'] = table(0) + sheet(330, 90, 430, 420) + sc(tree(), 340, 120, .53) + phone(70, 110, 210, 380, sc(handpalm(), 185, 290, .24) + rect(70, 128, 10, 340, '#2a2f45', 2)) 
P['setup.p1.3'] = tree() + f'<g opacity=".97">{sc(rect(44, 44, 130, 24, "#a9794a", 10).replace("<rect", chr(60) + "rect transform=" + chr(34) + "rotate(45 44 44)" + chr(34)), 445, 370, 1.5)}</g>' + f'<circle cx="445" cy="370" r="100" fill="#bfe3f5" fill-opacity=".3" stroke="#8f95a3" stroke-width="14"/>'
# c1
CARD = '#c99a62'
def cardhand(f=CARD): return path('M-40,120 L-46,10 L-96,-50 Q-104,-76 -80,-72 L-40,-34 L-44,-130 Q-34,-152 -20,-130 L-10,-40 L-4,-150 Q8,-172 20,-150 L18,-40 L36,-136 Q50,-154 62,-132 L44,-30 L76,-96 Q92,-110 98,-88 L62,20 L48,120Z', f)
P['setup.c1.0'] = table(0) + rect(120, 60, 420, 480, CARD, 6) + sc(cardhand('none').replace('class="o"', 'stroke="#4a2f14" stroke-width="20" stroke-dasharray="14 8"'), 330, 310, 1.5) + sc(cardhand(SKIN), 330, 310, 1.5) + sc(circ(-30, 60, 24, '#e8593b') + circ(30, 60, 24, '#e8593b') + path('M-20,40 L26,-90 M20,40 L-26,-90', w=12, col=GREY), 660, 260, 1.2) + pencil(600, 470, 120, -20)
P['setup.c1.1'] = table(0) + sheet(50, 90, 320, 380) + sheet(430, 90, 320, 380) + big(210, 145, 'idea 1', 30) + big(590, 145, 'idea 2', 30) + pencil(330, 530, 150)
P['setup.c1.2'] = table(0) + sc(cardhand(), 190, 320, 1.4) + ''.join(thin(400 + i * 22, 100, 410 + i * 22, 300, '#8a6a3a', 7) for i in range(6)) + big(460, 345, 'sticks', 27) + circ(660, 160, 50, YEL) + circ(660, 160, 24, WOOD) + big(660, 250, 'tape', 27) + path('M560,330 L760,340 L740,500 L570,490Z', '#eaf5fb') + big(660, 540, 'plastic or paper', 27) + big(190, 545, 'second hand', 27)
P['setup.c1.3'] = table(0) + sheet(60, 90, 680, 300) + ''.join(big(85, 185 + i * 120, n, 29, INK, 'start') + rect(320, 145 + i * 120, 300, 64, '#fff6e0', 8) + big(670, 188 + i * 120, 'cm', 27) for i, n in enumerate(('plain hand', 'my design'))) + rect(140, 450, 520, 50, '#f0d27a', 3) + ''.join(thin(160 + i * 24, 450, 160 + i * 24, 470 + (i % 5 == 0) * 10) for i in range(21))
# g1
P['setup.g1.0'] = P['flow.g1']
P['setup.g1.1'] = table(0) + sheet(80, 90, 640, 320) + big(110, 160, 'my odd one out:', 29, INK, 'start') + thin(350, 168, 680, 168) + big(110, 270, 'my reason:', 29, INK, 'start') + thin(280, 278, 680, 278) + thin(110, 350, 680, 350) + hand(430, 440, 1.2, -24) + pencil(620, 470, 110)
P['setup.g1.2'] = table(0) + poly([(110, 180), (330, 130), (340, 380), (120, 410)], PAPER) + arrowc('M130,120 Q230,40 330,100') + lines(225, 260, ['answer', 'on the back'], 27) + sheet(430, 120, 320, 290) + lines(450, 190, ['right animal: 1 point', '', 'reason from inside:', '1 point'], 28, INK, 'start', 44) + DEF
P['setup.g1.3'] = table(0) + rect(180, 110, 440, 320, PAPER, 16) + ''.join(big(220, 200 + i * 86, f'{i + 1}.', 30, INK, 'start') + thin(270, 206 + i * 86, 580, 206 + i * 86) for i in range(3)) + pencil(480, 500, 150)
# story and things to spot
P['story.3'] = f'<rect width="800" height="600" fill="#1d2540"/>' + ''.join(f'<path d="M{i * 34},0 L{i * 34},600" stroke="#26304f" stroke-width="3"/>' for i in range(24)) + ''.join(mango(80 + i * 128, 260, 1.15, i != 3, '#8a4a52') for i in range(6)) + thin(0, 380, 800, 380, '#8a6a3a', 6) + ''.join(f'<ellipse cx="{20 + i * 28}" cy="520" rx="11" ry="20" fill="none" stroke="#c9a24a" stroke-width="6"/>' for i in range(28)) + thin(0, 500, 800, 500, '#8a6a3a', 8)
def cloth(x, f, n0, zz=False): return rect(x, 190, 238, 260, f, 4) + ''.join(mango(x + 34 + i * 57, 410, .5, (n0 + i) % 7 != 6, '#b98a2e') for i in range(4)) + thin(x + 4, 380, x + 234, 380, '#8a6a3a', 5) + (path(f'M{x + 176},192 ' + ' '.join(f'l{14 if i % 2 else -14},26' for i in range(7)), w=5, col='#c9a24a') if zz else '')
P['story.5'] = '<rect width="800" height="600" fill="#e7cf9f"/>' + ''.join(f'<path d="M0,{y} L800,{y}" stroke="#d6b982" stroke-width="5"/>' for y in range(20, 600, 28)) + cloth(40, '#8a5a3a', 0) + cloth(281, '#d9b98a', 4) + cloth(522, '#1d2540', 1, True) + path('M560,80 L720,70 L700,160 L580,162Z', '#c9a06a') + ''.join(circ(590 + i * 24, 80 - (i % 2) * 14, 11, '#fff') for i in range(5))
P['spot.0'] = croweye(400, 290, 1.5) + lab(190, 560, 'third eyelid', 260, 540, 350, 320)
P['spot.1'] = sc(prawn('#d9c9c0'), 420, 260, 2) + path('M260,206 Q430,150 540,216 Q620,280 600,380', w=9, col='#5a4636') + lab(620, 90, 'the gut, along the back', 600, 102, 560, 226) + lab(230, 530, 'nerve cord, along the belly', 300, 500, 380, 304)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, b in P.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(wrap(b))

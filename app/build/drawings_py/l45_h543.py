"""Code-drawn flat-lays and scenes for Science L1 units (set-up cards and story pictures).
python3 app/build/drawings_py/l45_h543.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
WH, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, CREAM = '#ffffff', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#fff6e0'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rc(w, h, f, r=6, x=0, y=0, extra=''): return f'<rect class="o" x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def rect(x, y, w, h, f, r=6): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None, extra=''): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def at(body, x, y, s=1, rot=0): return g(body, x, y, s, rot)

# ---------- objects (drawn around 0,0, about 140 wide) ----------
def cup(): return path('M-34,-38 L34,-38 L26,42 L-26,42Z', WH) + rc(58, 16, RED, 2, 0, 0) + el(0, -38, 34, 7, '#e9e2d0')
def tape(): return circ(0, 0, 44, YEL) + circ(0, 0, 18, CREAM) + path('M30,36 L66,50 L58,64 L24,48Z', '#fde48c')
def paper(lines=True, rot=0, w=96, h=124, extra=''):
    b = rc(w, h, WH, 3)
    if lines:
        for k in range(5): b += thin(-w/2+14, -h/2+22+k*20, w/2-14, -h/2+22+k*20, '#9aa6c4', 2.5)
    return at(b + extra, 0, 0, 1, rot)
def books(): return rc(110, 22, BLUE, 3, 0, 32) + rc(100, 22, GREEN, 3, 5, 10) + rc(105, 22, RED, 3, -4, -12)
def slope(): return rc(58, 18, BLUE, 3, 40, 34) + rc(54, 18, GREEN, 3, 40, 16) + rc(56, 18, RED, 3, 40, -2) + poly([(-72, 42), (62, -20), (68, -8), (-66, 56)], '#d8c9a3')
def teddy(s=1):
    b = circ(-30, 34, 15, '#b9824f') + circ(30, 34, 15, '#b9824f') + circ(-42, -2, 12, '#b9824f') + circ(42, -2, 12, '#b9824f')
    b += el(0, 14, 34, 38, '#b9824f') + el(0, 22, 18, 22, '#e6c08f')
    b += circ(-24, -48, 12, '#b9824f') + circ(24, -48, 12, '#b9824f') + circ(0, -30, 30, '#b9824f') + el(0, -20, 14, 10, '#e6c08f') + dot(0, -24, 4) + dot(-11, -36, 3.5) + dot(11, -36, 3.5)
    return at(b, 0, 0, s)
def dupatta(f=PINK):
    return path('M-70,-34 Q-35,-52 0,-34 T70,-34 L66,24 Q32,42 0,24 T-66,24Z', f) + thin(-68, -20, 68, -20, '#fff', 3) + thin(-66, 10, 66, 10, '#fff', 3)
def string(): return f'<path d="M-66,10 C-40,-50 -20,50 4,-6 S50,-40 66,14" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + f'<path d="M-66,10 C-40,-50 -20,50 4,-6 S50,-40 66,14" fill="none" stroke="#d9a441" stroke-width="2.5" stroke-linecap="round"/>'
def hanger(): return f'<path d="M0,-18 L0,-26 C0,-48 22,-46 22,-58" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + path('M0,-18 L-66,30 L66,30Z', 'none', 5) + thin(-66, 30, 66, 30, INK, 5)
def spoon(w=150): return rc(w-48, 12, STEEL, 6, -24, 0) + el(w/2-26, 0, 28, 18, STEEL)
def ruler(w=150, col='#f2d98b'):
    b = rc(w, 34, col, 3)
    for k in range(-int(w/2)+10, int(w/2)-5, 12): b += thin(k, -17, k, -17+(14 if (k//12) % 2 == 0 else 8), INK, 2)
    return b
def sheet(): return rc(130, 96, '#bfe3f5', 4) + thin(-50, -30, 50, -30, '#fff', 3) + thin(-50, 0, 50, 0, '#fff', 3) + thin(-50, 30, 50, 30, '#fff', 3)
def pencil(w=120, rot=-20):
    b = rc(w-24, 16, YEL, 2, -12, 0) + poly([(w/2-24, -8), (w/2, 0), (w/2-24, 8)], '#f1cf9a') + poly([(w/2-10, -3), (w/2, 0), (w/2-10, 3)], INK) + rc(16, 16, PINK, 2, -w/2+6, 0)
    return at(b, 0, 0, 1, rot)
def crayons(): return ''.join(at(rc(76, 14, c, 3) + poly([(38, -7), (50, 0), (38, 7)], c), 0, -22+k*22, 1, 0) for k, c in enumerate((RED, BLUE, GREEN)))
def eraser(): return rc(70, 40, '#f4a6b8', 6) + rc(26, 40, BLUE, 3, -22, 0)
def mat(c=GREEN, w=150, h=100): return rc(w, h, c, 8) + thin(-w/2+12, -h/2+12, w/2-12, -h/2+12, '#fff', 3)
def rolled(): return rc(120, 46, GREEN, 20) + circ(60, 0, 23, '#9dd27a') + circ(60, 0, 10, GREEN) + rc(120, 8, '#fff', 0, 0, 0, 'opacity=".0"')
def bowl(col=SKY, seeds=0):
    b = path('M-52,-8 L52,-8 Q48,46 0,46 Q-48,46 -52,-8Z', col) + el(0, -8, 52, 11, '#e9f6fb')
    for k in range(seeds): b += el(-26+k*13, -9+(k%2)*3, 6, 4, '#8a5a2b', 20)
    return b
def seeds(n=10, rot=0, w=180):
    b = ''
    for k in range(n): b += el(-w/2+10+k*(w-20)/max(n-1,1), (k%3-1)*3, 7.5, 5.5, '#8a5a2b', 25)
    return at(b, 0, 0, 1, rot)
def heap(n=10):
    b = ''
    for k in range(n): b += el(((k*37)%44)-22, 20-((k*23)%36), 11, 7.5, '#8a5a2b', 25*(k%3))
    return b
def phone(txt='0:05', sub=''):
    return rc(66, 118, '#2a2f45', 12) + rc(52, 92, '#d9f0ff', 4) + T(0, 8, txt, 't') + (T(0, 36, sub, 's') if sub else '')
def balloon(c=RED): return el(0, -12, 40, 50, c) + poly([(-6, 38), (6, 38), (0, 30)], c) + f'<path d="M0,40 C-14,56 14,66 0,80" fill="none" stroke="{INK}" stroke-width="3"/>' + el(-14, -30, 7, 12, '#fff', 20).replace('class="o"', 'opacity=".5"')
def bottle(w=110, cut=False, water=False):
    b = rc(52, 108, '#d9f0ff', 14) + rc(24, 18, BLUE, 3, 0, -62)
    if water: b += rc(44, 56, '#7fc8ee', 6, 0, 22)
    if cut: b += rc(52, 6, CREAM, 0, 0, -6)
    return b
def bottle_halves(): return rc(56, 56, '#d9f0ff', 10, -34, 26) + poly([(8, -34), (66, -34), (58, -4), (43, 12), (31, 12), (16, -4)], '#d9f0ff') + rc(16, 10, BLUE, 2, 37, 17)
def scissors():
    return at(rc(80, 10, STEEL, 3, 20, -9) , 0, 0, 1, -8) + at(rc(80, 10, STEEL, 3, 20, 9), 0, 0, 1, 8) + circ(-40, -16, 15, RED).replace('fill="#e8593b"', 'fill="none"') + circ(-40, 16, 15, RED).replace('fill="#e8593b"', 'fill="none"') + circ(-6, 0, 4, INK)
def rubberband(): return f'<ellipse cx="0" cy="0" rx="42" ry="22" fill="none" stroke="{INK}" stroke-width="12"/><ellipse cx="0" cy="0" rx="42" ry="22" fill="none" stroke="#e8c05a" stroke-width="6"/>'
def lungs(): return (path('M-18,-48 L-18,-12 M18,-48 L18,-12', 'none', 5) + path('M-14,-12 C-70,-10 -78,50 -52,56 C-30,60 -16,40 -14,-12Z', PINK) + path('M14,-12 C70,-10 78,50 52,56 C30,60 16,40 14,-12Z', PINK)).replace('<path class="o" d="M-18,-48 L-18,-12 M18,-48 L18,-12" fill="none"', f'<path d="M-18,-48 L-18,-12 M18,-48 L18,-12" fill="none" stroke="{INK}" stroke-width="5"')
def brain(): return el(0, 0, 40, 30, '#f4b6c6') + f'<path d="M-26,-6 Q-12,-20 0,-6 Q12,-20 26,-6 M-22,10 Q-8,0 4,10 Q14,2 24,10" fill="none" stroke="{INK}" stroke-width="3"/>'
def shoebox(): return rc(120, 76, '#c98f5a', 5) + rc(130, 22, '#a9743f', 5, 0, -30)
def flower(): return ''.join(el(math.cos(a)*18, math.sin(a)*18, 12, 12, PINK) for a in [k*math.pi*2/5 for k in range(5)]) + circ(0, 0, 11, YEL) + line([(0, 12), (0, 50)], 5, 'stroke="#5fae4a"')
def button(): return circ(0, 0, 26, '#4aa3df') + dot(-8, -6, 4) + dot(8, -6, 4) + dot(-8, 8, 4) + dot(8, 8, 4)
def note(): return rc(64, 44, '#fff2a8', 3) + f'<path d="M-32,-22 L0,4 L32,-22" fill="none" stroke="{INK}" stroke-width="3"/>'
def toothbrush(): return at(rc(110, 12, BLUE, 6, 10, 0) + rc(34, 14, WH, 3, -38, -10) + ''.join(thin(-50+k*8, -17, -50+k*8, -24, INK, 3) for k in range(5)), 0, 0, 1, -12)
def tube(): return at(path('M-50,-16 L38,-16 L50,-8 L50,8 L38,16 L-50,16Z', '#e8593b') + rc(22, 30, BLUE, 3, -56, 0) + T(-2, 6, 'paste', 's'), 0, 0, 1, 0)
def tumbler(water=False): return path('M-30,-42 L30,-42 L24,44 L-24,44Z', STEEL) + (rc(48, 26, '#7fc8ee', 3, 0, -28).replace('class="o"', 'class="o" style="stroke-width:0"') if water else '') + thin(-22, -26, -18, 30, '#fff', 4)
def soap(): return rc(76, 44, '#f6c7d3', 12) + T(0, 6, 'soap', 's')
def bucket(): return path('M-46,-28 L46,-28 L36,44 L-36,44Z', BLUE) + el(0, -28, 46, 9, '#8fc9ee') + f'<path d="M-46,-28 Q0,-80 46,-28" fill="none" stroke="{INK}" stroke-width="4"/>'
def bag(): return rc(86, 84, '#e08b4c', 8, 0, 14) + f'<path d="M-24,-28 Q0,-66 24,-28" fill="none" stroke="{INK}" stroke-width="5"/>' + rc(40, 14, '#fff', 3, 0, 20)
def peg(): return rc(18, 62, '#d9a441', 3, -8, 0) + rc(18, 62, '#c78d2e', 3, 8, 0)
def pot_plant(hole=False):
    b = path('M-34,0 L34,0 L26,50 L-26,50Z', '#d2693f') + rc(78, 14, '#c25a32', 3, 0, -2)
    b += line([(0, -4), (0, -40)], 5, 'stroke="#5fae4a"') + el(-20, -40, 20, 10, '#5fae4a', -30) + el(20, -50, 20, 10, '#5fae4a', 30)
    if hole: b += circ(0, 50, 5, CREAM)
    return b
def coconut(): return circ(0, 0, 32, '#8a5a2b') + dot(-8, -6, 4, '#4a2f12') + dot(8, -6, 4, '#4a2f12') + dot(0, 8, 4, '#4a2f12')
def lemon(): return el(0, 0, 32, 24, YEL, -15) + poly([(30, -14), (40, -18), (36, -8)], YEL)
def dice(): return rc(54, 54, WH, 8) + ''.join(dot(x, y, 5) for x, y in ((-14, -14), (14, -14), (0, 0), (-14, 14), (14, 14)))
def sock(): return path('M-20,-40 L16,-40 L16,10 Q50,18 44,40 Q36,52 14,42 L-20,18Z', '#e8593b') + rc(38, 12, WH, 2, -2, -34)
def ball(c='#4aa3df', r=22): return circ(0, 0, r, c) + f'<path d="M{-r},0 Q0,{-r*.6} {r},0" fill="none" stroke="#fff" stroke-width="3"/>'
def window_(): return rc(110, 110, SKY, 4) + thin(0, -55, 0, 55, INK, 4) + thin(-55, 0, 55, 0, INK, 4) + rc(124, 8, '#c9b17a', 2, 0, 58)
def chair(): return rc(70, 12, '#c98f5a', 3, 0, 0) + rc(12, 60, '#c98f5a', 3, -28, -40) + rc(12, 40, '#a9743f', 3, -28, 30) + rc(12, 40, '#a9743f', 3, 28, 30)
def wall(): return rc(150, 70, '#dfe9f2', 2, 0, -24) + rc(150, 50, '#c9a46a', 2, 0, 36) + thin(-75, 11, 75, 11, INK, 4) + ''.join(thin(x, 11, x - 12, 61, '#a9854a', 2) for x in (-40, 0, 40))
def tick(): return f'<path d="M-14,0 L-4,12 L16,-12" fill="none" stroke="#2e9b4b" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(): return f'<path d="M-12,-12 L12,12 M12,-12 L-12,12" fill="none" stroke="#d63a2b" stroke-width="7" stroke-linecap="round"/>'
def sign(c='HELP', col=RED): return circ(0, 0, 46, col) + T(0, 8, c, 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"')
def hand_outline():
    b = path('M-30,40 L-34,-4 L-52,-30 Q-46,-40 -38,-28 L-26,-6 L-24,-50 Q-16,-58 -12,-48 L-8,-10 L2,-58 Q10,-62 12,-52 L12,-8 L26,-46 Q34,-48 34,-40 L22,2 L44,-14 Q52,-12 48,-4 L28,30 L20,50Z', '#ffe7c8')
    return b
def speech(txt, f='#fff'): return path('M-40,-28 H40 Q50,-28 50,-18 V12 Q50,22 40,22 H0 L-18,42 L-14,22 H-40 Q-50,22 -50,12 V-18 Q-50,-28 -40,-28Z', f) + T(0, 4, txt, 's')
def thumb(up=True, col='#ffd7a8'):
    b = rc(66, 46, col, 12, 4, 14) + rc(20, 46, col, 10, -18, -22) + ''.join(thin(-12, 4 + k * 12, 34, 4 + k * 12, INK, 2.5) for k in range(3)) + rc(14, 46, BLUE, 3, -44, 14)
    return at(b, 0, 0, 1, 0 if up else 180)
def card(inner, w=110, h=100): return rc(w, h, WH, 8) + inner
def spoon_small(): return at(rc(60, 8, STEEL, 4, 8, 0) + el(-28, 0, 14, 10, STEEL), 0, 0, 1, -30)
def leaf_(): return el(0, 0, 36, 18, '#5fae4a', -25) + thin(-28, 10, 26, -14, INK, 2)
def sponge(): return rc(62, 40, '#f2d13a', 6) + ''.join(dot(-18+k*18, -6+(k%2)*14, 3, '#c9a82a') for k in range(3))
def cotton(): return circ(-10, 0, 14, WH) + circ(8, -6, 14, WH) + circ(8, 10, 14, WH)
def pebble(): return el(0, 0, 28, 20, '#8f8f98', 10)
def plate(): return circ(0, 0, 70, WH) + circ(0, 0, 54, '#eef2f7').replace('class="o"', 'class="o" style="stroke-width:2"')
def cat(): return poly([(-30, -22), (-24, -52), (-6, -30)], '#f5a05a') + poly([(30, -22), (24, -52), (6, -30)], '#f5a05a') + circ(0, -4, 34, '#f5a05a') + dot(-12, -8, 4) + dot(12, -8, 4) + poly([(-4, 4), (4, 4), (0, 9)], PINK) + ''.join(thin(sx*10, 8+k*3, sx*36, 4+k*8, INK, 2) for sx in (-1, 1) for k in range(-1, 2))
def marker(c=BLUE): return rc(70, 16, c, 4) + rc(18, 16, INK, 2, -34, 0)
def candle(): return rc(26, 40, '#fff2c8', 3, 0, 14) + el(0, -14, 8, 12, ORG)
def foil(): return poly([(-36, -24), (36, -28), (40, 24), (-30, 28)], '#dfe3ea') + thin(-20, -10, 20, -12, '#fff', 3)
def turmeric(): return circ(0, 6, 28, '#f0b429').replace('class="o"', 'class="o" style="stroke-width:3"') + el(0, 6, 22, 10, '#f6c744') + el(0, -4, 12, 6, '#fbdc6a')
def cloth_oil(): return path('M-40,-26 Q0,-38 40,-26 L38,26 Q0,38 -40,26Z', '#cfe3a8') + el(-8, 0, 14, 10, '#f2d13a')
def plastic(): return path('M-34,-24 L34,-24 L40,28 L-40,28Z', '#e9f3ff') + thin(-24, -10, 24, -10, '#fff', 3)
def tray_tilt(): return slope()
def ladle(): return rc(100, 8, STEEL, 3, 20, 0) + el(-40, 0, 20, 16, STEEL)
def clothbit(c='#cfe3f5'): return path('M-40,-30 L40,-34 L42,30 L-38,32Z', c)
def pin(): return circ(-18, 0, 8, RED) + thin(-12, 0, 30, 0, INK, 3)
def string_ball(): return circ(0, 0, 28, '#d9a441') + f'<path d="M-24,-10 Q0,10 24,-14 M-26,6 Q0,26 22,8" fill="none" stroke="{INK}" stroke-width="2"/>'
def tally(): return f'<path d="M-40,-24 V24 M-26,-24 V24 M-12,-24 V24 M2,-24 V24 M-46,10 L8,-10" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' + f'<path d="M26,-24 V24 M40,-24 V24" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
def kabaddi(): return rc(150, 90, '#ead9b0', 3) + thin(0, -45, 0, 45, INK, 5) + thin(-50, -45, -50, 45, INK, 3) + thin(50, -45, 50, 45, INK, 3) + dot(-25, 0, 6, RED) + dot(25, 0, 6, BLUE)

def lay(uid, key, items, cols=None, big=1.0):
    n = len(items)
    rows = 1 if n <= 3 else (2 if n <= 8 else 3)
    cols = cols or math.ceil(n / rows)
    rows = math.ceil(n / cols)
    cw, ch = 760 / cols, 560 / rows
    s = min(cw / 150, ch / 190, 2.0) * big
    b = ''
    for i, (obj, lab) in enumerate(items):
        r, c = divmod(i, cols)
        inrow = cols if (r + 1) * cols <= n else n - r * cols
        x = 400 + (c - (inrow - 1) / 2) * cw
        y = 20 + ch * (r + .5) - 14
        b += at(obj, x, y, s)
        b += T(x, y + 72 * s + 26, lab, 's')
    put(uid, key, b)

# ================= flat-lays =================
U = 'sci.forces.how-toys-work.L1'
lay(U, 'flow.c1', [(cup() + at(cup(), 30, 14, 0.8), '2-3 paper cups'), (tape(), 'tape'), (paper(), 'paper'), (slope(), 'tray and books'), (teddy(), 'soft teddy')], cols=3)
U = 'sci.forces.push-and-pull.L1'
lay(U, 'flow.c1', [(dupatta(), 'dupatta'), (string(), 'string'), (hanger(), 'clothes hanger'), (spoon(), 'long spoon'), (sheet(), 'bedsheet'), (teddy(0.8), 'teddy, far away')], cols=3)
U = 'sci.gravity.falling.L1'
lay(U, 'flow.c1', [(teddy(0.8), 'soft toy'), (dupatta(), 'dupatta'), (string_ball(), 'wool'), (peg() + at(peg(), 22, 8, 1, 30), 'clothes pegs'), (hanger(), 'hanger'), (bag(), 'cloth bag'), (rc(70, 112, '#c98f5a', 3) + circ(20, 4, 7, YEL), 'door handle')], cols=4)
U = 'sci.health.breathe-and-stretch.L1'
lay(U, 'flow.e1', [(wall(), 'wall and floor'), (eraser(), 'eraser'), (ruler(), '30 cm ruler'), (paper(rot=0) + at(pencil(90, -35), 24, 20), 'paper, pencil'), (mat(), 'yoga mat')], cols=3)
lay(U, 'flow.e2', [(phone('0:05', ''), 'timer: 1 breath'), (paper(False) + at(pencil(90, -35), 24, 30), 'paper, pencil'), (tally(), 'tally marks'), (kabaddi(), 'kabaddi line')], cols=4)
def boat(): return poly([(-40, 10), (40, 10), (24, 36), (-24, 36)], '#e8593b') + poly([(-4, -50), (-4, 6), (34, 6)], WH)
lay(U, 'flow.a1', [(rolled() + at(boat(), 0, -48, .9) + f'<path d="M-50,-66 Q0,-126 46,-76" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M36,-90 L48,-72 L28,-70" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>', 'boat on rolled mat; breath arrow above'), ], big=1.0)
def poseCard(kind):
    b = card('', 130, 110)
    if kind == 'cobra': b += f'<path d="M-44,30 Q-10,34 0,18 Q10,0 0,-24" fill="none" stroke="#5a9a3a" stroke-width="12" stroke-linecap="round"/>' + el(0, -34, 14, 18, '#5a9a3a') + dot(-5, -38, 3)
    if kind == 'cat': b += f'<path d="M-40,24 Q-30,-16 0,-18 Q30,-16 40,24" fill="none" stroke="#f5a05a" stroke-width="14" stroke-linecap="round"/>' + circ(-44, 26, 11, '#f5a05a')
    if kind == 'cow': b += f'<path d="M-40,-8 Q0,16 40,-8" fill="none" stroke="#c98f5a" stroke-width="14" stroke-linecap="round"/>' + circ(-46, -12, 11, '#c98f5a') + thin(-30, 2, -30, 30, INK, 5) + thin(30, 2, 30, 30, INK, 5)
    if kind == 'dog': b += f'<path d="M-44,26 L0,-20 L44,26" fill="none" stroke="#b9824f" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>' + circ(44, 28, 10, '#b9824f')
    return b
lay(U, 'flow.a2', [(mat(), 'yoga mat'), (poseCard('cobra'), 'cobra'), (poseCard('cat'), 'cat'), (poseCard('cow'), 'cow'), (poseCard('dog'), 'dog')], cols=3)
lay(U, 'flow.a3', [(window_(), 'window'), (paper(), 'paper'), (pencil(), 'pencil')], big=0.9)
lay(U, 'flow.a4', [(phone('1:00', ''), 'phone timer'), (paper(False) + tally().replace('stroke-width="4"', 'stroke-width="4"'), 'tally marks'), (pencil(), 'pencil')], big=0.9)
lay(U, 'flow.a5', [(phone('0:30', ''), 'phone timer'), (chair(), 'chair'), (mat(), 'yoga mat'), (card(at(brain(), -26, 0, .8) + at(lungs(), 30, 0, .45), 140, 100), 'who is in charge?')], cols=4)
lay(U, 'flow.p1', [(paper() + at(paper(), 8, -6, 1, 4) + at(paper(), 16, -12, 1, 8), '5 sheets = a book'), (crayons(), 'crayons'), (eraser(), 'eraser'), (ruler(), '30 cm ruler'), (wall(), 'wall behind')], cols=3)
lay(U, 'flow.c1', [(bottle_halves(), 'bottle, cut'), (balloon() + at(balloon(BLUE), 44, 10, .8), '2 balloons'), (rubberband(), 'rubber band'), (tape(), 'tape'), (scissors(), 'scissors'), (lungs(), 'model of lungs')], cols=3)
lay(U, 'flow.c2', [(ruler(), 'ruler'), (rc(150, 22, '#fff', 2) + thin(-70, 0, 70, 0, '#9aa6c4', 2), 'paper strip'), (pencil(), 'pencil'), (crayons(), 'crayons'), (tape(), 'tape'), (eraser(), 'eraser')], cols=3)

U = 'sci.health.feelings-and-wellbeing.L1'
lay(U, 'flow.c1', [(shoebox(), 'shoebox, lid'), (paper() + at(crayons(), 20, 30, .5), 'paper, crayons'), (flower(), 'flower'), (button(), 'button'), (note(), 'folded note')], cols=3)
U = 'sci.health.hygiene.L1'
lay(U, 'flow.c1', [(toothbrush(), 'toothbrush'), (tube(), 'toothpaste'), (tumbler(True), 'steel tumbler'), (phone('2:00', ''), 'timer: 2 min')], cols=4)

U = 'sci.health.safe-messages.L1'
def slips_boxes(): return ''.join(rc(18, 24, '#fff', 2, -62+k*25, -34) + rc(22, 30, '#c98f5a', 4, -62+k*25, 24) + rc(26, 7, '#a9743f', 2, -62+k*25, 6) for k in range(6))
lay(U, 'flow.e1', [(slips_boxes(), '6 slips, 6 hiding boxes'), (pencil(), 'pencil'), (button() + at(flower(), 40, 0, .5) + at(leaf_(), -40, 28, .6), '3 small things from home')], cols=3, big=0.85)
lay(U, 'flow.a1', [(rc(96, 36, '#fff', 3) + f'<path d="M-30,6 Q-20,-14 -10,4 T10,0 T30,-4" fill="none" stroke="{INK}" stroke-width="3"/>', 'signature 1') , (rc(96, 36, '#fff', 3) + f'<path d="M-30,0 L-18,-10 L-6,8 L8,-8 L26,6" fill="none" stroke="{INK}" stroke-width="3"/>', 'signature 2'), (rc(96, 36, '#fff', 3) + f'<path d="M-28,8 Q-8,-22 6,6 Q18,-12 30,2" fill="none" stroke="#c0392b" stroke-width="3"/>', 'signature 3'), (pencil(), 'pencil'), (crayons(), 'crayon')], cols=3)
lay(U, 'flow.a2', [(paper(), 'paper'), (pencil(), 'pencil'), (crayons(), 'crayons')], big=0.9)
def numcard(): return rc(170, 80, '#fff', 8) + T(-44, 12, '112', 't').replace('class="t"', 'class="t" style="font-size:30px"') + T(42, 12, '1098', 't').replace('class="t"', 'class="t" style="font-size:30px"') + thin(0, -26, 0, 26, '#bbb', 2)
lay(U, 'flow.a3', [(numcard(), 'number card'), (pencil(), 'pencil'), (rc(100, 12, '#2a2f45', 6) + poly([(50, -6), (64, 0), (50, 6)], INK), 'pen')], big=0.9)
lay(U, 'flow.p1', [(rc(120, 96, '#fff', 3) + thin(-40, -48, -40, 48, '#aaa', 2) + thin(40, -48, 40, 48, '#aaa', 2), 'paper, 3 folds'), (pencil(), 'pencil'), (crayons(), 'crayons'), (speech('hi'), 'message 1'), (speech('help'), 'message 2'), (speech('?'), 'message 3')], cols=3)
lay(U, 'flow.c1', [(paper() + at(pencil(80, -35), 20, 30), 'paper, pencil'), (at(hand_outline(), 0, 0, .9), 'trusted hand'), (note(), 'pretend note')], big=0.9)

U = 'sci.health.safe-touch.L1'
lay(U, 'flow.e1', [(pencil(110, 0) + at(pencil(110, 0), 0, 20), '2 round pencils'), (ruler(), '30 cm ruler'), (paper() + at(pencil(80, -35), 20, 30), 'paper, pencil'), (dupatta('#d9c6f2'), 'clean scarf')], cols=4)
lay(U, 'flow.a1', [(paper(), 'paper'), (pencil(), 'pencil'), (crayons(), 'crayons')], big=0.9)
lay(U, 'flow.a2', [(teddy(), 'soft toy'), (crayons(), 'crayon'), (spoon(), 'spoon'), (card(T(0, -6, 'NO', 's') + T(0, 18, 'GO', 's') + T(0, 42, 'TELL', 's'), 120, 110) + speech('').replace('<path', '<path opacity="0"', 1), 'NO, GO, TELL')], cols=4)
lay(U, 'flow.a3', [(bowl('#f6c7d3'), 'Surprise'), (bowl('#d9d0f2'), 'Unsafe secret'), (''.join(at(rc(18, 18, c, 3), -64 + k*18, 0) for k, c in enumerate((RED, BLUE, GREEN, YEL, ORG, PINK, SKY, STEEL))), '8 small things')], cols=3)
lay(U, 'flow.a4', [(teddy(), 'soft toy'), (card(thumb(True), 100, 100), 'thumb up'), (card(thumb(False), 100, 100), 'thumb down')], big=0.9)
def plate6(): return plate() + at(spoon_small(), -30, -26, .5) + at(button(), 24, -30, .5) + at(leaf_(), -28, 8, .55) + at(sponge(), 26, 6, .5) + at(cotton(), -24, 40, .5) + at(pebble(), 26, 38, .55)
lay(U, 'flow.a5', [(bag(), 'cloth bag'), (plate6(), 'plate with 6 things')], big=1.0)
lay(U, 'flow.a6', [(cat(), 'pet'), (pot_plant(), 'or a plant'), (paper(), 'paper'), (pencil(), 'pencil')], cols=4)
lay(U, 'flow.p1', [(paper(False, w=130, h=100), 'big sheet'), (crayons(), 'crayons'), (tape(), 'tape'), (rc(40, 24, '#fff', 2) + at(rc(40, 24, '#fff2a8', 2), 10, 10), 'slips of paper')], cols=4)
lay(U, 'flow.ch1', [(rc(120, 96, '#fff', 3) + sign('HELP').replace('<g', '<g'), 'big help sign') if False else (paper(False, w=130, h=104, extra=at(sign('HELP'), 0, 0, .8)), 'big help sign'), (crayons(), 'crayons'), (tape(), 'tape'), (teddy(0.8), 'small toy')], cols=4)

U = 'sci.how-we-know.stories-of-discovery.L1'
lay(U, 'flow.c1', [(rc(120, 90, WH, 4), 'white card'), (rc(90, 12, WH, 5) + circ(-45, 0, 8, WH) + circ(45, 0, 8, WH), 'cotton bud'), (cup().replace(WH, '#e8f4ff'), 'soap water'), (at(rc(80, 10, '#c98f5a', 4), 0, 0, 1, -20) + at(circ(32, -14, 10, '#f0b429'), 0, 0), 'brush, haldi water'), (crayons(), 'crayons')], cols=3)
U = 'sci.materials.properties.L1'
lay(U, 'flow.old1', [(spoon(110), 'steel spoon'), (tumbler(), 'steel tumbler'), (rc(100, 12, '#c98f5a', 5, -10, 0) + el(46, 0, 20, 14, '#c98f5a'), 'wooden spoon'), (rc(80, 52, '#b9e0f5', 8), 'plastic box'), (path('M-34,-10 Q-44,40 0,44 Q44,40 34,-10Z', '#d2693f') + el(0, -10, 34, 8, '#a8532e'), 'clay pot'), (clothbit(), 'folded cloth'), (phone('', ''), 'phone')], cols=4)

U = 'sci.me-and-others.playing-fair.L1'
lay(U, 'flow.e1', [(seeds(10, 0, 130), '10 tamarind seeds'), (bowl(), 'small bowl'), (mat(), 'clean mat'), (paper(), 'paper'), (pencil(), 'pencil'), (heap(), 'heap'), ], cols=3)
lay(U, 'flow.a1', [(seeds(10, 0, 130), '10 seeds or beans'), (bowl(), 'small bowl'), (rc(150, 14, '#7ab6e0', 2), 'tape on floor'), (sock(), 'rolled sock')], cols=4)
def gamepaper(kind):
    b = rc(130, 110, WH, 3)
    if kind == 'in': b += rc(40, 30, SKY, 2, -30, -4) + ball('#e8593b', 14).replace('<circle', '<circle transform="translate(26,6)"', 1) + thin(-30, 30, 40, 30, INK, 3)
    else: b += circ(-26, 6, 14, YEL) + ''.join(thin(26+k*10, 24, 26+k*10, -14, GREEN, 4) for k in range(3))
    return b
lay(U, 'flow.a2', [(gamepaper('in'), 'Indoor games'), (gamepaper('out'), 'Outdoor games'), (pencil(), 'pencil')], big=0.9)
def hopscotch(): 
    b = ''; y = 60
    for k, (n, two) in enumerate(((1, 0), (2, 1), (3, 0), (4, 1), (5, 0))):
        pass
    cells = [(0, 50, 1), (0, 14, 1), (-18, -22, 1), (18, -22, 1), (0, -58, 1)]
    for x, yy, _ in cells: b += rc(34, 34, '#d6ccb6', 2, x, yy, 'style="stroke:#7ab6e0;stroke-width:5"')
    return b + T(0, 56, '1', 's') + T(0, 20, '2', 's') + T(-18, -16, '3', 's') + T(18, -16, '4', 's') + T(0, -52, '5', 's')
lay(U, 'flow.a3', [(hopscotch(), 'tape hopscotch'), (pebble(), 'flat marker')], big=1.0)
def balloon_hand(): return at(balloon(), 0, -40, 1) + at(hand_outline(), 0, 56, .75) + thin(0, 28, 0, 8, INK, 5) + f'<path d="M-9,16 L0,6 L9,16" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
lay(U, 'flow.a4', [(balloon_hand(), 'keep it in the air')], big=0.8)
lay(U, 'flow.a5', [(dice(), 'dice'), (sock(), 'rolled sock'), (bucket(), 'bucket'), (bowl(), 'big bowl'), (paper(), 'paper'), (pencil(), 'pencil')], cols=3)
lay(U, 'flow.a6', [(pencil(), 'pencil'), (paper(False) + at(rc(60, 30, '#cfe8a8', 2), 0, 12) + circ(-12, -22, 8, YEL), 'my playground'), (paper(False) + rc(50, 40, '#d9f0ff', 3, 0, 8) + thin(-26, -10, 0, -26, INK, 4) + thin(26, -10, 0, -26, INK, 4), 'my safe place')], big=0.9)
def dog_bow(): return thin(-34, 8, -40, 44, INK, 10) + thin(-18, 12, -22, 44, INK, 10) + thin(32, 20, 40, 46, INK, 10) + thin(48, 18, 56, 46, INK, 10) + thin(-60, -22, -74, -50, '#a9743f', 8) + el(-4, 4, 52, 20, '#c98f5a', 16) + circ(66, 24, 20, '#c98f5a') + el(60, 6, 8, 14, '#a9743f', 20) + dot(72, 18, 3.5) + dot(84, 26, 4) + thin(-34, 8, -40, 44, '#c98f5a', 6) + thin(-18, 12, -22, 44, '#c98f5a', 6) + thin(32, 20, 40, 46, '#c98f5a', 6) + thin(48, 18, 56, 46, '#c98f5a', 6)
lay(U, 'flow.a7', [(rc(90, 62, '#e8593b', 14), 'soft cushion'), (mat(), 'mat'), (at(dog_bow(), -6, 0, .9), 'dog: play bow')], cols=3, big=0.85)
lay(U, 'flow.a8', [(''.join(circ(-40+k*26, (k%2)*20-10, 14, '#f6a93a') + dot(-40+k*26, (k%2)*20-10, 4, '#c97a14') for k in range(6)), '6 laddus'), (teddy(0.9), 'soft toy'), (teddy(0.9), 'soft toy'), (teddy(0.9), 'soft toy')], cols=4, big=0.8)
lay(U, 'flow.a9', [(teddy(0.8), 'soft toy A'), (dice(), 'dice'), (at(teddy(0.8), 0, 0), 'soft toy B')], big=0.95)
lay(U, 'flow.p1', [(paper() + at(paper(), 10, -6, 1, 5), 'sheets of paper'), (pencil(), 'pencils'), (crayons(), 'crayons')], big=0.9)
lay(U, 'flow.p2', [(seeds(10, 0, 130), '10 seeds'), (bowl(), 'small bowl'), (paper(False) + ''.join(thin(-30, -30+k*30, 30, -30+k*30, INK, 3) + dot(-38, -30+k*30, 4, RED) for k in range(3)) , '3 rules')], big=0.95)
lay(U, 'flow.c1', [(rc(150, 12, '#7ab6e0', 2), 'tape or chalk line'), (path('M-44,20 Q-44,-14 -16,-14 L10,2 Q40,4 46,18 L46,26 L-44,26Z', '#e8593b') + rc(92, 8, WH, 2, 1, 28), 'shoe as finish'), (dupatta(), 'dupatta or cloth'), (phone('0:00', ''), 'timer')], cols=4)
lay(U, 'flow.c2', [(books() + at(rc(60, 40, '#c98f5a', 3), 0, -52), 'books, boxes'), (rc(80, 50, '#e8593b', 14) + at(rc(80, 50, BLUE, 14), 8, -14), 'cushions'), (ball('#4aa3df', 30), 'soft ball'), (poly([(-24, -8), (-10, -26), (8, -20), (26, -6), (20, 16), (0, 26), (-20, 18)], '#f1ece0') + thin(-8, -10, 6, 4, '#aaa', 2) + thin(4, -12, -4, 12, '#aaa', 2), 'scrunched paper'), (tape(), 'masking tape')], cols=3)

U = 'sci.plants.plants-near-me.L1'
def threecol(): return rc(150, 110, WH, 3) + thin(-25, -55, -25, 55, INK, 3) + thin(25, -55, 25, 55, INK, 3) + thin(-75, -26, 75, -26, INK, 3)
lay(U, 'flow.a1', [(threecol(), 'land, water, nobody'), (crayons(), 'crayons'), (pencil(), 'pencil')], big=0.9)
def floatscene(): return path('M-70,-30 L70,-30 L58,60 L-58,60Z', '#8fc9ee') + el(0, -30, 70, 10, '#cdeaf8') + at(coconut(), -22, -34, .6) + at(lemon(), 22, 36, .6)
lay(U, 'flow.a2', [(floatscene(), 'bucket of water'), (coconut(), 'dry coconut'), (lemon(), 'lemon'), (paper() + at(pencil(80, -35), 20, 30), 'paper, pencil')], cols=4)
lay(U, 'flow.a3', [(pot_plant(True), 'pot with a hole'), (cup().replace(WH, '#d9f0ff'), 'cup of water'), (paper(), 'paper'), (crayons(), 'crayons')], cols=4)
def poster(): return rc(160, 120, WH, 3) + thin(0, -60, 0, 60, INK, 3) + at(pot_plant(), -42, 0, .55) + at(tick(), -42, -44, .8) + at(pot_plant(), 42, 0, .55) + at(cross(), 42, -44, .8)
lay(U, 'flow.a4', [(poster(), 'safe, unsafe'), (crayons(), 'crayons'), (marker() + at(marker(RED), 0, 22), 'markers')], big=0.95)
lay(U, 'flow.p1', [(bowl('#c9ced8', 8), 'moong seeds'), (cup(), 'small cup'), (rc(80, 50, '#f4f1ea', 4), 'kitchen tissue'), (shoebox() + circ(54, 4, 7, CREAM), 'shoebox, side hole'), (scissors(), 'scissors'), (ruler(), 'ruler')], cols=3)
lay(U, 'flow.ch1', [(''.join(rc(60, 42, '#fff', 3, k*10-15, k*8-12) for k in range(4)), '4 cards'), (candle(), 'candle stub'), (cloth_oil(), 'cloth with oil'), (foil(), 'foil'), (plastic(), 'plastic bag'), (turmeric(), 'turmeric'), (spoon(100) + at(cup(), 0, 36, .5), 'spoon, cup'), (tray_tilt(), 'tray on books')], cols=4)

U = 'sci.seeds-and-life-cycles.seeds-and-germination.L1'
def seedrow(): return ''.join(el(x, 0, r, r * .7, '#8a5a2b', 20) for x, r in ((-58, 5), (-26, 8), (14, 12), (62, 17)))
lay(U, 'flow.a2', [(seedrow(), 'small to big'), (ruler(), 'paper ruler'), (heap(), 'rai')], cols=3, big=0.8)

U = 'sci.water.water-at-home.L1'
lay(U, 'flow.e1', [(bucket(), 'bucket or basin'), (tumbler(), 'steel tumbler'), (bottle(water=True), '1 litre bottle'), (cup().replace(WH, STEEL), 'steel mug'), (soap(), 'soap'), (phone('0:30', ''), 'phone timer'), (clothbit('#f4b6c6'), 'towel, cloth')], cols=4)
lay(U, 'flow.e2', [(tumbler(True), 'plain tumbler'), (tumbler(True) + clothbit('#fff').replace('class="o"', 'class="o" style="opacity:.8"'), 'wrapped, wet cloth'), (rc(16, 100, '#fff', 8) + circ(0, 40, 14, RED) + rc(6, 70, RED, 2, 0, 0, 'style="stroke:none"'), 'thermometer'), (phone('0:10', ''), 'phone timer'), (circ(0, 0, 40, '#cfe3f5') + ''.join(at(el(0, -20, 10, 22, BLUE), 0, 0, 1, k*90) for k in range(4)) + circ(0, 0, 8, GREY), 'table fan')], cols=3)
def sarrow(x1, x2, y): return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M{x2-8},{y-6} L{x2},{y} L{x2-8},{y+6}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
def waterpath(): return rc(170, 110, WH, 3) + el(-58, -4, 20, 12, SKY) + el(-48, -12, 14, 11, SKY) + sarrow(-34, -12, 0) + rc(10, 14, GREY, 2, 6, -2) + rc(26, 8, GREY, 3, 16, -12) + path('M12,18 C16,26 18,28 18,30 A5,5 0 0 1 8,30 C8,28 10,26 12,18Z', BLUE) + sarrow(28, 44, 0) + path('M48,-14 L68,-14 L64,18 L52,18Z', '#d9f0ff')
lay(U, 'flow.a1', [(waterpath(), 'cloud, tap, tumbler'), (crayons(), 'crayons'), (pencil(), 'pencil')], big=0.95)
lay(U, 'flow.a2', [(bowl(SKY) + el(0, -8, 40, 8, '#8fc9ee'), 'bowl: clear water'), (bowl('#c9ced8') + el(0, -8, 40, 8, '#8fc9ee'), 'bowl: clear water'), (turmeric(), 'pinch of turmeric'), (ladle(), 'long ladle'), (plate(), 'plate'), (clothbit(), 'cloth')], cols=3)
def dripping_tap(): return rc(24, 70, GREY, 4, 0, 0) + rc(70, 24, GREY, 6, 26, -44) + circ(54, -14, 0, GREY) + path('M54,-30 C62,-14 66,-8 66,-2 A12,12 0 0 1 42,-2 C42,-8 46,-14 54,-30Z', BLUE).replace('M54,-30', 'M54,-26')
lay(U, 'flow.a3', [(paper() + ''.join(at(tick(), -26, -34+k*30, .5) + thin(-8, -34+k*30, 30, -34+k*30, INK, 3) for k in range(3)), 'water-saving list'), (pencil(), 'pencil'), (rc(24, 40, GREY, 4, 0, 6) + rc(54, 20, GREY, 6, 20, -22) + path('M40,0 C47,12 50,18 50,22 A10,10 0 0 1 30,22 C30,18 33,12 40,0Z', BLUE), 'dripping tap')], big=0.95)
lay(U, 'flow.a4', [(bottle(water=True), '1 litre bottle'), (bucket(), 'bucket'), (bag(), 'school bag')], big=0.95)
lay(U, 'flow.p1', [(bucket() + rc(100, 12, '#8fc9ee', 6, 0, -34), 'bucket with lid'), (tumbler(), 'steel tumbler'), (pot_plant(), 'small plant'), (paper(), 'paper'), (pencil(), 'pencil')], cols=3)
lay(U, 'flow.ch1', [(bottle(), '1 litre bottle, cap'), (at(pin(), 0, 0, 1.5), 'push pin'), (string_ball() + at(tape(), 24, 20, .5), 'string, tape'), (bucket(), 'bucket'), (cup().replace(WH, STEEL), 'mug'), (soap(), 'soap'), (turmeric(), 'turmeric')], cols=4)

# ================= story pictures =================
def bird(body, belly, head=None, tail=None, s=1, flip=False, beak=ORG, wing=None):
    head = head or body; tail = tail or body; wing = wing or body
    b = poly([(-50, 4), (-96, -10), (-98, 14)], tail) + thin(-6, 40, -10, 64, INK, 5) + thin(10, 40, 12, 64, INK, 5)
    b += el(0, 10, 52, 34, body, -8) + el(6, 22, 34, 18, belly) + el(-16, 6, 32, 16, wing, -14)
    b += circ(46, -22, 24, head) + poly([(66, -28), (92, -20), (66, -14)], beak) + dot(52, -28, 4.5) + dot(53.5, -29, 1.5, WH)
    return at(b, 0, 0, -s if flip else s) if False else g(b, 0, 0, 1) if s == 1 and not flip else f'<g transform="scale({-s if flip else s} {s})">{b}</g>'
def drip(x, y, s=1, f=BLUE): return at(path('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', f), x, y, s)
def starfield(n=40): return ''.join(dot((k*173) % 800, (k*97) % 330, 1.5 + k % 3, '#fff6e0') for k in range(n))
def building(x, y, w, h, col, lit=True):
    b = rc(w, h, col, 3, x, y)
    for r in range(int(h // 60)):
        for c in range(int(w // 50)):
            b += rect(x - w/2 + 14 + c*50, y - h/2 + 16 + r*60, 26, 32, '#ffd75a' if (r*3+c) % 3 != 1 else '#3a4468', 2)
    return b
def brinjal(x, y, s=1): return at(el(0, 0, 22, 40, '#5a2d82', 10) + path('M-14,-34 Q0,-48 14,-34 L8,-24 L-8,-24Z', '#4a9a3a'), x, y, s)
def pot(x, y, s=1, f='#d2693f'): return at(path('M-50,0 L50,0 L38,66 L-38,66Z', f) + rc(112, 20, '#c25a32', 3, 0, -4), x, y, s)

# 1 habitats story.2
U = 'sci.habitats.local-environments.L1'
b = ''.join(rect(-10+k*210, 20+r*180, 205, 175, '#c9c4b6' if (k+r) % 2 else '#bfbaab', 3) for r in range(4) for k in range(5))
b += el(430, 440, 330, 110, '#6b6458').replace('class="o"', 'class="o" style="stroke:none"') + el(430, 440, 250, 70, '#5a5348').replace('class="o"', 'class="o" style="stroke:none"')
b += el(330, 420, 170, 60, '#4a3626') + ''.join(el(250+k*38, 405+(k%3)*18, 14, 8, '#5a4636') for k in range(7))
b += at(path('M0,-62 L260,-86 L260,86 L0,62Z', '#d2693f') + rc(26, 190, '#c25a32', 3, 270, 0) + el(0, 0, 24, 62, '#3a2a1c'), 540, 200, 0.8, 0)
b += at(el(0, 0, 22, 14, '#8f8f98') + thin(-14, -6, -14, 6, INK, 2) + thin(0, -9, 0, 9, INK, 2) + thin(14, -6, 14, 6, INK, 2), 290, 400, 1.2)
b += f'<path d="M340,450 q18,-26 38,-6 t38,-4 t30,10" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M340,450 q18,-26 38,-6 t38,-4 t30,10" fill="none" stroke="#e29a9a" stroke-width="10" stroke-linecap="round"/>'
b += ''.join(at(el(0, 0, 9, 6, '#3a3a3a') + circ(-9, 0, 4, '#3a3a3a'), 220+k*22, 470+(k%2)*8, 1) for k in range(4))
b += T(140, 560, 'soil and small creatures', 's') + T(430, 540, 'dark wet patch', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
put(U, 'story.2', b, '#bfbaab')
# 2 habitats story.3
b = rc(800, 260, '#cfe3a8', 0, 400, 470, 'style="stroke:none"') + at(el(0, 0, 90, 44, '#5fae4a', -15), 150, 410, 1.1) + at(circ(0, 0, 42, '#8f8f98') + ''.join(f'<path d="M{-36+k*0},{-24+k*16} Q0,{-14+k*16} 36,{-24+k*16}" fill="none" stroke="#1f2440" stroke-width="3"/>' for k in range(4)), 130, 340, 1.0) + T(150, 520, 'pill bug, rolled up', 's')
b += at(path('M-60,-60 L60,-60 L48,60 L-48,60Z', '#d2693f') + rc(136, 24, '#c25a32', 3, 0, -64) + circ(-4, 40, 10, '#4a3626'), 400, 330, 1.1) + f'<path d="M334,420 q20,-30 50,-10 t50,-6 t40,10" fill="none" stroke="#d98a8a" stroke-width="12" stroke-linecap="round"/>' + T(400, 520, 'earthworm by the hole', 's')
b += at(path('M-60,-60 L60,-60 L48,60 L-48,60Z', '#d2693f') + rc(136, 24, '#c25a32', 3, 0, -64), 650, 330, 1.1)
for k in range(3): b += at(el(0, 0, 14, 8, '#6b3a2a') + circ(-16, 0, 6, '#6b3a2a') + circ(14, 0, 6, '#6b3a2a') + el(2, -16, 9, 7, WH) , 604+k*52, 238, 1.3)
b += T(650, 520, 'ants carry their young', 's')
put(U, 'story.3', b, '#fff6e0')
# 3 postcard
U = 'sci.health.safe-messages.L1'
b = at(rc(600, 400, WH, 8) + thin(40, -150, 40, 150, '#bbb', 3) + circ(-170, 40, 60, 'none').replace('fill="none"', 'fill="none" style="stroke-width:5"') + circ(-170, 40, 46, 'none') + T(-170, 48, 'STAMP', 's') + rc(70, 84, '#cfe8a8', 3, 236, -140) + thin(-250, -120, -20, -120, INK, 3) + T(-240, -150, 'From: Your School', 's', 'start') + ''.join(thin(-250, 30+k*36, 0, 30+k*36, '#9aa6c4', 3) for k in range(0)) + ''.join(thin(70, -60+k*40, 250, -60+k*40, '#9aa6c4', 3) for k in range(4)), 400, 300, 1.0, -3)
b = b.replace('STAMP', 'postmark')
put(U, 'story.2', b, '#d9c9a0')
# 4 postbag
b = rc(800, 600, '#cfe8f5', 0, 400, 300, 'style="stroke:none;opacity:.0"') + at(path('M-170,-110 L170,-110 L190,150 Q0,190 -190,150Z', '#c98f5a') + path('M-170,-110 Q0,-60 170,-110', '#a9743f') + ''.join(at(rc(64, 44, '#fff8e8' if k%2==0 else '#3a3a48', 3) + thin(-24, -10, 24, -10, '#999' if k%2==0 else '#ddd', 2), -110+(k%4)*74, -50+(k//4)*66, 1, -14+k*7) for k in range(8)), 400, 320, 1.1) + at(rc(60, 50, '#f2c744', 6, 0, 0) + path('M-18,-25 Q-18,-52 0,-52 Q18,-52 18,-25', 'none', 6) + circ(0, 2, 6, INK), 400, 180, 1.2)
b += T(400, 540, 'letters, pale and dark, mixed together', 's')
put(U, 'story.4', b, '#e8f1f6')
# 5 magpie robin
U = 'sci.how-we-know.asking-questions.L1'
b = rc(800, 600, SKY, 0, 400, 300) + ''.join(at(el(0, 0, 40, 60, '#7ab648'), 60+k*120, 80, 1, k*20) for k in range(0)) + rc(760, 120, '#9bd27a', 0, 400, 140, 'style="stroke:none"') + at(circ(0, 0, 30, '#5fae4a') + circ(60, 20, 26, '#7ab648') + rc(10, 80, '#8a5a2b', 2, 0, 60), 120, 160, 1) + rc(800, 40, '#d9c9a0', 0, 400, 470) + rc(800, 40, '#b99f6a', 0, 400, 510)
bd = bird('#1f2440', WH, '#1f2440', '#1f2440', 1.5, False, '#555', '#1f2440')
b += at(bd.replace('M-96', 'M-96'), 220, 420, 1) + f'<g transform="translate(580 420) scale(-1 1)" opacity=".5">{bd}</g>' + rc(300, 8, WH, 0, 400, 300, 'style="opacity:0"') + T(580, 330, 'his reflection in the glass', 's')
b += rect(60, 210, 680, 4, '#ffffff', 0).replace('fill="#ffffff"', 'fill="#fff" opacity=".0"')
put(U, 'story.3', b)
# 6 colour story.2
U = 'sci.light.colour.L1'
b = ''.join(at(path('M-40,-30 Q-50,40 0,44 Q50,40 40,-30Z', '#a9743f') + el(0, -30, 40, 10, c), 110+k*130, 480, 1.0) for k, c in enumerate(('#2a5db0', YEL, RED)))
b += T(240, 570, 'dark blue, yellow, red', 's') + ''.join(at(rc(6, 90, '#c98f5a', 2) + el(0, -50, 7, 14, c), 150+k*60, 400, 1, -20+k*20) for k, c in enumerate(('#2a5db0', YEL, RED)))
b += at(rc(300, 380, '#f4efe0', 4) + thin(-130, -190, -130, -210, INK, 4) + thin(130, -190, 130, -210, INK, 4) + rc(10, 120, '#8a5a2b', 3, 0, 60) + ''.join(circ(x, y, 56, '#5fae4a') for x, y in ((0, -80), (-60, -40), (60, -40), (0, -20))) + ''.join(at(el(0, 0, 14, 8, '#2a5db0') + circ(11, -4, 6, '#2a5db0') + poly([(-14, 0), (-30, 8), (-14, 6)], '#2a5db0') + poly([(15, -4), (22, -2), (15, 0)], ORG), x, y, 1) for x, y in ((-50, -100), (30, -110), (-80, -40), (40, -50), (-10, -60), (70, -20), (-30, 0))), 600, 270, 1.0)
put(U, 'story.2', b, '#e9d8b8')
# 7 paper boats
U = 'sci.materials.using-materials.L1'
b = rc(800, 280, '#cfd3da', 0, 400, 100, 'style="stroke:none"') + ''.join(rect(30+k*190, 30, 160, 200, '#e6dfd0' if k%2 else '#d9cdb4', 2) + ''.join(rect(50+k*190+c*50, 50+r*60, 30, 40, '#7aa3c6', 2) for r in range(3) for c in range(3)) for k in range(4))
b += rc(800, 90, '#9a9aa0', 0, 400, 275, 'style="stroke:none"') + rc(800, 250, '#7aa3c6', 0, 400, 450, 'style="stroke:none"') + path('M0,300 Q200,320 400,300 T800,300', 'none', 4, 'stroke="#fff6e0"')
for k in range(6): b += at(circ(0, 0, 4, 'none'), 0, 0)
b += ''.join(at(path('M-22,-12 Q0,-4 22,-12 Q0,-6 -22,-12', 'none') + el(0, 4, 56, 6, 'none') + '', 0, 0, 1) for _ in range(0))
b += ''.join(f'<path d="M{x-30},{y} q30,-14 60,0" fill="none" stroke="#fff" stroke-width="3" opacity=".8"/>' for x, y in ((120, 520), (330, 560), (560, 535), (700, 500), (210, 470)))
b += ''.join(at(poly([(-30, 12), (30, 12), (22, 34), (-22, 34)], c) + poly([(-2, -34), (-2, 8), (26, 8)], WH), x, y, 1) for x, y, c in ((260, 410, RED), (520, 440, YEL)))
b += ''.join(at(el(0, 0, 70, 12, '#b9b4a6') + rc(14, 16, '#2a2f45', 2, 0, -14), 0, 0, 0) for _ in range(0))
def scooter(x, y, c): return at(circ(-34, 18, 12, '#2a2f45') + circ(34, 18, 12, '#2a2f45') + path('M-34,18 L-10,-8 L18,-8 L34,18', 'none', 5) + rc(40, 12, c, 5, -4, -14) + thin(24, -8, 30, -34, INK, 5) + thin(22, -34, 42, -34, INK, 5), x, y, 1)
b += scooter(120, 290, RED) + scooter(340, 290, BLUE) + scooter(560, 290, GREEN) + scooter(740, 290, ORG)
put(U, 'story.3', b, '#cfd3da')
# 8 brinjal balcony night
U = 'sci.plants.plant-parts.L1'
b = rc(800, 600, '#1f2440', 0, 400, 300, 'style="stroke:none"') + starfield(0) + building(120, 220, 200, 420, '#2f3a5e') + building(330, 180, 160, 340, '#38446a') + building(700, 200, 220, 400, '#2f3a5e')
b += ''.join(thin(60+k*64, 0, 40+k*64, 600, '#8fc9ee', 2) for k in range(14))
b += rc(560, 24, '#8f8f98', 3, 400, 500) + rc(560, 110, '#4a4f66', 3, 400, 555) + ''.join(thin(130+k*40, 440, 130+k*40, 488, '#8f8f98', 5) for k in range(12)) + thin(120, 440, 680, 440, '#8f8f98', 6)
b += pot(400, 440, 1.0).replace('translate(400 440)', 'translate(400 430)')
b += f'<path d="M400,430 Q420,320 470,230" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M400,430 Q420,320 470,230" fill="none" stroke="#5fae4a" stroke-width="6" stroke-linecap="round"/>' + ''.join(el(x, y, 30, 15, '#5fae4a', r) for x, y, r in ((440, 330, 30), (370, 350, -20), (480, 260, 40), (430, 290, -30))) + brinjal(468, 380, .8) + brinjal(404, 290, .7)
b += ''.join(f'<path d="M{x},{y} l-6,18" stroke="#8fc9ee" stroke-width="3"/>' for x, y in ((100, 100), (250, 60), (540, 90), (620, 40), (300, 150), (700, 150))) + T(150, 575, 'Kochi, rain at night', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
put(U, 'story.0', b, '#1f2440')
# 9 brinjal flower + bee
b = rc(800, 600, '#cfe8f5', 0, 400, 300, 'style="stroke:none"') + f'<path d="M80,560 Q200,300 330,200" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M80,560 Q200,300 330,200" fill="none" stroke="#5fae4a" stroke-width="7" stroke-linecap="round"/>'
b += at(''.join(at(el(0, -48, 26, 50, '#a77be0'), 0, 0, 1, a) for a in range(0, 360, 60)) + circ(0, 0, 26, '#f6d84a'), 330, 200, 1.3)
b += at(el(0, 0, 22, 14, YEL) + thin(-6, -14, -6, 14, INK, 5) + thin(6, -14, 6, 14, INK, 5) + circ(-26, 0, 10, '#4a3626') + el(0, -16, 14, 8, '#e8f4ff', -20), 330, 200, 1.2)
b += f'<path d="M500,300 Q560,380 600,420" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M500,300 Q560,380 600,420" fill="none" stroke="#5fae4a" stroke-width="7" stroke-linecap="round"/>' + at(el(0, 22, 18, 34, '#6fbf4a', 6), 610, 460, 1.1) + at(path('M-26,-6 Q0,-30 26,-6 L16,10 L-16,10Z', '#4a9a3a'), 610, 428, 1.1)
b += T(330, 372, 'flower and bee', 's') + T(620, 560, 'tiny green brinjal', 's')
put(U, 'story.4', b, '#cfe8f5')
# 10 peepal in wall crack
U = 'sci.plants.plants-near-me.L1'
b = rc(800, 600, '#8fc9ee', 0, 400, 300, 'style="stroke:none"') + rc(800, 380, '#e8c4a0', 0, 400, 400, 'style="stroke:none"') + ''.join(thin(0, 230+k*60, 800, 230+k*60, '#c9a37e', 3) for k in range(6)) + ''.join(thin(120+((k+r)%2)*0+k*160, 230+r*60, 120+k*160, 290+r*60, '#c9a37e', 3) for r in range(6) for k in range(5))
b += f'<path d="M400,210 L392,330 L410,400 L396,520" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><path d="M400,210 L392,330 L410,400 L396,520" fill="none" stroke="#2a2118" stroke-width="8"/>' + ''.join(dot(380+((k*37)%50), 340+((k*53)%90), 4, '#6b5a4a') for k in range(6))
b += f'<path d="M400,200 L400,140" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M400,200 L400,140" stroke="#7ab648" stroke-width="5"/>'
def peepal_leaf(rot): return at(thin(0, 0, 0, -34, '#5a7a2a', 4) + path('M0,-30 C-32,-28 -36,-72 -8,-82 L0,-110 L8,-82 C36,-72 32,-28 0,-30Z', '#7ab648') + thin(0, -34, 0, -92, INK, 2), 400, 150, 1, rot)
b += peepal_leaf(-65) + peepal_leaf(65) + peepal_leaf(-22) + peepal_leaf(22)
put(U, 'story.0', b)
# 11 koel on ledge
b = rc(800, 600, '#cfe8f5', 0, 400, 300, 'style="stroke:none"') + rc(800, 200, '#cfe3a8', 0, 400, 340, 'style="stroke:none"') + el(620, 420, 110, 24, '#7fc8ee') + T(620, 470, 'temple pond', 's') + rect(540, 330, 160, 50, '#e8c4a0', 4) + poly([(520, 330), (620, 280), (720, 330)], '#d2693f')
b += rc(40, 210, '#8a5a2b', 3, 260, 300) + ''.join(circ(260+dx, 150+dy, r, '#4a9a3a') for dx, dy, r in ((0, 0, 90), (-80, 30, 60), (80, 30, 60), (0, -50, 50))) + ''.join(dot(200+k*40, 140+(k%3)*40, 9, RED) for k in range(4)) + T(400, 110, 'big fig tree', 's', 'start')
b += rc(800, 60, '#d9c9a0', 0, 400, 560) + rc(800, 100, '#b99f6a', 0, 400, 590)
b += bird('#1f2440', '#3a3f5a', '#1f2440', '#1f2440', 1.0, False, '#9ab84a', '#2a3050').replace('<g', '<g') if False else f'<g transform="translate(250 485) scale(1.15)">{bird("#6b4a3a", "#d9c9a0", "#6b4a3a", "#6b4a3a", 1, False, "#c9d46a", "#4a3626")}</g>' + ''.join(dot(236+k*20, 470+(k%2)*12, 3.5, WH) for k in range(4))
b += T(300, 575, 'a she-koel on the ledge', 's')
put(U, 'story.2', b)
# 12 hairpin in wall crack
U = 'sci.seeds-and-life-cycles.seeds-and-germination.L1'
b = rc(800, 600, '#d9c9a0', 0, 400, 300, 'style="stroke:none"') + ''.join(thin(0, 100+k*100, 800, 100+k*100, '#bfa97a', 3) for k in range(5)) + poly([(400, 0), (420, 150), (380, 300), (412, 450), (396, 600), (440, 600), (452, 450), (424, 300), (462, 150), (440, 0)], '#4a3626')
b += f'<path d="M424,300 C420,360 430,420 420,520" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M424,300 C420,360 430,420 420,520" fill="none" stroke="#fffdf5" stroke-width="6" stroke-linecap="round"/>'
b += f'<path d="M424,300 L424,210" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M424,300 L424,210" stroke="#7ab648" stroke-width="5"/>' + el(404, 200, 24, 12, '#7ab648', -30) + el(446, 192, 24, 12, '#7ab648', 30)
b += at(thin(0, 0, 90, 0, INK, 8) + path('M0,-10 L90,-10 L90,10 L0,10', 'none', 5), 0, 0, 0)
b += at(path('M0,0 L110,0 Q130,0 130,14 Q130,28 110,28 L0,28', 'none', 6, 'stroke="#555"') , 0, 0, 0)
b += f'<path d="M170,236 L392,294 M170,262 L392,300" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M170,236 L392,294 M170,262 L392,300 M170,236 Q150,249 170,262" fill="none" stroke="#9aa0ab" stroke-width="6" stroke-linecap="round"/><path d="M170,236 Q150,249 170,262" fill="none" stroke="#9aa0ab" stroke-width="6" stroke-linecap="round"/>'
b += T(150, 330, 'hairpin', 's') + T(560, 400, 'long thin root', 's') + T(580, 200, 'green leaf', 's')
put(U, 'story.2', b)
# 13 rain on balcony rail night
U = 'sci.sound.hearing.L1'
b = rc(800, 600, '#1f2440', 0, 400, 300, 'style="stroke:none"') + ''.join(circ(80+k*150, 90+(k%2)*30, 60, '#3a4468') for k in range(6)) + poly([(560, 140), (520, 240), (560, 240), (500, 360), (610, 210), (566, 210), (600, 140)], YEL)
b += ''.join(rect(40+k*150, 330, 90, 120, '#2f3a5e', 2) + ''.join(rect(52+k*150+c*40, 345+r*50, 20, 28, '#ffd75a' if (k+r+c) % 3 else '#3a4468', 2) for r in range(2) for c in range(2)) for k in range(5) if k != 3)
b += ''.join(thin(30+k*55, 40+(k%3)*30, 20+k*55, 90+(k%3)*30, '#8fc9ee', 3) for k in range(14))
b += rc(800, 14, '#8f8f98', 3, 400, 510) + ''.join(thin(60+k*80, 517, 60+k*80, 600, '#8f8f98', 6) for k in range(10)) + rc(800, 30, '#8f8f98', 3, 400, 585)
b += ''.join(f'<path d="M{x-14},500 q14,-26 28,0" fill="none" stroke="#8fc9ee" stroke-width="3"/>' for x in (120, 260, 420, 600, 700)) + ''.join(drip(x, y, .5) for x, y in ((120, 450), (420, 470), (600, 440), (260, 420)))
put(U, 'story.4', b, '#1f2440')
# 14 dripping tap bucket
U = 'sci.sound.sources-of-sound.L1'
b = rc(800, 330, '#f1e6c9', 0, 400, 165, 'style="stroke:none"') + rc(800, 270, '#c9b17a', 0, 400, 465) + rc(800, 330, 'none', 0, 400, 165, 'style="stroke:none"')
b += rc(34, 120, GREY, 6, 400, 100) + rc(160, 36, GREY, 8, 330, 52) + rc(20, 60, GREY, 4, 270, 80) + rc(60, 18, '#555', 4, 400, 22) + drip(270, 160, 1.1)
b += at(path('M-90,-70 L90,-70 L70,90 L-70,90Z', STEEL) + el(0, -70, 90, 16, '#e9edf3') + thin(-60, -40, -50, 70, '#fff', 6), 270, 430, 1.3)
b += ''.join(thin(270+dx*130, 330+dy*130, 270+dx*170, 330+dy*170, '#f2a516', 6) for dx, dy in ((-.9, -.4), (-.6, -.8), (.9, -.4), (.6, -.8), (-.95, 0), (.95, 0))) + T(270, 580, 'ting!', 't').replace('class="t"', 'class="t" style="font-size:40px"') + el(270, 530, 90, 12, '#8fc9ee', 0)
b = b.replace(el(270, 530, 90, 12, '#8fc9ee', 0), '')
put(U, 'story.3', b)
# 15 crow at puddle, tulsi
U = 'sci.water.water-at-home.L1'
b = rc(800, 340, '#cfe8f5', 0, 400, 170, 'style="stroke:none"') + rc(800, 70, '#d9c9a0', 0, 400, 390) + rc(800, 190, '#b99f6a', 0, 400, 500) + el(220, 520, 150, 28, '#7fc8ee')
cb = bird('#1f2440', '#2a2f45', '#1f2440', '#1f2440', 1.0, False, '#555', '#1f2440')
b += f'<g transform="translate(200 440) scale(1.3) rotate(18)">{cb}</g>' + T(220, 575, 'a small puddle', 's')
b += pot(600, 300, 1.2) + ''.join(el(600+dx, 180+dy, 22, 11, '#5fae4a', r) for dx, dy, r in ((-30, 10, -30), (30, 0, 30), (0, -30, 90), (-20, -10, -60), (20, -20, 60))) + line([(600, 252), (600, 160)], 5, 'stroke="#5fae4a"')
b += drip(620, 120, .8) + drip(610, 230, .6) + rc(160, 18, '#a9743f', 3, 600, 392) + T(600, 470, 'tulsi pot on the ledge', 's')
put(U, 'story.3', b)
# 16 snail trail
U = 'sci.what-is-life.signs-of-life.L1'
b = rc(800, 600, '#e8dcc0', 0, 400, 300, 'style="stroke:none"') + rc(800, 330, '#6b4a2a', 0, 400, 435, 'style="stroke:none"') + ''.join(el(40+k*70, 285+(k%2)*8, 10, 5, '#5a3d20') for k in range(11))
b += f'<path d="M150,470 C260,430 300,500 420,455 S540,440 600,440" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" opacity=".25"/><path d="M150,470 C260,430 300,500 420,455 S540,440 600,440" fill="none" stroke="#e9eef4" stroke-width="10" stroke-linecap="round"/>'
b += at(rc(8, 70, '#8a5a2b', 3) , 70, 400, 1, 70).replace('', '') + at(path('M-6,0 L120,0', 'none', 4), 0, 0, 0)
b += at(rc(130, 10, '#8a5a2b', 4), 110, 440, 1, -12) + pot(680, 380, 1.5, '#d2693f') + el(680, 372, 76, 14, '#4a3626')
b += at(el(0, 24, 70, 16, '#c9b87a') + thin(60, 16, 74, -14, INK, 5) + thin(46, 14, 52, -16, INK, 5) + dot(74, -16, 5) + dot(52, -18, 5) + circ(-6, -10, 40, '#d9a06a') + f'<path d="M-6,-10 m0,-8 a8,8 0 1 1 -8,8 a16,16 0 1 1 16,-16 a26,26 0 1 1 -26,26" fill="none" stroke="{INK}" stroke-width="4"/>', 190, 420, 1.4, 0)
b += T(400, 560, 'a silver trail', 's')
put(U, 'story.2', b)


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

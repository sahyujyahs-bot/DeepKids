"""Code-drawn pictures for Born knowing and learning L2 (sci.animal-behaviour.born-knowing.L2).
python3 app/build/drawings_py/rw_born_knowing_l2.py <out dir>   writes <key>.svg files."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, arrow, curve, INK
from l45_h4 import rect, path, dashed, thin, tube, clock, stars, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN
from l5_two_strands import big, TEAL

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SKIN, SKIN2, HAIR, PURP, RED, NIGHT = '#b9774a', '#8a5636', '#2b2140', '#6c5a92', '#d8352a', '#26305c'
WOOD, PAPER, SAND = '#e0a95a', '#fffdf5', '#e3c68e'


def put(key, body, bg='#fff6e0'):
    open(f'{OUT}/{key}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))


def bg(f, y=0, h=600): return f'<rect x="0" y="{y}" width="800" height="{h}" fill="{f}"/>'
def red_arrow(x1, y1, x2, y2, col=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1)
    tip = [(x2, y2)] + [(x2 - 24 * math.cos(a + d), y2 - 24 * math.sin(a + d)) for d in (-0.5, 0.5)]
    return thin(x1, y1, x2 - 16 * math.cos(a), y2 - 16 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in tip)}" fill="{col}"/>'
def route(pts, col=RED, w=8, dash=False):
    (x1, y1), (x2, y2) = pts[-2:]
    a = math.atan2(y2 - y1, x2 - x1)
    tip = [(x2, y2)] + [(x2 - 24 * math.cos(a + d), y2 - 24 * math.sin(a + d)) for d in (-0.5, 0.5)]
    p = pts[:-1] + [(x2 - 16 * math.cos(a), y2 - 16 * math.sin(a))]
    return (f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {"stroke-dasharray=" + chr(34) + "4 15" + chr(34) if dash else ""}/>'
            f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in tip)}" fill="{col}"/>')
def num(x, y, n): return circ(x, y, 24, '#ffffff') + big(x, y + 11, n, 32)
def panel(x, y, w, h, f=PAPER): return rect(x, y, w, h, f, 16)


def spider(x, y, s=1, rot=0, col='#8a5a34'):
    b = ''
    for k, (a, r) in enumerate([(-62, 62), (-25, 56), (18, 56), (58, 66)]):
        for side in (-1, 1):
            t = math.radians(a)
            kx, ky = side * (10 + r * .55 * math.cos(t)), r * .62 * math.sin(t) - (10 if k < 2 else -4) - 14
            ex, ey = side * (10 + r * math.cos(t)), r * 1.05 * math.sin(t) - 14
            b += thin(side * 8, -14, kx, ky, INK, 5) + thin(kx, ky, ex, ey, INK, 4)
    b += el(0, 14, 20, 25, col) + el(0, -16, 13, 13, col) + dot(-5, -22, 2.4) + dot(5, -22, 2.4)
    return g(b, x, y, s, rot)


def web(cx, cy, R, n=12, turns=6, sp=INK, spi=INK, w=3, anchor=1.0, hi=None):
    b = ''
    P = lambda k, r: (cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n))
    for k in range(n):
        x, y = P(k, R * anchor)
        b += thin(cx, cy, round(x), round(y), RED if k == hi else sp, w + 4 if k == hi else w)
    pts = [P(i, R * (.16 + .78 * i / (n * turns))) for i in range(n * turns + 1)]
    return b + f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{spi}" stroke-width="{w}" stroke-linejoin="round"/>'


def tangle(x, y, w, h, col=INK, lw=3):
    seeds = [(0, .1, 1, .35), (0, .5, .7, 0), (.1, 0, .6, 1), (.3, 0, 1, .8), (0, .8, .9, .1), (.5, 0, .2, .95), (.05, .3, .95, .55), (.8, 0, .35, .8), (0, .65, .55, .45), (.65, .1, .75, .9), (.2, .2, .5, .7)]
    return ''.join(thin(x + a * w, y + b * h, x + c * w, y + d * h, col, lw) for a, b, c, d in seeds)


def eggbag(x, y, s=1, hole=True):
    b = el(0, 0, 70, 58, '#f6ecd2') + ''.join(path(f'M{-60 + k * 12},{-20 + k * 3} Q0,{-45 + k * 22} {60 - k * 8},{-10 + k * 6}', 'none', 2, '#c9b78e') for k in range(4))
    if hole: b += el(44, 14, 16, 20, '#5a4630')
    return g(b, x, y, s)


def head(x, y, r, skin=SKIN, hair='girl', eyes='open', mouth='smile', look=0):
    b = ''
    if hair == 'girl': b += circ(0, -r * 1.12, r * .34, HAIR)
    if hair == 'gran': b += circ(0, -r * 1.08, r * .36, '#b9b6c2')
    if hair == 'long': b += rect(-r * 1.08, -r * .5, r * 2.16, r * 1.9, HAIR, r * .5)
    b += circ(0, 0, r, skin)
    hc = '#b9b6c2' if hair == 'gran' else HAIR
    if hair != 'baby': b += path(f'M{-r},{-r * .1} A{r},{r} 0 0 1 {r},{-r * .1} Q{r * .5},{-r * .62} 0,{-r * .55} Q{-r * .5},{-r * .62} {-r},{-r * .1}Z', hc)
    else: b += path(f'M{-r * .25},{-r * .96} Q0,{-r * .55} {r * .3},{-r * .9}', 'none', 5, HAIR)
    for k in (-1, 1):
        ex = k * r * .36 + look * r * .12
        if eyes == 'open': b += dot(ex, r * .05, r * .09)
        elif eyes == 'shut': b += path(f'M{ex - r * .14},{r * .05} q{r * .14},{r * .12} {r * .28},0', 'none', 4)
        else: b += path(f'M{ex - k * r * .16},{-r * .08} l{k * r * .28},{r * .1} l{-k * r * .28},{r * .1}', 'none', 4)
    m = {'smile': f'M{-r * .28},{r * .42} q{r * .28},{r * .24} {r * .56},0', 'flat': f'M{-r * .2},{r * .5} h{r * .4}'}
    if mouth in m: b += path(m[mouth], 'none', 4)
    elif mouth == 'o': b += el(0, r * .5, r * .13, r * .15, '#7a2a33')
    elif mouth == 'cry': b += el(0, r * .5, r * .3, r * .25, '#7a2a33')
    return g(b, x, y)


def bust(x, y, r, shirt=ORG, **k):
    s = k.get('skin', SKIN)
    return path(f'M{x - r * 1.35},{y + r * 2.6} Q{x - r * 1.3},{y + r * 1.15} {x},{y + r * 1.15} Q{x + r * 1.3},{y + r * 1.15} {x + r * 1.35},{y + r * 2.6}Z', shirt) + rect(x - r * .28, y + r * .7, r * .56, r * .6, s, 6) + head(x, y, r, **k)


def side_head(x, y, r, skin=SKIN, away=False, strain=False, gran=False):
    """A head from the side. It faces right, or left when away."""
    hc = '#b9b6c2' if gran else HAIR
    b = circ(-r * 1.05, r * .1, r * .34, hc) + circ(0, 0, r, skin)
    b += path(f'M{r * .78},{-r * .62} A{r},{r} 0 1 0 {-r * .62},{r * .78} Q{-r * .25},{r * .3} {-r * .15},{-r * .25} Q{r * .3},{-r * .2} {r * .78},{-r * .62}Z', hc)
    b += path(f'M{r * .97},{r * .02} q{r * .2},{r * .2} {-r * .03},{r * .26}', skin)
    if strain: b += path(f'M{r * .4},{-r * .08} l{r * .28},{r * .1} l{-r * .28},{r * .1}', 'none', 4) + rect(r * .38, r * .42, r * .36, r * .16, '#ffffff', 3)
    else: b += dot(r * .55, 0, r * .09) + path(f'M{r * .42},{r * .48} q{r * .2},{r * .1} {r * .36},{-r * .04}', 'none', 4)
    return f'<g transform="translate({x} {y}) scale({-1 if away else 1} 1)">{b}</g>'


def sitter(x=0, y=0, top=ORG, skin=SKIN, legs=PURP, arms='rest', bed=True, away=False, strain=False, gran=False, kick=0):
    """Sitting on a bed edge, seen from the side, lower legs hanging to the right. Kneecap is near (430, 335)."""
    b = ''
    if bed: b += rect(40, 360, 330, 170, '#8c6cc8', 10) + rect(40, 350, 330, 36, '#f19ab4', 14)
    b += rect(168, 190, 96, 180, top, 34)
    shin = tube('M405,345 L405,470', 42, skin) + tube('M405,490 L450,490', 24, skin)
    b += f'<g transform="rotate({-kick} 405 345)">{shin}</g>'
    b += tube('M225,335 L400,335', 54, legs) + circ(428, 352, 13, skin)
    b += rect(203, 160, 30, 42, skin, 8) + side_head(216, 118, 58, skin, away, strain, gran)
    if arms == 'rest': b += tube('M215,225 L190,290 L235,325', 24, skin)
    if arms == 'bed': b += tube('M215,225 L175,290 L165,338', 24, skin)
    if arms == 'hook':
        b += tube('M215,225 L225,285 L300,262', 24, skin)
        b += tube('M235,215 L350,232 L335,262', 20, skin) + circ(318, 262, 24, skin)
        b += ''.join(path(f'M{303 + k * 11},{246} q6,16 0,32', 'none', 3) for k in range(4))
    return g(b, x, y)


def tap_hand(x, y, sleeve=BLUE, skin=SKIN2):
    """A flat hand seen from the side, fingers to the left, coming from the right."""
    b = tube(f'M150,0 L70,0', 34, skin) + rect(110, -26, 90, 52, sleeve, 8) + rect(10, -26, 74, 50, skin, 20)
    b += ''.join(path(f'M12,{-14 + k * 11} h34', 'none', 3) for k in range(1, 4)) + tube('M62,-24 L38,-36', 13, skin)
    return g(b, x, y)


def finger(x, y, rot=0, skin=SKIN2, sleeve=BLUE, L=90):
    """A pointing hand; the fingertip is at (x, y) and the hand lies to the right."""
    b = tube(f'M12,0 L{L},0', 22, skin) + rect(L - 6, -28, 84, 62, skin, 22) + ''.join(path(f'M{L},{10 + k * 9} h26', 'none', 3) for k in range(2)) + rect(L + 66, -30, 80, 66, sleeve, 8)
    return g(b, x, y, 1, rot)


def palm(x, y, s=1, skin=SKIN, shut=False, rot=0):
    """A baby's hand from the front, open or closed."""
    b = rect(-26, 30, 52, 90, skin, 18)
    if shut: b += rect(-46, -34, 92, 78, skin, 32) + ''.join(path(f'M{-30 + k * 20},-26 v36', 'none', 3) for k in range(4))
    else:
        b += ''.join(tube(f'M{-30 + k * 20},-20 L{-40 + k * 27},{-70 - (6 if k in (1, 2) else 0)}', 17, skin) for k in range(4)) + tube('M34,14 L66,-8', 17, skin)
        b += f'<rect x="-44" y="-36" width="88" height="82" rx="30" fill="{skin}" stroke="{INK}" stroke-width="4"/>' + path('M-22,4 q20,-18 46,-4', 'none', 3)
    return g(b, x, y, s, rot)


def turtle(x, y, s=1, rot=0):
    """A hatchling from above; the head points up when rot is 0."""
    b = ''.join(g(el(0, 0, 11, 34, '#57606b'), k * 42, -22, 1, k * 60) for k in (-1, 1)) + ''.join(g(el(0, 0, 9, 18, '#57606b'), k * 30, 42, 1, -k * 40) for k in (-1, 1))
    b += el(0, -54, 16, 20, '#57606b') + dot(-7, -62, 3) + dot(7, -62, 3) + el(0, 4, 38, 48, '#7d8894') + path('M0,-40 V48 M-34,-14 H34 M-36,12 H36 M-28,34 H28', 'none', 2.5)
    return g(b, x, y, s, rot)


def cow(x, y, s=1, pose='stand', col='#a8683e', face=1, adult=False):
    b = ''
    L = lambda pts: tube('M' + ' L'.join(f'{a},{c}' for a, c in pts), 15, col)
    if pose == 'lie':
        b += tube('M-50,46 L-10,58 L-46,62', 14, col) + tube('M52,46 L92,58 L56,62', 14, col) + el(0, 24, 92, 42, col) + tube('M70,8 L104,-22', 34, col)
        hx, hy = 122, -34
    elif pose == 'rise':
        b += L([(-58, 0), (-70, 36), (-62, 74)]) + L([(-34, 4), (-40, 40), (-34, 74)]) + L([(56, 46), (88, 54), (62, 72)]) + L([(40, 50), (66, 70), (34, 74)])
        b += f'<g transform="rotate(24)">{el(0, 6, 88, 38, col)}</g>' + tube('M74,32 L110,14', 32, col)
        hx, hy = 130, 4
    else:
        for lx in (-62, -40, 42, 62): b += L([(lx, 20), (lx - 2, 48), (lx, 80)])
        b += el(0, 0, 90, 42, col) + tube('M70,-14 L104,-52', 34, col)
        hx, hy = 122, -64
    if adult:
        b += path('M-30,38 q16,32 44,2Z', PINK) + path(f'M{hx - 14},{hy - 20} q-12,-26 6,-40 M{hx + 4},{hy - 22} q6,-26 24,-30', 'none', 8, '#d9d0c0')
    b += g(el(0, 0, 22, 9, col), hx - 26, hy - 10, 1, -14) + el(hx, hy, 32, 22, col) + el(hx + 26, hy + 6, 14, 14, '#e9c9a8') + dot(hx + 4, hy - 4, 4) + dot(hx + 31, hy + 4, 2.5)
    b += path(f'M-88,{0 if pose != "rise" else -28} q-22,16 -16,50', 'none', 6)
    return f'<g transform="translate({x} {y}) scale({s * face} {s})">{b}</g>'


def chick(x, y, s=1):
    b = thin(-8, 52, -8, 80, '#c9742a', 5) + thin(12, 52, 12, 80, '#c9742a', 5) + thin(-8, 80, 8, 80, '#c9742a', 5) + thin(12, 80, 28, 80, '#c9742a', 5)
    b += el(0, 20, 48, 38, '#f9d64a') + circ(40, -18, 27, '#f9d64a') + poly([(64, -16), (88, -4), (62, 2)], ORG) + dot(48, -22, 4) + path('M-26,16 q22,24 42,4', 'none', 4)
    return g(b, x, y, s)


def crow(x, y, s=1):
    b = thin(-6, 42, -6, 74, INK, 5) + thin(14, 42, 14, 74, INK, 5) + poly([(-46, 10), (-128, 52), (-112, 66), (-30, 38)], '#33343f')
    b += el(0, 8, 66, 38, '#33343f', -14) + circ(56, -26, 29, '#8a8a92') + path('M36,-46 A29,29 0 0 1 84,-32 L70,-26 Z', '#33343f') + poly([(82, -36), (130, -18), (80, -14)], '#26262e') + dot(64, -30, 4) + path('M-44,10 q40,34 76,0', 'none', 4, '#111')
    return g(b, x, y, s)


def torch(x, y, rot=0, s=1): return g(rect(-20, 0, 40, 110, STEEL, 8) + poly([(-20, 2), (20, 2), (32, -36), (-32, -36)], '#8f97a6') + rect(-32, -46, 64, 12, YEL, 4), x, y, s, rot)
def glow(x, y, r, col='#ffe98a'): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r * k:.0f}" fill="{col}" opacity=".22"/>' for k in (1, .75, .5, .3))
def chair(x, y): return rect(x - 55, y, 110, 16, WOOD, 4) + rect(x - 50, y + 16, 14, 104, WOOD, 3) + rect(x + 36, y + 16, 14, 104, WOOD, 3) + rect(x + 41, y - 110, 14, 110, WOOD, 3)
def pencil(x, y, rot=0, L=170): return g(rect(0, -9, L, 18, YEL, 3) + poly([(0, -9), (-28, 0), (0, 9)], '#f2d9b0') + poly([(-18, -3), (-28, 0), (-18, 3)], INK) + rect(L - 4, -9, 22, 18, PINK, 4), x, y, 1, rot)
def baby(x, y, s=1, eyes='open', mouth='smile', tilt=0, wrap_col='#bfe3f5'):
    """A newborn lying on the back, in a cloth, seen from above."""
    return g(path('M-52,40 Q-82,150 -36,214 Q0,238 36,214 Q82,150 52,40 Q0,72 -52,40Z', wrap_col) + path('M-50,70 Q10,110 58,80', 'none', 3) + g(head(0, 0, 62, hair='baby', eyes=eyes, mouth=mouth), 0, 0, 1, tilt), x, y, s)
def qm(x, y, size=90, col=RED): return big(x, y, '?', size, col)
def spines(x0, y0, n=7, dy=20): return ''.join(rect(x0 - 9, y0 + k * dy, 18, 14, '#ffffff', 4) for k in range(n))


# ---------- opening
b = path('M-10,470 Q300,380 810,430', 'none', 26, '#8a6238') + path('M560,425 Q640,260 730,60', 'none', 16, '#8a6238') + path('M120,440 Q150,250 260,60', 'none', 16, '#8a6238')
b += path('M560,425 q70,-40 110,10 q-60,40 -110,-10Z', GREEN) + path('M160,440 q-60,-60 -120,-20 q40,60 120,20Z', GREEN)
b += web(430, 225, 165, 12, 6, '#6b6f86', '#6b6f86', 3, 1.14) + spider(430, 225, .62, 180) + eggbag(190, 510, .9)
b += big(410, 560, 'the empty egg bag', 27, INK, 'start') + red_arrow(400, 550, 268, 524, INK, 4)
put('hook', b, '#e6f2ea')

# ---------- cards
b = ''.join(panel(20 + k * 260, 90, 240, 380) for k in range(3))
b += baby(140, 205, .95, 'shut', 'cry') + path('M90,222 q-6,20 2,30 M190,222 q6,20 -2,30', 'none', 5, BLUE)
b += baby(400, 205, .95, 'shut', 'none') + g(rect(-24, 20, 48, 74, '#ffffff', 10) + rect(-28, 4, 56, 20, BLUE, 5) + path('M-14,4 Q0,-34 14,4Z', '#e9b48a'), 400, 262, .9, 0)
b += finger(594, 292, 0, L=96).replace('scale(1)', 'scale(.92)') + palm(650, 290, 1.0, shut=True)
b += ''.join(big(140 + k * 260, 520, t, 32) for k, t in enumerate(['cries', 'sucks milk', 'grips a finger'])) + big(400, 58, 'A baby who is one day old', 34)
put('expl.0.0', b)

b = rect(90, 60, 620, 480, '#dcebf7', 40) + baby(400, 230, 1.35, 'open', 'o', 22) + finger(486, 262, -8, L=80)
b += route([(400, 112), (440, 112), (480, 128), (512, 160)]) + big(600, 340, 'a touch here', 30) + big(215, 130, 'her head', 30) + big(215, 168, 'turns this way', 30)
put('expl.0.1', b)

b = ''.join(panel(20 + k * 260, 80, 240, 400, '#e6f2ea') for k in range(3)) + ''.join(num(54 + k * 260, 114, k + 1) for k in range(3))
b += path('M36,380 Q140,330 246,370', 'none', 14, '#8a6238') + eggbag(120, 280, .95) + ''.join(spider(x, y, .24, r) for x, y, r in [(176, 290, 90), (200, 320, 120), (190, 262, 60), (214, 288, 90), (168, 340, 150), (222, 346, 120), (140, 356, 180)])
b += path('M296,380 Q400,330 506,370', 'none', 14, '#8a6238') + spider(410, 322, .5, 90)
b += path('M556,420 Q640,440 766,410', 'none', 14, '#8a6238') + path('M570,420 L590,130 M750,410 L740,130', 'none', 10, '#8a6238') + web(662, 270, 84, 12, 5, '#6b6f86', '#6b6f86', 2.5, 1.0) + spider(662, 270, .36, 180)
b += ''.join(big(140 + k * 260, 530, t, 29) for k, t in enumerate(['out of the egg bag', 'alone', 'her first web']))
put('expl.1.0', b)

b = web(330, 300, 250, 14, 7, INK, '#2b7fc4', 4, 1.06, hi=13) + big(690, 150, 'a spoke', 36, RED) + thin(620, 145, 545, 205, RED, 4) + big(690, 420, 'the spiral', 36, '#2b7fc4') + thin(612, 412, 566, 375, '#2b7fc4', 4)
put('expl.1.1', b)

def webpair():
    b = panel(20, 70, 370, 440, '#e6f2ea') + panel(410, 70, 370, 440, '#f3ead9')
    b += web(205, 285, 150, 14, 7, INK, INK, 2.5, 1.06) + spider(205, 285, .62, 180)
    b += path('M414,110 L414,76 L776,76 L776,80 L440,84 L430,380 L414,400Z', '#d9c8a8') + tangle(430, 84, 290, 260, INK, 2.5)
    return b + el(560, 206, 20, 16, '#b9a27c') + ''.join(path(f'M560,204 l{dx},{dy} l{dx * .9:.0f},{abs(dy) + 30}', 'none', 3) for dx, dy in [(-34, -36), (-48, -14), (-44, 8), (-26, 26), (34, -36), (48, -14), (44, 8), (26, 26)]) + circ(560, 226, 9, '#b9a27c')
put('expl.1.2', webpair() + big(205, 560, 'a round web', 34) + big(595, 560, 'a tangle', 34))

b = spider(120, 300, 1.7) + big(120, 470, 'a spider', 32) + circ(420, 300, 140, '#fbd9c6') + circ(420, 300, 62, '#f3b193')
b += dashed([(140, 318), (312, 208)], INK, 3) + dashed([(140, 322), (312, 392)], INK, 3) + big(420, 480, 'one of her cells,', 30) + big(420, 516, 'drawn very big', 30)
def helix(x, y, L, amp, wl, w=8):
    a = [(x + i, y + amp * math.sin(2 * math.pi * i / wl)) for i in range(0, L + 1, 4)]
    c = [(x + i, y - amp * math.sin(2 * math.pi * i / wl)) for i in range(0, L + 1, 4)]
    r = ''.join(thin(a[i][0], a[i][1], c[i][0], c[i][1], '#8f8f98', 3) for i in range(2, len(a), 4))
    return r + ''.join(f'<polyline points="{" ".join(f"{p:.0f},{q:.0f}" for p, q in z)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for z, col in ((a, TEAL), (c, ORG)))
b += helix(378, 300, 84, 16, 42, 5) + dashed([(464, 270), (600, 196)], INK, 3) + dashed([(464, 330), (600, 404)], INK, 3)
b += panel(590, 190, 196, 220) + helix(606, 300, 164, 48, 82, 9) + big(688, 470, 'genes', 36, TEAL)
put('expl.2.0', b)

b = spider(160, 170, 1.7) + big(160, 300, 'mother', 32) + spider(160, 430, 1.1, 0, '#a9794a') + big(160, 540, 'father', 32)
b += red_arrow(280, 185, 410, 262, TEAL) + red_arrow(280, 420, 410, 342, TEAL) + big(365, 190, 'genes', 30, TEAL) + big(365, 430, 'genes', 30, TEAL)
b += circ(480, 302, 56, '#f6ecd2') + helix(450, 302, 60, 14, 30, 5) + big(480, 400, 'egg', 32) + red_arrow(550, 302, 620, 302, INK) + spider(690, 302, .7) + big(690, 400, 'spiderling', 32)
put('expl.2.1', b)

b = bg('#d9ecf7', 0, 450) + bg('#9cc46a', 340, 260)
b += cow(660, 262, 1.1, 'stand', '#efe2cf', -1, True) + cow(100, 410, .78, 'lie', '#c07a48') + cow(335, 402, .78, 'rise', '#c07a48') + cow(590, 398, .78, 'stand', '#c07a48')
b += ''.join(num(x, 500, n + 1) for n, x in enumerate([110, 345, 600])) + big(110, 560, 'just born', 30) + big(345, 560, 'back legs first', 30) + big(600, 560, 'standing', 30)
put('expl.3.0', b)

def beach():
    b = bg(NIGHT) + ''.join(f'<rect x="0" y="0" width="{w}" height="330" fill="#8fb4e0" opacity=".16"/>' for w in (360, 280, 200, 120)) + ''.join(dot(x, y, 2.5, '#fff6e0') for x, y in [(60, 60), (150, 110), (250, 50), (340, 130), (440, 60), (520, 120), (90, 180), (210, 190)])
    b += path('M-10,330 L300,330 Q330,420 250,620 L-10,620Z', '#3f6ea6') + path('M300,330 L810,300 L810,620 L250,620 Q330,420 300,330Z', '#b39a6b') + ''.join(path(f'M{20 + k * 8},{380 + k * 55} q30,-14 60,0 t60,0 t60,0', 'none', 4, '#a9c9ea') for k in range(3))
    b += path('M560,312 Q600,180 660,210 Q700,110 760,190 Q810,180 810,300Z', '#141a38')
    return b
b = beach() + turtle(470, 470, .9, -84) + red_arrow(405, 462, 318, 452, YEL)
b += big(140, 285, 'brighter sky', 32, '#ffffff') + big(140, 560, 'the sea', 34, '#ffffff') + big(660, 262, 'dark land', 32, '#ffffff') + big(520, 560, 'hatchling', 32)
put('expl.3.1', b)
def lamp(x, y, h=260): return rect(x - 6, y - h, 12, h, '#3a3f52', 3) + path(f'M{x},{y - h} q-6,-34 -64,-30', 'none', 12, '#3a3f52') + glow(x - 74, y - h - 16, 110) + el(x - 74, y - h - 20, 30, 14, '#fff3b0')
b = beach() + lamp(740, 420) + turtle(470, 470, .9, 62) + red_arrow(536, 430, 620, 372, YEL)
b += big(140, 560, 'the sea', 34, '#ffffff') + big(580, 90, 'street light', 32, '#ffffff') + big(470, 570, 'hatchling', 32)
put('expl.4.0', b)

b = bg('#d9ecf7') + rect(-10, 420, 820, 200, '#e9c9a8', 0) + rect(-10, 400, 820, 30, '#b06a4a', 4) + crow(230, 322, 1.3)
b += el(470, 398, 92, 20, STEEL) + path('M400,392 Q470,330 540,392Z', '#ffffff') + ''.join(el(430 + k * 20, 378 - (k % 2) * 12, 6, 3, '#ffffff', 20 * k) for k in range(5))
b += circ(670, 170, 88, '#ffffff') + ''.join(thin(670 + 72 * math.sin(a), 170 - 72 * math.cos(a), 670 + 82 * math.sin(a), 170 - 82 * math.cos(a), INK, 5) for a in [k * math.pi / 6 for k in range(12)])
b += big(670, 122, '12', 24) + big(729, 179, '3', 24) + big(670, 238, '6', 24) + big(612, 179, '9', 24) + thin(670, 170, 670, 116 + 14, INK, 6) + thin(670, 170, 670 - 46 * math.sin(math.pi / 3), 170 + 46 * math.cos(math.pi / 3), INK, 9) + big(470, 480, 'rice, every morning at 8', 34)
put('expl.5.0', b)

def bubble(x, y, w, h, s, tx, size=36): return path(f'M{x + w * .3},{y + h - 4} L{tx[0]},{tx[1]} L{x + w * .5},{y + h - 4}', PAPER) + el(x + w / 2, y + h / 2, w / 2, h / 2, PAPER) + big(x + w / 2, y + h / 2 + 12, s, size)
b = ''
for k, (word, lab, sh) in enumerate([('paal', 'Tamil at home', GREEN), ('doodh', 'Hindi at home', BLUE)]):
    x = k * 400
    b += panel(x + 15, 50, 370, 460, '#e6f2ea' if k == 0 else '#f3ead9') + bubble(x + 180, 80, 160, 90, word, (x + 160, 190)) + bust(x + 105, 230, 52, sh, skin=SKIN2, hair='long')
    b += rect(x + 200, 290, 50, 76, '#ffffff', 8) + baby(x + 312, 300, .68, 'open', 'smile') + tube(f'M{x + 165},330 L{x + 200},330', 18, SKIN2) + big(x + 200, 560, lab, 32)
put('expl.5.1', b)

b = ''
for k, (lab, hits) in enumerate([('first day', 3), ('a few days later', 8)]):
    x = k * 400
    b += panel(x + 15, 90, 370, 400) + chick(x + 90, 190, .9 + .2 * k)
    gr = [(x + 70 + (i % 5) * 64, 340 + (i // 5) * 88) for i in range(10)]
    for i, (gx, gy) in enumerate(gr):
        hit = (i * 7) % 10 < hits
        b += el(gx, gy, 13, 8, YEL, 20)
        cx, cy = (gx, gy) if hit else (gx + 24, gy - 26 if i % 2 else gy + 26)
        b += thin(cx - 10, cy - 10, cx + 10, cy + 10, RED, 5) + thin(cx - 10, cy + 10, cx + 10, cy - 10, RED, 5)
    b += big(x + 200, 545, lab, 34) + big(x + 284, 190, f'{hits} on a grain', 25)
b += el(250, 48, 13, 8, YEL, 20) + big(272, 58, 'a grain', 28, INK, 'start') + thin(440, 38, 460, 58, RED, 5) + thin(440, 58, 460, 38, RED, 5) + big(474, 58, 'a peck', 28, INK, 'start')
put('expl.6.0', b)

b = bg('#d9ecf7') + path('M-10,90 Q400,30 810,90', 'none', 16, '#5d7c35') + ''.join(path(f'M{40 + k * 60},{78 - 22 * math.sin(k / 4)} l-26,60', 'none', 8, '#7ab648') for k in range(13))
G1, G2 = '#9a9a3e', '#c9b85a'
def strands(x, y, w, h, n, seed, col): return ''.join(path(f'M{x + ((k * 37 + seed) % w)},{y + ((k * 53) % h)} q{(k * 29) % 60 - 30},{(k * 17) % 40} {(k * 41) % 90 - 45},{(k * 23) % 60 - 10}', 'none', 4, col if k % 2 else '#7d8a30') for k in range(n))
b += path('M150,70 v110', 'none', 6, G1) + strands(110, 170, 80, 110, 18, 3, G2)
b += path('M400,66 v70', 'none', 7, G1) + path('M400,130 Q330,190 345,270 Q400,330 455,270 Q470,190 400,130Z', G2) + el(385, 210, 20, 26, '#d9ecf7') + el(428, 262, 16, 18, '#d9ecf7') + strands(360, 150, 80, 120, 10, 9, G1)
b += path('M650,72 v50', 'none', 9, G1) + path('M650,110 Q610,170 590,250 Q580,330 640,340 L640,450 L690,450 L690,310 Q730,270 700,200 Q680,150 650,110Z', G2) + ''.join(path(f'M{606 + k * 4},{200 + k * 26} q44,24 88,0', 'none', 3, '#8a7a30') for k in range(5)) + ''.join(path(f'M640,{350 + k * 24} l50,14', 'none', 3, '#8a7a30') for k in range(4))
b += ''.join(big(x, 540, t, 30) for x, t in [(150, 'an early try'), (400, 'later, with gaps'), (655, 'a finished nest')])
put('expl.7.0', b)

def kid(x, y, s=1, shirt=ORG, arms='down', hair='baby', legs=((-14, 0), (14, 0)), eyes='open', mouth='smile', skin=SKIN):
    b = tube(f'M-14,60 L{-14 + legs[0][0] + 14},{120 + legs[0][1]}', 20, skin) + tube(f'M14,60 L{14 + legs[1][0] - 14},{120 + legs[1][1]}', 20, skin)
    if arms == 'out': b += tube('M-26,2 L-84,-14', 17, skin) + tube('M26,2 L84,-14', 17, skin)
    elif arms == 'down': b += tube('M-28,2 L-42,52', 17, skin) + tube('M28,2 L42,52', 17, skin)
    return g(b + rect(-34, -18, 68, 86, shirt, 22) + head(0, -62, 46, skin, hair, eyes, mouth), x, y, s)
b = ''.join(panel(20 + k * 260, 80, 240, 400) for k in range(3))
b += rect(24, 430, 232, 46, '#8c6cc8', 8) + kid(140, 272, 1, BLUE, 'none', legs=((-34, -6), (24, 28))) + tube('M30,300 L92,286', 26, SKIN2) + tube('M250,300 L188,286', 26, SKIN2) + red_arrow(60, 400, 110, 412, RED, 5)
b += tube('M370,400 L330,425', 22, SKIN) + tube('M430,400 L470,425', 22, SKIN) + rect(364, 300, 72, 110, GREEN, 22) + tube('M368,324 L330,398', 17, SKIN) + tube('M432,324 L470,398', 17, SKIN) + head(400, 262, 48, hair='baby', mouth='o') + thin(290, 440, 510, 440, INK, 4)
b += kid(660, 288, 1, ORG, 'out', legs=((-34, 14), (28, 18))) + thin(550, 440, 770, 440, INK, 4)
b += ''.join(big(140 + k * 260, 530, t, 29) for k, t in enumerate(['newborn, held up', 'falls many times', 'about one year old']))
put('expl.8.0', b)

b = head(470, 300, 150, eyes='shut', mouth='o') + circ(180, 250, 56, '#ffffff') + path('M150,230 l30,20 l-10,30 M180,250 l34,-20 M196,284 l16,-22', 'none', 3, GREY) + ''.join(thin(40, y, 100, y, GREY, 5) for y in (215, 250, 285)) + big(180, 370, 'a paper ball', 32) + big(470, 530, 'the eyes shut by themselves', 34)
put('expl.9.0', b)

def body_path(): return sitter(40, 20, arms='none') + spines(238, 196, 8, 21)
b = body_path()
b += route([(462, 352), (420, 334), (262, 334), (262, 330), (248, 330), (248, 318)], RED, 7)
b += route([(226, 318), (226, 372), (300, 378), (368, 378)], '#2b7fc4', 7)
b += tap_hand(490, 385) + num(520, 318, 1) + num(350, 296, 2) + num(300, 424, 3)
b += path('M500,520 Q570,505 610,470', 'none', 7, INK) + red_arrow(600, 482, 622, 452, INK) + num(560, 548, 4)
b += big(560, 120, 'spinal cord,', 30) + big(560, 156, 'in the back', 30) + thin(464, 126, 256, 230, INK, 3) + big(640, 260, 'thigh muscle', 30) + thin(540, 262, 372, 340, INK, 3)
put('expl.10.0', b)
b = body_path() + el(256, 120, 30, 22, '#f4a6b8') + path('M236,122 q10,-12 20,0 t22,-2', 'none', 3)
b += route([(462, 352), (420, 334), (248, 334), (248, 318)], RED, 7) + route([(226, 318), (226, 372), (300, 378), (368, 378)], RED, 7)
b += route([(238, 306), (238, 220), (248, 170), (252, 148)], '#2b7fc4', 9, True) + tap_hand(490, 385)
b += big(560, 90, 'brain', 32) + thin(510, 86, 292, 116, INK, 3) + thin(450, 200, 520, 200, RED, 8) + big(540, 211, 'makes the kick', 30, INK, 'start') + thin(450, 256, 520, 256, '#2b7fc4', 9).replace('/>', ' stroke-dasharray="4 15"/>') + big(540, 267, 'you feel the tap', 30, INK, 'start')
put('expl.10.1', b)

def box(x): return rect(x, 90, 350, 380, '#e9edf5', 8) + rect(x + 16, 106, 318, 348, '#3a3f52', 4)
def bad_web(cx, cy, R):
    n = 11
    sp = [(cx + R * (1 if k % 3 else .72) * math.cos(2 * math.pi * k / n + (.18 if k % 2 else -.1)), cy + R * (1 if k % 4 else .8) * math.sin(2 * math.pi * k / n + (.18 if k % 2 else -.1))) for k in range(n)]
    b = ''.join(thin(cx, cy, x, y, '#ffffff', 3) for x, y in sp)
    for t in (.3, .5, .74):
        for k in range(n):
            if (k * 5 + int(t * 10)) % 4 == 0: continue
            (x1, y1), (x2, y2) = sp[k], sp[(k + 1) % n]; u = t + (.1 if k % 2 else -.06)
            b += thin(cx + (x1 - cx) * t, cy + (y1 - cy) * t, cx + (x2 - cx) * u, cy + (y2 - cy) * u, '#ffffff', 3)
    return b
b = box(30) + box(420) + bad_web(205, 280, 145) + web(595, 280, 145, 14, 7, '#ffffff', '#ffffff', 3) + big(205, 530, 'an early web', 34) + big(595, 530, 'a later web', 34)
put('expl.11.0', b)

# ---------- the same kolam, drawn three times
def kolam(x, y, off):  # six petals round a dot; off: how far the hand strays
    R = random.Random(7); j = lambda: R.uniform(-off, off); b = ''
    for k in range(6):
        t = math.radians(60 * k - 90); q = lambda r, a: (r * math.cos(t + a) + j(), r * math.sin(t + a) + j()); e, l, r, c, h = q(12, 0), q(62, -.62), q(62, .62), q(92, 0), q(12, 0)
        b += path(f'M{e[0]:.0f},{e[1]:.0f} Q{l[0]:.0f},{l[1]:.0f} {c[0]:.0f},{c[1]:.0f} Q{r[0]:.0f},{r[1]:.0f} {h[0]:.0f},{h[1]:.0f}', w=6, col='#ffffff'); d = q(74, math.pi / 6); b += dot(round(d[0]), round(d[1]), 6, '#ffffff')
    return g(b + dot(0, 0, 7, '#ffffff'), x, y)
put('term.2', bg('#f0d9a8', 0, 150) + rect(290, -10, 220, 160, '#8c5a2b', 4) + thin(400, 0, 400, 150, INK, 4) + bg('#a5573f', 150, 450) + thin(0, 150, 800, 150, INK, 4) + kolam(140, 320, 17) + kolam(400, 320, 6) + kolam(660, 320, 0) + ''.join(big(x, 500, t, 34, '#ffffff') for x, t in ((140, 'first try'), (400, 'later'), (660, 'after a week'))))

# ---------- Stop Test
ROWS = ['Loose', 'Trying to stop', 'Pulling fingers']
def results(x, y, w=300, h=270, size=23):
    b = rect(x, y, w, h, PAPER, 6) + thin(x + w * .6, y, x + w * .6, y + h, INK, 3) + thin(x + w * .8, y, x + w * .8, y + h, INK, 3)
    return b + ''.join(thin(x, y + h * (k + 1) / 4, x + w, y + h * (k + 1) / 4, INK, 3) + big(x + 10, y + h * (k + 1.5) / 4 + 8, r, size, INK, 'start') for k, r in enumerate(ROWS))
b = sitter(0, 20) + results(490, 140) + big(520, 185, 'my table', 26, INK, 'start') + pencil(560, 470, 20, 130) + thin(370, 553, 480, 553, INK, 4)
put('setup.e1.0', b)
b = bust(210, 290, 84, ORG, look=1, mouth='flat') + dot(330, 210, 9, PAPER) + circ(330, 212, 9, PAPER) + circ(365, 180, 14, PAPER) + el(560, 190, 190, 140, PAPER)
b += g(tube('M-80,0 L30,0', 42, PURP) + tube('M36,8 L36,90', 32, SKIN) + tube('M36,104 L68,104', 18, SKIN), 530, 130) + qm(660, 220, 100)
put('setup.e1.1', b)
b = sitter(0, 20, arms='hook', away=True) + tap_hand(470, 375) + red_arrow(276, 220, 236, 214) + red_arrow(374, 220, 414, 220) + big(600, 130, 'pull hard!', 36)
put('setup.e1.4', b)
b = sitter(0, 20, top=BLUE, skin=SKIN2, legs='#4d6a58', away=True, arms='bed') + tube('M300,420 L300,548', 26, TEAL) + tube('M334,420 L334,548', 26, TEAL) + tube('M300,560 L322,560', 18, HAIR) + tube('M334,560 L358,560', 18, HAIR) + rect(276, 296, 82, 140, ORG, 24) + rect(305, 272, 26, 34, SKIN, 6) + side_head(318, 236, 46) + tube('M322,326 L372,384 L440,394', 22, SKIN) + rect(428, 380, 48, 30, SKIN, 13) + big(630, 230, 'stand', 34) + big(630, 270, 'to the side', 34)
put('setup.e1.5', b)
def e1table():
    b = panel(40, 40, 720, 520) + big(480, 96, 'Kicks out of 5', 30) + big(680, 96, 'How big', 30) + thin(40, 124, 760, 124, INK, 4) + thin(600, 40, 600, 560, INK, 3) + thin(330, 40, 330, 560, INK, 3)
    for k, r in enumerate(ROWS):
        y = 124 + k * 145
        b += big(185, y + 82, r, 32) + ''.join(circ(364 + i * 50, y + 72, 18, '#ffffff') for i in range(5)) + (thin(40, y + 145, 760, y + 145, INK, 3) if k < 2 else '')
    return b
put('setup.e1.6', e1table())
b = sitter(0, 20, away=True) + tap_hand(480, 375) + qm(660, 250, 190)
put('flow.e1', b)

# ---------- Web Watch
put('setup.a1.1', web(190, 260, 160, 12, 6, INK, '#2b7fc4', 3, 1.05, hi=11) + big(190, 480, 'a spoke', 32, RED) + big(190, 522, 'the spiral', 32, '#2b7fc4') + tangle(400, 130, 150, 210, INK, 3) + big(475, 480, 'a tangle:', 30) + big(475, 518, 'no spokes', 30) + panel(600, 110, 180, 270) + big(690, 480, 'your page', 30) + pencil(660, 420, -12, 110))
b = bg('#33406f') + ''.join(rect(x, -10, 20, 620, '#1d2340', 4) for x in (360, 740)) + rect(330, 40, 480, 20, '#1d2340', 4) + rect(330, 520, 480, 20, '#1d2340', 4) + web(560, 290, 160, 12, 6, '#ffffff', '#ffffff', 3, 1.16) + spider(560, 290, .6, 180, '#c98a5a') + bust(150, 360, 84, ORG, look=1, mouth='o', hair='girl') + qm(290, 200, 110, YEL)
put('setup.a1.2', b)

# ---------- newborn's grip
b = panel(60, 90, 680, 420, '#f7dfe6') + palm(330, 330, 1.7) + finger(430, 190, -24, SKIN, ORG, 120).replace('scale(1)', 'scale(1.05)')
put('setup.a2.1', b + big(560, 420, "the baby's", 32) + big(560, 458, 'open hand', 32) + big(600, 270, 'your finger', 32)); put('flow.a2', b + qm(140, 300, 130))
b = rect(60, 60, 680, 490, '#dcebf7', 40) + baby(280, 220, 1.25) + el(560, 190, 130, 90, PAPER) + path('M450,226 L380,240 L474,250', PAPER) + qm(560, 226, 100)
put('setup.a2.2', b)

# ---------- zh
b = bust(200, 250, 80, BLUE, skin=SKIN2, hair='long', mouth='o') + bubble(290, 90, 230, 120, 'mazhai', (275, 260), 44) + bust(620, 300, 74, ORG, hair='girl', look=-1) + tube('M700,450 L735,370 L704,316', 22, SKIN) + rect(682, 282, 30, 54, SKIN, 14)
put('setup.a3.0', b)
def mouth_side():  # the head cut down the middle, facing left
    b = path('M300,20 Q268,90 262,150 Q226,196 196,222 Q192,246 240,250 Q218,270 228,296 L262,306 L262,340 Q224,346 236,374 Q214,420 262,452 Q320,486 400,486 L400,620 L640,620 L640,20Z', SKIN)
    b += path('M252,302 L300,298 Q322,230 420,222 Q530,220 566,300 Q584,360 580,620 L536,620 L528,470 L340,450 Q304,420 296,346 L252,344 L252,302Z', '#7c2f3c')
    b += path('M276,300 L300,300 L296,330 L280,330Z', '#ffffff', 3) + path('M278,344 L298,344 L300,376 L282,376Z', '#ffffff', 3)
    return b + path('M330,440 C312,400 316,352 334,322 C350,294 380,270 408,262 C430,258 434,280 416,290 C392,304 384,332 410,342 C454,338 508,338 532,372 C548,400 546,440 540,480 L372,480 Q342,470 330,440Z', '#ea8f95')
b = g(mouth_side(), -90, 0) + thin(590, 142, 410, 226, INK, 4) + big(680, 130, 'roof of', 30) + big(680, 165, 'the mouth', 30) + thin(140, 96, 310, 244, INK, 4) + big(80, 60, 'a small', 30) + big(80, 95, 'gap', 30) + thin(590, 388, 334, 276, INK, 4) + big(682, 380, 'tongue tip,', 30) + big(682, 415, 'up and back', 30)
put('setup.a3.1', b)
def zhtable(extra=''):
    b = panel(60, 70, 620, 400) + ''.join(big(x, 118, t, 27) for x, t in [(160, 'name'), (310, 'language'), (440, 'easy'), (530, 'a bit'), (625, 'very')]) + big(310, 148, 'as a baby', 25) + big(530, 148, 'hard', 27) + big(625, 148, 'hard', 27)
    b += ''.join(thin(x, 70, x, 470, INK, 3) for x in (240, 385, 490, 575)) + ''.join(thin(60, y, 680, y, INK, 3) for y in (166, 267, 368))
    return b + extra
put('setup.a3.2', zhtable(pencil(560, 540, -14)))
put('setup.a3.3', zhtable(finger(520, 420, 28, SKIN, ORG) + qm(740, 200, 110)))

# ---------- games
b = ''.join(panel(70 + i * 380 + k * 7, 150 - k * 7, 250, 300) for i in range(2) for k in range(3)) + big(205, 520, 'moved at once', 34) + big(590, 520, 'had to wait', 34) + qm(209, 325, 120) + qm(589, 325, 120)
put('setup.g1.2', b)
b = bg('#2c2f5c') + bg('#4a4a7a', 470, 130) + glow(300, 90, 130) + chair(300, 350) + torch(300, 238) + f'<g transform="translate(560 380)">{path("M-90,60 L90,60 L110,20 L-70,20Z", TEAL)}{path("M-70,20 L-50,-10 L130,-10 L110,20Z", "#3aa39a")}</g>' + big(570, 500, 'a cloth', 32, '#ffffff') + qm(560, 250, 150, YEL) + big(300, 540, 'the light on the land', 32, '#ffffff')
put('setup.g2.2', b)

# ---------- Night Light Count
b = ''
for k in range(2):
    x = 30 + k * 290
    b += panel(x, 90, 270, 430) + big(x + 135, 142, f'night {k + 1}', 34) + ''.join(big(x + 18, 212 + i * 82, t, 27, INK, 'start') + thin(x + 18, 236 + i * 82, x + 252, 236 + i * 82, GREY, 2) for i, t in enumerate(['street lights', 'homes', 'shops, signs', 'vehicles']))
b += circ(700, 230, 76, '#ffffff') + big(700, 184, '12', 24) + big(700, 292, '6', 24) + big(755, 239, '3', 24) + big(646, 239, '9', 24) + thin(700, 230, 700, 192, INK, 6) + thin(700, 230, 700 - 36 * math.sin(math.pi / 3), 230 + 36 * math.cos(math.pi / 3), INK, 9) + big(700, 360, '8 at night', 30)
put('setup.p1.1', b)
b = bg(WOOD) + panel(40, 60, 440, 480) + ''.join(rect(530 + k * 14, 70 + k * 84, 220, 130, PAPER, 6) + big(640 + k * 14, 112 + k * 84, f'night {k + 1}', 28) for k in range(3)) + ''.join(g(rect(0, -11, 130, 22, c, 5) + poly([(130, -11), (152, 0), (130, 11)], c), 560, 430 + k * 36) for k, c in enumerate([BLUE, YEL, GREEN, RED])) + big(260, 310, 'your poster', 36, GREY)
put('setup.p1.2', b)

# ---------- Beak Weaving
b = f'<g transform="translate(20 40)">{tube("M250,330 L190,250 L120,210", 30, SKIN)}{tube("M260,350 L180,300 L118,232", 34, SKIN)}{rect(210, 300, 130, 120, SKIN, 40)}{rect(310, 330, 90, 90, ORG, 8)}{rect(20, 205, 120, 24, PAPER, 2, "")}{thin(40, 214, 120, 214, GREY, 2)}{thin(40, 221, 110, 221, GREY, 2)}</g>'
b += path('M470,160 Q510,212 560,214', 'none', 9, GREEN) + el(650, 420, 90, 100, '#f3e3a0') + circ(630, 250, 80, '#f6c744') + path('M552,262 Q560,330 640,330 Q600,290 604,240Z', '#4a3526') + poly([(562, 226), (500, 206), (554, 190)], '#3a3026') + poly([(560, 234), (506, 216), (558, 250)], '#57493a') + dot(604, 232, 8) + big(200, 540, 'your beak', 34) + big(610, 560, "a baya's beak", 34)
put('setup.c1.0', b)
b = rect(-10, 430, 820, 180, WOOD, 0) + path('M110,210 L290,210 L268,440 L132,440Z', STEEL) + el(200, 210, 90, 24, '#8f97a6') + big(200, 510, 'steel tumbler', 32)
b += ''.join(g(rect(0, 0, 190, 20, PAPER, 2) + thin(14, 10, 176, 10, GREY, 2), 350 + k * 6, 400 - k * 14, 1, (-6, 4, -2, 5, 0, -4)[k]) for k in range(6)) + big(450, 510, 'paper strips', 32) + ''.join(circ(640 + (k % 4) * 30, 400 - (k // 4) * 27 + 4, 14, '#c98f4a') for k in range(10)) + big(690, 510, '10 chana', 32)
put('setup.c1.2', b + pencil(390, 250, -6, 200))

# ---------- worksheets
b = panel(15, 70, 375, 500, '#e6f2ea') + panel(410, 70, 375, 500, '#f3ead9') + big(200, 52, 'A', 42) + big(597, 52, 'B', 42)
b += finger(142, 192, 0, L=100) + palm(190, 190, 1, shut=True) + web(200, 440, 108, 12, 5, INK, INK, 2.5) + spider(200, 440, .5, 180)
b += bust(540, 160, 50, PINK, hair='girl', mouth='smile') + poly([(480, 268), (540, 284), (600, 268), (600, 322), (540, 338), (480, 322)], BLUE) + thin(540, 284, 540, 338, INK, 3) + circ(482, 268 + 32, 12, SKIN) + circ(598, 300, 12, SKIN)
b += ''.join(circ(x, 510, 42, 'none') + dot(x, 510, 5) for x in (540, 690)) + path('M540,510 L580,448 L660,448 L690,510 M580,448 L618,510 L660,448 M540,510 H618 M572,434 h24 M660,448 L652,424 L676,420', 'none', 6, RED) + tube('M590,428 L632,464 L618,506', 16, PURP) + tube('M588,424 L616,372', 32, GREEN) + tube('M618,384 L670,418', 13, SKIN2) + head(628, 342, 28, SKIN2, 'boy')
put('ws.ws-core.6', b)
b = body_path() + route([(462, 352), (420, 334), (248, 334), (248, 318)], RED, 7) + route([(226, 318), (226, 372), (300, 378), (368, 378)], '#2b7fc4', 7)
b += thin(482, 372, 590, 420, INK, 3) + num(612, 428, 1) + thin(252, 230, 560, 130, INK, 3) + num(584, 122, 2) + thin(372, 346, 590, 250, INK, 3) + num(612, 242, 3)
put('ws.ws-stretch.6', b)
b = kid(400, 290, 1.7, ORG, 'out', legs=((-40, 12), (30, 16))) + thin(180, 530, 620, 530, INK, 4) + red_arrow(170, 430, 322, 450, INK, 5) + num(144, 426, 1) + red_arrow(660, 150, 548, 240, INK, 5) + num(684, 136, 2)
put('ws.ws-challenge.7', b)

"""Code-drawn diagrams for Science units: population change L5, balanced diet L5, food safety L5, is my food pure L5, junk food L5.
python3 app/build/drawings_py/l45_h109.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, arrow, curve, INK

U1, U2, U3, U4, U5 = ('sci.evolution.population-change.L5', 'sci.food.balanced-diet.L5', 'sci.food.food-safety.L5',
                      'sci.food.is-my-food-pure.L5', 'sci.food.junk-food.L5')
out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, STEEL, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#c9ced8', '#a9794a'
DARK, PALE, WHITE, MILK, TAN = '#5a2e1e', '#ecd9a0', '#ffffff', '#fffdf5', '#e4c48a'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def big(x, y, s, col=INK, px=56): return f'<text class="t" x="{x}" y="{y}" text-anchor="middle" style="font-size:{px}px;fill:{col}">{s}</text>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def axes(x0=100, y0=520, x1=720, y1=100): return thin(x0, y0, x0, y1, INK, 4) + thin(x0, y0, x1, y0, INK, 4)
def sector(cx, cy, r, d0, d1, f):
    (x0, y0), (x1, y1) = pol(cx, cy, r, d0), pol(cx, cy, r, d1)
    return path(f'M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f} Z', f)
def clock(x, y, r, frac):
    a = frac * 360; x1, y1 = pol(x, y, r, a)
    return circ(x, y, r, WHITE) + f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if a>180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + thin(x, y, x1, y1, INK, 4)
def bean(x, y, f, s=1, rot=0): return el(x, y, 15 * s, 10 * s, f, rot) + thin(x - 7 * s, y, x + 7 * s, y, '#00000040', 2)
def tumbler(x, y, w, h, cols, rim=STEEL):
    cn = int((w - 24) // 26); b = path(f'M{x},{y} L{x+w},{y} L{x+w-10},{y+h} L{x+10},{y+h} Z', '#e6edf2')
    for i, c in enumerate(cols):
        r, k = divmod(i, cn); b += bean(x + w / 2 - cn * 13 + 13 + k * 26 + (r % 2) * 5, y + h - 15 - r * 19, c, 0.85)
    return b + f'<path class="o n" d="M{x},{y} L{x+w},{y} L{x+w-10},{y+h} L{x+10},{y+h} Z"/>' + rect(x - 5, y - 8, w + 10, 14, rim, 5)
def wob(x0, y0, x1, seed, drift=0, amp=30, n=18):
    return [(x0 + (x1 - x0) * i / n, y0 + drift * i / n + amp * (math.sin(i * 1.3 + seed) + .5 * math.sin(i * 2.9 + seed * 2)) * min(1, i / 4)) for i in range(n + 1)]
def bowl(cx, cy, w, f=STEEL):
    return path(f'M{cx-w/2},{cy} Q{cx-w/2},{cy+w*.5} {cx},{cy+w*.5} Q{cx+w/2},{cy+w*.5} {cx+w/2},{cy} Z', f) + el(cx, cy, w / 2, w * .09, '#e6edf2')
def glass(x, y, w, h, f=WHITE, level=1):
    ti = 8 * (1 - level)
    return path(f'M{x},{y} L{x+w},{y} L{x+w-8},{y+h} L{x+8},{y+h} Z', '#f1f7fb') + path(f'M{x+ti:.0f},{y+h*(1-level):.0f} L{x+w-ti:.0f},{y+h*(1-level):.0f} L{x+w-8},{y+h} L{x+8},{y+h} Z', f)
def packet(x, y, w, h, f):
    return poly([(x, y + 10), (x + w * .2, y), (x + w * .4, y + 10), (x + w * .6, y), (x + w * .8, y + 10), (x + w, y), (x + w, y + h), (x, y + h)], f)
def window(x, y, w, h, sky='#bfe3f5'): return rect(x, y, w, h, sky, 6) + thin(x + w / 2, y, x + w / 2, y + h, INK, 4) + thin(x, y + h / 2, x + w, y + h / 2, INK, 4)
def spoon(x, y, heap, rot=0):
    return sc(thin(60, 0, 190, 20, INK, 10) + el(0, 0, 70, 30, STEEL) + el(0, -12, 56, 24, heap), x, y, 1, rot)
def tooth(x, y, s=1): return sc(path('M-60,-60 Q-30,-85 0,-65 Q30,-85 60,-60 Q75,-10 50,40 Q40,95 25,95 Q10,40 0,40 Q-10,40 -25,95 Q-40,95 -50,40 Q-75,-10 -60,-60Z', WHITE), x, y, s)
def lemon(x, y, s=1): return sc(el(0, 0, 70, 50, '#ffe34a') + path('M-70,0 L-84,-6 L-72,10Z', '#ffe34a') + path('M70,0 L84,-6 L72,10Z', '#ffe34a'), x, y, s)
def grain(x, y, f='#d9cba6', rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4" fill="{f}" stroke="#8a7a55" stroke-width="1.2" transform="rotate({rot} {x} {y})"/>'
def pickle(col, label):
    return (path('M270,200 L520,200 L520,490 Q400,520 270,490Z', '#e9f0e4') + ''.join(el(350 + 70 * (k % 3), 300 + 50 * (k // 3), 28, 18, col, 20 * k) for k in range(6))
            + path('M270,380 L520,380 L520,490 Q400,520 270,490Z', '#f2c84b66') + rect(262, 180, 266, 28, STEEL, 6) + T(395, 560, label, 's')
            + sc(spoon(0, 0, WHITE, -15), 600, 340, .7) + T(650, 440, 'salt', 's'))
def mold(x, y, r):
    return ''.join(circ(x + r * .85 * math.cos(a), y + r * .85 * math.sin(a), r * .25, '#cfe8e0') for a in [k * math.pi / 6 for k in range(12)]) + circ(x, y, r * .8, '#4f9d97')

# ===================== Population change (beans) =====================
put(U1, 'term.2', ''.join(bean(130 + 77 * i, 250, DARK if i < 4 else PALE, 2) for i in range(8)) + T(400, 420, '4 out of 8', 't') + T(400, 470, 'half are dark', 's'))
put(U1, 'term.4', axes() + dashed([(100, 310), (720, 310)], GREY) + wl(wob(100, 310, 700, 1.2, 0, 50), BLUE, 7) + T(110, 92, 'dark beans', 's', 'start') + T(720, 556, 'years', 's', 'end') + T(150, 296, 'start', 's', 'start'))
put(U1, 'term.5', tumbler(120, 230, 240, 260, [DARK] * 8) + bean(560, 360, PALE, 2.2) + thin(500, 300, 620, 420, RED, 10) + thin(620, 300, 500, 420, RED, 10) + T(560, 470, 'left out', 's'))
put(U1, 'term.6', path('M140,200 Q110,200 110,240 L110,360 Q110,400 140,400 L430,400 L430,330 L580,330 L580,270 L430,270 L430,200Z', '#e6f3ef')
    + ''.join(bean(160 + 33 * (k % 8), 235 + 33 * (k // 8) + (k % 2) * 6, c, 1, k * 25) for k, c in enumerate([DARK, PALE, RED, GREEN, BLUE] * 6) if k < 32) + rect(576, 276, 16, 48, STEEL, 4)
    + arrow(610, 300, 690, 300) + ''.join(bean(630 + 36 * k, 370 + 40 * (k % 2), c, 1.1) for k, c in enumerate([DARK, PALE, DARK, PALE, DARK])) + T(300, 470, 'many kinds inside', 's') + T(660, 480, 'only a few get out', 's'))
put(U1, 'term.10', tumbler(80, 330, 200, 200, [DARK] * 9) + tumbler(520, 330, 200, 200, [PALE] * 5) + curve('M240,300 Q400,100 560,300') + bean(400, 170, DARK, 2) + T(180, 570, 'island A', 's') + T(620, 570, 'island B', 's'))
put(U1, 'expl.0', circ(220, 300, 140, PALE) + path('M220,160 A140,140 0 0 1 220,440 Z', DARK) + T(220, 500, 'half dark, half pale', 's') + tumbler(500, 230, 200, 260, [DARK] * 4 + [PALE] * 4) + T(600, 540, '4 dark + 4 pale', 's'))
put(U1, 'expl.1', axes() + ''.join(wl(wob(100, 310, 700, s, d, 28), c, 6) for s, d, c in ((.5, -170, RED), (2.1, -60, ORG), (3.4, 70, BLUE), (5.2, 170, GREEN))) + circ(100, 310, 12, INK) + T(110, 92, 'dark beans', 's', 'start') + T(720, 556, 'years', 's', 'end') + T(100, 575, 'same start', 's'))
put(U1, 'expl.2', tumbler(90, 380, 130, 150, [DARK, PALE, DARK, PALE, DARK, DARK]) + wl(wob(80, 300, 250, 1.0, -60, 40, 14), RED, 6) + thin(60, 200, 60, 350, INK, 3) + T(155, 580, 'few beans', 's')
    + bowl(560, 380, 360) + ''.join(bean(420 + 26 * (k % 11), 400 + 20 * (k // 11), DARK if (k * 7) % 3 else PALE, .8) for k in range(33)) + wl(wob(400, 280, 720, 2.0, 0, 7, 16), BLUE, 6) + thin(380, 200, 380, 350, INK, 3) + T(560, 592, 'many beans', 's'))
put(U1, 'expl.3', ''.join(tumbler(40 + 185 * i, 250, 150, 200, c) + T(115 + 185 * i, 500, t, 's') for i, (c, t) in enumerate((([DARK] * 6, 'all dark'), ([DARK] * 6, 'all dark'), ([PALE] * 6, 'all pale'), ([DARK, PALE, DARK, DARK, PALE, PALE], 'mixed')))) + T(400, 130, 'four small islands', 't'))
put(U1, 'expl.6', tumbler(60, 330, 200, 200, [DARK] * 8) + tumbler(540, 330, 200, 200, [PALE] * 8) + rect(255, 322, 290, 12, WHITE, 2) + arrow(300, 270, 500, 270) + arrow(500, 200, 300, 200) + bean(400, 160, DARK, 1.4) + bean(400, 305, PALE, 1.4) + T(400, 580, 'paper bridge', 's'))
put(U1, 'setup.e2.0', rect(0, 470, 800, 130, '#c9a06a', 0) + tumbler(90, 260, 220, 210, [DARK] * 9) + tumbler(490, 260, 220, 210, [PALE] * 9) + rect(310, 455, 180, 12, WHITE, 2) + T(200, 200, 'East Island', 't') + T(600, 200, 'West Island', 't') + T(400, 520, 'paper bridge', 's'))
put(U1, 'setup.e1.3', rect(40, 120, 720, 420, '#c9a06a', 14) + ''.join(bean(150 + 150 * i, 230, c, 2) + bean(150 + 150 * i, 400, c, 1.3) for i, c in enumerate([DARK, DARK, DARK, PALE])) + ''.join(arrow(150 + 150 * i, 270, 150 + 150 * i, 355) for i in range(4)) + T(400, 100, 'each bean left gets one young', 't') + T(400, 480, 'same colour as its parent', 's'))
put(U1, 'setup.e2.3', rect(130, 70, 540, 480, '#fffdf5', 12) + ''.join(thin(130, 140 + 56 * r, 670, 140 + 56 * r, INK, 3) for r in range(8)) + thin(310, 80, 310, 545, INK, 3) + thin(490, 80, 490, 545, INK, 3) + T(220, 118, 'East', 's') + T(400, 118, 'West', 's') + T(580, 118, 'Gap', 's')
    + ''.join(T(150, 184 + 56 * r, str(r + 1), 's', 'start') for r in range(7)) + ''.join(T(220, 184 + 56 * r, str(v), 's') for r, v in enumerate((8, 7, 7, 6))))

# ===================== Balanced diet =====================
PLATE = [('cereal', '#f1dcae'), ('pulse', '#e8b94a'), ('veg', '#8cc95c'), ('curd', WHITE), ('fruit', ORG)]
def thali(cx, cy, r):
    return circ(cx, cy, r + 22, STEEL) + ''.join(sector(cx, cy, r, 72 * i, 72 * (i + 1), f) + T(round(pol(cx, cy, r * .62, 72 * i + 36)[0]), round(pol(cx, cy, r * .62, 72 * i + 36)[1]) + 8, t) for i, (t, f) in enumerate(PLATE))
put(U2, 'term.1', thali(400, 300, 220))
put(U2, 'expl.0', thali(300, 300, 210) + glass(600, 200, 110, 200, BLUE, .8) + T(655, 440, 'water', 's'))
put(U2, 'term.0', ''.join(bowl(100 + 150 * i, 300, 130) for i in range(5)) + el(100, 296, 52, 22, WHITE) + el(250, 296, 55, 12, '#e8b94a') + el(400, 296, 55, 12, '#f2c84b') + thin(370, 292, 400, 290, WHITE, 5)
    + circ(550, 280, 32, '#8cc95c') + circ(540, 270, 8, '#bfe38f') + ''.join(dot(675 + 14 * (k % 3), 298 + 4 * (k % 2), 4, WHITE) for k in range(4))
    + ''.join(T(100 + 150 * i, 410, t, 's') for i, t in enumerate(('rice', 'dal', 'oil', 'guava', 'salt'))))
put(U2, 'term.3', el(130, 260, 70, 50, '#ffe34a') + T(130, 420, 'C', 't') + path('M310,220 L390,220 L350,360Z', ORG) + path('M335,220 L325,185 L350,205 L365,180 L368,220Z', GREEN) + T(350, 420, 'A', 't')
    + el(540, 260, 60, 75, WHITE) + circ(540, 270, 26, YEL) + T(540, 420, 'B', 't') + ''.join(thin(690 + 70 * math.cos(a * math.pi / 4), 260 + 70 * math.sin(a * math.pi / 4), 690 + 95 * math.cos(a * math.pi / 4), 260 + 95 * math.sin(a * math.pi / 4), '#f2a516', 6) for a in range(8)) + circ(690, 260, 52, '#ffd84a') + T(690, 420, 'D', 't'))
put(U2, 'term.5', spoon(130, 330, WHITE) + circ(560, 340, 7, WHITE) + dot(552, 346, 3, GREY) + T(220, 450, 'a spoonful of sugar', 's') + T(560, 400, 'a speck', 's'))
put(U2, 'term.8', rect(180, 480, 440, 24, BROWN, 4) + poly([(400, 400), (340, 480), (460, 480)], GREY) + sc(rect(-300, -12, 600, 24, TAN, 4) + el(-230, -10, 70, 12, STEEL) + dot(-240, -24, 6, GREEN) + el(230, -10, 80, 14, STEEL)
    + circ(200, -34, 18, PINK) + circ(235, -34, 18, RED) + circ(265, -34, 18, PINK) + circ(215, -64, 18, RED) + circ(250, -64, 18, PINK) + poly([(180, -22), (205, -50), (215, -22)], YEL) + poly([(270, -22), (290, -52), (300, -22)], YEL), 400, 400, 1, 7)
    + T(150, 330, 'little goodness', 's') + T(640, 300, 'sweets and chips', 's'))
put(U2, 'term.16', bowl(190, 330, 250, WHITE) + el(190, 318, 90, 22, WHITE) + ''.join(el(135 + 24 * (k % 6), 312 + 6 * (k % 3), 9, 4, '#d9cba6', 15 * k) for k in range(12)) + bowl(610, 330, 250, WHITE) + el(610, 318, 90, 22, '#c9964a') + ''.join(el(555 + 24 * (k % 6), 312 + 6 * (k % 3), 9, 4, '#7a4f25', 15 * k) for k in range(12))
    + ''.join(el(345 + 22 * (k % 5), 480 - 12 * (k // 5) + 4 * (k % 2), 18, 8, '#c9964a', 20 * k) for k in range(10)) + T(190, 500, 'polished', 's') + T(610, 500, 'unpolished', 's') + T(400, 540, 'bran', 's'))
put(U2, 'term.19', packet(120, 140, 220, 320, '#9fd0ee') + T(230, 250, 'iodised', 's') + T(230, 290, 'salt', 't') + packet(460, 140, 220, 320, '#f6d56a') + circ(570, 260, 48, WHITE) + T(570, 276, '+F', 't') + T(570, 380, 'oil', 't'))
put(U2, 'term.20', path('M200,200 A200,150 0 0 0 600,200 Z', STEEL) + thin(190, 200, 610, 200, INK, 8) + ''.join(el(260 + 40 * (k % 9) + 8 * (k // 9), 235 + 22 * (k // 9) - 8 * (k % 3), 17, 8, '#a9794a', 25 * k) for k in range(18))
    + ''.join(dot(300 + 40 * k, 360 + 10 * (k % 2), 5, WHITE) for k in range(6)) + path('M270,520 Q400,380 530,520 Z', WHITE) + T(660, 250, 'bran', 's') + T(400, 570, 'fine flour', 's'))
put(U2, 'term.21', packet(60, 160, 140, 200, YEL) + T(130, 275, 'chips', 's') + rect(230, 190, 60, 190, '#6b3a20', 12) + rect(240, 160, 40, 34, '#c33', 4) 
    + el(330, 330, 38, 24, PINK) + poly([(285, 330), (270, 315), (270, 345)], PINK) + poly([(375, 330), (390, 315), (390, 345)], PINK) + thin(430, 100, 430, 520, INK, 4)
    + circ(600, 320, 150, STEEL) + circ(560, 300, 55, '#f6efd8') + circ(650, 290, 45, '#e8b94a') + circ(620, 380, 40, GREEN) + T(180, 460, 'chips, cola, sweet', 's') + T(600, 520, 'dal, rice, veg', 's'))
put(U2, 'term.23', ''.join(thin(580 + 90 * math.cos(a * math.pi / 5), 130 + 90 * math.sin(a * math.pi / 5), 580 + 125 * math.cos(a * math.pi / 5), 130 + 125 * math.sin(a * math.pi / 5), '#f2a516', 6) for a in range(10)) + circ(580, 130, 70, '#ffd84a')
    + ''.join(el(250 + 85 * (k % 4), 380 - 50 * (k // 4) + 15 * (k % 2), 45, 36, ORG if k % 2 else '#f4c542', -20 + 8 * k) for k in range(8)) + path('M120,400 L680,400 L630,540 L170,540Z', BROWN)
    + ''.join(thin(130 + 15 * k, 410 + 6 * (k % 2), 175 + 15 * k, 535, INK, 2) for k in range(0, 32, 3)) + T(120, 580, 'mangoes in summer', 's', 'start'))

# ===================== Food safety =====================
def rods(x, y, n, f='#9bd36b', s=1):
    return ''.join(el(x + 34 * s * (k % 4), y + 22 * s * (k // 4), 15 * s, 8 * s, f, 20 * (k % 3) - 20) for k in range(n))
def carton(x, y, w=150, h=230, f=WHITE, label='milk'):
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], f) + poly([(x, y), (x + w / 2, y - 50), (x + w, y)], '#9fd0ee') + rect(x, y + 70, w, 60, '#4aa3df', 0) + T(x + w / 2, y + 112, label, 't')
put(U3, 'term.1', path('M60,470 Q60,520 120,520 L250,520 Q310,520 310,470Z', STEEL) + path('M70,470 L300,470 Q250,430 180,432 Q110,430 70,470Z', MILK) + thin(300, 490, 400, 430, INK, 10) + circ(190, 436, 16, MILK) + thin(190, 436, 396, 384, INK, 3) + thin(190, 436, 396, 116, INK, 3)
    + circ(530, 250, 190, WHITE) + rods(430, 200, 6) + ''.join(circ(450 + 60 * k, 340 - 20 * (k % 2), 14, PINK) for k in range(4)) + ''.join(circ(470 + 50 * k, 150 + 10 * k, 12, PINK) for k in range(2)) + T(180, 570, 'a drop of milk', 's') + T(530, 530, 'zoomed in', 's'))
put(U3, 'term.2', circ(400, 295, 215, WHITE) + el(400, 190, 70, 30, '#9bd36b') + el(340, 295, 40, 26, '#9bd36b') + el(445, 295, 40, 26, '#9bd36b') + arrow(400, 235, 400, 262) + el(330, 400, 50, 24, '#9bd36b') + el(470, 400, 50, 24, '#9bd36b') + arrow(400, 325, 400, 365) + T(400, 570, 'one cell splits in two', 's'))
put(U3, 'term.4', lemon(400, 300, 3.2) + mold(480, 270, 80) + T(400, 520, 'blue-green mould on a lemon', 's'))
put(U3, 'term.9', rect(380, 90, 52, 380, WHITE, 26) + circ(406, 500, 44, RED) + rect(396, 380, 20, 110, RED, 4) + rect(432, 260, 60, 192, '#f6a28c', 4) + thin(432, 260, 500, 260, INK, 3) + thin(432, 452, 500, 452, INK, 3) + T(520, 268, '60', 't', 'start') + T(520, 460, '5', 't', 'start') + T(630, 340, 'germs', 's') + T(630, 368, 'grow fast', 's') + thin(432, 120, 460, 120, INK, 3) + T(480, 128, '100', 's', 'start')
    + rect(60, 360, 200, 120, STEEL, 12) + rect(40, 385, 24, 36, STEEL, 6) + rect(256, 385, 24, 36, STEEL, 6) + el(160, 362, 100, 20, '#e8b94a') + T(160, 530, 'pot of dal', 's'))
put(U3, 'term.10', ''.join(clock(x, 160, 40, .33) + T(x, 250, '20 min' if i else 'start', 's') for i, x in enumerate((120, 297, 501, 701))) + arrow(170, 340, 240, 340) + arrow(350, 340, 420, 340) + arrow(585, 340, 635, 340)
    + rods(120, 330, 1) + rods(280, 320, 2) + rods(450, 310, 4) + rods(655, 300, 8) + T(400, 520, 'one becomes two, four, eight', 's'))
put(U3, 'term.11', axes() + wl([(100, 470), (330, 466)] + [(330 + i * 25, 466 - 20 * (1.33 ** i - 1)) for i in range(0, 15) if 466 - 20 * (1.33 ** i - 1) > 110], RED, 7) + clock(210, 380, 36, .4) + T(220, 440, 'slow start', 's') + T(560, 220, 'sudden rise', 's') + T(110, 92, 'germs', 's', 'start') + T(720, 556, 'time', 's', 'end'))
put(U3, 'term.12', rect(80, 90, 640, 440, '#e3f2fa', 14) + thin(80, 330, 720, 330, INK, 8) + thin(80, 510, 720, 510, INK, 8) + sc(carton(0, 0, 100, 150), 150, 180, 1) + bowl(400, 245, 170, STEEL) + el(400, 241, 85, 15, '#fffdf5') + ''.join(path(f'M{500+45*k},{330} Q{520+45*k},{275} {545+45*k},{330}Z', ORG) for k in range(4)) + T(200, 365, 'milk', 's') + T(400, 365, 'covered rice', 's') + T(600, 365, 'cut papaya', 's') + T(400, 440, 'cold shelf', 's'))
put(U3, 'term.13', carton(120, 200, 190, 280) + rect(450, 130, 240, 300, WHITE, 8) + rect(450, 130, 240, 60, RED, 8) + T(570, 172, 'use by', 't') + ''.join(rect(470 + 50 * (k % 4), 215 + 50 * (k // 4), 36, 36, '#f3f3f3', 4) for k in range(12)) + f'<circle class="o" cx="520" cy="315" r="28" fill="none" style="stroke:#e8593b"/>' + T(570, 480, 'a date to keep to', 's'))
put(U3, 'term.15', packet(290, 90, 220, 420, '#eaf5fb') + rect(290, 230, 220, 90, '#4aa3df', 0) + T(400, 285, 'pasteurised', 's') + T(400, 400, 'milk', 't') + thin(330, 110, 470, 110, INK, 4))
put(U3, 'term.16', rect(60, 460, 680, 30, BROWN, 6) + carton(300, 230, 160, 230) + T(380, 540, 'not in a fridge', 's') + ''.join(wl([(540 + 40 * k, 440), (525 + 40 * k, 400), (555 + 40 * k, 360), (540 + 40 * k, 320)], RED, 5) for k in range(3)) + T(600, 280, 'warm room', 's'))
put(U3, 'term.17', rect(0, 0, 800, 600, '#d9e9f2', 0) + window(70, 60, 330, 300) + ''.join(thin(100 + 52 * k, 90 + 40 * (k % 3), 92 + 52 * k, 118 + 40 * (k % 3), BLUE, 5) for k in range(6)) + rect(430, 180, 260, 70, STEEL, 12) + rect(430, 250, 260, 70, STEEL, 12) + rect(440, 140, 240, 42, '#e6edf2', 10) + thin(560, 140, 560, 90, INK, 6) + el(560, 90, 40, 10, STEEL, 0) + thin(445, 215, 675, 215, INK, 3) + T(560, 420, 'steel dabba, tight lid', 's') + T(235, 420, 'rain outside', 's'))
put(U3, 'term.18', rect(0, 0, 800, 600, '#cfe8f6', 0) + ''.join(thin(580 + 80 * math.cos(a * math.pi / 5), 130 + 80 * math.sin(a * math.pi / 5), 580 + 115 * math.cos(a * math.pi / 5), 130 + 115 * math.sin(a * math.pi / 5), '#f2a516', 6) for a in range(10)) + circ(580, 130, 62, '#ffd84a')
    + rect(30, 470, 740, 40, BROWN, 6) + path('M250,300 L480,300 L480,470 L250,470Z', '#e9f0f3') + ''.join(el(280 + 45 * (k % 5), 440 - 28 * (k // 5), 20, 13, '#c9964a', 20 * k) for k in range(15)) + el(365, 298, 125, 9, '#e9f0f3') + T(365, 560, 'open jar in the sun', 's'))
put(U3, 'term.20', rect(0, 480, 800, 60, '#4a4f66', 0) + ''.join(path(f'M{250+45*k},480 Q{265+45*k},430 {280+45*k},480Z', ORG) for k in range(5)) + rect(230, 270, 340, 190, STEEL, 20) + el(400, 272, 170, 24, '#e1a32c') + ''.join(circ(300 + 50 * k, 268 + 4 * (k % 2), 10, '#f2c84b') for k in range(5)) + rect(200, 340, 34, 36, STEEL, 6) + rect(566, 340, 34, 36, STEEL, 6)
    + thin(420, 150, 400, 270, INK, 12) + el(430, 140, 30, 20, STEEL) + ''.join(wl([(310 + 70 * k, 240), (300 + 70 * k, 200), (320 + 70 * k, 160)], GREY, 4) for k in range(4)) + T(400, 575, 'sambar, boiling and stirred', 's'))
put(U3, 'term.22', pickle('#a6c84a', 'lime pickle'))
put(U3, 'expl.10', pickle('#a6c84a', 'lime pickle'))
put(U3, 'expl.2', ''.join(path(f'M{70+240*i},150 L{250+240*i},150 L{260+240*i},470 Q{160+240*i},500 {60+240*i},470Z', '#e6f3fa') + poly([(150 + 240 * i, 130), (170 + 240 * i, 130), (180 + 240 * i, 160), (140 + 240 * i, 160)], BLUE) for i in range(3))
    + ''.join(grain(100 + 18 * (k % 5) + (k // 5) * 7, 440 - 14 * (k // 5), rot=20 * k) for k in range(25)) + wl([(100, 430), (130, 400), (180, 420)], '#9bd36b', 5) + rect(300, 330, 140, 100, TAN, 10) + ''.join(circ(325 + 40 * (k % 3), 360 + 30 * (k // 3 % 2) + 10 * (k % 2), 14, '#cfe8e0') for k in range(5))
    + circ(640, 380, 70, '#ffe34a') + ''.join(thin(640, 380, *pol(640, 380, 70, 60 * k), INK, 2) for k in range(6)) + mold(660, 350, 40) + T(155, 540, 'wet rice', 's') + T(375, 540, 'bread', 's') + T(640, 540, 'lemon slice', 's'))
put(U3, 'expl.4', ''.join(bowl(200 + 400 * i, 360, 240, WHITE) + el(200 + 400 * i, 350, 90, 22, WHITE) + ''.join(grain(150 + 25 * (k % 5) + 400 * i, 347 + 5 * (k % 2), rot=20 * k) for k in range(10)) for i in range(2))
    + clock(200, 160, 50, 1 / 12) + T(200, 250, '1 hour', 't') + clock(600, 160, 50, 10 / 12) + T(600, 250, '10 hours', 't') + T(400, 380, '=', 't') + T(400, 530, 'they look the same', 's'))
put(U3, 'expl.5', axes() + ''.join(wl([(100, 470)] + [(100 + 600 * i / 14, 470 - h * ((i / 14) ** p)) for i in range(1, 15)], c, 7) for h, p, c in ((340, 3, RED), (170, 1.2, ORG), (4, 1, BLUE)))
    + T(640, 130, 'warm room', 's', 'end') + T(690, 300, 'cool', 's', 'end') + T(690, 450, 'fridge', 's', 'end') + T(110, 92, 'germs', 's', 'start') + T(720, 556, 'time', 's', 'end'))
put(U3, 'expl.6', rect(110, 130, 250, 330, '#9fd0ee', 22) + el(235, 295, 90, 120, RED) + T(235, 300, 'warm', 't') + rect(430, 380, 300, 80, '#9fd0ee', 10) + T(580, 430, 'cool', 't') + T(235, 520, 'deep pot: middle stays warm', 's') + T(580, 520, 'flat tray: cools fast', 's'))

# ===================== Is my food pure =====================
def can(x, y):
    return rect(x + 20, y - 40, 100, 50, STEEL, 10) + rect(x, y, 140, 220, STEEL, 14) + el(x + 70, y - 38, 50, 10, '#e6edf2') + T(x + 70, y + 125, 'milk', 't')
def milk_glass(labels):
    return glass(300, 160, 200, 300, WHITE) + ''.join(arrow(*a) + T(*t) for a, t in labels)
def dropper(x, y):
    return path(f'M{x-8},{y} L{x+8},{y} L{x+4},{y+110} L{x},{y+130} L{x-4},{y+110}Z', '#e6f3fa') + el(x, y - 24, 22, 30, RED)
def box_mangoes(x, y):
    return ''.join(el(x + 32 + 60 * (k % 4), y + 12 - 18 * (k // 4) + 10 * (k % 2), 32, 26, ORG if k % 2 else '#f4c542') for k in range(8)) + rect(x, y + 20, 270, 100, BROWN, 8) + ''.join(thin(x + 15, y + 40 + 25 * k, x + 255, y + 40 + 25 * k, INK, 2) for k in range(3))
def milk_packet(x, f, a, b):
    return packet(x, 130, 200, 330, f) + T(x + 100, 280, a, 't') + T(x + 100, 322, b, 't')
put(U4, 'term.3', sc(rect(-60, -70, 120, 150, '#e6f3fa', 14) + path('M60,-70 L80,-80 L60,-50Z', '#e6f3fa') + path('M-60,-30 Q-110,-30 -100,30 Q-90,50 -60,40', 'none') + path('M-50,-20 L50,-20 L50,70 L-50,70Z', BLUE, 'style="stroke:none"'), 230, 190, 1, 35)
    + path('M320,165 Q450,150 545,245', 'none', 'style="stroke:#1f2440;stroke-width:22"') + path('M320,165 Q450,150 545,245', 'none', 'style="stroke:#4aa3df;stroke-width:12"') + can(470, 290) + T(220, 330, 'water', 't') + T(540, 580, 'milk can', 's'))
put(U4, 'term.13', poly([(400, 70), (480, 200), (320, 200)], YEL) + big(400, 185, '!', INK, 64) + spoon(190, 380, '#9a9aa4') + T(300, 500, 'grey powder', 's') + T(580, 400, 'do not eat', 's'))
put(U4, 'term.2', spoon(150, 340, WHITE) + T(220, 440, 'sugar', 's') + path('M500,400 Q570,300 640,400Z', '#e6e6ea') + ''.join(dot(520 + 20 * k, 390 + 4 * (k % 2), 4, GREY) for k in range(5)) + T(570, 440, 'chalk dust', 's'))
put(U4, 'term.24', pickle('#e88a2a', 'mango pickle'))
put(U4, 'term.25', milk_glass([((130, 240, 290, 270), (120, 220, 'water', 's')), ((130, 340, 290, 340), (120, 320, 'fat', 's')), ((680, 290, 510, 300), (680, 270, 'protein', 's'))]))
put(U4, 'term.26', milk_glass([((130, 300, 290, 300), (130, 280, 'calcium', 't'))]))
put(U4, 'term.28', milk_packet(90, '#9fd0ee', 'toned', 'milk') + milk_packet(510, '#f6d56a', 'full', 'cream'))
put(U4, 'term.34', el(400, 450, 200, 62, '#e6c98a') + el(410, 450, 56, 20, '#2a2a55') + dropper(410, 220) + path('M410,360 C420,380 424,386 424,392 A14,14 0 0 1 396,392 C396,386 400,380 410,360Z', '#4a3a7a') + T(410, 560, 'iodine on a potato slice', 's'))
put(U4, 'term.41', rect(330, 70, 140, 470, WHITE, 6) + rect(330, 240, 140, 40, '#4aa3df', 0) + rect(330, 320, 140, 40, YEL, 0) + thin(330, 470, 470, 470, GREY, 7) + T(520, 255, 'blue', 's', 'start') + T(520, 335, 'yellow', 's', 'start') + T(220, 478, 'pencil line', 's', 'end'))
put(U4, 'term.42', path('M120,520 Q300,330 480,520Z', WHITE) + dot(260, 470, 7, GREY) + circ(500, 230, 150, '#eaf5fb') + path('M420,330 Q500,200 580,330Z', WHITE, 'style="stroke-width:3"') + circ(500, 300, 22, GREY) + thin(395, 335, 262, 462, INK, 3) + thin(610, 340, 700, 450, INK, 20) + T(300, 570, 'a small grey speck', 's'))
put(U4, 'term.45', el(330, 400, 220, 70, STEEL) + el(330, 385, 195, 48, '#d9922a') + rect(540, 380, 170, 26, STEEL, 12) + thin(250, 150, 250, 340, INK, 10) + el(250, 150, 40, 24, STEEL) + path('M250,340 C256,360 260,372 250,372 C240,372 244,360 250,340Z', '#d9922a') + thin(250, 340, 250, 385, '#d9922a', 8) + T(330, 530, 'thick golden syrup', 's'))
put(U4, 'term.57', path('M250,230 L330,200 L360,230 L440,200 L500,240 L520,500 L230,500Z', '#d8b98a') + path('M330,330 Q400,230 520,300 Q430,300 380,380 Q360,400 330,330Z', '#ffe34a') + wl([(160, 420), (130, 380), (160, 340), (130, 300)], BLUE, 5) + wl([(640, 420), (610, 380), (640, 340), (610, 300)], BLUE, 5) + T(375, 560, 'banana in a paper bag', 's'))
put(U4, 'term.59', box_mangoes(60, 330) + packet(480, 200, 210, 290, '#b9bac4') + ''.join(circ(520 + 30 * (k % 5), 300 + 40 * (k // 5), 10, '#7a7b85') for k in range(10)) + thin(450, 180, 720, 520, RED, 16) + thin(720, 180, 450, 520, RED, 16) + T(195, 520, 'mangoes', 's') + T(585, 570, 'grey stones', 's'))
put(U4, 'term.62', rect(0, 330, 800, 270, '#c9a06a', 0) + ''.join(thin(x, y, x + dx, y + dy, '#7a5a30', 4) for x, y, dx, dy in ((100, 380, 90, 50), (190, 430, -30, 90), (300, 360, 70, 70), (370, 430, 90, 20), (460, 400, 40, 90), (560, 380, -60, 60), (640, 450, 100, 40), (250, 520, 100, 20), (60, 500, 70, -30))) + ''.join(thin(x, 360, x, 290, GREEN, 6) + el(x - 16, 300, 18, 8, GREEN, -30) + el(x + 16, 300, 18, 8, GREEN, 30) for x in (200, 440, 660)) + ''.join(thin(580 + 80 * math.cos(a * math.pi / 5), 90 + 80 * math.sin(a * math.pi / 5), 580 + 105 * math.cos(a * math.pi / 5), 90 + 105 * math.sin(a * math.pi / 5), '#f2a516', 6) for a in range(10)) + circ(580, 90, 52, '#ffd84a'))
put(U4, 'term.64', rect(300, 100, 200, 400, '#f1f7fb', 10) + rect(304, 310, 192, 186, WHITE, 6) + ''.join(thin(300, 140 + 40 * k, 340, 140 + 40 * k, INK, 3) for k in range(9)) + dashed([(280, 230), (520, 230)], RED, 5) + T(540, 236, 'least fat', 's', 'start') + arrow(400, 238, 400, 305) + T(400, 560, 'milk falls below the line', 's'))
put(U4, 'expl.3', T(220, 100, 'cheats you', 't') + T(580, 100, 'poisons you', 't') + thin(400, 70, 400, 540, INK, 4) + glass(150, 200, 140, 230, '#eaf3f8', .6) + T(220, 490, 'watered milk', 's')
    + path('M480,430 Q580,250 680,430Z', YEL) + poly([(580, 140), (630, 215), (530, 215)], RED) + big(580, 205, '!', WHITE, 40) + T(580, 490, 'bright yellow powder', 's'))
put(U4, 'expl.14', glass(120, 150, 180, 330, '#fffdf5', .85) + rect(200, 90, 20, 280, WHITE, 8) + circ(210, 370, 24, WHITE) + ''.join(thin(220, 130 + 30 * k, 240, 130 + 30 * k, INK, 3) for k in range(5)) + arrow(330, 230, 303, 230) + T(335, 215, 'normal', 's', 'start')
    + ''.join(path(f'M{480+100*i},{300+40*(i%2)} L{570+100*i},{300+40*(i%2)} L{580+100*i},{420} L{470+100*i},{420}Z', '#d8b98a') + T(525 + 100 * i, 400, t, 's') for i, t in enumerate(('water', 'sugar', 'starch'))))
def tumbs(x0, y0, n_shaded):
    return ''.join(poly([(x0 + 24 * (k % 10), y0 + 24 * (k // 10)), (x0 + 24 * (k % 10) + 20, y0 + 24 * (k // 10)), (x0 + 24 * (k % 10) + 17, y0 + 24 * (k // 10) + 20), (x0 + 24 * (k % 10) + 3, y0 + 24 * (k // 10) + 20)], RED if k < n_shaded else WHITE) for k in range(100))
put(U4, 'expl.17', T(400, 60, '100 tumblers of milk', 't') + tumbs(80, 120, 68) + T(200, 420, '68 did not meet', 's') + T(200, 448, 'the standard', 's') + tumbs(480, 120, 3) + T(600, 420, 'only a few', 's') + T(600, 448, 'were unsafe', 's'))
put(U4, 'setup.e1.1', ''.join(path(f'M{x},300 L{x+44},300 L{x+38},350 L{x+6},350Z', WHITE) + T(x + 22, 337, 'ABCDEFGHI'[k], 's') for k, x in enumerate((60, 116, 212, 268, 364, 420, 516, 572, 628))) + rect(690, 270, 80, 100, WHITE, 4) + big(730, 335, '?', INK, 44) + T(88, 410, 'sugar', 's') + T(240, 410, 'tea', 's') + T(392, 410, 'turmeric', 's') + T(572, 410, 'milk', 's') + T(730, 410, 'key', 's') + T(400, 170, 'nine cups in four sets', 't'))
put(U4, 'setup.e1.2', glass(70, 200, 160, 220, '#cfe6f5', .8) + path('M82,400 Q150,372 218,400 L216,412 L84,412Z', WHITE) + glass(320, 200, 160, 220, '#cfe6f5', .8) + glass(570, 200, 160, 220, '#cfe6f5', .8) + ''.join(dot(610 + 22 * k, 250, 6, WHITE) for k in range(6)) + sc(spoon(0, 0, WHITE, 15), 560, 110, .6) + T(150, 470, 'layer at the bottom', 's') + T(400, 470, 'clear', 's') + T(650, 470, 'powder floats', 's'))

# ===================== Junk food =====================
def cola(x, y):
    return path(f'M{x-30},{y} L{x+30},{y} L{x+30},{y+60} Q{x+60},{y+100} {x+60},{y+150} L{x+60},{y+330} L{x-60},{y+330} L{x-60},{y+150} Q{x-60},{y+100} {x-30},{y+60}Z', '#6b3a20') + rect(x - 34, y - 24, 68, 28, RED, 5) + rect(x - 60, y + 190, 120, 60, WHITE, 0) + T(x, y + 230, 'cola', 's')
def cubes(x, y, n): return ''.join(rect(x + 40 * (k % 4), y - 38 * (k // 4), 34, 34, WHITE, 4) for k in range(n))
put(U5, 'term.0', cola(200, 140) + cubes(420, 400, 10) + T(570, 470, 'sugar', 't') + T(570, 510, 'and little else', 's') + T(200, 540, 'a bottle of cola', 's'))
put(U5, 'term.6', circ(400, 290, 150, ORG) + circ(400, 290, 120, '#ffb347') + ''.join(thin(400, 290, *pol(400, 290, 120, 45 * k), WHITE, 5) for k in range(8)) + circ(400, 290, 14, WHITE) + path('M420,135 Q470,90 520,120 Q470,140 420,135Z', GREEN) + T(400, 500, 'orange: vitamin C', 't'))
put(U5, 'term.7', bowl(260, 300, 300, '#d9a066') + el(260, 295, 130, 30, '#7a4a2a') + ''.join(dot(180 + 22 * k, 292 + 4 * (k % 2), 4, '#4a2a18') for k in range(8)) + T(260, 500, 'ragi', 't')
    + circ(560, 230, 24, WHITE) + circ(560, 262, 24, WHITE) + circ(670, 360, 24, WHITE) + circ(670, 392, 24, WHITE) + poly([(575, 245), (655, 365), (675, 345), (590, 225)], WHITE) + T(620, 500, 'calcium for hard bones', 's'))
put(U5, 'term.10', rect(70, 280, 200, 140, WHITE, 14) + path('M270,310 Q340,310 330,370 Q320,400 270,400', 'none') + el(170, 285, 100, 20, '#c98a40') + sc(spoon(0, 0, WHITE, -20), 210, 130, .8) + T(170, 470, 'sugar in tea', 's') + T(170, 510, 'free sugar', 't')
    + circ(580, 300, 100, '#8cc95c') + circ(580, 300, 70, PINK) + ''.join(dot(560 + 22 * (k % 3), 285 + 20 * (k // 3), 4, '#fff1c9') for k in range(6)) + T(580, 470, 'sugar inside a guava', 's') + T(580, 510, 'not free sugar', 't'))
put(U5, 'term.17', path('M230,130 Q200,300 230,480 L570,480 Q600,300 570,130 Q510,100 400,120 Q290,100 230,130Z', '#f6d56a') + ''.join(circ(300 + 70 * (k % 4), 260 + 70 * (k // 4), 14, WHITE) + T(300 + 70 * (k % 4), 266 + 70 * (k // 4), 'N', 's') for k in range(8)) + T(400, 560, 'packet puffed with nitrogen gas', 's'))
put(U5, 'term.29', rect(200, 90, 400, 400, WHITE, 12) + T(400, 150, 'ingredients', 't') + ''.join(T(240, 220 + 60 * k, f'{k + 1}  {n}', 't' if k == 0 else 's', 'start') for k, n in enumerate(('sugar', 'refined flour', 'palm oil', 'salt'))) + f'<rect class="o" x="225" y="185" width="190" height="50" rx="8" fill="none" style="stroke:#e8593b"/>' + T(400, 540, 'first on the list = most in the food', 's'))
put(U5, 'term.30', rect(200, 70, 400, 420, WHITE, 6) + T(400, 125, 'nutrition facts', 't') + T(400, 160, 'per 100 g', 's') + ''.join(thin(220, 185 + 55 * k, 580, 185 + 55 * k, INK, 3) for k in range(6)) + ''.join(T(230, 225 + 55 * k, n, 's', 'start') + T(570, 225 + 55 * k, v, 's', 'end') for k, (n, v) in enumerate((('energy', '480 kcal'), ('protein', '6 g'), ('sugar', '34 g'), ('fat', '20 g'), ('sodium', '600 mg')))) + f'<rect class="o" x="215" y="293" width="370" height="46" rx="8" fill="none" style="stroke:#e8593b"/>' + T(400, 550, 'sugar: grams in every 100 g', 's'))
put(U5, 'term.31', packet(260, 120, 280, 330, '#f6d56a') + T(400, 165, 'serving', 's') + T(400, 197, '30 g', 't') + T(400, 330, 'whole packet', 's') + T(400, 362, '90 g', 't') + dashed([(260, 230), (540, 230)], INK, 3) + T(400, 520, 'one packet = 3 servings', 's'))
put(U5, 'term.33', tooth(400, 280, 2) + ''.join(circ(250 + 75 * k, 95 + 20 * (k % 2), 16, '#f6c744') for k in range(6)) + wl([(310, 150), (350, 165), (390, 148), (430, 165), (470, 148), (510, 165)], RED, 6) + T(400, 540, 'acid wears away the enamel', 's'))
put(U5, 'setup.e1.0', rect(30, 430, 740, 40, BROWN, 6) + packet(50, 230, 110, 200, YEL) + packet(190, 230, 110, 200, '#9fd0ee') + cola(380, 100) + rect(500, 330, 110, 100, '#f28c28', 8) + packet(640, 240, 110, 190, PINK)
    + ''.join(rect(60 + 140 * k, 490, 100, 60, WHITE, 3) + T(110 + 140 * k, 530, '? g', 's') for k in range(5)))
put(U5, 'setup.e1.2', rect(30, 430, 740, 40, BROWN, 6) + ''.join(bowl(100 + 150 * k, 400, 120, STEEL) + el(100 + 150 * k, 396, 40 + 6 * h, 8 + 6 * h, WHITE) for k, h in enumerate((2, 3, 1, 5, 4))) + T(400, 100, 'a level teaspoon of sugar each', 't'))
put(U5, 'setup.e1.3', ''.join(bowl(100 + 150 * k, 300, 120, STEEL) + el(100 + 150 * k, 296, 40 + 6 * h, 8 + 6 * h, WHITE) for k, h in enumerate((2, 3, 1, 5, 4))) + ''.join(path(f'M{70+150*k},430 L{130+150*k},430 L{120+150*k},455 L{80+150*k},455Z', STEEL) + ''.join(dot(92 + 150 * k + 8 * j, 426, 3, WHITE) for j in range(3)) for k in range(5)) + T(400, 120, 'sugar heaps above, salt pinches below', 't') + T(400, 520, 'compare with your guesses', 's'))
put(U5, 'setup.e2.0', ''.join(glass(60 + 140 * k, 230, 100, 160, '#f2e08a', .8) + T(110 + 140 * k, 440, 'ABCDE'[k], 't') for k in range(5)) + lemon(250, 120, .7) + circ(520, 110, 40, STEEL) + T(520, 118, 'sugar', 's') + T(400, 540, 'one to five spoons of sugar, secret order', 's'))
put(U5, 'setup.e2.2', rect(40, 90, 330, 400, WHITE, 8) + ''.join(thin(40, 140 + 70 * k, 370, 140 + 70 * k, INK, 3) for k in range(5)) + thin(150, 90, 150, 490, INK, 3) + T(95, 125, 'cup', 's') + T(260, 125, 'score', 's') + ''.join(T(95, 185 + 70 * k, 'ABCDE'[k], 's') for k in range(5)) + axes(440, 490, 760, 120)
    + ''.join(rect(470 + 58 * k, 490 - h * 70, 44, h * 70, ORG, 3) for k, h in enumerate((2, 4, 1, 5, 3))) + ''.join(T(492 + 58 * k, 525, 'ABCDE'[k], 's') for k in range(5)) + T(600, 90, 'total scores', 's'))
put(U5, 'expl.1', el(130, 300, 80, 55, '#d9b56a') + arrow(220, 300, 290, 300) + ''.join(el(380, 285 + 18 * k, 70, 10, '#ecd9a0') for k in range(4)) + arrow(470, 300, 520, 300) + rect(520, 330, 140, 60, STEEL, 10) + el(590, 330, 70, 14, '#d9922a') + ''.join(wl([(560 + 30 * k, 300), (550 + 30 * k, 260), (570 + 30 * k, 220)], GREY, 4) for k in range(3))
    + T(130, 400, 'potato', 's') + T(590, 430, 'hot oil', 's') + T(130, 500, '85 kcal', 't') + T(590, 500, '540 kcal', 't') + T(360, 560, 'water leaves, oil goes in', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

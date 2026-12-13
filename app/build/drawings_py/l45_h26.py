"""Code-drawn diagrams for Science units: reaction speed L4, switches L4, natural selection L4, four forces L4.
python3 app/build/drawings_py/l45_h26.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WOOD, WHITE, DARK, RUST, PALE = '#d9a35f', '#fffdf2', '#4a4a55', '#b5532a', '#efe6d0'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def wt(x, y, s, big=False): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 {26 if big else 21}px sans-serif;fill:#fff;stroke:none">{s}</text>'
def sc(body, x, y, s=1, rot=0): return g(body, x, y, s, rot)
def swatch_(x, y, f, label): return circ(x, y, 14, f) + text(x + 24, y + 8, label, 's', 'start')
def sign(x, y, ch, col='#fff'): return f'<text x="{x}" y="{y+8}" text-anchor="middle" style="font:700 24px sans-serif;fill:{col};stroke:none">{ch}</text>'
def pd(x, y, r, f): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="2.5"/>'
def carrow(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - math.cos(a) * 22, y2 - math.sin(a) * 22
    return thin(x1, y1, hx, hy, col, w) + poly([(x2, y2), (hx - math.sin(a) * 14, hy + math.cos(a) * 14), (hx + math.sin(a) * 14, hy - math.cos(a) * 14)], col)
def burst(x, y, r1=34, r2=16, n=8, f=YEL):
    pts = []
    for k in range(n * 2):
        r = r1 if k % 2 == 0 else r2; a = math.pi * k / n
        pts.append((round(x + r * math.cos(a), 1), round(y + r * math.sin(a), 1)))
    return poly(pts, f)
def glass(cx, top, w=150, h=200, water=SKY, level=.7):
    xl = lambda y: cx - w / 2 + 10 * (y - top) / h
    xr = lambda y: cx + w / 2 - 10 * (y - top) / h
    b = ''
    if water:
        ly = top + h * (1 - level)
        b += f'<polygon fill="{water}" points="{xl(ly):.1f},{ly:.1f} {xr(ly):.1f},{ly:.1f} {xr(top+h):.1f},{top+h} {xl(top+h):.1f},{top+h}"/>'
    return b + f'<polyline class="o n" points="{cx-w/2},{top} {cx-w/2+10},{top+h} {cx+w/2-10},{top+h} {cx+w/2},{top}"/>'
def bub(pts, r=9): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*s}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' for x, y, s in pts)
def cube(x, y, s, ft=YEL, fl=ORG, fr=RED, extra=''):
    c = s * .87; h = s * .5
    return (f'<polygon class="o" points="{x},{y-s} {x+c},{y-s+h} {x},{y-s+2*h} {x-c},{y-s+h}" fill="{ft}"/>'
            f'<polygon class="o" points="{x-c},{y-s+h} {x},{y-s+2*h} {x},{y+2*h} {x-c},{y+h}" fill="{fl}"/>'
            f'<polygon class="o" points="{x+c},{y-s+h} {x},{y-s+2*h} {x},{y+2*h} {x+c},{y+h}" fill="{fr}"/>')
def cut8(cx, cy, s, gap, outer=(YEL, ORG, RED), inner=('#9fd4f0', '#4aa3df', '#2f7fb8')):
    """eight small cubes of a cube of side 2*s, pulled apart by gap; outer faces and new faces coloured differently"""
    items = sorted(((i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)), key=lambda t: t[0] + t[1] + t[2])
    b = ''; c = s * .87; h = s * .5
    for i, j, k in items:
        d = s + gap
        x = cx + (i - j) * d * .87; y = cy + (i + j) * d * .5 - k * d
        top = outer[0] if k else inner[0]; left = outer[1] if j else inner[1]; right = outer[2] if i else inner[2]
        b += cube(x, y, s, top, left, right)
    return b
def jar(cx, top, w=110, h=140, f=SKY, lid=ORG):
    return (f'<rect class="o" x="{cx-w/2}" y="{top}" width="{w}" height="{h}" rx="16" fill="{f}"/>'
            f'<rect class="o" x="{cx-w/2-4}" y="{top-16}" width="{w+8}" height="22" rx="6" fill="{lid}"/>')
def nail(x, y, L=90, rot=0, col=STEEL, rusty=0):
    b = f'<rect class="o" x="-4" y="-{L/2}" width="8" height="{L}" fill="{col}"/><polygon class="o" points="-4,{L/2} 4,{L/2} 0,{L/2+14}" fill="{col}"/><rect class="o" x="-12" y="-{L/2+6}" width="24" height="8" rx="3" fill="{col}"/>'
    if rusty: b += f'<rect x="-4" y="{-L/2+L*(1-rusty)}" width="8" height="{L*rusty}" fill="{RUST}" opacity=".85"/>'
    return sc(b, x, y, 1, rot)
def mover(x, y, dx, col):
    return thin(x - dx, y, x - 8, y, INK, 2.5) + thin(x - dx, y - 7, x - 14, y - 7, INK, 2) + thin(x - dx, y + 7, x - 14, y + 7, INK, 2)

def t17(x, y, s, a='middle'): return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" style="font-size:17px">{s}</text>'
def leader(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 2.5)
U = 'sci.chemistry.reaction-speed.L4'
# ---------------- reaction speed ----------------
body = ''
for cx, lab_, speed in ((135, 'iron nail rusting', 'slow'), (400, 'fizzing glass', 'quick'), (665, 'lit match', 'fast')):
    body += T(cx, 390, lab_, 's') + T(cx, 560, speed, 't')
body += nail(135, 210, 150, 20, STEEL, .45) + glass(400, 150, 120, 150, '#d9f0fa', .7) + bub([(370, 230, 1), (410, 200, 1), (430, 250, 1), (390, 180, .8)])
body += rect(655, 175, 20, 120, WOOD, 4) + path('M665,175 C630,135 665,110 665,85 C700,125 700,150 665,175Z', ORG) + path('M665,170 C650,150 665,140 665,125 C685,145 680,155 665,170Z', YEL)
for cx, d in ((135, 14), (400, 40), (665, 70)):
    body += pd(cx - 30 - d, 450, 15, RED) + pd(cx + 30 + d, 450, 15, BLUE) + carrow(cx - 14 - d, 450, cx - 4, 450, INK, 4) + carrow(cx + 14 + d, 450, cx + 4, 450, INK, 4)
put(U, 'roots.0', title('The same kind of meeting, three speeds') + body)

# term.0 stopwatch + fizz glass
sw = circ(0, 0, 70, '#fffdf2') + rect(-12, -92, 24, 18, STEEL, 4) + thin(0, 0, 0, -48, RED, 5) + thin(0, 0, 32, 14, INK, 5) + dot(0, 0, 7)
for k in range(12):
    a = math.pi * k / 6; sw += thin(round(58 * math.sin(a), 1), round(-58 * math.cos(a), 1), round(66 * math.sin(a), 1), round(-66 * math.cos(a), 1), INK, 3)
put(U, 'term.0', title('Reaction time: count it with a clock') + sc(sw, 210, 300) + glass(560, 180, 160, 230, '#d9f0fa', .75) + bub([(520, 330, 1), (560, 290, 1.2), (600, 340, .9), (545, 250, .8), (590, 240, 1)]) + T(210, 440, 'seconds', 's') + T(560, 480, '5 bubbles in 1 second', 's'))

# term.1 reactants into glass
spoon = path('M0,0 C-30,0 -30,50 0,50 C30,50 30,0 0,0Z', WHITE) + rect(-5, 48, 10, 90, STEEL, 3)
lemon = el(0, 0, 62, 44, YEL, 0) + el(0, 0, 40, 26, '#fff3a8') + ''.join(thin(0, 0, round(40 * math.cos(a), 1), round(26 * math.sin(a), 1), INK, 2) for a in [k * math.pi / 3 for k in range(6)])
put(U, 'term.1', title('Reactants: what goes in') + sc(spoon, 140, 140, 1.1, 60) + T(130, 330, 'baking soda', 's') + sc(lemon, 140, 440, 1) + T(140, 530, 'lemon juice', 's')
    + carrow(230, 170, 400, 270, INK, 6) + carrow(235, 430, 400, 380, INK, 6) + glass(560, 200, 190, 260, '#d9f0fa', .6) + T(560, 520, 'one glass', 's'))

# term.2 products out
put(U, 'term.2', title('Product: what comes out') + glass(330, 270, 200, 260, '#d9f0fa', .6) + bub([(290, 360, 1.2), (350, 340, 1), (390, 380, 1.4), (320, 300, .9), (300, 230, 1.2), (350, 170, 1.4), (320, 110, 1.6)])
    + carrow(430, 230, 580, 150, BLUE, 8) + T(620, 120, 'gas bubbles leave', 's') + T(330, 570, 'a new thing is made', 's'))

# term.3 moving dots with motion lines
body = glass(400, 110, 400, 380, '#e6f4fb', .85)
import random
rnd = random.Random(3)
pts = [(200 + rnd.randint(0, 400), 200 + rnd.randint(0, 250)) for _ in range(14)]
pos = []
for k in range(14):
    for _ in range(50):
        p = (190 + rnd.randint(0, 420), 220 + rnd.randint(0, 240))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 3600 for q in pos): pos.append(p); break
for k, (x, y) in enumerate(pos[:12]):
    ang = rnd.random() * 6.28; dx, dy = math.cos(ang), math.sin(ang)
    body += thin(x - dx * 48, y - dy * 48, x - dx * 18, y - dy * 18, INK, 2.5) + pd(x, y, 14, RED if k % 2 else BLUE)
put(U, 'term.3', title('Particles keep moving') + body + T(400, 555, 'every dot is moving, all the time', 's'))

# term.4 collision
put(U, 'term.4', title('A collision: two particles meet') + pd(250, 300, 40, RED) + pd(550, 300, 40, BLUE) + carrow(120, 300, 195, 300, INK, 7) + carrow(680, 300, 605, 300, INK, 7) + burst(400, 300, 52, 24, 9) + T(400, 440, 'they bump', 't'))

# term.5 thermometer in glass
th = rect(-10, -150, 20, 250, '#fffdf2', 10) + circ(0, 108, 22, RED) + rect(-5, -20, 10, 128, RED, 2)
for k in range(0, 101, 20): th += thin(14, 90 - k * 2.2 - 10, 28, 90 - k * 2.2 - 10, INK, 3) + T(48, 90 - k * 2.2 - 3, str(k), 's', 'start').replace('class="s"', 'class="s" style="font-size:17px"')
put(U, 'term.5', title('Temperature: how hot or cold') + glass(400, 180, 300, 300, '#d9f0fa', .8) + sc(th, 400, 280, 1.15) + T(400, 540, 'scale from 0 to 100', 's'))

# term.6 cube cut in eight
put(U, 'term.6', title('Surface area: more outside to touch') + cube(200, 330, 130) + T(200, 500, 'one cube', 's') + carrow(320, 330, 400, 330, INK, 6) + cut8(580, 330, 60, 18) + T(590, 520, 'cut into 8', 's'))

# term.7 concentration
def dots(xs, col1=RED, col2=BLUE):
    return ''.join(pd(x, y, 11, col1 if k % 2 else col2) for k, (x, y) in enumerate(xs))
many = [(cx, cy) for cx in (95, 140, 185) for cy in (330, 372, 414)]
few = [(655, 340), (730, 390), (680, 420)]
put(U, 'term.7', title('Concentration: how crowded') + glass(140, 220, 180, 250, '#d9f0fa', .85) + dots(many) + glass(690, 220, 180, 250, '#d9f0fa', .85) + dots(few) + T(140, 520, 'many dots: crowded', 's') + T(690, 520, 'few dots: thin', 's'))

# term.8 stir
sw = ''.join(path(f'M{400 + r*0},{360} m-{r},0 a{r},{r * .45} 0 1,1 {2*r},0', 'none', 3) for r in (30, 60, 90))
put(U, 'term.8', title('Stirring brings fresh water') + glass(400, 150, 300, 330, '#e8dcc2', .85) + path('M330,280 C380,320 440,240 480,300 C510,340 450,380 400,350', 'none', 4, '#fff6e0') + path('M300,360 C340,410 460,420 500,370', 'none', 4, '#fff6e0')
    + rect(392, 90, 16, 250, STEEL, 6, 'transform="rotate(14 400 215)"') + carrow(250, 300, 300, 400, INK, 6))

# term.9 catalyst
put(U, 'term.9', title('A catalyst: a helper that is not used up')
    + pd(100, 190, 34, RED) + pd(170, 190, 28, GREEN) + pd(245, 190, 34, BLUE) + T(170, 250, 'helper', 's') + carrow(300, 190, 400, 190, INK, 6)
    + pd(520, 190, 34, RED) + pd(584, 190, 34, BLUE) + pd(680, 190, 28, GREEN) + T(680, 250, 'helper', 's') + T(552, 250, 'joined', 's')
    + T(400, 330, 'the helper is there before and after', 't') + T(400, 390, 'the same helper can do it again', 's') + carrow(680, 440, 160, 470, INK, 4).replace('stroke-width="4"', 'stroke-width="3"') + pd(120, 520, 28, GREEN) + T(250, 540, 'back to work', 's'))

# term.10 enzyme
enz = 'M-120,-20 C-150,-120 -40,-170 40,-140 C130,-110 150,-20 110,60 C70,140 -20,150 -60,100 C-80,75 -50,40 -20,20 C20,0 10,-40 -20,-50 C-60,-60 -90,-20 -120,-20Z'
put(U, 'term.10', title('An enzyme: a folded helper') + path('M458,241 A150,150 0 1 0 458,359 A60,60 0 0 1 458,241Z', '#c3a4e3') + circ(580, 300, 50, YEL) + carrow(520, 300, 485, 300, INK, 5) + T(600, 400, 'small particle', 's') + T(250, 300, 'enzyme', 't') + T(400, 520, 'the particle fits the hollow', 's'))

# term.11 pickle jar
fruit = ''.join(el(cx, cy, 20, 26, '#f4b942', r) for cx, cy, r in ((270, 380, 20), (310, 340, -20), (350, 390, 10), (290, 430, 30), (340, 440, -10), (320, 280, 10)))
put(U, 'term.11', title('Mango pickle keeps for months') + jar(310, 240, 190, 250, '#f2d58a', '#c0392b').replace('rx="16"', 'rx="26"') + fruit
    + path('M520,420 L560,330 L600,420Z', WHITE) + T(560, 460, 'salt', 's') + rect(660, 300, 50, 120, '#d9a82e', 10) + rect(675, 270, 20, 34, '#d9a82e', 4) + T(685, 460, 'oil', 's')
    + path('M520,260 C540,220 600,230 640,200 C650,240 600,280 520,260Z', RED) + T(580, 300, 'chilli', 's'))

# term.12 cups
cups = ''
for cx, t, c in ((170, '10 °C', '#cfe9f7'), (400, '30 °C', '#e2eff2'), (630, '60 °C', '#f6d9c9')):
    cups += glass(cx, 220, 140, 180, c, .75) + T(cx, 450, t, 't') + T(cx, 500, 'same cup, same water', 's').replace('same cup, same water', 'same cup')
put(U, 'term.12', title('Fair test: change one thing') + cups + T(400, 570, 'only the temperature is different', 's'))

# term.13 control plates
def plate(cx, cy, tint, star=False):
    b = el(cx, cy, 80, 36, '#fff') + el(cx, cy, 58, 24, '#f1f1f1')
    for dx in (-26, 0, 26): b += path(f'M{cx+dx-14},{cy+6} C{cx+dx-14},{cy-24} {cx+dx+16},{cy-24} {cx+dx+16},{cy+6} Z', tint)
    return b
plts = ''
for k, (cx, cy, tint, t) in enumerate(((200, 200, '#f3e3a8', 'control'), (600, 200, '#e0b66a', 'lemon'), (200, 410, '#d8a45a', 'salt'), (600, 410, '#c88b42', 'sunny shelf'))):
    plts += plate(cx, cy, tint) + T(cx, cy + 66, t, 's')
plts += burst(110, 150, 24, 11, 5, YEL)
put(U, 'term.13', title('One plate is the control') + plts + T(400, 570, 'the control gets nothing new', 's'))

# term.14 rust
put(U, 'term.14', title('Rust: a slow change') + nail(260, 300, 280, 0, STEEL, .0)
    + nail(540, 300, 280, 0, STEEL, .65) + T(260, 520, 'new nail', 't') + T(540, 520, 'rusty nail', 't'))

# ---- explanations ----
def enzyme(cx, cy, s=1, col='#c3a4e3'):
    return sc(path('M108,-59 A150,150 0 1 0 108,59 A60,60 0 0 1 108,-59Z', col), cx, cy, s)
# expl.0 dissolve
grains = ''.join(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{c}" stroke="{INK}" stroke-width="2.5"/>' for x, y, c in ((110, 458, RED), (135, 462, BLUE), (160, 456, RED), (185, 462, BLUE), (125, 442, BLUE), (150, 441, RED), (175, 443, BLUE)))
mix = ''.join(pd(x, y, 12, c) for x, y, c in ((520, 330, RED), (570, 370, BLUE), (620, 320, RED), (660, 380, BLUE), (545, 410, BLUE), (610, 420, RED)))
put(U, 'expl.0', title('Dissolved: particles can move and meet') + glass(160, 250, 220, 220, None) + grains
    + T(160, 520, 'dry: sitting still', 's') + carrow(280, 340, 400, 340, INK, 6) + glass(600, 250, 260, 220, '#d9f0fa', .8) + mix + bub([(590, 270, 1.2), (630, 235, .8)]) + carrow(530, 300, 570, 340, INK, 3)
    + T(600, 520, 'in water: moving, meeting, a bubble forms', 's'))

# expl.1 speed line
body = thin(70, 330, 730, 330, INK, 6) + poly([(750, 330), (715, 310), (715, 350)], INK)
body += T(70, 450, 'very fast', 's', 'start') + T(730, 450, 'extremely slow', 's', 'end')
body += sc(burst(0, 0, 40, 18, 9, ORG) + circ(0, 0, 14, DARK), 110, 250) + T(110, 190, 'a cracker bang', 's')
body += sc(glass(0, -40, 80, 90, '#d9f0fa', .7) + bub([(-15, 20, .8), (10, 0, 1)]), 300, 270) + T(300, 190, 'kitchen fizz', 's')
body += sc(rect(-45, -40, 90, 80, '#7b8aa0', 6) + ''.join(thin(x, -40, x, 40, INK, 3) for x in (-22, 0, 22)) + ''.join(el(x, y, 10, 7, RUST) for x, y in ((-30, 20), (10, 8), (25, 30), (-5, -25))), 480, 265) + T(480, 190, 'rusting gate', 's')
body += sc(poly([(0, -40), (36, -10), (0, 40), (-36, -10)], '#d6f0fb') + poly([(-36, -10), (36, -10), (0, 0)], '#a9dbee'), 665, 255) + T(670, 170, 'diamond', 's') + T(670, 196, 'to graphite', 's')
for x in (110, 300, 480, 670): body += thin(x, 310, x, 330, INK, 3)
put(U, 'expl.1', title('Fast and slow changes on one line') + body)

# expl.2 graph
body = thin(110, 90, 110, 350, INK, 4) + thin(110, 350, 740, 350, INK, 4) + poly([(110, 78), (100, 98), (120, 98)], INK) + poly([(752, 350), (732, 340), (732, 360)], INK)
body += path('M110,350 C150,170 220,130 330,115 C480,105 560,100 700,98', 'none', 6, RED)
body += T(430, 392, 'seconds', 's') + sc(T(0, 0, 'amount of gas', 's'), 70, 220, 1, -90)
for cx, lv, nb, lab_ in ((200, .8, 5, 'start: fast'), (420, .65, 3, 'middle: slower'), (640, .55, 0, 'end: stopped')):
    pts = [(cx - 25, 480, 1), (cx + 15, 460, 1), (cx - 5, 440, .8), (cx + 25, 430, .8), (cx - 20, 425, .7)][:nb]
    body += glass(cx, 410, 90, 100, '#d9f0fa', lv).replace('top', '') + bub([(x, y + 20, s) for x, y, s in pts], 7)
    body += T(cx, 545, lab_, 's')
put(U, 'expl.2', title('A reaction slows as the reactants are used up') + body)

# expl.3 cold / warm
def dotfield(cx, ys, arrows, col):
    b = ''
    for k, (dx, dy) in enumerate(((-45, 20), (35, -5), (-10, 75), (50, 55), (-50, 100), (10, 120))):
        x, y = cx + dx, ys + dy
        b += pd(x, y, 11, RED if k % 2 else BLUE) + carrow(x + 13, y, x + 13 + arrows, y - arrows * .3, INK, 3)
    return b
put(U, 'expl.3', title('Warm particles move faster and bump more') + glass(210, 150, 270, 300, '#cfe9f7', .85) + dotfield(210, 250, 22, 0) + T(210, 500, 'cold: short arrows', 's') + T(210, 540, 'few bumps', 's')
    + glass(590, 150, 270, 300, '#f9dcc7', .85) + dotfield(590, 250, 55, 0) + burst(560, 330, 20, 10, 7) + burst(640, 290, 18, 8, 7) + burst(600, 400, 18, 8, 7) + T(590, 500, 'warm: long arrows', 's') + T(590, 540, 'more bumps', 's'))

# expl.4 stirring
lump = lambda cx, cy: path(f'M{cx-30},{cy} C{cx-30},{cy-40} {cx+30},{cy-40} {cx+30},{cy} C{cx+30},{cy+30} {cx-30},{cy+30} {cx-30},{cy}Z', WHITE)
body = glass(200, 140, 300, 300, '#e6f4fb', .85) + lump(200, 380) + rect(250, 70, 14, 250, STEEL, 6, 'transform="rotate(16 257 195)"')
body += carrow(120, 300, 160, 360, BLUE, 5) + carrow(290, 300, 250, 360, BLUE, 5) + carrow(110, 410, 150, 395, BLUE, 5) + T(200, 490, 'stirred: fresh water arrives', 's')
body += glass(600, 140, 300, 300, '#e6f4fb', .85) + el(600, 380, 66, 52, '#cfa9e0') .replace('class="o"', 'class="o" style="stroke-dasharray:8 7;stroke-width:3"') + lump(600, 380) + T(600, 490, 'still: used-up water around it', 's')
put(U, 'expl.4', title('Stirring helps a reaction at the surface') + body)

# expl.5 surface
put(U, 'expl.5', title('Cut it up: twice the surface to touch') + cube(200, 330, 140, YEL, ORG, RED) + T(200, 500, 'one cube: 6 faces', 's') + T(200, 535, 'outside only', 's') + carrow(320, 330, 395, 330, INK, 6) + cut8(580, 340, 62, 20, (YEL, ORG, RED), ('#9fd4f0', '#4aa3df', '#2f7fb8'))
    + T(590, 520, '8 cubes: new faces are blue', 's') + T(590, 555, 'surface doubled', 's'))

# expl.6 crowd
import random as _r
rr = _r.Random(8)
def scatter(x0, y0, w, h, n, minD):
    pts = []
    for _ in range(2000):
        if len(pts) >= n: break
        p = (rr.randint(x0, x0 + w), rr.randint(y0, y0 + h))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 >= minD ** 2 for q in pts): pts.append(p)
    return pts
few = scatter(105, 170, 190, 250, 4, 110); many = scatter(505, 170, 190, 250, 16, 50)
b = rect(70, 140, 260, 320, '#f0e8d4', 10) + rect(470, 140, 260, 320, '#f0e8d4', 10)
b += ''.join(pd(x + 15, y + 15, 12, RED if k % 2 else BLUE) for k, (x, y) in enumerate(few)) + ''.join(pd(x + 15, y + 15, 12, RED if k % 2 else BLUE) for k, (x, y) in enumerate(many))
b += burst(640, 300, 16, 7, 6) + burst(560, 230, 16, 7, 6) + burst(600, 390, 16, 7, 6)
put(U, 'expl.6', title('Same box, more particles, more bumps') + b + T(200, 505, 'few, far apart', 's') + T(200, 540, 'few bumps', 's') + T(600, 505, 'many, close together', 's') + T(600, 540, 'more bumps', 's'))

# expl.7 catalyst mountain
mt = path('M30,420 L150,420 C230,200 330,120 400,120 C470,120 570,200 650,420 L770,420 L770,560 L30,560Z', '#a8957a')
tunnel = path('M200,420 C260,330 340,300 400,300 C460,300 540,330 600,420Z', '#4a4036')
body = mt + tunnel + '<path d="M150,420 C230,200 330,120 400,120 C470,120 570,200 650,420" fill="none" stroke="#f6c744" stroke-width="6" stroke-dasharray="2 12" stroke-linecap="round"/>'
body += '<line x1="200" y1="400" x2="600" y2="400" stroke="#fff6e0" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
body += pd(110, 400, 18, GREEN) + pd(690, 400, 18, GREEN) + T(110, 380, 'start', 's') + T(690, 380, 'same end', 's')
body += T(400, 105, 'no catalyst: a high path', 's') + '<text class="s" x="400" y="355" text-anchor="middle" style="fill:#fff6e0;stroke:#4a4036">with catalyst: a low tunnel</text>'
put(U, 'expl.7', title('A catalyst gives an easier way over the hill') + body.replace('y="105"', 'y="95"'))

# expl.8 enzyme heat
food = lambda x, y: poly([(x - 28, y - 22), (x + 28, y - 22), (x + 28, y + 22), (x - 28, y + 22)], YEL)
b = enzyme(110, 230, .5) + circ(185, 230, 25, YEL) + T(130, 340, 'holds the food', 's')
b += carrow(240, 230, 290, 230, INK, 5) + enzyme(380, 230, .5) + circ(480, 200, 15, YEL) + circ(480, 262, 15, YEL) + T(420, 340, 'two small pieces', 's')
b += T(420, 372, 'enzyme is used again', 's')
b += sc(path('M0,60 C-40,0 -10,-20 0,-70 C30,-30 50,10 0,60Z', ORG) + path('M0,40 C-18,10 0,0 0,-25 C16,-5 22,15 0,40Z', YEL), 680, 215) + T(680, 340, 'too hot:', 's') + T(680, 372, 'enzyme falls apart', 's')
b += path('M630,440 C620,410 660,400 670,430 C680,460 650,470 630,440Z', '#c3a4e3') + path('M700,440 C700,415 735,415 735,440 C735,465 700,465 700,440Z', '#c3a4e3') + path('M660,500 C660,480 690,480 700,500 C700,520 665,525 660,500Z', '#c3a4e3')
put(U, 'expl.8', title('An enzyme works on food, then heat breaks it') + b)

# expl.9 four slow-downs
def tile(x, y, label, pic):
    return rect(x, y, 330, 210, '#fffaf0', 14) + pic + T(x + 165, y + 195, label, 's')
fridge = sc(rect(-40, -80, 80, 140, '#dfe6ee', 10) + thin(-40, -15, 40, -15, INK, 3) + rect(25, -60, 6, 30, STEEL, 3) + rect(25, -5, 6, 30, STEEL, 3), 0, 0)
sealed = jar(0, -40, 90, 100, '#f2d58a', '#c0392b')
gate = sc(rect(-60, -60, 120, 110, '#4a8f6a', 6) + ''.join(thin(x, -60, x, 50, INK, 3) for x in (-30, 0, 30)) + thin(-60, 0, 60, 0, INK, 3), 0, 0)
pick = jar(0, -40, 90, 100, '#d6a24a', '#c0392b') + ''.join(el(x, y, 12, 15, '#f4b942', 20) for x, y in ((-18, 20), (8, 0), (15, 30), (-8, 42)))
b = ''
for (x, y, lab_, pic) in ((50, 90, 'cold fridge', fridge), (420, 90, 'sealed jar: no air', sealed), (50, 330, 'paint on the gate', gate), (420, 330, 'salt and oil in pickle', pick)):
    b += tile(x, y, lab_, sc(pic, x + 130, y + 90, .85)) + carrow(x + 230, y + 50, x + 290, y + 110, BLUE, 6) + T(x + 275, y + 55, 'slower', 's').replace('x="%d"' % (x + 275), 'x="%d"' % (x + 255))
put(U, 'expl.9', title('Ways to slow a slow change even more') + b.replace('y="%d"' % 55, 'y="%d"' % 55))

# expl.10 diamond to graphite
ring = circ(0, 0, 60, 'none').replace('fill="none"', 'fill="none" style="stroke-width:16"') + circ(0, 0, 60, 'none').replace('class="o"', 'class="o" style="stroke:#f6c744;stroke-width:9"') + poly([(0, -105), (30, -80), (0, -50), (-30, -80)], '#d6f0fb') + poly([(-30, -80), (30, -80), (0, -72)], '#a9dbee')
pencil = rect(-25, -150, 50, 200, '#f6c744', 4) + poly([(-25, 50), (25, 50), (0, 105)], '#f3c9a8') + poly([(-8, 88), (8, 88), (0, 105)], DARK) + rect(-25, -170, 50, 24, PINK, 4)
put(U, 'expl.10', title('Diamond will turn into pencil lead, very slowly') + sc(ring, 150, 340, 1.2) + sc(pencil, 650, 330, 1.2, 0) + T(150, 520, 'diamond', 't') + T(650, 520, 'graphite', 't')
    + thin(260, 330, 520, 330, INK, 3) + poly([(545, 330), (518, 322), (518, 338)], INK) + T(400, 300, 'longer than a lifetime', 's') + T(400, 370, 'both are only carbon', 's'))

# expl.11 bump vs hard bump
hill = path('M440,520 C500,520 530,330 600,330 C670,330 700,520 770,520', 'none', 5, GREY)
b = T(200, 110, 'gentle bump', 's') + pd(120, 220, 34, RED) + pd(280, 220, 34, BLUE) + carrow(150, 220, 190, 220, INK, 4) + carrow(250, 220, 210, 220, INK, 4)
b += carrow(120, 270, 70, 330, INK, 5) + carrow(280, 270, 330, 330, INK, 5) + T(200, 390, 'bounce apart: no change', 's')
b += T(580, 110, 'hard bump', 's') + pd(520, 190, 34, RED) + pd(670, 190, 34, BLUE) + carrow(440, 190, 480, 190, INK, 7) + carrow(750, 190, 710, 190, INK, 7)
b += burst(595, 190, 46, 20, 9) + T(595, 280, 'new shapes made', 's')
b += poly([(560, 320), (600, 300), (640, 320), (600, 345)], GREEN).replace('', '') if False else ''
b += hill + pd(470, 505, 14, RED) + pd(730, 505, 14, BLUE) + T(600, 560, 'it must get over the hill', 's')
put(U, 'expl.11', title('Only a hard enough bump changes things') + b)

# story.2 five jars
b = rect(40, 380, 720, 26, WOOD, 4) + rect(44, 406, 14, 90, BROWN, 3) + rect(742, 406, 14, 90, BROWN, 3)
for i, (cx, wat, lab_) in enumerate(((120, None, 'dry air'), (280, '#cfe9f7', 'water'), (440, '#d3e6ef', 'salt water'), (600, '#f3d27a', 'oil'), (730, '#f4e2a8', 'vinegar'))):
    cx = 110 + i * 145
    wl = {0: None, 1: '#cfe9f7', 2: '#d3e6ef', 3: '#f3d27a', 4: '#f2e6b8'}[i]
    b += jar(cx, 250, 110, 130, '#f2fafd', '#c0392b')
    if wl: b += f'<rect x="{cx-52}" y="300" width="104" height="78" rx="12" fill="{wl}" opacity=".85"/>'
    b += nail(cx, 325, 100, 0, STEEL, 0)
    if i == 2: b += ''.join(dot(cx - 38 + k * 24, 355, 3) for k in range(4))
    b += T(cx, 440, lab_, 's')
put(U, 'story.2', title('Five jars, five nails: which one rusts?') + b + T(400, 560, 'a fair test: only what surrounds the nail changes', 's'))

# story.3 iron pillar cross section
b = rect(330, 130, 140, 340, '#8f93a0', 6) + rect(330, 130, 12, 340, DARK, 2) + rect(458, 130, 12, 340, DARK, 2) + rect(330, 130, 140, 12, DARK, 2)
b += ''.join(thin(380 + k * 20, 200 + (k % 2) * 90, 400 + k * 20, 230 + (k % 2) * 90, '#a9adb8', 3) for k in range(3))
b += T(400, 300, 'iron', 't')
b += carrow(130, 230, 290, 230, BLUE, 7) + T(130, 205, 'air', 's') + sc(T(0, 0, 'X', 't').replace('class="t"', 'class="t" style="fill:#e8593b"'), 308, 240) 
b += carrow(130, 360, 290, 360, SKY, 7) + T(130, 335, 'water', 's') + sc(T(0, 0, 'X', 't').replace('class="t"', 'class="t" style="fill:#e8593b"'), 308, 370)
b += carrow(670, 230, 520, 230, BLUE, 7) + sc(T(0, 0, 'X', 't').replace('class="t"', 'class="t" style="fill:#e8593b"'), 495, 240) + T(670, 205, 'air', 's') + carrow(670, 360, 520, 360, SKY, 7) + sc(T(0, 0, 'X', 't').replace('class="t"', 'class="t" style="fill:#e8593b"'), 495, 370) + T(670, 335, 'water', 's')
b += T(400, 98, 'thin dark skin on the outside', 's') + thin(335, 110, 335, 128, INK, 3) + thin(465, 110, 465, 128, INK, 3)
put(U, 'story.3', title('A thin skin keeps the pillar from rusting') + b + T(400, 540, 'cross-section of the iron pillar', 's'))

# ================= switches L4 =================
S = 'sci.electricity.switches.L4'
METAL, COPPER, FOIL = '#b8bfcb', '#d98a4a', '#dfe3ea'
def wire(pts, col=INK, w=6): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def cellb(x, y, s=1, rot=0, vert=False):
    b = rect(-50, -22, 100, 44, '#4aa3df', 8) + rect(50, -10, 12, 20, METAL, 3) + rect(-50, -22, 28, 44, DARK, 6) + T(-8, 9, '+', 't').replace('x="-8"', 'x="22"') 
    return sc(b, x, y, s, rot)
def bulb(x, y, lit=False, s=1):
    b = ''
    if lit: b += ''.join(thin(round(52 * math.cos(a), 1), round(-12 + 52 * math.sin(a), 1), round(72 * math.cos(a), 1), round(-12 + 72 * math.sin(a), 1), '#e0a800', 5) for a in [k * math.pi / 5 + math.pi for k in range(6)])
    b += rect(-16, 20, 32, 30, METAL, 4) + circ(0, -12, 36, '#ffe45e' if lit else '#e8f1f4') + path('M-12,30 L-12,6 Q-6,-14 0,6 Q6,-14 12,6 L12,30', 'none', 3)
    return sc(b, x, y, s)
def swt(x, y, closed=True, s=1):
    b = circ(-45, 0, 9, METAL) + circ(45, 0, 9, METAL) + (thin(-45, 0, 45, 0, INK, 8) if closed else thin(-45, 0, 30, -42, INK, 8))
    return sc(b, x, y, s)
def loop_pts(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
def chev(x, y, a, col=RED, s=1): return sc(poly([(-10, -9), (10, 0), (-10, 9)], col), x, y, s, a)
def ring_arrows(x0, y0, x1, y1, col=RED):
    return chev((x0 + x1) // 2 + 90, y0, 0, col) + chev(x1, (y0 + y1) // 2 + 20, 90, col) + chev((x0 + x1) // 2 - 90, y1, 180, col) + chev(x0, (y0 + y1) // 2 - 20, -90, col)

# term.0 torch button
body = rect(200, 240, 330, 110, '#e8c14a', 20) + rect(530, 225, 70, 140, '#c9ced8', 14) + path('M530,245 L600,225 L600,365 L530,345Z', '#fff6a0') + rect(270, 222, 60, 20, RED, 8) + carrow(300, 150, 300, 218, INK, 6) + T(300, 130, 'press', 's')
body += circ(620, 470, 0, 'none') + circ(250, 440, 0, 'none') + circ(520, 480, 80, '#fffdf2') + rect(465, 450, 24, 12, METAL, 3) + rect(465, 480, 24, 12, METAL, 3) + rect(551, 450, 24, 12, METAL, 3) + rect(551, 480, 24, 12, METAL, 3)
body = rect(200, 240, 330, 110, '#e8c14a', 20) + rect(530, 225, 70, 140, '#c9ced8', 14) + path('M530,245 L600,225 L600,365 L530,345Z', '#fff6a0') + rect(270, 222, 60, 20, RED, 8) + carrow(300, 150, 300, 214, INK, 6) + T(300, 130, 'press', 's')
body += circ(300, 470, 70, '#fffdf2') + rect(246, 438, 50, 14, METAL, 3) + rect(304, 438, 50, 14, METAL, 3) + T(300, 505, '', 's') + thin(300, 340, 300, 400, INK, 2.5) + T(300, 575, 'inside: two contacts touch', 's')
put(S, 'term.0', title('A switch: press to join the contacts') + body)

# term.1 closed ring
x0, y0, x1, y1 = 180, 190, 620, 420
put(S, 'term.1', title('A circuit is a closed ring') + wire(loop_pts(x0, y0, x1, y1), INK, 6) + ring_arrows(x0, y0, x1, y1) + bulb(400, y0 + 5, True, .9) + cellb(400, y1, 1) + T(400, 520, 'cell, bulb and wires: no gap', 's') + T(400, 100, '', 's'))

# term.2 arrows along wire
b = wire([(130, 300), (270, 300)]) + wire([(520, 300), (680, 300)]) + cellb(130, 300, .0) + bulb(600, 270, True, .9)
b = wire([(200, 300), (640, 300)]) + cellb(150, 300, 1) + bulb(600, 285, True, .85)
for x in (250, 330, 410, 490): b += chev(x, 300, 0, RED, 1.2)
put(S, 'term.2', title('Current moves along the wire') + b + T(400, 400, 'from the cell, through the bulb', 's'))

# term.3 / term.4 contacts
def contacts(x, y, closed):
    gap = 0 if closed else 70
    return wire([(80, y), (x - 40 - gap // 2, y)], INK, 8) + wire([(x + 40 + gap // 2, y), (720, y)], INK, 8) + poly([(x - 120 - gap // 2 + 70, y - 28), (x - 40 - gap // 2, y - 28), (x - 40 - gap // 2 + 20, y), (x - 40 - gap // 2, y + 28), (x - 120 - gap // 2 + 70, y + 28)], METAL).replace('', '')
def tip(x, y, d): return poly([(x - d * 90, y - 30), (x, y - 30), (x + d * 24, y), (x, y + 30), (x - d * 90, y + 30)], METAL)
put(S, 'term.3', title('Open: a gap between the contacts') + wire([(60, 300), (200, 300)], INK, 8) + wire([(600, 300), (740, 300)], INK, 8) + tip(300, 300, 1) + tip(500, 300, -1) + '<line x1="300" y1="380" x2="500" y2="380" stroke="#1f2440" stroke-width="4"/>' + T(400, 430, 'gap: no path for current', 's'))
put(S, 'term.4', title('Closed: the contacts touch') + wire([(60, 400), (200, 400)], INK, 8) + tip(290, 400, 1) + tip(336, 400, -1) + wire([(426, 400), (560, 400), (560, 360)], INK, 8) + bulb(560, 330, True, 1) + T(313, 470, 'touching: a path', 's'))

# term.5 card with pins and clip
clip = path('M-60,-8 L40,-8 Q60,-8 60,6 Q60,20 40,20 L-30,20 Q-44,20 -44,8 Q-44,-4 -30,-4 L10,-4', 'none', 5, STEEL)
b = rect(120, 160, 560, 300, '#e6d3a8', 12) + circ(260, 310, 26, METAL) + circ(260, 310, 7, DARK) + circ(560, 310, 26, METAL) + circ(560, 310, 7, DARK) + sc(clip, 330, 310, 1.5) + wire([(120, 310), (240, 310)], INK, 6).replace('', '') 
b += T(260, 395, 'pin', 's') + T(560, 395, 'pin', 's') + T(420, 250, 'paper clip', 's') + thin(420, 258, 400, 292, INK, 2.5)
put(S, 'term.5', title('A card switch: two pins and a clip') + b + T(400, 530, 'the clip touches one pin only: open', 's'))

# term.6 conductors
clip2 = path('M-50,-14 L40,-14 Q60,-14 60,4 Q60,22 40,22 L-30,22 Q-46,22 -46,8 Q-46,-6 -30,-6 L10,-6', 'none', 6, STEEL)
put(S, 'term.6', title('Metals let current through') + sc(clip2, 180, 250, 1.6) + rect(110, 380, 160, 36, FOIL, 4) + T(190, 320, 'paper clip', 's') + T(190, 470, 'foil strip', 's') + bulb(560, 290, True, 1.5) + T(560, 500, 'lit bulb', 's'))

# term.7 card insulator
b = rect(150, 330, 500, 30, '#e6d3a8', 4) + circ(300, 305, 22, METAL) + circ(500, 305, 22, METAL) + wire([(300, 283), (300, 200), (150, 200)], INK, 6) + wire([(500, 283), (500, 200), (650, 200)], INK, 6) + carrow(220, 236, 275, 236, RED, 6).replace('', '') + carrow(520, 236, 560, 236, RED, 4).replace('', '')
b = rect(150, 360, 500, 30, '#e6d3a8', 4) + circ(300, 335, 22, METAL) + circ(500, 335, 22, METAL) + wire([(300, 313), (300, 220), (140, 220)], INK, 6) + carrow(190, 220, 250, 220, RED, 6) + wire([(500, 313), (500, 220), (660, 220)], INK, 6) + T(400, 430, 'card: stops the current', 's') + sc(T(0, 0, 'X', 't').replace('class="t"', 'class="t" style="fill:#e8593b;font-size:38px"'), 400, 395)
put(S, 'term.7', title('An insulator blocks the way') + b + T(400, 500, 'current arrows stop at the card', 's'))

# term.8 / term.9
put(S, 'term.8', title('Two cells end to end add up') + cellb(330, 300, 1.2) + cellb(464, 300, 1.2) + T(400, 400, '3 volts', 't') + T(400, 440, '1.5 + 1.5', 's') + T(400, 500, 'the + of one touches the – of the next', 's').replace('the + of one touches the – of the next', 'joined end to end'))
put(S, 'term.9', title('One AA cell') + cellb(400, 300, 2) + T(400, 440, '1.5 volts', 't'))

# term.10 spark on parting
b = tip(330, 300, 1) + tip(470, 300, -1) + burst(400, 300, 34, 14, 9, '#fff3a8') + carrow(300, 380, 270, 380, INK, 4) + carrow(500, 380, 530, 380, INK, 4)
put(S, 'term.10', title('A flash as the contacts part') + wire([(60, 300), (240, 300)], INK, 8) + wire([(560, 300), (740, 300)], INK, 8) + b + T(400, 450, 'a tiny spark jumps the gap', 's'))
# term.11 arc
rods = poly([(120, 270), (300, 270), (320, 300), (300, 330), (120, 330)], METAL) + poly([(680, 270), (500, 270), (480, 300), (500, 330), (680, 330)], METAL)
arc = '<path d="M320,300 C350,230 380,360 400,290 C420,230 450,350 480,300" fill="none" stroke="#fff3a8" stroke-width="22" opacity=".8" stroke-linecap="round"/><path d="M320,300 C350,230 380,360 400,290 C420,230 450,350 480,300" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
put(S, 'term.11', wt(400, 52, 'An arc: a glowing curve of light', True) + rods + arc + wt(400, 440, 'bridging a gap between two rods'), '#2a2f55')
# term.12 spoons
sp = lambda col, shine: path('M0,-120 C-36,-120 -40,-50 0,-40 C40,-50 36,-120 0,-120Z', col) + rect(-6, -42, 12, 160, col, 5) + (path('M-18,-100 C-22,-80 -20,-70 -12,-62', 'none', 6, '#fff') if shine else '')
put(S, 'term.12', title('Dull and shiny metal') + sc(sp('#8d8f94', 0), 250, 330, 1.6) + sc(sp('#e9edf3', 1), 550, 330, 1.6) + T(250, 540, 'dull', 't') + T(550, 540, 'shiny', 't'))
# term.13 rough surfaces
top = 'M60,160 L120,230 L170,170 L240,235 L300,165 L370,238 L420,172 L500,236 L560,168 L640,232 L700,164 L740,200 L740,70 L60,70Z'
bot = 'M60,330 L110,262 L170,330 L240,258 L300,328 L370,260 L420,326 L500,262 L560,328 L640,262 L700,330 L740,300 L740,430 L60,430Z'
tp = [(240, 235), (370, 238), (500, 236), (640, 232)]
tp = [(240, 245), (500, 249)]
b = path(top, '#b8bfcb') + path(bot, '#9aa2b0') + ''.join(circ(x, 248, 10, RED) for x in (240, 500, 640)) + T(400, 500, 'touching at only a few tiny points', 's') + T(400, 120, 'drawn very large', 's')
put(S, 'term.13', title('Rough surfaces meet at a few points') + sc(b.replace('M60,160 L120,230 L170,170 L240,235 L300,165 L370,238 L420,172 L500,236 L560,168 L640,232 L700,164 L740,200', 'M60,150 L120,222 L170,164 L240,246 L300,160 L370,226 L420,166 L500,250 L560,162 L640,244 L700,158 L740,190').replace('M60,330 L110,262 L170,330 L240,258 L300,328 L370,260 L420,326 L500,262 L560,328 L640,262 L700,330 L740,300', 'M60,340 L110,280 L170,340 L240,250 L300,336 L370,282 L420,338 L500,254 L560,340 L640,250 L700,340 L740,310'), 0, 40))

# term.14 peg
arm = path('M-150,-16 L120,-30 L120,30 L-150,16Z', WOOD)
b = sc(arm, 0, -12, 1, -5) + sc(arm, 0, 22, 1, 5) + circ(-70, 6, 24, STEEL) + circ(-70, 6, 9, DARK)
b = path('M-170,-52 L130,-14 L130,20 L-170,-14Z', WOOD) + path('M-170,52 L130,14 L130,-20 L-170,14Z', WOOD).replace('', '')
peg = path('M-170,-60 L120,-12 L120,0 L-30,0 L-30,20 L-170,-14Z', WOOD) + path('M-170,60 L120,12 L120,0 L-30,0 L-30,-20 L-170,14Z', WOOD) + circ(-30, 0, 22, STEEL) + path('M-60,-34 q15,-14 30,0 q15,14 30,0', 'none', 4, DARK).replace('', '')
spring = path('M-90,-30 c-14,10 14,18 0,28 c-14,10 14,18 0,28', 'none', 5, '#c9ced8')
put(S, 'term.14', title('A peg: a spring closes the jaws') + sc(peg, 400, 300, 1.7) + T(280, 130, 'spring', 's') + thin(300, 142, 345, 280, INK, 2.5) + T(400, 520, 'wooden clothes peg', 's'))

# tank + float helpers
def tank(x, y, w, h, lvl, wc='#cfe9f7'):
    return f'<rect x="{x}" y="{y+h*(1-lvl)}" width="{w}" height="{h*lvl}" fill="{wc}"/><rect class="o n" x="{x}" y="{y}" width="{w}" height="{h}"/>'
fl = lambda x, y: el(x, y, 40, 17, ORG)
b = tank(230, 130, 340, 360, .55) + fl(400, 290) + carrow(520, 340, 520, 215, BLUE, 6) + '<line x1="230" y1="290" x2="570" y2="290" stroke="#4aa3df" stroke-width="3" stroke-dasharray="8 6"/>' + T(400, 530, 'water level rises, the float rises', 's')
put(S, 'term.15', title('A float rides the water level') + b.replace('y="130"', 'y="130"'))

# term.16 tilt box
b = path('M120,200 L680,200 L680,420 L120,420Z', '#e8dfc7') + '' + circ(520, 380, 36, FOIL) + rect(580, 380, 90, 12, METAL, 3) + rect(580, 410, 90, 12, METAL, 3).replace('y="410"', 'y="352"') + carrow(430, 300, 470, 345, INK, 4) + T(320, 330, 'foil ball rolls', 's') + T(400, 150, 'tilt: ball rolls onto the strips', 's') + T(400, 500, 'ball touches both strips: contact made', 's')
b = rect(120, 200, 560, 230, '#e8dfc7', 14) + wire([(680, 340), (740, 340)], INK, 6) + wire([(680, 400), (740, 400)], INK, 6) + rect(600, 330, 74, 14, METAL, 3) + rect(600, 394, 74, 14, METAL, 3) + circ(590, 365, 36, FOIL) + carrow(400, 300, 520, 350, INK, 5) + T(350, 275, 'foil ball rolls', 's') + T(400, 490, 'it touches both strips: contact made', 's')
put(S, 'term.16', title('A tilt switch') + b)

# term.17 reed
b = rect(200, 230, 400, 90, '#eef6fa', 44) + rect(190, 262, 140, 12, METAL, 3) + rect(470, 276, 140, 12, METAL, 3) + wire([(120, 268), (200, 268)], INK, 5) + wire([(600, 282), (690, 282)], INK, 5) + rect(300, 380, 90, 50, RED, 6) + rect(390, 380, 90, 50, BLUE, 6) + T(345, 415, 'N', 't') + T(435, 415, 'S', 't') + carrow(400, 370, 400, 330, INK, 5) + T(400, 190, 'glass tube', 's') + T(400, 500, 'a magnet nearby pulls the strips together', 's')
put(S, 'term.17', title('A reed switch') + b)

# term.18 float arm
b = tank(190, 150, 320, 330, .5) + path('M290,320 L440,300', 'none', 6, INK) + fl(300, 318) + circ(440, 300, 8, METAL) + wire([(440, 300), (440, 190), (600, 190), (600, 130)], INK, 5) + rect(570, 90, 70, 44, STEEL, 6) + T(605, 66, 'pump', 's') + wire([(640, 112), (730, 112)], INK, 5) + T(400, 530, 'float rises on its arm and switches the pump', 's')
put(S, 'term.18', title('Float and pump') + b)

# term.19 bimetal
b = rect(220, 400, 360, 14, '#c9ced8', 3) + path('M220,300 C340,300 420,270 560,200 L566,228 C430,298 340,330 220,330Z', '#d98a4a') + path('M220,300 C340,300 420,270 560,200 L554,176 C420,248 340,270 220,270Z', '#9aa2b0') + rect(500, 110, 70, 20, METAL, 3) + rect(520, 130, 30, 30, METAL, 3) + path('M390,470 C360,430 400,430 390,390 C430,430 430,450 390,470Z', ORG) + carrow(600, 260, 640, 180, RED, 5) + T(640, 330, 'bends away', 's') + T(540, 100, 'contact', 's') + T(240, 245, 'two metals', 's', 'start') + T(400, 545, 'heat: one metal grows more than the other', 's')
put(S, 'term.19', title('A bimetal strip bends when hot') + b)

# term.20 doorbell
b = rect(220, 150, 360, 320, '#e8dfc7', 14) + rect(340, 110, 120, 50, RED, 14) + rect(385, 160, 30, 90, METAL, 3) + path('M345,260 q-20,12 0,24 q20,12 0,24', 'none', 4, DARK).replace('M345', 'M400') + rect(300, 395, 80, 14, METAL, 3) + rect(420, 395, 80, 14, METAL, 3) + T(340, 440, 'contact', 's') + T(460, 440, 'contact', 's') + T(400, 370, 'gap', 's') + T(400, 540, 'at rest: gap, no current, no ring', 's')
put(S, 'term.20', title('A doorbell button at rest') + b)

# term.21 fridge door button
b = rect(250, 150, 380, 330, '#f2f7fb', 10) + rect(160, 150, 80, 330, '#c9ced8', 6) + rect(236, 290, 36, 60, RED, 6) + T(200, 130, 'door', 's') + T(440, 320, 'fridge frame', 's') + T(400, 540, 'door shut: it presses the small button in the frame', 's')
put(S, 'term.21', title('The fridge door is a switch') + b)

# ---- circuit sketches ----
def series2(ox, oy, k, labels=False):
    b = wire([(0, 0), (240, 0), (240, 140), (0, 140), (0, 0)], INK, 6)
    return sc(b + swt(60, 0, True, .8) + swt(170, 0, True, .8) + cellb(120, 140, .7) + bulb(240, 70, True, .55), ox, oy, k)
def par2(ox, oy, k):
    b = wire([(0, 70), (60, 70), (60, 0), (190, 0), (190, 70)], INK, 6) + wire([(60, 70), (60, 140), (190, 140), (190, 70)], INK, 6) + wire([(190, 70), (260, 70), (260, 210), (0, 210), (0, 70)], INK, 6)
    return sc(b + swt(125, 0, True, .6) + swt(125, 140, False, .6) + cellb(120, 210, .6) + bulb(260, 150, True, .5), ox, oy, k)
def not1(ox, oy, k):
    b = wire([(0, 0), (240, 0), (240, 140), (0, 140), (0, 0)], INK, 6) + carrow(95, -70, 95, -22, INK, 5) + swt(95, 0, True, .9) + cellb(120, 140, .7) + bulb(240, 70, True, .55)
    return sc(b, ox, oy, k)
put(S, 'term.22', title('Two switches in one loop') + sc(wire(loop_pts(0, 0, 440, 230), INK, 6) + swt(130, 0, False, .9) + swt(310, 0, True, .9) + cellb(220, 230, 1) + bulb(440, 115, False, .9), 180, 190) + T(400, 520, 'one path: both must be closed', 's'))
put(S, 'term.23', title('Two switches on two branches') + sc(wire([(0, 70), (60, 70), (60, 0), (300, 0), (300, 70)], INK, 6) + wire([(60, 70), (60, 150), (300, 150), (300, 70)], INK, 6) + wire([(300, 70), (400, 70), (400, 270), (0, 270), (0, 70)], INK, 6) + swt(180, 0, False, 1) + swt(180, 150, True, 1) + cellb(200, 270, 1) + bulb(400, 190, True, .8), 150, 130) + T(400, 520, 'two paths meet again before the bulb', 's'))
# term.24 two-way card
b = rect(110, 130, 580, 340, '#e6d3a8', 14) + circ(250, 300, 24, METAL) + circ(520, 200, 24, METAL) + circ(520, 400, 24, METAL) + '<path d="M250,300 L520,200" stroke="#9aa2b0" stroke-width="12" stroke-linecap="round"/><path d="M250,300 L520,400" stroke="#9aa2b0" stroke-width="12" stroke-linecap="round" stroke-dasharray="3 16" opacity=".8"/>' + circ(250, 300, 12, DARK) + T(250, 355, 'middle pin', 's') + T(520, 160, 'pin A', 's') + T(520, 455, 'pin B', 's') + T(380, 300, 'paper clip swings', 's')
put(S, 'term.24', title('One clip, two places to touch') + b)
# term.25 two cards joined by foil
b = rect(60, 190, 220, 220, '#e6d3a8', 12) + rect(520, 190, 220, 220, '#e6d3a8', 12) + circ(250, 250, 16, METAL) + circ(250, 350, 16, METAL) + circ(550, 250, 16, METAL) + circ(550, 350, 16, METAL) + rect(250, 244, 300, 12, FOIL, 2) + rect(250, 344, 300, 12, FOIL, 2) + circ(250, 250, 16, METAL) + circ(550, 250, 16, METAL) + circ(250, 350, 16, METAL) + circ(550, 350, 16, METAL) + T(400, 232, 'foil strip', 's') + T(400, 332, 'foil strip', 's') + T(170, 170, 'card 1', 's') + T(630, 170, 'card 2', 's')
put(S, 'term.25', title('Two cards joined by two foil strips') + b + T(400, 500, 'one strip on each side', 's'))
# term.26 cards
card = lambda x, y, t, f: rect(x, y, 170, 220, f, 14) + T(x + 85, y + 125, t, 't')
put(S, 'term.26', title('True or false cards') + card(80, 190, 'true', '#d6f0c8') + card(300, 190, 'false', '#f8d3cc') + carrow(490, 300, 560, 300, INK, 6) + card(570, 190, 'answer', '#fffdf2').replace('class="t"', 'class="t" style="font-size:24px"') + T(400, 480, 'inputs go in, one answer comes out', 's'))
# term.27 and/or/not
put(S, 'term.27', title('Three kinds of choice') + series2(40, 190, .72) + par2(310, 175, .6) + not1(590, 190, .72) + T(125, 400, 'and', 't') + T(125, 438, 'both switches', 's') + T(400, 400, 'or', 't') + T(400, 438, 'either switch', 's') + T(670, 400, 'not', 't') + T(670, 438, 'press = off', 's'))
# term.28 scale
b = '<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#f8d3cc"/><stop offset="1" stop-color="#d6f0c8"/></linearGradient></defs>' + f'<rect class="o" x="120" y="280" width="560" height="50" rx="25" fill="url(#g)"/>' + poly([(470, 345), (450, 392), (490, 392)], INK) + circ(470, 305, 15, YEL)
put(S, 'term.28', title('Not always just false or true') + b + T(120, 255, 'false', 't', 'start') + T(680, 255, 'true', 't', 'end') + T(470, 430, 'partly true', 's') + T(400, 520, 'real things can sit between', 's'))
# term.29 coil on nail
b = nail(400, 300, 300, 90, STEEL, 0)
coil = ''.join(f'<ellipse cx="{x}" cy="300" rx="16" ry="48" fill="none" stroke="{COPPER}" stroke-width="7"/>' for x in range(310, 500, 24))
b += coil + wire([(310, 300), (310, 440), (330, 440)], COPPER, 6).replace('', '') + wire([(486, 300), (486, 440)], COPPER, 6) + wire([(310, 340), (310, 450), (360, 450)], COPPER, 5) + cellb(430, 470, .8)
put(S, 'term.29', title('Wire coiled round an iron nail') + b.replace('', '') + T(400, 560, 'current makes it a magnet', 's'))
# relay
def relay(closed, labels=False):
    b = rect(110, 480, 150, 20, '#8f8f98', 4) + rect(170, 310, 30, 172, '#8f8f98', 3)
    b += ''.join(f'<ellipse cx="185" cy="{y}" rx="48" ry="11" fill="none" stroke="{COPPER}" stroke-width="7"/>' for y in range(345, 470, 20))
    b += rect(360, 310, 60, 24, METAL, 3) + wire([(420, 322), (570, 322), (570, 290)], INK, 6) + bulb(570, 250, closed, .8).replace('', '') + wire([(570, 196), (570, 110), (110, 110), (110, 292)], INK, 6)
    b += sc(rect(0, -9, 285, 18, STEEL, 3) + rect(268, 9, 30, 8, METAL, 2).replace('', ''), 110, 300, 1, 0 if closed else -9) + circ(110, 300, 9, DARK)
    b += wire([(150, 400), (80, 400), (80, 525), (185, 525)], COPPER, 5) + cellb(260, 525, .55) + wire([(318, 525), (360, 525), (360, 380), (230, 380)], COPPER, 5)
    return b
put(S, 'term.30', title('An electromagnet closes a switch') + relay(True) + T(215, 585, 'coil on: strip pulled down', 's') + T(540, 400, 'contacts touch: lamp lit', 's'))
put(S, 'expl.11', title('A relay: a small circuit switches a big one') + relay(False) + T(30, 345, 'coil round', 's', 'start') + T(30, 370, 'an iron core', 's', 'start') + T(330, 190, 'hinged iron strip', 's') + leader(290, 198, 240, 290) + T(392, 365, 'two contacts', 's', 'middle') + T(560, 400, 'large lamp: separate circuit', 's') + T(215, 585, 'small current in the coil', 's'))

# term.31 transistor
b = path('M-90,-10 L-90,-90 Q0,-170 90,-90 L90,-10Z', '#3a3a46') + thin(-60, -10, -60, 120, STEEL, 12) + thin(0, -10, 0, 120, STEEL, 12) + thin(60, -10, 60, 120, STEEL, 12)
put(S, 'term.31', title('A transistor: a tiny electronic switch') + sc(b, 400, 270, 1.4) + carrow(400, 520, 400, 440, RED, 7) + T(400, 560, 'small voltage into the middle leg', 's'))
# term.32 slice
b = rect(100, 300, 600, 40, '#9aa2b0', 4) + ''.join(rect(x, 276, 16, 26, '#b9c2d3', 2) for x in range(120, 690, 30)) + ''.join(rect(x + 5, 262, 6, 16, '#d98a4a', 1) for x in range(120, 690, 60))
put(S, 'term.32', title('A thin slice of silicon') + b + T(400, 410, 'tiny patterns on the top', 's') + T(400, 520, 'seen from the side, very thin', 's'))
# term.33 wafer and sand
sand = path('M480,430 C520,360 600,360 660,430Z', '#e8cf8f') + ''.join(circ(x, y, 3, '#c9ae62').replace('class="o"', 'class="o" style="stroke-width:1"') for x, y in ((530, 410), (570, 395), (610, 410), (590, 420), (550, 424)))
put(S, 'term.33', title('From sand to a silicon wafer') + circ(240, 300, 130, '#9aa2b0') + circ(240, 300, 130, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:4 8;stroke-width:3;fill:none" transform="scale(1)"') + ''.join(rect(160 + i * 30, 230 + j * 30, 22, 22, '#b9c2d3', 2) for i in range(5) for j in range(4) if (i - 2) ** 2 + (j - 1.5) ** 2 < 5) + sand + T(240, 490, 'wafer', 's') + T(570, 490, 'sand', 's'))
# term.34 chip
chip = rect(120, 200, 200, 200, '#3a3a46', 12) + ''.join(thin(120 - 18, 230 + k * 35, 120, 230 + k * 35, STEEL, 8) + thin(320, 230 + k * 35, 338, 230 + k * 35, STEEL, 8) for k in range(5)) + rect(150, 230, 140, 140, '#53536a', 4)
zoom = circ(580, 300, 140, '#f2f7fb') + ''.join(rect(480 + i * 26, 214 + j * 26, 18, 18, '#4aa3df', 3) for i in range(8) for j in range(7) if (i - 3.5) ** 2 + (j - 3) ** 2 < 11)
put(S, 'term.34', title('A chip, and a patch of it magnified') + chip + thin(290, 250, 460, 190, INK, 3) + thin(290, 370, 470, 410, INK, 3) + zoom + T(220, 450, 'chip', 's') + T(580, 500, 'tiny switches', 's'))
# term.35 three switches
def toggle(x, y, up):
    return rect(x - 40, y - 70, 80, 140, '#c9ced8', 14) + sc(rect(-12, -50 if up else 0, 24, 50, RED if up else DARK, 8), x, y, 1)
put(S, 'term.35', title('Three switches: up, down, up') + toggle(190, 290, True) + toggle(400, 290, False) + toggle(610, 290, True) + T(190, 420, 'up', 's') + T(400, 420, 'down', 's') + T(610, 420, 'up', 's') + T(400, 520, 'each one is a yes or a no', 's'))
# term.36 bits
b = ''.join(rect(60 + i * 85, 240, 70, 100, '#fffdf2', 10) + T(95 + i * 85, 310, str(v), 't') for i, v in enumerate((0, 1, 1, 0, 1, 0, 0, 1)))
put(S, 'term.36', title('Eight boxes: eight yes-or-no answers') + b + T(400, 430, 'each box holds a 1 or a 0', 's'))
# term.37 bounce
d = 'M80,400 '; x = 80; b = ''
for h, w, r in ((250, 110, 28), (150, 90, 22), (85, 70, 17), (40, 50, 12)):
    d += f'Q{x+w},{400-2*h} {x+2*w},400 '; b += circ(x + w, 400 - h - r, r, RED); x += 2 * w
b = f'<path d="{d}" fill="none" stroke="#8f8f98" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' + rect(40, 400, 720, 20, '#c9b17a', 4) + b
put(S, 'term.37', title('A ball bounces, smaller each time') + b + T(400, 500, 'then it settles', 's'))
# term.38 delay
put(S, 'term.38', title('A short wait') + circ(130, 300, 60, RED) + T(130, 395, 'button', 's') + carrow(210, 300, 270, 300, INK, 5) + sc(circ(0, 0, 80, '#fffdf2') + thin(0, 0, 0, -50, INK, 6) + thin(0, 0, 36, 18, INK, 6) + dot(0, 0, 8), 400, 300) + T(400, 415, 'waiting a moment', 's') + carrow(500, 300, 560, 300, INK, 5) + rect(580, 240, 160, 120, '#d6f0c8', 14) + T(660, 310, 'message', 's'))
# term.39 screen wavy line
sig = 'M90,360 L180,360 L180,240 L260,240 L260,360 L310,360 L310,240 L340,240 L340,360 L380,360 L380,240 L460,240 L460,240 L500,240 L500,240 L710,240'
sig = 'M90,360 L170,360 L170,230 L260,230 L260,360 L300,360 L300,230 L335,230 L335,360 L360,360 L360,230 L390,230 L390,360 L410,360 L410,230 L710,230'
put(S, 'term.39', title('A screen shows the signal jump') + rect(60, 130, 680, 320, '#33384f', 24) + rect(90, 160, 620, 260, '#0f1a1a', 10) + f'<path d="{sig}" fill="none" stroke="#7CFC8C" stroke-width="6" stroke-linejoin="round"/>' + T(400, 510, 'jumps up and down, then stays up', 's'))
# term.40 cell with gates
cellp = '<ellipse cx="400" cy="300" rx="260" ry="190" fill="#e6f4c8" stroke="#1f2440" stroke-width="12"/><ellipse cx="400" cy="300" rx="260" ry="190" fill="none" stroke="#7ab648" stroke-width="5"/>'
gates = ''
for k in range(8):
    a = k * math.pi / 4 + .3; x = 400 + 260 * math.cos(a); y = 300 + 190 * math.sin(a)
    gates += sc(rect(-9, -20, 18, 40, PINK, 6), x, y, 1, math.degrees(a) + 90)
put(S, 'term.40', title('A cell: a thin skin with tiny gates') + cellp + gates + circ(400, 300, 52, '#c3a4e3') + T(400, 306, 'nucleus', 's').replace('class="s"', 'class="s" style="font-size:16px"') + T(400, 580, 'gates (pink) are set in the skin', 's'))
# term.41 plus particles
b = glass(400, 130, 420, 330, '#d9f0fa', .85) + ''.join(circ(x, y, 22, '#f6a8a0') + T(x, y + 9, '+', 't') for x, y in ((290, 300), (380, 260), (480, 320), (330, 390), (440, 410), (540, 250), (260, 220), (520, 380)))
put(S, 'term.41', title('Charged particles drift in water') + b.replace('class="t"', 'class="t" style="font-size:24px"') + T(400, 530, 'each round particle carries a plus', 's'))
# term.42 channel protein
def membrane(y):
    return ''.join(circ(x, y, 17, '#f6d98a') + thin(x - 5, y + 17, x - 5, y + 38, INK, 3) + thin(x + 5, y + 17, x + 5, y + 38, INK, 3) for x in range(30, 380, 40))
def chan(ox, opened):
    h = 26 if opened else 0
    b = ''.join(circ(ox + x, y, 17, '#f6d98a') for x in range(-150, 151, 36) for y in (260, 340) if abs(x) > 60 + h + 6)
    b += path(f'M{ox-60-h},235 L{ox-h},235 L{ox-h},365 L{ox-60-h},365 Q{ox-35-h},300 {ox-60-h},235Z', '#c3a4e3') + path(f'M{ox+60+h},235 L{ox+h},235 L{ox+h},365 L{ox+60+h},365 Q{ox+35+h},300 {ox+60+h},235Z', '#c3a4e3')
    return b
put(S, 'term.42', title('A protein doorway in the cell skin') + chan(210, False) + chan(590, True) + T(210, 440, 'closed', 't') + T(590, 440, 'open', 't') + T(210, 170, 'outside', 's') + T(210, 520, 'inside', 's') + ''.join(pd(590 + dx, y, 8, '#f6a8a0') for dx, y in ((-10, 200), (10, 290), (-8, 340))))
# term.43 chain knot
d = 'M150,430 C150,150 450,150 450,300 C450,420 250,420 280,300 C310,200 600,200 650,330 C680,420 560,500 470,470'
beads = ''
import math as _m
b = f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="5"/>'
# sample bead centres along the path by sampling bezier segments
def bez(p0, p1, p2, p3, n):
    return [((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0], (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]) for t in [k / n for k in range(n)]]
cols = [RED, BLUE, GREEN, YEL, ORG, PINK]
pts = bez((150, 430), (150, 150), (450, 150), (450, 300), 8) + bez((450, 300), (450, 420), (250, 420), (280, 300), 7) + bez((280, 300), (310, 200), (600, 200), (650, 330), 8) + bez((650, 330), (680, 420), (560, 500), (470, 470), 5)
put(S, 'term.43', title('A chain of beads, folded into a knot') + b + ''.join(circ(round(x), round(y), 15, cols[k % 6]) for k, (x, y) in enumerate(pts)) + T(400, 560, 'its shape decides what it does', 's'))
# DNA ladder
def dna(x0, x1, y, amp=60, hl=None, cols=(RED, BLUE, GREEN, YEL), turns=3):
    n = 60; a1 = []; a2 = []
    for k in range(n + 1):
        t = k / n; x = x0 + (x1 - x0) * t; ph = 2 * math.pi * turns * t
        a1.append((round(x, 1), round(y + amp * math.sin(ph), 1))); a2.append((round(x, 1), round(y - amp * math.sin(ph), 1)))
    b = ''
    for k in range(2, n, 2):
        (xa, ya), (xb, yb) = a1[k], a2[k]
        hot = hl and hl[0] <= k <= hl[1]
        b += thin(xa, ya, xb, yb, cols[(k // 2) % 4] if hot or not hl else '#c9ced8', 7 if hot else 5)
    sel = lambda pts, lo, hi: pts[lo:hi + 1]
    for pts in (a1, a2):
        if hl:
            b += wire(pts, '#c9ced8', 8)
            b += wire(sel(pts, hl[0], hl[1]), INK, 10)
        else: b += wire(pts, INK, 8)
    return b
put(S, 'term.44', title('A gene: one short stretch of DNA') + dna(80, 720, 290, 80, (28, 40), turns=3) + '<rect x="350" y="170" width="190" height="240" rx="14" fill="none" stroke="#e8593b" stroke-width="5" stroke-dasharray="10 8"/>' + T(445, 450, 'one gene', 't') + T(400, 540, 'a twisted ladder of letters', 's'))
put(S, 'term.45', title('A stretch of DNA picked out') + dna(80, 720, 300, 85, (20, 36), turns=3.5) + T(400, 470, 'highlighted stretch', 's').replace('', '') + T(400, 540, 'the rest of the ladder is greyed', 's'))

# term.47 falling spoon
spn = path('M0,-60 C-26,-60 -30,-20 0,-12 C30,-20 26,-60 0,-60Z', '#e9edf3') + rect(-5, -14, 10, 90, '#e9edf3', 4)
put(S, 'term.47', title('Let go and it falls') + sc(spn, 400, 190, 1.3, 15) + carrow(400, 330, 400, 440, INK, 8) + rect(150, 480, 500, 24, '#c9b17a', 4) + T(560, 400, 'down, towards the floor', 's'))
# term.48 empty sealed jar
put(S, 'term.48', title('A sealed jar with nothing inside') + jar(400, 190, 220, 290, '#f2fafd', '#c0392b') + T(400, 540, 'all the air pumped out: a vacuum', 's') + T(400, 150, '', 's'))
# term.49 socket
sock = rect(250, 150, 300, 300, '#f2f2f2', 26) + circ(400, 300, 100, '#e6e6e6') + rect(355, 250, 18, 54, DARK, 4) + rect(427, 250, 18, 54, DARK, 4) + rect(392, 320, 16, 40, DARK, 4)
cross = thin(250, 150, 550, 450, RED, 22) + thin(550, 150, 250, 450, RED, 22)
put(S, 'term.49', title('Never poke a wall socket') + sock + cross + T(400, 520, 'mains electricity is dangerous', 's'))

# ---------- switches: explanations ----------
# expl.1 air gap
air = ''.join(circ(x, y, 6, '#d9dde6').replace('class="o"', 'class="o" style="stroke-width:2"') for x, y in ((345, 250), (385, 290), (420, 240), (455, 300), (360, 330), (410, 355), (445, 395), (370, 400), (430, 450), (350, 470)))
b = tip(330, 330, 1).replace('', '') + wire([(60, 330), (240, 330)], INK, 8) + tip(470, 330, -1) + wire([(560, 330), (700, 330), (700, 500), (400, 500)], INK, 8) + wire([(240, 330), (240, 500), (330, 500)], INK, 8) + cellb(400, 500, .9)
gapsign = rect(260, 90, 280, 90, '#fffdf2', 10) + t17(400, 124, 'to jump 1 mm of air', 'middle') + t17(400, 152, 'needs about 3,000 volts', 'middle') + thin(400, 182, 400, 262, INK, 3)
put(S, 'expl.1', title('Air in the gap stops a 1.5 volt cell') + gapsign + air + b + T(400, 580, 'a 1.5 volt cell is far too weak to jump the gap', 's').replace('580', '575') + T(400, 440, '', 's') + T(560, 545, '1.5 volts', 's'))
# expl.2 card switch labelled
b = rect(180, 150, 440, 320, '#e6d3a8', 14) + wire([(100, 260), (260, 260)], INK, 7) + wire([(540, 370), (700, 370)], INK, 7) + circ(260, 260, 22, METAL) + circ(260, 260, 7, DARK) + circ(540, 370, 22, METAL) + circ(540, 370, 7, DARK) + '<line x1="260" y1="260" x2="520" y2="360" stroke="#1f2440" stroke-width="18" stroke-linecap="round"/><line x1="260" y1="260" x2="520" y2="360" stroke="#c9ced8" stroke-width="10" stroke-linecap="round"/>' 
b += T(260, 120, 'pin 1 (contact)', 's') + leader(260, 128, 260, 236) + T(540, 120, 'card (insulator)', 's') + leader(540, 128, 540, 170) + T(330, 530, 'paper clip (mover)', 's') + leader(350, 512, 380, 305) + T(540, 530, 'pin 2 (contact)', 's').replace('x="540"', 'x="610"') + leader(600, 512, 548, 392) + T(110, 220, 'wire under', 's') + T(110, 244, 'the pin', 's') + T(690, 330, 'wire under', 's') + T(690, 354, 'the pin', 's')
put(S, 'expl.2', title('A card switch from above') + b)
# expl.3 contacts rough
topb = 'M80,120 L720,120 L720,220 L650,260 L610,300 L560,258 L430,262 L380,300 L330,258 L240,262 L190,300 L140,260 L80,225Z'
botb = 'M80,480 L720,480 L720,380 L650,340 L610,300 L560,342 L430,338 L380,300 L330,342 L240,338 L190,300 L140,340 L80,375Z'
b = path(topb, '#b8bfcb') + path(botb, '#9aa2b0')
for x in (190, 380, 610):
    b += f'<path d="M{x-90},200 Q{x-20},230 {x},290" fill="none" stroke="#e8593b" stroke-width="5"/><path d="M{x+90},200 Q{x+20},230 {x},290" fill="none" stroke="#e8593b" stroke-width="5"/><path d="M{x-90},400 Q{x-20},370 {x},310" fill="none" stroke="#e8593b" stroke-width="5"/><path d="M{x+90},400 Q{x+20},370 {x},310" fill="none" stroke="#e8593b" stroke-width="5"/>'
    b += circ(x, 300, 9, YEL)
put(S, 'expl.3', title('Current squeezes through a few tiny points') + b + T(400, 560, 'two rough surfaces touch at only three small points', 's'))

# expl.4 four switch kinds
def tilt_small():
    return rect(-80, -40, 160, 80, '#e8dfc7', 10) + rect(40, -22, 38, 8, METAL, 2) + rect(40, 14, 38, 8, METAL, 2) + circ(30, -2, 20, FOIL) + carrow(-60, -10, -10, 0, INK, 4)
def float_small():
    return rect(-80, -70, 100, 150, 'none', 6).replace('fill="none"', 'fill="#cfe9f7"') + path('M-80,-70 L-80,80 L20,80 L20,-70', 'none') .replace('', '') + el(-40, 0, 28, 12, ORG) + thin(-40, 0, 60, -40, INK, 6) + circ(60, -40, 8, METAL)
def reed_small():
    return rect(-80, -35, 160, 36, '#eef6fa', 18) + rect(-86, -22, 70, 8, METAL, 2) + rect(16, -14, 70, 8, METAL, 2) + rect(-30, 40, 30, 26, RED, 4) + rect(0, 40, 30, 26, BLUE, 4)
def bimetal_small():
    return rect(-80, 40, 160, 20, '#c9ced8', 3) + path('M-70,-10 C-20,-10 30,-20 70,-50 L74,-34 C34,-4 -20,6 -70,6Z', '#d98a4a') + path('M-70,-10 C-20,-10 30,-20 70,-50 L66,-66 C30,-36 -20,-26 -70,-26Z', '#9aa2b0') + path('M0,100 C-14,80 14,80 0,60 C20,80 18,90 0,100Z', ORG).replace('', '')
b = ''
for cx, fn, lab_ in ((100, tilt_small, 'tilt'), (300, float_small, 'float'), (500, reed_small, 'reed'), (700, bimetal_small, 'heat strip')):
    b += rect(cx - 88, 150, 176, 260, '#fffaf0', 14) + sc(fn(), cx, 290, .95) + T(cx, 445, lab_, 't').replace('class="t"', 'class="t" style="font-size:22px"')
put(S, 'expl.4', title('Four switches with no finger needed') + b + t17(100, 490, 'ball rolls on') + t17(100, 514, 'to two pins') + t17(300, 490, 'float lifts') + t17(300, 514, 'a lever') + t17(500, 490, 'magnet closes') + t17(500, 514, 'the strips') + t17(700, 490, 'bent strip') + t17(700, 514, 'in an iron'))

# expl.8 two-way pair
def twoway_card(ox, mirror, clipA):
    d = 1 if not mirror else -1
    com = (ox + (50 if not mirror else 150), 300); pa = (ox + (170 if not mirror else 30), 215); pb = (ox + (170 if not mirror else 30), 385)
    tgt = pa if clipA else pb
    b = rect(ox, 150, 200, 300, '#e6d3a8', 12) + f'<line x1="{com[0]}" y1="{com[1]}" x2="{tgt[0]}" y2="{tgt[1]}" stroke="#1f2440" stroke-width="16" stroke-linecap="round"/><line x1="{com[0]}" y1="{com[1]}" x2="{tgt[0]}" y2="{tgt[1]}" stroke="#c9ced8" stroke-width="8" stroke-linecap="round"/>'
    b += circ(*com, 14, METAL) + circ(*pa, 14, METAL) + circ(*pb, 14, METAL) + T(pa[0], pa[1] - 24, 'A', 't') + T(pb[0], pb[1] + 40, 'B', 't')
    return b, com, pa, pb
L, lc, lpa, lpb = twoway_card(60, False, True)
R, rc, rpa, rpb = twoway_card(540, True, True)
b = L + R + rect(lpa[0], lpa[1] - 6, rpa[0] - lpa[0], 12, FOIL, 2) + rect(lpb[0], lpb[1] - 6, rpb[0] - lpb[0], 12, FOIL, 2) + circ(*lpa, 14, METAL) + circ(*lpb, 14, METAL) + circ(*rpa, 14, METAL) + circ(*rpb, 14, METAL)
b += wire([lc, (40, 300), (40, 540), (760, 540), (760, 300), rc], INK, 6) + cellb(260, 540, .8) + bulb(540, 525, True, .7)
put(S, 'expl.8', title('Two card switches, one loop') + b + T(400, 200, 'foil strip A to A', 's') + T(400, 440, 'foil strip B to B', 's').replace('y="440"', 'y="425"'))

# expl.9 table of four
def mini(x, y, lc_, rc_):
    b = rect(x, y, 360, 220, '#fffaf0', 14)
    cL = (x + 35, y + 100); aL = (x + 105, y + 55); bL = (x + 105, y + 145); cR = (x + 325, y + 100); aR = (x + 255, y + 55); bR = (x + 255, y + 145)
    b += rect(aL[0], aL[1] - 4, aR[0] - aL[0], 8, FOIL, 2) + rect(bL[0], bL[1] - 4, bR[0] - bL[0], 8, FOIL, 2)
    for c, tg in ((cL, aL if lc_ == 'A' else bL), (cR, aR if rc_ == 'A' else bR)):
        b += f'<line x1="{c[0]}" y1="{c[1]}" x2="{tg[0]}" y2="{tg[1]}" stroke="#1f2440" stroke-width="11" stroke-linecap="round"/><line x1="{c[0]}" y1="{c[1]}" x2="{tg[0]}" y2="{tg[1]}" stroke="#9aa2b0" stroke-width="5" stroke-linecap="round"/>'
    for pnt in (cL, aL, bL, cR, aR, bR): b += pd(pnt[0], pnt[1], 8, METAL)
    lit = lc_ == rc_
    b += bulb(x + 180, y + 108, lit, .5) + T(x + 180, y + 205, 'lit' if lit else 'dark', 's') + T(x + 35, y + 36, 'left: ' + lc_, 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(x + 325, y + 36, 'right: ' + rc_, 's').replace('class="s"', 'class="s" style="font-size:17px"')
    if lit: b += f'<rect x="{x-8}" y="{y-8}" width="376" height="236" rx="20" fill="none" stroke="#4caf50" stroke-width="6" stroke-dasharray="12 8"/>'
    return b
put(S, 'expl.9', title('Matching clips light the bulb') + mini(20, 80, 'A', 'A') + mini(420, 80, 'B', 'B') + mini(20, 340, 'A', 'B') + mini(420, 340, 'B', 'A'))

# expl.10 and/or/not with sentences
b = series2(50, 150, .72) + par2(310, 135, .6) + not1(570, 150, .72)
b += T(135, 360, 'and', 't') + T(135, 400, 'Tea needs water', 's') + T(135, 430, 'AND tea leaves.', 's')
b += T(400, 360, 'or', 't') + T(400, 400, 'Go by bus', 's') + T(400, 430, 'OR go by train.', 's')
b += T(670, 360, 'not', 't') + T(670, 400, 'Do NOT touch', 's') + T(670, 430, 'the hot pan.', 's')
put(S, 'expl.10', title('And, or, not: the words you already use') + b + T(135, 480, 'both switches shut', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(400, 480, 'either switch shut', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(670, 480, 'press: the light goes off', 's').replace('class="s"', 'class="s" style="font-size:17px"'))
# expl.12 switch relay transistor
sw_ = rect(-80, -50, 160, 100, '#e6d3a8', 10) + circ(-40, 10, 12, METAL) + circ(40, 10, 12, METAL) + thin(-40, 10, 38, -22, INK, 9) + carrow(10, -110, 10, -56, INK, 6).replace('', '')
rl = rect(-80, 40, 90, 14, '#8f8f98', 3) + rect(-45, -10, 14, 52, '#8f8f98', 3) + ''.join(f'<ellipse cx="-38" cy="{y}" rx="24" ry="6" fill="none" stroke="{COPPER}" stroke-width="5"/>' for y in range(0, 40, 10)) + sc(rect(0, -6, 150, 12, STEEL, 3), -75, -22, 1, -8) + rect(50, -6, 30, 14, METAL, 3)
tr = path('M-45,-5 L-45,-55 Q0,-95 45,-55 L45,-5Z', '#3a3a46') + thin(-28, -5, -28, 60, STEEL, 8) + thin(0, -5, 0, 60, STEEL, 8) + thin(28, -5, 28, 60, STEEL, 8)
b = sc(sw_, 140, 230, 1.0) + sc(rl, 410, 240, 1.0).replace('', '') + sc(tr, 670, 250, 1.3) + carrow(240, 230, 300, 230, INK, 5) + carrow(500, 230, 570, 230, INK, 5)
b += T(140, 330, 'paper-clip switch', 's') + T(410, 330, 'relay', 's') + T(660, 330, 'transistor', 's')
chip = rect(320, 400, 160, 120, '#3a3a46', 10) + rect(340, 420, 120, 80, '#53536a', 4) + ''.join(rect(350 + i * 14, 430 + j * 14, 8, 8, '#4aa3df', 1) for i in range(7) for j in range(5))
put(S, 'expl.12', title('A switch, a relay, a transistor: one job') + b + chip + T(400, 560, 'a chip: many billions of switches', 's') + T(400, 345, '', 's'))

# expl.13 eight patterns
b = ''
for n in range(8):
    col, row = n % 4, n // 4
    x0 = 30 + col * 190; y0 = 120 + row * 210
    b += rect(x0, y0, 170, 190, '#fffaf0', 12)
    for k in range(3):
        up = (n >> (2 - k)) & 1
        tx = x0 + 28 + k * 46
        b += rect(tx, y0 + 20, 32, 90, '#c9ced8', 8) + rect(tx + 4, y0 + (24 if up else 66), 24, 40, RED if up else DARK, 6)
    b += T(x0 + 85, y0 + 165, str(n), 't')
put(S, 'expl.13', title('Three switches make eight patterns') + b + t17(400, 565, 'a switch up = 1, down = 0: the patterns count from 0 to 7'))
# expl.14 bounce graph
b = thin(110, 90, 110, 330, INK, 4) + thin(110, 330, 740, 330, INK, 4) + poly([(110, 76), (100, 96), (120, 96)], INK) + poly([(752, 330), (732, 320), (732, 340)], INK)
sig = 'M110,330 L150,330 L150,130 L190,130 L190,330 L215,330 L215,130 L245,130 L245,330 L262,330 L262,130 L285,130 L285,330 L295,330 L295,130 L740,130'
b += f'<path d="{sig}" fill="none" stroke="#e8593b" stroke-width="6" stroke-linejoin="round"/>' + sc(T(0, 0, 'on / off', 's'), 70, 210, 1, -90)
b += rect(110, 400, 630, 40, '#f6d98a', 4) + ''.join(thin(110 + k * 63, 400, 110 + k * 63, 400 + (30 if k % 5 == 0 else 20), INK, 3) for k in range(11))
b += ''.join(t17(110 + k * 126, 475, str(k)) for k in range(6)) + T(425, 520, 'thousandths of a second', 's') + T(530, 220, 'contacts bouncing', 's')
put(S, 'expl.14', title('A real switch bounces for a moment') + b)
# expl.15 pulses
def pulses(y, onw, period, n):
    d = f'M130,{y+60} '; x = 130
    for _ in range(n):
        d += f'L{x},{y} L{x+onw},{y} L{x+onw},{y+60} L{x+period},{y+60} '; x += period
    return f'<path d="{d}" fill="none" stroke="#e8593b" stroke-width="6" stroke-linejoin="round"/>'
b = pulses(150, 70, 100, 5) + pulses(360, 20, 100, 5) + bulb(680, 190, True, 1) + bulb(680, 400, False, 1).replace('#e8f1f4', '#f3e9b0')
put(S, 'expl.15', title('Flicker on and off very fast') + b + T(330, 120, 'long "on" blocks: bright', 's') + T(330, 330, 'short "on" blocks: dim', 's') + T(680, 300, 'bright', 's') + T(680, 510, 'dim', 's') + t17(330, 560, 'the eye sees the average of on and off'))

# touch-me-not helper
def mimosa(x, y, s=1, folded=1):
    stem = path('M0,0 C-10,-80 10,-140 0,-200', 'none', 8, '#5a8a3a')
    b = rect(-60, 0, 120, 100, '#c0693a', 8) + rect(-70, -10, 140, 24, '#a9552e', 6) + '<rect x="-52" y="-6" width="104" height="14" fill="#6b4a2a"/>'
    b += stem
    def leaf_(lx, ly, ang, fold):
        r = ''
        for k in range(6):
            off = k * 16
            if fold:
                r += el(lx + 4 + (k * 2), ly + off * .3, 6, 14, '#6fae4a', 80)
            else:
                r += el(lx + off * 1.1 * (1 if ang > 0 else -1), ly - off * .25, 26, 9, '#6fae4a', 0)
        return r
    b += thin(0, -70, 70, -95, '#5a8a3a', 6) + thin(0, -120, -70, -150, '#5a8a3a', 6) + thin(0, -200, 40, -230, '#5a8a3a', 6)
    for i in range(5): b += el(14 + i * 13, -100 - i * 3, 14, 6, '#6fae4a', -10)
    fold = ''.join(el(-14 - i * 3, -134 - i * 10, 5, 14, '#6fae4a', 10) for i in range(5)) if folded else ''.join(el(-14 - i * 13, -134 - i * 3, 14, 6, '#6fae4a', 10) for i in range(5))
    for i in range(5): b += el(10 + i * 12, -228 - i * 2, 13, 6, '#6fae4a', -8)
    return sc(b + fold, x, y, s)
# expl.16 membrane + touch-me-not
def chan2(ox, opened):
    h = 20 if opened else 0
    b = path(f'M{ox-48-h},245 L{ox-h},245 L{ox-h},355 L{ox-48-h},355 Q{ox-28-h},300 {ox-48-h},245Z', '#c3a4e3') + path(f'M{ox+48+h},245 L{ox+h},245 L{ox+h},355 L{ox+48+h},355 Q{ox+28+h},300 {ox+48+h},245Z', '#c3a4e3')
    return b
lips = ''.join(circ(x, y, 15, '#f6d98a') for x in range(396, 730, 32) for y in (252, 348) if not (abs(x - 470) < 58 or abs(x - 650) < 70))
clipz = '<clipPath id="zc"><circle cx="560" cy="300" r="190"/></clipPath>'
inner = lips + chan2(470, False) + chan2(650, True) + ''.join(circ(650 + dx, y, 11, '#f6a8a0') + T(650 + dx, y + 6, '+', 's').replace('class="s"', 'class="s" style="font-size:16px"') for dx, y in ((0, 200), (4, 300), (-6, 400)))
put(S, 'expl.16', title('Gates in a cell skin let charged particles stream') + circ(560, 300, 195, '#f2f7fb') + f'<g clip-path="url(#zc)">{inner}</g>' + clipz + mimosa(150, 420, 1, 1) + T(560, 530, 'closed gate and open gate', 's') + T(160, 570, 'touch-me-not leaf folds', 's'))

# expl.17 same DNA, different stretches lit
def strip(x, y, lit):
    cols = [RED, BLUE, GREEN, YEL, ORG, PINK, SKY, '#c3a4e3']
    return ''.join(rect(x + i * 34, y, 30, 40, cols[i] if i in lit else '#d6d9e0', 4) for i in range(8))
skin = path('M70,250 Q70,190 140,190 L330,190 Q400,190 400,250 L400,350 Q400,410 330,410 L140,410 Q70,410 70,350Z', '#f3c9a8')
nerve = circ(590, 300, 70, '#bfe3f5') + ''.join(thin(590, 300, 590 + 140 * math.cos(a), 300 + 140 * math.sin(a), '#6aa8c9', 8) for a in (-2.6, -2.0, -1.2, -.5, .6, 2.2)) + circ(590, 300, 70, '#bfe3f5')
put(S, 'expl.17', title('Same DNA, different stretches switched on') + skin + nerve + strip(87, 285, (1, 2)) + strip(450, 280, (5, 6)).replace('x="450"', 'x="450"') + T(235, 470, 'skin cell', 's') + T(590, 470, 'nerve cell', 's') + t17(235, 510, 'same strip of DNA inside') + t17(590, 510, 'same strip of DNA inside') + T(400, 560, 'coloured = switched on in that cell', 's'))
# expl.18 shrinking switches
b = thin(60, 330, 740, 330, INK, 3).replace('', '')
items = [(100, 'wall switch', rect(-40, -60, 80, 120, '#e6d3a8', 10) + rect(-12, -35, 24, 50, RED, 6)),
         (270, 'relay', rect(-45, -30, 90, 60, '#8f8f98', 6) + ''.join(f'<ellipse cx="-20" cy="{y}" rx="10" ry="5" fill="none" stroke="{COPPER}" stroke-width="4"/>' for y in (-14, 0, 14)) + rect(5, -14, 30, 8, STEEL, 2)),
         (440, 'chip', rect(-32, -32, 64, 64, '#3a3a46', 6) + rect(-20, -20, 40, 40, '#53536a', 3)),
         (580, 'cell channel', rect(-30, -8, 24, 16, '#c3a4e3', 3) + rect(6, -8, 24, 16, '#c3a4e3', 3)),
         (700, '?', T(0, 12, '?', 't'))]
tx = ''
for x, name, pic in items:
    sz = {100: 1.0, 270: .8, 440: .6, 580: .5, 700: 1.0}[x]
    tx += sc(pic, x, 290, sz) + t17(x, 400, name) + t17(x, 428, 'on, off') if name != '?' else sc(pic, x, 290, 1.4) + t17(x, 400, '') 
put(S, 'expl.18', title('Switches keep getting smaller') + tx + T(100, 190, 'big', 's') + T(700, 190, 'smallest?', 's') + carrow(160, 190, 640, 190, INK, 4) + sc('<text class="t" text-anchor="middle" style="font-size:46px">?</text>', 700, 300) .replace('', ''))
# story.3 touch-me-not on sill
put(S, 'story.3', title('A leaf that closes when touched') + rect(40, 470, 720, 30, WOOD, 4) + mimosa(230, 370, 1.15, 1) + rect(470, 250, 250, 130, '#fffdf2', 6) + T(595, 330, 'CHANGE', 't').replace('class="t"', 'class="t" style="font-size:34px"') + swt(595, 440, True, .9) + T(595, 560, 'a switch is a way to change', 's').replace('x="595"', 'x="400"'))

# ================= natural selection L4 =================
N = 'sci.evolution.natural-selection.L4'
from insects_l3 import hopper
def mix(t, a=(244, 241, 230), b=(47, 47, 56)):
    return '#%02x%02x%02x' % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
def moth(x, y, s=1, t=0, rot=0, dots=True):
    col = mix(t); rr = random.Random(int(t * 100) + 5)
    b = el(-34, -10, 44, 22, col, -25) + el(34, -10, 44, 22, col, 25) + el(-28, 24, 30, 16, col, 25) + el(28, 24, 30, 16, col, -25)
    if dots and t < .95:
        k = int(10 * (1 - t) ** .7) + 3
        for _ in range(k):
            side = rr.choice((-1, 1)); b += f'<circle cx="{side * rr.randint(14, 58)}" cy="{rr.randint(-22, 26)}" r="{rr.randint(2, 4)}" fill="{mix(min(1, t + .75))}"/>'
    b += el(0, 6, 8, 34, mix(min(1, t * .7 + .15), (150, 130, 110), (30, 30, 36))) + circ(0, -30, 8, mix(min(1, t * .7 + .15), (150, 130, 110), (30, 30, 36))) + thin(-4, -36, -20, -62, INK, 3) + thin(4, -36, 20, -62, INK, 3)
    return sc(b, x, y, s, rot)
def bark(x, y, w, h, base='#8a6a4a'):
    b = rect(x, y, w, h, base, 4)
    for k in range(6): b += thin(x + w * (k + .5) / 6, y + 6, x + w * (k + .5) / 6 + (-6 if k % 2 else 6), y + h - 6, '#00000033', 5)
    return b
def lichen(cx, cy, r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#b9cf9c" stroke="#1f2440" stroke-width="2.5"/><circle cx="{cx+r*.2}" cy="{cy-r*.1}" r="{r*.55}" fill="#d3e3b8"/>'
def crow(x, y, s=1, flip=1, beak_moth=False):
    b = el(0, 0, 52, 30, '#2b2b33', -10) + circ(52, -30, 22, '#2b2b33') + poly([(70, -34), (110, -26), (70, -20)], '#e9b53a') + dot(58, -36, 4, '#fff') + path('M-40,5 L-100,30 L-90,10 L-100,-5Z', '#2b2b33') + thin(-5, 28, -5, 60, INK, 4) + thin(12, 28, 14, 60, INK, 4)
    if beak_moth: b += sc(el(0, 0, 14, 6, '#f4f1e6', 20) + el(0, 0, 6, 14, '#f4f1e6', 20), 112, -22, 1)
    return sc(b, x, y, s * flip if False else s)
def arrowdown(x, y1, y2): return carrow(x, y1, x, y2, INK, 6)
import random

put(N, 'term.1', title('Same kind of pea, small differences') + ''.join(path(f'M80,{130+i*85} Q400,{90+i*85} 720,{130+i*85} Q400,{175+i*85} 80,{130+i*85}Z', '#7ab648') + ''.join(circ(150 + k * (500 // max(1, n - 1)), 132 + i * 85, 15 + ((i + k) % 3) * 3, '#a7d46f') for k in range(n)) for i, n in enumerate((6, 5, 7, 5, 6))) + t17(400, 565, 'five pods opened: the peas differ a little in size'))
def wing_letters(x, y, t, letters):
    return moth(x, y, 2.2, t, 0, False) + ''.join(f'<text x="{x - 80 + k * 28}" y="{y - 10 + (k % 2) * 0}" class="s" style="font-size:17px;fill:{"#fff" if t > .5 else INK};stroke:none">{c}</text>' for k, c in enumerate(letters)) 
put(N, 'term.3', title('A moth carries a chain of letters') + wing_letters(220, 310, 0, 'ACGTCA') + wing_letters(590, 310, .9, 'ACGTGA') + T(220, 480, 'pale moth', 's') + T(590, 480, 'dark moth', 's') + t17(400, 560, 'tiny letters inside each moth: the chain is a little different'))
put(N, 'term.4', title('DNA: a twisted ladder inside a cell') + circ(400, 310, 215, '#e6f4c8') + circ(400, 310, 135, '#fff3a8').replace('class="o"', 'class="o" style="stroke:none" opacity=".7"') + dna(250, 550, 310, 55, None, turns=2) + T(400, 580, 'the ladder glows inside the cell', 's'))
b = moth(110, 300, 1.15, .35, 0) + moth(390, 300, 1.15, .4, 0) + moth(670, 300, .85, .38, 0) + carrow(195, 300, 285, 300, INK, 6) + carrow(475, 300, 580, 300, INK, 6)
put(N, 'term.5', title('Three generations of moths') + b + T(130, 440, 'grandparent', 's') + T(400, 440, 'parent', 's') + T(670, 440, 'young one', 's') + t17(400, 520, 'each one looks much like the one before'))
b = bark(220, 90, 360, 480, '#3a3a40') + moth(450, 200, 1.1, 0, 0) + moth(330, 450, 1.1, .95, 0) + crow(140, 230, .9, 1, False)
b += carrow(210, 215, 380, 195, INK, 4) 
put(N, 'term.6', title('On a sooty trunk the pale moth shows') + b + T(690, 190, 'pale moth:', 's') + T(690, 216, 'seen and eaten', 's') + T(690, 450, 'dark moth:', 's') + T(690, 476, 'hidden, safe', 's'))
put(N, 'term.7', title('Green on green: hard to see') + path('M40,520 C100,200 600,120 780,160 C700,420 300,560 40,520Z', '#74b84a') + thin(60, 520, 740, 170, '#5a9a3a', 6) + g(hopper('full', '#79bd4c', '#79bd4c'), 380, 330, 1.2))
tr = bark(250, 60, 300, 500, '#a79a86') + ''.join(lichen(x, y, r) for x, y, r in ((320, 150, 38), (440, 230, 46), (330, 340, 52), (470, 430, 40), (350, 500, 30), (500, 120, 28)))
put(N, 'term.8', title('Lichen on a tree trunk') + tr + T(660, 300, 'round grey-green', 's') + T(660, 328, 'lichen patches', 's') + leader(570, 300, 500, 245))

# term.9 blackened pot
stones = ''.join(path(f'M{x-45},{y} Q{x-50},{y-50} {x},{y-55} Q{x+50},{y-50} {x+45},{y}Z', '#8f8f98') for x, y in ((250, 470), (550, 470), (400, 500)))
flame = path('M400,470 C350,400 390,380 380,330 C430,380 460,420 400,470Z', ORG) + path('M400,468 C375,430 395,420 392,395 C420,420 430,445 400,468Z', YEL)
pot = path('M270,330 Q270,430 340,430 L460,430 Q530,430 530,330Z', '#2b2b33') + rect(255, 316, 290, 24, '#3a3a44', 8) + ''.join(thin(x, 340, x + 10, 400, '#55555f', 6) for x in (320, 400, 470)) + path('M300,310 Q400,230 500,310', 'none', 7, '#2b2b33')
put(N, 'term.9', title('A cooking pot blackened by soot') + rect(0, 500, 800, 100, '#c9b17a', 0) + stones + flame + pot + T(400, 570, 'a three-stone stove', 's').replace('y="570"', 'y="560"'))
# term.10 crow with moth
put(N, 'term.10', title('A crow has caught a moth') + rect(80, 400, 640, 22, '#7a5a3a', 8) + crow(380, 300, 1.8, 1, True) + path('M600,400 q40,-40 90,-30', 'none', 8, '#7a5a3a') + T(400, 520, 'she carries it off in her beak', 's'))
# term.12 collection box
b = rect(70, 110, 660, 400, '#9a6b3a', 14) + rect(95, 135, 610, 350, '#f1e1b8', 8)
yrs = ('1850', '1865', '1880', '1895', '1910', '1925', '1940', '1955')
for i in range(8):
    cx = 160 + (i % 4) * 160; cy = 215 + (i // 4) * 165
    b += moth(cx, cy, .7, [0, .1, .4, .7, .9, 1, 1, .95][i], 0) + thin(cx, cy - 25, cx, cy + 30, '#c9ced8', 3).replace('', '') + circ(cx, cy + 5, 4, METAL) + rect(cx - 36, cy + 52, 72, 22, WHITE, 3) + t17(cx, cy + 69, yrs[i]).replace('font-size:17px', 'font-size:15px')
put(N, 'term.12', title('A collector\'s box: pinned moths, dated labels') + b)
# term.13 ammonite slab
spiral = ''.join('')
d = 'M400,300 '
pts = [(400 + (6 + 9 * a) * math.cos(a), 300 + (6 + 9 * a) * math.sin(a) * .9) for a in [k * .25 for k in range(0, 52)]]
sp = '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '" fill="none" stroke="#6b5a45" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
put(N, 'term.13', title('A fossil: the print of a coiled shell') + path('M110,150 Q400,90 690,160 Q740,300 690,450 Q400,520 110,450 Q60,300 110,150Z', '#a9a7a0') + sp + ''.join(f'<polyline points="{" ".join(f"{400 + (6 + 9 * a) * math.cos(a) + 9 * math.cos(a + 1.57) * 0:.1f},{300 + (6 + 9 * a) * math.sin(a) * .9:.1f}" for a in [k * .25 for k in range(0, 52)])}" fill="none" stroke="none"/>' for _ in range(0)) + T(400, 570, 'stone slab, many millions of years old', 's').replace('many millions of years old', 'with a shell print'))
# term.14 letter strip
letters = 'ACGTTAGC'
cols = [BLUE if i != 4 else RED for i in range(8)]
b = ''.join(rect(70 + i * 82, 250, 74, 90, '#cfe9f7' if i != 4 else '#f6b3a8', 8) + T(107 + i * 82, 310, letters[i] if i != 4 else 'G', 't') for i in range(8))
put(N, 'term.14', title('One letter changed') + b + carrow(397, 440, 397, 360, RED, 6) + T(397, 480, 'blue to red: a change in one letter', 's') + T(400, 190, 'a strip of DNA letters', 's'))
# term.15 jumping piece
b = ''.join(rect(40 + i * 56, 380, 52, 60, '#d6d9e0', 6) for i in range(13))
b += ''.join(rect(40 + i * 56, 380, 52, 60, YEL, 6) for i in (2, 3, 4)).replace('', '') + ''.join(rect(40 + i * 56, 180, 52, 60, YEL, 6) for i in (7, 8, 9))
b = ''.join(rect(40 + i * 56, 400, 52, 60, '#d6d9e0', 6) for i in range(13) if i not in (7, 8, 9)) + ''.join(rect(40 + i * 56, 400, 52, 60, '#fffaf0', 6).replace('class="o"', 'class="o" style="stroke-dasharray:6 6"') for i in (2, 3, 4)) + ''.join(rect(40 + i * 56, 400, 52, 60, '#d6d9e0', 6) for i in (7, 8, 9))
b = ''.join(rect(40 + i * 56, 400, 52, 60, '#d6d9e0', 6) for i in range(13) if i not in (2, 3, 4)) + ''.join(rect(40 + i * 56, 400, 52, 60, '#fffaf0', 6).replace('class="o"', 'class="o" style="stroke-dasharray:6 6"') for i in (2, 3, 4))
b += ''.join(rect(40 + i * 56, 200, 52, 60, YEL, 6) for i in (6, 7, 8)) + '<path d="M190,380 C200,250 260,230 370,225" fill="none" stroke="#e8593b" stroke-width="6" stroke-linecap="round"/>' + '<path d="M475,262 C520,300 540,340 530,392" fill="none" stroke="#e8593b" stroke-width="6" stroke-linecap="round" marker-end="url(#a)"/>'
put(N, 'term.15', title('A jumping gene: a piece of DNA moves') + b + T(400, 540, 'it leaves one place and lands in another', 's'))

# term.22 flask of bacteria
rods = ''.join(f'<rect x="-14" y="-5" width="28" height="10" rx="5" fill="#8fd08a" stroke="{INK}" stroke-width="2" transform="translate({x} {y}) rotate({r})"/>' for x, y, r in ((340, 390, 20), (400, 430, -30), (460, 380, 70), (360, 450, 80), (430, 340, 10), (480, 440, 40), (320, 340, -50), (390, 380, 100), (450, 480, 0), (350, 500, 30), (420, 520, -20), (500, 360, -10)))
put(N, 'term.22', title('A flask full of tiny rod-shaped cells') + path('M360,100 L360,230 C220,290 190,420 250,500 C310,570 490,570 550,500 C610,420 580,290 440,230 L440,100Z', '#e8f5fb') + path('M232,380 C220,430 260,520 330,550 L470,550 C540,520 590,430 568,380Z', '#cdeeb8').replace('', '') .replace('class="o"', 'class="o" style="stroke:none"') + rods + rect(350, 90, 100, 26, '#c9ced8', 6) + T(400, 590, 'bacteria in a flask', 's').replace('y="590"', 'y="585"'))
# term.23 medicines
blister = rect(60, 220, 260, 160, '#dfe6ee', 10) + ''.join(circ(110 + i * 60, 300, 20, '#fffdf2') for i in range(4)) + ''.join(thin(110 + i * 60 - 12, 300, 110 + i * 60 + 12, 300, '#c9ced8', 3) for i in range(4))
spoon_ = path('M0,0 C-36,0 -40,70 0,80 C40,70 36,0 0,0Z', '#e9edf3') + path('M-26,26 C-20,62 20,62 26,26 C10,34 -10,34 -26,26Z', '#b5651d') + rect(-7, 78, 14, 120, '#e9edf3', 5)
put(N, 'term.23', title('Two medicines and a glass of water') + blister + T(190, 430, 'tablet strip', 's') + sc(spoon_, 470, 200, 1, 0) + T(470, 430, 'syrup', 's') + glass(650, 200, 130, 190, '#d9f0fa', .8) + T(650, 430, 'water', 's'))
# term.24 lock and small piece
lock = rect(-120, -60, 240, 180, '#c9ced8', 30) + path('M-70,-60 L-70,-130 Q0,-210 70,-130 L70,-60', 'none', 20, STEEL) + path('M20,10 L120,10 L120,50 L20,50 Q-10,30 20,10Z', '#fffaf0')
put(N, 'term.24', title('A big molecule like a lock') + sc(lock, 330, 330, 1.5) + sc(poly([(0, -20), (60, -20), (60, 20), (0, 20), (-20, 0)], YEL), 620, 335, 1.3) + carrow(600, 335, 540, 335, INK, 5) + T(650, 410, 'small piece', 's') + T(330, 560, 'the piece fits the hollow', 's').replace('330', '400'))
# term.25 bent wires: select and copy
def wirebent(x, y, k, col=INK):
    pts = [(0, 0), (30, -20 + k * 3), (55, 15 - k * 2), (85, -25 + k), (115, 10)]
    return f'<polyline points="{" ".join(f"{x+a},{y+b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
b = ''.join(wirebent(60, 160 + i * 90, (i * 5) % 7 - 3) for i in range(5)) + '<rect x="40" y="312" width="150" height="62" rx="12" fill="none" stroke="#e8593b" stroke-width="5"/>'
b += T(150, 105, 'many bent wires', 's') + carrow(260, 330, 400, 330, INK, 6) + T(330, 300, 'best one', 's') + T(330, 380, 'picked', 's')
b += ''.join(wirebent(450, 220 + i * 100, [-1, 0, 2][i], '#2e8b57') for i in range(3)) + T(520, 180, 'copied with small changes', 's').replace('x="520"', 'x="540"')
put(N, 'term.25', title('Pick the best, copy it with small changes') + b)
# term.27 tree diagram
def mini_m(x, y, t): return moth(x, y, .55, t, 0)
b = moth(400, 130, .8, .4, 0) + wire([(400, 175), (400, 230)], INK, 4) + wire([(130, 230), (670, 230)], INK, 4)
for i, x in enumerate((130, 270, 400, 530, 670)):
    b += wire([(x, 230), (x, 280)], INK, 4)
b += ''.join(mini_m(x, 340, t) for x, t in ((130, 0), (270, .25), (400, .5), (530, .8), (670, 1)))
b += ''.join(wire([(x, 395), (x, 430)], INK, 3) for x in (130, 270, 400, 530, 670)) + wire([(80, 430), (700, 430)], INK, 3)
b += ''.join(mini_m(x, 500, t) for x, t in ((90, 0), (190, .15), (290, .3), (390, .45), (490, .6), (590, .8), (690, 1)))
put(N, 'term.27', title('One old moth, many descendants') + b)
# term.28 three panels shifting
def panel(x, pale):
    b = rect(x, 140, 230, 300, '#fffaf0', 12)
    pos = [(x + 50 + (i % 3) * 65, 200 + (i // 3) * 70) for i in range(12)]
    for i, (px, py) in enumerate(pos): b += moth(px, py, .35, 0 if i < pale else 1, 0)
    return b
put(N, 'term.28', title('The mix of colours shifts over time') + panel(20, 10) + panel(285, 6) + panel(550, 2) + T(135, 480, 'mostly pale', 's') + T(400, 480, 'half and half', 's') + T(665, 480, 'mostly dark', 's') + carrow(100, 540, 700, 540, INK, 5) + T(400, 575, 'time', 's'))
# term.29 DNA flags
b = ''.join(rect(60 + i * 40, 330, 36, 60, '#d6d9e0', 4) for i in range(17)) + ''.join(f'<path d="M{x},330 L{x},250" stroke="{INK}" stroke-width="4"/>' + poly([(x, 250), (x + 40, 265), (x, 280)], c) for x, c in ((98, RED), (258, BLUE), (378, GREEN), (498, YEL), (618, PINK)))
put(N, 'term.29', title('Flags on DNA: switches on the strand') + b + T(400, 450, 'a strand of DNA', 's') + t17(400, 495, 'little flags mark places along it'))
# term.31 paddy
put(N, 'term.31', title('Rice in a flooded paddy, a coconut palm beyond') + rect(0, 380, 800, 220, '#9bd0e8', 0) + rect(0, 380, 800, 220, '#9bd0e8', 0).replace('class="o"', 'class="o" style="stroke:none"') + ''.join(thin(x, 400, x + (k % 3 - 1) * 12, 250, '#5aa83a', 6) + ''.join(el(x + (k % 3 - 1) * 12 + d * 12, 260 + 10 * abs(d), 14, 5, '#7ab648', -20 * d) for d in (-1, 1)) for k, x in enumerate(range(40, 520, 32))) + thin(660, 420, 660, 130, '#8a6a4a', 14) + ''.join(path(f'M660,130 Q{660+d*80},{80+abs(d)*10} {660+d*130},{150+abs(d)*20}', 'none', 8, '#3d8b37') for d in (-1, -.5, 0.3, 1)) + circ(660, 140, 14, '#7a5a3a') + circ(640, 150, 12, '#7a5a3a') + ''.join(thin(40 + k * 100, 470, 100 + k * 100, 470, '#cfeaf5', 4) for k in range(7)) + T(400, 570, 'tall green rice standing in water', 's'))
# term.32 mismatched moths
t1 = bark(60, 100, 280, 400, '#3a3a40'); t2 = bark(460, 100, 280, 400, '#a79a86') + ''.join(lichen(x, y, r) for x, y, r in ((520, 180, 30), (680, 250, 36), (540, 400, 34), (680, 440, 28)))
put(N, 'term.32', title('Moth and bark that do not match') + t1 + moth(200, 300, 1.1, 0, 0) + t2 + moth(600, 320, 1.1, .95, 0) + T(200, 540, 'pale moth on dark bark', 's') + T(600, 540, 'dark moth on pale bark', 's') + t17(400, 580, 'both stand out'))

# ---- explanations: natural selection ----
put(N, 'expl.0', title('Peppered moths: from pale to dark') + ''.join(moth(60 + i * 85, 300, .62, i / 8, 0) for i in range(9)) + T(60, 410, 'white,', 's', 'start') + T(60, 438, 'speckled', 's', 'start') + T(740, 410, 'fully dark', 's', 'end') + carrow(60, 500, 740, 500, INK, 5) + T(400, 550, 'every shade in between', 's'))
# expl.1 eggs and young
def eggs(x, y): return ''.join(el(x + dx, y + dy, 10, 14, '#fff1c9', 20) for dx, dy in ((-30, 0), (-10, 10), (12, 0), (32, 10), (0, -14), (-20, 24), (20, 26)))
b = moth(200, 140, 1, .95, 0) + moth(600, 140, 1, 0, 0) + eggs(200, 290) + eggs(600, 290) + carrow(200, 330, 200, 380, INK, 5) + carrow(600, 330, 600, 380, INK, 5)
b += ''.join(moth(x, 460, .55, .9, 0) for x in (120, 200, 280)) + ''.join(moth(x, 460, .55, .05, 0) for x in (520, 600, 680))
put(N, 'expl.1', title('Young moths look like their parents') + b + T(200, 580, 'mostly dark young', 's') + T(600, 580, 'mostly pale young', 's') + T(200, 260, 'eggs', 's').replace('', ''))
# expl.2 egg heap and survivors
heap = ''.join(el(150 + (i % 8) * 24 + (i // 8) % 2 * 10, 360 - (i // 8) * 18, 10, 14, '#fff1c9', 20) for i in range(40))
b = moth(150, 180, .9, .5, 0) + heap + T(190, 450, 'a huge heap of eggs', 's')
b += carrow(360, 340, 470, 340, INK, 6) + T(415, 310, 'few survive', 's') + el(560, 340, 10, 14, '#fff1c9', 20) + el(600, 340, 10, 14, '#fff1c9', 20) + carrow(580, 375, 580, 440, INK, 5) + moth(540, 500, .55, .5, 0) + moth(630, 500, .55, .5, 0)
put(N, 'expl.2', title('Far more eggs than moths that grow up') + b + T(585, 570, 'only two become moths', 's'))
# expl.3 three pictures
def tile3(x, pic, lab_, dx): return rect(x, 110, 220, 190, '#fffaf0', 12) + sc(pic, dx, 0) + t17(x + 110, 325, lab_)
b = tile3(20, moth(90, 200, .5, 0) + moth(170, 200, .5, .5) + moth(130, 250, .5, 1), 'different moths', -10) + T(257, 215, '+', 't') + tile3(290, moth(380, 160, .6, .5) + carrow(380, 190, 380, 230, INK, 3) + moth(380, 260, .4, .5), 'parent and young', -10) + T(527, 215, '+', 't') + tile3(560, eggs(700, 170) + eggs(660, 220) + eggs(740, 215) + el(700, 270, 8, 11, '#fff1c9', 20), 'many eggs, few survive', -30)
b += carrow(400, 350, 400, 410, INK, 7) + rect(120, 420, 560, 130, '#fffaf0', 14) + ''.join(moth(160 + i * 60, 480 + (i % 2) * 40, .35, 1 if i != 3 and i != 6 else 0, 0) for i in range(9)) + T(400, 580, 'a group with a changed mix of colours', 's')
put(N, 'expl.3', title('Differences + inheritance + more young than survive') + b)

# expl.4 timeline and pies
def pie(cx, cy, r, frac_dark):
    a = 2 * math.pi * frac_dark; x1, y1 = cx + r * math.sin(a), cy - r * math.cos(a)
    big = 1 if frac_dark > .5 else 0
    b = circ(cx, cy, r, '#f4f1e6')
    if frac_dark >= .999: return circ(cx, cy, r, '#2f2f38')
    return b + f'<path class="o" d="M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 {big} 1 {x1:.1f},{y1:.1f}Z" fill="#2f2f38"/>'
def chimney(x, base, h): return rect(x, base - h, 34, h, '#8a5a44', 3) + rect(x - 4, base - h, 42, 10, '#6b4034', 2) + ''.join(circ(x + 17 + k * 14, base - h - 22 - k * 26, 16 + k * 4, '#9a9aa4').replace('class="o"', 'class="o" style="stroke-width:2.5" opacity=".7"') for k in range(3))
b = ''.join(chimney(x, 350, h) for x, h in ((60, 110), (110, 140), (640, 120), (700, 90))) + thin(80, 480, 720, 480, INK, 5) + poly([(740, 480), (714, 470), (714, 490)], INK) + pie(180, 400, 74, .02) + pie(620, 400, 74, .98)
b += thin(180, 480, 180, 490, INK, 4) + thin(620, 480, 620, 490, INK, 4) + T(180, 530, '1848', 't') + T(620, 530, '1895', 't') + t17(180, 565, 'almost all pale') + t17(620, 565, 'almost all dark')
put(N, 'expl.4', title('Manchester: the moths over 47 years') + b)
# expl.5 two trunks
def tr_l(x): return bark(x, 90, 290, 400, '#a79a86') + ''.join(lichen(x + dx, y, r) for dx, y, r in ((50, 140, 30), (230, 180, 34), (70, 360, 32), (220, 410, 28), (150, 300, 26)))
def tr_s(x): return bark(x, 90, 290, 400, '#3a3a40')
b = tr_l(50) + moth(140, 250, .75, 0, 0) + moth(260, 400, .75, .95, 0) + tr_s(460) + moth(550, 250, .75, 0, 0) + moth(670, 400, .75, .95, 0)
put(N, 'expl.5', title('Whose moth is hidden depends on the trunk') + b + T(195, 540, 'lichen trunk:', 's') + t17(195, 565, 'pale hidden, dark seen') + T(605, 540, 'sooty trunk:', 's') + t17(605, 565, 'dark hidden, pale seen'))
# expl.6 notebook curve
nb = rect(100, 80, 600, 460, '#fffdf2', 12) + ''.join(thin(130, 130 + k * 38, 670, 130 + k * 38, '#cfe0ef', 2) for k in range(11)) + ''.join(circ(100, 120 + k * 70, 7, '#c9ced8') for k in range(6))
ax = thin(190, 150, 190, 450, INK, 4) + thin(190, 450, 650, 450, INK, 4)
cv = '<path d="M200,440 C300,438 380,430 440,350 C490,270 520,190 640,170" fill="none" stroke="#e8593b" stroke-width="6" stroke-linecap="round"/>'
pencil = sc(rect(-60, -9, 100, 18, YEL, 3) + poly([(40, -9), (70, 0), (40, 9)], '#f3c9a8') + poly([(60, -3), (70, 0), (60, 3)], DARK) + rect(-82, -9, 22, 18, PINK, 3), 600, 510, 1, -20)
put(N, 'expl.6', title('Dark moths in the collectors\' notes') + nb + ax + cv + T(220, 480, '1848', 's') + T(620, 480, '1895', 's') + t17(430, 150, 'dark moths') .replace('430', '400') + pencil)
# expl.9 liverpool graph
b = thin(110, 110, 110, 450, INK, 4) + thin(110, 450, 720, 450, INK, 4)
b += '<path d="M130,430 C230,380 290,200 400,150 C470,140 520,260 600,400 C650,440 690,446 710,446" fill="none" stroke="#e8593b" stroke-width="6" stroke-linecap="round"/>'
b += T(400, 125, 'about 1960', 's') + T(710, 480, '2005', 's') + T(130, 480, '1950', 's') + sc(T(0, 0, 'share of dark moths', 's'), 70, 280, 1, -90)
fact = rect(150, 130, 30, 110, '#8a5a44', 3).replace('class="o"', 'class="o" opacity=".55"') + circ(166, 105, 18, '#9a9aa4').replace('class="o"', 'class="o" opacity=".4"') + rect(700, 200, 16, 70, '#8a6a4a', 3) + circ(708, 170, 44, '#7ab648')
put(N, 'expl.9', title('Near Liverpool the dark moths rise, then fall') + b + fact + t17(400, 535, 'smoke controls arrive: soot falls, the trunks turn pale again'))
# expl.10 DNA insert and moths
b = ''.join(rect(40 + i * 40, 230, 36, 60, '#d6d9e0', 4) for i in range(9)) + rect(400, 200, 110, 90, YEL, 8) + T(455, 255, 'extra', 's') + ''.join(rect(530 + i * 40, 230, 36, 60, '#d6d9e0', 4) for i in range(6))
b += carrow(455, 150, 455, 192, RED, 6) + T(455, 128, 'about 1819', 't') + T(220, 340, 'a strip of DNA', 's') + t17(455, 330, 'one extra block slotted in').replace('455', '550')
b += ''.join(moth(80 + i * 90, 450, .45, 0, 0) for i in range(8)) + moth(440, 450, .45, 1, 0)
b = b.replace('', '')
put(N, 'expl.10', title('One extra block in the DNA: the dark moth') + b + T(400, 560, 'the first dark moth among many pale ones', 's'))

# expl.19 computer antenna
def bentw(x, y, k): return wire([(x, y), (x + 40, y - 20 + k), (x + 70, y + 14), (x + 105, y - 22 - k), (x + 135, y + 8)], INK, 6)
scr = rect(70, 90, 430, 300, '#33384f', 22) + rect(90, 110, 390, 260, '#f2f7fb', 8) + rect(250, 392, 70, 36, '#33384f', 4) + rect(190, 428, 190, 16, '#33384f', 6)
rows = ''
for r in range(3):
    for c in range(2):
        x = 115 + c * 190; y = 165 + r * 80
        ok = (r, c) in ((0, 0), (2, 1))
        rows += bentw(x, y, r * 4 + c * 3) + (f'<path d="M{x+145},{y-5} l10,14 l22,-28" fill="none" stroke="#2e8b57" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' if ok else thin(x + 145, y - 12, x + 175, y + 14, RED, 7) + thin(x + 175, y - 12, x + 145, y + 14, RED, 7))
odd = wire([(60, 20), (90, -30), (60, -70), (110, -110), (80, -150), (130, -180)], '#c9ced8', 14).replace('stroke-width="14"', 'stroke-width="10"')
odd = path('M0,60 L-10,0 L25,-30 L-15,-65 L30,-95 L-10,-130', 'none', 9, '#c9ced8') + rect(-30, 60, 60, 24, '#8f8f98', 4)
put(N, 'expl.19', title('A computer tries shapes: most fail, a few pass') + scr + rows + sc(odd, 650, 330, 1.3) + T(650, 140, 'an odd twisted antenna', 's') + t17(285, 480, 'ticked: kept and changed a little; crossed: dropped').replace('285', '300'))
# story.2 two rice fields
left = rect(0, 100, 400, 500, '#e8d9a0', 0).replace('class="o"', 'class="o" style="stroke:none"')
right = rect(400, 100, 400, 500, '#b98a52', 0).replace('class="o"', 'class="o" style="stroke:none"')
flat = ''.join(thin(40 + (k % 9) * 42 + (k // 9) % 2 * 20, 200 + (k // 9) * 56, 110 + (k % 9) * 42 + (k // 9) % 2 * 20, 224 + (k // 9) * 56 + (k % 3) * 4, '#e6c34a', 9) for k in range(54))
tall = ''.join(thin(430 + k * 34, 560, 430 + k * 34 + (k % 3 - 1) * 6, 220, '#5aa83a', 7) + ''.join(el(430 + k * 34 + (k % 3 - 1) * 6 + d * 12, 230 + 10 * abs(d), 14, 5, '#7ab648', -25 * d) for d in (-1, 1)) for k in range(11))
water = rect(400, 500, 400, 100, '#b98a52', 0).replace('class="o"', 'class="o" style="stroke:none"') + ''.join(thin(420 + k * 110, 540, 480 + k * 110, 540, '#cfa56f', 4) for k in range(3))
bund = path('M360,100 L440,100 L420,300 L440,380 L370,420 L390,600 L330,600 L350,420 L380,300Z', '#7a5a3a').replace('', '')
put(N, 'story.2', title('Two fields across a broken bund') + left + right + flat + tall + water + path('M372,100 L424,100 L410,270 L428,340 L398,380 L412,600 L362,600 L352,420 L388,300Z', '#7a5a3a') + T(190, 580, 'rice lying flat', 's') + T(610, 580, 'tall green rice, in water', 's'))

# ================= four forces L4 =================
F = 'sci.forces.four-forces.L4'
FUZ = '<defs><radialGradient id="fz"><stop offset="0" stop-color="#4aa3df" stop-opacity=".85"/><stop offset="1" stop-color="#4aa3df" stop-opacity="0"/></radialGradient><radialGradient id="fg"><stop offset="0" stop-color="#fff3a8" stop-opacity="1"/><stop offset="1" stop-color="#fff3a8" stop-opacity="0"/></radialGradient></defs>'
def door(x, y, lab1, lab2=None, col='#c9ced8'):
    b = rect(x, y, 130, 190, col, 10) + circ(x + 105, y + 100, 7, YEL) + t17(x + 65, y + 90, lab1)
    if lab2: b += t17(x + 65, y + 114, lab2)
    return b
# intro
tab = rect(40, 420, 720, 26, WOOD, 4) + rect(70, 446, 16, 120, BROWN, 3) + rect(714, 446, 16, 120, BROWN, 3)
fall = sc(path('M0,-50 C-22,-50 -26,-16 0,-10 C26,-16 22,-50 0,-50Z', '#e9edf3') + rect(-4, -12, 8, 60, '#e9edf3', 3), 560, 340, 1, 20)
b = ''.join(door(x, 80, l1, l2, c) for x, l1, l2, c in ((60, 'gravity', None, '#bfe3f5'), (220, 'electric,', 'magnetic', '#f8d3cc'), (380, 'strong', None, '#fff3a8'), (540, 'weak', None, '#d6f0c8'))).replace('', '')
put(F, 'intro', title('Pushes you know, four doors behind them') + rect(40, 300, 720, 120, 'none', 0).replace('', '').replace('class="o"', 'style="stroke:none"') + ''.join(door(x, 80, l1, l2, c) for x, l1, l2, c in ((50, 'gravity', None, '#bfe3f5'), (230, 'electric,', 'magnetic', '#f8d3cc'), (410, 'strong', None, '#fff3a8'), (590, 'weak', None, '#d6f0c8'))) + tab + carrow(250, 330, 250, 408, INK, 7) + T(250, 310, 'press down', 's') + fall + carrow(560, 370, 560, 410, INK, 5))
# term.8 / expl.7 ground
def ground_top(cx, cy, s=1):
    b = el(cx, cy, 300 * s, 210 * s, '#7ab648') + el(cx, cy, 250 * s, 170 * s, '#8cc85a') + rect(cx - 25 * s, cy - 90 * s, 50 * s, 180 * s, '#d9c28a', 4) + circ(cx, cy, 7 * s, '#fffdf2')
    return b
put(F, 'term.8', title('A cricket ground, seen from above') + ground_top(400, 320, 1) + carrow(600, 520, 420, 335, INK, 5) + T(600, 560, 'one grain of sand', 's').replace('x="600"', 'x="620"'))
# term.14
mag = rect(80, 240, 190, 90, '#e8593b', 10) + rect(80, 240, 95, 90, BLUE, 10) + T(128, 296, 'N', 't') + T(222, 296, 'S', 't')
bolt = poly([(430, 150), (370, 290), (420, 290), (385, 420), (480, 260), (430, 260), (470, 150)], YEL)
sun = circ(670, 270, 60, YEL) + ''.join(thin(670 + 80 * math.cos(a), 270 + 80 * math.sin(a), 670 + 110 * math.cos(a), 270 + 110 * math.sin(a), '#e0a800', 8) for a in [k * math.pi / 4 for k in range(8)])
put(F, 'term.14', title('Magnet, lightning, sunlight: one family') + rect(40, 150, 250, 270, '#dfe6ee', 8) + mag + bolt + sun + T(165, 450, 'fridge magnet', 's') + T(430, 450, 'lightning', 's') + T(670, 450, 'sunbeam', 's') + '<path d="M150,500 L700,500" stroke="#1f2440" stroke-width="4"/><path d="M165,470 L165,500 M430,470 L430,500 M670,470 L670,500" stroke="#1f2440" stroke-width="4"/>' + T(400, 545, 'electromagnetic force', 't'))
# term.15 table push
put(F, 'term.15', title('A push on the table, a push back') + rect(150, 380, 500, 40, WOOD, 6) + rect(330, 270, 140, 100, '#c9ced8', 10) + carrow(400, 150, 400, 262, RED, 8) + T(540, 200, 'push down', 's') + carrow(520, 470, 520, 428, BLUE, 8).replace('', '') + carrow(400, 470, 400, 430, BLUE, 8).replace('', '') + T(400, 520, 'the table pushes up', 's'))
# term.16 chappal
def zig(x0, x1, y, amp, n, flip=1):
    pts = []
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n; pts.append((round(x, 1), round(y + (amp if k % 2 else -amp) * flip, 1)))
    return pts
sole_pts = zig(120, 680, 260, 22, 22, 1); floor_pts = zig(120, 680, 282, 22, 22, -1)
sole = f'<polygon class="o" points="{" ".join(f"{x},{y}" for x, y in sole_pts)} 680,120 120,120" fill="#7a5a3a"/>'
fl = f'<polygon class="o" points="{" ".join(f"{x},{y}" for x, y in floor_pts)} 680,430 120,430" fill="#b8bfcb"/>'
put(F, 'term.16', title('Grip: tiny bumps catch on tiny bumps') + sole + fl + T(400, 190, 'chappal sole', 't') + T(400, 380, 'floor', 't') + t17(400, 500, 'zoomed in: the bumps lock together, and atoms pull on atoms'))
# term.17 fuzzy atom
b = FUZ + circ(400, 300, 220, 'url(#fz)').replace('class="o"', 'style="stroke:none"') + circ(400, 300, 16, RED) + circ(386, 290, 12, GREY)
for a in (0, 1.0, 2.1, 3.3, 4.4, 5.4): b += f'<circle cx="{400+110*math.cos(a)}" cy="{300+110*math.sin(a)}" r="60" fill="url(#fz)"/>'
put(F, 'term.17', title('An atom: electrons as fuzzy clouds') + b + T(400, 560, 'clouds, not dots on tracks', 's'))
# term.18 helium nucleus
nuc = [(-45, -40, RED, '+'), (45, -40, GREY, ''), (-45, 40, GREY, ''), (45, 40, RED, '+')]
links = ''.join(thin(400 + x1, 300 + y1, 400 + x2, 300 + y2, '#e8a317', 9) for (x1, y1, x2, y2) in ((-45, -40, 45, -40), (-45, 40, 45, 40), (-45, -40, -45, 40), (45, -40, 45, 40), (-45, -40, 45, 40), (45, -40, -45, 40)))
b = links + ''.join(circ(400 + dx, 300 + dy, 34, c) + (T(400 + dx, 312 + dy, p, 't') if p else '') for dx, dy, c, p in nuc)
def zoom(body, cx, cy, k): return f'<g transform="translate({cx} {cy}) scale({k}) translate({-cx} {-cy})">{body}</g>'
put(F, 'term.18', title('Helium nucleus: 2 protons, 2 neutrons') + zoom(b, 400, 300, 1.9) + T(400, 470, 'strong force: the gold links', 's') + swatch_(250, 540, RED, 'proton') + swatch_(450, 540, GREY, 'neutron'))

# term.19 proton with quarks
b = circ(400, 300, 190, '#f8d3cc') + circ(400, 300, 190, 'none').replace('class="o"', 'class="o" style="stroke-dasharray:10 8"') + circ(400, 210, 26, RED) + circ(325, 340, 26, RED) + circ(475, 340, 26, BLUE)
put(F, 'term.19', title('Inside a proton: three smaller dots') + b + T(400, 520, 'a proton opens up: three quarks', 's') + t17(400, 560, 'two up quarks and one down quark'))
# term.20 quarks joined by gluons
def wavy(x1, y1, x2, y2):
    n = 14; a = math.atan2(y2 - y1, x2 - x1); L = math.hypot(x2 - x1, y2 - y1); pts = []
    for k in range(n * 4 + 1):
        t = k / (n * 4); d = 9 * math.sin(2 * math.pi * n * t)
        pts.append((round(x1 + (x2 - x1) * t - math.sin(a) * d, 1), round(y1 + (y2 - y1) * t + math.cos(a) * d, 1)))
    return wire(pts, '#e8a317', 5)
qs = ((400, 180, RED), (250, 420, BLUE), (550, 420, GREEN))
b = wavy(400, 180, 250, 420) + wavy(250, 420, 550, 420) + wavy(550, 420, 400, 180) + ''.join(circ(x, y, 40, c) for x, y, c in qs)
put(F, 'term.20', title('Quarks held together by gluons') + b + T(235, 330, 'gluons', 's', 'end') + leader(240, 322, 320, 300) + T(400, 560, 'three quarks, joined by wavy lines', 's'))
# term.21 beta decay
b = circ(170, 300, 80, GREY) + T(170, 312, 'n', 't') + T(170, 430, 'neutron', 's') + carrow(260, 300, 340, 300, INK, 6) + circ(440, 300, 80, RED) + T(440, 312, 'p', 't') + T(440, 430, 'proton', 's')
b += circ(650, 200, 24, BLUE) + T(650, 207, 'e', 's') + carrow(540, 260, 620, 215, BLUE, 5) + circ(650, 400, 12, '#c9ced8') + carrow(540, 340, 620, 390, INK, 4) + T(650, 440, 'neutrino', 's')
put(F, 'term.21', title('Weak force: a neutron becomes a proton') + b + t17(650, 270, 'electron'))
# term.23 old wood clock
rings = ''.join(circ(250, 320, r, 'none').replace('class="o"', 'class="o" style="stroke-width:3"') for r in (30, 60, 90, 120))
clock = circ(570, 300, 110, '#fffdf2') + ''.join(thin(570 + 90 * math.sin(a), 300 - 90 * math.cos(a), 570 + 100 * math.sin(a), 300 - 100 * math.cos(a), INK, 4) for a in [k * math.pi / 6 for k in range(12)]) + thin(570, 300, 570, 230, INK, 7) + thin(570, 300, 620, 320, INK, 6) + dot(570, 300, 9)
put(F, 'term.23', title('Old wood and a very long time') + circ(250, 320, 150, '#d9a35f') + rings + circ(250, 320, 8, '#8a5a2b') + clock + T(250, 520, 'a piece of old wood', 's') + T(570, 470, 'thousands of years', 's') + carrow(405, 320, 450, 310, INK, 5))
# term.25 spoon fall speed
sp_ = lambda: path('M0,-50 C-22,-50 -26,-16 0,-10 C26,-16 22,-50 0,-50Z', '#e9edf3') + rect(-4, -12, 8, 60, '#e9edf3', 3)
put(F, 'term.25', title('A falling spoon speeds up') + sc(sp_(), 220, 130, 1.2, 20) + carrow(300, 150, 330, 190, RED, 5) + T(400, 170, 'speed: small', 's', 'start') + sc(sp_(), 220, 450, 1.2, 20) + carrow(300, 440, 450, 510, RED, 12) + T(400, 470, 'speed: growing', 's', 'start').replace('', '') + thin(150, 560, 700, 560, '#c9b17a', 8) + t17(180, 290, 'top of the fall').replace('180', '150') + t17(180, 590, 'bottom of the fall').replace('180', '200'))
# term.27 torch beam photons
b = rect(80, 270, 150, 60, '#e8c14a', 12) + poly([(230, 262), (290, 235), (290, 365), (230, 338)], '#c9ced8') + poly([(290, 235), (740, 130), (740, 470), (290, 365)], '#fff3a8').replace('class="o"', 'class="o" style="stroke:none" opacity=".65"')
b += ''.join(circ(330 + k * 62, 300 + ((k % 3) - 1) * 40 * (1 + k * .15), 10, YEL) + thin(330 + k * 62 - 26, 300 + ((k % 3) - 1) * 40 * (1 + k * .15), 330 + k * 62 - 14, 300 + ((k % 3) - 1) * 40 * (1 + k * .15), INK, 3) for k in range(7))
put(F, 'term.27', title('Light: tiny dots streaming from the torch') + b + T(400, 540, 'each dot is a particle of light, a photon', 's'))
# term.30 / expl.16 rivers
def river(x0, y0, x1, y1, w): return f'<path d="M{x0},{y0} C{x0},{(y0+y1)/2} {x1},{(y0+y1)/2} {x1},{y1}" fill="none" stroke="{INK}" stroke-width="{w+8}" stroke-linecap="round"/><path d="M{x0},{y0} C{x0},{(y0+y1)/2} {x1},{(y0+y1)/2} {x1},{y1}" fill="none" stroke="#6fb8e0" stroke-width="{w}" stroke-linecap="round"/>'
put(F, 'term.30', title('Two streams join into one river') + river(250, 540, 400, 300, 40) + river(550, 540, 400, 300, 40) + river(400, 300, 400, 90, 60) + T(200, 580, 'one stream', 's') + T(610, 580, 'another stream', 's') + T(400, 60, '', 's') + t17(540, 200, 'joined: one river'))
th_ = rect(-9, -90, 18, 150, '#fffdf2', 9) + circ(0, 72, 17, RED) + rect(-4, -20, 8, 88, RED, 2)
put(F, 'expl.16', title('At great heat two forces are one') + river(250, 560, 400, 300, 36) + river(550, 560, 400, 300, 36) + river(400, 300, 400, 100, 56) + T(190, 590, 'electromagnetic', 's') + T(610, 590, 'weak', 's') + sc(th_, 640, 190, 1) + t17(640, 290, 'very hot') + t17(550, 250, 'one force'))

# term.32 / expl.1 earth moon
def earth(x, y, r): return circ(x, y, r, '#4aa3df') + path(f'M{x-r*.5},{y-r*.5} q{r*.4},-{r*.3} {r*.7},{r*.1} q-{r*.1},{r*.5} -{r*.5},{r*.4}Z', GREEN).replace('class="o"', 'class="o" style="stroke-width:3"') + path(f'M{x+r*.1},{y+r*.3} q{r*.5},-{r*.1} {r*.6},{r*.3} q-{r*.3},{r*.3} -{r*.6},-{r*.3}Z', GREEN).replace('class="o"', 'class="o" style="stroke-width:3"')
def moon(x, y, r): return circ(x, y, r, '#c9ced8') + circ(x - r * .3, y - r * .2, r * .2, '#aab0bd') + circ(x + r * .35, y + r * .3, r * .15, '#aab0bd')
b = FUZ + earth(130, 330, 100) + moon(670, 330, 40) + circ(400, 330, 55, 'url(#fg)').replace('class="o"', 'style="stroke:none"') + circ(400, 330, 22, '#fff3a8') + T(400, 340, '?', 't') + thin(240, 330, 345, 330, INK, 3).replace('', '') + T(400, 440, 'what is between?', 's')
put(F, 'term.32', title('A question between Earth and Moon') + b)
# term.33 lensing
dots_ = ''.join(f'<path d="M{x},{y0} C{x+10},{y0+170} 400,{300 + (1 if x < 400 else -1) * 0} 400,300" fill="none"/>' for x, y0 in ()) 
b = circ(400, 300, 70, '#14141f') + ''.join(f'<path d="M30,{y} C250,{y} 330,{300+(y-300)*.1} 400,{300+(y-300)*.8 if abs(y-300)>110 else 300+(y-300)*1.2} C470,{300+(y-300)*.1} 550,{y} 770,{y}" fill="none" stroke="#e0a800" stroke-width="5" stroke-linecap="round" opacity=".9"/>' for y in (150, 210, 390, 450)) + circ(70, 300, 14, YEL).replace('', '') + circ(730, 300, 14, YEL).replace('', '')
b = ''.join(f'<path d="M30,{y} C260,{y} 330,{y+(300-y)*.38} 400,{y+(300-y)*.38} C470,{y+(300-y)*.38} 540,{y} 770,{y}" fill="none" stroke="#e0a800" stroke-width="5" stroke-linecap="round"/>' for y in (130, 190, 410, 470)) + circ(400, 300, 62, '#14141f') + circ(400, 300, 62, 'none').replace('class="o"', 'class="o" style="stroke:#fff3a8;stroke-width:3;stroke-dasharray:4 6"')
put(F, 'term.33', wt(400, 52, 'A dark disc bends starlight around it', True) + b + wt(400, 535, 'light from stars curves past it'), '#1b2040')
# term.38 galaxy halo
fastst = ''.join(circ(400 + 235 * math.cos(a), 300 + 140 * math.sin(a), 8, YEL) + carrow(400 + 235 * math.cos(a), 300 + 140 * math.sin(a), 400 + 235 * math.cos(a) - 50 * math.sin(a), 300 + 140 * math.sin(a) + 30 * math.cos(a), '#fff', 3) for a in (0.3, 2.2, 3.5, 5.3))
put(F, 'term.38', wt(400, 52, 'A galaxy, a faint halo, fast stars at the rim', True) + el(400, 300, 330, 230, '#3c3f74').replace('class="o"', 'class="o" style="stroke-dasharray:10 9;stroke:#9aa2ff" opacity=".6"') + el(400, 300, 250, 150, '#6a6fb0') + el(400, 300, 110, 60, '#fff3a8') + fastst + wt(400, 580, 'dashed ring: the faint halo'), '#1b2040')
# term.39 spiral of stars
pts = []
for arm in range(2):
    for k in range(70):
        t = k / 70; a = 5.5 * t + arm * math.pi; r = 30 + 210 * t
        pts.append((400 + r * math.cos(a), 300 + r * .7 * math.sin(a), 4 + 3 * (1 - t)))
b = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#fff3a8" opacity=".9"/>' for x, y, r in pts) + el(400, 300, 38, 26, '#fff3a8')
sx, sy = 400 + 150 * math.cos(1.4 + 0), 300 + 150 * .7 * math.sin(1.4)
b += circ(560, 400, 9, RED) + carrow(640, 480, 575, 412, '#fff', 4) + wt(640, 515, 'the Sun')
put(F, 'term.39', wt(400, 52, 'A spiral galaxy and the Sun\'s place', True) + b.replace('', ''), '#1b2040')

# expl.1 gravity everywhere
mango = el(0, 0, 18, 24, YEL) + path('M0,-24 q8,-12 16,-8', 'none', 4, '#5a8a3a')
b = earth(200, 440, 110) + sc(mango, 200, 250, 1.2) + carrow(200, 282, 200, 322, INK, 6) + T(235, 262, 'mango falls', 's', 'start') + '<circle cx="200" cy="440" r="260" fill="none" stroke="#8f8f98" stroke-width="3" stroke-dasharray="8 8"/>' + moon(430, 300, 34) + T(480, 262, 'the Moon circles Earth', 's', 'start')
tb = rect(500, 470, 270, 20, WOOD, 4) + rect(540, 410, 20, 60, '#7a5a3a', 4).replace('fill="#7a5a3a"', 'fill="#8fd0e8"') + rect(660, 400, 12, 70, '#e8593b', 3) + carrow(560, 440, 650, 440, '#c9ced8', 3) + t17(620, 380, 'bottle and pencil: a faint pull') + t17(620, 405, 'far too weak to notice')
put(F, 'expl.1', title('Gravity pulls mango, Moon, even a pencil') + b + tb)
# expl.2 balance
bal = thin(400, 200, 400, 480, INK, 10) + rect(300, 480, 200, 24, '#8f8f98', 6) + sc(thin(-250, 0, 250, 0, INK, 10) + circ(0, 0, 14, YEL), 400, 200, 1, -8)
comb = sc(rect(-60, -10, 120, 18, '#e8593b', 4) + ''.join(rect(-56 + k * 11, 8, 6, 22, '#e8593b', 2) for k in range(11)), 190, 292, 1, -8)
scraps = ''.join(rect(150 + k * 30, 330 + (k % 2) * 6, 22, 16, '#fffdf2', 2) for k in range(3))
pans = thin(150, 275, 190, 335, INK, 3).replace('', '') + path('M100,330 L270,330 L250,350 L120,350Z', '#c9ced8')
pans2 = path('M540,200 L700,200 L680,220 L560,220Z', '#c9ced8')
put(F, 'expl.2', title('A charged comb beats the whole Earth') + sc(thin(-240, 0, 240, 0, INK, 10) + circ(0, 0, 12, YEL), 400, 230, 1, -4) + thin(400, 230, 400, 480, INK, 10) + rect(300, 480, 200, 24, '#8f8f98', 6)
    + thin(176, 270, 176, 300, INK, 4) + rect(100, 300, 150, 16, '#c9ced8', 4) + sc(rect(-48, -8, 96, 14, '#e8593b', 3) + ''.join(rect(-44 + k * 10, 6, 5, 18, '#e8593b', 2) for k in range(9)), 176, 280, 1, 0).replace('', '') + ''.join(rect(120 + k * 30, 284, 18, 12, '#fffdf2', 2) for k in range(3)).replace('', '') 
    + thin(624, 196, 624, 226, INK, 4) + rect(540, 226, 170, 16, '#c9ced8', 4) + earth(624, 320, 70) + T(176, 370, 'comb + paper scraps', 's') + T(624, 430, 'the whole Earth', 's') + T(400, 560, 'the comb\'s side wins', 's'))

# expl.3 atom and comb
at = circ(180, 300, 20, RED) + sign(180, 300, '+') + ''.join(circ(180 + 100 * math.cos(a), 300 + 100 * math.sin(a), 14, BLUE) + sign(180 + 100 * math.cos(a), 300 + 100 * math.sin(a), '–') for a in (0.5, 2.6, 4.5)) + '<circle cx="180" cy="300" r="100" fill="none" stroke="#8f8f98" stroke-width="3" stroke-dasharray="6 8"/>'
comb2 = rect(470, 240, 200, 26, '#e8593b', 5) + ''.join(rect(476 + k * 14, 266, 8, 34, '#e8593b', 2) for k in range(14)) + ''.join(sign(490 + k * 38, 253, '–') for k in range(5))
sc2 = ''.join(rect(480 + k * 54, 380 + (k % 2) * 8, 28, 18, '#fffdf2', 2) for k in range(4)) + ''.join(carrow(494 + k * 54, 372, 494 + k * 54, 318, INK, 3) for k in range(4))
put(F, 'expl.3', title('Plus and minus: tiny pulls add up') + at + T(180, 450, 'atom: centre is +', 's') + T(180, 482, 'electrons are –', 's') + comb2 + sc2 + T(570, 450, 'comb with extra –', 's') + T(570, 482, 'lifts paper scraps', 's'))
# expl.4 wire compass / magnet coil
comp = circ(200, 300, 75, '#fffdf2') + sc(poly([(0, -58), (12, 0), (-12, 0)], RED) + poly([(0, 58), (12, 0), (-12, 0)], '#c9ced8'), 200, 300, 1, 35)
mg = rect(320, 280, 120, 52, '#e8593b', 6) + rect(320, 280, 60, 52, BLUE, 6)
coil = ''.join(f'<ellipse cx="{x}" cy="300" rx="14" ry="42" fill="none" stroke="{COPPER}" stroke-width="7"/>' for x in range(580, 720, 22))
put(F, 'expl.4', title('Electricity and magnetism are linked') + wire([(50, 170), (350, 170)], INK, 10) + chev(110, 170, 0, RED, 1.3) + chev(200, 170, 0, RED, 1.3) + chev(290, 170, 0, RED, 1.3) + T(200, 130, 'current in the wire', 's') + comp + T(200, 420, 'the needle swings', 's')
    + wire([(566, 300), (566, 190), (780, 190), (780, 300), (726, 300)], INK, 6) + bulb(670, 190, True, .55) + coil + mg + carrow(450, 306, 530, 306, INK, 6) + T(560, 450, 'a moving magnet in a coil:', 's') + T(560, 480, 'the lamp lights', 's'))

# expl.5 zoom from block on table to atoms
def atoms_row(y, x0=380, n=6): return ''.join(f'<circle cx="{x0 + k * 62}" cy="{y}" r="26" fill="url(#fz)"/>' + circ(x0 + k * 62, y, 7, RED) for k in range(n))
blk = rect(60, 210, 150, 90, '#c9ced8', 8) + rect(40, 300, 190, 34, WOOD, 4)
put(F, 'expl.5', title('Why things do not fall through each other') + FUZ + blk + T(130, 270, 'block', 's').replace('', '') + T(135, 372, 'on a table', 's') + thin(230, 270, 330, 250, INK, 3) + thin(230, 330, 330, 360, INK, 3) + rect(330, 150, 440, 350, '#fffaf0', 14) + atoms_row(250) + atoms_row(400) + ''.join(carrow(410 + k * 124, 300, 410 + k * 124, 262, '#e8593b', 5) + carrow(410 + k * 124, 350, 410 + k * 124, 388, '#e8593b', 5) for k in range(3)) + T(550, 535, 'tiny gap: atoms push each other apart', 's') + T(550, 335, '', 's').replace('', ''))
# expl.6 two baskets
def card_(x, y, pic, lab_): return rect(x, y, 120, 110, '#fffaf0', 10) + sc(pic, x + 60, y + 46, .7) + t17(x + 60, y + 100, lab_)
coco = circ(0, 0, 32, '#8a5a2b') + circ(-8, -8, 4, DARK) + circ(8, -8, 4, DARK) + circ(0, 6, 4, DARK)
kite = poly([(0, -40), (30, 0), (0, 50), (-30, 0)], '#e8593b') + thin(0, 50, -10, 90, INK, 3)
band = path('M-40,-10 Q0,-40 40,-10 Q0,30 -40,-10Z', 'none', 7, '#d98a4a')
boat = path('M-45,5 L45,5 L28,35 L-28,35Z', '#8a5a2b') + thin(0, 5, 0, -45, INK, 4) + poly([(0, -45), (35, -5), (0, -5)], '#fffdf2')
magp = rect(-30, -8, 60, 24, '#e8593b', 4) + rect(-30, -8, 30, 24, BLUE, 4) + circ(44, 20, 5, STEEL)
b = rect(60, 340, 300, 190, '#bfe3f5', 16) + T(210, 390, 'gravity', 't') + rect(440, 340, 300, 190, '#f8d3cc', 16) + T(590, 390, 'electromagnetic', 't')
b += card_(40, 90, coco, 'coconut') + card_(180, 90, kite, 'kite') + card_(320, 90, band, 'rubber band') + card_(460, 90, boat, 'boat') + card_(600, 90, magp, 'magnet, pin')
b += carrow(100, 205, 130, 335, INK, 4) + carrow(240, 205, 520, 335, INK, 4) + carrow(380, 205, 560, 335, INK, 4) + carrow(520, 205, 630, 335, INK, 4) + carrow(660, 205, 680, 335, INK, 4)
put(F, 'expl.6', title('Sort the pulls into two baskets') + b + t17(400, 570, 'pushes of air, water and rubber are electromagnetic at the smallest scale'))
# expl.7 cricket ground and zoom
b = ground_top(210, 240, .5) + circ(210, 240, 5, '#fffdf2') + circ(210, 240, 14, 'none').replace('class="o"', 'class="o" style="stroke:#e8593b;stroke-width:3"') + thin(224, 240, 330, 300, INK, 3) + circ(560, 330, 190, '#fffaf0')
b += ''.join(circ(x, y, 34, c) for x, y, c in ((520, 310, RED), (600, 290, RED), (560, 380, GREY), (500, 380, GREY), (620, 370, GREY)))
b += carrow(515, 285, 470, 255, RED, 6).replace('', '') + carrow(610, 262, 640, 220, RED, 6).replace('', '')
put(F, 'expl.7', title('A grain of sand: a crowd of pushing balls') + b + T(210, 400, 'cricket ground, from above', 's') + T(210, 430, 'one grain of sand', 's') + t17(560, 560, 'zoom: red balls push each other apart'))
# expl.8 nucleus with bands + ruler
b = ''
ball = [(-85, -55, RED), (75, -65, GREY), (-70, 65, GREY), (90, 55, RED), (0, 0, RED)]
b = FUZ + ''.join(thin(400 + x1, 270 + y1, 400 + x2, 270 + y2, '#e8a317', 14) for (x1, y1, c1), (x2, y2, c2) in [(ball[i], ball[j]) for i in range(5) for j in range(i + 1, 5)])
b += ''.join(circ(400 + x, 270 + y, 32, c) for x, y, c in ball) + thin(283, 410, 523, 410, INK, 4) + thin(283, 398, 283, 422, INK, 4) + thin(523, 398, 523, 422, INK, 4)
put(F, 'expl.8', title('The strong force reaches only across the nucleus') + b + T(400, 455, 'ruler: as wide as the nucleus', 's') + T(400, 515, 'gold bands tie each ball to its neighbours', 's') + t17(400, 555, 'short thick bands: they do not reach further'))

# expl.11 sun to paddy
sun_ = circ(240, 300, 200, '#f6c744') + circ(240, 300, 140, '#f9d86a').replace('class="o"', 'class="o" style="stroke:none"')
b = sun_ + pd(190, 300, 24, RED) + pd(290, 300, 24, RED) + T(190, 308, 'p', 's').replace('class="s"', 'class="s" style="font-size:18px;stroke:none;fill:#fff"') + T(290, 308, 'p', 's').replace('class="s"', 'class="s" style="font-size:18px;stroke:none;fill:#fff"') + carrow(215, 340, 215, 390, INK, 4).replace('', '')
b += burst(240, 300, 40, 18, 8, '#fff3a8').replace('class="o"', 'class="o" style="stroke-width:3"') + t17(240, 220, 'core: two protons meet') + t17(240, 395, 'one becomes a neutron') + t17(240, 424, '(weak force)')
b += '<path d="M440,300 C520,300 560,330 600,420" fill="none" stroke="#f6c744" stroke-width="12" stroke-linecap="round" stroke-dasharray="2 18"/>' + carrow(560, 360, 600, 430, '#e0a800', 8)
b += rect(480, 470, 300, 100, '#9bd0e8', 6) + ''.join(thin(500 + k * 28, 520, 500 + k * 28 + (k % 3 - 1) * 5, 440, '#5aa83a', 6) + el(500 + k * 28 + (k % 3 - 1) * 5, 440, 5, 12, '#7ab648', 0) for k in range(10)) + T(630, 595, 'light reaches a green paddy field', 's').replace('y="595"', 'y="592"')
put(F, 'expl.11', title('Weak force in the Sun, light to the rice') + b)
# expl.14 magnet and filings
bar = rect(300, 400, 200, 60, '#e8593b', 8) + rect(300, 400, 100, 60, BLUE, 8) + T(350, 440, 'N', 't') + T(450, 440, 'S', 't')
paper = rect(120, 330, 560, 26, '#fffdf2', 4)
lines_ = ''
for k, h in enumerate((70, 110, 150, 190)):
    lines_ += f'<path d="M{400-100-k*28},325 C{400-100-k*28-40},{325-h*1.2} {400+100+k*28+40},{325-h*1.2} {400+100+k*28},325" fill="none" stroke="#6b6b73" stroke-width="5" stroke-dasharray="3 6" stroke-linecap="round"/>'
fil = ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#3a3a44"/>' for x, y in ((360, 320), (440, 321), (330, 318), (470, 319), (400, 322), (300, 322), (500, 322)))
pin = thin(180, 270, 180, 322, STEEL, 6) + circ(180, 262, 9, RED)
put(F, 'expl.14', title('Iron filings show the magnetic field') + lines_ + paper + fil + bar + pin + T(180, 235, 'pin on a line', 's').replace('x="180"', 'x="190"') + T(400, 520, 'bar magnet under the paper', 's') + t17(690, 215, 'filings line up')+t17(690, 240, 'in curves'))
# expl.18 jigsaw
pz1 = path('M100,150 L330,150 L330,250 Q370,250 370,290 Q370,330 330,330 L330,450 L100,450Z', '#bfe3f5') + ''.join(circ(150 + (k % 3) * 60, 220 + (k // 3) * 70, 12, '#4aa3df') for k in range(6)) + t17(215, 410, 'quantum physics')
pz2 = path('M470,150 L700,150 L700,450 L470,450 L470,330 Q510,330 510,290 Q510,250 470,250Z', '#f8d3cc') + ''.join(f'<path d="M{490+k*30},{190+k*40} q30,-20 60,0" fill="none" stroke="#e8593b" stroke-width="5"/>' for k in range(5)) + t17(590, 410, 'general relativity')
put(F, 'expl.18', title('Two beautiful pieces that do not fit') + pz1 + pz2 + sc(T(0, 0, '?', 't').replace('class="t"', 'class="t" style="font-size:64px"'), 410, 310) + T(400, 520, 'the edges do not match yet', 's'))
# story.2 gecko toe zoom
toe = path('M250,60 C170,60 120,150 160,230 C190,290 310,290 340,230 C380,150 330,60 250,60Z', '#9bc47a').replace('', '')
hairs = ''.join(thin(130 + k * 22, 250, 130 + k * 22, 330, '#5a8a3a', 4) + thin(130 + k * 22, 330, 124 + k * 22, 352, '#5a8a3a', 2.5) + thin(130 + k * 22, 330, 136 + k * 22, 352, '#5a8a3a', 2.5) for k in range(0, 15))
put(F, 'story.2', title('A gecko\'s toe: rows of tiny hairs') + rect(80, 140, 640, 80, '#9bc47a', 24).replace('', '') + rect(80, 140, 640, 90, '#9bc47a', 24) + hairs + rect(60, 358, 680, 70, '#e8e0cc', 4) + T(400, 480, 'ceiling paint', 's').replace('', '') + T(400, 590, 'split tips nearly touch the paint', 's') + T(400, 120, 'toe pad', 's') + T(700, 300, 'hairs', 's'))

if __name__ == '__main__' and len(sys.argv) > 1:
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, svg in out.items():
        open(os.path.join(sys.argv[1], name + '.svg'), 'w').write(svg)
    print(len(out), 'svgs written to', sys.argv[1])

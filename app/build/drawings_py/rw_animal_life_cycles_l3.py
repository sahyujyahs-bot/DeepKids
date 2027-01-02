"""Drawings for sci.animals.animal-life-cycles.L3: python3 rw_animal_life_cycles_l3.py <out folder>"""
import io, math, os, sys, contextlib
OUT = sys.argv[1]; sys.argv = [sys.argv[0], '/tmp/_alc_unused']; os.makedirs(sys.argv[1], exist_ok=True)
with contextlib.redirect_stdout(io.StringIO()):
    from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, curve, leaf, hopper, caterpillar
    from l45_h4 import rect, path, thin, dashed, tube
    from l5_two_strands import big, TEAL
os.makedirs(OUT, exist_ok=True)
SKIN, SHELL, YOLK, WHITE, BROWN, RED = '#b5774a', '#f6dfbd', '#f7b733', '#fdfaf0', '#a8612b', '#d63a2a'
WATER, GLASS, GREEN, TAD, WOOD = '#a9d5f2', '#e6f2f8', '#6fb04a', '#4f4a3a', '#8a5a33'
def save(k, b): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
def t(x, y, s, n=25, c=INK, a='middle'): return big(x, y, s, n, c, a)
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2) + dot(x2, y2, 5)
def red(x1, y1, x2, y2, w=6):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d, r: (x2 - r * math.cos(a + d), y2 - r * math.sin(a + d))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2 - 8 * math.cos(a)}" y2="{y2 - 8 * math.sin(a)}" stroke="{RED}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{x2},{y2} {p(.45, 24)[0]},{p(.45, 24)[1]} {p(-.45, 24)[0]},{p(-.45, 24)[1]}" fill="{RED}"/>'
def ring(cx, cy, r, d0, d1, ry=None):
    ry = ry or r; f = lambda d: (cx + r * math.sin(math.radians(d)), cy - ry * math.cos(math.radians(d)))
    (x0, y0), (x1, y1), (x2, y2) = f(d0), f(d1 - 6), f(d1)
    return f'<path d="M{x0},{y0} A{r},{ry} 0 0 1 {x1},{y1}" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>' + red(x1, y1, x2, y2)

# ---- animals, drawn around (0, 0)
def hen():
    b = line([(-8, 62), (-8, 98), (-22, 104)], 5, 'stroke="#d98a2b"') + line([(-8, 98), (8, 104)], 5, 'stroke="#d98a2b"') + line([(20, 62), (20, 98), (6, 104)], 5, 'stroke="#d98a2b"') + line([(20, 98), (36, 104)], 5, 'stroke="#d98a2b"')
    b += path('M-55,10 C-100,-10 -105,-60 -96,-88 C-76,-70 -66,-60 -52,-48 C-58,-66 -56,-84 -48,-96 C-36,-70 -30,-50 -20,-24 Z', '#7a4220')
    b += ''.join(circ(x, y, 11, RED) for x, y in ((50, -94), (64, -100), (78, -93)))
    b += path('M-62,0 C-50,-30 10,-10 36,-62 C44,-92 86,-92 88,-58 C90,-20 80,10 62,36 C36,76 -40,76 -62,0 Z', BROWN)
    return b + path('M-36,8 C-20,-14 20,-6 34,14 C20,42 -20,42 -36,8 Z', '#8c4c20') + poly([(86, -66), (112, -54), (86, -46)], '#f2b134') + el(84, -32, 7, 13, RED) + dot(68, -66, 6)
def chick(wet=False):
    c = '#e3b94a' if wet else '#ffd84d'; b = line([(-6, 34), (-6, 56), (-16, 60)], 4, 'stroke="#d98a2b"') + line([(12, 34), (12, 56), (2, 60)], 4, 'stroke="#d98a2b"')
    b += el(0, 10, 40, 30, c) + circ(30, -24, 23, c) + poly([(50, -28), (68, -20), (50, -14)], '#f2912f') + dot(36, -28, 4.5) + el(-8, 10, 19, 13, '#eebd35', 10)
    return b + (''.join(thin(x, y, x - 7, y + 9, '#8f6a1d', 3) for x, y in ((-20, -8), (0, -14), (18, 30), (-26, 24), (22, -38))) if wet else '')
def egg(f=SHELL): return path('M0,-52 C26,-52 42,-20 42,10 C42,38 22,54 0,54 C-22,54 -42,38 -42,10 C-42,-20 -26,-52 0,-52 Z', f, None, None, 'vector-effect="non-scaling-stroke"')
def shape(w, h, f, rot=180):  # an egg, round end up when rot is 180
    return f'<g transform="rotate({rot}) scale({w / 84} {h / 106})">{egg(f)}</g>'
def tadpole(back=0, front=0, tail=1.0, gills=False):
    n = 150 * tail; b = path(f'M-20,-16 C-60,-34 {-40 - n * .7},-30 {-40 - n},0 C{-40 - n * .7},30 -60,34 -20,16 Z', '#8a8266')
    if back: b += line([(-32, 18), (-56, 44 * back), (-26, 62 * back), (-44, 76 * back)], 9) + line([(-14, 24), (-34, 52 * back), (-4, 68 * back), (-20, 82 * back)], 9)
    if front: b += line([(24, 26), (18, 52), (38, 62)], 8)
    if gills: b += ''.join(line([(12, -24), (2 - k * 13, -52 - 5 * (2 - k))], 5, f'stroke="{RED}"') + line([(8 - k * 7, -40), (-6 - k * 9, -42)], 4, f'stroke="{RED}"') for k in (0, 1, 2))
    return b + el(6, 0, 46, 33, TAD) + circ(32, -9, 7, '#fff') + dot(33, -9, 3.5)
def frog(tail=0, c='#6fae45'):
    b = path(f'M-60,14 C-80,4 {-70 - 70 * tail},10 {-80 - 70 * tail},30 C-80,38 -70,38 -50,34 Z', c) if tail else ''
    b += path('M-66,30 C-64,-16 -14,-52 30,-54 C66,-58 94,-36 92,-16 C90,0 62,8 52,18 C40,40 -40,48 -66,30 Z', c)
    b += path('M40,14 C60,10 76,4 86,-4 C74,22 52,40 14,40 Z', '#e6edb0', 3)
    b += line([(40, 16), (48, 46), (74, 50)], 12) + line([(40, 16), (48, 46), (74, 50)], 6, f'stroke="{c}"')
    b += el(-34, 20, 36, 22, c, -18) + line([(-50, 36), (-4, 46), (-44, 52), (0, 54)], 12) + line([(-50, 36), (-4, 46), (-44, 52), (0, 54)], 6, f'stroke="{c}"')
    return b + circ(52, -52, 15, c) + circ(54, -54, 8, '#fff') + dot(55, -54, 4) + line([(62, -14), (90, -16)], 3.5)
def spawn(n=9):
    b = ''
    for k in range(n):
        a = k * 2.4; r = 15 * math.sqrt(k); x, y = r * math.cos(a) * 1.35, r * math.sin(a); b += circ(round(x, 1), round(y, 1), 19, '#dcecf5') + dot(round(x, 1), round(y, 1), 6)
    return b
def lime():  # a lime butterfly: black wings with yellow spots, a red spot on each back wing
    b = ''
    for s in (-1, 1):
        w = path('M4,-8 C30,-70 86,-86 104,-72 C108,-40 74,-6 6,4 Z', '#2c2a2a') + path('M4,2 C40,-6 74,10 70,42 C58,66 22,58 5,16 Z', '#2c2a2a')
        w += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{q}" fill="#f7e27a" transform="rotate({o} {x} {y})"/>' for x, y, r, q, o in ((38, -36, 14, 7, -45), (62, -52, 9, 6, -40), (84, -62, 7, 5, 0), (92, -46, 5, 4, 0), (76, -32, 6, 4, 0), (54, -18, 8, 5, 0), (34, 16, 14, 8, 20), (58, 20, 5, 4, 0), (58, 36, 5, 4, 0), (42, 46, 5, 4, 0)))
        b += f'<g transform="scale({s} 1)">{w}<circle cx="22" cy="28" r="5" fill="#d8452e"/></g>'
    return b + el(0, 4, 7, 36, '#3b3330') + line([(-2, -32), (-20, -66)], 3) + line([(2, -32), (20, -66)], 3)
def lime_side(): return f'<g transform="scale(.8)">{lime()}</g>'
def chrys(stem=True, f='#8cc152'):  # fixed to an upright stem: tail on a pad, a belt of silk, head up
    b = line([(-6, 104), (-6, -112)], 12, f'stroke="{WOOD}"') if stem else ''
    b += path('M0,74 C34,50 52,8 44,-26 L48,-62 L30,-52 L16,-64 C6,-30 4,10 0,74 Z', f) + ''.join(line([(3, y), (x, y - 8)], 2.5) for y, x in ((48, 20), (28, 34), (8, 44)))
    return b + (path('M-12,-4 Q30,-26 46,-18', 'none', 3, '#ffffff') + path('M-12,-2 Q30,-23 46,-15', 'none', 1.5) if stem else '')
def cater(col='#7cbf4a', head='#5f9a38'): return caterpillar(0, 0, 1, col, head)
def dropping(): return caterpillar(0, 0, 1, '#6b4a34', '#4a3224') + ''.join(f'<circle cx="{x}" cy="-4" r="11" fill="#f4efe2"/>' for x in (-20, 0)) + f'<circle cx="60" cy="-5" r="6" fill="#f4efe2"/>'
def wriggler(): return line([(0, 0), (6, 24), (0, 50), (5, 74)], 9, 'stroke="#5d5346"') + circ(6, 88, 12, '#5d5346') + ''.join(thin(3 - 12, y, 3 + 14, y, INK, 2) for y in (16, 32, 48, 64)) + line([(0, 0), (-12, -16)], 5)
def tumbler(): return f'<path d="M0,0 C34,0 40,40 14,56" fill="none" stroke="{INK}" stroke-width="15" stroke-linecap="round"/><path d="M0,0 C34,0 40,40 14,56" fill="none" stroke="#7d6c58" stroke-width="9" stroke-linecap="round"/>' + circ(-4, 6, 20, '#7d6c58') + dot(-12, 4, 4) + line([(-4, -14), (-10, -28)], 4)
def mosq(): return el(-10, -24, 46, 10, '#dfe9ee', -28) + el(0, 0, 40, 8, '#5d5346', 18) + circ(-30, -14, 12, '#5d5346') + line([(-40, -10), (-66, 12)], 3) + ''.join(line([(x, 0), (x + d, 24), (x + d * 1.5, 52)], 3) for x, d in ((-22, -12), (-12, 6), (-4, 22)))
def grub(): return ''.join(circ(round(34 * math.cos(a), 1), round(30 * math.sin(a), 1), 17, '#f3e6c4') for a in [2.5 + k * .62 for k in range(7)]) + circ(-26, -28 + 46, 13, '#b86a2c')
def beetle(): return ''.join(line([(0, y), (s * 42, y + d)], 4) for s in (-1, 1) for y, d in ((-18, -14), (0, 4), (18, 20))) + el(0, 8, 30, 38, '#5a3420') + line([(0, -22), (0, 46)], 3) + el(0, -32, 20, 14, '#3f2417') + line([(0, -44), (4, -66)], 6)
def bee(): return el(-6, -26, 26, 12, '#e3eef4', -35) + el(12, -26, 24, 11, '#e3eef4', -10) + el(0, 0, 38, 22, '#f2b632') + ''.join(line([(x, -19), (x, 19)], 8) for x in (-16, 0, 16)) + circ(-42, -2, 15, '#6b4a2a') + line([(-50, -14), (-62, -28)], 3) + dot(-48, -4, 3)
def pupa_pale(): return el(0, 0, 24, 44, '#f0dfb6') + ''.join(line([(-20, y), (20, y)], 2.5) for y in (8, 20, 32)) + path('M-20,-14 Q0,10 20,-14', 'none', 3) + dot(-9, -26, 3.5) + dot(9, -26, 3.5)

# ---- things
def hand(x, y, rot=0, s=1, col='#e8862e'):  # comes in from the left, fingers pointing right
    b = rect(-150, -26, 74, 52, col, 6) + rect(-82, -19, 40, 38, SKIN, 8) + rect(-50, -28, 56, 56, SKIN, 20)
    b += ''.join(rect(-4, -28 + k * 14, 46 - abs(k - 1) * 5, 14, SKIN, 7) for k in range(4)) + rect(-30, -44, 50, 17, SKIN, 8)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'
def flip(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{body}</g>'
def glass(x, y, w, h, level, col=WATER):  # x, y: middle of the bottom
    top, lv = y - h, y - h * level; b = f'<path d="M{x-w/2},{top} L{x-w/2+14},{y} L{x+w/2-14},{y} L{x+w/2},{top} Z" fill="{GLASS}"/>'
    if level: k = 14 * level; b += f'<path d="M{x-w/2+14-k},{lv} L{x-w/2+14},{y} L{x+w/2-14},{y} L{x+w/2-14+k},{lv} Z" fill="{col}"/>'
    return b
def rim(x, y, w, h): return path(f'M{x-w/2},{y-h} L{x-w/2+14},{y} L{x+w/2-14},{y} L{x+w/2},{y-h}') + f'<ellipse class="o n" cx="{x}" cy="{y-h}" rx="{w/2}" ry="12"/>'
def mag(x, y, r=60, rot=45):
    a = math.radians(rot); return f'<line x1="{x + r * math.cos(a)}" y1="{y + r * math.sin(a)}" x2="{x + (r + 80) * math.cos(a)}" y2="{y + (r + 80) * math.sin(a)}" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><line x1="{x + r * math.cos(a)}" y1="{y + r * math.sin(a)}" x2="{x + (r + 80) * math.cos(a)}" y2="{y + (r + 80) * math.sin(a)}" stroke="{WOOD}" stroke-width="10" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="{r}" fill="#dff0fa" fill-opacity=".45" stroke="{INK}" stroke-width="7"/>'
def ruler(x, y, cm, px=40):
    b = rect(x - 10, y, cm * px + 20, 44, '#f5c75a', 4)
    for k in range(cm * 2 + 1): b += thin(x + k * px / 2, y, x + k * px / 2, y + (16 if k % 2 == 0 else 9), INK, 2.5)
    return b + ''.join(t(x + k * px, y + 38, str(k), 23) for k in range(cm + 1))
def table(y=440): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="#dcc193"/>' + thin(0, y, 800, y, INK, 4)
def plant(x, y, f=GREEN, n=7, pot=True):
    b = line([(x, y), (x, y - 150)], 7, 'stroke="#5b7d35"') + leaf(x, y - 170, 14, 34, 0, f)
    for k in range(n // 2): b += leaf(x - 42, y - 50 - k * 38, 38, 13, 25, f) + leaf(x + 42, y - 50 - k * 38, 38, 13, -25, f)
    return b + (poly([(x - 56, y - 8), (x + 56, y - 8), (x + 42, y + 74), (x - 42, y + 74)], '#c9653b') if pot else '')
def pencil(x, y, rot=-40): return f'<g transform="translate({x} {y}) rotate({rot})">' + poly([(0, 0), (22, -9), (22, 9)], '#f6e0b8') + rect(22, -9, 92, 18, '#f5c542', 2) + rect(112, -9, 16, 18, '#e58a9a', 2) + dot(3, 0, 3) + '</g>'
def girl(x, y, arms, s=1, wrap_=False, legs=True):  # feet at y
    b = ''
    if legs: b += rect(-26, -110, 22, 104, '#4f83c9', 6) + rect(4, -110, 22, 104, '#4f83c9', 6) + el(-18, -3, 20, 9, '#6b3f22') + el(18, -3, 20, 9, '#6b3f22')
    b += line([(-30, -262), (-48, -210), (-44, -170)], 16)
    for (x1, y1), (x2, y2) in arms: b += tube(f'M{-30 if x1 < 0 else 30},-196 L{x1},{y1} L{x2},{y2}', 15, '#e8862e') + circ(x2, y2, 11, SKIN)
    if not wrap_: b += rect(-36, -212, 72, 112, '#e8862e', 18)
    b += rect(-10, -232, 20, 26, SKIN, 4) + circ(0, -264, 42, SKIN) + path('M-43,-262 C-46,-322 46,-322 43,-262 C30,-292 -10,-296 -43,-262 Z', '#2a2030')
    return f'<g transform="translate({x} {y}) scale({s})">{b}' + dot(-14, -262, 4.5) + dot(14, -262, 4.5) + line([(-12, -244), (0, -239), (12, -244)], 3.5) + '</g>'

# ==== intro and cards
def plate(x, y, s=1, spot=True, cords=True):
    b = el(x, y, 250 * s, 118 * s, '#eceef2') + el(x, y - 4, 200 * s, 88 * s, '#fbfbfd') + path(f'M{x-150*s},{y} C{x-150*s},{y-70*s} {x-30*s},{y-66*s} {x+30*s},{y-62*s} C{x+120*s},{y-60*s} {x+160*s},{y-10*s} {x+130*s},{y+28*s} C{x+60*s},{y+70*s} {x-130*s},{y+66*s} {x-150*s},{y} Z', '#f3f1dd', 3)
    if cords: b += ''.join(f'<path d="M{x + d * 58 * s},{y} q{d*9*s},{-10*s} {d*18*s},0 t{d*18*s},0 t{d*18*s},0" fill="none" stroke="#ffffff" stroke-width="{9*s}"/><path d="M{x + d * 58 * s},{y} q{d*9*s},{-10*s} {d*18*s},0 t{d*18*s},0 t{d*18*s},0" fill="none" stroke="#9a937a" stroke-width="{2.5*s}"/>' for d in (-1, 1))
    return b + el(x, y - 6 * s, 60 * s, 48 * s, YOLK) + (f'<circle cx="{x - 14 * s}" cy="{y - 24 * s}" r="{7 * s}" fill="#fff3c9" stroke="#b98a1e" stroke-width="2"/>' if spot else '')
save('hook', table(300) + plate(300, 400, 1) + g(chick(), 655, 330, 1.5) + t(690, 220, '?', 90, RED) + path('M70,500 L92,478 L110,500 L130,476 L150,500 C152,540 70,540 70,500 Z', SHELL) + t(300, 250, 'yolk, white, and no chick', 30) + t(648, 470, 'So where does', 27) + t(648, 504, 'a chick come from?', 27))

def boxname(x, y, a, sub=None): return t(x, y, a, 30) + (t(x, y + 30, sub, 24, TEAL) if sub else '')
save('expl.0', g(shape(84, 106, SHELL, 0), 400, 120, 1.1) + boxname(400, 215, 'egg', 'stage 1') + g(chick(), 620, 380, 1.3) + boxname(620, 500, 'chick', 'stage 2') + g(hen(), 180, 350, 1.05) + boxname(180, 500, 'hen (adult)', 'stage 3')
     + ring(400, 330, 225, 24, 74) + ring(400, 330, 225, 148, 212, 205) + ring(400, 330, 225, 306, 336))
def row(y, name):
    return t(30 if y < 200 else 200, y - 92, name, 25, TEAL, 'start') + g(shape(84, 106, SHELL, 0), 150, y, .9) + red(215, y, 300, y) + g(chick(), 380, y, 1.15) + red(460, y, 545, y) + g(hen(), 640, y, .85)
save('expl.0.0', row(140, 'The mother') + row(430, 'Her daughter') + f'<path d="M640,240 C640,300 150,270 150,350" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 10"/>' + red(150, 345, 150, 372) + t(420, 246, 'she lays an egg', 25) + t(150, 515, 'egg', 25) + t(380, 535, 'chick', 25) + t(640, 560, 'hen', 25))

def cut_egg(x, y, s, body='', pocket=True):
    b = f'<g transform="translate({x} {y}) scale({s})">' + shape(260, 330, SHELL) + shape(232, 302, WHITE) + shape(222, 292, WHITE)
    if pocket: b += path('M-88,-96 C-70,-142 -34,-153 0,-153 C34,-153 70,-142 88,-96 Q0,-72 -88,-96 Z', '#d9edf8', 3)
    return b + body + '</g>'
cords = ''.join(f'<path d="M0,{d * 62 + 14} q-12,{d*9} 0,{d*18} t0,{d*18} t0,{d*15}" fill="none" stroke="#9a937a" stroke-width="6"/>' for d in (-1, 1))
inside = cords + circ(0, 14, 64, YOLK) + f'<circle cx="0" cy="-30" r="9" fill="#fff6d6" stroke="#a87b14" stroke-width="2.5"/>'
save('expl.1', cut_egg(400, 300, 1.55, inside) + ptr(208, 110, 276, 142) + t(20, 84, 'two thin skins', 26, INK, 'start') + t(20, 114, 'under the shell', 24, INK, 'start')
     + ptr(600, 90, 440, 112) + t(610, 84, 'air pocket', 27, INK, 'start') + t(610, 112, '(round end)', 24, INK, 'start')
     + ptr(630, 232, 405, 254) + t(640, 232, 'pale spot', 27, INK, 'start') + ptr(630, 345, 470, 335) + t(640, 354, 'yolk', 27, INK, 'start')
     + ptr(630, 470, 520, 440) + t(640, 480, 'white', 27, INK, 'start') + ptr(170, 420, 394, 446) + t(160, 414, 'twisted', 27, INK, 'end') + t(160, 442, 'cord', 27, INK, 'end')
     + ptr(160, 290, 207, 290) + t(150, 298, 'shell', 27, INK, 'end'))
holes = ''
save('expl.1.0', rect(-20, 230, 840, 130, SHELL, 0) + rect(-20, 360, 840, 14, '#fff', 0) + rect(-20, 378, 840, 14, '#fff', 0) + f'<rect x="0" y="394" width="800" height="206" fill="{WHITE}"/>'
     + ''.join(f'<path d="M{x-13},228 C{x-4},280 {x-8},320 {x-9},362 L{x+9},362 C{x+8},320 {x+4},280 {x+13},228 Z" fill="#8fc6e6" stroke="{INK}" stroke-width="3"/>' for x in (110, 300, 500, 690))
     + ''.join(f'<path d="M{x-9},362 L{x+9},362" stroke="#8fc6e6" stroke-width="5"/>' for x in (110, 300, 500, 690))
     + ''.join(f'<line x1="{x}" y1="120" x2="{x}" y2="206" stroke="#1f78b4" stroke-width="7"/><polygon points="{x-14},204 {x+14},204 {x},228" fill="#1f78b4"/>' for x in (110, 500)) + ''.join(red(x, 222, x, 130, 7) for x in (300, 690))
     + t(110, 102, 'fresh air in', 25, '#1f78b4') + t(500, 102, 'fresh air in', 25, '#1f78b4') + t(300, 102, 'used air out', 25, RED) + t(690, 102, 'used air out', 25, RED)
     + t(400, 50, 'outside the egg', 28) + t(205, 305, 'shell', 27) + t(400, 305, 'tiny hole', 24) + thin(455, 297, 488, 290) + thin(345, 297, 312, 290) + t(400, 440, 'two thin skins', 26) + thin(300, 430, 270, 385) + t(400, 540, 'inside the egg', 28))

def nest(x, y, w=150): return path(f'M{x-w},{y-20} C{x-w+20},{y+60} {x+w-20},{y+60} {x+w},{y-20} Q{x},{y+14} {x-w},{y-20} Z', '#c79a55') + ''.join(thin(x - w + 24 + k * 34, y - 4 + (k % 3) * 9, x - w + 64 + k * 34, y + 14 - (k % 2) * 12, '#7d5a26', 3) for k in range(int(w / 20)))
save('expl.2', ''.join(g(shape(84, 106, SHELL, 90), x, 408, .75) for x in (130, 215, 300)) + f'<clipPath id="h"><rect x="0" y="0" width="460" height="420"/></clipPath><g clip-path="url(#h)">{g(hen(), 205, 300, 1.75)}</g>' + nest(215, 430, 190)
     + cut_egg(620, 300, 1.0, inside) + ptr(620, 92, 620, 266) + t(620, 78, 'a chick can start here', 26) + t(215, 530, 'the hen keeps her eggs warm', 27) + t(620, 530, 'one egg, cut open', 27))
def embryo(s, full=False):
    if s == 0: return inside
    return circ(0, 60 if s > .4 else 20, 64 if s < .4 else 58 if s < .9 else 24, YOLK) + ''
def tiny(s): return f'<g transform="scale({s})">' + path('M-10,40 C-52,34 -56,-30 -14,-44 C14,-52 34,-34 26,-14 C10,0 22,26 -10,40 Z', '#f0a79c') + circ(8, -24, 10, '#3b3b55') + '</g>'
def five(x, day, body, name): return cut_egg(x, 260, .62, body) + t(x, 400, day, 30, TEAL) + t(x, 434, name, 24)
veins = ''.join(f'<path d="M0,0 Q{18*math.cos(a)-8},{18*math.sin(a)} {58*math.cos(a)},{58*math.sin(a)}" fill="none" stroke="{RED}" stroke-width="3" transform="translate(0 14)"/>' for a in [k * 1.05 for k in range(6)])
curled = lambda f: path('M-30,92 C-92,60 -86,-34 -28,-60 C10,-82 64,-62 62,-26 C60,4 30,8 36,34 C44,70 10,104 -30,92 Z', f) + poly([(60, -40), (88, -24), (58, -14)], '#f2912f') + dot(34, -34, 8) + path('M-52,0 C-20,-14 10,10 2,50 C-30,56 -56,36 -52,0 Z', '#e8b63a', 3) + line([(6, 88), (40, 96), (60, 84)], 5, 'stroke="#d98a2b"')
save('expl.2.0', five(105, 'day 1', inside, 'only a spot') + five(302, 'day 5', circ(0, 14, 66, YOLK) + veins + f'<g transform="translate(0 6)">{tiny(.62)}</g>', 'tiny embryo')
     + five(500, 'day 14', circ(26, 84, 42, YOLK) + f'<g transform="translate(-10 -14) scale(.85)">{curled("#f3d878")}</g>', 'feathers')
     + five(697, 'day 20', circ(40, 104, 20, YOLK) + f'<g transform="translate(-4 -2) scale(1.2)">{curled("#ffd84d")}</g>', 'nearly full')
     + ''.join(red(x - 12, 260, x + 22, 260) for x in (200, 396, 594)) + t(400, 80, 'The chick gets bigger, the yolk gets smaller', 30) + circ(190, 520, 14, YOLK) + t(215, 528, 'yolk', 25, INK, 'start') + line([(330, 520), (365, 520)], 5, f'stroke="{RED}"') + t(378, 528, 'tubes of blood over the yolk', 25, INK, 'start'))
half = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})">' + path('M-44,0 L-26,-18 L-10,2 L8,-18 L26,2 L44,-16 C46,40 24,58 0,58 C-24,58 -46,40 -44,0 Z', SHELL) + '</g>'
save('expl.2.1', g(shape(84, 106, SHELL), 100, 260, 1.35) + line([(66, 224), (84, 244), (96, 222), (112, 246), (136, 226)], 4) + g(chick(True), 285, 235, 1.1) + half(290, 300, 1.25) + g(chick(), 480, 268, 1.2) + g(hen(), 672, 236, .95)
     + ''.join(red(x - 14, 260, x + 18, 260) for x in (186, 384, 578)) + t(100, 400, 'day 21:', 25) + t(100, 430, 'a crack', 25) + t(287, 400, 'out, and', 25) + t(287, 430, 'still wet', 25) + t(480, 400, 'dry after', 25) + t(480, 430, 'a few hours', 25) + t(685, 400, 'hen, about', 25) + t(685, 430, '5 months old', 25) + t(400, 520, 'two legs, two wings, a beak: the same shape all along', 27, TEAL))

def pond(x, y, rx, ry): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{WATER}"/>'
save('expl.3', pond(400, 95, 88, 62) + g(spawn(), 400, 92, 1) + t(520, 100, 'frogspawn', 27, INK, 'start') + pond(640, 250, 120, 58) + g(tadpole(gills=True), 672, 256, .8) + t(640, 338, 'tadpole', 27)
     + pond(560, 450, 120, 66) + g(tadpole(1), 590, 436, .8) + t(560, 546, 'tadpole with back legs', 25) + g(frog(1), 250, 440, .85) + t(240, 546, 'froglet, still some tail', 25) + g(frog(), 130, 245, 1) + t(130, 335, 'frog', 27)
     + red(498, 128, 560, 190) + red(640, 352, 618, 384) + red(432, 450, 340, 450) + red(190, 392, 160, 350) + red(190, 170, 300, 108) + t(400, 290, 'metamorphosis:', 27, TEAL) + t(400, 322, 'the body is rebuilt', 25, TEAL))
rows = [('lives', 'in water', 'on land and in water'), ('breathes', 'with gills', 'with lungs'), ('moves', 'swims with a tail', 'hops on four legs'), ('eats', 'green slime, plants', 'insects')]
save('expl.3.0', rect(20, 20, 760, 560, '#fffdf6', 14) + g(tadpole(), 350, 105, .8) + g(frog(), 615, 105, .85) + t(335, 190, 'tadpole', 30) + t(620, 190, 'frog', 30) + ''.join(thin(20, 210 + k * 92, 780, 210 + k * 92, '#b9ad90', 3) + t(40, 266 + k * 92, a, 27, TEAL, 'start') + t(335, 266 + k * 92, b, 26) + t(620, 266 + k * 92, c, 26) for k, (a, b, c) in enumerate(rows)) + thin(200, 20, 200, 580, '#b9ad90', 3) + thin(468, 20, 468, 580, '#b9ad90', 3))
def tl(y, n, a): return g(tadpole(1, 1, n), 560, y, 1.05) + t(40, y + 8, a, 28, INK, 'start')
save('expl.4', tl(110, 1, 'a long tail') + tl(300, .55, 'a shorter tail') + tl(490, .12, 'only a stub') + red(140, 150, 140, 262) + red(140, 340, 140, 452) + t(165, 212, 'some days later', 24, TEAL, 'start') + t(165, 402, 'some days later', 24, TEAL, 'start'))
def bars(x, vals, head, c):
    b = t(x + 165, 60, head, 27) + thin(x, 460, x + 340, 460, INK, 4) + thin(x, 110, x, 460, INK, 4)
    for k, v in enumerate(vals):
        b += (rect(x + 22 + k * 80, 460 - v * 17, 54, v * 17, c, 3) if v else '') + t(x + 49 + k * 80, 448 - v * 17, str(v), 27) + t(x + 49 + k * 80, 494, f'day {(20, 30, 35, 40)[k]}', 23)
    return b
save('expl.4.0', bars(40, (18, 18, 18, 0), 'if it fell off', '#c9bfa6') + bars(430, (18, 14, 8, 2), 'what people measure', '#7cbf4a') + t(400, 550, 'length of the tail in millimetres', 27, TEAL))
bits = lambda P: ''.join(dot(x, y, 7, '#e8593b') for x, y in P)
save('expl.4.1', g(tadpole(1, 1, .8), 500, 250, 2.6) + bits([(150, 250), (185, 235), (185, 265), (225, 250), (262, 232), (262, 268), (300, 250)]) + f'<path d="M300,250 C360,250 380,290 400,330" fill="none" stroke="{RED}" stroke-width="6"/>' + red(396, 320, 410, 360) + f'<path d="M300,250 C380,215 440,210 520,235" fill="none" stroke="{RED}" stroke-width="6"/>' + red(505, 229, 548, 250)
     + t(180, 130, 'the tail is broken', 26) + t(180, 160, 'into tiny pieces', 26) + thin(200, 172, 215, 222) + t(400, 530, 'The blood carries the pieces to the growing parts', 28, TEAL) + t(705, 445, 'to the legs', 26) + t(620, 130, 'to the head', 26) + bits([(42, 569 - 10)]) * 0)
save('expl.5', leaf(400, 120, 85, 30, -8) + circ(395, 92, 13, '#f6ecae') + t(510, 110, 'egg on a leaf', 27, INK, 'start') + g(cater(), 640, 300, 1.15) + t(655, 372, 'caterpillar', 27) + t(655, 402, '(larva)', 25, TEAL) + g(chrys(), 395, 430, .95) + t(460, 470, 'chrysalis', 27, INK, 'start') + t(460, 500, '(pupa)', 25, TEAL, 'start') + g(lime(), 145, 300, 1.15) + t(145, 402, 'butterfly', 27) + t(145, 432, '(adult)', 25, TEAL)
     + red(500, 165, 590, 245) + red(610, 420, 510, 420) + red(330, 430, 225, 390) + red(195, 210, 300, 140))
save('expl.5.0', line([(40, 380), (760, 380)], 18, f'stroke="{WOOD}"') + g(caterpillar(0, 0, 1, '#ece3cf', '#d9ccb0'), 190, 345, 1.05) + line([(262, 318), (286, 340), (272, 356)], 4) + g(cater(), 530, 322, 1.9) + t(185, 270, 'old skin, empty', 27) + t(540, 240, 'the caterpillar, bigger now', 27) + red(310, 330, 372, 330))
disc = [('#e8593b', 'wing'), ('#3f7fd0', 'leg'), ('#8e4fc0', 'eye')]
save('expl.6', t(135, 60, 'caterpillar', 28) + t(400, 60, 'chrysalis', 28) + t(665, 60, 'butterfly', 28) + g(caterpillar(0, 0, 1, '#a9d982', '#8cc163'), 125, 260, 1.15) + ''.join(dot(x, y, 7, c) for x, y, c in ((90, 255, '#e8593b'), (115, 255, '#e8593b'), (140, 272, '#3f7fd0'), (165, 272, '#3f7fd0'), (212, 255, '#8e4fc0')))
     + f'<g transform="translate(372 250) scale(1.7)">{chrys(False, "#c9e3a5")}</g>' + ''.join(dot(x, y, 4, '#8aa55c') for x, y in ((398, 330), (392, 300), (420, 285), (400, 262), (436, 240), (412, 222), (385, 345), (428, 200))) + el(418, 250, 12, 26, '#e8593b', 15) + el(402, 308, 7, 18, '#3f7fd0', 10) + dot(428, 176, 9, '#8e4fc0')
     + ''.join(f'<g transform="translate(665 265) scale({s} 1)">' + path('M4,-8 C30,-80 92,-96 112,-80 C116,-44 78,-6 6,4 Z', '#e8593b') + path('M4,2 C44,-6 80,10 76,46 C62,72 22,62 5,16 Z', '#e8593b') + line([(4, 10), (16, 50), (12, 92)], 5, 'stroke="#3f7fd0"') + '</g>' for s in (-1, 1)) + el(665, 268, 9, 42, '#4a4038') + dot(656, 226, 7, '#8e4fc0') + dot(674, 226, 7, '#8e4fc0')
     + red(252, 260, 312, 260) + red(492, 260, 540, 260) + ''.join(circ(120 + k * 240, 470, 14, c) + t(145 + k * 240, 479, f'{n} cells', 24, INK, 'start') for k, (c, n) in enumerate(disc)) + t(400, 545, 'small dots: the broken-down caterpillar', 25, TEAL))
sunx = ''.join(thin(90 + 46 * math.cos(a), 120 + 46 * math.sin(a), 90 + 66 * math.cos(a), 120 + 66 * math.sin(a), '#f2a516', 6) for a in [k * math.pi / 5 for k in range(10)]) + circ(90, 120, 38, '#ffd84a')
save('expl.6.0', sunx + t(90, 222, 'sunlight', 25) + t(90, 300, 'air', 27, '#1f78b4') + t(90, 372, 'water', 27, '#1f78b4') + red(160, 150, 222, 220) + red(125, 292, 212, 270) + red(140, 360, 218, 310) + leaf(300, 265, 82, 36, -15) + t(300, 350, 'leaf', 27) + red(395, 265, 440, 265) + g(cater(), 510, 268, .75) + t(515, 350, 'caterpillar', 27) + red(590, 265, 632, 265) + g(lime(), 710, 265, .72) + t(708, 350, 'butterfly', 27) + t(400, 480, 'The material came from the world around,', 28, TEAL) + t(400, 516, 'and got into the butterfly through the leaves.', 28, TEAL))
def nym(w, s): return f'<g transform="scale(-{s} {s})">' + hopper(w) + '</g>'
save('expl.7', ''.join(rect(18, 14 + k * 194, 764, 182, '#fffdf6', 12) for k in range(3)) + t(40, 48, 'Just grows', 27, TEAL, 'start') + g(chick(), 250, 120, 1) + red(340, 120, 430, 120) + g(hen(), 540, 116, .68) + t(660, 130, 'hen', 25)
     + t(40, 242, 'Changes a little', 27, TEAL, 'start') + g(nym('none', .45), 170, 310, 1) + red(250, 310, 300, 310) + g(nym('buds', .62), 390, 310, 1) + red(485, 310, 535, 310) + g(nym('full', .78), 650, 305, 1) + t(170, 376, 'nymph', 24) + t(390, 376, 'bigger nymph', 24) + t(600, 242, 'grasshopper', 25)
     + t(40, 436, 'Changes completely', 27, TEAL, 'start') + g(cater(), 160, 505, .8) + red(260, 505, 320, 505) + g(chrys(), 390, 498, .62) + red(460, 505, 520, 505) + g(lime(), 610, 512, .68) + t(160, 562, 'caterpillar', 24) + t(480, 562, 'chrysalis', 24) + t(715, 520, 'butterfly', 24))
def cell(x, y, b, s=1): return rect(x - 78, y - 66, 156, 132, '#fffdf6', 10) + g(b, x, y, s)
R3 = [('mosquito', (''.join(el(x, 0, 8, 22, '#5d5346') for x in (-20, 0, 20)), 1), (g(wriggler(), 0, -32, .9), 1), (g(tumbler(), 0, -18, 1.1), 1), (mosq(), .9)),
      ('beetle', (el(0, 0, 18, 24, '#fbf3dc'), 1), (grub(), .95), (pupa_pale(), 1), (beetle(), .85)),
      ('honey bee', (el(0, 0, 9, 28, '#fffdf2', 12), 1), (''.join(circ(round(24 * math.cos(a), 1), round(24 * math.sin(a), 1), 14, '#fbf3dc') for a in [k * .75 for k in range(7)]), 1), (pupa_pale(), 1), (bee(), .95))]
save('expl.7.0', ''.join(t(215 + k * 165, 50, n, 28, TEAL) for k, n in enumerate(('egg', 'larva', 'pupa', 'adult'))) + ''.join(t(15, 150 + r * 165, name.split()[0], 25, INK, 'start') + (t(15, 180 + r * 165, name.split()[1], 25, INK, 'start') if ' ' in name else '') + ''.join(cell(215 + k * 165, 140 + r * 165, b, s) for k, (b, s) in enumerate(c)) for r, (name, *c) in enumerate(R3)) + t(400, 582, 'drawn much bigger than they are', 24))
msg = lambda P: ''.join(circ(x, y, 9, '#ffd24a') for x, y in P)
save('expl.8', rect(20, 20, 370, 560, '#eaf5fc', 14) + rect(410, 20, 370, 560, '#eaf5fc', 14) + g(tadpole(), 250, 240, 1.15) + g(frog(.9), 610, 235, 1.2) + t(205, 100, 'a little hormone', 29) + t(595, 100, 'a lot of hormone', 29) + msg([(150, 380), (240, 410)]) + msg([(480 + k * 38, 370 + (k * 37) % 62) for k in range(7)]) + t(205, 500, 'goes on being', 27) + t(205, 532, 'a tadpole', 27) + t(595, 500, 'the body', 27) + t(595, 532, 'starts to change', 27))
save('expl.8.0', g(tadpole(.9), 480, 260, 2.5) + circ(505, 305, 17, '#ffd24a') + ''.join(red(*a) for a in ((485, 312, 420, 352), (480, 300, 285, 262), (520, 288, 555, 232))) + ptr(600, 430, 512, 318) + t(610, 462, 'thyroid, in the neck', 28) + t(210, 180, 'to the tail', 27) + t(240, 440, 'to the legs', 27) + t(600, 130, 'to the head', 27) + t(400, 545, 'arrows: the hormone travels in the blood', 27, TEAL))
def book(x, marks, col):
    b = rect(x - 130, 300, 260, 190, '#b5483a', 8) + rect(x - 120, 290, 240, 184, '#fffdf6', 4) + thin(x, 290, x, 474, INK, 4)
    for k in range(5):
        for s in (-1, 1):
            m = (k, s) in marks; b += rect(x + (-108 if s < 0 else 14), 306 + k * 33, 94, 20, col if m else '#e9e3d2', 4)
    return b
save('expl.8.1', g(cater(), 190, 160, 1.5) + g(lime(), 605, 185, 1.05) + book(195, {(0, -1), (2, -1), (3, -1), (1, 1)}, '#6fb04a') + book(605, {(1, -1), (4, -1), (0, 1), (2, 1), (4, 1)}, '#f2a52b') + t(400, 60, 'the same book (genes) in both', 29) + t(195, 535, 'green: pages used now', 25) + t(605, 535, 'orange: pages used now', 25))
def col_(x, head, L, c): return rect(x, 20, 370, 560, '#fffdf6', 14) + t(x + 185, 72, head, 29, c) + ''.join(t(x + 185, 206 + k * 165, a, 24) + (t(x + 185, 234 + k * 165, b, 24) if b else '') for k, (a, b) in enumerate(L))
save('expl.9', col_(20, 'scientists agree', (('animals come from', 'their parents'), ('the tail goes', 'into the body'), ('a chick is built', 'part by part')), TEAL) + col_(410, 'nobody knows yet', (('how the pupa', 'began'), ('what a butterfly', 'remembers'), ('what a pupa', 'feels')), RED)
     + g(hen(), 170, 134, .45) + g(chick(), 250, 148, .55) + g(tadpole(1, 1, .5), 215, 292, .55) + cut_egg(205, 462, .2, inside) + g(chrys(), 590, 134, .4) + g(lime(), 595, 300, .52) + g(chrys(False), 575, 462, .5) + ''.join(t(680, y, '?', 50, RED) for y in (150, 315, 480)))

# ==== activities and experiments
def bubbles3(): return ''.join(path(f'M{x},{y} h{w} q16,0 16,16 v66 q0,16 -16,16 h{-w+70} l-34,34 l4,-34 h-40 q-16,0 -16,-16 v-66 q0,-16 16,-16 z', '#fffdf6') + t(x + 24, y + 58, s, 31, TEAL, 'start') + dashed([(x + 24 + n, y + 62), (x + w - 20, y + 62)], '#9a937a') for x, y, w, s, n in ((60, 50, 600, '1. I think…', 190), (100, 220, 600, '2. I saw…', 165), (140, 390, 600, '3. Because…', 200)))
for k in ('setup.e1.4', 'setup.e2.4', 'setup.e3.5'): save(k, bubbles3())
save('setup.e1.0', g(shape(84, 106, SHELL), 390, 290, 3) + hand(210, 380, -12, 1.5) + mag(440, 250, 105, 40) + t(400, 560, 'look at the shell very closely', 29))
def two(hot, cold, lvl=.0, eggy=True):
    b = ''
    for x, l, c, n, nc in ((220, hot, '#f6cdb8', 'hot', RED), (580, cold, WATER, 'cold', '#1f78b4')):
        b += glass(x, 470, 210, 280, l, c) + g(shape(84, 106, SHELL), x, 408, 1.1) + (f'<rect x="{x-92}" y="{470-280*l}" width="184" height="{280*l-4}" fill="{c}" opacity=".3"/>' if l else '') + rim(x, 470, 210, 280) + t(x, 532, n, 34, nc)
    return b
save('setup.e1.1', table(470) + two(0, 0) + t(220, 130, '?', 80) + t(580, 130, '?', 80) + t(400, 40, 'What will happen to each egg?', 30))
kettle = path('M0,0 L150,0 L136,-110 L14,-110 Z', '#c9ced8') + path('M0,-30 L-46,-84 L-34,-94 L8,-64 Z', '#c9ced8') + path('M30,-110 C30,-170 120,-170 120,-110', 'none', 10) + circ(75, -116, 9, INK)
save('setup.e1.2', table(470) + two(.45, .82) + f'<g transform="translate(290 190) rotate(-32) scale(.75)">{kettle}</g>' + path('M225,160 C216,190 214,240 214,344', 'none', 12, '#e58c64') + flip(hand(0, 0, 0, 1, '#3f7fb8'), 304, 64) + t(640, 60, 'a grown-up pours', 27) + t(640, 92, 'the very hot water', 27) + t(220, 575, 'hands off: this glass burns', 26, RED))
save('setup.e1.3', table(500) + glass(220, 500, 300, 420, .88, '#f6cdb8') + f'<g transform="translate(220 360) scale(2.3)">{shape(84, 106, SHELL)}</g>' + rim(220, 500, 300, 420) + dashed([(70, 360), (400, 360)], RED, 4) + t(434, 300, 'round half', 26, INK, 'start') + t(434, 440, 'pointed half', 26, INK, 'start') + thin(330, 290, 430, 290) + thin(318, 430, 430, 430) + rect(618, 90, 170, 380, '#fffdf6', 6) + t(702, 130, 'strokes', 25) + thin(618, 150, 788, 150) + dashed([(632, 300), (772, 300)], '#9a937a') + dashed([(632, 440), (772, 440)], '#9a937a') + t(702, 190, 'round', 24, TEAL) + t(702, 336, 'pointed', 24, TEAL) + pencil(700, 285, -45) + t(400, 560, 'two people count in the same minute', 28))
def jar(x, y, lv, c='#f2e9bd'): return glass(x, y, 240, 330, lv, c)
bottle = rect(-36, -40, 72, 130, '#eef3dd', 10) + rect(-15, -78, 30, 40, '#eef3dd', 4) + rect(-34, 0, 68, 46, '#fff', 2) + t(0, 30, 'vinegar', 17)
bottle = rect(-50, -50, 100, 160, '#eef3dd', 12) + rect(-17, -96, 34, 48, '#eef3dd', 4) + rect(-50, 0, 100, 52, '#fff', 2) + t(0, 34, 'vinegar', 23)
save('setup.e2.1', table(490) + jar(310, 490, .7) + g(shape(84, 106, SHELL), 310, 420, 1.25) + f'<rect x="200" y="262" width="220" height="226" fill="#f2e9bd" opacity=".3"/>' + rim(310, 490, 240, 330) + f'<g transform="translate(530 110) rotate(-118)">{bottle}</g>' + path('M424,162 C390,170 372,200 370,262', 'none', 12, '#e2d592') + t(620, 330, 'cover the egg,', 28) + t(620, 364, 'then watch the shell', 28) + t(620, 398, 'for two minutes', 28) + t(310, 555, 'a jar with a raw egg', 27))
save('setup.e2.2', rect(330, 400, 440, 190, '#cfd5dc', 20) + el(550, 430, 190, 34, '#a9b2bd') + el(550, 436, 34, 10, '#5c6470') + f'<g transform="translate(230 250) rotate(72)">' + glass(0, 130, 200, 270, .6, '#f2e9bd') + g(shape(84, 106, '#ead9b6'), 20, 50, 1.05) + rim(0, 130, 200, 270) + '</g>' + path('M372,290 C410,310 420,350 420,420', 'none', 14, '#e2d592') + f'<g transform="translate(455 205) rotate(150)">' + rect(-10, -7, 150, 14, '#c3cad3', 6) + el(146, 0, 30, 19, '#c3cad3') + '</g>' + flip(hand(0, 0, 0, 1, '#3f7fb8'), 490, 185) + f'<g transform="translate(690 190)">{bottle}</g>' + t(225, 60, 'old vinegar out,', 29) + t(225, 95, 'spoon holds the egg', 29) + t(645, 52, 'then fresh vinegar', 27) + t(550, 540, 'sink', 29))
save('setup.e2.3', table(430) + rect(60, 440, 380, 34, '#9fb2c4', 8) + f'<g transform="translate(250 345) rotate(90) scale(1.15)">{egg("#f8dfa0")}</g>' + flip(hand(0, 0, 0, 1.15), 322, 268) + thin(360, 402, 420, 402, RED, 4) + thin(360, 440, 420, 440, RED, 4) + red(390, 360, 390, 400, 4) + red(390, 482, 390, 444, 4) + t(440, 418, '2 cm', 28, RED, 'start') + t(250, 510, 'tray', 27) + ruler(480, 90, 6, 45) + path('M490,60 C560,20 640,80 740,48', 'none', 7, '#3f7fd0') + t(620, 172, 'string and ruler', 26) + rect(560, 250, 110, 44, '#3c9a8c', 8) + poly([(560, 246), (528, 232), (528, 312), (560, 298)], '#c9ced8') + poly([(528, 236), (470, 205), (470, 338), (528, 308)], '#fff0a8') * 0 + t(620, 340, 'torch', 26) + t(220, 90, 'measure, shine a light,', 27) + t(220, 124, 'then drop it from 2 cm', 27))
def tub(x, y, w=330, h=220, net=False):
    b = f'<path d="M{x-w/2},{y-h} L{x-w/2+26},{y} L{x+w/2-26},{y} L{x+w/2},{y-h} Z" fill="#f2f8fb"/><path d="M{x-w/2+13},{y-h*.55} L{x-w/2+26},{y} L{x+w/2-26},{y} L{x+w/2-13},{y-h*.55} Z" fill="{WATER}"/>'
    b += line([(x - w * .3, y - 14), (x - w * .1, y - h - 30)], 11, f'stroke="{WOOD}"') * (not net) + line([(x - w * .3, y - 14), (x - w * .12, y - h * .86)], 11, f'stroke="{WOOD}"') * net
    b += el(x + w * .2, y - 26, 52, 24, '#9aa094') + el(x + w * .2 - 6, y - 40, 34, 9, GREEN) + ''.join(line([(x + w * .02 + k * 12, y - 8), (x + w * .02 + k * 16, y - 74 - k * 9)], 6, 'stroke="#4f8f3a"') for k in range(3))
    b += path(f'M{x-w/2},{y-h} L{x-w/2+26},{y} L{x+w/2-26},{y} L{x+w/2},{y-h} Z')
    return b
def netting(x, y, w): return f'<path d="M{x-w/2-8},{y+26} Q{x},{y-34} {x+w/2+8},{y+26} Z" fill="#ffffff" fill-opacity=".6" stroke="{INK}" stroke-width="3"/>' + ''.join(thin(x - w / 2 + 24 + k * 30, y + 24, x - w / 2 + 24 + k * 30, y + 6 - 14 * math.sin((k + 1) / (w / 30) * 3.14), INK, 1.3) for k in range(int(w / 30)))
save('setup.e3.0', el(190, 380, 180, 92, '#8b6a42') + el(190, 378, 158, 74, WATER) + ''.join(g(tadpole(), x, y, .25) for x, y in ((110, 350), (150, 410), (250, 415), (290, 370), (210, 385))) + f'<g transform="translate(180 300) rotate(35)">' + rect(-34, -40, 68, 90, '#c6ccd4', 6) + '</g>' + hand(110, 240, 30, 1, '#3f7fb8') + t(190, 520, 'a grown-up scoops', 27) + t(190, 554, '3 to 5 tadpoles', 27) + tub(590, 430, 360, 240, True) + netting(590, 190, 360) + ''.join(g(tadpole(), x, y, .25) for x, y in ((560, 340), (640, 350), (690, 335))) + t(590, 130, 'a net on top', 27) + t(590, 475, 'puddle water, a slimy stone,', 26) + t(590, 507, 'water plants, and a stick', 26) + t(590, 539, 'that reaches out of the water', 26))
save('setup.e3.1', table(490) + glass(400, 490, 560, 330, .8) + g(tadpole(tail=1.3), 475, 300, 1.35) + rim(400, 490, 560, 330) + f'<g transform="translate(0 0)">' + rect(146, 392, 440, 52, '#f5c75a', 4) + ''.join(thin(160 + k * 20, 392, 160 + k * 20, 392 + (22 if k % 5 == 0 else 12), INK, 2.5) for k in range(21)) + '</g>' + flip(hand(0, 0, 0, 1.1), 640, 420) + f'<path d="M158,238 H438 M446,238 H544" stroke="{RED}" stroke-width="6"/>' + ''.join(thin(x, 226, x, 250, RED, 5) for x in (158, 442, 546)) + t(298, 222, 'tail', 27, RED) + t(495, 222, 'body', 27, RED) + t(400, 80, 'Hold the ruler against the outside of the glass.', 29) + t(400, 560, 'body: from the nose to where the tail starts', 27))
save('setup.e3.2', g(tadpole(), 470, 300, 2.2) + f'<circle cx="390" cy="330" r="74" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 9"/><circle cx="545" cy="340" r="62" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 9"/>' + t(300, 470, 'look here, where', 27) + t(300, 502, 'the tail starts', 27) + thin(330, 445, 365, 402) + t(640, 470, 'and here,', 27) + t(640, 502, 'near the head', 27) + thin(620, 445, 575, 398) + mag(180, 130, 60, 45) + t(470, 110, 'Any bumps or legs yet?', 31))
save('setup.e3.3', tub(230, 440, 360, 260) + g(tadpole(1, 1, .7), 200, 330, .5) + rect(440, 70, 330, 420, '#fffdf6', 8) + ''.join(rect(462, 120 + k * 115, 34, 34, '#fff', 4) + t(512, 138 + k * 115, a, 27, INK, 'start') + t(512, 170 + k * 115, b, 24, TEAL, 'start') for k, (a, b) in enumerate((('the tail', 'how long?'), ('the spinach', 'eaten or not?'), ('the bottom', 'anything there?')))) + t(230, 500, 'the stick reaches', 27) + t(230, 532, 'out of the water', 27) + t(605, 540, 'check these every day', 27))
save('setup.e3.4', f'<path d="M0,330 C200,290 500,330 800,300 L800,600 L0,600 Z" fill="#a98557"/><path d="M0,430 C160,390 260,470 420,480 C560,490 600,560 620,600 L0,600 Z" fill="{WATER}" stroke="{INK}" stroke-width="4"/>' + f'<g transform="translate(660 230) rotate(-62)">' + tub(0, 90, 300, 200)[:0] + f'<path d="M-130,-90 L-106,90 L106,90 L130,-90 Z" fill="#f2f8fb" stroke="{INK}" stroke-width="4"/><path d="M-130,-90 L-112,50 L-60,-90 Z" fill="{WATER}"/>' + '</g>' + ''.join(g(frog(.3), x, y, .42) for x, y in ((380, 360), (280, 350), (440, 410), (200, 385), (110, 350))) + t(260, 80, 'Let them climb out onto the mud', 27) + t(260, 116, 'where you found them.', 27) + t(190, 545, 'pond', 27))
hs = lambda x, y, r: f'<g transform="translate({x} {y}) rotate({r})">' + rect(-30, -150, 62, 70, '#e8862e', 6) + rect(-25, -90, 50, 60, SKIN, 10) + ''.join(rect(-30 + k * 15, -36, 15, 58 - abs(k - 1.5) * 6, SKIN, 7) for k in range(4)) + '</g>'
save('setup.a1.1', el(400, 470, 290, 84, '#eceef2') + el(400, 464, 230, 58, '#fbfbfd') + path('M392,330 C396,350 384,380 396,400 L420,400 C414,370 420,350 408,330 Z', '#f3f1dd', 3) + el(400, 392, 40, 32, YOLK) + f'<g transform="translate(330 290) rotate(-28)">{half(0, 0, 1.5)}</g>'.replace('rotate(-28)', 'rotate(48)') + f'<g transform="translate(470 290) rotate(-48)">{half(0, 0, 1.5)}</g>' + hand(250, 300, 10, 1.05) + flip(hand(0, 0, 10, 1.05), 550, 300) + t(400, 80, 'Both thumbs in the crack,', 30) + t(400, 116, 'then pull the halves apart', 30) + t(400, 582, 'close to the plate', 28))
save('setup.a1.2', plate(400, 320, 1.45) + ptr(620, 90, 430, 268) + t(630, 80, 'yolk', 30) + ptr(290, 110, 378, 283) + t(270, 96, 'pale spot', 30) + ptr(120, 510, 270, 372) + t(130, 545, 'white', 30) + ptr(660, 520, 520, 322) + t(655, 552, 'twisted cord', 30) + ptr(655, 520, 290, 326) * 0)
save('setup.a1.3', f'<g transform="translate(330 360) scale(1.5)">' + path('M-130,70 C-150,-60 -80,-170 0,-170 C80,-170 150,-60 130,70 L112,52 L92,74 L68,54 L44,76 L18,56 L-8,78 L-34,56 L-60,76 L-84,54 L-108,76 Z', SHELL) + path('M-112,40 C-126,-60 -70,-150 0,-150 C70,-150 126,-60 112,40 L92,58 L68,40 L44,60 L18,42 L-8,62 L-34,42 L-60,60 L-84,40 Z', '#fffdf4', 3) + path('M-76,-92 C-56,-136 -28,-148 0,-148 C28,-148 56,-136 76,-92 Q0,-66 -76,-92 Z', '#d9edf8', 3) + path('M-76,-92 Q-30,-74 10,-76 C4,-50 -14,-34 -44,-38 C-60,-50 -72,-70 -76,-92 Z', '#fff', 3) + '</g>'
     + ptr(600, 110, 372, 190) + t(610, 104, 'hollow place', 28, INK, 'start') + ptr(600, 300, 310, 282) + t(610, 296, 'thin skin,', 28, INK, 'start') + t(610, 328, 'peeled back', 28, INK, 'start') + ptr(600, 450, 510, 420) + t(610, 458, 'shell', 28, INK, 'start') + t(330, 560, 'the half with the rounder end, seen from inside', 27))
save('setup.a1.4', rect(60, 30, 680, 540, '#fffdf6', 6) + cut_egg(330, 290, 1.15, inside) + ''.join(ptr(*a) + dashed(d, INK) for a, d in (((560, 120, 372, 146), [(565, 120), (715, 120)]), ((560, 200, 336, 256), [(565, 200), (715, 200)]), ((560, 300, 390, 320), [(565, 300), (715, 300)]), ((560, 410, 400, 410), [(565, 410), (715, 410)]), ((130, 400, 326, 398), [(75, 400), (130, 400)]), ((130, 220, 190, 250), [(75, 220), (130, 220)]), ((130, 310, 200, 310), [(75, 310), (130, 310)]))) + pencil(590, 400, -40) + t(400, 545, 'say or write the name and the job', 27))
save('setup.a2.1', table(430) + el(400, 320, 262, 262, '#f4efe6') + el(400, 320, 220, 220, '#fffdf8') + thin(400, 100, 400, 540, INK, 5) + thin(180, 320, 620, 320, INK, 5) + g(spawn(), 490, 205, .95) + g(tadpole(), 510, 410, .62) + g(frog(1), 315, 405, .62) + g(frog(), 295, 215, .78) + t(490, 282, '1 frogspawn', 23) + t(490, 475, '2 tadpole', 23) + t(312, 475, '3 froglet', 23) + t(300, 294, '4 frog', 23) + ring(400, 320, 282, 20, 75) + t(120, 50, 'the frog plate', 27))
sari = path('M-62,0 C-70,-90 -62,-170 -44,-206 L44,-206 C62,-170 70,-90 62,0 Z', '#c93b46') + ''.join(thin(x, -196, x * 1.35, -8, '#f2c14e', 5) for x in (-32, -6, 20)) + line([(-58, -60), (60, -96)], 6, 'stroke="#f2c14e"')
def g3(x): return girl(x, 510, [], 1.45, True) + f'<g transform="translate({x} 510) scale(1.45)">{sari}</g>'
save('setup.a3.2', table(430) + g3(400) + t(155, 130, 'sari wrapped', 27) + t(155, 162, 'loosely, only up', 27) + t(155, 194, 'to the shoulders', 27) + t(640, 120, 'face and neck free', 27) + t(400, 570, 'stand still for one minute', 29))
save('setup.a3.3', table(430) + path('M240,520 C260,480 360,500 400,488 C470,476 540,500 560,520 C520,560 280,560 240,520 Z', '#c93b46') + line([(270, 524), (350, 508), (430, 524), (530, 512)], 5, 'stroke="#f2c14e"') + girl(400, 500, [((-86, -214), (-140, -240)), ((86, -214), (140, -240))], 1.4) + t(400, 60, 'step out, and open your arms slowly', 29))
dough = '#ecd0a0'
save('setup.a4.3', poly([(195, 260), (70, 170), (90, 290)], '#fff') + poly([(195, 260), (100, 380), (170, 380)], '#fff') + poly([(215, 260), (340, 170), (320, 290)], '#fff') + poly([(215, 260), (310, 380), (240, 380)], '#fff') + el(205, 280, 22, 82, dough) + circ(205, 190, 24, dough) + line([(196, 170), (176, 130)], 4) + line([(214, 170), (234, 130)], 4) + g(lime(), 600, 275, 1.5) + t(205, 450, 'your dough butterfly', 27) + t(600, 450, 'a living butterfly', 27) + t(400, 240, 'same?', 30, TEAL) + t(400, 300, 'different?', 30, RED) + t(400, 540, 'A model is never exactly like the real thing.', 28))
save('setup.a5.1', rect(20, 40, 240, 440, '#fffdf6', 12) + rect(280, 40, 240, 440, '#fffdf6', 12) + rect(540, 40, 240, 440, '#fffdf6', 12) + leaf(140, 250, 100, 44, -20) + circ(150, 220, 22, '#f4eba6') + leaf(400, 265, 104, 46, -10) + g(dropping(), 395, 250, .85) + leaf(660, 275, 108, 46, 8) + g(cater(), 648, 255, 1.1) + t(140, 400, 'egg', 28) + t(140, 434, 'round, pale yellow', 24) + t(400, 400, 'small caterpillar', 27) + t(400, 434, 'brown and white', 24) + t(660, 400, 'big caterpillar', 27) + t(660, 434, 'green', 24) + t(400, 545, 'drawn much bigger than they are', 27, TEAL))
save('setup.a5.2', rect(90, 30, 620, 530, '#fffdf6', 8) + t(400, 84, 'I found:', 32) + ''.join(thin(90, 110 + k * 110, 710, 110 + k * 110, '#b9ad90', 3) + t(250, 175 + k * 110, n, 27, INK, 'start') + rect(600, 132 + k * 110, 78, 66, '#fff', 4) for k, n in enumerate(('eggs', 'brown and white ones', 'green caterpillars', 'chrysalises'))) + circ(170, 166, 16, '#f4eba6') + g(dropping(), 165, 276, .6) + g(cater(), 165, 386, .7) + g(chrys(), 165, 500, .45) + pencil(660, 168, -40))
save('setup.a5.3', table(450) + plant(140, 420) + plant(400, 420, '#3f8f5a', 5) + ''.join(el(640 + x, y, 42, 20, '#8fc26a', r) for x, y, r in ((-34, 340, 30), (34, 340, -30), (-30, 290, 30), (30, 290, -30), (0, 255, 90))) + line([(640, 420), (640, 270)], 7, 'stroke="#5b7d35"') + poly([(584, 412), (696, 412), (682, 494), (598, 494)], '#c9653b') + mag(430, 270, 62, 50) + t(140, 548, 'the curry leaf plant', 25) + t(520, 548, 'two other plants', 25) + t(520, 170, '?', 80, RED) + t(400, 60, 'Are there eggs or caterpillars here too?', 29))
save('setup.a6.1', table(470) + glass(190, 470, 230, 330, .7, '#c4dcd6') + rim(190, 470, 230, 330) + f'<g transform="translate(250 110) rotate(55)">' + rect(-130, -7, 130, 14, '#c3cad3', 6) + el(14, 0, 32, 20, '#c3cad3') + '</g>' + rect(380, 60, 190, 400, '#fffdf6', 12) + rect(590, 60, 190, 400, '#fffdf6', 12) + g(wriggler(), 470, 130, 2.1) + g(tumbler(), 672, 200, 2.1) + t(475, 375, 'wriggler', 28) + t(475, 407, '(larva)', 25, TEAL) + t(475, 438, 'thin and hairy', 23) + t(685, 375, 'tumbler', 28) + t(685, 407, '(pupa)', 25, TEAL) + t(685, 438, 'like a comma', 23) + t(190, 530, 'water from the pot', 26) + t(580, 530, 'drawn much bigger', 26))
save('setup.a6.2', f'<rect x="0" y="430" width="400" height="170" fill="#9a7248"/><rect x="400" y="430" width="400" height="170" fill="#d8ccb4"/>' + thin(0, 430, 800, 430, INK, 4) + thin(400, 20, 400, 580, INK, 4) + f'<g transform="translate(215 235) rotate(28)">' + el(0, 0, 105, 24, '#c9653b') + el(0, -4, 88, 15, WATER) + '</g>' + hand(125, 180, 25, 1) + path('M306,290 C322,320 322,370 320,440', 'none', 16, '#6aaed6') + el(320, 470, 58, 16, '#6e4c2c') + t(200, 70, 'tip the water onto soil,', 27) + t(200, 102, 'not into a drain', 27) + poly([(500, 240), (700, 240), (676, 430), (524, 430)], '#4fa69a') + el(600, 240, 100, 22, '#3a7f76') + f'<g transform="translate(600 262) rotate(70)">' + rect(-120, -9, 110, 18, WOOD, 6) + rect(-16, -24, 30, 48, '#e9dcb4', 4) + '</g>' + flip(hand(0, 0, 0, 1, '#3f7fb8'), 590, 148) + t(600, 70, 'a grown-up scrubs', 27) + t(600, 510, 'the sides too, because', 26) + t(600, 542, 'eggs stick there', 26))
skin = f'<g transform="scale(1 .8)">{caterpillar(0, 0, 1, "#e9dfc8", "#d8c9a8")}</g>'
save('setup.p1.2', leaf(400, 330, 320, 120, -6) + g(skin, 380, 300, .95) + mag(400, 290, 130, 42) + t(400, 70, 'Thin, crumpled and empty:', 31) + t(400, 108, 'whose is it?', 31))
save('setup.p1.3', rect(150, 40, 330, 470, '#fffdf6', 10) + ''.join(thin(150 + k * 30, 40, 150 + k * 30, 510, '#cfc8b4', 1.5) + (thin(150, 40 + k * 30, 480, 40 + k * 30, '#cfc8b4', 1.5) if k < 16 else '') for k in range(1, 11)) + line([(300, 500), (300, 70)], 14, f'stroke="{WOOD}"') + leaf(350, 130, 44, 15, -25) + leaf(250, 190, 44, 15, 25) + f'<g transform="translate(330 330) rotate(-90)">{cater()}</g>' + path('M560,210 Q630,150 700,210 Q630,270 560,210 Z', '#fff') + circ(630, 210, 26, '#7a4f2c') + dot(630, 210, 11) + t(630, 320, 'watch what happens', 27) + t(630, 354, 'on the stem', 27) + t(630, 430, "don't move the cage", 27, RED) + t(315, 560, 'the cage', 27))
save('setup.p1.4', rect(40, 40, 290, 460, '#fffdf6', 10) + g(chrys(), 180, 280, 1.5) + t(185, 555, "look, don't touch", 28) + rect(380, 40, 390, 460, '#fffdf6', 6) + ''.join(rect(400, 62 + k * 146, 110, 126, '#fff', 4) + g(chrys(True, '#dfe3d4'), 448, 128 + k * 146, .46) + t(540, 110 + k * 146, f'day {18 + 2 * k}', 28, TEAL, 'start') + t(540, 146 + k * 146, 'colour:', 24, INK, 'start') + dashed([(625, 148 + k * 146), (745, 148 + k * 146)]) for k in range(3)) + t(575, 555, 'a drawing every second day', 27))
save('setup.p1.6', rect(40, 30, 720, 540, '#fffdf6', 8) + thin(150, 80, 150, 470, INK, 5) + thin(150, 470, 720, 470, INK, 5) + ''.join(thin(142, 470 - k * 85, 158, 470 - k * 85) + t(128, 478 - k * 85, str(k * 10), 24, INK, 'end') + (thin(150, 470 - k * 85, 715, 470 - k * 85, '#e0d8c2', 2) if k else '') for k in range(5)) + ''.join(thin(150 + k * 66, 462, 150 + k * 66, 478) + t(150 + k * 66, 506, str(k * 2), 24) for k in range(1, 9)) + t(435, 548, 'day', 27, TEAL) + t(165, 66, 'length in millimetres', 27, TEAL, 'start') + dot(216, 436, 8, RED) + t(240, 410, 'one dot for each day', 26, RED, 'start') + pencil(560, 250, -40))
bowl = path('M190,430 C200,560 600,560 610,430 Z', '#b9c6d2') + el(400, 430, 210, 30, '#d8e0e8')
save('setup.c1.0', bowl + f'<g transform="translate(400 260) rotate(90) scale(1.9)">{egg(SHELL)}</g>' + f'<g transform="translate(262 260)">' + rect(-210, -36, 110, 72, '#e8862e', 6) + rect(-110, -28, 80, 56, SKIN, 10) + rect(-40, -74, 42, 148, SKIN, 18) + '</g>' + f'<g transform="translate(545 260) scale(-1 1)">' + rect(-210, -36, 110, 72, '#e8862e', 6) + rect(-110, -28, 80, 56, SKIN, 10) + rect(-40, -74, 42, 148, SKIN, 18) + '</g>' + t(400, 80, 'Press slowly on the two ends', 31) + t(400, 130, 'one end in each palm', 27, TEAL) + t(400, 500, 'bowl', 27))
save('setup.c2.0', rect(60, 20, 680, 560, '#fffdf6', 8) + ''.join((thin(60, 20 + k * 140, 740, 20 + k * 140, '#b9ad90', 3) if k else '') + t(300, 84 + k * 140, n, 28, INK, 'start') + t(300, 126 + k * 140, 'needs', 26, TEAL, 'start') + dashed([(385, 128 + k * 140), (710, 128 + k * 140)]) for k, n in enumerate(('egg', 'caterpillar', 'chrysalis', 'butterfly'))) + leaf(170, 100, 60, 22, -10) + circ(168, 80, 11, '#f4eba6') + g(cater(), 165, 232, .95) + g(chrys(), 165, 372, .55) + g(lime(), 170, 512, .75))
# games
def card_(x, y, w=130, h=180, top='', n='', f='#fff'): return rect(x - w / 2, y - h / 2, w, h, f, 10) + (t(x, y - h / 2 + 36, top, 24) if top else '') + (t(x, y + 26, n, 50, TEAL) if n else '')
save('setup.g1.1', table(400) + ''.join(card_(130 + k * 180, 300, 150, 220, 'HEN', str(k + 1)) for k in range(4)) + t(130, 470, 'the beginning', 27) + t(670, 470, 'the last card', 27) + red(230, 462, 570, 462) + t(400, 80, 'Put the four hen cards in order.', 30))
save('setup.g1.3', ''.join(t(20, 110 + r * 190, n, 25, INK, 'start') + ''.join(card_(270 + k * 145, 100 + r * 190, 112, 150, '', str(k + 1), '#fff3b8' if k == 2 else '#fff') for k in range(4)) for r, n in enumerate(('butterfly', 'mosquito', 'grasshopper'))) + t(560, 590, 'look at the third card', 25, RED))
save('setup.g1.4', rect(24, 30, 486, 530, '#cfe3b8', 14) + ''.join(f'<circle cx="{x}" cy="{y}" r="90" fill="#eef6e2" stroke="{INK}" stroke-width="4"/>' + ''.join(rect(x - 54 + k * 28, y - 46, 24, 36, '#fff', 3) for k in range(4)) + t(x, y + 36, n, 23) for x, y, n in ((124, 132, 'frog'), (410, 132, 'hen'), (267, 295, 'butterfly'), (124, 458, 'mosquito'), (410, 458, 'grasshopper'))) + rect(530, 90, 240, 330, '#fffdf6', 8) + t(650, 140, 'animals', 27) + t(560, 220, 'Asha', 28, INK, 'start') + t(740, 220, '3', 34, TEAL, 'end') + t(560, 300, 'Kabir', 28, INK, 'start') + t(740, 300, '2', 34, TEAL, 'end') + t(650, 480, 'count the animals', 26))
save('setup.g1.2', table(360) + ''.join(f'<g transform="translate({190 + k * 62} {270 + abs(k - 1.5) * 12}) rotate({-15 + k * 10})">{card_(0, 0, 120, 170)}{t(0, 10, "card", 24)}</g>' for k in range(4)) + hand(160, 400, -25, 1.25) + ''.join(rect(520 - k * 3, 250 - k * 4, 110, 160, '#d98a3c', 8) for k in range(5)) + rect(655, 250, 110, 160, '#fff', 8) + t(710, 340, 'card', 24) + t(560, 450, 'pile,', 25) + t(560, 480, 'face down', 25) + t(710, 450, 'discard pile,', 25) + t(710, 480, 'face up', 25) + t(290, 500, 'your 4 cards', 27) + t(400, 80, 'Ask a player for a card, or take one from the pile.', 29))
save('setup.c2.1', table(300) + ''.join(poly([(x - 42, 300), (x + 42, 300), (x + 32, 390), (x - 32, 390)], '#f3ede0') + el(x, 300, 42, 10, '#d9d0bb') + rect(x - 54, 406, 108, 84, '#fffdf6', 4) + dashed([(x - 42, 436), (x + 42, 436)]) + dashed([(x - 42, 466), (x + 42, 466)]) for x in range(75, 760, 130)) + t(400, 90, '4 to 6 cups are your pots', 31) + t(400, 200, 'on each paper: the plant, and the stage it is for', 28, TEAL) + t(400, 550, 'Is there something for all four stages?', 28))
save('setup.p1.5', table(470) + rect(50, 130, 260, 330, '#fffdf6', 8) + ''.join(thin(50 + k * 30, 130, 50 + k * 30, 460, '#cfc8b4', 1.5) for k in range(1, 9)) + ''.join(thin(50, 130 + k * 30, 310, 130 + k * 30, '#cfc8b4', 1.5) for k in range(1, 11)) + poly([(310, 130), (400, 170), (400, 490), (310, 460)], '#f1ead8') + line([(180, 450), (180, 190)], 11, f'stroke="{WOOD}"') + g(chrys(False, '#e6dfc6'), 192, 300, .6) + g(lime(), 440, 250, .9) + plant(660, 440, n=9) + red(530, 250, 590, 250) + t(180, 510, 'empty case', 25) + t(180, 90, 'the cage, open', 27) + t(480, 90, 'wings dry?', 29) + t(660, 560, 'the plant', 27))
# covers that gave the answer away, and worksheet pictures
save('flow.a1', plate(400, 340, 1.5) + f'<g transform="translate(160 130) rotate(20)">{half(0, 0, 1.6)}</g><g transform="translate(650 130) rotate(-25)">{half(0, 0, 1.6)}</g>')
save('flow.e1', table(470) + two(.82, .82) + t(400, 90, 'Can air get through the shell?', 32))
# covers: the materials only, each with its name
def need(items, cols):
    w = 760 / cols; n = math.ceil(len(items) / cols); h = 560 / n
    return rect(20, 20, 760, 560, '#f3e6c6', 18) + ''.join(g(b, 20 + w * (k % cols + .5), 20 + h * (k // cols) + h * .42, 1) + t(20 + w * (k % cols + .5), 20 + h * (k // cols) + h * .88, n_, 25) for k, (b, n_) in enumerate(items))
PENS = ''.join(rect(-50 + 21 * i, -46, 14, 78, c, 3) + poly([(-50 + 21 * i, -46), (-36 + 21 * i, -46), (-43 + 21 * i, -66)], '#f3d9b0') for i, c in enumerate((RED, '#f5a623', '#f5d547', GREEN, '#3f83c4')))
SPLIT = ''.join(line([(x - 2, 0), (x - 12, 44)], 5) + line([(x + 2, 0), (x + 12, 44)], 5) + circ(x, -4, 13, '#d9a441') for x in (-46, 0, 46))
PLATES = ''.join(circ(x, y, 52, '#fffdf8') + circ(x, y, 37, '#f7f3e8') for x, y in ((-46, -14), (46, -14), (0, 22)))
RULE = rect(-95, -18, 190, 38, '#f5c75a', 4) + ''.join(thin(-84 + k * 12, -18, -84 + k * 12, -2 if k % 5 == 0 else -9, INK, 2.5) for k in range(15))
NOTE = rect(-48, -58, 96, 112, '#fffdf6', 4) + rect(-48, -58, 16, 112, '#3f83c4', 3) + ''.join(thin(-20, y, 36, y, '#b9ad90', 3) for y in (-30, -8, 14, 36))
PAPERS = f'<g transform="rotate(-8)">{rect(-58, -48, 104, 88, "#fff", 3)}</g>' + rect(-44, -44, 104, 88, '#fffdf6', 3)
POTS = ''.join(poly([(x - 28, -30), (x + 28, -30), (x + 20, 36), (x - 20, 36)], '#f3ede0') + el(x, -30, 28, 7, '#d9d0bb') for x in (-66, 0, 66))
MAGN = mag(-14, -14, 36, 45).replace('stroke-width="18"', 'stroke-width="14"').replace('stroke-width="10"', 'stroke-width="7"').replace(f'x2="{-14 + 116 * math.cos(math.radians(45))}" y2="{-14 + 116 * math.sin(math.radians(45))}"', 'x2="48" y2="48"')
save('flow.a2', need([(PLATES, '3 paper plates'), (SPLIT, '3 split pins'), (rect(-62, -44, 124, 84, '#e0b98a', 3), 'card for the arrows'), (PENS, 'crayons'), (RULE, 'a ruler')], 3))
save('flow.c1', need([(shape(66, 84, '#fdf3e2', 0), 'a raw egg'), (shape(66, 84, SHELL, 0), 'a boiled egg'), (PAPERS, 'paper'), (circ(-26, 4, 30, '#fff') + circ(24, 6, 32, '#fff') + circ(0, -20, 30, '#fff'), 'cotton wool'),
    (''.join(line([(-40 + 18 * i, 44), (-30 + 18 * i, -48)], 12) + line([(-40 + 18 * i, 44), (-30 + 18 * i, -48)], 7, f'stroke="{c}"') for i, c in enumerate((RED, '#f5d547', GREEN, '#3f83c4', RED))), 'straws'), (''.join(path(f'M{x-28},{y} a28,18 0 1 0 56,0 a28,18 0 1 0 -56,0', 'none', 6, c) for x, y, c in ((-24, -14, RED), (26, -6, GREEN), (-2, 20, '#3f83c4'))), 'rubber bands'),
    (circ(0, 0, 42, '#f2dfa0') + circ(0, 0, 21, '#f3e6c6'), 'sticky tape'), (circ(-30, 0, 38, '#f5c542') + circ(-30, 0, 10, '#8a8f9c') + rect(4, 20, 92, 18, '#fffdf6', 2) + ''.join(thin(16 + 14 * k, 20, 16 + 14 * k, 30, INK, 2) for k in range(6)), 'measuring tape'), (path('M-86,-26 L86,-26 L72,26 L-72,26 Z', '#9aa7b8') + path('M-66,-14 L66,-14 L58,14 L-58,14 Z', '#c3ccd8'), 'a tray')], 3))
save('flow.c2', need([(PAPERS, 'paper'), (PENS, 'colour pencils'), (POTS, 'paper cups for pots')], 2) + g(plant(0, 46, n=5), 590, 420, .68) + t(590, 546, 'a plant, if you have one', 25))
save('flow.p1', need([(leaf(0, 14, 78, 30, -10) + g(cater(), -4, -12, .55), 'a small caterpillar'), (rect(-62, -66, 124, 124, '#eef3ee', 6) + ''.join(thin(-62 + 20.7 * k, -66, -62 + 20.7 * k, 58, '#9fb0a6', 1.5) + thin(-62, -66 + 20.7 * k, 62, -66 + 20.7 * k, '#9fb0a6', 1.5) for k in range(1, 6)) + rect(-68, -74, 136, 14, '#8a92a3', 4), 'a mesh cage'),
    (g(plant(0, 88, n=7, pot=False), 0, 0, .62), 'fresh curry leaves'), (rect(-32, -40, 64, 92, GLASS, 8) + f'<rect x="-29" y="-4" width="58" height="53" rx="6" fill="{WATER}"/>' + circ(-12, -46, 17, '#fff') + circ(14, -46, 17, '#fff'), 'water and cotton'), (g(RULE, -12, 34, .8) + g(MAGN, 0, -20, .8), 'ruler, magnifier'), (NOTE, 'a notebook')], 3))
# the larva card: each wriggler hangs head down, with the breathing tube at the top of the water
save('term.12', table(470) + leaf(210, 330, 165, 62, -8) + g(cater(), 205, 262, 1.6) + t(210, 440, 'caterpillar', 30) + t(210, 545, 'young of a butterfly', 27) + glass(600, 500, 290, 400, .72) + ''.join(f'<g transform="translate({x} {y}) rotate({r}) scale(1.35)">{wriggler()}</g>' for x, y, r in ((535, 236, 14), (668, 226, -18))) + rim(600, 500, 290, 400) + t(600, 60, 'wrigglers', 30) + t(600, 545, 'young of a mosquito', 27))
save('flow.e2', table(490) + jar(400, 490, .75) + g(shape(84, 106, SHELL), 400, 415, 1.3) + f'<rect x="290" y="245" width="220" height="243" fill="#f2e9bd" opacity=".35"/>' + rim(400, 490, 240, 330) + t(400, 80, 'What is under the shell?', 32) + t(400, 555, 'an egg in vinegar', 28))
save('flow.e3', tub(400, 480, 520, 330) + ''.join(g(tadpole(), x, y, .5) for x, y in ((330, 350), (470, 370), (560, 330))) + t(400, 80, 'What will happen to the tail?', 32))
def boxes(cx, cy, r, n, w, h): return ''.join(rect(cx + r * math.sin(k * 2 * math.pi / n) - w / 2, cy - r * math.cos(k * 2 * math.pi / n) - h / 2, w, h, '#fff', 8) for k in range(n))
save('ws.ws-core.11', ring(400, 310, 205, 32, 88) + ring(400, 310, 205, 152, 208) + ring(400, 310, 205, 272, 328) + boxes(400, 310, 205, 3, 190, 140) + t(400, 320, 'hen', 34, TEAL))
save('ws.ws-stretch.15', ''.join(ring(200, 320, 130, a, b) for a, b in ((38, 82), (158, 202), (278, 322))) + boxes(200, 320, 130, 3, 120, 90) + ''.join(ring(600, 320, 130, a, b) for a, b in ((32, 62), (118, 148), (212, 242), (298, 328))) + boxes(600, 320, 130, 4, 110, 86) + t(200, 70, 'grasshopper', 31, TEAL) + t(600, 70, 'butterfly', 31, TEAL))

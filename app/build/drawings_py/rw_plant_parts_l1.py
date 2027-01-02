"""Code-drawn pictures for Parts of a plant L1: the parts, how roots hold and drink, stem, leaves, flower to fruit, seed, and the steps.
python3 app/build/drawings_py/rw_plant_parts_l1.py <out dir>   writes <key>.svg files."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, el, g
from l45_h4 import rect, path, dashed, thin, sun
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CREAM, SOIL, DARK, GREEN, DGREEN, ROOT, SKIN, STEEL, BLUE, ORANGE, RED, PURPLE, WOOD, SKY = '#fff6e0', '#9b6a43', '#6e472a', '#6fb04a', '#3f8038', '#fdf6e3', '#b87a4b', '#cfd6e0', '#3f8fd6', '#ef8a24', '#e0523a', '#6d3a8c', '#e7c999', '#d9eefb'
def save(key, body, bg=CREAM): open(f'{OUT}/{key}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def tub(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def arr(x1, y1, x2, y2, col=RED, w=8):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 3; bx, by = x2 - h * .8 * math.cos(a), y2 - h * .8 * math.sin(a)
    p = [(x2, y2), (x2 - h * math.cos(a - .5), y2 - h * math.sin(a - .5)), (x2 - h * math.cos(a + .5), y2 - h * math.sin(a + .5))]
    return f'<line x1="{x1}" y1="{y1}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def lead(x1, y1, x2, y2): return thin(x1, y1, x2, y2) + dot(x2, y2, 6)
def leaf(x, y, L, w, rot=0, f=GREEN, veins=True):  # the stalk end at x,y; rot 0 points up
    b = path(f'M0,0 C{-w},{-L * .25} {-w * .8},{-L * .75} 0,{-L} C{w * .8},{-L * .75} {w},{-L * .25} 0,0Z', f) + thin(0, 0, 0, -L * .88, DGREEN, 4)
    if veins: b += ''.join(thin(0, -L * k, s * w * .5, -L * (k + .17), DGREEN, 2.5) for k in (.2, .38, .56) for s in (-1, 1))
    return g(b, x, y, 1, rot)
def droop(x, y, L, s): return path(f'M{x},{y} q{s * L * .6},{-L * .25} {s * L * .7},{L * .2} q{s * L * .3},{L * .5} 0,{L * .85} q{-s * L * .45},{-L * .3} {-s * L * .2},{-L * .75}', '#9db25a')
def drop(x, y, s=1): return g(path('M0,-18 C10,-3 13,4 13,9 A13,13 0 0 1 -13,9 C-13,4 -10,-3 0,-18Z', '#6db7ee', 3), x, y, s)
def roots(x, y, s=1, n=7, w=5, seed=1, deep=1):  # a tuft of branching roots hanging from x,y
    R = random.Random(seed); d = ''
    for i in range(n):
        t = (i - (n - 1) / 2) / max(1, (n - 1) / 2); x1, y1 = t * 90, 70 + 50 * (1 - abs(t)); x2, y2 = t * 130 + R.randint(-10, 10), (y1 + 70) * deep
        d += tub(f'M0,0 Q{t * 50:.0f},20 {x1:.0f},{y1:.0f} T{x2:.0f},{y2:.0f}', w, ROOT)
        for k, sd in ((.55, 1), (.8, -1)): d += thin(x1 + (x2 - x1) * k, y1 + (y2 - y1) * k, x1 + (x2 - x1) * k + sd * 28, y1 + (y2 - y1) * k + 26, INK, 5) + thin(x1 + (x2 - x1) * k, y1 + (y2 - y1) * k, x1 + (x2 - x1) * k + sd * 27, y1 + (y2 - y1) * k + 25, ROOT, 2.5)
    return g(d, x, y, s)
def frond(x, y, r=26):  # one coriander leaf: three toothed parts
    def part(cx, cy, rr): return ''.join(circ(cx + rr * .62 * math.cos(a), cy + rr * .62 * math.sin(a), rr * .48, GREEN) for a in (-2.6, -1.9, -1.25, -.55)) + f'<circle cx="{cx}" cy="{cy}" r="{rr * .72}" fill="{GREEN}"/>'
    return part(x - r * .8, y + 4, r) + part(x + r * .8, y + 4, r) + part(x, y - r * .8, r)
def coriander(x, y, s=1, rot=0, soil=True, seed=4):  # x,y is where the stem meets the roots
    b = roots(0, 0, .62, 6, 4, seed)
    if soil: b += ''.join(circ(a, c, r, DARK) for a, c, r in ((-34, 50, 9), (-10, 70, 11), (22, 48, 9), (44, 78, 8), (-52, 84, 7), (8, 102, 7)))
    for dx, dy, bx in ((0, -250, 0), (-62, -205, -8), (62, -205, 8), (-96, -140, -12), (96, -140, 12)):
        b += tub(f'M{bx * .4},0 Q{bx},{dy * .5} {dx},{dy}', 5, '#8cc152')
    for dx, dy in ((-96, -140), (96, -140), (-62, -205), (62, -205), (0, -250)): b += frond(dx, dy - 8)
    return g(b, x, y, s, rot)
def fist(x, y, s=1, rot=0, sl=ORANGE):  # a closed hand, the arm going down
    return g(rect(-34, 50, 68, 130, sl, 10) + rect(-28, 30, 56, 34, SKIN, 8) + rect(-46, -34, 92, 76, SKIN, 24) + ''.join(thin(k, -28, k, 4, INK, 3) for k in (-22, 0, 22)) + rect(-52, 6, 62, 24, SKIN, 12), x, y, s, rot)
def point(x, y, s=1, rot=0, sl=ORANGE):  # the fingertip is at x,y; the arm goes down
    return g(rect(-20, 126, 68, 120, sl, 10) + rect(-12, 106, 54, 34, SKIN, 8) + rect(-13, 0, 26, 84, SKIN, 13) + rect(-15, 52, 64, 66, SKIN, 20) + ''.join(thin(k, 58, k, 82, INK, 3) for k in (14, 31)), x, y, s, rot)
def openhand(x, y, s=1, rot=0, sl=ORANGE):
    b = rect(-34, 54, 68, 120, sl, 10) + rect(-27, 34, 54, 36, SKIN, 8) + g(rect(-12, -64, 24, 70, SKIN, 12), 40, 22, 1, 48)
    for i, (k, h) in enumerate(((-34, 66), (-12, 82), (10, 78), (32, 60))): b += rect(k - 11, -28 - h, 22, h + 24, SKIN, 11)
    return g(b + rect(-45, -36, 90, 84, SKIN, 20) + '<rect x="-42" y="-40" width="84" height="20" fill="#b87a4b"/>', x, y, s, rot)
def paper(x, y, w, h):
    b = rect(x, y, w, h, '#f6f3ea', 3) + f'<rect x="{x + 20}" y="{y + 18}" width="{w - 40}" height="20" fill="#c9c6bd"/>'
    return b + ''.join(f'<rect x="{x + 20 + c * (w - 40) / 3:.0f}" y="{yy}" width="{(w - 40) / 3 - 16:.0f}" height="4" fill="#cfccc2"/>' for c in range(3) for yy in range(int(y + 56), int(y + h - 14), 20))
def plate(cx, cy, rx=150, ry=56): return el(cx, cy, rx, ry, STEEL) + el(cx, cy, rx * .8, ry * .74, '#e6ebf2')
def moong(x, y, s=1, rot=0, f='#5f9a3a'): return g(el(0, 0, 13, 10, f) + thin(-4, -3, 5, -3, '#fff', 3), x, y, s, rot)
def ten(cx, cy, dx=38, dy=34): return ''.join(moong(cx + (i - 2) * dx, cy + (j - .5) * dy, 1, 20 * (i - j)) for i in range(5) for j in range(2))
def bowl(x, y, w, h, f=STEEL): return path(f'M{x - w / 2},{y} Q{x - w / 2 + 10},{y + h} {x},{y + h} Q{x + w / 2 - 10},{y + h} {x + w / 2},{y}Z', f) + el(x, y, w / 2, h * .16, '#e6ebf2')
def grains(x0, y0, x1, y1, n, seed=3, cols=('#b98658', '#7d5233', '#c79a6c', '#5f3d24'), r=(7, 15)):
    R = random.Random(seed); return ''.join(f'<ellipse cx="{R.randint(x0, x1)}" cy="{R.randint(y0, y1)}" rx="{R.randint(*r)}" ry="{R.randint(*r) * .75:.0f}" fill="{R.choice(cols)}"/>' for _ in range(n))
def cup(x, y, w, h, soil=True, back=''):  # x is the middle, y the rim
    a, b = w / 2, w / 2 * .76; k = .16
    t = a - (a - b) * k
    s = path(f'M{x - a},{y} L{x - b},{y + h} L{x + b},{y + h} L{x + a},{y}Z', '#eef6fb')
    if soil: s += path(f'M{x - t:.0f},{y + h * k:.0f} L{x - b + 3},{y + h - 3} L{x + b - 3},{y + h - 3} L{x + t:.0f},{y + h * k:.0f}Z', SOIL, 2) + grains(int(x - b + 14), int(y + h * k + 16), int(x + b - 14), int(y + h - 16), 26, 5, r=(4, 8))
    return s + back + el(x, y, a, h * .06, 'none') + thin(x - a * .82, y + h * .2, x - b * .84, y + h * .8, '#ffffff', 6)
def seedling(x, y, s=1, h=70): return g(tub(f'M0,0 Q4,{-h / 2} 0,{-h}', 5, '#a9cf7c') + leaf(0, -h, 44, 16, -62, GREEN, False) + leaf(0, -h, 44, 16, 62, GREEN, False), x, y, s)
def flower(x, y, s=1, rot=0):  # brinjal flower: five joined purple petals, yellow middle
    b = ''.join(g(path('M0,0 C-52,-30 -40,-92 0,-104 C40,-92 52,-30 0,0Z', '#a679d0'), 0, 0, 1, k * 72) for k in range(5)) + ''.join(thin(0, 0, 84 * math.sin(math.radians(k * 72)), -84 * math.cos(math.radians(k * 72)), '#7b4fa8', 3) for k in range(5))
    return g(b + ''.join(g(rect(-8, -36, 16, 34, '#f6c744', 7), 0, 0, 1, k * 72 + 36) for k in range(5)) + circ(0, 0, 6, GREEN), x, y, s, rot)
def brinjal(x, y, s=1, f=PURPLE):  # hangs from x,y
    return g(tub('M0,-34 L0,0', 8, GREEN) + path('M-26,8 C-66,70 -62,170 0,176 C62,170 66,70 26,8Z', f) + path('M-30,0 Q0,-18 30,0 L36,36 L14,20 L0,42 L-14,20 L-36,36Z', GREEN) + thin(-34, 80, -36, 120, '#c8a6e0', 7), x, y, s)
def cutbrinjal(x, y, s=1):
    R = random.Random(2); b = tub('M0,-34 L0,0', 8, GREEN) + path('M-26,8 C-66,70 -62,170 0,176 C62,170 66,70 26,8Z', PURPLE) + path('M-20,18 C-52,72 -50,158 0,164 C50,158 52,72 20,18Z', '#fbf3d6', 2)
    b += ''.join(el(a, c, 6, 4, '#c99a52') for a, c in ((-16, 50), (14, 52), (-26, 74), (-4, 72), (20, 78), (-30, 100), (-8, 98), (12, 102), (32, 104), (-24, 126), (0, 124), (24, 128), (-10, 146), (12, 147)))
    return g(b + path('M-30,0 Q0,-18 30,0 L36,36 L14,20 L0,42 L-14,20 L-36,36Z', GREEN), x, y, s)
def bhindi(x, y, s=1, rot=0): return g(path('M-24,0 C-30,90 -14,200 0,236 C14,200 30,90 24,0Z', GREEN) + thin(-9, 12, -4, 196, DGREEN, 3) + thin(9, 12, 5, 196, DGREEN, 3) + path('M-30,4 Q0,-26 30,4 Q0,16 -30,4Z', '#8cc152') + rect(-6, -40, 12, 26, '#8cc152', 4), x, y, s, rot)
def soilband(y, n=60): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{SOIL}"/>' + grains(10, y + 16, 790, 590, n) + thin(0, y, 800, y, INK, 4)
def phone(x, y, s=1): return g(rect(-46, -84, 92, 168, '#39405f', 12) + rect(-37, -68, 74, 132, SKY, 4), x, y, s)
def q(x, y, s=90): return big(x, y, '?', s, RED)
def table(y=430): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{WOOD}"/>' + thin(0, y, 800, y, INK, 4)
def straw(x, y0, y1, w=10): return rect(x - w / 2, y0, w, y1 - y0, '#f3d27a', 4)
def pplant(x, y0, y1): return straw(x, y0, y1) + leaf(x, y0 + 14, 70, 26, -58, '#8cc152', False) + leaf(x, y0 + 14, 70, 26, 58, '#8cc152', False) + leaf(x, y0 + 10, 62, 22, 0, '#8cc152', False)
RICE = ('#ffffff', '#f2e6c4', '#e6d6a8')
def ricebowl(x, top, w, h, fill, inside='', over=True):  # a see-through bowl; fill is the y of the top of the rice
    b = rect(x - w / 2, top, w, h, '#eef6fb', 18); r = f'<rect x="{x - w / 2 + 4}" y="{fill}" width="{w - 8}" height="{top + h - fill - 4}" rx="14" fill="#f7ecc9"/>' + grains(int(x - w / 2 + 16), fill + 12, int(x + w / 2 - 16), top + h - 14, int(w * .3), 8, RICE, (5, 8))
    return b + (r + inside if over else inside + r)

# ---- opening and cards
save('hook', paper(60, 430, 680, 150) + coriander(400, 290, .95, 0) + fist(400, 62, .9, 180) + ''.join(circ(a, c, r, DARK) for a, c, r in ((330, 408, 6), (372, 426, 8), (430, 414, 6), (470, 436, 7), (350, 462, 9), (420, 470, 7), (452, 494, 9), (392, 502, 6), (320, 500, 7))) + arr(250, 200, 180, 200) + arr(550, 200, 620, 200))
b = soilband(400) + roots(400, 400, 1.15, 7, 6, 2, .9) + tub('M400,400 Q396,240 400,110', 14, GREEN) + leaf(400, 330, 150, 46, -66) + leaf(400, 200, 120, 40, -48) + leaf(400, 170, 120, 40, 40)
b += tub('M400,240 Q480,200 520,218', 7, GREEN) + cutbrinjal(520, 240, .8) + flower(400, 92, .62)
b += big(150, 90, 'flower', 32) + lead(208, 82, 352, 90) + big(100, 200, 'leaf', 32) + lead(142, 196, 300, 262) + big(120, 352, 'stem', 32) + lead(170, 345, 394, 368) + big(110, 500, 'roots', 32, '#ffffff') + f'<line x1="160" y1="492" x2="290" y2="492" stroke="#fff" stroke-width="3"/>' + dot(290, 492, 6, '#fff')
b += big(690, 246, 'fruit', 32) + lead(644, 240, 556, 290) + big(690, 360, 'seeds', 32) + lead(636, 352, 534, 330)
save('expl.0', b, SKY)
R = random.Random(11); rootp = 'M400,-20 C380,120 430,220 400,330 C385,400 410,440 404,500'
stones = [(90, 90, 84), (255, 60, 62), (560, 80, 88), (720, 60, 60), (230, 215, 82), (600, 255, 70), (735, 210, 62), (80, 290, 70), (250, 400, 78), (560, 415, 84), (720, 370, 66), (105, 455, 72), (300, 556, 56), (480, 566, 52), (660, 540, 66), (175, 560, 48), (515, 205, 34), (345, 170, 20), (460, 330, 26)]
hair = ''
for i, (y, x) in enumerate([(300 + k * 11, 402 - k * .6) for k in range(15)]):
    for sd in (-1, 1): hair += f'<path d="M{x + sd * 14},{y} q{sd * 26},{-4 + (i % 3) * 7} {sd * (48 + (i * 7) % 22)},{8 + (i % 4) * 6}" fill="none" stroke="#fff" stroke-width="3.5"/>'
b = tub('M408,150 Q470,150 486,110 Q500,86 476,30', 14, ROOT) + hair + ''.join(el(x, y, r, r * .84, R.choice(['#b98658', '#c79a6c', '#a87547']), R.randint(-20, 20)) for x, y, r in stones) + tub(rootp, 28, ROOT)
b += rect(30, 20, 180, 50, '#fff6e0', 10) + big(120, 55, 'bit of soil', 29) + lead(120, 72, 120, 110) + rect(560, 20, 110, 50, '#fff6e0', 10) + big(615, 55, 'root', 30) + lead(560, 48, 420, 90)
b += rect(20, 340, 190, 50, '#fff6e0', 10) + big(115, 375, 'root hairs', 30) + lead(212, 366, 350, 372) + rect(600, 462, 180, 50, '#fff6e0', 10) + big(690, 497, 'root tip', 30) + lead(598, 490, 410, 496)
save('expl.1.0', b, '#7a5233')
def side(x, cloth):
    b = ''
    if cloth:
        for k in range(7): b += circ(x - 150 + k * 50, 330, 20, '#f7f4ea')
        b += tub(f'M{x},238 C{x + 2},280 {x + 24},300 {x + 25},330 C{x + 26},372 {x - 10},380 {x - 24},362', 9, ROOT) + tub(f'M{x + 24},310 C{x + 27},350 {x + 50},390 {x + 72},366', 6, ROOT)
    else: b += rect(x - 170, 316, 340, 26, STEEL, 4) + tub(f'M{x},238 C{x + 2},290 {x + 30},308 {x + 110},307', 9, ROOT)
    return b + moong(x, 222, 2.6) + tub(f'M{x - 10},196 Q{x - 20},170 {x},150', 6, '#a9cf7c') + leaf(x, 152, 34, 12, 40, GREEN, False)
save('expl.1.1', side(210, True) + side(600, False) + big(210, 80, 'on the cloth', 34) + big(600, 80, 'on the steel plate', 34) + lead(90, 440, 62, 352) + big(110, 476, 'threads,', 27) + big(110, 508, 'cut across', 27) + lead(330, 440, 240, 388) + big(345, 476, 'the root goes', 27) + big(345, 508, 'between them', 27) + lead(630, 440, 660, 320) + big(620, 476, 'the root lies', 27) + big(620, 508, 'on top', 27))
b = soilband(300, 70) + roots(400, 300, 1.35, 7, 7, 3) + tub('M400,300 L400,110', 20, GREEN) + leaf(400, 220, 150, 44, -64) + leaf(400, 180, 150, 44, 64) + leaf(400, 120, 100, 34, 0)
b += ''.join(drop(x, y, 1.1) for x, y in ((120, 380), (190, 480), (90, 540), (290, 560), (520, 570), (640, 380), (610, 500), (720, 460), (200, 350)))
b += arr(140, 400, 250, 420, '#1d6fc0') + arr(215, 492, 300, 490, '#1d6fc0') + arr(620, 400, 545, 420, '#1d6fc0') + arr(590, 510, 500, 500, '#1d6fc0') + arr(400, 290, 400, 150, '#1d6fc0', 8)
b += big(660, 90, 'water goes up', 30) + lead(556, 92, 412, 170) + rect(560, 545, 226, 46, CREAM, 8) + big(673, 578, 'water in the soil', 27)
save('expl.2', b, SKY)
b = tub('M400,640 L400,-40', 190, GREEN) + rect(325, 90, 150, 430, '#e5f2cf', 16)
for x, c in ((348, '#8fc7f2'), (380, '#8fc7f2'), (420, '#ffd29a'), (452, '#ffd29a')): b += f'<rect x="{x - 12}" y="94" width="24" height="422" fill="{c}" stroke="{INK}" stroke-width="2.5"/>'
for x in (348, 380): b += arr(x, 470, x, 330, '#1d6fc0', 7) + arr(x, 280, x, 140, '#1d6fc0', 7)
for x in (420, 452): b += arr(x, 140, x, 280, '#c8600a', 7) + arr(x, 330, x, 470, '#c8600a', 7)
b += leaf(500, 90, 190, 50, 62) + leaf(300, 190, 180, 50, -62)
b += big(130, 330, 'water', 34, '#1d6fc0') + big(130, 370, 'goes up', 34, '#1d6fc0') + lead(200, 340, 346, 340) + big(670, 330, 'food', 34, '#b0520a') + big(670, 370, 'goes down', 34, '#b0520a') + lead(576, 340, 454, 340) + big(400, 578, 'to the roots', 30, '#ffffff') + big(400, 46, 'to the leaves', 28, '#ffffff')
save('expl.3', b)
b = table(500) + tub('M140,500 Q146,360 138,230', 9, '#8cc152') + tub('M140,380 Q100,330 84,300', 6, '#8cc152') + tub('M141,340 Q180,300 196,270', 6, '#8cc152') + frond(138, 218) + frond(82, 290) + frond(198, 260)
b += rect(372, 110, 56, 390, '#b9a63a', 6) + ''.join(rect(366, y, 68, 14, '#8a7a24', 6) for y in (190, 270, 350, 430)) + leaf(400, 120, 130, 20, -40) + leaf(400, 120, 130, 20, 40)
b += path('M570,500 Q606,440 600,80 L720,80 Q714,440 756,500Z', '#8b5e3c') + ''.join(thin(x, y, x + 4, y + 60, '#5f3d24', 4) for x, y in ((625, 120), (660, 200), (690, 130), (630, 300), (680, 340), (655, 420)))
b += big(140, 552, 'coriander', 30) + big(400, 552, 'sugarcane', 30) + big(662, 552, 'tree trunk', 30)
save('expl.3.0', b)
b = sun(110, 100, 48) + leaf(300, 440, 480, 150, 62, '#7fc15a') + tub('M300,440 L190,498', 12, '#7fc15a')
b += arr(170, 150, 330, 260, '#f0a500', 10) + arr(210, 105, 440, 215, '#f0a500', 10) + big(345, 80, 'light', 34, '#a86e00') + arr(660, 480, 560, 385, '#5a6b8c', 9) + big(685, 524, 'air goes in', 32, '#46557a') + arr(110, 540, 208, 489, '#1d6fc0', 9) + big(130, 430, 'water comes in', 30, '#1d6fc0')
b += ''.join(g(rect(-13, -13, 26, 26, '#fff', 4), x, y, 1, r) for x, y, r in ((470, 320, 12), (505, 296, -14), (500, 336, 30), (540, 322, 5))) + big(600, 130, 'sugar', 34) + lead(594, 144, 524, 300)
save('expl.4.0', b, SKY)
b = sun(400, 66, 40) + f'<rect x="0" y="400" width="800" height="200" fill="{WOOD}"/>' + thin(0, 400, 800, 400, INK, 4)
b += el(220, 500, 150, 42, '#8d7350') + el(600, 500, 66, 30, '#8d7350') + openhand(210, 280, 1, 90) + fist(590, 280, 1, -90)
b += ''.join(arr(x, 150, x, 205, '#f0a500', 7) for x in (150, 220, 290, 560, 620)) + big(220, 580, 'a big shadow', 32) + big(600, 580, 'a small shadow', 32)
save('expl.4.1', b)
LV = '#e9f7b8'  # the veins of a leaf held to the light
b = path('M0,0 C-210,-110 -190,-400 0,-500 C190,-400 210,-110 0,0Z', '#86c94f') + tub('M0,0 L0,60', 14, LV) + thin(0, 0, 0, -486, LV, 13)
for i, (y, L) in enumerate(((-40, 88), (-110, 130), (-185, 138), (-260, 126), (-335, 100), (-405, 62))):
    for sd in (-1, 1):
        b += f'<path d="M0,{y} Q{sd * L * .6:.0f},{y - 22} {sd * L},{y - 66}" fill="none" stroke="{LV}" stroke-width="7"/>'
        b += ''.join(f'<path d="M{sd * L * k:.0f},{y - 8 - 50 * k * k:.0f} q{sd * 6},{-22} {sd * 20},{-36}" fill="none" stroke="{LV}" stroke-width="3"/><path d="M{sd * L * k:.0f},{y - 8 - 50 * k * k:.0f} q{sd * 10},{12} {sd * 22},{16}" fill="none" stroke="{LV}" stroke-width="3"/>' for k in (.25, .5, .74))
b = '<rect x="0" y="0" width="800" height="600" fill="#fffbe0"/>' + g(b, 330, 530) + big(660, 170, 'thick vein', 32) + big(660, 206, 'in the middle', 32) + lead(548, 176, 334, 230) + big(660, 420, 'thinner', 32) + big(660, 456, 'veins', 32) + lead(594, 424, 420, 372)
save('expl.5', b)
b = ''
for i, t in enumerate(('flower', 'dry petals', 'tiny brinjal', 'big brinjal')):
    x = 104 + i * 198; b += rect(x - 94, 90, 188, 420, '#ffffff', 12) + tub(f'M{x - 70},150 Q{x},130 {x},190', 7, GREEN) + leaf(x - 50, 146, 80, 26, -20) + big(x, 556, t, 30)
b += flower(104, 280, .78) + path('M284,214 Q302,200 320,214 L330,250 L302,240 L274,250Z', GREEN) + path('M276,246 Q262,300 286,330 Q300,306 306,336 Q326,300 330,246 Q302,262 276,246Z', '#a98a6a') + brinjal(500, 208, .42) + cutbrinjal(698, 216, 1.15)
b += ''.join(arr(x, 52, x + 110, 52, INK, 6) for x in (146, 344, 542))
save('expl.6.0', b, SKY)
half = lambda s: path('M0,-130 C120,-130 150,-30 130,60 C110,140 40,150 0,140 C-14,60 -14,-50 0,-130Z' if s > 0 else 'M0,-130 C-120,-130 -150,-30 -130,60 C-110,140 -40,150 0,140 C14,60 14,-50 0,-130Z', '#f3dd98')
b = g(half(-1), 250, 300, 1.25) + g(half(1), 500, 300, 1.25) + g(path('M0,-30 Q-26,20 0,70 Q16,90 10,50 Q20,10 0,-30Z', '#fffdf0') + leaf(2, -22, 54, 20, -18, '#dff0b8', False) + leaf(4, -22, 54, 20, 30, '#dff0b8', False), 268, 190, 1.15)
b += big(560, 50, 'the tiny new plant', 32) + lead(420, 56, 292, 190) + big(400, 568, 'food for the tiny plant', 32) + lead(330, 534, 200, 390) + lead(470, 534, 590, 390)
save('expl.7', b)
b = f'<rect y="300" width="800" height="300" fill="{SOIL}"/>' + grains(10, 320, 790, 590, 60) + thin(0, 300, 800, 300, INK, 4)
b += moong(130, 360, 2.2) + tub('M390,366 C396,400 372,430 388,480', 9, ROOT) + moong(392, 356, 2.2) + roots(660, 352, .78, 5, 7, 5, 1.25) + tub('M660,352 L660,150', 12, '#a9cf7c') + leaf(660, 156, 96, 34, -60) + leaf(660, 156, 96, 34, 60) + moong(640, 330, 1.5, 30, '#b9b06a')
b += big(130, 90, 'dry seed', 32) + big(390, 90, 'the root comes out', 30) + big(672, 50, 'then the stem', 30) + big(672, 84, 'and leaves', 30) + lead(390, 104, 390, 330) + lead(130, 104, 130, 334)
save('expl.7.0', b, SKY)
b = soilband(370) + roots(400, 370, 1.15, 7, 7, 2) + tub('M400,370 L400,90', 18, GREEN) + ''.join(leaf(400, y, 150, 44, r) for y, r in ((300, -66), (270, 66), (190, -60), (170, 60))) + leaf(400, 100, 90, 32)
b += arr(210, 520, 210, 130, '#1d6fc0', 13) + arr(590, 130, 590, 520, '#d86a08', 13) + big(105, 300, 'water', 36, '#1d6fc0') + big(105, 340, 'goes up', 30, '#1d6fc0') + big(695, 300, 'food', 36, '#b0520a') + big(695, 340, 'goes down', 30, '#b0520a')
save('expl.8', b, SKY)
def pot(x, r, up):
    b = path(f'M{x - 130},330 L{x - 100},560 L{x + 100},560 L{x + 130},330Z', SOIL) + grains(x - 96, 350, x + 96, 545, 24, 9, r=(5, 10)) + rect(x - 142, 312, 284, 26, '#c8623c', 6) + r
    b += tub(f'M{x},314 Q{x},200 {x + (0 if up else 10)},{110 if up else 130}', 13, GREEN if up else '#9db25a')
    if up: return b + leaf(x, 240, 120, 38, -62) + leaf(x, 220, 120, 38, 62) + leaf(x, 160, 110, 34, -52) + leaf(x, 150, 110, 34, 52) + leaf(x, 116, 52, 22)
    return b + droop(x + 4, 200, 120, -1) + droop(x + 4, 190, 120, 1) + droop(x + 8, 134, 100, -1) + droop(x + 10, 134, 100, 1)
save('expl.8.0', pot(210, roots(210, 338, .78, 7, 7, 2), True) + pot(590, tub('M590,338 Q586,380 596,420', 6, ROOT) + tub('M590,350 Q560,374 556,392', 5, ROOT), False) + big(210, 42, 'many roots', 34) + big(590, 42, 'only a few roots', 34))

# ---- games
def pcard(x, y, kind, w=84, h=92):
    c, m = rect(x, y, w, h, '#fff', 8), (x + w / 2, y + h / 2)
    return c + {'r': lambda: roots(m[0], m[1] - 30, .24, 5, 9, 1), 's': lambda: rect(m[0] - 9, m[1] - 34, 18, 68, '#9a7a4a', 5), 'l': lambda: leaf(m[0], m[1] + 34, 68, 22), 'f': lambda: ''.join(circ(m[0] + 15 * math.cos(a * 1.257), m[1] + 15 * math.sin(a * 1.257), 11, '#f2a3c4') for a in range(5)) + circ(*m, 8, '#f6c744'), 'u': lambda: circ(m[0], m[1], 26, ORANGE) + thin(m[0], m[1] - 26, m[0] + 6, m[1] - 36, DGREEN, 5), 'd': lambda: el(m[0] - 13, m[1] - 8, 11, 15, '#8b5a2b', 20) + el(m[0] + 13, m[1] - 4, 11, 15, '#8b5a2b', -20) + el(m[0], m[1] + 18, 11, 14, '#8b5a2b')}[kind]()
b = ''
for j, n in enumerate(('mango tree', 'brinjal plant', 'lotus', 'coconut palm')):
    y = 70 + j * 130; b += big(112, y + 56, n, 27) + ''.join(pcard(222 + i * 94, y, k) for i, k in enumerate('rslfud'))
save('setup.g1.0', b + ''.join(big(264 + i * 94, 50, t, 24) for i, t in enumerate(('roots', 'stem', 'leaves', 'flower', 'fruit', 'seed'))), '#d5ecd0')
b = f'<rect width="800" height="600" fill="#d5ecd0"/>' + ''.join(pcard(x, 500 - i * 84, k, 76, 78) for x in (70, 170, 440) for i, k in enumerate('rslfud'))
save('setup.g1.2', b + big(158, 44, 'player 1: 2 plants', 29) + big(520, 44, 'player 2: 1 plant', 29) + thin(330, 30, 330, 580, '#7fae78', 5) + point(590, 260, .9, -60))
save('setup.g2.2', ''.join(rect(60 + i * 116, 90 + j * 190, 100, 150, '#fff', 10) + ''.join(f'<rect x="{76 + i * 116}" y="{122 + j * 190 + k * 24}" width="{68 - 20 * (k == 3)}" height="5" fill="#b9b6ad"/>' for k in range(4)) + big(110 + i * 116, 228 + j * 190, str(j * 6 + i + 1), 30, RED) for i in range(6) for j in range(2)) + point(694, 448, .8, -10) + big(330, 530, 'count your clue cards', 32), '#d5ecd0')

# ---- experiment
def clothplate(x, y, rx=170, ry=66): return plate(x, y, rx, ry) + path(f'M{x - rx * .72:.0f},{y - ry * .42:.0f} L{x + rx * .7:.0f},{y - ry * .46:.0f} L{x + rx * .74:.0f},{y + ry * .44:.0f} L{x - rx * .7:.0f},{y + ry * .48:.0f}Z', '#fffdf5', 3) + ten(x, y, 42, 28)
def bareplate(x, y, rx=170, ry=66): return plate(x, y, rx, ry) + ''.join(el(a, c, 12, 5, '#a9d6f5') for a, c in ((x - 70, y + 24), (x + 20, y + 2), (x + 92, y + 10), (x - 20, y - 24))) + ten(x, y, 42, 28)
two = clothplate(205, 400) + bareplate(595, 400) + big(205, 515, 'wet cloth', 32) + big(595, 515, 'bare steel', 32)
save('setup.e1.1', two + big(205, 300, '10 seeds', 32) + big(595, 300, '10 seeds', 32) + el(205, 180, 160, 30, STEEL) + el(595, 180, 160, 30, STEEL) + circ(205, 150, 14, STEEL) + circ(595, 150, 14, STEEL) + big(400, 90, 'covers', 30) + lead(350, 94, 260, 160) + lead(450, 94, 540, 160))
save('flow.e1', two + big(400, 120, 'Which sprouts will hold on', 36) + big(400, 166, 'when we turn them upside down?', 36) + q(205, 300, 80) + q(595, 300, 80))
def upside(x, cloth): return el(x, 190, 160, 24, STEEL) + (path(f'M{x - 130},198 L{x + 130},198 L{x + 126},214 L{x - 126},214Z', '#fffdf5', 3) if cloth else '') + f'<path d="M{x - 60},120 C{x - 40},60 {x + 40},60 {x + 62},112" fill="none" stroke="{RED}" stroke-width="8"/>' + arr(x + 56, 98, x + 68, 138) + q(x, 320) + bowl(x, 420, 300, 110)
save('setup.e1.2', upside(205, True) + upside(595, False) + big(205, 574, 'the cloth', 32) + big(595, 574, 'the bare steel', 32))
save('setup.e1.3', clothplate(205, 420) + bareplate(595, 420) + openhand(205, 170, .9, 180) + openhand(595, 170, .9, 180) + ''.join(drop(x + k, y, .8) for k in (0, 390) for x, y in ((150, 300), (190, 330), (230, 300), (262, 336), (180, 372))) + big(400, 560, 'the same water for both', 32))
save('setup.e1.4', el(400, 220, 230, 30, STEEL) + path('M190,228 L610,228 L604,246 L196,246Z', '#fffdf5', 3) + big(400, 60, 'turn the plate over, slowly', 32) + fist(170, 226, .95, 90) + fist(630, 226, .95, -90) + bowl(400, 400, 420, 150) + lead(400, 318, 400, 246) + big(400, 346, 'the cloth is under the plate now', 28) + big(400, 586, 'bowl', 28))
b = plate(260, 470, 210, 70) + path('M120,440 Q250,430 390,450 L440,250 Q330,160 190,210 Z', '#fffdf5') + ''.join(thin(150 + k * 30, 436, 206 + k * 27, 214 - (k * 4 if k < 5 else 34 - k * 3), '#d8d3c2', 2) for k in range(1, 8)) + fist(470, 250, .9, 105 - 180) + big(230, 120, 'look at this side', 30) + lead(250, 132, 290, 250) + big(640, 470, 'then pull one', 30) + big(640, 506, 'sprout slowly', 30)
save('setup.e1.5', b)

# ---- activities
save('setup.a1.0', table(0) + paper(70, 110, 660, 400) + coriander(270, 320, 1.15, 90, True))
save('setup.a1.1', paper(90, 450, 620, 130) + coriander(400, 300, .95) + fist(400, 66, .9, 180) + arr(240, 210, 165, 210) + arr(560, 210, 635, 210))
b = tub('M130,360 Q240,150 350,360', 16, '#8cc152') + fist(130, 380, .95, 25) + fist(350, 380, .95, -25) + big(240, 110, 'bend the stem', 32)
b += frond(620, 250, 58) + point(570, 290, .85, 35) + point(672, 290, .85, -35) + big(620, 110, 'rub a leaf', 32)
save('setup.a1.2', b)
save('setup.a1.3', table(0) + rect(130, 40, 400, 520, '#fff', 4) + coriander(290, 400, 1.12, 0, False) + big(640, 150, 'leaves', 34) + lead(580, 142, 420, 220) + big(640, 330, 'stem', 34) + lead(590, 322, 294, 340) + big(640, 480, 'roots', 34) + lead(588, 472, 330, 462))
win = f'<rect x="120" y="40" width="560" height="500" fill="#dff1fc" stroke="{WOOD}" stroke-width="26"/>' + thin(400, 50, 400, 530, '#c9a66b', 14)
save('setup.a2.0', win + leaf(400, 430, 330, 130, 0, '#a5db7c') + fist(400, 470, 1) + big(590, 110, 'bright sky', 28))
b = table(0) + leaf(150, 330, 540, 170, 78, '#7fc15a') + tub('M150,330 L90,343', 14, '#7fc15a') + big(120, 200, 'start here', 30) + lead(122, 214, 152, 320)
save('setup.a2.1', b + dashed([(190, 306), (440, 254), (505, 165)], RED, 7) + arr(490, 186, 512, 150) + point(505, 178, .95, -28))
b = table(0) + leaf(190, 400, 470, 150, 70, '#7fc15a') + f'<rect x="150" y="70" width="500" height="420" fill="#fff" fill-opacity=".9" stroke="{INK}" stroke-width="4"/>' + tub('M190,400 L120,425', 12, '#7fc15a')
save('setup.a2.2', b + ''.join(thin(300 + k * 26, 340 - k * 9, 330 + k * 26, 268 - k * 9, '#f0a08f', 11) for k in range(5)) + rect(420, 210, 130, 36, RED, 8) + g(fist(0, 0, .95, -50), 500, 250) + arr(300, 200, 380, 170) + arr(300, 200, 250, 218) + big(400, 560, 'the leaf is under the paper', 32))
save('setup.a3.0', plate(400, 400, 300, 110) + bhindi(270, 400, 1.15, -82) + q(400, 250, 130) + big(400, 568, 'What is inside?', 36))
b = table(0) + rect(70, 110, 660, 380, '#d9a566', 20) + bhindi(160, 220, 1.5, -90) + bhindi(160, 390, 1.5, -90) + ''.join(dashed([(x, 170), (x, 270)], RED, 6) for x in (230, 280, 330, 380)) + dashed([(130, 390), (540, 390)], RED, 6)
b += g(path('M0,0 L150,0 Q150,40 110,46 L0,46Z', '#e6ebf2') + rect(-100, 4, 104, 34, '#6e472a', 8), 640, 180, 1, 90) + big(300, 78, 'cut this one across', 30) + big(300, 538, 'cut this one along', 30)
save('setup.a3.1', b)
def star(x, y, s, f=RED, hole='#fff'): return g(f'<polygon points="{" ".join(f"{46 * math.sin(k * 1.2566):.0f},{-46 * math.cos(k * 1.2566):.0f}" for k in range(5))}" fill="{f}" stroke="{f}" stroke-width="16" stroke-linejoin="round"/>' + ''.join(g(f'<ellipse cx="0" cy="-26" rx="9" ry="15" fill="{hole}"/>', 0, 0, 1, k * 72) for k in range(5)), x, y, s)
b = table(0) + rect(380, 50, 380, 480, '#fff', 4) + ''.join(star(x, y, .95) for x, y in ((470, 130), (470, 280), (470, 430))) + plate(180, 420, 150, 70) + el(180, 420, 100, 40, RED) + g(rect(-40, -60, 80, 64, GREEN, 8) + el(0, 4, 40, 14, '#c6e6a0'), 640, 400)
b += fist(640, 300, .95, 180) + g(rect(-40, -60, 80, 64, GREEN, 8) + el(0, 4, 40, 14, RED), 180, 360) + fist(180, 262, .95, 180) + big(180, 540, '1. dip', 32) + big(570, 574, '2. press and lift', 32)
save('setup.a3.2', b)

# ---- project
def green(x, y): return ''.join(seedling(x + k * 30, y, 1, 74 + (k % 2) * 18) for k in (-2, -1, 0, 1, 2))
b = table(480) + cup(430, 170, 280, 320, True, green(430, 222)) + el(150, 330, 70, 42, '#fff') + circ(160, 330, 24, '#6b4a2f') + circ(163, 330, 11, INK) + path('M80,290 Q150,250 222,296', 'none', 8) + arr(236, 330, 296, 334) + big(680, 150, 'look through', 30) + big(680, 186, 'this side', 30) + lead(640, 200, 536, 300)
save('setup.p1.1', b)
b = table(480) + cup(260, 220, 230, 270, True, ''.join(seedling(260 + k * 32, 262, 1.1, 90 + (k % 2) * 20) for k in (-2, -1, 0, 1, 2))) + g(fist(0, 0, 1, -40), 640, 390) + phone(600, 300, 1.25) + g(seedling(0, 30, .5) + rect(-20, 24, 40, 40, SOIL, 4), 600, 290)
save('setup.p1.2', b + dashed([(540, 250), (380, 180)], '#8f8f98', 4) + dashed([(540, 360), (380, 470)], '#8f8f98', 4) + big(400, 80, 'the whole cup in one photo', 32))
def tipped(x, t): return g(cup(0, 0, 190, 200), x, 260, 1, 180) + f'<path d="M{x + 110},60 C{x + 160},90 {x + 160},170 {x + 120},200" fill="none" stroke="{RED}" stroke-width="8"/>' + arr(x + 128, 190, x + 104, 214) + q(x, 400) + big(x, 46, t, 30)
save('setup.p1.3', paper(50, 420, 700, 160) + tipped(200, 'moong cup') + tipped(570, 'only soil'))
save('flow.p1', table(470) + cup(210, 220, 230, 260, True, green(210, 264)) + cup(590, 220, 230, 260) + big(210, 545, 'moong seeds', 32) + big(590, 545, 'only soil', 32) + big(400, 80, 'What do roots do to the soil?', 36))

# ---- challenge
b = table(0) + rect(60, 90, 240, 320, '#8cc152', 4) + big(180, 260, 'paper', 32) + pplant(430, 130, 520) + circ(620, 190, 64, '#f4ead0') + circ(620, 190, 30, WOOD) + big(620, 300, 'tape', 30) + g(el(-26, 150, 24, 32, RED) + el(26, 150, 24, 32, RED) + tub('M-22,120 L26,-20', 9, STEEL) + tub('M22,120 L-26,-20', 9, STEEL) + circ(0, 54, 7, INK), 640, 370, .95) + big(440, 574, 'no roots yet', 32)
save('setup.c1.0', b)
b = table(520) + ricebowl(360, 300, 420, 224, 400, pplant(360, 90, 515), False) + arr(450, 260, 450, 130, RED, 11) + big(610, 180, 'pull slowly', 32) + thin(600, 402, 660, 402) + thin(600, 518, 660, 518) + arr(640, 460, 640, 412, INK, 5) + arr(640, 460, 640, 510, INK, 5) + big(716, 472, '4 cm', 32) + big(360, 575, 'dry rice', 30)
save('setup.c1.1', b)
save('setup.c1.2', table(520) + rect(150, 300, 420, 224, '#eef6fb', 18) + pplant(360, 90, 506) + g(rect(-150, -8, 300, 14, '#d9a566', 4), 360, 508) + g(rect(-120, -7, 240, 14, '#d9a566', 4), 360, 498, 1, 10) + g(rect(-120, -7, 240, 14, '#d9a566', 4), 360, 498, 1, -10) + g(bowl(0, 0, 170, 90), 660, 170, 1, -60) + ''.join(el(x, y, 7, 5, '#fff', r) for x, y, r in ((590, 190, 20), (570, 220, 50), (548, 250, 80), (560, 280, 10), (530, 300, 60), (545, 335, 30), (520, 370, 70), (540, 400, 0), (515, 430, 40), (536, 455, 80))) + big(130, 200, 'strips of card', 29) + lead(150, 214, 230, 496) + big(660, 90, 'pour the rice', 30) + big(360, 575, 'the roots lie flat on the bottom', 30))
b = table(520) + pplant(140, 120, 500) + pplant(400, 120, 400) + rect(392, 396, 16, 110, '#d9a566', 4) + pplant(660, 120, 410) + ''.join(g(rect(-7, 0, 14, 96, '#d9a566', 4), 660, 404, 1, a) for a in (70, 45, 20, -20, -45, -70))
save('setup.c1.3', b + big(140, 568, 'no roots', 30) + big(400, 568, 'one long root', 30) + big(660, 568, 'many strips', 30))

# ---- story: the flower and the tiny brinjal
b = tub('M60,60 Q300,20 760,70', 14, GREEN) + leaf(200, 50, 230, 80, 165) + leaf(420, 46, 200, 70, 200) + tub('M330,46 Q350,90 350,150', 8, GREEN) + flower(350, 270, 1.15, 10) + tub('M640,62 Q650,110 650,160', 8, GREEN) + brinjal(650, 180, .62, '#8a5aa8') + leaf(720, 70, 190, 60, 160)
b += g(el(-30, -36, 34, 18, '#e3f1fb', -30) + el(14, -40, 34, 18, '#e3f1fb', 20) + el(0, 0, 44, 28, '#f6c744') + ''.join(rect(k, -24, 11, 48, INK, 4) for k in (-18, 6)) + circ(46, 0, 19, INK), 312, 300, .95)
save('story.4', b, SKY)
# ---- two pictures of game 1, saved over app/content/media/cards/plant-parts-L1-g1-0-14.jpg and -21.jpg
def pad(x, y, w): return el(x, y, w, w * .46, '#58a046') + ''.join(thin(x, y - 3, round(x + w * .9 * math.cos(a * math.pi / 7)), round(y + w * .41 * math.sin(a * math.pi / 7)), '#a5d27c', 4) for a in range(14)) + el(x, y - 3, w * .09, w * .05, '#a9cf7c')
save('card.14', ''.join(path(f'M{x},{y} q30,-14 60,0 t60,0', 'none', 4, '#5f9fd0') for x, y in ((40, 70), (360, 60), (30, 560), (640, 420), (380, 570))) + pad(230, 190, 170) + pad(600, 210, 150) + pad(390, 410, 230), '#a9d6f5')
b = path('M-10,-10 Q150,120 210,620 L-10,620Z', '#a07a52') + ''.join(path(f'M{-10},{y} Q{60 + k * 14},{y + 14} {84 + k * 24},{y - 4}', 'none', 4, DARK) for k, y in enumerate((150, 250, 350, 450, 550)))
b += ''.join(tub(f'M120,110 Q{x1},{y1} {x2},{y2}', 12, '#e9d79a') + ''.join(circ(round((1 - t) ** 2 * 120 + 2 * t * (1 - t) * x1 + t * t * x2) + d, round((1 - t) ** 2 * 110 + 2 * t * (1 - t) * y1 + t * t * y2) + e, 11, '#fff3c4') for t in (.34, .46, .58, .7, .82, .94) for d, e in ((-9, 12), (9, -12))) for x1, y1, x2, y2 in ((420, -10, 720, 90), (420, 70, 730, 210), (400, 140, 690, 330), (360, 200, 600, 440), (300, 240, 470, 530)))
save('card.21', b + path('M90,90 Q240,30 400,60 Q250,80 130,140Z', '#8a9a4a'), SKY)

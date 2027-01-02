"""Pictures for Animal body plans L4 (sci.animals.body-plans.L4).
python3 app/build/drawings_py/rw_body_plans_l4.py <out dir>   writes <slot key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, curve, ant
from l45_h4 import rect, path, dashed, thin, fish, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, CREAM
from l5_two_strands import big, TEAL

out = {}
SKIN, SEA, DOUGH, WOOD, SHELL, SOFT = '#c98d62', '#cfeaf2', '#ecd09a', '#e0b56a', '#d08a4e', '#d9c19a'
def put(key, body, bg=CREAM): out[key] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def P(cx, cy, r, a): return cx + r * math.cos(a), cy + r * math.sin(a)
def dline(x1, y1, x2, y2, c=RED, w=5): return dashed([(x1, y1), (x2, y2)], c, w)
def box(x, y, w, h, f='#fffdf5'): return rect(x, y, w, h, f, 14)
def lab(x, y, s, x2, y2, a='middle', size=26):  # a name with a thin line to the thing
    return thin(x2[0], x2[1], y2[0], y2[1], INK, 3) + big(x, y, s, size, a=a)

# ---- animals
def anem_top(cx, cy, r, n=16, f='#f08a8a'):
    b = ''
    for k in range(n):
        a = 2 * math.pi * k / n; x, y = P(cx, cy, r * .68, a)
        b += el(round(x, 1), round(y, 1), r * .32, r * .075, f if k % 2 else '#f7b3a8', round(math.degrees(a), 1))
    return b + circ(cx, cy, r * .42, '#d95f5f') + el(cx, cy, r * .16, r * .07, '#7c2434')
def anem_side(x, y, s=1, net=False):  # foot at y
    b = ''
    for k in range(9):
        t = (k - 4) / 4; b += path(f'M{t*62:.0f},-150 Q{t*90:.0f},-215 {t*135:.0f},{-232+abs(t)*45:.0f}', 'none', 17) + path(f'M{t*62:.0f},-150 Q{t*90:.0f},-215 {t*135:.0f},{-232+abs(t)*45:.0f}', 'none', 10, '#f7b3a8')
    b += path('M-70,0 Q-52,-70 -72,-150 Q0,-178 72,-150 Q52,-70 70,0Z', '#f08a8a') + el(0, -152, 34, 11, '#7c2434')
    return g(b, x, y, s)
def jelly_side(x, y, s=1):  # middle of the rim at y
    b = ''.join(path(f'M{dx},0 q{-12 if k%2 else 12},45 0,90 q{12 if k%2 else -12},35 0,70', 'none', 4, '#7a6bb0') for k, dx in enumerate(range(-105, 106, 30)))
    b += path('M-22,0 Q-34,60 -18,112 M22,0 Q34,60 18,112', 'none', 14, '#b9a7e0')
    b += path('M-120,4 Q-120,-120 0,-120 Q120,-120 120,4 Q60,20 0,4 Q-60,20 -120,4Z', '#d8cdf2') + el(0, 8, 24, 9, '#7c2434')
    return g(b, x, y, s)
def jelly_top(cx, cy, r):
    b = ''.join(line([P(cx, cy, r, a), P(cx, cy, r * 1.14, a)], 3, 'stroke="#7a6bb0"') for a in [k * math.pi / 20 for k in range(40)])
    b += circ(cx, cy, r, '#d8cdf2')
    for k in range(4):
        x, y = P(cx, cy, r * .42, k * math.pi / 2 + math.pi / 4); b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({k*90+45+90})">' + path(f'M{-r*.17:.0f},{r*.1:.0f} A{r*.17:.0f},{r*.19:.0f} 0 1 1 {r*.17:.0f},{r*.1:.0f}', 'none', 9, '#9b7fd0') + '</g>'
    return b
B_ = math.log(2) / (2 * math.pi)
def shell(cx, cy, R, turns=3.5, f=SHELL, flip=1):  # a true spiral; the opening is a flat line on the right, facing down
    te = 2 * math.pi * turns; r = lambda t: R * math.exp(B_ * (t - te)); pt = lambda t: (round(cx + flip * r(t) * math.cos(t - te), 1), round(cy + r(t) * math.sin(t - te), 1))
    o = [pt(te - 2 * math.pi * k / 60) for k in range(61)]
    w = [pt(te - 2 * math.pi - (te - 2 * math.pi) * k / 90) for k in range(91)]
    return poly(o, f) + line(w, 4)
def snail(x, y, s=1, cone=False):  # foot on y, head to the right
    b = path('M-190,0 Q-120,-46 -40,-50 L70,-52 Q112,-60 130,-112 Q150,-140 182,-122 Q204,-96 176,-66 Q160,-20 150,0Z', SOFT)
    b += line([(160, -128), (178, -186)], 7) + line([(180, -122), (216, -170)], 7) + dot(178, -188, 9) + dot(217, -172, 9) + line([(194, -92), (214, -84)], 5)
    b += poly([(-62, -50), (62, -50), (4, -430)], SHELL) + ''.join(path(f'M{-62+k*9.4:.0f},{-50-k*54} q{62-k*9.4:.0f},20 {(62-k*9.4)*2:.0f},0', 'none', 3) for k in range(1, 6)) if cone else shell(-22, -116, 104)
    return g(b, x, y, s)
def gecko(x, y, s=1, rot=0):  # from above, head to the right
    b = ''
    for sg in (-1, 1):
        for bx, dx in ((62, 42), (-58, -42)):
            hx, hy = bx + dx, sg * 92; b += line([(bx, sg * 20), (bx + dx * 1.1, sg * 52), (hx, hy)], 13) + ''.join(line([(hx, hy), (hx + 20 * math.cos(a), hy + sg * 20 * math.sin(a))], 5) + dot(round(hx + 21 * math.cos(a), 1), round(hy + sg * 21 * math.sin(a), 1), 5) for a in (.1, .7, 1.4, 2.1, 2.8))
    b += path('M-70,-24 Q-160,-14 -250,0 Q-160,14 -70,24Z', '#c9a877') + el(0, 0, 92, 34, '#d9bb8a') + path('M78,-20 Q110,-40 150,-20 Q176,0 150,20 Q110,40 78,20Z', '#d9bb8a')
    return g(b + dot(134, -21, 7) + dot(134, 21, 7), x, y, s, rot)
def fish_top(x, y, s=1, rot=0, bend=0):  # from above, head to the right
    b = path('M40,-34 L-8,-84 L-20,-30Z', '#d98a2a') + path('M40,34 L-8,84 L-20,30Z', '#d98a2a')
    b += path(f'M150,0 Q110,-46 20,-42 Q-70,-34 -130,{bend*.5-6} L-205,{bend*1.1-5} L-205,{bend*1.1+5} L-130,{bend*.5+6} Q-70,34 20,42 Q110,46 150,0Z', '#e0a64a')
    return g(b + circ(108, -27, 9, '#fff') + circ(108, 27, 9, '#fff') + dot(111, -28, 5) + dot(111, 28, 5), x, y, s, rot)
def crow(x, y, s=1):  # from above, head up
    k = '#39405e'
    b = path('M-20,-30 Q-110,-70 -165,-10 Q-120,0 -100,30 Q-60,20 -18,50Z', k) + path('M20,-30 Q110,-70 165,-10 Q120,0 100,30 Q60,20 18,50Z', k) + poly([(-14, 70), (14, 70), (34, 135), (-34, 135)], k) + el(0, 10, 32, 76, k)
    return g(b + poly([(-9, -96), (9, -96), (0, -130)], '#6c6c78') + circ(0, -78, 25, k) + dot(-13, -88, 4, '#fff') + dot(13, -88, 4, '#fff'), x, y, s)
def centipede(x, y, n=11, s=1):  # from above, head up
    b = ''
    for k in range(n): b += line([(-16, k * 30), (-46, k * 30 - 8), (-66, k * 30 + 12)], 4) + line([(16, k * 30), (46, k * 30 - 8), (66, k * 30 + 12)], 4)
    b += line([(-8, -40), (-34, -86)], 4) + line([(8, -40), (34, -86)], 4)
    return g(b + ''.join(rect(-21, k * 30 - 14, 42, 28, '#d9622b', 9) for k in range(n)) + circ(0, -30, 21, '#b94a1c') + dot(-9, -38, 4) + dot(9, -38, 4), x, y, s)
def star(cx, cy, r, dots=True, rot=-90):
    a = [math.radians(rot + 36 * k) for k in range(10)]; pts = [P(cx, cy, r if k % 2 == 0 else r * .44, t) for k, t in enumerate(a)]
    b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="#f28c4a" stroke="{INK}" stroke-width="{max(4, r*.06):.0f}" stroke-linejoin="round"/>'
    if dots: b += ''.join(dot(round(P(cx, cy, r * q, a[k])[0], 1), round(P(cx, cy, r * q, a[k])[1], 1), max(2, r * .03), '#fff') for k in range(0, 10, 2) for q in (.2, .36, .52, .68))
    return b
def larva(x, y, s=1, inner=False, shrink=False):  # front end up, two matching sides with wavy bands of hairs
    b = path('M0,-130 C36,-128 40,-86 50,-66 C96,-60 92,-22 62,-10 C104,4 104,54 66,58 C70,104 34,126 0,126 C-34,126 -70,104 -66,58 C-104,54 -104,4 -62,-10 C-92,-22 -96,-60 -50,-66 C-40,-86 -36,-128 0,-130Z', '#e6f6fb')
    b += path('M0,-104 C22,-100 24,-70 32,-52 C64,-46 62,-30 38,-16 C70,10 70,36 44,44 C44,84 24,102 0,102 C-24,102 -44,84 -44,44 C-70,36 -70,10 -38,-16 C-62,-30 -64,-46 -32,-52 C-24,-70 -22,-100 0,-104Z', 'none', 5, '#3aa6c4')
    b += el(0, 6, 13, 34, '#f6cf9a')
    return g(b + (star(0, 62, 38, False) if inner else ''), x, y, s)
def prawn(x, y, s=1, col=False):  # from the side, head to the left
    F = ['#f6a04a', '#f2c14e', '#a9cf6a', '#7cc0e0', '#b39ddb', '#f29bb0'] if col else ['#f3b196'] * 6
    b = path('M-170,-40 Q-250,-90 -330,-40 M-172,-34 Q-250,-40 -318,20', 'none', 5) + ''.join(line([(-110 + k * 34, 26), (-136 + k * 34, 74), (-112 + k * 30, 124)], 7) for k in range(5))
    seg = [(70, -8, 8), (126, 0, 20), (178, 22, 36), (220, 58, 54), (244, 104, 74), (250, 154, 90)]
    for (a, c, r) in seg[:5]:
        t = math.radians(r); nx, ny = -math.sin(t), math.cos(t); b += line([(round(a + nx * 44), round(c + ny * 44)), (round(a + nx * 84 - 16), round(c + ny * 84))], 9)
    b += poly([(236, 182), (200, 250), (236, 262), (262, 250), (290, 256), (270, 180)], '#e8845c')
    for (a, c, r), f in reversed(list(zip(seg, F))): b += el(a, c, 36, 50 - abs(r) * .12, f, r)
    b += path('M52,-54 Q-60,-82 -130,-44 L-214,-62 L-150,-20 Q-170,0 -140,20 Q-60,52 52,44 Q70,0 52,-54Z', '#f3b196')
    return g(b + circ(-136, -30, 10, INK), x, y, s)
def person(x, y, s=1, shirt=TEAL, hair=True):  # from the front, feet at y
    b = rect(-34, -120, 26, 112, '#4b5a8a', 8) + rect(8, -120, 26, 112, '#4b5a8a', 8) + el(-22, -4, 20, 9, SKIN) + el(22, -4, 20, 9, SKIN)
    b += line([(-44, -215), (-78, -130)], 22) + line([(44, -215), (78, -130)], 22) + line([(-44, -215), (-78, -130)], 15, f'stroke="{SKIN}"') + line([(44, -215), (78, -130)], 15, f'stroke="{SKIN}"') + rect(-46, -232, 92, 124, shirt, 20)
    b += rect(-11, -250, 22, 24, SKIN, 6) + path('M-46,-290 Q-50,-346 0,-346 Q50,-346 46,-290 L46,-262 L-46,-262Z', '#2b2230') + el(0, -284, 37, 41, SKIN) + path('M-38,-292 Q-26,-322 0,-322 Q26,-322 38,-292 Q30,-334 0,-334 Q-30,-334 -38,-292Z', '#2b2230')
    return g(b + dot(-14, -284, 5) + dot(14, -284, 5) + path('M-12,-262 Q0,-252 12,-262', 'none', 4), x, y, s)
def hand(x, y, s=1, f=SKIN, rot=0):  # palm towards us, fingers up, thumb on the left
    b = rect(-52, 120, 104, 130, f, 20)
    for dx, h, r in ((-52, 138, -6), (-17, 160, -2), (18, 150, 3), (52, 118, 8)): b += f'<g transform="rotate({r} {dx} 0)">' + rect(dx - 16, -h, 32, h + 40, f, 16) + '</g>'
    b += f'<g transform="rotate(-44 -60 90)">' + rect(-80, -30, 38, 140, f, 19) + '</g>'
    b += f'<path d="M-68,0 Q-78,120 -50,150 L50,150 Q78,110 70,0 Q0,-24 -68,0Z" fill="{f}"/>' + path('M-70,20 Q-78,70 -74,90 M-50,150 Q-62,140 -66,126 M50,150 Q78,110 70,0', 'none', 4)
    return g(b, x, y, s, rot)
def roller(x, y, r1, r2, L=170, rot=0, s=1):  # ball radii in units where 1 cm = 10
    return g(rect(-L / 2, -5, L, 10, YEL, 4) + circ(-L / 2, 0, r1, DOUGH) + circ(L / 2, 0, r2, DOUGH), x, y, s, rot)
def cone(x, y, h, w=60): return path(f'M{x-w/2},{y} L{x},{y-h} L{x+w/2},{y} Q{x},{y+9} {x-w/2},{y}Z', DOUGH)
def coil(cx, cy, R, n=4, w=22):
    pts = [(round(cx + (w * .5 + (R - w * .5) * t / (2 * math.pi * n)) * math.cos(t), 1), round(cy + (w * .5 + (R - w * .5) * t / (2 * math.pi * n)) * math.sin(t), 1)) for t in [2 * math.pi * n * k / 120 for k in range(121)]]
    return circ(cx, cy, R + 3, DOUGH) + line(pts, 4)
def ruler(x, y, L, h=34, n=10, rot=0): return g(rect(0, 0, L, h, '#ffe08a', 3) + ''.join(thin(L * k / n, 0, L * k / n, 14 if k % 5 else 20, INK, 3) for k in range(1, n)), x, y, 1, rot)
def pencil(x, y, rot=-20, s=1, f=YEL): return g(rect(-70, -9, 120, 18, f, 2) + poly([(50, -9), (82, 0), (50, 9)], '#f3dcb0') + poly([(72, -3), (82, 0), (72, 3)], INK) + rect(-84, -9, 16, 18, PINK, 3), x, y, s, rot)
def book(x, y): return rect(x - 48, y - 60, 96, 120, '#fffdf5', 6) + rect(x - 48, y - 60, 16, 120, RED, 4) + ''.join(thin(x - 22, y - 32 + k * 22, x + 38, y - 32 + k * 22, '#8fb3d9', 3) for k in range(4))
def scissors(x, y, s=1): return g(line([(-10, 8), (74, -34)], 8) + line([(-10, -8), (74, 34)], 8) + circ(-32, 22, 20, RED) + circ(-32, -22, 20, RED) + circ(-32, 22, 9, CREAM) + circ(-32, -22, 9, CREAM) + dot(6, 0, 5), x, y, s)
def bag(x, y, s=1): return g(path('M-44,-100 Q-44,-150 -18,-150 Q6,-150 6,-100 M-6,-100 Q-6,-150 18,-150 Q44,-150 44,-100', 'none', 6) + path('M-72,-100 L72,-100 L62,20 L-62,20Z', '#dccf9a'), x, y, s)
def pin(x, y, L=300): return rect(x - L / 2 - 46, y - 9, L + 92, 18, BROWN, 9) + rect(x - L / 2, y - 20, L, 40, WOOD, 14)
def lump(x, y, s=1): return g(path('M-58,26 Q-70,-22 -24,-34 Q16,-50 50,-20 Q72,10 52,26Z', DOUGH), x, y, s)
def things(items, cols=3):  # a things-needed picture
    b, rows = '', math.ceil(len(items) / cols); ch = 600 / rows
    for k, (f, name) in enumerate(items):
        r = k // cols; n = min(cols, len(items) - r * cols); cx = 800 / n * (k - r * cols + .5); cy = ch * r + ch * .42
        b += f(cx, cy) + big(cx, ch * r + ch * .88, name, 25)
    return b

# ---- opening
put('hook', big(200, 42, 'one line gives matching halves', 24) + crow(115, 205, .6) + g(fish_top(0, 0, .6, -90), 310, 190) + g(ant(), 120, 465, .78, 90) + person(310, 588, .7)
    + dline(115, 100, 115, 300) + dline(310, 75, 310, 320) + dline(120, 345, 120, 575) + dline(310, 340, 310, 592)
    + thin(415, 20, 415, 580, '#b9ab86', 3) + jelly_top(608, 300, 135) + big(608, 505, 'a jellyfish from above', 25) + big(608, 538, '(not to scale)', 23), '#eef6ea')
def cat(x, y, s=1):  # from above, head up
    f = '#e6a95c'; b = path('M0,120 Q10,190 -34,222', 'none', 22) + path('M0,120 Q10,190 -34,222', 'none', 15, f)
    for sg in (-1, 1): b += el(sg * 48, -36, 15, 34, f, -sg * 24) + el(sg * 52, 92, 17, 36, f, sg * 20)
    b += el(0, 30, 52, 104, f) + poly([(-46, -126), (-40, -176), (-10, -142)], f) + poly([(46, -126), (40, -176), (10, -142)], f) + circ(0, -106, 48, f) + el(0, -148, 8, 6, PINK)
    return g(b + ''.join(path(f'M-42,{yy} Q0,{yy-16} 42,{yy}', 'none', 7, '#b9722c') for yy in (0, 34, 68)) + dot(-20, -134, 5) + dot(20, -134, 5), x, y, s)
put('summary', star(215, 290, 165) + cat(585, 290, 1.15) + big(215, 560, 'a starfish', 28) + big(585, 580, 'a cat', 28), '#e8f3ef')
put('intro', star(400, 305, 165) + ''.join(arrow(*[round(v) for v in P(400, 305, 185, t)], *[round(v) for v in P(400, 305, 232, t)]) for t in [math.radians(-90 + 72 * k) for k in range(5)]) + big(400, 40, 'A starfish from above', 27) + big(400, 580, 'each arrow: a way she can walk', 26), SEA)
# ---- flashcards
def spiralline(cx, cy, R, turns=3.5):
    te = 2 * math.pi * turns; return line([(round(cx + R * math.exp(B_ * (t - te)) * .86 * math.cos(t - te), 1), round(cy + R * math.exp(B_ * (t - te)) * .86 * math.sin(t - te), 1)) for t in [te * k / 120 for k in range(121)]], 7, f'stroke="{RED}"')
put('term.6', snail(400, 500, 1.7) + spiralline(400 - 22 * 1.7, 500 - 116 * 1.7, 104 * 1.7) + big(400, 560, 'the red line follows the coil', 27), '#e3f1d4')
put('term.7', larva(250, 290, 1.5) + star(570, 320, 120) + big(250, 540, 'larva: two matching sides', 25) + big(590, 540, 'adult: five arms', 25) + big(400, 580, 'The larva is drawn much larger than life.', 23), SEA)
heart = path('M330,150 Q300,110 330,70 L392,70 Q400,110 396,140 Q470,80 560,140 Q630,210 580,330 Q520,450 400,520 Q270,440 230,320 Q210,200 330,150Z', '#d9605a') + path('M322,210 Q380,190 388,250 L388,420 Q310,370 290,300 Q280,230 322,210Z', '#9e2b36') + path('M430,210 Q500,170 530,240 Q530,330 430,420Z', '#9e2b36')
put('term.11', heart + thin(590, 300, 660, 300, INK, 3) + big(668, 292, 'muscle', 25, a='start') + big(668, 322, 'wall', 25, a='start') + thin(290, 300, 150, 300, INK, 3) + big(80, 292, 'smooth', 25) + big(80, 322, 'lining', 25) + big(400, 45, 'A heart, cut open', 28) + big(400, 575, 'the two spaces inside hold blood', 25))
# ---- cards
def four(b4, names): return ''.join(box(20 + 390 * (k % 2), 15 + 292 * (k // 2), 370, 278) + b + big(205 + 390 * (k % 2), 275 + 292 * (k // 2), n, 27) for k, (b, n) in enumerate(zip(b4, names)))
put('expl.0', four([anem_top(205, 130, 105), crow(595, 138, .72) + dline(595, 30, 595, 245), g(centipede(0, 0, 9, .8), 100, 425, 1, -90), snail(595, 530, .78)], ['rings', 'two halves', 'segments', 'a spiral']))
R_ = [('sea anemone', 'no', 'no', 'no', 'no'), ('crow', 'yes', 'yes', 'no', 'no'), ('centipede', 'yes', 'yes', 'yes', 'no'), ('snail', 'yes', 'yes', 'no', 'yes')]
b = box(15, 20, 770, 560); hd = [('front', 'end?'), ('left matches', 'right?'), ('parts repeat', 'in a row?'), ('spiral', 'shell?')]; X = [270, 402, 564, 706]
for (h1, h2), x in zip(hd, X): b += big(x, 70, h1, 24) + big(x, 102, h2, 24)
for k, r in enumerate(R_):
    y = 190 + 105 * k; b += thin(15, y - 65, 785, y - 65, INK, 3) + big(112, y, r[0], 26)
    for v, x in zip(r[1:], X): b += (rect(x - 45, y - 36, 90, 52, '#bfe3b4', 12) if v == 'yes' else '') + big(x, y, v, 27)
put('expl.0.0', b)
b = anem_top(400, 290, 230)
for k in range(4): a = math.radians(22.5 * 2 * k); p, q = P(400, 290, 262, a), P(400, 290, 262, a + math.pi); b += dline(round(p[0]), round(p[1]), round(q[0]), round(q[1]))
put('expl.1.0', b + big(400, 588, 'a sea anemone from above', 26), SEA)
put('expl.1.1', rect(-10, 490, 410, 130, '#9a93a0', 0) + anem_side(205, 492, 1.15) + jelly_side(595, 265, 1.15) + thin(400, 0, 400, 600, INK, 3) + big(205, 560, 'a sea anemone on a rock', 26, '#fff') + big(595, 560, 'a jellyfish, drifting', 26)
    + lab(70, 170, 'mouth', (100, 180), (178, 308)) + lab(595, 62, 'mouth, underneath', (500, 340), (580, 282)).replace('x="595" y="62"', 'x="458" y="350"').replace('mouth, underneath', 'mouth') + big(595, 100, 'bell', 25) + lab(205, 60, 'tentacles', (205, 72), (205, 205)) + lab(715, 520, 'tentacles', (712, 496), (690, 430)), SEA)
shrimp = lambda x, y, r=0: g(path('M-14,4 Q-4,-14 12,-4 Q16,6 8,12', 'none', 7, '#d9622b'), x, y, 1, r)
b = anem_top(400, 300, 150)
for k in range(8): a = math.radians(45 * k + 22); p, q = P(400, 300, 235, a), P(400, 300, 172, a); m = P(400, 300, 262, a); b += arrow(round(p[0]), round(p[1]), round(q[0]), round(q[1])) + shrimp(round(m[0]), round(m[1]))
put('expl.2', b + big(400, 585, 'food can come from every side', 27), SEA)
import random
random.seed(5); nodes = []
for yy in range(-10, -150, -23):
    w = 50; nodes += [(round(xx + random.uniform(-6, 6)), round(yy + random.uniform(-6, 6))) for xx in range(-w, w + 1, 25)]
net = ''.join(thin(a[0], a[1], c[0], c[1], '#3a2a6e', 1.6) for i, a in enumerate(nodes) for c in nodes[i + 1:] if math.dist(a, c) < 33)
net += ''.join(path(f'M{t*50:.0f},-145 Q{t*88:.0f},-212 {t*130:.0f},{-226+abs(t)*45:.0f}', 'none', 1.8, '#3a2a6e') for t in [(k - 4) / 4 for k in range(9)]) + ''.join(dot(a, c, 3.4, '#3a2a6e') for a, c in nodes)
put('expl.2.0', rect(-10, 510, 820, 100, '#9a93a0', 0) + anem_side(400, 512, 2).replace('#f08a8a', '#fbd3cd').replace('#f7b3a8', '#fde6e0') + g(net, 400, 512, 2) + lab(708, 300, 'net of', (620, 330), (492, 360)) + big(708, 332, 'nerve cells', 26) + big(400, 570, 'rock', 26, '#fff'), SEA)
put('expl.3', fish(215, 300, 1.05) + big(38, 385, 'front end', 24, a='start') + big(440, 385, 'tail end', 24) + big(215, 195, 'back', 25) + big(215, 410, 'belly', 25) + big(215, 60, 'from the side', 27) + thin(500, 20, 500, 580, '#8fb7c4', 3)
    + fish_top(660, 300, .95, -90) + dline(660, 110, 660, 525) + big(655, 60, 'from above', 27) + big(548, 420, 'left', 25) + big(752, 420, 'right', 25), SEA)
put('expl.3.0', box(20, 20, 375, 560) + box(405, 20, 375, 560) + gecko(207, 300, .95, -90) + gecko(592, 300, .95, -90) + dline(207, 100, 207, 545) + dline(440, 300, 745, 300) + big(207, 72, 'the halves match', 26) + big(592, 72, "the halves don't match", 26))
put('expl.4', fish(430, 300, 1.45) + path('M258,262 Q262,232 300,232 Q334,238 322,262 Q290,280 258,262Z', '#f4a6b8', 3) + circ(270, 290, 13, '#fff') + dot(267, 290, 6) + dot(228, 280, 5) + lab(330, 110, 'brain', (325, 122), (300, 238)) + lab(145, 140, 'eye', (160, 152), (262, 282)) + lab(85, 215, 'nostril', (132, 222), (224, 278)) + lab(85, 420, 'mouth', (100, 395), (214, 318)) + arrow(620, 510, 440, 510) + big(540, 560, 'she swims this way', 27) + big(540, 70, 'The front end of a fish', 27), SEA)
def boat(oars, rot=0):
    b = ''
    for sg in oars: b += line([(5, sg * 26), (-25, sg * 105)], 7) + el(-29, sg * 116, 9, 20, WOOD, sg * 20)
    return g(path('M95,0 Q50,-38 -60,-32 L-72,0 L-60,32 Q50,38 95,0Z', BROWN) + rect(-20, -24, 16, 48, WOOD, 3) + circ(2, 0, 16, '#2b2230') + b, 0, 0, 1, rot)
put('expl.5', thin(400, 20, 400, 580, '#7fb9cc', 3) + dline(200, 540, 200, 300, INK, 5) + g(boat((-1, 1), -90), 200, 210) + big(200, 50, 'both oars pull', 27) + big(200, 580, 'straight', 27)
    + path('M490,540 Q490,330 610,255', 'none', 5, INK, 'stroke-dasharray="9 9"') + g(boat((-1,), -22), 665, 232) + big(600, 50, 'only the left oar pulls', 27) + big(600, 580, 'she turns to the right', 27), SEA)
put('expl.5.0', ''.join(fish_top(x, 255, 1.0, -90, bd) for x, bd in ((210, 62), (590, -62))) + arrow(190, 500, 105, 500) + arrow(610, 500, 695, 500) + big(210, 550, 'the tail swings left', 25) + big(590, 550, 'then just as far right', 25) + big(400, 50, 'One fish from above, at two moments', 26), SEA)
put('expl.5.1', thin(400, 20, 400, 580, '#c9b98a', 3) + dline(200, 520, 200, 240, INK, 5) + roller(200, 540, 20, 20) + roller(200, 210, 20, 20) + big(200, 50, 'equal balls', 27) + big(200, 110, 'nearly straight', 25)
    + roller(530, 540, 20, 11) + path('M530,520 Q535,330 655,258', 'none', 5, INK, 'stroke-dasharray="9 9"') + roller(672, 250, 20, 11, 170, 62) + big(600, 50, 'big left, small right', 27) + big(600, 110, 'curves to the right', 25), '#f3ead0')
put('expl.6', ''.join(box(12 + 262 * k, 90, 252, 400, '#dff1f6') for k in range(3)) + larva(138, 290, 1.15) + larva(400, 290, 1.15, True) + rect(540, 410, 244, 78, '#d9c48f', 6) + star(662, 330, 92) + big(138, 530, '1. larva with', 25) + big(138, 562, 'two sides', 25) + big(400, 530, '2. a star grows', 25) + big(400, 562, 'inside her', 25) + big(662, 530, '3. a young', 25) + big(662, 562, 'starfish', 25) + big(400, 50, 'A starfish grows up (not to scale)', 27))
put('expl.6.0', path('M400,560 L400,490 L130,490 L130,205 M400,490 L530,490 L530,390 L330,390 L330,205 M530,390 L640,390 L640,300 L520,300 L520,205 M640,300 L715,300 L715,205', 'none', 7, TEAL) + jelly_side(130, 108, .55) + star(330, 125, 62) + fish(508, 130, .42) + person(715, 190, .42) + big(130, 32, 'jellyfish', 25) + big(330, 32, 'starfish', 25) + big(512, 32, 'fish', 25) + big(715, 24, 'human', 23)
    + circ(400, 490, 9, RED) + circ(530, 390, 9, RED) + circ(640, 300, 9, RED) + big(60, 555, 'long ago', 25, a='start') + big(790, 560, 'red dot: shared ancestors', 24, a='end'))
def worm(widths, hts, x0, y):  # segments of given widths; front on the right
    b, x = '', x0
    for k, (w, h) in enumerate(zip(widths, hts)):
        b += line([(x + w / 2 - 5, y + h / 2), (x + w / 2 - 9, y + h / 2 + 12)], 3) + rect(x, y - h / 2, w, h, '#e0958c' if k % 2 else '#d98076', min(12, w / 2)); x += w
    return b, x
N = 14
b = rect(-10, 0, 820, 620, '#b58a5e', 0)
for k, (nm, ws, hs, x0) in enumerate([('1. the front stretches', [26] * 8 + [46] * 6, [54] * 8 + [34] * 6, 100), ('2. the front grips', [34] * 8 + [26] * 6, [42] * 8 + [62] * 6, 148), ('3. the back is pulled up', [26] * 14, [54] * 14, 212)]):
    y = 130 + 190 * k; w, xe = worm(ws, hs, x0, y); b += w + big(40, y - 62, nm, 27, '#fff', 'start') + thin(40, y + 62, 760, y + 62, '#8a633c', 3)
put('expl.7.0', b + big(700, 110, 'front end', 24, '#fff') + arrow(655, 135, 745, 135))
put('expl.8', prawn(430, 240, 1.15, True) + lab(110, 90, 'feelers', (110, 102), (110, 168)) + lab(290, 480, 'walking legs', (290, 452), (330, 388)) + lab(520, 500, 'swimming legs', (545, 474), (572, 352)) + lab(700, 590, 'tail fan', (705, 562), (722, 534)) + lab(560, 90, 'six segments of the tail part', (600, 104), (590, 178)), SEA)
b = g(ant('#c96f4a', '#f2c14e', '#a9794a'), 430, 300, 2, 0)
b += ''.join(thin(430 + 2 * x, 262, 430 + 2 * x, 338, INK, 3) for x in (-30, -8))
put('expl.8.0', b + big(245, 420, 'head', 27) + lab(395, 62, 'thorax: 3 segments,', (404, 102), (404, 252)) + big(395, 94, '3 pairs of legs', 26) + big(602, 420, 'abdomen', 27) + big(430, 585, 'an ant from above', 26), '#eef6ea')
b = ''; pts = []
for k in range(24):
    t = k / 23; x = 330 + 34 * math.sin(t * 2 * math.pi * 1.02 + .5); y = 55 + 490 * t; pts.append((x, y, 20 + 15 * t))
for k in range(7, 19):
    x, y, w = pts[k]; n = k - 7; r = 120 + 62 * math.sin((n + 2) / 13 * math.pi)
    b += path(f'M{x:.0f},{y:.0f} q{r*.7:.0f},-16 {r:.0f},{34 - (n > 8) * 10}', 'none', 15) + path(f'M{x:.0f},{y:.0f} q{r*.7:.0f},-16 {r:.0f},{34 - (n > 8) * 10}', 'none', 8, '#fff3d6')
b += ''.join(rect(round(x - w), round(y - 8), round(2 * w), 16, '#fff3d6', 6) for x, y, w in pts)
put('expl.8.1', b + lab(130, 120, 'one bone of', (205, 130), (322, 118)) + big(130, 150, 'the backbone', 26) + lab(660, 200, 'a rib', (620, 204), (505, 262)) + big(560, 90, 'front', 26) + big(150, 300, 'back', 26) + big(640, 560, 'seen from the side', 25), '#e7eef6')
b = ''
for x, R, t, n in ((105, 48, 1.9, 'small'), (300, 96, 2.9, 'older'), (590, 178, 3.79, 'oldest')): b += shell(x, 300, R, t)
put('expl.9.0', big(400, 45, 'One shell at three ages', 28) + b + big(105, 540, 'small', 27) + big(300, 540, 'bigger', 27) + big(590, 540, 'biggest', 27) + lab(560, 110 - 15, 'the tip: oldest part', (575, 106), (588, 292)) + thin(735, 400, 728, 306, INK, 3) + big(700, 430, 'the opening:', 24) + big(700, 460, 'newest part', 24), '#e3f1d4')
put('expl.9.1', rect(-10, 520, 820, 100, '#8fc46a', 0) + snail(195, 522, .88, True) + snail(590, 522, .88) + big(190, 575, 'a straight shell (made up)', 25) + big(590, 575, 'a coiled shell', 25), SEA)
def tile(x, y, w=92, h=70): return rect(x, y, w, h, '#f6c3b2', 16) + circ(x + w / 2, y + h / 2, 12, '#a04a5a')
put('expl.10', tile(70, 250, 120, 92) + big(130, 400, 'one cell', 27) + arrow(225, 296, 300, 296) + ''.join(tile(340 + 100 * c + (46 if r % 2 else 0) - 10, 120 + 76 * r, 98, 74) for r in range(5) for c in range(4)) + big(560, 560, 'many of them joined: a tissue', 27) + big(400, 60, 'Skin cells, drawn far larger than life', 27))
def mcell(x, y, L, h): return path(f'M{x},{y} Q{x+L*.2:.0f},{y-h} {x+L/2:.0f},{y-h} Q{x+L*.8:.0f},{y-h} {x+L},{y} Q{x+L*.8:.0f},{y+h} {x+L/2:.0f},{y+h} Q{x+L*.2:.0f},{y+h} {x},{y}Z', '#e2766e') + el(x + L / 2, y, 16, 7, '#7c2434')
put('expl.10.0', big(400, 45, 'Five muscle cells', 28) + ''.join(mcell(60, 120 + 32 * k, 680, 14) for k in range(5)) + big(400, 312, 'resting: long and thin', 27) + ''.join(mcell(180, 372 + 42 * k, 440, 20) for k in range(5)) + arrow(70, 456, 160, 456) + arrow(730, 456, 640, 456) + big(400, 590, 'pulling: short and fat', 27))
put('expl.11', hand(400, 300, 1.35) + el(318, 408, 26, 46, '#c9443f', -30) + path('M424,560 L424,360 L424,112', 'none', 7, '#ffd23f') + path('M462,560 Q470,420 480,270 L486,190', 'none', 9, '#f4f0ff') + lab(130, 490, 'muscle tissue:', (200, 462), (306, 420)) + big(130, 522, 'the thumb mound', 24) + lab(660, 100, 'nerve tissue', (575, 92), (430, 130)) + lab(665, 290, 'connecting tissue:', (548, 300), (482, 330)) + big(665, 322, 'a tendon', 24) + lab(130, 190, 'covering tissue:', (230, 200), (320, 220)) + big(130, 222, 'the skin', 24) + big(660, 560, 'three are under the skin', 23))
H2 = g(heart, 510, 205, .33)
put('expl.11.0', mcell(25, 300, 130, 15) + ''.join(mcell(215, 246 + 27 * k, 150, 12) for k in range(5)) + H2.replace('translate(510 205)', 'translate(400 205)') + person(722, 385, .56) + arrow(160, 300, 200, 300) + arrow(372, 300, 420, 300) + arrow(606, 300, 636, 300)
    + big(90, 470, 'a cell', 27) + big(290, 470, 'a tissue', 27) + big(522, 470, 'an organ', 27) + big(718, 470, 'an animal', 27) + big(90, 505, '(muscle)', 23) + big(290, 505, '(muscle)', 23) + big(522, 505, '(the heart)', 23) + big(718, 505, '(you)', 23))
random.seed(3); b = ''
for k, x in enumerate((138, 400, 662)): b += circ(x, 290, 122, '#dff1f6')
for k in range(34): a, r = random.uniform(0, 6.28), 105 * math.sqrt(random.random()); b += circ(round(138 + r * math.cos(a)), round(290 + r * math.sin(a)), 7, YEL)
for cx, cy in ((350, 240), (455, 270), (375, 345), (440, 355)): b += ''.join(circ(cx + dx, cy + dy, 7, YEL) for dx, dy in ((0, 0), (12, 3), (-11, 5), (4, 13), (-5, -11), (9, -10), (-14, -6), (16, 13)))
for cx, cy in ((620, 250), (710, 280), (650, 355)): b += path(f'M{cx-26},{cy+26} Q{cx-34},{cy-16} {cx-14},{cy-28} L{cx+14},{cy-28} Q{cx+34},{cy-16} {cx+26},{cy+26}Z', '#e9ad3a') + el(cx, cy - 27, 13, 5, '#6b3d10') + dot(cx - 12, cy, 3) + dot(cx + 10, cy - 4, 3) + dot(cx, cy + 12, 3)
put('expl.12.0', b + big(138, 465, '1. separate cells', 25) + big(400, 465, '2. small clumps', 25) + big(662, 465, '3. new sponges', 25) + big(400, 80, 'Wilson\'s dish, seen on three days', 27) + big(400, 560, 'drawn far larger than life', 24))
def tallshell(x, y, s=1, flip=1):  # tip up, opening facing us on the right (flip=-1: on the left)
    b = path('M0,-190 Q34,-160 40,-118 Q72,-100 74,-52 Q118,-20 104,60 Q88,150 10,160 Q-84,150 -98,62 Q-108,-10 -72,-50 Q-70,-100 -38,-118 Q-32,-162 0,-190Z', SHELL)
    b += path('M-38,-118 Q4,-98 40,-118 M-72,-50 Q4,-14 74,-52', 'none', 4) + path('M8,24 Q50,-18 96,14 Q112,80 78,120 Q40,156 14,120 Q-8,70 8,24Z', '#fbe3c6')
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'
put('expl.13.0', tallshell(210, 290, 1.1) + tallshell(590, 290, 1.1, -1) + lab(210, 50, 'tip', (210, 58), (210, 84)) + lab(590, 50, 'tip', (590, 58), (590, 84)) + big(210, 520, 'opening on the right:', 25) + big(210, 554, 'right-handed', 27) + big(590, 520, 'opening on the left:', 25) + big(590, 554, 'left-handed, rare', 27), '#eef6ea')
b = line([(60, 380), (760, 380)], 8); X0 = lambda m: 60 + (600 - m) * 700 / 600
b += f'<rect x="{X0(540):.0f}" y="340" width="{X0(500)-X0(540):.0f}" height="80" fill="#f2b84a" stroke="{INK}" stroke-width="4"/>'
for m, l in ((600, '600'), (500, '500'), (400, '400'), (300, '300'), (200, '200'), (100, '100'), (0, 'today')): b += thin(X0(m), 368, X0(m), 392, INK, 4) + (big(X0(m), 456, l, 24) if m not in (600, 0) else big(X0(m) + (0 if m else -8), 456, l, 24))
put('expl.15', big(400, 60, 'Time line, in millions of years ago', 28) + b + lab(190, 130, 'Cambrian: first clear fossils', (165, 172), (X0(520), 338), 'middle') .replace('x="190" y="130"', 'x="245" y="130"') + big(245, 162, 'of most main animal groups', 26) + line([(X0(230), 320), (X0(66), 320)], 14, f'stroke="{GREEN}"') + big((X0(230) + X0(66)) / 2, 296, 'dinosaurs', 26) + lab(715, 225, 'humans', (740, 238), (758, 366)) + big(400, 540, 'Birds are dinosaurs too, and they are still here.', 24))
# ---- things needed
tray = lambda x, y: rect(x - 85, y - 45, 170, 90, WOOD, 12) + rect(x - 70, y - 32, 140, 64, '#f0cd8c', 8)
chalk = lambda x, y: g(rect(-46, -11, 92, 22, '#fff', 8), x, y, 1, -18)
flour = lambda x, y: path(f'M{x-56},{y} Q{x},{y-70} {x+56},{y}Z', '#fff') + path(f'M{x-66},{y} L{x+66},{y} Q{x+52},{y+52} {x},{y+52} Q{x-52},{y+52} {x-66},{y}Z', STEEL)
rul = lambda x, y: ruler(x - 85, y - 14, 170, 34)
strip = lambda x, y: rect(x - 80, y - 9, 160, 20, '#c69c6d', 3) + circ(x + 20, y + 50, 26, '#fff3b0') + circ(x + 20, y + 50, 11, CREAM)
note = lambda x, y: g(book(-25, 0) + pencil(60, 10, -65, .7), x, y, .95)
put('flow.e1', things([(lambda x, y: lump(x, y, 1.1), 'stiff dough'), (lambda x, y: ''.join(pencil(x, y - 34 + 34 * k, 0) for k in range(3)), 'three pencils'), (tray, 'a tray'), (lambda x, y: rect(x - 75, y - 14, 150, 30, BLUE, 5) + thin(x - 66, y + 5, x + 70, y + 5, '#fff', 5), 'a thin book'), (rul, 'a ruler'), (chalk, 'chalk'), (flour, 'dry flour'), (note, 'a notebook')], 4))
put('flow.e2', things([(lambda x, y: lump(x, y, 1.1), 'stiff dough'), (tray, 'a board'), (rul, 'a ruler'), (strip, 'cardboard, tape'), (flour, 'a little dry flour'), (note, 'notebook, pencil')]))
mag = lambda x, y: line([(x + 28, y + 28), (x + 68, y + 68)], 16) + circ(x, y, 44, '#dff1f6')
feather = lambda x, y: path(f'M{x-60},{y+50} Q{x-40},{y-40} {x+60},{y-60} Q{x+40},{y+30} {x-40},{y+34}Z', '#bcd6ee') + line([(x - 74, y + 64), (x + 50, y - 50)], 4)
sheet = lambda x, y: rect(x - 50, y - 68, 100, 136, '#fff', 3)
water = lambda x, y: path(f'M{x},{y-50} C{x+22},{y-10} {x+36},{y+6} {x+36},{y+22} A36,36 0 0 1 {x-36},{y+22} C{x-36},{y+6} {x-22},{y-10} {x},{y-50}Z', '#7cc4ee')
put('flow.a2', things([(lambda x, y: hand(x, y - 8, .48), 'your own hand'), (mag, 'magnifying glass'), (water, 'a drop of water'), (sheet, 'paper'), (lambda x, y: pencil(x, y), 'a pencil'), (feather, 'a feather or thread')]))
put('flow.a3', things([(lambda x, y: rect(x - 130, y - 32, 260, 64, '#fff', 3), 'a strip of paper, 30 cm by 8 cm'), (lambda x, y: scissors(x, y, 1.2), 'scissors'), (lambda x, y: pencil(x, y), 'a pencil'), (lambda x, y: ''.join(pencil(x, y - 42 + 28 * k, 0, 1, f) for k, f in enumerate((RED, GREEN, BLUE, ORG))), 'colour pencils')], 2))
plate = lambda x, y: el(x, y + 20, 105, 42, STEEL) + el(x, y + 16, 78, 28, '#e9edf3')
put('flow.a4', big(400, 38, 'any one of the first three', 26) + g(things([(lambda x, y: plate(x, y) + prawn(x + 5, y - 2, .26), 'a raw prawn'), (lambda x, y: plate(x, y) + rect(x - 46, y - 12, 92, 42, '#f5dfc0', 14), 'cooked fish'), (lambda x, y: tallshell(x, y, .42), 'an empty shell'), (note, 'notebook, pencil')]), 0, 40, 1).replace('scale(1)', 'scale(1 .94)'))
reel = lambda x, y: rect(x - 34, y - 46, 68, 92, RED, 6) + rect(x - 46, y - 60, 92, 18, BROWN, 5) + rect(x - 46, y + 42, 92, 18, BROWN, 5) + ''.join(thin(x - 33, y - 28 + 14 * k, x + 33, y - 28 + 14 * k, '#a8352a', 3) for k in range(5)) + path(f'M{x+34},{y+30} q34,10 26,44', 'none', 3, RED)
put('flow.c1', things([(reel, 'sewing thread'), (lambda x, y: bag(x, y + 60, .9), 'a cloth bag'), (lambda x, y: rect(x - 46, y - 60, 92, 124, '#fff', 10) + big(x, y - 4, 'rice', 25) + big(x, y + 28, '2 kg', 25), 'a 2 kg packet'), (lambda x, y: pin(x, y, 130), 'a rolling pin'), (lambda x, y: scissors(x - 10, y - 14, .9) + ruler(x - 75, y + 34, 150, 28), 'scissors, a ruler'), (note, 'notebook, pencil')]))
put('flow.p1', things([(lambda x, y: path(f'M{x},{y-60} L{x+100},{y-72} L{x+100},{y+54} L{x},{y+66} L{x-100},{y+54} L{x-100},{y-72}Z', '#fffdf5') + thin(x, y - 60, x, y + 66, INK, 4), 'a small paper book'), (lambda x, y: pencil(x, y), 'a pencil'), (lambda x, y: pencil(x, y, -20, 1, RED), 'a red pencil'), (rul, 'a ruler')], 2))
# ---- steps
put('setup.a2.4', box(40, 25, 720, 550) + path('M250,520 Q196,420 190,330 Q160,300 128,262 Q128,226 164,236 Q196,262 214,290 L206,150 Q222,112 244,150 L254,262 L262,120 Q282,82 302,120 L304,262 L322,132 Q344,98 362,136 L352,272 L380,180 Q404,154 416,188 L398,330 Q398,440 362,520', '#f7efdd', 5) + ''.join(big(590, 150 + 90 * k, s, 27) for k, s in enumerate(('covering tissue', 'muscle tissue', 'connecting tissue', 'nerve tissue'))) + pencil(590, 520, 200))
def paperseg(x, y, s=1): return g(rect(-9, -106, 18, 44, '#fff', 3) + rect(-9, 62, 18, 44, '#fff', 3) + el(0, 0, 58, 72, '#fff'), x, y, s)
def fist(x, y, flip=1, s=1): return f'<g transform="translate({x} {y}) scale({flip*s} {s})">' + rect(-190, -34, 120, 68, TEAL, 10) + rect(-90, -42, 92, 84, SKIN, 26) + ''.join(thin(-34, -18 + 20 * k, -4, -18 + 20 * k, INK, 3) for k in range(3)) + rect(-50, -58, 62, 28, SKIN, 14) + '</g>'
put('setup.a3.3', ''.join(paperseg(366 + 9 * k, 300 - 3 * k, 1.1) for k in range(8)) + fist(325, 300) + fist(510, 285, -1) + arrow(200, 420, 110, 420) + arrow(620, 420, 710, 420) + big(400, 530, 'hold the two ends and pull gently', 27))
put('setup.a3.4', paperseg(250, 280, 1.9) + big(250, 300, '?', 70) + scissors(560, 180, 1.4) + pencil(560, 330, -14, 1.3, RED) + pencil(560, 400, -14, 1.3, BLUE) + big(400, 560, 'feeling the way, walking or swimming?', 27))
put('setup.a4.2', f'<g transform="rotate(8 400 400)">' + rect(330, 470, 150, 180, TEAL, 10) + rect(300, 330, 210, 180, SKIN, 50) + '</g>' + tallshell(400, 250, 1.2) + ''.join(rect(262 - 2 * k, 300 + 40 * k, 130, 36, SKIN, 18) for k in range(4)) + rect(470, 330, 46, 120, SKIN, 22) + lab(590, 70, 'tip up', (540, 62), (410, 40)) + lab(660, 250, 'opening', (605, 250), (500, 280)) + big(660, 282, 'faces you', 26))
def holdpin(): return ''.join(f'<g transform="translate({x} 110)">' + rect(-30 if f < 0 else -30, -34, 60, 68, SKIN, 20) + ''.join(thin(-24, -14 + 18 * k, 24, -14 + 18 * k, INK, 3) for k in range(3)) + '</g>' for x, f in ((215, 1), (585, -1)))
put('setup.c1.2', pin(400, 110, 310) + holdpin() + bag(400, 500, 1.3) + big(400, 245, '?', 90) + rect(-10, 560, 820, 60, WOOD, 0) + lab(640, 440, '2 cm above', (590, 500), (590, 556)) + big(640, 472, 'the floor', 26))
put('setup.c1.1', ''.join(line([(x, 120), (400, 306)], 3, f'stroke="{RED}"') for x in (372, 400, 428)) + pin(400, 110, 310) + holdpin() + bag(400, 500, 1.3) + rect(-10, 560, 820, 60, WOOD, 0) + lab(610, 250, 'three threads', (530, 242), (418, 200)) + big(400, 50, 'lift slowly', 27))
put('setup.c1.3', box(120, 25, 560, 550) + big(400, 75, 'My design', 30) + rect(165, 100, 470, 320, '#fff', 8) + big(400, 475, 'Number of threads:  ____', 28) + big(400, 530, 'Held for 10 seconds?  ____', 28) + pencil(650, 400, 130, 1.2))
put('setup.e1.1', big(400, 48, 'six balls of dough, three pencils', 28) + ''.join(circ(110 + 130 * k, 165, 50, DOUGH) for k in range(4)) + circ(615, 177, 37, DOUGH) + circ(710, 190, 25, DOUGH) + big(305, 255, 'four balls of 4 cm', 27) + big(612, 255, '3 cm', 27) + big(714, 255, '2 cm', 27) + ruler(150, 300, 500, 60, 20) + big(400, 400, 'the ruler: each mark is 1 cm', 25) + ''.join(g(pencil(0, 0, 0, 1.3), 160 + 240 * k, 490) for k in range(3)))
put('setup.e1.5', rect(200, 70, 400, 300, WOOD, 14) + dline(200, 125, 600, 125) + roller(400, 125, 38, 50, 270) + dashed([(400, 375), (400, 590)], '#fff', 9) + big(248, 205, '3 cm', 27) + big(552, 215, '4 cm', 27) + big(400, 300, 'the ramp, from above', 27) + big(190, 480, 'small ball on the left', 26) + big(560, 480, 'chalk line', 26) + lab(90, 130, 'start line', (150, 122), (198, 125)), '#dfe6ea')
put('setup.e2.0', lump(400, 150, 1.5) + big(400, 245, 'the same dough', 27) + cone(180, 500, 300, 76) + coil(610, 420, 85) + big(400, 430, '?', 90) + big(180, 560, 'a tall cone', 27) + big(610, 560, 'a coil', 27))
def tilt(thing, ang=13):  # a board 30 cm long lifted at its right end
    L = 560; a = math.radians(-ang); ex, ey = 90 + L * math.cos(a), 500 + L * math.sin(a)
    b = rect(-10, 510, 820, 100, '#c9b17a', 0) + rect(700, 150, 46, 360, '#ffe08a', 3) + ''.join(thin(700, 510 - 12 * k * 1.55, 718 if k % 5 else 728, 510 - 12 * k * 1.55, INK, 3) for k in range(1, 20))
    b += g(rect(0, -18, L, 18, WOOD, 4) + rect(238, -27, 32, 9, '#a5713c', 2) + thing, 90, 510, 1, -ang)
    return b + arrow(round(ex - 20), round(ey - 40), round(ex - 20), round(ey - 105)) + big(723, 130, 'ruler', 26)
put('setup.e2.2', tilt(cone(300, -18, 110, 60)) + big(468, 245, 'lift this end slowly', 27) + lab(200, 300, 'the cone', (265, 305), (350, 360)) + lab(300, 565, 'the cardboard strip', (310, 538), (345, 444)))
put('setup.e2.4', tilt(rect(270, -42, 124, 24, DOUGH, 11)) + big(468, 245, 'lift this end slowly', 27) + lab(200, 300, 'the coil, lying flat', (270, 310), (400, 395)) + lab(300, 565, 'the cardboard strip', (310, 538), (345, 444)))
def table(rows, cols, x0=30, y0=60, w0=210, cw=132, rh=92, rc=()):
    W_ = w0 + cw * len(cols); b = box(x0, y0, W_, rh * (len(rows) + 1))
    for k in range(1, len(rows) + 1): b += thin(x0, y0 + rh * k, x0 + W_, y0 + rh * k, INK, 3) + big(x0 + w0 / 2, y0 + rh * k + rh * .6, rows[k - 1], 26)
    for k, c in enumerate(cols): b += thin(x0 + w0 + cw * k, y0, x0 + w0 + cw * k, y0 + rh * (len(rows) + 1), INK, 3) + big(x0 + w0 + cw * (k + .5), y0 + rh * .6, c, 25)
    return b
put('setup.e2.5', table(['cone 6 cm', 'cone 9 cm', 'cone 12 cm', 'coil'], ['try 1', 'try 2', 'try 3', 'middle']))
def card(x, y, pic=''): return rect(x - 62, y - 86, 124, 172, '#fffdf5', 10) + pic + ''.join(thin(x - 42, y + 36 + 16 * k, x + 42, y + 36 + 16 * k, '#b9ab86', 3) for k in range(3))
back = lambda x, y, r=0: g(rect(-62, -86, 124, 172, '#5b8fb0', 10) + rect(-46, -70, 92, 140, '#87b3cd', 8), x, y, 1, r)
put('setup.g1.2', rect(-10, -10, 820, 620, '#d9b98a', 0) + ''.join(card(104 + 148 * k, 200) for k in range(5)) + back(330, 455, -4) + back(345, 450, 2) + back(470, 455, 0) + big(400, 70, 'five cards of one family', 28))
put('setup.g1.3', rect(-10, -10, 820, 620, '#d9b98a', 0) + box(40, 40, 720, 520) + big(400, 88, 'Answer sheet', 28) + ''.join(box(70 + 335 * (k % 2), 115 + 215 * (k // 2), 325, 200, '#fff') + big(232 + 335 * (k % 2), 158 + 215 * (k // 2), n, 25) + ''.join(thin(95 + 335 * (k % 2), 200 + 215 * (k // 2) + 32 * j, 370 + 335 * (k % 2), 200 + 215 * (k // 2) + 32 * j, '#b9ab86', 3) for j in range(4)) for k, n in enumerate(('Rings', 'Two halves, backbone', 'A spiral shell', 'A row of segments'))))
put('setup.p1.0', path('M400,40 L770,55 L770,560 L400,575 L30,560 L30,55Z', '#fffdf5') + thin(400, 40, 400, 575, INK, 4) + g(ant(), 585, 320, 1.05, 90) + dline(585, 95, 585, 530) + big(660, 150, 'F', 46, RED) + big(210, 200, 'Name: ant', 30) + big(210, 290, 'F is the front end.', 27) + big(210, 360, 'The red line gives', 27) + big(210, 396, 'matching halves.', 27))
put('setup.p1.1', ''.join(box(15 + 262 * k, 40, 246, 520) + big(138 + 262 * k, 90, n, 28) + big(138 + 262 * k, 400, 'front: ______', 25) + big(138 + 262 * k, 460, 'parts that', 25) + big(138 + 262 * k, 492, 'repeat: _____', 25) for k, n in enumerate(('fish', 'prawn', 'hen'))) + fish(132, 250, .5) + prawn(408, 220, .36)
    + g(poly([(70, -40), (130, -96), (120, 0)], '#8a4a22') + el(10, 10, 86, 62, '#b5652f') + line([(0, 68), (0, 112), (-18, 114)], 7) + line([(30, 66), (30, 110), (12, 112)], 7) + path('M-40,-14 Q-76,-60 -70,-96 Q-44,-112 -30,-88 Q-20,-50 10,-40Z', '#b5652f') + path('M-72,-104 q6,-26 16,-6 q8,-24 18,-2 q12,-14 12,14Z', RED) + poly([(-74, -88), (-96, -80), (-74, -72)], YEL) + dot(-56, -88, 5) + el(24, 8, 48, 30, '#8a4a22'), 652, 240, .84))
put('setup.p1.2', box(30, 30, 740, 420) + star(215, 230, 130) + snail(560, 360, .9) + ruler(120, 490, 560, 62, 30) + big(400, 590, 'your ruler', 25))
put('setup.p1.3', box(60, 20, 680, 560) + big(400, 70, 'My twelve animals', 29) + ''.join(big(235 + 330 * (k % 2), 135 + 240 * (k // 2), n, 27) + ''.join(thin(95 + 330 * (k % 2), 180 + 240 * (k // 2) + 38 * j, 375 + 330 * (k % 2), 180 + 240 * (k // 2) + 38 * j, '#b9ab86', 3) for j in range(4)) for k, n in enumerate(('Rings', 'Two halves', 'Spiral shell', 'Segments'))) + thin(400, 100, 400, 560, INK, 3) + thin(60, 335, 740, 335, INK, 3))
L_ = lambda x, y, s: circ(x, y, 30, '#fff') + big(x, y + 11, s, 32)
put('ws.ws-stretch.13', thin(150, 190, 215, 280, INK, 3) + thin(720, 190, 690, 255, INK, 3) + thin(400, 120, 400, 195, INK, 3) + thin(400, 470, 400, 385, INK, 3) + fish(390, 300, 1.4) + L_(140, 165, 'A') + L_(728, 165, 'B') + L_(400, 90, 'C') + L_(400, 500, 'D'), SEA)

if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, s in out.items(): open(f'{o}/{k}.svg', 'w').write(s)
    print(len(out))

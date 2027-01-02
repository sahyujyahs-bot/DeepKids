"""The pictures of the lesson on where water comes from and what we use it for (sci.water.water-sources-and-uses.L1).
python3 app/build/drawings_py/rw_water_sources_l1.py <out dir>   writes <key>.svg; render with render_svg.js and add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, tube, thin, sun, drop, clock
from l5_two_strands import big
from card_h366 import frog, crow
STEEL, WATER, OIL, SKIN, DARK, SOIL, WET, POT, LEAF = '#c9ced8', '#7cc4ee', '#f2c84b', '#a86c45', '#2a2230', '#b98a5a', '#6b4226', '#cf6a3c', '#4f9e45'
BLUE, RED, TEAL, CREAM, SKY, GRASS = '#2f6fb5', '#d23c2a', '#1f8a80', '#f3ead6', '#cfeaf8', '#8cc06a'
out = {}
def put(k, b, bg=CREAM): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def arr(x1, y1, x2, y2, col=BLUE, w=8):
    a = math.atan2(y2 - y1, x2 - x1); r = 12 + w * 1.5; p = lambda d: (round(x2 - r * math.cos(a + d), 1), round(y2 - r * math.sin(a + d), 1)); s = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, s) + line([p(.55), (x2, y2), p(-.55)], w, s)
def label(x, y, s, size=28, w=None, f='#fffdf5'):
    w = w or len(s) * size * .58 + 30
    return rect(x - w / 2, y - size, w, size * 1.5, f, 8) + big(x, y + size * .1, s, size)
def panel(x, y, w, h, f='#fffdf5', b=''): return rect(x, y, w, h, f, 14) + b
def q(x, y, s=90): return big(x, y, '?', s, RED)
def num(x, y, n): return circ(x, y, 26, '#fff') + big(x, y + 11, str(n), 32, RED)
# ---- things ----
SPOTS = ((-52, -3), (-30, 9), (-26, -10), (-4, 2), (2, 14), (8, -12), (28, 8), (34, -6), (56, 2))
def flakes(f='#fbf3dc', r=15): return ''.join(el(a, b, r, r * .5, f, (k * 37) % 50 - 25, 'style="stroke-width:2.5"') for k, (a, b) in enumerate(SPOTS))
def katori(x, y, s=1, liquid=None, inside=''):
    return g(path('M-95,0 Q-82,82 -40,84 L40,84 Q82,82 95,0Z', STEEL) + el(0, 0, 95, 27, '#e4e8ef') + (el(0, 4, 82, 20, liquid, 0, 'style="stroke-width:2"') if liquid else '') + inside, x, y, s)
def tumbler(x, y, s=1, water=True): return g(path('M-45,-65 L-36,68 L36,68 L45,-65Z', STEEL) + el(0, -65, 45, 12, '#e4e8ef') + (el(0, -62, 37, 8, WATER, 0, 'style="stroke-width:2"') if water else '') + thin(-28, -35, -23, 45, '#fff', 4), x, y, s)
def glass(x, y, f, s=1): return g(path('M-50,-90 L-40,90 L40,90 L50,-90Z', '#f4fbff') + f'<polygon points="-46,-55 46,-55 39,87 -39,87" fill="{f}"/>' + path('M-50,-90 L-40,90 L40,90 L50,-90'), x, y, s)
def oilb(x, y, s=1): return g(rect(-36, -60, 72, 140, '#fdf3cf', 14) + f'<rect x="-34" y="-25" width="68" height="102" rx="12" fill="{OIL}"/>' + rect(-36, -60, 72, 140, 'none', 14) + rect(-14, -92, 28, 32, '#fdf3cf', 4) + rect(-19, -112, 38, 24, RED, 5) + rect(-28, 0, 56, 34, '#fffdf5', 4) + big(0, 26, 'oil', 24), x, y, s)
def lab(x, y, kind):
    b = rect(-46, -34, 92, 68, '#fffdf5', 6)
    return g(b + {'w': drop(0, 3, .9), 'o': rect(-11, -12, 22, 36, OIL, 4) + rect(-5, -26, 10, 14, OIL, 2), 'n': line([(-15, -15), (15, 15)], 7, f'stroke="{RED}"') + line([(15, -15), (-15, 15)], 7, f'stroke="{RED}"')}[kind], x, y)
def three(y, liq=(None, None, None), s=1.05, ly=None): return ''.join(katori(x, y, s, l, flakes()) + lab(x, ly or y + 150, k) for x, l, k in zip((150, 400, 650), liq, 'won'))
def tap(x, y, s=1, on=0): # the mouth of the tap is at x, y
    w = f'<rect x="-9" y="0" width="18" height="{on}" fill="{WATER}"/>' if on else ''
    return g(w + rect(-160, -74, 120, 30, STEEL, 4) + rect(-60, -84, 50, 50, STEEL, 8) + path('M-14,-76 Q18,-76 18,-40 L18,0 L-18,0 L-18,-38Z', STEEL) + rect(-44, -106, 18, 24, STEEL, 2) + rect(-70, -118, 70, 16, RED, 7), x, y, s)
def plant(x, y, s=1, droop=False, cut=True, soil=SOIL): # x, y: middle of the rim
    b = ''
    if droop: b += path('M0,0 C-4,-70 0,-120 30,-140 Q60,-150 74,-110', w=9, col=LEAF) + ''.join(el(a, c, 34, 13, LEAF, r) for a, c, r in ((-22, -40, 110), (20, -58, 75), (-10, -98, 110), (38, -100, 80), (70, -92, 95), (86, -128, 70)))
    else: b += line([(0, 0), (0, -170)], 9, f'stroke="{LEAF}"') + ''.join(el(a, c, 36, 16, LEAF, r) for a, c, r in ((-38, -50, 25), (38, -50, -25), (-34, -100, 28), (34, -100, -28), (-24, -148, 40), (24, -148, -40)))
    b += path('M-85,0 L-62,130 L62,130 L85,0Z', POT)
    if cut:
        b += path('M-70,8 L-52,118 L52,118 L70,8Z', soil) + ''.join(path(p, w=5, col='#fffdf5') for p in ('M0,8 L0,100', 'M0,20 Q-22,50 -36,88', 'M0,20 Q22,50 36,88', 'M-14,40 L-46,48', 'M14,40 L46,48'))
    else: b += el(0, 0, 80, 14, soil)
    return g(b + (rect(-94, -14, 188, 24, POT, 6) if cut else path('M-94,-4 Q0,26 94,-4 L94,16 Q0,44 -94,16Z', POT)), x, y, s)
def bottle(x, y, s=1): return g(rect(-34, -60, 68, 140, '#eaf6fd', 14) + f'<rect x="-32" y="-10" width="64" height="88" rx="12" fill="{WATER}"/>' + rect(-34, -60, 68, 140, 'none', 14) + rect(-13, -84, 26, 24, '#eaf6fd', 3) + rect(-18, -102, 36, 20, BLUE, 4), x, y, s)
def finger(x, y, s=1, sleeve=TEAL): return g(rect(-26, -250, 56, 120, sleeve, 6) + rect(-18, -150, 40, 50, SKIN, 8) + rect(-10, -75, 20, 75, SKIN, 10) + rect(-26, -122, 62, 62, SKIN, 18) + thin(12, -62, 12, -84) + thin(24, -64, 24, -84), x, y, s)
def plate(x, y, rx=150, ry=54, top=''): return el(x, y + 8, rx, ry, '#aab1bf') + el(x, y, rx, ry, STEEL) + el(x, y, rx * .76, ry * .72, '#e9ecf2', 0, 'style="stroke-width:2"') + top
def dal(x, y, s=1): return g(path('M-50,4 Q-46,-18 -14,-16 Q20,-26 46,-8 Q62,8 34,18 Q0,26 -30,18 Q-50,16 -50,4Z', '#e8b23a'), x, y, s)
def clothhand(x, y, x2, y2): # a cloth at x, y, and an arm that comes from x2, y2
    return path(f'M{x-58},{y+14} Q{x-50},{y-26} {x-8},{y-22} Q{x+46},{y-30} {x+52},{y+8} Q{x+20},{y+26} {x-10},{y+18} Q{x-40},{y+28} {x-58},{y+14}Z', '#fffdf5') + tube(f'M{x},{y-14} L{x2},{y2}', 32, SKIN) + el(x, y - 12, 36, 24, SKIN) + ''.join(thin(x + d, y - 6, x + d - 3, y + 8) for d in (-16, 0, 16))
def kid(x, y, s=1, shirt=TEAL, arms=((-62, -60), (62, -60)), girl=True, mouth='smile', eyes=0): # x, y: between the feet
    b = (path('M-38,-232 Q-60,-170 -46,-140 L46,-140 Q60,-170 38,-232Z', DARK) if girl else '')
    b += ''.join(rect(k, -76, 22, 72, '#39456b', 6) + el(k + 11, -4, 17, 9, DARK) for k in (-25, 3))
    b += path('M-34,-150 Q0,-162 34,-150 L40,-66 L-40,-66Z', shirt)
    for a, c in arms:
        sx = -32 if a < 0 else 32
        b += tube(f'M{sx},-138 L{a},{c}', 15, SKIN) + circ(a, c, 12, SKIN)
        mx, my = sx + (a - sx) * .35, -138 + (c + 138) * .35; b += tube(f'M{sx},-138 L{mx:.0f},{my:.0f}', 21, shirt)
    b += circ(0, -200, 42, SKIN) + path('M-43,-204 Q-42,-248 0,-248 Q42,-248 43,-204 Q20,-226 -10,-224 Q-34,-222 -43,-204Z', DARK) + dot(-14 + eyes, -198, 5) + dot(14 + eyes, -198, 5)
    b += path('M-12,-181 Q0,-170 12,-181', w=4) if mouth == 'smile' else circ(0, -178, 6, '#7a2f2f')
    return g(b, x, y, s)
def bubble(x, y, w, h, lines, tx, ty, size=28):
    return poly([(x + w * .35, y + h - 3), (tx, ty), (x + w * .6, y + h - 3)], '#fff') + rect(x, y, w, h, '#fff', 22) + f'<rect x="{x + w * .35 + 3}" y="{y + h - 8}" width="{w * .25 - 6}" height="12" fill="#fff"/>' + ''.join(big(x + w / 2, y + 42 + k * (size + 8), t, size) for k, t in enumerate(lines))
def rice(x, y, s, f='#fffdf5', r=0): return el(x, y, 26 * s, 9 * s, f, r, 'style="stroke-width:3"')
def cloud(x, y, s=1, f='#dfe6ee'): return g(path('M-90,30 Q-130,26 -116,-8 Q-110,-34 -76,-30 Q-60,-72 -14,-58 Q20,-84 52,-50 Q100,-54 104,-12 Q124,26 84,30Z', f), x, y, s)
def rain(x0, x1, y0, y1, step=34): return ''.join(thin(x, y0 + (k % 2) * 16, x - 9, y0 + (k % 2) * 16 + 24, BLUE, 5) + thin(x - 12, (y0 + y1) / 2 + (k % 2) * 16, x - 21, (y0 + y1) / 2 + 24 + (k % 2) * 16, BLUE, 5) for k, x in enumerate(range(x0, x1, step)))
def ricepot(x, y, s=1): return g(rect(-80, -40, 160, 100, STEEL, 16) + el(0, -40, 84, 20, '#e4e8ef') + el(0, -38, 70, 14, WATER, 0, 'style="stroke-width:2"') + ''.join(rice(a, b, .5, r=k * 40) for k, (a, b) in enumerate(((-40, -38), (-14, -42), (10, -34), (34, -42), (50, -36), (-24, -32)))) + rect(-112, -18, 32, 14, STEEL, 6) + rect(80, -18, 32, 14, STEEL, 6), x, y, s)
def saucer(x, y, s=1, w=WATER): return g(path('M-120,0 Q-90,50 -50,50 L50,50 Q90,50 120,0Z', POT) + el(0, 0, 120, 26, '#dd8256') + (el(0, 3, 102, 19, w, 0, 'style="stroke-width:2"') if w else ''), x, y, s)
def house(x, y, s=1): return g(rect(-90, -150, 180, 150, '#f6dfae', 4) + rect(-102, -164, 204, 18, '#d99a5b', 3) + rect(-66, -115, 44, 44, SKY, 3) + rect(22, -115, 44, 44, SKY, 3) + rect(-60, -214, 84, 50, '#2f3446', 8), x, y, s)

# ================= opening =================
put('hook', rect(-10, 430, 820, 200, '#d9ab72', 0) + tumbler(110, 372, 1.0) + ricepot(300, 372, .95) + plant(500, 312, .9, cut=False) + oilb(690, 340, 1.25) + big(300, 510, 'we use water', 32) + big(690, 510, 'and oil?', 32, RED))
put('intro', tap(330, 200, 1.35, 190) + tumbler(330, 440, 1.5) + rect(-10, 542, 820, 80, '#d9ab72', 0) + big(600, 300, 'Where was', 36) + big(600, 346, 'this water', 36) + big(600, 392, 'before?', 36))
put('term.2', big(210, 70, 'before', 34) + big(600, 70, 'after', 34) + line([(400, 40), (400, 560)], 3)
    + path('M60,420 Q50,360 130,368 Q200,340 270,372 Q350,366 340,420 Q350,470 250,466 Q180,486 120,462 Q56,464 60,420Z', WATER) + path('M110,180 L310,170 L322,292 L104,300Z', '#fffdf5') + big(212, 245, 'dry cloth', 28) + big(200, 428, 'water', 28)
    + path('M480,300 L706,290 L724,452 L470,460Z', '#a9d6ee') + ''.join(drop(a, b, .5) for a, b in ((520, 420), (670, 330), (530, 335), (680, 425))) + big(598, 372, 'wet cloth', 30) + el(744, 486, 26, 10, WATER) + el(460, 500, 16, 7, WATER) + big(600, 540, 'the water is inside it', 28))
# ================= cards =================
P5 = ((20, 20), (275, 20), (530, 20), (147, 310), (402, 310))
soap = tube('M-110,10 L-30,10', 30, SKIN) + el(-10, 10, 44, 28, SKIN) + tube('M110,24 L40,24', 30, SKIN) + el(26, 26, 44, 26, SKIN) + ''.join(circ(a, b, r, '#eaf7ff') for a, b, r in ((-14, -18, 17), (12, -8, 14), (34, -4, 12), (4, 24, 12), (-34, -10, 11), (52, 12, 9)))
put('expl.0', ''.join(panel(x, y, 250, 275) for x, y in P5) + tumbler(145, 150, 1.05) + ricepot(400, 155, .85) + g(soap, 655, 150, .85) + plant(272, 448, .62, cut=False) + g(crow(), 500, 440, .4) + saucer(598, 482, .36)
    + big(145, 272, 'drinking', 32) + big(400, 272, 'cooking', 32) + big(655, 272, 'washing', 32) + big(272, 562, 'plants', 32) + big(527, 562, 'animals', 32))
put('expl.0.0', rect(-10, 470, 820, 160, '#d9ab72', 0) + tumbler(190, 425, .62) + g(path('M-150,-170 L-110,170 L110,170 L150,-170Z', '#3f8fc4') + el(0, -170, 150, 36, '#6fb2dc') + el(0, -160, 134, 28, WATER, 0, 'style="stroke-width:2"') + path('M-150,-170 Q0,-20 150,-170', w=6), 540, 290) + big(190, 530, 'one drink', 32) + big(540, 530, 'one bucket bath', 32))
def drip(f): return panel(30, 90, 355, 420, f)
put('expl.1', rect(30, 90, 355, 420, '#bfe3f7', 14) + rect(415, 90, 355, 420, '#f8df92', 14) + big(207, 62, 'in water', 36) + big(592, 62, 'in oil', 36)
    + el(207, 290, 92, 62, '#fbf3dc') + ''.join(drop(207 + a, 290 + b, .5) for a, b in ((-44, -10), (0, -26), (44, -6), (-16, 24), (26, 26))) + ''.join(arr(207 + math.cos(a) * 160, 290 + math.sin(a) * 125, 207 + math.cos(a) * 104, 290 + math.sin(a) * 76) for a in [k * math.pi / 3 + .5 for k in range(6)])
    + el(592, 290, 104, 52, '#e0a520') + el(592, 290, 82, 32, '#fbf3dc') + big(207, 480, 'fat and soft', 30) + big(592, 480, 'thin and hard', 30) + big(207, 556, 'blue arrows: water goes in', 25) + big(592, 556, 'dark yellow: oil stays outside', 24))
put('expl.1.0', big(200, 80, 'dry rice', 36) + big(600, 80, 'cooked rice', 36) + line([(400, 40), (400, 560)], 3) + ''.join(rice(200 + a, 300 + b, 1.0, '#f5ecd2', r) + rice(600 + a * 1.35, 300 + b * 1.35, 2.0, '#ffffff', r) for a, b, r in ((-80, -60, 20), (50, -80, -30), (0, 0, 10), (-70, 70, -25), (80, 60, 35))) + big(400, 560, '', 20) + big(200, 530, '5 grains', 30) + big(600, 530, '5 grains, bigger', 30))
put('expl.2', ''.join(panel(x, 90, 240, 370) for x in (20, 280, 540)) + kid(110, 440, .95, mouth='o') + bubble(150, 105, 98, 90, ['?'], 142, 232, 50) + ''.join(katori(x, 280, .36, l, '') for x, l in ((325, WATER), (400, OIL), (475, None))) + big(325, 245, 'water', 23) + big(400, 245, 'oil', 23) + big(475, 245, 'no', 23) + clock(400, 395, 38, .17)
    + path('M570,270 Q660,180 750,270 Q660,350 570,270Z', '#fff') + circ(660, 268, 36, '#7a4a2a') + dot(660, 268, 16) + el(660, 400, 46, 22, '#fbf3dc') + ''.join(num(x, 62, n) for n, x in ((1, 140), (2, 400), (3, 660))) + big(140, 520, 'guess', 38) + big(400, 520, 'test it', 38) + big(660, 520, 'look', 38))
put('expl.2.0', three(300, (WATER, OIL, None), ly=130) + ''.join(big(x, 72, t, 32, RED) for x, t in ((150, 'water'), (400, 'oil'), (650, 'nothing'))) + ''.join(big(x, 436, '2 spoons poha', 27) + big(x, 474, '10 minutes', 27) for x in (150, 400, 650)) + big(400, 556, 'Only the top row is different.', 32))
body = kid(400, 540, 1.9, arms=((-66, -58), (66, -58)))
put('expl.3.0', body + arr(130, 150, 318, 166) + big(120, 92, 'in: drinking', 30, BLUE) + big(120, 126, 'and food', 30, BLUE) + arr(480, 176, 640, 140, RED) + big(655, 96, 'out: breath', 30, RED) + arr(478, 330, 640, 330, RED) + big(655, 300, 'out: sweat', 30, RED) + arr(450, 430, 640, 480, RED) + big(655, 530, 'out: pee', 30, RED))
put('expl.3.1', plant(400, 300, 1.65, soil=WET) + ''.join(arr(*a, w=7) for a in ((296, 380, 342, 360), (504, 380, 458, 360), (318, 462, 356, 440), (482, 462, 444, 440))) + arr(374, 250, 374, 120) + big(640, 130, 'leaves', 32) + line([(590, 122), (462, 130)], 3) + big(620, 250, 'stem', 32) + line([(576, 240), (412, 220)], 3) + big(140, 420, 'roots', 32) + line([(190, 412), (330, 378)], 3) + big(660, 420, 'wet soil', 32) + line([(590, 412), (510, 430)], 3))
cat = path('M-200,210 Q-330,190 -300,90 Q-290,60 -270,80 Q-280,160 -190,160Z', '#d98a3c') + el(-110, 120, 130, 110, '#e8a050') + tube('M-30,160 L-26,222', 30, '#e8a050') + tube('M-80,190 L-76,222', 30, '#e8a050') + circ(20, 0, 82, '#e8a050') + poly([(-48, -42), (-44, -118), (10, -78)], '#e8a050') + poly([(30, -80), (80, -118), (88, -44)], '#e8a050') + el(66, 30, 42, 32, '#fff3df') + el(94, 14, 11, 8, '#e88a8a') + dot(40, -14, 10) + ''.join(thin(60, 30 + k * 9, 0, 24 + k * 16, INK, 3) for k in (0, 1, 2)) + path('M84,50 Q100,90 104,128 Q106,146 88,142 Q74,136 78,118 Q76,84 64,56Z', '#f2798a')
put('expl.4', rect(-10, 500, 820, 120, '#d9ab72', 0) + g(cat, 330, 276, 1) + f'<polygon points="412,412 434,412 440,468 406,468" fill="{WATER}" stroke="{BLUE}" stroke-width="3"/>' + katori(440, 470, 1.25) + el(440, 474, 104, 22, WATER, 0, 'style="stroke-width:2"') + f'<polygon points="414,414 432,414 438,476 408,476" fill="{WATER}"/>' + line([(414, 416), (408, 474)], 3, f'stroke="{BLUE}"') + line([(432, 416), (438, 474)], 3, f'stroke="{BLUE}"') + big(645, 300, "the cat's tongue", 28) + line([(580, 312), (440, 372)], 3) + big(660, 400, 'a thin line', 28) + big(660, 432, 'of water', 28) + line([(590, 412), (442, 440)], 3))
def eleph(tr, water): # the head is to the right
    G = '#9a9fae'
    return ''.join(rect(x, 60, 46, 120, G, 8) for x in (-150, -90, 0, 44)) + el(-40, 10, 140, 96, G) + circ(110, -50, 70, G) + el(60, -40, 46, 66, '#868b9b') + tube(tr, 34, G) + path('M138,2 Q176,24 196,14', w=10, col='#fff8e6') + dot(128, -66, 7) + water
def epanel(x, tr, w, n, t): return panel(x, 60, 375, 430, SKY) + f'<rect x="{x+2}" y="402" width="371" height="86" rx="12" fill="{GRASS}"/>' + g(eleph(tr, w), x + 160, 280, .8) + num(x + 40, 100, n) + big(x + 187, 540, t, 30)
put('expl.4.0', epanel(20, 'M160,-30 Q205,20 196,150', '', 1, 'fills the trunk') + el(316, 418, 62, 18, WATER) + tube('M300,360 L317,410', 26, '#9a9fae') + epanel(405, 'M160,-30 Q230,10 215,60 Q196,96 160,48', ''.join(drop(a, b, .4) for a, b in ((150, 44), (136, 34))), 2, 'squirts it into the mouth'))
put('expl.4.1', g(frog(), 420, 300, 1.25) + f'<rect x="0" y="390" width="800" height="130" fill="{WATER}" opacity=".55"/>' + line([(0, 390), (800, 390)], 5, f'stroke="{BLUE}"') + arr(450, 500, 450, 424) + arr(350, 500, 350, 430) + arr(170, 505, 200, 450) + arr(620, 510, 590, 460) + big(690, 370, 'water', 30, BLUE) + big(400, 570, 'water goes in through the skin', 34))
put('expl.5', rect(0, 0, 800, 600, SKY, 0) + rect(-10, 530, 820, 90, GRASS, 0) + rect(190, 210, 460, 322, '#f6dfae', 4) + rect(170, 190, 500, 26, '#d99a5b', 3) + tube('M470,140 L560,140 L560,420 L470,420', 14, '#6fa9d8') + rect(300, 80, 170, 110, '#2f3446', 12) + label(385, 60, 'tank', 28) + g(rect(-60, -40, 64, 26, STEEL, 4) + path('M-60,-40 Q-88,-38 -88,0 L-62,0 L-62,-14Z', STEEL) + rect(-46, -58, 36, 14, RED, 5), 476, 446) + f'<rect x="395" y="446" width="12" height="44" fill="{WATER}"/>' + katori(401, 496, .5, WATER) + label(310, 420, 'tap', 28) + big(620, 330, '', 20) + label(672, 300, 'pipe', 28) + line([(636, 300), (570, 300)], 3))
put('expl.5.0', rect(0, 0, 800, 600, SKY, 0) + rect(-10, 390, 820, 230, '#b98a5a', 0) + rect(-10, 380, 820, 26, GRASS, 0) + cloud(140, 90, 1) + rain(70, 240, 140, 300) + el(140, 396, 120, 30, WATER) + tube('M180,410 L180,480 L400,480 L400,400', 14, '#6fa9d8') + rect(330, 290, 150, 110, '#e4e8ef', 4) + rect(345, 250, 26, 42, STEEL, 3) + tube('M440,400 L440,480 L580,480 L580,185 L640,185', 14, '#6fa9d8') + house(670, 390, 1).replace('x="22" y="-115" width="44"', 'x="10" y="-115" width="30"').replace('x="-66" y="-115"', 'x="-76" y="-130"') + tube('M686,200 L740,200 L740,330 L716,330', 10, '#6fa9d8') + rect(694, 322, 22, 30, STEEL, 4) + f'<rect x="700" y="352" width="9" height="34" fill="{WATER}"/>'
    + num(246, 78, 1) + big(140, 60, 'rain', 30) + num(42, 440, 2) + big(104, 450, 'lake', 30) + num(330, 232, 3) + big(426, 232, 'water', 26) + big(420, 276, 'works', 26) + num(560, 130, 4) + big(636, 140, 'tank', 30) + num(660, 366, 5) + big(660, 330, 'tap', 30) + big(300, 530, 'pipe under the ground', 28))
put('expl.5.1', rect(0, 0, 800, 600, SKY, 0) + rect(-10, 220, 820, 400, '#c79a68', 0) + rect(-10, 210, 820, 24, GRASS, 0) + f'<rect x="0" y="440" width="800" height="160" fill="{WATER}"/>' + ''.join(el(40 + (k * 97) % 760, 462 + (k * 43) % 120, 26, 18, '#9a8f86', k * 30) for k in range(22)) + cloud(190, 84, .8) + rain(120, 290, 118, 196) + arr(140, 250, 140, 410) + arr(250, 250, 250, 410) + rect(500, 200, 110, 380, '#f3ead6', 0) + f'<rect x="504" y="440" width="102" height="138" fill="{WATER}"/>' + rect(484, 150, 142, 62, '#a9a39a', 4) + line([(500, 150), (500, 50), (610, 50), (610, 150)], 7) + thin(555, 50, 555, 400) + path('M535,400 L540,436 L570,436 L575,400Z', STEEL) + big(700, 190, 'well', 32) + big(195, 340, 'soil', 30) + big(380, 340, 'rain goes', 26) + big(380, 372, 'down', 26) + label(330, 548, 'water between stones', 27))
put('expl.6.0', ''.join(rect(70 + (k % 5) * 134, 130 + (k // 5) * 134, 124, 124, '#4a9bd6' if k < 7 else '#b07a45', 6) for k in range(10)) + big(400, 84, "Earth's surface in 10 equal parts", 34) + rect(190, 450, 40, 40, '#4a9bd6', 5) + big(246, 482, '7 water', 32, INK, 'start') + rect(450, 450, 40, 40, '#b07a45', 5) + big(506, 482, '3 land', 32, INK, 'start'))
put('expl.7', rect(90, 30, 620, 390, '#eaf6fd', 4) + rect(394, 30, 12, 390, '#b07a45', 0) + path('M92,418 L92,370 Q200,310 330,418Z', '#9ccb80') + path('M440,418 Q590,290 708,360 L708,418Z', '#9ccb80') + rect(90, 30, 620, 390, 'none', 4) + rect(40, 420, 720, 40, '#d9ab72', 4) + g(path('M-50,-90 L-40,90 L40,90 L50,-90Z', '#ffffff55') + '<polygon points="-46,-55 46,-55 39,87 -39,87" fill="#bfe6f9" opacity=".55"/>' + path('M-50,-90 L-40,90 L40,90 L50,-90') + thin(-45, -55, 45, -55, BLUE, 3), 245, 306, 1.25) + glass(560, 306, '#a5713d', 1.25) + big(245, 515, 'clear', 36) + big(560, 515, 'brown with mud', 36))
put('expl.9', plant(400, 290, 1.8, droop=True) + path('M299,410 L494,410 L487,502 L313,502Z', WET) + ''.join(path(p, w=8, col='#fffdf5') for p in ('M400,304 L400,480', 'M400,330 Q370,400 340,480', 'M400,330 Q430,400 460,480')) + big(150, 345, 'dry soil', 32) + line([(222, 336), (308, 340)], 3) + big(150, 470, 'damp soil', 32) + line([(236, 460), (322, 456)], 3) + big(690, 210, 'leaves', 32) + big(690, 248, 'hang down', 32) + line([(630, 200), (556, 150)], 3) + big(660, 440, 'roots', 32) + line([(612, 432), (460, 452)], 3))
# ================= covers =================
def wetplate(x, y): return plate(x, y, top=el(x, y, 108, 36, WATER, 0, 'style="stroke-width:2"') + dal(x, y, .9))
put('flow.e2', plate(210, 330, 170, 62, dal(210, 330, 1.1)) + plate(590, 330, 170, 62, el(590, 330, 122, 42, WATER, 0, 'style="stroke-width:2"') + dal(590, 330, 1.1)) + big(210, 460, 'dry', 34) + big(590, 460, 'in water', 34) + big(400, 130, 'Which is easier to wipe?', 42))
def bag(x, y, s=1): return g(path('M-34,-60 Q-34,-96 0,-96 Q34,-96 34,-60', w=10) + rect(-80, -60, 160, 120, '#3f8fc4', 18) + rect(-80, -14, 160, 16, '#2f6a94', 0), x, y, s)
away = rect(-10, 470, 820, 160, '#d9ab72', 0) + plant(230, 330, 1.05, cut=False) + bag(600, 408, 1.1)
put('flow.c1', away + big(400, 70, 'Nobody at home for 2 days.', 36) + big(560, 220, 'Who waters', 36) + big(560, 264, 'the plant?', 36))
put('flow.p1', rect(0, 0, 800, 600, SKY, 0) + rect(-10, 400, 820, 220, '#cbb89a', 0) + saucer(400, 360, 1.3) + big(400, 180, 'Who will come to drink?', 44))
# ================= games =================
def basket(x, y, s=1): return path(f'M{x-62*s},{y} L{x-48*s},{y+70*s} L{x+48*s},{y+70*s} L{x+62*s},{y}Z', '#d9a860') + thin(x - 56 * s, y + 24 * s, x + 56 * s, y + 24 * s) + thin(x - 52 * s, y + 48 * s, x + 52 * s, y + 48 * s)
ic = (tumbler(0, 0, .42), ricepot(0, 0, .36), ''.join(circ(a, b, r, '#eaf7ff') for a, b, r in ((-16, 6, 16), (12, -8, 13), (16, 16, 10))), leafy := el(0, 0, 32, 15, LEAF, -30) + thin(-26, 14, 24, -13), g(crow(), 0, 0, .19))
put('setup.g1.2', ''.join(rect(82 + k * 158 - 42 + j * 8, 262 - j * 10, 64, 84, '#fffdf5', 6) for k in range(5) for j in range(3)) + ''.join(basket(82 + k * 158, 330, 1.05) + circ(82 + k * 158, 190, 42, '#fff') + g(i, 82 + k * 158, 190) for k, i in enumerate(ic)) + big(400, 510, 'How many cards in each?', 42))
def back(x, y): return rect(x - 62, y - 76, 124, 152, '#5b86c9', 10) + circ(x, y, 22, '#dfe9f7')
catface = circ(0, 8, 34, '#e8a050') + poly([(-32, -6), (-30, -42), (-6, -24)], '#e8a050') + poly([(32, -6), (30, -42), (6, -24)], '#e8a050') + dot(-12, 4, 4) + dot(12, 4, 4) + el(0, 16, 5, 3, '#e88a8a') + path('M-10,24 Q0,32 10,24', w=3)
put('setup.g2.1', ''.join((rect(x - 74, y - 84, 148, 168, '#fffdf5', 10) + (g(catface, x, y - 14) + big(x, y + 62, 'A cat', 26) if k == 1 else ''.join(big(x, y - 42 + j * 32, t, 24) for j, t in enumerate(('Sips with', 'a long', 'tube', 'tongue'))))) if k in (1, 6) else back(x, y) for k in range(12) for x, y in [(130 + (k % 4) * 180, 106 + (k // 4) * 194)]))
put('setup.g2.2', rect(-10, 520, 820, 100, '#d9ab72', 0) + kid(230, 550, 1.45, arms=((-80, -190), (80, -190)), mouth='o') + bubble(300, 50, 230, 70, ['Who am I?'], 282, 200, 32) + kid(600, 550, 1.75, '#7a5aa8', girl=True))
# ================= experiments =================
TB = rect(-10, 470, 820, 160, '#d9ab72', 0)
put('setup.e1.1', three(340) + ''.join(q(x, 260) for x in (150, 400, 650)) + big(400, 110, 'Which will become soft?', 42))
def spoonp(x, y, f): return path(f'M{x-6},{y} L{x-10},{y+84} L{x+10},{y+84} L{x+6},{y}Z', f).replace('class="o"', '') + line([(x + 20, y - 8), (x + 125, y - 70)], 11, f'stroke="#8f97a8"') + el(x, y - 4, 32, 15, STEEL) + el(x, y - 6, 23, 8, f, 0, 'style="stroke-width:2"')
put('setup.e1.2', three(380, (WATER, OIL, None), ly=520) + spoonp(150, 290, WATER) + spoonp(400, 290, OIL) + big(150, 130, '4 spoons', 32) + big(150, 168, 'of water', 32) + big(400, 130, '4 spoons', 32) + big(400, 168, 'of oil', 32) + big(650, 168, 'nothing', 32))
def side(x, f): return path(f'M{x-62},400 Q{x-54},468 {x-26},470 L{x+26},470 Q{x+54},468 {x+62},400Z', STEEL) + el(x, 400, 62, 16, '#e4e8ef') + (el(x, 402, 52, 11, f, 0, 'style="stroke-width:2"') if f else '') + g(flakes(), x, 402, .6)
put('setup.e1.3', TB + ''.join(side(x, f) for x, f in ((330, WATER), (490, OIL), (650, None))) + kid(140, 590, 1.5, mouth='o', eyes=8) + clock(490, 180, 92, 1 / 6) + big(694, 170, 'wait', 32) + big(694, 210, '10 minutes', 32))
put('setup.e1.4', plate(400, 400, 340, 120, ''.join(el(x, 396, 44, 22, '#fbf3dc') for x in (250, 400, 550))) + finger(250, 376, 1.15) + big(262, 447, 'water', 28) + big(400, 447, 'oil', 28) + big(540, 447, 'nothing', 28) + big(560, 150, 'Press each one.', 38))
put('setup.e1.5', TB + kid(200, 560, 1.55) + kid(610, 560, 1.85, '#7a5aa8') + bubble(250, 40, 260, 160, ['I guessed …', 'I saw …', 'because …'], 262, 232, 30))
put('setup.e2.1', plate(210, 400, 170, 62, dal(210, 400, 1.1)) + plate(590, 400, 170, 62, el(590, 400, 122, 42, WATER, 0, 'style="stroke-width:2"') + dal(590, 400, 1.1)) + path('M566,250 L560,394 L580,394 L578,250Z', WATER).replace('class="o"', '') + g(tumbler(0, 0, 1.05, False), 625, 200, 1, -105) + big(210, 520, 'stays dry', 32) + big(590, 520, 'gets water', 32))
put('setup.e2.2', plate(400, 390, 290, 104, dal(330, 390, 1.5)) + clothhand(440, 374, 690, 130) + arr(470, 300, 270, 300, RED) + big(320, 268, 'one wipe', 32, RED) + big(400, 560, 'Count your wipes.', 40))
put('setup.e2.3', kid(400, 400, 1.35, mouth='o') + rect(-10, 400, 820, 230, '#d9ab72', 0) + ''.join(path(f'M{x-130},430 Q{x},510 {x+130},430Z', STEEL) for x in (190, 610)) + big(190, 540, 'dry plate', 32) + big(610, 540, 'plate from the water', 32) + big(170, 110, 'Which needed', 32) + big(170, 150, 'fewer wipes?', 32))
# ================= activities =================
def door(x, t, f): return rect(x, 150, 170, 340, f, 6) + circ(x + 146, 330, 9, '#f0c23a') + rect(x + 6, 190, 158, 50, '#fffdf5', 6) + big(x + 85, 225, t, 27)
put('setup.a1.0', rect(-10, 490, 820, 120, '#d9ab72', 0) + door(250, 'kitchen', '#8fb9a3') + door(435, 'bathroom', '#8fa9c9') + door(620, 'balcony', '#c9a58f') + kid(75, 560, 1.5, '#7a5aa8') + kid(185, 570, 1.1, arms=((-56, -70), (80, -150))) + big(510, 90, 'Where is water used?', 40))
put('setup.a2.0', rect(-10, 530, 820, 90, '#d9ab72', 0) + kid(290, 550, 1.75, girl=False, mouth='o', arms=((-62, -60), (100, -66))) + katori(490, 455, 1.0, WATER) + rect(400, 538, 180, 12, '#8c5a2b', 2) + path('M500,395 C560,300 500,190 350,214', w=8, col=RED) + line([(376, 190), (346, 214), (380, 234)], 8, f'stroke="{RED}"') + num(600, 440, 1) + big(700, 452, 'fill', 34) + num(580, 240, 2) + big(680, 252, 'squirt', 34))
put('setup.a2.1', g(kid(0, 0, 1, girl=False, mouth='o', arms=((-62, -60),)), 330, 550, 2.0) + tube('M394,274 L480,300 L402,240', 30, SKIN) + g(tumbler(0, 0, .75, False), 384, 222, 1, -60) + circ(400, 238, 22, SKIN) + big(630, 180, 'What do your', 32) + big(630, 220, 'lips do? And', 32) + big(630, 260, 'your throat?', 32))
def sheet(n): return rect(230, 60, 340, 430, '#fffdf5', 6) + tumbler(400, 150, .8, False) + ''.join(line([(280 + k * 48, 260), (278 + k * 48, 340)], 9, f'stroke="{RED}"') for k in range(n))
put('setup.a3.1', rect(160, -10, 480, 620, '#e4e8ef', 20) + sheet(5) + g(finger(0, 0), 284, 352, 1, 180) + big(430, 440, 'How many?', 36))
# ================= project =================
put('setup.p1.0', rect(0, 0, 800, 600, '#f0dcb4', 0) + rect(260, 60, 480, 340, SKY, 4) + rect(240, 400, 520, 50, '#cbb89a', 4) + saucer(560, 372, .8) + tube('M210,330 L380,350 L470,372', 30, SKIN) + tube('M170,310 L270,338', 44, '#7a5aa8') + circ(470, 374, 20, SKIN) + kid(110, 590, 2.1, '#7a5aa8', arms=((-50, -60),), eyes=8) + kid(300, 590, 1.1, girl=False, arms=((-56, -60), (56, -60)), eyes=5) + big(500, 110, 'outside', 30) + big(580, 500, 'The grown-up', 30) + big(580, 538, 'puts it there.', 30))
put('setup.p1.1', line([(400, 50), (400, 560)], 3) + g(saucer(0, 0, 1, None), 200, 230, 1, -50) + path('M118,300 Q104,390 112,470 L140,470 Q140,390 140,320Z', WATER).replace('class="o"', '') + el(126, 480, 74, 16, WATER) + saucer(600, 420, 1.15) + path('M592,260 L588,424 L610,424 L608,260Z', WATER).replace('class="o"', '') + g(tumbler(0, 0, 1.05, False), 656, 210, 1, -105) + big(200, 560, 'old water out', 32) + big(600, 560, 'fresh water in', 32))
put('setup.p1.2', rect(150, 50, 500, 500, '#fffdf5', 8) + big(400, 104, 'My bird diary', 38) + ''.join(thin(170, 134 + k * 80, 630, 134 + k * 80, '#8a90a0') for k in range(5)) + ''.join(big(180, 188 + k * 80, f'Day {k + 1}', 30, INK, 'start') for k in range(5)) + thin(290, 134, 290, 530, '#8a90a0') + g(rect(-9, -90, 18, 150, '#f0b23a', 2) + poly([(-9, 60), (9, 60), (0, 88)], '#f3dcb8'), 690, 300, 1, 25))
# ================= challenge =================
put('setup.c1.0', away + big(560, 180, 'How will she', 36) + big(560, 224, 'get water?', 36))
put('setup.c1.1', rect(-10, 400, 820, 230, '#d9ab72', 0) + plant(150, 290, .95, cut=False) + bottle(330, 345, 1.0) + tumbler(460, 360, .9) + path('M530,420 Q560,380 600,412 T660,408 Q690,380 650,370 T560,376', w=8, col='#fffdf5') + ''.join(rect(600, 470 + k * 30, 150, 28, c, 3) for k, c in enumerate((RED, '#3f8fc4'))) + big(150, 470, 'plant', 28) + big(330, 470, 'bottle', 28) + big(462, 470, 'water', 28) + big(620, 340, 'cotton string', 28) + big(530, 510, 'books', 28) + big(470, 90, 'What can you make?', 42))
put('setup.c1.2', g(path('M-85,0 L-62,130 L62,130 L85,0Z', POT) + rect(-94, -14, 188, 24, POT, 6), 400, 340, 1.7) + el(400, 322, 150, 30, SOIL) + line([(450, 322), (450, 170)], 12, f'stroke="{LEAF}"') + ''.join(el(a, c, 42, 18, LEAF, r) for a, c, r in ((408, 220, 25), (492, 230, -25), (416, 160, 30), (484, 160, -30))) + finger(310, 334, 1.15) + big(640, 420, 'Damp', 40) + big(640, 466, 'or dry?', 40))
# ================= worksheet, story =================
def wbox(x, b, bg, t): return panel(x, 130, 180, 250, bg) + b + big(x + 90, 424, t, 30) + rect(x + 50, 446, 80, 80, '#fff', 6)
put('ws.ws-core.4', wbox(16, tap(130, 250, .62, 90), '#fffdf5', 'tap') + wbox(212, cloud(302, 200, .6) + rain(266, 350, 240, 320, 26), SKY, 'rain') + wbox(408, tube('M442,260 L554,260', 44, '#6fa9d8') + thin(470, 236, 470, 284) + thin(526, 236, 526, 284), '#d9b88a', 'pipe') + wbox(604, rect(606, 250, 176, 128, GRASS, 4) + el(694, 312, 72, 36, WATER), SKY, 'lake') + big(400, 80, 'Write 1, 2, 3, 4 in the boxes.', 36))
put('story.2', rect(-10, 440, 820, 180, '#d9ab72', 0) + ricepot(230, 380, 1.35) + katori(560, 372, 1.45, WATER, ''.join(el(a, b, 7, 5, '#fffdf5', 0, 'style="stroke-width:2"') for a, b in [(-60 + (k * 29) % 122, -6 + (k * 7) % 20) for k in range(24)])) + big(230, 550, 'rice for lunch', 32) + big(560, 550, 'urad dal for idli', 32))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)

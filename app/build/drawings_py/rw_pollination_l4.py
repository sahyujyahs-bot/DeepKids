"""Pictures for sci.seeds-and-life-cycles.pollination.L4.
python3 app/build/drawings_py/rw_pollination_l4.py <out dir>   writes <key>.svg; render with render_svg.js, add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, leaf, INK
from l45_h4 import rect, path, dashed, thin, sun
from l5_two_strands import big, TEAL

out = {}
YEL, PUR, RED, GRN, DGRN, BRN, SKY, PAPER, WOOD, BLU = '#f6c744', '#a98ad6', '#e4533f', '#7ab648', '#4f8f3a', '#a9794a', '#d3ecf7', '#ffffff', '#ecd6ab', '#4aa3df'
HALDI = '#eda413'
def L(x, y, s, size=25, a='middle', col=INK): return big(x, y, s, size, col, a)
def bg(c): return f'<rect width="800" height="600" fill="{c}"/>'
def ptr(x1, y1, x2, y2): return thin(x1, y1, x2, y2, INK, 3) + dot(x2, y2, 6)
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a); h = 11 + w
    bx, by = x2 - h * c, y2 - h * s
    return thin(x1, y1, round(bx), round(by), col, w) + f'<polygon points="{x2},{y2} {bx - s * h * .62:.0f},{by + c * h * .62:.0f} {bx + s * h * .62:.0f},{by - c * h * .62:.0f}" fill="{col}"/>'
def dots(pts, r=5, f=YEL): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="1.5"/>' for x, y in pts)
def spray(cx, cy, w, h, n, r=4, f=YEL): return dots([(round(cx + w * ((k * .7549 + .3) % 1 - .5)), round(cy + h * ((k * .5698 + .1) % 1 - .5))) for k in range(n)], r, f)

def bee(x, y, s=1, kind='honey', rot=0, flip=False, wings=True, pollen=()):
    body, band, thx, wing = {'honey': ('#eba93a', '#5b3a1e', '#9a6a2c', '#eef6fb'), 'carp': ('#2b2b36', '#2b2b36', '#2b2b36', '#7f9fd0'),
                             'blue': ('#2b2b36', '#6fc3e8', '#b9884d', '#eef6fb'), 'dark': ('#3d3027', '#3d3027', '#3d3027', '#eef6fb'), 'wasp': ('#6b3f24', '#6b3f24', '#3d2a1c', '#eef6fb')}[kind]
    b = ''.join(line([(px, 16), (px - 6, 34), (px + 4, 48)], 4) for px in (2, 16, 30))
    b += el(-40, 2, 46, 27, body, -6)
    if band != body: b += ''.join(f'<path d="M{k},{-22 + abs(k + 40) * .25:.0f} q9,26 0,{48 - abs(k + 40) * .5:.0f}" fill="none" stroke="{band}" stroke-width="9"/>' for k in (-66, -48, -30))
    b += circ(16, -4, 25, thx)
    if wings: b += el(-20, -38, 42, 15, wing, 24, 'opacity="0.9"') + el(-4, -46, 46, 17, wing, 38, 'opacity="0.9"')
    b += circ(48, 2, 17, body if kind != 'blue' else '#2b2b36') + f'<ellipse cx="53" cy="0" rx="6" ry="9" fill="#111"/><circle cx="55" cy="-3" r="2" fill="#fff"/>'
    b += line([(56, -12), (68, -26), (80, -24)], 3) + line([(60, -8), (76, -14), (86, -8)], 3)
    b += dots(pollen, 5)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'

def flower(x, y, r, col, mid=YEL, n=5, rot=0):
    b = ''
    for k in range(n):
        a = rot + k * 360 / n
        b += f'<ellipse class="o" cx="{x}" cy="{y - r * .6}" rx="{r * .36}" ry="{r * .48}" fill="{col}" transform="rotate({a} {x} {y})"/>'
    return b + circ(x, y, r * .26, mid)
def brinjal_side(x, y, s=1, cut=False):  # flower hanging to the right from a stalk; the cone points down
    b = path('M0,-96 C0,-120 -20,-140 -40,-150', w=14, col=DGRN)
    b += path('M-20,-84 C-90,-90 -130,-40 -138,10 C-100,-6 -70,-16 -44,-20 Z', PUR) + path('M20,-84 C90,-90 130,-40 138,10 C100,-6 70,-16 44,-20 Z', PUR)
    b += path('M-34,-70 C-50,-20 -66,10 -62,44 C-40,20 -20,0 0,-20 C20,0 40,20 62,44 C66,10 50,-20 34,-70 Z', '#c3aae6')
    b += path('M-40,-70 Q0,-110 40,-70 L26,-52 L0,-62 L-26,-52 Z', DGRN)
    for k in (-1, 0, 1): b += path(f'M{k * 24 - 11},-44 L{k * 24 + 11},-44 L{k * 15 + 6},60 L{k * 15 - 6},60 Z', YEL)
    return g(b, x, y, s)
def pot(x, y, h=90):
    return rect(x - 34, y - 44, 68, 44, '#c96f3f', 6) + thin(x, y - 44, x, y - 44 - h, DGRN, 8) + leaf(x - 30, y - 74, 28, 12, 25) + leaf(x + 30, y - 88, 28, 12, -25)
def hand(x, y, s=1, rot=0, col='#8d5a3a'):  # a pointing hand, fingertip at (0,0), hand to the right
    b = path('M0,0 C-6,-12 4,-20 16,-18 L96,-20 C130,-34 170,-30 200,-26 L200,60 C160,66 120,60 96,44 C70,40 66,20 84,10 L14,14 C6,12 2,8 0,0 Z', col)
    return g(b + line([(96, 44), (84, 34)], 3) + line([(104, 26), (84, 22)], 3), x, y, s, rot)
def brush(x, y, s=1, rot=0):
    return g(rect(-20, 0, 190, 16, '#5aa7c9', 8) + ''.join(rect(-14 + k * 11, -26, 9, 26, '#fff', 2) for k in range(6)), x, y, s, rot)
def bud(x1, y1, x2, y2, tip='#ffffff', w=26):  # cotton bud: tip at 1, stick to 2
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return g(rect(18, -5, math.hypot(x2 - x1, y2 - y1) - 18, 10, '#e8eef5', 4) + el(8, 0, w, 14, tip), x1, y1, 1, a)
def cap(x, y, s=1): return g(path('M-58,0 L-50,40 L50,40 L58,0 Z', '#c9ced8') + el(0, 0, 58, 16, HALDI), x, y, s)
def spoon(x, y, s=1, rot=0, tip=False): return g(rect(36, -7, 150, 14, '#c9ced8', 7) + el(0, 0, 44, 28, '#dfe3ea') + (path('M-44,0 A44,28 0 0 0 -10,27 A60,60 0 0 1 -10,-27 A44,28 0 0 0 -44,0 Z', HALDI) if tip else ''), x, y, s, rot)
def straw(x, y, s=1, rot=0): return g(rect(0, -9, 190, 18, '#f08a8a', 3) + ''.join(thin(k, -9, k + 14, 9, '#fff', 4) for k in range(20, 180, 34)) + el(0, 0, 5, 9, '#fff'), x, y, s, rot)
def pencil(x, y, s=1, rot=0): return g(rect(0, -11, 130, 22, YEL, 2) + poly([(130, -11), (164, 0), (130, 11)], '#f4dcb0') + poly([(153, -4), (164, 0), (153, 4)], INK) + rect(-16, -11, 16, 22, '#f2a0b0', 4), x, y, s, rot)
def sheet(x, y, w, h): return rect(x, y, w, h, PAPER, 4)
def tape(x, y, s=1): return g(circ(0, 0, 44, '#cfe6f2') + circ(0, 0, 22, WOOD) + path('M40,18 L96,30 L92,46 L30,34 Z', '#e4f2f9'), x, y, s)
def beans(x, y, n, sp=22, cols=8): return ''.join(el(x + (k % cols) * sp, y + (k // cols) * sp, 10, 7, '#f0e2c4', 20 + k * 37 % 90) for k in range(n))
def die(x, y, s=1, face=None):
    p = {5: [(-14, -14), (14, -14), (0, 0), (-14, 14), (14, 14)], None: []}[face]
    return g(rect(-28, -28, 56, 56, '#fff', 10) + ''.join(dot(a, b, 5) for a, b in p), x, y, s)
def plate(x, y, rx, ry, lab=None): return el(x, y, rx, ry, '#dfe3ea') + el(x, y - 2, rx * .78, ry * .72, '#f1f3f7') + (rect(x - 52, y + ry - 6, 104, 40, '#fff8d8', 4) + L(x, y + ry + 23, lab, 26) if lab else '')
def table(things, title=None, head=52):  # things needed, three in a row, each with its name
    b = bg('#fff6e0') + rect(20, 20, 760, 560, WOOD, 18); n = len(things); cols = 3; rows = math.ceil(n / cols)
    for k, (draw, name) in enumerate(things):
        cw, ch = 760 / cols, 550 / rows; cx, cy = 20 + cw * (k % cols + .5), 24 + ch * (k // cols + .5)
        lines = name.split('|')
        b += draw(round(cx), round(cy - 12 * len(lines))) + ''.join(L(round(cx), round(cy + ch / 2 - 12 - 27 * (len(lines) - 1 - j)), t, 24) for j, t in enumerate(lines))
    return b
def rows_sheet(x, y, w, names, n, r, gap, rowh, x0=90, tapes=True, num=True):
    b = ''
    for j, nm in enumerate(names):
        yy = y + rowh * (j + .5)
        b += L(x + 14, yy + 9, nm, 27, 'start')
        for k in range(n):
            cx = x + x0 + r + k * (2 * r + gap)
            b += circ(cx, yy, r, '#fff') + (L(cx, yy + 8, str(k + 1), 23, col='#8a8fa3') if num else '')
        if tapes:
            a, e = x + x0 - 18, x + x0 + n * (2 * r + gap) - gap + 18
            b += f'<rect x="{a}" y="{yy - r - 5}" width="{e - a}" height="{2 * r + 10}" fill="#9fd0e8" opacity="0.35" stroke="#5b9cba" stroke-width="2"/>'
            b += ''.join(f'<rect x="{q - 9}" y="{yy - r - 16}" width="18" height="{2 * r + 32}" fill="#8fc1da" stroke="#3f7d9c" stroke-width="2"/>' for q in (a, e))
    return b
def note(x, y, w, h, lines=6): return rect(x, y, w, h, '#fffdf2', 8) + ''.join(thin(x + 16, y + (k + 1) * h / (lines + 1), x + w - 16, y + (k + 1) * h / (lines + 1), '#b9d4e4', 2) for k in range(lines))

# ---------------------------------------------------------------- opening
def hook():
    b = bg(SKY) + f'<rect y="470" width="800" height="130" fill="#9cc473"/>'
    for x in (130, 560): b += pot(x, 520, 130) + flower(x, 320, 74, PUR)
    b += spray(130, 320, 40, 34, 12) + dashed([(190, 320), (500, 320)], INK, 4) + L(345, 300, 'How does the pollen', 25) + L(345, 360, 'get across?', 25)
    b += bee(400, 180, .95, 'honey', -12, pollen=[(-30, -16), (-10, -22), (14, -24), (-50, 0), (26, 4)]) + arr(490, 158, 590, 132, TEAL)
    b += path('M640,60 q55,-34 110,0 q14,70 -55,118 q-69,-48 -55,-118 Z', '#c99a4b') + ''.join(circ(668 + (k % 3) * 26 + (k // 3 % 2) * 12, 74 + (k // 3) * 24, 10, '#f0cf86') for k in range(8))
    return b + L(695, 216, 'her nest', 27) + L(130, 562, 'plant 1', 27) + L(560, 562, 'plant 2', 27)
out['hook'] = hook()

# ---------------------------------------------------------------- cards
def hib(cx, top, labels=True, whole=True):
    b = path(f'M{cx - 12},{top + 330} C{cx - 120},{top + 300} {cx - 250},{top + 190} {cx - 230},{top + 70} C{cx - 130},{top + 90} {cx - 40},{top + 190} {cx - 12},{top + 330} Z', RED)
    b += path(f'M{cx + 12},{top + 330} C{cx + 120},{top + 300} {cx + 250},{top + 190} {cx + 230},{top + 70} C{cx + 130},{top + 90} {cx + 40},{top + 190} {cx + 12},{top + 330} Z', RED)
    b += path(f'M{cx - 34},{top + 400} L{cx - 60},{top + 318} L{cx - 20},{top + 340} L{cx + 20},{top + 340} L{cx + 60},{top + 318} L{cx + 34},{top + 400} Z', DGRN)
    b += rect(cx - 9, top + 392, 18, 80, DGRN, 2) + rect(cx - 12, top + 40, 24, 300, '#f7b9a9', 10)
    b += thin(cx, top + 20, cx, top + 340, '#b5364a', 5)
    for k in range(9):
        y = top + 80 + k * 24
        for sd in (-1, 1): b += thin(cx + sd * 12, y, cx + sd * 30, y - 8, INK, 3) + circ(cx + sd * 34, y - 9, 8, YEL)
    for k in range(5): b += thin(cx, top + 30, cx - 36 + k * 18, top - 4 - (6 if k in (1, 2, 3) else 0), '#b5364a', 5)
    for k in range(5): b += circ(cx - 36 + k * 18, top - 8 - (6 if k in (1, 2, 3) else 0), 9, '#b5364a')
    b += el(cx, top + 362, 24, 30, '#e7efb9') + ''.join(circ(cx + a, top + c, 5, '#fff') for a, c in ((-9, 350), (9, 350), (-9, 364), (9, 364), (-7, 378), (7, 378)))
    return b
out['expl.0.1'] = hib(330, 90) + L(800 - 250, 70, 'stigma: catches pollen', 25, 'start').replace('x="550"', 'x="470"') + ptr(464, 62, 372, 80) + L(600, 130, 'anther:', 25, 'start') + L(600, 160, 'makes pollen', 25, 'start') + ptr(594, 140, 370, 210) + L(560, 420, 'ovary:', 25, 'start') + L(560, 450, 'the swelling', 25, 'start') + ptr(552, 425, 352, 445) + L(560, 510, 'ovules:', 25, 'start') + L(560, 540, 'can become seeds', 25, 'start') + ptr(552, 510, 340, 468) + L(70, 130, 'petal', 25) + ptr(80, 140, 130, 190)

def tube():
    b = rect(250, 120, 300, 380, '#f9d9cf', 20) + path('M250,150 C230,90 570,90 550,150 L550,170 L250,170 Z', '#b5364a')
    b += el(400, 470, 210, 105, '#e7efb9') + ''.join(circ(x, y, 24, '#fff') for x, y in ((290, 470), (350, 505), (460, 505), (515, 470)))
    b += circ(400, 440, 30, '#fff') + dot(400, 436, 9, '#7a4fb0')
    b += path('M330,92 C340,180 420,220 396,300 C380,350 400,380 400,408', w=12, col=HALDI) + circ(326, 82, 28, YEL) + dot(398, 330, 8, TEAL)
    b += circ(450, 78, 22, YEL) + circ(505, 92, 22, YEL)
    b += L(66, 72, 'pollen grain', 25, 'start') + ptr(228, 66, 300, 80) + L(590, 140, 'stigma (sticky)', 25, 'start') + ptr(584, 136, 535, 142)
    b += L(590, 236, 'pollen tube', 25, 'start') + ptr(584, 230, 408, 240)
    b += L(30, 320, 'male cell', 25, 'start') + L(30, 350, 'from the pollen', 25, 'start') + ptr(222, 330, 392, 330)
    b += L(630, 430, 'egg cell', 25, 'start') + ptr(624, 424, 406, 436) + L(24, 530, 'ovules', 25, 'start') + ptr(114, 522, 272, 478) + L(640, 540, 'ovary', 25, 'start') + ptr(634, 532, 590, 500)
    return b + L(400, 30, 'Inside the flower, cut open', 27)
out['expl.1.0'] = tube()
def fruit():
    b = path('M130,250 C90,260 84,380 170,390 C256,380 250,260 210,250 Z', '#cfe3a0') + path('M120,262 L90,200 L140,226 L170,180 L200,226 L250,200 L220,262 Z', DGRN)
    b += ''.join(circ(x, y, 9, '#fff') for x, y in ((140, 290), (170, 284), (200, 290), (134, 322), (206, 322), (150, 352), (190, 352), (170, 322)))
    b += arr(290, 320, 390, 320, TEAL, 8)
    b += path('M520,170 C420,230 400,470 560,500 C730,480 700,230 600,170 Z', '#5d3a85') + path('M526,196 C446,250 432,452 560,478 C694,452 670,250 594,196 Z', '#fbf3d9')
    b += path('M500,180 L480,130 L540,150 L556,80 L580,150 L640,130 L620,180 Q560,200 500,180 Z', DGRN)
    b += ''.join(el(x, y, 9, 6, '#b88a45', 30) for x, y in ((490, 300), (520, 260), (600, 260), (630, 300), (480, 350), (510, 390), (610, 390), (645, 350), (540, 430), (580, 430), (530, 320), (590, 320), (560, 370)))
    b += L(170, 440, 'ovary in the flower,', 25) + L(170, 472, 'a few millimetres wide', 25) + L(560, 545, 'brinjal', 27) + L(70, 150, 'ovules', 25) + ptr(80, 160, 136, 284)
    return b + L(400, 400, 'some weeks', 25).replace('y="400"', 'y="290"').replace('x="400"', 'x="340"') + L(360, 160, 'seeds', 25) + ptr(398, 166, 514, 256) + L(400, 50, 'Ovules become seeds, the ovary becomes the fruit', 26)
out['expl.1.1'] = fruit()
def papaya():
    b = bg(SKY) + f'<rect y="450" width="800" height="150" fill="#9cc473"/>'
    for x, f in ((190, 0), (610, 1)):
        b += path(f'M{x - 20},470 L{x - 14},200 L{x + 14},200 L{x + 20},470 Z', BRN)
        b += ''.join(leaf(x + 74 * math.cos(a), 176 + 46 * math.sin(a), 66, 20, math.degrees(a)) for a in (-2.9, -2.3, -1.57, -.85, -.25))
        if f: b += ''.join(el(x + a, c, 19, 28, '#8cc152') for a, c in ((-34, 250), (34, 250), (-30, 300), (30, 300), (0, 272))) + flower(x - 66, 236, 24, '#fff') + flower(x + 68, 236, 24, '#fff')
        else: b += ''.join(thin(x, 214, x + a, c, DGRN, 5) + flower(x + a, c + 8, 15, '#fff') for a, c in ((-60, 250), (-34, 290), (34, 290), (60, 250), (-82, 300), (80, 300)))
    b += f'<path d="M285,290 Q400,190 515,246" fill="none" stroke="{HALDI}" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>' + arr(508, 242, 526, 252, HALDI)
    return b + L(400, 320, 'pollen has', 26) + L(400, 352, 'to cross here', 26) + L(190, 510, 'only pollen flowers,', 25) + L(190, 542, 'never any papayas', 25) + L(610, 510, 'fruit flowers', 25) + L(610, 542, 'and young papayas', 25)
out['expl.2.0'] = papaya()
out['expl.2.1'] = L(400, 90, 'Out of every 10 kinds of flowering plant', 29) + ''.join(flower(90 + (k % 5) * 155, 210 + (k // 5) * 160, 62, '#f08fb0' if k < 9 else '#9fd0e8') for k in range(10)) + flower(70, 490, 28, '#f08fb0') + L(112, 499, 'about 9 use animals', 27, 'start') + flower(70, 550, 28, '#9fd0e8') + L(112, 559, 'about 1 uses the wind, or (very few) water', 27, 'start')
def maizeplant(x, y, s=1):
    b = rect(-9, -330, 18, 330, DGRN, 4)
    for dx, yy, r in ((-70, -90, 24), (72, -140, -24), (-72, -200, 24), (66, -250, -28)): b += leaf(dx, yy, 76, 15, r)
    b += ''.join(line([(0, -326), (a, -400 - (40 - abs(a)) * .6)], 5, f'stroke="#c9a23a"') for a in (-54, -30, -10, 12, 32, 54))
    b += path('M10,-190 C50,-200 62,-250 52,-292 C26,-286 10,-240 10,-190 Z', '#a9cf6a') + ''.join(line([(50, -290), (62 + k * 7, -308 - k * 3), (74 + k * 8, -286 + k * 6)], 3, 'stroke="#d98a4a"') for k in range(5))
    return g(b, x, y, s)
def maize():
    b = bg(SKY) + f'<rect y="500" width="800" height="100" fill="{BRN}"/>' + maizeplant(190, 520, 1.05) + maizeplant(590, 520, 1.05)
    b += ''.join(path(f'M{x},{y} q30,-16 60,0 t60,0', w=4, col='#8fb9d2') for x, y in ((300, 90), (420, 130), (300, 180)))
    b += spray(400, 180, 300, 190, 46, 4) + arr(300, 50, 500, 50, '#5b8fae', 7) + L(400, 36, 'wind', 26)
    b += L(20, 60, 'tassel: makes', 25, 'start') + L(20, 90, 'the pollen', 25, 'start') + ptr(110, 98, 168, 124)
    return b + L(660, 300, 'silks: the', 24, 'start') + L(660, 328, 'stigmas', 24, 'start') + ptr(690, 276, 676, 226) + L(660, 420, 'young cob', 24, 'start') + ptr(700, 396, 630, 290) + L(400, 560, 'Pollen from one plant reaches another', 27)
out['expl.3.0'] = maize()
def cob():
    b = ''; miss = {(1, 4), (0, 7)}
    b += path('M70,300 C60,200 240,190 420,210 C520,222 560,270 566,300 C560,330 520,378 420,390 C240,410 60,400 70,300 Z', '#fff3c9')
    for r in range(4):
        for k in range(10):
            x, y = 112 + k * 46, 236 + r * 42
            if k > 8 and r in (0, 3): continue
            if (r, k) in miss: continue
            b += rect(x - 20, y - 18, 40, 36, YEL, 12)
    for r, k, yy in ((0, 7, 120), (0, 5, 150), (1, 4, 180)):
        pass
    for j, (x, y, ok) in enumerate(((250, 218, 1), (342, 218, 1), (434, 236, 0))):
        b += path(f'M{x},{y} C{x + 10},{150 - j * 6} {x + 120},{130 + j * 14} {650},{110 + j * 46}', w=4, col='#c9743a') + (circ(660, 110 + j * 46, 12, YEL) if ok else '')
    b += L(686, 120, 'pollen', 25, 'start') + L(686, 166, 'pollen', 25, 'start') + L(664, 196, 'no pollen', 25, 'start').replace('y="196"', 'y="211"')
    b += L(430, 90, 'silks', 26) + ptr(430, 98, 440, 138) + L(480, 470, 'gaps: no pollen came', 26) + ptr(430, 444, 300, 284) + ptr(500, 444, 436, 250)
    return b + L(170, 470, 'grains of corn', 26) + ptr(170, 444, 158, 372) + L(400, 545, 'One silk goes to one grain. Only three silks are drawn here.', 25)
out['expl.3.1'] = cob()
def tapegrass():
    b = ''
    for k, t in enumerate(('1. Pollen flowers', '2. One slides', '3. The stalk')):
        x = 14 + k * 262
        b += rect(x, 100, 248, 400, '#eef8fd', 6) + f'<rect x="{x + 2}" y="200" width="244" height="260" fill="#8ecbe8"/><rect x="{x + 2}" y="458" width="244" height="40" fill="{BRN}"/>'
        b += L(x + 124, 42, t, 26) + L(x + 124, 74, ('float up', 'into the dip', 'pulls the fruit down')[k], 26)
        b += ''.join(path(f'M{x + a},460 q{-14 + 7 * j},-70 {4},-140', w=9, col=DGRN) for j, a in enumerate((24, 46, 70)))
        if k < 2:
            b += path(f'M{x + 190},460 C{x + 170},380 {x + 206},300 {x + 184},222', w=6, col=DGRN)
            b += f'<path d="M{x + 130},200 Q{x + 184},236 {x + 238},200 Z" fill="#eef8fd"/>' + path(f'M{x + 130},200 Q{x + 184},236 {x + 238},200', w=3, col='#3f7d9c')
            b += ''.join(el(x + 184 + a, 208, 12, 7, '#fff', r) for a, r in ((-14, 30), (14, -30), (0, 90)))
        else:
            b += path(f'M{x + 186},460 c-50,-14 -50,-28 0,-32 c44,-6 44,-20 0,-26 c-44,-6 -44,-20 0,-26 c40,-6 30,-20 0,-28', w=6, col=DGRN) + el(x + 180, 330, 15, 32, '#a9cf6a')
    def boat(x, y): return path(f'M{x - 15},{y - 8} Q{x},{y + 12} {x + 15},{y - 8} Z', '#fff') + thin(x - 4, y - 6, x - 6, y - 22, INK, 2) + thin(x + 4, y - 6, x + 6, y - 22, INK, 2) + dots([(x - 6, y - 24), (x + 6, y - 24)], 4)
    b += boat(52, 198) + boat(110, 198) + ''.join(circ(x, y, 8, '#fff') for x, y in ((92, 250), (112, 320), (96, 380))) + arr(130, 370, 130, 260, INK, 4)
    b += boat(434, 204) + arr(340, 176, 406, 176, INK, 4)
    b += arr(590, 250, 590, 350, INK, 4)
    b += L(138, 532, 'left: pollen flowers', 23) + L(138, 560, 'right: seed flower', 23) + L(400, 532, 'anthers touch', 23) + L(400, 560, 'the stigma', 23) + L(662, 532, 'fruit ripens', 23) + L(662, 560, 'under water', 23)
    return b
out['expl.4.0'] = tapegrass()
def beehair():
    b = bee(270, 330, 2.5, 'honey', -4, pollen=[(0, -24), (12, -12), (22, -22), (28, -6), (6, -4), (-20, -14), (-44, -18), (-60, -4), (-30, 8), (48, 14), (16, 10)])
    b += circ(620, 230, 150, '#fffdf5') + thin(340, 300, 484, 262, INK, 4)
    b += path('M560,360 C590,280 620,190 650,100', w=12, col='#8a5a22')
    for k in range(6):
        x, y = 570 + k * 15, 326 - k * 40
        b += path(f'M{x},{y} l-44,-24', w=6, col='#8a5a22') + path(f'M{x + 4},{y - 12} l46,-10', w=6, col='#8a5a22')
    b += circ(552, 262, 17, YEL) + circ(636, 262, 18, YEL) + circ(594, 176, 17, YEL) + circ(678, 184, 17, YEL)
    return b + L(620, 420, 'one hair, seen through', 25) + L(620, 450, 'a microscope', 25) + L(560, 520, 'pollen grains caught between', 25).replace('x="560"', 'x="590"') + L(590, 550, 'the small branches', 25) + L(210, 90, 'hairs all over her body,', 25) + L(210, 120, 'full of pollen', 25)
out['expl.5.0'] = beehair()
def cupflower(x, y, col, old=False):  # a flower seen from the side, cut open: anthers and stigma stand out
    b = rect(x - 7, y + 10, 14, 112, DGRN, 2) + path(f'M{x - 10},{y + 20} C{x - 90},{y} {x - 110},{y - 70} {x - 100},{y - 110} C{x - 60},{y - 70} {x - 30},{y - 60} {x},{y - 20} C{x + 30},{y - 60} {x + 60},{y - 70} {x + 100},{y - 110} C{x + 110},{y - 70} {x + 90},{y} {x + 10},{y + 20} Z', col)
    for a in (-36, 36): b += thin(x, y - 20, x + a, y - 112, INK, 4) + el(x + a, y - 118, 9, 15, YEL)
    return b + thin(x, y - 10, x, y - 130, DGRN, 7) + circ(x, y - 136, 12, '#b5364a')
def twosteps():
    b = f'<rect y="500" width="800" height="100" fill="#9cc473"/>' + cupflower(190, 380, '#f4a6b8') + cupflower(610, 380, '#f4a6b8')
    b += bee(180, 180, 1.1, 'honey', 6, pollen=[(0, 18), (14, 20), (26, 14), (-20, 20), (-44, 22), (30, 0)]) + spray(190, 236, 110, 20, 9)
    b += bee(600, 180, 1.1, 'honey', 6, pollen=[(14, 20), (-44, 22)]) + dots([(602, 236), (612, 232), (620, 240)], 6)
    b += arr(300, 150, 480, 150, TEAL, 7) + L(390, 130, 'flies on', 26)
    b += L(190, 540, '1. The anthers', 26) + L(190, 572, 'dust her with pollen', 26) + L(610, 540, '2. Some of it rubs off', 26) + L(610, 572, 'on the stigma', 26)
    return b + L(400, 282, 'anther', 25) + ptr(356, 274, 236, 262) + L(400, 360, 'stigma', 25) + ptr(440, 350, 598, 250) + L(400, 50, 'Two flowers of the same kind', 27)
out['expl.5.1'] = twosteps()
def basket():
    b = bg(SKY) + bee(390, 290, 3.1, 'honey', 0, wings=False)
    b += g(el(-60, -52, 60, 17, '#eef6fb', 20, 'opacity="0.9"') + el(-52, -66, 64, 19, '#eef6fb', 34, 'opacity="0.9"'), 390, 290, 2.2)
    b += line([(396, 340), (360, 410), (330, 470)], 15) + el(368, 420, 30, 46, HALDI, 26) + dots([(360, 400), (374, 424), (356, 440), (380, 404)], 4)
    b += dots([(424, 208), (440, 202), (456, 206), (448, 218), (432, 220)], 7)
    b += L(560, 90, 'grains her legs', 26, 'start').replace('x="560"', 'x="540"') + L(540, 120, "can't reach", 26, 'start') + ptr(534, 112, 452, 196)
    b += L(40, 500, 'pollen basket:', 26, 'start') + L(40, 532, 'food for the young', 26, 'start') + ptr(240, 490, 340, 430)
    return b
out['expl.6.0'] = basket()
def hundred():
    b = L(400, 60, '100 grains leave a flower', 29)
    for k in range(100):
        hit = k in (23, 57, 84)
        b += circ(215 + (k % 10) * 41, 110 + (k // 10) * 38, 14, RED if hit else '#f7e3a1')
    return b + circ(70, 528, 14, RED) + L(96, 537, 'reaches a stigma (here 3)', 26, 'start') + circ(70, 570, 14, '#f7e3a1') + L(96, 579, 'lost, or carried to the nest (here 97)', 26, 'start')
out['expl.6.1'] = hundred()
def brinjalcut():
    b = brinjal_side(330, 300, 1.9)
    for k in (-1, 0, 1):
        x = 330 + k * 42; x2 = 330 + k * 28.5
        b += spray((x + x2) / 2, 300, 16, 130, 13, 4, '#fff8dc') + el(x2, 413, 7, 5, INK)
    b += L(560, 250, 'anther:', 26, 'start').replace('x="560"', 'x="612"') + L(612, 282, 'a closed tube', 26, 'start') + ptr(606, 268, 386, 290) + L(560, 420, 'tiny hole', 26, 'start').replace('x="560"', 'x="520"') + L(520, 452, 'at the tip', 26, 'start') + ptr(512, 424, 366, 414) + L(60, 470, 'pollen', 26, 'start') + L(60, 502, 'inside the tubes', 26, 'start') + ptr(150, 450, 282, 320)
    return b + L(620, 90, 'petal', 26) + ptr(610, 100, 540, 210)
out['expl.7.0'] = brinjalcut()
def buzz():
    b = bg('#efe7fb') + brinjal_side(400, 220, 1.5)
    b += g(bee(0, 0, 1.55, 'carp', -62, wings=True), 300, 330) + line([(330, 290), (380, 262)], 7) + line([(345, 330), (388, 300)], 7)
    b += ''.join(path(f'M{x},{y} q14,-14 0,-28 t0,-28', w=5, col='#7a4fb0') for x, y in ((170, 300), (140, 320), (560, 300), (590, 320)))
    b += spray(390, 356, 110, 70, 30, 5) + dots([(330, 350), (344, 366), (322, 376), (350, 340), (338, 392)], 6)
    return b + L(560, 420, 'pollen shoots out', 26, 'start').replace('x="560"', 'x="530"') + L(530, 452, 'of the holes', 26, 'start') + ptr(522, 424, 436, 370) + L(30, 520, 'and lands on her belly', 26, 'start') + ptr(200, 494, 322, 384) + L(700, 300, 'shaking', 26)
out['expl.7.1'] = buzz()
def sizes():
    b = L(400, 54, 'Six bees of India, all at the same scale', 28); k = 5.6 / 130
    for j, (n, mm, kind, x, y) in enumerate((('rock bee', 18, 'honey', 140, 190), ('hive bee', 11, 'honey', 400, 190), ('dwarf bee', 8, 'honey', 640, 190), ('carpenter bee', 25, 'carp', 150, 412), ('blue-banded bee', 12, 'blue', 410, 430), ('stingless bee', 4, 'dark', 640, 430))):
        s = mm * 7.6 / 150
        b += bee(x, y, s, kind) + L(x, (272 if y < 300 else 512), n, 26) + L(x, (302 if y < 300 else 542), f'about {mm} mm', 24, col='#4d4660')
    return b + thin(330, 578, 406, 578, INK, 5) + thin(330, 568, 330, 588) + thin(406, 568, 406, 588) + L(420, 587, '= 10 mm (1 cm)', 24, 'start')
out['expl.8.0'] = sizes()
def dance():
    b = bg('#fff6e0') + rect(14, 70, 376, 440, SKY, 10) + rect(410, 70, 376, 440, '#f0cf86', 10) + L(202, 48, 'outside', 28) + L(598, 48, 'on the comb', 28)
    for r in range(9):
        for c in range(8): b += f'<polygon points="' + ' '.join(f'{440 + c * 46 + (r % 2) * 23 + 22 * math.cos(a):.0f},{100 + r * 46 + 22 * math.sin(a):.0f}' for a in [math.pi / 6 + q * math.pi / 3 for q in range(6)]) + '" fill="#e9bd66" stroke="#c9963f" stroke-width="2"/>' if 440 + c * 46 + (r % 2) * 23 < 770 else ''
    hx, hy = 130, 450; R = 300; a = math.radians(40)
    fx, fy = hx + R * .95 * math.sin(a), hy - R * .95 * math.cos(a)
    b += dashed([(hx, hy - 30), (hx, 190)], INK, 4) + arr(hx + 18, hy - 22, round(fx - 20), round(fy + 30), TEAL, 6) + sun(hx, 130, 32) + rect(hx - 40, hy - 24, 80, 52, '#c99a4b', 6) + el(hx, hy + 8, 12, 7, INK) + L(hx + 54, hy + 30, 'hive', 25, 'start')
    b += ''.join(flower(fx + q, fy + w, 24, '#f08fb0') for q, w in ((-20, 0), (26, -12), (10, 30))) + L(310, 306, 'flowers', 25).replace('x="310"', 'x="322"').replace('y="306"', 'y="320"') + L(202, 110, 'Sun', 25)
    cx, cy = 560, 430
    ex, ey = cx + 200 * math.sin(a), cy - 200 * math.cos(a)
    b += dashed([(cx, cy), (cx, 170)], INK, 4) + rect(cx - 76, 126, 152, 40, '#fff6e0', 6) + L(cx, 155, 'straight up', 25) + arr(cx, cy, round(ex), round(ey), TEAL, 7)
    b += f'<path d="M{ex:.0f},{ey:.0f} C{ex + 90:.0f},{ey + 40:.0f} {cx + 190},{cy + 20} {cx + 8},{cy + 8}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 8"/><path d="M{ex:.0f},{ey:.0f} C{ex - 110:.0f},{ey - 50:.0f} {cx - 120},{cy - 60} {cx - 8},{cy + 2}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 8"/>'
    b += bee(cx + 90 * math.sin(a), cy - 90 * math.cos(a), .62, 'honey', -50)
    for X, Y in ((hx, hy), (cx, cy)): b += f'<path d="M{X},{Y - 110} A110,110 0 0 1 {X + 110 * math.sin(a):.0f},{Y - 110 * math.cos(a):.0f}" fill="none" stroke="{RED}" stroke-width="6"/>'
    return b + L(188, 306, '40°', 26, col=RED) + rect(568, 262, 62, 38, '#fff6e0', 6) + L(599, 291, '40°', 26, col=RED) + rect(480, 462, 236, 40, '#fff6e0', 6) + L(598, 490, 'green: waggle run', 25) + L(400, 560, 'Straight up on the comb stands for the Sun outside', 27)
out['expl.9.0'] = dance()
def sunbird(x, y, s=1, flip=False, pollen=True):
    b = path('M-60,10 L-150,34 L-146,54 L-52,34 Z', '#2b2b55') + el(-10, 12, 62, 36, '#4a3a8c', -12) + el(-24, 6, 46, 20, '#2f2a66', -8) + circ(52, -18, 27, '#3b49a8')
    b += path('M76,-22 C110,-24 134,-6 146,20 C126,2 104,-8 76,-8 Z', '#2b2b36') + dot(60, -24, 5, '#fff') + dot(61, -24, 3)
    b += (dots([(72, -40), (62, -45), (78, -32)], 5) if pollen else '') + line([(0, 46), (6, 66)], 4) + line([(-14, 46), (-8, 66)], 4)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def bat(x, y, s=1):
    b = path('M0,-10 C-40,-60 -110,-60 -150,-20 C-120,-16 -110,0 -104,22 C-84,6 -66,10 -56,34 C-40,14 -20,14 0,30 C20,14 40,14 56,34 C66,10 84,6 104,22 C110,0 120,-16 150,-20 C110,-60 40,-60 0,-10 Z', '#5a4636') + el(0, 6, 24, 36, '#8a6a4a') + circ(0, -34, 20, '#8a6a4a') + poly([(-18, -46), (-20, -70), (-4, -52)], '#8a6a4a') + poly([(18, -46), (20, -70), (4, -52)], '#8a6a4a') + dot(-7, -36, 4) + dot(7, -36, 4)
    return g(b, x, y, s)
def moth(x, y, s=1):
    b = el(-26, -30, 54, 18, '#a58a68', 30) + el(-34, -4, 34, 13, '#c9b08a', 10) + el(-20, 10, 46, 17, '#8a7050', 8) + circ(34, 2, 16, '#8a7050') + dot(40, -2, 4) + line([(42, -12), (64, -30)], 3) + path('M50,6 C74,10 92,20 104,34', w=3)
    return g(b, x, y, s)
def clues():
    b = L(90, 36, 'flower', 27) + L(390, 36, 'clues', 27) + L(695, 36, 'first guess', 27)
    R = ((path('M-38,8 C-50,-30 -30,-38 -6,-32 C20,-50 48,-36 38,2 C28,30 -24,32 -38,8 Z', RED) + el(0, -24, 26, 9, '#a9302a'), 'red, strong, open by day,', 'deep nectar, little smell', sunbird(0, -8, .5, pollen=False), 'sunbird'),
         (flower(0, 0, 42, '#ffffff'), 'white, opens in the evening,', 'strong sweet smell', moth(0, -8, .62), 'hawkmoth'),
         (flower(0, 0, 46, '#e9d9b0', '#c9a23a', 5), 'big, opens at night, lots of', 'nectar, musty smell', bat(0, -6, .44), 'fruit bat'),
         (flower(0, 0, 42, PUR), 'yellow, blue, purple or white,', 'by day, often with a smell', bee(0, -8, .5), 'bee'),
         (''.join(line([(0, 40), (-28 + k * 11, -26)], 4, 'stroke="#c9a23a"') for k in range(6)) + spray(0, -24, 74, 34, 14, 3), 'tiny, dull, no smell, no nectar,', 'lots of loose pollen', ''.join(path(f'M-48,{y} q24,-14 48,0 t48,0', w=5, col='#7fa9c2') for y in (-22, -2)), 'the wind'))
    for k, (f, a, c, v, n) in enumerate(R):
        y = 50 + k * 110
        b += f'<rect x="12" y="{y}" width="776" height="104" rx="10" fill="{"#ffffff" if k not in (1, 2) else "#cfd3ec"}"/>' + g(f, 90, y + 52) + L(168, y + 46, a, 24, 'start') + L(168, y + 78, c, 24, 'start') + g(v, 690, y + 40) + L(690, y + 96, n, 23)
    return b
out['expl.10.0'] = clues()
def uv():
    b = L(215, 80, 'as people see it', 27) + L(585, 80, 'with an ultraviolet camera', 27)
    for x, dark in ((215, 0), (585, 1)):
        for k in range(8):
            b += f'<ellipse class="o" cx="{x}" cy="{300 - 98}" rx="40" ry="76" fill="{"#f6d04d" if not dark else "#e6e1ee"}" transform="rotate({k * 45} {x} 300)"/>'
            if dark: b += f'<ellipse cx="{x}" cy="{300 - 68}" rx="27" ry="42" fill="#4a2c6e" transform="rotate({k * 45} {x} 300)"/>'
        b += circ(x, 300, 36, '#d99a2a' if not dark else '#2e1a48')
    return b + L(400, 530, 'The dark middle shows where the nectar is', 27)
out['expl.11.0'] = uv()
def fly(x, y, s=1, col='#3f4a52', eye=RED, hover=False):
    b = el(-26, 4, 34, 20, '#eba93a' if hover else col, 0)
    if hover: b += ''.join(thin(k, -12, k, 20, INK, 6) for k in (-42, -28, -14))
    b += circ(10, 0, 18, col) + el(-22, -18, 40, 12, '#eef6fb', 18, 'opacity="0.9"') + circ(30, 2, 12, col) + el(35, 0, 7, 10, eye) + ''.join(line([(k, 14), (k - 4, 30)], 3) for k in (-4, 8, 18))
    return g(b, x, y, s)
def mango():
    b = path('M120,560 C180,420 300,260 430,120', w=12, col='#a8653a')
    pts = []
    for k, (x, y) in enumerate(((180, 455), (230, 385), (285, 315), (340, 245), (390, 180))):
        for sd in (-1, 1):
            ex, ey = x + sd * (150 - k * 22), y - 50 + sd * 24
            b += path(f'M{x},{y} L{ex},{ey}', w=6, col='#a8653a')
            pts += [(x + (ex - x) * t + q, y + (ey - y) * t + w) for t in (.35, .6, .85, 1) for q, w in ((0, -12), (8, 12))]
    b += ''.join(flower(round(x), round(y), 15, '#fbe9b0', '#e88a5a') for x, y in pts + [(430, 116), (416, 140)])
    b += fly(190, 300, 1.2) + fly(440, 300, 1.2, '#2f8f86') + fly(520, 130, 1.2, '#5b4a3a', '#7a2f2a', True)
    return b + L(20, 170, 'house fly', 26, 'start') + ptr(90, 182, 166, 284) + L(560, 340, 'blowfly', 26, 'start') + ptr(554, 330, 482, 306) + L(590, 90, 'hoverfly', 26, 'start') + ptr(584, 92, 548, 110) + L(560, 500, 'one spray of', 26, 'start').replace('x="560"', 'x="430"') + L(430, 532, 'mango flowers', 26, 'start') + ptr(424, 500, 250, 420)
out['expl.14.0'] = mango()
def cocoa():
    b = rect(-10, -10, 180, 620, '#8a5f3c', 0) + ''.join(path(f'M{30 + k * 44},0 q12,150 -6,300 t4,300', w=3, col='#6b4629') for k in range(3)) + path('M168,250 C240,250 300,210 360,230', w=9, col='#c98a7a')
    cx, cy = 430, 290
    for k in range(5): b += f'<ellipse class="o" cx="{cx}" cy="{cy - 96}" rx="24" ry="66" fill="#fbe3e3" transform="rotate({k * 72} {cx} {cy})"/>'
    for k in range(5): b += f'<path class="o" d="M{cx - 20},{cy - 20} C{cx - 34},{cy - 70} {cx + 34},{cy - 70} {cx + 20},{cy - 20} Z" fill="#f6e6a8" transform="rotate({36 + k * 72} {cx} {cy})"/>' + f'<line x1="{cx}" y1="{cy - 20}" x2="{cx}" y2="{cy - 62}" stroke="#8a2f4a" stroke-width="5" transform="rotate({k * 72} {cx} {cy})"/>'
    b += circ(cx, cy, 16, '#fff') + fly(540, 205, .5, '#3a3230', '#222')
    return b + L(600, 150, 'midge', 27, 'start') + ptr(596, 156, 554, 196) + thin(650, 260, 690, 260, INK, 5) + thin(650, 250, 650, 270) + thin(690, 250, 690, 270) + L(670, 300, '2 mm', 26) + L(480, 520, 'cocoa flower, about 1.5 cm wide', 26) + L(214, 200, 'tree trunk', 26, 'start').replace('y="200"', 'y="120"') + ptr(208, 116, 150, 130) + L(480, 556, 'drawn much bigger than in life', 24)
out['expl.14.1'] = cocoa()
def robber():
    b = path('M110,330 C60,330 40,300 20,280', w=14, col=DGRN) + path('M110,290 L500,262 C560,250 600,190 660,170 C650,240 655,290 660,330 C665,380 690,430 690,470 C620,440 570,400 500,386 L110,372 C96,350 96,312 110,290 Z', '#f08fb0')
    b += path('M130,308 L230,302 L230,358 L130,356 C122,340 122,324 130,308 Z', '#fff1b8') + thin(150, 318, 690, 300, DGRN, 6) + circ(700, 300, 13, '#b5364a') + thin(160, 346, 660, 352, INK, 4) + el(672, 352, 15, 9, YEL) + path('M110,280 L150,284 L150,378 L110,382 Q84,330 110,280 Z', DGRN)
    b += line([(214, 300), (240, 297)], 9) + bee(300, 212, 1.35, 'carp', 24, True)
    b += L(610, 90, 'stigma', 26) + ptr(630, 100, 696, 282) + L(610, 520, 'anther', 26) + ptr(630, 494, 670, 366) + L(130, 460, 'nectar', 26) + ptr(140, 434, 180, 340) + L(120, 90, 'slit she has bitten', 26, 'start').replace('x="120"', 'x="30"') + ptr(130, 104, 222, 292)
    return b + L(360, 560, "She drinks here and never touches the anther or the stigma", 24)
out['expl.15.0'] = robber()
def figwasp(x, y, s=1, rot=0, wings=True, pol=True, flip=False):
    b = (el(-10, -24, 36, 12, '#eef6fb', 24, 'opacity="0.9"') if wings else '') + el(-24, 4, 28, 13, '#3a2c22') + circ(8, 0, 13, '#3a2c22') + circ(27, 2, 10, '#3a2c22') + dot(30, 0, 3, '#fff') + line([(32, -6), (44, -18)], 3) + ''.join(line([(k, 10), (k - 3, 24)], 3) for k in (0, 8, 16)) + (dots([(4, 6), (12, 8), (-4, 8)], 4) if pol else '')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'
def figcut(cx, cy, s=1, n=26, gap=True):
    b = rect(-8, -190, 16, 50, BRN, 3) + path('M0,-150 C90,-150 150,-60 150,30 C150,120 70,160 0,160 C-70,160 -150,120 -150,30 C-150,-60 -90,-150 0,-150 Z', '#9ec46a') + path('M0,-120 C70,-120 120,-40 120,30 C120,100 60,130 0,130 C-60,130 -120,100 -120,30 C-120,-40 -70,-120 0,-120 Z', '#fbe6d4')
    for k in range(n):
        a = math.pi / 2 + .3 + k * (2 * math.pi - .6) / (n - 1)
        rx, ry = 118, 122 if math.sin(a) > 0 else 126
        x, y = rx * math.cos(a), 8 + ry * math.sin(a) * (1 if math.sin(a) > 0 else .98)
        b += thin(round(x), round(y), round(x * .8), round(8 + (y - 8) * .8), '#b5364a', 4) + circ(round(x * .78), round(8 + (y - 8) * .78), 6 if s < 1 else 7, '#e58aa0')
    b += f'<path d="M-7,126 L-5,164 L5,164 L7,126 Z" fill="#3a2c22"/>'
    return g(b, cx, cy, s)
out['expl.16.1'] = figcut(360, 290, 1.5) + figwasp(352, 566, .62, -80) + L(600, 110, 'tiny flowers', 26, 'start') + L(600, 142, 'line the inside', 26, 'start') + ptr(592, 130, 480, 200) + L(590, 520, 'the only way in,', 26, 'start') + L(590, 552, 'a tiny hole', 26, 'start') + ptr(582, 524, 372, 522) + L(40, 570, 'fig wasp, about 2 mm', 25, 'start') + ptr(312, 562, 334, 562) + L(30, 80, 'the wall of the fig', 26, 'start') + ptr(140, 92, 206, 166)
def figcycle():
    b = ''; P = ((210, 120), (610, 120), (610, 405), (210, 405)); q = .52
    for x, y in P: b += figcut(x, y, q, 18)
    b += figwasp(211, 222, .6, -90) + figwasp(600, 122, .75, 0, False) + dots([(570, 156), (590, 166), (634, 162), (650, 146)], 4) + ''.join(el(x, y, 6, 4, '#fff') for x, y in ((560, 110), (566, 134), (660, 106)))
    b += path('M610,405 L690,382', w=15, col='#fff6e0') + figwasp(622, 402, .6, -16, False, False) + figwasp(592, 432, .6, 0, False, False)
    b += path('M210,405 L130,382', w=15, col='#fff6e0') + figwasp(92, 366, .65, 20, flip=True) + figwasp(190, 410, .65, 0, flip=True)
    b += arr(330, 120, 480, 120, TEAL, 7) + arr(730, 200, 730, 320, TEAL, 7) + arr(480, 405, 330, 405, TEAL, 7)
    T = ((210, 274, '1. She goes in'), (210, 302, 'with pollen'), (590, 234, '2. She spreads pollen,'), (590, 262, 'lays eggs, and dies'), (600, 524, '3. Weeks later, males'), (600, 552, 'bite a tunnel'), (210, 524, '4. Young females leave'), (210, 552, 'with new pollen'))
    return b + ''.join(L(x, y, t, 24) for x, y, t in T)
out['expl.16.2'] = figcycle()
def scorp(x, y, s=1): return g(el(0, 0, 50, 11, '#6b4a3a') + el(-16, -24, 54, 12, '#d9c9a3', 24) + el(-16, 24, 54, 12, '#d9c9a3', -24) + circ(56, 0, 13, '#6b4a3a') + path('M66,4 C84,10 92,24 92,42', w=4) + ''.join(line([(k, 8), (k + 8, 40)], 3) for k in (10, 26, 40)), x, y, s)
def timeline():
    X = lambda m: 90 + (170 - m) * 620 / 80
    b = L(400, 50, 'How old are the fossils?', 28) + thin(50, 400, 750, 400, INK, 6) + ''.join(thin(X(m), 390, X(m), 410, INK, 4) + L(X(m), 440, str(m), 25) for m in range(170, 89, -10)) + L(400, 480, 'million years ago', 26) + arr(620, 530, 750, 530, TEAL) + L(606, 539, 'towards today', 25, 'end')
    b += scorp(X(165) + 20, 230, 1) + thin(X(165), 290, X(165), 396) + dot(X(165), 400, 8, RED) + L(28, 130, 'scorpionfly with', 24, 'start') + L(28, 158, 'a sucking tube', 24, 'start')
    b += flower(X(130), 240, 46, '#fff') + thin(X(130), 290, X(130), 396) + dot(X(130), 400, 8, RED) + L(X(130), 130, 'oldest clear', 24) + L(X(130), 158, 'flower fossils', 24)
    b += path(f'M{X(99) - 80},210 C{X(99) - 90},170 {X(99) + 80},160 {X(99) + 90},220 C{X(99) + 100},300 {X(99) - 90},310 {X(99) - 80},210 Z', '#f2a93a') + g(el(0, 0, 24, 15, '#3a2c22') + circ(28, 0, 9, '#3a2c22') + thin(-22, 0, 20, 0, '#f2a93a', 2) + ''.join(line([(k, 12), (k - 4, 24)], 3) for k in (-10, 4, 16)), X(99) - 30, 262) + bee(X(99) + 30, 222, .45) + thin(X(99), 292, X(99), 396) + dot(X(99), 400, 8, RED)
    return b + L(X(99), 130, 'beetle and bee', 24) + L(X(99), 158, 'in amber', 24)
out['expl.17.0'] = timeline()
def vanilla3():
    b = ''
    for k, (t, t2) in enumerate((('1. The flap is', 'in the way'), ('2. A thin stick', 'lifts the flap'), ('3. The thumb presses', 'them together'))):
        x = 14 + k * 262
        b += rect(x, 100, 248, 420, '#f4fadf', 8) + L(x + 124, 42, t, 25) + L(x + 124, 74, t2, 25)
        b += path(f'M{x + 30},500 L{x + 30},210 C{x + 30},150 {x + 90},130 {x + 130},140 L{x + 130},176 C{x + 90},180 {x + 80},220 {x + 80},260 L{x + 80},500 Z', '#cfe08a')
        ay = 192 if k < 2 else 300
        if k < 2: b += circ(x + 118, 192, 19, YEL)
        else: b += path(f'M{x + 80},190 C{x + 120},200 {x + 130},250 {x + 122},290', w=14, col='#cfe08a') + circ(x + 120, 302, 19, YEL)
        b += el(x + 92, 322, 15, 26, '#b5364a')
        if k == 0: b += path(f'M{x + 78},250 C{x + 130},246 {x + 150},270 {x + 146},320 C{x + 130},290 {x + 110},276 {x + 78},276 Z', '#8cc152')
        else: b += path(f'M{x + 78},256 C{x + 130},236 {x + 170},220 {x + 196},{186 if k == 1 else 180} C{x + 176},{236 if k == 1 else 230} {x + 130},270 {x + 78},280 Z', '#8cc152') if k == 1 else path(f'M{x + 78},236 C{x + 110},216 {x + 150},170 {x + 190},150 C{x + 180},200 {x + 130},240 {x + 78},256 Z', '#8cc152')
    x = 276; b += line([(x + 236, 330), (x + 146, 240)], 9, f'stroke="{BRN}"')
    x = 538; b += path(f'M{x + 244},270 C{x + 200},262 {x + 150},272 {x + 140},300 C{x + 140},332 {x + 190},344 {x + 244},340 Z', '#8d5a3a') + path(f'M{x + 146},300 q12,-18 34,-16 l0,30 q-24,4 -34,-14 Z', '#e8c0a4')
    b += L(200, 150, 'anther', 24).replace('x="200"', 'x="206"') + ptr(190, 158, 140, 184) + L(190, 250, 'flap', 24).replace('x="190"', 'x="220"') + ptr(196, 246, 148, 270) + L(200, 380, 'stigma', 24).replace('x="200"', 'x="206"') + ptr(180, 360, 112, 330) + L(480, 372, 'stick', 24) + ptr(484, 350, 490, 312) + L(726, 390, 'thumb', 24) + ptr(726, 366, 726, 330)
    return b + L(400, 562, 'Inside a vanilla flower, cut open from the side', 26)
out['expl.18.1'] = vanilla3()
def assist():
    b = ''
    for k, t in enumerate(('a feather brush', 'soap bubbles', 'a bee')):
        x = 14 + k * 262
        b += rect(x, 90, 248, 400, SKY, 8) + path(f'M{x},440 C{x + 60},420 {x + 90},380 {x + 120},350', w=14, col=BRN) + leaf(x + 50, 400, 34, 13, -40) + flower(x + 126, 326, 54, '#fff') + L(x + 124, 536, t, 26)
    b += path('M140,300 C120,270 150,230 190,210 C196,250 176,290 146,306 Z', '#d9c9a3') + line([(150, 296), (244, 130)], 7, f'stroke="{BRN}"') + spray(146, 306, 30, 20, 8)
    for x, y, r in ((400, 300, 22), (440, 250, 28), (470, 190, 24), (350, 220, 18), (420, 160, 16)): b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity="0.55" stroke="#5b9cba" stroke-width="3"/>' + dots([(x - 6, y + 4), (x + 7, y - 5)], 3)
    return b + bee(664, 260, .95, 'honey', 28, pollen=[(0, 16), (14, 18), (-20, 18), (28, 10)]) + L(400, 50, 'Three ways to bring pollen to a pear flower', 27)
out['expl.19.0'] = assist()
def thalis():
    b = ''
    for x, t in ((205, "don't need animals"), (595, 'give more with animals')): b += circ(x, 290, 185, '#c9ced8') + circ(x, 290, 166, '#eef0f4') + L(x, 60, t, 27)
    b += path('M90,260 Q140,170 190,260 Z', '#fff') + L(140, 290, 'rice', 24) + circ(275, 225, 52, '#e3b778') + dot(262, 212, 6, '#a9794a') + dot(290, 236, 7, '#a9794a') + L(275, 302, 'roti', 24)
    b += circ(150, 350, 36, '#b98a3a') + el(150, 350, 26, 26, '#f2c443') + L(150, 412, 'dal', 24) + el(265, 352, 34, 24, '#d9b07a', -14) + L(262, 402, 'potato', 24)
    b += path('M480,240 C470,180 540,170 556,214 C560,250 500,270 480,240 Z', '#f6a52c') + L(516, 284, 'mango', 24) + path('M620,196 C610,240 660,270 690,246 C706,220 670,190 648,180 Z', '#5d3a85') + path('M616,194 L648,172 L654,190 L630,206 Z', DGRN) + L(652, 290, 'brinjal', 24)
    b += path('M484,360 A40,40 0 0 1 564,360 Z', '#f08a2c') + L(516, 388, 'pumpkin', 24) + rect(600, 318, 30, 50, '#f2c443', 5) + rect(607, 302, 16, 16, BRN, 2) + L(595, 438, 'mustard oil', 24) + ptr(606, 416, 614, 374) + path('M646,326 L706,326 L698,372 L654,372 Z', '#fff') + el(676, 328, 27, 8, '#5b3a1e') + L(674, 396, 'coffee', 24)
    return b + L(205, 520, 'rice and wheat use their', 24) + L(205, 550, 'own pollen, and so do most dals', 24) + L(595, 520, 'their flowers are visited', 24) + L(595, 550, 'by bees, flies and others', 24)
out['expl.20.0'] = thalis()
def counts():
    b = ''
    for x, t in ((40, 'Britain'), (420, 'India')):
        b += rect(x, 80, 340, 430, '#fffdf2', 10) + L(x + 170, 58, t, 30)
        for k, yr in enumerate((1970, 1980, 1990, 2000, 2010, 2020)):
            y = 140 + k * 66
            b += L(x + 24, y, str(yr), 26, 'start') + thin(x + 16, y + 18, x + 324, y + 18, '#b9d4e4', 2)
            n = (14, 13, 11, 9, 8, 7)[k] if x == 40 else (0, 0, 0, 0, 2, 4)[k]
            b += ''.join(thin(x + 120 + q * 14, y - 20, x + 120 + q * 14, y + 4, INK, 4) for q in range(n)) + (L(x + 130, y, '?', 30, 'start', RED) if not n else '')
    return b + L(210, 552, 'many years to compare', 26) + L(590, 552, 'nothing old to compare with', 26)
out['expl.21.0'] = counts()
out['expl.21.1'] = L(400, 50, 'Harvest from each field, as the years go by', 27) + arr(90, 500, 90, 100, INK, 5) + arr(90, 500, 740, 500, INK, 5) + L(410, 548, 'years', 27) + L(110, 120, 'more', 26, 'start') + L(110, 480, 'less', 26, 'start') + path('M100,420 C300,350 500,260 700,170', w=9, col=TEAL) + path('M100,450 C240,390 340,350 420,345 C520,340 620,345 700,345', w=9, col=RED) + L(470, 190, "crops that don't", 26, 'end', TEAL) + L(470, 222, 'need pollinators', 26, 'end', TEAL) + L(700, 400, 'vegetables that', 26, 'end', RED) + L(700, 432, 'need pollinators', 26, 'end', RED)
def squares():
    b = L(400, 46, 'Did more visits give more fruit, in 41 kinds of crop?', 27)
    for x, t, n, c in ((50, 'wild insects', 41, TEAL), (440, 'honeybees', 6, HALDI)):
        b += L(x + 155, 100, t, 28)
        for k in range(41): b += rect(x + (k % 7) * 45, 124 + (k // 7) * 56, 36, 44, c if k < n else '#ffffff', 5)
        b += L(x + 155, 500, f'yes in {"all 41" if n == 41 else "about 6 of 41"}', 27)
    return b + rect(110, 536, 30, 34, TEAL, 5) + rect(148, 536, 30, 34, HALDI, 5) + L(192, 562, 'more fruit', 26, 'start') + rect(430, 536, 30, 34, '#fff', 5) + L(474, 562, 'no clear gain', 26, 'start')
out['expl.22.0'] = squares()

# ---------------------------------------------------------------- things needed
news = lambda x, y: g(rect(-70, -42, 140, 84, '#e3e1da', 3) + ''.join(thin(-58, k, 58 if k > -24 else 20, k, '#9a9a94', 4) for k in (-28, -12, 4, 20)), x, y)
out['flow.e1'] = table([(lambda x, y: ''.join(bud(x - 84 + (k % 3) * 62, y - 34 + (k // 3) * 50, x - 44 + (k % 3) * 62, y - 48 + (k // 3) * 50, w=14) for k in range(6)), '6 cotton buds'), (lambda x, y: cap(x, y - 14, .9), 'haldi in a cap'), (lambda x, y: tape(x - 20, y, .9), 'clear tape'),
    (lambda x, y: sheet(x - 60, y - 44, 96, 70) + sheet(x - 48, y - 34, 96, 70) + sheet(x - 36, y - 24, 96, 70), '3 sheets of paper'), (lambda x, y: circ(x, y, 34, '#c9ced8') + L(x, y + 10, '₹1', 28), 'a coin'), (lambda x, y: plate(x, y, 88, 34), 'a plate'),
    (lambda x, y: brush(x - 70, y, .95, -6), 'an old toothbrush'), (news, 'newspaper'), (lambda x, y: pencil(x - 90, y - 14, .8, -8) + g(line([(0, 0), (70, -26)], 7, 'stroke="#8f97a6"') + line([(0, -26), (70, 0)], 7, 'stroke="#8f97a6"') + circ(-12, 6, 13, WOOD) + circ(-12, -32, 13, WOOD), x + 24, y + 32), 'pencil, scissors')])
out['flow.e2'] = table([(lambda x, y: bud(x - 50, y - 24, x + 60, y - 40) + bud(x - 50, y + 18, x + 60, y + 2), '2 cotton buds'), (lambda x, y: spoon(x - 60, y, .9, -8), 'a steel spoon'), (lambda x, y: brush(x - 70, y, .95, -6), 'an old toothbrush'),
    (lambda x, y: straw(x - 90, y, .95, -8), 'a straw, cut flat'), (lambda x, y: cap(x, y - 14, .9), 'haldi in a cap'), (lambda x, y: tape(x - 20, y, .9), 'clear tape'),
    (lambda x, y: sheet(x - 60, y - 40, 104, 74) + sheet(x - 46, y - 28, 104, 74), '2 sheets of paper'), (news, 'newspaper'), (lambda x, y: pencil(x - 90, y - 22, .8, -6) + path(f'M{x - 30},{y + 6} l90,-10 l14,42 l-96,8 Z', '#9fd0e8'), 'pencil, dry cloth')])
carriers = ('wind', 'water', 'bee', 'fly', 'hawkmoth', 'fruit bat', 'sunbird', 'fig wasp')
def lst(x, y, names, w=230, rowh=46, size=27, cross=()): return rect(x, y, w, rowh * len(names) + 24, '#fffdf2', 8) + ''.join(L(x + 22, y + 46 + k * rowh, n, size, 'start', '#8a8fa3' if n in cross else INK) + (thin(x + 16, y + 37 + k * rowh, x + 30 + len(n) * 14.5, y + 37 + k * rowh, RED, 4) if n in cross else '') for k, n in enumerate(names))
out['flow.a1'] = bg('#fff6e0') + rect(20, 20, 760, 560, WOOD, 18) + lst(70, 70, carriers, 230, 46) + L(185, 510, 'your list of', 25) + L(185, 540, '8 carriers', 25) + sheet(400, 110, 300, 210) + L(550, 360, 'a sheet of paper', 25) + pencil(460, 440, 1.2, -6) + L(560, 510, 'a pencil', 25)
def hibfront(x, y, r):
    return ''.join(f'<ellipse class="o" cx="{x}" cy="{y - r * .58}" rx="{r * .42}" ry="{r * .5}" fill="{RED}" transform="rotate({k * 72} {x} {y})"/>' for k in range(5)) + line([(x, y), (x + r * .55, y - r * .8)], 12, 'stroke="#f7b9a9"') + dots([(round(x + r * .55 * t + q), round(y - r * .8 * t + w)) for t in (.45, .6, .75, .9) for q, w in ((-9, -4), (9, 4))], 5) + ''.join(circ(round(x + r * .55 + a), round(y - r * .8 + c), 5, '#b5364a') for a, c in ((-8, -12), (2, -16), (12, -14), (16, -5), (10, 2)))
out['flow.a2'] = table([(lambda x, y: hibfront(x, y, 62), 'a hibiscus flower'), (lambda x, y: sheet(x - 62, y - 46, 110, 78) + sheet(x - 46, y - 32, 110, 78), '2 sheets of paper'), (lambda x, y: pencil(x - 84, y, 1, -8), 'a pencil'),
    (lambda x, y: ''.join(g(rect(-60, -8, 100, 16, c, 4) + poly([(40, -8), (58, 0), (40, 8)], c), x, y - 36 + k * 26, 1, -6) for k, c in enumerate((RED, BLU, DGRN, YEL))), 'coloured pens'), (lambda x, y: rect(x - 92, y - 50, 184, 100, '#c99a6a', 10) + g(path('M-76,-10 L30,-10 C50,-6 50,8 30,10 L-76,10 Z', '#dfe3ea') + rect(-128, -11, 54, 22, INK, 6), x + 32, y, .9), 'a table knife and board,|for a grown-up')])
out['flow.p1'] = table([(lambda x, y: note(x - 62, y - 76, 124, 150), 'a notebook'), (lambda x, y: pencil(x - 84, y, 1, -8), 'a pencil'), (lambda x, y: lst(x - 62, y - 84, ('A', 'W', 'P', '?'), 124, 36, 26), 'your list of|food groups'),
    (lambda x, y: ''.join(g(rect(-60, -8, 100, 16, c, 4) + poly([(40, -8), (58, 0), (40, 8)], c), x, y - 36 + k * 26, 1, -6) for k, c in enumerate((RED, BLU, DGRN, YEL))), 'coloured pens'), (lambda x, y: sheet(x - 84, y - 60, 168, 120) + ''.join(thin(x - 84 + k * 24, y - 60, x - 84 + k * 24, y + 60, '#9fd0e8', 2) for k in range(1, 7)) + ''.join(thin(x - 84, y - 60 + k * 24, x + 84, y - 60 + k * 24, '#9fd0e8', 2) for k in range(1, 5)), 'squared paper')])
box = lambda x, y, s=1, holes=True, lid=True: g(path('M-60,-20 L-52,60 L52,60 L60,-20 Z', '#e4f0f6') + path('M-56,20 L-52,60 L52,60 L56,20 Z', HALDI) + (el(0, -24, 68, 20, '#5aa7c9') + (''.join(dot(k, -24, 4) for k in (-16, 0, 16)) if holes else '') if lid else ''), x, y, s)
pin = lambda x, y, s=1, rot=0: g(thin(0, 0, 90, 0, '#8f97a6', 5) + circ(96, 0, 10, RED), x, y, s, rot)
tissue = lambda x, y: path(f'M{x - 56},{y - 20} q28,-26 56,-4 q28,20 56,-2 l-8,52 q-26,20 -50,2 q-26,-16 -50,2 Z', '#fff')
out['flow.ch1'] = table([(lambda x, y: box(x, y - 14, .85, False), 'a small box with a lid'), (lambda x, y: pin(x - 50, y, 1, -14), 'a pin, for a grown-up'), (lambda x, y: cap(x, y - 14, .9), 'haldi in a cap'),
    (lambda x, y: sheet(x - 64, y - 48, 92, 66) + sheet(x - 52, y - 38, 92, 66) + sheet(x - 40, y - 28, 92, 66), '3 sheets of paper'), (lambda x, y: bud(x - 50, y, x + 60, y - 16), 'a cotton bud'), (lambda x, y: tape(x - 20, y, .9), 'tape'),
    (tissue, 'a paper tissue'), (lambda x, y: ''.join(el(x - 46 + (k * 31) % 94, y - 20 + (k * 17) % 42, 11, 4, '#fff', k * 40) for k in range(12)), 'a few grains of rice'), (lambda x, y: pencil(x - 84, y, 1, -8), 'a pencil')])

# ---------------------------------------------------------------- steps
SH = lambda: sheet(20, 110, 760, 330) + rows_sheet(20, 120, 760, 'AB', 8, 29, 18, 155, 90)
out['setup.e1.0'] = bg(WOOD) + SH() + L(400, 74, 'tape over the circles, sticky side up', 28) + cap(400, 500, 1) + L(250, 530, 'haldi', 27) + ptr(292, 520, 340, 512) + L(660, 490, 'small pieces hold', 24) + L(660, 518, 'the ends down', 24) + ptr(690, 464, 660, 388)
out['setup.e1.1'] = bg(WOOD) + note(90, 60, 620, 470, 7) + L(400, 118, 'My guess', 32) + L(130, 220, 'Bee A will mark', 29, 'start') + rect(400, 180, 70, 56, '#fff', 6) + L(486, 220, 'of 8 flowers.', 29, 'start') + L(130, 320, 'Bee B will mark', 29, 'start') + rect(400, 280, 70, 56, '#fff', 6) + L(486, 320, 'of 8 flowers.', 29, 'start') + L(130, 420, 'I think so because …', 29, 'start') + pencil(560, 470, 1, -24)
def abdip():
    b = ''
    for k, (n, y0) in enumerate((('Bee A', 20), ('Bee B', 310))):
        b += rect(14, y0, 772, 270, ('#fff', '#f2f7e4')[k], 12) + L(36, y0 + 44, n, 29, 'start') + cap(110, y0 + 180, .95) + bud(124, y0 + 166, 190, y0 + 70, HALDI) + L(110, y0 + 254, 'dip once', 25)
    b += arr(210, 200, 330, 200, TEAL, 7)
    def rw(y, x0, n, r, lab): return L(x0 - 16, y + 9, lab, 27, 'end') + ''.join(circ(x0 + r + q * (2 * r + 10), y, r, '#fff') + L(x0 + r + q * (2 * r + 10), y + 8, str(q + 1), 23, col='#8a8fa3') for q in range(n)) + f'<rect x="{x0 - 8}" y="{y - r - 5}" width="{n * (2 * r + 10) + 6}" height="{2 * r + 10}" fill="#9fd0e8" opacity="0.35" stroke="#5b9cba" stroke-width="2"/>'
    b += rw(200, 384, 8, 19, 'A') + bud(404, 172, 470, 80, HALDI) + L(600, 264, 'touch each flower once', 25)
    b += plate(290, 480, 62, 24) + bud(290, 452, 356, 380, HALDI) + L(290, 564, 'tap 10 times', 25) + bud(440, 430, 500, 360, HALDI) + brush(416, 470, .8, 0) + L(480, 564, 'brush 10 times', 25) + arr(190, 490, 222, 490, TEAL, 6) + arr(356, 490, 396, 490, TEAL, 6) + arr(552, 490, 590, 490, TEAL, 6)
    b += L(690, 440, 'then touch', 25) + L(690, 472, 'the 8 flowers', 25) + L(690, 504, 'in row B', 25)
    return b
out['setup.e1.2'] = abdip()
def grid(x, y, ws, hs, heads, first=(), size=24):
    b = rect(x, y, sum(ws), hs[0] + hs[1] * (len(first) or hs[2]), '#fffdf2', 4) + f'<rect x="{x + 2}" y="{y + 2}" width="{sum(ws) - 4}" height="{hs[0] - 2}" fill="#f6e3a8"/>'
    X = x
    for w, h in zip(ws, heads):
        for j, t in enumerate(h.split('|')): b += L(X + w / 2, y + 32 + j * 28, t, size)
        X += w
        if X < x + sum(ws): b += thin(X, y, X, y + hs[0] + hs[1] * (len(first) or hs[2]))
    for k in range(len(first) or hs[2]): b += thin(x, y + hs[0] + k * hs[1], x + sum(ws), y + hs[0] + k * hs[1]) + (L(x + ws[0] / 2, y + hs[0] + (k + .5) * hs[1] + 9, first[k], 27) if first else '')
    return b
out['setup.e1.3'] = bg(WOOD) + grid(30, 50, (100, 160, 160, 160, 160), (130, 70), ('Try', 'A: how|many of|8?', 'A: faint|from|number …', 'B: how|many of|8?', 'B: faint|from|number …'), ('1', '2', '3')) + sheet(60, 430, 480, 130) + ''.join(circ(100 + k * 56, 495, 22, '#fff') + L(100 + k * 56, 503, str(k + 1), 23, col='#8a8fa3') for k in range(8)) + g(path('M-70,0 Q0,-60 70,0 Q0,60 -70,0 Z', '#fff') + circ(0, 0, 26, '#8a5a3a') + dot(0, 0, 12), 660, 480) + L(660, 562, 'look closely', 26)
out['setup.e1.4'] = bg(WOOD) + ''.join(sheet(40 + k * 375, 100, 345, 210) + rows_sheet(40 + k * 375, 100, 345, 'AB', 8, 11, 8, 105, 62, True, False) + L(212 + k * 375, 76, f'try {k + 2}: new sheet', 28) + bud(90 + k * 375, 390, 180 + k * 375, 375) + bud(240 + k * 375, 390, 330 + k * 375, 375) + L(212 + k * 375, 450, '2 new cotton buds', 26) for k in (0, 1)) + cap(400, 500, .9) + L(540, 530, 'haldi', 26)
out['setup.e1.5'] = bg(WOOD) + note(90, 50, 620, 490, 9) + ''.join(L(130, 130 + k * 140, t, 30, 'start') for k, t in enumerate(('I thought that …', 'I saw that …', 'I think it happened because …'))) + pencil(540, 490, 1.1, -20)
out['setup.e2.0'] = bg(WOOD) + sheet(40, 70, 720, 410) + rows_sheet(40, 80, 720, ('cotton', 'spoon', 'brush', 'straw'), 6, 29, 32, 97, 150, True, False) + L(400, 50, '4 rows of 6 flowers, tape sticky side up', 28) + cap(400, 525, .9) + L(540, 552, 'haldi', 27)
out['setup.e2.1'] = bg(WOOD) + bud(110, 180, 280, 150, w=34) + spoon(500, 170, 1.2, -8) + brush(100, 420, 1.15, -6) + straw(470, 420, 1.15, -8) + ''.join(L(x, y, t, 29) for x, y, t in ((195, 250, 'cotton bud'), (580, 250, 'back of a spoon'), (195, 500, 'toothbrush'), (580, 500, 'straw')))
out['setup.e2.2'] = bg(WOOD) + sheet(30, 330, 740, 170) + rows_sheet(30, 340, 740, ('spoon',), 6, 34, 30, 150, 140) + cap(150, 210, 1.1) + spoon(150, 180, 1, -50, True) + L(150, 300, '1. dip once', 27) + spoon(222, 388, 1, -56, True) + arr(420, 250, 640, 250, TEAL, 7) + L(530, 226, '2. one soft touch each', 27) + L(400, 556, 'The same for the other three, each in its own row', 27)
out['setup.e2.3'] = bg(WOOD) + sheet(40, 70, 360, 250) + rows_sheet(40, 76, 360, ('cotton', 'spoon', 'brush', 'straw'), 6, 11, 10, 60, 140, True, False) + L(220, 362, 'the second sheet', 27) + spoon(520, 200, 1.1, -4) + path('M470,180 q50,-50 110,-16 q40,40 -6,76 q-70,20 -104,-60 Z', '#9fd0e8') + L(600, 300, 'wipe the tools dry', 27) + bud(160, 470, 290, 450, w=32) + L(220, 530, 'a new cotton bud', 27) + brush(480, 440, .9) + straw(470, 500, .9) + L(590, 560, 'these too', 27)
def gtab(): return bg(WOOD) + plate(200, 400, 150, 62, 'nest') + plate(600, 400, 150, 62, 'seeds')
card = lambda x, y, r=0: g(rect(-46, -64, 92, 128, '#8fb7d6', 8) + rect(-34, -52, 68, 104, '#b9d4e8', 5) + flower(0, 0, 26, '#fff'), x, y, 1, r)
out['setup.g1.0'] = gtab() + ''.join(card(160 + k * 4, 180 - k * 4) for k in range(4)) + L(170, 90, '12 cards, face down', 26) + beans(330, 130, 40, 22, 8) + L(410, 90, '40 beans', 26) + die(660, 180, 1.2, 5) + L(660, 90, 'a die', 26)
def gturn():
    b = bg(WOOD) + rect(40, 40, 250, 190, '#fffdf2', 10) + flower(90, 90, 36, RED) + L(200, 100, 'Hibiscus', 27) + L(165, 156, 'take 3 grains,', 25) + L(165, 192, 'lands on 4, 5, 6', 25)
    b += L(510, 70, '3 beans are on the bee', 27) + beans(470, 130, 3, 44, 3) + bee(700, 170, .7)
    b += arr(460, 170, 260, 330, TEAL, 7) + arr(540, 170, 560, 220, TEAL, 7) + die(580, 265, 1.1, 5) + arr(590, 310, 600, 350, TEAL, 7)
    return b + plate(200, 420, 150, 62, 'nest') + plate(600, 420, 150, 62, 'seeds') + L(190, 300, 'some go home', 26) + L(400, 290, 'roll once', 26).replace('x="400"', 'x="460"') + L(700, 290, 'for each', 26) + L(400, 560, 'If the roll is not on the card, the bean goes back', 26)
out['setup.g1.1'] = gturn()
out['setup.g1.2'] = gtab() + L(200, 200, '?', 110) + L(600, 200, '?', 110) + L(200, 290, '16 or more?', 32) + L(600, 290, '6 or more?', 32) + L(400, 80, 'Count both plates after 12 flowers', 30)
def carr():
    b = bg('#fff6e0') + L(400, 50, 'The eight carriers', 30)
    D = (lambda x, y: ''.join(path(f'M{x - 48},{y + k} q24,-14 48,0 t48,0', w=5, col='#7fa9c2') for k in (-16, 4, 24)), lambda x, y: path(f'M{x - 60},{y} q30,-16 60,0 t60,0 l0,40 l-120,0 Z', '#8ecbe8'), lambda x, y: bee(x, y, .8), lambda x, y: fly(x, y, 1.3), lambda x, y: moth(x - 10, y, 1), lambda x, y: bat(x, y + 8, .55), lambda x, y: sunbird(x, y, .62, pollen=False), lambda x, y: figwasp(x, y, .9, 0, True, False))
    for k, n in enumerate(carriers):
        x, y = 110 + (k % 4) * 193, 190 + (k // 4) * 250
        b += rect(x - 90, y - 90, 180, 210, '#fffdf2', 10) + D[k](x, y - 10) + L(x, y + 98, n, 26)
    return b
out['setup.a1.0'] = carr()
out['setup.a1.1'] = bg(WOOD) + lst(270, 70, carriers, 260, 54, 30, ('wind', 'hawkmoth', 'fruit bat', 'sunbird')) + L(640, 220, 'four are', 27) + L(640, 254, 'used already', 27) + pencil(600, 420, 1, -30)
def pulled():
    b = bg(WOOD) + sheet(40, 50, 720, 490)
    for x, y, r in ((130, 150, -30), (150, 310, 10), (620, 130, 30), (160, 450, -16), (600, 440, 20)): b += el(x, y, 78, 46, RED, r)
    b += rect(372, 420, 16, 90, DGRN, 2) + path('M340,430 L330,370 L362,392 L398,392 L430,370 L420,430 Z', DGRN) + rect(367, 130, 26, 266, '#f7b9a9', 10)
    for k in range(8):
        for sd in (-1, 1): b += thin(380 + sd * 13, 170 + k * 22, 380 + sd * 30, 162 + k * 22, INK, 3) + circ(380 + sd * 34, 161 + k * 22, 7, YEL)
    for k in range(5): b += thin(380, 130, 344 + k * 18, 92, '#b5364a', 5) + circ(344 + k * 18, 88, 8, '#b5364a')
    return b + hand(428, 250, .9, 10) + L(380, 580, 'petals off, tube left in the middle', 27)
out['setup.a2.0'] = pulled()
def cutflower():
    b = bg(WOOD) + rect(40, 110, 720, 380, '#c99a6a', 20)
    b += g(hib(0, 0), 620, 300, 1, 90).replace('', '') if False else ''
    b += rect(60, 288, 90, 16, DGRN, 2) + path('M130,256 L220,236 L200,270 L200,322 L220,356 L130,336 Q116,296 130,256 Z', DGRN) + rect(200, 282, 320, 28, '#f7b9a9', 10)
    for k in range(8):
        for sd in (-1, 1): b += thin(300 + k * 24, 296 + sd * 13, 308 + k * 24, 296 + sd * 30, INK, 3) + circ(309 + k * 24, 296 + sd * 34, 7, YEL)
    for k in range(5): b += thin(516, 296, 556, 262 + k * 17, '#b5364a', 5) + circ(560, 262 + k * 17, 8, '#b5364a')
    b += dashed([(70, 296), (300, 296)], '#ffffff', 5) + g(path('M-10,-10 L150,-10 C172,-6 172,10 150,12 L-10,12 Z', '#dfe3ea') + rect(150, -13, 120, 28, INK, 8), 210, 214, 1, -8) + hand(474, 172, .9, -6)
    return b + L(400, 72, 'a grown-up cuts along the dashed line', 28) + L(190, 440, 'look inside here', 27) + ptr(190, 412, 160, 330)
out['setup.a2.1'] = cutflower()
out['setup.a2.2'] = bg(WOOD) + note(40, 50, 720, 490, 8) + ''.join(g(hib(0, 0), x, 130, .74) for x in (222, 582)) + L(222, 515, 'plant 1', 27) + L(582, 515, 'plant 2', 27) + pencil(340, 510, .8, -14)
def groups():
    b = bg(WOOD)
    for k, (h, t, fs) in enumerate((('A', 'an animal helps', ('mango, apple, guava,', 'brinjal, pumpkin,', 'mustard oil, coffee')), ('W', 'wind or own pollen', ('rice, wheat, maize,', 'ragi, most dals')), ('P', 'we eat a plant part', ('potato, onion, carrot,', 'spinach, sugar,', 'banana')), ('?', 'not sure', ('look it up later',)))):
        x, y = 30 + (k % 2) * 375, 30 + (k // 2) * 275
        b += rect(x, y, 365, 262, '#fffdf2', 10) + L(x + 44, y + 62, h, 50, col=TEAL) + L(x + 80, y + 56, t, 27, 'start') + ''.join(L(x + 30, y + 120 + j * 42, f, 26, 'start') for j, f in enumerate(fs))
    return b
out['setup.p1.0'] = groups()
out['setup.p1.1'] = bg(WOOD) + grid(40, 40, (130, 450, 140), (60, 88), ('Day', 'what I ate', 'A, W, P, ?'), ('1', '2', '3', '4', '5')) + pencil(480, 560, .8, -14)
out['setup.p1.2'] = bg(WOOD) + sheet(90, 40, 620, 520) + ''.join(thin(90 + k * 40, 40, 90 + k * 40, 560, '#b9dcee', 2) for k in range(1, 16)) + ''.join(thin(90, 40 + k * 40, 710, 40 + k * 40, '#b9dcee', 2) for k in range(1, 13)) + thin(130, 480, 680, 480, INK, 6) + ''.join(L(190 + k * 140, 526, c, 36) for k, c in enumerate('AWP?')) + rect(170, 440, 40, 40, HALDI, 0) + L(230, 420, 'one square = one food', 27, 'start')
out['setup.ch1.0'] = bg(WOOD) + path('M90,420 C200,380 600,380 710,420 L740,520 L60,520 Z', '#9fd0e8') + L(400, 490, 'folded cloth', 27) + el(360, 360, 180, 60, '#5aa7c9') + el(360, 352, 150, 44, '#7fc0dc') + ''.join(dot(k, 352, 6) for k in (330, 360)) + g(thin(0, 0, 120, 0, '#8f97a6', 7) + circ(126, 0, 13, RED), 390, 350, 1, -56) + hand(452, 240, 1.1, -30) + L(250, 150, '3 tiny holes', 28) + ptr(270, 164, 332, 340) + L(190, 250, 'lid', 28) + ptr(200, 262, 224, 330)
def tests():
    b = bg(WOOD)
    for k, t in enumerate(('1. rub the lid', '2. tip it slowly', '3. shake 3 times')): b += rect(14 + k * 262, 60, 248, 460, '#fffdf2', 10) + L(138 + k * 262, 110, t, 27) + sheet(34 + k * 262, 440, 208, 50)
    b += box(138, 320, 1) + bud(150, 280, 226, 210) + path('M90,250 q24,-20 50,0', w=5, col=TEAL)
    b += g(box(0, 0, 1), 400, 300, 1, 120) + path('M330,200 A110,110 0 0 1 480,210', w=5, col=TEAL) + g(box(0, 0, 1), 662, 290, 1, 180) + ''.join(path(f'M{x},{y} q12,-20 0,-44', w=5, col=TEAL) for x, y in ((578, 300), (562, 310), (746, 300), (762, 310)))
    return b + L(400, 566, 'Each test over a clean sheet of paper', 27)
out['setup.ch1.1'] = tests()
out['setup.ch1.2'] = bg(WOOD) + ''.join(rect(14 + k * 262, 60, 248, 460, '#fffdf2', 10) for k in range(3)) + box(138, 360, 1, True, False) + path('M70,290 q34,-26 68,-4 q34,20 68,-4 l-10,34 q-30,16 -58,2 q-30,-14 -58,2 Z', '#fff') + el(138, 210, 68, 20, '#5aa7c9') + ''.join(dot(k, 210, 4) for k in (122, 138, 154)) + arr(138, 234, 138, 270, TEAL, 5) + path('M340,190 L460,190 L404,400 L396,400 Z', '#ffffff') + path('M366,290 L434,290 L404,396 L396,396 Z', HALDI) + el(400, 190, 60, 16, '#f1f3f7') + box(662, 310, 1.1) + ''.join(el(630 + k * 16, 346 + (k % 2) * 14, 10, 4, '#fff', k * 40) for k in range(5)) + ''.join(L(138 + k * 262, 466, a, 26) + L(138 + k * 262, 498, c, 26) for k, (a, c) in enumerate((('tissue under', 'the lid'), ('a paper cone with', 'a tiny opening'), ('rice grains', 'in the box')))) + L(400, 566, 'or an idea of your own', 27)
out['setup.ch1.3'] = bg(WOOD) + note(60, 40, 680, 510, 8) + L(100, 90, 'Best design: …      Dots from 3 shakes: …', 28, 'start') + rect(100, 140, 290, 340, '#eef7e0', 8) + rect(410, 140, 290, 340, '#fbe6e0', 8) + L(245, 190, 'The flower wins …', 28) + L(555, 190, 'The flower loses …', 28) + pencil(560, 520, .9, -14)

# ---------------------------------------------------------------- story and flashcards that were wrong
def tree():
    b = bg('#dcebc9') + path('M330,600 C360,470 356,330 350,170 L300,60 L340,40 L390,150 L400,20 L440,20 L440,160 L510,50 L545,75 L470,210 C460,330 470,480 510,600 Z', '#7a5a3c')
    b += path('M352,230 C240,190 120,190 20,150 L24,126 C140,160 260,160 360,190 Z', '#7a5a3c') + path('M462,240 C560,190 680,190 790,140 L786,118 C670,160 560,150 466,196 Z', '#7a5a3c')
    b += ''.join(el(x, y, 92, 46, c) for x, y, c in ((70, 60, '#6fa64a'), (210, 30, '#5b9440'), (350, 10, '#6fa64a'), (500, 16, '#5b9440'), (640, 36, '#6fa64a'), (760, 64, '#5b9440')))
    b += path('M390,120 C300,110 240,110 190,96 L192,80 C250,94 310,94 394,100 Z', '#7a5a3c') + path('M436,120 C520,110 570,108 620,92 L618,76 C560,92 510,94 432,100 Z', '#7a5a3c')
    C = [(30 + k * 20, 156 + k * 3.1) for k in range(16)] + [(478 + k * 20, 212 - k * 4.1) for k in range(16)] + [(204 + k * 22, 96 + k * 2) for k in range(7)] + [(470 + k * 22, 110 - k * 2) for k in range(7)]
    for k, (x, y) in enumerate(C): b += f'<path d="M{x - 14},{y:.0f} A14,{24 + k % 3 * 5} 0 0 0 {x + 14},{y:.0f} Z" fill="#4a3322" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect y="540" width="800" height="60" fill="#8fb765"/>'
    def person(x, y, h, dress, hair, plait): return path(f'M{x - h * .2},{y} L{x - h * .12},{y - h * .6} L{x + h * .12},{y - h * .6} L{x + h * .2},{y} Z', dress) + circ(x, y - h * .74, h * .14, '#7a4a2e') + path(f'M{x - h * .15},{y - h * .74} A{h * .15},{h * .15} 0 0 1 {x + h * .15},{y - h * .76} Q{x},{y - h * .84} {x - h * .15},{y - h * .74} Z', hair) + (line([(x - h * .12, y - h * .7), (x - h * .2, y - h * .46)], 8) if plait else circ(x - h * .17, y - h * .8, h * .06, hair))
    return b + person(110, 570, 190, '#8a3f5a', '#9a9a9a', False) + person(200, 570, 130, '#4f9a7a', '#222', True)
out['story.3'] = tree()
out['term.16'] = buzz()
def shakeflower(): return bg('#efe7fb') + brinjal_side(400, 260, 1.9) + ''.join(path(f'M{x},{y} q18,-20 0,-40 t0,-40 t0,-40', w=6, col='#7a4fb0') for x, y in ((90, 340), (60, 360), (710, 340), (740, 360))) + L(400, 520, 'back and forth, very fast', 29) + arr(330, 560, 240, 560, INK, 5) + arr(470, 560, 560, 560, INK, 5)
out['term.17'] = shakeflower()
out['term.19'] = robber()
out['term.35'] = basket()
out['term.23'] = dance()
def sunb(): return bg('#e6f2dc') + path('M0,470 C200,440 400,470 800,420', w=16, col=BRN) + ''.join(path(f'M{x},{y} C{x - 20},{y - 70} {x + 50},{y - 110} {x + 110},{y - 80} C{x + 90},{y - 40} {x + 60},{y} {x},{y} Z', '#f0642c') for x, y in ((560, 440), (520, 330))) + thin(560, 440, 520, 330, DGRN, 7) + sunbird(290, 330, 1.7) + line([(290, 440), (292, 456)], 5) + L(300, 90, 'pollen on the forehead', 27) + ptr(330, 104, 408, 254) + L(620, 560, 'palash flower', 27) + ptr(620, 530, 610, 420) + L(190, 560, 'sunbird', 27)
out['term.24'] = sunb()
def amber(): return path('M170,330 C150,170 300,90 440,110 C610,120 680,230 640,370 C600,500 260,520 170,330 Z', '#f2a93a') + path('M220,250 C240,190 300,160 350,156', w=8, col='#fbdc9a') + g(el(0, 0, 90, 56, '#4a2f1c') + thin(-84, 0, 84, 0, '#8a6038', 4) + circ(110, 0, 34, '#4a2f1c') + ''.join(line([(k, 46), (k - 16, 84), (k - 2, 100)], 6) + line([(k, -46), (k - 16, -84), (k - 2, -100)], 6) for k in (-40, 10, 60)) + line([(134, -22), (170, -50)], 5) + line([(134, 22), (170, 50)], 5), 380, 310) + dots([(330, 240), (350, 232), (450, 250), (466, 380), (300, 384), (520, 262), (420, 236)], 8) + L(640, 90, 'pollen grains', 27) + ptr(620, 100, 528, 254) + L(130, 530, 'beetle', 27) + ptr(160, 504, 330, 350) + L(620, 540, 'amber: old, hard tree sap', 27).replace('x="620"', 'x="560"') + ptr(620, 514, 600, 420)
out['term.31'] = amber()
def tassel(): return bg(SKY) + f'<rect y="530" width="800" height="70" fill="{BRN}"/>' + maizeplant(360, 545, 1.2) + spray(360, 110, 190, 90, 16, 4) + L(560, 90, 'tassel', 29, 'start') + ptr(552, 82, 424, 76) + L(560, 250, 'silks', 29, 'start') + ptr(552, 242, 462, 206) + L(560, 400, 'young cob', 29, 'start') + ptr(552, 390, 412, 290)
out['term.9'] = tassel()

def bigwasp(x, y, s=1, rot=0):  # a fig wasp seen close: three body parts, narrow waist, two pairs of wings, six legs, bent feelers, a thin egg tube behind
    b = thin(-92, 10, -150, 22, INK, 4) + ''.join(line([(a, 14), (a + d, 42), (a + d * 1.9, 66)], 5) for a, d in ((-14, -14), (2, 2), (18, 16)))
    b += path('M-20,4 C-40,-24 -84,-20 -98,8 C-84,34 -40,28 -20,4Z', '#3a2c22') + ''.join(path(f'M{k},-13 q7,18 0,35', 'none', 4, '#a06a3a') for k in (-76, -60, -44)) + el(2, 0, 25, 20, '#3a2c22') + circ(40, 2, 18, '#3a2c22') + el(46, -2, 6, 8, '#d9452f')
    b += line([(50, -12), (62, -34), (84, -42)], 4) + line([(54, -6), (74, -20), (96, -20)], 4)
    b += path('M6,-14 C-20,-80 -96,-96 -118,-66 C-110,-40 -40,-20 6,-14Z', '#eaf5fb', None, None, 'opacity="0.92"') + path('M2,-12 C-34,-44 -96,-46 -104,-26 C-90,-8 -34,-8 2,-12Z', '#dcecf5', None, None, 'opacity="0.92"') + path('M-2,-18 C-40,-56 -80,-70 -104,-66', 'none', 2)
    return g(b + dots([(-4, 12), (8, 14), (2, 4)], 4), x, y, s, rot)
out['term.29'] = bg('#fff6e0') + L(400, 48, 'fig wasp', 34) + figcut(210, 290, 1.25) + figwasp(212, 532, .6, -80) + L(14, 74, 'a fig, cut open', 26, 'start') + L(262, 530, 'she pushes in', 26, 'start') + L(262, 562, 'through the small hole', 26, 'start') + ptr(256, 506, 216, 484)
out['term.29'] += circ(590, 260, 170, '#ffffff') + bigwasp(606, 262, 1.15) + thin(478, 368, 704, 368, INK, 4) + thin(478, 358, 478, 378, INK, 4) + thin(704, 358, 704, 378, INK, 4) + L(591, 402, 'about 2 mm', 26) + L(590, 470, 'the wasp, made much bigger', 26)
out['term.18'] = bg('#fff6e0') + L(400, 48, 'mutualism', 34) + figcut(190, 308, 1.05) + bigwasp(646, 280, 1.15) + arr(440, 280, 358, 280, INK, 7) + arr(400, 280, 478, 280, INK, 7) + L(190, 520, 'the fig gets', 28) + L(190, 554, 'pollen carried', 28) + L(630, 520, 'the wasp gets', 28) + L(630, 554, 'a place for her eggs', 28) + L(190, 94, 'fig, cut open', 26) + L(630, 160, 'fig wasp, made bigger', 26)
def tomatoplant(x, y): return path(f'M{x},{y} L{x},{y - 170}', 'none', 10, DGRN) + ''.join(el(x + sg * 30, y - h, 30, 13, GRN, -24 * sg) for h in (50, 100, 150) for sg in (-1, 1)) + el(x, y - 182, 13, 26, GRN) + circ(x - 20, y - 78, 14, RED) + circ(x + 20, y - 124, 14, RED)
def bumble(x, y, flip=False): return f'<g transform="translate({x} {y}) scale({-.62 if flip else .62} .62)">' + el(-8, -30, 30, 14, '#eef6fb', 24) + el(0, 0, 38, 28, '#2b2b36') + path('M-14,-26 Q-4,0 -14,26 L2,28 Q12,0 2,-28Z', YEL) + path('M-36,-8 Q-28,0 -36,8 Q-40,0 -36,-8Z', '#fff') + circ(38, 0, 16, '#2b2b36') + dot(43, -4, 4, '#fff') + line([(46, -12), (58, -26)], 3) + '</g>'
out['term.38'] = bg('#fff6e0') + L(400, 46, 'greenhouse', 34) + L(400, 88, 'closed glass: no wild insects get in', 27) + poly([(70, 220), (400, 116), (730, 220)], '#e3f3fa') + rect(90, 220, 620, 300, '#dceffa', 0) + ''.join(thin(x, 220, x, 520, '#9dbccb', 4) for x in (214, 338, 462, 586)) + ''.join(thin(400, 120, x, 218, '#9dbccb', 4) for x in (214, 338, 462, 586))
out['term.38'] += ''.join(tomatoplant(x, 516) for x in (150, 276, 524, 650)) + rect(340, 450, 120, 66, '#d9a95a', 4) + circ(400, 482, 12, INK) + ''.join(bumble(x, y, f) for x, y, f in ((400, 400, False), (340, 290, True), (470, 320, False), (420, 250, True))) + rect(60, 518, 680, 16, BRN, 3) + L(400, 572, 'bumblebees live in the box inside', 27) + L(212, 262, 'tomato plants', 24)
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, b in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(wrap(b))
    print(len(out))

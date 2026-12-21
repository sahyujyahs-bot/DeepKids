"""Code-drawn diagrams for Science L5 units (atoms and bonds, gills, fire, axolotl and more).
python3 app/build/drawings_py/l45_h501.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#9a9aa4', '#f28c28', '#f4a6b8', '#bfe3f5'
EXTRA = '<style>.nt{font:700 24px sans-serif;fill:#fff}.nb{font:700 30px sans-serif;fill:#fff}.m{font:700 34px sans-serif;fill:#1f2440}</style>'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(EXTRA + body)
def T(x, y, s, c='t', a='middle'): return text(x, y, s, c, a)
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3, arrow_end=False):
    return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"' + (' marker-end="url(#a)"' if arrow_end else '') + '/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'

def plus(cx, cy, r=6, col='#fff'):
    return f'<path d="M{cx-r},{cy} H{cx+r} M{cx},{cy-r} V{cy+r}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'

def nucleus(n, r=30, col=BLUE):
    b = circ(0, 0, r, col)
    if n <= 8:
        pts = {1: [(0, 0)], 2: [(-9, 0), (9, 0)], 3: [(-10, 6), (10, 6), (0, -10)], 4: [(-9, -9), (9, -9), (-9, 9), (9, 9)],
               5: [(-10, -10), (10, -10), (0, 0), (-10, 10), (10, 10)], 6: [(-10, -12), (10, -12), (-14, 0), (14, 0), (-10, 12), (10, 12)],
               7: [(-10, -14), (10, -14), (-15, 0), (0, 0), (15, 0), (-10, 14), (10, 14)],
               8: [(-10, -15), (10, -15), (-17, -3), (0, -3), (17, -3), (-17, 12), (0, 12), (17, 12)]}[n]
        sc = r / 30
        for x, y in pts: b += plus(x * sc, y * sc, 5 * sc)
    else:
        b += f'<text class="nt" x="0" y="8" text-anchor="middle" style="font-size:{22 if n > 9 else 24}px">{n}+</text>'
    return b

def atom(shells, n, outer=ORG, inner=ORG, hl=False, ghost=False, ion=None, leave=False, nr=30, ringr=None, show_nuc=True):
    """Drawn around (0,0). shells = dot counts per ring; outer/inner = dot colours; hl = red halo on the outermost ring."""
    R = ringr or {1: [66], 2: [62, 112], 3: [58, 104, 150]}[len(shells)]
    b = ''
    for r in R: b += f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{INK}" stroke-width="3" opacity=".55"/>'
    if hl: b += f'<circle cx="0" cy="0" r="{R[-1]}" fill="none" stroke="{RED}" stroke-width="13" opacity=".35"/>'
    if show_nuc: b += nucleus(n, nr)
    for i, (k, r) in enumerate(zip(shells, R)):
        last = i == len(shells) - 1
        tot = k + (1 if ghost and last else 0)
        for j in range(tot):
            a = math.radians(-90 + 360 * j / tot + (14 if i % 2 else 0) + (0 if tot > 1 else 0))
            x, y = r * math.cos(a), r * math.sin(a)
            if ghost and last and j == tot - 1:
                b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 4"/>'
            else:
                b += circ(round(x), round(y), 9, outer if last else inner)
    if ion: b += ion
    return b

def charge(txt, x, y):
    return circ(x, y, 18, '#fff') + f'<text class="s" x="{x}" y="{y+7}" text-anchor="middle" style="stroke:none">{txt}</text>'

def lab(x, y, s, c='s'): return T(x, y, s, c)

def single(uid, key, shells, n, label, sub=None, **kw):
    big = max(len(shells), 1)
    b = g(atom(shells, n, **kw), 400, 290, 1.25 if big < 3 else 1.1)
    b += lab(400, 520, label, 't')
    if sub: b += lab(400, 555, sub)
    put(uid, key, b)

def pair(uid, key, left, right, labels, arrow_between=True, s=.78):
    b = g(left, 200, 280, s) + g(right, 600, 280, s)
    if arrow_between: b += f'<line class="o" x1="340" y1="280" x2="460" y2="280" marker-end="url(#a)"/>'
    for x, t in labels: b += lab(x, 520, t, 't')
    return b

def ball(cx, cy, r, f, lt=None):
    b = circ(cx, cy, r, f)
    if lt: b += f'<text class="nt" x="{cx}" y="{cy+9}" text-anchor="middle" style="font-size:{int(r*.9)}px">{lt}</text>'
    return b
def pdots(x, y, col=ORG, vert=False):
    return circ(x, y - 8, 8, col) + circ(x, y + 8, 8, col) if vert else circ(x - 8, y, 8, col) + circ(x + 8, y, 8, col)

# ---------- atoms ----------
OX, CA, NI, HY, NA, CL, LI = ('O', 8, [2, 6]), ('C', 6, [2, 4]), ('N', 7, [2, 5]), ('H', 1, [1]), ('Na', 11, [2, 8, 1]), ('Cl', 17, [2, 8, 7]), ('Li', 3, [2, 1])

def oxygen(uid, key, label='oxygen, 2 and 6'): single(uid, key, [2, 6], 8, label)
def carbon(uid, key, label='carbon, 2 and 4'): single(uid, key, [2, 4], 6, label)
def carbon_outer(uid, key, label='4 outer electrons'): single(uid, key, [2, 4], 6, label, inner=GREY, outer=RED, hl=True)
def chlorine_free(uid, key, label, sub=None, **kw): single(uid, key, [2, 8, 7], 17, label, sub, **kw)

def sodium_chlorine(uid, key):
    a = g(atom([2, 8, 1], 11, outer=RED, hl=True), 200, 280, .8) + g(atom([2, 8, 7], 17, outer=RED, hl=True), 600, 280, .8)
    put(uid, key, a + lab(200, 500, 'sodium 1', 't') + lab(600, 500, 'chlorine 7', 't') + lab(400, 285, '+', 'm'))

def lens(cx, cy, r, d):
    h = math.sqrt(r ** 2 - (d / 2) ** 2)
    return f'<path d="M{cx},{cy-h:.0f} A{r},{r} 0 0 0 {cx},{cy+h:.0f} A{r},{r} 0 0 0 {cx},{cy-h:.0f}Z" fill="#ffe9b0" stroke="{INK}" stroke-width="3"/>'

def h2_overlap(uid, key, label, sub=None):
    b = circ(330, 290, 100, '#fff') + circ(470, 290, 100, '#fff') + lens(400, 290, 100, 140)
    b += circ(330, 290, 100, 'none').replace('class="o"', 'class="o n"') + circ(470, 290, 100, 'none').replace('class="o"', 'class="o n"')
    b += circ(330, 290, 12, BLUE) + plus(330, 290, 6) + circ(470, 290, 12, BLUE) + plus(470, 290, 6)
    b += circ(400, 270, 10, ORG) + circ(400, 310, 10, ORG)
    b += lab(330, 430, 'H', 't') + lab(470, 430, 'H', 't') + lab(400, 500, label, 't')
    if sub: b += lab(400, 535, sub)
    put(uid, key, b)

def h2_line(uid, key, label):
    b = ''
    for x in (250, 550): b += g(atom([1], 1, ringr=[52], nr=18), x, 280, 1)
    b += thin(302, 280, 498, 280, INK, 8) + circ(400, 268, 10, ORG) + circ(400, 292, 10, ORG)
    b += lab(250, 395, 'H', 't') + lab(550, 395, 'H', 't') + lab(400, 500, label, 't')
    put(uid, key, b)

def water_body(cx, cy, mode='dots'):
    b = ''
    hs = [(-130, 110), (130, 110)]
    for hx, hy in hs:
        if mode == 'line': b += thin(cx, cy, cx + hx, cy + hy, INK, 9)
    b += ball(cx, cy, 56, RED, 'O')
    for hx, hy in hs: b += circ(cx + hx, cy + hy, 36, '#fff') + f'<text class="s" x="{cx+hx}" y="{cy+hy+8}" text-anchor="middle" style="stroke:none">H</text>'
    if mode != 'line':
        for hx, hy in hs:
            mx, my = cx + hx * .55, cy + hy * .55
            px, py = (-hy, hx); n = math.hypot(px, py); px, py = px / n * 9, py / n * 9
            b += circ(round(mx + px), round(my + py), 9, ORG) + circ(round(mx - px), round(my - py), 9, ORG)
    return b

def water(uid, key, label, mode='dots'):
    put(uid, key, water_body(400, 210, mode) + lab(400, 500, label, 't'))

def hydroxyl(uid, key, label, ion=False):
    b = ''
    b += circ(330, 290, 0, 'none') if False else ''
    b += ball(310, 290, 66, RED, 'O') + circ(500, 290, 40, '#fff') + f'<text class="s" x="500" y="298" text-anchor="middle" style="stroke:none">H</text>'
    b += circ(400, 282, 9, ORG) + circ(400, 300, 9, ORG)
    if ion:
        b += circ(310, 205, 12, ORG).replace('class="o"', 'class="o" style="stroke-width:4"') + charge('1&#8722;', 375, 225)
    put(uid, key, b + lab(400, 500, label, 't'))

def methane(uid, key, label):
    b = ''
    for hx, hy in ((-150, -110), (150, -110), (-150, 110), (150, 110)):
        mx, my = 400 + hx / 2, 290 + hy / 2
        b += circ(mx - 6, my - 6, 8, ORG) + circ(mx + 6, my + 6, 8, ORG)
    b += ball(400, 290, 56, '#6b6f7a', 'C')
    for hx, hy in ((-150, -110), (150, -110), (-150, 110), (150, 110)):
        b += circ(400 + hx, 290 + hy, 34, '#fff') + f'<text class="s" x="{400+hx}" y="{298+hy}" text-anchor="middle" style="stroke:none">H</text>'
    put(uid, key, b + lab(400, 520, label, 't'))

def h2o_reaction(uid, key):
    def h2(cx, cy): return circ(cx - 22, cy, 24, '#fff') + circ(cx + 22, cy, 24, '#fff') + f'<text class="s" x="{cx-22}" y="{cy+8}" text-anchor="middle" style="stroke:none">H</text><text class="s" x="{cx+22}" y="{cy+8}" text-anchor="middle" style="stroke:none">H</text>'
    def o2(cx, cy): return circ(cx - 28, cy, 32, RED) + circ(cx + 28, cy, 32, RED)
    def w(cx, cy): return circ(cx - 44, cy + 36, 22, '#fff') + circ(cx + 44, cy + 36, 22, '#fff') + circ(cx, cy, 36, RED)
    b = h2(110, 190) + h2(110, 300) + o2(135, 420) + arrow(240, 300, 400, 300)
    b += w(530, 200) + w(640, 380)
    b += lab(400, 530, '2 H&#8322; + O&#8322; &#8594; 2 H&#8322;O', 't')
    put(uid, key, b)

# ---------- special pictures ----------
def gills():
    uid = 'sci.body.heart-blood-breath.L5'
    cy = lambda x: 290 + 28 * math.sin(x / 140)
    pts = [(x, cy(x)) for x in range(40, 781, 20)]
    b = ''
    for x in range(70, 770, 30):
        y = cy(x); sl = 28 / 140 * math.cos(x / 140); ang = math.degrees(math.atan(sl))
        for sg in (-1, 1):
            b += el(x, y + sg * 62, 9, 40, '#f5836b', -ang * 0 + ang * 1)
    b += f'<polyline points="{" ".join(f"{x},{y:.0f}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<polyline points="{" ".join(f"{x},{y:.0f}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>'
    # small fish head outline bottom-left
    b += path('M60,520 Q120,455 210,485 Q250,500 262,525 Q250,552 210,565 Q120,590 60,520Z', '#9fc7e8') + el(205, 520, 4, 4, INK) + path('M170,490 Q155,525 172,560', 'none')
    b += dot(232, 510, 6) + line([(262, 525), (240, 528)])
    b += T(175, 596, 'one gill filament', 's') if False else ''
    b += T(560, 150, 'filament', 't') + thin(560, 160, 560, 222 if False else 250, INK, 3)
    b += T(250, 160, 'lamellae', 't') + thin(250, 170, 258, 200, INK, 3)
    put(uid, 'term.13', b)
gills()

def hand_bud():
    uid = 'sci.body.how-bodies-build-themselves.L5'
    b = path('M0,0 L0,600 L120,600 L120,0Z', '#f7c9b0') if False else ''
    b += f'<rect class="o" x="-10" y="-10" width="150" height="620" fill="#f4c0a4"/>'
    b += path('M130,170 Q210,150 330,150 Q540,150 600,260 Q640,330 560,430 Q460,470 330,440 Q220,430 130,420Z', '#f9d3be')
    import random
    rnd = random.Random(7)
    # cell group at the lower-right edge
    cx0, cy0 = 520, 405
    for k in range(7):
        a = rnd.random() * 6.28; r = 8 + rnd.random() * 22
        b += circ(round(cx0 + r * math.cos(a)), round(cy0 + r * math.sin(a) * .6), 11, ORG)
    for k in range(70):
        d = (rnd.random() ** 1.7) * 330
        a = math.radians(rnd.uniform(185, 335))
        x = cx0 + d * math.cos(a) * 1.1; y = cy0 + d * math.sin(a) * .7
        if 150 < x < 600 and 160 < y < 440 and (x - cx0) ** 2 + (y - cy0) ** 2 > 40 ** 2:
            b += dot(round(x), round(y), 5, '#d9602d')
    b += T(400, 60, 'a hand bud', 't')
    b += T(560, 505, 'signal cells', 's') + T(260, 505, 'fewer dots far away', 's')
    put(uid, 'term.9', b)
hand_bud()

def axolotl():
    uid = 'sci.body.how-bodies-build-themselves.L5'
    b = f'<rect x="0" y="0" width="800" height="600" fill="#bfe3f5"/><rect class="o" x="-10" y="470" width="820" height="150" fill="#c9b17a"/>'
    for x, y, r in ((90, 520, 14), (700, 530, 18), (610, 500, 10), (160, 555, 10)): b += el(x, y, r, r * .7, '#a8946a')
    for x, y, r in ((120, 150, 12), (160, 100, 8), (650, 130, 14)): b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".5" stroke="{INK}" stroke-width="2"/>'
    # far legs
    b += line([(450, 400), (470, 455)], 14) + line([(310, 395), (300, 450)], 12)
    # tail
    b += path('M520,330 Q640,290 730,350 Q640,420 520,385Z', '#f4a6b8') + path('M560,320 Q640,270 720,330', 'none', 4)
    b += el(420, 360, 170, 55, '#f7b9c9')
    b += el(250, 350, 90, 62, '#f9c6d3')
    # gills: feathery stalks
    for ang in (-62, -40, -18):
        a = math.radians(ang); x0, y0 = 300, 322
        x1, y1 = x0 + 100 * math.sin(a) * -1 * 0 + 95 * math.cos(math.radians(ang + 90)) * 0, 0
    for k, (dx, dy) in enumerate(((-10, -95), (45, -90), (95, -55))):
        x0, y0 = 305, 320
        b += line([(x0, y0), (x0 + dx, y0 + dy)], 7, 'stroke="#d94f6a"')
        for t in (.45, .7, .95):
            px, py = x0 + dx * t, y0 + dy * t
            b += line([(px, py), (px - 20, py - 8)], 5, 'stroke="#d94f6a"') + line([(px, py), (px + 20, py + 6 if k == 2 else py - 8)], 5, 'stroke="#d94f6a"')
    b += dot(215, 330, 7) + line([(180, 375), (215, 385)], 3)
    # near front legs
    b += line([(300, 395), (318, 462)], 16) + line([(235, 400), (229, 428)], 16)
    b += f'<circle cx="228" cy="438" r="11" fill="#fff1e6" stroke="{INK}" stroke-width="3.5"/>'
    b += line([(300, 462), (322, 462)], 6) if False else ''
    b += line([(500, 405), (520, 462)], 16)
    b += T(400, 560, 'regrowing a leg', 't') if False else T(400, 56, 'regrowing a leg', 't')
    b += thin(235, 440, 170, 500, INK, 3) if False else ''
    put(uid, 'term.14', b)
axolotl()

def turtle():
    uid = 'sci.body.kidneys-and-waste.L5'
    b = f'<rect width="800" height="600" fill="#1f2a56"/>'
    for k in range(30): b += dot((k * 211) % 800, (k * 67) % 280, 2 + k % 2, '#fff6e0')
    b += circ(660, 100, 40, '#f6e9a8')
    b += f'<path d="M0,330 Q100,300 200,330 T400,330 T600,330 T800,330 V420 H0Z" fill="#2f5fa0" stroke="{INK}" stroke-width="4"/>'
    b += f'<rect class="o" x="-10" y="430" width="820" height="180" fill="#d8bf86"/>'
    # shell dome
    b += path('M20,470 Q60,330 230,330 Q330,340 360,470Z', '#6f7a4a')
    for x in (120, 200, 270): b += line([(x, 345), (x - 20, 470)], 3)
    # neck and head
    b += path('M330,440 Q380,360 430,350 Q520,320 600,355 Q650,375 640,410 Q600,445 520,440 Q440,480 380,470Z', '#8b9560')
    b += path('M575,375 Q640,375 660,395 Q650,420 590,420Z', '#98a36c')
    b += circ(525, 372, 13, '#fff') + dot(528, 372, 7) + dot(532, 369, 2.5, '#fff')
    b += line([(642, 396), (620, 400)], 3)
    # tear
    b += f'<path d="M520,392 Q505,420 515,445 Q525,470 535,490" fill="none" stroke="#e8f6ff" stroke-width="12" stroke-linecap="round" opacity=".95"/>'
    b += f'<path class="o" d="M530,478 C540,495 546,502 546,508 A16,16 0 0 1 514,508 C514,502 520,495 530,478Z" fill="#e8f6ff"/>'
    b += T(400, 56, 'salt gland', 't') if False else ''
    b += T(640, 545, 'salt gland', 't') + thin(590, 538, 540, 400, '#fff6e0', 3) if False else ''
    b += f'<text class="t" x="610" y="520" text-anchor="middle">salt gland</text>' + f'<line x1="570" y1="505" x2="530" y2="410" stroke="{CREAM}" stroke-width="3" marker-end="url(#a)"/>'
    put(uid, 'term.16', b)
turtle()

def prawn():
    uid = 'sci.body.skeleton.L5'
    b = circ(400, 300, 0, 'none') if False else ''
    b += f'<circle cx="400" cy="300" r="250" fill="#fff0b0"/><circle cx="400" cy="300" r="190" fill="#ffe27a"/>'
    for k in range(16):
        a = math.radians(k * 22.5)
        b += thin(400 + 258 * math.cos(a), 300 + 258 * math.sin(a), 400 + 285 * math.cos(a), 300 + 285 * math.sin(a), '#f2a516', 5)
    segs = ''
    n = 8
    for i in range(n):
        th = math.radians(-140 + i * 24)
        R = 150
        x, y = 400 + R * math.cos(th), 300 + R * math.sin(th)
        rot = math.degrees(th) + 90
        sz = 1 - i * .04
        segs += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{30*sz:.0f}" ry="{58*sz:.0f}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})" fill="#f6b79a" fill-opacity=".55" stroke="{INK}" stroke-width="4"/>'
    th = math.radians(-140 + 8 * 24); x, y = 400 + 150 * math.cos(th), 300 + 150 * math.sin(th)
    for da in (-30, 0, 30):
        segs += f'<ellipse cx="{x+10:.0f}" cy="{y+22:.0f}" rx="15" ry="42" transform="rotate({math.degrees(th)+90+da:.0f} {x+10:.0f} {y+22:.0f})" fill="#f6b79a" fill-opacity=".55" stroke="{INK}" stroke-width="4"/>'
    # head end with rostrum
    th0 = math.radians(-140 - 24); hx, hy = 400 + 150 * math.cos(th0), 300 + 150 * math.sin(th0)
    segs += f'<ellipse cx="{hx:.0f}" cy="{hy:.0f}" rx="34" ry="46" transform="rotate({math.degrees(th0)+90:.0f} {hx:.0f} {hy:.0f})" fill="#f6b79a" fill-opacity=".55" stroke="{INK}" stroke-width="4"/>'
    b += segs + T(400, 565, 'chitin', 't')
    b += thin(400, 520, 400, 520, INK) if False else ''
    put(uid, 'term.16', b)
prawn()

def fire_tetra():
    uid = 'sci.changes.chemical-reactions.L5'
    A, BL, BR, C = (250, 90), (90, 380), (410, 380), (250, 290)
    b = poly([A, BL, C], '#f6a04a') + poly([A, BR, C], '#8ccbf0') + poly([BL, BR, C], '#e8593b')
    b += T(180, 280, 'fuel', 's') + T(325, 280, 'oxygen', 's') + T(250, 360, 'heat', 's')
    b += f'<polygon points="640,110 560,250 720,250" fill="#c9a6e8" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8" opacity=".75"/>'
    b += T(640, 290, 'chain reaction', 's')
    for x, y, r in ((520, 470, 30), (565, 450, 24), (480, 440, 20), (555, 495, 20), (600, 480, 16)): b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<line class="o" x1="560" y1="420" x2="620" y2="320" marker-end="url(#a)"/>'
    b += T(540, 545, 'powder', 's')
    put(uid, 'expl.6', b)
fire_tetra()

def kidney_flow():
    uid = 'sci.body.kidneys-and-waste.L5'
    b = path('M110,170 Q150,120 260,140 Q330,160 340,220 Q300,260 230,250 Q150,240 110,230Z', '#a9563a')
    b += T(225, 205, 'liver', 's') if False else ''
    for cx in (480, 620):
        b += path(f'M{cx},120 Q{cx+60},120 {cx+55},190 Q{cx+50},250 {cx},250 Q{cx+25},215 {cx+20},185 Q{cx+25},150 {cx},120Z', '#c4545e') if False else ''
    def kid(cx, cy, s=1, flip=1):
        return g(path('M0,-70 Q60,-70 55,0 Q50,70 0,70 Q-20,60 -10,30 Q-15,0 -10,-30 Q-20,-60 0,-70Z', '#c4545e'), cx, cy, s) if flip > 0 else g('<g transform="scale(-1 1)">' + path('M0,-70 Q60,-70 55,0 Q50,70 0,70 Q-20,60 -10,30 Q-15,0 -10,-30 Q-20,-60 0,-70Z', '#c4545e') + '</g>', cx, cy, s)
    b += kid(470, 190, .9, 1) + kid(590, 190, .9, -1)
    b += path('M530,330 Q570,330 570,370 Q570,410 530,410 Q490,410 490,370 Q490,330 530,330Z', '#f4c06b')
    b += line([(500, 250), (520, 335)], 6) + line([(560, 250), (540, 335)], 6)
    b += arrow(345, 195, 380, 195) if False else ''
    b += f'<line class="o" x1="345" y1="195" x2="395" y2="195" marker-end="url(#a)"/>'
    b += f'<line class="o" x1="530" y1="412" x2="530" y2="480" marker-end="url(#a)"/>'
    b += f'<line class="o" x1="30" y1="195" x2="100" y2="195" marker-end="url(#a)"/>'
    b += T(70, 165, 'ammonia', 's') + T(225, 205, 'liver', 's') + T(370, 170, 'urea', 's') + T(620, 440, 'urine', 't') + T(530, 375, 'bladder', 's') + T(530, 100, 'two kidneys', 's')
    put(uid, 'term.9', b)
kidney_flow()

# ---------- atom slots ----------
CR, DET, AB, BO, CC, IND, ES, COMP, CNT, EL = ('sci.changes.chemical-reactions.L5', 'sci.chemistry-detectives.finding-out-whats-inside.L5',
    'sci.chemistry.acids-and-bases.L5', 'sci.chemistry.bonds.L5', 'sci.chemistry.carbon-chemistry.L5', 'sci.chemistry.chemistry-in-industry.L5',
    'sci.chemistry.chemistry-of-earth-and-space.L5', 'sci.chemistry.computers-and-chemistry.L5', 'sci.chemistry.counting-atoms.L5', 'sci.chemistry.electrochemistry.L5')

def na_loses(uid, key, labels=('Na', 'Na plus')):
    left = atom([2, 8, 1], 11, outer=RED)
    right = atom([2, 8], 11, ion=charge('+', 100, -100), ringr=[62, 112])
    b = g(left, 200, 290, .78) + g(right, 600, 290, .78) + arrow(345, 290, 455, 290)
    b += f'<line x1="222" y1="165" x2="300" y2="120" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6" marker-end="url(#a)" opacity=".7"/>'
    b += lab(200, 520, labels[0], 't') + lab(600, 520, labels[1], 't')
    put(uid, key, b)

def na_single_ion(uid, key, label, sub=None):
    right = atom([2, 8], 11, ion=charge('+', 100, -100), ringr=[62, 112])
    b = g(right, 400, 300, 1.25)
    b += f'<line x1="510" y1="210" x2="610" y2="150" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6" marker-end="url(#a)" opacity=".7"/>' + circ(625, 140, 9, RED)
    put(uid, key, b + lab(400, 520, label, 't') + (lab(400, 555, sub) if sub else ''))

def h_atom(uid, key, label, sub=None):
    put(uid, key, g(atom([1], 1, ringr=[90], nr=36), 400, 290, 1.3) + lab(400, 520, label, 't') + (lab(400, 555, sub) if sub else ''))

# chemical reactions
oxygen(CR, 'term.46')
put(CR, 'term.47', g(atom([2, 4], 6, inner=GREY, outer=ORG), 200, 280, .78) + g(atom([2, 6], 8, inner=GREY, outer=ORG), 600, 280, .78) + lab(200, 500, 'carbon', 't') + lab(600, 500, 'oxygen', 't') + lab(400, 285, 'outer electrons', 's') + arrow(300, 330, 300, 330) if False else
    g(atom([2, 4], 6, inner=GREY, outer=ORG, hl=True), 200, 280, .78) + g(atom([2, 6], 8, inner=GREY, outer=ORG, hl=True), 600, 280, .78) + lab(200, 500, 'carbon', 't') + lab(600, 500, 'oxygen', 't') + lab(400, 285, 'outer electrons', 's'))
h2_overlap(CR, 'term.48', 'shared pair, H2')
single(CR, 'term.49', [2, 4], 6, '6 protons, 6 electrons')
put(CR, 'term.50', out.pop(f'{CR}__term.50', '')) if False else None
h2o_reaction(CR, 'term.50')
# detectives
oxygen(DET, 'term.45')
sodium_chlorine(DET, 'term.46')
hydroxyl(DET, 'term.47', 'hydroxyl')
# acids and bases
single(AB, 'term.45', [2, 8, 7], 17, 'first shell 2, second 8, third 7', None)
cl_atom = atom([2, 8, 7], 17); cl_ion = atom([2, 8, 8], 17, ion=charge('1&#8722;', 130, -130))
put(AB, 'term.46', g(cl_atom, 200, 285, .72) + g(cl_ion, 600, 285, .72) + lab(200, 520, 'atom', 't') + lab(600, 520, 'ion', 't'))
single(AB, 'term.47', [2, 8, 7], 17, 'outer shell, room for 1', None, hl=True, ghost=True)
# bonds
oxygen(BO, 'term.41')
carbon_outer(BO, 'term.42')
na_loses(BO, 'term.43')
# carbon chemistry
carbon(CC, 'term.41')
carbon_outer(CC, 'term.42')
methane(CC, 'term.43', 'methane, 4 shared pairs')
# industry
single(IND, 'term.43', [2, 5], 7, 'nitrogen, 2 and 5')
sodium_chlorine(IND, 'term.44')
na_single_ion(IND, 'term.45', 'Na plus')
h2_overlap(IND, 'term.46', 'shared pair')
h_atom(IND, 'term.47', 'one proton')
put(IND, 'term.48', g(atom([2, 5], 7, ringr=[150, 235], nr=50, inner='#cfd3dc', outer='#cfd3dc'), 400, 290, .9).replace('opacity=".55"', 'opacity=".25"') + lab(400, 540, 'nucleus, 7 protons', 't'))
# earth and space
h_atom(ES, 'term.50', '1 proton, 1 electron')
carbon(ES, 'term.51')
single(ES, 'term.52', [2, 8, 1], 11, 'one outer electron', outer=RED, hl=True)
na_single_ion(ES, 'term.53', 'sodium ion')
water(ES, 'term.54', 'shared pairs')
# computers
put(COMP, 'term.42', g(atom([1], 1, ringr=[80], nr=40), 200, 280, .95) + g(atom([2, 6], 8, ringr=[95, 150], nr=58), 590, 280, .95) + lab(200, 500, 'hydrogen 1', 't') + lab(590, 500, 'oxygen 8', 't'))
oxygen(COMP, 'term.43')
sodium_chlorine(COMP, 'term.44')
h2_overlap(COMP, 'term.45', 'H2, one shared pair')
li_a = atom([2, 1], 3, outer=RED); li_i = atom([2], 3, ringr=[62], ion=charge('+', 85, -85))
put(COMP, 'term.46', g(li_a, 200, 285, .8) + g(li_i, 600, 285, .8) + arrow(330, 285, 470, 285) + lab(200, 500, 'Li', 't') + lab(600, 500, 'Li plus', 't'))
water(COMP, 'term.47', 'water, 1 oxygen and 2 hydrogens', 'line')
# counting
oxygen(CNT, 'term.36')
carbon_outer(CNT, 'term.37')
h2_line(CNT, 'term.38', 'one bond, H2')
na_single_ion(CNT, 'term.39', 'lost 1 electron, charge plus 1')
# electrochemistry
single(EL, 'term.52', [2, 8, 1], 11, 'three shells, 2 8 1')
single(EL, 'term.53', [2, 8, 1], 11, 'gives its electron away', outer=RED)
water(EL, 'term.54', 'shared pairs')
hydroxyl(EL, 'term.55', 'hydroxide', ion=True)

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')

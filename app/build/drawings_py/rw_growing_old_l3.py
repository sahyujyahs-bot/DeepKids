"""Drawings for sci.body.growing-old.L3: python3 rw_growing_old_l3.py <out folder>"""
import contextlib, io, math, os, random, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
sys.argv = [sys.argv[0], OUT + '/.x']; os.makedirs(OUT + '/.x', exist_ok=True)
with contextlib.redirect_stdout(io.StringIO()):
    from insects_l3 import INK, wrap, circ, dot, line, poly, el, arrow, curve, g
    from l45_h4 import rect, path, dashed, thin, wl
    from l5_two_strands import big, TEAL
import insects_l3
arrow = insects_l3.arrow
RED, YEL, PINK, BLUE, GRN, ORG, PUR, CRM = '#d8432f', '#ffd24a', '#f29bb8', '#5b8fd6', '#6fae4f', '#f39a3a', '#9a74c9', '#fffdf6'
SK1, SK2, HAIR, WHT, SKY, SOIL = '#c98a5a', '#a86f45', '#2c2640', '#eef0f2', '#cfe6f5', '#a9794a'
def put(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(''.join(b)))
def t(x, y, s, size=27, col=INK, a='middle'): return ''.join(big(x, y + i * (size + 5), z, size, col, a) for i, z in enumerate(s.split('|')))
def ra(x1, y1, x2, y2, col=RED, w=6):
    a = math.atan2(y2 - y1, x2 - x1); p = [(x2, y2)] + [(x2 - 20 * math.cos(a + d), y2 - 20 * math.sin(a + d)) for d in (.45, -.45)]
    return thin(x1, y1, x2 - 14 * math.cos(a), y2 - 14 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def limb(x1, y1, x2, y2, w, f): return thin(x1, y1, x2, y2, INK, w + 7) + thin(x1, y1, x2, y2, f, w)
def face(x, y, r, hair=HAIR, skin=SK1, old=False, bun=False, shut=False, plait=False):
    b = (circ(x, y - r * 1.05, r * .35, hair) if bun else '') + (el(x + r, y + r * .1, r * .28, r * .5, hair, -15) if plait else '')
    b += circ(x, y, r, skin) + path(f'M{x-r},{y-r*.05} A{r},{r} 0 0 1 {x+r},{y-r*.05} Q{x},{y-r*.75} {x-r},{y-r*.05}Z', hair)
    for s in (-1, 1):
        ex = x + s * r * .36
        b += path(f'M{ex-r*.13},{y+r*.1} Q{ex},{y+r*.24} {ex+r*.13},{y+r*.1}', w=3) if shut else dot(ex, y + r * .12, max(2.5, r * .09))
        if old: b += thin(x + s * r * .7, y + r * .08, x + s * r * .86, y, INK, 2) + thin(x + s * r * .7, y + r * .16, x + s * r * .88, y + r * .18, INK, 2)
    return b + path(f'M{x-r*.3},{y+r*.45} Q{x},{y+r*.68} {x+r*.3},{y+r*.45}', w=3)
def person(x, base, h, col, heads=7.5, legs='#4a4f86', pose='down', dress=False, **f):
    hd = h / heads; r = hd * .55; sk = f.get('skin', SK1); top = base - h; sh = top + hd * 1.15; hip = base - h * (.33 if heads < 5 else .46); wd = h * (.2 if heads < 5 else .13) ; lw = wd * .36
    b = ''
    if not dress: b += limb(x - wd * .28, hip, x - wd * .32, base - lw * .6, lw, legs) + limb(x + wd * .28, hip, x + wd * .32, base - lw * .6, lw, legs)
    al = h * .32; ax = wd * .62
    for s in (-1, 1):
        a = {'down': (s * (ax + wd * .22), al), 'out': (s * (ax + al * .8), al * .15), 'up': (s * (ax + wd * .2), -al), 'fwd': (ax + al * .8, al * .3)}[pose]
        b += limb(x + s * ax, sh + lw, x + a[0], sh + lw + a[1], lw * .7, sk)
    b += path(f'M{x-wd*.55},{sh} Q{x},{sh-wd*.12} {x+wd*.55},{sh} L{x+wd*(.75 if dress else .55)},{base-6 if dress else hip+lw*.5} L{x-wd*(.75 if dress else .55)},{base-6 if dress else hip+lw*.5}Z', col)
    return b + face(x, top + r, r, **f)
def crawl(x, base, s=1):
    return g(limb(-50, -30, -60, -6, 16, SK1) + limb(-20, -30, -25, -6, 16, SK1) + limb(40, -40, 45, -6, 14, SK1) + el(-5, -50, 62, 30, YEL) + face(72, -72, 36), x, base, s)
def hand(x, y, s=1, skin=SK1, old=False):  # the back of a hand, fingers up; x,y is the wrist
    b = rect(-34, -60, 68, 70, skin, 4) + ''.join(rect(-60 + i * 31, -[250, 285, 275, 235][i], 29, 150, skin, 14) for i in range(4))
    b += g(rect(-14, -110, 30, 110, skin, 14) + rect(-7, -104, 16, 18, '#f6dccb', 6), 64, -62, 1, 38)
    b += rect(-62, -165, 126, 125, skin, 30).replace('class="o"', f'class="o" style="stroke:{INK}"') + f'<rect x="-57" y="-170" width="116" height="40" fill="{skin}"/>'
    b += ''.join(rect(-54 + i * 31, -[244, 279, 269, 229][i], 17, 20, '#f6dccb', 7) for i in range(4))
    for i in range(4):
        fx, top = -45 + i * 31, [250, 285, 275, 235][i]
        ys = (-165, -165 - (top - 165) * .5)
        for yy in ys:
            for k in ((-7, 0, 7) if old else (0,)): b += path(f'M{fx-10},{yy+k} q10,-5 20,0', w=2.2)
    if old: b += ''.join(path(d, w=6, col='#7d8fa5') for d in ('M-30,-140 Q-20,-100 -28,-50', 'M5,-145 Q-8,-110 4,-50', 'M36,-138 Q24,-100 30,-60')) + ''.join(path(d, w=2) for d in ('M-52,-110 q16,8 24,2', 'M-50,-92 q16,8 24,2', 'M12,-90 q10,6 18,0', 'M14,-76 q10,6 18,0', 'M-20,-30 q20,8 44,0', 'M-20,-18 q20,8 44,0')) + ''.join(dot(a, c, 3.5, '#6b4327') for a, c in ((-12, -122), (20, -118), (48, -96), (-44, -70)))
    return g(b, x, y, s)
def table(y): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="#d9a866"/>'
def bars3(x0, y0, items, unit, w=110, gap=80, fmt='{}'):
    b = ''
    for i, (lab, v, c) in enumerate(items):
        x = x0 + i * (w + gap); h = v * unit
        b += rect(x, y0 - h, w, h, c, 4) + t(x + w / 2, y0 - h - 14, fmt.format(v), 32) + t(x + w / 2, y0 + 36, lab, 25)
    return b + thin(x0 - 30, y0, x0 + len(items) * (w + gap) - gap + 30, y0, INK, 4)
STG = [('baby', '0 to 2'), ('child', '3 to 12'), ('teenager', '13 to 19'), ('adult', '20 to 59'), ('older adult', '60 and over')]
def five(base): return crawl(85, base, .85) + person(235, base, 190, ORG, 5.8, plait=True) + person(390, base, 275, TEAL, 7) + person(545, base, 310, BLUE, 7.5, skin=SK2) + person(705, base, 300, '#d3558a', 7.3, dress=True, hair=WHT, old=True, bun=True, skin=SK2)
# people, hands
put('expl.0', five(440), thin(10, 440, 790, 440), ''.join(t([85, 235, 390, 545, 705][i], 485, a, 27) + t([85, 235, 390, 545, 705][i], 522, b, 24, '#6a4b2a') for i, (a, b) in enumerate(STG)), t(400, 575, 'usual ages, in years', 24))
put('summary', five(460), f'<rect class="o" x="-10" y="460" width="820" height="160" fill="#bcd99a"/>')
put('hook', table(470), hand(230, 500, 1.15), hand(560, 520, 1.45, SK2, True), t(230, 570, 'your hand'), t(560, 570, "an elder's hand"))
put('setup.a1.0', table(470), hand(110, 490, .85), hand(345, 500, 1.2), hand(620, 500, 1.2, SK2, True), t(110, 560, 'child'), t(345, 560, 'grown-up'), t(620, 560, 'elder'))
put('expl.7', hand(400, 620, 2, SK2, True))
put('term.5', person(400, 560, 480, '#d3558a', 6.5, dress=True, hair=WHT, old=True, bun=True, skin=SK2), thin(150, 560, 650, 560))
# baby and child
put('expl.1', t(400, 50, 'the first year of life'), rect(60, 90, 90, 480, CRM), ''.join(thin(60, 570 - c * 5.6, 90 if c % 25 else 110, 570 - c * 5.6) for c in range(0, 86, 5)), t(180, 280, '50', 25), t(180, 140, '75', 25),
    rect(230, 290, 110, 280, PINK), rect(500, 150, 110, 420, TEAL), t(285, 275, '50 cm', 32), t(555, 135, '75 cm', 32), t(285, 440, 'at|birth', 27), t(555, 380, 'at one|year', 27, '#fff'), dashed([(150, 290), (230, 290)]), dashed([(150, 150), (500, 150)]), thin(40, 572, 780, 572))
def pf(x, heads, **k):
    b = person(x, 540, 460, k.pop('c'), heads, **k); u = 460 / heads
    return b + ''.join(dashed([(x - 130, 80 + i * u), (x + 130, 80 + i * u)], RED, 3) for i in range(heads + 1)) + ''.join(t(x + 155, 80 + (i + .5) * u + 9, str(i + 1), 26, RED) for i in range(heads))
put('expl.1.0', pf(200, 4, c=YEL), pf(570, 8, c=BLUE), t(200, 580, 'baby: 4 heads'), t(570, 580, 'grown-up: 8 heads'))
put('expl.1.1', el(330, 310, 185, 235, '#f3e6c8'), path('M150,270 Q330,230 510,270', w=8, col='#d98f86'), thin(330, 76, 330, 250, '#d98f86', 9), thin(330, 250, 330, 540, '#d98f86', 9), poly([(330, 175), (385, 248), (330, 320), (275, 248)], '#e9a79d'),
    t(245, 175, 'bone', 26), t(415, 165, 'bone', 26), t(225, 420, 'bone', 26), t(435, 420, 'bone', 26), line([(385, 248), (560, 200)]), t(570, 190, 'soft spot:|a gap covered|by skin', 27, a='start'), line([(335, 480), (560, 430)]), t(570, 430, 'narrow gaps|between|the bones', 27, a='start'), t(330, 40, 'front', 26), t(330, 585, 'back', 26))
H = [(6, 116), (7, 122), (8, 127), (9, 132), (10, 137), (11, 142), (12, 148), (13, 156), (14, 164)]
put('expl.2', rect(120, 20, 130, 560, '#e9c58d', 2), ''.join(thin(190, 560 - (c - 110) * 9.3, 250, 560 - (c - 110) * 9.3, INK, 4) + t(275, 569 - (c - 110) * 9.3, f'{a} years', 25, a='start') for a, c in H), rect(480, 560 - 32 * 9.3, 14, 300, TEAL, 4), rect(480, 50, 14, 210, RED, 4), t(515, 400, 'childhood: 5 or 6 cm|each year', 26, a='start'), t(515, 130, 'growth spurt:|8 cm or more|each year', 26, a='start'), thin(40, 582, 780, 582))
put('expl.2.0', bars3(130, 480, [('first year|of life', 25, PINK), ('a year in|childhood', 6, TEAL), ('a year in the|growth spurt', 9, ORG)], 15, 120, 100, '{} cm'))
def bone(x, L, plate):
    y = 300 - L / 2; c = '#f6efdc'
    b = rect(x - 28, y + 40, 56, L - 80, c, 10) + el(x - 24, y + 22, 40, 34, c) + el(x + 24, y + 22, 40, 34, c) + el(x - 24, y + L - 22, 40, 34, c) + el(x + 24, y + L - 22, 40, 34, c)
    b += f'<rect x="{x-45}" y="{y+22}" width="90" height="26" fill="{c}"/><rect x="{x-45}" y="{y+L-48}" width="90" height="26" fill="{c}"/>' + f'<rect x="{x-26}" y="{y+40}" width="52" height="{L-80}" fill="{c}"/>'
    return b + (rect(x - 42, y + 56, 84, 18, '#6fc1d8', 6) + rect(x - 42, y + L - 74, 84, 18, '#6fc1d8', 6) if plate else '')
put('expl.2.1', bone(170, 300, 1), bone(600, 440, 0), line([(214, 215), (290, 250)]), line([(214, 385), (290, 340)]), t(300, 275, 'growth plates:|soft layers where|new bone is made', 26, a='start'), t(170, 560, "child's leg bone"), t(600, 575, "adult's leg bone"))
pts = [(0, 5), (5, 20), (10, 42), (15, 68), (20, 90), (27, 97), (35, 95), (45, 86), (55, 75), (65, 62), (75, 50), (85, 38)]; p2 = pts[:7] + [(45, 92), (55, 86), (65, 78), (75, 68), (85, 56)]
def sm(ps, fx, fy): 
    q = [(fx(a), fy(b)) for a, b in ps]; d = f'M{q[0][0]:.0f},{q[0][1]:.0f} '
    for i in range(len(q) - 1):
        p0, p1, p3, p4 = q[max(i - 1, 0)], q[i], q[i + 1], q[min(i + 2, len(q) - 1)]
        d += f'C{p1[0]+(p3[0]-p0[0])/6:.0f},{p1[1]+(p3[1]-p0[1])/6:.0f} {p3[0]-(p4[0]-p1[0])/6:.0f},{p3[1]-(p4[1]-p1[1])/6:.0f} {p3[0]:.0f},{p3[1]:.0f} '
    return d
def axes(x0, x1, y0, ticks, fx, lab, top=60): return ra(x0, y0, x0, top, INK, 4) + ra(x0, y0, x1, y0, INK, 4) + ''.join(thin(fx(k), y0, fx(k), y0 + 10) + t(fx(k), y0 + 40, str(k), 25) for k in ticks) + t((x0 + x1) / 2, y0 + 82, lab, 26)
fx, fy = (lambda a: 90 + a * 7.6), (lambda v: 480 - v * 3.7)
put('expl.3', axes(90, 780, 480, range(0, 90, 20), fx, 'age in years'), path(sm(pts, fx, fy), w=8, col=ORG), path(sm(p2, fx, fy), w=8, col=GRN), t(110, 50, 'muscle strength', 27, a='start'), t(640, 130, 'people who|exercise', 26, '#3f7d2a'), t(520, 380, 'people who|move little', 26, '#b5601a'))
# cells
def cell(x, y, r=60, f='#f7c6b4', n='#a65a78', sx=1): return el(x, y, r * sx, r, f) + circ(x, y, r * .32, n)
def knee(x, w, lab):
    b = rect(x - 105, 140, 210, 260, SK1, 60)
    if w > 8: b += el(x, 260, w, w * .6, '#c2403a')
    if not w: b += f'<ellipse cx="{x}" cy="260" rx="45" ry="27" fill="#d9a077"/>'
    elif w < 45: b += f'<ellipse cx="{x}" cy="260" rx="45" ry="27" fill="none" stroke="#e7a583" stroke-width="{max(4, 45-w)*.5}"/>'
    return b + t(x, 460, lab, 27)
put('expl.4', knee(140, 48, 'first day'), knee(400, 26, 'after about|4 days'), knee(660, 0, 'after about|2 weeks'), ra(255, 260, 288, 260), ra(515, 260, 548, 260), t(400, 90, 'new skin fills a scrape from the edges', 28))
put('expl.4.0', cell(130, 270, 85), ra(232, 270, 285, 270), el(400, 270, 95, 75, '#f7c6b4'), path('M400,200 q-14,70 0,140', w=3), circ(360, 270, 24, '#a65a78'), circ(440, 270, 24, '#a65a78'), ra(512, 270, 560, 270), cell(660, 190, 68), cell(660, 350, 68), t(130, 430, 'one cell'), t(400, 430, 'it starts|to split'.replace('it starts', 'starting')), t(660, 470, 'two cells'))
put('expl.4.1', person(210, 570, 520, '#bfe0ea', 5.8, '#bfe0ea'), ''.join(line([(x, y), (400, Y - 9)], 3) + dot(x, y, 7, RED) + t(412, Y, a, 27, a='start') + t(412, Y + 32, b, 25, '#8a3a2a', 'start') for x, y, Y, a, b in ((200, 60, 60, 'brain, middle of the eye lens', 'all your life (most brain cells)'), (268, 250, 170, 'outer skin', 'about a month'), (215, 265, 280, 'red blood cells', 'about 4 months'), (205, 330, 390, 'lining of the gut', 'a few days'), (232, 450, 500, 'bones', 'built again in about 10 years'))))
put('expl.5', cell(260, 310, 150), t(260, 130, '?', 70, RED), rect(480, 170, 240, 260, CRM, 10), rect(480, 170, 240, 60, RED, 10), t(600, 212, 'year', 30, '#fff'), t(600, 350, '19?? ', 60), t(260, 520, 'When was this cell made?', 29))
cx5, cy5 = (lambda y: 100 + (y - 1945) * 9.6), (lambda v: 470 - (v - 90) * 3.3)
put('expl.5.0', axes(100, 780, 470, (1950, 1970, 1990, 2010), cx5, 'year'), path(sm([(1945, 97), (1954, 98), (1958, 115), (1962, 150), (1964, 190), (1967, 168), (1972, 148), (1980, 127), (1990, 115), (2000, 109), (2012, 104)], cx5, cy5), w=8, col=PUR), t(120, 50, 'carbon-14 in the air', 27, a='start'), dashed([(cx5(1964), cy5(188)), (cx5(1964), 470)], RED), dot(cx5(1964), cy5(189), 11, RED), t(310, 130, '1964: the most', 26, RED, 'start'), dashed([(cx5(1990), cy5(115)), (cx5(1990), 470)], RED), dot(cx5(1990), cy5(115), 11, RED), t(545, 350, '1990: much less', 26, RED, 'start'))
# eye
def lens(x, y, w, h, n=0, f='#a9d8ec'):
    b = ''
    for i in range(n + 1):
        k = 1 - i / (n + 1); b += path(f'M{x},{y-h*k} Q{x+w*2*k},{y} {x},{y+h*k} Q{x-w*2*k},{y} {x},{y-h*k}Z', f if i == 0 else 'none', 3 if i == 0 else 2)
    return b
def eye(x, y, r, lw, n=0, f='#a9d8ec'):  # looks to the left
    return circ(x, y, r, '#fff') + path(f'M{x-r*.8},{y-r*.6} Q{x-r*1.35},{y} {x-r*.8},{y+r*.6}', '#dff0f8') + limb(x - r * .74, y - r * .6, x - r * .72, y - r * .24, 7, '#8a5a34') + limb(x - r * .74, y + r * .6, x - r * .72, y + r * .24, 7, '#8a5a34') + lens(x - r * .55, y, lw, r * .42, n, f) + path(f'M{x+r*.5},{y-r*.84} A{r*.98},{r*.98} 0 0 1 {x+r*.5},{y+r*.84}', w=9, col='#e08a6a')
EYE = eye(390, 300, 190, 30)
def lab(x, y, x2, y2, s, a='start'): return line([(x, y), (x2, y2)], 3) + dot(x, y, 6) + t(x2 + (10 if a == 'start' else -10 if a == 'end' else 0), y2 + 8, s, 26, a=a)
put('expl.6', EYE, lab(286, 260, 200, 90, 'lens', 'end'), lab(250, 300, 120, 430, 'pupil, the black|dot, is a hole', 'middle').replace('y="438"', 'y="466"').replace('y="469"', 'y="497"'), lab(580, 300, 612, 180, 'back of the|eye: the|picture is|made here'), lab(253, 200, 130, 190, 'coloured|part', 'end'), ra(40, 300, 170, 300, '#e0a020'), t(95, 280, 'light', 26), t(430, 570, 'an eye from the side, cut open'))
put('term.10', EYE, lab(286, 260, 200, 90, 'lens', 'end'), ra(40, 300, 170, 300, '#e0a020'), t(95, 280, 'light', 26), t(430, 570, 'an eye from the side, cut open'))
TREE = lambda x, y: rect(x - 12, y, 24, 90, '#8a5a34', 3) + circ(x, y - 20, 55, GRN)
BOOK = lambda x, y: rect(x - 14, y - 60, 28, 120, CRM, 4) + ''.join(thin(x - 7, y - 40 + k * 16, x + 7, y - 40 + k * 16, INK, 3) for k in range(6))
put('expl.6.0', TREE(90, 130), t(90, 265, 'far away', 25), eye(560, 155, 118, 15), t(694, 145, 'thin|lens', 27, a='start'), line([(690, 155), (498, 155)], 3), thin(20, 300, 780, 300, '#c9b58a', 3), BOOK(330, 440), t(330, 540, 'near', 25), eye(560, 445, 118, 36), t(694, 425, 'fat,|round|lens', 27, a='start'), line([(690, 445), (510, 445)], 3))
put('expl.6.1', lens(210, 290, 52, 150, 3), lens(560, 290, 84, 168, 11, '#d6d9a8'), t(210, 520, "a child's lens:|soft, fewer layers"), t(560, 520, "an older person's lens:|thicker, stiff, many layers"), t(390, 60, 'oldest cells in the middle', 26), line([(385, 72), (216, 282)], 3), line([(395, 72), (554, 282)], 3))
def rays(y, x0, lx, rx, foc, gl=None):  # from a point on the book through the (glasses and) lens
    b = ''
    for s in (-1, 1):
        P = [(x0, y)] + ([(gl, y + s * 30)] if gl else []) + [(lx, y + s * 34), (foc, y)] 
        if foc > rx: # not yet together when the light lands
            k = (rx - lx) / (foc - lx); P[-1] = (rx, y + s * 34 * (1 - k))
        b += line([(round(a), round(c)) for a, c in P], 4, f'stroke="{RED}"')
    return b
put('expl.6.2', BOOK(150, 150), eye(540, 150, 118, 15, 1, '#d6d9a8'), rays(150, 164, 475, 656, 760), t(330, 40, 'without glasses', 27), t(735, 140, 'blurry', 28, RED), thin(20, 300, 780, 300, '#c9b58a', 3), BOOK(150, 450), eye(540, 450, 118, 15, 1, '#d6d9a8'), path('M335,385 Q365,450 335,515 Q305,450 335,385Z', '#e4f2fb'), rays(450, 164, 475, 656, 656, 335), t(230, 350, 'with reading glasses', 27), t(735, 440, 'sharp', 28, '#3f7d2a'), t(335, 560, 'glass', 25), t(150, 560, 'book', 25), t(150, 260, 'book', 25))
# skin
random.seed(4)
def skinb(x, w, old=False):
    top = 150; wav = f'M{x},{top} ' + (''.join(f'q{w/8:.0f},{-34} {w/4:.0f},0 ' if 0 else f'l{w/8-7:.0f},0 l7,26 l7,-26 l{w/8-7:.0f},0 ' for _ in range(4)) if old else f'l{w},0 ')
    b = f'<rect class="o" x="{x}" y="215" width="{w}" height="225" fill="#eda08e"/>' + path(wav + f'L{x+w},225 L{x},225Z', '#f4cfae')
    n = 4 if old else 7
    for i in range(n):
        y = 255 + i * (170 / (n - .5)); b += path(f'M{x+10},{y:.0f} q{w/4-5:.0f},-16 {w/2-10:.0f},0 t{w/2-10:.0f},0', w=10, col='#fbeee0')
    m = 9
    for i in range(m):
        X = x + 22 + i * (w - 44) / (m - 1)
        if old and i % 2: b += path(f'M{X:.0f},240 q12,16 0,32', w=5, col='#2f8f9c') + path(f'M{X+6:.0f},380 q-12,16 0,32', w=5, col='#2f8f9c')
        elif not old: b += path(f'M{X:.0f},238 ' + 'q12,12 0,24 q-12,12 0,24 ' * 4, w=5, col='#2f8f9c')
        else: b += path(f'M{X:.0f},238 ' + 'q9,24 0,48 q-9,24 0,48 ' * 2, w=5, col='#2f8f9c') if i % 4 == 0 else ''
    return b
S = skinb(60, 420)
TH = lambda y: thin(70, y, 130, y, INK, 14) + thin(70, y, 130, y, '#fbeee0', 10) + t(145, y + 9, 'collagen: thick and strong', 25, a='start') + thin(470, y, 530, y, '#2f8f9c', 6) + t(545, y + 9, 'elastin: stretchy', 25, a='start')
put('expl.7.0', S, lab(460, 185, 530, 130, 'top layer: new|about every month'), lab(470, 330, 530, 300, 'deeper layer,|with the threads'), TH(500))
put('term.8', S, lab(460, 185, 530, 130, 'top layer'), lab(470, 330, 530, 300, 'deeper layer'), TH(500))
put('expl.7.1', skinb(40, 330), skinb(430, 330, True), t(205, 100, 'young skin', 29), t(595, 100, 'older skin', 29), TH(500))
def root(x, white):
    b = path(f'M{x-50},190 L{x-34},400 Q{x},470 {x+34},400 L{x+50},190Z', '#f9dccb') + limb(x, 390, x, 40, 20, '#f4f4f2' if white else '#2b2530') + el(x, 405, 32, 26, '#f4f4f2' if white else '#2b2530')
    return b + ('' if white else ''.join(circ(x + 44 * math.cos(a), 408 + 36 * math.sin(a), 9, ORG) for a in (-.2, .5, 1.2, 1.9, 2.6, 3.3)))
put('expl.8', f'<rect class="o" x="30" y="190" width="740" height="330" fill="#eda08e"/><rect class="o" x="30" y="190" width="740" height="32" fill="#f4cfae"/>', root(190, 0), root(560, 1), line([(236, 420), (300, 420)], 3), t(308, 412, 'cells that|give colour', 26, a='start'), line([(595, 410), (632, 410)], 3), t(640, 402, 'no colour|cells', 26, a='start'), t(215, 90, 'black hair', 27, a='start'), t(585, 90, 'white hair', 27, a='start'), t(90, 170, 'skin', 26), t(400, 565, 'two hairs, cut open at the root and drawn very big', 26))
# ear
put('expl.9', path('M150,60 C260,40 300,140 270,240 C255,300 210,310 205,380 C200,440 120,440 110,370 L110,300 C50,260 40,90 150,60Z', SK1), path('M140,110 C210,100 235,160 215,220 C200,260 170,260 170,300', w=6, col='#8a5a34'), path('M215,250 C300,255 380,240 440,250 L440,285 C380,275 300,290 205,290Z', '#e9b08e'), thin(440, 235, 440, 300, INK, 7), path('M470,262 L560,262', w=10, col='#f6efdc'), path('M590,270 m0,0 a25,25 0 1 1 30,30 a45,45 0 1 1 -75,-45 a62,62 0 1 1 90,85', w=22, col=INK), path('M590,270 m0,0 a25,25 0 1 1 30,30 a45,45 0 1 1 -75,-45 a62,62 0 1 1 90,85', w=14, col='#c9b0e6'), lab(600, 205, 640, 110, 'the tube with|the hair cells', 'middle').replace('y="118"', 'y="62"').replace('y="149"', 'y="93"'), lab(440, 300, 440, 380, 'eardrum', 'middle').replace('y="388"', 'y="412"'), t(170, 490, 'outer ear'), t(400, 560, 'not to scale: the tube is as big as a pea', 26))
put('expl.9.0', rect(60, 200, 680, 150, '#ddcdf0', 60), ''.join((dashed([(x, 330), (x, 262)], '#9a8fb0') if i < 4 else rect(x - 14, 275, 28, 55, '#b5533c', 10) + ''.join(thin(x + k, 273, x + k * 1.5, 245, INK, 3) for k in (-8, 0, 8))) for i, x in enumerate(range(120, 720, 46))), ra(20, 180, 120, 230, RED), t(100, 160, 'sound comes in', 26), t(190, 410, 'high sounds here:|cells worn out', 27, RED), t(600, 410, 'low sounds here:|cells still there', 27), t(400, 540, 'a hair cell has tiny hairs on top', 26))
# bone, words, damage
def spong(x, r, hole, lab):
    b = f'<clipPath id="c{x}"><circle cx="{x}" cy="270" r="{r}"/></clipPath><circle cx="{x}" cy="270" r="{r}" fill="#f1dfb5"/><g clip-path="url(#c{x})">'
    for i in range(-5, 6):
        for j in range(-5, 6): b += f'<ellipse cx="{x+i*58+(j%2)*29}" cy="{270+j*50}" rx="{hole}" ry="{hole*.88}" fill="#9c4a3c"/>'
    return b + f'</g><circle class="o n" cx="{x}" cy="270" r="{r}"/>' + t(x, 490, lab, 27)
put('expl.10.0', spong(205, 165, 15, 'younger bone:|small holes, thick walls'), spong(595, 165, 25, 'older bone:|big holes, thin walls'), t(400, 60, 'the inside of two bones, drawn bigger', 27))
g1 = [(5, 30), (10, 62), (15, 90), (19, 97), (25, 92), (35, 82), (50, 64), (65, 46), (80, 30)]; g2 = [(5, 10), (10, 27), (15, 42), (20, 54), (30, 68), (40, 78), (50, 86), (60, 93), (68, 96), (75, 93), (82, 87)]
put('expl.11.0', axes(90, 780, 480, range(0, 90, 20), fx, 'age in years'), t(110, 50, 'how well people did', 27, a='start'), path(sm(g1, fx, fy), w=8, col=ORG), path(sm(g2, fx, fy), w=8, col=TEAL), t(640, 50, 'knowing|words', 27, '#0f6f6a'), t(600, 400, 'quick|puzzles', 27, '#b5601a'))
def dcell(x, n, lab):
    random.seed(n); b = cell(x, 260, 112); P = []
    while len(P) < n:
        a, q = random.random() * 6.28, 50 + random.random() * 48; p = (x + q * math.cos(a), 260 + q * math.sin(a))
        if all(math.dist(p, z) > 19 for z in P): P.append(p)
    return b + ''.join(dot(a, c, 8, RED) for a, c in P) + t(x, 430, lab, 28)
put('expl.12', el(400, 300, 350, 230, '#f7c6b4'), *[path('M130,300 C220,180 300,420 400,300 S580,180 670,300', w=w, col=c) for w, c in ((20, INK), (13, BLUE))], rect(252, 268, 26, 60, '#f7c6b4', 0).replace('class="o"', ''), t(262, 240, '', 20), lab(265, 318, 290, 390, 'damage:|a broken place', 'middle').replace('y="398"', 'y="420"').replace('y="429"', 'y="451"'), rect(520, 226, 36, 36, GRN, 6), lab(540, 262, 560, 400, 'repair going on', 'middle').replace('y="408"', 'y="430"'), t(400, 150, 'a DNA thread in a cell', 27), line([(400, 160), (400, 285)], 3), t(400, 570, 'not to scale', 25))
put('expl.12.0', dcell(135, 2, 'at 10 years'), dcell(400, 8, 'at 40 years'), dcell(665, 20, 'at 80 years'), dot(210, 524, 9, RED), t(235, 533, 'damage that was not repaired', 27, a='start'))
def thread(y, c, x0=130, x1=670, w=13): return path(f'M{x0},{y} ' + 'q45,-34 90,0 t90,0 ' * 3, w=w + 7, col=INK) + path(f'M{x0},{y} ' + 'q45,-34 90,0 t90,0 ' * 3, w=w, col=BLUE) + (rect(x0 - c + 4, y - 18, c, 36, YEL, 10) + rect(x1 - 4, y - 18, c, 36, YEL, 10) if c else '')
put('expl.13', limb(130, 170, 670, 170, 18, '#c9584a'), rect(70, 156, 70, 28, '#f4f6fa', 8), rect(660, 156, 70, 28, '#f4f6fa', 8), t(400, 130, 'a shoelace'), t(105, 225, 'plastic tip', 25), t(695, 225, 'plastic tip', 25), thread(400, 70), t(400, 345, 'a gene thread'), t(105, 460, 'cap', 26), t(695, 460, 'cap', 26), t(400, 545, 'not to scale: 46 such threads fit in one cell', 25))
put('expl.13.0', *[thread(y, c) + t(400, y + 62, s, 27) for y, c, s in ((110, 80, 'at first: long caps'), (280, 46, 'after many splits: shorter caps'), (450, 16, 'very short caps: the cell stops splitting'))], ra(400, 185, 400, 232), ra(400, 355, 400, 402))
put('expl.14', f'<rect x="0" y="0" width="800" height="600" fill="#27305a"/>', thin(430, 70, 790, 70, '#8a5a34', 14), path('M600,78 L600,110 M625,78 L625,110', w=4), el(612, 160, 34, 50, '#6b5a50'), circ(612, 222, 24, '#6b5a50'), path('M590,130 Q520,170 560,240 Q575,190 594,190Z M634,130 Q704,170 664,240 Q649,190 630,190Z', '#4b3f3a'), dot(604, 226, 4, '#fff'), dot(620, 226, 4, '#fff'), t(612, 300, 'small bat: some kinds|can live over 30 years', 26, '#fff'), el(190, 170, 60, 72, '#a5774a'), path('M140,140 Q20,90 20,200 Q80,180 140,200Z M240,140 Q360,90 360,200 Q300,180 240,200Z', '#8a5f38'), circ(168, 150, 20, '#fff'), circ(212, 150, 20, '#fff'), dot(168, 150, 9), dot(212, 150, 9), poly([(183, 168), (197, 168), (190, 186)], YEL), t(190, 290, 'owl', 26, '#fff'), f'<rect class="o" x="-10" y="520" width="820" height="100" fill="#5a7a45"/>', el(240, 490, 62, 32, '#a9a3a0'), circ(310, 485, 22, '#a9a3a0'), circ(302, 462, 11, '#d9b0b0'), dot(318, 482, 4), path('M180,495 Q120,520 90,490', w=5, col='#d9b0b0'), t(250, 420, 'mouse: about 2 years', 26, '#fff'))
ax = lambda a: 70 + a * 7.3
put('expl.14.0', ''.join(rect(ax(a), 260, 7.3 * (b - a), 70, c, 0) for a, b, c in ((0, 15, '#f3e6c8'), (15, 50, '#8cc37a'), (50, 90, '#d9dde6'))), ''.join(t(ax(k), 365, str(k), 26) for k in (0, 15, 50, 90)), t(400, 410, 'age in years', 26), t(ax(32.5), 190, 'people can have children:|genes that help now|are passed on a lot', 26, '#3f7d2a').replace('y="190"', 'y="165"').replace('y="221"', 'y="196"').replace('y="252"', 'y="227"') if 0 else t(ax(32.5), 150, 'people can have children:|genes that help now|are passed on a lot', 26, '#3f7d2a'), t(ax(70), 460, 'most children are born already:|genes that help only now|make little difference', 26), line([(ax(70), 332), (ax(70), 432)], 3), t(ax(7.5), 302, 'child', 26))
# end of life, grandmothers, longer lives
lf = lambda x, y, c, r=0: g(path('M-70,0 Q-20,-45 70,0 Q-20,45 -70,0Z', c) + thin(-60, 0, 55, 0, INK, 3), x, y, 1, r)
SP = lambda x, y: limb(x, y, x, y - 90, 8, GRN) + el(x - 32, y - 95, 34, 16, GRN, 25) + el(x + 32, y - 105, 34, 16, GRN, -25)
put('expl.15.0', *[rect(x, 330, 220, 130, SOIL, 6) for x in (30, 290, 550)], lf(140, 312, '#c98a3a', 5), *[g(lf(0, 0, '#8a5a34'), 340 + k * 60, 345 + (k % 2) * 30, .38, k * 50) for k in range(3)], *[dot(340 + k * 30, 420 - (k % 2) * 14, 5, YEL) for k in range(5)], SP(660, 332), *[dot(x, y, 5, YEL) for x, y in ((660, 400), (640, 420), (682, 418), (660, 300), (660, 262), (630, 238))], path('M660,332 L660,400 M660,360 L635,390 M660,360 L685,390', w=4, col='#f4ead2'), ra(252, 260, 288, 260), ra(512, 260, 548, 260), t(140, 510, 'a fallen leaf'), t(400, 510, 'breaks down|in the soil'), t(660, 510, 'a new plant|grows'), dot(70, 580, 7, YEL), t(88, 588, 'atoms from the leaf', 25, a='start'))
gx = lambda a: 60 + a * 7.6
def life(y, a, b, c, nm): return rect(gx(0), y, 7.6 * a, 70, '#f3e6c8', 0) + rect(gx(a), y, 7.6 * (b - a), 70, PINK, 0) + rect(gx(b), y, 7.6 * (c - b), 70, '#a9d8ec', 0) + t(gx(0), y - 16, nm, 28, a='start')
put('expl.16.0', life(90, 15, 50, 80, 'woman'), life(240, 12, 40, 80, 'female killer whale'), ''.join(thin(gx(k), 320, gx(k), 332) + t(gx(k), 362, str(k), 25) for k in range(0, 91, 20)), t(gx(40), 400, 'age in years', 26), *[rect(90, y, 34, 34, c, 4) + t(140, y + 27, s, 26, a='start') for y, c, s in ((430, '#f3e6c8', 'growing up'), (480, PINK, 'can have babies'), (530, '#a9d8ec', 'lives on, no more babies'))])
put('expl.17', bars3(190, 500, [('India, 1951', 32, ORG), ('India, now', 70, TEAL)], 5.6, 150, 130, 'about {}'), t(400, 585, 'years people can expect to live, on average', 27))
put('expl.17.0', bars3(60, 490, [('A', 1, ORG), ('B', 2, ORG), ('C', 47, TEAL), ('D', 50, TEAL), ('E', 60, TEAL)], 6.6, 80, 42), dashed([(30, 490 - 32 * 6.6), (665, 490 - 32 * 6.6)], RED, 6), t(725, 490 - 32 * 6.6 - 6, 'average|32', 26, RED), t(400, 580, 'years each of the five people lived', 27))
# flashcards
put('term.14', *[el(110 + i * 105 + (r % 2) * 40, 470 - r * 72, 50, [30, 24, 17, 10][r], ['#e57f68', '#ee9a84', '#f3b7a3', '#f8dacb'][r]) + (dot(110 + i * 105 + (r % 2) * 40, 470 - r * 72, [12, 9, 6, 0][r], '#8a3a4a') if r < 3 else '') for r in range(4) for i in range(5)], *[g(el(0, 0, 44, 9, '#f8dacb'), x, y, 1, q) for x, y, q in ((170, 160, 20), (330, 130, -15), (470, 170, 10))], ra(690, 490, 690, 270), t(700, 535, 'new cells|push up', 26), t(620, 110, 'old, flat cells|come off', 26, a='start'), line([(520, 168), (610, 120)], 3))
# roots
put('roots.0', lens(210, 290, 52, 150, 3), lens(560, 290, 84, 168, 11, '#d6d9a8'), t(210, 520, 'lens of a child'), t(560, 520, 'lens of a grandparent'), t(390, 60, 'made before birth, and never replaced', 26), line([(385, 72), (216, 282)], 3), line([(395, 72), (554, 282)], 3), t(400, 575, 'new layers are added on the outside all through life', 26))
# game 1, game 2
card = lambda x, y, s, w=190, h=120, f=CRM, z=27: rect(x - w / 2, y - h / 2, w, h, f, 10) + t(x, y + 9 - 16 * s.count('|'), s, z)
put('setup.g1.2', crawl(150, 440, 1.1), person(400, 440, 220, ORG, 5.8, plait=True), person(650, 440, 320, '#d3558a', 7, dress=True, hair=WHT, old=True, bun=True, skin=SK2), thin(20, 440, 780, 440), card(400, 530, 'ALL AGES', 300, 80, YEL, 34), t(400, 60, 'true for all of them', 29))
tally = lambda x, y, n: ''.join(thin(x + i * 26, y, x + i * 26, y - 44, INK, 5) for i in range(n))
PENC = lambda x, y, r=-30: g(rect(0, -9, 120, 18, YEL, 3) + poly([(0, -9), (0, 9), (-26, 0)], '#f6dfc0') + rect(120, -9, 18, 18, PINK, 3), x, y, 1, r)
put('setup.g1.3', rect(150, 80, 500, 400, CRM, 6), t(400, 140, 'stars', 32), t(200, 240, 'Asha', 30, a='start'), tally(350, 250, 7), t(200, 360, 'Dada', 30, a='start'), tally(350, 370, 9), PENC(590, 440), t(400, 540, 'one mark for each star', 28))
sq = lambda n: ((lambda r, c: (106 + (c if r % 2 == 0 else 9 - c) * 56, 542 - r * 56))((n - 1) // 10, (n - 1) % 10))
b = ''.join(rect(sq(n)[0] - 28, sq(n)[1] - 28, 56, 56, '#fbe7b5' if n % 2 else '#d6ebd8', 0).replace('class="o"', f'stroke="{INK}" stroke-width="2"') for n in range(1, 101))
for lo, hi in ((8, 24), (27, 45), (38, 57), (52, 71), (63, 84), (76, 92)):
    (x1, y1), (x2, y2) = sq(lo), sq(hi); L = math.dist((x1, y1), (x2, y2)); nx, ny = (y2 - y1) / L * 10, -(x2 - x1) / L * 10
    b += ''.join(thin(x1 + s * nx, y1 + s * ny, x2 + s * nx, y2 + s * ny, '#8a5a34', 6) for s in (-1, 1)) + ''.join(thin(x1 + (x2 - x1) * k + nx, y1 + (y2 - y1) * k + ny, x1 + (x2 - x1) * k - nx, y1 + (y2 - y1) * k - ny, '#8a5a34', 5) for k in (.15, .38, .62, .85))
for hi, lo in ((33, 14), (49, 30), (67, 46), (87, 68)):
    (x1, y1), (x2, y2) = sq(hi), sq(lo); d = f'M{x1},{y1} Q{(x1+x2)/2+26},{(y1+y2)/2} {x2},{y2}'; b += path(d, w=15, col=INK) + path(d, w=9, col=PINK)
b += ''.join(t(sq(n)[0], sq(n)[1] + 8, str(n), 23) for n in range(1, 101))
put('setup.g2.0', b, circ(42, 530, 16, RED), circ(42, 566, 16, TEAL), t(720, 90, 'ladder:|go up', 26), limb(690, 160, 690, 230, 3, '#8a5a34') + limb(730, 160, 730, 230, 3, '#8a5a34') + ''.join(thin(690, k, 730, k, '#8a5a34', 6) for k in (175, 195, 215)), t(720, 310, 'slide:|go down', 26), path('M690,370 Q740,400 730,450', w=15, col=INK) + path('M690,370 Q740,400 730,450', w=9, col=PINK))
# the last step of each experiment, and charts to fill in
bub = lambda y, s, c: rect(190, y, 560, 130, CRM, 30) + poly([(200, y + 55), (200, y + 90), (150, y + 80)], CRM) + f'<rect x="194" y="{y+50}" width="12" height="46" fill="{CRM}"/>' + circ(90, y + 65, 42, c) + t(470, y + 75, s, 30)
SAY = bub(50, 'what I think now', YEL) + t(90, 126, '1', 34) + bub(235, 'what I saw', PINK) + t(90, 311, '2', 34) + bub(420, 'why I think it happened', '#a9d8ec') + t(90, 496, '3', 34)
put('setup.e1.4', SAY); put('setup.e2.3', SAY); put('setup.e3.3', SAY)
P3 = lambda y, h=300: person(140, y, h * .62, ORG, 5.8, plait=True) + person(400, y, h, BLUE, 7.5, skin=SK2) + person(650, y, h * .97, '#d3558a', 7.3, dress=True, hair=WHT, old=True, bun=True, skin=SK2)
put('setup.e1.0', P3(390), thin(20, 390, 780, 390), t(140, 150, '?', 60, RED), t(400, 70, '?', 60, RED), t(650, 75, '?', 60, RED), *[rect(90 + k * 220, 440, 190, 90, CRM) + t(185 + k * 220, 495, s, 27) for k, s in enumerate(('fastest', 'middle', 'slowest'))])
ARM = limb(-30, 430, 260, 430, 110, ORG) + limb(300, 430, 430, 430, 120, SK1) + ''.join(limb(450, 385 + k * 32, 640 - abs(k - 1.3) * 22, 385 + k * 32, 22, SK1) + rect(612 - abs(k - 1.3) * 22, 376 + k * 32, 26, 17, '#f6dccb', 6) for k in range(4)) + limb(370, 500, 460, 545, 24, SK1)
put('setup.e1.1', table(300), ARM, path('M345,385 Q368,330 392,385Z', SK1), limb(350, 358, 250, 130, 34, SK2), limb(390, 358, 400, 130, 34, SK2), rect(210, -20, 240, 160, SK2, 50), t(620, 120, 'very softly,|for 3 seconds', 29))
put('setup.e1.2', table(300), ARM, path('M335,392 Q368,350 402,392Z', SK1), lab(368, 372, 330, 190, 'the little fold of skin', 'middle').replace('y="198"', 'y="172"'), rect(610, 60, 150, 220, '#3a3f58', 18), rect(625, 85, 120, 150, '#dff0f8', 6), t(685, 170, '0.0 s', 36), t(685, 222, 'start', 25))
def chart(xs, ylab, yt, x0=90): return ra(x0, 500, x0, 60, INK, 4) + ra(x0, 500, 760, 500, INK, 4) + ''.join(t(x0 + 120 + i * 200, 540, s, 26) for i, s in enumerate(xs)) + t(x0 + 15, 48, ylab, 26, a='start') + ''.join(thin(x0 - 8, 500 - k * 75, x0 + 8, 500 - k * 75) + t(x0 - 18, 509 - k * 75, s, 24, a='end') for k, s in enumerate(yt))
put('setup.e1.3', *[card(85 + k * 110, 90, s, 90, 90, z=40) for k, s in enumerate('312')], ra(370, 90, 430, 90), *[card(500 + k * 110, 90, s, 90, 90, YEL if k == 1 else CRM, z=40) for k, s in enumerate('123')], f'<circle cx="610" cy="90" r="62" fill="none" stroke="{RED}" stroke-width="6"/>', t(610, 190, 'middle value', 27, RED), ra(130, 530, 130, 225, INK, 4) + ra(130, 530, 740, 530, INK, 4) + t(250, 570, 'youngest', 26) + t(640, 570, 'oldest', 26) + t(150, 222, 'seconds', 26, a='start') + ''.join(thin(122, 530 - k * 70, 138, 530 - k * 70) + t(112, 539 - k * 70, str(k), 25, a='end') for k in range(4)))
put('setup.e2.0', person(150, 480, 260, ORG, 5.8, plait=True), person(530, 480, 400, BLUE, 7.5, skin=SK2), thin(20, 480, 780, 480), *[rect(x, y, 14, 80, CRM, 3) + ra(x - 45, y + 105, x - 85, y + 105) + ra(x - 45, y + 105, x + 2, y + 105) + t(x - 45, y + 155, '?', 44, RED) for x, y in ((300, 225), (720, 75))], t(400, 550, 'How near can each person read the card?', 28))
def side(x, y, r=52): return circ(x, y, r, SK1) + path(f'M{x-r},{y+10} A{r},{r} 0 0 1 {x+r*.75},{y-r*.66} Q{x},{y-r*.4} {x-r*.35},{y+r*.35} L{x-r*.9},{y+r*.4}Z', HAIR) + path(f'M{x+r*.95},{y-6} l16,16 l-16,5', SK1) + dot(x + r * .62, y - 4, 6) + path(f'M{x+r*.55},{y+r*.5} q14,4 20,-4', w=3)
def row(y, cxx, s, blur): return side(110, y) + rect(cxx, y - 50, 14, 100, CRM, 3) + limb(120, y + 72, cxx - 4, y + 55, 14, SK1) + rect(570, y - 55, 190, 110, CRM, 6) + ''.join(f'<text x="665" y="{y-12+k*40}" text-anchor="middle" font-family="sans-serif" font-size="30" fill="{INK}" {"filter=" + chr(34) + "url(#bl)" + chr(34) if blur else ""}>{w}</text>' for k, w in enumerate(('tiny print', 'to read'))) + t(40, y - 50, s, 32, RED)
put('setup.e2.1', '<defs><filter id="bl"><feGaussianBlur stdDeviation="5"/></filter></defs>', row(90, 480, '1', 0), row(280, 205, '2', 1), row(470, 260, '3', 0), ra(460, 50, 330, 50), t(400, 275, 'too close: blurry', 26), ra(225, 430, 285, 430, TEAL), thin(150, 500, 258, 500, RED, 7), t(420, 440, 'just sharp:|measure here', 26), line([(330, 462), (215, 495)], 3))
put('setup.e2.2', chart(('youngest', '', 'oldest'), 'centimetres', ('0', '10', '20', '30', '40', '50')), t(430, 280, 'one bar for each person', 30, '#8a7a5a'))
sit = lambda sh: person(140, 470, 220, ORG, 5.8, plait=True, shut=sh) + person(400, 470, 330, BLUE, 7.5, skin=SK2, shut=sh) + person(660, 470, 320, '#d3558a', 7.3, dress=True, hair=WHT, old=True, bun=True, skin=SK2, shut=sh)
phone = lambda x, y, s: rect(x - 60, y - 75, 120, 150, '#3a3f58', 14) + rect(x - 48, y - 60, 96, 110, '#dff0f8', 4) + s
put('setup.e3.0', person(130, 330, 190, ORG, 5.8, plait=True), person(400, 290, 250, BLUE, 7.5, skin=SK2), person(670, 330, 250, '#d3558a', 7.3, dress=True, hair=WHT, old=True, bun=True, skin=SK2), rect(310, 370, 180, 210, '#3a3f58', 18), rect(325, 392, 150, 160, '#dff0f8', 4), t(400, 430, 'volume', 26), thin(345, 480, 455, 480, '#8a8fa5', 8), dot(365, 480, 13, RED), t(365, 525, 'low', 26), *[dashed([(a, c), (d, e)], RED) for a, c, d, e in ((165, 340, 300, 440), (400, 300, 400, 362), (635, 345, 500, 440))], t(140, 480, 'the same distance|for everyone', 26, RED))
put('setup.e3.1', person(140, 400, 210, ORG, 5.8, plait=True, shut=True), person(400, 400, 310, BLUE, 7.5, skin=SK2, shut=True), person(660, 400, 300, '#d3558a', 7.3, dress=True, hair=WHT, old=True, bun=True, skin=SK2, shut=True), thin(20, 400, 780, 400), *[card(115 + k * 190, 480, s, 165, 74, '#dff0f8', 30) for k, s in enumerate(('4,000', '8,000', '12,000', '15,000'))], t(400, 570, 'four beeps, in hertz: each one is higher', 27))
put('setup.e3.2', ''.join(rect(40 + (0 if c == 0 else 200 + (c - 1) * 130), 70 + r * 110, 200 if c == 0 else 130, 110, CRM if r else '#dff0f8', 0) for r in range(4) for c in range(5)), t(140, 135, 'person', 27), *[t(305 + k * 130, 135, s, 27) for k, s in enumerate(('4,000', '8,000', '12,000', '15,000'))], face(140, 235, 38, plait=True), face(140, 345, 38, skin=SK2), face(140, 455, 38, hair=WHT, old=True, bun=True, skin=SK2), t(400, 560, 'a tick for each beep that the person heard', 27))
put('flow.e3', sit(True), thin(20, 470, 780, 470), t(400, 60, 'Who hears the highest beep?', 30), rect(330, 500, 140, 70, '#3a3f58', 12), rect(342, 510, 116, 50, '#dff0f8', 4), wl([(350 + i * 4, 535 + 16 * math.sin(i * 1.1)) for i in range(26)], RED, 3))
put('term.11', side(190, 250, 105), rect(470, 130, 16, 240, CRM, 3), t(480, 110, 'card, edge on', 26), ra(360, 420, 258, 420), ra(340, 420, 475, 420), dashed([(255, 300), (255, 440)], RED), dashed([(478, 375), (478, 440)], RED), t(338, 475, 'near point: the closest|place that is still sharp', 28))
# activities
put('setup.a2.0', rect(200, 50, 400, 480, CRM, 6), t(400, 110, 'My questions', 32), *[t(245, 190 + k * 72, str(k + 1), 30) + thin(280, 192 + k * 72, 560, 192 + k * 72, '#8a8fa5', 4) for k in range(5)], PENC(620, 470))
W2 = person(660, 430, 300, '#d3558a', 7.3, dress=True, hair=WHT, old=True, bun=True, skin=SK2)
run = g(limb(0, 0, -45, 50, 20, '#4a4f86') + limb(-45, 50, -85, 30, 18, '#4a4f86') + limb(0, 0, 45, 30, 20, '#4a4f86') + limb(45, 30, 45, 88, 18, '#4a4f86') + limb(-10, -85, -50, -50, 14, SK1) + limb(-50, -50, -25, -20, 14, SK1) + rect(-26, -100, 52, 108, ORG, 16) + limb(10, -85, 50, -60, 14, SK1) + limb(50, -60, 75, -95, 14, SK1) + face(6, -138, 34), 105, 345)
bag = lambda x, y: rect(x - 24, y, 48, 54, GRN, 4) + path(f'M{x-14},{y} q14,-30 28,0', w=4)
put('setup.a3.2', run, person(280, 430, 290, TEAL, 7, pose='up'), person(470, 430, 290, BLUE, 7.5, skin=SK2), bag(434, 285), bag(506, 285), W2, thin(20, 430, 780, 430), el(700, 455, 70, 10, '#8cc8e8'), *[t(x, 500, s, 25) for x, s in ((105, 'child:|run'), (280, 'teenager:|stretch'), (470, 'adult:|carry bags'), (670, 'older adult:|careful steps'))])
put('setup.a3.3', table(300), ''.join(thin(k, 300, k * 1.6 - 240, 600, '#c29250', 3) for k in range(0, 801, 100)), path('M220,470 Q200,400 330,410 Q450,370 560,420 Q680,440 600,510 Q480,560 350,530 Q240,530 220,470Z', '#8cc8e8'), path('M320,450 q40,-16 80,0 M440,490 q40,-16 80,0', w=4, col='#fff'), t(400, 200, 'Why walk carefully here?', 32), t(400, 585, 'a wet floor', 27))
put('setup.a4.3', rect(130, 60, 540, 460, CRM, 6), t(170, 130, 'This was hard:', 30, a='start'), thin(390, 132, 620, 132, '#8a8fa5', 4), t(170, 210, 'My idea:', 30, a='start'), rect(170, 235, 460, 240, '#fff', 4), PENC(610, 455))
PART = [('brain', 300, 75, 1), ('eye lens', 300, 118, 1), ('skin', 190, 260, 0), ('blood', 300, 240, 0), ('gut', 300, 330, 0), ('bones', 262, 470, 0)]
def paper(pink):
    b = rect(90, 15, 420, 570, CRM, 4) + limb(262, 400, 255, 560, 62, '#f0dfc6') + limb(338, 400, 345, 560, 62, '#f0dfc6') + limb(205, 205, 185, 370, 50, '#f0dfc6') + limb(395, 205, 415, 370, 50, '#f0dfc6') + rect(222, 180, 156, 230, '#f0dfc6', 30) + circ(300, 95, 76, '#f0dfc6')
    for i, (s, x, y, k) in enumerate(PART): b += ''.join(rect(x - 38 + j * 26, y - 12, 24, 24, PINK if s in pink else YEL, 2) for j in range(3)) + line([(x + 42, y), (530, 60 + i * 96)], 2.5) + t(540, 69 + i * 96, s, 28, a='start')
    return b
put('flow.a5', paper(('skin', 'blood', 'gut', 'bones')), t(733, 105, 'not|swapped', 25), t(733, 400, 'swapped', 25))
put('setup.a5.0', paper(()), t(700, 585, '3 notes each', 25, '#8a5a1a'))
put('setup.a5.1', rect(40, 60, 380, 470, CRM, 6), t(230, 115, 'Swap these:', 30), *[t(70, 185 + k * 92, a, 27, a='start') + t(90, 218 + k * 92, c, 25, '#6a4b2a', 'start') for k, (a, c) in enumerate((('one week', 'gut'), ('one month', 'gut, skin'), ('four months', 'gut, skin, blood'), ('ten years', 'gut, skin, blood, bones')))], rect(500, 130, 120, 120, YEL, 3), ra(630, 180, 730, 110), t(560, 290, 'yellow note off', 26), rect(500, 340, 120, 120, PINK, 3), ra(740, 470, 640, 410), t(590, 505, 'pink note on', 26))
put('setup.a5.2', rect(160, 40, 300, 500, CRM, 4), limb(285, 360, 280, 500, 48, '#f0dfc6'), limb(340, 360, 345, 500, 48, '#f0dfc6'), limb(245, 200, 225, 330, 38, '#f0dfc6'), limb(380, 200, 400, 330, 38, '#f0dfc6'), rect(255, 180, 115, 190, '#f0dfc6', 26), circ(312, 115, 58, '#f0dfc6'), limb(560, 430, 650, 540, 20, '#8a5a34'), circ(490, 340, 100, '#dff0f8'), t(490, 355, '?', 70, RED), rect(610, 90, 70, 70, PINK, 3), t(695, 135, 'new', 27, a='start'), rect(610, 190, 70, 70, YEL, 3), t(695, 235, 'old', 27, a='start'))
ex = lambda a: 60 + a * 9.5
put('setup.a6.2', rect(50, 240, 700, 90, CRM, 4), rect(50, 240, ex(8) - 50, 90, YEL, 4), ''.join(thin(ex(k), 240, ex(k), 265 if k % 10 == 0 else 252) + (t(ex(k), 312, str(k), 25) if k % 10 == 0 and k else '') for k in range(0, 71, 2)), t(64, 312, '0', 25, a='start'), line([(ex(4), 240), (150, 150)], 3), t(160, 140, 'coloured up to your age, here 8', 27, a='start'), t(400, 420, "an elder's life, 1 centimetre for each year", 28), t(400, 470, 'write the life stages on it too', 27))
put('setup.c1.0', rect(90, 50, 620, 470, CRM, 6), *[t(130, 140 + k * 105, s, 32, a='start') + ra(260, 130 + k * 105, 320, 130 + k * 105) + thin(345, 140 + k * 105, 660, 140 + k * 105, '#8a8fa5', 4) for k, s in enumerate(('eyes', 'ears', 'knees', 'bones'))], t(480, 90, 'problem in a room', 26))
put('setup.c1.3', person(170, 520, 320, ORG, 5.8, plait=True), person(630, 520, 420, '#d3558a', 7.3, dress=True, hair=WHT, old=True, bun=True, skin=SK2), rect(270, 300, 250, 170, '#c9935a', 4), rect(286, 316, 218, 138, '#f6e6c6', 2), rect(300, 400, 90, 26, '#cfc4ea', 3), rect(300, 380, 10, 60, '#8a5a34', 2), rect(430, 380, 40, 8, '#8a5a34', 2), thin(434, 388, 434, 440, '#8a5a34', 6), thin(466, 388, 466, 440, '#8a5a34', 6), rect(300, 434, 90, 10, ORG, 3), thin(405, 360, 405, 440, GRN, 6), rect(290, 470, 210, 60, '#d9a866', 2), rect(210, 30, 330, 110, CRM, 24), t(375, 78, 'Would this help you?|What would you change?', 25), thin(20, 532, 780, 532))
lid = lambda x: circ(x, 250, 120, '#c9ced8') + circ(x, 250, 100, '#dfe3ea')
turn = lambda x: path(f'M{x+55},{250-35} A65,65 0 0 0 {x-55},{250-35}', w=6, col=RED) + ra(x - 50, 250 - 42, x - 60, 250 - 22)
put('setup.c2.1', lid(190), f'<circle cx="190" cy="250" r="118" fill="none" stroke="{INK}" stroke-width="22"/><circle cx="190" cy="250" r="118" fill="none" stroke="{ORG}" stroke-width="15"/>', turn(190), t(190, 430, 'rubber band|around the lid'), lid(570), f'<path d="M570,368 A118,118 0 1 1 688,250 L688,560" fill="none" stroke="{INK}" stroke-width="26"/><path d="M570,368 A118,118 0 1 1 688,250 L688,560" fill="none" stroke="#9a5f38" stroke-width="18"/>'.replace('L688,560', 'L688,60'), turn(570), ra(735, 190, 735, 60), t(740, 230, 'pull', 27), t(560, 430, 'belt around|the lid'), t(400, 60, 'the jar seen from above', 28), t(400, 560, 'red arrow: the way the lid opens', 26, RED))
put('setup.c2.2', ''.join(rect(90 + (0 if c == 0 else 320), 90 + r * 100, 320 if c == 0 else 280, 100, CRM if r else '#dff0f8', 0) for r in range(4) for c in range(2)), t(250, 150, 'idea', 29), t(550, 150, 'points', 29), *[t(250, 250 + k * 100, s, 29) for k, s in enumerate(('rubber band', 'rubber glove', 'belt'))], t(400, 550, '1 hard     2 all right     3 easy', 28), PENC(600, 400))
# story pages
def boy(x, y, s=1): return g(person(0, 0, 330, '#4f9a8a', 5.6), x, y, s)
def reh(x, y, s=1): return g(person(0, 0, 400, '#5a6fa8', 6.4, dress=True, hair=WHT, old=True, bun=True, skin=SK2), x, y, s)
needle = lambda x, y, r: g(thin(0, 0, 0, -70, INK, 7) + thin(0, 0, 0, -70, '#dfe3ea', 3) + path('M0,-62 q24,10 14,34', w=2, col=RED), x, y, 1, r)
put('story.3', rect(-10, -10, 820, 420, '#f2ddb8', 0), rect(470, 40, 230, 370, '#8a5a34', 6), rect(490, 60, 190, 350, '#6a4226', 4), rect(-10, 400, 820, 210, '#cdb28a', 0), rect(60, 400, 680, 60, '#b99a6e', 4), boy(250, 420, .95), reh(590, 420, .9), el(420, 400, 75, 34, '#b5533c'), *[needle(375 + k * 18, 380, -16 + k * 6) for k in range(6)])
fl = lambda x, y: ''.join(el(x + 17 * math.cos(a), y + 17 * math.sin(a), 13, 9, '#fff', math.degrees(a)) for a in [k * 1.257 for k in range(5)]) + circ(x, y, 7, '#f3ead0')
put('story.5', rect(-10, -10, 820, 300, '#f6c9a0', 0), circ(590, 210, 55, '#ffe08a'), rect(-10, 210, 820, 130, '#a9cfe0', 0), rect(-10, 330, 820, 290, '#cdb28a', 0), boy(270, 480, 1), reh(520, 480, .95), path('M40,440 Q200,400 400,440 T760,430 L770,570 Q560,600 400,565 T30,575Z', '#f7f3ea'), fl(180, 500), fl(400, 505), fl(620, 510))
import shutil; shutil.rmtree(OUT + '/.x')

"""Drawings for sci.body.heart-blood-breath.L4: python3 rw_heart_l4.py <out folder>"""
import math, os, sys
OUT = sys.argv[1]; sys.argv[1] = '/tmp/_rw_heart_helpers'; os.makedirs(sys.argv[1], exist_ok=True); sys.argv = [sys.argv[0], sys.argv[1]]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed, thin, clock
from l5_two_strands import big, TEAL
os.makedirs(OUT, exist_ok=True)
CREAM, SKIN, DARKSKIN, BRIGHT, DARK, O2, CO2, PINK, ORG, PUR, BLU = '#fff6e0', '#b5794f', '#8a5636', '#e2463c', '#8f2b36', '#3f9fe0', '#85858f', '#f7c3c6', '#f39a36', '#6d5a94', '#5b8fd6'
def put(k, b, bg=CREAM): open(f'{OUT}/{k}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b))
def L(x, y, s, n=25, a='middle', col=INK): return ''.join(big(x, y + i * (n + 6), t, n, col, a) for i, t in enumerate(s.split('|')))
def H(s): return L(400, 50, s, 31)
def A(x1, y1, x2, y2, col=INK, w=7, h=20):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; bx, by = x2 - ux * h, y2 - uy * h
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx - uy * h * .6:.0f},{by + ux * h * .6:.0f} {bx + uy * h * .6:.0f},{by - ux * h * .6:.0f}" fill="{col}"/>'
def limb(parts, f=SKIN):  # thick strokes that melt into one shape: [(path, width)]
    return ''.join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w + e}" stroke-linecap="round" stroke-linejoin="round"/>' for c, e in ((INK, 8), (f, 0)) for d, w in parts)
def rbc(x, y, s=1, f=BRIGHT): return el(x, y, 26 * s, 17 * s, f) + f'<ellipse cx="{x}" cy="{y}" rx="{11 * s}" ry="{6 * s}" fill="{DARK}"/>'
def mol(x, y, c, r=11): return dot(x - r * .8, y, r, c) + dot(x + r * .8, y, r, c)
def heart(x, y, s=1, f=BRIGHT): return path(f'M{x},{y + 80 * s} C{x - 120 * s},{y} {x - 75 * s},{y - 85 * s} {x},{y - 35 * s} C{x + 75 * s},{y - 85 * s} {x + 120 * s},{y} {x},{y + 80 * s}Z', f)
def box(x, y, w, h, s, f='#fff', n=25): k = s.count('|'); return rect(x, y, w, h, f, 14) + L(x + w / 2, y + h / 2 + 9 - k * (n + 6) / 2, s, n)
def face(x, y, r=40, hair='#2b2140', bun=True, look=''):
    b = circ(x + r * .8, y - r * .85, r * .35, hair) if bun else ''
    b += circ(x, y, r, SKIN) + f'<path d="M{x - r},{y - 2} A{r},{r} 0 0 1 {x + r},{y - 2} Q{x},{y - r * .75} {x - r},{y - 2}Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>'
    return b + dot(x - r * .35, y + r * .12, r * .09) + dot(x + r * .35, y + r * .12, r * .09) + (look or path(f'M{x - r * .25},{y + r * .5} Q{x},{y + r * .68} {x + r * .25},{y + r * .5}', w=3))
def person(x, y, s=1, pose='stand', arms='down', shirt=ORG, hair='#2b2140', bun=True, extra=''):
    """feet or seat at y; x is the middle"""
    b = ''; top = {'stand': -215, 'chair': -165, 'mat': -130}[pose]; hip = {'stand': -95, 'chair': -55, 'mat': -25}[pose]
    if pose == 'stand': b += limb([(f'M-18,{hip} L-20,-14', 30), (f'M18,{hip} L20,-14', 30)], PUR) + limb([('M-20,-4 L-32,-4', 14), ('M20,-4 L32,-4', 14)], DARKSKIN)
    if pose == 'chair': b += limb([(f'M-14,{hip + 8} L-52,{hip + 8} L-54,38', 30), (f'M14,{hip + 12} L-26,{hip + 14} L-28,44', 30)], PUR)
    if pose == 'mat': b += limb([('M-15,-14 L-70,-10 L-10,-2', 30), ('M15,-14 L70,-10 L10,0', 30)], PUR)
    sh = top + 62
    up = {'down': [(f'M-36,{sh} L-50,{sh + 75}', 22), (f'M36,{sh} L50,{sh + 75}', 22)],
          'pulse': [(f'M-36,{sh} L-58,{sh + 50} L6,{sh + 58}', 22), (f'M36,{sh} L60,{sh + 46} L14,{sh + 42}', 22)],
          'star': [(f'M-36,{sh} L-88,{sh - 55}', 22), (f'M36,{sh} L88,{sh - 55}', 22)],
          'up': [(f'M-36,{sh} L-52,{sh - 90}', 22), (f'M36,{sh} L50,{sh + 75}', 22)],
          'pit': [(f'M-36,{sh} L-62,{sh + 48} L30,{sh + 22}', 22), (f'M36,{sh} L56,{sh + 60}', 24)],
          'nose': [(f'M-36,{sh} L-62,{sh + 30} L-16,{sh - 22}', 20), (f'M36,{sh} L62,{sh + 30} L8,{sh - 42}', 20)]}[arms]
    trunk = path(f'M-34,{sh - 14} Q0,{sh - 26} 34,{sh - 14} L36,{hip + 10} L-36,{hip + 10}Z', shirt)
    b += limb([(f'M0,{top + 30} L0,{sh}', 22)]) + trunk + limb(up) + ''.join(limb([(d.split(' L')[0] + ' L' + str(round((float(d.split(' L')[0][1:].split(',')[0]) * .6 + float(d.split(' L')[1].split(',')[0]) * .4), 1)) + ',' + str(round(float(d.split(' L')[0].split(',')[1]) * .6 + float(d.split(' L')[1].split(',')[1]) * .4, 1)), w + 5)], shirt) for d, w in up)
    f = face(0, top, 40, hair, bun)
    if arms == 'nose': f += limb([(f'M8,{sh - 42} L4,{top + 12}', 14)]) + thin(-6, top + 24, -70, top + 44, '#e0559a', 9)
    return f'<g transform="translate({x} {y}) scale({s})">{b}{f}{extra}</g>'
def floor(y=480): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="#ecd3a0"/>' + thin(0, y, 800, y)
def table(x, y, cw, rh, cols, rows, n=23):  # cw: widths
    w = sum(cw); h = rh * (len(rows) + 1); b = rect(x, y, w, h, '#fff', 4) + f'<rect x="{x + 2}" y="{y + 2}" width="{w - 4}" height="{rh - 2}" fill="#d8efe8"/>'
    for k in range(1, len(rows) + 1): b += thin(x, y + k * rh, x + w, y + k * rh, INK, 2)
    cx = x
    for k, c in enumerate(cols):
        if k: b += thin(cx, y, cx, y + h, INK, 2)
        b += L(cx + cw[k] / 2, y + rh / 2 + 8 - c.count('|') * 14, c, n)
        for r, row in enumerate(rows):
            if k < len(row): b += L(cx + cw[k] / 2, y + rh * (r + 1.5) + 8, row[k], n)
        cx += cw[k]
    return b
def axes(x, y, w, h, xs, lo, hi, st, xl, yl, grid=True):
    b = rect(x, y, w, h, '#fff', 0)
    for v in range(lo, hi + 1, st):
        yy = y + h - (v - lo) / (hi - lo) * h; b += (thin(x, yy, x + w, yy, '#c5c5cc', 2) if grid else '') + L(x - 12, yy + 8, str(v), 23, 'end')
    for k, s in enumerate(xs): b += L(x + w * (k + .5) / len(xs), y + h + 32, s, 23)
    return b + thin(x, y, x, y + h, INK, 4) + thin(x, y + h, x + w, y + h, INK, 4) + L(x + w / 2, y + h + 68, xl) + L(x - 60, y - 22, yl, 24, 'start')

# ---- cards
def wrist():
    return limb([('M-40,380 L420,380', 120), ('M470,380 L520,380', 150), ('M560,325 L715,305', 34), ('M570,362 L745,352', 34), ('M570,398 L740,400', 34), ('M560,432 L705,446', 30), ('M480,320 L590,235', 38)]) + dashed([(-10, 352), (400, 352)], BRIGHT, 8)
put('expl.0.0', L(540, 50, 'Finding your pulse', 31) + wrist() + limb([('M215,60 L270,150', 110), ('M240,180 L318,335', 38), ('M285,165 L366,335', 38)], DARKSKIN) + L(590, 190, 'your thumb', 25, 'start') + L(90, 515, 'The dashed red line is the artery', 25, 'start', DARK) + L(90, 548, 'under the skin.', 25, 'start', DARK) + L(400, 110, 'two fingers of|the other hand', 25, 'start'))
open(f'{OUT}/setup.e1.1.svg', 'w').write(open(f'{OUT}/expl.0.0.svg').read()); open(f'{OUT}/setup.a1.0.svg', 'w').write(open(f'{OUT}/expl.0.0.svg').read())
put('expl.0.1', H('One heartbeat, one push') + heart(150, 290, 1.25) + limb([('M235,270 L760,270', 44)], BRIGHT) + el(470, 270, 62, 40, BRIGHT) + f'<rect x="405" y="250" width="130" height="40" fill="{BRIGHT}"/>' + A(620, 192, 720, 192) + L(470, 170, 'a bulge, moving|towards the wrist') + L(150, 440, 'The heart|squeezes.') + L(425, 372, 'an artery, a tube with a stretchy wall') + limb([('M690,440 L680,325', 30), ('M735,440 L728,325', 30)], DARKSKIN) + L(650, 490, 'Your fingers feel|the bulge go by.') + L(400, 575, 'not to scale', 23))
b = circ(400, 300, 195, '#fff')
for k, (x, y, c) in enumerate(((484, 235, '#ffe3b8'), (484, 385, '#d8efe8'), (316, 385, '#fbd7d9'), (316, 235, '#dbe6fa'))):
    a0, a1 = k * 90, k * 90 + 90; p = lambda d: (400 + 195 * math.sin(math.radians(d)), 300 - 195 * math.cos(math.radians(d)))
    b += path(f'M400,300 L{p(a0)[0]:.0f},{p(a0)[1]:.0f} A195,195 0 0 1 {p(a1)[0]:.0f},{p(a1)[1]:.0f}Z', c) + L(x, y - 8, '15 seconds', 23) + L(x, y + 30, '22', 36)
put('expl.1.0', H('Four lots of 15 seconds are one minute') + b + L(400, 550, '22 + 22 + 22 + 22 is the same as 22 × 4 = 88', 29))
put('setup.e1.7', H('15 seconds, four times, is one minute') + b + L(400, 550, '22 beats in 15 seconds: 22 × 4 = 88 in one minute', 27))
b = H('Usual numbers for people who are resting') + L(345, 105, 'heartbeats a minute', 25) + L(645, 105, 'breaths a minute', 25)
for k, (n, p0, p1, r0, r1, c) in enumerate((('newborn|baby', 100, 160, 30, 60, '#e889a8'), ('child of|6 to 10', 70, 110, 18, 25, ORG), ('grown-up', 60, 100, 12, 20, BLU))):
    y = 165 + k * 120; b += L(90, y + 15, n) + rect(215 + p0 * 1.6, y, (p1 - p0) * 1.6, 44, c, 6) + L(215 + (p0 + p1) * .8, y - 10, f'{p0} to {p1}', 24) + rect(540 + r0 * 3.6, y, (r1 - r0) * 3.6, 44, c, 4) + L(540 + (r0 + r1) * 1.8, y - 10, f'{r0} to {r1}', 24)
for x, s, vs in ((215, 1.6, (0, 50, 100, 150)), (540, 3.6, (0, 20, 40, 60))):
    b += thin(x, 490, x + 245, 490) + ''.join(thin(x + v * s, 484, x + v * s, 498) + L(x + v * s, 525, str(v), 23) for v in vs)
put('expl.1.1', b + L(400, 575, 'Your own number can be a little outside the bar.', 24))
mito = lambda x, y, s=1: el(x, y, 105 * s, 55 * s, '#e58a5a') + path(f'M{x - 80 * s},{y} q{20 * s},{-45 * s} {40 * s},0 q{20 * s},{45 * s} {40 * s},0 q{20 * s},{-45 * s} {40 * s},0 q{15 * s},{35 * s} {35 * s},0', w=4)
sugar = lambda x, y, r=24: poly([(round(x + r * math.cos(math.radians(a))), round(y + r * math.sin(math.radians(a)))) for a in range(0, 360, 60)], '#fff')
put('expl.2.0', H('Inside one cell') + circ(400, 300, 190, '#fde3cf') + mito(400, 300) + L(400, 395, 'mitochondrion') + sugar(80, 200) + L(80, 262, 'sugar') + A(120, 205, 278, 268) + mol(80, 370, O2, 15) + L(80, 425, 'oxygen', 25) + A(120, 365, 278, 325) + A(520, 268, 650, 222, '#e0a100', 10, 26) + L(705, 150, 'energy the|cell can use', 25) + A(525, 300, 655, 300) + L(725, 295, 'carbon|dioxide') + A(520, 335, 665, 400) + L(720, 415, 'water') + L(400, 560, 'not to scale', 23))
def muscle(y, n):
    b = rect(260, y, 280, 150, '#e88f88', 40) + ''.join(thin(300 + i * 25, y + 12, 300 + i * 25, y + 138, '#c66a66', 4) for i in range(9))
    for k in range(n):
        yy = y + 75 + (k - (n - 1) / 2) * 27; b += A(165, yy, 255, yy, O2, 8, 18) + A(545, yy, 635, yy, CO2, 8, 18)
    return b + L(85, y + 83, 'oxygen', 25, 'middle', '#1f6fa8') + L(715, y + 72, 'carbon|dioxide')
put('expl.2.1', H('A muscle cell in your leg') + L(400, 105, 'when you sit') + muscle(120, 1) + L(400, 345, 'when you run') + muscle(360, 5))
def bunch(cx, cy, s=1):
    b = limb([(f'M{cx},{cy - 150 * s} L{cx},{cy - 60 * s}', 20 * s)], '#cfe3ee')
    for x, y in ((-48, -40), (48, -40), (-85, 25), (0, 15), (85, 25), (-45, 80), (45, 80)):
        X, Y, r = cx + x * s, cy + y * s, 42 * s
        b += circ(X, Y, r, '#fbd7d9') + path(f'M{X - r * .8:.0f},{Y - r * .4:.0f} Q{X:.0f},{Y:.0f} {X + r * .8:.0f},{Y - r * .5:.0f}', w=4, col=BRIGHT) + path(f'M{X - r * .8:.0f},{Y + r * .45:.0f} Q{X:.0f},{Y + r * .9:.0f} {X + r * .85:.0f},{Y + r * .3:.0f}', w=4, col=DARK) + path(f'M{X - r * .2:.0f},{Y - r * .95:.0f} Q{X + r * .3:.0f},{Y:.0f} {X - r * .1:.0f},{Y + r * .95:.0f}', w=4, col=BRIGHT)
    return b
def lungs(cx, cy):
    b = ''
    for s in (-1, 1): b += path(f'M{cx + 22 * s},{cy - 70} C{cx + 60 * s},{cy - 130} {cx + 130 * s},{cy - 40} {cx + 135 * s},{cy + 100} Q{cx + 80 * s},{cy + 90} {cx + 25 * s},{cy + 105}Z', PINK)
    b += limb([(f'M{cx},{cy - 190} L{cx},{cy - 60}', 20)] + [(f'M{cx},{cy - 60} L{cx + 50 * s},{cy - 15}', 13) for s in (-1, 1)] + [(f'M{cx + 50 * s},{cy - 15} L{cx + 62 * s},{cy + 60}', 7) for s in (-1, 1)] + [(f'M{cx + 50 * s},{cy - 15} L{cx + 92 * s},{cy + 20}', 7) for s in (-1, 1)] + [(f'M{cx + 92 * s},{cy + 20} L{cx + 108 * s},{cy + 65}', 4) for s in (-1, 1)], '#cfe3ee')
    return b
put('expl.3.0', H('From your mouth to the tiny air bags') + lungs(220, 340) + A(220, 90, 220, 140, O2) + L(285, 115, 'air') + L(250, 195, 'windpipe', 25, 'start') + L(220, 490, 'two lungs') + circ(328, 405, 12, '#fff') + dashed([(336, 395), (455, 215)]) + dashed([(338, 412), (462, 420)]) + circ(590, 315, 175, '#fffdf6') + bunch(590, 320, 1.1) + L(590, 530, 'tiny air bags with capillaries|around them, much enlarged'))
b = f'<rect x="20" y="85" width="365" height="410" fill="#eaf6fd"/><rect x="415" y="85" width="365" height="410" fill="#f6b3ad"/><rect x="385" y="85" width="30" height="410" fill="#e59aa0" stroke="{INK}" stroke-width="3"/>'
b += ''.join(mol(x, y, O2) for x, y in ((70, 150), (140, 210), (60, 260), (210, 140), (290, 170), (90, 350), (180, 300), (250, 250), (150, 440), (300, 440))) + ''.join(mol(x, y, CO2) for x, y in ((120, 130), (230, 390)))
b += ''.join(mol(x, y, O2) for x, y in ((520, 130), (700, 450), (480, 455))) + ''.join(mol(x, y, CO2) for x, y in ((560, 190), (720, 140), (480, 250), (740, 260), (530, 420), (620, 460), (740, 380))) + rbc(640, 200, 1.5) + rbc(610, 330, 1.5) + A(320, 235, 480, 205, O2, 9, 24) + A(480, 345, 320, 345, CO2, 9, 24)
gas = H('The swap in the lungs') + b + L(170, 530, 'air in the air bag') + L(620, 530, 'blood in the capillary') + mol(250, 572, O2) + L(275, 580, 'oxygen', 24, 'start') + mol(420, 572, CO2) + L(445, 580, 'carbon dioxide', 24, 'start')
put('expl.3.1', gas + L(385, 530, 'thin wall', 24) + thin(400, 508, 400, 498, INK, 3)); put('term.13', gas + L(385, 530, 'thin wall', 24) + thin(400, 508, 400, 498, INK, 3))
def cube(x, y, a, f=('#fff', '#ffdf9e', '#f5b95a')):
    w, h = a * .87, a * .5
    return poly([(round(x), round(y - a)), (round(x + w), round(y - h)), (round(x), round(y)), (round(x - w), round(y - h))], f[0]) + poly([(round(x - w), round(y - h)), (round(x), round(y)), (round(x), round(y + a)), (round(x - w), round(y + h))], f[1]) + poly([(round(x + w), round(y - h)), (round(x), round(y)), (round(x), round(y + a)), (round(x + w), round(y + h))], f[2])
def block(x, y, a, gap):
    b = ''; g = a * gap
    for k in (0, 1):
        for i, j in ((0, 0), (0, 1), (1, 0), (1, 1)): b += cube(x + (i - j) * g * .87, y + (i + j) * g * .5 - k * g, a)
    return b
put('expl.4.0', H('The same 8 cubes') + block(180, 290, 62, 1) + block(560, 300, 54, 1.9) + L(180, 480, 'stuck together:|24 squares outside') + L(560, 480, 'pulled apart:|8 × 6 = 48 squares outside') + L(400, 575, 'The cubes behind are partly hidden.', 23))
s = 41; cw, ch = 13.4 * s, 6.1 * s; x0, y0 = 50, 150
b = f'<rect x="{x0}" y="{y0}" width="{100 / 6.1 * s:.0f}" height="{ch:.0f}" fill="#fbd0d2" stroke="{BRIGHT}" stroke-width="4" stroke-dasharray="12 8"/>' + rect(x0, y0, cw, ch, '#8cc7a0', 0) + ''.join(thin(x0 + cw * f, y0, x0 + cw * f, y0 + ch, '#fff', 4) for f in (.06, .35, .65, .94)) + thin(x0 + cw / 2, y0 - 10, x0 + cw / 2, y0 + ch + 10, INK, 5) + thin(x0, y0 + 20, x0 + cw, y0 + 20, '#fff', 4) + thin(x0, y0 + ch - 20, x0 + cw, y0 + ch - 20, '#fff', 4)
def span(x1, x2, y, t, col=INK): return thin(x1, y, x2, y, col, 4) + thin(x1, y - 9, x1, y + 9, col, 4) + thin(x2, y - 9, x2, y + 9, col, 4) + L((x1 + x2) / 2, y + 32, t, 24, 'middle', col)
put('expl.4.1', H('All the air bags of one grown-up, spread flat') + b + L(x0 + cw / 2, 120, 'a badminton court from above, about 82 square metres', 24) + span(x0, x0 + 50 / 6.1 * s, 430, '50 square metres (low estimate)', DARK) + span(x0, x0 + 100 / 6.1 * s, 510, '100 square metres (high estimate)', DARK))
def tube3(labels):
    b = f'<path d="M210,90 L210,450 A70,70 0 0 0 350,450 L350,90Z" fill="#f4df84"/><rect x="210" y="298" width="140" height="10" fill="#fff8ec"/><path d="M210,308 L210,450 A70,70 0 0 0 350,450 L350,308Z" fill="{DARK}"/>' + path('M200,85 L210,95 L210,450 A70,70 0 0 0 350,450 L350,95 L360,85', w=5)
    for y, t in zip((190, 303, 410), labels): b += thin(355, y, 425, y) + (circ(460, y, 28, '#fff') + L(460, y + 10, t, 28) if len(t) == 1 else L(440, y + 8 - (t.count('|') * 15), t, 25, 'start'))
    return b
put('expl.5.0', H('Blood that has been left to settle') + tube3(('plasma, a little more|than half of the blood', 'a very thin layer: white blood|cells and platelets', 'red blood cells, nearly|all of the rest')))
put('ws.ws-stretch.6', H('A tube of blood that has settled') + tube3(('1', '2', '3')))
b = ''.join(rbc(x, y, 1.3) for x, y in ((90, 140), (200, 220), (120, 320), (260, 130), (330, 300), (220, 420), (90, 450), (470, 140), (580, 250), (690, 140), (720, 400), (600, 450), (340, 470)))
wbc = circ(450, 340, 58, '#fffdf6') + path('M420,330 Q425,295 455,310 Q490,300 482,340 Q480,375 450,362 Q415,375 420,330Z', '#a98fd0')
pl = ''.join(poly([(x - 12, y), (x - 4, y - 12), (x + 11, y - 7), (x + 9, y + 9), (x - 6, y + 11)], '#f0a53a') for x, y in ((380, 210), (560, 345), (650, 320)))
put('expl.5.1', f'<rect x="20" y="70" width="760" height="440" rx="16" fill="#fbeeb0"/>' + H('What floats in the plasma') + b + wbc + pl + rbc(60, 548, .9) + L(92, 556, 'red blood cell', 24, 'start') + circ(300, 548, 17, '#fffdf6') + dot(300, 548, 9, '#a98fd0') + L(325, 556, 'white blood cell', 24, 'start') + poly([(560, 548), (568, 536), (583, 541), (581, 557), (566, 559)], '#f0a53a') + L(595, 556, 'platelet', 24, 'start') + L(400, 592, 'yellow: plasma', 23))
def haemo():
    b = el(170, 300, 140, 95, BRIGHT) + el(170, 290, 65, 32, DARK) + L(170, 440, 'a red blood cell, full|of haemoglobin') + circ(262, 335, 10, '#fff') + dashed([(272, 328), (395, 190)]) + dashed([(270, 343), (400, 430)])
    for x, y in ((490, 230), (630, 230), (490, 370), (630, 370)): b += el(x, y, 76, 76, '#ef8b80')
    for x, y in ((490, 230), (630, 230), (490, 370), (630, 370)): b += dot(x, y + 14, 15, INK) + mol(x, y - 20, O2, 14)
    return b + L(560, 495, 'one haemoglobin molecule') + dot(430, 540, 12) + L(452, 549, 'iron', 24, 'start') + mol(560, 540, O2, 11) + L(588, 549, 'oxygen', 24, 'start') + L(170, 575, 'not to scale', 23)
for k in ('expl.6.0', 'term.6'): put(k, H('What holds the oxygen') + haemo())
drop = lambda x, y, f: path(f'M{x},{y - 130} C{x + 50},{y - 50} {x + 90},{y - 10} {x + 90},{y + 40} A90,90 0 0 1 {x - 90},{y + 40} C{x - 90},{y - 10} {x - 50},{y - 50} {x},{y - 130}Z', f)
put('expl.6.1', H('Two drops of blood') + drop(220, 270, '#dd2a25') + drop(580, 270, '#7d1420') + L(220, 445, 'a lot of oxygen:|bright red') + L(580, 445, 'less oxygen:|dark red') + L(400, 560, 'Blood is never blue.', 27))
def bed():
    b = ''.join(el(x, y, 42, 30, '#fde3cf') + dot(x, y, 9, '#c9a0b4') for x in (300, 400, 500) for y in (215, 385)) + ''.join(el(x, 300, 30, 20, '#fde3cf') for x in ())
    b += limb([(f'M225,300 C270,{y} 290,{y} 400,{y} S530,{y} 575,300', 16) for y in (165, 265, 335, 435)], '#d9575a')
    b += limb([('M-20,300 L225,300', 84)], BRIGHT) + limb([('M575,300 L820,300', 84)], DARK)
    return b
put('expl.7.0', H('Three kinds of blood vessel') + bed() + A(40, 300, 190, 300, '#fff', 8, 24) + A(610, 300, 760, 300, '#fff', 8, 24) + L(110, 220, 'artery') + L(690, 220, 'vein') + L(110, 395, 'from|the heart') + L(690, 395, 'back to|the heart') + L(400, 125, 'capillaries, with body cells between them') + L(400, 520, 'Real capillaries are far thinner than this,|and there are many more of them.', 24))
b = ''.join(el(x, y, 105, 62, '#fde3cf') + dot(x, y, 16, '#c9a0b4') for x in (130, 400, 670) for y in (150, 450)) + limb([('M-20,300 L820,300', 76)], '#f6b3ad') + ''.join(rbc(x, 300, 1.35) for x in (90, 255, 420, 590, 750))
b += A(180, 275, 180, 185, O2, 8) + A(335, 325, 335, 415, O2, 8) + A(505, 275, 440, 180, '#b88700', 8) + A(680, 415, 680, 325, CO2, 8) + A(590, 190, 610, 275, CO2, 8)
put('expl.7.1', H('A capillary among body cells') + b + A(30, 565, 80, 565, O2, 8) + L(95, 573, 'oxygen out', 24, 'start') + A(265, 565, 315, 565, '#b88700', 8) + L(330, 573, 'sugar out', 24, 'start') + A(490, 565, 540, 565, CO2, 8) + L(555, 573, 'carbon dioxide in', 24, 'start'))
def vein(x, opened):
    b = f'<rect x="{x - 50}" y="100" width="100" height="360" fill="#b5424c"/>' + thin(x - 50, 100, x - 50, 460, INK, 6) + thin(x + 50, 100, x + 50, 460, INK, 6)
    for y in (200, 370): b += (path(f'M{x - 50},{y + 20} Q{x - 40},{y - 25} {x - 32},{y - 45}', w=8, col='#ffe3d2') + path(f'M{x + 50},{y + 20} Q{x + 40},{y - 25} {x + 32},{y - 45}', w=8, col='#ffe3d2')) if opened else (path(f'M{x - 50},{y - 20} Q{x - 25},{y + 25} {x},{y - 5} Q{x + 25},{y + 25} {x + 50},{y - 20}', w=8, col='#ffe3d2'))
    return b
v = vein(200, True) + vein(600, False) + A(200, 330, 200, 240, '#fff', 9, 24) + A(200, 160, 200, 108, '#fff', 9, 24) + el(92, 290, 26, 105, '#e88f88') + el(308, 290, 26, 105, '#e88f88') + el(505, 290, 16, 130, '#e88f88') + el(695, 290, 16, 130, '#e88f88') + A(600, 265, 600, 335, '#fff', 9, 24) + L(200, 500, 'Leg muscle squeezes:|flaps open, blood goes up.', 24) + L(600, 500, 'Muscle lets go: blood falls|back and shuts the flaps.', 24) + L(400, 285, 'leg|muscle', 23) + thin(345, 285, 337, 285) + thin(455, 285, 485, 285) + L(400, 150, 'flap', 23) + thin(372, 142, 240, 165) + thin(428, 142, 560, 185)
for k in ('expl.7.2', 'term.10'): put(k, H('The flaps in a vein') + v)
def loop():
    b = box(290, 75, 220, 80, 'lungs', PINK) + box(270, 480, 260, 80, 'rest of the body', '#fde3cf')
    b += path('M305,215 L395,215 L395,400 Q305,390 305,300Z', DARK) + path('M405,215 L495,215 L495,300 Q495,390 405,400Z', BRIGHT) + L(348, 290, 'right|side', 24, 'middle', '#fff') + L(451, 290, 'left|side', 24, 'middle', '#fff')
    def cur(d, c): return path(d, w=16, col=c)
    b += cur('M300,250 C190,240 190,140 262,118', DARK) + A(262, 118, 288, 112, DARK, 16, 34) + cur('M512,115 C610,130 610,240 530,250', BRIGHT) + A(530, 250, 500, 252, BRIGHT, 16, 34)
    b += cur('M500,345 C620,370 620,500 565,515', BRIGHT) + A(565, 515, 535, 520, BRIGHT, 16, 34) + cur('M268,520 C180,500 180,370 270,348', DARK) + A(270, 348, 302, 342, DARK, 16, 34)
    return b + ''.join(circ(x, y, 20, '#fff') + L(x, y + 9, str(n), 25) for n, x, y in ((1, 205, 180), (2, 592, 180), (3, 605, 435), (4, 195, 435)))
put('expl.8.0', H('Two loops, one heart') + loop() + L(90, 160, 'dark red,|less oxygen', 24) + L(705, 160, 'bright red,|more oxygen', 24) + L(90, 440, 'dark red', 24) + L(705, 440, 'bright red', 24))
def rooms(names):
    b = path('M400,540 C250,500 150,400 160,260 C160,120 300,90 400,130 C500,90 650,120 650,270 C655,420 520,510 400,540Z', '#d98078')
    b += path('M200,200 Q215,140 300,150 Q385,155 380,215 L375,250 L200,250Z', DARK) + path('M425,215 Q420,155 505,150 Q590,140 608,200 L608,250 L430,250Z', BRIGHT)
    b += path('M195,285 L372,285 L372,480 Q215,430 195,285Z', DARK) + path('M448,285 L582,285 Q582,400 448,455Z', BRIGHT)
    for (x, y), t in zip(((288, 212), (515, 212), (292, 355), (514, 335)), names): b += L(x, y - (14 if '|' in t else 0), t, 23 if len(t) > 1 else 36, 'middle', '#fff')
    return b
put('expl.8.1', H('The four rooms of the heart') + rooms(('right|atrium', 'left|atrium', 'right|ventricle', 'left|ventricle')) + L(85, 90, 'the person\'s|right side', 24) + L(715, 90, 'the person\'s|left side', 24) + thin(590, 400, 665, 445) + L(700, 480, 'the thickest|wall', 24))
put('ws.ws-core.12', H('A heart cut open') + rooms('1234') + L(85, 90, 'the person\'s|right side', 24) + L(715, 90, 'the person\'s|left side', 24))
def side(x, lub):
    b = path(f'M{x - 130},130 L{x + 20},130 L{x + 20},235 L{x + 45},235 L{x + 45},130 L{x + 120},130 L{x + 120},240 L{x + 105},400 Q{x},470 {x - 105},400 L{x - 130},235Z', '#f29a94')
    b += L(x - 55, 162, 'upper|room', 23) + L(x, 350, 'lower|room', 23)
    sh = lambda a, c: thin(a, 240, c, 240, INK, 11); op = lambda a, c: thin(a, 240, a + 12, 275, INK, 9) + thin(c, 240, c - 12, 275, INK, 9)
    opu = lambda a, c: thin(a, 240, a + 8, 205, INK, 9) + thin(c, 240, c - 8, 205, INK, 9)
    return b + (sh(x - 128, x + 20) + opu(x + 45, x + 118) + A(x + 82, 330, x + 82, 165, '#fff', 8) if lub else op(x - 126, x + 20) + sh(x + 45, x + 120) + A(x - 55, 225, x - 55, 310, '#fff', 8))
put('expl.9.0', H('One side of the heart') + side(200, True) + side(600, False) + L(200, 490, 'LUB: the lower room squeezes,|and the valve above it shuts.', 24) + L(600, 490, 'DUB: the lower room relaxes,|and the way-out valve shuts.', 24) + L(400, 120, 'way|out', 23) + thin(372, 125, 325, 140, INK, 3) + L(400, 580, 'Thick black lines: valves. White arrows: blood.', 23))
put('expl.10.0', H('When you are resting') + box(260, 90, 280, 90, 'more carbon dioxide|in the blood', '#dcdce2') + box(520, 250, 260, 110, 'sensors in the|brainstem and the|neck notice it', '#ffe3b8', 24) + box(260, 430, 280, 90, 'the brainstem makes|you breathe more', '#dbe6fa') + box(20, 250, 260, 110, 'carbon dioxide goes|out with your breath,|so there is less', '#d8efe8', 23) + A(545, 150, 620, 240) + A(620, 370, 545, 455) + A(255, 455, 170, 370) + A(170, 240, 255, 150) + L(400, 572, 'When there is less of it again, you breathe less.', 24))
def runner(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + limb([('M0,-100 L45,-60 L20,-5', 30), ('M0,-100 L-35,-55 L-85,-50', 30)], PUR) + limb([('M0,-180 L-45,-150 L-70,-175', 22)]) + path('M-26,-200 Q5,-215 32,-198 L26,-90 L-30,-92Z', ORG) + limb([('M8,-180 L50,-145 L85,-170', 22)]) + face(14, -250, 38) + '</g>'
put('expl.10.1', H('When you start to run') + runner(108, 500, 1.02) + box(225, 90, 360, 84, '1  The brain tells the legs|to run, and sends news too', '#ffe3b8', 23) + box(225, 260, 360, 84, '2  Nerves in the leg muscles|say: we are working', '#fbd0d2', 23) + box(225, 430, 360, 84, '3  Carbon dioxide sensors|adjust the breathing', '#dcdce2', 23) + box(640, 240, 145, 120, 'brainstem', '#dbe6fa', 25) + A(590, 145, 675, 235) + A(590, 300, 636, 300) + A(590, 462, 675, 365) + A(745, 365, 745, 450, TEAL, 9) + L(715, 485, 'breathe|faster', 25, 'middle', TEAL) + L(400, 565, '1 and 2 come at once. 3 comes some seconds later.', 24))
put('expl.11.0', H('What changes your heartbeat') + box(295, 80, 210, 64, 'brainstem', '#dbe6fa') + heart(400, 320, 1.55, '#ef8b80') + dot(345, 262, 16, '#ffd84a') + circ(345, 262, 16, '#ffd84a') + thin(330, 258, 190, 215, INK, 3) + L(100, 190, 'pacemaker:|starts every|beat') + path('M320,148 C290,190 300,215 332,240', w=8, col='#2f6fc0') + path('M480,148 C500,220 430,255 368,262', w=8, col='#d9622b') + L(250, 175, 'slower', 25, 'middle', '#2f6fc0') + L(540, 200, 'faster', 25, 'middle', '#d9622b') + box(520, 440, 260, 84, 'glands above|the kidneys', '#ffe3b8') + A(600, 435, 470, 350, '#a35ac0', 9, 24) + L(640, 365, 'adrenaline in the|blood: faster', 25, 'middle', '#8a3fa8') + L(230, 500, 'The two lines from the|brainstem are nerves.', 24))
def skin(x, hot):
    w = 26 if hot else 7
    b = f'<rect x="{x}" y="190" width="340" height="50" fill="{SKIN}"/><rect x="{x}" y="240" width="340" height="220" fill="#f3c6a8"/>' + rect(x, 190, 340, 270, 'none', 4)
    b += limb([(f'M{x + 40 + k * 90},400 L{x + 40 + k * 90},290 Q{x + 62 + k * 90},252 {x + 84 + k * 90},290 L{x + 84 + k * 90},400', w) for k in range(3)], BRIGHT) + limb([(f'M{x + 22},420 L{x + 318},420', 30)], BRIGHT)
    return b + (''.join(A(x + 62 + k * 90, 178, x + 62 + k * 90, 112, '#e0762a', 9, 24) for k in range(3)) if hot else '')
put('expl.12.0', H('The same piece of skin, cut open') + skin(40, False) + skin(420, True) + L(210, 130, 'a cold day') + L(590, 96, 'a hot day: heat leaves') + L(210, 500, 'Narrow vessels: less blood|comes near the surface.', 24) + L(590, 500, 'Wide vessels: more blood|comes near the surface.', 24) + L(400, 580, 'not to scale', 23))
def fifth(y, n): return ''.join(rect(60 + k * 136, y, 136, 90, BRIGHT if k < n else '#dcdce2', 0) for k in range(5))
put('expl.12.1', H('Where the pumped blood goes, in a grown-up') + L(60, 130, 'resting', 26, 'start') + fifth(145, 1) + L(60, 320, 'running very hard', 26, 'start') + fifth(335, 4) + rect(60, 490, 34, 34, BRIGHT, 4) + L(106, 516, 'to the muscles', 25, 'start') + rect(360, 490, 34, 34, '#dcdce2', 4) + L(406, 516, 'to the rest of the body', 25, 'start'))
BODY = [('M0,-290 L0,-150', 76), ('M-20,-140 L-22,0', 34), ('M20,-140 L22,0', 34), ('M-30,-285 L-64,-160', 22), ('M30,-285 L64,-160', 22), ('M0,-340 L0,-300', 24)]
def bodyd(x, y, rot, pts): return f'<g transform="translate({x} {y}) rotate({rot})">' + limb(BODY, '#e9c3a3') + circ(0, -368, 38, '#e9c3a3') + ''.join(dot(a, c, 7, BRIGHT) for a, c in pts) + '</g>'
lie = [(-14, -375), (12, -385), (4, -355), (0, -315), (-20, -280), (18, -275), (-5, -250), (22, -230), (-22, -215), (4, -195), (-60, -185), (60, -185), (-15, -165), (18, -160), (-21, -110), (21, -115), (-22, -70), (22, -75), (-22, -35), (22, -30), (-22, -3), (22, -3)]
std = [(-10, -375), (12, -365), (0, -315), (-14, -270), (16, -250), (-5, -215), (22, -190), (-20, -175), (-60, -170), (60, -170), (-27, -125), (-15, -105), (27, -125), (15, -105), (-27, -75), (-15, -55), (27, -75), (15, -55), (-28, -25), (-16, -5), (28, -25), (16, -5)]
put('expl.13.0', H('Lying down and standing up') + bodyd(410, 300, 90, lie).replace('translate(410 300)', 'translate(40 300)') + bodyd(630, 500, 0, std) + L(230, 430, 'Lying: the blood is|spread evenly.') + L(630, 545, 'Standing: more in the legs.') + L(230, 560, 'Each red dot stands for some|blood. 22 dots in each.', 23))
def air(x, n, t):
    P = [(60, 60), (170, 50), (270, 90), (90, 150), (210, 150), (55, 240), (160, 230), (280, 200), (100, 310), (210, 300), (280, 290), (30, 330)]
    return rect(x, 120, 330, 360, '#eaf6fd', 8) + ''.join(mol(x + a, 120 + c, O2, 13) for a, c in P[:n]) + L(x + 165, 520, t)
put('expl.14.0', H('The oxygen in one breath') + air(40, 12, 'Chennai, by the sea:|12 oxygen molecules') + air(430, 8, 'Leh, 3,500 metres up:|8 oxygen molecules') + L(400, 592, 'Real breaths have far more. Only the share is true.', 23))
b = ''
for k, (n, v, c) in enumerate((('elephant', 30, '#8d8d99'), ('person', 70, ORG), ('mouse', 600, '#c98a5a'))): b += L(150, 180 + k * 130, n, 27, 'end') + rect(175, 140 + k * 130, v * .88, 66, c, 4) + L(190 + v * .88, 182 + k * 130, str(v), 28, 'start')
put('expl.15.0', H('Heartbeats in one minute, at rest') + b)
b = thin(60, 170, 740, 170, INK, 6)
for x, yr, who, what in ((140, 'about 1242', 'Ibn al-Nafis,|Cairo', 'Blood goes from|the right side to|the lungs, and then|to the left side.'), (400, '1628', 'William Harvey,|England', 'It is the same|blood, going|round and round.'), (660, '1661', 'Marcello Malpighi,|Italy', 'Capillaries join|the arteries to|the veins.')): b += circ(x, 170, 16, BRIGHT) + L(x, 130, yr, 27) + L(x, 230, who, 25) + L(x, 330, what, 24)
put('expl.16.0', H('Who found which part') + b + L(400, 540, 'Spaces on the line are not to scale.', 23))
def vessel(y, pts, f): return limb([(f'M-20,{y} L820,{y}', 130)], '#fbeeb0') + ''.join(rbc(a, y + c, 1.25) for a, c in pts)
put('expl.17.0', H('The same length of blood vessel') + vessel(190, [(70, -30), (190, 25), (300, -28), (420, 22), (540, -30), (650, 20), (745, -25), (120, 30), (250, 2 + 30), (360, 34), (480, 32), (600, 34)][:12], 0) + L(400, 300, 'the usual number of red blood cells') + vessel(420, [(90, -20), (230, 25), (370, -22), (500, 22), (630, -20), (740, 24)], 0) + L(400, 530, 'anaemia: fewer red blood cells,|so less oxygen is carried'))
b = ''
for x, v, c, t in ((120, 84, BRIGHT, 'sitting'), (230, 132, BRIGHT, 'after|jumping'), (490, 21, BLU, 'sitting'), (600, 36, BLU, 'after|jumping')): b += rect(x, 440 - v * 2, 80, v * 2, c, 4) + L(x + 40, 430 - v * 2, str(v), 29) + L(x + 40, 475, t, 24)
put('hook', H('One child, before and after jumping') + thin(70, 440, 360, 440) + thin(440, 440, 740, 440) + b + L(215, 555, 'heartbeats in a minute') + L(590, 555, 'breaths in a minute'))
# ---- flashcards
b = rect(60, 100, 680, 230, '#eaf6fd', 10) + ''.join(mol(125 + (k % 5) * 138, 165 + k // 5 * 95, O2 if k in (1, 8) else '#c9c9d2', 20) for k in range(10))
put('term.3', H('Ten molecules from the air') + b + mol(230, 410, O2, 18) + L(280, 419, '2 of the 10 are oxygen', 27, 'start') + mol(230, 480, '#c9c9d2', 18) + L(280, 489, '8 are other gases, mostly nitrogen', 27, 'start'))
b = f'<rect x="0" y="170" width="800" height="330" fill="#fbeeb0"/>' + ''.join(rect(x, 120, 255, 60, '#e59aa0', 20) for x in (-20, 530)) + ''.join(poly([(x - 20, y), (x - 6, y - 18), (x + 18, y - 11), (x + 15, y + 15), (x - 9, y + 18)], '#f0a53a') for x, y in ((262, 165), (300, 150), (340, 172), (382, 150), (424, 170), (466, 150), (505, 168), (285, 195), (375, 200), (460, 198), (330, 290), (560, 260))) + ''.join(rbc(x, y, 1.5) for x, y in ((90, 260), (210, 370), (430, 330), (560, 420), (690, 290), (330, 450)))
put('term.8', H('Platelets close a cut') + b + L(385, 105, 'the cut') + L(110, 105, 'wall of the vessel', 24) + poly([(90, 548), (104, 530), (128, 537), (125, 563), (101, 566)], '#f0a53a') + L(145, 556, 'platelet', 25, 'start') + rbc(400, 547, 1.2) + L(445, 556, 'red blood cell', 25, 'start'))
# ---- things needed
def phone(): return rect(-32, -58, 64, 116, '#2b2b45', 10) + rect(-25, -46, 50, 84, '#bfe3f5', 4) + circ(0, -4, 17, '#fff') + thin(0, -4, 0, -15, INK, 3)
def notebook(): return rect(-48, -60, 96, 120, '#fff', 6) + f'<rect x="-46" y="-58" width="16" height="116" fill="{BRIGHT}"/>' + ''.join(thin(-22, y, 40, y, '#9db7d8', 3) for y in (-35, -12, 11, 34)) + g2(pencil(), 30, 30, .7, -50)
def g2(b, x, y, s=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{b}</g>'
def pencil(): return rect(-60, -9, 100, 18, '#f6c744', 2) + poly([(40, -9), (64, 0), (40, 9)], '#f2d5ac')
def bowl(f='#bfe3f5', ice=False, flakes=None): return path('M-70,-15 Q-60,50 0,50 Q60,50 70,-15Z', '#c9d3dd') + el(0, -15, 70, 22, f) + (''.join(rect(x, y, 18, 15, '#fff', 3) for x, y in ((-40, -24), (-8, -18), (22, -28))) if ice else '') + (''.join(el(x, y, 9, 5, flakes) for x, y in ((-40, -16), (-15, -22), (10, -12), (38, -18))) if flakes else '')
def book(f=BLU): return rect(-50, -38, 100, 76, f, 5) + rect(-34, -24, 68, 26, '#fff', 3)
def openbook(): return path('M0,-28 Q-30,-45 -64,-32 L-64,34 Q-30,22 0,38 Q30,22 64,34 L64,-32 Q30,-45 0,-28Z', '#fff') + thin(0, -28, 0, 38) + circ(-32, 0, 13, '#7ab648') + ''.join(thin(14, y, 52, y, '#9db7d8', 3) for y in (-14, 2, 18))
def glass(f='#cfeafa'): return path('M-34,-55 L-26,55 L26,55 L34,-55Z', '#f4fbff') + path('M-31,-15 L-26,55 L26,55 L31,-15Z', f)
def ruler(): return rect(-75, -14, 150, 28, '#f6c744', 3) + ''.join(thin(-65 + k * 13, -14, -65 + k * 13, -3, INK, 2) for k in range(11))
def grid(): return rect(-50, -58, 100, 116, '#fff', 3) + ''.join(thin(-50 + k * 20, -58, -50 + k * 20, 58, '#9fd0a8', 2) for k in range(1, 5)) + ''.join(thin(-50, -58 + k * 19.3, 50, -58 + k * 19.3, '#9fd0a8', 2) for k in range(1, 6))
def straw(): return thin(-70, 12, 70, -12, INK, 18) + thin(-70, 12, 70, -12, '#e0559a', 11)
def chair(): return rect(-42, -62, 12, 124, '#b98750', 3) + rect(-42, 0, 84, 14, '#b98750', 3) + rect(30, 10, 12, 52, '#b98750', 3)
def magnet(): return path('M-40,-45 L-40,5 A40,40 0 0 0 40,5 L40,-45 L16,-45 L16,5 A16,16 0 0 1 -16,5 L-16,-45Z', BRIGHT) + rect(-40, -45, 24, 20, '#dfe3ea', 0) + rect(16, -45, 24, 20, '#dfe3ea', 0)
def zipbag(inner=''): return rect(-48, -62, 96, 124, '#e6f2fa', 6) + thin(-48, -44, 48, -44, BLU, 9) + inner
def packet(): return rect(-44, -62, 88, 124, '#f6a13a', 4) + L(0, -28, 'cereal', 23) + el(0, 18, 28, 20, '#fff')
def plate(): return el(0, 0, 72, 26, '#fff') + el(0, -2, 48, 14, '#f4f4f4')
def cup(): return path('M-30,45 L-22,-45 L22,-45 L30,45Z', '#fff') + thin(-27, 18, 27, 18, BRIGHT, 7)
def jug(): return path('M-40,-50 L-34,52 L34,52 L40,-50 L52,-58', '#f4fbff') + path('M38,-35 Q72,-30 64,8 Q58,30 35,26') + ''.join(thin(-36, y, -18, y, INK, 3) for y in (-20, 2, 24))
def things(key, title, items):
    n = len(items); rows = [items] if n <= 3 else [items[:(n + 1) // 2], items[(n + 1) // 2:]]; b = H(title)
    for r, row in enumerate(rows):
        y = (300 if len(rows) == 1 else 175 + r * 245)
        for k, (ic, t) in enumerate(row): x = 800 * (k + .5) / len(row); b += g2(ic, x, y, 1.15) + L(x, y + 105, t, 23)
    put(key, b)
mat = rect(-72, -12, 144, 30, PUR, 12); step = poly([(-70, 45), (-70, -5), (70, -5), (70, 45)], '#e9b65c') + thin(-70, 8, 70, 8)
clockic = circ(0, 0, 52, '#fff') + thin(0, 0, 0, -36, INK, 5) + thin(0, 0, 26, 12, INK, 5); towel = rect(-58, -36, 116, 72, '#9ed0c4', 6) + thin(-58, -14, 58, -14, '#fff', 6) + thin(-58, 14, 58, 14, '#fff', 6)
cubes = rect(-58, 0, 34, 34, '#fff', 3) + rect(-16, 0, 34, 34, '#fff', 3) + rect(26, 0, 34, 34, '#fff', 3); pin = rect(-45, -14, 90, 28, '#d9a866', 12) + rect(-72, -6, 26, 12, '#b98750', 5) + rect(46, -6, 26, 12, '#b98750', 5)
mortar = path('M-48,-20 Q-42,48 0,48 Q42,48 48,-20Z', '#a9a9b5') + thin(0, 5, 34, -55, INK, 20) + thin(0, 5, 34, -55, '#c9c9d2', 12); hand = limb([('M0,40 L0,15', 62), ('M-24,10 L-28,-42', 15), ('M-8,5 L-9,-56', 15), ('M9,5 L10,-54', 15), ('M25,10 L28,-38', 15), ('M30,35 L54,8', 17)])
tape = circ(0, 0, 40, '#f4df84') + circ(0, 0, 20, CREAM); flag = thin(-18, 45, -18, -45, INK, 6) + poly([(-15, -45), (40, -24), (-15, -4)], BRIGHT); stack = rect(-55, -5, 110, 58, '#c99a63', 3) + rect(-48, -28, 96, 22, BLU, 3) + rect(-44, -51, 88, 22, '#7ab648', 3); clay = dot(0, 10, 15, INK) + dot(0, 10, 12, '#c9855a')
things('flow.e1', 'What you need', [(phone(), 'phone or clock|with a stopwatch'), (mat, 'mat or folded|blanket'), (step, 'low, firm step'), (notebook(), 'notebook|and pencil'), (grid(), 'squared paper'), (ruler(), 'ruler'), (openbook(), 'picture book')])
things('flow.e2', 'What you need', [(bowl(), 'bowl of warm|water'), (bowl(ice=True), 'cold water with|5 or 6 ice cubes'), (towel, 'clean towel'), (phone(), 'phone or clock|with a stopwatch'), (notebook(), 'notebook|and pencil')])
things('flow.e3', 'What you need', [(g2(glass(), -44, 0, .62) + g2(glass(), 0, 0, .62) + g2(glass(), 44, 0, .62), '3 glasses of|the same size'), (cubes, '3 sugar cubes'), (jug(), 'warm water and|a measuring jug'), (towel, 'clean cloth'), (pin, 'rolling pin'), (mortar, 'mortar or|mixer jar'), (phone(), 'stopwatch')])
things('flow.a1', 'What you need', [(phone(), 'phone or clock|with a stopwatch'), (notebook(), 'notebook|and pencil'), (face(0, 0, 50), 'a partner, if|you can find one')])
things('flow.a3', 'What you need', [(packet(), 'cereal with iron|on the label'), (bowl('#fffdf6', flakes='#fff'), 'plain puffed rice'), (magnet(), 'strong magnet'), (zipbag(), 'zip bag'), (g2(bowl(), -36, 0, .6) + g2(bowl(), 42, 0, .6), '2 clear bowls,|warm water'), (plate(), 'white plate')])
things('flow.a4', 'What you need', [(g2(hand, -38, 0, .8) + g2(hand, 42, 0, .8), 'your two hands'), (clockic, 'a clock'), (notebook(), 'notebook|and pencil')])
things('flow.a5', 'What you need', [(straw(), 'a clean drinking|straw'), (chair(), 'a chair'), (phone(), 'phone or clock|with a stopwatch')])
things('flow.a6', 'What you need', [(phone(), 'phone or clock|with a stopwatch'), (openbook(), 'a calm story'), (book(BRIGHT), 'an exciting story'), (notebook(), 'notebook|and pencil')])
things('flow.p1', 'What you need', [(phone(), 'phone or clock|with a stopwatch'), (notebook(), 'notebook|and pencil'), (ruler(), 'ruler'), (grid(), 'squared paper'), (''.join(g2(face(0, 0, 20, h, False), x, y) for x, y, h in ((-52, 0, INK), (0, -28, '#8d8d99'), (52, 0, INK), (-26, 42, INK), (28, 42, '#8d8d99'))), 'at least 5 people|of different ages')])
things('flow.c1', 'What you need', [(cup(), 'light paper cup'), (straw(), 'drinking straw'), (clay, 'clay, as big|as a marble'), (stack, 'box and books'), (ruler(), 'ruler'), (pencil(), 'pencil'), (tape, 'tape'), (flag, 'small paper flag')])
# ---- steps
def ck(x, y, t, fr, r=58): return (clock(x, y, r, fr) if fr < .99 else circ(x, y, r, '#f6c744') + thin(x, y, x, y - r, INK, 4)) + L(x, y + r + 34, t, 24)
rowsE = [['lying'], ['sitting'], ['standing']] + [[f'{k} min after'] for k in range(5)]
put('setup.e1.0', H('Your results table, still empty') + table(40, 75, [150, 142, 142, 142, 144], 54, ['', 'pulse,|15 sec', 'pulse,|1 min', 'breaths,|15 sec', 'breaths,|1 min'], rowsE, 22).replace('font-size:22px', 'font-size:23px') + L(400, 595, '"min after" is minutes after you stop exercising', 23))
put('setup.e1.3', floor() + rect(210, 462, 380, 36, PUR, 14) + person(400, 468, 1.7, 'mat', 'pulse') + ck(680, 190, 'wait 1 minute', .999))
put('setup.e1.4', floor() + person(360, 500, 1.75, 'stand', 'pulse') + ck(640, 220, 'wait 1 minute', .999))
put('setup.e1.6', floor() + rect(210, 482, 380, 36, PUR, 14) + person(400, 488, 1.5, 'mat', 'pulse') + ''.join(ck(110 + k * 195, 120, f'{k + 1} min', (k + 1) / 5, 50) for k in range(4)))
def empg(k, xs, lo, hi, st, xl, yl, t): put(k, H(t) + axes(110, 130, 640, 360, xs, lo, hi, st, xl, yl))
empg('setup.e1.8', ['0', '1', '2', '3', '4'], 60, 160, 20, 'minutes after you stop', 'beats a minute', 'Your graph, before you put in the dots')
empg('ws.ws-challenge.10', ['0', '1', '2', '3', '4'], 60, 160, 20, 'minutes after exercise', 'beats a minute', 'Put your five dots here')
empg('setup.a2.2', ['', '', '', '', ''], 0, 60, 10, 'write the names here, one under each bar', 'breaths a minute', 'Your bar chart, before you draw the bars')
empg('setup.p1.2', ['youngest', '', '', '', 'oldest'], 0, 160, 20, 'the five people, in order of age', 'beats a minute', 'Your bar chart, before you draw the bars')
put('setup.e2.2', floor(300) + g2(hand, 340, 430, 2.3) + ck(640, 140, '3 minutes', .6, 64))
put('setup.e2.4', floor() + person(330, 490, 1.75, 'stand', 'pit') + ck(630, 200, '2 minutes', .4, 64) + L(630, 390, 'One hand under the|other arm. No rubbing.', 24))
put('setup.e2.5', H('Your times') + table(70, 120, [230, 143, 143, 143], 90, ['hand', 'try 1|(seconds)', 'try 2|(seconds)', 'try 3|(seconds)'], [['warm'], ['room'], ['cold'], ['warmed again']], 25))
gl = ''.join(g2(glass(), 160 + k * 240, 330, 1.8) + L(160 + k * 240, 480, c, 34) for k, c in enumerate('ABC'))
put('setup.e3.3', H('Look at all three, every minute') + gl.replace('#cfeafa', '#cfeafa') + ck(400, 130, '', .999, 52) + L(400, 545, 'Tilt a little. Can you still see sugar at the bottom?'))
put('setup.e3.4', H('Your times') + table(90, 130, [320, 300], 85, ['glass', 'minutes'], [['A  whole lump'], ['B  crushed bits'], ['C  powder']], 27))
def headside(): return limb([('M420,420 L420,560', 110)]) + path('M300,260 C300,120 540,110 545,270 C548,360 500,420 430,430 L350,430 Q322,425 322,385 L318,350 L290,335 Q282,328 292,315 L304,290Z', SKIN) + path('M300,250 C290,100 560,90 556,280 C540,250 500,210 440,205 C380,200 330,205 300,250Z', '#2b2140') + el(455, 310, 22, 32, SKIN) + dot(345, 285, 6)
put('setup.a1.1', H('Place 2: just in front of the ear') + headside() + circ(412, 283, 13, BRIGHT) + thin(425, 278, 585, 215) + L(595, 205, 'put two|fingers here', 25, 'start') + L(620, 348, 'ear', 25, 'start') + thin(480, 322, 612, 340, INK, 3))
put('setup.a1.2', H('Places 3 and 4') + limb([('M360,290 L360,330', 80)]) + path('M150,600 Q160,410 280,385 L440,385 Q560,410 570,600Z', ORG) + face(360, 190, 95) + circ(385, 322, 12, BRIGHT) + thin(397, 320, 560, 255) + L(570, 235, '3: one light finger,|on ONE side only', 24, 'start') + circ(392, 490, 15, BRIGHT) + thin(408, 490, 590, 440) + L(600, 430, '4: your whole|hand, flat', 24, 'start') + L(20, 560, '', 23))
put('setup.a1.3', H('Count, do 20 star jumps, count again') + floor() + person(190, 455, 1.3, 'stand', 'star') + table(400, 170, [150, 110, 110], 80, ['15 seconds', 'wrist', 'neck'], [['before'], ['after']], 24))
cat = el(0, -30, 70, 36, '#e9a04a') + circ(-62, -48, 28, '#e9a04a') + poly([(-84, -66), (-80, -92), (-64, -74)], '#e9a04a') + poly([(-58, -75), (-46, -92), (-40, -66)], '#e9a04a') + path('M68,-30 Q105,-60 88,-85', w=10, col='#c97f2c') + path('M-74,-48 q6,6 12,0 M-58,-48 q6,6 12,0', w=3)
baby = rect(-62, -44, 124, 44, '#f7d6e2', 20) + face(-62, -34, 27, bun=False, look=path('M-68,-20 q6,5 12,0', w=3))
put('setup.a2.0', H('Who takes the most breaths when resting?') + floor() + person(120, 470, 1.25, 'stand', 'down', BLU, bun=False) + person(310, 470, .95) + g2(baby, 510, 480, 1.1) + g2(cat, 690, 480) + ''.join(L(x, y, '?', 54) for x, y in ((120, 138), (310, 210), (510, 380), (690, 360))))
put('setup.a3.0', H('Find the line that says iron') + rect(110, 90, 330, 470, '#f6a13a', 8) + rect(140, 130, 270, 340, '#fff', 4) + ''.join(L(155, 175 + k * 52, t, 25, 'start', BRIGHT if t == 'iron' else INK) for k, t in enumerate(('energy', 'protein', 'sugar', 'salt', 'iron', 'vitamins'))) + ''.join(thin(300, 167 + k * 52, 390, 167 + k * 52, '#9a9aa5', 8) for k in range(6)) + path('M146,350 L404,350 L404,395 L146,395Z', w=5, col=BRIGHT) + g2(magnet(), 610, 300, 2) + L(610, 430, 'a strong magnet') + L(275, 520, 'the back of the packet', 24))
mag = g2(magnet(), 0, 20, .8)
put('setup.a3.2', H('Look closely at the outside of the bag') + g2(plate(), 400, 490, 3.4) + g2(zipbag(mag), 360, 230, 2) + circ(600, 250, 70, 'none') + thin(650, 300, 720, 380, INK, 16) + L(610, 150, 'magnifying glass', 24))
put('setup.a3.3', H('The same test with puffed rice') + g2(bowl('#dfc08a', flakes='#b07a35'), 200, 330, 2.1) + L(200, 480, 'first: cereal') + g2(bowl('#f3ead6', flakes='#fff'), 590, 330, 2.1) + L(590, 480, 'now: puffed rice') + g2(zipbag(mag), 590, 190, 1.05) + L(400, 555, 'Stir for 10 minutes again, then look at the bag.'))
put('setup.a4.0', H('Look at both hands first') + g2(hand, 220, 300, 2.5) + f'<g transform="translate(580 300) scale(-2.5 2.5)">{hand}</g>' + L(400, 260, '?', 70) + L(400, 560, 'Look at the backs, and at your fingertips.'))
put('setup.a4.2', H('Now the other hand goes up') + floor() + person(200, 480, 1.35, 'stand', 'up') + f'<g transform="translate(580 480) scale(-1 1)">{person(0, 0, 1.35, "stand", "up")}</g>' + A(340, 330, 440, 330) + L(200, 545, 'first time') + L(580, 545, 'second time'))
def seat(x, y, s): return g2(rect(-20, -60, 70, 16, '#b98750', 3) + rect(38, -150, 14, 205, '#b98750', 3) + rect(-18, -46, 12, 100, '#b98750', 3), x, y, s)
put('setup.a5.0', H('Count your pulse before you start') + floor() + seat(320, 425, 1.5) + person(320, 425, 1.5, 'chair', 'pulse') + rect(520, 360, 220, 18, '#b98750', 3) + rect(540, 378, 14, 110, '#b98750', 2) + rect(706, 378, 14, 110, '#b98750', 2) + g2(straw(), 630, 342) + L(630, 300, 'straw'))
put('setup.a5.1', H('One minute, with a grown-up beside you') + floor() + seat(300, 425, 1.5) + person(300, 425, 1.5, 'chair', 'nose') + person(590, 485, 1.55, 'stand', 'down', BLU, bun=False))
put('setup.a5.2', H('March on the spot, without the straw') + floor() + f'<g transform="translate(260 480) scale(1.45)">' + limb([('M18,-95 L22,-14', 30), ('M-18,-95 L-52,-70 L-46,-25', 30)], PUR) + '</g>' + person(260, 480, 1.45, 'mat', 'down').replace('translate(260 480)', 'translate(260 364)').replace(limb([('M-15,-14 L-70,-10 L-10,-2', 30), ('M15,-14 L70,-10 L10,0', 30)], PUR), '') + person(480, 480, 1.5, 'stand', 'down', BLU, bun=False) + ck(680, 190, '20 seconds', 1 / 3))
put('setup.a6.0', floor() + rect(110, 462, 340, 36, PUR, 14) + person(280, 468, 1.55, 'mat', 'pulse') + rect(510, 130, 250, 270, '#fff', 6) + ''.join(L(530, 195 + k * 75, f'rest {k + 1}:', 26, 'start') + thin(630, 198 + k * 75, 735, 198 + k * 75, '#9a9aa5', 3) for k in range(3)))
put('setup.g1.3', H('Sort the cards that said "faster"') + ''.join(rect(x + k * 7, 190 - k * 7, 210, 250, '#fff', 12) for x in (110, 450) for k in range(4)) + L(236, 290, 'muscles|working', 29) + L(576, 290, 'another|reason', 29) + L(400, 530, 'Talk about each one. Where does it belong?'))
put('setup.p1.0', H('Five people of different ages') + floor() + person(80, 480, .75, shirt='#7ab648', bun=False) + person(220, 480, 1.05) + person(380, 480, 1.4, shirt=BLU, bun=False) + person(550, 480, 1.35, shirt='#c95a8a') + person(710, 480, 1.3, shirt='#4fa69a', hair='#a5a5ae') + ''.join(L(x, y, '?', 48) for x, y in ((80, 260), (220, 180), (380, 105), (550, 112), (710, 125))))
def lyer(x, y): return limb([(f'M{x + 150},{y - 30} L{x + 330},{y - 22}', 44)], PUR) + el(x + 80, y - 48, 110, 50, ORG) + face(x - 75, y - 44, 42)
put('setup.c1.0', H('How far does your belly move?') + rect(60, 430, 620, 40, PUR, 14) + lyer(220, 430) + limb([('M200,350 L285,318', 22)]) + A(420, 330, 420, 260, BRIGHT, 8) + A(450, 260, 450, 330, BRIGHT, 8) + L(485, 290, 'breathe in: up|breathe out: down', 25, 'start'))
def lever(tilt=0):
    b = rect(20, 480, 440, 36, PUR, 14) + el(215, 420, 115, 62, ORG) + face(70, 428, 42) + g2(cup(), 250, 313, 1.05)
    b += rect(345, 390, 190, 126, '#c99a63', 4) + rect(355, 352, 170, 38, BLU, 3) + rect(355, 314, 170, 38, '#7ab648', 3) + rect(355, 284, 170, 30, '#f6c744', 3)
    return b + circ(370, 272, 12, '#f2a63a') + thin(250, 252, 730, 252, INK, 16) + thin(250, 252, 730, 252, '#e0559a', 9) + dot(256, 248, 16, INK) + dot(256, 248, 13, '#c9855a') + thin(726, 252, 726, 195, INK, 5) + poly([(726, 192), (786, 210), (726, 228)], BRIGHT)
put('setup.c1.1', H('A lever that shows each breath') + lever() + L(150, 195, 'clay on the|short end') + thin(195, 222, 245, 240, INK, 3) + L(370, 150, 'pencil, taped|to the top book') + thin(370, 190, 370, 255, INK, 3) + L(600, 180, 'the straw', 24) + thin(600, 190, 590, 242, INK, 3) + L(560, 440, 'box and books, as high|as the top of the cup', 24, 'start').replace('box and books, as high', 'box and books,').replace('as the top of the cup', 'as high as the cup') + L(400, 570, 'The short end is a quarter of the straw.'))
put('setup.c1.2', H('Count for one minute in two ways') + rect(70, 140, 290, 240, '#fff', 8) + L(215, 190, 'flag', 30) + rect(390, 140, 290, 240, '#fff', 8).replace('x="390"', 'x="380"') + L(525, 190, 'belly', 30) + L(215, 300, '?', 60) + L(525, 300, '?', 60) + ck(400, 470, '1 minute', .999, 50))
fing = limb([('M330,330 L120,330', 62)]) + rect(95, 262, 130, 54, BLU, 14) + rect(95, 344, 130, 54, BLU, 14) + rect(125, 274, 72, 30, '#1f2f3f', 4) + L(161, 298, '98', 24, 'middle', '#8ff0a8')
steth = path('M350,190 Q350,300 400,300 Q450,300 450,190', w=9) + path('M400,300 Q400,400 470,400', w=9) + circ(490, 400, 26, '#c9d3dd') + dot(350, 184, 9) + dot(450, 184, 9)
cuff = rect(580, 220, 160, 90, BLU, 12) + path('M660,310 Q660,370 650,385', w=7) + circ(650, 415, 34, '#fff') + thin(650, 415, 664, 396, BRIGHT, 4)
put('spot.3', H('Three things at a clinic') + fing + steth + cuff + L(165, 480, 'pulse oximeter, a clip|for the finger', 24) + L(420, 480, 'stethoscope', 24) + L(660, 480, 'cuff for|blood pressure', 24))

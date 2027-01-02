"""Pictures for Animals without backbones L3 (sci.animals.invertebrates.L3).
python3 app/build/drawings_py/rw_invertebrates_l3.py <out dir>   writes <slot key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, arrow, ant, INK
from l45_h4 import rect, path, thin, dashed, tube, sc
from l5_two_strands import big
OUT = {}
SKIN, RED, BLUE, LIQ, PINKW, SOIL, SAND, SHELL = '#b97a4b', '#e8593b', '#4aa3df', '#9fd3f2', '#e39a93', '#8a5f3c', '#ecd9a4', '#d79a52'
def put(k, *b): OUT[k] = wrap(''.join(b))
def title(s, y=46): return big(400, y, s, 30)
def col(s, c): return s.replace('stroke:#1f2440', f'stroke:{c}')
def redarrow(x1, y1, x2, y2, c=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); h = 16
    p = [(x2, y2)] + [(x2 - h * 1.3 * math.cos(a + d), y2 - h * 1.3 * math.sin(a + d)) for d in (.5, -.5)]
    return thin(x1, y1, x2 - 10 * math.cos(a), y2 - 10 * math.sin(a), c, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{c}"/>'
def lab(x, y, s, tx, ty, a='middle', size=25):  # label at (x,y) with a thin line to (tx,ty)
    return thin(x + (10 if a == 'end' else -10 if a == 'start' else 0), y - 8 if a != 'middle' else (y + 8 if ty > y else y - 28), tx, ty, INK, 2.5) + big(x, y, s, size, INK, a)
def wormpath(d, w=40, c=PINKW): return tube(d, w, c) + f'<path d="{d}" fill="none" stroke="#b9635c" stroke-width="{w}" stroke-dasharray="3 11"/>'
def worm(x0, x1, y, h, c=PINKW, n=14, prof=None):  # a straight worm, front to the right; prof: list of (x, half height)
    prof = prof or [(x0, h * .25), (x0 + 12, h * .45), (x0 + 30, h / 2), (x1 - 40, h / 2), (x1 - 14, h * .36), (x1, h * .16)]
    b = poly([(x, y - v) for x, v in prof] + [(x, y + v) for x, v in reversed(prof)], c)
    def hh(x):
        for (a, u), (e, v) in zip(prof, prof[1:]):
            if a <= x <= e: return u + (v - u) * (x - a) / max(e - a, 1)
        return 0
    return b + ''.join(thin(x, y - hh(x) + 3, x, y + hh(x) - 3, '#b9635c', 2.5) for x in [prof[0][0] + (prof[-1][0] - prof[0][0]) * k / n for k in range(1, n)])
def person(x, y, s=1, shirt='#f28c28', hair='bun', lh=(-60, -20), rh=(60, -20), sit=False, trousers='#4b5fa8', face='', skin=SKIN, skirt=None, hc='#241b2e'):
    b = ''
    if sit: b += tube('M-20,-10 L-62,20 L10,34', 24, trousers) + tube('M20,-10 L62,20 L-10,34', 24, trousers)
    elif skirt: b += tube('M-16,60 L-16,96', 14, skin) + tube('M16,60 L16,96', 14, skin) + path('M-32,-30 L32,-30 L58,70 L-58,70Z', skirt)
    else: b += tube('M-16,-10 L-16,80', 24, trousers) + tube('M16,-10 L16,80', 24, trousers)
    b += rect(-34, -112, 68, 108, shirt, 20)
    for (hx, hy), sx in ((lh, -30), (rh, 30)): b += tube(f'M{sx},-94 Q{(sx+hx)/2+(8 if sx>0 else -8)},{(hy-94)/2+12} {hx},{hy}', 15, skin) + circ(hx, hy, 11, skin)
    b += rect(-10, -128, 20, 22, skin, 4)
    if hair == 'bun': b += circ(30, -178, 15, hc)
    if hair == 'plait': b += tube('M-28,-150 L-44,-96', 12, hc)
    b += circ(0, -156, 36, skin) + f'<path d="M-37,-158 A37,37 0 0 1 37,-158 Q0,-182 -37,-158Z" fill="{hc}" stroke="{INK}" stroke-width="3"/>'
    b += dot(-13, -152, 4) + dot(13, -152, 4) + (face or path('M-10,-136 Q0,-128 10,-136', 'none', 3))
    return sc(b, x, y, s)
def spider(s=1):  # top view, head to the left; returns drawing and leg tips
    b, tips = '', []
    for sg in (-1, 1):
        for x, kx, tx in ((-34, -70, -112), (-26, -38, -52), (-16, 4, 22), (-8, 40, 84)):
            b += line([(x, sg * 12), (kx, sg * 66), (tx, sg * 104)], 5); tips.append((tx * s, sg * 104 * s))
    return sc(b + el(48, 0, 52, 40, '#7b6a5a') + el(-24, 0, 30, 25, '#5b4a3e') + dot(-44, -8, 4, '#fff') + dot(-44, 8, 4, '#fff'), 0, 0, s), tips
def crab(c='#e8593b', leg=None, extra='', dash=False, eyes=True):
    leg = leg or c; b = ''
    for sg in (-1, 1):
        for k in range(4): b += tube(f'M{sg*52},{4+k*9} L{sg*(98-k*4)},{-8+k*18} L{sg*(112-k*8)},{34+k*16}', 7, leg)
        b += tube(f'M{sg*44},-20 L{sg*78},-52 L{sg*62},-84', 11, leg) + path(f'M{sg*62},-84 C{sg*96},-96 {sg*90},-136 {sg*60},-140 L{sg*64},-116 L{sg*44},-130 C{sg*36},-104 {sg*44},-88 {sg*62},-84Z', leg)
        if eyes: b += thin(sg * 14, -34, sg * 16, -52, INK, 4) + circ(sg * 16, -56, 7, '#fff') + dot(sg * 16, -56, 3)
    return b + el(0, 0, 66, 40, c) + extra
def crabtips(): return [(sg * (112 - k * 8), 34 + k * 16) for sg in (-1, 1) for k in range(4)] + [(-60, -140), (60, -140)]
def centi(n=10, p=1, c='#f0a04b'):
    b = ''
    for k in range(n):
        for sg in (-1, 1):
            for q in range(p): b += line([(k * 24 + q * 9, sg * 10), (k * 24 - 4 + q * 9, sg * 34), (k * 24 + 6 + q * 9, sg * 50)], 4)
    b += line([(-22, -8), (-54, -26)], 4) + line([(-22, 8), (-54, 26)], 4)
    return b + ''.join(circ(k * 24, 0, 15, c) for k in range(n - 1, -1, -1)) + circ(-14, 0, 16, '#c9702a')
def snail(s=1, new=False, foot='#d8b48a'):
    b = path('M-120,70 Q-60,46 40,50 Q96,52 112,10 Q124,-12 142,0 Q156,20 138,52 Q124,78 80,80 L-110,80Z', foot)
    b += line([(128, 0), (118, -38)], 5) + line([(142, 2), (150, -36)], 5) + dot(118, -40, 6) + dot(150, -38, 6)
    P = []
    for k in range(200):
        t = k / 199 * 5.2 * math.pi; q = 3.2 * math.exp(.17 * t); a = t + 1.05 * math.pi; P.append((q * math.cos(a), -26 + q * math.sin(a), q * .62 + 2, q * .45 * math.cos(a), -26 + q * .45 * math.sin(a)))
    b += ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q+4:.1f}" fill="{INK}"/>' for x, y, q, _, _ in P)
    b += ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}" fill="{"#fff3c9" if new and k > 190 else SHELL}"/>' for k, (x, y, q, _, _) in sorted(enumerate(P), key=lambda z: z[0] <= 190))
    b += f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for *_, u, v in P[20:])}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    return sc(b, 0, 0, s)
def star(cx, cy, R, r, f, n=5, rot=-90):
    p = []
    for k in range(n * 2):
        a = math.radians(rot + 180 / n * k); q = R if k % 2 == 0 else r; p.append((round(cx + q * math.cos(a)), round(cy + q * math.sin(a))))
    return f'<polygon points="{" ".join(f"{x},{y}" for x, y in p)}" fill="{f}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
def jelly(s=1, c='#d9c4f0', tent=True):
    b = ''.join(f'<path d="M{x},10 q18,40 0,80 t4,{80+abs(x)//3}" fill="none" stroke="#9b78c9" stroke-width="6" stroke-linecap="round"/>' for x in range(-80, 90, 26)) if tent else ''
    return sc(b + path('M-100,14 C-100,-110 100,-110 100,14 Q75,0 50,14 Q25,0 0,14 Q-25,0 -50,14 Q-75,0 -100,14Z', c), 0, 0, s)
def fish(s=1, f='#e0a64a'): return sc(poly([(60, 0), (100, -34), (100, 34)], f) + el(0, 0, 70, 32, f) + circ(-42, -8, 7, '#fff') + dot(-43, -8, 3), 0, 0, s)
def bottle(x, y, s=1, fill=None, cap=True, lvl=-70):  # bottom middle at (x,y)
    b = path('M-46,0 L-46,-150 Q-46,-186 -18,-200 L-18,-222 L18,-222 L18,-200 Q46,-186 46,-150 L46,0Z', fill or '#eef7fc')
    if not fill: b += thin(-30, -140, -30, -20, '#fff', 5)
    b += rect(-22, -244, 44, 24, '#2f6fb5', 5) if cap else el(0, -222, 18, 5, '#dcebf3')
    return sc(b, x, y, s)
def lying(x, y, cap=True, f='#eef7fc'):  # bottle seen from the cap end, lying down; bottom at y
    return circ(x, y - 40, 40, f) + circ(x, y - 40, 16, '#2f6fb5' if cap else '#dcebf3')
def books(x, y, n=5, w=170, cs=('#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#9b78c9')): return ''.join(rect(x - w / 2 + (k % 2) * 6, y - 24 * (k + 1), w, 24, cs[k % 5], 4) for k in range(n))
def ruler(x, y, h, top, n): return rect(x, y - h, 40, h, '#f6d98a', 3) + ''.join(thin(x, y - h * k / n, x + 14, y - h * k / n, INK, 2.5) for k in range(1, n)) + big(x + 20, y - h - 10, top, 23)
def hand(x, y, rot=0, s=1): return g(tube('M0,0 L90,0', 34, SKIN) + rect(-46, -28, 60, 56, SKIN, 18) + ''.join(rect(-82, -26 + k * 14, 46, 13, SKIN, 6) for k in range(4)) + g(rect(-50, -8, 44, 14, SKIN, 7), 0, -30, 1, -28), x, y, s, rot)
def pencil(x, y, rot=-45, L=130): return g(rect(0, -8, L, 16, '#f6c744', 2) + poly([(0, -8), (-22, 0), (0, 8)], '#f3dcb8') + rect(L - 4, -8, 14, 16, '#f4a6b8', 3), x, y, 1, rot)
def paper(x, y, w, h): return rect(x, y, w, h, '#fffdf6', 4)
def bars(k, labels, unit):  # squared paper with an empty chart
    b = paper(90, 70, 620, 470) + ''.join(thin(x, 90, x, 440, '#cfe0ea', 2) for x in range(190, 700, 30)) + ''.join(thin(190, y, 680, y, '#cfe0ea', 2) for y in range(110, 440, 30))
    b += thin(190, 90, 190, 440, INK, 5) + thin(190, 440, 680, 440, INK, 5) + ''.join(big(178, 448 - 60 * n, str(n * 2), 24, INK, 'end') for n in range(6))
    w = 490 / len(labels)
    for i, l in enumerate(labels):
        ls = l.split('|')
        for j, t in enumerate(ls): b += big(190 + w * (i + .5), 474 + j * 28, t, 24)
    put(k, b, g(big(0, 0, unit, 25), 122, 270, 1, -90), pencil(620, 300, -50))
def three(k):
    b = person(400, 420, 1.15, sit=True, lh=(-30, -14), rh=(30, -14)) + paper(358, 388, 84, 56)
    for x, y, s in ((40, 60, 'I think'), (300, 40, 'I saw'), (560, 60, 'because')): b += rect(x, y, 200, 120, '#fff', 22) + big(x + 100, y + 42, s, 28) + dashed([(x + 30, y + 74), (x + 170, y + 74)], '#8f8f98') + dashed([(x + 30, y + 98), (x + 140, y + 98)], '#8f8f98')
    put(k, rect(-10, 470, 820, 140, '#e9d3a6', 0), b, dot(235, 205, 7), dot(268, 226, 5), dot(565, 205, 7), dot(532, 226, 5), dot(400, 182, 7), dot(400, 204, 5))
def boxes(k, labels, extra=''):
    n = len(labels); w = (700 - 20 * (n - 1)) / n; b = ''
    for i, l in enumerate(labels):
        x = 50 + i * (w + 20); b += paper(x, 150, w, 300)
        for j, t in enumerate(l.split('|')): b += big(x + w / 2, 100 + j * 30, t, 27)
    put(k, b, extra, pencil(620, 540, -20))
def table(y=430): return rect(-10, y, 820, 200, '#dcb27a', 0)
def qm(x, y, r=28): return circ(x, y, r, '#f6c744') + big(x, y + 11, '?', 32)
def card(x, y, s, w=170, h=110): return rect(x, y, w, h, '#fff', 10) + big(x + w / 2, y + h / 2 + 9, s, 25)

# ---- opening and cards
put('hook', rect(-10, 240, 820, 380, SOIL, 0), ''.join(dot((k * 137) % 800, 265 + (k * 89) % 320, 3 + k % 5, '#6f4a2d') for k in range(70)),
    path('M120,240 Q150,250 190,330 L290,430 L270,450 L150,330 Q120,280 90,240Z', '#5a3c25', 1), wormpath('M40,200 Q120,190 160,290 T270,425', 42), big(150, 150, 'earthworm: no bones', 28),
    sc(tube('M60,-170 L60,-20', 74, SKIN) + rect(28, -60, 66, 60, SKIN, 20) + rect(28, -14, 26, 130, SKIN, 13) + rect(33, 86, 16, 24, '#f3d3b4', 8), 520, 200), big(600, 420, 'your finger: bones inside', 28).replace('fill:#1f2440', 'fill:#fff6e0'), qm(330, 330, 34))
b = title('Four bones of a backbone, seen from the side')
b += tube('M300,70 L300,560', 30, '#f6d34a')
for k in range(4): y = 90 + k * 115; b += rect(360, y, 130, 84, '#f4ecd8', 18) + (rect(372, y + 88, 106, 24, '#bcd7e6', 10) if k < 3 else '') + rect(326, y + 24, 36, 22, '#f4ecd8', 6) + path(f'M274,{y+16} L274,{y+50} L190,{y+84} L170,{y+70}Z', '#f4ecd8')
put('expl.0.0', b, lab(520, 140, 'one vertebra', 490, 132, 'start'), lab(520, 260, 'soft pad between', 478, 190, 'start'), big(530, 290, 'two bones', 25, INK, 'start'), lab(520, 430, 'spinal cord in', 318, 445, 'start'), big(520, 460, 'the tunnel', 25, INK, 'start'), big(80, 330, 'bump you', 25), big(80, 360, 'can feel', 25), thin(110, 304, 168, 288, INK, 2.5), big(60, 110, 'back', 25), big(700, 110, 'front', 25))
b = title('100 kinds of animals')
for k in range(100): b += rect(60 + (k % 10) * 44, 80 + (k // 10) * 48, 38, 42, BLUE if k < 5 else '#f2a552', 4)
put('expl.1', b, rect(540, 110, 38, 42, BLUE, 4), big(592, 128, '5 kinds with', 26, INK, 'start'), big(592, 160, 'a backbone', 26, INK, 'start'), rect(540, 280, 38, 42, '#f2a552', 4), big(592, 298, '95 kinds', 26, INK, 'start'), big(592, 330, 'without one', 26, INK, 'start'))
def px(n): return n / 1500 * 700
put('expl.1.0', title('About 15 lakh named kinds of animals'), rect(50, 220, px(1000), 120, '#f2a552', 0), rect(50 + px(1000), 220, px(430), 120, '#f7cf8d', 0), rect(50 + px(1430), 220, px(70), 120, BLUE, 0),
    big(50 + px(500), 270, 'insects', 32), big(50 + px(500), 312, '10 lakh', 30), big(50 + px(1215), 270, 'others', 28), big(50 + px(1215), 312, '4 lakh 30,000', 25), thin(734, 342, 690, 420, INK, 3), big(600, 450, 'with a backbone: 70,000', 27), thin(617, 160, 617, 216, INK, 3), big(560, 110, 'spiders, crabs, snails,', 25), big(560, 142, 'worms, starfish and more', 25))
b = bottle(190, 480, 1.5, LIQ) + big(190, 540, 'bottle full of water', 27) + lab(300, 120, 'cap', 226, 130, 'start')
for x1, y1, x2, y2 in ((170, 330, 128, 330), (210, 330, 252, 330), (170, 420, 128, 420), (210, 420, 252, 420)): b += redarrow(x1, y1, x2, y2)
b += worm(380, 750, 330, 110, LIQ, 16)
for x in (460, 560, 660): b += redarrow(x, 315, x, 284) + redarrow(x, 345, x, 376)
put('expl.2', title('Liquid that can\'t get out pushes back'), b, big(565, 440, 'earthworm full of liquid', 27), lab(560, 220, 'skin and muscle hold it in', 500, 274), big(560, 540, 'red arrows: liquid pushing out', 25, RED))
OUT['term.7'] = OUT['expl.2']
b = title('The cut end of an earthworm') + circ(300, 320, 220, '#c9766e') + circ(300, 320, 204, '#e8a39c') + circ(300, 320, 150, LIQ) + circ(300, 320, 62, '#c79a5f') + circ(300, 320, 34, '#6f4a2d')
put('expl.2.0', b, lab(560, 150, 'thin, wet skin', 462, 176, 'start'), lab(560, 250, 'muscle, all round', 474, 280, 'start'), lab(560, 350, 'liquid', 420, 340, 'start'), lab(560, 450, 'food pipe with', 350, 350, 'start'), big(560, 482, 'soil in it', 25, INK, 'start'))
b = title('Dots: tiny particles, drawn huge')
b += rect(60, 110, 310, 350, '#fff', 10) + rect(430, 110, 310, 350, '#fff', 10)
for r in range(10):
    for c in range(9): b += circ(86 + c * 32 + (r % 2) * 7, 136 + r * 33, 14, BLUE).replace('class="o"', f'stroke="{INK}" stroke-width="2"')
for x, y in ((480, 160), (600, 140), (690, 210), (530, 270), (640, 310), (470, 380), (580, 420), (700, 410)): b += circ(x, y, 14, '#f6c744')
put('expl.2.1', b, big(215, 505, 'water: close together', 28), big(585, 505, 'air: big gaps', 28))
b = title('The same part of a worm') + worm(120, 680, 190, 60, LIQ, 14)
for x in (230, 340, 450, 560): b += redarrow(x, 118, x, 154) + redarrow(x, 262, x, 226)
b += big(400, 306, 'ring muscles squeeze: long and thin', 28) + worm(275, 525, 430, 90, LIQ, 14) + redarrow(170, 430, 255, 430) + redarrow(630, 430, 545, 430) + big(400, 528, 'long muscles pull: short and fat', 28) + big(400, 568, 'There is the same amount of liquid in both.', 24)
put('expl.3', b)
S = [('start', [(150, 8), (170, 24), (430, 24), (450, 8)], 0), ('the front gets long and thin', [(150, 8), (170, 24), (330, 24), (370, 13), (570, 13), (585, 5)], 0), ('the front gets fat and holds on', [(150, 8), (170, 20), (300, 13), (430, 13), (460, 30), (560, 30), (585, 8)], 1), ('the back is pulled up', [(285, 8), (305, 24), (565, 24), (585, 8)], 0)]
b = ''
for i, (t, p, br) in enumerate(S):
    y = 96 + i * 136; b += f'<rect x="0" y="{y+34}" width="800" height="16" fill="{SOIL}"/>' + big(40, y - 42, f'{i+1}  {t}', 26, INK, 'start') + worm(0, 0, y, 0, PINKW, 18, p)
    if br: b += ''.join(thin(x, y + 28, x - 8, y + 42, INK, 4) for x in range(465, 565, 14)) + lab(620, y + 4, 'bristles grip', 562, y + 34, 'start')
put('expl.3.0', b, dashed([(450, 70), (450, 560)], RED, 4))
put('expl.4.0', title('A snail\'s shell grows at the opening'), sc(snail(1, True), 390, 360, 2.1), lab(120, 130, 'oldest part', 386, 304), lab(640, 150, 'new strip of shell', 530, 412), big(400, 585, 'The mantle is the soft edge just inside the new strip.', 25))
def leg(x, kind):
    b = ''
    if kind: 
        for y0, y1 in ((110, 285), (315, 490)): b += rect(x - 70, y0, 140, y1 - y0, '#6fa8d6', 14) + rect(x - 48, y0 + 14, 96, y1 - y0 - 28, '#f4a6b8', 10)
        b += path(f'M{x-56},285 q-10,15 0,30 M{x+56},285 q10,15 0,30', 'none', 5) + path(f'M{x-24},200 Q{x-30},300 {x-20},400 L{x+4},400 Q{x-4},300 {x},200Z', '#d9667e')
    else:
        b += rect(x - 92, 110, 184, 380, '#d9a27a', 50) + rect(x - 74, 122, 148, 356, '#f4a6b8', 44) + rect(x - 24, 122, 48, 170, '#6fa8d6', 18) + rect(x - 24, 308, 48, 170, '#6fa8d6', 18)
    return b
put('expl.5.0', title('Where is the hard part?'), leg(200, 0), leg(560, 1), big(200, 540, 'a person\'s leg', 28), big(560, 540, 'a crab\'s leg', 28), lab(330, 200, 'bone', 222, 210, 'start'), lab(330, 400, 'muscle', 262, 400, 'start'), lab(660, 180, 'armour', 626, 200, 'start'), lab(660, 300, 'joint', 620, 300, 'start'), lab(660, 420, 'muscle', 600, 420, 'start'))
def panel(x, y, n, t, body, s=1): return rect(x, y, 375, 282, '#fff', 12) + sc(body, x + 188, y + 142, s * .84) + big(x + 188, y + 272, f'{n}  {t}', 24)
p1 = crab() + f'<ellipse cx="0" cy="0" rx="54" ry="29" fill="#f8c9bd" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/>'
p2 = crab('#e8593b', extra=path('M-56,16 Q0,34 56,16 Q0,44 -56,16Z', '#f8c9bd'))
p3 = sc(crab('#f3e6d0', eyes=False), -72, -4, .85) + sc(crab('#f8c9bd'), 74, 14, .85) + redarrow(-18, 84, 34, 84)
p4 = crab('#f0a08e') + redarrow(0, -72, 0, -108) + redarrow(-70, -14, -104, -30, RED, 5) + redarrow(70, -14, 104, -30, RED, 5)
put('expl.6', panel(15, 12, 1, 'new soft covering inside', p1), panel(410, 12, 2, 'old armour splits', p2), panel(15, 306, 3, 'crab backs out', p3), panel(410, 306, 4, 'swells up, then hardens', p4, 1.08))
def num(x, y, n): return big(x, y + 9, str(n), 26, RED)
b = rect(15, 12, 375, 282, '#fff', 12) + sc(ant(), 210, 130, .8)
for i, (x, y) in enumerate([(-78, -82), (-30, -82), (25, -82), (-78, 82), (-30, 82), (25, 82)]): b += num(210 + x * .8, 130 + y * .8 + (-18 if y < 0 else 20), i + 1)
b += big(202, 276, 'ant: 6 legs, 3 body parts', 25) + rect(410, 12, 375, 282, '#fff', 12)
sp, tips = spider(.72); b += g(sp, 598, 130)
for i, (x, y) in enumerate(tips): b += num(598 + x, 130 + y + (-18 if y < 0 else 20), i + 1)
b += big(598, 276, 'spider: 8 legs, 2 body parts', 25) + rect(15, 306, 375, 282, '#fff', 12) + sc(crab(), 202, 446, .9)
for i, (x, y) in enumerate(crabtips()): b += num(202 + (x * .9 + (-24 if x < 0 else 24) if i < 8 else x * 2.05), 446 + (y * .9 + (i % 4 - 1.5) * 13 if i < 8 else -84), i + 1)
b += big(202, 572, 'crab: 10 legs', 25) + rect(410, 306, 375, 282, '#fff', 12) + sc(centi(), 490, 424, 1) + big(598, 536, 'centipede: many legs,', 25) + big(598, 566, 'one pair on each ring', 25)
put('expl.7', b)
b = rect(0, 0, 400, 600, '#bfe3f5', 0) + g(jelly(.95), 200, 230) + ''.join(redarrow(x, 560, x, 505) for x in (90, 200, 310)) + big(200, 60, 'in the sea', 30) + big(200, 110, 'round and spread out', 25)
b += rect(400, 420, 410, 190, SAND, 0) + path('M470,424 Q480,384 600,384 Q720,384 735,424 Q600,436 470,424Z', '#d9c4f0') + ''.join(f'<path d="M{x},426 q30,14 60,4" fill="none" stroke="#9b78c9" stroke-width="6"/>' for x in (450, 560, 690)) + big(600, 60, 'on the beach', 30) + big(600, 110, 'flat on the sand', 25)
put('expl.8', b, big(200, 478, 'water pushes up', 25, RED), big(600, 520, 'never touch', 27))
b = title('Inside a starfish') + star(330, 340, 250, 100, '#ef8f4b')
b += ''.join(el(330 + dx, y, 11, 8, '#fff').replace('class="o"', f'stroke="{INK}" stroke-width="2.5"') for i, y in enumerate(range(140, 300, 22)) for dx in [(j - (min(i // 2 + 1, 5) - 1) / 2) * 26 for j in range(min(i // 2 + 1, 5))])
put('expl.8.0', b, lab(540, 160, 'small hard plates', 352, 200, 'start'), lab(560, 320, 'skin', 480, 330, 'start'))
def tip(x, y, d, s): return g(d, x, y - 44) + big(x, y + 26, s, 24)
T = tube('M400,585 L400,470', 16, '#8a6a45') + tube('M400,520 Q120,500 90,330', 12, '#8a6a45') + tube('M400,470 Q300,420 300,350', 12, '#8a6a45') + tube('M400,470 Q600,420 600,350', 12, '#8a6a45')
for x0, xs in ((300, (165, 255, 345, 436)), (600, (540, 645, 745))): T += ''.join(tube(f'M{x0},350 Q{x0},300 {x},210', 9, '#8a6a45') for x in xs)
put('expl.9', T, tip(80, 282, g(jelly(.34), 0, -22), 'jellyfish'), tip(160, 170, sc(snail(), 0, 0, .28), 'snail'), tip(255, 170, worm(-34, 34, 0, 18, PINKW, 8), 'worm'), tip(345, 170, sc(ant(), 8, 0, .23), 'ant'), tip(440, 170, sc(crab(), 0, 0, .3), 'crab'), tip(540, 170, star(0, 0, 38, 16, '#ef8f4b'), 'starfish'), tip(645, 170, fish(.42), 'fish'), tip(745, 170, sc(person(0, 0, 1, lh=(-50, -30), rh=(50, -30)), 0, 20, .34), 'you'),
    lab(560, 560, 'the first animals', 412, 570, 'start'), big(70, 60, 'The later two branches split, the closer the cousins are.', 23, INK, 'start'))
def ants(y, h, L, stop):
    b = f'<rect x="0" y="{y}" width="800" height="14" fill="{SAND}"/>' + path(f'M500,{y} Q520,{y-34} 560,{y-36} Q600,{y-34} 620,{y}Z', '#c9a466') + el(560, y - 30, 14, 6, '#4a3525')
    b += dashed([(130, y - 110), (stop - 70, y - 110)], RED, 4) + redarrow(stop - 72, y - 110, stop - 48, y - 110)
    a = ''.join(line([(stop + dx, y - h - 12), (stop + dx + e, y - h + 2), (stop + dx + e, y)], 4) for dx, e in ((-16, -18), (0, 0), (14, 18)))
    if h > 30: a += ''.join(thin(stop + dx, y - 30, stop + dx, y, '#c98a3a', 8) for dx in (-34, 0, 32))
    a += el(stop - 34, y - h - 14, 24, 13, '#6b4a3a') + el(stop, y - h - 14, 15, 9, '#6b4a3a') + circ(stop + 26, y - h - 16, 12, '#6b4a3a') + line([(stop + 32, y - h - 24), (stop + 48, y - h - 38)], 3)
    return b + a
put('expl.10.0', big(400, 46, 'Walking back from the food to the nest', 29), ants(270, 18, 0, 470), ants(520, 48, 0, 700), rect(60, 232, 34, 34, '#f6e3b0', 4), rect(60, 482, 34, 34, '#f6e3b0', 4), big(78, 306, 'food', 24), big(78, 556, 'food', 24), big(560, 306, 'nest', 24), big(560, 556, 'nest', 24), big(290, 120, 'normal legs: stops at the nest', 26), big(290, 370, 'on stilts: walks past the nest', 26))
b = star(330, 320, 270, 105, '#f3b27a')
for k in range(5):
    a = math.radians(-90 + 72 * k); c, s = math.cos(a), math.sin(a)
    for q in range(60, 235, 20): b += ''.join(dot(330 + q * c - o * s, 320 + q * s + o * c, 6, '#c9592b') for o in (-15, 15))
    b += thin(330 + 42 * c, 320 + 42 * s, 330 + 246 * c, 320 + 246 * s, '#f2c200', 7) + circ(330 + 252 * c, 320 + 252 * s, 8, '#1f2440')
put('expl.11.0', b, circ(330, 320, 42, 'none').replace('class="o"', 'stroke="#f2c200" stroke-width="8"'), circ(330, 320, 20, '#7a2f2a'), lab(600, 90, 'eye at the tip', 342, 66, 'start'), lab(620, 340, 'tube feet', 482, 290, 'start'), lab(580, 430, 'ring of nerves', 366, 346, 'start'), lab(570, 490, 'mouth', 338, 332, 'start'), lab(600, 180, 'nerve in the arm', 500, 262, 'start'))
def stingcell(x, fired):
    b = rect(x - 110, 250, 220, 240, '#d9c4f0', 30) + el(x, 370, 62, 84, '#fff')
    b += path(f'M{x},290 C{x+60},320 {x-60},340 {x},360 C{x+60},380 {x-60},400 {x},420', 'none', 6, RED) if not fired else path(f'M{x},290 L{x},250 Q{x+14},200 {x-6},160 L{x},100', 'none', 6, RED) + poly([(x - 12, 106), (x, 74), (x + 12, 106)], RED)
    return b + thin(x - 40, 250, x - 50, 224, INK, 5)
put('expl.12.0', stingcell(210, 0), stingcell(570, 1), rect(440, 60, 270, 60, '#c9d8e0', 20), big(400, 40, 'One stinging cell, drawn huge', 29), stingcell(570, 1) if 0 else path('M570,160 L570,92', 'none', 6, RED), big(210, 540, 'before: thread coiled up', 26), big(580, 540, 'after: thread shot out', 26), thin(655, 148, 640, 122, INK, 2.5), big(690, 172, 'skin of a', 24), big(690, 202, 'small fish', 24), lab(330, 330, 'thread', 236, 330, 'start'), big(30, 196, 'hair that feels a touch', 24, INK, 'start'), thin(170, 210, 164, 222, INK, 3))
OUT['term.16'] = OUT['expl.12.0']
def dragon(x, y, w, c='#b7a9c9', bc='#6a5b4a'):
    s = w / 200
    return sc(''.join(el(sg * 52, dy, 48, 11, c, sg * r) for sg in (-1, 1) for dy, r in ((-8, -6), (14, 8))) + rect(-6, -18, 12, 92, bc, 6) + el(0, -4, 11, 20, bc) + circ(0, -30, 11, bc), x, y, s)
b = title('Drawn to the same scale') + dragon(400, 200, 640) + dragon(400, 480, 91.4, '#9fd3f2', '#2f7a5f') + big(600, 130 - 30, 'long ago: 70 cm', 27) + big(640, 480, 'today: 10 cm', 27, INK, 'middle') + rect(80, 528, 640, 34, '#f6d98a', 2) + ''.join(thin(80 + 91.43 * k, 528, 80 + 91.43 * k, 540, INK, 3) + big(80 + 91.43 * k + (0 if k else 0), 588, str(k * 10), 23) for k in range(8)) + big(758, 588, 'cm', 23)
put('expl.13', b)
def tubes(x, y, w, h, n):
    b = rect(x, y - h / 2, w, h, '#e7c9a0', h / 2)
    for k in range(n): q = x + w * (k + 1) / (n + 1); b += dot(q, y + h / 2, 8) + f'<path d="M{q},{y+h/2} L{q},{y-h*.3} M{q},{y} l{h*.12},{-h*.2} M{q},{y+h*.1} l{-h*.12},{-h*.2}" stroke="{BLUE}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return b
put('expl.13.0', title('How air gets inside an insect'), tubes(60, 190, 220, 70, 4), tubes(230, 400, 520, 250, 4), big(200, 130, 'small body: short tubes', 25), big(490, 570, 'big body: long tubes', 25), lab(440, 200, 'holes where air goes in', 246, 224, 'start'), big(30, 480, 'breathing', 25, INK, 'start'), big(30, 510, 'tube', 25, INK, 'start'), thin(152, 470, 330, 440, INK, 2.5))
def tx(m): return 70 + (600 - m) / 600 * 660
b = title('600 million years of animals') + thin(70, 400, 730, 400, INK, 8) + ''.join(thin(tx(m), 390, tx(m), 412, INK, 4) + big(tx(m), 446, 'today' if m == 0 else str(m), 24) for m in range(600, -1, -100)) + big(400, 490, 'million years ago', 25)
for m, y, s in ((560, 120, 'first animals, all soft'), (540, 180, 'first shells and armour'), (520, 240, 'first backbones'), (230, 300, 'first dinosaurs')): b += thin(tx(m), y + 4, tx(m), 396, INK, 3) + dot(tx(m), 400, 9, RED) + big(tx(m) + 10, y + 10, s, 26, INK, 'start')
put('expl.15', b, dot(730, 400, 9, RED), big(725, 360, 'you', 26))
b = ''
for x in (180, 300, 420, 540): b += sc(path('M-26,-20 L-32,64 Q0,84 32,64 L26,-20Z', '#b99b76') + ''.join(thin(d, 70, d - 4, 90, INK, 4) for d in (-18, 0, 18)), x + 50, 372)
b += path('M110,330 C100,200 220,170 380,170 C560,170 680,200 690,300 C700,380 600,400 400,400 C240,400 120,410 110,330Z', '#d9bd95') + ''.join(path(f'M{x},{176+abs(x-390)//14} Q{x+24},290 {x},{396}', 'none', 3) for x in (230, 350, 470, 590))
for x in (160, 290, 420, 550): b += sc(path('M-30,-20 L-36,70 Q0,92 36,70 L30,-20Z', '#d9bd95') + ''.join(thin(d, 76, d - 5, 98, INK, 4) for d in (-20, 0, 20)), x, 390)
put('expl.16', b, dot(645, 262, 8), circ(690, 306, 14, '#a9805a'), big(400, 60, 'Tardigrade, drawn about 1,000 times bigger', 28), lab(140, 130, '8 stubby legs,', 160, 380) if 0 else big(400, 550, '8 stubby legs with claws, 4 on each side', 27), lab(700, 180, 'eye', 650, 254), lab(740, 380, 'mouth', 700, 318))
def tree(x, t, first, second):
    b = rect(x, 80, 370, 420, '#fff', 12) + big(x + 185, 130, t, 28) + tube(f'M{x+185},480 L{x+185},400 L{x+70},260', 9, '#8a6a45') + tube(f'M{x+185},400 L{x+230},330 L{x+170},240', 9, '#8a6a45') + tube(f'M{x+230},330 L{x+300},240', 9, '#8a6a45')
    for dx, y, t in ((64, 248, first), (160, 228, second), (300, 228, 'all other|animals')):
        for k, q in enumerate(reversed(t.split('|'))): b += big(x + dx, y - 30 * k, q, 24)
    return b
put('expl.17', title('Two ideas about the family tree'), tree(20, 'Sponges first', 'sponges', 'comb|jellies'), tree(410, 'Comb jellies first', 'comb|jellies', 'sponges'), big(400, 550, 'The lowest branch split off first.', 26))
# ---- flashcards
b = ''.join(rect(260, 120 + k * 100, 200, 74, '#f0b35a' if k == 1 else '#f4ecd8', 22) + rect(236, 138 + k * 100, 40, 30, '#f0b35a' if k == 1 else '#f4ecd8', 8) + (rect(280, 196 + k * 100, 160, 22, '#bcd7e6', 9) if k < 3 else '') for k in range(4))
put('term.1', b, lab(540, 250, 'one vertebra', 462, 256, 'start', 28), big(360, 570, 'four vertebrae in a row', 28))
b = ''.join(rect(20 + k * 258, 80, 244, 400, '#fff', 12) for k in range(3))
b += sc(person(0, 0, 1, lh=(-64, -24), rh=(64, -24)), 142, 360, 1.3) + ''.join(rect(136, 226 + k * 17, 13, 13, '#fff', 4) for k in range(7)) + thin(120, 232, 164, 232, '#fff', 6) + thin(118, 250, 166, 250, '#fff', 6) + ''.join(thin(x, 360, x, 460, '#fff', 7) for x in (119, 165)) + sc(crab(), 400, 300, .95) + worm(560, 774, 290, 62, LIQ, 12)
put('term.4', b, big(142, 530, 'bones inside', 27), big(400, 530, 'armour outside', 27), big(660, 530, 'liquid inside', 27))
put('term.14', rect(0, 0, 800, 600, '#bfe3f5', 0), g(jelly(1.7), 330, 250), lab(590, 180, 'bell', 490, 200, 'start', 28), lab(590, 400, 'tentacles', 480, 400, 'start', 28))
# ---- covers
sp, _ = spider(.8)
put('flow.a2', title('Who belongs to which group?'), paper(60, 90, 210, 300), paper(295, 90, 210, 300), paper(530, 90, 210, 300), sc(ant(), 172, 240, .55), g(sp, 400, 240), sc(crab(), 635, 260, .75), ''.join(rect(x, 420, 210, 90, '#fff', 14) + big(x + 105, 478, '?', 44) for x in (60, 295, 530)))
put('flow.a3', rect(120, 250, 560, 22, '#d5ebf5', 6), g(snail(1.1), 400, 170), books(190, 480, 8, 150), books(610, 480, 8, 150), table(480), sc(person(0, 0, 1), 0, 0, .01) if 0 else '', redarrow(400, 400, 400, 300), big(400, 550, 'What is under here?', 28))
ARM = tube('M-20,300 L560,300', 70, SKIN) + circ(585, 300, 46, SKIN) + rect(600, 262, 76, 20, SKIN, 10) + rect(610, 286, 78, 20, SKIN, 10) + rect(606, 310, 72, 20, SKIN, 10)
put('flow.a5', ARM, rect(190, 240, 260, 120, '#fffdf6', 10), rect(190, 290, 260, 22, '#f6e08a', 2), lab(320, 180, 'paper armour', 320, 238, 'middle', 28), rect(500, 430, 200, 80, '#4aa3df', 14), thin(510, 470, 690, 470, INK, 3), big(600, 555, 'folded towel', 27), big(200, 480, 'What if the', 28), big(200, 514, 'arm grows?', 28))
TOOLS = rect(70, 380, 190, 120, '#c9a06a', 4) + big(165, 448, 'card', 27) + paper(300, 370, 130, 140) + big(365, 448, 'paper', 27) + circ(510, 440, 42, '#f6e08a') + circ(510, 440, 20, '#fff6e0') + big(510, 515, 'tape', 25) + path('M600,420 q40,-40 70,0 t70,10 q-20,50 -70,30 t-60,20', 'none', 5, '#8a6a45') + big(670, 515, 'string', 25)
put('flow.c1', sc(ARM, 60, 20, .8), big(360, 120, 'How could armour for this arm get bigger?', 28), qm(300, 180, 30), TOOLS)
# ---- game 1
def mats(y=330): return rect(60, y, 320, 190, '#c5e8b7', 10) + big(220, y + 40, 'BACKBONE', 30) + rect(420, y, 320, 190, '#f9cf93', 10) + big(580, y + 40, 'NO BACKBONE', 30)
put('setup.g1.0', mats(200), ''.join(rect(350 + k * 3, 440 - k * 3, 100, 130, '#fff', 8) for k in range(5)), big(412, 490, 'animal', 23), big(412, 518, 'name', 23), lab(600, 500, 'pile of 30 cards', 466, 500, 'start'))
put('setup.g1.1', mats(380), person(400, 268, 1.2, lh=(-60, 0), rh=(90, -70)), rect(450, 110, 170, 110, '#fff', 8), big(535, 176, 'Earthworm', 26), qm(220, 500), qm(580, 500))
put('setup.g1.2', mats(380), person(400, 268, 1.2, '#4aa3df', 'plait', lh=(-90, -70), rh=(60, 0)), rect(180, 110, 170, 110, '#fff', 8), big(265, 176, 'Starfish', 26), qm(220, 500), qm(580, 500))
put('setup.g1.3', mats(70), ''.join(rect(a + k * 10, 130 + k * 4, 80, 110, '#fff', 6) for a in (170, 530) for k in range(3)), paper(200, 300, 400, 250), big(400, 346, 'Tally sheet', 28), big(230, 418, 'BACKBONE', 26, INK, 'start'), rect(480, 380, 90, 56, '#fff', 6), big(230, 498, 'NO BACKBONE', 26, INK, 'start'), rect(480, 460, 90, 56, '#fff', 6), pencil(590, 430, -40))
three('setup.g1.4')
# ---- game 2
N = ['Ant', 'Honeybee', 'Mosquito', 'Spider', 'Scorpion', 'Crab', 'Prawn', 'Woodlouse', 'Centipede', 'Millipede', 'Earthworm', 'Snail']
put('setup.g2.0', title('12 cards, all face up'), ''.join(card(40 + (k % 4) * 184, 90 + (k // 4) * 156, n, 168, 136) for k, n in enumerate(N)))
put('setup.g2.1', big(400, 50, '“Do they have a shell?”  “No.”', 30), ''.join(rect(40 + (k % 4) * 184, 90 + (k // 4) * 156, 168, 136, '#3fa89c', 10) + circ(124 + (k % 4) * 184, 158 + (k // 4) * 156, 24, '#7fd0c6') if n in ('Crab', 'Prawn', 'Snail') else card(40 + (k % 4) * 184, 90 + (k // 4) * 156, n, 168, 136) for k, n in enumerate(N)))
put('setup.g2.2', table(440), person(170, 400, 1.35, '#4aa3df', 'short', lh=(-40, -20), rh=(56, -40)), rect(214, 318, 70, 60, '#fff', 4), person(500, 400, 1.35, '#f4a6b8', 'bun', lh=(-60, -10), rh=(40, -10)), person(680, 400, 1.35, '#7ab648', 'short', lh=(-40, -10), rh=(50, -10)), qm(500, 98), qm(680, 98), big(250, 120, 'secret name', 26), ''.join(rect(400 + k * 64, 480, 54, 74, '#fff', 5) for k in range(5)))
put('setup.g2.3', table(440), person(200, 420, 1.4, '#f28c28', 'bun', lh=(-60, 0), rh=(60, -60)), person(600, 420, 1.4, '#7ab648', 'short', lh=(-60, -60), rh=(60, 0)), rect(290, 70, 220, 110, '#fff', 30), big(400, 138, 'Which one?', 30), ''.join(rect(290 + k * 56, 490, 48, 66, '#fff', 5) for k in range(4)))
# ---- Water Bones
three_pairs = ''.join(bottle(x, 440, 1, f, c) for x, f, c in ((100, None, 0), (210, None, 0), (345, None, 1), (455, None, 1), (590, LIQ, 1), (700, LIQ, 1)))
put('setup.e1.1', table(440), three_pairs, qm(155, 130, 34), qm(400, 130, 34), qm(645, 130, 34), big(155, 500, 'open, empty', 26), big(400, 500, 'air, cap on', 26), big(645, 500, 'water, cap on', 26))
def rig(y=460, cap=True, f='#eef7fc'): return table(y) + lying(300, y, cap, f) + lying(500, y, cap, f) + rect(196, y - 50, 60, 50, '#e8593b', 4) + rect(544, y - 50, 60, 50, '#7ab648', 4) + rect(200, y - 104, 400, 24, '#c98f4f', 4)
put('setup.e1.2', rig(), ruler(110, 460, 250, '10 cm', 10), dashed([(150, 356), (200, 356)], RED, 4), books(700, 460, 5, 130), big(700, 320, '5 books', 26), big(700, 510, 'wait here', 25), lab(400, 250, 'board across two bottles', 400, 354), big(150, 150, 'read the height here', 25, RED), thin(170, 162, 172, 346, RED, 3))
put('setup.e1.3', rig(), ruler(60, 460, 250, '10 cm', 10), rect(640, 330, 110, 16, '#a9794a', 4), rect(736, 190, 16, 270, '#a9794a', 4), rect(646, 340, 14, 120, '#a9794a', 2), big(696, 510, 'steady chair', 26), big(400, 510, 'caps on', 26), big(400, 180, 'Sit down gently here,', 27), big(400, 214, 'both hands on the chair', 27), redarrow(400, 240, 400, 340))
put('setup.e1.4', bottle(240, 440, 1.5), bottle(570, 440, 1.5, LIQ), hand(152, 320, 180, .8), hand(328, 320, 0, .8), big(240, 500, 'full of air', 28), big(570, 500, 'full of water', 28), big(405, 560, 'Squeeze one, then the other.', 27))
b = path('M60,480 L740,480 L700,580 L100,580Z', '#c9d2da') + el(400, 482, 330, 22, '#e8eef2') + path('M330,480 L330,250 Q330,200 374,182 L374,130 L426,130 L426,182 Q470,200 470,250 L470,480Z', '#eef7fc') + path('M332,478 L332,250 Q332,202 376,184 L424,184 Q468,202 468,250 L468,478Z', LIQ, 1) + thin(368, 184, 432, 184, RED, 6)
put('setup.e1.5', b, hand(312, 350, 180, .85), hand(488, 350, 0, .85), lab(520, 130, 'pen line', 434, 182, 'start', 28), big(400, 555, 'sink', 27), big(150, 130, 'no cap', 27), thin(200, 126, 370, 130, INK, 2.5))
bars('setup.e1.6', ['open', 'air,|cap on', 'water,|cap on'], 'board went down (cm)')
three('setup.e1.7')
# ---- Armour Tubes
def shapes(y=400, s=1):
    sq = poly([(-50, 0), (-50, -210), (20, -210), (20, 0)], '#fffdf6') + poly([(20, 0), (20, -210), (50, -232), (50, -24)], '#dcd6c4') + poly([(-50, -210), (-20, -232), (50, -232), (20, -210)], '#a9a392')
    zz = ''.join(poly([(-66 + k * 22, 0 if k % 2 else -20), (-66 + k * 22, -210 if k % 2 else -230), (-44 + k * 22, -230 if k % 2 else -210), (-44 + k * 22, -20 if k % 2 else 0)], '#fffdf6' if k % 2 else '#dcd6c4') for k in range(6))
    return sc(path('M-46,-210 L-46,0 Q0,18 46,0 L46,-210Z', '#fffdf6') + el(0, -210, 46, 13, '#a9a392'), 160, y, s) + sc(sq, 400, y, s) + sc(zz, 640, y, s)
put('setup.e2.1', table(440), shapes(460), qm(160, 170, 34), qm(400, 170, 34), qm(640, 170, 34), big(160, 540, 'round', 27), big(400, 540, 'square', 27), big(640, 540, 'zigzag', 27))
def tb(x, y): return path(f'M{x-46},{y-210} L{x-46},{y} Q{x},{y+18} {x+46},{y} L{x+46},{y-210}Z', '#fffdf6')
put('setup.e2.2', rect(-10, 440, 820, 200, '#e9d3a6', 0), tb(300, 440), tb(190, 510), tb(410, 510), poly([(120, 308), (200, 220), (400, 220), (480, 308)], '#d9a762'), rect(120, 306, 360, 18, '#c98f4f', 3), books(650, 510, 6, 160), big(650, 556, 'books, one by one', 25), redarrow(560, 350, 380, 250), big(330, 190, 'gently, in the middle', 25))
bars('setup.e2.3', ['round', 'square', 'zigzag'], 'books held'); three('setup.e2.4')
# ---- Suckers
def sucker(x, y, s=1): return sc(circ(0, 0, 44, '#e8593b') + circ(0, 0, 28, '#f28b74') + path('M0,-8 L0,22 Q0,38 14,34', 'none', 7, '#8f8f98'), x, y, s)
TILE = rect(0, 0, 800, 600, '#e6f2f4', 0) + ''.join(thin(x, 0, x, 600, '#b9d3db', 3) for x in range(100, 800, 100)) + ''.join(thin(0, y, 800, y, '#b9d3db', 3) for y in range(100, 600, 100))
put('setup.e3.1', TILE, sucker(140, 200, .8), ''.join(sucker(x, 200, .8) for x in (350, 440)), ''.join(sucker(x, y, .8) for x in (620, 710) for y in (155, 245)), ''.join(rect(x, 340, 150, 90, '#fff', 12) + big(x + 75, 402, '?', 44) for x in (65, 320, 590)), big(400, 500, 'How many cups?', 30))
bars('setup.e3.3', ['1 sucker', '2 suckers', '4 suckers'], 'cups of rice held'); three('setup.e3.4')
# ---- Backbone Census
put('setup.a1.1', person(400, 420, 1.35, lh=(-60, -10), rh=(28, -126)), rect(60, 180, 230, 130, '#c5e8b7', 14), big(175, 254, 'BACKBONE', 28), rect(510, 180, 250, 130, '#f9cf93', 14), big(635, 254, 'NO BACKBONE', 28), qm(400, 90, 34), big(400, 575, 'Which will have more kinds?', 28))
put('setup.a1.2', paper(250, 90, 500, 430), thin(500, 90, 500, 520, INK, 4), thin(250, 160, 750, 160, INK, 4), big(375, 136, 'BACKBONE', 27), big(625, 136, 'NO BACKBONE', 27), g(rect(0, -24, 120, 48, '#4a4f66', 10) + poly([(120, -24), (165, -42), (165, 42), (120, 24)], '#f6c744'), 40, 250), big(120, 340, 'torch', 27), pencil(70, 440, -20, 120), big(130, 490, 'pencil', 27))
bars('setup.a1.4', ['BACKBONE', 'NO BACKBONE'], 'number of kinds'); three('setup.a1.5')
# ---- Leg Count Key
def key(x, y, n=5, w=330):
    return paper(x, y, w, 76 * n + 30) + ''.join(big(x + 30, y + 62 + 76 * k, str(k + 1), 30) + thin(x + 64, y + 58 + 76 * k, x + w - 150, y + 58 + 76 * k, '#8f8f98', 4) + big(x + w - 110, y + 62 + 76 * k, 'yes', 24) + big(x + w - 46, y + 62 + 76 * k, 'no', 24) for k in range(n))
put('setup.a2.0', key(200, 80, 5, 400), pencil(620, 380, -40), big(400, 550, 'Copy all 5 questions.', 28))
put('setup.a2.1', key(400, 90, 5, 350), rect(50, 120, 270, 230, '#fff', 12), sc(ant(), 195, 220, .6), big(185, 330, 'Ant', 28), redarrow(330, 230, 392, 150), big(185, 420, 'Start at 1.', 30))
put('setup.a2.2', rect(50, 100, 330, 330, '#fff', 14), rect(420, 100, 330, 330, '#fff', 14), sc(ant(), 225, 240, .8), g(spider(.9)[0], 585, 240), big(215, 405, 'ant', 29), big(585, 405, 'house spider', 29), circ(400, 490, 44, '#e6f2f4'), tube('M432,522 L476,566', 12, '#8a6a45'), big(200, 510, 'What is different?', 28))
def woodlouse():
    b = ''.join(line([(-54 + k * 18, sg * 20), (-60 + k * 20, sg * 52)], 4) for k in range(7) for sg in (-1, 1)) + line([(-70, -10), (-100, -26)], 4) + line([(-70, 10), (-100, 26)], 4) + el(0, 0, 78, 36, '#9aa0ab')
    return b + ''.join(path(f'M{x},-{int(34*math.sqrt(max(0,1-(x/78)**2)))} Q{x+12},0 {x},{int(34*math.sqrt(max(0,1-(x/78)**2)))}', 'none', 3) for x in range(-50, 70, 17))
put('setup.a2.3', key(40, 60, 5, 380), rect(40, 484, 380, 80, '#fff3c9', 6), big(70, 534, '6', 30), dashed([(104, 530), (390, 530)], INK, 4), pencil(400, 500, -40), sc(woodlouse(), 600, 240, 1.5), big(600, 370, 'woodlouse, 14 legs', 27), qm(600, 110, 32))
# ---- Snail
put('setup.a3.3', rect(-10, 420, 820, 200, '#9fbf7a', 0), poly([(520, 250), (740, 250), (700, 440), (560, 440)], '#c9702a'), rect(506, 226, 248, 34, '#c9702a', 6), ''.join(el(630 + dx, 170 - abs(dx) * .3, 22, 54, '#5fae4a', dx * .6) for dx in (-60, -20, 20, 60)), g(snail(.8), 330, 372), hand(390, 262, -50, .9), big(260, 510, 'Back where you found them.', 27).replace('x="260"', 'x="300"'), big(180, 100, 'Then wash your hands', 27), big(180, 134, 'with soap.', 27))
put('setup.a3.4', paper(110, 70, 580, 440), path('M180,300 Q200,210 400,210 Q600,210 620,300 Q600,390 400,390 Q200,390 180,300Z', '#f0dcc0'), big(400, 130, 'the foot, from underneath', 28), big(400, 462, 'What did you see here?', 27), pencil(600, 430, -40))
# ---- Jellyfish in a Bottle
def bagjelly(x, y, s=1): return sc(''.join(f'<path d="M{d},30 q8,60 {d*.4},150" fill="none" stroke="#7fa9c4" stroke-width="7" stroke-linecap="round"/>' for d in range(-28, 32, 8)) + circ(0, 0, 32, '#eaf6fb') + rect(-22, 26, 44, 9, RED, 4), x, y, s)
put('setup.a4.1', table(480), sc(bottle(0, 0, 1.55, LIQ, False), 540, 480), rect(650, 440, 66, 38, '#2f6fb5', 6), big(690, 530, 'cap', 27), g(bagjelly(0, 0, .8), 200, 300, 1, 180), path('M240,180 Q400,60 530,118', 'none', 6, RED), redarrow(510, 112, 534, 126), big(200, 400, 'tentacles first', 27), big(540, 530, 'bottle of water', 27))
put('setup.a4.2', path('M60,480 L740,480 L700,580 L100,580Z', '#c9d2da'), el(400, 482, 330, 22, '#e8eef2'), sc(bottle(0, 0, 1.5, LIQ, False), 330, 480), g(hand(0, 0, 0, .9), 470, 110, 1, -30), circ(330, 200, 20, '#eaf6fb'), redarrow(330, 140, 330, 60), qm(620, 300, 40), big(400, 555, 'over the sink', 27))
boxes('setup.a4.3', ['in water', 'in air'])
# ---- Moult
put('setup.a5.2', ARM, path('M170,250 Q300,200 430,250 L460,420 Q300,470 140,420Z', '#fffdf6'), big(300, 350, 'new, wider paper', 27), circ(640, 470, 46, '#f6e08a'), circ(640, 470, 22, '#fff6e0'), big(640, 550, 'tape: wait 1 minute', 26), big(300, 150, 'still soft', 28))
boxes('setup.a5.3', ['1  first', '2  next', '3  last'])
# ---- Web
def web(x, y, R, n=12, sp=6): return ''.join(thin(x, y, x + R * math.cos(2 * math.pi * k / n), y + R * math.sin(2 * math.pi * k / n), '#5d6475', 3) for k in range(n)) + f'<polyline points="{" ".join(f"{x+(18+(R*.86-18)*k/(n*sp))*math.cos(2*math.pi*k/n):.0f},{y+(18+(R*.86-18)*k/(n*sp))*math.sin(2*math.pi*k/n):.0f}" for k in range(n*sp+1))}" fill="none" stroke="#9aa3b5" stroke-width="2.5"/>'
put('setup.a6.2', web(310, 310, 250, 14), lab(600, 150, 'spoke', 500, 220, 'start', 28), lab(600, 330, 'thread that', 514, 356, 'start', 28), big(600, 362, 'goes round', 28, INK, 'start'), big(600, 500, 'How many', 28, INK, 'start'), big(600, 534, 'spokes?', 28, INK, 'start'))
put('setup.a6.3', paper(140, 60, 520, 440), dot(400, 280, 8), big(400, 330, 'start in the middle', 26), pencil(560, 250, -40), big(400, 555, 'First the spokes, then the thread round.', 27))
put('setup.a7.0', paper(60, 50, 480, 440), circ(300, 270, 180, '#fff6d8'), circ(300, 270, 36, '#fffdf6'), ''.join(circ(300 + 180 * math.sin(2 * math.pi * k / 5), 270 - 180 * math.cos(2 * math.pi * k / 5), 12, RED) for k in range(5)), poly([(590, 250), (750, 250), (725, 480), (615, 480)], '#c9d2da'), el(670, 250, 80, 18, '#e8eef2'), big(670, 530, 'tumbler', 27), big(300, 540, '5 dots, evenly round the edge', 27))
put('setup.a7.2', star(360, 320, 240, 95, '#ffdf86').replace('360,80', '360,225'), rect(326, 220, 68, 20, '#e8c25a', 3), lab(560, 130, 'one arm folded back', 380, 222, 'middle', 27), qm(360, 130, 32))
# ---- Wormery
def strip(x, y, w, h):
    b, q = '', y + h
    while q > y + 60:
        b += f'<rect x="{x}" y="{q-60}" width="{w}" height="60" fill="#6b4a30"/>'; q -= 60
        if q > y + 40: b += f'<rect x="{x}" y="{q-30}" width="{w}" height="30" fill="{SAND}"/>'; q -= 30
    return b + path(f'M{x},{y-50} L{x},{y+h} L{x+w},{y+h} L{x+w},{y-50}', 'none'), q
s0, q0 = strip(280, 130, 240, 360)
put('setup.p1.0', table(490), s0, ''.join(el(320 + k * 42, q0 - 10 - (k % 2) * 8, 32, 11, c, k * 15 - 20) for k, c in enumerate(('#a9793a', '#8a5f2c', '#b98a3a', '#7a5a2c'))), lab(590, 110, 'dead leaves', 480, q0 - 10, 'start'), lab(590, 410, 'soil, 4 cm', 520, 460, 'start'), lab(590, 350, 'sand, 2 cm', 520, 415, 'start'), big(590, 250, 'and so on', 25, INK, 'start'))
put('setup.p1.2', table(490), sc(s0, 20, 0, 1), rect(470, 180, 170, 290, '#2a2f45', 18), rect(484, 204, 142, 236, '#fffdf6', 4), sc(s0, 488, 210, .48) if 0 else sc(s0, 420, 180, .33), hand(660, 360, 0, 1), big(260, 560, 'every stripe in the photo', 27))
b = paper(330, 80, 430, 250)
for k in range(14): x, y = 365 + (k % 7) * 60, 160 + (k // 7) * 100; b += (circ(x, y - 9, 28, '#ffe08a') if k + 1 in (3, 7, 10) else '') + big(x, y, str(k + 1), 27)
put('setup.p1.3', table(490), rect(90, 130, 190, 360, '#4b3f63', 12), ''.join(thin(x, 140, x - 4, 480, '#35294a', 4) for x in (130, 180, 230)), big(185, 540, 'dark cloth', 26), b, big(545, 116, 'day', 25), sc(bottle(0, 0, .55, LIQ, True), 560, 490), big(560, 540, 'water spray', 26))
put('setup.p1.4', ''.join(rect(22 + k * 154, 180, 140, 230, '#fff', 6) + rect(34 + k * 154, 194, 116, 170, '#e6e2d6', 2) + big(92 + k * 154, 396, f'day {n}', 25) for k, n in enumerate((1, 3, 7, 10, 14))), big(400, 110, 'Your photos in a row', 30), big(400, 490, 'What changed?', 30))
# ---- challenges
def prawn(): return ''.join(path(f'M{-60+k*26},{-20+k*k*3} q34,-10 30,34 l-26,10Z', '#f0a08e') for k in range(6)) + path('M-60,-22 Q-120,-30 -140,0 Q-110,24 -52,24Z', '#e88a74') + dot(-112, -8, 6) + ''.join(line([(-100 + k * 14, 18), (-108 + k * 14, 54)], 4) for k in range(5)) + line([(-136, -6), (-190, -50)], 3) + line([(-136, 0), (-196, -20)], 3) + poly([(96, 70), (128, 100), (88, 110)], '#e88a74')
put('setup.c1.0', ''.join(rect(20 + k * 258, 110, 244, 300, '#fff', 12) for k in range(3)), sc(crab(), 142, 280, .9), sc(prawn(), 430, 240, .78), sc(woodlouse(), 658, 260, 1.15), big(142, 460, 'crab', 28), big(400, 460, 'prawn', 28), big(658, 460, 'woodlouse', 28), big(400, 60, 'How is their armour put together?', 29))
boxes('setup.c1.1', ['Idea 1', 'Idea 2'])
put('setup.c1.2', sc(ARM, 60, 20, .8), big(360, 130, 'Try it on your arm again and again.', 28), TOOLS)
put('setup.c1.3', sc(ARM, 60, -10, .8), rect(90, 400, 200, 80, '#4aa3df', 14), thin(100, 440, 280, 440, INK, 3), big(190, 530, 'folded cloth', 27), tube('M400,450 Q520,380 720,450', 16, '#f6d98a'), big(570, 530, 'measuring tape', 27), big(400, 110, 'How big around is it now, and with the cloth?', 27), qm(300, 160, 28) if 0 else '')
put('setup.c1.4', paper(130, 70, 540, 430), ''.join(rect(170, 120 + k * 120, 60, 60, '#fff', 6) + big(260, 160 + k * 120, t, 30, INK, 'start') for k, t in enumerate(('covers the arm', 'the elbow bends', 'gets 2 cm bigger'))), pencil(600, 470, -40))
put('setup.c2.0', rect(-10, 330, 820, 300, SOIL, 0), wormpath('M190,340 Q300,300 400,340 T600,330', 40), circ(420, 290, 120, 'none'), tube('M510,372 L610,470', 18, '#c9a06a'), big(400, 90, 'What does a real earthworm do?', 30), qm(640, 200, 34))
boxes('setup.c2.1', ['How does it get|longer and shorter?', 'What stops it|sliding back?'])
put('setup.c2.2', rect(-10, -10, 820, 620, '#dcb27a', 0), rect(50, 120, 700, 70, '#f6e7a8', 4), ''.join(thin(70 + k * 22, 120, 70 + k * 22, 146 if k % 5 == 0 else 134, INK, 2.5) for k in range(31)), ''.join(big(70 + k * 110, 178, str(k * 5), 25) for k in range(7)), dashed([(70, 190), (70, 300)], RED, 4), big(90, 260, 'start: front end at 0', 27, INK, 'start'), big(730, 226, 'cm', 25), paper(60, 380, 150, 90), big(135, 434, 'paper', 26), tube('M270,390 L390,460', 14, '#7ab648'), big(330, 510, 'straw', 26), path('M450,430 q30,-50 60,0 t60,0', 'none', 5, RED), big(510, 510, 'thread', 26), circ(660, 425, 40, '#f6e08a'), circ(660, 425, 18, '#dcb27a'), big(660, 510, 'tape', 26))
put('setup.c2.3', table(400), el(400, 440, 260, 70, '#fff'), el(400, 434, 200, 48, '#f4f6fa'), ''.join(poly([(330 + k * 14, 412), (344 + k * 14, 412), (338 + k * 14, 448), (326 + k * 14, 448)], '#fffdf6') for k in range(9)), path('M400,210 C420,250 424,262 424,276 A24,24 0 0 1 376,276 C376,262 380,250 400,210Z', BLUE), redarrow(400, 320, 400, 385), lab(600, 300, 'paper cover, pushed', 600, 302).replace('<line x1="600"', '<line opacity="0" x1="600"'), thin(540, 340, 452, 410, INK, 2.5), big(600, 330, 'together', 25), big(180, 250, 'one drop of water', 27))
# ---- story: Messina in Sicily, about 1832
FAIR = '#e2b48c'
SEA = rect(0, 0, 800, 330, '#cfe6ee', 0) + rect(0, 250, 800, 120, '#6fb0bf', 0) + ''.join(rect(x, 200 - h, 60, h + 50, c, 2) for x, h, c in ((20, 40, '#f0d2a4'), (84, 70, '#e8b98a'), (148, 30, '#f5e2bd'), (660, 60, '#f0d2a4'), (724, 30, '#e8b98a')))
ROCK = path('M0,360 Q120,330 240,372 Q420,340 560,380 Q700,350 800,372 L800,600 L0,600Z', '#8d8578') + ''.join(el(x, y, 50, 14, '#6f8f4a') for x, y in ((90, 380), (330, 392), (700, 394), (520, 560), (160, 540)))
TANK = rect(330, 380, 210, 130, '#e9f6fa', 4) + rect(336, 414, 198, 92, '#9ed3e0', 2) + star(400, 480, 24, 10, '#ef8f4b') + circ(480, 480, 18, '#4b3f63') + ''.join(thin(480, 480, 480 + 28 * math.cos(a / 4), 480 + 28 * math.sin(a / 4), '#4b3f63', 3) for a in range(25))
put('story.2', SEA, ROCK, person(230, 440, 1.5, '#8a4f6d', 'bun', lh=(-40, -10), rh=(84, -40), skirt='#8a4f6d', skin=FAIR, hc='#5b3a24'), TANK, person(650, 470, 1.15, '#f5efe0', 'plait', lh=(-58, -6), rh=(50, -10), skirt='#4f7a9a', skin=FAIR, hc='#3a2618'), rect(560, 450, 50, 46, '#b98a4f', 4), path('M562,450 Q585,420 608,450', 'none', 4))
put('story.4', SEA, ROCK, g(person(0, 0, 1.25, '#f5efe0', 'plait', lh=(-70, -130), rh=(76, -120), skirt='#4f7a9a', skin=FAIR, hc='#3a2618', face=circ(0, -134, 7, '#7a2f2a')), 300, 400, 1, 20), g(rect(-34, -40, 68, 76, '#b98a4f', 4) + path('M-34,-40 Q0,-84 34,-40', 'none', 4), 480, 250, 1, 110), path('M520,270 Q580,300 590,400 Q560,360 510,300Z', '#9ed3e0'), g(path('M0,-44 C50,-44 62,10 26,36 C-10,58 -52,30 -40,-6 C-32,-30 -6,-26 -4,-6', '#fff9ee', 5), 600, 430, .9))
put('story.6', rect(0, 0, 800, 600, '#ead9bd', 0), rect(520, 190, 250, 18, '#8a5f3c', 2), g(path('M0,-44 C50,-44 62,10 26,36 C-10,58 -52,30 -40,-6 C-32,-30 -6,-26 -4,-6', '#fff9ee', 5), 640, 148, .9), rect(560, 60, 1, 1, '#ead9bd', 0) if 0 else '', rect(60, 90, 170, 170, '#9ed3e0', 4), thin(145, 90, 145, 260, INK, 5), thin(60, 175, 230, 175, INK, 5), person(360, 470, 1.6, '#3d5a5a', 'bun', lh=(-76, -50), rh=(70, 0), skirt='#3a3f55', skin=FAIR, hc='#c9c6c0'), path('M430,470 Q560,420 700,520 L700,590 L380,590Z', '#f3ead2'), ''.join(thin(400 + k * 30, 590, 470 + k * 26, 470, '#8f8671', 2.5) for k in range(9)) + ''.join(thin(400, 585 - k * 24, 690, 575 - k * 16, '#8f8671', 2.5) for k in range(5)))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in OUT.items(): open(f'{sys.argv[1]}/{k}.svg', 'w').write(v)
    print(len(OUT), 'drawings')

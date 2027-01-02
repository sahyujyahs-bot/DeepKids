"""The pictures of sci.body.energy-from-food.L5: opening, cards, a few flashcards, every step, things needed, one worksheet.
python3 app/build/drawings_py/rw_energy_from_food_L5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: dark = carbon, red = oxygen, white = hydrogen, orange wavy = heat, yellow pill = ATP."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
WHITE, CAR, OXY, STEEL, WAT, SKIN, HAIR, BEAN, WOOD = '#ffffff', '#4a4f5c', '#e2574c', '#cfd5de', '#8fcdf0', '#b5764a', '#2b2233', '#8d3b2b', '#c9a06a'
HEAT, GOLD, PINK, GRN, BLUE, FAT, LIV, MUS, BOD, BRA, KID_, LAC = '#e8602c', '#f5c842', '#f3b0c8', '#7fbf5a', '#2f6fb5', '#f8e08a', '#9c4a34', '#d9534f', '#f0d3bb', '#f2a6b8', '#a8443c', '#8f6fc0'

def save(key, title, body, foot=''):
    t = big(400, 50, title, 32 if len(title) < 40 else 27) if title else ''
    f = big(400, 576, foot, 25 if len(foot) < 56 else 23) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap('<rect width="800" height="600" fill="#fff6e0"/>' + body + t + f))
def lab(x, y, s, a='middle', size=25, col=INK): return ''.join(big(x, y + k * size * 1.18, t, size, col, a) for k, t in enumerate(s.split('|')))
def col_(c): return f'stroke="{c}"'
def seg(x1, y1, x2, y2, w=5, c=INK): return line([(x1, y1), (x2, y2)], w, col_(c))
def arr(x1, y1, x2, y2, c=INK, w=6):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; h = 10 + w * 1.6; bx, by = x2 - ux * h, y2 - uy * h
    return seg(x1, y1, bx, by, w, c) + f'<polygon points="{x2:.1f},{y2:.1f} {bx - uy * h * .6:.1f},{by + ux * h * .6:.1f} {bx + uy * h * .6:.1f},{by - ux * h * .6:.1f}" fill="{c}"/>'
def lead(x1, y1, x2, y2): return seg(x1, y1, x2, y2, 3) + dot(x2, y2, 5)
def heat(x, y, L=60, n=3, rot=0, gap=20):  # wavy heat lines going up from x, y
    return f'<g transform="rotate({rot} {x} {y})">' + ''.join(path(f'M{x + (k - (n - 1) / 2) * gap},{y} q-9,-{L / 4} 0,-{L / 2} q9,-{L / 4} 0,-{L / 2}', 'none', 5, HEAT) for k in range(n)) + '</g>'
def turn(b, x, y, r): return f'<g transform="rotate({r} {x} {y})">{b}</g>'

# ---- molecules
def atom(x, y, r, c): return circ(round(x, 1), round(y, 1), round(r, 1), c)
def co2(x, y, s=1): return atom(x - 20 * s, y, 13 * s, OXY) + atom(x + 20 * s, y, 13 * s, OXY) + atom(x, y, 14 * s, CAR)
def h2o(x, y, s=1): return atom(x - 14 * s, y + 11 * s, 9 * s, WHITE) + atom(x + 14 * s, y + 11 * s, 9 * s, WHITE) + atom(x, y, 14 * s, OXY)
def o2(x, y, s=1): return atom(x - 11 * s, y, 13 * s, OXY) + atom(x + 11 * s, y, 13 * s, OXY)
def glucose(x, y, s=1):
    P = lambda a, r, ox=0, oy=0: (x + (r * math.cos(math.radians(a)) + ox) * s, y + (r * math.sin(math.radians(a)) + oy) * s)
    L, A = [], []; R = 62; ring = [(-30, OXY)] + [(a, CAR) for a in (30, 90, 150, 210, 270)]
    for k, (a, c) in enumerate(ring): L.append((P(a, R), P(ring[(k + 1) % 6][0], R))); A.append((*P(a, R), 15, c))
    for a in (30, 90, 150, 210):
        L += [(P(a, R), P(a - 17, 112)), (P(a - 17, 112), P(a - 19, 146)), (P(a, R), P(a + 24, 106))]
        A += [(*P(a - 17, 112), 15, OXY), (*P(a - 19, 146), 10, WHITE), (*P(a + 24, 106), 10, WHITE)]
    c6, o6 = P(282, 122), P(297, 160)
    L += [(P(270, R), P(246, 104)), (P(270, R), c6), (c6, o6), (o6, P(308, 176)), (c6, P(268, 142)), (c6, P(281, 162))]
    A += [(*P(246, 104), 10, WHITE), (*c6, 15, CAR), (*o6, 15, OXY), (*P(308, 176), 10, WHITE), (*P(268, 146), 10, WHITE), (*P(281, 166), 10, WHITE)]
    return ''.join(seg(*p, *q_, 5 * s) for p, q_ in L) + ''.join(atom(a, b, r * s, c) for a, b, r, c in A)
def key3(x, y, s=24): return atom(x, y, 14, CAR) + lab(x + 24, y + 8, 'carbon', 'start', s) + atom(x + 150, y, 14, OXY) + lab(x + 174, y + 8, 'oxygen', 'start', s) + atom(x + 306, y, 11, WHITE) + lab(x + 328, y + 8, 'hydrogen', 'start', s)
def atp(x, y, n=3, s=1): return rect(x - 46 * s, y - 20 * s, 92 * s, 40 * s, GOLD if n == 3 else '#efe3bd', 20 * s) + ''.join(atom(x + (k - 1) * 26 * s, y, 9 * s, HEAT) for k in range(n)) + ('' if n == 3 else f'<circle cx="{x + 26 * s}" cy="{y}" r="{9 * s}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="4 4"/>')
def chain(x, y, n, c, r=15, wob=8): return ''.join(atom(x + k * r * 1.9, y + (wob if k % 2 else -wob), r, c) for k in range(n))
def hexa(x, y, r=20, c=PINK): return poly([(round(x + r * math.cos(math.radians(a)), 1), round(y + r * math.sin(math.radians(a)), 1)) for a in range(30, 390, 60)], c)

# ---- people and bodies
def limb(pts, w, c): return line(pts, w + 7) + line(pts, w, col_(c))
def kid(x, y, s=1, c=TEAL, arms=(((-46, -110), (-50, -66)), ((46, -110), (50, -66))), legs=True, face='smile', bun=False):  # feet at x, y; 232 high
    b = ''.join(limb([(m * 16, -84), (m * 17, -6)], 20, '#4b5f8a') for m in (-1, 1)) if legs else ''
    b += rect(-36, -162, 72, 92, c, 22) + ''.join(limb([(-30 if a[0][0] < 0 else 30, -146), *a], 13, SKIN) for a in arms)
    b += (circ(0, -236, 15, HAIR) if bun else '') + circ(0, -196, 35, SKIN) + path('M-36,-196 Q-36,-236 0,-236 Q36,-236 36,-196 Q16,-216 -36,-196Z', HAIR) + dot(-12, -192, 4) + dot(12, -192, 4)
    return g(b + path('M-11,-178 Q0,-169 11,-178' if face == 'smile' else 'M-9,-176 L9,-176', 'none', 3.5), x, y, s)
def outline(x, y, s=1, f=BOD):  # a whole body from the front, 0,0 = top of the head, 470 high
    d = 'M0,0 C34,0 44,24 42,48 C40,70 26,84 20,90 L20,104 C60,108 84,118 90,150 L112,262 L92,268 L66,170 L62,250 C64,290 60,380 56,460 L16,460 L4,290 L-4,290 L-16,460 L-56,460 C-60,380 -64,290 -62,250 L-66,170 L-92,268 L-112,262 L-90,150 C-84,118 -60,108 -20,104 L-20,90 C-26,84 -40,70 -42,48 C-44,24 -34,0 0,0Z'
    return g(path(d, f), x, y, s)
def brain(x, y, s=1): return g(path('M-34,8 C-44,-14 -24,-36 0,-30 C24,-38 46,-16 36,8 C26,22 -24,24 -34,8Z', BRA) + path('M-22,0 q8,-14 18,0 q8,-14 18,0', 'none', 3) + path('M-4,-26 q-4,10 4,16', 'none', 3), x, y, s)
def heart(x, y, s=1):  # leans to one side, with the big blood vessels on top
    w = min(1, 1.6 / s)
    b = path('M2,-14 L2,-34 Q2,-44 14,-42 L22,-38', 'none', 13 + 3 * w) + path('M2,-12 L2,-34 Q2,-44 14,-42 L21,-38.5', 'none', 13 - 3 * w, '#e88a86')
    b += path('M-13,-14 L-13,-36', 'none', 9 + 3 * w) + path('M-13,-12 L-13,-35', 'none', 9 - 3 * w, '#7f9fd6')
    return g(b + path('M12,30 C-16,20 -34,0 -24,-16 C-16,-26 -4,-22 0,-18 C8,-26 26,-22 28,-6 C30,10 20,24 12,30Z', MUS, 4 * w), x, y, s)
def liver(x, y, s=1): return g(path('M-46,-6 C-44,-30 -8,-30 44,-20 C36,0 6,6 -14,24 C-34,32 -50,16 -46,-6Z', LIV), x, y, s)
def kidney(x, y, s=1, m=1): return g(path(f'M{-m * 4},-20 C{m * 18},-22 {m * 18},22 {-m * 4},20 C{m * 4},8 {m * 4},-8 {-m * 4},-20Z', KID_), x, y, s)
def organs(x, y, s=1): return brain(x, y + 32 * s, .92 * s) + heart(x + 12 * s, y + 152 * s, .8 * s) + liver(x - 14 * s, y + 196 * s, .85 * s) + kidney(x - 30 * s, y + 236 * s, .75 * s, -1) + kidney(x + 32 * s, y + 232 * s, .75 * s)
def lungs(x, y, s=1): return g(path('M-8,-50 C-40,-44 -52,20 -46,44 C-30,50 -14,40 -8,26Z', '#f2b9c2') + path('M8,-50 C40,-44 52,20 46,44 C30,50 14,40 8,26Z', '#f2b9c2') + line([(0, -84), (0, -40)], 9) + line([(-20, -18), (0, -40), (20, -18)], 7), x, y, s)
def hand(x, y, s=1, rot=0, c=SKIN):  # a pointing hand, finger tip at x, y; the arm comes from the right
    return g(rect(54, -4, 130, 44, c, 14) + rect(40, -12, 62, 60, c, 20) + rect(0, -10, 62, 20, c, 10) + line([(44, 20), (66, 20)], 3) + line([(44, 34), (66, 34)], 3), x, y, s, rot)

def sitter(extra=''):  # a child sitting on a bench, the whole 800 x 600 page
    return (rect(250, 400, 300, 24, WOOD, 4) + rect(270, 424, 22, 130, WOOD, 2) + rect(508, 424, 22, 130, WOOD, 2) + ''.join(limb([(400 + m * 24, 385), (400 + m * 40, 450), (400 + m * 40, 540)], 34, '#4b5f8a') for m in (-1, 1)) + rect(330, 230, 140, 170, TEAL, 36) + extra + limb([(345, 260), (308, 330), (370, 372)], 28, SKIN) + limb([(455, 260), (494, 330), (430, 374)], 28, SKIN) + circ(400, 160, 62, SKIN) + path('M337,160 Q337,90 400,90 Q463,90 463,160 Q430,126 337,160Z', HAIR) + dot(380, 166, 6) + dot(420, 166, 6) + path('M386,188 Q400,198 414,188', 'none', 4))

# ---- things
def table(y=440, h=26): return rect(-10, y, 820, h, WOOD, 0) + rect(-10, y + h, 820, 200, '#eadbb8', 0)
def tumbler(x, y, s=1, c=WAT, st=STEEL):  # base middle at x, y; 130 high
    return g(path('M-46,-130 L46,-130 L36,0 L-36,0Z', st) + el(0, -130, 46, 12, st) + el(0, -127, 38, 8, c) + line([(-24, -104), (-20, -24)], 5, col_(WHITE)), x, y, s)
def bottle(x, y, s=1, liq=0, letter='', c='#e9dfc2', froth=False):  # clear plastic, base middle; 176 high
    b = path('M-42,0 L-42,-104 C-42,-132 -15,-128 -15,-146 L-15,-176 L15,-176 L15,-146 C15,-128 42,-132 42,-104 L42,0Z', '#eef7fc')
    if liq: b += f'<rect x="-39" y="{-liq}" width="78" height="{liq - 3}" fill="{c}"/>' + line([(-39, -liq), (39, -liq)], 3)
    return g(b + (big(0, -24, letter, 34) if letter else ''), x, y, s)
def limp(x, y, s=1, c='#ef8a8a'): return g(path('M-17,-162 L-17,-186 C-14,-206 22,-214 34,-196 C48,-174 52,-150 46,-136 C38,-124 26,-132 28,-148 C28,-164 22,-170 17,-176 L17,-162Z', c), x, y, s)  # on a bottle standing at x, y
def flat(x, y, s=1, rot=0, c='#ef8a8a'): return g(el(0, 0, 34, 20, c) + rect(30, -7, 32, 14, c, 4) + rect(58, -10, 7, 20, c, 3), x, y, s, rot)
def full(x, y, r, c='#ef8a8a'): return path(f'M{x - 15},{y} C{x - 12},{y - 18} {x - r * .9},{y - r * .5} {x - r},{y - r * 1.2} A{r},{r} 0 0 1 {x + r},{y - r * 1.2} C{x + r * .9},{y - r * .5} {x + 12},{y - 18} {x + 15},{y}Z', c) + path(f'M{x - r * .6},{y - r * 1.5} q{r * .1},-{r * .35} {r * .4},-{r * .42}', 'none', 5, WHITE)
def katori(x, y, s=1, t='', c=STEEL): return g(path('M-64,-44 L64,-44 C60,0 40,10 0,10 C-40,10 -60,0 -64,-44Z', c) + el(0, -44, 64, 13, '#e8ecf1') + (big(0, -8, t, 27) if t else ''), x, y, s)
def bean(x, y, r=0, s=1): return g(path('M-15,-4 C-14,-14 12,-15 15,-3 C17,10 6,12 0,7 C-6,12 -16,8 -15,-4Z', BEAN), x, y, s, r)
def heap(x, y, n, s=1, w=5, seed=3):
    random.seed(seed); return ''.join(bean(x + (k % w - (w - 1) / 2) * 30 * s + (k // w % 2) * 9, y - k // w * 22 * s, random.randint(-40, 40), s) for k in range(n))
def spoon(x, y, s=1, rot=0, fill=''): return g(rect(34, -6, 140, 12, STEEL, 6) + el(0, 0, 40, 24, STEEL) + (el(0, -3, 30, 15, fill) if fill else ''), x, y, s, rot)
def watch(x, y, r=60, mins=None, t=''):  # a clock face; mins: a coloured slice
    b = circ(x, y, r, WHITE)
    if mins:
        a = math.radians(mins * 6 - .01); b += path(f'M{x},{y} L{x},{y - r + 4} A{r - 4},{r - 4} 0 {1 if mins > 30 else 0} 1 {x + (r - 4) * math.sin(a):.1f},{y - (r - 4) * math.cos(a):.1f}Z', '#f9d79a', 2)
    b += ''.join(seg(x + (r - 6) * math.sin(k * math.pi / 6), y - (r - 6) * math.cos(k * math.pi / 6), x + (r - 13) * math.sin(k * math.pi / 6), y - (r - 13) * math.cos(k * math.pi / 6), 3) for k in range(12))
    return b + (big(x, y + 9, t, 26) if t else seg(x, y, x, y - r * .62, 5) + seg(x, y, x + r * .42, y + r * .2, 6) + dot(x, y, 6))
def thermo(x, y, s=1, rot=0, t=''): return g(rect(-70, -16, 110, 32, WHITE, 14) + rect(-50, -9, 52, 18, '#c8dcc0', 3) + poly([(40, -9), (88, -4), (88, 4), (40, 9)], WHITE) + rect(86, -4, 20, 8, STEEL, 4) + (big(-24, 7, t, 17) if t else ''), x, y, s, rot)
def sheet(x, y, w, h): return rect(x, y, w, h, WHITE, 6)
def pencil(x, y, s=1, rot=0, c=GOLD): return g(rect(-70, -10, 110, 20, c, 2) + poly([(40, -10), (70, 0), (40, 10)], '#f4dcb4') + poly([(60, -4), (70, 0), (60, 4)], INK if c == GOLD else c) + rect(-84, -10, 16, 20, '#e58a8a', 3), x, y, s, rot)
def book(x, y, s=1): return g(rect(-50, -64, 100, 128, BLUE, 8) + rect(-36, -52, 78, 104, WHITE, 4) + ''.join(line([(-26, k), (32, k)], 3, col_('#9ab')) for k in (-30, -8, 14, 36)), x, y, s)
def ruler(x, y, cm, n, s=1):
    return rect(x, y, cm * n + 24, 44, '#f3e2a4', 3) + ''.join(seg(x + 12 + k * cm, y, x + 12 + k * cm, y + 14, 3) + (big(x + 12 + k * cm, y + 36, str(k), 20) if cm > 26 or k % 5 == 0 else '') for k in range(n + 1))
def idli(x, y, s=1): return g('<path d="M-62,2 C-60,-22 -30,-36 0,-36 C30,-36 60,-22 62,2 C60,20 30,27 0,27 C-30,27 -60,20 -62,2Z" fill="#fffefa" stroke="#8f8672" stroke-width="4"/><path d="M-58,4 C-50,18 -25,23 0,23 C25,23 50,18 58,4 C40,13 20,15 0,15 C-20,15 -40,13 -58,4Z" fill="#e6dfcd"/>' + ''.join(dot(a, b, 2.4, '#cfc6b0') for a, b in ((-34, -12), (-16, -22), (4, -14), (22, -23), (36, -8), (-6, -2), (16, 2), (-26, 4))), x, y, s)
def die(x, y, n, s=52):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    return rect(x - s / 2, y - s / 2, s, s, WHITE, 10) + ''.join(dot(x + a * s * .27, y + b * s * .27, s * .085) for a, b in P)
def fan(x, y, s=1): return g(rect(-8, 60, 16, 100, STEEL, 4) + rect(-46, 154, 92, 16, STEEL, 6) + circ(0, 0, 70, '#eef2f7') + ''.join(turn(el(0, -32, 17, 30, '#7fb2d9'), 0, 0, a) for a in (0, 120, 240)) + circ(0, 0, 11, INK), x, y, s)
def bag(x, y, s=1, c='#d9c49a', t=''): return g(path('M-46,-60 L46,-60 L52,40 L-52,40Z', c) + path('M-46,-60 L-36,-72 L36,-72 L46,-60Z', c) + big(0, 0, t, 24), x, y, s)
def grid(x, y, ws, hs, cells, fs=23, head='#dcebf7'):
    b = ''; yy = y
    for r, h in enumerate(hs):
        xx = x
        for c, w in enumerate(ws):
            t = cells[r][c]; b += rect(xx, yy, w, h, head if r == 0 or c == 0 else WHITE, 2) + (lab(xx + w / 2, yy + h / 2 + fs * .36 - (t.count('|')) * fs * .59, t, 'middle', fs) if t else ''); xx += w
        yy += h
    return b
def blanket(x, y, w, h): return rect(x, y, w, h, '#8fa8d8', 26) + ''.join(line([(x + 14, y + k), (x + w - 14, y + k)], 3, col_('#c9d6f2')) for k in range(24, int(h) - 10, 26))

# ======== opening
def pair(t):
    b = k = ''
    for x, wt, when in ((200, '#f7b27a', 'now'), (600, WAT, 'one hour later')):
        b += tumbler(x + 92, 446, 1, wt) + lab(x, 110, when, 'middle', 28, BLUE)
        k += kid(x - 70, 500, 1.35, bun=True, arms=(((-52, -126), (-26, -176)), ((46, -110), (50, -66))))
    return k + table(440) + b + heat(292, 290, 60, 2) + seg(400, 90, 400, 560, 3) + lab(292, 490, 'warm') + lab(692, 490, 'cool', 'middle', 25, BLUE) + lab(130, 490, 'warm') + lab(530, 490, t)
save('hook', 'The same room, the same hour', pair('still warm'), '')
save('summary', 'Who stays warm?', pair('still warm'), '')
b = kid(230, 560, 2.0, TEAL, bun=True, arms=(((-52, -108), (-50, -62)), ((62, -128), (31, -180)))) + ''.join(heat(x, y, 60, 2, r) for x, y, r in ((110, 250, -60), (70, 400, -80), (400, 300, 70), (390, 420, 85)))
save('intro.0', 'You are warm all day and all night', b + big(230, 365, '?', 90, WHITE) + lab(480, 200, 'Heat keeps leaving you,|into the room.', 'start', 26) + lab(500, 380, 'So where does your|warmth keep|coming from?', 'start', 26))

# ======== cards
b = idli(90, 130, .9) + lab(90, 185, 'idli') + arr(150, 130, 215, 190) + path('M225,170 C300,150 330,250 410,210 C460,190 480,170 540,180 L540,260 C480,250 470,270 420,290 C320,330 290,230 225,250Z', '#f4c6a8') + lab(330, 130, 'gut: food is cut up', 'middle', 24)
b += ''.join(hexa(x, y, 11) for x, y in ((350, 255), (420, 245), (480, 215))) + rect(240, 345, 420, 56, '#ec8f8a', 24) + lab(680, 381, 'blood', 'start', 25) + ''.join(arr(x, 292, x, 348, INK, 4) for x in (400, 460)) + lab(480, 320, 'through the wall', 'start', 23) + ''.join(hexa(x, 373, 11) for x in (300, 400, 470, 560)) + arr(560, 402, 560, 452, INK, 4)
save('expl.0.0', 'How the idli gets to a cell', b + el(500, 500, 150, 54, '#fdecbf') + hexa(560, 485, 11) + lab(470, 510, 'one cell', 'middle', 25) + lab(300, 480, 'metabolism|happens here', 'end', 25, BLUE))

b = el(400, 300, 330, 190, '#fdecbf') + hexa(190, 265, 46) + lab(190, 342, 'glucose') + o2(195, 375, .8) + o2(250, 375, .8) + lab(225, 420, 'and oxygen') + arr(280, 300, 380, 300) + ''.join(co2(460 + (k % 3) * 74, 225 + (k // 3) * 44, .8) for k in range(6)) + ''.join(h2o(460 + (k % 3) * 74, 325 + (k // 3) * 44, .8) for k in range(6)) + lab(535, 192, 'carbon dioxide', 'middle', 24) + lab(535, 425, 'water', 'middle', 24)
save('expl.1', 'Breaking down: one molecule becomes many', b + path('M330,262 L350,215 L342,240 L362,236 L340,285 L346,258Z', GOLD, 3) + lab(335, 195, 'energy', 'middle', 24), 'inside a cell')
b = glucose(170, 290, .78) + lab(170, 490, 'glucose') + lab(290, 300, '+', 'middle', 40) + ''.join(o2(345 + (k % 2) * 62, 230 + (k // 2) * 52) for k in range(6)) + lab(376, 430, '6 oxygen') + arr(440, 290, 505, 290)
b += ''.join(co2(570 + (k // 3) * 0 + (k % 2) * 84, 185 + (k // 2) * 48, .9) for k in range(6)) + lab(612, 340, '6 carbon dioxide', 'middle', 24) + ''.join(h2o(570 + (k % 2) * 84, 390 + (k // 2) * 46, .85) for k in range(6)) + lab(612, 535, '6 water', 'middle', 24)
save('expl.1.0', 'The same atoms, with new partners', b + key3(40, 570, 22).replace('', '') + lab(170, 105, 'before', 'middle', 27, BLUE) + lab(612, 130, 'after', 'middle', 27, BLUE))
def mag(x, y): return rect(x, y, 70, 46, '#d9534f', 4) + rect(x + 70, y, 70, 46, BLUE, 4) + big(x + 35, y + 33, 'N', 26, WHITE) + big(x + 105, y + 33, 'S', 26, WHITE)
b = mag(220, 170) + mag(440, 170) + arr(210, 193, 110, 193) + arr(590, 193, 690, 193) + lab(400, 270, 'Pulling them apart: you have to put energy in.') + mag(260, 390) + mag(400, 390) + arr(130, 413, 245, 413) + arr(670, 413, 555, 413) + ''.join(seg(400 + 24 * dx, 380 - 8, 400 + 44 * dx, 350, 4, HEAT) for dx in (-1, 0, 1)) + lab(400, 335, 'click!', 'middle', 27, HEAT) + lab(400, 490, 'Letting them snap together: energy comes out.')
save('expl.1.1', 'Two strong magnets', b, 'Atoms aren\'t magnets, but the energy works in this way.')
CC = ('#e2574c', '#4aa3df', '#f2b430', '#7fbf5a', '#8f6fc0', '#4aa3df', '#e2574c')
b = ''.join(atom(90 + (k % 2) * 60, 190 + k * 42, 21, c) for k, c in enumerate(CC[:6])) + lab(120, 470, 'loose|amino acids') + arr(220, 300, 310, 300) + ''.join(seg(360 + k * 62, 300 + (20 if k % 2 else -20), 360 + (k + 1) * 62, 300 + (-20 if k % 2 else 20), 6) for k in range(6)) + ''.join(atom(360 + k * 62, 300 + (20 if k % 2 else -20), 23, c) for k, c in enumerate(CC))
b += ''.join(path(f'M{391 + k * 62 - 2},{232} l-10,22 l10,-3 l-6,20 l16,-26 l-10,3 l6,-16Z', GOLD, 2.5) for k in range(6)) + lab(545, 205, 'a little energy for every join') + lab(545, 400, 'a chain that will fold|up into a protein')
save('expl.2', 'Building up: small pieces are joined', b)
b = chain(70, 170, 4, '#7fbf5a', 16, 0) + lab(125, 225, 'amino acids') + arr(260, 170, 360, 170) + path('M420,170 q30,-60 60,0 t60,0 q30,60 60,0 q20,-50 50,-10', 'none', 22) + path('M420,170 q30,-60 60,0 t60,0 q30,60 60,0 q20,-50 50,-10', 'none', 15, '#7fbf5a') + lab(540, 245, 'protein, for muscle and enzymes')
b += ''.join(hexa(78 + k * 40, 320, 17) for k in range(3)) + lab(118, 375, 'glucose') + arr(260, 320, 360, 320) + ''.join(seg(*p, 4) for p in ((410, 320, 610, 320), (480, 320, 530, 285), (530, 285, 600, 285), (550, 320, 600, 352), (600, 352, 660, 352))) + ''.join(hexa(x, y, 13) for x, y in ((410, 320), (445, 320), (480, 320), (515, 320), (550, 320), (585, 320), (620, 320), (530, 285), (565, 285), (600, 285), (600, 352), (635, 352))) + lab(540, 395, 'glycogen, a store of sugar')
b += ''.join(line([(70, 450 + k * 24), (90, 442 + k * 24), (110, 450 + k * 24), (130, 442 + k * 24), (150, 450 + k * 24), (170, 442 + k * 24)], 7, col_('#d9a51f')) for k in range(3)) + lab(118, 540, 'fatty acids') + arr(260, 470, 360, 470) + rect(420, 438, 16, 72, '#b98a14', 4) + ''.join(line([(436, 450 + k * 24)] + [(456 + j * 20, (442 if j % 2 == 0 else 450) + k * 24) for j in range(8)], 7, col_('#d9a51f')) for k in range(3)) + lab(540, 545, 'fat, and the skin of every cell')
save('expl.2.0', 'What your cells build', b)
b = atp(210, 300, 3, 2.2) + lab(210, 385, 'ATP: loaded|three phosphates') + atp(590, 300, 2, 2.2) + lab(590, 385, 'ADP: spent|two phosphates')
b += path('M240,240 C300,176 500,176 548,222', 'none', 6) + arr(540, 212, 556, 238) + lab(400, 118, 'one phosphate comes off:|energy for a job', 'middle', 25, HEAT) + path('M560,460 C500,520 300,520 250,462', 'none', 6) + arr(262, 474, 240, 450) + lab(400, 548, 'energy from food puts it back on', 'middle', 25, BLUE)
save('expl.3.0', 'ATP goes round and round', b)
b = turn(path('M60,120 L200,120 L210,250 L50,250Z', '#c9a06a'), 130, 180, 62) + ''.join(el(150 + random.Random(k).randint(-85, 95), 270 + random.Random(k + 50).randint(0, 190), 8, 4, WHITE, random.Random(k).randint(0, 90)) for k in range(70)) + katori(150, 510, .6) + lab(240, 125, 'all|at once', 'start', 26, BLUE)
b += turn(path('M470,110 L560,110 L565,190 L465,190Z', '#c9a06a'), 515, 150, 62) + ''.join(el(520 + (k % 3) * 9 - 6, 215 + k * 11, 7, 4, WHITE, 70) for k in range(20)) + katori(520, 480, .6) + ''.join(katori(x, 480, .6) + el(x, 452, 30, 10, WHITE) for x in (620, 720)) + el(520, 454, 24, 7, WHITE) + lab(600, 125, 'a little|at a time', 'start', 26, BLUE)
save('expl.4.0', '', b + seg(390, 80, 390, 560, 3) + lab(400, 48, 'Catching rice in a katori', 'middle', 32) + lab(150, 562, 'most of it is lost', 'middle', 24) + lab(600, 540, 'one katori after another is filled', 'middle', 23))
b = rect(90, 200, 110, 210, '#39404f', 16) + rect(102, 216, 86, 172, '#9fd0f0', 6) + path('M150,262 l-22,44 l18,-4 l-12,40 l34,-54 l-20,5 l14,-31Z', GOLD, 3) + line([(145, 412), (145, 470), (60, 470)], 7) + heat(145, 184, 62) + lab(145, 520, 'a phone charging', 'middle', 23)
b += rect(345, 330, 120, 90, '#e9edf3', 12) + path('M360,330 L350,210 L460,210 L450,330Z', '#dff0f8') + rect(345, 190, 120, 22, '#6b6f86', 6) + circ(405, 378, 16, '#6b6f86') + heat(500, 395, 62, 2) + lab(405, 520, 'a mixer\'s motor', 'middle', 23) + limb([(570, 470), (640, 390)], 34, SKIN) + limb([(750, 470), (680, 390)], 34, SKIN) + ''.join(rect(x, 250, 32, 150, SKIN, 15) + line([(x + 4, 340), (x + 28, 340)], 3) for x in (626, 662)) + rect(612, 318, 26, 56, SKIN, 12) + rect(682, 318, 26, 56, SKIN, 12) + heat(660, 236, 56) + arr(600, 300, 600, 260, INK, 4) + arr(722, 260, 722, 300, INK, 4) + lab(662, 520, 'palms rubbing', 'middle', 23)
save('expl.5.0', 'Some of the energy always turns into heat', b, '')
b = heart(150, 290, 3) + lab(150, 420, 'the heart pushes', 'middle', 24) + rect(260, 250, 480, 90, '#f6c9c4', 40) + ''.join(atom(x, 295 + (12 if k % 2 else -12), 15, OXY) for k, x in enumerate((310, 370, 440, 520, 610, 690))) + arr(300, 220, 440, 220, INK, 9) + arr(500, 220, 590, 220, INK, 6) + arr(650, 220, 700, 220, INK, 4) + ''.join(heat(x, 410, 50, 2) for x in (380, 500, 620)) + lab(500, 180, 'the blood slows down on the way', 'middle', 25) + lab(500, 455, 'rubbing warms the blood and the walls a little', 'middle', 23)
save('expl.5.1', 'The push of a heartbeat turns into heat', b)
b = rect(60, 400, 680, 60, '#d9b98a', 10) + rect(90, 360, 150, 44, WHITE, 20) + circ(170, 336, 44, SKIN) + path('M126,330 Q126,290 170,290 Q214,290 214,330 Q190,310 126,330Z', HAIR) + line([(150, 340), (162, 340)], 4) + line([(180, 340), (192, 340)], 4) + blanket(214, 318, 480, 90) + heat(460, 385, 46, 5, 0, 60) + ''.join(arr(x, 306, x, 250, HEAT, 4) for x in (340, 580)) + lab(460, 225, 'only a little heat gets out') + lab(460, 510, 'the body makes the heat, all night') + seg(460, 482, 460, 400, 3)
save('expl.6', 'Under a blanket', b)
b = g(sitter(), -98, 20, .78) + heat(95, 230, 60, 2) + heat(335, 230, 60, 2) + lab(220, 480, 'ten-year-old, sitting quietly', 'middle', 23) + lab(220, 530, '55 watts', 'middle', 34, HEAT)
b += circ(580, 260, 84, '#fbe08a') + path('M556,336 L604,336 L600,392 L560,392Z', STEEL) + line([(562, 350), (600, 356)], 4) + line([(562, 368), (600, 374)], 4) + line([(560, 320), (566, 260), (580, 285), (594, 260), (600, 320)], 4) + lab(580, 480, 'an old light bulb', 'middle', 23) + lab(580, 530, '60 watts', 'middle', 34, HEAT)
save('expl.6.0', 'Energy given out every second', b)
b = kid(210, 440, 1.4, TEAL, bun=True) + heat(210, 325, 46, 3, 0, 22).replace(HEAT, '#ffd23c') + arr(115, 260, 50, 230, HEAT) + arr(305, 260, 370, 230, HEAT) + arr(115, 340, 50, 350, HEAT) + arr(305, 340, 370, 350, HEAT) + lab(210, 490, 'heat goes out, and|new heat is made inside') + tumbler(590, 440, 1.6) + arr(500, 310, 440, 280, HEAT) + arr(680, 310, 740, 280, HEAT) + arr(590, 218, 590, 150, HEAT) + lab(590, 490, 'heat goes out, and|nothing makes more')
save('expl.6.1', 'Heat going out into a cooler room', seg(405, 90, 405, 550, 3) + b)
b = tumbler(200, 430, 1.7) + ''.join(arr(*p, HEAT, 6) for p in ((110, 360, 50, 350), (110, 290, 50, 270), (290, 360, 350, 350), (290, 290, 350, 270), (200, 190, 200, 120), (150, 190, 120, 130), (250, 190, 280, 130))) + lab(200, 490, 'bare: cools faster')
b += tumbler(590, 430, 1.7) + rect(488, 224, 204, 212, '#8fa8d8', 26) + ''.join(line([(502, y), (678, y)], 3, col_('#c9d6f2')) for y in range(250, 430, 26)) + el(590, 210, 78, 20, STEEL) + el(590, 214, 64, 13, WAT) + arr(484, 330, 440, 322, HEAT, 4) + arr(696, 330, 740, 322, HEAT, 4) + arr(590, 190, 590, 140, HEAT, 4) + lab(590, 490, 'wrapped: cools slowly')
save('expl.6.2', 'The same warm water in both', seg(400, 90, 400, 540, 3) + b, 'In the end both are as cool as the room.')
b = outline(400, 85, 1.02) + liver(384, 285, 1) + path('M376,318 q50,-10 54,12 q-4,20 -50,12 q-16,18 48,16', 'none', 15) + path('M376,318 q50,-10 54,12 q-4,20 -50,12 q-16,18 48,16', 'none', 9, '#f0a894') + ''.join(el(400 + m * 36, 455, 14, 56, MUS) for m in (-1, 1))
b += lead(250, 270, 352, 282) + lab(240, 250, 'liver: joins glucose|into glycogen', 'end', 23) + lead(545, 325, 428, 335) + lab(552, 320, 'gut: squeezes food|along, takes the small|molecules in', 'start', 23) + lead(545, 465, 444, 455) + lab(552, 450, 'muscles: store|glucose and|build protein', 'start', 23) + heat(310, 190, 50, 2) + heat(490, 190, 50, 2)
save('expl.7', 'After a meal there is a lot to do', b)
def pie(cx, cy, r, n, on): return ''.join(path(f'M{cx},{cy} L{cx + r * math.sin(k * 2 * math.pi / n):.1f},{cy - r * math.cos(k * 2 * math.pi / n):.1f} A{r},{r} 0 0 1 {cx + r * math.sin((k + 1) * 2 * math.pi / n):.1f},{cy - r * math.cos((k + 1) * 2 * math.pi / n):.1f}Z', HEAT if k < on else '#f9dd9a') for k in range(n))
save('expl.7.0', 'All the energy in one meal', pie(300, 320, 190, 10, 1) + lead(515, 180, 352, 190) + lab(525, 175, 'about one part in ten:|digesting the meal|and storing it', 'start', 24, HEAT) + lab(525, 370, 'the other nine parts:|for everything else|your body does', 'start', 24))
def skin(x, w, t, n):
    b = rect(x, 200, 320, 240, '#f0c39c', 0) + rect(x, 200, 320, 34, '#d9a070', 0) + path(f'M{x + 20},440 C{x + 60},330 {x + 110},290 {x + 160},290 C{x + 210},290 {x + 260},330 {x + 300},440', 'none', w + 7) + path(f'M{x + 20},440 C{x + 60},330 {x + 110},290 {x + 160},290 C{x + 210},290 {x + 260},330 {x + 300},440', 'none', w, OXY)
    return b + ''.join(heat(x + 160 + (k - (n - 1) / 2) * 50, 190, 56, 2) for k in range(n)) + lab(x + 160, 480, t, 'middle', 26)
save('expl.7.1', 'The skin, cut open to see the blood', skin(20, 10, 'before the meal', 1) + skin(460, 34, 'after the meal', 4) + lead(376, 250, 338, 217) + lab(402, 275, 'skin', 'middle', 23) + lead(372, 372, 304, 385) + lab(408, 380, 'blood', 'middle', 23), 'More blood comes near the skin, so more heat leaves.')
def who(key, title, tags, foot=''):
    b = outline(400, 80, 1.0) + (''.join(el(400 + m * 36, 440, 14, 56, MUS) for m in (-1, 1)) if 'muscles' in tags else '') + organs(400, 80, 1)
    P = {'brain': (300, 110, 372, 112, 'end'), 'heart': (520, 205, 424, 230, 'start'), 'liver': (270, 262, 350, 274, 'end'), 'kidneys': (520, 330, 434, 314, 'start'), 'muscles': (520, 455, 440, 445, 'start')}
    for k, t in tags.items(): x, y, x2, y2, a = P[k]; b += lead(x, y, x2, y2) + lab(x + (-8 if a == 'end' else 8), y + (0 if '|' in t else 8), t, a, 25)
    save(key, title, b, foot)
who('expl.8', 'Resting energy: who uses how much?', {'brain': 'brain|20 out of 100', 'heart': 'heart|9 out of 100', 'liver': 'liver|21 out of 100', 'kidneys': 'kidneys|8 out of 100', 'muscles': 'all muscles|22 out of 100'}, 'Fat, skin, gut, lungs and bones share the other 20.')
b = ''
for y, t, v, a in ((170, 'weight', 5.5, 'about 5 out of 100'), (360, 'resting energy', 58, 'about 58 out of 100')): b += lab(60, y - 16, t, 'start', 27) + rect(60, y, 680, 80, '#e9e2cf', 4) + rect(60, y, 6.8 * v, 80, BRA, 4) + lab(60 + 6.8 * v + 14, y + 50, a, 'start', 26)
save('expl.8.0', 'The brain, liver, heart and kidneys together', b, 'Each long bar is the whole body: 100 parts.')
b = outline(290, 85, 1.0) + path('M226,300 C226,345 230,370 236,380 L256,380 C246,350 246,320 246,300Z', FAT) + path('M354,300 C354,345 350,370 344,380 L324,380 C334,350 334,320 334,300Z', FAT) + liver(276, 282, 1) + ''.join(el(290 + m * 36, 455, 13, 58, MUS) for m in (-1, 1))
b += lead(470, 210, 312, 268) + lab(480, 190, 'liver: glycogen|about 100 grams', 'start', 24) + lead(470, 335, 346, 335) + lab(480, 320, 'fat under the skin and|around the organs:|by far the biggest store', 'start', 24) + lead(470, 465, 338, 460) + lab(480, 455, 'muscles: glycogen|about 400 grams', 'start', 24)
save('expl.9', 'Where a grown-up\'s body keeps its stores', b)
b = rect(70, 250, 660, 60, '#f9e7ad', 4) + rect(510, 250, 220, 60, '#39405e', 4) + ''.join(seg(x, 240, x, 310, 3) for x in (120, 290, 440)) + lab(120, 225, 'breakfast', 'middle', 23) + lab(290, 225, 'lunch', 'middle', 23) + lab(440, 225, 'dinner', 'middle', 23) + big(620, 290, 'asleep', 26, WHITE)
b += ''.join(arr(x + 20, 318, x + 20, 395, TEAL) for x in (120, 290, 440)) + ''.join(arr(x, 395, x, 318, HEAT) for x in (560, 620, 680)) + liver(300, 440, 1.3) + liver(620, 440, 1.3) + lab(300, 510, 'glucose goes into|the liver\'s glycogen', 'middle', 24, TEAL) + lab(620, 510, 'the liver lets|glucose out', 'middle', 24, HEAT) + lab(400, 130, 'The bar is your blood through one day and night.', 'middle', 25)
save('expl.9.0', 'The liver stores glucose and gives it back', b)
b = rect(140, 330, 100, 90, FAT, 8) + lab(190, 460, '1 gram of fat', 'middle', 25) + ''.join(rect(430 + (k % 4) * 68, 250 + (k // 4) * 86, 62, 80, PINK if k in (0, 1) else WAT, 8) for k in range(8)) + lab(560, 460, 'about 2 grams of glycogen|and 6 grams of water', 'middle', 25)
save('expl.9.1', 'Two stores with the same energy', b + lab(400, 130, 'Each block weighs one gram. Pink is glycogen,|blue is the water that it holds.', 'middle', 25))
b = ''
for r in range(6):
    for k in range(7):
        x = 190 + k * 64 - (32 if r % 2 else 0)
        if (r, k) == (2, 3): b += f'<rect x="{x}" y="{150 + r * 56}" width="60" height="50" fill="#fff6e0" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/>'; hx = x
        else: b += rect(x, 150 + r * 56, 60, 50, '#e39a5c' if (r * 3 + k) % 5 else '#efb987', 4)
b += turn(rect(70, 262, 60, 50, '#a98a72', 4), 100, 287, -18) + path(f'M{hx + 10},275 C{hx - 60},230 200,250 140,285', 'none', 5) + arr(150, 280, 136, 290) + rect(700, 262, 60, 50, GRN, 4) + path(f'M692,285 C640,240 {hx + 130},240 {hx + 74},280', 'none', 5) + arr(hx + 84, 274, hx + 68, 286) + lab(95, 360, 'worn part|taken out', 'middle', 23) + lab(715, 360, 'new part|put in', 'middle', 23)
save('expl.10', 'The wall stays, the bricks are replaced', b, 'The body does this with its proteins and many of its cells.')
b = chain(310, 130, 6, '#b9a58f', 17) + lab(400, 185, 'old protein in your body') + arr(500, 205, 580, 285) + ''.join(atom(560 + (k % 4) * 42, 320 + (k // 4) * 40, 16, '#b9a58f' if k % 2 else GRN) for k in range(8)) + lab(625, 405, 'amino acids,|old and new mixed', 'middle', 24) + arr(540, 450, 460, 490) + chain(270, 480, 6, GRN, 17).replace(GRN, '#b9a58f', 3) + lab(355, 535, 'new protein') + arr(260, 450, 250, 190) + lab(235, 320, 'later this is|taken apart too', 'end', 23)
save('expl.10.0', 'Old pieces and new pieces', b + arr(740, 190, 690, 285, GRN) + lab(700, 165, 'from food', 'middle', 24, '#3f7d2a'))
b = ''
for k, (t, w, a, c) in enumerate((('lining of the gut', 22, 'a few days', '#f0a894'), ('outer skin', 60, 'a month or two', SKIN), ('red blood cells', 130, 'about four months', OXY), ('most nerve cells in the brain', 660, 'your whole life', BRA), ('enamel of grown-up teeth', 660, 'your whole life', '#e9edf3'))): b += lab(70, 125 + k * 90, t, 'start', 24) + rect(70, 135 + k * 90, w, 36, c, 5) + lab(70 + w + 14 if w < 600 else 400, 161 + k * 90, a, 'start' if w < 600 else 'middle', 24)
save('expl.10.1', 'How long do they last?', b, 'Not to scale: a whole life is far longer than these bars show.')
b = ''.join(rect(60 + (k % 2) * 76, 130 + (k // 2) * 76, 70, 70, FAT if k < 8 else '#cfe6f3', 6) for k in range(10)) + big(133, 545, '10 kg of used-up fat', 23) + arr(225, 230, 330, 200) + lungs(430, 215, 1.25) + arr(510, 200, 590, 190) + ''.join(co2(640 + (k % 2) * 70, 130 + (k // 2) * 38, .75) for k in range(6)) + lab(660, 262, '8.4 kg breathed out|as carbon dioxide', 'middle', 23) + arr(225, 460, 560, 440) + ''.join(h2o(620 + k * 50, 410, 1) for k in range(3)) + lab(660, 470, '1.6 kg leaves|as water', 'middle', 23)
save('expl.11', 'Where do the atoms of the fat go?', b)
b = outline(400, 85, 1) + lungs(400, 250, .8) + ''.join(co2(x, y, .8) for x, y in ((520, 130), (590, 100), (600, 160))) + arr(445, 148, 490, 138, CAR) + lab(508, 205, 'breath: carbon dioxide|and some water', 'start', 23) + ''.join(h2o(x, y, .8) for x, y in ((245, 200), (200, 225))) + arr(315, 225, 275, 212, BLUE) + lab(200, 280, 'sweat: water', 'middle', 23) + kidney(375, 322, .7, -1) + kidney(425, 322, .7) + lead(530, 360, 432, 325) + lab(540, 355, 'kidneys: urine, with|water and urea', 'start', 23)
save('expl.11.0', 'How the atoms leave', b, 'Black is carbon, red is oxygen, white is hydrogen.')
b = rect(60, 230, 680 * .84, 110, '#8b909c', 4) + rect(60 + 680 * .84, 230, 680 * .16, 110, WAT, 4) + big(345, 295, '84 parts: carbon dioxide', 28, WHITE) + lab(686, 295, '16', 'middle', 28) + lab(345, 385, 'out through the lungs') + lab(680, 385, 'as water')
save('expl.11.1', '100 parts of fat that a body has used up', b)
b = hexa(400, 130, 34) + lab(450, 125, 'glucose', 'start', 25) + arr(400, 170, 400, 222) + lab(420, 206, 'glycolysis: 10 steps, 2 ATP', 'start', 23) + rect(340, 232, 50, 34, PINK, 8) + rect(410, 232, 50, 34, PINK, 8) + lab(490, 258, 'two pieces', 'start', 24) + arr(345, 285, 220, 345) + arr(455, 285, 580, 345)
b += lab(190, 320, 'with oxygen', 'end', 25, BLUE) + lab(585, 318, 'without, in yeast', 'start', 23, BLUE) + rect(50, 360, 330, 180, WHITE, 14) + rect(420, 360, 330, 180, WHITE, 14) + lab(215, 400, 'carbon dioxide and water') + lab(585, 400, 'alcohol and|carbon dioxide') + ''.join(f'<circle cx="{94 + (k % 10) * 27}" cy="{440 + (k // 10) * 25}" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>' for k in range(30)) + lab(215, 528, 'about 30 ATP in all') + ''.join(f'<circle cx="{571 + k * 28}" cy="{472}" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>' for k in range(2)) + lab(585, 528, 'only 2 ATP in all')
save('expl.12', 'Two ways to break glucose down', b)
b = bottle(200, 540, 1.7, 100) + full(200, 243, 62) + lab(280, 130, 'carbon|dioxide', 'start', 23) + ''.join(atom(x, y, 7, WHITE) for x, y in ((160, 420), (215, 430), (240, 395), (170, 480), (200, 335), (190, 275))) + arr(330, 440, 420, 380) + el(600, 330, 165, 120, '#f3e3b0') + lab(600, 335, 'one yeast cell') + arr(470, 200, 530, 245) + hexa(450, 180, 20) + lab(480, 165, 'sugar goes in', 'start', 24) + arr(640, 445, 655, 500, TEAL) + lab(650, 530, 'alcohol stays in the water', 'middle', 23) + arr(500, 425, 440, 480) + lab(400, 500, 'carbon|dioxide', 'middle', 23)
save('expl.12.0', 'Inside the sugar bottle', b)
def shrew(x, y, s=1): return g(line([(70, 8), (120, 20), (150, 8)], 6) + el(0, 0, 78, 38, '#8b6a4f') + path('M-50,-22 C-90,-20 -120,2 -134,12 C-110,22 -80,26 -50,22Z', '#8b6a4f') + circ(-58, -24, 12, '#c79a7c') + dot(-88, -4, 5) + dot(-134, 12, 6) + ''.join(line([(a, 34), (a - 4, 48)], 6) for a in (-40, -20, 30, 48)), x, y, s)
def elephant(x, y, s=1): return g(''.join(rect(a, 30, 34, 84, '#9aa0ab', 8) for a in (-84, -40, 24, 64)) + el(8, -4, 108, 70, '#9aa0ab') + circ(-104, -34, 52, '#9aa0ab') + path('M-148,-20 C-170,20 -166,70 -158,100 L-138,96 C-144,66 -142,30 -122,4Z', '#9aa0ab') + el(-74, -36, 28, 38, '#b4bac5') + dot(-122, -44, 5) + line([(114, -10), (126, 40)], 6), x, y, s)
b = shrew(200, 190, .9) + lab(200, 280, 'Etruscan shrew: 2 grams', 'middle', 24) + rect(70, 320, 100, 44, '#8b6a4f', 4) + rect(70, 380, 200, 44, '#d9a441', 4) + lab(70, 460, 'eats up to twice their|own weight in a day', 'start', 23) + seg(400, 90, 400, 550, 3)
b += elephant(600, 170, .8) + lab(600, 290, 'elephant: about 3,000 kg', 'middle', 24) + rect(450, 320, 300, 44, '#9aa0ab', 4) + rect(450, 380, 15, 44, '#d9a441', 4) + lab(450, 460, 'eats about one twentieth of|their own weight in a day', 'start', 23)
save('expl.13', 'Food for one day, next to the body\'s weight', b, 'Top bar: the body. Yellow bar: the food. (The animals are not to scale.)')
def cube(x, y, n, u):  # n x n x n blocks seen from a corner
    b = ''.join(rect(x + i * u, y + j * u, u, u, '#f3b98f', 0) for i in range(n) for j in range(n)); k = .45 * u
    b += ''.join(poly([(x + i * u + j * k, y - j * k), (x + (i + 1) * u + j * k, y - j * k), (x + (i + 1) * u + (j + 1) * k, y - (j + 1) * k), (x + i * u + (j + 1) * k, y - (j + 1) * k)], '#f8d3b5') for i in range(n) for j in range(n))
    return b + ''.join(poly([(x + n * u + j * k, y + i * u - j * k), (x + n * u + (j + 1) * k, y + i * u - (j + 1) * k), (x + n * u + (j + 1) * k, y + (i + 1) * u - (j + 1) * k), (x + n * u + j * k, y + (i + 1) * u - j * k)], '#dc9468') for i in range(n) for j in range(n))
b = cube(130, 300, 1, 90) + lab(200, 440, '1 block inside|6 squares outside') + lab(200, 525, '6 for each block', 'middle', 27, HEAT) + cube(470, 210, 2, 90) + lab(590, 440, '8 blocks inside|24 squares outside') + lab(590, 525, '3 for each block', 'middle', 27, HEAT)
save('expl.13.0', 'The bigger cube has less outside for its size', b)
b = el(170, 300, 56, 130, MUS) + lab(170, 475, 'leg muscle, working hard', 'middle', 23) + arr(245, 250, 480, 180, LAC) + arr(245, 350, 480, 420, LAC) + lab(330, 180, 'lactate', 'middle', 26, LAC) + lab(330, 440, 'lactate', 'middle', 26, LAC) + heart(560, 180, 2.2) + lab(645, 170, 'heart: uses it|as fuel', 'start', 23) + liver(570, 420, 1.7) + lab(570, 500, 'liver: builds it into glucose', 'middle', 23)
save('expl.14', 'Lactate goes on to others', b)
b = el(160, 310, 60, 130, MUS) + lab(160, 480, 'leg muscle') + liver(630, 310, 2) + lab(630, 420, 'liver') + path('M220,220 C330,140 480,140 570,230', 'none', 7, LAC) + arr(560, 218, 582, 246, LAC) + lab(400, 135, 'lactate', 'middle', 28, LAC) + path('M570,370 C480,460 330,460 226,400', 'none', 7, '#c2487a') + arr(240, 408, 214, 390, '#c2487a') + lab(400, 490, 'glucose', 'middle', 28, '#c2487a') + lab(400, 300, 'carried by|the blood')
save('expl.14.0', 'The Cori cycle', b)
def petal(x, y, a, L, w, c): return turn(path(f'M{x},{y} C{x - w},{y - L * .4} {x - w * .7},{y - L * .8} {x},{y - L} C{x + w * .7},{y - L * .8} {x + w},{y - L * .4} {x},{y}Z', c), x, y, a)
b = rect(0, 430, 800, 180, '#9fd0e6', 0) + el(170, 480, 130, 26, '#5f9e4a') + el(640, 500, 120, 24, '#5f9e4a') + seg(400, 300, 400, 480, 14, '#4f8a3c') + ''.join(petal(400, 330, a, 190, 50, c) for a, c in ((-62, '#f0a3bd'), (62, '#f0a3bd'), (-36, '#f5bccf'), (36, '#f5bccf'))) + el(400, 260, 44, 20, GOLD) + rect(360, 260, 80, 50, '#e6c04a', 14) + ''.join(petal(400, 335, a, 120, 46, '#f8d0de') for a in (-48, 48)) + heat(400, 130, 50)
save('expl.15', 'Lotus flowers warm themselves', b + lead(570, 200, 425, 265) + lab(580, 195, 'inside the flower:|about 32 degrees', 'start', 25, HEAT) + lab(40, 150, 'the air: 10 degrees', 'start', 25, BLUE), 'The heat comes from stored food, broken down very fast.')
random.seed(4); pts = [(r * math.cos(a), r * math.sin(a)) for r, n in ((170, 20), (130, 15), (88, 10), (46, 5), (0, 1)) for a in [k * 2 * math.pi / n + r for k in range(n)]]
def bee(x, y, rot, c=GOLD): return g(el(-4, -13, 13, 8, '#e8f3fb', -25) + el(0, 0, 24, 13, c) + line([(-4, -11), (-4, 11)], 5) + line([(8, -11), (8, 11)], 5), x, y, 1, rot)
b = circ(330, 320, 215, '#f9d9a0') + circ(330, 320, 110, '#f6a56a') + ''.join(bee(330 + x, 320 + y, random.randint(0, 360)) for x, y in pts) + lead(600, 250, 360, 310) + lab(610, 245, 'warm in the|middle', 'start', 25, HEAT) + lead(600, 430, 515, 400) + lab(610, 430, 'cooler on the|outside', 'start', 25, BLUE)
save('expl.15.0', 'Bees in a winter ball', b, 'They shiver their flight muscles. Their wings stay still.')
b = arr(130, 490, 750, 490, INK, 5) + arr(130, 490, 130, 95, INK, 5) + lab(440, 535, 'body weight', 'middle', 24) + dashed([(130, 490), (590, 122)], '#7b8190', 6) + seg(130, 490, 710, 142, 7, HEAT)
for k in range(1, 6): b += seg(130 + k * 100, 482, 130 + k * 100, 498, 3) + seg(122, 490 - k * 72, 138, 490 - k * 72, 3)
b += lab(145, 112, 'energy use', 'start', 24) + lab(160, 190, 'if energy went up|in step with weight', 'start', 23, '#5d6373') + lead(385, 225, 452, 232) + lead(590, 330, 530, 250) + lab(560, 360, 'real animals', 'start', 25, HEAT)
save('expl.16', 'Energy use grows more slowly than weight', b, 'On both lines, every mark stands for 10 times more.')
b = shrew(160, 250, .35) + circ(600, 230, 130, '#e6dcc4') + elephant(606, 226, .75) + lab(170, 400, '1 times the weight|1 times the energy', 'middle', 25) + lab(600, 400, '10,000 times the weight|about 1,000 times the energy', 'middle', 25)
save('expl.16.0', 'What Kleiber found', b, 'The animals are not drawn to scale.')
b = rect(0, 70, 800, 540, '#1d3f66', 0) + path('M0,500 C200,470 600,520 800,480 L800,620 L0,620Z', '#5c4c40') + path('M220,500 L270,210 L350,210 L410,500Z', '#8a8078') + ''.join(circ(x, y, r, '#b9c9d6') for x, y, r in ((305, 190, 14), (330, 160, 18), (300, 130, 20), (340, 105, 22))) + circ(590, 340, 120, '#a89a8c') + ''.join(circ(x, y, r, '#35597f') for x, y, r in ((550, 300, 32), (630, 320, 38), (570, 390, 34), (640, 405, 22))) + line([(360, 380), (480, 310)], 3, col_(WHITE)) + line([(360, 400), (485, 400)], 3, col_(WHITE)) + chain(615, 318, 3, GOLD, 7, 3) + chain(556, 390, 2, GOLD, 7, 3) + dot(545, 300, 7, GOLD)
save('expl.18', '', b + big(400, 48, 'A rock chimney on the sea floor', 32) + big(420, 160, 'warm water rises', 24, WHITE, 'start') + big(590, 500, 'tiny holes in the rock, where', 23, WHITE) + big(590, 530, 'simple molecules may have joined', 23, WHITE))

# ======== flashcards
save('term.1', 'One molecule of glucose', glucose(400, 320, 1.35) + key3(160, 560), '')
b = ''
for x, h, t, a in ((240, 44, 'sitting still', '1'), (540, 352, 'running', 'about 8')): b += rect(x - 70, 500 - h, 140, h, HEAT, 6) + lab(x, 535, t) + lab(x, 485 - h, a + (' time' if a == '1' else ' times'), 'middle', 26)
save('term.9', 'Energy a child uses every second', seg(110, 500, 690, 500) + b)
who('term.10', 'Who keeps working when you lie still?', {'brain': 'brain', 'heart': 'heart', 'liver': 'liver', 'kidneys': 'kidneys'})
b = circ(400, 165, 80, SKIN) + path('M320,160 C320,60 480,60 480,160 C470,215 330,215 320,160Z', HAIR) + limb([(310, 300), (235, 370), (265, 430)], 44, SKIN) + limb([(490, 300), (565, 370), (535, 430)], 44, SKIN) + path('M300,290 C310,240 490,240 500,290 L510,420 C510,520 290,520 290,420Z', SKIN) + path('M290,420 C300,400 500,400 510,420 C520,530 280,530 290,420Z', WHITE) + path('M370,246 C390,256 410,256 430,246 C450,290 470,300 460,330 C430,330 410,310 400,370 C390,310 370,330 340,330 C330,300 350,290 370,246Z', '#a5602e')
save('term.14', 'A baby, seen from the back', b + lead(590, 250, 440, 310) + lab(600, 240, 'brown fat, at|the neck and|between the|shoulders', 'start', 25), 'Brown fat lies under the skin. Here it is drawn on top.')

# ======== things needed
def need(key, items):
    n = len(items); cols = n if n < 4 else (n + 1) // 2; b = rect(20, 20, 760, 560, '#efdcb0', 20); rows = 1 if n < 4 else 2
    for k, (d, t) in enumerate(items):
        r = k // cols; inrow = cols if r == 0 else n - cols; x = 400 + (k % cols - (inrow - 1) / 2) * (720 / cols); y = 250 if rows == 1 else (140 if r == 0 else 400)
        b += d(x, y) + lab(x, y + 112, t, 'middle', 23)
    save('flow.' + key, '', b)
T_ = lambda x, y: tumbler(x, y + 70, 1); TH = lambda x, y: thermo(x - 12, y, 1.25, -40); WT = lambda x, y: watch(x, y, 62); PP = lambda x, y: sheet(x - 55, y - 72, 110, 144); PN = lambda x, y: pencil(x, y, 1.1, -35); NB = lambda x, y: book(x, y)
BO = lambda n: lambda x, y: ''.join(bottle(x + (k - (n - 1) / 2) * 34, y + 76, .62) for k in range(n)); BA = lambda n: lambda x, y: ''.join(flat(x + (k % 2) * 50 - 34, y - 30 + (k // 2) * 52, .62, -15, c) for k, c in zip(range(n), ('#ef8a8a', '#f2b430', '#7fb2d9', '#9ccc7a')))
def bowl(c): return lambda x, y: katori(x, y + 30, .9) + el(x, y - 12, 48, 13, c)
need('a1', [(T_, 'steel tumbler|of warm water'), (TH, 'fever thermometer,|if you have one')])
need('a4', [(lambda x, y: sheet(x - 90, y - 72, 180, 144), 'large sheet of paper'), (PN, 'pencil'), (lambda x, y: pencil(x, y - 46, 1.05, -12, '#d9534f') + pencil(x, y, 1.05, -12, BLUE) + pencil(x, y + 46, 1.05, -12, '#f08a24'), 'red, blue and orange|colour pencils')])
need('c1', [(T_, 'tumbler, 150 ml|warm water'), (lambda x, y: fan(x, y - 46, .72), 'fan'), (lambda x, y: path(f'M{x-45},{y-50} L{x+45},{y-50} L{x+40},{y+55} L{x-40},{y+55}Z', '#7fb2d9') + path(f'M{x+44},{y-25} q40,10 0,50', 'none', 9) + heat(x, y - 58, 30, 2) + spoon(x - 62, y + 74, .7), 'hot water|and a teaspoon'), (TH, 'thermometer'), (WT, 'watch'), (lambda x, y: el(x - 20, y - 50, 60, 14, STEEL) + path(f'M{x-58},{y-22} L{x-18},{y-22} L{x-18},{y+30} C{x-10},{y+48} {x+20},{y+40} {x+20},{y+60} C{x+10},{y+80} {x-58},{y+78} {x-58},{y+40}Z', '#d98a8a') + circ(x + 50, y, 22, WHITE) + circ(x + 68, y + 20, 22, WHITE) + circ(x + 40, y + 26, 22, WHITE), 'lid, sock,|cotton wool'), (lambda x, y: rect(x - 64, y - 30, 128, 90, STEEL, 12) + el(x, y - 30, 64, 15, '#e8ecf1') + tumbler(x + 84, y + 62, .5) + path(f'M{x-50},{y+4} L{x+26},{y+4} L{x+32},{y+54} L{x-56},{y+54}Z', '#eef7fc', 2) + path(f'M{x-34},{y+4} q22,-26 44,0', 'none', 3) + lab(x - 12, y + 38, 'bag', 'middle', 23), 'big vessel,|tumbler, bag')])
need('c2', [(BO(3), 'same-size bottles'), (BA(3), 'balloons'), (lambda x, y: bag(x - 46, y + 14, .8, '#e3b04b', 'yeast') + bag(x + 48, y + 14, .8, '#f6f2e6', 'sugar') + spoon(x - 50, y + 74, .6), 'yeast, sugar,|teaspoon'), (lambda x, y: rect(x - 74, y - 20, 148, 80, STEEL, 12) + el(x, y - 20, 74, 16, WAT) + heat(x, y - 32, 36, 3), 'vessel of|warm water'), (lambda x, y: blanket(x - 66, y - 46, 132, 96).replace('#8fa8d8', '#e3a0a0'), 'towel'), (lambda x, y: path(f'M{x-60},{y-60} q30,-30 60,0 t60,0', 'none', 5, HEAT) + ruler(x - 66, y - 36, 11, 10) + watch(x, y + 46, 32), 'string, ruler, watch')])
need('e1', [(BO(4), '4 bottles'), (BA(4), '4 balloons'), (lambda x, y: bag(x, y + 14, 1, '#e3b04b', 'yeast'), 'dry yeast'), (lambda x, y: bowl(WHITE)(x - 2, y), 'sugar'), (bowl('#dcb987'), 'atta'), (bowl('#b9793a'), 'one food|you choose'), (lambda x, y: tumbler(x - 24, y + 70, .8) + spoon(x + 20, y + 76, .5), 'warm water|and teaspoon'), (lambda x, y: path(f'M{x-50},{y-50} L{x+30},{y-50} L{x-4},{y+30} L{x-16},{y+30}Z', WHITE) + path(f'M{x+10},{y+50} q20,-30 40,0 t30,0', 'none', 5, HEAT) + ruler(x - 66, y + 42, 11, 6), 'paper funnel,|string, ruler')])
need('e2', [(TH, 'fever thermometer'), (WT, 'watch or phone|that shows seconds'), (lambda x, y: book(x - 20, y, .95) + pencil(x + 48, y, .7, -60), 'notebook, pencil'), (lambda x, y: el(x, y + 10, 84, 34, STEEL) + el(x, y + 6, 66, 24, '#eef1f5') + el(x - 22, y - 2, 26, 14, WHITE) + circ(x + 22, y + 2, 15, '#d9a441') + el(x + 2, y + 18, 18, 7, GRN), 'your usual lunch')])
need('p1', [(lambda x, y: ''.join(el(x + ((k * 37) % 90) - 45, y + ((k * 53) % 70) - 30, 10, 8, '#6f9a3a', k * 30) for k in range(25)), '25 whole green|moong seeds'), (lambda x, y: rect(x - 62, y - 20, 124, 72, STEEL, 12) + rect(x - 68, y - 40, 136, 24, '#e1e6ec', 8), 'steel dabba|with a lid'), (lambda x, y: rect(x - 56, y - 36, 112, 84, WHITE, 10) + ''.join(line([(x - 46, y - 20 + k * 18), (x + 46, y - 20 + k * 18)], 2, col_('#ccd3dd')) for k in range(4)), 'clean cloth or|cotton wool'), (lambda x, y: tumbler(x, y + 66, .95), 'water'), (lambda x, y: ruler(x - 78, y - 20, 13, 10), 'ruler'), (lambda x, y: book(x, y), 'notebook')])

# ======== steps
def label(x, y, t, c): return rect(x, y, 250, 90, c, 8) + big(x + 125, y + 57, t, 30)
LB = label(50, 130, 'BREAK DOWN', '#f9d3c4') + label(500, 130, 'BUILD UP', '#cfe3f7')
def card(x, y, t='', w=130, h=160, back=False): return rect(x, y, w, h, '#fffdf5' if not back else '#dfe8c8', 8) + (lab(x + w / 2, y + h / 2, t, 'middle', 24) if t else '')
save('setup.g1.0', '', LB + ''.join(card(335 - k * 4, 280 - k * 4) for k in range(5)) + big(384, 358, '24', 34) + lab(384, 400, 'cards', 'middle', 24) + lab(400, 510, 'the side without the answer is up'))
b = LB + card(335, 250, 'read|aloud') + kid(130, 585, 1.0, '#e07a3f', arms=(((-46, -110), (-50, -66)), ((56, -170), (50, -236)))) + kid(400, 690, 1.0, TEAL, bun=True, arms=(((-54, -176), (-60, -262)), ((54, -176), (60, -262)))) + kid(660, 585, 1.0, '#8f6fc0', arms=(((-56, -170), (-50, -236)), ((46, -110), (50, -66))))
save('setup.g1.1', 'One, two, three: point!', b)
b = LB + ''.join(card(40 + (k % 3) * 92, 240 + (k // 3) * 110, '', 84, 100, k in (4,)) for k in range(6)) + ''.join(card(490 + (k % 3) * 92, 240 + (k // 3) * 110, '', 84, 100, k in (1,)) for k in range(6)) + path('M225,400 C320,500 480,240 575,290', 'none', 6, HEAT) + arr(560, 284, 584, 292, HEAT) + big(400, 420, '?', 60, HEAT)
save('setup.g1.2', '', b + lab(400, 520, 'Which card here could give the energy|for which card there?'))
def body3(x=40, y=110, w=440, h=400, st=4, bl=0, bo=0): return sheet(x, y, w, h) + ''.join(rect(x + 20 + k * (w - 30) / 3, y + 60, (w - 60) / 3, h - 90, c, 8) + big(x + 20 + k * (w - 30) / 3 + (w - 60) / 6, y + 40, t, 24) + ''.join(bean(x + 20 + k * (w - 30) / 3 + 30 + (j % 2) * 52, y + 110 + (j // 2) * 50, j * 40, 1.2) for j in range(n)) for k, (t, c, n) in enumerate((('BLOOD', '#f9d3c4', bl), ('STORE', '#faedb8', st), ('BODY', '#d5e8c6', bo))))
save('setup.g2.0', 'One sheet for each player', body3() + katori(630, 220, 1.1, 'HEAT') + lab(630, 265, 'one for everybody', 'middle', 23) + heap(620, 460, 22, 1, 6) + lab(630, 510, 'food pile', 'middle', 24))
b = ''
for k, (d, t, n) in enumerate((((1, 2), 'no food', 0), ((3, 4), 'a snack: 5 beans', 5), ((5, 6), 'a meal: 9 beans,|then 1 goes to HEAT', 9))): b += die(90, 150 + k * 110, d[0]) + die(155, 150 + k * 110, d[1]) + arr(195, 150 + k * 110, 245, 150 + k * 110) + lab(260, 158 + k * 110 - (14 if '|' in t else 0), t, 'start', 24) + ''.join(bean(555 + (j % 5) * 42, 138 + k * 110 + (j // 5) * 32, j * 30) for j in range(n))
save('setup.g2.1', 'Roll to eat', b + seg(50, 440, 750, 440, 3) + lab(60, 510, 'Then, in every round:', 'start', 25) + ''.join(bean(370 + k * 42, 500, k * 30) for k in range(3)) + arr(480, 502, 550, 502) + katori(640, 520, 1, 'HEAT'))
b = rect(50, 200, 180, 200, '#f9d3c4', 10) + big(140, 185, 'BLOOD', 26) + ''.join(bean(95 + k * 45, 300, k * 30, 1.3) for k in range(3)) + arr(250, 270, 440, 200) + ''.join(bean(310 + k * 44, 195 - k * 16, k * 30, 1.2) for k in range(2)) + rect(460, 110, 200, 170, '#d5e8c6', 10) + big(560, 145, 'BODY', 26) + big(560, 225, '+2', 44) + arr(250, 330, 470, 430) + bean(350, 420, 20, 1.2) + katori(580, 470, 1.3, 'HEAT') + lab(700, 455, '+1', 'start', 40)
save('setup.g2.2', 'Building once costs 3 beans', b)
save('setup.g2.3', 'Where did the beans go?', ''.join(rect(70 + k * 230, 170, 200, 220, c, 12) + big(170 + k * 230, 215, t, 30) + rect(110 + k * 230, 250, 120, 100, WHITE, 6) for k, (t, c) in enumerate((('HEAT', '#f9c9b0'), ('STORE', '#faedb8'), ('BODY', '#d5e8c6')))), 'Count the beans and write in your three numbers.')
AB = 'ABCD'; XB = (130, 310, 490, 670)
b = table(450) + ''.join(bottle(x, 450, 1.3, 0, l) for x, l in zip(XB, AB)) + path('M88,110 L172,110 L140,190 L138,236 L122,236 L120,190Z', WHITE) + spoon(215, 105, .9, -15, '#c9a06a') + lab(530, 130, '1 level teaspoon of yeast', 'middle', 24) + ''.join(flat(x, 525, .9, 0, c) for x, c in zip(XB, ('#ef8a8a', '#f2b430', '#7fb2d9', '#9ccc7a')))
save('setup.e1.0', '', b + lab(400, 48, 'The same yeast for every bottle', 'middle', 31))
b = table(400) + ''.join(bottle(x, 400, 1.3, 14, l, '#c9a06a') for x, l in zip(XB, AB)) + ''.join(lab(x, 455, t, 'middle', 24) for x, t in zip(XB, ('no food', 'sugar', 'atta', 'your food'))) + ''.join(spoon(x - 28, 515 + k * 36, .62, 0, c) for x, c in zip(XB[1:], (WHITE, '#dcb987', '#b9793a')) for k in range(2))
save('setup.e1.1', 'Only the food is different', b, '')
b = table(450) + bottle(250, 450, 1.5, 40, 'A') + turn(path('M290,70 L400,70 L395,170 L295,170Z', '#dff0f8') + path('M297,120 L395,120 L392,167 L299,167Z', WAT, 2), 300, 120, -38) + path('M256,140 C252,160 250,170 250,186', 'none', 9, WAT) + lab(30, 120, '100 ml|warm water|for every|bottle', 'start', 25) + bottle(590, 450, 1.5, 40, 'B') + limp(590, 450, 1.5) + hand(620, 196, .8, -10) + lab(664, 300, 'pull it|down over|the neck', 'start', 23)
save('setup.e1.2', '', b)
b = table(420) + ''.join(bottle(x, 420, 1.15, 52, l) for x, l in zip((90, 220, 350, 480), AB)) + lab(285, 470, 'Look at all four.') + watch(660, 150, 70, 10) + lab(660, 255, '10 minutes') + circ(660, 400, 90, '#f4ecd2') + line([(595, 470), (540, 540)], 16) + big(660, 425, '?', 76) + lab(680, 540, 'froth? bubbles?', 'middle', 24)
save('setup.e1.3', 'The first look', b)
b = bottle(200, 560, 1.5, 60) + full(200, 300, 100) + path('M101,190 C130,222 270,222 299,190', 'none', 8, BLUE) + lead(330, 130, 300, 188) + lab(340, 125, 'string round the|widest part', 'start', 25) + path('M420,360 L760,360', 'none', 8, BLUE) + ruler(408, 372, 17, 20) + lab(590, 340, 'then lay it along a ruler', 'middle', 24)
save('setup.e1.4', 'How to measure a balloon', b, '')
save('setup.e1.5', 'Your table', grid(60, 110, [180, 170, 165, 165], [90, 75, 75, 75, 75], [['Bottle', 'my guess', 'at 20 min|(cm)', 'at 30 min|(cm)'], ['A: no food', '', '', ''], ['B: sugar', '', '', ''], ['C: atta', '', '', ''], ['D: my food', '', '', '']]), 'Which grew, and which didn\'t? Why?')
b = limb([(60, 330), (430, 330)], 92, SKIN) + rect(400, 270, 130, 120, SKIN, 40) + ''.join(limb([(510, 292 + k * 26), (640, 288 + k * 28)], 20, SKIN) for k in range(4)) + limb([(440, 285), (500, 222)], 22, SKIN) + limb([(330, 130), (352, 300)], 24, '#c98a5b') + limb([(368, 124), (388, 296)], 24, '#c98a5b') + rect(300, 50, 110, 100, '#c98a5b', 30) + lab(430, 150, 'two fingers,|below the thumb', 'start', 25) + watch(150, 160, 68, 30) + lab(150, 262, '30 seconds', 'middle', 24)
save('setup.e2.0', '', b, 'Count for 30 seconds, then double the number.')
b = sitter(thermo(300, 262, .9, 0))
save('setup.e2.1', 'Thermometer in the armpit, arm down', b + lead(180, 205, 250, 250) + lab(150, 160, 'hold still|till it beeps', 'middle', 25))
def days(t, l):
    b = seg(70, 300, 740, 300, 6); pts = (150, 480, 690); tt = ('first|clock time', 'second|clock time', 'third|clock time')
    b += ''.join(circ(x, 300, 24, '#f9d79a') + lab(x, 220, 'measure', 'middle', 25) + lab(x, 360, s, 'middle', 23) for x, s in zip(pts, tt)); x = 290 if l else 690; y = 300 if l else 470
    return b + el(x, y, 52, 24, STEEL) + el(x, y - 3, 38, 15, WHITE) + lab(x, y + 56, 'lunch', 'middle', 26, HEAT)
save('setup.e2.2', 'Day 1', days(1, True) + lab(400, 500, 'The second time is 30 minutes after you finish,|and the third is 60 minutes after you finish.', 'middle', 24))
save('setup.e2.3', 'Day 2', days(2, False) + lab(330, 490, 'The same three clock times|as on day 1. Lunch comes last.', 'middle', 24))
b = ''.join(grid(x, 150, [130, 110, 110], [60, 80, 80, 80], [[t, 'pulse', 'warmth'], ['first', '', ''], ['second', '', ''], ['third', '', '']]) for x, t in ((40, 'Day 1'), (410, 'Day 2'))) + lab(215, 500, 'with lunch', 'middle', 26, HEAT) + lab(585, 500, 'no lunch yet', 'middle', 26, BLUE)
save('setup.e2.4', 'Side by side', b + ''.join(path(f'M392,{250 + k * 80} L408,{250 + k * 80}', 'none', 6, HEAT) for k in range(3)))
b = table(470) + kid(300, 700, 1.9, TEAL, bun=True, arms=(((-56, -140), (-30, -184)), ((66, -124), (96, -190)))) + tumbler(482, 470, 1.15, '#f7b27a')
save('setup.a1.0', 'Feel both, and guess', b + heat(530, 300, 46, 2) + lab(600, 400, 'warm water', 'start', 25) + lead(150, 280, 236, 345) + lab(130, 235, 'palm on|your cheek', 'middle', 25))
save('setup.a1.1', 'Wait for one hour', table(430) + tumbler(280, 430, 1.6, '#f7b27a') + watch(560, 220, 90, 59.9) + lab(560, 360, '1 hour') + lab(280, 500, 'Nobody touches the water.'))
b = rect(90, 90, 620, 430, '#eef3e2', 10) + rect(90, 440, 620, 80, WOOD, 0) + tumbler(560, 440, 1.3) + kid(250, 505, 1.3, TEAL, bun=True) + big(410, 320, '?', 90, HEAT)
save('setup.a1.2', 'The same room for one hour', b)
b = kid(330, 540, 1.9, '#e07a3f', arms=(((-60, -112), (22, -104)), ((62, -124), (6, -112)))) + watch(600, 260, 74, 30) + lab(600, 375, '30 seconds') + lab(600, 440, 'double it and|write it down')
save('setup.a2.0', 'Your pulse before', b)
b = rect(90, 80, 60, 460, '#d9c7a8', 0) + rect(90, 530, 660, 30, '#b9a27c', 0) + limb([(200, 385), (340, 385)], 46, '#4b5f8a') + limb([(340, 385), (340, 500)], 40, '#4b5f8a') + rect(322, 500, 80, 28, '#6b4a3a', 12) + rect(154, 210, 84, 200, '#e07a3f', 30) + circ(204, 160, 46, SKIN) + path('M158,166 C150,100 250,96 250,150 C226,136 190,140 186,180Z', HAIR) + dot(228, 164, 5) + limb([(196, 250), (230, 330), (290, 352)], 24, SKIN)
b += lead(470, 200, 156, 240) + lab(480, 205, 'back flat on the wall', 'start', 24) + lead(470, 330, 350, 372) + lab(480, 330, 'thighs level|with the floor', 'start', 24) + lead(520, 480, 404, 512) + lab(530, 470, 'feet flat, one|step from the wall', 'start', 24)
save('setup.a2.1', 'Sit on nothing', b)
b = kid(330, 540, 1.9, '#e07a3f', arms=(((-58, -100), (-20, -46)), ((58, -100), (20, -46)))) + ''.join(circ(330 + m * 38, 540 - 46 * 1.9, 17, SKIN) for m in (-1, 1)) + lead(560, 330, 374, 446) + lab(570, 320, 'palms on|your thighs', 'start', 25)
save('setup.a2.2', 'Stand up and feel', b + lab(570, 440, 'Then count your|pulse again.', 'start', 25))
BX = [('brain', 40, 90), ('liver', 40, 225), ('kidneys', 40, 360), ('heart', 570, 90), ('muscles', 570, 225), ('fat', 570, 360), ('everything else', 290, 480)]
def beans(nums, title, key, extra=''):
    b = sheet(20, 70, 760, 520) + outline(400, 90, .8, '#f7ead9')
    for k, (t, x, y) in enumerate(BX):
        w = 190 if k < 6 else 220; b += rect(x, y, w, 105, WHITE, 10) + lab(x + w / 2, y + 28, t, 'middle', 24) + ''.join(bean(x + w / 2 + (j - (nums[k] - 1) / 2) * 38, y + 68, j * 25, 1.1) for j in range(nums[k]))
    save(key, title, b + extra)
beans([0] * 7, 'A body with seven boxes', 'setup.a3.0')
beans([0] * 7, 'Your guess', 'setup.a3.1', bean(128, 300, 20, 1.2) + hand(140, 300, .8, 24) + heap(620, 560, 14, .8, 5))
beans([4, 4, 2, 2, 4, 1, 3], 'The measured numbers', 'setup.a3.2')
b = brain(220, 250, 3.4) + ''.join(bean(110 + (k % 5) * 54, 410 + (k // 5) * 42, k * 30, 1.4) for k in range(13)) + lab(220, 110, 'the brain: 13 beans') + circ(590, 300, 130, WHITE) + big(590, 335, '?', 100, HEAT) + lab(590, 110, 'all the rest') + lab(590, 480, '20 beans altogether', 'middle', 25)
save('setup.a3.3', 'A child of about five', b)
b = sheet(130, 80, 540, 480) + idli(300, 170, 1.1) + lab(300, 230, 'idli') + spoon(480, 165, 1, 0, '#d9a441') + lab(510, 230, 'sambar') + big(400, 430, '?', 130, HEAT) + lab(400, 510, 'at eight tomorrow morning')
save('setup.a4.0', '', b)
def road(x1, y1, x2, y2): return arr(x1, y1, x2, y2, '#7d7f8c', 7)
b = sheet(15, 75, 770, 515) + big(215, 125, 'GLUCOSE', 28) + big(600, 125, 'AMINO ACIDS', 28)
for x0, x, n, t in ((140, 100, 1, 'broken down:|carbon|dioxide,|water'), (215, 245, 2, 'joined into|glycogen'), (290, 395, 3, 'made into|fat'), (560, 540, 4, 'joined into|your own|proteins'), (640, 690, 5, 'broken down,|urea leaves|in urine')): b += road(x0, 140, x, 250) + circ(x, 275, 22, '#f9e7ad') + big(x, 284, str(n), 26) + lab(x, 335, t, 'middle', 23)
save('setup.a4.1', 'Five roads', b + lungs(100, 510, .6) + lungs(690, 510, .6) + lab(390, 515, 'Roads 1 and 5 end at the lungs:|carbon dioxide is breathed out.', 'middle', 23))
b = pencil(160, 190, 1.5, 0, '#d9534f') + lab(310, 198, 'red: big molecules are broken down', 'start', 24) + pencil(160, 320, 1.5, 0, BLUE) + lab(310, 328, 'blue: small ones are joined', 'start', 24) + pencil(160, 450, 1.5, 0, '#f08a24') + turn(heat(350, 470, 60, 2), 350, 440, 0) + lab(400, 458, 'orange wavy line: heat comes out', 'start', 23)
save('setup.a4.2', 'What the colours stand for', b, 'Which colour does each road get?')
MO = '#6f9a3a'
random.seed(2)
b = table(440) + rect(90, 250, 380, 190, STEEL, 40) + el(280, 260, 190, 50, '#e8ecf1') + el(280, 268, 168, 38, '#cfe8f4') + ''.join(el(160 + (k % 7) * 40 + (k // 7) * 8, 250 + (k // 7) * 18, 12, 9, MO, k * 37) for k in range(20)) + el(620, 415, 110, 26, WHITE) + ''.join(el(560 + k * 30, 408 + (k % 2) * 8, 11, 8, MO, k * 37) for k in range(5)) + lab(280, 500, '20 seeds in water') + lab(620, 500, '5 dry seeds')
save('setup.p1.0', 'In the evening', b)
b = el(200, 280, 130, 88, '#efe6b4') + el(200, 280, 112, 72, '#f7f1cd') + path('M90,250 C120,190 280,190 312,250', 'none', 12, MO) + path('M150,300 C180,270 200,300 226,280 L246,262 M226,280 L250,290', 'none', 9, '#c8b24a') + lead(150, 440, 190, 290) + lab(150, 465, 'tiny plant') + lead(318, 162, 275, 245) + lab(300, 118, 'one thick half|(a seed leaf)', 'middle', 23)
b += rect(440, 270, 310, 170, STEEL, 20) + el(595, 275, 155, 44, WHITE) + ''.join(el(490 + (k % 7) * 36, 262 + (k // 7) * 18, 11, 8, MO, k * 37) for k in range(19)) + turn(rect(450, 150, 300, 34, '#e1e6ec', 10), 600, 166, -8) + lab(595, 485, 'wet cloth in the dabba,|lid on loosely', 'middle', 23)
save('setup.p1.1', '', b + lab(400, 48, 'One seed split open, and the others', 'middle', 31))
b = ruler(70, 380, 64, 10) + path('M82,330 C180,350 220,310 300,322 C400,340 480,300 590,318', 'none', 15) + path('M82,330 C180,350 220,310 300,322', 'none', 9, '#fbf7ea') + path('M300,322 C400,340 480,300 590,318', 'none', 9, '#e6e2b0') + el(600, 304, 24, 13, '#dcd489', -20) + el(606, 328, 24, 13, '#dcd489', 20) + lead(120, 230, 84, 326) + lab(130, 215, 'tip of the root') + path('M620,318 q20,-8 32,2', 'none', 8, '#d8d98a') + lead(650, 220, 654, 312) + lab(640, 205, 'tip of the shoot')
save('setup.p1.2', 'Lay it along the ruler', b, 'The root tip lies at 0. Read the number at the shoot tip.')
b = sheet(60, 110, 320, 380) + sheet(420, 110, 320, 380) + lab(220, 160, 'seed soaked|last night', 'middle', 26) + lab(580, 160, 'from today\'s|seedling', 'middle', 26) + big(220, 380, '?', 100, HEAT) + big(580, 380, '?', 100, HEAT)
save('setup.p1.3', 'Draw both pairs of seed leaves', b + pencil(400, 530, 1.1, -10))
b = table(450) + fan(120, 280, 1) + ''.join(path(f'M215,{y} q40,-16 80,0 t80,0', 'none', 4, '#7fb2d9') for y in (250, 290, 330)) + tumbler(470, 450, 1.4) + thermo(490, 215, 1, 105) + path('M610,350 L710,350 L704,450 L616,450Z', '#7fb2d9') + path('M709,372 q42,12 -2,52', 'none', 9) + heat(660, 335, 42, 2) + lab(660, 500, 'hot water:|a grown-up pours', 'middle', 23) + spoon(570, 235, .6, -20, WAT) + lab(470, 500, '150 ml', 'middle', 24) + lab(120, 510, 'fan on low', 'middle', 24)
save('setup.c1.0', 'Keep the water near 37 degrees', b)
b = table(430) + tumbler(140, 430, 1.3) + el(140, 256, 84, 15, STEEL) + lab(140, 490, 'steel plate|as a lid') + tumbler(400, 420, 1.15) + path('M300,262 L500,262 L484,430 L316,430Z', 'none', 7) + f'<path d="M300,262 L500,262 L484,430 L316,430Z" fill="{STEEL}" opacity=".45"/>' + lab(400, 490, 'inside a bigger|empty vessel') + tumbler(660, 430, 1.3) + path('M596,296 L724,296 L712,432 L608,432Z', '#d98a8a') + ''.join(line([(602, y), (718, y)], 3, col_('#f0c0c0')) for y in (320, 345, 370, 395)) + lab(660, 490, 'in a dry sock')
save('setup.c1.1', 'Choose one change', b)
def score(key, rows, unit): save(key, 'Your score sheet', grid(100, 120, [330, 270], [70, 100, 100, 100], [['test', unit]] + [[r, ''] for r in rows]))
score('setup.c1.2', ('bare tumbler', 'one usual idea', 'my own design'), 'teaspoons')
score('setup.c2.2', ('cool tap water', 'one usual idea', 'my own design'), 'balloon (cm)')
b = table(470) + bottle(230, 470, 1.7, 66) + limp(230, 470, 1.7) + spoon(430, 170, .9, 0, '#c9a06a') + lab(600, 178, 'yeast', 'start', 25) + spoon(430, 265, .9, 0, WHITE) + lab(600, 273, 'sugar', 'start', 25) + tumbler(440, 440, .9) + lab(510, 380, '100 ml of|cool tap water', 'start', 25)
save('setup.c2.0', 'The bottle to beat', b)
b = table(430) + bottle(140, 430, 1.25, 56, '', '#f7d9a8') + limp(140, 430, 1.25) + lab(140, 490, 'warm water|inside') + bottle(400, 420, 1.25, 56) + limp(400, 420, 1.25) + f'<rect x="300" y="340" width="200" height="88" fill="{WAT}" opacity=".6"/>' + path('M296,310 L504,310 L492,430 L308,430Z', 'none', 7) + heat(470, 300, 36, 2) + lab(400, 490, 'warm water|around it') + bottle(660, 430, 1.25, 56) + limp(660, 430, 1.25) + rect(596, 270, 128, 162, '#e3a0a0', 20) + lab(660, 490, 'a towel|around it')
save('setup.c2.1', 'Choose one change', b)
# ======== worksheet
b = outline(330, 75, 1.05) + path('M264,300 C262,345 266,370 272,385 L296,385 C284,350 284,320 284,300Z', FAT) + liver(315, 283, 1) + ''.join(el(330 + m * 38, 465, 13, 58, MUS) for m in (-1, 1))
b += ''.join(lead(x, y, x2, y2) + circ(x + (26 if x > 300 else -26), y, 26, WHITE) + big(x + (26 if x > 300 else -26), y + 10, n, 28) for x, y, x2, y2, n in ((560, 220, 352, 274, '1'), (560, 440, 378, 455, '2'), (130, 340, 276, 342, '3'))) + lab(110, 410, 'skin cut|open here', 'middle', 23)
save('ws.ws-stretch.8', 'Which store is it?', b)
WALL = lambda x, y: rect(x - 140, y - 150, 280, 180, '#ead9b8', 0) + rect(x - 140, y + 20, 280, 14, '#fffdf5', 0) + rect(x - 140, y + 34, 280, 44, '#b9a27c', 0)
need('a2', [(WALL, 'a bare wall with space|in front, and a floor|that is not slippery'), (lambda x, y: watch(x, y - 30, 80), 'watch that|shows seconds')])
# ======== pictures on the cards of Break or Build (kept in media/cards)
save('card.04', '', rect(260, 110, 280, 440, '#e6f3f8', 40) + path('M264,330 Q300,270 350,300 Q400,250 450,298 Q505,270 536,330 L536,510 Q536,546 500,546 L300,546 Q264,546 264,510Z', '#f0dcae') + ''.join(circ(x, y, r, '#fbf1d6') for x, y, r in ((310, 350, 16), (360, 335, 24), (425, 340, 18), (485, 350, 25), (330, 420, 26), (400, 410, 20), (460, 430, 28), (510, 410, 13), (300, 490, 18), (370, 490, 27), (440, 500, 17), (500, 495, 20))) + ''.join(circ(x, y, r, '#ffffff') for x, y, r in ((340, 235, 12), (400, 205, 15), (455, 240, 10), (380, 160, 8))) + path('M245,100 Q400,50 555,100 L555,128 Q400,160 245,128Z', '#e07a3f') + lead(620, 230, 418, 207) + lab(630, 225, 'gas|bubbles', 'start', 28) + lead(620, 420, 490, 430) + lab(630, 415, 'dough|with yeast', 'start', 28))
def legb(x, top, w, f):  # a leg from the side, its bones inside; the foot stands at y 510
    knee = (top + 500) / 2
    def bn(a, c): return limb([(x, a), (x, c)], w * .2, WHITE) + ''.join(circ(x + d * w * .13, y, w * .15, WHITE) for y in (a, c) for d in (-1, 1)) + seg(x, a, x, c, w * .17, WHITE)
    return limb([(x, top), (x, 500)], w, SKIN) + limb([(x, 500), (x + w * .7, 506)], w * .62, SKIN) + bn(top + w * .1, knee - w * .22) + bn(knee + w * .22, 486)
save('card.07', '', legb(210, 330, 84, 0) + legb(560, 130, 104, 0) + arr(330, 400, 450, 400, TEAL, 10) + lab(225, 575, 'a baby\'s leg', 'middle', 28) + lab(580, 575, 'the same leg later', 'middle', 28))

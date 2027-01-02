"""The pictures of sci.electricity.static-and-charge.L5: the opening, the cards, every step, the things needed and some flashcards.
python3 app/build/drawings_py/rw_static_and_charge_L5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red + is plus, blue - is minus; T is a top tape (blue strip), B a bottom tape (yellow strip)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, thin, dashed, tumbler, STEEL
from l45_h106 import balloon, comb
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, BLUE, WHITE, WOOD, SKIN, TT, BB, GREY, GLOW = '#d23c2a', '#2f6fb5', '#ffffff', '#d9a866', '#d9a07a', '#bfe0f2', '#f6d77a', '#8a93a5', '#ffd84d'
def save(key, title, body, foot=None, good=True):
    t = big(400, 52, title, 34 if len(title) < 40 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 52 else 24, TEAL if good else '#b3261e') if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(body + t + f))
def arrow(x1, y1, x2, y2, w=6, col=INK, h=18):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def both(x1, y1, x2, y2, w=4, col=INK): return arrow(x1, y1, x2, y2, w, col, 14) + arrow(x2, y2, x1, y1, w, col, 14)
def plus(x, y, r=14): return circ(x, y, r, RED) + big(x, y + r * .62, '+', r * 1.9, WHITE)
def minus(x, y, r=14): return circ(x, y, r, BLUE) + line([(x - r * .5, y), (x + r * .5, y)], r * .3, f'stroke="{WHITE}"')
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 12)
def tape(x, y, L=200, lean=0, s='', f=None, w=26):
    f = f or (BB if s.startswith('B') else TT); m = y + L * .55
    d = f'M{x},{y} Q{x},{m} {x + lean},{y + L}'
    b = path(d, w=w + 7, col=INK).replace('round', 'butt') + path(d, w=w, col=f).replace('round', 'butt')
    return b + rect(x - w / 2 - 3, y - 12, w + 6, 16, '#fff', 3) + (big(x + lean * .32, y + L * .45, s, 26) if s else '')
def bar(x1, x2, y, f=WOOD): return rect(x1, y, x2 - x1, 20, f, 4) + ''.join(thin(x, y + 2, x, y + 9, INK, 2) for x in range(int(x1) + 15, int(x2) - 5, 15))
def table(xe, y=250, x0=-20): return rect(x0, y, xe - x0, 26, '#b98550', 4) + rect(xe - 90, y + 26, 26, 514 - y, '#a5713f', 2)
def book(x, y, w=120, f='#7a9ccf'): return rect(x, y - 38, w, 38, f, 5) + thin(x + 6, y - 8, x + w - 6, y - 8, WHITE, 4)
def pencil(x1, x2, y): return rect(x1, y, x2 - x1 - 22, 14, '#f0b93a', 2) + poly([(x2 - 22, y), (x2, y + 7), (x2 - 22, y + 14)], '#f6dfb8')
def finger(x, y, L=190, s=1): return path(f'M{x + L},{y - 36} H{x + 30} Q{x - 6},{y - 34} {x - 6},{y} Q{x - 6},{y + 34} {x + 30},{y + 36} H{x + L} Z', SKIN) + path(f'M{x + 2},{y - 22} q14,-10 34,-6 q-4,18 -34,20', '#f6d5c0', 3)
def vcomb(x, y, h=150, f='#2a8a9a', left=True): # a comb held upright, its teeth to the left
    k = -1 if left else 1
    return rect(x - 14, y - h / 2, 28, h, f, 6) + ''.join(rect(x - 36 if left else x + 12, y - h / 2 + 6 + i * (h - 12) / 10, 24, 6, f, 2) for i in range(10))
def q(x, y, s=60, col=RED): return big(x, y, '?', s, col)
def bat(x, y, s=1): return g(rect(-60, -22, 112, 44, '#f6c744', 6) + rect(-60, -22, 30, 44, '#3a3f55', 6) + rect(52, -9, 12, 18, STEEL, 3), x, y, s)
def bulb(x, y, on=True): return (''.join(thin(x + 46 * math.cos(a), y + 46 * math.sin(a), x + 62 * math.cos(a), y + 62 * math.sin(a), '#e8a317', 5) for a in [i * math.pi / 4 - math.pi for i in range(5)]) if on else '') + circ(x, y, 34, GLOW if on else '#eef1f5') + rect(x - 15, y + 30, 30, 26, STEEL, 4)
def cloud(cx, cy, n, s, seed=1, c='#9cc3ea', r=4):
    R = random.Random(seed); b = ''
    for _ in range(n):
        d = min(abs(R.gauss(0, s)) + 20, s * 2.4); a = R.uniform(0, 6.283); b += dot(round(cx + d * math.cos(a), 1), round(cy + d * math.sin(a), 1), r, c)
    return b
def socket(x, y, s=1): return g(rect(-70, -80, 140, 160, '#f4f6fa', 14) + circ(0, -34, 13, INK) + circ(-32, 24, 10, INK) + circ(32, 24, 10, INK), x, y, s)
def zig(x1, y1, x2, y2, col='#f0a500', w=6):
    n = 6; pts = [(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n + (0 if i in (0, n) else (10 if i % 2 else -10))) for i in range(n + 1)]
    return line(pts, w + 5, f'stroke="{INK}"') + line(pts, w, f'stroke="{col}"')
def handle(x, y): return rect(x, y - 60, 20, 120, '#b08d57', 6) + rect(x - 62, y - 10, 70, 20, '#d3ad6e', 9)
def paper(x, y, w, h): return rect(x, y, w, h, WHITE, 6)
def grid(x, y, cols, rows, head, fs=23, hh=54, fills=None):
    """cols: widths, rows: heights; head: first-row words"""
    b = ''; yy = y
    for r, h in enumerate([hh] + rows):
        xx = x
        for c, w in enumerate(cols):
            b += rect(xx, yy, w, h, '#dfeaf6' if r == 0 else (fills or {}).get(r, WHITE), 0)
            if r == 0 and head[c]: b += ''.join(big(xx + w / 2, yy + hh / 2 + 8 + (i - (len(head[c].split('|')) - 1) / 2) * 26, t, fs) for i, t in enumerate(head[c].split('|')))
            xx += w
        yy += h
    return b

# ---------- opening ----------
b = bar(60, 740, 110) + tape(200, 140, 290, 0, 'T') + tape(310, 140, 290, 0, 'B') + tape(500, 140, 290, 0, 'T') + tape(610, 140, 290, 0, 'T') + q(255, 320, 80) + q(555, 320, 80)
b += big(255, 480, 'a top and a bottom strip', 27) + big(555, 480, 'two top strips', 27)
save('hook', 'Which way will they swing?', b, 'T is a top strip, B is a bottom strip')
save('intro.0', 'What is in the gap?', bar(200, 600, 120) + tape(320, 150, 300) + tape(480, 150, 300) + q(400, 340, 130), 'We see only air, and still the strips move')
b = table(300) + bar(130, 460, 230) + book(140, 230) + tape(444, 262, 220, 0, 'T') + vcomb(560, 410) + both(464, 510, 520, 510) + big(560, 545, 'a rubbed comb', 27) + big(300, 180, 'a wooden ruler, held by a book', 26)
save('summary', 'The Two Tapes Test', b)

# ---------- card 0 ----------
def catom(cx, cy, n=6, seed=2):
    b = circ(cx, cy, 190, '#f2f8fd') + cloud(cx, cy, 420, 62, seed)
    for k in range(n): a = -math.pi / 2 + k * 2 * math.pi / n; b += minus(cx + (95 + 40 * (k % 2)) * math.cos(a), cy + (95 + 40 * (k % 2)) * math.sin(a), 13)
    b += circ(cx, cy, 44, '#fbe0da') + ''.join(plus(cx + 25 * math.cos(k * math.pi / 3), cy + 25 * math.sin(k * math.pi / 3), 11) for k in range(6))
    return b
b = comb(160, 170, 220) + big(160, 250, 'a comb', 28) + dashed([(190, 190), (370, 190)], GREY, 4) + dashed([(190, 190), (420, 460)], GREY, 4) + catom(520, 310)
b += big(160, 340, 'red +: a proton', 26, RED) + big(160, 378, 'blue −: an electron', 26, BLUE) + big(160, 430, 'big circle in the', 24) + big(160, 458, 'middle: the nucleus', 24)
save('expl.0.0', 'One atom inside the comb', b, 'Six plus and six minus: neutral (not to scale)')
def strip(x, y, p, m, f, w=300): return rect(x, y, w, 62, f, 6) + ''.join(plus(x + 30 + i * 46, y + 18, 11) for i in range(p)) + ''.join(minus(x + 24 + i * 42, y + 45, 11) for i in range(m))
b = big(205, 120, 'stuck together', 28) + strip(55, 200, 4, 4, TT) + strip(55, 262, 4, 4, BB) + big(205, 380, 'each has 4 plus, 4 minus', 25)
b += big(595, 120, 'pulled apart', 28) + strip(445, 150, 4, 6, TT) + strip(445, 330, 4, 2, BB) + arrow(595, 322, 595, 222, 6, BLUE) + big(690, 280, '2 minus went up', 23, BLUE)
b += big(595, 440, 'upper strip: too much minus', 25) + big(595, 475, 'lower strip: too little minus', 25)
save('expl.0.1', 'Two electrons change places', b, 'Really it is millions of them, and we draw only two')

# ---------- card 1 ----------
b = bar(40, 760, 100)
for x, a, c, l, w in ((140, 'T', 'T', 1, 'push apart'), (400, 'B', 'B', 1, 'push apart'), (660, 'T', 'B', -1, 'pull together')):
    k = 30 if l > 0 else 62
    b += tape(x - k, 130, 260, -45 * l if l > 0 else 44, a) + tape(x + k, 130, 260, 45 * l if l > 0 else -44, c) + big(x, 450, w, 29, RED if l > 0 else TEAL)
save('expl.1.0', 'Three meetings', b, 'Made the same way: push. Made in different ways: pull')
b = pan(25, 90, 365, 420) + pan(410, 90, 365, 420) + tape(160, 130, 270, -60, 'T') + vcomb(280, 320) + big(208, 480, 'T is pushed away', 28, RED) + tape(545, 130, 270, 58, 'B') + vcomb(690, 320) + big(593, 480, 'B is pulled', 28, TEAL)
save('expl.1.1', 'The same comb, two tapes', b)
# ---------- card 2 ----------
def near(tc, key, foot):
    sg, a, c = (minus, plus, minus) if tc == '-' else (plus, minus, plus)
    b = tape(200, 110, 340, 62, '', '#e8eef5' if tc == '-' else '#fbe9e5', 40) + ''.join(sg(x, y, 12) for x, y in ((201, 190), (204, 250), (213, 310), (229, 370), (250, 425)))
    b += finger(370, 410, 400) + ''.join(a(x, y, 13) for x, y in ((382, 400), (392, 430), (418, 392))) + ''.join(c(x, y, 13) for x, y in ((590, 394), (615, 428), (650, 400)))
    b += big(200, 76, 'a negative tape' if tc == '-' else 'a positive tape', 28) + big(590, 340, 'your finger', 28) + arrow(290, 480, 350, 480, 7, TEAL) + big(470, 490, 'pulled together', 27, TEAL)
    save(key, '', b, foot)
near('-', 'expl.2.0', 'Plus is left near the tape, and minus has moved further in')
near('+', 'expl.2.1', 'Minus has come near the tape, and plus is left further in')
# ---------- card 3 ----------
b = bar(420, 740, 110) + tape(560, 140, 290, -75, 'T') + tape(230, 140, 290, 0, 'B') + path('M120,70 q60,-30 120,10 q40,26 24,60 l-54,24 q-60,10 -90,-20 z', SKIN) + arrow(262, 380, 342, 380, 8, RED) + arrow(470, 380, 390, 380, 8, RED)
b += big(190, 480, 'held by a hand,', 27) + big(190, 514, "so it can't swing", 27) + big(560, 480, 'hangs freely,', 27) + big(560, 514, 'so it swings', 27)
save('expl.3.0', 'Both are pulled', b, 'The two arrows are equally long')
b = bar(140, 660, 110) + tape(270, 140, 290, 60, 'T') + tape(530, 140, 290, -60, 'B') + arrow(345, 400, 393, 400, 8, RED) + arrow(455, 400, 407, 400, 8, RED) + big(400, 500, 'both hang freely, so both swing', 28)
save('expl.3.1', 'Now nobody holds them', b, 'The two arrows are equally long')
# ---------- card 4 ----------
b = ''
for i in range(4):
    x = 40 + i * 185; b += pan(x, 120, 165, 150) + ''.join(minus(x + 82 + (k - i / 2) * 36, 180, 15) for k in range(i + 1)) + big(x + 82, 250, f'{i + 1}', 32)
b += pan(300, 340, 200, 150, '#f5f5f5') + minus(345, 400, 15) + minus(385, 400, 15) + path('M425,385 a15,15 0 0 0 0,30 z', BLUE) + big(610, 425, '2 and a half', 27) + line([(290, 330), (510, 500)], 8, f'stroke="{RED}"') + line([(510, 330), (290, 500)], 8, f'stroke="{RED}"')
save('expl.4.0', 'Extra electrons on a thing', b, 'Only whole numbers, never a half')
b = rect(180, 130, 440, 24, '#e9b4aa', 4) + ''.join(plus(220 + i * 60, 142, 15) for i in range(7)) + rect(180, 450, 440, 24, '#b7cfe8', 4) + ''.join(minus(220 + i * 60, 462, 15) for i in range(7))
b += circ(400, 300, 42, '#f2c14e') + ''.join(minus(400 + dx, 300 + dy, 11) for dx, dy in ((-16, -12), (16, -12), (0, 16))) + arrow(400, 250, 400, 178, 8, RED) + arrow(400, 350, 400, 422, 8, INK)
b += big(515, 220, 'plate pulls up', 26, RED) + big(530, 395, 'weight pulls down', 26) + big(245, 308, 'a drop of oil', 26) + big(85, 150, 'plus plate', 25) + big(90, 470, 'minus plate', 25)
save('expl.4.1', 'A drop that floats', b, 'The drop is really much smaller than a grain of salt')
# ---------- card 5 ----------
def cb(x, y, n, r=34): return circ(x, y, r, '#f3b2a8') + big(x, y + 11, str(n), 32)
b = ''
for y, a, c, f in ((160, 1, 1, 1), (300, 2, 1, 2), (440, 2, 2, 4)):
    L = 32 * f
    b += cb(280, y, a) + cb(400, y, c) + arrow(236, y, 236 - L - 8, y, 9, RED) + arrow(444, y, 444 + L + 8, y, 9, RED) + big(680, y + 10, f'push: {f}', 30, RED)
save('expl.5.0', 'More charge, stronger push', b, 'The number in a ball is how much charge it has')
b = ''
for y, cm, f in ((160, 1, 36), (310, 2, 9), (460, 3, 4)):
    d = cm * 80; x1, x2 = 340 - d / 2, 340 + d / 2; L = f * 3.6
    b += circ(x1, y, 26, RED) + big(x1, y + 11, '+', 34, WHITE) + circ(x2, y, 26, RED) + big(x2, y + 11, '+', 34, WHITE) + arrow(x1 - 32, y, x1 - 32 - max(L, 20), y, 8, RED, 14) + arrow(x2 + 32, y, x2 + 32 + max(L, 20), y, 8, RED, 14)
    b += thin(x1, y + 36, x1, y + 52) + thin(x2, y + 36, x2, y + 52) + thin(x1, y + 44, x2, y + 44) + big(340, y + 74, f'{cm} centimetre{"s" if cm > 1 else ""}', 25) + big(685, y + 10, f'push: {f}', 31, RED)
save('expl.5.1', 'Further apart, weaker push', b, '36 ÷ 4 = 9 and 36 ÷ 9 = 4')
b = rect(250, 200, 300, 290, '#e7f3fa', 20) + rect(380, 90, 40, 112, '#e7f3fa', 6) + rect(368, 74, 64, 20, WOOD, 5) + line([(400, 94), (400, 360)], 3, f'stroke="{INK}"') + line([(300, 372), (500, 348)], 8, f'stroke="{WOOD}"') + circ(300, 372, 20, RED) + big(300, 382, '+', 28, WHITE) + circ(500, 348, 12, STEEL)
b += line([(285, 200), (285, 300)], 5, f'stroke="{GREY}"') + circ(285, 312, 20, RED) + big(285, 322, '+', 28, WHITE) + path('M362,150 a38,12 0 1 0 74,4', w=5, col=TEAL) + arrow(436, 154, 430, 140, 5, TEAL, 12)
b += big(600, 150, 'a thin wire, and', 26) + big(600, 182, 'it gets twisted', 26) + big(130, 300, 'the ball that', 25) + big(130, 330, 'he held near', 25) + big(130, 390, 'the ball on', 25) + big(130, 420, 'the rod', 25) + big(660, 356, 'a small weight', 24) + big(660, 384, 'for balance', 24)
save('expl.5.2', "Coulomb's balance", b, 'The two balls push each other, and the rod turns')
# ---------- card 6 ----------
def halo(x, y, rs=(230, 170, 110)): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.15}" ry="{r}" fill="#5b9bd5" opacity=".2"/>' for r in rs)
b = halo(230, 320) + vcomb(230, 320, 150, left=False) + tape(385, 150, 240, -62, '') + tape(590, 150, 240, -10, '') + big(230, 435, 'the comb', 26) + big(415, 435, 'leans a lot', 26) + big(620, 435, 'leans a little', 26)
save('expl.6.0', 'The field around a comb', b, 'Dark blue: strong field. Light blue: weak field')
def star(cx, cy, out=True, n=12, r1=46, r2=165):
    b = ''
    for i in range(n):
        a = i * 2 * math.pi / n; c, s = math.cos(a), math.sin(a); p = (cx + r1 * c, cy + r1 * s, cx + r2 * c, cy + r2 * s); b += arrow(*(p if out else (p[2], p[3], p[0], p[1])), 4, GREY if not out else GREY, 14)
    return b + (circ(cx, cy, 36, RED) + big(cx, cy + 15, '+', 46, WHITE) if out else circ(cx, cy, 36, BLUE) + line([(cx - 17, cy), (cx + 17, cy)], 8, f'stroke="{WHITE}"'))
save('expl.6.1', 'Which way is a tiny plus pushed?', star(205, 290) + star(595, 290, False) + big(205, 510, 'away from plus', 28) + big(595, 510, 'towards minus', 28), 'Close together means strong, spread out means weak')
# ---------- card 7 ----------
def tiles(cx, cy, n, s=60, op=1): return ''.join(f'<rect x="{cx - n * s / 2 + i * s}" y="{cy - n * s / 2 + j * s}" width="{s}" height="{s}" fill="#ffe27a" fill-opacity="{op}" stroke="{INK}" stroke-width="4"/>' for i in range(n) for j in range(n))
b = f'<polygon points="70,290 620,193 620,387" fill="#fff2b8"/>' + rect(20, 268, 54, 44, '#56607a', 6) + big(60, 350, 'torch', 26)
b += tiles(240, 290, 1, 60) + tiles(410, 290, 2, 60, .6) + tiles(610, 290, 3, 64, .3)
for x, m, t in ((240, '1 metre', '1 tile'), (410, '2 metres', '4 tiles'), (610, '3 metres', '9 tiles')): b += big(x, 150, m, 28) + big(x, 440, t, 30, RED)
save('expl.7.0', 'The same light, more and more tiles', b, 'More tiles have to share it, so each one gets less')
# ---------- card 8 ----------
b = balloon(100, 300, 62, '#7aa7dc') + minus(70, 280) + minus(110, 262) + minus(118, 320) + minus(78, 335) + rect(270, 130, 400, 340, STEEL, 14) + rect(296, 156, 348, 288, '#fffdf5', 8)
b += ''.join(plus(283, y, 12) for y in (190, 250, 310, 370, 420)) + ''.join(minus(657, y, 12) for y in (190, 250, 310, 370, 420))
b += tape(470, 190, 130, 0, '', '#dfeaf6', 30) + minus(470, 240, 11) + minus(470, 285, 11) + arrow(500, 260, 600, 260, 9, RED) + arrow(440, 260, 340, 260, 9, BLUE)
b += big(545, 360, 'push of the', 24, RED) + big(545, 388, 'balloon', 24, RED) + big(385, 360, 'push of the', 24, BLUE) + big(385, 388, 'metal', 24, BLUE) + big(100, 440, 'negative', 25) + big(100, 470, 'balloon', 25)
save('expl.8.0', 'Two pushes that cancel', b, 'A metal box, cut open. The tape inside hangs still')
def head(x, y, s=1, hair='#2a2230', long=False): return g((path('M-50,-10 Q-58,70 -40,80 L40,80 Q58,70 50,-10 Z', hair) if long else '') + circ(0, 0, 46, SKIN) + path('M-48,0 Q-54,-54 0,-54 Q54,-54 48,0 Q22,-32 -48,0Z', hair) + dot(-16, 4, 5) + dot(16, 4, 5) + path('M-12,20 Q0,30 12,20', w=4), x, y, s)
bars = ''.join(thin(x, 150, x, 500, '#6d7687', 4) for x in range(270, 560, 29)) + ''.join(thin(250, y, 550, y, '#6d7687', 4) for y in range(185, 500, 35))
b = rect(-10, 505, 820, 110, '#c9a06a', 0) + path('M330,495 Q335,455 400,455 Q465,455 470,495 Z', '#39456b') + rect(355, 345, 90, 125, '#4caf7a', 24) + head(400, 300) + bars + rect(250, 145, 300, 360, 'none', 6, 'stroke-width="12"')
b += zig(120, 130, 245, 215, '#ffd84d', 9) + ''.join(minus(x, y, 13) for x, y in [(250, 230 + k * 62) for k in range(4)] + [(550, 200 + k * 70) for k in range(4)] + [(320, 145), (400, 145), (480, 145)]) + arrow(215, 290, 215, 480, 8, BLUE) + arrow(585, 250, 585, 480, 8, BLUE)
save('expl.8', 'The spark stays outside', b + big(110, 110, 'a big spark', 27) + big(110, 345, 'the charge', 26) + big(110, 377, 'runs down', 26) + big(110, 409, 'the metal', 26) + big(692, 345, 'and into', 26) + big(692, 377, 'the ground', 26) + big(400, 572, 'Inside, nothing pushes or pulls', 28))
b = rect(-10, -10, 820, 620, '#20263f', 0) + head(130, 250, 1.15, '#8f8a96', True) + head(675, 265, 1, long=True) + rect(75, 330, 110, 190, '#7a4a7f', 26) + rect(630, 335, 90, 185, '#3f8f86', 24)
b += rect(300, 120, 200, 190, '#d9c48a', 40) + rect(284, 150, 16, 130, '#a88a55', 4) + rect(500, 150, 16, 130, '#a88a55', 4) + line([(185, 375), (290, 235)], 40) + line([(185, 375), (290, 235)], 32, f'stroke="{SKIN}"')
b += poly([(312, 262), (488, 262), (512, 440), (288, 440)], '#ece0bd') + path('M312,262 H488', w=16, col='#35548f') + path('M312,262 H488', w=5, col='#9fd0ff') + line([(630, 385), (505, 440)], 36) + line([(630, 385), (505, 440)], 28, f'stroke="{SKIN}"')
b += big(400, 92, 'the roll', 28, WHITE) + big(400, 400, 'the tape', 28) + line([(492, 256), (560, 180)], 3, 'stroke="#ffffff"') + big(655, 150, 'a thin, faint', 27, '#9fd0ff') + big(655, 182, 'blue line', 27, '#9fd0ff')
save('story.3', '', b + big(400, 560, 'It glows only where the tape leaves the roll', 28, '#ffe9a8'))
# ---------- flashcards ----------
save('term.1', 'Rubbing a balloon', rect(330, 180, 330, 250, '#c9693c', 30) + ''.join(thin(350, 210 + k * 32, 640, 210 + k * 32, '#8d4524', 3) for k in range(7)) + balloon(258, 270, 90) + both(180, 130, 360, 130, 7, RED) + big(270, 105, 'rub', 28, RED) + big(495, 480, 'woollen cloth', 30), 'Where they touch, each slows the other down')
save('term.11', 'Two top tapes', bar(200, 600, 120) + tape(360, 150, 300, -90) + tape(440, 150, 300, 90) + arrow(385, 400, 335, 400, 7, RED) + arrow(415, 400, 465, 400, 7, RED), 'The same kind of charge, so they push apart')
W1 = [(470, 420), (680, 420), (680, 205), (412, 205)]; W2 = [(388, 205), (120, 205), (120, 420), (330, 420)]
loop = ''.join(line(w, 12) + line(w, 6, 'stroke="#c9772e"') for w in (W1, W2))
b = loop + rect(330, 390, 140, 60, '#f6c744', 6) + rect(330, 390, 34, 60, '#3a3f55', 6) + rect(470, 408, 12, 24, STEEL, 3) + big(345, 375, '-', 40) + big(470, 378, '+', 36) + bulb(400, 165) + ''.join(minus(x, y, 14) for x, y in ((120, 380), (120, 300), (120, 230), (200, 205), (280, 205), (520, 205), (600, 205), (680, 240), (680, 310), (680, 380), (600, 420), (530, 420), (210, 420), (280, 420)))
b += arrow(85, 370, 85, 260, 6, BLUE) + arrow(190, 165, 290, 165, 6, BLUE) + arrow(720, 260, 720, 370, 6, BLUE) + arrow(610, 465, 510, 465, 6, BLUE) + big(400, 490, 'battery', 27)
save('term.24', 'Current goes round a loop', b, 'The blue balls are electrons, moving all the way round')
b = rect(90, 130, 620, 70, '#f0c79a', 30) + ''.join(minus(160 + k * 96, 165, 17) for k in range(6)) + both(300, 245, 500, 245, 8, RED) + big(400, 290, 'the electrons go back and forth', 27)
b += line([(100, 430), (710, 430)], 3) + path('M100,430 ' + ' '.join(f'Q{125 + k * 100},330 {150 + k * 100},430 Q{175 + k * 100},530 {200 + k * 100},430' for k in range(6)), w=7, col='#4aa3df') + big(70, 385, 'forth', 25) + big(70, 485, 'back', 25)
save('term.28', 'Back and forth, 50 times a second', b, 'One wave is one swing forth and one swing back')
def says(x, y, w, t): return rect(x - w / 2, y - 48, w, 84, WHITE, 20) + poly([(x - 16, y + 34), (x + 16, y + 34), (x, y + 62)], WHITE) + line([(x - 13, y + 33), (x + 13, y + 33)], 7, f'stroke="{WHITE}"') + big(x, y + 4, t, 23)
save('term.33', 'A story told again and again', ''.join(head(x, 320, 1, long=k == 1) + says(x, 190, 236, 'He lit 200 lamps!') + (arrow(x + 90, 320, x + 165, 320, 7) if k < 2 else '') for k, x in enumerate((145, 400, 655))) + ''.join(big(400, 440 + k * 42, s, 30, RED) for k, s in enumerate(('Who saw it? Who wrote it down then?', 'Has anyone done it again?'))), 'Nobody can say')
# ---------- card 9 ----------
b = pan(25, 90, 365, 430) + pan(410, 90, 365, 430) + ''
b += path('M30,262 H150 Q184,264 184,296 Q184,330 150,332 H30 Z', SKIN) + handle(318, 296) + zig(190, 296, 254, 296) + minus(205, 250, 9) + minus(232, 246, 9)
b += big(208, 140, 'door handle', 30) + big(208, 190, 'thousands of volts', 27) + big(208, 420, 'a tiny bit of charge,', 26) + big(208, 455, "then it's over", 26)
b += socket(590, 300, .8) + ''.join(minus(500 - 0 + (i % 2) * 20 - 20, 240 + i * 26, 9) for i in range(5)) + ''.join(minus(680 + (i % 2) * 20, 240 + i * 26, 9) for i in range(5)) + line([(515, 225), (665, 375)], 11, f'stroke="{RED}"') + line([(665, 225), (515, 375)], 11, f'stroke="{RED}"')
b += big(592, 140, 'wall socket', 30) + big(592, 190, '230 volts', 27) + big(592, 420, 'the charge keeps', 26) + big(592, 455, 'coming: it can kill', 26, RED)
save('expl.9.0', 'How much charge comes?', b, 'Each blue dot stands for some charge')
# ---------- card 10 ----------
def spoon(x, y, L=330): return rect(x, y - 11, L - 90, 22, STEEL, 10) + el(x + L - 60, y, 70, 38, STEEL)
def plate(x, y, w): return path(f'M{x},{y} h{w} l-30,26 h{60 - w} z', '#f4c9d6')
b = plate(190, 400, 480) + spoon(240, 370) + comb(190, 200, 200) + ''.join(minus(110 + i * 32, 200, 11) for i in range(6)) + ''.join(plus(252 + i * 32, 370, 11) for i in range(3)) + ''.join(minus(500 + i * 30, 370, 11) for i in range(3))
b += arrow(360, 330, 470, 330, 6, BLUE) + big(520, 300, 'electrons move away', 26, BLUE) + big(200, 145, 'a negative comb', 27) + big(430, 480, 'a steel spoon on a plastic plate', 27)
save('expl.10.0', 'The comb pushes the electrons', b)
b = pan(20, 90, 375, 420) + pan(405, 90, 375, 420) + plate(50, 390, 320) + g(spoon(0, 0), 85, 365, .72) + g(comb(0, 0, 200), 105, 230, .7) + ''.join(minus(50 + i * 27, 230, 9) for i in range(5)) + ''.join(plus(97 + i * 26, 365, 9) for i in range(3))
b += g(finger(0, 0, 150), 318, 300, .62, -52) + minus(300, 356, 9) + minus(336, 288, 9) + minus(352, 262, 9) + arrow(285, 345, 312, 300, 4, BLUE, 12)
b += big(207, 140, 'touch the far end', 28) + big(207, 470, 'some electrons go into you', 24)
b += plate(435, 390, 320) + g(spoon(0, 0), 470, 365, .72) + ''.join(plus(x, 365, 9) for x in (490, 540, 590, 640, 680)) + big(592, 140, 'finger away, comb away', 28) + big(592, 470, 'the spoon stays positive', 25)
save('expl.10.1', 'Now some of them can leave', b)
# ---------- card 11 ----------
b = rect(250, 130, 36, 330, STEEL, 4) + rect(514, 130, 36, 330, STEEL, 4) + ''.join(plus(308, 165 + i * 52, 15) + minus(492, 165 + i * 52, 15) for i in range(6)) + big(400, 275, 'they pull', 27) + big(400, 307, 'each other', 27) + arrow(345, 340, 388, 340, 6, TEAL) + arrow(455, 340, 412, 340, 6, TEAL) + big(150, 300, 'metal sheet', 26) + big(650, 300, 'metal sheet', 26) + big(400, 500, 'air, plastic or glass in the gap', 27)
save('expl.11.0', 'A capacitor', b)
b = rect(210, 110, 300, 420, '#2b3350', 30) + rect(230, 150, 260, 340, '#dcecf8', 8) + ''.join(thin(230, 150 + i * 42.5, 490, 150 + i * 42.5, '#6f9fcf', 3) for i in range(1, 8)) + ''.join(thin(230 + i * 43.3, 150, 230 + i * 43.3, 490, '#6f9fcf', 3) for i in range(1, 6)) + circ(403, 320, 24, GLOW) + g(finger(0, 0, 300), 420, 330, 1, 20) + big(640, 210, 'the field changes', 26) + big(640, 242, 'only at this place', 26) + line([(560, 255), (425, 305)], 4, f'stroke="{INK}"') + big(105, 300, 'a grid', 26) + big(105, 332, 'under the', 26) + big(105, 364, 'glass', 26)
save('expl.11.1', 'How a phone knows where you touch', b)
# ---------- card 12 ----------
b = circ(400, 310, 74, GLOW) + big(400, 320, 'charge', 32)
def spoke(x, y, n, ic): return thin(400 + (x - 400) * .3, 310 + (y - 310) * .3, x, y, INK, 5) + circ(x, y, 72, WHITE) + ic + big(x, y + 102, n, 26)
b = spoke(160, 190, 'rubbed comb', comb(160, 180, 100)) + spoke(640, 190, 'battery', bat(640, 190, .8)) + spoke(160, 410, 'lightning', poly([(168, 360), (130, 420), (156, 420), (142, 462), (192, 398), (164, 398), (186, 360)], '#f6c744')) + spoke(640, 410, 'nerve', circ(616, 400, 20, '#e7b6c8') + path('M634,406 q24,20 60,8', w=6, col='#c77f9b') + ''.join(path(f'M{616 + 16 * math.cos(a):.0f},{400 + 16 * math.sin(a):.0f} l{18 * math.cos(a):.0f},{18 * math.sin(a):.0f}', w=5, col='#c77f9b') for a in (2, 3, 4, 5))) + spoke(400, 150, '', path('M346,150 q40,-34 84,0 l22,-18 v36 l-22,-18 q-44,34 -84,0 z', '#8aa08a') + circ(366, 146, 4, INK)) + big(400, 62, 'electric fish', 26) + b
save('expl.12.0', '', b, 'We meet it in many places, and it is the same charge')
# ---------- card 13 ----------
def rings(x, y, rs, col='#4aa3df'): return ''.join(path(f'M{x + r * math.cos(-.6):.0f},{y + r * math.sin(-.6):.0f} A{r},{r} 0 0 1 {x + r * math.cos(.6):.0f},{y + r * math.sin(.6):.0f}', w=7, col=col) for r in rs)
b = rect(130, 140, 18, 320, STEEL, 6) + rect(652, 140, 18, 320, STEEL, 6) + minus(139, 300, 20) + minus(661, 300, 20) + both(92, 230, 92, 370, 6, BLUE) + both(712, 230, 712, 370, 6, BLUE) + rings(139, 300, (110, 190, 270, 350)) + big(139, 500, 'this one is shaken', 25) + big(640, 500, 'this one begins to shake', 25)
save('expl.13.0', 'A ripple in the field', b, 'The ripple goes out at the speed of light')
# ---------- card 14 ----------
b = ''.join(circ(160 + i * 96, 200, 46, '#f0c3a5') + plus(160 + i * 96, 192, 12) + minus(140 + i * 96, 232, 11) + minus(180 + i * 96, 232, 11) for i in range(6)) + ''.join(circ(160 + i * 96, 410, 46, '#d7b384') + plus(160 + i * 96, 418, 12) + minus(140 + i * 96, 378, 11) + minus(180 + i * 96, 378, 11) for i in range(6))
b += ''.join(arrow(208 + i * 192, 300, 208 + i * 192, 262, 7, RED, 14) + arrow(208 + i * 192, 312, 208 + i * 192, 350, 7, RED, 14) for i in range(3)) + big(400, 130, 'atoms of your finger', 28) + big(400, 500, 'atoms of the table', 28)
save('expl.14.0', 'Where a finger presses a table', b, 'The minus signs push each other away')
# ---------- card 15 ----------
def wire(y): return rect(60, y - 34, 680, 68, '#f0c79a', 30)
b = big(400, 130, 'DC, from a battery', 29) + wire(190) + ''.join(minus(120 + i * 130, 190, 15) + arrow(142 + i * 130, 190, 190 + i * 130, 190, 6, BLUE, 13) for i in range(5)) + big(400, 265, 'always the same way', 26)
b += big(400, 350, 'AC, from the wall', 29) + wire(410) + ''.join(both(88 + i * 130, 434, 152 + i * 130, 434, 5, BLUE) + minus(120 + i * 130, 402, 15) for i in range(5)) + big(400, 485, 'this way and back, 50 times a second', 26)
save('expl.15.0', 'Two kinds of current', b)
def motor(cx, hot):
    b = circ(cx, 280, 112, '#eceff5')
    for k in range(4):
        a = -math.pi / 2 + k * math.pi / 2; x, y = cx + 84 * math.cos(a), 280 + 84 * math.sin(a); b += rect(x - 22, y - 22, 44, 44, RED if k == hot else '#cfd5e0', 8)
    a = -90 + 90 * hot; return b + g(rect(-46, -12, 92, 24, '#8a93a5', 8) + dot(36, 0, 8, GLOW), cx, 280, 1, a) + circ(cx, 280, 7, INK)
b = motor(140, 0) + motor(400, 1) + motor(660, 2) + big(140, 440, 'top coil pulls', 26) + big(400, 440, 'then the right one', 26) + big(660, 440, 'then the bottom one', 26) + big(400, 490, 'the bar in the middle follows', 27) + arrow(262, 200, 286, 200, 6) + arrow(520, 200, 544, 200, 6)
save('expl.15.1', "Tesla's motor, seen from the front", b, 'Red: the coil that pulls hardest just now')
# ---------- card 16 ----------
b = halo(190, 190, (260, 190, 120)) + rect(155, 230, 70, 250, '#d98a4a', 4) + ''.join(thin(155, 240 + i * 15, 225, 234 + i * 15, INK, 2) for i in range(16)) + rect(120, 480, 140, 34, '#8a6a4a', 5) + el(190, 200, 78, 32, STEEL)
b += ''.join(line(p, 5, 'stroke="#7a4fd0"') for p in ([(120, 190), (90, 160), (96, 140), (62, 118)], [(160, 172), (150, 140), (166, 124), (152, 96)], [(222, 174), (240, 140), (230, 122), (262, 100)]))
def tube(x, y, on): return rect(x - 11, y - 75, 22, 150, '#fff6a8' if on else '#dfe3ea', 10) + (''.join(thin(x + s * 20, y + d, x + s * 36, y + d, '#e8a317', 4) for s in (-1, 1) for d in (-50, 0, 50)) if on else '')
b += tube(400, 230, True) + tube(660, 230, False) + big(400, 350, 'near: it glows', 27) + big(660, 350, 'far: it is dark', 27) + big(530, 430, 'The blue shade is the field.', 25) + big(530, 464, 'It changes thousands of times a second.', 23) + big(190, 545, 'Tesla coil', 27)
save('expl.16.0', 'A glass tube with no wire', b)
# ---------- card 17 ----------
def tick(x, y): return line([(x - 20, y), (x - 5, y + 17), (x + 24, y - 20)], 10, 'stroke="#2e8b57"')
def cross(x, y): return line([(x - 18, y - 18), (x + 18, y + 18)], 10, f'stroke="{RED}"') + line([(x + 18, y - 18), (x - 18, y + 18)], 10, f'stroke="{RED}"')
b = grid(40, 110, [320, 200, 200], [100, 100, 100], ['', 'his motor', '200 lamps|from 26 miles'], 25, 84)
for i, t in enumerate(('Who saw it?', 'Written down then?', 'Done again?')): b += big(200, 254 + i * 100, t, 29) + tick(460, 244 + i * 100) + cross(660, 244 + i * 100)
save('expl.17.0', 'Three questions', b, 'Tick: we know. Cross: nobody knows of any')
# ---------- card 18 ----------
def tower(x, y=400, h=190): return line([(x - 30, y), (x, y - h), (x + 30, y)], 5) + line([(x - 46, y - h + 30), (x + 46, y - h + 30)], 5) + line([(x - 20, y - 70), (x + 20, y - 70)], 4)
b = f'<rect x="0" y="400" width="800" height="200" fill="#cfe3b4"/>' + rect(20, 300, 110, 100, '#b9c3d3', 6) + poly([(20, 300), (20, 262), (56, 300), (56, 262), (92, 300), (92, 262), (130, 300)], '#b9c3d3') + rect(170, 340, 60, 60, '#8a93a5', 6) + rect(590, 300, 60, 60, '#8a93a5', 6) + rect(614, 360, 12, 40, WOOD, 1)
b += tower(300) + tower(410) + tower(520) + line([(200, 340), (254, 240), (346, 240), (364, 240), (456, 240), (474, 240), (566, 240), (620, 300)], 4, f'stroke="{RED}"') + line([(130, 360), (170, 360)], 4) + line([(650, 330), (690, 330)], 4) + rect(690, 320, 90, 80, '#f3c9a0', 4) + poly([(680, 320), (735, 272), (790, 320)], '#c0563c')
b += big(75, 440, 'power', 24) + big(75, 466, 'station', 24) + big(212, 440, 'voltage', 24) + big(212, 466, 'goes up', 24) + big(410, 440, 'very high voltage,', 24) + big(410, 466, 'little heat is lost', 24) + big(608, 440, 'voltage', 24) + big(608, 466, 'goes down', 24) + big(735, 440, 'home', 24) + big(735, 466, '230 volts', 24) + big(410, 180, 'hundreds of kilometres', 26) + both(250, 200, 570, 200)
save('expl.18.0', 'The long way to your home', b, 'The two grey boxes are transformers')
# ---------- card 19 ----------
b = f'<rect width="800" height="600" fill="#27335c"/><rect y="450" width="800" height="150" fill="#6d8f5a"/>' + line([(95, 450), (130, 240), (165, 450)], 8, 'stroke="#d5dae6"') + line([(108, 380), (152, 380)], 6, 'stroke="#d5dae6"') + path('M70,240 a60,50 0 0 1 120,0 z', '#c9ced8')
b += ''.join(f'<circle cx="130" cy="225" r="{r}" fill="none" stroke="#ffd84d" stroke-width="{w}" opacity="{o}"/>' for r, w, o in ((60, 9, 1), (130, 8, .7), (270, 7, .45), (390, 6, .28), (530, 5, .16))) + f'<rect y="450" width="800" height="150" fill="#6d8f5a"/>' + bulb(690, 380, False) + big(130, 500, 'the tower', 27, WHITE).replace('stroke-width:0', 'stroke-width:0') + big(690, 500, 'a lamp far away', 27, WHITE) + big(400, 560, 'A field that spreads to all sides: the further, the thinner', 26, WHITE)
save('expl.19.0', '', b)
b = rect(300, 440, 260, 70, '#e7eaf2', 14) + rect(385, 395, 90, 60, '#e7eaf2', 8) + rect(396, 150, 68, 220, '#8cc3ec', 22) + rect(410, 90, 40, 66, WHITE, 8) + ''.join(thin(416 + i * 9, 72, 416 + i * 9, 92, TEAL, 4) for i in range(4))
b += ''.join(el(430, y, 26, 6, '#e0924a') for y in (326, 338, 350)) + ''.join(el(430, y, 34, 7, '#e0924a') for y in (412, 424, 436)) + ''.join(arrow(x, 402, x, 372, 5, '#d08a00', 11) for x in (412, 430, 448))
b += big(640, 340, 'coil in the brush', 26) + big(640, 432, 'coil in the stand', 26) + big(200, 375, 'a few millimetres', 26) + big(200, 405, 'of plastic', 26) + thin(330, 385, 395, 385)
save('expl.19.1', 'A toothbrush on its stand', b, 'Over a gap this small it works well')
# ---------- card 20 ----------
b = line([(60, 300), (750, 300)], 7)
for x, y, yr, n, l1, l2 in ((135, 1, '1895', 'Bose, Kolkata', 'signals through', 'walls, detectors'), (310, -1, '1895', 'Popov, Russia', 'a receiver that', 'notices lightning'), (485, 1, '1897', 'Tesla, America', 'patents for', 'tuned circuits'), (660, -1, '1901', 'Marconi, from Italy', 'a signal across', 'the Atlantic Ocean')):
    top = 340 if y > 0 else 120
    b += circ(x, 300, 15, GLOW) + pan(x - 126, top, 252, 140) + thin(x, 315 if y > 0 else 260, x, 340 if y > 0 else 285) + big(x, top + 38, n, 26, TEAL) + big(x, top + 76, l1, 23) + big(x, top + 106, l2, 23) + big(x, 276 if y > 0 else 345, yr, 27)
save('expl.20.0', 'Four people, four parts of radio', b)
# ---------- card 21 ----------
def scale(cx, tilt, lab):
    a, c = (cx - 120, 220 + tilt), (cx + 120, 220 - tilt); b = rect(cx - 7, 210, 14, 240, WOOD, 3) + rect(cx - 60, 446, 120, 18, WOOD, 4) + line([a, c], 9)
    for (x, y) in (a, c): b += line([(x, y), (x - 44, y + 80)], 3) + line([(x, y), (x + 44, y + 80)], 3) + path(f'M{x - 52},{y + 80} h104 q-10,26 -52,26 q-42,0 -52,-26 z', STEEL)
    return b + big(cx, 130, lab, 29) + plus(a[0], a[1] + 54, 24) + minus(c[0], c[1] + 66, 11)
save('expl.21.0', 'A proton and an electron', scale(200, 50, 'how heavy?') + scale(600, 0, 'how much charge?') + big(200, 510, '1,836 times as heavy', 27) + big(600, 510, 'exactly the same', 27), 'Red is the proton, blue is the electron. Why equal?')

# ---------- steps: e1 ----------
def hang(s='T', L=220, lean=0, x=444): return table(300) + bar(130, 460, 230) + book(140, 230) + (tape(x, 262, L, lean, s) if s else '')
b = f'<rect x="0" y="330" width="800" height="30" fill="#b98550" stroke="{INK}" stroke-width="4"/><rect x="0" y="130" width="800" height="200" fill="#d7b384"/>' + rect(165, 210, 30, 250, WOOD, 4) + ''.join(thin(167, 216 + i * 16, 177, 216 + i * 16, INK, 2) for i in range(15)) + rect(115, 170, 130, 90, '#7a9ccf', 6) + rect(597, 230, 14, 175, '#f0b93a', 2) + poly([(597, 405), (604, 428), (611, 405)], '#f6dfb8') + rect(540, 170, 130, 90, '#c98a8a', 6)
b += big(180, 222, 'book', 26) + big(605, 222, 'book', 26) + big(180, 500, 'wooden ruler', 27) + big(605, 500, 'pencil', 27) + both(215, 420, 580, 420) + big(398, 462, 'half a metre', 27) + big(400, 300, 'table, seen from above', 25)
save('setup.e1.0', 'Two places to hang a tape', b)
def quad(items):
    b = ''
    for i, (t, ic) in enumerate(items): x, y = 25 + (i % 2) * 385, 90 + (i // 2) * 235; b += pan(x, y, 365, 220) + g(ic, x, y) + big(x + 182, y + 202, f'{i + 1}. {t}', 25)
    return b
def flat(x, y, f, s, L=200): return rect(x, y, L, 26, f, 2) + rect(x + L, y - 10, 30, 26, WHITE, 3) + big(x + L + 15, y + 12, s, 23)
TB = rect(20, 130, 325, 22, '#d7b384', 2)
save('setup.e1.1', 'How to make a pair', quad([('B on the table', TB + flat(60, 104, BB, 'B')), ('T on top of B', TB + flat(60, 104, BB, 'B') + flat(90, 78, TT, 'T')), ('lift, slide a finger down', g(rect(0, 0, 200, 18, BB, 2) + rect(0, -18, 200, 18, TT, 2), 60, 70) + g(finger(0, 0, 130), 150, 116, .6, 35)), ('pull them apart quickly', g(rect(0, 0, 170, 20, TT, 2), 110, 80, 1, -22) + g(rect(0, 0, 170, 20, BB, 2), 110, 82, 1, 22) + arrow(290, 25, 325, 12, 6, RED) + arrow(290, 150, 325, 162, 6, RED))]))
def side(x, holder, s, name): # the table from the side: one thing sticks out, one tape hangs from its end, the comb comes near
    b = table(300) + holder + book(170, 236) + tape(450, 262, 220, 0, s) + vcomb(560, 375) + q(499, 395, 62) + big(390, 205, name, 34)
    return f'<svg x="{x}" y="90" width="365" height="330" viewBox="80 155 545 493">{rect(0, 0, 700, 900, WHITE, 0)}{b}{big(460, 545, 'the rubbed comb', 34)}</svg>' + rect(x, 90, 365, 330, 'none', 12)
save('setup.e1.2', 'What will the comb do?', side(25, bar(130, 466, 230), 'T', 'ruler') + side(410, pencil(130, 485, 236), 'B', 'pencil'), 'Guess for T, and guess for B, before you test it')
b = ''
for x, a, c in ((140, 'T1', 'B1'), (400, 'T1', 'T2'), (660, 'B1', 'B2')): b += pan(x - 120, 95, 240, 420) + bar(x - 95, x + 5, 130) + tape(x - 50, 176, 215, 0, a, w=40) + tape(x + 50, 176, 215, 0, c, w=40) + q(x, 320, 52) + big(x, 480, f'{c} near {a}', 28)
save('setup.e1.3', 'Three meetings to try', b, 'Hold them 3 centimetres apart, and do each one three times')
b = ''
for x, s in ((210, 'T'), (595, 'B')): b += pan(x - 185, 95, 370, 420) + bar(x - 150, x - 20, 130) + tape(x - 50, 160, 240, 0, s) + vcomb(x + 90, 340) + both(x - 28, 430, x + 48, 430) + big(x + 10, 470, '3 centimetres', 25)
save('setup.e1.4', 'First near T, then near B', b, 'Write down what each tape does')
save('setup.e1.5', 'Your finger, not rubbed on anything', hang() + finger(520, 420, 300) + both(464, 480, 512, 480) + big(560, 520, '3 centimetres', 26), 'First near T, then near B')
b = ''
for i, (a, c) in enumerate((('pushed one,', 'pulled the other'), ('pulled both', ''), ('pushed both', ''))): b += pan(25 + i * 255, 110, 240, 400) + big(145 + i * 255, 155, a, 26) + big(145 + i * 255, 187, c, 26) + ''.join(thin(50 + i * 255, 260 + k * 60, 240 + i * 255, 260 + k * 60, '#9aa3b5', 3) for k in range(4))
save('setup.e1.6', 'Where does each thing go?', b, 'comb, balloon, plastic ruler, finger')
save('setup.e1.7', 'A shorter strip is lighter', tape(260, 130, 330, 0, '') + tape(500, 130, 220, 0, '') + both(310, 130, 310, 460) + both(550, 130, 550, 350) + big(400, 300, '12 cm', 29) + big(630, 250, '8 cm', 29), 'Damp day: 8 centimetres, and a quick pull')
# ---------- e2 ----------
def chair(x, y): return rect(x, y, 300, 300, '#c98f55', 10) + paper(x + 22, y + 20, 256, 250) + ''.join(thin(x + 22 + i * 21.3, y + 20, x + 22 + i * 21.3, y + 270, '#a9c3dd', 3) for i in range(1, 12))
b = chair(300, 200) + table(250, 220) + bar(90, 460, 200) + book(100, 200) + tape(450, 232, 185, 0, '') + big(450, 462, '0', 32, RED) + big(700, 300, 'lined paper', 25) + big(700, 330, 'on the back', 25) + big(700, 360, 'of a chair', 25)
save('setup.e2.0', 'The tape in front of the lines', b, 'The paper is 10 centimetres behind the tape')
b = grid(140, 110, [260, 260], [85] * 4, ['distance', 'my guess'], 28, 60) + ''.join(big(270, 224 + i * 85, f'{n} centimetres', 29) + q(530, 228 + i * 85, 36, GREY) for i, n in enumerate((16, 8, 4, 2)))
save('setup.e2.1', 'How far will it lean?', b)
b = bar(40, 220, 130) + tape(200, 162, 240, 0, '') + balloon(560, 360, 80, '#e8593b') + both(224, 400, 474, 400, 5) + big(350, 385, '16 cm', 30)
save('setup.e2.2', 'Measure from the balloon to the tape', b, 'Then 8 cm, then 4 cm, then 2 cm')
def axes(x0, y0, x1, y1): return arrow(x0, y1, x0, y0, 5, INK, 14) + arrow(x0, y1, x1, y1, 5, INK, 14)
b = axes(150, 110, 740, 470) + ''.join(thin(150, 470 - i * 65, 720, 470 - i * 65, '#c9ced8', 2) for i in range(1, 5)) + ''.join(big(230 + i * 130, 505, f'{n} cm', 27) for i, n in enumerate((16, 8, 4, 2))) + big(75, 260, 'how far', 25) + big(75, 290, 'it leaned', 25) + big(75, 320, '(cm)', 25)
save('setup.e2.3', 'One bar for each distance', b, 'How far away the balloon was')
# ---------- a1 ----------
def tap(x): return rect(x - 200, 110, 190, 40, STEEL, 10) + rect(x - 30, 110, 50, 74, STEEL, 10) + rect(x - 120, 80, 50, 34, STEEL, 8)
b = tap(330) + rect(322, 184, 14, 340, '#7cc4ee', 2) + el(329, 526, 70, 10, '#7cc4ee') + vcomb(470, 300) + big(620, 290, 'not rubbed yet', 27) + both(345, 420, 430, 420) + big(450, 460, '2 centimetres', 26)
save('setup.a1.0', 'A plain comb beside the water', b, 'What does the water do?')
b = pan(25, 95, 365, 420) + pan(410, 95, 365, 420) + rect(70, 300, 280, 120, '#c9573f', 30) + ''.join(thin(85, 325 + i * 24, 335, 325 + i * 24, '#8d3524', 3) for i in range(4)) + comb(210, 250, 190) + both(120, 200, 300, 200, 6, RED) + big(208, 480, '20 rubs on wool', 28)
b += g(tap(330) + rect(322, 184, 14, 400, '#7cc4ee', 2) + el(329, 586, 70, 10, '#7cc4ee'), 400, 80, .6) + vcomb(690, 330, 130) + q(535, 340, 70) + big(592, 480, 'back to the same place', 27)
save('setup.a1.1', 'Rub, then hold it there again', b)
R = random.Random(4); b = comb(400, 250, 260) + rect(60, 430, 680, 30, '#b98550', 4) + ''.join(el(250 + R.uniform(0, 300), 418 - R.uniform(0, 10), 13, 8, WHITE, R.uniform(0, 90)) for _ in range(26)) + both(600, 292, 600, 408) + big(680, 342, '3 centi-', 26) + big(680, 372, 'metres', 26)
save('setup.a1.2', 'Above the puffed rice', b, 'What do the pieces do?')
# ---------- a2 ----------
def cut(x, y, w=260, h=340): return path(f'M{x},{y} L{x + 26},{y + h} H{x + w - 26} L{x + w},{y}', '#eef1f6', 16, '#9aa3b5') + path(f'M{x},{y} L{x + 26},{y + h} H{x + w - 26} L{x + w},{y}', w=8, col=STEEL)
b = cut(270, 160) + pencil(220, 590, 144) + line([(400, 158), (400, 240)], 4) + tape(400, 250, 150, 0, '') + big(640, 330, 'steel tumbler', 26) + big(120, 260, 'thread', 26) + thin(165, 252, 392, 215) + big(640, 130, 'pencil', 26) + big(110, 380, 'tape, in', 26) + big(110, 410, 'the middle', 26) + thin(175, 385, 384, 350)
save('setup.a2.0', 'Inside the tumbler', b, 'The tape touches nothing')
b = pan(20, 95, 375, 420) + pan(405, 95, 375, 420) + g(cut(0, 0) + pencil(-30, 300, -16) + line([(130, 0), (130, 80)], 4) + tape(130, 90, 150, 0, ''), 50, 190, .7) + balloon(282, 300, 50) + big(207, 480, 'steel in between', 28)
b += g(pencil(-30, 300, -16) + line([(130, 0), (130, 80)], 4) + tape(130, 90, 150, 0, ''), 430, 190, .7) + balloon(655, 300, 52) + both(540, 400, 600, 400) + big(572, 438, '4 cm', 26) + big(592, 480, 'no steel', 28)
save('setup.a2.1', 'When does the tape move?', b)
b = grid(60, 120, [360, 320], [110] * 3, ['', 'what the tape did'], 27, 64) + ''.join(big(240, 248 + i * 110, t, 28) for i, t in enumerate(('steel and balloon', 'balloon only', 'no balloon')))
save('setup.a2.2', 'Write down all three', b)
# ---------- a3 ----------
b = paper(90, 95, 620, 430) + big(400, 140, 'Who saw it?', 28) + big(400, 178, 'Who wrote it down at the time?', 28) + big(400, 216, 'Has anyone done it again?', 28) + ''.join(rect(110 + i * 195, 245, 190, 260, '#f7fbff', 4) + big(205 + i * 195, 282, t, 25, TEAL) for i, t in enumerate(('finding', 'legend', "can't tell yet")))
save('setup.a3.0', 'Your page', b)
def plane(x, y): return g(path('M-50,0 h80 q20,0 24,-10 q-10,-14 -30,-12 h-74 l-14,-20 h-12 l8,40 z M-4,-4 l-22,36 h16 l34,-34', '#c9ced8'), x, y)
SL = [('comb and paper', comb(182, 70, 140) + ''.join(rect(x, y, 16, 12, WHITE, 1) for x, y in ((120, 130), (160, 140), (200, 128), (235, 142)))), ('a ray', plane(260, 60) + line([(60, 140), (215, 75)], 8, f'stroke="{RED}"') + rect(36, 128, 36, 26, GREY, 4)), ('lightning on a tower', rect(168, 90, 28, 70, GREY, 2) + line([(182, 90), (182, 66)], 5) + zig(120, 15, 182, 64)), ('lamps in an old book', rect(110, 60, 140, 90, '#9c5f3a', 4) + rect(118, 66, 124, 78, '#f6ead0', 2) + ''.join(dot(140 + i * 27, 92, 8, GLOW) + dot(140 + i * 27, 118, 8, GLOW) for i in range(4)))]
SL2 = [('tape in the dark', rect(40, 20, 285, 140, '#27335c', 6) + circ(140, 90, 42, '#f2e2a8') + circ(140, 90, 20, '#27335c') + rect(140, 46, 150, 10, '#f2e2a8', 2) + f'<circle cx="172" cy="56" r="9" fill="#7fd0ff"/>'), ('a stone on your wrist', rect(60, 70, 240, 54, SKIN, 20) + rect(165, 62, 26, 70, '#7a4a2a', 4) + circ(178, 97, 18, '#7ab0a0')), ('a motor in a fan', rect(168, 20, 12, 50, GREY, 1) + el(174, 86, 34, 20, '#8a6a4a') + el(80, 90, 62, 11, WOOD) + el(268, 90, 62, 11, WOOD)), ('a steel tumbler', tumbler(110, 40, 90, 110) + balloon(250, 66, 34))]
def slips(it, n): return ''.join(pan(25 + (i % 2) * 385, 90 + (i // 2) * 235, 365, 220) + g(ic, 25 + (i % 2) * 385, 90 + (i // 2) * 235) + big(207 + (i % 2) * 385, 292 + (i // 2) * 235, f'{i + n}. {t}', 26) for i, (t, ic) in enumerate(it))
save('setup.a3.1', 'Claims 1 to 4', slips(SL, 1)); save('setup.a3.2', 'Claims 5 to 8', slips(SL2, 5))
b = rect(90, 95, 250, 430, '#2b3350', 28) + rect(108, 130, 214, 350, '#eef4ea', 6) + rect(122, 170, 186, 170, WHITE, 12) + big(215, 210, 'forwarded', 23, GREY) + big(215, 262, 'Amazing!', 27) + ''.join(thin(140, 288 + i * 20, 290, 288 + i * 20, '#9aa3b5', 4) for i in range(2)) + ''.join(pan(390, 130 + i * 125, 380, 95) + big(580, 187 + i * 125, t, 27) for i, t in enumerate(('Who saw it?', 'Who wrote it down then?', 'Has anyone done it again?')))
save('setup.a3.3', 'Something you have heard', b)
# ---------- p1 ----------
b = table(230, 200) + bar(60, 600, 180) + book(80, 180) + tape(430, 212, 250, -50, 'T') + tape(510, 212, 250, 50, 'T') + big(470, 160, '3 cm apart here', 26) + both(384, 490, 556, 490, 6, RED) + big(470, 530, 'measure this gap', 28, RED)
save('setup.p1.0', 'Two top tapes', b)
for i, n in enumerate((2, 3, 4)):
    b = grid(40, 105, [110, 250, 120, 120, 120], [78] * 5, ['day', 'weather and air', '10 sec|(cm)', '1 min|(cm)', '3 min|(cm)'], 24, 66, {n: '#fff0a8'}) + ''.join(big(95, 220 + k * 78, str(k + 1), 30) for k in range(5))
    save(f'setup.p1.{i + 1}', f'Day {n}: fill in this row', b)
b = axes(130, 110, 600, 470) + ''.join(big(190 + [0, 110, 330][i], 505, t, 25) for i, t in enumerate(('10 sec', '1 min', '3 min'))) + ''.join(thin(190 + d, 462, 190 + d, 478) for d in (0, 110, 330)) + big(65, 270, 'gap', 26) + big(65, 300, '(cm)', 26) + ''.join(line([(630, 160 + i * 60), (680, 160 + i * 60)], 9, f'stroke="{c}"') + big(735, 169 + i * 60, f'day {i + 1}', 25) for i, c in enumerate((RED, '#e8a317', '#2e8b57', BLUE, '#7a4fd0')))
save('setup.p1.4', 'One line for each day', b, 'Time after you hung them up')
# ---------- ch1 ----------
b = hang('') + line([(444, 250), (444, 300)], 4) + rect(434, 300, 20, 180, WHITE, 2) + vcomb(700, 400) + both(462, 500, 660, 500) + big(560, 540, '10 centimetres', 27) + big(560, 300, 'paper strip', 26) + thin(490, 305, 458, 325)
save('setup.ch1.0', 'The simplest detector', b)
b = ''
for i, t in enumerate(('shorter, thinner', 'longer thread', 'in a glass jar', 'a foil ball')):
    x = 115 + i * 190; b += pan(x - 90, 95, 180, 420) + bar(x - 60, x + 60, 120) + big(x, 490, t, 23)
    y = (190, 300, 230, 290)[i]; b += line([(x, 140), (x, y)], 4) + (circ(x, y + 20, 20, STEEL) if i == 3 else rect(x - (4 if i == 0 else 9), y, 8 if i == 0 else 18, 90 if i == 0 else 130, WHITE, 2))
    if i == 2: b += f'<rect x="{x - 52}" y="165" width="104" height="270" rx="16" fill="#cfe8f5" opacity=".45" stroke="{INK}" stroke-width="4"/>'
save('setup.ch1.1', 'Change one thing at a time', b)
b = pan(25, 95, 365, 420) + pan(410, 95, 365, 420) + rect(140, 380, 130, 60, '#e58aa0', 8) + line([(205, 380), (205, 262)], 5) + poly([(70, 290), (205, 255), (340, 290), (205, 272)], WHITE) + big(205, 480, 'folded paper on a pin', 27) + bar(500, 690, 130) + line([(595, 150), (595, 340)], 4) + el(595, 356, 20, 13, WHITE) + big(592, 480, 'one puffed rice', 27)
save('setup.ch1.2', 'Two unusual detectors', b)
b = grid(40, 130, [300, 140, 140, 140], [120, 120], ['', '5 cm', '10 cm', '15 cm'], 28, 64) + big(190, 262, 'rubbed comb', 28) + big(190, 382, 'comb not rubbed', 28)
save('setup.ch1.3', 'How far does it move?', b, 'If only the rubbed comb moves it, it was the charge')
# ---------- g1 ----------
def card(x, y, t, f=WHITE, w=170, h=220, fs=27): return rect(x, y, w, h, f, 14) + ''.join(big(x + w / 2, y + h / 2 + 9 + (i - (len(t) - 1) / 2) * 34, s, fs) for i, s in enumerate(t))
save('setup.g1.0', 'On the table', ''.join(rect(60 + k * 6, 170 - k * 6, 170, 220, '#9cc3ea', 14) for k in range(4)) + card(84, 146, ['change', 'cards'], '#9cc3ea') + card(315, 160, ['Start:', 'attract', '12'], GLOW) + ''.join(rect(540 + k * 6, 170 - k * 6, 170, 220, '#a9d8a0', 14) for k in range(4)) + card(564, 146, ['target', 'cards'], '#a9d8a0') + big(160, 440, '24 cards', 28) + big(400, 440, '1 card', 28) + big(640, 440, '10 cards', 28))
save('setup.g1.1', 'Which card do you need?', card(60, 170, ['Start:', 'attract', '12'], GLOW) + arrow(245, 280, 300, 280) + rect(315, 170, 170, 220, WHITE, 14, 'stroke-dasharray="12 10"') + q(400, 305, 80) + arrow(500, 280, 555, 280) + card(570, 170, ['Target:', 'attract', '48'], '#a9d8a0'), '12 times what is 48?')
save('setup.g1.2', 'Secret cards', card(315, 190, ['Target:', 'repel', '24'], '#a9d8a0') + ''.join(rect(x, 210, 100, 140, '#9cc3ea', 10) for x in (40, 150, 550, 660)) + big(145, 400, 'player 1', 28) + big(655, 400, 'player 2', 28), 'Turn them over together')
save('setup.g1.3', 'The score sheet', grid(130, 100, [180, 180, 180], [62] * 6, ['round', 'player 1', 'player 2'], 28, 60) + ''.join(big(220, 200 + i * 62, t, 28) for i, t in enumerate(('1', '2', '3', '4', '5', 'total'))))

# ---------- things needed ----------
WOOL = rect(-70, -40, 140, 80, '#c9573f', 24) + ''.join(thin(-58, -22 + i * 20, 58, -22 + i * 20, '#8d3524', 3) for i in range(3))
ROLL = circ(0, 0, 50, '#f2e2a8') + circ(0, 0, 24, '#fff6e0') + rect(0, 38, 90, 14, '#f2e2a8', 2)
SHEET = rect(-45, -58, 90, 116, WHITE, 4) + ''.join(thin(-32, -36 + i * 22, 32, -36 + i * 22, '#9aa3b5', 3) for i in range(4))
IC = {'sticky tape': ROLL, 'wooden ruler': bar(-95, 95, -10), 'plastic ruler': bar(-95, 95, -10, '#bfe3f5'), 'pencil': pencil(-80, 80, -7), 'books': book(-60, 12) + book(-52, 50, 110, '#c98a8a'), 'book': book(-60, 20), 'plastic comb': comb(0, 0, 150), 'balloon': balloon(0, -26, 34), 'something woollen': WOOL, 'pen and paper': SHEET + g(pencil(-45, 45, -6), 42, 20, 1, -60), 'lined paper': rect(-55, -55, 110, 110, WHITE, 3) + ''.join(thin(-40 + i * 16, -55, -40 + i * 16, 55, '#7fa9d6', 3) for i in range(6)), 'chair': rect(-40, -62, 16, 124, WOOD, 3) + rect(-40, -2, 86, 16, WOOD, 3) + rect(32, 10, 14, 52, WOOD, 3) + rect(-40, -62, 30, 44, WOOD, 4), 'thin tap water': g(tap(330) + rect(322, 184, 14, 90, '#7cc4ee', 2), -130, -85, .5), 'puffed rice': ''.join(el(x, y, 13, 8, WHITE, r) for x, y, r in ((-40, 10, 20), (-15, -6, 60), (10, 12, 0), (34, -4, 40), (-10, 26, 90), (24, 30, 10))), 'steel tumbler': tumbler(-45, -55, 90, 110), 'thread': rect(-26, -40, 52, 80, '#d85c8a', 4) + rect(-36, -52, 72, 14, WOOD, 3) + rect(-36, 38, 72, 14, WOOD, 3), 'clock': circ(0, 0, 52, WHITE) + line([(0, 0), (0, -32)], 6) + line([(0, 0), (22, 12)], 6), 'notebook and pen': rect(-50, -58, 100, 116, '#7a9ccf', 8) + rect(-34, -40, 68, 40, WHITE, 3) + g(pencil(-45, 45, -6), 48, 24, 1, -60), 'kitchen foil': rect(-80, -28, 160, 40, STEEL, 20) + rect(-60, 8, 120, 46, '#e3e7ee', 3), 'glass jar': f'<rect x="-44" y="-50" width="88" height="110" rx="14" fill="#cfe8f5" stroke="{INK}" stroke-width="4"/>' + rect(-36, -62, 72, 16, STEEL, 4), 'paper': SHEET, 'paper scraps': ''.join(g(rect(-12, -9, 24, 18, WHITE, 2), x, y, 1, a) for x, y, a in ((-40, 10, 20), (-8, -14, 70), (28, 6, 10), (-14, 30, 40), (30, 34, 80))), 'eraser and pin': rect(-50, 4, 90, 40, '#e58aa0', 8) + line([(-10, 4), (-10, -50)], 5) + circ(-10, -54, 7, RED)}
def needs(key, names, title='What you need'):
    n = len(names); c = 3 if n in (3, 5, 6, 9) else 4; rows = -(-n // c); b = pan(20, 80, 760, 500, '#f3e3c3'); h = 490 / rows
    for i, s in enumerate(names):
        r = i // c; k = min(c, n - r * c); x = 400 + (i % c - (k - 1) / 2) * (740 / c); y = 88 + h * r + h / 2 - 16; sc = min(1, h / 185)
        b += g(IC[s], x, y, sc) + big(x, y + 92 * sc + 4, s, 23 if len(s) < 16 else 21)
    save(key, title, b)
needs('flow.e1', ['sticky tape', 'wooden ruler', 'pencil', 'books', 'plastic comb', 'balloon', 'plastic ruler', 'something woollen', 'pen and paper'])
needs('flow.e2', ['sticky tape', 'wooden ruler', 'book', 'balloon', 'something woollen', 'lined paper', 'chair', 'plastic ruler', 'pen and paper'])
needs('flow.a1', ['plastic comb', 'something woollen', 'thin tap water', 'puffed rice'])
needs('flow.a2', ['steel tumbler', 'pencil', 'thread', 'sticky tape', 'balloon', 'something woollen', 'plastic ruler'])
needs('flow.a3', ['pen and paper', 'plastic comb', 'paper scraps'])
needs('flow.p1', ['wooden ruler', 'book', 'sticky tape', 'plastic ruler', 'clock', 'notebook and pen'])
needs('flow.ch1', ['sticky tape', 'thread', 'pencil', 'kitchen foil', 'glass jar', 'plastic comb', 'something woollen', 'wooden ruler', 'book', 'paper', 'eraser and pin', 'puffed rice'])

# ---------- flashcards ----------
save('term.6', 'Electrons', catom(400, 310, 6, 5) + big(675, 200, 'an electron', 27, BLUE) + thin(600, 205, 418, 222, BLUE, 4), 'The dots show where electrons are often found')
save('term.7', 'Neutral', path('M240,120 H560 L530,490 H270 Z', '#e7f3fa') + ''.join(plus(310 + i * 60, 220, 22) + minus(310 + i * 60, 360, 22) for i in range(4)), 'Four plus and four minus: nothing left over')
save('term.12', 'One coulomb', big(400, 190, '6,240,000,000,000,000,000', 46, BLUE) + big(400, 240, 'electrons', 32) + comb(400, 380, 240) + big(400, 470, 'a rubbed comb has less than', 27) + big(400, 504, 'a millionth of this', 27))
b = pan(20, 95, 245, 420) + pan(278, 95, 245, 420) + pan(535, 95, 245, 420) + rect(140, 250, 100, 100, WOOD, 4) + rect(35, 275, 84, 42, SKIN, 18) + arrow(60, 230, 120, 230, 7, RED) + big(142, 460, 'a hand pushes', 26)
b += rect(300, 290, 90, 50, '#7ab0a0', 8) + circ(320, 345, 13, INK) + circ(372, 345, 13, INK) + line([(390, 315), (505, 280)], 5) + arrow(420, 250, 485, 232, 7, RED) + big(400, 460, 'a string pulls', 26) + bar(560, 650, 130) + tape(610, 160, 190, 34, '') + balloon(716, 320, 38) + arrow(605, 385, 660, 385, 7, RED) + big(657, 460, 'a balloon pulls', 26)
save('term.13', 'Forces: pushes and pulls', b)
save('term.14', 'Electric field', star(400, 305, True, 16, 50, 210), 'The arrows show which way a tiny plus is pushed')
save('term.19', 'How many volts?', bat(210, 290, 1.7) + big(210, 430, '1.5 volts', 33) + socket(580, 290, 1.2) + big(580, 440, '230 volts', 33, RED) + big(580, 490, 'never touch inside', 26, RED))
b = ''.join(rect(x - 55, 460 - h, 110, h, c, 6) + big(x, 500, t, 25) + big(x, 445 - h, v, 27) for x, h, c, t, v in ((160, 4, '#f6c744', 'AA battery', '1.5 volts'), (400, 24, RED, 'wall socket', '230 volts'), (640, 310, '#7a4fd0', 'spark of 1 mm', '3,000 volts')))
save('term.20', 'How hard is it pushed?', b, 'The push doesn’t tell you how much charge comes')
b = f'<rect x="520" y="85" width="260" height="440" fill="#ecd9b0" stroke="{INK}" stroke-width="4"/>' + balloon(428, 290, 92) + ''.join(minus(490, y, 14) for y in (250, 290, 330)) + ''.join(plus(545, y, 14) for y in (250, 290, 330)) + ''.join(minus(640, y, 14) for y in (250, 290, 330)) + big(660, 190, 'the wall', 28) + big(210, 290, 'a rubbed balloon', 27)
save('term.23', 'The charge stays there', b, 'So the balloon sticks to the wall')
save('term.26', 'Shake a charge', minus(400, 300, 26) + both(345, 240, 345, 360, 6) + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#4aa3df" stroke-width="6" opacity="{o}"/>' for r, o in ((95, 1), (145, .75), (195, .5))), 'The ripples go out on all sides')
b = line([(264, 440), (160, 440), (160, 200), (366, 200)], 7, 'stroke="#b5622e"') + line([(434, 200), (640, 200), (640, 440), (372, 440)], 7, 'stroke="#b5622e"') + bulb(400, 180) + bat(320, 440, 1) + ''.join(arrow(*p, 6, BLUE, 14) for p in ((130, 380, 130, 270), (230, 232, 310, 232), (500, 232, 580, 232), (670, 270, 670, 380), (560, 470, 450, 470)))
save('term.29', 'Direct current', b, 'The electrons go round one way only')
save('term.37', 'Inside a proton', circ(400, 300, 170, '#fbe0da') + circ(335, 250, 42, RED) + circ(465, 250, 42, '#2e8b57') + circ(400, 370, 42, BLUE) + big(660, 250, 'a quark', 29) + thin(610, 245, 512, 248), 'Three quarks, and you never find one alone')
save('term.38', 'Electron and positron', circ(250, 290, 74, BLUE) + line([(215, 290), (285, 290)], 14, f'stroke="{WHITE}"') + circ(550, 290, 74, RED) + big(550, 320, '+', 90, WHITE) + big(250, 430, 'electron', 31) + big(550, 430, 'positron', 31), 'Equally heavy, opposite charge')

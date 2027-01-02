"""Pictures for sci.plants.what-plants-need.L2.  python3 rw_what_plants_need_l2.py <out dir> writes <key>.svg."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, thin, dashed, sun, drop, tube
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
GREEN, DARK, PALE, SOIL, CRUMB, POT, WOOD, SKY, BLUE, RED, GOLD = '#8cc751', '#5fae4a', '#f1eeb4', '#8a5a3c', '#6b4530', '#d9734a', '#d8b184', '#cfe9f5', '#5aaee0', '#d93a2b', '#f2a516'
WALL, WHITE, SKIN, SKIN2, HAIR, TEAL = '#fbf1dc', '#fffdf6', '#b97a50', '#96603d', '#2b2231', '#3f9a90'
def save(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(''.join(b)))
def t(x, y, s, n=27, a='middle', c=INK): return big(x, y, s, n, c, a)
def table(y=470): return rect(-10, y, 820, 620 - y, WOOD, 0)
def arr(x1, y1, x2, y2, c=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d, r: (x2 + r * math.cos(a + d), y2 + r * math.sin(a + d))
    return thin(x1, y1, x2 - 14 * math.cos(a), y2 - 14 * math.sin(a), c, w) + f'<polygon points="{x2},{y2} {q(2.6,28)[0]:.0f},{q(2.6,28)[1]:.0f} {q(-2.6,28)[0]:.0f},{q(-2.6,28)[1]:.0f}" fill="{c}"/>'
def curl(x, y, r=58, c=RED): return f'<path d="M{x-r},{y} A{r},{r*.55} 0 0 1 {x+r-6},{y-8}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round"/>' + f'<polygon points="{x+r+4},{y+12} {x+r-24},{y-6} {x+r+6},{y-22}" fill="{c}"/>'
def win(x, y, w=170, h=250): return rect(x, y, w, h, SKY, 2) + thin(x + w / 2, y, x + w / 2, y + h, INK, 4) + thin(x, y + h / 2, x + w, y + h / 2, INK, 4) + rect(x - 14, y + h, w + 28, 18, WHITE, 4)
def rays(x1, y1, x2, y2, n=3, gap=42): return ''.join(dashed([(x1, y1 + i * gap), (x2, y2 + i * gap)], GOLD, 5) for i in range(n))
def sprout(x, y, h=90, b=0, col=GREEN, leaf=DARK, w=9, s=1):
    d = f'M{x},{y} Q{x},{y-h*.62} {x+b},{y-h}'; a = math.degrees(math.atan2(b, h * .38)) if b else 0
    return tube(d, w, col) + g(el(-15, -9, 17, 10, leaf, 28) + el(15, -9, 17, 10, leaf, -28), x + b, y - h, s, a)
def hook(x, y, h=100, a=30, b=-38): return tube(f'M{x},{y} C{x+a*.6},{y-h*.45} {x+a*1.5},{y-h*.95} {x+a+b*.55},{y-h}', 9, GREEN) + g(el(-15, -9, 17, 10, DARK, 28) + el(15, -9, 17, 10, DARK, -28), x + a + b * .6, y - h, 1, -58)
def cup(x, y, w=150, h=85, fill=SOIL, label='', seeds=0, bindi=None):  # x middle, y bottom; low cup, filled to near the top
    b = poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 16, y), (x - w / 2 + 16, y)], WHITE) + el(x, y - h, w / 2, 15, fill)
    for i in range(seeds): b += dot(x - w * .36 + (i % 5) * w * .18, y - h - 5 + (i // 5) * 10, 5)
    if bindi: b += dot(x + bindi * (w / 2 - 22), y - h * .48, 9, RED)
    return b + (t(x, y - h * .25, label, 36) if label else '')
def pot(x, y, w=120, h=90, soil=SOIL): return poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 18, y), (x - w / 2 + 18, y)], POT) + rect(x - w / 2 - 8, y - h - 20, w + 16, 24, '#b9572f', 5)
def plant(x, y, h=170, b=0, leaf=DARK, n=3, s=1, stem=GREEN):
    o = tube(f'M{x},{y} Q{x},{y-h*.6} {x+b},{y-h}', 9, stem)
    for i in range(n):
        u = .3 + .5 * i / max(n - 1, 1); px = x + b * u * u; py = y - h * u * (1.2 - .2 * u)
        o += el(px - 30 * s, py - 6, 30 * s, 13 * s, leaf, 25) + el(px + 30 * s, py - 6, 30 * s, 13 * s, leaf, -25)
    return o + el(x + b - 12, y - h - 20 * s, 13 * s, 27 * s, leaf, -25) + el(x + b + 12, y - h - 20 * s, 13 * s, 27 * s, leaf, 25)
def q(x, y, r=50): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e9e2f4" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8"/>' + t(x, y + r * .36, '?', int(r * 1.1))
def drops(x, y, n=3): return ''.join(drop(x + (i - (n - 1) / 2) * 34, y + (i % 2) * 20, .8, BLUE) for i in range(n))
def spoon(x, y, s=1, rot=0, f=BLUE): return g(rect(20, -7, 150, 14, '#c6ced6', 7) + el(0, 0, 40, 23, '#d7dee4') + el(0, 0, 28, 13, f), x, y, s, rot)
def note(x, y, w, h): return rect(x, y, w, h, WHITE, 8) + ''.join(circ(x + 16, y + 24 + i * 40, 6, '#c6ced6') for i in range(int((h - 20) // 40)))
def eye(x, y, s=1): return g(f'<path class="o" d="M-46,0 Q0,-42 46,0 Q0,42 -46,0Z" fill="#fff"/>' + circ(0, 0, 18, '#7a4a2b') + dot(0, 0, 8), x, y, s)
def head(x, y, r=46, skin=SKIN, style='girl', look=0, smile=True):
    b = ''
    if style == 'girl': b += tube(f'M{x-r},{y+10} q-22,40 -6,78', 15, HAIR) + tube(f'M{x+r},{y+10} q22,40 6,78', 15, HAIR)
    if style == 'small': b += circ(x - r, y - 20, 19, HAIR) + circ(x + r, y - 20, 19, HAIR)
    if style == 'amma': b += circ(x, y - r - 8, 22, HAIR)
    b += circ(x, y, r, skin) + f'<path class="o" d="M{x-r},{y-2} A{r},{r} 0 0 1 {x+r},{y-2} Q{x+r*.5},{y-r*.72} {x},{y-r*.55} Q{x-r*.5},{y-r*.72} {x-r},{y-2}Z" fill="{HAIR}"/>'
    if style == 'appa': b += f'<path d="M{x-22},{y+16} q22,-12 44,0 q-22,6 -44,0" fill="{HAIR}"/>'
    e = look * 12
    b += dot(x - 16 + e, y + 4, 5) + dot(x + 16 + e, y + 4, 5)
    return b + f'<path d="M{x-12+e},{y+24} q12,10 24,0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
def body(x, y, h, top, skin=SKIN, arms=(), w=92):  # x, y: neck; arms: hand points
    b = poly([(x - w * .36, y), (x + w * .36, y), (x + w * .62, y + h), (x - w * .62, y + h)], top)
    for i, (hx, hy) in enumerate(arms):
        sx = x + (w * .33 if hx > x else -w * .33); b += tube(f'M{sx},{y+20} Q{(sx+hx)/2},{max(y+50,hy)} {hx},{hy}', 18, top) + circ(hx, hy, 14, skin)
    return b
def hand(x, y, rot=0, s=1, skin=SKIN): return g(rect(-26, 30, 52, 90, TEAL, 6) + rect(-22, -30, 44, 66, skin, 18) + rect(-9, -74, 18, 60, skin, 9), x, y, s, rot)
def items(k, L):  # things needed: [(drawing at 0,0, label lines)]
    n = len(L); cols = 3 if n > 4 else 2; rows = math.ceil(n / cols); b = rect(20, 20, 760, 560, WALL, 16)
    for i, (d, lab) in enumerate(L):
        x = 20 + 760 / cols * (i % cols + .5); y = 20 + 560 / rows * (i // cols + .42)
        b += g(d, x, y) + ''.join(t(x, y + 104 + j * 28, l, 24) for j, l in enumerate(lab))
    save(k, b)
Q3 = lambda f, n=3: [f(i) for i in range(n)]
ROW = (-48, -24, 0, 24, 48)
def cupfull(x, y, b=0, label='', bindi=None, h=88, fill=SOIL): return ''.join(sprout(x + i, y - 82, h + (abs(i) % 5) * 2, b) for i in ROW[::1]) + cup(x, y, label=label, bindi=bindi, fill=fill).replace(f'fill="{fill}"', f'fill="{fill}"')
def cs(x, y, b=0, label='', bindi=None, h=88): return cup(x, y, label=label, bindi=bindi) + ''.join(sprout(x + i, y - 84, h + (i % 7) * 2, b) for i in ROW)

# ---- opening
save('summary', win(40, 90, 190, 270), table(), cup(390, 500, label='A', seeds=10), cup(620, 500, label='B', seeds=10), curl(390, 360), t(510, 110, 'What will they do?', 38), t(510, 290, 'rai seeds', 27))
save('hook', win(310, 110, 180, 260), table(), pot(130, 510), plant(130, 402, 190, 95), pot(670, 510), plant(670, 402, 190, -95), t(400, 80, 'window', 28), t(130, 560, 'this one leans right', 25), t(670, 560, 'this one leans left', 25))

# ---- 1 food
save('expl.0', sun(660, 110, 46), table(), pot(230, 470, 150, 110), plant(230, 340, 210, 0, n=4), el(560, 480, 120, 30, WHITE) + el(560, 476, 80, 17, '#eef3f5'), q(560, 370, 46), t(560, 550, 'no roti, no plate...', 27), t(230, 550, 'tulsi plant', 27))
LEAF = f'<path class="o" d="M230,330 C300,170 520,170 600,330 C520,470 300,470 230,330Z" fill="{DARK}"/>' + thin(200, 330, 590, 330, INK, 4)
save('expl.0.0', sun(400, 70, 34), arr(400, 125, 400, 205, GOLD), t(480, 130, 'light', 30, 'start'), LEAF, tube('M110,520 Q120,340 220,330', 14, GREEN), arr(70, 510, 82, 390, BLUE), t(150, 560, 'water, from the roots', 27), arr(740, 250, 610, 300, '#7d7a86'), t(650, 190, 'carbon dioxide,', 27), t(650, 222, 'from the air', 27), rect(310, 290, 180, 66, '#fff3c4', 14), t(400, 334, 'sugar', 36), t(520, 540, 'made inside the leaf', 27))
save('expl.0.1', rect(-10, 400, 820, 220, SOIL, 0), tube('M400,400 L400,550', 10, PALE), tube('M400,450 L310,520', 7, PALE), tube('M400,470 L490,540', 7, PALE), tube('M400,400 L400,150', 14, GREEN), el(310, 300, 85, 30, DARK, 20), el(490, 300, 85, 30, DARK, -20), ''.join(el(400 + 34 * math.cos(a), 120 + 34 * math.sin(a), 24, 15, '#f2a0b8', math.degrees(a)) for a in [i * math.pi / 3 for i in range(6)]), circ(400, 120, 18, GOLD), arr(350, 272, 385, 170, GOLD), arr(440, 335, 425, 470, GOLD), arr(360, 335, 375, 470, GOLD), t(140, 290, 'food is made', 27), t(140, 322, 'in the leaves', 27), t(600, 120, 'to the flower', 27), t(600, 470, 'to the roots', 27, c=WHITE), t(190, 130, 'gold arrows: food', 27, c='#a86a00'))
# ---- 2 towards light
save('expl.1', win(40, 110, 190, 270), t(135, 80, 'window', 27), table(), rays(250, 190, 440, 220), pot(560, 490, 140, 100), plant(560, 372, 200, -140), t(560, 550, 'leaning towards the window', 27))
save('expl.1.0', win(50, 110, 190, 260), rays(262, 200, 400, 250), table(), g(cs(0, 0, -40, h=95), 540, 510, 1.5), t(520, 110, 'light comes from here', 27), arr(385, 120, 262, 150, GOLD), t(540, 560, 'rai sprouts', 28))
save('expl.1.1', thin(400, 30, 400, 570, INK, 3), sun(200, 80, 34), *[dashed([(200 + i, 135), (200 + i, 210)], GOLD, 5) for i in (-40, 0, 40)], cs(200, 450), t(200, 510, 'light from above:', 27), t(200, 544, 'straight', 27), win(430, 110, 100, 150), rays(545, 170, 595, 210, 3, 34), cs(650, 450, -36), t(600, 510, 'light from one side:', 27), t(600, 544, 'leaning to that side', 27))
# ---- 3 bending
def cells(x, y, hL, hR, n=6, w=54):
    b = ''; 
    for i in range(n): b += rect(x - w, y - (i + 1) * hL, w, hL, GREEN, 6) + rect(x, y - (i + 1) * hR, w, hR, '#b9e27e', 6)
    return b
def bend(cx, cy, r, w, n, a1):  # curved stem: centre to the right of the base; left/outer side longer
    b = ''
    P = lambda rr, a: (cx - rr * math.cos(a), cy - rr * math.sin(a))
    for i in range(n):
        a, c = a1 * i / n, a1 * (i + 1) / n
        for r1, r2, f in ((r, r + w, GREEN), (r - w, r, '#b9e27e')):
            (x1, y1), (x2, y2), (x3, y3), (x4, y4) = P(r1, a), P(r2, a), P(r2, c), P(r1, c); b += poly([(round(x1), round(y1)), (round(x2), round(y2)), (round(x3), round(y3)), (round(x4), round(y4))], f)
    return b, P(r, a1)
def tip(x, y, rot, s=1): return g(el(-26, -34, 20, 42, DARK, -32) + el(26, -34, 20, 42, DARK, 32), x, y, s, rot)
s3, e3 = bend(790, 480, 150, 17, 7, 1.1)
save('expl.2', ''.join(rect(x, 200, 34, 280, GREEN, 4) for x in (110,)), tip(127, 200, 0, .8), rect(355, 250, 18, 230, GREEN, 3), rect(373, 262, 18, 218, '#b9e27e', 3), tip(376, 255, 6, .8), g(s3, -40, 0), tip(e3[0] - 40, e3[1], 62, .8), sun(740, 90, 32), rays(695, 110, 560, 120, 2, 34), table(480), t(127, 530, '1. straight', 27), t(390, 530, '2. left side', 27), t(390, 562, 'grows longer', 27), t(660, 530, '3. so the stem', 27), t(660, 562, 'bends right', 27))
save('expl.2.0', sun(400, 72, 32), *[dashed([(400 + i, 122), (400 + i, 160)], GOLD, 5) for i in (-36, 0, 36)], cells(400, 560, 60, 60), t(190, 330, 'cells on', 28), t(190, 362, 'this side', 28), arr(260, 345, 335, 345), t(620, 330, 'cells on this side:', 28), t(620, 362, 'the same size', 28), arr(520, 385, 465, 385))
s2, e2 = bend(690, 560, 330, 56, 6, .95)
save('expl.2.1', s2, sun(730, 90, 38), rays(680, 110, 600, 150, 3, 36), t(150, 250, 'shady side:', 28), t(150, 284, 'longer cells', 28), arr(230, 300, 312, 350), t(630, 420, 'bright side:', 28), t(630, 454, 'shorter cells', 28), arr(540, 425, 455, 415))
# ---- 4 tip
def shoot(x, y, b, cap=None):
    d = f'M{x},{y} Q{x},{y-130} {x+b},{y-200}'; o = tube(d, 20, '#a9d46a')
    if cap == 'tip': o += rect(x + b - 18, y - 236, 36, 66, '#2b2b33', 14)
    if cap == 'low': o += rect(x - 20, y - 95, 40, 95, '#2b2b33', 4)
    return o
save('expl.3', g(rect(-10, 250, 820, 370, SOIL, 0), 0, 200), shoot(360, 450, 0), rect(342, 216, 36, 60, '#2b2b33', 14), tube('M360,218 L360,205', 4, '#2b2b33'), hand(400, 150, -140, .9), t(590, 300, 'tiny black cap', 28), arr(490, 290, 395, 250), t(560, 410, 'grass shoot (drawn big)', 27))
save('expl.3.0', rect(-10, 430, 820, 200, SOIL, 0), sun(740, 90, 34), rays(695, 110, 590, 140, 3, 34), shoot(130, 430, 75), shoot(380, 430, 0, 'tip'), shoot(610, 430, 75, 'low'), *[t(x, 480, a, 27, c=WHITE) + t(x, 514, b, 27, c=WHITE) for x, a, b in ((140, 'no cap:', 'bends'), (390, 'cap on the tip:', 'stays straight'), (650, 'lower part covered:', 'bends'))])
save('expl.3.1', sun(710, 110, 40), rays(660, 130, 560, 170, 3, 40), tube('M350,570 L350,330 Q350,210 440,140', 96, '#b9dd84'), *[dot(x, y, 9, '#e8742b') for x, y in ((400, 150), (375, 170), (430, 160), (350, 205), (332, 230), (328, 265), (318, 300), (332, 325), (316, 355), (330, 385), (318, 420), (384, 300), (380, 400))], arr(270, 250, 270, 400, '#e8742b'), t(140, 300, 'more auxin', 27), t(140, 332, 'goes down the', 27), t(140, 364, 'shady side', 27), t(560, 400, 'bright side', 27), arr(480, 392, 412, 392), t(600, 540, 'not to scale', 24))
# ---- 5 dark
def potato(x, y, s=1): return g(f'<path class="o" d="M-75,0 C-80,-50 -20,-56 20,-48 C70,-42 90,-10 72,22 C50,52 -60,52 -75,0Z" fill="#c9985a"/>' + dot(-30, -10, 4) + dot(20, 10, 4) + dot(40, -18, 4), x, y, s)
def basket(): return rect(0, 0, 800, 600, '#3a3247', 0) + poly([(700, 0), (800, 0), (800, 110), (760, 90)], '#ffe9a8') + poly([(740, 40), (800, 90), (420, 330), (330, 260)], '#4d4560') + potato(280, 430, 1.3) + potato(470, 450, 1.1) + tube('M330,375 Q380,280 520,220', 12, PALE) + tube('M280,365 Q310,250 430,180', 12, PALE) + tube('M510,400 Q550,320 640,250', 12, PALE) + rect(150, 480, 500, 70, '#b07c42', 8) + ''.join(thin(150 + i * 50, 482, 150 + i * 50, 548, INK, 3) for i in range(1, 10)) + t(570, 60, 'gap of light', 28, c=WHITE)
save('spot.3', basket()); save('expl.4', basket(), t(160, 290, 'pale shoots', 28, c=WHITE))
save('expl.4.0', rect(0, 0, 400, 600, '#3a3247', 0), rect(400, 0, 400, 600, SKY, 0), sun(720, 80, 34), potato(200, 440), tube('M180,395 Q150,250 190,110', 10, PALE), tube('M230,395 Q270,270 240,160', 10, PALE), potato(600, 440), sprout(570, 396, 60, -5, w=14), sprout(630, 396, 70, 5, w=14), t(200, 535, 'in the dark', 28, c=WHITE), t(600, 535, 'in the light', 28), t(200, 570, 'long and pale', 27, c=WHITE), t(600, 570, 'short and green', 27))
# ---- 6 water
def firm(x, n, f, r): return ''.join(f'<path class="o" d="{r}" transform="translate({x + (i%3)*100} {170 + (i//3)*100})" fill="{f}"/>' for i in range(n))
save('expl.5.0', rect(40, 130, 320, 310, '#d5efb5', 10), rect(440, 130, 320, 310, '#e6e3b4', 10), ''.join(rect(52 + (i % 3) * 100, 142 + (i // 3) * 97, 94, 92, '#9fd6ee', 20) for i in range(9)), ''.join(f'<path class="o" transform="translate({500+(i%3)*100} {190+(i//3)*97})" d="M-34,-30 Q0,-10 32,-32 Q16,0 34,28 Q0,12 -32,32 Q-14,0 -34,-30Z" fill="#9fd6ee"/>' for i in range(9)), t(200, 90, 'firm leaf', 30), t(600, 90, 'soft leaf', 30), t(200, 490, 'cells full of water', 27), t(200, 524, 'press on each other', 27), t(600, 490, 'not enough water:', 27), t(600, 524, 'cells go flat', 27))
# ---- 7 holes
save('expl.6', f'<path class="o" d="M60,330 C130,150 400,150 480,300 C400,470 140,480 60,330Z" fill="#a8d67e"/>', thin(20, 335, 470, 302, INK, 4), circ(590, 260, 160, '#c9e8a6'), circ(330, 360, 24, 'none'), thin(350, 346, 440, 300, INK, 4), ''.join(g(el(0, 0, 24, 15, DARK) + el(0, 0, 13, 4, INK), x, y, 1, r) for x, y, r in ((530, 180, 20), (640, 170, -30), (580, 260, 10), (680, 260, 60), (510, 300, -40), (620, 350, 30))), t(250, 530, 'underside of a leaf', 28), t(590, 470, 'much bigger:', 28), t(590, 504, 'tiny holes', 28))
def stoma(x, o): return rect(x - 150, 130, 300, 300, '#d5efb5', 14) + f'<path class="o" d="M{x},190 C{x-70-o},190 {x-70-o},370 {x},370 C{x-o},340 {x-o},220 {x},190Z" fill="{DARK}"/><path class="o" d="M{x},190 C{x+70+o},190 {x+70+o},370 {x},370 C{x+o},340 {x+o},220 {x},190Z" fill="{DARK}"/>'
save('expl.6.0', stoma(200, 44), f'<path d="M200,194 C160,225 160,335 200,366 C240,335 240,225 200,194Z" fill="{INK}"/>', stoma(600, 0), t(200, 90, 'open', 32), t(600, 90, 'closed', 32), t(200, 480, 'gas can go in,', 27), t(200, 512, 'water can go out', 27), t(600, 480, 'less gas in,', 27), t(600, 512, 'less water out', 27))
# ---- 8 roots air
import random
R = random.Random(4)
def crumbs(x0, y0, x1, y1, step=62, r=26, wet=None, avoid=()):
    b = ''; row = 0; y = y0 + r
    while y < y1 - r * .6:
        x = x0 + r + (row % 2) * step / 2
        while x < x1 - r * .6:
            if all(abs(x - a) > r + 14 for a in avoid):
                rr = r + R.uniform(-4, 3)
                if wet: b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr+6:.0f}" fill="{wet}"/>'
                b += circ(round(x), round(y), round(rr), CRUMB)
            x += step
        y += step * .88; row += 1
    return b
save('expl.7', poly([(210, 130), (590, 130), (540, 470), (260, 470)], '#d9c3a0'), crumbs(262, 140, 545, 465, 52, 21), tube('M400,130 L400,420', 12, PALE), tube('M400,200 L330,280', 7, PALE), tube('M400,240 L470,330', 7, PALE), tube('M400,310 L340,390', 7, PALE), thin(210, 130, 260, 470, INK, 10), thin(590, 130, 540, 470, INK, 10), thin(260, 470, 380, 470, INK, 10), thin(420, 470, 540, 470, INK, 10), plant(400, 130, 60, 0, n=1, s=.8), arr(400, 480, 400, 550, BLUE), t(560, 540, 'extra water runs out', 27), t(695, 262, 'air in', 27), t(695, 294, 'the gaps', 27), arr(625, 272, 520, 285), t(110, 290, 'roots', 27), arr(150, 282, 325, 285))
def close(k, gap, wet, root, lab, c2):
    R.seed(7); save(k, rect(60, 40, 680, 430, gap, 10), crumbs(70, 50, 735, 465, 78, 32, wet, (400,)), tube('M400,46 L400,464', 34, root), lab, t(400, 560, c2, 25))
close('expl.7.0', '#fdf6e3', BLUE, PALE, t(190, 515, 'white: air', 28) + t(400, 515, 'root', 28) + t(610, 515, 'blue: water', 28), 'brown: bits of soil (drawn very big)')
close('expl.7.1', BLUE, None, '#b98d5e', t(200, 515, 'no air left', 28) + t(400, 515, 'sick root', 28) + t(610, 515, 'blue: water', 28), 'brown: bits of soil (drawn very big)')
# ---- 9 warmth
def dish(x, n): return el(x, 380, 130, 42, WHITE) + el(x, 374, 108, 30, SOIL) + ''.join(sprout(x - 80 + i * 32, 372, 64, 0) for i in range(n)) + ''.join(dot(x - 70 + i * 28, 388, 5) for i in range(6))
save('expl.8', rect(0, 0, 400, 600, '#ffe6b0', 0), rect(400, 0, 400, 600, '#d8e9f4', 0), dish(200, 6), dish(600, 0), sun(200, 100, 36), t(600, 110, 'cold', 36), t(200, 490, 'warm room', 29), t(600, 490, 'cold room', 29), rect(0, 530, 800, 70, WALL, 0), t(400, 574, 'the same rai seeds, sown on the same day', 27))
def mustard(x, y): return thin(x, y, x, y - 90, DARK, 6) + ''.join(dot(x + a, y - 90 + b, 9, '#f6c927') for a, b in ((0, -10), (-12, 2), (12, 2), (-8, 16), (9, 17))) + el(x - 12, y - 34, 13, 6, DARK, 25) + el(x + 12, y - 48, 13, 6, DARK, -25)
save('expl.8.0', rect(20, 60, 245, 420, '#ffe3a3', 10), rect(278, 60, 245, 420, '#dfeaf0', 10), rect(536, 60, 245, 420, '#cfe9f5', 10),
  rect(24, 400, 237, 40, BLUE, 0) + rect(24, 430, 237, 46, '#ecd29a', 0) + tube('M130,440 Q120,300 155,210', 14, '#a9794a') + ''.join(el(155 + 46 * math.cos(a), 205 + 30 * math.sin(a), 46, 12, DARK, math.degrees(a)) for a in (-.2, .5, 2.6, 3.4, 4.2, 5.3)) + circ(150, 226, 11, '#7a4a2b') + circ(168, 228, 11, '#7a4a2b'), sun(220, 110, 24),
  rect(282, 390, 237, 86, '#9bbf6a', 0), *[mustard(305 + i * 32, 450 - (i % 2) * 24) for i in range(7)],
  poly([(540, 420), (610, 160), (680, 300), (720, 230), (778, 420)], '#7fa79b') + poly([(590, 232), (610, 160), (646, 232), (618, 218)], WHITE) + rect(540, 410, 237, 66, '#8fb86a', 0) + tube('M660,450 L660,370', 12, '#7a4a2b') + circ(660, 330, 56, DARK) + ''.join(circ(660 + a, 330 + b, 9, RED) for a, b in ((-28, -10), (0, -30), (26, -6), (-8, 14), (20, 24))),
  *[t(x, 518, a, 26) + t(x, 552, b, 24) for x, a, b in ((142, 'coconut palm', 'hot all year'), (400, 'mustard', 'cool winter'), (658, 'apple tree', 'cold winter'))])
# ---- 10 seed
save('expl.9', table(), cup(220, 490, 190, 110), *[sprout(220 + i, 382, 66, 0) for i in (-60, -30, 0, 30, 60)], cup(580, 490, 190, 110, fill=WHITE), *[sprout(580 + i, 382, 66, 0) for i in (-60, -30, 0, 30, 60)], t(220, 545, 'soil', 30), t(580, 545, 'wet tissue', 30), t(400, 130, 'Seeds can sprout in both.', 32))
save('expl.9.0', el(230, 310, 140, 190, '#f3dfa0'), el(570, 310, 140, 190, '#f3dfa0'), f'<path class="o" d="M352,190 Q300,190 292,250 Q300,262 318,246 Q340,226 352,190Z" fill="#fff8dc"/>', tube('M345,196 Q372,180 364,150', 9, '#fff8dc'), t(230, 360, 'saved food', 30), t(570, 320, 'saved food', 30), t(400, 60, 'the tiny plant', 30), arr(400, 75, 368, 138), t(400, 560, 'moong seed, opened (drawn very big)', 27))
save('expl.9.1', *[rect(40 + i * 250, 330, 220, 90, WHITE, 12) + t(150 + i * 250, 470, a, 29) + t(150 + i * 250, 505, b, 26) for i, (a, b) in enumerate((('1.', 'the seed swells'), ('2.', 'a root comes out'), ('3.', 'then the shoot')))], circ(150, 312, 24, '#5d3b2a'), circ(400, 312, 24, '#5d3b2a'), tube('M420,322 Q450,330 452,352', 9, PALE), tube('M660,318 Q690,340 690,395', 9, PALE), tube('M650,300 Q640,240 655,190', 10, GREEN), g(el(-20, -8, 22, 13, DARK, 20) + el(20, -8, 22, 13, DARK, -20), 655, 185), circ(646, 312, 20, '#5d3b2a'), t(400, 100, 'a rai seed on wet tissue', 30), t(400, 560, 'drawn very big', 24))
# ---- 11 soil
save('expl.10', table(), pot(210, 490, 150, 110), plant(210, 360, 210, 0, n=4), cup(580, 490, 150, 100, fill=WHITE), sprout(580, 392, 90, 0, '#d9e08a', '#d5d06a'), t(210, 545, 'in soil', 30), t(580, 545, 'on wet tissue', 30), t(400, 70, 'two rai plants, both some weeks old', 28))
R.seed(3)
save('expl.10.0', rect(0, 0, 800, 600, '#a87a54', 0), crumbs(0, 0, 800, 480, 96, 30, '#8cc8ea', (400,)), tube('M400,0 L400,470', 40, PALE), tube('M400,170 L250,270', 14, PALE), tube('M400,260 L560,340', 14, PALE), *[dot(x, y, 8, '#ffd84a') for x, y in ((300, 190), (330, 300), (470, 220), (500, 380), (240, 320), (600, 300), (460, 420), (310, 400), (530, 250))], arr(260, 180, 372, 205, RED), arr(560, 215, 430, 190, RED), arr(310, 385, 374, 370, RED), rect(0, 480, 800, 120, WALL, 0), t(400, 525, 'blue: water, yellow: minerals', 29), t(400, 565, 'red arrows: into the root (drawn very big)', 25))
save('expl.10.1', rect(-10, 260, 820, 350, '#a87a54', 0), plant(400, 260, 190, 0, n=3), tube('M400,260 L400,480', 12, PALE), tube('M400,310 L300,390', 8, PALE), tube('M400,340 L510,430', 8, PALE), tube('M400,400 L320,480', 8, PALE), *[t(x, y, a, 27, c=WHITE) + t(x, y + 32, b, 27, c=WHITE) for x, y, a, b in ((140, 330, 'holds the', 'plant up'), (140, 480, 'keeps some', 'water'), (660, 330, 'has air in', 'the gaps'), (660, 480, 'gives', 'minerals'))])
# ---- 12 no soil
save('expl.11', win(40, 70, 200, 290), table(), f'<path class="o" d="M370,500 L370,330 Q370,290 400,270 L400,220 L480,220 L480,270 Q510,290 510,330 L510,500Z" fill="#e9f6fb"/>', rect(374, 340, 132, 156, '#a9dcf0', 2), *[tube(f'M440,300 Q{420+i*14},380 {400+i*26},{440+i%2*26}', 5, PALE) for i in range(4)], tube('M440,330 Q440,180 340,110', 9, GREEN), tube('M445,300 Q470,160 560,150', 9, GREEN), *[g(f'<path class="o" d="M0,0 C-34,-20 -30,-56 0,-70 C30,-56 34,-20 0,0Z" fill="{DARK}"/>', x, y, 1, r) for x, y, r in ((340, 112, -60), (400, 160, 20), (425, 215, -80), (560, 150, 60), (510, 165, -10), (462, 215, 70))], t(675, 410, 'water, no soil', 28), arr(560, 410, 500, 410), t(640, 300, 'money plant', 28))
save('expl.11.0', rect(40, 290, 720, 150, '#e9eef2', 20), rect(46, 380, 708, 54, '#8fd0ee', 10), *[tube(f'M{x},296 Q{x+a},350 {x+a*1.4},415', 5, PALE) for x in (130, 310, 490, 670) for a in (-16, 0, 16)], *[g(''.join(el(a, -24 - abs(a) * -.2, 20, 36, '#9bd562', a * .9) for a in (-44, 44, -22, 22, 0)), x, 292) for x in (130, 310, 490, 670)], *[dot(70 + i * 46, 395 + (i * 17) % 32, 5, '#e0a100') for i in range(15)], t(400, 180, 'lettuce', 28), t(220, 340, 'air', 27), t(580, 340, 'air', 27), t(400, 490, 'blue: water, yellow: minerals', 28), arr(300, 540, 500, 540, BLUE), t(400, 580, 'the water flows slowly', 25))
# ---- 13 fair
save('expl.12', note(150, 50, 500, 500), cup(300, 250, 120, 80), cup(510, 250, 120, 80, fill=SKY), t(300, 290, 'soil', 27), t(510, 290, 'tissue', 27), *[t(250, 350 + i * 50, s, 29, 'start') for i, s in enumerate(('same seeds', 'same water', 'same window', 'only one thing different'))], *[line([(205, 340 + i * 50), (214, 352 + i * 50), (232, 328 + i * 50)], 5, 'stroke="#2f9a53"') for i in range(4)])
save('expl.12.0', rect(20, 30, 380, 430, WALL, 8), rect(420, 90, 350, 370, '#3a3247', 8), win(50, 80, 130, 190), cup(260, 430, 150, 90, seeds=10), cup(595, 430, 150, 90, fill=WHITE, seeds=10), t(210, 510, 'soil, in the light', 27), t(595, 510, 'tissue, in the dark', 27), t(400, 565, '2 things are different', 33, c=RED))
save('expl.12.1', win(330, 50, 140, 200), table(450), cup(200, 440, 150, 90, seeds=10), cup(600, 440, 150, 90, fill=WHITE, seeds=10), t(200, 500, 'soil, in the light', 27), t(600, 500, 'tissue, in the light', 27), t(400, 565, 'only 1 thing is different', 33, c='#1f7a3d'))
# ---- 14 debate
def bub(x, y, w, L, tx): return rect(x, y, w, 46 + 36 * len(L), WHITE, 18) + f'<path d="M{tx-16},{y+44+36*len(L)} L{tx},{y+82+36*len(L)} L{tx+16},{y+44+36*len(L)}Z" fill="{WHITE}" stroke="{INK}" stroke-width="4"/>' + rect(x + 6, y + 30 + 36 * len(L), w - 12, 12, WHITE, 0).replace('class="o"', '') + ''.join(t(x + w / 2, y + 46 + i * 36, l, 27) for i, l in enumerate(L))
save('expl.13', bub(20, 30, 360, ('The sprout senses', 'the light and then', 'acts. Like a mind.'), 130), bub(420, 30, 360, ('The light sets off', 'the bend. It is', 'only a response.'), 680), head(120, 310, 50, SKIN2, 'amma', .5), body(120, 358, 130, '#b0578d', SKIN2), head(680, 310, 50, SKIN, 'plain', -.5), body(680, 358, 130, '#4f7fb5', SKIN), table(480), cs(400, 500, -38))
# ---- things needed
SEEDS = el(0, 30, 70, 26, WHITE) + ''.join(dot(-44 + (i * 23) % 92, 20 + (i * 7) % 20, 5) for i in range(16))
TUMB = rect(-34, -50, 68, 96, '#d7dee4', 8) + el(0, -50, 34, 10, BLUE)
WINI = g(win(0, 0, 110, 120), -55, -70); CUP2 = cup(-48, 46, 84, 60, fill=WHITE) + cup(48, 46, 84, 60, fill=WHITE)
SOILH = f'<path class="o" d="M-75,44 Q-10,-62 75,44Z" fill="{SOIL}"/>'; TISS = rect(-58, -22, 116, 66, WHITE, 6) + thin(-58, 0, 58, 0, '#b8b2a4') + thin(-58, 20, 58, 20, '#b8b2a4')
SP = g(spoon(-50, 0, .8, 0, '#d7dee4'), 0, 0); PL = pot(0, 50, 70, 50) + plant(0, -8, 62, 0, n=2, s=.6)
PAPER = rect(-62, -52, 92, 104, WHITE, 3) + g(rect(-8, -56, 16, 92, '#f2c14a', 2) + poly([(-8, 36), (8, 36), (0, 54)], WHITE), 52, 0, 1, 20)
items('flow.e1', [(SEEDS, ('rai seeds',)), (CUP2, ('2 low cups',)), (g(SOILH, -38, 8, .55) + g(TISS, 48, 8, .6), ('soil, or tissue',)), (g(spoon(-40, 10, .7, 0, '#d7dee4'), -20, 0) + g(TUMB, 74, 0, .7), ('big spoon, water',)), (dot(-22, 0, 16, RED) + dot(28, 0, 16, RED), ('2 bindis',)), (WINI, ('a window',))])
items('flow.e2', [(SEEDS, ('20 rai seeds',)), (CUP2, ('2 low cups',)), (SOILH, ('soil',)), (TISS, ('tissue or cotton wool',)), (g(spoon(-40, 10, .7, 0, '#d7dee4'), -20, 0) + g(TUMB, 74, 0, .7), ('big spoon, water',)), (rect(-85, -14, 170, 34, '#f6d67a', 4) + ''.join(thin(-75 + i * 15, -14, -75 + i * 15, 2, INK, 3) for i in range(11)), ('a ruler',))])
items('flow.a1', [(g(PL, 0, 0, 1.3), ('plants you can see',)), (g(PAPER, 0, 0, 1.2), ('paper and a pencil',))])
GL = f'<path class="o" d="M-40,-55 L40,-55 L32,50 L-32,50Z" fill="#e9f6fb"/>'
items('flow.a2', [(g(GL, -50, 0) + g(GL, 50, 0), ('2 clear glasses',)), (SOILH, ('dry soil',)), (TUMB, ('water',)), (SP, ('big spoon',))])
items('flow.a3', [(rect(-90, -62, 180, 116, WHITE, 3), ('a big sheet of paper',)), (g(rect(-8, -56, 16, 92, '#4f7fb5', 4) + poly([(-8, 36), (8, 36), (0, 54)], INK), 0, 0, 1.1, 30), ('a pen',)), (''.join(rect(-95 + i * 40, -18, 32, 46, '#fff3c4', 3) for i in range(5)), ('5 paper slips',)), (g(PL, 0, 0, 1.2), ('a plant',))])
# ---- e1 steps
W1 = win(40, 90, 170, 250); AX, BX, Y = 370, 620, 500
save('setup.e1.0', W1, table(), cup(AX, Y, label='A', seeds=10), cup(BX, Y, label='B', seeds=10), t(495, 330, 'soil with rai seeds on top', 27), t(495, 560, 'about 3 cm tall', 26))
save('setup.e1.1', W1, table(), cup(AX, Y, label='A', seeds=10), cup(BX, Y, label='B', seeds=10), spoon(AX + 10, 300, 1, -12), drops(AX, 350), eye(BX, 330), t(BX + 50, 265, 'look closely', 27), t(AX + 60, 210, '1 big spoon', 27))
def hid(x, lab, side): return cup(x, Y, label=lab, bindi=side) + q(x, 350, 62)
save('setup.e1.2', W1, table(), hid(AX, 'A', -1), hid(BX, 'B', -1), t(495, 200, 'bindi on the window side', 28), t(266, 385, 'bindi', 27), t(512, 385, 'bindi', 27), arr(276, 396, AX - 60, 448), arr(522, 396, BX - 60, 448), t(495, 560, 'Which way do your sprouts lean?', 27))
save('setup.e1.3', W1, table(), cs(AX, Y, 38, 'A', 1), cs(BX, Y, -38, 'B', -1), curl(AX, 325), t(AX, 260, 'turn A halfway', 28), t(BX, 260, 'leave B', 28), t(495, 560, "A's bindi now faces the room", 27))
save('setup.e1.4', W1, table(), hid(AX - 40, 'A', 1), hid(BX - 70, 'B', -1), note(640, 130, 140, 190), t(720, 190, 'A: __', 29), t(720, 220, 'of 5', 24), t(720, 270, 'B: __', 29), t(720, 300, 'of 5', 24), t(440, 560, 'count the tops that point at the window', 26))
save('setup.e1.5', body(150, 268, 220, '#e8a13a', SKIN, ((250, 400),)), head(150, 220, 50, SKIN, 'girl', .6), body(660, 250, 240, '#4f8f6b', SKIN2, ((560, 400),)), head(660, 200, 54, SKIN2, 'amma', -.6), table(440), cup(345, 480, 120, 75, label='A'), cup(480, 480, 120, 75, label='B'), rect(235, 50, 330, 150, WHITE, 20), t(400, 95, 'What happened?', 28), t(400, 133, 'How do you know?', 28), t(400, 171, 'How did they do it?', 28))
# ---- e2
def two(a, b, top=''): return table() + cup(230, 490, 170, 110, label='1') + cup(560, 490, 170, 110, fill=WHITE, label='2') + t(230, 545, 'soil', 28) + t(560, 545, 'tissue', 28) + a + b + top
save('setup.e2.1', two(q(230, 320, 58), q(560, 320, 58)), note(290, 40, 220, 170), t(410, 105, '1: __ of 10', 29), t(410, 165, '2: __ of 10', 29))
save('setup.e2.2', two(spoon(230, 290, 1, -14) + drops(230, 335), spoon(560, 290, 1, -14) + drops(560, 335)), t(400, 120, 'one big spoon of water each', 29))
save('setup.e2.3', two(q(230, 290, 84), q(560, 290, 84)), rect(375, 190, 44, 300, '#f6d67a', 4), *[thin(375, 480 - i * 28, 395, 480 - i * 28, INK, 3) for i in range(11)], t(397, 160, 'ruler', 27), t(400, 90, 'count leaves, measure height', 29))
# ---- a2, a3
save('setup.a2.2', table(), f'<path class="o" d="M470,150 L690,150 L670,490 L490,490Z" fill="#e9f6fb"/>', q(580, 330, 80), head(180, 330, 70, SKIN, 'girl', .9), body(180, 398, 100, '#e8a13a', SKIN), dashed([(262, 335), (480, 335)], INK, 4), t(330, 110, "Don't move the glass.", 29), t(250, 560, 'eyes level with the glass', 27))
SL = [('light', 110, 150), ('water', 560, 150), ('air', 80, 320), ('warmth', 590, 320), ('soil', 340, 480)]
save('setup.a3.1', rect(30, 40, 740, 530, WHITE, 6), pot(400, 410, 110, 80), plant(400, 312, 150, 0), *[g(rect(0, 0, 130, 62, '#fff3c4', 4) + t(65, 41, s, 29), x, y) for s, x, y in SL])
# ---- g1
NE = ('Light', 'Water', 'Air', 'Warmth', 'Soil'); CO = ('#ffe9a8', '#bfe3f5', '#eef3f5', '#ffc9ae', '#cfa983')
def sheet(x, y, full, flower=False, cw=108): return rect(x, y, cw * 5 + 40, 230, WHITE, 6) + ''.join(rect(x + 20 + i * cw, y + 90, cw - 8, 120, CO[i] if full[i] else WHITE, 6) + t(x + 16 + i * cw + cw / 2, y + 158, n, 23) for i, n in enumerate(NE))
def back(x, y): return rect(x, y, 96, 130, TEAL, 8) + el(x + 48, y + 65, 16, 30, '#bfe8b0')
save('setup.g1.0', rect(0, 0, 800, 600, '#e6bf86', 0), back(362, 52), back(356, 46), back(350, 40), t(590, 110, '25 cards,', 28), t(590, 144, 'face down', 28), sheet(110, 260, [0] * 5), t(400, 318, "my plant's sheet", 29), t(400, 545, 'one sheet for each player', 28))
save('setup.g1.1', rect(0, 0, 800, 600, '#e6bf86', 0), sheet(110, 200, (1, 1, 0, 0, 1)), t(245, 258, "my plant's sheet", 29), rect(322, 20, 150, 110, CO[2], 8), t(397, 85, 'Air', 30), arr(397, 135, 397, 284), t(490, 85, 'need card: put it in', 26, 'start'), rect(50, 470, 170, 105, '#f0a59b', 8), t(135, 532, 'Trouble', 30), arr(205, 412, 420, 490), back(440, 460), t(560, 500, 'Trouble card: this', 25, 'start'), t(560, 532, 'need goes back', 25, 'start'), t(560, 564, 'under the pile', 25, 'start'))
save('setup.g1.2', rect(0, 0, 800, 600, '#e6bf86', 0), sheet(110, 300, [1] * 5), tube('M400,385 L400,220', 10, GREEN), el(365, 320, 34, 14, DARK, 25), el(435, 320, 34, 14, DARK, -25), *[el(400 + 48 * math.cos(a), 170 + 48 * math.sin(a), 34, 22, '#ef7fa4', math.degrees(a)) for a in [i * math.pi / 3 for i in range(6)]], circ(400, 170, 26, GOLD), t(160, 170, 'all five', 29), t(160, 204, 'boxes full', 29))
# ---- g2.2 from above
save('setup.g2.2', rect(0, 0, 800, 600, '#f0e4c8', 0), poly([(140, 300), (420, 190), (420, 410)], '#ffe9a8'), g(rect(-60, -18, 80, 36, '#5a6270', 6) + rect(18, -28, 26, 56, '#8a93a3', 4), 120, 300), t(120, 380, 'torch', 28), el(470, 255, 62, 24, '#4f7fb5') + el(470, 345, 62, 24, '#4f7fb5'), el(450, 300, 52, 100, '#e8a13a'), circ(450, 300, 48, HAIR), poly([(496, 288), (516, 300), (496, 312)], SKIN), t(660, 330, 'feet stay', 28), t(660, 362, 'pointing this way', 28), f'<path d="M560,240 A140,140 0 0 0 350,180" fill="none" stroke="{RED}" stroke-width="8"/>', poly([(330, 196), (362, 160), (370, 196)], RED), t(480, 110, 'turn your top half slowly', 28), t(400, 540, 'a child seen from above', 27))
# ---- p1.2
save('setup.p1.2', rect(0, 0, 800, 600, WALL, 0), rect(40, 300, 230, 70, TEAL, 8), *[sprout(65 + i * 30, 302, 90, 0) for i in range(7)], g(tube('M0,0 L150,34', 9, '#c6ced6') + tube('M0,34 L150,0', 9, '#c6ced6') + circ(176, 44, 20, 'none') + circ(176, -10, 20, 'none'), 75, 238), t(155, 425, '1. a grown-up', 27), t(155, 457, 'cuts', 27), f'<path class="o" d="M310,290 L530,290 Q510,380 420,380 Q330,380 310,290Z" fill="#d7dee4"/>', el(420, 290, 110, 24, BLUE), sprout(390, 300, 34, -12, w=6, s=.7), sprout(440, 300, 34, 12, w=6, s=.7), t(420, 425, '2. wash', 27), f'<path class="o" d="M570,290 L770,290 Q752,380 670,380 Q588,380 570,290Z" fill="#e8a13a"/>', el(670, 290, 100, 26, WHITE), *[g(el(-8, 0, 9, 5, DARK, 25) + el(8, 0, 9, 5, DARK, -25), 620 + i * 26, 286 + (i % 2) * 8) for i in range(5)], t(670, 425, '3. eat with', 27), t(670, 457, 'curd rice', 27))
# ---- c1
save('setup.c1.1', rect(0, 0, 800, 600, WALL, 0), rect(80, 330, 400, 190, '#c9985a', 6), circ(455, 440, 16, INK), g(rect(-10, -36, 420, 46, '#b07c42', 6), 80, 320, 1, -24), hand(470, 130, 200, .8), t(280, 560, 'look quickly, then close', 27), rect(570, 180, 190, 250, WHITE, 8), rect(570, 180, 190, 44, RED, 8), *[t(600 + (i % 4) * 44, 268 + (i // 4) * 48, str(i + 1), 24) + (f'<circle cx="{600+(i%4)*44}" cy="{260+(i//4)*48}" r="21" fill="none" stroke="{RED}" stroke-width="5"/>' if (i + 1) % 3 == 0 else '') for i in range(12)], t(665, 480, 'every 3rd day', 27))
save('setup.c1.2', rect(0, 0, 800, 600, WALL, 0), rect(60, 130, 680, 330, '#c9985a', 8), rect(80, 150, 640, 290, '#dcb27c', 4), potato(170, 300, .7), tube('M215,290 Q250,270 270,260', 10, PALE), q(480, 295, 110), circ(730, 295, 17, INK), hand(262, 350, -8, .9), t(170, 110, 'start here', 28), t(700, 110, 'hole', 28), t(400, 540, 'follow the shoot with your finger', 28))
# ---- spot, term
def sunfl(x): return tube(f'M{x},500 Q{x},330 {x+30},250', 13, GREEN) + el(x - 42, 400, 46, 20, DARK, 25) + el(x + 42, 360, 46, 20, DARK, -25) + g(''.join(el(a, 12, 11, 32, DARK, a) for a in (-28, 28)) + el(0, 0, 30, 36, '#a9d46a') + ''.join(el(a, -24, 9, 20, DARK, a) for a in (-20, 0, 20)), x + 38, 232, 1, 62)
save('spot.4', rect(0, 0, 800, 600, '#fde3c0', 0), sun(690, 150, 46), rect(-10, 490, 820, 130, '#a97a4c', 0), *[sunfl(x) for x in (90, 240, 390, 540)], t(600, 60, 'east, in the morning', 28), t(400, 560, 'young sunflower plants', 28, c=WHITE))
save('term.2', rect(0, 260, 800, 340, '#a87a54', 0), *[el(x, 380, 44, 34, '#7cae4c') for x in (140, 400)], tube('M420,404 Q440,440 430,490', 10, PALE), tube('M660,400 L664,530', 10, PALE), tube('M664,460 L700,500', 6, PALE), tube('M660,360 Q650,260 660,170', 11, GREEN), g(el(-26, -10, 28, 15, DARK, 20) + el(26, -10, 28, 15, DARK, -20), 660, 165), el(660, 380, 30, 24, '#7cae4c'), t(140, 560, '1. seed', 28, c=WHITE), t(400, 560, '2. root first', 28, c=WHITE), t(660, 560, '3. then shoot', 28, c=WHITE))
# ---- story: Meenakshi (girl, yellow), Anu (small, pink), Appa (blue)
KIT = rect(0, 0, 800, 600, '#e3efe2', 0)
def tumbler(x, y, b=0, hooked=False, bindi=-1, sp=True):
    o = rect(x - 46, y - 110, 92, 110, '#cfd6dc', 6) + el(x, y - 110, 46, 11, SOIL) + dot(x + bindi * 30, y - 56, 10, RED) * (bindi != 0)
    return o + (''.join((hook(x + i, y - 112, 84) if hooked else sprout(x + i, y - 112, 72, b)) for i in (-26, 0, 26)) if sp else ''.join(dot(x - 24 + i * 12, y - 112, 4) for i in range(5)))
def mee(x, y, arms=(), look=0): return body(x, y + 46, 260, '#f0b93a', SKIN2, arms) + head(x, y, 50, SKIN2, 'girl', look)
def anu(x, y, arms=(), look=0): return body(x, y + 40, 260, '#e58aa6', SKIN2, arms, 78) + head(x, y, 42, SKIN2, 'small', look)
def appa(x, y, arms=(), look=0): return body(x, y + 52, 320, '#5b86b8', SKIN2, arms, 120) + head(x, y, 56, SKIN2, 'appa', look)
KW = win(40, 90, 170, 220)
save('story.0', KIT, KW, mee(560, 210, (), -.8), table(430), tumbler(300, 480, sp=False, bindi=0), tube('M530,290 Q420,300 318,352', 20, '#f0b93a'), circ(314, 352, 15, SKIN2), circ(620, 470, 30, '#d7dee4') + dot(612, 466, 4) + dot(624, 462, 4) + dot(626, 476, 4), t(620, 540, 'kadugu', 27))
save('story.2', KIT, KW, appa(690, 160, (), -.7), anu(560, 270, (), -.7), mee(430, 200, (), -.7), table(440), tumbler(270, 500, 34, bindi=1), tube('M402,290 Q380,400 328,440', 20, '#f0b93a'), circ(326, 444, 15, SKIN2), curl(270, 280, 52))
save('story.3', KIT, KW, rect(430, 500, 150, 24, '#b07c42', 4) + thin(446, 520, 436, 600, INK, 8) + thin(564, 520, 574, 600, INK, 8), anu(505, 215, (), -.8), rect(-10, 440, 390, 180, WOOD, 0), tumbler(290, 500, 34, bindi=1), t(640, 160, 'after', 28), t(640, 194, 'breakfast', 28))
save('story.4', KIT, KW, appa(660, 170, (), -.8), mee(480, 220, (), -.8), table(440), tumbler(290, 500, hooked=True, bindi=1), t(480, 90, 'the same evening', 28))
save('story.5', KIT, KW, g(mee(0, -240, (), -.6), 640, 520, 1, -11), g(anu(0, -200, (), -.6), 480, 520, 1, -12), table(470), tumbler(290, 520, 34, bindi=-1))
# the picture of game card 5 (drink water), saved over app/content/media/cards/what-plants-need-L2-g1-0-05.jpg
save('card.g1.05', table(440), path('M290,130 L322,480 Q400,506 478,480 L510,130Z', '#cfd6dc'), el(400, 130, 110, 26, '#e9edf1'), el(400, 138, 94, 18, BLUE), thin(326, 190, 348, 440, '#ffffff', 12), thin(476, 190, 458, 440, '#9aa5af', 8), path('M317,425 Q400,452 483,425', 'none', 3))

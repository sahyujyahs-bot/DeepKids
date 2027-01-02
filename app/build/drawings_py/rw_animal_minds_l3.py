"""Drawings for sci.animals.animal-minds.L3: python3 rw_animal_minds_l3.py <out folder>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUTDIR = sys.argv[1]
from insects_l3 import wrap, circ, dot, el, poly, g, INK
from l45_h4 import rect, path, dashed, tube
from l5_two_strands import big, TEAL
os.makedirs(OUTDIR, exist_ok=True)
CREAM, WHITE, RED, BLUE, GREEN, YEL, ORG, GREY = '#fff6e0', '#ffffff', '#d9482b', '#4aa3df', '#6aa84f', '#f6c744', '#f28c28', '#a9adb8'
WATER, WOOD, GRASS, SAND, STONE, STEEL, BLACK = '#8fcbee', '#d9b27c', '#bcd98a', '#f0d9a0', '#9a9aa2', '#cfd5de', '#3a3646'
SK, SK2, PALE = '#b9794c', '#8f5a36', '#f3cdb0'

def save(k, body, bg=CREAM): open(f'{OUTDIR}/{k}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def ln(x1, y1, x2, y2, w=4, c=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def ar(x1, y1, x2, y2, c=RED, w=6):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 20
    p = [(x2, y2)] + [(x2 - L * math.cos(a + t), y2 - L * math.sin(a + t)) for t in (.45, -.45)]
    return ln(x1, y1, x2 - 12 * math.cos(a), y2 - 12 * math.sin(a), w, c) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{c}"/>'
def flip(b, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def bar(x, y, w, h, f): return rect(x, y, w, h, f, 0)
def table(y, f=WOOD): return rect(-10, y, 820, 620 - y, f, 0)
def panel(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 14)
def cloud(x, y, s, t='?', dash=True):
    d = f'M-60,20 C-95,15 -90,-30 -55,-28 C-50,-62 5,-66 15,-40 C55,-58 90,-20 62,2 C80,32 30,46 12,30 C-10,50 -50,46 -60,20Z'
    return g(f'<path d="{d}" fill="#fff" stroke="{INK}" stroke-width="4" {"stroke-dasharray=\'10 8\'" if dash else ""}/>' + big(0, 12, t, 44), x, y, s)

MOUTH = {'smile': 'M-13,12 Q0,26 13,12', 'flat': 'M-10,16 L10,16', 'sad': 'M-12,20 Q0,8 12,20'}
def head(x, y, s=1, skin=SK, hair='#2c2540', mood='smile', style='short', eyes='open'):
    b = ''
    if style == 'plait': b += tube('M30,0 Q52,30 40,84', 14, hair)
    b += circ(0, 0, 38, skin)
    if style != 'bald': b += f'<path class="o" d="M-38,-2 C-42,-52 42,-52 38,-2 C20,-22 -20,-22 -38,-2Z" fill="{hair}"/>'
    if style == 'bun': b += circ(0, -46, 14, hair)
    if style == 'cap': b += f'<path class="o" d="M-40,-10 C-40,-54 40,-54 40,-10Z" fill="{YEL}"/>' + rect(-8, -16, 62, 11, YEL, 5)
    if style == 'cap2': b += f'<path class="o" d="M-40,-10 C-40,-54 40,-54 40,-10Z" fill="{BLUE}"/>' + rect(-8, -16, 62, 11, BLUE, 5)
    if eyes == 'shut': b += path('M-19,2 Q-13,8 -7,2', 'none', 3) + path('M7,2 Q13,8 19,2', 'none', 3)
    elif mood == 'scared': b += circ(-13, 2, 8, '#fff') + dot(-13, 2, 3.5) + circ(13, 2, 8, '#fff') + dot(13, 2, 3.5)
    else: b += dot(-13, 2, 4.5) + dot(13, 2, 4.5)
    if mood == 'scared': b += el(0, 21, 7, 9, '#6b2a2a')
    elif mood == 'angry': b += ln(-22, -12, -7, -5) + ln(22, -12, 7, -5) + path(MOUTH['sad'], 'none', 3.5)
    else: b += path(MOUTH[mood], 'none', 3.5)
    return g(b, x, y, s)
def backhead(x, y, s=1, hair='#2c2540'): return g(circ(0, 0, 38, hair), x, y, s)
def kid(x, y, s=1, shirt=ORG, skin=SK, arms=((-52, 130), (52, 130)), legs=True, h=None, pants='#4c5b9c', back=False, behind=False, **k):
    b = ''.join(tube(f'M{s_ * 30},60 L{s_ * 54},104 L{s_ * 22},132', 15, shirt) for s_ in (-1, 1)) if behind else ''
    if legs: b += rect(-24, 150, 20, 74, pants, 6) + rect(4, 150, 20, 74, pants, 6) + el(-16, 226, 17, 8, '#6b4a3a') + el(16, 226, 17, 8, '#6b4a3a')
    b += rect(-34, 42, 68, 116, shirt, 20)
    for sx, (ax, ay) in zip((-30, 30), () if behind else arms): b += tube(f'M{sx},60 L{ax},{ay}', 15, shirt) + circ(ax, ay, 10, skin)
    b += backhead(0, 0) if back else head(0, 0, 1, skin, **k)
    return g(b, x, y, s)

def dog(x, y, s=1, mood='happy', col='#b5804a', left=False):
    "stands with feet at y, looks right"
    d = '#7c5430'
    leg = lambda x1, y1, x2, y2: tube(f'M{x1},{y1} L{x2},{y2}', 14, col)
    if mood == 'bow':
        b = tube('M-70,-112 Q-96,-140 -82,-172', 9, col) + leg(-62, -90, -66, -8) + leg(-44, -88, -46, -8) + leg(40, -30, 92, -8) + leg(36, -26, 74, -8)
        b += f'<path class="o" d="M-84,-100 C-76,-130 -40,-126 -10,-96 L62,-54 C66,-30 40,-16 16,-24 L-50,-66 C-76,-70 -88,-84 -84,-100Z" fill="{col}"/>'; hx, hy = 82, -62
    elif mood == 'sit':
        b = tube('M-52,-14 Q-92,-12 -98,-40', 9, col) + f'<path class="o" d="M-60,-6 C-64,-60 -20,-112 16,-116 L44,-76 L34,-6Z" fill="{col}"/>' + leg(28, -70, 32, -8) + el(-28, -16, 34, 18, col); hx, hy = 42, -124
    else:
        low = 16 if mood == 'scared' else 0
        t = {'happy': 'M-82,-84 Q-112,-112 -98,-140', 'scared': 'M-78,-62 Q-92,-30 -52,-26', 'relaxed': 'M-82,-82 Q-108,-74 -106,-38', 'angry': 'M-82,-86 L-140,-96'}[mood]
        b = (tube(t, 9, col) if mood != 'scared' else '') + leg(-62, -60, -64, -8) + leg(-40, -58, -40, -8) + leg(34, -58, 34, -8) + leg(56, -60, 58, -8)
        b += el(-10, -74 + low, 82, 32, col) + (tube(t, 9, col) if mood == 'scared' else ''); hx, hy = 78, -112 + low * 2.4
    ear = {'scared': el(-26, -8, 22, 9, d, -18), 'angry': poly([(-24, -22), (-16, -54), (2, -28)], d)}.get(mood, el(-20, 2, 12, 24, d, 14))
    hd = circ(0, 0, 31, col) + el(30, 10, 22, 14, '#e0b98a') + dot(48, 4, 7) + dot(8, -7, 5)
    if mood == 'angry': hd += ln(0, -20, 16, -14) + poly([(22, 18), (27, 28), (32, 18), (37, 28), (42, 18)], '#fff')
    elif mood in ('happy', 'bow', 'relaxed'): hd += path('M18,20 Q30,30 42,19', '#d9607a', 3)
    return (flip if left else g)(b + g(hd + ear, hx, hy), x, y, s)

def bird(x, y, s=1, col=BLACK, left=False, bend=False, beak='#55505f', belly=None, extra=''):
    "feet at y, looks right, tip of the beak at (96,-96), bent down: (92,-30)"
    b = poly([(-60, -58), (-128, -36), (-122, -18), (-50, -34)], col) + el(0, -56, 66, 36, col, -14) + (el(14, -44, 40, 20, belly, -14) if belly else '') + el(-14, -58, 44, 20, '#565166' if col == BLACK else col, -12)
    b += ln(-6, -22, -6, 0, 5) + ln(14, -24, 14, 0, 5) + ln(-6, 0, 8, 0, 5) + ln(14, 0, 28, 0, 5)
    hx, hy, r = (46, -66, 42) if bend else (48, -96, 0)
    b += g(poly([(20, -10), (52, 1), (20, 11)], beak) + circ(0, 0, 27, col) + circ(8, -6, 6, '#fff') + dot(9, -6, 3) + extra, hx, hy, 1, r)
    return (flip if left else g)(b, x, y, s)

def horse(x, y, s=1, left=True, blink=False):
    c, m = '#4d4758', '#25212e'
    b = f'<path class="o" d="M100,10 C60,20 20,70 -20,120 C-50,150 -85,165 -88,192 C-90,218 -60,228 -35,217 C10,200 50,190 82,168 C98,210 90,280 60,360 L330,360 C320,200 250,50 130,5Z" fill="{c}"/>'
    b += f'<path class="o" d="M112,-4 C200,10 300,120 336,360 L300,360 C270,230 215,110 118,40 C96,60 84,50 92,20Z" fill="{m}"/>' + poly([(88, 18), (98, -50), (126, 10)], c)
    b += circ(42, 86, 11, '#fff') + dot(40, 87, 7) + dot(-66, 188, 6) + path('M-78,206 Q-58,212 -40,200', 'none', 3.5) + poly([(50, 44), (62, 56), (50, 68), (42, 58)], '#fff')
    if blink: b += rect(18, 58, 56, 56, '#8a5a34', 10) + path('M74,84 L110,40', 'none', 7, '#8a5a34')
    return (g if left else flip)(b, x, y, s)

def glass(x, y, w=130, h=220, level=.5, inside='', over=''):
    "x = middle, y = bottom; level = part of the height that is filled"
    t, wy = w * .07, y - h * level
    half = lambda yy: w / 2 - t * (1 - (y - yy) / h)
    b = f'<path d="M{x-half(wy):.0f},{wy:.0f} L{x+half(wy):.0f},{wy:.0f} L{x+half(y):.0f},{y} L{x-half(y):.0f},{y}Z" fill="{WATER}"/>' + inside
    b += f'<path class="o n" d="M{x-w/2},{y-h} L{x-w/2+t:.0f},{y} L{x+w/2-t:.0f},{y} L{x+w/2},{y-h}"/>' + el(x, y - h, w / 2, 8, 'none') + ln(x - half(wy), wy, x + half(wy), wy, 3, '#2f7fb5')
    return b + over
def stones(pts, r=17): return ''.join(el(x, y, r, r * .8, STONE, (i * 37) % 40 - 20) for i, (x, y) in enumerate(pts))
def worm(x, y, s=1): return g(path('M-26,0 Q-14,-12 0,0 T26,0', 'none', 20, INK) + path('M-26,0 Q-14,-12 0,0 T26,0', 'none', 13, '#f08aa0') + dot(24, -3, 2.6), x, y, s)
def foam(x, y, r=11): return poly([(x - r, y - r * .6), (x + r * .2, y - r), (x + r, y - r * .2), (x + r * .6, y + r * .8), (x - r * .7, y + r * .7)], '#fff')
def cup(x, y, s=1, f=STEEL): return g(f'<path class="o" d="M-34,-90 L34,-90 L46,0 L-46,0Z" fill="{f}"/>' + ln(-22, -76, -28, -16, 5, '#fff'), x, y, s)
def bowl(x, y, s=1): return g(f'<path class="o" d="M-62,0 C-58,-62 58,-62 62,0Z" fill="{STEEL}"/>' + path('M-38,-14 C-34,-34 -18,-40 -6,-42', 'none', 5, '#fff'), x, y, s)
def coin(x, y, r=18): return circ(x, y, r, YEL) + circ(x, y, r * .6, '#fbe08a')
def q(x, y, s=70, c=RED): return big(x, y, '?', s, c)
def pencil(x, y, rot=-30, s=1): return g(rect(-60, -8, 110, 16, YEL, 2) + poly([(50, -8), (76, 0), (50, 8)], '#f3cdb0') + rect(-74, -8, 16, 16, '#f08aa0', 3), x, y, s, rot)
def neuron(x, y, s=1, col='#f0a3b8', rot=0, axon=170):
    b = ''.join(tube(d, 9, col) for d in ('M0,0 L-62,-46 L-88,-44', 'M-62,-46 L-66,-76', 'M0,0 L-74,6 L-98,-8', 'M-74,6 L-92,28', 'M0,0 L-44,58 L-70,70', 'M-44,58 L-36,84', 'M0,0 L-8,-66 L-26,-90'))
    b += tube(f'M0,0 L{axon},0 L{axon+34},-28', 9, col) + tube(f'M{axon},0 L{axon+40},2', 9, col) + tube(f'M{axon},0 L{axon+32},30', 9, col)
    return g(b + circ(0, 0, 32, col) + circ(0, 0, 12, '#8d6cc4'), x, y, s, rot)
def spark(x, y, s=1): return g(poly([(0, -24), (7, -7), (24, 0), (7, 7), (0, 24), (-7, 7), (-24, 0), (-7, -7)], YEL), x, y, s)

def three(k, h='Say or write three things'):
    b = big(400, 62, h, 32)
    for i, (t, c) in enumerate((('What I think now', '#dff0d2'), ('What I saw', '#d9ecf8'), ('Why it happened', '#fbe3c8'))):
        b += panel(70, 100 + i * 158, 660, 138, c) + big(100, 142 + i * 158, t, 28, INK, 'start') + ln(100, 180 + i * 158, 700, 180 + i * 158, 2, '#8a8698') + ln(100, 214 + i * 158, 700, 214 + i * 158, 2, '#8a8698')
    save(k, b)
def axes(k, ytitle, labs, top, h='Draw your bars here'):
    b = big(400, 50, h, 32) + panel(40, 76, 720, 500) + big(70, 120, ytitle, 26, INK, 'start') + ln(140, 480, 720, 480, 5) + ln(140, 480, 140, 146, 5)
    n = 4 if top % 4 == 0 else 5
    for i in range(n + 1): b += ln(130, 480 - i * 312 / n, 140, 480 - i * 312 / n, 4) + big(122, 489 - i * 312 / n, str(top * i // n), 24, INK, 'end')
    w = 580 / len(labs)
    for i, l in enumerate(labs):
        x = 140 + w * (i + .5); b += f'<rect x="{x-50}" y="330" width="100" height="150" fill="none" stroke="#8a8698" stroke-width="4" stroke-dasharray="10 9"/>' + q(x, 430, 60, '#8a8698')
        for j, p in enumerate(l.split('|')): b += big(x, 515 + j * 30, p, 25)
    save(k, b)

# ---- the opening
def pot(x, y, wy, inside=''):
    d = f'M-50,-190 L50,-190 C40,-160 110,-130 110,-70 C110,-20 80,0 50,0 L-50,0 C-80,0 -110,-20 -110,-70 C-110,-130 -40,-160 -50,-190Z'
    cid = f'p{x}'
    return g(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="#f3dcc6"/><g clip-path="url(#{cid})"><rect x="-120" y="{wy}" width="240" height="{-wy}" fill="{WATER}"/>{inside}</g><path d="{d}" fill="none" stroke="#a85a32" stroke-width="12"/>' + el(0, -190, 56, 9, 'none'), x, y)
save('hook', big(200, 50, 'The water is too low', 28) + big(600, 50, 'Pebbles in, water up', 28) + ln(400, 20, 400, 590, 4) + table(500, SAND) + ln(400, 500, 400, 600, 4)
 + pot(125, 520, -50) + bird(312, 520, .68, left=True) + stones([(262, 540), (296, 546), (332, 540), (228, 548)], 12)
 + rect(636, 425, 90, 95, '#b98a5a', 4) + pot(530, 520, -172, stones([(-70, -14), (-36, -14), (0, -14), (36, -14), (70, -14), (-80, -40), (-46, -42), (-10, -42), (26, -42), (62, -40), (-62, -68), (-24, -70), (14, -70), (50, -68), (-40, -96), (0, -98), (36, -94)], 20))
 + bird(664, 425, .8, left=True) + big(200, 585, 'no way to reach it', 25) + big(600, 585, 'now the crow can drink', 25), '#dceffa')

# ---- 1 what we can see
save('expl.0', big(400, 46, 'We cannot see a thought', 32) + cloud(210, 126, .8) + cloud(590, 126, .8) + head(210, 250, 1.3, style='bun') + bird(560, 300, 1)
 + big(400, 350, 'What we can see or hear', 32) + panel(60, 380, 300, 180, '#dff0d2') + big(210, 430, 'what your friend does', 24) + big(210, 480, 'what their face shows', 24) + big(210, 530, 'what they say', 24)
 + panel(440, 380, 300, 180, '#dff0d2') + big(590, 455, 'what the crow does', 25) + big(590, 505, '(no words)', 24))
def nut(x, y, r=13, br=False): return (circ(x, y, r, '#a8713f') + path(f'M{x-r},{y} Q{x},{y+6} {x+r},{y}', 'none', 3)) if not br else (path(f'M{x-22},{y} A11,11 0 0 0 {x},{y}Z', '#a8713f') + path(f'M{x+8},{y} A11,11 0 0 0 {x+30},{y}Z', '#a8713f') + circ(x + 4, y + 9, 5, '#f0dca8'))
def car(x, y, s=1): return g(f'<path class="o" d="M-90,0 L-90,-34 L-54,-40 L-34,-72 L36,-72 L58,-40 L90,-32 L90,0Z" fill="{RED}"/>' + poly([(-44, -42), (-28, -64), (0, -64), (0, -42)], '#d9ecf8') + poly([(8, -42), (8, -64), (32, -64), (46, -42)], '#d9ecf8') + circ(-50, 2, 17, '#3a3a44') + circ(50, 2, 17, '#3a3a44'), x, y, s)
b = ''
for i in range(3): b += rect(14 + i * 262, 70, 248, 470, '#dceffa', 10) + rect(14 + i * 262, 430, 248, 110, '#8b8b94', 0) + big(138 + i * 262, 50, ('1. The crow drops a nut', '2. A car cracks it', '3. The crow eats')[i], 22 if i == 0 else 24)
b += ln(14, 170, 262, 170, 5) + bird(140, 170, .8) + nut(222, 260) + dashed([(222, 282), (222, 420)], RED, 5) + car(392, 470, 1.15) + nut(345, 498, 13, True) + bird(656, 500, .8, bend=True) + nut(734, 498, 13, True) + big(400, 580, 'We see this. We do not see what the crow thinks.', 26)
save('expl.0.0', b.replace('font-size:22px', 'font-size:23px'))

# ---- 2 learning
def bell(x, y, s=1): return g(path('M-26,16 C-20,0 -24,-34 0,-36 C24,-34 20,0 26,16Z', YEL) + circ(0, 22, 6, '#b5803a') + path('M36,-24 Q48,-6 36,14', 'none', 4) + path('M-36,-24 Q-48,-6 -36,14', 'none', 4), x, y, s)
def food(x, y): return f'<path class="o" d="M{x-44},{y-22} L{x+44},{y-22} L{x+32},{y} L{x-32},{y}Z" fill="{STEEL}"/>' + ''.join(circ(x + k, y - 27, 9, '#a8713f') for k in (-26, -9, 9, 26))
def drool(x, y): return ''.join(el(x, y + k, 4, 8, '#5ab4e8') for k in (0, 20))
b = ''
for i, t in enumerate(('1. Food comes', '2. Many times: sound, then food', '3. Only the sound')):
    y = 20 + i * 194; b += panel(20, y, 760, 182, ('#fffdf5', '#fffdf5', '#e6f3da')[i]) + big(44, y + 40, t, 27, INK, 'start') + dog(620, y + 172, .85, 'sit', left=True) + drool(548, y + 90)
    if i != 2: b += food(430, y + 160)
    if i: b += bell(140, y + 110, 1.2)
    if i == 1: b += ar(210, y + 115, 340, y + 125) + big(275, y + 95, 'then', 24)
    if i == 2: b += big(360, y + 125, 'no food yet', 26)
b += big(720, 70, 'drool', 25) + big(720, 264, 'drool', 25) + big(716, 458, 'drool', 25)
save('expl.1.0', b)
def cat(x, y, s=1, col='#e0a25a'):
    return g(tube('M-60,-40 Q-100,-60 -88,-100', 9, col) + ''.join(tube(f'M{a},-34 L{a},-8', 13, col) for a in (-46, -28, 24, 42)) + el(-4, -48, 60, 28, col) + poly([(34, -92), (38, -120), (56, -102)], col) + poly([(62, -102), (82, -118), (82, -90)], col) + circ(58, -80, 27, col) + dot(50, -84, 4) + dot(68, -84, 4) + poly([(55, -74), (63, -74), (59, -69)], '#d9607a') + ln(74, -72, 96, -76, 2) + ln(74, -68, 96, -66, 2), x, y, s)
b = big(210, 46, "Thorndike's puzzle box", 28) + rect(40, 130, 330, 300, '#f0d9b0', 4) + cat(170, 420, 1.15)
b += ''.join(ln(x, 130, x, 430, 7, '#a8713f') for x in (40, 84, 128, 172, 216, 260)) + rect(282, 200, 88, 230, '#c98f55', 4) + big(326, 320, 'door', 25)
b += path('M150,130 L150,172', 'none', 5) + circ(150, 190, 18, 'none') + ar(172, 196, 280, 262) + big(60, 110, 'loop', 25) + ar(88, 118, 132, 180, INK, 4) + food(326, 512) + big(190, 510, 'food outside', 25) + big(205, 565, 'loop pulled: door opens', 25)
b += big(595, 46, 'Time to get out', 28) + ln(430, 470, 780, 470, 5)
for x, h, t in ((450, 330, 'first|time'), (565, 170, 'later'), (685, 60, 'much later')): b += rect(x, 470 - h, 74, h, ORG, 4) + ''.join(big(x + 37, 505 + j * 30, p, 23) for j, p in enumerate(t.split('|')))
save('expl.1.1', b + big(640, 110, 'a sketch', 24) )

# ---- 3 born ready
def turtle(x, y, s=1): return g(el(-34, 22, 22, 9, '#6f8f5a', 30) + el(34, 22, 22, 9, '#6f8f5a', -30) + circ(62, -2, 17, '#6f8f5a') + dot(68, -6, 4) + el(0, 0, 50, 30, '#7d7a52') + path('M-24,-22 L-14,22 M6,-28 L10,26 M-46,0 L48,0', 'none', 3) + el(30, 28, 26, 9, '#6f8f5a', 20), x, y, s)
def web(x, y, r):
    import math
    P = lambda a, d: (x + d * math.cos(a), y + d * math.sin(a)); A = [k * math.pi / 5 for k in range(10)]
    b = ''.join(ln(x, y, *[round(v) for v in P(a, r)], 2) for a in A)
    for d in (.28, .5, .72, .92): b += f'<polygon points="{" ".join(f"{P(a, r*d)[0]:.0f},{P(a, r*d)[1]:.0f}" for a in A)}" fill="none" stroke="{INK}" stroke-width="2"/>'
    return b + ''.join(ln(x, y, x + dx, y + dy, 4) for dx in (-26, 26) for dy in (-20, -6, 10, 24)) + el(x, y + 4, 13, 18, '#8a5a34') + circ(x, y - 15, 8, '#8a5a34')
save('expl.2', rect(-10, 250, 820, 360, SAND, 0) + path('M560,250 C600,330 540,420 620,610 L820,610 L820,240Z', '#6fb9e0') + path('M560,250 C600,330 540,420 620,610', 'none', 14, '#fff') + turtle(400, 410, 1.5)
 + ''.join(ln(60 + k * 34, 424, 72 + k * 34, 400, 5, '#c9a866') + ln(60 + k * 34, 452, 72 + k * 34, 476, 5, '#c9a866') for k in range(8)) + big(400, 60, 'Just hatched, and off to the sea', 32) + big(400, 104, 'nobody shows the way', 28) + big(700, 420, 'sea', 32), '#dceffa')
save('expl.2.0', panel(20, 20, 370, 560, '#e6f3da') + panel(410, 20, 370, 560, '#d9ecf8') + big(205, 64, 'Born ready to do it', 28) + big(595, 64, 'Learned it', 28)
 + turtle(195, 150, 1.1) + big(205, 232, 'a baby turtle finds the sea', 24) + web(205, 390, 118) + big(205, 560, "a spider's first web", 24)
 + dog(560, 300, .95, 'sit') + tube('M745,160 L690,190', 15, ORG) + rect(664, 166, 16, 44, SK, 7) + big(715, 128, 'Sit!', 28) + big(595, 340, 'a dog sits when told to', 24) + bird(530, 520, .9) + tube('M690,440 L690,500', 6, GREY) + head(690, 430, .7, '#e8c9a0', style='bald', mood='flat') + big(595, 560, 'a crow shouts at one mask', 24))

# ---- 4 remembering places
def grey(x, y, s=1, left=False, bend=False): return bird(x, y, s, '#b9b4b4', left, bend, '#3a3646').replace('<polygon class="o" points="-60,-58', '<polygon class="o" points="-60,-58').replace(f'fill="#b9b4b4" transform="rotate(-12', f'fill="{BLACK}" transform="rotate(-12')
def rock(x, y, s=1): return g(f'<path class="o" d="M-44,0 C-48,-40 -20,-66 6,-62 C36,-58 48,-26 44,0Z" fill="{STONE}"/>', x, y, s)
def seed(x, y): return el(x, y, 9, 13, '#a8713f', 20)
b = ''
for i, (t, sh) in enumerate((('The seeds are hidden between two stones', 0), ('The stones are moved: the bird digs in the wrong place', 210))):
    y = i * 300; b += rect(-10, y + 190, 820, 110, '#c49a66', 0) + big(400, y + 40, t, 26) + rock(180 + sh, y + 190) + rock(400 + sh, y + 190) + seed(284, y + 222) + seed(300, y + 226)
b += grey(306, 190, .8, left=True) + ar(180, 385, 380, 385) + ar(410, 385, 600, 385) + grey(460, 490, .8, bend=True) + el(530, 496, 30, 10, '#7a5836') + big(290, 585, 'the seeds are still here', 25) + big(290, 285, 'seeds', 25) + ln(-10, 300, 810, 300, 4)
save('expl.3.0', b, '#eef5dc')
def jay(x, y, s=1, left=False): return bird(x, y, s, '#4f86c0', left, False, '#3a3646', '#d9dde2')
def wormpile(x, y, bad=False):
    c = '#8a8468' if bad else '#f0b48a'
    return ''.join(path(f'M{x-34+k*16},{y-k%2*14} q10,-16 20,0 t20,0', 'none', 15, INK) + path(f'M{x-34+k*16},{y-k%2*14} q10,-16 20,0 t20,0', 'none', 9, c) for k in range(3)) + (''.join(path(f'M{x-20+k*26},{y-38} q-8,-10 0,-20 t0,-20', 'none', 4, '#7a9a4a') for k in range(3)) if bad else '')
def pnut(x, y): return g(path('M-24,0 C-26,-16 -6,-16 0,-8 C6,-16 28,-16 26,0 C28,16 6,16 0,8 C-6,16 -26,16 -24,0Z', '#dcb277') + dot(-12, 0, 2) + dot(12, 2, 2), x, y)
b = ''
for i, t in enumerate(('After 4 hours', 'After 5 days')):
    y = i * 300; b += panel(20, y + 14, 760, 276, '#fffdf5') + big(50, y + 58, t, 30, INK, 'start') + jay(160, y + 230, 1.05) + wormpile(640, y + 120, i == 1) + pnut(600, y + 220) + pnut(650, y + 232) + pnut(692, y + 214) + big(640, y + 164, ('fresh worms', 'worms gone bad')[i], 25) + big(640, y + 272, 'peanuts, still good', 25)
    b += ar(300, y + 140, 540, y + 110) if i == 0 else ar(300, y + 165, 540, y + 216)
save('expl.3.1', b)
b = rect(-10, 470, 820, 140, '#c9c3b4', 0) + ln(0, 130, 800, 130, 5)
b += ''.join(bird(x, 130, .68) + path(f'M{x+76},{72} l20,-12 M{x+80},{84} l24,0 M{x+74},{96} l18,12', 'none', 4, RED) for x in (80, 230)) + bird(510, 130, .68) + bird(660, 130, .68)
MASK = lambda x, y, c, m: head(x, y, 1, c, mood=m, style='bald') + path(f'M{x-22},{y-14} q9,-9 18,0 M{x+4},{y-14} q9,-9 18,0', 'none', 5)
b += kid(190, 300, 1, BLUE, SK, style='bald') + MASK(190, 300, '#ead2b4', 'angry') + kid(600, 300, 1, GREEN, SK, style='bald') + MASK(600, 300, '#f6c744', 'flat') + big(200, 200, 'Caw! Caw!', 30, RED) + big(200, 578, 'the mask they remember', 27) + big(600, 578, 'a different mask', 27)
save('expl.4.0', b, '#dceffa')

# ---- 6 play
save('expl.5.0', big(200, 50, 'Play', 34) + big(600, 50, 'A real fight', 34) + ln(400, 20, 400, 580, 4) + rect(-10, 400, 820, 210, GRASS, 0) + ln(400, 400, 400, 600, 4)
 + dog(110, 410, .95, 'bow') + dog(300, 410, .7, 'happy', '#d9b27c', left=True) + dog(504, 410, .7, 'angry') + dog(686, 410, .7, 'angry', '#8f8f98', left=True)
 + big(200, 465, 'front legs down, tail up', 25) + big(200, 505, 'loose bodies', 25) + big(200, 545, 'nobody gets hurt', 25) + big(600, 465, 'stiff bodies', 25) + big(600, 505, 'teeth show', 25) + big(600, 545, 'one wants to get away', 25) + big(140, 190, 'a play bow', 26) + ar(140, 200, 120, 235, INK, 4), '#eef5fb')
def bee(x, y, s=1): return g(el(-14, -26, 30, 15, '#dff0fa', -25) + el(12, -28, 30, 15, '#dff0fa', 20) + el(0, 0, 40, 26, '#f2b632') + rect(-16, -24, 10, 48, '#2c2540', 3) + rect(6, -25, 10, 50, '#2c2540', 3) + circ(40, 0, 16, '#2c2540') + el(-34, 0, 10, 16, '#fff'), x, y, s)
b = big(400, 46, 'Seen from above', 30) + rect(30, 80, 740, 490, '#f4ead2', 10) + rect(30, 240, 640, 110, '#fffdf5', 0) + rect(560, 220, 190, 150, '#fffdf5', 10)
b += ar(190, 295, 540, 295, '#8a8698', 7) + big(360, 275, 'the straight way to the food', 26) + el(655, 295, 60, 34, STEEL) + el(655, 290, 42, 20, '#f2b632') + big(655, 400, 'food', 27) + big(96, 300, 'door', 27)
b += ''.join(circ(x, y, 19, c) for x, y, c in ((120, 480, YEL), (230, 520, RED), (560, 500, BLUE), (700, 510, '#8d6cc4'), (480, 530, GREEN), (300, 130, YEL), (480, 160, BLUE), (160, 150, RED))) + dashed([(190, 310), (270, 360), (310, 420)], RED, 5) + bee(340, 455, 1.15) + circ(414, 458, 20, ORG) + path('M396,420 q24,-14 44,4', 'none', 4, RED) + big(400, 400, '', 24) + big(560, 440, 'the bee rolls a ball', 26)
save('expl.5.1', b)

# ---- 8 tools
def log(x, y, w, h): return rect(x, y, w, h, '#a9794a', 30) + path(f'M{x+20},{y+22} L{x+w-60},{y+22} M{x+40},{y+h-20} L{x+w-20},{y+h-20}', 'none', 3, '#7a5430')
def grub(x, y, s=1): return g(''.join(circ(k * 15, abs(k - 1.5) * 4, 13, '#f2e2b8') for k in range(4)) + circ(-12, 6, 9, '#a8713f'), x, y, s)
save('expl.7.0', ''.join(panel(14 + i * 262, 70, 248, 470, '#eef5dc') + big(138 + i * 262, 48, t, 25) for i, t in enumerate(('1. Break it off', '2. Trim it', '3. Pull')))
 + tube('M120,520 L120,330 L70,130', 12, '#8a6a42') + tube('M120,330 L190,190', 12, '#8a6a42') + el(66, 120, 26, 12, GREEN, 50) + el(200, 180, 28, 12, GREEN, -50) + el(96, 210, 24, 10, GREEN, 20) + dashed([(70, 372), (170, 372)], RED, 6) + big(190, 412, 'break here', 24, RED)
 + tube('M400,490 L400,210 L400,180', 12, '#8a6a42') + tube('M400,490 L366,452', 12, '#8a6a42') + big(330, 430, 'hook', 26)
 + rect(548, 300, 230, 226, '#a9794a', 8) + rect(660, 300, 64, 190, '#3f2c1c', 6) + bird(622, 300, .58) + tube('M650,240 L700,248 L700,440 L680,418', 8, '#c9a06a') + grub(672, 458, .7) + big(606, 380, 'dead', 25) + big(606, 410, 'wood', 25) + big(400, 580, 'a twig becomes a hook', 28))
def wiretube(x, hook):
    b = rect(x - 70, 130, 140, 400, '#e4f2f9', 10) + path(f'M{x-32},{510} L{x-38},{450} L{x+38},{450} L{x+32},{510}Z', RED) + path(f'M{x-36},450 C{x-36},370 {x+36},370 {x+36},450', 'none', 6)
    lift = -70 if hook else 0
    if hook: b = rect(x - 70, 130, 140, 400, '#e4f2f9', 10) + g(path(f'M{x-32},510 L{x-38},450 L{x+38},450 L{x+32},510Z', RED) + path(f'M{x-36},450 C{x-36},370 {x+36},370 {x+36},450', 'none', 6), 0, lift)
    return b + (path(f'M{x+14},60 L{x+14},{398+lift} Q{x+14},{418+lift} {x-4},{414+lift} L{x-10},{390+lift}', 'none', 8, '#6b6b78') if hook else path(f'M{x+50},60 L{x+50},440', 'none', 8, '#6b6b78'))
save('expl.7.1', wiretube(220, False) + wiretube(580, True) + big(220, 40, 'straight wire', 29) + big(580, 40, 'wire with a hook', 29) + big(220, 575, 'slides past the handle', 27) + big(580, 575, 'catches the handle', 27) + ar(690, 400, 690, 260) + big(725, 330, 'up', 27))
save('expl.8.0', rect(-10, 400, 820, 210, '#7fb9c9', 0) + path('M520,10 C560,120 600,60 800,120', 'none', 22, '#8a6a42') + path('M600,90 q60,46 120,8', '#b08a5a', 5) + bird(660, 88, .7, '#fdfdfd', left=True, beak=YEL)
 + path('M40,410 C60,370 130,356 200,372 C300,384 400,380 470,392 C490,398 490,410 470,412Z', '#7d8a5a') + circ(150, 366, 17, '#7d8a5a') + dot(152, 362, 6) + el(446, 388, 10, 6, '#5f6a44') + ''.join(poly([(x, 411), (x + 7, 424), (x + 14, 411)], '#fff') for x in range(250, 460, 26))
 + tube('M250,350 L420,388', 9, '#8a6a42') + tube('M270,392 L410,352', 9, '#8a6a42') + q(340, 320, 70) + big(250, 470, 'sticks on the snout', 27) + big(620, 190, 'a bird who needs twigs', 27) + big(400, 560, 'A trick, or just floating sticks?', 30), '#e6f3e4')

# ---- 10 the rook test. Same water in all three: 900 units of height*width
def tubew(x, level, st='', wy=None): return glass(x, 500, 104, 330, level, st, worm(x, 500 - 330 * level - 7, .8))
ROCKS = [(-26, 486), (4, 488), (30, 484), (-20, 458), (12, 460), (34, 452), (-8, 432), (22, 428)]
b = table(500)
for i, (lv, n) in enumerate(((.42, 0), (.58, 4), (.76, 8))):
    x = 80 + i * 252; b += tubew(x, lv, stones([(x + a, y) for a, y in ROCKS[:n]], 17)) + big(x + 20, 50, ('1. Too low', '2. Stones go in', '3. Within reach')[i], 27)
    b += rect(x + 62, 330, 96, 170, '#c9a06a', 4)
b += ''.join(bird(194 + i * 252, 330, .64, left=True) for i in range(3)) + el(372, 146, 15, 12, STONE) + ar(352, 158, 338, 212) + big(400, 560, 'the same water each time, pushed up by the stones', 27)
save('expl.9.0', b)
b = table(470) + big(200, 50, 'A stone sinks', 30) + big(600, 50, 'Thermocol floats', 30)
b += glass(200, 470, 190, 300, .66, el(200, 430, 62, 38, STONE)) + glass(600, 470, 190, 300, .505, '', poly([(540, 318), (560, 268), (632, 262), (664, 300), (650, 326)], '#fff'))
b += dashed([(80, 320), (720, 320)], '#8a8698', 4) + big(400, 352, 'water at the start', 24) + ar(330, 312, 330, 278) + big(200, 515, 'takes up room in the water', 25) + big(200, 548, 'so the water goes up', 25) + big(600, 515, 'sits on top', 25) + big(600, 548, 'the water hardly moves', 25)
save('expl.9.1', b)

# ---- 12 Hans
rows = (('The person knows the answer', 'and Hans can see them', 'right', GREEN), ('The person does not know', 'the answer', 'wrong', RED), ('Hans cannot see', 'the person', 'wrong', RED))
b = big(300, 52, 'When was Hans right?', 32)
for i, (a, c, r, col) in enumerate(rows):
    y = 84 + i * 168; b += panel(30, y, 740, 152, '#fffdf5') + big(56, y + 66, a, 27, INK, 'start') + big(56, y + 106, c, 27, INK, 'start') + (path(f'M560,{y+72} l24,28 l52,-62', 'none', 14, col) if r == 'right' else path(f'M570,{y+42} l56,60 M626,{y+42} l-56,60', 'none', 14, col)) + big(708, y + 86, r, 28, col)
save('expl.11.0', b)
def asker(x, rot): # a person from the side, looking right
    hd = g(circ(0, 0, 44, PALE) + poly([(40, -4), (60, 10), (40, 14)], PALE) + dot(20, -6, 5) + path('M22,22 L38,20', 'none', 4) + f'<path class="o" d="M-44,4 C-52,-56 44,-62 40,-14 C10,-24 -10,-10 -14,16Z" fill="#8a5a34"/>' + rect(-58, -38, 120, 12, '#3a3646', 5) + rect(-34, -82, 68, 46, '#3a3646', 8), 30, -66)
    return g(rect(-50, 0, 86, 220, '#5b6a86', 26) + tube('M0,40 L30,150', 20, '#5b6a86') + circ(32, 160, 12, PALE) + g(rect(-6, -24, 30, 40, PALE, 8) + hd, 0, 0, 1, rot), x, 240)
def hoof(x, y): return tube(f'M{x+40},{y-120} L{x+14},{y-56} L{x},{y-22}', 26, '#4d4758') + poly([(x - 24, y), (x - 16, y - 26), (x + 16, y - 26), (x + 22, y)], '#25212e')
b = big(200, 46, 'Hans taps 1, 2, 3, 4', 28) + big(600, 46, 'At 5 the head comes up', 28) + ln(400, 20, 400, 590, 4) + rect(-10, 470, 820, 140, '#d3cec0', 0) + ln(400, 470, 400, 600, 4)
b += asker(110, 24) + asker(510, 4) + hoof(290, 470) + path('M262,486 q28,12 56,0', 'none', 5, RED) + hoof(690, 486) + ar(560, 128, 560, 84) + big(200, 530, 'the head is bent forward', 25) + big(200, 566, 'to watch the hoof', 25) + big(600, 530, 'Hans sees it and stops', 25) + big(600, 566, '(really a much smaller move)', 23)
save('expl.11.1', b.replace('translate(510 240)', 'translate(500 240)'))

# ---- 13 dogs
b = table(330, '#e9cf9a') + kid(400, 180, 1.15, ORG, SK, ((-150, 176), (40, 128)), legs=False, style='plait') + el(400, 372, 70, 26, '#4c5b9c') + bowl(170, 440, 1.2) + bowl(600, 440, 1.2) + dog(420, 570, .9, 'happy', left=True) + dashed([(318, 478), (244, 440)], RED, 5)
save('expl.12.0', b + big(400, 46, 'She points, and the dog goes there', 30) + big(400, 90, 'one bowl has food under it', 26))
b = table(430, '#e9cf9a') + panel(90, 90, 250, 280) + panel(460, 90, 250, 280) + head(215, 230, 2.1, SK, style='bun') + head(585, 230, 2.1, SK2, mood='angry') + dog(330, 560, 1.35, 'happy', left=True) + big(215, 56, 'happy', 30) + big(585, 56, 'angry', 30) + ar(178, 395, 200, 345)
save('expl.12.1', b + big(590, 540, 'touch the happy face', 27))

# ---- 15 neurons
b = circ(120, 130, 42, ORG) + path('M80,120 Q120,140 160,120', 'none', 4) + big(120, 215, 'ball', 27)
b += f'<path class="o" d="M350,470 L350,400 C330,380 322,340 300,330 L274,322 L296,270 C290,150 380,90 470,96 C590,104 630,220 590,310 C566,360 556,400 560,470Z" fill="{SK}"/>' + f'<path class="o" d="M350,220 C350,150 420,120 480,128 C560,136 590,200 560,250 C540,280 500,270 480,290 C450,300 430,270 400,270 C370,266 350,250 350,220Z" fill="#f4a9bb"/>' + path('M390,180 q20,24 44,4 M460,160 q10,30 40,20 M420,230 q30,-20 50,10 M510,230 q20,-26 36,-2', 'none', 4)
b += circ(322, 270, 13, '#fff') + dot(318, 270, 6) + ar(172, 150, 298, 255) + ar(336, 256, 372, 232) + ar(470, 300, 470, 510) + big(470, 86, 'brain', 29) + big(250, 290, 'eye', 27) + rect(300, 468, 330, 140, BLUE, 30) + tube('M600,500 L700,420', 26, BLUE) + circ(708, 410, 26, SK) + ar(480, 515, 660, 440) + big(715, 365, 'hand', 27)
save('expl.14', b)
b = big(400, 50, 'One neuron passes a message to the next', 30) + neuron(200, 300, 1.15, axon=230) + neuron(640, 300, 1.15, '#a9d3a0', axon=70) + spark(360, 300, 1.1) + ar(400, 262, 470, 262)
b += big(110, 470, 'branches collect', 26) + big(110, 502, 'messages', 26) + ar(100, 440, 112, 396, INK, 4) + big(200, 150, 'the body of the cell', 26) + ar(205, 162, 202, 254, INK, 4) + big(375, 390, 'one long thread', 26) + ar(372, 362, 372, 318, INK, 4) + big(380, 212, 'signal', 27, RED) + big(640, 470, 'the next neuron', 26) + big(520, 545, 'a very small gap between them', 26) + ar(516, 515, 506, 345, INK, 4)
save('expl.14.0', b)
def ion(x, y): return circ(x, y, 17, ORG) + ln(x - 8, y, x + 8, y, 4) + ln(x, y - 8, x, y + 8, 4)
b = big(400, 44, "A piece of a neuron's long thread", 30) + rect(-10, 200, 820, 200, '#fbd9e1', 0)
b += ''.join(rect(x0, yy, w, 18, '#c96f88', 4) for yy in (191, 391) for x0, w in ((-10, 120), (160, 190), (400, 190), (640, 170))) + ''.join(rect(590, yy, 50, 18, '#6b6b78', 2) for yy in (191, 391)) + ''.join(rect(350, yy, 50, 18, '#6b6b78', 2) for yy in (0,))
b = b.replace(rect(350, 0, 50, 18, '#6b6b78', 2), '')
b += ''.join(ion(x, y) for x, y in ((60, 130), (210, 120), (300, 140), (450, 125), (520, 150), (680, 130), (740, 110), (60, 460), (230, 470), (470, 460), (700, 470), (560, 445))) + ion(374, 140) + ar(374, 164, 374, 244) + ion(374, 268) + ion(374, 452) + ar(374, 428, 374, 346) + ion(374, 324) + ion(134, 262) + ion(180, 300) + ion(120, 330)
b += ar(430, 298, 560, 298, INK, 7) + big(490, 280, 'signal', 28, RED) + big(250, 250, 'inside', 26) + big(120, 88, 'outside', 26) + big(374, 92, 'open gate', 26) + big(652, 245, 'next gate:', 24) + big(652, 275, 'still closed', 24) + ion(190, 543) + big(220, 552, '= sodium with an electric charge', 27, INK, 'start')
save('expl.14.1', b)

# ---- 16 small brains. Volumes: crow 10 ml, dog 75, human 1300, elephant 4700; radius goes with the cube root
b = big(400, 50, 'Brains, drawn to the same scale', 32) + ln(20, 420, 780, 420, 4)
def br(x, r, c='#f4a9bb'): return el(x, 420 - r * .8, r, r * .8, c) + (path(f'M{x-r*.6:.0f},{420-r*.9:.0f} q{r*.25:.0f},{-r*.3:.0f} {r*.5:.0f},0 t{r*.5:.0f},0 M{x-r*.5:.0f},{420-r*.5:.0f} q{r*.25:.0f},{r*.25:.0f} {r*.5:.0f},0 t{r*.5:.0f},0', 'none', 3) if r > 30 else '')
for x, r, n in ((60, 0, 'honeybee'), (172, 22, 'crow'), (290, 43, 'dog'), (440, 0, ''), (440, 0, '')): b += br(x, r) if r else ''
b += dot(60, 417, 2.5) + ar(60, 350, 60, 405, INK, 4) + big(66, 335, 'a tiny dot', 24) + br(430, 88 * 1.0) + br(655, 135) 
for x, n in ((70, 'honeybee'), (178, 'crow'), (290, 'dog'), (430, 'human'), (655, 'elephant')): b += big(x, 462, n, 26)
save('expl.15', b + big(400, 530, 'crow: like a small walnut. dog: like a lemon.', 27) + big(400, 568, 'you: as heavy as a medium cauliflower', 27))
def star(x, y, r, c): 
    import math
    return ''.join(ln(x, y, round(x + 2.1 * r * math.cos(k * 1.257 + x)), round(y + 2.1 * r * math.sin(k * 1.257 + x)), max(2, r * .28), c) for k in range(5)) + circ(x, y, r, c)
b = big(400, 46, 'The same amount of brain', 32) + panel(40, 110, 340, 340) + panel(420, 110, 340, 340) + big(210, 92, 'monkey', 30) + big(590, 92, 'crow', 30)
b += ''.join(star(96 + (i % 3) * 114 + (i // 3 % 2) * 8, 166 + (i // 3) * 114, 17, '#e58aa4') for i in range(9)) + ''.join(star(448 + (i % 7) * 47, 138 + (i // 7) * 47, 8, '#8d6cc4') for i in range(49))
save('expl.15.0', b + big(210, 495, 'fewer, larger neurons', 27) + big(590, 495, 'many small neurons', 27) + big(400, 560, 'a sketch, not the exact numbers', 25))
ARMS = ('M-40,20 C-120,40 -190,10 -230,60', 'M-44,40 C-130,90 -190,90 -210,160', 'M-28,60 C-70,140 -140,150 -130,220', 'M-10,66 C-20,150 -60,190 -30,236', 'M10,66 C20,150 60,190 40,236', 'M28,60 C70,140 140,150 140,220', 'M44,40 C130,90 190,90 220,150', 'M40,20 C120,40 190,0 240,50')
def octo(x, y, s=1): return g(''.join(tube(d, 24, '#e08a6a') for d in ARMS) + el(0, -50, 78, 92, '#e08a6a') + el(0, 24, 60, 40, '#e08a6a') + circ(-28, 8, 12, '#fff') + dot(-28, 8, 6) + circ(28, 8, 12, '#fff') + dot(28, 8, 6), x, y, s)
def rnd(pts): return ''.join(circ(x, y, 6, '#4f6fc0') for x, y in pts)
b = big(400, 46, 'About 500 million neurons', 32) + octo(400, 270, 1.05) + rnd([(372, 180), (400, 170), (428, 182), (380, 210), (412, 206), (436, 222), (400, 236), (362, 236)])
b += rnd([(290, 300), (210, 300), (170, 324), (280, 352), (215, 380), (186, 420), (330, 410), (290, 436), (266, 480), (386, 424), (370, 466), (414, 424), (436, 470), (470, 410), (516, 440), (545, 484), (526, 352), (590, 380), (622, 412), (512, 298), (600, 300), (640, 318)])
save('expl.16.0', b + big(600, 130, 'about 1 third', 27) + big(600, 162, 'in the head', 27) + ar(520, 150, 472, 186, INK, 4) + big(160, 560, 'about 2 thirds', 27, INK, 'start') + big(370, 560, 'in the eight arms', 27, INK, 'start') + rnd([(40, 120)]) + big(56, 129, '= many neurons', 24, INK, 'start'), '#e3f1f8')
b = path('M400,470 C400,380 190,360 190,250', 'none', 16, '#8a6a42') + path('M400,470 C400,390 560,390 590,330 C600,300 530,270 520,220', 'none', 16, '#8a6a42') + path('M590,330 C610,300 690,280 690,220', 'none', 16, '#8a6a42') + g(octo(0, 0), 190, 150, .5) + bird(510, 210, .85) + head(700, 160, 1.1, style='bun') + path('M340,520 q20,-24 40,0 t40,0 t40,0', 'none', 24, INK) + path('M340,520 q20,-24 40,0 t40,0 t40,0', 'none', 16, '#e0b48a')
save('expl.16.1', b + big(190, 42, 'octopus', 28) + big(500, 84, 'crow', 28) + big(700, 84, 'human', 28) + big(400, 580, 'a small worm-like animal, more than 500 million years ago', 25))
# ---- 18 feelings
b = ln(400, 0, 400, 600, 4) + rect(-10, 450, 408, 160, '#d9b27c', 0) + rect(402, 450, 410, 160, '#d9b27c', 0) + rect(30, 110, 110, 340, '#8a5a34', 4) + rect(50, 130, 100, 320, '#dceffa', 2) + kid(110, 262, .85, GREEN, SK, style='bun') + dog(290, 480, .95, 'happy', left=True) + path('M366,330 q14,10 6,28 M384,322 q16,14 8,36', 'none', 4, RED)
b += rect(450, 90, 140, 130, '#27306a', 6) + ''.join(ln(520, 150, 520 + dx, 150 + dy, 5, c) for dx, dy, c in ((0, -44, YEL), (34, -30, RED), (46, 4, YEL), (30, 34, RED), (-32, -30, RED), (-46, 4, YEL), (-30, 34, RED))) + rect(440, 330, 350, 50, '#7fa8d6', 8) + rect(450, 300, 90, 36, '#fff', 12) + rect(446, 380, 20, 110, '#8a5a34', 3) + rect(764, 380, 20, 110, '#8a5a34', 3) + dog(620, 490, .8, 'scared')
save('expl.17', b + big(200, 52, 'You come home', 30) + big(600, 52, 'Fireworks outside', 30) + big(200, 560, 'tail wagging, whole body too', 25) + big(600, 560, 'ears flat, tail tucked', 25))
def trout(x, y, s=1, rot=0, left=False): return g((flip if left else g)(poly([(-88, 0), (-128, -32), (-124, 32)], '#8fa88a') + el(0, 0, 92, 32, '#a9bfa0') + path('M-20,-30 Q10,-58 36,-28Z', '#8fa88a') + ''.join(dot(k, -10 + (k % 3) * 4, 3.5) for k in range(-60, 40, 17)) + el(0, 4, 74, 6, '#e8a8a0') + circ(62, -8, 7, '#fff') + dot(63, -8, 3.5) + path('M78,10 L90,6', 'none', 3), 0, 0), x, y, s, rot)
GRAV = lambda x0, x1: ''.join(el(x, 500 + (x * 7) % 16, 17, 12, ('#b8a88c', '#9a9aa2', '#cdbb98')[x // 26 % 3]) for x in range(x0, x1, 26))
b = rect(20, 90, 365, 440, '#bfe3f2', 8) + rect(415, 90, 365, 440, '#bfe3f2', 8) + GRAV(40, 380) + GRAV(436, 776) + trout(190, 420, 1, 28) + path('M262,498 q18,-18 34,-2 M258,520 q24,-4 44,8', 'none', 5, RED) + trout(600, 270, 1) + ''.join(circ(x, y, 6, '#8a5a34') for x, y in ((712, 268), (734, 250), (742, 284)))
save('expl.17.0', b + big(200, 46, 'sore lip', 30) + big(598, 46, 'sore lip and medicine', 28) + big(200, 150, 'rubs it on the stones', 26) + big(200, 184, 'and does not eat', 26) + big(598, 150, 'rubs it much less', 26) + big(598, 570, 'the medicine stops pain', 25))
b = panel(20, 20, 370, 560, '#e6f3da') + panel(410, 20, 370, 560, '#fbe9d2') + big(205, 66, 'Most scientists agree', 28) + big(595, 66, 'Still argued about', 28)
for i, t in enumerate(('Many animals', 'learn', 'remember', 'play', 'solve problems')): b += big(205 if i == 0 else 130, 140 + i * 88, t, 29, INK, 'middle' if i == 0 else 'start') + (path(f'M70,{130+i*88} l12,14 l26,-32', 'none', 9, GREEN) if i else '')
for i, t in enumerate((('Do fish feel pain?',), ('Do insects feel', 'anything?'), ('What is it like', 'to be a crow?'))): b += ''.join(big(595, 160 + i * 140 + j * 36, s, 28) for j, s in enumerate(t))
save('expl.17.1', b + q(595, 560, 60))

# ---- word cards
def gate(x, y): return rect(x, y - 230, 20, 230, '#6b6b78', 3) + rect(x + 190, y - 230, 20, 230, '#6b6b78', 3) + path(f'M{x+20},{y-10} L{x+20},{y-200} L{x+110},{y-170} L{x+110},{y+20}Z', BLUE) + circ(x + 96, y - 80, 8, YEL)
save('term.1', rect(-10, 440, 820, 170, GRASS, 0) + gate(540, 450) + dog(270, 470, 1.3, 'happy') + path('M60,360 l60,0 M40,400 l70,0', 'none', 5, '#8a8698') + path('M660,330 l20,-22 M670,360 l30,-4 M664,384 l24,14', 'none', 5, RED) + big(660, 190, 'click!', 34, RED) + big(290, 540, 'somebody is coming home', 30), '#dceffa')
save('term.5', ln(400, 30, 400, 570, 4) + path('M90,330 C90,470 310,470 310,330Z', STEEL) + el(200, 330, 110, 24, '#eec04a') + tube('M215,330 L300,160', 12, '#8f95a3') + el(206, 340, 24, 15, '#8f95a3') + big(200, 520, 'a spoon', 32) + log(430, 360, 350, 110) + el(700, 364, 24, 10, '#3f2c1c') + bird(530, 360, 1) + tube('M610,262 L634,268 L700,364', 8, '#c9a06a') + big(590, 520, 'a twig', 32))
save('term.12', table(420) + kid(160, 190, 1.25, ORG, SK, ((-40, 190), (150, 170)), legs=False, style='plait') + kid(640, 190, 1.25, BLUE, SK2, ((-60, 180), (50, 180)), legs=False, mood='flat') + rect(-10, 420, 820, 190, WOOD, 0) + ''.join(cup(x, 510) for x in (290, 400, 510)) + cloud(160, 84, .8) + cloud(640, 84, .8) + big(400, 50, 'Which cup?', 30) + big(140, 470, 'looks for it', 25) + big(665, 470, 'does not know', 25) + big(665, 500, 'either', 25))
def own(back): return tube('M32,62 L72,34 L28,-2', 15, ORG) + circ(20, -9, 9, SK) if not back else tube('M32,62 L70,30 L36,-14', 15, ORG)
save('term.15', rect(300, 24, 420, 540, '#2f8f83', 20) + rect(322, 46, 376, 496, '#d3ecf7', 10) + path('M350,150 L420,70 M350,210 L470,76', 'none', 6, '#ffffff') + g(kid(0, 0, 1, ORG, SK, ((-50, 130),), legs=False) + circ(3, -11, 8, YEL) + own(False), 540, 220, 1.9)
    + g(own(True) + kid(0, 0, 1, ORG, SK, ((-52, 130),), legs=False, back=True), 190, 330, 2) + big(155, 70, 'The child touches', 26) + big(155, 104, 'their own forehead.', 26))

# ---- covers of two activities
save('flow.c2', table(430) + ''.join(el(150 + i * 100, 440, 50, 30, '#a59c88') + circ(150 + i * 100, 410, 36, '#fff') + path(f'M{135+i*100},400 l18,10 l-6,16 M{160+i*100},392 l10,16', 'none', 3, '#9a9aa2') for i in range(6) if i != 2) + el(350, 440, 50, 30, '#a59c88') + el(350, 430, 38, 16, '#6e6654') + ''.join(circ(x, 426, 9, '#a8713f') for x in (335, 352, 368)) + circ(350, 260, 36, '#fff') + path('M335,250 l18,10 l-6,16', 'none', 3, '#9a9aa2') + ar(350, 360, 350, 310) + bird(560, 376, .01) + big(400, 90, 'What is under the paper?', 32) + big(400, 540, 'a puzzle with food inside', 30))
def brain(x, y, s, folds=True):  # from the side, the front at the left
    b = tube('M62,52 Q84,84 92,118', 26, '#e9b5a8') + el(86, 48, 46, 32, '#dd9c90') + ''.join(path(f'M{52 + k * 16},{24 + k * 3} q8,18 -2,34', 'none', 3) for k in range(5))
    b += path('M-118,16 C-132,-44 -74,-92 -8,-92 C66,-94 118,-52 112,-2 C106,40 50,52 2,50 C-50,60 -108,56 -118,16Z', '#f0bfb2')
    if folds: b += ''.join(path(d, 'none', 5, '#b9766a') for d in ('M-96,-20 q22,-24 40,0 t40,-4 t38,2 t40,-6 t30,10', 'M-104,16 q24,-18 42,2 t44,0 t40,2 t42,-8', 'M-66,-62 q18,18 36,0 t38,0 t38,8', 'M-60,40 q20,-14 38,2 t44,-4', 'M-34,-88 q-4,18 8,26', 'M34,-88 q-8,16 6,30'))
    return g(b, x, y, s)
def birdbrain(x, y, s): return g(tube('M60,30 Q78,52 92,58', 20, '#e9b5a8') + el(66, 2, 30, 34, '#dd9c90') + ''.join(path(f'M{48 + k * 12},-22 q6,24 0,46', 'none', 3) for k in range(4)) + el(30, 34, 30, 20, '#e9b5a8') + path('M-96,22 C-104,2 -66,-54 -6,-54 C40,-54 62,-26 56,4 C50,34 -6,42 -46,36 C-70,40 -92,36 -96,22Z', '#f0bfb2'), x, y, s)
save('card.g1.11', brain(290, 270, 1.9) + birdbrain(655, 395, .62) + big(290, 540, "a cow's brain", 36) + big(650, 540, "a crow's brain", 36) + big(400, 48, 'Is the bigger one cleverer?', 32))
save('flow.e2', table(400) + kid(400, 180, 1.5, BLUE, SK2, ((-60, 150), (60, 150)), legs=False) + rect(-10, 400, 820, 210, WOOD, 0) + ''.join(cup(x, 520, 1.15) for x in (230, 400, 570)) + big(400, 60, 'Watch the face', 34) + ''.join(q(x, 498, 56, INK) for x in (230, 400, 570)) + big(400, 575, 'Where is the coin?', 30))

# ---- steps
import math
def shelf(x, y): return rect(x, y, 150, 14, '#a8713f', 2) + ''.join(rect(x + 14 + k * 26, y - 56, 20, 56, c, 2) for k, c in enumerate((RED, BLUE, GREEN, YEL)))
save('setup.a2.2', rect(-10, 430, 820, 180, '#e4cfa6', 0) + rect(40, 330, 260, 110, BLUE, 16) + rect(60, 270, 220, 80, '#6fb0e0', 16) + rect(40, 420, 260, 40, '#2f7fb5', 8) + path('M350,440 L420,440 L410,370 L360,370Z', '#c4693a') + ''.join(el(385 + dx, 330 + dy, 32, 13, GREEN, r) for dx, dy, r in ((-26, 10, 40), (26, 10, -40), (0, -14, 90))) + rect(470, 190, 120, 250, '#a8713f', 4) + circ(572, 320, 7, YEL) + shelf(620, 270) + q(170, 250, 64) + q(385, 262, 64) + q(530, 170, 64) + q(695, 190, 64) + big(400, 60, 'What was near each one?', 32) + big(170, 500, 'sofa', 27) + big(385, 500, 'plant', 27) + big(530, 500, 'door', 27) + big(695, 330, 'shelf', 27))
save('setup.a3.1', rect(-10, 440, 820, 170, '#e4cfa6', 0) + kid(130, 250, 1.1, BLUE, SK2, ((46, 92), (60, 96))) + big(210, 300, 'clap!', 32, RED) + path('M196,318 l16,-4 M196,338 l18,6', 'none', 5, RED) + kid(400, 250, 1.1, ORG, SK, ((-50, 130), (70, 110)), style='plait') + ar(460, 330, 570, 330) + el(650, 510, 24, 14, GREY) + tube('M670,508 L750,496', 8, GREY) + big(680, 560, 'the spoon', 27) + big(130, 560, 'trainer', 27) + big(400, 560, 'learner', 27) + big(400, 60, 'A bit closer to it: one clap', 32))
MOODS = (('relaxed', 'relaxed'), ('playful', 'bow'), ('scared', 'scared'), ('angry', 'angry'))
save('setup.a4.1', big(400, 46, 'Which sheet does each dog belong to?', 32) + rect(305, 72, 190, 150, WHITE, 6) + dog(392, 212, .62, 'bow', '#6b4a3a') + q(530, 165, 70) + ''.join(ar(400 + (x - 400) * .3, 236, 400 + (x - 400) * .86, 300) for x in (110, 303, 497, 690))
    + ''.join(rect(x - 78, 322, 172, 200, WHITE, 6) + rect(x - 86, 314, 172, 200, WHITE, 6) + dog(x + (6 if m == 'angry' else 2), 470, .54, m) + big(x, 562, n, 29) for x, (n, m) in zip((110, 303, 497, 690), MOODS)), '#e2c99a')
def caul(x, y, s=1): return g(''.join(el(a, b, 46, 16, '#7fae5a', r) for a, b, r in ((-80, 50, -40), (80, 50, 40), (-50, 74, -14), (50, 74, 14))) + ''.join(circ(a, b, 34, '#fdfaf0') for a, b in ((-62, 20), (62, 20), (-34, 44), (34, 44), (0, 50), (-46, -18), (46, -18), (0, -40), (-22, 4), (24, 6), (0, -14))), x, y, s)
def face(k, x, y):
    b = circ(x, y, 56, '#fffdf5')
    return b + {'bee': bee(x, y + 6, .8), 'crow': bird(x - 2, y + 34, .48), 'dog': g(circ(0, 0, 31, '#b5804a') + el(30, 10, 22, 14, '#e0b98a') + dot(48, 4, 7) + dot(8, -7, 5) + el(-20, 2, 12, 24, '#7c5430', 14), x - 10, y, .9), 'kid': head(x, y + 4, .95, style='bun')}[k]
def lineup(ttl, order): return big(400, 46, ttl, 32) + ''.join(face(k, 130 + i * 180, 130) for i, k in enumerate(order)) + q(400, 266, 64)
plate = el(400, 440, 385, 84, STEEL) + el(400, 434, 355, 68, '#e6eaf0')
plate += el(85, 440, 5, 3.5, '#d9b27c') + el(205, 430, 20, 17, '#a8713f') + path('M188,430 q17,8 34,0', 'none', 3) + el(345, 424, 42, 30, '#f7d23e', -6) + el(388, 420, 8, 6, '#f7d23e') + caul(585, 400, 1.05)
for x, t in ((95, 'sesame seed'), (225, 'walnut'), (350, 'lemon'), (585, 'cauliflower')): plate += big(x, 560, t, 25)
save('setup.a5.0', lineup('Which brain is which?', ('dog', 'kid', 'bee', 'crow')) + plate)
save('flow.a5', lineup('Does a bigger brain mean a cleverer one?', ('crow', 'kid', 'dog', 'bee')) + plate)
b = big(400, 46, "Look inside a crow's small brain", 32) + el(130, 440, 62, 54, '#a8713f') + path('M70,440 q60,26 120,0 M130,388 q-16,50 0,104', 'none', 4) + big(130, 540, 'walnut', 28) + ar(190, 400, 280, 350) + circ(520, 320, 226, '#fffdf5')
b += ''.join(star(520 + dx, 320 + dy, 9, '#8d6cc4') for dx in range(-190, 200, 48) for dy in range(-190, 200, 48) if dx * dx + dy * dy < 195 ** 2)
save('setup.a5.1', b + big(520, 582, 'tiny neurons, close together', 28))
def mirror(x, y, w=230, h=330): return rect(x - w / 2, y - h / 2, w, h, '#2f8f83', 16) + rect(x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, '#d3ecf7', 8)
stick = lambda x, y, r=9: circ(x, y, r, YEL)
save('setup.a6.0', ln(400, 20, 400, 580, 4) + kid(120, 320, 1.05, ORG, SK, style='plait', eyes='shut') + kid(290, 190, 1.45, GREEN, SK2, ((-98, 72), (52, 140)), style='bun') + stick(130, 288) + big(200, 50, '1. Eyes shut, sticker on', 27) + big(600, 50, '2. Look in the mirror', 27) + mirror(690, 330, 170, 320) + kid(520, 290, 1.1, ORG, SK, back=True) + head(690, 300, 1.05, SK, style='plait') + stick(690, 264) + rect(655, 346, 70, 128, ORG, 18))
def eleph(x, y, s=1): return g(f'<path class="o" d="M-60,40 C-80,-60 60,-80 70,20 C72,50 60,60 50,70 C40,110 60,150 30,180 L8,176 C26,140 6,110 4,74Z" fill="#a3a6b0"/>' + el(-46, 6, 40, 52, '#b9bcc6') + dot(34, 0, 6) + poly([(44, 62), (88, 84), (50, 78)], '#fff'), x, y, s)
def chimp(x, y, s=1): return g(circ(-46, 0, 16, '#c9966a') + circ(46, 0, 16, '#c9966a') + circ(0, 0, 48, '#3a3030') + el(0, 10, 34, 32, '#c9966a') + dot(-12, 0, 5) + dot(12, 0, 5) + path('M-14,26 Q0,34 14,26', 'none', 4), x, y, s)
def pane(x, y, w=150, h=190): return rect(x - w / 2, y - h / 2, w, h, '#d3ecf7', 10)
b = big(400, 46, 'The same test, a mark on the head', 31)
for x, y, n in ((210, 190, 'chimpanzee'), (590, 190, 'elephant'), (210, 450, 'magpie'), (590, 450, 'dog')): b += panel(x - 180, y - 120, 360, 246, '#fffdf5') + big(x, y + 112, n, 27)
b += chimp(150, 190) + stick(150, 156) + eleph(545, 150, .6) + stick(555, 122) + bird(160, 510, .8, BLACK, belly='#fff') + stick(196, 418, 7) + dog(545, 530, .85, 'sit') + stick(580, 398)
b += pane(315, 180, 110, 170) + chimp(315, 190, .7) + stick(315, 166, 7) + pane(695, 180, 110, 170) + flip(eleph(0, 0), 700, 170, .5) + stick(692, 148, 7) + pane(315, 440, 110, 170) + bird(322, 480, .5, BLACK, left=True, belly='#fff') + stick(300, 423, 6) + pane(695, 440, 110, 170) + dog(708, 510, .58, 'sit', left=True) + stick(684, 420, 7)
save('setup.a6.1', b)
save('setup.a6.2', mirror(560, 300, 300, 440) + kid(200, 210, 1.5, ORG, SK, ((-60, 130), (80, 0)), style='plait') + kid(560, 210, 1.35, ORG, SK, ((-80, 0), (60, 130)), legs=False, style='plait') + q(372, 130, 70) + big(400, 52, 'How do you know that it is you?', 32) + big(560, 570, 'mirror', 27))
def bottle(x, y, h=330, w=150): return rect(x - w / 2, y - h, w, h, '#e4f2f9', 12) + el(x, y - h, w / 2, 11, '#f4fafd') + path(f'M{x-34},{y-8} L{x-42},{y-58} L{x+42},{y-58} L{x+34},{y-8}Z', '#fff') + path(f'M{x-32},{y-58} L{x-32},{y-122} L{x+32},{y-122} L{x+32},{y-58}', 'none', 7, '#a8713f') + circ(x, y - 64, 15, RED)
save('setup.c1.1', table(520) + bottle(400, 530) + tube('M440,40 L440,290', 8, '#d9509a') + tube('M640,10 L470,80', 30, ORG) + circ(446, 92, 24, SK) + q(200, 300, 110) + big(620, 320, 'straight', 27) + big(620, 352, 'pipe cleaner', 27) + ar(540, 314, 462, 250, INK, 4) + big(180, 460, 'bucket with', 27) + big(180, 492, 'a sweet', 27) + ar(250, 466, 345, 482, INK, 4))
save('setup.c1.2', big(400, 56, 'My tool', 36) + panel(90, 90, 620, 330) + f'<rect x="130" y="130" width="540" height="250" fill="none" stroke="#8a8698" stroke-width="4" stroke-dasharray="12 10"/>' + big(400, 265, 'draw the shape that worked', 28, '#6b6b78') + big(110, 500, 'Number of tries:', 32, INK, 'start') + ln(390, 506, 640, 506, 4) + pencil(690, 440, -50, 1.2))
b = table(430) + big(400, 50, 'How many of each will it take?', 32)
b += stones([(90, 420), (140, 420), (190, 420), (115, 384), (165, 384)], 27) + stones([(330 + k * 24, 428) for k in range(7)] + [(342 + k * 24, 410) for k in range(6)] + [(354 + k * 24, 392) for k in range(5)], 12) + ''.join(foam(590 + k * 26, 426, 12) for k in range(7)) + ''.join(foam(603 + k * 26, 404, 12) for k in range(6)) + ''.join(foam(616 + k * 26, 382, 12) for k in range(5))
for x, t in ((140, 'big stones'), (400, 'small stones'), (670, 'thermocol')): b += big(x, 480, t, 28) + q(x, 320, 90) + panel(x - 80, 500, 160, 66) + big(x, 542, 'my guess', 25, '#6b6b78')
save('setup.e1.1', b)
LV, UP = .6, .76
def tape(x, y, w): return rect(x - w / 2 - 4, y - 6, w + 8, 12, ORG, 4)
save('setup.e1.2', table(520) + glass(360, 520, 210, 380, LV) + tape(360, 520 - 380 * LV, 204) + tape(360, 520 - 380 * .78, 208) + g(rect(-34, -12, 68, 24, '#f08aa0', 10), 320, 520 - 380 * LV - 16) + el(400, 84, 34, 26, STONE, 12) + tube('M640,0 L470,60', 34, BLUE) + circ(446, 76, 26, SK) + ar(400, 124, 400, 200) + big(600, 230, 'stop here', 28) + big(600, 298, 'start here', 28) + big(130, 90, 'one at a time', 28) + big(130, 124, '1, 2, 3 ...', 30, RED))
save('flow.e1', table(470) + glass(200, 500, 210, 380, .45) + tape(200, 500 - 171, 200) + worm(200, 500 - 171 - 14, 1.3) + tape(200, 500 - 171 - 78, 204) + stones([(372, 470), (428, 472), (400, 432)], 30) + stones([(527 + k * 25, 480) for k in range(4)] + [(540 + k * 25, 460) for k in range(3)] + [(552 + k * 25, 440) for k in range(2)], 13) + ''.join(foam(x, y, 13) for x, y in ((690, 480), (718, 480), (746, 480), (704, 456), (732, 456), (718, 433)))
    + big(400, 545, 'big stones', 25) + big(565, 545, 'small stones', 25) + big(722, 545, 'thermocol', 25) + big(540, 130, 'What brings', 34) + big(540, 172, 'the worm up fastest?', 34) + q(560, 330, 110))
axes('setup.e1.3', 'Number of pieces', ('big stones', 'small stones', 'thermocol'), 40)
save('setup.e1.4', table(500) + glass(330, 500, 130, 380, .4, '', worm(330, 500 - 152 - 8, 1)) + rect(450, 300, 130, 200, '#c9a06a', 4) + bird(520, 300, 1, left=True) + stones([(640, 486), (690, 486), (740, 484), (665, 460)], 22) + stones([(610, 492), (600, 476)], 11) + big(560, 130, 'a rook', 30) + big(140, 360, 'worm,', 28) + big(140, 392, 'too low', 28) + ar(195, 355, 290, 345, INK, 4) + big(400, 560, 'What did the rooks do?', 30))
three('setup.e1.5'); three('setup.e2.4'); three('setup.g2.3'); three('setup.a5.2', 'What do you think now?')
axes('setup.e2.3', 'Right guesses out of 10', ('helper knows', "helper|doesn't know"), 10)
axes('setup.e3.3', 'Right bowl, out of 10', ('pointing', 'no pointing'), 10)
save('setup.e3.2', table(330, '#e9cf9a') + kid(400, 180, 1.15, ORG, SK, ((-22, 150), (22, 150)), legs=False, style='plait') + el(400, 372, 70, 26, '#4c5b9c') + circ(384, 352, 11, SK) + circ(416, 352, 11, SK) + bowl(150, 440, 1.2) + bowl(650, 440, 1.2) + dog(420, 580, .85, 'sit') + big(400, 50, 'No pointing', 34) + big(400, 92, 'hands in your lap, look at the dog', 27))
save('setup.p1.3', ln(400, 90, 400, 580, 4) + big(400, 50, 'Your face, or only your cap?', 32) + kid(140, 210, 1.25, ORG, SK, style='cap') + kid(540, 210, 1.25, ORG, SK, style='cap2') + bird(310, 490, .6, left=True) + bird(710, 490, .6, left=True) + big(200, 560, 'the same cap', 28) + big(600, 560, 'a new cap', 28) + q(300, 340, 80) + q(700, 340, 80), '#dceffa')
save('setup.g1.3', table(0) + rect(60, 130, 300, 360, '#fff', 16) + big(210, 200, 'TEST IT', 38, RED) + ''.join(ln(100, y, 320, y, 4, '#8a8698') for y in (260, 300, 340)) + ''.join(cup(x, 420, 1.1) for x in (460, 580, 700)) + coin(580, 490, 24) + big(400, 70, 'Stop and do the test together', 32) + big(580, 560, 'three cups and a coin', 27))
b = big(400, 50, 'Count your tokens, explain one card', 31) + el(170, 420, 120, 50, STEEL) + el(170, 404, 100, 34, '#eef1f5') + ''.join(circ(x, y, 17, '#fff') for x, y in ((110, 400), (145, 410), (180, 404), (215, 400), (160, 384), (198, 380))) + big(170, 520, 'tokens', 28) + rect(330, 90, 430, 460, '#dff0d2', 16) + big(545, 140, 'TRUE', 34, '#3f7d2a')
for i, t in enumerate(('What does the card say?', 'How do we know?', 'Why does that show it?')): b += big(355, 200 + i * 118, t, 28, INK, 'start') + ln(355, 250 + i * 118, 735, 250 + i * 118, 3, '#8a8698')
save('setup.g1.4', b)
b = ''
for i, t in enumerate(('Round 1', 'Round 2', 'Round 3')):
    x = 138 + i * 262; b += panel(x - 124, 70, 248, 500, ('#fbe3c8', '#d9ecf8', '#dff0d2')[i]) + big(x, 50, t, 30) + big(x, 540, ('face and body', 'only the face', 'only the body')[i], 27)
b += kid(138, 220, 1.15, GREEN, SK, ((-62, -20), (62, -20)), mood='scared') + kid(400, 220, 1.15, GREEN, SK, behind=True, mood='scared') + kid(662, 220, 1.15, GREEN, SK, ((-62, -20), (62, -20)), back=True)
save('setup.g2.1', b)
save('setup.g2.2', table(430, '#e9cf9a') + panel(70, 60, 240, 270) + panel(490, 60, 240, 270) + head(190, 200, 2, SK, style='bun') + head(610, 200, 2, SK2, mood='angry') + dog(380, 560, 1.35, 'sit') + q(690, 520, 90) + big(190, 372, 'photo 1', 27) + big(610, 372, 'photo 2', 27))

# ---- the story
YARD = rect(-10, 430, 820, 180, '#b9b4a8', 0) + ''.join(el(x, 460 + (x // 50 % 3) * 48, 40, 15, '#cdc8bb') for x in range(10, 810, 62)) + rect(-10, -10, 820, 442, '#d6d2c8', 0) + ''.join(rect(x, 90, 62, 100, '#8fa3b5', 3) for x in (40, 180, 320))
STABLE = rect(-10, -10, 820, 620, '#c9a67c', 0) + ''.join(ln(x, 0, x, 440, 4, '#a98558') for x in range(70, 800, 110)) + rect(-10, 440, 820, 170, '#e8cf86', 0) + ''.join(ln(x, 470 + x % 90, x + 30, 460 + x % 90, 3, '#b8964a') for x in range(0, 800, 38))
LOTTE = dict(shirt='#7a9cc6', skin=PALE, hair='#d9a95a', style='plait', pants='#7a9cc6')
def lotte(x, y, s, arms, **k): return kid(x, y, s, arms=arms, **{**LOTTE, **k}) + g(f'<path class="o" d="M-34,110 L34,110 L52,186 L-52,186Z" fill="#7a9cc6"/>', x, y, s)
def osk(x, y, s, arms, legs=True): return kid(x, y, s, '#4a4f66', PALE, arms, legs=legs, pants='#3a3646', hair='#6b4a2f', mood='flat') + g(circ(-13, 2, 11, 'none') + circ(13, 2, 11, 'none') + ln(-2, 2, 2, 2, 3) + poly([(-12, 44), (12, 44), (0, 74)], '#fff') + path('M0,50 L0,84', 'none', 7, '#8a3a3a'), x, y, s)
def crowd(x, y, c, h): return head(x, y, .8, PALE, c, 'flat') + rect(x - 40, y - 24, 80, 9, h, 4) + rect(x - 24, y - 52, 48, 30, h, 6) + rect(x - 32, y + 30, 64, 120, c, 16)
save('story.2', STABLE + horse(470, 190, 1.05) + lotte(300, 240, 1.25, ((-54, 130), (60, 76)), mood='sad') + path('M176,420 L240,420 L230,500 L186,500Z', GREY) + el(208, 420, 32, 9, '#e8cf9a'))
save('story.3', YARD + ''.join(crowd(x, 270, c, h) for x, c, h in ((340, '#7a5a4a', '#3a3646'), (430, '#5a6a5a', '#6b4a2f'))) + rect(-10, 430, 820, 1, '#b9b4a8', 0) + horse(560, 190, 1.05) + osk(160, 200, 1.5, ((-54, 130), (118, 50))) + poly([(318, 214), (404, 236), (404, 342), (318, 322)], '#fffdf5') + dot(0, 0, 0))
save('story.4', YARD + horse(520, 170, 1.15, blink=True) + osk(210, 210, 1.5, ((20, 120), (52, 104))) + poly([(214, 356), (318, 340), (326, 408), (222, 424)], '#fffdf5') + pencil(300, 352, 120, .6))
save('story.5', STABLE + rect(0, 0, 800, 600, '#f2a53c', 0).replace('class="o"', 'opacity=".22"') + lotte(260, 200, 1.5, ((60, 104), (78, 108))) + el(372, 352, 30, 12, '#e8cf9a') + horse(500, 190, 1.1))
# ---- worksheet
save('ws.ws-challenge.11', f'<path d="M60,540 C80,420 90,300 170,210 C250,110 420,90 500,180 C530,210 540,230 560,236 L760,290 C700,330 620,340 540,330 C480,370 470,450 500,560" fill="#fff" stroke="{INK}" stroke-width="7"/>' + circ(450, 222, 15, '#fff') + dot(454, 222, 7) + path('M552,284 L740,290', 'none', 4) + big(655, 480, "Draw the crow's brain", 24) + big(655, 514, 'and the signals in it', 24))

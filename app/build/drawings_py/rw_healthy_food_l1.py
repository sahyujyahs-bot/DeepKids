"""Pictures of sci.food.healthy-food.L1: python3 rw_healthy_food_l1.py <out folder>"""
import os, sys, random
sys.argv, OUT = sys.argv[:1], sys.argv[1]
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, thin, sun, drop, tube
from l5_two_strands import big

CREAM, BLUE, SKIN, HAIR, STEEL = '#fff6e0', '#5bb4e8', '#b97a4f', '#2b2440', '#cfd5de'
WOOD, GREEN, RED = '#e0b878', '#5fa845', '#d8352a'
out = {}
def put(key, body, bg=CREAM): out[key] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def arr(x1, y1, x2, y2, col=RED, w=7):
    import math
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d, t: (x2 + d * math.cos(a + t), y2 + d * math.sin(a + t))
    p = [q(0, 0), q(26, 2.65), q(26, -2.65)]
    return thin(x1, y1, x2 - 15 * math.cos(a), y2 - 15 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def table(y=470): return f'<rect x="-10" y="{y}" width="820" height="200" fill="{WOOD}" stroke="{INK}" stroke-width="4"/>'

# --- foods, each about 100 wide round 0,0
def cucumber(s=1): return el(0, 0, 48, 44, '#4c8f3a') + el(0, 0, 39, 35, '#d6efb4') + ''.join(el(x, y, 4, 8, '#f6fbe6', r).replace('class="o"', f'stroke="{GREEN}" stroke-width="2"') for x, y, r in [(0, -17, 0), (16, -6, 60), (11, 14, 140), (-11, 14, 40), (-16, -6, 120)])
def melon(): return path('M-52,-28 A54,54 0 0 0 52,-28 Z', '#3d8b3d') + path('M-42,-28 A43,43 0 0 0 42,-28 Z', '#ee5a5a') + ''.join(dot(x, y, 3.5) for x, y in [(-20, -14), (0, -14), (20, -14), (-10, -2), (10, -2)])
def banana(): return path('M-50,-20 Q-20,40 46,2 L52,-12 L44,-14 Q0,14 -38,-28 Z', '#f8d34b') + path('M44,-14 L52,-12 L56,-24 L49,-25 Z', '#7a5a2a')
def heap(f, n=42, r=(5, 3), seed=1, w=50, h=40):
    R = random.Random(seed); b = path(f'M{-w},{h/2} Q{-w*.5},{-h} 0,{-h} Q{w*.5},{-h} {w},{h/2} Z', f)
    for _ in range(n):
        x = R.uniform(-w * .8, w * .8); top = -h + (abs(x) / w) ** 2 * h * 1.25 + 8
        if top < h / 2 - 4: b += f'<ellipse cx="{x:.0f}" cy="{R.uniform(top, h/2-5):.0f}" rx="{r[0]}" ry="{r[1]}" transform="rotate({R.randint(0,180)} {x:.0f} 0)" fill="{f}" stroke="{INK}" stroke-width="1.6"/>'.replace(f' {x:.0f} 0)', ')').replace('transform="rotate(', 'data-r="(')
    return b
rice = lambda: heap('#fffdf7', 50, (6, 2.6), 3)
chana = lambda: heap('#c98b4a', 26, (7, 6), 5)
murmura = lambda: heap('#fff8e6', 24, (9, 5), 8)
def biscuit(): return circ(0, 0, 42, '#d9a25c') + ''.join(dot(x, y, 4, '#9a6a30') for x, y in [(0, 0), (-18, -14), (18, -14), (-18, 14), (18, 14), (0, -26), (0, 26)])
def orange(): return circ(0, 0, 42, '#f79433') + dot(0, -34, 5, '#5a7d2a') + ''.join(dot(x, y, 2.5, '#c96a14') for x, y in [(-18, 5), (10, 14), (20, -10), (-8, -14), (-4, 24)])
def papad(): return circ(0, 0, 46, '#f0d79a') + ''.join(circ(x, y, 5, '#f8e8c0') for x, y in [(-20, -12), (14, -22), (22, 12), (-8, 18), (0, -4)])
def lemon(): return el(0, 0, 46, 34, '#f7dd3f') + circ(0, 0, 26, '#fdf3a8') + ''.join(thin(0, 0, x, y, '#dcb820', 2.5) for x, y in [(24, 0), (-24, 0), (12, 21), (-12, 21), (12, -21), (-12, -21)])
def onion(): return circ(0, 4, 40, '#b565a0') + circ(0, 4, 28, '#f2d9ec') + circ(0, 4, 16, '#e3b9d8') + circ(0, 4, 6, '#f2d9ec')
def tomato(): return circ(0, 0, 40, '#e2402f') + circ(-15, 0, 13, '#f7a08c') + circ(15, 0, 13, '#f7a08c')
def carrot(): return circ(0, 0, 34, '#f28a2b') + circ(0, 0, 14, '#f9b45f')
def whole_carrot(): return path('M-52,-14 Q-60,0 -52,14 L52,2 Z', '#f28a2b') + path('M-54,0 L-84,-20 M-54,0 L-90,0 M-54,0 L-84,20', col='#3d8b3d', w=8)
def idli(): return el(0, 0, 50, 26, '#fffdf7') + path('M-40,-4 Q0,-22 40,-4', w=2)
def egg(): return el(0, 0, 32, 42, '#fbf0dc')
def leaves(): return ''.join(el(x, y, 14, 38, '#4f9a3c', r) for x, y, r in [(-26, 4, -35), (0, -8, 0), (26, 4, 35)]) + thin(0, 24, 0, 46, '#3d7a30', 7)
def potato(): return el(0, 0, 44, 32, '#c69a62', -8) + ''.join(dot(x, y, 3, '#8a6636') for x, y in [(-18, -6), (8, 10), (20, -8)])
def roti(): return circ(0, 0, 44, '#e6c58e') + ''.join(el(x, y, 7, 5, '#b98a4e').replace('class="o"', '') for x, y in [(-16, -12), (12, -18), (18, 12), (-10, 18)])
def bowl(f=STEEL, fill='#eef1f5', w=70, h=50): return el(0, 0, w, w * .26, fill) + path(f'M{-w},0 Q{-w*.85},{h} {-w*.35},{h} L{w*.35},{h} Q{w*.85},{h} {w},0 Q0,{w*.5} {-w},0 Z', f)
def coconut(): return path('M-44,-20 Q-50,44 0,48 Q50,44 44,-20 Z', GREEN) + el(0, -22, 42, 14, '#fbf7e8') + el(0, -22, 24, 7, '#cfe9f7') + thin(4, -24, 24, -64, RED, 6)
SIX = [('cucumber', cucumber), ('watermelon', melon), ('banana', banana), ('cooked rice', rice), ('biscuit', biscuit), ('chana', chana)]

# --- things
def tumbler(full=1, w=60, h=110):
    b = path(f'M{-w/2},{-h/2} L{-w*.38},{h/2} L{w*.38},{h/2} L{w/2},{-h/2} Z', STEEL) + thin(-w * .3, -h * .35, -w * .25, h * .35, '#fff', 6)
    return b + el(0, -h / 2, w / 2, 9, BLUE if full else '#8b94a3')
def glass(level=0, w=110, h=140):
    b = ''
    if level: b += path(f'M{-w*.5+level*0+6},{h/2-level} L{-w*.4},{h/2} L{w*.4},{h/2} L{w*.5-6},{h/2-level} Z', BLUE)
    return path(f'M{-w/2},{-h/2} L{-w*.4},{h/2} L{w*.4},{h/2} L{w/2},{-h/2} Z', '#eaf5fb') + b + el(0, -h / 2, w / 2, 11, '#f8fdff')
def bottle(f=BLUE, full=True): return rect(-22, -40, 44, 100, '#eaf5fb', 10) + (rect(-22, -24 if full else 10, 44, 84 if full else 50, f, 10) if full is not None else '') + rect(-11, -62, 22, 24, '#e8593b', 4)
def spoon(f=None): return tube('M30,0 L150,0', 8, STEEL) + el(0, 0, 36, 22, STEEL) + (circ(0, -3, 10, f) if f else '')
def hand(x, y, rot=0, sleeve='#f08c3a', flip=1):
    """A fist at x,y with the arm going up (rot turns it)."""
    b = rect(-19, -120, 38, 90, sleeve, 10) + rect(-14, -44, 28, 26, SKIN, 6) + rect(-25, -26, 50, 44, SKIN, 16)
    b += ''.join(thin(k, -2, k, 15, INK, 3) for k in (-12, 0, 12)) + f'<rect class="o" x="-32" y="-16" width="18" height="30" rx="9" fill="{SKIN}"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({flip} 1)">{b}</g>'
def palm(x, y, s=1): return g(tube('M-170,46 L-70,26', 34, '#3f8fa8') + path('M-84,10 Q-40,-4 10,10 L70,6 Q84,8 72,20 L20,30 Q-20,56 -84,44 Z', SKIN) + thin(16, 20, 62, 14, INK, 2.5), x, y, s)
def face(x, y, r, mood='smile', eyes=True, long=False):
    b = ''
    if long: b += path(f'M{x-r*1.05},{y-r*.2} Q{x-r*1.25},{y+r*1.2} {x-r*.75},{y+r*1.25} L{x+r*.75},{y+r*1.25} Q{x+r*1.25},{y+r*1.2} {x+r*1.05},{y-r*.2} Z', HAIR)
    b += circ(x, y, r, SKIN) + path(f'M{x-r},{y-r*.1} Q{x-r*1.05},{y-r*1.15} {x},{y-r*1.12} Q{x+r*1.05},{y-r*1.15} {x+r},{y-r*.1} Q{x+r*.6},{y-r*.6} {x},{y-r*.55} Q{x-r*.6},{y-r*.6} {x-r},{y-r*.1} Z', HAIR)
    for k in (-1, 1): b += dot(x + k * r * .36, y + r * .08, r * .1) if eyes else path(f'M{x+k*r*.36-r*.16},{y+r*.08} q{r*.16},{r*.14} {r*.32},0', w=3.5)
    m = {'smile': f'M{x-r*.3},{y+r*.45} Q{x},{y+r*.72} {x+r*.3},{y+r*.45}', 'flat': f'M{x-r*.25},{y+r*.52} L{x+r*.25},{y+r*.52}', 'sad': f'M{x-r*.28},{y+r*.6} Q{x},{y+r*.36} {x+r*.28},{y+r*.6}'}
    if mood == 'open': b += el(x, y + r * .52, r * .16, r * .13, '#7a2f2a')
    elif mood: b += path(m[mood], w=4)
    return b
def kid(x, y, s=1, top='#3f9d95', arms=((-70, 90), (70, 90)), legs=True, mood='smile', long=False, eyes=True):
    """A child: 0,0 is the neck. arms are the two hand places."""
    b = ''
    if legs: b += rect(-32, 110, 28, 110, '#3b4a6b', 8) + rect(4, 110, 28, 110, '#3b4a6b', 8) + el(-22, 224, 24, 11, '#7a4a2a') + el(22, 224, 24, 11, '#7a4a2a')
    b += rect(-11, -14, 22, 30, SKIN, 4) + rect(-44, 6, 88, 118, top, 20)
    for (hx, hy), k in zip(arms, (-1, 1)):
        ex, ey = (k * 40 + hx) / 2 + k * 14, (28 + hy) / 2 + 12
        b += tube(f'M{k*34},28 Q{ex},{ey} {hx},{hy}', 18, SKIN) + tube(f'M{k*34},26 L{k*34+(ex-k*34)*.45:.0f},{26+(ey-26)*.45:.0f}', 24, top) + circ(hx, hy, 13, SKIN)
    return g(b + face(0, -52, 46, mood, eyes, long), x, y, s)
def card(x, y, w, h, body=''): return rect(x, y, w, h, '#fff', 12) + body
def hanky(x, y): return g(path('M0,-20 Q-70,10 -62,62 Q-40,104 0,104 Q40,104 62,62 Q70,10 0,-20 Z', '#fff') + path('M0,-16 Q-24,30 -20,90 M0,-16 Q24,30 20,90', w=2.5) + path('M-16,-22 L-20,-64 L0,-52 L20,-64 L16,-22 Z', '#fff'), x, y)
def qm(x, y, s=90): return big(x, y, '?', s, RED)
def plant(x, y, droop=False):
    b = path('M-58,0 L58,0 L44,86 L-44,86 Z', '#c8703f') + el(0, 0, 58, 13, '#7a5234')
    if droop: b += path('M0,0 Q4,-80 -10,-130', col='#5a8a3a', w=8) + el(-44, -92, 15, 42, '#9db35a', 20) + el(30, -88, 15, 42, '#9db35a', -18) + el(-46, -24, 13, 36, '#9db35a', 12) + el(38, -20, 13, 36, '#9db35a', -12)
    else: b += path('M0,0 Q2,-90 0,-170', col='#3d8b3d', w=8) + el(-38, -140, 15, 42, GREEN, -55) + el(38, -140, 15, 42, GREEN, 55) + el(-42, -66, 15, 42, GREEN, -60) + el(42, -66, 15, 42, GREEN, 60)
    return g(b, x, y)

# ---------------- intro
put('hook', thin(400, 40, 400, 560, INK, 4) + kid(190, 250, 1.05, arms=((-70, 90), (46, -14)), mood=None) + g(tumbler(1, 44, 62), 238, 222, 1, -50) + sun(70, 80, 34) + big(230, 60, 'now', 34)
    + kid(590, 250, 1.05, arms=((-70, 90), (80, 50)), mood='sad') + g(tumbler(0, 50, 80), 682, 282) + big(590, 60, 'two hours later', 34) + qm(700, 170, 100))
put('intro', kid(400, 260, 1.25, arms=((-110, 40), (110, 40)), mood='flat', long=True) + g(cucumber(), 250, 240, 1.3) + g(biscuit(), 552, 240, 1.3) + qm(250, 150) + qm(552, 150) + big(160, 400, 'cucumber', 32) + big(650, 400, 'biscuit', 32))
six_row = lambda y, s=1.05, lab=True, x0=75, dx=130: ''.join(g(f(), x0 + k * dx, y, s) + (big(x0 + k * dx, y + 72 + 28 * (k % 2), n, 23) if lab else '') for k, (n, f) in enumerate(SIX))
test = lambda y=0: hanky(400, 120 + y) + hand(330, 82 + y, -60) + hand(470, 82 + y, 60, '#3f8fa8') + g(glass(), 400, 320 + y)
put('summary', test(-10) + qm(530, 340, 110) + six_row(470))

# ---------------- cards
def panel(x, t, w=250): return rect(x, 20, w, 560, '#fffdf7', 16) + big(x + w / 2, 66, t, 28)
def knee(x, y, hurt):  # a bent leg from the side: shorts, kneecap, shin, shoe; a graze on the knee, or the small mark that is left
    b = tube('M104,18 L104,150', 46, SKIN) + tube('M84,166 L120,166', 20, '#7a4a2a') + tube('M30,10 L96,10', 56, SKIN) + circ(106, 12, 34, SKIN) + tube('M88,2 L96,44', 42, SKIN).split('/>', 1)[1]
    b += rect(-18, -26, 76, 72, '#3b4a6b', 8) + path('M88,-12 Q76,10 92,32', w=3)
    return g(b + (path('M112,-14 C134,-12 136,16 124,24 C108,28 102,-8 112,-14Z', '#d8433a', 3) + ''.join(thin(a, c, a + 8, c + 9, '#8e1f1c', 3) for a, c in ((112, -4), (118, 6))) if hurt else f'<ellipse cx="119" cy="6" rx="7" ry="11" fill="#dfa98a"/>'), x, y)
put('expl.0', panel(12, 'grow') + panel(275, 'move') + panel(538, 'mend')
    + thin(30, 520, 244, 520, INK, 4) + g(kid(0, 0, .6), 78, 388) + g(kid(0, 0, .72), 184, 361) + big(78, 560, 'age 5', 25) + big(184, 560, 'age 6', 25)
    + g(rect(-11, -14, 22, 30, SKIN, 4) + tube('M-4,112 Q-36,150 -82,160', 24, '#3b4a6b') + tube('M10,112 Q52,140 36,196', 24, '#3b4a6b') + el(-92, 168, 11, 20, '#7a4a2a', -20) + el(48, 204, 23, 11, '#7a4a2a') + rect(-34, 6, 68, 116, '#3f9d95', 20) + tube('M-26,30 Q-66,60 -52,100', 18, SKIN) + tube('M26,30 Q72,50 66,10', 18, SKIN) + circ(-52, 100, 12, SKIN) + circ(66, 8, 12, SKIN) + face(0, -52, 46), 412, 275, .98, 6) + thin(290, 520, 510, 520, INK, 4) + ''.join(thin(288, y, 316, y, '#8a94a8', 5) for y in (230, 280, 330))
    + knee(560, 130, True) + knee(560, 375, False) + big(590, 290, 'day 1', 26) + big(588, 535, 'week 2', 26) + arr(752, 250, 752, 340))
def outline(x, y, s=1, f='#f6dcc2'):
    d = 'M-28,-20 L-30,10 Q-76,14 -84,60 L-112,190 Q-112,212 -94,208 L-62,104 L-58,210 L-66,400 Q-50,416 -22,400 L-6,236 L6,236 L22,400 Q50,416 66,400 L58,210 L62,104 L94,208 Q112,212 112,190 L84,60 Q76,14 30,10 L28,-20 Z'
    return g(path(d, f, 5) + circ(0, -70, 62, f) + path('M-62,-76 Q-62,-140 0,-138 Q62,-140 62,-76 Q30,-112 0,-106 Q-30,-112 -62,-76 Z', HAIR), x, y, s)
put('expl.0.0', outline(400, 180, .98) + dot(378, 106, 6) + dot(422, 106, 6) + el(400, 138, 13, 8, '#7a2f2a')
    + tube('M400,148 L400,238', 9, '#f2b64a') + el(408, 272, 36, 28, '#f2b64a', -15)
    + ''.join(arr(*a, RED, 6) for a in [(370, 262, 312, 350), (446, 262, 488, 350), (388, 302, 368, 530), (424, 302, 434, 530)])
    + thin(415, 138, 540, 110, INK, 3) + big(550, 118, 'mouth', 30, INK, 'start') + thin(446, 275, 560, 250, INK, 3) + big(570, 258, 'tummy', 30, INK, 'start')
    + thin(430, 440, 560, 420, INK, 3) + big(570, 418, 'blood carries', 28, RED, 'start') + big(570, 452, 'tiny pieces', 28, RED, 'start') + big(570, 486, 'of food', 28, RED, 'start') + g(roti(), 130, 130, 1) + arr(190, 132, 340, 138, INK, 5) + big(130, 212, 'food', 30))
put('expl.1.0', panel(12, 'energy to move') + panel(275, 'build and mend') + panel(538, 'stay well')
    + g(rice(), 137, 160, 1.4) + big(137, 220, 'rice', 26) + g(roti(), 137, 305, 1.2) + big(137, 390, 'roti', 26) + g(potato(), 137, 465, 1.3) + big(137, 545, 'potato', 26)
    + g(bowl(fill='#f0b83a'), 400, 130, 1.1) + big(400, 220, 'dal', 26) + g(egg(), 400, 312, 1.1) + big(400, 390, 'egg', 26) + g(bowl(fill='#fff'), 400, 450, 1.1) + big(400, 545, 'curd', 26)
    + g(whole_carrot(), 680, 145, 1.1) + big(663, 220, 'carrot', 26) + g(orange(), 663, 305, 1.1) + big(663, 390, 'orange', 26) + g(leaves(), 663, 450, 1.1) + big(663, 545, 'green leaves', 26))
put('expl.2', kid(170, 205, 1.25, arms=((-70, 90), (70, 90))) + big(170, 560, '20 kilos', 32) + ''.join(g(bottle(), 360 + c * 100, 125 + r * 140) for r in range(3) for c in range(4)) + big(510, 520, '12 bottles, one litre each', 30) + big(510, 560, 'the water inside this child', 30, '#1f6f9f'))
put('expl.3', outline(390, 180, .98) + dot(368, 106, 6) + dot(412, 106, 6) + el(390, 138, 11, 7, '#7a2f2a')
    + arr(150, 140, 360, 140, '#1f6f9f') + g(tumbler(), 90, 130) + big(92, 225, 'drinks and', 27, '#1f6f9f') + big(92, 257, 'food in', 27, '#1f6f9f')
    + arr(412, 140, 560, 110, '#1f6f9f') + big(575, 118, 'breath', 32, INK, 'start') + arr(470, 250, 575, 250, '#1f6f9f') + drop(468, 225, .5) + drop(484, 290, .5) + drop(462, 190, .5) + big(590, 260, 'sweat', 32, INK, 'start')
    + arr(390, 412, 575, 440, '#1f6f9f') + big(590, 450, 'wee', 32, INK, 'start'))
put('expl.3.0', kid(200, 250, 1.35, arms=((-70, 90), (168, 10)), mood='open') + el(465, 205, 34, 120, STEEL) + el(461, 205, 25, 104, '#e9edf2') + el(458, 200, 17, 42, '#9fb3c4').replace('class="o"', '') + ''.join(dot(x, y, 3, '#fff') for x, y in [(452, 180), (462, 196), (455, 214), (464, 226), (458, 170)])
    + arr(268, 208, 400, 203, '#1f6f9f') + big(345, 165, 'warm breath', 25) + thin(470, 200, 575, 200, INK, 3) + big(585, 190, 'cloudy patch:', 28, INK, 'start') + big(585, 224, 'tiny drops', 28, INK, 'start') + big(585, 258, 'of water', 28, INK, 'start') + big(520, 370, 'cold steel plate', 28))
put('expl.4', table(470) + sun(90, 90, 40) + kid(260, 220, 1.3, arms=((-70, 90), (170, 100)), mood='sad') + ''.join(drop(x, y, .45) for x, y in [(222, 128), (262, 112), (300, 128), (316, 170)]) + f'<rect x="-10" y="470" width="820" height="200" fill="{WOOD}" stroke="{INK}" stroke-width="4"/>' + g(tumbler(1, 84, 140), 600, 396))
def brainface():
    b = path('M300,520 L300,440 Q210,400 210,270 Q215,110 380,105 Q530,105 540,250 L580,325 Q584,342 548,345 L548,372 L528,384 L545,398 Q548,440 500,440 L440,440 L440,520 Z', '#f6dcc2', 5)
    b += path('M250,270 Q230,150 370,145 Q500,145 490,240 Q480,290 420,285 Q400,310 350,300 Q270,320 250,270 Z', '#f4b6c6') + path('M290,210 Q320,180 350,210 T420,200 M300,255 Q340,230 380,255 T460,235', w=3)
    return b
put('expl.4.0', brainface() + dot(480, 262, 0) + circ(425, 262, 17, '#e8593b') + el(503, 288, 9, 6, INK) + thin(442, 258, 590, 160, INK, 3) + big(594, 140, 'this small part', 26, INK, 'start') + big(600, 172, 'notices:', 28, INK, 'start') + big(600, 204, 'not enough', 28, RED, 'start') + big(600, 236, 'water!', 28, RED, 'start') + thin(530, 384, 610, 410, INK, 3) + big(620, 420, 'dry mouth', 28, INK, 'start') + big(120, 200, 'brain', 28) + thin(160, 195, 262, 205, INK, 3))
put('expl.5', ''.join(f'<rect x="{50+c*43}" y="{75+r*43}" width="37" height="37" rx="6" fill="{BLUE if r*10+c < 95 else GREEN}" stroke="{INK}" stroke-width="2.5"/>' for r in range(10) for c in range(10)) + g(cucumber(), 640, 130, 1.5) + big(640, 235, 'cucumber', 32) + rect(520, 300, 37, 37, BLUE, 6) + big(572, 330, '95 parts water', 28, INK, 'start') + rect(520, 380, 37, 37, GREEN, 6) + big(572, 398, '5 parts', 28, INK, 'start') + big(572, 430, 'everything else', 28, INK, 'start') + big(265, 550, '100 parts of a cucumber', 28))
def vine(rain=True, arrows=True):
    b = f'<rect x="-10" y="380" width="820" height="240" fill="#a9794a" stroke="{INK}" stroke-width="4"/>'
    b += ''.join(path(p, col='#f0e2c0', w=7) for p in ['M330,380 Q320,450 250,490', 'M330,380 Q335,460 330,540', 'M330,380 Q345,450 420,490', 'M322,430 Q290,440 262,430', 'M340,440 Q370,445 395,432'])
    b += path('M330,384 Q322,300 360,230 Q420,150 560,170', col='#3d8b3d', w=14) + ''.join(g(path('M0,0 Q-50,-20 -44,-62 Q-16,-56 0,-78 Q16,-56 44,-62 Q50,-20 0,0 Z', GREEN), x, y, 1, r) for x, y, r in [(345, 262, -60), (400, 185, -15), (480, 160, 10), (560, 170, 70)])
    b += path('M500,164 L510,205', col='#3d8b3d', w=8) + el(512, 268, 27, 66, '#4c8f3a')
    if rain: b += ''.join(circ(x, y, r, '#c9d6e2') for x, y, r in [(90, 80, 36), (190, 80, 36)]) + circ(140, 66, 48, '#c9d6e2') + ''.join(drop(x, y, .6) for x, y in [(80, 160), (130, 190), (185, 160), (100, 250), (160, 270), (200, 330)]) 
    if arrows: b += arr(150, 400, 215, 470, '#8fd4ff') + arr(282, 522, 312, 440, '#8fd4ff') + arr(300, 350, 322, 262, '#1f6f9f') + arr(560, 205, 548, 250, '#1f6f9f')
    return b
put('expl.5.0', vine() + big(140, 36, '', 1) + big(262, 85, 'rain', 30, INK, 'start') + big(110, 530, 'soil', 30, '#fff') + big(440, 530, 'roots', 30, '#fff', 'start') + big(385, 335, 'stem', 30, INK, 'start') + thin(345, 322, 380, 325, INK, 3) + big(560, 300, 'cucumber', 30, INK, 'start') + big(560, 60, 'blue arrows:', 27, '#1f6f9f', 'start') + big(560, 92, 'where water goes', 27, '#1f6f9f', 'start'), '#eaf4f7')
pot = lambda: el(0, -70, 88, 22, '#dff0fa') + path('M-88,-70 L-80,50 Q-78,66 -60,66 L60,66 Q78,66 80,50 L88,-70 Q0,-26 -88,-70 Z', STEEL) + rect(-112, -46, 24, 18, '#555', 6) + rect(88, -46, 24, 18, '#555', 6)
put('expl.6', g(heap('#fffdf7', 30, (6, 2.6), 4), 120, 330, 1.25) + big(120, 420, 'dry rice', 30) + big(120, 455, 'hard', 28) + arr(200, 320, 270, 320) + g(pot(), 395, 320, .95) + ''.join(el(x, 254, 7, 3, '#fff') for x in (355, 380, 405, 430)) + path('M370,420 q-12,-26 6,-38 q4,18 18,8 q2,16 18,30 Z', '#f08c3a') + big(395, 470, 'rice and water', 28) + big(395, 505, 'in a hot pot', 28) + arr(500, 320, 565, 320) + g(heap('#fffdf7', 60, (10, 5), 9, 78, 70), 680, 320, 1.1) + big(680, 420, 'cooked rice', 30) + big(680, 455, 'soft and bigger', 28))
put('expl.6.0', el(110, 330, 68, 44, '#f3dcae') + big(110, 420, 'soft dough', 28) + arr(190, 330, 262, 330) + rect(275, 210, 250, 230, '#8b94a3', 14) + rect(300, 250, 200, 140, '#ffb35c', 10) + el(400, 360, 46, 14, '#dca862') + thin(320, 375, 480, 375, INK, 4) + big(400, 485, 'hot oven', 30)
    + ''.join(path(f'M{x},200 q-14,-22 0,-44 t0,-44', col='#1f6f9f', w=6) for x in (350, 400, 450)) + big(400, 80, 'water goes into the air', 30, '#1f6f9f') + arr(538, 330, 610, 330) + g(biscuit(), 690, 330, 1.5) + big(690, 430, 'dry biscuit', 28))
def tooth(x, y, hole=0):
    b = path('M-62,-50 Q-66,-96 -30,-92 Q0,-78 30,-92 Q66,-96 62,-50 Q60,0 44,40 Q40,92 24,92 Q12,90 8,40 Q0,24 -8,40 Q-12,90 -24,92 Q-40,92 -44,40 Q-60,0 -62,-50 Z', '#fffef8')
    if hole: b += el(14, -72, 16, 13, '#4a3326')
    return g(b, x, y, 1.15)
germ = lambda x, y, r=0: f'<g transform="translate({x} {y}) rotate({r})">' + rect(-17, -9, 34, 18, '#9b6fc2', 9) + '</g>'
put('expl.7', panel(12, '1') + panel(275, '2') + panel(538, '3') + tooth(137, 330) + tooth(400, 330) + tooth(663, 330, 1)
    + germ(92, 218, 20) + germ(140, 230, -10) + germ(186, 218, 25) + ''.join(rect(x, y, 20, 20, '#fff', 3) for x, y in [(70, 160), (115, 150), (160, 168), (195, 148)]) + big(137, 120, 'sugar', 27) + big(137, 490, 'bacteria (purple)', 25) + big(137, 524, 'eat the sugar', 25)
    + germ(355, 212, 20) + germ(403, 222, -10) + germ(449, 212, 25) + ''.join(drop(x, y, .55, '#e6e04a') for x, y in [(345, 260), (375, 272), (405, 262), (432, 274), (458, 258)]) + big(400, 120, 'acid', 27) + thin(400, 130, 404, 245, INK, 3) + big(400, 490, 'they make acid', 25) + big(400, 524, 'from the sugar', 25)
    + big(663, 120, 'a hole', 27) + thin(672, 130, 680, 235, INK, 3) + big(663, 490, 'after many months', 25) + big(663, 524, 'of lots of sugar', 25))
def baby(x, y, mood): 
    b = circ(x - 128, y, 22, SKIN) + circ(x + 128, y, 22, SKIN) + circ(x, y, 128, SKIN) + path(f'M{x-22},{y-122} q20,-30 34,-4 q12,-24 22,0', col=HAIR, w=7)
    if mood == 'sweet': b += ''.join(path(f'M{x+k*46-18},{y-10} q18,16 36,0', w=5) for k in (-1, 1)) + path(f'M{x-34},{y+50} Q{x},{y+84} {x+34},{y+50}', w=6)
    else: b += ''.join(path(f'M{x+k*46-20},{y-18} L{x+k*46+20},{y-4} M{x+k*46-20},{y+6} L{x+k*46+20},{y-4}' if k < 0 else f'M{x+k*46+20},{y-18} L{x+k*46-20},{y-4} M{x+k*46+20},{y+6} L{x+k*46-20},{y-4}', w=5) for k in (-1, 1)) + path(f'M{x-38},{y+74} Q{x},{y+30} {x+38},{y+74} Z', '#7a2f2a') + el(x, y + 76, 16, 12, '#e88a8a')
    return b
put('expl.9.0', baby(210, 290, 'sweet') + baby(590, 290, 'bitter') + big(210, 490, 'a drop of', 32) + big(210, 530, 'something sweet', 32) + big(590, 490, 'a drop of', 32) + big(590, 530, 'something bitter', 32))
def palmtree():
    b = path('M376,560 Q392,380 384,190 L420,190 Q416,380 436,560 Z', '#8a6a4a') + ''.join(path(f'M{385},{y} q20,8 40,0', w=2.5) for y in range(230, 550, 34))
    import math
    for a in range(-100, 101, 25):
        x, y = 402 + 125 * math.sin(math.radians(a)), 178 - 105 * math.cos(math.radians(a)) + 15
        b += path(f'M402,180 L{x:.0f},{y:.0f}', col='#3d7a30', w=6) + ''.join(thin(x, y, x + 52 * math.sin(math.radians(a + t)), y - 52 * math.cos(math.radians(a + t)), '#3d8b3d', 7) for t in (-60, -36, -12, 12, 36, 60))
    return b + el(345, 236, 27, 30, '#c8703f') + el(345, 210, 17, 7, '#8a4a28') + path('M400,186 Q364,178 347,200', col='#c9a04a', w=9) + path('M352,206 L400,226', col='#8a6a4a', w=4)
put('expl.10.0', palmtree() + f'<rect x="-10" y="556" width="820" height="60" fill="#cdb27a" stroke="{INK}" stroke-width="4"/>' + thin(318, 236, 215, 300, INK, 3) + big(125, 310, 'clay pot', 30) + big(125, 345, 'for the sap', 30) + big(610, 400, 'palm tree', 30), '#eaf4f7')
def dog():
    return (path('M150,0 Q190,-30 196,-70', col=INK, w=14) + el(50, 10, 120, 54, '#d9a25e') + tube('M130,46 L40,60', 22, '#d9a25e') + tube('M-20,48 L-110,62', 22, '#d9a25e') + el(-72, -46, 54, 48, '#d9a25e') + el(-112, -28, 34, 23, '#e9bd82') + circ(-142, -36, 9, INK)
        + path('M-46,-88 Q-10,-100 -16,-44 Q-34,-40 -46,-66 Z', '#a8743a') + dot(-88, -60, 6) + path('M-132,-14 Q-110,0 -86,-10', w=4) + path('M-122,-9 Q-132,34 -114,36 Q-98,32 -100,-6 Z', '#ee8a98'))
put('expl.11', f'<rect x="-10" y="420" width="820" height="200" fill="#cdb27a" stroke="{INK}" stroke-width="4"/>' + sun(90, 80, 42) + g(dog(), 470, 390, 1.35) + g(bowl(fill=BLUE), 150, 470, 1.2) + big(150, 570, 'water', 28) + big(560, 540, 'panting to cool down', 30) + thin(318, 420, 380, 520, INK, 3).replace('<line', '<line'), '#eaf4f7')
put('expl.11.0', plant(210, 380, True) + plant(590, 380) + big(210, 520, 'the soil is dry', 30) + big(590, 520, 'a few hours', 30) + big(590, 554, 'after watering', 30) + arr(330, 350, 450, 350))

# ---------------- e1
put('flow.e1', test(-10) + qm(530, 340, 110) + six_row(480, .95, False) + big(400, 570, 'Which ones have water inside?', 30))
slip = lambda x, y: rect(x - 32, y, 64, 42, '#fff', 4)
put('setup.e1.0', el(400, 270, 392, 150, STEEL) + el(400, 262, 352, 118, '#e9edf2') + six_row(210, .85, True, 135, 106) + ''.join(slip(135 + k * 106, 448) + big(135 + k * 106, 480, '?', 30, RED) for k in range(6)) + big(400, 550, 'W for wet, D for dry', 32))
def mash(f, seed): return heap(f, 20, (7, 5), seed, 46, 34)
M6 = [('cucumber', '#cfe8a6'), ('watermelon', '#f07a78'), ('banana', '#f7e6a8'), ('cooked rice', '#fffdf7'), ('biscuit', '#d9a25c'), ('chana', '#c98b4a')]
put('setup.e1.1', ''.join(rect(x - 82, y - 62, 164, 124, '#fff', 3) + g(mash(c, k), x, y + 10) + big(x, y + 92, n, 26) for k, (n, c) in enumerate(M6) for x, y in [(145 + (k % 3) * 255, 250 + (k // 3) * 215)]) + big(560, 60, 'press, and count to 10', 32) + g(el(0, 0, 32, 15, STEEL) + tube('M26,-10 L120,-74', 8, STEEL), 145, 232) + hand(262, 160, 60), WOOD)
put('setup.e1.2', table() + test(70) + arr(250, 250, 300, 190) + arr(550, 250, 500, 190) + big(150, 290, 'twist and', 32) + big(150, 328, 'squeeze', 32) + big(650, 290, 'count to 10', 32) + qm(510, 420, 90))
put('setup.e1.3', arr(70, 190, 740, 190, INK, 6) + big(130, 90, 'most water', 32, '#1f6f9f') + big(670, 90, 'no water', 32, '#9a5a20') + ''.join(f'<rect x="{38+k*124}" y="130" width="104" height="120" rx="12" fill="#fffdf7" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>' + big(90 + k * 124, 205, '?', 40, RED) for k in range(6)) + six_row(430, 1))
put('setup.e1.4', kid(400, 210, 1.35, arms=((-86, 90), (34, 0)), long=True) + g(melon(), 444, 214, .55) + table(440) + el(400, 500, 210, 46, STEEL) + ''.join(g(f(), 265 + k * 90, 488, .7) for k, f in enumerate([cucumber, banana, biscuit, chana])))

# ---------------- a1
bag = lambda: path('M-120,-60 Q-170,120 -110,150 L110,150 Q170,120 120,-60 Z', '#7fb0dc') + el(0, -60, 120, 28, '#4d7fae') + ''.join(path(p, w=3) for p in ['M-90,70 q28,-44 58,0', 'M-14,110 q30,-50 62,0', 'M30,40 q28,-40 56,0'])
put('flow.a1', g(bag(), 400, 340, 1.35) + hand(400, 250, 0) + path('M238,262 Q400,320 562,262 L562,300 Q400,345 238,300 Z', '#7fb0dc') + qm(400, 480, 130))
put('setup.a1.0', kid(330, 200, 1.35, arms=((-80, 90), (196, 130)), eyes=False, mood='flat', long=True) + table(510) + g(path('M-120,-60 Q-170,90 -110,120 L110,120 Q170,90 120,-60 Q0,-20 -120,-60 Z', '#7fb0dc') + ''.join(path(p, w=3) for p in ['M-90,60 q28,-44 58,0', 'M-14,90 q30,-50 62,0']), 590, 410, 1.05) + qm(590, 480, 90) + big(600, 100, 'Smooth or bumpy?', 30) + big(600, 140, 'Hard or soft?', 30) + big(110, 130, 'eyes closed', 28))
put('setup.a1.1', ''.join(g(f(), 85 + k * 158, 110, 1.05) + big(85 + k * 158, 190, n, 28) for k, (n, f) in enumerate([('lemon', lemon), ('onion', onion), ('banana', lambda: el(0, 0, 36, 34, '#f8d34b') + el(0, 0, 28, 26, '#fdf3cf') + ''.join(dot(x, y, 2.5, '#8a6a3a') for x, y in [(0, -6), (-6, 5), (6, 5)])), ('tomato', tomato), ('carrot', carrot)])) + g(tomato(), 400, 368, .6) + hand(400, 345, 0) + palm(400, 480, 1.5) + big(620, 340, 'squeeze hard', 32) + big(640, 490, 'How many', 32) + big(640, 530, 'drops?', 32) + big(400, 262, '', 1))

# ---------------- a2
grains = lambda f, n, rx, ry, seed, w, h: ''.join(el(x, y, rx, ry, f, r).replace('class="o"', f'stroke="{INK}" stroke-width="2"') for R in [random.Random(seed)] for x, y, r in [(R.uniform(-w, w), R.uniform(-h, h), R.randint(0, 180)) for _ in range(n)])
def topbowl(r, inside, f='#e9edf2'): return circ(0, 0, r, STEEL) + circ(0, 0, r - 14, f) + inside
put('setup.a2.0', g(topbowl(120, grains('#f2c230', 46, 9, 6, 2, 62, 62)), 210, 250) + g(topbowl(150, grains('#f7d65c', 46, 14, 10, 6, 84, 84), '#bfe3f5'), 580, 250) + big(210, 430, 'dry dal', 34) + big(580, 450, 'dal after', 34) + big(580, 488, '2 hours in water', 34) + big(400, 560, 'Press a grain of each. What is different?', 30))
put('setup.a2.1', g(topbowl(125, ''), 400, 330) + ''.join(g(topbowl(78, b), x, y) + big(x, y + 108, n, 27) for x, y, n, b in [(130, 120, 'soaked dal', grains('#f7d65c', 24, 11, 8, 3, 36, 36)), (670, 120, 'cucumber', grains('#cfe8a6', 20, 12, 12, 4, 36, 36)), (130, 420, 'grated carrot', ''.join(thin(x, y, x + 24, y + 8, '#f28a2b', 5) for R in [random.Random(5)] for x, y in [(R.uniform(-48, 26), R.uniform(-45, 38)) for _ in range(34)]))]) + g(lemon(), 670, 410, 1.2) + big(670, 500, 'half a lemon', 27) + arr(212, 165, 300, 240) + arr(588, 165, 500, 240) + arr(215, 400, 275, 375) + arr(600, 395, 528, 372) + big(480, 570, 'Tip everything in and stir', 32))
put('setup.a2.2', kid(400, 200, 1.35, arms=((-96, 150), (50, 2)), long=True) + g(spoon('#f7d65c'), 420, 188, .55, -12) + table(440) + g(bowl(w=110, h=80, fill='#f3dc7a'), 290, 410) + ''.join(dot(x, y, 6, c) for x, y, c in [(230, 408, GREEN), (262, 400, '#f28a2b'), (300, 414, GREEN), (335, 402, '#f28a2b'), (355, 412, GREEN)]) + big(590, 540, 'crunchy? juicy? sour?', 32))

# ---------------- a3
sheet = lambda x, y, w, h, b='': rect(x, y, w, h, '#fffef8', 4) + poly([(x - 14, y + 6), (x + 22, y - 18), (x + 36, y), (x, y + 24)], '#f3e3a0') + poly([(x + w + 14, y + 6), (x + w - 22, y - 18), (x + w - 36, y), (x + w, y + 24)], '#f3e3a0') + b
crayon = lambda x, y, r=0: f'<g transform="translate({x} {y}) rotate({r})">' + rect(-12, -110, 24, 90, '#2f7fc0', 4) + poly([(-10, -22), (10, -22), (0, 0)], '#2f7fc0') + '</g>'
put('flow.a3', sheet(90, 70, 380, 460, big(280, 140, 'My water chart', 34)) + g(tumbler(1, 110, 190), 610, 260) + crayon(610, 500, 75))
put('setup.a3.1', sheet(70, 60, 440, 480, big(290, 125, 'My water chart', 34)) + drop(150, 230, 1.3) + big(190, 244, 'running', 30, INK, 'start') + crayon(150, 272, 145) + hand(208, 355, 145) + g(tumbler(1, 110, 190), 650, 250) + big(650, 400, 'one tumbler', 30) + big(650, 436, 'is one drop', 30))

def words(x, y, t): return drop(x, y, 1.25) + big(x + 32, y + 13, t, 29, INK, 'start')
put('setup.a3.2', sheet(40, 40, 500, 520, big(290, 105, 'My water chart', 34)) + ''.join(words(85 + 240 * (k % 2), 200 + 120 * (k // 2), t) for k, t in enumerate(('woke up', 'running', 'hot sun', 'lunch', 'salty chips', 'dinner'))) + rect(590, 80, 170, 190, '#26305c', 6) + path('M690,120 a42,42 0 1 0 30,66 a34,34 0 1 1 -30,-66Z', '#ffe9a8') + thin(675, 80, 675, 270, INK, 4) + thin(590, 175, 760, 175, INK, 4) + ''.join(dot(x, y, 4, '#fff6e0') for x, y in ((615, 105), (640, 240), (735, 245))) + big(675, 320, 'bedtime', 30) + g(tumbler(1, 90, 150), 675, 450))

# ---------------- drinking and eating together
GR, PALE = '#3d8b3d', '#f4f7e8'
def coco(x, y, s=1, cut=False): return g(path('M-34,-8 C-40,-40 40,-40 34,-8 C32,26 14,38 0,38 C-14,38 -32,26 -34,-8Z', '#6fb04a') + (el(0, -24, 25, 9, PALE) + el(0, -24, 14, 5, BLUE) if cut else path('M-12,-30 Q0,-20 12,-30', w=3)), x, y, s)
def adult(x, y, s, top, arms, long=False, mood='smile'):  # a grown-up's upper body: a smaller head on a longer body
    b = rect(-11, -18, 22, 34, SKIN, 4) + rect(-50, 6, 100, 190, top, 24)
    for (hx, hy), k in zip(arms, (-1, 1)):
        ex, ey = (k * 46 + hx) / 2 + k * 16, (30 + hy) / 2 + 16
        b += tube(f'M{k*38},30 Q{ex},{ey} {hx},{hy}', 18, SKIN) + tube(f'M{k*38},28 L{k*38+(ex-k*38)*.45:.0f},{28+(ey-28)*.45:.0f}', 24, top) + circ(hx, hy, 13, SKIN)
    return g(b + (circ(0, -92, 15, HAIR) if long else '') + face(0, -46, 36, mood), x, y, s)
greens = lambda: g(bowl(w=62, h=46, fill='#5fa845'), 0, 0)
put('expl.8', adult(235, 210, 1.5, '#5b8fd6', ((-66, 138), (62, 136)), long=True) + kid(545, 262, 1.25, arms=((-58, 118), (62, 4)), long=True, legs=False, mood='open') + g(spoon('#5fa845'), 556, 236, .5, 26) + circ(622, 268, 16, SKIN) + table(430) + g(greens(), 235, 450, 1.5) + g(greens(), 530, 455, 1.25))
put('spot.1', '<rect x="0" y="0" width="800" height="600" fill="#dbeef7"/><rect x="0" y="480" width="800" height="120" fill="#c9b79a"/>' + thin(0, 480, 800, 480, INK, 4) + tube('M535,430 L535,530', 30, '#3b4a6b') + tube('M588,430 L588,530', 30, '#3b4a6b') + adult(560, 190, 1.35, '#e8a13a', ((-96, 62), (-30, 26))) + coco(412, 268, 1.15, True) + g(rect(0, -9, 70, 18, '#7a4a2a', 6) + path('M0,-12 L-110,-20 Q-132,4 -100,16 L0,10Z', STEEL), 505, 222, .9, -4) + circ(520, 224, 17, SKIN)
    + ''.join(coco(x, y, 1.05) for x, y in [(210, 236), (165, 280), (250, 280), (120, 325), (205, 325), (290, 325)] + [(k, 325) for k in (375, 460, 545)]) + coco(630, 325, 1.05, True) + tube('M634,300 L652,258', 6, '#e8593b') + rect(70, 355, 640, 50, '#d99a4e', 6) + thin(710, 372, 780, 330, INK, 10)
    + ''.join(circ(x, 470, 58, '#3b3f52') + circ(x, 470, 38, '#dbeef7') + ''.join(thin(x, 470, x + 38 * c, 470 + 38 * d, INK, 4) for c, d in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, -.7), (.7, -.7), (-.7, .7))) + circ(x, 470, 9, STEEL) for x in (200, 580)))
put('spot.2', '<rect x="0" y="0" width="800" height="600" fill="#fdf0c8"/>' + sun(70, 190, 36) + rect(140, 80, 16, 400, '#a8764a', 2) + rect(664, 80, 16, 400, '#a8764a', 2) + adult(510, 245, 1.25, '#3f9d95', ((-104, -12), (74, 110)), long=True) + ''.join(path(f'M{110+k*58},30 L{168+k*58},30 L{168+k*58},80 Q{139+k*58},108 {110+k*58},80Z', '#e8593b' if k % 2 else '#fffdf7') for k in range(10))
    + path('M245,250 C175,285 165,400 250,420 L350,420 C435,400 425,285 355,250Z', '#c9683a') + el(300, 248, 62, 15, '#fffdf7') + path('M238,250 Q300,280 362,250', w=4) + tube('M384,226 L306,250', 8, STEEL) + circ(380, 230, 16, SKIN) + rect(90, 420, 620, 40, '#d99a4e', 6) + rect(110, 460, 580, 90, '#f2c76a', 2) + big(400, 518, 'free buttermilk', 36)
    + ''.join(g(path('M-28,-62 L28,-62 L21,0 L-21,0Z', STEEL) + el(0, -62, 28, 8, '#fffdf7'), x, 420, .9) for x in (455, 520, 585, 650)))
put('card.g2-0-04', '<rect x="0" y="0" width="800" height="600" fill="#d5ecf0"/><rect x="0" y="470" width="800" height="130" fill="#8fb9b4"/>' + thin(0, 470, 800, 470, INK, 4) + thin(250, 0, 250, 62, INK, 8) + el(150, 70, 96, 13, '#aab6c4') + el(350, 70, 96, 13, '#aab6c4') + circ(250, 70, 22, '#7d8a9c') + rect(560, 70, 180, 200, '#bfe3f6', 4) + rect(545, 60, 74, 222, '#5f9fc0', 4) + rect(682, 60, 74, 222, '#5f9fc0', 4)
    + tube('M360,440 L250,490 L400,520', 46, '#3b4a6b') + tube('M440,440 L550,490 L400,520', 46, '#3b4a6b') + kid(400, 262, 1.45, arms=((-46, 96), (46, 96)), legs=False, long=True) + path('M400,372 Q350,346 300,362 L300,452 Q350,436 400,462 Q450,436 500,452 L500,362 Q450,346 400,372Z', '#e8593b') + path('M400,376 Q352,352 312,366 L312,440 Q354,428 400,450 Q446,428 488,440 L488,366 Q448,352 400,376Z', '#fffdf7') + thin(400, 376, 400, 450, INK, 3) + ''.join(thin(x, y, x + 50, y + 2, '#8b94a3', 3) for x in (328, 420) for y in (388, 404, 420)) + circ(300, 412, 17, SKIN) + circ(500, 412, 17, SKIN))
def red(): return circ(0, 0, 40, '#e2402f') + path('M0,-26 L-18,-36 L-6,-38 L0,-50 L6,-38 L18,-36Z', GR, 3)
put('card.g2-0-06', '<rect x="0" y="0" width="800" height="600" fill="#fde7a8"/><rect x="0" y="490" width="800" height="110" fill="#dcbf8c"/>' + thin(0, 490, 800, 490, INK, 4) + sun(110, 100, 52) + rect(430, 130, 14, 360, '#a8764a', 2) + rect(746, 130, 14, 360, '#a8764a', 2) + ''.join(path(f'M{405+k*63},80 L{468+k*63},80 L{468+k*63},140 Q{436+k*63},170 {405+k*63},140Z', '#3f9d95' if k % 2 else '#fffdf7') for k in range(6))
    + ''.join(g(f(), x, y, .8) for f, x, y in ((red, 490, 318), (red, 552, 318), (red, 521, 276), (onion, 640, 318), (onion, 705, 318), (onion, 672, 278))) + rect(415, 350, 360, 30, '#d99a4e', 4) + rect(435, 380, 320, 110, '#e8b56a', 2)
    + tube('M232,395 L196,520', 30, '#3b4a6b') + tube('M262,395 L312,515', 30, '#3b4a6b') + el(206, 530, 28, 12, '#7a4a2a') + el(324, 524, 28, 12, '#7a4a2a') + kid(247, 250, 1.3, arms=((-62, 96), (70, 84)), legs=False) + path('M320,362 Q338,330 356,362', w=7, col='#8a4a2a') + path('M300,360 L376,360 L386,450 L290,450Z', '#f2a516') + ''.join(drop(x, y, .5) for x, y in ((178, 160), (318, 168), (330, 205))))

# ---------------- g1, g2
def bowls(y, cards=(0, 0, 0)): return ''.join(''.join(rect(x - 34 + j * 7, y - 62 - j * 3, 56, 70, '#fff', 5) for j in range(n)) + g(bowl(c, '#eef1f5', 92, 70), x, y) + big(x, y + 125, t, 34) for x, t, c, n in zip((140, 400, 660), ('Wet', 'Damp', 'Dry'), ('#6fb7e6', '#8fbf7a', '#c99a6a'), cards))
put('setup.g1.1', card(310, 40, 180, 210, g(cucumber(), 400, 130, 0) + big(400, 130, 'Idli', 40) + qm(400, 215, 70)) + hand(492, 190, 90) + bowls(430) + arr(300, 270, 190, 370) + arr(400, 275, 400, 372) + arr(500, 270, 610, 370))
put('setup.g1.2', rect(150, 40, 500, 190, '#fffef8', 6) + big(215, 105, 'Asha', 32) + big(215, 180, 'Papa', 32) + ''.join(path(f'M{300+k*50},{y} l10,16 l22,-36', col='#2f8f3a', w=7) for y, n in ((94, 6), (168, 6)) for k in range(n)) + bowls(420, (3, 3, 3)) + qm(400, 340, 1))
pile = lambda x, y, n: ''.join(rect(x + j * 5, y - j * 6, 110, 150, '#8fc0e6', 8) for j in range(n))
put('setup.g2.2', ''.join(f'<rect x="{x}" y="200" width="300" height="250" rx="16" fill="#fffdf7" stroke="{INK}" stroke-width="4" stroke-dasharray="12 9"/>' for x in (40, 460)) + big(190, 120, 'took water away', 34) + big(610, 120, 'gave water back', 34) + qm(190, 360, 100) + qm(610, 360, 100) + pile(342, 430, 4) + arr(330, 480, 250, 420) + arr(478, 480, 560, 420), WOOD)

# ---------------- p1
circles = lambda num, y0=120: ''.join(circ(140 + (k % 5) * 130, y0 + (k // 5) * 150, 52, '#fff') + (big(140 + (k % 5) * 130, y0 + 10 + (k // 5) * 150 + (64 if 0 else 0), k + 1, 32, '#9aa3b2') if num else '') for k in range(10))
put('flow.p1', rect(50, 40, 700, 330, '#fffef8', 6) + circles(0) + g(spoon(GREEN), 290, 480, 1.5) + qm(640, 510, 110))
put('setup.p1.1', big(400, 70, 'One bite, as small as a pea', 34) + g(spoon(GREEN), 270, 190, 1.9) + ''.join(rect(40 + k * 250, 350, 220, 110, c, 20) + big(150 + k * 250, 418, t, 40) for k, (t, c) in enumerate([('yuck', '#f6c9bd'), ('okay', '#f9e6a8'), ('nice', '#cfe8b8')])) + big(400, 540, 'Which word fits today?', 34))
put('setup.p1.2', rect(50, 40, 700, 330, '#fffef8', 6) + circles(1) + arr(140, 440, 660, 440, INK, 6) + big(140, 495, 'first day', 30) + big(660, 495, 'tenth day', 30) + big(400, 560, 'Did your words change?', 34))

# ---------------- c1
schoolbag = lambda: rect(-60, -165, 120, 60, 'none', 22) + rect(-120, -130, 240, 280, '#d9533f', 36) + rect(-88, 10, 176, 110, '#c04330', 18) + path('M-120,-50 Q0,0 120,-50', w=4)
tiffin = lambda: path('M-62,-60 Q-62,-104 0,-104 Q62,-104 62,-60', col=INK, w=8) + ''.join(rect(-74, y, 148, 50, STEEL, 10) for y in (-60, -10, 40))
put('setup.c1.0', sun(110, 110, 60) + g(schoolbag(), 320, 380, 1.1) + g(tiffin(), 320, 425, .6) + big(320, 575, '', 1) + rect(560, 190, 170, 320, '#dfe7ee', 12) + thin(560, 300, 730, 300, INK, 4) + thin(580, 230, 580, 275, INK, 7) + thin(580, 330, 580, 400, INK, 7) + thin(535, 170, 755, 530, RED, 12) + thin(755, 170, 535, 530, RED, 12) + big(645, 145, 'no fridge', 32) + big(320, 185, 'a warm bag', 32))
put('setup.c1.1', rect(265, 210, 270, 190, STEEL, 30) + rect(285, 230, 230, 150, '#eef1f5', 20) + thin(400, 230, 400, 380, INK, 4) + big(400, 440, 'empty tiffin', 28) + g(bottle(full=None), 630, 300, 1.3) + big(640, 420, 'empty bottle', 28)
    + ''.join(g(f(), x, y, s) + big(x, y + 78, n, 27) for n, f, x, y, s in [('cucumber', cucumber, 100, 90, 1), ('curd rice', lambda: bowl(fill='#fff', w=54, h=40), 300, 90, 1), ('orange', orange, 500, 90, 1), ('chapati', roti, 700, 90, 1), ('idli', idli, 130, 300, 1), ('banana', banana, 120, 480, 1), ('papad', papad, 400, 505, .9), ('tomato', tomato, 680, 500, .9)]))

# ---------------- worksheets (to write on)
def bw(s):
    import re
    s = re.sub(r'(<circle cx[^>]*fill=)"[^"]*"', r'\1"#1f2440"', s)
    return re.sub(r'fill="(?!none|#fff"|#1f2440)[^"]*"', 'fill="#fff"', s)
put('ws.ws-core.0', bw(''.join(g(f(), 140 + (k % 3) * 260, 150 + (k // 3) * 270, 1.7) + big(140 + (k % 3) * 260, 275 + (k // 3) * 270, n, 30) for k, (n, f) in enumerate([('cucumber', cucumber), ('biscuit', biscuit), ('watermelon', melon), ('murmura', murmura), ('orange', orange), ('papad', papad)]))), '#fff')
put('ws.ws-core.7', ''.join(g(f(), 140 + (k % 3) * 260, 90 + (k // 3) * 290, 1.15) + big(140 + (k % 3) * 260, 175 + (k // 3) * 290, n, 28) + rect(105 + (k % 3) * 260, 195 + (k // 3) * 290, 70, 70, '#fff', 6) for k, (n, f) in enumerate(SIX)), '#fff')
put('ws.ws-stretch.5', ''.join(rect(40 + k * 245, 130, 230, 300, '#fffef8', 10) + big(155 + k * 245, 180, t, 30) + ''.join(drop(155 + k * 245 + (j - (n - 1) / 2) * 80, 310, 1.5) for j in range(n)) for k, (t, n) in enumerate([('morning', 2), ('lunch', 1), ('after playing', 2)])) + big(400, 80, 'My water chart', 36))
put('ws.ws-stretch.6', outline(400, 165, 1, '#fff') + dot(378, 90, 6) + dot(422, 90, 6) + path('M400,98 q8,14 -4,16', w=3) + path('M384,126 q16,10 32,0', w=4), '#fff')
put('ws.ws-stretch.7', vine(False, False) + big(590, 290, 'cucumber', 28, INK, 'start') + big(450, 540, 'roots', 28, '#fff', 'start') + big(110, 540, 'soil', 28, '#fff'), '#fff')

os.makedirs(OUT, exist_ok=True)
for k, s in out.items(): open(os.path.join(OUT, k + '.svg'), 'w').write(s)
print(len(out))

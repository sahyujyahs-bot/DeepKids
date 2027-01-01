"""The pictures of the floating and sinking lesson for Class 2 (sci.states.floating-and-sinking.L2): inside the cards, for
every step, and what you need. python3 app/build/drawings_py/l2_floating.py <out dir>   writes <key>.svg; render with
render_svg.js and add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly, el, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
INK, RED, BLUE, WOOD, STEEL, SKIN, WATER = '#1f2440', '#d23c2a', '#2f6fb5', '#dba860', '#c9ced8', '#c98f63', '#7fc0ea'
def save(key, title, body, foot='', good=True):
    b = (big(400, 52, title, 34) if title else '') + body + (big(400, 582, foot, 28, TEAL if good else '#b3261e') if foot else '')
    open(f'{O}/{key}.svg', 'w').write(wrap(b))
def arrow(x1, y1, x2, y2, w=8, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); r = 10 + w * 1.5; p = lambda d: (round(x2 - r * math.cos(a + d), 1), round(y2 - r * math.sin(a + d), 1))
    s = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, s) + line([p(.55), (x2, y2), p(-.55)], w, s)
def thin(pts, w=3): return line(pts, w)
# ---- the things, each drawn around 0,0 ----
def pin(x, y, s=1, rot=0): return g(rect(-150, -12, 300, 24, WOOD, 12) + rect(-108, -27, 216, 54, WOOD, 16) + thin([(-85, -12), (70, -12)]), x, y, s, rot)
def coin(x, y, r=30): return circ(x, y, r, STEEL) + f'<circle cx="{x}" cy="{y}" r="{r * .76}" fill="none" stroke="{INK}" stroke-width="2"/>' + big(x, y + r * .32, '₹1', r * .85)
def flat(x, y, r=30): return rect(x - r, y - 8, 2 * r, 9, STEEL, 3)
def apple(x, y, s=1): return g(path('M0,-38 C-28,-58 -66,-38 -62,4 C-58,46 -26,64 0,52 C26,64 58,46 62,4 C66,-38 28,-58 0,-38Z', RED) + line([(0, -38), (6, -64)], 5) + el(26, -62, 20, 9, '#5fae4a', -20), x, y, s)
def potato(x, y, s=1): return g(path('M-62,6 C-66,-34 -30,-46 4,-42 C44,-42 66,-22 60,10 C54,40 10,46 -20,40 C-46,38 -60,28 -62,6Z', '#b98d57') + ''.join(f'<circle cx="{a}" cy="{b}" r="4" fill="{INK}"/>' for a, b in ((-30, -14), (8, -24), (34, 4), (-12, 18), (12, 8))), x, y, s)
def bit(x, y, s=1): return g(poly([(-13, 8), (-9, -9), (11, -10), (14, 7)], '#f0dca6'), x, y, s)
def spoon(x, y, s=1, rot=0): return g(rect(-12, -6, 120, 12, STEEL, 6) + el(-38, 0, 38, 22, STEEL) + el(-38, 0, 24, 12, '#e6e9ef'), x, y, s, rot)
def cap(x, y, s=1): return g(rect(-36, -18, 72, 36, '#3f83c8', 6) + ''.join(thin([(k, -12), (k, 14)]) for k in range(-26, 27, 13)), x, y, s)
def ball(x, y, r=45): return circ(x, y, r, '#f0c23a') + path(f'M{x - r * .97},{y - r * .25} Q{x},{y + r * .25} {x + r * .97},{y - r * .25} L{x + r * .97},{y + r * .25} Q{x},{y + r * .75} {x - r * .97},{y + r * .25}Z', RED, 3) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
def key(x, y, s=1): return g(circ(-36, 0, 24, '#d9b24a') + circ(-36, 0, 10, '#fff6e0') + rect(-13, -6, 78, 12, '#d9b24a', 3) + rect(36, 4, 10, 18, '#d9b24a', 2) + rect(54, 4, 10, 22, '#d9b24a', 2), x, y, s)
def ice(x, y, s=1): return g(rect(-34, -34, 68, 68, '#e4f4fb', 10) + thin([(-20, -18), (-20, 6)]) + thin([(8, 18), (20, 18)]), x, y, s)
def candle(x, y, s=1): return g(rect(-20, -36, 40, 76, '#fff3c9', 6) + line([(0, -36), (0, -54)], 4), x, y, s)
def match(x, y, s=1): return g(rect(-44, -4, 82, 8, WOOD, 2) + el(42, 0, 10, 7, '#5a4a44'), x, y, s)
def orange(x, y, s=1): return g(circ(0, 0, 58, '#f28c28') + ''.join(f'<circle cx="{a}" cy="{b}" r="3" fill="#b85f10"/>' for a, b in ((-30, -10), (-8, 20), (22, -18), (30, 18), (-20, 34), (4, -4))) + el(0, -54, 9, 6, '#5fae4a'), x, y, s)
def peeled(x, y, s=1): return g(circ(0, 0, 49, '#ffb95e') + ''.join(path(f'M0,-49 Q{k},0 0,49', w=3, col='#fff6e0') for k in (-62, -28, 28, 62)) + line([(0, -46), (0, 46)], 3, 'stroke="#fff6e0"') + f'<circle r="49" fill="none" stroke="{INK}" stroke-width="4"/>', x, y, s)
def peelbit(x, y, s=1): return g(path('M-46,-6 Q0,36 46,-6 Q0,16 -46,-6Z', '#f28c28'), x, y, s)
def katori(x, y, s=1, f=STEEL): return g(path('M-80,-28 L80,-28 Q72,36 34,38 L-34,38 Q-72,36 -80,-28Z', f) + thin([(-80, -28), (80, -28)], 6), x, y, s)
def coconut(x, y, s=1): return g(circ(0, 0, 62, '#7d4f2a') + ''.join(thin([(a, b), (a + 10, b + 8)]) for a, b in ((-38, -14), (-20, 24), (10, 34), (26, 4), (-8, -40), (24, -28))) + ''.join(f'<circle cx="{a}" cy="{b}" r="5" fill="{INK}"/>' for a, b in ((-8, -12), (8, -12), (0, 2))), x, y, s)
def thermocol(x, y, s=1): return g(rect(-60, -24, 120, 48, '#ffffff', 5) + ''.join(f'<circle cx="{a}" cy="{b}" r="4" fill="none" stroke="#a9b0bd" stroke-width="2"/>' for a, b in ((-42, -8), (-20, 8), (4, -10), (24, 8), (42, -8), (-36, 12))), x, y, s)
def finger(x, y, sleeve='#4caf7a'): # a hand from above, one finger pointing down with its tip at x,y
    return rect(x - 24, y - 205, 52, 70, sleeve, 6) + rect(x - 18, y - 150, 40, 40, SKIN, 8) + rect(x - 10, y - 75, 20, 75, SKIN, 10) + rect(x - 24, y - 122, 60, 62, SKIN, 18) + thin([(x + 12, y - 62), (x + 12, y - 84)]) + thin([(x + 24, y - 64), (x + 24, y - 84)])
def press(x, y, r, sleeve='#4caf7a'): # two hands on top of a ball
    return ''.join(f'<g transform="translate({x + d * r * .55} {y - r * .78}) scale({d} 1)">' + rect(-22, -185, 48, 84, sleeve, 6) + rect(-16, -110, 36, 70, SKIN, 8) + path('M-26,-52 Q0,-66 26,-46 Q46,-20 48,22 Q34,26 30,8 Q20,-8 -26,8 Q-36,-20 -26,-52Z', SKIN) + '</g>' for d in (-1, 1))
def kid(x, y, c='#4caf7a', arms=((-95, 10), (95, 10)), s=1): # standing; hands end at arms
    b = ''.join(line([(-30 if a < 0 else 30, 8), (a, d)], 26) + line([(-30 if a < 0 else 30, 8), (a, d)], 18, f'stroke="{SKIN}"') for a, d in arms)
    return g(rect(-28, 120, 24, 92, '#39456b', 6) + rect(4, 120, 24, 92, '#39456b', 6) + b + rect(-42, -14, 84, 145, c, 18) + circ(0, -62, 44, SKIN) + path('M-45,-66 Q-44,-112 0,-112 Q44,-112 45,-66 Q0,-94 -45,-66Z', '#2a2230') + f'<circle cx="-15" cy="-56" r="5" fill="{INK}"/><circle cx="15" cy="-56" r="5" fill="{INK}"/>' + path('M-14,-38 Q0,-26 14,-38', w=4), x, y, s)
# ---- water in a vessel: what is in it is seen through the water ----
def tank(x, y, w, h, level, inside='', slope=26, over='', f='#e6e9ef', wc=WATER):
    at = lambda yy: slope * (yy - y) / h
    a, b = at(level), at(y + h)
    return (poly([(x, y), (x + w, y), (x + w - slope, y + h), (x + slope, y + h)], f) + inside
            + f'<polygon points="{x + a},{level} {x + w - a},{level} {x + w - b},{y + h} {x + b},{y + h}" fill="{wc}" opacity=".5"/>'
            + line([(x + a, level), (x + w - a, level)], 4, f'stroke="{BLUE}"') + line([(x, y), (x + slope, y + h), (x + w - slope, y + h), (x + w, y)], 8) + over)
def q(x, y, s=80): return big(x, y, '?', s, RED)
def card(x, y, w, h, body='', f='#fffdf5'): return rect(x, y, w, h, f, 10) + body
def balance(x, y, tilt, left, right, w=230, drop=70): # tilt > 0: the left side is down
    d = w / 2; ly, ry = y + tilt, y - tilt
    b = line([(x, y), (x, y + 200)], 10) + line([(x - 55, y + 202), (x + 55, y + 202)], 10) + line([(x - d, ly), (x + d, ry)], 9) + circ(x, y, 9, '#f0c23a')
    for cx, cy, t in ((x - d, ly, left), (x + d, ry, right)):
        b += thin([(cx - 48, cy + drop), (cx, cy), (cx + 48, cy + drop)]) + t(cx, cy + drop) + line([(cx - 56, cy + drop), (cx + 56, cy + drop)], 7)
    return b

# ================= the cards =================
save('expl.0.0', 'Floating and sinking', tank(190, 150, 420, 370, 250, apple(310, 275) + spoon(470, 496)) + big(95, 262, 'it floats', 27) + arrow(155, 253, 232, 253, 5) + big(705, 502, 'it sinks', 27) + arrow(655, 492, 600, 492, 5))
save('expl.0.1', 'These are both floating', tank(230, 130, 340, 370, 240, ice(330, 268, 1.1) + cap(480, 232)) + big(112, 320, 'most of it is', 25) + big(112, 350, 'under the water', 25) + arrow(190, 300, 285, 282, 5) + big(695, 170, 'most of it is', 25) + big(695, 200, 'above the water', 25) + arrow(640, 212, 525, 228, 5) + big(330, 345, 'ice cube', 26) + big(480, 300, 'bottle cap', 26))
def stacks(x, y): return ''.join(rect(x - 54 + k * 18, y - 7 - j * 7, 17, 7, STEEL, 1) for k in range(6) for j in range(10))
save('expl.1.0', 'How heavy is the rolling pin?', balance(400, 190, 0, lambda x, y: pin(x, y - 20, .48), lambda x, y: g(stacks(0, 0), x, y - 3, .88), 400, 130) + big(200, 380, 'one rolling pin', 27) + big(600, 380, '60 coins', 27) + big(600, 412, '(6 piles of 10)', 24), 'They weigh about the same')
save('expl.1.1', 'And in the bucket?', tank(200, 140, 400, 370, 240, pin(400, 247, .95) + flat(400, 502)) + big(105, 232, 'heavy,', 27) + big(105, 264, 'and it floats', 27) + big(705, 440, 'light,', 27) + big(705, 472, 'and it sinks', 27) + arrow(660, 490, 440, 499, 5))
def block(x, y, f, name, dots=()):
    return poly([(x - 65, y - 40), (x - 40, y - 68), (x + 90, y - 68), (x + 65, y - 40)], f) + poly([(x + 65, y - 40), (x + 90, y - 68), (x + 90, y + 12), (x + 65, y + 40)], f) + rect(x - 65, y - 40, 130, 80, f, 2) + big(x, y + 10, name, 27)
W4 = (('wood', WOOD), ('water', '#9fd2f0'), ('potato', '#f0dca6'), ('steel', STEEL))
save('expl.2.0', 'Big or small', tank(150, 130, 500, 370, 230, pin(330, 240, .8) + match(545, 232) + potato(330, 455) + bit(545, 484)) + big(75, 225, 'wood', 28) + big(75, 257, 'floats', 28) + big(80, 445, 'potato', 28) + big(80, 477, 'sinks', 28) + big(330, 112, 'big', 28) + big(545, 112, 'tiny', 28), 'What it’s made of stays the same')
save('expl.3.0', 'Four pieces, all the same size', ''.join(block(112 + k * 190, 290, f, n) for k, (n, f) in enumerate(W4)) + big(302, 372, 'in a thin', 24) + big(302, 402, 'plastic box', 24), 'Each one is as big as a bar of soap')
def small(f): return lambda x, y: rect(x - 27, y - 32, 54, 29, f, 3)
def eight(x, y): return ''.join(rect(x - 55 + (k % 2) * 56, y - 32 - (k // 2) * 30, 54, 29, '#9fd2f0', 3) for k in range(8))
b = balance(132, 190, -28, small(WOOD), small('#9fd2f0'), 134, 75) + balance(396, 190, 9, small('#f0dca6'), small('#9fd2f0'), 134, 75) + balance(658, 190, 0, small(STEEL), eight, 150, 165)
b += big(140, 125, 'wood and water', 25) + big(400, 125, 'potato and water', 25) + big(660, 125, 'steel and water', 25) + big(140, 455, 'the water', 25) + big(140, 485, 'is heavier', 25) + big(400, 455, 'the potato is', 25) + big(400, 485, 'a little heavier', 25) + big(660, 455, 'it takes nearly', 25) + big(660, 485, '8 boxes of water', 25)
save('expl.3.1', 'Which one is heavier?', b, 'The heavier side goes down')
save('expl.4.0', 'You press down, the water pushes up', tank(200, 220, 400, 320, 290, ball(400, 375, 62), over=press(400, 375, 62)) + arrow(400, 525, 400, 448, 14, BLUE) + big(492, 505, 'the water', 26) + arrow(660, 130, 660, 240, 10) + big(660, 112, 'your hands', 26))
b = tank(60, 190, 300, 300, 330, '') + tank(440, 190, 300, 300, 280, ball(590, 385, 60)) + dashed([(60, 330), (740, 330)], RED, 4) + big(210, 160, 'before', 28) + big(590, 160, 'with the ball under', 28) + arrow(705, 326, 705, 286, 6, RED)
save('expl.4.1', 'Where did the water go?', b + big(400, 530, 'red line: where the water was before', 25, RED), 'The ball took its place, so the water went up')
b = tank(150, 110, 500, 420, 170, ball(400, 320, 72)) + arrow(400, 205, 400, 240, 6, BLUE) + arrow(250, 320, 316, 320, 9, BLUE) + arrow(550, 320, 484, 320, 9, BLUE) + arrow(400, 498, 400, 402, 16, BLUE) + big(535, 220, 'small push', 27) + big(535, 480, 'big push', 27)
save('expl.4.2', 'The water presses from all sides', b, 'It presses hardest from below')
b = tank(60, 130, 330, 380, 200, flat(225, 340, 42)) + arrow(225, 352, 225, 445, 15) + arrow(225, 322, 225, 288, 6, BLUE)
b += big(600, 200, 'the water’s push:', 27, BLUE) + big(600, 236, 'as much as', 27, BLUE) + big(600, 272, '10 drops weigh', 27, BLUE) + big(600, 370, 'the coin’s weight:', 27) + big(600, 406, 'as much as nearly', 27) + big(600, 442, '80 drops weigh', 27)
save('expl.5.0', 'The coin under water', b, 'The weight is stronger, so it goes down')
b = tank(60, 130, 380, 380, 200, pin(250, 340, .85)) + arrow(250, 372, 250, 430, 7) + arrow(250, 306, 250, 222, 15, BLUE)
b += big(620, 240, 'the water’s push', 27, BLUE) + big(620, 276, 'is bigger', 27, BLUE) + big(620, 385, 'the rolling pin’s', 27) + big(620, 421, 'weight is smaller', 27)
save('expl.5.1', 'The rolling pin under water', b, 'The push is stronger, so it comes up')
import random
random.seed(4)
holes = ''.join(el(x + random.randint(-7, 7), y + random.randint(-5, 5), random.randint(13, 20), random.randint(10, 15), '#bfe3f5') for y in range(245, 440, 46) for x in range(445 + (y % 4) * 10, 720, 56))
b = path('M60,250 Q190,430 330,250 L305,225 Q190,370 85,225Z', '#fff3dc') + path('M60,250 Q190,430 330,250 L340,262 Q190,470 48,262Z', '#f28c28') + circ(195, 330, 28, 'none') + thin([(215, 311), (420, 190)]) + thin([(212, 352), (420, 460)])
b += rect(420, 190, 320, 270, '#fff3dc', 10) + holes + rect(420, 432, 320, 52, '#f28c28', 6) + big(580, 167, 'much, much bigger', 25) + big(580, 468, 'orange outside', 24) + big(195, 200, 'white inside', 25) + big(195, 490, 'orange peel', 27)
save('expl.6.0', 'The white part of the peel', b, 'Every blue gap has only air in it')
save('expl.6.1', 'The same orange', tank(50, 150, 320, 340, 240, orange(210, 281)) + tank(430, 150, 320, 340, 240, peeled(590, 434) + peelbit(520, 244, .8) + peelbit(660, 244, .8)) + big(210, 128, 'with its peel', 28) + big(590, 128, 'without its peel', 28), 'The peel floats on its own too')
tubes = ''.join(rect(420 + k * 40, 180, 40, 300, '#c98f4a' if k % 2 else WOOD, 0) + rect(429 + k * 40, 180, 22, 300, '#d6eefa', 0) for k in range(8))
save('expl.6.2', 'Why wood is so light', match(190, 330, 2.6) + circ(160, 330, 26, 'none') + thin([(175, 308), (420, 180)]) + thin([(175, 352), (420, 480)]) + tubes + big(580, 160, 'much, much bigger', 25) + big(180, 490, 'a dry matchstick', 27), 'The thin tubes have only air in them')
# katori
def wet(x, y, s): return g(path('M-80,-28 L80,-28 Q72,36 34,38 L-34,38 Q-72,36 -80,-28Z', STEEL) + path('M-74,-24 L74,-24 Q66,30 32,32 L-32,32 Q-66,30 -74,-24Z', WATER, 2), x, y, s, 0)
def dry(x, y, s): return g(path('M-80,-28 L80,-28 Q72,36 34,38 L-34,38 Q-72,36 -80,-28Z', STEEL) + path('M-74,-26 L74,-26 Q66,28 32,30 L-32,30 Q-66,28 -74,-26Z', '#fffdf5', 2), x, y, s, 0)
def floatk(x, y, w, h, lv, cx, s=1, extra=''): # the katori keeps the water out: its inside is drawn over the water
    return tank(x, y, w, h, lv) + dry(cx, lv + 2, s) + extra
b = floatk(50, 160, 320, 330, 260, 210) + tank(430, 160, 320, 330, 260, wet(590, 448, 1)) + big(210, 138, 'full of air', 28) + big(590, 138, 'full of water', 28) + big(210, 268, 'air', 26)
save('expl.7.0', 'The same steel katori', b, 'With air it floats, and with water it sinks')
b = floatk(430, 180, 320, 310, 265, 590) + tank(50, 180, 320, 310, 265, circ(210, 466, 16, STEEL)) + big(210, 138, 'pressed into a lump', 26) + big(590, 138, 'made into a katori', 26) + big(210, 385, 'takes the place of', 24) + big(210, 415, 'very little water', 24) + big(590, 385, 'takes the place of', 24) + big(590, 415, 'a lot of water', 24)
save('expl.7.1', 'The same steel, two shapes', b, 'The lump sinks and the katori floats')
sea = f'<rect x="0" y="330" width="800" height="200" fill="{WATER}" opacity=".75"/>' + line([(-5, 330), (805, 330)], 4, f'stroke="{BLUE}"')
hull = path('M60,230 L740,230 L690,440 Q680,460 650,460 L140,460 Q115,460 105,440Z', '#8a93a5') + path('M84,250 L716,250 L672,430 Q666,442 648,442 L146,442 Q130,442 124,430Z', '#fffdf5', 3)
rooms = ''.join(line([(x, 250), (x, 442)], 6, 'stroke="#8a93a5"') for x in (270, 420, 570)) + line([(104, 345), (694, 345)], 6, 'stroke="#8a93a5"')
goods = ''.join(rect(x, y, 34, 26, c, 2) for x, y, c in ((290, 414, '#e8743b'), (326, 414, '#4caf7a'), (290, 386, '#f0c23a'), (440, 414, '#4caf7a'), (476, 414, '#e8743b'), (588, 414, '#f0c23a')))
b = sea + hull + rooms + goods + rect(560, 140, 120, 90, '#fffdf5', 4) + ''.join(rect(575 + k * 34, 160, 20, 20, WATER, 2) for k in range(3)) + rect(600, 100, 40, 40, RED, 3) + ''.join(big(x, y, 'air', 27, BLUE) for x, y in ((180, 305), (345, 305), (495, 305), (630, 305), (190, 400), (540, 385), (350, 375)))
b += big(200, 180, 'steel wall all round', 25) + arrow(200, 192, 200, 228, 5)
save('expl.7.2', 'A ship, if you could cut it open', b, 'Steel outside, and mostly air inside')
b = ''
for k, (out, up, t1) in enumerate(((-.9, 78, 'all under'), (.14, 60, 'a part is out'), (.3, 42, 'it stops here'))):
    x = 25 + k * 255; top = 270 - 90 * out
    b += tank(x, 180, 240, 340, 270, rect(x + 75, top, 90, 90, WOOD, 4), 16) + arrow(x + 120, top + 52, x + 120, top + 52 - up, (13, 10, 7)[k], BLUE) + arrow(x + 120, top + 100, x + 120, top + 142, 7) + big(x + 120, 160, f'{k + 1}. {t1}', 25)
b += big(215, 110, 'blue: the water’s push', 25, BLUE) + big(590, 110, 'black: the weight', 25)
save('expl.8.0', 'A block of wood comes up', b, 'In 3 the push is just as strong as the weight')
def lvl(x, f, under, name): h = 130; return rect(x - 62, 250 - h * (1 - under), 124, h, f, 4)
b = tank(50, 90, 700, 400, 250, lvl(170, '#ffffff', .03, '') + lvl(400, WOOD, .7, '') + lvl(630, '#e4f4fb', .92, ''))
b += big(170, 420, 'thermocol', 27) + big(400, 420, 'wood', 27) + big(630, 420, 'ice', 27)
save('expl.8.1', 'Three blocks of the same size', b, 'The lighter the block, the higher it floats')
# ================= terms, summary, story =================
save('term.0', 'It floats', tank(210, 120, 380, 390, 220, f'<g opacity=".4">{apple(400, 448, .9)}</g>' + apple(400, 240, .9)) + arrow(400, 385, 400, 300, 12, RED), 'You let go, and it comes back up')
things = pin(150, 130, .62, -8) + coin(330, 130, 28) + potato(470, 132, .8) + apple(610, 135, .72) + spoon(715, 135, .45, -20)
save('summary', '', things + ''.join(arrow(x, 190, 400 + (x - 400) * .5, 236, 6, RED) for x in (170, 400, 630)) + tank(190, 250, 420, 300, 330) + q(400, 470, 110))
save('story.2', 'Six things in a row', line([(30, 350), (770, 350)], 6) + pin(130, 322, .62) + coin(270, 320, 28) + apple(375, 300, .8) + potato(500, 315, .8) + spoon(600, 334, .42) + coconut(715, 290, .92) + ''.join(big(x, 400, n, 24) for x, n in ((130, 'rolling pin'), (268, 'coin'), (375, 'apple'), (500, 'potato'), (605, 'spoon'), (715, 'coconut'))), 'What do you think each one will do?')
save('story.3', 'The coconut in the bucket', tank(190, 130, 420, 400, 250, coconut(400, 262, 1.25) + flat(300, 522)) + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{BLUE}"/>' for x, y in ((280, 190), (310, 165), (500, 170), (525, 200), (260, 220))) + big(700, 515, 'the coin', 26) + arrow(640, 510, 345, 516, 5))
save('story.4', 'A tiny piece of potato', rect(60, 300, 290, 26, WOOD, 6) + potato(170, 265, .95) + bit(290, 286, 1.2) + big(200, 375, 'as small as', 26) + big(200, 407, 'a fingernail', 26) + tank(430, 150, 320, 350, 250, bit(590, 480, 1.2)))
# ================= steps =================
save('setup.a1.0', 'Which one pulls your hand down more?', kid(400, 290, arms=((-170, 30), (170, 30))) + potato(222, 290, .9) + apple(578, 284, .85) + big(222, 400, 'potato', 27) + big(578, 400, 'apple', 27))
b = line([(30, 330), (770, 330)], 6) + pin(125, 300, .55) + coin(725, 300, 28) + ''.join(f'<rect x="{x}" y="215" width="110" height="105" rx="10" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7"/>' + q(x + 55, 288, 50) for x in (250, 390, 530)) + arrow(70, 420, 730, 420, 8) + big(110, 465, 'heaviest', 28) + big(690, 465, 'lightest', 28) + big(125, 375, 'rolling pin', 24) + big(725, 375, 'coin', 24)
save('setup.a1.1', 'Put them in a line', b, 'You find out what goes in between')
bowl = lambda lv, ins='': tank(140, 190, 520, 300, lv, ins, 90)
def grain(x, y, r): return el(x, y, 11, 5, '#ffffff', r)
def husk(x, y, r): return el(x, y, 11, 4, '#b98d57', r)
random.seed(2)
rice = ''.join(grain(random.randint(255, 545), 480 - random.randint(0, 30), random.randint(-40, 40)) for _ in range(70))
save('setup.a2.0', 'Swish the rice, then wait', bowl(250, rice) + ''.join(husk(x, 247, r) for x, r in ((215, 10), (265, -12), (520, 8), (575, -10))) + rect(375, 90, 54, 60, '#4caf7a', 6) + rect(382, 140, 40, 90, SKIN, 8) + rect(366, 215, 74, 70, SKIN, 18) + ''.join(rect(367 + k * 19, 265, 17, 62, SKIN, 8) for k in range(4)) + path('M300,345 Q400,395 500,345', w=6) + line([(484, 340), (502, 344), (494, 362)], 6) + big(100, 290, 'look here', 25) + arrow(95, 262, 195, 248, 5))
save('setup.a3.0', 'Press the apple down, then let go', tank(210, 230, 380, 300, 300, apple(400, 400, .9), over=finger(400, 345)) + arrow(560, 130, 560, 220, 9) + big(680, 180, 'one finger', 26))
save('setup.a3.1', 'Now the ball, with both hands', tank(210, 240, 380, 300, 310, ball(400, 385, 58), over=press(400, 385, 58)) + arrow(640, 130, 640, 225, 10) + big(640, 112, 'slowly', 26) + big(110, 150, 'keep your', 25) + big(110, 180, 'face back', 25))
helpers = lambda y: thermocol(110, y, .9) + apple(245, y - 8, .7) + g(''.join(rect(-50, -24 + k * 15, 100, 12, WOOD, 5) for k in range(4)), 385, y) + katori(535, y, .7) + g(circ(0, 0, 34, '#f0dca6') + circ(0, 0, 17, '#fff6e0'), 680, y)
save('setup.c1.0', 'The coin sinks', tank(280, 100, 240, 240, 160, flat(400, 332)) + helpers(440) + ''.join(big(x, 515, n, 24) for x, n in ((110, 'thermocol'), (245, 'apple'), (385, 'sticks'), (535, 'katori'), (680, 'tape'))), 'Which of these could hold it up?')
def mystery(cx, lv, n, w=150): return rect(cx - w / 2, lv - 26, w, 48, '#f4dfe6', 8) + big(cx, lv + 62, 'your idea', 26) + ''.join(flat(cx - (n - 1) * 24 + k * 48, lv - 28, 21) for k in range(n))
save('setup.c1.1', 'Count: 1, 2, 3 … 10', tank(190, 150, 420, 370, 260, mystery(400, 260, 1)) + big(690, 220, 'the coin', 26) + arrow(630, 218, 440, 226, 5), 'The coin has to stay on top')
save('setup.c1.2', 'Now with more coins', tank(40, 180, 340, 330, 280, mystery(210, 276, 2)) + tank(420, 180, 340, 330, 280, mystery(590, 280, 3, 170)) + big(210, 155, 'two', 28) + big(590, 155, 'three', 28), 'How many can it hold?')
TEN = [('rolling pin', lambda x, y: pin(x, y, .42, -10)), ('coin', lambda x, y: coin(x, y, 27)), ('ball', lambda x, y: ball(x, y, 30)), ('potato', lambda x, y: potato(x, y, .6)), ('spoon', lambda x, y: spoon(x - 12, y, .62, -20)), ('bottle cap', lambda x, y: cap(x, y, .8)), ('apple', lambda x, y: apple(x, y + 4, .55)), ('key', lambda x, y: key(x - 8, y, .75)), ('ice cube', lambda x, y: ice(x, y, .75)), ('candle', lambda x, y: candle(x, y + 6, .7))]
def ten(y, gap=125, x0=90, dx=155, names=True): return ''.join(f(x0 + (k % 5) * dx, y + (k // 5) * gap) + (big(x0 + (k % 5) * dx, y + 62 + (k // 5) * gap, n, 24) if names else '') for k, (n, f) in enumerate(TEN))
save('setup.e1.0', 'Ten things and half a bucket of water', tank(290, 85, 220, 210, 190) + ten(355, 128))
save('setup.e1.1', 'Guess, and say why', kid(210, 300, arms=((-130, 20), (130, 20))) + coin(70, 318, 28) + key(355, 322, .7) + rect(400, 100, 350, 180, '#fffdf5', 18) + big(575, 155, 'I think it will', 28) + big(575, 200, '…………, because', 28) + big(575, 245, '……………', 28) + poly([(402, 185), (290, 228), (402, 222)], '#fffdf5') + line([(402, 189), (402, 219)], 8, 'stroke="#fffdf5"'))
b = ''.join(tank(20 + k * 260, 210, 240, 300, 290, t, 18) for k, t in enumerate((rect(108, 262, 64, 56, '#f4dfe6', 8), rect(368, 440, 64, 56, '#f4dfe6', 8), '')))
b += finger(400, 436) + q(660, 420, 90) + big(140, 185, '1. put it in', 27) + big(660, 185, '3. let go', 27) + big(400, 155, '2. push it', 27) + big(400, 187, 'to the bottom', 27)
save('setup.e1.2', 'The same way with every thing', b + big(140, 400, 'the thing', 24) , 'Does it come up, or does it stay down?')
save('setup.e1.3', 'Two small ones', rect(50, 250, 290, 26, WOOD, 6) + potato(150, 215, .95) + bit(280, 236, 1.2) + big(195, 320, 'a grown-up cuts', 25) + big(195, 350, 'a tiny piece', 25) + match(190, 430, 1.4) + big(190, 480, 'a used matchstick', 25) + tank(430, 150, 320, 350, 250) + q(590, 410, 110))
tally = ''.join(line([(x, 0), (x, 70)], 7) for x in (0, 26, 52, 78)) + line([(-16, 58), (94, 12)], 7)
save('setup.e1.4', 'How many guesses were right?', rect(190, 120, 420, 380, '#fffdf5', 10) + big(400, 180, 'Right guesses', 32) + g(tally, 250, 240) + g(''.join(line([(x, 0), (x, 70)], 7) for x in (0, 26)), 420, 240) + big(400, 390, 'one line for', 26) + big(400, 424, 'every right guess', 26), 'These marks say 7. What do yours say?')
save('setup.e2.0', 'Put the whole orange in', tank(210, 290, 380, 240, 350) + orange(400, 190) + arrow(400, 262, 400, 335, 9, RED) + q(400, 480, 90))
save('setup.e2.1', 'Peel it, and feel the white side', el(400, 440, 270, 60, '#ffffff') + peeled(300, 350, 1.25) + path('M440,410 Q560,500 660,390 Q560,440 440,410Z', '#f28c28') + path('M440,410 Q560,440 660,390 Q560,400 440,410Z', '#fff3dc') + big(590, 290, 'soft and white', 26) + big(590, 320, 'on the inside', 26) + arrow(580, 335, 565, 400, 6))
save('setup.e2.2', 'Now try both of them', peeled(260, 180) + peelbit(540, 180, 1.1) + big(260, 110, 'the peeled orange', 26) + big(540, 110, 'the peel', 26) + tank(190, 300, 420, 240, 360) + arrow(260, 245, 320, 345, 8, RED) + arrow(540, 215, 480, 345, 8, RED) + q(400, 490, 90))
b = el(360, 360, 270, 66, '#ffffff') + ''.join(g(path('M-62,0 Q0,-70 62,0 Q0,24 -62,0Z', '#ffb95e') + path('M-50,-2 Q0,-50 50,-2', w=3, col='#fff6e0'), x, y, 1) for x, y in ((230, 345), (360, 330), (490, 345), (295, 385), (425, 385)))
save('setup.e2.3', 'Wash your hands, then share one', b + big(360, 480, 'a fresh orange', 27) + tank(660, 260, 120, 130, 290, peeled(720, 355, .55), 10) + big(718, 430, 'not this one', 24, RED), 'Don’t eat the one from the bucket')
board = lambda x, y, s=1: g(rect(0, 0, 260, 150, '#bfe3f5', 4) + rect(0, 150, 260, 150, '#d9bd8f', 4) + big(130, 52, 'FLOAT', 34) + big(130, 262, 'SINK', 34), x, y, s)
save('setup.g1.1', 'Where does the coconut go?', board(90, 120, 1.35) + card(510, 210, 150, 180, coconut(585, 285, .8) + big(585, 372, 'a coconut', 24)) + arrow(500, 250, 380, 215, 7, RED) + arrow(500, 350, 380, 425, 7, RED), 'Say why before you turn the card over')
b = ''.join(card(x, 180, 104, 170, big(x + 52, 285, '?', 70, RED)) for x in (28, 156, 284, 412, 540, 668))
save('setup.g1.2', 'Put all the SINK cards in a row', b + big(400, 430, 'What is each one made of?', 30), 'Are many of them made of the same thing?')
save('setup.g2.2', 'Which card tricked you?', kid(200, 300, arms=((-80, 90), (80, 90))) + ''.join(card(x, y, 130, 160, big(x + 65, y + 105, '?', 80, RED)) for x, y in ((370, 190), (520, 190), (670, 190)) if x < 660) , 'Say why the card is right')
# ================= what you need =================
save('flow.a1', 'Five things to hold', pin(210, 200, 1, -8) + potato(500, 200, 1.1) + apple(660, 200, 1) + spoon(270, 400, 1.2) + coin(560, 400, 40) + ''.join(big(x, y, n, 26) for x, y, n in ((210, 285, 'rolling pin'), (500, 285, 'potato'), (660, 295, 'apple'), (290, 470, 'steel spoon'), (560, 480, 'one-rupee coin'))))
random.seed(5)
lens = circ(130, 410, 48, '#e4f4fb') + line([(165, 445), (215, 495)], 16)
save('flow.a2', 'What you need', tank(60, 120, 260, 160, 170, '', 50) + big(190, 325, 'a bowl of water', 26) + ''.join(grain(random.randint(440, 600), random.randint(160, 250), random.randint(-60, 60)) for _ in range(60)) + big(520, 325, 'a handful of rice', 26) + lens + big(160, 545, 'a magnifying glass', 25) + el(470, 430, 120, 42, '#ffffff') + big(470, 520, 'a white plate', 26) + spoon(660, 430, .9, -70) + big(690, 540, 'a spoon', 26))
save('flow.a3', 'What you need', tank(70, 130, 280, 300, 200) + big(210, 480, 'a bucket of water', 26) + ball(470, 220, 62) + big(470, 325, 'a small ball', 26) + apple(670, 225, 1) + big(670, 325, 'an apple', 26) + rect(440, 390, 260, 80, '#f4a6b8', 8) + line([(440, 410), (700, 410)], 4, 'stroke="#ffffff"') + big(570, 510, 'a towel', 26))
save('flow.c1', 'Can you make the coin stay on top?', coin(400, 150, 44) + tank(270, 230, 260, 170, 280) + helpers(480) + ''.join(big(x, 552, n, 24) for x, n in ((110, 'thermocol'), (245, 'apple'), (385, 'sticks'), (535, 'katori'), (680, 'tape'))))
save('flow.e1', 'What will each one do?', ten(150, 110, names=False) + tank(260, 350, 280, 200, 410) + q(400, 515, 90))
save('flow.e2', 'What you need', orange(140, 190, 1.1) + orange(300, 190, 1.1) + big(220, 300, 'two oranges', 26) + tank(450, 120, 290, 160, 170, '', 40) + big(595, 325, 'a bowl of water', 26) + el(220, 430, 130, 44, '#ffffff') + big(220, 520, 'a plate', 26) + rect(470, 385, 250, 85, '#f4a6b8', 8) + line([(470, 405), (720, 405)], 4, 'stroke="#ffffff"') + big(595, 520, 'a towel', 26))
save('flow.g1', 'Guess, say why, then turn it over', board(70, 110, 1.35) + ''.join(g(card(-70, -95, 140, 190, d), x, y, 1, r) for x, y, r, d in ((560, 230, -8, pin(0, 0, .4)), (690, 300, 7, coin(0, 0, 36)), (560, 430, 5, potato(0, 0, .85)))))
save('flow.g2', 'Listen, then move', g(kid(0, 0, arms=((-60, -150), (60, -150))), 220, 300) + big(220, 560, 'float: stand tall', 27) + g(rect(-44, 50, 36, 50, '#39456b', 10) + rect(8, 50, 36, 50, '#39456b', 10) + rect(-42, -14, 84, 90, '#e8743b', 18) + circ(0, -58, 44, SKIN) + path('M-45,-62 Q-44,-108 0,-108 Q44,-108 45,-62 Q0,-90 -45,-62Z', '#2a2230') + f'<circle cx="-15" cy="-52" r="5" fill="{INK}"/><circle cx="15" cy="-52" r="5" fill="{INK}"/>', 580, 420) + big(580, 560, 'sink: crouch low', 27))
# ================= two game cards =================
save('card.ball', '', ball(400, 300, 170))
save('card.cap', '', g(path('M-150,-50 L-150,46 A150,50 0 0 0 150,46 L150,-50Z', '#3f83c8') + ''.join(thin([(k, -20), (k, 66)], 5) for k in range(-120, 121, 30)) + el(0, -50, 150, 50, '#6ba6e0') + el(0, -50, 118, 36, '#6ba6e0'), 400, 310, 1.3))

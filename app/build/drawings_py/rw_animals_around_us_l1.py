"""Drawings for sci.animals.animals-around-us.L1, written again in January 2027. Run: python3 rw_animals_around_us_l1.py <out folder>"""
import os, re, sys
OUT = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, ant, butterfly
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
from card_h366 import bird, crow, sparrow, cow, gecko, spider

RED, GREEN, CREAM, WALL, SKIN, NIGHT = '#d0342c', '#3c8c40', '#fbf3e0', '#f3e2c0', '#b9794a', '#2c3763'
pics = {}
def put(k, body, bg=CREAM): pics[k] = f'<rect width="800" height="600" fill="{bg}"/>' + body
def n(b): return f'<g class="nb">{b}</g>'
def fr(x, y, w, h, f): return rect(x, y, w, h, f, 16)
def go(x1, y1, x2, y2, col=RED, w=7):
    import math
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d: (x2 - 24 * math.cos(a + d), y2 - 24 * math.sin(a + d))
    return path(f'M{x1},{y1} L{x2 - 12 * math.cos(a)},{y2 - 12 * math.sin(a)}', 'none', w, col) + f'<polygon points="{x2},{y2} {q(.45)[0]},{q(.45)[1]} {q(-.45)[0]},{q(-.45)[1]}" fill="{col}"/>'
def tick(x, y): return path(f'M{x-22},{y} L{x-6},{y+18} L{x+24},{y-20}', 'none', 11, GREEN)
def cross(x, y): return path(f'M{x-18},{y-18} L{x+18},{y+18} M{x+18},{y-18} L{x-18},{y+18}', 'none', 11, RED)
def pigeon(): return bird('#9aa3b2', None, '#4d4660', '#7d8798') + el(72, -18, 30, 26, '#4f9a86', -30)
def moth(s=1): return poly([(0, -14), (-70, 20), (-54, 58), (0, 26)], '#cdb084') + poly([(0, -14), (70, 20), (54, 58), (0, 26)], '#cdb084') + el(0, 14, 13, 38, '#8a6a42') + line([(-5, -22), (-22, -48)]) + line([(5, -22), (22, -48)])
def snake(): return path('M-180,20 Q-120,-60 -60,10 T60,10 T160,-20', 'none', 40, INK) + path('M-180,20 Q-120,-60 -60,10 T60,10 T160,-20', 'none', 32, '#6fae4e') + el(176, -26, 36, 24, '#6fae4e', -12) + dot(186, -34, 5) + path('M210,-32 L234,-38', 'none', 4, RED)
def cat(): return path('M-80,60 Q-170,60 -150,-30', 'none', 18, '#e29a4a') + rect(40, 70, 28, 70, '#e29a4a', 12) + rect(-60, 70, 28, 70, '#e29a4a', 12) + el(0, 40, 95, 62, '#e29a4a') + poly([(62, -60), (68, -112), (98, -76)], '#e29a4a') + poly([(112, -76), (146, -108), (148, -56)], '#e29a4a') + circ(104, -30, 50, '#e29a4a') + dot(120, -38, 6) + dot(90, -38, 6) + poly([(100, -20), (112, -20), (106, -12)], '#f08ca0')
def who(shirt='#e0703a', girl=True, old=False, arms='down', mouth='smile'):
    """a person from the waist up: head at 0,0, body to y 210"""
    hair = '#9a9aa2' if old else '#241d2e'
    b = (el(0, 24, 74, 92, hair) if girl else '') + rect(-16, 52, 32, 40, SKIN, 6) + path('M-78,210 Q-82,92 -24,84 L24,84 Q82,92 78,210Z', shirt)
    b += circ(0, 0, 60, SKIN) + path('M-60,0 Q-62,-66 0,-66 Q62,-66 60,0 Q34,-34 0,-36 Q-34,-34 -60,0Z', hair) + dot(-20, 4, 6) + dot(20, 4, 6)
    b += path('M-18,26 Q0,42 18,26', 'none', 4) if mouth == 'smile' else el(0, 30, 13, 10, '#7a2530')
    if arms == 'down': b += path('M-66,120 Q-96,170 -84,210 M66,120 Q96,170 84,210', 'none', 5)
    return b
def arm(x1, y1, x2, y2, sleeve='#e0703a'):
    return path(f'M{x1},{y1} L{x2},{y2}', 'none', 30, INK) + path(f'M{x1},{y1} L{x2},{y2}', 'none', 23, SKIN) + path(f'M{x1},{y1} L{x1+(x2-x1)*.35},{y1+(y2-y1)*.35}', 'none', 30, sleeve) + circ(x2, y2, 18, SKIN)
def tube_light(x, y, w=260, on=True): return rect(x, y, w, 30, '#8f97a3', 6) + rect(x + 12, y + 6, w - 24, 20, '#fffbd6' if on else '#dfe3ea', 10)
def grass(x, y, w=120, h=70):
    return ''.join(path(f'M{x+i},{y} q{(-1)**k*10},{-h*.6} {(-1)**k*16},{-h+(k%3)*12}', 'none', 7, '#4f9a3c') for k, i in enumerate(range(0, w, 13)))
def sugar(x, y): return ''.join(rect(x + a, y + b, 11, 11, '#ffffff', 2) for a, b in ((0, 0), (14, 2), (28, 0), (42, 3), (7, -11), (21, -11), (35, -10), (20, -22)))
def web(x, y, s=1):
    """a web in the top right corner at x,y"""
    b = ''.join(f'<line x1="{x}" y1="{y}" x2="{x-a*s}" y2="{y+c*s}" stroke="#8a8a94" stroke-width="3"/>' for a, c in ((0, 180), (70, 165), (130, 130), (165, 70), (180, 0)))
    for r in (.3, .55, .8, 1): b += path('M' + ' L'.join(f'{x-a*s*r:.0f},{y+c*s*r:.0f}' for a, c in ((0, 180), (70, 165), (130, 130), (165, 70), (180, 0))), 'none', 3, '#8a8a94')
    return b
def plate(x, y, rx, ry): return el(x, y, rx, ry, '#c9d0da') + el(x, y - 3, rx * .84, ry * .8, '#e6eaf0')
def banana(x, y): return el(x, y, 40, 34, '#f4e3a1') + el(x, y, 30, 25, '#fbf3cf') + dot(x - 6, y, 3, '#9a7b3a') + dot(x + 7, y - 4, 3, '#9a7b3a') + dot(x + 2, y + 8, 3, '#9a7b3a')
def carrot(x, y): return rect(x - 46, y - 11, 92, 22, '#ef8a32', 9)
def chapati(x, y): return poly([(x - 42, y + 24), (x - 30, y - 28), (x + 34, y - 24), (x + 44, y + 22)], '#e3bf85') + dot(x - 10, y, 6, '#a9773c') + dot(x + 16, y + 6, 5, '#a9773c')
def curd(x, y): return path(f'M{x+30},{y} L{x+104},{y-26}', 'none', 13, INK) + path(f'M{x+30},{y} L{x+104},{y-26}', 'none', 7, '#b9c1cc') + el(x, y, 40, 25, '#b9c1cc') + el(x, y - 4, 31, 17, '#ffffff')
def puffed(x, y): return ''.join(el(x + a, y + b, 12, 8, '#fff8e6', r) for a, b, r in ((-26, 4, 20), (-6, -10, -30), (14, 6, 10), (32, -6, 50), (0, 14, 0), (-20, -16, 60)))
def grid(cells, w=250, h=270):
    """six boxes: (body, scale, colour, word)"""
    b = ''
    for i, (body, s, f, word) in enumerate(cells):
        x, y = 15 + i % 3 * 260, 20 + i // 3 * 290
        b += fr(x, y, w, h, f) + g(body, x + w / 2, y + 112, s) + big(x + w / 2, y + h - 18, word, 30)
    return b
def white(b): return re.sub(r'fill="(?!none)(#[0-9a-fA-F]{6})"', lambda m: m[0] if m[1].lower() in (INK.lower(), '#241d2e') else 'fill="#ffffff"', b)
_w = white
def white(b): return re.sub(r'#(d8b87a|6fae4e|c4a060)', '#ffffff', _w(b))
def paw(x, y, side=1, s=1):
    """a bird's foot print pointing right"""
    return g(path('M0,0 L44,0 M0,0 L36,-22 M0,0 L36,22 M0,0 L-18,0', 'none', 9, '#4a3324'), x, y, s)
def foot(x, y, side=1): return el(x, y, 30, 15, '#8a5a3a') + ''.join(dot(x + 36 + (3 - abs(k)) * 1, y + k * 6 * side, 5 - abs(k) * .5, '#8a5a3a') for k in (-2, -1, 0, 1, 2))
def table(y): return rect(-10, y, 820, 620 - y, '#c99a5e', 0)

# ---- opening
b = f'<rect width="800" height="600" fill="{NIGHT}"/>' + rect(40, 60, 720, 500, WALL, 4) + rect(40, 300, 720, 16, '#a9794a', 0) + rect(392, 316, 16, 244, '#a9794a', 0)
b += tube_light(250, 100, 280) + g(gecko(), 610, 190, .3, 180) + g(moth(), 300, 170, .4, 20) + g(moth(), 460, 180, .4, -25) + rect(90, 200, 150, 100, '#5a8fb0', 12) + rect(78, 232, 174, 50, '#4a7a98', 12)
b += big(620, 268, 'gecko', 28) + big(290, 510, 'ants', 28) + web(760, 316, .95) + g(spider(), 664, 392, .32) + big(574, 500, 'spider', 28)
b += rect(60, 400, 130, 120, '#9ab0a0', 4) + rect(52, 388, 146, 16, '#e8e2d4', 3) + path('M392,560 l-16,-22 l8,-16 l-14,-20', 'none', 7)
b += ''.join(g(ant(), 238 + 42 * k, 544, .11) for k in range(4)) + sugar(200, 548)
put('hook', b, NIGHT)

# ---- cards
b = fr(20, 20, 370, 560, '#dcefff') + fr(410, 20, 370, 560, '#e6f2d8')
b += circ(90, 90, 40, '#ffd34d') + ''.join(go(128 + i * 24, 118 - i * 20, 178 + i * 24, 214 - i * 20, '#e0a100', 6) for i in range(2))
b += rect(20, 470, 370, 110, '#a9794a', 12) + path('M220,470 L220,240', 'none', 14, '#4f9a3c') + ''.join(el(x, y, 62, 24, '#6fbf4a', r) for x, y, r in ((170, 300, 25), (272, 280, -25), (168, 390, 25), (274, 370, -25), (220, 228, 90)))
b += big(205, 535, 'makes its own food', 30, '#ffffff').replace('its own food', 'food in the leaves') + big(595, 535, 'has to eat', 30) + rect(410, 440, 370, 60, '#8ccf6a', 0) + g(cow(), 560, 300, .62) + grass(680, 450, 90, 80)
put('expl.0', b)
b = ''
fan = circ(0, 0, 24, '#8f97a3') + ''.join(g(el(70, 0, 52, 20, '#c9a46a'), 0, 0, 1, r) for r in (30, 150, 270)) + path('M0,-24 L0,-120', 'none', 9)
tree = rect(-16, 20, 32, 110, '#8a5a34', 4) + circ(-40, -20, 52, '#5fae4a') + circ(42, -20, 52, '#5fae4a') + circ(0, -62, 56, '#5fae4a')
for i, (a, s, w, ok) in enumerate(((ant(), .75, 'ant', 1), (cow(), .5, 'cow', 1), (g(tree, 0, -8), .78, 'tree', 0), (fan, .95, 'fan', 0))):
    x, y = 20 + i % 2 * 390, 20 + i // 2 * 285
    b += fr(x, y, 370, 270, '#e6f2d8' if ok else '#f7ddd6') + g(a, x + 150, y + 125, s) + big(x + 150, y + 248, w, 32) + (tick if ok else cross)(x + 320, y + 50)
put('expl.0.0', b)
def heart(x, y, s=1): return g(path('M0,26 C-46,-8 -26,-38 0,-14 C26,-38 46,-8 0,26Z', '#d0342c'), x, y, s)
b = fr(20, 20, 370, 560, '#dcefff') + fr(410, 20, 370, 560, '#dcefff')
b += g(who('#f3cfa8', True, arms=''), 205, 130, 1.25) + ''.join(rect(195, 246 + k * 21, 20, 15, '#ffffff', 5) for k in range(7)) + el(166, 300, 22, 44, '#f3a0a8', 8) + el(246, 300, 22, 44, '#f3a0a8', -8) + heart(220, 314, .85)
b += big(205, 545, 'you', 32) + big(595, 545, 'a cat', 32)
b += g(cat(), 590, 270, 1.15) + ''.join(el(520 + k * 21, 286 - (k if k < 4 else 8 - k) * 3, 9, 8, '#ffffff') for k in range(9)) + el(636, 330, 34, 20, '#f3a0a8') + heart(614, 342, .75)
b += big(700, 440, 'heart', 26, RED) + line([(690, 412), (628, 352)], 4, f'stroke="{RED}"') + big(465, 420, 'bones', 26) + line([(480, 392), (528, 296)], 4) + big(590, 480, 'lungs (one on each side)', 24) + line([(648, 456), (648, 350)], 4)
b += big(330, 455, 'heart', 27, RED) + line([(312, 430), (232, 322)], 4, f'stroke="{RED}"') + big(200, 455, 'bones', 27) + line([(204, 430), (205, 384)], 4) + big(78, 455, 'lungs', 27) + line([(84, 430), (160, 320)], 4)
put('expl.1.0', b)
grains = ''.join(el(a, c, 14, 9, '#d9a441', r) for a, c, r in ((-40, 0, 20), (-14, 10, -30), (12, -4, 40), (36, 8, 0), (-24, -18, 60), (24, -22, 10), (0, 26, 0)))
b = ''
for i, (fd, fs, fw, an, s, aw) in enumerate(((grass(-60, 40, 120, 80), 1, 'grass', cow(), .4, 'cow'), (grains, 1, 'grains', pigeon(), .48, 'pigeon'), (moth(), .8, 'moth', gecko(), .5, 'gecko'))):
    y = 15 + i * 193
    b += fr(20, y, 760, 182, ('#e6f2d8', '#dcefff', '#fbe7c0')[i]) + g(fd, 150, y + 72, fs) + big(150, y + 166, fw, 30) + go(270, y + 85, 400, y + 85) + g(an, 590, y + 78, s) + big(722, y + 166, aw, 30)
put('expl.2.0', b)
crumb = poly([(-30, 20), (-36, -12), (-4, -28), (30, -14), (34, 18)], '#d9a860') + dot(-8, 0, 4, '#8a5a34') + dot(12, 4, 4, '#8a5a34')
ban = path('M-60,-20 Q-20,50 62,10 Q30,10 0,-8 Q-30,-24 -44,-40Z', '#f6d03a')
egg = el(0, 0, 30, 38, '#fff8ea')
rice = ''.join(el(a, c, 13, 7, '#ffffff', r) for a, c, r in ((-30, 10, 0), (-10, 4, 30), (12, 10, -20), (30, 8, 10), (-18, -8, 50), (8, -10, 0), (-4, -22, -30), (22, -6, 60)))
beetle = el(0, 0, 34, 24, '#5a3a2a') + line([(-30, 0), (34, 0)], 3) + circ(-38, 0, 12, '#3a2a22') + ''.join(line([(x, 20 * sg), (x - 6, 38 * sg)]) for x in (-16, 4, 22) for sg in (-1, 1))
b = fr(20, 20, 340, 560, '#fbe7c0') + fr(380, 20, 400, 560, '#dcefff')
b += g(ant(), 190, 230, .8) + sugar(80, 420) + big(108, 480, 'sugar', 28) + g(crumb, 268, 412, 1) + big(268, 480, 'crumb', 28) + big(190, 550, 'ant', 32)
b += g(crow(), 590, 160, .72) + g(rice, 440, 360, 1.1) + big(440, 420, 'rice', 26) + g(ban, 560, 360, .9) + big(566, 420, 'banana', 26) + g(egg, 710, 352, 1) + big(710, 420, 'egg', 26) + g(beetle, 480, 470, 1) + big(594, 480, 'insect', 26) + big(700, 550, 'crow', 32)
put('expl.2.1', b)
# mouths
def pig_head(grain=True): return path('M-150,230 Q-120,80 -90,40 Q-90,-90 20,-90 Q120,-90 124,-10 Q120,60 60,90 Q90,160 100,230Z', '#8d97a8') + path('M-136,180 Q-110,100 -70,70 Q20,130 72,110 Q92,160 98,200Z', '#4f9a86') + poly([(118, -34), (226, -2), (112, 24)], '#5a5266') + line([(118, -4), (224, -2)], 4) + el(122, -32, 22, 14, '#f4f0e6') + circ(50, -24, 18, '#f0913a') + dot(50, -24, 9) + (el(238, -1, 20, 12, '#d9a441') if grain else '')
def cow_head(): return path('M-180,-150 Q-60,-190 20,-110 L170,-30 Q230,0 226,60 Q220,118 150,120 L-20,140 Q-130,140 -180,60Z', '#a8683c') + path('M150,-40 Q232,-4 226,60 Q220,118 150,120 Q120,40 150,-40Z', '#f0c8b8') + el(192, 14, 12, 8, '#7a4a3a') + circ(-20, -70, 15, '#ffffff') + dot(-18, -70, 9) + el(-170, -130, 60, 26, '#a8683c', -20) + path('M-110,-166 Q-120,-230 -70,-240 Q-90,-200 -74,-164Z', '#efe3c8')
def gecko_head(mothin=False):
    b = path('M-200,-80 Q-80,-110 60,-90 Q190,-70 236,-20 L60,20 L-60,30Z', '#d8b87a') + path('M-200,120 Q-60,130 40,110 Q170,100 210,76 L50,40 L-60,30Z', '#d8b87a') + '<polygon points="-197,-73 -50,20 -50,42 -197,114" fill="#d8b87a"/><polygon points="-196,-83 -40,24 -40,40 -196,125 -204,125 -204,-83" fill="#d8b87a"/>' + path('M-60,30 L60,20 L228,-16 L205,74 L50,42Z', '#e8939a')
    b += ''.join(poly([(x, y), (x + 13, y - 2.6), (x + 7, y + 15)], '#ffffff') for x, y in ((70 + 15 * k, 18 - 3.2 * k) for k in range(10))) + ''.join(poly([(x, y), (x + 13, y + 2.6), (x + 6, y - 14)], '#ffffff') for x, y in ((66 + 14 * k, 45 + 3 * k) for k in range(10)))
    return b + circ(60, -62, 26, '#f4e6b8') + el(60, -62, 5, 20, INK) + path('M-200,-80 L-200,120', 'none', 8, '#d8b87a')
def ant_head(): return path('M-180,10 Q-120,-90 0,-90 Q110,-70 110,10 Q110,90 0,100 Q-120,100 -180,10Z', '#8a4a2c') + el(-20, -30, 22, 28, INK) + path('M100,-36 Q190,-60 226,-4 Q170,-20 104,-4Z', '#5a2c18') + path('M100,52 Q190,80 226,14 Q170,34 104,22Z', '#5a2c18') + path('M50,-80 L120,-150 L220,-140', 'none', 9)
b = ''
for i, (a, s, w, f) in enumerate(((cow_head(), .5, 'cow', '#e6f2d8'), (gecko_head(), .58, 'gecko', '#fbe7c0'), (pig_head(False), .56, 'pigeon', '#dcefff'), (ant_head(), .6, 'ant', '#f7ddd6'))):
    x, y = 20 + i % 2 * 390, 20 + i // 2 * 285
    b += fr(x, y, 370, 270, f) + g(a, x + 175, y + (130 if i != 2 else 90), s) + big(x + 185, y + 254, w, 32)
put('expl.3', b)
put('expl.3.0', g(pig_head(), 330, 250, 1.35) + big(650, 180, 'beak', 34) + line([(640, 196), (580, 240)], 4) + big(680, 330, 'grain', 34) + line([(672, 300), (654, 264)], 4), '#dcefff')
def molars(x, y, k, w, up): return ''.join(rect(x + i * w, y, w - 3, 50, '#ffffff', 8) for i in range(k))
b = g(cow_head(), 330, 330, 1.6) + path('M210,350 L470,334 L500,470 L240,500Z', '#7a2530') + molars(226, 352, 4, 52, 1) + molars(246, 434, 4, 52, 0) + grass(250, 438, 190, 40)
b += big(150, 575, 'wide, flat back teeth', 30, INK, 'start') + line([(300, 545), (300, 486)], 4) + big(640, 90, 'grass', 32) + line([(620, 104), (440, 406)], 4)
put('expl.3.1', g(b.replace('y="575"', 'y="600"').replace('300,545', '300,572'), 0, -26), '#e6f2d8')
put('expl.3.2', g(gecko_head(), 330, 270, 1.5) + g(moth(), 560, 300, .95, 80) + big(250, 90, 'gecko', 34) + big(690, 480, 'moth', 34) + line([(676, 452), (584, 304)], 4) + big(300, 530, 'tiny, pointed teeth', 32) + line([(390, 500), (458, 340)], 4), '#fbe7c0')
# your teeth
b = el(400, 290, 340, 210, '#c8625c') + el(400, 290, 300, 172, '#7a2530') + path('M200,390 Q400,300 600,390 Q400,520 200,390Z', '#e88a92')
def smile(y, sg):
    o = ''
    for k, (w, h) in enumerate(((44, 56), (40, 52))):
        for s in (-1, 1):
            x = 400 + s * (k * 46 + 23 if k == 0 else 65) - w / 2; o += rect(x, y if sg > 0 else y - h, w, h, '#ffffff', 8)
    for s in (-1, 1):
        x = 400 + s * 106; yy = y + sg * 8; o += poly([(x - 18, yy), (x + 18, yy), (x + 12, yy + sg * 40), (x, yy + sg * 54), (x - 12, yy + sg * 40)], '#ffffff')
        for k, w in enumerate((56, 58)): o += rect(400 + s * (156 + k * 60) - w / 2, (y + sg * (20 + k * 26)) if sg > 0 else y - 46 - 20 - k * 26, w, 46, '#ffffff', 12)
    return o
b += smile(126, 1) + smile(456, -1)
put('expl.4', b + big(400, 50, 'thin front teeth', 32) + line([(400, 62), (400, 140)], 4) + big(130, 560, 'wide back teeth', 32, INK, 'start') + line([(180, 530), (186, 400)], 4))
guava = lambda x, y, r: circ(x, y, r, '#a9cf5a') + circ(x, y, r * .8, '#f7c4c0')
b = fr(20, 20, 370, 560, '#dcefff') + fr(410, 20, 370, 560, '#dcefff') + big(205, 70, 'bite', 36) + big(595, 70, 'chew', 36)
b += guava(240, 300, 105) + path('M110,110 L176,110 Q182,200 150,262 Q122,200 110,110Z', '#ffffff') + path('M110,490 L176,490 Q182,400 150,338 Q122,400 110,490Z', '#ffffff') + go(80, 150, 80, 250) + go(80, 450, 80, 350) + big(205, 555, 'front teeth', 30)
b += path('M490,110 L700,110 L704,216 Q690,246 664,224 Q640,206 616,226 Q596,246 572,226 Q548,206 524,228 Q500,246 486,216Z', '#ffffff') + path('M490,490 L700,490 L704,372 Q690,346 664,366 Q640,384 616,364 Q596,346 572,366 Q548,384 524,364 Q500,346 486,374Z', '#ffffff') + el(594, 296, 84, 44, '#f7c4c0') + go(446, 150, 446, 250) + go(446, 450, 446, 350) + big(595, 555, 'back teeth', 30)
put('expl.4.0', b)
b = path('M130,560 Q120,70 400,70 Q680,70 670,560 L560,560 Q570,200 400,200 Q230,200 240,560Z', '#e88a92')
FR, PT, BK = '#ffe08a', '#a9d3f2', '#b6e0a0'
b += ''.join(g(rect(-26, -20, 52, 40, FR, 8), x, y, 1, r) for x, y, r in ((312, 148, -24), (370, 128, -8), (430, 128, 8), (488, 148, 24))) + circ(252, 192, 28, PT) + circ(548, 192, 28, PT)
for s in (-1, 1):
    for y, h in ((280, 82), (392, 96)):
        cx = 400 + s * (192 if y == 280 else 212); b += rect(cx - 42, y - h / 2 + 10, 84, h, BK, 20) + ''.join(dot(cx + a, y + 10 + c, 5, '#6fa050') for a, c in ((-18, -18), (18, -18), (-18, 18), (18, 18)))
b += big(400, 40, '4 front teeth: thin, they bite', 29) + big(400, 270, '2 pointed', 29) + big(400, 304, 'teeth', 29) + line([(330, 256), (284, 210)], 4) + line([(470, 256), (516, 210)], 4) + big(400, 420, '4 back teeth:', 29) + big(400, 454, 'wide, they', 29) + big(400, 488, 'chew', 29) + line([(300, 412), (244, 400)], 4) + line([(500, 412), (556, 400)], 4)
put('expl.4.1', b)
# more mouths
fl = ''.join(el(0, -78, 42, 66, '#f48fb1', 0, '').replace('rotate(0 0 -78)', f'rotate({r})') for r in range(0, 360, 60)) + circ(0, 0, 34, '#ffd34d')
b = rect(0, 540, 800, 60, '#8ccf6a', 0) + path('M260,540 L260,420', 'none', 12, '#4f9a3c') + g(fl, 260, 380, 1.05)
b += g(path('M470,190 Q520,40 680,60 Q720,190 560,250Z', '#f28c28') + path('M490,240 Q600,250 640,350 Q540,400 470,290Z', '#f2a84a'), -26, 34) + g(el(0, 0, 90, 17, '#4a3324'), 470, 250, 1, 40) + circ(394, 190, 26, '#4a3324') + line([(384, 168), (340, 110)]) + line([(398, 166), (380, 96)]) + dot(386, 186, 5, '#ffffff') + path('M376,208 Q310,240 272,356', 'none', 7, RED)
b += big(170, 190, 'the tube', 32, RED) + line([(226, 200), (310, 252)], 4, f'stroke="{RED}"')
put('expl.5.0', b, '#dcefff')
b = path('M0,60 L420,60 Q560,70 560,190 Q550,240 470,250 L0,240Z', '#f0c8b8') + path('M0,560 L360,560 Q470,550 490,470 L420,420 L0,430Z', '#f0c8b8') + path('M0,240 L470,250 L420,420 L0,430Z', '#7a2530') + el(450, 244, 74, 26, '#d98a86') + path('M418,424 L470,440 Q484,370 470,318 Q440,350 418,424Z', '#ffffff') + el(420, 130, 18, 12, '#7a4a3a')
b += ''.join(path(f'M{476+(k%2)*6},{272+k*7} q90,{10+k*6} 150,{70+k*26}', 'none', 8, '#4f9a3c') for k in range(7))
b += big(660, 150, 'hard pad', 32) + line([(630, 168), (512, 236)], 4) + big(640, 560, 'bottom front tooth', 30) + line([(590, 530), (476, 420)], 4) + big(700, 300, 'grass', 32, GREEN) + big(150, 160, "cow's nose", 30)
put('expl.5.1', b, '#e6f2d8')
# homes
def ants_line(x, y, k, d, s=.16, rot=0): return ''.join(g(ant(), x + i * d, y, s, rot) for i in range(k))
b = rect(-10, 380, 820, 230, '#cfd6d6', 0) + path('M100,380 L92,340 L110,318 L96,290 L150,330 L140,352 L170,380Z', '#3a2a22')
b += ''.join(g(ant(), x, y, .26) for x, y in ((210, 430), (310, 446), (410, 450), (510, 446))) + g(sugar(0, 0), 610, 460, 1.7) + big(640, 540, 'spilt sugar', 32) + big(130, 250, 'crack', 32) + line([(130, 262), (124, 306)], 4) + big(360, 540, 'ants', 32)
b += rect(520, 60, 210, 200, '#9ab0a0', 6) + line([(625, 60), (625, 260)], 4) + dot(610, 160, 7) + dot(640, 160, 7)
put('expl.6', b, WALL); pics['expl.6.0'] = pics.pop('expl.6')
def cupboard(x, y, w, h): return rect(x, y, w, h, '#a9713c', 4) + line([(x + w / 2, y), (x + w / 2, y + h)], 4) + dot(x + w / 2 - 14, y + h / 2, 7) + dot(x + w / 2 + 14, y + h / 2, 7)
b = rect(0, 0, 400, 600, '#fbeecb', 0) + rect(400, 0, 400, 600, '#4a5585', 0) + big(200, 50, 'day', 36) + big(600, 50, 'night', 36, '#ffffff')
b += rect(232, 210, 62, 330, '#6b5a48', 0) + g(gecko(), 262, 350, .34, -90) + cupboard(40, 200, 200, 340) + big(200, 582, 'behind the cupboard', 29) + line([(360, 250), (284, 300)], 4) + big(345, 236, 'gecko', 28)
b += el(600, 200, 190, 90, '#8d93a8').replace('class="o"', 'opacity=".5"') + tube_light(460, 120, 280) + g(gecko(), 640, 330, .5, -90) + g(moth(), 500, 210, .5, 20) + g(moth(), 740, 240, .5, -30) + big(600, 582, 'near the light', 29, '#ffffff')
put('expl.6.2', b)
# moves
b = grid(((pigeon(), .5, '#dcefff', 'walk'), (path('M-210,112 Q-150,-60 -84,92', 'none', 9, RED) + g(sparrow(), 60, 0, .75), .55, '#fbe7c0', 'hop'),
          (el(0, 20, 110, 40, '#2a2d3a') + poly([(-90, 10), (-190, -10), (-180, 50), (-90, 40)], '#2a2d3a') + circ(110, 0, 40, '#2a2d3a') + poly([(144, -6), (196, 8), (144, 18)], '#4a4d57') + dot(120, -8, 7, '#ffffff') + poly([(-40, 0), (-110, -140), (60, -10)], '#3a3d4a') + poly([(20, 0), (20, -150), (80, 0)], '#3a3d4a'), .55, '#dcefff', 'fly'),
          (ant(), .6, '#f7ddd6', 'crawl'), (rect(-130, -170, 200, 350, '#e3c998', 0) + g(gecko(), -30, 0, .58, -90) + go(130, 120, 130, -120), .5, '#fbe7c0', 'climb'), (snake(), .52, '#e6f2d8', 'slither')))
put('expl.7', b.replace('#c9b08a', '#fbe7c0'))
b = fr(20, 20, 760, 270, '#f3e2c0') + fr(20, 310, 760, 270, '#f3e2c0') + big(400, 66, 'walk: the feet take turns', 32) + big(400, 356, 'hop: both feet together', 32)
b += ''.join(paw(80 + k * 102, 130 if k % 2 else 220, 1, 1.15) for k in range(7)) + ''.join(paw(120 + k * 190, y, 1, 1.15) for k in range(4) for y in (430, 510))
put('expl.7.0', b)
# gecko foot
b = ''.join(g(el(0, -120, 34, 92, '#e8cf9c') + ''.join(path(f'M-26,{-180+j*20} Q0,{-170+j*20} 26,{-180+j*20}', 'none', 4, '#a98a4a') for j in range(6)), 200, 330, 1, r) for r in (-84, -42, 0, 42, 84)).replace('scale(1)', 'scale(.82)') + rect(165, 330, 70, 220, '#e8cf9c', 30) + circ(200, 330, 54, '#e8cf9c')
b += circ(200, 200, 20, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED}"') + line([(221, 196), (432, 190)], 4, f'stroke="{RED}"') + circ(590, 290, 190, '#fffdf5')
b += '<clipPath id="cc"><circle cx="590" cy="290" r="187"/></clipPath><g clip-path="url(#cc)">' + rect(380, 380, 420, 120, '#b9c1c9', 0) + rect(380, 90, 420, 120, '#e8cf9c', 0) + ''.join(path(f'M{400+k*15},210 Q{394+k*15},300 {412+k*15},380', 'none', 4, '#8a6a32') for k in range(26)) + '</g>'
b += big(590, 180, 'toe', 30) + big(590, 428, 'wall', 30) + big(590, 530, 'tiny hairs, much bigger', 30) + big(590, 566, 'than they really are', 30) + big(390, 40, "a gecko's foot from below", 32)
put('expl.8.0', b)
b = rect(0, 0, 400, 600, '#6d7fb0', 0) + rect(0, 430, 400, 170, '#2a3a2a', 0) + rect(400, 0, 400, 600, NIGHT, 0) + big(200, 60, 'pale night sky', 30, '#ffffff')
mside = path('M-10,-8 L-50,-64 L30,-50Z', '#e0c89c') + el(0, 0, 48, 14, '#b08a58') + circ(48, -3, 12, '#b08a58') + line([(56, -12), (78, -30)], 4)
b += path('M40,300 L230,300', 'none', 6, '#ff7a6a') + g(mside, 290, 300, 1.3) + big(200, 530, 'flies straight', 30, '#ffffff')
b += circ(600, 300, 44, '#fff3a8') + ''.join(line([(600 + 58 * c, 300 + 58 * s), (600 + 82 * c, 300 + 82 * s)], 5, 'stroke="#fff3a8"') for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)))
b += f'<circle cx="600" cy="300" r="135" fill="none" stroke="#ff7a6a" stroke-width="6" stroke-dasharray="650 200" transform="rotate(20 600 300)"/>' + g(mside, 735, 300, 1, -90) + big(600, 60, 'lamp', 30, '#ffffff') + line([(600, 72), (600, 206)], 3, 'stroke="#ffffff"') + big(600, 530, 'flies round and round', 30, '#ffffff')
put('expl.9.0', b)
sq = path('M-40,30 Q-110,20 -110,-50 Q-100,-90 -66,-70 Q-70,-20 -20,0Z', '#b59a74') + el(0, 20, 56, 32, '#a5835a') + ''.join(path(f'M-40,{10+k*10} Q0,{k*10-4} 44,{12+k*8}', 'none', 4, '#f6ead0') for k in range(3)) + circ(60, -8, 26, '#a5835a') + circ(52, -34, 8, '#a5835a') + dot(68, -12, 5)
b = rect(0, 540, 800, 60, '#8ccf6a', 0) + path('M200,545 L190,160 L230,160 L240,545Z', '#8a5a34') + path('M220,360 L400,310', 'none', 20, '#8a5a34') + ''.join(circ(x, y, r, '#5fae4a') for x, y, r in ((110, 150, 70), (300, 150, 70), (200, 90, 74), (110, 250, 56)))
b += ''.join(line([(150 + k * 8, 96 - (k % 3) * 9), (240 + k * 6, 112 - (k % 4) * 10)], 5, 'stroke="#5a3a22"') for k in range(7)) + g(crow(), 210, 48, .24) + big(390, 60, "crow's nest", 29) + line([(312, 62), (276, 92)], 4)
b += circ(390, 278, 42, '#c9b06a') + ''.join(line([(356 + k * 12, 262 + k % 3 * 14), (384 + k * 7, 300 - k % 3 * 10)], 3, 'stroke="#8a7030"') for k in range(6)) + circ(400, 280, 13, '#3a2a22') + g(sq, 318, 308, .5) + big(390, 400, "squirrel's nest", 29) + line([(390, 374), (390, 326)], 4)
b += rect(570, 100, 240, 445, '#d9c4b4', 0) + rect(640, 180, 120, 150, '#8fc0e0', 4) + rect(540, 332, 270, 18, '#a89484', 2) + ''.join(line([(590 + k * 9, 330 - k % 3 * 4), (640 + k * 9, 328 - k % 2 * 6)], 4, 'stroke="#6b4a2a"') for k in range(5)) + el(620, 314, 13, 10, '#ffffff') + el(646, 314, 13, 10, '#ffffff') + g(pigeon(), 714, 300, .2) + big(670, 400, "pigeon's", 29) + big(670, 434, 'nest', 29)
put('expl.10.0', b, '#dcefff')
def marks(x, y, k, s=1): return ''.join(path(f'M{x+i*18*s},{y} l0,{40*s}', 'none', 6) for i in range(k))
pear = lambda x, y, s: g(path('M0,-40 Q22,-38 22,-10 Q46,10 40,34 Q20,54 0,48 Q-20,54 -40,34 Q-46,10 -22,-10 Q-22,-38 0,-40Z', '#cfd65a'), x, y, s)
slab = lambda x, y, w, f, e: rect(x - w / 2, y - w / 2, w, w, f, 6) + rect(x - w / 2, y - w / 2, w, w * .2, e, 4)
b = plate(200, 330, 180, 100) + slab(130, 320, 50, '#fbf0c8', '#d0342c') + slab(260, 340, 50, '#f4f6d6', '#b6c04a') + rect(430, 130, 320, 380, '#fffdf5', 6) + big(590, 190, 'how many chews?', 30) + big(460, 300, 'apple', 30, INK, 'start') + big(460, 420, 'pear', 30, INK, 'start') + marks(590, 268, 6) + marks(590, 388, 4)
put('expl.11', b + g(rect(-60, -9, 120, 18, '#ffd34d', 3) + poly([(-60, -9), (-86, 0), (-60, 9)], '#e8d0a8'), 740, 520, 1, 35))
b = fr(20, 20, 760, 270, '#f7ddd6') + fr(20, 310, 760, 270, '#e6f2d8') + plate(320, 158, 265, 114) + plate(320, 448, 265, 114)
b += slab(220, 142, 106, '#fbf0c8', '#d0342c') + slab(440, 160, 28, '#f4f6d6', '#b6c04a') + slab(220, 440, 56, '#fbf0c8', '#d0342c') + slab(440, 440, 56, '#f4f6d6', '#b6c04a')
b += big(220, 226, 'apple', 26) + big(440, 210, 'pear', 26) + big(220, 500, 'apple', 26) + big(440, 500, 'pear', 26) + cross(690, 110) + big(690, 190, 'not fair', 32) + tick(690, 400) + big(690, 480, 'fair', 32)
put('expl.11.0', b)
put('expl.12', tube_light(120, 110, 300) + g(gecko(), 300, 360, .8, -40) + g(moth(), 560, 190, .8, 30) + big(660, 400, '?', 150, RED), '#8d93b8')

# ---- games, experiment, activities
cards = lambda x, y, f='#fffdf5': rect(x, y, 110, 150, f, 8)
names = ['ant, crow, you', 'cow', 'gecko', 'crow']
b = rect(0, 0, 800, 600, '#e6cfa6', 0) + big(400, 56, 'the backs of the food cards', 32)
for k in range(8): b += cards(50 + k % 4 * 182, 90 + k // 4 * 180) + ''.join(line([(70 + k % 4 * 182, 130 + k // 4 * 180 + j * 28), (70 + k % 4 * 182 + (70 if j < 2 else 44), 130 + k // 4 * 180 + j * 28)], 6, 'stroke="#a8a0b0"') for j in range(3))
b += arm(560, 600, 480, 400, '#3f7fc0') + big(200, 540, '1, 2, 3 …', 40)
put('setup.g1.2', b)
b = rect(70, 60, 660, 480, '#fffdf5', 6) + line([(400, 60), (400, 540)], 6) + line([(70, 300), (730, 300)], 6)
for x, y, w, ks in ((70, 60, 'kitchen', 3), (400, 60, 'bedroom', 1), (70, 300, 'bathroom', 2), (400, 300, 'hall', 4)): b += big(x + 165, y + 50, w, 32) + ''.join(rect(x + 165 - ks * 39 + j * 78 + 5, y + 90, 68, 95, ('#dcefff', '#fbe7c0', '#e6f2d8', '#f7ddd6')[j], 8) for j in range(ks))
put('setup.g2.2', b)
b = rect(60, 30, 400, 440, '#8a97a8', 20) + rect(84, 54, 352, 392, '#dff0f8', 12) + g(who('#e0703a', True, mouth='none', arms=''), 260, 210, 1.15)
b = b.replace(f'<ellipse class="o" cx="0" cy="30" rx="13" ry="10" fill="#7a2530" transform="rotate(0 0 30)" />', el(0, 30, 27, 19, '#7a2530') + rect(-15, 14, 30, 9, '#ffffff', 2) + rect(-15, 38, 30, 8, '#ffffff', 2))
b += g(circ(0, 0, 62, '#241d2e') + el(0, 40, 74, 90, '#241d2e') + path('M-90,260 Q-94,110 0,104 Q94,110 90,260Z', '#e0703a'), 620, 330, 1.2) + big(260, 520, 'mirror', 32) + big(630, 150, 'open wide', 32)
put('setup.e1.0', b)
b = el(400, 320, 370, 230, '#c9d0da') + el(400, 316, 316, 190, '#e6eaf0') + banana(230, 250) + big(230, 318, 'banana', 27) + carrot(410, 210) + big(410, 258, 'carrot', 27) + chapati(590, 250) + big(590, 318, 'chapati', 27) + curd(290, 400) + big(300, 458, 'curd', 27) + puffed(500, 400) + big(500, 458, 'puffed rice', 27)
put('setup.e1.1', b)
def eat(l, r, cap):
    b = g(l, 200, 200, 1.25) + g(r, 600, 200, 1.25) + table(450) + arm(290, 420, 240, 262, l.count('#e0703a') and '#e0703a' or '#3f7fc0') + carrot(226, 242).replace('width="92"', 'width="46"')
    return b + poly([(480, 480), (700, 480), (740, 590), (440, 590)], '#fffdf5') + marks(520, 510, 6, 1.2) + arm(570, 430, 660, 520, r.count('#e0703a') and '#e0703a' or '#3f7fc0') + path('M655,530 L700,470', 'none', 11, '#e0a100') + plate(210, 520, 130, 42) + banana(160, 516).replace('<ellipse', '<ellipse') + curd(240, 516) + cap
CH, GR = who('#e0703a', True, arms=''), who('#3f7fc0', False, arms='')
put('setup.e1.2', eat(CH, GR, big(200, 46, 'you eat', 32) + big(600, 46, 'a grown-up counts', 32)))
put('setup.e1.3', eat(GR, CH, big(200, 46, 'a grown-up eats', 32) + big(600, 46, 'you count', 32)))
b = rect(50, 30, 700, 540, '#fffdf5', 6) + line([(50, 120), (750, 120)], 4) + line([(330, 30), (330, 570)], 4) + line([(540, 30), (540, 570)], 4) + big(190, 88, 'food', 30) + big(435, 70, 'my', 28) + big(435, 104, 'chews', 28) + big(645, 70, "grown-up's", 28) + big(645, 104, 'chews', 28)
for k, w in enumerate(('banana', 'carrot', 'chapati', 'curd', 'puffed rice')): b += big(80, 176 + k * 90, w, 30, INK, 'start') + (line([(50, 210 + k * 90), (750, 210 + k * 90)], 3) if k < 4 else '')
put('setup.e1.4', b, '#e6cfa6')
back = lambda f, girl: circ(0, 0, 60, '#241d2e') + (el(0, 40, 66, 84, '#241d2e') if girl else '') + path('M-84,240 Q-88,84 0,80 Q88,84 84,240Z', f) + (el(0, 50, 30, 70, '#241d2e') if girl else '')
glow = el(400, 190, 330, 140, '#8d93b8').replace('class="o"', 'opacity=".55"')
put('setup.a2.0', glow + tube_light(250, 130, 300) + rect(660, 250, 46, 66, '#f4efe2', 6) + rect(675, 268, 16, 30, '#c9c2b4', 3) + big(683, 348, 'switch', 27, '#ffffff') + g(back('#e0703a', True), 290, 400, 1) + g(back('#3f7fc0', False), 490, 370, 1.15) + rect(140, 520, 520, 100, '#8a4a3a', 20), '#4a5585')
put('setup.a2.1', g(gecko(), 380, 330, 1.05, -90) + circ(505, 200, 52, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED};stroke-width:8"') + big(640, 220, '?', 120, RED) + line([(560, 200), (600, 196)], 5, f'stroke="{RED}"'), WALL)
b = rect(0, 0, 800, 430, '#bfe0f4', 0) + rect(0, 400, 800, 200, '#d9c4a8', 0) + ''.join(rect(40 + k * 120, -10, 16, 412, '#6b7280', 0) for k in range(7)) + rect(-10, 180, 820, 16, '#6b7280', 0) + g(rice, 300, 490, 1.2) + g(rice, 440, 500, 1) + big(370, 570, 'a few grains of rice', 30) + big(640, 470, 'ledge', 30)
put('setup.a3.0', b)
b = fr(20, 20, 760, 270, '#f3e2c0') + fr(20, 310, 760, 270, '#f3e2c0') + big(400, 66, 'walk', 34) + big(400, 356, 'hop', 34)
b += ''.join(foot(90 + k * 105, 130 if k % 2 else 220, 1 if k % 2 else -1) for k in range(7)) + ''.join(foot(110 + k * 190, y, sg) for k in range(4) for y, sg in ((430, 1), (510, -1)))
put('setup.a3.1', b)
b = g(CH, 240, 200, 1.3) + arm(320, 430, 400, 280) + path('M400,330 L400,180', 'none', 13, '#c99a5e') + g(crow(), 402, 130, .4) + table(450) + g(back('#3f7fc0', False), 560, 500, .8) + g(back('#3c8c40', True), 700, 510, .8)
b += path('M500,60 L770,60 Q784,60 784,76 L784,210 Q784,226 770,226 L560,226 L470,200 L500,160 L486,140 L486,76 Q486,60 500,60Z', '#fffdf5') + big(636, 110, 'I eat …', 30) + big(636, 154, 'I live …', 30) + big(636, 198, 'I move …', 30)
put('setup.p1.1', b)
beast = el(0, 0, 100, 48, '#ecd29a') + ''.join(rect(x, 34, 14, 62, '#7ab0d8', 2) for x in (-70, -34, 20, 56)) + circ(112, -26, 38, '#ecd29a') + dot(122, -36, 6) + path('M146,-16 L196,-4', 'none', 9, '#e88a92') + path('M-96,-6 Q-150,-20 -140,-70', 'none', 18, '#ecd29a')
b = g(CH, 220, 190, 1.25) + table(430) + arm(300, 400, 360, 330) + g(beast, 410, 280, .8) + g(back('#3f7fc0', False), 560, 480, .85) + g(back('#3c8c40', True), 710, 490, .85) + big(560, 390, '?', 64, RED) + big(710, 400, '?', 64, RED)
put('setup.c1.2', b)
b = el(170, 190, 110, 76, '#ecd29a') + big(170, 300, 'dough', 30) + poly([(330, 110), (480, 96), (500, 250), (350, 262)], '#fffdf5') + big(420, 306, 'paper', 30) + ''.join(rect(570 + k * 46, 110, 30, 130, c, 5) + poly([(570 + k * 46, 110), (585 + k * 46, 78), (600 + k * 46, 110)], c) for k, c in enumerate(('#d0342c', '#3f7fc0', '#3c8c40', '#f2a516'))) + big(655, 290, 'crayons', 30)
b += path('M150,500 L290,380 M150,380 L290,500', 'none', 14, '#8f97a3') + circ(132, 516, 24, 'none') + circ(132, 364, 24, 'none') + big(210, 565, 'scissors', 30) + g(rice, 440, 440, 1.5) + big(440, 520, 'rice grains', 30) + ''.join(g(rect(-8, -60, 16, 120, '#7ab0d8', 2), 620 + k * 36, 440, 1, -12 + k * 9) for k in range(4)) + big(670, 555, 'paper strips', 30)
put('flow.c1', b)

# ---- worksheet pictures, to colour
spoon = el(-60, 0, 54, 34, '#ffffff') + rect(-10, -8, 170, 16, '#ffffff', 8)
stone = path('M-110,60 Q-130,-20 -50,-60 Q50,-90 100,-20 Q130,50 80,70Z', '#ffffff')
put('ws.ws-core.0', white(grid(((crow(), .5, '#ffffff', 'crow'), (ant(), .62, '#ffffff', 'ant'), (g(who(), 0, -40), .6, '#ffffff', 'girl'), (stone, .8, '#ffffff', 'stone'), (gecko(), .42, '#ffffff', 'gecko'), (spoon, .7, '#ffffff', 'spoon')))).replace('translate(660', 'translate(660'), '#ffffff')
m = el(400, 300, 360, 240, '#ffffff') + el(400, 300, 318, 200, '#ffffff') + path('M210,400 Q400,310 590,400 Q400,520 210,400Z', '#ffffff') + smile(112, 1) + smile(488, -1)
put('ws.ws-core.2', m, '#ffffff')
b = ''
for i, (a, s, w) in enumerate(((line([(-230, 152), (230, 152)]) + pigeon(), .55, 'pigeon'), (line([(-230, 152), (230, 152)]) + path('M-210,150 Q-150,-20 -90,130', 'none', 6) + g(sparrow(), 70, 50, .66), .55, 'sparrow'), (rect(-120, -190, 240, 360, '#ffffff', 0) + line([(-120, -130), (120, -130)], 3) + g(gecko(), 0, 20, .55, -90), .52, 'gecko on the wall'), (snake() + grass(-190, 90, 360, 50), .62, 'snake'))):
    x, y = 15 + i % 2 * 390, 15 + i // 2 * 290
    b += rect(x, y, 380, 280, '#ffffff', 14) + g(a, x + 190, y + 100, s) + big(x + 20, y + 222, w, 27, INK, 'start') + line([(x + 20, y + 264), (x + 350, y + 264)], 3)
put('ws.ws-core.6', white(b), '#ffffff')
b = rect(0, 0, 800, 420, WALL, 0) + g(who('#e0703a', True), 560, 220, 1) + rect(-10, 420, 820, 200, '#c99a5e', 0) + g(gecko(), 180, 130, .42, -30) + rect(70, 340, 100, 120, '#dff0f8', 10) + rect(62, 322, 116, 26, '#8a97a8', 6) + big(120, 410, 'sugar', 27) + ''.join(g(ant(), 250 + 90 * k, 510, .25) for k in range(3))
b += path('M680,430 L690,520 L750,520 L760,430Z', '#c9d0da') + el(720, 430, 40, 12, '#8f97a3')
put('ws.ws-core.7', b)

os.makedirs(OUT, exist_ok=True)
b = rect(-10, -10, 430, 520, '#f3e2c0', 0) + rect(420, -10, 400, 520, '#e8d2aa', 0) + rect(-10, 510, 820, 100, '#b58e5e', 0)
b += rect(70, 18, 660, 58, '#fffdf5', 10) + big(400, 58, 'a corner you can reach without climbing', 32)
b += rect(212, 480, 30, 80, '#3a4a78', 6) + rect(268, 480, 30, 80, '#3a4a78', 6) + el(222, 564, 30, 12, INK) + el(290, 564, 30, 12, INK) + g(who('#3c9a6a', True, arms=''), 255, 300, .95)
b += rect(366, 230, 108, 140, '#fffdf5', 8) + g(spider(), 420, 292, .3) + big(420, 356, 'Spider', 24) + arm(308, 406, 366, 332, '#3c9a6a')
b += path('M600,400 L570,560 L760,560 L730,400Z', '#5b3f86') + g(who('#7a4fa0', True, arms=''), 665, 210, 1.05) + rect(600, 350, 130, 120, '#fffdf5', 8) + big(665, 388, 'Why:', 26) + ''.join(line([(618, y), (712 if y < 440 else 680, y)], 5, 'stroke="#a8a0b0"') for y in (408, 428, 448)) + arm(594, 350, 606, 420, '#7a4fa0') + arm(736, 350, 724, 420, '#7a4fa0')
put('setup.g2.1', b + big(665, 589, 'reads the back', 26, '#fff'), '#f3e2c0')
# the card "Me, a human" in both games
put('card.human', g(who('#e0703a', True, arms='').replace(el(0, 24, 74, 92, '#241d2e'), ''), 400, 250, 1.75) + ''.join(el(400 + s * (112 + k * 3), 290 + k * 36, 21, 25, '#241d2e') for s in (-1, 1) for k in range(5)) + ''.join(rect(400 + s * 124 - 17, 456, 34, 18, RED, 6) + path(f'M{400 + s * 124 - 12},474 L{400 + s * 124 - 18},512 L{400 + s * 124 + 18},512 L{400 + s * 124 + 12},474Z', '#241d2e') for s in (-1, 1)), '#dcefff')
for k, v in pics.items(): open(os.path.join(OUT, k + '.svg'), 'w').write(wrap(v))
print(len(pics))

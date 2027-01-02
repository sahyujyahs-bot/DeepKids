"""Drawings for sci.animals.animals-around-us.L3: python3 rw_animals-around-us_l3.py <out>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, leaf, caterpillar
from l45_h4 import rect, path, dashed
from l5_two_strands import big
RED, BLUE, SKY, GRASS, NIGHT, SAND, SOIL, WOOD, SKIN = '#d93a2b', '#2f74c0', '#cfe8f5', '#bfe09a', '#2c2f5e', '#efe2c8', '#8a5a3a', '#8a5a33', '#a9693f'
out = {}
def put(k, b): out[k] = wrap(b)
def G(b, x, y, s=1, flip=False, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'
def bg(x, y, w, h, f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def arr(x1, y1, x2, y2, c=RED, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 3.2
    p = [(x2, y2)] + [(x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)) for d in (.5, -.5)]
    return f'<line x1="{x1}" y1="{y1}" x2="{x2 - h * .7 * math.cos(a):.1f}" y2="{y2 - h * .7 * math.sin(a):.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{c}"/>'
def sun(x, y, r, rays=True):
    b = ''.join(f'<line x1="{x + math.cos(a) * r * 1.25:.1f}" y1="{y + math.sin(a) * r * 1.25:.1f}" x2="{x + math.cos(a) * r * 1.6:.1f}" y2="{y + math.sin(a) * r * 1.6:.1f}" stroke="#f28c28" stroke-width="5" stroke-linecap="round"/>' for a in [i * math.pi / 5 for i in range(10)]) if rays else ''
    return b + circ(x, y, r, '#ffd23f')
def moon(x, y, r): return f'<path d="M{x},{y - r} A{r},{r} 0 1 0 {x + r},{y} A{r * .8},{r * .8} 0 0 1 {x},{y - r}Z" fill="#fff3c4"/>'
def stars(pts): return ''.join(dot(x, y, 3.5, '#ffe9a0') for x, y in pts)
# ---- animals: each about 160 wide, standing on y = 0, looking right
def bird(body, wing, head=None, beak='#3b3b46', neck=None, legs='#3b3b46', mouth=False, tail=None):
    b = line([(-4, -30), (-6, 0), (8, 0)], 4, f'stroke="{legs}"') + line([(16, -30), (14, 0), (28, 0)], 4, f'stroke="{legs}"')
    b += poly([(-45, -62), (-100, -38), (-94, -62), (-40, -76)], tail or wing) + el(0, -58, 54, 32, body, -14)
    if neck: b += el(38, -80, 25, 21, neck, -40)
    b += circ(54, -98, 22, head or body)
    b += (poly([(72, -108), (106, -112), (76, -98)], beak) + poly([(74, -94), (100, -82), (70, -86)], beak)) if mouth else poly([(74, -106), (106, -95), (73, -89)], beak)
    return b + el(-10, -60, 38, 18, wing, -10) + dot(60, -103, 5, '#fff') + dot(61, -103, 3)
crow = lambda m=False: bird('#34343f', '#1f1f28', '#1f1f28', neck='#8d8a92', mouth=m)
pigeon = lambda: bird('#9aa3b2', '#6f7888', '#6f7888', neck='#4f9b86', beak='#8f8f98', legs='#d2605a')
sparrow = lambda: bird('#cbb192', '#8b5a33', '#9a6a44', beak='#3b3b46')
myna = lambda: bird('#6d4630', '#4a2f22', '#26222a', beak='#f0b429', legs='#f0b429')
tit = lambda: bird('#f5d547', '#6f8f5a', '#20222c', mouth=True) + el(58, -88, 11, 8, '#fff')
def sleepbird(): return el(0, -34, 50, 30, '#34343f', -6) + poly([(-42, -38), (-98, -20), (-90, -44)], '#1f1f28') + circ(30, -58, 21, '#1f1f28') + el(-4, -34, 34, 16, '#1f1f28', -8) + path('M32,-58 q7,6 14,0', w=3, col='#fff')
def squirrel(c='#9a8a78', cr='#f2e6cf', tc='#7d6f60', stripes=True):
    b = path('M-52,-22 C-130,-10 -140,-95 -92,-130 C-70,-140 -66,-112 -84,-96 C-104,-70 -84,-50 -50,-48Z', tc)
    b += el(0, -38, 58, 30, c, -6) + el(-32, -18, 24, 16, c) + line([(-36, -3), (-10, -3)], 7) + line([(34, -18), (38, -2), (50, -2)], 7)
    if stripes: b += ''.join(f'<path d="M-44,{-46 + i * 9} Q0,{-66 + i * 9} 40,{-52 + i * 9}" fill="none" stroke="{cr}" stroke-width="5"/>' for i in range(3))
    return b + circ(52, -74, 9, c) + el(62, -58, 25, 19, c, 12) + dot(70, -63, 4) + dot(86, -54, 4)
def gecko(c='#d9b98a'):
    b = ''
    for x, y in ((22, 1), (-26, 1)):
        for sg in (-1, 1): b += line([(x, sg * 10), (x + 12, sg * 34), (x + 30, sg * 42)], 8, f'stroke="{INK}"') + line([(x, sg * 10), (x + 12, sg * 34), (x + 30, sg * 42)], 4, f'stroke="{c}"')
    return b + path('M-40,-10 Q-100,-6 -140,22 Q-100,16 -40,12Z', c) + el(0, 0, 50, 17, c) + el(58, 0, 26, 17, c) + dot(66, -10, 4) + dot(66, 10, 4)
def batfly(): return path('M0,-8 C-40,-50 -90,-46 -130,-20 C-112,-14 -106,0 -104,14 C-84,2 -70,8 -62,22 C-46,8 -20,10 0,24 C20,10 46,8 62,22 C70,8 84,2 104,14 C106,0 112,-14 130,-20 C90,-46 40,-50 0,-8Z', '#5b4038') + el(0, 4, 15, 24, '#8a5a3a') + poly([(-13, -24), (-10, -40), (-2, -28)], '#8a5a3a') + poly([(13, -24), (10, -40), (2, -28)], '#8a5a3a') + circ(0, -20, 13, '#a86f45') + dot(-5, -22, 2.5) + dot(5, -22, 2.5)
def bathang(): return line([(-5, 0), (-5, 14)], 4) + line([(5, 0), (5, 14)], 4) + path('M0,10 C-34,20 -32,84 0,104 C32,84 34,20 0,10Z', '#5b4038') + el(0, 62, 11, 34, '#8a5a3a') + circ(0, 106, 13, '#a86f45') + poly([(-12, 112), (-12, 128), (-3, 118)], '#8a5a3a') + poly([(12, 112), (12, 128), (3, 118)], '#8a5a3a') + dot(-5, 108, 2.5) + dot(5, 108, 2.5)
def dog(c='#b9783f', up=False):
    b = ''.join(rect(x, -42, 13, 42, c, 5) for x in (-46, -26, 24, 42)) + path('M-52,-72 Q-88,-84 -84,-116', w=10) + path('M-52,-72 Q-88,-84 -84,-116', w=5, col=c) + el(0, -62, 62, 26, c)
    return b + G(circ(0, 0, 25, c) + el(28, 8, 20, 12, c) + dot(44, 3, 6) + dot(10, -6, 4) + el(-14, 2, 10, 20, '#7d4d28', 15), 66, -96, 1, rot=-35 if up else 0)
def dogsleep(c='#b9783f'): return el(0, -24, 70, 24, c) + el(66, -18, 28, 17, c) + el(56, -20, 9, 16, '#7d4d28', 30) + path('M70,-22 q7,5 14,0', w=3) + dot(93, -17, 5) + path('M-66,-16 Q-92,-4 -60,-4', w=9) + line([(20, -3), (62, -3)], 9, f'stroke="{INK}"')
def chital():
    b = ''.join(line([(x, -60), (x + d, 0)], 9) + line([(x, -60), (x + d, -4)], 4, 'stroke="#c27a3f"') for x, d in ((-46, -4), (-32, 4), (32, -2), (46, 6)))
    b += el(0, -76, 60, 27, '#c27a3f') + poly([(40, -92), (62, -142), (84, -134), (62, -70)], '#c27a3f') + el(84, -144, 26, 13, '#c27a3f', 14) + el(62, -156, 7, 13, '#c27a3f', -30) + dot(86, -149, 3.5) + dot(108, -138, 4)
    b += ''.join(dot(x, y, 4, '#fff') for x, y in ((-40, -84), (-22, -90), (-4, -84), (14, -90), (30, -82), (-30, -72), (-10, -70), (10, -72)))
    return b + line([(70, -158), (58, -196), (70, -216)], 5) + line([(62, -182), (46, -196)], 5) + line([(78, -158), (90, -194), (82, -216)], 5) + line([(87, -184), (102, -198)], 5)
def mosq(): return el(-12, -12, 20, 6, '#e9f1f7', -35) + el(0, 0, 18, 5, '#5b5b66', 10) + dot(20, 2, 6) + line([(25, 3), (42, 10)], 2.5) + ''.join(line([(x, 2), (x - 8, 16), (x - 14, 28)], 2.5) for x in (-6, 4, 13))
def mothy(): return el(-15, -6, 19, 13, '#d9c9a3', -25) + el(15, -6, 19, 13, '#d9c9a3', 25) + el(0, 0, 5, 16, '#8a7350')
def ant(x, y, rot=0, s=1):
    b = ''.join(line([(px, 0), (px + dx, sg * 15)], 2.5) for px, dx in ((-3, -9), (2, 0), (7, 9)) for sg in (-1, 1)) + line([(18, -3), (28, -10)], 2.5) + line([(18, 3), (28, 10)], 2.5)
    return G(b + el(-15, 0, 11, 7, '#2b2530') + el(2, 0, 7, 4.5, '#2b2530') + circ(15, 0, 6, '#2b2530'), x, y, s, rot=rot)
def spider(s=1):
    b = ''.join(line([(sg * 8, y), (sg * 32, y - 18 + i * 9), (sg * 46, y + 8 + i * 9)], 3.5) for sg in (-1, 1) for i, y in enumerate((-8, -3, 2, 7)))
    return G(b + circ(0, 12, 16, '#6b4a3a') + circ(0, -8, 11, '#8a6350') + dot(-4, -12, 2.5, '#fff') + dot(4, -12, 2.5, '#fff'), 0, 0, s)
def rat(): return path('M-50,-14 C-90,-4 -100,-30 -128,-14', w=5, col='#c98f86') + path('M-56,-4 C-60,-50 20,-58 50,-30 L86,-12 Q84,-4 70,-4Z', '#8b8078') + circ(34, -42, 12, '#a99a92') + dot(56, -24, 4) + dot(85, -11, 4) + line([(-30, -2), (-8, -2)], 6) + line([(30, -2), (46, -2)], 6)
def cow(): return ''.join(rect(x, -46, 15, 46, '#f4efe6', 4) for x in (-60, -38, 30, 50)) + line([(-74, -84), (-92, -40)], 5) + el(0, -74, 78, 34, '#f4efe6') + el(-20, -82, 20, 14, '#a86f45') + el(26, -66, 16, 12, '#a86f45') + el(90, -102, 26, 22, '#f4efe6') + el(110, -92, 15, 12, '#e7b8a8') + path('M78,-122 Q70,-142 84,-146', w=6) + path('M98,-122 Q110,-142 96,-146', w=6) + el(66, -106, 15, 7, '#a86f45', 20) + dot(94, -106, 4) + path('M-26,-104 Q-10,-122 10,-106', '#f4efe6')
def egret(): return line([(-4, -46), (-4, 0), (10, 0)], 4) + line([(10, -46), (10, 0), (24, 0)], 4) + el(0, -62, 36, 20, '#fff', -12) + path('M22,-72 Q52,-88 34,-116', w=16) + path('M22,-72 Q52,-88 34,-116', w=9, col='#fff') + circ(36, -122, 13, '#fff') + poly([(46, -128), (78, -120), (46, -115)], '#f0b429') + dot(39, -125, 3)
def cat4(c, spots, stripe):  # tiger or leopard
    b = ''.join(rect(x, -40, 15, 40, c, 5) for x in (-54, -34, 28, 46)) + path('M-62,-70 Q-104,-70 -108,-108', w=13) + path('M-62,-70 Q-104,-70 -108,-108', w=7, col=c) + el(0, -62, 68, 26, c)
    b += circ(58, -100, 9, c) + circ(88, -100, 9, c) + circ(74, -82, 25, c) + el(88, -74, 13, 9, '#fff6e0') + dot(97, -78, 4) + dot(78, -88, 3.5)
    return b + (''.join(line([(x, -84), (x + 5, -62)], 5) for x in (-44, -24, -4, 16, 34)) if stripe else ''.join(dot(x, y, 5) for x, y in ((-46, -66), (-30, -76), (-28, -54), (-10, -66), (6, -76), (10, -54), (26, -66), (40, -74), (-54, -52))))
tiger, leopard = lambda: cat4('#f0913a', 0, 1), lambda: cat4('#e8bf62', 1, 0)
def langur(c='#b9b2a8', fl=0): return path('M-30,-8 Q-90,0 -84,60', w=12) + path('M-30,-8 Q-90,0 -84,60', w=6, col=c) + el(0, -58, 38, 56, c) + el(20, -14, 36, 15, c) + circ(20, -126, 31, '#d9d3c8') + el(28, -122, 20, 22, '#2f2a2c') + dot(23, -128, 4, '#f4c977') + dot(37, -128, 4, '#f4c977')
def goose(): return path('M-20,6 C-50,-60 -20,-90 10,-100 C14,-60 26,-30 30,0Z', '#b9bec6') + poly([(-58, 6), (-96, -4), (-92, 18)], '#5f6570') + el(0, 8, 62, 20, '#d9dce0') + path('M50,2 Q86,-4 108,-4', w=18) + path('M50,2 Q86,-4 108,-4', w=11, col='#8d9199') + el(118, -6, 18, 12, '#fff') + line([(108, -15), (112, -3)], 4) + line([(119, -17), (122, -5)], 4) + poly([(134, -10), (152, -3), (133, 1)], '#f0a229')
def eagle(): return path('M0,0 C-40,-46 -110,-44 -150,-14 L-128,-10 L-136,8 L-108,4 L-106,20 L-60,14 L-20,22 L-16,48 L16,48 L20,22 L60,14 L106,20 L108,4 L136,8 L128,-10 L150,-14 C110,-44 40,-46 0,0Z', '#7a4f2c') + circ(0, -12, 15, '#c79a5b') + poly([(-5, -24), (5, -24), (0, -38)], '#f0b429')
def eaglesit(): return path('M-20,-20 L-30,24 L-4,-4Z', '#5f3d22') + el(0, -42, 24, 40, '#7a4f2c') + circ(4, -88, 18, '#c79a5b') + poly([(20, -92), (36, -82), (19, -80)], '#f0b429') + path('M4,-90 q6,5 12,0', w=3)
def worm(x, y, s=1): return G(path('M-50,0 Q-25,-24 0,0 T50,0', w=17) + path('M-50,0 Q-25,-24 0,0 T50,0', w=11, col='#d98a7a'), x, y, s)
def bee(): return el(-6, -18, 15, 9, '#e9f1f7', -30) + el(10, -18, 15, 9, '#e9f1f7', 20) + el(0, 0, 24, 14, '#f6c744') + line([(-8, -12), (-8, 12)], 5) + line([(4, -13), (4, 13)], 5) + dot(18, -2, 3)
def kid(shirt='#f08c2e', girl=True, arm=None, s=1):  # bust, standing on y = 0
    b = (path('M-38,-118 Q-62,-90 -46,-66', w=13) if girl else '') + path('M-50,0 L-46,-52 Q0,-84 46,-52 L50,0Z', shirt) + rect(-10, -74, 20, 20, SKIN, 3)
    b += circ(0, -106, 36, SKIN) + path('M-37,-108 Q-34,-148 0,-146 Q34,-148 37,-108 Q18,-130 -37,-108Z', '#2b2530') + dot(-12, -106, 4) + dot(12, -106, 4) + path('M-10,-91 Q0,-82 10,-91', w=3.5)
    return b + (line([(36, -42)] + arm, 17) + line([(36, -42)] + arm, 10, f'stroke="{SKIN}"') if arm else '')
def tree(x, y, s=1, f='#5fae4a'): return G(path('M-16,0 L-11,-110 L11,-110 L16,0Z', WOOD) + circ(-46, -130, 44, f) + circ(46, -130, 44, f) + circ(0, -166, 52, f) + f'<circle cx="0" cy="-130" r="44" fill="{f}"/>', x, y, s)
def nest(x, y, s=1, eggs=0, chicks=0):
    b = ''.join(circ(-24 + i * 24, -14, 15, '#4a4650') + poly([(-31 + i * 24, -18), (-17 + i * 24, -18), (-24 + i * 24, -38)], '#e8786a') for i in range(chicks)) + ''.join(el(-16 + i * 32, -6, 13, 16, '#a9d3cf') for i in range(eggs))
    return G(b + path('M-60,-8 Q0,10 60,-8 Q46,42 0,42 Q-46,42 -60,-8Z', '#a8753f') + ''.join(line([(a, 2), (c, 30)], 3.5) for a, c in ((-44, -8), (-20, -34), (-4, 26), (16, -12), (40, 10))) + line([(-70, -2), (-40, 10)], 4) + line([(70, -4), (40, 8)], 4), x, y, s)
def tube(x, y, w=200): return rect(x, y, w, 20, '#fffbe0', 8) + rect(x - 12, y - 4, 14, 28, '#8d94a3', 3) + rect(x + w - 2, y - 4, 14, 28, '#8d94a3', 3)
def thermo(x, y, L=90, s=1, scr='?'):  # the tip is at x, y
    return G(rect(-3, -L, 6, L, '#c9ced6', 2) + rect(-26, -L - 92, 52, 96, '#2f9d94', 12) + rect(-19, -L - 82, 38, 32, '#dff3d8', 4), x, y, s) + (big(x, y + (-L - 59) * s, scr, 23) if scr else '')
def timer(x, y, t='5:00', w=130): return rect(x, y, w, 58, '#262838', 10) + big(x + w / 2, y + 40, t, 34, '#c8f27a')
def leafy(x, y, s=1): return ''.join(G(leaf(0, 0, 26, 12, r), x + dx * s, y + dy * s, s) for dx, dy, r in ((0, 0, 20), (-34, 10, -20), (30, 16, 40)))
def label(x, y, t, size=27, col=INK, a='middle'): return big(x, y, t, size, col, a)
def page(x, y, w, h): return rect(x, y, w, h, '#fffdf5', 8)
def hand(x, y, s=1, rot=0, flip=False): return G(rect(-16, -120, 32, 50, '#f08c2e', 6) + el(0, -58, 24, 26, SKIN) + rect(-8, -44, 16, 46, SKIN, 8) + path('M-20,-48 q-10,18 4,22', w=4) , x, y, s, flip, rot)
def three(k, ttl):
    b = label(400, 62, ttl, 32)
    for i, (t, c) in enumerate((('What I think', '#dbeafc'), ('What I saw', '#e2f3d3'), ('Why it happened', '#fde7c6'))):
        y = 92 + i * 164
        b += rect(190, y, 560, 138, c, 18) + label(216, y + 40, f'{i + 1}. {t}', 29, a='start') + ''.join(f'<line x1="216" y1="{y + 76 + j * 34}" x2="720" y2="{y + 76 + j * 34}" stroke="#9aa0b4" stroke-width="3"/>' for j in (0, 1))
    put(k, b + G(kid(), 92, 500, 1.25))
# ---- hook and cards
def strip3(k, parts):
    b = ''
    for i, (t, sub, f, body) in enumerate(parts):
        x = 20 + i * 257
        b += f'<svg x="{x}" y="20" width="246" height="480" viewBox="0 0 246 480">{f}{body}</svg>' + rect(x, 20, 246, 480, 'none', 10) + label(x + 123, 540, t, 28) + label(x + 123, 574, sub, 24, '#4d4660')
    put(k, b)
wall = lambda c='#e7cfa8': bg(0, 0, 246, 480, c)
strip3('hook', [('6 in the morning', 'crows are calling', bg(0, 0, 246, 480, '#ffd9a8') + bg(0, 380, 246, 100, SAND), sun(40, 372, 30, False) + bg(0, 380, 246, 100, SAND) + line([(0, 210), (246, 190)], 5) + G(crow(True), 90, 202, .85) + G(crow(True), 176, 110, .01) + tree(196, 400, .8)),
 ('3 in the afternoon', 'the dog is asleep', bg(0, 0, 246, 480, SKY) + bg(0, 380, 246, 100, SAND), sun(52, 62, 32) + el(135, 430, 112, 24, '#c9b489') + tree(176, 410, 1.15) + G(dogsleep(), 104, 444, .85)),
 ('9 at night', 'the gecko is out', bg(0, 0, 246, 480, '#4a4d7c'), tube(30, 90, 186) + el(123, 100, 118, 60, 'none" opacity="0') + G(gecko(), 120, 210, .85, rot=-50) + G(mothy(), 70, 150, .9) + G(mothy(), 190, 160, .8) + G(mothy(), 150, 52, .7))])
b = label(30, 50, 'You look once', 30, a='start') + rect(30, 70, 150, 150, SKY, 10) + G(rect(-52, -50, 76, 12, '#3b3b46', 6) + path('M-50,-38 L26,-38 L48,-80 L60,-80 L44,-14 L-44,-14Z', '#4a90d9') + circ(-34, -10, 14, '#3b3b46') + circ(44, -10, 14, '#3b3b46'), 104, 208, .9) + G(crow(), 90, 163, .62) + label(210, 130, 'Does the crow sit here', 30, a='start') + label(210, 168, 'every day? You can’t tell.', 30, a='start')
b += label(30, 290, 'You look every day for a week', 30, a='start')
for i in range(7):
    x = 30 + i * 107
    b += rect(x, 340, 98, 120, SKY, 8) + label(x + 49, 328, f'Day {i + 1}', 24) + G(rect(-52, -50, 76, 12, '#3b3b46', 6) + path('M-50,-38 L26,-38 L48,-80 L60,-80 L44,-14 L-44,-14Z', '#4a90d9') + circ(-34, -10, 14, '#3b3b46') + circ(44, -10, 14, '#3b3b46'), x + 48, 452, .68) + ('' if i == 3 else G(crow(), x + 38, 418, .48))
put('expl.0.0', b + label(400, 510, 'The crow came on 6 of the 7 days.', 30) + label(400, 550, 'So this is a habit.', 30))
strip3('expl.1', [('Day', 'diurnal animals', bg(0, 0, 246, 480, SKY) + bg(0, 350, 246, 130, GRASS), sun(60, 66, 34) + G(crow(), 110, 215, .8) + line([(0, 217), (246, 217)], 5) + G(squirrel(), 140, 420, .95) + label(190, 90, 'crow', 24) + label(125, 456, 'palm squirrel', 24)),
 ('Dawn and dusk', 'crepuscular animals', bg(0, 0, 246, 480, '#f7b77d') + bg(0, 350, 246, 130, '#93a86a'), sun(190, 350, 34, False) + bg(0, 350, 246, 130, '#93a86a') + G(mosq(), 70, 70, .9) + G(mosq(), 140, 50, .9) + G(mosq(), 120, 100, .9) + label(123, 160, 'mosquitoes', 24) + G(chital(), 110, 420, .95) + label(123, 456, 'chital', 24)),
 ('Night', 'nocturnal animals', bg(0, 0, 246, 480, NIGHT), moon(50, 50, 24) + stars([(110, 40), (200, 60), (225, 180), (30, 190)]) + G(batfly(), 125, 140, .8) + label(123, 210, 'fruit bat', 24, '#fff') + bg(0, 262, 246, 218, '#5d6195') + G(gecko(), 145, 350, .85, rot=-15) + label(123, 446, 'house gecko', 24, '#fff'))])
b = label(400, 48, 'When is each animal busiest?', 32)
X0, WD = 190, 570; H = lambda h: X0 + WD * h / 24
b += bg(X0, 80, WD, 400, '#3c4076') + bg(H(5.3), 80, H(6.5) - H(5.3), 400, '#f7b77d') + bg(H(6.5), 80, H(17.7) - H(6.5), 400, SKY) + bg(H(17.7), 80, H(19) - H(17.7), 400, '#f7b77d')
b += moon(H(2.5), 108, 15) + sun(H(12), 112, 15) + moon(H(21.5), 108, 15)
for y, n, an, sp in ((180, 'crow', G(crow(), 76, 168, .5), ((5.5, 11), (15, 18.5))), (310, 'chital', G(chital(), 70, 322, .42), ((5, 8.5), (16.5, 20))), (420, 'house gecko', G(gecko(), 90, 402, .5), ((0, 5), (19, 24)))):
    b += an + label(94, y + 40, n, 24) + ''.join(rect(H(a), y - 26, H(c) - H(a), 44, '#e8593b', 6) for a, c in sp)
for h, t in ((0, '12'), (6, '6'), (12, '12'), (18, '6'), (24, '12')): b += label(H(h), 512, t, 26)
b += label(H(0) + 16, 546, 'midnight', 23) + label(H(6), 546, 'morning', 23) + label(H(12), 546, 'noon', 23) + label(H(18), 546, 'evening', 23) + label(H(24) - 30, 546, 'midnight', 23) + rect(232, 563, 34, 22, '#e8593b', 4) + label(280, 582, 'busiest (rough times)', 24, a='start')
put('expl.1.0', b)
b = bg(0, 0, 800, 600, '#4a4d7c') + f'<ellipse cx="400" cy="110" rx="330" ry="130" fill="#8d8f9e" opacity=".55"/>' + tube(210, 90, 380) + G(gecko(), 430, 330, 1.9, rot=-28) + ''.join(G(mothy(), x, y, s) for x, y, s in ((170, 200, 1.5), (330, 165, 1.3), (560, 170, 1.5), (660, 90, 1.2), (480, 50, 1.2)))
put('expl.2', b + label(130, 90, 'tube light', 28, '#fff') + label(110, 260, 'moths', 28, '#fff') + label(640, 420, 'house gecko', 28, '#fff'))
b = bg(0, 0, 400, 600, SKY) + bg(400, 0, 400, 600, NIGHT) + bg(0, 520, 400, 80, GRASS) + bg(400, 520, 400, 80, '#4d6b4a') + sun(60, 60, 30) + moon(740, 60, 26) + stars([(450, 60), (560, 30), (650, 120), (480, 200)])
b += line([(0, 290), (230, 290)], 12, f'stroke="{WOOD}"') + leafy(60, 275) + leafy(190, 275) + G(bathang(), 122, 294, 1.25) + G(eagle(), 255, 135, .95) + label(300, 215, 'eagle hunts', 27) + label(240, 480, 'bat rests', 27)
b += G(batfly(), 600, 200, 1.05) + label(600, 270, 'bat flies to find fruit', 27, '#fff') + line([(520, 480), (800, 480)], 12, f'stroke="{WOOD}"') + G(eaglesit(), 640, 478, 1.1) + label(520, 430, 'eagle', 27, '#fff') + label(520, 460, 'sleeps', 27, '#fff') + label(200, 575, 'Day', 32) + label(600, 575, 'Night', 32, '#fff')
put('expl.2.0', b)
b = bg(0, 0, 800, 400, SKY) + bg(0, 400, 800, 200, '#b98a5a') + sun(130, 90, 46) + label(130, 200, 'noon', 28) + el(560, 402, 190, 16, '#8f6a42') + tree(590, 402, 1.55) + G(crow(True), 470, 404, .85) + label(255, 372, 'crow in the shade', 26)
b += path('M150,400 C190,470 200,500 300,500 C400,500 400,560 300,560 C160,560 130,480 110,400Z', '#5b3a24') + G(rat(), 310, 550, .9) + label(520, 530, 'rat in a cool burrow', 26, '#fff')
put('expl.2.1', b)
b = label(400, 50, 'A fruit fly in a box that is always dark', 32)
for i in range(3):
    y = 110 + i * 130
    b += label(90, y + 58, f'Day {i + 1}', 30) + rect(170, y, 590, 90, '#3a3c5e', 8)
    b += ''.join(rect(170 + 590 * (h + i * d) / 24, y + 18, 590 * 3 / 24, 54, '#f6c744', 6) for h, d in ((6, -.15), (17, -.15)))
b += label(175, 528, 'midnight', 24, a='start') + label(465, 528, 'noon', 24) + label(755, 528, 'midnight', 24, a='end') + rect(200, 550, 36, 26, '#f6c744', 4) + label(250, 572, 'awake and moving', 25, a='start') + rect(500, 550, 36, 26, '#3a3c5e', 4) + label(550, 572, 'mostly resting', 25, a='start')
put('expl.3.0', b)
def groom(): return bg(0, 0, 800, 600, '#d7ebd0') + rect(0, 440, 800, 160, '#c98a5a', 0) + ''.join(line([(x, 440), (x, 600)], 3) for x in (160, 420, 660)) + G(langur(), 500, 440, 1.75) + G(langur(), 260, 440, 1.75) + line([(300, 330), (370, 300), (432, 318)], 30) + line([(300, 330), (370, 300), (432, 318)], 21, 'stroke="#b9b2a8"') + ''.join(line([(430, 314 + i * 8), (452, 308 + i * 10)], 7) for i in range(3))
put('expl.4', groom() + label(200, 80, 'she picks out dirt', 28) + label(200, 114, 'and tiny insects', 28) + arr(260, 130, 424, 290) + label(620, 80, 'she gets clean', 28) + label(620, 114, 'and often rests', 28))
put('term.3', groom())
def preen(): return bg(0, 0, 800, 600, SKY) + line([(0, 480), (800, 460)], 22, f'stroke="{WOOD}"') + leafy(120, 462, 1.5) + leafy(700, 440, 1.5) + G(line([(-4, -30), (-6, 0), (8, 0)], 4) + line([(16, -30), (14, 0), (28, 0)], 4) + poly([(-45, -62), (-112, -34), (-104, -62), (-40, -76)], '#1f1f28') + el(0, -58, 54, 32, '#34343f', -14) + el(36, -80, 25, 24, '#8d8a92', -40) + poly([(6, -62), (70, -38), (86, -20), (-16, -30)], '#1f1f28') + circ(44, -98, 22, '#1f1f28') + poly([(52, -84), (70, -40), (34, -82)], '#3b3b46') + dot(50, -96, 5, '#fff') + dot(50, -95, 3), 390, 470, 2.7)
put('expl.4.0', preen() + label(600, 120, 'feather in her beak', 28) + arr(640, 135, 590, 340) + label(170, 180, 'oil comes from here', 28) + arr(170, 195, 262, 285))
put('term.4', preen())
b = bg(0, 0, 800, 600, SKY) + bg(0, 510, 800, 90, GRASS) + path('M470,520 L500,0 L610,0 L650,520Z', WOOD) + ''.join(line([(540 + i * 22, 60 + i * 90), (546 + i * 20, 130 + i * 90)], 4) for i in range(4)) + leafy(470, 50, 2) + leafy(660, 70, 2) + G(squirrel(), 540, 190, 1.15, rot=-80) + G(dog(up=True), 220, 530, 1.5)
put('expl.5.0', b + label(190, 300, 'The dog can’t climb.', 29) + label(270, 130, 'The squirrel is safe.', 29))
def hexes(cx, cy, r, n=((0, 0), (1, 0), (-1, 0), (.5, 1), (-.5, 1), (.5, -1), (-.5, -1))):
    return ''.join(poly([(round(cx + dx * r * 1.732 + r * math.sin(a), 1), round(cy + dy * r * 1.5 + r * math.cos(a), 1)) for a in [k * math.pi / 3 for k in range(6)]], '#f6c744') for dx, dy in n)
def web(cx, cy, r): return ''.join(line([(cx, cy), (round(cx + r * math.cos(a)), round(cy + r * math.sin(a)))], 2.5) for a in [k * math.pi / 4 for k in range(8)]) + ''.join(f'<polygon points="{" ".join(f"{cx + r * q * math.cos(k * math.pi / 4):.0f},{cy + r * q * math.sin(k * math.pi / 4):.0f}" for k in range(8))}" fill="none" stroke="{INK}" stroke-width="2.5"/>' for q in (.3, .6, .9))
def baya(x, y, s): return G(line([(0, -96), (0, -70)], 8) + path('M0,-80 C-44,-50 -52,20 -30,40 C-20,50 -20,60 -18,84 L10,84 C12,54 46,46 42,0 C40,-40 20,-64 0,-80Z', '#c9a94a') + ''.join(path(f'M{-30},{-20 + i * 18} Q0,{-6 + i * 18} 34,{-24 + i * 18}', w=2.5) for i in range(4)), x, y, s)
def mound(x, y, s): return G(path('M-80,0 Q-60,-50 -50,-90 Q-44,-130 -24,-120 Q-10,-170 8,-130 Q30,-140 36,-90 Q56,-40 80,0Z', '#b9683f') + line([(-30, -100), (-40, -20)], 3) + line([(4, -120), (2, -20)], 3) + line([(28, -90), (42, -20)], 3), x, y, s)
cells = [('crow’s nest', 'sticks and wire', nest(0, 0, 1.15, 2) + line([(-110, 50), (110, 44)], 12, f'stroke="{WOOD}"') + path('M-20,20 q30,26 62,-6', w=4, col=RED)), ('weaver’s nest', 'strips of grass', baya(0, 0, .9)), ('beehive', 'wax', hexes(0, 0, 27) + G(bee(), 30, -38, .9)), ('termite mound', 'soil and spit', mound(0, 74, 1)), ('spider’s web', 'silk', web(0, 0, 76) + spider(.8)), ('owl', 'an old tree hole', rect(-52, -84, 104, 168, WOOD, 4) + el(0, 0, 32, 46, '#3a2418') + el(0, 14, 24, 30, '#b9935f') + circ(-10, -4, 10, '#ffe08a') + circ(10, -4, 10, '#ffe08a') + dot(-10, -4, 4) + dot(10, -4, 4) + poly([(-4, 8), (4, 8), (0, 17)], '#f0a229'))]
b = ''
for i, (n, m, body) in enumerate(cells):
    x, y = 20 + (i % 3) * 257, 18 + (i // 3) * 288
    b += rect(x, y, 246, 276, '#e9f4e4' if i % 2 else '#dcecf7', 10) + G(body, x + 123, y + 104, 1) + label(x + 123, y + 228, n, 27) + label(x + 123, y + 260, m, 24, '#8a3f1e')
put('expl.6', b)
b = bg(0, 0, 800, 170, SKY) + bg(0, 170, 800, 430, '#b07a4c') + bg(0, 165, 800, 16, '#7fae55') + path('M110,168 C130,260 190,300 250,310 C330,320 380,350 370,400 C350,460 200,450 180,390 C170,350 150,330 120,300 C80,260 70,220 64,168Z', '#5b3a24') + G(rat(), 282, 425, 1)
b += line([(600, 168), (600, 60)], 9, 'stroke="#4f8a3c"') + leaf(560, 110, 40, 16, 25) + leaf(640, 90, 40, 16, -25) + leaf(600, 46, 34, 15, 90) + ''.join(line([(600, 176), (600 + d, 300)], 4, 'stroke="#e6cfa4"') for d in (-60, -24, 20, 60)) + path('M690,172 C680,300 560,330 520,420 C500,480 560,520 620,500', w=26, col='#5b3a24') + worm(600, 502, .8)
put('expl.6.1', b + label(270, 510, 'rat in a burrow', 28, '#fff') + label(400, 145, 'top of the ground', 24) + label(590, 560, 'earthworm in a tunnel', 28, '#fff'))
def moundcut(k, day):
    b = bg(0, 0, 800, 600, SKY if day else NIGHT) + bg(0, 480, 800, 120, '#9a6a44') + (sun(90, 90, 42) if day else moon(90, 80, 34) + stars([(180, 50), (700, 70), (640, 200), (60, 250)]))
    c = INK if day else '#fff'
    b += path('M170,484 Q230,330 270,190 Q320,70 400,62 Q480,70 530,190 Q570,330 630,484Z', '#c17a4c') + path('M235,484 Q280,330 306,220 Q330,130 372,124 L372,440 Q372,484 320,484Z', '#e9c9a0') + path('M565,484 Q520,330 494,220 Q470,130 428,124 L428,440 Q428,484 480,484Z', '#e9c9a0')
    b = b.replace('</path>', '') + path('M232,484 Q280,320 306,216 Q336,118 400,112 Q464,118 494,216 Q520,320 568,484 L520,484 Q478,330 456,240 Q440,176 440,200 L440,484 L360,484 L360,200 Q360,176 344,240 Q322,330 280,484Z', '#f4dfc0')
    u, d = (RED, BLUE)
    if day: b += arr(272, 440, 318, 250, u, 9) + arr(528, 440, 482, 250, u, 9) + arr(400, 200, 400, 440, d, 9)
    else: b += arr(318, 250, 272, 440, d, 9) + arr(482, 250, 528, 440, d, 9) + arr(400, 440, 400, 200, u, 9)
    b += label(400, 40, 'Day' if day else 'Night', 34, c) + label(680, 300, 'outer parts:', 26, c) + label(680, 332, 'warmer' if day else 'cooler', 26, c) + label(120, 300, 'middle:', 26, c) + label(120, 332, 'cooler' if day else 'warmer', 26, c) + dashed([(165, 308), (385, 308)], c) + dashed([(600, 318), (522, 318)], c)
    put(k, b + arr(220, 560, 280, 560, RED, 8) + label(300, 569, 'warm air goes up', 24, '#fff', 'start') + arr(530, 560, 590, 560, '#9fd0ff', 8) + label(606, 569, 'air comes down', 24, '#fff', 'start'))
moundcut('expl.7.0', True); moundcut('expl.7.1', False)
b = bg(0, 0, 800, 600, SKY) + path('M200,300 L230,580 L570,580 L600,300Z', '#c96a3c') + path('M222,316 L246,562 L554,562 L578,316Z', '#7d5235') + line([(400, 316), (400, 110)], 12, 'stroke="#5a7d3c"') + line([(400, 250), (300, 170)], 8, 'stroke="#5a7d3c"') + line([(400, 220), (500, 130)], 8, 'stroke="#5a7d3c"')
b += ''.join(leaf(x, y, 40, 20, r, '#6aa84f') for x, y, r in ((350, 240, 30), (290, 190, 30), (320, 130, -50), (440, 250, -30), (500, 190, 30), (360, 90, -80), (540, 130, -10))) + ''.join(dot(x, y, 8, '#8e6bb8') for x, y in ((400, 104), (394, 84), (406, 66), (398, 48), (502, 116), (506, 98), (300, 156), (296, 138)))
b += caterpillar(288, 172, .55) + line([(440, 190), (470, 156)], 2) + G(spider(.5), 452, 176, 1) + G(bee(), 590, 70, 1.3) + ''.join(line([(400, 322), (400 + d, 440)], 4, 'stroke="#e6cfa4"') for d in (-70, -25, 30, 75)) + worm(330, 500, .9) + ant(470, 490, 20, 1.3) + ant(510, 510, 20, 1.3)
b += label(130, 180, 'caterpillar', 26) + label(660, 200, 'spider', 26) + dashed([(612, 192), (480, 180)]) + label(680, 78, 'bee', 26) + label(100, 480, 'earthworm', 26) + dashed([(170, 480), (276, 494)]) + label(690, 500, 'ants', 26) + dashed([(660, 494), (536, 504)]) + label(110, 60, 'on', 30, RED) + label(110, 94, 'the plant', 30, RED) + label(690, 130, 'around it', 30, RED) + label(690, 400, 'under it', 30, RED)
put('expl.8', b)
b = bg(0, 0, 800, 600, SKY) + bg(0, 500, 800, 100, GRASS) + el(360, 530, 290, 24, '#8fbf6a') + path('M350,530 L370,300 L250,190 L270,175 L390,260 L400,140 L425,140 L425,270 L560,180 L575,200 L440,310 L460,530Z', WOOD)
b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5fae4a"/>' for x, y, r in ((230, 150, 80), (340, 90, 84), (470, 90, 84), (580, 150, 80), (400, 60, 60))) + ''.join(dot(x, y, 9, RED) for x, y in ((200, 110), (250, 90), (180, 160), (270, 130))) + G(crow(), 215, 200, .62).replace('#8d8a92', '#1f1f28').replace('#34343f', '#1f1f28') + nest(560, 175, .8, 2) + G(squirrel(), 424, 430, .75, rot=-85) + G(dogsleep(), 175, 540, .95)
b += label(110, 300, 'food:', 27, RED) + label(110, 332, 'koel eats fruit', 25) + label(690, 260, 'nest:', 27, RED) + label(690, 292, 'crow’s eggs', 25) + label(620, 400, 'hiding:', 27, RED) + label(620, 432, 'squirrel, from a dog', 25) + label(210, 582, 'rest: dog in the shade', 25)
put('expl.9', b)
def ledgebird(x, y): return G(pigeon(), x, y, .6)
b = bg(0, 0, 395, 530, SKY) + path('M0,530 L0,90 L90,60 L130,150 L250,140 L270,260 L340,270 L350,400 L395,410 L395,530Z', '#a79a8c') + ''.join(line(p, 4) for p in ([(0, 200), (130, 190)], [(20, 320), (250, 310)], [(60, 440), (330, 430)])) + ledgebird(190, 142) + ledgebird(300, 268)
b += bg(405, 0, 395, 530, SKY) + rect(450, 40, 300, 490, '#e2b98c', 4)
for r in range(3):
    for c in range(2): b += rect(482 + c * 138, 80 + r * 150, 96, 84, '#9cc9e6', 4) + rect(470 + c * 138, 164 + r * 150, 120, 14, '#b98a5a', 2)
b += ledgebird(526, 166) + ledgebird(664, 316) + ledgebird(526, 466)
put('expl.10', b + label(197, 575, 'ledges on a cliff', 30) + label(602, 575, 'ledges on a building', 30))
b = bg(0, 0, 800, 600, NIGHT) + bg(0, 420, 800, 180, '#4d5a4a') + moon(730, 60, 26) + stars([(60, 60), (200, 120), (420, 60), (560, 130)])
b += path('M30,440 Q70,340 120,350 Q190,340 220,440Z', '#8d8f76') + rect(70, 380, 40, 30, '#e8593b', 3) + circ(140, 390, 15, '#f6c744') + poly([(150, 420), (190, 410), (180, 440)], '#dfe7ee') + el(100, 425, 24, 10, '#9fd07a') + G(dog(), 370, 440, 1.05) + G(leopard(), 655, 440, 1.05) + arr(218, 300, 320, 300, '#ffd23f', 9) + arr(470, 300, 572, 300, '#ffd23f', 9)
put('expl.10.1', b + label(120, 500, 'rubbish', 30, '#fff') + label(370, 500, 'stray dog', 30, '#fff') + label(655, 500, 'leopard', 30, '#fff') + label(270, 270, 'brings', 27, '#ffd23f') + label(520, 270, 'brings', 27, '#ffd23f'))
strip3('expl.11', [('Cover the food', 'fewer ants come', wall('#f4e3c4') + bg(0, 320, 246, 160, '#c98a5a'), rect(40, 190, 90, 130, '#c9ced6', 10) + rect(34, 172, 102, 26, '#8d94a3', 6) + label(85, 268, 'sugar', 25) + path('M150,330 L160,440 L226,440 L236,330Z', '#4f9b86') + rect(142, 312, 102, 22, '#3a7a69', 8)),
 ('Empty still water', 'no mosquito eggs', wall('#dcecf7') + bg(0, 400, 246, 80, GRASS), G(path('M-50,-60 L-38,50 L38,50 L50,-60Z', '#4a90d9') + el(0, -60, 50, 14, '#bfe3f5'), 90, 220, 1, rot=105) + path('M150,220 Q190,250 186,400', w=34, col='#8ec9ea') + el(180, 412, 56, 14, '#8ec9ea')),
 ('Let the gecko stay', 'geckos eat insects', wall('#4a4d7c'), tube(30, 90, 186) + G(gecko(), 125, 240, .9, rot=-40) + G(mosq(), 60, 160, .9) + G(mothy(), 190, 160, .9))])
b = ''
for i, (t, f, an) in enumerate((('Town', '#dfe6ee', G(rect(0, -110, 60, 110, '#d9a98a', 2) + rect(70, -80, 54, 80, '#c9b79a', 2) + ''.join(rect(10 + 24 * c, -100 + 32 * r, 16, 18, '#9cc9e6', 2) for c in (0, 1) for r in range(3)), 130, 165) + G(pigeon(), 330, 165, .62) + G(crow(), 460, 165, .62) + G(dog(), 620, 165, .8)), ('Village', '#f2ead0', G(rect(0, -56, 90, 56, '#d9b98a', 2) + poly([(-14, -56), (104, -56), (45, -104)], '#a8753f'), 130, 165) + G(crow(), 300, 165, .62) + G(cow(), 460, 165, .85) + G(egret(), 640, 165, .75)), ('Forest', '#cfe3bd', tree(160, 165, .62) + tree(238, 165, .5) + G(langur(), 350, 134, .58) + G(tiger(), 500, 165, .85) + G(leopard(), 680, 165, .8)))):
    y = 8 + i * 197
    b += rect(12, y, 776, 186, f, 10) + label(24, y + 36, t, 30, a='start') + G(an, 0, y + 0, 1)
for y, L in ((8, ((330, 'pigeon'), (460, 'crow'), (620, 'dog'))), (205, ((300, 'crow'), (470, 'cow'), (640, 'egret'))), (402, ((350, 'langur'), (510, 'tiger'), (680, 'leopard')))): b += ''.join(label(x, y + 183, n, 23) if 0 else '' for x, n in L) + ''.join(label(x, y + 30, n, 23) for x, n in L)
put('expl.12', b.replace('scale(0.85 0.85)', 'scale(0.74 0.74)'))
b = page(30, 90, 355, 400) + page(415, 90, 355, 400) + label(207, 60, 'I saw this', 32, '#2f7d3a') + label(592, 60, 'I am guessing', 32, RED) + G(pigeon(), 190, 270, 1.1) + line([(296, 180), (350, 150)], 5, f'stroke="{WOOD}"') + line([(60, 272), (350, 272)], 6) + label(207, 340, '7:10 am', 30) + label(207, 384, 'Pigeon landed', 28) + label(207, 420, 'with a twig.', 28)
b += G(pigeon(), 560, 270, 1.1) + line([(445, 272), (740, 272)], 6) + label(700, 150, '?', 70, RED) + label(592, 360, 'The pigeon', 28) + label(592, 396, 'is bored.', 28) + label(207, 540, 'Anyone could see it.', 27) + label(592, 540, 'Nobody can see that.', 27)
put('expl.14.0', b)
b = ''
for i, (n, q1, q2, body) in enumerate((('thermometer', 'How hot is', 'the soil?', rect(-80, 40, 160, 46, SOIL, 6) + thermo(0, 66, 70, .85, '31')), ('clock', 'How long does', 'it take?', circ(0, 0, 72, '#fff') + ''.join(line([(round(60 * math.sin(k * math.pi / 6)), round(-60 * math.cos(k * math.pi / 6))), (round(68 * math.sin(k * math.pi / 6)), round(-68 * math.cos(k * math.pi / 6)))], 4) for k in range(12)) + line([(0, 0), (0, -50)], 6) + line([(0, 0), (30, 18)], 7)), ('ruler', 'How long is', 'the feather?', rect(-130, 24, 260, 44, '#f6d98a', 4) + ''.join(line([(-116 + k * 23, 24), (-116 + k * 23, 40 if k % 5 else 50)], 3) for k in range(11)) + path('M-116,-4 Q-20,-52 112,-8 Q0,26 -116,-4Z', '#9aa3b2') + line([(-126, 0), (112, -8)], 3)), ('measuring cylinder', 'How much water', 'is left?', rect(-30, -84, 60, 160, '#f2fafd', 6) + rect(-30, -4, 60, 80, '#8ec9ea', 4) + ''.join(line([(-30, 60 - k * 18), (-12, 60 - k * 18)], 3) for k in range(8)) + rect(-48, 74, 96, 14, '#c9ced6', 4)))):
    x, y = 20 + (i % 2) * 386, 16 + (i // 2) * 290
    b += rect(x, y, 374, 278, '#fffdf5', 10) + G(body, x + (187 if i == 2 else 100), y + (88 if i == 2 else 126), .85 if i < 3 else .95)
    if i == 2: b += label(x + 187, y + 180, n, 27, RED) + label(x + 187, y + 216, q1, 27) + label(x + 187, y + 250, q2, 27)
    else: b += label(x + 262 if i < 3 else x + 256, y + 84, n if i != 3 else 'measuring', 27, RED) + (label(x + 256, y + 114, 'cylinder', 27, RED) if i == 3 else '') + label(x + 264, y + 156, q1, 25 if i != 3 else 24) + label(x + 264, y + 190, q2, 25)
put('expl.14.1', b)
def heap(x, y, s, f): return G(path('M-60,0 Q-30,-52 0,-54 Q30,-52 60,0Z', f) + ''.join(dot(a, c, 3.5) for a, c in ((-28, -14), (0, -32), (20, -14), (-6, -12))), x, y, s)
b = ''
for i, (t, c) in enumerate((('Not fair', RED), ('Fair', '#2f7d3a'))):
    y = 10 + i * 296
    b += rect(14, y, 772, 284, '#f4ead2', 10) + label(34, y + 44, t, 32, c, 'start') + ''.join(ant(60 + k * 62, y + 150, 0, 1.2) for k in range(11)) + label(740, y + 130, 'ants’', 23) + label(740, y + 190, 'path', 23)
b += rect(170, 180, 150, 74, '#fff', 4) + heap(245, 244, 1.15, '#fff') + label(245, 284, 'much sugar', 25) + rect(540, 246, 110, 34, '#fff', 4) + heap(595, 272, .42, '#b5702f') + label(478, 262, 'a little', 23) + label(478, 286, 'jaggery', 23)
b += rect(180, 486, 130, 56, '#fff', 4) + heap(245, 534, .75, '#fff') + label(245, 576, 'sugar', 25) + rect(500, 486, 130, 56, '#fff', 4) + heap(565, 534, .75, '#b5702f') + label(565, 576, 'jaggery', 25) + label(405, 360, 'same amount, same paper, same distance', 24)
put('expl.15', b)
b = ''
for i, (t, n, l1, l2, c) in enumerate((('What I think', 'the claim', 'I think these ants', 'like jaggery more.', '#dbeafc'), ('What I saw', 'the evidence', 'I counted 20 ants on the', 'jaggery and 8 on the sugar.', '#e2f3d3'), ('Why it happened', 'the reasoning', 'Maybe they can smell', 'it from farther away.', '#fde7c6'))):
    y = 14 + i * 184
    b += rect(20, y, 760, 168, c, 16) + label(46, y + 44, f'{i + 1}. {t}', 31, a='start') + label(754, y + 44, n, 27, RED, 'end') + label(46, y + 96, l1, 29, a='start') + label(46, y + 134, l2, 29, a='start')
put('expl.15.0', b + label(400, 586, 'made-up numbers', 24, '#4d4660'))
def cup(y=0): return path('M-46,-50 L46,-50 L60,50 L-60,50Z', '#dff1fa" fill-opacity=".75')
strip3('expl.16.0', [('1. Cup', 'over the spider', wall('#f4e3c4'), G(spider(.95), 123, 250) + G(cup(), 123, 250, 1.35)), ('2. Card', 'under the cup', wall('#f4e3c4'), G(spider(.95), 123, 240) + G(cup(), 123, 240, 1.35) + rect(20, 308, 190, 12, '#e8593b', 3) + arr(236, 350, 130, 350)), ('3. Outside', 'let her go', bg(0, 0, 246, 480, SKY) + bg(0, 380, 246, 100, GRASS), G(path('M0,0 L0,-90', w=7, col='#4f8a3c') + leaf(-32, -50, 34, 14, 25) + leaf(32, -70, 34, 14, -25), 60, 384) + G(cup(), 176, 220, .95, rot=110) + rect(200, 120, 12, 130, '#e8593b', 3) + G(spider(.85), 128, 350))])
b = bg(0, 0, 800, 600, '#e8efd8') + el(400, 90, 240, 56, '#8ec9ea') + label(400, 86, 'lakes in Mongolia,', 26) + label(400, 116, 'Tibet and Central Asia', 26) + ''.join(poly([(70 + i * 110, 350), (130 + i * 110, 230 + (i % 2) * 24), (190 + i * 110, 350)], '#8f8aa0') + poly([(108 + i * 110, 274 + (i % 2) * 15), (130 + i * 110, 230 + (i % 2) * 24), (152 + i * 110, 274 + (i % 2) * 15)], '#fff') for i in range(6)) + label(400, 384, 'Himalayas', 28) + el(400, 500, 200, 50, '#8ec9ea') + label(400, 510, 'lakes in India', 28)
b += arr(180, 150, 180, 480, BLUE, 12) + arr(620, 480, 620, 150, RED, 12) + label(92, 180, 'winter:', 27, BLUE) + label(92, 212, 'south', 27, BLUE) + label(712, 430, 'spring:', 27, RED) + label(712, 462, 'north', 27, RED) + G(goose(), 90, 130, .55) + G(goose(), 700, 540, .55) + label(110, 580, 'not to scale', 24, '#4d4660') + arr(740, 60, 740, 20, INK, 5) + label(740, 90, 'north', 24)
put('expl.17.0', b)
b = bg(0, 0, 800, 600, SKY) + G(goose(), 370, 330, 1.25)
for x, y, t, body in ((130, 120, 'the Sun', sun(0, 0, 30)), (400, 110, 'the stars', rect(-74, -44, 148, 88, NIGHT, 10) + ''.join(dot(a, c, 5, '#ffe9a0') for a, c in ((-46, -18), (-14, 10), (18, -20), (48, 8), (-36, 24)))), (670, 120, 'smells', ''.join(path(f'M{-50},{-24 + i * 24} q25,-22 50,0 t50,0', w=6, col='#8e6bb8') for i in range(3))), (170, 490, 'rivers and hills', path('M-80,20 Q-50,-40 -20,20 Q10,-50 50,20Z', '#7fae55') + path('M40,22 Q70,0 60,-20 T92,-40', w=12, col='#4a90d9')), (590, 490, 'the Earth’s magnetism', ''.join(path(f'M0,-40 C{sg * 50 * k},-60 {sg * 50 * k},60 0,40', w=3.5, col='#4d4660') for sg in (-1, 1) for k in (1, 1.8)) + circ(0, 0, 30, '#6ab0de'))):
    b += G(body, x, y) + label(x, y + 78, t, 27)
put('expl.17.1', b + label(710, 480, '?', 64, RED) + ''.join(arr(*p, '#4d4660', 5) for p in ((170, 210, 270, 275), (400, 200, 390, 262), (620, 210, 500, 280), (200, 428, 290, 366), (560, 424, 470, 366))))
b = bg(0, 0, 800, 470, '#f4d9b8') + bg(0, 470, 800, 130, '#8d8f9e') + rect(40, 250, 120, 220, '#d9b98a', 2) + rect(660, 210, 120, 260, '#d9b98a', 2) + rect(388, 200, 14, 270, '#5f6570', 2) + line([(395, 204), (480, 190)], 9) + rect(470, 184, 60, 16, '#5f6570', 4) + G(tit(), 395, 200, 1.1)
b += path('M530,60 q15,-45 30,0 t30,0 t30,0 t30,0 t30,0', w=6, col=RED) + label(620, 130, 'high notes', 29, RED) + ''.join(G(rect(-70, -40, 140, 36, c, 8) + path('M-40,-40 L-24,-72 L30,-72 L48,-40Z', c) + circ(-40, -2, 16, '#3b3b46') + circ(40, -2, 16, '#3b3b46'), x, 560, 1) for x, c in ((160, '#e8593b'), (600, '#4a90d9'))) + path('M270,520 q40,-36 80,0 t80,0 t80,0', w=9, col='#3b3b46') + label(390, 580, 'low rumbling sound', 27, '#fff') + label(200, 130, 'great tit', 29) + dashed([(262, 122), (330, 130)])
put('expl.18', b)
put('term.20', bg(0, 0, 800, 600, SKY) + bg(0, 400, 800, 200, SOIL) + el(400, 404, 90, 14, '#6e452b') + thermo(400, 470, 130, 1.6, None) + big(400, 470 - 196 * 1.6 + 9, '31°C', 24) + label(590, 200, 'the number shows', 28) + label(590, 234, 'how hot the soil is', 28) + label(600, 500, 'the metal tip', 28, '#fff') + arr(500, 490, 414, 468, '#fff', 5))
# ---- steps
def card(x, y, w, h, lines, f='#fffdf5', size=25): return rect(x, y, w, h, f, 12) + ''.join(label(x + w / 2, y + h / 2 + 9 + (i - (len(lines) - 1) / 2) * size * 1.25, t, size) for i, t in enumerate(lines))
put('setup.g1.1', bg(0, 0, 800, 600, '#8fbfa6') + rect(90, 90, 270, 340, '#fffdf5', 14) + G(crow(), 210, 300, 1.15) + label(225, 380, 'Crow', 34) + rect(440, 90, 270, 340, '#eaf5df', 14) + label(575, 200, 'A stick nest', 31) + label(575, 244, 'in a tree,', 31) + label(575, 288, 'sometimes', 31) + label(575, 332, 'with wire', 31) + line([(360, 260), (440, 260)], 10, f'stroke="{RED}"') + label(400, 520, 'This is a pair.', 36))
def leaves(x, y, n, s=1, cols=3): return ''.join(leaf(x + (i % cols) * 58 * s, y + (i // cols) * 42 * s, 25 * s, 12 * s, -20) for i in range(n))
put('setup.g1.3', bg(0, 0, 800, 600, '#8fbfa6') + rect(110, 70, 330, 430, '#fffdf5', 14) + G(tiger(), 270, 280, 1.35) + label(275, 350, 'Tiger:', 33) + label(275, 394, 'no fixed home', 30) + leaf(600, 230, 70, 32, -15) + leaf(600, 340, 70, 32, 15) + label(600, 440, 'take 2 leaves', 33) + label(275, 550, 'a wanderer', 33))
put('setup.g1.4', bg(0, 0, 800, 600, '#8fbfa6') + G(kid('#4a90d9', False), 190, 560, 1.4) + G(kid(), 610, 560, 1.4) + leaves(110, 240, 7, 1.2) + leaves(560, 240, 5, 1.2) + label(400, 300, '?', 80, '#fff') + label(400, 80, 'Count your leaves', 38))
b = bg(0, 0, 800, 600, '#ead9b4') + bg(0, 0, 120, 600, '#f6c744') + bg(680, 0, 120, 600, '#3c4076') + bg(370, 0, 60, 600, '#e8823a') + sun(60, 250, 28) + label(60, 340, 'SUN', 30) + moon(736, 250, 28) + label(740, 340, 'MOON', 30, '#fff') + G(kid('#4a90d9', False), 520, 590, .95) + rect(560, 440, 130, 92, '#fffdf5', 8) + label(625, 498, 'OWL', 34)
b += G(kid('#8e6bb8'), 250, 200, .8) + arr(200, 150, 138, 150, RED, 8) + G(kid('#5fae4a', False), 250, 420, .8) + arr(300, 370, 362, 370, RED, 8) + G(kid('#e8593b'), 560, 200, .8) + arr(612, 150, 672, 150, RED, 8) + label(400, 40, 'sari', 26)
put('setup.g2.1', b)
put('setup.g2.3', bg(0, 0, 800, 600, SKY) + sun(400, 130, 70) + bg(0, 420, 800, 180, '#e3c590') + rect(40, 220, 170, 200, '#d9a98a', 2) + rect(600, 180, 170, 240, '#c9b79a', 2) + label(400, 530, 'Noon in May: an empty street', 34) + label(400, 390, '?', 110, RED))
b = bg(0, 0, 800, 600, SAND)
for x, t, body in ((160, 'morning', sun(0, 30, 26) + bg(-60, 30, 120, 40, SAND)), (400, 'noon', sun(0, 0, 26)), (640, 'evening', sun(0, 36, 26, False) + bg(-60, 36, 120, 40, SAND))): b += G(body, x, 70) + f'<rect x="{x - 48}" y="150" width="96" height="260" rx="10" fill="none" stroke="#4d4660" stroke-width="4" stroke-dasharray="12 9"/>' + line([(x - 80, 412), (x + 80, 412)], 6) + label(x, 454, t, 31)
b += ''.join(el(x, y, 32, 12, '#d9b04a') for x, y in ((90, 530), (160, 520), (230, 536), (126, 556), (200, 560))) + label(300, 536, '1 coin for each visit', 32, a='start')
put('setup.e1.3', b)
three('setup.e1.4', 'After your 3 days of watching'); three('setup.e2.4', 'After you have measured'); three('setup.e3.4', 'After the ant test'); three('setup.p1.4', 'One habit of my animal')
def pot(x, y, s=1): return G(path('M-110,0 L-84,170 L84,170 L110,0Z', '#c96a3c') + rect(-122, -24, 244, 34, '#d97b49', 8) + el(0, -22, 104, 14, SOIL), x, y, s)
def hole(x, y): return bg(x, y, 240, 260, SOIL) + bg(x, y - 8, 240, 12, '#a9794a') + path(f'M{x + 84},{y} L{x + 92},{y + 130} Q{x + 120},{y + 150} {x + 148},{y + 130} L{x + 156},{y}Z', '#4a2f1e')
b = bg(0, 0, 800, 600, '#fdf0cf') + label(400, 50, 'Which is the hottest? Which is the coolest?', 32)
b += rect(16, 80, 248, 430, '#ffe9a8', 10) + sun(140, 160, 40) + pot(140, 320, .9) + label(140, 560, 'soil in the Sun', 28) + rect(276, 80, 248, 430, '#c3cfdd', 10) + pot(400, 320, .9) + label(400, 560, 'soil in the shade', 28) + rect(536, 80, 248, 430, '#ffe9a8', 10) + sun(600, 150, 32) + hole(540, 250) + label(660, 560, 'inside a hole', 28) + label(210, 270, '?', 60, RED) + label(470, 270, '?', 60, RED) + label(720, 210, '?', 60, RED)
put('setup.e2.0', b)
def potstep(k, sunny): put(k, bg(0, 0, 800, 600, '#ffe9a8' if sunny else '#c3cfdd') + (sun(110, 110, 52) if sunny else rect(0, 0, 130, 600, '#a79a8c', 0) + label(66, 300, 'wall', 28)) + bg(130 if not sunny else 0, 520, 800, 80, '#d9b98a' if sunny else '#9aa0a8') + pot(390, 340, 1.1) + thermo(390, 334, 74, 1.25, None) + label(390, 334 - 140 * 1.25 + 9, '– –', 27) + timer(600, 420) + label(665, 515, 'wait 5 minutes', 26) + label(620, 250, 'tip 1 cm deep', 28) + arr(540, 262, 412, 318))
potstep('setup.e2.1', True); potstep('setup.e2.2', False)
b = bg(0, 0, 800, 220, '#ffe9a8') + sun(100, 90, 46) + bg(0, 220, 800, 380, SOIL) + bg(0, 214, 800, 12, '#a9794a') + path('M330,220 L346,440 Q400,470 454,440 L470,220Z', '#4a2f1e') + thermo(400, 470, 240, 1.05, None) + label(400, 470 - 306 * 1.05 + 9, '– –', 24) + f'<path d="M322,216 Q400,176 478,216 Q400,236 322,216Z" fill="#5fae4a" stroke="{INK}" stroke-width="4" opacity=".93"/>' + arr(540, 330, 540, 226, '#fff', 6) + arr(540, 340, 540, 446, '#fff', 6) + label(680, 330, 'as deep as', 27, '#fff') + label(680, 364, 'your hand is long', 27, '#fff') + label(180, 190, 'leaf on top', 28) + arr(260, 186, 320, 206) + timer(600, 60) + label(200, 480, 'tip in the soil', 28, '#fff') + arr(290, 472, 388, 466, '#fff', 6)
put('setup.e2.3', b)
put('flow.e2', bg(0, 0, 800, 600, '#ffe9a8') + sun(110, 100, 50) + bg(0, 230, 800, 370, SOIL) + bg(0, 224, 800, 12, '#a9794a') + path('M480,232 C500,330 470,360 440,400 C410,460 560,500 620,440 C650,390 580,350 590,232Z', '#4a2f1e') + thermo(250, 250, 70, .95, None) + label(250, 250 - 136 * .95 + 9, '?', 27) + thermo(540, 470, 90, .95, None) + label(540, 470 - 156 * .95 + 9, '?', 27) + label(250, 300, 'open ground', 29, '#fff') + label(540, 540, 'inside a hole', 29, '#fff'))
floor = lambda: bg(0, 0, 800, 600, '#e8dcc0') + ''.join(line([(x, 90), (x, 600)], 2.5, 'stroke="#cdbd98"') for x in (200, 400, 600)) + ''.join(line([(0, y), (800, y)], 2.5, 'stroke="#cdbd98"') for y in (260, 430)) + bg(0, 0, 800, 90, '#a9713f') + rect(40, 76, 130, 22, '#3a2418', 6)
def sugar(x, y): return rect(x - 60, y - 44, 120, 88, '#fff', 4) + ''.join(dot(x + a, y + c, 5, '#9aa0b4') for a, c in ((-20, 0), (-6, -14), (8, -4), (20, 8), (-10, 12), (4, 14), (-26, 14), (26, -8)))
trail = [(120, 130), (165, 185), (215, 232), (270, 272), (330, 300), (392, 322), (455, 348), (515, 378), (572, 414)]
def ants(skip=(), s=1.35): return ''.join(ant(x, y, 35 if i < 4 else 26, s) for i, (x, y) in enumerate(trail) if i not in skip)
put('setup.e3.1', floor() + sugar(660, 470) + ants() + circ(330, 352, 9, RED) + label(330, 400, 'your spot', 30, RED) + timer(560, 150, '1:00') + label(625, 245, 'count for 1 minute', 28) + label(660, 550, 'sugar', 28))
put('flow.e3', floor() + sugar(660, 470) + ants(s=.95) + label(660, 550, 'sugar', 28) + rect(430, 130, 350, 110, '#fffdf5', 14) + label(605, 176, 'How do they keep', 29) + label(605, 214, 'to the same path?', 29))
CY = lambda v: 470 - 3.7 * v  # the height of v millilitres in the cylinder
put('term.21', bg(0, 0, 800, 600, '#eaf4f8') + bg(0, 520, 800, 80, '#dcc193') + path('M215,520 L230,498 L370,498 L385,520Z', '#c9dfe8') + rect(240, 60, 120, 440, '#f6fbfd', 10) + f'<rect x="243" y="{CY(45)}" width="114" height="{497 - CY(45)}" rx="7" fill="#7cc4ee"/>' + el(300, CY(45), 57, 4, '#a9dbf5') + ''.join(line([(242, CY(v)), (278 if v % 10 == 0 else 262, CY(v))], 3) for v in range(0, 105, 5)) + ''.join(label(310, CY(v) + 8, str(v), 23) for v in range(10, 101, 10)) + label(300, 46, 'ml', 26)
    + arr(470, CY(45), 366, CY(45)) + label(480, CY(45) - 8, 'how much is left:', 27, a='start') + label(480, CY(45) + 26, '45 ml', 27, a='start') + path('M520,440 Q535,520 590,520 L640,520 Q695,520 710,440Z', '#c9ced6') + el(615, 440, 95, 18, '#eef2f6') + el(615, 444, 74, 11, '#a9dbf5') + label(615, 566, 'bird bowl', 27))
put('setup.e3.3', floor() + sugar(660, 470) + ants((4, 5)) + f'<path d="M318,262 L400,300 L352,366 L270,328Z" fill="#fff" opacity=".45"/>' + dashed([(318, 262), (400, 300), (352, 366), (270, 328), (318, 262)]) + hand(345, 316, 1.25, 28) + label(610, 160, 'rub the floor 3 or 4 times', 28) + label(250, 440, 'about two fingers wide', 28) + label(660, 550, 'sugar', 28))
b = bg(0, 0, 800, 600, SKY) + bg(0, 480, 800, 120, GRASS) + line([(200, 130), (800, 180)], 5) + G(crow(), 380, 146, .95) + path('M70,490 L90,0 L170,0 L180,490Z', WOOD) + leafy(60, 40, 2) + leafy(190, 60, 2) + G(squirrel(), 132, 330, .95, rot=-85) + rect(520, 260, 280, 260, '#e2b98c', 2) + rect(500, 246, 300, 18, '#b98a5a', 2) + G(pigeon(), 640, 248, .95) + ''.join(ant(570 + i * 46, 420, 0, 1.3) for i in range(5))
put('setup.a1.1', b + label(620, 70, 'crow on a wire', 28) + label(300, 360, 'squirrel on a tree', 28) + label(662, 310, 'pigeon on a ledge', 27) + label(660, 470, 'ants on a wall', 28))
b = page(40, 30, 720, 540) + line([(370, 30), (370, 570)], 4) + line([(40, 110), (760, 110)], 4) + label(205, 84, 'What I saw', 33) + label(565, 84, 'What they did', 33) + G(crow(True), 190, 250, .95) + label(565, 220, 'called from the wire', 29) + ''.join(ant(120 + i * 58, 350, 0, 1.4) for i in range(4)) + label(565, 360, 'walked in a line', 29) + G(pigeon(), 190, 520, .95) + label(565, 490, 'sat on the ledge', 29)
put('setup.a1.2', b)
b = page(150, 20, 500, 560)
for i, t in enumerate(('feather', 'footprint', 'chewed leaf', 'web', 'line of ants', 'droppings', 'nest', 'hole', 'sound')):
    x, y = 166 + (i % 3) * 158, 36 + (i // 3) * 178
    b += rect(x, y, 150, 168, '#eaf5df' if i // 3 == 1 else '#fff6e0', 8) + label(x + 75, y + (96 if i // 3 != 1 else 40), t, 23) + (path(f'M{x + 40},{y + 105} l26,30 l48,-66', w=12, col=RED) if i // 3 == 1 else '')
put('setup.a3.2', b + label(70, 300, 'three', 30, RED) + label(70, 336, 'in a row', 30, RED) + label(728, 320, 'bingo!', 32, RED))
SIGNS = (('feather', G(path('M0,58 C-34,10 -26,-40 6,-62 C34,-34 30,14 0,58Z', '#5b6c86') + line([(0, 74), (4, -50)], 4) + ''.join(line([(1, y), (s * 20, y - 15)], 2.5) for y in (30, 10, -10, -28) for s in (-1, 1)), 0, 0, .8, rot=24)),
    ('footprint', G(el(0, 22, 26, 21, '#7a5233') + ''.join(el(x, y, 9, 13, '#7a5233', r) for x, y, r in ((-30, -4, -24), (-11, -22, -8), (11, -22, 8), (30, -4, 24))), 0, 0, 1)),
    ('chewed leaf', G(path('M-66,16 C-50,-34 0,-46 24,-36 Q20,-18 38,-20 Q36,-4 62,-12 C54,20 28,40 2,42 Q0,24 -18,30 Q-22,42 -36,36 C-50,32 -60,26 -66,16Z', '#62ab48') + line([(-84, 24), (40, -16)], 4) + circ(-14, -8, 8, '#fff6e0') + circ(12, 12, 6, '#fff6e0'), 0, 0, .9)),
    ('web', ''.join(line([(0, 0), (round(62 * math.cos(k * math.pi / 4)), round(62 * math.sin(k * math.pi / 4)))], 2.5) for k in range(8)) + ''.join(poly([(round(r * math.cos(k * math.pi / 4)), round(r * math.sin(k * math.pi / 4))) for k in range(8)], 'none') for r in (18, 36, 54))),
    ('line of ants', ''.join(ant(-60 + k * 40, 16 - k * 10, -14, .72) for k in range(4))),
    ('bird droppings', el(0, 12, 38, 16, '#fff') + el(-8, 8, 15, 7, '#5d5a52') + el(44, 30, 10, 6, '#fff') + el(-46, -10, 9, 6, '#fff')),
    ('nest', nest(0, 0, .85)), ('hole', el(0, 12, 62, 30, '#b98a5a') + el(0, 8, 32, 17, '#3a2418')),
    ('animal sound', G(crow(True), -18, 44, .62) + ''.join(path(f'M{52 + k * 13},{-38 - k * 7} q{9 + k * 3},{17 + k * 7} 0,{34 + k * 14}', w=4.5, col=RED) for k in range(2))))
put('flow.a3', page(85, 8, 630, 584) + ''.join(rect(95 + (i % 3) * 205, 18 + (i // 3) * 190, 200, 184, '#fff6e0', 6) + G(b, 195 + (i % 3) * 205, 92 + (i // 3) * 190) + label(195 + (i % 3) * 205, 188 + (i // 3) * 190, n, 25) for i, (n, b) in enumerate(SIGNS)))
def peg(): return path('M0,0 L-8,-70 L-8,-120 L8,-120 L6,-70Z', '#e0b070') + path('M0,0 L10,-70 L14,-120 L30,-116 L22,-66Z', '#e0b070') + circ(8, -76, 8, '#8d94a3')
b = bg(0, 0, 800, 600, SAND) + path('M420,360 Q440,540 590,540 Q740,540 760,360Z', '#c9ced6') + el(590, 360, 170, 34, '#eef2f6') + ''.join(line(p, 9, f'stroke="{WOOD}"') for p in ([(490, 380), (620, 350)], [(560, 350), (680, 378)], [(530, 388), (700, 360)])) + line([(190, 300), (330, 250)], 11, f'stroke="{WOOD}"') + G(peg(), 262, 278, 1.5, rot=-20) + G(el(0, -20, 44, 34, SKIN) + rect(-34, -60, 20, 46, SKIN, 9) + rect(8, -60, 20, 46, SKIN, 9) + rect(-90, -30, 60, 36, '#f08c2e', 6), 205, 130, 1.1)
put('setup.a4.1', b + path('M350,220 Q480,160 560,300', w=7, col=RED) + poly([(566, 326), (542, 296), (576, 290)], RED) + label(100, 300, 'one stick', 29) + label(380, 130, 'the peg is your beak', 29, a='start') + label(590, 590, 'bowl', 29))
put('setup.a4.3', bg(0, 0, 800, 600, SAND) + G(kid(), 220, 560, 1.9) + path('M460,420 Q480,560 590,560 Q700,560 720,420Z', '#c9ced6') + nest(590, 410, 1.9, 1) + label(590, 240, '?', 100, RED) + label(400, 70, 'What was the hardest part?', 36))
b = bg(0, 0, 800, 600, SAND) + label(400, 56, 'Which one can you find every day?', 33)
for i, (t, body) in enumerate((('crow', G(crow(), -8, 50, 1)), ('pigeon', G(pigeon(), -8, 50, 1)), ('palm squirrel', G(squirrel(), 14, 50, .95)), ('line of ants', ''.join(ant(-70 + k * 46, 10, 0, 1.25) for k in range(4))), ('house gecko', G(gecko(), 20, 6, .95)))):
    x, y = (20 + i * 258, 84) if i < 3 else (149 + (i - 3) * 258, 342)
    b += rect(x, y, 246, 240, '#fffdf5', 12) + G(body, x + 123, y + 110) + label(x + 123, y + 214, t, 28)
put('setup.p1.0', b)
b = page(20, 30, 760, 470) + ''.join(line([(x, 30), (x, 500)], 4) for x in (160, 290, 440)) + ''.join(line([(20, y), (780, y)], 4 if y == 100 else 3) for y in (100, 200, 300, 400)) + ''.join(label(x, 78, t, 28) for x, t in ((90, 'Date'), (225, 'Time'), (365, 'Weather'), (610, 'What they did'))) + label(90, 160, '4 May', 26) + label(225, 160, '7:15', 26) + label(365, 160, 'sunny', 26) + label(610, 160, 'ran up the wall', 26) + G(squirrel(), 660, 590, .8) + timer(40, 522, '10:00', 150) + label(210, 560, 'watch for 10 minutes', 28, a='start')
put('setup.p1.1', b)
b = bg(0, 0, 800, 600, SAND) + label(400, 56, '10 minutes every day', 34)
for i, (t, u) in enumerate((('Day 2', 'same time as before'), ('Day 3', 'a different time of day'), ('Day 4', 'same time as day 1'), ('Day 5', 'count one thing they do'), ('Day 6', 'dawn or dusk, with a grown-up'))): b += rect(40, 84 + i * 100, 720, 86, '#fffdf5', 12) + label(70, 138 + i * 100, t, 32, RED, 'start') + label(210, 138 + i * 100, u, 31, a='start')
put('setup.p1.2', b)
put('setup.p1.3', bg(0, 0, 800, 600, '#fffdf5') + label(400, 70, 'My animal’s day', 36) + sun(90, 220, 32) + circ(695, 225, 48, NIGHT) + moon(690, 222, 26) + arr(60, 340, 750, 340, INK, 8) + ''.join(line([(x, 322), (x, 358)], 6) for x in (100, 250, 400, 550, 690)) + ''.join(label(x, 396, t, 28) for x, t in ((100, 'sunrise'), (400, 'noon'), (690, 'night'))) + ''.join(f'<rect x="{x - 55}" y="200" width="110" height="100" rx="8" fill="none" stroke="#9aa0b4" stroke-width="4" stroke-dasharray="10 8"/>' for x in (250, 400, 550)) + label(400, 500, 'Draw what your animal does at each time', 31) + line([(560, 180), (620, 110)], 14, 'stroke="#f0b429"'))
put('setup.p1.5', bg(0, 0, 800, 600, SKY) + bg(0, 470, 800, 130, GRASS) + G(kid(), 200, 560, 1.7) + G(kid('#4a90d9', False), 620, 560, 1.7) + path('M260,60 h290 q26,0 26,26 v110 q0,26 -26,26 h-210 l-50,42 l8,-42 h-38 q-26,0 -26,-26 v-110 q0,-26 26,-26Z', '#fff') + G(squirrel(), 412, 206, 1.05))
def box(hx, hy): return rect(-90, -110, 180, 230, '#d9a566', 6) + poly([(-120, -104), (120, -134), (120, -152), (-120, -122)], '#c9683f') + circ(0, -40, 26, '#3a2418')
b = bg(0, 0, 800, 600, SAND) + page(60, 30, 680, 540) + G(box(0, 0), 400, 320, 1.15) + label(630, 130, 'sloping roof', 28) + arr(600, 142, 530, 158) + label(180, 260, 'round hole,', 28) + label(180, 294, '3 cm wide', 28) + arr(262, 276, 364, 276) + label(630, 400, 'no paint', 28) + label(630, 434, 'or glue inside', 28) + label(180, 440, 'where will', 28) + label(180, 474, 'you hang it?', 28)
put('setup.c1.1', b)
b = bg(0, 0, 800, 600, SAND) + rect(90, 90, 330, 420, '#d9a566', 8) + circ(255, 240, 75, '#3a2418') + arr(255, 340, 182, 340, RED, 6) + arr(255, 340, 328, 340, RED, 6) + label(255, 384, 'hole: 3 cm', 32) + circ(600, 240, 67, '#d9b04a') + circ(600, 240, 42, '#d5d9de') + label(600, 252, '₹10', 32) + arr(600, 340, 535, 340, RED, 6) + arr(600, 340, 665, 340, RED, 6) + label(600, 384, 'coin: 2.7 cm', 32) + G(line([(0, 0), (70, -90)], 12, 'stroke="#8d94a3"') + line([(0, -90), (70, 0)], 12, 'stroke="#8d94a3"') + circ(-12, 20, 24, 'none') + circ(82, 20, 24, 'none'), 560, 500, .8) + label(400, 50, 'A grown-up cuts the hole', 34)
put('setup.c1.2', b)
put('setup.c1.3', bg(0, 0, 800, 600, '#d5dde6') + rect(0, 0, 800, 66, '#8d8f9e', 0) + label(170, 45, 'balcony roof', 28, '#fff') + line([(340, 66), (360, 176)], 5) + line([(480, 66), (460, 162)], 5) + G(box(0, 0), 410, 300, 1) + line([(650, 560), (650, 90)], 2, 'stroke="#d5dde6"') + arr(620, 330, 620, 566, RED, 6) + arr(620, 330, 620, 190, RED, 6) + label(710, 350, 'as high', 28) + label(710, 384, 'as a door', 28) + page(40, 250, 220, 250) + label(150, 300, 'Who came?', 28) + ''.join(line([(64, y), (236, y)], 3, 'stroke="#9aa0b4"') for y in (350, 400, 450)) + bg(0, 570, 800, 30, '#b98a5a'))
def house(x, y, s=1): return G(rect(0, 0, 220, 330, '#e2b98c', 2) + ''.join(rect(24 + c * 100, 26 + r * 100, 72, 62, '#9cc9e6', 2) for c in (0, 1) for r in range(3)) + rect(228, 128, 80, 56, '#f2f5f8', 4) + circ(268, 156, 20, '#c3cfdd'), x, y, s)
b = bg(0, 0, 800, 600, SAND) + page(40, 30, 720, 540) + house(90, 150) + label(390, 372, 'AC box', 28) + G(pigeon(), 355, 278, .5) + label(600, 130, 'No eggs yet?', 30, RED) + ''.join(line([(480, y), (720, y)], 3, 'stroke="#9aa0b4"') for y in (175, 215)) + label(600, 380, 'Already eggs?', 30, RED) + ''.join(line([(480, y), (720, y)], 3, 'stroke="#9aa0b4"') for y in (425, 465)) + label(400, 80, 'My plan', 34)
put('setup.c2.1', b)
put('setup.c2.2', bg(0, 0, 800, 600, '#f4e3c4') + bg(0, 480, 800, 120, '#c98a5a') + G(kid('#e8593b'), 400, 540, 1.35) + G(kid('#4f9b86', False), 140, 540, 1.9) + G(kid('#8e6bb8'), 660, 540, 1.9) + page(310, 80, 180, 210) + house(330, 110, .42) + label(400, 272, 'my plan', 26))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')

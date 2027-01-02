# Birds around us (sci.animals.birds.L1): python3 rw_birds_l1.py <out>
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import rect, path, thin
from l5_two_strands import big, TEAL

RED, SKY, LAND, WOOD, GREEN, YEL, WHITE = '#c8452f', '#cfe8f5', '#d9c08a', '#9a6a3f', '#6aa84f', '#f2b632', '#ffffff'
out = {}
def put(k, b): out[k] = wrap(b)
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def floor(y, f=LAND): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/>' + thin(0, y, 800, y)
def arr(x1, y1, x2, y2, col=RED, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 20
    p = [(x2 - h * math.cos(a + s), y2 - h * math.sin(a + s)) for s in (-.5, .5)]
    return thin(x1, y1, x2 - 10 * math.cos(a), y2 - 10 * math.sin(a), col, w) + f'<polygon points="{x2},{y2} {p[0][0]:.0f},{p[0][1]:.0f} {p[1][0]:.0f},{p[1][1]:.0f}" fill="{col}"/>'
def tag(x, y, s, tx, ty, size=26, a='middle'): return thin(x, y, tx, ty) + dot(tx, ty, 5) + big(x + {'start': 8, 'end': -8}.get(a, 0), y + (8 if a != 'middle' else (-10 if ty > y else 28)), s, size, a=a)
def bubble(x, y, w, h, s, tx, ty, size=28, f=WHITE):
    return poly([(x + w * .4, y + h - 3), (x + w * .6, y + h - 3), (tx, ty)], f) + rect(x, y, w, h, f, 20) + f'<rect x="{x + w * .4 + 3}" y="{y + h - 8}" width="{w * .2 - 6}" height="10" fill="{f}"/>' + big(x + w / 2, y + h / 2 + size * .35, s, size)

N = [0]
BEAK = {
    'short': lambda c: poly([(118, -92), (152, -72), (118, -58)], c) + thin(118, -74, 150, -72),
    'thin': lambda c: path('M120,-84 Q176,-92 206,-40 Q166,-72 120,-68 Z', c),
    'long': lambda c: poly([(118, -88), (214, -70), (118, -60)], c) + thin(118, -73, 210, -70),
    'crow': lambda c: path('M116,-94 Q164,-92 178,-64 L116,-58 Z', c) + thin(118, -74, 174, -67, '#777'),
    'duck': lambda c: path('M116,-84 Q150,-76 176,-72 Q186,-60 168,-56 Q140,-52 116,-58 Z', c) + thin(118, -68, 168, -65),
    'hook': lambda c: path('M114,-98 Q166,-98 156,-44 Q146,-62 116,-58 Z', c),
    'open': lambda c: poly([(118, -90), (160, -100), (120, -74)], c) + poly([(120, -74), (154, -56), (116, -60)], c),
}
def bird(x, y, s=1, body='#8a6a4a', head=None, belly=None, wing=None, beak='short', bc='#e0a33a', leg='#8a5a2a', flip=False, fat=1, legs=True, tail=1, throat=None, extra='', cap=None, rot=0):
    N[0] += 1; n = N[0]
    sil = 'M-88,15 C-62,-45 10,-64 46,-72 C56,-116 126,-116 128,-72 C130,-46 106,-36 100,-12 C94,54 2,78 -50,50 C-74,38 -84,28 -88,15 Z'
    b = poly([(-70, 2), (-70 - 110 * tail, 34), (-66 - 104 * tail, 62), (-58, 42)], wing or body)
    if legs: b += ''.join(line([(k, 60), (k, 96), (k + 20, 98)], 5, f'stroke="{leg}"') + line([(k, 96), (k - 10, 99)], 5, f'stroke="{leg}"') for k in (-6, 30))
    b += BEAK[beak](bc)
    b += f'<clipPath id="c{n}"><path d="{sil}"/></clipPath><path d="{sil}" fill="{body}"/><g clip-path="url(#c{n})">'
    if belly: b += f'<ellipse cx="30" cy="48" rx="92" ry="44" fill="{belly}"/>'
    if throat: b += f'<ellipse cx="104" cy="-34" rx="34" ry="30" fill="{throat}"/>'
    if head: b += f'<circle cx="88" cy="-76" r="46" fill="{head}"/>'
    if cap: b += f'<ellipse cx="88" cy="-104" rx="50" ry="26" fill="{cap}"/>'
    b += f'</g><path class="o" d="{sil}" fill="none"/>'
    b += path('M46,-26 C4,-52 -56,-24 -122,30 C-64,44 14,36 46,-26 Z', wing or body) + thin(-90, 20, 0, 2, INK, 2) + thin(-70, 32, 14, 14, INK, 2)
    b += circ(98, -80, 9, WHITE) + dot(100, -80, 4.5) + extra
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">' + (f'<g transform="scale({fat} 1)">{b}</g>' if fat != 1 else b) + '</g>'
def crow(x, y, s=1, **k): return bird(x, y, s, **{**dict(body='#33363f', head='#26282f', throat='#8d8f96', wing='#26282f', beak='crow', bc='#15161b', leg='#15161b'), **k})
def sparrow(x, y, s=1, **k): return bird(x, y, s, **{**dict(body='#c9a27a', belly='#efe3d2', wing='#8b5a33', cap='#8d8f96', throat='#3a3030', bc='#3a3030'), **k})
def sunbird(x, y, s=1, **k): return bird(x, y, s, **{**dict(body='#3b2f78', belly='#33265e', wing='#2b3f6e', beak='thin', bc='#22222a', leg='#22222a', tail=.6), **k})
def fisher(x, y, s=1, **k): return bird(x, y, s, **{**dict(body='#8a3b22', throat=WHITE, belly='#8a3b22', wing='#2f8fd0', beak='long', bc='#d9402c', leg='#d9402c', tail=.7), **k})
def myna(x, y, s=1, **k):
    return bird(x, y, s, **{**dict(body='#8a5a3c', head='#22222a', wing='#7a4c32', beak='short', bc='#f2b632', leg='#f2b632', extra=path('M102,-88 Q116,-86 112,-72 L102,-76 Z', YEL, 2) + dot(100, -80, 4.5)), **k})
def pigeon(x, y, s=1, **k): return bird(x, y, s, **{**dict(body='#98a2b5', head='#6f7b93', wing='#aab3c4', throat='#5f9a84', bc='#555', leg='#d9534f'), **k})
def bulbul(x, y, s=1, **k): return bird(x, y, s, **{**dict(body='#8b7358', head='#22222a', belly='#c9b79c', wing='#7a634a', bc='#22222a', leg='#22222a', extra=poly([(62, -106), (70, -142), (96, -108)], '#22222a') + el(-56, 44, 15, 10, '#d9402c')), **k})
def hen(x, y, s=1, **k):
    e = path('M62,-106 q6,-26 20,-10 q8,-22 20,-4 q14,-14 16,8 Z', '#d9402c') + el(122, -46, 9, 16, '#d9402c')
    t = path('M-62,10 C-130,-20 -150,-80 -120,-120 C-104,-100 -96,-90 -60,-30 Z', '#7a3f1e')
    return g(t, x, y, s) + bird(x, y, s, body='#c0703a', wing='#a85a2a', head='#d08a4e', bc=YEL, leg=YEL, tail=.1, extra=e, **k)
def bat(x, y, s=1):
    b = ''
    for k in (-1, 1):
        b += path(f'M{k*20},-20 C{k*70},-100 {k*130},-110 {k*190},-70 Q{k*176},-20 {k*190},30 Q{k*146},6 {k*120},52 Q{k*86},16 {k*56},56 Q{k*40},30 {k*20},40 Z', '#8a6f78')
        b += thin(k * 90, -84, k * 120, 50) + thin(k * 90, -84, k * 56, 54) + thin(k * 90, -84, k * 188, 28)
        b += poly([(k * 8, -72), (k * 26, -112), (k * 34, -62)], '#6b4a3a')
    b += el(0, 10, 34, 58, '#6b4a3a') + circ(0, -54, 34, '#7d5845') + el(0, -42, 14, 10, '#b98a70') + dot(-12, -60, 5) + dot(12, -60, 5) + dot(-4, -44, 2.5) + dot(4, -44, 2.5)
    b += ''.join(thin(a, c, a + 3, c + 10, '#3f2a20', 2) for a in (-18, -6, 6, 18) for c in (-16, 4, 24, 42))
    b += thin(-10, 66, -12, 84) + thin(10, 66, 12, 84)
    return g(b, x, y, s)
def cat(x, y, s=1, flip=False):
    c = '#c98a4a'
    b = path('M-90,10 C-150,-10 -150,-70 -120,-90', 'none', 16, INK) + path('M-90,10 C-150,-10 -150,-70 -120,-90', 'none', 9, c)
    b += ''.join(rect(k, 20, 18, 60, c, 8) for k in (-84, -54, 24, 52)) + el(-10, 0, 92, 40, c)
    b += poly([(56, -58), (60, -98), (84, -70)], c) + poly([(96, -70), (120, -98), (124, -56)], c) + circ(90, -42, 38, c) + dot(80, -48, 5) + dot(104, -48, 5) + poly([(88, -36), (98, -36), (93, -29)], '#7a3f2a')
    b += ''.join(thin(k, -50 + 0, k + 6, -10, '#8a5a2a', 3) for k in (-50, -20, 10)).replace('y1="-50"', 'y1="-36"')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def girl(x, y, s=1, arm=None, top='#e8743b'):
    b = rect(-46, 44, 92, 130, top, 30)
    b += path('M-50,10 C-76,-70 76,-70 50,10 L56,50 L-56,50 Z', '#2b2030') + circ(0, 0, 44, '#b87a50') + path('M-44,-6 C-40,-60 40,-60 44,-6 C20,-30 -20,-30 -44,-6 Z', '#2b2030')
    b += dot(-15, 4, 4.5) + dot(15, 4, 4.5) + path('M-12,20 Q0,30 12,20', 'none', 3)
    if arm: b += path(f'M30,70 Q{arm[0]-30},{arm[1]+30} {arm[0]},{arm[1]}', 'none', 26) + path(f'M30,70 Q{arm[0]-30},{arm[1]+30} {arm[0]},{arm[1]}', 'none', 18, '#b87a50')
    return g(b, x, y, s)
def bean(x, y, r=0, s=1): return g(el(0, 0, 15, 10, '#8c2f2a') + thin(-5, -3, 5, -3, '#e0a59b', 2), x, y, s, r)
def grains(x, y, n=12, c='#f5ead0', w=46, seed=1):
    R = random.Random(seed); return ''.join(el(round(x + R.uniform(-w, w)), round(y + R.uniform(-14, 14)), 9, 5, c, round(R.uniform(0, 180)), 'style="stroke-width:1.5"') for _ in range(n))
def cup(x, y, s=1, label=None):
    b = poly([(-58, -50), (58, -50), (44, 50), (-44, 50)], '#c6ced8') + el(0, -50, 58, 13, '#eef2f6')
    return g(b, x, y, s) + (rect(x - 76, y + 62 * s, 152, 40, WHITE, 8) + big(x, y + 62 * s + 29, label, 25) if label else '')
def feather(c='#8d97a8', gap=False, fluff=True, n=34):  # stem runs from (0,230) up to (0,-230)
    b = ''
    for i in range(n):
        t = i / (n - 1); y = 120 - 330 * t; w = 74 * math.sin(math.pi * (.16 + .8 * t)) ** .7
        for k in (-1, 1):
            d = 0
            if gap and k == 1 and .40 < t < .62: d = 20 if t < .51 else -20
            b += f'<path d="M0,{y:.0f} Q{k*w*.5:.0f},{y-16+d*.5:.0f} {k*w:.0f},{y-34+d:.0f}" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M0,{y:.0f} Q{k*w*.5:.0f},{y-16+d*.5:.0f} {k*w:.0f},{y-34+d:.0f}" stroke="#5d6678" stroke-width="2" fill="none"/>'
    if fluff:
        for i in range(12):
            y = 186 - i * 6
            for k in (-1, 1): b += f'<path d="M0,{y} q{k*24},{14-i*3} {k*(46-i)},{-4+i%3*8} q{k*8},-10 {k*-4},-16" stroke="#b9c0cd" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return b + path('M0,232 Q-5,0 0,-226', 'none', 8, '#eee6d2') + path('M0,232 Q-5,0 0,-226', 'none', 3)
def down():
    b = ''
    for i in range(26):
        a = math.radians(-205 + i * 9.2); L = 88 + 16 * (i % 3)
        b += f'<path d="M0,0 Q{L*.6*math.cos(a)+10:.0f},{L*.6*math.sin(a):.0f} {L*math.cos(a):.0f},{L*math.sin(a):.0f} q8,-8 2,-18" stroke="#aab3c4" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return b + path('M0,70 L0,-10', 'none', 5)
def egg(x, y, s=1, f='#f3e6d2', rot=0, spots=False):
    return g(path('M0,-26 C16,-26 20,2 18,10 C14,26 -14,26 -18,10 C-20,2 -16,-26 0,-26 Z', f) + (''.join(dot(a, b, 3, '#6b4a3a') for a, b in ((-6, -8), (5, -14), (8, 4), (-9, 8), (1, 13), (-1, 0))) if spots else ''), x, y, s, rot)
def sticks(x, y, w=110, h=40, n=40, c=('#8a5a33', '#a4713f', '#6f4526'), seed=3, bowl=True):
    R = random.Random(seed); b = path(f'M{x-w},{y-h*.5} Q{x},{y+h*1.9} {x+w},{y-h*.5} Z', '#7a4f2c') if bowl else ''
    for _ in range(n):
        u = R.uniform(-.95, .95); yy = y - h * .5 + (1 - u * u) * h * R.uniform(0, 1.05); L = R.uniform(28, 48); a = R.uniform(-.5, .5)
        b += thin(round(x + u * w - L * math.cos(a)), round(yy - L * math.sin(a)), round(x + u * w + L * math.cos(a)), round(yy + L * math.sin(a)), R.choice(c), 5)
    return b
def leafshape(s=1, f=GREEN): return path('M0,-120 C70,-70 80,50 0,120 C-80,50 -70,-70 0,-120 Z', f) + thin(0, -100, 0, 100, '#3f7a35')
def note(x, y, s=1, c=TEAL): return g(el(0, 0, 11, 8, c, -20) + thin(10, -2, 10, -40, INK, 4) + thin(10, -40, 24, -30, INK, 4), x, y, s)
def timer(x, y, s=1): return g(rect(-46, -80, 92, 160, '#2b3140', 14) + rect(-36, -62, 72, 118, '#dff3ee', 4) + big(0, -4, '5', 46) + big(0, 30, 'min', 24), x, y, s)
def window(x, y, w, h, kind):
    sky, sx, sy, sun = {'m': ('#fde3b0', .2, .82, '#f7b733'), 'a': ('#aedcf5', .5, .22, '#ffd23f'), 'e': ('#f3a77c', .82, .82, '#e2502f')}[kind]
    b = f'<clipPath id="w{x}{y}{kind}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>' + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/><g clip-path="url(#w{x}{y}{kind})">' + circ(x + w * sx, y + h * sy, min(w, h) * .13, sun) + f'<rect x="{x}" y="{y+h*.84}" width="{w}" height="{h*.2}" fill="#6a9a55"/></g>'
    return b + f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" fill="none" style="stroke-width:9"/>'
def dish(x, y, s=1, stone=False, f='#c56a3c'):
    b = el(0, 0, 150, 34, f) + el(0, -5, 128, 24, '#8fd0ee')
    return g(b + (el(0, -12, 44, 13, '#9a9a94') if stone else ''), x, y, s)
def person_small(x, y, c, s=1): return g(rect(-20, 24, 40, 66, c, 14) + circ(0, 0, 24, '#a86c44') + path('M-24,-4 C-22,-34 22,-34 24,-4 C8,-16 -8,-16 -24,-4 Z', '#2b2030') + dot(-8, 2, 3) + dot(8, 2, 3) + thin(-10, 90, -10, 122, INK, 8) + thin(10, 90, 10, 122, INK, 8), x, y, s)

# hook and summary
b = bg('#f4e3c4') + window(300, 60, 460, 400, 'm') + path('M330,190 Q530,214 760,186', 'none', 4)
b += rect(690, 330, 16, 66, WOOD, 2) + circ(698, 300, 48, GREEN) + crow(690, 262, .2, flip=True, beak='open') + crow(440, 166, .42, beak='open')
b += bubble(500, 78, 120, 50, 'kaa!', 506, 138, 30) + bubble(560, 206, 92, 42, 'kaa!', 664, 250, 25) + floor(470, WOOD) + girl(150, 300, 1.2)
put('hook', b + big(150, 120, 'What are they', 28) + big(150, 154, 'saying?', 28))
b = bg(SKY) + floor(450, '#a9cf86') + hen(190, 340, 1.1) + bat(570, 220, .95)
put('summary', b + big(190, 510, 'hen', 34) + big(570, 360, 'bat', 34) + big(400, 64, 'Which one is a bird?', 38))
# cards
b = bg('#eef5ea') + hen(190, 300, 1.15) + bat(590, 260, .95) + f'<line x1="390" y1="40" x2="390" y2="560" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8"/>'
b += tag(190, 110, 'feathers all over', 180, 290) + tag(590, 430, 'fur on the body', 590, 300) + tag(590, 110, 'wings made of skin', 680, 220)
put('expl.0.0', b + big(190, 540, 'hen: a bird', 32, TEAL) + big(590, 540, 'bat: not a bird', 32, RED))
b = bg('#eef5ea') + crow(370, 330, 1.7) + tag(690, 120, 'beak', 620, 205) + tag(150, 190, 'feathers', 300, 300) + tag(330, 100, 'wing', 330, 320) + tag(640, 480, 'two legs', 424, 470, a='start') + thin(640, 480, 366, 470) + dot(366, 470, 5)
put('expl.1.0', b)
b = bg('#eef5ea') + g(feather(fluff=False), 200, 290, .95) + g(down(), 590, 270, 1.2) + big(200, 50, 'stiff wing feather', 30) + big(590, 50, 'fluffy feather', 30) + big(200, 560, 'helps the bird fly', 30, TEAL) + big(590, 560, 'keeps the bird warm', 30, TEAL)
put('expl.2.0', b)
b = f'<rect width="400" height="600" fill="#cfdcec"/><rect x="400" width="400" height="600" fill="#fde6b0"/>' + floor(450, '#b9b2a6') + thin(400, 0, 400, 600)
b += el(200, 325, 138, 118, '#98a2b5') + ''.join(path(f'M{200+math.cos(a)*138:.0f},{325+math.sin(a)*118:.0f} q{math.cos(a)*16-6:.0f},{math.sin(a)*16:.0f} {math.cos(a)*4-12:.0f},{math.sin(a)*4+12:.0f}', '#98a2b5', 3) for a in [math.radians(k) for k in range(100, 300, 16)])
b += path('M230,300 C170,260 100,300 60,370 C120,390 210,380 230,300 Z', '#aab3c4') + circ(262, 216, 42, '#6f7b93') + poly([(300, 204), (328, 220), (300, 230)], '#555') + circ(274, 210, 8, WHITE) + dot(276, 210, 4) + ''.join(line([(k, 440), (k, 462), (k + 18, 464)], 5, 'stroke="#d9534f"') for k in (185, 225))
b += pigeon(590, 356, 1.0) + big(200, 60, 'cold morning', 32) + big(600, 60, 'hot day', 32) + big(200, 520, 'feathers lifted,', 27) + big(200, 554, 'warm air in between', 27) + big(600, 520, 'feathers flat', 27)
put('expl.2.1', b)
b = bg('#eef5ea') + g(feather(fluff=False), 170, 290, 1) + circ(535, 290, 210, WHITE) + f'<clipPath id="z"><circle cx="535" cy="290" r="207"/></clipPath><g clip-path="url(#z)">'
for i, y in enumerate((170, 290, 410)):
    b += path(f'M300,{y+40} L780,{y-40}', 'none', 26, '#8d97a8') + thin(300, y + 40, 780, y - 40, '#5d6678', 3)
    for x in range(330, 760, 38):
        yy = y + 40 - (x - 300) * 80 / 480
        if i < 2: b += f'<path d="M{x},{yy+10:.0f} l10,78 q4,18 -12,12" stroke="#c8452f" stroke-width="5" fill="none" stroke-linecap="round"/>'
b += '</g>' + circ(226, 250, 26, 'none') + thin(250, 238, 338, 218) + big(535, 50, 'three strands, very big', 28) + tag(640, 552, 'tiny hooks hold on', 560, 380) + big(170, 575, 'feather', 28)
put('expl.3.0', b)
b = bg(SKY) + f'<rect y="430" width="800" height="170" fill="#7fc0dd"/>' + bird(370, 340, 1.55, body='#9a7650', belly='#c7a67c', wing='#7d5c3c', beak='duck', bc='#e08a2a', legs=False, tail=.35)
b += ''.join(g(path('M0,-16 Q14,6 0,12 Q-14,6 0,-16 Z', '#4aa3df', 3), x, y, s) for x, y, s in ((300, 226, 1), (240, 262, 1.1), (400, 212, 1), (190, 300, 1.2), (150, 350, 1.2), (350, 250, .9), (560, 300, 1)))
b += path('M130,440 Q400,480 620,440', 'none', 4, WHITE) + tag(200, 110, 'drops roll off', 290, 210) + tag(600, 530, 'close, oily feathers', 440, 380) + big(680, 130, 'duck', 32)
put('expl.4.0', b)
def headof(f, x, y, s=1.5): return f'<clipPath id="h{x}{y}"><rect x="{x-125}" y="{y-150}" width="250" height="215"/></clipPath><g clip-path="url(#h{x}{y})">{f(x-95*s, y+62*s, s, legs=False)}</g>'
b = bg('#eef5ea')
for x, f, n, food in ((135, sparrow, 'sparrow', 'seeds'), (400, sunbird, 'sunbird', 'nectar in a flower'), (665, fisher, 'kingfisher', 'fish')):
    b += f'<clipPath id="k{x}"><rect x="{x - 131}" y="60" width="{262}" height="260"/></clipPath><g clip-path="url(#k{x})">' + f(x - {135: 10, 400: 75, 665: 92}[x], 235, .95, legs=False) + '</g>' + big(x, 50, n, 30) + big(x, 560, food, 27, TEAL)
b += ''.join(arr(x, 325, x, 385) for x in (135, 400, 665)) + grains(135, 460, 16, '#e0b560', 60) + thin(267, 30, 267, 575, '#b9b9a8') + thin(533, 30, 533, 575, '#b9b9a8')
b += path('M352,420 Q372,500 392,530 L408,530 Q428,500 448,420 Q424,446 400,420 Q376,446 352,420 Z', '#e85a78') + path('M391,505 L409,505 L404,528 L396,528 Z', YEL, 2)
b += el(655, 465, 62, 26, '#8fb3c9') + poly([(712, 465), (750, 440), (750, 490)], '#8fb3c9') + dot(620, 458, 5)
put('expl.5.0', b)
b = bg('#eef5ea') + crow(290, 340, 1.2) + big(620, 560, 'grain', 27) + grains(620, 510, 14, '#f0cf80', 44) + path('M620,110 a40,40 0 1 0 1,0 Z', '#f0a030') + thin(620, 110, 626, 92) + big(620, 224, 'fruit', 27)
b += el(700, 290, 34, 18, '#4e7a3a') + ''.join(thin(700 + k, 304, 700 + k * 1.5, 326) for k in (-20, 0, 20)) + circ(736, 288, 11, '#4e7a3a') + big(706, 364, 'insect', 27) + egg(130, 120, 1.3) + big(130, 190, 'egg', 27) + el(150, 510, 74, 28, '#e6c283') + dot(120, 506, 6, '#a06a35') + dot(165, 516, 7, '#a06a35') + dot(185, 500, 5, '#a06a35') + big(150, 572, 'roti', 27)
put('expl.6.0', b)
b = bg(SKY) + path('M0,520 Q400,470 800,520', 'none', 40, INK) + path('M0,520 Q400,470 800,520', 'none', 32, WOOD)
b += sticks(400, 410, 210, 100, 190, seed=5) + path('M235,372 Q395,560 565,372 Z', '#f0e3b8', 3)
b += egg(360, 410, 1.15) + egg(425, 412, 1.15) + f'<clipPath id="nn"><rect width="800" height="386"/></clipPath><g clip-path="url(#nn)">' + bird(390, 308, 1.35, body='#8b7358', belly='#c9b79c', legs=False, bc='#333') + '</g>'
b += tag(690, 250, 'warm belly', 455, 358) + tag(100, 300, 'two eggs', 346, 412) + big(400, 575, 'a nest, cut open', 28)
put('expl.7.0', b)
def chick(x, y, s=1): return g(el(0, 40, 34, 44, '#e9a59a') + circ(0, -14, 27, '#e9a59a') + poly([(-22, -24), (0, -66), (22, -24), (0, -12)], YEL) + poly([(-11, -28), (0, -48), (11, -28)], '#d9402c') + dot(-17, -6, 5) + dot(17, -6, 5), x, y, s)
b = bg(SKY) + chick(300, 350) + chick(400, 356) + sticks(350, 430, 180, 70, 90, seed=8) + bulbul(590, 250, 1.05, flip=True, beak='short', extra=poly([(62, -106), (70, -142), (96, -108)], '#22222a') + el(164, -70, 16, 8, '#4e9a3a') + thin(160, -62, 154, -50) + thin(170, -62, 174, -50))
b += path('M560,366 Q700,340 800,352', 'none', 20, WOOD) + tag(150, 190, 'chicks without feathers', 284, 372, a='middle') + tag(440, 80, 'insect', 428, 168)
put('expl.7.1', b)
def n_crow(x, y, s=1): return g(path('M-10,200 L-10,60 M-10,90 L-110,0 M-10,90 L100,0', 'none', 26, WOOD) + sticks(0, 10, 100, 44, 70, seed=4) + path('M-70,0 Q-20,-34 30,6', 'none', 5, '#6c7a89'), x, y, s)
def n_pig(x, y, s=1): return g(rect(-115, 24, 230, 34, '#c9c3b6', 2) + rect(-115, -150, 230, 174, '#e5d3b4', 2) + rect(-70, -130, 140, 100, '#9fc7dd', 2) + ''.join(thin(a, 18 - k * 4, a + 70, 16 - k * 5, '#7a4f2c', 6) for k, a in enumerate((-60, -20, -44, -10))) + egg(-16, -12, .8, WHITE, 70) + egg(22, -12, .8, WHITE, 80), x, y, s)
def n_tail(x, y, s=1):
    st = ''.join(line([(-9, -60 + i * 26), (9, -52 + i * 26)], 5, 'stroke="#fff3d0"') for i in range(6))
    return g(path('M0,-190 L0,-110', 'none', 9, WOOD) + path('M0,-120 C-90,-80 -86,60 0,120 C4,40 4,-40 0,-120 Z', GREEN) + path('M0,-120 C90,-80 86,60 0,120 C-4,40 -4,-40 0,-120 Z', '#7fbb5f') + st, x, y, s)
b = bg(SKY) + n_crow(140, 270, .85) + n_pig(400, 300) + n_tail(660, 270) + big(140, 60, 'crow', 30) + big(400, 60, 'pigeon', 30) + big(660, 60, 'tailorbird', 30) + big(140, 530, 'pile of sticks', 27) + big(400, 530, 'few twigs, ledge', 27) + big(660, 530, 'sewn leaves', 27)
put('expl.8.0', b + tag(725, 452, 'stitches', 664, 300))
def wood(label=True):
    b = bg('#dcebd2') + rect(300, -10, 300, 620, WOOD, 0) + ''.join(thin(x, 0, x + 6, 600, '#7a4f2c') for x in (330, 560))
    b += path('M300,210 L400,216 C520,210 540,300 530,420 C520,470 420,470 400,420 C392,360 400,290 380,272 L300,268 Z', '#4a2f1d') + egg(440, 424, 1, WHITE, 80) + egg(486, 424, 1, WHITE, 100)
    b += ''.join(path(f'M225,{k} L296,{k - 8} L296,{k + 12}', 'none', 5, '#444') for k in (430, 462)) + bird(180, 412, .95, body='#3a3a3a', belly='#eadfca', head='#eadfca', cap='#d9402c', wing='#d79a2b', beak='long', bc='#444', rot=-40, tail=.6, legs=False)
    return b + ''.join(poly([(x, y), (x + 14, y - 5), (x + 9, y + 9)], '#e0b27a') for x, y in ((262, 510), (240, 560), (276, 570), (210, 545)))
b = wood()
put('expl.9.0', b + tag(170, 90, 'round hole', 308, 240) + tag(690, 300, 'room', 505, 320) + tag(690, 480, 'eggs', 494, 424))
b = bg('#e6d3a6'); R = random.Random(4)
for i in range(120):
    x, y = R.uniform(10, 790), R.uniform(330, 590)
    if not (190 < x < 470 and 410 < y < 540): b += el(round(x), round(y), R.uniform(12, 24), R.uniform(9, 15), R.choice(['#b9a88a', '#a08c6c', '#cbbd9f', '#8f8272']), R.uniform(0, 90))
b += ''.join(egg(x, y, 1.2, '#b39a6e', r, True) for x, y, r in ((280, 460, 40), (340, 452, -40), (300, 502, 100), (362, 500, 20)))
b += bird(570, 210, 1.05, body='#a88a66', head='#22222a', belly=WHITE, wing='#96784f', throat='#22222a', beak='short', bc='#d9402c', leg=YEL, tail=.4, extra=el(106, -86, 7, 7, '#d9402c') + dot(106, -86, 3.5))
put('expl.10.0', b + big(210, 130, 'lapwing', 32) + big(210, 168, 'and her four eggs', 28))
b = bg(SKY) + path('M0,210 Q400,240 800,200', 'none', 4) + crow(210, 166, .62, beak='open') + crow(560, 96, .5, flip=True, rot=14, legs=False) + crow(690, 156, .5, flip=True, legs=False, rot=10)
b += rect(0, 430, 800, 180, '#c98d6a', 0) + ''.join(thin(0, y, 800, y, '#8a5a40') for y in (490, 550)) + cat(280, 360, .95) + bubble(262, 30, 180, 56, 'kaa kaa!', 316, 112)
put('expl.11.0', b + tag(620, 290, 'other crows come', 690, 196) + big(460, 400, 'cat', 28))
def tit(x, y, s=1, **k): return bird(x, y, s, **{**dict(body='#9aa79a', head='#22222a', belly='#f3f3ee', wing='#7d8b94', throat=WHITE, bc='#22222a', leg='#555'), **k})
b = bg('#e8efe2') + path('M0,430 Q400,400 800,430', 'none', 20, WOOD) + tit(150, 352, .8, beak='open') + tit(520, 370, .6, flip=True) + tit(680, 374, .6, flip=True)
b += bubble(40, 110, 250, 74, '1  Look out!', 240, 262) + bubble(320, 110, 250, 74, '2  Come here!', 262, 268) + arr(700, 270, 610, 270) + big(655, 240, 'they come closer', 24) + big(400, 530, 'Japanese tits', 28)
put('expl.12.0', b)
b = bg('#f4e3c4')
for x, k, n, pts in ((30, 'm', 'early morning', [(60, 190), (110, 150), (160, 200), (200, 145), (80, 270), (140, 250), (200, 270), (110, 320), (180, 330), (232, 210)]), (290, 'a', 'afternoon', [(350, 300), (460, 240)]), (550, 'e', 'evening', [(580, 180), (640, 220), (700, 160), (620, 300), (700, 280)])):
    b += window(x, 110, 220, 300, k) + big(x + 110, 460, n, 27) + ''.join(note(a - 6, c + 14) for a, c in pts)
put('expl.13.0', b + note(290, 534) + big(316, 540, '= a bird calling', 27, a='start') + big(400, 60, 'When is it loudest?', 32))
def parts(names):
    b = bg('#eef5ea') + myna(390, 320, 1.55)
    P = {'head': (400, 110, 500, 180), 'beak': (700, 110, 606, 208), 'throat': (700, 310, 552, 262), 'back': (150, 130, 330, 258), 'wing': (230, 480, 300, 340), 'legs': (640, 530, 438, 452)}
    for n, lab in names: x, y, tx, ty = P[n]; b += lab(x, y, tx, ty)
    return b
L = lambda s: (lambda x, y, tx, ty: tag(x, y, s, tx, ty))
def blank(s): return lambda x, y, tx, ty: thin(x, y, tx, ty) + dot(tx, ty, 5) + (big(x, y - 54, s, 26) + rect(x - 75, y - 46, 150, 46, WHITE, 6) if ty > y else big(x, y + 78, s, 26) + rect(x - 75, y, 150, 46, WHITE, 6))
put('expl.14.0', parts([('head', L('black head')), ('beak', L('yellow beak')), ('throat', L('black throat')), ('back', L('brown back')), ('wing', L('brown wing')), ('legs', L('yellow legs'))]))
put('ws.ws-core.9', parts([('head', blank('head')), ('throat', blank('throat')), ('back', blank('back')), ('wing', blank('wing'))]))
b = bg('#fbeecb') + f'<rect width="470" height="600" fill="#c9d3bd"/>' + circ(700, 90, 48, '#ffd23f') + floor(470, '#c9b79c') + path('M40,-10 C20,140 250,160 330,20 L330,-10 Z', GREEN)
b += dish(390, 420, 1.6, True) + sparrow(385, 330, .72) + tag(640, 300, 'flat stone', 440, 402) + tag(150, 260, 'shade', 110, 110) + tag(650, 540, 'shallow water', 540, 418)
put('expl.15.0', b)
def paper(x, y, w, h, f, t, c): return rect(x, y, w, h, f, 6) + big(x + w / 2, y + 42, t, 30, c)
def banana(x, y, s=1): return g(path('M-50,-10 Q0,50 56,-14 Q50,-26 44,-24 Q0,14 -40,-22 Z', '#f6cf45'), x, y, s)
def chips(x, y, s=1): return g(el(-14, 4, 36, 20, '#f0b64a', -14) + el(18, -6, 36, 20, '#f5c565', 12), x, y, s)
def biscuit(x, y, s=1): return g(circ(0, 0, 34, '#d39a55') + ''.join(dot(a, c, 4, '#8a5a2a') for a, c in ((-14, -12), (12, -14), (0, 4), (-12, 16), (16, 12))), x, y, s)
def namkeen(x, y): return ''.join(path(f'M{x-40+i*9},{y+(i%3)*9-8} q10,-16 18,0 q8,14 16,-2', 'none', 5, '#d9822b') for i in range(7))
b = bg(SKY) + paper(30, 40, 355, 520, '#cfe8c6', 'good for birds', '#2c6b2f') + paper(415, 40, 355, 520, '#f4c7bd', 'not good', '#a3301f')
b += grains(207, 150, 26, WHITE, 60) + big(207, 206, 'broken rice, plain', 25) + grains(207, 300, 30, '#d9b45a', 60, 2) + big(207, 356, 'bajra', 25) + banana(207, 450) + big(207, 520, 'banana', 25)
b += chips(592, 150) + big(592, 206, 'chips', 25) + biscuit(592, 300) + big(592, 362, 'sweet biscuit', 25) + namkeen(592, 450) + big(592, 520, 'namkeen', 25)
put('expl.16.0', b)
# worksheets
b = bg(WHITE) + g(feather(fluff=False), 200, 260, .85) + g(down(), 590, 260, 1.1) + big(200, 36, 'long, stiff', 27) + big(590, 100, 'small, fluffy', 27) + ''.join(rect(x - 130, 490, 260, 70, WHITE, 8) for x in (200, 590))
put('ws.ws-core.6', b)
put('ws.ws-core.8', wood())
# games
def sheet(x, y, w, h, t, f): return rect(x, y, w, h, f, 4) + big(x + w / 2, y + 48, t, 32)
b = bg(LAND) + sheet(40, 60, 230, 380, 'BIRD', '#e6f2fb') + sheet(530, 60, 230, 380, 'NOT A BIRD', '#f9e2de') + rect(325, 190, 150, 190, WHITE, 10) + big(400, 320, '?', 90, TEAL) + arr(318, 160, 285, 160) + arr(482, 160, 517, 160) + big(400, 430, 'your card', 28) + big(400, 530, 'Point to a sheet, and say why.', 30)
put('setup.g1.1', b)
b = bg(LAND) + sheet(60, 30, 680, 430, 'BIRD', '#e6f2fb')
for i, n in enumerate(('hen', 'ostrich', 'crow', 'penguin', 'peacock', 'black kite', 'duck')):
    x, y = (160 + i * 160, 180) if i < 4 else (240 + (i - 4) * 160, 340); b += rect(x - 70, y - 60, 140, 120, WHITE, 8) + big(x, y + 9, n, 26)
put('setup.g1.2', b + big(400, 530, 'What do they all have?', 34, TEAL))
sofa = rect(290, 30, 220, 60, '#9b76c9', 16) + rect(270, 76, 260, 62, '#8660b8', 12) + big(640, 96, 'the tree', 27)
b = bg(SKY) + floor(150, '#eadfc2') + sofa + person_small(400, 420, '#3f86c4', 1.1) + rect(432, 440, 58, 78, '#ffe9a8', 6) + big(461, 488, '?', 34) + bubble(330, 300, 140, 60, 'call!', 400, 388) + person_small(150, 300, '#e8743b') + person_small(650, 300, '#5aa86a')
b += ''.join(g(rect(-9, -7, 18, 14, WHITE, 1), x, y, 1, r) for x, y, r in ((90, 450, 20), (210, 470, -30), (270, 250, 12), (560, 250, 40), (590, 480, 8), (720, 470, -14), (270, 400, 60), (540, 410, 20))) + big(150, 560, 'bird', 27) + big(400, 590, 'lookout', 27) + big(650, 560, 'bird', 27)
put('setup.g2.1', b)
def hawk(x, y, s=1): return g(path('M-16,0 C-80,-70 -180,-70 -230,-20 L-214,2 L-236,10 L-206,24 C-150,10 -70,30 -16,30 Z', '#8a5f3a') + path('M16,0 C80,-70 180,-70 230,-20 L214,2 L236,10 L206,24 C150,10 70,30 16,30 Z', '#8a5f3a') + path('M-22,40 L-36,104 L36,104 L22,40 Z', '#6f4a2c') + el(0, 24, 28, 50, '#a8794c') + circ(0, -30, 22, '#8a5f3a') + poly([(-8, -46), (0, -66), (8, -46)], YEL), x, y, s)
b = bg(SKY) + floor(500, '#a9cf86') + hawk(400, 90, .8) + rect(606, 250, 36, 254, WOOD, 4) + path('M620,330 L330,330', 'none', 16, WOOD) + circ(680, 260, 100, GREEN) + sparrow(400, 266, .58) + cat(190, 440, .95)
put('setup.g2.2', b + big(610, 60, 'hawk', 28) + big(180, 240, 'small bird', 28) + big(190, 560, 'cat', 28))
# experiment
b = bg('#f4e3c4') + floor(330) + cup(140, 300, 1.3, 'Morning') + cup(400, 300, 1.3, 'Afternoon') + cup(660, 300, 1.3, 'Evening') + ''.join(bean(400 + (i % 9 - 4) * 30 + (i // 9 % 2) * 14, 566 - i // 9 * 20, i * 37) for i in range(36)) + big(640, 560, 'beans', 28)
put('setup.e1.0', b)
for k, lab, n in (('a', 'Afternoon', 2), ('e', 'Evening', 3)):
    b = bg('#f4e3c4') + window(160, 40, 480, 300, k) + floor(390, WOOD) + cup(300, 440, 1.2, lab) + bean(300, 340, 30, 1.3) + arr(300, 356, 300, 384) + timer(560, 460, .95)
    put(f'setup.e1.{n}', b)
b = bg('#f4e3c4') + thin(260, 60, 260, 540, RED, 5) + big(260, 40, 'same edge', 27, RED)
for y, n in ((150, 'Morning'), (300, 'Afternoon'), (450, 'Evening')):
    b += rect(30, y - 30, 190, 60, WHITE, 8) + big(125, y + 9, n, 28) + bean(284, y, 0, 1.5) + bean(330, y, 0, 1.5) + arr(372, y, 560, y) + big(590, y + 9, '…', 40)
put('setup.e1.4', b)
b = bg('#f4e3c4'); xs = (30, 200, 320, 560, 770)
for i, t in enumerate(('Time', 'Beans', 'Which birds?', 'Any answers?')): b += rect(xs[i], 90, xs[i + 1] - xs[i], 76, '#cfe3dd', 0) + big((xs[i] + xs[i + 1]) / 2, 138, t, 27)
for j, t in enumerate(('Morning', 'Afternoon', 'Evening')):
    for i in range(4): b += rect(xs[i], 166 + j * 110, xs[i + 1] - xs[i], 110, WHITE, 0)
    b += big(115, 230 + j * 110, t, 27)
put('setup.e1.5', b + big(400, 50, 'Your table', 32))
b = bg('#f4e3c4') + cup(110, 130, 1) + cup(250, 130, 1) + cup(390, 130, 1) + big(250, 226, '3 cups', 28) + ''.join(bean(600 + (i % 7 - 3) * 30, 190 - i // 7 * 22, i * 41) for i in range(28)) + big(600, 236, 'beans', 28) + timer(180, 410, 1) + big(180, 540, 'timer, 5 minutes', 28) + window(460, 300, 280, 200, 'a') + big(600, 550, 'window', 28)
put('flow.e1', b)
# feather activity
def lying(**k): return g(feather(**k), 400, 300, 1.25, 90)
b = bg('#eef5ea') + lying() + tag(560, 90, 'soft strands', 500, 240) + tag(330, 510, 'stiff stem', 420, 302) + tag(160, 110, 'fluffy part', 200, 262)
put('setup.a1.0', b)
b = bg('#eef5ea') + g(feather(gap=True), 250, 310, 1.2) + tag(620, 120, 'gap', 318, 262) + arr(268, 420, 350, 380) + big(560, 420, 'from the stem', 28) + big(560, 456, 'out to the edge', 28) + thin(440, 412, 362, 388)
put('setup.a1.1', b)
b = bg('#eef5ea') + g(feather(), 500, 300, 1.2, 180) + ''.join(path(f'M{150},{y} q40,-16 80,0 q40,16 80,0', 'none', 5, '#4aa3df') + poly([(310, y - 9), (330, y + 2), (310, y + 9)], '#4aa3df') for y in (70, 110, 150)) + big(150, 210, 'your breath', 28) + tag(690, 210, 'fluffy part', 536, 110)
put('setup.a1.2', b)
# sunbird activity
b = bg('#e8f1f5') + floor(430) + path('M-60,120 L-60,0 Q-60,-40 -24,-60 L-24,-130 L24,-130 L24,-60 Q60,-40 60,0 L60,120 Z', '#f5fbff').replace('class="o"', 'class="o" transform="translate(300 330) scale(1.3)"')
b += f'<rect x="225" y="446" width="150" height="38" fill="#f08a24"/>' + path('M222,486 L378,486', 'none', 5) + tag(110, 370, 'juice', 240, 464) + big(300, 90, 'tall bottle', 28)
b += el(560, 500, 32, 20, '#c6ced8') + path('M590,500 L750,488', 'none', 9, '#9aa5b3') + big(640, 462, 'spoon', 28) + path('M420,552 L772,552', 'none', 13, '#e2557b') + big(600, 590, 'straw', 28)
put('setup.a2.0', b)
fl = path('M220,60 C240,260 340,300 360,500 L440,500 C460,300 560,260 580,60 C520,130 470,150 440,260 L432,440 L368,440 L360,260 C330,150 280,130 220,60 Z', '#e85a78') + path('M368,440 L362,300 L438,300 L432,440 Z', '#fbd3dc', 2) + path('M370,400 L430,400 L432,440 L368,440 Z', YEL, 3) + path('M400,500 L400,600', 'none', 18, '#4e8a3f')
put('setup.a2.2', bg(SKY) + fl + tag(650, 440, 'nectar', 424, 420) + big(400, 60, '?', 70, TEAL) + big(400, 110, 'Which beak?', 30) + big(130, 300, 'flower,', 28) + big(130, 334, 'cut open', 28))
# bird cafe
b = bg('#f1e6d0') + dish(210, 190, .95).replace('translate(210 190)', 'translate(210 190) rotate(-32)') + ''.join(g(path('M0,-18 Q16,8 0,14 Q-16,8 0,-18 Z', '#9fb9a8', 3), x, y) for x, y in ((92, 290), (74, 330), (104, 350))) + arr(300, 300, 440, 380)
b += dish(570, 460, 1) + rect(625, 190, 90, 130, '#c6ced8', 10) + path('M632,206 L596,226 L632,240 Z', '#c6ced8') + path('M598,232 Q570,330 570,440', 'none', 14, '#8fd0ee') + big(250, 70, '1  tip out old water', 28) + big(570, 560, '2  rinse, fill again', 28)
put('setup.a3.2', b)
# nest activity
b = bg('#f1e6d0') + f'<g transform="rotate(-9 400 400)">' + egg(370, 322, 1.3, '#a9a49a') + egg(432, 324, 1.3, '#a9a49a') + sticks(400, 380, 200, 76, 120, seed=12) + '</g>' + rect(0, 520, 800, 90, WOOD, 0) + arr(640, 440, 650, 330) + big(640, 490, 'lift a little', 28) + big(400, 130, 'Do they stay in?', 34, TEAL)
put('setup.a4.2', b)
b = bg('#fbf3df') + ''.join(thin(60 + i * 12, 190 - i % 3 * 14, 190 + i * 9, 120 + i % 4 * 12, ('#8a5a33', '#6f4526')[i % 2], 7) for i in range(7)) + big(150, 256, 'thin twigs', 28)
b += ''.join(path(f'M{350+i*9},205 q{i*3-12},-60 {i*5-16},-115', 'none', 4, '#c2a23e') for i in range(11)) + big(400, 256, 'dry grass', 28) + g(leafshape(f='#b98a4a'), 610, 150, .55, 50) + g(leafshape(f='#a4733a'), 690, 150, .5, 110) + big(650, 256, 'dry leaves', 28)
b += ''.join(path(f'M{70+i*6},{420+i*7} q40,{-50+i*9} 80,0 q40,{40-i*7} 70,-10', 'none', 3, '#9a6a3f') for i in range(8)) + big(150, 540, 'coconut fibre', 28) + egg(370, 430, 1, '#a9a49a', 70) + egg(430, 430, 1, '#a9a49a', 110) + big(400, 540, '2 stones as eggs', 28)
b += g(poly([(-12, -80), (-2, -80), (-2, 80), (-18, 80)], '#e0b070') + poly([(12, -80), (2, -80), (2, 80), (18, 80)], '#e0b070') + rect(-20, -24, 40, 12, '#8d97a8', 3), 650, 420, 1, 20) + big(650, 540, 'clothes peg', 28)
put('flow.a4', b)
# book
b = bg('#f1e6d0')
for i, (t, x, y) in enumerate((('1  colours', 50, 40), ('2  beak', 410, 40), ('3  doing', 50, 310), ('4  sounds', 410, 310))): b += rect(x, y, 340, 250, WHITE, 6) + big(x + 20, y + 40, t, 28, TEAL, 'start')
b += myna(210, 190, .72) + f'<clipPath id="bk"><rect x="440" y="100" width="290" height="180"/></clipPath><g clip-path="url(#bk)">' + myna(470, 330, 1.7, legs=False) + '</g>' + myna(200, 450, .6, rot=24) + grains(310, 530, 6, '#e0b560', 26) + big(580, 480, '6', 110)
put('setup.p1.2', b)
# challenge
wool = path('M60,470 C120,400 160,540 220,470 S320,400 360,480', 'none', 8, RED)
pen = g(rect(-90, -11, 180, 22, '#f2b632', 2) + poly([(90, -11), (124, 0), (90, 11)], '#f0d9b0') + poly([(114, -4), (124, 0), (114, 4)], INK), 540, 470, 1, -14)
b = bg('#fbf3df') + g(leafshape(), 200, 190, 1.1) + g(leafshape(), 420, 190, 1.1) + big(310, 372, 'two paper leaves', 28) + wool + big(210, 570, 'wool', 28) + pen + big(540, 570, 'pencil', 28) + circ(620, 200, 20, '#d9a85a') + circ(680, 210, 20, '#d9a85a') + big(650, 270, 'two chana', 28)
put('setup.c1.0', b)
def edge(t, k): a = -.55 * math.pi + t * 1.0; return (k * (62 * math.sin(math.pi * (.3 + .7 * t))), -58 + 160 * t)
def stitched(tip=0):
    pts = [edge(t / 6, -1) for t in range(6)] + [(0, 100)] + [edge(t / 6, 1) for t in range(5, -1, -1)]
    b = g(leafshape(f='#4f8d3c'), 6, -8) + leafshape()
    P = [(round(x * .88), round(y * .94)) for x, y in pts]
    b += ''.join(line([P[i], P[i + 1]], 5, 'stroke="#c8452f"') for i in range(0, len(P) - 1, 2)) + ''.join(circ(x, y, 4, WHITE) for x, y in P)
    return b, P
s, P = stitched()
b = bg('#fbf3df') + g(s, 320, 320, 2.1) + path(f'M{320+P[-1][0]*2.1:.0f},{320+P[-1][1]*2.1:.0f} C560,120 600,260 720,200', 'none', 9, RED) + tag(650, 420, 'holes in both leaves', 320 + P[9][0] * 2.1, 320 + P[9][1] * 2.1, 25) + big(640, 160, 'wool', 28) + big(120, 60, 'top stays open', 27, TEAL) + arr(170, 76, 280, 110)
put('setup.c1.1', b)
b = bg('#fbf3df') + circ(396, 158, 17, '#d9a85a') + circ(474, 180, 17, '#d9a85a') + g(s, 360, 330, 1.7, 24) + path('M560,150 Q650,220 640,330', 'none', 8, RED) + arr(641, 320, 634, 350) + big(620, 130, 'tip a little', 28) + big(130, 120, 'Do they', 30, TEAL) + big(130, 156, 'stay in?', 30, TEAL)
put('setup.c1.2', b)

b = bg('#e6cfa6') + big(400, 52, 'Which paper does each food go on?', 32) + paper(60, 90, 300, 220, '#cfe8c6', '', INK) + paper(440, 90, 300, 220, '#f4c7bd', '', INK)
b += big(210, 200, 'GOOD', 44, '#2c6b2f') + big(210, 244, 'for birds', 28, '#2c6b2f') + big(590, 200, 'NOT GOOD', 44, '#a3301f') + big(590, 244, 'for birds', 28, '#a3301f')
for x, n in ((90, 'rice'), (245, 'biscuit'), (400, 'banana'), (555, 'chip'), (710, 'salt')): b += el(x, 440, 68, 50, '#c9d0da') + el(x, 437, 56, 39, '#eef1f5') + big(x, 535, n, 29)
b += grains(90, 437, 24, WHITE, 46) + biscuit(245, 437, .95) + banana(400, 432, .85) + el(555, 437, 38, 24, '#f5c565', -14) + path('M526,442 Q552,424 584,430', 'none', 3, '#c98a2a') + path('M674,452 Q694,412 710,410 Q728,412 746,452 Q710,464 674,452Z', WHITE) + ''.join(dot(x, y, 2, '#9aa3b2') for x, y in ((700, 430), (716, 424), (708, 444), (726, 442), (690, 446)))
put('setup.a3.0', b)
os.makedirs(sys.argv[1], exist_ok=True)
for k, v in out.items():
    p = os.path.join(sys.argv[1], k + '.svg')
    if not os.path.exists(p) or open(p).read() != v: open(p, 'w').write(v)

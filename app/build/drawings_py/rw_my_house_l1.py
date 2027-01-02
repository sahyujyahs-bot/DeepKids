import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, poly, el, g, INK
from l45_h4 import rect, path, dashed, thin
from l5_two_strands import big
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
SKIN, HAIR, SKY, GRASS, CREAM, ROOF, MUD, WATER, BAM, STEEL, CARD, WARM, COOL = '#a9714b', '#2b2140', '#d8ecf8', '#8cbf63', '#fbe9cf', '#c4532c', '#b9804f', '#7cc4ee', '#c9b25a', '#c9ced8', '#d9a765', '#e4572e', '#2f7fc4'
def put(k, *b): open(f'{O}/{k}.svg', 'w').write(wrap(''.join(b)))
def even(b): return b.replace('class="o"', 'class="o" vector-effect="non-scaling-stroke"')
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def flat(x, y, w, h, f, op=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" opacity="{op}"/>'
def fp(pts, f, op=1): return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}" opacity="{op}"/>'
def ln(d, w, c): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def arr(x1, y1, x2, y2, c, w=8):
    L = math.hypot(x2-x1, y2-y1); ux, uy = (x2-x1)/L, (y2-y1)/L; bx, by = x2-ux*24, y2-uy*24
    return thin(x1, y1, bx, by, c, w) + fp([(x2, y2), (round(bx-uy*15), round(by+ux*15)), (round(bx+uy*15), round(by-ux*15))], c)
def sun(x, y, r=42): return ''.join(thin(x+math.cos(a)*(r+10), y+math.sin(a)*(r+10), x+math.cos(a)*(r+26), y+math.sin(a)*(r+26), '#e8943a', 5) for a in [i*math.pi/5 for i in range(10)]) + circ(x, y, r, '#f6c744')
def rain(x0, y0, w, h, n, dx=-8, seed=1):
    R = random.Random(seed); return ''.join(thin(x, y, x+dx, y+24, COOL, 4) for x, y in [(x0+R.random()*w, y0+R.random()*h) for _ in range(n)])
def lab(x, y, s, n=30, a='middle', c=INK): return big(x, y, s, n, c, a)
def q(x, y, n=90): return big(x, y, '?', n, '#8a4fb0')
def head(x, y, r=32, face=True, bun=True, hair=HAIR, grey=False):
    b = (circ(x+r*.75, y-r*.8, r*.38, hair) if bun else '') + circ(x, y, r, SKIN) + f'<path class="o" d="M{x-r},{y-2} A{r},{r} 0 0 1 {x+r},{y-2} Q{x+r*.3},{y-r*.62} {x-r*.2},{y-r*.5} Q{x-r*.7},{y-r*.4} {x-r},{y-2}Z" fill="{hair}"/>'
    return b + (dot(x-r*.34, y+4, 4) + dot(x+r*.34, y+4, 4) + path(f'M{x-r*.3},{y+r*.45} Q{x},{y+r*.66} {x+r*.3},{y+r*.45}', 'none', 3) if face else '')
def stand(x, y, arms, shirt='#f2912f', s=1, bun=True, pants='#6a5496'):
    b = ln('M-13,-70 L-15,-6', 16, pants) + ln('M13,-70 L15,-6', 16, pants) + rect(-30, -140, 60, 80, shirt, 14)
    for sx, (ax, ay) in zip((-1, 1), arms): b += ln(f'M{sx*24},-126 L{ax},{ay}', 12, SKIN) + circ(ax, ay, 9, SKIN)
    return g(even(b + head(0, -172, 32, bun=bun)), x, y, s)
def sit(x, y, arms=((-34, -24), (34, -24)), shirt='#f2912f', s=1, bun=True, pants='#6a5496'):
    b = el(0, -10, 62, 18, pants) + rect(-30, -96, 60, 84, shirt, 14)
    for sx, (ax, ay) in zip((-1, 1), arms): b += ln(f'M{sx*24},-80 L{ax},{ay}', 12, SKIN) + circ(ax, ay, 9, SKIN)
    return g(even(b + head(0, -128, 32, bun=bun)), x, y, s)
def asleep(x, y, c, s=1): return g(even(rect(-30, 4, 250, 18, '#c0392b', 6) + rect(-28, -16, 62, 22, '#fff', 8) + circ(6, -20, 24, SKIN) + path('M-16,-26 A24,24 0 0 1 20,-40 Q8,-34 2,-28 Q-8,-20 -16,-26Z', HAIR) + thin(-4, -16, 4, -14, INK, 3) + thin(12, -14, 20, -16, INK, 3) + rect(32, -30, 184, 36, c, 16)), x, y, s)
def win(x, y, w=90, h=90, f='#bfe3f6', shut=True): return rect(x, y, w, h, f, 2) + (thin(x+w/2, y, x+w/2, y+h, INK, 4) + thin(x, y+h/2, x+w, y+h/2, INK, 4) if shut else '')
def pot(x, y, s=1): return g(even(rect(-44, -44, 88, 44, STEEL, 8) + rect(-52, -52, 104, 12, '#aab1bf', 6) + rect(-62, -38, 16, 9, INK, 3) + rect(46, -38, 16, 9, INK, 3)), x, y, s)
def stove(x, y, s=1): return g(even(rect(-62, -18, 124, 18, '#4a4f66', 4) + dot(-30, -9, 5, '#fff') + dot(30, -9, 5, '#fff')), x, y, s)
def steam(x, y, h=70, c='#9aa6b8', n=3): return ''.join(f'<path d="M{x+k*24},{y} q12,{-h*.25} 0,{-h*.5} q-12,{-h*.25} 0,{-h*.5}" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for k in range(-(n//2), n-n//2))
def bucket(x, y, s=1): return g(even(path('M-34,-58 Q0,-108 34,-58', 'none', 4) + poly([(-36, -58), (36, -58), (26, 0), (-26, 0)], '#4f8fd6') + el(0, -58, 36, 9, '#cfe9f7')), x, y, s)
def spoon(x, y, s=1, rot=0): return g(even(el(0, 0, 18, 24, STEEL) + rect(-4, 22, 8, 90, STEEL, 4)), x, y, s, rot)
def pencil(x, y, s=1, rot=30): return g(even(rect(-10, -80, 20, 130, '#f2c03a', 2) + rect(-10, -96, 20, 18, '#e88a9a', 4) + poly([(-10, 50), (10, 50), (0, 78)], '#f4d9b0') + poly([(-4, 67), (4, 67), (0, 78)], INK)), x, y, s, rot)
def cray(x, y, f): return rect(x-15, y-46, 30, 100, f, 4) + poly([(x-15, y-46), (x+15, y-46), (x, y-80)], f)
def fan(x, y, s=1, face=-1):  # a table fan seen from the side, blowing to the left
    return g(even(rect(-8, 0, 16, 130, '#2f8f86', 4) + el(0, 136, 54, 14, '#2f8f86') + rect(14, -22, 46, 44, '#2f8f86', 10) + el(0, 0, 20, 78, '#dbeefa') + el(0, -36, 10, 34, '#8fb6d9') + el(0, 36, 10, 34, '#8fb6d9') + circ(0, 0, 8, INK)), x*1, y, s)
def paper(x, y, w, h, body='', rot=0): return g(rect(0, 0, w, h, '#fffdf7', 4) + body, x, y, 1, rot)
def tree(x, y, s=1): return g(even(rect(-9, -90, 18, 90, '#8c5a2b', 2) + circ(-30, -110, 36, GRASS) + circ(30, -112, 36, GRASS) + circ(0, -146, 42, '#6fae4e')), x, y, s)
# ---- houses, feet of the house at 0,0
def kerala(s=1):
    b = rect(-90, -96, 180, 96, CREAM, 0) + rect(-18, -70, 36, 70, '#7a4a28', 2) + win(-76, -72, 40, 40) + win(38, -72, 40, 40)
    b += poly([(-136, -84), (0, -236), (136, -84)], ROOF)
    for k in range(1, 5): b += thin(-136+k*27, -84-k*30, 136-k*27, -84-k*30, '#7e2f16', 3)
    return even(b)
def bamwall(x, y, w, h): return rect(x, y, w, h, '#dcc873', 0) + ''.join(thin(x+k, y+2, x+k, y+h-2, '#8f7c2e', 3) for k in range(14, int(w), 14))
def stilt(legs=100, ladder=True):
    b = ''.join(rect(x, -legs, 12, legs, BAM, 2) for x in (-98, -36, 24, 86)) + rect(-116, -legs-12, 232, 16, '#a5893a', 3) + bamwall(-92, -legs-92, 184, 80) + rect(-16, -legs-76, 34, 64, '#5b3a1e', 2)
    b += poly([(-130, -legs-84), (-70, -legs-160), (70, -legs-160), (130, -legs-84)], '#c79a45') + ''.join(thin(x, -legs-88, x*.55, -legs-156, '#8a6420', 3) for x in range(-110, 111, 22))
    if ladder: b += thin(-16, -legs, -40, 0, INK, 6) + thin(18, -legs, -6, 0, INK, 6) + ''.join(thin(-16-24*t, -legs+legs*t, 18-24*t, -legs+legs*t, INK, 5) for t in (.2, .4, .6, .8))
    return even(b)
def ladakh():
    R = random.Random(4); b = rect(-104, -150, 208, 150, '#d8cbb8', 0)
    for r in range(5):
        for c in range(7): b += f'<ellipse cx="{-88+c*29+(r%2)*6}" cy="{-136+r*30}" rx="{12+R.random()*2:.0f}" ry="10" fill="#b5a791" stroke="#7d705c" stroke-width="2"/>'
    return even(b + rect(-116, -166, 232, 20, '#7a5a38', 2) + win(-76, -112, 30, 34, '#f8dd7a') + win(46, -112, 30, 34, '#f8dd7a') + rect(-20, -62, 40, 62, '#5b3a1e', 2))
def thar():
    return even(rect(-120, -112, 240, 112, '#cf9a5d', 0) + rect(-128, -126, 256, 18, '#b98247', 2) + rect(-20, -72, 40, 72, '#6a4322', 2) + win(-90, -80, 30, 30, '#6a4322', False) + win(60, -80, 30, 30, '#6a4322', False) + rect(-60, -146, 84, 8, '#f4e6c8', 2) + thin(-56, -138, -56, -126, INK, 4) + thin(20, -138, 20, -126, INK, 4))
def panel(x, y, w, h, sky, gr, body): return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + flat(0, 0, w, h, sky) + flat(0, h-50, w, 50, gr) + body + '</svg>' + rect(x, y, w, h, 'none', 6)
def snow(x0, y0, w, h, n, seed=2):
    R = random.Random(seed); return ''.join(dot(x0+R.random()*w, y0+R.random()*h, 5, '#fff') for _ in range(n))
def four(names=True):
    h = 232; o = ''
    P = [(14, 14, '#b9c9d8', GRASS, rain(0, 0, 380, 190, 40) + g(kerala(), 190, h-32, .78), 'Kerala: heavy rain'),
         (406, 14, SKY, '#8cbf63', flat(0, h-62, 380, 62, WATER) + g(stilt(96), 190, h-16, .78), 'Assam: floods'),
         (14, 308, '#aebfd4', '#f4f8fc', g(ladakh(), 190, h-32, .98) + snow(0, 0, 380, 190, 34), 'Ladakh: cold winters'),
         (406, 308, '#fbe7a6', '#e6c684', sun(324, 46, 24) + g(thar(), 178, h-32, 1), 'The Thar: hot and dry')]
    for x, y, a, b, c, n in P: o += panel(x, y, 380, h, a, b, c) + (lab(x+190, y+h+36, n, 29) if names else '')
    return o
# ---- rooms
def room(x, y, w, h, gaps=(), wall='#b98a5e', inside='#fbf3df', t=22):  # a room cut open from the side; gaps = ('L', y0, y1)
    b = flat(x, y, w, h, inside) + rect(x-t, y-t, w+2*t, t, wall, 2) + rect(x-t, y+h, w+2*t, t, wall, 2)
    for side, sx in (('L', x-t), ('R', x+w)):
        c = y
        for s, a, z in sorted(k for k in gaps if k[0] == side): b += rect(sx, c, t, a-c, wall, 2); c = z
        b += rect(sx, c, t, y+h-c, wall, 2)
    return b
put('hook', bg(SKY), tree(70, 470, 1.1), ''.join(path(f'M{x},{y} q16,-14 30,0 q-14,14 -30,0Z', '#6fae4e', 3) for x, y in ((120, 230), (150, 180), (30, 190), (136, 300))), room(190, 110, 560, 400, [('L', 190, 330)]), rect(742, 250, 16, 260, '#7a4a28', 3), dot(738, 390, 7), lab(660, 300, 'shut door', 28), lab(300, 176, 'open window', 28), arr(40, 120, 140, 120, COOL), lab(94, 96, 'breeze', 28, c=COOL), lab(300, 250, '', 26), sit(470, 500, ((-60, -30), (50, -24)), s=1.35).replace(path('M-9.6,-113.6 Q0,-106.88 9.6,-113.6', 'none', 3).replace('class="o"', 'class="o" vector-effect="non-scaling-stroke"'), path('M-9,-110 Q0,-117 9,-110', 'none', 3)), ''.join(path(f'M{x},{y} q7,12 0,16 q-7,-4 0,-16Z', WATER, 2) for x, y in ((404, 300), (420, 352), (538, 352))))
put('summary', four(False).replace('y="308"', 'y="330"'))
put('setup.a2.1', four())
umb = lambda x, y, s=1: g(even(path('M-120,0 A120,92 0 0 1 120,0 Q90,-18 60,0 Q30,-18 0,0 Q-30,-18 -60,0 Q-90,-18 -120,0Z', '#c0392b') + thin(0, 0, 0, 110, INK, 6)), x, y, s)
def slant():
    o = ''; R = random.Random(5)
    for _ in range(95):
        x, y = R.random()*860, R.random()*470
        if 290 < x < 590 and 150 < y < 330 - (x-400)*.2: continue
        o += thin(x, y, x-26, y+22, COOL, 4)
    return o
put('expl.0.0', bg('#cfdbe6'), flat(0, 500, 800, 100, GRASS), slant(), umb(440, 232, 1.35), stand(375, 510, ((-30, -90), (52, -118)), s=1.25), *[thin(x, y, x-26, y+22, COOL, 4) for x, y in ((420, 430), (392, 462), (440, 470), (366, 440), (350, 478))], lab(150, 560, 'wind', 32), arr(330, 550, 210, 550, COOL), lab(590, 330, 'dry', 32), lab(590, 470, 'wet', 32), thin(560, 320, 455, 300, INK, 3), thin(555, 460, 430, 455, INK, 3))
glow = lambda x, y, rx, ry: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f8b66a" opacity=".55"/>'
put('expl.0.1', bg('#33406e'), flat(0, 500, 800, 100, '#55624f'), circ(90, 80, 30, '#fff3c4'), glow(190, 380, 60, 120), glow(290, 350, 46, 34), glow(350, 330, 24, 18), stand(170, 510, ((-20, -96), (20, -96)), s=1.15), *[path(f'M20,{y} Q70,{y-16} 110,{y}', 'none', 5, '#dcebff') for y in (290, 350, 410)], big(180, 220, 'wind blows the', 28, '#fff'), big(180, 252, 'warm air away', 28, '#fff'), poly([(410, 250), (600, 130), (790, 250)], ROOF), room(450, 250, 300, 250, inside='#4d5a86', wall='#d8b98c'), glow(600, 390, 140, 104), stand(600, 498, ((-22, -96), (22, -96)), s=.9), big(600, 288, 'warm air stays', 28, '#fff'), big(400, 565, 'orange = warm air', 28, '#fff'))
put('expl.1.0', bg(SKY), flat(0, 540, 800, 60, GRASS), room(40, 60, 720, 480), thin(400, 60, 400, 540, INK, 8), thin(40, 300, 760, 300, INK, 8), *[lab(x, y, s, 30) for x, y, s in ((210, 104, 'cooking'), (580, 104, 'washing'), (210, 344, 'sleeping'), (580, 344, 'sitting together'))],
    rect(60, 234, 320, 62, '#e6b85c', 2), stove(160, 234), pot(160, 214, .9), steam(160, 160, 34), path('M300,234 L300,180 L336,180 L336,196', 'none', 9, '#7d8798'), el(330, 234, 34, 8, WATER), lab(318, 166, 'tap', 25),
    bucket(500, 290, 1.1), path('M660,140 L660,170 L630,170 L630,184', 'none', 9, '#7d8798'), rect(600, 276, 70, 14, '#4a4f66', 4), *[thin(x, 278, x, 288, '#fff', 3) for x in (612, 624, 636, 648, 660)], lab(690, 258, 'drain', 25), thin(686, 264, 660, 276, INK, 3), *[thin(x, 192, x, 268, WATER, 4) for x in (624, 634)],
    asleep(110, 500, '#3aa39a', 1), sit(500, 520, s=.86, shirt='#4f8fd6', bun=False), sit(670, 520, s=.86), rect(560, 510, 50, 16, '#b98a5e', 3), rect(566, 490, 14, 20, STEEL, 3), rect(590, 490, 14, 20, STEEL, 3))
put('expl.2', f'<defs><linearGradient id="d"><stop offset="0" stop-color="#fbf0cf"/><stop offset=".45" stop-color="#c9b48c"/><stop offset="1" stop-color="#4f4653"/></linearGradient></defs>', '<rect width="800" height="600" fill="url(#d)"/>', thin(0, 400, 800, 400, INK, 4), win(80, 110, 150, 180, '#fff7c2'), fp([(80, 290), (230, 290), (380, 540), (180, 540)], '#fff3a0', .45), poly([(150, 450), (320, 450), (380, 540), (180, 540)], '#fff3a0'), lab(270, 505, 'bright', 32), lab(470, 480, 'dim', 32), big(690, 480, 'dimmest', 32, '#fff'), stand(470, 420, ((-40, -84), (30, -84)), s=.9), rect(418, 318, 40, 50, '#4f8fd6', 3))
def rays(x0, y0, n, land, c='#f2a516'): return ''
put('expl.2.0', bg('#cfe8f6'), flat(0, 520, 800, 80, GRASS), sun(80, 70, 40), flat(330, 120, 420, 380, '#a89a8f'), fp([(330, 190), (330, 330), (610, 500), (440, 500), (330, 410)], '#fff3a0', 0), fp([(330, 200), (330, 320), (478, 500), (625, 500)], '#fff6b8', .9), room(330, 120, 420, 380, [('L', 200, 320)], inside='none'), *[arr(x1, y1, x2, y2, '#f2a516', 7) for x1, y1, x2, y2 in ((150, 66, 600, 494), (150, 122, 480, 494))], *[arr(x1, y1, 300, y1+(300-x1)*1, '#f2a516', 7) for x1, y1 in ((120, 215), (110, 305))], arr(190, 0, 322, 92, '#f2a516', 7) if 0 else '', stand(700, 498, ((-20, -96), (20, -96)), s=.8), lab(560, 562, 'bright floor', 30), big(660, 210, 'dim corner', 30, '#fff'), lab(60, 562, 'light from the Sun', 26, 'start'), lab(216, 200, '', 30), lab(150, 485, 'stopped', 27), lab(150, 513, 'by the wall', 27))
put('expl.3', bg('#cfe8f6'), flat(0, 520, 800, 80, GRASS), room(180, 90, 560, 410, [('L', 150, 270)], wall='#f4f1ea', inside='#d9cdbd'), arr(60, 110, 420, 492, '#f2a516', 8), arr(420, 492, 732, 300, '#f2a516', 7), arr(732, 300, 610, 112, '#f2a516', 5), dot(420, 496, 9, WARM), dot(736, 300, 9, WARM), lab(420, 560, 'bounces off the floor', 28), lab(655, 440, 'bounces', 28), lab(655, 470, 'off the wall', 28), lab(470, 160, 'a little light', 28), lab(470, 192, 'gets here', 28), lab(70, 90, 'light', 30))
def tworoom(x, wall, ins, t1, t2, cc):
    return room(x, 130, 310, 330, [('L', 180, 290)], wall=wall, inside=ins) + fp([(x, 190), (x, 280), (x+110, 460), (x+200, 460)], '#fff3a0', .85) + stand(x+262, 458, ((-18, -96), (18, -96)), s=.72) + lab(x+155, 90, t1, 30) + lab(x+155, 540, t2, 30) + arr(x+150, 452, x+290, 250, '#f2a516', cc)
put('expl.3.0', tworoom(50, '#fdfdfb', '#fbf6e6', 'white walls', 'bright corner', 9), tworoom(450, '#4a3f4f', '#6d6070', 'dark walls', 'dark corner', 3))
def dots(x, y, w, h, n, seed=3, c='#6fb2df'):
    R = random.Random(seed); return ''.join(dot(round(x+14+R.random()*(w-28)), round(y+14+R.random()*(h-28)), 5, c) for _ in range(n))
put('expl.4', room(80, 90, 640, 400), dots(80, 90, 640, 400, 190), stand(400, 488, ((-22, -96), (80, -150)), s=1.35), lab(400, 50, 'This room is full of air.', 34), lab(400, 565, 'Each blue dot stands for some of the air.', 30))
def glass(x, y, rot, full):
    return g(f'<path class="o" d="M-55,-80 L55,-80 L66,80 L-66,80Z" fill="{"#fff6e0" if full else "#a9dbf5"}"/>' + (dots(-55, -80, 110, 160, 26) if full else ''), x, y, 1, rot)
def tub(x): return path(f'M{x},150 L{x+330},150 L{x+290},500 L{x+40},500Z', '#eef3f6') + path(f'M{x+5},210 L{x+325},210 L{x+290},500 L{x+40},500Z', WATER)
put('expl.4.0', tub(40), glass(205, 340, 0, True), lab(205, 60, 'glass straight', 30), lab(205, 96, 'full of air', 30), tub(430), glass(595, 380, 62, False), *[circ(x, y, r, '#fff6e0') for x, y, r in ((520, 270, 13), (545, 235, 10), (500, 230, 9), (530, 320, 9))], lab(595, 60, 'glass tilted', 30), lab(595, 96, 'air bubbles out', 30), arr(660, 480, 612, 420, COOL, 7), lab(205, 555, 'water stays out', 30), lab(595, 555, 'water goes in', 30))
def airroom(x, two):
    gp = [('L', 250, 350)] + ([('R', 250, 350)] if two else [])
    b = room(x, 160, 250, 300, gp) + dots(x, 160, 250, 300, 50, 7)
    b += lab(x+125, 110, 'two openings' if two else 'one opening', 30)
    if two: b += ''.join(arr(x-60, y, x+310, y+4, COOL, 8) for y in (280, 320))
    else: b += path(f'M{x-50},275 L{x+20},275 Q{x+52},300 {x+20},325 L{x-20},325', 'none', 7, COOL) + fp([(x-44, 325), (x-20, 311), (x-20, 339)], COOL)
    return b + lab(x+125, 535, 'a breeze goes through' if two else 'most of the air stays', 29 if two else 29)
put('expl.4.1', airroom(85, False), airroom(470, True))
put('expl.5', bg('#4d5573'), el(400, 540, 150, 30, '#c58f3a'), rect(376, 490, 48, 46, '#c58f3a', 8), thin(400, 492, 400, 330, '#7a4a28', 9), dot(400, 326, 9, '#ff7a2a'), ''.join(f'<path d="M400,314 C{400+k},250 {400-k},190 {400+k*.6},120 S400,60 {400+k*1.4},20" fill="none" stroke="#e5e9f2" stroke-width="{w}" stroke-linecap="round" opacity=".8"/>' for k, w in ((28, 9), (-16, 6))), big(560, 334, 'hot tip', 32, '#fff', 'start'), thin(550, 326, 420, 326, '#fff', 3), big(530, 130, 'smoke goes up', 32, '#fff', 'start'))
put('expl.5.0', bg(SKY), flat(0, 530, 800, 70, GRASS), room(150, 110, 500, 400, [('R', 130, 180), ('L', 320, 510)]), fp([(150, 110), (650, 110), (650, 230), (150, 230)], '#f5a07a', .5), arr(40, 440, 250, 440, COOL, 9), *[arr(x, 400, x, 260, WARM, 8) for x in (360, 440)], arr(520, 160, 755, 154, WARM, 9), stand(540, 508, ((-20, -96), (20, -96)), s=1.05), lab(330, 185, 'warm air', 30), lab(268, 488, 'cooler air', 30), lab(700, 70, 'ventilator', 28), thin(690, 80, 664, 126, INK, 3), lab(70, 300, 'door', 28), thin(90, 308, 132, 334, INK, 3))
put('expl.6', bg('#3d4a7a'), flat(0, 400, 800, 200, '#5a6493'), win(320, 70, 160, 150, '#1f2856'), circ(440, 110, 18, '#fff3c4'), asleep(90, 420, '#3aa39a', 1.15), asleep(440, 420, '#e0a63a', 1.15), asleep(120, 530, '#c86a8e', 1.05), asleep(460, 530, '#7ab04e', 1.05), big(400, 270, 'The window is shut all night.', 32, '#fff'))
cloud = lambda x, y, s, f: g(even(path('M-60,20 Q-90,-10 -52,-24 Q-40,-62 0,-46 Q36,-66 52,-26 Q92,-14 62,20Z', f)), x, y, s)
mould = ''.join(dot(x, y, r, c) for x, y, r, c in [(random.Random(i).randint(600, 700), random.Random(i+50).randint(120, 230), 5+i % 4*3, ('#4f8a3c', '#2f5a2a', '#7aa85a')[i % 3]) for i in range(34)])
put('expl.6.0', room(60, 70, 680, 420, inside='#e6e0cf'), win(330, 110, 110, 110), rect(90, 400, 190, 90, '#e6b85c', 2), rect(130, 364, 110, 36, '#c0703c', 4), poly([(160, 400), (172, 374), (185, 392), (198, 370), (212, 400)], '#ff9a2a'), pot(185, 364, .8), cloud(150, 210, .9, '#8e8a93'), cloud(232, 150, .8, '#a5a1aa'), steam(236, 310, 60), lab(300, 300, 'steam', 28), lab(150, 264, 'smoke', 28), stand(480, 488, ((-20, -96), (20, -96)), s=1.1), *[arr(506, y, 560, y-14+k*16, '#7c8aa6', 5) for k, y in enumerate((306, 318))], lab(570, 364, 'breath', 28), flat(590, 105, 130, 140, '#b9ab8c', .8), mould, lab(655, 284, 'mould', 28), lab(385, 258, 'shut', 27), lab(400, 565, 'Nothing can get out of this room.', 30))
def drips(n): return ''.join(path(f'M{x},{y} q7,12 0,16 q-7,-4 0,-16Z', WATER, 2) for x, y in n)
put('expl.7', bg('#b9c9d8'), cloud(160, 70, 1.5, '#8d9aae'), cloud(400, 56, 1.6, '#8d9aae'), cloud(640, 70, 1.5, '#8d9aae'), flat(0, 500, 800, 100, GRASS), rain(20, 110, 760, 380, 110), g(kerala(), 400, 520, 1.55), arr(350, 190, 215, 340, COOL, 9), arr(450, 190, 585, 340, COOL, 9), *[arr(x, 400, x, 480, COOL, 7) for x in (180, 620)], lab(400, 568, 'The water runs down the steep roof and off the edge.', 27))
put('expl.7.0', bg(SKY), flat(0, 380, 800, 220, WATER), *[path(f'M{x},{y} q20,-10 40,0 t40,0', 'none', 4, '#fff') for x, y in ((40, 440), (640, 430), (90, 530), (610, 540))], g(stilt(140), 400, 520, 1.45), flat(214, 430, 372, 92, WATER, .55), arr(60, 480, 190, 480, COOL, 9), arr(620, 480, 750, 480, COOL, 9), lab(110, 570, 'flood water', 30), lab(690, 290, 'dry floor', 30), thin(630, 300, 570, 312, INK, 3), lab(690, 370, 'stilts', 30), thin(640, 364, 548, 380, INK, 3))
put('expl.8', bg('#fbe7a6'), sun(70, 90, 40), flat(0, 480, 800, 120, '#e6c684'), rect(230, 140, 12, 340, STEEL, 0), flat(246, 140, 130, 340, '#f5a07a', .7), *[arr(120, y, 226, y, WARM, 8) for y in (240, 340, 440)], *[arr(250, y, 350, y, WARM, 8) for y in (240, 340, 440)], lab(236, 120, 'thin tin', 30), lab(312, 520, 'hot room', 30), rect(530, 140, 110, 340, '#b9804f', 0), flat(532, 142, 42, 336, '#e4572e', .55), flat(642, 140, 130, 340, '#cfe6f7'), *[arr(430, y, 574, y, WARM, 8) for y in (240, 340, 440)], lab(585, 120, 'thick mud', 30), lab(700, 520, 'cool room', 30), lab(400, 572, 'Red arrows are heat. It is noon in both pictures.', 28))
put('expl.8.0', bg('#fbe7a6'), sun(90, 90, 44), flat(0, 480, 800, 120, '#e6c684'), rect(150, 200, 500, 280, '#b9804f', 2), rect(220, 260, 360, 220, '#cfe6f7', 2), flat(152, 202, 496, 24, '#e4572e', .5), flat(152, 202, 26, 276, '#e4572e', .5), flat(622, 202, 26, 276, '#e4572e', .5), sit(400, 474, s=.85), lab(400, 298, 'cool room', 30), arr(60, 340, 176, 340, WARM, 8), arr(740, 340, 626, 340, WARM, 8), arr(300, 110, 300, 224, WARM, 8), rect(430, 170, 130, 10, '#f4e6c8', 2), thin(436, 180, 436, 198, INK, 5), thin(554, 180, 554, 198, INK, 5), lab(495, 150, 'bed for the night', 27), lab(690, 250, 'heat', 28, c=WARM), lab(400, 536, 'thick mud walls, flat roof', 30), thin(260, 510, 200, 420, INK, 3))
put('expl.8.1', bg('#aebfd4'), flat(0, 480, 800, 120, '#f4f8fc'), snow(0, 0, 800, 470, 60), rect(150, 180, 500, 300, '#cbbda6', 2), *[f'<ellipse cx="{x}" cy="{y}" rx="24" ry="14" fill="#a99a82" stroke="#7d705c" stroke-width="2"/>' for x in (186, 614) for y in range(205, 480, 34)], rect(224, 236, 352, 244, '#f9cf94', 2), rect(150, 300, 74, 46, '#bfe3f6', 2), lab(74, 276, 'small', 27), lab(74, 306, 'window', 27), sit(350, 474, s=1, shirt='#8a4fb0'), sit(480, 474, s=1, shirt='#4f8fd6', bun=False), lab(400, 284, 'warm room', 30), arr(560, 400, 612, 400, WARM, 7), arr(400, 250, 400, 206, WARM, 7) , lab(400, 540, 'thick walls of stone and mud', 30), thin(600, 515, 622, 470, INK, 3), lab(724, 380, 'warmth', 25, c=WARM), lab(724, 408, 'goes out', 25, c=WARM), lab(724, 436, 'slowly', 25, c=WARM))
mudh = even(rect(-80, -90, 160, 90, MUD, 0) + rect(-18, -66, 36, 66, '#5b3a1e', 2) + poly([(-112, -80), (0, -180), (112, -80)], '#c79a45') + ''.join(thin(x, -84, x*.2, -166, '#8a6420', 3) for x in range(-90, 91, 20)))
cemh = even(rect(-90, -120, 180, 120, '#c9ced8', 0) + rect(-102, -136, 204, 18, '#9aa2b0', 2) + rect(-18, -70, 36, 70, '#7a4a28', 2) + win(-74, -88, 36, 36) + win(38, -88, 36, 36))
put('expl.10.0', g(mudh, 205, 250, 1.1), g(cemh, 600, 250, 1.1), lab(205, 300, 'mud house', 34), lab(600, 300, 'cement house', 34), thin(402, 40, 402, 570, INK, 3), *[circ(x, y, 12, c) for x in (34, 426) for y, c in ((346, '#5fae4a'), (396, '#5fae4a'), (446, WARM), (516, WARM))], *[lab(x, y+9, s, 26, 'start') for x, y, s in ((58, 346, 'cool at noon'), (58, 396, 'costs little'), (58, 446, 'needs new mud'), (58, 476, 'every year'), (58, 516, 'a big flood can'), (58, 546, 'wash a wall away'), (450, 346, 'strong in storms'), (450, 396, 'lasts many years'), (450, 446, 'gets hot, costs more'), (450, 516, 'making cement'), (450, 546, 'warms the Earth'))], lab(300, 590, '', 24))
R = random.Random(8); flakes = ''
for r in range(9):
    for c in range(7):
        x, y = 262+c*40+(r % 2)*18, 112+r*46; flakes += g(poly([(-15, -4), (-4, -15), (13, -8), (15, 8), (-2, 15), (-14, 8)], '#fff'), x, y, 1, R.randint(0, 90)).replace('class="o"', 'class="o" style="stroke-width:2"')
put('expl.12.0', bg('#f9cf94'), flat(0, 0, 250, 600, '#7f95b8'), rect(240, 80, 310, 440, '#a9dbf5', 2), flakes, flat(0, 0, 800, 78, '#fff6e0'), flat(0, 522, 800, 78, '#fff6e0'), big(120, 300, 'cold', 34, '#fff'), big(120, 340, 'outside', 34, '#fff'), lab(680, 200, 'warm', 34), lab(680, 240, 'inside', 34), *[arr(660, y, 470, y, WARM, 8) for y in (330, 430)], lab(395, 56, 'a snow wall, very close', 30), lab(230, 568, 'white = ice', 30), lab(530, 568, 'blue = trapped air', 30))
def rat(x, y, s=1): return g(even(path('M60,6 Q110,20 130,-4', 'none', 6, '#9a8576') + el(10, 0, 56, 28, '#8b7768') + el(-44, 2, 26, 20, '#8b7768') + circ(-34, -18, 11, '#c9a59a') + dot(-54, -2, 4) + dot(-70, 6, 5) + thin(-66, 8, -88, 2, INK, 2) + thin(-66, 10, -88, 14, INK, 2)), x, y, s)
put('expl.13.1', bg('#fbe7a6'), sun(660, 80, 44), rect(-10, 200, 820, 420, '#a9744a', 0), flat(0, 202, 800, 44, '#e4572e', .5), *[path(f'M{x},200 q6,-24 2,-34 M{x+8},200 q8,-16 14,-24', 'none', 4, '#5f9a3e') for x in range(20, 800, 60) if not 110 < x < 230], ''.join(f'<path d="M170,196 Q190,360 400,440" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="butt"/>' for w, c in ((74, INK), (66, '#4a3020'))), el(460, 450, 150, 76, '#4a3020'), flat(330, 410, 60, 60, '#4a3020'), el(470, 500, 100, 16, '#d9c07a'), rat(440, 474, .85), *[arr(x, 120, x, 236, WARM, 8) for x in (360, 500)], lab(590, 300, 'hot soil on top', 28) if 0 else big(640, 290, 'hot on top', 32, '#fff'), big(690, 460, 'cool here', 32, '#fff'), lab(430, 100, 'heat of the Sun', 30, c=WARM), big(120, 400, 'burrow', 32, '#fff'))
# ---- the box house
def box3(x, y, s=1, strip=True):
    b = poly([(0, 0), (360, 0), (360, 150), (0, 150)], CARD) + poly([(360, 0), (480, -90), (480, 60), (360, 150)], '#bd8a4a') + poly([(0, 0), (120, -90), (480, -90), (360, 0)], '#e6bd83') + poly([(62, -16), (146, -76), (424, -76), (340, -16)], '#dcf0fa')
    b += f'<ellipse class="o" cx="420" cy="30" rx="26" ry="36" fill="#2b2140" transform="skewY(0)"/>'
    return g(b, x, y, s)
def cut(x, y, w, h, two, strip=True):  # the box cut open from the side
    gp = [('R', y+h*.35, y+h*.35+70)] + ([('L', y+h*.35, y+h*.35+70)] if two else [])
    b = room(x, y, w, h, gp, wall=CARD, inside='#fffaf0', t=14) + rect(x+70, y-14, w-140, 14, '#bfe3f6', 2)
    return b + (rect(x+w/2-9, y, 18, h*.74, '#f49ab8', 2) if strip else '')
def dist(x1, x2, y, s='30 centimetres'): return thin(x1, y-14, x1, y+14, INK, 4) + thin(x2, y-14, x2, y+14, INK, 4) + thin(x1, y, x2, y, INK, 4) + lab((x1+x2)/2, y+38, s, 27)
put('setup.e1.0', box3(70, 330, 1.05), fp([(300, 282), (316, 282), (316, 300), (300, 300)], '#f49ab8', 0), circ(190, 130, 104, '#fffaf0'), rect(110, 66, 160, 12, '#bfe3f6', 2), rect(178, 78, 24, 104, '#f49ab8', 2), thin(262, 200, 300, 282, INK, 3), lab(420, 90, 'paper strip, hanging', 28, 'start'), lab(420, 124, 'under the clear window', 28, 'start'), thin(410, 92, 206, 120, INK, 3), lab(640, 510, 'hole, 5 cm', 30), thin(620, 482, 540, 380, INK, 3), rect(322, 284, 12, 26, '#f49ab8', 2))
put('setup.e1.1', rect(0, 470, 800, 130, '#d9a765', 0), cut(70, 260, 380, 196, False), fan(700, 334, 1), dist(464, 684, 505), lab(260, 190, 'one hole', 32), thin(330, 200, 452, 322, INK, 3), q(190, 400, 90), lab(260, 540, 'the box, cut open to see inside', 26), lab(690, 225, 'fan', 30))
put('setup.e1.2', rect(0, 470, 800, 130, '#d9a765', 0), cut(70, 260, 380, 196, True), fan(700, 334, 1), dist(464, 684, 505), lab(260, 190, 'two holes', 32), thin(330, 200, 452, 322, INK, 3), thin(190, 200, 68, 322, INK, 3), q(190, 400, 90), lab(260, 540, 'the box, cut open to see inside', 26), lab(690, 225, 'fan', 30))
put('setup.e1.3', paper(60, 50, 680, 500, rot=-1), lab(400, 120, 'One hole', 32), cut(230, 160, 320, 120, False, False), lab(400, 350, 'Two holes', 32), cut(230, 390, 320, 120, True, False), pencil(690, 440, 1.2, 30)) 
def items(L): return ''.join(b + lab(x, y, s, 28) for b, x, y, s in L)
tape = lambda x, y: circ(x, y, 48, '#e7c55e') + circ(x, y, 26, '#fff6e0')
strip = lambda x, y: rect(x-13, y-70, 26, 140, '#f49ab8', 2)
put('flow.e1', items([(g(rect(-90, -30, 180, 90, CARD, 3) + rect(-98, -52, 196, 30, '#e6bd83', 3), 140, 150), 140, 250, 'box with a lid'), (rect(275, 80, 130, 130, '#dcf0fa', 4) + thin(291, 130, 325, 96, '#fff', 6), 340, 250, 'clear plastic'), (strip(530, 145), 530, 250, 'paper strip'), (fan(680, 130, .62), 680, 250, 'fan'), (tape(140, 400), 140, 500, 'tape'), (rect(270, 380, 200, 40, '#f2c03a', 3) + ''.join(thin(x, 380, x, 398, INK, 3) for x in range(290, 470, 20)), 370, 500, 'ruler'), (paper(540, 330, 110, 140) + pencil(690, 410, .9, 20), 610, 530, 'paper, pencil')]))
put('flow.a1', items([(paper(150, 130, 230, 300), 265, 490, 'paper'), (''.join(cray(x, 300, c) for x, c in ((500, '#e4572e'), (545, '#f2c03a'), (590, '#5fae4a'), (635, '#4f8fd6'))), 568, 490, 'crayons')]))
fold4 = lambda x, y, w, h: paper(x, y, w, h, dashed([(w/2, 0), (w/2, h)]) + dashed([(0, h/2), (w, h/2)]))
put('flow.a2', items([(fold4(110, 110, 330, 330), 275, 500, 'paper, folded in 4'), (''.join(cray(x, 300, c) for x, c in ((540, '#e4572e'), (585, '#f2c03a'), (630, '#5fae4a'), (675, '#4f8fd6'))), 608, 500, 'crayons')]))
put('flow.a3', items([(paper(170, 110, 260, 340), 300, 510, 'paper'), (pencil(580, 290, 1.8, 20), 580, 510, 'pencil')]))
torch = lambda x, y, s=1, on=False: g(even(rect(-120, -24, 110, 48, '#4f8fd6', 8) + poly([(-12, -24), (26, -38), (26, 38), (-12, 24)], '#3a6aa8') + rect(-80, -32, 26, 10, '#c0392b', 3)), x, y, s)
put('flow.p1', items([(tape(170, 190), 170, 300, 'paper tape'), (pencil(400, 180, 1.1, 30), 400, 300, 'pencil'), (torch(660, 190, 1.1), 620, 300, 'torch'), (rect(300, 360, 200, 150, '#4f9d6a', 6) + rect(322, 368, 170, 134, '#fffdf7', 3), 400, 560, 'notebook')]))
# ---- three cards
def card3(x, dx=0, cross=True, y=250):  # a card seen at a slant, hole in the middle
    o = dx; P = [(x-34+o, y+34-o*.0), (x+34+o, y-34), (x+34+o, y+146), (x-34+o, y+214)]
    cx, cy = x+o, y+90; b = el(cx, y+186, 54, 18, '#6a9bd1') + poly(P, '#f6ead0')
    if cross: b += thin(P[0][0], P[0][1], P[2][0], P[2][1], '#9c8a6a', 2) + thin(P[1][0], P[1][1], P[3][0], P[3][1], '#9c8a6a', 2)
    return b + el(cx, cy, 7, 10, INK)
tab = rect(-10, 400, 820, 220, '#d9a765', 0)
wallr = lambda: rect(690, 90, 60, 400, '#fffdf7', 2) + lab(720, 70, 'wall', 30)
put('setup.e2.0', tab, *[card3(x) for x in (170, 400, 630)], dist(170, 400, 500, '20 centimetres'), dist(412, 630, 500, '20 centimetres'), lab(400, 130, 'the hole is where the lines cross', 30), thin(400, 142, 400, 322, INK, 3))
put('setup.e2.1', tab, *[card3(x) for x in (210, 370, 530)], torch(176, 340, .95), wallr(), q(720, 370, 90), lab(100, 290, 'torch', 30), lab(370, 510, 'all three cards in a line', 30))
def moved():
    return dashed([(336, 284), (404, 216), (404, 396), (336, 464), (336, 284)], '#7d705c', 4) + g(card3(370), 42, 40)
put('setup.e2.2', tab, card3(210), card3(540), moved(), torch(176, 340, .95), wallr(), q(720, 370, 90), lab(100, 290, 'torch', 30), arr(300, 540, 400, 540, WARM, 8) if 0 else '', lab(390, 550, 'middle card moved 2 cm', 30), lab(330, 180, 'where it was', 27), thin(340, 192, 356, 256, INK, 3))
def mini(y, off): return ''.join(rect(x, y-50+(off if k == 1 else 0), 14, 100, '#f6ead0', 2) + dot(x+7, y+(off if k == 1 else 0), 7) for k, x in enumerate((270, 400, 530))) + torch(220, y, .7) + rect(640, y-70, 16, 140, '#c9ced8', 2)
put('setup.e2.3', paper(60, 40, 680, 520), lab(400, 100, 'In a line', 32), mini(200, 0), lab(400, 340, 'Middle card moved', 32), mini(440, 40), pencil(700, 470, 1.1, 30))
put('setup.a1.1', *[circ(x, y, 92, '#fffdf7') for x, y in ((150, 160), (400, 160), (650, 160), (270, 410), (530, 410))], pot(150, 190, 1.2), bucket(400, 210, 1.1), rect(590, 135, 120, 52, '#c0392b', 4), *[thin(x, 138, x, 184, '#f2c03a', 4) for x in (610, 635, 660, 685)], rect(218, 372, 104, 80, '#5fae4a', 22), circ(270, 412, 7, '#fff'), win(485, 365, 90, 90, '#f8dd4a'), *[lab(x, y, s, 30) for x, y, s in ((150, 290, 'cooking'), (400, 290, 'washing'), (650, 290, 'sleeping'), (270, 540, 'sitting together'), (540, 540, 'window'))])
put('setup.a1.2', bg(CREAM), rect(-10, 430, 820, 190, '#e6b85c', 0), win(470, 90, 220, 220), lab(580, 352, 'shut window', 30), stove(220, 430, 1.5), pot(220, 402, 1.5), steam(220, 300, 130, '#8d9aae'), q(370, 190, 110), lab(220, 500, 'cooking', 32))
L6 = ['window sill', 'corners near the ceiling', 'wall by a light', 'kitchen floor', 'under a tap', 'outside the window']
put('setup.a3.0', paper(70, 30, 620, 540, ''.join(lab(24, 62+k*84, s, 28, 'start') + thin(0, 90+k*84, 620, 90+k*84, '#9aa6b8', 3) for k, s in enumerate(L6)) + thin(380, 0, 380, 540, '#9aa6b8', 3)), pencil(730, 400, 1.2, 20))
put('setup.a3.1', paper(120, 40, 500, 520, rect(30, 30, 440, 330, '#fff', 4) + lab(250, 205, 'your drawing', 30, c='#8d9aae') + lab(30, 420, 'Our house gives them', 30, 'start') + thin(30, 480, 470, 480, '#9aa6b8', 4)), pencil(690, 380, 1.4, 20))
cr = lambda x, y: thin(x-16, y-16, x+16, y+16, WARM, 7) + thin(x-16, y+16, x+16, y-16, WARM, 7)
put('setup.p1.2', paper(70, 50, 620, 480, ''.join(thin(k*124, 0, k*124, 480, '#d5dbe4', 3) for k in range(1, 5)) + ''.join(thin(0, k*120, 620, k*120, '#d5dbe4', 3) for k in range(1, 4))), cr(190, 220), cr(360, 290), cr(520, 340), lab(190, 184, "9 o'clock", 28), lab(360, 254, "12 o'clock", 28), lab(540, 304, "3 o'clock", 28), pencil(730, 430, 1.2, 20))
# ---- the paper child's house
def pchild(x, y, s=1): return g(even(path('M0,-96 a17,17 0 1 0 .1,0Z M-10,-64 L-34,-44 L-28,-34 L-12,-44 L-14,-24 L-20,0 L-4,0 L0,-20 L4,0 L20,0 L14,-24 L12,-44 L28,-34 L34,-44 L10,-64Z', '#fff') + el(0, 4, 26, 9, '#c0392b')), x, y, s)
def open3(x, y, s=1, inside=True):  # a box with no roof, one opening in front, one seen through it at the back
    b = poly([(260, 0), (370, -70), (370, 110), (260, 180)], '#bd8a4a') + poly([(0, 0), (110, -70), (370, -70), (260, 0)], '#7a5430') + poly([(0, 0), (260, 0), (260, 180), (0, 180)], CARD) + rect(80, 50, 100, 130, '#7a5430', 2) + rect(106, 66, 62, 74, '#d8ecf8', 2)
    return g(b + (pchild(112, 174, .9) + rect(140, 50, 10, 74, '#f49ab8', 1) if inside else ''), x, y, s)
put('setup.ch1.0', open3(40, 250, 1.1, False), pchild(555, 230, 1.5), rect(700, 110, 22, 130, '#f49ab8', 2), lab(555, 280, 'paper child', 27), lab(712, 280, 'paper strip', 27) , rect(500, 340, 210, 110, CARD, 3), rect(540, 400, 210, 110, '#e6bd83', 3), lab(640, 560, 'cardboard for the roof', 27), lab(200, 520, 'two openings', 30), thin(180, 490, 190, 400, INK, 3), lab(200, 120, 'the box', 32))
def qroof(x, y, s=1): return g(f'<path d="M-50,0 L-20,-110 L420,-110 L420,0Z" fill="#efe3f6" stroke="#8a4fb0" stroke-width="5" stroke-dasharray="14 10"/>' + q(190, -24, 90), x, y, s)
def hand(x, y): return ln(f'M{x+420},{y-130} L{x+10},{y-4}', 26, SKIN) + circ(x, y, 18, SKIN)
put('setup.ch1.1', rect(90, 500, 600, 30, STEEL, 8), open3(190, 310, 1), qroof(190, 308, 1), spoon(280, 92, 1.3, -80), hand(418, 114), drips([(262, 130), (282, 150), (300, 128), (272, 172), (296, 178), (320, 152)]), lab(600, 190, 'your roof', 30), thin(570, 200, 540, 230, INK, 3), lab(390, 575, 'tray, far away from the fan', 30))
put('setup.ch1.2', rect(-10, 500, 820, 120, '#d9a765', 0), rect(70, 270, 320, 210, '#fffaf0', 2).replace('class="o"', 'class="o" opacity="0"'), room(80, 280, 300, 200, [('R', 330, 430), ('L', 330, 430)], wall=CARD, inside='#fffaf0', t=14), fp([(66, 266), (394, 266), (394, 280), (66, 280)], CARD), g(qroof(20, 262, .84), 30, 0), rect(222, 280, 16, 130, '#f49ab8', 2), pchild(150, 478, 1), fan(690, 364, 1), dist(394, 672, 536), lab(690, 250, 'fan', 30), lab(230, 560, 'your house, cut open', 27))
put('setup.ch1.3', paper(100, 50, 580, 490), rect(230, 270, 320, 200, CARD, 3), rect(340, 340, 90, 130, '#fffdf7', 2), lab(390, 220, 'your roof and your new part', 30), pencil(720, 380, 1.3, 20))
# ---- flashcards
put('term.13', bg('#efe3c4'), *[f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}"/>' for c, k in (('#b9a071', 0), ('#8a7148', 34)) for x, y, a, b in ((250, 470, 150-k, 130-k), (370, 420, 130-k, 130-k), (490, 470, 160-k, 110-k), (400, 480, 240-k, 90-k))], rect(-10, 480, 820, 140, '#c9b08a', 0), rect(-10, 462, 820, 22, '#a5804f', 0), lab(400, 180, 'dry wall', 36), big(400, 420, 'damp patch', 34, '#fff'))
brick = lambda x, y: rect(x, y, 84, 34, ROOF, 3)
put('term.17', path('M50,260 Q80,150 150,140 Q230,150 250,260Z', '#8a5a34'), lab(150, 305, 'mud', 32), *[rect(x, 90, 24, 170, '#8fb84a', 6) + thin(x, 145, x+24, 145, INK, 3) + thin(x, 200, x+24, 200, INK, 3) for x in (340, 376, 412, 448)], lab(405, 305, 'bamboo', 32), path('M560,260 Q550,160 640,140 Q750,140 750,260Z', '#a9a9b2'), lab(655, 305, 'stone', 32), *[brick(x, y) for x, y in ((130, 476), (218, 476), (306, 476), (174, 440), (262, 440), (218, 404))], lab(260, 560, 'brick', 32), path('M480,510 Q464,440 486,380 L654,380 Q676,440 660,510Z', '#c9ced8'), lab(570, 455, 'cement', 32), lab(570, 560, 'a bag of cement', 28))
def bst(x, h, s=1):
    return rect(x, 500-h, 20, h, '#7fb04a', 4) + ''.join(thin(x, y, x+20, y, INK, 3) for y in range(460, int(505-h), -54)) + ''.join(g(path('M0,0 Q36,-22 74,0 Q36,10 0,0Z', '#4f9a3c', 3), x+(20 if k % 2 else 0), 500-h+18+k*34, 1, (16 if k % 2 else 164)) for k in range(4))
put('term.19', bg(SKY), flat(0, 500, 800, 100, GRASS), *[bst(x, h) for x, h in ((70, 410), (140, 460), (210, 380), (280, 440))], g(even(bamwall(-92, -100, 184, 100) + rect(-18, -72, 36, 72, '#5b3a1e', 2) + poly([(-124, -92), (-60, -170), (60, -170), (124, -92)], '#c79a45')), 590, 510, 1.3), lab(190, 565, 'bamboo', 32), lab(590, 565, 'bamboo house', 32))
put('term.25', bg(SKY), flat(0, 420, 800, 180, WATER), *[path(f'M{x},{y} q20,-10 40,0 t40,0', 'none', 4, '#fff') for x, y in ((40, 480), (650, 470), (90, 560), (600, 560))], g(stilt(130), 400, 530, 1.5), flat(206, 450, 388, 84, WATER, .55))
def igl(cx, by, r):
    b = f'<path class="o" d="M{cx-r},{by} A{r},{r} 0 0 1 {cx+r},{by}Z" fill="#fff"/>'; rows = 5
    for k in range(1, rows):
        y = by-r*k/rows; w = math.sqrt(r*r-(by-y)**2); b += thin(cx-w, y, cx+w, y, '#8fa6c4', 4)
    for k in range(rows):
        y0, y1 = by-r*k/rows, by-r*(k+1)/rows; w = math.sqrt(max(0, r*r-(by-y1)**2)) if k < rows-1 else 40; n = 6-k
        for j in range(n): x = cx-w+2*w*(j+.5)/n; b += thin(x, y0, x, y1 if k < rows-1 else by-r+4, '#8fa6c4', 4)
    return b + f'<path class="o" d="M{cx-60},{by} A60,70 0 0 1 {cx+60},{by}Z" fill="#fff"/><path class="o" d="M{cx-40},{by} A40,48 0 0 1 {cx+40},{by}Z" fill="{INK}"/>'
put('term.28', bg('#aebfd4'), snow(0, 0, 800, 440, 50), flat(0, 470, 800, 130, '#f4f8fc'), igl(400, 490, 260))
# ---- the story
put('story.0', bg('#efdfbf'), poly([(0, 0), (800, 0), (800, 120), (0, 120)], '#8c4a2c'), *[path(f'M{x},{y} q25,24 50,0', 'none', 3, '#5e2c16') for y in (30, 70, 106) for x in range(0, 800, 50)], poly([(420, 40), (500, 40), (500, 100), (420, 100)], '#b9c9d8'), rain(426, 40, 60, 40, 7), rect(-10, 120, 820, 16, '#6e4a30', 0), rect(-10, 480, 820, 140, '#d2b48c', 0),
    thin(560, 540, 600, 130, '#8c5a2b', 12), thin(660, 540, 660, 130, '#8c5a2b', 12), *[thin(560+40*t, 540-410*t, 660, 540-410*t, '#8c5a2b', 9) for t in (.15, .32, .49, .66, .83)], g(even(ln('M-12,-70 L-12,-4', 16, '#2f6f8f') + ln('M12,-70 L12,-4', 16, '#2f6f8f') + poly([(-34, -140), (34, -140), (44, -40), (-44, -40)], '#2f6f8f') + ln('M-22,-126 L-70,-196', 12, SKIN) + circ(-70, -196, 9, SKIN) + ln('M24,-126 L44,-80', 12, SKIN) + circ(44, -80, 9, SKIN) + head(0, -172, 32)), 618, 372, .98),
    drips([(458, 150), (458, 230), (458, 320), (458, 400)]), bucket(458, 548, 1.1).replace('#4f8fd6', STEEL), path('M70,470 Q150,410 220,462 L330,505 Q300,540 200,530Z', '#f2912f') , ln('M84,490 L30,470 L16,420', 14, '#6a5496'), ln('M90,505 L40,520 L20,470', 14, '#6a5496'), ln('M238,490 L300,530', 12, SKIN), head(262, 440, 34), g(rect(0, 0, 150, 60, '#fffdf7', 3) + big(75, 38, 'MY HOUSE', 23), 290, 520, 1, -4), rect(300, 512, 26, 9, WARM, 3), *[rect(x, 575, 34, 9, c, 3) for x, c in ((160, '#4f8fd6'), (210, '#5fae4a'), (250, '#f2c03a'))])
W = lambda d, c, w=5: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def crayp(x, y, c, s, hair):  # a crayon person with a big smile
    return g(W('M0,-30 L0,-90 M0,-30 L-18,0 M0,-30 L18,0 M-28,-62 L0,-78 L28,-62', c, 8) + f'<circle cx="0" cy="-114" r="24" fill="#d9a27a" stroke="{c}" stroke-width="5"/>' + dot(-8, -118, 3) + dot(8, -118, 3) + W('M-12,-108 Q0,-94 12,-108', WARM, 4) + hair, x, y, s)
put('story.3', bg('#d2b48c'), paper(40, 30, 720, 540, rot=1), big(400, 100, 'MY HOUSE', 40, '#4f5fb0'), W('M180,500 L180,270 L620,270 L620,500 L180,500', '#8c5a2b', 8), W('M140,275 L400,130 L660,275', ROOF, 9),
    crayp(300, 490, '#4f8fd6', 1.05, W('M-22,-122 Q0,-150 22,-122', HAIR, 9)), crayp(400, 490, '#f2912f', .8, W('M-22,-122 Q0,-150 22,-122', HAIR, 9) + dot(24, -134, 10, HAIR)),
    W('M560,330 L560,390 M560,345 L536,330 M560,345 L584,330 M560,378 L538,392 M560,378 L584,392 M560,390 Q556,420 572,436', '#6f8f3a', 9), circ(560, 320, 12, '#9ab85a'), W('M500,300 L600,300', '#e0c020', 9),
    W('M340,225 L460,225', '#8c5a2b', 7), *[g(path('M0,0 L-14,-26 L0,-16 L14,-26Z', '#f2a516', 3), x, 222) for x in (365, 400, 435)], W('M184,274 L250,274 M184,274 L184,340 M184,274 L236,326 M210,274 Q212,298 184,300 M236,274 Q234,322 184,326', '#8d9aae', 4),
    *[dot(x, 520 if k % 2 else 524, 6) for k, x in enumerate(range(210, 480, 24))], W('M650,500 Q690,420 650,350 M662,470 L700,456 M668,440 L704,420 M668,410 L700,386 M662,470 L636,450 M668,436 L640,416', '#4f9a3c', 6), rect(690, 510, 46, 14, WARM, 4))
put('spot.1', bg('#fbe9cf'), *[thin(0, y, 800, y, '#ecd3ae', 3) for y in range(70, 430, 70)], *[thin(x, 0, x, 430, '#ecd3ae', 3) for x in range(60, 800, 110)], flat(0, 430, 800, 170, '#9a7b5c'), rect(-10, 420, 820, 26, '#6b6f80', 2), stove(400, 420, 1.9), *[fp([(x, 388), (x + 9, 366), (x + 18, 388)], '#3f8fe0') for x in (350, 378, 406, 434)], pot(400, 368, 1.9), rect(302, 262, 196, 12, '#eef1f5', 6), steam(400, 250, 200, '#8d9aae', 5))

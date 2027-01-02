"""Pictures for sci.animals.animal-minds.L5: python3 app/build/drawings_py/rw_animal-minds_l5.py <out dir>   writes <key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, line, poly, el, g, INK
from l45_h4 import rect, path, dashed, sine, wl, thin
from l5_two_strands import big, TEAL
RED, BLUE, GREEN, SKIN, GREY, COMB, SAND = '#d9402b', '#2f7fc1', '#5fae4a', '#b9784a', '#9a9ca6', '#f2b84b', '#dcc193'
out = {}
def put(k, b, bg=None): out[k] = wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + b)
def tx(x, y, s, z=26, c=INK, a='middle'): return ''.join(big(x, y + i * z * 1.2, t, z, c, a) for i, t in enumerate(s.split('|')))
def arr(x1, y1, x2, y2, c=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 3.2; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a); n = h * .55
    return thin(x1, y1, round(bx), round(by), c, w) + f'<polygon points="{x2},{y2} {bx - n * math.sin(a):.0f},{by + n * math.cos(a):.0f} {bx + n * math.sin(a):.0f},{by - n * math.cos(a):.0f}" fill="{c}"/>'
def bolt(x, y, s=1): return g(poly([(6, -40), (-20, 6), (-2, 6), (-10, 40), (20, -10), (2, -10)], '#ffd43b'), x, y, s)
def flower(x, y, s=1, c='#e8593b'): return g(''.join(circ(15 * math.cos(k * 1.257), 15 * math.sin(k * 1.257), 10, c) for k in range(5)) + circ(0, 0, 9, '#ffd84a'), x, y, s)
def sun(x, y, r=30): return ''.join(thin(round(x + math.cos(k * .785) * (r + 8)), round(y + math.sin(k * .785) * (r + 8)), round(x + math.cos(k * .785) * (r + 22)), round(y + math.sin(k * .785) * (r + 22)), '#f2a516', 5) for k in range(8)) + circ(x, y, r, '#ffd84a')
def hive(x, y, s=1): return g(path('M-34,30 Q-36,-30 0,-34 Q36,-30 34,30Z', '#c98f3c') + thin(-33, 8, 33, 8) + thin(-28, -12, 28, -12) + el(0, 20, 9, 9, INK), x, y, s)
def waggle(x, y, deg, L, c=RED):  # a waggle run from (x, y); deg clockwise from straight up
    p = [(0, 0)] + [((12 if k % 2 else -12), -k * 11) for k in range(1, int(L / 11))] + [(0, -L)]
    return g(wl(p, c, 5) + f'<polygon points="0,{-L - 26} -13,{-L} 13,{-L}" fill="{c}"/>', x, y, 1, deg)
def bee(x, y, s=1, rot=0):  # seen from above, head to the top
    b = ''.join(line([(0, yy), (sg * 24, yy + d), (sg * 34, yy + d * 2.4)], 3) for sg in (-1, 1) for yy, d in ((-14, -7), (-6, 2), (2, 8)))
    b += el(0, 30, 17, 28, '#f6c744') + ''.join(f'<path d="M-{w},{yy} Q0,{yy + 7} {w},{yy}" fill="none" stroke="{INK}" stroke-width="7"/>' for w, yy in ((14, 18), (16, 31), (12, 44)))
    b += el(0, -6, 14, 14, '#9a6a2f') + el(0, -27, 11, 9, '#4a3222') + line([(-4, -34), (-10, -48)], 3) + line([(4, -34), (10, -48)], 3)
    b += el(-21, 14, 9, 25, '#dcefff', 28, 'opacity=".85"') + el(21, 14, 9, 25, '#dcefff', -28, 'opacity=".85"')
    return g(b, x, y, s, rot)
def sbee(x, y, s=1, flip=False, tongue=False):  # from the side, facing right
    b = ''.join(line([(20 + k * 8, 14), (16 + k * 12, 32)], 3) for k in range(3))
    b += el(-18, 0, 34, 20, '#f6c744') + ''.join(thin(xx, -h, xx, h, INK, 7) for xx, h in ((-34, 15), (-20, 18), (-6, 17)))
    b += circ(24, -2, 16, '#9a6a2f') + circ(46, 0, 13, '#4a3222') + dot(50, -3, 4, '#fff') + line([(50, -11), (62, -28)], 3) + line([(54, -9), (70, -22)], 3)
    b += el(0, -28, 12, 26, '#dcefff', -30, 'opacity=".9"') + el(16, -28, 12, 24, '#dcefff', 10, 'opacity=".9"')
    if tongue: b += line([(56, 8), (78, 24)], 5)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def eleph(x, y, s=1, flip=False, calf=False, eye=True):  # feet at y, facing right
    b = ''.join(rect(a, -72, 32, 72, '#82858f', 8) for a in (-62, 42)) + path('M-100,-120 Q-122,-90 -112,-50', 'none', 6)
    b += el(-10, -118, 98, 62, GREY) + ''.join(rect(a, -82, 34, 82, GREY, 8) for a in (-92, 14)) + f'<rect x="-88" y="-95" width="26" height="40" fill="{GREY}"/><rect x="18" y="-95" width="26" height="40" fill="{GREY}"/>'
    b += path('M112,-142 Q142,-118 134,-66 Q130,-28 148,-14 Q160,-10 164,-20 L152,-30 Q150,-60 158,-96 Q160,-150 130,-172Z', GREY)
    b += el(100, -152, 46, 44, GREY) + path('M84,-180 Q48,-184 46,-146 Q50,-112 76,-108 Q94,-130 94,-160Z', '#b3b5be') + (dot(116, -158, 5) if eye else '')
    b += ''.join(f'<path d="M{a},-4 q5,-8 10,0" fill="none" stroke="{INK}" stroke-width="2.5"/>' for a in (16, 27, 38 - 4, -90, -79))
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def crab(x, y, s=1, flip=False, shell='#e0b27a', big_=False, inside=True):  # hermit crab facing right; inside her shell, or out
    sh = path('M-78,20 Q-96,-20 -56,-34 Q-44,-70 0,-66 Q44,-58 44,0 Q40,30 10,32 Q-40,36 -78,20Z', shell) + path('M-56,-34 Q-30,-30 -24,24', 'none', 4) + path('M-20,-62 Q8,-34 6,30', 'none', 4)
    bd = ''.join(line([(24, 14), (50 + k * 12, 26 - k * 4), (54 + k * 17, 46)], 6) for k in range(3))
    bd += el(44, 2, 24, 18, '#d9622b') + el(88, 14, 20, 13, '#d9622b', 18) + line([(56, 10), (72, 14)], 7) + poly([(98, 8), (116, 10), (104, 18), (114, 26), (94, 24)], '#d9622b')
    bd += line([(52, -14), (58, -30)], 4) + line([(60, -10), (70, -24)], 4) + dot(58, -32, 6) + dot(71, -26, 6) + line([(62, -4), (100, -36)], 2.5)
    b = bd + sh if inside else sh + g(path('M-34,10 Q-66,10 -60,-14 Q-40,-22 30,-12Z', '#f0b59a') + bd, 92, 0)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def hen(x, y, s=1, flip=False):
    b = line([(-8, 30), (-10, 66), (4, 70)], 5) + line([(14, 30), (14, 66), (28, 70)], 5)
    b += path('M-56,-6 Q-92,-40 -76,-58 Q-58,-54 -44,-26 Q0,-22 18,-50 Q26,-70 46,-66 Q62,-60 58,-36 Q58,20 14,36 Q-44,40 -56,-6Z', '#b5622d') + path('M-34,-4 Q0,-16 20,2 Q4,24 -20,18Z', '#8f4a1f', 3)
    b += poly([(58, -54), (76, -46), (58, -42)], '#f2a516') + path('M32,-66 Q32,-84 40,-74 Q46,-88 50,-72 Q58,-78 56,-62Z', RED) + el(58, -34, 6, 9, RED) + dot(50, -54, 4)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def octo(x, y, s=1): return g(''.join(path(f'M{k * 11},20 Q{k * 26},{44 + abs(k) * 2} {k * 30},62 Q{k * 33 + 8},76 {k * 33 + 18},62', 'none', 15, '#8e4f8f') for k in (-3.5, -2.5, -1.5, -.5, .5, 1.5, 2.5, 3.5)) + path('M-44,24 Q-60,-62 0,-66 Q60,-62 44,24 Q0,42 -44,24Z', '#a86aa9') + circ(-18, 2, 9, '#fff') + circ(18, 2, 9, '#fff') + dot(-18, 2, 4) + dot(18, 2, 4), x, y, s)
def fish(x, y, s=1, c='#7fa7b8', flip=False): return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">' + poly([(-52, 0), (-88, -26), (-80, 0), (-88, 26)], c) + path('M-60,0 Q-10,-46 62,0 Q-10,46 -60,0Z', c) + path('M-10,-22 L10,-40 L24,-17Z', c) + dot(38, -5, 5) + line([(24, -12), (20, 12)], 3) + '</g>'
def scrab(x, y, s=1, c='#c8553d'):  # shore crab from above
    b = ''.join(line([(sg * 40, k * 10), (sg * (70 + k * 3), 8 + k * 18 - 20), (sg * (84 + k * 2), 24 + k * 18 - 10)], 6) for sg in (-1, 1) for k in range(4))
    b += ''.join(line([(sg * 36, -16), (sg * 56, -42)], 9) + el(sg * 54, -58, 15, 20, c, sg * -14) + poly([(sg * 50, -82), (sg * 54, -62), (sg * 60, -80)], '#fff6e0') for sg in (-1, 1))
    return g(b + path('M-52,-10 Q-40,-34 0,-34 Q40,-34 52,-10 Q40,30 0,32 Q-40,30 -52,-10Z', c) + thin(-12, -33, -12, -42) + thin(12, -33, 12, -42) + dot(-12, -43, 5) + dot(12, -43, 5), x, y, s)
def lob(x, y, s=1, c='#4f6d8f', rot=0):  # lobster or crayfish from above, head to the top
    b = ''.join(line([(sg * 14, -6 + k * 9), (sg * 42, -12 + k * 13), (sg * 52, 2 + k * 13)], 4) for sg in (-1, 1) for k in range(4))
    b += ''.join(line([(sg * 12, -28), (sg * 34, -48), (sg * 32, -66)], 8) + el(sg * 34, -84, 13, 26, c, sg * 8) + poly([(sg * 30, -112), (sg * 34, -84), (sg * 42, -110)], '#fff6e0') + line([(sg * 6, -44), (sg * 14, -120)], 2.5) for sg in (-1, 1))
    b += ''.join(el(sg * 16, 104, 9, 19, c, sg * -35) for sg in (-1, 1)) + el(0, 110, 9, 18, c)
    b += path('M-20,-30 Q0,-64 20,-30 L20,24 L-20,24Z', c) + ''.join(rect(-18 + k * 1.5, 24 + k * 14, 36 - k * 3, 15, c, 5) for k in range(5)) + dot(-9, -42, 4) + dot(9, -42, 4)
    return g(b, x, y, s, rot)
def dog(x, y, s=1):  # running to the right, tail tucked
    b = line([(-64, 6), (-96, 34), (-118, 28)], 12) + line([(52, 6), (84, 32), (106, 24)], 12)
    b += path('M-74,-22 Q-88,6 -62,28 Q-44,30 -40,20', 'none', 10, '#9a6f38') + line([(-58, 6), (-46, 40), (-66, 56)], 12) + line([(44, 8), (36, 42), (52, 56)], 12)
    b += path('M-76,-20 Q-60,-38 0,-32 Q46,-36 66,-54 Q84,-70 104,-60 L134,-44 Q138,-34 126,-32 L100,-28 Q80,0 56,16 Q0,10 -56,18 Q-82,10 -76,-20Z', '#c99a56') + path('M80,-62 Q62,-66 58,-44 Q72,-38 88,-54Z', '#8a5f2c') + dot(102, -48, 4.5) + dot(134, -42, 5)
    return g(b, x, y, s)
def crow(x, y, s=1, flip=False):
    b = line([(-4, 34), (-4, 60), (8, 62)], 4) + line([(10, 34), (10, 60), (22, 62)], 4)
    b += path('M-96,34 Q-40,-20 10,-36 Q20,-62 46,-58 L84,-44 L56,-36 Q56,26 0,38 Q-40,36 -96,34Z', '#2b2f45') + dot(44, -46, 4.5, '#fff') + path('M-60,26 Q-20,-10 20,-4', 'none', 3, '#8d93b5')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def person(x, y, s=1, shirt=BLUE, arms=((-46, 50), (46, 50)), legs='#4d4660', eyes='open', plait=True):  # feet at y; arms: end points from the shoulder
    b = ''.join(rect(a, -72, 22, 72, legs, 6) + el(a + (8 if a > 0 else 12), 2, 17, 7, SKIN) for a in (-25, 3))
    b += (path('M-26,-196 Q-52,-170 -42,-118', 'none', 12, INK) if plait else '')
    for sg, (ax, ay) in zip((-1, 1), arms):
        sx, sy = sg * 30, -136
        b += f'<path d="M{sx},{sy} Q{sx + ax * .55 + sg * 8:.0f},{sy + ay * .55 + 6:.0f} {sx + ax},{sy + ay}" fill="none" stroke="{INK}" stroke-width="21" stroke-linecap="round"/><path d="M{sx},{sy} Q{sx + ax * .55 + sg * 8:.0f},{sy + ay * .55 + 6:.0f} {sx + ax},{sy + ay}" fill="none" stroke="{SKIN}" stroke-width="14" stroke-linecap="round"/>'
    b += path('M-34,-64 L-32,-140 Q0,-160 32,-140 L34,-64Z', shirt) + rect(-9, -160, 18, 16, SKIN, 4) + circ(0, -186, 32, SKIN)
    b += path('M-33,-182 Q-40,-226 0,-224 Q40,-226 33,-182 Q24,-208 0,-206 Q-24,-208 -33,-182Z', INK)
    b += (''.join(dot(a, -184, 4) for a in (-12, 12)) if eyes == 'open' else ''.join(thin(a - 6, -184, a + 6, -184, INK, 3.5) for a in (-12, 12))) + path('M-8,-170 Q0,-164 8,-170', 'none', 3)
    return g(b, x, y, s)
def back(x, y, s=1, shirt=BLUE, arm=True):  # a child from behind, head and shoulders; one hand held out to the side
    b = ''
    if arm: b += f'<path d="M44,20 L124,4" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M44,20 L124,4" stroke="{SKIN}" stroke-width="22" stroke-linecap="round"/>' + el(140, 0, 20, 10, SKIN)
    return g(b + path('M-66,150 L-58,16 Q0,-22 58,16 L66,150Z', shirt) + rect(-14, -30, 28, 30, SKIN, 6) + circ(0, -70, 48, INK) + path('M0,-40 Q14,20 0,80', 'none', 16, INK), x, y, s)
def comb(x, y, w, h, r=10):
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{COMB}"/>' + ''.join(f'<polygon points="{" ".join(f"{i * 36 + (j % 2) * 18 + 17 * math.sin(a * 1.047):.0f},{j * 31 + 17 * math.cos(a * 1.047):.0f}" for a in range(6))}" fill="#ffd98a" stroke="#c98a22" stroke-width="2"/>' for j in range(int(h / 31) + 2) for i in range(int(w / 36) + 2)) + '</svg>' + rect(x, y, w, h, 'none', r)
def sheet(x, y, w, h, lines=0): return rect(x, y, w, h, '#fff', 6) + ''.join(thin(x + 16, y + 40 + k * 40, x + w - 16, y + 40 + k * 40, '#cfd6e4', 2) for k in range(lines))
def table(x, y, cols, rows, hh=60, rh=60, f=()):  # cols: [(title, width)], rows: first cells
    b, cx, W = '', x, sum(c[1] for c in cols); H = hh + rh * len(rows)
    b += rect(x, y, W, H, '#fff', 4) + rect(x, y, W, hh, '#dbe9f6', 4)
    for t, w in cols:
        n = t.count('|'); b += tx(cx + w / 2, y + hh / 2 + 9 - n * 14, t, 23); cx += w
        if cx < x + W: b += thin(cx, y, cx, y + H, INK, 3)
    for k, r in enumerate(rows): b += thin(x, y + hh + k * rh, x + W, y + hh + k * rh, INK, 3) + tx(x + cols[0][1] / 2, y + hh + (k + .5) * rh + 9, r, 23)
    return b
def tumbler(x, y, f, s=1):  # base at y; f: how full
    w = path('M-38,-110 L38,-110 L30,0 L-30,0Z', '#dfe5ea')
    if f: t = -4 - 100 * f; k = 30 - 8 * t / 110; w += f'<polygon points="{-k:.0f},{t:.0f} {k:.0f},{t:.0f} 29,-4 -29,-4" fill="#7cc4ee"/>' + path('M-38,-110 L38,-110 L30,0 L-30,0Z', 'none')
    return g(w, x, y, s)
def bowl(x, y, s=1, f='#8fc1de', inside=''): return g(inside + path('M-60,-20 Q-50,34 0,34 Q50,34 60,-20Z', f) + el(0, -20, 60, 11, '#eaf4fa') + inside, x, y, s)
def grains(c, n=14, w=40): return ''.join(el(((k * 37) % (2 * w)) - w, -22 + (k * 13) % 9 - 4, 7, 5, c, k * 40, 'style="stroke-width:1.5"') for k in range(n))
def die(x, y, n=3, s=1): return g(rect(-30, -30, 60, 60, '#fff', 10) + ''.join(dot(a, b, 6) for a, b in {3: ((-15, -15), (0, 0), (15, 15)), 5: ((-15, -15), (15, -15), (0, 0), (-15, 15), (15, 15))}[n]), x, y, s)
def timer(x, y, t='10:00', s=1): return g(rect(-48, -80, 96, 160, '#3a3f5c', 14) + rect(-38, -62, 76, 120, '#eaf4fa', 4) + tx(0, 8, t, 24), x, y, s)
def beans(x, y, n, per=6): return ''.join(el(x + (k % per) * 28, y + (k // per) * 24, 11, 8, '#c9964a', 25) for k in range(n))
def waves(x, y, n, step, r0, a=.6, c=BLUE, w=6, dr=1): return ''.join(f'<path d="M{x + dr * (r0 + k * step) * math.cos(a):.0f},{y - (r0 + k * step) * math.sin(a):.0f} A{r0 + k * step},{r0 + k * step} 0 0 {1 if dr > 0 else 0} {x + dr * (r0 + k * step) * math.cos(a):.0f},{y + (r0 + k * step) * math.sin(a):.0f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for k in range(n))
def tree(x, y, h=300, w=26, r=70): return rect(x - w / 2, y - h, w, h, '#8a5f3c', 4) + el(x, y - h, r, r * .7, GREEN)
def cloud(x, y, rx, ry, s, tail): return ''.join(circ(a, b, c, '#fff') for a, b, c in tail) + el(x, y, rx, ry, '#fff') + s
# ------------------------------------------------------------------ cards
burst = lambda x, y, s=1: g(''.join(line([(26 * math.cos(k * .7), 26 * math.sin(k * .7)), (56 * math.cos(k * .7), 56 * math.sin(k * .7))], 6, 'stroke="#f2a516"') for k in range(9)) + circ(0, 0, 18, RED), x, y, s)
put('expl.0', rect(-10, 430, 820, 180, SAND, 0) + burst(140, 380, 1.3) + tx(140, 500, 'a cracker bursts') + dog(520, 340, 1.5) + tx(520, 500, 'she runs,|with her tail tucked under her'))
put('expl.0.0', rect(30, 90, 400, 470, '#eaf4fa') + rect(450, 90, 320, 470, '#fbe3d6') + tx(230, 60, 'Others can measure this') + tx(610, 60, 'Only she knows this')
    + wl([(70, 170), (120, 170), (140, 130), (162, 205), (180, 170), (210, 170), (230, 130), (252, 205), (270, 170), (390, 170)], RED, 6) + tx(230, 246, 'her heart beats fast')
    + tx(230, 310, 'her muscles are tight') + tx(230, 374, 'her tail is tucked') + tx(230, 438, 'stress chemicals|in her blood') + tx(230, 530, 'she runs') + dog(590, 320, 1.0) + tx(610, 190, '?', 90, RED) + tx(610, 470, 'what the fear|is like for her'))
# reflex
b = el(560, 120, 92, 82, '#f6dcc6') + path('M530,190 L530,560 L600,560 L600,190Z', '#f6dcc6') + el(560, 112, 66, 50, '#f4b6c6') + path('M500,110 Q530,84 556,110 Q586,84 620,108', 'none', 4, '#c46f8a') + f'<path d="M566,150 L566,540" stroke="#f2c230" stroke-width="18" stroke-linecap="round"/>'
b += path('M530,300 Q380,330 230,330 L120,322 Q92,330 120,350 L230,386 Q390,390 530,380Z', '#f6dcc6') + el(400, 345, 64, 22, '#e28a7a')
b += path('M70,420 L112,336 L100,440Z', '#3f8a3a') + thin(40, 430, 140, 436, '#3f8a3a', 12) + tx(90, 490, 'a thorn')
b += f'<path d="M122,334 Q330,300 555,316" fill="none" stroke="{RED}" stroke-width="6"/>' + arr(520, 314, 556, 317, RED) + arr(560, 352, 470, 350, BLUE, 7) + arr(590, 300, 590, 170, TEAL, 6)
b += tx(290, 290, '1', 34, RED) + tx(508, 342, '2', 34, BLUE) + tx(616, 250, '3', 34, TEAL)
b += tx(310, 430, 'arm muscle') + thin(380, 405, 395, 368, INK, 3) + tx(700, 120, 'brain') + tx(700, 400, 'spinal|cord') + thin(660, 400, 582, 420, INK, 3)
b += tx(30, 60, '1  the signal goes to the spinal cord', 24, RED, 'start') + tx(30, 100, '2  it goes back: the muscle pulls', 24, BLUE, 'start') + tx(30, 140, '3  it reaches the brain: ouch!', 24, TEAL, 'start')
put('expl.1', b)
# three dances
b = ''
for k, (d, L, dx, dy, t) in enumerate(((0, 120, 0, -1, 'straight up'), (180, 120, 0, 1, 'straight down'), (90, 80, 1, 0, 'to the right'))):
    x = 140 + k * 260
    b += comb(x - 110, 50, 220, 190) + tx(x - 88, 80, 'up', 24) + arr(x - 88, 140, x - 88, 92, INK, 4) + {0: waggle(x, 200, 0, 110), 1: waggle(x, 90, 180, 110), 2: waggle(x - 40, 150, 90, 90)}[k] + tx(x, 274, t)
    b += rect(x - 110, 300, 220, 250, '#dff0d3') + sun(x, 342, 20) + hive(x, 440, .8) + {0: flower(x + 46, 372, .9) + arr(x + 30, 420, x + 44, 396, RED, 4), 1: flower(x, 526, .9) + arr(x, 470, x, 502, RED, 4), 2: flower(x + 88, 440, .9) + arr(x + 32, 440, x + 64, 440, RED, 4)}[k]
b = b + tx(400, 586, 'hive in the middle, sun at the top, flowers where the arrow points', 23)
put('expl.2.0', b)
def arcs(x, y0, y1, w): return ''.join(f'<path d="M{x},{y0} C{x + sg * w * .6},{y0 - 60} {x + sg * w * 1.5},{y0 + 30} {x + sg * w},{(y0 + y1) / 2} C{x + sg * w * .8},{y1 + 10} {x + sg * w * .4},{y1 + 40} {x},{y1}" fill="none" stroke="{BLUE}" stroke-width="6" stroke-dasharray="14 10"/>' for sg in (-1, 1))
put('expl.3', comb(40, 30, 720, 540) + arcs(400, 170, 440, 190) + waggle(400, 440, 0, 240) + bee(400, 490, 1.1) + rect(426, 280, 150, 76, '#fff6e0') + tx(501, 310, 'the waggle|run', 24, RED) + arr(208, 290, 208, 330, BLUE) + arr(592, 380, 592, 420, BLUE)
    + rect(56, 490, 250, 66, '#fff6e0') + tx(181, 516, 'back on the left|the first time', 23, BLUE) + rect(500, 490, 250, 66, '#fff6e0') + tx(625, 516, 'back on the right|the next time', 23, BLUE))
b = ''
for k, (L, t, n) in enumerate(((60, '1 second', 1), (180, '3 seconds', 3))):
    y = 40 + k * 280
    b += comb(40, y, 190, 240) + waggle(135, y + 222, 0, L) + tx(330, y + 130, t) + arr(290, y + 150, 375, y + 150, INK, 5)
    b += rect(400, y, 370, 240, '#dff0d3') + hive(440, y + 130, .8) + arr(475, y + 130, 475 + n * 76, y + 130, RED, 6) + flower(500 + n * 76, y + 130, 1.1) + tx(590, y + 208, f'about {n} kilometre' + ('s' if n > 1 else ''))
put('expl.3.0', b)
# tunnel
def tun(y, cross):
    t = ''
    for yy in (y, y + 150):
        t += rect(40, yy, 520, 44, '#fff', 0)
        t += ''.join(f'<rect x="{40 + k * 52}" y="{yy}" width="26" height="44" fill="{INK}"/>' for k in range(10)) if cross else ''.join(f'<rect x="40" y="{yy + d}" width="520" height="8" fill="{INK}"/>' for d in (6, 20, 34))
    return t + sbee(240, y + 100, 1.0) + arr(330, y + 100, 420, y + 100, RED, 5)
t = ''.join(rect(-10, yy, 820, 110, '#fff', 0) + ''.join(f'<rect x="{k * 80}" y="{yy}" width="40" height="110" fill="{INK}"/>' for k in range(10)) for yy in (70, 400))
put('expl.4', t + sbee(400, 300, 1.7) + arr(560, 300, 680, 300, TEAL, 7) + tx(650, 266, 'she flies', 25, TEAL) + arr(250, 240, 120, 240, RED, 6) + arr(250, 362, 120, 362, RED, 6) + tx(150, 304, 'the stripes|rush past', 25, RED) + tx(400, 556, 'the walls of the tunnel are very close to her eyes'))
put('expl.4.0', tun(50, True) + tun(330, False) + tx(300, 290, '6 metres') + tx(300, 570, '6 metres') + tx(680, 110, 'she dances:', 24) + tx(680, 160, 'about|200 metres', 28, RED) + tx(680, 390, 'she dances:', 24) + tx(680, 440, 'very|near', 28, RED))
# radar
put('expl.5', rect(20, 20, 760, 560, '#dff0d3') + hive(130, 150, 1.2) + tx(130, 226, 'hive') + flower(610, 90, 1.5) + flower(652, 112, 1.2, '#8e6bbf') + tx(640, 170, 'the real food') + arr(190, 144, 560, 98, TEAL, 7) + tx(360, 84, 'what the dance said', 25, TEAL)
    + bee(190, 440, 1.1, 82) + line([(186, 440), (176, 404)], 4) + dot(176, 402, 6, RED) + tx(170, 512, 'bees let go here,|with a tiny aerial', 24) + f'<path d="M240,432 L596,388" stroke="{RED}" stroke-width="7" stroke-dasharray="18 12"/>' + arr(590, 389, 620, 385, RED, 7) + tx(410, 370, 'how they flew', 25, RED) + rect(636, 350, 90, 66, '#fff6e0') + tx(681, 394, '?', 36) + tx(660, 450, 'nothing|here', 25) + arr(122, 246, 168, 388, INK, 4) + tx(250, 320, 'carried away', 24))
# language
yes = lambda x, y: wl([(x - 20, y), (x - 4, y + 18), (x + 26, y - 22)], GREEN, 9)
no = lambda x, y: thin(x - 18, y - 18, x + 18, y + 18, RED, 9) + thin(x - 18, y + 18, x + 18, y - 18, RED, 9)
b = table(40, 60, [('', 360), ('your words', 180), ("the bees'|dance", 180)], ['uses a symbol', 'is about something|far away', 'makes sentences|nobody ever said'], 90, 120)
for r, (p, q) in enumerate(((1, 1), (1, 1), (1, 0))): b += (yes if p else no)(490, 210 + r * 120) + (yes if q else no)(670, 210 + r * 120)
put('expl.6', b + tx(400, 560, 'green tick: yes          red cross: no'))
# pitch
X = lambda f: 60 + math.log10(f / 5) * 295
b = rect(20, 150, X(20) - 20, 260, '#dfe3ee', 0) + rect(X(20), 150, 780 - X(20), 260, '#fdf0c8', 0) + tx(126, 130, 'too low for us', 24, TEAL) + tx(510, 130, 'we can hear this') + thin(20, 410, 780, 410, INK, 5) + thin(X(20), 110, X(20), 410, RED, 5)
b += rect(X(14), 340, X(24) - X(14), 40, BLUE, 6) + tx(X(14) + 30, 200, "lowest part of an|elephant's rumble:|14 to 24", 23, INK).replace('text-anchor="middle"', 'text-anchor="start"').replace(f'x="{X(14) + 30}"', f'x="{X(20) + 14:.0f}"')
for f, t in ((120, 'a deep voice:|about 120'), (500, 'a mosquito:|about 500')): b += thin(X(f), 352, X(f), 410, INK, 5) + tx(X(f), 312, t, 23)
b += ''.join(thin(X(f), 410, X(f), 424, INK, 4) + tx(X(f), 452, str(f), 24) for f in (5, 10, 20, 50, 100, 200, 500, 1000)) + tx(400, 510, 'shakes in one second') + tx(400, 556, 'we hear nothing below the red line, at about 20', 24, RED)
put('expl.8', b)
# low and high among trees
def trees(y, h=190): return ''.join(tree(x, y, h, 22, 46) for x in (330, 420, 510))
b = rect(-10, 280, 820, 24, '#b9d99a', 0) + rect(-10, 560, 820, 50, '#b9d99a', 0) + trees(282) + trees(562, 160)
b += eleph(130, 284, .8) + eleph(690, 284, .8, True) + wl([(x, 190 + 26 * math.sin((x - 220) / 54)) for x in range(222, 600, 6)], BLUE, 8) + tx(400, 40, 'a low rumble: long waves pass around the trees', 25, BLUE)
b += person(110, 560, .75, '#e8a33b', ((20, -30), (30, -28))) + line([(118, 434), (150, 430)], 9) + wl([(x, 440 + 13 * math.sin(x / 4)) for x in range(166, 318, 2)], RED, 4) + ''.join(wl([(x0 + k * 1.0 * dx, y0 + k * dy + 7 * math.sin(k / 3.2)) for k in range(0, 50, 2)], RED, 3) for x0, y0, dx, dy in ((300, 420, -.7, -.9), (300, 470, -.8, .7), (350, 430, .7, -.8), (352, 462, .9, .5))) + tx(400, 340, 'a high whistle: short waves bounce off the trees and get lost', 23, RED)
put('expl.9', b)
# ground
b = rect(-10, 380, 820, 230, '#c9a46b', 0) + eleph(150, 384, .95) + eleph(640, 384, .95, True) + waves(300, 220, 5, 34, 20, .5, BLUE) + tx(400, 80, 'through the air|to her ears', 26, BLUE)
b += wl(sine(190, 430, 410, 12, 62), RED, 7) + wl(sine(190, 470, 410, 9, 62), RED, 5) + tx(400, 530, 'through the ground to her feet', 26, RED) + tx(110, 140, 'she rumbles') + tx(680, 140, 'she listens')
put('expl.10', b)
b = rect(-10, 470, 820, 140, '#c9a46b', 0) + path('M260,20 L260,250 Q220,360 214,440 Q216,468 250,468 L556,468 Q590,464 586,440 Q576,350 540,250 L540,20Z', '#a9abb5')
b += rect(350, 20, 90, 210, '#f4ead2', 20) + path('M350,214 Q330,280 320,330 L350,336 L376,256Z', '#f4ead2') + path('M440,214 Q480,290 520,370 L486,384 L404,256Z', '#f4ead2') + path('M376,240 L414,240 L440,372 L398,372Z', '#f4ead2')
b += path('M236,430 Q240,350 310,344 L400,388 L480,396 L530,384 Q566,410 562,436 Q400,452 236,430Z', '#ffe08a') + ''.join(circ(260 + k * 40, 454, 6, RED) for k in range(8)) + ''.join(f'<path d="M{400 - r},{500} Q400,{500 + r * .22} {400 + r},500" fill="none" stroke="{BLUE}" stroke-width="5"/>' for r in (120, 200, 280))
b += tx(680, 110, 'leg bones') + thin(612, 102, 444, 110, INK, 3) + tx(100, 390, 'cushion|of fat') + thin(150, 394, 262, 402, INK, 3) + tx(690, 380, 'nerve endings|in the skin', 24) + thin(690, 418, 550, 452, INK, 3) + tx(400, 580, 'shaking in the soil', 26, BLUE)
put('expl.10.0', b)
# trade-off
b = rect(-10, 430, 820, 180, SAND, 0) + rect(20, 90, 370, 430, 'none') + rect(410, 90, 370, 430, 'none') + tx(205, 62, "a shell she doesn't like much", 24) + tx(595, 62, 'a shell she likes best', 24)
b += crab(110, 390, .9, False, '#b9b3a6', inside=False) + crab(580, 370, 1.35, False, '#e9a66b') + bolt(80, 190, 1.2) + bolt(500, 190, 1.2) + tx(215, 198, 'small shock') + tx(640, 198, 'same shock') + tx(205, 490, 'more crabs climb out') + tx(595, 490, 'more crabs stay in')
put('expl.12', b)
b = ''
for k, (cool, n1, n2, t) in enumerate((('very sweet', 1, 5, 'the cool one is just as sweet'), ('only a little|sweet', 4, 2, 'the cool one is less sweet'))):
    x = 20 + k * 390; b += rect(x, 90, 370, 480, '#fff') + tx(x + 185, 60, t, 24)
    for j, (c, s, n, h) in enumerate((('#ef8a6a', 'very sweet', n1, 'hot'), ('#9fcbe6', cool, n2, 'cool'))):
        xx = x + 95 + j * 180; b += rect(xx - 62, 330, 124, 60, c) + tx(xx, 370, h) + tx(xx, 440, s, 24) + ''.join(bee(xx - 36 + (i % 2) * 70, 292 - (i // 2) * 72, .62) for i in range(n))
put('expl.12.1', b + tx(205, 540, 'most bees keep off the heat', 23) + tx(595, 540, 'more bees put up with it', 23))
# four signs
b = ''.join(rect(20 + (k % 2) * 385, 20 + (k // 2) * 285, 375, 275, '#fff') for k in range(4))
b += sbee(190, 140, 1.5) + f'<circle cx="292" cy="100" r="28" fill="none" stroke="{RED}" stroke-width="5"/>' + tx(207, 268, '1  she cares for the sore place', 24)
b += g(el(0, 0, 26, 16, '#6b5a4a') + circ(-30, -4, 13, '#b3402e') + el(10, -18, 30, 10, '#dcefff', 20, 'opacity=".9"') + line([(-10, 14), (-14, 28)], 3) + line([(4, 15), (4, 30)], 3) + line([(16, 12), (22, 28)], 3), 500, 120, 1.3) + arr(456, 170, 420, 210, TEAL, 5) + ''.join(wl(sine(620 + k * 34, 130, 1, 1, 9), BLUE) + path(f'M{640 + k * 34},170 q-14,-22 0,-44 q14,-22 0,-44', 'none', 5, '#8e6bbf') for k in range(3)) + tx(675, 210, 'the smell that|came with shocks', 23) + tx(592, 268, '2  he learns to stay away', 24)
b += thin(207, 360, 207, 500, INK, 7) + thin(90, 372, 324, 372, INK, 7) + ''.join(thin(x, 372, x - 30, 430, INK, 3) + thin(x, 372, x + 30, 430, INK, 3) + el(x, 434, 46, 10, '#dfe5ea') for x in (90, 324)) + bolt(90, 400, .8) + crab(316, 418, .4, shell='#e9a66b') + tx(207, 552, '3  she weighs the hurt', 24)
b += hen(520, 440, 1.0) + bowl(660, 470, .9, '#8fd0c6') + tx(660, 410, 'with|painkiller', 23) + tx(592, 552, '4  a painkiller helps', 24)
put('expl.13', b)
# mood
b = rect(20, 90, 370, 400, '#fff') + rect(410, 90, 370, 400, '#fff') + tx(205, 62, 'a calm bee') + tx(595, 62, 'a bee who was just shaken', 25)
b += sbee(130, 300, 1.4, False, True) + tx(310, 320, '?', 70, '#8e6bbf') + g(sbee(0, 0, 1.4), 520, 300, 1, -24) + tx(715, 320, '?', 70, '#8e6bbf') + arr(560, 400, 480, 400, TEAL, 5) + tx(205, 450, 'puts out her tongue') + tx(595, 450, 'leans back')
put('expl.14', b + tx(400, 540, '?  the same smell, in between sweet and bitter', 26, '#8e6bbf'))
b = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>' for x, y, w, h, f in ((340, 60, 120, 180, '#eaf7ff'), (340, 360, 120, 180, '#eaf7ff'), (130, 240, 210, 120, '#3a4560'), (460, 240, 210, 120, '#3a4560'), (340, 240, 120, 120, '#b9cddc')))
b += path('M340,60 L460,60 L460,240 L670,240 L670,360 L460,360 L460,540 L340,540 L340,360 L130,360 L130,240 L340,240Z', 'none', 7) + lob(232, 300, .62, '#b5622d', -90) + tx(560, 130, 'bright arm') + tx(560, 480, 'bright arm') + tx(210, 214, 'dark arm') + tx(590, 214, 'dark arm') + tx(180, 400, 'the crayfish stays here', 23)
put('expl.14.0', b)
# family tree
b = f'<path d="M400,520 L400,430 M400,430 L180,300 L180,250 M400,430 L560,330 M560,330 L440,270 L440,250 M560,330 L670,270 L670,250" fill="none" stroke="#8a5f3c" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
b += person(180, 236, .78, '#e8a33b') + lob(440, 140, .85, '#b5622d') + bee(670, 140, 1.5) + ''.join(circ(x, y, 13, '#e36bb0') for x, y in ((180, 268), (440, 268), (670, 268), (400, 470))) + tx(290, 268, 'human', 25).replace('x="290"', 'x="110"') + tx(360, 268, 'crayfish', 24).replace('x="360"', 'x="370"') + tx(735, 268, 'bee', 25)
b += tx(200, 500, 'shared ancestor, more than|500 million years ago', 24) + circ(520, 528, 13, '#e36bb0') + tx(546, 536, 'serotonin and', 24, INK, 'start') + tx(546, 566, 'dopamine', 24, INK, 'start')
put('expl.15', b)
# who is conscious
def lizard(x, y, s): return g(path('M-60,10 Q-120,14 -150,-10', 'none', 9, '#8a7a4a') + el(-20, 6, 50, 15, '#a8985c') + el(42, -2, 24, 13, '#a8985c') + line([(-50, 16), (-66, 34)], 7) + line([(16, 16), (30, 34)], 7) + line([(-20, 18), (-30, 36)], 7) + dot(50, -6, 4), x, y, s)
def frog(x, y, s): return g(path('M-50,30 Q-66,-16 -10,-28 Q46,-30 50,12 Q48,32 0,32Z', '#7ab648') + circ(20, -28, 13, '#7ab648') + dot(22, -30, 5) + path('M-46,30 Q-70,-6 -34,-6 Q-10,8 -24,32Z', '#5f9a36') + line([(30, 28), (40, 40), (54, 40)], 7), x, y, s)
b = rect(20, 90, 760, 190, '#dff0d3') + rect(20, 350, 760, 230, '#fdf0c8') + tx(400, 62, 'strong scientific support for conscious experience') + tx(400, 330, 'at least a realistic possibility') + eleph(260, 264, .85) + crow(570, 200, 1.1)
b += lizard(150, 420, .8) + frog(330, 420, 1) + fish(510, 420, .95) + sbee(690, 430, 1) + scrab(200, 530, .6) + octo(410, 515, .75) + lob(640, 526, .55, '#4f6d8f', 90)
put('expl.16', b)
# time line
b = thin(60, 60, 60, 560, INK, 8)
for k, (yr, t, c) in enumerate((('over 2,000 years ago', "Jain and Buddhist teachers:|other animals feel pain as we do", GREEN), ('1637', "Descartes: they're like machines", RED), ('1871', 'Darwin: their minds differ from ours|in degree, not in kind', GREEN), ('1900s', "many scientists: don't ask,|feelings can't be measured", RED), ('2012', 'Cambridge Declaration', GREEN), ('2024', 'New York Declaration', GREEN))):
    y = 70 + k * 94; b += circ(60, y, 14, c) + tx(90, y + 2, yr, 24, c if c == RED else '#3d7f2c', 'start') + tx(90 + (290 if k == 0 else 100), y + 2, t, 24, INK, 'start')
put('expl.17', b)
b = el(200, 250, 130, 96, '#f4b6c6') + ''.join(path(d, 'none', 4, '#c46f8a') for d in ('M100,220 Q140,170 190,210 Q240,165 300,214', 'M90,262 Q130,236 180,270 Q220,240 310,270', 'M120,310 Q160,284 200,314 Q240,288 280,310')) + ''.join(circ(x, y, 10, '#ffd43b') for x, y in ((130, 240), (160, 292), (210, 236), (246, 296), (286, 246)))
b += arr(345, 250, 470, 250, INK, 7) + tx(405, 226, '?', 60, RED) + person(620, 480, 1.25, '#e8a33b', ((34, 2), (30, 20)), eyes='shut') + g(path('M0,-22 Q28,-18 26,10 Q14,34 -12,26 Q-30,10 -18,-12Z', '#f2a33a'), 640, 292, 1.0) + tx(200, 400, 'yellow: nerve cells|that are active now') + tx(620, 540, 'what the mango|tastes like to you')
put('expl.19', b)
b = rect(60, 40, 680, 520, '#fff', 14) + thin(400, 40, 400, 560, INK, 4) + thin(60, 120, 740, 120, INK, 4) + tx(230, 92, 'What I saw', 28, TEAL) + tx(570, 92, 'What I guess', 28, RED)
b += tx(230, 180, 'dropped the vada') + tx(230, 250, 'hopped back just as|a bigger crow landed') + tx(570, 180, 'scared?') + tx(570, 250, 'beak too full to call?') + crow(180, 450, 1.0) + el(300, 506, 22, 10, '#c9893a') + tx(570, 420, '?', 110, RED)
put('expl.20', b)
wire = lambda x, y, w, h: rect(x, y, w, h, '#eef2f6', 4) + ''.join(thin(x + k, y, x + k, y + h, '#8b93a5', 2) for k in range(18, w, 18)) + ''.join(thin(x, y + k, x + w, y + k, '#8b93a5', 2) for k in range(18, h, 18))
def litter(x, y, w, h): return rect(x, y, w, h, '#a9794a', 4) + ''.join(line([(x + 10 + (k * 47) % (w - 30), y + 10 + (k * 29) % (h - 20)), (x + 22 + (k * 47) % (w - 30), y + 14 + (k * 29) % (h - 20))], 4, 'stroke="#e6c58c"') for k in range(int(w * h / 900)))
put('expl.21', wire(40, 90, 330, 270) + litter(430, 90, 330, 270) + tx(205, 62, 'bare wire floor') + tx(595, 62, 'loose litter to scratch in') + hen(400, 470, 1.2) + tx(560, 490, '?', 60) + thin(400, 90, 400, 360, INK, 6) + tx(400, 586, 'the two cages seen from above', 24))
put('expl.21.0', wire(40, 90, 440, 340) + litter(560, 200, 170, 220)+ tx(260, 62, '4 times bigger, wire floor') + tx(645, 176, 'small, litter') + hen(590, 515, .9) + tx(350, 540, 'which one?'), None)
put('expl.22', scrab(150, 290, 1.25) + lob(400, 290, 1.25) + octo(640, 280, .92) + tx(150, 500, 'crab') + tx(400, 500, 'lobster') + tx(640, 500, 'octopus') + tx(400, 60, 'Britain, 2022: the law counts them|as animals who can feel', 27) )
# ------------------------------------------------------------------ others
put('summary', rect(-10, 480, 820, 130, SAND, 0) + eleph(200, 490, 1.15) + waves(340, 290, 3, 30, 16, .5, BLUE) + bee(560, 130, 1.5, 35) + crab(590, 450, 1.1, shell='#e9a66b') + tx(400, 560, 'a bee, an elephant and a hermit crab'))
put('term.10', path('M220,300 Q400,130 580,300 Q400,450 220,300Z', '#fff') + circ(400, 296, 72, '#6b4226') + dot(400, 296, 34) + dot(418, 276, 10, '#fff') + path('M212,290 Q400,110 588,290 L584,262 Q400,70 216,262Z', SKIN) + rect(20, 340, 120, 24, '#8fc1de') + ''.join(thin(154, 352 + d, 214, 340 + d * 2, BLUE, 4) for d in (-14, 0, 14)) + tx(90, 400, 'a puff of air|from a straw', 24) + tx(400, 520, 'the eyelid comes down by itself'))
# game
put('setup.g1.0', rect(70, 90, 150, 210, BLUE) + rect(84, 104, 150, 210, BLUE) + tx(158, 220, 'shells', 28, '#fff') + rect(300, 90, 150, 210, '#d9622b') + rect(314, 104, 150, 210, '#d9622b') + tx(388, 220, 'pinches', 28, '#fff') + rect(560, 90, 160, 220, '#fff') + crab(640, 210, .7) + tx(640, 290, 'your shell') + beans(300, 420, 12) + tx(380, 500, '12 beans'))
put('setup.g1.1', rect(90, 120, 240, 320, '#fff') + tx(210, 190, 'Pinch') + bolt(210, 270, 1.5) + tx(210, 400, 'strength 3', 30, RED) + rect(470, 120, 240, 320, '#fff') + tx(590, 190, 'Your shell') + g(path('M-78,20 Q-96,-20 -56,-34 Q-44,-70 0,-66 Q44,-58 44,0 Q40,30 10,32 Q-40,36 -78,20Z', '#b9b3a6'), 606, 290) + tx(590, 400, 'worth 2', 30, BLUE) + tx(400, 530, 'stay or leave?', 34))
put('setup.g1.2', rect(20, 80, 370, 460, '#fff') + rect(410, 80, 370, 460, '#fff') + tx(205, 56, 'stay', 32) + tx(595, 56, 'leave', 32) + bolt(205, 150) + tx(205, 220, 'the pinch has strength 3') + beans(178, 290, 3) + arr(205, 320, 205, 400, INK) + tx(205, 450, 'pay 3 beans') + beans(560, 140, 2) + arr(574, 166, 574, 216, INK) + tx(595, 250, 'pay 2 beans') + rect(450, 300, 110, 150, '#b9b3a6') + tx(505, 385, 'old', 24) + arr(505, 454, 505, 496, INK) + tx(505, 524, 'under the pile', 23) + rect(630, 300, 110, 150, BLUE) + tx(685, 385, 'new', 24, '#fff') + tx(690, 490, 'from the top', 23))
put('setup.g1.3', sheet(170, 40, 460, 520, 12) + tx(400, 110, 'my shell is worth 4') + tx(400, 200, '4 × 4 = 16', 40) + tx(400, 300, '5 beans left') + tx(400, 390, '16 + 5 = 21', 40) + tx(400, 490, '21 points', 34, RED))
# e1
tray = rect(50, 290, 190, 100, '#cfe6f5') + ''.join(rect(62 + (k % 4) * 43, 300 + (k // 4) * 42, 34, 34, '#fff', 6) for k in range(8))
put('setup.e1.0', rect(20, 400, 760, 30, '#a9794a') + tray + bowl(330, 366, 1, '#d9a066') + rect(420, 350, 110, 46, '#e36b6b') + timer(590, 318, '0:00') + ''.join(beans(660, 388 - k * 18, 4 - k) for k in range(3)) + thin(300, 250, 480, 230, '#e8a33b', 14) + tx(145, 270, 'ice cubes', 24) + tx(330, 470, 'bowl', 24) + tx(475, 470, 'towel', 24) + tx(590, 470, 'timer', 24) + tx(705, 470, 'beans', 24) + tx(390, 205, 'straw', 24))
put('setup.e1.1', beans(130, 290, 3, 3) + tx(160, 370, '3 tokens') + tx(310, 310, '=', 70) + circ(540, 280, 120, '#fff') + path('M540,280 L540,160 A120,120 0 0 1 559,161Z', '#f2a33a', 3) + ''.join(thin(round(540 + 104 * math.sin(k * .5236)), round(280 - 104 * math.cos(k * .5236)), round(540 + 117 * math.sin(k * .5236)), round(280 - 117 * math.cos(k * .5236)), INK, 4) for k in range(12)) + thin(540, 280, 556, 180, RED, 6) + tx(540, 450, '1 minute of a game|you choose'))
b = ''
for k, (h, p, n) in enumerate((('left hand', 'no prize', 0), ('right hand', '1 token for|10 seconds', 1), ('left hand', '3 tokens for|10 seconds', 3), ('right hand', 'no prize', 0))):
    x = 20 + k * 192; b += rect(x, 140, 184, 320, '#ffe9a8' if k == 3 else '#fff') + tx(x + 92, 185, f'round {k + 1}', 26, TEAL) + tx(x + 92, 235, h, 23) + rect(x + 64, 262, 56, 52, '#cfe6f5') + beans(x + 92 - (n - 1) * 14, 342, n) + tx(x + 92, 395, p, 23)
put('setup.e1.4', b + tx(688, 110, 'now', 30, RED) + tx(400, 530, 'the same test in round 1 and round 4'))
b = circ(300, 330, 190, SKIN) + path('M104,320 Q80,110 300,120 Q520,110 496,320 Q450,190 300,190 Q150,190 104,320Z', INK) + ''.join(path(f'M{x - 44},330 Q{x},292 {x + 44},330 Q{x},362 {x - 44},330Z', '#fff') + circ(x, 328, 18, '#6b4226') + dot(x, 328, 9) for x in (220, 380)) + path('M300,350 Q286,392 304,396', 'none', 4) + path('M260,440 Q300,458 340,440', 'none', 5)
b += rect(600, 322, 180, 20, '#e8a33b', 4) + ''.join(thin(590, 332 + d, 500, 330 + d * 1.6, BLUE, 4) for d in (-12, 0, 12)) + tx(690, 300, 'straw') + thin(430, 540, 600, 540, INK, 4) + thin(430, 528, 430, 552, INK, 4) + thin(600, 528, 600, 552, INK, 4) + dashed([(430, 350), (430, 520)], INK, 3) + dashed([(600, 350), (600, 520)], INK, 3) + tx(515, 580, "a hand's width", 25)
put('setup.e1.5', b)
put('setup.e1.6', table(40, 30, [('round', 110), ('prize', 250), ('hand', 120), ('seconds', 130), ('tokens', 110)], ['1', '2', '3', '4'], 50, 50) + ''.join(tx(275, 113 + k * 50, t, 23) + tx(460, 113 + k * 50, h, 23) for k, (t, h) in enumerate((('none', 'left'), ('1 for 10 seconds', 'right'), ('3 for 10 seconds', 'left'), ('none', 'right')))) + tx(40, 330, 'blinks in 5 puffs, no prize:', 25, INK, 'start') + rect(560, 300, 80, 42, '#fff') + tx(40, 385, 'blinks in 5 puffs, with a prize:', 25, INK, 'start') + rect(560, 356, 80, 42, '#fff') + ''.join(tx(40, 450 + k * 55, t, 25, INK, 'start') + thin(190, 454 + k * 55, 760, 454 + k * 55, INK, 3) for k, t in enumerate(('I think', 'I saw', 'why'))))
# e2
floor = rect(-10, 450, 820, 160, '#dfe5ea', 0) + ''.join(thin(x, 450, x, 505, '#b8c2cc', 3) for x in range(60, 800, 120))
def lying(x, y, s=1): return g(rect(-20, 4, 230, 20, '#e36b6b', 6) + rect(120, -34, 100, 30, '#4d4660', 10) + path('M0,-4 L4,-44 Q70,-60 130,-40 L130,-2Z', BLUE) + circ(-46, -26, 34, SKIN) + path('M-78,-34 Q-70,-70 -36,-62 Q-8,-50 -14,-20 Q-40,-44 -78,-34Z', INK) + thin(-66, -14, -54, -14, INK, 4) + line([(20, -34), (4, -74), (-30, -64)], 20) + line([(20, -34), (4, -74), (-30, -64)], 13, f'stroke="{SKIN}"'), x, y, s)
def sitting(x, y, s=1): return g(rect(-60, -100, 12, 100, '#a9794a', 2) + rect(14, -100, 12, 100, '#a9794a', 2) + rect(-60, -190, 12, 100, '#a9794a', 2) + rect(-62, -108, 92, 14, '#a9794a', 2) + path('M-40,-106 L-34,-190 Q-10,-204 18,-190 L22,-106Z', '#e8a33b') + path('M-30,-132 L64,-132 L64,-16 L38,-16 L38,-104 L-30,-104Z', '#4d4660') + el(60, -6, 24, 9, SKIN) + circ(-6, -232, 32, SKIN) + path('M-39,-230 Q-46,-270 -6,-268 Q34,-270 27,-230 Q16,-252 -6,-250 Q-28,-252 -39,-230Z', INK) + thin(-20, -230, -10, -230, INK, 4) + thin(2, -230, 12, -230, INK, 4) + ''.join(line([(a, -180), (a + d, -196), (b_, -226)], 19) + line([(a, -180), (a + d, -196), (b_, -226)], 12, f'stroke="{SKIN}"') for a, d, b_ in ((-32, -26, -40), (16, 26, 28))), x, y, s)
put('setup.e2.0', floor + person(120, 470, 1.15, '#7ab648', eyes='shut') + lying(370, 466, .95) + sitting(660, 470, 1.15) + ''.join(tx(x, 120, '?', 60, RED) for x in (120, 400, 660)) + tx(120, 540, 'standing') + tx(400, 540, 'ear on the floor') + tx(660, 540, 'bare feet'))
put('setup.e2.4', rect(-10, 500, 820, 110, '#dfe5ea', 0) + sitting(380, 510, 1.65) + tx(640, 130, 'hands over|both ears') + thin(560, 130, 450, 140, INK, 3) + tx(650, 420, 'bare feet flat|on the floor') + thin(560, 430, 510, 490, INK, 3) + tx(150, 130, 'eyes shut') + thin(215, 124, 330, 128, INK, 3))
put('setup.e2.5', table(40, 90, [('way of listening', 230)] + [(str(k), 62) for k in range(1, 7)] + [('right|out of 6', 120)], ['standing', 'ear on|the floor', 'bare feet'], 80, 90) + tx(400, 490, '1 to 6 are the six messages.|Put a tick for right and a cross for wrong.', 25))
# a1
def card(x, y, n, deg, L, t, tx_, ty): return sheet(x, y, 330, 440) + tx(x + 165, y + 48, 'bee ' + n, 30, TEAL) + circ(x + 165, y + 230, 140, COMB) + tx(x + 165, y + 122, 'up', 26) + waggle(x + 165, y + 230, deg, L) + dot(x + 165, y + 230, 7) + tx(x + tx_, y + ty, t, 25)
put('setup.a1.0', card(235, 60, 'A', 0, 62, 'for 2 seconds', 165, 412) + tx(400, 560, 'the circle is a piece of the comb, and the wavy line is her run', 24))
put('setup.a1.1', card(50, 60, 'B', 180, 92, 'for 3 seconds', 165, 412) + card(420, 60, 'C', 90, 31 + 20, 'for 1 second', 165, 412))
put('setup.a1.2', sheet(220, 20, 360, 560) + sun(400, 70, 28) + tx(500, 78, 'sun') + hive(400, 300, .8) + tx(480, 312, 'hive') + dashed([(400, 128), (400, 262)], '#f2a516', 4) + rect(30, 480, 160, 46, '#f5d77a', 2) + ''.join(thin(40 + k * 14, 480, 40 + k * 14, 498 if k % 5 else 506, INK, 2) for k in range(11)) + tx(110, 556, 'ruler') + thin(620, 300, 740, 300, INK, 5) + thin(620, 288, 620, 312, INK, 5) + thin(740, 288, 740, 312, INK, 5) + tx(680, 270, '3 centimetres') + tx(680, 346, '= 1 kilometre'))
# a2
put('setup.a2.0', rect(50, 60, 500, 480, '#fff', 12) + thin(300, 60, 300, 540, INK, 4) + thin(50, 130, 550, 130, INK, 4) + tx(175, 105, 'What I saw', 27, TEAL) + tx(425, 105, 'What I guess', 27, RED) + timer(670, 300, '10:00', 1.2))
grill = ''.join(thin(x, 80, x, 380, INK, 6) for x in range(430, 780, 60)) + rect(400, 60, 380, 20, '#8a5f3c') + rect(400, 380, 380, 24, '#8a5f3c')
put('setup.a2.1', rect(-10, 520, 820, 90, '#e3c9a0', 0) + rect(400, 70, 380, 320, '#cfe9f7', 0) + grill + crow(620, 318, 1, True) + person(200, 540, 1.35, '#e8a33b', ((70, 66), (20, 62)), plait=True) + g(rect(-44, -30, 88, 60, '#fff', 4) + thin(0, -30, 0, 30, INK, 3), 262, 432, 1, -8))
put('setup.a2.2', rect(60, 50, 680, 500, '#fff', 12) + tx(230, 110, 'What I saw', 27, TEAL) + tx(570, 110, 'What I guess', 27, RED) + thin(60, 132, 740, 132, INK, 4) + thin(400, 50, 400, 250, INK, 4) + tx(230, 200, 'what they did') + tx(570, 200, 'my guess') + f'<ellipse cx="570" cy="192" rx="110" ry="38" fill="none" stroke="{RED}" stroke-width="6"/>' + thin(60, 250, 740, 250, INK, 4) + tx(90, 320, 'It could also be:', 26, INK, 'start') + thin(90, 372, 710, 372, INK, 3) + tx(90, 440, "Next time I'll watch for:", 26, INK, 'start') + thin(90, 492, 710, 492, INK, 3))
# a3
spoon = lambda x, y, r=0: g(rect(-6, -10, 12, 120, '#c3cad2', 5) + el(0, -28, 20, 28, '#c3cad2'), x, y, 1, r)
put('setup.a3.0', rect(20, 420, 760, 30, '#a9794a') + tumbler(150, 420, 1, 1.5) + tumbler(350, 420, .5, 1.5) + tumbler(550, 420, 0, 1.5) + spoon(700, 300) + ''.join(tx(x, 500, t) for x, t in ((150, 'full'), (350, 'half full'), (550, 'empty'), (700, 'spoon'))) + tx(400, 130, 'the picture shows the water as if you could see inside', 24))
put('setup.a3.1', rect(-10, 450, 560, 30, '#a9794a') + tumbler(90, 450, 1, 1.2) + tumbler(220, 450, 0, 1.2) + bowl(350, 420, .8, '#8fc1de', grains('#6b2f2a', 10)) + bowl(470, 420, .8, '#8fc1de', grains('#d8b24a', 14)) + back(620, 300, 1.05) + tx(90, 520, 'full', 24) + tx(220, 520, 'empty', 24) + tx(350, 520, 'raisins', 24) + tx(476, 520, 'methi seeds', 24) + tx(640, 130, 'no peeping', 25))
put('setup.a3.2', rect(-10, 450, 560, 30, '#a9794a') + tumbler(90, 450, 1, 1.2) + tumbler(240, 450, .5, 1.2) + tumbler(390, 450, 0, 1.2) + back(620, 300, 1.05, arm=False) + tx(90, 520, 'full', 24) + tx(240, 520, 'half full', 24) + tx(390, 520, 'empty', 24) + tx(620, 140, '?', 80, RED))
put('setup.a3.3', sheet(110, 60, 580, 460) + tx(400, 130, 'The middle note') + ''.join(tx(160, 220 + k * 90, f'time {k + 1}:', 26, INK, 'start') + rect(290, 186 + k * 90, 40, 40, '#fff') + tx(344, 216 + k * 90, 'hand out', 25, INK, 'start') + rect(480, 186 + k * 90, 40, 40, '#fff') + tx(534, 216 + k * 90, 'kept back', 25, INK, 'start') for k in range(3)))
# a4
S4 = [('guards|the hurt|place', 130), ('learns|to stay|away', 130), ('weighs it|against some-|thing good', 186), ('a pain-|killer|helps', 130)]
put('setup.a4.0', table(30, 60, [('', 164)] + S4, [''] * 6, 110, 62))
b = ''
for k, (t, p) in enumerate((('trout', fish(0, 0, 1.1)), ('hermit crab', crab(-10, 0, .8)), ('octopus', octo(0, -10, .68)), ('bumblebee', sbee(0, 0, 1.3)), ('a knee', g(f'<path d="M-90,-20 L10,-20 L10,70" fill="none" stroke="{INK}" stroke-width="42" stroke-linejoin="round"/><path d="M-90,-20 L10,-20 L10,70" fill="none" stroke="{SKIN}" stroke-width="34" stroke-linejoin="round"/>' + f'<circle cx="16" cy="-18" r="30" fill="none" stroke="{RED}" stroke-width="5"/>', 10, -4, .85)), ('shore crab', scrab(0, 10, .9, '#6f8f5a')))):
    x, y = 140 + (k % 3) * 260, 150 + (k // 3) * 280; b += rect(x - 120, y - 120, 240, 260, '#fff') + g(p, x, y) + tx(x, y + 118, f'{k + 1}  {t}', 25)
put('setup.a4.1', b)
put('setup.a4.2', table(12, 60, [('', 155)] + [(a, w - 8) for a, w in S4] + [('ticks', 75)], ['trout', 'hermit crab', 'octopus', 'bumblebee', 'knee', 'shore crab'], 110, 62))
# p1
put('setup.p1.0', rect(-10, 530, 820, 80, '#e3c9a0', 0) + path('M420,210 Q600,180 800,120', 'none', 18, '#8a5f3c') + ''.join(el(x, y, 46, 16, GREEN, r) for x, y, r in ((760, 90, 20), (700, 190, -20), (470, 180, 20))) + crow(560, 134, .8) + crow(680, 112, .8, True) + ''.join(thin(x, 330, x, 530, INK, 5) for x in range(330, 800, 50)) + rect(310, 316, 490, 18, '#8a5f3c') + person(190, 550, 1.35, '#7ab648', ((70, 66), (20, 62))) + g(rect(-44, -30, 88, 60, '#fff', 4) + thin(0, -30, 0, 30, INK, 3), 252, 442, 1, -8))
put('setup.p1.1', table(30, 60, [('date, time,|weather', 210), ('what they did', 260), ('what happened|just before', 270)], ['day 1', 'day 2', 'day 3', 'day 4', 'day 5'], 90, 76))
put('setup.p1.2', sheet(110, 30, 580, 540) + ''.join(tx(150, y, t, 28, c, 'start') + ''.join(thin(150, y + 46 + k * 40, 650, y + 46 + k * 40, INK, 2.5) for k in range(n)) for y, t, n, c in ((90, 'My claim', 1, TEAL), (200, 'My evidence, day by day', 3, TEAL), (400, 'It could also be', 2, RED))))
# c1
put('setup.c1.0', rect(20, 40, 760, 300, '#cfe9f7', 0) + rect(20, 330, 760, 36, '#c9a46b') + bowl(300, 306, 1) + bowl(600, 306, 1) + crow(120, 272, .95) + tx(300, 240, '?', 60, RED) + tx(600, 240, '?', 60, RED) + tx(300, 420, 'food 1') + tx(600, 420, 'food 2'), None)
coin = lambda x, y: circ(x, y, 40, '#e8c04a') + circ(x, y, 30, '#f5d77a') + tx(x, y + 10, '₹1', 26)
put('setup.c1.1', sheet(60, 60, 430, 460) + tx(275, 120, 'My test') + g(rect(-8, -90, 16, 160, '#f2b632', 3) + poly([(-8, 70), (8, 70), (0, 94)], '#f6dcc6'), 420, 400, 1, 30) + bowl(640, 150, .9) + bowl(640, 290, .9) + coin(640, 430) + tx(640, 510, 'toss it for the sides', 24))
put('setup.c1.2', person(400, 430, 1.35, '#8e6bbf', plait=False) + cloud(610, 110, 110, 66, tx(610, 138, '?', 70, RED), ((470, 170, 9), (494, 150, 14))) + rect(20, 420, 760, 34, '#a9794a') + bowl(230, 396, 1, '#8fc1de', grains('#fff', 14)) + bowl(570, 396, 1, '#8fc1de', grains('#9a4a2f', 16)) + tx(230, 500, 'rice') + tx(570, 500, 'ragi') + tx(400, 560, "the 'bird' keeps the favourite secret", 25))
put('setup.c1.3', sheet(150, 40, 500, 520) + tx(400, 110, 'My plan', 32, TEAL) + ''.join(tx(190, 190 + k * 76, f'{k + 1}', 28, INK, 'start') + thin(230, 194 + k * 76, 610, 194 + k * 76, INK, 3) for k in range(5)))
# things
def things(k, items): put(k, rect(20, 20, 760, 560, '#f4dfb8', 20) + ''.join(g(p, 130 + (i % 4) * 180, 170 + (i // 4) * 270) + tx(130 + (i % 4) * 180, 270 + (i // 4) * 270, t, 23) for i, (t, p) in enumerate(items)))
paper, pencil = sheet(-45, -60, 90, 120, 2), g(rect(-9, -60, 18, 100, '#f2b632', 3) + poly([(-9, 40), (9, 40), (0, 62)], '#f6dcc6'), 0, 0, 1, 25)
things('flow.a3', [('three tumblers', ''.join(tumbler(x, 50, 0, .7) for x in (-54, 0, 54))), ('water', g(path('M-40,-60 L36,-60 L30,50 L-34,50Z', '#7cc4ee') + path('M36,-40 Q70,-30 32,20', 'none', 7), 0, 0)), ('spoon', spoon(0, -50)), ('raisins', bowl(0, 20, .9, '#d9a066', grains('#6b2f2a', 10))), ('methi seeds', bowl(0, 20, .9, '#d9a066', grains('#d8b24a', 16))), ('paper', paper), ('pencil', pencil)])
chair = rect(-34, -70, 10, 130, '#a9794a', 2) + rect(28, 0, 10, 60, '#a9794a', 2) + rect(-34, -6, 72, 12, '#a9794a', 2) + rect(-34, -70, 10, 60, '#a9794a', 2)
things('flow.e2', [('die', die(0, 10, 5, 1.1)), ('towel', rect(-60, -24, 120, 60, '#e36b6b')), ('measuring tape', circ(0, 10, 44, '#f5d77a') + circ(0, 10, 16, '#fff') + rect(34, 34, 50, 16, '#f5d77a', 2)), ('chair', chair), ('results table', table(-60, -50, [('', 40), ('', 40), ('', 40)], ['', ''], 30, 36)), ('pencil', pencil)])
things('flow.c1', [('paper', paper), ('pencil', pencil), ('two bowls', bowl(-8, -24, .8) + bowl(8, 34, .8)), ('coin', coin(0, 10)), ('rice', g(grains('#fff', 30, 36), 0, 30)), ('ragi', g(grains('#9a4a2f', 30, 36), 0, 30))])
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, s in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(s)

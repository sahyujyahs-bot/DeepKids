"""Pictures for sci.seeds-and-life-cycles.plant-life-cycle.L5.
python3 app/build/drawings_py/rw_plant_life_cycle_l5.py <out dir>   writes <key>.svg files."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, leaf, INK
from l45_h4 import rect, path, dashed, thin, pol
from l5_two_strands import big, TEAL

GREEN, DARK, SOIL, WOOD, STRAW, RED, BLUE, ORANGE, YEL, PAPER = '#6fb84a', '#3b8a3e', '#b98a5a', '#9a6b43', '#d9b660', '#d0392b', '#4a7fd0', '#e8833a', '#f6c744', '#fffdf5'
out = {}
RND = random.Random(4)
def scatter(n, x0, y0, x1, y1): return [(RND.randint(x0, x1), RND.randint(y0, y1)) for _ in range(n)]
def P(key, *b): out[key] = wrap(''.join(b))
def B(x, y, s, n=26, c=INK, a='middle'): return big(x, y, s, n, c, a)
def lines(x, y, ss, n=26, c=INK, a='middle', gap=None): return ''.join(B(x, y + k * (gap or n * 1.25), s, n, c, a) for k, s in enumerate(ss))
def ar(x1, y1, x2, y2, c=RED, w=6):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; h = 10 + w * 1.6
    bx, by = x2 - ux * h, y2 - uy * h
    return thin(x1, y1, round(bx), round(by), c, w) + f'<polygon points="{x2},{y2} {bx - uy * h * .6:.0f},{by + ux * h * .6:.0f} {bx + uy * h * .6:.0f},{by - ux * h * .6:.0f}" fill="{c}"/>'
def soil(y, x=-10, w=820, h=None): return rect(x, y, w, h or 620 - y, SOIL, 0)
def cross(x, y, r=18, c=RED): return thin(x - r, y - r, x + r, y + r, c, 8) + thin(x - r, y + r, x + r, y - r, c, 8)
def tick(x, y, c='#2e8b3d'): return f'<polyline points="{x-16},{y} {x-4},{y+13} {x+18},{y-14}" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'

# ---- plants, all standing on (0, 0)
def flower(x, y, r=16, f=YEL, c='#8b2b3b', n=5): return ''.join(el(round(x + math.sin(k * 2 * math.pi / n) * r), round(y - math.cos(k * 2 * math.pi / n) * r), r * .8, r * .62, f, round(k * 360 / n - 90)) for k in range(n)) + circ(x, y, r * .45, c)
def stemmed(h, pairs, f=GREEN, top='', lw=34):
    b = line([(0, 0), (0, -h)], 7, f'stroke="{DARK if f == GREEN else "#a8843a"}"')
    for k in range(pairs):
        y = -h * (k + 1) / (pairs + .6); s = 1 - k * .1
        b += leaf(-lw * s, y - 8, lw * s, 13 * s, 24, f) + leaf(lw * s, y - 20, lw * s, 13 * s, -24, f)
    return b + top
def pod(x, y, L=60, f=GREEN, rot=0): return f'<path class="o" transform="translate({x} {y}) rotate({rot})" d="M-9,0 Q-15,{-L*.5} 0,{-L} Q15,{-L*.5} 9,0 Q0,8 -9,0Z" fill="{f}"/>'
def mustard(s=1, dry=False, seedling=False):
    f = STRAW if dry else GREEN
    if seedling: return g(stemmed(26, 1, GREEN, '', 20), 0, 0, s)
    top = ''.join(dot(a, b, 9, YEL) + f'<circle cx="{a}" cy="{b}" r="9" fill="none" stroke="{INK}" stroke-width="2.5"/>' for a, b in ((-16, -172), (0, -184), (16, -172), (-7, -160), (9, -160))) if not dry else ''.join(line([(0, -120 - 18 * k), (22 * (-1) ** k, -138 - 18 * k)], 3) + pod(22 * (-1) ** k, -136 - 18 * k, 34, '#c9973f', 16 * (-1) ** k) for k in range(3))
    return g(stemmed(165, 3, f, top), 0, 0, s)
def tree(s=1, fruit='', f=DARK):
    b = rect(-13, -95, 26, 95, WOOD, 4) + circ(-42, -125, 44, f) + circ(42, -125, 44, f) + circ(0, -165, 54, f)
    if fruit: b += ''.join(el(x, y, 9, 12, fruit) for x, y in ((-50, -108), (-18, -120), (22, -112), (54, -122), (0, -160), (-30, -165), (30, -168)))
    return g(b, 0, 0, s)
def sapling(s=1): return g(line([(0, 0), (0, -62)], 7, f'stroke="{WOOD}"') + leaf(-20, -50, 20, 9, 24) + leaf(20, -58, 20, 9, -24) + leaf(0, -76, 9, 18), 0, 0, s)
def coconut(s=1):
    b = path('M-12,0 Q-4,-120 8,-236 L26,-236 Q16,-120 14,0Z', '#b08a5c')
    for k in range(1, 10): b += thin(-8 + k * 1.9, -24 * k, 15 + k * 1.1, -24 * k, INK, 2)
    for dx, dy in ((-95, 20), (-85, -30), (-45, -62), (45, -66), (92, -30), (100, 24)): b += path(f'M17,-238 Q{17+dx*.6},{-246+dy*1.2} {17+dx},{-238+dy+22} Q{17+dx*.5},{-236+dy*.7} 17,-238Z', GREEN)
    return g(b + circ(3, -224, 12, '#7aa23c') + circ(30, -222, 12, '#7aa23c') + circ(16, -214, 12, '#7aa23c'), 0, 0, s)
def paddy(stage, s=1):
    f = (GREEN, GREEN, '#a9bf4a', STRAW)[stage]; h = (34, 105, 120, 105)[stage]; b = ''
    for k, dx in enumerate((-30, -16, 0, 16, 30)): b += path(f'M{dx*.25},0 Q{dx*.5},{-h*.6} {dx*1.3},{-h+abs(dx)*.6} Q{dx*.9},{-h*.5} {dx*.25+5},0Z', f, 2.5)
    if stage == 2:
        for d in (-1, 1): b += path(f'M{4*d},-60 Q{10*d},-150 {52*d},-112', 'none', 3) + ''.join(el(round(d * (16 + 9 * k)), -126 + (k - 1) * (k - 1) * 3 + 8, 5, 9, YEL, 30 * d) for k in range(5))
    return g(b, 0, 0, s)
def carrot(year, s=1, c=ORANGE):
    b = path('M-20,0 Q-16,60 0,104 Q16,60 20,0Z' if year == 1 else 'M-10,0 Q-8,50 0,92 Q8,50 10,0Z', c if year == 1 else '#c98a55')
    if year == 1: b += ''.join(leaf(x, y, 30, 9, r) for x, y, r in ((-26, -24, 40), (26, -24, -40), (-10, -36, 70), (12, -36, -70)))
    else:
        b += line([(0, 0), (0, -150)], 6, f'stroke="{DARK}"') + leaf(-24, -40, 24, 9, 24) + leaf(24, -62, 24, 9, -24)
        for dx in (-40, -20, 0, 20, 40): b += thin(0, -130, dx, -166 - (40 - abs(dx)) * .3, DARK, 4) + f'<circle cx="{dx}" cy="{-170-(40-abs(dx))*.3}" r="11" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    return g(b, 0, 0, s)
def fern(s=1):
    b = ''
    for r in (-58, -28, 0, 28, 58):
        q = line([(0, 0), (0, -120)], 4, f'stroke="{DARK}"') + ''.join(el(d * (19 - k * 1.6), -22 - k * 12, 17 - k * 1.7, 6, GREEN, -22 * d) for k in range(8) for d in (-1, 1))
        b += g(q, 0, 0, 1, r)
    return g(b, 0, 0, s)
def bee(x, y, s=1): return g(el(4, -24, 20, 11, '#eaf4fb', -25) + el(0, 0, 28, 17, YEL) + line([(-6, -16), (-6, 16)], 7) + line([(8, -15), (8, 15)], 7) + circ(-30, 0, 11, '#5b4630') + line([(-36, -9), (-46, -20)], 3), x, y, s)
def bhindi(stage, s=1):
    if stage == 2: return g(stemmed(120, 3), 0, 0, s)
    return g(stemmed(120, 3, GREEN, flower(0, -132, 18, '#fbeaa0')), 0, 0, s)
def bseed(x, y, r=20, f='#8a9a72'): return el(x, y, r, r * .85, f)

# ---- things
def rajma(x, y, s=1, f='#a5342c'): return g(f'<path class="o" d="M-22,4 C-26,-16 -8,-22 4,-16 C22,-16 30,2 18,12 C10,18 6,6 -2,8 C-10,10 -18,18 -22,4Z" fill="{f}"/>', x, y, s)
def die(x, y, n, s=52, f='#fff'):
    q = s * .26; d = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}[n]
    return rect(x - s / 2, y - s / 2, s, s, f, 10) + ''.join(dot(x + a * q, y + b * q, s * .09) for a, b in d)
def pencil(x, y, rot=35, s=1): return g(rect(-8, -60, 16, 88, YEL, 2) + rect(-8, -76, 16, 16, '#f2a0b0', 4) + poly([(-8, 28), (8, 28), (0, 50)], '#f3d9b0') + poly([(-3, 42), (3, 42), (0, 50)], INK), x, y, s, rot)
def sheet(x, y, w, h, f=PAPER): return rect(x, y, w, h, f, 4)
def pot(x, y, w=130, h=100, lab=''): return poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w * .36, y), (x - w * .36, y)], '#cf6a45') + rect(x - w / 2 - 7, y - h - 16, w + 14, 22, '#dd7c55', 5) + (rect(x - 20, y - h * .66, 40, 38, '#fff', 4) + B(x, y - h * .66 + 29, lab, 28) if lab else '')
def book(x, y, s=1): return g(rect(-46, -62, 92, 124, '#6aa5dc', 6) + rect(-28, -44, 60, 30, '#fff', 3) + ''.join(thin(-50, -46 + 18 * k, -40, -46 + 18 * k, '#fff', 5) for k in range(6)), x, y, s)
def tray(): return rect(30, 30, 740, 540, '#ead6a9', 22)
def ruler(x, y, w=180): return rect(x, y, w, 36, '#f3d985', 3) + ''.join(thin(x + 10 + k * (w - 20) / 15, y, x + 10 + k * (w - 20) / 15, y + (16 if k % 5 == 0 else 10), INK, 2.5) for k in range(16))
def squared(x, y, w=130, h=150): return sheet(x, y, w, h) + ''.join(thin(x + k, y + 3, x + k, y + h - 3, '#9cc4e6', 1.5) for k in range(14, w, 14)) + ''.join(thin(x + 3, y + k, x + w - 3, y + k, '#9cc4e6', 1.5) for k in range(14, h, 14))
def three(x, y, w=150, h=100, at=None, names=True, arrows=True):
    b = ''
    for k, n in enumerate((('New', 'seedling'), ('One year', 'old'), ('Two years', 'old or more'))):
        X = x + k * (w + 40); b += rect(X, y, w, h, PAPER) + (lines(X + w / 2, y + h + 32, n, 25) if names else '')
        if k < 2 and arrows: b += ar(X + w + 4, y + h / 2, X + w + 38, y + h / 2)
        if at == k: b += rajma(X + w / 2, y + h / 2, 1.2)
    return b
def jar(x, y, f, name, w=110, h=140): return rect(x - w / 2, y - h, w, h, '#eef6fa', 14) + f'<rect x="{x-w/2+6}" y="{y-h*.72}" width="{w-12}" height="{h*.72-6}" rx="8" fill="{f}"/>' + rect(x - w / 2 + 6, y - h - 20, w - 12, 24, '#c9ced6', 6) + B(x, y + 34, name, 27)
def cocofruit(x, y, r=52): return circ(x, y, r, '#8a5f3a') + ''.join(thin(x - r * .6 + k * 14, y - r * .5, x - r * .7 + k * 16, y + r * .5, '#5f3f25', 2.5) for k in range(5)) + dot(x - 10, y - 14, 5) + dot(x + 10, y - 14, 5) + dot(x, y + 2, 5)
def tamarind(x, y, s=1): return g(tubey('M-50,10 Q-30,-26 0,-10 Q24,4 50,-20', 24, '#8b5a33') + ''.join(dot(a, b, 3, '#5f3b20') for a, b in ((-34, -6), (-6, -10), (22, -2))), x, y, s)
def tubey(d, w, c): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+7}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def banana(x, y, s=1): return g(''.join(path(f'M{-30+k*16},-20 Q{-46+k*22},20 {-8+k*16},44 Q{-24+k*20},14 {-18+k*16},-20Z', YEL) for k in range(3)) + rect(-30, -32, 54, 14, '#7b5a2a', 4), x, y, s)
def lamp(x, y): return poly([(x - 34, y), (x + 34, y), (x + 20, y - 34), (x - 20, y - 34)], '#8a93a8') + circ(x, y + 8, 14, '#ffe36b') + ''.join(thin(x + d * 16, y + 28, x + d * 30, y + 54, '#f2b116', 5) for d in (-1, 0, 1))

# ======== opening, summary
P('hook', rect(40, 420, 720, 26, WOOD, 4), rect(40, 190, 720, 26, WOOD, 4), jar(110, 420, '#e9dfc0', ''), jar(240, 420, '#7f9a4a', ''), jar(370, 420, '#4b3320', ''),
  B(110, 488, 'rice', 29), B(240, 488, 'moong', 29), B(370, 488, 'mustard', 29), cocofruit(530, 364), B(530, 488, 'coconut', 29), tamarind(685, 394, .9), B(685, 488, 'tamarind', 29),
  lines(240, 80, ['from plants that lived', 'for a few months'], 28, TEAL), lines(610, 80, ['from trees', 'older than you'], 28, TEAL), thin(450, 60, 450, 168, INK, 3))
ST = ['Germination', 'Growth', 'Flowering', 'Pollination', 'Fertilisation', 'Fruit and seeds', 'Seed dispersal']
P('summary', soil(500), g(mustard(1.25), 120, 500), g(coconut(1.3), 655, 500), lines(120, 190, ['mustard', 'about 4 months'], 27), B(600, 560, 'coconut palm, about 80 years', 27), rect(232, 60, 300, 420, PAPER, 14), B(382, 100, 'the same seven stages', 25, TEAL),
  *[B(256, 156 + k * 50, f'{k+1}  {s}', 27, INK, 'start') for k, s in enumerate(ST)], B(120, 560, '(not to scale)', 23))

# ======== card 1
def seed_in(x, y): return el(x, y, 15, 12, '#8a9a72') + path(f'M{x},{y+10} Q{x+5},{y+28} {x-3},{y+40}', 'none', 4, '#f3ead0')
def stage(k):
    if k == 1: return rect(-58, 0, 116, 48, SOIL, 0) + line([(0, 8), (0, -14)], 5, f'stroke="{DARK}"') + leaf(-12, -18, 12, 6, 24) + leaf(12, -18, 12, 6, -24) + el(0, 10, 11, 9, '#8a9a72') + path('M0,18 Q5,30 -3,42', 'none', 4, '#f3ead0')
    if k == 2: return g(bhindi(2, .62), 0, 46)
    if k == 3: return g(bhindi(3, .6), 0, 46)
    if k == 4: return flower(-10, 12, 26, '#fbeaa0') + bee(24, -18, .8)
    if k == 5: return circ(-16, 6, 17, '#bcd8f5') + circ(14, 6, 26, '#f6b8c4') + dot(-16, 6, 5) + dot(16, 6, 7)
    if k == 6: return g(pod(0, 40, 82), 0, 0)
    return pod(-14, 36, 80, '#c9973f', -14) + pod(16, 36, 80, '#c9973f', 14) + ''.join(dot(x, y, 7, '#6b7450') for x, y in ((0, 16), (-4, 36), (10, 44), (36, 40)))
pos = [(400, 80), (600, 130), (704, 318), (560, 490), (240, 490), (96, 318), (200, 130)]
b = B(400, 290, 'bhindi', 36, TEAL) + B(400, 328, 'from seed to new seeds', 25)
for k, (x, y) in enumerate(pos):
    b += rect(x - 66, y - 62, 132, 112, PAPER, 12) + f'<g transform="translate({x} {y-6}) scale(.95)">{stage(k+1)}</g>' + circ(x - 62, y - 58, 20, '#fff') + B(x - 62, y - 49, str(k + 1), 26)
    b += B(x, y + 80, ('germination', 'growth', 'flowering', 'pollination', 'fertilisation', 'fruit and seeds', 'dispersal')[k], 25)
for p, q in (((470, 76), (530, 100)), ((670, 130), (716, 244)), ((694, 412), (632, 456)), ((484, 490), (318, 490)), ((168, 456), (106, 412)), ((84, 244), (130, 130)), ((270, 100), (330, 76))):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy)
    if L > 12: b += ar(*p, *q)
P('expl.0', b)
def baby(x, y, s): return g(el(0, 0, 70, 56, '#6f7d58') + el(0, 0, 58, 45, '#fff4d2') + path('M-30,-16 Q0,-34 28,-12 Q10,-6 6,8 Q0,26 -18,26 Q-4,10 -8,-2 Q-18,-10 -30,-16Z', '#cfe6a0'), x, y, s)
P('expl.0.0', soil(330), baby(150, 400, 1.15), B(150, 500, 'dry seed, cut open', 24), lines(120, 190, ['baby plant', '(pale green)'], 24), ar(120, 232, 138, 384, INK, 4), lines(290, 250, ['food', '(cream)'], 24), ar(276, 286, 206, 386, INK, 4), lines(56, 288, ['coat'], 24), ar(62, 298, 82, 356, INK, 4),
  bseed(440, 392, 34), path('M436,420 Q450,470 430,520', 'none', 9, '#f3ead0'), lines(440, 290, ['1  root', 'comes out'], 26, TEAL), B(510, 490, 'root', 25),
  bseed(660, 392, 30), path('M658,418 Q676,490 648,560', 'none', 9, '#f3ead0'), path('M640,500 L606,530 M668,470 L706,500', 'none', 6, '#f3ead0'), path('M660,366 Q664,300 660,250', 'none', 8, DARK), leaf(634, 240, 28, 13, 24), leaf(686, 240, 28, 13, -24), B(660, 190, '2  then the shoot', 26, TEAL), B(736, 300, 'shoot', 25), B(752, 545, 'root', 25))

# ======== card 2
def cutflower(x, y, s=1, male=True, cells=3, tube=True, grain=True):
    b = path('M-46,40 Q-170,-60 -190,-190 Q-90,-170 -40,-20Z', '#fbeaa0') + path('M46,40 Q170,-60 190,-190 Q90,-170 40,-20Z', '#fbeaa0') + path('M-12,-150 L12,-150 L16,40 L-16,40Z', '#cfe3a2') + el(0, -156, 34, 15, '#a8324a')
    b += path('M0,20 Q-74,30 -62,120 Q-40,176 0,178 Q40,176 62,120 Q74,30 0,20Z', '#a7d07a') + rect(-9, 170, 18, 60, DARK, 2)
    for k in range(cells): b += circ(0, 66 + k * 40, 17, '#fff') + dot(0, 66 + k * 40, 8, '#e0607a')
    if tube: b += path('M0,-176 L0,46', 'none', 7, '#f08a24')
    if grain: b += circ(0, -184, 17, YEL)
    if male: b += circ(0, -30, 7, '#3f7fd0')
    return g(b, x, y, s)
P('expl.1', thin(400, 30, 400, 570, INK, 3), B(200, 60, '4  pollination', 32, TEAL), B(600, 60, '5  fertilisation', 32, TEAL), cutflower(200, 340, .78, False, 3, False, True), bee(262, 172, 1.1), B(200, 550, 'pollen reaches the sticky tip', 25),
  circ(560, 290, 74, '#bcd8f5'), circ(660, 290, 96, '#f6b8c4'), dot(560, 290, 17, '#3f7fd0'), dot(668, 290, 24, '#e0607a'), lines(480, 160, ['male', 'cell'], 26), ar(490, 200, 530, 240, INK, 4), B(700, 160, 'egg cell', 26), ar(700, 170, 684, 200, INK, 4), lines(600, 460, ['two cells join', 'and become one'], 27), B(600, 550, '(drawn much bigger)', 24))
P('expl.1.0', cutflower(400, 320, 1.18), B(560, 92, 'pollen grain', 28, INK, 'start'), thin(424, 102, 550, 86), B(120, 92, 'sticky tip', 28), thin(190, 92, 362, 134), B(690, 300, 'pollen tube', 28), thin(606, 292, 408, 240), B(110, 320, 'male cell', 28), thin(180, 310, 388, 286), B(690, 420, 'egg cell', 28), thin(630, 412, 414, 398), B(140, 470, 'each egg cell has', 25), B(140, 502, 'a tiny case', 25), thin(250, 476, 380, 448), B(620, 560, '(cells drawn much bigger)', 24))
out['term.5'] = out['expl.1.0']
P('ws.ws-core.11', cutflower(400, 320, 1.18, False), *[circ(x, y, 32, '#fff') + B(x, y + 12, n, 36) + thin(x - 32 if x > 400 else x + 32, y, a, c) for n, x, y, a, c in (('1', 620, 92, 422, 102), ('2', 680, 270, 408, 240), ('3', 680, 420, 414, 398))])

# ======== card 3
b = ''
for k, (d, t) in enumerate((('first day', 'flower is open'), ('next day', 'petals drop'), ('5 days later', 'green pod'), ('6 weeks later', 'dry pod, ripe seeds'))):
    x = 105 + k * 197
    b += B(x, 110, d, 27, TEAL) + line([(x, 480), (x, 340)], 8, f'stroke="{DARK if k<3 else "#a8843a"}"')
    b += (flower(x, 300, 44, '#fbeaa0') if k == 0 else pod(x, 344, 44) + el(x + 38, 452, 24, 12, '#efd98a', 30) + el(x - 40, 462, 24, 12, '#efd98a', -20) if k == 1 else pod(x, 344, 150, GREEN) if k == 2 else pod(x - 16, 344, 170, '#c9973f', -10) + pod(x + 16, 344, 170, '#c9973f', 10) + ''.join(dot(x + a, c, 9, '#6b7450') for a, c in ((0, 220), (0, 250), (2, 282), (34, 396), (-30, 430), (18, 456))))
    b += lines(x, 528, [t] if k < 3 else ['dry pod,', 'ripe seeds'], 25)
    if k < 3: b += ar(x + 76, 400, x + 122, 400)
P('expl.2', soil(480, h=8), b)
b = ''
for k, s in enumerate((('1 germi-', 'nation'), ('2', 'growth'), ('3 flow-', 'ering'), ('4 polli-', 'nation'), ('5 fertili-', 'sation'), ('6 fruit', 'and seeds'), ('7 dis-', 'persal'))):
    x, y = (40 + k * 190, 150) if k < 4 else (135 + (k - 4) * 190, 370); gr = k > 3
    b += rect(x, y, 150, 110, '#d5d5d5' if gr else '#cfe8b8', 12) + lines(x + 75, y + 46, s, 26, '#70747f' if gr else INK) + (cross(x + 75, y + 55, 44) if k == 3 else '')
    if k not in (3, 6): b += ar(x + 153, y + 55, x + 187, y + 55, '#9a9a9a' if gr else RED)
P('expl.2.1', b, B(400, 90, 'no insect visits the pumpkin flower', 29, TEAL), B(400, 325, 'stage 4 fails, and the rest can\'t happen', 27), ar(690, 264, 690, 300, '#9a9a9a'), B(400, 540, 'grey = does not happen', 26))

# ======== card 4
def dots(x, y): return g(el(0, 0, 92, 30, GREEN, -12) + ''.join(dot(-64 + 21 * k, 2 - 4.4 * k + d, 7, '#7a4a22') for k in range(7) for d in (-9, 13)), x, y)
def heart(x, y, s=1): return g('<path class="o" d="M0,40 C-70,0 -56,-46 -20,-42 C-6,-40 0,-26 0,-18 C0,-26 6,-40 20,-42 C56,-46 70,0 0,40Z" fill="#8fcf6a"/>', x, y, s)
P('expl.3', g(fern(1.15), 400, 200), B(630, 110, 'grown fern', 26), dots(660, 260), lines(672, 336, ['brown dots', 'under a leaf'], 25), *[dot(x, y, 4, '#7a4a22') for x, y in scatter(40, 600, 430, 750, 520)], lines(672, 560, ['spores in the wind'], 25),
  heart(360, 470, 1.1), lines(360, 548, ['tiny flat plant', '(much enlarged)'], 24), heart(120, 410, .8), g(fern(.45), 120, 400), lines(120, 476, ['young fern', 'grows from it'], 25), ar(500, 170, 590, 226), ar(700, 376, 690, 420), ar(580, 480, 450, 474), ar(286, 470, 210, 430), ar(150, 320, 290, 210), B(400, 300, 'life of a fern', 32, TEAL))
b = B(560, 74, 'fern', 30, TEAL) + B(690, 74, 'bhindi', 30, TEAL)
for k, s in enumerate(ST):
    y = 124 + k * 64; b += rect(60, y - 32, 690, 56, '#fff' if k % 2 else '#eef5df', 6) + B(84, y + 7, f'{k+1}  {s}', 28, INK, 'start') + (tick(560, y - 4) if k in (0, 1, 4, 6) else cross(560, y - 4, 14)) + tick(690, y - 4)
P('expl.3.0', b, B(400, 580, 'tick = has this stage, cross = does not', 24))

# ======== card 5
def cone(x, y, s=1, f='#a9744a', rot=0): return g(el(0, 0, 44, 70, f) + ''.join(path(f'M{-38+8*abs(k)*.5},{k*18} Q0,{k*18+22} {38-8*abs(k)*.5},{k*18}', 'none', 3) for k in (-2, -1, 0, 1, 2)), x, y, s, rot)
needles = lambda x, y, d: ''.join(thin(x, y, x + d * 70, y - 44 + 16 * k, DARK, 5) for k in range(6))
P('expl.4', tubey('M30,150 Q200,110 420,160', 16, WOOD), needles(110, 140, -1), needles(200, 130, 1), needles(330, 140, 1), *[cone(180 + k * 34, 190, .36, '#f0c95a') for k in range(3)], lines(190, 262, ['small cones', 'make pollen'], 26), *[dot(x, y, 4, '#e0a81c') for x, y in scatter(50, 300, 200, 500, 300)], ar(320, 250, 480, 290), B(400, 350, 'wind carries pollen', 25, TEAL),
  tubey('M780,110 Q680,110 610,190', 16, WOOD), needles(720, 116, -1), cone(590, 270, 1.15, '#a9744a', 12), lines(706, 290, ['seed', 'cone'], 26),
  path('M140,420 Q260,380 370,430 Q380,520 260,540 Q140,530 140,420Z', '#c08a5a'), *[el(x, 490, 17, 22, '#5b3a22') + path(f'M{x-14},470 Q{x-24},410 {x+4},404 Q{x+22},420 {x+14},470Z', '#f0dcae') for x in (212, 298)], lines(560, 440, ['one scale of the seed cone:', 'two seeds with wings,', 'no fruit around them'], 26), ar(420, 470, 384, 474, INK, 4), ar(540, 350, 372, 410, '#8a8a8a', 5))

# ======== card 6
X = lambda m: 170 + m * 15.5
def row(y, name, kind, c): return B(20, y - 60, name, 29, INK, 'start') + B(20, y - 28, kind, 25, c, 'start') + thin(170, y, 790, y, INK, 3)
b = ''.join(dashed([(X(m), 90), (X(m), 540)], '#a9a9a9', 2.5) + B(X(m + 6), 70, f'year {m//12+1}', 26, TEAL) for m in (0, 12, 24)) + dashed([(X(36), 90), (X(36), 540)], '#a9a9a9', 2.5)
P('expl.5', b, row(200, 'paddy', 'annual', TEAL), g(paddy(0, .6), X(1), 200), g(paddy(2, .6), X(4.4), 200), B(X(7.4), 180, 'dies', 25, RED, 'start'),
  row(350, 'carrot', 'biennial', TEAL), g(carrot(1, .32), X(2.5), 318), g(carrot(1, .6), X(8), 292), g(carrot(2, .62), X(18), 350 - 57), B(X(20.2), 330, 'dies', 25, RED, 'start'),
  row(530, 'mango', 'perennial', TEAL), g(sapling(.8), X(2), 530), g(sapling(1.1), X(8), 530), g(sapling(1.3), X(18), 530), g(tree(.55), X(28), 530), ar(X(33), 500, 794, 500), B(X(34), 480, 'goes on', 24), B(400, 582, 'not to scale', 23))
# ======== card 7
def bstem(x, y, h, fruit=False):
    b = path(f'M{x-20},{y} L{x-14},{y-h} L{x+14},{y-h} L{x+20},{y}Z', '#b9cf7a')
    for r, L in ((-62, 130), (-25, 140), (25, 140), (62, 130)): b += g(leaf(0, -L * h / 330, L * h / 330, 26 * h / 260, 90), x, y - h, 1, r)
    return b + (banana(x + 54, y - h + 42, .95) if fruit else '')
P('expl.6', soil(400), bstem(250, 400, 210, True), bstem(430, 400, 150), bstem(570, 400, 80), tubey('M220,452 Q400,490 600,448', 54, '#e6cf9c'), *[path(f'M{x},480 q-10,40 -26,70', 'none', 5, '#f3ead0') for x in (270, 340, 430, 520, 580)], lines(104, 240, ['old stem:', 'fruits once,', 'then dies'], 26), lines(560, 130, ['younger stems', 'come up'], 26), B(410, 462, 'the real stem is under the ground', 26), B(690, 590, 'banana clump', 27))
# ======== card 8
def bar(y, name, n, share, whole, first, lab):
    x0, w = 60, 680; fx = x0 + w * share
    return B(x0, y - 70, name, 31, TEAL, 'start') + rect(x0, y, w, 54, '#cfe8b8', 4) + f'<rect x="{x0+2}" y="{y+2}" width="{w*share-2:.0f}" height="50" fill="#8fc26a"/>' + ''.join(thin(x0 + w * k / n, y + 4, x0 + w * k / n, y + 50, '#fff', 3) for k in range(1, n)) + flower(round(fx), y - 24, 15, YEL) + B(x0, y + 86, '0', 26) + B(x0 + w, y + 86, whole, 26, INK, 'end') + B(round(fx) + (0 if n == 3 else 30), y + 86, first, 26) + B(x0 + w, y - 20, lab, 27, RED, 'end')
P('expl.7', bar(160, 'mustard', 3, 1 / 3, '120 days', 'day 40', 'one third has passed'), bar(400, 'coconut palm', 10, .1, '80 years', 'year 8', 'one tenth has passed'), thin(70, 556, 110, 556, '#8fc26a', 20), B(126, 565, 'before the first flower', 25, INK, 'start'), flower(470, 556, 13, YEL), B(504, 565, 'first flower opens', 25, INK, 'start'))
# ======== card 9
def kur(x, y, blue=False): return ''.join(circ(x + a, y + c, r, DARK if blue else GREEN) for a, c, r in ((-22, -20, 22), (22, -20, 22), (0, -40, 26))) + (''.join(dot(x + a, y + c, 8, '#6f7fe0') for a, c in ((-30, -26), (-10, -18), (14, -20), (32, -28), (-14, -46), (8, -52), (0, -34), (22, -44), (-26, -8))) if blue else '')
b = ''
for k in range(12):
    x, y = 30 + (k % 6) * 124, 130 + (k // 6) * 200
    b += rect(x, y, 118, 160, '#fff', 8) + B(x + 59, y + 32, str(k + 1), 27) + kur(x + 59, y + 140, k == 11)
P('expl.8', b, B(400, 90, 'the 12 years of a neelakurinji', 31, TEAL), B(400, 548, 'years 1 to 11: only leaves.   Year 12: flowers, seeds, dies', 26))
# ======== card 10
def heap(x, y): return path(f'M{x-70},{y} Q{x-40},{y-64} {x},{y-70} Q{x+40},{y-64} {x+70},{y}Z', '#f2c766')
P('expl.9', thin(400, 30, 400, 540, INK, 3), B(200, 62, 'annual (mustard)', 30, TEAL), B(600, 62, 'young perennial (mango)', 30, TEAL), *[heap(x, 200) + B(x, 184, 'food', 27) for x in (200, 600)],
  ar(160, 216, 110, 320, ORANGE, 24), ar(240, 216, 290, 320, ORANGE, 7), *[dot(70 + (k % 6) * 16, 400 - (k // 6) * 15, 8, '#4b3320') for k in range(24)], lines(110, 440, ['seeds:', 'nearly all of it'], 27), line([(290, 340), (290, 410)], 6, f'stroke="{WOOD}"'), line([(290, 360), (262, 396)], 4, f'stroke="{WOOD}"'), line([(290, 360), (318, 396)], 4, f'stroke="{WOOD}"'), lines(296, 440, ['roots and', 'stem: a little'], 27),
  ar(600, 216, 600, 300, ORANGE, 24), g(sapling(1.05), 600, 392), thin(540, 392, 660, 392, INK, 3), *[line([(600, 392), (600 + a, 430)], 6, f'stroke="{WOOD}"') for a in (-50, 0, 50)], lines(600, 474, ['roots, wood and leaves:', 'nearly all. Seeds: none yet'], 27), B(400, 580, 'a thick arrow means more food', 25))
out['term.19'] = out['expl.9']
P('expl.9.0', soil(480), thin(400, 60, 400, 480, INK, 3), g(mustard(1.9), 200, 480), g(mustard(1.9, True), 600, 480), ar(290, 330, 234, 250, ORANGE, 8), ar(110, 330, 166, 250, ORANGE, 8), B(200, 70, 'still green', 30, TEAL), B(600, 70, 'seeds are ripe', 30, TEAL), lines(200, 524, ['food moves from', 'the leaves to the seeds'], 26), lines(600, 524, ['leaves empty and dry,', 'pods full of seeds'], 26))
# ======== card 11
b = ''
for r, (nm, y) in enumerate((('annual', 110), ('young tree', 350))):
    b += B(40, y - 16, nm, 30, TEAL, 'start')
    for k in range(6):
        x = 40 + k * 122; fl = k == 3; b += rect(x, y, 114, 150, '#bfe0f5' if fl else '#fff', 8)
        if fl: b += ''.join(path(f'M{x+6},{y+50+28*j} q13,-14 26,0 t26,0 t26,0 t24,0', 'none', 4, BLUE) for j in range(3))
        elif r == 0: b += g(mustard(.5), x + 57, y + 140) + ''.join(dot(x + 82 + 9 * j, y + 138 - 9 * (j % 2), 4.5, '#4b3320') for j in range(3))
        else: b += g(sapling((.55, .95, 1.35, 0, .55, .95)[k]), x + 57, y + 142)
        b += B(x + 57, y + 182, ('seeds' if r == 0 else 'no seeds') if not fl else 'flood', 24, RED if fl else INK)
P('expl.10', b, *[B(97 + k * 122, 58, f'year {k+1}', 25) for k in range(6)], B(400, 578, 'after the flood the tree begins again as a seedling', 26))
# ======== card 12
P('expl.11', rect(20, 90, 370, 400, '#dff0fa', 10), f'<rect x="22" y="390" width="366" height="98" fill="#ead29a"/>', f'<rect x="22" y="440" width="366" height="48" fill="#7cc4ee"/>', *[g(mustard(.5 + .08 * (k % 2)), 60 + k * 56, 418) for k in range(6)], rect(410, 90, 370, 400, '#cfe3c4', 10), f'<rect x="412" y="430" width="366" height="58" fill="{SOIL}"/>', *[g(tree(s), x, 438) for x, s in ((500, .9), (692, .95), (596, 1.5))], lines(205, 42, ['riverbank:', 'often cleared'], 29, TEAL), lines(595, 42, ['old grove: left', 'alone for centuries'], 29, TEAL), B(205, 540, 'mostly annuals', 29), B(595, 540, 'mostly perennials', 29))
b = ''
for k, (t, s) in enumerate((('first year', ('annual', 'weeds')), ('next few years', ('tall', 'grasses')), ('later', ('shrubs',)), ('after many years', ('trees',)))):
    x = 14 + k * 195; c = x + 93; b += rect(x, 150, 187, 270, '#e6f3fa', 8) + f'<rect x="{x+2}" y="380" width="183" height="38" fill="{SOIL}"/>' + B(c, 120, t, 24, TEAL) + lines(c, 460, s, 28)
    b += ''.join(g(mustard(.38), x + 30 + 42 * j, 384) for j in range(4)) if k == 0 else ''.join(g(paddy(1, 1.15), x + 40 + 54 * j, 384) for j in range(3)) if k == 1 else ''.join(circ(c + a, y, r, DARK) for a, y, r in ((-48, 356, 30), (-20, 340, 34), (36, 352, 34), (62, 366, 22))) if k == 2 else g(tree(.95), c, 384)
P('expl.11.0', b, B(400, 60, 'the same ground, cleared once', 31, TEAL), B(400, 560, 'not to scale', 23))
# ======== card 13
b = ''
for r, n in enumerate((7, 4, 5, 3, 6)):
    y = 130 + r * 72; hs = sorted(range(10), key=lambda k: (k * 7 + r * 3) % 10)[:n]
    b += B(36, y + 9, f'child {r+1}', 26, INK, 'start') + ''.join(circ(170 + k * 46, y, 19, YEL if k in hs else '#d9dce3') for k in range(10)) + B(666, y + 9, f'{n} heads', 27)
P('expl.12', b, circ(70, 60, 18, YEL), B(100, 69, 'heads', 26, INK, 'start'), circ(230, 60, 18, '#d9dce3'), B(260, 69, 'tails', 26, INK, 'start'), rect(110, 484, 580, 90, '#fff', 12), B(400, 520, '7 + 4 + 5 + 3 + 6 = 25', 28), B(400, 556, '25 ÷ 5 children = 5 heads on average', 28, TEAL))
# ======== card 14
L = lambda yr: 60 + yr * .136
b = ''
for k, (n, yr, c, t) in enumerate((('Great Banyan, Howrah', 250, GREEN, 'about 250 years'), ('peepal, Anuradhapura', 2200, DARK, 'more than 2,200 years'), ('giant sequoia', 3000, '#c0794a', 'more than 3,000 years'), ('bristlecone pine', 4800, WOOD, 'about 4,800 years'))):
    y = 176 + k * 88; b += B(74, y - 10, f'{n}: {t}', 26, INK, 'start') + rect(60, y, yr * .136, 34, c, 3)
P('expl.13', b, B(60, 62, 'mustard: 4 months, too short to draw here', 26, TEAL, 'start'), thin(60, 82, 60, 530, INK, 4), thin(60, 530, 746, 530, INK, 4), *[thin(L(v), 522, L(v), 540, INK, 4) + B(L(v), 568, f'{v:,}', 25) for v in range(0, 5001, 1000)], B(400, 595, 'years', 24))
# ======== card 15
rings = ''.join(f'<circle cx="200" cy="300" r="{r}" fill="#e9c48e" stroke="#8a5a30" stroke-width="5"/>' for r in range(140, 10, -18))
P('expl.14', thin(400, 30, 400, 570, INK, 3), circ(200, 300, 160, '#7a5230'), rings, B(200, 62, 'end of a cut log', 29, TEAL), B(200, 100, '8 rings = 8 years', 28), ar(150, 510, 216, 426, INK, 5), lines(196, 540, ['one pale and one', 'dark band = 1 year'], 25),
  B(600, 62, 'a thin drill into a living tree', 27, TEAL), rect(450, 100, 130, 270, '#7a5230', 6), *[thin(470 + 26 * k, 110, 466 + 26 * k, 360, '#55371d', 3) for k in range(5)], rect(520, 226, 190, 14, '#b9c0cc', 4), rect(700, 190, 18, 86, '#8a93a8', 5), B(652, 176, 'hollow drill', 26), rect(440, 430, 320, 32, '#e9c48e', 12), *[thin(470 + 36 * k, 432, 470 + 36 * k, 460, '#8a5a30', 5) for k in range(8)], lines(600, 500, ['the core: every dark', 'stripe is one ring'], 27), B(620, 408, 'pulled out', 25))
# ======== card 16
b = path('M250,0 L270,600 L470,600 L450,0Z', '#b99a70')
for k in range(21): y = 30 + k * 27; b += path(f'M{251+k*.9:.0f},{y} Q350,{y+20} {451+k*.9:.0f},{y}', 'none', 5, '#6f5233')
P('expl.15', b, path('M480,138 L510,138 L510,489 L480,489', 'none', 5, RED), lines(640, 280, ['13 scars =', 'about 1 year'], 32, RED), lines(118, 250, ['one scar,', 'where a leaf', 'fell off'], 27), ar(190, 290, 250, 306, INK, 5), B(640, 80, 'coconut trunk', 30, TEAL), lines(650, 410, ['390 scars ÷ 13', '= 30 years'], 29))
# ======== card 17
def chrys(x, y, s=1, bud=True, cover=False):
    b = line([(0, 0), (0, -270)], 9, f'stroke="{DARK}"') + ''.join(leaf(d * 48, -60 - 42 * k - 8 * (d > 0), 48, 17, -20 * d) for k in range(4) for d in (-1, 1)) + (circ(0, -284, 20, '#c25fa0') if bud else '')
    return g((rect(-118, -232, 236, 226, '#3a4266', 14) if cover else '') + b, x, y, s)
def setting(x, y): return chrys(x, y, 1.15, True, True) + lamp(x, y - 404)
P('expl.16', soil(560), setting(400, 560), lines(150, 380, ['leaves:', 'long night', '(dark cover)'], 28), lines(620, 200, ['bud: short night', '(lamp on)'], 28), dashed([(446, 420), (412, 400), (412, 262)], YEL, 7), ar(412, 290, 412, 252, YEL, 7), B(630, 400, 'florigen', 30, TEAL), ar(570, 392, 424, 340, TEAL, 4), lines(150, 110, ['the bud still', 'becomes a flower'], 28, TEAL))
# ======== card 18
def bowl(x, y, f): return path(f'M{x-58},{y-20} Q{x-50},{y+40} {x},{y+42} Q{x+50},{y+40} {x+58},{y-20}Z', '#c9ced6') + el(x, y - 20, 58, 20, f)
P('expl.17', thin(400, 40, 400, 560, INK, 3), B(200, 66, 'from annuals', 31, TEAL), B(600, 66, 'from perennials', 31, TEAL), bowl(110, 190, '#fff'), B(110, 264, 'rice', 27), circ(290, 180, 56, '#e9c48e'), *[dot(290 + a, 180 + c, 6, '#a9744a') for a, c in ((-20, -18), (16, -24), (24, 14), (-14, 20), (2, 0))], B(290, 264, 'roti (wheat)', 27), bowl(110, 400, '#f2c33c'), B(110, 474, 'moong dal', 27), *[dot(250 + (k * 23) % 84, 376 + (k * 17) % 50, 6, '#4b3320') for k in range(24)], B(290, 474, 'mustard seeds', 27),
  cocofruit(500, 176, 48), B(500, 264, 'coconut', 27), banana(690, 176, 1.2), B(690, 264, 'banana', 27), *[circ(460 + (k % 5) * 19, 372 + (k // 5) * 20, 9, '#3a342e') for k in range(15)], B(500, 474, 'pepper', 27), tamarind(690, 394, 1), B(690, 474, 'tamarind', 27))
# ======== card 21
b = f'<circle cx="400" cy="300" r="190" fill="none" stroke="{STRAW}" stroke-width="30"/>'
p0, p1 = pol(400, 300, 190, 300), pol(400, 300, 190, 480)
b += f'<path d="M{p0[0]:.0f},{p0[1]:.0f} A190,190 0 0 1 {p1[0]:.0f},{p1[1]:.0f}" fill="none" stroke="{GREEN}" stroke-width="30"/>'
for k, m in enumerate(('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')): x, y = pol(400, 300, 244, k * 30 + 15); b += B(round(x), round(y) + 9, m, 26); x, y = pol(400, 300, 190, k * 30); b += dot(round(x), round(y), 5)
ex, ey = pol(400, 300, 190, 300)
P('expl.20', b, ''.join(thin(*[round(v) for v in pol(400, 300, 62, a)], *[round(v) for v in pol(400, 300, 82, a)], '#f2a516', 6) for a in range(0, 360, 36)), circ(400, 300, 52, '#ffd84a'), B(400, 309, 'Sun', 28), circ(round(ex), round(ey), 24, '#6fb0e6'), lines(128, 70, ['Earth, when wheat', 'is sown'], 24, INK), ar(110, 112, ex - 26, ey - 14, INK, 4), lines(690, 90, ['green: wheat', 'grows'], 26, '#2e7d32'), lines(700, 510, ['brown: wheat', 'waits as seed'], 26, '#8a6414'), B(130, 560, 'not to scale', 23))

# ======== flashcards and story
P('term.12', B(400, 64, 'one paddy season', 31, TEAL), thin(60, 450, 740, 450, INK, 4), *[g(paddy(k, 1.7), 130 + k * 180, 450) + lines(130 + k * 180, 494, s, 26) for k, s in enumerate((('June', 'seedling'), ('August', 'green plant'), ('October', 'grain'), ('November', 'dry straw')))])
def back(x, y, s, dress, hair, bun=False): return g(path('M-26,-70 Q0,-84 26,-70 L38,0 L-38,0Z', dress) + circ(0, -100, 24, hair) + (circ(0, -84, 13, hair) if bun else tubey('M0,-84 L4,-40', 8, hair)), x, y, s)
hill = path('M-10,330 Q160,120 400,150 Q640,90 810,260 L810,620 L-10,620Z', '#7f8fe0')
P('story.0', '<rect width="800" height="600" fill="#dff0fa"/>', hill, *[dot(x, y, 5 + k % 3, ('#b9c4f7', '#5e6fce', '#5fa05a')[k % 3]) for k, (x, y) in enumerate(scatter(420, 0, 245, 800, 510))], path('M-10,520 Q400,470 810,530 L810,620 L-10,620Z', '#7fb85f'), rect(620, 430, 120, 90, '#efd29a', 2), poly([(606, 432), (754, 432), (680, 376)], '#c0553a'), rect(664, 468, 32, 52, '#7a5230', 2), back(250, 560, 1.05, '#3f9a58', '#2b2230'), back(340, 562, 1.25, '#a04a2e', '#b9b9bd', True))
P('story.4', '<rect width="800" height="600" fill="#e9dcc0"/>', rect(120, 40, 560, 510, PAPER, 4), rect(146, 66, 508, 300, '#cfe7f6', 2), path('M148,300 Q260,150 400,190 Q540,130 652,250 L652,364 L148,364Z', '#7f8fe0'), *[dot(160 + (k * 83) % 480, 270 + (k * 47) % 88, 4 + k % 3, ('#b9c4f7', '#5e6fce', '#5fa05a')[k % 3]) for k in range(90)], B(400, 420, 'KURINJI SEASON 2018', 38, '#3a4aa8'), B(400, 470, 'THE FLOWER THAT BLOOMS', 29), B(400, 510, 'ONCE IN TWELVE YEARS', 29), dot(400, 54, 7, RED))
P('ws.ws-stretch.15', thin(60, 300, 750, 300, INK, 6), *[thin(70 + k * 66, 280, 70 + k * 66, 320, INK, 5) + B(70 + k * 66, 360, str(k * 10), 28) for k in range(11)], B(400, 420, 'years', 30), B(400, 200, 'all three plants start at 0', 29, TEAL))

# ======== things needed
P('flow.a1', tray(), pencil(150, 200), ruler(270, 190, 220), squared(570, 110), rect(330, 340, 130, 180, '#4a5066', 12), rect(346, 356, 98, 40, '#cfe6c8', 4), *[rect(348 + 34 * (k % 3), 410 + 34 * (k // 3), 26, 26, '#dfe3ea', 4) for k in range(9)])
P('flow.c1', tray(), die(140, 170, 5, 76), die(250, 170, 3, 76), rajma(420, 170, 1.8), rajma(540, 170, 1.8, '#f2ead8'), book(680, 180), *[rect(110 + 90 * (k % 3), 340 + 110 * (k // 3), 86, 74, PAPER) for k in range(6)], pencil(540, 420))
P('flow.c2', tray(), squared(90, 180, 250, 180), ruler(440, 220, 260), *[g(rect(-9, -70, 18, 100, c, 2) + poly([(-9, 30), (9, 30), (0, 54)], '#f3d9b0') + poly([(-4, 43), (4, 43), (0, 54)], c), x, 440, 1.1, 18) for x, c in ((420, BLUE), (560, '#4fa04a'))])
def vine(x, y, h, n, thr=None, rot=0, rolled=True):
    b = line([(0, 0), (0, -h)], 8, f'stroke="{DARK}"')
    for k in range(n): yy = -h * (k + 1) / (n + .5); d = (-1) ** k; b += thin(0, yy, d * 24, yy - 14, DARK, 5) + leaf(d * 56, yy - 26, 34, 17, -22 * d) + dot(0, yy, 6, '#b06a1c') + (circ(d * 16, yy - 9, 9, RED) + thin(d * 16, yy, d * 20, yy + 26, RED, 4) if k == thr else '')
    return g(b + (el(0, -h - 14, 7, 18, '#a8d07a') if rolled else ''), x, y, 1, rot)
P('flow.e2', tray(), pot(160, 270, 120, 90), vine(160, 164, 86, 3, None, 0, False), *[path(f'M{300+k*60},120 q30,40 0,70 q-30,40 6,70', 'none', 6, RED) for k in range(3)], book(600, 190), pencil(330, 430), rect(480, 380, 150, 84, '#fff', 4), thin(480, 422, 630, 422, INK, 3))
P('flow.p1', tray(), *[dot(90 + (k % 6) * 20, 110 + (k // 6) * 22, 8, '#c08a2e') for k in range(24)], pot(330, 210, 130, 90), pot(500, 210, 130, 90), path('M590,210 Q670,90 740,210Z', '#6f4a2c'), rect(70, 330, 70, 56, '#fff', 4), B(105, 369, 'A', 32), rect(156, 330, 70, 56, '#fff', 4), B(191, 369, 'B', 32), ruler(260, 340, 190), rect(510, 320, 90, 100, '#7cb8e0', 8), path('M600,340 q40,24 0,56', 'none', 8), book(690, 400), pencil(330, 480, 70))

# ======== steps: games
P('setup.g1.2', rect(70, 130, 250, 170, '#e9d3a0', 10), B(195, 200, 'the back of', 27), B(195, 238, 'the card', 27), rect(400, 90, 330, 420, PAPER, 6), B(565, 134, 'score', 30, TEAL), thin(400, 152, 730, 152), thin(565, 152, 565, 510), lines(482, 190, ['right', 'stage'], 26), lines(648, 190, ['good', 'reason'], 26), thin(400, 240, 730, 240), B(482, 300, '1 point', 27), B(648, 300, '1 more', 27), thin(400, 330, 730, 330), thin(400, 420, 730, 420), ar(195, 400, 195, 316), B(195, 440, 'turn the card', 28))
P('setup.g2.2', *[rect(30 + k * 125, 220, 112, 150, PAPER, 8) + lines(86 + k * 125, 290, ('how', 'long?'), 25, '#8a8a8a') for k in range(6)], ar(60, 430, 740, 430, RED, 9), B(40, 480, 'shortest life', 28, INK, 'start'), B(760, 480, 'longest life', 28, INK, 'end'), B(400, 130, 'all 18 cards, in order', 31, TEAL), B(400, 550, '(only 6 are drawn here)', 24))
ROWS = (('Moong', '90 days', '36 days'), ('Mustard', '120 days', '40 days'), ('Paddy', '150 days', '90 days'), ('Coconut palm', '80 years', '8 years'), ('Mango tree', '100 years', '5 years'), ('Neelakurinji', '12 years', '12 years'))
P('setup.a1.0', B(400, 42, 'Which plant spends the biggest part of', 29, TEAL), B(400, 78, 'their life before the first flower?', 29, TEAL), *[rect(40 + sum((280, 210)[:c]), 100 + 62 * r, (280, 210, 230)[c], 62, '#dcebc9' if r == 0 else PAPER, 0) + B(40 + sum((280, 210)[:c]) + (280, 210, 230)[c] / 2, 140 + 62 * r, v, 25 if r else 24) for r, row in enumerate((('plant', 'whole life', 'age at first flower'),) + ROWS) for c, v in enumerate(row)], B(400, 577, 'my guess: ____________', 27))
P('setup.g2.0', rect(-10, -10, 820, 620, '#e6c48a', 0), *[rect(150 - k * 5, 170 - k * 5, 230, 280, PAPER, 10) for k in range(7, -1, -1)], B(265, 290, 'A mango', 32), B(265, 330, 'tree', 32), rect(480, 170, 230, 280, '#dcebc9', 10), B(595, 290, 'About', 32), B(595, 330, '80 years', 32), B(255, 505, 'the pile, plant names up', 27), B(600, 505, 'first card, turned over', 27))
# ---- e1
P('setup.e1.0', die(90, 84, 4, 70), B(146, 95, 'one roll = one year', 31, INK, 'start'), rect(30, 150, 740, 250, '#dff0d2', 12), B(50, 190, 'good year', 30, '#2e7d32', 'start'), g(mustard(.6), 90, 380), lines(150, 270, ['annual:', '5 seeds'], 29, INK, 'start'), thin(320, 210, 320, 385, INK, 3), g(sapling(.6), 380, 350), g(sapling(1), 460, 350), g(tree(.55), 580, 350), ar(400, 336, 430, 336), ar(484, 336, 520, 336), lines(420, 384, ['0      0'], 27), B(584, 384, '12 seeds', 27), B(520, 200, 'perennial:', 29), lines(700, 250, ['12 every', 'good year', 'after that'], 24),
  rect(30, 420, 740, 150, '#cfe7f6', 12), B(50, 460, 'cleared year', 30, '#2a62a8', 'start'), lines(236, 510, ['no seeds for anyone,', 'the annual is back next year'], 25), g(sapling(.6), 476, 556), lines(634, 500, ['the perennial starts', 'again as a seedling'], 25))
P('setup.e1.1', three(95, 170, 170, 130, 0), B(400, 100, 'the rajma is the perennial', 31, TEAL), B(400, 420, 'good year: move one box forward', 28), B(400, 466, 'in the last box: stay there and write 12 seeds', 28), B(400, 512, 'cleared year: back to New seedling', 28))
def rolls(ttl, rule, rs, bad, note):
    b = B(400, 80, ttl, 36, TEAL) + B(400, 126, rule, 28)
    for k in range(12):
        x = 30 + k * 62; b += B(x + 31, 222, str(k + 1), 25) + rect(x, 234, 58, 70, PAPER, 4)
        if k < len(rs): b += B(x + 29, 281, str(rs[k]), 32) + (f'<circle cx="{x+29}" cy="270" r="27" fill="none" stroke="{RED}" stroke-width="6"/>' if rs[k] in bad else '')
    return b + B(400, 190, 'year', 25) + die(150, 430, rs[-1], 92) + lines(470, 410, note, 28)
P('setup.e1.2', rolls('old grove', 'only a 1 means the ground is cleared', [4, 1, 6, 3, 5], (1,), ['roll, write the number,', 'circle every 1', '(your numbers will be different)']))
P('setup.e1.3', rolls('riverbank', 'a 1, a 2 or a 3 means the ground is cleared', [4, 1, 6, 3, 2], (1, 2, 3), ['roll, write the number,', 'circle every 1, 2 and 3', '(your numbers will be different)']))
P('setup.e1.4', sheet(60, 60, 680, 480), thin(140, 110, 140, 420, INK, 5), thin(140, 420, 710, 420, INK, 5), B(150, 96, 'average seeds', 26, INK, 'start'), *[f'<rect x="{x}" y="190" width="86" height="228" fill="none" stroke="#9a9a9a" stroke-width="4" stroke-dasharray="10 8"/>' + B(x + 43, 312, '?', 40, '#9a9a9a') + B(x + 43, 452, n, 24) for x, n in ((170, 'annual'), (290, 'perennial'), (450, 'annual'), (570, 'perennial'))], B(273, 500, 'old grove', 28, TEAL), B(553, 500, 'riverbank', 28, TEAL))
# ---- e2
P('setup.e2.0', pot(400, 560, 200, 120), vine(340, 424, 250, 4, 3, -22), vine(400, 424, 290, 5, 4), vine(460, 424, 250, 4, 3, 22), lines(640, 420, ['red = thread', 'on the stalk of the', 'youngest open leaf'], 26), lines(130, 480, ['do this on', 'three stems'], 28, TEAL), lines(150, 60, ['leaf still rolled up'], 25), ar(262, 62, 386, 110, INK, 4))
def close(): return line([(400, 600), (400, 120)], 14, f'stroke="{DARK}"') + el(400, 100, 11, 34, '#a8d07a')
def jl(y, d, thr=False): return thin(400, y, 400 + d * 50, y - 26, DARK, 9) + leaf(400 + d * 120, y - 50, 74, 34, -20 * d) + dot(400, y, 10, '#b06a1c') + (circ(400 + d * 32, y - 17, 13, RED) + thin(400 + d * 32, y - 4, 400 + d * 40, y + 40, RED, 6) if thr else '')
P('setup.e2.1', close(), jl(520, -1), jl(420, 1, True), jl(310, -1), jl(210, 1), lines(640, 470, ['thread: this leaf', 'was here on day 1'], 26), lines(130, 110, ['count these', 'open leaves'], 29, TEAL), ar(190, 160, 240, 226, TEAL, 5), ar(226, 112, 440, 156, TEAL, 5), lines(630, 70, ['still rolled up:', 'not yet'], 26), ar(530, 76, 420, 92, INK, 4))
P('setup.e2.2', sheet(60, 90, 680, 400), *[thin(60, y, 740, y) for y in (190, 290, 390)], *[thin(x, 90, x, 490) for x in (230, 400, 570)], f'<rect x="402" y="92" width="166" height="396" fill="#ffe9a8" opacity=".6"/>', *[B(x, 150, t, 30) for x, t in ((145, ''), (315, 'day 8'), (485, 'day 15'), (655, 'day 22'))], *[B(145, 250 + 100 * k, f'stem {k+1}', 30) for k in range(3)], pencil(500, 250, 30), B(400, 550, 'write down all the new leaves since day 1', 28, TEAL))
b = ''.join(dot(400, 500 - 46 * k, 11, '#f2a516') + f'<circle cx="400" cy="{500-46*k}" r="11" fill="none" stroke="{INK}" stroke-width="3"/>' + (thin(408, 494 - 46 * k, 436, 482 - 46 * k, DARK, 6) + leaf(480, 462 - 46 * k, 42, 17, -20) if k in (3, 7) else thin(392, 494 - 46 * k, 364, 482 - 46 * k, DARK, 6) + leaf(320, 462 - 46 * k, 42, 17, 20) if k in (4, 6, 8) else '') for k in range(9))
P('setup.e2.3', soil(540), line([(400, 600), (400, 90)], 12, f'stroke="{DARK}"'), el(400, 74, 10, 28, '#a8d07a'), b, circ(372, 120, 11, RED), B(134, 92, 'thread: stop here', 26, RED), ar(600, 510, 600, 130, TEAL, 8), lines(700, 300, ['count', 'every', 'joint'], 30, TEAL), lines(170, 440, ['bare joints', 'count too'], 27), ar(250, 440, 384, 454, INK, 4), B(160, 582, 'start at the soil', 26))
# ---- a2, a3
star = lambda x, y, r: poly([(round(x + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5)), round(y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5))) for k in range(10)], YEL)
P('setup.a2.2', rect(110, 170, 250, 160, PAPER, 8), thin(150, 220, 320, 220, '#9a9a9a', 8), star(235, 280, 36), rect(440, 170, 250, 160, PAPER, 8), thin(480, 220, 650, 220, '#9a9a9a', 8), lines(235, 390, ['dug up or cut', 'long before the', "plant's life is over"], 27), lines(565, 390, ['no star'], 27), B(400, 100, 'star or no star?', 32, TEAL))
P('setup.a3.0', soil(560), setting(400, 560), lines(140, 370, ['leaves under', 'a dark cover:', 'long night'], 28), lines(630, 190, ['lamp on the bud:', 'short night'], 28))
def tab(hl):
    b = ''
    for r, row_ in enumerate((('test', 'leaves get', 'buds get', 'flowers?'), ('1', 'long nights', 'long nights', 'yes'), ('2', 'short nights', 'short nights', 'no'), ('3', 'short nights', 'long nights', 'no'), ('4', 'long nights', 'short nights', 'yes'), ('5', 'no leaves', 'long nights', 'no'))):
        y = 70 + r * 76; b += rect(90, y, 660, 76, '#ffe9a8' if r in hl else '#dfeaf2' if r == 0 else PAPER, 0) + ''.join(B(x, y + 48, t, 27) for x, t in zip((140, 300, 510, 680), row_))
    return b
P('setup.a3.1', tab((3, 4)), ar(20, 336, 84, 336, RED, 9), ar(20, 412, 84, 412, RED, 9), B(420, 572, 'what is different between these two?', 29, TEAL))
# ---- c2
def strip(y=300): return ''.join(rect(50 + k * 14, y, 14, 60, {3: '#5fae4a', 9: BLUE}.get(k, PAPER), 0, 'style="stroke-width:2"') for k in range(50)) + ''.join(thin(50 + k * 140, y + 60, 50 + k * 140, y + 76, INK, 4) + B(50 + k * 140, y + 106, str(2000 + 20 * k), 25) for k in range(6))
xy = lambda yr: 50 + (yr - 2000) * 7
P('setup.c2.1', strip(), path(f'M{xy(2019)},292 Q{xy(2025)},210 {xy(2030)},284', 'none', 6, BLUE), B(xy(2025), 238, '+ 12', 28, BLUE), B(xy(2031), 284, '?', 32, BLUE), path(f'M{xy(2007)},292 Q{xy(2031)},60 {xy(2054)},280', 'none', 6, '#3c8a38'), B(xy(2031), 150, '+ 48', 32, '#3c8a38'), B(xy(2055), 284, '?', 32, '#3c8a38'), rect(60, 470, 30, 30, BLUE, 3), B(104, 495, 'neelakurinji: 2018, then every 12 years', 27, INK, 'start'), rect(60, 520, 30, 30, '#5fae4a', 3), B(104, 545, 'muli bamboo: 2007, then every 48 years', 27, INK, 'start'))
P('setup.c2.2', sheet(80, 90, 640, 400), B(400, 180, 'year of the flowering', 34), B(400, 240, '−  year you were born', 34), thin(190, 270, 610, 270, INK, 5), B(400, 330, '=  how old you turn', 34, TEAL), B(400, 430, 'example:  2030 − 2016 = 14', 32), pencil(660, 470))
# ---- p1
def cutpot(x, y, seeds=True): return poly([(x - 110, y - 160), (x + 110, y - 160), (x + 80, y), (x - 80, y)], '#8a5f3a') + path(f'M{x-116},{y-180} L{x-80},{y} L{x+80},{y} L{x+116},{y-180}', 'none', 14, '#cf6a45') + (''.join(el(x - 78 + 52 * k, y - 138, 9, 7, '#e0a83a') for k in range(4)) if seeds else '')
P('setup.p1.0', rect(30, 470, 740, 30, WOOD, 4), cutpot(230, 470), cutpot(570, 470, False), rect(206, 380, 48, 46, '#fff', 4), B(230, 416, 'A', 34), rect(546, 380, 48, 46, '#fff', 4), B(570, 416, 'B', 34), B(230, 90, 'day 1: sow 12 seeds', 29, TEAL), B(570, 90, 'waits until day 22', 29, TEAL), lines(230, 180, ['1 cm deep,', '4 cm apart'], 27), ar(230, 222, 210, 316, INK, 4), B(570, 270, 'soil, no seeds', 27), B(400, 550, 'pots drawn cut open (4 of the 12 seeds)', 25))
def sprout(x, y, s=1): return g(line([(0, 0), (0, -46)], 5, f'stroke="{DARK}"') + el(-14, -52, 15, 8, GREEN, 20) + el(14, -52, 15, 8, GREEN, -20), x, y, s)
def scissors(x, y): return path(f'M{x},{y} L{x-96},{y-16} M{x},{y} L{x-96},{y+16}', 'none', 9, '#8a93a8') + circ(x + 46, y - 24, 22, '#e0607a') + circ(x + 46, y + 24, 22, '#e0607a') + thin(x, y, x + 28, y - 14, INK, 7) + thin(x, y, x + 28, y + 14, INK, 7)
P('setup.p1.1', pot(330, 540, 420, 190, 'A'), *[sprout(165 + k * 47, 336, 1.25 if k % 2 == 0 else .75) for k in range(8)], scissors(600, 322), lines(620, 220, ['snip the weaker ones', 'just above the soil'], 27), lines(330, 70, ['day 5: keep the 6 strongest'], 30, TEAL), B(330, 112, '(not all seedlings are drawn)', 24))
P('setup.p1.2', rect(30, 510, 740, 30, WOOD, 4), pot(220, 510, 210, 150, 'A'), pot(570, 510, 210, 150, 'B'), *[g(stemmed(130, 3, GREEN, '', 20), 150 + k * 46, 346) for k in range(4)], *[el(570 + a, c, 9, 7, '#e0a83a') for a, c in ((-40, 250), (0, 290), (40, 232))], ar(570, 150, 570, 216), B(220, 90, 'pot A is 21 days old', 29, TEAL), B(570, 90, 'day 22: sow pot B', 29, TEAL), B(400, 580, 'same window, same soil, same water', 27))
P('setup.p1.3', sheet(40, 80, 720, 440), *[thin(40, 80 + 88 * k, 760, 80 + 88 * k) for k in range(1, 5)], *[thin(x, 80, x, 520) for x in (250, 380, 505, 635)], *[lines(x, 116, t, 25, TEAL) for x, t in ((145, ('stage',)), (315, ('pot A', 'date')), (442, ('pot A', 'age')), (570, ('pot B', 'date')), (697, ('pot B', 'age')))], *[B(145, 222 + 88 * k, t, 26) for k, t in enumerate(('seedlings up', 'first bud', 'first flower', 'first pod'))], pencil(440, 400))
P('setup.p1.4', B(60, 130, 'pot A', 31, TEAL, 'start'), thin(60, 200, 750, 200, INK, 6), thin(60, 180, 60, 220, INK, 6), B(60, 256, 'day 1', 26, INK, 'start'), B(60, 350, 'pot B', 31, TEAL, 'start'), thin(230, 420, 750, 420, INK, 6), thin(230, 400, 230, 440, INK, 6), B(230, 476, 'day 22', 26), *[thin(750, y - 20, 750, y + 20, INK, 6) + B(750, y + 56, 'day 85', 26, INK, 'end') for y in (200, 420)], flower(370, 110, 20, '#fff', YEL), lines(590, 102, ['where does the first', 'flower go on each line?'], 26), B(400, 560, 'count the days between the two flowers', 28))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out))

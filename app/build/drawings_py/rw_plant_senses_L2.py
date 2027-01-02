"""The pictures of sci.plants.plant-senses.L2: cards, steps, flashcards, story.
python3 app/build/drawings_py/rw_plant_senses_L2.py <out dir>   writes <key>.svg; render with render_svg.js and add with add_drawing.py.
Everywhere: red dot = bindi on the cup, orange dots = growth chemical, brown dots = heavy grains."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big
O = sys.argv[1]
os.makedirs(O, exist_ok=True)
SKIN, HAIR, WHITE, RED, GRN, BLU, YEL, ORG, STEEL, SOIL, DGRN, CREAM = '#c98a5b', '#2b1d18', '#ffffff', '#d23c2a', '#4fa84a', '#3b82c4', '#f6c744', '#f28c28', '#d5dae3', '#a9794a', '#2f7a3a', '#fff6e0'
GREY, WOOD, PINK, WATER = '#b9bfcb', '#d9a566', '#f4a8c0', '#bfe3f5'
def save(key, *b, bg=None): open(f'{O}/{key}.svg', 'w').write(wrap((f'<rect width="800" height="600" fill="{bg}"/>' if bg else '') + ''.join(b)))
def t(x, y, s, z=26, c=INK, a='middle'): return big(x, y, s, z, c, a)
def tt(x, y, rows, z=26, c=INK, a='middle', gap=1.2): return ''.join(t(x, y + k * z * gap, s, z, c, a) for k, s in enumerate(rows))
def head(s): return t(400, 48, s, 33 if len(s) < 42 else 28)
def ar(x1, y1, x2, y2, c=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{c}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def lead(x1, y1, x2, y2): return line([(x1, y1), (x2, y2)], 3) + dot(x2, y2, 6)
def no(x, y, r=14, w=7): return line([(x - r, y - r), (x + r, y + r)], w, f'stroke="{RED}"') + line([(x - r, y + r), (x + r, y - r)], w, f'stroke="{RED}"')
def yes(x, y, c=GRN): return line([(x - 14, y), (x - 3, y + 12), (x + 17, y - 14)], 7, f'stroke="{c}"')
def tag(x, y, s, z=25, f=WHITE, w=None):
    w = w or len(s) * z * .56 + 26
    return rect(x - w / 2, y - z * .95, w, z * 1.5, f, 10) + t(x, y + z * .17, s, z)
def face(x, y, r=40, shut=False, girl=False, smile=True):
    b = (path(f'M{x - r - 7},{y + r * 1.1} Q{x - r * 1.35},{y - r * 1.3} {x},{y - r - 9} Q{x + r * 1.35},{y - r * 1.3} {x + r + 7},{y + r * 1.1} Z', HAIR) if girl else '') + circ(x, y, r, SKIN)
    b += path(f'M{x - r},{y - 4} Q{x - r},{y - r - 10} {x},{y - r - 8} Q{x + r},{y - r - 10} {x + r},{y - 4} Q{x + r * .5},{y - r * .6} {x},{y - r * .55} Q{x - r * .5},{y - r * .6} {x - r},{y - 4}Z', HAIR)
    for dx in (-.36, .36): b += path(f'M{x + dx * r - 7},{y + 4} q7,7 14,0', w=3) if shut else dot(x + dx * r, y + 4, 4.5)
    return b + path(f'M{x - r * .3},{y + r * .42} q{r * .3},{r * .25 if smile else 0} {r * .6},0', w=3.5)
def child(c=GRN, girl=False, shut=False, arms='down', s=1):   # the top of the head is near -150, the feet at 150
    b = line([(-18, 70), (-20, 142)], 26) + line([(18, 70), (20, 142)], 26) + line([(-18, 70), (-20, 138)], 18, 'stroke="#44608e"') + line([(18, 70), (20, 138)], 18, 'stroke="#44608e"')
    b += rect(-42, -56, 84, 134, c, 24)
    A = {'down': [[(-40, -34), (-62, 40)], [(40, -34), (62, 40)]], 'up': [[(-40, -34), (-62, 40)], [(40, -34), (84, -74)]], 'hold': [[(-40, -34), (-70, 10), (-14, 20)], [(40, -34), (70, 10), (14, 20)]], 'arm': [[(-40, -34), (-62, 30), (-20, 34)], [(40, -34), (58, 44)]]}[arms]
    for p in A: b += line(p, 24) + line(p, 16, f'stroke="{c}"') + circ(*p[-1], 11, SKIN)
    return g(b + face(0, -100, 42, shut, girl), 0, 0, s)
def clock(x, y, r=40, m=0):
    a = math.radians(m * 6 - 90); return circ(x, y, r, WHITE) + ''.join(dot(x + (r - 9) * math.cos(k * math.pi / 6), y + (r - 9) * math.sin(k * math.pi / 6), 2.5) for k in range(12)) + line([(x, y), (x, y - r * .45)], 5) + line([(x, y), (x + r * .72 * math.cos(a), y + r * .72 * math.sin(a))], 4, f'stroke="{RED}"')
def paper(w=110, h=140, n=4): return rect(-w / 2, -h / 2, w, h, WHITE, 5) + ''.join(line([(-w / 2 + 14, -h / 2 + 30 + k * 26), (w / 2 - 14, -h / 2 + 30 + k * 26)], 3, 'stroke="#aab3c4"') for k in range(n))
def pencil(s=1, rot=0, c=YEL): return g(rect(-60, -8, 104, 16, c, 3) + poly([(44, -8), (70, 0), (44, 8)], '#f1d3a5') + poly([(61, -3), (70, 0), (61, 3)], INK) + rect(-72, -8, 14, 16, '#f0a0a8', 3), 0, 0, s, rot)
def leafp(x, y, r=0, s=1, c=GRN): return g(path('M0,0 C18,-34 62,-36 84,-10 C62,14 22,18 0,0Z', c) + line([(6, -2), (66, -9)], 2.5), x, y, s, r)
TABLE = '<rect y="470" width="800" height="130" fill="#e3c08f"/>' + line([(0, 470), (800, 470)], 4)
def table(y): return f'<rect y="{y}" width="800" height="{600 - y}" fill="#e3c08f"/>' + line([(0, y), (800, y)], 4)
def ql(x, y, z=90): return t(x, y, '?', z, RED)
def window(x, y, w=150, h=230): return rect(x, y, w, h, '#bfe6fa', 4) + line([(x + w / 2, y), (x + w / 2, y + h)]) + line([(x, y + h / 2), (x + w, y + h / 2)])
def rays(x, y, n=3, d=1, L=70): return ''.join(ar(x, y + 40 * k, x + d * L, y + 14 + 40 * k, '#e0a100', 5) for k in range(n))
def stem(d, w=10, c='#8cc152'): return path(d, w=w + 7, col=INK) + path(d, w=w, col=c)
def tip(x, y, rot=0, s=.42, c=GRN): return g(leafp(0, 0, -50) + g(leafp(0, 0, -50), 0, 0).replace('scale(1)', 'scale(-1 1)', 1), x, y, s, rot)
def shoot(x, y, mode='I', h=130, s=1, c='#8cc152'):
    D = {'I': (f'M{x},{y} L{x},{y - h}', x, 0), 'L': (f'M{x},{y} Q{x},{y - h * .6} {x - h * .5},{y - h}', x - h * .5, -48), 'R': (f'M{x},{y} Q{x},{y - h * .6} {x + h * .5},{y - h}', x + h * .5, 48),
         'S': (f'M{x},{y} C{x},{y - h * .35} {x + h * .5},{y - h * .4} {x + h * .42},{y - h * .7} Q{x + h * .36},{y - h * .92} {x + h * .02},{y - h * 1.06}', x + h * .02, -62)}[mode]
    return stem(D[0], 8 * s, c) + tip(D[1], y - h * (1.06 if mode == 'S' else 1), D[2], .36 * s, GRN if c != '#efe9a8' else '#d9d774')
def cup(x, y, mode='I', n=5, bindi=None, h=130, w=150, c='#8cc152', soil=True):  # x = middle, y = bottom of the cup
    b = el(x, y - 74, w / 2, 15, SOIL if soil else '#eef3f7') + ''.join(shoot(x + (k - (n - 1) / 2) * (w - 44) / max(n - 1, 1), y - 72, mode, h + (k % 2) * 12, c=c) for k in range(n if mode else 0))
    b += path(f'M{x - w / 2},{y - 74} Q{x - w / 2 + 8},{y} {x - w / 2 + 34},{y} L{x + w / 2 - 34},{y} Q{x + w / 2 - 8},{y} {x + w / 2},{y - 74} Q{x},{y - 46} {x - w / 2},{y - 74} Z', STEEL)
    return b + (circ(x + (-w / 2 + 20 if bindi == 'L' else w / 2 - 20), y - 42, 10, RED) if bindi else '')
def seedl(s=1, root=0, rot=0, c='#7fa63a'):  # a sprout whose root points down when rot = 0
    b = line([(0, 20), (0, 20 + root)], 15) + line([(0, 20), (0, 18 + root)], 8, f'stroke="{WHITE}"') if root else ''
    return g(b + el(0, 0, 24, 32, c), 0, 0, s, rot)
def tleaf(n=8, folded=0, L=300, c=GRN):  # one long part of a touch-me-not leaf, from (0,0) to (L,0); the far end folds first
    b = line([(-30, 0), (L, 0)], 7, f'stroke="{DGRN}"')
    for k in range(n):
        x = 14 + k * (L - 24) / (n - 1); f = k >= n - folded
        for sg in (-1, 1): b += f'<ellipse class="o" style="stroke-width:3" cx="{34 if f else 26}" cy="0" rx="{30 if f else 27}" ry="{7 if f else 11}" fill="{c}" transform="translate({x} {sg * 5}) rotate({sg * (16 if f else 72)})"/>'
    return b
def tplant(x, y, s=1, folded=False, pink=True, pot=True):
    b = ''
    for (sx, sy, rots) in ((-60, -150, (-165, -195, -140)), (64, -190, (-15, 18, -42)), (-10, -270, (-120, -60, -90))):
        b += line([(0, -60), (sx * .5, sy), (sx, sy)], 7, f'stroke="{DGRN}"') if sx != -10 else line([(0, -60), (0, -200), (sx, sy)], 7, f'stroke="{DGRN}"')
        b += ''.join(g(tleaf(7, 7 if folded else 0, 180), sx, sy, .62, r) for r in rots)
    b += line([(0, 0), (0, -62)], 8, f'stroke="{DGRN}"') + ''.join(poly([(d * 3, yy), (d * 15, yy + 4), (d * 3, yy + 9)], '#7a5426') for yy, d in ((-50, 1), (-34, -1), (-20, 1)))
    if pot: b += poly([(-62, 0), (62, 0), (46, 92), (-46, 92)], '#cf6b3e') + rect(-70, -12, 140, 24, '#b9562c', 5)
    return g(b, x, y, s)
def hand(x, y, rot=0, s=1): return g(rect(60, -30, 150, 60, '#e07a5f', 10) + rect(20, -26, 62, 54, SKIN, 22) + rect(-56, -24, 92, 21, SKIN, 10) + el(-46, -15, 8, 6, '#f0c7a5'), x, y, s, rot)
def phone(s=1): return g(rect(-34, -62, 68, 124, INK, 10) + rect(-27, -50, 54, 96, '#bfe6fa', 3), 0, 0, s)
def bowl(w=170, c=STEEL, inside=WATER): return path(f'M{-w / 2},0 Q{-w / 2 + 10},{w * .5} 0,{w * .5} Q{w / 2 - 10},{w * .5} {w / 2},0 Z', c) + el(0, 0, w / 2, w * .15, inside)
def beans(n, w, h=10):
    return ''.join(el(round((k % 5 - 2) * w / 5 + (k // 5) * 4, 1), (k // 5 - 1) * h, 9, 6, '#6f9a35').replace('class="o"', 'stroke="#1f2440" stroke-width="2"') for k in range(n))
def torch(x, y, rot=0, s=1, beam=0): return g((poly([(38, -18), (38 + beam, -70), (38 + beam, 70), (38, 18)], '#fbe58a').replace('class="o"', '') if beam else '') + rect(-60, -13, 76, 26, '#4a4f60', 6) + poly([(14, -13), (38, -24), (38, 24), (14, 13)], GREY), x, y, s, rot)
def girl(x, y, s=1, c='#e07a5f', **k): return g(child(c, True, **k), x, y, s)
def boy(x, y, s=1, c='#4f86c6', **k): return g(child(c, False, **k), x, y, s)
def granny(x, y, s=1):
    b = path('M-46,-50 Q0,-74 46,-50 L62,146 L-62,146 Z', '#e9e2d0') + path('M-46,-50 L30,146 L62,146 L46,-50 Q30,-64 14,-62 Z', '#b9452f') + line([(-44, -34), (-60, 30), (-16, 40)], 22) + line([(-44, -34), (-60, 30), (-16, 40)], 14, 'stroke="#e9e2d0"') + circ(-14, 40, 11, SKIN)
    return g(b + circ(30, -128, 18, '#c9ccd4') + face(0, -100, 42).replace(HAIR, '#c9ccd4'), x, y, s)
def moneyplant(x, y, lean=-1, s=1):  # a pot with stems leaning to one side
    b = ''
    for k, (h, sp) in enumerate(((210, 120), (170, 150), (130, 100), (230, 70))):
        b += stem(f'M{(k - 1.5) * 16},0 Q{(k - 1.5) * 16},{-h * .6} {lean * sp},{-h}', 6, '#6fae4a')
        for u in (.55, .8, 1): b += g(path('M0,0 C10,-34 50,-36 66,0 C46,22 14,24 0,0Z', GRN) + line([(4, 0), (54, 0)], 2.5), lean * sp * u * u, -h * u, .95, (180 - 14 if lean < 0 else -14) + k * 9)
    return g(b + poly([(-62, 0), (62, 0), (46, 92), (-46, 92)], '#cf6b3e') + rect(-70, -12, 140, 24, '#b9562c', 5), x, y, s)
def things(key, L):  # L: (drawing, label), up to 8
    n = len(L); per = math.ceil(n / 2) if n > 4 else n; b = rect(16, 16, 768, 568, '#fbecc9', 22)
    for k, (d, lab) in enumerate(L):
        r, c = divmod(k, per); m = per if r == 0 else n - per; x = 800 * (c + .5) / m * .94 + 24
        y = (170 if r == 0 else 430) if n > per else 290
        b += g(d, x, y) + tt(x, y + 104, lab.split('|'), 24)
    save(key, b)
def panels(n, y=90, h=420, tops=()):
    w = (800 - 20 * (n + 1)) / n
    return ''.join(rect(20 + k * (w + 20), y, w, h, WHITE, 14) for k in range(n)) + ''.join(t(20 + k * (w + 20) + w / 2, y - 20, s, 26) for k, s in enumerate(tops))
def frames(tops, key, h):
    n = len(tops); w = (800 - 20 * (n + 1)) / n
    save(key, head(h), panels(n, 170, 250), ''.join(t(20 + k * (w + 20) + w / 2, 315, '?', 90, RED) + tt(20 + k * (w + 20) + w / 2, 458, s.split('|'), 25) for k, s in enumerate(tops)))

# ------------------------------------------------ opening and cards
save('hook', window(40, 90, 190, 300), rays(240, 150, 4), moneyplant(520, 400, -1, 1.15), table(506), t(135, 430, 'window'), t(600, 560, 'money plant'))
save('expl.0', panels(3, 90, 400, ('light', 'which way is down', 'touch')), rays(40, 130, 3, 1, 60), stem('M185,440 Q185,300 110,230', 12), tip(110, 230, -45, .55), line([(40, 440), (246, 440)], 5),
     rect(282, 300, 236, 188, SOIL, 6), stem('M400,300 L400,190', 12), tip(400, 190, 0, .55), el(400, 312, 26, 20, '#7fa63a'), stem('M400,332 L400,430', 9, WHITE), ar(480, 330, 480, 430, RED),
     g(tleaf(6, 3, 130), 572, 280, 1), hand(716, 350, 78, .45).replace('fill="#e07a5f"', f'fill="{SKIN}"'),
     tt(143, 530, ('the shoot', 'bends to it'), 25), tt(400, 530, ('the root grows down,', 'the shoot grows up'), 25), tt(657, 530, ('the leaflets', 'fold'), 25))
def winpanel(x, mode, b): return window(x + 12, 110, 70, 130) + rays(x + 90, 130, 2, 1, 50) + cup(x + 142, 460, mode, 4, b, 100, 104)
save('expl.1', head('Light from one side'), panels(2, 110, 370), ''.join(window(x + 20, 150, 90, 170) + rays(x + 118, 180, 3, 1, 46) + cup(x + 260, 450, m, 5, None, 130) + tt(x + 185, 520, s, 27) for x, m, s in ((20, 'I', ('the first day',)), (410, 'L', ('the next day',)))))
save('expl.1.0', panels(3, 90, 400), winpanel(20, 'L', 'L'), winpanel(280, 'R', 'R'), winpanel(540, 'S', 'R'), tt(143, 528, ('leaning to', 'the window'), 25), tt(400, 528, ('just after turning', 'the cup round'), 25), tt(657, 528, ('a day later, the', 'tops have bent back'), 25), t(400, 54, 'The cup is turned halfway round', 30))
def strip(x, y, h, w, c, bend=0):
    if not bend: return rect(x, y - h, w, h, c, 2)
    cx = x - 250; r1, r2 = 250 + (0 if bend == 1 else w), 250 + w + (0 if bend == 1 else w); a = .95
    P = lambda r, q: f'{cx + r * math.cos(q):.1f},{y - r * math.sin(q):.1f}'
    return path(f'M{P(r1, 0)} A{r1},{r1} 0 0 0 {P(r1, a)} L{P(r2, a)} A{r2},{r2} 0 0 1 {P(r2, 0)} Z', c)
save('expl.2.0', strip(150, 450, 250, 44, '#f3d9a0'), strip(194, 450, 250, 44, '#7db8e8'), tt(194, 500, ('two strips,', 'the same length'), 27), ar(310, 320, 410, 320), strip(580, 450, 0, 44, '#f3d9a0', 1), strip(580, 450, 0, 44, '#7db8e8', 2), tt(610, 500, ('the blue strip is longer now,', 'so the pair has to curve'), 27), t(400, 60, 'Two strips glued together side by side', 30))
def bigstem(): return path('M330,560 C336,420 300,300 200,200 L278,134 C400,260 438,410 436,560 Z', '#8cc152')
save('expl.2.1', rays(40, 200, 4, 1, 110), bigstem(), tip(234, 160, -44, .9), ''.join(circ(x, y, 9, ORG) for x, y in ((300, 190), (334, 232), (362, 280), (386, 330), (404, 384), (414, 440), (418, 496), (318, 236), (346, 292), (370, 350), (388, 410), (394, 470), (396, 530), (420, 540))), ''.join(circ(x, y, 9, ORG) for x, y in ((270, 236), (322, 330), (348, 450))),
     tt(90, 420, ('bright side,', 'only a little'), 27), tt(600, 300, ('shady side,', 'more of the', 'growth chemical'), 27, a='middle'), lead(510, 310, 378, 300), t(90, 170, 'light', 28))
def grass(x, mode, cap=None):
    d = f'M{x},450 L{x},340 Q{x},270 {x - 56},216' if mode else f'M{x},450 L{x},200'
    b = stem(d, 20, '#b9d98a')
    if cap == 'tip': b += rect(x - 20, 186, 40, 62, '#3a3f55', 14)
    if cap == 'low': b += rect(x - 21, 352, 42, 98, '#3a3f55', 4)
    return b
save('expl.3', table(470), stem('M400,470 L400,160', 24, '#b9d98a'), t(190, 190, 'the tip?', 32), lead(262, 180, 384, 176), t(610, 400, 'the lower part?', 32), lead(484, 390, 416, 390), t(400, 60, 'Which part senses the light?', 33), t(400, 540, 'a very young grass shoot', 28))
save('expl.3.0', panels(3, 90, 390), *[rays(x + 14, 170, 3, 1, 54) + grass(x + 150, m, c) + line([(x + 4, 450), (x + 242, 450)], 5) + tt(x + 123, 520, s, 25) for x, m, c, s in ((20, 1, None, ('no cover,', 'it bends')), (280, 0, 'tip', ('tip covered,', 'stays straight')), (540, 1, 'low', ('lower part covered,', 'it bends')))], t(400, 54, 'Light from one side, on young grass shoots', 29))
def planted(x, r):
    return stem(f'M{x},330 L{x},170', 11) + tip(x, 170, 0, .6) + stem(f'M{x},350 Q{x + 3},440 {x - 2},520', 9, WHITE) + g(el(0, 0, 36, 25, '#7fa63a') + el(14, 0, 9, 4, WHITE).replace('class="o"', 'stroke="#1f2440" stroke-width="2"'), x, 340, 1, r)
save('expl.4', f'<rect y="270" width="800" height="330" fill="{SOIL}"/>', line([(0, 270), (800, 270)], 5), planted(150, -90), planted(370, 0), planted(590, 90), ar(724, 360, 724, 500, WHITE, 8), tt(716, 320, ('gravity',), 26, WHITE).replace('stroke-width:0', 'stroke-width:0'), t(400, 60, 'Three seeds lying in three different ways', 30))
save('expl.4.0', table(470), g(poly([(-62, 0), (62, 0), (46, 92), (-46, 92)], '#cf6b3e') + rect(-70, -12, 140, 24, '#b9562c', 5), 260, 398, 1.1, 90), stem('M270,396 L420,394 Q540,392 556,250', 12), tip(556, 250, 6, .7), leafp(390, 388, -60, .6), leafp(450, 400, 50, .6), t(300, 540, 'the pot has fallen over'), t(620, 180, 'the tip turned up', 27), ar(640, 400, 640, 230, RED))
def grains(P): return ''.join(circ(x, y, 9, '#7a4a22') for x, y in P)
def bottle(): return rect(-34, -70, 68, 150, '#dff1fa', 12) + rect(-18, -104, 36, 36, '#4f86c6', 5)
def sand(w): return path(f'M{-w / 2},0 Q0,-26 {w / 2},0 Z', '#d9b36a')
save('expl.5.0', t(235, 56, 'standing', 28), t(600, 56, 'lying on its side', 28), g(bottle(), 250, 190), g(sand(60), 250, 268), g(bottle(), 620, 215, 1, 90), g(sand(140), 612, 247), t(80, 190, 'bottle', 27), t(80, 218, 'with sand', 27), rect(195, 350, 110, 150, '#fbf3d2', 8), grains([(216, 486), (238, 488), (262, 486), (284, 487), (250, 470)]), rect(530, 380, 150, 110, '#fbf3d2', 8), grains([(560, 477), (584, 478), (608, 476), (632, 478), (600, 460)]), tt(80, 420, ('one cell', 'of a root tip'), 25), tt(400, 556, ('the heavy bits lie on the lowest side',), 27), dashed([(20, 320), (780, 320)]))
save('expl.5.1', t(200, 90, 'lying sideways', 28), stem('M70,220 L320,220', 34, WHITE), t(600, 90, 'later', 28), stem('M460,220 L600,220 Q690,222 694,350', 34, WHITE), path('M600,196 Q716,198 722,340', w=9, col=ORG), tt(560, 440, ('this side', 'grew longer'), 27, ORG).replace(ORG, '#b85a10'), lead(636, 418, 712, 290), ar(200, 330, 200, 470, RED), t(200, 520, 'down', 28), ar(372, 220, 430, 220))
save('expl.6.0', *[g(tleaf(9, f, 420), 250, y, 1.05) + tt(100, y - 6, s, 25) for y, f, s in ((130, 0, ('before', 'the touch')), (310, 1, ('the end', 'is touched')), (490, 6, ('a moment', 'later')))], ar(748, 250, 716, 292, RED), ar(600, 540, 420, 540, RED), t(510, 582, 'the folding goes this way', 25))
save('expl.6.1', f'<rect x="400" width="400" height="600" fill="#2c3160"/>', circ(70, 80, 34, YEL), path('M720,50 a40,40 0 1 0 24,66 a34,34 0 1 1 -24,-66Z', '#f5edc0'), tplant(200, 440, .95), tplant(600, 440, .95, True), t(200, 578, 'day, open', 28), t(600, 578, 'night, folded', 28, WHITE))
save('expl.7', head('One long part of a touch-me-not leaf'), g(tleaf(8, 0, 420), 130, 320, 1.35), circ(228, 328, 24, 'none').replace('class="o"', 'class="o" style="stroke:#d23c2a;stroke-width:6"'), lead(240, 470, 232, 354), tt(260, 505, ('a tiny swelling sits here,', 'at the bottom of each leaflet'), 26))
def pair(x, folded):
    b = ''
    for d in (-1, 1):
        if folded: b += g(el(70, 0, 88, 15, GRN), x + d * 30, 300, 1, -90 + d * 5) + path(f'M{x + d * 14},318 Q{x + d * 20},296 {x + d * 42},306 Q{x + d * 60},318 {x + d * 48},346 Q{x + d * 26},362 {x + d * 12},344 Z', '#7db8e8')
        else: b += g(el(58, 0, 52, 13, GRN), x + d * 62, 326, 1, 0 if d > 0 else 180) + el(x + d * 38, 326, 28, 27, '#7db8e8')
    return b + circ(x, 330, 17, DGRN)
save('expl.7.0', panels(2, 90, 400, ('open', 'folded')), pair(205, False), pair(595, True), lead(150, 430, 166, 346), tt(190, 458, ('swelling full of water',), 25), lead(700, 246, 642, 306), tt(711, 206, ('upper side', 'went soft'), 23), tt(595, 420, ('lower side still firm,', 'so it pushes up'), 25), t(205, 535, 'both sides firm', 26), t(595, 535, 'water has moved out', 26))
save('expl.7.1', panels(2, 90, 400, ('moving by growing', 'moving by water')), rays(50, 170, 3, 1, 70), stem('M260,460 Q260,300 180,210', 14), tip(180, 210, -42, .7), g(tleaf(7, 4, 260), 470, 290, .95), tt(205, 535, ('hours or days',), 30), tt(595, 535, ('1 or 2 seconds',), 30))
def sunf(x, y, d, open_=False, s=1):
    b = line([(0, 0), (0, -150)], 14) + line([(0, 0), (0, -150)], 8, f'stroke="{GRN}"') + leafp(0, -50, -20, .8) + g(leafp(0, 0, -20, .8), 0, -80).replace('scale(1)', 'scale(-1 1)', 1)
    if open_: b += ''.join(el(d * 24 + 15 * math.cos(a) * 1, -170 + 50 * math.sin(a), 20, 12, YEL, math.degrees(math.atan2(50 * math.sin(a), 15 * math.cos(a)))) for a in [k * math.pi / 5 for k in range(10)]) + el(d * 26, -170, 14, 34, '#6b4226')
    else: b += path(f'M0,-150 Q{d * 4},-176 {d * 26},-176', w=12, col=INK) + el(d * 36, -176, 24, 28, GRN) + poly([(d * 46, -200), (d * 70, -190), (d * 48, -182)], GRN) + poly([(d * 50, -178), (d * 76, -172), (d * 48, -164)], GRN)
    return g(b, x, y, s)
def sunk(x, y): return circ(x, y, 28, YEL) + ''.join(line([(x + 36 * math.cos(a), y + 36 * math.sin(a)), (x + 48 * math.cos(a), y + 48 * math.sin(a))], 4) for a in [k * math.pi / 4 for k in range(8)])
save('expl.9', panels(3, 110, 370, ('young, morning', 'young, evening', 'open flower')), sunf(143, 440, -1), sunf(400, 440, 1), sunf(657, 440, -1, True), sunk(78, 170), sunk(464, 170), sunk(722, 170), *[t(x + 30, 468, 'E', 26, RED) + t(x + 216, 468, 'W', 26, BLU) for x in (20, 280, 540)], tt(143, 524, ('faces east',), 26), tt(400, 524, ('faces west',), 26), tt(657, 524, ('faces east', 'all day'), 26), t(290, 584, 'E = east     W = west', 24))
def ear(cx, rot):
    b = rect(-130, 0, 260, 40, '#f3b9a6', 8)
    for k in range(9): b += path(f'M{-104 + k * 26},0 Q{-104 + k * 26},-22 {-104 + k * 26 + (18 if rot else 0)},-40', w=5, col='#8a4a5a')
    b += ''.join(poly([(x - 11, y + 6), (x - 4, y - 9), (x + 9, y - 7), (x + 11, y + 7)], '#eef3f7') for x, y in [(-104 + 23 * j + (34 if rot else 0), -52 - 15 * (j % 2)) for j in range(10)])
    return g(b, cx, 400, .95, rot)
for key in ('expl.10', 'setup.a4.1'):
    save(key, panels(2, 90, 420, ('head straight', 'head tipped')), g(face(0, 0, 44), 200, 190), g(face(0, 0, 44), 590, 190, 1, 28), ear(205, 0), ear(590, 28), lead(70, 300, 112, 342), t(104, 288, 'crystals', 25), lead(330, 300, 312, 374), t(345, 288, 'hairs', 25), t(400, 560, 'The crystals slide to the lower side and bend the hairs', 26))
save('expl.11', *[rect(x, 40, 24, 520, '#7b86a0', 4) for x in (180, 420, 660)], rect(60, 250, 700, 22, '#7b86a0', 4), stem('M40,560 Q220,500 300,400 T560,120', 12, '#6fae4a'), leafp(300, 400, 20, 1), leafp(460, 230, 10, 1), leafp(170, 510, 40, .8), path('M340,350 Q390,330 404,350 ' + ' '.join(f'q40,-4 46,-20 q-6,-16 -46,-4' for _ in range(5)), w=7, col=DGRN), lead(530, 420, 462, 330), t(548, 455, 'a tendril', 28))
save('expl.11.0', f'<rect y="210" width="800" height="390" fill="#d3ab78"/>', path('M800,212 L470,212 Q430,400 500,598 L800,598 Z', '#7a5230'), line([(0, 210), (800, 210)], 5), stem('M380,210 L380,90', 12), tip(380, 90, 0, .8), *[stem(d, 9, WHITE) for d in ('M380,214 Q380,330 560,470', 'M380,240 Q420,300 620,360', 'M380,260 Q370,380 470,540', 'M380,230 Q330,290 340,360')], t(150, 420, 'dry soil', 30), t(690, 270, 'wet soil', 30, WHITE))
save('expl.12.0', panels(3, 90, 390, ('first drops', 'after some drops', 'shaken')), tplant(143, 330, .52, True), ar(40, 300, 40, 380, RED), tplant(400, 330, .52), ar(300, 300, 300, 380, RED), tplant(657, 330, .52, True), ar(610, 420, 566, 420, RED), ar(704, 420, 748, 420, RED), *[rect(x, 384, 120, 44, '#f4c3d0', 8) + t(x + 60, 414, 'foam', 24) for x in (83, 340)], tt(143, 524, ('leaves fold',), 26), tt(400, 524, ('leaves stay open',), 26), tt(657, 524, ('leaves fold', 'again'), 26))

# ------------------------------------------------ flashcards
save('term.4', hand(560, 110, 0, 1.1), g(rect(-7, -10, 14, 150, STEEL, 6) + el(0, 165, 32, 46, STEEL), 400, 170), ar(250, 180, 250, 380, RED, 10), t(250, 430, 'down', 32), table(520))
save('term.7', g(tleaf(7, 0, 420), 130, 300, 1.35), circ(426, 262, 46, 'none').replace('class="o"', 'class="o" style="stroke:#d23c2a;stroke-width:6"'), lead(540, 130, 456, 226), t(600, 116, 'one leaflet', 30), t(400, 500, 'many leaflets together make one leaf', 28))

# ------------------------------------------------ things you need
moong = bowl(130) + beans(15, 104, 7)
katori = g(cup(0, 50, None, 0, None, soil=False), 0, 0, .95)
soil = path('M-70,40 Q-50,-30 0,-34 Q54,-30 70,40 Z', SOIL)
vessel = path('M-66,-50 L66,-50 L58,46 L-58,46 Z', STEEL) + rect(-76, 40, 152, 14, '#b9bfcb', 6)
water = poly([(-34, -50), (34, -50), (26, 50), (-26, 50)], '#dff1fa') + poly([(-31, -16), (31, -16), (26, 50), (-26, 50)], WATER)
tissue = el(-20, 0, 30, 48, WHITE) + rect(-20, -48, 84, 96, WHITE, 2) + el(-20, 0, 30, 48, WHITE) + el(-20, 0, 10, 16, '#c9a97a')
things('flow.e1', [(moong, 'whole green|moong'), (katori, 'small cup'), (soil, 'soil'), (vessel, 'steel vessel'), (circ(0, 0, 15, RED), 'bindi'), (water + g(rect(50, -60, 9, 90, STEEL, 4) + el(54, 40, 14, 20, STEEL), 0, 0), 'water, spoon'), (paper(90, 110, 3) + g(pencil(.8, -50), 54, 0), 'paper, pencil'), (phone(.9), 'phone, if you|have one')])
things('flow.e2', [(g(seedl(.8, 46), -44, -20) + g(seedl(.8, 46), 0, -20) + g(seedl(.8, 46), 44, -20), 'moong sprouts'), (rect(-76, -44, 152, 88, '#dff1fa', 10) + rect(-82, -58, 164, 20, '#bfe3f5', 6), 'clear box, lid'), (tissue, 'kitchen paper'), (water, 'water'), (rect(-60, -12, 84, 24, INK, 6) + rect(24, -8, 30, 16, RED, 4) + poly([(54, -6), (68, 0), (54, 6)], INK), 'marker pen')])
things('flow.a1', [(moneyplant(0, 20, 1, .62).replace('translate(0 20)', 'translate(-20 20)'), ''), (paper(120, 150, 4), ''), (pencil(1.2, -40), '')])
save('flow.a1', rect(16, 16, 768, 568, '#fbecc9', 22), g(stem('M0,0 L0,-170', 8, '#6fae4a') + ''.join(g(leafp(0, 0, 0, 1), 0, y, 1, r) for y, r in ((-50, -20), (-90, 200), (-130, -30), (-165, 215), (-172, -80))) + poly([(-62, 0), (62, 0), (46, 92), (-46, 92)], '#cf6b3e') + rect(-70, -12, 140, 24, '#b9562c', 5), 210, 350, 1.2), g(paper(130, 170, 5), 480, 350), g(pencil(1.2, -60), 650, 360), t(210, 515, 'plant by a window'), t(480, 515, 'paper'), t(650, 515, 'pencil'))

# ------------------------------------------------ the window test
save('setup.e1.0', rect(560, 60, 180, 200, '#2c3160', 4), path('M668,110 a36,36 0 1 0 22,60 a30,30 0 1 1 -22,-60Z', '#f5edc0'), TABLE, g(bowl(330) + beans(15, 250, 17), 300, 340), t(300, 560, '15 moong in water'), t(650, 300, 'overnight'))
save('setup.e1.1', TABLE, g(vessel, 400, 150, 2.3), ar(400, 290, 400, 344, RED, 8), g(cup(0, 0, None, 0), 400, 530, 1.1), g(beans(10, 110, 8), 400, 454), t(620, 160, 'steel vessel', 28, a='start').replace('x="620"', 'x="590"'), t(600, 500, '15 moong in soil', 26), t(160, 540, '3 days', 32, RED))
save('setup.e1.2', window(60, 90, 200, 300), table(470), cup(470, 500, 'I', 7, 'L', 140, 210, '#efe9a8'), lead(350, 540, 383, 462), t(230, 574, 'bindi, towards the glass', 25), t(160, 430, 'window'), t(540, 190, 'straight, pale shoots', 27))
def top(x, a): return circ(x, 340, 92, STEEL) + circ(x, 340, 72, SOIL) + circ(x + 82 * math.cos(a), 340 + 82 * math.sin(a), 14, RED)
save('setup.e1.3', t(400, 50, 'The cup seen from above', 30), rect(60, 90, 680, 34, '#bfe6fa', 3), line([(400, 90), (400, 124)], 4), t(400, 168, 'window', 26), top(190, -math.pi / 2), top(610, math.pi / 2), path('M310,300 Q400,220 480,292', w=8, col=RED), ar(470, 282, 488, 302, RED, 8), t(400, 370, 'half a turn', 28), tt(190, 480, ('before:', 'bindi to the window'), 26), tt(610, 480, ('after:', 'bindi to the room'), 26))
frames(('out of|the dark', 'after one day|by the window', 'a day after|turning'), 'setup.e1.4', 'Your three pictures in a row')
# ------------------------------------------------ the root box
save('setup.e2.0', panels(2, 90, 400, ('overnight', 'then one day')), g(bowl(250) + beans(15, 190, 13), 205, 290), g(path('M-150,40 Q-120,-60 0,-54 Q120,-60 150,40 Q60,70 0,64 Q-60,70 -150,40Z', '#f6dfe6'), 595, 330), *[g(seedl(.75, 50), x, 300, 1, r) for x, r in ((500, 20), (550, -14), (600, 10), (650, -20), (694, 8))], t(205, 535, 'moong in water'), t(595, 535, 'sprouts on a wet cloth'))
BOX = rect(170, 110, 460, 330, '#dff1fa', 16) + rect(196, 134, 408, 282, WHITE, 6)
SP = ((270, 300, 180, (222, 330, 222, 250)), (360, 210, 0, (410, 200, 410, 280)), (470, 350, 90, (474, 308, 400, 308)), (500, 200, -90, (490, 160, 566, 160)))
SPR = ''.join(g(seedl(.85, 60), x, y, 1, r) + ar(*a, RED) for x, y, r, a in SP)
save('setup.e2.1', BOX, SPR, t(400, 60, 'Red arrow: the way each root points today', 28), tt(400, 490, ('one up, one down, one left, one right',), 28), lead(690, 300, 590, 390), tt(712, 260, ('wet', 'paper'), 26))
save('setup.e2.2', table(480), BOX.replace('y="110"', 'y="148"').replace('y="134"', 'y="172"'), g(SPR, 0, 38), rect(150, 148, 24, 330, '#9fd0ea', 6), t(74, 320, 'lid', 28), line([(98, 312), (148, 312)], 3), t(400, 100, 'Stand the box on its edge', 30), t(400, 548, 'leave it until tomorrow', 28))
save('setup.e2.3', table(480), rect(330, 148, 420, 330, '#dff1fa', 16), rect(356, 172, 368, 282, WHITE, 6), t(540, 360, '?', 150, RED), girl(160, 330, 1.05), t(400, 70, 'Which way do the root tips point now?', 30), t(400, 548, 'the next day', 28))
# ------------------------------------------------ leaf watch
def bleaf(c, back): return path('M0,-170 C110,-120 130,40 0,140 C-130,40 -110,-120 0,-170Z', c) + line([(0, -150), (0, 190)], 7 if back else 4) + ''.join(line([(0, y), (d * 66, y - 46)], 6 if back else 3) for y in (-60, -10, 40, 90) for d in (-1, 1)) + ('' if back else path('M-60,-60 Q-50,-100 -26,-120', w=8, col='#c9ecb9'))
save('setup.a1.0', g(bleaf('#3f9a3f', False), 210, 270), g(bleaf('#b9d9a0', True), 590, 270), tt(210, 510, ('front:', 'shiny, darker'), 28), tt(590, 510, ('back: paler,', 'the lines stand out'), 28))
save('setup.a1.1', rect(130, 60, 540, 440, WHITE, 8), line([(400, 60), (400, 500)], 4), line([(130, 170), (670, 170)], 4), tt(265, 108, ('facing', 'the light'), 27), tt(535, 108, ('facing', 'the room'), 27), g(pencil(1.3, -50), 725, 330), t(400, 560, 'write how many leaves in each box', 27))
POTP = g(stem('M0,0 L0,-170', 8, '#6fae4a') + ''.join(g(leafp(0, 0, 0, 1), 0, y, 1, r) for y, r in ((-50, -20), (-90, 200), (-130, -30), (-165, 215), (-172, -80))) + poly([(-62, 0), (62, 0), (46, 92), (-46, 92)], '#cf6b3e') + rect(-70, -12, 140, 24, '#b9562c', 5), 0, 0)
save('setup.a1.2', table(500), girl(230, 380, 1.15), ql(360, 190, 120), g(POTP, 580, 410, 1.1))
# ------------------------------------------------ touch-me-not tests
save('setup.a2.0', head('Four open leaves'), *[g(tleaf(7, 0, 200), x, y, 1) + circ(x - 60, y, 26, YEL) + t(x - 60, y + 10, str(k + 1), 28) for k, (x, y) in enumerate(((140, 190), (540, 190), (140, 410), (540, 410)))], t(400, 560, 'one leaf for each touch', 28))
q4 = ((20, 20), (410, 20), (20, 300), (410, 300))
save('setup.a2.1', *[rect(x, y, 370, 270, WHITE, 14) + g(tleaf(6, 0, 150), x + 50, y + 130, 1) + t(x + 185, y + 250, s, 27) for (x, y), s in zip(q4, ('1. a soft blow', '2. a feather', '3. one drop of water', '4. one finger'))],
     *[path(f'M{350},{y} q-20,-12 -40,0 t-40,0', w=5, col=BLU) for y in (130, 152, 174)], t(338, 100, 'blow', 24), g(path('M-60,0 Q0,-34 66,0 Q0,34 -60,0Z', '#f4f6fa') + line([(-84, 0), (66, 0)], 4), 690, 100, .9, 140), g(path('M0,-34 C16,-8 20,2 20,12 A20,20 0 0 1 -20,12 C-20,2 -16,-8 0,-34Z', '#7db8e8'), 216, 360, .7), g(el(0, 0, 30, 15, STEEL) + rect(26, -5, 90, 10, STEEL, 4), 232, 326), hand(672, 440, -8, .5).replace('fill="#e07a5f"', f'fill="{SKIN}"'))
save('setup.a2.2', table(520), tplant(215, 440, .85, True), clock(590, 220, 110, 5), tt(590, 400, ('look every 5 minutes,', "don't touch"), 28))
save('setup.a2.3', '<rect width="800" height="600" fill="#2c3160"/>', circ(560, 300, 165, '#4a5088').replace('class="o"', ''), ql(560, 340, 130).replace(RED, YEL), g(torch(0, 0, 0, 1.4, 130), 150, 300), poly([(510, 440), (610, 440), (596, 520), (524, 520)], '#cf6b3e'), t(400, 80, 'Open or folded?', 34, WHITE), t(400, 570, "look with a torch, don't touch", 28, WHITE))
# ------------------------------------------------ sunflower play
def sheet(x, y, s): return rect(x - 44, y - 54, 88, 104, WHITE, 4) + t(x, y + 20, s, 60)
save('setup.a3.0', '<rect width="90" height="600" fill="#e9c98f"/><rect x="710" width="90" height="600" fill="#e9c98f"/>', line([(90, 0), (90, 600)], 5), line([(710, 0), (710, 600)], 5), table(520), sheet(46, 210, 'E'), sheet(754, 210, 'W'), girl(200, 380, 1.1, arms='hold'), sunk(330, 120), ar(390, 110, 560, 110, '#e0a100'), tt(440, 200, ('the Sun comes up in the east', 'and goes down in the west'), 26), t(440, 330, 'E = east', 28), t(440, 370, 'W = west', 28))
save('setup.a3.2', '<rect width="800" height="600" fill="#2a2c52"/>', f'<rect y="500" width="800" height="100" fill="#d9a566"/>', sheet(60, 120, 'E'), sheet(740, 120, 'W'), ''.join(el(300 + 66 * math.cos(a), 232 + 66 * math.sin(a), 26, 15, YEL, math.degrees(a)) for a in [k * math.pi / 6 for k in range(12)]), girl(300, 340, 1.05, '#4fa84a'), boy(640, 350, 1.15, '#d96a6a'), torch(560, 380, 180, .9, 90), ar(220, 180, 130, 140, YEL, 8), t(260, 110, 'keep facing east', 28, WHITE), t(400, 565, 'the flower faces E, the torch is at W', 27))
# ------------------------------------------------ games, project, challenge
save('setup.g1.2', *[el(x, y, 165, 105, c) + t(x, y + 10, s, 30) for x, y, s, c in ((210, 150, 'light', '#fbe58a'), (590, 150, 'down', '#e7cba3'), (210, 390, 'touch', '#cfe8c0'), (590, 390, 'none of these', '#dfe5f0'))], *[rect(250 + k * 76, 510, 60, 76, '#6fc3bb', 6) for k in range(4)], t(140, 560, 'pairs', 28), ar(570, 550, 640, 510, RED))
save('setup.g2.2', *[g(rect(-60, -84, 120, 168, c, 10), 520 + k * 5, 320 - k * 7, 1, -8 + 2 * k) for k, c in enumerate(['#6fc3bb'] * 8)], t(540, 290, '?', 90, RED), girl(220, 350, 1.25), table(560), t(560, 480, '8 cards', 28))
def days(n, w=150): return ''.join(rect(40 + k * 180, 110, w + 10, 90, '#fbe58a', 6) + t(40 + k * 180 + 80, 166, s, 30) + rect(40 + k * 180, 200, w + 10, 110, WHITE, 6) for k, s in enumerate(('day 1', 'day 3', 'day 5', 'day 8')))
save('setup.p1.1', t(400, 64, 'How many leaves face the light?', 32), days(4), g(phone(1.5), 280, 450), g(pencil(1.5, -30), 540, 440))
frames(('day 1', 'day 3', 'day 5', 'day 8'), 'setup.p1.2', 'Your four photos in a row')
save('setup.c1.0', window(50, 110, 180, 280), table(480), rays(240, 170, 4), cup(470, 510, 'L', 6, None, 150, 190), ql(680, 270, 140), t(140, 430, 'window'))
save('setup.c1.1', window(40, 90, 150, 260), table(480), rays(200, 150, 3), dashed([(290, 500), (290, 170), (500, 170), (500, 500)], RED, 6), cup(395, 510, 'I', 5, None, 130, 150, '#efe9a8'), cup(650, 510, 'I', 5, None, 130, 150, '#efe9a8'), t(430, 146, 'your idea goes here', 27), t(650, 180, 'no help', 27))
save('setup.c1.2', rect(120, 70, 560, 330, WHITE, 8), t(400, 128, 'Straight shoots, one day later', 29), line([(120, 156), (680, 156)], 4), line([(400, 156), (400, 400)], 4), t(260, 204, 'your idea', 28), t(540, 204, 'no help', 28), ql(260, 330, 90), ql(540, 330, 90), g(pencil(1.5, -30), 620, 460), t(300, 480, 'count and write', 28))
# ------------------------------------------------ the story
def nila(x, y, s=1, **k): return girl(x, y, s, '#f0a33a', **k)
def sid(x, y, s=.86, **k): return boy(x, y, s, '#4f86c6', **k)
KIT = '<rect width="800" height="600" fill="#f7e7c4"/>' + table(440)
save('story.0', KIT, nila(190, 330, 1.25, arms='up'), granny(660, 320, 1.15), cup(410, 500, 'I', 12, None, 120, 230, '#efe9a8'), g(vessel, 360, 150, 1.5, -24))
save('story.2', KIT, window(40, 60, 170, 260), rays(216, 120, 3, 1, 60), cup(400, 490, 'L', 12, None, 130, 230), sid(590, 340, 1, arms='arm'), nila(710, 320, 1.1))
save('story.3', KIT, window(40, 60, 170, 270), cup(430, 500, 'L', 12, None, 130, 230), circ(333, 460, 13, RED), g(hand(0, 0, 0, 1), 250, 530, .9, 130).replace('#e07a5f', '#f0a33a'), t(600, 330, 'bindi on the', 27), t(600, 362, 'window side', 27))
save('story.6', '<rect width="800" height="600" fill="#cfeaf7"/><rect y="450" width="800" height="150" fill="#b9d18a"/>', rect(470, 110, 300, 170, '#d23c2a', 14), *[rect(492 + k * 68, 134, 54, 54, '#dff1fa', 6) for k in range(4)], circ(540, 284, 28, INK), circ(700, 284, 28, INK), rect(-10, 300, 820, 20, '#9aa3b5', 2), nila(330, 350, 1), sid(210, 360, .86), granny(470, 350, 1.02), rect(120, 430, 440, 92, '#d9c3a0', 4), tplant(670, 540, .5, False, pot=False), *[circ(x, y, 12, PINK) for x, y in ((650, 420), (708, 440))])
# ------------------------------------------------ worksheets: the child writes the names on the lines
def blank(x1, y1, x2, y2): return lead(x1, y1, x2, y2) + line([(x1, y1), (x1 + (230 if x1 > 400 else -230), y1)], 4)
save('ws.ws-core.8', f'<rect y="300" width="800" height="300" fill="{SOIL}" opacity=".45"/>', line([(0, 300), (800, 300)], 4), stem('M400,330 L400,120', 14), tip(400, 120, 0, .8), stem('M400,350 L400,540', 11, WHITE), el(400, 336, 30, 24, '#7fa63a'), blank(540, 90, 412, 106), blank(260, 220, 388, 220), blank(540, 430, 410, 430), blank(260, 540, 390, 544), t(90, 290, 'soil line', 24))
save('ws.ws-stretch.9', line([(190, 30), (190, 580)], 20) + line([(190, 30), (190, 580)], 12, f'stroke="{DGRN}"'), el(214, 400, 27, 20, '#7db8e8', -25), stem('M232,390 L420,290', 7, '#6fae4a'), *[g(tleaf(7, 0, 230), 424, 288, 1, r) for r in (-62, -6)], blank(560, 470, 228, 408), blank(540, 400, 330, 342), tt(0, 0, ()), lead(560, 70, 548, 106), line([(560, 70), (780, 70)], 4))
# ------------------------------------------------ redrawn: the story, the opening, the goat, the grille and a game card
save('story.4', KIT, window(40, 60, 170, 270), cup(370, 540, 'S', 12, 'R', 200, 300), rays(222, 130, 3, 1, 60), g(sid(0, 0, 1), 640, 360, .85), g(nila(0, 0, 1), 738, 345, .92), t(125, 364, 'window', 27))
def low(x, y, s=1, folded=0, flowers=((-90, -96), (60, -120))):  # a touch-me-not as they grow wild: low, with stems that spread over the ground
    b = ''
    for pts, rs in (([(0, 0), (-70, -36), (-170, -40)], (160, 195, 225)), ([(0, 0), (-40, -70), (-80, -110)], (190, 235, 275)), ([(0, 0), (30, -70), (50, -126)], (250, 300, 340)), ([(0, 0), (80, -36), (180, -44)], (-50, -15, 20))):
        b += line(pts, 7, 'stroke="#7a4a3a"') + ''.join(poly([(px, py), (px + 4, py - 13), (px + 8, py)], '#7a4a3a') for px, py in ((pts[1][0], pts[1][1]), ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2))) + ''.join(g(tleaf(8, folded, 190), *pts[2], .62, r) for r in rs)
    for fx, fy in flowers: b += line([(fx, fy + 40), (fx, fy)], 4, f'stroke="{DGRN}"') + ''.join(line([(fx, fy), (fx + 21 * math.cos(a), fy + 21 * math.sin(a))], 3, 'stroke="#e779a8"') for a in [k * math.pi / 8 for k in range(16)]) + dot(fx, fy, 10, '#f4a8c0')
    return g(b, x, y, s)
LOT = '<rect width="800" height="600" fill="#d8eef8"/><rect y="400" width="800" height="200" fill="#c6b884"/>' + line([(0, 400), (800, 400)], 3)
save('story.5', LOT, granny(700, 290, 1.1), nila(575, 300, 1.05), low(215, 520, .8, 3), g(line([(-10, 60), (-60, 76), (-54, 138)], 30) + line([(-10, 60), (-60, 76), (-54, 138)], 22, 'stroke="#44608e"') + line([(14, 62), (-34, 92), (-16, 140)], 30) + line([(14, 62), (-34, 92), (-16, 140)], 22, 'stroke="#44608e"') + rect(-34, -44, 74, 118, '#4f86c6', 24) + line([(-20, -20), (-50, 24), (-84, 46)], 24) + line([(-20, -20), (-44, 16)], 16, 'stroke="#4f86c6"') + line([(-44, 16), (-50, 24), (-84, 46)], 16, f'stroke="{SKIN}"') + line([(-84, 46), (-106, 52)], 13) + line([(-84, 46), (-106, 52)], 7, f'stroke="{SKIN}"') + face(-6, -84, 42), 444, 400, 1))
def heart(x, y, r, s=1): return g(path('M0,0 C-30,-34 -66,-8 -50,28 C-40,56 -14,70 0,92 C14,70 40,56 50,28 C66,-8 30,-34 0,0Z', GRN) + line([(0, 4), (0, 76)], 3), x, y, s, r)
save('intro', '<rect width="800" height="600" fill="#f7e7c4"/>', rect(30, 40, 250, 400, '#bfe6fa', 4), line([(155, 40), (155, 440)]), line([(30, 240), (280, 240)]), rays(292, 90, 3, 1, 64), table(470), stem('M440,410 C440,330 410,280 340,220', 9, '#6fae4a'), stem('M446,410 C450,300 420,230 380,150', 9, '#6fae4a'), stem('M432,410 C420,370 380,350 330,340', 9, '#6fae4a'), *[heart(x, y, r, .72) for x, y, r in ((340, 220, 60), (400, 282, 74), (380, 150, 62), (424, 226, 80), (330, 340, 74), (388, 356, 50), (442, 330, 84))], poly([(372, 400), (512, 400), (490, 500), (394, 500)], '#cf6b3e'), rect(362, 384, 160, 26, '#b9562c', 5), girl(660, 360, 1.3), t(155, 476 + 40, 'window', 28), t(440, 550, 'money plant', 28))
def goat(x, y, s=1):
    c = '#f3eee2'; b = ''.join(line([(lx, 30), (lx, 110)], 24) + line([(lx, 30), (lx, 104)], 16, f'stroke="{c}"') + line([(lx, 106), (lx, 112)], 18) for lx in (-74, -44, 44, 72))
    b += path('M-96,-20 q-26,-22 -18,-46 q18,10 28,30Z', c) + path('M-100,0 C-104,-50 -40,-56 20,-50 C50,-50 70,-80 86,-112 L134,-96 C130,-50 116,30 84,46 C30,60 -96,60 -100,0Z', c)
    b += path('M100,-134 C84,-170 72,-184 46,-190 C66,-164 74,-144 84,-124Z', '#8a7a62') + path('M82,-112 C84,-146 120,-152 138,-130 L176,-96 C184,-82 172,-70 156,-72 L118,-76 C96,-78 82,-92 82,-112Z', c) + path('M92,-122 C70,-124 54,-112 50,-96 C72,-92 88,-100 98,-112Z', '#d9cdb4') + path('M140,-73 Q148,-44 134,-34 Q126,-50 126,-75Z', '#d9cdb4')
    return g(b + dot(126, -116, 5) + dot(170, -90, 3), x, y, s)
save('expl.8', '<rect width="800" height="600" fill="#e6f3f8"/><rect y="430" width="800" height="170" fill="#b9d18a"/>', line([(0, 430), (800, 430)], 3), goat(160, 390, 1.15), low(570, 520, .74, 8), t(570, 270, 'touch-me-not,', 28), t(570, 304, 'leaves folded', 28), t(160, 570, 'goat', 28), t(610, 574, 'small prickles on the stem', 26), lead(650, 550, 634, 494))
def wind(x, y, n=5, c='#6fae4a'): return ''.join(line([(x - 13, y + k * 15 + 7), (x + 13, y + k * 15 - 5)], 12) + line([(x - 12, y + k * 15 + 6), (x + 12, y + k * 15 - 4)], 6, f'stroke="{c}"') for k in range(n))
def gourd(x, y, r, s=1): return g(path('M0,0 L-26,-26 L-60,-22 L-50,10 L-72,42 L-32,48 L0,88 L32,48 L72,42 L50,10 L60,-22 L26,-26Z', GRN) + line([(0, 2), (0, 70)], 3) + line([(0, 14), (-48, 34)], 3) + line([(0, 14), (48, 34)], 3), x, y, s, r)
save('spot.4', '<rect width="800" height="600" fill="#e3f1f7"/>', *[rect(-10, y, 820, 18, '#7d8699', 2) for y in (70, 520)], *[rect(x - 9, -10, 18, 620, '#98a1b3', 2) for x in (100, 250, 400, 550, 700)],
     stem('M20,590 C140,520 190,420 320,370 C450,320 500,220 640,170 C700,150 740,110 790,60', 12, '#6fae4a'), *[path(d, w=10, col=INK) + path(d, w=5, col='#6fae4a') for d in ('M176,462 C150,400 150,330 113,318', 'M330,366 C330,290 290,230 263,216', 'M470,284 C440,330 470,390 413,400', 'M610,182 C640,250 640,300 687,312')],
     wind(100, 320), wind(250, 218), wind(400, 402), wind(700, 314), gourd(200, 440, -30, .8), gourd(350, 350, 160, .8), gourd(520, 250, -40, .85), gourd(650, 166, 170, .75), *[circ(590 + 17 * math.cos(a), 420 + 17 * math.sin(a), 13, YEL) for a in [k * 1.2566 for k in range(5)]], circ(590, 420, 8, ORG), stem('M576,214 C590,300 600,350 592,398', 4))
save('card.touch', g(tleaf(11, 0, 560), 90, 360, 1.05, -8).replace('ry="11"', 'ry="12"'), line([(64, 364), (20, 420)], 9, f'stroke="{DGRN}"'), g(rect(70, -40, 190, 80, '#4f86c6', 12) + rect(0, -36, 96, 72, SKIN, 26) + rect(-96, -32, 130, 30, SKIN, 15) + el(-82, -20, 11, 8, '#f0c7a5'), 560, 190, 1, -38))

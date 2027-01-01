"""The pictures of sci.electricity.circuits.L2: cards, steps, flashcards, game cards and story.
python3 app/build/drawings_py/rw_circuits_l2.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: red wire, black wire, copper = bare metal, green arrows = the way from + to −."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big
O = sys.argv[1]
RED, BLK, CU, GREEN, STEEL, WOOD, SKIN, BAND, SEAT = '#e04a3a', '#4a4f63', '#d98a4a', '#1f9d55', '#c9ced8', '#c98f55', '#b97a50', '#c9a06a', '#4b5162'
def save(key, body, title=None): open(f'{O}/{key}.svg', 'w').write(wrap(body + (big(400, 50, title, 32) if title else '')))
def stroke(d, w, col, extra=''): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def arrow(x1, y1, x2, y2, w=8, col=GREEN, h=20):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); A, B = p(.6), p(-.6)
    return stroke(f'M{x1},{y1} L{x2},{y2} M{A[0]:.1f},{A[1]:.1f} L{x2},{y2} L{B[0]:.1f},{B[1]:.1f}', w, col)
def lab(x, y, s, size=28, col=INK, a='middle'): return big(x, y, s, size, col, a)
def note(x, y, s, x2, y2, size=28, a='middle', dy=None):  # a name with a thin line to its thing
    return f'<line x1="{x if a == "middle" else x + (-8 if a == "start" else 8)}" y1="{y + (12 if y2 > y else -28) if a == "middle" else y - 9}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3"/>' + dot(x2, y2, 5) + lab(x, y, s, size, a=a)
def rnd(pts, r=26):
    d = f'M{pts[0][0]},{pts[0][1]}'
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        la, lc = math.dist(a, b), math.dist(b, c); q = min(r, la / 2, lc / 2)
        p, n = [b[i] + (a[i] - b[i]) * q / la for i in (0, 1)], [b[i] + (c[i] - b[i]) * q / lc for i in (0, 1)]
        d += f' L{p[0]:.1f},{p[1]:.1f} Q{b[0]},{b[1]} {n[0]:.1f},{n[1]:.1f}'
    return d + f' L{pts[-1][0]},{pts[-1][1]}'
def bare(a, b, n=24):  # the bare end: from a towards b
    L = math.dist(a, b); e = (a[0] + (b[0] - a[0]) * n / L, a[1] + (b[1] - a[1]) * n / L); d = f'M{a[0]},{a[1]} L{e[0]:.1f},{e[1]:.1f}'
    return stroke(d, 10, INK) + stroke(d, 5.5, CU)
def wire(pts, col, r=26, ends=True, d=None):
    d = d or rnd(pts, r); return stroke(d, 16, INK) + stroke(d, 9.5, col) + (bare(pts[0], pts[1]) + bare(pts[-1], pts[-2]) if ends else '')
def bat(x=0, y=0, s=1, rot=0, band=True, names=True, body='#3f6fb0'):
    b = rect(-85, -38, 160, 76, body, 8) + rect(28, -38, 47, 76, '#e8a13a', 8) + rect(75, -13, 13, 26, STEEL, 3) + rect(-85, -38, 9, 76, STEEL, 3)
    if band: b += rect(-91, -6, 186, 13, BAND, 6)
    if names: b += lab(52, -12, '+', 34, '#fff') + lab(-54, -12, '−', 34, '#fff')
    return g(b, x, y, s, rot)
def coil(x1, x2, y, n, a, col, w):
    d = f'M{x1},{y}'; st = (x2 - x1) / n
    for k in range(n): X = x1 + k * st; d += f' C{X + st * .1:.1f},{y - a * 2} {X + st * 1.1:.1f},{y - a * 2} {X + st * .75:.1f},{y} S{X + st * .5:.1f},{y + a * .5} {X + st:.1f},{y}'
    return stroke(d, w, col)
def glass(look, r=42):  # bulb seen from the side, middle of the glass at 0,0
    b = ''
    if look == 'lit':
        b += f'<circle r="{r + 24}" fill="#ffe27a" opacity=".55"/>' + ''.join(stroke(f'M{(r + 32) * math.cos(a):.1f},{(r + 32) * math.sin(a):.1f} L{(r + 50) * math.cos(a):.1f},{(r + 50) * math.sin(a):.1f}', 6, '#e8a317') for a in [math.pi * k / 6 for k in range(5, 14)])
    b += rect(-15, r - 6, 30, 34, STEEL, 3) + stroke(f'M-15,{r + 5} L15,{r + 9} M-15,{r + 15} L15,{r + 19}', 2.5, '#7b8294') + circ(0, 0, r, {'lit': '#fff3b0', 'dark': '#dfe6ee', 'ask': '#ffffff'}[look])
    if look == 'ask': return b + lab(0, 17, '?', 50, '#7a4fc0')
    return b + stroke(f'M-8,{r - 3} L-14,-2 M8,{r - 3} L14,-2', 3, SEAT) + coil(-14, 14, -2, 4, 6, '#e8781a' if look == 'lit' else '#7b8294', 3)
def holder(x=0, y=0, look='dark', loose=False, s=1):  # screws at (-66, 0) and (66, 0)
    b = (g(glass(look), 5 if loose else 0, -104 if loose else -90, 1, 9 if loose else 0)) + rect(-26, -34, 52, 36, SEAT, 5) + rect(-88, 0, 176, 26, WOOD, 6)
    b += ''.join(circ(k * 66, 0, 11, STEEL) + stroke(f'M{k * 66 - 6},0 L{k * 66 + 6},0', 3, SEAT) for k in (-1, 1))
    return g(b, x, y, s)
H = -215
def loop(look='lit', kind='straight', x=400, y=500, s=1, way=False, band=True, names=True, body='#3f6fb0', W=185, used=False):
    """battery at 0,0 with the bump on the right, bulb above. kind says how the wires lie."""
    sr, sl, pR, pL = (78, H), (-78, H), (92, 0), (-90, 0); R = [pR, (W, 0), (W, H), sr]; L = [pL, (-W, 0), (-W, H), sl]; w1 = w2 = None
    if kind == 'coil':
        red = wire([pR, (W, 0), (W, -52)], RED, ends=False) + bare(pR, (W, 0)) + wire([(W, -166), (W, H), sr], RED, ends=False) + bare(sr, (W, H))
        pen = g(rect(-85, -7, 150, 14, '#f2c14e', 2) + poly([(65, -7), (88, 0), (65, 7)], '#f6dfb8'), W, -110, 1, -90)
        sp = ''.join(stroke(f'M{W},{-52 - 38 * k} C{W + 46},{-46 - 38 * k} {W + 46},{-84 - 38 * k} {W - 4},{-80 - 38 * k} ', c, k2) for c, k2 in ((16, INK), (9.5, RED)) for k in range(3))
        bk = ''.join(stroke(f'M{W - 4},{-80 - 38 * k} C{W - 40},{-78 - 38 * k} {W - 40},{-88 - 38 * k} {W},{-90 - 38 * k}', c, k2) for c, k2 in ((16, INK), (9.5, RED)) for k in range(3))
        w1 = bk + pen + sp + red; w2 = wire(L, BLK)
    elif kind == 'cross':
        w1 = wire([pR, (W, 0), (W, -62), (-W, -150), (-W, H), sl], RED); w2 = wire([pL, (-W, 0), (-W, -62), (W, -150), (W, H), sr], BLK)
    elif kind == 'knot':
        k = f'M-90,0 L-160,0 Q-185,0 -185,-26 L-185,-70 C-185,-130 -240,-140 -240,-105 C-240,-70 -150,-80 -150,-112 C-150,-145 -185,-120 -185,-160 L-185,{H + 26} Q-185,{H} -160,{H} L-78,{H}'
        w2 = wire(L, BLK, d=k); w1 = wire(R, RED)
    elif kind in ('same', 'swap'):
        w1 = wire([sr, (W, H), (W, 72), (-122, 72), (-122, 11), (-91, 11)], RED)
        w2 = wire([(-91, -11), (-W, -11), (-W, H), sl], BLK) if kind == 'same' else wire([sl, (-W, H), (-W, 104), (132, 104), (132, 0), pR], BLK)
    elif kind in ('off', 'near'):
        w1 = wire(R, RED); w2 = wire([(-128, 0) if kind == 'near' else (-134, -42), (-W, 0 if kind == 'near' else -42), (-W, H), sl], BLK, 20)
    elif kind == 'plastic':
        w1 = wire(R, RED); w2 = wire([(-88, 64), (-88, 20), (-88, -24), (-W, -24), (-W, H), sl], BLK, 12, ends=False) + bare((-88, 72), (-88, 30), 26) + bare(sl, (-W, H))
    elif kind == 'one': w1, w2 = wire(R, RED), ''
    elif kind == 'none': w1 = w2 = ''
    elif kind == 'long':
        w1 = wire([pR, (W, 0), (W + 60, -40), (W - 30, -90), (W + 70, -130), (W, -180), (W, H), sr], RED); w2 = wire(L, BLK)
    else: w1, w2 = wire(R, RED), wire(L, BLK)
    b = w2 + w1 + bat(0, 0, 1, 0, band, names, body) + holder(0, H, look, kind == 'loose')
    if kind == 'same': b = w1 + w2 + bat(0, 0, 1, 0, band, names, body) + holder(0, H, look)
    if kind == 'paper': b += g(rect(-9, -26, 18, 52, '#fff', 2), -92, 0)
    if kind == 'loose': b += stroke(f'M-70,{H - 100} A80,40 0 0 1 60,{H - 168}', 7, '#7a4fc0') + arrow(52, H - 172, 66, H - 164, 7, '#7a4fc0', 18)
    if way: q = -1 if way == 'rev' else 1; b += arrow(W + 34, -40, W + 34, -175) + arrow(-W - 34, -175, -W - 34, -40) if q > 0 else arrow(W + 34, -175, W + 34, -40) + arrow(-W - 34, -40, -W - 34, -175)
    return g(b, x, y, s)
def finger(x, y, rot=0, s=1):  # the fingertip is at x, y and the hand below it
    return g(rect(-34, 62, 84, 74, SKIN, 26) + rect(-13, 0, 27, 92, SKIN, 13) + rect(-7, 5, 15, 17, '#f0d2bd', 7) + stroke('M14,78 L14,96', 4, INK) + rect(-28, 128, 72, 60, '#3aa08f', 8), x, y, s, rot)
def table(y=430, f='#e9c48f'): return f'<rect x="-10" y="{y}" width="820" height="{620 - y}" fill="{f}"/>' + stroke(f'M0,{y} L800,{y}', 4, INK)
def person(x, y, shirt, hair='short', s=1, face=True, skin=SKIN, sari=False):  # middle of the head at x, y
    b = path('M-64,150 Q-64,62 0,62 Q64,62 64,150 Z', shirt) + (path('M-50,80 Q10,100 60,150 L20,150 Q-20,110 -60,110 Z', '#f2c14e') if sari else '')
    if hair == 'plait': b += el(-46, 40, 12, 40, '#2a2330') + el(46, 40, 12, 40, '#2a2330')
    if hair == 'bun': b += circ(34, -44, 20, '#2a2330')
    if hair == 'grey': b += circ(34, -40, 20, '#d5d5dc')
    c = '#d5d5dc' if hair == 'grey' else '#2a2330'
    b += rect(-14, 36, 28, 34, skin, 6) + circ(0, 0, 48, skin) + path('M-48,-2 Q-50,-54 0,-54 Q50,-54 48,-2 Q30,-30 0,-30 Q-30,-30 -48,-2 Z', c)
    if face: b += dot(-16, 2, 5) + dot(16, 2, 5) + stroke('M-14,20 Q0,32 14,20', 4, INK)
    return g(b, x, y, s)
# ---------- things
def pencil(x, y, rot=0, s=1, c='#f2c14e'): return g(rect(-80, -9, 130, 18, c, 2) + poly([(50, -9), (82, 0), (50, 9)], '#f6dfb8') + poly([(72, -3), (82, 0), (72, 3)], INK) + rect(-94, -9, 16, 18, '#e98a9a', 3), x, y, s, rot)
def pencils(x, y): return pencil(x, y - 26, 8, .8, '#e04a3a') + pencil(x, y, 8, .8, '#3f6fb0') + pencil(x, y + 26, 8, .8, '#1f9d55')
def paper(x, y, w, h, body='', rot=0): return g(rect(-w / 2, -h / 2, w, h, '#fff', 4) + body, x, y, 1, rot)
def rband(x, y): return f'<ellipse cx="{x}" cy="{y}" rx="70" ry="26" fill="none" stroke="{INK}" stroke-width="15"/><ellipse cx="{x}" cy="{y}" rx="70" ry="26" fill="none" stroke="{BAND}" stroke-width="8"/>'
def loosewire(x, y, col, L=180): return wire([(x, y), (x + L * .3, y - 26), (x + L * .65, y + 26), (x + L, y)], col, 34)
def glassm(x, y, r, body=''): return g(rect(-14, r, 28, 120, '#8a5a3a', 10), x, y, 1, -38) + circ(x, y, r + 12, '#8f95a3') + circ(x, y, r, '#eaf6fb') + body
def plug(x, y, pins=2, f='#4a4f63', s=1):
    b = ''.join(rect(k, -74, 12, 44, '#d9b24a', 3) for k in ((-30, 18) if pins == 2 else (-34, 22))) + (rect(-10, -96, 20, 62, '#d9b24a', 4) if pins == 3 else '')
    return g(b + rect(-52, -34, 104, 78, f, 16) + stroke('M0,44 Q0,100 40,112', 12, INK), x, y, s)
def remote(x, y, rot=0, s=1): return g(rect(-50, -130, 100, 260, '#3a3f52', 18) + circ(0, -96, 13, RED) + ''.join(circ(-24 + 24 * i, -50 + 32 * j, 8, '#e6e9ef') for i in range(3) for j in range(4)), x, y, s, rot)
def tape(x, y): return circ(x, y, 46, '#f0d79a') + circ(x, y, 24, '#fff6e0')
def scissors(x, y): return stroke(f'M{x - 40},{y - 70} L{x + 18},{y + 24} M{x + 40},{y - 70} L{x - 18},{y + 24}', 13, INK) + stroke(f'M{x - 40},{y - 70} L{x + 18},{y + 24} M{x + 40},{y - 70} L{x - 18},{y + 24}', 7, STEEL) + ''.join(f'<circle cx="{x + k}" cy="{y + 46}" r="22" fill="none" stroke="{c}" stroke-width="{w}"/>' for k in (-26, 26) for c, w in ((INK, 15), ('#3aa08f', 8)))
def tube(x, y, h=230, w=96, cut=False): return rect(x - w / 2, y, w, h, '#fff', 6) + ('' if cut else ''.join(rect(x - w / 2, y + h * k / 6, w, h / 6, RED, 2) for k in (0, 2, 4)))
def cup(x, y, h=110, s=1): return g(path(f'M-44,0 L44,0 L34,{h} L-34,{h} Z', '#fdf1d0') + stroke('M-46,0 L46,0', 9, INK), x, y, s)
def foil(x, y, w, h, rot=0): return g(rect(-w / 2, -h / 2, w, h, '#dfe5ea', 3) + stroke(f'M{-w * .4},{-h * .2} L{-w * .1},{h * .25} M{w * .1},{-h * .3} L{w * .35},{h * .2}', 2.5, '#aab4bf'), x, y, 1, rot)
def foilway(pts): d = rnd(pts, 10); return stroke(d, 20, INK) + stroke(d, 13, '#dfe5ea') + stroke(d, 2, '#aab4bf')
def cross(x, y, r=50): return stroke(f'M{x - r},{y - r} L{x + r},{y + r} M{x + r},{y - r} L{x - r},{y + r}', 16, '#fff6e0') + stroke(f'M{x - r},{y - r} L{x + r},{y + r} M{x + r},{y - r} L{x - r},{y + r}', 10, '#d21f1f')
def bubble(x, y, w, s, tx, size=28): return path(f'M{x - w / 2 + 16},{y - 34} H{x + w / 2 - 16} Q{x + w / 2},{y - 34} {x + w / 2},{y - 18} V{y + 14} Q{x + w / 2},{y + 30} {x + w / 2 - 16},{y + 30} H{tx + 16} L{tx - 6},{y + 62} L{tx - 14},{y + 30} H{x - w / 2 + 16} Q{x - w / 2},{y + 30} {x - w / 2},{y + 14} V{y - 18} Q{x - w / 2},{y - 34} {x - w / 2 + 16},{y - 34} Z', '#fff') + lab(x, y + 8, s, size)
def clay(x, y, c, s=1): return g(path('M-22,40 Q-26,-6 0,-10 Q26,-6 22,40 Z', c) + circ(0, -24, 16, SKIN) + poly([(-12, -36), (0, -58), (12, -36)], '#f2c14e'), x, y, s)
def cow(x, y, s=1): return g(el(0, 0, 44, 24, '#fff') + rect(-32, 14, 9, 28, '#fff', 3) + rect(22, 14, 9, 28, '#fff', 3) + circ(-46, -18, 16, '#fff') + stroke('M-56,-32 L-62,-46 M-38,-32 L-34,-46', 4, INK) + rect(-14, -20, 30, 18, '#e8a13a', 3) + dot(-50, -20, 3), x, y, s)
def temple(x, y, lit, s=1, inside=''): return g(poly([(-90, -90), (0, -190), (90, -90)], '#c4553d') + circ(0, -196, 11, '#f2c14e') + rect(-100, -94, 200, 20, '#e8a13a', 4) + rect(-76, -74, 152, 84, '#ffe89a' if lit else '#3a3040', 2) + inside + rect(-88, -74, 24, 84, '#c4553d', 3) + rect(64, -74, 24, 84, '#c4553d', 3) + rect(-110, 8, 220, 22, '#c4553d', 4), x, y, s)
# ---------- the big bulb: glass middle at 0,-150, tip at 0,112
def bigbulb(x, y, s=1, lit=False, way=False, show=True):
    b = (f'<circle cy="-150" r="165" fill="#ffe27a" opacity=".5"/>' if lit else '') + circ(0, -150, 132, '#fff3b0' if lit else '#e6edf3') + path('M-62,-36 L62,-36 L58,62 L-58,62 Z', STEEL) + stroke('M-60,-12 L60,-2 M-59,14 L59,24 M-58,40 L58,50', 4, '#8b93a3') + path('M-46,62 L46,62 L26,92 L-26,92 Z', '#2b2f3d') + el(0, 100, 22, 12, '#8f95a3')
    if show:
        b += stroke('M-58,20 L-30,-10 L-30,-60 L-46,-170', 13, INK) + stroke('M-58,20 L-30,-10 L-30,-60 L-46,-170', 7, '#aeb6c4') + stroke('M0,92 L30,20 L30,-60 L46,-170', 13, INK) + stroke('M0,92 L30,20 L30,-60 L46,-170', 7, '#aeb6c4')
        if lit: b += coil(-46, 46, -170, 7, 14, '#ffb020', 13)
        b += coil(-46, 46, -170, 7, 14, '#e8651a' if lit else INK, 5)
    if way: b += arrow(0, 168, 0, 120) + arrow(64, 0, 78, -120) + arrow(34, -222, -34, -222) + arrow(-78, -120, -64, 0) + arrow(-70, 20, -130, 20)
    return g(b, x, y, s)
def bits(x1, x2, ys, step, r=8, seed=2):
    R = random.Random(seed); return ''.join(dot(round(x + R.uniform(-8, 8), 1), round(y + R.uniform(-4, 4), 1), r, GREEN) for y in ys for x in range(x1, x2, step))
def slab(x, y, w, h): return rect(x, y, w, h, '#f0b27a', 4)
# ========== opening, summary, flashcards
save('hook', table(470) + bat(400, 384, 1, -90, band=False) + g(glass('dark', 50), 400, 214, 1) + finger(446, 206, -62, .9) + lab(400, 104, '?', 56, '#7a4fc0'))
KITPIC = table(330) + bat(230, 410, 1, 0, band=False) + holder(560, 408) + loosewire(110, 530, RED, 220) + loosewire(440, 530, BLK, 220)
save('intro', KITPIC + note(140, 300, 'flat end, −', 148, 384, 28) + note(330, 300, 'bump, +', 312, 398, 28) + lab(560, 250, 'bulb in a holder'))
save('summary', table(300) + loop('lit', 'coil', 400, 520, 1))
save('term.0', loop('lit', 'straight', 400, 470, 1.05, way=True) + lab(400, 355, 'circuit', 36, GREEN))
save('term.1', bat(390, 300, 2.5, 0, band=False) + note(640, 130, 'plus', 600, 272, 34) + note(140, 130, 'minus', 176, 230, 34))
save('term.2', g(bigbulb(0, 0, 1, show=True), 330, 360, 1.15) + note(560, 150, 'glass', 460, 170, 34, 'start') + note(560, 390, 'metal side', 398, 390, 34, 'start') + note(560, 500, 'tip', 350, 476, 34, 'start'))
save('term.3', g(bigbulb(0, 0, 1, True), 360, 490, 1.5) + note(690, 110, 'filament', 428, 228, 36))
save('term.4', wire([(90, 330), (250, 200), (520, 400), (710, 270)], RED, 90) + note(400, 130, 'plastic', 330, 262, 34) + note(150, 470, 'bare metal', 98, 342, 34) + note(650, 440, 'bare metal', 704, 284, 34))
save('term.5', g(bat(0, 0, 2.3), 250, 320) + wire([(462, 320), (620, 320), (740, 230)], RED) + f'<circle cx="468" cy="320" r="58" fill="none" stroke="{GREEN}" stroke-width="7"/>' + lab(500, 200, 'metal touches metal', 32, GREEN))
save('term.6', loop('dark', 'off', 400, 480, 1.05) + f'<circle cx="290" cy="460" r="44" fill="none" stroke="#7a4fc0" stroke-width="6"/>' + lab(300, 565, 'gap', 36, '#7a4fc0'))
# ========== cards
save('expl.0.1', rect(40, 170, 720, 260, RED, 14) + rect(40, 205, 720, 190, '#f0b27a', 0) + bits(70, 750, (232, 268, 304, 340, 372), 54, 9) + ''.join(arrow(150 + 200 * k, 475, 270 + 200 * k, 475) for k in range(3)) + lab(400, 140, 'inside a wire, drawn much bigger', 32) + lab(400, 535, 'when a battery pushes, they all move along', 30, GREEN))
save('expl.1.0', loop('dark', 'one', 400, 490, 1.1) + lab(185, 400, 'no way back', 30, '#7a4fc0'))
save('expl.1.1', loop('lit', 'straight', 400, 490, 1.1, way=True) + lab(400, 585, 'start at the bump, +', 30, GREEN))
save('expl.1.2', loop('dark', 'off', 400, 490, 1.1) + f'<circle cx="284" cy="468" r="46" fill="none" stroke="#7a4fc0" stroke-width="6"/>' + lab(284, 570, 'gap', 34, '#7a4fc0'))
save('expl.2.0', loop('lit', 'straight', 205, 430, .82) + loop('dark', 'same', 595, 430, .82) + lab(205, 560, 'one on each end', 30, GREEN) + lab(595, 560, 'both on the flat end', 30, '#b3261e') + stroke('M400,70 L400,560', 4, '#c9b99a'))
save('expl.2.1', table(510) + bat(330, 424, 1, -90, band=False) + g(glass('dark', 50), 330, 254, 1) + note(140, 250, 'touches', 316, 334, 30) + dashed([(372, 300), (520, 300), (520, 540), (360, 540), (334, 516)], '#7a4fc0', 7) + lab(560, 400, 'missing:', 30, '#7a4fc0', 'start') + lab(560, 438, 'a way back', 30, '#7a4fc0', 'start'))
save('expl.3.0', g(bigbulb(0, 0, 1, show=False), 340, 330, 1.6) + note(600, 330, 'metal side', 428, 340, 32, 'start') + note(600, 430, 'not metal', 386, 450, 32, 'start') + note(600, 530, 'tip', 372, 492, 32, 'start'))
save('expl.3.1', g(bigbulb(0, 0, 1, True, way=True), 400, 420, 1.0) + lab(400, 66, 'filament', 32) + lab(440, 592, 'in at the tip', 28, GREEN, 'start') + lab(255, 448, 'out at the side', 28, GREEN, 'end'))
HC = rect(140, 430, 520, 120, WOOD, 12) + g(bigbulb(0, 0, 1), 400, 340, .92) + path('M196,452 L196,392 L346,392 L346,372', 'none', 16, '#8a5a1e') + stroke('M196,452 L196,392 L346,392 L346,372', 8, '#f2c14e') + stroke('M604,452 L604,496 L400,496 L400,452', 16, '#8a5a1e') + stroke('M604,452 L604,496 L400,496 L400,452', 8, '#f2c14e') + circ(196, 440, 20, STEEL) + circ(604, 440, 20, STEEL)
save('expl.3.2', HC + lab(120, 360, 'to the side', 30, INK) + lab(675, 360, 'to the tip', 30, INK) + lab(196, 530, 'screw', 26) + lab(604, 530, 'screw', 26))
def tipz(x, gap): return path(f'M{x - 80},{160 - gap} L{x + 80},{160 - gap} L{x + 70},{300 - gap} L{x - 70},{300 - gap} Z', STEEL) + path(f'M{x - 55},{300 - gap} L{x + 55},{300 - gap} L{x + 32},{345 - gap} L{x - 32},{345 - gap} Z', '#2b2f3d') + el(x, 358 - gap, 28, 15, '#8f95a3') + rect(x - 120, 374, 240, 20, '#f2c14e', 4)
save('expl.3.3', tipz(210, 0) + tipz(590, 46) + lab(210, 460, 'screwed in', 32, GREEN) + lab(590, 460, 'loose', 32, '#b3261e') + arrow(690, 300, 626, 342, 5, '#7a4fc0', 16) + lab(720, 292, 'gap', 32, '#7a4fc0') + lab(210, 510, 'the tip touches the strip', 26) + lab(590, 510, 'the tip hangs above it', 26) + stroke('M400,90 L400,540', 4, '#c9b99a'))
save('expl.4.0', rect(60, 120, 680, 150, '#f0b27a', 6) + bits(90, 730, (146, 180, 214, 246), 64, 9) + arrow(330, 306, 460, 306) + lab(400, 96, 'thick wire: easy to get through, stays cool', 28) + f'<rect x="40" y="410" width="720" height="58" rx="28" fill="#ffd27a"/>' + rect(60, 424, 680, 30, '#ff8a3a', 6) + bits(74, 735, (439,), 23, 8, 5) + arrow(330, 506, 460, 506) + lab(400, 388, 'very thin wire: hard to get through, gets hot', 28, '#b3261e'))
save('expl.4.1', f'<rect width="800" height="600" fill="#2a2744"/>' + g(bigbulb(0, 0, 1, True), 400, 640, 2.3))
save('expl.5.0', ''.join(loop('lit', k, x, y, .56) + lab(x, y + 48, n, 28) for k, n, x, y in (('straight', 'straight', 200, 250), ('coil', 'coiled', 600, 250), ('cross', 'crossed', 200, 540), ('knot', 'knotted', 610, 540))))
save('expl.5.1', rect(70, 130, 420, 130, '#8fb9a0', 10) + rect(70, 156, 420, 78, '#8fd0f0', 0) + el(490, 195, 26, 65, '#8fb9a0') + el(490, 195, 15, 39, '#8fd0f0') + lab(250, 105, 'water pipe', 30) + note(640, 150, 'a hole with water', 492, 190, 27) + rect(70, 380, 420, 130, RED, 10) + rect(70, 406, 420, 78, '#e39a5a', 0) + el(490, 445, 26, 65, RED) + el(490, 445, 15, 39, '#e39a5a') + lab(250, 355, 'wire', 30) + note(640, 390, 'metal', 492, 440, 27) + note(640, 560, 'plastic', 490, 502, 27))
def mini(x, y): return rect(x, y, 17, 32, '#3f6fb0', 2).replace('class="o"', f'stroke="{INK}" stroke-width="2"') + f'<rect x="{x + 1}" y="{y + 1}" width="15" height="9" fill="#e8a13a"/>'
save('expl.6.0', bat(130, 300, 1, 0, band=False) + lab(130, 400, '1.5 volts', 32) + lab(130, 436, 'our battery', 26) + ''.join(mini(300 + 27 * (i % 17), 100 + 42 * (i // 17)) for i in range(153)) + lab(530, 530, '230 volts', 32, '#b3261e') + lab(530, 566, 'wall socket, like 153 batteries', 26))
save('expl.6.1', g(f'<ellipse rx="150" ry="90" fill="#ffb09a" opacity=".7"/>' + wire([(92, 0), (190, 0), (190, -130), (-190, -130), (-190, 0), (-90, 0)], '#ff5a2a') + bat(0, 0), 400, 370, 1.35) + ''.join(stroke(f'M{x},150 q12,-16 0,-32 t0,-32', 6, '#e0702a') for x in (290, 400, 510)) + cross(400, 375, 120))
save('expl.7.0', rect(60, 250, 680, 90, '#f0b27a', 6) + dot(120, 295, 20, GREEN) + f'<circle cx="360" cy="295" r="20" fill="none" stroke="{GREEN}" stroke-width="5" stroke-dasharray="6 6"/>' + arrow(150, 295, 330, 295, 6) + lab(240, 220, 'one grain of rice long', 28) + el(240, 400, 118, 30, '#fff') + lab(240, 480, 'a grain of rice', 28) + circ(600, 130, 66, '#fff') + stroke('M600,130 L600,84', 6, INK) + lab(600, 234, 'one minute', 28) + lab(560, 480, 'all drawn much too big', 26))
def ringpts(n, cx, cy, hw, r): # points around a shape with two straight sides and two half circles
    per = 4 * hw + 2 * math.pi * r; o = []
    for k in range(n):
        t = per * k / n
        if t < 2 * hw: o.append((cx - hw + t, cy - r))
        elif t < 2 * hw + math.pi * r: a = -math.pi / 2 + (t - 2 * hw) / r; o.append((cx + hw + r * math.cos(a), cy + r * math.sin(a)))
        elif t < 4 * hw + math.pi * r: o.append((cx + hw - (t - 2 * hw - math.pi * r), cy + r))
        else: a = math.pi / 2 + (t - 4 * hw - math.pi * r) / r; o.append((cx - hw + r * math.cos(a), cy + r * math.sin(a)))
    return o
CP = ringpts(34, 400, 170, 200, 62)
save('expl.7.1', circ(200, 170, 50, STEEL) + circ(600, 170, 50, STEEL) + ''.join(line([a, b], 9, f'stroke="{INK}"') for a, b in zip(CP, CP[1:] + CP[:1])) + ''.join(circ(round(x, 1), round(y, 1), 7, '#e8a13a') for x, y in CP) + arrow(340, 82, 460, 82) + lab(400, 182, 'bicycle chain', 28) + f'<rect x="138" y="348" width="524" height="190" rx="95" fill="none" stroke="{INK}" stroke-width="38"/><rect x="138" y="348" width="524" height="190" rx="95" fill="none" stroke="#f0b27a" stroke-width="30"/>' + ''.join(dot(round(x, 1), round(y, 1), 8, GREEN) for x, y in ringpts(44, 400, 443, 167, 95)) + arrow(340, 310, 460, 310) + lab(400, 452, 'ring of wire', 28))
# ========== flow.*: the things you need
save('flow.a1', KITPIC + rband(400, 250) + paper(150, 180, 170, 210, '', -6) + pencils(640, 130))
save('flow.a2', table(330) + holder(180, 270, 'dark', s=1) + glassm(420, 170, 70) + paper(660, 180, 170, 220) + pencil(660, 190, -30, .9) + bat(180, 440) + loosewire(320, 430, RED, 200) + loosewire(560, 500, BLK, 200))
save('flow.a3', table(330) + bat(150, 420, 1, 0, band=False) + g(glass('dark', 50), 150, 180) + plug(350, 190, 2, '#f4f4f6') + plug(540, 200, 3) + plug(700, 190, 2, '#a86a4a') + lab(350, 86, 'charger', 26) + lab(540, 86, 'mixie', 26) + lab(700, 86, 'lamp', 26) + paper(440, 470, 170, 180, '', 4) + pencil(620, 470, -20))
save('flow.e1', KITPIC + rband(400, 250) + paper(150, 160, 170, 200, '', -6) + pencil(640, 130, 10))
save('flow.e2', table(330) + bat(200, 410) + holder(430, 408) + loosewire(100, 530, RED, 200) + loosewire(360, 530, BLK, 200) + remote(680, 420, 8, .95) + paper(170, 170, 170, 200, '', -6) + pencil(400, 160, 12))
save('flow.p1', table(330) + tube(110, 90, 220) + cup(260, 170) + holder(430, 290) + bat(160, 440) + loosewire(330, 430, RED, 230) + loosewire(330, 520, BLK, 230) + tape(660, 250) + scissors(700, 440) + pencils(640, 120))
save('flow.c1', table(330) + bat(180, 420) + holder(430, 410) + foil(200, 190, 260, 180, -4) + paper(480, 180, 200, 120, '', 3).replace('#fff', '#c9a06a') + tape(690, 180) + rband(660, 430))
save('flow.g1', loop('lit', 'straight', 300, 480, .95) + ''.join(g(rect(-60, -80, 120, 160, c, 10), 640 + 10 * k, 300 - 8 * k) for k, c in enumerate(('#dcd0f2', '#cbbbe8', '#b9a5de'))) + lab(660, 296, 'fault', 30))
save('flow.g2', paper(300, 320, 420, 470, loop('ask', 'straight', 0, 150, .85), -3) + pencil(560, 470, -40, 1.2) + g(rect(-60, -80, 120, 160, '#b9a5de', 10), 660, 200))
# ========== steps
save('setup.a1.0', table(330) + bat(230, 410) + holder(560, 408) + loosewire(110, 530, RED, 220) + loosewire(440, 530, BLK, 220) + note(140, 300, 'flat end, −', 146, 384) + note(330, 300, 'bump, +', 312, 398) + note(400, 220, 'two screws', 494, 400) + note(400, 220, 'two screws', 622, 398) + note(390, 585, 'bare metal', 328, 530, 26))
NEV = g(wire([(92, 0), (150, 0), (150, -75), (-150, -75), (-150, 0), (-90, 0)], RED) + bat(), 0, 0)
save('setup.a1.1', bat(200, 250) + holder(560, 250, 'ask') + loosewire(90, 370, RED, 200) + loosewire(460, 370, BLK, 200) + stroke('M40,425 L760,425', 3, '#c9b99a') + g(NEV, 330, 545, .8) + cross(330, 515, 46) + lab(640, 500, 'never', 32, '#b3261e') + lab(640, 538, 'like this', 32, '#b3261e'))
save('setup.a1.2', loop('lit', 'straight', 380, 400, 1, way=True) + finger(476, 412, -24, .9))
DRAW = paper(360, 310, 520, 480, loop('lit', 'straight', 0, 150, .95, way=True, band=False), -2)
save('setup.a1.3', table(0) + DRAW + pencil(690, 430, -70, 1.1, '#e04a3a') + pencil(740, 400, -70, 1.1, GREEN))
save('setup.a2.0', g(rect(-14, 0, 28, 200, '#8a5a3a', 10), 540, 400, 1, -40) + circ(390, 270, 222, '#8f95a3') + circ(390, 270, 205, '#eaf6fb') + g(bigbulb(0, 0, 1), 390, 360, .92) + finger(300, 420, 68, 1.1) + note(690, 90, 'filament', 400, 200, 30) + note(690, 300, 'stiff wire', 432, 262, 30))
save('setup.a2.1', loop('ask', 'straight', 400, 480, 1.05) + ''.join(stroke(f'M{400 + 62 * math.cos(a):.0f},{160 + 62 * math.sin(a):.0f} L{400 + 88 * math.cos(a):.0f},{160 + 88 * math.sin(a):.0f}', 6, '#e8a317') for a in [math.pi * k / 6 for k in range(5, 14)]))
save('setup.a2.2', paper(400, 310, 700, 540) + g(bigbulb(0, 0, 1), 330, 370, 1.15) + ''.join(stroke(f'M{x1},{y1} L560,{y2}', 3, INK) + dot(x1, y1, 5) + rect(560, y2 - 24, 160, 48, '#fff', 6) for x1, y1, y2 in ((455, 160, 120), (345, 174, 205), (372, 250, 300), (398, 370, 400), (350, 486, 500))))
save('setup.a3.0', bat(220, 320, 1.7, 0, band=False) + g(bigbulb(0, 0, 1), 590, 380, .95) + lab(400, 80, 'Where can electricity go in or out?', 32) + lab(220, 480, '?', 60, '#7a4fc0') + lab(700, 480, '?', 60, '#7a4fc0'))
save('setup.a3.1', table(440) + person(180, 210, '#3f6fb0', 'bun', 1.3) + person(640, 300, '#e8a13a', 'short', 1) + plug(360, 330, 2, '#f4f4f6', 1.1) + plug(500, 330, 3, SEAT, 1.1) + stroke('M250,360 L305,346', 26, INK) + stroke('M250,360 L305,346', 18, SKIN) + lab(360, 560, 'charger', 28) + lab(500, 560, 'mixie', 28))
def grid(x, y, cols, rows, h): return ''.join(stroke(f'M{x},{y + h * r} L{x + sum(cols)},{y + h * r}', 3, INK) for r in range(rows + 1)) + ''.join(stroke(f'M{x + sum(cols[:k])},{y} L{x + sum(cols[:k])},{y + h * rows}', 3, INK) for k in range(len(cols) + 1))
save('setup.a3.2', paper(400, 310, 680, 500) + grid(100, 100, [280, 320], 6, 70) + lab(240, 146, 'Thing', 30) + lab(540, 146, 'How many metal parts', 28) + ''.join(lab(240, 146 + 70 * (k + 1), t, 30) for k, t in enumerate(('battery', 'bulb', 'charger', 'mixie', 'lamp'))))
save('setup.e1.0', loop('lit', 'straight', 400, 490, 1.1))
TS = ('1 straight', '2 coiled', '3 crossed', '4 knot', '5 both on flat end', '6 bulb loose')
def results(first): return paper(400, 305, 740, 520) + grid(50, 70, [300, 170, 230], 7, 66) + lab(200, 114, 'Test', 28) + lab(435, 114, 'My guess', 28) + lab(635, 114, 'What happened', 28) + ''.join(lab(66, 114 + 66 * (k + 1), t, 28, a='start') for k, t in enumerate(TS)) + (lab(635, 180, 'L', 34, GREEN) if first else '')
save('setup.e1.1', results(True))
save('setup.e1.2', loop('ask', 'coil', 380, 490, 1.1))
save('setup.e1.3', loop('ask', 'cross', 205, 440, .85) + loop('ask', 'knot', 610, 440, .85) + lab(205, 550, 'crossed', 32) + lab(600, 550, 'a loose knot', 32))
save('setup.e1.4', loop('ask', 'same', 205, 420, .85) + loop('ask', 'loose', 600, 420, .85) + lab(205, 550, 'both on the flat end', 30) + lab(600, 550, 'bulb turned out a little', 30))
save('setup.e1.5', results(True) + pencil(700, 540, -30))
save('setup.e2.0', loop('lit', 'straight', 400, 490, 1.1, way=True))
save('setup.e2.1', loop('ask', 'swap', 400, 440, 1.05, way='rev'))
save('setup.e2.2', rect(130, 70, 540, 470, '#3a3f52', 30) + rect(200, 110, 400, 390, '#20232f', 10) + g(bat(0, 0, 1, band=False), 300, 310, 1.35, -90) + g(bat(0, 0, 1, band=False), 500, 310, 1.35, -90) + lab(226, 180, '+', 40, '#fff') + lab(226, 470, '−', 40, '#fff') + lab(574, 180, '−', 40, '#fff') + lab(574, 470, '+', 40, '#fff') + note(690, 575, 'turned the wrong way', 520, 420, 28, 'end').replace('x1="698"', 'x1="560"').replace('y1="566"', 'y1="550"'))
save('setup.e2.3', bat(290, 170, 1.15, 0, band=False) + bat(500, 170, 1.15, 0, band=False) + arrow(250, 90, 340, 90) + arrow(460, 90, 550, 90) + lab(400, 270, 'both push the same way', 32, GREEN) + bat(290, 420, 1.15, 0, band=False) + bat(504, 420, 1.15, 180, band=False, names=False) + lab(444, 408, '+', 38, '#fff') + lab(566, 408, '−', 38, '#fff') + arrow(250, 340, 340, 340) + arrow(550, 340, 460, 340, 8, '#b3261e') + lab(400, 520, 'they push against each other', 32, '#b3261e'))
# ---------- games
CARDS = ''.join(g(rect(-52, -70, 104, 140, c, 10), 690 + 9 * k, 470 - 7 * k) for k, c in enumerate(('#dcd0f2', '#cbbbe8', '#b9a5de'))) + lab(708, 464, 'fault', 26)
save('setup.g1.0', table(330) + person(150, 190, '#d9609a', 'plait', 1.25, face=False) + el(150, 184, 58, 58, '#2a2330') + person(640, 170, '#3f6fb0', 'short', 1.2) + loop('ask', 'straight', 400, 540, .85) + finger(450, 240, 50, .7) + CARDS + lab(150, 60, 'detective', 28) + lab(640, 60, 'breaker', 28))
save('setup.g1.1', loop('dark', 'near', 340, 500, 1.05) + finger(150, 380, 20, .9) + bubble(600, 90, 330, 'Where is the gap?', 560) + CARDS)
save('setup.g2.0', table(0) + paper(330, 310, 480, 500, loop('ask', 'long', -30, 160, .9, band=False), -2) + pencil(620, 470, -50, 1.2) + g(rect(-60, -80, 120, 160, '#b9a5de', 10), 690, 180) + lab(690, 190, 'card', 30))
save('setup.g2.1', table(0) + paper(360, 360, 440, 440, loop('ask', 'long', -30, 160, .82, band=False), -2) + finger(470, 520, -20, .8) + bubble(130, 70, 170, 'Light?', 130) + bubble(660, 70, 170, 'Dark?', 660))
for k, (kind, look) in enumerate((('loose', 'dark'), ('plastic', 'dark'), ('same', 'dark'), ('near', 'dark'), ('tired', 'dark'), ('paper', 'dark'), ('swap', 'lit'), ('straight', 'lit'))):
    save(f'card.{k}', loop(look, kind, 400, 490 if kind != 'swap' else 460, 1.1, body='#9aa0ab' if kind == 'tired' else '#3f6fb0') + (lab(400, 575, 'used up', 32) if kind == 'tired' else ''))
# ---------- project, challenge
LT = lambda look: cup(400, 190, 60, 1.35) + g(glass(look, 34), 400, 130, 1)
save('setup.p1.0', table(540) + tube(400, 262, 280, 118) + LT('dark') + wire([(385, 538), (385, 560), (350, 576)], RED, 12) + wire([(415, 538), (415, 560), (450, 576)], BLK, 12) + note(610, 130, 'bulb', 436, 130, 30, 'start') + note(610, 230, 'paper cup', 452, 220, 30, 'start') + note(610, 400, 'paper tube', 462, 390, 30, 'start'))
save('setup.p1.1', rect(300, 220, 200, 350, '#fffdf5', 8) + holder(400, 190, 'lit') + wire([(466, 190), (480, 240), (440, 300), (474, 352), (474, 384), (412, 384)], RED, 20) + wire([(334, 190), (320, 240), (350, 320), (326, 420), (326, 560), (388, 560)], BLK, 20) + bat(400, 474, .88, -90) + note(580, 300, 'tube, cut open', 500, 300, 28, 'start') + note(600, 395, 'bump', 412, 400, 28, 'start') + note(600, 560, 'flat end', 404, 556, 28, 'start'))
save('setup.p1.2', f'<rect width="800" height="600" fill="#232347"/>' + f'<circle cx="400" cy="150" r="130" fill="#ffe27a" opacity=".25"/>' + table(530, '#4a4468') + tube(400, 262, 270, 118) + LT('lit'))
save('setup.c1.0', paper(210, 300, 340, 440, loop('ask', 'none', 0, 130, .78, band=False) + ''.join(dashed(p, INK, 6) for p in ([(74, 130), (140, 130), (140, -38), (64, -38)], [(-74, 130), (-140, 130), (-140, -38), (-64, -38)])), -2) + paper(590, 300, 340, 440, g(bat(0, 0, 1, band=False), -70, 130, .7, -90) + g(holder(0, 0, 'ask'), 60, 130, .78) + dashed([(-70, 66), (-70, 20), (150, 20), (150, 130), (114, 130)], INK, 6) + dashed([(-70, 192), (-70, 205), (10, 205), (10, 150)], INK, 6), 2) + lab(210, 560, 'idea 1', 30) + lab(590, 560, 'idea 2', 30))
save('setup.c1.1', ''.join(foil(400, y, 640, h) + (dashed([(90, y), (710, y)], '#7a4fc0', 4) if h > 20 else '') for y, h in ((120, 130), (258, 66), (352, 34), (424, 18), (486, 11))) + lab(400, 560, 'fold along the line, four times', 30))
save('setup.c1.2', rect(150, 130, 500, 440, '#d9b585', 8) + foilway([(492, 490), (590, 490), (590, 280), (466, 280)]) + foilway([(308, 490), (210, 490), (210, 280), (334, 280)]) + bat(400, 490) + holder(400, 280, 'lit') + ''.join(g(rect(-34, -13, 68, 26, '#fff3b8', 3), x, 390) for x in (210, 590)))
# ---------- worksheets, story, roots, spotted
save('ws.ws-core', loop('ask', 'straight', 400, 490, 1.1)); save('ws.ws-stretch', loop('ask', 'knot', 410, 490, 1.1)); save('ws.ws-challenge', loop('ask', 'long', 380, 490, 1.1))
save('story.2', table(330) + g(wire([(92, 0), (185, 0), (185, H), (78, H)], RED) + wire([(-78, H), (-185, H), (-220, -120), (-250, -90)], BLK) + bat() + holder(0, H), 400, 520) + lab(128, 400, '?', 56, '#7a4fc0'))
save('story.3', person(130, 190, '#d9609a', 'plait', 1.15) + person(300, 235, '#1f9d55', 'short', .9) + person(680, 160, '#7a4fc0', 'bun', 1.3, sari=True) + table(340) + loop('lit', 'straight', 480, 560, .8) + finger(366, 480, 60, .65))
STEPS = rect(-10, 410, 820, 200, '#fff', 0) + stroke('M0,410 L800,410', 5, RED)
save('story.4', STEPS + wire([(141, 320), (70, 320), (70, 480), (770, 480), (770, 310), (720, 310)], BLK, 60) + wire([(330, 320), (372, 320)], RED) + coil(365, 525, 320, 6, 24, INK, 19) + coil(365, 525, 320, 6, 24, RED, 12) + wire([(518, 320), (562, 320)], RED) + g(bat(), 236, 320) + temple(640, 380, True, 1, circ(0, -34, 20, '#ffd84a')) + cow(300, 490) + cow(440, 490) + cow(580, 490) + lab(445, 250, 'red wire, coiled', 28) + lab(230, 565, 'black wire, in a loop behind the cows', 28, INK, 'start') + lab(640, 160, 'still shining', 28))
save('story.5', STEPS + g(wire([(-91, 11), (-130, 11), (-130, 80), (150, 80), (150, -20), (300, -20)], RED) + wire([(-91, -11), (-150, -11), (-150, -80), (290, -80)], BLK) + bat(), 260, 330, 1.25) + temple(640, 380, False, 1) + cow(560, 510, .9) + cow(690, 510, .9) + lab(190, 530, 'both on the flat end', 30))
save('roots.0', person(210, 200, '#1f9d55', 'short', 1.5, face=False) + stroke('M180,200 q12,10 24,0 M222,200 q12,10 24,0 M196,232 q16,12 32,0', 5, INK) + path('M90,425 Q210,330 330,425 Q340,500 210,500 Q80,500 90,425 Z', '#3f6fb0') + stroke('M285,370 L345,330', 30, INK) + stroke('M285,370 L345,330', 22, SKIN) + f'<circle cx="362" cy="296" r="22" fill="none" stroke="{INK}" stroke-width="18"/><circle cx="362" cy="296" r="22" fill="none" stroke="{SKIN}" stroke-width="10"/>' + loop('lit', 'knot', 620, 470, .8))
NIGHT = f'<rect width="800" height="600" fill="#232347"/>'
def lights(pts): return stroke(rnd(pts, 40), 5, '#7be0a0') + stroke(rnd([(x, y + 9) for x, y in pts], 40), 5, '#7be0a0') + ''.join(circ(round(a[0] + (b[0] - a[0]) * t), round(a[1] + (b[1] - a[1]) * t + 14), 11, c) for a, b in zip(pts, pts[1:]) for t, c in ((.2, '#ffd84a'), (.5, '#ff8a7a'), (.8, '#8fd0ff')))
save('spot.0', NIGHT + rect(60, 200, 680, 130, '#fff', 0) + rect(20, 330, 760, 130, '#fff', 0) + rect(-10, 460, 820, 150, '#fff', 0) + ''.join(clay(140 + 130 * k, 160, c) + clay(90 + 155 * k, 290, d_) for k, (c, d_) in enumerate((('#e04a3a', '#3f6fb0'), ('#1f9d55', '#e8a13a'), ('#7a4fc0', '#d9609a'), ('#e8a13a', '#1f9d55'), ('#3f6fb0', '#e04a3a')))) + lights([(60, 350), (230, 400), (400, 350), (570, 400), (740, 350)]))
save('spot.1', NIGHT + table(530, '#4a4468') + poly([(140, 530), (140, 260), (400, 90), (660, 260), (660, 530)], '#b0442f') + rect(310, 330, 180, 200, '#ffe89a', 4) + ''.join(dot(x, y, 7, c) for c, L in (('#ffd84a', [(140 + 26 * k, 260 - 17 * k) for k in range(11)] + [(660 - 26 * k, 260 - 17 * k) for k in range(10)]), ('#8fd0ff', [(170 + 23 * k, 290) for k in range(21)]), ('#ffd84a', [(165 + 26 * i, 330 + 32 * j) for i in range(5) for j in range(6)] + [(530 + 26 * i, 330 + 32 * j) for i in range(5) for j in range(6)])) for x, y in L))
save('spot.2', NIGHT + table(540, '#4a4468') + rect(170, 330, 460, 40, WOOD, 4) + rect(190, 370, 420, 110, '#8a5a3a', 4) + circ(260, 500, 46, SEAT) + circ(540, 500, 46, SEAT) + ''.join(el(230 + 42 * k, 310, 30, 14, '#f6d33c', -18) for k in range(4)) + ''.join(circ(440 + 40 * k, 306, 21, '#9ccf6a') for k in range(4)) + rect(616, 90, 12, 250, SEAT, 2) + f'<circle cx="600" cy="120" r="80" fill="#ffe27a" opacity=".35"/>' + circ(600, 110, 26, '#fff3b0') + stroke('M628,130 L650,200 L650,420 L560,420', 6, RED) + stroke('M628,142 L664,210 L664,440 L560,440', 6, '#8fd0ff') + rect(420, 394, 140, 66, '#3f6fb0', 6) + lab(490, 437, 'battery', 28, '#fff'))
save('spot.3', NIGHT + table(500, '#4a4468') + path('M210,440 L210,190 Q210,150 260,150 L560,150 Q600,150 620,220 L650,340 L650,440 Z', '#1f9d55') + rect(250, 190, 140, 130, '#cfe6f5', 6) + rect(420, 190, 150, 130, '#cfe6f5', 6) + circ(290, 460, 44, SEAT) + circ(590, 460, 44, SEAT) + poly([(660, 380), (800, 320), (800, 470)], '#ffe27a') + circ(646, 380, 22, '#fff3b0') + rect(290, 350, 130, 56, '#3f6fb0', 5) + lab(355, 388, 'battery', 26, '#fff') + stroke('M420,372 L626,372', 6, RED) + stroke('M420,390 L626,390', 6, INK))

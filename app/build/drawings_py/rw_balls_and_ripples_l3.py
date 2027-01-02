"""The pictures of sci.the-very-small.balls-and-ripples.L3: cards, steps, flashcards and the things needed.
python3 app/build/drawings_py/rw_balls_and_ripples_l3.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Ripple fields and dot patterns are worked out from the wave sums, not sketched."""
import base64, io, math, os, random, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, line, poly, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
from people_scene import person
O = sys.argv[1]
RED, BLUE, WATER, DEEP, SKIN, WOOD, STEEL, YEL, WALL, NIGHT = '#d9482f', '#2f6fb5', '#8ccbee', '#5aa9da', '#b9794f', '#c9a06a', '#c3cad6', '#f5c33b', '#5d6377', '#14152e'
def save(key, body, foot=None, title=None):
    open(f'{O}/{key}.svg', 'w').write(wrap((big(400, 48, title, 30) if title else '') + body + (big(400, 578, foot, 25, TEAL) if foot else '')))
def t(x, y, s, size=26, col=INK, a='middle'): return big(x, y, s, size, col, a)
def arrow(x1, y1, x2, y2, w=5, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda q: (round(x2 - 17 * math.cos(a + q), 1), round(y2 - 17 * math.sin(a + q), 1)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def two(x1, x2, y, s, size=25, dy=-12): return arrow((x1 + x2) / 2, y, x1, y, 3) + arrow((x1 + x2) / 2, y, x2, y, 3) + t((x1 + x2) / 2, y + dy, s, size)
def crv(f, x0, x1, col=INK, w=7, n=240): return path(' '.join(f'{"L" if i else "M"}{x0 + (x1 - x0) * i / n:.1f},{f(x0 + (x1 - x0) * i / n):.1f}' for i in range(n + 1)), w=w, col=col)
def rope(y, bumps, x0=60, x1=740, col='#a8683a', w=9): return crv(lambda x: y - sum(a * math.exp(-((x - c) / s) ** 2) for c, a, s in bumps), x0, x1, INK, w + 5) + crv(lambda x: y - sum(a * math.exp(-((x - c) / s) ** 2) for c, a, s in bumps), x0, x1, col, w)
def ribbon(x, y): return poly([(x - 9, y - 12), (x + 9, y - 12), (x + 9, y + 12), (x - 9, y + 12)], RED) + poly([(x - 4, y + 12), (x - 18, y + 42), (x, y + 32), (x + 16, y + 42), (x + 4, y + 12)], RED)
def rings(x, y, rs, col='#fff', w=5, a0=0, a1=360):
    b = ''
    for r in rs:
        if a1 - a0 >= 360: b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/>'
        else:
            p = lambda d: f'{x + r * math.cos(math.radians(d)):.1f},{y + r * math.sin(math.radians(d)):.1f}'
            b += f'<path d="M{p(a0)} A{r},{r} 0 {int(a1 - a0 > 180)} 1 {p(a1)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return b
def head(x, y, rot=0, c='#e07a3f', s=1): return g(el(0, 0, 40, 19, c) + circ(0, 0, 19, '#2b2230') + poly([(-5, -18), (5, -18), (0, -27)], SKIN), x, y, s, rot)  # a person from above; the nose shows which way they look
def marble(x, y, c=RED, r=24): return circ(x, y, r, c) + f'<circle cx="{x - r * .35}" cy="{y - r * .35}" r="{r * .22}" fill="#fff" opacity=".8"/>'
def ghost(x, y, r=24): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED}" opacity=".25"/>'
def finger(x, y, rot=0, s=1): return g(path('M-15,0 Q-15,-16 0,-16 Q15,-16 15,0 L15,110 L-15,110Z', SKIN) + path('M-8,-2 Q-8,-12 0,-12 Q8,-12 8,-2 Z', '#e8b596', 2.5), x, y, s, rot)  # tip up
def leaf(x, y, s=1, rot=0): return g(path('M-34,0 Q-10,-20 34,0 Q-10,20 -34,0Z', '#5fae4a') + line([(-34, 0), (26, 0)], 2.5), x, y, s, rot)
def tray(x, y, w, h, water=WATER): return rect(x, y, w, h, STEEL, 34) + rect(x + 18, y + 18, w - 36, h - 36, water, 22)
def torch(x, y, rot=0, s=1): return g(rect(-70, -17, 90, 34, '#3b4260', 8) + poly([(20, -17), (48, -30), (48, 30), (20, 17)], '#3b4260') + rect(46, -30, 10, 60, YEL, 3) + rect(-34, -8, 22, 12, RED, 4), x, y, s, rot)
def pencil(x, y, rot=-35, s=1, c=YEL): return g(rect(-60, -9, 100, 18, c, 2) + rect(-74, -9, 14, 18, '#f0a0a0', 3) + poly([(40, -9), (64, 0), (40, 9)], '#f3dcb5') + poly([(56, -3), (64, 0), (56, 3)], INK), x, y, s, rot)
def hand(x, y, s=1): return g(path('M-46,-60 L-46,-10 Q-46,26 -20,30 L-20,48 Q-12,58 -4,48 L-4,34 L4,34 L4,54 Q12,64 20,54 L20,30 Q40,24 40,-6 L40,-60Z', SKIN), x, y, s)  # from above, fingers down
def grain(x, y, rot=20, s=1): return el(x, y, 11 * s, 5 * s, '#fffdf2', rot)
def books(x, y, n=4, w=130): return ''.join(rect(x + (k % 2) * 6, y - (k + 1) * 30, w, 30, [RED, BLUE, '#5fae4a', YEL][k % 4], 5) for k in range(n))
def page(x, y, w, h): return rect(x, y, w, h, '#fffefa', 6)
def png(a, x, y, w, h):
    f = io.BytesIO(); Image.fromarray(a.astype('uint8')).save(f, 'PNG'); return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" href="data:image/png;base64,{base64.b64encode(f.getvalue()).decode()}"/>'
def mix(v, lo, mid, hi):
    v = np.clip(v, -1, 1)[..., None]; lo, mid, hi = (np.array(c, float) for c in (lo, mid, hi)); return np.where(v > 0, mid + (hi - mid) * v, mid + (lo - mid) * -v)
def field(w, h, src, lam, wallx=None, r0=0):  # ripples from points, as a picture; left of the wall straight ripples
    X, Y = np.meshgrid(np.arange(w), np.arange(h)); v = sum(np.cos(2 * np.pi * np.hypot(X - a, Y - b) / lam) * (.55 + .45 * np.exp(-np.hypot(X - a, Y - b) / 300)) for a, b in src) / len(src)
    if wallx is not None: v = np.where(X < wallx, .9 * np.cos(2 * np.pi * (X - wallx) / lam), v)
    return mix(v * 1.15, (38, 108, 168), (120, 190, 230), (250, 253, 255))
def strong(h, src, x, lam):  # how busy it is at each height of the far edge
    Y = np.arange(h); return np.abs(sum(np.exp(2j * np.pi * np.hypot(x - a, Y - b) / lam) for a, b in src) / len(src)) ** 2
def screen_bar(x, y, w, h, I): return png(np.repeat((np.array([20, 21, 46]) + (np.array([255, 205, 60]) - np.array([20, 21, 46])) * I[:, None])[:, None, :], 4, 1), x, y, w, h)
def hits(n, W, H, kind, seed=4, m=8):  # dots as electrons land: stripes (cos2 under a hump) or one wide patch
    R = random.Random(seed); out = []
    while len(out) < n:
        u = R.uniform(-1, 1); p = math.exp(-(u / .62) ** 2) * (math.cos(math.pi * u * 3.5) ** 2 if kind == 's' else 1)
        if R.random() < p: out.append((W / 2 + u * (W / 2 - m), R.uniform(m, H - m)))
    return out
def dots(x, y, W, H, n, kind='s', r=3, seed=4): return rect(x, y, W, H, NIGHT, 6) + ''.join(f'<circle cx="{x + a:.1f}" cy="{y + b:.1f}" r="{r}" fill="#fff"/>' for a, b in hits(n, W, H, kind, seed))

_n = [0]
def clip(b, x, y, w, h): _n[0] += 1; return f'<clipPath id="k{_n[0]}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#k{_n[0]})">{b}</g>'
# ---------- the opening and the cards
b = ''
for x in (20, 410): b += rect(x, 70, 370, 440, '#f4e4c4', 14)
b += rings(205, 290, (55, 95, 135, 172), BLUE, 5) + head(205, 290, 0, YEL) + ''.join(head(a, c, r) for a, c, r in ((75, 135, 135), (335, 135, 225), (75, 445, 45), (335, 445, -45)))
b += head(480, 440, 45, YEL) + dashed([(510, 410), (690, 185)], RED, 5) + marble(600, 298, RED, 17) + head(715, 155, 225) + head(480, 135, 135) + head(715, 445, -45)
save('hook', b + t(205, 545, 'a clap') + t(595, 545, 'a ball'), title='The same room, seen from above')
save('expl.0.0', rect(0, 90, 800, 420, '#eadcc0', 0) + crv(lambda x: 400 - 190 * ((x - 70) / 640) ** 1.3 if x > 70 else 400, 70, 640, '#fff', 12) + ''.join(ghost(x, 400 - 190 * ((x - 70) / 640) ** 1.3) for x in (150, 290, 430)) + marble(640, 400 - 190 * (570 / 640) ** 1.3, RED, 30) + t(640, 160, 'the marble now', 28) + t(430, 470, 'where it was before', 28) + t(100, 360, 'start', 26))
R = random.Random(7); sp = [(300, 220), (430, 190), (520, 270), (370, 300), (260, 320), (480, 380), (560, 350), (390, 400), (300, 410), (450, 290)]
save('expl.1.0', circ(400, 300, 235, STEEL) + circ(400, 300, 195, '#e6eaf0') + ''.join(grain(x, y, R.uniform(0, 180), 1.5) + t(x + 2, y - 21, str(k + 1), 24) for k, (x, y) in enumerate(sp)))
b = rect(150, 30, 500, 500, '#c9b48c', 0) + rect(175, 55, 450, 450, '#d9c7a2', 0) + rect(200, 80, 400, 400, DEEP, 0) + rings(400, 280, (40, 80, 120, 160), '#fff', 6) + circ(400, 280, 9, '#fff') + leaf(505, 215, 1)
for a, c in ((0, -1), (0, 1), (-1, 0), (1, 0)): b += arrow(400 + a * 25, 280 + c * 25, 400 + a * 185, 280 + c * 185, 6)
save('expl.2.0', b + t(80, 290, 'steps') + t(720, 290, 'steps') + t(400, 560, 'the splash is in the middle, the leaf floats on the way', 25, TEAL))
b = ''
for k, c in enumerate((190, 400, 610)):
    y = 165 + k * 165; f = lambda x: y - 52 * math.exp(-((x - c) / 48) ** 2)
    b += path(f'M40,{y + 50} ' + ' '.join(f'L{x},{f(x):.1f}' for x in range(40, 761, 6)) + f' L760,{y + 50}Z', WATER) + leaf(400, f(400) - 8) + arrow(c + 62, y - 30, c + 122, y - 30, 5) + t(75, y - 30, str(k + 1), 30)
save('expl.2.1', dashed([(400, 75), (400, 560)], RED, 4) + b + t(405, 55, 'the place of the leaf', 26))
save('expl.3.0', rect(0, 0, 800, 600, DEEP, 0) + ''.join(rings(x, 290, (r,), '#fff', w) + circ(x, 290, 6, '#fff') + t(x, 520, s, 27) for x, r, w, s in ((90, 42, 20, 'small ring'), (275, 88, 9.5, 'bigger'), (595, 180, 4.6, 'biggest'))))
save('expl.3.1', rect(0, 340, 800, 180, '#eadcc0', 0) + line([(0, 340), (800, 340)]) + ''.join(marble(x, 302, RED, 38) + t(x, 410, s, 27) for x, s in ((90, 'start'), (290, '1 metre'), (700, '3 metres'))) + arrow(140, 250, 240, 250) + arrow(345, 250, 640, 250))
b = ''
for y, a, c, s in ((130, 200, 600, 'before'), (300, 372, 428, 'they touch'), (470, 200, 600, 'afterwards')):
    b += line([(60, y + 32), (740, y + 32)], 4) + marble(a, y, RED, 30) + marble(c, y, BLUE, 30) + t(400, y - 52, s, 27)
b += arrow(245, 130, 325, 130) + arrow(555, 130, 475, 130) + arrow(155, 470, 75, 470) + arrow(645, 470, 725, 470)
save('expl.4.0', b)
b = rope(230, [(190, 110, 52), (610, 50, 36)]) + arrow(260, 150, 350, 150) + arrow(555, 190, 465, 190) + t(400, 60, 'before they meet', 28) + t(190, 285, 'yours', 27) + t(610, 285, "your friend's", 27)
b += rope(490, [(610, 110, 52), (190, 50, 36)]) + arrow(680, 410, 755, 410) + arrow(135, 450, 60, 450) + t(400, 350, 'after they have met', 28) + t(610, 545, 'yours', 27) + t(190, 545, "your friend's", 27)
save('expl.4.1', b)
def three(key, s, mid, ms):
    b = ''
    for y, bm, lab in ((170, [(190, 70, 42), (610, 70 * s, 42)], 'before'), (350, [(400, 70, 42), (400, 70 * s, 42)], 'when they meet'), (500, [(190, 70 * s, 42), (610, 70, 42)], 'afterwards')):
        b += dashed([(60, y), (740, y)], '#9aa3b5', 3) + rope(y, bm) + t(400, {170: 130, 350: 395, 500: 470}[y], lab, 27)
    lo = lambda y, up: y - 88 if up else y + 103
    b += t(190, lo(170, 1), '10 cm up', 25) + t(610, lo(170, s > 0), '10 cm up' if s > 0 else '10 cm down', 25) + arrow(250, 140, 310, 140) + arrow(550, 140 if s > 0 else 205, 490, 140 if s > 0 else 205)
    b += mid
    b += arrow(130, 470 if s > 0 else 535, 70, 470 if s > 0 else 535) + arrow(670, 470, 730, 470)
    save(key, b)
three('expl.5.0', 1, t(560, 260, '20 cm up', 27, RED), 0)
three('expl.5.1', -1, t(400, 325, 'straight for a moment', 27, RED), 0)
f = lambda x: 300 - 90 * math.sin(2 * math.pi * (x - 40) / 360)
b = path('M0,520 ' + ' '.join(f'L{x},{f(x):.1f}' for x in range(0, 801, 6)) + ' L800,520Z', WATER) + dashed([(0, 300), (800, 300)], INK, 4)
save('expl.5.2', b + t(130, 185, 'crest', 32, RED) + t(490, 185, 'crest', 32, RED) + t(310, 435, 'trough', 32, BLUE) + t(670, 435, 'trough', 32, BLUE) + dot(130, 210, 8, RED) + dot(490, 210, 8, RED) + dot(310, 390, 8, BLUE) + dot(670, 390, 8, BLUE), title='Water from the side')
def col(x0, ph, name, res):
    s = lambda y, a, p, c, w: crv(lambda x: y - a * math.sin(2 * math.pi * (x - x0) / 105 + p), x0, x0 + 315, c, w)
    return rect(x0 - 20, 75, 355, 455, '#fff', 14) + t(x0 + 157, 115, name, 29) + s(175, 30, 0, BLUE, 6) + s(265, 30, ph, RED, 6) + line([(x0, 320), (x0 + 315, 320)], 3) + (s(412, 60, 0, INK, 8) if not ph else line([(x0, 412), (x0 + 315, 412)], 8)) + t(x0 + 157, 512, res, 26)
save('expl.6.0', col(40, 0, 'a busy place', 'the water jumps') + col(445, math.pi, 'a calm place', 'the water stays flat'))
S2 = [(330, 400), (470, 400)]; lam = 140 * 4 / 6
b = png(field(700, 430, [(280, 330), (420, 330)], lam), 50, 70, 700, 430) + rect(50, 70, 700, 430, 'none', 4)
save('expl.6.1', b + finger(330, 405, 0, .95) + finger(470, 405, 0, .95) + t(400, 50, 'busy', 28) + arrow(400, 58, 400, 92, 4) + t(195, 50, 'calm', 28) + arrow(225, 58, 276, 98, 4) + t(605, 50, 'calm', 28) + arrow(575, 58, 524, 98, 4))
L = 72
b = crv(lambda x: 110 - 34 * math.sin(2 * math.pi * x / 38), 40, 760, BLUE, 4, 900) + crv(lambda x: 230 - 34 * math.sin(2 * math.pi * x / 42.2), 40, 760, RED, 4, 900)
b += crv(lambda x: 410 - 42 * (math.sin(2 * math.pi * x / 38) + math.sin(2 * math.pi * x / 42.2)), 40, 760, INK, 5, 1400) + line([(40, 290), (760, 290)], 3)
save('expl.7.0', b + t(400, 60, 'string 1', 25, BLUE) + t(400, 180, 'string 2', 25, RED) + ''.join(t(x, 540, s, 28) for x, s in ((105, 'loud'), (200, 'quiet'), (390, 'loud'), (585, 'quiet'), (725, 'loud'))))
s = lambda y, a, c, w, p=0: crv(lambda x: y - a * math.sin(2 * math.pi * x / 120 + p), 300, 760, c, w)
save('expl.7.1', t(150, 138, 'the noise', 27) + s(130, 46, BLUE, 7) + t(150, 275, 'what the', 27) + t(150, 307, 'headphones play', 27) + s(285, 46, RED, 7, math.pi) + line([(40, 375), (760, 375)], 3) + t(150, 468, 'what you hear', 27) + s(460, 5, INK, 7))
def house(extra=''):  # a room at the left, a passage at the right, the door between them
    return rect(30, 60, 740, 470, '#f4e4c4', 6) + extra + rect(385, 60, 26, 165, WALL, 2) + rect(385, 345, 26, 185, WALL, 2)
snd = rings(150, 285, (60, 100, 140, 180, 220), BLUE, 5, -38, 38) + rings(398, 285, (45, 85, 125, 165, 205), BLUE, 5, -82, 82)
save('expl.8.0', house(snd) + head(120, 285, 90, YEL) + head(470, 470, -45) + t(185, 110, 'the room', 27) + t(600, 110, 'outside', 27) + t(85, 350, 'friend', 26) + t(540, 510, 'you', 27))
def gapwall(x, y0, y1, a, c): return rect(x, y0, 22, a - y0, WALL, 2) + rect(x, c, 22, y1 - c, WALL, 2)
b = rect(40, 30, 720, 300, WATER, 8) + ''.join(line([(x, 45), (x, 315)], 6, 'stroke="#fff"') for x in (80, 130, 180, 230, 280)) + gapwall(320, 30, 330, 155, 205) + clip(rings(331, 180, (55, 105, 155, 205, 255, 305, 355, 405), '#fff', 5, -74, 74), 343, 32, 415, 296)
b += rect(40, 360, 720, 180, '#eadcc0', 8) + gapwall(320, 360, 540, 425, 475) + dashed([(120, 450), (700, 450)], RED, 5) + marble(110, 450, RED, 20) + ghost(450, 450, 20) + arrow(640, 450, 715, 450, 6, RED)
save('expl.8.1', b + t(560, 575, 'a marble', 26) + t(175, 575, 'the wall has a gap', 26))
def sidecard(y, slits=(330, 470), x0=150, x1=650, w=34):
    e = [x0] + [v for c in slits for v in (c - w / 2, c + w / 2)] + [x1]; return ''.join(rect(e[k], y, e[k + 1] - e[k], 14, '#dcb877', 2) for k in range(0, len(e), 2))
def heap(x, y, s=1): return ''.join(grain(x + dx * s, y - dy * s, r, .9) for dx, dy, r in ((-36, 5, 10), (-16, 5, -20), (4, 5, 15), (24, 5, 0), (42, 5, 30), (-26, 15, 30), (-6, 15, 0), (14, 15, -15), (32, 15, 10), (-14, 25, 0), (6, 25, 20), (20, 25, -10), (-2, 35, 0)))
b = sidecard(235) + rect(130, 490, 540, 20, STEEL, 8) + ''.join(heap(x, 486) + dashed([(x, 262), (x, 440)], '#8a8fa3', 4) + grain(x, 330, 80, .9) + grain(x + 3, 395, 60, .9) for x in (330, 470))
b += ''.join(grain(x, y, x * 7 % 180) for x, y in ((180, 228), (215, 226), (262, 228), (292, 227), (372, 228), (402, 226), (432, 228), (512, 227), (560, 228), (610, 226), (200, 120), (270, 150), (335, 110), (400, 145), (470, 115), (540, 150), (600, 120))) + g(hand(0, 0, .9), 400, 75, 1)
save('expl.9.0', b + t(85, 250, 'card', 27) + t(80, 505, 'plate', 27) + t(330, 550, 'heap', 27) + t(470, 550, 'heap', 27))
WY = [(150, 165), (150, 275)]
def twogap(key, src, closed=None):
    W_, H_, lm = 560, 440, 42; I = strong(H_, src, 560, lm)
    if len(src) == 1: I = np.exp(-((np.arange(H_) - src[0][1]) / 130) ** 2)
    b = png(field(W_, H_, src, lm, 150), 60, 60, W_, H_) + rect(60, 60, W_, H_, 'none', 4) + screen_bar(640, 60, 44, H_, I) + rect(640, 60, 44, H_, 'none', 4)
    ys = [60] + [v for c in (165, 275) if (150, c) in src for v in (60 + c - 13, 60 + c + 13)] + [500]
    b += ''.join(rect(199, ys[k], 22, ys[k + 1] - ys[k], WALL, 2) for k in range(0, len(ys), 2))
    save(key, b + t(210, 540, 'wall', 27) + t(662, 540, 'far side', 27) + t(210, 45, 'two gaps' if len(src) == 2 else 'one gap', 27))
twogap('expl.9.1', WY); twogap('expl.9.2', WY[:1])
Y = np.arange(400); I = np.where(np.abs(Y - 200) < 75, np.cos(np.pi * (Y - 200) / 30) ** 2 * .85, 1)
b = poly([(0, 260), (95, 290), (95, 310), (0, 340)], '#ffe9a0') + rect(95, 100, 20, 190, WALL, 2) + rect(95, 310, 20, 190, WALL, 2) + poly([(115, 292), (650, 100), (650, 500), (115, 308)], '#ffe9a0') + poly([(330, 276), (650, 225), (650, 375), (330, 324)], '#e3d3a4') + rect(312, 268, 20, 64, '#dcb877', 2) + screen_bar(650, 100, 46, 400, I) + rect(650, 100, 46, 400, 'none', 2)
b += ''.join(arrow(x1, y1, 640, y2, 4, c) for x1, y1, y2, c in ((336, 268, 292, BLUE), (336, 332, 308, RED)))
save('expl.10.0', b + t(105, 80, 'tiny hole', 27) + t(300, 150, 'strip of card', 27) + line([(315, 165), (321, 262)], 3) + t(673, 80, 'wall', 27) + t(46, 390, 'Sun', 27) + t(480, 545, 'light bends into the shadow from both sides', 25) + line([(500, 515), (500, 340)], 3))
ph = [(150, 70), (60, 190), (185, 250), (95, 110), (200, 160), (40, 300), (120, 330), (160, 200)]
save('expl.11.0', ''.join(rect(x, 110, 235, 370, NIGHT, 8) + ''.join(circ(x + a, 110 + c, 7, '#fff') for a, c in ph[:n]) + t(x + 117, 525, s, 27) for x, n, s in ((20, 1, '1 dot'), (282, 3, '3 dots'), (545, 8, '8 dots'))))
b = rect(40, 260, 120, 80, '#8f97ab', 10) + rect(160, 285, 26, 30, '#8f97ab', 3) + dashed([(190, 300), (395, 300)], '#8a8fa3', 4) + circ(290, 300, 11, BLUE) + ''.join(rect(400, y, 22, h, WALL, 2) for y, h in ((90, 165), (281, 38), (345, 165))) + rect(690, 90, 22, 420, NIGHT, 2) + circ(690, 215, 9, '#fff')
save('expl.12.0', b + t(110, 385, 'sends electrons', 25) + t(290, 272, 'one electron', 25) + t(411, 70, 'two gaps', 26) + t(701, 70, 'screen', 26) + t(590, 222, 'one dot', 26) + arrow(640, 213, 676, 214, 4))
save('expl.12.1', dots(100, 70, 600, 430, 20, 's', 5, 11), 'after 20 electrons')
save('expl.12.2', ''.join(dots(x, 90, 245, 390, n, 's', r, 11) + t(x + 122, 530, s, 27) for x, n, r, s in ((15, 200, 2.4, '200 dots'), (278, 1000, 2, '1,000 dots'), (541, 6000, 1.15, '6,000 dots'))))
dk = .5 + .5 / 7  # the first dark strip right of the middle
save('expl.13.0', ''.join(dots(x, 130, 360, 350, 2600, k, 1.6, 5) + t(x + 180, 530, s, 27) + arrow(x + 360 / 2 + 172 / 7, 65, x + 360 / 2 + 172 / 7, 125, 6, RED) for x, k, s in ((25, 's', 'both gaps open'), (415, 'p', 'one gap closed'))))
b = rect(30, 260, 100, 80, '#8f97ab', 10) + dashed([(135, 300), (285, 300)], '#8a8fa3', 4) + circ(215, 300, 11, BLUE) + ''.join(rect(290, y, 22, h, WALL, 2) for y, h in ((90, 165), (281, 38), (345, 165))) + rect(322, 205, 62, 50, YEL, 6) + circ(353, 230, 13, NIGHT)
save('expl.14.0', b + t(325, 190, 'detector', 27, INK, 'start') + t(301, 70, 'two gaps', 26) + dots(480, 90, 290, 400, 2200, 'p', 1.6, 8) + t(625, 535, 'the screen from the front', 25) + t(85, 385, 'electrons', 25))
b = t(400, 55, "an electron's crests, as far apart as atoms", 27) + ''.join(line([(x, 90), (x, 180)], 5, f'stroke="{BLUE}"') for x in range(80, 760, 80)) + ''.join(circ(x, 225, 26, '#a9d8a0') for x in range(80, 760, 80)) + t(400, 290, 'atoms in a crystal', 27)
b += line([(40, 320), (760, 320)], 3) + marble(130, 430, '#b23a2a', 58) + line([(95, 385), (150, 485)], 4, 'stroke="#fff"') + ''.join(f'<line x1="{x}" y1="380" x2="{x}" y2="480" stroke="{BLUE}" stroke-width="1.6"/>' for x in range(240, 740, 3)) + t(490, 530, "a cricket ball's crests, far too close to see", 27)
save('expl.15.0', b)
def clump(x, y, n, r, R_, c):
    q = random.Random(3); b = ''
    for k in range(n):
        d = R_ * math.sqrt((k + .5) / n); a = k * 2.39996; b += circ(round(x + d * math.cos(a), 1), round(y + d * math.sin(a), 1), r, c)
    return b
b = circ(80, 270, 9, BLUE) + clump(245, 270, 60, 9, 48, '#9aa3b5') + clump(465, 270, 260, 8, 92, '#d8b24a') + marble(690, 270, '#b23a2a', 78) + line([(640, 215), (730, 340)], 5, 'stroke="#fff"')
b += t(80, 420, 'electron', 25) + t(245, 420, '60 atoms', 25) + t(465, 420, '7,000 atoms', 25) + t(690, 420, 'cricket ball', 25)
for x in (80, 245, 465): b += rect(x - 55, 455, 110, 60, NIGHT, 4) + ''.join(f'<rect x="{x - 48 + k * 21}" y="458" width="10" height="54" fill="#fff"/>' for k in range(5))
save('expl.15.1', b + t(690, 510, '?', 64, RED), 'below each one: the stripes it has made')
wv = lambda x0, x1, y, p, c, a=24, l=110: crv(lambda x: y - a * math.sin(2 * math.pi * (x - x0) / l + p), x0, x1, c, 6)
b = rect(0, 380, 800, 160, '#cfe6ee', 0) + rect(0, 300, 800, 80, '#c9a6dd', 0) + line([(0, 300), (800, 300)]) + line([(0, 380), (800, 380)]) + t(110, 350, 'thin layer', 27) + t(90, 460, 'glass', 27)
b += line([(300, 90), (350, 300)], 7, f'stroke="{YEL}"') + arrow(350, 300, 395, 110, 7, BLUE) + line([(350, 300), (365, 380)], 7, f'stroke="{YEL}"') + line([(365, 380), (385, 300)], 7, f'stroke="{RED}"') + arrow(385, 300, 430, 110, 7, RED) + t(250, 75, 'light comes in', 25)
b += wv(500, 770, 90, 0, BLUE) + wv(500, 770, 160, math.pi, RED) + line([(500, 200), (770, 200)], 3) + line([(500, 235), (770, 235)], 7) + t(635, 278, 'they cancel', 27)
save('expl.18.0', b + t(560, 350, 'blue: from the top', 25, BLUE) + t(560, 420, 'red: from the bottom', 25, RED))
def virus(x, y, r): return ''.join(line([(x, y), (x + (r + 14) * math.cos(k * math.pi / 6), y + (r + 14) * math.sin(k * math.pi / 6))], 5) + dot(x + (r + 14) * math.cos(k * math.pi / 6), y + (r + 14) * math.sin(k * math.pi / 6), 6) for k in range(12)) + circ(x, y, r, '#e88a5a')
b = ''.join(line([(x, 80), (x, 250)], 7, f'stroke="{YEL}"') for x in (60, 400, 740)) + virus(230, 165, 26) + t(400, 50, 'crests of light', 28) + t(230, 240, 'virus', 26) + line([(30, 290), (770, 290)], 3)
b += ''.join(f'<line x1="{x}" y1="360" x2="{x}" y2="530" stroke="{BLUE}" stroke-width="1.8"/>' for x in range(60, 741, 5)) + virus(230, 440, 26) + t(400, 335, 'crests of electrons', 28)
save('expl.18.1', b, 'Really the crests of electrons are far closer still.')

# ---------- steps
tiles = rect(0, 90, 800, 430, '#eadcc0', 0) + ''.join(line([(x, 90), (x, 520)], 2, 'stroke="#d2bf98"') for x in range(100, 800, 150))
save('setup.e1.0', tiles + marble(150, 300, RED, 32) + marble(650, 300, BLUE, 32) + arrow(200, 300, 300, 300, 7) + arrow(600, 300, 500, 300, 7) + two(150, 650, 430, '40 centimetres', 29))
def holder(x, y, d, c): return circ(x, y - 150, 36, SKIN) + path(f'M{x - 36},{y - 158} A36,36 0 0 1 {x + 36},{y - 158} Q{x},{y - 176} {x - 36},{y - 158}Z', '#2b2230') + path(f'M{x - 34},{y - 110} L{x + 34},{y - 110} L{x + 44},{y + 90} L{x - 44},{y + 90}Z', c) + line([(x + d * 20, y - 80), (x + d * 78, y + 4)], 20, f'stroke="{SKIN}"') + rect(x - 26, y + 90, 18, 110, SKIN, 4) + rect(x + 8, y + 90, 18, 110, SKIN, 4)
sag = lambda x: 304 + 30 * (1 - ((x - 400) / 262) ** 2)
save('setup.e1.1', line([(0, 500), (800, 500)], 5) + crv(sag, 138, 662, INK, 14) + crv(sag, 138, 662, '#a8683a', 9) + holder(60, 300, 1, YEL) + holder(740, 300, -1, '#7fb4a0') + ribbon(400, 334) + t(400, 285, 'ribbon in the middle', 27) + t(400, 555, 'The rope is 3 to 4 metres long.', 26, TEAL))
def ends(key, s): save(key, rope(300, [(170, 95, 45), (630, 95 * s, 45)], 40, 760) + ribbon(400, 300) + arrow(240, 235, 330, 235, 6) + arrow(560, 235 if s > 0 else 365, 470, 235 if s > 0 else 365, 6) + t(170, 180, 'up', 30) + t(630, 180 if s > 0 else 435, 'up' if s > 0 else 'down', 30) + t(400, 420, 'ribbon', 27) + dot(40, 300, 16, SKIN) + dot(760, 300, 16, SKIN) + t(60, 350, 'hand', 25) + t(740, 265 if s < 0 else 350, 'hand', 25))
ends('setup.e1.2', 1); ends('setup.e1.3', -1)
towel = rect(110, 40, 620, 500, '#d9c6ee', 10) + ''.join(line([(110, y), (730, y)], 2, 'stroke="#b9a2d6"') for y in range(70, 540, 30))
save('setup.e1.4', towel + tray(140, 70, 560, 440) + poly([(120, 262), (640, 190), (640, 400), (120, 322)], '#fff7c9').replace('<polygon class="o"', '<polygon opacity=".45"') + torch(68, 292, 0, 1.1) + finger(365, 300) + finger(475, 300) + two(365, 475, 250, '10 cm', 26) + rect(590, 175, 34, 24, '#fff', 2) + t(600, 160, 'paper scrap', 25) + t(270, 140, 'a wide basin', 27))
def table(x, y, ws, hs, heads, rows, size=23):
    b = ''; yy = y
    for r, hh in enumerate(hs):
        xx = x
        for c, ww in enumerate(ws):
            b += rect(xx, yy, ww, hh, '#f7e2ae' if r == 0 else '#fffefa', 0)
            s = heads[c] if r == 0 else (rows[r - 1] if c == 0 else ''); p = s.split('|')
            b += ''.join(t(xx + ww / 2, yy + hh / 2 + 8 + (k - (len(p) - 1) / 2) * 27, q, size) for k, q in enumerate(p)); xx += ww
        yy += hh
    return b
save('setup.e1.5', table(20, 70, [190, 210, 200, 160], [84, 84, 84, 84, 84], ['what|travelled', 'where|they met', 'afterwards', 'ball or|ripple?'], ['marbles', 'rope:|up and up', 'rope:|up and down', 'water rings'], 25) + pencil(700, 540, -20))
lines = lambda y: line([(150, y), (650, y)], 3, 'stroke="#9aa3b5"')
def notes(key, heads): save(key, page(100, 40, 600, 510) + ''.join(t(150, y, h, 29, INK, 'start') + lines(y + 50) + lines(y + 92) for y, h in zip((110, 265, 420) if len(heads) == 3 else (140, 350), heads)) + pencil(660, 500, -40, 1.2))
notes('setup.e1.6', ['I thought that', 'I saw that', 'I think it was so because'])
bowl = circ(125, 285, 36, STEEL) + circ(125, 285, 24, '#e6eaf0') + line([(150, 240), (128, 262)], 8, 'stroke="#8f97ab"')
save('setup.a3.0', house() + bowl + head(165, 215, 220, YEL) + dashed([(520, 285), (520, 420)], RED, 5) + arrow(520, 400, 520, 425, 5, RED) + f'<g opacity=".4">{head(520, 285, -90)}</g>' + head(480, 470, -60) + t(185, 110, 'next room', 27) + t(600, 110, 'you are here', 27) + t(125, 360, 'the bowl', 26) + t(630, 290, 'first here', 26) + t(620, 480, 'then here', 26) + t(470, 245, 'door', 26))
b = rect(30, 30, 740, 510, '#f4e4c4', 6) + rect(385, 30, 26, 195, WALL, 2) + rect(385, 345, 26, 195, WALL, 2) + line([(130, 285), (130, 270)], 3) + circ(130, 285, 26, '#fff') + circ(130, 420, 26, '#fff') + marble(130, 285, RED, 17) + t(130, 245, 'start 1', 26) + t(130, 480, 'start 2', 26) + two(150, 380, 285, '1 metre', 27) + arrow(200, 350, 200, 300, 3) + arrow(200, 355, 200, 415, 3) + t(290, 400, '30 cm', 27) + t(475, 290, 'door', 27)
save('setup.a3.1', b)
save('setup.a3.2', page(120, 50, 560, 470) + line([(400, 60), (400, 210)], 14) + line([(400, 350), (400, 510)], 14) + t(520, 145, 'the wall', 27) + t(490, 290, 'the door', 27) + pencil(230, 430, -35, 1.3, RED) + pencil(300, 460, -35, 1.3, BLUE))
card0 = rect(50, 130, 700, 300, '#dcb877', 6) + ''.join(rect(x, 220, 20, 120, '#fff6e0', 0) for x in (340, 440))  # 20 to the centimetre: 35 by 15, slits 6 by 1, 4 apart
b = card0 + two(360, 440, 200, '4 cm', 27) + arrow(310, 280, 310, 222, 4) + arrow(310, 280, 310, 338, 4) + t(292, 289, '6 cm long', 27, INK, 'end') + t(400, 395, 'each slit is 1 cm wide', 27) + two(50, 750, 480, '35 cm', 27, 38) + arrow(775, 280, 775, 132, 4) + arrow(775, 280, 775, 428, 4) + t(742, 176, '15 cm', 27, INK, 'end')
save('setup.a2.0', b, 'The card from above')
b = books(40, 490) + books(630, 490) + sidecard(355, (330, 470), 60, 740) + path('M200,440 L600,440 L570,490 L230,490Z', STEEL) + rect(232, 462, 336, 14, '#f0c8c8', 4) + rect(0, 490, 800, 20, WOOD, 2) + hand(400, 130, 1.2) + ''.join(grain(x, y, x * 5 % 180) for x, y in ((370, 225), (400, 260), (425, 235), (385, 300), (440, 290), (350, 270)))
save('setup.a2.1', b + t(180, 330, 'card with 2 slits', 27) + t(400, 548, 'tray with a cloth in it', 27) + t(105, 548, 'books', 27) + t(695, 548, 'books', 27) + t(560, 150, 'rice', 27))
save('setup.a2.2', card0 + rect(425, 200, 50, 160, '#a8d3ee', 3) + t(350, 400, 'open', 28) + t(455, 400, 'covered', 28) + t(600, 250, 'paper strip', 27) + line([(530, 256), (480, 262)], 3))
save('setup.a2.3', page(110, 40, 580, 480) + hand(400, 110, .8) + sidecard(260, (330, 470), 180, 620, 30) + line([(190, 450), (610, 450)], 6) + t(160, 240, 'card', 26) + t(400, 490, 'cloth', 26) + pencil(660, 420, -50, 1.2))
roll = lambda x, y, w, h: rect(x, y, w, h, '#f3c9a8', 12)
save('setup.a1.0', towel + tray(170, 70, 500, 400) + roll(190, 90, 460, 24) + roll(190, 426, 460, 24) + roll(190, 120, 24, 300) + roll(626, 120, 24, 300) + torch(95, 270, 0, 1.1) + t(420, 275, 'water, 1 cm deep', 28) + t(420, 155, 'wet cloth all around', 26) + t(80, 345, 'torch', 26) + t(420, 522, 'towel', 26))
save('setup.a1.1', path('M0,390 L800,390 L800,520 L0,520Z', WATER) + line([(0, 390), (800, 390)], 4, 'stroke="#fff"') + finger(400, 375, 180, 2) + arrow(500, 260, 500, 180, 7, RED) + arrow(500, 260, 500, 345, 7, RED) + t(620, 250, 'up and down,', 27) + t(620, 285, 'as fast as you can', 27) + t(130, 460, 'water', 28))
b = rect(0, 400, 800, 130, WATER, 0) + g(rect(-60, -260, 120, 130, SKIN, 40) + g(rect(-16, 0, 32, 190, SKIN, 16), -38, -160, 1, 22) + g(rect(-16, 0, 32, 190, SKIN, 16), 38, -160, 1, -22), 400, 385, 1.1)
save('setup.a1.2', b + two(310, 490, 460, '6 centimetres', 28, 38) + t(110, 450, 'water', 28))
def strip(x, y, rot, s=1, size=24, upto=12):  # 2 cm = 46 * s
    u = 46 * s / 2; b = rect(-10, -15 * s, u * 13 + 10, 30 * s, '#fffefa', 2) + line([(0, -15 * s), (0, 15 * s)], 3)
    for k in range(1, 7):
        c = RED if k % 2 == 0 else BLUE; b += line([(k * 2 * u, -15 * s), (k * 2 * u, 15 * s)], 3, f'stroke="{c}"')
    return g(b, x, y, 1, rot)
b = rect(40, 220, 720, 120, '#fffefa', 4)
for k in range(7):
    x = 70 + k * 104; c = INK if k == 0 else RED if k % 2 == 0 else BLUE; b += line([(x, 220), (x, 340)], 5, f'stroke="{c}"') + t(x, 200, str(2 * k), 30) + (t(x + 24, 292, 'H' if k % 2 == 0 else 'L', 36, c) if k else '')
save('setup.a1.3', b + two(70, 174, 390, '2 cm', 27, 38) + t(80, 150, 'finger', 26) + t(560, 480, 'H: high, a crest', 28, RED) + t(240, 480, 'L: low, a trough', 28, BLUE))
u = 23; ax, ay, bx = 210, 480, 210 + 6 * u * 1.35; u *= 1.35
ang = math.degrees(math.acos(3 / 6)); b = ''
for x0, rot, a2 in ((ax, -ang, 1), (bx, -180 + ang, -1)): b += strip(x0, ay, rot, 1.35)
def lab(x0, sgn):
    o = ''
    for k in range(1, 7):
        r = math.radians(ang); x = x0 + sgn * 2 * k * u * math.cos(r); y = ay - 2 * k * u * math.sin(r); off = -sgn * 62 if 2 * k <= 6 else sgn * 62
        if k != 3: o += t(x + off, y + 9, f'{2 * k} ' + ('H' if k % 2 == 0 else 'L'), 23, RED if k % 2 == 0 else BLUE)
    return o
b += lab(ax, 1) + lab(bx, -1) + circ(ax, ay, 13, INK) + circ(bx, ay, 13, INK) + two(ax, bx, ay + 42, '6 cm', 26, 38)
mx, my = (ax + bx) / 2, ay - 6 * u * math.sin(math.radians(ang)); b += circ(mx, my, 10, INK) + t(mx - 118, my + 12, '6 and 6', 25) + line([(mx - 66, my + 3), (mx - 20, my)], 3)
def lst(x, y, head, mark, rows): return t(x, y, head, 26) + mark + ''.join(t(x, y + 36 + 31 * k, r, 25) for k, r in enumerate(rows))
b += rect(520, 24, 265, 540, '#fff', 12) + t(652, 58, 'left and right', 26, TEAL) + circ(566, 88, 9, INK) + t(668, 97, 'same letter', 26) + ''.join(t(652, 130 + 29 * k, r, 25) for k, r in enumerate(('4 and 4', '6 and 6', '8 and 8', '10 and 10', '6 and 10, 10 and 6', '8 and 12, 12 and 8')))
b += line([(535, 296), (770, 296)], 2) + circ(552, 322, 9, '#fff') + t(672, 331, 'different letters', 25) + ''.join(t(652, 364 + 29 * k, r, 25) for k, r in enumerate(('4 and 6, 6 and 4', '6 and 8, 8 and 6', '8 and 10, 10 and 8', '10 and 12, 12 and 10')))
save('setup.a1.4', b)
save('setup.a1.5', page(30, 70, 300, 420) + dot(130, 410, 11) + dot(220, 410, 11) + t(180, 250, 'your paper', 27) + tray(390, 70, 380, 420) + finger(535, 410, 0, .9) + finger(625, 410, 0, .9) + t(580, 250, 'the tray', 27) + t(180, 455, 'two dots', 25), 'The two dots and the two fingers are side by side.')
def nine(x, y, w, h): c = w / 9; return page(x, y, w, h) + ''.join(line([(x + c * k, y), (x + c * k, y + h)], 2.5, 'stroke="#9aa3b5"') for k in range(1, 9)) + ''.join(t(x + c * (k + .5), y + h - 12, str(k + 1), 27) for k in range(9))
def slip(x, y, n, s=1): return g(rect(-22, -24, 44, 48, '#fff3b8', 3) + t(0, 11, str(n), 30), x, y, s)
b = nine(85, 30, 630, 300); x = 75
for n, m in ((1, 1), (3, 3), (5, 6), (7, 3), (9, 1)):
    for k in range(m): b += slip(x, 430, n); x += 46
    x += 16
save('setup.a4.0', b, '14 slips: one 1, three 3s, six 5s, three 7s, one 9')
save('setup.a4.1', nine(300, 60, 480, 400) + dot(300 + 480 / 9 * 6.5, 190, 10, RED) + path('M40,330 Q50,460 140,460 Q230,460 240,330Z', STEEL) + el(140, 330, 100, 24, '#e6eaf0') + slip(110, 328, '', .6) + slip(160, 330, '', .6) + slip(140, 225, 7, 1.5) + g(hand(0, 0, .8), 140, 135) + t(140, 510, 'the bowl', 27) + t(540, 510, 'one dot in column 7', 27))
save('setup.a4.2', rect(110, 130, 560, 90, '#fff', 8) + rect(110, 130, 112, 90, '#a9d8a0', 8) + t(166, 185, '14', 34) + t(450, 185, '56 more', 34) + t(400, 290, '14 and 56 is 70', 32) + slip(250, 400, '?', 1.5) + arrow(310, 400, 400, 400, 6) + dot(460, 400, 12, RED) + arrow(520, 400, 600, 400, 6) + slip(670, 380, '', 1) + path('M600,400 Q610,470 670,470 Q730,470 740,400Z', STEEL), 'Take a slip, make a dot, put the slip back.')
notes('setup.a4.3', ['Like real electrons:', 'Not like real electrons:'])
def gcard(x, y, w=150, h=100, s='clue', rot=0, c='#fffefa'): return g(rect(-w / 2, -h / 2, w, h, c, 10) + t(0, 9, s, 27), x, y, 1, rot)
scis = lambda x, y, s=1: g(line([(-30, 60), (34, -66)], 12, 'stroke="#9aa3b5"') + line([(30, 60), (-34, -66)], 12, 'stroke="#9aa3b5"') + ''.join(f'<circle cx="{k}" cy="78" r="20" fill="none" stroke="{RED}" stroke-width="11"/>' for k in (-38, 38)) + dot(0, 0, 6), x, y, s)
save('setup.g1.0', ''.join(rect(215 + k * 7, 210 - k * 7, 300, 200, '#fffefa', 12) for k in range(8)) + t(414, 270, 'clue', 40) + scis(665, 300, 1.3), '24 cards, the clue on top')
b = gcard(150, 290, 210, 150, 'clue', -4) + page(310, 60, 300, 440) + t(460, 105, 'like a ball', 28, RED) + ''.join(t(460, 145 + 32 * k, s, 24) for k, s in enumerate(('one path', 'arrives whole', 'you can count it', 'two of them bump'))) + t(460, 300, 'like a ripple', 28, BLUE) + ''.join(t(460, 340 + 32 * k, s, 24) for k, s in enumerate(('goes every way', 'gets weaker', 'comes round corners', 'they pass through'))) + rect(640, 205, 140, 170, '#e9ddc0', 10) + t(710, 285, 'cards', 25) + t(710, 317, 'you keep', 25)
save('setup.g1.1', b)
save('setup.g1.2', ''.join(gcard(220 + k * 5, 290 - k * 5, 200, 140, '') for k in range(6)) + ''.join(gcard(560 + k * 9, 290 - k * 6, 200, 140, '?' if k == 2 else '', k * 6 - 6, '#f6c9c0') for k in range(3)) + t(235, 420, 'cards you keep', 28) + t(575, 420, 'tricky pile', 28))
save('setup.g1.3', ''.join(gcard(160 + (k % 3) * 240, 190 + (k // 3) * 190, 205, 145, 'both', 0, '#dfe9fb') for k in range(6)))
save('setup.p1.0', page(90, 40, 620, 490) + line([(400, 40), (400, 530)], 4) + t(245, 100, 'ball', 34, RED) + t(555, 100, 'ripple', 34, BLUE) + ''.join(t(x - 125, y, str(k + 1), 28) + line([(x - 95, y + 6), (x + 125, y + 6)], 3, 'stroke="#9aa3b5"') for x in (245, 555) for k, y in enumerate((200, 320, 440))))
save('setup.p1.1', rect(20, 70, 500, 430, '#f4e4c4', 6) + head(90, 285, 90, YEL) + t(90, 350, 'claps', 26) + head(210, 285, -90) + t(210, 350, 'near', 26) + head(450, 285, -90) + t(450, 350, 'far', 26) + t(270, 120, 'a big room', 28) + rect(560, 180, 215, 210, '#cfe3ee', 6) + ''.join(line([(560, y), (775, y)], 1.5, 'stroke="#9dbccb"') for y in range(210, 390, 30)) + head(620, 285, 90, YEL) + head(715, 285, -90) + t(667, 225, 'bathroom', 28) + t(620, 350, 'claps', 24) + t(715, 350, 'you', 24))
save('setup.p1.2', rect(740, 60, 30, 430, WALL, 2) + torch(90, 270, 0, 1.2) + g(rect(-22, -40, 44, 100, SKIN, 16) + ''.join(rect(-24 + k * 12, -100, 11, 70, SKIN, 5) for k in range(4)), 620, 275, 1) + two(160, 600, 400, '1 metre', 28, 38) + two(640, 738, 400, '10 cm', 26, 38) + t(90, 345, 'torch', 27) + t(620, 140, 'hand', 27) + t(700, 45, 'wall', 27))
def pinch(x, y): return g(path('M-22,-90 L22,-90 L20,-20 Q14,6 4,8 L0,0 L-4,8 Q-14,6 -20,-20Z', SKIN), x, y, 1.1) + marble(x, y + 20, RED, 17)
save('setup.p1.3', path('M120,370 L680,370 L650,490 L150,490Z', STEEL) + path('M132,412 L668,412 L652,482 L148,482Z', WATER) + rect(154, 470, 492, 13, '#f0c8c8', 4) + pinch(310, 200) + pinch(490, 200) + two(310, 490, 280, '10 centimetres', 27, 38) + arrow(580, 320, 580, 236, 3) + arrow(580, 330, 580, 406, 3) + t(685, 310, "a hand's", 26) + t(685, 340, 'width', 26) + t(400, 535, 'a cloth on the bottom', 26), 'A bowl or tray with still water, 2 cm deep')
save('setup.p1.4', page(60, 40, 680, 490) + line([(290, 40), (290, 530)], 4) + line([(510, 40), (510, 530)], 4) + t(175, 100, 'ball', 32, RED) + t(625, 100, 'ripple', 32, BLUE) + t(400, 100, 'a bit of both', 27) + t(400, 320, '?', 90, INK))
boat = lambda x, y, s=1: g(poly([(-46, 0), (46, 0), (30, 26), (-30, 26)], '#fffefa') + poly([(0, -46), (-22, 0), (22, 0)], '#fffefa'), x, y, s)
def har(body): return tray(60, 60, 680, 430) + finger(130, 275, -90) + body
save('setup.ch1.0', har(boat(640, 275) + t(640, 340, 'boat', 27) + t(190, 215, 'tap here', 27)))
pkat = lambda x, y: circ(x, y, 42, STEEL) + circ(x, y, 29, '#e6eaf0') + circ(x, y, 24, WATER)  # a katori with some water in it
save('setup.ch1.1', tray(60, 60, 680, 330) + finger(130, 225, -90) + boat(640, 225) + t(640, 290, 'boat', 27) + t(190, 165, 'tap here', 27) + dashed([(330, 100), (490, 100), (490, 350), (330, 350), (330, 100)], INK, 5) + t(410, 255, '?', 90, RED) + ''.join(pkat(x, 470) for x in (265, 355, 445, 535)) + t(400, 548, 'put some water into each katori', 26))
def sponge(x, y): return rect(x - 65, y - 38, 130, 76, YEL, 12) + ''.join(dot(x + a, y + c, 6, '#d69a1e') for a, c in ((-40, -15), (-10, 12), (22, -10), (45, 15), (-30, 20)))
def cloth(x, y, c='#f3c9a8'): return rect(x - 65, y - 42, 130, 84, c, 8) + line([(x - 65, y), (x + 65, y)], 3) + line([(x - 20, y - 42), (x - 20, y + 42)], 2)
def kat(x, y): return circ(x, y, 42, STEEL) + circ(x, y, 29, '#e6eaf0')
save('setup.ch1.2', sponge(170, 230) + cloth(400, 230) + kat(600, 230) + kat(690, 230) + t(170, 325, 'sponge', 28) + t(400, 325, 'wet cloth', 28) + t(645, 325, 'more katoris', 28) + t(400, 450, '?', 80, RED))
save('setup.ch1.3', table(40, 70, [300, 140, 140, 140], [80] + [84] * 4, ['my harbour', 'try 1', 'try 2', 'try 3'], ['no harbour', 'my harbour, place 1', 'my harbour, place 2', 'my next idea'], 27))

# ---------- flashcards
save('term.3', path('M0,520 ' + ' '.join(f'L{x},{f(x):.1f}' for x in range(0, 801, 6)) + ' L800,520Z', WATER) + ''.join(arrow(x, 110, x, 190, 7, RED) for x in (130, 490)) + t(310, 90, 'the crests', 38, RED))
b = rect(40, 60, 720, 440, WATER, 8) + ''.join(line([(x, 75), (x, 485)], 7, 'stroke="#fff"') for x in (80, 140, 200, 260)) + gapwall(305, 60, 500, 250, 310) + clip(rings(316, 280, (60, 120, 180, 240, 300, 360, 420), '#fff', 6, -78, 78), 328, 62, 430, 436)
save('term.8', b + t(316, 45, 'a gap in a wall', 28))
H_ = 200; src = [(120, 65), (120, 135)]
b = sidecard(75, (150, 250), 60, 340, 30) + rect(50, 480, 300, 18, STEEL, 6) + ''.join(heap(x, 476, .95) + grain(x, 200, 80) + grain(x + 2, 320, 70) for x in (150, 250)) + line([(400, 40), (400, 530)], 3) + png(np.rot90(field(430, 300, [(110, 100), (110, 200)], 40, 110), 3), 440, 60, 300, 430)
I = np.abs(np.exp(2j * np.pi * np.hypot(320, np.arange(300) - 100) / 40) + np.exp(2j * np.pi * np.hypot(320, np.arange(300) - 200) / 40)) ** 2 / 4
b += ''.join(rect(440 + p, 160, q - p, 18, WALL, 2) for p, q in ((0, 88), (112, 188), (212, 300))) + png(np.repeat((np.array([20, 21, 46]) + (np.array([255, 205, 60]) - np.array([20, 21, 46])) * I[:, None])[None, :, :], 4, 0), 440, 490, 300, 34)
save('term.9', b + t(200, 560, 'rice: two heaps', 28) + t(590, 560, 'ripples: stripes', 28))
save('term.11', rect(60, 50, 680, 440, NIGHT, 10) + ''.join(circ(x, y, 9, '#fff') for x, y in ((180, 130), (520, 110), (640, 380), (300, 410), (420, 250), (120, 330), (610, 210))) + rings(420, 250, (30,), YEL, 5) + t(420, 325, 'one photon', 32, YEL))
R2 = random.Random(2)
cl = ''.join(f'<circle cx="{250 + R2.gauss(0, 62):.0f}" cy="{270 + R2.gauss(0, 62):.0f}" r="5" fill="{BLUE}" opacity=".7"/>' for _ in range(420))
save('term.13', cl + circ(250, 270, 11, RED) + t(250, 500, 'an atom', 30) + t(250, 535, 'blue: where its electrons can be', 25, BLUE) + rect(520, 235, 260, 70, '#d9975a', 30) + ''.join(circ(x, y, 9, BLUE) for x, y in ((555, 262), (600, 285), (645, 258), (690, 282), (735, 264))) + arrow(590, 205, 700, 205, 6) + t(650, 350, 'a wire with', 27) + t(650, 383, 'electrons in it', 27))
b = path('M170,120 C230,230 260,280 260,330 A90,90 0 0 1 80,330 C80,280 110,230 170,120Z', WATER) + line([(215, 300), (420, 120)], 3) + line([(215, 312), (420, 470)], 3) + circ(208, 306, 12, '#fff') + circ(540, 290, 200, '#fff')
mol = lambda x, y, r: g(circ(-20, 16, 15, '#fff') + circ(20, 16, 15, '#fff') + circ(0, 0, 24, RED), x, y, 1, r)
b += ''.join(mol(x, y, r) for x, y, r in ((470, 170, 20), (590, 150, 120), (430, 270, 200), (540, 260, 60), (660, 250, 300), (450, 380, 90), (560, 370, 170), (660, 360, 30), (560, 450, 250)))
save('term.14', b + t(170, 470, 'a drop of water', 28), 'Each ball is one atom. Real atoms are far, far smaller.')
save('term.25', dots(150, 60, 500, 430, 7000, 's', 1.5, 9), 'Each dot is one electron that has landed.')
b = line([(60, 440), (370, 440)], 14, 'stroke="#8f97ab"') + torch(95, 190, 45, .95) + line([(135, 235), (215, 430)], 8, f'stroke="{YEL}"') + arrow(215, 430, 320, 190, 8, YEL) + t(215, 490, 'light on a steel plate', 26) + line([(400, 60), (400, 520)], 3)
b += rect(730, 90, 30, 360, WALL, 2) + head(480, 270, 90) + arrow(530, 235, 715, 235, 7, BLUE) + arrow(715, 305, 530, 305, 7, BLUE) + t(600, 490, 'sound on a wall', 26)
save('term.26', b)
b = rect(70, 50, 660, 450, DEEP, 20) + ''.join(rings(x, y, rs, '#fff', 6) for x, y, rs in ((300, 275, (45, 90, 135, 180)), (480, 275, (45, 90, 135, 180)))) + dot(300, 275, 9, '#fff') + dot(480, 275, 9, '#fff')
save('spot.4', b, 'Two drops, seen from above')

# ---------- things needed
def ic(k, x, y):
    b = {'tray': lambda: g(tray(-70, -48, 140, 96), x, y), 'etray': lambda: g(rect(-70, -48, 140, 96, STEEL, 20) + rect(-54, -32, 108, 64, '#e6eaf0', 12), x, y), 'jug': lambda: g(path('M-38,-50 L38,-50 L32,50 L-32,50Z', '#eef6fb') + path('M-36,-15 L36,-15 L32,50 L-32,50Z', WATER) + f'<path d="M36,-35 Q72,-30 64,5 Q58,25 34,22" fill="none" stroke="{INK}" stroke-width="7"/>', x, y),
         'torch': lambda: torch(x, y), 'cloth': lambda: cloth(x - 12, y - 8) + cloth(x + 12, y + 8, '#f7dcc4'), '1cloth': lambda: cloth(x, y), 'towel': lambda: cloth(x, y, '#d9c6ee'), 'paper': lambda: page(x - 38, y - 50, 76, 100), 'strips': lambda: rect(x - 65, y - 25, 130, 16, '#fffefa', 2) + rect(x - 65, y + 10, 130, 16, '#fffefa', 2),
         '1strip': lambda: rect(x - 65, y - 9, 130, 18, '#a8d3ee', 2), 'ruler': lambda: rect(x - 70, y - 15, 140, 30, YEL, 3) + ''.join(line([(x - 60 + 12 * j, y - 15), (x - 60 + 12 * j, y - 4)], 2) for j in range(11)), 'pencil': lambda: pencil(x, y, -25), 'card': lambda: rect(x - 50, y - 50, 100, 100, '#dcb877', 4), 'scissors': lambda: scis(x, y - 8, .62),
         'rice': lambda: ''.join(grain(x + a, y + c, a * 9 % 180) for a, c in ((-40, 10), (-15, -12), (12, 8), (38, -8), (-25, 28), (5, 30), (32, 24), (0, -28))), 'books': lambda: books(x - 72, y + 48, 3, 62) + books(x + 8, y + 48, 3, 62), 'boat': lambda: boat(x, y + 10), 'katori': lambda: kat(x - 22, y - 8) + kat(x + 22, y + 10), 'sponge': lambda: sponge(x, y),
         'marbles': lambda: marble(x - 26, y, RED, 22) + marble(x + 26, y, BLUE, 22), 'rope': lambda: ''.join(crv(lambda v: y - 22 * math.sin((v - x) / 16), x - 65, x + 65, c, w) for c, w in ((INK, 15), ('#a8683a', 9))), 'ribbon': lambda: ribbon(x, y - 10), 'scraps': lambda: ''.join(g(rect(-15, -10, 30, 20, '#fffefa', 2), x + a, y + c, 1, r) for a, c, r in ((-34, -10, 15), (8, -20, -20), (34, 12, 30), (-12, 20, -8))),
         'slips': lambda: ''.join(slip(x - 60 + 20 * (i % 7), y - 20 + 40 * (i // 7), '', .42) for i in range(14)), '1kat': lambda: kat(x, y), 'phone': lambda: rect(x - 28, y - 50, 56, 100, NIGHT, 10) + rect(x - 21, y - 38, 42, 72, '#cfe3ee', 3)}[k.split(':')[0]]()
    return b + t(x, y + 84, k.split(':')[1], 23)
def things(key, ks):
    n = len(ks); cols = 4 if n > 6 else 3; rows = math.ceil(n / cols); b = ''
    for i, k in enumerate(ks):
        r = i // cols; m = min(cols, n - r * cols); b += ic(k, 400 + (i % cols - (m - 1) / 2) * (760 / cols), 600 / rows * (r + .5) - 22)
    save('flow.' + key, b)
things('e1', ['marbles:2 marbles', 'rope:rope', 'ribbon:ribbon', 'tray:wide basin', 'jug:jug of water', 'torch:torch', 'scraps:paper scraps', 'towel:towel', 'phone:phone', 'paper:paper', 'pencil:pencil'])
things('a1', ['tray:tray', 'jug:jug of water', 'torch:torch', 'cloth:2 cloths', 'towel:towel', 'paper:paper', 'strips:2 paper strips', 'ruler:ruler', 'pencil:pencil'])
things('a2', ['card:stiff card', 'scissors:scissors', 'etray:tray', '1cloth:cloth', 'rice:rice', 'books:2 stacks of books', 'ruler:ruler', 'pencil:pencil', '1strip:paper strip'])
things('ch1', ['tray:tray of water', 'boat:paper boat', 'katori:katoris', '1cloth:cloth', 'sponge:sponge', 'torch:torch', 'towel:towel', 'paper:paper', 'pencil:pencil'])
things('a4', ['slips:14 slips', '1kat:katori', 'paper:paper', 'pencil:pencil', 'ruler:ruler'])
things('p1', ['paper:notebook', 'pencil:pencil', 'marbles:2 marbles', 'torch:torch', 'tray:bowl of water', '1cloth:cloth'])
# pressure, and the story: Zainab has a plait, Arun a red shirt
pr = lambda x, y, d, L=52: arrow(x, y, x + L * math.cos(math.radians(d)), y + L * math.sin(math.radians(d)), 6, RED)
save('term.27', rect(0, 480, 800, 120, '#dcb277', 0) + rect(170, 440, 460, 40, '#3b4260', 8) + path('M215,190 L585,190 L570,440 L230,440Z', STEEL) + path('M238,215 L562,215 L550,420 L250,420Z', '#e6f2fa', 3) + rect(196, 152, 408, 40, '#aab4c6', 12) + rect(376, 112, 48, 42, INK, 6) + ''.join(path(f'M{x},100 q-16,-20 0,-38 q16,-18 0,-38', w=6, col='#8f97ab') for x in (376, 400, 424)) + ''.join(pr(x, 285, -90) for x in (310, 400, 490)) + ''.join(pr(x, 350, 90) for x in (310, 400, 490)) + pr(310, 318, 180) + pr(490, 318, 0) + t(400, 325, 'steam', 27) + t(400, 545, 'Steam pushes on every side from the inside.', 27))
bank = lambda y: f'<path d="M0,{y} Q120,{y-60} 240,{y-16} T480,{y-20} T800,{y-26} V{y+30} H0Z" fill="#7fb069"/>'
reeds = lambda x, y: ''.join(path(f'M{x+k*13},{y} q{(-1)**k*6},-50 {(-1)**k*12},-{80+k%3*16}', w=5, col='#4f8a4a') for k in range(6))
save('story.0', rect(0, 0, 800, 600, '#dcecf2', 0) + bank(196) + rect(0, 200, 800, 400, '#8ccbee', 0) + ''.join(line([(x, y), (x + w, y)], 4, 'stroke="#c7e6f6"') for x, y, w in ((430, 250, 90), (620, 290, 120), (520, 350, 80), (690, 400, 70), (640, 470, 110), (250, 240, 60))) + reeds(700, 236) + ''.join(rect(x, y, w, 620 - y, c, 4) for x, y, w, c in ((-10, 340, 270, '#c9b48c'), (250, 410, 190, '#bda67c'), (430, 480, 170, '#b09a72'))) + person(110, 184, .95, '#d9482f', ((-52, 30), (56, 22))) + circ(60, 204, 11, '#6d7282') + circ(163, 194, 15, '#6d7282') + person(318, 300, .98, '#f5c33b', ((34, 62), (66, 66)), 'bun', 1, True, skirt='#2f8f83') + g(page(-32, -24, 64, 48) + ''.join(line([(-22, k), (20, k)], 2.5) for k in (-10, 2, 14)), 372, 358, 1, -8) + person(548, 396, .98, '#5fae4a', ((-44, 74), (40, 64)), 'plait', 1) + f'<rect x="600" y="520" width="200" height="80" fill="#8ccbee" opacity=".8"/>' + t(120, 100, 'Arun', 26) + t(318, 190, 'Shanthi akka', 26) + t(630, 350, 'Zainab', 26))
A, B_ = (285, 330), (515, 330); rg = lambda P: ''.join(f'<ellipse cx="{P[0]}" cy="{P[1]}" rx="{r}" ry="{r * .45:.1f}" fill="none" stroke="#fff" stroke-width="5" opacity="{1 - r / 420:.2f}"/>' for r in range(25, 340, 60))
def still(y, n, lo=400, hi=640):  # where the two ripples cancel at height y: one path is n half steps of 60 longer
    for x in range(lo, hi):
        if math.hypot(x - A[0], (y - A[1]) / .45) - math.hypot(x - B_[0], (y - B_[1]) / .45) >= n * 30: return x
save('story.3', rect(0, 0, 800, 600, '#8ccbee', 0) + bank(70) + rg(A) + rg(B_) + person(90, 240, 1.15, '#5fae4a', ((-30, 84), (92, 30)), 'plait') + person(710, 240, 1.15, '#d9482f', ((-92, 30), (30, 84))) + rect(-10, 430, 190, 180, '#c9b48c', 10) + rect(620, 430, 190, 180, '#c9b48c', 10) + line([(190, 262), A], 9, 'stroke="#8a5a34"') + line([(610, 262), B_], 9, 'stroke="#8a5a34"') + leaf(still(480, 1), 480, .8) + leaf(still(480, -2, 200), 480, .8, -14) + arrow(still(480, -2, 200), 452, still(480, -2, 200), 420, 5) + arrow(still(480, -2, 200), 506, still(480, -2, 200), 538, 5) + t(470, 530, 'still', 27) + t(300, 572, 'up and down', 27) + t(90, 130, 'Zainab', 26) + t(710, 130, 'Arun', 26))

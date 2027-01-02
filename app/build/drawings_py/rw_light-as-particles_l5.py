"""The pictures of sci.the-very-small.light-as-particles.L5: the cards, every step, the flashcards and a few more.
python3 app/build/drawings_py/rw_light-as-particles_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add
with app/build/add_drawing.py. Everywhere: a ball with a wave in it = one packet of light (bigger = more energy),
blue ball with a minus = electron. The glow curves are worked out from Planck's formula."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, ORA, YEL, GRN, BLU, VIO, UV, IR = '#e0342b', '#f08a24', '#f5c934', '#35a552', '#2f78d0', '#7a3fd0', '#4b2a7a', '#8c2f2a'
W, GREY, WOOD, NIGHT, PAPER, GLOW = '#ffffff', '#c3c9d6', '#d8b98a', '#151a33', '#fffdf5', '#b9f27a'
def save(key, title, body, foot=None, night=False):
    bg = f'<rect width="800" height="600" fill="{NIGHT}"/>' if night else ''
    col = W if night else INK
    t = big(400, 52, title, 34 if len(title) < 40 else 29, col) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 52 else 24, '#ffe9a8' if night else TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(bg + t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 18 * math.cos(a + d), y2 - 18 * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def wave(x, y, w, amp, n, col, sw=6, rot=0):
    p = ' '.join(f'{"M" if i == 0 else "L"}{w * i / 200:.1f},{-amp * math.sin(2 * math.pi * n * i / 200):.1f}' for i in range(201))
    return g(path(p, w=sw, col=col), x, y, 1, rot)
def el(x, y, r=17): return circ(x, y, r, '#6db4f2') + big(x, y + r * .55, '−', r * 1.7)
def pk(x, y, r, col): return circ(x, y, r, col) + wave(x - r * .62, y, r * 1.24, r * .3, 1.5, W, max(2.5, r * .15))
SZ = {'r': (15, RED), 'o': (17, ORA), 'g': (20, GRN), 'b': (24, BLU), 'v': (27, VIO), 'u': (33, UV)}
def P(x, y, c): return pk(x, y, *SZ[c])
def star(x, y, r, f='#dff5c0', glow=0):
    pts = [(x + (r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5)) for i in range(10)]
    return (f'<circle cx="{x}" cy="{y}" r="{r*1.7}" fill="{GLOW}" opacity="{glow}"/>' if glow else '') + poly([(round(a, 1), round(b, 1)) for a, b in pts], f)
def coin(x, y, r, s, f='#d9dde6', fs=None): return circ(x, y, r, f) + f'<circle cx="{x}" cy="{y}" r="{r*.82}" fill="none" stroke="{INK}" stroke-width="2"/>' + (big(x, y + (fs or r * .8) * .36, s, fs or r * .8) if s else '')
C1, C2 = '#d9dde6', '#f0cf73'
def phone(x, y, w, h, scr, hor=False): return rect(x, y, w, h, '#2b3046', 20) + rect(x + 12, y + 22, w - 24, h - 44, scr, 6)
def timer(x, y, s, r=62): return rect(x - 11, y - r - 20, 22, 20, GREY, 3) + circ(x, y, r, W) + big(x, y + 11, s, 32)
def lamp(x, y, s, col, rays=5): # lamp pointing down
    return g(path('M-20,-40 h40 l34,60 h-108 z', GREY, 4, INK) + f'<ellipse class="o" cx="0" cy="22" rx="50" ry="14" fill="{col}"/>', x, y, s)
def table(x, y, ws, hs, rows, fs=25, head='#dfe6f5'):
    b = ''; yy = y
    for i, r in enumerate(rows):
        xx = x; h = hs if isinstance(hs, int) else hs[i]
        for w_, c in zip(ws, r):
            b += rect(xx, yy, w_, h, head if i == 0 and head else W, 0) + (big(xx + w_ / 2, yy + h / 2 + fs * .36, c, fs) if c else ''); xx += w_
        yy += h
    return b
def rod(x, y, h, c, w=46): return rect(x - w / 2, y, w, h, c, 10)
COLD, DULL, ORG, YW = '#4a5168', '#8f1f1a', '#f58a1f', '#fff3b0'
def sheet(x, y, w, h): return rect(x, y, w, h, PAPER, 4)
def box3(x, y, w, h, f=WOOD): return rect(x, y, w, h, f, 6)
def leaf(x, y, s): return g(path('M-110,40 Q-60,-90 110,-60 Q100,70 -110,40 Z', '#58ab4b', 5, INK) + line([(-110, 40), (60, -38)], 4), x, y, s)
def half(x, y): return g(rect(-90, -7, 180, 14, '#bfe3ef', 3), x, y, 1, -45)
def det(x, y, on=False): return (circ(x, y, 62, '#ffe27a') if on else '') + rect(x - 40, y - 40, 80, 80, GREY, 8) + circ(x, y, 22, '#ffd23e' if on else '#56607a')
def tick(x, y, c='#2e8b46'): return path(f'M{x-16},{y} l12,14 l22,-30', w=8, col=c)
def cross(x, y, r=15): return path(f'M{x-r},{y-r} l{2*r},{2*r} M{x+r},{y-r} l{-2*r},{2*r}', w=8, col='#c62a20')

# ---------- opening ----------
def two(labels=True):
    b = lamp(210, 150, 1.5, RED) + poly([(140, 200), (280, 200), (330, 370), (90, 370)], '#ffb3ab') + lamp(590, 165, .9, '#9fc4f5') + poly([(550, 195), (630, 195), (655, 370), (525, 370)], '#dbe8fb')
    b += star(210, 400, 52) + star(590, 400, 52) + big(300, 420, '?', 54) + big(680, 420, '?', 54)
    return b + big(210, 500, 'bright red, 10 minutes', 27) + big(590, 500, 'dim blue, 10 seconds', 27)
save('hook', 'Which star will glow in the dark?', two())
save('summary', 'A lot of red, or a little blue?', two(), 'Light gives its energy in packets')
def rods(): return ''.join(rod(x, 120, 270, c) + big(x, 440, a, 28) + big(x, 476, d, 25) for x, c, a, d in ((120, COLD, 'cold', ''), (310, DULL, 'dull red', 'about 500 °C'), (500, ORG, 'orange', 'about 1,000 °C'), (690, YW, 'yellow-white', 'about 1,200 °C')))
save('intro.0', 'One iron rod, getting hotter', rods().replace('about 500 °C', '').replace('about 1,000 °C', '').replace('about 1,200 °C', '') + arrow(120, 520, 690, 520))

# ---------- 0 light is a wave ----------
b = wave(70, 310, 660, 80, 3, BLU, 8)
x1, x2 = 70 + 55, 70 + 55 + 220
b += dashed([(x1, 225), (x1, 160)]) + dashed([(x2, 225), (x2, 160)]) + arrow(x1 + 80, 170, x1 + 6, 170, 5) + arrow(x2 - 80, 170, x2 - 6, 170, 5) + big((x1 + x2) / 2, 145, 'one wavelength', 30)
b += line([(345, 232), (430, 190)], 4) + big(520, 185, 'top of a bump', 27)
save('expl.0.0', 'How long is one wave?', b, 'From the top of one bump to the top of the next')
b = wave(60, 210, 680, 55, 3, RED, 8) + wave(60, 410, 680, 55, 5, VIO, 8) + big(400, 130, 'red: 3 waves go past', 29) + big(400, 330, 'violet: 5 waves go past', 29)
save('expl.0.1', 'The same time, the same way', b, 'Shorter waves, so more of them: a higher frequency')
b = ''; xs = [40, 200, 268, 336, 404, 472, 540, 620, 760]
for x, w_, c in ((40, 160, '#7a5a58'), (200, 57, RED), (257, 57, ORA), (314, 57, YEL), (371, 57, GRN), (428, 57, BLU), (485, 57, VIO), (542, 110, '#3b3150'), (652, 110, '#23263a')): b += rect(x, 210, w_, 120, c, 0)
b += big(120, 280, 'infrared', 27, W) + big(597, 265, 'ultra-', 27, W) + big(597, 297, 'violet', 27, W) + big(707, 280, 'X-rays', 27, W) + big(371, 180, 'light we can see', 29)
b += wave(50, 430, 200, 32, 1.5, '#7a5a58') + wave(290, 430, 200, 32, 4, GRN) + wave(540, 430, 210, 32, 11, UV, 5) + big(150, 510, 'long waves', 27) + big(645, 510, 'short waves', 27)
save('expl.0.2', 'All of this is light', b, 'Not to scale: X-ray waves are thousands of times shorter')
# ---------- 1 hot things ----------
save('expl.1.0', 'The colour tells you how hot it is', rods(), 'The same rod at four temperatures')
# ---------- 2 the hill ----------
h = rect(70, 110, 660, 390, '#3b2a6b', 14)
child = lambda c1, c2, c3: f'<g transform="translate(290 0)"><path d="M-95,500 Q-100,330 0,320 Q100,330 95,500 Z" fill="{c2}"/><circle cx="0" cy="235" r="74" fill="{c3}"/><path d="M-74,225 Q-70,150 0,150 Q70,150 74,225 Q40,185 0,190 Q-40,185 -74,225" fill="{c1}"/><circle cx="-26" cy="235" r="7" fill="{c1}"/><circle cx="26" cy="235" r="7" fill="{c1}"/><path d="M-22,268 q22,16 44,0" stroke="{c1}" stroke-width="5" fill="none"/></g>'
cat = '<g transform="translate(560 90)"><ellipse cx="0" cy="340" rx="78" ry="72" fill="#f0902c"/><circle cx="0" cy="235" r="50" fill="#ffd94a"/><path d="M-46,215 l-4,-52 l36,24 z M46,215 l4,-52 l-36,24 z" fill="#f0902c"/><circle cx="-17" cy="230" r="6" fill="#a8324a"/><circle cx="17" cy="230" r="6" fill="#a8324a"/><path d="M-9,250 q9,8 18,0" stroke="#a8324a" stroke-width="4" fill="none"/><path d="M70,370 q60,0 50,-70" stroke="#c5456b" stroke-width="18" fill="none" stroke-linecap="round"/></g>'
save('expl.2.0', 'A child and a cat in a heat camera', h + child('#a8324a', '#f0902c', '#ffd94a') + cat + rect(70, 110, 660, 390, 'none', 14), 'Yellow is warm, violet is cool')
def B(l, T): z = 14388 / (l * T); return 1 / (l ** 5 * (math.exp(z) - 1)) # l in micrometres
def axes(yl='amount of light', xl='wavelength'):
    return arrow(95, 490, 95, 105, 5) + arrow(95, 490, 760, 490, 5) + big(150, 525, 'short waves', 25) + big(670, 525, 'long waves', 25) + f'<g transform="translate(62 300) rotate(-90)">{big(0, 0, yl, 26)}</g>'
def curve(T, lmax, top, col, sw=7, l0=.35, rj=False):
    pts = []
    for i in range(401):
        l = l0 + (lmax - l0) * i / 400; v = (1 / (l ** 4) * T / 14388) if rj else B(l, T); y = 490 - v / top * 350
        if y > 90: pts.append((round(95 + 640 * l / lmax, 1), round(y, 1)))
    return pts
def leg(x, y, rows): return ''.join(line([(x, y + 42 * i), (x + 60, y + 42 * i)], 7, f'stroke="{c}"') if not d else dashed([(x, y + 42 * i), (x + 60, y + 42 * i)], c, 7) for i, (c, n, d) in enumerate(rows)) + ''.join(big(x + 75, y + 10 + 42 * i, n, 27, INK, 'start') for i, (c, n, d) in enumerate(rows))
def cv(p, col, w=7, dash=False): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in p)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {"stroke-dasharray=\'14 12\'" if dash else ""}/>'
pk1 = B(2898 / 1273, 1273); lp = 2898 / 1273; X = 95 + 640 * lp / 8
b = axes() + cv(curve(1273, 8, pk1, RED), RED) + dashed([(X, 140), (X, 490)], INK, 4) + big(X + 75, 130, 'the peak', 30)
b += big(540, 250, 'most of the light', 27) + big(540, 284, 'is near the peak', 27)
save('expl.2.1', 'The glow is like a hill', b, 'wavelength: to the right the waves get longer')
T3 = B(2898 / 1773, 1773)
b = ''.join(rect(95 + 640 * a / 7, 120, 640 * (c - a) / 7, 370, f, 0).replace('class="o"', '') for a, c, f in ((.40, .45, VIO), (.45, .5, BLU), (.5, .565, GRN), (.565, .6, YEL), (.6, .63, ORA), (.63, .7, RED)))
b = f'<g opacity=".65">{b}</g>' + axes()
for T, c, n, y in ((1273, IR, '1,000 °C', 408), (1523, ORA, '1,250 °C', 320), (1773, '#d9a400', '1,500 °C', 180)):
    b += cv(curve(T, 7, T3, c), c)
    Xp = 95 + 640 * 2898 / T / 7; b += dot(Xp, 490 - B(2898 / T, T) / T3 * 350, 10)
b += line([(133, 108), (165, 92)], 3) + big(300, 95, 'light we can see', 26) + leg(500, 180, (('#d9a400', '1,500 °C', 0), (ORA, '1,250 °C', 0), (IR, '1,000 °C', 0)))
save('expl.2.2', 'Three temperatures, three hills', b.replace('y="95"', 'y="100"'), 'The black dots are the peaks. They move to shorter waves')
# ---------- 3 the old sums ----------
def cav(x, ns, cols):
    b = rect(x, 130, 300, 330, W, 4) + rect(x - 18, 112, 18, 366, '#7b8496', 2) + rect(x + 300, 112, 18, 366, '#7b8496', 2); k = len(ns)
    for i, (n, c) in enumerate(zip(ns, cols)): b += wave(x, 130 + 330 * (i + .5) / k, 300, min(38, 110 / k), n, c, 6)
    return b
save('expl.3.0', 'Waves that fit between the walls', cav(60, [.5, 1], [RED, RED]) + cav(440, [3, 4, 5, 6, 7], [VIO] * 5) + big(210, 512, 'long waves: only a few', 27) + big(590, 512, 'short waves: on and on', 27), 'Shorter ones always fit too, so there is no end')
lm = 2898 / 1273 * 6.2
b = axes() + cv(curve(1273, lm, pk1, RED), RED) + cv(curve(1273, lm, pk1, BLU, rj=True), BLU, 6, True) + leg(430, 180, ((RED, 'measured', 0), (BLU, 'from the old rules', 1)))
save('expl.3.1', 'What they measured, and what they expected', b, 'On the left the dashed line goes up without end')
# ---------- 4 Planck ----------
def stairs(x, n, H, w, col):
    s = H / n; p = [(x, 460)]
    for i in range(n): p += [(x + w * i / n, 460 - s * (i + 1)), (x + w * (i + 1) / n, 460 - s * (i + 1))]
    return poly([(round(a, 1), round(c, 1)) for a, c in p + [(x + w, 460)]], col)
save('expl.4.0', 'Steps of energy', stairs(60, 10, 300, 300, '#f2a59f') + stairs(450, 2, 300, 300, '#b79bea') + big(210, 505, 'long waves: small steps', 27) + big(600, 505, 'short waves: big steps', 27), 'You can stand on a step, but not between two steps')
pkt = lambda x, y: rect(x, y, 38, 46, '#fff3d6', 5) + line([(x + 6, y + 10), (x + 32, y + 10)], 3)
b = ''.join(pkt(55 + 50 * (i % 6), 140 + 58 * (i // 6)) for i in range(30)) + big(202, 470, '30 packets of 100 g', 28) + tick(202, 505)
b += path('M500,430 Q470,300 520,190 Q600,160 680,190 Q730,300 700,430 Z', '#e7cf9b', 5, INK) + path('M520,190 Q600,215 680,190', w=5, col=INK) + big(600, 320, '25 kg', 46) + big(600, 470, 'not one sack', 28) + cross(600, 505)
save('expl.4.1', 'You have money for 3 kilograms of rice', b, None)
# ---------- 5 small ----------
b = path('M40,470 Q260,130 480,470 Z', '#ecca86', 5, INK) + line([(370, 300), (520, 210)], 4) + circ(640, 260, 120, '#fff8e6')
b += ''.join(circ(640 + a * 36 + (c % 2) * 18, 260 + c * 32, 15, '#ecca86') for a in range(-3, 4) for c in range(-3, 4) if math.hypot(a * 36 + (c % 2) * 18, c * 32) < 100)
save('expl.5.0', 'Smooth from far away, grains close up', b + big(260, 515, 'a hill of sand', 28) + big(640, 425, 'single grains', 28))
# ---------- 6 Planck's own view ----------
b = rect(60, 130, 130, 350, '#f08a24', 6) + big(125, 300, 'hot', 32) + big(125, 336, 'wall', 32) + ''.join(pk(250, y, 26, GRN) for y in (200, 305, 410)) + arrow(300, 305, 370, 305) + wave(400, 305, 340, 50, 4, GRN, 8)
save('expl.6.0', 'What Planck thought', b + big(265, 515, 'lumps at the wall', 27) + big(590, 420, 'outside a smooth wave', 27))
# ---------- 7 photoelectric ----------
def uvto(n=2, col=UV): return ''.join(wave(60 + 15 * i, 175 + 75 * i, 345 - 15 * i, 13, 11, col, 5, 14) for i in range(n))
b = rect(420, 110, 60, 390, GREY, 6) + uvto() + big(190, 130, 'ultraviolet light', 28, UV)
b += ''.join(el(385, y) + arrow(360, y + 8, 260, y + 38, 5) for i, y in enumerate((380, 445))) + big(150, 535, 'electrons fly off', 28) + big(610, 300, 'zinc plate', 30) + line([(535, 292), (486, 292)], 4)
save('expl.7.0', 'Light knocks electrons out of metal', b)
# ---------- 8 three things ----------
def plate(x, w=300): return rect(x, 420, w, 44, GREY, 5)
def rays(x, n, col, w=230): return ''.join(wave(x + (w * (i + .5) / n) - 30, 115, 165, 11, 4 if col != RED else 2.5, col, 5, 78) for i in range(n))
b = plate(50) + plate(450) + rays(60, 1, VIO) + rays(470, 4, VIO, 250)
b += el(280, 385) + arrow(292, 362, 322, 292, 5) + ''.join(el(x, 385) + arrow(x + 12, 362, x + 42, 292, 5) for x in (505, 570, 635, 700))
save('expl.8.0', 'Brighter light: more electrons, equally fast', b + big(200, 510, 'dim violet light', 28) + big(600, 510, 'bright violet light', 28), 'The arrow shows how fast the electron is')
b = plate(50) + plate(450) + rays(55, 8, RED, 270) + timer(330, 200, '1 h', 48).replace('x="330"', 'x="330"') + rays(460, 2, VIO, 160) + timer(715, 200, '0', 48) + ''.join(el(x, 385) + arrow(x + 12, 362, x + 42, 292, 5) for x in (600, 660)) + big(200, 510, 'very bright red: nothing', 27) + big(600, 510, 'dim violet: at once', 27)
save('expl.8.1', 'Below the limit nothing comes out', b, 'The clocks show how long the light has been on')
# ---------- 9 Einstein ----------
b = rect(50, 120, 700, 160, '#fdeceb', 14) + rect(50, 340, 700, 160, '#efe8fb', 14)
b += ''.join(pk(105 + 74 * i + (j % 2) * 30, 160 + 40 * j, 17, RED) for i in range(9) for j in range(3)) + ''.join(pk(150 + 170 * i, 420, 46, VIO) for i in range(4))
save('expl.9.0', 'Red light and violet light in packets', b + big(400, 318, 'red: small packets', 27) + big(400, 535, 'violet: big packets', 27))
s = 62; y0 = 480
b = line([(70, y0), (740, y0)], 5)
for x, v, c, n in ((180, 2.8, RED, 'red'), (400, 3.6, GRN, 'green'), (620, 5, VIO, 'violet')):
    b += rect(x - 50, y0 - v * s, 100, v * s, c, 3) + big(x, y0 - 30, str(v), 38, W) + big(x, y0 + 36, n, 29)
yl = y0 - 3.4 * s; b += dashed([(60, yl), (745, yl)], INK, 6) + big(180, yl - 20, 'exit cost 3.4', 27) + big(470 + 20, yl - 24, '0.2 left', 27) + big(728, yl - 45, '1.6 left', 27)
save('expl.9.1', 'Which packet gets an electron out of caesium?', b, None)
b = plate(50) + plate(450) + ''.join(P(75 + 42 * (i % 7) + (i // 7 % 2) * 12, 130 + 46 * (i // 7), 'r') for i in range(28)) + ''.join(P(x, 150, 'v') for x in (500, 580, 660)) + arrow(200, 320, 200, 400) + arrow(580, 200, 580, 300) + ''.join(el(x, 385) + arrow(x + 12, 362, x + 40, 300, 5) for x in (500, 610, 690))
save('expl.9.2', 'Small packets and big packets', b + big(200, 510, '28 red packets: none', 27) + big(600, 510, '3 violet ones: 3 electrons', 27))
# ---------- 10 glow star ----------
def lev(x, w=250): return line([(x, 470), (x + w, 470)], 7) + line([(x, 190), (x + w, 190)], 7)
b = lev(70) + lev(480) + P(105, 330, 'b') + big(110, 385, 'blue in', 26) + el(200, 450) + arrow(200, 420, 200, 215) + f'<circle cx="200" cy="170" r="17" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="6 6"/>'
b += el(600, 170) + arrow(600, 210, 600, 440) + f'<circle cx="600" cy="450" r="17" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="6 6"/>' + P(690, 330, 'g') + arrow(718, 330, 775, 330, 5) + big(700, 385, 'green out', 26)
save('expl.10.0', 'Lifted up, and back down later', b + big(195, 125, 'more energy', 26) + big(195, 515, 'in the light', 28) + big(605, 515, 'later, in the dark', 28))
b = line([(200, 470), (600, 470)], 7) + line([(200, 190), (600, 190)], 7) + P(290, 340, 'r') + big(290, 395, 'red in', 27) + el(400, 450) + arrow(400, 420, 400, 320) + cross(400, 265) + big(400, 160, 'up here it could glow later', 27)
save('expl.10.1', 'A red packet is too small', b, 'The electron stays down, so the star stays dark')
# ---------- 11 Millikan ----------
b = arrow(95, 490, 95, 105, 5) + arrow(95, 490, 760, 490, 5) + big(590, 528, 'frequency of the light', 26) + f'<g transform="translate(62 290) rotate(-90)">{big(0, 0, "energy left over", 26)}</g>' + line([(260, 490), (700, 150)], 6, f'stroke="{BLU}"') + ''.join(dot(x, 490 - (x - 260) * 340 / 440, 12, RED) for x in (320, 395, 470, 560, 640)) + line([(260, 480), (260, 500)], 7) + big(250, 528, 'the limit', 26, RED) + big(300, 200, 'each dot: one colour', 27)
save('expl.11.0', "Millikan's dots lie on a straight line", b)
# ---------- 12 Compton ----------
b = big(400, 118, 'before', 29) + wave(70, 190, 190, 24, 6, UV) + arrow(275, 190, 340, 190) + el(480, 190, 24) + big(620, 200, 'electron, at rest', 26) + line([(50, 262), (750, 262)], 3)
b += big(150, 305, 'after', 29)
b += f'<circle cx="330" cy="430" r="24" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="6 6"/>' + wave(360, 412, 220, 24, 4.6, UV, 6, -24) + arrow(572, 318, 630, 292) + el(460, 490, 24) + arrow(490, 505, 575, 545) + big(660, 400, 'longer waves,', 26) + big(660, 432, 'less energy', 26) + big(640, 505, 'electron flies off', 26)
save('expl.12.0', 'An X-ray packet hits an electron', b)
b = wave(60, 220, 500, 50, 5, UV, 7) + wave(60, 410, 620, 50, 5, UV, 7) + dashed([(60, 140), (60, 490)]) + dashed([(560, 150), (560, 490)]) + dashed([(680, 350), (680, 490)]) + big(280, 140, '5 waves before', 28) + big(300, 330, '5 waves after', 28) + arrow(572, 485, 668, 485, 5)
save('expl.12.1', 'The waves come out longer', b, 'In real life only about 3 parts in 100 longer')
# ---------- 13 Bohr ----------
def ctr(x, y): return rect(x - 55, y - 40, 110, 80, GREY, 10) + ''.join(line([(x + a, y - 50), (x + a * 1.6, y - 78)], 6, f'stroke="{RED}"') for a in (-30, 0, 30))
b = wave(40, 320, 230, 16, 8, UV) + arrow(280, 320, 325, 320, 5) + circ(370, 320, 32, '#6b7280') + big(370, 395, 'target', 27) + wave(405, 300, 170, 16, 5, UV, 6, -28) + ctr(640, 205) + el(450, 372) + arrow(470, 384, 560, 438, 5) + ctr(640, 470) + big(640, 215, 'click!', 28) + big(640, 480, 'click!', 28) + big(640, 110, 'X-ray counter', 26) + big(640, 540, 'electron counter', 26)
save('expl.13.0', 'Both counters at the same moment', b)
# ---------- 14 Bose ----------
b = big(300, 120, '₹1 coin', 27) + big(450, 120, '₹2 coin', 27)
for i, (p, q) in enumerate(('HH', 'HT', 'TH', 'TT')):
    y = 180 + 98 * i; b += coin(300, y, 40, p, C1) + coin(450, y, 40, q, C2) + big(620, y + 10, 'alike' if p == q else 'different', 29, '#2e8b46' if p == q else INK) + big(180, y + 10, str(i + 1), 30)
save('expl.14.0', 'Two coins: four ways', b, 'Alike in 2 of 4')
b = ''
for i, (l, r) in enumerate(((2, 0), (0, 2), (1, 1))):
    y = 125 + 140 * i; b += big(130, y + 65, str(i + 1), 32)
    for k, n in enumerate((l, r)): x = 210 + 190 * k; b += rect(x, y, 170, 105, W, 4) + ''.join(pk(x + 85 + (m - (n - 1) / 2) * 66, y + 53, 25, GRN) for m in range(n))
    b += big(680, y + 64, 'together' if l != r else 'one in each', 27, '#2e8b46' if l != r else INK)
save('expl.14.1', 'Two photons, two boxes: three ways', b, 'Together in 2 of 3')
# ---------- 15 laser ----------
b = ''; ph = lambda x, y: wave(x, y, 62, 11, 2.5, RED, 5)
for x, n in ((40, 1), (230, 2), (430, 4), (650, 8)): b += ''.join(ph(x, 300 + (j - (n - 1) / 2) * 38) for j in range(n)) + big(x + 32, 510, str(n), 34)
for x, n in ((165, 1), (355, 2), (570, 4)): b += ''.join(circ(x, 300 + (j - (n - 1) / 2) * 78, 27, '#6db4f2') for j in range(n))
save('expl.15.0', 'One photon becomes two, four, eight', b, 'All of them alike and going the same way')
# ---------- 16 Raman ----------
b = rect(300, 190, 150, 260, '#dff0f5', 16) + rect(340, 150, 70, 40, '#a9794a', 5) + big(375, 490, 'clear liquid', 27) + arrow(50, 320, 290, 320, 20, GRN) + big(160, 285, 'green light in', 27) + arrow(460, 320, 620, 320, 16, GRN) + arrow(460, 390, 600, 445, 6, '#9fb61e') + arrow(460, 250, 600, 195, 3, '#159a8c') + big(705, 312, 'the same', 26) + big(705, 342, '(nearly all)', 25) + big(700, 440, 'a little redder', 25) + big(700, 470, '(very few)', 24) + big(690, 175, 'a little bluer', 25) + big(690, 205, '(even fewer)', 24)
save('expl.16.0', 'One colour goes in, and then?', b)
def mol(x, y, sh): return line([(x - 45, y), (x - 25, y - 14), (x - 8, y + 14), (x + 8, y - 14), (x + 25, y + 14), (x + 45, y)], 5) + circ(x - 62, y, 26, '#f3a8b8') + circ(x + 62, y, 26, '#f3a8b8') + (''.join(path(f'M{x+s*100},{y-22} q{s*12},22 0,44', w=5, col=INK) for s in (-1, 1)) if sh else '')
b = ''
for x, a, c, t1, t2 in ((205, 0, '#a9a81e', 'gives a step:', 'a little redder'), (595, 1, '#159a8c', 'gets a step:', 'a little bluer')):
    b += big(x, 110, 'before', 26) + mol(x, 215, a) + wave(x - 150, 150, 90, 12, 2.5, GRN) + big(x + 105, 160, 'at rest' if not a else 'shaking', 26) + line([(x - 160, 272), (x + 160, 272)], 3) + big(x, 310, 'after', 26) + mol(x, 385, not a) + (wave(x + 20, 332, 110, 12, 2.2, c) if not a else wave(x + 20, 332, 90, 12, 2.9, c)) + big(x, 470, t1, 27) + big(x, 504, t2, 27)
save('expl.16.1', 'A photon and a molecule trade one step', b + line([(400, 90), (400, 520)], 3))
# ---------- 17 two photons ----------
b = ''
for x, n in ((210, 1), (590, 2)):
    b += line([(x - 130, 460), (x + 130, 460)], 7) + line([(x - 130, 190), (x + 130, 190)], 7) + ''.join(P(x - 85, 420 - 50 * k, 'r') for k in range(n)) + (el(x, 440) + arrow(x, 412, x, 335) + cross(x, 260) if n == 1 else el(x, 165) + arrow(x, 440, x, 335, 6) + arrow(x, 322, x, 200, 6))
save('expl.17.0', 'Two small packets at the same instant', b + big(210, 510, 'one: not enough', 28) + big(590, 510, 'two together: enough', 28))
# ---------- 18 half mirror ----------
def hm(x, y, s, up=None): # up None: waiting
    b = pk(70, 330, 24, GRN) + arrow(105, 330, 190, 330) + half(300, 330) + dashed([(330, 330), (440, 330)], INK, 4) + dashed([(300, 300), (300, 200)], INK, 4) + det(300, 130, up is True) + det(500, 330, up is False)
    return g(b, x, y, s)
save('expl.18.0', 'One photon at a half mirror', hm(120, 40, 1) + big(415, 490, 'half mirror', 27) + big(560, 180, 'detector', 27) + big(620, 455, 'detector', 27), 'Which detector will click?')
save('expl.18.1', 'Only one of them clicks', hm(0, 110, .68, True) + hm(400, 110, .68, False) + big(290, 200, 'click!', 28) + big(740, 270, 'click!', 28) + big(200, 460, 'one time', 28) + big(600, 460, 'another time', 28), 'Never half a click in each')
# ---------- 19 photon ----------
b = lamp(140, 200, 1.5, '#ffe27a') + leaf(650, 270, .95) + dashed([(240, 270), (530, 270)], INK, 5) + big(385, 245, '?', 110) + big(150, 400, 'the lamp gives', 27) + big(150, 434, 'one whole packet', 27) + big(640, 400, 'the leaf takes', 27) + big(640, 434, 'one whole packet', 27)
save('expl.19.0', 'What is in between?', b, 'Nobody has ever seen a photon on its way')
# ---------- 20 life ----------
def leafin(): return leaf(400, 390, 1.9) + P(130, 150, 'r') + arrow(150, 175, 270, 300) + P(330, 120, 'b') + arrow(338, 152, 375, 275) + P(500, 110, 'g') + arrow(505, 138, 528, 262, 6, GRN) + arrow(540, 262, 640, 160, 6, GRN) + P(658, 140, 'g') + big(110, 110, 'red goes in', 27) + big(310, 85, 'blue goes in', 27) + big(655, 92, 'green bounces off', 27)
b = leafin()
save('expl.20.0', 'What a leaf does with photons', b)
def dna(x, hit):
    b = line([(x - 60, 120), (x - 60, 460)], 9, f'stroke="{BLU}"') + line([(x + 60, 120), (x + 60, 460)], 9, f'stroke="{BLU}"')
    for i in range(8):
        y = 145 + 42 * i
        b += (line([(x - 60, y), (x - 20, y + 14)], 8, f'stroke="{RED}"') + line([(x + 60, y), (x + 20, y - 14)], 8, f'stroke="{RED}"')) if hit and i == 3 else line([(x - 60, y), (x + 60, y)], 8, 'stroke="#e8a317"')
    return b
b = dna(250, 0) + dna(620, 1) + P(70, 270, 'r') + arrow(95, 270, 175, 270) + P(450, 270, 'u') + arrow(490, 270, 548, 270)
save('expl.20.1', 'One photon and the DNA in a skin cell', b + big(210, 515, 'red: no change', 28) + big(600, 515, 'ultraviolet: one rung changed', 27))
save('expl.21.0', 'We know how high the steps are', stairs(180, 5, 250, 440, '#cfd8ee') + big(480, 400, '?', 90), 'Why there are steps, nobody knows')

# ---------- steps: e1 ----------
S3 = ((330, 250), (400, 330), (330, 410))
b = rect(50, 230, 330, 210, '#b98a55', 8) + rect(70, 250, 290, 170, '#4a3320', 4) + star(135, 335, 36) + star(215, 335, 36) + star(295, 335, 36) + rect(50, 130, 330, 60, '#b98a55', 8) + big(215, 170, 'lid', 27) + phone(440, 170, 140, 270, RED) + phone(620, 170, 140, 270, BLU) + big(510, 480, 'red', 28) + big(690, 480, 'blue', 28) + big(215, 480, '3 glow stars', 28) + big(600, 140, 'the same phone', 25)
save('setup.e1.0', 'Into the box, and wait', b, 'At least 10 minutes in the dark')
b = ''.join(f'<g opacity=".55">{star(x, 250, 46, "#6e7a72")}</g>' for x in (180, 400, 620)) + rect(60, 320, 680, 26, '#3a2f28', 4) + rect(150, 380, 500, 120, '#e9e6da', 4) + big(400, 430, 'glow before any light:', 27) + big(400, 470, '1 ____  2 ____  3 ____', 28)
save('setup.e1.1', 'Look at them in the dark', b, 'Give your eyes 3 minutes first', True)
def lay(c, t, book):
    b = rect(70, 150, 300, 330, '#2b3046', 24) + rect(92, 180, 256, 270, c, 6) + star(160, 250, 38) + star(280, 300, 38) + star(170, 390, 38) + timer(500, 260, t, 74)
    return b + (rect(600, 190, 150, 210, '#8a5bb0', 8) + rect(612, 200, 12, 190, '#fff', 0) + big(685, 300, 'book', 30, W) + path('M675,175 Q560,70 400,140', w=5, col=INK) + line([(424, 118), (400, 140), (432, 146)], 5) if book else '')
save('setup.e1.2', 'Bright red light for 10 minutes', lay('#ff2a1c', '10:00', 1) + big(560, 450, 'lay the book on top', 27), 'Glowing side down, on the glass')
save('setup.e1.3', 'Dim blue light for 10 seconds', lay('#1d3568', '0:10', 0) + big(560, 430, 'as dim as it goes', 27), 'Glowing side down, on the glass')
save('setup.e1.4', 'Your results', table(40, 120, [100, 200, 210, 210], [100, 85, 85, 85], [['star', 'before', 'after red', 'after blue'], ['1', '', '', ''], ['2', '', '', ''], ['3', '', '', '']], 28), 'Write none, faint or bright')
b = ''.join(rect(40 + 88 * i, 190, 88, 180, c, 0) for i, c in enumerate((RED, ORA, YEL, GRN, BLU, VIO))) + rect(568, 190, 190, 180, '#3b3150', 0) + big(663, 275, 'ultraviolet', 29, W) + big(663, 312, "can't be seen", 25, W) + ''.join(big(84 + 88 * i, 410, n, 25) for i, n in enumerate(('red', 'orange', 'yellow', 'green', 'blue', 'violet')))
save('setup.e1.5', 'The order of the colours', b, 'After violet there is more light')
# a1
b = coin(140, 220, 70, '1', C1) + coin(140, 400, 70, '2', C2) + table(290, 130, [220, 220], [70, 290], [['alike', 'different'], ['', '']], 32) + big(140, 318, '₹1', 28) + big(140, 500, '₹2', 28)
save('setup.a1.0', 'Two coins and a tally sheet', b)
b = poly([(120, 480), (680, 480), (740, 540), (60, 540)], '#e58a5a') + coin(300, 250, 62, '1', C1) + f'<ellipse class="o" cx="510" cy="210" rx="62" ry="26" fill="{C2}"/>' + ''.join(path(f'M{x},{y} q-20,30 0,60', w=4, col=INK) for x, y in ((215, 220), (430, 200))) + ''.join(path(f'M{x},{y} q20,30 0,60', w=4, col=INK) for x, y in ((385, 220), (590, 185)))
save('setup.a1.1', 'Toss both at once, 40 times', b, 'Make a mark after each toss')
save('setup.a1.2', 'Which ways are there?', table(170, 110, [230, 230], 72, [['₹1 coin', '₹2 coin'], ['H', 'H'], ['', ''], ['', ''], ['', '']], 32), 'H is heads, T is tails')
b = coin(150, 220, 70, '') + coin(150, 400, 70, '') + table(330, 120, [360], 75, [['ways'], [''], [''], [''], ['']], 32) + big(150, 320, 'no marks', 27)
save('setup.a1.3', 'Coins that look exactly alike', b, 'You may not need all the rows')
# a2
M = lambda x, y, c: circ(x, y, 30, c) + path(f'M{x-14},{y-8} q14,-14 28,0', w=4, col=W)
b = line([(130, 160), (130, 450)], 8) + M(90, 300, BLU) + M(630, 300, RED) + arrow(150, 300, 560, 300) + big(340, 275, '50 centimetres', 28) + big(130, 495, 'start line', 27) + big(630, 375, 'lies still', 27) + big(90, 375, '', 27)
save('setup.a2.0', 'Straight at the middle', b)
b = circ(180, 330, 62, BLU) + circ(570, 270, 62, RED) + arrow(260, 330, 480, 330) + dashed([(480, 330), (700, 330)], INK, 4) + big(180, 440, 'rolls', 27) + big(570, 185, 'lies still', 27)
save('setup.a2.1', 'Now aim at its side', b, 'Seen from above')
b = circ(90, 260, 36, BLU) + arrow(140, 260, 220, 260) + circ(290, 285, 36, RED) + big(190, 390, 'a marble and', 27) + big(190, 424, 'a marble', 27) + line([(400, 110), (400, 500)], 3) + wave(440, 260, 130, 20, 4, UV) + arrow(580, 260, 630, 260) + el(690, 280, 26) + big(600, 390, 'an X-ray packet', 27) + big(600, 424, 'and an electron', 27)
save('setup.a2.2', 'What is the same? What is different?', b)
b = sheet(140, 90, 520, 430) + big(400, 145, 'from above', 30) + line([(210, 200), (210, 440)], 5) + M(460, 320, RED) + big(210, 480, 'start line', 26) + big(480, 400, 'lay still', 26)
save('setup.a2.3', 'Draw your hit', b, 'Add an arrow for each marble, before and after')
# a3
def gc(x, y, c, a, d=''): return rect(x, y, 200, 180, PAPER, 12) + rect(x + 35, y + 22, 130, 70, c, 8) + big(x + 100, y + (130 if d else 145), a, 26) + (big(x + 100, y + 160, d, 24) if d else '')
L = [('#bfe0ff', 'Rigel,', 'a star'), ('#a9adb8', 'hand', ''), (ORG, 'iron,', 'orange'), ('#fffbe0', 'the Sun', ''), (DULL, 'iron,', 'dull red'), (YW, 'iron,', 'yellow-white')]
save('setup.a3.0', 'Make six cards', ''.join(gc(70 + 230 * (i % 3), 95 + 205 * (i // 3), *v) for i, v in enumerate(L)), 'The patch is the colour of the glow')
b = line([(300, 95), (300, 520)], 12, 'stroke="#a9794a"') + line([(500, 95), (500, 520)], 12, 'stroke="#a9794a"') + ''.join(rect(290, 120 + 66 * i, 220, 46, W, 4) for i in range(6)) + big(620, 150, 'hottest', 30) + big(620, 490, 'coolest', 30) + arrow(620, 450, 620, 180)
save('setup.a3.1', 'Which card goes where?', b)
save('setup.a3.2', 'Your ladder', table(60, 95, [260, 210, 210], 62, [['thing', 'colour', 'degrees']] + [['', '', '']] * 6, 29), 'Write the coolest one first')
# g1
def lc(x, y, c, n, a, d, s=1): return g(rect(0, 0, 190, 250, PAPER, 14) + rect(12, 12, 166, 62, c, 8) + big(95, 52, n, 27, W) + big(95, 125, 'size', 26) + big(95, 160, a, 36) + big(95, 200, d, 30) + big(95, 230, 'packets', 25), x, y, s)
def mc(x, y, n, c, s=1): return g(rect(0, 0, 190, 250, '#d5dae4', 14) + big(95, 70, n, 31) + big(95, 130, 'exit cost', 27) + big(95, 200, c, 62), x, y, s)
b = ''.join(rect(130 + 8 * i, 140 - 8 * i + 40, 190, 250, PAPER, 14) for i in range(3)) + lc(154, 148, VIO, 'Violet', '5', '12') + ''.join(rect(470 + 8 * i, 180 - 8 * i, 190, 250, '#d5dae4', 14) for i in range(3)) + mc(494, 148, 'Metal B', '4')
save('setup.g1.0', 'Two piles', b + big(240, 480, '24 lamps', 29) + big(580, 480, '8 metals', 29))
b = mc(40, 150, 'Metal B', '4') + ''.join(lc(285 + 165 * (i % 3) + 82 * (i // 3), 95 + 210 * (i // 3), c, n, a, d, .8) for i, (c, n, a, d) in enumerate(((RED, 'Red', '2', '90'), (GRN, 'Green', '3', '50'), (VIO, 'Violet', '5', '12'), (BLU, 'Blue', '4', '7'), (YEL, 'Yellow', '3', '15'))))
save('setup.g1.1', 'One metal and five lamps', b + big(135, 450, 'everybody sees it', 25) + big(525, 560, 'only you see these', 27))
b = lc(110, 130, VIO, 'Violet', '5', '12') + mc(500, 130, 'Metal B', '4') + arrow(330, 250, 470, 250) + big(400, 440, '5 is more than 4', 32) + big(400, 485, 'so 12 electrons come out', 30, '#2e8b46')
save('setup.g1.2', 'Is the packet big enough?', b)
save('setup.g1.3', 'The score sheet', table(40, 130, [200, 130, 130, 130, 130], [80, 80, 80, 80], [['player', 'round 1', 'round 2', 'round 3', 'total']] + [['', '', '', '', '']] * 3, 27), 'Electrons you freed')
# p1
def die(x, y, c, n, s=90):
    D = {1: ((0, 0),), 2: ((-1, -1), (1, 1)), 3: ((-1, -1), (0, 0), (1, 1)), 4: ((-1, -1), (1, 1), (-1, 1), (1, -1)), 5: ((-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)), 6: ((-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0))}
    return rect(x - s / 2, y - s / 2, s, s, c, 14) + ''.join(dot(x + a * s * .26, y + e * s * .26, s * .08, W) for a, e in D[n])
b = f'<ellipse class="o" cx="210" cy="320" rx="170" ry="130" fill="{WOOD}"/>' + die(150, 300, RED, 3) + die(275, 345, BLU, 5) + table(430, 130, [160, 170], [80, 300], [['double', 'not double'], ['', '']], 27)
save('setup.p1.0', 'Toss both dice 60 times', b)
T = [['', 'tosses', 'doubles', 'not doubles'], ['day 1', '60', '', ''], ['day 2', '60', '', ''], ['day 3', '60', '', ''], ['all', '180', '', '']]
save('setup.p1.1', 'One row for each day', table(60, 110, [130, 150, 170, 210], 76, T, 27))
b = table(40, 120, [110, 120, 130, 130], 72, [['', 'tosses', 'doubles', 'not']] + [r[:2] + ['', ''] for r in T[1:]], 25) + rect(580, 130, 170, 330, '#414a63', 14) + rect(598, 150, 134, 52, '#d9efd2', 4) + ''.join(rect(600 + 46 * (i % 3), 222 + 56 * (i // 3), 36, 42, W, 5) for i in range(12)) + big(330, 535, 'all the doubles ÷ 180 = ?', 33)
save('setup.p1.2', 'What part were doubles?', b)
b = ''.join(rect(240 + 62 * i, 140 + 62 * j, 62, 62, W, 0) for i in range(6) for j in range(6)) + ''.join(big(271 + 62 * i, 128, str(i + 1), 28, RED) + big(215, 182 + 62 * i, str(i + 1), 28, BLU) for i in range(6)) + big(690, 128, 'red die', 27, RED) + big(110, 330, 'blue die', 27, BLU)
save('setup.p1.3', 'Each square is one way to land', b, 'Which squares are doubles?')
# ch1
b = rect(80, 120, 640, 370, '#8d6a42', 10) + rect(100, 140, 600, 330, '#4a3320', 4)
for i in range(6): x, y = 205 + 195 * (i % 3), 205 + 160 * (i // 3); b += star(x, y, 42) + rect(x - 24, y + 50, 48, 42, W, 3) + big(x, y + 81, str(i + 1), 29)
save('setup.ch1.0', 'Six rested stars', b, 'Each one has its own number')
b = ''.join(phone(x, 120, 190, 350, c) + star(x + 95, 295, 46) + big(x + 95, 515, n, 28) for x, c, n in ((60, W, '1: white'), (305, BLU, '2: blue'), (550, RED, '3: red')))
save('setup.ch1.1', '15 seconds on each screen', b)
b = rect(270, 420, 260, 50, '#2b3046', 10) + circ(400, 420, 14, '#fff6c0') + star(400, 235, 44) + ''.join(arrow(400 + 22 * math.sin(math.radians(a)), 402 - 22 * math.cos(math.radians(a)), 400 + r * math.sin(math.radians(a)), 402 - r * math.cos(math.radians(a)), 6, '#e0a81a') for a, r in ((-70, 240), (-45, 260), (-24, 290), (0, 110), (24, 290), (45, 260), (70, 240))) + big(400, 515, 'phone torch', 27) + big(120, 130, 'misses the star', 27) + big(680, 130, 'misses the star', 27) + big(400, 160, 'hits it', 27)
save('setup.ch1.2', 'Where does most of the light go?', b, 'What could you do about that?')
save('setup.ch1.3', 'Marks for each star', table(90, 90, [110, 330, 180], 64, [['star', 'idea', 'marks 0 to 5']] + [[str(i), t, ''] for i, t in ((1, 'white screen'), (2, 'blue screen'), (3, 'red screen'), (4, ''), (5, ''), (6, ''))], 27), 'Count to 30 before you look')
b = M(130, 200, BLU) + M(210, 215, RED) + rect(300, 180, 210, 46, YEL, 4) + ''.join(line([(315 + 20 * i, 180), (315 + 20 * i, 200)], 3) for i in range(10)) + rect(600, 178, 120, 34, W, 14) + sheet(140, 330, 120, 150) + g(rect(0, 0, 190, 26, YEL, 3) + poly([(190, 0), (222, 13), (190, 26)], '#f3d9b0'), 360, 420, 1, -20) + ''.join(big(x, y, s, 28) for x, y, s in ((170, 285, 'marbles'), (405, 285, 'ruler'), (660, 285, 'chalk'), (200, 525, 'paper'), (470, 525, 'pencil')))
save('flow.a2', 'What you need', b)
# story
cru = lambda a, c: f'<rect width="800" height="600" fill="#2a1712"/>' + path('M90,600 V260 Q90,70 400,70 Q710,70 710,260 V600 Z', '#6b2a18', 6, INK) + path('M230,300 L275,520 H525 L570,300 Z', '#4a4650', 6, INK) + f'<defs><radialGradient id="c"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{c}"/></radialGradient></defs><ellipse class="o" cx="400" cy="300" rx="170" ry="62" fill="url(#c)"/>' + ''.join(path(f'M{x},560 q-22,-45 0,-80 q22,35 0,80', '#ff8a1f', 3, '#ffcf5a') for x in (180, 620, 660, 140))
save('story.2', None, cru('#ffe98a', '#e8641a')); save('story.4', None, cru('#ffc24a', '#ffc24a'))
mark = lambda x, y, n: ''.join(line([(x + 62 * (i // 5) + 11 * (i % 5) if i % 5 < 4 else x + 62 * (i // 5) - 6, y if i % 5 < 4 else y + 42), (x + 62 * (i // 5) + 11 * (i % 5) if i % 5 < 4 else x + 62 * (i // 5) + 40, y + 48 if i % 5 < 4 else y + 6)], 5) for i in range(n))
b = rect(0, 330, 800, 270, '#cfae86', 0) + coin(280, 180, 85, '1') + line([(225, 150), (270, 215)], 4) + coin(520, 180, 85, '1', '#a9adb8') + line([(545, 130), (590, 175)], 3) + line([(480, 235), (520, 250)], 3) + big(210, 400, 'alike', 30) + big(590, 400, 'different', 30) + mark(130, 430, 11) + mark(510, 430, 9)
save('story.3', 'Two coins, twenty tosses', b)
# roots, spots
tag = lambda x, y, s: rect(x - 62, y, 124, 46, W, 6) + line([(x, y - 30), (x, y)], 3) + big(x, y + 32, s, 25)
b = coin(120, 210, 62, '1') + line([(85, 180), (120, 245)], 4) + tag(120, 305, 'this one') + coin(290, 210, 62, '1', '#b9bfcc') + line([(300, 160), (335, 190)], 4) + tag(290, 305, 'that one') + line([(400, 100), (400, 480)], 3) + ''.join(rect(x, 150, 140, 120, W, 4) + pk(x + 70, 210, 28, GRN) for x in (450, 620)) + big(605, 340, 'no name tags', 28) + big(205, 440, 'two coins', 30) + big(605, 440, 'two photons', 30)
save('roots.0', 'Name tags', b, 'You can tell coins apart, but not photons')
b = phone(470, 110, 240, 400, '#dfe6ee') + g(rect(0, 0, 90, 230, '#2b3046', 12) + ''.join(circ(25 + 40 * (i % 2), 50 + 42 * (i // 2), 11, GREY) for i in range(8)), 560, 210, .55, 0) + circ(585, 205, 15, '#b57cf0') + g(rect(0, 0, 110, 300, '#2b3046', 14) + ''.join(circ(32 + 46 * (i % 2), 70 + 48 * (i // 2), 14, GREY) for i in range(8)) + rect(38, -12, 34, 14, '#111', 3), 190, 170, 1, 8) + big(210, 530, 'remote', 28) + big(590, 548, 'the phone sees it', 27)
save('spot.0', 'Light that only the camera sees', b)
b = f'<defs><linearGradient id="r"><stop offset="0" stop-color="{COLD}"/><stop offset=".35" stop-color="{DULL}"/><stop offset=".7" stop-color="{RED}"/><stop offset="1" stop-color="{ORG}"/></linearGradient></defs><rect class="o" x="90" y="270" width="620" height="56" rx="8" fill="url(#r)"/>' + big(210, 390, 'dark', 28) + big(400, 390, 'dull red', 28) + big(640, 390, 'orange', 28)
save('spot.2', 'Which part is the hottest?', b, 'Look only from far away')
def kid(x, hat): return circ(x, 290, 58, '#a86b42') + path(f'M{x-60},285 Q{x-55},225 {x},225 Q{x+55},225 {x+60},285 Q{x},255 {x-60},285 Z', '#2a1d18', 4, INK) + dot(x - 20, 297, 6) + dot(x + 20, 297, 6) + path(f'M{x-16},320 q16,12 32,0', w=4, col=INK) + path(f'M{x-70},470 Q{x-70},360 {x},352 Q{x+70},360 {x+70},470 Z', '#e58a5a' if hat else '#5aa6c8', 4, INK) + (f'<ellipse class="o" cx="{x}" cy="252" rx="98" ry="18" fill="#f0d58a"/>' + path(f'M{x-50},250 Q{x-46},195 {x},195 Q{x+46},195 {x+50},250 Z', '#f0d58a', 4, INK) if hat else '')
b = circ(90, 140, 42, '#ffd23e') + P(200, 170, 'u') + P(140, 250, 'u') + kid(290, 1) + line([(420, 100), (420, 490)], 3) + lamp(510, 130, 1, '#fff2a8') + kid(630, 0) + P(500, 220, 'r') + P(540, 260, 'g') + big(220, 515, 'many ultraviolet packets', 25) + big(615, 515, 'hardly any', 26)
save('spot.4', 'In strong sun, and under a lamp', b)

# ---------- flashcards ----------
b = f'<g transform="translate(40 110)">' + ''.join(rod(x, 40, 260, c, 60) + big(x, 350, n, 28) for x, c, n in ((130, DULL, 'dull red'), (360, ORG, 'orange'), (590, YW, 'yellow-white'))) + '</g>'
save('term.0', 'Hot iron gives out its own light', b)
def jig(x, a, c): return rect(x, 130, 290, 290, W, 8) + ''.join(circ(x + 60 + 85 * i, 190 + 85 * j, 20, c) + ''.join(path(f'M{x+60+85*i+s*(26+k*8)},{178+85*j} q{s*6},12 0,24', w=3, col=INK) for s in (-1, 1) for k in range(a)) for i in range(3) for j in range(3))
save('term.1', 'Atoms shake', jig(70, 0, BLU) + jig(440, 2, RED) + big(215, 475, 'cold: only a little', 28) + big(585, 475, 'hot: much harder', 28))
H = 'M300,480 L290,330 Q230,300 215,240 q14,-26 36,2 L300,285 L290,140 q20,-26 40,0 L345,260 L358,110 q22,-24 42,0 L400,262 L432,130 q24,-20 40,6 L455,280 L500,200 q26,-12 36,14 L490,370 L470,480 Z'
save('term.2', 'A hand in a heat camera', rect(90, 90, 620, 420, '#3b2a6b', 12) + path(H, '#f0902c', 5, '#c5456b') + '<ellipse cx="385" cy="370" rx="70" ry="68" fill="#ffd94a"/>', 'Yellow is the warmest part')
b = wave(60, 330, 680, 60, 3, BLU, 8) + timer(400, 170, '1 s', 52) + ''.join(big(60 + 680 / 3 * (i + .25), 440, str(i + 1), 34) for i in range(3))
save('term.5', 'How many go past in one second?', b, '3 in one second: the frequency is 3 per second')
save('term.6', 'The top of the hill', axes() + cv(curve(1273, 8, pk1, RED), RED) + dashed([(X, 140), (X, 490)], INK, 4) + big(X + 80, 130, 'the peak', 30))
save('term.7', 'The ultraviolet catastrophe', axes() + cv(curve(1273, lm, pk1, RED), RED) + cv(curve(1273, lm, pk1, BLU, rj=True), BLU, 6, True) + leg(430, 180, ((RED, 'measured', 0), (BLU, 'the old sums', 1))))
b = circ(140, 330, 56, RED) + arrow(210, 330, 280, 330) + line([(50, 390), (290, 390)], 5) + path('M335,300 h150 l-12,90 h-126 z', '#aab2c2', 5, INK) + ''.join(path(f'M{x},280 q-16,-24 0,-46 q16,-22 0,-44', w=5, col='#8a93a6') for x in (375, 410, 445)) + lamp(650, 270, 1.3, '#ffe27a') + ''.join(line([(650 + a, 330), (650 + a * 1.5, 385)], 5, f'stroke="{ORA}"') for a in (-50, 0, 50)) + big(160, 460, 'move', 30) + big(410, 460, 'heat up', 30) + big(650, 460, 'glow', 30)
save('term.8', 'All of these need energy', b)
b = circ(210, 250, 105, '#fff2a8') + rect(165, 345, 90, 80, GREY, 8) + big(210, 265, '5 W', 50) + arrow(350, 270, 430, 270) + ''.join(circ(500 + 92 * (i % 3), 210 + 100 * (i // 3), 40, '#ffd97a') + big(500 + 92 * (i % 3), 221 + 100 * (i // 3), '1 J', 30) for i in range(5)) + big(590, 410, 'in every second', 29)
save('term.10', '5 watts are 5 joules every second', b)
b = ''
for y, n, c, l, f in ((210, 3, RED, 70, 'low frequency'), (400, 5, VIO, 120, 'high frequency')): b += wave(50, y, 220, 34, n, c) + big(160, y + 75, f, 26) + big(340, y + 14, '× h', 42) + big(430, y + 14, '=', 46) + rect(520, y + 40 - l, 130, l, c, 3) + big(585, y + 75, 'small step' if n == 3 else 'big step', 26)
save('term.12', 'The fixed number h', b)
b = ''.join(dot(round(400 + 150 * math.sqrt(-math.log(1 - (i + .5) / 190)) * .8 * math.cos(i * 2.39996), 1), round(305 + 150 * math.sqrt(-math.log(1 - (i + .5) / 190)) * .8 * math.sin(i * 2.39996), 1), 5, BLU) for i in range(150)) + circ(400, 305, 13, RED) + big(150, 180, 'the electrons', 27) + line([(235, 190), (330, 240)], 4) + big(655, 170, 'the middle', 27) + big(655, 203, 'of the atom', 27) + line([(590, 215), (416, 296)], 4)
save('term.13', 'Electrons around the middle of an atom', b, 'You find them somewhere in this cloud. Not to scale')
wat = lambda x, y, s=1, r=0: g(circ(-26, 24, 17, W) + circ(26, 24, 17, W) + circ(0, 0, 27, RED), x, y, s, r)
b = path('M180,150 Q290,310 240,390 Q180,450 120,390 Q70,310 180,150 Z', '#a9d8ef', 5, INK) + line([(235, 300), (360, 250)], 4) + circ(545, 300, 175, '#eef8fc') + ''.join(wat(x, y, 1, r) for x, y, r in ((470, 220, 20), (590, 190, -60), (650, 290, 100), (545, 300, 180), (440, 330, 60), (530, 410, 0), (630, 390, -30))) + big(180, 480, 'a drop of water', 28)
save('term.14', 'Every ball is one atom', b, 'Three atoms together make one piece of water')
b = rect(420, 110, 60, 390, GREY, 6) + uvto() + ''.join(el(385, y) + arrow(360, y + 8, 260, y + 38, 5) for i, y in enumerate((395, 455))) + big(190, 130, 'light', 29, UV) + big(590, 300, 'metal', 30) + big(140, 535, 'electrons', 28)
save('term.15', 'Light in, electrons out', b)
b = sheet(80, 110, 640, 380) + path('M150,400 Q250,330 330,390 T520,360', w=9, col='#6b7280') + g(rect(0, 0, 230, 34, YEL, 3) + poly([(0, 0), (-44, 17), (0, 34)], '#f3d9b0') + poly([(-30, 11), (-44, 17), (-30, 23)], '#4a4f5c'), 560, 330, 1, -42) + big(330, 460, 'this line is graphite', 28)
save('term.18', 'The grey in a pencil', b)
b = line([(60, 260), (740, 260)], 5) + line([(60, 470), (740, 470)], 5) + circ(140, 212, 46, '#b3231c') + path('M115,180 Q140,212 115,244', w=4, col=W) + arrow(200, 212, 290, 212) + circ(140, 452, 17, BLU) + arrow(170, 452, 260, 452) + f'<rect x="400" y="170" width="90" height="88" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 7"/>' + rect(600, 170, 90, 88, WOOD, 4) + arrow(505, 215, 585, 215, 5) + f'<rect x="400" y="380" width="90" height="88" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 7"/>' + rect(420, 380, 90, 88, WOOD, 4) + big(150, 145, 'cricket ball', 27) + big(150, 415, 'marble', 27) + big(600, 430, 'hardly moves', 26) + big(645, 150, 'pushed far', 26)
save('term.19', 'The same speed, a different push', b)
b = wave(60, 300, 230, 24, 6.5, UV) + arrow(298, 300, 345, 300, 5) + el(385, 300, 26) + wave(420, 275, 250, 24, 5, UV, 6, -28) + arrow(645, 155, 690, 130, 5) + arrow(408, 322, 520, 420) + big(170, 380, 'X-ray in', 27) + big(660, 290, 'longer waves', 27) + big(560, 465, 'electron flies off', 27)
save('term.20', 'The X-ray gives some energy away', b)
def cups(y, a, c, s):
    b = big(110, y + 10, s, 28)
    for x, n in ((230, a), (510, c)): b += path(f'M{x},{y-70} l20,130 h170 l20,-130', W, 5, INK) + ''.join(circ(x + 50 + 36 * (i % 4), y + 38 - 36 * (i // 4), 15, ORA) for i in range(n))
    return b
save('term.21', 'Some move over, none is lost', cups(200, 7, 3, 'before') + cups(410, 4, 6, 'after') + big(400, 300, '7 + 3 = 10', 27) + big(400, 510, '4 + 6 = 10', 27))
save('term.25', 'A water molecule', g(circ(-95, 90, 62, W) + circ(95, 90, 62, W) + circ(0, 0, 100, RED) + big(0, 10, 'oxygen', 31, W) + big(-100, 102, 'hydro-', 24) + big(-100, 128, 'gen', 24) + big(100, 102, 'hydro-', 24) + big(100, 128, 'gen', 24), 400, 250), 'Two hydrogen atoms and one oxygen atom')
save('term.26', 'A photon gives one step away', wave(60, 260, 220, 26, 5, GRN) + arrow(290, 260, 325, 260, 5) + mol(430, 270, 1) + wave(560, 250, 190, 26, 3.4, '#c58a12') + big(160, 340, 'light in', 27) + big(430, 400, 'the molecule shakes', 26) + big(650, 340, 'a little redder', 27))
save('term.28', 'Two photons at the same instant', P(190, 290, 'r') + arrow(220, 290, 300, 290) + P(610, 290, 'r') + arrow(580, 290, 500, 290) + mol(400, 290, 0) + big(400, 400, 'one molecule', 28), 'It takes in both and adds their energy')
save('term.32', None, leafin(), 'Chlorophyll keeps the red and the blue packets')
b = circ(200, 300, 130, W) + f'<ellipse class="o" cx="85" cy="300" rx="26" ry="52" fill="#7a5230"/>' + line([(325, 265), (420, 130)], 3) + line([(325, 335), (420, 480)], 3) + rect(420, 130, 330, 350, '#fbe3dc', 10) + ''.join(rect(440 + 60 * i, 170, 36, 190, '#c79bd8', 14) + rect(450 + 60 * i, 360, 16, 90, '#e0bfd9', 4) for i in range(5)) + big(200, 490, 'the eye', 28) + big(585, 520, 'rod cells at the back', 27)
save('term.33', 'Cells for dim light', b)
b = circ(110, 140, 52, '#ffd23e') + P(230, 200, 'u') + arrow(258, 222, 320, 270) + path('M180,330 Q400,290 680,310 L690,430 Q420,440 180,430 Z', '#a86b42', 5, INK) + path('M230,362 q-22,-10 -14,16 q-10,26 14,20 L600,392 q26,8 18,-16 q10,-26 -16,-18 Z', '#f6efe0', 4, INK) + big(430, 490, 'skin makes it, bones need it', 29) + big(330, 180, 'ultraviolet', 27)
save('term.35', 'Vitamin D', b)
b = path('M150,170 L330,140 L350,300 L320,470 L160,480 L120,320 Z', '#b88a5e', 5, INK) + path('M650,170 L470,140 L450,300 L480,470 L640,480 L680,320 Z', '#b88a5e', 5, INK) + path('M345,460 h110 l-22,-40 h-22 V300 h44 q0,-34 -36,-36 h-38 q-36,2 -36,36 h44 V420 h-22 Z', '#d9932f', 5, INK) + big(235, 320, 'clay', 30) + big(565, 320, 'clay', 30)
save('term.38', 'The clay is broken, the lamp comes out', b)
p3 = ' '.join(f'{"M" if i == 0 else "L"}{70 + 640 * i / 200 - 26 * math.sin(4 * math.pi * i / 200):.1f},{320 + 50 * math.sin(4 * math.pi * i / 200):.1f}' for i in range(201))
b = arrow(50, 320, 750, 320, 4) + wave(70, 320, 640, 110, 2, RED, 7) + path(p3, w=7, col=BLU) + big(210, 170, 'electric: up and down', 27, RED) + big(530, 490, 'magnetic: to and fro', 27, BLU)
save('term.39', 'Two waves that travel together', b)
b = poly([(70, 250), (170, 210), (250, 250), (150, 295)], W) + poly([(70, 250), (150, 295), (150, 400), (70, 355)], '#eef1f6') + poly([(150, 295), (250, 250), (250, 355), (150, 400)], '#dde2ec') + poly([(400, 140), (440, 210), (440, 400), (360, 400), (360, 210)], '#dbeef5') + line([(400, 140), (400, 400)], 3) + ''.join(poly([(540, y), (640, y - 38), (750, y), (650, y + 40)], '#a89880') for y in (380, 350, 320, 290, 260)) + big(160, 460, 'salt', 30) + big(400, 460, 'quartz', 30) + big(645, 460, 'mica', 30)
save('term.40', 'Three minerals', b, 'Salt grows in cubes, and mica splits into thin sheets')
b = rod(120, 130, 120, ORG) + big(120, 300, 'glow', 26) + rect(560, 130, 40, 130, GREY, 4) + wave(440, 150, 110, 9, 4, UV, 5, 14) + el(520, 225) + big(560, 300, 'electrons', 26) + wave(60, 430, 110, 15, 5, UV) + el(200, 430) + wave(225, 415, 100, 15, 3.5, UV, 6, -24) + big(190, 510, 'X-rays', 26) + rect(560, 360, 60, 120, '#dff0f5', 8) + arrow(440, 420, 545, 420, 7, GRN) + arrow(635, 420, 720, 440, 5, '#9fb61e') + big(590, 515, 'colours', 26) + line([(400, 90), (400, 530)], 3) + line([(40, 322), (760, 322)], 3)
save('term.42', 'Four clues that light comes in steps', b)
b = rect(90, 420, 620, 34, '#cfd8e6', 4) + arrow(160, 160, 385, 408, 7, '#d9a400') + arrow(415, 408, 640, 160, 7, '#d9a400') + dashed([(400, 410), (400, 200)], INK, 3) + big(400, 500, 'a shiny surface', 29) + big(150, 130, 'light comes', 27) + big(650, 130, 'light goes', 27)
save('term.43', 'Light comes back', b)
cols = [IR, RED, ORA, YEL, GRN, BLU, VIO]
save('term.3', 'Beyond violet', ''.join(rect(40 + 75 * i, 200, 75, 150, c, 0) for i, c in enumerate(cols) if i) + rect(565, 200, 195, 150, '#2a2638', 0) + big(662, 285, 'ultraviolet', 30, W) + big(340, 395, 'light that we can see', 28) + big(662, 395, 'we can’t see this', 26) + wave(120, 470, 170, 20, 2, RED) + wave(390, 470, 170, 20, 4, VIO) + wave(600, 470, 130, 20, 5, UV), 'The waves get shorter from left to right')
save('term.16', 'One photon, one dot', lamp(110, 130, 1, '#fff0b0', 0) + big(110, 290, 'very weak lamp', 26) + P(300, 250, 'g') + arrow(328, 250, 440, 250) + big(335, 200, 'one photon', 27) + ''.join(rect(480 + 52 * i, 130 + 52 * j, 52, 52, '#ffe27a' if (i, j) == (1, 2) else '#3a4060', 2) for i in range(5) for j in range(6)) + big(610, 490, 'squares of a camera chip', 26) + big(290, 420, 'this square caught it', 26) + arrow(385, 385, 545, 275, 4), 'So the picture gets one dot there')

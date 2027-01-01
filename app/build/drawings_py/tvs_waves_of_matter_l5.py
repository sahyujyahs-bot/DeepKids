"""The pictures of sci.the-very-small.waves-of-matter.L5: the cards, every step of the activities, some flashcards, the story.
python3 app/build/drawings_py/tvs_waves_of_matter_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: blue line = wave, yellow dot on the dark screen = one photon or electron that has landed."""
import cmath, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly
from l45_h4 import rect, path, dashed, sun, thin
from l5_two_strands import big, TEAL
O = sys.argv[1]
BLUE, RED, GREEN, AMB, GREY, WHITE, DARK, YEL = '#2f6fb5', '#d23c2a', '#3f8f4f', '#e08a17', '#8b93a7', '#ffffff', '#1f2440', '#ffd84a'
WOOD, SKIN, SKIN2, HAIR = '#c9a26b', '#a9714b', '#e8c19c', '#2b1d17'
def save(key, title, body, foot=None, bg=''):
    t = big(400, 52, title, 34 if len(title) < 40 else 29) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 50 else 24, TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(bg + t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK, h=18):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def curve(f, x0, x1, n=300, col=BLUE, w=6): return path(' '.join(f'{"M" if i == 0 else "L"}{x0 + (x1 - x0) * i / n:.1f},{f(x0 + (x1 - x0) * i / n):.1f}' for i in range(n + 1)), w=w, col=col)
def sine(x, y, w, amp, n, col=BLUE, sw=6, ph=0): return curve(lambda t: y - amp * math.sin(2 * math.pi * (n * (t - x) / w + ph)), x, x + w, 400, col, sw)
def both(x1, y, x2, col=RED, w=4): return arrow((x1 + x2) / 2, y, x1, y, w, col, 14) + arrow((x1 + x2) / 2, y, x2, y, w, col, 14)
def pan(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 10)
def stripes(u): return math.cos(math.pi * u * 3.5) ** 2 * math.exp(-(1.25 * u) ** 2)     # 7 bright stripes for u from -1 to 1
def patch(u): return math.exp(-(1.25 * u) ** 2)
def screen(x, y, w, h, n, f=stripes, seed=1, r=3.2):
    R = random.Random(seed); b = rect(x, y, w, h, DARK, 6); k = 0
    while k < n:
        u = R.uniform(-.96, .96)
        if R.random() < f(u): b += dot(round(x + w * (u + 1) / 2, 1), round(R.uniform(y + 9, y + h - 9), 1), r, YEL); k += 1
    return b
def wall(x, y0, y1, slits, hw=9, col='#6b6f80', t=18):
    b = ''; y = y0
    for s in slits: b += rect(x - t / 2, y, t, s - hw - y, col, 2); y = s + hw
    return b + rect(x - t / 2, y, t, y1 - y, col, 2)
def rings(x, y, rs, x1, col=BLUE, w=3.5, a=75):
    return ''.join(path(f'M{x + r * math.cos(math.radians(a)):.1f},{y - r * math.sin(math.radians(a)):.1f} A{r},{r} 0 0 1 {x + r * math.cos(math.radians(a)):.1f},{y + r * math.sin(math.radians(a)):.1f}', w=w, col=col) for r in rs)
def person(x, y, s=1, shirt='#3f8f4f', skin=SKIN, hair=HAIR, flip=1, arm=None, long=False, legs=True):
    """a simple standing person; (x, y) is the middle of the head; arm=(dx, dy) is where the near hand is"""
    q = lambda a, b: (round(x + a * s * flip, 1), round(y + b * s, 1)); b = ''
    if long: b += path(f'M{q(-30, -6)[0]},{q(0, -6)[1]} C{q(-44, 30)[0]},{q(0, 40)[1]} {q(-30, 60)[0]},{q(0, 66)[1]} {q(-16, 56)[0]},{q(0, 56)[1]} L{q(18, 40)[0]},{q(0, 40)[1]} L{q(28, -6)[0]},{q(0, -6)[1]} Z', hair)
    if legs: b += line([q(-13, 150), q(-13, 222)], 20 * s, f'stroke="#3b4a6b"') + line([q(13, 150), q(13, 222)], 20 * s, f'stroke="#3b4a6b"')
    b += path(f'M{q(-32, 56)[0]},{q(0, 56)[1]} Q{q(0, 34)[0]},{q(0, 34)[1]} {q(32, 56)[0]},{q(0, 56)[1]} L{q(30, 158)[0]},{q(0, 158)[1]} L{q(-30, 158)[0]},{q(0, 158)[1]} Z', shirt)
    b += circ(x, y, 30 * s, skin) + path(f'M{q(-31, -2)[0]},{q(0, -2)[1]} A{31 * s},{31 * s} 0 0 {1 if flip > 0 else 0} {q(30, -8)[0]},{q(0, -8)[1]} Q{q(8, -18)[0]},{q(0, -18)[1]} {q(-31, -2)[0]},{q(0, -2)[1]} Z', hair)
    b += dot(*q(10, 2), 3.6 * s) + dot(*q(24, 2), 3 * s) + path(f'M{q(10, 15)[0]},{q(0, 15)[1]} Q{q(17, 20)[0]},{q(0, 20)[1]} {q(23, 14)[0]},{q(0, 14)[1]}', w=3, col=INK)
    if arm: b += line([q(20, 72), q(*[(20 + arm[0]) / 2 + 4, (72 + arm[1]) / 2 + 12]), q(*arm)], 15 * s, f'stroke="{skin}"') + circ(*q(*arm), 9 * s, skin)
    return b
def table(x, y, ws, hs, cells, fs=24, head='#dcebf7'):
    b = ''; yy = y
    for r, h in enumerate(hs):
        xx = x
        for c, w in enumerate(ws):
            b += rect(xx, yy, w, h, head if r == 0 or c == 0 else WHITE, 2); s = cells[r][c]
            for k, l in enumerate(s.split('|')): b += big(xx + w / 2, yy + h / 2 + fs * .36 + (k - (len(s.split('|')) - 1) / 2) * fs * 1.15, l, fs) if l else ''
            xx += w
        yy += h
    return b
def die(x, y, n, s=70):
    P = {1: [(0, 0)], 3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)]}[n]
    return rect(x - s / 2, y - s / 2, s, s, WHITE, 12) + ''.join(dot(x + a * s * .27, y + b * s * .27, s * .085) for a, b in P)
def coin(x, y, r=34, s='H'): return circ(x, y, r, '#e9c25a') + circ(x, y, r * .78, '#f4d67f') + big(x, y + r * .33, s, r * .95)
def pencil(x1, y1, x2, y2, col='#f2c230', w=20):
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a); h = w / 2; n = (-s * h, c * h); tx, ty = x2 - 30 * c, y2 - 30 * s
    return poly([(x1 + n[0], y1 + n[1]), (tx + n[0], ty + n[1]), (tx - n[0], ty - n[1]), (x1 - n[0], y1 - n[1])], col) + poly([(tx + n[0], ty + n[1]), (x2, y2), (tx - n[0], ty - n[1])], '#f0d3a8') + dot(x2 - 5 * c, y2 - 5 * s, 4)
def cat(x, y, s=1, lying=False, col='#e59a4b'):
    q = lambda a, b: (x + a * s, y + b * s)
    if lying:
        return (f'<ellipse class="o" cx="{x}" cy="{y + 20 * s}" rx="{62 * s}" ry="{22 * s}" fill="{col}"/>' + path(f'M{q(56, 20)[0]},{q(0, 20)[1]} q{40 * s},{4 * s} {52 * s},{18 * s}', w=11 * s, col=col) + circ(*q(-66, 18), 24 * s, col) + poly([q(-86, 4), q(-92, -18), q(-70, -6)], col) + poly([q(-62, -6), q(-44, -18), q(-46, 4)], col)
                + line([q(-80, 18), q(-70, 18)], 4) + line([q(-62, 18), q(-52, 18)], 4))
    b = path(f'M{q(30, 74)[0]},{q(0, 74)[1]} q{48 * s},{-4 * s} {40 * s},{-52 * s}', w=12 * s, col=col) + path(f'M{q(-34, 80)[0]},{q(0, 80)[1]} Q{q(-38, 20)[0]},{q(0, 20)[1]} {q(0, 14)[0]},{q(0, 14)[1]} Q{q(42, 20)[0]},{q(0, 20)[1]} {q(38, 80)[0]},{q(0, 80)[1]} Z', col)
    b += poly([q(-28, -14), q(-26, -44), q(-6, -28)], col) + poly([q(6, -28), q(26, -44), q(28, -14)], col) + circ(x, y, 30 * s, col)
    return b + dot(*q(-11, -3), 4 * s) + dot(*q(11, -3), 4 * s) + poly([q(-5, 7), q(5, 7), q(0, 13)], '#7a3b2a') + ''.join(line([q(k * 12, 9), q(k * 36, 9 + d)], 2) for k in (-1, 1) for d in (-5, 5))
def flask(x, y, s=1, broken=False):
    if broken: return path(f'M{x - 30 * s},{y + 40 * s} l{8 * s},{-26 * s} l{12 * s},{12 * s} l{8 * s},{-22 * s} l{10 * s},{20 * s} l{14 * s},{-10 * s} l{8 * s},{26 * s} Z', '#cfe6ee') + f'<ellipse cx="{x}" cy="{y + 44 * s}" rx="{52 * s}" ry="{9 * s}" fill="#8ac26a"/>'
    return path(f'M{x - 9 * s},{y - 40 * s} h{18 * s} v{28 * s} L{x + 32 * s},{y + 40 * s} h{-64 * s} L{x - 9 * s},{y - 12 * s} Z', '#e4f2f6') + path(f'M{x - 20 * s},{y + 14 * s} h{40 * s} L{x + 32 * s},{y + 40 * s} h{-64 * s} Z', '#8ac26a')
def detector(x, y, s='', w=90, h=64): return rect(x - w / 2, y - h / 2, w, h, '#c9ced9', 8) + circ(x, y - 4, 15, WHITE) + dot(x, y - 4, 6, RED) + (big(x, y + h / 2 + 30, s, 24) if s else '')
def cloud(cx, cy, n, s, seed=1, c=BLUE, r=4):
    R = random.Random(seed); b = ''
    for _ in range(n): d = min(abs(R.gauss(0, s)), 2.3 * s); a = R.uniform(0, 6.283); b += dot(round(cx + d * math.cos(a), 1), round(cy + d * math.sin(a), 1), r, c)
    return b
def page(x, y, w, h, f='#fffdf5'): return rect(x, y, w, h, f, 8) + thin(x + 30, y + 4, x + 30, y + h - 4, '#e7a6a0', 3)
def lab(x, y, s, fs=25, col=INK, a='middle'): return ''.join(big(x, y + k * fs * 1.15, l, fs, col, a) for k, l in enumerate(s.split('|')))

# ---------- the opening ----------
def sand(x, y, h=70):
    return path(f'M{x - 70},{y} Q{x - 30},{y - h * .3} {x},{y - h} Q{x + 30},{y - h * .3} {x + 70},{y} Z', '#dcb877')
def vwall(x0, x1, y, slits, hw=10, t=18):  # a wall seen from above, lying across the picture
    b = ''; x = x0
    for s in slits: b += rect(x, y, s - hw - x, t, '#6b6f80', 2); x = s + hw
    return b + rect(x, y, x1 - x, t, '#6b6f80', 2)
b = lab(200, 108, 'sand') + lab(600, 108, 'electrons')
b += ''.join(dot(random.Random(k).uniform(60, 340), random.Random(k + 90).uniform(130, 245), 4, '#c9a055') for k in range(46)) + ''.join(dot(s + d, y, 4, '#c9a055') for s in (140, 260) for d, y in ((-4, 300), (3, 325), (-2, 352), (4, 376), (0, 400)))
b += vwall(40, 360, 262, (140, 260)) + sand(140, 480) + sand(260, 480) + line([(40, 480), (360, 480)], 5) + lab(200, 522, 'two heaps')
b += arrow(600, 135, 600, 215, 5, AMB) + dot(600, 235, 7, AMB) + vwall(440, 760, 262, (570, 630)) + screen(440, 330, 320, 150, 650, seed=4) + lab(600, 522, 'many stripes of dots')
save('hook', 'The same two slits', b, 'Why don\'t the electrons make two heaps?')

# ---------- card 0: waves ----------
y = 310; b = dashed([(60, y), (740, y)]) + sine(60, y, 680, 90, 3, BLUE, 8)
c1, c2, tr = 60 + 680 / 12, 60 + 680 / 12 + 680 / 3, 60 + 680 * 3 / 12 + 680 / 3
b += dot(c1, y - 90, 10, RED) + dot(c2, y - 90, 10, RED) + dot(tr, y + 90, 10, GREEN) + lab(c1, y - 118, 'crest', 28, RED) + lab(c2 + 50, y - 118, 'next crest', 28, RED) + lab(tr, y + 135, 'trough', 28, GREEN)
b += dashed([(c1, y - 78), (c1, 470)]) + dashed([(c2, y - 78), (c2, 470)]) + both(c1, 470, c2, INK, 5) + lab((c1 + c2) / 2, 512, 'one wavelength', 30)
save('expl.0.0', 'The parts of a wave', b)
b = ''
for x, ph, s in ((40, 0, 'crest meets crest'), (430, .5, 'crest meets trough')):
    b += pan(x, 85, 330, 455) + lab(x + 165, 122, s, 27) + sine(x + 25, 185, 280, 32, 3, BLUE) + sine(x + 25, 285, 280, 32, 3, GREEN, ph=ph) + lab(x + 165, 243, '+', 38) + lab(x + 165, 352, '=', 38)
b += sine(65, 430, 280, 64, 3, RED, 8) + lab(205, 528, 'twice as high', 25, RED) + line([(455, 430), (735, 430)], 8, f'stroke="{RED}"') + lab(595, 528, 'flat', 25, RED)
save('expl.0.1', 'Two waves at the same place', b)
S1, S2, WL, X0, XS = 255, 365, 34, 250, 690; L = XS - X0
b = ''.join(line([(70 + k * WL, 110), (70 + k * WL, 510)], 3.5, f'stroke="{BLUE}"') for k in range(6)) + wall(X0, 100, 520, (S1, S2), 8)
b += ''.join(path(f'M{X0 + r * math.cos(t0):.1f},{s - r * math.sin(t0):.1f} A{r},{r} 0 0 1 {X0 + r * math.cos(t0):.1f},{s + r * math.sin(t0):.1f}', w=2.6, col=c) for s, c in ((S1, BLUE), (S2, GREEN)) for k in range(1, 13) for r in (k * WL,) for t0 in (min(1.45, math.asin(min(1, 145 / r))),))
def inten(y): d = math.hypot(L, y - S1) - math.hypot(L, y - S2); return math.cos(math.pi * d / WL) ** 2
b += ''.join(f'<rect x="{XS}" y="{y}" width="34" height="3" fill="rgb({int(31 + 224 * inten(y))},{int(36 + 180 * inten(y))},{int(64 + 10 * inten(y))})"/>' for y in range(108, 512, 3)) + rect(XS, 106, 34, 408, 'none', 3)
ys = [y for y in range(112, 510)]; br = [y for y in ys[1:-1] if inten(y) > .9995]; 
b += lab(160, 92, 'a wave comes', 24) + lab(X0, 552, 'two slits', 25) + lab(700, 552, 'screen', 25)
b += arrow(770, 310, 732, 310, 5, RED) + lab(756, 290, 'bright', 20, RED)
dk = min(ys, key=lambda y: inten(y) + (0 if 320 < y < 420 else 9)); b += arrow(770, dk, 732, dk, 5, INK) + lab(764, dk + 32, 'dark', 20)
save('expl.0.2', 'Rings from two slits, seen from above', b)

# ---------- card 1: light in dots ----------
b = ''.join(screen(25 + 255 * k, 120, 240, 330, n, seed=7 + k, r=r) + lab(145 + 255 * k, 495, s, 25) for k, (n, r, s) in enumerate(((20, 5, '20 photons'), (300, 3.6, '300 photons'), (2600, 2.5, 'thousands'))))
save('expl.1.1', 'The same screen, a little later each time', b, 'Each yellow dot is one photon.')
b = screen(60, 115, 680, 140, 1500, patch, 3, 2.8) + screen(60, 365, 680, 140, 1500, stripes, 5, 2.8) + lab(400, 100, 'one slit open: one wide patch', 27) + lab(400, 350, 'both slits open: stripes', 27)
for u in (-.4286, -.1429, .1429, .4286): x = 60 + 340 * (1 + u); b += dashed([(x, 255), (x, 318)], RED, 4) + arrow(x, 505 + 42, x, 511, 5, RED)
save('expl.1.2', 'Open a second slit, and some places go dark', b)

# ---------- card 2: de Broglie ----------
b = pan(30, 90, 740, 210) + pan(30, 325, 740, 210) + lab(125, 205, 'light', 32) + lab(125, 440, 'electron', 32)
b += sine(230, 180, 210, 34, 3) + lab(335, 260, 'known as a wave', 25) + lab(480, 205, 'and', 27) + ''.join(dot(560 + a, 150 + c, 8, AMB) for a, c in ((0, 10), (60, 50), (110, 0), (150, 48), (30, 62))) + lab(635, 260, 'lands in packets', 25)
b += ''.join(dot(260 + a, 385 + c, 9, RED) for a, c in ((0, 10), (60, 50), (110, 0), (150, 48), (30, 62))) + lab(335, 495, 'known as particles', 25) + lab(480, 440, 'and', 27) + sine(545, 415, 180, 34, 3) + lab(635, 495, 'also a wave?', 27, RED)
save('expl.2.0', 'The question from the other end', b)
b = ''
for k, (n, r, c, s, t) in enumerate(((2, 11, RED, 'an electron', 1), (4, 11, RED, 'the same electron,|twice as fast', 2), (8, 22, GREY, '4 times as heavy,|as fast as the first', 1))):
    y = 155 + k * 150; b += pan(25, y - 62, 750, 136) + circ(75, y + 8, r, c) + arrow(75, y - 32, 75 + 40 * t, y - 32, 5) + sine(440, y + 6, 310, 34, n) + lab(165, y + (16 if '|' not in s else 0), s, 23, INK, 'start')
save('expl.2.1', 'Faster or heavier: a shorter wave', b, 'The black arrow shows the speed.')

# ---------- card 3: numbers ----------
D = 125; b = ''.join(circ(90 + k * D, 190, 56, '#bfe0ef') + dot(90 + k * D, 190, 6) for k in range(6)) + both(90 + D, 275, 90 + 2 * D, INK, 5) + lab(90 + 1.5 * D, 316, '0.25 nanometre', 26)
b += lab(400, 102, 'atoms in a crystal', 27) + sine(60, 420, 690, 42, 690 / (D * .48), BLUE, 7)
x = 60 + D * .48 * 3.25; b += both(x, 490, x + D * .48, INK, 5) + lab(x + 30, 530, '0.12 nanometre', 26) + lab(570, 530, 'an electron\'s wave', 27, BLUE)
save('expl.3.0', 'Atoms, and an electron\'s wave beside them', b)
b = circ(400, 200, 92, '#c5322b') + path('M345,128 Q385,200 345,272', w=5, col=WHITE) + path('M455,128 Q415,200 455,272', w=5, col=WHITE) + lab(400, 335, '160 grams, 140 kilometres an hour', 27)
b += pan(30, 375, 740, 150) + lab(400, 430, '0.0000000000000000000000000000000001', 32, RED) + lab(400, 490, 'metre: 33 zeros after the point, then a 1', 27)
save('expl.3.1', 'How long is a cricket ball\'s wave?', b)

# ---------- card 4: crystal ----------
b = ''.join(circ(330 + 52 * i, 180 + 52 * j, 17, '#bfe0ef') for i in range(4) for j in range(6)) + lab(408, 520, 'rows of atoms', 25) + ''.join(arrow(60, 230 + 50 * k, 285, 230 + 50 * k, 6, RED) for k in range(4)) + lab(160, 200, 'electrons', 26, RED)
b += arrow(530, 260, 700, 130, 10, RED, 26) + arrow(530, 310, 725, 310, 10, RED, 26) + arrow(530, 360, 700, 490, 10, RED, 26) + dashed([(530, 285), (690, 225)], GREY, 4) + dashed([(530, 335), (690, 395)], GREY, 4) + lab(650, 110, 'strong', 25, RED) + lab(725, 225, 'weak', 23, '#5d6475') + lab(725, 412, 'weak', 23, '#5d6475')
save('expl.4.0', 'Strong in a few directions', b)

# ---------- card 5: one electron at a time ----------
b = poly([(40, 270), (40, 350), (120, 322), (120, 298)], '#8b93a7') + lab(85, 400, 'metal tip', 25) + dot(215, 310, 10, AMB) + arrow(140, 310, 190, 310, 4) + lab(225, 275, 'one electron', 24)
b += wall(400, 130, 490, (275, 345), 10) + lab(400, 528, 'two openings', 25) + rect(650, 130, 34, 360, DARK, 4) + lab(667, 528, 'detector', 25) + ''.join(dot(667, y, 5, YEL) for y in (215, 310, 322, 395))
b += lab(530, 100, 'the next one starts after this one has landed', 24)
save('expl.5.0', 'One electron at a time', b)
b = ''.join(screen(20 + 192 * k, 120, 180, 330, n, seed=17 + k, r=r) + lab(110 + 192 * k, 490, s, 25) for k, (n, r, s) in enumerate(((10, 5, '10'), (200, 3.6, '200'), (2000, 1.9, '2,000'), (5200, 1.4, 'many'))))
save('expl.5.1', 'How the pattern builds up', b + lab(686, 522, 'thousands', 25), 'Each yellow dot is one electron.')

# ---------- card 6: sizes ----------
b = ''; X = (58, 168, 266, 370, 493, 625)
for x, r, c, s in zip(X, (8, 14, 22, 36, 48, 60), (RED, GREY, '#8fb8dd', '#7fc07f', '#c9a7e0', '#f0c987'), ('electron', 'neutron', 'atom', '60|atoms', '2,000|atoms', '7,000|atoms')):
    b += circ(x, 250, r, c) + lab(x, 350, s, 23) + ''.join(rect(x - 32 + 16 * k, 420, 8, 60, AMB, 1) for k in range(5))
b += circ(740, 250, 34, '#e58a7f') + ''.join(line([(740 + 34 * math.cos(a), 250 + 34 * math.sin(a)), (740 + 46 * math.cos(a), 250 + 46 * math.sin(a))], 4) for a in [k * math.pi / 4 for k in range(8)]) + lab(740, 350, 'a virus', 23) + lab(740, 470, '?', 60, RED)
save('expl.6.0', 'Who has made stripes so far?', b + lab(340, 530, 'yellow bars: stripes have been seen', 25), None)

# ---------- card 7: which slit ----------
b = ''
for x, s, t, det, f in ((20, 'nothing records the way', 'stripes', 0, stripes), (410, 'something records the way', 'a plain patch', 1, patch)):
    b += pan(x, 85, 370, 460) + lab(x + 185, 122, s, 25) + dot(x + 45, 300, 9, AMB) + arrow(x + 62, 300, x + 110, 300, 4) + wall(x + 150, 150, 450, (265, 335), 9, t=16) + lab(x + 272, 515, t, 26, RED)
    R = random.Random(3); k = 0; b += rect(x + 220, 150, 110, 300, DARK, 4)
    while k < 700:
        u = R.uniform(-.96, .96)
        if R.random() < f(u): b += dot(round(R.uniform(x + 228, x + 322), 1), round(300 + 150 * u, 1), 2.4, YEL); k += 1
    if det: b += detector(x + 100, 205, '', 62, 48) + line([(x + 130, 215), (x + 148, 255)], 4, f'stroke="{RED}"') + lab(x + 78, 168, 'detector', 23)
save('expl.7.0', 'The same two slits', b)

# ---------- card 8: wave function ----------
b = ''
for k, (s, h, t) in enumerate(((28, 140, 'at the start'), (62, 94, 'a little later'), (130, 65, 'later still'))):
    y = 210 + 155 * k; b += dashed([(40, y), (760, y)], GREY) + curve(lambda x: y - h * .9 * math.exp(-((x - 480) / s) ** 2 / 2), 210 if k < 2 else 200, 770, col=BLUE, w=7) + lab(45, y - 22, t, 26, INK, 'start')
save('expl.8.0', 'The wave function spreads out', b, 'The height shows how high the wave is at each place.')
b = ''
for k, s in enumerate(('one hump', 'two humps', 'three humps')):
    y = 165 + 145 * k; b += sine(90, y, 420, 46, (k + 1) / 2, [RED, GREEN, BLUE][k], 7) + curve(lambda x: y + 46 * math.sin(math.pi * (k + 1) * (x - 90) / 420), 90, 510, col='#c9ced9', w=4) + rect(66, y - 30, 24, 60, WOOD, 3) + rect(510, y - 30, 24, 60, WOOD, 3) + lab(660, y + 10, s, 28)
save('expl.8.1', 'A string that is held at both ends', b, 'Grey: the string a moment later.')

# ---------- card 9: Born ----------
b = ''
for x, h, n, s in ((145, 0, 0, 'height 0'), (400, 1, 10, 'A: height 1'), (655, 2, 40, 'B: height 2')):
    b += pan(x - 115, 90, 230, 400) + lab(x, 125, s, 27) + line([(x - 90, 300), (x + 90, 300)], 3) + (curve(lambda t: 300 - 75 * h * math.exp(-((t - x) / 32) ** 2), x - 90, x + 90, w=7) if h else line([(x - 90, 300), (x + 90, 300)], 7, f'stroke="{BLUE}"')) + rect(x - 90, 330, 180, 90, DARK, 4)
    b += ''.join(dot(x - 76 + 17 * (k % 10), 348 + 18 * (k // 10), 5, YEL) for k in range(n)) if h else ''
    b += lab(x, 462, f'{n} dots' if n else 'no dots', 27, RED)
save('expl.9.0', 'Twice as high, four times as many dots', b, '1 × 1 = 1 and 2 × 2 = 4')
am = lambda x: math.cos(math.pi * (x - 400) / 340 * 3.5) * math.exp(-(1.25 * (x - 400) / 340) ** 2 / 2)
b = dashed([(60, 230), (740, 230)], GREY) + curve(lambda x: 230 - 110 * am(x), 60, 740, 500, w=7) + screen(60, 375, 680, 120, 1300, stripes, 9, 2.8) + lab(400, 100, 'the electron\'s wave', 27, BLUE) + lab(400, 535, 'where the electrons landed', 27)
for u in (-5, -3, -1, 1, 3, 5): x = 400 + 340 * u / 7; b += dashed([(x, 230), (x, 375)], RED, 4) + dot(x, 230, 8, RED)
save('expl.9.1', '', b + lab(400, 52, 'Where the wave is zero, no dots', 34) + lab(400, 578, 'Red: here the wave is zero. Above or below the line, it isn\'t.', 24, TEAL))

# ---------- card 10: superposition ----------
g = lambda x, m: math.exp(-((x - m) / 135) ** 2); pl = lambda x: .8 * g(x, 505) * math.cos((x - 525) / 7.2); pr = lambda x: .8 * g(x, 545) * math.cos((x - 525) / 10.2)
b = ''
for y, f, s, c in ((170, pl, 'from the left slit', GREEN), (315, pr, 'from the right slit', AMB)):
    b += line([(290, y), (760, y)], 2, f'stroke="{GREY}"') + curve(lambda x: y - 48 * f(x), 290, 760, 600, c, 5) + lab(30, y + 9, s, 25, INK, 'start')
b += lab(150, 250, '+', 44) + lab(150, 392, '=', 44) + line([(290, 465), (760, 465)], 2, f'stroke="{GREY}"') + curve(lambda x: 465 - 48 * (pl(x) + pr(x)), 290, 760, 700, RED, 5) + lab(30, 474, 'both added up', 25, INK, 'start')
save('expl.10.0', 'Two parts, added up', b, 'In the sum there are strong places and places that cancel.')

# ---------- card 11: short and long ----------
b = pan(30, 90, 740, 205) + pan(30, 320, 740, 205) + lab(60, 130, 'a tap on the table', 27, INK, 'start') + lab(60, 360, 'a long hum', 27, INK, 'start')
b += curve(lambda x: 215 - 62 * math.exp(-((x - 300) / 22) ** 2) * math.cos((x - 300) / 7), 60, 740, 900, RED, 5) + sine(60, 440, 680, 40, 22, BLUE, 5)
save('expl.11.0', 'Two sounds', b + lab(560, 130, 'one clear moment', 25, RED) + lab(540, 360, 'one clear note', 25, BLUE), 'Time runs from left to right.')
WV = (70, 84, 100, 122, 150); b = ''
for k, lm in enumerate(WV): y = 118 + 52 * k; b += curve(lambda x: y - 19 * math.cos(2 * math.pi * (x - 400) / lm), 40, 760, 700, [GREEN, BLUE, '#7a55c7', AMB, '#2a9aa5'][k], 4)
b += dashed([(400, 92), (400, 395)], RED, 4) + curve(lambda x: 490 - 100 * sum(math.cos(2 * math.pi * (x - 400) / lm) for lm in WV) / 5 * math.exp(-((x - 400) / 260) ** 2 * .6), 40, 760, 900, RED, 7) + lab(95, 412, 'added up:', 26, RED)
save('expl.11.2', 'All crests meet in the middle', b)

# ---------- card 12: uncertainty ----------
R = random.Random(5); b = pan(25, 90, 365, 440) + pan(410, 90, 365, 440) + lab(207, 128, 'a small space', 27) + lab(592, 128, 'a wide space', 27)
b += cloud(207, 290, 90, 9, 2) + ''.join(arrow(207 + 30 * math.cos(a), 290 + 30 * math.sin(a), 207 + l * math.cos(a), 290 + l * math.sin(a), 5, RED) for a, l in ((.2, 125), (1.0, 75), (1.9, 120), (2.7, 90), (3.5, 135), (4.3, 80), (5.1, 125), (5.8, 95)))
b += cloud(592, 290, 420, 62, 3) + ''.join(arrow(520, 250 + 27 * k, 660 + d, 250 + 27 * k + e, 5, RED) for k, (d, e) in enumerate(((0, -3), (8, 0), (-5, 3), (4, 1))))
b += lab(207, 485, 'motions of every kind', 25, RED) + lab(592, 485, 'nearly one motion', 25, RED)
save('expl.12.0', 'Where it is, and how it moves', b, 'Blue: where the electron may be found.')
def gapview(key, title, foot):
    b = ''
    for y, hw, sp, s, t in ((185, 24, 29, 'wide gap', 'narrow streak'), (410, 6, 70, 'narrow gap', 'wide streak')):
        b += pan(25, y - 92, 750, 200) + circ(80, y, 15, YEL) + arrow(105, y, 200, y, 5, AMB) + wall(260, y - 82, y + 82, (y,), hw) + poly([(270, y - hw), (560, y - sp), (560, y + sp), (270, y + hw)], '#fbe7a1') + rect(560, y - 80, 16, 160, WHITE, 2) + rect(561, y - sp, 14, 2 * sp, AMB, 2) + lab(345 + 40, y - 62, s, 25) + lab(680, y + 8, t, 24, RED) + lab(80, y + 48, 'lamp', 23)
    save(key, title, b, foot)
gapview('expl.12.1', 'A wide gap and a narrow gap', 'Seen from above. The gaps and the spread are drawn too big.')
gapview('roots.0', 'The narrower the gap, the wider the streak', None)

# ---------- card 13: atom ----------
b = cloud(400, 300, 800, 80, 8, '#7fb0dd', 4) + circ(400, 300, 11, RED)
b += ''.join(arrow(400 + 265 * math.cos(a), 300 + 205 * math.sin(a), 400 + 175 * math.cos(a), 300 + 150 * math.sin(a), 9, BLUE, 22) for a in (.55, 2.6, 3.7, 5.73)) + ''.join(arrow(400 + 25 * c, 300 + 25 * s, 400 + 120 * c, 300 + 120 * s, 9, AMB, 22) for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1)))
b += lab(700, 130, 'pull of|the nucleus', 25, BLUE) + lab(680, 500, 'what squeezing|costs', 25, '#b56a0a') + arrow(610, 466, 425, 412, 3, '#b56a0a', 12) + lab(125, 500, 'light blue dots:|where the electron|may be found', 23)
save('expl.13.0', 'Pulled in, and not squeezed further', b)

# ---------- card 14: tunnelling ----------
hump = lambda x: 430 - 190 * math.exp(-((x - 480) / 85) ** 2)
b = path('M30,430 ' + ' '.join(f'L{x},{hump(x):.0f}' for x in range(200, 765, 6)) + ' L770,430 L770,520 L30,520 Z', '#c9a26b')
b += circ(110, 402, 27, BLUE) + arrow(150, 385, 260, 385, 6) + circ(372, hump(372) - 27, 27, '#9cc0e6') + path('M350,250 Q270,230 210,300', w=6, col=RED) + arrow(226, 282, 205, 308, 6, RED) + lab(190, 215, 'up a little,|then back', 27, RED) + lab(640, 200, 'the top is|too high', 27)
save('expl.14.0', 'A marble that is too slow', b)
def tun(x, y, a0, a1, xb, wb, x1, lm=52):
    d = math.log(a0 / a1)
    def f(t):
        A = a0 if t < xb else a0 * math.exp(-d * (t - xb) / wb) if t < xb + wb else a1
        return y - A * (math.sin(2 * math.pi * (t - xb) / lm + 1.57) if t < xb or t > xb + wb else 1) if not (t > xb + wb) else y - a1 * math.cos(2 * math.pi * (t - xb - wb) / lm)
    return curve(f, x, x1, 900, BLUE, 6)
b = rect(360, 130, 100, 350, '#d9c3a0', 3) + line([(40, 320), (760, 320)], 2, f'stroke="{GREY}"') + tun(40, 320, 105, 17, 360, 100, 760) + lab(190, 175, 'the wave comes', 26, BLUE) + lab(410, 112, 'thin barrier', 26) + lab(410, 520, 'it fades inside', 25) + lab(620, 262, 'a little is left', 26, BLUE) + arrow(70, 480, 170, 480, 5)
save('expl.14.1', 'An electron\'s wave at a thin barrier', b)

b = rect(300, 190, 330, 150, '#2f6fb5', 26) + rect(150, 208, 154, 114, '#c9ced9', 4) + rect(180, 232, 40, 22, '#6b7284', 2) + rect(180, 276, 40, 22, '#6b7284', 2) + rect(370, 222, 130, 86, INK, 4) + ''.join(thin(380 + 16 * k, y, 380 + 16 * k, y + 12, '#c9ced9', 4) for k in range(8) for y in (208, 310)) + big(435, 274, 'chip', 28, WHITE) + lab(225, 385, 'goes into|the computer', 26) + lab(470, 400, 'memory chip inside', 28) + arrow(440, 375, 436, 328, 4, INK, 12)
save('expl.14.2', 'Inside a pen drive', b, 'In the chip, electrons are shut in behind thin layers.')

# ---------- card 15: Sun ----------
H = lambda x: 430 - 260 * math.exp(-((x - 400) / 75) ** 2)
b = path('M30,430 ' + ' '.join(f'L{x},{H(x):.0f}' for x in range(120, 690, 6)) + ' L770,430 L770,475 L30,475 Z', '#f0b95a')
b += circ(120, 392, 34, RED) + big(120, 406, '+', 44, WHITE) + circ(680, 392, 34, RED) + big(680, 406, '+', 44, WHITE) + tun(165, 345, 34, 8, 348, 104, 630, 40) + lab(120, 335, 'proton', 25) + lab(680, 335, 'proton', 25) + lab(400, 140, 'the push between them', 27) + lab(600, 292, 'a little gets through', 24, BLUE) + sun(700, 150, 38)
save('expl.15.0', 'Two protons in the middle of the Sun', b, 'The hill is a picture of the push. It isn\'t a real hill.')

# ---------- card 16: memory and needle ----------
b = rect(120, 95, 560, 62, '#8b93a7', 6) + lab(400, 136, 'strong voltage on', 26, WHITE) + rect(120, 167, 560, 46, '#f3e3b0', 4) + rect(120, 213, 560, 84, '#8fc7a0', 4) + lab(215, 264, 'island', 27) + rect(120, 297, 560, 54, '#f3e3b0', 4) + lab(210, 333, 'thin layer', 25) + rect(120, 351, 560, 130, '#a8b4cc', 6) + lab(225, 455, 'silicon chip', 26)
b += ''.join(circ(x, y, 11, RED) for x, y in ((330, 245), (400, 262), (470, 240), (540, 264), (610, 245), (360, 400), (450, 420), (540, 395), (620, 425))) + ''.join(arrow(x, 385, x, 285, 5, RED) for x in (400, 500, 585)) + lab(400, 525, 'red: electrons, tunnelling through the thin layer', 25, RED)
save('expl.16.0', 'One tiny part of a memory chip', b)
b = poly([(330, 90), (470, 90), (420, 300), (400, 322), (380, 300)], '#8b93a7') + circ(400, 322, 22, '#c9ced9') + lab(570, 180, 'very fine needle', 26) + ''.join(circ(100 + 60 * k, 440, 30, '#f0b27a') for k in range(11)) + ''.join(arrow(x, 405, x, 355, 4, RED, 11) for x in (388, 412)) + lab(570, 345, 'electrons tunnel|across the gap', 25, RED) + lab(400, 522, 'atoms of a surface', 27)
save('expl.16.1', 'Feeling single atoms', b)

# ---------- card 17: cat ----------
b = rect(40, 95, 720, 400, '#f3e0bd', 8) + circ(120, 400, 18, GREEN) + lab(120, 455, 'atom', 26) + arrow(146, 400, 200, 400, 4) + detector(255, 400) + lab(255, 455 + 8, 'detector', 26) + line([(255, 366), (255, 210), (385, 210)], 5) + line([(385, 210), (455, 190)], 12, f'stroke="{WOOD}"') + rect(440, 165, 34, 62, '#6b6f80', 4) + lab(360, 170, 'hammer', 26) + flask(460, 380, 1.05) + lab(460, 463, 'poison', 26) + cat(640, 335, 1.25) + lab(640, 475, 'cat', 26)
save('expl.17.0', 'The box in Schrödinger\'s story', b, 'Only a story. Nobody ever did this.')
b = ''
for x, dec in ((20, 0), (420, 1)):
    b += rect(x, 120, 360, 340, '#f3e0bd', 8) + lab(x + 180, 500, 'the atom has broken up' if dec else 'the atom is whole', 26, RED if dec else GREEN)
    b += (circ(x + 60, 400, 11, GREEN) + circ(x + 84, 408, 9, GREEN) + arrow(x + 70, 385, x + 100, 340, 4, AMB, 12)) if dec else circ(x + 66, 400, 17, GREEN)
    b += (line([(x + 60, 200), (x + 150, 300)], 11, f'stroke="{WOOD}"') + rect(x + 132, 295, 44, 30, '#6b6f80', 3) + flask(x + 155, 380, .9, True)) if dec else (line([(x + 60, 200), (x + 140, 185)], 11, f'stroke="{WOOD}"') + rect(x + 128, 160, 30, 54, '#6b6f80', 4) + flask(x + 155, 378, .9))
    b += cat(x + 268, 392, .68, True) if dec else cat(x + 270, 348, .85)
save('expl.17.1', 'One sum for everything in the box', b + circ(400, 290, 30, WHITE) + lab(400, 306, '+', 46), 'In the theory, both parts belong to one wave function.')

# ---------- card 18 ----------
b = pan(25, 100, 300, 400) + pan(475, 100, 300, 400) + lab(175, 142, 'rule 1', 28) + lab(625, 142, 'rule 2', 28) + curve(lambda x: 330 - 110 * math.exp(-((x - 175) / 65) ** 2), 50, 300, w=7) + line([(50, 332), (300, 332)], 3) + lab(175, 410, 'the wave spreads|smoothly', 26) + rect(520, 210, 210, 140, DARK, 4) + dot(655, 265, 8, YEL) + lab(625, 410, 'one single dot', 26)
save('expl.18.0', 'Two rules, and a gap between them', b + arrow(340, 300, 460, 300, 7) + lab(400, 270, '?', 64, RED), 'When does rule 2 take over, and why?')

# ---------- card 19: four explanations ----------
b = page(60, 110, 360, 400) + lab(250, 160, 'chances', 30) + ''.join(lab(115, 230 + 75 * k, s, 27, INK, 'start') + lab(365, 230 + 75 * k, t, 27, BLUE) for k, (s, t) in enumerate((('left', '20 %'), ('middle', '60 %'), ('right', '20 %')))) + lab(250, 475, 'the wave: a tool', 27, BLUE)
b += rect(510, 150, 230, 210, '#c9ced9', 14) + circ(625, 245, 76, WHITE) + arrow(625, 300, 625, 212, 6, RED) + lab(572, 255, 'L', 24) + lab(678, 255, 'R', 24) + lab(625, 200, 'M', 24) + lab(625, 405, 'the instrument:|one result', 27)
save('expl.19.0', 'The Copenhagen view', b)
def face(x, y, s, d): return person(x, y, s, '#3f6fb0') + rect(x + 48, y + 18, 120, 74, DARK, 4) + dot(x + 48 + d, y + 54, 7, YEL)
b = path('M30,300 H260 L420,190 H770', w=34, col='#cdbb97') + path('M260,300 L420,420 H770', w=34, col='#cdbb97') + person(110, 130, .62, '#3f6fb0') + lab(140, 370, 'one world', 27) + face(520, 92, .36, 25) + face(520, 322, .36, 95) + lab(640, 232 + 24, 'branch 1: dot on the left', 24) + lab(640, 484, 'branch 2: dot on the right', 24) + circ(262, 300, 24, AMB) + lab(290, 500, 'here the electron|hits the detector', 25) + arrow(268, 470, 262, 332, 3, INK, 12)
save('expl.19.1', 'Many worlds', b)
b = wall(230, 105, 505, (255, 355), 12) + ''.join(path(f'M{230 + r * math.cos(t):.1f},{s - r * math.sin(t):.1f} A{r},{r} 0 0 1 {230 + r * math.cos(t):.1f},{s + r * math.sin(t):.1f}', w=3.5, col='#8fb8dd') for s in (255, 355) for r in range(50, 430, 46) for t in (min(1.2, math.asin(min(1, 145 / r))),)) + rect(690, 105, 24, 400, DARK, 3) + ''.join(dot(702, y + d, 5, YEL) for y in (160, 232, 305, 378, 450) for d in (-9, 0, 9))
b += path('M60,290 Q150,280 230,255 C330,240 420,262 520,240 S640,235 690,232', w=5, col=RED) + dot(420, 250, 12, RED) + lab(115, 340, 'electron\'s way', 24, RED) + lab(232, 545, 'two slits', 25) + lab(700, 545, 'stripes', 25) + lab(470, 545, 'blue: the wave', 25, BLUE)
save('expl.19.2', 'The pilot wave', b)
b = curve(lambda x: 380 - 70 * math.exp(-((x - 185) / 75) ** 2), 30, 340, w=7) + line([(30, 383), (340, 383)], 3) + arrow(365, 320, 455, 320, 10, RED, 26) + curve(lambda x: 380 - 230 * math.exp(-((x - 600) / 13) ** 2), 470, 770, 500, w=7) + line([(470, 383), (770, 383)], 3) + lab(185, 430, 'spread out', 27) + lab(620, 430, 'shrunk to one place', 27) + lab(410, 275, 'all by itself', 25, RED)
save('expl.19.3', 'Objective collapse', b)

# ---------- cards 20 to 23 ----------
b = circ(75, 300, 12, BLUE) + lab(75, 400, 'one|atom', 25) + ''.join(circ(190 + a, 300 + c, 14, BLUE) for a, c in ((-16, 8), (16, 8), (0, -14))) + lab(190, 400, 'a|molecule', 25) + cloud(345, 300, 160, 26, 4, BLUE, 6) + lab(345, 400, 'a grain|of dust', 25) + rect(560, 215, 190, 150, '#c9ced9', 12) + circ(655, 285, 55, WHITE) + arrow(655, 318, 680, 248, 5, RED, 14) + lab(655, 400, 'an|instrument', 25)
b += ''.join(dashed([(x, 130), (x, 470)], RED, 4) + lab(x, 115, '?', 40, RED) for x in (130, 265, 470))
save('expl.20.0', 'Where does the instrument begin?', b, 'Is the line here, or here, or here?')
b = ''
for k, (n, l, r) in enumerate((('electron', 'left', 'right'), ('detector', 'shows left', 'shows right'), ('you', 'have read left', 'have read right'))):
    y = 105 + 145 * k; b += lab(90, y + 65, n, 27) + pan(185, y, 265, 110, '#e3f0fa') + lab(520 - 50, y + 65, '+', 42) + pan(495, y, 265, 110, '#fdeecf') + lab(317, y + 64, l, 27) + lab(627, y + 64, r, 27)
    if k < 2: b += arrow(317, y + 113, 317, y + 142, 5, INK, 12) + arrow(627, y + 113, 627, y + 142, 5, INK, 12)
save('expl.21.0', 'How one world becomes two', b, 'Blue is one branch, and yellow is the other.')
def traj():
    a, sg, T = 70., 8., 2.6; out = []   # de Broglie-Bohm paths behind two slits (two spreading Gaussian waves; hbar = m = 1, scaled)
    hb = 690.
    for s in (-1, 1):
        for d in (-11, -8.5, -6, -3.5, -1.2, 1.2, 3.5, 6, 8.5, 11):
            y = s * a + d; P = [(0, y)]; dt = T / 2400
            for i in range(2400):
                t = i * dt + 1e-9; st = complex(sg, hb * t / (2 * sg)); p = dp = 0
                for c in (-a, a):
                    w = cmath.exp(-(y - c) ** 2 / (4 * sg * st)); p += w; dp += w * (-(y - c) / (2 * sg * st))
                v = hb * (dp / p).imag if abs(p) > 1e-12 else 0; y += v * dt
                if i % 24 == 23: P.append(((i + 1) * dt / T, y))
            out.append(P)
    return out
b = wall(90, 105, 505, (255, 365), 11) + rect(720, 105, 24, 400, DARK, 3)
for P in traj(): b += line([(round(99 + 621 * t, 1), round(310 + yy * .78, 1)) for t, yy in P if abs(yy * .78) < 195], 2.6, f'stroke="{BLUE}"') + (dot(732, round(310 + P[-1][1] * .78, 1), 5, YEL) if abs(P[-1][1] * .78) < 192 else '')
save('expl.22.0', 'The ways of twenty electrons', b + lab(95, 545, 'two slits', 25) + lab(700, 545, 'screen', 25))
b = pan(25, 95, 365, 420) + pan(410, 95, 365, 420) + lab(207, 140, 'one electron', 28) + dot(207, 235, 13, RED) + lab(207, 350, 'its wave shrinks|once in many|millions of years', 27) + lab(592, 140, 'a cat', 28) + cat(592, 225, 1.05) + lab(592, 375, 'more particles than|you could count:|it happens at once', 27)
save('expl.23.0', 'How long until the wave shrinks?', b)

# ---------- experiment e1 ----------
bgd = f'<rect width="800" height="600" fill="#1b2140"/>'
def phone(x, y, s=1): return rect(x - 42 * s, y - 75 * s, 84 * s, 150 * s, '#2b2f3f', 10) + rect(x - 34 * s, y - 62 * s, 68 * s, 124 * s, '#525a70', 6) + rect(x - 30 * s, y - 58 * s, 60 * s, 52 * s, '#d7dbe3', 3)
b = bgd + rect(430, 330, 290, 26, WOOD, 4) + phone(575, 250) + ''.join(line([(575 + 16 * math.cos(a), 218 + 16 * math.sin(a)), (575 + 34 * math.cos(a), 218 + 34 * math.sin(a))], 3, f'stroke="{YEL}"') for a in [k * math.pi / 4 for k in range(8)]) + dot(575, 218, 5, WHITE)
b += lab(280, 185, 'foil with one pinhole,|over the phone\'s torch', 27, WHITE) + arrow(430, 205, 535, 215, 4, WHITE, 14) + lab(575, 400, 'shelf at the far end', 26, WHITE) + lab(400, 52, 'Your lamp in a dark room', 34, WHITE) + both(90, 490, 710, WHITE, 5) + lab(400, 535, 'you stand at least 3 metres away', 27, WHITE)
save('setup.e1.0', '', b)
def gapper(x, y, n, L=300, v=False):  # two pencils side by side with n sheets at each end
    g = 7 * n; b = rect(x, y - 24 - g / 2, L, 24, '#f2c230', 5) + rect(x, y + g / 2, L, 24, '#f2c230', 5)
    for xx in (x + 34, x + L - 74): b += ''.join(rect(xx, y - g / 2 + 7 * k, 40, 7, WHITE, 0) for k in range(n)) + rect(xx + 10, y - 30 - g / 2, 14, 60 + g, RED, 5)
    return b
b = gapper(60, 190, 4, 680) + lab(400, 120, 'the gap', 27, RED) + arrow(400, 130, 400, 180, 4, RED, 12) + lab(190, 285, 'paper strips', 25) + arrow(150, 260, 129, 206, 3, INK, 12) + lab(560, 285, 'rubber band', 25) + arrow(625, 262, 682, 222, 3, INK, 12)
b += ''.join(pan(25 + 255 * k, 320, 240, 200) + gapper(55 + 255 * k, 400, n, 180) + lab(145 + 255 * k, 478, f'stage {k + 1}: {n} sheet' + 's' * (n > 1), 25) for k, n in enumerate((4, 2, 1)))
save('setup.e1.1', 'Two pencils and some paper', b, 'The sheets are drawn much thicker than they are.')
b = bgd + person(210, 190, 1.15, '#c9553d', SKIN, flip=1, arm=(92, 95)) + page(290, 275, 150, 130) + circ(355, 320, 6, AMB) + lab(355, 390, '?', 40, RED) + dot(700, 205, 6, WHITE) + ''.join(line([(700 + 12 * math.cos(a), 205 + 12 * math.sin(a)), (700 + 22 * math.cos(a), 205 + 22 * math.sin(a))], 3, f'stroke="{YEL}"') for a in [k * math.pi / 4 for k in range(8)]) + both(270, 470, 700, WHITE, 5) + lab(490, 515, '3 metres or more', 27, WHITE) + lab(690, 260, 'the lamp', 25, WHITE) + lab(400, 52, 'Draw the dot, and guess', 34, WHITE)
save('setup.e1.2', '', b)
b = bgd + person(230, 250, 2.1, '#c9553d', SKIN, flip=1, legs=False) + line([(300, 500), (372, 430), (345, 330)], 30, f'stroke="{SKIN}"') + rect(330, 175, 15, 170, '#f2c230', 4) + circ(340, 325, 20, SKIN) + dashed([(355, 250), (690, 250)], YEL, 4) + dot(705, 250, 7, WHITE) + lab(600, 295, 'lamp, 3 metres away', 25, WHITE) + lab(540, 130, 'the gap, upright,|2 or 3 centimetres|from one eye', 27, WHITE) + lab(400, 52, 'Look at the lamp through the gap', 32, WHITE)
save('setup.e1.3', '', b)
save('setup.e1.4', 'Write down what you see', table(50, 110, (130, 170, 230, 170), (84, 95, 95, 95), (('stage', 'sheets of|paper', 'streak is how many|lamp dots wide?', 'brighter or|fainter?'), ('1', '4', '', ''), ('2', '2', '', ''), ('3', '1', '', '')), 24))
b = rect(70, 260, 400, 210, '#d9b98a', 8) + rect(70, 235, 400, 34, '#c9a26b', 6) + pencil(110, 245, 250, 130) + pencil(150, 245, 300, 150, '#5b9bd5') + rect(320, 165, 80, 80, '#d7dbe3', 3) + dot(360, 205, 4) + lab(360, 145, 'foil', 24) + lab(270, 385, 'keep these', 28) + sun(635, 250, 62) + line([(540, 155), (730, 345)], 14, f'stroke="{RED}"') + lab(635, 420, 'never look|at the Sun', 29, RED)
save('setup.e1.5', 'Put it away', b)

# ---------- activity a1 ----------
COL = {1: 5, 3: 15, 5: 20, 7: 15, 9: 5}
def strip(x, y, w, h, dots, seed=2, r=5):
    c = w / 9; R = random.Random(seed); b = ''.join(rect(x + c * k, y, c, h, WHITE, 0) + lab(x + c * (k + .5), y + h + 32, str(k + 1), 27) for k in range(9))
    return b + ''.join(dot(round(x + c * (k - .5) + R.uniform(-c * .32, c * .32), 1), round(y + R.uniform(14, h - 14), 1), r, INK) for k, n in dots.items() for _ in range(n))
rows = (('die 1, heads', '1'), ('die 1, tails', '3'), ('die 2', '3'), ('die 3 or 4', '5'), ('die 5', '7'), ('die 6, heads', '7'), ('die 6, tails', '9'))
b = strip(30, 130, 400, 300, {}) + lab(605, 112, 'the table', 27) + ''.join(rect(470, 130 + 46 * k, 190, 46, WHITE, 0) + lab(565, 162 + 46 * k, a, 24) + rect(660, 130 + 46 * k, 110, 46, '#dcebf7', 0) + lab(715, 162 + 46 * k, c, 26) for k, (a, c) in enumerate(rows)) + lab(230, 112, 'nine columns', 27)
save('setup.a1.0', 'Get ready', b + die(300, 530, 5, 56) + coin(390, 530, 28), None)
b = die(110, 190, 3, 90) + coin(110, 320, 46, 'H') + lab(110, 420, 'a 3 and|heads', 26) + strip(230, 120, 540, 360, {1: 1, 3: 2, 5: 3, 7: 2, 9: 1}, 11, 7) + dot(230 + 540 / 9 * 4.5, 180, 9, RED) + arrow(165, 190, 482, 181, 4, RED)
save('setup.a1.1', 'One throw, one dot', b, 'Red: the new dot. A 3 goes to column 5.')
save('setup.a1.2', 'After 60 throws', strip(100, 95, 600, 400, COL, 5, 6.5))
b = pan(30, 95, 360, 430) + pan(410, 95, 360, 430) + lab(210, 138, 'the same', 30, GREEN) + lab(590, 138, 'different', 30, RED) + rect(70, 170, 130, 110, DARK, 4) + dot(150, 215, 7, YEL) + lab(300, 215, 'one dot|at a time', 25) + screen(70, 330, 130, 110, 260, seed=3, r=2.4) + lab(300, 375, 'many dots,|stripes', 25) + die(480, 225, 5, 74) + coin(480, 320, 34) + lab(640, 255, 'ours: a die,|a coin, a table', 25) + sine(440, 440, 110, 26, 3) + lab(655, 430, 'electrons:|a wave', 25)
save('setup.a1.3', 'Our dots and real electrons', b)

# ---------- activity a2 ----------
floor = '<rect width="800" height="600" fill="#f3e4c8"/>' + ''.join(thin(0, y, 800, y, '#e2cda4', 3) for y in range(90, 600, 85))
ROPE = '#b5763a'
def hand(x, y, s=1): return circ(x, y, 24 * s, SKIN) + line([(x - 50 * s, y), (x - 20 * s, y)], 30 * s, f'stroke="{SKIN}"')
b = curve(lambda x: 330 - 110 * math.exp(-((x - 400) / 42) ** 2), 80, 740, 400, ROPE, 13) + hand(75, 330) + lab(85, 400, 'your hand', 25) + rect(736, 300, 46, 60, WOOD, 4) + lab(715, 400, 'other end', 25) + arrow(470, 140, 415, 200, 9, RED, 24) + lab(545, 125, 'here it is', 29, RED) + arrow(455, 285, 560, 285, 5)
save('setup.a2.0', 'One flick, one bump', b, 'The rope on the floor, seen from above.', floor)
b = sine(90, 300, 640, 75, 4, ROPE, 13) + hand(75, 300) + rect(736, 270, 46, 60, WOOD, 4); c = 90 + 640 / 16 + 160
b += dashed([(c, 225), (c, 130)]) + dashed([(c + 160, 225), (c + 160, 130)]) + rect(c, 108, 160, 36, '#f6dc7a', 3) + ''.join(thin(c + 16 * k, 108, c + 16 * k, 122) for k in range(1, 10)) + lab(c + 80, 92, 'crest to crest', 26, RED) + arrow(75, 380, 75, 450, 5) + arrow(75, 430, 75, 370, 5) + lab(200, 425, 'side to side', 26)
save('setup.a2.1', '', b + lab(400, 50, 'A steady wiggle fills the rope', 33), 'Stop, let the rope lie, and measure.', floor)
save('setup.a2.2', 'Yes or no?', table(60, 120, (190, 245, 245), (105, 120, 120), (('', 'Can I say|where it is?', 'Can I say how long|its wavelength is?'), ('bump', '', ''), ('long wave', '', '')), 25))

# ---------- activity a3 ----------
b = page(60, 90, 680, 460) + lab(415, 140, 'wavelength = 12 ÷ (mass × speed)', 30, BLUE) + table(120, 170, (270, 160, 160), (58,) * 5, (('', 'mass', 'speed'), ('electron', '1', '2'), ('dust speck', '100', '2'), ('marble', '1,000', '2'), ('cricket ball', '100,000', '2')), 27)
save('setup.a3.0', 'The rule and the four things', b + lab(415, 510, 'made-up numbers, real rule', 27, RED))
b = page(60, 90, 680, 460) + lab(110, 150, 'electron', 28, RED, 'start') + lab(290, 150, '1 × 2 = 2', 28, INK, 'start') + lab(290, 195, '12 ÷ 2 = 6', 28, INK, 'start') + lab(110, 270, 'dust speck', 28, RED, 'start') + lab(290, 270, '100 × 2 = 200', 28, INK, 'start') + lab(290, 315, '12 ÷ 200 = 0.06', 28, INK, 'start') + lab(110, 390, 'marble', 28, RED, 'start') + dashed([(290, 395), (690, 395)], GREY) + dashed([(290, 435), (690, 435)], GREY) + lab(110, 490, 'cricket ball', 28, RED, 'start') + dashed([(290, 495), (690, 495)], GREY) + dashed([(290, 530), (690, 530)], GREY)
save('setup.a3.1', 'Multiply first, then divide', b)
cm = 60; x0 = 100; b = curve(lambda x: 220 - 70 * math.cos(2 * math.pi * (x - x0 - 30) / (6 * cm)), x0, 750, w=7) + dashed([(x0 + 30, 155), (x0 + 30, 325)]) + dashed([(x0 + 390, 155), (x0 + 390, 325)]) + rect(x0 + 30, 325, 360, 58, '#f6dc7a', 3) + ''.join(thin(x0 + 30 + cm * k, 325, x0 + 30 + cm * k, 343) for k in range(7)) + lab(x0 + 210, 373, '6 centimetres', 25) + lab(400, 110, 'the electron\'s wave', 27, BLUE) + lab(400, 430, 'the dust speck\'s wave', 27, BLUE) + rect(100, 450, 650, 30, BLUE, 2) + lab(425, 525, 'crests so close that they run into one line', 26)
save('setup.a3.2', 'Can you draw them?', b)

# ---------- game g1 ----------
N4 = ('Copenhagen|view', 'many|worlds', 'pilot|wave', 'objective|collapse'); C4 = ('#dcebf7', '#fdeecf', '#dff0dc', '#f3dfea')
def names(y): return ''.join(rect(20 + 192 * k, y, 180, 90, C4[k], 8) + lab(110 + 192 * k, y + 40, N4[k], 26) for k in range(4))
def crd(x, y, f=WHITE, w=96, h=66): return rect(x, y, w, h, f, 6) + thin(x + 14, y + 24, x + w - 14, y + 24, GREY, 4) + thin(x + 14, y + 42, x + w - 30, y + 42, GREY, 4)
save('setup.g1.0', 'Four names and one pile', names(120) + ''.join(rect(320 + 9 * k, 330 - 9 * k, 150, 105, WHITE, 8) for k in range(5)) + lab(431, 337, '24 cards,|shuffled', 27))
b = names(95) + rect(60, 270, 300, 190, WHITE, 10) + lab(210, 325, '\'The world divides|into branches.\'', 27) + lab(210, 430, 'front', 24, '#5d6475') + rect(450, 270, 300, 190, C4[1], 10) + lab(600, 345, 'Many worlds.', 30) + lab(600, 430, 'back', 24, '#5d6475') + arrow(372, 365, 438, 365, 7) + arrow(290, 262, 310, 195, 6, RED)
save('setup.g1.1', 'Read, say the name, turn it over', b)
b = names(95) + ''.join(crd(62 + 192 * k, 205 + 52 * j) for k, n in enumerate((3, 2, 3, 2)) for j in range(n)) + ''.join(crd(345 + 7 * k, 440 - 7 * k, '#fbd9d3', 120, 76) for k in range(4)) + lab(580, 470, 'tricky pile', 28, RED) + path('M335,475 Q250,460 250,400', w=6, col=RED) + arrow(251, 420, 250, 392, 6, RED) + lab(190, 515, 'one more try', 26, RED)
save('setup.g1.2', 'The tricky pile comes back once', b)
b = names(95) + ''.join(crd(62 + 192 * k, 205 + 50 * j) for k, n in enumerate((5, 4, 6, 5)) for j in range(n)) + lab(400, 560, '5 + 4 + 6 + 5 = 20 cards kept', 29, TEAL)
save('setup.g1.3', 'Count your cards', b)

# ---------- project p1 ----------
def nb(s, x=150, w=500): return page(x, 90, w, 450) + lab(x + w / 2 + 12, 135, s, 29)
save('setup.p1.0', 'Day 1', nb('the puzzle') + lab(235, 200, 'one electron:', 25, INK, 'start') + rect(470, 165, 130, 70, DARK, 3) + dot(550, 200, 6, YEL) + lab(235, 300, 'many electrons:', 25, INK, 'start') + screen(470, 260, 130, 80, 260, seed=2, r=2.2) + lab(235, 410, 'Copenhagen view', 27, BLUE, 'start') + lab(235, 455, 'I like:', 25, INK, 'start') + lab(235, 500, 'It bothers me:', 25, INK, 'start') + dashed([(330, 458), (610, 458)], GREY) + dashed([(425, 503), (610, 503)], GREY))
b = person(210, 230, 1.15, '#c9553d', arm=(70, 120)) + page(290, 340, 110, 130) + person(600, 215, 1.25, '#7d9c4a', '#8a5a3a', '#77706a', flip=-1) + path('M285,110 h240 q20,0 20,20 v60 q0,20 -20,20 h-200 l-50,30 l14,-32 q-20,-4 -20,-20 v-58 q0,-20 16,-20 Z', WHITE) + lab(405, 150, 'What is it doing|when nobody looks?', 24)
save('setup.p1.1', 'Day 2: ask the first person', b)
b = nb('pilot wave') + sine(230, 230, 340, 32, 4) + dot(400, 212, 12, RED) + lab(400, 310, 'the wave guides the electron', 25) + rect(215, 350, 400, 150, '#fdeecf', 8) + lab(415, 390, 'the second person said:', 26) + dashed([(240, 430), (590, 430)], GREY) + dashed([(240, 470), (590, 470)], GREY)
save('setup.p1.2', 'Day 3', b)
b = nb('what the four people said', 110, 580) + ''.join(rect(160 + 260 * (k % 2), 165 + 165 * (k // 2), 245, 145, C4[k], 8) + lab(282 + 260 * (k % 2), 200 + 165 * (k // 2), f'person {k + 1}', 26) + ''.join(dashed([(180 + 260 * (k % 2), 235 + 35 * j + 165 * (k // 2)), (385 + 260 * (k % 2), 235 + 35 * j + 165 * (k // 2))], GREY) for j in range(2)) for k in range(4))
save('setup.p1.3', 'Day 4: compare the answers', b + lab(412, 522, 'Is one of them close to an explanation?', 25, TEAL))
b = rect(90, 85, 620, 455, '#fffdf5', 6) + ''.join(rect(115 + 290 * (k % 2), 110 + 180 * (k // 2), 275, 165, C4[k], 8) + lab(252 + 290 * (k % 2), 146 + 180 * (k // 2), N4[k].replace('|', ' '), 26) + lab(135 + 290 * (k % 2), 195 + 180 * (k // 2), 'good:', 24, GREEN, 'start') + lab(135 + 290 * (k % 2), 240 + 180 * (k // 2), 'difficult:', 24, RED, 'start') for k in range(4)) + lab(390, 512, 'my own question: ?', 29, TEAL)
save('setup.p1.4', 'Day 5: the poster', b)

# ---------- challenge ch1 ----------
save('setup.ch1.0', 'The simple one', gapper(110, 260, 3, 580) + lab(400, 170, 'the gap', 27, RED) + arrow(400, 182, 400, 250, 4, RED, 12) + lab(190, 380, 'paper strips', 26) + arrow(195, 352, 179, 275, 3, INK, 12) + lab(590, 380, 'rubber band', 26) + arrow(620, 352, 638, 300, 3, INK, 12) + lab(400, 490, 'How steady is it?|Can you set it the same way again?', 27, TEAL))
b = rect(150, 110, 500, 340, '#d9b98a', 6) + rect(330, 210, 140, 140, '#fff6e0', 3) + rect(200, 190, 185, 180, '#7fb0dd', 4) + rect(397, 190, 185, 180, '#f0b27a', 4) + lab(290, 290, 'taped down', 25) + lab(492, 290, 'slides', 25) + arrow(620, 280, 555, 280, 7, RED) + ''.join(thin(x, 172, x, 190, INK, 4) for x in (582, 594, 606)) + lab(595, 160, '3 marks', 24) + lab(391, 420, 'the gap', 26, RED) + arrow(391, 398, 391, 362, 4, RED, 12) + lab(400, 500, 'The card behind has a window in it.', 27)
save('setup.ch1.1', 'One that slides', b)
b = pan(25, 110, 240, 380) + pan(280, 110, 240, 380) + pan(535, 110, 240, 380) + poly([(75, 200), (140, 180), (140, 380), (75, 400)], '#7fb0dd') + poly([(152, 180), (215, 200), (215, 400), (152, 380)], '#7fb0dd') + lab(145, 455, 'folded cards', 26)
b += ''.join(path(f'M{x},380 V200 q0,-22 20,-22 q20,0 20,22 V360 q0,15 -12,15 q-12,0 -12,-15 V220', w=7, col='#8b93a7') for x in (345, 400)) + lab(400, 455, 'paper clips', 26) + poly([(575, 180), (638, 180), (652, 400), (575, 400)], '#f0b27a') + poly([(674, 180), (737, 180), (737, 400), (660, 400)], '#f0b27a') + lab(655, 455, 'a V', 26)
save('setup.ch1.2', 'One of your own', b, 'These are only ideas. What is yours?')
save('setup.ch1.3', 'Compare your designs', table(40, 110, (180, 150, 200, 190), (90, 95, 95, 95), (('', 'steady?', 'can I set|it again?', 'weak point'), ('pencils', '', '', ''), ('sliding', '', '', ''), ('my own', '', '', '')), 26))

# ---------- flashcards ----------
save('term.1', 'An electron in an atom', cloud(400, 300, 700, 85, 4, '#7fb0dd', 4) + circ(400, 300, 12, RED) + lab(620, 180, 'nucleus', 27, RED) + arrow(575, 190, 420, 290, 4, RED, 14), 'Blue dots: where the electron may be found.')
save('term.2', 'A slit', rect(375 - 70, 110, 70, 400, '#f2c230', 6) + rect(385, 110, 70, 400, '#5b9bd5', 6) + arrow(560, 300, 395, 300, 5, RED) + lab(650, 308, 'the slit', 30, RED))
b = ''; 
for cx, c in ((270, BLUE), (530, GREEN)): b += ''.join(f'<circle cx="{cx}" cy="300" r="{r}" fill="none" stroke="{c}" stroke-width="4"/>' for r in range(40, 201, 40)) + dot(cx, 300, 9, c)
save('term.3', 'Two sets of rings meet', rect(40, 85, 720, 440, '#dff0f8', 20) + b + dot(400, 300 - math.sqrt(160 ** 2 - 130 ** 2), 13, RED) + dot(400, 300 + math.sqrt(160 ** 2 - 130 ** 2), 13, RED) + dot(400, 300 + math.sqrt(200 ** 2 - 130 ** 2), 13, RED) + dot(400, 300 - math.sqrt(200 ** 2 - 130 ** 2), 13, RED), 'Red: here crest meets crest.')
b = rect(40, 240, 290, 50, '#a08a6c', 4) + rect(470, 240, 290, 50, '#a08a6c', 4) + ''.join(line([(345, y), (455, y)], 5, f'stroke="{BLUE}"') for y in (120, 155, 190, 225)) + ''.join(path(f'M{400 - r},{290} A{r},{r} 0 0 0 {400 + r},{290}', w=5, col=BLUE) for r in (55, 95, 135, 175, 215)) + lab(185, 275, 'wall', 26) + lab(615, 275, 'wall', 26) + lab(560, 165, 'sound comes', 26)
save('term.12', 'Sound behind a doorway', b, 'Seen from above: it spreads out behind the opening.')
b = circ(400, 300, 170, '#f6e6d0') + ''.join(circ(x, y, 40, c) + (big(x, y + 15, '+', 44, WHITE) if c == RED else '') for x, y, c in ((400, 300, GREY), (400, 205, RED), (482, 255, GREY), (482, 348, RED), (400, 395, GREY), (318, 348, RED), (318, 255, GREY)))
save('term.13', 'Neutrons and protons', b, 'Grey: neutrons, no charge. Red with +: protons.')
save('term.20', 'The centre of an atom', cloud(400, 300, 900, 95, 6, '#a9c8e6', 4) + dot(400, 300, 5, RED) + arrow(590, 180, 412, 292, 4, RED, 14) + lab(660, 170, 'nucleus', 28, RED), 'Even this dot is far too big for it.')
save('term.26', 'A short wave and a long wave', pan(30, 90, 740, 200) + pan(30, 320, 740, 200) + curve(lambda x: 190 - 60 * math.exp(-((x - 230) / 26) ** 2) * math.cos((x - 230) / 9), 60, 430, 500, RED, 6) + lab(600, 180, 'its place: clear|wavelength: not clear', 25) + sine(60, 420, 380, 40, 9, BLUE, 6) + lab(605, 410, 'wavelength: clear|its place: not clear', 25))
save('term.27', 'A wave at a thin wall', rect(360, 130, 80, 360, '#a08a6c', 3) + tun(40, 310, 95, 18, 360, 80, 760) + lab(600, 240, 'a little is left', 27, BLUE) + lab(400, 528, 'thin wall', 26))
b = circ(330, 330, 130, '#f6e6d0') + ''.join(circ(330 + 62 * math.cos(a), 330 + 62 * math.sin(a), 36, c) for a, c in [(k * math.pi / 3, RED if k % 2 else GREY) for k in range(6)]) + circ(330, 330, 36, RED) + circ(620, 210, 20, AMB) + arrow(460, 280, 588, 222, 7, AMB) + lab(620, 130, 'a tiny particle|flies out', 26)
save('term.31', 'A nucleus breaks up by itself', b, 'Nobody can say when it will happen.')
fin = lambda x, y, l, r: f'<rect class="o" x="{x}" y="{y}" width="46" height="{l}" rx="23" fill="{SKIN}" transform="rotate({r} {x + 23} {y + l})"/>'
b = fin(300, 150, 170, -9) + fin(354, 120, 190, -2) + fin(410, 130, 185, 4) + fin(462, 165, 155, 11) + rect(298, 300, 212, 190, SKIN, 46) + f'<rect class="o" x="232" y="330" width="48" height="130" rx="24" fill="{SKIN}" transform="rotate(-42 300 440)"/>' + sun(95, 130, 42)
b += ''.join(dashed([(170, 150 + 70 * k), (740, 190 + 70 * k)], BLUE, 3) + ''.join(dot(200 + 130 * j + 25 * (k % 2), 152 + 70 * k + (30 + 130 * j + 25 * (k % 2)) * 40 / 570, 7, BLUE) for j in range(5)) for k in range(5))
save('term.42', 'Neutrinos go straight through', b, 'Blue dots: neutrinos from the Sun. They don\'t hurt.')
save('term.48', 'The top and the bottom of a wave', dashed([(60, 310), (740, 310)]) + sine(60, 310, 680, 110, 2, BLUE, 8) + dot(145, 200, 12, RED) + lab(145, 170, 'crest', 32, RED) + dot(315, 420, 12, GREEN) + lab(315, 475, 'trough', 32, GREEN))
save('term.49', 'Mass', circ(400, 230, 75, '#c5322b') + path('M360,172 Q392,230 360,288', w=5, col=WHITE) + path('M440,172 Q408,230 440,288', w=5, col=WHITE) + rect(260, 305, 280, 24, '#c9ced9', 6) + rect(290, 330, 220, 130, '#6b7a99', 12) + rect(330, 360, 140, 66, '#dff0d8', 6) + lab(400, 404, '160 g', 32), 'A scale tells you the mass of a cricket ball.')

# ---------- spotted ----------
b = bgd + path('M250,560 V180 q0,-45 42,-45 q42,0 42,45 V560 Z', SKIN) + path('M352,560 V170 q0,-45 42,-45 q42,0 42,45 V560 Z', SKIN) + ''.join(thin(x, 180, x, 520, '#0c1020' if k % 2 else '#f5dfa0', 2.5) for k, x in enumerate((337, 340, 343, 346, 349))) + dot(640, 190, 12, YEL) + line([(640, 205), (640, 470)], 8, f'stroke="{GREY}"') + lab(600, 130, 'far street lamp', 26, WHITE) + lab(600, 530, 'two fingers,|close to the eye', 26, WHITE) + lab(170, 300, 'thin dark|lines', 27, WHITE) + arrow(215, 330, 332, 350, 4, WHITE, 14)
save('spot.0', '', b + lab(400, 52, 'Look through the gap', 34, WHITE))
b = sun(130, 150, 58) + ''.join(arrow(215 + 30 * k, 190 - 26 * k + 40, 430 + 30 * k, 320 - 26 * k + 40, 5, AMB) for k in range(3)) + rect(420, 370, 200, 90, SKIN, 40) + ''.join(rect(590, 372 + 23 * k, 110, 21, SKIN, 10) for k in range(4)) + line([(200, 420), (440, 415)], 60, f'stroke="{SKIN}"') + lab(400, 530, 'This warmth began in the middle of the Sun.', 27)
save('spot.2', 'Sunlight on your hand', b)

# ---------- story ----------
sky = '<rect width="800" height="600" fill="#dfe7ea"/>'
def woman(x, y, s, arm=None, hat=True, flip=1):
    b = person(x, y, s, '#5d6f8f', SKIN2, '#5a3b25', flip, arm)
    b += path(f'M{x - 34 * s},{y + 110 * s} L{x - 44 * s},{y + 205 * s} H{x + 44 * s} L{x + 34 * s},{y + 110 * s} Z', '#5d6f8f') + (path(f'M{x - 44 * s},{y - 10 * s} H{x + 44 * s} Q{x + 30 * s},{y - 20 * s} {x + 27 * s},{y - 20 * s} Q{x + 22 * s},{y - 48 * s} {x},{y - 48 * s} Q{x - 24 * s},{y - 48 * s} {x - 27 * s},{y - 20 * s} Q{x - 32 * s},{y - 20 * s} {x - 44 * s},{y - 10 * s} Z', '#7b3f3a') if hat else circ(x - 27 * s * flip, y + 8 * s, 13 * s, '#5a3b25') + circ(x, y, 1, '#5a3b25'))
    return b
b = sky + rect(-10, 470, 820, 140, '#b9b3a6', 0) + rect(-10, 455, 820, 20, '#8f897b', 0) + rect(300, 190, 520, 220, '#3c5a4a', 10) + ''.join(rect(330 + 120 * k, 225, 86, 80, '#f5e3ac', 5) for k in range(4)) + ''.join(circ(x, 425, 32, '#4b4f5c') for x in (360, 450, 600, 690)) + rect(330, 95, 250, 56, '#fffdf5', 4) + lab(455, 134, 'LEIPZIG', 32) + line([(380, 95), (380, 40)], 5) + line([(530, 95), (530, 40)], 5)
b += woman(170, 235, 1.1, (40, 150)) + rect(185, 400, 86, 62, '#9a6a3c', 6) + path('M213,400 v-14 h30 v14', w=6, col='#5b3d20')
save('story.0', '', b + lab(600, 540, 'spring 1934', 30))
b = '<rect width="800" height="600" fill="#e9dfcf"/>' + rect(-10, 470, 820, 140, '#b08d62', 0) + rect(60, 90, 130, 70, '#cfe3ee', 4) + person(120, 220, 1.05, '#8a8f9c', SKIN2, '#c8a566', 1, (75, 95)) + person(560, 205, 1.05, '#5b7a58', SKIN2, '#4a3324', -1, (72, 100)) + circ(205, 318, 21, RED) + circ(478, 310, 21, '#3b6ea8')
b += poly([(190, 385), (500, 385), (540, 430), (150, 430)], '#2f7a5c') + line([(345, 350), (345, 430)], 6, f'stroke="{WHITE}"') + line([(185, 430), (185, 530)], 12) + line([(505, 430), (505, 530)], 12) + dot(330, 330, 8, WHITE) + woman(690, 225, 1.1, (40, 118), False, -1) + poly([(612, 330), (650, 320), (690, 332), (690, 385), (650, 373), (612, 383)], '#fffdf5') + line([(650, 320), (650, 373)], 3) + ''.join(thin(618, 342 + 10 * k, 643, 336 + 10 * k, GREY, 2) for k in range(4))
save('story.2', '', b + lab(400, 52, 'In the cellar of the institute', 30))
b = rect(215, 110, 370, 92, '#dcebf7', 10) + lab(400, 148, 'there are no|hidden numbers', 28) + rect(215, 400, 370, 92, '#fdeecf', 10) + lab(400, 438, 'the rule for adding up|hidden numbers', 27) + path('M600,160 Q720,290 610,425', w=8, col=RED) + arrow(630, 400, 606, 430, 8, RED) + path('M200,440 Q80,300 190,175', w=8, col=RED) + arrow(170, 200, 194, 168, 8, RED) + lab(725, 260, 'is|already|in', 26, RED) + lab(85, 340, 'is used|to prove', 26, RED)
save('story.3', 'A proof that goes in a circle', b)
# ---------- the things for a2 and a3 ----------
def sheet(x, y): return page(x - 50, y - 65, 100, 130) + ''.join(thin(x - 10, y + k, x + 38, y + k, '#b9c3d3', 3) for k in (-35, -10, 15, 40))
def pencil(x, y): return poly([(x - 60, y - 10), (x + 40, y - 10), (x + 66, y), (x + 40, y + 10), (x - 60, y + 10)], YEL) + poly([(x + 52, y - 5), (x + 66, y), (x + 52, y + 5)], INK) + rect(x - 76, y - 10, 18, 20, '#e79aa8', 3)
def ruler(x, y): return rect(x - 90, y - 20, 180, 40, '#f6dc7a', 3) + ''.join(thin(x - 78 + 13 * k, y - 20, x - 78 + 13 * k, y - (2 if k % 4 == 0 else 9), INK, 3) for k in range(13))
b = sine(50, 170, 170, 16, 2, ROPE, 13) + lab(135, 250, 'cotton rope,|3 metres', 25)
b += person(335, 95, .62) + lab(335, 270, 'a second|person', 25) + lab(430, 180, 'or', 27, RED)
b += rect(480, 110, 130, 18, WOOD, 4) + rect(490, 50, 14, 62, WOOD, 3) + rect(488, 128, 14, 100, WOOD, 3) + rect(588, 128, 14, 100, WOOD, 3) + arrow(655, 195, 610, 195, 5, RED) + lab(560, 270, 'a chair leg', 25)
b += ''.join(f'<ellipse cx="{676 + k * 12}" cy="120" rx="14" ry="40" fill="none" stroke="#7b8190" stroke-width="5"/>' for k in range(8)) + lab(715, 270, 'or a|slinky', 25)
b += sheet(200, 420) + lab(200, 525, 'paper', 25) + pencil(400, 420) + lab(400, 525, 'pencil', 25) + ruler(610, 420) + lab(610, 525, 'ruler', 25)
save('flow.a2', '', b)
b = sheet(210, 180) + lab(210, 290, 'paper', 27) + pencil(560, 180) + lab(560, 290, 'pencil', 27) + ruler(210, 420) + lab(210, 510, 'ruler', 27)
b += rect(510, 345, 100, 150, DARK, 12) + rect(522, 358, 76, 30, '#cfe8d5', 4) + ''.join(rect(523 + i * 27, 400 + j * 22, 20, 15, WHITE, 3) for i in range(3) for j in range(4)) + lab(560, 535, 'phone calculator', 27)
save('flow.a3', '', b)

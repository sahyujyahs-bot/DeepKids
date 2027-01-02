"""The pictures of sci.the-very-small.light-wave-or-packet.L4: cards, steps, story, flashcards and "spotted".
python3 app/build/drawings_py/rw_light_wave_or_packet_L4.py <out dir>   writes <key>.svg; render with render_svg.js and add
with app/build/add_drawing.py. The ripples, stripes and dots are worked out from the wave rules, not drawn by hand."""
import base64, io, math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, leaf, g
from l45_h4 import rect, path, dashed, thin, sine, sun, drop, stars
from l5_two_strands import big, TEAL
O = sys.argv[1]
W, CR, NIGHT, RED, VIO, BLU, GRN, YEL, AMB, GREY, SKIN, WALL = '#ffffff', '#fff6e0', '#1f2440', '#e0342b', '#8a3fd1', '#2f7fd0', '#3f9a4a', '#f6c744', '#e8a317', '#c9ced8', '#c68a5e', '#d8c9a8'
GLOW = '#fff0a8'
RNG = np.random.default_rng(7)
def save(key, title, body, foot=None, dark=False):
    c = CR if dark else INK
    t = big(400, 50, title, 34 if len(title) < 38 else 29, c) if title else ''
    f = big(400, 580, foot, 26 if len(foot) < 54 else 23, '#ffe08a' if dark else TEAL) if foot else ''
    bg = f'<rect width="800" height="600" fill="{NIGHT}"/>' if dark else ''
    s = wrap(bg + t + body + f)
    open(f'{O}/{key}.svg', 'w').write(s.replace('paint-order:stroke;stroke:#fff6e0;stroke-width:6px', 'stroke:none') if dark else s)
def arr(x1, y1, x2, y2, w=5, col=INK, h=17):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def both(x1, y1, x2, y2, w=4, col=INK): return arr((x1 + x2) / 2, (y1 + y2) / 2, x2, y2, w, col, 13) + arr((x1 + x2) / 2, (y1 + y2) / 2, x1, y1, w, col, 13)
def wv(x, y, L, amp, n, col, w=6, ph=0):
    return path(' '.join(f'{"M" if i == 0 else "L"}{x + L * i / 240:.1f},{y - amp * math.sin(2 * math.pi * n * i / 240 + ph):.1f}' for i in range(241)), w=w, col=col)
def pk(x, y, col, s=1, rot=90, n=3, amp=11, L=58): # one packet of light: a short squiggle with an arrow head, flying along rot
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{wv(-L / 2, 0, L, amp, n, col, 5)}{poly([(L / 2 + 20, 0), (L / 2, -10), (L / 2, 10)], col)}</g>'
def img(arr_, x, y, w, h, smooth=True):
    b = io.BytesIO(); Image.fromarray(arr_.astype('uint8')).save(b, 'PNG')
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" {"" if smooth else "style=" + chr(34) + "image-rendering:pixelated" + chr(34)} href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
def field(src, lam, w, h, fade=0, amp=None): # height of the water (or the wave of light) from several small sources
    yy, xx = np.mgrid[0:h, 0:w]; f = np.zeros((h, w))
    for (sx, sy) in src:
        r = np.hypot(xx - sx, yy - sy); f += np.cos(2 * np.pi * r / lam) / (1 + r * fade)
    return f / (amp or np.abs(f).max())
def tint(f, lo=(40, 110, 170), hi=(225, 245, 255)):
    t = np.clip((f + 1) / 2, 0, 1)[..., None]; return np.array(lo) * (1 - t) + np.array(hi) * t
def frame(x, y, w, h, c=INK): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{c}" stroke-width="4" rx="4"/>'
def torch(x, y, rot=0, s=1): return g(rect(-58, -18, 72, 36, RED, 8) + poly([(14, -18), (40, -30), (40, 30), (14, 18)], GREY) + rect(-34, -7, 22, 12, YEL, 3), x, y, s, rot)
def head(x, y, d=1, s=1, hair='#2a2030', open_=True): # a face from the side, looking right (d=1) or left
    b = f'<path class="o" d="M-46,58 L-40,20 Q-62,-60 0,-66 Q46,-62 46,-18 L60,8 L46,14 L46,36 Q44,50 18,48 L20,62 Z" fill="{SKIN}"/>'
    b += f'<path class="o" d="M-42,24 Q-72,-70 2,-78 Q44,-76 48,-34 Q10,-30 -6,-40 Q-10,0 -42,24Z" fill="{hair}"/>'
    b += el(30, -10, 9, 7, W) + dot(33, -10, 4) + el(-16, 2, 8, 12, SKIN)
    return f'<g transform="translate({x} {y}) scale({d * s} {s})">{b}</g>'
def kid(x, y, d=1, s=1, top=BLU, arm=None):
    b = rect(-26, 62, 60, 110, top, 18) + rect(-20, 166, 20, 70, '#3a3f55', 5) + rect(10, 166, 20, 70, '#3a3f55', 5)
    if arm: b += line([(6, 90), arm], 22, f'stroke="{INK}"') + line([(6, 90), arm], 15, f'stroke="{SKIN}"')
    return f'<g transform="translate({x} {y}) scale({d * s} {s})">{b}</g>' + head(x, y, d, s * .9)
def weave(x, y, w, h, n, col='#e58fa6', bg=W, t=None):
    st = w / n; t = t or st * .45; b = rect(x, y, w, h, bg, 2)
    for i in range(n): b += f'<rect x="{x + st * (i + .5) - t / 2:.1f}" y="{y}" width="{t:.1f}" height="{h}" fill="{col}"/>'
    for j in range(int(h / st)): b += f'<rect x="{x}" y="{y + st * (j + .5) - t / 2:.1f}" width="{w}" height="{t:.1f}" fill="{col}" opacity=".75"/>'
    return b + frame(x, y, w, h)
def cross(cx, cy, sp, n=2, r=13, rot=0, arms=((1, 0), (-1, 0), (0, 1), (0, -1))): # a lamp and its spots: each spot blue on the near side, red on the far side
    b = f'<circle cx="{cx}" cy="{cy}" r="{r * 2}" fill="{GLOW}" opacity=".25"/>' + dot(cx, cy, r, GLOW); c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for dx, dy in arms:
        ux, uy = dx * c - dy * s, dx * s + dy * c
        for k in range(1, n + 1):
            q = r * (.72 - .16 * k); e = q * (.5 + .28 * k)
            for off, col in ((-e, '#4a8ff0'), (e, '#f0503c'), (0, '#fff4c8')): b += f'<circle cx="{cx + ux * (sp * k + off):.1f}" cy="{cy + uy * (sp * k + off):.1f}" r="{q:.1f}" fill="{col}" opacity="{1 - .2 * k:.2f}"/>'
    return b
def sheet(x, y, w, h, rules=0): return rect(x, y, w, h, W, 4) + ''.join(thin(x + 20, y + 40 + k * 36, x + w - 20, y + 40 + k * 36, '#c8cfdc', 2) for k in range(rules))
def pencil(x, y, rot=-35, s=1): return g(rect(-60, -8, 110, 16, YEL, 3) + poly([(50, -8), (74, 0), (50, 8)], '#f3ddb5') + rect(-74, -8, 16, 16, '#f4a6b8', 3), x, y, s, rot)
def phone(x, y, s=1): return g(rect(-62, -120, 124, 240, '#3a4060', 18) + rect(-46, -104, 44, 76, '#22273f', 10) + circ(-24, -82, 11, '#6b7aa8') + circ(-24, -50, 11, '#6b7aa8') + circ(24, -84, 9, GLOW), x, y, s)
def bangle(x, y, rx, ry=None, film=None): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry or rx}" fill="{film or "none"}" stroke="{INK}" stroke-width="20"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry or rx}" fill="none" stroke="#d9a62e" stroke-width="12"/>'
def bowl(x, y, w=300, h=120): return f'<path class="o" d="M{x - w / 2},{y} Q{x - w / 2 + 20},{y + h} {x},{y + h} Q{x + w / 2 - 20},{y + h} {x + w / 2},{y} Z" fill="{GREY}"/>' + el(x, y, w / 2, w * .13, '#9fd3f2')
def hand(x, y, s=1, rot=0):
    b = rect(-42, -10, 84, 96, SKIN, 24)
    for dx, h in ((-36, 70), (-12, 88), (12, 92), (35, 76)): b += rect(dx - 11, -10 - h, 22, h + 24, SKIN, 11)
    return g(b + f'<g transform="translate(-36 52) rotate(-52)">{rect(-11, -70, 22, 76, SKIN, 11)}</g>', x, y, s, rot)
def lab(x, y, s, size=25, col=INK, a='middle'): return ''.join(big(x, y + k * (size + 6), t, size, col, a) for k, t in enumerate(s.split('|')))
def atom(x, y, r=26, seed=1, free=False): # a cloud of electrons round a small middle
    R = np.random.default_rng(seed); b = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#cfe0f5"/>'
    for _ in range(26):
        a, d = R.uniform(0, 6.28), r * math.sqrt(R.uniform(.06, 1)); b += dot(round(x + d * math.cos(a), 1), round(y + d * math.sin(a), 1), r * .07, '#4a78b8')
    return b + dot(x, y, r * .16, RED)
def stripes(x, y, w, h, lam, col=(255, 240, 168), env=1.0, vertical=True, n=400):
    u = (np.arange(n) - n / 2) / n * w; I = np.cos(np.pi * u / lam) ** 2 * np.sinc(u / (w * env)) ** 2
    a = np.array((31, 36, 64)) + (np.array(col) - np.array((31, 36, 64))) * I[:, None]; a = a[None] if vertical else a[:, None]
    return img(a, x, y, w if vertical else h, h if vertical else w)

# ---------- opening
def hook():
    b = img(tint(field([(190, 190)], 42, 380, 380, .012)), 10, 90, 380, 380) + frame(10, 90, 380, 380) + big(200, 510, 'a ripple spreads out in a ring', 25)
    b += rect(410, 90, 380, 380, '#f3e8d0', 4)
    for k in range(46):
        a = math.radians(RNG.uniform(-16, 16)); d = RNG.uniform(70, 330); b += dot(round(430 + d * math.cos(a), 1), round(280 + d * math.sin(a), 1), 6, '#b98a4a')
    b += arr(470, 190, 720, 130, 4, '#8a6a3a') + arr(470, 370, 720, 430, 4, '#8a6a3a')
    save('hook', 'Does light travel like this, or like this?', b + big(600, 510, 'grains of sand fly straight', 25))
hook()
save('intro.0', None, torch(110, 190, 22) + torch(110, 410, -22) + f'<path d="M148,184 L690,370 L672,440 L140,222Z M140,378 L672,160 L690,230 L148,416Z" fill="{GLOW}" opacity=".4"/>' + rect(690, 60, 26, 470, WALL, 3) + el(690, 405, 14, 46, GLOW) + el(690, 195, 14, 46, GLOW) + big(400, 130, 'where the beams cross,', 27, CR) + big(400, 164, 'nothing happens to them', 27, CR) + big(752, 300, 'wall', 25, CR), 'Two torches, two round spots on the wall', True)
save('summary', 'One lamp, looked at in two ways', rect(30, 90, 355, 400, '#11152b', 10) + rect(415, 90, 355, 400, '#11152b', 10) + cross(207, 290, 62, 2, 17) + ''.join(dot(round(592 + RNG.normal(0, 62), 1), round(290 + RNG.normal(0, 62), 1), 4, GLOW) for _ in range(150)) + big(207, 530, 'through a thin cloth', 26, CR) + big(592, 530, 'in a very dark photo', 26, CR), 'On the left many spots, on the right many dots', True)

# ---------- card 0: straight lines
def shadow():
    b = torch(110, 300) + rect(700, 80, 30, 440, WALL, 3) + f'<path d="M150,300 L700,90 L700,510Z" fill="{GLOW}" opacity=".3"/>'
    b += rect(700, 214, 30, 172, '#4a4636', 3) + f'<path d="M420,246 L700,214 L700,386 L420,354Z" fill="{NIGHT}"/>' + hand(420, 302, .62)
    for y in (120, 186): b += dashed([(152, 300), (696, y)], GLOW, 4) + dashed([(152, 300), (696, 600 - y)], GLOW, 4)
    return b + big(420, 440, 'hand', 27, CR) + big(600, 308, 'no light here', 24, CR) + big(715, 62, 'wall', 25, CR) + big(110, 365, 'torch', 25, CR)
save('expl.0.0', None, shadow(), 'Dashed lines: light goes straight past the hand to the wall', True)
b = dot(90, 300, 26, GLOW) + rect(380, 200, 34, 200, '#8a6a4a', 4) + rect(700, 80, 30, 440, WALL, 3) + rect(700, 145, 30, 310, '#4a4636', 3)
for a in range(-24, 25, 6):
    for k in range(1, 9):
        d = 62 * k + 20; x, y = 90 + d * math.cos(math.radians(a)), 300 + d * math.sin(math.radians(a))
        if x < 690 and not (x > 372 and abs(y - 300) < 104 * (x - 90) / 305 + 2): b += dot(round(x, 1), round(y, 1), 7, GLOW)
save('expl.0.1', 'If light were tiny balls', b + big(90, 370, 'lamp', 26, CR) + arr(470, 262, 420, 262, 4, CR) + big(480, 270, 'thing in the way', 24, CR, 'start') + big(560, 340, 'no balls: shadow', 25, '#9fb0e0'), 'The balls that miss it fly straight on to the wall', True)

# ---------- card 1: sound bends round a wall, light seems not to
b = '<defs><clipPath id="cl"><path d="M20,80 H400 V470 H20Z"/></clipPath><clipPath id="cr"><path d="M400,80 H780 V470 H400Z"/></clipPath></defs><g clip-path="url(#cl)">'
b += ''.join(f'<circle cx="170" cy="380" r="{r}" fill="none" stroke="{BLU}" stroke-width="5" opacity="{1 - r / 700:.2f}"/>' for r in range(46, 430, 46)) + '</g><g clip-path="url(#cr)">'
b += ''.join(f'<circle cx="400" cy="170" r="{r}" fill="none" stroke="{BLU}" stroke-width="5" opacity="{.75 - r / 900:.2f}"/>' for r in range(30, 420, 46)) + '</g>'
b += rect(384, 170, 32, 300, '#b98a5a', 3) + ''.join(arr(190, 380, 374, y, 6, AMB) for y in (270, 350, 430)) + dot(170, 380, 18, AMB) + circ(130, 380, 24, SKIN) + circ(620, 380, 24, SKIN)
save('expl.1.0', 'Seen from above: a wall between two friends', b + big(620, 438, 'you', 27) + big(135, 440, 'friend with a lamp', 23) + big(400, 440, '', 20) + lab(590, 505, 'blue: the sound bends|round the end of the wall', 25, BLU) + lab(200, 505, 'yellow: the light|stops at the wall', 25, '#a8700a') + big(470, 262, 'wall', 26))

# ---------- card 2: what a wave is
def axes(y=300): return thin(40, y, 760, y, '#9aa3b5', 3)
ph = math.pi / 2; X = [60 + 680 * k / 3 for k in range(4)]
b = axes(310) + wv(60, 310, 680, 90, 3, BLU, 8, ph) + dot(X[1], 220, 12, RED) + dot(X[2], 220, 12, RED) + dot((X[1] + X[2]) / 2, 400, 12, GRN)
b += both(X[1], 170, X[2], 170, 5, RED) + big((X[1] + X[2]) / 2, 148, 'one wavelength', 30, RED) + big(X[1] - 20, 205, 'crest', 29, RED, 'end') + big((X[1] + X[2]) / 2, 444, 'trough', 29, GRN) + big(400, 500, 'grey line: how high the water is when it is still', 25, '#5a6478')
save('expl.2.1', 'A ripple cut through and seen from the side', b, 'Wavelength: from one crest to the next crest')
b = ''
for k, (y, p) in enumerate(((180, math.pi / 2), (330, 0), (480, -math.pi / 2))):
    b += path(f'M30,{y + 60} ' + ' '.join(f'L{30 + 740 * i / 200:.0f},{y - 38 * math.sin(2 * math.pi * 2.5 * (i / 200 - 370 / 740) + p):.1f}' for i in range(201)) + f' L770,{y + 60} Z', '#bfe2f7', 4, BLU)
    yy = y - 38 * math.sin(p); b += leaf(400, yy - 8, 34, 13, 0) + dot(400 + (p - math.pi / 2) / (-2 * math.pi) * 296, y - 38, 10, RED)
b += thin(400, 110, 400, 530, '#9aa3b5', 2)
save('expl.2.0', 'The wave goes along, the leaf only bobs', b + big(150, 108, 'the same crest: red dot', 24, RED) + big(600, 108, 'a leaf on the water', 24, GRN), 'Three moments, one below the other')

# ---------- card 3: crossing
b = img(tint(field([(60, 60), (60, 320)], 36, 370, 380, .004)), 15, 90, 370, 380) + frame(15, 90, 370, 380) + arr(110, 180, 320, 330, 6, RED) + arr(110, 380, 320, 230, 6, RED)
b += rect(415, 90, 370, 380, W, 4)
for k in range(4): b += circ(440 + 36 * k, 130 + 36 * k, 14, RED) + circ(440 + 36 * k, 430 - 36 * k, 14, BLU)
b += poly([(620 + (52 if k % 2 else 24) * math.cos(k * math.pi / 8), 280 + (52 if k % 2 else 24) * math.sin(k * math.pi / 8)) for k in range(16)], YEL) + arr(675, 262, 750, 170, 5) + arr(675, 300, 750, 400, 5) + arr(620, 220, 600, 130, 5) + circ(755, 145, 14, RED) + circ(755, 425, 14, BLU) + circ(596, 108, 14, BLU)
save('expl.3.0', 'Ripples and marbles that cross', b + big(200, 510, 'ripples go through each other', 24) + big(600, 510, 'marbles hit and fly off', 24))

# ---------- card 4: light does bend a little
b = rect(0, 70, 800, 470, '#11152b', 0) + rect(60, 80, 22, 205, '#8a7a5a', 2) + rect(60, 315, 22, 215, '#8a7a5a', 2) + f'<path d="M82,292 L690,170 L690,430 L82,308Z" fill="{GLOW}" opacity=".32"/>' + f'<path d="M0,280 L70,296 L70,304 L0,320Z" fill="{GLOW}" opacity=".8"/>'
b += f'<path d="M352,284 L690,250 L690,350 L352,316Z" fill="#11152b"/>' + circ(350, 300, 16, '#9a7a5a') + rect(690, 90, 26, 430, WALL, 2) + rect(690, 244, 26, 112, '#26221a', 0)
for k, y in enumerate((232, 214, 200, 189)): b += rect(690, y, 26, 7, '#6a5f48', 0).replace('class="o"', '') + rect(690, 593 - y, 26, 7, '#6a5f48', 0).replace('class="o"', '')
save('expl.4.0', "Grimaldi's dark room, seen from the side", b + lab(150, 130, 'tiny hole in|the shutter', 24, CR) + lab(350, 360, 'thin rod', 25, CR) + lab(590, 308, 'shadow', 25, CR) + lab(500, 110, 'thin light and dark|lines beside the shadow', 23, GLOW) + arr(640, 125, 686, 190, 4, GLOW) + lab(752, 308, 'wall', 23, CR), 'Not to scale: the thin lines are only millimetres wide', True)
def gapwave(gap, lam=26, w=360, h=380):
    src = [(0, h / 2 - gap / 2 + (i + .5) * gap / max(1, int(gap / 4))) for i in range(max(1, int(gap / 4)))]
    yy, xx = np.mgrid[0:h, 0:w - 90]; f = np.zeros((h, w - 90), complex)
    for sx, sy in src: r = np.hypot(xx - sx + 1, yy - sy) + .1; f += np.exp(2j * np.pi * r / lam) * (xx + 6) / r / np.sqrt(r + 8)
    f = f.real * np.sqrt(xx + 30); f /= np.percentile(np.abs(f), 99.2)
    left = np.cos(2 * np.pi * (np.mgrid[0:h, 0:90][1] - 90) / lam); return tint(np.clip(np.hstack([left, f]), -1, 1))
b = ''
for x, gp in ((15, 190), (425, 26)):
    b += img(gapwave(gp), x, 90, 360, 380) + frame(x, 90, 360, 380) + rect(x + 82, 90, 16, 190 - gp / 2, '#8a6a4a', 2) + rect(x + 82, 280 + gp / 2, 16, 190 - gp / 2, '#8a6a4a', 2)
save('expl.4.1', 'Water waves from the left reach a gap', b + lab(195, 508, 'wide gap:|they go nearly straight on', 24) + lab(605, 508, 'gap as small as a wavelength:|they spread to all sides', 24))

# ---------- card 5: two slits
def slits2():
    h, w = 400, 520; f = field([(0, 158), (0, 242)], 24, w, h, .0); a = tint(f, (31, 36, 64), (255, 240, 168))
    b = img(a, 130, 90, 520, 400) + rect(114, 90, 16, 150, GREY, 2) + rect(114, 256, 16, 68, GREY, 2) + rect(114, 340, 16, 150, GREY, 2)
    for k in range(5): b += f'<rect x="{18 + 20 * k}" y="90" width="9" height="400" fill="{GLOW}" opacity=".8"/>'
    y = np.arange(400); d = np.hypot(520, y - 158) - np.hypot(520, y - 242); I = np.cos(np.pi * d / 24) ** 2
    col = np.array((31, 36, 64)) + (np.array((255, 240, 168)) - np.array((31, 36, 64))) * I[:, None]
    return b + img(col[:, None], 660, 90, 50, 400) + frame(660, 90, 50, 400, CR)
save('expl.5.0', 'Light through two thin slits', slits2() + big(755, 297, 'bright', 23, GLOW) + big(755, 222, 'dark', 23, CR) + lab(65, 520, 'light', 24, CR) + lab(128, 548, 'two slits', 24, CR) + big(400, 530, 'the two lots of waves cross', 24, CR) + big(685, 530, 'screen', 24, CR), None, True)
def add(x, same):
    b = rect(x, 80, 365, 430, W, 12) + big(x + 120, 118, 'from slit 1', 23, BLU) + wv(x + 20, 165, 325, 30, 2.5, BLU) + big(x + 120, 228, 'from slit 2', 23, GRN) + wv(x + 20, 275, 325, 30, 2.5, GRN, 6, 0 if same else math.pi) + thin(x + 20, 325, x + 345, 325, INK, 3) + big(x + 120, 360, 'together', 24, RED)
    return b + (wv(x + 20, 435, 325, 60, 2.5, RED, 8) if same else line([(x + 20, 435), (x + 345, 435)], 8, f'stroke="{RED}"'))
save('expl.5.1', 'What two waves make together', add(20, True) + add(415, False) + big(202, 545, 'crest on crest: bright', 25) + big(597, 545, 'crest on trough: dark', 25))
def paths(key, y2, n1, n2, t, foot):
    b = rect(60, 80, 18, 120, GREY, 2) + rect(60, 220, 18, 130, GREY, 2) + rect(60, 370, 18, 140, GREY, 2) + rect(700, 80, 24, 430, WALL, 2)
    for y, n, c in ((210, n1, '#6fb6ff'), (360, n2, '#7fdc8a')):
        L = math.hypot(622, y2 - y); a = math.degrees(math.atan2(y2 - y, 622)); b += f'<g transform="translate(78 {y}) rotate({a:.2f})">{wv(0, 0, L, 17, n, c, 5)}</g>'
    return b + dot(712, y2, 15, GLOW if n1 == n2 else '#11152b') + f'<circle cx="712" cy="{y2}" r="16" fill="none" stroke="{CR}" stroke-width="3"/>' + lab(150, 150, f'{n1} waves'.replace('.5', ' and a half'), 25, '#9fd0ff', 'start') + lab(150, 440, f'{n2} waves'.replace('.5', ' and a half'), 25, '#a8eeb0', 'start')
save('expl.5.2', 'Why the middle is bright', paths('', 285, 8, 8, '', '') + big(560, 470, 'bright', 28, GLOW), 'Same way to go: crest arrives with crest', True)
save('expl.5.3', 'Why there is a dark place next to it', paths('', 190, 8, 8.5, '', '') + big(560, 470, 'dark', 28, CR), 'Half a wave farther: crest arrives with trough. Not to scale.', True)

# ---------- card 6: cloth
b = rect(20, 90, 370, 400, '#11152b', 10) + rect(410, 90, 370, 400, '#11152b', 10) + f'<circle cx="205" cy="290" r="30" fill="{GLOW}" opacity=".25"/>' + dot(205, 290, 16, GLOW) + cross(595, 290, 66, 2, 16)
save('expl.6.0', 'A far lamp through thin cloth', b + lab(205, 522, 'what balls flying straight|would show', 24, CR) + lab(595, 522, 'what people see', 24, CR), None, True)
b = weave(30, 110, 330, 330, 6, '#e58fa6', '#fffdf5') + lab(195, 480, 'the cloth, much larger:|threads, with holes between', 24)
b += img(tint(field([(0, 60 + 52 * k) for k in range(5)], 26, 340, 330, .002), (70, 80, 120), (255, 244, 190)), 430, 110, 340, 330) + frame(430, 110, 340, 330) + ''.join(rect(420, y, 18, h, '#e58fa6', 2) for y, h in ((110, 50), *((180 + 52 * k - 0, 32) for k in range(4)), (388, 52)))
save('expl.6.1', 'Light spreads out from every hole', b + lab(600, 480, 'from the side: the light from|all the holes crosses and adds', 24))

# ---------- card 7: colour and wavelength
def ruler(y, per, x0=70): return ''.join(thin(x0 + 95 * k, y, x0 + 95 * k, y + (18 if k % 2 else 28), INK, 3) for k in range(8)) + thin(x0, y, x0 + 665, y, INK, 4)
b = wv(70, 190, 665, 48, 7 / 7, RED, 9, ph) + wv(70, 340, 665, 48, 7 / 4, VIO, 9, ph) + ruler(430, 0) + ''.join(big(70 + 95 * k, 484, str(k), 26) for k in range(8))
b += thin(735, 142, 735, 430, '#b9c0cc', 2) + thin(70 + 380, 292, 450, 430, '#b9c0cc', 2)
save('expl.7.0', 'One wave of red and one of violet', b + big(400, 118, 'red: 7 parts from crest to crest', 27, RED) + big(262, 275, 'violet: 4 parts', 27, VIO), 'Each part is one ten-thousandth of a millimetre')
b = stripes(60, 110, 680, 130, 98, (240, 60, 45), 1.1) + stripes(60, 320, 680, 130, 56, (165, 85, 240), 1.1) + frame(60, 110, 680, 130, CR) + frame(60, 320, 680, 130, CR)
save('expl.7.1', 'The same two slits, with two colours', b + big(400, 280, 'red light: wide apart', 27, '#ff9a8a') + big(400, 490, 'violet light: closer together', 27, '#d6a8ff'), 'Longer waves make wider stripes', True)

# ---------- card 8: soap film
def film(x, same, col, name):
    b = rect(x, 250, 350, 90, '#cfeaf8', 4) + arr(x + 40, 110, x + 120, 244, 5, col) + arr(x + 126, 244, x + 200, 118, 5, col) + line([(x + 122, 250), (x + 162, 338)], 4, f'stroke="{col}"') + line([(x + 162, 338), (x + 204, 250)], 4, f'stroke="{col}"') + arr(x + 204, 248, x + 282, 118, 5, col)
    return b + big(x + 206, 105, '1', 28) + big(x + 288, 105, '2', 28) + wv(x + 40, 430, 120, 16, 2, col, 5) + wv(x + 190, 430, 120, 16, 2, col, 5, 0 if same else math.pi) + big(x + 30, 438, '1', 24, INK, 'end') + big(x + 180, 438, '2', 24, INK, 'end') + big(x + 175, 500, name, 25, col)
save('expl.8.0', 'The skin of a soap film, cut through', film(20, False, RED, 'red: 1 and 2 cancel') + film(430, True, BLU, 'blue: 1 and 2 add up') + big(195, 304, '', 24) + big(600, 372, 'back of the film', 23) + big(190, 372, 'back of the film', 23), '1 bounces off the front, 2 bounces off the back')
def filmrgb(t, n=1.33): # colour reflected by a film t nanometres thick
    return [255 * (math.sin(2 * math.pi * n * t / l) ** 2) ** .9 for l in (640, 540, 455)]
th = np.linspace(10, 900, 380); col = np.array([filmrgb(t) for t in th])[:, None]
im = np.repeat(col, 380, 1); yy, xx = np.mgrid[0:380, 0:380]; mask = np.hypot(yy - 190, xx - 190) < 178; im[~mask] = (255, 246, 224)
b = img(im, 60, 110, 380, 380) + bangle(250, 300, 178) + poly([(560, 120), (570, 120), (612, 480), (540, 480)], '#9fd3f2')
save('expl.8.1', 'A soap film standing upright', b + lab(576, 105, 'the same film from the side', 24) + lab(700, 170, 'thin|at the top', 25) + lab(706, 430, 'thick at|the bottom', 25) , 'Every thickness adds up a different colour')

# ---------- card 9: the spot in the shadow
b = rect(0, 70, 800, 470, '#11152b', 0) + dot(40, 300, 10, GLOW) + f'<path d="M50,300 L330,175 L330,425Z" fill="{GLOW}" opacity=".3"/><path d="M330,175 L690,110 L690,490 L330,425 L330,375 L690,410 L690,190 L330,225Z" fill="{GLOW}" opacity=".3"/>' + rect(324, 225, 14, 150, '#b98a5a', 2) + rect(690, 90, 26, 420, WALL, 2) + rect(690, 192, 26, 216, '#26221a', 0)
b += arr(338, 226, 680, 296, 4, '#6fb6ff') + arr(338, 374, 680, 304, 4, '#6fb6ff') + dot(703, 300, 10, GLOW)
save('expl.9.0', 'Round the rim and into the middle', b + lab(331, 420, 'round disc', 25, CR) + lab(600, 374, 'shadow', 25, CR) + lab(730, 300, 'spot', 25, GLOW, 'start') + lab(70, 250, 'small lamp', 24, CR), 'Blue: from every place on the rim it is equally far to the middle', True)

# ---------- card 10: a wave of what
def em(y=290):
    b = thin(70, y, 740, y, '#9aa3b5', 3) + wv(80, y, 600, 110, 2, RED, 6)
    for i in range(1, 32):
        x = 80 + 600 * i / 32; h = 110 * math.sin(2 * math.pi * 2 * i / 32)
        if abs(h) > 12: b += thin(x, y, x, y - h, '#f0a8a0', 3) + thin(x, y, x - h * .42, y + h * .42, '#a8c8f0', 3)
    b += path(' '.join(f'{"M" if i == 0 else "L"}{80 + 600 * i / 200 - 46 * math.sin(4 * math.pi * i / 200):.1f},{y + 46 * math.sin(4 * math.pi * i / 200):.1f}' for i in range(201)), w=6, col=BLU)
    return b + arr(690, y, 765, y, 6)
save('expl.10.0', 'A wave of electric and magnetic effects', em() + big(235, 150, 'electric: up and down', 26, RED) + big(300, 440, 'magnetic: towards you and away from you', 26, BLU) + big(735, 335, 'this way', 24), 'Each keeps the other going')
b = ''
for k, (n, s, c) in enumerate((('radio waves', 'metres', '#9aa3b5'), ("Bose's waves", '5 millimetres', AMB), ('infrared (warms your skin)', 'a hundredth of a millimetre', RED), ('light that we see', 'half a thousandth of a millimetre', '#2f7a3a'), ('ultraviolet', 'a little shorter still', VIO), ('X-rays', 'as small as an atom', INK))):
    y = 125 + 76 * k; b += wv(40, y, 180, 22, (1, 2, 4, 7, 11, 18)[k], c, 4) + big(250, y + 9, n, 25, c, 'start') + big(780, y + 9, s, 22, INK, 'end') if k not in (2, 3) else wv(40, y, 180, 22, (1, 2, 4, 7)[k], c, 4) + big(250, y - 6, n, 25, c, 'start') + big(780, y + 24, s, 22, INK, 'end')
save('expl.10.1', 'The same kind of wave, long and short', b, 'From crest to crest. The pictures are not to scale.')

# ---------- card 11: electrons knocked out
b = rect(40, 300, 420, 220, '#b9c3d3', 8) + circ(590, 330, 150, W) + line([(390, 360), (452, 280)], 4) + circ(370, 385, 26, 'none').replace('fill="none"', 'fill="none"') + ''.join(atom(510 + 80 * i, 250 + 80 * j, 36, i * 3 + j) for i in range(3) for j in range(3))
save('expl.11.0', 'A piece of metal, and what it is made of', b + big(250, 290, 'metal', 27) + lab(590, 512, 'blue dots: electrons|round the atoms', 25), None)
def plate(x, cols, n, out, name):
    b = rect(x, 420, 340, 60, '#b9c3d3', 6)
    for k in range(n): b += pk(x + 340 * (k + .5) / n, 150 + (k % 3) * 46, cols, .8, 90)
    for k in range(out): b += circ(x + 90 + 150 * k, 375, 12, BLU) + arr(x + 102 + 150 * k, 362, x + 132 + 150 * k, 322, 4, BLU, 12)
    return b + lab(x + 170, 520, name, 25, cols)
def wavelight(x, col, amp, n, name, out):
    b = rect(x, 420, 340, 60, '#b9c3d3', 6)
    for k in range(3): b += f'<g transform="translate({x + 70 + 100 * k} 110) rotate(90)">{wv(0, 0, 270, amp, n, col, 5)}{poly([(300, 0), (272, -11), (272, 11)], col)}</g>'
    for k in range(out): b += circ(x + 120 + 100 * k, 372, 12, BLU) + arr(x + 126 + 100 * k, 358, x + 142 + 100 * k, 312, 4, BLU, 12)
    return b + lab(x + 170, 520, name, 25, col)
save('expl.11.1', 'What Lenard and others measured', wavelight(30, VIO, 10, 7, 'dim violet light:|electrons come out at once', 2) + wavelight(430, RED, 30, 4, 'bright red light:|no electron comes out', 0) + big(340, 300, '', 23) + big(400, 405, '', 20))

# ---------- card 12: packets
def blocks(x, y, n, col, w=54, h=38): return ''.join(rect(x, y - h * (k + 1), w, h, col, 3) for k in range(n))
b = blocks(120, 470, 4, '#f08a80') + blocks(370, 470, 5, GREY) + blocks(620, 470, 7, '#bd8cf0') + line([(60, 280), (740, 280)], 4, f'stroke="{INK}"').replace('/>', ' stroke-dasharray="10 10"/>') + thin(40, 470, 760, 470, INK, 4)
save('expl.12.0', 'How much energy is in one packet?', b + lab(147, 505, 'red packet:|4 blocks', 25, RED) + lab(397, 505, 'to get out of this|metal: 5 blocks', 24) + lab(647, 505, 'violet packet:|7 blocks', 25, VIO))
b = plate(30, VIO, 2, 2, 'dim: 2 packets,|2 electrons') + plate(430, VIO, 6, 0, 'brighter: 6 packets,|6 electrons') + ''.join(circ(455 + 58 * k, 378, 11, BLU) + arr(460 + 58 * k, 364, 470 + 58 * k, 335, 3.5, BLU, 10) for k in range(6))
b = b.replace('translate(', 'translate(')
save('expl.12.1', 'Brighter violet light: more packets, same size', b)

# ---------- card 13: trickle and glow star
def star(x, y, r, f, glow=False):
    p = [(round(x + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5), 1), round(y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5), 1)) for k in range(10)]
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.5}" fill="#c8f59a" opacity=".35"/>' if glow else '') + poly(p, f)
def pail(x, lv, t):
    y = 430 - lv; return f'<path d="M{x + 30 - lv * .16:.0f},{y} L{x + 150 + lv * .16:.0f},{y} L{x + 150},430 L{x + 30},430Z" fill="#7cc4ee"/>' + line([(x, 250), (x + 30, 430), (x + 150, 430), (x + 180, 250)], 6) + rect(x + 74, 130, 32, 26, GREY, 4) + thin(x + 90, 158, x + 90, y, BLU, 4) + big(x + 90, 480, t, 26)
save('expl.13.0', 'A thin trickle of water', pail(50, 30, 'after 1 minute') + pail(310, 90, 'after 3 minutes') + pail(570, 176, 'after 6 minutes'), 'However thin the trickle, the bucket fills if you wait')
b = rect(20, 90, 370, 400, '#11152b', 10) + rect(410, 90, 370, 400, '#11152b', 10) + pk(120, 180, '#6fa0ff', 1.1, 60) + pk(290, 180, '#6fa0ff', 1.1, 120) + star(205, 370, 62, '#c8f59a', True) + ''.join(pk(450 + 48 * k, 150 + (k % 2) * 80, '#ff6a5a', .75, 90, 2, 12, 60) for k in range(7)) + star(595, 370, 62, '#5a6a58')
save('expl.13.1', 'A glow star under two lights', b + big(205, 525, 'a little blue light: glows', 25, CR) + big(595, 525, 'a lot of red light: dark', 25, CR), None, True)

# ---------- card 14: the camera chip
def scene(): # a small picture to photograph: a diya on a table at night
    im = Image.new('L', (120, 90), 26); d = ImageDraw.Draw(im); d.rectangle((0, 66, 120, 90), fill=60); d.ellipse((32, 20, 88, 76), fill=95); d.pieslice((36, 40, 84, 78), 0, 180, fill=165); d.polygon([(60, 26), (68, 46), (60, 58), (52, 46)], fill=255); return np.array(im) / 255
SC = scene()
def shot(m): c = RNG.poisson(SC * m); return np.clip(c / max(1, np.percentile(c, 99.3)), 0, 1)
def shotimg(m, x, y, w, h): a = shot(m)[..., None]; return img(np.array((18, 20, 40)) + (np.array((255, 226, 150)) - np.array((18, 20, 40))) * a, x, y, w, h, False) + frame(x, y, w, h)
b = ''
hit = {(0, 1): 1, (1, 3): 3, (2, 0): 1, (2, 2): 2, (3, 4): 1}
for i in range(4):
    for j in range(5):
        b += rect(150 + 80 * j, 230 + 70 * i, 80, 70, '#dfe5ee', 0)
        for k in range(hit.get((i, j), 0)): b += circ(172 + 80 * j + 20 * k, 265 + 70 * i, 8, BLU)
b += pk(270, 150, AMB, .8, 90) + pk(430, 160, AMB, .8, 90) + pk(510, 130, AMB, .8, 90)
save('expl.14.0', 'A small piece of a camera chip', b + lab(660, 150, 'packets of light|coming in', 24, '#a8700a') + lab(672, 350, 'blue dots: the|electrons that|were set free', 24, BLU), 'Each square counts its own electrons')
save('expl.14.1', 'The same diya in less and more light', ''.join(shotimg(m, 15 + 262 * k, 150, 246, 246) + lab(138 + 262 * k, 440, t, 25) for k, (m, t) in enumerate(((1.2, 'very few packets|in each square'), (9, 'more packets'), (400, 'very many packets')))), 'With few packets the picture is grainy')

# ---------- card 15: Raman
def raman():
    b = rect(330, 200, 150, 200, '#d8f0e4', 12) + rect(360, 170, 90, 32, '#a9794a', 4) + line([(30, 300), (400, 300)], 9, f'stroke="{GRN}"') + dot(405, 300, 9)
    for a in (-62, -35, 35, 62): b += arr(405 + 18 * math.cos(math.radians(a)), 300 + 18 * math.sin(math.radians(a)), 405 + 250 * math.cos(math.radians(a)), 300 + 205 * math.sin(math.radians(a)), 6, GRN)
    return b + arr(425, 300, 690, 300, 3, '#c9a200', 14)
save('expl.15.0', 'Green light going into a clear liquid', raman() + big(150, 275, 'green light in', 25, GRN) + lab(680, 130, 'most of it comes|out still green', 24, GRN) + lab(655, 335, 'a very little comes|out yellower', 24, '#8a7000') + big(405, 440, 'liquid', 25))
def molecule(x, y, s=1, sh=0): return g(line([(-50, 30), (0, -16), (50, 30)], 9) + circ(0, -16, 30, RED) + circ(-54, 34, 22, W) + circ(54, 34, 22, W) + (f'<path d="M-92,16 q-14,20 0,40 M92,16 q14,20 0,40 M-104,8 q-20,28 0,56 M104,8 q20,28 0,56" fill="none" stroke="{INK}" stroke-width="4"/>' if sh else ''), x, y, s)
save('expl.15.1', 'One packet and one molecule', pk(110, 290, GRN, 1.6, 0) + molecule(400, 290, 1.15, 1) + pk(670, 290, '#c9a200', 1.4, 0, 2) + big(110, 210, 'comes as green', 25, GRN) + lab(675, 180, 'leaves yellower, with|a little less energy', 24, '#8a7000') + lab(400, 400, 'the molecule keeps one step|of energy and shakes', 25), None)

# ---------- card 16: one packet at a time
def dots(n, w, h, lam=52):
    out = []
    while len(out) < n:
        u, v = RNG.uniform(-w / 2, w / 2), RNG.uniform(0, h)
        if RNG.uniform() < math.cos(math.pi * u / lam) ** 2 * np.sinc(u / w / 1.1) ** 2: out.append((u + w / 2, v))
    return out
b = ''
for k, (n, t, r) in enumerate(((10, '10 packets', 5), (200, '200 packets', 3), (4000, '4,000 packets', 1.5))):
    x = 15 + 262 * k; b += rect(x, 100, 246, 360, '#0d1022', 4) + ''.join(f'<circle cx="{x + 4 + u:.1f}" cy="{104 + v:.1f}" r="{r}" fill="{GLOW}"/>' for u, v in dots(n, 238, 352)) + big(x + 123, 500, t, 27, CR)
save('expl.16.1', 'Where the packets landed', b, 'Each dot is one packet. The places are worked out by chance.', True)
b = rect(60, 260, 70, 80, GREY, 10) + dot(135, 300, 10, GLOW) + rect(330, 80, 18, 185, GREY, 2) + rect(330, 285, 18, 30, GREY, 2) + rect(330, 335, 18, 185, GREY, 2) + rect(660, 90, 30, 420, WALL, 2) + pk(225, 300, GLOW, 1, 0) + dot(672, 210, 8, RED)
save('expl.16.0', 'So little light that the packets come one by one', b + lab(95, 375, 'very weak|lamp', 25, CR) + lab(338, 548, 'two slits', 25, CR) + lab(500, 180, 'this one|landed here', 24, '#ff9a8a') + arr(580, 200, 655, 209, 4, '#ff9a8a') + lab(500, 380, 'the next one is|on its way only after that', 23, CR) + lab(740, 300, 'screen', 23, CR), None, True)

# ---------- card 17, 18
def two(x, t, col, items): return rect(x, 85, 370, 430, W, 14) + big(x + 185, 130, t, 28, col) + ''.join(big(x + 64, 192 + 66 * k, n, 24, INK, 'start') + dot(x + 36, 184 + 66 * k, 10, col) for k, n in enumerate(items))
save('expl.17.0', 'All the clues, in two lists', two(20, 'explained by waves', BLU, ('beams that cross', 'dark stripes', 'spots through cloth', 'soap film colours', 'spot in a shadow')) + two(410, 'explained by packets', AMB, ('electrons out of metal', 'the glow star', 'dots on a camera', 'a solar cell')), 'Left: light on its way. Right: light given out or caught.')
b = dot(90, 290, 30, GLOW) + rect(690, 130, 30, 320, WALL, 2) + dot(700, 230, 12, RED) + f'<path d="M140,290 L670,140 L670,440Z" fill="#3a4470"/>' + ''.join(f'<path d="M{150 + 75 * k},{290 - 20 * k} Q{168 + 75 * k},290 {150 + 75 * k},{290 + 20 * k}" fill="none" stroke="#8fb0ff" stroke-width="5"/>' for k in range(1, 7)) + big(420, 312, '?', 80, CR)
save('expl.18.0', 'What we know, and what we do not', b + lab(110, 385, 'the lamp gives|whole packets', 25, GLOW) + lab(400, 490, 'on the way: wave rules say|where it may land', 25, '#a8c0ff') + lab(690, 490, 'caught: one|whole packet', 24, '#ff9a8a'), None, True)

# ---------- card 19, 20
b = rect(15, 85, 375, 400, '#eaf6df', 12) + leaf(200, 370, 165, 62, -8, '#4f9a3a') + pk(110, 170, RED, .9, 75) + pk(200, 200, BLU, .9, 80) + pk(300, 170, RED, .9, 100) + rect(410, 85, 375, 400, '#e6eefa', 12)
for k in range(5): b += rect(450, 270 + 40 * k, 295, 16, '#3a3040', 3)
b += arr(480, 130, 540, 262, 5, BLU) + arr(546, 262, 606, 130, 5, BLU) + line([(552, 290), (566, 306)], 4, f'stroke="{BLU}"') + arr(572, 302, 660, 130, 5, BLU)
save('expl.19.0', 'A leaf and a feather meet the same light', b + lab(200, 520, 'the leaf takes in|packets, one by one', 25) + lab(598, 520, 'thin layers in the feather:|blue waves add up', 25))
b = rect(290, 110, 200, 400, '#3a4060', 24) + el(300, 300, 34, 82, '#cfeaf8') + f'<path d="M330,226 L440,290 L440,310 L330,374Z" fill="{GLOW}" opacity=".5"/>' + rect(440, 240, 24, 120, '#5fae7a', 2) + ''.join(wv(40, y, 190, 12, 4, AMB, 5) for y in (250, 300, 350)) + ''.join(pk(405, y, GLOW, .45, 0) for y in (275, 300, 325))
save('expl.20.0', 'A phone camera cut open from the side', b + lab(140, 420, 'light comes in', 25) + lab(140, 150, 'thin coat on the lens:|waves cancel', 24, BLU) + arr(215, 190, 272, 250, 4, BLU) + lab(640, 290, 'chip: counts|packets', 26, GRN) + arr(560, 300, 474, 300, 4, GRN))

# ---------- experiment 1
def room(b, foot=None, t=None, key=None): save(key, t, rect(0, 470, 800, 130, '#2c3354', 0) + b, foot, True)
b = phone(250, 310, 1.45) + poly([(222, 128), (352, 132), (348, 248), (226, 242)], '#dfe5ee') + dot(285, 188, 5) + ''.join(rect(x, y, 40, 18, '#e8d9a0', 2) for x, y in ((208, 122), (328, 124), (206, 234), (326, 238)))
save('setup.e1.0', 'Step 1. The pinhole lamp', b + lab(605, 180, 'one tiny hole, pricked|by a grown-up', 25) + arr(440, 180, 298, 187, 4) + lab(605, 290, 'foil over the torch light,|taped on all sides', 25) + arr(435, 285, 352, 225, 4) + lab(605, 420, 'back of the phone', 26))
def viewer(cloth=True, x=640):
    b = kid(x, 250, -1, 1, BLU, (70, 20) if cloth else None) + rect(60, 330, 110, 190, '#7a5a3a', 4) + rect(100, 216, 30, 114, '#3a4060', 5) + dot(134, 240, 7, GLOW) + f'<circle cx="134" cy="240" r="18" fill="{GLOW}" opacity=".3"/>'
    return b + (poly([(x - 118, 180), (x - 108, 176), (x - 108, 300), (x - 118, 304)], '#f4a6b8') if cloth else '')
room(viewer() + both(180, 400, 590, 400, 4, CR) + big(385, 440, 'at least 3 metres', 28, CR) + both(526, 150, 590, 150, 4, CR) + big(560, 128, 'one hand-span', 24, CR) + big(490, 320, 'cloth', 25, CR), None, 'Step 2. Look at the far lamp through the cloth', 'setup.e1.1')
save('setup.e1.2', 'Step 3. Draw what you see', sheet(180, 90, 440, 410) + rect(230, 140, 340, 310, '#f4f6fa', 4) + dot(400, 295, 12) + lab(400, 250, 'the lamp', 25) + pencil(650, 430, 215) + big(400, 560, 'Where are the spots? Draw them round the dot.', 27, TEAL))
b = ''.join(rect(30 + 255 * k, 110, 230, 230, W, 6) + dot(145 + 255 * k, 225, 10) + weave(90 + 255 * k, 385, 110, 90, n, c) + big(145 + 255 * k, 515, t, 26) for k, (n, c, t) in enumerate(((8, '#6fa8dc', 'first cloth'), (13, '#7ab648', 'second cloth'), (5, '#e58fa6', 'third cloth'))))
save('setup.e1.3', 'Step 4. One box for each cloth', b, 'The lamp, the distance and your place stay the same')
b = rect(20, 90, 340, 400, '#8a6a4a', 6) + rect(40, 110, 300, 360, '#cfeaf8', 2) + thin(190, 110, 190, 470, '#8a6a4a', 10) + weave(100, 190, 180, 160, 12, '#e58fa6') + hand(300, 380, .7, -30) + g(weave(-85, -85, 170, 170, 9, '#6fa8dc'), 590, 260, 1, 45) + f'<path d="M500,120 A165,165 0 0 1 690,125" fill="none" stroke="{RED}" stroke-width="6"/>' + arr(680, 118, 704, 142, 6, RED)
save('setup.e1.4', 'Step 5. How close are the threads?', b + big(190, 530, 'hold it against the window', 25) + lab(590, 440, 'then turn one cloth until|a corner points up, and|look at the lamp again', 25))
save('setup.e1.5', 'Step 6. Three sentences', sheet(150, 90, 500, 410) + ''.join(big(180, 160 + 120 * k, t, 29, TEAL, 'start') + thin(180, 205 + 120 * k, 620, 205 + 120 * k, '#c8cfdc', 3) for k, t in enumerate(('I thought that …', 'I saw that …', 'I think it happens because …'))) + pencil(690, 420, 215))

# ---------- activity 1: the two-finger slit
def fingers(x, y, gap, s=1): return g(rect(-46 - gap / 2, -150, 46, 300, SKIN, 22) + rect(gap / 2, -150, 46, 300, SKIN, 22) + el(-23 - gap / 2, -128, 13, 16, '#f0c8a8') + el(23 + gap / 2, -128, 13, 16, '#f0c8a8'), x, y, s)
b = kid(620, 250, -1, 1, GRN, (74, 14)) + g(fingers(0, 0, 4, .36), 548, 226) + rect(60, 330, 150, 190, '#7a5a3a', 4) + rect(80, 270, 110, 60, '#22273f', 6) + dot(175, 300, 7, '#ff5a4a') + f'<circle cx="175" cy="300" r="16" fill="#ff5a4a" opacity=".3"/>'
room(b + both(215, 400, 560, 400, 4, CR) + big(400, 440, 'about 3 metres or more', 27, CR) + lab(135, 218, 'a box with|one tiny light', 25, CR) + lab(450, 150, 'two fingers close|to one eye', 25, CR), None, 'Step 1. A tiny light, far away', 'setup.a1.0')
b = ''.join(fingers(150 + 250 * k, 300, gp, 1) + big(150 + 250 * k, 510, t, 27) for k, (gp, t) in enumerate(((26, 'a wide gap'), (12, 'narrower'), (4, 'nearly shut'))))
save('setup.a1.1', 'Step 2. Squeeze the gap slowly', b, 'Look at the tiny light through the gap all the time')
save('setup.a1.2', 'Step 3. Three boxes', ''.join(rect(30 + 255 * k, 130, 230, 260, W, 6) + dot(145 + 255 * k, 260, 9, RED) + big(145 + 255 * k, 435, t, 26) for k, t in enumerate(('wide gap', 'narrower', 'nearly shut'))) + pencil(640, 500, 200), 'The red dot is the light. Draw what it turned into.')

# ---------- activity 2: soap film
b = bowl(300, 300, 400, 170) + bangle(300, 215, 92, 30) + arr(480, 250, 480, 150, 6, TEAL) + hand(440, 205, .6, -90) + g(el(0, 0, 30, 18, GREY) + rect(28, -6, 90, 12, GREY, 5), 600, 380) + g(rect(-30, -60, 60, 120, '#bfe8c8', 12) + rect(-12, -86, 24, 28, GRN, 5), 690, 250)
save('setup.a2.0', 'Step 1. Dip the bangle and lift it slowly', b + lab(300, 515, '1 cup of water with|2 teaspoons of dish liquid', 26) + big(655, 430, 'teaspoon', 24) + big(690, 345, 'dish liquid', 24))
b = rect(30, 90, 190, 300, '#8a6a4a', 4) + rect(46, 106, 158, 268, '#cfeaf8', 2) + thin(125, 106, 125, 374, '#8a6a4a', 8) + kid(330, 250, 1, 1, AMB, (110, 60)) + bangle(500, 285, 26, 74, '#eaf4fb') + rect(620, 110, 150, 380, '#33384f', 4) + bowl(500, 440, 150, 60)
save('setup.a2.1', 'Step 2. Hold the film upright and watch it', b + big(125, 425, 'window', 25) + lab(500, 180, 'film', 25) + lab(695, 260, 'something|dark behind|the film', 24, CR), 'You see the window shining in the film. That is the light to watch.')
b = sheet(40, 90, 330, 400) + f'<circle cx="205" cy="280" r="120" fill="none" stroke="{INK}" stroke-width="6"/>' + pencil(330, 430, 215, .9) + circ(590, 280, 140, '#dfe3ec') + f'<circle cx="590" cy="280" r="96" fill="none" stroke="#b9c0cc" stroke-width="3"/>' + circ(590, 280, 42, '#c3c9d6') + circ(590, 280, 20, CR)
save('setup.a2.2', 'Step 3. Draw the film, then tilt a CD', b + big(205, 530, 'colour in what you saw', 25) + big(590, 470, 'shiny side up, near the window', 24) + f'<path d="M470,150 A180,180 0 0 1 700,145" fill="none" stroke="{RED}" stroke-width="6"/>' + arr(690, 138, 716, 160, 6, RED))
b = rect(330, 110, 110, 380, '#cfeaf8', 4) + arr(60, 180, 322, 250, 6, AMB) + arr(322, 262, 60, 340, 6, AMB) + line([(332, 254), (436, 284)], 4, f'stroke="{AMB}"') + line([(436, 284), (332, 314)], 4, f'stroke="{AMB}"') + arr(324, 318, 60, 400, 6, AMB)
save('setup.a2.3', 'Step 4. The film from the side, much larger', b + big(190, 160, 'light comes in', 25) + big(60, 322, '1', 30) + big(60, 448, '2', 30) + lab(620, 210, 'wave 1 bounces|off the front', 26) + lab(620, 330, 'wave 2 bounces|off the back', 26), 'Wave 2 has gone a little farther than wave 1')

# ---------- activity 3: rice camera
def grid(x, y, s, n=4, f=W): return ''.join(rect(x + s * i, y + s * j, s, s, f, 0) for i in range(n) for j in range(n))
def rice(x, y, r): return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="13" ry="5" fill="#fff" stroke="{INK}" stroke-width="2" transform="rotate({r:.0f} {x:.0f} {y:.0f})"/>'
tray = rect(60, 90, 420, 420, '#a9b4c6', 20) + rect(80, 110, 380, 380, '#dfe5ee', 10) + grid(110, 140, 80)
save('setup.a3.0', 'Step 1. Your camera chip', tray + both(110, 125, 190, 125, 3, RED) + lab(640, 150, 'each square:|5 centimetres', 27, RED) + lab(640, 290, 'one square = one tiny|square of the chip', 25) + lab(640, 420, 'one grain = one|packet of light', 25) + rice(640, 495, 20))
def dropstep(key, t, n, foot):
    save(key, t, tray + hand(270, 200, .8, 180) + ''.join(rice(270 + RNG.uniform(-45, 45), 320 + RNG.uniform(0, 90), RNG.uniform(0, 180)) for _ in range(n)) + both(520, 200, 760, 200, 6, TEAL) + lab(640, 255, 'move your hand over|all of the grid', 25) + lab(640, 380, 'a grain that lands outside|is picked up and|dropped again', 24), foot)
dropstep('setup.a3.1', 'Step 2. A dim picture: 10 grains', 3, 'From 30 centimetres up, without aiming. Then count each square.')
dropstep('setup.a3.2', 'Step 3. A bright picture: 100 grains', 16, 'In small pinches, without aiming. Then count each square.')
b = ''.join(rect(90 + 130 * k, 130, 130, 110, f'rgb({v},{v},{v + 4})', 0) + big(155 + 130 * k, 285, t, 26) for k, (v, t) in enumerate(((40, '0 grains'), (100, 'few'), (150, 'some'), (205, 'many'), (251, 'the most')))) + grid(170, 330, 42, 4) + grid(460, 330, 42, 4) + big(254, 530, '10 grains', 26) + big(544, 530, '100 grains', 26) + pencil(710, 430, 215)
save('setup.a3.3', 'Step 4. Shade both pictures by this rule', b, 'More packets of light make a brighter square')

# ---------- game, project, challenge
def rope(y, m=10): return thin(80, y, 720, y, '#b98a5a', 7) + ''.join(circ(80 + 32 * k, y, 8, W) for k in range(21)) + circ(80 + 32 * m, y, 21, RED) + big(90, y - 42, 'Wave', 30, BLU) + big(705, y - 42, 'Packet', 30, '#a8700a')
def card(x, y, rot=0, f=W, t=''): return g(rect(-60, -80, 120, 160, f, 10) + (big(0, 10, t, 24) if t else thin(-38, -30, 38, -30, '#9aa3b5', 4) + thin(-38, 0, 38, 0, '#9aa3b5', 4) + thin(-38, 30, 10, 30, '#9aa3b5', 4)), x, y, 1, rot)
save('setup.g1.0', 'Step 1. The rope, the marker and the cards', rope(200) + card(330, 410, -8) + card(345, 408, -3) + card(360, 406, 3) + lab(560, 390, '24 cards,|clue side up', 27) + big(400, 270, '21 dots, with a button on the middle one', 25, RED))
save('setup.g1.1', 'Step 2. Read, say, turn over, move', card(120, 210) + arr(200, 210, 262, 210) + lab(400, 140, 'say "wave", "packet"|or "both", and say why', 25) + arr(545, 210, 605, 210) + big(400, 220, 'then turn it over', 25, TEAL) + card(680, 210, 0, '#ffe9b8', 'answer') + rope(420) + arr(370, 470, 300, 470, 6, BLU) + arr(430, 470, 500, 470, 6, AMB) + big(200, 520, 'right, and it says wave', 24, BLU) + big(600, 520, 'right, and it says packet', 24, '#a8700a'), '"Both" leaves the button where it is')
save('setup.g1.2', 'Step 3. The tricky pile, once more', card(200, 290, -5) + card(214, 288, 2) + lab(207, 420, 'cards that|were wrong', 26) + arr(300, 250, 440, 190, 6, GRN) + arr(300, 320, 440, 390, 6, RED) + lab(600, 180, 'right now: keep it|and move the button', 26, GRN) + lab(600, 385, 'wrong again:|out of the game', 26, RED))
save('setup.g1.3', 'Step 4. Look and count', f'<g>{rope(190).replace(circ(400, 190, 21, RED), "")}</g>' + big(400, 262, 'Where did your button stop?', 28, RED) + ''.join(card(200 + 30 * k, 410, -12 + 6 * k) for k in range(4)) + lab(560, 400, 'count the cards|that you kept', 28))
win = rect(40, 90, 330, 390, '#8a6a4a', 4) + rect(58, 108, 294, 354, '#11152b', 2)
save('setup.p1.0', 'Day 1. A street lamp through cloth', win + thin(200, 462, 200, 220, '#8a93a8', 8) + thin(200, 220, 240, 220, '#8a93a8', 8) + dot(244, 228, 9, GLOW) + kid(620, 260, -1, 1, RED, (74, 20)) + poly([(508, 190), (518, 186), (518, 310), (508, 314)], '#f4a6b8'), 'From inside, with the lights off behind you')
save('setup.p1.1', 'Day 2. Finger gap and soap film', fingers(200, 290, 6) + bangle(580, 290, 130, None, '#eaf4fb') + big(200, 500, 'a gap between two fingers', 25) + big(580, 500, 'a film in a bangle', 25))
def feather(x, y, s=1, rot=0): return g(thin(0, 230, 0, -60, '#6a5a3a', 7) + ''.join(thin(0, 200 - 18 * k, sx * (40 + 3 * k), 170 - 18 * k, '#3f8a5a', 4) for k in range(13) for sx in (-1, 1)) + el(0, -90, 84, 104, '#4f9a5a') + el(0, -84, 58, 70, '#c9a23a') + el(0, -78, 42, 50, '#2f9ab0') + el(0, -70, 24, 28, '#2a2a80'), x, y, s, rot)
save('setup.p1.2', 'Day 3. Tilt it and watch the colour', feather(200, 290, .8, -14) + f'<path d="M110,120 A160,160 0 0 1 330,130" fill="none" stroke="{RED}" stroke-width="6"/>' + arr(318, 120, 342, 146, 6, RED) + circ(470, 290, 80, '#dfe3ec') + circ(470, 290, 14, CR) + circ(670, 290, 72, '#dff2fb') + el(645, 262, 16, 24, W) + big(200, 530, 'feather', 26) + big(470, 430, 'CD', 26) + big(670, 430, 'bubble', 26))
def calc(x, y, s=1, cov=False): return g(rect(-80, -120, 160, 240, '#3a4060', 14) + rect(-62, -58, 124, 44, '#d8ecc8', 4) + rect(-62, -102, 124, 30, '#6a3030', 3) + ''.join(rect(-60 + 42 * i, 4 + 36 * j, 32, 26, GREY, 4) for i in range(3) for j in range(3)), x, y, s)
save('setup.p1.3', 'Day 4. Two things that catch packets', star(210, 270, 100, '#c8dcb0') + big(210, 430, 'glow sticker', 27) + calc(570, 280, 1.2) + lab(690, 110, 'solar strip', 25) + arr(680, 125, 640, 160, 4) + big(570, 470, 'solar calculator', 27), 'If you have only one of them, that is enough')
save('setup.p1.4', 'Day 5. Your verdict', sheet(110, 90, 580, 400) + thin(400, 110, 400, 380, INK, 4) + big(255, 145, 'wave clues', 29, BLU) + big(545, 145, 'packet clues', 29, '#a8700a') + thin(130, 380, 670, 380, INK, 4) + big(140, 425, 'I still want to find out …', 27, TEAL, 'start') + pencil(710, 470, 215))
def crumple(x, y): return g(path('M-120,-60 Q-70,-100 -30,-62 Q10,-30 60,-80 Q110,-60 118,-10 Q90,40 122,96 Q50,70 10,108 Q-50,80 -116,104 Q-84,30 -120,-60Z', '#f4b9c8', 4, INK) + path('M-70,-76 Q-40,10 -84,92 M-10,-52 Q20,20 -14,96 M66,-76 Q44,10 84,82', w=4, col='#c9708a'), x, y)
save('setup.ch1.0', 'Step 1. Your first viewer', crumple(200, 270) + lab(200, 440, 'a loose cloth has folds', 26) + arr(345, 270, 445, 270, 6) + big(600, 320, '?', 150, RED) + lab(600, 440, 'How will you keep it flat|and hold it still?', 26))
sw = lambda x, y, n, c, s=110, bg=W: weave(x - s / 2, y - s / 2, s, s, n, c, bg)
save('setup.ch1.1', 'Step 2. What could you change?', sw(85, 200, 6, '#e58fa6', 84) + sw(185, 200, 10, '#6fa8dc', 84) + sw(135, 300, 15, '#7ab648', 84) + sw(375, 230, 9, '#e58fa6', 130) + sw(425, 275, 9, '#e58fa6', 130) + sw(665, 250, 9, '#e58fa6', 120) + arr(600, 250, 560, 250, 5, RED) + arr(730, 250, 770, 250, 5, RED) + lab(135, 410, 'which|cloth?', 28) + lab(400, 410, 'how many|layers?', 28) + lab(665, 410, 'how|tight?', 28), 'Change only one thing each time')
def strainer(x, y, s=1): return g(circ(0, 0, 90, W) + f'<clipPath id="sc"><circle cx="0" cy="0" r="88"/></clipPath><g clip-path="url(#sc)">{weave(-92, -92, 184, 184, 14, "#8a93a8")}</g>' + f'<circle cx="0" cy="0" r="90" fill="none" stroke="{INK}" stroke-width="10"/>' + rect(88, -10, 120, 20, GREY, 8), x, y, s)
save('setup.ch1.2', 'Step 3. Look through these too', strainer(210, 270, 1.1) + feather(610, 280, .8, 10) + big(220, 430, 'steel tea strainer', 27) + big(610, 530, 'feather', 27))
save('setup.ch1.3', 'Step 4. Put them in order', sheet(130, 90, 540, 410) + big(160, 140, 'viewer', 26, TEAL, 'start') + big(640, 140, 'its weak point', 26, TEAL, 'end') + ''.join(big(160, 205 + 70 * k, f'{k + 1}.', 30, INK, 'start') + thin(200, 210 + 70 * k, 380, 210 + 70 * k, '#c8cfdc', 3) + thin(420, 210 + 70 * k, 640, 210 + 70 * k, '#c8cfdc', 3) for k in range(4)) + pencil(700, 430, 215), 'Number 1 has the spots farthest from the lamp')

# ---------- things needed
def flat(key, items, cols=4):
    b = ''; rows = math.ceil(len(items) / cols)
    for k, (ic, t) in enumerate(items):
        r = k // cols; n = min(cols, len(items) - r * cols); x = 400 + (k % cols - (n - 1) / 2) * 190; y = 300 + (r - (rows - 1) / 2) * 230
        b += ic(x, y - 20) + big(x, y + 85, t, 23)
    save(key, None, b)
ledbox = lambda x, y: rect(x - 65, y - 30, 130, 62, '#22273f', 6) + dot(x + 42, y, 8, '#ff5a4a')
pap = lambda x, y: g(sheet(-42, -55, 84, 110, 2), x, y, 1, 6)
pen = lambda x, y: pencil(x, y, -25, .8)
flat('flow.a1', ((ledbox, 'box with a tiny light'), (pap, 'paper'), (pen, 'pencil')), 3)
cup = lambda x, y: f'<path class="o" d="M{x - 36},{y - 42} L{x + 36},{y - 42} L{x + 28},{y + 46} L{x - 28},{y + 46}Z" fill="#cfeaf8"/>'
spoon = lambda x, y: g(el(-34, 0, 22, 14, GREY) + rect(-14, -4, 70, 8, GREY, 4), x, y, 1, -25)
liq = lambda x, y: g(rect(-24, -40, 48, 90, '#bfe8c8', 10) + rect(-9, -62, 18, 24, GRN, 4), x, y)
flat('flow.a2', ((lambda x, y: bangle(x, y, 42), 'bangle'), (lambda x, y: bowl(x, y - 20, 130, 60), 'wide bowl'), (cup, '1 cup of water'), (spoon, 'teaspoon'), (liq, 'dish liquid'), (lambda x, y: rect(x - 60, y - 45, 120, 90, '#33384f', 4), 'dark cloth'), (lambda x, y: circ(x, y, 46, '#dfe3ec') + circ(x, y, 10, CR), 'old CD'), (lambda x, y: pap(x - 25, y) + pencil(x + 35, y + 10, -60, .6), 'paper, pencil')))

ic = lambda f: lambda x, y: g(f, x, y)
flat('flow.ch1', ((lambda x, y: phone(x, y, .42), 'phone torch'), (ic(rect(-42, -42, 84, 84, '#dfe5ee', 2) + dot(0, 0, 4)), 'foil with a pinhole'), (lambda x, y: weave(x - 60, y - 40, 60, 60, 7, '#e58fa6') + weave(x - 20, y - 20, 70, 60, 9, '#6fa8dc'), 'thin cloths'), (lambda x, y: strainer(x - 30, y, .45), 'steel tea strainer'), (lambda x, y: feather(x, y - 5, .28, 20), 'feather'), (ic(rect(-50, -40, 100, 80, '#c9a06a', 3)), 'card'), (ic(line([(-40, 40), (30, -40)], 7) + line([(40, 40), (-30, -40)], 7) + circ(-44, 46, 14, '#f4a6b8') + circ(44, 46, 14, '#f4a6b8')), 'scissors'), (lambda x, y: circ(x, y, 38, '#e8d9a0') + circ(x, y, 18, CR), 'tape'), (pap, 'paper'), (pen, 'pencil')), 4)

# ---------- story, roots, flashcards, spotted
save('story.2', 'Through the end of the shawl', stars(0) + rect(0, 430, 800, 170, '#16203f', 0) + cross(400, 270, 95, 1, 20) + big(400, 480, 'one boat lamp, and round it', 27, CR) + big(400, 514, 'four small ones', 27, CR), None, True)
b = ''.join(rect(15 + 262 * k, 110, 246, 330, '#11152b', 8) + rect(15 + 262 * k, 340, 246, 100, '#16203f', 8) for k in range(3)) + dot(138, 255, 11, GLOW) + f'<circle cx="138" cy="255" r="24" fill="{GLOW}" opacity=".25"/>' + cross(400, 255, 52, 1, 13) + ''.join(dot(round(662 + RNG.normal(0, 42), 1), round(255 + RNG.normal(0, 42), 1), 3.2, ('#ff8a7a', '#9af08a', CR)[k % 3]) for k in range(110))
save('story.5', 'Three ways of looking', b + lab(138, 485, 'with her eye', 26, CR) + lab(400, 485, 'through the shawl', 26, CR) + lab(662, 485, "on Faizal's phone", 26, CR), 'It is the same lamp on the same boat', True)
def fish(x, y, s=1, d=1, f='#e0a64a'): return f'<g transform="translate({x} {y}) scale({s * d} {s})">' + el(0, 0, 44, 20, f) + poly([(-40, 0), (-68, -18), (-68, 18)], f) + dot(24, -5, 4) + '</g>'
b = line([(60, 130), (200, 400), (340, 130)], 5) + ''.join(thin(60 + 20 * k, 130 + 38.5 * k, 340 - 20 * k, 130 + 38.5 * k, '#6a7488', 3) + thin(60 + 40 * k, 130, 200 + 20 * k, 400 - 38.5 * k, '#6a7488', 3) + thin(340 - 40 * k, 130, 200 - 20 * k, 400 - 38.5 * k, '#6a7488', 3) for k in range(7)) + fish(200, 190, .9) + fish(165, 250, .8, -1, '#c98a6a') + fish(215, 305, .7) + pail(510, 150, '').replace('></text>', '></text>') + rect(560, 110, 80, 60, CR, 0).replace('class="o"', '')
save('story.3', 'What comes up', b + lab(200, 460, 'in a net: whole fish', 28) + lab(600, 480, 'in a bucket: any amount', 28))
b = rect(70, 110, 130, 90, '#3a4060', 10) + circ(135, 155, 30, '#9fd3f2') + rect(70, 380, 130, 90, '#3a4060', 10) + circ(135, 425, 30, '#9fd3f2') + big(135, 240, 'camera 1', 25) + big(135, 510, 'camera 2', 25) + thin(400, 90, 400, 530, '#9aa3b5', 3) + rect(570, 110, 130, 90, '#3a4060', 10) + circ(635, 155, 30, '#9fd3f2') + rect(570, 380, 130, 90, '#3a4060', 10) + circ(635, 425, 30, '#9fd3f2') + fish(300, 290, .9, -1) + big(300, 350, 'one fish', 25) + ''.join(wv(660, 250 + 30 * k, 110, 8, 2, BLU, 5) for k in range(3)) + big(716, 355, 'one wave', 25, BLU)
save('story.4', "Mariam's test", b + big(200, 556, 'will only one of them feel it?', 25) + big(600, 556, 'or will both feel a little?', 25))
b = torch(90, 190) + torch(90, 430) + weave(330, 110, 14, 160, 1, '#f4a6b8', '#f4a6b8') + rect(330, 350, 24, 160, '#5fae7a', 2) + f'<path d="M132,190 L328,120 L328,260Z M132,430 L328,360 L328,500Z" fill="{GLOW}" opacity=".35"/>' + cross(580, 190, 48, 1, 14) + ''.join(dot(round(580 + RNG.normal(0, 46), 1), round(430 + RNG.normal(0, 36), 1), 3.5, GLOW) for _ in range(60))
save('roots.0', 'The same light, asked in two ways', b + big(337, 300, 'cloth', 25, CR) + big(342, 540, 'camera chip', 25, CR) + big(600, 300, 'spots that only a wave makes', 24, CR) + big(600, 530, 'whole packets, one by one', 24, CR), None, True)
b = wv(40, 170, 300, 46, 2, BLU, 7) + wv(40, 340, 300, 46, 2, GRN, 7, math.pi) + arr(380, 255, 470, 255, 7) + line([(500, 255), (770, 255)], 8, f'stroke="{RED}"')
save('term.7', None, b + big(190, 440, 'crest meets trough', 28) + big(630, 320, 'nothing left', 28, RED))
b = img(tint(field([(300, 200), (480, 200)], 40, 780, 480, .003)), 10, 20, 780, 480) + frame(10, 20, 780, 480)
save('term.8', None, b, 'Two sets of rings: in some places they add, in some they cancel')
save('term.10', None, em(280) + big(235, 130, 'electric', 30, RED) + big(300, 430, 'magnetic', 30, BLU) + big(735, 335, 'this way', 24))
save('term.12', None, atom(400, 270, 200, 4) + arr(660, 150, 560, 210, 5) + lab(690, 110, 'electrons', 29, BLU) + arr(200, 480, 385, 290, 5) + big(180, 520, 'the middle', 28, RED), None)
save('term.13', None, rect(40, 130, 260, 220, '#b9c3d3', 8) + big(170, 400, 'a piece of metal', 27) + line([(300, 180), (420, 130)], 3) + line([(300, 240), (420, 430)], 3) + circ(570, 280, 190, W) + ''.join(atom(480 + 90 * i, 190 + 90 * j, 42, 5 * i + j) for i in range(3) for j in range(3)) + big(570, 520, 'its atoms, much larger', 27))
save('term.14', None, molecule(400, 250, 2.6) + big(400, 222, 'O', 50, W) + big(260, 352, 'H', 42) + big(540, 352, 'H', 42) + big(400, 520, 'water: one oxygen atom (O) and two hydrogen atoms (H)', 26))
save('term.17', None, rect(60, 40, 680, 470, '#0d1022', 6) + ''.join(dot(round(400 + RNG.normal(0, 130), 1), round(275 + RNG.normal(0, 52), 1), 5, GLOW) for _ in range(34)), 'A far galaxy in a camera: each dot is one photon', True)
save('term.21', None, raman().replace('1f2440', '1f2440') + big(150, 270, 'green in', 27, GRN) + lab(672, 335, 'a very little comes|out yellower', 25, '#8a7000') + big(640, 90, 'most stays green', 26, GRN))
save('term.24', None, g(rect(-200, -45, 110, 90, RED, 4) + rect(-90, -45, 110, 90, BLU, 4) + big(-145, 12, 'N', 36, W) + big(-35, 12, 'S', 36, W), 330, 300) + ''.join(f'<path d="M350,{300 + s * 14} Q{440 + 20 * k},{300 + s * 60 * (k + .3)} 560,{300 + s * 20}" fill="none" stroke="{TEAL}" stroke-width="4" stroke-dasharray="9 9"/>' for k in range(1, 3) for s in (-1, 1)) + line([(580, 300), (700, 300)], 6) + circ(712, 300, 15, AMB) + arr(640, 250, 580, 250, 5) + big(660, 365, 'steel pin', 27) + big(225, 395, 'magnet', 27), 'The lines show where the magnet can pull')
win2 = f'<rect x="60" y="60" width="680" height="450" fill="#11152b"/>' + ''.join(thin(60 + 10 * k, 60, 60 + 10 * k, 510, '#3a4470', 1) for k in range(69)) + ''.join(thin(60, 60 + 10 * k, 740, 60 + 10 * k, '#3a4470', 1) for k in range(46))
save('spot.0', None, win2 + cross(400, 280, 70, 2, 18) + frame(60, 60, 680, 450, '#8a6a4a'), 'A street lamp through a thin curtain', True)
save('spot.2', None, rect(50, 60, 300, 470, '#2a2f48', 30) + shotimg(60, 74, 130, 252, 320) + line([(300, 200), (410, 110)], 3) + line([(300, 260), (410, 500)], 3) + shotimg(2, 410, 110, 360, 390) + big(590, 550, 'the same photo, made larger', 25))
# one thing, one colour: pigment and thin layers; steam; the small things; a solar strip
save('term.19', 'A solar cell makes electricity from light', sun(110, 130, 46) + ''.join(arr(170 + 30 * k, 160 - 14 * k, 395 + 34 * k, 232 - 4 * k, 5, AMB) for k in range(3)) + g(rect(-130, -170, 260, 340, '#8a93a8', 18) + rect(-106, -146, 212, 52, '#2a1a22', 3) + ''.join(thin(-106 + 53 * k, -146, -106 + 53 * k, -94, '#6a4a55', 3) for k in (1, 2, 3)) + rect(-106, -72, 212, 62, '#d8ecc8', 4) + big(70, -28, '888', 36) + ''.join(rect(-104 + 56 * i, 14 + 48 * j, 44, 34, W, 5) for i in range(4) for j in range(3)), 490, 320) + lab(712, 250, 'dark strip:|solar cell', 27) + arr(690, 215, 606, 200, 4))
save('term.29', 'Pigment, and no pigment', el(190, 360, 120, 26, W) + f'<path class="o" d="M100,352 Q150,258 190,254 Q230,258 280,352 Q190,376 100,352Z" fill="{YEL}"/>' + arr(90, 120, 160, 250, 5, '#7c8499') + arr(215, 240, 290, 120, 6, AMB) + lab(190, 440, 'turmeric: its pigment sends|back yellow and takes in blue', 24) + ''.join(rect(470, 262 + 30 * k, 260, 14, '#a9b6c8', 3) for k in range(4)) + ''.join(arr(480 + 50 * k, 120, 530 + 50 * k, 258 + 30 * k, 4, '#7c8499') + arr(540 + 50 * k, 256 + 30 * k, 600 + 50 * k, 120, 5, BLU) for k in range(2)) + lab(600, 440, 'peacock feather: blue light|bounces off thin layers', 24) + lab(600, 510, '(drawn very much larger)', 22) + big(190, 105, 'grey arrows: white light comes in', 23))
save('term.31', 'Steam presses on the lid from inside', ''.join(f'<circle cx="{400 + dx}" cy="{dy}" r="{r}" fill="#dfe6ee" stroke="{INK}" stroke-width="3"/>' for dx, dy, r in ((28, 112, 11), (54, 102, 14), (86, 92, 17))) + rect(384, 120, 32, 44, '#3a4060', 5) + f'<path class="o" d="M240,230 Q250,160 400,160 Q550,160 560,230Z" fill="#b4bcca"/>' + f'<path class="o" d="M235,230 L565,230 L565,440 Q565,490 515,490 L285,490 Q235,490 235,440Z" fill="{GREY}"/>' + rect(225, 220, 350, 24, '#9aa3b5', 5) + rect(565, 222, 170, 34, '#2a2f45', 12) + rect(185, 222, 50, 30, '#2a2f45', 10) + rect(262, 262, 276, 200, '#eef4fa', 12) + rect(262, 380, 276, 82, '#9fd3f2', 8) + ''.join(arr(400 + 42 * k, 370, 400 + 78 * k, 275, 6, RED) for k in (-1, 0, 1)) + arr(300, 340, 268, 340, 6, RED) + arr(500, 340, 532, 340, 6, RED) + big(400, 430, 'hot water', 26) + lab(110, 340, 'red: the|steam|presses', 26, RED) + big(590, 150, 'whistle', 26) + arr(540, 145, 424, 142, 4), 'When it presses hard enough, it lifts the whistle')
save('term.34', 'The physics of very small things', atom(140, 270, 95, 4) + big(140, 430, 'atoms', 30) + circ(400, 270, 34, '#6db4f2') + big(400, 284, '−', 44) + big(400, 430, 'electrons', 30) + pk(640, 270, AMB, 1.9, 0) + big(660, 430, 'packets of light', 30), 'All drawn far larger than they are')

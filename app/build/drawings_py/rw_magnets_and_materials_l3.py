"""The pictures of sci.magnets.magnets-and-materials.L3: cards, every step, things needed, story and a few more.
python3 app/build/drawings_py/rw_magnets_and_materials_l3.py <out dir>   writes <key>.svg; render with render_svg.js and add
with app/build/add_drawing.py. Everywhere: red = north end, blue = south end, a small arrow = one tiny magnet, its tip north."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, line, poly, g
from l45_h4 import rect, path, dashed, diya, pot, fish
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, BLUE, STL, BRS, COP, GRN, SKIN, WOOD, YEL, WHT, GREY, SKY, SAND, DARK = '#d23c2a', '#2f6fb5', '#b9c3d3', '#e0b13c', '#c9733a', '#3f9b52', '#b9774a', '#d9b27c', '#f6c52e', '#ffffff', '#8a8f9c', '#bfe3f5', '#ecd9a6', '#3b3f55'
def save(key, body, title='', foot='', bad=False, low=False):  # low: the title stands at the bottom
    fs = lambda s, a: a if len(s) < 42 else a - 4
    t = big(400, 578 if low else 50, title, fs(title, 33)) if title else ''
    f = big(400, 580, foot, fs(foot, 27), RED if bad else TEAL) if foot else ''
    open(f'{O}/{key}.svg', 'w').write(wrap(body + t + f))
def ln(x1, y1, x2, y2, w=4, col=INK): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def arrow(x1, y1, x2, y2, w=7, col=RED, h=20):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d))
    return ln(x1, y1, x2, y2, w, col) + ''.join(ln(*p(d), x2, y2, w, col) for d in (.55, -.55))
def ar(x, y, L, deg, col=INK, w=4, h=9):
    c, s = math.cos(math.radians(deg)) * L / 2, math.sin(math.radians(deg)) * L / 2
    return arrow(round(x - c, 1), round(y - s, 1), round(x + c, 1), round(y + s, 1), w, col, h)
def bend(d, x, y, deg, w=6, col=RED):  # a curved arrow: path d, and its head at x, y
    return path(d, w=w, col=col) + g(f'<polygon points="-18,-15 12,0 -18,15" fill="{col}"/>', x, y, 1, deg)
def dbend(d, x, y, deg, col=INK): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5" stroke-dasharray="10 9" stroke-linecap="round"/>' + g(f'<polygon points="-18,-14 12,0 -18,14" fill="{col}"/>', x, y, 1, deg)
def q(x, y, n=70): return big(x, y, '?', n, RED)
def no(x, y, s=1): return g(circ(0, 0, 26, RED) + ln(-10, -10, 10, 10, 7, WHT) + ln(10, -10, -10, 10, 7, WHT), x, y, s)
def mag(x, y, w=170, h=54, rot=0, l='N', r='S'):
    c = {'N': RED, 'S': BLUE, '': GREY}; fs = h * .62
    b = rect(-w / 2, -h / 2, w, h, c[r], 5) + f'<rect x="{-w/2+2}" y="{-h/2+2}" width="{w/2-2}" height="{h-4}" fill="{c[l]}"/>'
    t = lambda px, s: f'<g transform="translate({px} 0) rotate({-rot})">{big(0, fs * .36, s, fs, WHT)}</g>' if s else ''
    return g(b + t(-w / 4, l) + t(w / 4, r), x, y, 1, rot)
def rmag(x, y, r=40, col=DARK):  # a round magnet is a flat disc, seen a little from above
    h = r * .5; k = r * .42; return path(f'M{x - r},{y - h / 2} V{y + h / 2} A{r},{k} 0 0 0 {x + r},{y + h / 2} V{y - h / 2} Z', col) + el(x, y - h / 2, r, k, '#5a5f76')
def needle(x, y, L=220, rot=0, col=STL, w=9):  # the eye on the left, the point on the right
    return g(poly([(-L / 2, -w), (-L / 2 + 14, -w - 3), (L / 2 - 30, -w * .7), (L / 2, 0), (L / 2 - 30, w * .7), (-L / 2 + 14, w + 3), (-L / 2, w)], col) + el(-L / 2 + 20, 0, 11, 3.6, '#fff6e0'), x, y, 1, rot)
def pin(x, y, L=100, rot=0): return g(ln(0, 0, L, 0, 8) + ln(0, 0, L, 0, 4, STL) + circ(0, 0, 9, '#8fa0b8'), x, y, 1, rot)  # a steel pin from its head
def spin(x, y, s=1, rot=0):  # a safety pin
    return g(path('M-62,-13 L50,-13 M-52,14 L50,14', w=11) + path('M-62,-13 L50,-13 M-52,14 L50,14', w=5, col=STL) + path('M-58,14 a13,13 0 1 1 2,-26', w=5) + rect(40, -22, 32, 44, STL, 12), x, y, s, rot)
def clip(x, y, s=1, rot=0):  # a paper clip from its top end, 76 long
    d = 'M-9,22 L-9,58 a9,9 0 0 0 18,0 L9,14 a13,13 0 0 0 -26,0 L-17,58 a17,17 0 0 0 34,0 L17,26'
    return g(path(d, w=8) + path(d, w=3.6, col='#d5dbe6'), x, y, s, rot)
def nail(x, y, s=1, rot=0): return g(poly([(-7, 10), (7, 10), (6, 118), (0, 138), (-6, 118)], STL) + rect(-20, 0, 40, 11, STL, 4), x, y, s, rot)
def key(x, y, s=1, rot=0, f=BRS): return g(rect(18, -7, 84, 14, f, 3) + rect(74, 5, 11, 22, f, 2) + rect(92, 5, 10, 16, f, 2) + circ(0, 0, 26, f) + circ(-3, 0, 10, '#fff6e0'), x, y, s, rot)
def foil(x, y, s=1): return g(poly([(-42, 10), (-28, -32), (6, -42), (38, -22), (46, 14), (18, 38), (-20, 36)], '#dfe3ea') + ln(-20, -12, 6, 4, 3, GREY) + ln(6, 4, 30, -10, 3, GREY) + ln(6, 4, 0, 26, 3, GREY), x, y, s)
def spoon(x, y, s=1, rot=0, f=STL): return g(rect(-10, -7, 110, 14, f, 7) + el(-32, 0, 34, 24, f), x, y, s, rot)
def coin(x, y, r=34, f='#cfd5df'): return circ(x, y, r, f) + big(x, y + r * .36, '₹1', r * .9)
def pencil(x, y, s=1, rot=0): return g(rect(-70, -10, 120, 20, YEL, 2) + rect(-86, -10, 18, 20, '#f0a0a8', 4) + poly([(50, -10), (50, 10), (82, 0)], '#f3d9b0') + poly([(71, -4), (71, 4), (82, 0)], INK), x, y, s, rot)
def cwire(x, y, s=1): d = 'M-60,20 C-30,-50 0,50 20,-10 S60,-30 62,18'; return g(path(d, w=13) + path(d, w=7, col=COP), x, y, s)
def arm(x, y, rot=0, s=1, slv=TEAL):  # a hand that holds something at 0,0; the arm goes off to the right
    return g(rect(62, -27, 190, 54, slv, 10) + rect(-4, -27, 76, 54, SKIN, 20) + ''.join(rect(-18, -27 + k * 14, 42, 13, SKIN, 7) for k in range(4)) + rect(8, -40, 46, 17, SKIN, 8), x, y, s, rot)
def fingers(x, y, rot=0, s=1, slv=TEAL):  # finger and thumb pinching at 0,0
    return g(rect(96, -26, 180, 52, slv, 10) + rect(44, -26, 62, 52, SKIN, 18) + rect(-6, -21, 66, 17, SKIN, 8) + rect(-6, 3, 66, 17, SKIN, 8), x, y, s, rot)
def point(x, y, rot=0, s=1, slv=TEAL): return g(rect(100, -24, 180, 50, slv, 10) + rect(50, -24, 62, 50, SKIN, 16) + rect(0, -20, 70, 17, SKIN, 8), x, y, s, rot)
def compass(x, y, r=60, deg=0, letters=False):  # deg: where the red end points, 0 is up, clockwise
    b = circ(x, y, r, BRS) + circ(x, y, r * .84, WHT)
    if letters: b += ''.join(big(x + r * .64 * dx, y + r * .64 * dy + r * .12, s, r * .34) for s, dx, dy in (('N', 0, -1), ('E', 1, 0), ('S', 0, 1), ('W', -1, 0)))
    k = r * (.46 if letters else .7)
    return b + g(f'<polygon points="0,{-k} {r*.13},0 {-r*.13},0" fill="{RED}" stroke="{INK}" stroke-width="2"/><polygon points="0,{k} {r*.13},0 {-r*.13},0" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>', x, y, 1, deg) + dot(x, y, r * .07)
def phone(x, y, s=1, comp=True): return g(rect(-40, -70, 80, 140, DARK, 12) + rect(-33, -56, 66, 108, WHT, 4) + (compass(0, -4, 28, 0) if comp else ''), x, y, s)
def bowl(x, y, r=150, f='#d8ebe4', paper=None, n=True):  # from above; paper: angle of the needle
    b = circ(x, y, r, f) + circ(x, y, r * .86, SKY)
    return b + (fneedle(x, y, r / 150, paper, n) if paper is not None else '')
def fneedle(x, y, s=1, rot=0, n=True): return g(rect(-40, -40, 80, 80, WHT, 2) + (needle(0, 0, 130, 0) if n else ''), x, y, s, rot)
def table(y=430): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{WOOD}"/>'
def sheet(x, y, w, h, f=WHT): return rect(x, y, w, h, f, 4)
def box(x, y, w, h, f='#f1ead6'): return rect(x, y, w, h, f, 14)
def lab(x, y, s, n=25, col=INK, a='middle'): return ''.join(big(x, y + k * n * 1.15, t, n, col, a) for k, t in enumerate(s.split('|')))
def kid(x, y, s=1, col='#e8593b', hands=((-50, 20), (50, 20)), blind=False, grown=False, hair='#2b1d16'):  # standing, 0,0 is the neck
    L = 150 if grown else 110; h = 30
    b = rect(-22, L * .62, 18, L * .9, DARK, 7) + rect(4, L * .62, 18, L * .9, DARK, 7) + rect(-32, 0, 64, L * .72, col, 16)
    for (hx, hy), sx in zip(hands, (-24, 24)): b += ln(sx, 18, hx, hy, 20) + ln(sx, 18, hx, hy, 13, SKIN) + circ(hx, hy, 10, SKIN)
    b += circ(0, -h, h, SKIN) + f'<path class="o" d="M{-h-2},{-h-2} a{h+2},{h+2} 0 0 1 {2*h+4},0 q-20,-16 -32,-14 q-20,2 -32,14Z" fill="{hair}"/>'
    b += rect(-h - 1, -h - 8, 2 * h + 2, 15, '#7b4fb5', 3) if blind else dot(-10, -h + 4, 3.5) + dot(10, -h + 4, 3.5)
    return g(b + path('M-8,-14 q8,7 16,0', w=3), x, y, s)
def top(x, y, deg, col, a=True, s=1):  # a child from above, facing deg (0 is right)
    return g((arrow(36, 0, 74, 0, 6, RED, 15) if a else '') + el(0, 0, 18, 36, col) + circ(4, 0, 17, '#2b1d16') + circ(20, 0, 5, SKIN), x, y, s, deg)
def almirah(x, y, s=1): return g(rect(-70, -150, 140, 300, '#9db0bb', 6) + ln(0, -148, 0, 148) + rect(-14, -12, 7, 34, DARK, 3) + rect(7, -12, 7, 34, DARK, 3) + rect(-60, 150, 18, 14, DARK, 2) + rect(42, 150, 18, 14, DARK, 2), x, y, s)
def fridge(x, y, s=1): return g(rect(-60, -120, 120, 240, '#e6edf2', 12) + ln(-60, -40, 60, -40) + rect(36, -90, 9, 34, DARK, 3) + rect(36, -20, 9, 60, DARK, 3), x, y, s)
def zbag(x, y, s=1, inside=''): return g(inside + f'<rect class="o" x="-90" y="-55" width="180" height="120" rx="8" fill="#cfe9f7" fill-opacity=".45"/>' + rect(-90, -62, 180, 12, '#4a90d9', 4), x, y, s)
def grains(cx, cy, rx, ry, n, seed=1, c='#22252f', r=3.4):
    R = random.Random(seed); b = ''
    for _ in range(n):
        a, d = R.uniform(0, 6.28), math.sqrt(R.random()); b += dot(round(cx + rx * d * math.cos(a), 1), round(cy + ry * d * math.sin(a), 1), r, c)
    return b
def plate(x, y, s=1, seed=2): return g(el(0, 0, 190, 86, WHT) + el(0, 0, 158, 66, SAND) + grains(0, 0, 150, 60, 90, seed, '#c9ab6a', 3) + grains(0, 0, 145, 58, 26, seed + 5, '#22252f', 2.6), x, y, s)
def note(x, y, rows, w=440, h=330): return rect(x, y, w, h, WHT, 8) + ''.join(ln(x + 8, y + 24 + k * 30, x - 14, y + 24 + k * 30, 5) for k in range(int(h / 30))) + ''.join(lab(x + 36, y + 62 + k * h / len(rows), r, 28, a='start') + ln(x + 36, y + 100 + k * h / len(rows), x + w - 30, y + 100 + k * h / len(rows), 3, GREY) for k, r in enumerate(rows))
def cardb(x, y, w, h, s, f='#fdf3c9', n=27): return rect(x - w / 2, y - h / 2, w, h, f, 10) + lab(x, y + n * .36 - (s.count('|')) * n * .57, s, n)
def cloud(x, y, s=1, f='#4d5266'): return g(f'<path class="o" d="M-60,26 a28,28 0 0 1 2,-54 a40,40 0 0 1 74,-12 a32,32 0 0 1 46,38 a22,22 0 0 1 -6,28Z" fill="{f}"/>', x, y, s)
def ship(x, y, s=1, f='#f4e3c0'): return g(f'<path class="o" d="M-56,10 L56,10 L36,40 L-38,40Z" fill="#9a6236"/>' + ln(0, 10, 0, -66) + f'<path class="o" d="M4,-64 Q52,-26 4,2Z" fill="{f}"/><path class="o" d="M-4,-52 Q-40,-22 -4,2Z" fill="{f}"/>', x, y, s)
def turtle(x, y, s=1, rot=0): return g(el(40, -34, 34, 13, '#6fae6a', -38) + el(40, 34, 34, 13, '#6fae6a', 38) + el(-46, -26, 20, 9, '#6fae6a', 30) + el(-46, 26, 20, 9, '#6fae6a', -30) + circ(70, 0, 19, '#6fae6a') + dot(78, -7, 3.5) + el(0, 0, 58, 42, '#8a6b3f') + path('M-26,-36 L-14,0 L-26,36 M22,-38 L12,0 L22,38 M-14,0 L12,0 M-56,0 L-14,0 M12,0 L56,0', w=3), x, y, s, rot)
def dice(x, y, s=1): return g(rect(-30, -30, 60, 60, WHT, 10) + ''.join(dot(a, b, 6) for a, b in ((-15, -15), (15, 15), (0, 0), (15, -15), (-15, 15))), x, y, s)
def anchor(x, y, s=1): return g(circ(0, -52, 12, 'none') + ln(0, -40, 0, 48, 11) + ln(-28, -22, 28, -22, 9) + path('M-46,12 Q-38,50 0,50 Q38,50 46,12', w=11), x, y, s)
def flame(x, y, s=1): return g(f'<path class="o" d="M-44,60 Q-60,0 0,-80 Q60,0 44,60Z" fill="#7cb8ea"/><path d="M-20,58 Q-28,16 0,-22 Q28,16 20,58Z" fill="#d9ecfb"/>', x, y, s)
def tongs(x, y, rot=0): return g(path('M0,-6 L150,-26 M0,6 L150,26', w=13) + path('M0,-6 L150,-26 M0,6 L150,26', w=7, col=STL), x, y, 1, rot)
def eraser(x, y, s=1): return g(rect(-46, -20, 92, 40, '#f0a0a8', 6), x, y, s)
def bottle(x, y, s=1): return g(f'<path class="o" d="M-20,-96 L20,-96 L20,-70 Q48,-56 48,-26 L48,90 L-48,90 L-48,-26 Q-48,-56 -20,-70Z" fill="#dff1f7"/>' + rect(-24, -116, 48, 22, RED, 4), x, y, s)
def spool(x, y, s=1): return g(rect(-34, -46, 68, 14, WOOD, 4) + rect(-34, 32, 68, 14, WOOD, 4) + rect(-26, -32, 52, 64, '#f6f6f6', 2) + ''.join(ln(-25, k, 25, k + 5, 2, GREY) for k in range(-26, 30, 9)) + path('M26,20 q40,10 30,40', w=3), x, y, s)
def crayon(x, y, c, rot=0, s=1): return g(rect(-40, -10, 70, 20, c, 3) + poly([(30, -10), (30, 10), (48, 0)], c), x, y, s, rot)
def cup(x, y, s=1, f=SAND, c='#e6edf2'): return g(f'<path class="o" d="M-46,-44 L46,-44 L34,52 L-34,52Z" fill="{c}"/>' + el(0, -44, 46, 13, f), x, y, s)
def jar(x, y, s=1): return g(f'<path class="o" d="M-36,-40 L36,-40 L40,-26 L40,50 L-40,50 L-40,-26Z" fill="#dff1f7"/>' + f'<rect x="-36" y="14" width="72" height="33" fill="#22252f"/>' + rect(-38, -56, 76, 18, WOOD, 4), x, y, s)
def book(x, y, w=150, h=44, c='#4a90d9'): return rect(x - w / 2, y - h / 2, w, h, c, 5) + f'<rect x="{x-w/2+8}" y="{y-h/2+8}" width="{w-12}" height="{h-16}" fill="#fff"/>'
def lens(x, y, s=1): return g(ln(24, 24, 62, 62, 15) + circ(0, 0, 36, '#e5f4fa'), x, y, s)
def lode(x, y, s=1): return g(poly([(-60, 20), (-48, -26), (-10, -44), (34, -36), (60, 2), (44, 38), (-20, 44)], '#4a4d5a') + ln(-30, -12, -6, -20, 4, '#777b8a') + ln(8, 12, 30, 4, 4, '#777b8a') + ln(-20, 20, -2, 24, 4, '#777b8a'), x, y, s)
# ---- tiny magnets in patches
SEEDS = [(.16, .22), (.62, .15), (.9, .55), (.5, .6), (.14, .82), (.66, .95)]; PC = ['#f3e2bd', '#dde8f6', '#f6dcd6', '#e3efdc', '#eadff0', '#fdeec0']
def clipp(P, a, b):  # keep the part of polygon P that is nearer to a than to b
    f = lambda p: (p[0] - a[0]) ** 2 + (p[1] - a[1]) ** 2 - (p[0] - b[0]) ** 2 - (p[1] - b[1]) ** 2; R = []
    for i, p in enumerate(P):
        n = P[(i + 1) % len(P)]; u, v = f(p), f(n)
        if u <= 0: R.append(p)
        if u * v < 0: t = u / (u - v); R.append((p[0] + t * (n[0] - p[0]), p[1] + t * (n[1] - p[1])))
    return R
def patches(x, y, w, h, degs, nx=8, ny=6, L=24, seeds=None):
    S = [(x + a * w, y + b * h) for a, b in (seeds or SEEDS)]; b = ''
    for i, s in enumerate(S):
        P = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        for j, t in enumerate(S):
            if i != j: P = clipp(P, s, t)
        b += f'<polygon points="{" ".join(f"{p[0]:.0f},{p[1]:.0f}" for p in P)}" fill="{PC[i]}" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 6"/>'
    for i in range(nx):
        for j in range(ny):
            px, py = x + (i + .5) * w / nx, y + (j + .5) * h / ny; k = min(range(len(S)), key=lambda n: math.hypot(px - S[n][0], py - S[n][1]))
            b += ar(px, py, L, degs[k], INK, 3.6, 8)
    return b + rect(x, y, w, h, 'none', 4)
MIX, SAME = [0, 125, 215, 300, 90, 180], [0, 0, 0, 0, 0, 0]
def jumble(x, y, w, h, nx, ny, L=24, seed=4, f='#ffb27a'):
    R = random.Random(seed); return rect(x, y, w, h, f, 4) + ''.join(ar(x + (i + .5) * w / nx, y + (j + .5) * h / ny, L, R.uniform(0, 360), INK, 3.6, 8) for i in range(nx) for j in range(ny))
# ---- the field of two poles: N is the source, S the end
def B(x, y, N, S):
    f = lambda p, s: (s * (x - p[0]) / (math.hypot(x - p[0], y - p[1]) ** 3 + 1e-9), s * (y - p[1]) / (math.hypot(x - p[0], y - p[1]) ** 3 + 1e-9))
    a, b = f(N, 1), f(S, -1); return a[0] + b[0], a[1] + b[1]
def bdeg(x, y, N, S): u, v = B(x, y, N, S); return math.degrees(math.atan2(v, u))
def fline(N, S, a0, col=TEAL, w=4, r=12, heads=True):  # one line of the field, from N round to S, or off the picture
    x, y = N[0] + r * math.cos(math.radians(a0)), N[1] + r * math.sin(math.radians(a0)); P = [(x, y)]
    for _ in range(1500):
        u, v = B(x, y, N, S); m = math.hypot(u, v); x += 2.5 * u / m; y += 2.5 * v / m; P.append((x, y))
        if math.hypot(x - S[0], y - S[1]) < r or not (-400 < x < 1200 and -400 < y < 1000): break
    b, mir = '', lambda p: ((N[0] + S[0]) - p[0], p[1]) if N[1] == S[1] else (p[0], (N[1] + S[1]) - p[1])
    for Q in ([P] if math.hypot(x - S[0], y - S[1]) < r else [P, [mir(p) for p in P][::-1]]):  # a line that runs off comes back in on the other side
        b += f'<polyline points="{" ".join(f"{p[0]:.0f},{p[1]:.0f}" for p in Q[::3])}" fill="none" stroke="{col}" stroke-width="{w}"/>'
        V = [k for k, p in enumerate(Q) if 20 < p[0] < 780 and 75 < p[1] < 540]
        if heads and len(V) > 30:
            k = V[len(V) // 2]; b += g(f'<polygon points="-11,-10 12,0 -11,10" fill="{col}"/>', round(Q[k][0]), round(Q[k][1]), 1, round(bdeg(*Q[k], N, S)))
    return b
NC = [0]
def inside(b, x, y, w, h):  # only what lies in this box
    NC[0] += 1; return f'<clipPath id="c{NC[0]}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#c{NC[0]})">{b}</g>'
def tag(x, y, t, n=25, col=INK, f='#fff6e0'):  # a label with its own ground, for a place with lines
    w = len(t) * n * .56 + 12; return f'<rect x="{x-w/2:.0f}" y="{y-n}" width="{w:.0f}" height="{n*1.35:.0f}" fill="{f}"/>' + big(x, y, t, n, col)
# ---- openings and cards
def scene(x, thing, label, jump):
    return arm(x, 130, -90, .8) + mag(x, 205, 54, 130, 0, '', '').replace(GREY, RED) + big(x, 218, 'N', 34, WHT) + thing + lab(x, 500, label, 29)
save('hook', table(430) + scene(210, spin(210, 352, 1, 0) + arrow(140, 410, 140, 352, 6), 'steel safety pin', 1) + scene(590, key(556, 404, 1), 'brass key', 0), 'Why one and not the other?', low=True)
def horse(x, y, s=1): return g(path('M-44,60 L-44,-6 A44,44 0 0 1 44,-6 L44,60', w=40) + path('M-44,58 L-44,-6 A44,44 0 0 1 44,-6 L44,58', w=32, col=RED) + rect(-62, 40, 36, 28, '#dfe3ea', 2) + rect(26, 40, 36, 28, '#dfe3ea', 2), x, y, s)
save('intro', mag(160, 190, 190, 62) + lab(160, 290, 'bar magnet') + horse(410, 170) + lab(410, 290, 'horseshoe magnet') + circ(650, 180, 62, DARK) + circ(650, 180, 24, '#fff6e0') + lab(650, 290, 'ring magnet') + rect(180, 370, 130, 100, '#f6c52e', 10) + circ(245, 420, 30, '#e8593b') + lab(245, 520, 'flat fridge magnet') + lode(540, 420, 1.3) + pin(590, 384, 84, -30) + lab(540, 520, 'lodestone, a magnet|from the ground'), 'Five kinds of magnets')
save('expl.0.0', rect(20, 80, 375, 440, '#e9f3e4', 16) + rect(410, 80, 375, 440, '#f7e4dc', 16) + mag(205, 150, 260, 66) + nail(110, 184) + spin(205, 246, 1, 90) + clip(300, 184, 1.3) + lab(110, 380, 'iron nail') + lab(205, 430, 'steel pin') + lab(300, 380, 'steel clip') + diya(500, 190, .95) + lab(500, 260, 'brass diya') + pot(690, 180, .9) + lab(690, 260, 'copper vessel') + foil(500, 360) + lab(512, 440, 'aluminium foil', 24) + key(660, 360, .95) + lab(690, 440, 'brass key') + lab(205, 500, 'come to the magnet', 26, GRN) + lab(597, 500, 'nothing happens', 26, RED), 'All of these are metal')
save('expl.0.1', rect(90, 260, 620, 18, WOOD, 3) + clip(250, 236, 1.15, 90) + mag(210, 312, 130, 50) + arm(218, 360, 60, .8) + arrow(330, 236, 490, 236) + arrow(330, 330, 490, 330) + lab(620, 338, 'magnet under it') + lab(600, 244, 'paper clip') + lab(400, 150, 'sheet of cardboard, seen from the side') + ln(400, 162, 400, 256, 3), 'A magnet pulls through cardboard', 'Move the magnet, and the clip goes along')
def ruler(x, y, w, n): return rect(x, y, w, 46, YEL, 4) + ''.join(ln(x + 20 + k * (w - 40) / n, y + 2, x + 20 + k * (w - 40) / n, y + 20, 3) + big(x + 20 + k * (w - 40) / n, y + 42, k, 23) for k in range(n + 1))
save('expl.0.2', mag(130, 170, 150, 54, 0, 'S', 'N') + ruler(185, 215, 560, 10) + pin(222, 170, 90) + lab(520, 150, 'a few millimetres away:|the pin jumps', 27, GRN) + mag(130, 400, 150, 54, 0, 'S', 'N') + ruler(185, 445, 560, 10) + pin(725, 400, 60) + lab(460, 380, '10 centimetres away:|the pin lies still', 27, RED), 'How far does the pull reach?', 'The numbers on the rulers are centimetres')
gut = 'M120,140 C120,300 300,120 320,300 S 250,480 420,480 S 480,330 560,330 S 680,420 690,520'
save('expl.0.3', path('M60,210 C260,90 300,300 420,210 S640,100 740,200', w=94) + path('M60,210 C260,90 300,300 420,210 S640,100 740,200', w=86, col='#f2b3a6') + path('M60,400 C240,500 300,330 420,345 S620,500 740,400', w=94) + path('M60,400 C240,500 300,330 420,345 S620,500 740,400', w=86, col='#f2b3a6') + circ(408, 236, 24, '#c9ced8') + circ(408, 318, 24, '#c9ced8') + arrow(408, 118, 408, 196, 8) + arrow(408, 446, 408, 362, 8) + lab(560, 285, 'two small magnets') + lab(160, 310, 'one bend|of the gut'), 'Two swallowed magnets pinch the gut', 'Tell a grown-up, and go to the hospital at once', True)
def fan(x, y, side, n=6): return ''.join(clip(x, y + (k - n / 2 + .5) * 8, 1, side * (40 + 100 * k / (n - 1))) for k in range(n))
save('expl.1.0', fan(232, 300, 1) + fan(568, 300, -1) + clip(232, 330, 1, 15) + clip(568, 330, 1, -15) + clip(400, 334, .9) + mag(400, 300, 350, 84) + lab(400, 470, 'hardly any in the middle') + lab(150, 450, 'north pole', 29, RED) + lab(650, 450, 'south pole', 29, BLUE), 'Where do the clips hang?')
save('expl.1.1', mag(230, 180, 200, 64, 0, 'S', 'N') + mag(570, 180, 200, 64, 0, 'S', 'N') + arrow(342, 180, 384, 180) + arrow(458, 180, 416, 180) + lab(400, 262, 'North and south: they attract', 30, GRN) + mag(230, 390, 200, 64, 0, 'S', 'N') + mag(570, 390, 200, 64, 0, 'N', 'S') + arrow(384, 390, 342, 390) + arrow(416, 390, 458, 390) + lab(400, 472, 'North and north: they repel', 30, RED) + lab(400, 520, '(South and south repel too.)', 25), 'Two magnets face to face')
def barfield(cx, cy, half, angs, **k): N, S = (cx - half, cy), (cx + half, cy); return ''.join(fline(N, S, a, **k) for a in angs)
def ring8(cx, cy, half, rx, ry, r, f): return ''.join(f(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(0, 360, 45))
bx = lambda x, y: compass(round(x), round(y), 30, bdeg(x, y, (320, 300), (480, 300)) + 90)
save('expl.1.2', inside(barfield(400, 300, 80, (180, 148, 115, 80, 45, -45, -80, -115, -148)), 0, 72, 800, 474) + mag(400, 300, 220, 64) + ring8(400, 300, 80, 290, 190, 30, bx), 'The field around a bar magnet', 'The red end of each needle shows which way the field goes')
save('expl.1.3', mag(400, 190, 400, 90) + lab(400, 285, 'broken in the middle') + arrow(400, 300, 400, 345) + mag(215, 430, 250, 90) + mag(585, 430, 250, 90), 'Two halves, and two whole magnets')
atomc = lambda x, y, r, n, s=1: ''.join(dot(round(x + d * math.cos(a), 1), round(y + d * math.sin(a), 1), 3, '#5b48b8') for R in [random.Random(s)] for _ in range(n) for d, a in [(r * (.25 + .7 * math.sqrt(R.random())), R.uniform(0, 6.28))])
balls = lambda x, y, r, k=26: ''.join(circ(round(x + i * k + (j % 2) * k / 2), round(y + j * k * .87), k / 2, '#c3cad6') for i in range(-6, 7) for j in range(-6, 7) if math.hypot(i * k + (j % 2) * k / 2, j * k * .87) < r - k / 2)
save('expl.2.0', circ(140, 250, 110, WHT) + nail(95, 180, 1.1, -35) + circ(400, 250, 115, WHT) + balls(400, 250, 112) + circ(660, 250, 118, WHT) + atomc(660, 250, 112, 240) + circ(660, 250, 9, RED) + ln(168, 290, 300, 200, 3, RED) + ln(168, 290, 310, 320, 3, RED) + ln(440, 250, 552, 190, 3, RED) + ln(440, 250, 552, 310, 3, RED) + lab(140, 410, 'an iron nail') + lab(400, 410, 'a tiny bit of it:|rows of atoms') + lab(660, 410, 'one atom: a centre,|and electrons|all around it', 25) , 'Closer and closer', 'The dots show where its 26 electrons may be. Not to scale')
def e1(x, y, up, r=20): return circ(x, y, r, '#cfc5f3') + ar(x, y, r * 3.6, -90 if up else 90, RED if up else BLUE, 7, 15)
save('expl.2.1', box(70, 120, 300, 300) + e1(160, 265, True, 34) + e1(280, 265, False, 34) + lab(220, 460, 'a pair of electrons:|one up, one down') + big(430, 290, '=', 70) + box(500, 120, 240, 300) + lab(620, 260, 'nothing|left over', 30) + lab(620, 460, 'they cancel'), 'Two electrons in a pair')
fe = ''.join(rect(40 + (k % 6) * 92, 90 + (k // 6) * 130, 82, 112, '#f1ead6', 10) + e1(64 + (k % 6) * 92, 146 + (k // 6) * 130, True, 12) + e1(98 + (k % 6) * 92, 146 + (k // 6) * 130, False, 12) for k in range(11))
save('expl.2.2', fe + ''.join(rect(70 + k * 120, 385, 92, 112, '#fbe0d8', 10) + e1(116 + k * 120, 441, True, 13) for k in range(4)) + lab(690, 200, '11 pairs:|they cancel', 27, GRN) + lab(650, 420, '4 without a|partner: all|the same way', 27, RED), 'The 26 electrons of an iron atom')
save('expl.3.0', patches(150, 90, 500, 400, MIX, 10, 8, 30), 'Inside a plain nail', 'One patch is one domain. Each arrow: a tiny magnet')
save('expl.3.1', patches(150, 90, 500, 400, [0, 0, 0, 0, 0, 90], 10, 8, 30), 'Inside a magnet', 'Most of the domains point the same way')
half = lambda x: rect(x, 0, 250, 110, '#dde8f6', 4) + ''.join(ar(x + 25 + i * 40, 20 + j * 35, 26, 0, INK, 4, 9) for i in range(6) for j in range(3))
save('expl.3.2', g(half(0) + half(250), 150, 120) + big(118, 190, 'S', 44, BLUE) + big(682, 190, 'N', 44, RED) + lab(400, 278, 'cut it here') + dashed([(400, 100), (400, 245)], RED, 5) + g(half(0), 90, 350) + g(half(0), 470, 350) + big(62, 420, 'S', 44, BLUE) + big(366, 420, 'N', 44, RED) + big(444, 420, 'S', 44, BLUE) + big(746, 420, 'N', 44, RED), 'Why each half is a magnet', 'The arrows still point the way they did')
pa = lambda x, y, d, sd=None: patches(x, y, 130, 300, d, 3, 8, 28, sd)
V = [(.3, .1), (.8, .25), (.25, .42), (.8, .6), (.25, .75), (.7, .95)]
save('expl.4.0', pa(130, 210, [200, 90, 0, -90, 150, 40], V) + lab(195, 180, 'no magnet near') + rect(518, 90, 84, 80, BLUE, 5) + big(560, 145, 'S', 42, WHT) + pa(495, 210, [200, 90, 0, -90, 150, 40], [(-.2, -.02), (1.25, .12), (-.5, .42), (.5, .52), (-.3, .93), (1.05, 1.08)]) + lab(700, 130, 'the S pole|of a magnet'), 'The inside of a pin, much bigger', 'The patch that already points along the field grows')
def pinm(x, c1, a, b): return rect(x - 32, 320, 64, 90, {'N': RED, 'S': BLUE}[a], 4) + rect(x - 32, 410, 64, 90, {'N': RED, 'S': BLUE}[b], 4) + big(x, 380, a, 36, WHT) + big(x, 468, b, 36, WHT) + arrow(x - 64, 430, x - 64, 340) + arrow(x + 64, 430, x + 64, 340)
save('expl.4.1', mag(210, 180, 190, 70, 90, 'S', 'N') + pinm(210, 0, 'S', 'N') + mag(590, 180, 190, 70, 90, 'N', 'S') + pinm(590, 0, 'N', 'S') + lab(400, 190, 'your|magnet') + lab(400, 400, 'the pin, now|a magnet too'), 'Whichever pole you bring, the pin comes')
save('expl.4.2', mag(300, 130, 120, 70, 90, 'S', 'N') + ''.join(clip(300, 190 + k * 106, 1.5) + big(246, 222 + k * 106, 'S', 26, BLUE) + big(246, 290 + k * 106, 'N', 26, RED) for k in range(3)) + lab(545, 260, 'Each clip is|a magnet for now,|with its own|S and N end', 28), 'A chain of paper clips')
def stroke(x, y, L=420): return needle(x, y, L, 0, STL, 12) + mag(x - L / 2 + 60, y - 92, 150, 46, 78, 'S', 'N') + dbend(f'M{x+L/2-10},{y-60} C{x+L/2-20},{y-250} {x-L/2+120},{y-270} {x-L/2+92},{y-180}', x - L / 2 + 92, y - 174, 102) + arrow(x - 90, y + 42, x + 150, y + 42)
save('expl.5.0', table(440) + stroke(400, 405) + lab(190, 490, 'the eye|(the hole)') + lab(620, 490, 'the point') + lab(470, 255, 'lift it high|and go back'), 'Always from the eye to the point')
save('expl.5.1', lab(400, 110, 'stroked one way', 30, GRN) + patches(110, 130, 580, 130, [0, 0, 0, 0, 0, 90], 14, 3, 28) + lab(400, 350, 'rubbed back and forth', 30, RED) + patches(110, 370, 580, 130, MIX, 14, 3, 28), 'Two needles, from very close', 'Each arrow is a tiny magnet')
save('expl.5.2', lab(150, 150, 'a magnet,|cold', 27) + patches(270, 90, 480, 120, [0, 0, 0, 0, 0, 0], 12, 3, 28) + lab(150, 300, 'red-hot', 27, RED) + jumble(270, 240, 480, 120, 12, 3, 28) + lab(150, 440, 'cold again', 27) + patches(270, 390, 480, 120, MIX, 12, 3, 28), 'What heat does to a magnet', 'Cold again, but the patches point different ways')
save('expl.6.1', rect(40, 260, 560, 150, SKIN, 60) + rect(250, 246, 210, 178, '#f4efe2', 6) + ''.join(ln(250, 246 + k, 460, 268 + k, 2, GREY) for k in (30, 70, 110, 146)) + g(poly([(0, -14), (46, 0), (0, 14)], DARK) + ln(0, 0, -36, 0, 8), 352, 222, 1, 90) + lode(360, 120, 1.0) + arrow(420, 236, 420, 180) + lab(600, 110, 'lodestone') + lab(590, 210, 'iron arrowhead') + lab(620, 470, 'an arm with a bandage'), 'Out of the wound, without cutting more')
fishy = lambda x, y, s, rot: g(f'<path class="o" d="M-70,0 Q-20,-34 40,-10 L74,-28 L66,0 L74,28 L40,10 Q-20,34 -70,0Z" fill="#6d7282"/>' + circ(-46, -4, 4, WHT), x, y, s, rot)
save('expl.6.2', circ(400, 300, 180, BRS) + circ(400, 300, 152, SKY) + fishy(400, 300, 1.5, -90) + big(400, 540, 'S', 44, BLUE) + big(400, 96, 'N', 40, RED) + lab(695, 230, 'a brass bowl|with water') + lab(108, 290, 'iron fish,|rubbed with|a lodestone', 25), '', 'The nose turns to the south and stays there')
terr = ''
for a in range(0, 360, 45):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); x, y = 400 + 165 * c, 310 + 165 * s; d = bdeg(x, y, (400, 322), (400, 298)); terr += g(f'<polygon points="36,0 0,8 0,-8" fill="{RED}" stroke="{INK}" stroke-width="2"/><polygon points="-36,0 0,8 0,-8" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>', round(x), round(y), 1, round(d))
save('expl.7.0', circ(400, 310, 122, '#4a4d5a') + lab(400, 302, 'a ball of|lodestone', 29, WHT) + terr + lab(400, 98, 'one pole') + lab(400, 548, 'the other pole') + lab(118, 270, 'in the middle|the needle|lies along|the ball', 25) + lab(668, 120, 'near a pole|it tips down', 25), "Gilbert's little Earth")
def earth(x, y, r, lands=True):
    b = circ(x, y, r, '#5aa7d6')
    return b + (g('<path d="M-60,-60 Q-20,-86 10,-62 Q26,-40 4,-22 Q12,4 -14,20 Q-30,-6 -52,-18 Q-74,-36 -60,-60Z" fill="#7db863"/><path d="M34,-30 Q66,-36 74,-8 Q70,26 48,40 Q30,26 36,2 Q26,-14 34,-30Z" fill="#7db863"/><path d="M-30,64 Q6,52 34,68 Q10,84 -18,80Z" fill="#7db863"/>', x, y, r / 100) if lands else '')
def efield(x, y, r, angs, off=.35, rot=0, **k):  # the red end of a compass follows the lines from south to north
    t = math.radians(rot); N, S = (x - r * off * math.sin(t), y + r * off * math.cos(t)), (x + r * off * math.sin(t), y - r * off * math.cos(t))
    return ''.join(fline(N, S, a + rot, **k) for a in angs), N, S
ef, N_, S_ = efield(400, 300, 130, (90, 76, 62, 45, 25, 104, 118, 135, 155))
save('expl.7.1', inside(ef, 0, 72, 800, 474) + earth(400, 300, 130) + compass(628, 300, 42, 0) + tag(400, 126, 'North Pole') + tag(400, 490, 'South Pole') + tag(724, 380, 'compass') , 'The Earth has a field all around it')
save('expl.7.2', circ(330, 315, 225, '#a9693f') + circ(330, 315, 216, '#c98a5a') + circ(330, 315, 122, '#f08a28') + circ(330, 315, 43, '#ffe9a0') + ''.join(bend(f'M{330+88*math.cos(a)-20:.0f},{315+84*math.sin(a):.0f} q18,-22 38,0', round(330 + 88 * math.cos(a) + 18), round(315 + 84 * math.sin(a) + 2), 50, 4, WHT) for a in (0.2, 1.5, 2.7, 3.9, 5.2)) + ln(330, 90, 330, 193, 6) + ln(316, 90, 344, 90, 6) + ln(316, 193, 344, 193, 6) + lab(404, 180, '2,900 km', 25, WHT) + ''.join(ln(x1, y1, 590, y2, 3) for x1, y1, y2 in ((508, 180, 132), (480, 262, 232), (420, 350, 342), (350, 335, 452))) + lab(600, 130, 'crust: thin,|we live on it', 23, a='start') + lab(600, 230, 'mantle: hot rock', 23, a='start') + lab(600, 335, 'outer core:|liquid iron', 23, a='start') + lab(600, 450, 'inner core:|solid iron', 23, a='start'), 'The Earth, cut open')
save('expl.7.3', cardb(400, 150, 330, 100, 'liquid iron moves', '#f9c9a0') + cardb(620, 390, 300, 110, 'electricity flows|in the iron', '#fdeec0') + cardb(180, 390, 300, 110, 'there is a|magnetic field', '#cfe6e2') + arrow(520, 212, 600, 322) + arrow(458, 390, 342, 390) + arrow(200, 322, 290, 212), 'How the field keeps going')
ec = lambda x, d: earth(x, 260, 110) + lab(x, 132, 'north') + compass(x, 440, 62, d)
save('expl.8.0', ec(210, 0) + ec(590, 180) + lab(210, 545, 'today', 30) + lab(590, 545, 'after a flip', 30) + lab(400, 430, 'The red end|is the same|end', 24), 'One compass, before and after')
R = random.Random(8); pts = [(25 + (i % 4) * 50 + R.randint(-8, 8), 50 + (i // 4) * 62 + R.randint(-8, 8)) for i in range(12)]
lav = lambda x, f, degs, t: rect(x, 140, 220, 290, f, 20) + ''.join(ar(x + p[0] + 4, 140 + p[1] + 10, 32, d, WHT, 5, 11) for p, d in zip(pts, degs)) + lab(x + 110, 470, t, 25)
save('expl.8.1', lav(30, '#e0562b', [R.uniform(0, 360) for _ in pts], 'hot lava: the grains|point all ways') + lav(290, '#a4523c', [-90] * 12, 'it cools: they line up|along the field') + lav(550, '#5c5f6e', [-90] * 12, 'hard rock:|now they are stuck') + arrow(400, 126, 400, 84, 8, TEAL) + lab(520, 112, "Earth's field", 25, TEAL), 'How a rock remembers the field', 'Each white arrow is a tiny grain of magnetite')
cols = [(0, 60, -90), (60, 50, 90), (110, 80, -90), (190, 50, 90), (240, 90, -90)]
st8 = ''.join(rect(c + s * (o + w / 2) - w / 2, 130, w, 300, '#9db0cf' if d < 0 else '#5f7196', 0) + ''.join(ar(c + s * (o + w / 2), yy, 46, d, WHT, 6, 13) for yy in (190, 280, 370)) for c in (400,) for s in (-1, 1) for o, w, d in cols)
save('expl.8.2', st8 + rect(393, 130, 14, 300, RED, 0) + lab(400, 110, 'the crack', 26, RED) + arrow(330, 470, 170, 470) + arrow(470, 470, 630, 470) + lab(400, 515, 'new rock moves away to both sides', 26), 'The floor of the ocean, from above', 'Arrow up: field as today. Arrow down: flipped')
save('expl.9.0', circ(400, 300, 190, '#9db0bb') + circ(400, 300, 172, SKY) + ''.join(rect(x, 110, 26, 380, COP, 10) for x in (130, 160, 614, 644)) + turtle(400, 300, 1, -35) + arrow(470, 250, 540, 200) + lab(140, 535, 'coils of wire') + lab(660, 535, 'coils of wire') + lab(400, 535, 'pool from above'), 'Which way does the young turtle swim?')
save('expl.9.2', ''.join(path(f'M150,{y} q-30,-24 -60,0 t-60,0', w=5) for y in (285, 315)) + rect(150, 210, 460, 180, '#cfe7c4', 90) + ''.join(rect(215 + k * 48, 278, 36, 42, '#22252f', 6) for k in range(7)) + lab(380, 180, 'bacterium, much, much bigger') + lab(380, 430, 'a row of magnetite crystals') + ln(380, 405, 380, 326, 3) + compass(700, 300, 62, 90) + lab(700, 400, 'compass') + lab(80, 360, 'tails'), 'A compass needle inside a living body', "The Earth's field turns both the same way")
bat = lambda x, y, s=1: g(rect(-70, -24, 132, 48, '#4a90d9', 7) + rect(62, -10, 10, 20, STL, 3) + rect(26, -24, 36, 48, '#f0b429', 5) + big(44, 11, '+', 30) + ln(-58, 0, -42, 0, 5), x, y, s)
def loopw(d, c=COP): return path(d, w=12) + path(d, w=7, col=c)
save('expl.10.0', loopw('M330,450 L160,450 L160,170 L640,170 L640,450 L560,450') + loopw('M472,450 L512,450') + rect(500, 438, 70, 24, WOOD, 4) + lab(536, 500, 'switch, on') + bat(400, 450) + lab(396, 510, 'battery') + arrow(330, 140, 470, 140) + lab(400, 124, 'electricity flows', 25, RED) + compass(400, 255, 64, 55) + lab(552, 262, 'the needle|has turned', 24), 'A wire can turn a compass')
coil = lambda x, y, n=6: ''.join(el(x + k * 26, y, 20, 70, 'none') + f'<ellipse cx="{x+k*26}" cy="{y}" rx="20" ry="70" fill="none" stroke="{COP}" stroke-width="8"/>' for k in range(n))
save('expl.10.1', loopw('M310,330 L310,470 L570,470') + loopw('M440,330 L440,410 L570,410') + coil(310, 250) + mag(140, 250, 180, 54, 0, 'S', 'N') + arrow(90, 180, 220, 180) + circ(630, 440, 76, WHT) + path('M584,430 A50,50 0 0 1 676,430', w=4) + ln(630, 470, 660, 400, 6, RED) + lab(640, 318, 'meter: it shows|that electricity flows', 24) + lab(400, 145, 'coil of wire'), 'A moving magnet makes electricity')
save('expl.11.0', rect(30, 250, 110, 100, GREY, 8) + lab(85, 395, 'hot silver') + ''.join(circ(165 + k * 36, 300, 9, '#dfe3ea') for k in range(4)) + poly([(310, 120), (500, 120), (500, 220), (405, 262), (310, 220)], RED) + rect(310, 340, 190, 100, BLUE, 4) + big(405, 190, 'N', 42, WHT) + big(405, 405, 'S', 42, WHT) + path('M310,300 Q480,300 650,210', w=4) + path('M310,300 Q480,300 650,390', w=4) + rect(650, 120, 24, 360, '#dff1f7', 2) + rect(644, 190, 36, 34, GREY, 8) + rect(644, 376, 36, 34, GREY, 8) + lab(735, 214, 'up', 28) + lab(735, 402, 'down', 28) + lab(735, 308, 'nothing', 24) + lab(660, 515, 'glass plate') + lab(405, 490, 'the two poles of a magnet'), 'Two marks, and not one wide smudge')
save('expl.12.0', f'<rect x="0" y="0" width="800" height="600" fill="#4d5a7a"/>' + f'<path class="o" d="M-10,430 Q200,360 400,400 T810,380 L810,610 L-10,610Z" fill="#a58a5c"/>' + cloud(400, 130, 1.9, '#2c3146') + poly([(400, 180), (360, 290), (396, 290), (370, 398), (452, 262), (412, 262), (440, 180)], YEL) + ''.join(f'<ellipse cx="376" cy="420" rx="{r}" ry="{r*.34}" fill="none" stroke="#bff0e6" stroke-width="5" stroke-dasharray="12 9"/>' for r in (70, 130, 190)) + lode(376, 424, .5) + lode(226, 460, .45) + lode(520, 440, .45) + big(400, 540, 'dashed rings: the strong magnetic field', 27, WHT) + big(640, 130, 'lightning', 28, WHT), '', '')
def smag(x, y, r=46): ef, *_ = efield(x, y, r, (8, -12, -35, 172, 192, 215), w=3, heads=False); return ef + earth(x, y, r)
wind = ''.join(path(f'M150,{300+d} C340,{300+d} 380,{300+s*e} 520,{300+s*e} L760,{300+s*(e+10)}', w=5, col='#e8a317') + g('<polygon points="-12,-11 14,0 -12,11" fill="#e8a317"/>', 250, 300 + d, 1, 0) for s, d, e in ((-1, -30, 150), (-1, -80, 185), (-1, -130, 215), (1, 30, 150), (1, 80, 185), (1, 130, 215)))
save('expl.13.0', circ(20, 300, 120, YEL) + lab(68, 305, 'Sun', 28) + wind + f'<path d="M800,175 L590,180 Q440,190 430,300 Q440,410 590,420 L800,425Z" fill="#cfe6e2" stroke="{TEAL}" stroke-width="5"/>' + smag(560, 300) + lab(290, 120, 'solar wind', 26, '#a86a00') + lab(690, 385, "Earth's field", 25, TEAL), 'The shield around the Earth', 'Not to scale')
frog = lambda x, y, s=1: g(el(-52, 30, 30, 15, '#5aa84a', 25) + el(52, 30, 30, 15, '#5aa84a', -25) + el(0, 8, 56, 40, '#6fbf58') + el(0, 20, 34, 22, '#d6efc0') + circ(-24, -32, 15, '#6fbf58') + circ(24, -32, 15, '#6fbf58') + dot(-24, -33, 7) + dot(24, -33, 7) + path('M-18,4 q18,12 36,0', w=3), x, y, s)
save('expl.14.0', rect(230, 110, 110, 400, STL, 10) + rect(460, 110, 110, 400, STL, 10) + rect(230, 440, 340, 70, STL, 10) + frog(400, 260, .85) + arrow(400, 196, 400, 130, 8, GRN) + arrow(400, 310, 400, 376, 8, RED) + lab(120, 170, 'the push of|the magnet|(up)', 26, GRN) + lab(690, 330, 'the pull of|the Earth|(down)', 26, RED) + lab(400, 484, 'giant magnet, cut open', 23), 'A frog who floats')
save('expl.14.1', ln(400, 90, 400, 300, 4) + rect(190, 290, 420, 18, '#e8593b', 8) + circ(180, 300, 34, '#7fa84a') + circ(620, 300, 34, '#7fa84a') + rmag(720, 300, 30, '#c9ced8') + lab(715, 375, 'strong|magnet') + bend('M620,250 Q590,190 510,180', 506, 180, 185) + lab(570, 160, 'moves away, very slowly') + lab(180, 380, 'grape') + lab(600, 380, 'grape') + lab(400, 345, 'drinking straw') + lab(300, 130, 'thread'), 'Grapes are mostly water')
# ---- things needed
def need(key_, title, items):
    n = len(items); cols = 2 if n <= 2 else 3 if n <= 6 else 4; rows = -(-n // cols); b = ''; W, H = 780 / cols, 510 / rows
    for i, (d, l) in enumerate(items):
        r = i // cols; inrow = min(cols, n - r * cols); x = 400 + (i % cols - (inrow - 1) / 2) * W; y = 74 + r * H
        k = 1.6 if rows == 1 else min(1.25, (H - 70) / 120); b += rect(round(x - W / 2 + 6), round(y + 4), round(W - 12), round(H - 10), '#fffdf4', 12) + g(d, round(x), round(y + (H - 62) / 2 + 4), k) + lab(round(x), round(y + H - (48 if '|' in l else 30)), l, 23 if cols == 4 else 24)
    save('flow.' + key_, b, title)
MAG, MAG2, ND, BW, PP, TH = mag(0, 0, 130, 44), mag(-34, -14, 96, 36) + rmag(48, 14, 26), needle(0, 0, 130), g(f'<path class="o" d="M-70,-26 Q-62,50 0,50 Q62,50 70,-26Z" fill="#d8ebe4"/>' + el(0, -26, 70, 16, SKY), 0, 0), rect(-50, -42, 100, 84, WHT, 3), spool(0, 0)
NB = rect(-46, -50, 92, 100, WHT, 5) + ''.join(ln(-30, k, 30, k, 2, GREY) for k in range(-26, 40, 16)) + pencil(20, 10, .6, -50)
SP, CL = pin(-45, 0, 90), g(clip(-26, -36) + clip(20, -30, 1, 20), 0, 0); COMP = compass(0, 0, 58, 0, True)
need('a1', 'You need a magnet and 8 small things', [(MAG, 'a magnet'), (spin(0, 0), 'steel safety pin'), (key(-38, 0), 'brass key'), (cwire(0, 0), 'copper wire'), (foil(0, 0), 'foil'), (spoon(-28, 0), 'steel spoon'), (coin(0, 0, 40), 'a coin'), (pencil(0, 0), 'a pencil'), (clip(0, -38), 'a paper clip')])
need('e1', 'You need', [(ND, 'sewing needle'), (MAG2, 'a strong magnet'), (rect(-34, -34, 68, 68, WHT, 2), 'small paper'), (BW, 'bowl of water,|not steel'), (SP, 'a small pin'), (phone(0, 0, .75), 'phone or compass')])
need('e2', 'You need', [(mag(-30, -24, 110, 36) + rmag(48, -20, 24) + rect(-40, 12, 80, 40, YEL, 6), '3 different|magnets'), (circ(0, 0, 24, '#dfe3ea'), 'neodymium|magnet, if any'), (CL + clip(-4, -30, 1, -35), 'about 20 steel|paper clips'), (NB, 'pencil and|notebook')])
need('e3', 'You need', [(MAG, 'a strong magnet'), (zbag(0, 0, .7), 'small plastic bag'), (cup(-34, 0, .7) + cup(36, 0, .7, '#8a6a48'), 'dry sand or soil|from 2 or 3 places'), (el(0, 0, 76, 36, WHT) + el(0, 0, 54, 24, '#f3f3ee'), 'a plate'), (PP, 'white paper'), (lens(-10, -12), 'magnifying glass,|if you have one')])
need('a2', 'You need', [(jar(0, 0), 'black sand or|iron filings, in a jar'), (MAG, 'a bar magnet'), (PP + pencil(20, 10, .7, -40), 'stiff paper|and a pencil'), (book(0, -22, 130, 40) + book(0, 22, 130, 40, '#e8593b'), 'two books')])
need('a3', 'You need', [(path('M-60,-20 q30,60 60,0 t60,10', w=7, col='#a9794a') , 'string, 3 metres'), (rect(-50, -36, 60, 46, '#fdf3c9', 4) + rect(-20, -16, 60, 46, '#dde8f6', 4) + crayon(20, 40, RED), '12 small cards|and crayons'), (''.join(rect(-50 + k * 36, -36, 18, 72, WOOD, 4) + ln(-50 + k * 36, -4, -32 + k * 36, -4, 4) for k in range(3)), 'clothes pegs|or tape')])
need('a4', 'You need', [(ND, 'a needle that|is a magnet'), (TH + rect(54, -30, 20, 30, '#fdeec0', 2), 'thread and|a bit of tape'), (MAG, 'a bar magnet'), (PP + pencil(10, 0, .7, -40) + rect(-64, 46, 128, 16, YEL, 2), 'paper, pencil|and ruler')])
need('a5', 'You need', [(rect(-64, -18, 112, 36, '#7b4fb5', 14) + ln(48, 0, 66, 18, 10, '#7b4fb5'), 'a soft cloth|for a blindfold'), (''.join(cardb(0, -66 + k * 42, 122, 38, t, '#fdf3c9', 16) for k, t in enumerate(('WEAK', 'MEDIUM', 'STRONG', 'VERY STRONG'))), '4 cards'), (rect(-58, -40, 116, 80, '#e8593b', 28), 'a cushion')])
need('a6', 'You need', [(rect(-56, -40, 112, 80, '#26305a', 3), 'dark paper'), (crayon(0, -34, GRN) + crayon(0, -10, RED) + crayon(0, 14, '#7b4fb5') + crayon(0, 38, WHT), 'chalk or crayons'), (rect(-60, -44, 120, 88, '#151b33', 3) + path('M-50,0 Q0,-40 50,-6', w=12, col='#5fd08a'), 'the aurora photo|in the first step')])
need('a7', 'You need', [(needle(0, -24, 130) + mag(0, 20, 90, 32), 'magnetised needle|and your magnet'), (tongs(-70, 0), 'tongs or pliers'), (rect(-60, 20, 120, 24, DARK, 6) + flame(0, -12, .5), 'gas stove, used|only by a grown-up'), (SP, 'a small pin'), (el(0, 0, 76, 32, STL) + el(0, 0, 56, 20, '#dfe3ea'), 'steel plate or tile')])
need('p1', 'You need', [(BW + needle(0, -30, 70), 'needle and bowl, or|a bought compass'), (NB, 'notebook|and pencil'), (rect(-66, -46, 132, 92, WHT, 3), 'a large sheet|of paper')])
need('c1', 'You need', [(ND, 'a needle that|is a magnet'), (TH, 'thread'), (bottle(0, 6, .55), 'bottle or jar'), (pin(-30, -30, 70, 60) + eraser(20, 30, .8), 'pin and eraser|or cork'), (rect(-60, -30, 60, 56, WOOD, 3) + circ(30, 0, 26, '#fdeec0') + circ(30, 0, 12, '#fff6e0'), 'cardboard|and tape'), (g(f'<path class="o" d="M-28,-36 L28,-36 L20,40 L-20,40Z" fill="#fff"/>', 0, 0), 'small paper cup')])
need('c2', 'You need', [(COMP, 'a compass, or|needle on a thread'), (circ(-30, 0, 40, YEL) + rect(-10, 24, 80, 16, '#fdeec0', 2) + ''.join(ln(k * 14, 26, k * 14, 34, 2) for k in range(5)), 'measuring tape'), (PP + pencil(10, 0, .7, -40), 'pencil and|paper')])
# ---- steps
S3 = lambda k: save(k, note(190, 120, ['I think ...', 'I saw ...', 'because ...']) + pencil(690, 430, 1.1, -60), 'Three things to say or write')
for k in ('setup.e1.6', 'setup.e2.4', 'setup.e3.4'): S3(k)
eight = [(spin(0, 0, .9), 'safety pin'), (key(-38, 0, .9), 'brass key'), (cwire(0, 0, .9), 'copper wire'), (foil(0, 0, .9), 'foil'), (spoon(-28, 0, .9), 'steel spoon'), (coin(0, 0, 36), 'coin'), (pencil(0, 0, .9), 'pencil'), (clip(0, -36), 'paper clip')]
save('setup.a1.0', ''.join(g(d, 110 + (i % 4) * 193, 140 + (i // 4) * 130) + lab(110 + (i % 4) * 193, 204 + (i // 4) * 130, l, 23) for i, (d, l) in enumerate(eight)) + box(40, 370, 340, 170, '#e9f3e4') + box(420, 370, 340, 170, '#f7e4dc') + lab(210, 445, 'I think the magnet|pulls these', 27) + lab(590, 445, "I think it doesn't|pull these", 27), 'Guess first')
save('setup.a1.1', table(430) + arm(400, 120, -90, .8) + mag(400, 210, 120, 60, 90, 'S', 'N') + q(400, 340, 80) + ''.join(g(d, 110 + i * 193, 480, .85) for i, (d, l) in enumerate([eight[0], eight[1], eight[4], eight[7]])) + arrow(470, 210, 470, 290), 'One thing at a time', low=True)
save('setup.a1.2', fingers(250, 210, 150, 1) + spin(300, 200, 1.3) + fingers(560, 400, 20, 1) + key(470, 400, 1.3) + lab(300, 290, 'steel pin', 29) + lab(500, 490, 'brass key', 29) + q(400, 330, 90), 'What is different inside?')
save('setup.e1.0', bowl(300, 320, 180, paper=-25) + fridge(690, 300, .9) + arrow(500, 470, 615, 470, 6, TEAL) + arrow(600, 470, 495, 470, 6, TEAL) + lab(556, 515, 'one big step', 25, TEAL) + lab(300, 545, 'plastic or glass bowl, from above', 25) + q(300, 226, 56), 'Float the plain needle')
touch = lambda x, y, c=STL: fingers(x - 210, y - 60, 180, .9) + needle(x - 80, y - 32, 240, 15, c) + pin(x + 34, y + 30, 90)
save('setup.e1.1', table(400) + touch(360, 380) + q(580, 300, 100) + lab(410, 480, 'small pin') + lab(330, 260, 'plain needle'), 'Can the needle lift the pin?')
save('setup.e1.2', table(440) + stroke(400, 405) + lab(190, 490, 'the eye|(the hole)') + lab(620, 490, 'the point') + big(690, 200, '50 times', 34, RED), 'Stroke the needle')
save('setup.e1.3', table(400) + touch(360, 380) + q(580, 300, 100) + lab(410, 480, 'small pin') + lab(330, 260, 'stroked needle'), 'Try the pin again')
save('setup.e1.4', bowl(400, 310, 180) + rect(360, 270, 80, 80, WHT, 2) + q(400, 340, 80) + bend('M600,220 A220,220 0 0 1 560,470', 556, 476, 128) + bend('M200,400 A220,220 0 0 1 240,150', 244, 146, -50) + lab(690, 180, 'a quarter|turn') , 'Turn the bowl, not the needle', 'Then wait until the needle is still')
save('setup.e1.5', bowl(220, 300, 150) + rect(190, 270, 60, 60, WHT, 2) + q(220, 326, 60) + phone(660, 300, 1.4) + arrow(520, 300, 400, 300, 6, TEAL) + arrow(440, 300, 575, 300, 6, TEAL) + lab(485, 260, 'one big step', 27, TEAL) + lab(220, 490, 'your bowl') + lab(660, 440, 'phone compass'), 'Where is north?')
save('setup.e2.0', table(430) + mag(150, 400, 180, 58) + rmag(400, 385, 46) + rect(570, 350, 150, 80, YEL, 8) + circ(645, 390, 22, '#e8593b') + ''.join(q(x, 300, 80) for x in (150, 400, 645)) + lab(150, 490, 'bar magnet') + lab(400, 490, 'round magnet') + lab(645, 490, 'fridge magnet'), 'Which one is the strongest?')
save('setup.e2.1', arm(330, 110, -60, .8) + mag(300, 170, 140, 60, 90, 'S', 'N') + clip(300, 238, 1.3) + clip(300, 330, 1.3) + clip(330, 440, 1.3, -10) + fingers(360, 490, 20, .9) + bend('M420,420 Q400,400 352,420', 348, 424, 160) + lab(590, 330, 'the next clip|goes under the|lowest one') + lab(600, 110, 'Hang a chain', 33), '')
save('setup.e2.2', ''.join(ln(170 + k * 40, 110, 170 + k * 40, 430, 2, '#b9c8d8') for k in range(13)) + ''.join(ln(170, 110 + k * 40, 650, 110 + k * 40, 2, '#b9c8d8') for k in range(9)) + ln(170, 430, 660, 430, 6) + ln(170, 430, 170, 100, 6) + ''.join(big(150, 438 - k * 40, k, 22) for k in range(0, 9, 2)) + lab(70, 250, 'clips', 26) + ''.join(lab(x, 470, t, 28) for x, t in ((270, 'A'), (410, 'B'), (550, 'C'))) + lab(410, 515, 'your magnets', 26) + ''.join(f'<path d="M{x-20},430 L{x-20},330 L{x+20},330 L{x+20},430" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="8 7"/>' + q(x, 400, 40) for x in (270, 410, 550)), 'How tall will each bar be?')
save('setup.e2.3', mag(330, 130, 120, 60, 90, 'S', 'N') + arrow(410, 190, 410, 90) + lab(560, 130, 'magnet goes away') + clip(330, 240, 1.3) + fingers(368, 262, 0, .9) + clip(330, 332, 1.3) + clip(330, 424, 1.3) + q(210, 430, 80), 'Hold the top clip')
save('setup.e3.0', table(440) + ''.join(cup(x, 360, 1.5, f) + lab(x, 500, t, 27) for x, f, t in ((150, '#6b4a32', 'flower pot'), (400, SAND, 'building sand'), (650, '#b08a58', 'park'))) + lab(400, 200, 'Write on each cup where it comes from', 27), 'Sand or soil from different places')
bagm = lambda x, y, s=1: zbag(x, y, s, mag(0, 10, 130, 46))
save('setup.e3.1', plate(380, 400, 1.5) + bagm(360, 330) + arm(430, 290, -40, .8) + arrow(210, 480, 530, 480) + lab(210, 180, 'the magnet is|inside the bag') + big(700, 545, '10 times', 32, RED), 'Pull the magnet through the sand')
save('setup.e3.2', poly([(150, 420), (600, 420), (670, 530), (80, 530)], WHT) + zbag(370, 330, 1.1) + arm(480, 330, 0, .75) + mag(370, 180, 110, 46, 90, 'S', 'N') + arm(392, 150, -60, .7, '#e8593b') + arrow(300, 230, 300, 130) + lens(690, 440, .9) + lab(360, 500, 'white paper'), 'Magnet out, bag stays', low=True)
save('setup.e3.3', ''.join(plate(x, 400, .95, sd) + bagm(x, 310, .8) + lab(x, 160, t, 28) + big(x, 520, '10 times', 28, RED) for x, sd, t in ((205, 3, 'building sand'), (595, 9, 'sand from the park'))), 'The same for every place')
# games
sq = [(40 + (k % 7) * 104, 100 + (k // 7) * 130) for k in range(21)]; sq = [((40 + (6 - k % 7) * 104) if (k // 7) % 2 else x, y) for k, (x, y) in enumerate(sq)]
def board(ships=True):
    b = f'<rect x="10" y="74" width="780" height="420" rx="16" fill="#8cc4ea"/>'
    for k, (x, y) in enumerate(sq):
        b += rect(x, y, 92, 100, {0: '#f9d9a0', 20: '#f9d9a0', 4: '#c9cedd', 9: '#c9cedd', 15: '#c9cedd', 11: '#cfe7c4', 6: '#f0d2cc', 13: '#f0d2cc'}.get(k, WHT), 8) + big(x + 18, y + 26, k, 23)
        if k in (4, 9, 15): b += cloud(x + 46, y + 62, .55)
        if k in (6, 13): b += anchor(x + 46, y + 64, .5)
        if k == 11: b += turtle(x + 44, y + 62, .5)
    return b + lab(sq[20][0] + 46, sq[20][1] + 66, 'Aden', 25) + lab(sq[0][0] + 46, sq[0][1] + 93, 'start', 23)
save('setup.g1.0', board() + ship(64, 158, .36, '#e8593b') + ship(106, 158, .36, YEL) + cloud(112, 126, .3) + lab(400, 535, 'Ships and storm cloud start at Khambhat', 27), 'The sea from Khambhat to Aden')
save('setup.g1.1', box(150, 110, 500, 130, '#fdf3c9') + lab(400, 165, 'Will a magnet pull|a brass key?', 32) + mag(240, 380, 180, 58) + key(510, 380, 1.4) + q(400, 405, 90), 'A question for practice')
save('setup.g1.2', rect(70, 120, 110, 150, '#fdf3c9', 8) + big(125, 215, '?', 60) + arrow(200, 195, 270, 195) + dice(330, 195, 1.3) + arrow(390, 195, 460, 195) + ''.join(rect(480 + k * 72, 165, 66, 66, WHT, 6) for k in range(4)) + ship(514, 205, .5, '#e8593b') + bend('M520,150 Q610,90 700,150', 706, 156, 50) + lab(250, 310, 'right answer: roll and sail', 27, GRN) + ''.join(rect(200 + k * 84, 400, 78, 78, WHT, 6) for k in range(5)) + cloud(240, 440, .5) + bend('M245,390 Q325,330 400,390', 406, 396, 50) + lab(400, 525, 'after everybody: the storm moves 2', 27), 'One round')
save('setup.g1.3', rect(90, 150, 260, 280, '#f0d2cc', 12) + anchor(220, 290, 1.7) + lab(220, 470, 'IRON ANCHOR') + compass(560, 290, 105, -90) + lab(560, 130, 'north is up here') + lab(560, 450, 'but the needle points|at the iron', 26, RED), 'What is wrong with the compass?')
save('setup.g1.4', f'<rect x="0" y="330" width="800" height="270" fill="#8cc4ea"/>' + ship(180, 300, 1.2, '#e8593b') + ship(380, 300, 1.2, YEL) + cloud(100, 170, 1) + poly([(600, 330), (680, 240), (740, 280), (810, 220), (810, 330)], '#a9794a') + lab(700, 215, 'Aden') + turtle(450, 460, 1) + circ(560, 420, 8, WHT) + circ(580, 396, 12, WHT) + el(660, 400, 76, 44, WHT) + q(660, 424, 64), 'Who came first? And how do turtles do it?')
CP = ['#e8593b', '#4a90d9', '#3f9b52', '#7b4fb5', '#f0a03a', '#35907f']
save('setup.g2.0', f'<rect class="o" x="60" y="80" width="680" height="450" rx="10" fill="#efe0c2"/>' + ''.join(top(x, y, d, c, True, 1.1) for (x, y, d), c in zip([(180, 190, 200), (380, 170, 60), (600, 200, -50), (220, 400, 100), (420, 340, 170), (620, 420, 20)], CP)) + top(400, 480, -90, INK, False) + lab(490, 500, 'caller'), 'The room from above')
save('setup.g2.1', kid(400, 200, 1.1, '#35907f', ((-44, -40), (44, -40)), grown=True) + cardb(400, 110, 200, 70, 'WOOD!', '#fdf3c9', 34) + ''.join(kid(x, 360, .85, c) + q(x, 300, 50) for x, c in ((130, CP[0]), (270, CP[1]), (540, CP[3]), (680, CP[4]))), 'What do you do now?')
save('setup.g2.2', ''.join(cardb(x, 140, 230, 90, t, '#fdf3c9', 34) + circ(x, 370, 130, '#efe0c2') + ''.join(circ(x + 80 * math.cos(a), 370 + 80 * math.sin(a), 16, c) for a, c in zip([k * 1.047 for k in range(6)], CP)) + q(x, 395, 70) for x, t in ((220, 'STROKE!'), (580, 'HEAT!'))), 'How did you all stand?')
save('setup.g2.3', ''.join(cardb(x, 260, 220, 150, t, '#fdf3c9', 32) for x, t in ((145, 'WOOD!'), (400, 'PLASTIC!'), (655, 'BRASS!'))) + q(400, 470, 110), 'Why did nobody move?')
# a2
side = lambda dip=0: book(170, 440, 190, 46) + book(170, 394, 190, 46, '#e8593b') + book(630, 440, 190, 46, '#3f9b52') + book(630, 394, 190, 46, '#7b4fb5') + mag(400, 434, 200, 56)
save('setup.a2.0', table(464) + side() + rect(110, 358, 580, 10, WHT, 2) + grains(400, 300, 90, 46, 40) + grains(400, 352, 140, 4, 40, 3) + fingers(430, 230, -35, .9) + lab(190, 320, 'paper') + lab(400, 510, 'magnet') + lab(170, 510, 'book') + lab(630, 510, 'book'), 'A paper bridge over the magnet')
save('setup.a2.1', rect(130, 120, 480, 340, WHT, 4) + grains(370, 290, 200, 130, 220, 5) + q(370, 320, 100) + point(590, 330, 20, 1) + ''.join(ln(606 + 20 * math.cos(a), 300 + 20 * math.sin(a), 606 + 38 * math.cos(a), 300 + 38 * math.sin(a), 5, RED) for a in (-2.4, -1.6, -.8)) + lab(340, 505, 'the magnet is under the paper'), 'Tap the edge gently')
ef2, *_ = efield(210, 300, 84, (90, 74, 58, 40, 20, 106, 122, 140, 160), w=3)
save('setup.a2.2', inside(ef2, 20, 80, 380, 436) + earth(210, 300, 84) + rect(440, 130, 330, 340, WHT, 4) + lab(605, 290, 'your pattern|goes here', 29) + lab(210, 548, 'the field around the Earth'), 'Do they look alike?')
save('setup.a2.3', poly([(180, 160), (470, 250), (450, 330), (150, 270)], WHT) + poly([(150, 270), (450, 330), (470, 250), (446, 290), (170, 226)], '#e9e9e2') + grains(350, 284, 60, 12, 50) + grains(480, 345, 14, 50, 30, 4) + g(f'<path class="o" d="M-36,-40 L36,-40 L40,-26 L40,50 L-40,50 L-40,-26Z" fill="#dff1f7"/><rect x="-36" y="20" width="72" height="27" fill="#22252f"/>', 484, 430, 1.3) + arm(170, 220, 180, .8) + lab(630, 440, 'small jar'), 'Back into the jar')
# a3
save('setup.a3.0', rect(220, 120, 360, 300, '#fdf3c9', 10) + big(400, 185, '1044', 46) + fishy(400, 260, 1.3, 0) + lab(400, 345, 'China: an iron fish|that points south', 27) + rect(40, 300, 130, 100, '#dde8f6', 8) + rect(640, 180, 130, 100, '#e3efdc', 8) + big(705, 240, '1600', 30) + big(105, 360, '1936', 30) + crayon(300, 490, RED, -10, 1.3) + crayon(460, 490, BLUE, 8, 1.3), 'A year, a few words and a picture')
def strung(names=None):
    b = path('M20,150 Q400,260 780,150', w=5, col='#a9794a')
    for k in range(12):
        x = 62 + k * 61.5; y = 150 + 55 * (1 - ((x - 400) / 380) ** 2); b += rect(x - 26, y + 6, 52, 74, ['#fdf3c9', '#dde8f6', '#e3efdc', '#f6dcd6'][k % 4], 4) + rect(x - 5, y - 10, 10, 30, WOOD, 2)
    return b
save('setup.a3.1', strung() + arrow(110, 400, 690, 400) + lab(120, 450, 'oldest') + lab(690, 450, 'newest'), '12 cards on a string')
save('setup.a3.2', strung() + ''.join(lab(x, y, t, 25) for x, y, t in ((70, 340, 'Greece'), (140, 390, 'China'), (220, 340, 'India'), (460, 390, 'England'), (530, 340, 'Denmark'), (640, 390, 'France'), (745, 340, 'USA'))) + ''.join(ln(x, y - 26, x2, y3, 3, GREY) for x, y, x2, y3 in ((70, 340, 62, 240), (140, 390, 123, 258), (220, 340, 185, 272), (460, 390, 492, 288), (530, 340, 553, 282), (640, 390, 615, 272), (745, 340, 738, 246))) + q(400, 510, 80), 'Who found out all this?')
# a4
save('setup.a4.0', fingers(400, 130, -25, .9) + ln(400, 134, 400, 360, 3) + needle(400, 364, 300) + rect(386, 352, 28, 26, '#fdeec0', 3) + lab(560, 300, 'thread, tied|at the middle') + lab(300, 440, 'a tiny piece of tape') + dashed([(200, 400), (600, 400)], GREY, 3) + lab(600, 440, 'level'), 'A hanging compass', low=True)
save('setup.a4.1', sheet(120, 80, 560, 440) + mag(400, 310, 150, 46) + ''.join(circ(400 + 205 * math.cos(math.radians(a)), 310 + 165 * math.sin(math.radians(a)), 8, RED) for a in range(0, 360, 45)) + ln(480, 310, 594, 310, 3, TEAL) + lab(540, 296, '8 cm', 26, TEAL) + ln(545, 90, 545, 180, 3) + needle(545, 184, 100, 20) + q(640, 190, 60) + lab(300, 225, 'draw an arrow|at each dot', 25), 'Which way at each dot?')
ef4, N4, S4 = efield(400, 300, 120, (74, 58, 40, 20, 106, 122, 140, 160), w=2, heads=False, col=GREY)
save('setup.a4.2', inside(ef4, 0, 20, 800, 525) + earth(400, 300, 120) + ''.join(ar(400 + 168 * math.cos(math.radians(a)), 300 + 168 * math.sin(math.radians(a)), 56, bdeg(400 + 168 * math.cos(math.radians(a)), 300 + 168 * math.sin(math.radians(a)), N4, S4), RED, 7, 16) for a in range(-80, 260, 40)) + tag(400, 530, 'South', 26) + tag(400, 84, 'North', 26), '', 'Red arrows: the way a compass points', True)
# a5
save('setup.a5.0', f'<rect x="0" y="330" width="800" height="270" fill="#efe0c2"/>' + ''.join(cardb(95 + k * 158, 430, 146, 84, t, WHT, 24) for k, t in enumerate(('WEAK', 'MEDIUM', 'STRONG', 'VERY|STRONG'))) + rect(660, 340, 126, 100, '#e8593b', 34) + lab(722, 480, 'your beach') + lab(95, 300, 'start here') + arrow(95, 320, 95, 372), 'The ocean in your room')
save('setup.a5.1', f'<rect x="0" y="420" width="800" height="180" fill="#efe0c2"/>' + ''.join(cardb(100 + k * 160, 520, 146, 60, t, WHT, 22) for k, t in enumerate(('WEAK', 'MEDIUM', 'STRONG', 'VERY|STRONG'))) + rect(676, 440, 116, 90, '#e8593b', 30) + kid(250, 270, 1.2, '#4a90d9', ((-60, 40), (70, 30)), blind=True) + kid(400, 220, 1.2, '#3f9b52', ((-70, 70), (50, 90)), grown=True) + el(590, 150, 96, 44, WHT) + poly([(500, 168), (516, 148), (446, 188)], WHT) + lab(590, 160, 'medium', 30), 'Listen after every step')
save('setup.a5.2', f'<rect x="0" y="330" width="800" height="270" fill="#8cc4ea"/>' + turtle(180, 450, 1.3) + circ(290, 380, 9, WHT) + circ(318, 350, 14, WHT) + rect(330, 110, 420, 230, WHT, 60) + ''.join(el(x, 250, 76, 26, SAND) + cardb(x, 190, 124, 46, 'STRONG', '#fdf3c9', 24) for x in (440, 640)) + q(540, 250, 66), 'Two beaches, the same strength')
# a6
night = lambda green=True: rect(150, 90, 500, 340, '#26305a', 3)
def aur(n=3): return ''.join(f'<path d="M{200+k*120},{330-k*8} Q{230+k*120},{230} {215+k*120},{150} L{290+k*120},{150} Q{300+k*120},{240} {275+k*120},{330-k*8}Z" fill="#57c17c" opacity=".85"/><path d="M{215+k*120},150 L{290+k*120},150 L{284+k*120},118 L{222+k*120},118Z" fill="#b5404a" opacity=".85"/>' for k in range(n))
mts = poly([(150, 430), (150, 380), (230, 310), (300, 370), (390, 290), (480, 370), (560, 320), (650, 390), (650, 430)], '#11162b')
mini = ''.join(f'<ellipse cx="{600+s*22}" cy="135" rx="22" ry="30" fill="none" stroke="#fff" stroke-width="3"/>' for s in (-1, 1)) + circ(600, 135, 18, '#5aa7d6')
save('setup.a6.1', night() + aur(2) + mts + mini + arm(480, 250, 30, .8) + rect(420, 236, 60, 22, '#57c17c', 5) + lab(400, 480, 'chalk on its side, swept like a curtain', 27), 'Draw the sky')
save('setup.a6.2', night() + aur() + mts + mini + sheet(150, 440, 500, 80) + ln(180, 496, 620, 496, 3, GREY) + pencil(660, 470, 1, 140), 'Write one sentence under it')
# a7
save('setup.a7.0', table(400) + touch(360, 380) + q(580, 300, 100) + lab(410, 480, 'small pin') + lab(330, 260, 'your needle'), 'Does it lift the pin now?')
save('setup.a7.1', rect(30, 384, 200, 46, DARK, 10) + flame(130, 322, 1) + needle(190, 290, 180, 180) + poly([(100, 290), (150, 280), (150, 300)], '#ff7a1a') + tongs(264, 290, -14) + arm(420, 250, -14, .8, '#7b4fb5') + kid(690, 270, .9, '#e8593b') + dashed([(600, 110), (600, 520)], RED, 5) + lab(520, 440, 'two big|steps', 26, RED) + lab(130, 470, 'gas flame') + lab(200, 218, 'the point', 24) + ln(168, 226, 138, 274, 3) + lab(400, 120, 'a grown-up|holds the tongs', 25), 'Only a grown-up heats the needle', 'Red-hot steel burns the skin at once', True)
save('setup.a7.2', rect(20, 90, 370, 420, '#f1ead6', 14) + rect(410, 90, 370, 420, '#f1ead6', 14) + needle(180, 280, 230, 15) + pin(292, 330, 76) + q(210, 210, 70) + lab(205, 430, 'touch the pin with|the end that glowed') + needle(595, 360, 270) + mag(510, 275, 130, 42, 78, 'S', 'N') + arrow(540, 398, 690, 398) + big(640, 180, '50 times', 32, RED) + lab(595, 450, 'then stroke it|and test again'), 'After 2 minutes')
save('setup.a7.3', rect(140, 110, 520, 380, WHT, 8) + ''.join(lab(170, 195 + k * 115, t, 29, a='start') + rect(530, 156 + k * 115, 90, 64, '#fdf3c9', 6) for k, t in enumerate(('before', 'after the heat', 'after stroking again'))) , 'Did it lift the pin? Yes or no')
# p1
save('setup.p1.0', bowl(270, 310, 165, paper=-90) + cardb(270, 105, 60, 56, 'N', WHT, 38) + phone(680, 300, 1.1) + arrow(520, 300, 450, 300, 6, TEAL) + arrow(480, 300, 610, 300, 6, TEAL) + lab(530, 262, 'one big step', 25, TEAL) + lab(270, 520, 'bowl, from above'), 'Your compass station')
sunm = lambda x, y, m: (circ(x, y, 20, YEL) + ''.join(ln(x + 27 * math.cos(a), y + 27 * math.sin(a), x + 36 * math.cos(a), y + 36 * math.sin(a), 4, '#e8a317') for a in [k * .785 for k in range(8)])) if not m else f'<path class="o" d="M{x+8},{y-22} a23,23 0 1 0 12,34 a18,18 0 0 1 -12,-34Z" fill="#dfe3ea"/>'
save('setup.p1.1', rect(110, 100, 580, 400, WHT, 8) + ln(400, 100, 400, 500, 3, GREY) + ''.join(lab(x, 150, t, 28) + sunm(x - 90, 230, 0) + sunm(x - 90, 380, 1) + ''.join(ln(x - 40, yy, x + 110, yy, 3, GREY) for yy in (215, 250, 365, 400)) for x, t in ((255, 'Day 1'), (545, 'Day 2'))), 'Morning and evening')
save('setup.p1.2', rect(60, 120, 450, 360, WHT, 2) + ln(60, 300, 270, 300, 6) + ln(290, 120, 290, 240, 6) + ln(360, 340, 510, 340, 6) + lab(170, 220, 'bedroom', 25) + lab(400, 230, 'kitchen', 25) + lab(190, 400, 'big room', 25) + lab(436, 420, 'bath', 25) + f'<rect x="250" y="474" width="80" height="14" fill="#fff6e0"/>' + lab(290, 528, 'front door', 25) + compass(660, 290, 110, 0, True), 'Your home from above')
# c1
save('setup.c1.0', kid(230, 250, 1.3, '#4a90d9', ((40, 74), (120, 74))) + g(f'<path class="o" d="M-60,-18 Q-52,36 0,36 Q52,36 60,-18Z" fill="#d8ebe4"/>', 360, 330) + arrow(330, 500, 480, 500) + circ(620, 270, 130, '#d8ebe4') + circ(620, 270, 110, SKY) + path('M530,250 q24,-24 48,0 t48,0 t48,0 M540,320 q24,-24 48,0 t48,0 t40,0', w=5, col=WHT) + g(rect(-26, -26, 52, 52, WHT, 2), 690, 320, 1, 30) + q(620, 280, 60) + lab(620, 440, 'from above: where|does the needle go?', 25), 'Walk with the bowl')
save('setup.c1.1', ''.join(rect(40 + k * 245, 100, 230, 250, WHT, 8) + big(70 + k * 245, 145, k + 1, 34) + q(155 + k * 245, 255, 70) for k in range(3)) + spool(90, 450) + bottle(230, 440, .62) + pin(330, 410, 90, 60) + eraser(470, 450, .9) + rect(560, 400, 90, 90, WOOD, 3) + circ(715, 445, 32, '#fdeec0') + circ(715, 445, 14, '#fff6e0') + ''.join(lab(x, 535, t, 24) for x, t in ((90, 'thread'), (230, 'bottle'), (355, 'pin'), (470, 'eraser'), (605, 'card'), (715, 'tape'))), 'Three ideas first')
save('setup.c1.2', kid(190, 250, 1.3, '#4a90d9', ((40, 60), (110, 50))) + cloud(370, 310, 1.1, WHT) + q(366, 330, 70) + arrow(270, 510, 440, 510) + lab(370, 400, 'your compass') + phone(690, 280, 1.2) + lab(690, 410, 'check north') + arrow(560, 200, 480, 200, 6, TEAL) + arrow(520, 200, 620, 200, 6, TEAL) + lab(550, 165, 'one big step', 25, TEAL), 'Walk and test')
save('setup.c1.3', rect(330, 110, 400, 380, WHT, 8) + lab(530, 160, 'my own idea', 30) + q(530, 340, 110) + circ(180, 260, 74, YEL) + rect(148, 326, 64, 50, STL, 6) + ln(150, 345, 210, 340, 3) + ''.join(ln(180 + 92 * math.cos(a), 260 + 92 * math.sin(a), 180 + 116 * math.cos(a), 260 + 116 * math.sin(a), 6, '#e8a317') for a in (-3, -2.5, -2, -1.57, -1.1, -.6, -.1)), 'Can you do better?')
# c2
save('setup.c2.0', rect(60, 90, 680, 430, '#efe0c2', 8) + compass(400, 260, 84, 0) + pencil(560, 270, 1.1, -90) + lab(660, 270, 'pencil') + lab(400, 400, 'the middle of the room,|far from iron things', 26), 'Which way does it point here?')
save('setup.c2.1', almirah(110, 270, 1.1) + rect(190, 440, 590, 44, YEL, 3) + ''.join(ln(190 + k * 54, 442, 190 + k * 54, 460, 3) + (big(190 + k * 54, 480, k * 10, 23) if k else '') for k in range(11)) + circ(252, 330, 46, BRS) + circ(252, 330, 38, WHT) + q(252, 346, 44) + circ(420, 330, 46, BRS) + circ(420, 330, 38, WHT) + q(420, 346, 44) + arrow(310, 330, 362, 330) + arrow(480, 330, 560, 330) + lab(500, 250, 'back 10 cm at a time') + lab(480, 525, 'centimetres'), 'When does it point north again?')
save('setup.c2.2', rect(40, 90, 720, 420, '#efe0c2', 6) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f7cfc4" stroke="{RED}" stroke-width="5" stroke-dasharray="11 9"/>' for x, y, r in ((150, 200, 100), (650, 190, 90), (160, 420, 70))) + rect(90, 160, 120, 70, '#9db0bb', 4) + rect(615, 155, 70, 70, '#e6edf2', 6) + circ(160, 420, 26, RED) + lab(150, 262, 'almirah', 23) + lab(650, 258, 'fridge', 23) + lab(312, 430, 'gas cylinder', 23) + q(480, 350, 100), 'Your home from above', 'Dashed ring: the danger zone you measured')
# story and other
def deck(y=470): return f'<rect x="0" y="0" width="800" height="600" fill="#2c3354"/>' + f'<rect class="o" x="-10" y="{y}" width="820" height="140" fill="#7d5230"/>' + ''.join(ln(x, y, x - 30, 600, 3) for x in range(80, 860, 130))
def girl(x, y, s=1, hands=((-50, 20), (50, 20))): return g(rect(-7, -34, 14, 90, '#2b1d16', 7), x + 26 * s, y, s, -14) + kid(x, y, s, '#c0392b', hands)
save('story.2', f'<rect x="0" y="0" width="800" height="600" fill="#c99a62"/>' + ''.join(ln(0, y, 800, y, 3, '#a97b46') for y in (80, 160, 240, 320)) + table(430) + girl(190, 230, 1.35, ((60, 84), (116, 50))) + lode(372, 290, .8) + g(rect(0, -8, 140, 16, '#4a4d5a', 6) + el(168, 0, 36, 28, '#4a4d5a'), 430, 292, 1, 6) + ''.join(ln(460 + k * 30, 335, 452 + k * 30, 360, 5, WHT) for k in range(4)) + cup(440, 480, .7, BRS, BRS) + pot(580, 480, .8, '#b5653c') + spoon(690, 490, .8, 10, WOOD) + big(372, 222, 'the black stone', 26) + big(590, 262, 'iron ladle', 26) + big(440, 560, 'brass', 24) + big(580, 560, 'clay', 24) + big(710, 560, 'wood', 24), '', '')
deg = lambda x, y, s=1: g(rect(-84, -66, 168, 16, '#3a3d4a', 7) + f'<path class="o" d="M-72,-52 L72,-52 Q96,60 40,72 L-40,72 Q-96,60 -72,-52Z" fill="#4a4d5a"/>' + rect(-104, -30, 26, 12, '#3a3d4a', 5) + rect(78, -30, 26, 12, '#3a3d4a', 5), x, y, s)
save('story.3', deck() + ''.join(ln(x, y, x - 16, y + 44, 3, '#8fa3c9') for x, y in ((90, 60), (210, 40), (330, 90), (470, 40), (590, 80), (700, 50), (150, 150), (420, 170))) + rect(716, 90, 90, 400, '#7d5230', 0) + deg(620, 395, 1.05) + path('M540,350 Q640,300 720,330', w=8, col='#d9b27c') + el(360, 440, 130, 40, BRS) + el(360, 434, 112, 30, SKY) + fishy(370, 434, .85, 180) + girl(140, 270, 1.3, ((-50, 60), (70, 60))) + g(f'<path class="o" d="M-28,10 Q0,34 28,10 L40,0 L-24,0Z" fill="{BRS}"/>' + f'<path class="o" d="M34,0 Q20,-22 36,-44 Q52,-20 40,0Z" fill="{YEL}"/>', 232, 330) + big(620, 300, 'the iron pot', 27, WHT) + big(400, 380, 'the fish', 27, WHT), '', '')
save('story.4', f'<rect x="0" y="0" width="800" height="600" fill="#7d5230"/>' + ''.join(ln(0, y, 800, y, 3, '#5d3b20') for y in (110, 230, 350, 470)) + fishy(430, 400, 2.6, 0) + lode(560, 300, 1) + arm(600, 262, -35, 1, '#c0392b') + dbend('M270,300 C300,130 500,110 566,214', 570, 222, 66, WHT) + arrow(560, 490, 300, 490, 8, YEL) + big(440, 540, 'from tail to nose, always the same way', 29, WHT), '', '')
save('story.5', f'<rect x="0" y="0" width="800" height="600" fill="#f6dfb8"/>' + poly([(470, 360), (560, 210), (620, 270), (700, 170), (810, 290), (810, 360)], '#a9794a') + f'<rect x="0" y="360" width="800" height="240" fill="#5aa0c9"/>' + f'<path class="o" d="M70,330 L610,330 Q600,430 520,450 L150,450 Q90,430 70,330Z" fill="#9a6236"/>' + ln(330, 330, 330, 70, 10) + f'<path class="o" d="M336,76 Q560,190 336,300Z" fill="#f4e3c0"/>' + deg(530, 290, .55) + rect(110, 290, 80, 40, WOOD, 4) + el(150, 288, 30, 9, BRS) + big(600, 510, 'the iron pot, at the front', 26, WHT) + ln(540, 486, 532, 340, 3, WHT) + big(190, 540, 'the fish, at the back', 26, WHT) + ln(160, 514, 150, 340, 3, WHT) + big(690, 150, 'Aden', 28), '', '')
lid = lambda x, y, s=1: g(el(0, 0, 90, 90, STL) + circ(0, 0, 66, '#dfe3ea') + circ(0, 0, 14, DARK), x, y, s)
lota = lambda x, y, s=1: g(f'<path class="o" d="M-40,-60 L40,-60 L26,-40 Q84,0 60,56 L-60,56 Q-84,0 -26,-40Z" fill="{BRS}"/>', x, y, s)
save('story2.0', f'<rect class="o" x="-10" y="470" width="820" height="140" fill="#c9a06a"/>' + arm(270, 90, -40, .9, '#4a90d9') + ln(262, 100, 262, 200, 5) + rmag(262, 226, 28) + lid(262, 340) + lota(590, 406, 1.1) + lab(262, 520, 'cooker lid, steel') + lab(590, 520, 'lota, brass') + lab(440, 240, 'Click!', 36, RED), '')
bars = ''.join(rect(x, 90, 34, 440, '#5c5f6e', 6) for x in (30, 176, 322, 468, 614, 740))
mud = f'<rect x="0" y="0" width="800" height="600" fill="#5a4a36"/>'
def keyring(x, y, s=1, d1=130, d2=50, r=34):  # two yellow keys on their small silver ring
    h = lambda d: (x + r * s * math.cos(math.radians(d)), y + r * s * math.sin(math.radians(d)))
    return ''.join(key(*h(d), s, d) for d in (d1, d2)) + f'<circle cx="{x}" cy="{y}" r="{r*s}" fill="none" stroke="{INK}" stroke-width="12"/><circle cx="{x}" cy="{y}" r="{r*s}" fill="none" stroke="#dfe3ea" stroke-width="7"/>'
keys2 = keyring(395, 270, 1.1)
save('story2.2', mud + el(400, 320, 330, 190, '#7a6a50') + keys2 + bars.replace('height="440"', 'height="440" fill-opacity=".9"') + big(400, 566, 'down between the iron bars', 28, WHT), '', '')
save('story2.3', f'<rect x="0" y="0" width="800" height="600" fill="#8a7a60"/>' + f'<rect x="0" y="400" width="800" height="200" fill="#4b5a52"/>' + rect(150, 110, 150, 46, '#5c5f6e', 6) + rect(470, 110, 150, 46, '#5c5f6e', 6) + rect(-20, 110, 90, 46, '#5c5f6e', 6) + rect(720, 110, 120, 46, '#5c5f6e', 6) + ln(385, 0, 385, 420, 5, WHT) + rmag(385, 444, 26) + keyring(480, 535, .9, 166, 196) + arrow(440, 250, 440, 350, 7, YEL) + big(560, 90, 'iron bars', 27, WHT) + big(600, 330, 'straight down', 27, WHT), '', '')
save('story2.5', f'<rect x="0" y="0" width="800" height="600" fill="#8a7a60"/>' + f'<rect x="0" y="480" width="800" height="120" fill="#4b5a52"/>' + ''.join(rect(x, 70, w, 46, '#5c5f6e', 6) for x, w in ((150, 150), (470, 150), (-20, 90), (720, 120))) + ln(385, 0, 385, 200, 5, WHT) + keyring(385, 278, 1, 110, 70) + rmag(385, 214, 46) + ''.join(ln(x, y, x, y + 16, 5, '#bfe0f2') for x, y in ((340, 420), (384, 440), (432, 418), (300, 300), (462, 330))) + arrow(560, 380, 560, 260, 7, YEL) + lab(640, 200, 'the ring sticks|to the magnet', 26, WHT), '', '')
save('roots.0', lab(400, 110, 'yesterday', 28) + patches(130, 130, 540, 96, MIX, 14, 2, 28) + lab(400, 320, 'today, after stroking it', 28) + patches(130, 340, 540, 96, [0, 0, 0, 0, 0, 0], 14, 2, 28) + pin(676, 410, 90, 80), 'One needle, seen from very close', 'The same steel. Only the directions are new')
save('term.13', circ(270, 300, 190, WHT) + atomc(270, 300, 180, 330, 3) + circ(270, 300, 10, RED) + lab(270, 526, 'one atom: the dots show|where its electrons may be') + ln(400, 220, 560, 220, 3, RED) + ln(400, 220, 560, 380, 3, RED) + circ(620, 300, 92, WHT) + e1(620, 300, True, 32) + lab(620, 440, 'one electron:|a tiny magnet'), '', '')
save('spot.2', arm(250, 90, -40, .9, '#4a90d9') + ln(242, 100, 242, 250, 5) + rmag(242, 276, 28) + lota(242, 420, 1.1) + arm(600, 90, -40, .9, '#4a90d9') + ln(592, 100, 592, 200, 5) + rmag(592, 226, 28) + lid(592, 340) + lab(242, 530, 'brass: nothing', 27) + lab(592, 530, 'steel: it sticks', 27), 'The kabadiwala tests old things', low=True)
save('spot.6', rect(60, 260, 210, 80, '#e8593b', 26) + rect(270, 288, 290, 24, STL, 4) + poly([(560, 288), (590, 294), (590, 306), (560, 312)], STL) + g(rect(0, -28, 16, 56, '#8fa0b8', 4) + poly([(16, -13), (130, -7), (160, 0), (130, 7), (16, 13)], '#8fa0b8') + ''.join(ln(30 + k * 20, -13, 38 + k * 20, 13, 3) for k in range(5)), 592, 300) + lab(160, 400, 'screwdriver') + lab(670, 380, 'steel screw,|held by magnetism'), 'No hand holds the screw')
